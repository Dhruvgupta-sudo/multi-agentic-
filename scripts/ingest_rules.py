import os
import json
import shutil
from core.vector_store import get_vector_store

# Use the data directory in the user's workspace
RULES_FILE = r"c:\c drive\training\multi agent model\data\tax_rules.txt"
CHROMA_DB_DIR = r"c:\c drive\training\multi agent model\chroma_db"

def parse_json_rules(data):
    """
    Parses the structured JSON tax knowledge base and flattens it into chunks.
    """
    documents = []
    metadatas = []
    ids = []
    
    kb = data.get("tax_knowledge_base", {})
    
    # Process each top-level category
    categories = [
        "income_classification_rules", 
        "deduction_rules", 
        "tax_regime_rules",
        "capital_gains_exemptions",
        "depreciation_rules",
        "loss_setoff_carryforward_rules",
        "tax_credits",
        "compliance_and_penalties",
        "validation_constraints",
        "computation_formulas",
        "special_provisions"
    ]
    
    for category in categories:
        rules_list = kb.get(category, [])
        for rule in rules_list:
            # Create a string representation for embedding
            # using json.dumps to stringify the dict structure cleanly
            content = f"Category: {category}\n" + json.dumps(rule, indent=2)
            
            # Extract identifiers
            rule_id = rule.get("rule_id", "unknown")
            desc = rule.get("description", "No description")
            
            documents.append(content)
            metadatas.append({
                "source": "tax_rules.json", 
                "category": category,
                "rule_id": rule_id,
                "topic": desc
            })
            ids.append(rule_id)
            
    return documents, metadatas, ids

def ingest_rules():
    if not os.path.exists(RULES_FILE):
        print(f"Error: {RULES_FILE} not found.")
        return

    # Clear existing DB to verify clean state (optional but safer for format switch)
    if os.path.exists(CHROMA_DB_DIR):
        print("Resetting Vector Store...")
        try:
            shutil.rmtree(CHROMA_DB_DIR)
        except Exception as e:
            print(f"Warning: Could not delete old DB: {e}")

    print(f"Reading rules from {RULES_FILE}...")
    try:
        with open(RULES_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
    except json.JSONDecodeError as e:
        print(f"Error parsing JSON: {e}")
        return

    documents, metadatas, ids = parse_json_rules(data)
    
    if documents:
        print(f"Adding {len(documents)} rule chunks to vector store...")
        
        # Re-initialize collection (will replicate file structure)
        from vector_store import add_documents
        
        # Add in batches to avoid rate limits if any
        BATCH_SIZE = 50
        for i in range(0, len(documents), BATCH_SIZE):
            batch_docs = documents[i:i+BATCH_SIZE]
            batch_metas = metadatas[i:i+BATCH_SIZE]
            batch_ids = ids[i:i+BATCH_SIZE]
            add_documents(batch_docs, batch_metas, batch_ids)
            print(f"Processed batch {i} to {i + len(batch_docs)}")

        print("Ingestion complete.")
    else:
        print("No documents found to ingest.")

if __name__ == "__main__":
    ingest_rules()
