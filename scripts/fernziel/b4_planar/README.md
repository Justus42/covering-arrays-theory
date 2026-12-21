# B4: alle 4-MOLS(9) mit planarem Quadrat

Bericht: [`docs/fernziel/B4_PLANAR_OPUS.md`](../../../docs/fernziel/B4_PLANAR_OPUS.md).

| Datei | Inhalt |
|---|---|
| `prep.py` | 11 planare Quadrate (aus `../mds_q9_t7/nets.py`), Erzeuger von `G(P)` (dreadnaut), 96 Vertreter aus `data/mds_q9` -> `input/` |
| `b4.c` | Transversalen, Partner, Tripel; Modi `sym`, `sym2`, `nosym`, `reps`; Traces-Kanonform, Zertifikate |
| `summary.py` | Tabelle und Querkontrollen aus `logs/` |
| `verify_certs.py` | unabhaengige Pruefung der Zertifikate (Standardbibliothek, ohne nauty) |
| `mass.py` | Massenformel fuer die Tripelzahlen aus den 96 Vertretern |
| `run_all.sh`, `output.txt` | Gesamtlauf (12 min, 1 Thread) und sein Protokoll |
| `certs/P<i>.txt.xz` | Zertifikate: je Zeile `A B C id pi sig` |
| `logs/` | Einzelprotokolle je P und Modus |
| `SHA256SUMS` | Pruefsummen aller Dateien ausser `output.txt` und `logs/` (Zeitangaben) |
