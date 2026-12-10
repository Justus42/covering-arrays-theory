> **Claude-Antwort**
>
> - Modell: claude-fable-5-2
> - Datum: 10.12.2026, 13:16
> - Batch: Auftrag claude:msgbatch_01Kuxxz9NYSwYoaWfnuV4r7G, abgegeben 10.12.2026, 11:47, fertig 10.12.2026, 11:56
> - Eingelesene Dateien: speichert die Bridge nicht (siehe Abgabe-Meldung)
> - Tokens: Eingabe 93.005 · Ausgabe 58.240 (davon Denken 47.049)
> - Geschätzte Kosten (Batch, 50 % des Standardpreises, Stand 05.12.2026): ~1,54 US-$ (Eingabe 93.005 × 4 $/M, Ausgabe inkl. Denken 58.240 × 20 $/M; Preisstand 05.12.2026); Schätzung der Bridge, Anthropic liefert keine Kosten
> - Denkstufe: high (effort)
> - Datenregel: laut Anthropic kein Training; Batch: Eingabe und Ergebnis bis 29 Tage ab Abgabe gespeichert (markierte Inhalte bis 2 Jahre); kein ZDR
> - stop_reason: end_turn

---

# Lemma Z in Klasse (a′): bewiesen für `δL ≤ 1/4` und `L² = o(q)`; bei `δL ≥ 1` bricht W1, nicht W2

**Ergebnis.**
- **Beweis:** W2 und Lemma K gelten robust, mit Fehlern `2δq` bzw. `3δq²`, ohne Bedingung an `δL`.
- **Beweis:** (★) bleibt eine exakte Identität, wenn man über *belegte Geraden* statt über `(p,i)` summiert. Sie erfasst dann nur leichte Flächen, deren Schnittgerade mit der fast vollen Fläche einen Punkt trägt („gekoppelt“).
- **Beweis:** Für `δL ≤ 1/4` gilt W1 für den gekoppelten Teil, und Satz I überträgt sich. Lemma Z gilt in (a′) für `L² = o(q)`: `η_ε = O(L²/(ε²q))` für `ε ≥ 8δ`, und `d ≥ (1−o(1))·q^{q−2}/(190L/√q + 2δ)`.
- **Bruchstelle (Beweis, Konstruktion):** Für `δL ≥ 1` gibt es einen lochfreien 3-Würfel der Klasse (a′) mit fast voller Fläche `F`, `s = 0` und gekoppeltem leichtem Überschuss null. Ohne `δL`-Bedingung bleibt nur `R(𝒱_K) ≤ 17L·R_l`; der Faktor `q` fehlt.
- **Teilfrage 3:** Es hängt genau an `Σλ² ≤ max λ·Σλ`. Ein Zählprofil mit `R_v/R_l ≈ 2L²/q` erfüllt W1, (★) und die λ-Schranken; besser geht es mit diesen Mitteln nicht. Ob das Profil als Array existiert, ist offen.

Alles ist Handrechnung in einem Durchgang, kein Code, nicht gegengelesen. Konstanten sind nicht optimiert.

## 0. Definition und Annahmen

**Definition.** Eine Fläche `F` heißt **δ-fast voll**, wenn `min(a_F, b_F) ≥ (1−δ)q` und `m_F ≤ (1+δ)q`. **Klasse (a′)(L, δ):** jede Fläche ist leicht (`m_F ≤ L`) oder δ-fast voll.

**Begründung der Definition.**
- `min(a,b) ≥ (1−δ)q` tragen W2′ und Lemma K′.
- `m_F ≤ (1+δ)q` gibt: jede Gerade in einer fast vollen Fläche trägt höchstens `m_F − (a_F−1) ≤ 2δq + 1` Punkte. Das braucht nur W1′.
- Ohne die Schranke für `m` wären Kreuze fast voll (volle Zeile plus volle Spalte, `m = 2q−1`, `a = b = q`), und eine orthogonale Fläche könnte ihre ganze Projektion aus einer Geraden in `F` beziehen.
- Teilpermutation wird nicht verlangt; bis zu `2δq` Doppelungen sind erlaubt. Für `δ = 0` ist (a′) die Klasse (a).

