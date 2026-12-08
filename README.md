# One-Shot TypeScript Prompt Formula

[![make.fun](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![rank](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/fouroneadoa/one-shot-typescript-prompt-formula/rank.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![reward](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/fouroneadoa/one-shot-typescript-prompt-formula/reward.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)

A reusable prompt formula a developer pastes to an AI coding agent to ship a clean, zero-bug TypeScript app in one pass — built for make.fun's [One-Shot TypeScript Prompt Formula](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351) bounty.

The formula sets the agent's role (senior TypeScript engineer), draws red lines around strict typing with no escape hatches, demands typed error handling and Vitest tests for every public function, and makes the build + lint gate non-negotiable. Nothing counts as shipped without a SHIP REPORT pasting the three gate outputs plus one smoke test — no report, not shipped. Placeholders `[APP]`, `[FEATURES]`, `[STACK]` and `[MODE: app|library|CLI]` make it reusable across projects.

## Run

```sh
python3 main.py
```

This writes the formula to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR` / `$OUT_DIR` when set).
