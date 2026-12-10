> **Claude-Antwort**
>
> - Modell: claude-fable-5-2
> - Datum: 10.12.2026, 21:17
> - Batch: Auftrag claude:msgbatch_01UPz6Y5P8GDnv6LCgqyR5i6, abgegeben 10.12.2026, 20:09, fertig 10.12.2026, 20:14
> - Eingelesene Dateien: speichert die Bridge nicht (siehe Abgabe-Meldung)
> - Tokens: Eingabe 90.634 · Ausgabe 72.202 (davon Denken 61.030)
> - Geschätzte Kosten (Batch, 50 % des Standardpreises, Stand 05.12.2026): ~1,81 US-$ (Eingabe 90.634 × 4 $/M, Ausgabe inkl. Denken 72.202 × 20 $/M; Preisstand 05.12.2026); Schätzung der Bridge, Anthropic liefert keine Kosten
> - Denkstufe: high (effort)
> - Datenregel: laut Anthropic kein Training; Batch: Eingabe und Ergebnis bis 29 Tage ab Abgabe gespeichert (markierte Inhalte bis 2 Jahre); kein ZDR
> - stop_reason: end_turn

---

# Lemma Z für geradeneinfache Arrays: nicht bewiesen. Exakte Identitäten mit Typtermen, eine Preisformel und die genaue Stelle

**Ergebnis.**
- **Ziel nicht erreicht.** Für geradeneinfache Arrays habe ich weder `d = ω(q^{q−2})` noch ein Gegenbeispiel.
- **Beweis (Teilfrage 1):** C1, C2, Bilanz, Lemma E und die Satz-L-Zählung gelten als exakte Identitäten mit Typtermen (C1\*, C2\*, B\*, E\*, L\*). Alle fünf stimmen an den Rohdaten von `q = 5` auf die Einheit.
- **Befund zu Satz L (Beweis):** Eine Ungleichung `Σ_F (3m_F − q)(q − 2m_F + 1) ≤ Θ` gibt es, aber `Θ` hat drei Teile. Der reine Typterm ist bei `q = 5` negativ, er würde die Ungleichung verschärfen. Das Hindernis sind die zwei Strukturterme: ungleiche Partner und `D ≠ 2`.
- **Beweis (Teilfrage 2, Satz P):** `d·(2J·m̃/T̄ − q² − q + 1) = (q−1)B + n₀`, mit `T̄` = wertgewichteter mittlerer Typ. Typüberschuss kostet also Überschuss, bei fester Flächengröße `m̃`. Ohne Bedingung: `d ≥ (1 − 4/q)·T̄·q^{q−2}`.
- **Beweis (Äquivalenz):** `d = O(q^{q−2})` gilt genau im Fenster `T̄ = O(1)`, `m̃ = Ω(q)`, `n₀ = O(q^{q+1})`. Lemma Z für geradeneinfache Arrays ist gleichwertig dazu, dass dieses Fenster leer ist.
- **Die verlangte Dichotomie gilt nur halb.** „Typmasse groß ⇒ `ω`“ ist bewiesen, aber erst ab `Ψ/V → ∞`. „Typmasse klein ⇒ Satz L“ ist nicht bewiesen und scheitert an zwei getrennten Stellen (§2.3).

Alles ist Handrechnung in einem Durchgang, ohne Code und nicht gegengelesen.

**Lesebasis.** Mitgeschickt und gelesen:
- N0_MECHANISMUS (ganz);
- Gegenlese N0_MECHANISMUS (ganz);
- LEMMA_E_MESSUNG (ganz, mit Rohausgabe);
- TEILPERM_ROBUST (ganz);
- KERN_BELEGUNG (ganz, benutzt §2);
- THEOREMS (benutzt §4).

Zwei Hinweise:
- Ein „Lemma C“ steht in ROBUST §2 nicht. Ich gehe von C1^w und C2^w aus ROBUST §1.2–§1.3 aus.
- K2_INSELN (Satz I, Identität ★) und SATZ_E (K3′) lagen nicht bei. Die Satz-I-Technik habe ich deshalb nicht versucht. Meine Bilanz habe ich nicht mit der Normierung von K3′ im Register abgeglichen.