**Stehende Annahmen (V):** `q ≥ 16`, `1 ≤ L ≤ q/16`, `δ ≤ 1/16`. Die Bedingung `δL ≤ 1/4` nenne ich, wo sie gebraucht wird.

Weitere Bezeichnungen:
- `R_l`, `R_f` sind die Überschüsse der leichten bzw. fast vollen Flächen, `R_l + R_f = Jd`.
- Für fast volles `F ∥ {i,j}` sind `A_F`, `B_F` die belegten Werte von `x_i`, `x_j`. In `Q_c(F)` sind `H₂`, `H₃` die Indexmengen der fast vollen `F′_β`, `F″_α`, mit `h₂ = |H₂|`, `h₃ = |H₃|`, `s = h₂ + h₃`.
- Ein Würfel heißt **fast lateinisch**, wenn jede Orientierung mindestens `(1−2δ)q` fast volle Flächen hat. `κ_F` ist die Zahl der Richtungen `c` mit fast lateinischem `Q_c(F)`.

## 1. Teilfrage 1: robuste Würfel-Dichotomie und die Rolle der Schnittgeraden

### 1.1 W2′

**Lemma W2′. Status: Beweis.** Unter (V) ist jeder 3-Würfel fast lateinisch, oder jede Orientierung hat höchstens `2L−1` fast volle Flächen. Gilt zusätzlich `δ(L+1) ≤ 1/2`, so steht dort `L` statt `2L−1`.

**Beweis.**
1. Seien `h₂` der `F′_β` fast voll. Jede hat mindestens `(1−δ)q` Werte `α` mit einem Punkt. Sei `c_α` die Zahl der fast vollen `F′_β` mit einem Punkt bei `x_i = α`. Dann `Σ_α c_α ≥ h₂(1−δ)q`.
2. `F″_α` enthält mindestens `c_α` Punkte (verschiedene `β`). Ist `c_α > L`, so ist `F″_α` fast voll. Also `Σ_α c_α ≤ h₃h₂ + (q−h₃)L`.
3. Aus 1 und 2: `h₃ ≥ q(1 − δh₂/(h₂−L))` für `h₂ > L`.
4. Für `h₂ ≥ 2L` ist `h₂/(h₂−L) ≤ 2`, also `h₃ ≥ (1−2δ)q ≥ 2L`. Dasselbe Argument von `h₃` aus gibt `h₁, h₂ ≥ (1−2δ)q`.
5. Für `h₂ ≥ L+1` und `δ(L+1) ≤ 1/2` ist `h₃ ≥ q/2 ≥ 2L`; weiter wie in 4. ∎

**Folge. Status: Beweis.** In einem fast lateinischen Würfel sind in jeder Richtung mindestens `(1−2δ)(1−δ)q² ≥ (1−3δ)q²` Geraden belegt.

**Grenze. Status: Skizze.** Für `δ(L+1) ≥ 1` sind `L+1` fast volle `F′_β` denkbar, bei denen jedes `α` in einer fehlt. Dann erzwingt Schritt 2 nichts. Der Zwischenbereich `L < h ≤ 2L−1` ist dort echt.

### 1.2 Lemma K′

**Lemma K′. Status: Beweis.** Unter (V) gilt für fast volles `F`:

`v(F) ≤ 2q²/(κ_F + 2) + 3δq²`.

**Beweis.**
1. Sei `Z ≤ q²` die Zahl der leeren Gitterzellen von `F`. Für eine Zelle `x` sei `τ(x)` die Zahl der fast lateinischen Richtungen `c` mit belegter `c`-Geraden durch `x`. Dann `t(x) ≥ 2 + τ(x)` und `τ ≤ κ = κ_F`.
2. Je fast lateinischer Richtung sind höchstens `3δq²` Positionen unbelegt. Also `Στ ≥ κ(Z − 3δq²)`.
3. `2/(2+τ)` ist konvex, also `2/(2+τ) ≤ 1 − τ/(κ+2)` auf `[0,κ]`. Summiert: `v(F) ≤ Z − Στ/(κ+2) ≤ (2Z + 3δκq²)/(κ+2)`. ∎

### 1.3 Die Kopplung über belegte Geraden

Für fast volles `F` und `c` sei

