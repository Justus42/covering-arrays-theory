> **Claude-Antwort**
>
> - Modell: claude-fable-5-2
> - Datum: 11.12.2026, 10:31
> - Batch: Auftrag claude:msgbatch_01VXh8mzFQnXxN5qoo1tfgb6, abgegeben 11.12.2026, 10:08, fertig 11.12.2026, 10:20
> - Eingelesene Dateien: speichert die Bridge nicht (siehe Abgabe-Meldung)
> - Tokens: Eingabe 65.404 · Ausgabe 105.425 (davon Denken 96.981)
> - Geschätzte Kosten (Batch, 50 % des Standardpreises, Stand 05.12.2026): ~2,37 US-$ (Eingabe 65.404 × 4 $/M, Ausgabe inkl. Denken 105.425 × 20 $/M; Preisstand 05.12.2026); Schätzung der Bridge, Anthropic liefert keine Kosten
> - Denkstufe: high (effort)
> - Datenregel: laut Anthropic kein Training; Batch: Eingabe und Ergebnis bis 29 Tage ab Abgabe gespeichert (markierte Inhalte bis 2 Jahre); kein ZDR
> - stop_reason: end_turn

---

# Weg 4: Lemma Z über alle Farben gemeinsam – nicht erreicht, Konstante 2

Datei: `claude/R3_TQ_WEG4_FABLE.md`

**Ergebnis.**
- **Lemma Z ist auf Weg 4 nicht bewiesen.** Die Abbruchregel greift: Heraus kommt `d ≥ (2 − o(1))·B/q²`, also weniger als Satz O.
- **Grund:** Die `q` Schichten zusammen sind wieder `S`. Die Fehlfarbenbilanz bei festem `i` ist exakt `Σ_a h_a = n₀ + n₁^{(i)}`, und über alle `i` summiert ist sie K3′. Das ist der fünfte Weg, der an einer exakten Identität endet.
- **Teilfrage 1:** Punkte 1–3 der Ausgangslage stimmen. Punkt 3 ist unten exakt gemacht (Lemma F).
- **Teilfrage 2:** Die drei vorgeschlagenen Ansätze fallen nach Übersetzung zusammen. Bushs Taubenschlag gilt als exakte Identität auf jeder leeren Geraden und hat deshalb keinen Spielraum.
- **Teilfrage 3:** Zwei Aussagen sind formal schwächer als KV-H und reichen für Z (KV-U, KV-L). Eine dritte ist von KV-H unabhängig und zu Z gleichwertig (Z-D, Schwellenform von Lemma R). Alle drei sind offen.

Alles ist Handrechnung in einem Durchgang, ohne Code und nicht gegengelesen.

## 0. Notation

- `S ⊆ [q]^{q+2}` lochfrei, `|S| = B + d`, `J = binom(q+2, 2)`.
- `D(x)` ist die Menge der Richtungen `j`, deren Gerade durch `x` einen Punkt von `S` enthält; `t(x) = |D(x)|`.
- `n_r` ist die Zahl der `x ∉ S` mit `t(x) = r`. `V = Σ_{x∉S} (t(x) − 1)_+` und `V₃ = Σ_{t≥3} (t − 2)·n_t`.
- `P₁` = Zahl der belegten Geraden minus `(q+2)B`, also `0 ≤ P₁ ≤ (q+2)d`.
- K3′ in dieser Schreibweise: `V = (q−1)B + n₀ + qP₁ − (q+1)d`. Ich habe das aus `Σ_{x∉S} t(x) = q·(belegte Geraden) − (q+2)|S|` nachgerechnet.
- Bei festem `i`: `c(y) ⊆ [q]` ist die Farbmenge von `y ∈ [q]^{q+1}`, leer genau für `y ∉ A`. Für eine Gerade `ℓ` ist `w(ℓ) = Σ_{z∈ℓ} |c(z)| ≥ 1` die Punktzahl der `{i,j}`-Fläche von `S` über `ℓ`.

## 1. Prüfung der Ausgangslage (Teilfrage 1)

**Punkt 1. Status: Beweis.** Korrekt.
- `Σ_ℓ (|A∩ℓ| − 1) = δ = |A| − B` je Orientierung.
- Höchstens `(q+1)δ` Geraden sind keine Singletons.
- `|P| ≥ B − d − 2qδ ≥ B − (2q+1)d`.

