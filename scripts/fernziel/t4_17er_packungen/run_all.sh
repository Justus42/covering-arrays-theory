#!/usr/bin/env bash
# t = 4, q = 11: 17er-Packungen (Astras Ansatz 2). Aufruf aus beliebigem Verzeichnis:
#   ./run_all.sh [all|exact|sample|sat]   (Standard: exact)
# exact : Schritt 1, Kalibrierung q = 5, 7, Messungen Schritt 2, Kontrollen (~30 min, 1 Thread)
# sample: Stichprobe asymmetrischer Einzelfaerbungen + Partnertest (~70 min, 2 Threads)
# sat   : SAT-Messungen einer Seite (python-sat, CaDiCaL 1.9.5; ~70 min)
# nauty : aus dem pynauty-Quellpaket 2.8.8.1 (PyPI, SHA-256 geprueft) oder NAUTY_DIR.
set -euo pipefail
cd "$(dirname "$0")"
src=$PWD
astra=$src/../t4_zwei_erzeuger
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
mode=${1:-exact}
case "$mode" in all|exact|sample|sat) ;; *) echo "usage: $0 [all|exact|sample|sat]" >&2; exit 2 ;; esac
cd "$work"
if [[ -z ${NAUTY_DIR:-} ]]; then
  python3 -m pip download pynauty==2.8.8.1 --no-binary :all: --no-deps -d "$work" -q
  echo "454d3b0e605d649d13478afb090daef4a152f15c4a337a391fe69fded7e683f2  pynauty-2.8.8.1.tar.gz" | sha256sum -c -
  tar xzf pynauty-2.8.8.1.tar.gz
  NAUTY_DIR=$work/pynauty-2.8.8.1/src/nauty2_8_8
  (cd "$NAUTY_DIR" && ./configure > /dev/null 2>&1 && make nauty.a > /dev/null 2>&1)
fi
cxx() { g++ -std=c++17 -O3 -march=native "$@"; }
for p in packings burnside count_c2 pair_cases cell17 count_classes partner_joint knuth2 dump_pair xcover clique_est knuth_joint poscheck; do
  cxx "$src/$p.cpp" -o "$p"
done
for p in canon_nauty calib canon_col; do
  cxx -I"$NAUTY_DIR" "$src/$p.cpp" "$NAUTY_DIR/nauty.a" -o "$p"
done
cxx "$astra/five.cpp" -o five
cxx "$astra/partner.cpp" -o partner

./packings 11 > p11.txt
sha256sum p11.txt
partner_test() { # Datei mit Faerbungen (220 Objektfarben je Zeile) -> alle 11 Ankerlagen
  python3 "$src/to_astra.py" < "$1" > astra_in.txt
  ./partner 11 "$(wc -l < astra_in.txt)" < astra_in.txt
}

