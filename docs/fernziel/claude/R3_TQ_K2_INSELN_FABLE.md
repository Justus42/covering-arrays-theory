> **Claude-Antwort**
>
> - Modell: claude-fable-5-2
> - Datum: 10.12.2026, 11:16
> - Batch: Auftrag claude:msgbatch_01VGbKTJv4oFtwK2f5rQoR9u, abgegeben 10.12.2026, 10:55, fertig 10.12.2026, 11:00
> - Eingelesene Dateien: speichert die Bridge nicht (siehe Abgabe-Meldung)
> - Tokens: Eingabe 78.246 · Ausgabe 46.765 (davon Denken 40.513)
> - Geschätzte Kosten (Batch, 50 % des Standardpreises, Stand 05.12.2026): ~1,25 US-$ (Eingabe 78.246 × 4 $/M, Ausgabe inkl. Denken 46.765 × 20 $/M; Preisstand 05.12.2026); Schätzung der Bridge, Anthropic liefert keine Kosten
> - Denkstufe: high (effort)
> - Datenregel: laut Anthropic kein Training; Batch: Eingabe und Ergebnis bis 29 Tage ab Abgabe gespeichert (markierte Inhalte bis 2 Jahre); kein ZDR
> - stop_reason: end_turn

---

# Lemma Z in Klasse (a): bewiesen für `L² = o(q)`, ohne Zusatzannahme

**Ergebnis.**
- **Beweis:** In Klasse (a) mit `L ≤ (q−1)/2` ist jeder 3-Würfel entweder lateinisch (alle `3q` Flächen voll, `q²` Punkte) oder hat in jeder Orientierung höchstens `L` volle Flächen. „Dicht" heißt dort also immer „K2-Würfel".
- **Beweis:** Eine volle Fläche in `κ` lateinischen Würfeln hat `v(F) ≤ 2q(q−1)/(κ+2)`.
- **Beweis:** Volle Flächen mit `κ_F ≤ K` tragen höchstens `O(K²L²/q)·R_l` Überschuss. Daraus folgt `η_ε = O(L²/(ε²q)) → 0` für `L² = o(q)`, auf allen Arrays der Klasse, und `d = Ω(q^{q−3/2}/L)`.
- Die Vermutung aus §1.6 (Ausbreitung über den Würfel hinaus) wird nicht gebraucht und bleibt offen.
- Alles ist Handrechnung in einem Durchgang, nicht gegengelesen, kein Code. Die Konstanten sind nicht optimiert.

Bezeichnungen wie in der Lieferung. Zusätzlich:
- Ein Würfel `Q` heißt **lateinisch**, wenn alle `3q` Flächen in `Q` voll sind.
- `κ_F` ist die Zahl der Richtungen `c`, für die `Q_c(F)` lateinisch ist.
- `𝒱_K` ist die Menge der vollen Flächen mit `κ_F ≤ K`, und `R(𝒱_K) = (q−1)|𝒱_K|`.

## 1. Teilfrage 1: Ausbreitung im Würfel ist total

**Lemma W2 (Würfel-Dichotomie). Status: Beweis.** Klasse (a) mit `L < q`. Seien `h₁, h₂, h₃` die Zahlen voller Flächen der drei Orientierungen in einem Würfel `Q`. Dann ist `h₁ = h₂ = h₃ = q`, oder `max(h₁,h₂,h₃) ≤ L`.

**Beweis.**
1. Koordinaten `(α,β,γ)` in `Q`. Seien `h₂ > L` der Flächen `F′_β = {x_j = β}` voll.
2. Jede volle `F′_β` ist eine Permutation in `(x_i, x_c)`. Sie hat also für jedes `α` genau einen Punkt mit `x_i = α`.
3. Dieser Punkt liegt in `F″_α = {x_i = α}`. Verschiedene `β` geben verschiedene Punkte. Also `|S ∩ F″_α| ≥ h₂ > L`.
4. In Klasse (a) ist `F″_α` dann voll, für jedes `α`. Also `h₃ = q > L`.
5. Dasselbe Argument von `h₃ = q` aus gibt `h₁ = q` und `h₂ = q`. Die Orientierungen sind vertauschbar. ∎

