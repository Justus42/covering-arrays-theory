#!/usr/bin/env bash
# Reproduktion zu docs/fernziel/LEMMA_Z_KORANG4_OPUS.md.
# Standard (nur Python-Standardbibliothek, deterministisch, ca. 2 min): E1, E5, Zeugenpruefung;
#   Ausgabe wird mit referenz.txt verglichen.
# Mit --sat zusaetzlich die CP-SAT-Laeufe (OR-Tools 9.15, 4 Worker; Status-Zeilen sind reproduzierbar,
#   gefundene Zeugen nicht byte-gleich, sie landen in einem Temp-Ordner). Laufzeit etwa 1-2 h.
set -euo pipefail
cd "$(dirname "$0")"
sha256sum -c --quiet SHA256SUMS
out=$(mktemp)
{
  echo "== E1 Geometrie: Sekanten, Z, Varianz, Momentenfenster, Lemma I4, sichere Geraden, A3-Richtungen"
  python3 e1_geometrie.py 7
  python3 e1_geometrie.py 11
  echo "== E5 Normkurve, Fernebene x0 = 0: |D cap m| und volle Linien"
  python3 e5_scheiben.py 7 11 13 17 19 23 29 31
  echo "== Zeugen (nur Standardbibliothek)"
  python3 pruefe_zeugen.py
} > "$out"
if diff -u referenz.txt "$out"; then echo "OK: Ausgabe gleich referenz.txt"; else echo "ABWEICHUNG"; exit 1; fi
rm -f "$out"
if [[ "${1:-}" == "--sat" ]]; then
  export ZEUGEN_DIR=$(mktemp -d)   # neue Zeugen nicht ueber die abgelegten schreiben
  echo "== E2 exakte Schichten in keiner Hyperebene"
  for f in normkurve kegel_plus zwei_kegel linie_plus2 moment4 zufall1; do python3 e2_exakt.py 5 $f keine_hyperebene 120 4; done
  for f in normkurve zufall1 zufall2 kegel_plus linie_plus2 linie_plus3; do python3 e2_exakt.py 7 $f keine_hyperebene 1200 4; done
  echo "== E3 Schichten delta = 1, 2, 3 (Zufallsziel) und fern von allen Hyperebenen (weit)"
  for f in normkurve kegel_plus zufall2; do for d in 1 2 3; do python3 e3_schichten.py 7 $f $d 1 120 4; done; done
  for f in normkurve zufall2 kegel_plus; do python3 e3_schichten.py 7 $f 2 1 400 4 1; done
  echo "== E4 reine 1-Phantome"
  for f in normkurve kegel_plus zwei_kegel linie_plus2 moment4 zufall1; do python3 e4_phantom.py 5 $f 60 4; done
  for f in kegel_plus zwei_kegel linie_plus2 linie_plus3 moment4 zufall1 zufall2; do python3 e4_phantom.py 7 $f 120 4; done
  python3 e4_phantom.py 7 normkurve 900 4
  echo "== E6 A3-Modell der Normkurve"
  for p in 7 11 13; do python3 e6_a3.py $p normkurve phantom 1 1 120 4; done
  for p in 7 11; do python3 e6_a3.py $p normkurve exakt_nichteben 0 1 120 4; done
  for s in 1 2; do python3 e6_a3.py 11 normkurve schicht 2 $s 120 4; done
  echo "== E7 reine Phantome der Normkurve in linearen Hyperebenen"
  python3 e7_phantom_hyperebene.py 7 60
  python3 e7_phantom_hyperebene.py 11 120
fi