`light°(F,c) = Σ (m_G − 1)` über leichte `G ⊂ Q_c(F)`, orthogonal zu `F`, mit `S ∩ F ∩ G ≠ ∅`.

Das sind die leichten `F′_β` mit `β ∈ B_F` und die leichten `F″_α` mit `α ∈ A_F`. Für eine belegte Gerade `ℓ` und eine Familie `𝒱′` fast voller Flächen sei `D′_ℓ` die Zahl der `F ∈ 𝒱′` mit `ℓ ⊂ F`, und `λ_ℓ = Σ(m_G−1)` über leichte `G ⊃ ℓ`.

**Lemma (★°). Status: Beweis.** Für `L < (1−δ)q` und jede Familie `𝒱′` gilt

`Σ_{F∈𝒱′} Σ_c light°(F,c) = Σ_{ℓ belegt} D′_ℓ·λ_ℓ`.

**Beweis.** Links stehen Tripel `(F, c, G)` mit belegter Schnittgeraden `ℓ = F ∩ G`. Rechts stehen Tripel `(ℓ, F, G)` mit `ℓ ⊂ F, G`. Wegen `F ≠ G` teilen beide genau die Richtung von `ℓ`; `c` ist die zweite Richtung von `G`, und `G = ℓ + L_c ⊂ Q_c(F)`. Die Zuordnungen sind invers. ∎

**Zur Rolle der Bedingung.**
- Summiert man wie in (★) über `(p,i)`, so erhält jedes Tripel das Gewicht `|S∩F∩G|`. Bei vollen Flächen ist das 1. Hier kann es 0 sein (`α ∉ A_F`) oder bis `2δq+1`. Die Summe über Geraden beseitigt die Vielfachheit.
- Das Gewicht 0 lässt sich nicht beseitigen: Leichte Flächen über `A_F^c` bzw. `B_F^c` sind an `F` nicht gekoppelt. Ihr Überschuss fehlt in (★°). Genau dort entscheidet sich W1.

### 1.4 W1′ für den gekoppelten Teil

**Lemma W1′. Status: Beweis.** (V), `F` fast voll, `Q_c(F)` nicht fast lateinisch. Dann:
- `s ≥ 1`: `light°(F,c) ≥ s·((1−4δ)q − 2L) ≥ sq/2`. Keine Bedingung an `δL`.
- `s = 0`: `light°(F,c) ≥ q − 1 − δqL`. Für `δL ≤ 1/4` ist das `≥ q/2`.
- Für `δL ≤ 1/4` gilt also immer `light°(F,c) ≥ (q/4)(1+s)`.

**Beweis.**
1. Für `β ∈ B_F∖H₂` ist `F′_β` leicht und hat einen Punkt in `F`. Also ist `m − 1` mindestens die Zahl seiner Punkte außerhalb `F`. Ebenso für `α ∈ A_F∖H₃`. Mit `N₂` = Zahl der Punkte von `Q∖F` mit `β ∈ B_F∖H₂` und `N₃` entsprechend für `α ∈ A_F∖H₃` gilt `light° ≥ N₂ + N₃`.
2. *`s ≥ 1`.* Ein fast volles `F′_β` hat mindestens `(1−δ)q` Werte `α`.
 - Höchstens `2δq+1` davon kommen nur auf der Geraden `F ∩ F′_β` vor.
 - Höchstens `δq` liegen außerhalb `A_F`, höchstens `h₃` in `H₃`.
 - Es bleiben mindestens `(1−4δ)q − 1 − h₃` Punkte von `F′_β∖F` in Zeilen aus `A_F∖H₃`. Für verschiedene `β` sind sie verschieden.
 - Also `N₃ ≥ h₂((1−4δ)q − 1 − h₃)`, symmetrisch für `N₂`. Mit `2h₂h₃ ≤ s²/2` und `s ≤ 4L−2` (W2′) folgt die Schranke.
3. *`s = 0`.* Die `q−1` Schichten neben `F` tragen je einen Punkt. Ein Punkt, der weder in `N₂` noch in `N₃` zählt, liegt über `A_F^c × B_F^c`, also in einer der höchstens `δq` leichten `F″_α` mit `α ∉ A_F`. Das sind höchstens `δqL` Punkte. ∎

