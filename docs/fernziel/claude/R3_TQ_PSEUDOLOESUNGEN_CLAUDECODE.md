# Pseudolösungen in der vollen Lage `A_q`: zweites Moment gegen echte blockierende Mengen

- **Datum:** 13.12.2026
- **Auftrag:** [`AUFTRAG_CLAUDECODE_PSEUDOLOESUNGEN.md`](../auftraege/AUFTRAG_CLAUDECODE_PSEUDOLOESUNGEN.md)
- **Bearbeitung:** Claude Code (Cloud-Sitzung), Branch `claude/pseudoloesungen`
- **Status:** eigene Rechnung mit eigenem Code. Untere Schranken sind exakt rational zertifiziert, Konstruktionen exakt geprüft, die Handrechnungen (§4) sind nicht gegengelesen. Keine Bridge-Anfrage.
- **Lesebasis:** [Z-T rangunabhängig](R3_TQ_ZT_RANGUNABHAENGIG_FABLE.md) §§1–3 und §6, [Abnahme Z-T](../R3_TQ_ZT_ABNAHME_CLAUDE.md) Nachtrag 4 (Nr. 78) und 6 und 13, [Tomographie](../R3_TQ_MOONSHOT_TOMOGRAPHIE_CHATGPT.md) §1, [Rang 7 Struktur](R3_TQ_RANG7_STRUKTUR_FABLE.md) §§0–2, `THEOREMS.md` Nr. 61b, 66, 70, 71b, 78a.

## Ergebnisse

Bezeichnungen: `H = L = {x ∈ F_q^{q+1} : Σx_i = 0}`, `d = q`, `D = {e_i − e_j}`, `k = q(q+1)/2`, `A = q^{q−1}`. `F = 1_W − 1/q` für echte `W`. Für Pseudolösungen ist `F` beliebig reell. Fassungen **P**, **P+** und **R** stehen in §1.

| Aussage | Wert | Belegart | Stelle |
|---|---|---|---|
| Das SDP mit `S_{q+1}`-Symmetrie (Shor plus alle paarweisen Produkte der Geradenbedingungen) ist exakt ein LP über den Formenbahnen: 4, 6, 14 und 80 Variablen für `q = 3, 4, 5, 7` | Umformulierung | C | §2.1 |
| Das LP ist gleich dem LP, das nur **parallele** Geradenpaare benutzt (Autokorrelation jedes `E_v` nichtnegativ) | gleiche Schwelle bei `q = 3, 4, 5` | Messung (LP) | §2.3 |
| Kästchenbedingungen `−1/q ≤ F ≤ 1−1/q` und die 0/1-Identität (Fassung R) heben die Schwelle nicht über P+ | gleiche Schwelle bei `q = 3, 4, 5` | Messung (LP) | §2.3 |
| **Untere Schranke `δ_pseudo` (P)** | `q=3`: 2,7650; `q=4`: **13,1966**; `q=5`: **90,3048**; `q=7`: 8329,457 | C (exaktes Dualzertifikat) | §3 |
| zum Vergleich Nr. 78 (P: `A/k`) | 1,5; **6,4**; **41,667**; 4201,75 | B | §3 |
| **`δ_echt`, neue untere Schranke** (P+ gilt für echte `W`) | `q=4`: **`δ ≥ 15`** (vorher 10, Nr. 71b); `q=5`: **`δ ≥ 99`** (vorher 44, Nr. 78a); `q=7`: `δ ≥ 8768` | C (exaktes Dualzertifikat) | §3 |
| **Dünne Pseudolösungen:** Gewicht `q−1` auf einem Code mit Mindestabstand 3, sonst `F = 0`: `δ = A/q − 1 + √(q−1)` für jedes `q` | `q=4`: **16,7321**; `q=5`: **126**; `q=7`: 16808,45 | C (Handrechnung, exakt geprüft für `q ≤ 7`) | §4.1 |
| `q = 3`: Muster `F = s(4·1_A + 1_B − 2·1_C)`, `s = 1/√33` | `δ = 18/√33 = 3,1334` | C (exakt geprüft) | §4.3 |
| **Satz H1:** Liegt das Spektrum nur auf `m(f) ≤ 1`, so gilt `δ ≥ δ_H = A·√((q−1)/(1+k(q−1))) ≈ √2·A/q`; Gleichheit bei der Hyperebenen-Familie. Gleichheit in Nr. 78 ist also unmöglich | `q=4`: 19,909; `q=5`: 160,05 | C (Handrechnung; LP-Gegenprobe exakt gleich) | §4.2 |
| Einschluss `δ_pseudo` (P) | `q=3`: [2,765; 3,134]; `q=4`: **[13,197; 16,732]**; `q=5`: **[90,30; 126]**; `q=7`: [8329; 16808] | C | §5 |
| Einschluss `δ_echt` | `q=3`: 4 exakt; `q=4`: **[15; 24]**; `q=5`: **[99; 435]**; `q=7`: [8768; 100842] | C unten; oben Messung bzw. Nr. 69 | §5 |
| Fables Kerne `κ` (§6, Schritt 2): `−1/(q−1)` und `(2 − q·1[t₁=−t₂])/((q−1)(q−2))` | bestätigt, Handrechnung und Rechnung `q = 4, 5, 7` | C | §7 |
| CP-SAT `q = 4` (Optimalitätsbeweis) | nicht erreicht: Schranke des Lösers bleibt bei 63 | Messung | §5 |

