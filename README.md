# Podium — Personal Agentic Orchestrator (POC)

> **Name warning:** "Podium" is also already a major brand — Podium.com / Podium Inc., a customer-communication platform for local businesses with an "AI Employee" that answers calls, texts and chats, qualifies leads and books appointments. It is described as a trademark of its owner and used by 60,000+ businesses.
>
> This repo is a **personal, non-commercial proof-of-concept only, codenamed Podium**. Keep it private as `podium-poc`, or rename it before any public launch. Suggested safer renames if you go public: `Baton`, `Conductor`, `Lectern`.
>
> Do not use this name for a product, company, or public launch without a trademark check. The previous codename, Maestro, was worse — Kinaxis Maestro, iQor Maestro AI, Genpact AI Maestro, and RunMaestro.ai, an open-source AI agent orchestrator.

Podium is a free, open-source-based orchestrator. One chat UI routes work to the right specialist model:

- **LLM chat** — Llama 3.1 8B / Qwen2.5 via Groq or Hugging Face (free tier)
- **Reasoning** — DeepSeek-R1-Distill-Qwen-7B, only for hard tasks
- **Vision-language** — Qwen2-VL / SmolVLM2 via Hugging Face Inference
- **Speech & audio** — Whisper for speech-to-text, Piper / Coqui XTTS for speech out
- **Diffusion** — SDXL Turbo / FLUX.1-schnell for images
- **RAG & memory** — local embeddings + ChromaDB, docs live in `data/docs/`

No local GPU, no heavy install. Code in GitHub Codespaces in the browser, host on Hugging Face Spaces (free CPU tier).

## Quick start — no laptop install

1. Create a GitHub repo from this scaffold (see below).
2. Get free API keys:
   - Groq: https://console.groq.com — free tier, fast Llama/Qwen + Whisper
   - Hugging Face: https://huggingface.co/settings/tokens — free Inference Providers
3. Open the repo in GitHub Codespaces (browser, 60 free hrs/month).
4. Copy `.env.example` to `.env` and add keys. Never commit `.env`.
5. Run:
   ```bash
   pip install -r requirements.txt
   python app.py
   ```
6. Deploy to Hugging Face Spaces: create a Space, choose Gradio, connect this GitHub repo. Add keys in Space Settings > Secrets as `GROQ_API_KEY` and `HF_TOKEN`.

## How it works

```
User (text / voice / image)
  -> app.py (Gradio UI)
  -> orchestrator/router.py (intent + planner)
  -> orchestrator/tools/* (one tool per capability)
  -> orchestrator/memory.py (short-term + ChromaDB long-term)
  -> answer (text / speech / image)
```

See `docs/ARCHITECTURE.md` and `docs/GAMEPLAN.md` for the full plan.

## Self-improvement — safe by design

Phase 1 (in this scaffold): logging + evals + prompt proposals. Human approves every change.

Phase 2 (later, not enabled): code-patch proposals in a separate branch, tests in Codespaces, pull request for human review. No auto-merge, no auto-deploy, and the system **cannot** change its own guardrails, evals, or safety checks. See `orchestrator/self_improve.py`.

## Project layout

```
app.py                          # Gradio UI, entry point
orchestrator/
  config.py                     # env, model names, free-tier defaults
  router.py                     # intent routing + planning
  memory.py                     # short-term + long-term memory
  self_improve.py               # v1: log, score, propose prompt improvements
  tools/
    llm.py                      # Groq / HF chat
    reasoning.py                # reasoning model, hard tasks only
    vision.py                   # vision-language
    speech.py                   # Whisper STT + TTS stub
    image.py                    # diffusion image generation
    rag.py                      # ChromaDB RAG over data/docs/
evals/
  test_prompts.md               # 20-prompt eval set, run after every change
data/docs/                      # your RAG source docs (Markdown)
docs/
  ARCHITECTURE.md
  GAMEPLAN.md
```

## Costs

Target: **$0** for personal POC.
- Groq free tier, HF Inference free tier, GitHub Codespaces 60h/mo, HF Spaces free CPU.
- Free tiers have rate limits and Spaces sleeps when idle. That's expected for a POC.

## License

MIT — see `LICENSE`. This covers *this code*, not the "Podium" name.
