// Case for the CM108 Radio Widget V1.1 (Tom 2E0JJI) and a Yaesu CT-167 cable
// SPDX-License-Identifier: CC-BY-SA-4.0
//
// Two parts, no supports. The tray holds the board, the protection parts and
// the cable. The lid hooks under the front wall, presses on the board and the
// cable, and is held by two M3 screws at the cable end.
//
// Assembled axes: x from the USB socket to the cable, y across, z up.
// The origin is the USB end of the board, on its centre line, on the outer
// bottom face of the case. Components face up. PTT is at -y, GND at +y.

/* [What to show] */
PART = "assembly"; // [assembly, exploded, tray, lid, check]
// Engraved on the lid: callsign, and what is inside
CALLSIGN = "CT7BUW";
LABEL = "CM108 / CT-167";
// Wire colours engraved in the tray, next to each pad
PIN_LABELS = true;
// Collision check to run with PART = "check" (see the README)
CHECK = 1; // [1:9]
// Checks 4 and 5 follow a movement and 7 has groups of parts: number of one of
// them, or -1 for all
POSE = -1;

/* [Board: measured 20.9 x 40.5 mm] */
PCB_L = 40.5;
PCB_W = 20.9;
PCB_T = 1.6;
// Gap on each long side and at the cable end
PCB_CLR = 0.25;
// Free height under the board, for the solder joints
PCB_GAP = 2.6;

/* [USB socket] */
// Centre of the socket, from the centre line of the board and above its top face
USB_Y = 3.75;
USB_Z = 1.5;
// How far the socket sticks out of the board, scaled from a photo
USB_OUT = 1.1;
// Opening for the socket itself
USB_HOLE = [9.4, 4.2];
// Recess for the housing of the plug
USB_PLUG = [13, 9];

/* [Cable] */
CABLE_D = 3.7;
// How deep each rib presses into the cable
CABLE_BITE = 0.5;

/* [Case] */
SIDE = 2.1;
FLOOR = 1.76;           // 0.2 mm first layer + 13 x 0.12 mm
LID = 1.76;
FRONT = 2.1;            // front wall
// Length of the wiring space between the board and the cable clamp
WIRING = 24.5;
CLAMP = 12;             // length of the cable clamp
CORNER = 3;
EDGE = 0.6;             // chamfer on the outer edges
// Gap between the lid and the tray
FIT = 0.2;

/* [Screws: 2 x M3x12 countersunk, 2 x M3 hex nut] */
SCREW_LEN = 12;
SCREW_D = 3.4;
HEAD_D = 6.4;
HEAD_DEPTH = 0.3;       // the head sits this far below the surface
NUT_AF = 5.7;           // 5.5 mm nut
NUT_H = 2.4;
SCREW_Y = 7.5;

/* [Hidden] */
$fn = 48;
e = 0.01;
FONT = "Liberation Sans:style=Bold";
// The checks leave out the engravings: faster, and slightly stricter
CHECKING = PART == "check";

YI = PCB_W/2 + PCB_CLR;                 // inner half width
YO = YI + SIDE;                         // outer half width
ZB = FLOOR + PCB_GAP;                   // underside of the board
ZT = ZB + PCB_T;                        // top of the board
ZU = ZT + USB_Z;                        // axis of the USB socket and of the cable
H = 0.2 + 0.12*round((2*ZU - 0.2)/0.12);// full height, a whole number of layers
ZL = H - LID;                           // the lid lies on the side walls here
XF = -0.3;                              // inner face of the front wall
X0 = XF - FRONT;                        // outer front face
XC = PCB_L + WIRING;                    // the cable clamp starts here
X1 = XC + CLAMP;                        // outer rear face
XS = XC + CLAMP/2;                      // screws
XR = -USB_OUT - 0.1;                    // floor of the plug recess
HOOK = 1.2;                             // how far the lid reaches under the front wall
PAD_X = 37.5;
PADS = [["PTT", -7.5, "RED"], ["OUT", -3.75, "BRN"], ["IN", 0, "YEL"], ["SQL", 3.75, "GRN"], ["GND", 7.5, "BLK"]];
NUT_TOP = 5.6;                          // 0.2 mm + 45 layers: ceiling of the nut pocket

