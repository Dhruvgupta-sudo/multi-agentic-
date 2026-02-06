from core.vector_store import query_documents

class TaxRulesAgent:
    def __init__(self):
        pass

    def retrieve_tax_rules(self, query: str):
        """
        Retrieves relevant tax rules and guidelines from the knowledge base.
        
        Args:
            query (str): The question or topic to search for.
            
        Returns:
            list: A list of relevant text chunks.
        """
        results = query_documents(query)
        # Chroma returns a dict with 'documents' list of lists
        if results and 'documents' in results:
            return results['documents'][0] # Return the list of matches for the first query
        return []

    def explain_rule(self, query: str):
        """
        Helper method to retrieve and format rules (simulation of agent behavior).
        """
        rules = self.retrieve_tax_rules(query)
        if not rules:
            return "No relevant tax rules found."
        
        return "\n---\n".join(rules)
