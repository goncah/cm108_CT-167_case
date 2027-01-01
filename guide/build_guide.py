#!/usr/bin/env python3
"""Builds cm108_ct167_assembly_guide.pdf and the README pictures in docs/images.
Run print/build.sh first: the pictures show the STL files.
Needs openscad, Pillow and google-chrome.   usage: guide/build_guide.py [work dir]
"""
import json, pathlib, re, subprocess, sys, tempfile
from PIL import Image
from render import V, project, render
here = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent/"docs"))
import pinout
tmp = None if len(sys.argv) > 1 else tempfile.TemporaryDirectory()
work = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else tmp.name)
work.mkdir(parents=True, exist_ok=True)
render(work)
CALLSIGN = re.search(r'^CALLSIGN\s*=\s*"([^"]*)"', (here.parent/"cm108_ct167_case.scad").read_text(), re.M)[1]      # the one engraved on the lid

DOCS = {}                       # README pictures: name -> (width in mm, html, width in pixels)
def fig(view, width, labels=(), cap="", crop=(0, 0, 1, 1), doc_as=None, doc_px=900):
    """labels: (text, 3D target or None, label position in % of the picture[, css class])"""
    if doc_as: DOCS[doc_as] = (width, fig(view, width, labels, "", crop), doc_px)
    w, h = V[view][3]
    x0, y0, x1, y1 = crop; cw, ch = x1 - x0, y1 - y0
    lines = spans = ""
    for l in labels:
        text, tgt, (lx, ly) = l[:3]; cls = l[3] if len(l) > 3 else ""
        if tgt:
            x, y = project(view, tgt); x, y = (x - x0)/cw*100, (y - y0)/ch*100
            lines += f'<line x1="{lx}%" y1="{ly}%" x2="{x:.2f}%" y2="{y:.2f}%"/><circle cx="{x:.2f}%" cy="{y:.2f}%" r="2.6"/>'
        spans += f'<span class="lb {cls}" style="left:{lx}%;top:{ly}%">{text}</span>'
    return (f'<figure style="width:{width}mm"><div class="im" style="aspect-ratio:{w*cw}/{h*ch}">'
            f'<img src="{view}.png" style="width:{100/cw}%;left:{-x0/cw*100}%;top:{-y0/ch*100}%">'
            f'<svg>{lines}</svg>{spans}</div>' + (f'<figcaption>{cap}</figcaption>' if cap else '') + '</figure>')

pages = []
def page(*html): pages.append("".join(html))
def step(n, title, *body): return f'<section class="step"><h2><b>{n}</b>{title}</h2>{"".join(body)}</section>'
def ol(*i, start=1): return f'<ol start="{start}">' + "".join(f"<li>{x}</li>" for x in i) + "</ol>"
def row(*i): return '<div class="row">' + "".join(i) + "</div>"
def txt(*h): return f'<div class="tx">{"".join(h)}</div>'
def box(t, h, k="tip"): return f'<div class="box {k}"><b>{t}</b> {h}</div>'
def table(head, *rows, cls=""):
    return (f'<table class="{cls}"><tr>' + "".join(f"<th>{c}</th>" for c in head) + "</tr>"
            + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows) + "</table>")
def dot(c): return f'<i class="dot" style="background:{c}"></i>'
COL = {u[1]: u[2] for u in pinout.USED + pinout.UNUSED}
Y = {"PTT": -7.5, "OUT": -3.75, "IN": 0, "SQL": 3.75, "GND": 7.5}

# ------------------------------------------------------------------ cover
page('<div class="cover"><p class="kick">Assembly guide</p><h1>CM108 case</h1>'
     '<p class="sub">Connects a computer to a Yaesu FTM-150 with a CM108 Radio Widget and a CT-167 cable</p>'
     f'<p class="call">{CALLSIGN}</p>',
     fig("cover", 172, crop=(.02, .03, .98, .97), doc_as="hero", doc_px=1200),
     '<div class="toc"><div><b>Prepare</b><br>What you need<br>Pinout<br>1&ensp;Print and try the board</div>'
     '<div><b>Solder</b><br>2&ensp;Prepare the cable<br>3&ensp;Fit the resistors<br>4&ensp;Fit the fuse<br>5&ensp;Join the cable</div>'
     '<div><b>Finish</b><br>6&ensp;Measure<br>7&ensp;Close the case<br>8&ensp;Set up and transmit<br>Test record</div></div>'
     + box("Built once.", "The first build works: sound in both directions and PTT. No measured values were recorded, and no fuse is visible in its photos. Fit the fuse in step 4. "
           "Take the measurements in step 6 before you connect a radio or a computer.", "warn") + '</div>')