echo(str("Outside: ", X1 - X0, " x ", 2*YO, " x ", H, " mm"));
echo(str("Screw tip at z = ", H - HEAD_DEPTH - SCREW_LEN, ", nut from ", NUT_TOP - NUT_H, " to ", NUT_TOP));

// ---------------------------------------------------------------- helpers
module outline(d=0) offset(CORNER - d) translate([X0 + CORNER, -YO + CORNER]) square([X1 - X0 - 2*CORNER, 2*(YO - CORNER)]);
// Outer block with chamfered bottom edges
module block(h) {
    hull() { linear_extrude(e) outline(EDGE); translate([0, 0, EDGE]) linear_extrude(e) outline(); }
    translate([0, 0, EDGE]) linear_extrude(h - EDGE) outline();
}
module box(x, y, z) translate([x[0], y[0], z[0]]) cube([x[1] - x[0], y[1] - y[0], z[1] - z[0]]);
module along_x(x0, x1) translate([x0, 0, 0]) rotate([90, 0, 90]) linear_extrude(x1 - x0) children();
module rounded(s, r) offset(r) square([s[0] - 2*r, s[1] - 2*r], center=true);
module at_screws() for (s = [-1, 1]) translate([XS, s*SCREW_Y, 0]) children();

// Pocket from z = 0 up to `depth`, with a screw hole above it. The two thin
// steps let the printer bridge the ceiling without supports.
module nut_pocket(depth, h) {
    cylinder(d=NUT_AF/cos(30), h=depth, $fn=6);
    translate([0, 0, -1]) cylinder(d=NUT_AF/cos(30) + 0.6, h=1.3, $fn=6);
    translate([0, 0, depth - e]) linear_extrude(0.12 + 2*e)
        intersection() { circle(d=NUT_AF/cos(30), $fn=6); square([SCREW_D, 20], center=true); }
    translate([0, 0, depth + 0.12]) linear_extrude(0.12 + e) square(SCREW_D, center=true);
    translate([0, 0, depth + 0.24]) cylinder(d=SCREW_D, h=h, $fn=32);
}

// Groove for the cable, with a rounded mouth at the outer end
module cable_groove(d) {
    along_x(XC - 1, X1 + 1) translate([0, ZU]) circle(d=d);
    translate([X1 - 1.2, 0, ZU]) rotate([0, 90, 0]) cylinder(d1=d, d2=d + 2.6, h=1.3);
    translate([XC - e, 0, ZU]) rotate([0, 90, 0]) cylinder(d1=d + 1.6, d2=d, h=0.8);
}
// Ribs that press into the cable from one side: s = -1 from below, 1 from above
module cable_ribs(xs, s) for (x = xs) intersection() {
    translate([x, 0, ZU]) rotate([90, 0, 90]) linear_extrude(1.6, center=true)
        difference() { circle(d=CABLE_D + 1.5); translate([0, -s*CABLE_BITE]) circle(d=CABLE_D); }
    box([x - 1, x + 1], [-5, 5], s < 0 ? [ZU - 5, ZU - 0.4] : [ZU + 0.4, ZU + 5]);
}
RIBS_TRAY = [XC + 2.4, XC + 8.8];
RIBS_LID = [XC + 5.6];

// Room for the lid. The front wall keeps a 45 degree lip that holds the lid down.
// g moves the edge away from the lip, to make the lid itself.
module lid_zone(g=0) rotate([90, 0, 0]) linear_extrude(2*YO + 2, center=true)
    polygon([[XF + g, ZL], [XF + HOOK + g, ZL + HOOK], [XF + HOOK + g, H + 1], [X1 + 1, H + 1], [X1 + 1, ZL]]);