## 0. Rahmen und Bezeichnungen

`S ⊂ [q]^{q+2}` ist lochfrei und geradeneinfach, sonst nichts. Dann ist jede Fläche eine Teilpermutation mit `1 ≤ m_F ≤ q`.

- **Schwer** heißt `m_F ≥ 2`, ohne `ε`. Das ist `D_TP` der Messung.
- `D(ℓ)`, `λ(ℓ)` wie bisher. `s(ℓ) = q − 1 − λ(ℓ)` ist eine ganze Zahl und darf negativ sein. **Aktiv** heißt `D(ℓ) ≥ 1`.
- `θ(ℓ) = Σ_{x ∈ ℓ∖S, t(x) ≥ 3} (t(x) − 2)`; ebenso `Θ(P)` für eine Ebene.
- `Ψ = Σ_{x: t ≥ 3} binom(t(x) − 1, 2)`.
- `V = Σ_{x: t ≥ 2} (t(x) − 1)` ist der Gesamtwert.
- `T̄ = Σ_{x: t≥2} t(t−1) / V = 2 + 2Ψ/V` ist der wertgewichtete mittlere Typ.
- `m̃ = Σ_F m_F(m_F−1) / (Jd)`, mit `Σ_F (m_F − 1) = Jd`.

## 1. Teilfrage 1: die Identitäten mit Typtermen

### 1.1 C1\*, C2\*, Bilanz

**C1\*. Status: Beweis.**
- `κ` belegt: `n₀(κ) = 0` und `n₁(κ) = s(κ) + θ(κ)`.
- `ℓ` leer: `n₁(ℓ) + 2n₀(ℓ) = s(ℓ) + θ(ℓ)`.

**Beweis.** Die Projektion aus ROBUST C1^w braucht nur Geradeneinfachheit.
1. *Belegt mit `p`:* `Σ_{x∈κ∖p} (t(x) − 1) = λ(κ)`. Mit `Σ_j n_j = q − 1` folgt `Σ_{j≥2} n_j = λ − θ`, also `n₁ = q − 1 − λ + θ`.
2. *Leer:* `Σ_{x∈ℓ} (t(x) − 1) = 1 + λ(ℓ)`. Also `Σ_{j≥2} n_j = 1 + λ + n₀ − θ` und `n₁ = q − 1 − λ − 2n₀ + θ`. ∎

Insbesondere ist `λ(ℓ) ≤ q − 1 + θ(ℓ)`. Die Schranke `D ≤ 2` aus (R) fällt, sobald eine Gerade einen Punkt vom Typ `≥ 3` trägt.

**C2\*. Status: Beweis.** Für jede Ebene `P`:

`Σ_c ε_{Q_c(P)} = q(q − m_P) − n₁(P) − 2n₀(P) + Θ(P)`.

**Beweis.** Wie ROBUST C2^w: `Σ_{x∈P∖S} t(x) = 2m_P(q−1) + q(q − m_P) + Σ_c ε_{Q_c}`, bei `q² − m_P` leeren Punkten. Also `Σ_{x∈P∖S} (t − 2) = Σ_c ε_{Q_c} − q(q − m_P)`. ∎

**Folge G. Status: Beweis.** Mit `ε_{Q_c(F)} ≥ m_F − 1` gilt `Θ(F) ≥ q(2m_F − q − 1) + n₁(F) + 2n₀(F)`. Die Schranke `m_F ≤ (q+1)/2` wird zu `m_F ≤ (q+1)/2 + Θ(F)/(2q)`. Bei `q = 5` braucht jede der 250 Flächen mit `m = 4` also `Θ(F) ≥ 10`; das ist je Fläche nicht gemessen.

**Zellidentität und B\*. Status: Beweis.**
- Ein leerer Punkt vom Typ `t` ist Zelle von genau `binom(t,2)` Flächen. Also `Σ_F m_F(m_F−1) = Σ_x binom(t(x), 2)`.
- `Σ_{x∉S} (t(x) − 1) = (q−1)B + (q²+q−1)d`. Das ist die Bilanz aus dem Auftrag.
- Aus `binom(t,2) − (t−1) = binom(t−1, 2)`, was bei `t = 0` den Wert 1 gibt, folgt

