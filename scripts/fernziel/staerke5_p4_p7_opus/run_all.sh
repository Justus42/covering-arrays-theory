#!/bin/sh
# Staerke 5, (P4) bei p = 7: Machbarkeit der Methode aus Satz P5 (Opus).
# Nur gcc (C-Standardbibliothek) und python3 (Standardbibliothek).  Deterministisch
# (Knuth-Schaetzer mit festem Startwert); Zeiten nur auf stderr, nicht in ausgabe.txt.
#
# Laufzeit (ein Kern, Xeon 2,3 GHz):
#   sh run_all.sh          voll, ca. 24 min: Gruppen und Paarbahnen aller 1347 Spreizungen,
#                          D34-Naehe aller 1347, Kontrollen (p = 5 exakt und Knuth, Kegelschnitt),
#                          Knuth-Schaetzer an 36 Paarklassen aus 18 Typen (je 1000 Proben) und
#                          Stabilitaet (3 Startwerte, 3 Achsenwahlen); Vergleich mit referenz.txt
#   sh run_all.sh --teil   ca. 1,5 min: Gruppen und D34 nur fuer 12 Typen, Kontrollen, Knuth an
#                          4 Paarklassen (je 200 Proben); Vergleich mit referenz_teil.txt
#
# Kein Volllauf der Lift-Suche: geschaetzt 1,5e12 Knoten je Paarklasse, 853 047 Klassen
# (siehe docs/fernziel/STAERKE5_P4_P7_MACHBARKEIT_OPUS.md).
set -e
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
KD=../katalog_spreizungen_49_dot
(cd "$KD" && sha256sum -c SHA256SUMS --ignore-missing --quiet)
K=$KD/catalogue49.txt
B=$(mktemp -d)
trap 'rm -rf "$B"' EXIT
gcc -O2 -o "$B/lift7" lift7.c
L="$B/lift7"
TYPEN="973 972 965 967 971 969 950 970 954 1 2a 851"
if [ "$1" = "--teil" ]; then
  REF=referenz_teil.txt
  {
    echo "== Gruppen (12 Typen) =="; "$L" gruppen "$K" $TYPEN > "$B/gr.txt"; cat "$B/gr.txt"
    python3 vergleich_meta.py "$KD/metadata.jsonl" "$B/gr.txt"
    echo "== D34-Naehe (12 Typen) =="; "$L" regulaer "$K" $TYPEN
    echo "== Kontrolle p = 7: Pseudo-Kegelschnitt =="; "$L" kegel "$K"
    echo "== Kontrolle p = 5: erste drei Paarklassen exakt, alle 21 Knuth =="
    head -3 p5_gm.txt > "$B/p5_3.txt"; "$L" roh 5 "$B/p5_3.txt"; "$L" roh 5 p5_gm.txt 2000
    echo "== Knuth-Schaetzer p = 7 (4 Paarklassen, je 200 Proben) =="
    "$L" knuth "$K" 973 0 1 --proben 200 --seed 1
    "$L" knuth "$K" 972 0 1 --proben 200 --seed 1
    "$L" knuth "$K" 1 0 1 --proben 200 --seed 1
    "$L" knuth "$K" 851 48 49 --proben 200 --seed 1
  } > ausgabe.txt
else
  REF=referenz.txt
  {
    echo "== Gruppen und Paarbahnen (alle 1347) =="; "$L" gruppen "$K" > "$B/gr.txt"; cat "$B/gr.txt"
    python3 vergleich_meta.py "$KD/metadata.jsonl" "$B/gr.txt"
    echo "== D34-Naehe (alle 1347) =="; "$L" regulaer "$K"
    echo "== Kontrolle p = 7: Pseudo-Kegelschnitt =="; "$L" kegel "$K"
    echo "== Kontrolle p = 5: Normalformen aus spreads.c (P5) neu erzeugen =="
    sed 's/      lift_search(gm);/      if (getenv("DUMPGM")) { printf("GM %d", Q-4); for (int z = 0; z < Q-4; z++) printf(" %d", gm[z]); printf("\\n"); }\n      lift_search(gm);/' \
      ../staerke5_p4_p5_opus/spreads.c > "$B/spreads_dump.c"
    gcc -O2 -o "$B/spreads_dump" "$B/spreads_dump.c"
    DUMPGM=1 "$B/spreads_dump" 5 --teil 1 > "$B/p5teil.txt"
    grep '^GM' "$B/p5teil.txt" | sed 's/^GM //' > "$B/p5_gm.txt"
    if cmp -s "$B/p5_gm.txt" p5_gm.txt; then echo "p5_gm.txt reproduziert"; else echo "p5_gm.txt ABWEICHUNG"; fi
    "$L" roh 5 p5_gm.txt | grep -v gesamt | sed 's/.*Knoten \([0-9]*\),.*/\1/' > "$B/mine.txt"
    grep 'Paar (' ../staerke5_p4_p5_opus/referenz_teil.txt | grep 'Typ  *[0-9]* Paar' | sed -n '4,$p' | sed 's/.*Knoten \([0-9]*\),.*/\1/' > "$B/ref.txt"
    if cmp -s "$B/mine.txt" "$B/ref.txt"; then echo "p = 5: Knotenzahlen identisch mit staerke5_p4_p5_opus/referenz_teil.txt (21 Klassen)"; else echo "p = 5: ABWEICHUNG"; fi
    "$L" roh 5 p5_gm.txt; "$L" roh 5 p5_gm.txt 2000
    echo "== Knuth-Schaetzer p = 7: Stabilitaet (Typ 1, Paar (0,1)) =="
    for s in 1 2 3; do "$L" knuth "$K" 1 0 1 --proben 1000 --seed $s; done
    "$L" knuth "$K" 1 0 1 10 20 30 --proben 1000 --seed 1
    "$L" knuth "$K" 1 0 1 47 48 49 --proben 1000 --seed 1
    echo "== Knuth-Schaetzer p = 7: 18 Typen, erste und letzte Paarbahn, je 1000 Proben =="
    for id in 973 972 965 967 971 969 950 970 954 1 2a 7 129a 268a 397 851 8 317a; do
      "$L" paare "$K" $id > "$B/paare.txt"
      n=$(wc -l < "$B/paare.txt")
      for ln in 1 $n; do
        set -- $(sed -n "${ln}p" "$B/paare.txt")
        "$L" knuth "$K" $id $1 $2 --proben 1000 --seed 1
      done
    done
  } > ausgabe.txt
fi
if diff -u "$REF" ausgabe.txt; then echo "OK: Ausgabe gleich $REF"; else echo "ABWEICHUNG"; exit 1; fi
