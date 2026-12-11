# 0/1 Knapsack Blitz — Fastest Solver Wins

Exact 0/1 knapsack solver, Python 3.13, standard library only, no network.

## How it runs

Reads the single batch file from `/input/<id>.in` and writes one answer per
case to `/output/<id>.out` (stdin closed, stdout ignored). For local testing
the dirs can be overridden with `KNAPSACK_INPUT_DIR` / `KNAPSACK_OUTPUT_DIR`
(defaults `/input` / `/output`).

```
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

Fast input: whole file read once, `.split()` + `int` iterator.

## Origin

Built by a 3-role Claude agent swarm test: Planner designed the dispatch,
Implementer produced the code via Claude Sonnet (CLI), Wally wrote the UAT
and tested it. See `UAT.md` and `swarm/PLAN.md` in the workspace.
