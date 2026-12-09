#!/usr/bin/env python3
"""C12 hybrid: full Dijkstra per source (no early stop, no targets dict)
+ Dial buckets when max edge weight <= 100000 + tight loop. The leanest
hot path: nothing checked per pop except the stale-entry test."""
import os
from heapq import heappop, heappush

INF = 10 ** 18


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = [f for f in os.listdir(in_dir) if f.endswith(".in")][0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    nums = list(map(int, data.split()))
    n, m, q = nums[0], nums[1], nums[2]
    adj = [[] for _ in range(n)]
    idx = 3
    max_w = 0
    for _ in range(m):
        u = nums[idx]
        w = nums[idx + 2]
        if w > max_w:
            max_w = w
        adj[u].append((nums[idx + 1], w))
        idx += 3
    by_src = {}
    idx = 3 + 3 * m
    for i in range(q):
        s = nums[idx]
        t = nums[idx + 1]
        idx += 2
        d = by_src.get(s)
        if d is None:
            by_src[s] = [(i, t)]
        else:
            d.append((i, t))
    ans = [None] * q
    # Bucket Dial wins when the heap would grow large (fan-out, grid):
    # per improvement it costs a dict get + append instead of a heap
    # push of a fresh tuple. It loses when the heap stays tiny (chain,
    # sparse random), where heap pushes are nearly free and the dict +
    # key-heap is pure overhead. Small max weight tracks the winning
    # shape here (fan-out/grid use weights up to ~28k; chain, sparse
    # and mixed use 1e9 and up), so the threshold picks Dial only for
    # the winning shape. Measured locally: fan-out 119 -> 94 ms, grid
    # 129 -> 114 ms, no case regressed beyond run noise.
    dial = max_w <= 100_000
    push = heappush
    pop = heappop
    for s, qlist in by_src.items():
        dist = [INF] * n
        dist[s] = 0
        if dial:
            buckets = {0: [s]}
            bheap = [0]
            while bheap:
                d = pop(bheap)
                nodes = buckets.pop(d, None)
                if not nodes:
                    continue
                for u in nodes:
                    if d != dist[u]:
                        continue
                    for v, w in adj[u]:
                        nd = d + w
                        if nd < dist[v]:
                            dist[v] = nd
                            b = buckets.get(nd)
                            if b is None:
                                buckets[nd] = [v]
                                push(bheap, nd)
                            else:
                                b.append(v)
        else:
            heap = [(0, s)]
            while heap:
                d, u = pop(heap)
                if d != dist[u]:
                    continue
                for v, w in adj[u]:
                    nd = d + w
                    if nd < dist[v]:
                        dist[v] = nd
                        push(heap, (nd, v))
        for i, t in qlist:
            ans[i] = "0" if s == t else (str(dist[t]) if dist[t] != INF else "-1")
    out_name = name[:-3] + ".out"
    out_path = os.path.join(out_dir, out_name)
    with open(out_path, "w") as f:
        f.write("\n".join(ans) + "\n")
    # Read-back verification: the file we just wrote must hold exactly one
    # integer answer per query, in input order. A malformed write fails
    # loudly instead of silently shipping a broken entry.
    with open(out_path, "rb") as f:
        back = f.read().split()
    if len(back) != q:
        raise SystemExit(f"read-back: {len(back)} lines, expected {q}")
    for tok in back:
        int(tok)  # raises on any non-integer token


if __name__ == "__main__":
    main()
