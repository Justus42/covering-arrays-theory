#!/usr/bin/env bash
# Arbeitsverzeichnis work/ (nicht versioniert): Verweise auf die Programme aus mds_q9_t7 und q9_tabelle_ca (unverändert)
# sowie auf die eigenen Programme; Binaries werden hier gebaut.
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p work
for f in ../mds_q9_t7/*.py ../mds_q9_t7/*.c; do ln -sf "../$f" work/; done
for f in ../q9_tabelle_ca/gen_classes.py ../q9_tabelle_ca/gf9lin.py; do ln -sf "../$f" work/; done
ln -sfn ../../mds_q9_t7/data work/data
for f in *.py *.c; do ln -sf "../$f" work/; done
cd work
for p in cand2 dlx2 dlx3 color2; do gcc -O2 -o $p $p.c; done
gcc -O2 -march=native -o pfad_b pfad_b.c