**Punkt 2. Status: Beweis.** Korrekt, mit einer Präzisierung zu „generisch".
- Für eine 2-Fläche `F` des `A`-Raums sei `c_F = Σ_a |T_a ∩ F|`. Je Orientierung gilt exakt `Σ_F (c_F − q) = d`.
- Also sind je Orientierung höchstens `d` der `b = B/q` Flächen keine einfarbig besetzten Regenbogen-Permutationen. Im Fenster ist das ein Anteil `≤ C₀/q`, nicht `C₀/q²`.
- Der exakte Fall in dieser Sprache: Bei `d = 0` ist jedes `T_a` perfekt und überdeckt `A ∖ T_a` im Abstand 1. Das widerspricht dem Abstand 2 von `A`. Dies ist Bush für `t = q` und gilt für jedes `q ≥ 2`.

**Punkt 3. Status: Beweis (neu).** Die Formel stimmt in erster Ordnung. Exakt lautet sie so.

**Lemma F.** Sei `N_a(y)` die Zahl der Punkte von `T_a` im Ball um `y`, `Γ(y)` die Menge der Farben im Ball und `R(y) = Σ_a (N_a(y) − 1)_+` die Zahl der Wiederholungen.
1. `Σ_a h_a = Σ_y (q − |Γ(y)|)`.
2. Für `y ∉ A`: `q − |Γ(y)| = R(y) − 1 − Σ_j (w(ℓ_j(y)) − 1)`.
3. Für `y ∈ A`: `q − |Γ(y)| = q − |c(y)| − Σ_j (w(ℓ_j(y)) − |c(y)|) + R(y)`.
4. Summiert, mit `W₁ = Σ_ℓ (|A∩ℓ| − 1)·w(ℓ)` und `W₂ = Σ_ℓ (q − |A∩ℓ|)·(w(ℓ) − 1)`:
   - Anteil von `A`: `(q−1)|A| − (d − δ) − W₁ + R_A`.
   - Anteil von `A^c`: `R_{A^c} − |A^c| − W₂`.
   - `W₁ + W₂ = (q²−1)d + (q+1)δ`, also `Σ_a h_a = Σ_y R(y) − q²d`.

*Beweis.* `Σ_a N_a(y) = |Γ(y)| + R(y)` und `Σ_a N_a(y) = Σ_j w(ℓ_j(y)) − q·|c(y)|`. Für `W₁ + W₂` wird `Σ_ℓ w(ℓ) = (q+1)(B+d)` und `Σ_ℓ |A∩ℓ| = (q+1)|A|` eingesetzt. ∎

**Lesart.**
- Die Korrekturen `W₁` und `W₂` sitzen genau auf den Geraden mit `|A∩ℓ| ≥ 2` oder `w(ℓ) ≥ 2`, also auf den schweren `{i,j}`-Flächen von `S`.
- Der Term `(q−1)|A|` der Ausgangslage ist eine obere Schranke für den Anteil von `A`. Der wahre Wert liegt zwischen `(q−1)|P|` und `(q−1)|A|`.
- Punkt 4 ist die Summe der Ballidentitäten `E_a = q²s_a + h_a` über `a`. Bei festem `i` enthält die Fehlfarbenbilanz also nichts außer dieser Identität.
- Punkt 2 ist Bushs Taubenschlag punktweise: `q+1` Nachbarn, `q` Farben, also `R(y) ≥ 1` für jedes `y ∉ A`, auch wenn Farben fehlen.

## 2. Wörterbuch: Fehlfarben sind Typen

**Lemma W1. Status: Beweis (neu).** Für `x = (y, a)` gilt `y ∈ H_a` genau dann, wenn `x ∉ S` und `D(x) ⊆ {i}`. Mit `n₁^{(i)}` = Zahl der `x ∉ S` mit `D(x) = {i}` folgt:

- `Σ_a h_a^{(i)} = n₀ + n₁^{(i)}`.
- `Σ_i Σ_a h_a^{(i)} = (q+2)n₀ + n₁ = q·[(q−1)B + n₀ + d − P₁] + V₃`.

*Beweis.* Ein Punkt von `T_a` im Ball um `y` ist ein Punkt von `S` auf einer Geraden durch `x` mit Richtung `≠ i`, oder `x` selbst. Die zweite Zeile folgt aus `n₀ + n₁ + n_{≥2} = (q²−1)B − d`, `V = n_{≥2} + V₃` und K3′. ∎

KV1 ist in dieser Sprache die Ungleichung `n₁^{(i)} ≥ (q−1)|P_i|`.

