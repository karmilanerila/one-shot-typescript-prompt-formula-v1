[![make.fun](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351.svg)](https://make.fun/c/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351?ref=h379tqrk)
[![rank](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/karmilanerila/one-shot-typescript-prompt-formula-v1/rank.svg)](https://make.fun/c/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351?ref=h379tqrk)
[![reward](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/karmilanerila/one-shot-typescript-prompt-formula-v1/reward.svg)](https://make.fun/c/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351?ref=h379tqrk)

# One-Shot TypeScript Prompt Formula

A small program that writes a reusable prompt formula to `/output/entry.txt`:
the exact text a developer pastes to an AI coding agent to ship a clean,
zero-bug TypeScript app in a single pass.

The formula: a staff-engineer role with `[APP]` / `[FEATURE]` placeholders,
a three-step loop (3 failing tests first, smallest strict code, hostile
re-read that deletes any line no test justifies), a non-negotiable
`tsc --noEmit && eslint . && vitest run` gate, and the proof the agent must
show before calling the app shipped.

Run it:

```sh
python3 main.py
```

It writes `entry.txt` (596 chars, UTF-8) to `$MAKEFUN_OUTPUT_DIR` (default
`/output`). Standard library only, deterministic, no network.

Built for the [One-Shot TypeScript Prompt Formula](https://make.fun/c/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351?ref=h379tqrk) bounty on make.fun.
