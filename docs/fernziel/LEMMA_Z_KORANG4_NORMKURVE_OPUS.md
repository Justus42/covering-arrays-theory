Außerhalb der Stufen, ungeprüft, kein Status.

# Lemma Z, Korang 4, Normkurve bei p ≡ 1 mod 3: Hürde 1 (Konzentration)

29.12.2026 · Opus (Claude Code) · Lesestand `main @ e16916b` (nach Nachtrag 338–340) · Auftrag: Hürde 1 für die Normkurve `K = {(1,t,t²,t³)}`, `p ≡ 1 mod 3`, beweisen (erst δ = 0, dann kleines δ), daraus `τ_W = δ` mit R₄; Übertragbarkeit auf allgemeine nicht entartete `K`; Gegenrechnungen bei `p = 7, 13`. Rechnungen: [`scripts/fernziel/lemma_z_korang4_normkurve/`](../../scripts/fernziel/lemma_z_korang4_normkurve/). `RUN_LOG`, `THEOREMS`, `STATUS` nicht angefasst.

Gelesen: [Nachtrag 338](LEMMA_Z_KORANG4_OPUS.md) vollständig (§0, §1, §2.2–§2.5, §3, §4.3, §6 im Einzelnen); [THEOREMS](../THEOREMS.md) Nr. 418, 419, 422, 423.

---

## 0. Ergebnis zuerst

**Aufgabe 1 ist nicht gelungen.** Die Konzentration im Raum F_p⁴ selbst (Hürde 1) bleibt offen, auch bei δ = 0. Bewiesen ist alles, was **nach** der Konzentration kommt, und zwar schärfer als in Nachtrag 338. Dazu gehört eine genaue Umformulierung von Hürde 1.

| # | Aussage | Belegart | Geltungsbereich |
|---|---|---|---|
| 1 | **Satz A (sichere Geraden).** Die Geraden von `PG(3,p)`, die keine Sekante und keinen Kurvenpunkt treffen, sind genau: die Tangente in `P∞ = (0,0,0,1)`, die `(p²−p)/2` imaginären Sehnen und die `(p²−p)/2` imaginären Achsen (Schnitt der Schmiegebenen in konjugierten Punkten `θ, θ^p`). Insgesamt `p² − p + 1`. Jede Ebene mit höchstens einer Spalte enthält höchstens zwei davon. | Handbeweis (§2) für `p ≥ 17`; Rechnung F1 vollständig für `p = 13, 19, 31` | Normkurve, `p ≡ 1 mod 3`, `p ≥ 13` |
| 2 | Bei `p = 7` gibt es zusätzlich 28 sporadische sichere Geraden; Ebenen tragen dort bis zu 4. Bei `p ≡ 2 mod 3` treten reelle Achsen an die Stelle der imaginären (F1 bei `p = 11`: 66 + 55 + 1 = 122, wie in Nachtrag 338 E1 gezählt). | Rechnung F1 | `p = 7, 11` |
| 3 | **Satz B (A3-Stabilität).** Sei `Π` eine affine Hyperebene mit `\|K ∩ π∞\| ≤ 1`, `D = π∞ ∩ S`, und höchstens zwei sichere Geraden in `π∞`. Ist `W₀ ⊂ Π` eine A3-Schicht mit Überschuss `δ₀ ≤ √p/2`, `p ≥ 11`, so gilt: Ohne sichere Gerade gibt es kein solches `W₀`. Sonst enthält `W₀` eine ganze affine 2-Fläche `σ₀`, deren Ferngerade sicher ist, und `τ(W₀) = δ₀`. | Handbeweis (§3, Fourier-Energie + Lochzählung); Konstanten F2 exakt für `11 ≤ p ≤ 3000` | jedes `K` mit dieser Ebenenbedingung |
| 4 | **Korollar R₄\*.** Normkurve, `p ≡ 1 mod 3`, `p ≥ 13`, `δ ≤ √p/2`. Liegt eine W-Schicht bis auf höchstens `p − 2 − δ` Punkte in einer affinen Hyperebene, so ist `τ_W = δ`, und `W` enthält eine sichere 2-Fläche. Das gilt für **jede** Hyperebene und braucht weder Nr. 419 noch Bedingung R₄ (b). | Handbeweis aus 1, 3 und Satz E₄ (Nachtrag 338, Belegart C) | wie genannt |
| 5 | **Korollar δ = 0.** Eine exakte Schicht der Normkurve in einer affinen Hyperebene ist eine 2-Fläche `c + V` mit `P(V)` sicher. Ebenen mit irreduziblem kubischem `f_u` oder mit `f_u ∈ {(t−a)², (t−a)³}` tragen gar keine exakte Schicht. | Handbeweis (Spezialfall von 3); S1 bei `p = 5, 7` (CP-SAT) | `p ≡ 1 mod 3`, `p ≥ 13`; gerechnet `p = 5, 7` |
| 6 | **Lemma F (fast volle Fläche).** Fehlen einer sicheren 2-Fläche `σ₀` höchstens `p − 2 − δ` Punkte in `W`, so ist `σ₀ ⊂ W` und `τ_W = δ`. | Handbeweis (§4.2), elementar | Normkurve, jedes `p`, jedes `δ` |
| 7 | **Hürde 1, genau.** Für `p ≡ 1 mod 3`, `p ≥ 13`, `δ ≤ √p/2`: (i) Konzentration bis auf `p − 2 − δ` Punkte in einer Hyperebene ⇔ (ii) `W` enthält eine sichere 2-Fläche; beide ⇒ (iii) `τ_W = δ`. Bei δ = 0 ist Hürde 1 also (H1⁰): jede exakte Schicht ist eine 2-Fläche. Gleichwertig: jeder MDS-Code der Länge `p`, Größe `p^{p−2}`, Abstand 3, der mit `RS_{p−4}` verschiebungsinvariant ist, ist affin. | Handbeweis (§5.1) | wie genannt |
| 8 | Exakte Schichten der Normkurve sind 2-Flächen: `p = 5` und `p = 7` (alle) | laut CP-SAT (UNSAT): E2 aus Nachtrag 338 (in einer Hyperebene) + S1 (in einer Hyperebene ⇒ 2-Fläche) | `p = 5, 7` |
| 9 | 4D-Gegenrechnungen (W-Schicht ohne sichere 2-Fläche): siehe §7 | laut CP-SAT bzw. nicht entschieden | `p = 7`; `p = 13` nicht entschieden |
| 10 | Projektion von einer Spalte allein erzwingt keine Ebene: Mengen `Y ⊂ F_p³`, `\|Y\| = p²`, die jede Gerade in den `p − 1` Kegelschnittrichtungen genau einmal treffen, gibt es auch ohne Ebene (höchstens 15 bzw. 25 Punkte je Ebene) | Rechnung (CP-SAT-Zeuge, Status OPTIMAL) | `p = 5, 7` |
| 11 | Übertragbarkeit (Aufgabe 3): Satz B, R₄\* und Lemma F gelten wörtlich für jedes `K` unter der Ebenenbedingung (S2) bzw. mit der Überdeckungszahl `κ(K)`. Satz A ist kurvenspezifisch. Bei `p = 13` erfüllen zwei Zufallsmengen und `t⁴` (S2) (`r ≤ 1` bzw. `≤ 2`), Kegel+Punkt nicht (`r = 12, 24`). | Handbeweis (§6); Rechnung F3 | wie genannt |
| 12 | Konzentration im Raum selbst (Hürde 1), `p ≡ 2 mod 3` (Ebenen mit `p + 1` sicheren Geraden: Hürde 2), entartete `K` | **offen** | — |

