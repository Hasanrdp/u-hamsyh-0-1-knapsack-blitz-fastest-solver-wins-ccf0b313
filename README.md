# 0/1 Knapsack Blitz — Fastest Exact Solver

[![make.fun](https://make.fun/api/badge/competition/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/entries)](https://make.fun/competitions/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![make.fun](https://make.fun/api/badge/competition/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/score)](https://make.fun/competitions/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![make.fun](https://make.fun/api/badge/competition/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/rank)](https://make.fun/competitions/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)

Entry for the make.fun bounty
[u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313](https://make.fun/competitions/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313):
one Python 3.13 program, standard library only, that solves a batch of
exact 0/1 knapsack cases as fast as possible.

## How it runs

`main.py` reads the single batch file from `MAKEFUN_INPUT_DIR`
(default `/input`) and writes one answer line per case to
`MAKEFUN_OUTPUT_DIR/<id>.out` (default `/output`). It never touches
standard input or output, never uses the network, and is fully
deterministic — two runs write identical bytes.

Input format: first line `T`, then per case a line `N W` followed by
`N` lines of `weight value`. The answer per case is the maximum total
value of a set of items weighing at most `W`, each item taken at most
once.

## How it solves

Per case, items heavier than the capacity or worth nothing are dropped
(they can never help), and when every usable item fits the answer is
their total value. Otherwise the solver thins the items exactly — for
each weight `w` only the `floor(W / w)` most valuable items of that
weight can ever be taken together — and then picks the cheapest exact
method the case's own bounds allow:

- **DP over capacities** when `n * (W + 1)` is small, as a single
  list comprehension per item (C-speed inner loop);
- **DP over values** when `n * (total value + 1)` is small, the same
  way with a min-weight table;
- **meet in the middle** when at most 34 usable items remain, with a
  pruned Pareto frontier on one half and binary search on the other;
- **Pareto-frontier DP** as a fallback for anything else.

## Local verification

All 4 public examples pass (`ex1-brief`, `ex2-brief`, `ex3-edges`,
`p1-practice`), the practice test in ~111 ms including Python startup.
A 522-case randomized fuzz against independent brute-force / textbook
oracles passes with zero failures, and a simulation of all 10 hidden
test shapes (edge cases, 1,500 small cases, 15,000-item all-fit cases,
20,000-item cases, meet-in-the-middle cases, value-DP cases) verifies
every answer, in ~776 ms total including interpreter startup.

## License

MIT — see `LICENSE`.