**Antwort in einem Satz.** Ja, zweite Momente tragen über Nr. 78 hinaus, aber nur um einen Faktor von etwa 2. Das volle Zweite-Momente-Programm zeigt für Pseudolösungen `δ ≥ 13,20` bei `q = 4` und `δ ≥ 90,30` bei `q = 5` (Nr. 78: 6,4 und 41,67), für echte `W` `δ ≥ 15` und `δ ≥ 99`. Bei `q = 7` ist der Faktor 1,98, er wächst also nicht mit `q`.

**Kurzfassung.**
- **Methode.** Fables SDP fällt durch die Symmetrie auf ein kleines LP zusammen. Die Variablen sind die Spektralenergien `X` auf den Formenbahnen, die Nebenbedingungen „Autokorrelation jedes `E_v` liegt in `[0, (q−1)δ]`“. Jede Schwelle ist mit einem rationalen Dualzertifikat exakt belegt.
- **Grad 2 bleibt bei Faktor 2.** Das LP liegt bei `q = 3, 4, 5, 7` beim 1,84-, 2,06-, 2,17- und 1,98-Fachen von `A/k`, also bei `2,8–3,6 · A/q²`. Ein Beweis von Z-T im vollen Rang braucht `δ/(A/q²) → ∞`. Mit Grad-2-Argumenten allein ist das nach diesen Daten nicht zu erwarten. Z7 benutzt mit der Quadrupelzählung schon vierte Momente der `E_v`.
- **Der Begriff „Pseudolösung“ ist gut gestellt für Z-T, aber grob.** Er lässt dünne, nichtnegative `F` zu: Punktgewichte `q−1` auf einem Code, `E_v = 0` auf fast allen Geraden. Sie haben `δ ≈ A/q`, liegen also um den Faktor `q` **über** dem Fenster `δ = O(A/q²)` und stören die Frage nicht. Sie zeigen aber: Von Pseudolösungen allein ist keine Schranke über `≈ A/q` zu holen.
- **`q = 4` konkret:** `13,20 ≤ δ_pseudo ≤ 16,73` und `15 ≤ δ_echt ≤ 24`. Pseudolösungen liegen höchstens um den Faktor `24/13,2 ≈ 1,8` unter echten `W`, vielleicht gar nicht. Bei `q = 5` ist der Abstand offen: `90,3 ≤ δ_pseudo ≤ 126`, `99 ≤ δ_echt ≤ 435`.
- **Nebenbefund:** Gleichheit in Nr. 78 verlangt Spektrum nur auf Formen mit einer Kollision. Genau das erzwingt nach Satz H1 `δ ≥ √2·A/q`. Die Schranke von Nr. 78 ist also nie scharf, und das LP sieht diese Unschärfe (§4.2).

## 1. Fassung des Begriffs

