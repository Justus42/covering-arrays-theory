#!/usr/bin/env bash
# Schnittkriterien fuer die obere MDS-Kante p = 11 (Zielcode (13, 11^9, 5)_11), Rang 7 und W-Ebene.
# Erzeugt ausgabe_neu.txt und vergleicht mit der Referenz ausgabe.txt (ohne Zeiten).
# Braucht ../mds_p11_rang7_rest (Header, gegen.py, Ankerlisten), wird per SHA256SUMS geprueft.
# JOBS = Zahl paralleler Prozesse (Standard 4). Speicher: je Fixpunkt-Prozess rund 1 GB.
# Gemessen: 68 CPU-Minuten, 25 Minuten Wandzeit mit 4 Kernen.
set -euo pipefail
export LC_ALL=C
cd "$(dirname "$0")"
JOBS=${JOBS:-4}
REST=../mds_p11_rang7_rest
(cd "$REST" && sha256sum -c --quiet SHA256SUMS)
B=$(mktemp -d)
trap 'rm -rf "$B"' EXIT
for p in tabelle fixpunkt kappa wrang r7plus; do
  g++ -O2 -march=native -I"$REST" -o "$B/$p" "$p.cpp"
done
cat "$REST/anker_leicht.txt" "$REST/anker_schwer.txt" | sort -n > "$B/alle.txt"     # 1 664 nichtorthogonale Bahnen
sort -n "$REST/anker_schwer.txt" > "$B/schwer.txt"                                   # 297 offene Bahnen
# parallel ueber Teillisten, Ausgabe in fester Reihenfolge
teile() { # teile <programm> <liste> <ausgabe> [args vor k...]
  local prog=$1 list=$2 out=$3; shift 3
  rm -f "$B"/teil_*; split -n l/"$JOBS" -d "$list" "$B/teil_"
  local pids=() f; for f in "$B"/teil_?? ; do ( xargs "$prog" "$@" < "$f" > "$f.out" ) & pids+=($!); done
  wait "${pids[@]}"
  cat "$B"/teil_*.out > "$out"; }
# Hintergrundauftrag mit Begrenzung auf JOBS: par <id> <praefix> befehl...  -> $B/p_<id>.txt
par() { while [ "$(jobs -rp | wc -l)" -ge "$JOBS" ]; do wait -n; done
  local id=$1 lab=$2; shift 2
  ( printf '%s' "$lab"; "$@" ) > "$B/p_$id.txt" & }
