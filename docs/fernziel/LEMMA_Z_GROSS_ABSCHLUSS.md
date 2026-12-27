Außerhalb der Stufen, ungeprüft, kein Status.

# Lemma Z: (St_{1/q}) bei großem Überschuss – Abschluss, Twist und Produktformel; Frobenius-Spalten in Charakteristik 3

26.12.2026 · Claude Code (Anthropic) · Lesestand `main @ 8e2682b` (nach #800) · Auftrag: Weg zu `M(T) = o(q)·c_T` im großen Überschuss `q − 2 ≤ c_T ≤ 3(C−2)Q/q`, für allgemeines `T` oder zumindest (H1)/(H2), oder ein Gegenbeispiel für unendlich viele `q`. Bezug: [LEMMA_Z_GROSS_OPUS.md](LEMMA_Z_GROSS_OPUS.md) (Nachtrag 282; Satz A, Satz E, Hängestellen H1–H3), [LEMMA_Z_GROSS_PHANTOME.md](LEMMA_Z_GROSS_PHANTOME.md) (Nachtrag 286; Satz 1, Satz 2, Lemma 5, `(Ph_{s,h})`), [THEOREMS](../THEOREMS.md) Nr. 392, 393, 404, 406. Rechnungen: [`scripts/fernziel/lemma_z_gross_abschluss/`](../../scripts/fernziel/lemma_z_gross_abschluss/).

## 0. Ergebnis und Urteil

**Kurz.** `(St_{1/q})` ist im großen Überschuss weiter weder bewiesen noch für unendlich viele `q` widerlegt. Erledigt ist ein Teil von (H1), und zwar genau die Familie, an der Satz E von Nachtrag 282 hängen blieb: Frobenius-Spalten `x ↦ x^p` bei festem `p`, hier `p = 3`, beim Überschuss `δ′ = 1`.

1. **Satz F3.** Sei `q = 3^h ≥ 27`. Es gibt kein reines 1-Phantom im ebenen Modell, dessen blockierte Richtungen alle Quadrate `≠ 0` enthalten. Für die Spalten `K = Graph(x^{3^e})`, `ggT(e, h) = 1`, ist deshalb jede W-Schicht vom Korang 3 mit `δ′ = 1` nah, auch die nicht ebenen (Lemma R), und für den Lift gilt `M(T) = τ(T) = c_T`. Bei `q = 9` liefert derselbe Beweis eine Normalform, die genau die 24 bekannten Baer-Phantome ergibt.
2. **Die Methode** besteht aus drei Bausteinen, die nicht an `p = 3` hängen. (a) *Abschluss mit Überschuss* (Lemma A): eine Formel für `|W ∩ (v + V)|` für jede additive Untergruppe `V`, deren Richtungen alle bestimmt sind. (b) *Twist* (Lemma T): Für Frobenius-Spalten `Graph(x^s)` über `F_{s^h}` und `δ′ ≤ s − 1` ist mit `W` auch `θ(W) = {(x^s, y)}` eine W-Schicht mit demselben Überschuss. (c) *Produktformel*: `∏ F_q^* = −1` entlang jeder solchen Untergruppe macht aus der Bijektivität Polynomidentitäten in der Richtung.
3. **Überschuss 2.** Die Überschussgeraden einer ebenen Schicht mit `δ′ = 2` sind die Tangenten eines festen Kegelschnitts der dualen Ebene (Lemma H). Für die Quadrate als Richtungsmenge gibt es drei Fälle: zwei Zentren, Doppelzentrum, Hyperbel. **Satz H3:** Der Hyperbelfall kommt für kein `q = 3^h`, `h ≥ 2`, vor; Lemma A verlangte dort gebrochene Punktzahlen in Nebenklassen. **Satz F3-2:** Für `q = 3^h ≥ 27` ist jede ebene W-Schicht mit `δ′ = 2` zu `K = Graph(x³)` nah (`τ_W ≤ 2`) oder ein reines Zwei-Zentren-Phantom; bei `q = 27` und `q = 81` gibt es kein solches (CP-SAT), dort ist also jede nah.
4. **Rechnungen.** Mit den Abschlussgleichungen als Zusatz entscheidet CP-SAT die in Nachtrag 286 offenen ebenen Fälle in Sekunden: kein reines 1-Phantom bei `q = 64`, `K = Graph(x⁴)`, und bei `q = 81`, `K = Graph(Spur)`. Mit Lemma R gibt es dort auch kein nicht ebenes vom Korang 3. `(Ph_{3,3})` bleibt auch mit den Abschlussgleichungen offen (900 s).
5. **Nicht erreicht.** Frobenius-Spalten `Graph(x^s)` mit `s ≥ 4` beim Überschuss 1 (nur Rechnung, `q = 64`); reine Zwei-Zentren-Phantome für `q = 3^h`, `h ≥ 5`; `δ′ ≥ 3`; (H2); (H3). Ein Gegenbeispiel ist nicht gefunden.

**Urteil.** In (H1) war der gefährlichste Kandidat „`F_s`-lineare Spalten mit kleinem `s`“ (Nachtrag 286, §10 Punkt 4): Dort bestimmen `q` Spalten `Θ(q)` Richtungen, und ein einziges reines Phantom je `q` widerlegte `(St_{1/q})`. Für `s = 3` und Frobenius-Spalten ist dieser Kandidat beim Überschuss 1 jetzt für alle `h ≥ 3` ausgeschlossen, mit einem Beweis, der die Körperstruktur über zwei verschiedene Netze (Geraden und getwistete Geraden) ausnutzt. Das ist der vom Auftrag genannte „Linearitätszwang über Teilkörper“ in einer ersten beweisbaren Form. Der Beweis benutzt, dass bei `s = 3` nur zwei Punkte außerhalb der Doppelgeraden liegen; für `s ≥ 4` sind es `Θ(q)`, und der letzte Schritt fehlt. (H3) ist nicht berührt.

| Aussage | Belegart | Geltungsbereich |
|---|---|---|
| Lemma A (Abschluss mit Überschuss): `\|W ∩ (v+V)\| = 1 + (δ′ + Σ_{d∈D_V}(m_d E_d(v) − δ′))/q` | Handbeweis; exakt nachgezählt an 27 zufälligen Schichten (`lemma_a.py`) und an den Zeugen (`phantom1.py`, `satz_f3.py`) | ebenes Modell, alle `q`, `V` additiv der Ordnung `q` mit Richtungen in `D` |
| Lemma T (Twist): `δ′ ≤ s − 1` ⇒ `θ(W)` ist W-Schicht mit Überschuss `δ′` | Handbeweis | `q = s^h`, `D ⊇` Kern der Norm `F_q^* → F_s^*` |
| Lemma R: Korang-3-Phantom ⇒ ebenes Phantom | Handbeweis | `K` additiv, jede Sekante mit `≥ 3` Spalten (`F_s`-linear, `s ≥ 3`), `δ′ = 1` |
| Satz F3: kein reines 1-Phantom mit `B(W) ⊇` Quadrate | Handbeweis; Normalform ohne Löser durchgezählt (`q = 9`: 24, `q = 27`: 0); CP-SAT UNSAT bei `q = 27, 81` | `q = 3^h ≥ 27` |
| Korollar F3a: Korang-3-Lifts zu `K = Graph(x^{3^e})`, `ggT(e,h) = 1`, `δ′ = 1`: `M(T) = τ(T) = c_T` | Folgerung aus Satz F3, Lemma R, Satz A (282), Satz 1 (286) | `q = 3^h ≥ 27` |
| Normalform bei `q = 9`: genau 24 reine Phantome, 8 vom Achsentyp, 16 vom Hyperbeltyp | Rechnung, vollständig, ohne Löser | `q = 9` |
| Lemma H (Hüllkurve): `G(T, d) = ∏_{c∈C_d}(T − c)` mit `G` vom Gesamtgrad `≤ δ′` | Handbeweis (Lemma R aus Nr. 392 im ebenen Modell) | `δ′ ≤ q − 2` |
| Trichotomie bei `δ′ = 2`, `D = □`: zwei Zentren, Doppelzentrum, Hyperbel | Handbeweis + Weil (zitiert) für `q ≥ 23`; `q = 27, 81` vollständig nachgerechnet (`zwei.py disk`) | `q` ungerade |
| Satz H3: kein Hyperbelfall | Handbeweis (Lemma A + Darstellungszahlen quadratischer Formen, zitiert); Sollzahlen exakt nachgezählt bei `q = 9, 27`; CP-SAT UNSAT bei `q = 9, 27` | `q = 3^h`, `h ≥ 2` |
| Satz F3-2: ebene W-Schicht mit `δ′ = 2` zu `□` ist nah oder reines Zwei-Zentren-Phantom | Handbeweis (Satz F3, Satz H3, Lemma P) | `q = 3^h ≥ 27` |
| Kein reines Zwei-Zentren-Phantom; also jede ebene Schicht mit `δ′ = 2` zu `K = Graph(x³)` nah, `τ_W ≤ 2` | laut CP-SAT (UNSAT, je 4 Modelle; bei `q = 27` mit und ohne Zusatzgleichungen) | `q = 27`, `q = 81` |
| Reine Zwei-Zentren-Phantome und Hyperbel-Schichten in kleinen Fällen | Zeugen (nachgeprüft): Zentren bei `q = 9` (3 von 4 Lagen), Hyperbel bei `q = 5, 7, 11` | — |
| Kein reines 1-Phantom, eben: `q = 64`, `K = Graph(x⁴)`; `q = 81`, `K = Graph(Spur)` | laut CP-SAT (UNSAT) mit Abschlussgleichungen; über Lemma A gleichwertig zum Grundmodell | zwei Fälle, in 286 offen |
| `(Ph_{3,3})` mit Abschlussgleichungen (Spaltenfamilie, 169 Blöcke) | offen (CP-SAT, 900 s) | `M_3(F_3)` |
| `(St_{1/q})` für allgemeines `T` im großen Überschuss | **offen** | — |

## 1. Notation und Vorarbeit

`Q = q^{q−2}`, `T ⊆ [q]^q` blockiert jede 2-Fläche, `c_T = |T| − Q`, `M`, `τ` Matching- und Überdeckungszahl des Abstand-2-Graphen. `(St_{1/q})`: `M(T) < q·c_T/(7(C−2))` für `q ≥ q₀(C)`.

**Ebenes Modell** (282 §4.1, 286 §1). `K = {(1, x, φ(x)) : x ∈ F_q}` mit `φ: F_q → F_q`, `D = D_K = {(φ(x) − φ(y))/(x − y)}` die bestimmten Richtungen (Steigungen). Für `d ∈ F_q` sei `ℓ_d = F_q·(1, d)`. Eine Menge `W ⊆ F_q²` mit `|W| = q + δ′` ist **W-Schicht**, wenn sie jede Gerade mit Steigung in `D` trifft; **Konfliktpaar** heißt ein Paar mit Steigung in `D`. Für `d ∈ D` und eine Nebenklasse `C` von `ℓ_d` sei `e_d(C) = |W ∩ C| − 1 ≥ 0`; `Σ_C e_d(C) = δ′`. Das Multiset `C_d` der **Korrekturen** enthält den Achsenabschnitt `c` der Geraden `y = dx + c` genau `e_d`-mal. Der Lift `T = Λ⁻¹(W)` ist geradeneinfach blockierend mit `c_T = δ′q^{q−3}` und `q^{q−3}M_W ≤ M(T) ≤ τ(T) ≤ q^{q−3}τ_W` (282 Satz A). `B(W)` ist die Menge der Steigungen, deren sämtliche Geraden `W` treffen; `Q_D = ⋃_{d∈D} ℓ_d`.

**Benutzt aus Nachtrag 286** (Handbeweise, ungeprüft; die Beweise sind je zwei Zeilen und unten nicht wiederholt):
- *Satz 1.* Bei Überschuss 1 (jeder Korang, `q > 2`) ist für jedes Sekantenpaar die doppelt getroffene Nebenklasse `p₀ + U`, `p₀ = Σ_{w∈W} w`. Ist `p₀ ∈ W`, so ist `W` nah und `τ_W ≤ 1`. Sonst (**reines Phantom**) sind die Konfliktpaare genau die Mengen `W ∩ (p₀ + U)`.
- *Satz 2.* Im ebenen Modell hat ein reines Phantom mit Zentrum `p₀` genau `|D|` paarweise disjunkte Konfliktpaare, je eines auf `p₀ + ℓ_d`; `M_W = τ_W = |D|`.
- *Lemma 5.* Ist `f * 1_U` konstant für alle `U` einer Familie von Untergruppen, so ist `f * 1_H` konstant für jede Untergruppe `H` mit `H^⊥ ⊆ ⋃ U^⊥`.

Zeichen: `ψ` ein nichttrivialer additiver Charakter von `F_p`, `χ_ν(w) = ψ(Tr(ν₁w₁ + ν₂w₂))` für `ν, w ∈ F_q²`, `A^⊥` der Annullator einer Untergruppe `A ≤ F_q²` unter dieser Paarung, `f̂(ν) = Σ_w f(w)χ_ν(w)`. `□` ist die Menge der Quadrate `≠ 0` von `F_q` (`q` ungerade).

## 2. Abschluss mit Überschuss (Lemma A) und Twist (Lemma T)

Sei `V ≤ F_q²` eine additive Untergruppe der Ordnung `q` mit `V ∖ 0 ⊆ Q_D`: Jedes Element `≠ 0` von `V` hat eine Steigung in `D`. Setze `m_d = |V ∩ ℓ_d|` und `D_V = {d ∈ D : m_d > 1}`. Dann ist `Σ_{d∈D_V}(m_d − 1) = q − 1`. Für `v ∈ F_q²` sei `E_d(v) = Σ e_d(C)` über die Nebenklassen `C` von `ℓ_d` in `v + V + ℓ_d` (der Überschuss der Richtung `d`, der in die Nebenklasse `v + V + ℓ_d` fällt).

**Lemma A.** Für jede W-Schicht `W` mit Überschuss `δ′`, jedes solche `V` und jedes `v`:

  `(A)  |W ∩ (v + V)| = 1 + (δ′ + Σ_{d∈D_V} (m_d·E_d(v) − δ′))/q.`

*Beweis.* `1_V = (|V|/q²) Σ_{ν∈V^⊥} χ_ν`, also `|W ∩ (v+V)| = (1/q) Σ_{ν∈V^⊥} f̂(ν)χ_ν(−v)` mit `f = 1_W`. Es ist `V^⊥ ∩ ℓ_d^⊥ = (V + ℓ_d)^⊥ =: A_d` mit `|A_d| = q²/|V + ℓ_d| = m_d`. Die Mengen `A_d ∖ 0` sind paarweise disjunkt, und `Σ_d (|A_d| − 1) = q − 1 = |V^⊥| − 1`; also ist `V^⊥ ∖ 0` die disjunkte Vereinigung der `A_d ∖ 0`, `d ∈ D_V`. Für `ν ∈ ℓ_d^⊥ ∖ 0` ist `χ_ν` auf Nebenklassen von `ℓ_d` konstant und summiert sich über sie zu 0, also `f̂(ν) = Σ_C (1 + e_d(C))χ_ν(C) = Σ_C e_d(C)χ_ν(C)`. Mit `Σ_{ν∈A_d∖0} χ_ν(C − v) = m_d·[C ⊆ v + V + ℓ_d] − 1` folgt `Σ_{ν∈A_d∖0} f̂(ν)χ_ν(−v) = m_d E_d(v) − δ′`, und `f̂(0) = q + δ′`. ∎

Die Bedingung `V ∖ 0 ⊆ Q_D` ist dieselbe wie `V^⊥ ∖ 0 ⊆ ⋃_{d∈D} ℓ_d^⊥` (die Zählung im Beweis). Für ein reines Phantom mit Zentrum 0 ist `E_d(v) = [0 ∈ v + V + ℓ_d]`, und (A) gibt Lemma 5 zurück: jede Nebenklasse von `V` trägt genau einen Punkt, `V` selbst zwei.

**Frobenius-Spalten.** Sei `q = s^h`, `N: F_q^* → F_s^*` die Norm, `H_s = ker N` (die `(s−1)`-ten Potenzen), `n = |H_s| = (q−1)/(s−1)`. Für `K = Graph(x^s)` ist `D_K = H_s`. Für `c ∈ H_s` und `0 ≤ i < h` sei

  `V_{c,i} = {(x, c·x^{s^i}) : x ∈ F_q}`,  `θ(x, y) = (x^s, y)`.

`V_{c,i}` ist additiv, seine Steigungen `c·x^{s^i − 1}` liegen in `H_s`, und `V_{c,0} = ℓ_c`. Die Abbildung `θ^i` ist additiv und bijektiv und bildet die Nebenklassen von `V_{c,i}` auf die Geraden der Steigung `c` ab.

**Lemma T (Twist).** Sei `W` eine W-Schicht zu einer Richtungsmenge `D ⊇ H_s` mit Überschuss `δ′ ≤ s − 1`. Dann trifft `W` jede Nebenklasse jedes `V_{c,i}`, `c ∈ H_s`. Gleichwertig: `θ^i(W)` ist für jedes `i` eine W-Schicht zur Richtungsmenge `H_s` mit demselben Überschuss.

*Beweis.* Es genügt `i = 1` (dann Induktion über `θ`). Für `V = V_{c,1}` und `d ∈ H_s` hat `c x^s = dx` genau `s` Lösungen, also `m_d = s` und `D_V = H_s`. (A) wird zu `|W ∩ (v+V)| = 1 + (s·S(v) − δ′(n−1))/q` mit `S(v) = Σ_d E_d(v) ≥ 0`. Die linke Seite ist ganz und `≥ 0`, und `s·S(v) − δ′(n−1) ≥ −δ′(n − 1) > −q`, weil `δ′(n−1) ≤ (s−1)(n−1) = q − s`. Also ist `s·S(v) − δ′(n−1) ≥ 0`. ∎

Für `δ′ ≥ s` schließt (A) eine leere Nebenklasse von `V_{c,1}` nicht aus; Lemma T gilt dann nicht mehr von selbst.

**Zusatz (Zentren).** Hat `W` ein Korrekturmultiset aus Zentren `p₁, …, p_{δ′}` (also `C_d = {B_j − A_j d}` für jedes `d`, `p_j = (A_j, B_j)`), so gilt für `V = V_{c,1}` und jedes `δ′` (auch `δ′ ≥ s`): `|W ∩ (v + V)| = 1 + #{j : p_j ∈ v + V}`. Denn für `u ∉ V` liegt `u` in genau `(n−1)/s` der Untergruppen `V + ℓ_d` (die `A_d` sind die `F_s`-Geraden von `V^⊥`, und `Tr_{q/s}(ν·u) = 0` schneidet eine `F_s`-Hyperebene aus), für `u ∈ V` in allen `n`; mit `k = #{j : p_j ∈ v + V}` ist `s·S(v) − δ′(n−1) = k(sn − n + 1) = kq`. Die getwistete Schicht `θ(W)` hat also die Zentren `θ(p_j)`, und durch Wiederholen `θ^i(W)` die Zentren `θ^i(p_j)`.

## 3. Vom Korang 3 zum ebenen Modell (Lemma R)

**Lemma R.** Sei `φ` additiv, und jede Sekante von `K = {(1, x, φ(x))}` enthalte mindestens drei Spalten (etwa `φ` `F_s`-linear mit `s ≥ 3`). Gibt es zu `K` ein reines 1-Phantom `W ⊆ F_q³`, so gibt es ein ebenes reines 1-Phantom mit `B ⊇ D_K`.

*Beweis.* Nach Translation ist `p₀ = 0 ∉ W`. Für eine Spalte `k = k_x` sei `π_k(w) = w − w₀k` die Projektion auf die Ebene `w₀ = 0`. Sie ist auf `W` injektiv (G). Die Sekanten durch `k` haben die Steigungen `(φ(y) − φ(x))/(y − x) = φ(z)/z`, das ist ganz `D_K`, und `π_k` bildet die Nebenklassen von `L̃` (`L ∋ k`) bijektiv auf die Geraden dieser Steigung ab. Also ist `π_k(W)` eine ebene W-Schicht mit Überschuss 1 und Summenpunkt `π_k(0) = 0`. Ist `0 ∉ π_k(W)`, so ist sie ein reines Phantom. Andernfalls enthält `W` einen Punkt `w_k ∈ ⟨k⟩ ∖ 0`. Träte das für jede Spalte ein, so lägen für eine Sekante `L` mit drei Spalten `k, k′, k″` die drei verschiedenen Punkte `w_k, w_{k′}, w_{k″}` in `W ∩ L̃`; nach Satz 1 hat `W ∩ L̃` aber genau zwei Punkte. ∎

Für `F_s`-lineare Spalten mit `s ≥ 3` ist die Existenz reiner 1-Phantome vom Korang 3 also eine Frage des ebenen Modells. Dasselbe Argument reduziert die Spalten `(1, a)`, `a ∈ F_s^h`, vom Korang `h + 1` auf das Hyperebenenmodell `(Ph_{s,h})` von 286 §7.

## 4. Satz F3

**Satz F3.** Sei `q = 3^h`, `h ≥ 3`. Es gibt keine Menge `W ⊆ F_q²` mit `|W| = q + 1`, `Σ_W w = 0 ∉ W`, für die jede Gerade mit Steigung in `□` genau einen Punkt von `W` trägt und jede solche Gerade durch 0 genau zwei.

*Beweis.* Angenommen, `W` ist so. Es ist `H_3 = □`, `n = (q−1)/2`, `P(X) := ∏_{d∈□}(X − d) = X^n − 1`, und wegen `n ≡ 1 (mod 3)` gilt `P′(d)² = d^{−2}` für `d ∈ □`.

*Schritt 1 (Abschluss).* Für `c ∈ □` und `0 ≤ i < h` liegt `V_{c,i} ∖ 0` in `Q_□`. Nach Lemma 5 (oder Lemma A) trägt jede Nebenklasse von `V_{c,i}` genau einen Punkt von `W`, `V_{c,i}` selbst zwei.

*Schritt 2 (`W = −W`).* Sei `d ∈ □` und `a_d = x_d(1, d)` einer der zwei Punkte von `W` auf `ℓ_d`; `x_d ≠ 0`. Mit `c = d·x_d^{−2} ∈ □` ist `a_d ∈ V_{c,1}`. Der zweite Punkt von `W` in `V_{c,1}` hat zu `a_d` eine Differenz in `V_{c,1} ∖ 0`, also eine Steigung in `□`; nach Satz 2 liegt er auf derselben Doppelgeraden, ist also der zweite Punkt `x′_d(1, d)` von `ℓ_d`. Aus `c x′_d³ = d x′_d` folgt `x′_d² = x_d²`, also `x′_d = −x_d`. Damit ist `W ∩ Q_□ = {±a_d : d ∈ □}`, das sind `q − 1` Punkte. Die zwei übrigen Punkte haben die Summe 0 und sind `≠ 0`: `W = {±a_d : d ∈ □} ∪ {±w₀}` mit `w₀ = (x₀, y₀) ∉ Q_□ ∪ {0}`. Schreibe `z_d = x_d²` und `Z = ∏_{d∈□} z_d`.

*Schritt 3 (Geraden, `i = 0`).* Sei `d ∈ □`. Die Werte von `y − dx` auf `W ∖ ℓ_d` sind `±(d′ − d)x_{d′}` (`d′ ∈ □ ∖ d`) und `±(y₀ − d x₀)`, und sie durchlaufen `F_q^*` genau einmal. Ihr Produkt ist `−1`, und es sind `(q−1)/2` Paare `±v`:

  `(−1)^{(q−1)/2} · P′(d)² · (Z/z_d) · (y₀ − d x₀)² = −1`,  also  `z_d = γ·(y₀/d − x₀)²`,  `γ := (−1)^{(q+1)/2} Z`.

Weil `z_d` ein Quadrat `≠ 0` ist, ist `γ = ε²` ein Quadrat, und nach Wahl des Vorzeichens von `a_d`:

  `(N)  a_d = ε·(y₀/d − x₀)·(1, d)`.

Für `x₀y₀ ≠ 0` liegen die Punkte `a_d` auf der Hyperbel `(X + εx₀)(Y − εy₀) = −γx₀y₀` durch das Zentrum; für `y₀ = 0` auf der Geraden `X = −εx₀`, für `x₀ = 0` auf `Y = εy₀`.

*Schritt 4 (getwistete Geraden, `i = 1`).* Sei `c ∈ □`. Die zwei Punkte von `W` in `V_{c,1}` sind `±a_d` für das eine `d = d(c)` mit `c = d/z_d`; also ist `d ↦ d/z_d` eine Bijektion von `□`. Die Werte von `y − cx³` auf `W ∖ V_{c,1}` sind `±x_{d′}(d′ − c z_{d′})` (`d′ ≠ d(c)`) und `±(y₀ − c x₀³)`, wieder mit Produkt `−1`. Es ist `∏_{d′≠d(c)} z_{d′}(d′ − c z_{d′})² = (Z/z_d)³ · ∏_{c′∈□∖c}(c′ − c)² = (Z/z_d)³·c^{−2}`, also

  `(y₀ − c x₀³)² = (−1)^{(q+1)/2}·z_d³c²/Z³ = z_d·d²/γ³`  mit `d = d(c)`, `c = d/z_d`.

Multiplikation mit `z_d²`, Einsetzen von `z_d = γu²`, `u = y₀/d − x₀`, und Wurzelziehen: `γy₀u² − d x₀³ = ±d u³`. Nach Multiplikation mit `d²` und mit `(y₀ − dx₀)³ = y₀³ − d³x₀³` (Charakteristik 3) gilt für jedes `d ∈ □` eine der beiden Gleichungen

  `(+)  y₀·(γ(y₀ − d x₀)² − y₀²) = 0`,
  `(−)  x₀³d³ + γy₀(y₀ − d x₀)² + y₀³ = 0`.

*Fall `x₀y₀ ≠ 0`.* (+) ist in `d` quadratisch mit Leitkoeffizient `γx₀²y₀ ≠ 0`, (−) kubisch mit Leitkoeffizient `x₀³ ≠ 0`. Zusammen haben sie höchstens 5 Nullstellen, es gibt aber `(q−1)/2 ≥ 13` Quadrate. Widerspruch.

*Fall `y₀ = 0`.* Nach (N) ist `x_d = −εx₀ =: ξ` für alle `d`, also `W = {±(ξ, ξd) : d ∈ □} ∪ {±(x₀, 0)}`. Für `d ∈ □` müssen die Werte `±ξ(d′ − d)`, `d′ ∈ □ ∖ d`, paarweise verschieden sein. Für `q ≡ 3 (mod 4)` ist `−d` kein Quadrat, für `q ≡ 1 (mod 4)` ist es eines; die Zahl der geordneten Paare von Quadraten `(d′, d″)` mit `d′ + d″ = −d` ist `(q − 2 − 2χ(−d) − χ(−1))/4`, also `(q+1)/4` bzw. `(q−5)/4` (Jacobi-Summe). Genau eines davon ist `(d, d)`, kein anderes enthält `d` oder hat `d′ = d″` (aus `2d′ = −d` folgt `d′ = d`). Es bleiben `(q−3)/4` bzw. `(q−9)/4 > 0` Paare `d′ ≠ d″` in `□ ∖ d` mit `d′ − d = −(d″ − d)`: zwei gleiche Werte. Widerspruch.

*Fall `x₀ = 0`.* Die Spiegelung `(x, y) ↦ (y, x)` bildet Steigungen `d` auf `1/d` ab, erhält `□` und führt auf den Fall `y₀ = 0`. ∎

**Bemerkungen.**
1. Für `h = 2` (`q = 9`, Baer) bricht der Beweis an genau zwei Stellen nicht: `(q−1)/2 = 4 ≤ 5`, und `(q − 9)/4 = 0`. Die Normalform (N) aus den Schritten 1–3 gilt auch dort. `satz_f3.py` läuft über alle `(w₀, ε)` und findet bei `q = 9` genau 24 reine Phantome (8 mit `w₀` auf einer Achse, 16 vom Hyperbeltyp), dieselbe Zahl wie die CP-SAT-Aufzählung in 286 (E3), und bei `q = 27` keines.
2. Schritt 4 benutzt nur das Produkt, nicht die volle Bijektivität. Die volle Aussage für `i = 1` ist: Auch `θ(W)` ist ein reines Phantom zu `□`.
3. Der Beweis braucht `B(W) ⊇ □`, nicht mehr. Ist `B(W)` um eine Richtung größer (`|B| = (q+1)/2`), so trägt deren Doppelgerade die Punkte `±w₀`; das ändert nichts.

**Korollar F3a.** Sei `q = 3^h ≥ 27` und `K = {(1, x, a·x^{3^e} + bx + c)}` mit `a ≠ 0`, `ggT(e, h) = 1`. Dann ist jede W-Schicht vom Korang 3 zu `K` mit `δ′ = 1` nah: `p₀ = Σ W ∈ W`, `τ_W ≤ 1`, und der Lift erfüllt `M(T) = τ(T) = c_T = Q/q`. Insbesondere gilt `(St_{1/q})` auf diesen Lifts für `q > 7(C−2)`.

*Beweis.* Die lineare Abbildung `(w₀, w₁, w₂) ↦ (w₀, w₁, (w₂ − bw₁ − cw₀)/a)` von `F_q³` führt `K` in `{(1, x, x^{3^e})}` über; dort ist `D = □`, weil die `(3^e − 1)`-ten Potenzen bei `ggT(e,h) = 1` genau die Quadrate sind. Nach Lemma R gäbe ein reines Phantom vom Korang 3 ein ebenes, das Satz F3 ausschließt. Also `p₀ ∈ W` (Satz 1), und `T ∖ Λ⁻¹(p₀)` ist ein exaktes OA; `M(T) ≥ c_T`, weil jede Faser über `p₀` Konfliktpartner hat (282 Satz A, Teil 4, mit `M_W = 1`). ∎

Nach Carlitz und McConnel sind die Graphen `a x^{p^e} + c` die einzigen Funktionen, deren Richtungen alle in einer Nebenklasse der Quadrate liegen (zitiert); Korollar F3a deckt bei `p = 3` also alle Spaltenmengen `K` mit `D_K ⊆ a□ + b` ab.

## 5. Überschuss 2

**Lemma H (Hüllkurve).** Sei `W` eine ebene W-Schicht mit Überschuss `δ′ ≤ q − 2` zu `D`, und `σ_j(X) ∈ F_q[X]` die `j`-te elementarsymmetrische Funktion der `q + δ′` Linearformen `y − xX`, `(x, y) ∈ W`; `deg σ_j ≤ j`. Dann gilt für jedes `d ∈ D`

  `G(T, d) = ∏_{c∈C_d} (T − c)`  mit  `G(T, X) := Σ_{j=0}^{δ′} (−1)^j σ_j(X) T^{δ′−j}`.

*Beweis.* `∏_W (T − y + dx) = (T^q − T)·∏_{c∈C_d}(T − c)`. Der Koeffizient von `T^{q+δ′−j}` ist links `(−1)^jσ_j(d)` und rechts `(−1)^j e_j(C_d)`, solange `q + δ′ − j > δ′ + 1`. ∎

Die Überschussgeraden der Richtung `d` sind also die Geraden `y = dx + c` mit `G(c, d) = 0`: die Tangenten der Steigung `d` an eine feste Kurve der Klasse `δ′`. Bei `δ′ = 1` ist das ein Punkt (der Summenpunkt). Bei `δ′ = 2` und ungeradem `q` ist `G = T² − σ₁T + σ₂` ein Kegelschnitt der dualen Ebene mit Diskriminante `Δ(X) = σ₁² − 4σ₂`, `deg Δ ≤ 2`, und `Δ(d)` ist für jedes `d ∈ D` ein Quadrat oder 0.

**Trichotomie für `D = □`.** Ist `q ≥ 23` ungerade und `Δ(d) ∈ □ ∪ {0}` für alle `d ∈ □`, so ist `Δ(x²)` bis auf eine Konstante ein Quadrat in `F_q[x]`: sonst wäre `|Σ_x χ(Δ(x²))| ≤ 3√q` (Weil, zitiert), die Summe ist aber `≥ q − 6`. Es bleiben `Δ = γ(X − a)²` oder `Δ = γ` (`γ ∈ □`), `Δ = 0`, `Δ = γX` (`γ ∈ □`). Für `q = 27` und `q = 81` zählt `zwei.py disk` alle `q³` Polynome durch und findet genau diese (`q = 27`: 351, 13 + 1, 13; `q = 81`: 3240, 40 + 1, 40).

- **(Z) Zwei Zentren:** `G = (T − B₁ + A₁X)(T − B₂ + A₂X)` mit `p_i = (A_i, B_i) ∈ F_q²`, `p₁ ≠ p₂`. Die Überschussgeraden der Richtung `d` gehen durch `p₁` und `p₂`.
- **(D) Doppelzentrum:** `Δ = 0`. Jede Gerade mit Steigung in `□` durch `p = Σ_W w/2` trägt drei Punkte.
- **(H) Hyperbel:** `Δ = γX`. Nach Translation (`σ₁ ≡ 0`) und Streckung sind die Überschussgeraden genau die Tangenten `y = e²x ± 2e` der Hyperbel `xy = −1`.

**Lemma P (Abschälen im ebenen Modell).** Ist `p` ein Zentrum und `p ∈ W`, so ist `W ∖ {p}` eine W-Schicht mit Überschuss `δ′ − 1`, deren Korrekturen aus denen von `W` durch Streichen einer Kopie von `B − Ad` entstehen. (Nr. 392, Lemma P, hier wörtlich.)

**Satz H3 (keine Hyperbel).** Sei `q = 3^h`, `h ≥ 2`. Es gibt keine ebene W-Schicht mit `δ′ = 2` zu einer Richtungsmenge `D ⊇ □`, deren Korrekturen `C_d = {±2e}` für `d = e²` sind.

*Beweis.* Sei `c ∈ □`, `γ² = c`, `V = V_{c,1}`, `v = (a, b)` und `π_d(x, y) = y − dx`. Für `d = e²` ist `π_d(V) = {cx³ − e²x}` der Kern von `z ↦ Tr(βz)` mit `β = γ/e³` (aus `Tr(βcx³) = Tr((βc)^{q/3}x)` folgt `β² = c/e⁶`). Eine Gerade der Steigung `d` mit Achsenabschnitt `κ` liegt genau dann in `v + V + ℓ_d`, wenn `Tr(β(κ − b + e²a)) = 0`. Für die zwei Tangenten `κ = ±2e` und Summation über `d`, also über `e ∈ F_q^*`, ergibt sich mit `u = 1/e`

  `S(v) = #{u ∈ F_q^* : Tr(γu² + λu) = 0}`,  `λ = γa − (γb)^{q/3}`

(das Vorzeichen von `λ` hängt von der Wahl von `γ` ab und spielt keine Rolle). Lemma A gibt mit `m_d = 3`, `δ′ = 2`, `n − 1 = (q−3)/2`:

  `|W ∩ (v + V)| = 1 + (3S(v) − (q − 3))/q = 3N_λ/q`,  `N_λ = #{u ∈ F_q : Tr(γu² + λu) = 0} = #{w : Tr(γw²) = Tr(λ²/γ)}`.

`w ↦ Tr(γw²)` ist eine nicht ausgeartete quadratische Form in `h` Variablen über `F_3`. Sie stellt jedes `t ≠ 0` genau `3^{h−1} ± 3^{(h−1)/2}`-mal dar (`h` ungerade) bzw. `3^{h−1} ± 3^{h/2−1}`-mal (`h` gerade) (Lidl–Niederreiter, Sätze 6.26, 6.27, zitiert). Für `h ≥ 2` ist das nicht durch `3^{h−1}` teilbar. `λ` durchläuft mit `a` ganz `F_q`, und `Tr(λ²/γ)` verschwindet nicht identisch. Für ein solches `v` wäre `|W ∩ (v+V)|` keine ganze Zahl. ∎

`zwei.py ganz` zählt `S(v)` direkt für alle `c` und alle Nebenklassen: bei `q = 27` treten die Sollzahlen `2/3, 1, 4/3` auf (78, 117, 156 Nebenklassen), bei `q = 9` die Sollzahlen `1/3, 2/3, 4/3, 5/3`; das sind genau die Werte `N_λ/3^{h−1}` aus dem Beweis. Für Primzahlen gibt es keinen Twist, und dort existieren Hyperbel-Schichten (`q = 5, 7, 11`, Rechnung; `q = 13, 17, 19`: keine).

**Satz F3-2.** Sei `q = 3^h ≥ 27` und `W` eine ebene W-Schicht mit `δ′ = 2` zur Richtungsmenge `□` (also zu `K = Graph(x³)`). Dann enthält `W` eine konfliktfreie Schicht mit Überschuss 0 (`τ_W ≤ 2`, `M(T) ≤ τ(T) ≤ c_T`), oder `W` ist ein **reines Zwei-Zentren-Phantom**: Fall (Z) mit `p₁, p₂ ∉ W`. Für `q = 27` und `q = 81` gibt es kein reines Zwei-Zentren-Phantom.

*Beweis.* (H) schließt Satz H3 aus. (D): Liegt `p` in `W`, so ist `W ∖ {p}` nach Lemma P ein reines 1-Phantom zu `□` mit Zentrum `p`; Satz F3. Liegt `p` nicht in `W`, so trägt `W` mindestens `3(q−1)/2 > q + 2` Punkte. (Z) mit `p₁ ∈ W`: `W ∖ {p₁}` hat Überschuss 1 und Summenpunkt `p₂`; nach Satz F3 ist `p₂ ∈ W`, und `W ∖ {p₁, p₂}` ist exakt. Rechnung zu (Z) rein: Bis auf Translation und die Abbildungen `(x, y) ↦ (αx, βy)`, `β/α ∈ □`, ist `p₁ = 0` und `p₂ ∈ {(1,0), (0,1), (1,1), (1,ν)}` (`ν` ein Nichtquadrat). Alle vier Modelle sind bei `q = 27` und `q = 81` laut CP-SAT unlösbar; bei `q = 27` auch ohne die Gleichungen des Zusatzes zu Lemma T. ∎

**Wie ein Gegenbeispiel bei `δ′ = 2` aussähe.** In einem reinen Zwei-Zentren-Phantom liegt jeder Punkt von `W` auf höchstens einer Überschussgeraden durch `p₁` und höchstens einer durch `p₂`, und jede der `q − 1` Überschussgeraden trägt zwei Punkte. Der Konfliktgraph besteht aus Wegen und geraden Kreisen mit zusammen `q − 1` Kanten (liegt `p₁p₂` selbst in einer Quadratrichtung, so kommt ein Dreieck dazu), also `M_W ≥ (q−1)/2` bei `δ′ = 2`. Das verletzte `(St_{1/q})` für jedes `C ≥ 3`. Bei `q = 9` gibt es solche Phantome (3 der 4 Lagen von `p₂`). Für `q = 3^h`, `h ≥ 5`, ist ihre Nichtexistenz **offen**; nach dem Zusatz zu Lemma T wäre mit `W` auch `θ^i(W)` eines, mit den Zentren `θ^i(p_j)`.

**Ausblick: Zentrenzwang (nicht bewiesen).** Der Beweis von Satz H3 ist ein Ganzzahligkeitstest: `|W ∩ (v+V)| − 1` ist nach (A) eine Charaktersumme über die Überschussgeraden, geteilt durch `q`. Für einen gekrümmten Zweig der Hüllkurve hat diese Summe die Größe `O(√q)`, muss aber ein Vielfaches von `q` sein und über alle `v` die Summe `δ′` haben. Ein Zentrum liefert dagegen eine exakte Summe, weil `Tr(β_d·π_d(p − v))` in `1/x` (`d = x^{s−1}`) `F_s`-linear ist. Das legt nahe: Für Frobenius-Richtungen `H_s`, festes `δ′` und großes `q` besteht jede Hüllkurve aus Zentren. Für ungerades `s` und `δ′ = 2` geht der Beweis von Satz H3 mit der Weil-Schranke für `Σ_u ψ(Tr(αu^{(s+1)/2} + λu))` durch (Skizze, nicht ausgeschrieben). Zusammen mit Lemma P bliebe dann für jedes feste `δ′` nur die Frage nach reinen Mehr-Zentren-Phantomen.

## 6. Was für `s ≥ 4` fehlt

Sei `q = s^h`, `h ≥ 3`, `K = Graph(x^s)`, `W` ein reines Phantom mit `B(W) ⊇ H_s` und Zentrum 0. Die Schritte 1, 2 und 4 des Beweises von Satz F3 gehen durch:

- Auf `ℓ_d` liegen `a_d = x_d(1, d)` und `t_d·a_d` mit `t_d ∈ F_s^* ∖ {1}` (Korollar 5a aus 286).
- Für jedes `i` ist `β_i: d ↦ d·x_d^{1−s^i}` eine Bijektion von `H_s`.
- Mit `O = W ∖ Q_{H_s}`, `E_i(C) = ∏_{(x,y)∈O}(y − C x^{s^i})` und `κ_i = ∏_d t_d x_d^{2s^i}` gilt für alle `d ∈ H_s` und alle `i`:

  `(P)  κ_i·E_i(β_i(d)) = −t_d·d²·x_d²`  (rechte Seite unabhängig von `i`).

*Herleitung von (P).* Die Werte von `y − c x^{s^i}` auf `W ∖ V_{c,i}` haben das Produkt `−1`. Auf `a_{d′}` und `t_{d′}a_{d′}` sind sie `x_{d′}^{s^i}(β_i(d′) − c)` und das `t_{d′}`-fache; `∏_{c′∈H_s∖c}(c′ − c)² = (n/c)² = c^{−2}` wegen `n ≡ 1 (mod p)`; einsetzen von `c = β_i(d)`.

Für `s = 3` ist `|O| = 2`, `t_d = −1`, und (P) für `i = 0` löst nach `x_d` auf. Für `s ≥ 4` ist `|O| = q + 1 − 2n = ((s−3)q + s + 1)/(s−1)`, und `E_i` hat hohen Grad. Die Momentenbedingungen sind dagegen stark überbestimmt. Für `1 ≤ j < n` verschwindet `σ_j` identisch (Grad `≤ j`, Nullstellen in `H_s`), also auch die Potenzsumme `Σ_W (y − xX)^j`, insbesondere `Σ_W x^j = 0`. Dasselbe gilt für `θ^i(W)`: `Σ_W x^{j s^i} = 0`. Multiplikation mit `s^i` modulo `q − 1` verschiebt die `h` Ziffern zur Basis `s` zyklisch, und `j ≤ n − 1 = (1…10)_s` lässt sich genau dann erreichen, wenn eine Ziffer 0 ist. Also:

  `Σ_W x^e = 0` für jedes `e ∈ [1, q−2]`, das zur Basis `s` eine Ziffer 0 hat.

Die Zahl `m(v)` der Punkte von `W` mit `x = v ≠ 0` ist deshalb modulo `p` ein Polynom in `v`, dessen Exponenten nur Ziffern `≤ s − 2` haben. Bei `s = 3` ist das von selbst erfüllt (`(v + a)^{(q−1)/2} = ∏_i (v^{3^i} + a^{3^i})` hat nur Ziffern 0, 1). Ein Widerspruch für alle `h ≥ 3` ist daraus **nicht** hergeleitet. Rechnung: kein reines Phantom bei `q = 64` (`s = 4`, `h = 3`). Die Aussagen dieses Abschnitts sind an Baer-Phantomen (`h = 2`, `s = 3, 4, 5, 7`) nachgezählt (E6).

## 7. Rechnungen

Hardware: 4 vCPU, Python 3.13.18, OR-Tools 9.15 (CP-SAT, 4 Worker, `random_seed = 1`). Kein `ca3_search`-Lauf, `moves/sec` entfällt. Zeiten sind Wanduhr auf dieser Maschine.

| Lauf | Inhalt | Ergebnis | Belegart |
|---|---|---|---|
| E1 | `satz_f3.py 9 27`: Normalform (N) über alle `(w₀, ε)`, Phantomeigenschaft direkt geprüft; Zählung zum Achsenfall | `q = 9`: 24 Phantome (8 Achse, 16 Hyperbel), `W = −W`, alle `V_{c,i}` transversal; `q = 27`: keines; `(q−3)/4 = 6` Paare im Achsenfall | Rechnung, vollständig, ohne Löser |
| E2 | `lemma_a.py`: Formel (A) als Bruch in jeder Nebenklasse jeder Untergruppe, an 27 zufälligen Schichten (`q = 9, 16, 25, 27`; `δ′ = 1 … 4`; Frobenius und Spur) | stimmt überall; leere Nebenklassen nur bei `q = 9`, `δ′ = 3 > s − 1` (Lemma T scharf) | Rechnung, exakt, ohne Löser |
| E3 | `phantom1.py`: reine 1-Phantome im ebenen Modell | Kontrollen `h = 2` (`q = 9, 16, 25`): Zeuge, nachgeprüft samt Lemma A. `q = 27` (`x³`, Spur): UNSAT mit und ohne Abschlussgleichungen. `q = 64` (`x⁴`), `q = 81` (Spur), `q = 81` (`x³`): UNSAT mit Abschlussgleichungen (9 s, 11 s, 48 s) | Zeuge geprüft bzw. laut CP-SAT (UNSAT), ohne DRAT |
| E4 | `zwei.py`: Diskriminanten (`disk`), Sollzahlen im Hyperbelfall (`ganz`), Hyperbel- und Zwei-Zentren-Modelle | Trichotomie bei `q = 27, 81` vollständig; Sollzahlen gebrochen (`q = 9`: 36 von 36 Nebenklassen, `q = 27`: 234 von 351); Hyperbel: Zeuge bei `q = 5, 7, 11`, UNSAT bei `q = 9, 13, 17, 19, 27`; Zentren: Zeuge bei `q = 9` (3 von 4 Lagen), UNSAT bei `q = 27` (mit und ohne Zusatz) und `q = 81` (je etwa 20 s) | Rechnung exakt (`disk`, `ganz`); Zeugen geprüft; UNSAT laut CP-SAT |
| E5 | `maxm.py 9 sq 2`, `9 sq 3` | `M_W = 5`, `6` (optimal), wie in 282 §4.2 | CP-SAT, Zeuge nachgezählt |
| E6 | `abschnitt6.py 9 16 25 49`: die Aussagen von §6 an je einem Baer-Phantom (`s = 3, 4, 5, 7`, `h = 2`) | Punktepaare `F_s`-proportional, `β₁` bijektiv, (P) für `i = 0, 1`, `Σ_W x^e = 0` für alle `e` mit einer Ziffer 0 | Rechnung an vier Zeugen |

`run_all.sh` rechnet E1–E6 nach (132 s auf dieser Maschine; Ausgabe identisch mit `output.txt`). Längere Läufe (nicht in `run_all.sh`):

| Aufruf | Ergebnis |
|---|---|
| `mrd3.py 900 2 0` (`(Ph_{3,3})`, Grundmodell + Spaltenfamilie + 169 Blöcke, 60 021 Gleichungen) | offen (UNKNOWN nach 900 s, 1608 Konflikte) |
| `maxm.py 27 sq 3 300` | bester Fund `M_W = 3 = δ′`; CP-SAT-Schranke 15, nicht geschlossen |
| `maxm.py 27 spur3 2 300` | bester Fund `M_W = 2 = δ′`; CP-SAT-Schranke 14, nicht geschlossen |
| `phantom1.py 27 sq 60` | UNSAT (wie `frob1`; Kontrolle der Typen) |
| `phantom1.py 125 frob1 1500` (`q = 125`, `x⁵`, `s = 5`, `h = 3`) | nicht gelaufen: zwei Anläufe vor dem Zeitlimit abgebrochen (einmal von mir nach etwa 13 min, einmal durch einen Neustart der Sitzung), kein Befund |

**Zur Belegart.** Die UNSAT-Aussagen mit Abschlussgleichungen gelten für das Grundmodell nur über Lemma A (Handbeweis; in E2 und an jedem Zeugen nachgezählt). Bei `q = 27` sind beide Fassungen gerechnet und stimmen überein; `q = 81`, `x³`, war schon in 286 ohne Zusatz UNSAT (257 s). Für `q = 64` (`x⁴`) und `q = 81` (Spur) blieb das Grundmodell in 286 nach 300 s offen. Alle UNSAT-Aussagen sind ohne DRAT.


## 8. Einordnung zu (H2) und (H3)

- **Das Fenster enthält die Phantomfrage in jedem Korang.** Ist `W ⊆ F_q^r` ein reines 1-Phantom zu Spalten, von denen je vier unabhängig sind (`4 ≤ r ≤ q − 1`), so ist `c_T = q^{q−r}` im Fenster und `M_W ≥ ⌊q/2⌋` (286 Lemma 8; der Beweis benutzt nur die Unabhängigkeit von je vier Spalten). `(St_{1/q})` im großen Überschuss verlangt also für jedes `r` die Nichtexistenz solcher Phantome. Der große Überschuss ist in diesem Sinn nicht leichter als (F_q): Er enthält dieselbe Frage in jedem kleineren Korang, und im Korang 3 gibt es Phantome (Baer).
- **(H2), (H3)** sind nicht berührt. Lemma 5 gilt in jedem Korang (286); eine Fassung von Lemma A mit Überschuss habe ich dort nicht ausgeschrieben. Was im Korang `≥ 4` fehlt, ist eine zweite Netzfamilie wie die `V_{c,i}`: Für die Normkurve kenne ich keine.

## 9. Was sich ergibt

1. **Für Korollar 1b.** `(St_{1/q})` gilt auf den Korang-3-Lifts zu Frobenius-Spalten in Charakteristik 3 beim Überschuss 1 für alle `q = 3^h ≥ 27`, und zwar in der starken Form `M(T) = c_T`; beim Überschuss 2 im ebenen Modell für `q = 27` und `q = 81` (`M(T) ≤ c_T`). Zusammen mit Nachtrag 286 (Primzahlen; Baer mit `M/c_T = √q + 1`) und Nachtrag 282 (Bogen- und Fernlinien-Spalten) ist im Korang 3 beim Überschuss 1 kein Fall mehr bekannt, in dem `M/c_T` über `√q + 1` liegen könnte, außer `F_s`-lineare Spalten mit `s ≥ 4` oder nicht-Frobenius mit `s = 3`, und dort sagen die Rechnungen (`q = 27, 64, 81`) „kein Phantom“.
2. **Die Baer-Familie ist die Ausnahme `h = 2`.** Der Beweis von Satz F3 zeigt, warum: Bei `h = 2` hat die Twist-Bedingung zu wenige Richtungen (`(q−1)/2 = 4 ≤ 5`), ab `h = 3` zu viele. Vermutung: Für `F_s`-lineare Spalten vom Rang `h ≥ 3` gibt es kein reines 1-Phantom.
3. **Rechnerisch** sind die Abschlussgleichungen der Hebel: Sie sind Folgerungen, kosten nichts an Allgemeinheit und machen aus Zeitlimit-Fällen Sekundenfälle.
4. **Nächste Schritte, nach Ertrag geordnet.**
   - Satz F3 für `s ≥ 4`: (P) und die Momentenbedingungen aus §6 zu einem Widerspruch führen; oder zuerst `s = 3` für gestreute nicht-Frobenius-Spalten (dort gilt noch `W ∩ Q = −(W ∩ Q)`, 286 Korollar 5c, und die Produktformel für die Geraden bestimmt `x_d²` aus den Punkten außerhalb von `Q`).
   - `δ′ = 2` für alle `q = 3^h`: reine Zwei-Zentren-Phantome für `h ≥ 5` ausschließen. Der Zusatz zu Lemma T liefert die getwisteten Zentren; es fehlt die Auflösung wie in Schritt 3 von Satz F3.
   - Zentrenzwang (§5, Ausblick) für festes `δ′` beweisen. Danach bliebe in (H1) für Frobenius-Spalten nur die Frage nach reinen Mehr-Zentren-Phantomen. Für `δ′ ≥ s` fällt Lemma T weg; (A) als Ganzzahligkeitstest bleibt.
   - (H2): eine Netzfamilie für die Normkurve suchen, oder zeigen, dass es keine gibt.
5. **Gegenlese** durch eine andere Modellfamilie: Lemma A, Lemma T, Lemma R, Satz F3 (alle Handbeweis).

## 10. Literatur (zitiert, nicht nachgerechnet)

- L. Carlitz, A theorem on permutations in a finite field, Proc. Amer. Math. Soc. 11 (1960); R. McConnel, Pseudo-ordered polynomials over a finite field, Acta Arith. 8 (1963). Nur für die Einordnung nach Korollar F3a.
- A. Weil, Schranke für Charaktersummen `Σ χ(f(x))`; nur für die Trichotomie bei `q ≥ 23` außerhalb von `q = 27, 81` (dort nachgerechnet).
- R. Lidl, H. Niederreiter, Finite Fields, Sätze 6.26 und 6.27 (Darstellungszahlen nicht ausgearteter quadratischer Formen); für Satz H3. Bei `q = 9, 27` sind die Zahlen in `zwei.py ganz` direkt gezählt.

## 11. Reproduktion

```bash
pip install ortools          # 9.15
bash scripts/fernziel/lemma_z_gross_abschluss/run_all.sh
```

`run_all.sh` prüft `SHA256SUMS`, rechnet E1–E6 nach und vergleicht mit `output.txt`.

| Datei | Inhalt |
|---|---|
| `ff.py` | `GF(q)` (unverändert aus `lemma_z_gross_phantome/`) |
| `satz_f3.py` | Normalform zu Satz F3, ohne Löser |
| `lemma_a.py` | Formel (A) und Lemma T an zufälligen Schichten, exakte Brüche |
| `phantom1.py` | reine 1-Phantome im ebenen Modell, mit und ohne Abschlussgleichungen |
| `zwei.py` | Überschuss 2: Diskriminanten, Sollzahlen zu Satz H3, Hyperbel- und Zwei-Zentren-Modelle |
| `maxm.py` | großes Matching einer W-Schicht (CP-SAT, mit Schranke) |
| `abschnitt6.py` | §6 an Baer-Phantomen: (P), `β₁`, Momente |
| `mrd3.py` | `(Ph_{3,3})` mit Abschlussgleichungen |
| `run_all.sh`, `output.txt`, `SHA256SUMS` | Reproduktion, Sollausgabe, Prüfsummen |

## HANDOVER

```
branch: claude/sweet-bohr-dsw4yb
commit: siehe PR (ein Commit auf main @ 8e2682b)
target: Lemma Z, Korollar 1b, (St_{1/q}) fuer q-2 <= c_T <= 3(C-2)Q/q
live_record: unveraendert (kein Suchlauf auf CA-Zellen)
RUN_LOG (letzte 3, unveraendert): STAERKE5-HALL-GEBROCHEN | STAERKE5-HALL-DRITT | GEGENLESE-HALL-KOPPLUNG
gate_status: verifiers SHA256 3/3 ok, git diff main -- verifiers/ leer, test_verifiers.py 23/23
files: 1 Dokument + 11 Dateien unter scripts/fernziel/lemma_z_gross_abschluss/ neu / 0 geaendert / geschuetzte Pfade: leer
budget: Rechenzeit Erstlauf ca. 1,5 h (4 vCPU, CP-SAT), Repro run_all.sh 132 s
deviations: kein Beweis und kein Gegenbeispiel fuer allgemeines T; (H2), (H3) nicht bearbeitet;
  RUN_LOG, STATUS, THEOREMS, ANSAETZE nicht angefasst (Bericht, wie Nachtrag 282, 286);
  OR-Tools als Abhaengigkeit; (Ph_{3,3}) nach 900 s offen; q = 125 (x^5) nicht gelaufen (zwei
  Anlaeufe abgebrochen, kein Befund)
unverified: Lemma A, T, R, H, Saetze F3, H3, F3-2: Handbeweis ohne Fremdgegenlese; benutzt
  Satz 1, Satz 2, Lemma 5 aus Nachtrag 286 und Satz A aus 282 (beide ungeprueft); zitiert:
  Darstellungszahlen quadratischer Formen (Lidl-Niederreiter), Weil-Schranke, Carlitz/McConnel;
  UNSAT-Aussagen ohne DRAT; "Zentrenzwang" (Par. 5) ist Vermutung mit Skizze
result: Frobenius-Spalten x^(3^e) ueber F_(3^h), h >= 3, ggT(e,h) = 1: kein reines 1-Phantom
  (Satz F3), jeder Korang-3-Lift mit delta' = 1 nah, M(T) = c_T; delta' = 2 eben: nah oder
  reines Zwei-Zentren-Phantom (keines bei q = 27, 81); kein reines 1-Phantom bei
  q = 64 (x^4), q = 81 (Spur); (St_{1/q}) allgemein offen
repro: bash scripts/fernziel/lemma_z_gross_abschluss/run_all.sh  (SHA-256 output.txt in SHA256SUMS)
decision_question:
  A) Satz F3 + Lemma A/T/R als Nr. aufnehmen (Gegenlese durch andere Modellfamilie zuerst)
  B) naechster Auftrag "Zentrenzwang + reine Mehr-Zentren-Phantome" fuer Frobenius-Spalten
     (Ziel: (H1) fuer Frobenius-Spalten bei festem delta', zunaechst im ebenen Modell)
  C) (Ph_{3,3}) mit festem Rang-1-Teil (Bijektionen von PG(2,3), die Geraden auf Boegen abbilden)
     und SAT/DRAT
```

