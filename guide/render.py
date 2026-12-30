"""Renders the scenes of scenes.scad and projects 3D points to image positions."""
import math, os, pathlib, subprocess
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
here = pathlib.Path(__file__).resolve().parent
# name: (centre, rotation, distance, (w, h))
V = {
 "cover":     ((44, 0, 6), (52, 0, -38), 235, (1500, 950)),
 "explode":   ((44, 0, 28), (62, 0, -30), 330, (1300, 1150)),
 "p_tray":    ((37, 0, 6), (42, 0, -25), 190, (900, 560)),
 "p_lid":     ((37, 0, 4), (42, 0, -25), 190, (900, 560)),
 "top":       ((20, 0, 6), (0, 0, 180), 85, (1200, 720)),
 "bottom":    ((20, 0, 6), (180, 0, 180), 85, (1200, 720)),
 "dry":       ((30, 0, 9), (62, 0, -28), 190, (1300, 720)),
 "resistors": ((32, 0, 6), (48, 0, 25), 120, (1200, 760)),
 "bend":      ((42, 0, 6.5), (90, 0, 0), 52, (1200, 560)),
 "fuse":      ((43, 2.2, 5), (42, 0, 160), 74, (1200, 760)),
 "wired":     ((52, 0, 6), (40, 0, 20), 165, (1300, 700)),
 "inside":    ((42, 0, 6), (0, 0, 0), 175, (1500, 620)),
 "nuts":      ((66, 0, 4), (125, 0, 30), 120, (1000, 760)),
 "drop":      ((45, 0, 10), (62, 0, -28), 230, (1300, 800)),
 "hook":      ((42, 0, 12), (68, 0, -28), 215, (1300, 760)),
 "close":     ((50, 0, 10), (58, 0, -30), 215, (1300, 760)),
}

def project(view, p):
    """Fraction (x, y) of the image at which 3D point p appears."""
    c, r, dist, (w, h) = V[view]
    x, y, z = (a - b for a, b in zip(p, c))
    ax, ay, az = (math.radians(v) for v in (90 - r[0], -r[1], -r[2]))
    x, y = x*math.cos(az) - y*math.sin(az), x*math.sin(az) + y*math.cos(az)
    x, z = x*math.cos(ay) + z*math.sin(ay), -x*math.sin(ay) + z*math.cos(ay)
    y, z = y*math.cos(ax) - z*math.sin(ax), y*math.sin(ax) + z*math.cos(ax)
    half = dist * math.tan(math.radians(22.5/2))
    return 0.5 + x/half/2*h/w, 0.5 - z/half/2

def render(out, names=None):
    def one(n):
        c, r, dist, (w, h) = V[n]
        f = out/f"{n}.png"
        cmd = ["openscad", "-o", str(f), "-D", f'SCENE="{n}"', f"--imgsize={2*w},{2*h}", "--projection=o",
               "--colorscheme=Tomorrow", "--camera=" + ",".join(map(str, (*c, *r, dist))), str(here/"scenes.scad")]
        p = subprocess.run(cmd, capture_output=True, text=True)
        bad = [l for l in p.stderr.splitlines() if "WARN" in l or "ERROR" in l]
        if p.returncode or bad: print(n, p.returncode, bad[:3])
        Image.open(f).convert("RGB").resize((w, h), Image.LANCZOS).save(f)
    with ThreadPoolExecutor(min(12, max(1, (os.cpu_count() or 2) - 2))) as ex: list(ex.map(one, names or V))

if __name__ == "__main__":
    import sys
    o = pathlib.Path(sys.argv[1]); o.mkdir(exist_ok=True, parents=True); render(o, sys.argv[2:] or None)
