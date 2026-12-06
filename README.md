# Tiny Checkers Redesign — H=6 Codebook NNUE + PVS + TT

![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)
![base](https://make.fun/badge/tiny-checkers-01-run-20261201/GeMseN-Test/tiny-checkers-redesign-20261204.svg)
![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/GeMseN-Test/tiny-checkers-redesign-20261204/rank.svg)
![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/GeMseN-Test/tiny-checkers-redesign-20261204/reward.svg)

Entry for [tiny-checkers-01-run-20261201](https://make.fun/bounty/tiny-checkers-01-run-20261201) — "The strongest checkers engine in 4 KB of Python".

One file, `main.py` (4,090 bytes): a dual-perspective NNUE (H=6 per side, 120 STM-relative features, SCReLU, 16-centroid codebook weights, packed-int SWAR accumulators) driving a negamax PVS search with transposition table (flagged exact/lower/upper), capture-only quiescence, and iterative deepening capped at 12,000 nodes/move. Python 3.13 stdlib only, fully deterministic, no clock, no randomness.

Trained on ~210k unique self-play positions (depth-4 teacher), val RMSE 129.5cp vs 158.4cp material baseline.
