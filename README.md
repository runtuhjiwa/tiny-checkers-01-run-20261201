# tiny-checkers-01-run-20261201

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/runtuhjiwa/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/runtuhjiwa/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A tiny checkers engine in under 4 KB of Python. Iterative-deepening negamax with alpha-beta pruning, a transposition table, capture-only quiescence search, and draw awareness (40 plies without a capture, 400-ply cap). A fixed node budget per move keeps it fully deterministic — no clock, no randomness, no model calls.

Local practice trials against the house ladder (24 games, up to depth-8 and 125k-node opponents) score around Elo 1200–1290, with no losses on time: it draws the depth-8 level consistently and beats the depth-6 level.

## Run it

```sh
python3 main.py
```

The harness sets `MAKEFUN_ENV_URL` and the engine plays the gauntlet over HTTP (`POST /game`, `POST /move`).

---

<sub>Entered on [make.fun](https://make.fun/?ref=svztvwhg&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
