#!/bin/sh
# Gegenlese Opus zu Dot, Nachtrag 335 (Hall-Baer-Kopplung). Unabhaengige Nachrechnung.
# Aufruf: sh run_all.sh            -> vergleicht mit ref/
#         RECORD_REFERENCE=1 sh run_all.sh -> schreibt ref/ neu
# Benoetigt: cc mit OpenMP, Python 3 mit NumPy. Liest nur Dots Referenzdateien
# ../staerke5_hall_baer_kopplung_dot/ref/h1.txt, h2.txt (Restlisten) zum Abgleich.
set -eu
here=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
cd "$here"
dot="$here/../staerke5_hall_baer_kopplung_dot/ref"
work=$(mktemp -d); trap 'rm -rf "$work"' EXIT HUP INT TERM
NPROC=${NPROC:-4}
${CC:-cc} -O2 -fopenmp kappen.c -o "$work/kappen"
# 1. Kappenzahlen, Bahnen, Rohgegenprobe ohne Normalform
for h in 0 1 2; do "$work/kappen" $h 1 count; done > "$work/zaehlung.txt"
"$work/kappen" 0 1 brute >> "$work/zaehlung.txt"
# 2. Rangtest Stufe 1 auf allen Bahnvertretern (eigene F49-Arithmetik)
for h in 0 1 2; do "$work/kappen" $h "$NPROC" rank | grep -v '^maske' > "$work/rang$h.txt"; done
# 3. Abgleich der Restmengen mit Dot (Umrechnung in eigene Bahnnormalform)
for h in 1 2; do
  grep '^REST' "$dot/h$h.txt" | awk '{print $4,$7,$8}' | "$work/kappen" $h 1 canon | sort > "$work/dot_rest$h.txt"
  grep '^REST' "$work/rang$h.txt" | sed 's/.*| //' | sort > "$work/eig_rest$h.txt"
  if cmp -s "$work/dot_rest$h.txt" "$work/eig_rest$h.txt"; then echo "h=$h Restmengen identisch: $(wc -l < "$work/eig_rest$h.txt")"; else echo "h=$h Restmengen VERSCHIEDEN"; fi
done > "$work/abgleich.txt"
# 4. Zweite Stufe: alle h=1-Reste, Stichprobe h=2 (21044 und jede 60. Zeile von Dots Liste)
python3 -I stufe2.py 1 < "$work/eig_rest1.txt" > "$work/stufe2_h1.txt"
(grep '^REST 2 21044 ' "$dot/h2.txt"; grep '^REST' "$dot/h2.txt" | awk 'NR%60==1') | awk '{print $4,$7,$8}' \
  | "$work/kappen" 2 1 canon > "$work/h2stichprobe.txt"
python3 -I stufe2.py 2 < "$work/h2stichprobe.txt" > "$work/stufe2_h2.txt"
# 5. Siebenerblock, Kurve (C), Bezout-Bilanz; Aussenseiter-Kriterium (H)
python3 -I block_kurve.py "$work/h2stichprobe.txt" > "$work/block_kurve.txt"
python3 -I aussenseiter.py > "$work/aussenseiter.txt"
st=0
for f in zaehlung.txt rang0.txt rang1.txt rang2.txt abgleich.txt stufe2_h1.txt h2stichprobe.txt stufe2_h2.txt block_kurve.txt aussenseiter.txt; do
  if [ "${RECORD_REFERENCE:-0}" = 1 ]; then cp "$work/$f" "ref/$f"; else diff -u "ref/$f" "$work/$f" || st=1; fi
done
cat "$work/abgleich.txt"
if [ "${RECORD_REFERENCE:-0}" = 1 ]; then echo "Referenz aufgezeichnet (10 Dateien)"; elif [ "$st" = 0 ]; then echo "Referenzvergleich: OK (10 Dateien)"; else echo "Referenzvergleich: ABWEICHUNG"; fi
exit $st
