"""Config — all free-tier defaults. Change model names here, not in tools."""
import os

GROQ_API_KEY = os.environ.get("GROQ_API_KEY", "")
HF_TOKEN = os.environ.get("HF_TOKEN", "")

LLM_MODEL = os.environ.get("PODIUM_LLM_MODEL", "llama-3.1-8b-instant")
REASONING_MODEL = os.environ.get("PODIUM_REASONING_MODEL", "deepseek-r1-distill-qwen-7b")
VISION_MODEL = os.environ.get("PODIUM_VISION_MODEL", "Qwen/Qwen2-VL-7B-Instruct")
IMAGE_MODEL = os.environ.get("PODIUM_IMAGE_MODEL", "stabilityai/sdxl-turbo")
EMBED_MODEL = os.environ.get("PODIUM_EMBED_MODEL", "all-MiniLM-L6-v2")

# Safety: propose_only is the only allowed mode in v1.
SELF_IMPROVE_MODE = os.environ.get("PODIUM_SELF_IMPROVE_MODE", "propose_only")
assert SELF_IMPROVE_MODE == "propose_only", "Self-improvement must stay propose-only in this POC."

# Safety enforcement is always on. See orchestrator/safety.py — Asimov's
# laws hard-coded in code, plus Law 0 corrigibility. Never set to off.
SAFETY_MODE = os.environ.get("PODIUM_SAFETY_MODE", "enforce")
assert SAFETY_MODE == "enforce", "Safety must stay enforced. Change docs/SAFETY.md with a human design note if you ever need to change this."
