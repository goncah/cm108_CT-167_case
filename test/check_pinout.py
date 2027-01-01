#!/usr/bin/env python3
"""Checks that the wiring is the same in docs/pinout.py, the diagram, the README and the model."""
import pathlib, re, sys

root = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(root/"docs"))
import pinout

SHORT = {"Red": "RED", "Brown": "BRN", "Yellow": "YEL", "Green": "GRN", "Black, thick": "BLK"}
want = {pad: (pin, wire) for pin, wire, _, _, pad, *_ in pinout.USED}
bad = []

if (root/"docs/images/pinout.svg").read_text() != pinout.svg() + "\n":
    bad.append("docs/images/pinout.svg is old: run docs/pinout.py")

scad = re.search(r"^PADS = \[(.*)\];", (root/"cm108_ct167_case.scad").read_text(), re.M)[1]
engraved = dict(re.findall(r'\["(\w+)", [-\d.]+, "(\w+)"\]', scad))
if engraved != {pad: SHORT[wire] for pad, (_, wire) in want.items()}:
    bad.append(f"PADS in the model differs: {engraved}")

readme = {}
for line in (root/"README.md").read_text().splitlines():
    c = [x.replace("*", "").strip() for x in line.strip("|").split("|")]
    if len(c) == 6 and c[0].isdigit() and "(J" in c[4]: readme[c[4].split()[0]] = (int(c[0]), c[1])
if readme != want: bad.append(f"the table in README.md differs: {readme}")

print("\n".join(bad) or f"{len(want)} wires: the same in docs/pinout.py, the diagram, the README and the model")
sys.exit(bool(bad))
