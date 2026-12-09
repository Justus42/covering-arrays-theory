# KORANG4-SUCHE: kleinstes `δ₄` periodischer Mengen vom Korang 4 (`docs/fernziel/messung/KORANG4_SUCHE.md`)

> **Befund: Gate 0 nicht bestanden, die Suche ist nicht gestartet (Abbruchregel).**
> - Der Punkt „Das ILP auf F0 liefert einen Wert ≤ 34“ scheitert.
> - HiGHS findet in 15 min `|W| = 35` (`δ₄ = 10`, `N = 4375`). Die untere Schranke des Lösers ist 28. Status: Zeitgrenze, Gap.
> - Das Modell selbst ist richtig: Das bekannte `W` mit 34 Punkten ist im ILP von F0 zulässig (alle 300 Nebenklassen-Bedingungen ≥ 1, `x_0 = 1`).
> - Alle übrigen 41 Prüfungen von Gate 0 sind bestanden.
> - Kein Rekordtreffer, kein Array erzeugt.

- **Datum / Phase:** 09.12.2026, R3/R4 (`t = q`, `k = q + 2`), Korang-Leiter nach Satz K4 ([Abnahme](../R3_TQ_SPEKTRAL_KORANG_ABNAHME_CLAUDE.md)). Auftrag: [`AUFTRAG_KORANG4_SUCHE.md`](../AUFTRAG_KORANG4_SUCHE.md). Ausführung: Claude Code (Cloud), eine Sitzung, Branch `claude/korang4-suche-run-elouqs`, Basis `main @ 4a06d65`.
- **Lauf-ID:** `KORANG4-SUCHE`. **Zielzellen:** `CA(q^{q−2}·|W|; q, q+2, q)` für `q = 3, 4, 5, 7, 8, 9`. Gerechnet wurde nur Gate 0, mit `q = 3` und `q = 5` (F0).
- **Modus / Algorithmus:**
  - 0/1-ILP: eine Variable `x_w` je `w ∈ F_q^4`; je verschiedenem `U = ⟨λ_i, λ_j⟩` und je Nebenklasse `c + U` die Bedingung `Σ_{w ∈ c+U} x_w ≥ 1`; dazu `x_0 = 1`; minimiert wird `Σ x_w`.
  - Löser: `scipy.optimize.milp` (HiGHS) mit `mip_rel_gap = 0` und `time_limit = 900 s`, sonst Voreinstellungen.
  - **Versionen:** scipy **1.18.1** (HiGHS 1.12.0, aus scipy gebündelt), numpy 2.5.3, Python 3.13.18. scipy ist für diesen Lauf freigegeben; der übrige Code nutzt nur die Standardbibliothek.
- **Seeds:** G0a: `Λ` aus `random.Random(900 + i)` (`i = 0, …, 19`), zufällige `W` aus `random.Random(30303)`. Die FD-Seeds `1000·q + i` sind vorbereitet, aber nicht gerechnet.
- **Hardware:** Intel Xeon @ 2,10 GHz, 4 Kerne (genutzt 1), 15 GiB.
- **Zeit:**
  - Gate 0 gesamt 15 min 15 s Wandzeit (13:35:10–13:50:25 UTC). Davon G0a mit 10 ILPs (`q = 3`, je ≤ 60 s) 14 s und das ILP F0 900,0 s Wand- bzw. 906,9 s CPU-Zeit.
  - Suche: 0 s (nicht gestartet).
  - Ein Durchgang. HiGHS mit Zeitgrenze ist nicht deterministisch; das F0-ILP lief einmal.
  - `moves/sec` entfällt.
- **Bestwert:** F0, `|W| = 35`, `δ₄ = 10`, `N = 4375`, untere Schranke 28 (`δ₄ ≥ 3`).
- **Belegart:** Gate 0 nicht bestanden, Suche nicht gestartet. Ursache: Der Löser erreicht das bekannte zulässige `|W| = 34` in der Zeitgrenze nicht; das Modell ist nachweislich richtig (siehe Befund).

## Code

Unter `scripts/fernziel/messung/`:

