# IDEEN R3/R4 – Zeugenfilter, Bewertung, Forschungsplan (`docs/fernziel/IDEEN_R3R4_BEWERTUNG_CLAUDE.md`)

- **Stand:** 07.12.2026, Claude (Prüfer/Orchestrator R3/R4). Gegenstand: [`IDEEN_R3R4_CHATGPT.md`](IDEEN_R3R4_CHATGPT.md) (C1–C6), [`IDEEN_R3R4_GEMINI.md`](IDEEN_R3R4_GEMINI.md) (G1–G8). Auftrag: [`UEBERGABE_R3R4_2026-12-07.md`](../UEBERGABE_R3R4_2026-12-07.md) §3, §5.3–5.4.
- **Belegarten hier:** „Rechnung“ = exakt nachgerechnet (Skript, Ausgabe, SHA-256 in §5); **C** = hergeleitet, ungelesen; **D** = Einschätzung. Nichts hier ändert eine Zeile der Tafel; Zusätze von Claude (K1–K4) brauchen eine fremde Gegenlese (Prüfer ≠ Autor).
- **Ziel von Justus:** zuerst Forschung ausreizen, Einreichung später; ausdrücklich auch Fernschüsse.

## 0. Ergebnis

1. **Trägt und ist billig:** C2 (Ordnung ab `t ≥ (1+ε)q`) folgt aus D2 und RA3; nachgerechnet. C1 (D9/D10 in den Haupttext) braucht keine neue Mathematik.
2. **Trägt als Kriterium, quantitativ offen:** C4(a) ist richtig (eigener Beweis §2.2; 9.545 Zeilen, 0 Abweichungen). Zu C4(b), (c) liegt keine Herleitung vor.
3. **Die Rang-Klasse hat genau einen Hebel:** Die Zylindersumme ist starr (K1, §2.1): für jedes `T` gilt `S(C_T) ≥ (1 − ε)·E[S]`. Unter die Konstante `r + 1` kommt ein Rang-Array nur über Mehrfachüberdeckung `M(T)` der Ordnung `q^{t−1}`; mit lauter Kerndimension 2 wären das `Ω(q^{t−2})` Wörter (zufällig: `q^{t−r−2}`). G2-Hebel (1) ist damit erledigt, G1 ist bis auf die Schreibweise schon Fable §3.2.
4. **G4 neu gefasst:** Die Frage nach polychromatischen Färbungen für `n → ∞` ist exakt ein Färbungsproblem auf Wörtern (K3, §2.4), ohne Körper und für jedes `q`. Erste Rechnung: `p(3) ≤ 6`; `q = 4` im Budget nicht entschieden. Das ist der einzige konkrete Zugang zu „alle Alphabete“, den die Sammlung enthält.
5. **Prüffall falsch gewählt:** G5 (`q = 7`, `t ∈ {3,4}`) liegt im OA-Bereich (`k = t+2 ≤ q+1`, dort `Δ = 0`); R3 beginnt bei `q = 7` erst mit `t = 7`.
6. **Billiger Reichweitengewinn (K2, D):** Mit dem Label-Bau und „fast alle kurzen Intervalle enthalten Primzahlen“ folgt `γ(q) ≤ q^{−19/20+ε}` für fast alle `q` (Dichte 1), unter RH `q^{−1+o(1)}`. Literatur ungeprüft.

## 1. Bewertung

Aufwand: klein = ein Auftrag, ein Durchgang; mittel = Theorie plus Rechnung; groß = offen. Chance = dass ein abnahmefähiger Satz oder Bau herauskommt (D).

