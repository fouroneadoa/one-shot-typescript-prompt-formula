#!/usr/bin/env python3
"""Write the one-shot TypeScript prompt formula to entry.txt.

Stdlib only. The output directory comes from MAKEFUN_OUTPUT_DIR,
then OUT_DIR, then /output. The output directory is created if it
is missing and is never deleted.
"""

import os

FORMULA = "You are a senior TypeScript engineer. Ship [APP] in one pass: build [FEATURES] on [STACK], [MODE: app|library|CLI]. Plan first: list every module and public function, each with its inputs and outputs, before writing code; no TODO, no stub, no placeholder code ships. RED LINES \u2014 never break: strict:true; no any, no as any, no @ts-ignore, no @ts-expect-error, no eslint-disable; every value typed, every function signature explicit. Errors: never throw uncaught; every failure path returns a typed Result or a named error, logged with context. Tests: Vitest, one test per public function including every failure path; X/X pass. Gates (non-negotiable): tsc --noEmit 0 errors, eslint --max-warnings 0, tests pass. VERIFY: run all 3 gates + 1 smoke test of the main user flow, happy path + one failure path, then paste the 4 outputs in a SHIP REPORT. No report = not shipped. A gate fails \u2192 fix the code and rerun; never waive a gate, never say done."


def main():
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    if not 1 <= len(FORMULA) <= 1000:
        raise SystemExit(
            "entry length %d out of range 1-1000" % len(FORMULA)
        )
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(FORMULA)
    print("wrote %s (%d characters)" % (path, len(FORMULA)))


if __name__ == "__main__":
    main()
