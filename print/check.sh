#!/usr/bin/env bash
# Run the collision checks of the model side by side, then check the meshes in
# print/stl. Extra arguments go to OpenSCAD:  print/check.sh -D CABLE_D=4.2
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
export scad="$here/../cm108_ct167_case.scad" tmp; tmp=$(mktemp -d); trap 'rm -rf "$tmp"' EXIT
names=("" "tray against lid" "board in the tray" "board against the lid" "board going into the tray"
       "lid being hooked in and turned down" "USB plug" "parts in the wiring space" "screws and nuts"
       "ribs bite into the cable")
jobs=()                         # check:pose; 4 and 5 follow a movement, 7 has groups of parts
for n in 1 2 3 6 8 9; do jobs+=("$n:-1"); done
for p in 0 1 2 3 4 5 6 7; do jobs+=("4:$p"); done
for p in 0 1 2 3 4 5 6; do jobs+=("5:$p"); done
for p in 0 1 2 3; do jobs+=("7:$p"); done
one() { local j=$1; shift
    openscad -o "$tmp/$j.stl" "$@" -D 'PART="check"' -D CHECK="${j%:*}" -D POSE="${j#*:}" "$scad" >"$tmp/$j.log" 2>&1 || true; }
export -f one
par=$(( $(nproc) > 3 ? $(nproc) - 2 : 1 )); [ $par -le 12 ] || par=12
printf '%s\n' "${jobs[@]}" | xargs -P "$par" -I{} bash -c 'one "$@"' _ {} "$@"
fail=0
for j in $(printf '%s\n' "${jobs[@]}" | sort -t: -k1n -k2n); do
    n=${j%:*}; t="check $n, ${names[$n]}"; [ "${j#*:}" = -1 ] || t="$t, position ${j#*:}"
    if grep -qE "ERROR|WARNING" "$tmp/$j.log"; then echo "$t: OPENSCAD PROBLEM"; cat "$tmp/$j.log"; fail=1; continue; fi
    has=no; [ -s "$tmp/$j.stl" ] && grep -q vertex "$tmp/$j.stl" && has=yes
    # "empty" must be said in so many words: anything else means that the check did not run
    [ $has = yes ] || grep -q "top level object is empty" "$tmp/$j.log" || { echo "$t: DID NOT RUN"; cat "$tmp/$j.log"; fail=1; continue; }
    want=no; [ "$n" = 9 ] && want=yes       # the cable must be gripped
    if [ $has = $want ]; then echo "$t: ok"; else
        echo "$t: FAILED (overlap: $has)"; fail=1
        [ $has = no ] || python3 "$here/stl_info.py" "$tmp/$j.stl"; fi
done
if ls "$here"/stl/*.stl >/dev/null 2>&1; then
    out=$(python3 "$here/stl_info.py" "$here"/stl/*.stl); echo "$out"
    [ "$(grep -c "open edges 0  bodies 1$" <<<"$out")" = "$(wc -l <<<"$out")" ] || { echo "a mesh is not one closed body"; fail=1; }
fi
exit $fail