# ---------------------------------------------------------- what you need
M = "https://mauser.pt/"; PID = M + "catalog/product_info.php?products_id="
def ref(r, slug=""): return f'<a href="{M + r + "/" + slug if slug else PID + r}">{r}</a>'
page('<h1>What you need</h1>',
     table(("Qty", "Part", "mauser.pt", "Used for"),
           (1, "CM108 Radio Widget V1.1, by Tom 2E0JJI", "", "USB sound card with PTT"),
           (1, "Yaesu CT-167 data cable, 3.7 mm thick", "", "To the DATA jack of the radio"),
           ("3 or 4", "Resistor 680 &Omega;, 0.6 W, metal film", ref("104-7034"), "Limit fault currents. The fourth is for SQL."),
           (1, "Resettable fuse RXEF005: 50 mA, 60 V", ref("095-0024", "te-connectivity-rxef005-fusivel-ptc-50ma-100ma-60v-8mm"), "Protects the ground wire"),
           ("20 cm", "Heat-shrink sleeve 2.4 mm", ref("096-0841", "manga-termoretractil-1m-2-1-2-4-1-2mm-preta"), "Joints and unused wires"),
           ("2 cm", "Heat-shrink sleeve 9.5 mm", ref("096-0844", "manga-termoretractil-1m-2-1-9-5-4-75mm-preta"), "Body of the fuse"),
           (1, "Cable tie, 2.5 mm wide", "", "Stops the cable from being pulled out"),
           (2, "Screw M3 &times; 12 mm, countersunk", ref("092-0057"), "Close the case"),
           (2, "Hex nut M3, 5.5 mm wide, 2.4 mm thick", ref("092-0158", "bossard-1241443-porca-sextavada-de-inox-m3"), "In the bottom of the tray")),
     '<p><b>Tools:</b> soldering iron with a fine tip, thin solder, solder wick or pump, multimeter, side cutters, wire stripper, screwdriver, and a lighter or hot-air gun for the sleeves.</p>',
     '<h3>Printed parts</h3>',
     row(f'<div class="part">{fig("p_tray", 82, crop=(.05,.08,.95,.95))}<b>Tray</b></div>', f'<div class="part">{fig("p_lid", 82, crop=(.05,.08,.95,.95))}<b>Lid</b></div>'),
     '<p>Both parts are on one plate: 1 h 14 min and 17 g of PETG, with a brim and without supports. The pictures use two colours to tell the parts apart.</p>',
     box("Soldering safely.", "Work in a well-aired room, wear eye protection when you cut leads, and wash your hands afterwards. Keep the hot iron and the hot-air gun away from the printed parts.", "warn"))

# ------------------------------------------------------------------ pinout
def pads(view, z): return [(p, (37.5, y, z), None) for p, y in Y.items()]
def padlabels(view, z, crop):
    out = []
    for p, y in Y.items():
        _, py = project(view, (37.5, y, z)); out.append((p, (37.5, y, z), (9, (py - crop[1])/(crop[3] - crop[1])*100), "k"))
    return out
