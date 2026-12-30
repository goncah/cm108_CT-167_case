# Security and safety

## Building and using it

- **Measure first.** Follow the measuring table in the [assembly guide](guide/cm108_ct167_assembly_guide.pdf) before you connect a radio or a computer.
- **Two black wires:** the thick one is ground, the thin one is RTS. Insulate every unused wire on its own.
- **Don't leave out the resistors or the fuse.** The [electronics page](docs/ELECTRONICS.md#protection) explains what they protect.
- **Stuck transmitter:** a program or a USB fault can keep the radio transmitting. Set its time limit (menu 11 TOT), and never leave it alone while a computer controls it.
- **Heat:** PETG softens at about 70–80 °C, and PLA at 55–60 °C. Keep the case off the radio's heat sink and out of strong sun.
- **Soldering:** work in a well-aired room, protect your eyes, and wash your hands afterwards.

If the design contains a mistake that could hurt someone or damage equipment, please open a [bug report](../../issues/new?template=bug_report.md) right away. There is no need to keep it private.

## Problems in the scripts

The scripts run on your own computer. If you find a security problem in one, please report it privately with **Report a vulnerability** on the [Security tab](../../security/advisories/new) instead of opening a public issue.

Only the latest version on the `main` branch is maintained. This is a hobby project, so replies may take a while.
