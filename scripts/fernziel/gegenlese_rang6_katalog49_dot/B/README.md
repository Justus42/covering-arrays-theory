# Unabhängige Stichprobe Teil B: Katalog49

Eingang: die 48 Graphmatrizen aus Royle-ID 697, Datei
`scripts/fernziel/katalog_spreizungen_49_dot/catalogue49.txt`, Zeile 697
(nach ID, nicht Zeilennummer). Markierung (0,1) = unendlich und Graph Null,
Klasse 0. Die Datei enthält die Einträge in derselben Reihenfolge.
Katalogblob: `6e9988ff5098eb8e47790d572e5f1650d33cea91b1accc6f86e3c3fd39215168` (SHA-256 laut Manifest).
Die Spalten sind a,b,c,d, die Matrizenkodierung ist 7^3 a + 7^2 b + 7 c + d.

`sh run.sh` (POSIX, C++17). Kein Internet; keine Fremdquellen oder Symmetriereduktion.
Die Referenzen goal41 und goal10 werden exakt verglichen.
Der erste Lauf von Ziel 41 dauerte 16,5 s auf einem Kern; die positive Kontrolle
Ziel 10 prüft den Zeugen zusätzlich über alle 6×6-Ränge direkt.

`ref/original_compare.txt` protokolliert separat die tatsächliche Wiederholung
der Originalprogramme `ziel41.c` und `z41f.c` (SYM=0, dann SYM=1),
jeweils Klasse 0, Marke (0,1), Ziel 41 mit derselben Katalogzeile.
Dieser Vergleich ist kein Teil des eigenständigen run.sh. Referenzprogramme
sind unter scripts/fernziel/staerke5_dd_maximum_p7 und
scripts/fernziel/staerke5_katalog49 im Repo verfügbar.