| Datei | Inhalt |
|---|---|
| [`korang4_gf.py`](../../../scripts/fernziel/messung/korang4_gf.py) | Programm A, Körper und Vektoren: Tabellen für `F_q`; Selbstprüfung assoziativ, distributiv, kommutativ, Inverse |
| [`korang4_suche.py`](../../../scripts/fernziel/messung/korang4_suche.py) | Programm A, Rest: Kandidaten, Kriterium über Nebenklassen, ILP, Ausrollen `Λ^{-1}(W)`, direkte Abdeckungsprüfung, Gate 0 |
| [`korang4_pruef.py`](../../../scripts/fernziel/messung/korang4_pruef.py) | Programm B, getrennt geschrieben: Arithmetik ohne Tabellen (jedes Produkt als Polynomprodukt modulo `f`); Kriterium über Annullatoren `a, b` von `U` und Bild `w ↦ (a·w, b·w)` |
| [`korang4_diagnose.py`](../../../scripts/fernziel/messung/korang4_diagnose.py) | Befund: Zulässigkeit des bekannten `W` im ILP-Modell, ohne zu lösen |
| [`korang4_lauf.py`](../../../scripts/fernziel/messung/korang4_lauf.py) | Suchlauf (4 ILPs parallel, Rekord- und K4-Abbruch). **Nicht ausgeführt.** |
| [`korang4_bericht.py`](../../../scripts/fernziel/messung/korang4_bericht.py) | CSV und Tabelle aus den ILP-Ergebnissen |
| [`run_korang4.sh`](../../../scripts/fernziel/messung/run_korang4.sh) | Gesamtablauf |

**Körper** (Elemente `0, …, q−1`; bei `q = p^m` Koeffizienten `Σ c_i p^i` eines Polynoms vom Grad `< m`):
- `F_3`, `F_5`, `F_7`: `Z/q`.
- `F_4 = F_2[x]/(x² + x + 1)`, `F_8 = F_2[x]/(x³ + x + 1)`, `F_9 = F_3[x]/(x² + 1)`.

## Gate 0

Ausgabe: [`out/korang4/korang4_gate0.txt`](../../../scripts/fernziel/messung/out/korang4/korang4_gate0.txt). **Ergebnis: GATE0 FAILED** (42 Prüfungen, 1 Fehler).

| Prüfung | Vorhersage | Messung | |
|---|---|---|---|
| Körper `F_3, F_4, F_5, F_7, F_8, F_9`: assoziativ, distributiv, kommutativ, jedes `a ≠ 0` invertierbar | 0 Fehler | 0 Fehler je Körper | OK |
| Tabellen A gleich Arithmetik B, je Körper | gleich | gleich | OK |
| Negativkontrolle `F_2[x]/(x²+1)`, `F_3[x]/(x²+2)` (reduzibel) | Prüfung schlägt an | 1 bzw. 4 Fehler | OK |
| **G0a**: `q = 3`, 20 Paare `(Λ, W)`: Kriterium A, Kriterium B, direkte Prüfung von `Λ^{-1}(W)` als `CA(·; 3, 5, 3)` | alle drei gleich; beide Fälle vorhanden | 20/20 gleich; 6 abdeckend, 14 nicht; `|Λ^{-1}(W)| = 3·|W|` in allen 20 | OK |
| **G0b**: die 34 Punkte aus P4 erfüllen das Kriterium | ja (A und B) | A: 0 fehlende Nebenklassen; B: ja | OK |
| **G0b**: `Λ^{-1}(W)` gleich `CA_4250_5_7_5.txt` als Zeilenmenge | gleich | 4250 = 4250, Schnitt 4250 | OK |
| **G0b**: ILP auf F0 liefert Wert ≤ 34 | ≤ 34 | **35** (untere Schranke 28, Gap, 900 s) | **FAIL** |
| **G0c**: Satz K4, `q = 5`: `δ₄ = 9` zulässig, kleinstes zulässiges `δ₄` = 2, `δ₄ = 1` verletzt (Negativkontrolle) | so | so | OK |
| G0c: gefundene `δ₄` (G0a `q = 3`: 2 und 3; F0: 10) erfüllen K4 (`q = 3`: `δ₄ ≥ 1`; `q = 5`: `δ₄ ≥ 2`) | ja | ja | OK |

