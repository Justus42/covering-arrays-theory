Außerhalb der Stufen, ungeprüft, kein Status.

# Lemma Z über Stabilität zu Netzrückzügen: Flächenschranke, Dichotomie, Negativbefund

23.12.2026 · Claude Code (Fable) · Lesestand `main @ 8cf00e7` · Theorieauftrag, keine Gegenlese, kein Lean. Ausgangspunkt: [`LEMMA_Z_NELSON_FABLE.md`](LEMMA_Z_NELSON_FABLE.md) (Nachtrag 215; N1–N7, Faserdefekt `K`). Benutzt: Ankerschichten (Nr. 283, 285), Naben-Dichotomie (Nr. 302), Nahpaarmasse (Nr. 306), Methodengrenze `L_4` (Nr. 314). Prüfer: [`scripts/fernziel/lemma_z_stabilitaet/`](../../scripts/fernziel/lemma_z_stabilitaet/).

## Teil 1. Ergebnis und Urteil

**Lemma Z bleibt offen. Die gefragte Stabilitätsaussage gilt in der Form „`Spur K = o(Streuung)`“ nicht. Für geradeneinfache Arrays im Fenster gilt das Gegenteil, außer wenn ein fester Anteil des Überschusses in Viererschnitten mit Überschuss `Ω(q²)` liegt.**

1. `K` misst, wie gleichmäßig die Ankerschichten zueinander liegen: `K′ = 0` heißt, dass jeder Punkt einer Farbklasse gleich viele Nachbarn in jeder Schicht hat (§1). Netzrückzüge mit trennenden Farben haben diese Eigenschaft.
2. Gleichmäßigkeit und schwere Flächen schließen sich aus (N9): Eine Fläche mit `m` Punkten einer Schicht hat `m(m−1)` Ecken, und die liegen in fast ebenso vielen verschiedenen Schichten. Jede davon müsste ganz aus Ecken bestehen. Das kostet die Schicht je Partner `Q/2` Ecken. Im Netzrückzug ist das die Aussage `m_F ≤ 1 + E`.
3. Das Fenster erzwingt aber schwere Flächen (Schubfach an jedem Punkt, Lemma 1; vgl. Nr. 302). Daraus folgt die Dichotomie N10: Für `q ≥ 64C²` und jedes Ankerpaar ist entweder die Schichtvarianz `𝒱 ≥ qB/48`, also `Spur K ≥ Streuung/(48(1+C))`, oder mindestens `B/16` des Viererschnitt-Überschusses liegt in Schnitten mit Überschuss über `q²/(32C²)`.
4. Die Implikation „Stabilität ⟹ Lemma Z“ ist damit in einer Ausreißerfassung von N6/N7 richtig (N11). Sie hilft nicht: Im Zweig ohne schwere Viererschnitte ist die Voraussetzung für jedes Fensterarray falsch. Die Stabilitätsaussage ist dort gleichwertig zur Leere des Fensters.
5. Offen bleibt der Zweig schwerer Viererschnitte. Dort liegt der ganze Überschuss des `L_4`-Zeugen (Nr. 314), und dort liegen die bekannten Netzrückzüge. Mit Zählungen dieser Art ist er nicht zu schließen (§5).

| Aussage | Belegart | Geltungsbereich |
|---|---|---|
| **N8:** `Spur K ≥ Spur K′ ≥ 𝒱`; `K′ = 0` ⟺ jedes `g_σ` ist auf jeder Farbklasse konstant; `Streuung ≤ (1+C)·qB` | hergeleitet; exakt nachgerechnet (`K`, `K′`, `𝒱` als Brüche, 161 bzw. 581 Paare aus Array und Ankerpaar) | jede blockierende Menge; Streuungsschranke unter (L), `d ≤ CQ` |
| **Lemma 1** (Schubfach): `ω(x) ≥ q − 1` an jedem sauberen einfarbigen Punkt; höchstens `4qd` unsaubere Zeilen | hergeleitet; exakt nachgerechnet (73 642 Punkte) | jede blockierende Menge |
| **Lemma 2, 3** (ungesättigte Paare kosten Varianz; gesättigte Paare sind bis auf Fehlerterme symmetrisch) | hergeleitet; exakt nachgerechnet (alle Schichtpaare, 581 Fälle) | jede blockierende Menge |
| **Lemma 4, 5** (Flächenungleichung, Eingangsgrad) | hergeleitet; exakt nachgerechnet (10 882 Paare aus Schicht und Richtungspaar, je alle Flächen) | (L) |
| **N9 (Flächenschranke):** `m_F(σ)(m_F(σ)−1) ≤ 2(Γ°_σ + d)/Q + 2k_F + u_F(σ)`, `Σ_F u_F(σ) ≤ 2𝒱_σ` | hergeleitet aus Lemma 4, 5; exakt nachgerechnet | (L) |
| **N10 (Dichotomie):** `d ≤ CQ`, `q ≥ 64C²` ⟹ `𝒱 ≥ qB/48` oder `X^{hv} ≥ qB/16` | hergeleitet; alle Teilschritte an den Instanzen nachgerechnet, Schlussrechnung rational für Stichproben `q = 64 … 10⁶` | (L), `C ≥ 1` |
| **N11 (Ausreißerfassung von N7):** `𝒱 < qB/48` und `X^{hv} < qB/16` ⟹ `d/Q > √q/8` | Folgerung aus N10 | (L) |
| **N12:** Eine `ε`-wertvolle Fläche liegt bei `𝒱 = 0` in einem Viererschnitt mit `k_F ≥ ε²q²/12` oder in einer Schicht mit Eckenkonto `Γ°_σ ≥ ε²q²Q/6 − d` | Folgerung aus N9 | geradeneinfach, `εq ≥ 2` |
| **N13:** Zweig (b) von N10 ⟹ `C(q,2)D₀ + (q−1)D₁ + D₂ ≥ q²B/(512C²)` | Folgerung aus N10 | (L) |
| Abstand zu Netzrückzügen: `|S △ S_W| ≥ Q` für jedes `W`, sobald `⌊√(2q)⌋ ≥ C + 1` | Folgerung aus N6 und der zitierten Schranke `E ≥ ⌊√(2v)⌋` (nicht nachgeprüft) | jede blockierende Menge mit `d ≤ CQ` |
| Der `L_4`-Zeuge (Nr. 314) trägt seinen ganzen Überschuss in Viererschnitten mit `k ≥ q² − O(q)` | gelesen (dort §§2–3) | Relaxation `L_4` |
| Kennzahlen an vorhandenen Arrays (§6) | Messung | 10 Arrays, keines im Fenster |