| ID | Urteil | Pro | Kontra | Aufwand | Chance | Empfehlung |
|---|---|---|---|---|---|---|
| C2 UEBERGANGSKARTE | trägt (Rechnung §2.5) | macht die offene Zone `t − q = o(q)` sichtbar; nur D2 + RA3 | kein neuer Hauptsatz | klein | sicher | in F5 |
| C1 D9/D10 in Haupttext | trägt | Schlagzeile `q·γ(q) ∈ [1, 3]` statt `[1/2, 3]`; D9/D10 sind B | D9/D10 nicht in Lean; Beweislänge | klein–mittel | hoch | in F5; Lean-Machbarkeit getrennt fragen; K3D nur als Bemerkung |
| C4 UNENTBEHRLICH | (a) trägt; (b), (c) offen | beantwortet die Gutachterfrage „kann man ausdünnen?“; mit K1 ein rundes Strukturbild | nur zufällige `T`, nur Streichen (kein Tauschen); kleine Fälle stützen (b), (c) nur im Trend | klein | hoch für (b), mittel für (c) | Beweis anfordern, dann Gegenlese |
| C3 / G2 KLASSENKONSTANTE | scharf gestellt (K1) | entweder Konstante `< 3` in der Schlagzeile oder Satz „`r + 1` ist in der Klasse scharf“; beides Hauptsatz-Niveau | Konstante 2 bisher nur für `n ≤ s + 1` (RS-RATIONAL, §2.6); für `t ≥ q` offen; lokale Suche findet nur 3–5 % | mittel | mittel | **erster Forschungsauftrag** |
| G6 RS-EXPLIZIT | plausibel (D) | macht den Bau für `n ≤ s² + 1` explizit (deckt `t ≈ q` bis `q²`); `|A_T| ≤ S_min` in geschlossener Form | für `t → ∞` bei festem `q` keine Aussage; für große `n` ist `S_min` minimal schlechter als der Mittelwert | klein | hoch | mit C3 zusammen beauftragen |
| G4 POLYCHROM → K3 | offen, neu gefasst | körperfrei, jedes `q`; exaktes endliches Modell; auch bei kleinem `q` neue Schranken möglich (`p(3) = 6` gäbe `γ(3) ≤ 1/2`) | verlangt mehr als nötig (Zerlegung statt Überdeckung); Ausgang offen | mittel | niedrig für „alle `q`“, mittel für einen Satz über `p(q)` | **zweiter Forschungsauftrag** (Rechnung zuerst) |
| K2 FAST-ALLE-Q | D | drei Zeilen; entschärft „warum nur diese Alphabete?“ | hängt an Fremdsätzen der analytischen Zahlentheorie | klein | hoch | Literatur prüfen, dann in F5 |
| C5 ALLE-ALPHABETE (direkt) | kein Mechanismus | größter Reichweitengewinn | Matroid-Hindernis (§3.2); Reparatur kostet Faktor `n` | groß | niedrig | nur über K3 oder einen Ideenauftrag |
| C6 UEBERGANG-TQ | kein Mechanismus | stärkste CA-Aussage | sieben gefilterte Ideen in `UEBERGANG_TQ.md` ohne Treffer | groß | niedrig | ein Ideenauftrag mit Zeugenfilter, sonst parken |
| G3 FLÄCHEN-LP | zurückstellen | saubere Methodengrenze möglich | K3D und TB-SDP zeigen die Grenze schon (`121/120`; SDP = B2); Typenzahl in `[q]³` groß | mittel–groß | niedrig für Gewinn | parken |
| G5 Q7-STRUKTUR | Prüffall unbrauchbar | – | siehe §0 Nr. 5; echter Fall `q = 7`, `t = 7` hat `7⁹` Wörter | groß | niedrig | streichen |
| G7 ASYMPTOTISCH-EXPLIZIT | zurückstellen | – | großer Beweisaufwand, kein neuer Wert | groß | niedrig | parken |
| G8 GENERATOR | zurückstellen | einfache Bemerkung fürs Manuskript | Arrays bei kleinem `q` nicht konkurrenzfähig (Fable §3.3) | klein | – | höchstens ein Absatz in F5 |

## 2. Zeugenfilter

Läufe `IDEEN-R3R4-ZEUGEN` und `IDEEN-R3R4-POLYCHROM`, Pflichtfelder in §5. Notation: `q = s + 1`, `n = t + r`, `D = n + r − 1`, `Φ : (K²)^n → K^D`, `C = ker Φ`, `d(b)` = Kerndimension der Matrix `(T_i u_{b_i})_i`, `N_d` = Zahl der Wörter mit `d(b) = d`.

### 2.1 Zylinder-Identität (G1, C3) und Starrheit (K1, Zusatz Claude, C)

**Identität.** `S(C) := Σ_{[c] ∈ P(C)} q^{z(c)} = Σ_{b ∈ A_T} (s^{d(b)} − 1)/(s − 1)`, also `|A_T| = S(C) − M(T)` mit `M(T) := Σ_{d ≥ 2} N_d·((s^d − 1)/(s − 1) − 1)`. Rechnung: 27 zufällige `T` (`s ∈ {2,3,5}`, `n ≤ 7`, `r ∈ {2,3}`) und das Tensor-Beispiel: beide Seiten stimmen überein; `S(C) ≥ S_min` in jedem Fall. Die Identität `S(C) = Σ_J s^{|J|}|P(C_J)|`, `S_min` und die Code-Lesart stehen bereits in [`IDEEN_FABLE.md`](IDEEN_FABLE.md) §3.2; neu bei G1 ist nur die Vielfachheitsform und die MacWilliams-Schreibweise.

**K1 (Starrheit).** Für gleichverteiltes `T` ist `E[S] = q^n (s^n − 1)/(s^D (s − 1))` (jedes `v ≠ 0` liegt mit Wahrscheinlichkeit `s^{−D}` im Kern). Für **jedes** `T` gilt, mit `e = n − r + 1` und `X ~ Bin(n, 1/q)`:

