# KORANG4-Q4-EXAKT: Rekordfrage bei `q = 4` (`docs/fernziel/messung/KORANG4_Q4_EXAKT.md`)

> **Befund: Gate 0 nicht bestanden, Stopp. Kein Kandidat gerechnet.**
> - Punkt 2 scheitert. CP-SAT (4 Worker, nur `x_0 = 1`) beweist für FA bei `q = 4` nicht, dass `Σ x ≤ 19` unzulässig ist. Nach 868 s ist der Status UNKNOWN, bei 51,9 Mio. Konflikten und 262 Mio. Zweigen.
> - Nach dem Auftrag ist der Löser damit für diese Größe zu schwach.
> - Punkt 1 (`q = 3`: FB1 optimal 11, FA optimal 12) und Punkt 3 (das 22er-`W` von FA ist zulässig) sind bestanden.
> - Kein Treffer, kein Array erzeugt, nichts eingereicht.

- **Datum / Phase:** 09.12.2026, R3/R4, Korang-Leiter (`TQ-KORANG`). Auftrag: [`AUFTRAG_KORANG4_Q4_EXAKT.md`](../auftraege/AUFTRAG_KORANG4_Q4_EXAKT.md). Ausführung: Claude Code (Cloud), eine Sitzung, Branch `claude/korang4-q4-exakt`, Basis `main @ 584134a`.
- **Lauf-ID:** `KORANG4-Q4-EXAKT`. **Zielzelle:** `CA(16·#W; 4, 6, 4)`, Frage `#W ≤ 20` (`N ≤ 320`, Tabelle 328, ca-tools @ `e788002`).
- **Modus / Algorithmus:**
  - Modell wie in [`KORANG4_SUCHE.md`](KORANG4_SUCHE.md): `x_v ∈ {0,1}`, `v ∈ F_4^4`; je verschiedenem `U` und Nebenklasse eine Klausel `∨_{v ∈ F} x_v`; `x_0 = 1`.
  - Neu: [`korang4_q4_exakt.py`](../../../scripts/fernziel/messung/korang4_q4_exakt.py). Es verwendet Modell, Körper und Kandidaten aus `korang4_suche.py` und `korang4_gf.py` sowie Programm B (`korang4_pruef.py`), alle unverändert.
  - Löser: OR-Tools CP-SAT, Entscheidungsfrage mit `Σ x ≤ K`.
- **Version:** OR-Tools **9.15.6755**; Python 3.13.18.
- **Parameter / Seed:**
  - `num_workers = 4` in einem Prozess, `random_seed = 0`, sonst Voreinstellungen.
  - Zeitgrenze G0.2: 868 s (Rest der 15 min nach G0.1).
  - G0.2 ohne FA-Schnitt und ohne K4′-Schnitt, wie verlangt.
- **Symmetrie:**
  - Nur `x_0 = 1`. Den Stabilisator von `Λ` in `GL(4,4)` habe ich berechnet (Tabelle unten), aber nicht im Modell genutzt. Eine Lex-Leader-Bedingung ist nicht eingebaut; CP-SAT arbeitet mit seiner Voreinstellung zur Symmetrie.
  - Rechenweg: `g` ist durch die Bilder einer Basis aus Spaltenpunkten bestimmt. Für jede geordnete Wahl von 4 unabhängigen Spaltenpunkten als Bild und alle Skalare aus `F_4^*` wird geprüft, ob `g` die Menge der projektiven Spaltenpunkte erhält.
  - Bei FA ist die berechnete Ordnung 648. Das stimmt mit der Rechnung von Hand überein: `|B(2,4)|·|Mon(2,4)| = 36·18`.
- **Hardware:** Intel Xeon @ 2,10 GHz, 4 Kerne, 15 GiB. Höchstens 1 Rechenprozess mit 4 Workern; die Stabilisator-Rechnung lief vorher allein.
- **Zeit:** Stabilisatoren 18 s, Gate 0 870 s (18:29:59–18:44:30 UTC). Gesamte Rechnung etwa 15 min Wandzeit, Budget 4 h. `moves/sec` entfällt.
- **Bestwert:** entfällt (kein Kandidat gerechnet).
- **Belegart:** Gate 0 nicht bestanden, Stopp nach Auftrag. Ursache: CP-SAT erbringt den bekannten Unzulässigkeitsbeweis `#W ≥ 20` (Satz FA, B in THEOREMS) für FA in 15 min nicht.

## Gate 0

Ausgabe: [`q4ex_gate0.txt`](../../../scripts/fernziel/messung/out/korang4_q4ex/q4ex_gate0.txt), Details [`q4ex_gate0.json`](../../../scripts/fernziel/messung/out/korang4_q4ex/q4ex_gate0.json). **Ergebnis: GATE0 FAILED** (4 Prüfungen, 1 Fehler).

