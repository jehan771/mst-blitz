# MST Blitz — Fastest Exact MST Solver

[![competition](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/jehan771/mst-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/jehan771/mst-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Exact minimum-spanning-tree solver for the
[Minimum Spanning Tree Blitz](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
bounty. Reads one graph from `/input/<id>.in`, writes the MST total weight
(or `-1` when disconnected) to `/output/<id>.out`. Python 3.13, standard
library only, one file: `main.py`.

## Algorithm

Kruskal's algorithm, tuned for constant factors:

- Edges are packed into single integers, `key = (weight << 32) + (u << 16) + v`,
  so sorting the keys sorts by weight with cheap integer comparisons
  (weights reach 2**62-1, vertices stay below 2**16, totals pass 2**63 —
  exact Python integers throughout, no floats).
- Union-find keeps a single array: a negative entry marks a root and holds
  minus the component size (union by size, path halving).
- Dense graphs (`m > 8n`) skip the full sort and pop edges from a heap,
  stopping as soon as `n-1` tree edges are taken.
- Input is parsed with `map(int, data.split())` straight into the packed
  keys; the weight is only unpacked when an edge actually joins two
  components.

## Local results (DEV, this machine, Python 3.12 — relative numbers only)

All 7 kit examples pass, plus 29 generated hidden-test-like cases
(sparse 50k/100k, dense 390/77k, equal weights, long chain, star,
disconnected, loops/repeated edges, zeros and giants). Deterministic:
identical output bytes over repeated runs.

| case | v1 plain Kruskal | final |
| --- | --- | --- |
| sparse 50k v / 100k e | 305 ms | 198 ms |
| dense 390 v / 77,865 e | 151 ms | 111 ms |
| equal weights 27,720 v / 87,120 e | 218 ms | 151 ms |
| practice 17,600 v / 50,600 e | 135 ms | 107 ms |

Full-process CPU time including ~27 ms interpreter startup; the grader
measures CPU net of a do-nothing control, so startup is not counted there.
In-process solver-only totals over the 10 large cases: v1 1287 ms →
final ~905 ms (-30%).