`S(C) ≥ S_min = [q^n s^{−(r−1)} P(X ≤ (e−1)/2) − q^n P(X ≥ n − (e−1)/2)]/(s − 1) ≥ E[S]·(1 − (1 + s^{r−1})·P(X > (n−r)/2))`.

*Beweis.* `S(C)(s − 1) = Σ_J s^{|J|}(|C_J| − 1)` und `|C_J| ≥ s^{max(0, e − 2|J|)}` (Fable); die beiden Teilsummen sind Binomialsummen zu `(1 + 1/s)^n` und `(1 + s)^n`. ∎ Da `1/q ≤ 1/3`, fällt der Fehler exponentiell in `n`; Rechnung (Teil F): `S_min/E[S]` = 0,997 (`s = 9`, `n = 11`, `r = 2`), 0,99999 (`n = 20`), 0,997 (`s = 2`, `n = 80`).

**Folgerung.** Für `r = 2`: `|A_T| − q^t ≥ (3 − o(1)) q^{t−1} − M(T)`. Eine Klassenkonstante `c < 3` verlangt `M(T) ≥ (3 − c − o(1)) q^{t−1}`, also `Σ_{d≥2} N_d s^{d−1} = Ω(q^{t−1})`; bei lauter Kerndimension 2 sind das `Ω(q^{t−2})` Wörter gegenüber `≈ q^{t−4}` im Zufallsmodell. G2-Hebel (1) (Gewichtszähler unter die Zufallserwartung drücken) scheidet aus; das von Gemini vorgeschlagene MacWilliams-LP ist durch die Dimensionsschranke ersetzt.

### 2.2 Kriterium für unentbehrliche Zeilen (C4(a)): Beweis Claude (C) und Rechnung

Sei `T` beliebig, `b ∈ A_T`, `x_i = T_i u_{b_i}`, `y_i = T_i u'_i` mit `u'_i ∦ u_{b_i}`, `R = span(x_i)`. Für eine `t`-Menge `I` mit Komplement `J` sei `W_I = span(x_i : i ∈ I)` und `ψ_J : ⊕_{j∈J} K² → K^D/W_I`, `(v_j) ↦ Σ T_j v_j`.

1. Ist `dim W_I = t`, so entsprechen die Wörter aus `A_T`, die auf `I` mit `b` übereinstimmen, den Kernvektoren `v ≠ 0` von `ψ_J`: `b'_j = [v_j]` auf dem Träger von `v`, frei außerhalb. `b` ist genau dann der einzige Zeuge, wenn `ker ψ_J` eindimensional ist, mit vollem Träger `J`.
2. `dim ker ψ_J ≥ 2r − (D − t) = 1`, mit Gleichheit genau bei Surjektivität.
3. `d(b) = 1`, Relation `c` mit Träger `S`: Einziger Zeuge für `I` genau dann, wenn `J ⊆ S` und `ψ_J` surjektiv ist. Wegen `W_I + span(x_j : j ∈ J) = R` und `dim K^D/R = r` heißt das: `(y_j mod R)_{j∈J}` ist eine Basis von `K^D/R`. Also: **`b` ist unentbehrlich genau dann, wenn `{y_j mod R : j ∈ S}` den Quotienten `K^D/R` aufspannt.**
4. `d(b) ≥ 2`: Der Relationenraum bildet injektiv nach `ker ψ_J` ab (oder `dim W_I < t`), also `dim ker ψ_J ≥ 2`, und es gibt ein zweites Wort. `b` ist nie einziger Zeuge. ∎

Gilt für jedes `T` (nicht nur zufällige), `q = s + 1`, ohne Labels. Rechnung (Teil A+B, C): 9.545 Zeilen aus 27 zufälligen `T` und 2 Tensor-Arrays, Kriterium gegen direkte Zeugenzählung: **0 Abweichungen**; unabhängig von ChatGPTs 8.326 Zeilen. Überdeckung in allen 29 Arrays vollständig.

Zu (b), (c): nicht geprüft. Die kleinen Fälle zeigen nur den Trend: entbehrliche Zeilen 107–529 (`s = 2`, `n = 6`), 3–29 (`s = 3`, `n = 6`), 1–3 (`s = 5`, `n = 5`); gieriges Streichen erreicht bei `s ≥ 3` fast alle (21/23, 40/43, 26/26, 29/29). Grenzen des Satzes, die im Manuskript stehen müssen: Zufallsmodell; nur Teilarrays (Streichen), nicht Tauschen gegen fremde Zeilen.

### 2.3 Tensor-Beispiel und Klassenminimum (G2, C3)

- **Bestätigt:** `T_i(x,y) = (x p_i, y p_i)`, `n = 5`, `r = 2`: `|A_T| = q³ + 2q² − 2q` für `s = 5` (276) und `s = 7` (624). Mechanismus: `S(C) = S_min = q³ + 3q² − 3q` (Block-MDS), und genau die `q` konstanten Wörter haben `d = 2`, jedes spart `s`. Diese `q` Wörter sind entbehrlich (Kriterium), das Array lässt sich also noch um `q` Zeilen kürzen.
- **Korrektur (08.12.):** Die Einschätzung vom 07.12., der Gewinn gehe für `n > 5` verloren, war falsch (nur die konstanten Wörter gezählt). Der Bau ist der Fall `k = 2` von RS-RATIONAL (§2.6); dort tragen alle rationalen Abbildungen kleinen Grades Mehrfachüberdeckung, und die Konstante 2 hält für alle `n ≤ s + 1`. Offen ist nur `n > s + 1`, also `t ≥ q − 1`.
- **Lokale Suche, `r = 2`** (ein Lauf je Zelle, nicht erschöpfend): bestes `|A_T|` = 45 = `S_min` (`s=2, n=5`); 169 gegen `S_min` 175 (`s=2, n=6`); 100 = `S_min` (`s=3, n=5`); 478 gegen 490 (`s=3, n=6`); `n = 7` nicht konvergiert. Gewinne unter `S_min` jeweils genau `s·N_2` bei `S = S_min`; 3–5 % des Überschusses. RG(b) (33, 99, 76, 304) ist in diesen Zellen weit entfernt. Kein Hinweis auf einen Gewinn führender Ordnung, kein Beweis dagegen.

### 2.4 Polychromatische Färbungen (G4): Wortmodell (K3, Zusatz Claude, C) und Rechnung

Sei `p_n(q)` die größte Farbenzahl, mit der sich `[q]^n` so färben lässt, dass jede Koordinaten-2-Fläche alle Farben trägt, `p(q) = lim p_n(q)` (fallend in `n`). Dann `1 + γ(q) ≤ q²/p(q)`.

**K3.** Sei `L = {1, …, q−1}`. `p(q)` ist das größte `M`, zu dem es eine Färbung `χ` aller endlichen Wörter über `L` mit `M` Farben gibt, so dass für alle Wörter `α, β, γ` die Familie `{α x β y γ : x, y ∈ L ∪ {leer}}` alle `M` Farben trägt.
*Herleitung.* „⇐“: `c(b) := χ(Folge der Symbole ≠ 0 von b)`. „⇒“: Für `j ≤ k` und jeden Typ `τ ∈ L^j` färbt `c` die `j`-Teilmengen von `[n]` (Wort mit `τ` auf der Teilmenge, 0 sonst); Ramsey gibt eine Koordinatenmenge, auf der die Farbe nur vom Typ abhängt (wie bei Alon–Krech–Szabó für den binären Würfel); jede 2-Fläche dort ist eine der Familien. Kompaktheit für `k → ∞`. ∎ (ungelesen)
Sofort: `p(q) ≤ q² − q + 1` (`β` leer: `x = a, y = leer` und `x = leer, y = a` geben dasselbe Wort). `q = 2`: `p = 3`, passt zum exakten Wert. Summenfasern sind der Sonderfall `χ(w) = Σ f(w_i)`.

**Rechnung** (Modell mit Wortlänge `≤ k`, `M_k(q) ≥ p(q)`; SAT, Konfliktbudget 400.000):

| `q` | Summenfaser (D6) | `q² − q + 1` | Befund |
|---:|---:|---:|---|
| 2 | 3 | 3 | `M_k = 3` (`k ≤ 8`) |
| 3 | 5 | 7 | `M_3 = 6` (7 unlösbar, drei Löser), `M_4 = 6`; `k = 5, 6`: 5 lösbar, 6 offen |
| 4 | 9 | 13 | `M_3 ≥ 12` (13 offen), `M_4 ≥ 10` (11 offen) |

Lesart: `p(3) ≤ 6`, also ist die triviale Schranke nicht scharf; ob `p(3)` 5 oder 6 ist und wie `p(q)/q²` wächst, ist offen. Bei `q = 4`, `k = 4` gibt es Färbungen mit 10 Farben, mehr als jede zyklische Summenfaser. Der Filter entscheidet G4 nicht; er ersetzt aber Geminis Prüffall (`q = 3, 4`, `t = 3, 4` im vollen Würfel), der über `n → ∞` nichts sagt. Zielgröße für „alle Alphabete“: `p(q) ≥ q² − Cq`.

### 2.5 B2-Folgerung (C2)