**Fable (P).** `F: H → ℝ` mit
- `0 ≤ E_v(ℓ) = Σ_{x∈ℓ} F(x) ≤ q − 1` für jede `D`-Gerade `ℓ`,
- `ΣF = δ`,
- `‖F‖² ≥ (1 − 1/q)A`.

**P+.** Wie P, aber `‖F‖² ≥ S(δ) = (1 − 1/q)A + (1 − 2/q)δ`. Für echte `W` gilt `‖F‖² = S(δ)` mit Gleichheit (Tomographie (4)). P+ ist also die schärfste Normbedingung, die echte `W` erfüllen. Jede untere Schranke für P+ gilt für `δ_echt`.

**R (0/1-Relaxation).** P+ mit `‖F‖² = S(δ)`, dazu `−1/q ≤ F ≤ 1 − 1/q` punktweise. Mit Kästchen und `‖F‖² ≥ S(δ)` ist `F` schon zweiwertig: Aus `Σ(F + 1/q)(1 − 1/q − F) ≥ 0` folgt `‖F‖² ≤ S(δ)`, Gleichheit nur bei `F ∈ {−1/q, 1−1/q}`. Die Normbedingung ist also genau die Ganzzahligkeit, und P lässt das Kästchen weg.

**Bewertung.**
- **P ist für die Z-T-Frage brauchbar gestellt.** Jedes `F` ist durch seine Geradensummen eindeutig bestimmt: Wegen `m(f) ≥ 1` ist `F̂(f)` für jedes `f` eine Transformierte eines `E_v`. Das Polytop `{0 ≤ E ≤ q−1}` ist daher beschränkt.
- **Normierung.** Die Normbedingung ist nichtkonvex. Äquivalent: `δ_pseudo = √((1−1/q)A) · inf ΣG/‖G‖` über den Kegel `{G : alle Geradensummen ≥ 0}`, mit der Kappung `max E_G ≤ (q−1)‖G‖/√((1−1/q)A)`. Skalieren ändert nichts, die Kappung `q−1` ist der einzige Maßstab.
- **Schwäche.** P lässt nichtnegative, dünne `F` zu (§4.1). Sie sind keine Störung für Z-T, weil sie `δ ≈ A/q` haben. Wer Pseudolösungen im Fenster sucht, sucht also `F` mit Vorzeichen, wie Fable vermutet hat. Ich arbeite mit P und berichte P+ und R mit.

## 2. Methode: Symmetrisierung

### 2.1 Vom SDP zum LP über Formenbahnen

Relaxation (Lasserre/Sherali–Adams Stufe 2): `Y ⪰ FFᵀ` und alle paarweisen Produkte der linearen Ungleichungen `E(ℓ) ≥ 0`, `q − 1 − E(ℓ) ≥ 0`, mit `FFᵀ` durch `Y` ersetzt, dazu `tr Y ≥ (1−1/q)A`. Alles ist invariant unter
- Translationen von `H`,
- `S_{q+1}` (Koordinaten),
- `F_q^*` (Skalare),
- Galois.

Das Mittel einer zulässigen Lösung über diese Gruppe ist zulässig, mit gleichem Zielwert. Nach dem Mitteln gilt:
- `F` ist konstant `δ/q^d`, `Y(x,y) = G(y−x)`.
- `Y ⪰ FFᵀ` heißt `X(f) := q^d Ĝ(f) ≥ 0` mit `X(0) = δ²`.
- `X` ist konstant auf Formenbahnen. Eine Bahn ist die `AΓL(1,q)`-Klasse des Vektors der Wertvielfachheiten `(n_c)` einer Form auf den `q+1` Koordinaten.
- Ein Geradenpaar `ℓ = a + F_q v`, `ℓ' = b + F_q w` gibt `M = Σ_{x∈ℓ,y∈ℓ'} G(y−x) = q^{2−2d} Σ_{f∈v^⊥∩w^⊥} X(f)·χ(f(b−a))`.
- Die Produkte werden zu `0 ≤ M ≤ (q−1)μ` und `M ≥ 2(q−1)μ − (q−1)²`, mit `μ = δ/A`.
- Das Ziel ist `‖F‖² = q^{−d}Σ_f X(f)`.

