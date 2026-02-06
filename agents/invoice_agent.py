import json
from core.database import get_db_connection
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from core.config import LLM_API_KEY, LLM_MODEL

class InvoiceAgent:
    def __init__(self):
        # Initialize LLM for NL-to-SQL
        self.llm = ChatOpenAI(
            api_key=LLM_API_KEY, 
            model=LLM_MODEL, 
            temperature=0
        )
        
    def query_invoices_sql(self, query: str):
        """
        Executes a read-only SQL query against the invoices database.
        """
        # Basic guarding
        if "DROP" in query.upper() or "DELETE" in query.upper() or "INSERT" in query.upper() or "UPDATE" in query.upper():
            return {"error": "Only SELECT queries are allowed."}

        conn = get_db_connection()
        try:
            cur = conn.cursor()
            cur.execute(query)
            # Handle case where no results returned or just an execution 
            if cur.description:
                results = cur.fetchall()
                return [dict(row) for row in results]
            return []
        except Exception as e:
            return {"error": str(e)}
        finally:
            conn.close()

    def generate_sql_from_nl(self, user_question: str):
        """
        Converts a natural language question into an SQL query and executes it.
        """
        schema_info = """
        Table: invoices
        Columns: id, invoice_number, invoice_date, client_name, seller_name, total_amount, raw_json
        
        Table: invoice_items
        Columns: id, invoice_id, description, quantity, unit_price, total_price
        
        Relationships: invoice_items.invoice_id references invoices.id
        """
        
        template = """
        You are a Postgres SQL expert. Convert the user's natural language question into a syntacticallly correct SQL query.
        
        Schema:
        {schema}
        
        Rules:
        1. Return ONLY the raw SQL. Do not use markdown backticks or explanations.
        2. Ensure the query is Read-Only (SELECT).
        3. Use ILIKE for text matching to be case-insensitive.
        
        Question: {question}
        SQL:
        """
        
        prompt = ChatPromptTemplate.from_template(template)
        chain = prompt | self.llm
        
        try:
            response = chain.invoke({"schema": schema_info, "question": user_question})
            sql_query = response.content.strip().replace("```sql", "").replace("```", "")
            print(f"[DEBUG] Generated SQL: {sql_query}")
            
            # Execute
            return self.query_invoices_sql(sql_query)
        except Exception as e:
            return {"error": f"Failed to generate/execute SQL: {str(e)}"}