Notation wie in Nachtrag 215: `n = q+2`, `B = q^q`, `Q = q^{q−2}`, `N = B + d`. `S ⊆ [q]^n` ist eine Menge, die jede 2-Fläche trifft. `I₀` ist ein Ankerpaar, `X = [q]^q` der Raum der alten Wörter, `A` die Nachbarschaft des Hamming-Graphen auf `X`. `T_σ` ist die Ankerschicht zur Farbe `σ ∈ [q]²`, `ψ_σ` ihr Indikator, `g_σ = Aψ_σ` die Zahl der Nachbarn in `T_σ`. `C` ist eine Zahl mit `C ≥ 1` und `d ≤ CQ`. Neu:

- `c(x)` ist die Zahl der Farben von `x`, `δ(x) = c(x) − 1`. Es ist `Σδ = d`. `X°` ist die Menge der einfarbigen Punkte, `T_τ° = T_τ ∩ X°`, `n_τ = |T_τ°|`. `c_σ = |T_σ| − Q ≥ 0`, `Σ_σ c_σ = d`.
- Eine **alte Fläche** `F` ist eine 2-Fläche von `X`. `m_F(σ) = |T_σ ∩ F| ≥ 1`, `e_F(σ) = m_F(σ) − 1`. Je Richtungspaar ist `Σ_F e_F(σ) = c_σ`.
- `k_F = Σ_{x∈F} δ(x) = Σ_σ e_F(σ)` ist der Überschuss des **Viererschnitts** `F × [q]²` (vier freie Spalten: die zwei Richtungen von `F` und die Anker). Je Richtungspaar ist `Σ_F k_F = d`.
- **(L):** Keine zwei Zeilen mit gleichem Ankerpaar liegen auf einer alten Geraden. Das folgt aus geradeneinfach. Unter (L) ist `T_σ ∩ F` eine Teilpermutation, `m_F(σ) ≤ q`, und `g_σ(x)` ist die Zahl der Richtungen, in denen `x` einen Nachbarn in `T_σ` hat.
- `ω(x) = Σ_σ (g_σ(x) − 1)₊` ist die **Überlast** von `x`. `a°(τ,σ) = Σ_{x∈T_τ°} (g_σ(x) − 1)₊`.
- `V(τ,σ) = Σ_{x∈T_τ°} (g_σ(x) − ḡ)²` mit `ḡ` dem Mittel von `g_σ` auf `T_τ°`. `𝒱_σ = Σ_τ V(τ,σ)`, `𝒱 = Σ_σ 𝒱_σ` ist die **Schichtvarianz**.
- Das Paar `(τ,σ)` heißt **gesättigt**, wenn `n_τ ≥ 1` und mehr als die Hälfte der Punkte von `T_τ°` mindestens zwei Nachbarn in `T_σ` hat. `D_σ` ist die Zahl der `τ` mit `(τ,σ)` gesättigt.
- Eine **Ecke** von `σ` in `F` ist ein Punkt `x ∈ F`, der in beiden Richtungen von `F` einen Nachbarn in `T_σ` hat. `κ_F(σ)` zählt die einfarbigen Ecken, `u_F(σ)` die einfarbigen Ecken in Schichten `τ` mit `(τ,σ)` ungesättigt. `Γ°_σ = Σ_{x∈X°} C(g_σ(x), 2)` ist das **Eckenkonto** von `σ`.
- `X^{hv} = Σ_{F: k_F > k*} Σ_σ e_F(σ)(e_F(σ)+1)` mit `k* = q²/(32C²)`: die Ecken in schweren Viererschnitten.

### 1. Was `K` misst

Sei `𝒫` die Zerlegung von `X` nach Farbmengen und `K′ = (AΨ)ᵗ(1 − Π_𝒫)(AΨ)` mit `Π_𝒫` dem Projektor auf die klassenweise konstanten Funktionen.

**Satz N8.** `Spur K ≥ Spur K′ ≥ 𝒱`. Es ist `K′ = 0` genau dann, wenn jedes `g_σ` auf jeder Klasse von `𝒫` konstant ist. Unter (L) und `d ≤ CQ` ist `Streuung ≤ (1 + C)·qB`.

*Beweis.* Der Spann der `ψ_σ` liegt in den klassenweise konstanten Funktionen, also `K ⪰ K′`. `T_τ°` ist die Klasse zur Farbmenge `{τ}`; die übrigen Klassen lässt `𝒱` weg. Zur Streuung: `Σ_σ Σ_x g_σ² = q(q−1)(B+d) + 2Σ_σ Σ_x C(g_σ, 2)`. Unter (L) ist `Σ_x C(g_σ(x), 2) = Σ_F m_F(σ)(m_F(σ)−1) ≤ q·C(q,2)·c_σ`. Abzuziehen ist `Σ_σ (q(q−1)|T_σ|)²/B ≥ (q−1)²B`. Zusammen `Streuung ≤ (q−1)B + (q²−1)q·d ≤ (1+C)·qB`. ∎

- `K′ = 0` sagt: Die Farbklassen bilden bezüglich der Schichten eine gleichmäßige Zerlegung des Hamming-Graphen. Ein Netzrückzug hat diese Eigenschaft, wenn verschiedene Netzpunkte verschiedene Farbmengen tragen. Dann ist auch `K = 0`.
- Ein Netzrückzug, in dem zwei Netzpunkte dieselbe Farbmenge tragen, hat im Allgemeinen `K ≠ 0`. „Netzrückzug“ und „`K = 0`“ sind also nicht dasselbe. Die Sätze unten benutzen nur `𝒱`.
- Im Fenster hat `g_σ` an einem typischen Punkt `x` der Farbe `(a,b)` den Wert 0 für die `2q − 1` Schichten, die eine Ankerfarbe mit `x` teilen, und 1 für fast alle übrigen. Der erste Teil ist durch die Farbe bestimmt und trägt etwa `2qB` zur Streuung bei (Überschlag). `K` sieht nur den zweiten Teil: an welchen Schichten `g_σ(x) ≠ 1` ist. Nach Lemma 1 sind das an jedem Punkt mindestens `q − 1` Einheiten.

### 2. Fünf Lemmata

Eine Zeile `s = (x, a, b)` heißt **sauber**, wenn keine andere Zeile `(x′, a′, b)` oder `(x′, a, b′)` mit `x′ ∼ x` existiert. Ein einfarbiger Punkt heißt sauber, wenn seine Zeile es ist.

**Lemma 1 (Schubfach).** Höchstens `4qd` Zeilen sind unsauber. Für jeden sauberen einfarbigen Punkt gilt `ω(x) ≥ q − 1`. Also `Σ_{x∈X°} ω(x) ≥ (q−1)(B − (4q+1)d)`.

*Beweis.* Eine unsaubere Zeile liegt in einer gemischten Fläche (eine alte Richtung, ein Anker) mit mindestens zwei Zeilen. Je alter Richtung und Anker haben diese Flächen zusammen Überschuss `d` und enthalten höchstens `2d` Zeilen aus Flächen mit mindestens zwei Zeilen. Für sauberes `x` der Farbe `(a,b)` ist `g_σ(x) = 0` für jede Schicht, die `a` oder `b` teilt. Jeder der `q(q−1)` Nachbarn trägt mindestens eine Farbe, also `Σ_σ g_σ(x) ≥ q(q−1)`, verteilt auf `(q−1)²` Schichten. ∎

**Lemma 2 (ungesättigt).** Ist `(τ,σ)` ungesättigt, so gilt `a°(τ,σ) ≤ 2V(τ,σ)` und `Σ_{x∈T_τ°} C(g_σ(x), 2) ≤ 2V(τ,σ)`.

*Beweis.* `V = (1/2n)Σ_{x,x′}(g(x) − g(x′))²`. Mindestens `n/2` Punkte haben `g ≤ 1`. Also `V ≥ ½Σ_{g(x)≥2}(g(x) − 1)²`, und `(g−1)² ≥ max(g − 1, C(g,2))` für `g ≥ 2`. ∎

**Lemma 3 (gesättigt).** Ist `(τ,σ)` gesättigt, so haben höchstens `V(τ,σ)/2` Punkte von `T_τ°` keinen Nachbarn in `T_σ`, es ist `a°(τ,σ) > n_τ/2`, und

`a°(σ,τ) ≥ a°(τ,σ) + n_τ − n_σ − V(τ,σ)/2 − G^×(τ,σ)`.

Dabei zählt `G^×(τ,σ)` die Paare `(x, y)` mit `x ∈ T_τ°`, `y ∈ T_σ` mehrfarbig, `x ∼ y`. Es ist `Σ_{τ,σ} G^× ≤ 2q(q−1)d`.

*Beweis.* Ein Punkt mit `g = 0` und einer mit `g ≥ 2` tragen zusammen 4 zur Paarsumme bei, also `V ≥ 2·#{g = 0}`. Sei `M°` die Zahl benachbarter Paare zwischen `T_τ°` und `T_σ°`. Von `τ` aus gezählt ist `M° ≥ a°(τ,σ) + n_τ − V/2 − G^×`. Von `σ` aus gezählt ist `M° ≤ a°(σ,τ) + n_σ`. ∎

Die Symmetrie `M°(τ,σ) = M°(σ,τ)` ist der einzige Schritt, der zwei Schichten koppelt. Sie sagt: Besteht `T_τ` aus Ecken von `T_σ`, so trägt `T_σ` fast ebenso viel Überlast bezüglich `T_τ`.

**Lemma 4 (Flächenungleichung).** Unter (L) hat `σ` in `F` genau `m(m−1)` Ecken, `m = m_F(σ)`. Höchstens `k_F` davon sind mehrfarbig, und

`κ_F(σ) ≤ D_σ + k_F + u_F(σ)`, `Σ_F u_F(σ) ≤ 2𝒱_σ`, `Σ_F κ_F(σ) = Γ°_σ`.

*Beweis.* Die `m` Punkte liegen in verschiedenen Zeilen und Spalten von `F`; je geordnetem Paar entsteht eine Ecke. In `F` kommen alle `q²` Farben vor. Sei `s` die Zahl einfarbiger Punkte in `F` und `ν` die Zahl der Schichten unter ihnen. Schichten, die in `F` nur an mehrfarbigen Punkten vorkommen, gibt es höchstens `Σ_{x∈F mehrfarbig} c(x)`. Also `s − ν ≤ k_F`: Bis auf `k_F` Punkte liegen die einfarbigen Punkte von `F` in paarweise verschiedenen Schichten. Einfarbige Ecken in gesättigten Schichten gibt es daher höchstens `D_σ + k_F`. Ein einfarbiger Punkt `x` ist Ecke in `C(g_σ(x), 2)` Flächen; mit Lemma 2 folgt die Summe über `u_F`. ∎

**Lemma 5 (Eingangsgrad).** `D_σ ≤ 2(Γ°_σ + d)/Q`. Unter (L) ist `Γ°_σ ≤ Σ_F m_F(σ)(m_F(σ)−1)`.

*Beweis.* Jede gesättigte Schicht `τ` trägt mehr als `n_τ/2 ≥ (Q − μ_τ)/2` zu `Γ°_σ` bei, mit `μ_τ` der Zahl mehrfarbiger Punkte in `T_τ`. Es ist `Σ_τ μ_τ ≤ 2d`. ∎

### 3. Flächenschranke und Dichotomie

**Satz N9 (Flächenschranke).** Unter (L) gilt für jede Schicht `σ` und jede alte Fläche `F`

`m_F(σ)·(m_F(σ) − 1) ≤ 2(Γ°_σ + d)/Q + 2k_F + u_F(σ)`, mit `Σ_F u_F(σ) ≤ 2𝒱_σ`.

*Beweis.* Lemma 4 und 5, mit `m(m−1) ≤ κ_F(σ) + k_F`. ∎

- Lesart: Bei kleiner Schichtvarianz ist die Größe jeder Fläche einer Schicht durch das Eckenkonto der Schicht und den Überschuss des Viererschnitts begrenzt. Eine typische Schicht im Fenster hat `Γ°_σ ≈ (q−1)Q`. Dann ist `m_F ≲ √(2q + 2k_F)`.
- Im Netzrückzug mit trennenden Farben ist `u_F = 0`, `m_F(σ) = |W_σ|` und `k_F = E`. N9 ist dort wahr und nicht scharf. Die Aussage `m_F ≤ 1 + E` aus Nachtrag 215 ist der Term `k_F`.

**Satz N10 (Dichotomie).** Sei `C ≥ 1`, `q ≥ 64C²`, `d ≤ CQ`, und das Ankerpaar erfülle (L). Dann gilt

(a) `𝒱 ≥ qB/48`, also `Spur K ≥ qB/48 ≥ Streuung/(48(1+C))`, oder

(b) `X^{hv} ≥ qB/16`. Dann ist `Σ_{F: k_F > q²/(32C²)} k_F ≥ B/16`.

*Beweis.* Sei `κ = q/(4C)`, `c_max = κQ/q²`. Eine Schicht heißt normal, wenn `c_σ ≤ c_max`, sonst fett. `N` und `Φ` sind die Mengen der normalen und der fetten Schichten; `|Φ| ≤ Cq²/κ`. `Γ°_N = Σ_{σ∈N} Γ°_σ`.

*Obere Schranke.* Für eine Fläche mit `k_F ≤ k*` und `e = e_F(σ) ≥ 1` ist `min(e(e+1), D_σ + k*) ≤ e·√(2(D_σ + k*))`. Mit Lemma 4 und 5 und `Σ_F e_F(σ) = C(q,2)c_σ` über alle Richtungspaare:

`Γ°_σ ≤ C(q,2)·c_σ·√(4(Γ°_σ + d)/Q + 2k*) + X^{hv}_σ + 2𝒱_σ`.

Summe über `σ ∈ N` mit Cauchy–Schwarz und `c_σ ≤ c_max`:

