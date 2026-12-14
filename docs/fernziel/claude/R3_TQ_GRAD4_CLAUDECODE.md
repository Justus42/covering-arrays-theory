# Grad-4-Relaxation in der vollen Lage `A_q`

- **Datum:** 14.12.2026
- **Auftrag:** [`AUFTRAG_CLAUDECODE_GRAD4.md`](../auftraege/AUFTRAG_CLAUDECODE_GRAD4.md)
- **Bearbeitung:** Claude Code (Cloud-Sitzung), Branch `claude/grad4`
- **Status:**
  - Eigene Rechnung mit eigenem Code; keine Bridge-Anfrage.
  - Die untere Schranke `q = 4` ist exakt rational zertifiziert, alles andere ist Messung.
  - Nicht gegengelesen.
- **Lesebasis:**
  - [Pseudolösungen](R3_TQ_PSEUDOLOESUNGEN_CLAUDECODE.md),
  - [Gegenlese](../R3_TQ_GEGENLESE_PSEUDO_CHATGPT.md) §§1–2,
  - [Abnahme Z-T](../R3_TQ_ZT_ABNAHME_CLAUDE.md), Nachträge 19–20.

## Ergebnis

Bezeichnungen wie in den Pseudolösungen:
- `H = {x ∈ F_q^{q+1} : Σx = 0}`, `n = q^q`, `A = q^{q−1}`;
- `W ⊂ H` trifft jede `D`-Gerade, `δ = |W| − A`.

`δ` ist für echte `W` ganz. Spalte „Grad 4“: kleinstes ganzes `δ`, das das Grad-4-Programm in Fassung R (0/1) nicht ausschließt.

| `q` | Nr. 78 (`A/k`) | Grad 2 (P+, Nr. 113/114) | Grad 4 (R) | beste bekannte obere Schranke für echte `W` |
|---|---|---|---|---|
| 3 | 1,5 | 3,1289 ⇒ `δ ≥ 4` | `δ ≥ 4` (Schwelle 3,4937, Messung) | 4 (exakt, Nr. 59) |
| 4 | 6,4 | 14,8204 ⇒ `δ ≥ 15` | **`δ ≥ 19`** (C, exakte Zertifikate für `δ = 15, 16, 17, 18`); `δ = 19` numerisch zulässig | 24 (Nr. 66) |
| 5 | 41,667 | 98,9941 ⇒ `δ ≥ 99` | nicht gerechnet (§5, Größe) | 435 (Nr. 70) |

Dezimalwerte sind abgerundet. Für Grad 2 sind es die sicheren Werte aus der Gegenlese.

Weitere Messungen (numerisch, SCS, ohne Zertifikat):

| `q` | Grad 2 P+ | Grad 4 P+ (reell) | Grad 4 P+ mit `0 ≤ x ≤ 1` | Grad 4 R |
|---|---|---|---|---|
| 3 | 3,1289 | 3,2042 | 3,4105 | 3,4937 |
| 4 | 14,8204 | `δ = 15` zulässig, also ≤ 15 | `δ = 15, 16` unzulässig (`t* = −0,015`, `−0,0074`); `δ = 17` ohne Ergebnis | `(18, 19]` |

Für `q = 3` sind die Werte die unteren Enden der Bisektionsintervalle (`roh/scan_q3_*.txt`).

**Antwort in einem Satz.** Ja, bei `q = 4` hebt die Grad-4-Relaxation mit Zweiwertigkeit die untere Schranke für echte `W` deutlich, von `δ ≥ 15` auf exakt zertifizierte `δ ≥ 19` (Abstand zur oberen Schranke 24 von 9 auf 5). Ohne Zweiwertigkeit (reine vierte Momente, P+) bringt sie fast nichts, und ob der Abstand mit `q` wächst, ist offen: `q = 3` ist schon durch Grad 2 exakt, das volle `q = 5`-Programm war nicht lösbar.

