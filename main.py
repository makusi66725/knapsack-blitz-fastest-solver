"""Exact 0/1 knapsack solver for the make.fun Knapsack Blitz bounty.

Reads one batch from the single file in the input directory and writes one
answer line per case to the output directory. For every case the solver picks
the cheapest exact method the case's bounds allow: all items fit, a dynamic
program over capacities, a dynamic program over values, meet in the middle
for at most thirty usable items, or a Pareto-frontier pass as a safety net.
Only the Python standard library is used and nothing is read from standard
input or written to standard output.
"""

def parse(data):
    it = iter(int(x) for x in data.split())
    cases = []
    for _ in range(next(it)):
        n, W = next(it), next(it)
        items = [(w, v) for w, v in ((next(it), next(it)) for _ in range(n)) if w <= W]
        cases.append((W, items))
    return cases

def solve_case(W, it):
    n = len(it)
    sw = sum(w for w, v in it)
    sv = sum(v for w, v in it)
    if sw <= W:            return sv
    cw = n * W
    cv = n * sv
    if cw <= 2000000 and cv <= 2000000:
        return dp_cap(W, it) if cw <= cv else dp_val(W, it, sv)
    elif cw <= 2000000: return dp_cap(W, it)
    elif cv <= 2000000: return dp_val(W, it, sv)
    elif n <= 30:          return mitm(W, it)
    else:                  return pareto(W, it)

def dp_cap(W, it):
    dp = [0] * (W + 1)
    for w, v in it:
        dp[w:] = [a if a >= b + v else b + v for a, b in zip(dp[w:], dp)]
    return dp[W]

def dp_val(W, it, sv):
    INF = 10**19
    dp = [INF] * (sv + 1)
    dp[0] = 0
    for w, v in it:
        dp[v:] = [a if a <= b + w else b + w for a, b in zip(dp[v:], dp)]
    return max(c for c in range(sv + 1) if dp[c] <= W)


import os
from bisect import bisect_right

def mitm(W, it):
    # meet-in-the-middle for n<=30
    mid = len(it) // 2
    A, B = it[:mid], it[mid:]
    def enum(half):
        s = [(0, 0)]
        for w, v in half:
            s += [(sw + w, sv + v) for sw, sv in s]
        return s
    a_pairs = [(w, v) for w, v in enum(A) if w <= W]
    b_raw = sorted(enum(B), key=lambda x: x[0])
    b_pruned = []
    best_v = -1
    for w, v in b_raw:
        if w <= W and v > best_v:
            b_pruned.append((w, v))
            best_v = v
    bw = [p[0] for p in b_pruned]
    bv = [p[1] for p in b_pruned]
    best = 0
    for wa, va in a_pairs:
        rem = W - wa
        idx = bisect_right(bw, rem) - 1
        if idx >= 0:
            best = max(best, va + bv[idx])
        else:
            best = max(best, va)
    return best

def pareto(W, it):
    states = [(0, 0)]
    for wi, vi in it:
        new = [(w + wi, v + vi) for w, v in states if w + wi <= W]
        merged = sorted(states + new, key=lambda x: (x[0], -x[1]))
        pruned = []
        best_v = -1
        for w, v in merged:
            if v > best_v:
                pruned.append((w, v))
                best_v = v
        states = pruned
    return max(v for _, v in states)

def main():
    ind = os.environ.get("KNAPSACK_INPUT_DIR", "/input")
    outd = os.environ.get("KNAPSACK_OUTPUT_DIR", "/output")
    fs = sorted(os.listdir(ind))
    fname = next((f for f in fs if f.endswith(".in")), fs[0])
    data = open(os.path.join(ind, fname)).read()
    cases = parse(data)
    results = [str(solve_case(W, it)) for W, it in cases]
    os.makedirs(outd, exist_ok=True)
    base = os.path.basename(fname)
    out_name = base[:-3] + ".out" if base.endswith(".in") else base + ".out"
    open(os.path.join(outd, out_name), "w").write("\n".join(results) + "\n")

if __name__ == "__main__":
    main()
