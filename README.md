# tiny-checkers-01-run-20261201

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Vikkry88/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/Vikkry88/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A bitboard alpha-beta checkers engine in 4 KB of Python: transposition table, killer and history move ordering, iterative deepening to a fixed node budget, capture extension past the search horizon, and a tuned piece-square evaluation (man 100, king 280, advancement, centre and back-rank terms, plus a trade bonus that grows as pieces come off). It talks to the make.fun env over HTTP, searches to a fixed node count per move — never a clock — so every trial replays move for move.

Local practice trials (kit's env + scorer, fresh house seed each run): Elo 1031 (trial-3) and 1017 (trial-2) for the submitted configuration; earlier tuning runs ranged 1000–1119. Thinking uses roughly 170–270 s of the 360 s trial clock; no game lost on time in the final configuration. Deterministic: fixed node budgets only, no clock reads, no randomness.

## Run it

```sh
MAKEFUN_ENV_URL=$MAKEFUN_ENV_URL python3 main.py
```

---

Entered on [make.fun](https://make.fun/?ref=kt7mwy3x&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards
