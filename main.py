"""Shortest Path Blitz solver.

Reads the single case file in /input and writes answers to /output.
Queries are grouped by source so each distinct source costs one
Dijkstra run, which stops as soon as every target asked from that
source has been settled.  With few sources each run gets a fresh
distance list (the leanest possible inner loop); with many sources
a timestamped distance array is reused instead, so hundreds of
small searches never pay to clear an N-sized list.
"""

import os
import sys
from heapq import heappop, heappush

INF = 1 << 62


def solve(data):
    nums = list(map(int, data.split()))
    n, m, q = nums[0], nums[1], nums[2]
    edge_end = 3 + 3 * m

    if m == 0:
        return "\n".join(
            "0" if s == t else "-1"
            for s, t in zip(nums[3::2], nums[4::2])
        ) + "\n"

    adj = [[] for _ in range(n)]
    for u, v, w in zip(
        nums[3:edge_end:3], nums[4:edge_end:3], nums[5:edge_end:3]
    ):
        adj[u].append((v, w))

    answers = [0] * q
    groups = {}
    for i, (s, t) in enumerate(
        zip(nums[edge_end::2], nums[edge_end + 1 :: 2])
    ):
        if s == t:
            continue  # answer already 0
        pairs = groups.get(s)
        if pairs is None:
            groups[s] = [(t, i)]
        else:
            pairs.append((t, i))

    mark = [0] * n  # target stamps, shared by both search flavours
    run = 0

    if len(groups) <= 8:
        # Few sources: fresh distance list per run, no stamp checks
        # on the edge-relaxation path.
        for s, pairs in groups.items():
            run += 1
            remaining = 0
            for t, _ in pairs:
                if mark[t] != run:
                    mark[t] = run
                    remaining += 1
            dist = [INF] * n
            dist[s] = 0
            heap = [(0, s)]
            pop = heappop
            push = heappush
            while heap:
                d, u = pop(heap)
                if d != dist[u]:
                    continue
                if mark[u] == run:
                    remaining -= 1
                    if not remaining:
                        break
                for v, w in adj[u]:
                    nd = d + w
                    if nd < dist[v]:
                        dist[v] = nd
                        push(heap, (nd, v))
            for t, i in pairs:
                value = dist[t]
                answers[i] = -1 if value == INF else value
    else:
        # Many sources: reuse one distance array, validity by stamp.
        dist = [0] * n
        seen = [0] * n
        for s, pairs in groups.items():
            run += 1
            remaining = 0
            for t, _ in pairs:
                if mark[t] != run:
                    mark[t] = run
                    remaining += 1
            dist[s] = 0
            seen[s] = run
            heap = [(0, s)]
            pop = heappop
            push = heappush
            while heap:
                d, u = pop(heap)
                if d != dist[u]:
                    continue
                if mark[u] == run:
                    remaining -= 1
                    if not remaining:
                        break
                for v, w in adj[u]:
                    nd = d + w
                    if seen[v] != run or nd < dist[v]:
                        seen[v] = run
                        dist[v] = nd
                        push(heap, (nd, v))
            for t, i in pairs:
                answers[i] = dist[t] if seen[t] == run else -1

    return "\n".join(map(str, answers)) + "\n"


def main():
    try:
        names = os.listdir("/input")
        in_dir, out_dir = "/input", "/output"
    except OSError:
        in_dir, out_dir = sys.argv[1], sys.argv[2]
        names = os.listdir(in_dir)
    name = names[0]
    with open(os.path.join(in_dir, name), "rb") as fh:
        data = fh.read()
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join(out_dir, out_name), "w") as fh:
        fh.write(solve(data))


if __name__ == "__main__":
    main()
