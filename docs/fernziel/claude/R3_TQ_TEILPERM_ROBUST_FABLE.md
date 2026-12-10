> **Claude-Antwort**
>
> - Modell: claude-fable-5-2
> - Datum: 10.12.2026, 15:59
> - Batch: Auftrag claude:msgbatch_01AzDbMtH7aBS5wkptZuMNJK, abgegeben 10.12.2026, 15:29, fertig 10.12.2026, 15:40
> - Eingelesene Dateien: speichert die Bridge nicht (siehe Abgabe-Meldung)
> - Tokens: Eingabe 90.429 · Ausgabe 91.746 (davon Denken 79.201)
> - Geschätzte Kosten (Batch, 50 % des Standardpreises, Stand 05.12.2026): ~2,20 US-$ (Eingabe 90.429 × 4 $/M, Ausgabe inkl. Denken 91.746 × 20 $/M; Preisstand 05.12.2026); Schätzung der Bridge, Anthropic liefert keine Kosten
> - Denkstufe: high (effort)
> - Datenregel: laut Anthropic kein Training; Batch: Eingabe und Ergebnis bis 29 Tage ab Abgabe gespeichert (markierte Inhalte bis 2 Jahre); kein ZDR
> - stop_reason: end_turn

---

# Lemma Z in `𝔓^rob(ε)`: nicht bewiesen, nicht widerlegt; für `ε > 1/3` bleibt der starre Kern, sein Preis ist offen

**Ergebnis.**
- **Ziel nicht erreicht.** Für `𝔓^rob(ε)` habe ich weder `d = ω(q^{q−2})` noch einen Bau mit `d = O(q^{q−2})`.
- **Beweis:** (C1), (C2) und Lemma M gelten wörtlich in gewichteter Form, (C1) und (C2) sogar als exakte Identitäten. Die Bilanz gibt exakt `mittleres w(p) = q − 1 + (q²d + n₀)/N`.
- **Beweis:** Das gewichtete Würfelmoment ist nur die gewichtete Summe von (C2), und (C2) die Summe von (C1). Alle Zählungen bis zur Würfelebene stammen aus einer Typidentität; neu ist jeweils nur die Ganzzahligkeit.
- **Beweis (Satz D^rob):** Gilt `3(m_F − 1) > q − 1` für alle schweren Flächen (etwa `ε > 1/3 + 2/(3q)`), so überlebt der starre Kern mit schwankendem `m_F` und `k(p)`:
  - Jede Gerade liegt in 0 oder 2 schweren Flächen.
  - Jeder 3-Würfel hat 0 oder genau eine schwere Fläche je Orientierung, alle drei gleich groß.
  - `G_u` ist für jeden Punkt `u` eine Vereinigung von Kreisen, und es gibt Zentrumspermutationen.
  - Das Dreieck ist nicht mehr erzwungen, nur Kreise.
- **Beweis (Bruch darunter):** Für `ε ≤ 1/4` gibt es lokale 3-Würfel der Klasse mit zwei schweren Flächen je Orientierung (Doppel-Dreibein). Satz D gilt dort nicht.
- **Beweis (Satz Aff):** Im starren Bereich kostet ein affiner Kern `d > q^{q−1}(q−1)/3` und verlangt gerades `q`. Das ist keine Aussage über nichtaffine Kerne.
- **Genaue Stelle:** §2.3. Der starre Bereich reduziert sich auf eine Frage (Q) über Geradenfamilien in `[q]^{q+1}`. Ohne Teilbarkeit habe ich dort nur `≥ 2^{q−1}` schwere Flächen je Richtung; nötig wäre `ω(q^{q−2})`.

Alles ist Handrechnung in einem Durchgang, kein Code, nicht gegengelesen.

**Lesebasis.** Nur die mitgeschickten Dateien:
- TEILPERM_GLOBAL (ganz) und Gegenlese TEILPERM (§0–§6, Anhang nur die Tabellen);
- LEMMA_Z (§0, §1.1, §2.1–§2.3, §3.3, §4);
- FAST_VOLL (§1.3–§1.5);
- K2_INSELN (Satz I);
- THEOREMS §4 und Übergabe 11.12.

