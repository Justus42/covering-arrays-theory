#!/usr/bin/env bash
# DD-Maximum unter fester Spreizung, p = 7.  Reproduktion aller Tabellenwerte.
#   bash run_all.sh            Standardlauf (ca. 3,5 h CPU; mit JOBS=4 ca. 1 h Wandzeit)
#   VOLL=1 bash run_all.sh     zusaetzlich Blockschranken fuer Hall, Dickson, ausserg. Fastkoerper
# Ausgabe: ausgabe.neu (deterministisch, ohne Zeiten), Vergleich byteweise mit referenz/ausgabe.txt
# (bzw. referenz/ausgabe_voll.txt). Nur gcc (C99) und python3 (Standardbibliothek).
set -euo pipefail
cd "$(dirname "$0")"
JOBS=${JOBS:-4}
W=$(mktemp -d)
trap 'rm -rf "$W"' EXIT
CF="-O2 -std=gnu99 -Wall -Wno-unused-function"
for p in kontrollen marken ziel41 untergrenze teile exakt2 basisrelax subregulaer; do gcc $CF -o "$W/$p" $p.c; done
TYPEN=${TYPEN:-"andre:0 andre:1 andre:11 nearfield andre:3 andre:5 andre:7 andre:12 andre:13"}
SR=${SR:-"sr3:3:1 sr3b:3:2 sr4:4:1 sr5:5:7 sr6:6:7"}
# 1. Kontrollen und subregulaere Spreizungen
"$W/kontrollen" > "$W/01_kontrollen.txt"
: > "$W/02_subregulaer.txt"
for x in $SR; do IFS=: read n c s <<< "$x"; "$W/subregulaer" $c $s "$W/$n.txt" 2>/dev/null | sed "s#$W/##" >> "$W/02_subregulaer.txt"; done
# 2. Markierungsklassen (parallel)
{ for t in $TYPEN; do echo "$t"; done; for x in $SR; do echo "datei:$W/${x%%:*}.txt"; done; } |
  xargs -P "$JOBS" -I{} sh -c 'f=$(echo "{}" | sed "s#.*/##; s#[:.]#_#g"); "'"$W"'/marken" "{}" > "'"$W"'/m_$f"'
mk() { echo "$W/m_$(echo "$1" | sed 's#.*/##; s#[:.]#_#g')"; }
# Stichprobe der subregulaeren Klassen: Klasse 0 und jede k-te, ca. 12 je Spreizung
for x in $SR; do n=${x%%:*}; m=$(mk "datei:$W/$n.txt"); k=$(awk '/Klassen/{print int(($4+11)/12)}' "$m");
  awk -v k="$k" '/^klasse/{ if ($2 % k == 0) print }' "$m" > "$m.stichprobe"; done
# 3. Ziel 41 (vollstaendig), Untergrenzen (Heuristik), je Typ als eigener Auftrag
{
  for t in $TYPEN; do echo "ziel41 $t $(mk $t) z41_$t"; echo "unter $t $(mk $t) ug_$t"; done
  for x in $SR; do n=${x%%:*}; m=$(mk "datei:$W/$n.txt"); echo "ziel41 datei:$W/$n.txt $m.stichprobe z41_$n"; echo "unter datei:$W/$n.txt $m.stichprobe ug_$n"; done
  echo "teile andre:0 $(mk andre:0) tl12_andre:0"
  if [ "${VOLL:-0}" = 1 ]; then for t in andre:1 andre:11 nearfield; do echo "teile $t $(mk $t) tl12_$t"; done; fi
  echo "lang andre:11 7 ugL_andre:11_7"; echo "lang nearfield 3 ugL_nearfield_3"
  echo "exakt andre:0 0 ex_andre:0_O16b"; echo "exakt andre:0 1 ex_andre:0_O16a"
  echo "relax x x relax"
} > "$W/auftraege"
cat > "$W/job.sh" <<JOB
#!/usr/bin/env bash
set -e
W="$W"
read -r art t m out <<< "\$1"
case \$art in
  ziel41) "\$W/ziel41" "\$t" 41 < "\$m" | sed "s#\$W/##g" > "\$W/r_\$out" ;;
  unter)  "\$W/untergrenze" "\$t" 300000 1 < "\$m" | sed "s#\$W/##g" > "\$W/r_\$out" ;;
  teile)  "\$W/teile" "\$t" 12 < "\$m" 2>/dev/null > "\$W/r_\$out" ;;
  lang)   grep "^klasse \$m " "\$W/m_\$(echo \$t | sed 's#[:.]#_#g')" | "\$W/untergrenze" "\$t" 5000000 11 > "\$W/r_\$out" ;;
  exakt)  if [ "\$m" = 1 ]; then TIE=1 "\$W/exakt2" "\$t" 0 1 0 3 2>/dev/null > "\$W/r_\$out"; else "\$W/exakt2" "\$t" 0 1 0 3 2>/dev/null > "\$W/r_\$out"; fi ;;
  relax)  for t in andre:0 andre:1 nearfield; do for b in 0 1 2; do "\$W/basisrelax" \$t 0 1 \$b 400000 1; done; done > "\$W/r_\$out" ;;