cr = (.02, .1, .98, .9)
page('<h1>Pinout</h1>', '<div class="svg">' + pinout.svg() + '</div>',
     row(fig("top", 84, padlabels("top", 6, cr) + [("USB", None, (91, 72))], "<b>Component side.</b> USB on the right: PTT is at the top.", cr),
         fig("bottom", 84, padlabels("bottom", 4, cr) + [("USB", None, (90, 30))], "<b>Side with the pad names.</b> USB on the right: GND is at the top.", cr)),
     box("Two black wires.", "The <b>thick</b> black wire is ground. The <b>thin</b> black wire is RTS and stays unused. Tell them apart before you cut anything.", "warn"),
     box("IN and OUT are named from the computer's side.", "OUT is the sound that you transmit, and IN is the sound that you receive."),
     '<p class="src">Cable: Yaesu FTM-150R/E Advance Manual (2411-A), page 16, which also shows the pin numbers on the plug. Other radios use the same cable, but check their manuals. '
     'Board: KiCad files of the CM108 Radio Widget. For 9600 baud, use orange instead of yellow.</p>')

# ------------------------------------------------------------------ 1, 2
page(step(1, "Print and try the board",
        row(txt(ol("Print the plate and let it cool. Peel off the brim, and remove any strings from the USB opening and the cable groove.",
                   "Hold the board at an angle, component side up. Put its USB socket into the opening, then lower the other end.",
                   "It must lie flat on the two side ledges, in front of the two posts, without force.",
                   "Plug in your USB cable. It must go in fully.",
                   "Lay the CT-167 in its groove. The ribs should just hold it.")),
            fig("dry", 92, [("USB opening", (-2, 3.75, 7.5), (14, 90)), ("Ledge", (20, 9.6, 4.3), (30, 8)), ("Post", (42, 9.8, 7), (58, 6)), ("Cable groove", (71, 0, 6), (88, 84))], crop=(.08, .05, .95, .97))),
        box("Already used board?", "Clear old solder and loose strands from the pads with wick. Every hole must be open, and nothing may bridge two pads. Joints under the board may be 2 mm high at most."))
     + step(2, "Prepare the cable",
        ol("Cut off the bare ends if they are untidy. Remove <b>45 mm</b> of the outer jacket. Don't nick the wires inside.",
           "Tighten the cable tie around the jacket, <b>2 mm from its end</b>. Cut off the tail. The tie must not slide.",
           "Cut a piece of <b>18 mm</b> from the end of the <b>thick black</b> wire and keep it: it becomes the link to the GND pad in step 4. Leave the rest of that wire long.",
           "Shorten red, brown and yellow to 20 mm, and green too if you use it. Strip and tin 3 mm.",
           "Cut the <b>unused</b> wires to different lengths between 5 and 15 mm: orange, blue, grey, white, thin black, and green if you don't use it. "
           "Shrink a piece of 2.4 mm sleeve over the end of <b>each one</b>. Nothing may touch: blue and orange are outputs of the radio.")
        + box("Do you need green (SQL)?", "Only if your program reads the squelch from the sound card, as AllStarLink and SvxLink can. "
              "The board sends squelch as a <b>volume down key</b>, so on a desktop computer it can turn your volume down. Packet programs such as Dire Wolf don't need it.")))

# ------------------------------------------------------------------ 3, 4
page(step(3, "Fit the resistors",
        row(txt(ol("Bend one lead of each 680 &Omega; resistor down at a right angle, <b>4 mm</b> from the body.",
                   "Put the leads into <b>PTT, OUT and IN</b> from the component side, and into <b>SQL</b> if you use it. The bodies lie side by side past the edge of the board, about 2 mm above it.",
                   "Solder them on the other side. Trim to <b>2 mm or less</b>.",
                   "Shorten the free leads to about 5 mm and tin them."),
                box("Check the value", "with a meter: blue, grey, black, black, brown is 680 &Omega;.")),
            fig("resistors", 92, [("PTT", (37.5, -7.5, 6), (62, 92), "k"), ("OUT", (37.5, -3.75, 6), (49, 84), "k"), ("IN", (37.5, 0, 6), (91, 24), "k"), ("SQL", (37.5, 3.75, 6), (82, 15), "k"), ("GND", (37.5, 7.5, 6), (72, 6), "k")], crop=(.02, .0, .98, 1))),
        row(fig("bend", 100, [("4 mm", (39.5, -7.5, 8.2), (58, 10)), ("2 mm or less", (37.6, -7.5, 3.6), (38, 90)), ("Component side", (31, -7.5, 6), (18, 12))], crop=(.0, .08, 1, .92))))
     + step(4, "Fit the fuse",
        row(fig("fuse", 92, [("GND", (37.5, 7.5, 6), (76, 88), "k"), ("Link", (41.6, 7.8, 8), (60, 93)), ("Fuse", (52, 5.6, 5), (14, 90)), ("Free lead", (45.6, 3.05, 3.5), (13, 14)), ("Resistors, above", (45, -7.5, 9.4), (44, 8))]),
            txt(ol("Strip 3 mm at both ends of the 18 mm link. Solder one end into <b>GND</b>. If the strands don't fit the hole, solder a cut-off resistor lead into it and join the link to that.",
                   "Shorten both leads of the fuse to 5 mm.",
                   "Slide a 2.4 mm sleeve over the link, solder it to one lead of the fuse, and shrink the sleeve over the joint.",
                   "Bend the link so that the fuse lies flat, <b>below</b> the resistors, just past the end of the board."),
                box("Why a fuse in the ground wire?", "If the negative supply lead of the radio comes loose, its current looks for another way back: up to 11 A through this thin cable, the board and your computer. The fuse stops that and resets itself.")))))

