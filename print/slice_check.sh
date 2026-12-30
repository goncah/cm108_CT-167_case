#!/usr/bin/env bash
# Slice the Bambu Studio project to prove that it works; prints time, weight
# and warnings per plate. Leaves the project as it is.
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
work=$(mktemp -d "$here/.work.XXXXXX"); trap 'rm -rf "$work"' EXIT
if command -v bambu-studio >/dev/null; then bambu=(bambu-studio)
else bambu=(flatpak run --filesystem="$here" com.bambulab.BambuStudio); fi
cp "$here/cm108_ct167_case_A1_PETG.3mf" "$work/in.3mf"
(cd "$work" && "${bambu[@]}" --slice 0 --export-3mf out.3mf in.3mf) > "$work/log" 2>&1 || { tail -20 "$work/log"; exit 1; }
python3 - "$work/out.3mf" <<'PY'
import re, sys, zipfile
z = zipfile.ZipFile(sys.argv[1])
s = z.read("Metadata/slice_info.config").decode()
for p in re.findall(r"<plate>.*?</plate>", s, re.S):
    m = dict(re.findall(r'<metadata key="(\w+)" value="([^"]*)"', p))
    t = int(m["prediction"])
    print(f"plate {m['index']}: {t//3600} h {t%3600//60:02d} min, {sum(map(float, re.findall(r'used_g="([^"]+)"', p))):.0f} g, support {m.get('support_used')}")
    for w in re.findall(r'<warning msg="([^"]*)"', p):
        if "timelapse" not in w: print("    warning:", w)
PY
