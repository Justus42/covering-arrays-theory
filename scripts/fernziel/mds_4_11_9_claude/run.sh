#!/usr/bin/env bash
# Unabhängige Nachrechnung (Claude) zu Nr. 317. Aufruf aus diesem Verzeichnis: ./run.sh > output.txt
set -euo pipefail; cd "$(dirname "$0")"; T=${TMPDIR:-/tmp}/mds_claude_$$; mkdir -p "$T"; cp chk.c ctl.c gen.py "$T"/; cd "$T"
python3 -I gen.py "$OLDPWD/../mds_4_11_9" ; gcc -O2 -o chk chk.c 2>/dev/null; gcc -O2 -o ctl ctl.c; ./chk; ./ctl; rm -rf "$T"
