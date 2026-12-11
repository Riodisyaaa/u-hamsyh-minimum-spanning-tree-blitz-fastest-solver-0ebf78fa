# Minimum Spanning Tree Blitz — Fastest Solver

[![Bounty](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![Rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/Riodisyaaa/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![Reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/Riodisyaaa/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Entry for the [Minimum Spanning Tree Blitz: Fastest Solver Wins](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa) bounty on make.fun.

## What it does

`main.py` reads one weighted undirected graph from `/input/<id>.in` and writes
the total weight of its minimum spanning tree to `/output/<id>.out` — or `-1`
when the graph is not connected. A single vertex answers `0`.

## Algorithm

Kruskal's algorithm with an iterative union-find (path halving, union by
size), over exact Python integers — never floats, so weights up to `2**62 - 1`
order exactly and answers past `2**63` are written in full. Loops are dropped
before sorting (they can never join a tree), and the run stops as soon as
`n - 1` edges are taken. If fewer than `n - 1` usable edges exist, the answer
is `-1` without sorting.

## Speed

The whole input is read as bytes once and parsed with `map(int, data.split())`;
edges sort as `(weight, u, v)` tuples. On the public practice test
(17,600 vertices, 50,600 edges) it runs in about 0.10 s wall time including
Python startup, against the practice cap of 1.5 s.

## Files

- `main.py` — the solver (Python 3.13, standard library only, no network)
- `LICENSE` — MIT