Die Formel der Quelle ist wörtlich (D2) aus [`R3_DIAGONALE.md`](R3_DIAGONALE.md): `δ_t ≥ f_q(t) = (q−1)(u−q)/(q·C(u,2) + u − q)`, `u = t + 1`, `t ≥ q`. Rechnung (Teil D, Brüche): Maximum `(q−1)/(2q²−q+1)` genau bei `t ∈ {2q−2, 2q−1}` und `f_q` streng wachsend auf `[q, 2q−2]` für `q = 2, …, 200`; `q·f_q(⌈(1+ε)q⌉) → 2ε/(1+ε)²` (z. B. `ε = 1/10`: 0,1654 bei `q = 10⁴`, Grenzwert 0,1653); `q² f_q(q+h)/(2(h+1)) → 1`.
**Folgerung (B nach dieser Gegenlese; Autor ChatGPT):** Für festes `r ≥ 2`, `ε > 0` und `q = s + 1` (bzw. beschränkte Lücke) ist `Δ(t, t+r, q) = Θ_{r,ε}(q^{t−1})` gleichmäßig für `t ≥ (1+ε)q`: unten `f_q` für `t ≤ 2q−2`, danach D1/D2, Spaltenlöschung für `r > 2`; oben RA3 (`Σ_{h≥r} s^{−h}`, gleichmäßig in `t`). Kein Lean-Status. Offen bleibt `t − q = o(q)`.

### 2.6 RS-RATIONAL (Ansatz ChatGPT, 08.12.; Zeugenfilter Claude)

Bau und Kandidat: [`AUFTRAG_R3_RS_RATIONAL.md`](auftraege/AUFTRAG_R3_RS_RATIONAL.md). Lauf `IDEEN-R3R4-RS-RATIONAL` ([`r3r4_rs_rational.py`](../../scripts/fernziel/ideen/r3r4_rs_rational.py), Ausgabe [`ideen/r3r4_rs_rational.txt`](ideen/r3r4_rs_rational.txt), 11 s, sha256 `4ce4cf42…90de1d`): `|A|` = Formel in allen sechs Zellen (276, 624, 1992, 41896, 294108, 620998); Stärke `t` in fünf Zellen direkt gezählt; Rangdefinition gegen Zylindervereinigung an 180.544 Wörtern, 0 Abweichungen; `S(C) = S_min`. Vielfachheiten wie von der Kugelzerlegung vorhergesagt (z. B. `s = 7`, `k = 3`: 728 Wörter mit Kerndimension 2, 8 mit 3).

Lesart (D): Der Bau entfernt genau die eine Einheit, die K1 über `M(T)` zulässt: Dichte `q^n/s²` statt `q^n/(s(s−1))`, also Konstante `2 + O(1/q)` statt 3, gleichmäßig für `t ≤ q − 2`. Grenzen: (i) kein Beweis, nur sechs Zellen; (ii) im Bereich `t + 2 ≤ q` gibt es für Primzahlpotenzen `q` ein OA, als `CAN`-Aussage zählt der Satz nur für `q = s + 1` ohne Primzahlpotenz; (iii) über `γ(q)` (festes `q`, `t → ∞`) sagt er nichts. Wert: explizit, ohne Mittelung; zeigt, dass die Klassenkonstante im gemeinsamen Grenzübergang höchstens 2 ist; natürlicher Ausgangspunkt für `t ≥ q` über Kurven mit mehr Punkten.

## 3. Eigene Zusätze und Einwände

### 3.1 K2 FAST-ALLE-Q (D)
Label-Bau (RL), `r = 2`: `γ(q) ≤ (1 + O(g/q))·(2g + 3)/q` mit `g = q − 1 − s`. Enthält `[q − 1 − q^θ, q − 1]` für fast alle `q` eine Primzahl, so ist `γ(q) = O(q^{θ−1})` für fast alle `q`. Aus dem Gedächtnis, **vor Verwendung an der Primärquelle prüfen**: Jia (1996), `θ = 1/20 + ε`; Selberg (1943, unter RH), `g ≤ f(q) log² q`. Zusammen mit `γ(q) ≥ (1 − o(1))/q` für alle `q` ergäbe das eine dreistufige Aussage: `Θ(1/q)` bei beschränkter Lücke, `q^{−19/20+ε}` für fast alle `q`, `O(q^{−0,475})` für alle.
Hinweis zu einer Zahl in der Gemini-Datei: dort `2g + 3`, in der Tafel `3g + 4`. Beides stimmt: allgemein `rg + r + 1`; die Tafelzeile gehört zu R2 (`r = 3`).

