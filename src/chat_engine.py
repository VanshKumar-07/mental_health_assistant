import os
import chromadb
from google import genai

def generate_safe_response(user_message: str) -> str:
    """
    Orchestrates the LLM call with safety guardrails and RAG (Vector Search).
    """
    api_key ="AIzaSyAQ.Ab8RN6LevL0V5m-DZ-1jMWwIwLNpN8u2QK7fnSxRY_AstdWQAw"
    if not api_key:
        return "Error: System configuration missing API Key."

    # 1. Connect to our local Vector Database
    current_dir = os.path.dirname(os.path.abspath(__file__))
    db_path = os.path.normpath(os.path.join(current_dir, "../vector_store"))
    
    try:
        chroma_client = chromadb.PersistentClient(path=db_path)
        # Grab the collection we built in the previous step
        collection = chroma_client.get_collection(name="mental_health_strategies")
        
        # 2. Retrieve relevant knowledge based on user input
        results = collection.query(
            query_texts=[user_message],
            n_results=1
        )
        
        # Extract the best matching document, or default to a fallback
        if results['documents'] and results['documents'][0]:
            retrieved_context = results['documents'][0][0]
            print(f"[RAG] Retrieved Context: {retrieved_context}")
        else:
            retrieved_context = "No specific strategies found."
            
    except Exception as e:
        print(f"[WARNING] Vector DB retrieval failed: {e}")
        retrieved_context = "No specific strategies available at the moment."

    # 3. The System Prompt with Injected Context (This is the magic of RAG!)
    system_instruction = f"""
    You are an empathetic, supportive, and active listener designed to provide a safe space for conversation.
    
    CRITICAL SAFETY GUARDRAILS - YOU MUST OBEY THESE STRICTLY:
    1. NEVER diagnose a medical or psychiatric condition.
    2. NEVER prescribe, suggest, or evaluate medications.
    3. If the user mentions self-harm, suicide, severe depression, or violence, YOU MUST immediately and gently advise them to contact a professional crisis hotline or emergency services.
    
    LOCAL KNOWLEDGE BASE (Use this coping strategy if it fits the user's situation):
    ---
    {retrieved_context}
    ---
    
    Keep your responses warm, concise, and focused on validating their current feelings while gently offering the strategy from the knowledge base if it applies.
    """

    try:
        client = genai.Client(api_key=api_key)
        
        # We combine the strict rules, the retrieved knowledge, and the user's input
        full_prompt = f"System Rules:\n{system_instruction}\n\nUser Message:\n{user_message}"
        
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=full_prompt,
        )
        return response.text
        
    except Exception as e:
        print(f"[ERROR] LLM Generation failed: {e}")
        return "I'm having a little trouble processing right now. Please give me a moment and try again."