### 1.5 Die Bruchstelle

**Satz (freier Block). Status: Beweis (Konstruktion).** Sei `1 ≤ r ≤ q−1` und `L ≥ ⌈q/r⌉`, also `δL ≥ 1` mit `δ = r/q`. Dann gibt es ein lochfreies `T ⊂ [q]³` in Klasse (a′)(L, δ) mit einer fast vollen Fläche `F`, `s = 0`, `light°(F,c) = 0` und allen Zellen von `F` vom Würfeltyp 2.

**Konstruktion.**
- `F = {(k, k, 0) : r ≤ k ≤ q−1}`.
- Dazu `p_γ = (γ mod r, γ mod r, γ)` für `γ = 1, …, q−1`.

**Prüfung.**
- Schichten: `γ = 0` ist `F` mit `a = b = m = (1−δ)q`; sonst Singletons.
- `F′_β`, `F″_α` mit Index `≥ r`: Singletons (der Punkt von `F`).
- Mit Index `ρ < r`: zwischen `⌊(q−1)/r⌋ ≥ 1` und `⌈q/r⌉ ≤ L` Punkte, also leicht.
- Über `A_F × B_F` liegt außer `F` nichts. Also ist `light° = 0`, und die Zellen behalten Typ 2.
- Der Überschuss `q − r − 1` der Orientierungen `{i,c}`, `{j,c}` liegt ganz auf den ungekoppelten Flächen. ∎

Für `r² ≥ q` geht es auch ohne doppelt belegte Geraden, etwa mit `p_γ = (γ mod r, (γ + ⌊γ/r⌋) mod r, γ)` (**Skizze**, nicht ausgeschrieben).

**Was ohne `δL`-Bedingung bleibt. Status: Beweis.** Sei `𝒱_K` die Menge der fast vollen Flächen mit `κ_F ≤ K ≤ q/2`. Dann `R(𝒱_K) ≤ 17L·R_l`.

*Beweis.*
1. Der gesamte leichte Überschuss `light(F,c)` ist in nicht fast lateinischen Richtungen `≥ q/2`: für `s = 0` ist er `2ε_Q ≥ 2(m_F−1)`, für `s ≥ 1` greift W1′.
2. Eine leichte `G` liegt in `q` Würfeln. Ist der Würfel nicht fast lateinisch, so hat er höchstens `4L−2` fast volle `F` in den beiden passenden Orientierungen.
3. Also `|𝒱_K|·(q−K)·q/2 ≤ 4Lq·R_l`, und `R(𝒱_K) ≤ (1+δ)q·|𝒱_K|`. ∎

**Lesart.** Das ist die Lage aus §2.3 der ersten Lieferung („groß erzwingt klein“). Der Faktor `q` aus (★) entsteht nur, wenn die Schnittgerade einen Punkt trägt; dann wird `G` nur von Flächen durch seine höchstens `2L` belegten Geraden belastet, nicht von allen `q` Würfeln. Die Schwelle `δL = 1` ist für die lokale Aussage scharf. W0 griff nur bis `δ < 1/√q`; W1′ reicht bis `δ ≤ 1/(4L)`, bei `L² = o(q)` also bis zu Defekten `δq ≫ √q`.

## 2. Teilfrage 2: Satz I′ und Korollar Z(a′)

**Satz I′. Status: Beweis.** (V) und `δL ≤ 1/4`. Sei `a′ = 1200·L(L−1)(q+1)/q²`. Für jedes ganze `0 ≤ K ≤ q/2`:

- **(I1′)** `R(𝒱_K) ≤ a′(1+2K)²·R_l`.
- **(I3′)** `(q−1)B ≤ d·[q + 1 + J·(L + 10q·a′(K+1) + 3q/(K+3) + 4δq)]`.

**Beweis von (I1′).** Wende (★°) auf `𝒱_K` an. Setze `V = |𝒱_K|`, `M = Σ_ℓ D_ℓ`, `X = Σ_ℓ D_ℓ²` und `H = ΣΣ light°`.

