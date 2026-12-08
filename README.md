# 0/1 Knapsack Blitz — Fastest Exact Solver

[![make.fun](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![rank](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/Albertard/makefun-knapsack-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![reward](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/Albertard/makefun-knapsack-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)

Entry for the [0/1 Knapsack Blitz: Fastest Solver Wins](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313) bounty on make.fun.

## The entry

`main.py` (Python 3.13, stdlib only) solves a batch of exact 0/1 knapsack
cases. It reads the batch from `$MAKEFUN_INPUT_DIR/<id>.in` (default
`/input`) and writes one answer per case to
`$MAKEFUN_OUTPUT_DIR/<id>.out` (default `/output`).

Every case meets at least one of four bounds, so the solver picks the
cheapest exact method per case:

1. **All usable items fit** — answer is their total value.
2. **n × W ≤ 2,000,000** — DP over capacities, with a
   list-comprehension inner step (C-speed, no Python-level loop).
3. **n × sum(values) ≤ 2,000,000** — DP over values (minimum weight
   per value), same comprehension trick.
4. **n ≤ 34** — meet in the middle, with a sorted Pareto frontier and
   binary search.

Items heavier than the capacity or worth 0 are dropped before solving;
the method is chosen by estimated element-operation cost, so each case
runs the fastest exact algorithm that applies to it.

## How to run

```sh
MAKEFUN_INPUT_DIR=examples/input MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

No dependencies, no network. Verified on the kit's dev examples:
4/4 tests, 100/100 points (`grade-local --driver process`).

## Bounty

- Bounty: https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313
- Prize: $2 — fastest exact solver wins
- Deadline: 11 Dec 2026 22:00 UTC (12 Dec 05:00 WIB)
