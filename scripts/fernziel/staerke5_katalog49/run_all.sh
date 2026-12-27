#!/usr/bin/env bash
# Einzelnachbartest Ziel 41 auf dem Katalog der Ordnung 49 - Reproduktion.
#   bash run_all.sh          Standardlauf (ca. 5 CPU-Minuten): Kontrollen 1-5, Vergleich mit referenz/ausgabe.txt
#   VOLL=1 bash run_all.sh   zusaetzlich: neun Typen vollstaendig (296 Klassen, SYM=0 und SYM=1) und Wiederholung
#                            aller im Hauptlauf erledigten Spreizungen (referenz/erledigt.txt), Vergleich mit
#                            referenz/ausgabe_voll.txt und referenz/katalog_z41.txt.gz (mehrere CPU-Stunden)
# Hauptlauf (nicht hier, mit Frist): lauf.sh ... nur_marken fuer alle IDs, dann phase2.sh (siehe Bericht §6).
# Ausgabe deterministisch, ohne Zeiten. Nur gcc (C99/gnu99) und python3 (Standardbibliothek).
set -euo pipefail
cd "$(dirname "$0")"
JOBS=${JOBS:-2}
W=$(mktemp -d); trap 'rm -rf "$W"' EXIT
(cd ../staerke5_dd_maximum_p7 && sha256sum -c --quiet SHA256SUMS)
(cd ../katalog_spreizungen_49_dot && sha256sum -c --quiet SHA256SUMS)
CF="-O3 -std=gnu99 -Wall -Wno-unused-function"
gcc $CF -o "$W/marken2" marken2.c; gcc $CF -o "$W/z41f" z41f.c
REF7=../staerke5_dd_maximum_p7/referenz/ausgabe.txt
NEUN="andre:0 andre:1 andre:11 nearfield andre:3 andre:5 andre:7 andre:12 andre:13"
if [ "${VOLL:-0}" = 1 ]; then T2="$NEUN"; else T2="andre:1 andre:11 nearfield"; fi
printf '%s\n' $NEUN | xargs -P "$JOBS" -I{} sh -c '"'"$W"'/marken2" {} > "'"$W"'/m_$(echo {} | tr : _)"'
mk() { echo "$W/m_$(echo "$1" | tr : _)"; }
{
echo "== 1. Markierungsklassen: marken2 gegen marken (Kopfzeile und Vertreter/Bahn je Klasse)"
for t in $NEUN; do
  a=$(sed 's/ fp .*//' "$(mk $t)"); b=$(grep -A100000 "^$t: 2450 Marken" $REF7 | awk -v t="$t:" 'NR==1{print;next} /^klasse /{print;next} {exit}' | sed 's/ fp .*//')
  if [ "$a" = "$b" ]; then echo "$(head -1 "$(mk $t)") -- gleich"; else echo "$t -- ABWEICHUNG"; fi
done
echo "== 2. Baumgleichheit: z41f mit SYM=0 gegen ziel41 (Referenzzeilen, gleiche Knotenzahlen)"
printf '%s\n' $T2 | xargs -P "$JOBS" -I{} sh -c 'SYM=0 "'"$W"'/z41f" {} 41 < "'"$W"'/m_$(echo {} | tr : _)" > "'"$W"'/s0_$(echo {} | tr : _)"'
for t in $T2; do
  f="$W/s0_$(echo $t | tr : _)"
  if diff <(grep " ziel 41: " "$f") <(grep "^$t klasse .* ziel 41: " $REF7) > /dev/null; then echo "$t: $(grep -c ' ziel 41: ' "$f") Klassen, Zeilen identisch mit ziel41"; else echo "$t: ABWEICHUNG"; fi
done
echo "== 3. SYM=1 (Vorzeichennormierung) auf den neun Typen: Ziel 41"
printf '%s\n' $T2 | xargs -P "$JOBS" -I{} sh -c 'SYM=1 "'"$W"'/z41f" {} 41 < "'"$W"'/m_$(echo {} | tr : _)" > "'"$W"'/s1_$(echo {} | tr : _)"'
for t in $T2; do tail -n 1 "$W/s1_$(echo $t | tr : _)"; done
echo "== 4. Positivkontrollen (Ziel 10, 11; Zeugen unten unabhaengig in Python geprueft)"
for y in 0 1; do for t in 10 11; do echo "klasse 8 vertreter 4 5" | SYM=$y "$W/z41f" andre:1 $t | grep -v ': 1 Klassen' | sed "s/^/SYM=$y /"; done; done
python3 -I ../katalog_spreizungen_49_dot/export.py 964 > "$W/sp_964.txt"
grep '^klasse 0 ' "$(mk andre:0)" > /dev/null
echo "klasse 0 vertreter 0 1" | SYM=1 "$W/z41f" "datei:$W/sp_964.txt" 11 | grep -v ': 1 Klassen' | sed "s#$W/##; s/^/SYM=1 /"
echo "== 5. Katalogstichprobe: die drei ersten erledigten Eintraege (referenz/erledigt.txt), voll"
for id in $(head -n 3 referenz/erledigt.txt); do ./lauf.sh "$W" "$W" "$id"; tail -n 1 "$W/z_$id.txt"; done
} > ausgabe.neu
# Zeugen unabhaengig pruefen (pruefe_zeugen.py aus staerke5_dd_maximum_p7)
sed 's/^SYM=[01] //' ausgabe.neu | sed "s#datei:sp_964.txt#datei:$W/sp_964.txt#" > "$W/zeugen.txt"
python3 -I ../staerke5_dd_maximum_p7/pruefe_zeugen.py "$W/zeugen.txt" >> ausgabe.neu
REF=referenz/ausgabe.txt
if [ "${VOLL:-0}" = 1 ]; then
  REF=referenz/ausgabe_voll.txt
  xargs -P "$JOBS" -I{} ./lauf.sh "$W" "$W" {} < referenz/erledigt.txt
  while read -r id; do cat "$W/z_$id.txt"; done < referenz/erledigt.txt > "$W/katalog_z41.txt"
  if zcat referenz/katalog_z41.txt.gz | cmp -s - "$W/katalog_z41.txt"; then echo "Katalog-Wiederholung: $(wc -l < referenz/erledigt.txt) Spreizungen, Zeilen identisch" >> ausgabe.neu
  else echo "Katalog-Wiederholung: ABWEICHUNG" >> ausgabe.neu; fi
fi
if [ -f "$REF" ]; then
  if cmp -s ausgabe.neu "$REF"; then echo "Referenzvergleich: OK ($REF)"; else echo "Referenzvergleich: ABWEICHUNG ($REF)"; diff "$REF" ausgabe.neu | head -20; exit 1; fi
else echo "keine Referenz $REF"; fi