// ------------------------------------------------------------------- tray
module tray() {
    difference() {
        block(H);
        lid_zone();
        front_chamfer();
        // board and wiring space
        box([XF, XC], [-YI, YI], [FLOOR, ZL + e]);
        // the upper half of the clamp belongs to the lid
        box([XC - e, X1 + 1], [-YI, YI], [ZU, H + 1]);
        cable_groove(CABLE_D + 0.2);
        // USB socket and plug
        translate([0, USB_Y, ZU]) {
            along_x(X0 - 1, XF + 1) rounded(USB_HOLE, 1);
            along_x(X0 - 1, XR) rounded(USB_PLUG, 2);
        }
        at_screws() translate([0, 0, -e]) nut_pocket(NUT_TOP + e, H);
        if (PIN_LABELS && !CHECKING) pin_labels();
    }
    ledges();
    stops();
    cable_ribs(RIBS_TRAY, -1);
}
module front_chamfer() translate([X0, 0, H]) rotate([0, 45, 0]) cube([EDGE*sqrt(2), 2*YO + 2, EDGE*sqrt(2)], center=true);
// The board lies on these. They end before the solder joints of the pads.
module ledges() for (s = [-1, 1]) scale([1, s, 1]) box([XF - e, 32.5], [YI - 1.45, YI + e], [FLOOR - e, ZB]);
// Take the push of the USB plug
module stops() for (s = [-1, 1]) scale([1, s, 1]) hull() {
    box([PCB_L + PCB_CLR, PCB_L + PCB_CLR + 2.6], [YI - 1.6, YI + e], [FLOOR - e, ZT]);
    box([PCB_L + PCB_CLR + 0.8, PCB_L + PCB_CLR + 2.6], [YI - 1.6, YI + e], [FLOOR - e, ZT + 1]);
}
module pin_labels() translate([0, 0, FLOOR - 0.48]) linear_extrude(2) for (p = PADS)
    translate([45.2, p[1]]) text(str(p[0], " ", p[2]), size=2.5, font=FONT, valign="center", spacing=1.1);

// -------------------------------------------------------------------- lid
module lid() {
    difference() {
        union() {
            intersection() {
                translate([0, 0, H]) mirror([0, 0, 1]) block(H);
                lid_zone(FIT*sqrt(2));
            }
            // locating lip, with room for the stops and the clamp
            for (s = [-1, 1]) scale([1, s, 1]) {
                box([3, XC - 0.5], [YI - FIT - 1.2, YI - FIT], [ZL - 1.6, ZL + e]);
                // press on the edges of the board
                for (x = [6, 24]) box([x, x + 8], [YI - FIT - 1.4, YI - FIT], [ZT + 0.1, ZL + e]);
            }
            // upper half of the cable clamp
            box([XC, X1 - e], [-YI + FIT, YI - FIT], [ZU + 0.3, ZL + e]);
        }
        cable_groove(CABLE_D + 0.2);
        at_screws() {
            translate([0, 0, -1]) cylinder(d=SCREW_D, h=H + 2, $fn=32);
            translate([0, 0, H - HEAD_DEPTH]) cylinder(d=HEAD_D, h=1);
            translate([0, 0, H - HEAD_DEPTH - (HEAD_D - SCREW_D)/2]) cylinder(d1=SCREW_D, d2=HEAD_D, h=(HEAD_D - SCREW_D)/2 + e);
        }
        if (!CHECKING) labels();
    }
    cable_ribs(RIBS_LID, 1);
}
module labels() translate([0, 0, H - 0.44]) linear_extrude(1) {
    translate([(X1 + X0)/2 - 5, 2.6]) text(CALLSIGN, size=8.4, font=FONT, halign="center", valign="center", spacing=1.06);
    translate([(X1 + X0)/2 - 5, -6]) text(LABEL, size=4.2, font=FONT, halign="center", valign="center", spacing=1.12);
}