**Was sich gegenüber Nachtrag 338 ändert.**
- Die Kette „Konzentration ⇒ τ_W = δ“ ist für die Normkurve bei `p ≡ 1 mod 3` jetzt **ohne Nr. 419** geschlossen, für jede Hyperebene (dort nur `x₀ = 0`) und mit expliziter Schwelle `δ ≤ √p/2`, `p ≥ 13` (dort `p ≥ p₀(δ)` aus Nr. 419).
- Hürde 1 ist auf eine Aussage im Raum reduziert: „W enthält bis auf `p − 2 − δ` Punkte eine sichere 2-Fläche“. Die sicheren 2-Flächen sind explizit bekannt (Satz A).
- Der Ansatz „Konzentration über A3-Fourier“ trägt im Raum nicht. Dort liegt der Fourier-Träger auf etwa 5/6 aller Formen statt auf höchstens zwei Geraden (§5.2).

---

## 1. Bezeichnungen

Wie Nachtrag 338 §1.1. Zusätzlich:

- Form `u = (u₀,…,u₃)` ↔ Polynom `f_u(t) = u₀ + u₁t + u₂t² + u₃t³`; `u(k_t) = f_u(t)`. Homogenisiert ist `f_u` eine binäre Kubik. Der fehlende Kurvenpunkt `P∞ = (0,0,0,1)` entspricht `t = ∞`, und `deg f_u < 3` heißt „Nullstelle in ∞“.
- `S` = Vereinigung aller Sekanten `k_ak_b` (enthält `K`). Ein Punkt oder eine Gerade heißt **sicher**, wenn er bzw. sie `S` meidet. Für eine Gerade `ℓ = P(V)` heißt das: `V ∩ U_L = 0` für jede Sekante `L`. Gleichwertig: Jedes Element des Formenbüschels `V^⊥` hat höchstens eine verschiedene Nullstelle in `F_p`.
- **Freie Ebene:** `f_u` hat höchstens eine verschiedene Nullstelle in `F_p`, also `\|K ∩ π_u\| ≤ 1`. Für eine nicht freie Form ist jede Niveaumenge einer W-Schicht `≥ p`-fach belegt. Bei δ = 0 ist sie genau `p`-fach belegt, und `Ŵ` verschwindet dort.
- **A3-Schicht** in `Π` (affine Hyperebene, Richtungsraum `H₀`, `π∞ = P(H₀)`): `W₀ ⊂ Π`, `\|W₀\| = p² + δ₀`, jede Gerade von `Π` mit Richtung in `D = π∞ ∩ S` trägt einen Punkt. Konflikte sind Paare auf einer `D`-Geraden. Nach E₄ (3) ist `W ∩ Π` eine A3-Schicht, wenn `W` bis auf `r ≤ p − 2 − δ` Punkte in `Π` liegt. Dabei ist `D_Π` aus E₄ gleich `π∞ ∩ S`, denn nach E₄ (2) liegt keine Sekante in `π∞`.
- **Sichere Geraden in π∞:** Geraden `m ⊂ π∞` mit `m ∩ D = ∅`. Das sind genau die sicheren Geraden von `PG(3,p)`, die in `π∞` liegen. `r(π∞)` = ihre Anzahl.

---

## 2. Satz A: die sicheren Geraden der Normkurve

**Satz A.** Sei `p ≡ 1 mod 3`, `p ≥ 17`. Die sicheren Geraden sind genau
1. die Tangente `T∞` in `P∞` (Büschel `{f : deg f ≤ 1}`);
2. die imaginären Sehnen: zu jedem irreduziblen quadratischen `q` die Gerade mit Büschel `{q·(αt + β)}`, `(p²−p)/2` Stück;
3. die imaginären Achsen: zu jedem Paar `{θ, θ^p} ⊂ F_{p²} ∖ F_p` die Gerade mit Büschel `⟨(t−θ)³, (t−θ^p)³⟩ ∩ F_p[t]`, `(p²−p)/2` Stück.

