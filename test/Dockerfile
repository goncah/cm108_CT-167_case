# Everything that the tests need. Build and run it with test/run.sh.
FROM docker.io/library/debian:trixie-20251208-slim

RUN apt-get update \
 && apt-get install -y --no-install-recommends fontconfig fonts-liberation openscad python3 \
 && rm -rf /var/lib/apt/lists/*

ENTRYPOINT ["/repo/test/inside.sh"]