**Kurzfassung.**
- **Methode.** Lasserre-Stufe 2 (alle Momente bis Grad 4) auf den Punktvariablen `x_p = 1_W(p)`.
  - **Symmetrie.** Gemittelt über `G = Translationen ⋊ (S_{q+1} × F_q^* × Gal)`; die Variablen sind die `G`-Bahnen von Punktmengen mit höchstens 4 Elementen.
  - **Blöcke.** Die Momentmatrix zerfällt nach Translationen in einen Block je Formenbahn. Dazu kommt die Lokalisierung der Geradenbedingung.
  - **Größe bei `q = 4`.** 1445 Variablen, PSD-Blöcke 257, 5 × 128, 257.
- **Wo der Gewinn sitzt (`q = 4`, §3).**
  - Er kommt aus der Zweiwertigkeit zusammen mit der **Lokalisierung der Geradenbedingung** `Σ_{ℓ} x − 1 ≥ 0`, mal allen Produkten `x_a x_b`, mit **allen** Punkten als Zeilen. Das sind Momente vom Grad 3.
  - Paarzeilen bis Hamming-Gewicht 2 genügen im Momentblock.
  - Lokalisierung nur bis Gewicht 3, oder nur auf dem `Stab(ℓ₀)`-invarianten Teilraum, verliert den Gewinn ganz.
- **Ohne Zweiwertigkeit** (Fassung P+, reell, Norm `≥ S(δ)`):
  - Grad 4 liegt bei `q = 3` nur 2,4 % über Grad 2 (3,2042 gegen 3,1289), bei `q = 4` unter 1,2 % (`δ = 15` zulässig).
  - Die **Punktschranken** `0 ≤ x ≤ 1` auf Stufe 4 bringen den größten Teil des Gewinns zurück: bei `q = 3` 3,41 von 3,49, bei `q = 4` sind `δ = 15, 16` ausgeschlossen (R: bis 18).
- **Lesart für Z-T.** Die Bilanz ist gemischt.
  - Grad 4 mit Zweiwertigkeit trägt bei `q = 4` den Faktor `19/6,4 ≈ 3,0` über Nr. 78, also `19/(A/q²) = 4,75` in Fensterskala (Grad 2: 3,3).
  - Reine vierte Momente der Pseudolösungs-Eigenschaften (P+) bleiben beim Grad-2-Wert. Das stützt die Lesart von Nachtrag 19: Die Zweiwertigkeit ist die wirksame Zutat, nicht das Moment allein.

## 1. Programm

Variablen `x_p`, `p ∈ H`. Moment `y(S) = L(∏_{p∈S} x_p)` für Multimengen `|S| ≤ 4`, `y(∅) = 1`.

**Fassungen.**
- **R** (0/1): `x_p² = x_p`, also Mengen statt Multimengen. Die Norm ist automatisch `S(δ)`.
- **P+** (reell): Multimengen, Normbedingung `Σ_p (x_p − 1/q)² ≥ S(δ)` als lokalisierte Bedingung.
- **P+ mit Punktschranken**: P+ und zusätzlich lokalisierte `x_0 ≥ 0`, `1 − x_0 ≥ 0`.

**Bedingungen** (jede gilt für die symmetrisierten Momente jedes echten `W`):
1. **Momentmatrix** (Zeilen: Monome vom Grad ≤ 2) psd.
   - Nach Translationen zerlegt in einen Block je Formenbahn `f`.
   - Zeilen des Blocks: Punkt, Paare `{0, z}` mit `z ∈ (H∖0)/±`, bei `f = 0` dazu `∅`; reell zusätzlich `{0,0}`.
   - Eintrag `M_f[R, R'] = Σ_t χ_f(t) y(R ∪ (t + R'))`.
   - In Charakteristik 2 fallen Paarzeilen mit `χ_f(z) = −1` weg (das Polynom ist null).
   - Für ungerades `q` statt der komplexen Blöcke der gleichwertige **rationale** Block mit Zeilen `(R, s)`, `s ∈ F_p`. Er ist die Gram-Matrix der Polynome `Σ_{f(t)=s} x^{t+R}`, mit Eintrag `Σ_{u: f(u)=s'−s} y(R ∪ (u+R'))`.
   - Es genügt ein Block je Bahn, weil `y` `G`-invariant ist.