Jede freie Ebene `π_u` enthält höchstens zwei sichere Geraden, genauer:
- `deg f_u ≤ 1`: genau `T∞`;
- `f_u = q` oder `(t−a)q` mit `q` irreduzibel: genau die Sehne zu `q` und eine Achse;
- sonst, also `f_u` irreduzibel kubisch, `(t−a)²` oder `(t−a)³` (bis auf Skalar): keine.

*Beweis.* Eine sichere Gerade ist ein Büschel `B` binärer Kubiken, dessen Elemente höchstens eine verschiedene affine rationale Nullstelle haben. Wir unterscheiden nach dem Basisort von `B`.

(a) *Rationaler affiner Basispunkt `a`.* Dann ist `B = (t−a)·B′` mit einem Büschel `B′` vom Grad 2. Hat `B′` keinen Basispunkt, so ist `B′` eine Abbildung `ψ: P¹ → P¹` vom Grad 2. Sie hat mindestens `(p−1)/2` Fasern mit zwei verschiedenen rationalen Punkten. Höchstens zwei davon enthalten `a` oder `∞`, also hat ein Element von `B` zwei verschiedene affine Nullstellen (`p ≥ 7`). Hat `B′` einen Basispunkt `b`, so enthält `B` ein Element `(t−a)(t−b)(t−c)` oder `(t−a)²(t−c)` oder `(t−a)(t−c)` mit einem `c ≠ a` aus `F_p`. Also ist `B` nicht sicher.

(b) *Basispunkt `∞`.* Dann ist `B` ein Büschel vom Grad `≤ 2`. Ohne weiteren Basispunkt hat es wie in (a) mindestens zwei rein affine geteilte Fasern. Mit Basispunkt `∞` ist `B = {deg ≤ 1} = T∞`, sicher. Mit affinem Basispunkt gilt (a).

(c) *Basisort ein konjugiertes Paar `{ρ, ρ^p}`.* Dann ist `B = q·{αt + β}`, und jedes Element hat genau eine rationale Nullstelle in `P¹`. Das ist eine imaginäre Sehne, sicher.

(d) *Ohne Basispunkt.* `B` ist eine Abbildung `φ: P¹ → P¹` vom Grad 3, separabel wegen `p > 3`. Sei `C_φ ⊂ P¹ × P¹` die Kurve `(f₁(s)f₂(t) − f₁(t)f₂(s))/(s − t) = 0` vom Bigrad (2,2), also vom arithmetischen Geschlecht 1. Jeder rationale Punkt `(s,t)` mit `s ≠ t`, beide affin, gibt ein Element mit zwei verschiedenen affinen Nullstellen.

Die geometrische Monodromie von `φ` ist `S₃` oder `C₃`.

- *Fall `S₃`.* `S₃` ist zweifach transitiv, also ist `C_φ` absolut irreduzibel. Nach Aubry–Perret gilt `\|C_φ(F_p)\| ≥ p + 1 − 2√p`. Abzuziehen sind höchstens 4 Punkte auf der Diagonale (Schnittzahl `(2,2)·(1,1) = 4`) und höchstens `2 + 2` Punkte mit einer Koordinate `∞`. Es bleiben `≥ p − 7 − 2√p > 0` affine Punkte außerhalb der Diagonale, sobald `p ≥ 17`. Dann ist `B` nicht sicher.
- *Fall `C₃`.* `φ` ist eine zyklische Überlagerung vom Grad 3. Nach Riemann–Hurwitz ist sie in genau zwei Punkten `r₁, r₂` total verzweigt, und über `F̄_p` ist `φ ≅ x³`. Weil `φ` über `F_p` definiert ist, sind `r₁, r₂` beide rational oder konjugiert.
  - *Zerfallend* (`r₁, r₂` rational): Nach rationalem Koordinatenwechsel ist `φ = M(x³)`. Wegen `p ≡ 1 mod 3` hat jeder Wert aus `(F_p^*)³` drei rationale Urbilder, davon höchstens eines `∞`. Also ist `B` nicht sicher.
  - *Nicht zerfallend* (`r₂ = r₁^p`): Die Cayley-Abbildung `x ↦ (x − r₁)/(x − r₁^p)` bildet `P¹(F_p)` bijektiv auf die Normeins-Gruppe `T = {z : z^{p+1} = 1}` ab. Dort wird `φ` zu `z ↦ z³`, und das ist bijektiv wegen `3 ∤ p + 1`. Also hat jede rationale Faser genau einen rationalen Punkt, und `B` ist sicher. Das Büschel ist das von den Fasern über den Verzweigungswerten erzeugte `⟨(t−r₁)³, (t−r₁^p)³⟩`: die imaginäre Achse. Verschiedene Paare geben verschiedene Büschel (verschiedene Verzweigungspunkte).

*Ebenen.* `T∞ ⊂ π_u` ⇔ `deg f_u ≤ 1`. Die Sehne zu `q` liegt in `π_u` ⇔ `q \| f_u`. Eine Achse liegt in `π_u` ⇔ `div f_u` ist eine Faser der Achse. Jede rationale Faser einer Achse hat die Form `x + {ρ, ρ^p}` mit `x ∈ P¹(F_p)`: genau ein rationaler Punkt, und die Verzweigungspunkte sind nicht rational. Solche Divisoren gibt es `(p+1)(p²−p)/2`, Paare (Achse, Faser) ebenso viele. `PGL(2,p)` permutiert die Achsen und wirkt transitiv auf diese Divisoren: transitiv auf konjugierte Paare, und der nicht zerfallende Torus der Ordnung `p+1` wirkt regulär auf `P¹(F_p)`. Also liegt jeder solche Divisor auf genau einer Achse. ∎

