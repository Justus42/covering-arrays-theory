# Messgerüst Lean MDS `q = 9`, Stufe 5a (`t = 7`)

Bericht: [`docs/fernziel/LEAN_MDS_Q9_STUFE5A_OPUS.md`](../../../docs/fernziel/LEAN_MDS_Q9_STUFE5A_OPUS.md).

Kernelmessungen **ohne Mathlib**. Der Host des Mathlib-Caches war in der Messumgebung gesperrt, und Mathlib aus dem Quelltext zu bauen hätte Stunden gekostet. `kmeas/KDefs.lean` enthält die Checker-Definitionen von `combinatorics-lean/mds-q9`, Wort für Wort übernommen (`dgt9`, `slotW`, `rbBits`, `ECRec`, `ecChild`, `ecNode`, `ecTo`, `colMask`, `patMask`, `patOf`, `confMask`, `patOk`, `noHitM`, `dfsS`, `doneS`, `branch3`), dazu `notation "ℕ" => Nat`. Geprüft wird jeweils `… = true := by decide +kernel`, wie in den erzeugten Modulen von mds-q9. Die Daten sind dieselben wie dort: Klassen aus `data/mds_q9`, Suche nach der Regel von `export.ec_np_rec`.

Eichung gegen mds-q9: `mk_calib.py` übernimmt ein K6.2-Segment wörtlich aus `MdsQ9/Cert/K62/U1.lean` und `U1s0.lean` (Pfad über `CL_MDS_Q9`). Den Faktor zu den Stufe-4b-Werten (mit Mathlib) nennt der Bericht in §1.

## Dateien

| Datei | Inhalt |
|---|---|
| `count_nodes.py` | Kandidaten und Knoten der Suche `dfsS` (Zählweise von `sim_dfs16`) für `n09k4-01 … 03` und `n09k5-01 … 03` |
| `k7chain.py` | K7.2/K7.3: Kandidaten, Vereinigungs- und Schichtbäume (`ec_np_rec`), Ketten- und Segmentstatistik; `results/k72.jsonl`, `results/k73.jsonl` |
| `kmeas/KDefs.lean`, `lakefile.toml`, `lean-toolchain` | Lean-Projekt ohne Mathlib (Lean 4.35.0) |
| `kmeas/mk_tables.py` | Tabellenmodul des Zählschritts (`rows`, `TOP`, `S0`) für eine `(9, 9⁵, 5)`-Klasse |
| `kmeas/mk_branch.py` | Ast-Sätze `branch3` (3 Ziffern) bzw. mit 4 Ziffern, die das Tabellenmodul importieren |
| `kmeas/mk_seg.py` | `ecTo`-Segmente eines echten Suchbaums (K7.1: `t = 2`, K7.2: `t = 3`, K7.3: `t = 4`), Masken wie in mds-q9 |
| `kmeas/mk_segp.py` | dieselben Segmente mit gepackten Konfliktzählern (Ecke `v` ↔ Bit `4v + 3`, Konflikt über 4-Bit-Felder) |
| `kmeas/mk_calib.py`, `extract.py` | Eichsegment aus K6.2 |
| `kmeas/meas.sh` | Wanduhr und Spitzen-RSS (`VmHWM`) eines `lake env lean`-Laufs |
| `results/messungen.txt` | Rohwerte (Profiler `type checking`, RSS) aller Messungen des Berichts |

## Reproduktion

```bash
cd scripts/fernziel/lean_mds_q9_stufe5a
python3 count_nodes.py                       # Schritt 1, rund 1,5 min
python3 k7chain.py 2 > results/k72.jsonl     # K7.2, rund 1 min
python3 k7chain.py 3 > results/k73.jsonl     # K7.3, rund 35 min
cd kmeas && mkdir -p Meas
python3 mk_seg.py n06k2-02 E62 300 4 4 0 2   # K7.1, EWmax5:6/-2, 4 Segmente ab der Wurzel
lake build Meas.E62D && ./meas.sh Meas/E62S0.lean && grep "type checking" Meas/E62S0.lean.log
```

Argumente von `mk_seg.py`/`mk_segp.py`: Klasse, Präfix, Segmentlänge, Segmentzahl, Segmente je Modul, übersprungene Records, `t`. `mk_branch.py`: Klasse, `s`, Tabellenmodul, Ausgabedatei, Äste (`v,w,x` oder `v,w,x,y`, getrennt durch `;`). Die erzeugten `.lean`-Dateien (bis 15 MB) sind nicht eingecheckt.

Zählschritt (`t = 7`), Beispiel mit 27 Ast-Sätzen nach vier Ziffern:

```bash
cd scripts/fernziel/lean_mds_q9_stufe5a/kmeas && mkdir -p Meas
python3 mk_tables.py n09k5-01 5 C7R && lake build Meas.C7R      # rund 4 min
python3 mk_branch.py n09k5-01 5 C7R Meas/B27.lean "$(python3 -c "print(';'.join(f'0,1,{x},{y}' for x in range(3) for y in range(9)))")"
./meas.sh Meas/B27.lean && grep "type checking" Meas/B27.lean.log
```
