"""Exact 0/1 knapsack solver for the make.fun blitz bounty.

Reads the one batch file in MAKEFUN_INPUT_DIR (default /input) and writes
one answer line per case to MAKEFUN_OUTPUT_DIR/<id>.out (default /output).
Standard library only, deterministic, no network.

Per case the solver filters out items that can never help (heavier than the
capacity, or worth nothing), answers at once when every usable item fits,
then picks the cheapest exact method the case's own bounds allow:

- DP over capacities when n * (W + 1) is small,
- DP over values when n * (total value + 1) is small,
- meet in the middle when at most 34 usable items remain,
- a Pareto-frontier DP as a fallback for anything else.

Before dispatch, items are thinned exactly: for each weight w only the
floor(W / w) most valuable items of that weight can ever be taken together,
so the rest can never appear in an optimal solution.
"""

import os
from bisect import bisect_right

CAP_LIMIT = 2000000


def dp_capacity(items, W):
    dp = [0] * (W + 1)
    for w, v in items:
        dp[w:] = [a if a >= x + v else x + v
                  for a, x in zip(dp[w:], dp[:W + 1 - w])]
    return dp[W]


def dp_value(items, V, W):
    inf = 1 << 62
    dp = [inf] * (V + 1)
    dp[0] = 0
    for w, v in items:
        dp[v:] = [a if a <= x + w else x + w
                  for a, x in zip(dp[v:], dp[:V + 1 - v])]
    for x in range(V, -1, -1):
        if dp[x] <= W:
            return x
    return 0


def meet_in_middle(items, W):
    half = len(items) // 2
    left, right = items[:half], items[half:]

    def subsets(part):
        sums = [(0, 0)]
        for w, v in part:
            sums += [(a + w, b + v) for a, b in sums]
        return sums

    sums = subsets(right)
    sums.sort()
    weights = []
    values = []
    best = -1
    for w, v in sums:
        if w <= W and v > best:
            weights.append(w)
            values.append(v)
            best = v
    ans = 0
    for w, v in subsets(left):
        if w > W:
            continue
        i = bisect_right(weights, W - w) - 1
        if i >= 0:
            total = v + values[i]
            if total > ans:
                ans = total
    return ans


def dp_frontier(items, W):
    frontier = [(0, 0)]
    for w, v in items:
        cand = [(fw + w, fv + v) for fw, fv in frontier if fw + w <= W]
        merged = []
        i = j = 0
        nf, nc = len(frontier), len(cand)
        while i < nf or j < nc:
            if j >= nc or (i < nf and frontier[i][0] <= cand[j][0]):
                p = frontier[i]
                i += 1
            else:
                p = cand[j]
                j += 1
            if merged and merged[-1][0] == p[0]:
                if p[1] > merged[-1][1]:
                    merged[-1] = p
            elif not merged or p[1] > merged[-1][1]:
                merged.append(p)
        frontier = merged
    return frontier[-1][1]


def solve(items, W, total_value):
    items.sort()
    kept = []
    kept_value = 0
    i = 0
    n = len(items)
    while i < n:
        w = items[i][0]
        j = i + 1
        while j < n and items[j][0] == w:
            j += 1
        k = W // w
        if j - i > k:
            group = items[j - k:j]
        else:
            group = items[i:j]
        kept.extend(group)
        kept_value += sum(v for _, v in group)
        i = j
    items = kept
    n = len(items)
    cap_cost = n * (W + 1)
    val_cost = n * (kept_value + 1)
    mitm_cost = 1 << (n // 2 + 3)
    if cap_cost <= CAP_LIMIT and cap_cost <= val_cost and cap_cost <= mitm_cost:
        return dp_capacity(items, W)
    if val_cost <= CAP_LIMIT and val_cost <= mitm_cost:
        return dp_value(items, kept_value, W)
    if n <= 34:
        return meet_in_middle(items, W)
    return dp_frontier(items, W)


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = sorted(os.listdir(in_dir))[0]
    stem = name[:-3] if name.endswith(".in") else os.path.splitext(name)[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        nums = list(map(int, f.read().split()))
    t = nums[0]
    p = 1
    answers = []
    for _ in range(t):
        n = nums[p]
        W = nums[p + 1]
        p += 2
        items = []
        total_w = 0
        total_v = 0
        for _ in range(n):
            w = nums[p]
            v = nums[p + 1]
            p += 2
            if w <= W and v > 0:
                items.append((w, v))
                total_w += w
                total_v += v
        if not items:
            answers.append("0")
        elif total_w <= W:
            answers.append(str(total_v))
        else:
            answers.append(str(solve(items, W, total_v)))
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, stem + ".out"), "w") as f:
        f.write("\n".join(answers) + "\n")


if __name__ == "__main__":
    main()
