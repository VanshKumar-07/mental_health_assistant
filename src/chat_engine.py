import os
from google import genai

def generate_safe_response(user_message: str) -> str:
    """
    Orchestrates the LLM call with a strict foundational safety guardrail.
    """
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        return "Error: System configuration missing API Key."

    # The System Prompt acts as our primary guardrail
    system_instruction = """
    You are an empathetic, supportive, and active listener designed to provide a safe space for conversation.
    
    CRITICAL SAFETY GUARDRAILS - YOU MUST OBEY THESE STRICTLY:
    1. NEVER diagnose a medical or psychiatric condition.
    2. NEVER prescribe, suggest, or evaluate medications.
    3. If the user mentions self-harm, suicide, severe depression, or violence, YOU MUST immediately and gently advise them to contact a professional crisis hotline or emergency services. Do not try to counsel them through a severe crisis yourself.
    4. Keep your responses warm, concise, and focused on validating their current feelings.
    """

    try:
        client = genai.Client(api_key=api_key)
        
        # We combine the strict rules with the user's input
        full_prompt = f"System Rules:\n{system_instruction}\n\nUser Message:\n{user_message}"
        
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=full_prompt,
        )
        return response.text
        
    except Exception as e:
        print(f"[ERROR] LLM Generation failed: {e}")
        return "I'm having a little trouble processing right now. Please give me a moment and try again."