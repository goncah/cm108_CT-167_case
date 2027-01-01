<h1 align="center">CM108 and CT-167 Case</h1>

<p align="center">
  A small 3D-printed case that joins a <b>CM108 Radio Widget</b> to a <b>Yaesu CT-167</b> data cable.<br>
  Micro USB on one side, the radio on the other: sound and PTT for packet, APRS, AllStarLink and more.
</p>

<p align="center"><img src="docs/images/hero.png" width="640" alt="Small grey case with an orange lid engraved CT7BUW and CM108 / CT-167, a micro USB socket at one end and a black cable at the other"></p>

<p align="center">
  <a href="guide/cm108_ct167_assembly_guide.pdf"><b>Illustrated assembly guide (PDF)</b></a> ·
  <a href="#pinout"><b>Pinout</b></a> ·
  <a href="print/cm108_ct167_case_A1_PETG.3mf"><b>Bambu Studio project</b></a> ·
  <a href="docs/BOM.md"><b>Parts list</b></a> ·
  <a href="docs/ELECTRONICS.md"><b>Electronics</b></a>
</p>

> [!NOTE]
> **Project status: built and working.** The case has been printed, soldered and closed. Sound in both directions and PTT work: see the [photos](#the-first-build). No measured values were recorded, and [no fuse is visible in the ground wire](#the-first-build) of this build. Fit it in yours.

## Highlights

- **Made for this pair:** the [CM108 Radio Widget V1.1](https://github.com/tomwardill/cm108radiowidget) by Tom 2E0JJI and the CT-167, wired for the **Yaesu FTM-150**.
- **The cable can't pull on the solder joints.** Ribs grip it between the two screws, and a cable tie inside stops it from slipping out.
- **The USB socket is supported.** Two posts behind the board take the push of the plug, and the front wall takes the pull.
- **Protection inside:** a resistor in each signal wire and a resettable fuse in the ground wire.
- **The wiring is engraved in the tray,** next to each pad.
- **Two printed parts, one plate, no supports:** 1 h 14 min and 17 g of PETG.
- **Opens again** with two M3 screws.

| | |
|---|---|
| Size | 79 × 26 × 15 mm |
| Board | 20.9 × 40.5 mm, measured; up to 21.1 mm wide fits |
| Cable | 3.7 mm thick |
| USB plug | Housing up to 13 × 9 mm |
| Printer | Bambu Lab A1, 0.4 mm nozzle, or any other printer |

## Pinout

<p align="center"><img src="docs/images/pinout.svg" width="900" alt="Wiring diagram: red to PTT, brown to OUT, yellow to IN, green to SQL, each through 680 ohm; thick black to GND through a 50 mA resettable fuse; orange, blue, grey, white and thin black are not used"></p>

| Plug pin | CT-167 wire | Yaesu name | Through | Board pad | Carries |
|---|---|---|---|---|---|
| 3 | Red | PKS (PTT) | 680 Ω | **PTT** (J5) | Transmit key, active low |
| 1 | Brown | PKD | 680 Ω | **OUT** (J6) | Sound that you transmit |
| 5 | Yellow | RX 1200 | 680 Ω | **IN** (J7) | Sound that you receive |
| 6 | Green | PK SQL | 680 Ω | **SQL** (J8) | Squelch, [optional](docs/ELECTRONICS.md#squelch) |
| 2 | Black, **thick** | GND | 50 mA fuse | **GND** (J9) | Ground |
| 4 | Orange | RX 9600 | | not used | Received sound for 9600 baud, instead of yellow |
| 7, 8, 9, 10 | Blue, grey, white, black **thin** | TXD, RXD, CTS, RTS | | not used | Serial port of the radio |

> [!WARNING]
> **There are two black wires.** The thick one is ground, and the thin one is RTS. Insulate every unused wire on its own.

The colours come from page 16 of the [FTM-150R/E Advance Manual](https://www.yaesu.com/Files/4CB3F875-1018-01AF-FAF21EE346767CA2/FTM-150R_E_AM_ENG_2411-A.pdf). The table in the FTM-300 manual is the same. For other radios, check the manual first.

## Printing

Open [`print/cm108_ct167_case_A1_PETG.3mf`](print/cm108_ct167_case_A1_PETG.3mf) in Bambu Studio. It is set up for a Bambu Lab A1 with a 0.4 mm nozzle, PETG HF and the textured PEI plate. The settings favour quality over speed: 0.12 mm layers, slow outer walls and wall order inner, outer, inner. A 5 mm brim keeps the corners down.

Wash the plate with dish soap before you print, dry the filament if it strings, and let the plate cool before you take the parts off. Then peel off the brim and clean the edge with a knife.

<details>
<summary><b>Using another printer or slicer</b></summary>

The [STL files](print/stl) are already in print orientation. Print one of each:

| Setting | Value |
|---|---|
| Layer height | 0.12 mm, first layer 0.20 mm |
| Walls | 4 |
| Top and bottom layers | 8 and 7 |
| Infill | 25 % gyroid |
| Outer wall speed | 60 mm/s |
| First layer speed | 30 mm/s, infill 60 mm/s |
| Brim | 5 mm, outside only, with a gap of 0.1 mm |
| Supports | None |

</details>

PETG is the better choice next to a warm radio or in a car. PLA softens at about 55–60 °C, and works only indoors.

## Assembly

<p align="center"><img src="docs/images/exploded.png" width="640" alt="Exploded view: screws, lid, board with resistors, fuse and cable, tray and nuts"></p>

You need three or four resistors, one resettable fuse, heat-shrink sleeve, a cable tie, and two M3 × 12 countersunk screws with nuts: see the [parts list](docs/BOM.md).

The [assembly guide](guide/cm108_ct167_assembly_guide.pdf) shows every step with pictures. In short:

1. **Print** the plate and try the empty board, your USB plug and the cable.
2. **Strip** 45 mm of the outer jacket, and put the cable tie 2 mm from its end. Insulate the unused wires.
3. **Solder** the resistors and the fuse to the board, then the wires to them.
4. **Measure** every connection before you plug anything in.
5. **Close** the case: board in at an angle, USB first. Hook the lid in at the front, turn it down, and fit the screws.

<p align="center"><img src="docs/images/wiring.png" width="700" alt="Board with four resistors, the fuse below the wires, and the cable with its tie"></p>

<p align="center"><img src="docs/images/inside.png" width="700" alt="Everything in the tray, seen from above: board, resistors, fuse, and the cable tie inside the clamp"></p>

## The first build

Printed on a Bambu Lab A1 and assembled by CT7BUW. Received sound, transmitted sound and PTT all work. Green (SQL) is not connected.

| | |
|---|---|
| <img src="docs/images/print/5-wires.png" alt="The board in a helping hand: yellow goes to J7, brown to J6 and red to J5, each through a resistor, and the thick black wire goes to J9"> | <img src="docs/images/print/6-board-in-tray.png" alt="The board in the tray: three resistors with sleeves, unused wires insulated one by one, and the cable tie against the clamp"> |
| <img src="docs/images/print/7-closed-top.png" alt="The closed case from above, with CT7BUW and CM108 / CT-167 engraved and two countersunk screws"> | <img src="docs/images/print/9-usb.png" alt="The micro USB socket in its opening in the front wall"> |

All nine photos are in [`docs/images/print`](docs/images/print).

> [!WARNING]
> **Don't copy the ground wire from these photos.** The thick black wire seems to go straight to the GND pad: no resettable fuse is visible. Fit the fuse as the [guide](guide/cm108_ct167_assembly_guide.pdf) shows: it [protects the cable, the board and the computer](docs/ELECTRONICS.md#protection).

## Using it

1. **Computer:** plug in the USB cable. The board appears as a C-Media sound card (`0d8c:0139`). Turn the playback volume down to about 10 % before you connect the radio, and turn automatic gain off.
2. **Radio:** set the transmit time limit (menu 11 TOT) to the shortest time you can use, choose the band (45 DATA BAND) and leave the speed (46 DATA SPEED) on 1200 bps. Switch the radio **off** while you connect the cable.
3. **Test with a dummy load at low power.** Raise the volume until the sound is clear, and stop before it distorts.

<details>
<summary><b>PTT with Dire Wolf on Linux</b></summary>

PTT is on GPIO 3 of the CM108, which is the default in Dire Wolf:

```
PTT CM108
```

Your user needs access to the device. The rule that comes with Dire Wolf gives it to the `audio` group:

```
SUBSYSTEM=="hidraw", ATTRS{idVendor}=="0d8c", GROUP="audio", MODE="0660"
```

`direwolf -x p` keys the transmitter without sound, and `direwolf -x a` sends test tones. Stop them with Ctrl-C.

</details>

> [!WARNING]
> A computer now controls your transmitter. Stay near it, keep the time limit on, and transmit only within your licence.

## Make it yours

Open [`cm108_ct167_case.scad`](cm108_ct167_case.scad) in OpenSCAD. These are the most useful parameters, all near the top of the file:

| Parameter | Default | What it does |
|---|---|---|
| `CALLSIGN` | `"CT7BUW"` | Large text on the lid: put your own callsign here |
| `LABEL` | `"CM108 / CT-167"` | Small text below it |
| `PCB_W`, `PCB_L` | `20.9`, `40.5` | Size of the board |
| `PCB_CLR` | `0.25` | Gap on each long side and at the cable end |
| `CABLE_D` | `3.7` | Thickness of the cable |
| `CABLE_BITE` | `0.5` | How deep the ribs press into the cable |
| `USB_OUT` | `1.1` | How far the USB socket sticks out of the board |
| `USB_PLUG` | `[13, 9]` | Recess for the housing of the plug |
| `WIRING` | `24.5` | Length of the space for the wires |
| `FIT` | `0.2` | Gap between the lid and the tray |

### Build it yourself

You need [OpenSCAD](https://openscad.org) (tested with 2021.01) and the Liberation Sans font. No libraries are required.

```bash
# Export one part
openscad -D 'PART="lid"' -D 'CALLSIGN="N0CALL"' -o lid.stl cm108_ct167_case.scad

# Rebuild the STLs and the Bambu Studio project (needs Bambu Studio and Python 3)
print/build.sh
print/build.sh -D 'CALLSIGN="N0CALL"'     # with your own parameters

# Test the model for collisions, and slice the project as a test
print/check.sh
print/slice_check.sh

# Rebuild the guide and the pictures (needs Python 3 with Pillow, and Google Chrome)
guide/build_guide.py
```

### Tests

The tests need only [Docker](https://docs.docker.com/get-started/get-docker/) or [Podman](https://podman.io):

```bash
test/run.sh              # all tests
test/run.sh stl docs     # only these
```

| Test | What it does |
|---|---|
| `model` | Runs the collision checks below, and checks that the STL files are closed bodies |
| `stl` | Checks that the files in `print/stl` match `cm108_ct167_case.scad` |
| `pinout` | Checks that the wiring is the same in the diagram, this page and the model |
| `docs` | Looks for broken links in the documents |

The first run builds the image, which takes a few minutes. The container has no network and can't change your files. It has no Bambu Studio, so run `print/slice_check.sh` as well to slice the project.

> [!NOTE]
> `print/build.sh` overwrites the `.3mf`, including any changes you saved in Bambu Studio. Keep a copy first.

<details>
<summary><b>What the collision checks test</b></summary>

| Check | What it tests |
|---|---|
| 1 | Tray against lid |
| 2, 3 | Board against the tray and the lid |
| 4 | Board going into the tray at an angle, in 8 positions |
| 5 | Lid being hooked in and turned down, in 7 positions |
| 6 | USB plug with a housing of 12.4 × 8.4 mm |
| 7 | Resistors, fuse, wires and cable tie |
| 8 | Screws and nuts |
| 9 | The ribs bite into the cable: this check must find an overlap |

</details>

## Troubleshooting

| Problem | Try this |
|---|---|
| The board doesn't go in | Remove strings from the USB opening. Tilt the board more. If it is too wide, raise `PCB_CLR` to `0.35`. |
| The USB plug doesn't go in fully | Its housing is larger than 13 × 9 mm, or the socket sits further back: lower `USB_OUT`, or use a slimmer cable |
| The cable slips | Raise `CABLE_BITE` to `0.7`. Check that the cable tie sits inside the case. |
| The lid doesn't close | Look for a trapped wire. If the cable is thicker than 3.7 mm, set `CABLE_D`. |
| The radio doesn't key | See [PTT](docs/ELECTRONICS.md#ptt) |
| The sound is distorted on the air | Lower the playback volume. Turn off sound effects and automatic gain. |
| The computer's volume drops by itself | That is the squelch signal: [disconnect green](docs/ELECTRONICS.md#squelch) |
| USB disconnects while transmitting | Radio signals get into the cables. Put clip-on ferrites on both, move the antenna away, or lower the power. |

## Contributing

Measurements, photos and [build reports](../../issues/new?template=build_report.md) are very welcome. See [CONTRIBUTING.md](CONTRIBUTING.md).

## Credits and licence

- Board: [CM108 Radio Widget](https://github.com/tomwardill/cm108radiowidget) by Tom Wardill, 2E0JJI (MIT licence), based on the [mini USB radio interface](https://github.com/robinolejnik/mini-usb-radio-interface) by Robin Olejnik. Its KiCad files gave the positions of the parts and pads.
- Wire colours: Yaesu FTM-150R/E Advance Manual (2411-A).
- Design: Hugo Gonçalves, CT7BUW.
- Model, STL files, pictures and documentation: [CC BY-SA 4.0](LICENSE).
- Scripts: [MIT](LICENSE-CODE.md).

This is an independent project. It is not affiliated with Yaesu, C-Media or Tom Wardill.
