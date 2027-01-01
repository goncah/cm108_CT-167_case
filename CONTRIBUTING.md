# Contributing

Thanks for your interest in the case. It has been built once, so a report from another build is the most useful contribution of all.

By taking part you agree to follow the [code of conduct](CODE_OF_CONDUCT.md).

## Ways to help

- **Share your build** in a [build report](../../issues/new?template=build_report.md), also when it doesn't work yet.
- **Report a problem** with a part, the wiring, the guide or a script in a [bug report](../../issues/new?template=bug_report.md).
- **Suggest an improvement** in a [feature request](../../issues/new?template=feature_request.md).
- **Send a fix** as a pull request. For anything larger than a small fix, please open an issue first.

## Changing things

| If you change | Then run | Which updates |
|---|---|---|
| `cm108_ct167_case.scad` | `print/check.sh`, then `print/build.sh` and `print/slice_check.sh` | STL files, Bambu Studio project |
| The wiring in `docs/pinout.py` | the script itself, then `guide/build_guide.py` | Diagram in `docs/images/`, PDF guide |
| Anything the guide shows | `guide/build_guide.py` | PDF guide, pictures in `docs/images/` |

- Then run `test/run.sh`, which needs only Docker or Podman. Every test must say `ok`.
- Every check must say `ok`, and every part must have 0 open edges and 1 body.
- Parts must print **without supports**.
- The wiring also appears in the tables of `README.md` and `docs/ELECTRONICS.md`, and in the engraving of the tray (`PADS` in the model). Change them together.
- Keep a protection part in every wire that you add, or explain in `docs/ELECTRONICS.md` why there is none.

## Tested so far

- [x] Printed: both parts
- [x] Fit: board, USB socket, cable, lid, screws and nuts
- [x] Soldered: three resistors and the cable fit into the closed case
- [x] Used: received sound, transmitted sound and PTT

Still open, and very welcome in a build report:

- [ ] The fuse in the closed case
- [ ] Measured: all readings of step 6 in the guide
- [ ] Measured: the voltage left on the red wire with PTT on
- [ ] Squelch on the green wire, and 9600 baud on the orange one

## Pull requests

- Keep each pull request to one subject.
- Say what you printed, measured or tested, and what you didn't.
- Add a line under "Unreleased" at the top of the [changelog](CHANGELOG.md). Add that heading if it is not there.

## Licence

Contributions are published under the same terms as the project: [CC BY-SA 4.0](LICENSE) for the design and documentation, [MIT](LICENSE-CODE.md) for the scripts.