esac
JOB
chmod +x "$W/job.sh"
xargs -P "$JOBS" -d '\n' -I{} "$W/job.sh" "{}" < "$W/auftraege"
# 4. Zusammenfuehren in fester Reihenfolge
{
  echo "== Kontrollen"; cat "$W/01_kontrollen.txt"
  echo "== Subregulaere Spreizungen (Teil 4)"; cat "$W/02_subregulaer.txt"
  echo "== Markierungsklassen"
  for t in $TYPEN; do cat "$(mk $t)"; done
  for x in $SR; do n=${x%%:*}; head -n 1 "$(mk "datei:$W/$n.txt")" | sed "s#$W/##"; done
  echo "== Aequivalenztest (gemeinsame kanonische Markierungsform)"
  python3 vergleich.py $(for t in $TYPEN; do mk $t; done) $(for x in $SR; do mk "datei:$W/${x%%:*}.txt"; done) | sed "s#$W/##g"
  echo "== Ziel 41 (vollstaendige Suche je Klasse)"
  for t in $TYPEN; do cat "$W/r_z41_$t"; done; for x in $SR; do cat "$W/r_z41_${x%%:*}"; done
  echo "== Untergrenzen (lokale Suche, Zeugen)"
  for t in $TYPEN; do cat "$W/r_ug_$t"; done; for x in $SR; do cat "$W/r_ug_${x%%:*}"; done
  echo "== Lange lokale Suche"; cat "$W/r_ugL_andre:11_7" "$W/r_ugL_nearfield_3"
  echo "== Blockschranken (Bloecke zu 12 D)"; cat "$W/r_tl12_andre:0"
  if [ "${VOLL:-0}" = 1 ]; then for t in andre:1 andre:11 nearfield; do cat "$W/r_tl12_$t"; done; fi
  echo "== Exakt auf den 16er-Bahnen (regulaer, Marke (0,1))"; cat "$W/r_ex_andre:0_O16b" "$W/r_ex_andre:0_O16a"
  echo "== Basisrelaxationen (Teil 3, Untergrenzen)"; cat "$W/r_relax"
} > ausgabe.neu
# 5. Unabhaengige Zeugenpruefung (Python)
cp "$W"/sr*.txt . 2>/dev/null || true
sed 's#datei:\(sr[0-9b]*\.txt\)#datei:\1#' ausgabe.neu > "$W/zeugen.txt"
python3 -I pruefe_zeugen.py "$W/zeugen.txt" >> ausgabe.neu
rm -f sr3.txt sr3b.txt sr4.txt sr5.txt sr6.txt
REF=referenz/ausgabe.txt; [ "${VOLL:-0}" = 1 ] && REF=referenz/ausgabe_voll.txt
if [ -f "$REF" ]; then
  if cmp -s ausgabe.neu "$REF"; then echo "Referenzvergleich: OK ($REF)"; else echo "Referenzvergleich: ABWEICHUNG ($REF)"; diff "$REF" ausgabe.neu | head -20; exit 1; fi
else echo "keine Referenz $REF"; fi
