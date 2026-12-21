#!/usr/bin/env bash
# Zusammenführung aller Shards: volllauf/zusammen.sh > volllauf/zusammen.txt 2>&1
set -euo pipefail
cd "$(dirname "$0")/.."
sha256sum -c SHA256SUMS > /dev/null
mkdir -p work
gcc -O2 -march=native -o work/canon canon.c
python3 volllauf/zusammen.py "$@"
(cd volllauf && sha256sum loesungen_o0_2.txt)