**Folgen. Status: Beweis.**
- In einem lateinischen Würfel ist `|S∩Q| = q²`, `ε_Q = q² − q`, und jede Gerade in `Q` trägt genau einen Punkt.
- Für volles `F` und `2L ≤ q−1` gilt: `(F,c)` ist dicht genau dann, wenn `Q_c(F)` lateinisch ist. Sonst ist `s_c(F) ≤ 2L ≤ q−1`, und W1 gilt.
- Der Fall `h₂ = h₃ = q/2` aus Lemma D kommt in Klasse (a) nicht vor. Lemma D verschärft sich dort zu `v(F) ≤ (2/3)(q²−q)`.

**Zur Frage „wo fehlt der Faktor `q`?". Status: Beweis.** Er fehlt nicht.
- Je Tripelorientierung gibt es höchstens `d/(q²−q)` lateinische Würfel, jeder mit `3q` Paaren `(F,c)`.
- Also `Σ_F κ_F ≤ 3q·binom(n,3)·d/(q²−q) = qJd/(q−1)`.
- Wegen `N_v ≤ Jd/(q−1)` ist das genau `q·N_v`. Die Zählung erlaubt `κ_F = q` für alle vollen Flächen und ist am Paritätszeugen scharf.
- Die Zahl dichter Würfel ist deshalb der falsche Hebel. Der richtige ist: lateinische Richtungen entwerten die Fläche (§2), nicht lateinische bezahlt (★) (§3).

**Ausbreitung über den Würfel hinaus. Status: offen, nicht benötigt.** Ob eine Fläche mit einer lateinischen Richtung viele haben muss, habe ich nicht entschieden.

## 2. Teilfrage 2: Kosten einer Insel

**Lemma K. Status: Beweis.** Klasse (a), `F` voll. Dann hat jede Zelle von `F` Typ `≥ 2 + κ_F`, und

`v(F) ≤ 2q(q−1)/(κ_F + 2)`.

**Beweis.** Ist `Q_c(F)` lateinisch, so trägt jede `c`-Gerade in `Q` einen Punkt, auch die über den `q²−q` Zellen von `F`. Jede lateinische Richtung erhöht den Typ jeder Zelle um 1. ∎

**Antwort.** Liegt `F` in `≥ εq` dichten Richtungen (`2L < q`), so ist `v(F) < 2(q−1)/ε = O(q)`. Das ist `o(q²)`; die Fläche ist nicht wertvoll. Ein globaler Überschuss folgt daraus allein nicht und wird nicht gebraucht.

## 3. Satz I: Flächen mit wenigen lateinischen Richtungen

**Satz I. Status: Beweis.** Klasse (a) mit `1 ≤ L ≤ (q−1)/2`. Sei `a = 1024·L(L−1)(q+1)/(q(q−1))`. Für jedes ganze `0 ≤ K ≤ q/2` gilt:

- **(I1)** `R(𝒱_K) ≤ a(1+K)²·R_l`.
- **(I2)** `Σ_{F voll} v(F) ≤ 2qa(K+1)·R_l + 2q/(K+3)·R_v`.
- **(I3)** `(q−1)B ≤ d·[q + 1 + J·(L + 2qa(K+1) + 2q/(K+3))]`.

**Beweis von (I1).** Wende (★) auf `𝒱_K` an. `D^K_{p,i}` ist die Zahl der Flächen aus `𝒱_K` durch `ℓ_i(p)`. Setze `V = |𝒱_K|` und `X = Σ(D^K)²`. Es gilt `ΣD^K = 2qV`.

1. *Links, erste Schranke.* Jedes `F ∈ 𝒱_K` hat mindestens `q−K` nicht lateinische Richtungen. Dort ist `s_c ≤ 2L ≤ q−1`, also nach W1 `light(F,c) ≥ (q−1)(1+s_c)/4 ≥ (q−1)/4`. Summe: `≥ (q−1)(q−K)V/4`.
2. *Links, zweite Schranke.* Sei `s^K_c(F) ≤ s_c(F)` die Zahl der orthogonalen Flächen aus `𝒱_K` in `Q_c(F)`. Wie in Satz A′ ist `Σ_{F∈𝒱_K}Σ_c s^K_c = ΣD^K(D^K−1)`. Die lateinischen Richtungen tragen dazu höchstens `2q·K·V = K·ΣD^K` bei. Also ist die linke Seite `≥ (q−1)/4·[X − (1+K)·2qV]`.
3. *Zusammen.*
 - Ist `X ≥ 4(1+K)qV`, so gibt Schritt 2 `≥ (q−1)X/8`.
 - Sonst gibt Schritt 1 `> (q−1)(q−K)X/(16(1+K)q) ≥ (q−1)X/(32(1+K))`, wegen `K ≤ q/2`.
 - In beiden Fällen ist die linke Seite `≥ (q−1)X/(32(1+K))`.
