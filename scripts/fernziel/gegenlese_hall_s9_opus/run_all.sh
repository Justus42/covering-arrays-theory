#!/bin/sh
# Gegenlese Opus zu STAERKE5_HALL_S9_DOT.md. Eigene F81-Arithmetik (f81.h), eigenes Programm (gls9.c), eigene Python-Bilanzen.
# Aufruf:  sh run_all.sh            alles, einschliesslich dh-Volllauf (ca. 40 min bei 4 Threads)
#          sh run_all.sh --schnell  ohne dh-Volllauf und ohne Stufe-2-Block
# Eingaben aus Dots Paket (nur gelesen): ref/run1/*.txt (DH7-, HH8-Zeilen).
set -eu
cd "$(dirname "$0")"
dot=../staerke5_hall_s9_dot
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT HUP INT TERM
export OMP_NUM_THREADS=${NPROC:-4}
gcc -O3 -fopenmp -o "$work/gls9" gls9.c
LC_ALL=C; export LC_ALL
grep -h '^DH7 ' "$dot"/ref/run1/*.txt > "$work/dh7.txt"
grep -h '^HH8 ' "$dot"/ref/run1/*.txt > "$work/hh8.txt"
out=$work/ausgabe.txt
{
  echo "== Koerper =="; "$work/gls9" field
  echo "== Bilanzen (CB), (L)/(R), Kurve (C) =="; python3 -I bilanz.py
  echo "== Siebenerkappen: Rohzaehlung, Klassen, Stabilisator, Burnside =="; "$work/gls9" enum
  echo "== Letzter Neuner (ID 52871) =="; "$work/gls9" final
  echo "== Normierung (Q) an den 17 konischen Bloecken der dh-Reste =="; "$work/gls9" normq "$work/dh7.txt"
  echo "== Dots 35 dh-Reste: Rang D=31 und CB =="; "$work/gls9" dh7 "$work/dh7.txt" 0
  echo "== hh Stufe 1: jede 500. HH8-Zeile, Ergaenzungslisten in Richtung 7 =="; "$work/gls9" hh8 "$work/hh8.txt" 500
  echo "== Koplanaritaet (Teil 2) =="; python3 -I ebenen.py "$work/dh7.txt"
} > "$out"
if [ "${1:-}" != "--schnell" ]; then
  {
    echo "== hh Stufe 2, ganzer Block 50000 (Dots Zaehlzeile: old=906 conic=116 rk32dead=654 ext=8120 pass=1) =="
    grep -h '^HH8 ' "$dot"/ref/run1/50000.txt > "$work/b50000.txt"; "$work/gls9" stage2blk "$work/b50000.txt"
    echo "== dh-Volllauf: alle eigenen Bahnvertreter, Rang D=31, CB, Achter-Ergaenzungen =="
    "$work/gls9" dhfull 2>/dev/null
    echo "== Dots DH7-Liste in eigenen Schluesseln =="; "$work/gls9" dotkeys "$work/dh7.txt" | sort
  } >> "$out"
  grep '^DHLOW ' "$out" | awk '{print $2}' | sort > "$work/k1"
  grep '^DOTKEY ' "$out" | awk '{print $2}' | sort > "$work/k2"
  if cmp -s "$work/k1" "$work/k2"; then echo "VERGLEICH Menge der dh-Reste (Rang<482) eigene = Dots DH7-Liste: ja ($(wc -l < "$work/k1") Kappen)"; else echo "VERGLEICH Menge der dh-Reste: NEIN"; fi >> "$out"
  if [ ! -f ref/ausgabe.txt ]; then mkdir -p ref; cp "$out" ref/ausgabe.txt; echo "Referenz neu geschrieben."; fi
  cmp ref/ausgabe.txt "$out" && echo "Referenz identisch (Volllauf)."
else
  head -n "$(wc -l < "$out")" ref/ausgabe.txt | cmp - "$out" && echo "Referenz identisch (Schnelllauf, ohne dh-Volllauf)."
fi