2. **Lokalisierung der Geradenbedingung** `g = Σ_{s∈ℓ₀} x_s − 1 ≥ 0` (`ℓ₀ = F_q(e_0 − e_q)`). Matrix `[L(g·m_i m_j)]` mit `m ∈ {1} ∪ {x_a : a ∈ H}` psd. Reell auch `q − Σ_{ℓ₀} x ≥ 0`.
3. **Summengleichung** `L((Σ_p x_p − N)·x^S) = 0` für alle `|S| ≤ 3`, `N = A + δ`.
   - Darin steckt die Identität `1ᵀY1 = δ²` der Gegenlese §1.3.
   - Gleichungen, die eine sonst nirgends vorkommende Bahn enthalten, sind wirkungslos und werden weggelassen. Bei vollem Programm sind es keine.
4. **Produkte paralleler Geradenbedingungen** (Grad 2): `E·E' ≥ 0`, reell auch `E(q−1−E')`, `(q−1−E)(q−1−E') ≥ 0`.
   - Damit enthält jede Fassung das Grad-2-LP der Pseudolösungen. Gemischte Paare sind nach Gegenlese §2 redundant.

**Ziel.** `max t` mit allen PSD-Blöcken `− t·I ⪰ 0`. Ist `t* < 0`, ist das Programm für dieses `δ` unzulässig.

**Symmetrie.**
- Die Kanonisierung bildet die Differenzmatrix zu einem Basispunkt und sortiert ihre `q+1` Zeilen (das ist `S_{q+1}`). Sie minimiert über Basis, Reihenfolge, Skalar und Galois.
- Implementiert in `canon.c`.
- Gegen Union-Find mit Gruppenerzeugern geprüft: `q = 3` alle Größen ≤ 4, Mengen und Multimengen; `q = 4` Größe 2 (`roh/test_canon.txt`).

**Kontrolle des Aufbaus** (`check_echt.py`).
- Eine echte blockierende Menge (MILP) wird über `G` gemittelt; ihre Momente werden in jede Bedingung eingesetzt.
- `q = 3`, `|W| = 13`, alle drei Fassungen: alle Blöcke psd (Minimum `≥ −2·10⁻¹⁵`), Gleichungen `≤ 10⁻¹⁴`, LP-Zeilen `≥ 0`.
- `q = 4`, R, `|W| = 99`: ebenso.
- Die rationale Blockform (ungerades `q`) ist bei `q = 3` ebenso geprüft.

**Größen.**
- `q = 3`: 49 (R) bzw. 78 (P+) Bahnen.
- `q = 4`: 1445 Bahnen (R; davon 1386 Vierermengen) bzw. 1572 (P+). PSD-Blöcke 257, 5 × 128 und Lokalisierung 257 (P+: 258, 5 × 129, 2 × 257, Norm).

## 2. Zertifikat (Fassung R)

Aus der SCS-Dualösung des Programms `max t`:
- Die Dualmatrix jedes PSD-Blocks wird als `Z = L Lᵀ / D²` mit ganzzahligem `L` und `D = 2³⁶` gerundet. Sie ist damit exakt psd.
- LP-Multiplikatoren werden auf rationale Zahlen `≥ 0` gerundet, Gleichungsmultiplikatoren auf rationale Zahlen.
- Für jeden zulässigen Momentvektor ist `Φ(y) = Σ ⟨Z, B(y)⟩ + Σ λ·lp(y) + Σ μ·eq(y) ≥ 0`.
- `Φ(y) = Σ_u φ_u y_u` wird **exakt** berechnet: ganzzahlige Koeffizienten, Zerlegung in 20-Bit-Glieder, exakt in Gleitkomma, `Fraction`.
- Für ein echtes `W` ist `y_u` der Anteil der Mengen der Bahn `u`, die in `W` liegen, also `0 ≤ y_u ≤ 1`.
- Aus `φ_0 + Σ_{u>0} max(φ_u, 0) < 0` folgt der Widerspruch: Es gibt kein `W` mit `|W| = A + δ`.

