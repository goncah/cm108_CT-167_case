#!/usr/bin/env python3
"""Checks the links between the documents of this repository: files and headings."""
import pathlib, re, sys

root = pathlib.Path(__file__).resolve().parent.parent

def anchor(heading):
    h = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", re.sub(r"[`*]|<[^>]+>", "", heading.strip().lower()))
    return re.sub(r"[^\w\- ]", "", h).replace(" ", "-")

bad = count = 0
docs = [p for p in sorted(root.rglob("*.md"))]
for p in docs:
    text = re.sub(r"(?s)```.*?```", "", p.read_text())
    for groups in re.findall(r'\]\(([^)\s]+)\)|(?:href|src)="([^"]+)"', text):
        link = "".join(groups)
        if link.startswith(("http", "../../")): continue      # other sites, and pages of GitHub
        count += 1
        name, _, frag = link.partition("#")
        target = (p.parent / name).resolve() if name else p
        if not target.exists(): print(f"{p.relative_to(root)}: {link} does not exist"); bad += 1
        elif frag and frag not in [anchor(h) for h in re.findall(r"(?m)^#+ (.*)$", target.read_text())]:
            print(f"{p.relative_to(root)}: no heading for {link}"); bad += 1
print(f"{count} links in {len(docs)} documents, {bad} broken")
sys.exit(bad > 0)