if [[ $mode == exact || $mode == all ]]; then
  echo "== Schritt 1: Typen der 17er-Packungen (Weg A nauty, Weg B Burnside/Union-Find) =="
  ./canon_nauty 11 < p11.txt
  ./burnside 11 < p11.txt
  python3 "$src/diagonal.py" p11.txt
  echo "== Kalibrierung q = 5, 7 (dieselbe Pipeline) =="
  ./calib 5
  ./calib 7
  echo "== Schritt 2: Faelle (C1, C2) =="
  ./count_c2 p11.txt 0 2
  ./pair_cases p11.txt 0 2
  echo "== Schritt 2: Zellvertraeglichkeit je Paar von 17er-Klassen (c_P, c_Q) =="
  ./cell17 p11.txt 0 2
  echo "== Schritt 2: Knuth, Elementebene (je Typ 5 Paare, 2000 Pfade) =="
  ./knuth2 p11.txt 0 5 2000 1000000
  ./knuth2 p11.txt 2 5 2000 1000000
  echo "== Schritt 2: Zahl der moeglichen Restklassen (C1 bzw. C1 + ein C2) =="
  ./count_classes p11.txt 0 1
  echo "== Schritt 2: Knuth, Klassenebene (je Typ 4 Paare, 40 Pfade) =="
  ./dump_pair p11.txt 0 4 11 0 > pA.txt
  ./dump_pair p11.txt 2 4 12 0 > pB.txt
  cat pA.txt pB.txt | ./xcover knuth 40
  echo "== Variante: alle 17er-Klassen zuerst (Cliquen-Schaetzung) =="
  ./clique_est p11.txt 0 5 20 200
  ./clique_est p11.txt 2 5 20 200
  echo "== Variante: gemeinsame Suche (c_P, c_Q) mit Zellbedingung, nur C1 fixiert =="
  ./knuth_joint p11.txt 0 300
  ./knuth_joint p11.txt 2 300
  echo "== Kontrollen an Astras C5-Faerbungen =="
  ./five > /dev/null
  sha256sum q11.txt
  python3 "$src/convert_five.py" < q11.txt > c5obj.txt
  sed 's/^/FAERBUNG c5 /' c5obj.txt | ./canon_col c5reps.txt
  ./poscheck p11.txt 3 20000000 5 < c5obj.txt
  ./poscheck p11.txt 3 20000000 4 < c5obj.txt
  echo "-- Elementloeser joint.hpp als Partnersuche (Limit 5e7 Knoten) vs. partner.cpp --"
  ./partner_joint 1 50000000 < c5obj.txt
  head -1 c5obj.txt > c5first.txt
  partner_test c5first.txt
  python3 - c5obj.txt > known.txt <<'PY'
import sys
col = list(map(int, open(sys.argv[1]).readline().split()))
c17 = [X for X in range(10) if sum(1 for o in range(55, 220) if col[o] == X) == 17]
for m in (4, 3, 2):
    keep = {X: i for i, X in enumerate(c17[:m])}
    print(f"bekannt_m{m}", " ".join(str(keep.get(c, -1)) for c in col))
PY
  ./xcover nodes 20000000 < known.txt 2> known_sols.txt
  ./canon_col known_reps.txt < known_sols.txt
  partner_test known_reps.txt
fi

if [[ $mode == sample || $mode == all ]]; then
  echo "== Stichprobe: asymmetrische Einzelfaerbungen, Partnertest in allen 11 Ankerlagen =="
  ./five > /dev/null
  python3 "$src/convert_five.py" < q11.txt > c5obj.txt
  sed 's/^/FAERBUNG c5 /' c5obj.txt | ./canon_col c5reps.txt > /dev/null
  python3 "$src/sample.py" ./xcover c5reps.txt 40 40 2 3000000 2 2026 > samp.txt 2> samp.log
  grep '^# Runde' samp.log
  ./canon_col samp_reps.txt < samp.txt
  sha256sum samp_reps.txt
  partner_test samp_reps.txt
fi

if [[ $mode == sat || $mode == all ]]; then
  echo "== SAT (eine Seite), Konfliktbudgets =="
  python3 - > free.txt <<'PY'
from itertools import combinations
tr = list(combinations(range(11), 3))
col = [-1] * 220
col[0] = 0
k = 1
for i, t in enumerate(tr):
    if t[:2] == (0, 1):
        col[55 + i] = k
        k += 1
print("frei", " ".join(map(str, col)))
PY
  python3 "$src/one_sat.py" 2000000 < free.txt | grep -v '^FARBUNG'
  ./dump_pair p11.txt 0 5 7 1 | python3 "$src/one_sat.py" 200000 | grep -v '^FARBUNG'
  ./five > /dev/null
  python3 "$src/convert_five.py" < q11.txt | head -1 > c5one.txt
  python3 - c5one.txt <<'PY' | python3 "$src/one_sat.py" 3000000 | grep -v '^FARBUNG'
import sys
col = list(map(int, open(sys.argv[1]).readline().split()))
c17 = [X for X in range(10) if sum(1 for o in range(55, 220) if col[o] == X) == 17]
for m in (2, 3, 4):
    keep = set(c17[:m])
    print(f"bekannt_m{m}", " ".join(str(c if c in keep else -1) for c in col))
PY
fi
