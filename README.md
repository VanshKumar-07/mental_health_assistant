# Secure Mental Health Assistant API

## Project Details
* **Intern ID:** [CITS3772]
* **Full Name:** [Vansh Kumar]
* **Project Reference:** Project 3 (Mental Health Assistant)

## Project Scope
This project introduces a secure, scalable, and empathetic backend REST API designed for AI-driven conversational support. Built using high-performance frameworks, the architecture ensures real-time query resolution while enforcing deterministic safety boundaries to handle sensitive interactions safely and ethically. 

### Key Capabilities Developed:
* **Production-Grade API Design:** Implemented a robust RESTful routing pipeline using FastAPI and Uvicorn.
* **Strict Safety Guardrails:** Programmed declarative input/output sanitization layers and system-level constraints to eliminate medical malpractice liability, prevent automated diagnoses, and enforce immediate crisis intervention routing.
* **Semantic Retrieval Architecture:** Integrated a local Vector Database (ChromaDB) powered by sentence-transformers to support Retrieval-Augmented Generation (RAG) and localized context injection.

## Tech Stack
* **Language:** Python 3
* **Web Framework:** FastAPI, Uvicorn
* **LLM Engine:** Google GenAI SDK (Gemini 2.5 Flash)
* **Vector Database:** ChromaDB
* **Data Validation:** Pydantic (v2)

## Architectural Blueprint
1. **Client Interface:** Sends JSON payload containing user text to `/api/chat`.
2. **FastAPI Route Handler:** Validates input structure using strict Pydantic schemas.
3. **Safety Engine & LLM Orchestrator:** Intercepts payload, matches against systemic guardrails, and pipes sanitized instructions directly to the LLM.
4. **Structured Response:** Returns deterministic JSON schema back to the client.

## Installation & Local Execution

1. **Navigate to Project Directory:**
   ```powershell
   cd mental_health_assistant