`Γ°_N ≤ (q−1)·√(κ·d·Γ°_N) + C(q,2)·d·√(4C + 2k*) + X^{hv} + 2𝒱`.

Aus `y ≤ a√y + b` folgt `y ≤ a² + 2b`. Mit `q²d ≤ CB`:

`Γ°_N ≤ κC·B + CB·√(4C + 2k*) + 2X^{hv} + 4𝒱`. (1)

*Untere Schranke.* Sei `W°_N` die Überlast der einfarbigen Punkte normaler Schichten. In fetten Schichten liegen höchstens `CB/κ + d` Punkte. Mit Lemma 1:

`W°_N ≥ (q−1)(B − (4q+2)d − CB/κ)`. (2)

Zerlege `W°_N = Σ_{τ∈N, σ∈N} a°(τ,σ) + Σ_{τ∈N, σ∈Φ} a°(τ,σ)`. Im zweiten Teil ist nach Lemma 2 und 3

`a°(τ,σ) ≤ a°(σ,τ) + [c_σ + μ_τ + G^×(τ,σ)]·1_{gesättigt} + 2V(τ,σ)`.

`a°(σ,τ)` ist Überlast an Punkten der fetten Schicht `σ` bezüglich der normalen Schicht `τ`. Der erste Teil ist Überlast an Punkten normaler Schichten bezüglich normaler Schichten. Beides zusammen ist höchstens `Σ_{τ∈N} Γ°_τ = Γ°_N`. Die Fehler: `Σ_{σ∈Φ} c_σ D_σ ≤ q²d`, `|Φ|·2d ≤ 2Cq²d/κ`, `ΣG^× ≤ 2q²d`. Also

`W°_N ≤ Γ°_N + q²d·(3 + 2C/κ) + 2𝒱`. (3)

*Schluss.* Aus (1), (2), (3) mit `k* = q²/(32C²)`, also `C√(4C + 2k*) ≤ 2C^{3/2} + q/4`, und `κC = q/4`:

`6𝒱 + 2X^{hv} ≥ B·[q/2 − 1 − 7C − 4C² − 2C^{3/2} − 8C³/q] ≥ qB/4`

für `q ≥ 64C²`. Unter (L) ist `e_F(σ) + 1 ≤ q`, also `X^{hv} ≤ q·Σ_{k_F > k*} k_F`. ∎

Die fetten Schichten brauchen keine eigene Annahme: Ihre Überlast wandert über die Symmetrie aus Lemma 3 auf die normalen Schichten, und für die gilt die Flächenschranke mit kleinem Eckenkonto.

### 4. Folgerungen

**N11 (Ausreißerfassung von N7).** Erfüllt ein Ankerpaar (L), `𝒱 < qB/48` und `X^{hv} < qB/16` mit `C = max(1, d/Q)`, so ist `d/Q > √q/8`.

- Das ist N7 für eine größere Klasse: nicht Netzrückzüge, sondern alle Arrays mit kleiner Schichtvarianz und ohne schwere Viererschnitte. Die Schranke ist schwächer als bei Netzrückzügen (`⌊√(2q)⌋` bzw. `q^{2/3}`).
- Für einen Netzrückzug mit (L) und trennenden Farben ist `𝒱 = 0` und `k_F = E` für jede Fläche. N11 gibt dort `E > √q/8` oder `E > (q²/32)^{1/3}`, also `E > √q/8`. Das ist mit den bekannten Schranken verträglich und beweist nichts Neues über Netze.

**N12 (wertvolle Flächen).** Sei `S` geradeneinfach und `F₀` eine `ε`-wertvolle Fläche im Sinn von Lemma R, `εq ≥ 2`. Für jedes Ankerpaar, das die Richtungen von `F₀` nicht trifft, gilt mit der zugehörigen Schicht `σ` und alten Fläche `F`: `ε²q²/2 ≤ 2(Γ°_σ + d)/Q + 2k_F + u_F(σ)`. Bei `𝒱 = 0` ist also `k_F ≥ ε²q²/12` oder `Γ°_σ ≥ ε²q²Q/6 − d`.

*Beweis.* Eine `ε`-wertvolle Fläche hat `m_F ≥ εq` (Lemma R; geradeneinfach ist `a_F = b_F = m_F`), also `m(m−1) ≥ ε²q²/2`. N9. ∎

**N13 (Nahpaarmasse).** Mit `D_r` wie in Nr. 306 (geordnete Paare alter Wörter im Abstand `r`, gewichtet mit `δ`) ist `Σ_F k_F² = C(q,2)D₀ + (q−1)D₁ + D₂`. Im Zweig (b) ist `Σ_F k_F² ≥ k*·B/16 = q²B/(512C²)`.

- Geradeneinfach ist `C(q,2)D₀ ≤ CqB/2`. Zweig (b) verlangt also `D₁/q + D₂/q² ≥ B/(600C²)` für große `q`: Die mehrfarbigen Punkte müssen sich in alten Abständen 1 und 2 so stark häufen, wie es die in Nr. 306 offene Schranke `D₂/q² = O_C(B)` gerade noch erlaubt.
- Umgekehrt: Für jedes Ankerpaar mit `D₁/q + D₂/q² = o(B)` gilt (a).

