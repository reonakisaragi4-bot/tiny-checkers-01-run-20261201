# Tiny checkers engine

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/reonakisaragi4-bot/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/reonakisaragi4-bot/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine (8x8 English draughts, OpenSpiel dialect) in one
file of standard-library Python, 4,066 bytes. It plays the make.fun
house ladder through the env at `MAKEFUN_ENV_URL`: `POST /game` serves
the game in play, `POST /move` plays a move, and the loop ends when the
env answers status `"done"`.

## How it plays

- Bitboard move generator: compulsory captures, multi-jumps with the
  same piece, crowning ends the move, no-move loses. Verified move for
  move against the kit env's referee over hundreds of positions.
- Negamax alpha-beta with iterative deepening to a fixed node budget
  (20,000 nodes a move, depth 8 at most), quiescence through every
  forced capture, a transposition table, killer moves and a history
  table. A lone legal move is played at once, with no search.
- Evaluation: material (man 100, king 175) plus piece-square terms
  for men and kings and a trade term that rewards the side ahead in
  material as pieces come off.
- Deterministic: fixed depth and node budget, never a clock, no
  unseeded randomness, so a replay plays the same moves. Each move is
  well under the 10 s limit and a trial well inside the 360 s clock.

## Practice results (local harness, kit env + scorer)

| trial | Elo | W | D | L |
|------:|----:|--:|--:|--:|
| 0 | 1226 | 2 | 19 | 3 |
| 1 | 1232 | 5 | 13 | 6 |
| 2 | 1225 | 8 | 8 | 8 |

Mean practice Elo about 1228. A re-run of trial 0 against the same
house seed reproduces the same games move for move.

## Credit

The search and evaluation follow the ideas of checkers-lite by
ljiang9 (MIT), the house baseline's own source: material plus
piece-square terms, alpha-beta with a transposition table, killers
and history. The code here is written from scratch for this entry.