# ------------------------------------------------------------------ 5, 6
page(step(5, "Join the cable",
        fig("wired", 172, [("PTT: red", (52, -7.5, 8.2), (40, 91), "k"), ("OUT: brown", (52, -3.75, 8.2), (55, 88), "k"), ("IN: yellow", (52, 0, 9), (56, 14), "k"), ("SQL: green", (52, 3.75, 9), (45, 8), "k"),
                           ("Cable tie", (63.4, 0, 12), (70, 24)), ("Fuse, under the wires", (53, 7.5, 4), (62, 34)), ("Jacket", (75, 0, 9), (84, 60))], crop=(.05, .08, .98, .95), doc_as="wiring", doc_px=1100),
        ol("Slide a 10 mm piece of 2.4 mm sleeve over each wire <b>before</b> you solder, and push it far back from the heat.",
           "Join red, brown, yellow (and green) to the resistors on <b>PTT, OUT, IN</b> (and <b>SQL</b>). Lay wire and lead side by side.",
           "Join the <b>thick black</b> wire to the free lead of the fuse.",
           "Slide the sleeves over the joints and shrink them. Then push the 9.5 mm sleeve over the fuse from its free end, and shrink it."))
     + step(6, "Measure before you connect anything",
        '<p>Unplug both USB and the radio. Set the multimeter to resistance. Measure from the pins of the round plug to the <b>pads on the board</b>. The pin numbers are on page 16 of the radio\'s Advance Manual.</p>'
        + table(("From plug pin", "To pad", "Must read", "Yours"),
                (f'3 {dot(COL["Red"])} red', "PTT", "about 680 &Omega;", ""), (f'1 {dot(COL["Brown"])} brown', "OUT", "about 680 &Omega;", ""),
                (f'5 {dot(COL["Yellow"])} yellow', "IN", "about 680 &Omega;", ""), (f'6 {dot(COL["Green"])} green', "SQL", "about 680 &Omega;, or nothing if unused", ""),
                (f'2 {dot(COL["Black, thick"])} thick black', "GND", "7 to 20 &Omega;", ""), ("4, 7, 8, 9 and 10", "each of the five pads", "nothing (open)", ""),
                ("Between pins 1, 3, 5, 6", "each other", "well above 2 k&Omega;", ""),
                ("2 thick black", "pins 1, 3, 5, 6", "well above 2 k&Omega;, one way round at least", ""), cls="log")
        + box("Capacitors and diodes on the board", "can make a reading climb slowly, or differ when you swap the probes. A steady value near 0, 680 or 1400 &Omega; between two pins means a short: find it first.", "check")))

