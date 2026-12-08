#!/usr/bin/env python3
"""Write the one-shot TypeScript prompt formula to /output/entry.txt."""

import os

FORMULA = """You are a senior TypeScript engineer building [APP] from scratch in one pass. Stack: [STACK]. Ship [FEATURES], nothing more, nothing less.

Non-negotiable:
- Strict mode on. Every value typed. No any, no as casts, no @ts-ignore, no @ts-expect-error.
- Every boundary handles errors explicitly, with Result types or try/catch. Never swallow an error or leave an empty catch.
- One module, one job. No dead code, no TODOs, no placeholders.
- A test for every module, covering the happy path and each failure path.

Before you call it shipped, run typecheck, lint, tests, and build. Fix every failure and repeat the gate until all four are green, then show the command log and results as proof. Never claim it is done without that proof.

Short form: build [APP] on [STACK] with strict typing, no escape hatches, explicit errors, tests per module, and a green typecheck, lint, test, and build gate, with logs as proof.
"""

def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(FORMULA)
    os.chmod(path, 0o644)

if __name__ == "__main__":
    main()