// -------------------------------------------- things that go into the case
// Board with its components, at the positions of the KiCad file
module board(solder=true) {
    color("#1f8a4c") difference() {
        box([0, PCB_L], [-PCB_W/2, PCB_W/2], [ZB, ZT]);
        if (!CHECKING) for (p = PADS) translate([PAD_X, p[1], 0]) cylinder(d=1, h=20, $fn=20);
    }
    translate([0, 0, ZT]) {
        usb_socket();
        color("#26282b") translate([17.5, -3.75, 0]) { translate([0, 0, 0.8]) cube([7, 7, 1.4], center=true); }
        if (CHECKING) translate([17.5, -3.75, 0.8]) cube([9, 9, 1.6], center=true);
        else color("#c9ccd1") translate([17.5, -3.75, 0.15]) for (r = [0, 90]) rotate(r) for (i = [-5.5:5.5]) translate([0.5*i, 0, 0]) cube([0.22, 9, 0.25], center=true);
        color("#d8c9a4") translate([27.75, -2.25, 0.4]) cube([3.2, 2.5, 0.8], center=true);          // Y1
        color("#26282b") translate([31.5, 5.75, 0.6]) cube([2.8, 1.8, 1.2], center=true);            // D1
        color("#26282b") translate([32.75, -6, 0.55]) cube([1.3, 2.9, 1.1], center=true);            // Q1
        color("#26282b") translate([10.25, 5.75, 0.45]) cube([2, 1.25, 0.9], center=true);           // L1
        color("#b89468") for (c = [[3.75, -5.75], [7.25, -5.75], [3.75, -3], [7.25, -3], [22.25, 5], [22.25, 3], [22.25, 7], [32, -1.5], [27.75, -5.5],
                                   [10.25, 4], [10.25, 2.5], [10.25, 0.5]]) translate([c[0], c[1], 0.4]) cube([1.6, 0.8, 0.8], center=true);
    }
    if (!CHECKING) color("#d9dbde") for (p = PADS) for (z = [ZB - 0.04, ZT - 0.02]) translate([PAD_X - 0.85, p[1] - 0.85, z]) difference() {
        cube([1.7, 1.7, 0.06]); translate([0.85, 0.85, -1]) cylinder(d=1, h=3, $fn=20); }
    if (solder) color("#c9ccd1") for (p = PADS) translate([PAD_X, p[1], ZB - 1.8]) cylinder(d1=0.8, d2=2.4, h=1.8);
}
module usb_socket() color("#d5d8dc") translate([0, USB_Y, USB_Z]) difference() {
    union() {
        along_x(-USB_OUT + 0.6, 5) rounded([7.5, 2.8], 0.6);
        hull() { along_x(-USB_OUT, -USB_OUT + 0.1) rounded([8.2, 3.4], 0.6); along_x(-USB_OUT + 0.9, -USB_OUT + 1) rounded([7.5, 2.8], 0.6); }
    }
    along_x(-USB_OUT - 1, 4) rounded([6.9, 2], 0.4);
}
// Largest plug housing that fits, in place
module usb_plug(s=[12.4, 8.4]) color("#33363a") translate([0, USB_Y, ZU]) {
    along_x(-USB_OUT - 20, -USB_OUT - 0.1) rounded(s, 2);
    along_x(-USB_OUT - 0.2, 3) rounded([6.7, 1.8], 0.3);
}
WIRE = ["#d23b30", "#7a4a26", "#f0cf2a", "#3d9b4f", "#222222"];
R_X = 41.6;                             // resistor bodies start here
R_Z = ZT + 2.2;
module resistor(y, on=true) {
    color("#c9ccd1") {
        translate([PAD_X, y, ZB - 1.2]) cylinder(d=0.6, h=R_Z - ZB + 1.2, $fn=16);
        translate([PAD_X, y, R_Z]) rotate([0, 90, 0]) cylinder(d=0.6, h=R_X - PAD_X + 11.6, $fn=16);
        translate([PAD_X, y, R_Z]) sphere(d=0.6, $fn=16);
    }
    color("#5a86b8") translate([R_X, y, R_Z]) rotate([0, 90, 0]) { cylinder(d=2.1, h=6.4); cylinder(d=2.5, h=1.5); translate([0, 0, 4.9]) cylinder(d=2.5, h=1.5); }
    for (b = [[2, "#2a58a5"], [2.8, "#9aa0a6"], [3.6, "#222222"], [4.4, "#222222"], [5.4, "#7a4a26"]])      // 680 ohm, 1 %
        color(b[1]) translate([R_X + b[0], y, R_Z]) rotate([0, 90, 0]) cylinder(d=2.54, h=0.45);
}
// Heat-shrink sleeve over the joint between a resistor and its wire
module sleeve(y, c) color(c) translate([R_X + 7, y, R_Z]) rotate([0, 90, 0]) cylinder(d=2.2, h=6.5);
// In the checks: fewer steps and coarser beads, made larger so that they contain the real shape
module bead(d) if (CHECKING) cube(d, center=true); else sphere(d=d, $fn=14);
module path(pts, d) for (i = [0:len(pts) - 2]) hull() { translate(pts[i]) bead(d); translate(pts[i + 1]) bead(d); }
function bez(a, b, c, d, n=CHECKING ? 7 : 14) = [for (i = [0:n]) let (t = i/n) a*pow(1 - t, 3) + 3*b*t*pow(1 - t, 2) + 3*c*t*t*(1 - t) + d*pow(t, 3)];
// Resettable fuse, flat on the floor. A link of thick black wire joins it to the GND pad.
module ptc(link=true) {
    z = FLOOR + 1.75;
    color("#e0a92e") translate([52, 5.6, z]) hull() for (k = [-1.1, 1.1]) translate([0, 0, k]) cylinder(d=8, h=e);
    color("#c9ccd1") for (y = [3.05, 8.15]) path([[49.5, y, z], [44.4, y, z]], 0.6);
    if (link) color(WIRE[4]) {
        path(concat([[PAD_X, 7.5, ZB - 1], [PAD_X, 7.5, ZT + 0.6]], bez([PAD_X, 7.5, ZT + 0.6], [PAD_X, 7.5, ZT + 3], [42.2, 7.8, ZT + 2.6], [42.2, 7.8, ZB]), bez([42.2, 7.8, ZB], [42.2, 7.9, z + 0.4], [42.6, 8.15, z], [45, 8.15, z])), 1);
        translate([43.6, 8.15, z]) rotate([0, 90, 0]) cylinder(d=2, h=3.6);
    }
}
module wires(sql=true) {
    xj = R_X + 11; xe = XC - 5.5;
    for (i = [0:3]) if (sql || i != 3) color(WIRE[i]) path(bez([xj, PADS[i][1], R_Z], [xj + 6, PADS[i][1], R_Z + 1.5], [xe - 4, (i - 1.5)*0.9, ZU + 0.8], [xe + 1, (i - 1.5)*0.7, ZU + 0.4]), 1.2);
    color(WIRE[4]) {
        z = FLOOR + 1.75;
        translate([43.6, 3.05, z]) rotate([0, 90, 0]) cylinder(d=2, h=3.6);
        path(concat(bez([45, 3.05, z], [41.4, 3.05, z], [41.4, -2, z], [45.5, -2, z]), bez([45.5, -2, z], [54, -2, z], [55, 0, ZU - 1.4], [xe + 1, 0, ZU - 0.9])), 1.7);
    }
}
module cable(len=45) {
    color("#1d1f22") along_x(XC - 5, X1 + len) translate([0, ZU]) circle(d=CABLE_D);
    // cable tie: stops the cable from being pulled out
    color("#eceff1") translate([XC - 1.6, 0, ZU]) { rotate([0, 90, 0]) difference() { cylinder(d=CABLE_D + 2.4, h=2.5, center=true); cylinder(d=CABLE_D - 0.1, h=4, center=true); }
        translate([0, 0, 3.6]) cube([3.4, 4.6, 3.2], center=true); }
}
module screws(dz=0) color("#c9ccd1") at_screws() {
    translate([0, 0, H - HEAD_DEPTH + dz]) { translate([0, 0, -SCREW_LEN]) cylinder(d=3, h=SCREW_LEN, $fn=24);
        translate([0, 0, -1.5]) cylinder(d1=3, d2=5.8, h=1.5); }
}
module nuts(dz=0) color("#c9ccd1") at_screws() translate([0, 0, NUT_TOP - NUT_H - dz]) difference() {
    cylinder(d=5.5/cos(30), h=NUT_H, $fn=6); translate([0, 0, -1]) cylinder(d=3, h=5, $fn=24); }
