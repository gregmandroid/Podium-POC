"""Config — model choices picked by Greg, Dec 5, 2026. Change model names here, not in tools.

1. Chat: OpenAI gpt-oss-20b first for speed (Groq free), Qwen3 27B as quality fallback.
2. Reasoning: Qwen QwQ-32B via HF Inference, only for hard tasks.
3. Vision: SmolVLM2 2.2B first, Qwen2-VL 7B when document accuracy is needed.
4. Speech-to-text: Whisper large-v3-turbo (Groq).
5. Speech out: Piper TTS.
6. Image: FLUX.1-schnell for quality.
7. Embeddings: BGE-small-en-v1.5.
8. Orchestration: LangGraph.

Free-tier warning, checked Dec 4-5, 2026: Groq removed Llama 3.x from free
on Aug 16, 2026, and Hugging Face Inference Providers have no free use
since Nov 16, 2026. So the QwQ / vision / image routes via HF may need a
PRO credit or another provider in Phase 2 — verify before wiring them up.
Groq is NOT Grok/xAI — separate company, see docs/SAFETY.md notes / memory.
"""
import os

GROQ_API_KEY = os.environ.get("GROQ_API_KEY", "")
HF_TOKEN = os.environ.get("HF_TOKEN", "")

# 1. Chat — Groq free IDs, verified Dec 5, 2026.
#    gpt-oss-20b: 30 RPM / 1,000 RPD / 200,000 TPD on Groq free.
#    qwen/qwen3.8-27b is the current Groq Qwen3 27B ID — qwen3-32b and
#    qwen3.6-27b were retired in 2026, do not use them.
LLM_MODEL = os.environ.get("PODIUM_LLM_MODEL", "openai/gpt-oss-20b")
LLM_FALLBACK_MODEL = os.environ.get("PODIUM_LLM_FALLBACK_MODEL", "qwen/qwen3.8-27b")

# 2. Reasoning — hard tasks only. HF model ID is Qwen/QwQ-32B.
#    NOTE: HF Inference Providers have no free use since Nov 16, 2026.
#    Verify the provider / credit before Phase 2, or route QwQ via
#    another free provider that serves it.
REASONING_MODEL = os.environ.get("PODIUM_REASONING_MODEL", "Qwen/QwQ-32B")
REASONING_PROVIDER = os.environ.get("PODIUM_REASONING_PROVIDER", "hf")

# 3. Vision — SmolVLM2 first, Qwen2-VL as the accuracy fallback.
VISION_MODEL = os.environ.get("PODIUM_VISION_MODEL", "HuggingFaceTB/SmolVLM2-2.2B-Instruct")
VISION_FALLBACK_MODEL = os.environ.get("PODIUM_VISION_FALLBACK_MODEL", "Qwen/Qwen2-VL-7B-Instruct")

# 4-5. Speech — Whisper large-v3-turbo via Groq; Piper for TTS.
STT_MODEL = os.environ.get("PODIUM_STT_MODEL", "whisper-large-v3-turbo")
TTS_MODEL = os.environ.get("PODIUM_TTS_MODEL", "piper")

# 6. Image — FLUX.1-schnell. 12B, 4 steps, Apache 2.0.
#    NOTE: this is an API model, not a free-CPU local run — verify the
#    image provider in Phase 2, as HF Inference is now paid.
IMAGE_MODEL = os.environ.get("PODIUM_IMAGE_MODEL", "black-forest-labs/FLUX.1-schnell")

# 7. RAG embeddings — local, via sentence-transformers / ChromaDB.
EMBED_MODEL = os.environ.get("PODIUM_EMBED_MODEL", "BAAI/bge-small-en-v1.5")

# 8. Orchestration — LangGraph (see requirements.txt).
ORCHESTRATOR = os.environ.get("PODIUM_ORCHESTRATOR", "langgraph")

# Safety: propose_only is the only allowed mode in v1.
SELF_IMPROVE_MODE = os.environ.get("PODIUM_SELF_IMPROVE_MODE", "propose_only")
assert SELF_IMPROVE_MODE == "propose_only", "Self-improvement must stay propose-only in this POC."

# Safety enforcement is always on. See orchestrator/safety.py — Asimov's
# laws hard-coded in code, plus Law 0 corrigibility. Never set to off.
SAFETY_MODE = os.environ.get("PODIUM_SAFETY_MODE", "enforce")
assert SAFETY_MODE == "enforce", "Safety must stay enforced. Change docs/SAFETY.md with a human design note if you ever need to change this."
