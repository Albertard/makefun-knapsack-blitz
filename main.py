"""0/1 Knapsack Blitz — fastest exact solver (Python 3.13, stdlib only).

Reads one batch from /input/<id>.in, writes one answer per case to
/output/<id>.out. Every case meets at least one of four bounds, so the
solver picks the cheapest exact method per case:

  1. all usable items fit            -> their total value
  2. n * W        <= ~2,000,000      -> DP over capacities
  3. n * sum(V)   <= ~2,000,000      -> DP over values (min weight)
  4. n <= 34                          -> meet in the middle
"""

import os
from bisect import bisect_right

INF = 1 << 62


def _dp_weight(items, cap):
    """DP over capacities, list-comprehension inner step (C-speed)."""
    dp = [0] * (cap + 1)
    for w, v in items:
        shifted = [x + v for x in dp[: len(dp) - w]]
        dp[w:] = [a if a >= b else b for a, b in zip(dp[w:], shifted)]
    return dp[cap]


def _dp_value(items, cap):
    """DP over values: dp[x] = min weight achieving value x."""
    total_v = sum(v for _, v in items)
    dp = [INF] * (total_v + 1)
    dp[0] = 0
    for w, v in items:
        shifted = [x + w for x in dp[: len(dp) - v]]
        dp[v:] = [a if a <= b else b for a, b in zip(dp[v:], shifted)]
    ans = 0
    for x in range(total_v, -1, -1):
        if dp[x] <= cap:
            ans = x
            break
    return ans


def _mitm(items, cap):
    """Meet in the middle for n <= 34."""
    half = len(items) // 2
    left, right = items[:half], items[half:]

    def subsets(part):
        subs = [(0, 0)]
        for w, v in part:
            subs += [(sw + w, sv + v) for sw, sv in subs if sw + w <= cap]
        return subs

    r = subsets(right)
    r.sort(key=lambda p: (p[0], -p[1]))
    rw, rv = [], []
    best = -1
    for w, v in r:
        if v > best:
            rw.append(w)
            rv.append(v)
            best = v
    ans = 0
    for w, v in subsets(left):
        i = bisect_right(rw, cap - w) - 1
        if i >= 0 and v + rv[i] > ans:
            ans = v + rv[i]
    return ans


def solve_case(n_items, cap, items):
    usable = [(w, v) for w, v in items if w <= cap and v > 0]
    if not usable:
        return 0
    if sum(w for w, _ in usable) <= cap:
        return sum(v for _, v in usable)
    items = usable
    n = len(items)
    cap_eff = min(cap, sum(w for w, _ in items))
    sum_v = sum(v for _, v in items)
    options = []
    if n * cap_eff <= 2_000_000:
        options.append((n * cap_eff, "w"))
    if n * sum_v <= 2_000_000:
        options.append((n * sum_v, "v"))
    if n <= 34:
        options.append(((1 << (n // 2)) + (1 << (n - n // 2)), "m"))
    if options:
        options.sort()
        kind = options[0][1]
        if kind == "w":
            return _dp_weight(items, cap_eff)
        if kind == "v":
            return _dp_value(items, cap)
        return _mitm(items, cap)
    # Outside the rules' guarantees (should not happen): best effort.
    if n <= 40:
        return _mitm(items, cap)
    return _dp_weight(items, cap_eff) if cap_eff <= sum_v else _dp_value(items, cap)


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = os.listdir(in_dir)
    in_path = os.path.join(in_dir, names[0])
    with open(in_path, "rb") as f:
        nums = list(map(int, f.read().split()))
    pos = 0
    t = nums[pos]
    pos += 1
    out = []
    for _ in range(t):
        n, cap = nums[pos], nums[pos + 1]
        pos += 2
        items = []
        for _ in range(n):
            items.append((nums[pos], nums[pos + 1]))
            pos += 2
        out.append(str(solve_case(n, cap, items)))
    base = names[0][:-3] if names[0].endswith(".in") else names[0]
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, base + ".out"), "w") as f:
        f.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
