"""Exact 0/1 knapsack solver for the make.fun blitz bounty.

Reads one batch file from MAKEFUN_INPUT_DIR (default /input) and writes
one answer per case to MAKEFUN_OUTPUT_DIR/<id>.out (default /output).
Standard library only, deterministic, no network.

Method per case (n = usable items, W = capacity):
  - drop items heavier than W and items worth 0 (they can never help)
  - if every usable item fits, the answer is their total value
  - otherwise run the cheapest exact method the case allows:
    DP over capacities, DP over values, or meet-in-the-middle
"""

import bisect
import os


# NOTE: pairwise dominance pruning is UNSOUND for 0/1 knapsack: an item
# can be dominated by another yet still belong to the optimum together
# with its dominator (e.g. (4,40) dominates (6,30) at W=10, but the
# optimum 70 takes both). Only overweight and zero-value items are cut.


def _dp_capacity(items, W):
    """Classic 0/1 DP over capacities; best value for each weight."""
    dp = [0] * (W + 1)
    for w, v in items:
        for cap in range(W, w - 1, -1):
            cand = dp[cap - w] + v
            if cand > dp[cap]:
                dp[cap] = cand
    return dp[W]


def _dp_value(items, total_value, W):
    """DP over values; least weight reaching each total value."""
    huge = 1 << 62
    dp = [huge] * (total_value + 1)
    dp[0] = 0
    for w, v in items:
        for s in range(total_value, v - 1, -1):
            cand = dp[s - v] + w
            if cand < dp[s]:
                dp[s] = cand
    for s in range(total_value, -1, -1):
        if dp[s] <= W:
            return s
    return 0


def _meet_middle(items, W):
    """Meet in the middle for at most ~30 items."""
    half = len(items) // 2
    left, right = items[:half], items[half:]

    def _subsets(part):
        subs = [(0, 0)]
        for w, v in part:
            subs += [(sw + w, sv + v) for sw, sv in subs if sw + w <= W]
        return subs

    right_subs = sorted(_subsets(right))
    rw, rv = [], []
    best = -1
    for w, v in right_subs:
        if v > best:
            best = v
            rw.append(w)
            rv.append(v)
    ans = 0
    for w, v in _subsets(left):
        i = bisect.bisect_right(rw, W - w) - 1
        if i >= 0:
            tot = v + rv[i]
            if tot > ans:
                ans = tot
    return ans


def _pareto(items, W):
    """Exact fallback: keep the nondominated (weight, value) frontier."""
    frontier = [(0, 0)]
    for w, v in items:
        grown = [(sw + w, sv + v) for sw, sv in frontier if sw + w <= W]
        merged = sorted(frontier + grown)
        frontier = []
        best = -1
        for sw, sv in merged:
            if sv > best:
                best = sv
                frontier.append((sw, sv))
    return frontier[-1][1] if frontier else 0


def _solve_case(raw_items, W):
    """Exact optimum value for one case."""
    usable = [(w, v) for w, v in raw_items if w <= W and v > 0]
    if not usable or W <= 0:
        return 0
    total_w = sum(w for w, _ in usable)
    total_v = sum(v for _, v in usable)
    if total_w <= W:
        return total_v
    items = usable
    n = len(items)
    cost_cap = n * W
    cost_val = n * total_v
    if cost_cap <= 2_000_000 and cost_cap <= cost_val:
        return _dp_capacity(items, W)
    if cost_val <= 2_000_000:
        return _dp_value(items, total_v, W)
    if n <= 30:
        return _meet_middle(items, W)
    return _pareto(items, W)


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = sorted(os.listdir(in_dir))[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        nums = list(map(int, f.read().split()))
    pos = 0
    t = nums[pos]
    pos += 1
    answers = []
    for _ in range(t):
        n, W = nums[pos], nums[pos + 1]
        pos += 2
        items = []
        for _ in range(n):
            items.append((nums[pos], nums[pos + 1]))
            pos += 2
        answers.append(str(_solve_case(items, W)))
    stem = name[:-3] if name.endswith(".in") else name
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, stem + ".out"), "w") as f:
        f.write("\n".join(answers) + "\n")


if __name__ == "__main__":
    main()
