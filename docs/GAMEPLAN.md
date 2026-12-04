# Podium Gameplan — free, personal POC

## Goal
A personal orchestrator that can chat, reason, see, hear, generate images, and search your own docs — built from open models, hosted free, with a safe path to self-improvement later.

## Phase 0 — Setup (1 evening)
- [ ] Create GitHub repo `podium-poc` (private to start), push this scaffold
- [ ] Get Groq + HF free keys, add to Codespaces secrets / `.env`
- [ ] Open in Codespaces, `pip install -r requirements.txt`, `python app.py`

## Phase 1 — MVP orchestrator (week 1)
- [ ] Chat + RAG work end to end on HF Spaces
- [ ] Router handles chat vs rag correctly on 10 test prompts

## Phase 2 — Modalities, one at a time (weeks 2-3)
- [ ] Whisper speech-to-text
- [ ] Vision describe
- [ ] Image generation
- Each: implement one tool file, test, commit. Do not do all three at once.

## Phase 3 — Memory + agents (week 4)
- [ ] ChromaDB RAG replaces keyword fallback
- [ ] Add researcher + builder/reviewer sub-agents, orchestrator stays boss

## Phase 4 — Polish (week 5)
- [ ] Better Gradio UI, example prompts, latency/cost log
- [ ] Run full 20-prompt eval set, fix regressions

## Phase 5 — Self-improvement v1 (weeks 6-7)
- [ ] Log runs, score vs evals, propose prompt/tool improvements
- [ ] Human approves, version the prompt, re-run evals

## Phase 6 — Self-improvement v2 (later, separate branch)
- [ ] Propose small code patch, run tests in Codespaces, open PR
- [ ] Human merges. No auto-merge, no auto-deploy, no self-edit of guardrails/evals.

## Name note
"Podium" is also already a major brand — Podium.com / Podium Inc., with an AI Employee for local businesses. This is a personal POC codename only, repo `podium-poc`, private. Rename before any public launch. Previous codename Maestro was worse — Kinaxis Maestro, iQor Maestro AI, and RunMaestro.ai, an open-source AI agent orchestrator.