module electronics() { for (i = [0:3]) { resistor(PADS[i][1]); sleeve(PADS[i][1], WIRE[i]); } ptc(); wires(); }

// ------------------------------------------------------------------ poses
// Board on its way into the tray: a = tilt, d = how far it is pulled back
module tilt_board(a, d) translate([d, 0, ZB]) rotate([0, -a, 0]) translate([0, 0, -ZB]) children();
// Lid on its way: it turns about its lower front edge, which lies on the side walls
module tilt_lid(a, d=0) translate([XF + FIT*sqrt(2) + d, 0, ZL]) rotate([0, -a, 0]) translate([-XF - FIT*sqrt(2), 0, -ZL]) children();

module print_lid() translate([0, 0, H]) rotate([180, 0, 0]) lid();

module assembly(x=0) {
    color("#3d4349") tray();
    translate([0, 0, x*0.9]) { board(); electronics(); cable(); }
    translate([0, 0, 2*x]) color("#e8731a") lid();
    screws(3*x); nuts(x*0.8);
}

// Movements into the case: [tilt in degrees, distance still to go forward]
BOARD_PATH = [[6, 1.4], [6, 0.8], [5, 0.3], [4, 0.1], [3, 0.05], [2, 0.03], [1, 0.02], [0.5, 0.01]];
LID_PATH = [[12, 1.5], [12, 0.3], [8, 0.1], [5, 0.05], [3, 0], [1.5, 0], [0.5, 0]];