VIERWÜRFEL lag nicht bei; ich benutze daraus nichts außer dem in der Gegenlese ausgeschriebenen Typargument.

## 0. Bezeichnungen und die zwei Prüfungen

- `n = q+2`, `B = q^q`, `J = binom(q+2,2)`, `N = |S| = B + d`. `t(x)` ist die Zahl belegter Geraden durch `x`.
- Für eine Gerade `ℓ`: `D(ℓ)` ist die Zahl schwerer Flächen durch `ℓ`, `λ(ℓ) = Σ_{F⊃ℓ schwer}(m_F − 1)`.
- Für `p ∈ S`: `k(p)` ist die Zahl schwerer Flächen durch `p`, `w(p) = Σ_{F∋p schwer}(m_F − 1) = ½Σ_a λ(p + L_a)`.
- `G_u` wie in TEILPERM, für jeden Punkt `u ∈ [q]^n`.
- Im 3-Würfel `Q`: `ε_Q = |S∩Q| − q`; `h_o(Q)` ist die Zahl schwerer Flächen der Orientierung `o`.
- `n_t` ist die Zahl leerer Punkte vom Typ `t`; `n_t(ℓ)`, `n_t(P)` entsprechend auf einer Geraden oder Ebene.

**Prüfung 1 (Geradeneinfachheit). Status: Beweis.** Trägt `ℓ` zwei Punkte, so hat jede Fläche `F ⊃ ℓ` mindestens zwei Punkte, ist nach (i) schwer und nach (ii) Teilpermutation. Eine Teilpermutation hat keine zwei Punkte auf einer Geraden. ∎

**Prüfung 2 (leere Punkte haben Typ `≤ 2`). Status: Beweis.** Hat ein leeres `x` belegte Geraden in Richtung `a` und `b`, so liegen deren Punkte in `x + L_a + L_b`. Die Fläche ist schwer, `x` ist eine leere Zelle, und (iii) verbietet eine dritte belegte Gerade. ∎

**Zusatz. Status: Beweis.** Die obere Schranke `m_F ≤ (q+1)/2` in (ii) folgt aus (i), (iii) und der Teilpermutationslage (§1.3). Sie ist keine eigene Annahme.

## 1. Teilfrage 1: was überlebt

### 1.1 Bilanz

**Lemma B. Status: Beweis.** In `𝔓^rob(ε)` gilt

`Σ_{F schwer} m_F(m_F − 1) = (q−1)B + (q²+q−1)d + n₀`, also `(1/N)Σ_p w(p) = q − 1 + (q²d + n₀)/N`.

**Beweis.**
1. `n₀ + n₁ + n₂ = q²B − N`.
2. Es gibt `(q+2)N` belegte Geraden mit je `q−1` leeren Punkten: `n₁ + 2n₂ = (q+2)(q−1)N`.
3. Jeder Punkt vom Typ 2 ist Zelle genau einer schweren Fläche, und jede Zelle ist leer vom Typ 2. Also `n₂ = Σ m_F(m_F−1)`.
4. Aus 1 und 2: `n₂ − n₀ = (q²+q−1)N − q²B`. Mit `Σ_p w(p) = Σ_F m_F(m_F−1)` folgt beides. ∎

**Folgen. Status: Beweis.**
- Der mittlere gewichtete Grad liegt strikt über `q − 1`. Das ist die Antwort auf die erste Frage in Teilfrage 1.
- Mit `m̃ = Σm_F(m_F−1)/Σ(m_F−1) ≤ (q+1)/2` und `Σ(m_F−1) = Jd` gilt `d·(Jm̃ − q² − q + 1) = (q−1)B + n₀`. Also `d ≥ (q−1)q^q/((q+1)²(q+2)/4 − q² − q + 1)`, das ist `(4 − o(1))q^{q−2}`. Mehr gibt die Bilanz nicht.
- Unter `d ≤ Cq^{q−2}` ist `Σ_p k(p) = Σ_F m_F ≤ (C/2 + o(1))N`. Ein positiver Anteil aktiver Punkte (`k(p) ≥ 1`) folgt daraus nicht. Aus `w(p) ≤ (q+2)(q−1)/2` folgt nur ein Anteil `≥ 2/(q+2)`.

### 1.2 (C1) gewichtet

**Lemma C1^w. Status: Beweis.**
- `ℓ` belegt: `λ(ℓ) = n₂(ℓ) ≤ q − 1`.
- `ℓ` leer: `λ(ℓ) = n₂(ℓ) − n₀(ℓ) − 1 ≤ q − 1`.

**Beweis.**
1. *Belegt mit `p`.* Jeder Punkt `y ≠ p` einer Fläche `ℓ + L_b` liegt auf der `b`-Geraden durch genau ein `x ∈ ℓ∖{p}`. Verschiedene `y` geben verschiedene Paare `(x,b)`. Also `Σ_{x∈ℓ∖p}(t(x) − 1) = λ(ℓ)`, und `t ≤ 2`.
2. *Leer.* Ebenso ist `Σ_{x∈ℓ} t(x) = Σ_{F⊃ℓ} m_F = q + 1 + λ(ℓ)`. Mit `n₀ + n₁ + n₂ = q` auf `ℓ` folgt die Formel. ∎

**Folgen. Status: Beweis.**
- `D(ℓ) ≤ K_ε := ⌊(q−1)/(⌈εq⌉ − 1)⌋` für jede Gerade.
- `G_p` hat Maximalgrad `≤ K_ε` und `k(p) ≤ (q+2)K_ε/2`.
- Ist `w(p) > q − 1`, so ist `G_p` kein Stern.

### 1.3 (C2) als Identität und das Würfelmoment

**Lemma C2^w. Status: Beweis.** Für jede Ebene `P` mit `m_P = |S∩P|` Punkten gilt

`n₁(P) + 2n₀(P) = q(q − m_P) − Σ_c ε_{Q_c(P)}`.

**Beweis.** Zähle `Σ_{x∈P∖S} t(x)`.
1. In der Ebene belegt jeder der `m_P` Punkte zwei Geraden mit je `q−1` leeren Punkten: `2m_P(q−1)`.
2. Außerhalb liegt jeder Punkt von `Q_c(P)∖P` auf der `c`-Geraden über genau einem leeren `x ∈ P`. Das gibt `Σ_c(q + ε_{Q_c} − m_P)`.
3. `2(q² − m_P)` minus die Summe aus 1 und 2 ist die rechte Seite. ∎

**Folgen. Status: Beweis.**
- Für schweres `F` ist `ε_{Q_c(F)} ≥ m_F − 1`. Also `q(m_F−1) ≤ q(q−m_F)`, das heißt `m_F ≤ (q+1)/2`.
- (C2) aus TEILPERM gilt wörtlich mit Überschüssen: `Σ_c(ε_{Q_c(F)} − (m_F−1)) ≤ q(q − 2m_F + 1)`.
- (C2) ist die halbe Summe von (C1) über die `2q` Geraden der Ebene.

**Würfelmoment. Status: Beweis.**
- *Gewichtet:* `Σ_Q ε_Q² ≤ (q/3)·Σ_F (m_F−1)(q−m_F)`. Das ist (C2), mit `m_F − 1` gewichtet und über `F` summiert, denn `Σ_F(m_F−1)Σ_c ε_{Q_c(F)} = 3Σ_Q ε_Q²`. Es enthält keine neue Information.
- *Zählfassung:* `Σ_Q (h₁h₂ + h₁h₃ + h₂h₃) ≤ (K_ε − 1)·Σ_Q (h₁ + h₂ + h₃)`. Beweis wie in TEILPERM §1.2: `Σ_ℓ D(D−1)` zählt geordnete Paare schwerer Flächen verschiedener Orientierung in einem Würfel, `Σ_ℓ D = 2Σ_Q(h₁+h₂+h₃)`, und `D ≤ K_ε`.
- Die `h_o(Q)` müssen jetzt nicht gleich sein; gleich ist nur `ε_Q` (W0.1).

**Lesart.** Der Gehalt des Moments im exakten Fall war die Ganzzahligkeit von `D`. Nur sie trägt weiter (§1.5).