**Rechnung F1** (vollständige Aufzählung aller Geraden): `p = 13`: 157 = 1 + 78 + 78, `max r = 2`. Ebenso `p = 19` (343) und `p = 31` (931), keine sporadischen Geraden. `p = 7`: 71 = 1 + 21 + 21 + **28 sporadische**, `max r = 4`. Das liegt unter der Weil-Schwelle; für `p = 13` deckt die Rechnung den Beweis ab. `p = 11` (`≡ 2 mod 3`): 1 + 55 imaginäre Sehnen + 66 reelle Achsen. Die Ebene `x₀ = 0` trägt dort 12 sichere Geraden, alle durch `P∞`. Das ist genau die Lage von Hürde 2.

---

## 3. Satz B: Stabilität im A3-Modell

**Satz B.** Sei `Π` eine affine Hyperebene, `π∞` ihre Fernebene mit `\|K ∩ π∞\| ≤ 1`, `D = π∞ ∩ S`, `d = \|D\|`, `r = r(π∞) ≤ 2`. Sei `W₀ ⊂ Π` eine A3-Schicht, `S₀ = \|W₀\| = p² + δ₀`. Setze

`X = d(p²−1)δ₀²,  T = S₀(p³ − S₀),  Q* = ((p−1)δ₀S₀ + X)/p.`

- (C0) `T > X` und `r = 0` ⇒ Widerspruch (es gibt kein solches `W₀`).
- (C1) `r = 1` und `δ₀ + X/(pS₀) < d` ⇒ `W₀` enthält eine 2-Fläche mit der sicheren Ferngeraden.
- (C2) `r = 2`, `Den = S₀ − Q*/S₀ − 2p > 0` und `Q*/Den < d` ⇒ ebenso, mit einer der beiden sicheren Geraden.

In den Fällen (C1), (C2) ist `τ(W₀) = δ₀`. Für `p ≥ 11`, `δ₀ ≤ √p/2` und `(p−1)(p−2)/2 ≤ d ≤ p(p−1)/2` gelten (C0)–(C2). Die Normkurve hat `d = C(p,2)` ohne Spalte in `π∞` und `d = C(p−1,2) + 1` mit Spalte.

*Beweis.* Verschiebe `Π` nach `H₀`. Für eine Form `v ≠ 0` auf `H₀` sei `m_v = P(ker v) ⊂ π∞` und `E(v) = Σ_{λ≠0} \|Ŵ₀(λv)\|²`.

(1) *Energie je Richtung.* Für `d ∈ D` sei `c_y` (`y ∈ H₀/⟨d⟩`, `p²` Zellen) die Zahl der Punkte auf der `d`-Geraden `y`. Nach Voraussetzung ist `c_y ≥ 1`. Mit `e_y = c_y − 1`, `Σ e_y = δ₀` gibt Parseval

`Σ_{v ⊥ d, v≠0} \|Ŵ₀(v)\|² = p² Σ c_y² − S₀² = p² Σ e_y² − δ₀² ≤ (p² − 1)δ₀².`

(2) *Verteilung.* Ist `m_v` nicht sicher, so enthält `m_v` ein `d ∈ D`, also `v ⊥ d`. Die Energie außerhalb der sicheren Formen ist daher `≤ X`. Die Gesamtenergie ist `Σ_{v≠0}\|Ŵ₀\|² = p³S₀ − S₀² = T`. Auf den `r` sicheren Geraden (Formen `v₁, v₂`) liegt also mindestens `T − X`.

(C0) Bei `r = 0` folgt `T ≤ X`.

(C1) Sei `n(c) = \|W₀ ∩ {v₁ = c}\|`. Aus `E(v₁) = pΣn² − S₀² ≥ T − X` folgt `Σn² ≥ p²S₀ − X/p`, also `max n ≥ p² − X/(pS₀)`. Die Ebene `σ₀ = {v₁ = c₀}` mit maximalem `n` lässt höchstens `R ≤ δ₀ + X/(pS₀)` Punkte aus.

(C2) Seien `r_i`, `s_j` die Belegungen der Ebenen `{v₁ = i}`, `{v₂ = j}` und `b_{ij} ≤ p` die der Geraden durch `P = m₁ ∩ m₂`. Für die geordneten Paare in verschiedenen Zeilen und Spalten gilt `Q = S₀² − Σr² − Σs² + Σb²`. Aus `p(Σr² + Σs²) − 2S₀² ≥ T − X` und `Σb² ≤ pS₀` folgt `pQ ≤ (p−1)δ₀S₀ + X`, also `Q ≤ Q*`.

Sei o. E. `r_{i₀} = max r_i ≥ max s_j`. Aus `2r_{i₀}S₀ ≥ Σr² + Σs² ≥ S₀² − Q` folgt `r_{i₀} ≥ (S₀ − Q/S₀)/2`. Jeder Punkt außerhalb der Zeile `i₀` bildet mit `≥ r_{i₀} − p` Punkten der Zeile ein gezähltes Paar. Also ist `Q ≥ 2(S₀ − r_{i₀})(r_{i₀} − p)` und

`R = S₀ − r_{i₀} ≤ Q*/(S₀ − Q*/S₀ − 2p) = Q*/Den.`

(3) *Löcher.* Sei `y ∈ σ₀ ∖ W₀`. Die Ferngerade `m₁` von `σ₀` meidet `D`. Für jedes `d ∈ D` trifft die `d`-Gerade durch `y` die Ebene `σ₀` nur in `y`, trägt also einen Punkt von `W₀ ∖ σ₀`. Diese `d` Geraden sind paarweise verschieden und schneiden sich nur in `y`. Also ist `R ≥ d`, gegen `R < d`. Daher gilt `σ₀ ⊂ W₀`.

(4) `σ₀` trifft jede `D`-Gerade genau einmal (Richtung `∉ m₁`). Löschen von `W₀ ∖ σ₀` (`δ₀` Punkte) lässt eine konfliktfreie Menge, also `τ ≤ δ₀`. Andererseits trägt eine konfliktfreie Teilmenge höchstens einen Punkt je `d`-Gerade, also höchstens `p²` Punkte. Damit `τ = δ₀`.

