# Tiny checkers engine

A deterministic 8x8 English draughts engine in one standard-library Python
file (`main.py`, 4,095 bytes) for the make.fun tiny-checkers bounty.

Negamax alpha-beta with iterative deepening to a fixed 18,000-node budget,
PVS, capture quiescence, a transposition table keyed with the no-capture
ply count, killer/TT move ordering, and root-move memoization. Evaluation:
man 100 / king 290 with piece-square tables and a material-stretch term.
No clock, no randomness, no model calls.
