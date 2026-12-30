#!/usr/bin/env python3
"""Size, volume, open edges and separate bodies of ASCII STL files.  usage: stl_info.py a.stl ..."""
import collections
import sys

for name in sys.argv[1:]:
    v = [tuple(map(float, l.split()[1:])) for l in open(name) if l.lstrip().startswith("vertex")]
    tris = [v[i:i+3] for i in range(0, len(v), 3)]
    edges = collections.Counter()
    vol = 0
    for a, b, c in tris:
        vol += (a[0]*(b[1]*c[2]-b[2]*c[1]) - a[1]*(b[0]*c[2]-b[2]*c[0]) + a[2]*(b[0]*c[1]-b[1]*c[0])) / 6
        for p, q in ((a, b), (b, c), (c, a)):
            edges[(p, q)] += 1
    bad = sum(1 for (p, q), n in edges.items() if edges.get((q, p), 0) != n)
    parent = {}
    def find(x):
        while parent.setdefault(x, x) != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    for a, b, c in tris:
        parent[find(a)] = find(b)
        parent[find(b)] = find(c)
    bodies = len({find(p) for p in list(parent)})
    lo = [min(p[i] for p in v) for i in range(3)]
    hi = [max(p[i] for p in v) for i in range(3)]
    print(f"{name.split('/')[-1]:20s} x {lo[0]:.1f}..{hi[0]:.1f}  y {lo[1]:.1f}..{hi[1]:.1f}  "
          f"z {lo[2]:.1f}..{hi[2]:.1f}  {vol/1000:.1f} cm3  open edges {bad}  bodies {bodies}")
