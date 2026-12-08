# 0/1 Knapsack Blitz — Fastest Solver Wins

An exact 0/1 knapsack solver in pure Python 3.13 stdlib, built for the
make.fun bounty `u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313`.

## What it does

Reads one batch of knapsack cases from `/input/<id>.in` and writes one
answer line per case to `/output/<id>.out`: the largest total value of a
set of items, each taken at most once, whose total weight fits the
capacity.

## How it stays fast

Every case meets at least one of four bounds, and the solver picks the
cheapest exact method for the case in front of it:

- items heavier than the capacity and items worth nothing are dropped
  before anything else;
- if every usable item fits, the answer is their total value;
- otherwise a DP over capacities, a DP over values, or meet-in-the-
  middle — whichever the case's numbers make cheapest;
- a nondominated (weight, value) frontier as an exact fallback.

No heuristics, no approximations: every answer is the exact optimum.

## Badges

[![make.fun](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![rank](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/Hasanrdp/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/rank.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![reward](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/Hasanrdp/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/reward.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)

## Running it

```sh
MAKEFUN_INPUT_DIR=/input MAKEFUN_OUTPUT_DIR=/output python3 main.py
```

Input format: first line T, then per case a line `N W` followed by N
lines `weight value`. Output: T lines, one maximum total value each.

## License

MIT — see LICENSE.