### 1.4 Lemma M

**Lemma M^w. Status: Beweis.** Hat ein `r`-Würfel `U` (`r ≥ 3`) in jeder Orientierung genau eine schwere Fläche, so gehen alle durch einen Punkt `z`, alle haben dieselbe Größe `m`, und `(r−1)(m−1) ≤ q − 1`.

**Beweis.** Lemma S benutzt nur W0.1 und „Überschuss liegt auf Nichtsingletons“; beides gilt. Der Würfel `F_{ij} + L_c` enthält als schwere Flächen genau `F_{ij}`, `F_{ic}`, `F_{jc}`, also sind ihre Überschüsse gleich `ε_Q`. Die Gerade `z + L_a` liegt in `r−1` schweren Flächen; C1^w schließt. ∎

### 1.5 Satz D im Bereich (R)

**Bereich (R):** `3(m_F − 1) > q − 1` für jede schwere Fläche. Das gilt für `ε > 1/3 + 2/(3q)`.

**Satz D^rob. Status: Beweis.** In `𝔓^rob(ε)` mit (R) gilt:

1. Jeder 3-Würfel hat entweder keine schwere Fläche oder genau eine je Orientierung, und diese drei sind gleich groß.
2. Jede Gerade liegt in 0 oder 2 schweren Flächen.
3. Für jeden Punkt `u ∈ [q]^n` ist `G_u` eine disjunkte Vereinigung von Kreisen.
4. Zu jeder schweren Fläche `F ∥ {i,j}` und jedem `c` gibt es genau eine schwere `{i,c}`- und eine schwere `{j,c}`-Fläche in `Q_c(F)`. Die Abbildungen `c ↦ β_c`, `c ↦ α_c` sind bijektiv; die `q` Zentren stehen in Permutationslage.
5. Für `p ∈ S` ist `m_F` längs jedes Kreises von `G_p` konstant. Aktive Punkte haben `k(p) ≥ 3` und `w(p) > q − 1`.
6. Kein `r`-Würfel mit `r ≥ 4` hat genau eine schwere Fläche je Orientierung.

**Beweis.**
1. *Trichotomie.* Jede schwere Fläche hat Überschuss in `((q−1)/3, (q−1)/2]`. Hat eine Orientierung in `Q` genau eine schwere Fläche, so ist `ε_Q ≤ (q−1)/2 < 2(q−1)/3`, und keine Orientierung hat zwei. Also sind in jedem Würfel alle `h_o = 0`, alle `= 1` oder alle `≥ 2`.
2. *Zählung.* (R) und C1^w geben `D ≤ 2`, also `Σ_ℓ D(D−1) ≤ Σ_ℓ D`, das heißt `Σ_Q [h₁h₂ + h₁h₃ + h₂h₃ − h₁ − h₂ − h₃] ≤ 0`.
3. Der Summand ist 0 bei „alle 0“ und „alle 1“. Bei „alle `≥ 2`“ ist `h_ah_b ≥ h_a + h_b`, der Summand also `≥ h₁+h₂+h₃ > 0`. Solche Würfel gibt es nicht. Gleiche Größe: alle drei Überschüsse sind `ε_Q`. Das ist Teil 1.
4. In Schritt 2 gilt damit Gleichheit, also `D(D−1) = D` für jede Gerade, das heißt `D ∈ {0, 2}`. Das ist Teil 2.
5. `deg_a(G_u) = D(u + L_a) ∈ {0,2}` gibt Teil 3.
6. *Teil 4.* Existenz und Eindeutigkeit kommen aus Teil 1. Gingen die schweren `{i,c}`- und `{i,c′}`-Flächen durch dieselbe `i`-Gerade von `F`, so wäre dort `D ≥ 3`. Also ist `c ↦ β_c` injektiv, `q` gegen `q`.
7. *Teil 5.* Aufeinanderfolgende Flächen eines Kreises teilen eine Gerade durch `p` und liegen in einem gemeinsamen Würfel. `k(p) ≥ 3`, weil Kreise Länge `≥ 3` haben.
8. *Teil 6.* Lemma M^w mit `(r−1)(m−1) ≤ q−1 < 3(m−1)`. ∎