### 3.2 Warum „alle Alphabete“ in der Rang-Bauart am Körper hängt (D)
Die Überdeckung benutzt, dass zwei Geraden in einem dreidimensionalen Quotienten einen gemeinsamen Punkt haben, der auf **beiden** Symbolgeraden liegt. Das ist Modularität; Geometrien dieser Art von Rang `≥ 4` sind projektive Räume über Körpern. Jeder Zusatzbuchstabe außerhalb der projektiven Gerade kostet `2/q` (Schichtung nach den Stellen des neuen Symbols; allgemein `(1 + γ(q'))/q'² ≤ (1 + γ(q))/q²` für `q' ≥ q`, d. h. die Trefferdichte fällt monoton in `q`). Ein Ansatz für alle `q` muss diese `2/q` je Buchstabe vermeiden; K3 ist der einzige Kandidat hier, der gar keine Geometrie benutzt.

### 3.3 Einwände gegen Annahmen der Quellen
- Beide Quellen planen auf eine baldige Einreichung („F4 einfrieren“, „nicht warten“). Das ist nicht Justus' Vorgabe; der Plan in §4 ordnet deshalb nach Forschungswert, nicht nach Manuskriptnähe.
- C4 wird als „scharfes Resultat“ angekündigt, bevor ein Beweistext vorliegt. Bis zur Gegenlese ist nur (a) belegt.
- G6 „unterbietet die Zufallserwartung“: Das gilt für die Zylindersumme und kleine `n`; für große `n` liegt `S_min` relativ um etwa `s^{−r−1}` über `E|A_T|`. Der Wert von G6 ist Explizitheit, nicht eine bessere Konstante.

## 4. Forschungsplan (Vorschlag; nichts gestartet)

Jeder Auftrag: ein Ziel, eine Tafelzeile, ein Durchgang, Abbruchregel; Entwickler ≠ Abnehmer (Abnahme: dieser Chat). Keine Bridge-Anfrage ohne Einzelfreigabe.

| Nr. | Auftrag | Wer | Ziel und Tafelzeile | Abbruch |
|---|---|---|---|---|
| **P1** | UNENTBEHRLICH-BEWEIS | ChatGPT (klein) | vollständiger Beweistext zu C4(b), danach (c), als `R3_UNENTBEHRLICH.md`; neue Zeile „Rang-Klasse, Ausdünnung“ | (c) nicht in einem Durchgang geschlossen: nur (a), (b) liefern |
| **P2** | KLASSENKONSTANTE | ChatGPT (Theorie), Rechnung dieser Chat oder Antigravity | `r = 2`: entweder `|A_T| − q^t ≥ (2 − o(1)) q^{t−1}` für **jedes** `T` (Weg: RG(c), ein Spaltenpaar mit kleinem `Ω`; Ziel 3 über eine Schranke für `N_{≥2}`), oder eine Familie mit `M(T) ≥ c q^{t−1}`. Dazu G6: Block-MDS aus RS über `F_{s²}` gibt `|A_T| ≤ S_min` explizit. Zeile „Konstruktionsgrenze, Rang-Klasse“ | ein Theorie-Durchgang; Rechnung nur `s ≤ 4`, `n ≤ 8` mit festem Zugbudget |
| **P3** | POLYCHROM-ZAHL | zuerst Rechnung (dieser Chat oder Antigravity: `q = 3`, `k ≤ 7`; `q = 4`, `k ≤ 5`; `q = 5`, `k ≤ 3`, mit Zertifikat), dann ChatGPT (Gegenlese K3, Schranken für `p(q)`) | neue Zeile „Polychromatische Zahl“; Fernziel `p(q) ≥ q² − Cq` | fällt `M_k(q)/q²` mit `k` erkennbar unter 1 − c: als Negativsatz festhalten („Färbungen erreichen `O(1/q)` nicht“), Fernziel streichen |
| **P4** | LITERATUR | Gemini Deep Research (ein Prompt) | Primärquellen zu K2 (Jia, Selberg); Vorarbeiten zu polychromatischen Färbungen und Vertex-Turán in `q`-ären Würfeln (Alon–Krech–Szabó, Offner, Goldwasser u. a., Ellis–Ivan–Leader); Priorität für K1/K3 als Negativbefund | – |
| **P5** | IDEEN-FERN | eigener Ideen-Chat (wie IDEEN_FABLE), ein Durchgang mit Zeugenfilter | C6 (`t = q`) und C5 (alle `q`) mit den Hindernislisten aus `UEBERGANG_TQ.md` und §3.2 als Eingabe | keine Idee übersteht den Filter: beide parken, als offene Probleme ins Manuskript |

**Reihenfolge:** P1 und P4 sofort (billig, unabhängig). P2 und P3 parallel als Forschungsrunde. P5 nach P3, weil dessen Ausgang die Frage „alle `q`“ verschiebt. F5 (C1, C2, K2, abgenommene Teile von P1–P3) erst danach; T02–T04 ruhen bis dahin.

