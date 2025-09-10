import os
import openai
from dotenv import load_dotenv
import json

load_dotenv()
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

class LLMClient:
    def __init__(self, api_key: str = None):
        self.api_key = api_key or OPENAI_API_KEY
        if self.api_key:
            openai.api_key = self.api_key

    def generate_reply(self, user_message: str, ticket_context: str | None = None, max_tokens: int = 150) -> dict:
        if not user_message:
            return {"reply": "", "escalate": False}

        if not self.api_key:
            text = user_message.lower()
            if 'password' in text or 'reset' in text:
                return {"reply": "Please try the 'Forgot password' link on the sign-in page.", "escalate": False}
            if 'refund' in text or 'cancel' in text:
                return {"reply": "I can help with refunds — could you share your order id?", "escalate": False}
            if 'error' in text or 'bug' in text or 'crash' in text:
                return {"reply": "Sorry for the trouble — I'll escalate this to an agent.", "escalate": True}
            return {"reply": "Thanks for reaching out — can you provide a bit more detail?", "escalate": False}

        try:
            prompt = "You are a helpful customer support assistant. Provide a concise answer. "
            if ticket_context:
                prompt += f"Ticket context: {ticket_context}\n"
            prompt += f"Customer message: {user_message}\nRespond with JSON: {{\"reply\": <your reply>, \"escalate\": <true|false>}}"

            resp = openai.ChatCompletion.create(
                model="gpt-4o-mini",
                messages=[
                    {"role": "system", "content": "You are a concise support assistant."},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=max_tokens,
                temperature=0.2,
            )
            text = resp.choices[0].message.content.strip()
            try:
                parsed = json.loads(text)
                return {"reply": parsed.get("reply", text), "escalate": bool(parsed.get("escalate", False))}
            except Exception:
                return {"reply": text, "escalate": False}
        except Exception as e:
            return {"reply": f"(LLM error) {str(e)}", "escalate": True}
