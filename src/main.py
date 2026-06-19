from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from chat_engine import generate_safe_response

# 1. Initialize the App
app = FastAPI(
    title="Mental Health Assistant API",
    description="A secure API for empathetic conversational AI with strict safety guardrails.",
    version="1.0.0"
)

# 2. Define strict data structures for incoming and outgoing data
class UserInput(BaseModel):
    message: str = Field(..., description="The text input from the user", min_length=1)

class AssistantResponse(BaseModel):
    reply: str = Field(..., description="The safe, generated response from the AI")
    status: str = Field(default="success")

# 3. Create the routing endpoint
@app.post("/api/chat", response_model=AssistantResponse)
async def chat_endpoint(request: UserInput):
    print(f"[API] Received message: {request.message}")
    
    # Pass the message to our engine
    ai_reply = generate_safe_response(request.message)
    
    # Catch the specific error string from our engine
    if ai_reply.startswith("Error:"):
        raise HTTPException(status_code=500, detail=ai_reply)
        
    return AssistantResponse(reply=ai_reply)

if __name__ == "__main__":
    import uvicorn
    # This runs the server locally on port 8000
    uvicorn.run(app, host="127.0.0.1", port=8000)