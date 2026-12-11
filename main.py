"""Minimum Spanning Tree Blitz: exact MST total, or -1 if disconnected.

Reads the single graph file in /input/<id>.in, writes the answer to
/output/<id>.out. Kruskal's algorithm over edges packed into single
integers: key = (weight << 32) + (u << 16) + v, so sorting the keys sorts
by weight (weights reach 2**62-1, vertices are below 2**16, totals pass
2**63, so everything stays exact Python integers -- no floats anywhere).
Union-find keeps one array: a negative entry marks a root and holds
minus the component size, which makes union-by-size a single list.
Dense graphs (m > 8n) skip the full sort and pop from a heap instead,
stopping as soon as n-1 tree edges are taken.
"""
import heapq
import os

INPUT_DIR = "/input"
OUTPUT_DIR = "/output"


def main():
    names = os.listdir(INPUT_DIR)
    in_name = names[0]
    cid = in_name[:-3] if in_name.endswith(".in") else in_name
    with open(os.path.join(INPUT_DIR, in_name), "rb") as f:
        data = f.read()
    it = map(int, data.split())
    n = next(it)
    next(it)  # edge count m: the remaining numbers carry it implicitly
    if n == 1:
        answer = 0
    else:
        keys = [(w << 32) + (u << 16) + v for u, v, w in zip(it, it, it)]
        answer = solve(n, keys)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, cid + ".out"), "w") as f:
        f.write(str(answer))
        f.write("\n")


def solve(n, keys):
    par = [-1] * n  # negative => root, value is -size
    total = 0
    taken = 0
    need = n - 1
    if len(keys) > 8 * n:
        heapq.heapify(keys)
        pop = heapq.heappop
        while taken < need and keys:
            k = pop(keys)
            u = (k >> 16) & 65535
            v = k & 65535
            while par[u] >= 0:
                p = par[u]
                if par[p] >= 0:
                    par[u] = par[p]
                u = p
            ru = u
            while par[v] >= 0:
                p = par[v]
                if par[p] >= 0:
                    par[v] = par[p]
                v = p
            rv = v
            if ru != rv:
                if par[ru] > par[rv]:
                    ru, rv = rv, ru
                par[ru] += par[rv]
                par[rv] = ru
                total += k >> 32
                taken += 1
        return total if taken == need else -1
    keys.sort()
    for k in keys:
        u = (k >> 16) & 65535
        v = k & 65535
        while par[u] >= 0:
            p = par[u]
            if par[p] >= 0:
                par[u] = par[p]
            u = p
        ru = u
        while par[v] >= 0:
            p = par[v]
            if par[p] >= 0:
                par[v] = par[p]
            v = p
        rv = v
        if ru != rv:
            if par[ru] > par[rv]:
                ru, rv = rv, ru
            par[ru] += par[rv]
            par[rv] = ru
            total += k >> 32
            taken += 1
            if taken == need:
                break
    return total if taken == need else -1


main()
