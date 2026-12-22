# K7.1 schlank (Streifenroute) – Programme

Bericht: [`docs/fernziel/LEAN_MDS_Q9_K71_SCHLANK_OPUS.md`](../../../docs/fernziel/LEAN_MDS_Q9_K71_SCHLANK_OPUS.md).

| Datei | Zweck |
|---|---|
| `run_all.sh` | alle Rechnungen; Ausgabe in `output.txt` |
| `glue_check.py` | Verklebung nach Dot §3 (Tripeldeckung, Familien, Zerlegung), MDS-Test der Codes, explizite Äquivalenz zu `n07k3-01` (Linearisierung, Projektivität mit Frobenius, Skalierung, Wort-für-Wort-Vergleich) |
| `strip_tmpl.c` | Zweitprogramm zu Dots `stripe.cpp`: Vorlagensuche (54 Markierungen × 120 Spaltenfolgen × σ), Duplikate entfernt |
| `compare_strips.py` | Mengenvergleich der Streifen aus `stripe.cpp` und `strip_tmpl.c` |
| `strip_dlx.c` | typfreier Streifentest: exakte Überdeckung der 720 Paare durch zulässige Außenwörter (DLX); optional Zerlegung in 8 Parallelklassen; `--drop d` = Teilstreifen ohne Spalte `d` (Messung, verworfen) |
| `strip_joint.c` | gemeinsame Überdeckung Wörter × Labels (Messung, verworfen) |
| `best_strip.py` | bester Streifen `S(i, 0)` je Spezies (Knotenzahl, mit Grenze = bisher bester Wert) |
| `bilanz.py` | Knoten und Kernelstunden je Weg (K7.1 mit Symmetrie, Streifen) aus `mds_q9_t7/output.txt` und den Streifenläufen |
| `strip_lp.py`, `strip_lp_depth.py` | LP-Relaxation des Streifens an der Wurzel bzw. ab Tiefe `d` (scipy/HiGHS) |
| `kmeas/mk_strip_seg.py` | Lean-Segmente `ecTo … = true := by decide +kernel` für den Streifenbaum (Checker aus `../lean_mds_q9_stufe5a/kmeas/KDefs.lean`) |
| `results/best_a0.tsv` | Ergebnis von `best_strip.py` (Spalten: Spezies, bester Streifen, Knoten dort, Knoten an `(0,0)`, Zahl der Markierungen) |

Abhängigkeiten: gcc/g++, Python 3 mit numpy, scipy (HiGHS); für Abschnitt 7 Lean 4.35.0 (`LEAN=<…/bin>`).
Benutzt unverändert `scripts/fernziel/streifen_q9_dot/{stripe.cpp,data.py}` und `data/mds_q9`.

```bash
./run_all.sh > output.txt 2>&1
sha256sum -c SHA256SUMS
```
