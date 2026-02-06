from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from agents.intent_router_agent import IntentRouterAgent
from agents.invoice_agent import InvoiceAgent
from agents.tax_rules_agent import TaxRulesAgent
from agents.itr_orchestrator_agent import ITROrchestratorAgent
import uvicorn
from fastapi.middleware.cors import CORSMiddleware
import json

# Initialize FastAPI App
app = FastAPI(title="Financial AI Agent API")

# Helper to configure CORS for frontend access
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # Allow all origins
    allow_credentials=False, # restricted when origin is '*'
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize Agents Global
agents = {}

@app.on_event("startup")
def startup_event():
    print("Initializing Agents...")
    agents["router"] = IntentRouterAgent()
    agents["invoice"] = InvoiceAgent()
    agents["tax"] = TaxRulesAgent()
    agents["itr"] = ITROrchestratorAgent()
    print("Agents Ready.")

# Request Model
class QueryRequest(BaseModel):
    query: str

# Response Models
class ChatResponse(BaseModel):
    intent: str
    response: str
    data: list | dict | None = None # For structured data tables or JSON

@app.post("/chat", response_model=ChatResponse)
async def chat_endpoint(request: QueryRequest):
    user_query = request.query.strip()
    if not user_query:
        raise HTTPException(status_code=400, detail="Query cannot be empty")

    try:
        # 1. Route Intent
        intent = agents["router"].get_intent(user_query)
        response_text = ""
        structured_data = None

        # 2. Execute Logic
        if intent == "INVOICE_QUERY":
            results = agents["invoice"].generate_sql_from_nl(user_query)
            if isinstance(results, list):
                if not results:
                    response_text = "No records found matching your request."
                else:
                    response_text = f"Found {len(results)} records."
                    structured_data = results
            else:
                response_text = f"Error: {results}"
        
        elif intent == "TAX_RULE_QUERY":
            chunks = agents["tax"].retrieve_tax_rules(user_query)
            if chunks:
                response_text = "Here are the relevant tax rules:"
                structured_data = chunks # Sending as list of strings
            else:
                response_text = "No specific tax rules found."

        elif intent == "ITR_GENERATION":
            itr_json = agents["itr"].generate_itr(user_query)
            if "error" in itr_json:
                response_text = f"Failed to generate ITR: {itr_json['error']}"
            else:
                response_text = f"ITR Generated for {itr_json.get('taxpayer', 'Unknown')}."
                structured_data = itr_json

        else:
            response_text = "I'm not sure how to help with that. Please ask about Invoices, Tax Rules, or ITR generation."

        return ChatResponse(intent=intent, response=response_text, data=structured_data)

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    uvicorn.run("api:app", host="0.0.0.0", port=8000, reload=True)