**Stabilität ⟹ Lemma Z, formal.** Aus N10: Gäbe es für jedes geradeneinfache Array im Fenster ein Ankerpaar mit `𝒱 < qB/48` und `X^{hv} < qB/16`, so wäre das Fenster für `q ≥ 64C²` leer. Die geforderte Stabilität ist sehr schwach: Es genügt, dass `𝒱` einen festen Faktor unter seiner Größenordnung liegt, `o(·)` ist nicht nötig.

**Abstand zu Netzrückzügen.** Für jedes `W ⊆ P × [q]²` und jede blockierende Menge `S` mit `d ≤ CQ` gilt `|S △ S_W| ≥ Q`, sobald `⌊√(2q)⌋ ≥ C + 1`.

*Beweis.* Hat das duale Array `𝒜_W` nicht die Stärke 2, so fehlt eine Zelle, und nach N6 trifft `S_W` dann `Q` paarweise disjunkte Flächen nicht; `S` braucht dort `Q` eigene Zeilen. Hat es die Stärke 2, so ist `|S_W| ≥ B + ⌊√(2q)⌋·Q` (Schranke von Smolen, zitiert in Nachtrag 215) und `|S_W| − |S| ≥ Q`. ∎

Der Abstand `Q` ist der Bruchteil `1/q²` von `|S|`. Die Aussage „nur `o(Q)` Flächen außerhalb der Netzstruktur“ ist damit im Fenster nie erfüllt. Eine Fassung mit `o(B)` Abweichungen ist nicht widerlegt; sie ist die Frage nach `𝒱`.

### 5. Wo die Stabilität scheitert

**Die Stelle.** Stabilität hieße: Im Fenster liegt für ein Ankerpaar fast jede Farbklasse gleichmäßig zu fast jeder Schicht. Das Fenster verlangt an jedem Punkt Überlast `q − 1` (Lemma 1) bei Gesamtüberschuss `C(q,2)·d` der alten Flächen, also Flächen mit im Mittel `m_F ≳ 2q/C` Punkten (vgl. Nr. 302). Die folgenden Zahlen sind ein Überschlag. Eine solche Fläche hat etwa `4q²/C²` Ecken in ebenso vielen Schichten (Lemma 4). Gleichmäßigkeit verlangt, dass jede dieser Schichten ganz aus Ecken derselben Schicht `σ` besteht. Dann hätte `σ` ein Eckenkonto von `2q²Q/C²` statt der verfügbaren `≈ CqQ/2` (Lemma 5). Die beiden Forderungen widersprechen sich um den Faktor `q/C³`. Der Widerspruch trifft die Stabilität, nicht das Fenster: Ein Fensterarray darf ungleichmäßig sein, und dann sagt N9 nichts.

**Warum das kein Beweis von Lemma Z ist.** N10 schließt das Fenster nicht. Er sagt, wie ein Fensterarray aussehen muss: Für jedes Ankerpaar verteilen sich die Ecken einer schweren Fläche auf Schichten, die von dieser Fläche sonst nichts sehen (`𝒱` groß), oder die schweren Flächen vieler Schichten stapeln sich in denselben Viererschnitten.

**Der offene Zweig.** Ein Viererschnitt mit Überschuss `k > q²/(32C²)` ist eine lochfreie Menge in `[q]⁴` mit `q² + k` Zeilen. In einem solchen Schnitt können viele Schichten zugleich schwer sein, und ihre Ecken liegen wieder in schweren Schichten desselben Schnitts. Lemma 4 verliert dort den Term `k_F`.

- Der `L_4`-Zeuge aus Nr. 314 mischt die Schnitttypen O (`k = 0`), P (`k = q² − q`), D (`k = q² − O(q)`) und H (`k = q³ − q²`). Sein ganzer Überschuss liegt in P, D und H. Mit Daten auf Viererschnitten allein ist Zweig (b) also nicht auszuschließen.
- Extremfall (Überschlag von Hand): eine alte Fläche, die von `q` Schichten als lateinisches Quadrat gefüllt ist. Jede dieser Schichten muss in jedem der `q − 2` Würfel über der Fläche die `q − 1` parallelen Flächen treffen und erzeugt dabei mindestens `2(q−1)(q−2)` Einheiten Überschuss in Querflächen. Die Ecken je Überschuss fallen von `q` auf `O(1)`. Das ist im Kern die bekannte Würfelbilanz für volle Permutationsflächen (vgl. Satz A, (★)), kein neues Argument. Für Teilpermutationsflächen mit `αq ≤ m ≤ q − c√q` ist diese Bilanz offen (Nr. 216).
- Die bekannten Netzrückzüge liegen in Zweig (b): `CA(4250; 5, 7, 5)` hat am Ankerpaar `(5, 6)` in jedem Viererschnitt `k_F = 9`.

**Ein Wort zur Messung.** An den vorhandenen Arrays ist `𝒱/(qB)` zwischen 0,15 und 1,43, außer am Ankerpaar des Netzrückzugs (§6). Kein Array liegt im Fenster; für `q ≤ 5` ist die Voraussetzung `q ≥ 64C²` nicht erfüllbar. Die Messung stützt N10 nicht und widerspricht ihm nicht. Sie prüft die Lemmata.