**Entscheidungen für Justus**

1. P1 + P4 freigeben? Empfehlung: ja. Kontra: keins außer ChatGPT-/Gemini-Kontingent.
2. Forschungsrunde: (a) nur P2, (b) nur P3, (c) beide. Empfehlung (c): P2 hat die bessere Chance auf einen Satz, P3 den größeren möglichen Gewinn; beide sind gedeckelt.
3. P3-Rechnung: in diesem Chat (weniger Aufwand für dich, kleine Budgets) oder Antigravity (größere Budgets; dann mit Modell und Reasoning-Stufe im Auftrag)? Empfehlung: zuerst hier mit Zertifikat bis `q = 4`, Antigravity nur bei offenem Befund.
4. P5 (Fernschuss `t = q` / alle `q`): jetzt, nach P3, oder gar nicht? Empfehlung: nach P3.
5. Parken von G3, G7, G8, Streichen von G5: einverstanden?

**Entscheidung Justus (08.12.2026):** 1 ja; 2 beide; 3 Rechnung in Claude Code (Opus), dieser Chat vergibt und prüft nur; 4 P5 nach P3; 5 ja. Aufträge: [`AUFTRAG_R3_UNENTBEHRLICH.md`](auftraege/AUFTRAG_R3_UNENTBEHRLICH.md) (P1), [`AUFTRAG_R3_KLASSENKONSTANTE.md`](auftraege/AUFTRAG_R3_KLASSENKONSTANTE.md) (P2, Theorie), [`AUFTRAG_R3R4_RECHNUNG.md`](auftraege/AUFTRAG_R3R4_RECHNUNG.md) (P3 und P2, Rechnung), [`AUFTRAG_GEMINI_R3R4_LITERATUR.md`](auftraege/AUFTRAG_GEMINI_R3R4_LITERATUR.md) (P4).

**Nachtrag K4 (08.12., C):** Im Wortmodell sind Gruppenfärbungen `χ(w) = g_{w_1} ⋯ g_{w_k}` genau die Mengen `S ∋ 1`, `|S| = q`, mit `S·b·S = G` für jedes `b ∈ G`; dann `p(q) ≥ |G|`. Abelsch ist das die Summenfaser (`≤ q(q+1)/2`), nicht abelsch ist bis `q² − q + 1` Platz. `S_3` leistet es für `q = 3` nicht (von Hand). Die Suche ist Teil A2 des Rechenauftrags.

**Ergänzungen nach Rückmeldung von ChatGPT (Justus, 08.12.):** (1) Neuer kleiner Theorieauftrag [`AUFTRAG_R3_RS_RATIONAL.md`](auftraege/AUFTRAG_R3_RS_RATIONAL.md) (P6), Zeugenfilter §2.6. (2) P2 trennt den gemeinsamen Grenzübergang `t = t(q)` vom iterierten (`q` fest, `t → ∞`). (3) P3: Negative Rechenbefunde an kleinen Fällen sind Befunde für diese Fälle, keine asymptotische Methodengrenze; die Abbruchregel von P3 in der Tabelle oben gilt in dieser Fassung („als Negativsatz festhalten“ nur mit gleichmäßigem Beweis). (4) Keine Einreichungsfrist; Ausschöpfung der aussichtsreichen Ansätze hat Vorrang, in begrenzten Einzelaufträgen mit unabhängiger Gegenlese.

**Nachtrag C7 REDEI-STEPANOV (08.12., Einschätzung Claude, D; nichts gerechnet).** Eingabe für P5, kein eigener Auftrag. Pro: Die Frage ist die richtige (Kopplung mehrerer Projektionen desselben Arrays), und die Methode erfasst Vielfachheiten, nicht nur Trefferzahlen. Kontra: (i) Das Rédei-Polynom lebt davon, dass alle Projektionen Linearformen derselben zwei Koordinaten sind; in einem beliebigen Array sind die Spalten unabhängige Funktionen der Zeilen. (ii) Die naheliegende Ersatzbrücke, das Indikatorpolynom von `A` über `F_q^n`, liefert die Trefferzahlen der Flächen als Koeffizienten, aber nur modulo der Charakteristik, und die Beziehungen zwischen den Koeffizienten verschiedener Spaltenpaare sind die Verträglichkeit der Randsummen, also vermutlich genau die Lochbudgets. (iii) Für nichtlineare MDS-Codes ist dieselbe Brücke seit langem offen (Tafel R4, Untergrenze). Zeugenfilter für P5, in dieser Reihenfolge: (1) In der Rang-Klasse gibt es ein gemeinsames Polynom (die maximalen Minoren von `(T_i u_{b_i})_i`); die Beziehung ausschreiben, die es zwischen Projektionen erzwingt, und mit RG(c) vergleichen. (2) Negativkontrolle an nicht algebraischen Arrays aus der Tabelle (wie [`UEBERGANG_TQ.md`](UEBERGANG_TQ.md) §3.7): Verletzen sie die Beziehung, ist sie ein Klassensatz und keine Kopplung für beliebige CAs. Literatur aus dem Gedächtnis (Szőnyi; Szőnyi–Weiner, Resultantenmethode), Prüfung in P4 Frage 4.