- G0a-Paare: `i ≡ 0 (mod 4)` ILP-Lösung (≤ 60 s), `i ≡ 1` dieselbe ohne ihren letzten Punkt, sonst zufälliges `W` mit `10 ≤ |W| ≤ 40`. Rohzahlen: [`korang4_gate0a.csv`](korang4_gate0a.csv).
- Die ILP-Lösungen in G0a haben `|W| = 11` oder 12, also `|Λ^{-1}(W)| = 33` oder 36. Ihr Status wurde in G0a nicht protokolliert; sie dienen dort nur als abdeckende Beispiele.

### Befund zum gescheiterten Punkt

Ausgaben: [`korang4_diagnose.txt`](../../../scripts/fernziel/messung/out/korang4/korang4_diagnose.txt), [`korang4_pruef_F0.txt`](../../../scripts/fernziel/messung/out/korang4/korang4_pruef_F0.txt), [`ilp/q5_F0.json`](../../../scripts/fernziel/messung/out/korang4/ilp/q5_F0.json).

| Größe | Wert |
|---|---|
| ILP F0: `L(Λ)`, Bedingungen, Variablen, Nichtnulleinträge | 12, 300, 625, 7 500 |
| bekanntes `W` (34 Punkte, P4) im Modell | zulässig: `x_0 = 1`, kleinste Zeilensumme 1, 0 verletzte Bedingungen |
| Überdeckungszahlen je Bedingung, bekanntes `W` | 1: 211, 2: 72, 3: 15, 4: 2 |
| ILP-Lösung | `|W| = 35`, `x_0 = 1`, Kriterium A und B erfüllt, K4 erfüllt |
| Überdeckungszahlen je Bedingung, ILP-Lösung | 1: 199, 2: 85, 3: 13, 4: 3 |
| HiGHS | Status 13 „Time limit reached“, bester Wert 35, duale Schranke → 28 |

- Gemessen wurde nur die Zulässigkeit des bekannten `W` und die Güte der ILP-Lösung.
- Daraus folgt: Das Modell ist richtig, der Löser hat den bekannten Wert 34 in 900 s nicht erreicht.
- Ob 34 für F0 minimal ist, ist offen (Schranke 28).

**Beste Lösung F0** (`|W| = 35`, Koordinaten `x_1x_2x_3x_4`): `0000 4100 3200 2110 1020 4220 4430 4340 3440 3101 0411 4021 3321 2231 1341 2102 4412 0122 3032 1232 0332 1142 2303 1403 4113 0023 3233 0243 4404 3014 1214 0314 2424 2134 2044`.

## Ergebnistabelle

Nur F0 ist gerechnet (in Gate 0). Rohzahlen: [`korang4_ilp.csv`](korang4_ilp.csv).

| `q` | Kandidat | `L(Λ)` | bester `|W|` | untere Schranke | Status | `δ₄` | `N` | K4: `δ₄ ≥` | Laufzeit |
|---:|---|---:|---:|---:|---|---:|---:|---:|---:|
| 5 | F0 | 12 | 35 | 28 | Gap (Zeitgrenze) | 10 | 4 375 | 2 | 900 s |

**Nicht gelaufen** (vorbereitet in [`korang4_kandidaten.json`](../../../scripts/fernziel/messung/out/korang4/korang4_kandidaten.json), mit `L(Λ)`):

| `q` | Kandidaten (`L`) |
|---:|---|
| 3 | FA (8), FB1 (10), FD00–FD19 (8 oder 10) |
| 4 | FA (10), FB1 (13), FB2 `3+3` (11), FC (15), FD00–FD19 (11–15) |
| 5 | FA (12), FB1 (16), FB2 `3+4` (14), FC (21), FD00–FD19 (16–21) |
| 7 | FA (16), FB1 (22), FB2 `3+6` (20), FB2 `4+5` (22), FC (36), FD00–FD04 (30–36) |
| 8 | FA (18), FC (45) |
| 9 | FA (20), FC (55) |

Je `q`: kleinstes gefundenes `δ₄` nur bei `q = 5`: `δ₄ = 10` (F0, Punktliste oben). Der bekannte Wert `δ₄ = 9` stammt aus P4, nicht aus diesem Lauf.

## Lesarten (für einen Folgelauf)

