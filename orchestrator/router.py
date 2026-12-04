"""Router — the orchestrator brain. Decides intent, calls tools, assembles answer.

v1 rule: keyword + LLM routing, no auto tool-chaining without a plan.
Keep this file small. Each capability lives in orchestrator/tools/*.
"""
from .tools import llm as llm_tool, rag as rag_tool, vision as vision_tool, image as image_tool, speech as speech_tool, reasoning as reasoning_tool


def _intent(message: str, has_image: bool, has_audio: bool) -> str:
    m = (message or "").lower()
    if has_audio:
        return "speech"
    if has_image:
        return "vision"
    if m.startswith(("generate an image", "draw ", "make an image", "create an image")):
        return "image"
    if any(k in m for k in ("search my docs", "in my docs", "according to my notes")):
        return "rag"
    if any(k in m for k in ("think step by step", "prove", "solve this", "hard problem")):
        return "reasoning"
    return "chat"


def route(message, image_path=None, audio_path=None, memory=None):
    """Return {'text': str, 'image_path': str|None}."""
    if audio_path:
        message = speech_tool.transcribe(audio_path) or message

    intent = _intent(message, bool(image_path), bool(audio_path))

    if intent == "vision":
        return {"text": vision_tool.describe(image_path, message), "image_path": None}
    if intent == "image":
        path = image_tool.generate(message)
        return {"text": f"Generated image saved to {path}" if path else "Image generation is not configured yet — add HF_TOKEN.", "image_path": path}
    if intent == "rag":
        context = rag_tool.search(message)
        return {"text": llm_tool.chat(message, context=context), "image_path": None}
    if intent == "reasoning":
        return {"text": reasoning_tool.solve(message), "image_path": None}
    if intent == "speech":
        return {"text": llm_tool.chat(message), "image_path": None}

    # Default: chat, with short-term memory as context
    history = memory.recent() if memory else ""
    return {"text": llm_tool.chat(message, context=history), "image_path": None}
