"""Reasoning tool — use ONLY for hard tasks. Slower, more tokens."""
from .llm import chat as _chat


def solve(message: str) -> str:
    prompt = (
        "Think step by step, show your reasoning briefly, then give the final answer. "
        "If you are unsure, say so and explain what would resolve it.\n\n"
        f"Problem: {message}"
    )
    # v1: route through the same LLM client with a reasoning prompt.
    # v2: swap to REASONING_MODEL (DeepSeek-R1-Distill) via HF Inference.
    return _chat(prompt)