# ------------------------------------------------------------------ 7
page(step(7, "Close the case",
        row(fig("nuts", 66, [("Nuts", (71, 7.5, -7), (84, 88))], crop=(.0, .05, 1, .95)),
            fig("drop", 104, [("1 USB first", (-1, 3.75, 8), (14, 84)), ("2 then down", (48, 0, 14), (48, 8))], crop=(.06, .1, .95, .98)))
        + ol("Press the two nuts into the pockets under the tray, all the way in. If one is tight, pull it in with a screw from above.",
             "Put the USB socket into its opening and lower the board and the wires together. The fuse goes on the floor, past the end of the board.",
             "Press the cable into the groove. The <b>cable tie sits inside</b>, right against the clamp. Fold the spare wire above the resistors, away from the screw holes.")
        + fig("inside", 172, [("PTT", (37.5, -7.5, 6), (30, 92), "k"), ("GND", (37.5, 7.5, 6), (30, 8), "k"), ("Fuse", (52, 7, 5), (50, 8)), ("Posts", (42, 9.9, 7), (41, 8)), ("Cable tie inside", (63.4, -2.5, 8), (62, 92)), ("Clamp", (70, -5, 7), (78, 92)), ("Screw holes", (71, 7.5, 7), (72, 8))],
              crop=(.17, .14, .93, .86), doc_as="inside", doc_px=1100)
        + row(fig("hook", 84, [("1 hook in", (0.6, -6, 14.5), (14, 22)), ("2 turn down", (74, 0, 28), (56, 8))], crop=(.06, .08, .95, .97)),
              fig("close", 84, [("M3 &times; 12", (71, -7.5, 24), (90, 22))], crop=(.06, .08, .95, .97)))
        + ol("Hold the lid at an angle. Hook its slanted front edge under the lip above the USB opening, then turn it down. No wire may be trapped.",
             "Fit both screws and tighten them evenly until the lid lies flat. Stop there: more force only crushes the cable.",
             "Pull the cable gently. It must not move.", start=4)))

# ------------------------------------------------------------------ 8
page(step(8, "Set up and transmit",
        '<h3>Computer first, without the radio</h3>'
        + ol("Plug in the USB cable. A sound card from C-Media appears (USB ID <code>0d8c:0139</code>), with no driver to install.",
             "Turn the <b>playback volume down to about 10 %</b>. The board can deliver up to 1.25 V, far more than most radios need. Turn microphone boost and automatic gain off.",
             "Turn off system sounds on this sound card, or your notifications go on the air.")
        + '<h3>Radio</h3>'
        + ol("Connect a <b>dummy load</b> and set the <b>lowest power</b>.",
             "Set <b>11 TOT</b>, the transmit time limit, to 1 minute. If a program or USB hangs, the radio stops by itself.",
             "Choose the band in <b>45 DATA BAND</b> and leave <b>46 DATA SPEED</b> on 1200 bps.",
             "Switch the radio <b>off</b>, connect the CT-167 to its DATA jack, and switch it on. It must stay in receive.")
        + '<h3>First transmission</h3>'
        + ol("Key PTT from your program. PTT is on <b>GPIO 3</b> of the CM108. With Dire Wolf, put <code>PTT CM108</code> in the configuration and run <code>direwolf -x p</code>: it keys the radio without sound. Stop it with Ctrl-C.",
             "Send a tone and listen on a second receiver. Raise the volume until the sound is clear, and stop before it gets louder but rougher.",
             "Set the recording level so that normal signals stay well below full scale.")
        + box("The radio doesn't key?", "Measure between the red wire and ground while PTT is on. If more than about 0.5 V is left, the radio needs more current than 680 &Omega; allows: use 240 &Omega; for PTT only.")
        + box("Transmitting", "needs an amateur licence. Listen first, and watch the radio the whole time while a computer controls it.", "warn"))
     + '<h3>Test record</h3>'
     + table(("Test", "Result", "Date"), ("Board, USB plug and cable fit without force", "", ""), ("Lid closes flat, and the cable holds when pulled", "", ""), ("Readings of step 6 are right", "", ""),
             ("Computer finds the sound card", "", ""), ("Radio receives and transmits, and returns to receive", "", ""), ("Sound is clean at 5 W and at full power", "", ""), cls="log w3"))