Für eine echte Pseudolösung ist das gemittelte Spektrum `X̄(f) = Mittel_g |F̂(g·f)|²`. Es erfüllt jede Zeile, weil jede Zeile das Mittel derselben Ungleichung über alle Bilder eines Geradenpaares ist. Die Koeffizienten `K[O,z] = Σ_{f∈O} χ(f(z))` sind ganzzahlig, weil jede Bahn unter `F_q^*` abgeschlossen ist.

Größe des LP: 4, 6, 14 und 80 Bahnen, 8, 15, 44 und 388 verschiedene Paarzeilen bei `q = 3, 4, 5, 7`.

### 2.2 Zertifikat

Für ein festes `δ₀` knapp unter der Schwelle wird die Dualllösung `λ ≥ 0` rationalisiert, um `1 + 10^{−6}` hochskaliert und exakt geprüft: `Σ_i λ_i·coef_i ≥ |O|` für jede Bahn `O ≠ 0`. Die Dualbedingung hängt nicht von `δ` ab. Daraus folgt für **jedes** `δ` eine Schranke `q^d‖F‖² ≤ c₁δ + c₂δ²`, und `c₁δ + c₂δ² < q^d·Ziel` wird exakt auf ganz `[0, δ*]` geprüft (Endpunkte, bei `c₂ < 0` zusätzlich der Scheitel).

| `q` | Zertifikat `q^d‖F‖² ≤` | Nr. 78 entspricht |
|---|---|---|
| 3 | `42δ + 6δ²` | `108δ` |
| 4 | `720δ + 16δ²` | `1920δ` |
| 5 | `13600δ + 41δ²` | `37500δ` |
| 7 | `8,233·10⁶ δ + 208,6 δ²` | `1,977·10⁷ δ` |

Nr. 78 ist `q^d‖F‖² ≤ q^d·E(mX) ≤ q^{d−1}k(q−1)δ`. Der lineare Koeffizient fällt auf 36–42 % davon (0,389; 0,375; 0,363; 0,417). Dafür kommt ein quadratischer Term hinzu (Energie auf Formen mit `X` nahe `δ²`).

### 2.3 Was das LP benutzt

- **Nur parallele Paare.** Das LP nur mit Paaren paralleler Geraden (`w = v`) hat dieselbe Schwelle (`q = 3, 4, 5`, Gleichheit auf 6 Stellen, `roh/lp_parallel.txt`). Das LP ist also das Delsarte-Programm je Richtung:
  - `X ≥ 0`,
  - die Autokorrelation `R_v(c) = Σ_ℓ E_v(ℓ)E_v(ℓ+c)` ist nichtnegativ,
  - `R_v(0) ≤ (q−1)δ`.

  Nr. 78 ist genau dieses LP ohne die Bedingungen `R_v(c) ≥ 0` für `c ≠ 0`. Kreuzprodukte verschiedener Richtungen bringen auf Stufe 2 nichts.
- **Kästchen nutzlos.** Fassung R mit allen Punkt-Punkt- und Punkt-Geraden-Produkten gibt bei `q = 3, 4, 5` dieselbe Schwelle wie P+ (`roh/lp_schranke_q*.txt`).
- **Spektrum der Optimallösung an der Schwelle (P):**
  - `q = 4`: 61 % auf `m = 1`, je 19 % auf `m = 3` und `m = 4`.
  - `q = 5`: 33 % auf `m = 1`, 50 % auf `m = 2`.
  - `q = 7`: 50 % auf `m = 1`, 44 % auf `m = 2`.

## 3. Untere Schranken

| `q` | `A` | Nr. 78 (P) `A/k` | Nr. 78 mit `S(δ)` | LP (P) | LP (P+) = LP (R) | LP(P)/(A/k) | LP(P)/(A/q²) |
|---|---|---|---|---|---|---|---|
| 3 | 9 | 1,5 | 1,636 | 2,7650 | 3,1290 | 1,84 | 2,76 |
| 4 | 64 | 6,4 | 6,857 | 13,1966 | 14,8204 | 2,06 | 3,30 |
| 5 | 625 | 41,667 | 43,860 | 90,3048 | 98,9941 | 2,17 | 3,61 |
| 7 | 117649 | 4201,75 | 4330,65 | 8329,457 | 8767,318 | 1,98 | 3,47 |

