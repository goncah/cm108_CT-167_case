# Changelog

Notable changes to this project are listed here. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [0.0.1] - 2027-01-01

First release. The case has been printed, soldered and closed. Received sound, transmitted sound and PTT work.

### Added

- Parametric OpenSCAD model: tray and lid for the CM108 Radio Widget V1.1 and the Yaesu CT-167 cable, with the callsign CT7BUW engraved on the lid.
- STL files and a one-plate Bambu Studio project for the A1 in PETG, with a 5 mm brim.
- Pinout for the Yaesu FTM-150, with a resistor in each signal wire and a resettable fuse in the ground wire.
- Illustrated assembly guide (PDF) with a measuring table and a test record.
- Nine collision checks, and scripts that rebuild the print files, the guide and the pictures.
- Photos of the first build.
- The callsign on the cover and in the footer of the guide.
- Tests that run in a container with `test/run.sh`. They need only Docker or Podman.

### Known limitations

- No resettable fuse is visible in the ground wire in the photos of the first build. So far, its fit has only been checked in software.
- No measured values were recorded: the readings of step 6 in the guide, the voltage on the PTT wire and the sound levels.
- Squelch (green) and 9600 baud (orange) have not been tested.
- The distance that the USB socket sticks out was scaled from a photo. It fits the first build.
