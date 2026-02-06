import chromadb
from chromadb.utils import embedding_functions
from core.config import LLM_API_KEY
import os

# Initialize Chroma Client (Persistent)
# Saving to a local folder 'chroma_db'
CHROMA_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), "chroma_db")

def get_vector_store():
    """Returns the ChromaDB collection."""
    client = chromadb.PersistentClient(path=CHROMA_PATH)
    
    # Use OpenAI Embeddings
    openai_ef = embedding_functions.OpenAIEmbeddingFunction(
        api_key=LLM_API_KEY,
        model_name="text-embedding-3-small" # Efficient and good quality
    )
    
    collection = client.get_or_create_collection(
        name="tax_rules",
        embedding_function=openai_ef
    )
    return collection

def add_documents(texts: list, metadatas: list, ids: list):
    """Adds documents to the collection."""
    collection = get_vector_store()
    collection.add(
        documents=texts,
        metadatas=metadatas,
        ids=ids
    )

def query_documents(query_text: str, n_results: int = 3):
    """Queries the collection."""
    collection = get_vector_store()
    results = collection.query(
        query_texts=[query_text],
        n_results=n_results
    )
    return results
