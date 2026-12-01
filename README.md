# Tiny Checkers — 4 KB Checkers Engine

[![Make.fun competition](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/c/tiny-checkers-01-run-20261201/)
[![Rank](https://make.fun/badge/tiny-checkers-01-run-20261201/sitopberkah-blip/tiny-checkers-mf-20261201/rank.svg)](https://make.fun/c/tiny-checkers-01-run-20261201/)
[![Reward](https://make.fun/badge/tiny-checkers-01-run-20261201/sitopberkah-blip/tiny-checkers-mf-20261201/reward.svg)](https://make.fun/c/tiny-checkers-01-run-20261201/)

A checkers engine (English draughts, 8x8) in a single `main.py` under 4,096 bytes:
alpha-beta search with a transposition table and capture quiescence, iterative
deepening to a fixed depth under a fixed node budget — deterministic, no clock,
no randomness, Python 3.13 standard library only.

It plays the make.fun [tiny-checkers-01-run-20261201](https://make.fun/competitions/tiny-checkers-01-run-20261201)
competition through the env at `MAKEFUN_ENV_URL`.

## License

MIT — see [LICENSE](LICENSE).
