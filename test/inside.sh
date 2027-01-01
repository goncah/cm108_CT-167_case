#!/usr/bin/env bash
# Runs inside the container, see run.sh. The repository is in /repo, read-only.
set -uo pipefail
cd /repo
tmp=$(mktemp -d); trap 'rm -rf "$tmp"' EXIT

model() { print/check.sh; }      # the nine collision checks, and the meshes in print/stl

stl() {  # the files in print/stl are up to date with cm108_ct167_case.scad
    local p
    for p in tray lid; do
        openscad --hardwarnings -o "$tmp/$p.stl" -D "PART=\"$p\"" cm108_ct167_case.scad >"$tmp/log" 2>&1 \
            || { cat "$tmp/log"; return 1; }
    done
    python3 -B test/compare_stl.py print/stl "$tmp"; }

pinout() { python3 -B test/check_pinout.py; }

docs() { python3 -B test/check_links.py; }

[ $# -gt 0 ] || set -- model stl pinout docs
fail=0; sum=""
for t in "$@"; do
    case $t in model|stl|pinout|docs) ;; *) echo "unknown test: $t (model, stl, pinout, docs)"; exit 2;; esac
    echo "=== $t"
    if "$t"; then sum+="  $t: ok"$'\n'; else sum+="  $t: FAILED"$'\n'; fail=1; fi
done
printf '=== result\n%s' "$sum"; exit $fail