*Konstanten.* Mit `δ₀² ≤ p/4` gilt `X < dp³/4 ≤ p⁵/8`.
- (C0): `T ≥ p²(p³ − p² − δ₀) > p⁵/8`.
- (C1): `X/(pS₀) < dδ₀²/p ≤ d/4`, und `δ₀ ≤ √p/2 < 3d/4`.
- (C2): `Q*/S₀ < δ₀ + d/4`, `Den > 7p²/8 − 2p − √p/2`. Die Bedingung `Q*/Den < d` folgt aus `δ₀S₀ < d(5p²/8 − 2p − √p/2)`. Für `p ≥ 11` ist die rechte Seite `≥ p⁴/12` und die linke `≤ p^{5/2}`.

F2 prüft (C0)–(C2) exakt (rationale Arithmetik) für alle Primzahlen `11 ≤ p ≤ 3000`, alle `δ₀ ≤ √p/2` und beide `d`: 15 246 Fälle, keiner verletzt. Die tatsächlich zulässigen `δ₀` sind größer: bis 2 bei `p = 13`, bis 3 bei `p = 19`, bis 5 bei `p = 43`. ∎

**Bemerkung.** Satz B braucht keinen Rédei-Schritt und kein Nr. 419. Der Unterschied zum Raum: Im A3-Modell liegt der Fourier-Träger einer exakten Schicht auf höchstens zwei Geraden des Dualraums, und jede andere Form wird von einer Richtung `d ∈ D` mit kleiner Energie überdeckt.

---

## 4. Folgerungen

### 4.1 Korollar R₄\* und δ = 0

**Korollar R₄\*.** Sei `p ≡ 1 mod 3`, `p ≥ 13`, `0 ≤ δ ≤ √p/2`, `W` eine W-Schicht der Normkurve mit Überschuss `δ`. Es gebe eine affine Hyperebene `Π` mit `\|W ∖ Π\| ≤ p − 2 − δ`. Dann enthält `W` eine Nebenklasse `σ₀ = c + V` einer sicheren Geraden, `\|W ∖ σ₀\| = δ`, und `τ_W = δ`.

*Beweis.* (M₄) gilt bis `t = p − 2` (`m_k = p − 1`). Satz E₄ (Nachtrag 338) gibt:
- `r′ = \|W ∖ Π\| ≤ δ`;
- `\|K ∩ π∞\| ≤ 1`;
- `W₀ = W ∩ Π` ist eine A3-Schicht mit Überschuss `δ − r′`;
- `τ_W ≤ r′ + τ(W₀)`.

Satz A gibt `r(π∞) ≤ 2` (`p = 13` durch F1). Satz B mit `δ₀ = δ − r′ ≤ √p/2` gibt `r(π∞) ≥ 1`, `σ₀ ⊂ W₀` und `τ(W₀) = δ₀`. ∎

**δ = 0.** Liegt eine exakte Schicht in einer affinen Hyperebene, so ist sie eine 2-Fläche mit sicherer Ferngeraden. Das folgt hier schon ohne E₄: Eine Sekante in `π∞` würde `\|W\| = p` erzwingen, also ist `\|K ∩ π∞\| ≤ 1`. Jede Nebenklasse von `U_L` schneidet `Π` in einer `d_L`-Geraden. Dann greift Satz B mit `δ₀ = 0`, und `X = 0` gilt für jedes `p`, nicht erst ab 11. Für `r ≤ 2` genügt die Fourier-Zerlegung `1_{W₀} = 1/p + g₁(v₁x) + g₂(v₂x)`. Eine 0/1-Funktion dieser Gestalt ist Indikator einer Ebene `{v₁ = c}` oder `{v₂ = c}`. Bei `p = 7` (`r ≤ 4`) bestätigt S1 dasselbe durch Rechnung.

**Gegenüber R₄ (Nachtrag 338 §3).** Bedingung (b) und Nr. 419 entfallen. Die Fernebene ist beliebig (dort nur `x₀ = 0`), und die Schwelle `p ≥ 13`, `δ ≤ √p/2` ist explizit.

### 4.2 Lemma F

**Lemma F.** Sei `W` eine W-Schicht der Normkurve mit Überschuss `δ` und `σ₀ = c + V` mit `P(V)` sicher. Ist `h = \|σ₀ ∖ W\| ≤ p − 2 − δ`, so ist `h = 0` und `τ_W = δ`.

*Beweis.* Sei `y ∈ σ₀ ∖ W`. Für jede Sekante `L` trifft `y + U_L` die Fläche `σ₀` nur in `y` (`V ⊕ U_L = F_p⁴`). Nach (B) gibt es also ein `w ∈ W ∖ σ₀` mit `w − y ∈ U_L ∖ 0`. Ein Helfer `w` bedient genau die Sekanten durch den Punkt `[w − y]`. Ein Punkt außerhalb von `K` liegt auf höchstens einer Sekante (eindeutige Sehne der Normkurve). `k_a` liegt auf den `p − 1` Sekanten durch `k_a`. Alle `C(p,2)` Sekanten zu bedienen heißt, `K_p` durch Sterne und einzelne Kanten zu überdecken, und dafür braucht man `≥ p − 1` Helfer. Andererseits ist `\|W ∖ σ₀\| = δ + h ≤ p − 2`, ein Widerspruch. Also ist `σ₀ ⊂ W`. Dann trifft `σ₀` jede Nebenklasse jedes `U_L` genau einmal und meidet die Spaltenrichtungen, ist also exakt. Löschen der `δ` übrigen Punkte macht `W` konfliktfrei. ∎

Für allgemeines `K` tritt an die Stelle von `p − 1` die Überdeckungszahl `κ(K)` = kleinste Zahl von Punkten von `PG(3,p)`, durch die zusammen alle Sekanten gehen.

---

## 5. Hürde 1 im Raum: was fehlt

### 5.1 Genaue Form