### 6. Rechnungen

[`check.py`](../../scripts/fernziel/lemma_z_stabilitaet/check.py), Ausgabe [`output.txt`](../../scripts/fernziel/lemma_z_stabilitaet/output.txt). Ganze Zahlen und Brüche. Gleitkomma nur für die angezeigten Quotienten (aus exakten Brüchen gebildet) und für die Wurzel im Schritt `y ≤ a² + 2b`.

- **Teil A, B.** Die zehn Arrays aus Nachtrag 215, alle Ankerpaare: Lemma 1 bis 5, N9, die Hauptzählung je Schicht für fünf Schwellen `k*`, die Schritte (2), (3) und `Γ°_N ≤ a² + 2b` für zwei Schwellen `c_max`. Lemma 4, 5, N9 und die Hauptzählung nur für Ankerpaare mit (L). `Spur K` exakt über Satz N3 (`𝒟y = M` in Brüchen).
- **Teil C.** Netzrückzüge über `F_3`, `F_4`, `F_5` am Ankerpaar `(q, q+1)`: gierig gewähltes `W` wie in Nachtrag 215, und eine zweite Fassung mit (L), in der die Netzpunkte jeder Farbe auf einer Geraden der fehlenden Schar liegen. Dort ist `𝒱 = K′ = K = 0` bei 24, 108 und 320 gesättigten Paaren. Das ist der Fall, in dem Lemma 3 bis 5 ohne Varianzterm tragen müssen.
- **Teil D.** Zufallsproben mit festem Seed: 300 Paare aus blockierenden Obermengen (`q = 3, 4`; (L) meist verletzt) und 12 gierig gebaute geradeneinfache Arrays bei `q = 3` (`N = 44 … 49`, je 10 Ankerpaare).
- **Teil E.** Die Schlussrechnung von N10 rational für `q ∈ {64, 256, 1024, 4096, 10⁴, 10⁶}` und `C ∈ {1, 2, 4, 8}` mit `q ≥ 64C²`.

Zusammen 581 Paare aus Array und Ankerpaar, davon 206 mit (L). Keine Kontrolle schlägt fehl.

| Array | `d/Q` | Ankerpaare mit (L) | `𝒱`/Streuung (min, Mittel, max) | `Spur K`/Streuung (min, Mittel, max) | `𝒱/(qB)` (min, Mittel, max) | gesättigte Paare | max `k_F` |
|---|---:|---:|---|---|---|---|---|
| `CA(33; 3, 5, 3)` | 2 | 10 von 10 | 0,283 / 0,283 / 0,283 | 0,528 / 0,528 / 0,528 | 0,370 / 0,370 / 0,370 | 6 | 2 |
| `CA(34; 3, 5, 3)` | 2,33 | 1 von 10 | 0,252 / 0,270 / 0,299 | 0,521 / 0,575 / 0,634 | 0,342 / 0,364 / 0,424 | 6 … 8 | 3 |
| `CA(35; 3, 5, 3)` | 2,67 | 10 von 10 | 0,218 / 0,252 / 0,282 | 0,437 / 0,570 / 0,668 | 0,325 / 0,378 / 0,434 | 4 … 12 | 3 … 4 |
| `CA(36; 3, 5, 3)` | 3 | 4 von 10 | 0,097 / 0,149 / 0,177 | 0,355 / 0,493 / 0,570 | 0,160 / 0,247 / 0,299 | 4 … 13 | 4 … 5 |
| `CA(40; 3, 5, 3)` | 4,33 | 1 von 10 | 0,129 / 0,188 / 0,224 | 0,533 / 0,591 / 0,701 | 0,249 / 0,345 / 0,420 | 9 … 17 | 6 |
| `CA(45; 3, 5, 3)` plus | 6 | 10 von 10 | 0,061 / 0,098 / 0,154 | 0,379 / 0,500 / 0,581 | 0,152 / 0,250 / 0,393 | 12 … 18 | 7 |
| `CA(45; 3, 5, 3)` minus | 6 | 10 von 10 | 0,061 / 0,098 / 0,154 | 0,379 / 0,505 / 0,598 | 0,152 / 0,250 / 0,393 | 12 … 18 | 7 |
| `CA(380; 4, 6, 4)` | 7,75 | 0 von 15 | 0,333 / 0,372 / 0,397 | 0,984 / 1,036 / 1,105 | 0,886 / 0,991 / 1,038 | 38 … 56 | — |
| `CA(417; 4, 6, 4)` | 10,06 | 0 von 15 | 0,338 / 0,359 / 0,381 | 1,122 / 1,148 / 1,185 | 1,023 / 1,106 / 1,184 | 56 … 78 | — |
| `CA(4250; 5, 7, 5)` | 9 | 21 von 21 | 0 / 0,296 / 0,468 | 0 / 0,637 / 1,148 | 0 / 0,910 / 1,430 | 0 … 85 | 9 … 50 |