4. *Rechts.* Wie in Satz A′: `ΣD^Kλ ≤ √X·√(Σλ²)` und `Σλ² ≤ 2L(L−1)(q+1)R_l`.
5. Also `X ≤ 1024(1+K)²·2L(L−1)(q+1)R_l/(q−1)²`. Mit `2qV = ΣD^K ≤ X` folgt `R(𝒱_K) = (q−1)V ≤ (q−1)X/(2q) = a(1+K)²R_l`. ∎

**Beweis von (I2).** Sei `r_k` der Überschuss der vollen Flächen mit `κ_F = k`, `C_k = Σ_{k′≤k} r_{k′}` und `w_k = 2q/(k+2)`.
1. Nach Lemma K ist `Σ_{F voll} v(F) ≤ Σ_k r_k w_k`.
2. Abelsche Summation bis `K`, Rest mit `w_{K+1}`: `Σ_k r_k w_k ≤ Σ_{k=0}^{K} C_k(w_k − w_{k+1}) + w_{K+1}R_v`.
3. Mit (I1) ist `C_k ≤ a(1+k)²R_l`. Ferner `w_k − w_{k+1} = 2q/((k+2)(k+3))`, und `(1+k)² < (k+2)(k+3)`. Die Summe ist also `≤ 2qa(K+1)R_l`. ∎

**Beweis von (I3).**
1. Nach K3′ ist `Σ_F v(F) = (q−1)B − (q+1)d + n₀ + qP₁ ≥ (q−1)B − (q+1)d`.
2. Für nicht volle Flächen ist `v(F) ≤ a_F b_F − m_F ≤ L(m_F−1)`.
3. Mit (I2) und `R_l, R_v ≤ Jd` folgt die Behauptung. ∎

**Korollar Z(a). Status: Beweis.** Klasse (a), `L² = o(q)`.
- **Lemma Z.** Für festes `ε > 0`, `L < εq` und `K = ⌈2/ε⌉`: Nicht volle Flächen haben `v ≤ L(m−1) < εq(m−1)`. Volle mit `κ_F > K` haben `v < εq(q−1)`. Wertvolle Flächen liegen also in `𝒱_K`, und

 `η_ε ≤ a(1+K)² ≤ 1024·L²(q+1)(2+2/ε)²/(q(q−1)) = O(L²/(ε²q)) → 0`.

 Das gilt für alle Arrays der Klasse, nicht nur für `d ≤ Cq^{q−2}`.
- **Ordnung.** Mit `K + 1 = ⌈√q/(32L)⌉` in (I3) ist die Klammer `(128 + o(1))·L√q·J`. Also

 `d ≥ (1/64 − o(1))·q^{q−3/2}/L = ω(q^{q−2})`.

 Für `L = 1` gibt `K = ⌊q/2⌋` sogar `d = Ω(q^{q−1})`.

**Einordnung.**
- Satz A (Nabenschranke) und Korollar A′ (keine halbvollen Würfel) sind für die Ordnungsfrage in Klasse (a) damit überflüssig. Als quantitative Schranken bleiben sie stärker.
- Der Exponent `q − 3/2` ist derselbe wie bei Korang 4 (Satz K4).
- Wegen der Konstante 1024 wird (I3) erst ab etwa `q ≳ 10⁴·L²` besser als die flache Schranke.

## 4. Kontrollen

