# Customer Support Chatbot PoC (FastAPI + LLM)

Minimal, production-minded PoC demonstrating:
- FastAPI backend exposing CRUD endpoints for support tickets.
- Simple chat endpoint that uses an LLM wrapper to answer customer questions and suggest resolutions.
- SQLite + SQLAlchemy persistence.
- LLM wrapper (`llm.py`) that uses OpenAI when `OPENAI_API_KEY` is provided, and a deterministic mock otherwise.
- Basic escalation flow: reply may suggest escalation; support staff can update ticket status.

## Running locally
1. Create virtual environment and install deps:
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # or .venv\Scripts\activate on Windows
   pip install -r requirements.txt
   ```
2. (Optional) Copy `.env.example` to `.env` and set `OPENAI_API_KEY` if you have one.
3. Start the app:
   ```bash
   uvicorn app:app --reload
   ```
   API available at http://127.0.0.1:8000
4. Endpoints
   - `POST /tickets/` create ticket: `{"customer_name":"Alice","subject":"Login failed","description":"I can't log in"}`
   - `GET /tickets/{id}` get ticket
   - `GET /tickets/` list tickets
   - `PUT /tickets/{id}` update ticket (status/agent_response)
   - `DELETE /tickets/{id}` delete ticket
   - `POST /chat/` ask the chatbot: `{"ticket_id": 1, "message":"How can I reset my password?"}`

## Design notes
- Clear separation between persistence (models/db), API (app.py), and LLM wrapper (llm.py).
- Mock LLM ensures offline development and tests.
- Easy to extend: add authentication, async endpoints, PostgreSQL, or message history.