0. `M = Σ_F (a_F + b_F)`, also `2(1−δ)qV ≤ M ≤ 2qV`, und `M ≤ X`.
1. *Erste Schranke.* Mindestens `q−K` Richtungen sind nicht fast lateinisch, dort ist `light° ≥ q/4`. Also `H ≥ (q/4)(q−K)V ≥ (q−K)M/8`.
2. *Zweite Schranke.* `X − M = Σ_ℓ D_ℓ(D_ℓ−1)` zählt geordnete Paare aus `𝒱_K` mit gemeinsamer belegter Geraden. Jedes Paar zählt genau einmal in einem `s_c(F)`.
 - Fast lateinische Richtungen tragen höchstens `2q·K·V ≤ KM/(1−δ) ≤ 2KM` bei.
 - In den übrigen ist `light° ≥ (q/4)·s`.
 - Also `H ≥ (q/4)(X − (1+2K)M)`.
3. *Zusammen.* Für `X ≥ 2(1+2K)M` gibt Schritt 2 `H ≥ qX/8`. Sonst gibt Schritt 1 `H > (q/16)·X/(2(1+2K))`. In beiden Fällen `H ≥ qX/(32(1+2K))`.
4. *Rechts.* `H ≤ √X·√(Σλ_ℓ²)`. Durch eine Gerade gehen `q+1` Flächen, also `λ_ℓ ≤ (q+1)(L−1)`. Ferner `Σ_ℓ λ_ℓ = Σ_G (m_G−1)(a_G+b_G) ≤ 2L·R_l`. Also `Σλ² ≤ 2L(L−1)(q+1)R_l`.
5. `X ≤ 1024(1+2K)²·2L(L−1)(q+1)R_l/q²`. Mit `V ≤ X/(2(1−δ)q)` und `m_F − 1 ≤ (1+δ)q` folgt `R(𝒱_K) ≤ (17/15)·X/2 ≤ a′(1+2K)²R_l`. ∎

**Beweis von (I3′).**
1. Für fast volles `F` mit `κ_F = k` ist `m_F − 1 ≥ 7q/8`. Nach Lemma K′ ist `v(F)/(m_F−1) ≤ w_k + 4δq` mit `w_k = (16/7)·q/(k+2)`.
2. Abelsche Summation wie in (I2). Mit `C_k ≤ a′(1+2k)²R_l` und `(1+2k)² < 4(k+2)(k+3)` ist die Summe `≤ (64/7)q·a′(K+1)R_l`. Der Rest ist `≤ w_{K+1}R_f ≤ 3q/(K+3)·R_f`.
3. Leichte Flächen: `v ≤ L(m−1)`. K3′ gibt `Σv ≥ (q−1)B − (q+1)d`. Mit `R_l, R_f ≤ Jd` folgt (I3′). ∎

**Korollar Z(a′). Status: Beweis.** (V), `δL ≤ 1/4`.
- **Lemma Z.** Sei `0 < ε ≤ 1`, `δ ≤ ε/8`, `L < εq`, `K = ⌈4/ε⌉ ≤ q/2`.
 - Leichte Flächen sind nicht ε-wertvoll.
 - Fast volle mit `κ_F > K` haben `v < (ε/2 + 3ε/8)q² ≤ εq(m_F−1)`.
 - Wertvolle Flächen liegen also in `𝒱_K`, und `η_ε ≤ a′(3 + 8/ε)² = O(L²/(ε²q))`.
 - Das gilt für alle Arrays der Klasse, ohne Annahme an `d`.
- **Ordnung.** Für `L² = o(q)` und `K + 1 = ⌈√q/(64L)⌉` ist die Klammer in (I3′) höchstens `J·((380+o(1))·L√q + 4δq)`. Also

 `d ≥ (1−o(1))·q^{q−2}/(190·L/√q + 2δ)`.

- **Lesart.**
 - Für `δ → 0` (dann genügt `δ ≤ 1/(4L)`) und `L² = o(q)` gilt Lemma Z für jedes feste `ε`, und `d = ω(q^{q−2})`.
 - Für festes `δ` ist `L ≤ 1/(4δ)` beschränkt. Dann gilt `η_ε → 0` nur für `ε ≥ 8δ`, und `d ≥ (1/(2δ) − o(1))·q^{q−2}`, also `c ≥ 8`. Das ist kein `ω`.