| `δ` (`q = 4`) | `t*` | `φ_0` | Summe positiver Reste | Schranke | Datei |
|---|---|---|---|---|---|
| 15 | −0,03579 | −3,5790·10⁻² | 2,6·10⁻⁶ | −3,5787·10⁻² | `roh/cert_q4_bin_d15.txt` |
| 16 | −0,01991 | −1,9913·10⁻² | 5,0·10⁻⁶ | −1,9908·10⁻² | `roh/cert_q4_bin_d16.txt` |
| 17 | −0,00796 | −7,9647·10⁻³ | 3,6·10⁻⁶ | −7,9610·10⁻³ | `roh/cert_q4_bin_d17.txt` |
| 18 | −0,00200 | −1,9956·10⁻³ | 5,0·10⁻⁶ | −1,9906·10⁻³ | `roh/cert_q4_bin_d18.txt` |

- `δ ≤ 14` ist durch Grad 2 ausgeschlossen (Nr. 114, B).
- **Folgerung:** `δ_echt(A_4) ≥ 19`, also **`F₄`-Hülle `19 ≤ s_min ≤ 24`**.
- `δ = 19` ist numerisch zulässig (`t* = 7·10⁻⁸`, `roh/lauf_q4_bin_d19.txt`). Mehr gibt dieses Programm nicht.
- **Negativkontrolle:** Das Dual von `δ = 17`, gegen das Modell zu `δ = 19` geprüft, scheitert: Rest `+0,36`, Schranke `+0,35` (`roh/negkontrolle_q4_17_gegen_19.txt`).

## 3. Welche Bedingungen tragen (`q = 4`, R)

`t*` bei `δ = 17` (voll: −0,00796):

| Paarzeilen im Momentblock | Lokalisierung der Geradenbedingung | `t*` | Datei |
|---|---|---|---|
| alle | alle 256 Punkte | −0,00796 | `cert_q4_bin_d17.txt` |
| Gewicht ≤ 3 | alle | −0,00423 | `lauf_q4_bin_mw3_lw-_d17.txt` |
| Gewicht ≤ 2 | alle | −0,00423 | `lauf_q4_bin_mw2_lw-_d17.txt` |
| alle | Gewicht ≤ 2 | ≈ 0 (zulässig) | `lauf_q4_bin_mw-_lw2_d17.txt` |
| Gewicht ≤ 3 | Gewicht ≤ 3 | ≈ 0 (zulässig) | `lauf_q4_bin_mw3_lw3_d17.txt` |
| Gewicht ≤ 2 | `Stab(ℓ₀)`-Bahnsummen (8 Zeilen) | ≈ 0 (zulässig) | `lauf_q4_bin_mw2_loksym_d17.txt` |

Paarzeilen und Lokalisierung bis Gewicht 2 sind schon bei `δ = 16` zulässig (`lauf_q4_bin_w2_d16.txt`).

**Lesart.**
- Der Gewinn über Grad 2 sitzt in den Grad-3-Momenten `L(x_s x_a x_b)` mit `s ∈ ℓ₀` und beliebigen, auch weit entfernten `a, b`. Es ist die Bedingung „jede Gerade trifft `W`“, gewichtet mit Quadraten linearer Formen.
- Die eingeschränkten Fassungen verlieren außerdem die Summengleichungen für `|S| = 3`, weil die nötigen Vierermengen fehlen.

