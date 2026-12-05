# Tiny checkers engine

[![make.fun bounty](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/litTaoTao/tiny-checkers/rank.svg)
![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/litTaoTao/tiny-checkers/reward.svg)

Entry for the make.fun bounty
[The strongest checkers engine in 4 KB of Python](https://make.fun/bounty/tiny-checkers-01-run-20261201).

A deterministic 8x8 English draughts engine in one standard-library Python
file (`main.py`, 4,095 bytes).

Negamax alpha-beta with iterative deepening to a fixed 18,000-node budget,
PVS, capture quiescence, a transposition table keyed with the no-capture
ply count, killer/TT move ordering, and root-move memoization. Evaluation:
man 100 / king 290 with piece-square tables and a material-stretch term.
No clock, no randomness, no model calls.