Die LP-Werte sind die exakt zertifizierten Ränder (abgerundet). Für `q = 7` ist R nicht gerechnet; P+ genügt als Schranke für echte `W`.

**Folgerungen für echte `W`** (`δ` ganz, P+):
- `F₄`-Hülle: `s_min ≥ 15`, vorher 10 (Nr. 71b).
- `F₅`-Hülle: `s_min ≥ 99`, vorher 44 (Nr. 78a).
- `F₇`, voller Rang: `δ ≥ 8768`, also `s/(b/q²) ≥ 3,65`.

## 4. Konstruktionen (obere Schranken für `δ_pseudo`)

### 4.1 Dünne Pseudolösungen (jedes `q`)

Wähle `g, h ∈ F_q^{q+1}` mit paarweise verschiedenen Paaren `(g_i, h_i)`. Das geht wegen `q² ≥ q+1`.
- `U = {x ∈ L : g(x) = h(x) = 0}` hat `q^{q−2}` Punkte. `g, h, 1` sind unabhängig, sonst wären die `g_i` paarweise verschieden, also `q+1` verschiedene Werte in `F_q`.
- `U` hat Mindestabstand ≥ 3, weil `t(e_i − e_j) ∈ U` die Gleichheit `(g_i,h_i) = (g_j,h_j)` verlangte. Also enthält keine `D`-Gerade zwei Punkte von `U`.
- Setze `F = q − 1` auf `N = (q^{q−2} − 1)/(q−1)` Punkten von `U`, `F = w = √(q−1)` auf einem weiteren und sonst `F = 0`.
- Dann gilt `E ∈ {0, w, q−1}` und `‖F‖² = N(q−1)² + (q−1) = (q−1)q^{q−2} = (1−1/q)A`.

Es folgt `δ = (q−1)N + w = A/q − 1 + √(q−1)`.

- `q = 4`: `15 + √3 = 16,7321`.
- `q = 5`: 126.
- `q = 7`: 16808,45.

Für P+ ist die kleinste dünne Wahl bei `q = 3, 4, 5, 7`: 3,808; 20; 147,54; 19079,09.

Exakt geprüft mit rationalem `w ≥ √(q−1)` (`konstruktion.py`): bei `q ≤ 5` über alle Geraden, bei `q = 7` über den paarweisen Mindestabstand auf dem Träger.

Diese `F` sind von echten `W` weit entfernt: Sie sind nichtnegativ, und `E_v = 0` gilt auf fast allen Geraden. Der Ecken-Aufstieg (konvexe Maximierung von `‖F‖²` über `P_δ` aus Zufallsrichtungen) findet bei `q = 4` aus 150 Starts nichts Besseres. Er landet bei `δ = 16,739` mit genau dieser Gestalt (`roh/ecken_aufstieg_q4_s2.txt`).

### 4.2 Satz H1 (Spektrum nur auf `m = 1`)

**Satz H1.** Ist `X(f) = 0` für alle `f ≠ 0` mit `m(f) ≥ 2`, so gilt `‖F‖² ≤ δ²(1 + k(q−1))/q^d`, also `δ ≥ δ_H = A·√((q−1)/(1+k(q−1)))`.

*Beweis.*
1. Für `v ≠ w` aus `D` hat jede Form `≠ 0` in `v^⊥ ∩ w^⊥` mindestens zwei Kollisionen. Also ist `F̂` dort null, und jede `⟨v,w⟩`-Ebene hat dieselbe `F`-Summe `σ = δ/q^{d−2}`.
2. Eine solche Ebene ist Vereinigung von `q` Geraden der Richtung `v`. Aus `E_v ≥ 0` folgt `Σ_{ℓ⊂π} E_v(ℓ)² ≤ σ²`.
3. Die `v`-Geraden zerfallen für ein festes `w` in `q^{d−2}` Ebenen. Also `‖E_v‖² ≤ q^{d−2}σ² = δ²/q^{d−2}`.
4. Jede Form mit `m = 1` liegt in genau einem `v^⊥`. Also `q^d‖F‖² = δ² + Σ_v(q^{d−1}‖E_v‖² − δ²) ≤ δ²(1 + k(q−1))`. □

