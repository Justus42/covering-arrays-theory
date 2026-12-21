#!/usr/bin/env bash
# Erzeugung des Datensatzes (nicht Teil der Prüfung). Braucht gcc, nauty/Traces (dreadnaut), Python 3 mit sympy, numpy.
# Dauer etwa 10 min. Nutzt scripts/fernziel/q9_tabelle_ca (unverändert) und deren work/-Verzeichnis.
set -euo pipefail
here="$(cd "$(dirname "$0")/.." && pwd)"
tab="$here/../../scripts/fernziel/q9_tabelle_ca"
cd "$tab"; rm -rf work; ./setup_work.sh; cd work; export PYTHONPATH="$PWD"
python3 gen_classes.py > gen.log      # 215 Klassenvertreter (classes.json)
python3 table.py > table.log          # |Aut|, linear, additiv, Verkürzungen (table.json)
python3 "$here/build/build_dataset.py" . "$here"   # Vertreter umkodieren, Wortlisten schreiben (meta_raw.json)
python3 "$here/build/finish_meta.py" "$here"       # Invarianten, Zertifikate, classes.json, classes.csv
