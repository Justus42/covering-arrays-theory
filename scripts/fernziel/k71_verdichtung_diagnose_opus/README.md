# Messgerüst Diagnose-Sprint „K7.1 verdichten“

Bericht: [`docs/fernziel/K71_VERDICHTUNG_DIAGNOSE_OPUS.md`](../../../docs/fernziel/K71_VERDICHTUNG_DIAGNOSE_OPUS.md).

Lean-Messungen **ohne Mathlib** (Lean 4.35.0, wie Stufe 5a und K71_SCHLANK). con-ron aus `lean-4.37.0-rc2-linux`,
NanoDa (`nanoda_bin`), `leanexport`, `leanchecker` aus `lean-4.35.0-linux` (GitHub-Releases); `run_all.sh` prüft die
SHA-256 gegen Palomars `tool_digests` (Preflight-Berichte in `scripts/fernziel/palomar_preflight_mds_q9/reports/`).
Python braucht numpy; Messung 3 braucht nauty (`dreadnaut`) wie `mds_q9_t7/sym.py`.

| Datei | Inhalt |
|---|---|
| `run_all.sh` | alle Messungen und die Hochrechnung; `env.sh` setzt `WORK`, `TC`, `TC437` |
| `ref_filter.py`, `referenz.txt` | Referenz ohne Zeiten (Annahme, Knoten, Nullungen, Zeugenprüfung, Prüfsummen) |
| `output.txt` | Ausgabe des Laufs dieses Berichts (mit Zeiten) |
| `gen_natbench.py`, `m1_natbench.sh` | Messung 1: Kette `(a, b) ↦ (b, (a &&& K1) ||| (b &&& K2))` auf 64 bis 10⁶ Bit; Lean-Kernel (Profiler), con-ron (`--jobs=1`), NanoDa (`nat_extension`), `leanchecker --from-export`, je Satz ein eigener Export |
| `KSlim.lean`, `mk_segz.py` | Messung 2: schlanker Checker `KZ.ecZ` (ein Nat je Zustand, Muster- und Wortcodes, Scheiben-Konstanten, Zulässigkeitstabelle `ADM`) und sein Segmenterzeuger (gleiche Suche und Records wie `lean_mds_q9_stufe5a/kmeas/mk_segp.py`) |
| `m2_checker.sh` | Messung 2: dasselbe Segment (`n06k2-21`, 4 000 Records) ungepackt (`mk_seg.py`), gepackt (`mk_segp.py`), schlank; Kernel, Export, Replay, Basisexport |
| `prep_species.py` | Messung 3: Kandidaten, Muster-IDs, Zulässigkeit und volle Elementliste von `Aut(X)` (nauty-Erzeuger, Abschluss, jedes Element gegen `X` geprüft) |
| `ofix.c` | Messung 3: K7.1-Suche (Regel wie `export.ec_np`) mit Orbital-Fixing bis Tiefe `D`; Musterwahl `dyn` (Zähler nach Nullung) oder `stable` (Zähler ohne Nullung); Zeugenprotokoll |
| `verify_witness.py` | prüft jedes Zeugnis unabhängig: `g ∈ Aut(X)`, `g` fixiert die gewählten Wörter, `g(c) = v` |
| `m3_orbital.sh` | Messung 3: 6 Spezies × `D = 0…5` × 2 Musterwahlen, mit Zeugenprüfung |
| `m3_sweep.sh`, `sweep_table.py` | Messung 3b: `D = 1` für alle 95 Spezies ohne `n06k2-01`; Tabelle gegen die heutigen Knoten (dlx3 und Checker-Zählweise mit Wurzel-Symmetrie `today`) |
| `hochrechnung.py` | Messung 4: Kosten je Operation und je Knoten, Knotensummen, Palomar-Rechnung |
| `timed.py` | Wandzeit, CPU, maxrss der Kindprozesse |

Reproduktion (4 Threads, 15 GiB; rund 2,5 h ohne vorhandene Ergebnisse in `$WORK`):

```bash
cd scripts/fernziel/k71_verdichtung_diagnose_opus
WORK=/pfad TC=/pfad/lean-4.35.0-linux/bin TC437=/pfad/lean-4.37.0-rc2-linux/bin ./run_all.sh > output.txt 2>&1
python3 ref_filter.py output.txt | diff - referenz.txt && sha256sum -c SHA256SUMS
```

Die erzeugten Lean-Dateien (bis 6 MB), Exporte und Zeugenprotokolle liegen nur in `$WORK`.
