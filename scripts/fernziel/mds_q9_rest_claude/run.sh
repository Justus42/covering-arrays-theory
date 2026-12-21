#!/usr/bin/env bash
# Ueberdeckungsradien PRS(10,k)_9, k=3,4,5 (Claude). Aufruf: ./run.sh > output.txt
set -euo pipefail; cd "$(dirname "$0")"; T=${TMPDIR:-/tmp}/prs_$$; mkdir -p "$T"; cp gen2.py dh.c "$T"/; cd "$T"; python3 -I gen2.py >/dev/null; gcc -O2 -o dh dh.c; for k in 3 4 5; do ./dh $k; done; rm -rf "$T"