# ----------------------------------------------------------- README extras
DOCS["exploded"] = (150, fig("explode", 150, [("M3 &times; 12 screws", (71, 7.5, 66), (88, 8)), ("Lid", (20, -5, 52), (22, 26)), ("CM108 board", (10, -8, 22), (12, 50)), ("Protection parts", (47, -7, 25), (58, 66)),
    ("Cable tie", (63.4, 0, 28), (84, 58)), ("CT-167", (95, 0, 24), (93, 44)), ("Tray", (30, -12.8, 6), (36, 92)), ("M3 nuts", (71, -7.5, -10), (86, 90))], crop=(.05, .03, .97, .95)), 1000)

CSS = """
@page{size:A4;margin:0} *{box-sizing:border-box} html{-webkit-print-color-adjust:exact}
body{margin:0;font:10.1pt/1.42 'Open Sans','Liberation Sans',sans-serif;color:#1f2a35}
.page{width:210mm;height:297mm;padding:14mm 17mm 16mm;position:relative;break-after:page;overflow:hidden}
.page:last-child{break-after:auto}
.foot{position:absolute;bottom:7mm;left:17mm;right:17mm;font-size:8pt;color:#7b8794;display:flex;justify-content:space-between}
h1{font-size:23pt;line-height:1.1;margin:0 0 5mm;color:#23384d} h3{font-size:12pt;margin:3.5mm 0 1.6mm;color:#23384d}
h2{font-size:16.5pt;line-height:1.2;margin:0 0 3.5mm;color:#23384d;display:flex;align-items:center;gap:4mm}
h2 b{background:#e8731a;color:#fff;border-radius:50%;width:10.5mm;height:10.5mm;display:flex;align-items:center;justify-content:center;font-size:14pt;flex:none}
.step+.step{margin-top:7mm} p{margin:0 0 2.5mm} ol{margin:0 0 2.5mm;padding-left:6mm} li{margin-bottom:1.3mm} li::marker{font-weight:700;color:#c85f10}
.row{display:flex;gap:6mm;align-items:center;margin-bottom:3mm;justify-content:center} .tx{flex:1;min-width:0}
figure{margin:0;flex:none}.step>figure{margin-bottom:3.5mm} figcaption{font-size:8.6pt;color:#4b5865;margin-top:1.5mm}
.im{position:relative;overflow:hidden;background:#f8f8f8;border-radius:2.5mm} .im img{position:absolute;max-width:none}
.im svg{position:absolute;inset:0;width:100%;height:100%} .im line{stroke:#1f2a35;stroke-width:1} .im circle{fill:#1f2a35;stroke:#fff;stroke-width:1}
.lb{position:absolute;transform:translate(-50%,-50%);background:#fff;border:.8px solid #1f2a35;border-radius:1.2mm;padding:.3mm 1.6mm;font-size:8pt;line-height:1.3;white-space:nowrap;font-weight:600}
.lb.k{background:#e8731a;color:#fff;border-color:#e8731a}
.box{border-left:1.2mm solid #e8731a;background:#fdf1e7;padding:2mm 3.5mm;margin:2.5mm 0;border-radius:0 1.5mm 1.5mm 0;font-size:9.5pt}
.warn{border-color:#b3261e;background:#fcecea}.check{border-color:#2e7d4f;background:#eaf5ee}
table{border-collapse:collapse;width:100%;font-size:9.4pt;margin-bottom:3mm} th{text-align:left;background:#23384d;color:#fff;padding:1.2mm 2mm;font-weight:600}
td{padding:1.2mm 2mm;border-bottom:.3mm solid #d8dee5;vertical-align:top} .log td{border:.3mm solid #c3ccd5}.log td:last-child{width:34mm}.w3 td:nth-child(2){width:50mm}
a{color:#a34d0c} .svg svg{width:100%;display:block;margin-bottom:4mm} .src{font-size:8.6pt;color:#4b5865}
.dot{display:inline-block;width:2.8mm;height:2.8mm;border-radius:50%;border:.3mm solid #1f2a35;vertical-align:-.3mm;margin:0 .6mm}
code{font:9pt 'Liberation Mono',monospace;background:#eef1f4;padding:0 1mm;border-radius:1mm}
.part{text-align:center}.part b{display:block;margin-top:1mm}
.cover{text-align:center;padding-top:14mm}.cover h1{font-size:42pt;margin:0 0 4mm}.kick{font-size:13pt;color:#c85f10;font-weight:600;margin:0 0 2mm}.sub{font-size:13pt;max-width:135mm;margin:0 auto 8mm}
.call{font-size:17pt;font-weight:700;letter-spacing:.6mm;color:#23384d;margin:0 0 6mm}
.cover figure{margin:0 auto 9mm}.toc{display:grid;grid-template-columns:repeat(3,auto);justify-content:space-between;text-align:left;font-size:10pt;line-height:1.75;margin:0 8mm 10mm}.cover .box{text-align:left}
"""
body = "".join(f'<div class="page">{p}' + (f'<div class="foot"><span>CM108 and CT-167 case: assembly guide</span><span>{CALLSIGN}</span><span>{i}</span></div>' if i > 1 else "") + '</div>'
               for i, p in enumerate(pages, 1))
