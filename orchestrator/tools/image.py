"""Diffusion tool — FLUX.1-schnell via Hugging Face Inference.

Greg's pick, Dec 5, 2026. See IMAGE_MODEL in config.py — verify the
image provider in Phase 2, HF Inference is now paid.

v1 stub: returns None if HF_TOKEN is missing, so the UI degrades gracefully.
"""
import os
from ..config import HF_TOKEN, IMAGE_MODEL


def generate(prompt: str) -> str | None:
    if not HF_TOKEN:
        return None
    # TODO Phase 2: POST to HF Inference API for IMAGE_MODEL, save bytes to /tmp/podium.png, return path.
    # Keep image generation isolated here — never in router.py or app.py.
    return None
