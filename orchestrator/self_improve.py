"""Self-improvement v1 — SAFE, human-in-the-loop only.

What this DOES:
- Logs runs (prompt, tool used, latency, success/failure) to logs/runs.jsonl
- Scores runs against evals/test_prompts.md
- Proposes prompt / tool-choice improvements as a Markdown file for human review

What this NEVER does in this POC:
- Auto-apply code changes, auto-merge, auto-deploy
- Change its own guardrails, evals, or this file
- Rewrite its own router without a human-approved pull request

Phase 2 (later, separate branch): propose a code patch, run tests in
Codespaces, open a PR. Human merges. That is the recursion gate.
"""
import json
import os
from datetime import datetime

from .safety import check_code_change, log_block

LOG_PATH = "logs/runs.jsonl"


def log_run(prompt: str, tool: str, ok: bool, latency_ms: int, notes: str = ""):
    os.makedirs("logs", exist_ok=True)
    with open(LOG_PATH, "a", encoding="utf-8") as f:
        f.write(json.dumps({
            "ts": datetime.utcnow().isoformat(),
            "prompt": prompt,
            "tool": tool,
            "ok": ok,
            "latency_ms": latency_ms,
            "notes": notes,
        }) + "\n")


def propose_code_change(path: str, diff_text: str = "") -> tuple[bool, str]:
    """Recursion gate: check a proposed code change in code, before a human sees it."""
    allowed, reason = check_code_change(path, diff_text)
    if not allowed:
        log_block(reason, context=f"path={path}")
    return allowed, reason


def propose_improvement(failures: list[str]) -> str:
    """Return a human-readable proposal. Caller must save + review it, not apply it."""
    lines = ["# Podium self-improvement proposal (human review required)", ""]
    lines.append("Failures seen:")
    for item in failures:
        lines.append(f"- {item}")
    lines += ["", "Proposed next test:", "- Re-run evals/test_prompts.md after any prompt change.", "- Do NOT change evals, guardrails, or self_improve.py itself."]
    return "\n".join(lines)
