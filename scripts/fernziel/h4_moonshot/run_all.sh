#!/bin/sh
# H4-Moonshot: Rechnungen 1-3 (exakt). Laufzeit etwa 1 Minute, ein Prozess. Rechnung 4: python3 planar.py
#   ./run_all.sh > output.txt 2>/dev/null
set -e
cd "$(dirname "$0")"
echo "== tripel.py selftest"; python3 tripel.py selftest
echo "== tripel.py table";    python3 tripel.py table
echo "== tripel.py cell 9 11 7 --punkt"; python3 tripel.py cell 9 11 7 --punkt
for c in "5 7 3" "7 9 3" "7 9 5" "8 10 6" "9 11 3" "9 11 4" "9 11 5" "9 11 6" "9 11 7" "9 11 8" "9 10 6"; do
  echo "== paar.py $c"; python3 paar.py $c
done
echo "== loch.py selftest"; python3 loch.py selftest
echo "== loch.py table";    python3 loch.py table
