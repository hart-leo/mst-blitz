"""Minimum Spanning Tree Blitz solver.

Reads one graph from /input/<id>.in (or argv[1]) and writes the exact
minimum-spanning-tree total weight (or -1 if disconnected) to
/output/<id>.out (or argv[2]).

Strategy: parse the whole file as ints in one pass, sort edges by weight
(Kruskal), and union-find with path halving and union by size, stopping
as soon as n-1 tree edges are taken. Loops never join two components,
so they are dropped by the union test itself. Weights and the total are
exact Python ints (answers can pass 2^63).
"""

import os
import sys


def solve(in_path, out_path):
    with open(in_path, "rb") as f:
        a = list(map(int, f.read().split()))
    n = a[0]
    if n <= 1:
        with open(out_path, "w") as f:
            f.write("0\n")
        return
    # edges as (weight, u, v); slicing strides pick the three columns.
    # Self-loops can never join two components, so drop them before sorting.
    edges = [(w, u, v) for w, u, v in zip(a[4::3], a[2::3], a[3::3]) if u != v]
    edges.sort()

    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1
    total_edges = len(edges)
    for idx, (w, u, v) in enumerate(edges):
        if total_edges - idx < need - taken:
            break  # not enough edges left to connect the graph
        # find roots with path halving
        ru = u
        while parent[ru] != ru:
            parent[ru] = parent[parent[ru]]
            ru = parent[ru]
        rv = v
        while parent[rv] != rv:
            parent[rv] = parent[parent[rv]]
            rv = parent[rv]
        if ru == rv:
            continue
        if size[ru] < size[rv]:
            ru, rv = rv, ru
        parent[rv] = ru
        size[ru] += size[rv]
        total += w
        taken += 1
        if taken == need:
            break

    ans = total if taken == need else -1
    with open(out_path, "w") as f:
        f.write(str(ans))
        f.write("\n")


def main():
    argv = sys.argv
    if len(argv) >= 3:
        solve(argv[1], argv[2])
        return
    in_dir = "/input"
    name = None
    for fn in os.listdir(in_dir):
        if fn.endswith(".in"):
            name = fn[:-3]
            break
    os.makedirs("/output", exist_ok=True)
    solve(os.path.join(in_dir, name + ".in"),
          os.path.join("/output", name + ".out"))


if __name__ == "__main__":
    main()
