# Kernstruktur — unabhängige Gegenlese

`PYTHONSAFEPATH=1 sh run.sh` (POSIX, Python 3, Standardbibliothek). Die drei
Referenzen werden byteweise verglichen. Alle Rechnungen exakt; keine externe
Solver-Bibliothek. `check.py` enthält die expliziten Prüffälle für falsche
Verallgemeinerungen bei p=7 und B2; `cliques.py` reproduziert die polaren
Cliquenmaxima bis p=19; `families.py` berechnet sämtliche R-Werte der
strukturierten Familien. Die Herleitungen stehen im begleitenden Markdown-
Bericht. Keine Repository-Änderung. `SOURCES.gitblob` gibt die gelesenen
Opus-Skriptversionen an, nicht Kopien. `run.log` belegt den vollständigen Lauf.
