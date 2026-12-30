#!/usr/bin/env python3
"""Wiring data of the cable and the board, and the diagram docs/images/pinout.svg.

Cable: Yaesu FTM-150R/E Advance Manual (2411-A), page 16.
Board: KiCad files of the CM108 Radio Widget, github.com/tomwardill/cm108radiowidget.
"""
import pathlib

# pin, wire, colour, Yaesu name, board pad, KiCad pad, part in series, what it carries, direction
USED = [
    (3, "Red", "#d23b30", "PKS (PTT)", "PTT", "J5", "680 Ω", "Transmit key", "to radio"),
    (1, "Brown", "#7a4a26", "PKD", "OUT", "J6", "680 Ω", "Audio to transmit", "to radio"),
    (5, "Yellow", "#e2b714", "RX 1200", "IN", "J7", "680 Ω", "Received audio", "to computer"),
    (6, "Green", "#3d9b4f", "PK SQL", "SQL", "J8", "680 Ω", "Squelch (optional)", "to computer"),
    (2, "Black, thick", "#222222", "GND", "GND", "J9", "Fuse", "Ground", ""),
]
UNUSED = [
    (4, "Orange", "#ef8a1f", "RX 9600"), (7, "Blue", "#2f6fc4", "TXD"), (8, "Grey", "#9aa0a6", "RXD"),
    (9, "White", "#ffffff", "CTS"), (10, "Black, thin", "#222222", "RTS"),
]


def svg():
    o = []
    def text(x, y, s, size=17, w=400, a="start", c="#1f2a35"):
        o.append(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{w}" text-anchor="{a}" fill="{c}">{s}</text>')
    def line(x1, x2, y, c, w=7):
        o.append(f'<path d="M{x1} {y}H{x2}" stroke="#1f2a35" stroke-width="{w + 2.5}"/><path d="M{x1} {y}H{x2}" stroke="{c}" stroke-width="{w}"/>')
    text(30, 40, "Yaesu CT-167", 23, 700); text(30, 64, "wires at the open end", 15, c="#5b6875")
    text(505, 40, "Protection", 23, 700, "middle"); text(505, 64, "in the case", 15, a="middle", c="#5b6875")
    text(690, 40, "CM108 Radio Widget V1.1", 23, 700); text(690, 64, "component side up, USB to the right", 15, c="#5b6875")
    # board, to scale: 13.6 px per mm, pads 3.75 mm apart
    s = 13.6; bx, by = 700, 92; w, h = 270, 20.9*s
    o.append(f'<path d="M{bx} {by}H{bx + w}l-12 {h/4:.0f}l12 {h/4:.0f}l-12 {h/4:.0f}l12 {h/4:.0f}H{bx}z" fill="#1f8a4c" stroke="#125c31" stroke-width="2"/>')
    y0 = by + h/2 - 7.5*s
    for i, (pin, wire, c, name, pad, ref, part, use, way) in enumerate(USED):
        y = y0 + i*3.75*s; px = bx + 3*s
        line(262, px, y, c, 10 if pad == "GND" else 7)
        text(30, y - 3, f'<tspan font-weight="700">{pin}</tspan>&#160; {wire}'); text(30, y + 15, name, 13.5, c="#5b6875")
        o.append(f'<rect x="430" y="{y - 14}" width="150" height="28" rx="5" fill="{"#fff3d6" if pad == "GND" else "#e6eef8"}" stroke="#1f2a35" stroke-width="1.6"/>')
        text(505, y + 5.5, part + (" 50 mA" if pad == "GND" else ""), 15, 600, "middle")
        if way:
            d, x = (1, 345) if way == "to radio" else (-1, 345)
            o.append(f'<path d="M{x + 9*d} {y - 11}l{-20*d} 11l{20*d} 11z" fill="#1f2a35"/>')
        o.append(f'<rect x="{px - 11}" y="{y - 11}" width="22" height="22" fill="#e9ecef"/><circle cx="{px}" cy="{y}" r="6.5" fill="{c}" stroke="#1f2a35"/>')
        text(px + 24, y + 7, pad, 20, 700, c="#ffffff"); text(px + 82, y + 6, f"{ref} · {use}", 13.5, c="#dff3e6")
    y = by + h + 48
    text(30, y, "Not used", 19, 700); text(30, y + 21, "insulate each one", 14, c="#5b6875"); text(30, y + 38, "on its own", 14, c="#5b6875")
    for i, (pin, wire, c, name) in enumerate(UNUSED):
        x = 190 + i*160
        line(x, x + 62, y + 2, c)
        o.append(f'<path d="M{x + 60} {y - 5}h16a7 7 0 0 1 0 14h-16z" fill="#39424c"/>')
        text(x, y + 28, f'<tspan font-weight="700">{pin}</tspan>&#160; {wire}', 15); text(x, y + 46, name, 13.5, c="#5b6875")
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 {y + 66:.0f}" font-family="Open Sans, Liberation Sans, Arial, sans-serif" role="img" '
            'aria-label="Wiring diagram: red to PTT, brown to OUT, yellow to IN, green to SQL, each through 680 ohm; thick black to GND through a 50 mA resettable fuse">'
            '<rect width="100%" height="100%" rx="10" fill="#fbfcfd"/>' + "".join(o) + "</svg>")


if __name__ == "__main__":
    out = pathlib.Path(__file__).resolve().parent/"images"/"pinout.svg"
    out.parent.mkdir(exist_ok=True); out.write_text(svg() + "\n"); print("wrote", out)