**Lemma W2 (Leergeraden-Identität). Status: Beweis.** Sei `λ` eine leere Gerade der Richtung `i` und `β_j(λ)` die Zahl der `x ∈ λ` mit `j ∈ D(x)`. Dann ist `β_j(λ) ≥ 1` für jedes `j ≠ i` und

`Σ_{x∈λ} (t(x) − 1) = 1 + Σ_{j≠i} (β_j(λ) − 1)`.

*Beweis.* Die Fläche `λ + L_j` enthält einen Punkt von `S`, und er liegt auf der `j`-Geraden genau eines `x ∈ λ`. Es gibt `q+1` Richtungen `j ≠ i` und `q` Punkte auf `λ`. ∎

Das ist die Geradenform von Lemma Y.4, hier ohne die Annahme `K = 0`.

**Folgen (Beweis).**
- Jede leere Gerade trägt einen Punkt vom Typ `≥ 2`. Die Menge `S⁺ = {x : t(x) ≥ 2}` trifft also jede Gerade von `[q]^{q+2}`, und `n_{≥2} ≥ (q−1)B − d`.
- `S⁺` ist die in allen `q+2` Koordinaten symmetrische Fassung von `A`: Aus „`A` ist fast lateinisch in `[q]^{q+1}`" wird „`S⁺` ist fast lateinisch in `[q]^{q+2}`".
- Über alle leeren Geraden summiert entsteht nichts Neues. Beide Seiten sind Kombinationen von `Σ t`, `Σ binom(t,2)` und der Zahl belegter Geraden. Die Gleichung reduziert sich auf `Σ_{x∉S} t(x) = q·(belegte Geraden) − (q+2)|S|`, also auf K3′.

## 3. Die drei Ansätze aus Teilfrage 2

### 3.1 Bushs Zählbeweis, robust

**Status: Beweis (nur Konstante).**
- Bushs Zählung um einen Punkt ist die Flächenform von W2: Jede Singleton-Fläche `F` hat `Σ_{x∈F∖S} (t(x) − 1) ≥ q − 1`.
- Der Preis entsteht erst bei der Umrechnung. Ein Punkt vom Typ `≥ 2` ist Gitterpunkt einer schweren Fläche, und eine Fläche mit `m_F` Punkten hat höchstens `q·(m_F − 1)` Gitterpunkte außerhalb `S`.
- Also `V ≤ qJd`, und mit K3′:

  `d ≥ ((q−1)B + n₀ + qP₁)/(qJ + q + 1) = (2 − o(1))·B/q²`.

- Gleichheit verlangt volle Permutationsflächen (`m_F = q`), deren Gitterpunkte alle Typ genau 2 haben. Diesen Fall kann die Zählung nicht ausschließen.

### 3.2 Farbklassen als Fast-Transversalen

**Status: Beweis für die Bilanz; kein Argument darüber hinaus gefunden.**
- Die einzige Bedingung, die die Regenbogenbilanz an eine einzelne Fläche `F` des `A`-Raums stellt, ist `Σ_a (|T_a ∩ F| − 1) = c_F − q`. Wie sich der Überschuss auf die Farben verteilt, bleibt frei.
- Eine einzige Farbe darf den ganzen Überschuss einer Fläche tragen. Mit `m` Punkten in Permutationslage bedient sie `m(m−1)` Punkte `y ∉ A` zum Preis `m − 1`. Das ist derselbe Wechselkurs wie in 3.1.
- Nicht geprüft habe ich Paritätsargumente nach Art des Δ-Lemmas für Transversalen. Sie brauchen eine Gruppenstruktur auf `A`, die hier nicht vorausgesetzt ist.

### 3.3 Mittelung über alle `i`

**Status: Beweis (nur Konstante).**
- Die gemittelte Bilanz ist die zweite Zeile von W1, also K3′.
- Setzt man KV1 für jedes `i` dagegen, folgt `V₃ + (2q³ + 3q² − 2q − 2)·d ≥ 2(q−1)B + 2n₀ + qP₁`.
- Das ergibt höchstens die Konstante 1, und `V₃` steht auf der falschen Seite.

### 3.4 Abbruch und genaue Stelle