**Gleichheit.** Wähle für jedes `v` eine Form `f_v ∈ v^⊥` mit `m = 1` und setze `E_v = e·1_{f_v = a_v}`. Die Familie ist verträglich, weil jede `m = 1`-Form in genau einem `v^⊥` liegt. Mit `e ≈ √2 ≤ q − 1` ist das eine Pseudolösung.

**Folge.** Nr. 78 wäre nur scharf bei Spektrum auf `m = 1` und gesättigtem `E_v`. Nach H1 kostet Spektrum auf `m = 1` aber `δ ≈ √2·A/q`. Wer unter `A/q` will, braucht Energie auf Formen mit `m ≥ 2`.

**Gegenprobe.** Das LP mit Spektrum nur auf `m ≤ 1` hat genau die Schwelle `δ_H` (`q = 3, 4, 5`: 3,5301; 19,9095; 160,0461; `roh/lp_m1_gegenprobe.txt`). Die CCP-Iteration aus echten `W` landet bei `q = 3, 4` in dieser Familie (`roh/ccp_q4_P_s1.txt`: 97 % der Energie auf `m = 1`).

### 4.3 `q = 3`

Der Ecken-Aufstieg liefert `F = s(4·1_A + 1_B − 2·1_C)` mit `|A| = 9`, `|B| = 6`, `|C| = 12`.
- Die Geradensummen sind `{0, 9s}`, dazu `ΣG = 18` und `‖G‖² = 198`.
- Mit `s = 1/√33` folgt `δ = 18/√33 = 3,1334`.

Das ist besser als dünn (3,414) und als die Hyperebenen-Familie (3,530), und es hat Vorzeichen.

## 5. Echte blockierende Mengen

- **`q = 3`:** `δ_echt = 4` exakt (CP-SAT, optimal in < 1 s), wie Nr. 59.
- **`q = 4`:** `15 ≤ δ_echt ≤ 24`.
  - Unten: LP (P+), neu.
  - Oben: CP-SAT findet `|W| = 88` in 4 s, unabhängig gegen alle 640 Geraden geprüft (`roh/echt_cpsat_q4_30s.txt`, Menge in der letzten Zeile). Das ist derselbe Wert wie Nr. 66.
  - Ein Optimalitätsbeweis ist mit CP-SAT nicht zu haben. Die Schranke des Lösers blieb in sechs Minuten bei 63, unter dem trivialen `A = 64`. Abgebrochen nach dem Abbruchkriterium des Auftrags.
- **`q = 5`:** `99 ≤ δ_echt ≤ 435`.
  - Oben: Nr. 70, fremde Messung, nicht nachgeprüft.
  - Eigenes CP-SAT, 300 s auf 2 Kernen: nur 477, unabhängig geprüft (`roh/echt_cpsat_q5.txt`).
- **`q = 7`:** `8768 ≤ δ_echt ≤ (1−1/q)A = 100842` (Nr. 69, zwei Hyperebenen).

## 6. Vergleich und Lesart

| `q` | Nr. 78 | LP (P) | `δ_pseudo` oben | `δ_echt` | Fenster-Skala `A/q²` |
|---|---|---|---|---|---|
| 3 | 1,5 | 2,765 | 3,134 | 4 | 1 |
| 4 | 6,4 | 13,197 | 16,732 | [15, 24] | 4 |
| 5 | 41,67 | 90,30 | 126 | [99, 435] | 25 |
| 7 | 4201,75 | 8329,46 | 16808,45 | [8768, 100842] | 2401 |