**Fassungen ohne 0/1** (`q = 4`):
- P+ reell ist bei `δ = 15` zulässig (`t* = 1,4·10⁻⁶`) und bei `δ = 17` numerisch auf dem Rand (`t* = −7·10⁻⁷`). Vierte Momente der Pseudolösungs-Eigenschaften allein bringen also höchstens `15 − 14,82`.
- P+ mit Punktschranken ist bei `δ = 15` und `δ = 16` klar unzulässig (`t* = −0,0153` bzw. `−0,0074`, `roh/lauf_q4_box_d15.txt`, `d16.txt`). Der Lauf `δ = 17` kam nach etwa 2 h nicht zum Ende (Randnähe, SCS konvergiert langsam) und wurde abgebrochen; `roh/lauf_q4_box_d17.txt` endet daher ohne Statuszeile.
- Für echte `W` ist R ohnehin stärker. Die Box-Fassung zeigt nur, dass `0 ≤ 1_W ≤ 1` mit der Norm den Hauptteil der Zweiwertigkeit liefert.

## 4. `q = 3`

- Grad 2 gibt schon `δ ≥ 4 = δ_echt`. Hier gibt es nichts zu heben.
- Numerische Schwellen (Bisektion, SCS `eps = 10⁻⁶`, Intervallbreite `10⁻⁴`):
  - P+ 3,2042;
  - Box 3,4105;
  - R 3,4937.
- Gegen Grad 2 (3,1290) ist das ein Plus von 2,4 %, 9,0 % und 11,7 %.

## 5. `q = 5`: nicht gelöst, Größenabschätzung

**Volles Programm** (wie `q = 4`):
- 1562 Paarklassen, Momentblöcke mit 1563 Zeilen (rational 5 × 1563), 14 Formenbahnen.
- Die Momentblöcke brauchen `1563² · 3125 ≈ 7,6·10⁹` kanonisierte Tupel (61 GB Codes).
- Etwa `3125³/(24 · 2880) ≈ 4,4·10⁵` Bahnen von Vierermengen und etwa 565 Bahnen von Dreiermengen.
- Lokalisierung: 3126 Zeilen.
- Mit SCS und 15 GiB Speicher nicht machbar.

**Eingeschränkte Fassung** (Paare und Lokalisierung bis Gewicht 2):
- 1162 Bahnen, 13 rationale Blöcke mit 155 Zeilen, nnz 2,6·10⁷.
- Nach 25 min nicht konvergiert und abgebrochen (`roh/lauf_q5_bin_w2_d120.txt`).
- Sie ist ohnehin wertlos: Bei `q = 4` verliert dieselbe Einschränkung den ganzen Gewinn (§3).

**Was nötig wäre.** Nach §3 genügen Paarzeilen bis Gewicht 2, aber die Lokalisierung braucht alle 3125 Punkte.
- Das wäre ein Programm mit etwa 1700 Variablen: rund 1100 Vierer- und 565 Dreiermengen.
- PSD-Blöcke: 13 × 155 und ein 3126er-Block.
- Mit SCS kostet jede Iteration eine Eigenzerlegung 3126 × 3126. Bei den beobachteten 10³–10⁴ Iterationen sind das mehrere Stunden.
- Machbar wäre es mit einem Innere-Punkte-Löser im Schur-Komplement (MOSEK, SDPA; Schur-Matrix 1700 × 1700) oder nach Zerlegung der Lokalisierung nach `Stab(ℓ₀)` in alle isotypischen Komponenten. Das trivial-isotypische Stück allein reicht nicht (§3).
- Nach dem Abbruchkriterium des Auftrags (etwa eine Stunde für `q = 5`) habe ich es nicht weiter versucht. Gesamtaufwand für `q = 5`: etwa 50 min.

## 6. Grenzen

