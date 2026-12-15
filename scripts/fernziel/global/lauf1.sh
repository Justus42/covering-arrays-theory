#!/bin/sh
# GLOBAL-LAUF1: explizite Kegel ueber Blockiermengen (kegel.py), deterministisch,
# ein Kern, unter 1 Minute.  Ausgaben nach roh/kegel_*.txt.
cd "$(dirname "$0")" || exit 1
mkdir -p roh
for a in "3 dreieck --hebe" "4 baer --hebe" "5 dreieck --hebe" "7 dreieck" "9 baer" \
         "9 dreieck" "11 dreieck" "13 dreieck" "16 baer" "25 baer" \
         "8 spur:2" "16 spur:4" "27 spur:3"; do
  set -- $a
  python3 kegel.py "$@" > "roh/kegel_q$1_$(echo "$2" | tr ':' '_').txt" || exit 1
done
grep -h "^q=\|gehoben" roh/kegel_q*.txt