- **Konstante:** 2 (bei 3.3 höchstens 1). Beides liegt unter Satz O.
- **Was Weg 4 anders machen sollte und nicht tut:** KV1 hatte die Kopplung der Farben schon verbraucht und ein Objekt in einer Dimension weniger übrig gelassen. Nimmt man alle Farben wieder zusammen, hat man `S` zurück, mit einer ausgezeichneten Koordinate.
- **Die Stelle:** W2 ist exakt und lokal. Jede leere Gerade braucht eine Wiederholung und bekommt sie. Zwischen Bedarf und Überschuss steht nur der Wechselkurs `v(F)/(m_F − 1) ≤ min(m_F, q)`, und die Farbkopplung begrenzt ihn nicht.
- **Was fehlt:** eine obere Schranke für den Anteil von `V`, den Flächen mit `min(α_F, β_F) ≥ εq` tragen. Das ist Lemma R und dieselbe Lücke wie bei der Fremdlast in MK §2.4.

## 4. Teilfrage 3: Aussagen, die genügen würden

`H(T)` sei die Lochmenge eines kurzen Arrays `T ⊆ [q]^{q+1}`. „Unabhängig" heißt paarweise Hammingabstand `≥ 2`.

### 4.1 KV-U: unabhängige Löcher

**Aussage (offen).** Für festes `C₀` und lochfreies `T` mit `s ≤ C₀b/q²` hat jede unabhängige Teilmenge von `H(T)` Größe `o(qb)`.

- **KV-H ⇒ KV-U** ist trivial.
- **KV-U ⇒ Z. Status: Beweis.** `P ∖ T_a` ist unabhängig, liegt in `H_a` und hat mindestens `(q − 1 − 2C₀ − o(1))·b` Punkte, wenn man die Farbe mit `s_a ≤ d/q` wählt.
- **Wo es echt schwächer ist:** Bei der Sternersetzung liegen die Löcher `c + u·e_∞` zu je `q − 1` auf einer Geraden. Eine unabhängige Lochmenge hat dort höchstens `|R| = s/(q−1)` Punkte.
- Bei der Schnitt-Reparatur habe ich die Lochstruktur nicht nachgesehen.
- Eine Zählung erster Ordnung, die unabhängige Löcher besser beschränkt als alle Löcher, habe ich nicht gefunden. W2 gibt je leerer Geraden nur „Löcher ≤ Typüberschuss", und das ist auch bei einem Loch je Gerade verträglich.

### 4.2 KV-L: lateinische Hülle

**Aussage (offen).** Für feste `C₀, C₁` gibt es für große `q` kein Paar `(T, P)` mit:
1. `T` ist lochfrei und `s ≤ C₀b/q²`.
2. `P` ist unabhängig und `|P| ≥ qb − C₁b`.
3. `|T ∖ P| ≤ C₁b/q`.
4. Kein Punkt von `P` hat außer sich selbst einen Punkt von `T` im Abstand `≤ 1`. Insbesondere ist `P ∖ T ⊆ H(T)`.

- **KV-U ⇒ KV-L ⇒ Z. Status: Beweis.** Für die zweite Folgerung liefert die Markov-Wahl aus KV-A eine Farbe mit `s_a ≤ 3d/q` und `|T_a ∖ P| ≤ 3(2q+2)d/q`. Dann erfüllt `(T_a, P)` die Bedingungen 1–4 mit `C₁ = 7C₀` (für `q ≥ 6`).
- **Inhalt:** Eine Farbklasse eines fast lateinischen Hyperwürfels kann nicht billig alle 2-Flächen treffen. Das ist genau die Information, die Weg 4 über KV-H hinaus hat, als Aussage über ein einziges Objekt.

**Exakter Spezialfall Z-T (offen).** Sei `L ⊆ [q]^{q+1}` lateinisch (genau ein Punkt je Gerade) und `T ⊆ L` lochfrei. Dann ist `|T| − b = ω(b/q²)`. Z-T allein reicht nicht für Z, weil `A` nicht exakt lateinisch sein muss.

**Prüfstein dazu.**
- Minimales `|T|` in Z-T für `q = 3, 4` exakt rechnen.
- **Periodischer Rang-4-Fall. Status: Skizze.** Für `T = Λ^{-1}(W) ⊆ L = {u·x = 0}` liegt `W` in einer Hyperebene `H`, die keine Spalte enthält. `W` muss in `H ≅ AG(3,q)` alle Geraden blockieren, deren Richtung von den `q+1` normierten Spaltenpunkten bestimmt wird.
- Sind diese Punkte komplanar, bestimmen sie alle Richtungen ihrer Ebene. Mit Jamison bzw. Brouwer–Schrijver folgt `|W| ≥ q(2q−1)`, also `s ≥ (1 − 1/q)·b`.
- Der nicht komplanare Fall ist offen. Ob die Schranke für Kegel `W(T) ⊆ H` aus dem Korang-4-Bau ihn abdeckt, habe ich nicht geprüft.

