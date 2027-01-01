#!/bin/sh
# Independent verification (Helium/Google) of Opus' theorem P5 (no additive (27, 25^5, 23)-code).
# Standard library only (gcc, python3). Deterministic output without timestamps.
#
# Usage:
#   sh scripts/fernziel/gegenlese_p5_helium/run_all.sh          # full run (4 parallel slices for p=5, ~6 min on 4 cores)
#   sh scripts/fernziel/gegenlese_p5_helium/run_all.sh --quick  # algebra checks + full p=3 + p=5 classification only (~10 s)
set -e
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS

B=$(mktemp -d)
trap 'rm -rf "$B"' EXIT
gcc -O3 -march=native -Wall -Wextra -o "$B/classify_and_lift" classify_and_lift.c

if [ "$1" = "--quick" ]; then
  python3 check_lift_algebra.py
  "$B/classify_and_lift" --p 3
  "$B/classify_and_lift" --p 5 --range 21 21
  exit 0
fi

OUT="$B/ausgabe.txt"
{
  python3 check_lift_algebra.py
  "$B/classify_and_lift" --p 3
  "$B/classify_and_lift" --p 5 --range 0 3   > "$B/s0.txt" &
  "$B/classify_and_lift" --p 5 --range 3 8   > "$B/s1.txt" &
  "$B/classify_and_lift" --p 5 --range 8 13  > "$B/s2.txt" &
  "$B/classify_and_lift" --p 5 --range 13 21 > "$B/s3.txt" &
  wait
  python3 - "$B" <<'PY'
import glob, os, re, sys
b = sys.argv[1]
with open(os.path.join(b, "s0.txt")) as f:
    for ln in f:
        print(ln.rstrip("\n"))
        if ln.startswith("=== Lift Search"):
            break
type_lines = []
nd_nodes = des_nodes = nd_lifts = des_lifts = nd_ver = des_ver = nd_md = des_md = 0
for fn in sorted(glob.glob(os.path.join(b, "s*.txt"))):
    with open(fn) as f:
        for ln in f:
            ln = ln.rstrip("\n")
            if ln.startswith("type "):
                type_lines.append(ln)
            elif ln.startswith("  Non-Desarguesian"):
                m = re.search(r"lifts=(\d+), verified=(\d+), max_depth=(\d+)/\d+ \(max partial arc=\d+\), nodes=(\d+)", ln)
                nd_lifts += int(m.group(1)); nd_ver += int(m.group(2))
                nd_md = max(nd_md, int(m.group(3))); nd_nodes += int(m.group(4))
            elif ln.startswith("  Desarguesian"):
                m = re.search(r"lifts=(\d+), verified=(\d+), max_depth=(\d+)/\d+, nodes=(\d+)", ln)
                des_lifts += int(m.group(1)); des_ver += int(m.group(2))
                des_md = max(des_md, int(m.group(3))); des_nodes += int(m.group(4))
type_lines.sort(key=lambda s: int(s.split()[1]))
for ln in type_lines:
    print(ln)
print("")
print("SUMMARY p=5:")
print(f"  Non-Desarguesian (236 pair orbits): lifts={nd_lifts}, verified={nd_ver}, max_depth={nd_md}/21 (max partial arc={nd_md+4}), nodes={nd_nodes}")
print(f"  Desarguesian     (1 pair orbits): lifts={des_lifts}, verified={des_ver}, max_depth={des_md}/21, nodes={des_nodes}")
PY
} > "$OUT"

if diff -u referenz.txt "$OUT"; then
  echo "OK: output matches referenz.txt"
else
  echo "MISMATCH against referenz.txt"
  exit 1
fi
