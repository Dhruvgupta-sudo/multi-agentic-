from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from core.config import LLM_API_KEY, LLM_MODEL

class IntentRouterAgent:
    """
    Classifies user queries into specific intents to route them to the correct specialist agent.
    """
    def __init__(self):
        self.llm = ChatOpenAI(
            api_key=LLM_API_KEY, 
            model=LLM_MODEL, 
            temperature=0
        )
        
        # Define the routing logic
        self.prompt = ChatPromptTemplate.from_template(
            """
            You are the Gatekeeper for a Financial Intelligence System.
            Your job is to classify the user's INTENT into one of the following categories:
            
            1. INVOICE_QUERY: Questions about sales, invoices, clients, amounts, dates, or specific transaction details.
               Examples: "Show me invoices for Romero Inc", "Total sales in 2023", "Who is the top client?"
               
            2. TAX_RULE_QUERY: Questions about tax laws, deductions, limits, acts, sections, or compliance rules.
               Examples: "What is the standard deduction?", "Limit for 80C", "Tax rate for companies", "Is rent deductible?"
               
            3. ITR_GENERATION: Requests to generate, file, or compute a tax return (ITR).
               Examples: "Generate ITR for Romero Inc", "Prepare my tax return", "Calculate tax liability for this client"
               
            4. UNKNOWN: Anything else that doesn't fit the above.
               
            INSTRUCTIONS:
            - Respond ONLY with the category name (INVOICE_QUERY, TAX_RULE_QUERY, ITR_GENERATION, or UNKNOWN).
            - Do not provide explanations.
            
            User Query: {query}
            Intent:
            """
        )
        self.chain = self.prompt | self.llm | StrOutputParser()

    def get_intent(self, query: str) -> str:
        """
        Determines the intent of the user's query.
        """
        try:
            intent = self.chain.invoke({"query": query})
            return intent.strip().upper()
        except Exception as e:
            print(f"Error in Intent Router: {e}")
            return "UNKNOWN"
