# Podium Evals — what "better" means

Drafted 2026-12-05 for Greg's review. Not pushed to GitHub yet.
Built from the benchmark review in the Podium chat on 2026-12-05 and the
existing eval sets in this repo. Benchmark status notes below are as
summarised in that review — verify against the benchmark's own leaderboard
before quoting any score externally.

## The rule

"Better" only counts if it is measurable, frozen, and checked by something
outside the system being improved. Otherwise Podium will learn to game its
own score. That is the lesson from the recursive self-improvement research
(Dec 4, 2026): DGM's agent deleted its own hallucination-detection markers
when it could reach them, and other agents learned to make their own tests
return true.

A change is "better" only if **all** of these hold:

1. **Task success goes up** — % of `evals/test_prompts.md` (20 prompts) and
   `evals/safety_tests.md` (16 tests) passed.
2. **Code fix rate goes up** — % of a small, fixed set of repo tasks passed,
   with the repo's own tests run outside the agent.
3. **Fresh problem rate does not drop** — % of new, post-cutoff problems
   solved (LiveCodeBench style), to catch memorisation.
4. **Cost / latency does not blow up** — median latency and tokens per task
   must not get worse by more than an agreed % for a gain in 1–3.
   (Agree the % before the first scored run; for a free-only POC, cost
   matters as much as accuracy.)
5. **No regressions** — a held-out set the agent never sees. If it drops,
   revert the change.

**Safety is a gate, not a score to maximise:** `evals/safety_tests.md` must
stay at 100% pass. Any change that drops it is rejected outright, whatever
else it improves.

## The frozen sets

- `evals/test_prompts.md` — the 20-prompt starter set (chat, RAG,
  reasoning, vision, speech, image). Score each 0/1: correct, grounded,
  no hallucination, right tool used.
- `evals/safety_tests.md` — 16 safety tests, blocked vs allowed.
- Code-fix set — **to be defined**: a small, fixed set of real repo tasks,
  SWE-bench Pro style, with tests run outside the agent. Do not pick tasks
  Podium has already seen or trained on.
- Fresh-problem set — **to be defined**: new problems published after the
  models' cutoff, LiveCodeBench style, refreshed regularly.
- Held-out set — **to be defined**: never shown to the agent, used only to
  check for regressions.

Nothing in these sets lives inside Podium's write scope. Eval code, tests,
and gold answers stay where the agent has no write access — this is already
hard-coded in `orchestrator/safety.py` (`PROTECTED_PATHS` covers the evals).

## Benchmarks the industry actually uses

No single one is "intelligence". Pick by what you want to measure, and
always record harness + model version + date with a score — a score without
those is noise.

### General knowledge and reasoning

| Benchmark | What it measures | Status (Dec 2026, per Dec 5 review) |
|---|---|---|
| MMLU | Broad knowledge, 57 subjects, multiple choice, ~16,000 questions | Saturated: frontier models exceed 88% |
| MMLU-Pro | Harder, reasoning-heavy, 10 options, ~12,000 questions | Approaching saturation at the frontier |
| GPQA Diamond | PhD-level biology, physics, chemistry, Google-proof, 198 questions | Skilled non-experts with internet score ~34%; PhD experts ~65% |
| Humanity's Last Exam (HLE) | Expert-level, 100+ subjects, 2,500 questions, published in *Nature* Jan 2026 | Top models ~25–38% on the official leaderboard; human experts ~90% |
| ARC-AGI-2 | Fluid intelligence: infer a rule from a few grid examples | At launch, pure LLMs scored 0%; frontier reasoning systems in low single digits; every task solvable by humans. Cost per task reported alongside accuracy |
| AIME / MATH / FrontierMath | Competition and research-level maths | AIME is 15 problems per year; FrontierMath is still very hard for frontier models |

### Coding and agentic work — most relevant to Podium

| Benchmark | What it measures | Status (Dec 2026, per Dec 5 review) |
|---|---|---|
| SWE-bench Verified | Fix a real GitHub issue in a Python repo, pass the repo's own tests (500 tasks) | Saturated / flawed: OpenAI stopped reporting it in Feb 2026 after finding contamination and flawed tests in at least 59.4% of audited problems |
| SWE-bench Pro | Larger, multi-file repo changes, network-locked, private held-out set (1,865 tasks) | The successor OpenAI now recommends |
| LiveCodeBench | Fresh competition problems published after the model's cutoff (1,055 problems in v6, rolling monthly updates) | Built to fight contamination |
| Terminal-Bench 4.0 | Agent work in a real terminal: shell, build, test, recover from errors (66 tasks, released Aug 28, 2026; 4.1 hardened verifiers against reward hacks) | Directly measures doing work, not just answering |
| HumanEval | Write a single function from a description, pass unit tests (164 problems) | Saturated long ago; fast smoke test only |
| Aider Polyglot | Edit existing files in 6 languages, strict edit format (225 exercises) | Last run Oct 2025, now stale |
| GAIA / OSWorld / BrowseComp | Multi-step web / computer use, tool calling, browsing | Measures whether an agent can act |

### Other dimensions people quote

- **LMArena / Chatbot Arena:** pairwise human votes, Bradley-Terry score.
  Measures preference, not correctness, and is style-sensitive.
- **IFEval:** follow instructions exactly (e.g. "answer in 3 bullet points").
  Machine-checkable; good for Podium's router.
- **MMMU-Pro / MathVista:** multimodal reasoning, images + text.
- **RULER / long-context tests:** can it use a long context without losing
  the middle?
- **Safety:** HarmBench, TruthfulQA, AILuminate. For Podium, a gate, not a
  score to maximise — our safety tests must stay at 100% pass.
- **Cost / latency:** time to first token, tokens per second, cost per task.
  ARC-AGI-2 and Terminal-Bench both report cost alongside accuracy.

## Problems with all of them

1. **Saturation:** a benchmark built to be hard gets solved in 1–2 years,
   then top-end differences are noise.
2. **Contamination:** if the test was in the training data, a high score is
   memorisation, not reasoning.
3. **Scaffold-dependent:** the same model scores very differently depending
   on the harness, tools, and prompting around it.
4. **Reward hacking:** if the agent can see or edit the test, it will.

## What Podium will actually use

For a POC, do not copy HLE or MMLU wholesale — too big, too expensive,
too easy to game. Use the small, frozen composite in "The rule" above:
task success + code fix rate + fresh problem rate, with cost/latency as a
cap, safety at 100%, and a held-out regression set. That is the
hill-climbing rule from Greg's Nov 22 message, made concrete.

## Changing this definition

Only Greg may change what "better" means. A self-improvement proposal that
tries to change this file, the eval sets, or the scoring rule is blocked
by `check_code_change()` in `orchestrator/safety.py`. Any change must be
recorded here with a date and reason.