### 4.3 Z-D: Schwellenform von Lemma R

Sei `V^dick_ε` der Anteil von `V` auf Flächen mit `min(α_F, β_F) ≥ εq`.

**Lemma. Status: Beweis.** Flächen mit `min(α_F, β_F) < εq` haben `v(F) ≤ εq·(m_F − 1)`. Im Fenster `d ≤ C₀B/q²` gilt deshalb

`V^dick_ε ≥ (1 − εC₀/2 − O(1/q))·(q−1)B`.

**Aussage Z-D (offen, gleichwertig zu Z).** Für jedes `C₀` gibt es `ε < 2/C₀` und `c > 0` mit `V^dick_ε ≤ (1 − εC₀/2 − c)·(q−1)B` im Fenster. Mit `ε = 1/C₀` heißt das: Es genügt zu zeigen, dass Flächen mit `min(α_F, β_F) ≥ q/C₀` weniger als die Hälfte aller Punkte vom Typ `≥ 2` liefern. Diese Aussage hängt nicht an KV-H.

### 4.4 Einordnung

- Kette: KV-H ⇒ KV-U ⇒ KV-L ⇒ Z ⟺ Z-D.
- KV-U und KV-L sind Aussagen, keine Methoden. Einen Angriff darauf habe ich nicht.
- Synthese §10 sagt: Schwere Flächen und viele Löcher treten in den bekannten Familien getrennt auf. Ein billiges Array braucht in ≥ `q/3` Schichten beides zugleich, dazu die lateinische Hülle aus KV-L.

## 5. Tabelle

| Teil | Ergebnis | Status | was fehlt |
|---|---|---|---|
| 1, Punkte 1–2 | bestätigt; nichtexakte Flächen `≤ d` je Orientierung | Beweis | – |
| 1, Punkt 3 | Lemma F: `Σ_a h_a = Σ_y R(y) − q²d`, Korrekturen `W₁`, `W₂` | Beweis (neu) | Gegenlese |
| 2, Lemma W1 | `Σ_a h_a^{(i)} = n₀ + n₁^{(i)}`; Summe über `i` ist K3′ | Beweis (neu) | Gegenlese |
| 2, Lemma W2 | Leergeraden-Identität; `S⁺` trifft jede Gerade | Beweis | – |
| 2, robuster Bush | `d ≥ (2 − o(1))·B/q²` | Beweis (nur Konstante) | – |
| 2, Mittelung mit KV1 | höchstens Konstante 1, `V₃` auf der falschen Seite | Beweis (nur Konstante) | – |
| 2, Ziel `d/(B/q²) → ∞` | nicht erreicht | offen | Schranke für `V^dick_ε` |
| 3, KV-U ⇒ KV-L ⇒ Z | Folgerungen bewiesen | Beweis; Aussagen offen | Beweis oder Gegenmodell |
| 3, Z-D | gleichwertig zu Z, Schwelle `1 − εC₀/2` | Beweis der Schwelle; Aussage offen | – |
| 3, Z-T Rang 4, komplanar | `s ≥ (1 − 1/q)·b` | Skizze | Gegenlese, allgemeiner Fall |

**Tragende Stellen für die Gegenlese.**
1. Lemma F.4: `W₁ + W₂ = (q²−1)d + (q+1)δ`.
2. Lemma W1: `D(x) ⊆ {i}` ist die richtige Übersetzung von „Loch", und die Umformung zu `q·[(q−1)B + n₀ + d − P₁] + V₃`.
3. §2, letzte Folge: Die Summe von W2 über alle leeren Geraden reduziert sich auf die Identität erster Momente.
4. §3.1: `α_Fβ_F − m_F ≤ q(m_F − 1)` auch für `m_F > q`.
5. §4.2: Bedingung 4 für `(T_a, P)` und die Konstante `C₁ = 7C₀`.
6. §4.3: `v(F) ≤ εq(m_F − 1)` für Flächen mit `min(α_F, β_F) < εq`.

**Empfehlung.** Weg 4 schließen und parken wie in Synthese §10 vorgesehen. Als Abschlussvermutung würde ich KV-L neben KV-H stellen: Sie ist schwächer, betrifft ein einzelnes Objekt und benutzt genau das, was Weg 4 zusätzlich weiß. Wenn noch gerechnet wird, dann Z-T für `q = 3, 4` und der nicht komplanare Rang-4-Fall.