## 5. Reproduktion und Laufprotokoll (Pflichtfelder nach `AGENTS.md` §2)

| Feld | `IDEEN-R3R4-ZEUGEN` | `IDEEN-R3R4-POLYCHROM` |
|---|---|---|
| Datum / Phase | 07.12.2026, Fernziel R3/R4 | 07.12.2026, Fernziel R3/R4 |
| Ziel | Zeugenfilter C2, C3, C4, G1, G2 (keine Zielzelle `CA(N; t, k, v)`; Rang-Arrays `q ≤ 8`, `n ≤ 7`) | `M_k(q)` im Wortmodell, `q = 2, 3, 4` |
| Modus | vollständige Aufzählung, exakte Arithmetik über `F_s`; lokale Suche (Teil E) | SAT (python-sat 1.9.dev26, CaDiCaL 1.5.3; Gegenprobe Glucose 4, MiniSat 2.2) |
| Parameter, Seed | im Skript fest (`random.Random`) | Konfliktbudget 400.000 je Instanz |
| Hardware | Cloud-Container, 1 Thread | wie links |
| Laufzeit | 18 s; Wiederholung byte-gleich | 41 s |
| Durchsatz | entfällt (kein Zugzähler; Teil E: 730 Stichproben, 3.500 Züge) | entfällt |
| Bestwert | Teil E: 45, 169, 565, 100, 478 | `M_3(3) = M_4(3) = 6`; `M_4(4) ≥ 10` |
| Belegart | Rechnung exakt; Überdeckung im Skript geprüft (nicht mit `verifiers/`, keine Arrays abgelegt) | Löseraussage ohne Zertifikat; unlösbarer Fall mit drei Lösern; „offen“ = Budget erreicht, kein Befund |

```
python3 scripts/fernziel/ideen/r3r4_zeugen.py    > docs/fernziel/ideen/r3r4_zeugen.txt     # sha256 db7cca72abd33fb3bc477c090d16c29cb71fe5e2ca19b89ca62a637b4e73ac34
python3 scripts/fernziel/ideen/r3r4_polychrom.py > docs/fernziel/ideen/r3r4_polychrom.txt  # braucht python-sat; die Zeile "Gegenprobe" wurde getrennt angefuegt
```

```
HANDOVER
branch: claude/ideen-r3r4-1207   commit: siehe PR
target: Sammlung und Bewertung der R3/R4-Ideen (UEBERGABE_R3R4 §5.3–5.4); keine Zielzelle
live_record: entfällt
run_log (letzte 3): R1-OBEN-EMPIRIE-ABSCHLUSS | IDEEN-R3R4-ZEUGEN | IDEEN-R3R4-POLYCHROM
gate_status: sha256sum -c verifiers/SHA256SUMS 3/3; git diff main -- verifiers/ leer
files: 9 neu / 2 geaendert (STATUS.md, docs/RUN_LOG.md) / geschuetzte Pfade: leer
deviations: Chattext von ChatGPT (C4) nur inhaltlich wiedergegeben, nicht woertlich abgelegt; lokale Suche n = 7 nicht konvergiert;
  SAT-Faelle (3,5,6), (3,6,6), (4,3,13), (4,4,11) im Budget offen; G6 (RS ueber F_{s^2}) nicht gerechnet; Budget: 18 s + 41 s Erstlauf, 36 s Repro
unverified: K1 Starrheit (C, Beweis Claude); Kriterium C4(a) (C, Beweis Claude + Rechnung); K3 Wortmodell (C); K2 (D, Literatur aus dem
  Gedaechtnis); C4(b),(c) (C, ohne Beweistext); §3.2 (D); Chancen in §1 (D)
repro: siehe Befehle oben; r3r4_zeugen.txt sha256 db7cca72…ac34
decision_question: §4 Nr. 1–5. P2: Formel |A_T| − q^t ≥ (3 − o(1)) q^{t−1} − M(T), Vorhersage Klassenkonstante in [1, 3], Tabellenwert entfällt.
  P3: p(q) ≤ q² − q + 1, Vorhersage offen (p(3) ∈ {5, 6}), Vergleich Summenfaser 5 / 9.
```