OUT=ausgabe_neu.txt
{
  echo "## 1 kappa-Lemma in W (alle 1 664 Bahnen, Schwelle k)"
  "$B/kappa" 1 1836 > "$B/kappa.txt"
  tail -n 1 "$B/kappa.txt"
  awk '$3=="faellt"{print $2}' "$B/kappa.txt" | sort -n > "$B/kappa_tot.txt"

  echo "## 2 W-Fixpunkt der Paarverbote bei eigener Schwelle k (alle 1 664 Bahnen)"
  "$B/tabelle" "$B/tab.bin"
  teile "$B/fixpunkt" "$B/alle.txt" "$B/fix.txt" "$B/tab.bin"
  awk '$1=="k"{k=$2; if($4=="JA"){d[k]=0; ord[++n]=k}} $1=="z"{d[k]++} END{for(i=1;i<=n;i++) print ord[i], d[ord[i]]}' "$B/fix.txt" | sort -n > "$B/fix_tot.txt"
  awk '{n++; if($2==1) e++; else{m++; s+=$2; if($2>x) x=$2}} END{printf "fixpunkt: tot %d, davon Kettenlaenge 1 (leerer Pool) %d, laenger %d (Schritte %d, max %d)\n",n,e,m,s,x}' "$B/fix_tot.txt"
  awk '$2==1{print $1}' "$B/fix_tot.txt" > "$B/leer.txt"
  awk '$2>1{print $1}' "$B/fix_tot.txt" > "$B/fixneu.txt"
  echo "neu tote Bahnen (k:Kettenlaenge):"; awk '$2>1{printf "%s:%s ", $1, $2} END{print ""}' "$B/fix_tot.txt" | fold -s -w 120
  echo "Kettendatei sha256: $(sha256sum < "$B/fix.txt" | cut -c1-16)"
  echo "kappa-Ausschluesse ausserhalb leerer Pools: $(comm -23 <(sort "$B/kappa_tot.txt") <(sort "$B/leer.txt") | wc -l)"
  echo "unter den 297 offenen Bahnen tot: $(comm -12 <(sort "$B/fixneu.txt") <(sort "$B/schwer.txt") | wc -l)"

  # Abschnitte 3, 5, 6, 7 laufen im Hintergrund, Abschnitt 4 parallel dazu
  python3 pruef_fix.py "$B/fix.txt" > "$B/pruef.txt" &
  comm -23 <(sort "$B/alle.txt") <(sort "$B/leer.txt") | sort -n > "$B/rest936.txt"
  teile "$B/wrang" "$B/rest936.txt" "$B/wrang.txt"
  for E in 0 4 12; do par 5_$E "EXTRA=$E " env EXTRA=$E "$B/r7plus" kontrolle 3 2 10; done
  for K in 4 100 300 340; do for E in 0 4 12 13; do par 6_$(printf %04d $K)_$E "EXTRA=$E " env EXTRA=$E "$B/r7plus" schaetz $K 2 30; done; done
  for K in 700 1810; do par 6_t$(printf %04d $K) "THR=1 " env THR=1 "$B/r7plus" schaetz $K 2 30; done
  for E in 0 4 8 12; do par 7_a_$(printf %02d $E) "EXTRA=$E " env EXTRA=$E "$B/r7plus" lauf 300 2; done
  for E in 0 13; do par 7_b_$(printf %02d $E) "EXTRA=$E " env EXTRA=$E "$B/r7plus" lauf 340 1; done
  wait

  echo "## 3 Unabhaengige Nachpruefung aller Zeugnisketten (pruef_fix.py, Python, gegen.py)"
  cat "$B/pruef.txt"

  echo "## 4 W-Rangtest mit Q-Zertifikat (936 Bahnen ohne leeren Pool)"
  wc -l < "$B/rest936.txt"
  awk '$3=="faellt"{z++} $3=="bleibt"&&/ohnezert/{o++} $3=="bleibt"&&!/ohnezert/{b++} END{printf "wrang: faellt (zertifikat) %d, nur modulo p ausserhalb (ohnezert) %d, bleibt %d\n",z,o,b}' "$B/wrang.txt"
  awk '$3=="faellt"{print $2}' "$B/wrang.txt" | sort -n > "$B/wrang_tot.txt"
  echo "wrang tot:"; paste -sd' ' "$B/wrang_tot.txt" | fold -s -w 120
  echo "nur modulo p:"; awk '$3=="bleibt"&&/ohnezert/{print $2}' "$B/wrang.txt" | paste -sd' ' | fold -s -w 120
  F=$(comm -12 <(sort "$B/fixneu.txt") <(sort "$B/wrang_tot.txt") | wc -l)
  U=$(sort -u "$B/fixneu.txt" "$B/wrang_tot.txt" | wc -l)
  echo "Fixpunkt und Rangtest gemeinsam $F, Vereinigung $U, darunter offene Bahnen $(sort -u "$B/fixneu.txt" "$B/wrang_tot.txt" | sort | comm -12 - <(sort "$B/schwer.txt") | wc -l)"
  echo "in jedem Rang ausgeschlossen: $(cat "$B/leer.txt" "$B/fixneu.txt" "$B/wrang_tot.txt" | sort -u | wc -l) von 1664"

  echo "## 5 Positivkontrollen r7plus (Anker 3, die ersten 10 Raeume ueber O(3), FR 2)"
  for E in 0 4 12; do cat "$B/p_5_$E.txt"; done
  echo "## 6 Knuth-Schaetzung: Lemma R+ (EXTRA) und volle Zulaessigkeit (THR=1), FR 2, 30 Proben"
  for K in 0004 0100 0300 0340; do for E in 0 4 12 13; do cat "$B/p_6_${K}_$E.txt"; done; done
  cat "$B"/p_6_t*.txt
  echo "## 7 Vollaufzaehlung zum Vergleich (Knoten, nicht Zeit; Zeiten im Bericht)"
  cat "$B"/p_7_*.txt
} > "$OUT"
if diff -q ausgabe.txt "$OUT" > /dev/null; then echo "OK: Ausgabe gleich Referenz"; else echo "ABWEICHUNG: diff ausgabe.txt $OUT"; exit 1; fi
