# tiny-checkers

[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/y1io/tiny-checkers-y1io/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/y1io/tiny-checkers-y1io/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

A checkers engine in 4,096 bytes of Python for the
[make.fun bounty](https://make.fun/bounty/tiny-checkers-01-run-20261201):
the strongest checkers engine in 4 KB of Python.

`main.py` is the whole engine: bitboards, alpha-beta search with a
transposition table, killer moves and history ordering, quiescence through
forced captures, and iterative deepening to a fixed depth (8 plies, 9–10 in
the endgame) under a fixed 50,000-node budget per move. No clock, no
unseeded randomness, no model calls — every move is a deterministic
function of the position, so replays match move for move.
