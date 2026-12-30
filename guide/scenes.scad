// Scenes for the assembly guide and the README. Run guide/build_guide.py after
// print/build.sh: the pictures show the STL files that are printed.
// SPDX-License-Identifier: CC-BY-SA-4.0
use <../cm108_ct167_case.scad>
SCENE = "cover";
H = 14.96;                      // height of the case, as in the model
TRAY = "#6d7a86"; LID = "#e8731a";

module T() color(TRAY) import("../print/stl/tray.stl", convexity=10);
module L() color(LID) translate([0, 0, H]) rotate([180, 0, 0]) import("../print/stl/lid.stl", convexity=10);
module wired() { board(); electronics(); }
module all(len=45) { T(); wired(); cable(len); }

if (SCENE == "cover") { all(60); L(); screws(); }
if (SCENE == "explode") { T(); translate([0, 0, 16]) { wired(); cable(35); } translate([0, 0, 36]) L(); screws(52); nuts(14); }
if (SCENE == "p_tray") T();
if (SCENE == "p_lid") translate([0, 0, H]) rotate([180, 0, 0]) L();
if (SCENE == "top") board(solder=false);
if (SCENE == "bottom") board(solder=false);
if (SCENE == "dry") { T(); tilt_board(14, 3) board(solder=false); }
if (SCENE == "resistors") { board(); for (y = [-7.5, -3.75, 0, 3.75]) resistor(y); }
if (SCENE == "bend") { board(); resistor(-7.5); }
if (SCENE == "fuse") { board(); for (y = [-7.5, -3.75, 0, 3.75]) resistor(y); ptc(); }
if (SCENE == "wired") { wired(); cable(30); }
if (SCENE == "inside") all(25);
if (SCENE == "nuts") { T(); nuts(9); }
if (SCENE == "drop") { T(); tilt_board(9, 2.6) { wired(); cable(25); } }
if (SCENE == "hook") { all(30); tilt_lid(12, 1.2) L(); }
if (SCENE == "close") { all(35); L(); screws(12); }
