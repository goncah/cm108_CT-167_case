#!/usr/bin/env bash
# Rebuild print/stl/*.stl and the Bambu Studio project from cm108_ct167_case.scad
# (one plate: tray and lid). Extra arguments go to OpenSCAD:
#   print/build.sh -D CABLE_D=4.2
# Needs openscad, python3 and Bambu Studio (flatpak, started once).
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
stl="$here/stl"
sysdir="${BBL_SYSTEM_DIR:-}"
for d in "$HOME/.config/BambuStudio/system/BBL" \
         "$HOME/.var/app/com.bambulab.BambuStudio/config/BambuStudio/system/BBL"; do
    [ -z "$sysdir" ] && [ -d "$d" ] && sysdir="$d"
done
[ -n "$sysdir" ] || { echo "Bambu Studio profiles not found; start Bambu Studio once" >&2; exit 1; }
# Inside the project: the flatpak cannot read the host's /tmp
work=$(mktemp -d "$here/.work.XXXXXX"); trap 'rm -rf "$work"' EXIT
if command -v bambu-studio >/dev/null; then bambu=(bambu-studio)
else bambu=(flatpak run --filesystem="$here" com.bambulab.BambuStudio); fi

echo "== STL export and presets"
"$here/export_stl.sh" "$@" & export_pid=$!
flat() { python3 "$here/bambu/flatten_preset.py" "$1" "$sysdir" "$2"; }
flat "$sysdir/machine/Bambu Lab A1 0.4 nozzle.json" "$work/machine.json"
flat "$here/bambu/process.json" "$work/process.json"
flat "$sysdir/filament/Bambu PETG HF @BBL A1.json" "$work/petg.json"
wait "$export_pid"

echo "== Project"
python3 - "$stl" > "$work/plates.json" <<'PY'
import json, sys
json.dump({"plates": [{
    # placed by hand: "arrange" leaves 2 mm between the parts, too little for two brims
    "plate_name": "Tray and lid", "need_arrange": False,
    "plate_params": {"curr_bed_type": "Textured PEI Plate"},
    "objects": [{"path": f"{sys.argv[1]}/{p}.stl", "count": 1, "filaments": [1],
                 "pos_x": [128 - 37.3], "pos_y": [y], "pos_z": [0]} for p, y in (("tray", 107), ("lid", 149))]}]}, sys.stdout)
PY
(cd "$work" && "${bambu[@]}" \
    --load-settings "$work/machine.json;$work/process.json" \
    --load-filaments "$work/petg.json" \
    --load-assemble-list "$work/plates.json" \
    --arrange 0 --export-3mf "$work/project.3mf") > "$work/log" 2>&1 || { tail -20 "$work/log"; exit 1; }
python3 "$here/bambu/finish_project.py" "$work/project.3mf" "$here/bambu/process.json" \
    "#2B2E33" "$here/cm108_ct167_case_A1_PETG.3mf"
