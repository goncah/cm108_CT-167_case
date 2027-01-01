#!/usr/bin/env python3
"""Compares tray.stl and lid.stl in two folders by their shape: the order of the
triangles may differ.  usage: compare_stl.py print/stl other/folder"""
import pathlib, sys

def shape(path):
    p = [tuple(map(float, l.split()[1:])) for l in path.read_text().splitlines() if l.lstrip().startswith("vertex")]
    volume = sum(a[0]*(b[1]*c[2] - b[2]*c[1]) - a[1]*(b[0]*c[2] - b[2]*c[0]) + a[2]*(b[0]*c[1] - b[1]*c[0])
                 for a, b, c in zip(p[::3], p[1::3], p[2::3])) / 6
    return volume, [(min(v), max(v)) for v in zip(*p)]

bad = 0
for name in ("tray.stl", "lid.stl"):
    (v1, b1), (v2, b2) = (shape(pathlib.Path(d) / name) for d in sys.argv[1:3])
    same = abs(v1 - v2) < 1 and all(abs(x - y) < 0.01 for s, t in zip(b1, b2) for x, y in zip(s, t))
    print(f"{name}: {'same' if same else 'DIFFERENT, run print/build.sh'} ({v1:.1f} and {v2:.1f} mm3)"); bad += not same
sys.exit(bad > 0)