| Prüfung | Vorhersage | Messung | |
|---|---|---|---|
| G0.1 `q = 3`, FB1, minimieren | optimal 11 | OPTIMAL, 11; Kriterium A und B erfüllt; 0,8 s | OK |
| G0.1 `q = 3`, FA, minimieren | optimal 12 | OPTIMAL, 12; Kriterium A und B erfüllt; 0,8 s | OK |
| G0.2 `q = 4`, FA, `Σ x ≤ 19`, ohne FA-Schnitt | INFEASIBLE in ≤ 15 min | **UNKNOWN** nach 868,3 s (51 883 077 Konflikte, 262 321 713 Zweige) | **FAIL** |
| G0.3 `q = 4`, FA, 22er-`W` aus [`korang4_ilp_2.csv`](korang4_ilp_2.csv) | zulässig (Programm B) | zulässig, `#W = 22` | OK |

Zusätzlich, außerhalb von Gate 0: Auch das 22er-`W` von BAU4 (Anhang B in [`R3_TQ_KORANG4_BAU_CHATGPT.md`](../R3_TQ_KORANG4_BAU_CHATGPT.md)) ist zulässig, nach Programm A und B. Dabei ist `F_4` wie bei uns `F_2[x]/(x²+x+1)` mit gleicher Kodierung.

## Kandidaten

Alle 25 Kandidaten sind wegen des Stopps nicht gerechnet. Die Stabilisatorordnungen sind gerechnet (mit Skalarmatrizen, also durch 3 teilbar). CSV: [`korang4_q4_exakt.csv`](korang4_q4_exakt.csv), Rohdaten [`q4ex_stab.json`](../../../scripts/fernziel/messung/out/korang4_q4ex/q4ex_stab.json).

| Kandidat | `L` | Stabilisatorordnung | Ergebnis |
|---|---:|---:|---|
| FA | 10 | 648 | nicht gerechnet |
| FB1 | 13 | 54 | nicht gerechnet |
| FB2_3_3 | 11 | 648 | nicht gerechnet |
| FC | 15 | 72 | nicht gerechnet |
| BAU4 | 15 | 144 | nicht gerechnet |
| FD00, FD05, FD09, FD11, FD19 | 15 | 24 | nicht gerechnet |
| FD03, FD07, FD18 | 13 | 36 | nicht gerechnet |
| FD02, FD04, FD08, FD10, FD12, FD14, FD15, FD17 | 13 | 54 | nicht gerechnet |
| FD01, FD16 | 11 | 72 | nicht gerechnet |
| FD13 | 15 | 72 | nicht gerechnet |
| FD06 | 15 | 144 | nicht gerechnet |

- Gemessen wurde je Kandidat die Zahl der Matrizen in `GL(4,4)`, die die Menge der projektiven Spaltenpunkte erhalten.
- Die Werte für FA und FB2 (je 648) stimmen mit der Rechnung von Hand überein. FB2: Der Stabilisator einer 3-Menge in `GL(2,4)` hat Ordnung 18, dazu kommt der Tausch der Geraden: `18·18·2`.

## Reproduktion

```bash
pip install ortools==9.15.6755 scipy==1.18.1
cd scripts/fernziel/messung
python3 korang4_q4_exakt.py stab out/korang4_q4ex
python3 korang4_q4_exakt.py gate0 out/korang4_q4ex 4
```

- Prüfsummen: [`out/KORANG4_Q4EX_SHA256SUMS`](../../../scripts/fernziel/messung/out/KORANG4_Q4EX_SHA256SUMS).
- CP-SAT mit 4 Workern und Zeitgrenze ist nicht deterministisch.

## Abweichungen

- **Stopp nach Gate 0:** Der Ablauf je Kandidat, die HiGHS-Bestätigungen und die Treffer-Prüfung entfallen. Der Lauf-Teil des Skripts (`lauf`) ist nicht ausgeführt.
- **Symmetrie:** Der Stabilisator ist berechnet, aber nicht genutzt; Gate 0 lief ohne Lex-Leader.
- **Budget:** etwa 15 min Wandzeit von 4 h, höchstens 1 Prozess mit 4 Workern.
- **ca-tools-Wert** für `CA(N; 4, 6, 4)`: nicht neu abgerufen, da kein Treffer. Stand laut Auftrag 328 (@ `e788002`).
- **`verifiers/`:** `sha256sum -c` 3/3 OK, `git diff main -- verifiers/` leer, `test_verifiers.py` 23/23.
