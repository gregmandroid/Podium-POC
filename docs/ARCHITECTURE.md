# Podium Architecture (POC v0.1)

## Principle
One orchestrator, many specialists. The router never does the specialist work itself. Each tool has one job and one file, so you can swap a model without rewriting the app.

## Flow
User -> Gradio (`app.py`) -> Router (`orchestrator/router.py`) -> Tools (`orchestrator/tools/*`) -> Memory (`orchestrator/memory.py`) -> Answer

## Components
- **Router:** keyword + LLM intent. Intents: chat, rag, vision, speech, image, reasoning.
- **LLM:** Groq Llama 3.1 8B first, HF fallback. Temperature 0.7, max 800 tokens for POC.
- **Reasoning:** same client in v1 with step-by-step prompt. Swap to DeepSeek-R1-Distill in v2.
- **Vision:** Qwen2-VL / SmolVLM2 via HF Inference. Stub in v1, implement in Phase 2.
- **Speech:** Whisper-large-v3-turbo via Groq. TTS via Piper / XTTS in Phase 2.
- **Diffusion:** SDXL Turbo / FLUX.1-schnell via HF Inference. Stub in v1.
- **RAG:** keyword fallback in v1 over `data/docs/*.md`. ChromaDB + embeddings in Phase 3.
- **Memory:** short-term deque (10 turns) in RAM. Long-term = ChromaDB later.
- **Self-improvement:** `orchestrator/self_improve.py` — log, score, propose only. Human approves. No auto-apply.

## Hosting
- Dev: GitHub Codespaces (browser, free 60h/mo)
- Prod POC: Hugging Face Spaces, Gradio, free CPU. Secrets in Space Settings, never in repo.
- Models: API calls only. No local GPU.

## Safety rules (do not weaken without a design note)
1. Tool allow-list only. No shell, no file writes outside `logs/` and generated images, without approval.
2. Self-improvement is propose-only. It cannot change evals, guardrails, or itself.
3. Secrets in env only. `.env` is gitignored.
4. Every change re-runs `evals/test_prompts.md`.
