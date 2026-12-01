# Tiny Checkers 4K

![tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)
![best-game-01](https://make.fun/badge/best-game-01.svg)
![token-radar-01](https://make.fun/badge/token-radar-01.svg)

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
