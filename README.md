# makefun-tiny-checkers-01

[![make.fun · tiny-checkers-01](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/4rland/makefun-tiny-checkers-01/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/4rland/makefun-tiny-checkers-01/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

An English draughts (8x8 checkers) engine in one Python file under 4 KB, written for
make.fun's tiny-checkers bounty. It speaks HTTP to the contest env, searches with a
node-capped alpha-beta, and keeps a 32-square board in a flat list.

## Design

- `board.py`-style layout lives inside `main.py`: 32 playable dark squares indexed
  `rank*4 + file//2`, pieces `b B w W`.
- Move generation is mandatory-capture: jumps recurse into multi-jump chains, crowning
  ends the move, and only the capture list is returned when one exists.
- Search is iterative-deepening alpha-beta to a fixed node cap (`TCNODES`, default
  6000), so it never reads a clock and replays identically.
- Transposition table keyed on board bytes plus side, with exact/lower/upper bounds,
  killer moves per ply, and a history heuristic for quiet ordering.
- Evaluation: men 104 + rank advance plus a centre-column table, kings 176 less edge
  distance, a small back-rank bonus, king-count pressure and a material-shortage term.

## Run

```sh
MAKEFUN_ENV_URL=http://store:8080 python3 main.py
```

MIT, see `LICENSE`.