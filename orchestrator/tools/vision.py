"""Vision-language tool — SmolVLM2 2.2B first, Qwen2-VL 7B for document accuracy.

Greg's pick, Dec 5, 2026. See VISION_MODEL / VISION_FALLBACK_MODEL in config.py.

v1 stub: returns a clear not-configured message if HF_TOKEN is missing.
Implement the HF Inference call in Phase 2, after chat + RAG work.
"""
import os
from ..config import HF_TOKEN, VISION_MODEL


def describe(image_path: str, question: str = "Describe this image in detail.") -> str:
    if not HF_TOKEN or not image_path:
        return "Vision is not configured yet. Add HF_TOKEN to .env and upload an image, then try again."
    # TODO Phase 2: call HF Inference API with VISION_MODEL, base64 image + question.
    # Keep the call in this file only, so the router never needs to change.
    return f"Vision model {VISION_MODEL} is configured, but the HF call is a Phase 2 stub in this scaffold. See orchestrator/tools/vision.py."