- **Exakt** ist nur `δ_echt(A_4) ≥ 19`. Alle Schwellen in den Messtabellen sind numerisch (SCS, Genauigkeit `10⁻⁶`); „zulässig“ heißt `|t*| < 10⁻⁶`.
- **Wachstum mit `q`** bleibt unbeantwortet. Ein Datenpunkt (`q = 4`) mit Gewinn, `q = 3` ohne Spielraum, `q = 5` nicht gerechnet.
- **Zertifikat nur für R.** Für P+ gibt es kein Zertifikat, weil kein Gewinn über Grad 2 zu zertifizieren war. Die Restabschätzung über `0 ≤ y_u ≤ 1` gilt nur für 0/1-Momente.
- **Keine Viererprodukte** von Geradenbedingungen (`Π E ≥ 0` über vier Geraden) als LP-Zeilen. Die Momentmatrix enthält sie nicht. Sie könnten bei `q = 4` noch über 19 heben (bis höchstens 24).

## 7. Laufprotokoll (Pflichtfelder)

- **Datum, Phase:** 13./14.12.2026, Fernziel R3/R4, Z-T.
- **Lauf-ID:** `ZT-GRAD4`.
- **Ziel:** keine CA-Zelle. Lage `A_q` für `q = 3, 4` (`CA(N; q−1, q+1, q)` in der `F_q`-Nullsummenhülle, `N = A + δ`); `q = 5` versucht.
- **Modus:** Lasserre-Stufe 2, symmetrisiert; SCS 3.3.2 (direkte Schnittstelle), `eps = 10⁻⁶` (Zertifikate `10⁻⁷`). Exakte Prüfung mit Python-Ganzzahlen und `fractions`. Kanonisierung in C (`gcc -O2`). MILP (HiGHS über SciPy 1.18.1) nur für die Kontroll-`W`.
- **Parameter, Seeds:** deterministisch; keine Zufallsstarts.
- **Hardware:** 4 Kerne Intel Xeon 2,3 GHz, 15 GiB.
- **Laufzeit:**
  - `q = 3`: Sekunden je Lauf.
  - `q = 4`: Aufbau 95–125 s, Lösung 0,5–20 min je Lauf.
  - Zertifikate: 1–4,5 min plus 3 s exakte Prüfung.
  - Box `δ = 17`: nach etwa 2 h abgebrochen, ohne Ergebnis.
  - Gesamt etwa 4 h Rechenzeit.
- **Durchsatz:** entfällt (keine Zug-Suche).
- **Bestwert:** `δ_echt(A_4) ≥ 19` (vorher 15).
- **Belegart:**
  - `q = 4`, R, `δ ≥ 19`: C (exaktes rationales Dualzertifikat, Code, Negativkontrolle).
  - Schwellen und Bedingungsvergleich: Messung.
  - `q = 5`: nicht gelaufen (Größe, Abbruchkriterium).

## 8. Reproduktion

Skripte in [`scripts/fernziel/grad4/`](../../../scripts/fernziel/grad4/); Rohausgaben unverändert in `roh/`, SHA-256 in `roh/SHA256SUMS`. Aufrufe aus diesem Ordner (`pip install numpy scipy scs`):

```
python3 test_canon.py > roh/test_canon.txt
python3 check_echt.py 3 bin; python3 check_echt.py 4 bin
python3 -u cert.py 4 18 > roh/cert_q4_bin_d18.txt        # ebenso 15, 16, 17 (EPS=1e-7 Vorgabe)
python3 -u negkontrolle.py 4 17 19 > roh/negkontrolle_q4_17_gegen_19.txt
python3 -u run_one.py 4 bin 19 > roh/lauf_q4_bin_d19.txt  # Modi bin, real, box; 4. Arg. maxw
LOKW=2 python3 -u run_one.py 4 bin 17 - ; LOKSYM=1 python3 -u run_one.py 4 bin 17 2
python3 -u scan.py 3 bin 2.5 4 - 14 > roh/scan_q3_bin.txt # ebenso real, box
```
