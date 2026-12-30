# Electronics

<p align="center"><img src="images/pinout.svg" width="900" alt="Wiring diagram of the cable, the protection parts and the board"></p>

## What the board does

| Pad | On the board | Meaning |
|---|---|---|
| **PTT** (J5) | Drain of Q1 (BSS138), driven by GPIO 3 of the CM108 | Pulls the wire to ground to transmit |
| **OUT** (J6) | Left output of the CM108, through C8 (1 µF) | Up to 1.25 V RMS, or 3.5 V peak to peak |
| **IN** (J7) | Microphone input of the CM108, through C9 (1 µF) | Up to 2.88 V peak to peak, with extra gain at 0 dB |
| **SQL** (J8) | Volume-down input of the CM108, through D1 (Schottky) | Low means that the volume-down key is pressed |
| **GND** (J9) | Ground, joined to USB ground | |

The names are from the computer's side: **OUT** goes to the radio, and **IN** comes from it. The DATA jack of the FTM-150 has an impedance of 10 kΩ. Its manual gives no signal levels.

## Protection

The board connects the radio straight to the chip and to the computer's ground. These parts limit the damage when something goes wrong. The numbers are calculated, not measured.

| Risk | Protection | Numbers |
|---|---|---|
| **Current** through the ground wire, when the negative supply lead of the radio comes loose. The radio draws up to 11 A. | Resettable fuse in the thick black wire | Holds 50 mA, trips at 100 mA, for up to 60 V. In normal use, only a few milliamps flow. |
| **Voltage** on a signal wire, from a wiring mistake or a fault in the radio | 680 Ω in each signal wire | At 13.8 V: 20 mA and 0.28 W, in a 0.6 W resistor |
| The same on **OUT** and **IN** | C8 and C9 on the board also block steady voltages | The chip survives short currents up to 200 mA |
| The same on **SQL** | D1 on the board blocks positive voltages | |
| The same on **PTT** | Q1 on the board withstands up to 50 V when off | |
| **Heat** in the radio, when a program or USB hangs during a transmission | Time limit in the radio, menu 11 TOT | Set the shortest time you can use |

With the 10 kΩ input of the radio, 680 Ω lowers the sound by only 0.6 dB.

### Left out on purpose

- **No fuse in the USB supply.** The 5 V go directly from the socket to the board, so a fuse would mean cutting tracks. Use a computer or hub that limits the current of its ports, as the USB standard requires.
- **No thermal fuse and no vents.** The board uses about 35 mA at 5 V, less than 0.2 W, so the case stays only a few degrees above the room. The chip is rated for surroundings up to 70 °C.
- **No surge diodes on the signal wires.** The chip withstands 4 kV static discharges (human body model), and the resistors limit the rest. Still, touch something earthed before you handle the open plug.
- **No isolation.** The computer and the radio share their ground, so hum is possible. If you hear any, power both from the same place, or use a USB isolator.

## PTT

With PTT on, the voltage left on the red wire is 680 Ω times the current that the radio sends through it. Yaesu doesn't publish that current. **Measure between red and ground while PTT is on:** up to about 0.5 V is fine.

If the radio doesn't key, use 240 Ω for PTT only. It then has less margin: a steady 13.8 V would heat it with 0.79 W, more than its 0.6 W rating.

The gate of Q1 has no resistor to ground on this board. While USB is unplugged, nothing holds it firmly off. Keep the time limit of the radio on, and switch the radio off before you unplug USB.

## Squelch

Leave green unconnected unless your program needs it. The CM108 reports the squelch as a **volume-down key**, so a desktop computer may turn down its volume, and with it your transmitted sound. It is useful on computers without a desktop, for example with AllStarLink or SvxLink.

The Yaesu manual doesn't say whether a high or a low level means "signal received". Measure green against ground with the squelch open and closed. If it is the wrong way round, invert it in the program.

## 9600 baud

Use orange (RX 9600) instead of yellow on the IN pad, and set menu 46 DATA SPEED to 9600 bps. This has not been tested.

## Sources

- Board: [KiCad files](https://github.com/tomwardill/cm108radiowidget) of the CM108 Radio Widget V1.1.
- Radio: Yaesu FTM-150R/E [Advance Manual](https://www.yaesu.com/Files/4CB3F875-1018-01AF-FAF21EE346767CA2/FTM-150R_E_AM_ENG_2411-A.pdf) (2411-A), pages 14 to 16, 24 and 33, and Operating Manual (2504A), pages 23, 66 and 67.
- Chip: [CM108AH data sheet](https://atta.szlcsc.com/upload/public/pdf/source/20190327/C371346_375F2440A66FD1C882296D07948AE54C.pdf), revision 2.1, section 8.
- PTT pin: [source code of Dire Wolf](https://github.com/wb2osz/direwolf/blob/master/src/config.c).
