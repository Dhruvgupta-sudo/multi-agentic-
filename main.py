from agents.intent_router_agent import IntentRouterAgent
from agents.invoice_agent import InvoiceAgent
from agents.tax_rules_agent import TaxRulesAgent
from agents.itr_orchestrator_agent import ITROrchestratorAgent
import sys
import json

def main():
    print("Initializing Multi-Agent Financial System...")
    
    # Initialize Agents
    router = IntentRouterAgent()
    invoice_agent = InvoiceAgent()
    tax_agent = TaxRulesAgent()
    itr_agent = ITROrchestratorAgent()
    
    print("System Ready. Type 'exit' to quit.\n")
    
    while True:
        try:
            user_input = input(">> ").strip()
            if user_input.lower() in ["exit", "quit"]:
                print("Exiting...")
                break
            
            if not user_input:
                continue
                
            # Step 1: Route Intent
            intent = router.get_intent(user_input)
            print(f"[Orchestrator] Detected Intent: {intent}")
            
            # Step 2: Dispatch to Specialist
            if intent == "INVOICE_QUERY":
                print("[Action] Routing to Invoice Agent...")
                results = invoice_agent.generate_sql_from_nl(user_input)
                # ... (Display logic same as before)
                if isinstance(results, list):
                    if not results:
                        print("No results found.")
                    else:
                        print(f"Found {len(results)} records:")
                        for row in results[:5]: 
                            print(row)
                        if len(results) > 5:
                            print(f"...and {len(results)-5} more.")
                else:
                    print(f"Error/Message: {results}")

            elif intent == "TAX_RULE_QUERY":
                print("[Action] Routing to Tax Rules Agent...")
                chunks = tax_agent.retrieve_tax_rules(user_input)
                # ... (Display logic)
                if chunks:
                    print(f"Retrieved {len(chunks)} relevant rules:")
                    for i, chunk in enumerate(chunks[:2]):
                        print(f"\n--- Rule {i+1} ---")
                        print(chunk[:500] + "..." if len(chunk) > 500 else chunk)
                else:
                    print("No relevant tax rules found.")

            elif intent == "ITR_GENERATION":
                print("[Action] Routing to ITR Orchestrator Agent...")
                itr_json = itr_agent.generate_itr(user_input)
                
                print("\n" + "="*50)
                print("COMPUTED TAX RETURN (ITR)")
                print("="*50)
                print(json.dumps(itr_json, indent=4))
                print("="*50)

            else:
                print("I'm not sure how to handle that query. Please ask about Invoices or Tax Rules.")
                
            print("-" * 50)
            
        except KeyboardInterrupt:
            print("\nExiting...")
            break
        except Exception as e:
            print(f"System Error: {e}")

if __name__ == "__main__":
    main()