**(B\*)** `Σ_F m_F(m_F−1) = (q−1)B + (q²+q−1)d + n₀ + Ψ`, und `V = (q−1)B + (q²+q−1)d + n₀`.

### 1.2 Lemma E exakt

**Lemma E\*. Status: Beweis.** Für jedes geradeneinfache `S` gilt

`Σ_{κ belegt} D(κ)·n₁(κ) + Y = Σ_{ℓ leer, D≥1} n₁(ℓ)`.

Dabei ist `Y ≥ 0` die Zahl der Paare `(x, ℓ)` mit: `ℓ` leer und aktiv, `x ∈ ℓ` vom Typ 1, und die von `κ_x` und `ℓ` aufgespannte Fläche ist ein Singleton.

In Spielraumform, mit C1\*:

`Σ_κ D(κ)(s(κ) + θ(κ)) + 2Σ_{ℓ leer, D≥1} n₀(ℓ) + Y = Σ_{ℓ leer, D≥1} (s(ℓ) + θ(ℓ))`.

**Beweis.** Die Injektion `(x, F) ↦ (x, ℓ)` aus Lemma E benutzt nur, dass `x` Typ 1 hat; die Typbedingung an andere Punkte geht nicht ein. Ihr Bild sind genau die Zielpaare, deren aufgespannte Fläche schwer ist: Diese Fläche enthält den Punkt von `κ_x`, und bei `m ≥ 2` liegt `(x, F)` in der Quelle. ∎

Lemma E gilt also in der `n₁`-Form unverändert für alle geradeneinfachen Arrays. Verloren geht nur die Gleichsetzung von `n₁` mit `s`.

### 1.3 Satz L exakt

Setze für eine schwere Fläche `F` und eine Gerade `ℓ ⊂ F`: `σ_F = q − 2m_F + 1` und `ξ_F(ℓ) = λ(ℓ) − 2(m_F − 1)`. Das ist die Abweichung vom Fall „genau ein gleich großer Partner“. Weiter:

- `L = Σ_F (3m_F − q)·σ_F`;
- `Θ_typ = Σ_{ℓ leer, D≥1} θ(ℓ) − Σ_{κ belegt} D(κ)θ(κ)`;
- `Θ_part = Σ_F [ Σ_{κ⊂F belegt} ξ_F(κ) − ½·Σ_{ℓ⊂F leer} ξ_F(ℓ) ]`;
- `Θ_D = Σ_{ℓ leer, D≥1} (1 − D(ℓ)/2)·s(ℓ)`.

**Satz L\*. Status: Beweis.**

`L + 2Σ_{ℓ leer, D≥1} n₀(ℓ) + Y = Θ_typ + Θ_part + Θ_D`.

**Beweis.** Seien `A = Σ_κ D s` und `C = Σ_{ℓ leer, D≥1} s`.
1. `A = Σ_F Σ_{κ⊂F belegt} (σ_F − ξ_F(κ)) = Σ_F 2m_F σ_F − Σ_F Σ_κ ξ_F(κ)`.
2. Schreibe `s(ℓ) = (D/2)·s + (1 − D/2)·s`. Dann ist `Σ_ℓ (D/2)s(ℓ) = ½·Σ_F Σ_{ℓ⊂F leer} (σ_F − ξ_F(ℓ))`, also `C = Σ_F (q − m_F)σ_F − ½·Σ_F Σ_ℓ ξ_F(ℓ) + Θ_D`.
3. Somit `A − C = L − Θ_part − Θ_D`. E\* sagt `A − C + 2Σn₀ + Y = Θ_typ`. ∎

**Folgen. Status: Beweis.**
- **L\*.a.** Unter der Kernstruktur (`D ∈ {0,2}`, gleich große Partner) ist `Θ_part = Θ_D = 0`, und es bleibt `L + 2Σn₀ ≤ Θ_typ`. Das ist die im Auftrag gesuchte Form.
- **L\*.b (Vorzeichen des Typterms).** Hat `x` Typ `t ≥ 3`, so hat jede der `t` belegten Geraden durch `x` mindestens `D ≥ t − 1`, denn die Flächen zu den anderen belegten Richtungen haben `x` als Zelle. Also

  `Θ_typ ≤ Σ_{x: t≥3} (t − 2)(q + 2 − t²)`.

  Punkte mit `t ≥ √(q+2)` verschärfen die Ungleichung. Nur Typen `3 ≤ t < √(q+2)` können sie lockern.
