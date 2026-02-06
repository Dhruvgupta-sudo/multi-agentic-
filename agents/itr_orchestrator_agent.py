from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from core.config import LLM_API_KEY, LLM_MODEL
from agents.invoice_agent import InvoiceAgent
from agents.tax_rules_agent import TaxRulesAgent
import json
import datetime

class ITROrchestratorAgent:
    """
    The reasoning engine that combines Financial Data (Invoices) with Legal Knowledge (Tax Rules)
    to generate a computed Tax Return.
    """
    def __init__(self):
        self.llm = ChatOpenAI(
            api_key=LLM_API_KEY, 
            model=LLM_MODEL, 
            temperature=0
        )
        self.invoice_agent = InvoiceAgent()
        self.tax_agent = TaxRulesAgent()

    def generate_itr(self, user_query: str):
        """
        Orchestrates the ITR generation process.
        """
        print(f"   [ITR Agent] Analyzing request: {user_query}...")
        
        # Step 1: Extract Client Name (Simple extraction for now, can be improved with LLM)
        # Assuming query format like "Generate ITR for <Client>"
        client_name = "Unknown"
        if "for " in user_query:
            client_name = user_query.split("for ")[1].strip().strip("'").strip('"')
            
        print(f"   [ITR Agent] Identified Client: {client_name}")
        
        # Step 2: Fetch Financial Data (FACTS)
        print("   [ITR Agent] Step 2: Fetching Financial Data...")
        sales_query = f"What is the total sales amount for client '{client_name}'?"
        financial_data = self.invoice_agent.generate_sql_from_nl(sales_query)
        
        total_income = 0.0
        if financial_data and isinstance(financial_data, list) and len(financial_data) > 0:
            # Assuming key might be 'sum' or similar based on previous tests
            val = list(financial_data[0].values())[0]
            if val:
                total_income = float(val)
        
        print(f"   [ITR Agent] Retrieved Total Income: ${total_income:,.2f}")
        
        # Step 3: Fetch Tax Rules (LAWS)
        print("   [ITR Agent] Step 3: Fetching Applicable Tax Rules...")
        # For simplicity, getting general company tax rules and standard deduction
        rule_query = "What is the tax rate for domestic companies and standard deduction?"
        tax_rules = self.tax_agent.retrieve_tax_rules(rule_query)
        
        rules_context = "\n".join(tax_rules) if tax_rules else "No specific rules found."
        
        # Step 4: Reasoning & Calculation (LOGIC)
        print("   [ITR Agent] Step 4: Computing Tax Liability with LLM...")
        
        template = """
        You are a Tax Computation Engine. Generate a simplified JSON Tax Return based on the provided FACTS and LAWS.
        
        FACTS (Financial Data):
        - Client: {client_name}
        - Total Gross Income: {total_income}
        - Current Year: {year}
        
        LAWS (Applicable Tax Rules):
        {rules_context}
        
        INSTRUCTIONS:
        1. Determine the taxable income (apply deductions if mentioned in logic, otherwise assume 0 standard deduction for companies unless specified).
        2. Apply the tax rate found in LAWS.
        3. Calculate final Tax Liability.
        4. Return STRICTLY VALID JSON with the following structure:
        {{
            "taxpayer": "{client_name}",
            "assessment_year": "{year}",
            "computation": {{
                "gross_total_income": <float>,
                "deductions": <float>,
                "taxable_income": <float>,
                "tax_rate_applied": "<string description>",
                "tax_liability": <float>
            }},
            "notes": "<brief explanation of logic>"
        }}
        
        JSON OUTPUT:
        """
        
        prompt = ChatPromptTemplate.from_template(template)
        runnable = prompt | self.llm | StrOutputParser()
        
        current_year = datetime.datetime.now().year
        result_json_str = runnable.invoke({
            "client_name": client_name,
            "total_income": total_income,
            "year": f"{current_year}-{current_year+1}",
            "rules_context": rules_context
        })
        
        # Clean markdown if present
        result_json_str = result_json_str.replace("```json", "").replace("```", "").strip()
        
        try:
            return json.loads(result_json_str)
        except json.JSONDecodeError:
            return {"error": "Failed to generate valid JSON ITR", "raw_output": result_json_str}