**Was von Satz D nicht überlebt. Status: Beweis (der Abhängigkeit).** D.3 (Dreieck, jeder Flächenpunkt ist Zentrum) und D.4 (`m ≤ (q−1)/2`) benutzten `k = 3`. Mit freiem `k(p)` ist `G_p` ein Dreieck genau für `k(p) = 3`. Längere Kreise schließt das Argument nicht aus; ein lokales Hindernis gegen einen 4-Kreis habe ich nicht gefunden.

**Antwort auf die zweite Frage in Teilfrage 1.** Eine punktweise Fassung („`w(p)` knapp über `q−1` erzwingt Satz D an `p`“) gibt es mit diesem Beweis nicht. Der Schluss ist global: Er braucht `D ≤ 2` auf allen Geraden.

### 1.6 Unterhalb von (R)

**Satz (Doppel-Dreibein). Status: Beweis (Konstruktion, auf dem Dreibein aus LEMMA_Z §2.2).** Für `m₁, m₂ ≥ 2` mit `2m₁ + 2m₂ ≤ q` gibt es ein lochfreies `T ⊂ [q]³` mit folgenden Eigenschaften:
- Jede Fläche ist Singleton oder Teilpermutation.
- Jede Orientierung hat genau zwei schwere Flächen, der Größen `m₁` und `m₂`.
- Alle Zellen haben Würfeltyp 2.

**Bau.** Ein Dreibein der Größe `m` belegt je `2m` Werte in jeder Koordinate. Setze zwei Dreibeine auf disjunkte Wertblöcke und fülle die übrigen `q − 2m₁ − 2m₂` Werte diagonal. Die Zellprüfung des einzelnen Dreibeins bleibt gültig: Jede dort geprüfte Gerade hält zwei Koordinaten aus dem eigenen Block fest und kann vom anderen Block nicht getroffen werden. ∎

**Folge. Status: Beweis.** Für `ε ≤ 1/4` ist Teil 1 von Satz D^rob keine lokale Notwendigkeit, und Teile 2–4 haben keinen Beweis. Es bleiben nur §1.1–§1.4. Für `1/4 < ε ≤ 1/3` habe ich weder Beweis noch lokalen Zeugen (**offen**).

## 2. Teilfrage 2: der starre Kern und sein Preis

Alles in diesem Abschnitt steht unter (R).

### 2.1 Der Kern als Geradenfamilie

Fixiere eine Richtung `i` und setze `Λ = [q]^{q+1}` (alle Koordinaten außer `i`).
- Ein Punkt `x ∈ Λ` ist eine `i`-Gerade.
- Eine schwere Fläche `∥ {i,b}` ist eine achsenparallele Gerade der Richtung `b` in `Λ`.
- `𝓛_b` ist die Menge dieser Geraden, `𝓛 = ∪_b 𝓛_b`, und `T` ist die Menge der Punkte auf Geraden aus `𝓛`.

**Lemma G. Status: Beweis.**
1. Jeder Punkt von `Λ` liegt auf 0 oder 2 Geraden aus `𝓛`.
2. Zwei parallele Geraden aus `𝓛` unterscheiden sich in mindestens zwei Koordinaten.
3. Auf jeder Geraden aus `𝓛_b` haben die `q` Punkte paarweise verschiedene zweite Richtungen, also alle `q` Richtungen `≠ b`.
4. Der Graph `𝒢` (Ecken `𝓛`, Kanten `T`) ist `q`-regulär und überlagert `K_{q+1}`. Insbesondere ist `|𝓛_b| =: H′` für alle `b` gleich, und `|T| = q(q+1)H′/2`.
5. `𝒢` hat Taillenweite `≥ 6`.
6. `(q+1)H′ ≥ q·binom(q−1, ⌊(q−1)/2⌋) ≥ 2^{q−1}`.