**Lesart.**
1. **Grad 2 trägt rund Faktor 2 über Nr. 78.** Das Verhältnis zur Fensterskala bleibt bei 2,8–3,6 und fällt von `q = 5` nach `q = 7`. Ein Grad-2-Argument mit den Pseudolösungs-Eigenschaften gibt also nach diesen Daten kein Z-T im vollen Rang. Die nötige Divergenz müsste aus höheren Momenten der `E_v` kommen. Z7 benutzt sie schon (Satz F: `Σ E(M_f)⁴`).
2. **Pseudolösungen insgesamt:** Der Einschluss `[LP, A/q − 1 + √(q−1)]` wird mit `q` weiter, das Verhältnis beträgt etwa `q/3,5`. Ob es Pseudolösungen mit `δ = O(A/q²)` gibt, entscheiden die kleinen `q` nicht.
   - Alle gefundenen Pseudolösungen liegen bei `δ ≥ A/q` (Verhältnis 1,04; 1,05; 1,01; 1,0001).
   - Bei `q = 5` lief der Ecken-Aufstieg nur kurz (§8).
3. **`q = 4`:** Pseudolösungen und echte `W` liegen dicht beieinander. Die beste Pseudolösung (16,73) liegt im Intervall der echten (15–24). Mit Pseudolösungs-Eigenschaften allein ist `δ_echt(F₄) ≥ 17` unbeweisbar. Ob `δ_echt(F₄) ≥ 17` wahr ist, ist offen.
4. **Für Fables nächsten Schritt 1:** Das SDP liegt deutlich über Nr. 78, aber bei festem Faktor. Nach seiner Regel („liegt er bei Nr. 78, braucht es eine Zutat jenseits des zweiten Moments“) ist das ein Zwischenfall. Der Fourier-Weg trägt zahlenmäßig weiter als Nr. 78. Für die Divergenz braucht er aber wie Z7 höhere Momente oder Struktur (Sättigung, Kreuzung).

## 7. Fables Kerne `κ`

`κ(z)` ist das Mittel von `χ(g(z))` über bijektive `g: [q] → F_q`, für `z ∈ L_q`.
- `z = t(e_a − e_b)`: `g_a − g_b` ist gleichverteilt auf `F_q^*`, also `κ = −1/(q−1)`.
- `z = t₁e_a + t₂e_b − (t₁+t₂)e_c`: Mit `(u, w) = (g_a − g_c, g_b − g_c)`, gleichverteilt auf Paaren verschiedener Elemente `≠ 0`, gilt `Σχ(t₁u + t₂w) = (Σ_{u≠0}χ(t₁u))(Σ_{w≠0}χ(t₂w)) − Σ_{u≠0}χ((t₁+t₂)u) = 1 − (q·1[t₁=−t₂] − 1)`. Also `κ = (2 − q·1[t₁=−t₂])/((q−1)(q−2))`.

Beides bestätigt Fables Werte. Die Rechnung über alle bijektiven `g` bei `q = 4, 5, 7` stimmt mit Fehler `< 10^{−16}` (`roh/kappa_check.txt`).

## 8. Grenzen und Offenes

- **Nicht exakt:** `δ_pseudo` für kein `q`, `δ_echt` für `q ≥ 4`. Exakt bestimmt ist nur der LP-Wert (Grad 2) für `q = 3, 4, 5, 7`.
- **Ecken-Aufstieg `q = 5`:** Zeitlimit 30 min, nur ein Wert ausgewertet. Bei `δ = 108` fanden 4 Starts höchstens `‖F‖² = 432 = 27·4²`, also wieder die dünne Gestalt (27 Punkte mit Gewicht 4), unter dem Ziel 500 (`roh/ecken_aufstieg_q5.txt`). Unter 126 ist bei `q = 5` keine Pseudolösung gefunden, gesucht wurde aber nur kurz.
- **`q = 8, 9`:** nicht gerechnet (16,7 Mio. bzw. 387 Mio. Formen). Das LP je Richtung (§2.3) braucht nur `v^⊥` und Bahnvertreter. Damit wäre `q = 8` machbar. Das wäre der nächste Datenpunkt für die Frage, ob der Faktor 2 stehen bleibt.
- **Stufe 3:** nicht versucht. Das ist der direkte Test, ob dritte Momente die Lücke zu den Konstruktionen schließen.
- Die Gleichheiten „nur parallele Paare“ und „Kästchen nutzlos“ sind gemessen (LP-Schwellen gleich), nicht bewiesen.