Für `p ≡ 1 mod 3`, `p ≥ 13`, `δ ≤ √p/2` und eine W-Schicht `W` der Normkurve:

- (i) `\|W ∖ Π\| ≤ p − 2 − δ` für eine affine Hyperebene `Π`;
- (ii) `W ⊇ σ₀` für eine sichere 2-Fläche `σ₀`;
- (iii) `τ_W = δ`.

(i) ⇒ (ii) ist R₄\*. (ii) ⇒ (i), weil `σ₀` in einer Hyperebene liegt und `\|W ∖ σ₀\| = δ ≤ p − 2 − δ` (für `2δ ≤ p − 2`). (ii) ⇒ (iii) wie in Lemma F. (iii) ⇒ (ii) gilt genau dann, wenn der konfliktfreie Rest (eine exakte Schicht) eine 2-Fläche ist, also unter (H1⁰).

**Hürde 1** ist damit die Aussage „(i) für jede W-Schicht mit `δ ≤ √p/2`“. Ihr Fall δ = 0 ist

> **(H1⁰)** Jede exakte Schicht der Normkurve ist eine Nebenklasse `c + V`, `P(V) ∈ {T∞, imaginäre Sehne, imaginäre Achse}`.

Aus Hürde 1 folgt `τ_W = δ` für die Normkurve bei `p ≡ 1 mod 3`, `p ≥ 13`, `δ ≤ √p/2`. Das ist (St\*₄) nur am unteren Rand des Fensters, nicht für das ganze Fenster `δ ≤ Kp`, siehe Nachtrag 338 §3.3 (iii). Für `δ = 1` ist (iii) nach Satz 8′ gleichwertig zu „kein reines Phantom“, und (H1⁰) wird dafür nicht gebraucht.

**(H1⁰) als Codeaussage.** `T = Λ⁻¹(W)` ist ein MDS-Code der Länge `p`, Größe `p^{p−2}`, Abstand 3 mit `T + RS_{p−4} = T`. Denn `ker Λ` ist der Reed–Solomon-Code `RS_{p−4}` auf ganz `F_p`. (H1⁰) sagt: Jeder solche Code ist affin, also eine Nebenklasse eines linearen `[p, p−2, 3]`-Codes über `RS_{p−4}`. Nicht lineare MDS-Codes mit Abstand 3 gibt es viele. Die Verschiebungsinvarianz unter `RS_{p−4}` ist die ganze Zusatzinformation. In Koordinaten zu vier Spalten ist `W = {(L₁(i,j), L₂(i,j), i, j)}` mit zwei orthogonalen lateinischen Quadraten `L₁, L₂`. Jede weitere Spalte verlangt, dass bestimmte Linearkombinationen von `L₁, L₂, i, j` paarweise orthogonal sind.

### 5.2 Warum die A3-Methode im Raum nicht trägt

- *Fourier-Träger.* Im Raum liegt `Ŵ` auf den freien Formen, und das sind etwa 5/6 aller Formen: irreduzible Kubiken `(p³−p)/3`, `(t−a)·q` mit `q` irreduzibel `p(p²−p)/2` usw. Die Energieidentitäten sind genau:
  - je Spalte `a`: `Σ_{f_u(a)=0} E(u) = p⁵ − p⁴` (Projektion längs `k_a` injektiv);
  - über die nullstellenfreien Formen: ebenfalls `p⁵ − p⁴`;
  - Gesamtenergie `(p+1)(p⁵ − p⁴)`.

  Bei einer 2-Fläche ist das genau die Energie von `p + 1` voll konzentrierten Formen. Diese Identitäten folgen schon aus der Fourier-Bedingung, die 0/1-Struktur geht nicht ein. Ein Zählargument ohne 0/1 kann (H1⁰) daher nicht zeigen.
- *Zweierbüschel.* Die einzigen Formenbüschel mit genau zwei freien Elementen sind `⟨t−a, (t−a)²⟩` und `⟨(t−a)², (t−a)³⟩` (Geraden `k_aP∞` und Tangente in `k_a`). Sie geben die Zerlegung `b(c₁,c₂) = (n_A(c₁) + n_B(c₂))/p − 1` für die Projektion auf `F_p²`. Bei einer allgemeinen 2-Fläche sind beide Ränder gleichverteilt, und die Zerlegung sagt nichts.
- *Projektion von einer Spalte.* `Y_a = W/⟨k_a⟩` ist eine Menge von `p²` Punkten in `F_p³`, die jede Gerade in den `p − 1` Kegelschnittrichtungen genau einmal trifft. Solche Mengen gibt es ohne Ebene (CP-SAT-Zeugen bei `p = 5, 7`, Status OPTIMAL, höchstens 15/25 bzw. 25/49 Punkte in einer Ebene). Die Kopplung über verschiedene `a` ist wesentlich.
- *Schnitte durch eine Sekante.* `W ∩ Σ` mit `π∞(Σ) ⊃ k_ak_b` hat genau `p` Punkte. (H1⁰) ist gleichwertig dazu, dass alle diese `p`-Mengen (zu einer festen Sekante, allen `p + 1` Ebenen durch sie und allen Parallelen) kollinear sind. Denn dann ist die Funktion `F: F_p² → F_p²` mit `W = Graph(F)` auf jeder Geraden affin, also affin. Die verbotenen Richtungen in `π_{abc}` sind aber nur das Dreieck und `C(p−3,2)` Punkte; die `(p² + 3p − 10)/2` sicheren Punkte bleiben erlaubt. Ein ebener Rédei-Schritt greift daher nicht direkt.

### 5.3 Belege

- `p = 5, 7`: Jede exakte Schicht ist eine 2-Fläche. In einer Hyperebene liegt sie nach E2 (Nachtrag 338), und S1 schließt in jeder Bahn freier Hyperebenen eine exakte Schicht ohne 2-Fläche aus (UNSAT).
- `p = 7`, kleine δ: siehe §7.