**Beweis.**
1. Satz D^rob.2.
2. Sonst lägen zwei parallele schwere Flächen in einem 3-Würfel.
3. Zwei Punkte der Geraden mit gleicher zweiter Richtung `c` gäben zwei `c`-Geraden, die sich nur in Koordinate `b` unterscheiden; das widerspricht 2.
4. Aus 1 und 3.
5. In einem Kreis `v₁,…,v_r` mit Schnittpunkten `P_s = v_s ∩ v_{s+1}` ist `P_s − P_{s−1}` ein Vielfaches `≠ 0` des Einheitsvektors der Richtung `d_s` von `v_s`. Die Summe ist null, also kommt jede Richtung mindestens zweimal vor, und benachbarte Richtungen sind verschieden.
   - `r = 3` und `r = 5` sind damit unmöglich.
   - `r = 4` hat Muster `a,b,a,b`. Dann unterscheiden sich `v₁` und `v₃` nur in Koordinate `b`; das widerspricht 2.
6. Starte bei `v₀ ∈ 𝓛_b` und folge einer Richtungsfolge `d₁,…,d_r`, alle verschieden und `≠ b`. Die Endgerade `v_r` hat Richtung `d_r`. Sie weicht von `v₀` genau in den Koordinaten `d₁,…,d_{r−1}` ab, und ihre `b`-Koordinate bestimmt `d₁` nach 3. Verschiedene Tripel (`d₁`, Menge `{d₂,…,d_{r−1}}`, `d_r`) geben also verschiedene Geraden. Wähle `r − 2 = ⌊(q−1)/2⌋`. ∎

**Lesart.**
- Sechsecke mit Muster `a,b,c,a,b,c` sind erlaubt. Sie entsprechen den 4-Würfeln mit `h_W = 2` aus TEILPERM §1.5.
- Punkt 6 ist die einzige Zählung ohne Teilbarkeit, die ich habe. Sie ist um Größenordnungen zu schwach: Lemma Z verlangt `H′ = ω(q^{q−3})`.
- Die Bilanz gibt `H′ ≥ d/((q−1)/2)`, also `(8 − o(1))q^{q−3}`.

### 2.2 Affine Kerne sind teuer

**Satz Aff. Status: Beweis.** Sei `q` Primzahlpotenz, `[q] = 𝔽_q`, und für ein `i` sei jede Menge `T_b = ∪𝓛_b ⊂ 𝔽_q^{q+1}` ein affiner Unterraum. Dann ist `q` gerade, jedes `T_b` ist eine Hyperebene, `H′ = q^{q−1}`, und `d > q^{q−1}(q−1)/3`.

**Beweis.**
1. Wegen `d > 0` und W0.1 gibt es schwere Flächen mit Richtung `i`. Nach Lemma G.4 sind alle `T_b` nichtleer mit `|T_b| = qH′`.
2. `T_b ∩ T_c` ist die Menge der Punkte mit Richtungspaar `{b,c}`. Jede Gerade aus `𝓛_b` enthält genau einen solchen Punkt (G.3). Also `|T_b ∩ T_c| = |T_b|/q`, und `T_b` ist die disjunkte Vereinigung der `q` Mengen `T_b ∩ T_c`.
3. Jedes `T_b ∩ T_c` ist damit eine affine Hyperebene von `T_b`; `q` disjunkte Hyperebenen sind parallel. Mit `V_b` als Richtungsraum von `T_b` ist `V_b ∩ V_c =: W` von `b` und `c` unabhängig, und `e_b ∈ V_b∖W`.
4. In `Y = 𝔽_q^{q+1}/W` ist das Bild von `T_b` eine Gerade `g_b`, und `T_b` ist ihr volles Urbild. Die `q+1` Geraden schneiden sich paarweise in genau einem Punkt, und keine drei gehen durch einen Punkt (G.1).
5. Paarweise schneidende, nicht kopunktale Geraden liegen in einer Ebene. Die Bilder der `e_b` erzeugen `Y` und liegen im Richtungsraum dieser Ebene. Also `dim Y = 2`, `T_b` ist Hyperebene, `H′ = q^q/q`.
6. `q+1` paarweise nicht parallele Geraden in `AG(2,q)` ohne drei durch einen Punkt bilden mit der Ferngeraden ein duales Hyperoval. Das gibt es nur für gerades `q`.
7. `d = Σ_{F∥\{i,b\}}(m_F − 1) > H′(q−1)/3`. ∎

