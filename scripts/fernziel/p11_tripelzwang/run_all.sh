#!/bin/sh
# Reproduziert output.txt (Laufzeit rund 2,5 Minuten auf einem Kern).
set -e
cd "$(dirname "$0")"
gcc -O2 -o nebenklassen nebenklassen.c
gcc -O2 -o aufstieg aufstieg.c
python3 fuenfeck.py schreibe
sha256sum fuenfeck_11.txt fuenfeck_plus_11.txt
echo "--- fuenfeck.py"
python3 fuenfeck.py 11 31
echo "--- familie.py"
python3 familie.py A B C D
echo "--- gegenprobe.py"
python3 gegenprobe.py
echo "--- Aufstieg"
python3 zerlegung.py fuenfeck_11.txt 11
python3 zerlegung.py fuenfeck_plus_11.txt 11
TMP=$(mktemp -d)
python3 -c "
import fuenfeck as F
with open('$TMP/c_theta_11.txt', 'w') as f:
    for c in sorted(F.theta_code(11, 2, 6, 7)):
        f.write(' '.join(map(str, c)) + '\\n')
"
python3 zerlegung.py "$TMP/c_theta_11.txt" 11
rm -r "$TMP"
python3 zerlegung.py --probe fuenfeck_11.txt 11 0 1 700
python3 zerlegung.py --probe fuenfeck_plus_11.txt 11 0 1 700
echo "--- rang.py"
python3 rang.py
