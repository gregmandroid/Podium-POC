"""Speech tool — Whisper large-v3-turbo STT via Groq, Piper TTS in Phase 2.

Greg's picks, Dec 5, 2026. See STT_MODEL / TTS_MODEL in config.py.
Do NOT install openai-whisper locally for this POC — use the API.
"""
from ..config import GROQ_API_KEY


def transcribe(audio_path: str) -> str:
    if not audio_path:
        return ""
    if not GROQ_API_KEY:
        return ""
    try:
        from groq import Groq
        client = Groq(api_key=GROQ_API_KEY)
        with open(audio_path, "rb") as f:
            resp = client.audio.transcriptions.create(model="whisper-large-v3-turbo", file=f)
        return resp.text
    except Exception:
        return ""


def speak(text: str) -> str:
    # TODO Phase 2: Piper TTS (local, free) or Coqui XTTS via HF.
    return ""
