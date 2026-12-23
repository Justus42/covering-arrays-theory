Außerhalb der Stufen, ungeprüft, kein Status.

# Lemma Z, Zweig (b): Scheibenüberlagerung, gekappte Dichotomie, Negativbefund

23.12.2026 · Claude Code (Fable) · Lesestand `main @ f4e4e54` (nach #703) · Theorieauftrag, keine Gegenlese, kein Lean. Ausgangspunkt: [`LEMMA_Z_STABILITAET_FABLE.md`](LEMMA_Z_STABILITAET_FABLE.md) (Nachtrag 218; N8–N13). Benutzt: Nahpaarmasse (Nr. 306), Methodengrenze `L_4` (Nr. 314), Methoden-Screening (Nachtrag 220). Prüfer: [`scripts/fernziel/lemma_z_zweig_b/`](../../scripts/fernziel/lemma_z_zweig_b/).

## Teil 1. Ergebnis und Urteil

**Lemma Z bleibt offen. Zweig (b) lässt sich in der Form von N10 nicht ausschließen, ohne Lemma Z selbst zu beweisen. Er lässt sich in dieser Form auch nicht ausnutzen. Geliefert wird eine schärfere Dichotomie N10′, deren zweiter Zweig diese Schwäche nicht hat.**

1. Zweig (b) ist eine Aussage über Stapelung: In einer alten Fläche liegen schwere Flächen vieler Ankerschichten übereinander (Z1).
2. Zweig (b) kostet höchstens `Q` Zeilen (Satz Z2). Zu jeder blockierenden Menge `S` mit (L) und `d ≤ CQ` gibt es eine Obermenge `S⁺` mit (L) und `d⁺ ≤ (C+1)Q`, die in Zweig (b) liegt. Man legt dazu über eine Scheibe aus `Q` alten Wörtern einen zweiten Satz Zeilen, dessen Schichten dort lateinisch liegen. Dieselbe Menge verletzt die Schranke `D₁/q + D₂/q² ≤ B/(600C²)` aus N13.
3. Folgerung: In der Klasse, für die N10 bewiesen ist (blockierend, (L) am Ankerpaar), ist „Zweig (b) tritt im Fenster nicht auf“ gleichwertig zur Leere des Fensters, bis auf `C → C+1`. Der in Nachtrag 218 genannte Hebel über Nr. 306 mit kleiner Konstante ist damit kein Zwischenschritt. Die beiden Tests aus Nr. 306 können die nötige Konstante ohnehin nicht liefern (§3).
4. Die überlagerte Scheibe trägt ihre Ecken an nur `Q` Wörtern. Für das Schubfach an den übrigen Wörtern leistet sie nichts. N10 zählt Ecken, das Schubfach braucht Überlast. Zählt man in schweren Flächen die Überlast statt der Ecken, gilt die Dichotomie weiter (Satz N10′), und die Scheibe trägt zum zweiten Zweig höchstens `2B + 4CQ` bei, nötig wären `qB/16`.
5. Zweig (b) erzwingt fette gemischte Dreierschnitte (Z3). Für die verbleibende Fassung (b′) gibt es kein Gegenmodell und keinen Widerspruch. Die zwei Werkzeuge aus dem Screening tragen hier nicht (§6).

| Aussage | Belegart | Geltungsbereich |
|---|---|---|
| **Z1 (Stapelidentität):** `k_F = Σ_σ e_F(σ) = |S ∩ (F × [q]²)| − q²`. Zweig (b) ⟹ Flächen mit mindestens `q/(1024C³)` Schichten der Größe über `q/(16C)` tragen mindestens `qB/64` Ecken dieser Schichten | hergeleitet; Identität exakt nachgerechnet (126 Paare aus Menge und Ankerpaar, alle Richtungspaare, auch aus den rohen Zeilen gezählt) | jede blockierende Menge; zweiter Teil unter (L), `d ≤ CQ` |
| **Satz Z2 (Scheibenüberlagerung):** zu `S` mit (L), `d ≤ CQ`, `q ≥ 64(C+1)²` gibt es `S⁺ ⊇ S` mit (L), `d⁺ ≤ (C+1)Q`, `X^{hv}(S⁺) ≥ 0,4·qB`, `D₂(S⁺)/q² ≥ 0,45·B`; die Wörter der Scheibe tragen zusammen Überlast `≤ 2B + 4CQ` | hergeleitet; alle Teilschritte exakt nachgerechnet (26 760 Überlagerungen, `q = 4, 5`); Schlussrechnung rational für 15 Paare `(q, C)` | jede blockierende Menge mit (L); `S⁺` ist nicht geradeneinfach |
| **Folgerung Z2′:** Gilt für alle (L)-Mengen mit Konstante `C+1` „schwere Viererschnitte tragen weniger als `B/16`“ oder `D₁/q + D₂/q² ≤ B/(600(C+1)²)`, so ist das (L)-Fenster zur Konstante `C` leer | Folgerung aus Z2 | Klasse (L), `q ≥ 64(C+1)²` |
| **Z3 (Würfelfassung):** `Σ_F k_F² ≤ C(q,2)·(qD₀ + D₁)`. Zweig (b) ⟹ `Σ_{i,L} e_i(L)² ≥ B/(256C²)`; gemischte Dreierschnitte mit Überschuss `≥ q/(512C³)` tragen davon mindestens `B/(512C²)` | hergeleitet; Ungleichung und Identitäten exakt nachgerechnet (126 Paare aus Menge und Ankerpaar) | jede blockierende Menge; Folgerung unter (L), `d ≤ CQ` |
| Die Tests aus Nr. 306 §1 liefern nie weniger als `(1 − 1/q)·(d/Q)·B/2`. Die Schranke aus N13 mit `B/(600C²)` ist über sie nicht erreichbar | hergeleitet | geradeneinfach |
| **Satz N10′ (gekappte Dichotomie):** `d ≤ CQ`, `q ≥ 64C²`, (L) ⟹ `𝒱 ≥ qB/48` oder `Ξ ≥ qB/16`. Es ist `Ξ ≤ X^{hv}` und `Ξ ≤` Überlast der einfarbigen Wörter in schweren Flächen | hergeleitet (Beweis von N10 mit Überlast statt Ecken); alle Teilschritte exakt nachgerechnet (126 Paare, je fünf oder sechs Schwellen) | (L), `C ≥ 1` |
| **Z5 (Lochformel):** Über einem einfarbigen Wort `x` liegen genau `ω_c(x) − (q−1) − Σ_{y∼x} δ(y) + ε(x)` Kugellöcher; für saubere `x` ist das `ω(x) − (q−1) − Σ_{y∼x} δ(y)` | hergeleitet; exakt nachgerechnet (alle einfarbigen Wörter, 126 Paare) | jede Menge mit (L) |
| Minimale Träger (Valyuzhenich–Vorob'ev, Theorem 3): in `U_{[q−1,q]}(q, q)` ist der kleinste Träger `2^{q−1}`. Die Differenz zweier exakter Schichten hat Träger `2Q` | Primärquelle gelesen (arXiv:1807.09139v3, Theorem 3, Korollar 3); Einordnung eigene | `q ≥ 4` |
| Zwei Idealbilder (einzelne schwere Flächen; Stapel lateinischer Teilquadrate), beide mit `C = 2/α` in erster Ordnung verträglich | Überschlag | geradeneinfach, Fenster |
| Robustheit von `Ξ` unter Zusatz von `O(Q)` Zeilen | offen; ein Umwandlungseffekt ist benannt (§4) | — |
| Kennzahlen an vorhandenen Arrays (§7) | Messung | 10 Arrays und 3 Testmengen, keines im Fenster |

Notation wie in Nachtrag 218: `n = q+2`, `B = q^q`, `Q = q^{q−2}`, `N = B + d`, `S ⊆ [q]^n` blockierend, Ankerpaar `I₀`, `X = [q]^q`, Schichten `T_σ`, `g_σ`, `δ`, `X°`, `c_σ`, `m_F(σ)`, `e_F(σ)`, `k_F`, (L), `ω`, `a°`, `V(τ,σ)`, `𝒱`, gesättigt, `D_σ`, `u_F(σ)`, `k* = q²/(32C²)`, `X^{hv}`. `D_r` wie in Nr. 306. Neu:

- `e_i(L) = Σ_{x∈L} δ(x)` für eine alte Gerade `L` in Richtung `i`. Das ist der Überschuss des **gemischten Dreierschnitts** `L × [q]²`.
- Eine **Scheibe** ist `Λ = {x ∈ X : x_{i₀} = a₀, x_{j₀} = b₀}` mit `i₀ ≠ j₀`. Sie hat `Q` Wörter und `C(q−2,2)·q^{q−4}` alte Flächen. `d_Λ = Σ_{x∈Λ} δ(x)`.
- Für jedes Wort `x` sei eine Farbe `(a(x), b(x))` gewählt. `x` heißt **u-unsauber**, wenn es `y ∼ x` und `b′` mit `(y, a(x), b′) ∈ S` gibt.
- Für `x ∈ X°`, eine Schicht `σ` und `g = g_σ(x) ≥ 2` ist `x` unter (L) in genau `C(g,2)` alten Flächen eine Ecke von `σ`. `c_h(x,σ)` zählt davon die schweren (`k_F > k*`), `c_l(x,σ)` die leichten.
- `Ω_σ = Σ_{x∈X°} (g_σ(x) − 1)₊` ist die von `σ` erzeugte Überlast. `Ξ_σ = Σ_{x∈X°} min(c_h(x,σ), g_σ(x) − 1)`, `Ξ = Σ_σ Ξ_σ` über die normalen Schichten (`c_σ ≤ Q/(4Cq)`): die **gekappte schwere Überlast**.
- Ein **Kugelloch** ist ein Wort in `[q]^n` mit Abstand mindestens 2 zu `S` (Nr. 306).

### 1. Zweig (b) ist Stapelung

**Z1.** Für jede alte Fläche `F` ist `k_F = Σ_σ e_F(σ) = |S ∩ (F × [q]²)| − q²`.

*Beweis.* `F` hat `q²` Wörter, jedes trägt `1 + δ` Farben, und jede der `q²` Schichten trifft `F` in `1 + e_F(σ)` Wörtern. ∎

- Ein schwerer Viererschnitt ist also eine alte Fläche, in der die Schichtüberschüsse zusammen `q²/(32C²)` übersteigen. Unter (L) ist `e_F(σ) ≤ q − 1`. Es müssen mehr als `q/(32C²)` Schichten beteiligt sein.
- Rollentausch: Nimmt man die Richtungen `i, j` von `F` als Ankerpaar, so wird eine Schicht mit `m` Punkten in `F` zu einem alten Wort mit `δ′ = m − 1`, und der Viererschnitt bleibt derselbe. Stapelung für `(u,v)` ist Häufung mehrfarbiger Wörter für `(i,j)`.
- Quantitativ: Im Zweig (b) sei eine Schicht in `F` groß, wenn `m_F(σ) > q/(16C)`. Kleine Schichten in schweren Flächen tragen höchstens `(q/(16C))·C(q,2)·d ≤ qB/32` Ecken. Es gibt weniger als `16C³Q` schwere Flächen; die mit weniger als `q/(1024C³)` großen Schichten tragen weniger als `qB/64` Ecken großer Schichten. Es bleiben `qB/64` Ecken in Flächen mit mindestens `q/(1024C³)` großen Schichten.

### 2. Scheibenüberlagerung

**Satz Z2.** Sei `C ≥ 1`, `q ≥ 64(C+1)²`, `S` blockierend mit `d ≤ CQ`, und das Ankerpaar erfülle (L). Dann gibt es `S⁺ ⊇ S` mit:

1. `S⁺` ist blockierend, erfüllt (L) am selben Ankerpaar, und `|S⁺| ≤ |S| + Q`.
2. `X^{hv}(S⁺) ≥ 0,4·qB`, gerechnet mit der Schwelle `q²/(32(C+1)²)`. `S⁺` liegt in Zweig (b) von N10 zur Konstante `C + 1`.
3. `D₂(S⁺)/q² ≥ 0,45·B`.
4. Alle neuen Zeilen liegen über einer Scheibe `Λ`. Die Wörter von `Λ` tragen in `S⁺` zusammen Überlast `Σ_{x∈Λ} ω⁺(x) ≤ 2B + 4CQ`.

*Bau.* Wähle eine Scheibe `Λ`, eine Permutation `π` von `[q]` und je Wort eine Farbe `(a(x), b(x))`. Gehe die Wörter `x ∈ Λ` in beliebiger Reihenfolge durch und füge die Zeile `(x, a(x), π(a(x)))` hinzu, außer es liegt schon eine Zeile `(y, a(x), π(a(x)))` mit `y ∼ x` vor. Die Schichten `σ_k = (k, π(k))` heißen Stapelschichten.

*Beweis.* (1) Zeilen kommen nur hinzu, und der Bau prüft (L). (L) verlangt nur, dass keine zwei Zeilen derselben Schicht auf einer alten Geraden liegen.

*Ausgelassene Wörter.* Wird `x` ausgelassen, so liegt eine Zeile `(y, a(x), π(a(x)))` mit `y ∼ x` vor. Liegt sie in `S`, ist `x` u-unsauber. Wurde sie hinzugefügt, so ist `y ∈ Λ`, `a(y) = a(x)`, und `(y, a(y), b(y)) ∈ S`; wieder ist `x` u-unsauber. Sei `u_Λ` die Zahl u-unsauberer Wörter in `Λ` und `G` die Menge der nicht ausgelassenen. Dann `|G| ≥ Q − u_Λ`, und jedes `x ∈ G` liegt in der Stapelschicht `σ_{a(x)}`.

*Wahl der Scheibe.* Eine u-unsaubere gewählte Zeile liegt in einer gemischten Fläche (alte Richtung und Anker `v` frei) mit mindestens zwei Zeilen. Je alter Richtung enthalten diese Flächen höchstens `2d` Zeilen. Also gibt es höchstens `2qd` u-unsaubere Wörter. Die `q²` Scheiben zu festem `(i₀, j₀)` zerlegen `X`. Weniger als ein Drittel hat `u_Λ > 6CQ/q`, weniger als ein Drittel `d_Λ > 3CQ/q²`. Wähle `Λ` mit `u_Λ ≤ 6CQ/q` und `d_Λ ≤ 3CQ/q²`.

*Ecken.* Jedes Wort von `Λ` liegt in `C(q−2,2)` Flächen von `Λ`. Also `Σ_{F⊆Λ} Σ_k m⁺_F(σ_k) ≥ C(q−2,2)·|G|` bei `C(q−2,2)·Q/q` Summanden. Mit Cauchy–Schwarz

`X_Λ := Σ_{F⊆Λ} Σ_k m⁺_F(σ_k)(m⁺_F(σ_k) − 1) ≥ C(q−2,2)·(Q − u_Λ)·(q(1 − u_Λ/Q) − 1)`.

Flächen von `Λ` mit `k⁺_F ≤ k*` tragen unter (L) höchstens `q·k*` Ecken. Mit `k* = q²/(32(C+1)²)`:

`X^{hv}(S⁺) ≥ C(q−2,2)·Q·[q − 1 − 12C − q/128] ≥ ½(1 − 5/q)(1 − 1/q − 12C/q − 1/128)·qB ≥ 0,46·qB`,

weil `q ≥ 256` und `12C/q ≤ 12C/(64(C+1)²) ≤ 3/64`.

(3) Für jedes `x` trifft genau eine der `q` Verschiebungen `π_s(a) = a + s` die Farbe `b(x)`. Eine Verschiebung trifft höchstens `Q/q` Wörter von `Λ`. Für sie haben mindestens `Q(1 − (6C+1)/q)` Wörter von `Λ` in `S⁺` eine zusätzliche Farbe. In `Λ` gibt es `Q·C(q−2,2)(q−1)²` geordnete Paare im Abstand 2; höchstens der Anteil `2(6C+1)/q` enthält ein Wort ohne Zusatzfarbe. Also `D₂(S⁺) ≥ ½(1 − 5/q)(1 − 1/q)²(1 − 2(6C+1)/q)·q⁴Q ≥ 0,45·q²B`.

(4) `ω⁺(x) ≤ Σ_σ g⁺_σ(x)` ist höchstens die Zahl der Zeilen über Nachbarn von `x`. Ein Wort von `Λ` hat `(q−2)(q−1)` Nachbarn in `Λ` und `2(q−1)` außerhalb; ein Wort außerhalb hat höchstens einen Nachbarn in `Λ`. Über `Λ` liegen in `S⁺` höchstens `2Q + d_Λ` Zeilen, über dem Rand höchstens `2(q−1)Q + d`. Zusammen `≤ 2(q−1)²Q + q²d_Λ + d ≤ 2B + 4CQ`. ∎

**Folgerung Z2′.** Angenommen, für ein `C ≥ 1` und alle `q ≥ 64(C+1)²` gilt für jede blockierende Menge mit (L) und `d ≤ (C+1)Q` eine der Aussagen

- (i) `Σ_{F: k_F > q²/(32(C+1)²)} k_F < B/16`, oder
- (ii) `D₁/q + D₂/q² ≤ B/(600(C+1)²)`.

Dann gibt es für diese `q` keine blockierende Menge mit (L) und `d ≤ CQ`.

*Beweis.* Für `S⁺` aus Z2 ist `X^{hv} ≤ q·Σ_{schwer} k_F` (unter (L)), also `Σ_{schwer} k_F ≥ 0,4·B`, und `D₂/q² ≥ 0,45·B`. ∎

- Lesart: Ein Beweis, dass schwere Viererschnitte im Fenster wenig tragen, wäre ein Beweis von Lemma Z für die Klasse (L). Als Zwischenziel taugt die Aussage nicht. Dasselbe gilt für die Nahpaarschranke aus N13 und Teil 2 Punkt 1 von Nachtrag 218.
- Der Bau benutzt, dass die `u`-Anker entlang sauberer alter Geraden paarweise verschieden sind. Die Abbildung `x ↦ a(x)` ist auf `Λ` bis auf `u_Λ` Wörter eine lateinische Färbung. Die Überlagerung macht daraus `q` Schichten, die `Λ` lateinisch zerlegen. Jede Fläche von `Λ` ist danach ein Viererschnitt vom Typ H aus Nr. 314, mit `k_F ≈ q²` statt `q³ − q²`, weil nur die `q` Stapelschichten voll sind.
- **Grenze des Satzes.** `S⁺` ist nicht geradeneinfach: `(x, a, b)` und `(x, a, π(a))` liegen auf einer Geraden in Richtung des Ankers `v`. N10 setzt nur (L) voraus, die Kette zu Lemma Z arbeitet mit geradeneinfachen Arrays. Für die geradeneinfache Klasse siehe §5.

### 3. Würfelfassung und die Tests aus Nr. 306

**Z3.** Für jedes Richtungspaar `{i,j}` ist `Σ_F k_F² ≤ q·min(Σ_{L∥i} e_i(L)², Σ_{L∥j} e_j(L)²)`. Es ist `Σ_{i,L} e_i(L)² = qD₀ + D₁`, also `Σ_F k_F² ≤ C(q,2)·(qD₀ + D₁)`. Im Zweig (b) folgt `qD₀ + D₁ ≥ B/(256C²)`.

*Beweis.* `F` zerfällt in `q` Geraden der Richtung `i`; Cauchy–Schwarz. Jede Gerade liegt in genau einer Fläche je Richtungspaar. Im Zweig (b) ist `Σ_F k_F² ≥ k*·B/16 = q²B/(512C²)` (N13). ∎

- Es gibt `B` gemischte Dreierschnitte mit zusammen `qd ≤ CB/q` Überschuss. Zweig (b) verlangt das zweite Moment `B/(256C²)`. Schnitte mit Überschuss unter `q/(512C³)` tragen höchstens `B/(512C²)` dazu bei. Der Rest liegt in Dreierschnitten mit Überschuss `Ω(q)`: fette Würfel im Sinn von Nachtrag 188.
- Umgekehrt: Tragen die gemischten Dreierschnitte mit Überschuss `≥ q/(512C³)` weniger als `B/(512C²)` zum zweiten Moment bei, so gilt Zweig (a).
- Zweig (b) braucht Häufung schon im Abstand 1 oder in den Vielfachheiten (`D₀`), nicht erst im Abstand 2.

**Die Tests aus Nr. 306.** Der erste Test lautet `D₂/q² ≤ (q−1)(2N_v − qd)/2`. Es ist `2N_v − qd = Σ b²` über die gemischten Flächen mit `b = m − 1 ≥ 0` und `Σ b = qd`, also `2N_v − qd ≥ qd`. Der Test liefert nie weniger als `(q−1)qd/2 = (1 − 1/q)(d/Q)·B/2`. Der zweite Test `D₂ ≤ C(q,2)(q−1)²D₀` hat wegen `D₀ ≥ d` dieselbe untere Grenze bis auf `1 + O(1/q)`. Im Fenster ist `d/Q ≥ 2 − o(1)` (Nr. 302 Satz 1). Beide Tests liegen damit um rund den Faktor `600C²` über der in N13 verlangten Schranke.

### 4. Gekappte Dichotomie

Die überlagerte Scheibe erzeugt `≈ qB/2` Ecken an `Q` Wörtern. Jedes Wort der Scheibe ist für jede Stapelschicht Ecke in `≈ q²/2` Flächen. Das Schubfach (Lemma 1) verlangt Überlast `q − 1` an fast jedem Wort; Ecken an wenigen Wörtern helfen ihm nicht. N10 schätzt die Überlast durch die Ecken ab und verliert dabei genau diesen Unterschied.

**Satz N10′.** Sei `C ≥ 1`, `q ≥ 64C²`, `d ≤ CQ`, und das Ankerpaar erfülle (L). Dann gilt

(a) `𝒱 ≥ qB/48`, oder

(b′) `Ξ ≥ qB/16`.

Dabei ist `Ξ ≤ X^{hv}` und `Ξ ≤ Σ ω(x)` über die einfarbigen Wörter, die in mindestens einer schweren Fläche liegen. N10′ impliziert N10.

*Beweis.* Für `g ≥ 2` ist `g − 1 ≤ c_l + min(c_h, g − 1)`: Ist `c_h < g − 1`, so ist `c_l = C(g,2) − c_h ≥ g − 1 − c_h`. Also `Ω_σ ≤ Γ^l_σ + Ξ_σ` mit `Γ^l_σ = Σ_{x∈X°} c_l(x,σ)`, der Zahl einfarbiger Ecken von `σ` in leichten Flächen. Lemma 4 gibt für leichte Flächen `κ_F(σ) ≤ min(e(e+1), D_σ + k*) + u_F(σ)`. Lemma 5 gilt mit `Ω_σ` statt `Γ°_σ`: Eine gesättigte Schicht `τ` hat mehr als `n_τ/2` Punkte mit `g_σ ≥ 2`, jeder trägt mindestens 1 zu `Ω_σ` bei. Also `D_σ ≤ 2(Ω_σ + d)/Q`. Wie in N10:

`Ω_σ ≤ C(q,2)·c_σ·√(4(Ω_σ + d)/Q + 2k*) + Ξ_σ + 2𝒱_σ`.

Summe über die normalen Schichten und `y ≤ a√y + b ⟹ y ≤ a² + 2b`:

`Ω_N ≤ κC·B + CB·√(4C + 2k*) + 2Ξ + 4𝒱`. (1′)

Die untere Schranke (2) und die Zerlegung (3) aus N10 benutzen nur Überlast: Der erste Teil von `W°_N` ist Überlast an Punkten normaler Schichten bezüglich normaler Schichten, der zweite wird durch Lemma 3 zu Überlast an Punkten fetter Schichten bezüglich normaler Schichten. Beides zusammen ist höchstens `Ω_N`. Also `W°_N ≤ Ω_N + q²d(3 + 2C/κ) + 2𝒱`. Der Schluss ist der von N10 mit `Ξ` statt `X^{hv}`: `6𝒱 + 2Ξ ≥ qB/4`. Schließlich `min(c_h, g−1) ≤ c_h`, und `Σ c_h` ist höchstens die Zahl der Ecken in schweren Flächen. ∎

- Für `S⁺` aus Z2 liegen die Flächen, die Z2 schwer macht, in `Λ`, und ihre Ecken liegen an Wörtern von `Λ`. Deren ganze Überlast ist höchstens `2B + 4CQ`. Der Beitrag der Scheibe zu `Ξ` liegt um den Faktor `q/32` unter der Schwelle `qB/16`. Eine Fläche, die nicht in `Λ` liegt, trifft `Λ` in höchstens `q` Wörtern und gewinnt höchstens `q` an `k_F`.
- (b′) verlangt: Einfarbige Wörter, die in schweren Flächen liegen, tragen zusammen Überlast `qB/16`. Es gibt weniger als `16C³Q` schwere Flächen. Im Mittel muss jedes Wort einer schweren Fläche dort für `q/(256C³)` verschiedene Schichten Ecke sein. Das ist das Stapelbild aus Z1, jetzt je Wort gezählt.
- **Nicht gezeigt:** dass (b′) unter Zusatz von `O(Q)` Zeilen stabil bleibt. Ein Zusatz macht Flächen schwer und kann dadurch vorhandene Überlast von „leicht bedient“ zu „schwer bedient“ umbuchen. Für die Scheibe ist das durch (4) begrenzt. Allgemein kostet es `k*` Einheiten `δ` je Fläche, bei `C(q,2)·d` verfügbaren; das reicht für `16C³Q` Flächen und schließt Umbuchung nicht aus. Ob man `Ξ ≥ qB/16` mit `O(Q)` Zeilen erzwingen kann, ist offen.

### 5. Geradeneinfache Klasse: Löcher

**Z5 (Lochformel).** Das Ankerpaar erfülle (L), `x` sei einfarbig mit Farbe `(a,b)`. Die Zahl der `σ`, für die `(x, σ)` ein Kugelloch ist, ist

`ω_c(x) − (q−1) − Σ_{y∼x} δ(y) + ε(x)`.

Dabei läuft `ω_c` über die Schichten ohne gemeinsame Ankerkoordinate mit `(a,b)`, und `ε(x)` zählt die Zeilen über Nachbarn von `x` mit Anker `a` oder `b`. Für saubere `x` ist `ε = 0` und `ω_c = ω`.

*Beweis.* `(x, σ)` hat Abstand `≤ 1` zu `S`, wenn `σ` eine Ankerkoordinate mit `(a,b)` teilt oder `g_σ(x) ≥ 1` ist. Über den Nachbarn liegen `q(q−1) + Σδ(y)` Zeilen, davon `ε` in Schichten mit gemeinsamer Ankerkoordinate. Die übrigen verteilen sich auf `(q−1)²` Schichten und belegen `q(q−1) + Σδ − ε − ω_c` davon. ∎

- Eine Zeile lässt sich genau dann zu einem geradeneinfachen Array hinzufügen, ohne die Geradeneinfachheit zu verletzen, wenn sie ein Kugelloch ist. Über einem sauberen einfarbigen Wort ohne mehrfarbige Nachbarn gibt es genau `ω(x) − (q−1)` Löcher: so viele, wie die Überlast über dem Schubfach-Minimum liegt.
- Eine geradeneinfache Fassung von Z2 braucht in einer Scheibe eine lateinisch gefärbte Lochschar: zu fast jedem `x ∈ Λ` ein Loch `(x, σ_{s(x)})` mit `s` lateinisch auf `Λ` und `σ_k` paarweise ohne gemeinsame Ankerkoordinate. Ob Fensterarrays so etwas haben, ist offen. Die Lochzahl allein reicht nicht: Bei `ηq` Löchern je Wort trifft eine vorgeschriebene Schicht nur den Anteil `≈ η/q` der Wörter.
- Für die Nahpaarschranke (ii) gilt das Hindernis in der geradeneinfachen Klasse bedingt schon nach Nr. 306 §3: Bei `Ω(qB)` Löchern lässt sich `D₄/q⁴ = Ω(Bq²)` erzwingen. Nach Z5 heißt „viele Löcher“ dasselbe wie „mittlere Überlast deutlich über `q − 1`“. Für `C > 2` lassen die Paarbilanzen das zu.

### 6. Die zwei Werkzeuge aus dem Screening

**Minimale Träger (A3).** Geprüft am Volltext von Valyuzhenich und Vorob'ev, „Minimum supports of functions on the Hamming graphs with spectral constraints“, arXiv:1807.09139v3. Theorem 3: Für `f ∈ U_{[i,j]}(n, q)`, `i + j > n`, `q ≥ 4`, `f ≢ 0` ist `|supp f| ≥ 2^i (q−1)^{n−j}`. Theorem 1: Für `i + j ≤ n`, `q ≥ 3` ist `|supp f| ≥ 2^i (q−1)^i q^{n−i−j}`.

- Eine exakte Schicht (`c_σ = 0`) ist ein `OA` der Stärke `q − 2` auf `q` Spalten. Ihr Indikator liegt in `U_0 ⊕ U_{q−1} ⊕ U_q`. Die Differenz zweier exakter Schichten liegt in `U_{[q−1,q]}(q, q)`.
- Theorem 3 gibt dafür `|supp| ≥ 2^{q−1}`. Die Differenz hat Träger `2Q = 2q^{q−2}`. Die Schranke liegt um den Faktor `(q/2)^{q−2}` darunter.
- Die dort angegebenen Funktionen kleinster Trägergröße (Klasse `F₂`) sind Tensorprodukte mit zwei Werten je Koordinate. Der Satz wirkt auf der Skala kleinster Bitrades. Eine `L²`-stabile Fassung änderte die Skala nicht. Für Schichten mit `c_σ > 0` kommt Masse in `U_1, …, U_{q−2}` hinzu; in `U_{[1,q]}(q, q)` gibt Theorem 3 nur `|supp| ≥ 2`.
- Urteil: Für Zweig (b) nicht verwendbar. Der Satz begrenzt, wie klein der Unterschied zweier Schichten sein kann. Gebraucht würde eine Aussage, wie regelmäßig große Unterschiede sein müssen.

**3-Punkt-Schranken (A5).** Nicht ausgeführt. Die Dichotomie setzt `q ≥ 64C²` voraus, und im Fenster ist `C ≥ 2`; ein SDP bei festem kleinen `q` prüft diese Aussagen nicht. Die Quelle ist nicht nachgelesen. Einschätzung, kein Befund.

### 7. Zwei Idealbilder und Messung

Die folgenden Zahlen sind ein Überschlag in erster Ordnung, mit Flächen der Größe `m = αq`.

| | einzelne schwere Flächen | Stapel |
|---|---|---|
| Gestalt in einer alten Fläche | eine Schicht mit `αq` Punkten | `αq` Schichten mit je `αq` Punkten, als lateinisches Teilquadrat |
| `k_F` | `≈ αq` | `≈ α²q²` |
| Ecken je Fläche | `α²q²` | `α³q³` |
| Anteil solcher Flächen | `2/(α²q)` | `2/(α³q²)` |
| Verteilung der Ecken | in `≈ α²q²` verschiedenen Schichten, meist ungesättigt | an `α²q²` Wörtern, je `αq` Ecken |
| Zweig | (a) | (b′) |
| Bilanz | `C = 2/α` | `C = 2/α` |

- Beide Bilder erfüllen die Paarbilanz und die Überschussbilanz mit derselben Konstante. Zählungen erster Ordnung trennen sie nicht und schließen keines aus. Das passt zu Nr. 314.
- Im Stapelbild gilt die Identität `Σ_F k_F = C(q,2)·d` mit Gleichheit nur, wenn fast jede Fläche durch ein mehrfarbiges Wort ein Stapel ist. Mehrfarbige Wörter hätten dann im Abstand 2 die Dichte `≈ α²` an mehrfarbigen Wörtern, bei globaler Dichte `C/q²`. Ein Widerspruch folgt nicht: Produktmengen `A₁ × … × A_q` mit `|A_i| = αq` haben diese lokale Dichte bei exponentiell kleiner Gesamtdichte. Für `C > 2/α` ist die Forderung ohnehin nur ein fester Anteil.
- Ein gemeinsamer Stapel über einer ganzen Scheibe ist das Bild aus Z2. Er ist billig und für das Schubfach wertlos. Ein Stapel, der (b′) erfüllt, muss seine Ecken über einen festen Anteil aller Wörter verteilen.

**Messung.** [`check.py`](../../scripts/fernziel/lemma_z_zweig_b/check.py), Ausgabe [`output.txt`](../../scripts/fernziel/lemma_z_zweig_b/output.txt). Ganze Zahlen und Brüche; Gleitkomma nur bei den angezeigten Quotienten.

- **Teil A.** Die zehn Arrays aus Nachtrag 218 und drei Testmengen der Klasse (L) (die Menge `{x : x₀ + … + x_q = 0}`, gierig ausgedünnt, `q = 4, 5`, fester Seed). Alle Ankerpaare mit (L): 118 Paare aus Menge und Ankerpaar, dazu 8 überlagerte Mengen `S⁺` aus Teil B, zusammen 126. Geprüft: Z1, Z3, alle Schritte von N10′ je Schicht für fünf oder sechs Schwellen `k*`, Z5.
- **Teil B.** Satz Z2 an jeder Scheibe und zwei Verschiebungen `π`: 26 760 Überlagerungen. Je Fall (L), `|S⁺| ≤ |S| + Q`, „ausgelassen `≤` u-unsauber“, die Summenschranke und die Cauchy-Schranke für `X_Λ`. Für acht Fälle wird `S⁺` als Zeilenmenge zurückgebaut und das Blockieren direkt geprüft.
- **Teil C.** Die Schlussrechnung von Z2 rational für `C ∈ {1, 2, 4, 8}` und `q` von `64(C+1)²` bis `10⁶`.

Zusammen 314 633 Einzelkontrollen, keine schlägt fehl.

| Menge | `d/Q` | Ankerpaare mit (L) | `(qD₀+D₁)/B` (min / max) | `Σk_F²/(q²B)` (min / max) | Löcher je einfarbigem Wort (min / max) |
|---|---:|---:|---|---|---|
| `CA(33; 3, 5, 3)` | 2 | 10 | 0,667 / 0,667 | 0,148 / 0,148 | 0 / 0 |
| `CA(35; 3, 5, 3)` | 2,67 | 10 | 1,037 / 1,185 | 0,272 / 0,280 | 0 / 0 |
| `CA(40; 3, 5, 3)` | 4,33 | 1 | 2,556 / 2,556 | 0,728 / 0,728 | 0,267 / 0,267 |
| `CA(45; 3, 5, 3)` plus | 6 | 10 | 4,741 / 4,889 | 1,407 / 1,407 | 0,167 / 0,273 |
| `CA(4250; 5, 7, 5)` | 9 | 21 | 3,400 / 10,600 | 1,296 / 2,890 | 0 / 0 |
| ausgedünnt, `q = 4`, `N = 531` | 17,19 | 15 | 20,344 / 21,312 | 7,010 / 7,084 | 3,056 / 3,132 |
| ausgedünnt, `q = 5`, `N = 7133` | 32,06 | 21 | 44,863 / 45,345 | 16,636 / 16,664 | 4,282 / 4,323 |

Die übrigen Zeilen stehen in der Ausgabe. `CA(380)` und `CA(420)` haben kein Ankerpaar mit (L).

Überlagerung am `CA(4250; 5, 7, 5)`, Ankerpaar `(0, 1)`, Scheibe `x₃ = x₄ = 0`, `π = id`:

| | vor | nach |
|---|---:|---:|
| Zeilen | 4250 | 4350 |
| Ecken `X/(qB)` | 1,776 | 1,994 |
| `D₂/(q²B)` | 1,434 | 1,645 |
| Überlast einfarbiger Wörter `W/(qB)` | 0,712 | 0,707 |
| `X^{hv}` bei `k* = 19` | 9000 | 12 050 |
| `Ξ` bei `k* = 19` | 0 | 875 |

- Alle 15 Flächen der Scheibe sind danach voll gestapelt (`X_Λ = 1500`, das Maximum), kein Wort wird ausgelassen, 25 der 125 Zeilen lagen schon vor.
- Die Ecken wachsen, die Überlast der einfarbigen Wörter nicht. Bei `q = 5` ist der Abstand zwischen `X^{hv}` und `Ξ` klein, weil `C(q−2,2) = 3` ist; der Faktor `q/32` aus §4 ist eine Aussage für große `q`.
- Die ausgedünnten Testmengen sind dicht (`d/Q` 17 und 32). Dort ist fast jedes Wort u-unsauber, und die Überlagerung fügt kaum Zeilen hinzu. Sie prüfen die Ungleichungen von Z2 im ungünstigen Fall, nicht den Effekt.
- Kein Array liegt im Fenster. Die Messung prüft die Lemmata, nicht die Asymptotik.

Python 3.13.18, NumPy 2.5.3, Intel Xeon 2,30 GHz, ein Prozess, Seed 20261223 für die Testmengen. Laufzeit 58 bis 78 s, Ausgabe bytegleich wiederholt. Kein Suchlauf nach einem Tabellenarray.

```bash
cd scripts/fernziel/lemma_z_zweig_b
./run_all.sh
```

### 8. Urteil

**Zur Frage.** Ausschließen: nein, nicht als Zwischenschritt. In der Klasse (L) ist „schwere Viererschnitte tragen weniger als `B/16`“ für die Konstante `C+1` mindestens so stark wie die Leere des Fensters für `C` (Z2′). Dasselbe gilt für `D₁/q + D₂/q² ≤ B/(600C²)`. Ausnutzen: nein, nicht in dieser Form. Zweig (b) von N10 ist schon durch eine Scheibe aus `Q` Wörtern erfüllbar und sagt dann nichts über den Rest des Arrays.

**Die Familie.** Der Negativbefund kommt mit einer Familie: zu jedem `S` der Klasse (L) die Überlagerung `S⁺`. Sie realisiert Zweig (b) relativ zu jedem Fensterelement. Ein Fensterelement selbst kenne ich nicht. Als Relaxationslösung im Fenster bleibt der `L_4`-Zeuge; seine H-Schnitte sind lokal das, was die Scheibe global ist.

**Was trägt.** N10′ ersetzt N10. Der zweite Zweig verlangt jetzt Überlast `qB/16` an Wörtern in schweren Flächen und ist durch eine Scheibe nicht zu erfüllen. Z3 bindet Zweig (b) an fette gemischte Dreierschnitte. Z5 übersetzt Kugellöcher in Überlast über dem Schubfach-Minimum.

**Was das für Lemma Z heißt.** Der Weg „erst Zweig (b) schließen, dann mit `𝒱 ≥ qB/48` weiterarbeiten“ ist in der Fassung von Nachtrag 218 zu. Offen ist (b′): Stapel, die ihre Ecken über einen festen Anteil aller Wörter verteilen. Das ist dieselbe Frage wie die Würfelbilanz für Teilpermutationsflächen (Nr. 216), jetzt für gestapelte Flächen.

## Teil 2. Drei weiterführende Punkte

1. **(b′) (offen).** Zu zeigen oder zu widerlegen: Im Fenster ist `Ξ < qB/16`. Anders als bei (b) ist kein billiger Bau bekannt. Ein erster endlicher Test: lateinische Teilquadrate der Ordnung `m` als Stapel in einer alten Fläche, dazu die Bedingung, dass jedes Wort des Teilquadrats sein übriges Schubfach außerhalb der Fläche erfüllt. Das verbindet N10′ mit der Reduktion R′ (Nr. 302).
2. **Robustheit von `Ξ` (offen).** Lässt sich `Ξ ≥ qB/16` durch `O(Q)` Zusatzzeilen erzwingen? Wenn ja, ist auch (b′) kein Zwischenziel. Wenn nein, wäre das eine Aussage der Form „Überlast lässt sich nicht billig umbuchen“ und selbst ein Strukturergebnis.
3. **Lochscharen (klein, messbar).** In vorhandenen geradeneinfachen Arrays je Scheibe zählen, wie viele Wörter ein Loch in einer vorgeschriebenen lateinischen Färbung haben. Das misst, wie weit die geradeneinfache Fassung von Z2 trägt.

## Credit

Dichotomie N10, Lemmata 1 bis 5, N13: Fable (Nachtrag 218). Nahpaarmasse, Tests und Kugelloch-Ergänzung: Dot (Nr. 306). Methodengrenze `L_4` mit den Schnitttypen: Astra (Nr. 314). Paarbilanz und schwere Flächen: Fable (Nr. 302). Minimale Träger: Valyuzhenich und Vorob'ev (arXiv:1807.09139). Auswahl der Werkzeuge A3, A5: Gemini Deep Research (Nachtrag 220). Stapelidentität, Scheibenüberlagerung, Z2′, Würfelfassung, N10′, Lochformel, Einordnung, Rechnungen: Claude Code (Fable), dieser Auftrag.
