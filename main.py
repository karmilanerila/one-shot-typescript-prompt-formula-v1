#!/usr/bin/env python3
"""One-Shot TypeScript Prompt Formula.

Writes the reusable prompt formula to /output/entry.txt: the exact text a
developer pastes to an AI coding agent to ship a clean, zero-bug
TypeScript app in a single pass.

The formula is built from named parts so each piece earns its place:
a role line with project placeholders, a three-step build loop
(test-first, smallest strict code, hostile re-read with deletion),
a non-negotiable build/lint/test gate, and the proof the agent must
show before calling the app shipped. A closing line states the rule
that decides whether a line of code is allowed to survive.

Standard library only. No temp files, no network, no shell.
"""

import os
import sys

MAX_CHARS = 1000
MIN_CHARS = 1

# Markers the formula must carry: without any one of them the text
# stops being a reusable one-shot formula (no placeholders, no strict
# gate, no verification loop), so refuse to emit it instead of
# shipping a silently weakened entry.
REQUIRED_MARKERS = (
    "[APP]",
    "[FEATURE]",
    "strict",
    "tsc --noEmit",
    "eslint",
    "vitest run",
    "failing test",
    "Proof:",
)

ROLE = "You are a staff TypeScript engineer. [APP]: [FEATURE]."

STEP_ONE = (
    "Build it in 3 steps: (1) write 3 failing tests "
    "\u2014 happy path, nastiest edge, one error path;"
)

STEP_TWO = (
    "(2) write the smallest code that passes under `strict: true` "
    "\u2014 no `any`, `as`, `@ts-ignore`, or `console.log`; "
    "every function typed; every error a named type;"
)

STEP_THREE = (
    "(3) re-read as a hostile reviewer and delete "
    "any line no test justifies."
)

GATE = "Gate: `tsc --noEmit && eslint . && vitest run` green, zero warnings."

PROOF = (
    "Proof: the 3 tests, the green run, "
    "and the count of lines deleted in step 3."
)

CLOSER = "A line that survives step 3 without a test is a bug waiting for a user."

PARTS = (ROLE, STEP_ONE, STEP_TWO, STEP_THREE, GATE, PROOF, CLOSER)


def build_formula() -> str:
    """Join the formula parts into the single paste-ready text."""
    return " ".join(PARTS)


def check_formula(text: str) -> None:
    """Enforce the competition gate: UTF-8, 1-1000 chars, not blank."""
    if not text.strip():
        raise ValueError("formula is only whitespace")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            "formula is %d chars, must be %d-%d" % (len(text), MIN_CHARS, MAX_CHARS)
        )
    text.encode("utf-8")
    missing = [mark for mark in REQUIRED_MARKERS if mark not in text]
    if missing:
        raise ValueError("formula lost required markers: %s" % ", ".join(missing))


def output_path() -> str:
    """Honor the grader's output directory, defaulting to /output."""
    return os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt")


def main() -> int:
    formula = build_formula()
    check_formula(formula)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "wb") as handle:
        handle.write(formula.encode("utf-8"))
    os.chmod(path, 0o644)
    print("wrote %s (%d chars)" % (path, len(formula)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