module check() {
    if (CHECK == 1) intersection() { tray(); translate([0.02, 0, 0.02]) lid(); }
    if (CHECK == 2) intersection() { tray(); translate([0, 0, 0.02]) board(); }
    if (CHECK == 3) intersection() { lid(); board(); }
    // board: in at an angle, forward into the USB opening, then down
    if (CHECK == 4) for (i = [0:len(BOARD_PATH) - 1]) if (POSE < 0 || POSE == i) let (p = BOARD_PATH[i])
        intersection() { tray(); tilt_board(p[0], p[1]) translate([0, 0, 0.05]) board(solder=true); }
    // lid: hook it in at an angle, then turn it down
    if (CHECK == 5) for (i = [0:len(LID_PATH) - 1]) if (POSE < 0 || POSE == i) let (p = LID_PATH[i])
        intersection() { union() { tray(); board(); } tilt_lid(p[0], p[1]) translate([0, 0, 0.02]) lid(); }
    if (CHECK == 6) intersection() { union() { tray(); lid(); } usb_plug(); }
    if (CHECK == 7) intersection() { union() { tray(); lid(); } {
        if (POSE < 0 || POSE == 0) for (i = [0:3]) { resistor(PADS[i][1]); sleeve(PADS[i][1], WIRE[i]); }
        if (POSE < 0 || POSE == 1) ptc();
        if (POSE < 0 || POSE == 2) wires();
        if (POSE < 0 || POSE == 3) cable_tie_only();
    } }
    if (CHECK == 8) intersection() { union() { tray(); lid(); } union() { screws(); nuts(); } }
    // the ribs must bite into the cable: this one has to find an overlap
    if (CHECK == 9) intersection() { union() { tray(); lid(); } along_x(XC, X1) translate([0, ZU]) circle(d=CABLE_D); }
}
module cable_tie_only() intersection() { cable(); box([XC - 4, XC - e], [-6, 6], [0, H]); }

if (PART == "tray") tray();
else if (PART == "lid") print_lid();
else if (PART == "exploded") assembly(16);
else if (PART == "check") check();
else assembly();