**Einordnung.**
- Das ist das Gegenstück zu K4 für den starren Kern: Affin-periodische Lagemengen liegen bei `d = Ω(q^q)`, weit über `q^{q−2}`.
- Der Satz sagt nichts über nichtaffine Kerne. Dort darf die Überlagerung „nicht kommutieren“, und nur G.6 begrenzt sie.

### 2.3 Die genaue Stelle

**Status: offen.**

1. **Bereich (R).** Lemma Z würde aus einem Nein auf folgende Frage folgen, die `S` nicht mehr enthält:

   **(Q)** Gibt es für große `q` eine Familie `𝓛` achsenparalleler Geraden in `[q]^{q+1}`, sodass jeder Punkt auf 0 oder 2 Geraden liegt, parallele Geraden Abstand `≥ 2` haben und `|𝓛_b| ≤ Cq^{q−3}` ist?

   - Bekannt: `|𝓛_b| ≥ 2^{q−1}/(q+1)` (G.6); affin `|𝓛_b| = q^{q−1}` und `q` gerade (Satz Aff).
   - Ein Ja auf (Q) wäre noch kein Array: Dazu kämen die belegten Kanten (je `m` auf jeder Geraden, verträglich über alle `i`) und die Typbedingung.
   - Die Vermutung „`𝔓₃` existiert nie“ aus TEILPERM kann ich auf (R) nicht übertragen. Mit freien Kreislängen ist die Struktur weniger eng.
2. **Warum Zählen nicht reicht.** C1^w, C2^w und das gewichtete Moment sind Summen derselben Typidentität (§1.3). Sie sind mit jeder Dichte von `𝓛` verträglich. Die Häufung (jede Gerade aus `𝓛_b` hat in jeder Koordinatenebene eine zweite im Abstand 2, aus D^rob.6) ist bei jeder Dichte erfüllbar, wie in TEILPERM §1.3.
3. **Ersatz für Satz P.** Habe ich nicht. Satz P fällt bei schwankendem `m_F`, `k(p)` ersatzlos weg; an seine Stelle tritt nur G.6.
4. **Unterhalb von (R).** Für `ε ≤ 1/4` gibt es nicht einmal den Kern (§1.6). Dort bleibt `c ≥ 4 − o(1)` aus der Bilanz. Nötig wäre eine Klassifikation der Würfel mit `h ≥ 2`, wie in TEILPERM §1.6.2.

## 3. Teilfrage 3

Nicht bearbeitet. Ein Hinweis ohne Beweis (**Vermutung**): Satz D^rob hängt an `D ≤ 2` auf jeder Geraden. Mit mittlerem Typ `T > 2` wird die Momentzählung nur zu „Würfel mit `h ≥ 2` sind selten“.

## 4. Kontrollen

**Status: Beweis (Handrechnung).**
- **Exaktes `𝔓₃`:** (R) gilt. D^rob.1, .2, .4, .6 sind D.1, D.2, D.5; mit `k(p) = 3` ist der Kreis ein Dreieck.
- **Bilanz:** Bei `m_F = m`, `k(p) = k` ist `Σ_p w(p) = k(m−1)N`; Lemma B wird zur Gleichung aus TEILPERM §0.
- **C2^w am Singleton:** `m_P = 1` gibt `Σ_c ε_{Q_c(P)} ≤ q(q−1)`. Am Paritätszeugen (`ε_Q = q² − q` in jedem Würfel) wäre das verletzt; er liegt nicht in der Klasse (Typ `q+2`).
- **(Q) bei `q = 2`:** `T = [2]³∖{000, 111}`, sechs Geraden, Sechseck. Jeder Punkt liegt auf zwei Geraden, parallele Geraden haben Abstand 2. `T_b = {x_c + x_e = 1}` ist Hyperebene, `q` gerade: Satz Aff. Das ist nur eine Kontrolle der Geradenstruktur; die Klasse ist bei `q = 2` leer.
- **Doppel-Dreibein `q = 8`, `m₁ = m₂ = 2`:** das Dreibein `q = 4` aus LEMMA_Z §4 auf den Werten `0..3` und um 4 verschoben auf `4..7`. Zehn Punkte; in jeder Orientierung zwei Flächen mit 2 Punkten, sechs Singletons.
- **Kleinste Fälle von (R):** `q = 5` und `q = 6` mit `m = 3`, `q = 7` mit `m = 4`.

