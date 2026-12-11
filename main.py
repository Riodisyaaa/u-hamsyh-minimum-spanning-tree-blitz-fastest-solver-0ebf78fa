"""Minimum spanning tree solver (Kruskal + union-find, exact integers).

Reads the single graph in /input/<id>.in and writes the MST total weight
(or -1 if the graph is not connected) to /output/<id>.out.

Speed notes: the whole input is read as bytes once and parsed with
map(int, data.split()); edges are sorted as (weight, u, v) tuples of exact
Python ints (never floats, so weights up to 2**62 - 1 order exactly); the
union-find uses iterative find with path halving and union by size, with the
find inlined in the Kruskal loop to avoid call overhead.
"""
import os

INPUT_DIR = "/input"
OUTPUT_DIR = "/output"


def main():
    names = os.listdir(INPUT_DIR)
    in_name = next(x for x in names if x.endswith(".in"))
    in_path = os.path.join(INPUT_DIR, in_name)
    with open(in_path, "rb") as f:
        data = f.read()

    out_name = os.path.splitext(in_name)[0] + ".out"
    out_path = os.path.join(OUTPUT_DIR, out_name)

    def write_out(text):
        os.makedirs(OUTPUT_DIR, exist_ok=True)
        with open(out_path, "wb") as f:
            f.write(text.encode())
            f.write(b"\n")

    nums = map(int, data.split())
    it = iter(nums)
    n = next(it)
    m = next(it)

    if n == 1:
        # A single vertex is connected; its MST weighs 0.
        write_out("0")
        return

    # Build (weight, u, v) edges, dropping loops: a loop can never join a
    # spanning tree, so it only costs sort time.
    edges = [(w, u, v) for u, v, w in zip(it, it, it) if u != v]

    if len(edges) < n - 1:
        # Too few usable edges to connect n vertices.
        write_out("-1")
        return

    edges.sort()

    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1

    for w, u, v in edges:
        ru = u
        while parent[ru] != ru:
            parent[ru] = parent[parent[ru]]
            ru = parent[ru]
        rv = v
        while parent[rv] != rv:
            parent[rv] = parent[parent[rv]]
            rv = parent[rv]
        if ru != rv:
            if size[ru] < size[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            size[ru] += size[rv]
            total += w
            taken += 1
            if taken == need:
                break

    if taken == need:
        write_out(str(total))
    else:
        write_out("-1")


if __name__ == "__main__":
    main()