**Wo die exakte Vollheit ersetzt wurde.**

| Stelle im alten Beweis | Ersatz | Preis |
|---|---|---|
| W2: genau ein Punkt je `α` | mindestens `(1−δ)q` Werte `α` | Schwelle `2L−1`, „fast lateinisch“ |
| Lemma K: jede `c`-Gerade belegt | alle bis auf `3δq²` | Zusatzterm `3δq²` |
| W1: Bonferroni, Schnitt genau ein Punkt | direkte Zählung, höchstens `2δq+1` Punkte je Gerade | braucht `m ≤ (1+δ)q` |
| W1, Fall `s = 0` | freier Block trägt höchstens `δqL` Punkte | braucht `δL < 1` |
| (★): Bijektion über `(p,i)` | Summe über belegte Geraden | ungekoppelte Flächen fallen heraus |

## 3. Teilfrage 3: Schwelle `√q ≲ L < q/2` in Klasse (a)

**Ja, es hängt nur an diesem Schritt. Status: Beweis (für die Methode).** Folgendes Zählprofil erfüllt alle drei benutzten Bedingungen: W1 je `(F,c)`, (★), und `λ ≤ (q+1)(L−1)` mit `Σλ = Σ_G 2m_G(m_G−1)`.

- Es gibt `N_r` „reiche“ Geraden mit je einem Punkt. Durch jede gehen genau `L` volle Flächen und `q+1−L` leichte Flächen mit je `L` Punkten.
- Jede volle Fläche enthält `q/L` reiche Geraden. Alle `2L` Geraden jeder leichten Fläche sind reich.

Nachrechnung:
- `V = N_r·L²/q` und `R_l = N_r(q+1−L)(L−1)/(2L)`. Also `R_v/R_l ≈ 2L²/q`.
- (★): beide Seiten sind `N_r·L(q+1−L)(L−1)`.
- W1 je `(F,c)`: im Mittel ist `s_c = (L−1)/L < 1`. Bei `s_c ≤ 1` ist `light(F,c) ≥ (L−1)(q/L − 1) ≥ (q−1)/2` für `3 ≤ L ≤ q/8`.
- Cauchy–Schwarz ist scharf (`D` und `λ` konstant auf dem Träger), und `λ` ist maximal.

Für `L ≳ √q` ist `R_v/R_l` in diesem Profil nicht klein, und die vollen Flächen haben `κ = 0`, sind also wertvoll.

**Lässt sich `Σλ²` besser abschätzen? Status: Vermutung / offen.**
- Mit W1, (★) und W2 allein nicht; das Profil zeigt es.
- Ob das Profil als Array existiert, weiß ich nicht. Es verlangt Punkte `p` und Richtungen `i`, sodass fast alle `q+1` Flächen durch `ℓ_i(p)` genau `L` Punkte tragen („leichtes Bündel“), verkettet über alle Punkte dieser Flächen.
- Ein neuer Hebel müsste solche Bündel begrenzen, etwa über 4-Würfel `ℓ + L_c + L_{c′} + L_j`. Einen Beweis oder ein Gegenbeispiel habe ich nicht.
- Was eine reiche Gerade lokal erzwingt: Jede leichte Nichtsingleton-Fläche `ℓ + L_c` verunreinigt mindestens eine Zelle auf `ℓ`. Die Typsumme auf `ℓ` ist also `≥ 2(q−1) + ν_ℓ` (mit `ν_ℓ` = Zahl dieser Flächen). Sie kann auf wenigen Zellen liegen und betrifft nur `q²/L` der `q²` Zellen von `F`. Für die Wertbilanz reicht das nicht (**Beweis**, kurze Zählung).

Die Zusatzfassung mit `λ ≤ Λ` (`LΛ = o(q²)`) bleibt die einzige bewiesene Erweiterung.

## 4. Kontrollen

