#!/usr/bin/env bash
# Runs the tests in a container. You need only Docker, or Podman instead.
#   test/run.sh              all tests: model, stl, pinout, docs
#   test/run.sh model docs   only these
# The first run builds the image, which takes a few minutes and needs the internet.
# The tests themselves have no network, and can't change your files.
set -euo pipefail
root=$(cd "$(dirname "$0")/.." && pwd)
engine=${ENGINE:-$(command -v docker || command -v podman || true)}
[ -n "$engine" ] || { echo "Please install Docker (or Podman) first." >&2; exit 2; }
echo "Preparing the test image ..."
"$engine" build -q -t cm108-case-test "$root/test" >/dev/null
exec "$engine" run --rm --network none --security-opt label=disable -v "$root:/repo:ro" cm108-case-test "$@"