---

## 6. Übertragbarkeit auf allgemeine nicht entartete K (Aufgabe 3)

- **Satz B** benutzt von `K` nur `\|K ∩ π∞\| ≤ 1`, die Zahl `d = \|D\|` und `r(π∞) ≤ 2`. Er gilt wörtlich für jedes `K` und jede Hyperebene mit
  - **(S2)** `r(π∞) ≤ 2` und `d ≥ (p−1)(p−2)/2`

  (sonst (C0)–(C2) mit dem tatsächlichen `d` prüfen).
- **R₄\*** gilt für jedes `K` mit (M₄) bis `t` (statt `p − 2`), wenn alle freien Ebenen (S2) erfüllen.
- **Lemma F** gilt mit `κ(K) − 1 − δ` statt `p − 2 − δ`.
- **Satz A** ist kurvenspezifisch (eindeutige Sehne, `PGL(2,p)`-Symmetrie).

Ohne die Kurvenstruktur ist (S2) nicht automatisch:
- **F3, `p = 7`:** Alle fünf Familien haben Ebenen mit `r ≥ 3` (bis 12), meist ohne gemeinsamen Punkt.
- **F3, `p = 13`:** Bei zwei Zufallsmengen ist `r ≤ 1`, bei der Momentkurve `t⁴` ist `r ≤ 2`, bei der Normkurve `r ≤ 2`. Kegel+Punkt hat Ebenen mit `r = 12` und `r = 24` (Fernebenen durch den Kegelpunkt, `\|D\| = 13`): (S2) verletzt.

**Heuristik für zufällige `K`.** `D` ist etwa die Hälfte der Ebene. Eine Gerade meidet `D` mit Wahrscheinlichkeit etwa `2^{−(p+1)}`, also ist `r = 0` für fast alle Ebenen bei großem `p`. Dann sagt Satz B: Keine W-Schicht mit `δ ≤ √p/2` ist konzentriert. Gilt die stabile H₄ (Nachtrag 338 §3.1), gibt es für solche `K` gar keine W-Schicht mit kleinem δ. Das passt zu Korollar Z0 (Nr. 423) im Korang 3.

**Ergebnis zu Aufgabe 3.** Der Konzentrationsteil (Hürde 1) ist für allgemeine `K` genauso offen wie für die Normkurve. Der Schritt „Konzentration ⇒ τ_W = δ“ überträgt sich unter (S2). Fällt (S2) wegen `r ≥ 3` sicherer Geraden durch einen Punkt `P`, so wird `W₀` näherungsweise eine Vereinigung von `P`-Geraden. Dann bleibt eine ebene Richtungsfrage vom Typ Hürde 2.

---

## 7. Gegenrechnungen bei p = 7, 13 (Aufgabe 4)

Hardware: 4 vCPU, Python 3, OR-Tools 9.15 (CP-SAT, 4 Worker, Seed 7). „Laut CP-SAT (UNSAT)“ heißt Status `INFEASIBLE`. Kein `ca3_search`-Lauf, `moves/sec` entfällt.

| Lauf | Inhalt | Ergebnis | Belegart |
|---|---|---|---|
| F1 | sichere Geraden, `p = 7, 11, 13` (in `run_all`), `19, 31` (einzeln) | `p = 13, 19, 31`: genau `p² − p + 1`, Klassen wie Satz A, `max r = 2`; `p = 7`: 28 sporadische, `max r = 4`; `p = 11`: 66 reelle Achsen, `r(x₀ = 0) = 12` | Rechnung, exakt |
| F2 | Konstanten von Satz B | alle 15 246 Fälle `11 ≤ p ≤ 3000`, `δ₀ ≤ √p/2` erfüllt; zulässig bis `δ₀ = 1` (`p = 7`), 2 (`13`), 3 (`19`), 4 (`31, 37`), 5 (`43`) | Rechnung, exakt |
| F3 | (S2) für fünf Familien, `p = 7, 13` | siehe §6 | Rechnung, exakt |
| S1 | A3-Schicht in jeder Bahn freier Hyperebenen ohne volle sichere 2-Fläche, `p = 7`, `δ₀ = 0, 1`; `p = 13`, `δ₀ = 0` | siehe Tabelle unten | laut CP-SAT |
| S2 | 4D: W-Schicht ohne volle sichere 2-Fläche, `p = 7`, `δ = 0, 2` (`δ = 1` abgebrochen) | siehe Tabelle unten | laut CP-SAT bzw. nicht entschieden |
| X1 | `Y ⊂ F_p³`, `\|Y\| = p²`, jede Gerade in Richtung `(1,b,b²)`, `b ≠ 0`, genau einmal, in keiner Ebene | `p = 5`: Zeuge, max. 15 je Ebene; `p = 7`: Zeuge, max. 25 je Ebene | Rechnung (Zeuge, CP-SAT OPTIMAL) |

**S1, A3-Schichten** (je Bahn freier Hyperebenen unter `t ↦ at + b`; Verbot: eine sichere 2-Fläche liegt ganz in `W₀`):

| `p` | `δ₀` | Bahnen | Ergebnis | Belegart |
|---|---|---|---|---|
| 7 | 0 | 13 | alle INFEASIBLE (3,5 s gesamt), auch die Bahnen mit `r = 3, 4` | laut CP-SAT (UNSAT) |
| 7 | 1 | 13 | INFEASIBLE: die drei Bahnen mit `r = 0` und `u = (0,1,1,4)` (`r = 2`); 9 Bahnen UNKNOWN nach 120 s | laut CP-SAT bzw. nicht entschieden |
| 13 | 0 | 18 | alle INFEASIBLE (10 Bahnen mit `r = 0` bzw. `r = 1, 2`) | laut CP-SAT (UNSAT); deckt sich mit Satz A + B |

