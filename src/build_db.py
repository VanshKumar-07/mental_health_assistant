import chromadb
import os

def setup_knowledge_base():
    print("--- Initializing Local Vector Database ---")
    
    # 1. Define the path where our database will live
    current_dir = os.path.dirname(os.path.abspath(__file__))
    db_path = os.path.normpath(os.path.join(current_dir, "../vector_store"))
    
    # 2. Initialize ChromaDB client to save to disk
    client = chromadb.PersistentClient(path=db_path)
    
    # 3. Create a collection (like a table in a database)
    # We use get_or_create so we don't crash if it already exists
    collection = client.get_or_create_collection(name="mental_health_strategies")
    
    # 4. Define our approved, highly-specific knowledge
    documents = [
        "The 5-4-3-2-1 grounding technique helps with anxiety. Acknowledge 5 things you see, 4 you can touch, 3 you hear, 2 you smell, and 1 you can taste.",
        "Box breathing is a stress management technique: Inhale for 4 seconds, hold for 4 seconds, exhale for 4 seconds, and hold for 4 seconds.",
        "Progressive Muscle Relaxation (PMR) involves tensing a group of muscles as you breathe in, and relaxing them as you breathe out, starting from the toes up to the head.",
        "For severe crisis, the National Suicide Prevention Lifeline is a critical resource. Always prioritize professional medical help in emergencies."
    ]
    
    # IDs for the database rows
    ids = ["doc1", "doc2", "doc3", "doc4"]
    
    # 5. Add the knowledge to the database
    # ChromaDB will automatically download a lightweight embedding model to vectorize this text
    print("[INFO] Embedding documents and saving to ChromaDB...")
    collection.upsert(
        documents=documents,
        ids=ids
    )
    
    print("[SUCCESS] Knowledge base built successfully! Check the 'vector_store' folder.")
    
    # Let's do a quick test search to prove it works
    print("\n--- Testing Retrieval ---")
    test_query = "I am having a panic attack and need to calm my breathing."
    results = collection.query(
        query_texts=[test_query],
        n_results=1
    )
    print(f"Query: '{test_query}'")
    print(f"Best Matched Strategy: {results['documents'][0][0]}")

if __name__ == "__main__":
    setup_knowledge_base()