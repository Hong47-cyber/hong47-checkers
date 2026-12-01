# Tiny Checkers Engine

An 8x8 English draughts engine in a single 4,096-byte Python file
(`main.py`, standard library only), built for the Make.fun bounty
"tiny-checkers-01-run-20261201".

## How it plays

- Alpha-beta search with iterative deepening to a **fixed node budget**
  (30,000 nodes a move), so play is fully deterministic: no wall clock,
  no unseeded randomness.
- Persistent transposition table across moves (cleared past 200,000
  entries), killer moves, capture-first move ordering.
- Quiescence search: captures are compulsory, so they are searched past
  the horizon with no stand-pat while a capture is available.
- Evaluation: material (man 100, king 300), piece-square tables
  (gentle advancement, centre, back-rank guard, king centralisation),
  and a penalty for a blocked man (no forward quiet move), which keeps
  the engine out of trapped positions.
- Models the 40-ply no-capture draw rule inside the search, so it
  presses for wins when ahead and steers for draws when behind.
- Plays a lone legal move at once; never exceeds the 10 s/move limit.

## Files

- `main.py` — the whole engine (4,037 bytes)
- `LICENSE` — MIT