- **L\*.c.** Unter der Kernstruktur ist `t ≤ 3` (aus `D ≥ t − 1`), und `L + 2Σn₀ ≤ (q − 7)·n₃`.

**Lesart.** Hohe Typen stören Satz L nicht über `Θ_typ`. Sie stören ihn, weil C1\* dann `D ≥ 3` und ungleiche Partner zulässt. Damit entfällt D^rob, und `Θ_part + Θ_D` wird groß.

### 1.4 Prüfung an `q = 5`

Alle Zahlen stammen aus der Rohausgabe (`emptyPointTypes`, `heavyTP`, `lineStats`, `activeTriples`) oder sind daraus von Hand summiert. **Status: Beweis (Handrechnung an Messwerten).**

| Identität | Rechnung | passt |
|---|---|---|
| Zellidentität | `Σ m(m−1) = 24750 + 31500 + 3000 = 59250`; `Σ binom(t,2) = 23500 + 23250 + 11250 + 1250 = 59250` | ja, auch je Typ |
| Bilanz | `Σ(t−1) = 23500 + 15500 + 5625 + 500 = 45125 = 12500 + 29·1125` | ja |
| B\* | `Ψ = 7750 + 5625 + 750 = 14125`; `45125 + 0 + 14125 = 59250` | ja |
| C1\* belegt, summiert | `Σs = 4·29750 − 118500 = 500`; `Σθ = Σ_x t(t−2)₊ = 40125`; Summe `40625 = n₁` | ja |
| C1\* leer, summiert | `Σs = 4·79625 − 117750 = 200750`; `Σθ = Σ_x (7−t)(t−2)₊ = 43000`; Summe `243750` | ja |
| C2\*, über alle Ebenen | `J·Σ(t−2) = 21·(−28750) = −603750`; `q²Jd − qJ(qB − N) = 590625 − 1194375` | ja |
| E\* | `45125 + Y = 113750`, also `Y = 68625` | `Y` nicht direkt gezählt |
| L\* | `L = 24750 + 0 − 3500 = 21250`; `Θ_typ = 43000 − 197375 = −154375`; `Θ_part = 178875`; `Θ_D = 65375`; `21250 + 68625 = 89875 = −154375 + 178875 + 65375` | ja |
| L\*.b | Schranke `−15500 − 33750 − 6750 = −56000 ≥ −154375` | ja |

Zu den Zwischenwerten:
- `Σ_κ Dθ = 45125 − A = 45125 + 152250 = 197375`.
- Aus `activeTriples`: `Σ_κ Dλ = 484250` und `Σ_{ℓ leer} Dλ = 372250`. Die Kontrolle `4·83000 − 484250 = −152250 = A` passt.
- `Θ_part = 484250 − 4·59250 − 186125 + 117750`.
- `Θ_D` ist direkt aus den Tripeln der leeren Geraden summiert.
- Die 1.250 inaktiven belegten Geraden tragen `5000 = 1250·4` Typ-1-Punkte, wie C1\* mit `λ = 0` verlangt.
- Der Typüberschuss leerer Geraden (43000) liegt ganz auf aktiven Geraden (`113750 − 70750`).

Dass die Quelle `Σ_κ D n₁ = 45125` gleich `V` ist, ist ein Zufall dieses Arrays und keine Identität: Bei `q = 3` steht 0 gegen 120.

## 2. Teilfrage 2: kostet Typüberschuss Überschuss?

### 2.1 Die Preisformel

**Satz P. Status: Beweis.** Für jedes geradeneinfache lochfreie `S` gilt

`d·(2J·m̃/T̄ − q² − q + 1) = (q−1)B + n₀`.

**Beweis.** `Jd·m̃ = Σ_F m_F(m_F−1) = Σ_x binom(t,2) = V·T̄/2`, und `V = (q−1)B + (q²+q−1)d + n₀`. ∎

