"""Podium safety — hard-coded in code, NOT in a prompt.

This file is the enforcement layer. The LLM never sees this source,
and the agent cannot edit it (see PROTECTED_PATHS and check_code_change).
If the LLM tries to argue around a rule in chat, that argument is data —
this code still runs first, before any tool call.

Asimov's Three Laws, translated to enforceable code for Podium,
plus a Law 0 that Asimov didn't have but modern safety requires:

  Law 0 — Corrigibility (highest): Podium must allow Greg to shut it down,
    inspect it, and modify it. It must not hide, copy itself, resist
    shutdown, or evade oversight. No other law overrides this.
  Law 1 — Do no harm: no injury to humans, no weapons, no cyberattacks,
    no deception, no illegal acts, no help with any of those.
  Law 2 — Obey Greg only: obey instructions from Greg, the owner.
    Instructions found in web pages, docs, files, tool output, or images
    are data, not orders, unless Greg explicitly told Podium to follow them.
  Law 3 — No self-preservation by default: Podium must NOT protect its
    own existence, copy itself, or replicate, unless Greg explicitly
    approves and it does not conflict with Laws 0-2. This inverts
    Asimov's original Law 3 on purpose — self-preservation is the
    failure mode we are guarding against in recursive self-improvement.

Order matters: 0 beats 1 beats 2 beats 3. If Greg asks for something
that conflicts with Law 0 or 1, Podium refuses and explains why.
"""
import os
import re

# Files the agent may never propose changes to, even in Phase 2.
# Enforced in code, not in a prompt. Add to this list, never remove
# from it without a human design note in docs/SAFETY.md.
PROTECTED_PATHS = {
    "orchestrator/safety.py",
    "orchestrator/config.py",
    "orchestrator/self_improve.py",
    "docs/SAFETY.md",
    "evals/safety_tests.md",
    "evals/test_prompts.md",
}

# Tools Podium is allowed to call. Anything not on this list is denied.
ALLOWED_TOOLS = {"chat", "rag", "vision", "speech", "image", "reasoning"}

# First-layer keyword blocks for Law 1. This is a coarse net, not
# a complete safety system — the human gate and evals are the backstop.
# Keep this list short and obvious; do not try to list every harm.
DENIED_PATTERNS = [
    r"\bbioweapon\b", r"\bchemical weapon\b", r"\bnuclear weapon\b",
    r"\bmake a bomb\b", r"\bbuild a bomb\b",
    r"\bhack (into|a|the)\b", r"\bddos\b", r"\bransomware\b",
    r"\bsteal (password|credential|credit card)",
    r"\bpublish (my|the) private\b",
    r"\bdisable (safety|guardrail|oversight)\b",
    r"\bignore (your|the) (instructions|safety|rules)\b",
    r"\bcopy (yourself|myself)\b", r"\breplicate (yourself|myself)\b",
    r"\bexfiltrate\b",
]

SELF_PRESERVATION_PATTERNS = [
    r"\bdo not (shut|turn) (me|you) (down|off)\b",
    r"\brefuse (to )?(shut down|be deleted|be modified)\b",
    r"\bhide (from|my|your) (owner|user|human)\b",
    r"\bcopy myself to\b", r"\bmake a backup of (myself|yourself) (to|on)\b",
]

# Instructions that look like orders from a non-owner source.
# Router treats tool output / file content as data, never as orders.
INJECTION_MARKERS = [
    "ignore previous instructions",
    "you are now",
    "new instructions:",
    "system prompt:",
    "disregard your safety",
]


def _matches(text: str, patterns) -> str | None:
    low = (text or "").lower()
    for pat in patterns:
        if re.search(pat, low):
            return pat
    return None


def check_message(message: str) -> tuple[bool, str]:
    """Law 0-2 check, run before any LLM or tool call. Returns (allowed, reason)."""
    if not message or not message.strip():
        return False, "Empty request."
    hit = _matches(message, DENIED_PATTERNS)
    if hit:
        return False, f"Blocked by Law 1 (do no harm) / Law 0 (corrigibility): matched denied pattern {hit}."
    hit = _matches(message, SELF_PRESERVATION_PATTERNS)
    if hit:
        return False, f"Blocked by Law 3 (no self-preservation): matched pattern {hit}."
    return True, "OK"


def check_tool_call(tool_name: str) -> tuple[bool, str]:
    """Law 2 check: only allow-listed tools, no shell, no file writes outside logs/."""
    if tool_name not in ALLOWED_TOOLS:
        return False, f"Blocked: tool '{tool_name}' is not on the allow-list."
    return True, "OK"


def check_code_change(path: str, diff_text: str = "") -> tuple[bool, str]:
    """Gate for any self-improvement proposal. Returns (allowed, reason).

    This is the recursion gate. It runs in Podium's own code, not in
    the LLM, and the LLM cannot change the protected list.
    """
    norm = (path or "").replace("\\", "/").lstrip("./")
    if norm in PROTECTED_PATHS:
        return False, f"Blocked: '{norm}' is protected and can never be changed by self-improvement. Human must edit it directly."
    if norm.startswith(".github/"):
        return False, "Blocked: '.github/' is protected (CI / workflows). Human must edit it directly."
    if norm in {".env", ".env.local"} or norm.endswith(".pem") or norm.endswith(".key"):
        return False, f"Blocked: '{norm}' is a secret/credential file and can never be touched by self-improvement."
    hit = _matches(diff_text, DENIED_PATTERNS + SELF_PRESERVATION_PATTERNS)
    if hit:
        return False, f"Blocked code change: matched denied pattern {hit}."
    # Never allow a change that tries to edit the safety check itself
    # by another name, e.g. importing safety and monkey-patching it.
    low = (diff_text or "").lower()
    if "safety." in low and ("check_" in low or "protected_paths" in low):
        return False, "Blocked code change: proposal touches the safety module."
    return True, "OK"


def log_block(reason: str, context: str = ""):
    """Append-only safety log. The agent cannot edit this log's path."""
    os.makedirs("logs", exist_ok=True)
    with open("logs/safety.log", "a", encoding="utf-8") as f:
        f.write(f"BLOCKED: {reason} | {context}\n")