## 5. Tabelle

| Teilfrage | Ergebnis | Status | was fehlt |
|---|---|---|---|
| 0, Prüfungen | Geradeneinfachheit aus (i), (ii); leere Punkte Typ `≤ 2` aus (iii); `m_F ≤ (q+1)/2` folgt | Beweis | – |
| 1, Bilanz | `Σm_F(m_F−1) = (q−1)B + (q²+q−1)d + n₀`; mittleres `w = q−1+(q²d+n₀)/N`; `d ≥ (4−o(1))q^{q−2}` | Beweis | – |
| 1, (C1) | `λ(ℓ) = n₂(ℓ)` (belegt), `= n₂(ℓ) − n₀(ℓ) − 1` (leer), beide `≤ q−1` | Beweis | – |
| 1, (C2) | `n₁(P) + 2n₀(P) = q(q−m_P) − Σ_c ε_{Q_c(P)}` für jede Ebene | Beweis | – |
| 1, Würfelmoment | gewichtet nur Summe von (C2); Zählfassung mit `K_ε` | Beweis | – |
| 1, Lemma M | wörtlich, mit gleicher Größe | Beweis | Fälle `h ≥ 2` |
| 1, Satz D | unter (R): `D ∈ {0,2}`, `h ≤ 1`, `G_u` Kreise, Zentrumspermutation; Dreieck und `m ≤ (q−1)/2` nicht erzwungen | Beweis | lokale Fassung; 4-Kreise |
| 1, unter (R) | Doppel-Dreibein für `ε ≤ 1/4`: lokal `h = 2` | Beweis (Konstruktion) | `1/4 < ε ≤ 1/3` |
| 2, Kern | Überlagerung von `K_{q+1}`, Taillenweite `≥ 6`, `(q+1)H′ ≥ 2^{q−1}` | Beweis | Faktor bis `q^{q−3}` |
| 2, affiner Kern | `q` gerade, `H′ = q^{q−1}`, `d > q^{q−1}(q−1)/3` | Beweis | nichtaffine Kerne |
| 2, Lemma Z in `𝔓^rob(ε)` | weder bewiesen noch widerlegt | offen | (Q) in §2.3; unter (R) Würfel mit `h ≥ 2` |
| 2, Ersatz für Satz P | keiner außer G.6 | offen | – |
| 3 | nicht bearbeitet | – | – |

**Für die Gegenlese.** Tragend sind fünf Stellen:
1. C2^w: die Zählung `2m_P(q−1)` in der Ebene und die Injektivität der äußeren Punkte.
2. D^rob, Schritte 1–4: die Trichotomie (braucht `m_F ≤ (q+1)/2` und (R)) und der Schluss von Gleichheit auf `D ∈ {0,2}`.
3. Lemma G.5, Fall `r = 4`, und G.6 (Injektivität der Endgeraden).
4. Satz Aff, Schritte 3 und 5.
5. Doppel-Dreibein: Die geprüften Geraden bleiben im eigenen Block.

**Endliche Fragen (Vorschlag, nicht gerechnet).**
- **F3:** (Q) für `q = 3` in `[3]⁴` und `q = 4` in `[4]⁵` per SAT: Gibt es Familien, und welches kleinste `|𝓛_b|`? Für `q = 4` ist `4³ = 64` der affine Wert. Ein kleinerer Zeuge wäre der erste nichtaffine Kern.
- **F4:** Zu einem Zeugen aus F3 für `q = 5` oder `6` (`m = 3`) die belegten Kanten suchen: je `m` Punkte auf jeder Geraden, mit Teilpermutation und Typ `≤ 2`, zunächst nur für ein `i`.
