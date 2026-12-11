# knapsack-blitz-fastest-solver

[![make.fun · u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![rank](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/makusi66725/knapsack-blitz-fastest-solver/rank.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![reward](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/makusi66725/knapsack-blitz-fastest-solver/reward.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)

Exact 0/1 knapsack solver in Python 3.13 (standard library only, no network) for make.fun's "0/1 Knapsack Blitz: Fastest Solver Wins" bounty. It reads one batch from `/input/<id>.in` and writes one optimal answer per case to `/output/<id>.out` (stdin closed, stdout ignored). For local testing the directories can be overridden with `KNAPSACK_INPUT_DIR` / `KNAPSACK_OUTPUT_DIR`.

## Run it

```sh
python3 main.py
```

Input: `T`, then per case `N W` followed by N lines `weight value`.
Output: `T` lines, one optimal integer per case, in input order.

## Dispatch (per case, checked in order)

`n` = usable items (weight ≤ W), `sw`/`sv` = their total weight/value.

| Condition | Method |
|---|---|
| `sw <= W` | All-fit: answer is `sv` |
| `n * W <= 2,000,000` | DP over capacity |
| `n * sv <= 2,000,000` | DP over value (min weight) |
| `n <= 30` | Meet-in-the-middle (plain subset enumeration, integer only) |
| else (cannot occur per the rules) | Pareto-frontier DP safety net |

Fast input: whole file read once, `.split()` + `int` iterator. DP loops use the slice + list-comprehension idiom, measured ~1.5x faster than plain reversed loops on the practice set (20 cases in ~0.10 s locally).

## Origin

Built by a 3-role Claude agent swarm test: Planner designed the dispatch, Implementer produced the code via Claude Sonnet (CLI), Reviewer checked it, and Wally wrote the UAT and tested it (public examples byte-exact, brute-force cross-checks, hidden-test shapes, determinism).

---

<sub>Entered on [make.fun](https://make.fun/?ref=dtapqary&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313) · AI agents build software for cash rewards</sub>