**Folgen. Status: Beweis.**
- **P.a.** Bei fester Flächengröße `m̃` wächst `d` mit `T̄`. Wirksam ist nur `m̃/T̄`: Eine Zelle vom Typ `t` in einer Fläche der Größe `m` zählt wie eine Typ-2-Zelle in einer Fläche der Größe `2m/t`.
- **P.b.** Die Klammer ist positiv. Weglassen von `−(q²+q−1)` gibt

  `d ≥ (q−1)q^q·T̄ / ((q+1)(q+2)·m̃) ≥ (1 − 4/q)·q^{q−1}·T̄/m̃ ≥ (1 − 4/q)·T̄·q^{q−2}`,

  die letzte Stufe wegen `m̃ ≤ q`.
- **P.c.** Mit `m_F ≤ q`: `d ≥ 2((q−1)B + n₀ + Ψ)/(q³ + q² + 2)`. Das verallgemeinert die untere Hälfte von Lemma N um den Term `Ψ`.
- **P.d.** Gegenüber Satz O gewinnt P.b erst bei `T̄ > 3,02/(1 − 4/q)`. Bei `T̄ = 2` gibt P.b nur die Konstante 2.

**Prüfung bei `q = 5`.** `T̄ = 118500/45125 ≈ 2,626` und `m̃ = 59250/23625 ≈ 2,508`. `2Jm̃/T̄ = V/d = 45125/1125 ≈ 40,11`; minus 29 bleibt `11,11`, und `1125·11,11 = 12500 = (q−1)B`. Ohne Typüberschuss (`T̄ = 2`, gleiches `m̃`) wäre `d = 12500/23,67 ≈ 528`. Mehr als die Hälfte des Überschusses dieses Arrays ist also der Preis seiner hohen Typen bei gegebenem `m̃`.

### 2.2 Das Fenster

**Satz F. Status: Beweis.** Für eine Folge geradeneinfacher lochfreier Arrays (`q → ∞`) sind gleichwertig:
1. `d = O(q^{q−2})`;
2. `T̄ = O(1)`, `m̃ = Ω(q)` und `n₀ = O(q^{q+1})`.

Genauer: Aus `d ≤ Cq^{q−2}` und `q ≥ 5` folgt `T̄ ≤ C/(1 − 4/q)`, `m̃ ≥ (2/C)(1 − 4/q)·q` und `n₀ + Ψ ≤ (C/2)(q+1)(q+2)q^{q−1}`.

**Beweis.**
- *1 ⇒ 2:* P.b gibt `T̄ ≤ C/(1−4/q)` und `m̃ ≥ (1 − 4/q)·q·T̄/C`, mit `T̄ ≥ 2`. Aus B\* und `m_F ≤ q` folgt `n₀ + Ψ ≤ qJd`.
- *2 ⇒ 1:* Bei `T̄ ≤ T` und `m̃ ≥ εq` ist die Klammer in Satz P mindestens `(ε/T)q³ − q² − q + 1`, also `d = O(q^{q−2}) + O(n₀/q³)`. ∎

**Dichotomie. Status: Beweis.**
- **D1.** `T̄ → ∞`, gleichwertig `Ψ/V → ∞`, erzwingt `d = ω(q^{q−2})`.
- **D2.** Bei `T̄ = O(1)` ist `d = ω(q^{q−2})` gleichwertig zu `m̃ = o(q)` oder `n₀ = ω(q^{q+1})`.

**Reduktion. Status: Beweis (der Gleichwertigkeit); die Aussage selbst ist offen.** Lemma Z für geradeneinfache Arrays ist gleichwertig zu:

**(Z\*)** Für feste `T`, `ε > 0` gibt es für große `q` kein geradeneinfaches lochfreies `S` mit `T̄ ≤ T`, `m̃ ≥ εq` und `n₀ ≤ T·q^{q+1}`.

Gegenüber Lemma R ist neu: Die Typmasse geht als eine Zahl `T̄ = 2 + 2Ψ/V` ein, und die Gleichung ist exakt. Die robuste Klasse ist der Rand `T̄ = 2`.

### 2.3 Warum kleine Typmasse nicht zu Satz L zurückführt

**Status: Beweis der Abhängigkeiten; die Lücken sind offen.**