html = work/"guide.html"
html.write_text(f'<!doctype html><html lang="en"><meta charset="utf-8"><title>CM108 and CT-167 case: assembly guide</title><style>{CSS}</style>{body}'
    # flag pages whose content does not fit
    '<script>onload=()=>{document.title+=[...document.querySelectorAll(".page")].map((p,i)=>{let b=Math.max(...[...p.children].filter(c=>c.className!="foot").map(c=>c.getBoundingClientRect().bottom))-p.getBoundingClientRect().top;return b>1122-50?" OVERFLOW:"+(i+1)+"("+Math.round(b-1072)+"px)":""}).join("")}</script></html>')
out = here/"cm108_ct167_assembly_guide.pdf"
chrome = ["google-chrome", "--headless=new", "--disable-gpu", f"--user-data-dir={work/'chrome'}"]
dom = subprocess.run(chrome + ["--dump-dom", html.as_uri()], capture_output=True, text=True).stdout
title = dom[dom.find("<title>"):dom.find("</title>")]
if "OVERFLOW" in title: print("WARNING", title)
subprocess.run(chrome + ["--no-pdf-header-footer", f"--print-to-pdf={out}", html.as_uri()], capture_output=True, check=True)
print("wrote", out)

# README pictures: the same figures, without captions, screenshot one below the other
SCALE = 3
dh = work/"docs.html"
dh.write_text(f'<!doctype html><html><meta charset="utf-8"><style>{CSS} body{{margin:0;background:#fff}} .doc{{padding:0;margin:0 0 10px}}</style>'
    + "".join(f'<div class="doc" id="{n}" style="width:{w}mm">{h}</div>' for n, (w, h, _) in DOCS.items())
    + '<script>onload=()=>{document.title=JSON.stringify(Object.fromEntries([...document.querySelectorAll(".doc")].map('
      'd=>{const r=d.firstElementChild.getBoundingClientRect();return [d.id,[r.left,r.top,r.right,r.bottom]]})))}</script></html>')
dom = subprocess.run(chrome + ["--dump-dom", dh.as_uri()], capture_output=True, text=True).stdout
rects = json.loads(dom[dom.find("<title>") + 7:dom.find("</title>")].replace("&quot;", '"'))
shot = work/"docs.png"
subprocess.run(chrome + ["--hide-scrollbars", f"--force-device-scale-factor={SCALE}", f"--window-size=900,{int(max(r[3] for r in rects.values())) + 20}",
                         f"--screenshot={shot}", dh.as_uri()], capture_output=True, check=True)
im = Image.open(shot).convert("RGB")
imgs = here.parent/"docs"/"images"; imgs.mkdir(parents=True, exist_ok=True)
for n, r in rects.items():
    c = im.crop(tuple(round(v*SCALE) for v in r)); px = DOCS[n][2]
    c.resize((px, round(c.height*px/c.width)), Image.LANCZOS).save(imgs/f"{n}.png", optimize=True)
print("wrote", len(rects), "pictures in", imgs)
