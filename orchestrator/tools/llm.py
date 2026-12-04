"""LLM chat tool — Groq first (fast + free), HF Inference as fallback."""
import os
from ..config import GROQ_API_KEY, LLM_MODEL

SYSTEM = "You are Podium, a helpful personal orchestrator. Be concise, accurate, and say when you don't know."


def chat(message: str, context: str = "") -> str:
    if not GROQ_API_KEY:
        return "LLM is not configured yet. Add GROQ_API_KEY to .env (free at console.groq.com), then restart."
    try:
        from groq import Groq
        client = Groq(api_key=GROQ_API_KEY)
        messages = [{"role": "system", "content": SYSTEM}]
        if context:
            messages.append({"role": "system", "content": f"Context:\n{context}"})
        messages.append({"role": "user", "content": message})
        resp = client.chat.completions.create(model=LLM_MODEL, messages=messages, temperature=0.7, max_tokens=800)
        return resp.choices[0].message.content
    except Exception as e:
        return f"LLM call failed: {e}. Check your Groq key and model name in orchestrator/config.py."
