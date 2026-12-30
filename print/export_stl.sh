#!/usr/bin/env bash
# Export print/stl/*.stl, one OpenSCAD process per part.
# Extra arguments go to OpenSCAD:  print/export_stl.sh -D 'CALLSIGN="N0CALL"'
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
scad="$here/../cm108_ct167_case.scad"; stl="$here/stl"; mkdir -p "$stl"
pids=()
for p in tray lid; do
    (openscad -q -o "$stl/$p.tmp.stl" "$@" -D "PART=\"$p\"" "$scad" && mv "$stl/$p.tmp.stl" "$stl/$p.stl") & pids+=($!)
done
for i in "${pids[@]}"; do wait "$i"; done
python3 "$here/stl_info.py" "$stl/tray.stl" "$stl/lid.stl"