- **FB1:** `q − 1` Punkte `(1,t,0,0)`, `t ≠ 1`, dazu `e₃`, `e₄`, `(1,1,1,1)`.
- **FB2:** erste `a` bzw. `b` Punkte von `PG(1,q)` in der Reihenfolge `(1,0), (0,1), (1,1), (1,t), …` auf `⟨e₁,e₂⟩` bzw. `⟨e₃,e₄⟩`.
- **Nicht eigens angesetzt:** FB2 mit `a = 2` und FB „`q` Punkte plus zwei Punkte in allgemeiner Lage“. Beide sind FA.
  - Die Verbindungsgerade der zwei Punkte muss zu `ℓ` windschief sein, sonst hat `Λ` Rang 3.
  - Die Gruppe, die zwei windschiefe Geraden festhält, wirkt auf jeder 3-fach transitiv.
  - Das ist ein Argument, keine Rechnung.
- **FC:** Normkurve `(1,t,t²,t³)`, `(0,0,0,1)`, dazu `(0,1,0,0)`.
- **F0 und FA bei `q = 5`:** Die Geradenpunkte von F0 sind normiert `(1,3), (1,1), (1,2), (1,0), (0,1)`, also `PG(1,5)` ohne `(1,4)`. F0 hat damit dasselbe Muster wie FA (`L = 12` bei beiden). Gleichwertig unter `GL(4,5)` nach demselben Argument wie oben.

## Vergleichswerte (Rekordregel)

Quelle: `chrispbsmolen/ca-tools` @ `e788002d0b92ca36e9792ab21d0722150b58fbea` (08.12.2026), `table/ca_table.csv`, `table/ca_frame.csv`, `table/derived.csv`, abgerufen 09.12.2026, nur gelesen.

| Zelle | Tabelle | Schwelle laut Auftrag | Bemerkung |
|---|---|---|---|
| `CA(N; 4, 6, 4)` | **328** (`ca_frame.csv`, VERIFIED, aus `CA_5332_6_8_4.txt` abgeleitet; `derived.csv` `floor(1312/4)`); `ca_table.csv` 340 | `|W| ≤ 21` (`N ≤ 336`) | `N = 336` läge über 328. Unter der Tabelle erst ab `|W| ≤ 20` (`N = 320`). |
| `CA(N; 5, 7, 5)` | 4250 | `|W| ≤ 33` (`N ≤ 4125`) | unverändert |
| `CA(N; 7, 9, 7)` | unbekannt (keine Zeile mit `t = v = 7` in den drei Dateien) | – | – |

## Reproduktion

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/chrispbsmolen/ca-tools && git -C ca-tools sparse-checkout set table/arrays
git -C ca-tools fetch --depth 1 origin 0030f9bd97c2692e8de8254beb92e18f6b20a644 && git -C ca-tools checkout 0030f9bd97c2692e8de8254beb92e18f6b20a644
pip install scipy==1.18.1
CA_TOOLS=$PWD/ca-tools scripts/fernziel/messung/run_korang4.sh
```

- `CA_4250_5_7_5.txt` hat SHA-256 `0fb696c8…505ec` (wie `SPEKTRAL_MESSUNG.md`).
- Prüfsummen der Ausgaben und Skripte: [`out/KORANG4_SHA256SUMS`](../../../scripts/fernziel/messung/out/KORANG4_SHA256SUMS).
- Der F0-Wert kann bei einem neuen Lauf abweichen (Zeitgrenze, nicht deterministisch).

## Abweichungen

- **Suche nicht gestartet** (Abbruchregel, Gate 0 G0b ILP). Damit fehlen alle Zeilen außer F0, die Kandidaten FA–FD und die Rekord-, `q = 7`- und `q = 8, 9`-Prüfungen.
- **Rekordschwelle `q = 4`:** Die Tabelle steht inzwischen bei 328, nicht 340 (siehe oben). Die Schwelle des Auftrags (`|W| ≤ 21`) läge darüber. Nicht angewandt, da keine Suche.
- **Budget:** Gate 0 15 min 15 s, Suche 0, Reproduktion 0 (kein Array).
- **`verifiers/`:** `sha256sum -c verifiers/SHA256SUMS` 3/3 OK, `git diff main -- verifiers/` leer, `test_verifiers.py` 23/23 (Binary lokal in `verifiers/` kompiliert, von `.gitignore` erfasst, danach gelöscht).
- `korang4_lauf.py` liegt im Repo, ist aber nicht ausgeführt.