**Vorschlag:** Statt Z-T über Pseudolösungen allgemein zu suchen, die **Grad-4-Fassung** in `A_q` rechnen: Produkte von je zwei Geradenpaaren, symmetrisiert. Bleibt sie auch bei Faktor `O(1)`, ist der Fourier-Weg im vollen Rang ohne Struktur (Sättigung, Kreuzung) wahrscheinlich zu.

## 9. Laufprotokoll (Pflichtfelder)

- **Datum, Phase:** 13.12.2026, Fernziel R3/R4, Z-T.
- **Lauf-ID:** `ZT-PSEUDO`.
- **Ziel:** keine CA-Zelle, sondern die Lage `A_q` für `q = 3, 4, 5, 7` (entspricht `CA(N; q−1, q+1, q)` in der `F_q`-Nullsummenhülle, `N = A + δ`).
- **Modus:**
  - LP (HiGHS über SciPy 1.18.1), exakte Dualprüfung in `fractions`;
  - CP-SAT (OR-Tools 9.15) für `δ_echt`;
  - konvex-konkave Iteration und Ecken-Aufstieg (HiGHS-LP je Schritt) für Pseudolösungen.
- **Parameter, Seeds:**
  - CP-SAT: `random_seed = 1`; `q = 4`: 3 Threads, abgebrochen nach ≈ 6 min, Wiederholung 30 s mit 4 Threads; `q = 5`: 300 s, 2 Threads.
  - CCP: 20 Starts, Seeds 1 und 2.
  - Ecken-Aufstieg `q = 3`: Seed 1 (40 Starts); `q = 4`: Seed 1 (30 Starts) und Seed 2 (150 Starts); `q = 5`: Seed 1, 4 Starts, Zeitlimit erreicht.
- **Hardware:** 4 Kerne Intel Xeon 2,3 GHz, 15 GiB.
- **Laufzeit:** LP `q ≤ 5` je unter 4 s, `q = 7` 44 s. CP-SAT wie oben. Ecken-Aufstieg `q = 4` ca. 1 und ca. 5 min, `q = 5` bis 30 min. Gesamt ca. 1,5 h Rechenzeit.
- **Durchsatz:** entfällt (keine Zug-Suche).
- **Bestwert:**
  - LP-Schwellen wie §3.
  - Pseudolösungen: 3,1334; 16,7321; 126; 16808,45.
  - Echt: `q = 4`: 88 Punkte (`δ = 24`); `q = 5`: 1102 Punkte (`δ = 477`).
- **Belegart:**
  - Untere Schranken: C (exaktes rationales Dualzertifikat, Code).
  - Konstruktionen: C (Handrechnung, exakt geprüft).
  - Obere Schranken für `δ_echt`: Messung.
  - CP-SAT `q = 4`: heuristische Suche erfolglos, Ursache schwache Löserschranke (63).

## 10. Reproduktion

Skripte in [`scripts/fernziel/pseudo/`](../../../scripts/fernziel/pseudo/), Rohausgaben unverändert in `roh/`. Aufrufe aus diesem Ordner:

```
python3 lp_schranke.py 4 > roh/lp_schranke_q4.txt     # ebenso 3, 5
python3 lp_bahnen.py 7 > roh/lp_bahnen_q7.txt         # ebenso 3, 4, 5 (Kontrolle gegen lp_schranke)
python3 lp_parallel.py > roh/lp_parallel.txt
python3 lp_m1_gegenprobe.py > roh/lp_m1_gegenprobe.txt
python3 zertifikat_typen.py > roh/zertifikat_typen.txt
python3 konstruktion.py > roh/konstruktion.txt
python3 kappa_check.py > roh/kappa_check.txt
python3 ccp_pseudo.py 4 P 20 1 > roh/ccp_q4_P_s1.txt
python3 ecken_aufstieg.py 4 150 2 16.0 16.83 6 > roh/ecken_aufstieg_q4_s2.txt
python3 ecken_aufstieg.py 3 40 1 2.7 3.6 10 > roh/ecken_aufstieg_q3_s1.txt
python3 echt_cpsat.py 4 30 4 > roh/echt_cpsat_q4_30s.txt
```

SHA-256 der Rohausgaben: `roh/SHA256SUMS`.
