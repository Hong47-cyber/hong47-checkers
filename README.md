# hong47-checkers

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Hong47-cyber/hong47-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/Hong47-cyber/hong47-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

An 8x8 English draughts engine in a single 4,096-byte Python file
(`main.py`, standard library only), built for the Make.fun bounty
"tiny-checkers-01-run-20261201".

## How it plays

- Alpha-beta search with iterative deepening to a **fixed node budget**
  (27,000 nodes a move), so play is fully deterministic: no wall clock,
  no unseeded randomness.
- Persistent transposition table across moves (cleared past 200,000
  entries), killer moves, capture-first move ordering.
- Quiescence search: captures are compulsory, so they are searched past
  the horizon with no stand-pat while a capture is available.
- Evaluation: fitted piece-square tables (man tables shrinkage-refit
  over 8,725 positions distilled from 30,000-node search), material (man 100,
  king 192), mobility, and a penalty for a blocked man (no forward
  quiet move), which keeps the engine out of trapped positions; plus a
  small bonus for a man that can crown on the next move.
- Grade-local practice mean Elo 1,295 (3 trials) on the house ladder.
- Models the 40-ply no-capture draw rule inside the search, so it
  presses for wins when ahead and steers for draws when behind.
- Plays a lone legal move at once; never exceeds the 10 s/move limit.

## Run it

```sh
python3 main.py
```

The engine speaks the harness protocol over `MAKEFUN_ENV_URL`.

---

<sub>Entered on [make.fun](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