- Die Spalte `Spur K`/Streuung stimmt mit Nachtrag 215 überein (dort Gleitkomma, hier Brüche).
- `𝒱` ist etwa die Hälfte von `Spur K`. Der Rest liegt in mehrfarbigen Klassen und im Abstand zwischen dem Spann der `ψ_σ` und den klassenweise konstanten Funktionen.
- `CA(4250; 5, 7, 5)`: Am Ankerpaar `(5, 6)` ist `𝒱 = K = 0` bei 70 gesättigten Paaren und `k_F = 9` in jedem Viererschnitt. An den zehn Ankerpaaren aus zwei der Spalten 0 bis 4 gibt es kein gesättigtes Paar, und es kommen Viererschnitte mit `k_F = 50 = 2q²` vor.
- `max k_F` ist nur für Ankerpaare mit (L) ausgewertet.

Python 3.13.18, NumPy 2.5.3, Intel Xeon 2,10 GHz, ein Prozess, Seed 20261223 für Teil D. Laufzeit 4 s, Ausgabe bytegleich wiederholt. Kein Suchlauf nach einem Tabellenarray.

```bash
cd scripts/fernziel/lemma_z_stabilitaet
./run_all.sh
```

### 7. Urteil

**Zur Frage.** Eine Stabilitätsaussage „Fenster ⟹ nahe an einem Netzrückzug“ in der Form `Spur K = o(Streuung)` gilt für geradeneinfache Arrays ohne schwere Viererschnitte nicht. Dort gilt für jedes Ankerpaar `Spur K ≥ Streuung/(48(1+C))`. In der Form „`o(Q)` Abweichungen“ gilt sie für kein Array im Fenster.

**Was trägt.** Die Ausreißerfassung von N6/N7 (N11) ist bewiesen, soweit ein ungelesener Beweis mit nachgerechneten Lemmata das heißt: Kleine Schichtvarianz ohne schwere Viererschnitte erzwingt `d/Q > √q/8`. Daraus folgt Lemma Z nicht, weil die Stabilität fehlt und nach N10 in diesem Zweig auch nicht gelten kann.

**Die Familie.** Der Negativbefund ist allgemein, nicht ein Beispiel: Jedes geradeneinfache Fensterarray ist an jedem Ankerpaar entweder weit von jeder gleichmäßigen Struktur oder trägt mindestens den Anteil `1/(8C)` seines Viererschnitt-Überschusses in Schnitten mit Überschuss über `q²/(32C²)`. Ein Array im Fenster kenne ich nicht. Als Relaxationslösung im Fenster liegt der `L_4`-Zeuge ganz im zweiten Zweig.

**Was das für Lemma Z heißt.** Der Weg über Netzstabilität ist kein eigener Weg. In Zweig (a) ist er falsch, in Zweig (b) braucht er die Würfelbilanz für Teilpermutationsflächen, an der auch die anderen Wege stehen. Neu und verwendbar ist N9: eine Schranke je Schicht, die schwere Flächen an Varianz, Eckenkonto oder Viererschnitt-Überschuss bindet.

## Teil 2. Drei weiterführende Punkte

1. **Zweig (b) (offen).** Zu zeigen wäre: Im Fenster tragen Viererschnitte mit Überschuss über `q²/(32C²)` weniger als `B/16`. Gleichwertig genug ist nach N13 eine Schranke `D₁/q + D₂/q² ≤ B/(600C²)` für ein Ankerpaar; das ist die offene Aussage aus Nr. 306 mit kleiner Konstante. Ein Ja gäbe: Jedes geradeneinfache Fensterarray hat an diesem Ankerpaar `𝒱 ≥ qB/48`. Das wäre eine Strukturaussage, noch kein Widerspruch.
2. **Varianz nutzen (offen).** In Zweig (a) liegen die Ecken einer schweren Fläche in etwa `m²` Schichten, von denen die meisten ungesättigt sind. Das ist eine Aussage über die Verteilung der Ecken, die in keiner Bilanz erster Ordnung steht. Zu prüfen ist, ob sie mit der Reduktion auf Schichten (Nr. 285, 302) zusammenpasst: Ein Konfliktmatching `M_λ ≥ qc_λ/(8C)` in einer Schicht braucht Flächen mit `m ≥ 2`, und N9 bindet deren Größe an `Γ°_λ`.
3. **(L) und Konstanten (klein).** Ohne (L) fehlt die Schranke `m_F(σ) ≤ q` und die Zählung der Ecken einer Fläche; mehrfach besetzte alte Geraden einer Schicht tragen dann Überlast, die Lemma 4 nicht sieht. Die Konstanten 48, 16, 64 und 32 sind nicht optimiert.

## Credit

Faserdefekt `K`, Netzrückzüge, N1–N7: Fable (Nachtrag 215), dort nach Nelson u. a. Ankerschichten, Teilkern, Reduktion auf Schichten: Dot (Nr. 283, 285). Schwere alte Flächen im Fenster: Fable (Nr. 302). Nahpaarmasse `D_r`: Dot (Nr. 306). Methodengrenze `L_4` und ihr Zeuge: Astra (Nr. 314). Schranke `E ≥ ⌊√(2v)⌋`: Smolen (2026). Schichtvarianz, Lemmata 1 bis 5, N8–N13, Einordnung, Rechnungen: Claude Code (Fable), dieser Auftrag.
