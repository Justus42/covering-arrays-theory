Außerhalb der Stufen, ungeprüft, kein Status.

# Lemma Z, (St₄) und (PH₄): Rédei-Lücke, Schattenzählung, nah oder fern

25.12.2026 · Claude Code (Anthropic) · Lesestand `main @ 8e63c6a` (nach #739) · Folgeauftrag zu [LEMMA_Z_ST_OPUS.md](LEMMA_Z_ST_OPUS.md) (Nachtrag 245). Theorie- und Rechenauftrag, keine Gegenlese, kein Lean. Prüfer: [`scripts/fernziel/lemma_z_st4/`](../../scripts/fernziel/lemma_z_st4/).

## 0. Ergebnis und Urteil

**Kurz.** (St₄) ist nicht bewiesen, ein Gegenbeispiel ist nicht gefunden. Neu ist eine **Lücke**: Eine `W`-Schicht mit festem Überschuss `δ` enthält eine Transversale ganz oder verfehlt von **jeder** Transversale mindestens `q²/2 − O(δq)` Punkte (Satz S). Daraus folgt eine Dichotomie „nah oder fern“ (Korollar N), und (St₄) reduziert sich auf eine Existenzfrage: **Gibt es für große `q` ferne `W`-Schichten mit festem `δ`?** Ist die Antwort nein (Vermutung (F₄)), so gilt `M_W ≤ δ` und (PH₄) (Satz N). Jedes reine Phantom mit `δ ≤ q − 2` ist fern. Ferne Schichten gibt es für jedes `q ≥ 5` ab `δ = q − 2` (Achsenstern, `M_W = δ + 1`); (F₄) ist also eine Aussage über `δ ≤ q − 3`.

| Aussage | Inhalt | Belegart |
|---|---|---|
| Lemma R (§2) | Rédei-Verschwinden: `e_j(ξ·w : w ∈ W) ≡ 0` für `δ < j ≤ q − 2`, jede Primzahlpotenz `q` | Handbeweis, ungeprüft; an den Zeugen `q = 5` nachgerechnet (`naehe.py`) |
| Lemma D, Satz G (§2) | jede unausgeglichene Hyperebenen-Richtung ist stark unausgeglichen; `\|W ∖ T\| ≤ q − 2` ⇒ `T ⊆ W` für Ebenen `T` | Handbeweis, ungeprüft; Lemma D an den Zeugen nachgerechnet |
| Lemma A, Satz S (§3) | Schattenzählung, Lücke `ρ*(q, δ)` für jede Transversale | Handbeweis, ungeprüft; (S1) an allen Ebenen und Zeugen nachgerechnet |
| Lemma E, Korollar N (§3) | Korrekturmultiset eindeutig für `δ ≤ q − 2`; nah oder fern; reine Phantome sind fern | Handbeweis, ungeprüft |
| Lemma P, Satz E1 (§3) | Abschälen: Schicht mit Korrekturmultiset ist nah oder enthält ein reines Phantom kleineren Überschusses; bei `δ = 1` existiert `P = {Σw}` immer, (F₄) ⟺ (PH₄) | Handbeweis, ungeprüft |
| Satz V (§3) | partielle Transversale `I ⊄ T` ⇒ `\|I ∩ T\| ≤ (q² + 3q − 4)/2` | Handbeweis, ungeprüft; scharf bei `q = 5` (Stichprobe) und `q = 7` (Zeuge) |
| Satz N (§4) | (F₄) ⇒ (St₄) mit `M_W ≤ δ` und (PH₄); unter (V_ε) (St₄) ⟺ (F₄) | Handbeweis, ungeprüft |
| Achsenstern (§5) | ferne Schichten mit `δ = q − 2, q − 1` für jedes `q ≥ 5`, `M_W = δ + 1` | Handbeweis; `q = 5, 7` nachgerechnet |
| Beobachtung T (§5) | alle Transversalen sind affine Ebenen bei `q = 5, 7, 8`; bei `q = 4` nicht (432 durch 0, 54 linear, alle additiv), bei `q = 9` gibt es nicht additive | Rechnung, vollständige SAT-Aufzählung |
| (F₄) bei `δ = 1` (§8) | jede `W`-Schicht mit `δ = 1` ist nah bei `q = 4, 5, 7`, also `M_W = 1`; `q = 8, 9` offen nach je 3000 s | Satz E1 + SAT (UNSAT), vollständig |
| Phantome `q = 5`, `δ = 2` (§8) | keine, alle 14 Fälle für `P` (bis auf Symmetrie); mit Lemma P: jede Schicht mit Korrekturmultiset und `δ ≤ 2` ist nah | SAT (UNSAT), vollständig |
| Phantome `q = 4`, `δ = 2 = q − 2` (§8) | **existieren**: 8 von 12 Fällen für `P`, `M_W` bis 6; dazu eine ferne Schicht ohne Korrekturmultiset | SAT, Zeugen ohne Löser geprüft |
| Phantome `q = 8, 9` (§8) | `δ = 2, 3`: offen nach je 1 h; `q = 8`, `δ = 2`: alle 12 Fälle für `P` offen (je 400 s, einer 1 h) | offen |
| `M_W` bei `q = 7`, `δ ≥ 2` (§8) | CP-SAT kommt über eine nahe Startschicht nicht hinaus, obere Schranken nichtssagend | Heuristische Suche erfolglos (Modell zu groß) |
| Frage (b) (§6) | Lemma-T-Hebel und Lemma-M/RM-Grad tragen nicht; tragend sind Eindeutigkeit + Schattenzählung | Argument; zwei Wege als tot gemeldet |
| Frage (c) (§7) | Korang-5-Lifts mit `δ₅ = μq`, `q ∤ δ₅` treffen das Fenster und sind keine Korang-4-Lifts | Handbeweis (Satz L des Vorgängers in Korang `r`) |

**Urteil.** Der Weg über (b) im vorgeschlagenen Sinn (Lemma T, Polynommethode allein) ist tot; die Polynommethode liefert Lemma R/D, sieht aber die Reinheit nicht. Tragfähig ist die Schattenzählung: Sie macht aus „`M_W = o(q²)`?“ die schärfere, rein kombinatorische Frage (F₄) für `δ ≤ q − 3`. Für (F₄) fehlt ein Beweis, schon bei `δ = 1`. Die Rechnungen stützen sie: In allen vollständig gerechneten Fällen mit `δ ≤ q − 3` (`q = 5`, `δ = 1, 2` mit Korrekturmultiset; `q = 7`, `δ = 1`) ist jede Schicht nah, und alle gefundenen fernen Schichten und Phantome liegen bei `δ ≥ q − 2`. Bei `q = 4` (`δ = 2 = q − 2`) gibt es reine Phantome mit `M_W = 3δ`; das ist die Kleinfall-Ausnahme, die Lemma E erwarten lässt. Frage (c) ist mit **ja** beantwortet: (St) hängt nicht nur an Korang-4-Lifts; die Schranken aus §3 werden in Korang 5 um den Faktor `q` schwächer.

## 1. Notation

Wie im Vorgängerbericht §1. `q` Primzahlpotenz, Normkurve `v_t = (1, t, t², t³)`, `t ∈ F_q`, `U_st = ⟨v_s, v_t⟩`. Eine **`W`-Schicht** ist ein `W ⊆ F_q⁴`, das jede Nebenklasse jeder Ebene `U_st` trifft; `δ = |W| − q²` (der Überschuss ist in jeder Richtung derselbe). `G_W` ist der Konfliktgraph (zwei Punkte in derselben Nebenklasse eines `U_st`), `M_W`, `τ_W`, `α_W` sind Matching-, Überdeckungs- und Unabhängigkeitszahl; `τ_W = |W| − α_W` und `M_W ≤ τ_W ≤ 2M_W`.

Neu in diesem Bericht:
- Eine **Transversale** ist eine `W`-Schicht mit `δ = 0`. Eine **partielle Transversale** ist ein `I` mit `|I ∩ K| ≤ 1` für jede Nebenklasse; das sind genau die unabhängigen Mengen von `G_W` in `W`, also `α_W = max{|I| : I ⊆ W partielle Transversale}`.
- **Gewicht** `wt(x)`: kleinste Anzahl von Kurvenvektoren, aus denen `x` linear kombiniert wird (`0, 1, 2, 3, 4`). `wt(x) ≤ 2` heißt `x ∈ B₂ := ⋃ U_st`. Gewicht 1: `x` liegt auf einer **Achse** `⟨v_t⟩`. Ein `x` vom Gewicht 2 liegt in genau einer Ebene `U_st`, ein `x` vom Gewicht 1 auf der Achse `⟨v_t⟩` in den `q − 1` Ebenen `U_st`, `s ≠ t`.
- **Schatten.** Ist `T` eine Transversale und `e ∉ T`, so enthält `e + U_st` genau einen Punkt `sh_st(e)` von `T`. `Sh(e)` ist die Menge dieser `C(q,2)` Punkte.
- `Z = {ξ ≠ 0 : ξ ⊥ U_st für ein Paar st}` (Richtungen von Hyperebenen, die ein `U_st` enthalten). Mit `ξ(t) := ξ·v_t` ist `ξ` ein Polynom vom Grad `≤ 3` in `t`; `ξ ∈ Z` heißt: `ξ(t)` hat mindestens zwei Nullstellen in `F_q`.
- Eine `W`-Schicht heißt **nah**, wenn sie eine Transversale enthält, sonst **fern**.

## 2. Polynommethode: Rédei-Verschwinden und Hyperebenen-Dichotomie

**Lemma R (Rédei-Verschwinden).** Sei `W` eine `W`-Schicht mit Überschuss `δ` und `e_j(ξ) := e_j(ξ·w : w ∈ W)` die `j`-te elementarsymmetrische Funktion der Linearformen `ξ·w`, ein homogenes Polynom vom Grad `j` in `ξ`. Dann ist `e_j ≡ 0` als Polynom für `δ < j ≤ q − 2`. Hat `W` ein Korrekturmultiset `P`, so gilt für alle `ξ ∈ F_q⁴`:
`∏_{w∈W} (1 − (ξ·w)z) ≡ ∏_{p∈P} (1 − (ξ·p)z)  (mod z^{q−1})`.

*Beweis.* Für `ξ ∈ Z`, etwa `ξ ⊥ U_st`, ist jede Niveaumenge `{ξ·x = a}` Vereinigung von `q` Nebenklassen von `U_st`; sie enthält `q + E_ξ(a)` Punkte von `W` mit `E_ξ(a) ≥ 0`, `Σ_a E_ξ(a) = δ`. Also ist `∏_W (Y − ξ·w) = (Y^q − Y)^q · ∏_a (Y − a)^{E_ξ(a)} = (Y^{q²} − Y^q)·e_ξ(Y)` mit `e_ξ` normiert vom Grad `δ`. Der Koeffizient von `Y^{q²+δ−j}` ist für `δ < j ≤ q − 2` null: `Y^{q²}e_ξ` liefert nur Grade `≥ q²`, `Y^q e_ξ` nur Grade `≤ q + δ`. Also verschwindet `e_j` auf `Z ∪ {0}`. Ein homogenes `Φ` vom Grad `j ≤ q − 2`, das dort verschwindet, ist null: (i) Auf der Ebene `U_st^⊥` ist `Φ` eine binäre Form vom Grad `j ≤ q`, die in allen `q + 1` Punkten von `PG(1, q)` verschwindet, also das Nullpolynom. (ii) Im Unterraum `Π_s = {ξ(s) = 0}` (Dimension 3) ist `Φ` eine ternäre Form vom Grad `j`, die durch die `q − 1` paarweise verschiedenen Linearformen der Ebenen `U_st^⊥ ⊂ Π_s` (`t ≠ s`) teilbar ist; wegen `j < q − 1` ist sie null. (iii) Also teilt jede der `q` paarweise nicht proportionalen Linearformen `ξ ↦ ξ(s)` das Polynom `Φ`; wegen `j < q` ist `Φ = 0`. Mit Korrekturmultiset ist `E_ξ(a) = |P ∩ {ξ·x = a}|` und `e_ξ(Y) = ∏_P(Y − ξ·p)`; derselbe Schluss, angewandt auf die Differenz der Koeffizienten beider Seiten, gibt die zweite Aussage. ∎

Das gilt für jede Primzahlpotenz `q`. Für `q = p` prim folgt mit den Newton-Identitäten die Momentenform **(Lemma M)**: `Σ_{w∈W} G(w) = Σ_{p∈P} G(p)` in `F_p` für jedes Polynom `G` vom Grad `≤ p − 2`.

**Lemma D (Hyperebenen-Dichotomie).** Sei `W` eine `W`-Schicht mit Überschuss `δ`, `ξ ≠ 0` beliebig (nicht nur in `Z`), `d_a = |W ∩ {ξ·x = a}| − q`, `D₊ = Σ_a max(d_a, 0)`, `D₋ = Σ_a max(−d_a, 0)`. Ist `D₊ ≤ q − 2`, so ist `D₋ = 0`: keine Niveaumenge hat weniger als `q` Punkte. Für eine Funktion `f = 1_W − 1_P` mit Korrekturmultiset `P` gilt ebenso: jede Richtung `ξ` ist ausgeglichen (`f(ξ^⊥ + a) = q` für alle `a`), oder `Σ_a |f(ξ^⊥+a) − q| ≥ 2(q − 1)`.

*Beweis.* Wegen `Σ d_a = δ ≥ 0` gibt es ein Niveau `a₀` mit `d_{a₀} ≥ 0`; verschiebe `W` so, dass `a₀ = 0` wird (eine verschobene `W`-Schicht ist wieder eine, mit gleichem `δ`). Wegen `∏_{a≠0}(1 − az) = 1 − z^{q−1}` ist `∏_W(1 − (ξ·w)z) = (1 − z^{q(q−1)}) · D(z)` mit `D(z) = ∏_{a≠0}(1 − az)^{d_a} = A(z)/B(z)`, `A = ∏_{d_a>0}(1−az)^{d_a}`, `B = ∏_{d_a<0}(1−az)^{−d_a}` (nur `a ≠ 0`). Nach Lemma R ist `D ≡ E (mod z^{q−1})` mit `E = Σ_{j≤δ} (−1)^j e_j z^j`, `deg E ≤ δ`. Also `A ≡ E·B (mod z^{q−1})` mit `deg A ≤ D₊ ≤ q − 2` und `deg(EB) ≤ δ + D₋ = D₊ ≤ q − 2`; daher `A = EB` als Polynome. `A` und `B` haben verschiedene Nullstellen, also ist `B = 1`. Für `f` dasselbe mit `Σ d_a = 0` und `E = 1`. ∎

Für eine Ebene `T = a + L` sind genau die `q + 1` Richtungen `ξ ∈ L^⊥` unausgeglichen, mit `D₊ = q² − q`. Lemma D sagt: jede unausgeglichene Richtung ist schon stark unausgeglichen. Daraus folgt eine erste Lücke:

**Satz G (Lücke über Hyperebenen).** Sei `T = a + L` eine affine Transversal-Ebene und `W` eine `W`-Schicht mit `|W ∖ T| ≤ q − 2`. Dann ist `T ⊆ W`.

*Beweis.* Setze `R = T ∖ W`, `E = W ∖ T`. Für `ξ ∉ L^⊥` trifft `T` jede Niveaumenge in `q` Punkten, also `d_a = |E ∩ H_a| − |R ∩ H_a|` und `D₊ ≤ |E| ≤ q − 2`. Nach Lemma D ist `|R ∩ H_a| ≤ |E ∩ H_a|` für jede solche Hyperebene. Wäre `r ∈ R`, so enthielte jede der `q³ + q²` Hyperebenen durch `r`, die `T` nicht enthalten, einen Punkt von `E`. Jeder Punkt `e ≠ r` liegt auf `q² + q + 1` Hyperebenen durch `r`; also `|E|(q² + q + 1) ≥ q³ + q²` und `|E| ≥ q`. Widerspruch. ∎

## 3. Schattenzählung: nah oder fern

Die folgenden Aussagen sind rein kombinatorisch und gelten für jede Transversale `T`, nicht nur für Ebenen.

**Lemma A (ein Achsenschatten).** Ist `T` eine Transversale und `e ∉ T`, so gibt es höchstens ein `r ∈ T` mit `wt(e − r) = 1`. Folglich hat `Sh(e)` mindestens `1 + C(q−1, 2)` verschiedene Punkte.

*Beweis.* Aus `e − r = λv_t`, `e − r′ = μv_{t′}` folgt `r − r′ ∈ U_{tt′}` (bzw. `∈ ⟨v_t⟩` für `t = t′`); `r, r′` liegen in derselben Nebenklasse, also `r = r′`. Zwei Richtungen `st ≠ s′t′` haben genau dann denselben Schatten `r`, wenn `e − r ∈ U_st ∩ U_{s′t′}`, also `wt(e − r) = 1`. Der Achsenschatten deckt `q − 1` Richtungen, jeder andere Schatten eine. ∎

**Satz S (Schattenzählung).** Sei `W` eine `W`-Schicht mit Überschuss `δ`, `T` eine Transversale, `R = T ∖ W`, `ρ = |R|`, `E = W ∖ T` (also `|E| = ρ + δ`). Ist `ρ ≥ 1`, so gilt
- (S1) `(ρ + δ)(ρ + q − 2) ≥ ρ·C(q,2)`,
- (S2) `g(q − (ρ+δ)/ρ) ≤ ρ + δ` mit `g(x) = x(x−1)/2`, sofern `(ρ+δ)/ρ ≤ q − ½`.

Insbesondere: **`T ⊆ W` oder `ρ ≥ (q−1−δ)(q−2−δ)/2 − δ`** (für `δ ≤ q − 2`).

*Beweis.* Für `r ∈ R` und jedes Paar `st` enthält die Nebenklasse `r + U_st` einen Punkt von `W`, aber keinen von `T ∩ W` (ihr einziger `T`-Punkt ist `r`); also einen Punkt `e ∈ E` mit `sh_st(e) = r`. Zählen der Paare `(e, st)` mit `sh_st(e) ∈ R` gibt `Σ_e #{st : sh_st(e) ∈ R} ≥ ρ·C(q,2)`. (S1): Nach Lemma A ist `#{st : sh_st(e) ∈ R} ≤ (q − 1) + (ρ − 1)`. (S2): Sei `a_r` die Zahl der Achsen `t`, auf denen `r + ⟨v_t⟩` einen Punkt von `E` trägt. Nach Lemma A ist jedes `e` Achsenpunkt für höchstens ein `r`, also `Σ_r a_r ≤ |E|`. Für ein Paar `st` mit `s, t` nicht unter diesen Achsen ist der Punkt `e ∈ E ∩ (r + U_st)` vom Gewicht genau 2 relativ zu `r`, und verschiedene Paare geben verschiedene `e`. Also `Σ_r C(q − a_r, 2) ≤ #{(e, r) ∈ E × R : wt(e − r) = 2} ≤ |E|·ρ`. Jensen (für `g` konvex, fallend auf `x ≥ ½`) mit `ā ≤ (ρ+δ)/ρ` gibt (S2). Die geschlossene Form folgt aus (S2) mit `(ρ+δ)/ρ ≤ 1 + δ`. ∎

Zahlen (`schranken.py`, kleinstes `ρ ≥ 1`, das (S1) und (S2) erfüllt):

| `q` | `ρ*(q,δ)`, `δ = 1 … 6` | geschlossene Form, `δ = 1, 2, 3` | Satz V: `(q²+3q−4)/2` | `q²` |
|---|---|---|---|---|
| 5 | 6, 1, 1, 1, 1, 1 | 2, 0, 0 | 18 | 25 |
| 7 | 15, 14, 1, 1, 1, 1 | 9, 4, 0 | 33 | 49 |
| 8 | 21, 20, 18, 1, 1, 1 | 14, 8, 3 | 42 | 64 |
| 9 | 28, 27, 26, 24, 1, 1 | 20, 13, 7 | 52 | 81 |
| 11 | 45, 44, 43, 42, 40, 1 | 35, 26, 18 | 75 | 121 |
| 13 | 66, 65, 64, 63, 62, 60 | 54, 43, 33 | 102 | 169 |
| 17 | 120, 119, 118, 117, 116, 115 | 104, 89, 75 | 168 | 289 |
| 31 | 435, 434, 433, 432, 431, 430 | 405, 376, 348 | 525 | 961 |
| 101 | 4950, 4949, 4948, 4947, 4946, 4945 | 4850, 4751, 4653 | 5250 | 10201 |

Für festes `δ` ist die Schranke `ρ ≥ q²/2 − (δ + 3/2)q + O(δ²)`.

**Lemma E (Eindeutigkeit des Korrekturmultisets).** Haben zwei Multisets `P ≠ P′` mit `|P| = |P′| = δ` dieselben Projektionen auf alle `F_q⁴/U_st`, so ist `δ ≥ q − 1`. Für `δ ≤ q − 2` ist ein Korrekturmultiset also eindeutig.

*Beweis.* Sei `x` im Träger von `(P − P′)⁺`. Jede Nebenklasse `x + U_st` hat `(P − P′)`-Summe 0, enthält also einen Punkt von `P′`, der nicht `x` ist. Liegen solche Punkte auf `a` verschiedenen Achsen durch `x`, decken sie `C(q,2) − C(q−a, 2)` Paare; jedes übrige Paar braucht einen eigenen Punkt vom Gewicht 2. Also `δ ≥ a + C(q−a, 2) ≥ q − 1`. ∎

**Korollar N (nah oder fern).** Sei `δ ≤ q − 2` und `ρ*(q, δ) ≥ 1` die Schranke aus Satz S. Für jede `W`-Schicht gilt genau eins:
- *nah:* `W = T ⊔ E` mit einer Transversale `T` und `|E| = δ`. Dann ist `E` das (eindeutige) Korrekturmultiset, `E ⊆ W`, und `M_W ≤ τ_W ≤ δ` (jede Konfliktkante hat einen Endpunkt in `E`).
- *fern:* `|T ∩ W| ≤ q² − ρ*(q, δ)` für **jede** Transversale `T`, für festes `δ` also `|T ∩ W| ≤ q²/2 + (δ + 3/2)q`.

Insbesondere ist **jedes reine Phantom mit `δ ≤ q − 2` fern** (Lemma E: wäre `W` nah, so wäre `P = E ⊆ W`). (PH₄) ist damit ein Spezialfall der Frage, ob ferne Schichten existieren.

**Lemma P (Abschälen).** Hat `W` ein Korrekturmultiset `P` und ist `p ∈ P ∩ W`, so ist `W ∖ {p}` eine `W`-Schicht mit Überschuss `δ − 1` und Korrekturmultiset `P − p` (eine Kopie von `p` entfernt). Wiederholt man das, endet man bei einer Transversale (`P ⊆ W` als Menge, `W` nah) oder bei einem **reinen** Phantom mit Überschuss `δ′ ≤ δ` und `P′ ⊆ P`. Insbesondere: Gibt es bei festem `q` keine reinen Phantome mit Überschuss `≤ δ`, so ist jede `W`-Schicht mit Korrekturmultiset und Überschuss `≤ δ` nah.

*Beweis.* `|(W ∖ {p}) ∩ K| = 1 + |P ∩ K| − [p ∈ K] = 1 + |(P − p) ∩ K| ≥ 1`. ∎

**Satz E1 (`δ = 1`).** Jede `W`-Schicht mit `δ = 1` hat das Korrekturmultiset `P = {p}`, `p = Σ_{w∈W} w`. Also ist sie genau dann nah, wenn `p ∈ W`, und (F₄) für `δ = 1` ist gleichwertig mit (PH₄) für `δ = 1`: Nach Translation ist das **eine** SAT-Instanz je `q` (`P = {0}`).

*Beweis.* Für `ξ ⊥ U_st` hat die Niveaumenge `a` genau `q + E(a)` Punkte, `E` ist die Indikatorfunktion des Niveaus `a_st` der doppelt belegten Nebenklasse. Also `ξ·p = Σ_a a(q + E(a)) = a_st` (wegen `q = 0` in `F_q`). Da das für alle `ξ ∈ U_st^⊥` gilt, liegt `p` in der doppelt belegten Nebenklasse. ∎

Für `δ = 2` (und `q ≥ 4`) gilt entsprechend: Nach Lemma R ist `∏_W(1 − (ξ·w)z) ≡ 1 − e₁(ξ)z + e₂(ξ)z² (mod z^{q−1})` mit `e₁(ξ) = ξ·Σ_W w` und einer quadratischen Form `e₂`. `W` hat genau dann ein Korrekturmultiset `{x, y}`, wenn `e₂(ξ) = (ξ·x)(ξ·y)` und `x + y = Σ_W w` (für `ξ ⊥ U_st` sind dann `ξ·x, ξ·y` die Niveaus der überbelegten Nebenklassen, und weil `U_st^⊥` keine Vereinigung zweier echter Unterräume ist, liegen `x, y` in diesen Nebenklassen). Auf jeder Ebene `U_st^⊥` zerfällt `e₂` so; ein Beweis, dass es dann global zerfällt, fehlt, und bei `q = 4` gibt es Schichten ohne Korrekturmultiset (§8.3).

**Satz V (lokale Vervollständigung).** Sei `I` eine partielle Transversale und `T` eine Transversale mit `I ⊄ T`. Dann ist `|T ∖ I| ≥ 1 + C(q−1, 2)`, also `|I ∩ T| ≤ (q² + 3q − 4)/2`.

*Beweis.* Für `e ∈ I ∖ T` liegt kein Schatten `sh_st(e)` in `I` (sonst lägen `e` und der Schatten in derselben Nebenklasse). Also `Sh(e) ⊆ T ∖ I`, und nach Lemma A hat `Sh(e)` mindestens `1 + C(q−1, 2)` Punkte. ∎

## 4. Was das für (St₄) heißt

**Satz N (Reduktion).** Sei `δ` fest.
1. *(F₄) ⇒ (St₄) und (PH₄).* Gilt für große `q` „jede `W`-Schicht mit Überschuss `δ` ist nah“ — die Vermutung **(F₄)** —, so ist `M_W ≤ τ_W ≤ δ` (also weit mehr als `o(q²)`), und jedes Korrekturmultiset liegt in `W`.
2. *Ferne Schichten ohne große ferne partielle Transversalen verletzen (St₄).* Ist `W` fern und liegt eine größte partielle Transversale `I ⊆ W` in einer Transversale `T`, so ist `α_W ≤ |T ∩ W| ≤ q² − ρ*`, also `τ_W ≥ ρ* + δ` und `M_W ≥ (ρ* + δ)/2 ≥ q²/4 − O(δq)`.
3. *Unter (V_ε) sind (St₄) und (F₄) gleichwertig.* **(V_ε)**: für große `q` liegt jede partielle Transversale mit mindestens `(1 − ε)q²` Punkten in einer Transversale (`0 < ε < ½`). Dann hat eine ferne Schicht `α_W ≤ max((1−ε)q², q² − ρ*)`, also `M_W ≥ min(εq², ρ*)/2`, und (St₄) scheitert.

*Beweis.* (1) ist Korollar N. (2): `I ⊆ T ∩ W` und Korollar N. (3): Ist `α_W ≥ (1 − ε)q²`, so liegt eine größte partielle Transversale nach (V_ε) in einer Transversale, und (2) greift; sonst ist `τ_W ≥ εq²`. ∎

Für (St₄) gibt es also **keine Mitte**, sofern (V_ε) gilt: Entweder ist `M_W ≤ δ`, oder `M_W` ist von der Ordnung `q²`. Die offene Stelle ist nicht mehr „wie groß ist `M_W`“, sondern **„gibt es ferne `W`-Schichten mit festem `δ`?“** (und, für die Gleichwertigkeit, (V_ε)). Ohne (V_ε) bleibt eine dritte Möglichkeit: ferne Schichten, die eine ferne partielle Transversale fast voller Größe enthalten. Satz V sagt über diese nur, dass sie jede Transversale in höchstens `(q² + 3q − 4)/2` Punkten treffen.

Zur Einordnung: Bei `q = 5` liegt die Schwelle von Satz S unter allen gefundenen Strukturen. Die nicht löschbaren Funde `δ = 3, 4` (Vorgängerbericht) sind fern im Sinn „keine Transversale enthalten“, aber `δ ≥ q − 2`; dort sagt Satz S nichts (`ρ* = 1`), und sie haben `|T ∖ W| = 2` bzw. `1` für die beste Ebene `T`. Die Funde zeigen also nur, dass die Schwelle `δ ≈ q − O(√q)` in Satz S nicht weit von der Wahrheit liegt (siehe auch §5 „Achsenstern“).

## 5. Starrheit der Transversalen und Beispiele am Rand

**Beobachtung T (Starrheit, gerechnet).** Für `q = 5, 7, 8` ist jede Transversale eine affine Ebene `a + L` mit `L ∩ U_st = 0` für alle `st`. Für `q = 4` gibt es 432 Transversalen durch 0, davon 54 linear und alle additiv (`F_2`-Unterräume); bei `q = 9` gibt es Transversalen, die nicht einmal additiv sind (unter den 407 Transversalen durch 0, die die Aufzählung in 2400 s fand, sind 67 linear und 54 nicht additiv; Zeuge `witness/transversale_nichtadditiv_q9.txt`, größter Schnitt mit einer affinen Ebene 45 von 81). Bei `q = 11` sind alle 19 in 2400 s gefundenen Transversalen linear (unvollständig). Aufzählung: SAT mit Sperrklauseln bis UNSAT (`transversalen.py`), lineare Ebenen direkt (`ebenen.py`: 54, 66, 71, 66, 78, 122 für `q = 4, 5, 7, 8, 9, 11`).

Starrheit ist also höchstens für Primzahlen `q` zu erwarten (und für `q = 8`); ein Beweis fehlt. Lemma D allein reicht nicht: es lässt unausgeglichene Richtungen mit kleiner Abweichung zu (Muster `d_a = 1` für `a ≠ 0`, `d_0 = −(q−1)` erfüllt die Rédei-Bedingung, denn `∏_{a≠0}(1 − az) ≡ 1`), und die Parseval-Bilanz der unausgeglichenen Richtungen schließt dann nicht. Ebenso reicht die Momentenform (Lemma M) nicht: sie sagt nur `1_T ∈ RM_p(3(p−1), 4)`, und dort ist das Minimalgewicht `p`, nicht `p²`. Die Starrheit wird im Folgenden nur dort benutzt, wo sie ausdrücklich genannt ist; Satz S und Satz V gelten für alle Transversalen.

**Achsenstern (Beispiel, C).** Für eine Transversale `T`, `r ∈ T`, eine Menge `A` von Achsen und `λ_t ≠ 0` sei `W = (T ∖ {r}) ∪ {r + λ_t v_t : t ∈ A}`. Die Nebenklasse `r + U_st` enthält `r + λ_s v_s` oder `r + λ_t v_t`, sobald `s ∈ A` oder `t ∈ A`; alle anderen Nebenklassen enthalten ihren `T`-Punkt. Also ist `W` für `|A| ≥ q − 1` eine `W`-Schicht, mit `δ = q − 1` (`|A| = q`) bzw. `δ = q − 2` (`|A| = q − 1`). Die neuen Punkte bilden eine Clique in `G_W`, also `M_W ≤ τ_W ≤ |A|`. `W` ist **fern**: Enthielte `W` eine Transversale `T′ ≠ T`, so wäre `|T ∖ T′| = |T′ ∖ T| ≤ |W ∖ T| ≤ q`, nach Satz V (mit `I = T′`) aber `|T ∖ T′| ≥ 1 + C(q−1, 2) > q` für `q ≥ 5`; und `T ⊄ W`. Ferne Schichten gibt es also für **jedes** `q ≥ 5` ab `δ = q − 2`, mit `M_W = δ + 1` (`achsenstern.py`, geprüft bei `q = 5, 7`). Der Fund `δ = 4` bei `q = 5` aus dem Vorgängerbericht hat dieselbe Gestalt (`ρ = 1`, `|E| = q`, `M_W = 5`). Für `ρ = 1` ist `δ ≥ q − 2` auch notwendig: Der fehlende Punkt `r` braucht in allen `C(q,2)` Nebenklassen `r + U_st` einen Punkt von `E`, also `|E| ≥ min_a (a + C(q − a, 2)) = q − 1` (Rechnung wie in Lemma E). Satz S ist an dieser Stelle schwächer (Tabelle in §3: bei `q = 7` lässt er `ρ = 1` schon ab `δ = 3` zu). Die Vermutung (F₄) ist also nur für `δ ≤ q − 3` sinnvoll; für festes `δ` und große `q` ist das keine Einschränkung.

**Ferne partielle Transversalen bei `q = 5`.** Die größte partielle Transversale, die in keiner Ebene liegt, hat bei `q = 5` genau **21** Punkte (CP-SAT, OPTIMAL; `partiell.py`, Zeuge `witness/I_q5_fern21.txt`); sie trifft jede Ebene in höchstens 9 Punkten (Satz V erlaubt 18). Bei `q = 7` fand CP-SAT in 600 s eine ferne partielle Transversale mit 34 Punkten (nicht als optimal nachgewiesen, Schranke 49), davon 33 in einer Ebene (`witness/I_q7_fern.txt`): Satz V ist auch bei `q = 7` scharf. Die Größe passt zur Konstruktion `I = (T ∖ Sh(e)) ∪ {e}` mit einem `e`, das einen Achsenschatten hat: `|Sh(e)| = 1 + C(q−1, 2)`, also `|I ∩ T| = (q² + 3q − 4)/2`. Für (V_ε) heißt das: Bei kleinen `q` gibt es ferne partielle Transversalen mit `q² − O(q)` Punkten. Ob das für große `q` so bleibt, ist offen; davon hängt ab, ob Satz N (3) die volle Gleichwertigkeit liefert.

## 6. Frage (b): Warum sollten reine Zentren selten sein?

1. **Was die Polynommethode sieht.** Lemma R ist der Kombinatorische Nullstellensatz in Rédei-Form: Die Koeffizienten von `∏_W(1 − (ξ·w)z)` sind Polynome kleinen Grades, die auf `Z` verschwinden, und `Z` ist eine Vereinigung von `C(q,2)` Ebenen, die keine Fläche vom Grad `≤ q − 2` enthält. Die Methode liefert Lemma D und Satz G und gilt für jede Primzahlpotenz. Sie sieht die Reinheit aber **nicht**: In den Richtungen `ξ ∈ Z` sehen `W = T ⊔ P` und ein reines Phantom mit demselben `P` gleich aus (`∏_W(1−(ξ·w)z) ≡ ∏_P(1 − (ξ·p)z)` in beiden Fällen). Die Reinheit steckt nur in den Richtungen außerhalb `Z`, über die die Schichteigenschaft direkt nichts sagt.
2. **Lemma M als Hebel (geschlossen).** Für `q = p` prim gibt Lemma M `Σ_W G = Σ_P G` für `deg G ≤ p − 2`, also `1_W − 1_P ∈ RM_p(3(p−1), 4)`. Ein reines Phantom wäre ausgeschlossen, wenn es ein `G` vom Grad `≤ p − 2` gäbe, das auf `W ∪ (P ∖ {p₁})` verschwindet und in `p₁` nicht. Das scheitert, sobald `p₁` im Grad-`(p−2)`-Abschluss von `W` liegt, und darüber sagt die Schichteigenschaft nichts. Die Abdeckung von `W` durch `p − 2` Hyperebenen geht nicht, weil `Z`-Hyperebenen nur `q` Punkte von `W` tragen. Der Raum der Funktionen, die über alle `U_st`-Nebenklassen summieren, hat Dimension `≈ q⁴/6` und enthält `RM_p(D, 4)` nur bis etwa `D ≈ p`; die Hoffnung `1_W − 1_P ∈ RM_p(2(p−1), 4)` (Minimalgewicht `p²`, dann wären Zentren durch Zweitgewichte ausgeschlossen) ist schon aus Dimensionsgründen falsch (`q = 5`: 240 < 270).
3. **Lemma T als Hebel (geschlossen).** Die naheliegende Verschärfung der Achsenzählung zählt für ein reines Zentrum `p` die Punkte von `W` in den `C(q,3)` Hyperebenen `p + ⟨v_s, v_t, v_r⟩` (jede trägt `q + 1 + c_str` Punkte) und schätzt die Inzidenzen mit `T(u) ≤ q(q−1)/6` ab. Das geht nicht auf: In `p + ⟨v_s, v_t, v_r⟩` liegen außer Gewicht-3-Punkten auch Gewicht-2-Punkte aus Ebenen `U_ab` mit `{a, b} ∩ {s, t, r} = ∅` (es ist `dim(U_ab ∩ ⟨v_s, v_t, v_r⟩) = 1`, fünf Kurvenpunkte sind abhängig), und für diese gilt dieselbe Schranke `q(q−1)/6`. Die Bilanz lautet dann `A·(4q − 6)/q ≤ 7q − 10 + δ` für die Achsenzahl `A ≤ q`, also keine Aussage. Mit Lemma T allein lässt sich die Struktur „alles in `B`“ für `δ ≥ 4` nicht ausschließen; das bestätigt den Vorgängerbericht.
4. **Was stattdessen trägt.** Reinheit plus Eindeutigkeit (Lemma E) heißt: keine Transversale in `W` (Korollar N). Die Frage „sind reine Zentren selten?“ wird damit zu „sind ferne Schichten selten?“, und die erste brauchbare Aussage dazu ist rein kombinatorisch (Satz S): Ein reines Phantom verfehlt von **jeder** Transversale mindestens `ρ*` Punkte, für festes `δ` also rund die Hälfte. Mit der Starrheit (Beobachtung T) heißt das bei Primzahlen: Ein reines Phantom ist von jeder affinen Transversal-Ebene halb disjunkt. Ein Widerspruch daraus fehlt.

## 7. Frage (c): Hängt (St) an den Lifts?

1. **Höhere Koränge treffen das Fenster.** Für `r ≥ 4`, Spalten auf der Normkurve in `F_q^r` und `W ⊆ F_q^r` gilt Satz L des Vorgängerberichts wörtlich (`geom.py`): `S = Λ_r⁻¹(W)` ist genau dann eine Schicht, wenn `W` alle `U_st`-Nebenklassen trifft, mit `c = δ_r q^{q−r}` und `q^{q−r}M_{W} ≤ M(S) ≤ 2q^{q−r}M_W`. Das Fenster `c ≍ Q/q²` heißt `δ_r ≍ q^{r−4}`. Für `r = 5` und `δ₅ = μq` mit `q ∤ δ₅` ist `S` kein Korang-4-Lift (ein Korang-4-Lift ist ein Korang-5-Lift mit `δ₅ = qδ₄`), trifft aber das Fenster. Antwort auf (c): **Ja, es gibt Schichten im Fenster, die keine Korang-4-Lifts sind**, nämlich Korang-5-Lifts mit `δ₅ = μq`, `q ∤ δ₅`; für `r = q` ist jede Schicht ein Lift (`Λ = id`). (St) ist die Spitze der Kette (St₄) ⇐ (St₅) ⇐ … ⇐ (St_q) = (St), wobei (St_r): `M_W = o(q²δ_r)` für `δ_r ≍ q^{r−4}`.
2. **Was von §§2–4 mitgeht.** Lemma A, Satz S und Satz V gelten in jedem Korang wörtlich (der Beweis benutzt nur, dass je zwei Kurvenvektoren unabhängig sind und Transversalen jede Nebenklasse einmal treffen). Aber die Lücke `ρ* ≈ q²/2` ist nur in Korang 4 ein fester Bruchteil von `|T| = q^{r−2}`, und für `δ₅ = μq` lautet die geschlossene Form `ρ ≥ (1−μ)²q²/2 − O(q)`, ein Anteil `≈ 1/q` von `|T| = q³`. Die nah/fern-Dichotomie ist in Korang 5 also schwach. Lemma R gilt nur für `δ_r ≤ q − 3`, also nicht im Korang-5-Fenster.
3. **Ob Korang 5 gefährlicher ist**, bleibt offen. In Korang 5 heißt eine Verletzung `M_{W₅} ≍ q³ ≍ |W₅|`: fast alle Punkte gepaart, bei einem Überschuss von nur `μq` je Richtung. Rechnung: Phantom-SAT bei `q = 5`, `r = 5` (3125 Punkte, 1250 Kardinalitätsbedingungen), `δ₅ = 2`, `P` zufällig: nach über 10 min CPU abgebrochen, offen. Mit den hier benutzten Lösern ist Korang 5 schon bei `q = 5` nicht in Minuten entscheidbar.

## 8. Rechnungen

Werkzeuge: Python 3.13, OR-Tools 9.15 (CP-SAT), python-sat 1.9 (CaDiCaL 1.9.5, `cadical195`), networkx 3.7. 4 Kerne. Jeder Zeuge wird ohne Löser nachgeprüft (Schichteigenschaft durch Abzählen, `M_W` mit networkx). Zeitgrenzen nur von außen (`timeout`): CaDiCaL 1.9.5 in python-sat ignoriert `interrupt()`. Protokoll: [`suchlog.txt`](../../scripts/fernziel/lemma_z_st4/suchlog.txt), Rohausgaben in `logs/`.

**8.1 Reine `W`-Phantome (`phantom.py`, SAT).** Gesucht: `W` mit `|W ∩ K| = 1 + |P ∩ K|` für jede Nebenklasse und `W ∩ P = ∅`. Bei `δ = 1` ist `P = {0}` nach Translation (Satz E1), eine Instanz je `q`. Bei `δ = 2` ist `P = {0, u}` nach Translation, und `u` läuft über `0` (Multiset `{0, 0}`) und die Bahnen der Gruppe `G₀` (Substitutionen `t ↦ at + b`, Skalare, Frobenius; `sym.py`) auf `F_q⁴ ∖ {0}`: `q = 4`: 11 Bahnen, zusammen 12 Fälle; `q = 5`: 4 Bahnen in `B₂` (Größen 40, 20, 40, 80) und 9 außerhalb (4, 20, 20, 40, 40, 80, 80, 80, 80), zusammen 14 Fälle; `q = 8`: 3 Bahnen in `B₂` und 8 außerhalb, zusammen 12 Fälle.

| `q` | `δ` | `P` | Ergebnis | Zeit |
|---|---|---|---|---|
| 4 | 1 | `{0}` (vollständig, Satz E1) | UNSAT | 1 s |
| 4 | 2 | alle 12 Fälle (vollständig) | **8 reine Phantome** (`u` = 1, 4, 16, 22, 65, 66, 68, 70; `M_W` = 6, 4, 5, 6, 5, 6, 6, 5), 4 UNSAT (`u` = 0, 20, 64, 69) | je ≤ 1 s |
| 5 | 1 | `{0}` (vollständig, Satz E1) | UNSAT | 2 s |
| 5 | 2 | alle 14 Fälle (vollständig) | UNSAT | je 3–6 s |
| 5 | 3 | `zufall:3:1` mit mehreren Kodierungen/Lösern | UNSAT | 4–8 s |
| 5 | 5 | `P` = affine Gerade, alle 9 Richtungsbahnen | UNSAT | je 6–11 s |
| 7 | 1 | `{0}` (vollständig, Satz E1) | UNSAT | 739 s |
| 8 | 1 | `{0}` (vollständig, Satz E1) | offen | 3000 s |
| 9 | 1 | `{0}` (vollständig, Satz E1) | offen | 3000 s |
| 8 | 2 | die übrigen 11 Fälle (`u` = 0, 1, 8, 64, 72, 73, 512, 513, 520, 521, 523) | offen | je 400 s |
| 8 | 2 | `bahn:7` = `{0, 522}` (generische Bahn, 1176 Punkte) | offen | 1 h Wand, 2430 s CPU |
| 9 | 2 | `bahn:9` = `{0, 757}` (generische Bahn, 1152 Punkte) | offen | 1 h Wand, 2418 s CPU |
| 8 | 3 | `zufall:3:1` = `{0, 1100, 1719}` | offen | 1 h Wand, 2416 s CPU |
| 9 | 3 | `zufall:3:1` = `{0, 1100, 4662}` | offen | 1 h Wand, 2438 s CPU |
| 8, 9 | 4 | — | nicht gestartet (Budget) | — |

Die Phantome bei `q = 4` sind fern (keine der 432 Transversalen durch 0 und ihrer Translate liegt in `W`, größter Schnitt 12 bzw. 14 von 16; `zeugen_check.py`). Mit Lemma P folgt aus den UNSAT-Zeilen: Bei `q = 5` ist jede `W`-Schicht mit `δ ≤ 2` und Korrekturmultiset nah, bei `q = 4, 5, 7` jede mit `δ = 1`. Dazu aus dem Vorgängerbericht: `q = 7`, `δ = 2, 3, 4` je ein `P` UNSAT (1146–2162 s). Antwort auf (a): Bei `q = 8, 9` reicht eine Stunde mit CaDiCaL nicht; die Instanzen haben `q⁴` Variablen und `C(q,2)·q²` Kardinalitätsbedingungen (`q = 9`: 6561 Variablen, 2916 Bedingungen).

**8.2 `M_W` bei `q = 7` (`w_cpsat.py`, CP-SAT, 1 Kern, 400 s je `δ`).** Ohne Startwert findet CP-SAT bei `q = 7` in 400 s keine zulässige Schicht (`δ = 1`: UNKNOWN, Schranke 1972). Mit einer nahen Startschicht (`nah_start.py`: Ebene + `δ` Zufallspunkte, `M_W = δ`):

| `δ` | Ergebnis | obere Schranke | Bemerkung |
|---|---|---|---|
| 1 | `M_W = 1` (Startwert) | 694 | exakt `M_W = 1` nach Satz E1 + 8.1 |
| 2 | `M_W = 2` (Startwert) | 42 = `C(q,2)δ` | keine Verbesserung |
| 3–5 | nicht gerechnet | — | abgebrochen zugunsten von 8.1 |

Das Modell (2401 Belegungsvariablen, 21 Richtungen mit je 49 Nebenklassen, Matching-Variablen) ist für CP-SAT bei `q = 7` zu groß. Antwort auf (a), zweiter Teil: Ob `M_W` bei festem `δ` mit `q` wächst, lässt sich so nicht entscheiden; bei `δ = 1` wächst es nicht (`M_W = 1` für `q = 4, 5, 7`, vollständig).

**8.3 Ferne Schichten (`fern.py`, SAT).** Gesucht: `W`-Schicht mit `|W| = q² + δ`, `0 ∈ W`, die keine Transversale enthält (je Translat jeder Transversale durch 0 eine Klausel „nicht alle Punkte“).

| `q` | `δ` | Transversalen-Liste | Ergebnis | Zeit |
|---|---|---|---|---|
| 4 | 1 | alle 432 durch 0 | offen; durch 8.1 erledigt (keine ferne Schicht, Satz E1) | 300 s |
| 4 | 2 | alle 432 durch 0 | **ferne Schicht gefunden** (dazu die 8 Phantome aus 8.1), `M_W = τ_W = 3`, kein Korrekturmultiset; `witness/W_q4_d2_fern.txt` | 5 s |
| 5 | 1 | 66 Ebenen | offen; durch 8.1 erledigt (keine ferne Schicht, Satz E1) | 1500 s |
| 5 | 2 | 66 Ebenen | offen | 1500 s |

Der Fund bei `q = 4` liegt bei `δ = q − 2`, wo Satz S keine Lücke gibt (`ρ* = 1`), in Charakteristik 2 und neben 378 nichtlinearen Transversalen; er zeigt, dass ferne Schichten ohne Korrekturmultiset vorkommen, sagt aber über große `q` nichts.

**8.4 Transversalen (`transversalen.py`, `ebenen.py`).**

| `q` | lineare Transversalen (Ebenen durch 0) | alle Transversalen durch 0 | Zeit |
|---|---|---|---|
| 4 | 54 | 432 (vollständig), 378 nichtlinear, alle additiv | < 1 s |
| 5 | 66 | 66 (vollständig) | < 1 s |
| 7 | 71 | 71 (vollständig) | 28 s |
| 8 | 66 | 66 (vollständig) | 1114 s |
| 9 | 78 | mindestens 407, davon 67 linear, 54 nicht additiv (Abbruch) | 2400 s |
| 11 | 122 | mindestens 19, alle linear (Abbruch) | 2400 s |

**8.5 Partielle Transversalen (`partiell.py`, `satzv_test.py`).** `q = 5`: größte partielle Transversale, die in keiner affinen Ebene liegt, hat 21 Punkte (CP-SAT OPTIMAL), Schnitt mit jeder Ebene `≤ 9`. `q = 7`: 34 Punkte in 600 s (nicht optimal nachgewiesen), Schnitt mit einer Ebene 33 = Schranke von Satz V. Satz V an Zufallsstichproben maximaler (gieriger) partieller Transversalen: `q = 5`, 200 Stichproben, Größen 11–25, größter Schnitt mit einer nicht umfassenden Ebene 18 = Schranke (scharf); `q = 7`, 30 Stichproben, Größen 15–49, größter Schnitt 24 ≤ 33.

**8.6 Zeugen des Vorgängers (`naehe.py`, `q = 5`).**

| Zeuge | `δ` | `M_W` | `τ_W` | `α_W` | max. Ebenenschnitt | Lemma R/D | unausgegl. Richtungen | kleinstes `ρ > 0` | Ebenen in `W` |
|---|---|---|---|---|---|---|---|---|---|
| `W_q5_d2` | 2 | 2 | 2 | 25 | 25 | ja/ja | 6 | 19 | 1 (nah) |
| `W_q5_d3` | 3 | 5 | 5 | 23 | 23 | ja/ja | 96 | 2 | 0 |
| `W_q5_d4` | 4 | 5 | 5 | 24 | 24 | ja/ja | 54 | 1 | 0 |

In allen drei Fällen ist `α_W` gleich dem größten Ebenenschnitt: Die größte partielle Transversale in `W` liegt in einer Ebene (die Situation von Satz N (2)). `W_q5_d3` und `W_q5_d4` haben `δ ≥ q − 2`, dort ist `ρ* = 1`.


## 9. Offen

1. **(F₄)**: Für festes `δ` und große `q` ist jede `W`-Schicht nah. Bewiesen für `δ = 1` bei `q = 4, 5, 7` (Satz E1 + SAT). Ein Beweis für alle `q` fehlt schon bei `δ = 1`; dort ist (F₄) gleichwertig mit (PH₄) für `P = {0}`.
2. **(V_ε)** oder eine Vervollständigungsaussage für partielle Transversalen mit `q² − o(q²)` Punkten. Bei `q = 5` gibt es ferne partielle Transversalen mit 21 von 25 Punkten.
3. **Starrheit** (Beobachtung T) für Primzahlen `q`: Ist jede Transversale eine affine Ebene? Gerechnet bei `q = 5, 7` (und `q = 8`); falsch bei `q = 4, 9`. Satz S und Satz V brauchen sie nicht.
4. **Korang 5**: Gilt eine Lücke wie Satz S mit dem richtigen Anteil `≍ q³`? Ohne sie sagt §3 in Korang 5 wenig.
5. Phantome `q = 8, 9`: brauchen mehr als 50 min CaDiCaL je Instanz, schon bei `δ = 1`; Symmetriebrechung (Stabilisator von `P` in `G₀`) ist nicht eingebaut.
6. **Kleine `q`, `δ = q − 2`**: Bei `q = 4` gibt es reine Phantome mit `M_W = 3δ`. Gibt es bei `q = 5`, `δ = 3` oder `q = 7`, `δ = 5` reine Phantome? (Der Vorgänger fand bei `q = 5`, `δ = 3` eine ferne Schicht mit `M_W = 5`.) Für (St₄) mit festem `δ` ist das unerheblich.

## 10. Reproduktion

`scripts/fernziel/lemma_z_st4/run_all.sh` prüft `SHA256SUMS`, führt die schnellen Kontrollen aus (Schranken, Ebenenzählung, vollständige Transversalen-Aufzählung `q = 4, 5, 7`, Phantome `q = 4, 5`, Zeugenprüfung ohne Löser, Lemma R/D/S an den Zeugen) und vergleicht mit `output.txt`. Laufzeit etwa 2 min auf einem Kern. Abhängigkeiten: Python 3, `ortools` (getestet 9.15), `python-sat` (getestet 1.9 mit CaDiCaL 1.9.5), `networkx` (getestet 3.7); `pip install ortools python-sat networkx`. Die Suchläufe aus 8.1 (`q ≥ 7`), 8.2, 8.3 und 8.4 (`q ≥ 8`) gehören nicht dazu; Aufrufe in `suchlog.txt`.
