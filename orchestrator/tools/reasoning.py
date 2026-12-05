"""Reasoning tool — use ONLY for hard tasks. Slower, more tokens.

Greg's pick, Dec 5, 2026: Qwen QwQ-32B via HF Inference (REASONING_MODEL
in orchestrator/config.py). NOTE: HF Inference has no free use since
Nov 16, 2026 — verify provider/credit before wiring this up in Phase 2.
"""
from ..config import REASONING_MODEL
from .llm import chat as _chat


def solve(message: str) -> str:
    prompt = (
        "Think step by step, show your reasoning briefly, then give the final answer. "
        "If you are unsure, say so and explain what would resolve it.\n\n"
        f"Problem: {message}"
    )
    # v1: route through the same LLM client with a reasoning prompt.
    # v2: swap to REASONING_MODEL (Qwen/QwQ-32B) via HF Inference.
    #      See config.py note on HF free-tier status before Phase 2.
    return _chat(prompt)