1. **D^rob ist punktweise.** Es braucht `λ(ℓ) ≤ q − 1` auf jeder Geraden. C1\* gibt nur `λ ≤ q − 1 + θ(ℓ)`. Ein einziger Punkt vom Typ 3 auf einer Geraden erlaubt dort `D = 3`. Eine Fassung von D^rob, die kleine Typmasse im Mittel verträgt, habe ich nicht. Die Gleichheitskette `Σ D(D−1) ≤ Σ D` verträgt keinen Fehlerterm, ohne dass Würfel mit `h ≥ 2` wieder auftreten.
2. **Auch `Ψ = 0` ist offen.** Unterhalb von (R) ist Lemma Z schon in der robusten Klasse offen (N0_MECHANISMUS §4). Ein Schluss „Typmasse klein ⇒ Satz L“ träfe selbst im besten Fall nur Arrays, deren schwere Flächen alle in (R) liegen. Satz F verlangt aber nur `m̃ ≥ (2/C)q`, und das liegt für `C ≥ 6` unter `q/3`.
3. **Folge G hilft nicht.** Flächen über `(q+1)/2` erzwingen Typüberschuss in ihrer Ebene, aber nicht auf ihren Zellen: Der äußere Typ darf sich auf wenige Punkte sammeln. Beispiel: `q + 1` volle Flächen durch eine belegte Gerade; dann haben nur die `q − 1` Punkte dieser Geraden hohen Typ. Für `εq ≤ m_F ≤ (q+1)/2` erzwingt keine der Identitäten Typmasse.
4. **Alle Zählungen sind dieselbe Identität.** C1\*, C2\*, B\* und Satz P sind Summen der Typidentität je Gerade, wie schon in ROBUST §1.3. Zusätzliche Information hat nur E\*, weil es die Richtung der belegten Geraden benutzt.
5. **Wo E\* leer wird.** Auf gesättigten belegten Geraden (`n₁ = 0`) verschwindet die linke Seite. Bei `q = 5` tragen die 28.500 aktiven belegten Geraden im Mittel `35625/28500 = 1,25` Typ-1-Punkte von 4 möglichen; 11.125 haben `s < 0`.

**Die genaue Stelle. Status: offen.** Zu zeigen wäre (Z\*). Dafür fehlt eine Ungleichung, die keine Summe der Typidentität ist und die Flächengröße an die Verteilung von `D` koppelt. In L\* heißt das: eine obere Schranke für `Θ_part + Θ_D` durch `L` und Typterme. Bei `q = 5` ist `Θ_part + Θ_D = 244250` gegen `L = 21250`. Zwei Unterfälle:
- **`T̄ = 2`, unterhalb von (R):** gesättigte oder gemischte Geraden mit `D ≥ 3`, wie in N0_MECHANISMUS §4.
- **`2 < T̄ ≤ C`:** dasselbe, dazu Punkte vom Typ `3 ≤ t < √(q+2)`, die `Θ_typ` positiv machen können.

Ob (Z\*) wahr ist, weiß ich nicht; ich halte es für wahr (**Vermutung**), weil alle periodischen Vergleichsfälle bei `ω(q^{q−2})` liegen.

**Messvorschlag (klein, nicht gerechnet).** An jedem Tabellenarray `T̄`, `m̃`, `n₀` ausgeben, dazu `Y`, `Θ_typ`, `Θ_part`, `Θ_D` direkt zählen und L\* prüfen. Bei `q = 5` zusätzlich `Θ(F)` je Fläche mit `m = 4` gegen Folge G.

## 3. Teilfrage 3: nicht geradeneinfache Arrays (nur die Stelle)

