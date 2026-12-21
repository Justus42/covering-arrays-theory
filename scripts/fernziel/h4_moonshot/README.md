# H4-Moonshot: Rechnungen

Bericht: [`docs/fernziel/H4_MOONSHOT_FABLE.md`](../../../docs/fernziel/H4_MOONSHOT_FABLE.md).

| Datei | Inhalt |
|---|---|
| `tripel.py` | Rechnung 1: Drei-Punkt-Relaxation für MDS-Codes `(n, q^k, n−k+1)_q` mit allen Design-Gleichungen, exakt über `ℚ` (Blockzerlegung der Terwilliger-Algebra, exakter PSD-Test, exakter Simplex für Farkas-Belege). `selftest`, `cell q n k [--punkt]`, `table`. |
| `paar.py` | Rechnung 2: Design-Gleichungen und Ganzzahligkeit je Codewortpaar. `paar.py q n k`. |
| `loch.py` | Rechnung 3: Paarstatistik um ein einzelnes tiefes Loch einer Schicht `(n, q^k, n−k+1)_q`. `selftest`, `cell q n k`, `table`. |
| `planar.py` | Rechnung 4: `|Aut|`, planare Quadrate und Paare aus Ebenen für die 96 Spezies von 4-MOLS(9). Braucht `dreadnaut` (nauty 2.8.8) und `../mds_q9_t7/` (Programme und EW-Daten). |
| `run_all.sh` | Rechnungen 1–3; `./run_all.sh > output.txt 2>/dev/null` |
| `output.txt`, `planar_output.txt` | Ausgaben der maßgeblichen Läufe |

Pakete: `numpy`, `scipy` (HiGHS), `python-flint`. Gleitkomma dient nur als Vorschlag (Zentrum des Polytops, MILP-Punkt); die Urteile „zulässig“ und „unzulässig“ sind in rationaler Arithmetik nachgerechnet.

```bash
sha256sum -c SHA256SUMS
./run_all.sh 2>/dev/null | diff - output.txt
python3 planar.py | diff - planar_output.txt
```
