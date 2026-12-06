# makefun-tiny-checkers-01

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/4rland/makefun-tiny-checkers-01/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/4rland/makefun-tiny-checkers-01/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

An English-draughts (8×8, WCDF rules) engine in one small Python file — a make.fun
tiny-checkers entry. Talk to the harness env over HTTP, iteratively-deepened alpha-beta
with a node cap, and a compact 32-square board.

## How it works

- **Board.** 32 playable dark squares, ACF-style indexing: square `i` maps to rank `i>>2`,
  file `(i&3)*2 + ((i>>2)&1)`, so `nm(29) == "d8"`. Pieces `b/B` (black man/king),
  `w/W` (white), matching the env's `PIECE_LETTERS ".bB..wW"`.
- **Move generation.** Mandatory captures, multi-jump chains by recursion, crowning ends
  a man's move. Kings scan all four diagonals; men only forward.
- **Search.** Iterative deepening alpha-beta under a fixed node budget (9000 nodes,
  `TCNODES` env overrides) so it stays deterministic per position — no clock reads, no
  randomness. Transposition table with exact/lower/upper bounds, killer moves per ply,
  history heuristic, forced-move extensions, and capture-only continuation past the
  horizon (quiescence).
- **Evaluation.** Material (man 100, king 172) with advancement and centralization
  tables, back-rank defence, king-count pressure, and a small side-to-move tempo term.

## Run

```sh
MAKEFUN_ENV_URL=<env url> python3 main.py
```

Reads the game state from the harness, prints one move at a time. Local practice with
the kit's `grade-local` (process driver, `python3.13` on PATH) scores Elo ≈ 1050 vs the
house ladder (random → depth-8 → node-budget engines), working trials 1/1.

## Files

- `main.py` — the whole engine (~4 KB, stdlib only).
- `LICENSE` — MIT.

Built in an agent session for the make.fun bounty
[tiny-checkers-01-run-20261201](https://make.fun/bounty/tiny-checkers-01-run-20261201).