Bei `p = 7` sagt Satz B nichts (`p < 11`, `r` bis 4). Die δ₀ = 0-Zeile ist dort Beleg für „exakt in einer Hyperebene ⇒ 2-Fläche“. Bei δ₀ ≥ 1 kommt CP-SAT mit der Kardinalitätsbedingung schlecht zurecht. Diese Läufe sind keine Aussage.

**S2, Raum** (W-Schicht ohne volle sichere 2-Fläche, also nach §5.1 ohne Konzentration):

| `p` | `δ` | Ergebnis | Belegart |
|---|---|---|---|
| 7 | 0 | UNKNOWN nach 900 s (4 Worker) | nicht entschieden; nach E2 (Nachtrag 338) + S1 ist die Antwort UNSAT |
| 7 | 1 | abgebrochen (Budget) | entfällt; nach E4 (Nachtrag 338, kein reines Phantom bei `p = 7`) und S1 ist die Antwort UNSAT |
| 7 | 2 | UNKNOWN nach 900 s (4 Worker) | nicht entschieden |
| 13 | 0 | nicht gerechnet (28 561 Variablen; schon `p = 7` unentschieden) | entfällt |

**Lesart.** Der direkte 4D-Test ist schon bei `p = 7` für CP-SAT zu schwer. Der Weg über „in einer Hyperebene“ (E2) und dann S1 entscheidet `p = 5, 7`. Für `p = 13` fehlt der erste Schritt (E2), und das ist genau Hürde 1.

---

## 8. Reproduktion

`scripts/fernziel/lemma_z_korang4_normkurve/run_all.sh` prüft `SHA256SUMS` und rechnet F1 (`p = 7, 11, 13`), F2 (`p ≤ 3000`) und F3 (`p = 7, 13`), nur mit der Standardbibliothek, deterministisch, etwa 15 s. Die Ausgabe wird mit `referenz.txt` verglichen (ohne Zeiten). Mit `--sat` laufen zusätzlich S1 und S2 (OR-Tools 9.15, 4 Worker). Ihre Statuszeilen stehen in `referenz_sat.txt`. Wo ein Zeitlimit greift (UNKNOWN), kann der Status auf anderer Hardware abweichen. F1 für `p = 19, 31` einzeln: `python3 f1_sichere_geraden.py 19 31` (etwa 1 min).

## HANDOVER

```
HANDOVER
branch:      claude/busy-darwin-mtkk30 (von main @ e16916b)
commit:      siehe git log (ein Commit: Dokument + Skripte)
target:      Lemma Z, Korang 4, Normkurve p = 1 mod 3: Huerde 1 (Konzentration), dann tau_W = delta
live_record: keiner (Theorie; kein Array, keine Tabellenzelle)
run_log -3:  2026-12-29 LEMMA-Z-KORANG4 | 2026-12-29 LEMMA-Z-ALLGEMEIN | 2026-12-29 LEMMA-Z-REPARATUR
gate_status: sha256sum -c verifiers/SHA256SUMS 3/3 OK; test_verifiers 23/23; git diff main -- verifiers/ leer
files:       2 neu (docs/fernziel/LEMMA_Z_KORANG4_NORMKURVE_OPUS.md, scripts/fernziel/lemma_z_korang4_normkurve/
             mit 7 .py, run_all.sh, referenz.txt, referenz_sat.txt, SHA256SUMS) / 0 geaendert / geschuetzte Pfade: leer
deviations:  Aufgabe 1 nicht gelungen (Abbruchregel): Konzentration im Raum offen, auch bei delta = 0;
             geliefert: Satz A, Satz B, R4*, Lemma F, genaue Huerde (H1^0). Aufgabe 2 nur bedingt (unter Konzentration).
             S2 bei p = 7: delta = 0, 2 UNKNOWN nach 900 s, delta = 1 abgebrochen; S1 p = 7, delta0 = 1: 9/13 UNKNOWN;
             p = 13 im Raum nicht gerechnet. Rechenbudget ca. 1,7 h Wall (4 vCPU); Repro 14 s (Standard), ca. 1,3 h (--sat).
             OR-Tools 9.15 per pip installiert. RUN_LOG/THEOREMS/STATUS/ANSAETZE nicht angefasst (Auftrag).
unverified:  Satz A (p >= 17), Satz B, R4*, Lemma F, Aequivalenzen §5.1: Handbeweis C. Satz A bei p = 13: Rechnung F1.
             Satz A stuetzt sich auf Aubry-Perret und Monodromie-Klassifikation (Grad 3), nicht nachgerechnet.
             R4* erbt E4 aus Nachtrag 338 (Handbeweis C, nicht gegengelesen).
             Heuristik "zufaellige K: r = 0" (§6): Skizze. Alle UNSAT-Aussagen: laut CP-SAT, ohne DRAT.
repro:       bash scripts/fernziel/lemma_z_korang4_normkurve/run_all.sh  -> "OK: Ausgabe gleich referenz.txt"
             referenz.txt SHA-256 43a9b2cbb8aa9e49a7aab6bc25164ca9bdc41b0279bf50e2e26dcbe8b3fca80a
decision_question:
  A) (H1^0) direkt angreifen: exakte Schicht => 2-Flaeche (MDS-Code mit RS_{p-4}-Invarianz affin); Formel: Satz A +
     Lemma F; Vorhersage: mit (H1^0) faellt delta = 1 ganz (Satz 8'), delta <= sqrt(p)/2 bleibt Huerde 1; Tabellenwert entfaellt.
  B) Gegenlese (andere Modellfamilie) von Satz A, Satz B, R4*, Lemma F; Vorhersage: haelt; Tabellenwert entfaellt.
  C) p = 2 mod 3: Ebenen mit p + 1 sicheren Geraden durch einen Punkt (reelle Achsen); Satz B fuer r >= 3 konkurrent
     ueber eine ebene Richtungsfrage (Huerde 2); Vorhersage: offen; Tabellenwert entfaellt.
```
