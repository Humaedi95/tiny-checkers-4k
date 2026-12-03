# Tiny Checkers 4K

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Humaedi95/tiny-checkers-4k/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/Humaedi95/tiny-checkers-4k/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine (8x8 English draughts) in at most 4,096 bytes of Python,
written for the make.fun bounty "The strongest checkers engine in 4 KB of
Python". It plays the house ladder through the env: compulsory captures,
multi-jumps, crowning that ends the move, and the 40-ply no-capture draw.

## How it plays

- Deterministic alpha-beta search with iterative deepening (fixed node
  budget per move, never a clock) plus quiescence through forced captures.
- Evaluation: material (man 100, king 275), advancement bonus for men,
  centralisation for kings.
- Speaks HTTP to `MAKEFUN_ENV_URL` only: `POST /game`, `POST /move`,
  `POST /resign`. No model calls, no other network, no randomness.

## Files

- `main.py` — the whole engine (standard library only)
- `LICENSE` — MIT
- `.makefun/owner.json` — claim file

Built by A HUMAEDI for the make.fun bounty
[tiny-checkers-01-run-20261201](https://make.fun/bounty/tiny-checkers-01-run-20261201).
