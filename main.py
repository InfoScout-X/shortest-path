# Shortest-path solver: one Dijkstra run per distinct source.
import os
from heapq import heappop, heappush

INF = 1 << 62


# Queries are grouped by source so repeated sources share one run.
def main():
    in_dir = "/input"
    fname = None
    for f in os.listdir(in_dir):
        if f.endswith(".in"):
            fname = f
            break
    with open(os.path.join(in_dir, fname), "rb") as fh:
        a = list(map(int, fh.read().split()))
    n, m, q = a[0], a[1], a[2]
    adj = [[] for _ in range(n)]
    i = 3
    for _ in range(m):
        u, v, w = a[i], a[i + 1], a[i + 2]
        i += 3
        adj[u].append((v, w))
    by_src = {}
    for qi in range(q):
        s, t = a[i], a[i + 1]
        i += 2
        if s in by_src:
            by_src[s].append((t, qi))
        else:
            by_src[s] = [(t, qi)]
    ans = [-1] * q
    for s, qs in by_src.items():
        need = {}
        for t, qi in qs:
            if t in need:
                need[t].append(qi)
            else:
                need[t] = [qi]
        if len(need) == 1 and s in need:
            for qi in need[s]:
                ans[qi] = 0
            continue
        dist = [INF] * n
        dist[s] = 0
        heap = [(0, s)]
        remaining = len(need)
        pop = heappop
        push = heappush
        while heap and remaining:
            d, u = pop(heap)
            if d != dist[u]:
                continue
            hit = need.pop(u, None)
            if hit is not None:
                for qi in hit:
                    ans[qi] = d
                remaining -= 1
                if not remaining:
                    break
            for v, w in adj[u]:
                nd = d + w
                if nd < dist[v]:
                    dist[v] = nd
                    push(heap, (nd, v))
    out = "\n".join(map(str, ans)) + "\n"
    os.makedirs("/output", exist_ok=True)
    with open(os.path.join("/output", fname[:-3] + ".out"), "w") as fh:
        fh.write(out)


main()
