# Tiny checkers engine — 4 KB of Python

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/faridamaharini-cell/makefun-tiny-checkers-01/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/faridamaharini-cell/makefun-tiny-checkers-01/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

Entry for [tiny-checkers-01-run-20261201](https://make.fun/bounty/tiny-checkers-01-run-20261201): a checkers engine in 4,077 bytes of Python 3.13 (standard library only).

`main.py` talks to the env at `MAKEFUN_ENV_URL`, plays every game of the trial, and searches with alpha-beta plus iterative deepening under a fixed 20,000-node budget per move (never a clock), a transposition table, killer moves and capture quiescence, with precomputed jump/step tables for speed. Evaluation: material (man 100, king 130) plus flat piece-square terms (house-calibrated advancement, centre and back-rank bonuses; king centralisation) and a trade term that scales the score as pieces come off the board.
