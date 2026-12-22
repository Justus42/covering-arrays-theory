#!/bin/sh
# Reproduktion der Rangroute. Laufzeit rund 13 min auf 4 Kernen (p7_netze in 6 Teilen parallel; bekannte.py rund 8 min).
# Aufruf: ./run_all.sh | diff - output.txt
set -e
cd "$(dirname "$0")"
TMP=$(mktemp -d)
gcc -O2 -o "$TMP/p7_netze" p7_netze.c
echo "### netz.py (Selbsttest: desarguessche Netze, Identitaeten, Satz R und R+)"
python3 netz.py
echo "### tabelle.py"
python3 tabelle.py
echo "### familie_z.py"
python3 familie_z.py 7 11 13 17 19 23
echo "### p7_netze (vollstaendig, sechs Teile)"
for a in 0 2 3 4 5 6; do "$TMP/p7_netze" -1 $a > "$TMP/part_$a.txt" & done
wait
python3 p7_summe.py "$TMP"/part_0.txt "$TMP"/part_2.txt "$TMP"/part_3.txt "$TMP"/part_4.txt "$TMP"/part_5.txt "$TMP"/part_6.txt
"$TMP/p7_netze" 3000000 -1 "$TMP/p7_zeugen.txt" > /dev/null
cmp "$TMP/p7_zeugen.txt" p7_zeugen.txt && echo "p7_zeugen.txt reproduziert"
echo "### p7_probe.py (zweites Programm, Stichprobe)"
"$TMP/p7_netze" 20000 | python3 p7_probe.py 20000
echo "### komplement.py"
python3 komplement.py
echo "### translation.py"
python3 translation.py 7 11
echo "### erweiterung.py"
python3 erweiterung.py 4 2>/dev/null
python3 erweiterung.py 5 2>/dev/null
echo "### typen.py"
python3 typen.py
echo "### kopplung.py"
python3 kopplung.py
echo "### bekannte.py"
python3 bekannte.py
echo "### normierung.py"
python3 normierung.py
rm -rf "$TMP"