**Status: Beweis (Handrechnung).**
- **Paritätszeuge K2:** Alle Würfel sind lateinisch, `κ_F = q`, `𝒱_K = ∅` für `K < q`. `v(F) = 2(q²−q)/(q+2)`, also Gleichheit in Lemma K. Die Bilanz K3′ geht auf: beide Seiten sind `(q−1)q(q+1)B`.
- **Kreuz:** `h = (1,1,0)`, nicht lateinisch; `F″_α` hat `2 ≥ h₂ = 1` Punkte. Verträglich mit W2.
- **Zwei parallele volle Schichten mit gleicher Permutation:** `h = (2,0,0)`, die Querflächen haben 2 Punkte. Verträglich mit W2 für `L ≥ 2`.
- **`L = 1`:** `a = 0`, also `𝒱_K = ∅` für `K ≤ q/2`. Direkt: W1 verlangt `light > 0` in jeder nicht lateinischen Richtung, es gibt aber keinen leichten Überschuss.
- **`(5,7,5)`, 4250:** Keine volle Fläche und `L = 4 > (q−1)/2`. Satz I ist nicht anwendbar.

## 5. Teilfrage 3: Grenzen

Der Rückfall wird für `L² = o(q)` nicht gebraucht. Für größere Schwellen:

- **`√q ≲ L ≤ (q−1)/2`: offen.** W2 und Lemma K gelten weiter. Es hängt in (I1), Schritt 4, an `λ_{p,i} ≤ (q+1)(L−1)`.
- **Mit Nabenschranke für leichte Flächen. Status: Beweis (gleiche Rechnung).** Gilt `λ_{p,i} ≤ Λ` für alle `(p,i)`, so ist `Σλ² ≤ 2LΛR_l`, und (I1) gilt mit `a = 1024·LΛ/(q(q−1))`. Lemma Z folgt dann für `LΛ = o(q²)`.
- **`L > (q−1)/2`:** W1 ist in nicht lateinischen Richtungen nicht mehr gesichert (`s_c` bis `2L`).
- **Außerhalb Klasse (a):** W2 braucht exakte Vollheit. Für fast volle Flächen (`m ≥ q − o(q)`) und für Teilpermutationen `m ≤ q/2` (Dreibein, `𝔓_k`) sagt Satz I nichts. Das allgemeine Lemma Z bleibt offen.

## 6. Tabelle

| Teilfrage | Ergebnis | Status | was fehlt |
|---|---|---|---|
| 1, Ausbreitung im Würfel | W2: jeder Würfel lateinisch oder `max h ≤ L`; dicht ⇔ lateinisch für `2L < q` | Beweis | Gegenlese |
| 1, Bilanz `Σε_Q = d` | `Σκ_F ≤ qJd/(q−1)`, gleich der trivialen Schranke für `qN_v`; scharf an K2, kein Faktor fehlt | Beweis | – |
| 1, Ausbreitung über Würfel hinaus | weder bewiesen noch widerlegt | offen | wird nicht gebraucht |
| 2, Kosten einer Insel | `v(F) ≤ 2q(q−1)/(κ_F+2)`; `κ_F ≥ εq` ⇒ `v(F) = O(q)` | Beweis | – |
| Satz I (I1) | `R(𝒱_K) ≤ 1024(1+K)²L(L−1)(q+1)/(q(q−1))·R_l` | Beweis | Gegenlese, besonders Schritte 2–3 |
| Satz I (I2), (I3) | `(q−1)B ≤ d[q+1+J(L+2qa(K+1)+2q/(K+3))]` | Beweis | Konstanten optimieren |
| Lemma Z in Klasse (a) | `η_ε = O(L²/(ε²q))`; `d ≥ (1/64−o(1))q^{q−3/2}/L` für `L² = o(q)` | Beweis | – |
| 3, größere `L` | mit `λ_{p,i} ≤ Λ`: Lemma Z für `LΛ = o(q²)` | Beweis | `√q ≲ L < q/2` ohne Annahme |
| Lemma Z allgemein | nicht berührt | offen | Teilpermutationen, fast volle Flächen |

**Für die Gegenlese.** Tragend sind drei Stellen:
1. W2, Schritt 3: Die Punkte der vollen `F′_β` in `F″_α` sind verschieden.
2. (I1), Schritt 2: Der Abzug `K·ΣD^K` für die lateinischen Richtungen.
3. (I2): die Abelsche Summation.

Ein Rechentest wäre: W2 und (I1) an kleinen Mengen der Klasse (a) zählen, etwa am Paritätszeugen ohne Ursprung (`q = 5`, `L = 2`).