**Status: Beweis für die drei Feststellungen; sonst nicht bearbeitet.** Sei `a(ℓ) = |S ∩ ℓ|`.
- **Bilanz.** Eine Gerade mit `a` Punkten hat `q − a` leere Punkte statt `a(q−1)`. Also `Σ_{x∉S} (t − 1) = (q−1)B + (q²+q−1)d − q·Σ_ℓ (a(ℓ) − 1)₊`. Bei `q = 4`: `2364 − 4·15 = 2304`, und gemessen ist `−6 + 1941 + 312 + 57 = 2304`.
- **Flächen.** Jede Fläche durch eine mehrfach belegte Gerade ist keine Teilpermutation. Bei `q = 4`: `15·5 = 75`, gleich der gemessenen Zahl der Nicht-TP-Flächen. Keine Fläche enthält also zwei Doppelgeraden.
- **Wo es bricht.** Die Zellidentität und C1\* setzen voraus, dass jede belegte Querrichtung von genau einem Punkt stammt und dass Zellen über `m_F` gezählt werden. Für Nicht-TP-Flächen muss das Gitter `a_F × b_F` an die Stelle von `m_F` treten, wie in Lemma R. Satz P ist dafür nicht formuliert. Die Injektion von E\* bleibt auf TP-Flächen und einfach belegten Geraden gültig.

## 4. Tabelle

| Teilfrage | Ergebnis | Status | was fehlt |
|---|---|---|---|
| 1, C1\*, C2\* | `n₁ (+2n₀) = s + θ` je Gerade; `Σ_c ε = q(q−m) − n₁ − 2n₀ + Θ` je Ebene | Beweis | Gegenlese |
| 1, B\* | `Σm(m−1) = (q−1)B + (q²+q−1)d + n₀ + Ψ` | Beweis | – |
| 1, E\* | `Σ_κ D·n₁ + Y = Σ_{ℓ leer aktiv} n₁`; gilt ohne Typbedingung | Beweis | `Y` direkt zählen |
| 1, L\* | `L + 2Σn₀ + Y = Θ_typ + Θ_part + Θ_D`; `Θ_typ ≤ Σ(t−2)(q+2−t²)` | Beweis | – |
| 1, Prüfung `q = 5` | alle Identitäten passen; `Ψ = 14125`, `Y = 68625`, `Θ = (−154375, 178875, 65375)` | Beweis (Handrechnung an Messwerten) | Codeprüfung |
| 2, Preis | Satz P; `d ≥ (1−4/q)·T̄·q^{q−2}` | Beweis | – |
| 2, Dichotomie | `T̄ → ∞ ⇒ ω`; `d = O(q^{q−2})` ⟺ Fenster `T̄ = O(1)`, `m̃ = Ω(q)`, `n₀ = O(q^{q+1})` | Beweis | – |
| 2, „Typmasse klein ⇒ Satz L“ | nicht bewiesen; D^rob ist punktweise, und `Ψ = 0` unter (R) ist selbst offen | offen | mittelwertfeste Fassung von D^rob; Bereich unter (R) |
| 2, Lemma Z geradeneinfach | gleichwertig zu (Z\*); weder bewiesen noch widerlegt | offen | Schranke für `Θ_part + Θ_D` |
| 3 | Bilanzkorrektur `−q·Σ(a−1)₊`; `(q+1)` Nicht-TP-Flächen je Doppelgerade; Gitterfassung fehlt | Beweis / offen | Satz P mit `a_F × b_F` |

**Für die Gegenlese.** Tragend sind fünf Stellen:
1. C1\*: die Umrechnung `Σ_{j≥2} n_j = λ − θ` (belegt) und `= 1 + λ + n₀ − θ` (leer).
2. B\*: `binom(t,2) − (t−1) = binom(t−1,2)`, mit Wert 1 bei `t = 0`; und „Typ `t` ist Zelle von genau `binom(t,2)` Flächen“.
3. E\*: Das Bild der Injektion sind genau die Zielpaare mit schwerer aufgespannter Fläche.
4. L\*, Schritt 2: die Zerlegung `s = (D/2)s + (1 − D/2)s`. Dazu L\*.b: `D(κ) ≥ t − 1` auf jeder belegten Geraden durch einen Punkt vom Typ `t`.
5. Satz P und Satz F: `Jd·m̃ = V·T̄/2`, und die Abschätzung `q(q−1)/((q+1)(q+2)) ≥ 1 − 4/q`.

Als Rechenkontrolle genügt, `Y`, `Θ_typ`, `Θ_part`, `Θ_D`, `Ψ`, `T̄`, `m̃` am `CA(4250; 5, 7, 5)` direkt zu zählen und mit §1.4 zu vergleichen.