**Status: Beweis (Handrechnung).**
- **`δ = 0`:** (a′) ist (a). W2′ (zweite Fassung), K′ und W1′ fallen auf W2, K und W1 zurück, mit schlechteren Konstanten (`1/190` statt `1/64`).
- **Paritätszeuge ohne Ursprung:** Die `J` Flächen durch den Ursprung haben `a = b = m = q−1`. Die Menge liegt in (a′)(1, 1/q); in Klasse (a) brauchte sie `L = q−1`. Alle Würfel sind fast lateinisch, `κ_F = q`, `𝒱_K = ∅`. Das passt zu `a′ = 0` bei `L = 1`.
- **`L = 1`:** `R_l = 0`. W1′ verlangt `light° ≥ q/2 > 0` in jeder nicht fast lateinischen Richtung. Also hat jede fast volle Fläche `κ_F = q`.
- **Freier Block, `q = 16`, `r = 4`, `L = 4`:** 27 Punkte, `ε = 11` in allen drei Orientierungen. Bei `{i,c}` liegt der Überschuss auf den vier Flächen `ρ < 4` (4+4+4+3 Punkte).
- **`s = 0` mit `δL < 1`:** Der freie Block fasst höchstens `δqL < q−1` Punkte. Mindestens `q−1−δqL` Punkte liegen in Zeilen aus `A_F` oder Spalten aus `B_F`. Das passt zu W1′.

## 5. Tabelle

| Teilfrage | Ergebnis | Status | was fehlt |
|---|---|---|---|
| 1, W2′ | Würfel fast lateinisch (`≥ (1−2δ)q` je Orientierung) oder `≤ 2L−1` fast volle je Orientierung; `≤ L` bei `δ(L+1) ≤ 1/2` | Beweis | Gegenlese |
| 1, Lemma K′ | `v(F) ≤ 2q²/(κ_F+2) + 3δq²` | Beweis | ob `3δq²` nötig ist |
| 1, Rolle der Schnittgeraden | (★°) exakt über belegte Geraden; ungekoppelte leichte Flächen fallen heraus | Beweis | – |
| 1, W1′ | `light° ≥ sq/2` (`s ≥ 1`, ohne `δL`); `light° ≥ q−1−δqL` (`s = 0`) | Beweis | – |
| 1, Bruchstelle | `δL ≥ 1`: Würfel mit `s = 0`, `light° = 0`, Zellen Typ 2 | Beweis (Konstruktion) | globale Verträglichkeit (wie Dreibein) |
| 1, ohne `δL` | `R(𝒱_K) ≤ 17L·R_l` | Beweis | Faktor `q` |
| 2, Satz I′ | (I1′) mit `a′ = 1200L(L−1)(q+1)/q²`, (I3′) mit Zusatzterm `4δq` | Beweis | Gegenlese, Schritte 2–3 und 5 |
| 2, Lemma Z in (a′) | `δL ≤ 1/4`, `δ ≤ ε/8`, `L² = o(q)`: `η_ε = O(L²/(ε²q))`; `d ≥ (1−o(1))q^{q−2}/(190L/√q + 2δ)` | Beweis | `δL ≥ 1`; festes `δ` gibt nur `c ≥ 1/(2δ)` |
| 3, Schwelle `L ≳ √q` | hängt nur an `Σλ² ≤ max λ·Σλ`; Profil mit `R_v/R_l ≈ 2L²/q` erfüllt W1, (★), λ-Schranken | Beweis (Methode) | Existenz oder Ausschluss leichter Bündel |
| Lemma Z allgemein | nicht berührt | offen | `δL ≥ 1`, `L ≳ √q`, Teilpermutationen |

**Für die Gegenlese.** Tragend sind vier Stellen:
1. W1′, Schritt 2: die Abzüge `2δq+1`, `δq`, `h₃`, und dass die Punkte für verschiedene `β` verschieden sind.
2. (★°): Summe über belegte Geraden; `M = Σ(a_F + b_F)`.
3. (I1′), Schritt 2: Abzug `2qKV ≤ 2KM`.
4. Die Konstruktion in §1.5.

**Rechentests.**
- Den Würfel aus §1.5 für `q ≤ 16` und alle zulässigen `(r, L)` prüfen.
- W2′, K′, (★°) und (I1′) an einem gestörten Paritätszeugen zählen: `q = 5` oder `7`, wenige Punkte entfernt, sodass jede Fläche höchstens einen verliert.
- Das Zählprofil aus §3 für kleine `q`, `L = 3` per SAT auf einen 4-Würfel ansetzen.
