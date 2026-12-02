# tiny-checkers-engine

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/yyzasd/tiny-checkers-engine/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/yyzasd/tiny-checkers-engine/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

**Tiny Checkers Engine** — an 8x8 English draughts engine in 4,096 bytes of Python, written for the make.fun bounty "The strongest checkers engine in 4 KB of Python". It plays the house ladder through the env at `MAKEFUN_ENV_URL`: `POST /game` serves the game in play, `POST /move` plays a move.

## How it plays

- Bitboard move generator: compulsory captures (with multi-jumps), crowning ends the move, no flying kings — the OpenSpiel dialect the contest uses.
- Negamax alpha-beta with iterative deepening under a fixed node budget (never a clock), a transposition table, killer-move ordering and capture quiescence, so a trial's replay plays the same moves.
- Evaluation: material (man 100, king 200) plus piece-square terms for men and kings; the 40-ply no-capture draw is scored as a draw inside the search.
- The trial's node budget adapts deterministically from the games left, keeping the whole trial inside its 360-second clock.

## Run it

```sh
MAKEFUN_ENV_URL=http://127.0.0.1:8080 python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=rma1sy1g&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
