Außerhalb der Stufen, ungeprüft, kein Status.

# Lemma Z, Korang 4: Satz H für alle Primzahlen p ≥ 13

29.12.2026 · Claude Code (Opus) · Lesestand `main @ fb88eee` (nach #858) · Auftrag: Satz H ([Astra, Nachtrag 345](LEMMA_Z_HUERDE1_ASTRA.md), THEOREMS Nr. 435) auf `p ≡ 2 mod 3` ausdehnen; sichere Geraden der Normkurve bei `p ≡ 2 mod 3`; Korollar R₄\* ([Nachtrag 343](LEMMA_Z_KORANG4_NORMKURVE_OPUS.md)) prüfen; Rechnungen bei `p = 11, 17, 23, 29`. Bezug: [Gegenlese, Nachtrag 347](GEGENLESE_LEMMA_Z_HUERDE1_OPUS.md). Rechnungen: [`scripts/fernziel/lemma_z_huerde1_alle_p/`](../../scripts/fernziel/lemma_z_huerde1_alle_p/). `RUN_LOG`, `THEOREMS`, `STATUS` nicht angefasst.

---

## 0. Ergebnis zuerst

**Aufgabe 2 ist gelungen (Belegart C, unter Literaturinput Z).** Satz H gilt für jede Primzahl `p ≥ 13`, also auch für `p ≡ 2 mod 3` (`p = 17, 23, 29, …`), bei `δ ∈ {0, 1}`. Astras Beweis benutzt `p ≡ 1 mod 3` an genau einer Stelle: In §3 schließt er aus Satz A, dass höchstens drei sichere Geraden durch einen Punkt gehen. Daraus folgt in §4, dass `Y` kollinear ist. Für `p ≡ 2 mod 3` ersetzen Satz A′, Lemma D und Lemma Y unten diese Stelle. Lemma T gilt für jedes `p ≥ 13` (Gegenlese 347, hier für `17, 23, 29` erneut gerechnet), §§5–7 brauchen nur `p ≥ 7`.

**Aufgabe 3 ist zum Teil gelungen.** Korollar R₄\* gilt für `p ≡ 2 mod 3`, `p ≥ 17`, für jede Hyperebene, deren Fernebene nicht `x₀ = 0` ist. Bei der Fernebene `x₀ = 0` fehlt Satz B für `r = p + 1` sichere Geraden in allgemeiner Lage (Hürde 2, §5).

| # | Aussage | Belegart | Geltung |
|---|---|---|---|
| 1 | **Satz A′ (sichere Geraden bei `p ≡ 2 mod 3`).** Die sicheren Geraden sind genau: die Tangente `T∞`, die `(p²−p)/2` imaginären Sehnen und die `(p²+p)/2` reellen Achsen `O_a ∩ O_b` (`a ≠ b` in `P¹(F_p)`, `O_a` Schmiegebene in `k_a`, `O_∞ = {x₀ = 0}`). Zusammen `p² + 1`. Imaginäre Achsen sind nicht sicher. | Handbeweis C (§2) für `p ≥ 17`; Rechnung exakt, vollständige Aufzählung aller Geraden, für `p = 11, 17, 23, 29` | Normkurve, `p ≡ 2 mod 3` |
| 2 | **Lemma D (Geraden durch einen Punkt).** `p ≡ 2 mod 3`: Durch jeden Punkt gehen höchstens 4 sichere Geraden. Genau 4 sind es an genau `C(p+1, 3)` Punkten: Durch jeden solchen Punkt gehen genau eine imaginäre Sehne und drei reelle Achsen. `p ≡ 1 mod 3`: höchstens 2 (Astra: 3). | Handbeweis C (§3); Rechnung exakt `p = 11, 13, 17, 19, 23, 29`, dazu eine geschlossene Formel an jedem Punkt geprüft | Normkurve, `p ≥ 17` (`p = 11, 13` gerechnet) |
| 3 | **Lemma Y (was §4 braucht).** `p` Punkte in `AG(3,p)`, die höchstens `N` Richtungen bestimmen, mit `N(N−2) < p − 1`, sind kollinear. §4 braucht genau das mit `N` = größte Zahl sicherer Geraden durch einen Punkt. Bei `N = 4` reicht `p ≥ 11`. | Handbeweis C (§4), elementar | jede Primzahl |
| 4 | **Satz H für alle p ≥ 13**, `δ ∈ {0,1}`: Wortlaut wie Nachtrag 345. Bei `p ≡ 2 mod 3` ist die Richtungsgerade `P(V)` die Tangente `T∞`, eine imaginäre Sehne oder eine reelle Achse. | Handbeweis C unter Literaturinput Z (zwei unbegutachtete Preprints); Bausteine §§1–2, 5–7 aus 345 mit Gegenlese 347, §§3–4 hier ersetzt | `p` prim, `p ≥ 13` |
| 5 | **Lemma E (freie Ebenen).** `p ≡ 2 mod 3`: Eine freie Ebene trägt `r = p` sichere Geraden, wenn sie eine Schmiegebene `O_a` mit `a ∈ F_p` ist, und `r = p + 1` bei `x₀ = 0`. Jede andere freie Ebene trägt höchstens 2. | Handbeweis C (§6.1); Rechnung exakt `p = 11, 17, 23, 29` | `p ≥ 17` (`p = 11` gerechnet) |
| 6 | **Korollar R₄\* bei `p ≡ 2 mod 3`**, `p ≥ 17`, `δ ≤ √p/2`: Liegt `W` bis auf höchstens `p − 2 − δ` Punkte in einer affinen Hyperebene, deren Fernebene nicht `x₀ = 0` ist, so ist `τ_W = δ`, und `W` enthält eine sichere 2-Fläche. | Handbeweis C (§6.2) aus Lemma E, Satz B, Satz E₄ und Satz H | wie genannt |
| 7 | **Hürde 2 (genau).** Offen ist nur die Fernebene `x₀ = 0` bei `δ ≥ 2` und `δ − \|W ∖ Π\| ≥ 1`. Dort liegen `p + 1` sichere Geraden, die Tangenten eines Kegelschnitts. Durch jeden Punkt gehen höchstens zwei davon, durch `P∞` nur `T∞`. Satz B braucht `r ≤ 2`. | Handbeweis C (§6.3); Rechnung exakt | `p ≡ 2 mod 3` |
| 8 | Nebenbefund F1 (Nachtrag 347) bestätigt: Bei `p = 11` trägt `x₀ = 0` zwar 12 sichere Geraden, aber höchstens zwei durch einen Punkt, durch `P∞` nur eine. Ebenso bei `p = 17, 23, 29`. | Rechnung exakt; Handbeweis (§6.3) | `p ≡ 2 mod 3` |

**Rechnungen (Aufgabe 4), vollständige Aufzählung aller Geraden von `PG(3,p)`:**

| `p` | Geraden | sicher | `T∞` | imag. Sehnen | reelle Achsen | imag. Achsen | sporadisch | max. durch einen Punkt | Punkte mit 4 |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 11 | 16 226 | 122 | 1 | 55 | 66 | 0 | 0 | 4 | 220 |
| 17 | 89 030 | 290 | 1 | 136 | 153 | 0 | 0 | 4 | 816 |
| 23 | 293 090 | 530 | 1 | 253 | 276 | 0 | 0 | 4 | 2 024 |
| 29 | 733 382 | 842 | 1 | 406 | 435 | 0 | 0 | 4 | 4 060 |
| 13 (Kontrolle) | 31 110 | 157 | 1 | 78 | 0 | 78 | 0 | 2 | — |
| 19 (Kontrolle) | 137 922 | 343 | 1 | 171 | 0 | 171 | 0 | 2 | — |

Verteilung der Punkte nach der Zahl sicherer Geraden durch sie (`p ≡ 2 mod 3`): `0, 1, 2, 4` kommen vor, `3` nie. Genau `p` Punkte tragen 2 Geraden. Das Maximum 4 liegt bei jedem gerechneten `p` unter `(p+3)/2` (`7, 10, 13, 16`).

---

## 1. Bezeichnungen

Wie Nachtrag 343 §1. Formen `u ↔ f_u(t) = u₀ + u₁t + u₂t² + u₃t³`, homogen als binäre Kubik. `t = ∞` ist der fehlende Kurvenpunkt `P∞ = (0,0,0,1)`. Eine Gerade ist **sicher**, wenn jedes Element ihres Formenbüschels höchstens eine verschiedene Nullstelle in `F_p` hat. Eine Ebene `π_u` ist **frei**, wenn `f_u` höchstens eine verschiedene Nullstelle in `F_p` hat.

- `ℓ_a = t − a` für `a ∈ F_p`, `ℓ_∞ = 1` (homogen die Form mit Nullstelle `∞`).
- **Schmiegebene** `O_a` in `k_a`: die Form mit `f = ℓ_a³`, also `u = (−a³, 3a², −3a, 1)`. Für `a = ∞` ist `O_∞ = {x₀ = 0}` (`f = 1`).
- **Schmiegkubik eines Punkts** `P = (x₀,…,x₃)`: `g_P(s) = u(O_s)·P = −x₀s³ + 3x₁s² − 3x₂s + x₃`, als binäre Kubik in `s` mit Nullstelle `∞` genau bei `x₀ = 0`. Es gilt `P ∈ O_s ⇔ g_P(s) = 0`. Für `P ≠ 0` ist `g_P ≠ 0`, da `3` invertierbar ist. Für `P = k_a` ist `g_P = −ℓ_a³`.
- **Reelle Achse** `A_{ab} = O_a ∩ O_b` (`a ≠ b ∈ P¹(F_p)`), Büschel `⟨ℓ_a³, ℓ_b³⟩`. **Imaginäre Achse** `O_θ ∩ O_{θ^p}`, `θ ∈ F_{p²} ∖ F_p`, Büschel `⟨(t−θ)³, (t−θ^p)³⟩ ∩ F_p[t]`.
- `T = {z ∈ F_{p²} : z^{p+1} = 1}`, zyklisch von der Ordnung `p + 1`.

---

## 2. Satz A′: die sicheren Geraden bei p ≡ 2 mod 3

**Satz A′.** Sei `p ≡ 2 mod 3`, `p ≥ 17`. Die sicheren Geraden sind genau `T∞`, die `(p²−p)/2` imaginären Sehnen und die `C(p+1, 2) = (p²+p)/2` reellen Achsen, zusammen `p² + 1`.

*Beweis.* Wörtlich wie Satz A (Nachtrag 343 §2), Fälle (a)–(d). Die Fälle (a), (b), (c) und der Fall `S₃` in (d) benutzen `p mod 3` nicht. Sie brauchen `p ≥ 7` bzw. `p ≥ 17`. Bei `p = 17` ist `p − 7 − 2√p ≈ 1,75 > 0`. Nur der Fall der Monodromie `C₃` hängt von `p mod 3` ab. Dort ist `φ` über `F̄_p` zu `x ↦ x³` äquivalent und hat zwei total verzweigte Punkte `r₁, r₂`.

- *Zerfallend* (`r₁, r₂ ∈ P¹(F_p)`). Rationale Koordinatenwechsel in Quelle und Ziel schicken `r₁, r₂` und `φ(r₁), φ(r₂)` nach `0, ∞`. Dann ist `φ = c·x³`. Wegen `3 ∤ p − 1` ist `x ↦ x³` bijektiv auf `F_p`, also auch `φ` auf `P¹(F_p)`. Jedes Element des Büschels (jede rationale Faser) hat genau eine rationale Nullstelle in `P¹`, also höchstens eine affine. `B` ist sicher. Das Büschel wird von den Fasern über `φ(r₁), φ(r₂)` erzeugt, also `B = ⟨ℓ_{r₁}³, ℓ_{r₂}³⟩`, eine reelle Achse. Umgekehrt ist jedes Büschel `⟨ℓ_a³, ℓ_b³⟩` ohne Basispunkt und von diesem Typ. Verschiedene Paare geben verschiedene Büschel, denn das Büschel bestimmt seine Verzweigungspunkte.
- *Nicht zerfallend* (`r₂ = r₁^p`). Mit der Cayley-Abbildung wird `φ` auf `P¹(F_p) ≅ T` zu `z ↦ λz³` mit `λ ∈ T`. Wegen `3 \| p + 1` ist das auf `T` genau 3-zu-1 auf eine Nebenklasse vom Index 3. Es gibt also `(p+1)/3 ≥ 1` rationale Fasern mit drei verschiedenen rationalen Punkten. Höchstens einer davon ist `∞`. Ein Element hat dann zwei verschiedene affine Nullstellen, und die imaginäre Achse ist **nicht** sicher.

Anzahl: `1 + (p²−p)/2 + (p²+p)/2 = p² + 1`. ∎

**Rechnung.** `sichere_geraden.py` zählt für `p = 11, 17, 23, 29` alle `(p²+1)(p²+p+1)` Geraden als Büschel in reduzierter Zeilenstufenform. Ein Büschel ist sicher, wenn jedes seiner `p + 1` Elemente frei ist. Die gefundene Menge stimmt jeweils **als Menge** mit der Vorhersage überein (Abgleich der Zeilenstufenformen, Tabelle §0), ohne sporadische Geraden. Bei `p = 11` liegt das unter der Weil-Schwelle und ersetzt den Beweis. Die Kontrollen `p = 13, 19` geben Satz A (imaginäre statt reeller Achsen).

---

## 3. Lemma D: sichere Geraden durch einen Punkt

**Lemma D.** Sei `p ≥ 17` (bei `p = 11, 13` gerechnet), `P` ein Punkt, `ρ` die Zahl verschiedener Nullstellen von `g_P` in `P¹(F_p)`.

1. Durch `P` geht höchstens eine imaginäre Sehne.
2. `p ≡ 2 mod 3`: Durch `P` gehen genau `C(ρ, 2)` reelle Achsen. `p ≡ 1 mod 3`: höchstens eine imaginäre Achse, und genau dann eine, wenn `g_P` ein konjugiertes Nullstellenpaar hat.
3. Liegt `P` auf `T∞`, so ist `∞` mindestens doppelte Nullstelle von `g_P`.
4. Folglich gehen durch `P` höchstens 4 sichere Geraden bei `p ≡ 2 mod 3` und höchstens 2 bei `p ≡ 1 mod 3`.
5. Bei `p ≡ 2 mod 3` gehen durch genau `C(p+1, 3)` Punkte genau 4 sichere Geraden. Das sind genau die Punkte mit `ρ = 3`. Jeder liegt auf genau einer imaginären Sehne.

*Beweis.* (1) Zwei verschiedene imaginäre Sehnen haben vier verschiedene Kurvenpunkte über `F_{p²}`. Diese sind unabhängig (Vandermonde), also sind die Sehnen windschief.

(2) `P ∈ O_a ∩ O_b ⇔ g_P(a) = g_P(b) = 0`. Bei `p ≡ 1 mod 3` sind die sicheren Achsen nach Satz A die imaginären, `P ∈ O_θ ∩ O_{θ^p} ⇔ g_P(θ) = 0`. Eine Kubik hat höchstens ein konjugiertes Paar.

(3) `T∞` ist als Punktmenge `{x₀ = x₁ = 0}` (Büschel `{deg ≤ 1}`). Dort ist `g_P = −3x₂s + x₃` vom Grad `≤ 1`.

(4) `p ≡ 2 mod 3`: Liegt `P` auf `T∞`, so ist `ρ ≤ 2`, also höchstens `1 + 1 + 1 = 3`. Sonst höchstens `0 + 1 + C(3,2) = 4`. `p ≡ 1 mod 3`: Auf `T∞` ist die dritte Nullstelle rational, also gibt es keine imaginäre Achse, und es bleiben höchstens `T∞` und eine Sehne. Sonst höchstens Sehne und Achse.

(5) Sei `P` rational auf der imaginären Sehne zu `{ρ₀, ρ₀^p}`, also `P = λk_{ρ₀} + λ^p k_{ρ₀^p}`, `λ ∈ F_{p²}^*`. Wegen `g_{k_x} = −ℓ_x³` ist `g_P(s) = −(λ(s−ρ₀)³ + λ^p(s−ρ₀^p)³)`. Mit `z = (s−ρ₀)/(s−ρ₀^p)`, einer Bijektion `P¹(F_p) → T`, wird `g_P(s) = 0` zu `z³ = −λ^{p−1}`. Die rechte Seite liegt in `T`. Wegen `3 \| p + 1` hat diese Gleichung 0 oder 3 Lösungen in `T`, also ist `ρ ∈ {0, 3}`. `λ ↦ λ^{p−1}` bildet `F_{p²}^*/F_p^*` (die `p + 1` Punkte der Sehne) bijektiv auf `T` ab, und `−1 = (−1)³` ist ein Kubus. Also haben genau `(p+1)/3` Punkte jeder Sehne `ρ = 3`. Nach (1) und weil ein Punkt einer imaginären Sehne auf keiner reellen Sekante liegt, sind diese Punkte über alle Sehnen verschieden. Es sind `(p²−p)/2 · (p+1)/3 = C(p+1, 3)` Stück. Andererseits legt jedes Tripel rationaler Schmiegebenen genau einen Punkt fest, denn `ℓ_a³, ℓ_b³, ℓ_c³` sind unabhängig (`p > 3`). Das Tripel ist die Nullstellenmenge von `g_P` und damit durch `P` bestimmt. Es gibt also genau `C(p+1, 3)` Punkte mit `ρ = 3`, und alle liegen auf einer imaginären Sehne. Nach (3) liegt keiner auf `T∞`. Durch jeden gehen also genau 4 sichere Geraden. Punkte mit `ρ ≤ 2` tragen höchstens `1 + 1 + 1 = 3`. Ein Punkt mit genau 3 sicheren Geraden müsste auf `T∞` liegen, eine Sehne tragen und `ρ = 2` haben. Die Rechnung zeigt, dass das nie vorkommt (bei `p ≡ 2 mod 3` fehlt die Zahl 3 in der Verteilung). Für das Maximum spielt das keine Rolle. ∎

**Rechnung.** `sichere_geraden.py` zählt für jeden Punkt die sicheren Geraden durch ihn aus der Aufzählung. An **jedem** Punkt vergleicht es mit der Formel `[P ∈ T∞] + [P auf imag. Sehne] + C(ρ,2)` (bzw. `+ [konj. Paar]` bei `p ≡ 1 mod 3`). Die Sehnenpunkte werden dabei aus den gefundenen Sehnen genommen. Ergebnis: Die Formel gilt an allen Punkten für `p = 11, 13, 17, 19, 23, 29`. Die Zahl der Punkte mit 4 Geraden ist `C(p+1,3)` = 220, 816, 2 024, 4 060.

Bei `p ≡ 1 mod 3` ist damit Astras Schranke „drei“ auf „zwei“ verschärft, in Übereinstimmung mit den Zählungen bei `p = 13, 19` (345 §9, 347).

---

## 4. Was §4 von Astra braucht: Lemma Y

§4 von Astra (δ = 0) zeigt zuerst, ohne Satz A: `W` ist eine Vereinigung von `p` parallelen Geraden mit Richtung `v`. Im Quotienten `E/⟨v⟩ ≅ F_p³` bleiben `p` Punkte `Y`. Jede Richtung, die `Y` bestimmt, liefert eine eigene sichere Gerade durch `[v]`, denn `W` ist exakt, und verschiedene Richtungen geben verschiedene Ebenen `⟨d, v⟩`. Also bestimmt `Y` höchstens `N(p)` Richtungen, mit `N(p)` der größten Zahl sicherer Geraden durch einen Punkt. Gebraucht wird nur der Schluss „`Y` kollinear“. Daraus folgt, dass `W` eine sichere 2-Fläche ist.

**Lemma Y.** Bestimmen `p` Punkte `Y` eines affinen Raums über `F_p` höchstens `N` Richtungen und gilt `N(N − 2) < p − 1`, so ist `Y` kollinear.

*Beweis.* Sei `Y` nicht kollinear. Eine Gerade `g` mit `k ≥ 2` Punkten von `Y` hat einen Außenpunkt `z ∈ Y`. Die `k` Richtungen von `z` zu den Punkten auf `g` sind verschieden, und die Richtung von `g` ist eine weitere. Also ist `k + 1 ≤ N`. Von einem Punkt `y ∈ Y` aus liegen die übrigen `p − 1` Punkte auf Geraden durch `y` mit je höchstens `N − 2` weiteren Punkten. Das sind mindestens `(p−1)/(N−2)` Richtungen, also `p − 1 ≤ N(N − 2)`. Bei `N = 2` gibt es schon keine Gerade mit zwei Punkten und einem Außenpunkt. Widerspruch. ∎

**Folgerung.** Mit Lemma D ist `N(p) ≤ 4` und `4·2 = 8 < p − 1` für `p ≥ 11`. Bei `p ≡ 1 mod 3` ist `N(p) ≤ 2`. Astras Dreiecksargument ist der Fall `N = 3`. Die Gegenlese 347 nennt als hinreichend `N < (p+3)/2` (über Rédei–Megyesi und eine Projektion). Lemma Y ist schwächer in der Schwelle, aber elementar. Für `N = 4` tragen beide Fassungen ab `p ≥ 11`.

---

## 5. Satz H für alle Primzahlen p ≥ 13

**Satz H (alle p).** Sei `p` prim, `p ≥ 13`, `k_a = (1, a, a², a³)`. Jede W-Schicht zu diesen `p` Spalten mit `δ ∈ {0, 1}` enthält eine sichere affine 2-Fläche `x + V`. Bei δ = 0 ist `W = x + V`, bei δ = 1 ist `W ∖ {P} = x + V` mit `P = Σ_{w∈W} w`. Insbesondere ist `τ_W = δ`. `P(V)` ist `T∞`, eine imaginäre Sehne oder eine Achse, und zwar bei `p ≡ 1 mod 3` eine imaginäre, bei `p ≡ 2 mod 3` eine reelle.

*Beweis.* Astras Beweis (Nachtrag 345) mit einer Ersetzung:

| Abschnitt in 345 | gebraucht | Herkunft |
|---|---|---|
| §1 Korrektur, Modell | `p` prim | Nachtrag 338 §1.1 (ohne Bedingung an `p mod 3`) |
| §2 Lemma T | `p ≥ 13` | Gegenlese 347 §2; Bilanz hier für `p = 17, 23, 29` neu gerechnet (unten) |
| §3 Literaturinput Z | `p` prim | zwei Preprints, je Theorem 1.1, für jede Primzahl |
| §3 Richtungsgrenze (Rédei–Megyesi) | `p` prim | unverändert |
| §3 „höchstens drei sichere Geraden durch einen Punkt“ | **`p ≡ 1 mod 3`** | **ersetzt** durch Lemma D (`≤ 4` bzw. `≤ 2`), mit Satz A′ bzw. Satz A |
| §4 bis „W hat eine Translationsachse“ | `p ≥ 7` | unverändert (Wahl von `k_c, k_d`, ebene Faktorisierung) |
| §4 „Y bestimmt höchstens drei Richtungen … Y kollinear“ | **`p ≡ 1 mod 3`** über §3 | **ersetzt** durch Lemma Y mit `N ≤ 4`, `p ≥ 11` |
| §4 Codeform | `p` prim | unverändert |
| §§5–7 (δ = 1) | `p ≥ 7`, Lemma T, Z | Gegenlese 347 §4; §7.3 verweist für den Schluss auf §4 und erbt die Ersetzung |

Die Bezeichnung von `P(V)` folgt aus Satz A bzw. Satz A′, weil `P(V)` eine sichere Gerade ist. ∎

**Jede Stelle, an der 345 `p ≡ 1 mod 3` nennt oder benutzt:**

1. §0, Z. 6: Voraussetzung von Satz H. Jetzt `p ≥ 13` prim.
2. §0, Z. 17–19: Liste der Richtungsgeraden (imaginäre Achsen). Bei `p ≡ 2 mod 3` sind es reelle Achsen (Satz A′).
3. §0-Tabelle, Z. 25: Geltung von Lemma T „wie Satz H“. Richtig ist `p ≥ 13` prim (so schon 347).
4. §0-Tabelle, Z. 27: §§3–4 „benutzt Satz A aus Nachtrag 343“. Bei `p ≡ 2 mod 3` sind es Satz A′ und Lemma D.
5. §2.3, Z. 159: „kleinere Primzahlen der betrachteten Restklasse“, Tabelle `p = 13, 19, 31`. Das ist nur eine Auswahl, der Beweis benutzt die Restklasse nicht.
6. §3, Z. 202–212: „höchstens drei sichere Geraden“, für `p ≥ 19` aus Satz A, `p = 13` gerechnet. Das ist die **einzige mathematische Benutzung**.
7. §4, Z. 263: „Also bestimmt Y höchstens drei Richtungen“. Folgt aus Punkt 6.
8. §9: Rechnungen nur bei `p = 13, 19, 31`. Auch das ist nur eine Auswahl.

**Lemma T bei p ≡ 2 mod 3 (Rechnung).** `lemma_t_bilanz.py` zählt alle Formen mit `u(k₀) = 0` auf, bildet `∏_{b≠0} f_u(b)` direkt und minimiert die linke Seite von (4) über `C ≠ 0`:

| `p` | `p mod 3` | min (5) | Budget (4) | T folgt |
|---:|---:|---:|---:|---|
| 11 | 2 | 1 122 | 1 232 | nein |
| 13 | 1 | 2 106 | 2 054 | ja |
| 17 | 2 | 6 256 | 4 658 | ja |
| 19 | 1 | 8 892 | 6 536 | ja |
| 23 | 2 | 19 734 | 11 684 | ja |
| 29 | 2 | 52 200 | 23 606 | ja |
| 31 | 1 | 68 820 | 28 892 | ja |

Die Zahlen stimmen mit 347 überein. Ab `p ≥ 37` trägt Astras grobe Schranke `(p−1)·p(p²−1)/32 > p²(p−1) + 2p`. Von Hand: Für `p ≥ 37` ist `(p−1)/32 ≥ 9/8`, also ist die linke Seite geteilt durch `p` mindestens `(9/8)(p²−1) > p² − p + 2`. Gerechnet für alle 2 251 Primzahlen `37 ≤ p < 20 000`, davon 1 131 mit `p ≡ 2 mod 3`. Die Rechnung zeigt auch, dass `p = 11` nicht erreichbar ist: Dort schließt Lemma T nicht. Satz H bleibt bei `p = 11` offen, obwohl Lemma D dort gilt.

---

## 6. Korollar R₄\* bei p ≡ 2 mod 3 (Aufgabe 3)

### 6.1 Freie Ebenen

**Lemma E.** Sei `p ≡ 2 mod 3`, `p ≥ 17`, `π_u` eine freie Ebene, `r` die Zahl sicherer Geraden in `π_u`.
- `f_u = ℓ_a³` mit `a ∈ F_p` (Schmiegebene `O_a`, enthält die Spalte `k_a`): `r = p`.
- `f_u` konstant (`O_∞ = {x₀ = 0}`, keine Spalte): `r = p + 1`.
- Sonst `r ≤ 2`.

*Beweis.* `T∞ ⊂ π_u ⇔ deg f_u ≤ 1`. Die Sehne zu `q` liegt in `π_u ⇔ q \| f_u`, das geht für höchstens ein `q`. `A_{ab} ⊂ π_u ⇔ f_u ∈ ⟨ℓ_a³, ℓ_b³⟩`.

*Kein Kubus ⇒ höchstens eine Achse.* Liege `f` in `⟨ℓ_a³, ℓ_b³⟩` und `⟨ℓ_c³, ℓ_d³⟩` mit `{a,b} ≠ {c,d}`. Ist ein Koeffizient null, so ist `f` ein Kubus. Sind die Paare disjunkt, so sind vier verschiedene Kuben linear unabhängig (Vandermonde, `p > 3`), und die beiden Büschel schneiden sich nicht. Ist etwa `a = c`, so sind `ℓ_a³, ℓ_b³, ℓ_d³` unabhängig, und die Büschel schneiden sich nur in `[ℓ_a³]`. In beiden Fällen ist `f` ein Kubus.

*Kubus.* `ℓ_a³` liegt in den `p` Achsen `A_{ab}`, `b ≠ a`. Er ist durch kein irreduzibles `q` teilbar. `T∞ ⊂ π_u` gilt genau für `a = ∞` (`f = 1`).

*Sonst.* Hat `f_u` Grad `≤ 1` und ist kein Kubus, so ist `f_u = t − a`: `T∞`, keine Sehne und keine Achse, also `r = 1`. Denn `t − a` hat als binäre Kubik die Doppelnullstelle `∞`, und `αℓ₁³ + βℓ₂³` mit `αβ ≠ 0` hat drei verschiedene Nullstellen (`p ≠ 3`). Hat `f_u` Grad `≥ 2`, so ist `T∞` nicht dabei, und es bleiben höchstens eine Sehne und eine Achse. ∎

**Rechnung.** Für `p = 11, 17, 23, 29` ist die Verteilung von `r` über die freien Ebenen `0, 1, 2, p` (`p`-mal), `p + 1` (einmal). Die freien Ebenen mit `r ≥ 3` sind genau die `p + 1` Schmiegebenen. Bei `p = 13, 19` ist `r ≤ 2` überall (Satz A).

### 6.2 R₄\* außerhalb von x₀ = 0

**Korollar R₄\* (p ≡ 2 mod 3).** Sei `p ≡ 2 mod 3`, `p ≥ 17`, `0 ≤ δ ≤ √p/2`, `W` eine W-Schicht der Normkurve mit Überschuss `δ`, `Π` eine affine Hyperebene mit `\|W ∖ Π\| ≤ p − 2 − δ`, deren Fernebene `π∞` nicht `x₀ = 0` ist. Dann ist `τ_W = δ`, und `W` enthält eine sichere 2-Fläche `σ₀` mit `\|W ∖ σ₀\| = δ`.

*Beweis.* Satz E₄ (Nachtrag 338 §2.4, für jede Primzahl): `r′ = \|W ∖ Π\| ≤ δ`, `\|K ∩ π∞\| ≤ 1`, `W₀ = W ∩ Π` ist eine A3-Schicht mit Überschuss `δ₀ = δ − r′`. Also ist `π∞` frei.

- *`π∞ = O_a`, `a ∈ F_p`.* Die Spalte `k_a` liegt in `π∞`. Nach E₄ (5) ist `W₀` exakt im A3-Sinn, `r′ = δ` und `τ_W = δ`. `W₀ = W ∖ R` hat `p²` Punkte und ist konfliktfrei: Eine Differenz in `U_L` läge in `H₀ ∩ U_L = ⟨d_L⟩` (keine Sekante liegt in `π∞`, E₄ (2)), wäre also ein A3-Konflikt. `W₀` trifft also jede Nebenklasse jedes `U_L` höchstens einmal, und bei `p²` Punkten genau einmal. `W₀` ist damit eine exakte W-Schicht. Nach Satz H (δ = 0, §5) ist `W₀` eine sichere 2-Fläche.
- *`π∞` frei, keine Schmiegebene.* Nach Lemma E ist `r(π∞) ≤ 2`. Satz B (Nachtrag 343 §3, gilt für jedes `K`) ist anwendbar, mit `d = C(p,2)` bzw. `C(p−1,2) + 1`, wie bei `p ≡ 1 mod 3`. Weiter wie im Beweis von R₄\* in 343 §4.1. ∎

**Nebenbemerkung zu R₄\* bei p ≡ 1 mod 3.** Mit Satz H (δ = 0) folgt die 2-Fläche schon aus `τ_W = δ`: Der konfliktfreie Rest ist eine exakte Schicht und nach (H1⁰) eine 2-Fläche. Damit gilt 343 §5.1 (iii) ⇒ (ii) jetzt für jedes `p ≥ 13`.

### 6.3 Was bei x₀ = 0 fehlt (Hürde 2)

Offen ist genau: `π∞ = O_∞ = {x₀ = 0}`, also `Π = {x₀ = c}`, `δ ≥ 2` und `δ₀ = δ − r′ ≥ 1`. Die übrigen Fälle sind erledigt: `δ ≤ 1` durch Satz H, und `δ₀ = 0` gibt `τ_W ≤ r′ ≤ δ` nach E₄ (4). Wegen `δ ≤ √p/2` beginnt die Lücke bei `δ = 2`, also bei `p ≥ 17`.

**Geometrie der Ebene `x₀ = 0`.** Die sicheren Geraden darin sind `T∞` und `O_∞ ∩ O_a`, `a ∈ F_p`. In Koordinaten `(x₁, x₂, x₃)` ist `O_∞ ∩ O_a` die Gerade `3a²x₁ − 3ax₂ + x₃ = 0` mit den Linienkoordinaten `(3a², −3a, 1)`, und `T∞` ist `x₁ = 0` mit `(1, 0, 0)`. Alle `p + 1` liegen auf dem dualen Kegelschnitt `Y² = 3XZ`. Die `p + 1` sicheren Geraden sind also die Tangenten eines Kegelschnitts. Durch jeden Punkt gehen höchstens zwei, denn `g_P` hat bei `x₀ = 0` die Nullstelle `∞` und daneben ein quadratisches Restpolynom. Durch `P∞` geht nur `T∞`. Das berichtigt die Lagebeschreibung in 343 F1 („alle durch `P∞`“), wie schon 347 bemerkt. Die Rechnung bestätigt bei `p = 11, 17, 23, 29`: `p + 1` Geraden, höchstens 2 durch einen Punkt der Ebene, 1 durch `P∞`. Die `p + 1` Tangenten sind genau die `p + 1` Fernlinien mit `\|D ∩ m\| = 0` aus Nachtrag 338 §4.3 (Tabelle für `p ≡ 2 mod 3`).

**Warum Satz B hier nicht greift.** Satz B verteilt die Fourier-Energie `T − X ≈ p⁵` auf die Formen der sicheren Geraden. Bei `r ≤ 2` erzwingt das eine Ebene mit fast `p²` Punkten ((C1), (C2)). Bei `r = p + 1` reicht im Mittel `E(v_i) ≈ p⁴` je Gerade. Das ergibt nur `Σ n² ≳ 2p³` statt `max n ≈ p²`. Gesucht ist ein Ersatz für (C2) bei `p + 1` Geraden in allgemeiner Lage. Ein Kandidat ist die Paarzählung aus (C2), angewandt auf alle Paare von Tangenten. Sie schneiden sich paarweise in den `C(p+1, 2)` Punkten außerhalb des Kegelschnitts. Bei δ = 0 gibt es dieses Problem nicht. Dort liefert Satz H die Aussage direkt.

---

## 7. Reproduktion

`bash scripts/fernziel/lemma_z_huerde1_alle_p/run_all.sh` prüft `SHA256SUMS`, rechnet `lemma_t_bilanz.py` und `sichere_geraden.py 11 13 17 19 23 29` und vergleicht mit `reference.txt` (enthält keine Zeiten). Nur Python-Standardbibliothek, deterministisch, wenige Sekunden auf 4 vCPU. Kein `ca3_search`-Lauf, `moves/sec` entfällt.

| Datei | Inhalt |
|---|---|
| `sichere_geraden.py` | alle Geraden von `PG(3,p)` als Formenbüschel; Klassen (`T∞`, Sehnen, reelle/imaginäre Achsen, sporadisch) als Mengenvergleich; Maximum und Verteilung je Punkt; Punktformel aus Lemma D an jedem Punkt; `r` für alle freien Ebenen; Ebene `x₀ = 0` |
| `lemma_t_bilanz.py` | Bilanz (5) gegen (4) durch Aufzählung, `p = 5 … 31`; grobe Schranke `37 ≤ p < 20 000` |

Belegart aller Rechnungen: C (Rechnung, exakt, an endlichen Fällen). Die Beweise für allgemeines `p` (Satz A′, Lemma D, Lemma Y, Lemma E, R₄\*) sind Handbeweise C, nicht gegengelesen. Satz A′ stützt sich wie Satz A auf Aubry–Perret und die Monodromie in Grad 3. Das ist nicht nachgerechnet.

## HANDOVER

```
HANDOVER
branch:      claude/busy-dirac-xc50c7 (von main @ fb88eee)
commit:      siehe git log (ein Commit: Dokument + Skripte)
target:      Lemma Z, Korang 4: Satz H (Nr. 435) fuer alle Primzahlen p >= 13; R4* bei p = 2 mod 3
live_record: keiner (Theorie; kein Array, keine Tabellenzelle)
run_log -3:  2026-12-29 STAERKE5-ANDRE49 | 2026-12-29 GEGENLESE-LEMMA-Z-HUERDE1 | 2026-12-29 LEMMA-Z-ZWEIBLATT-SCHARF
gate_status: sha256sum -c verifiers/SHA256SUMS 3/3 OK; test_verifiers 23/23; git diff main -- verifiers/ leer
files:       1 Dokument neu (docs/fernziel/LEMMA_Z_HUERDE1_ALLE_P_OPUS.md), 1 Ordner neu
             (scripts/fernziel/lemma_z_huerde1_alle_p/: 2 .py, run_all.sh, reference.txt, SHA256SUMS)
             / 0 geaendert / geschuetzte Pfade: leer
deviations:  Aufgabe 3 nur teilweise: R4* bei p = 2 mod 3 offen fuer Fernebene x0 = 0, delta >= 2 (Huerde 2).
             Satz H bei p = 11 offen (Lemma T schliesst dort nicht). RUN_LOG/THEOREMS/STATUS/ANSAETZE
             nicht angefasst (Auftrag). Budget: Rechnung wenige s, Repro wenige s.
unverified:  Satz A' (p >= 17), Lemma D, Lemma Y, Lemma E, R4* (p = 2 mod 3), Satz H fuer p = 2 mod 3:
             Handbeweis C. Satz H weiter unter Literaturinput Z (zwei unbegutachtete Preprints).
             Satz A' wie Satz A: Aubry-Perret und Monodromie Grad 3 zitiert, nicht nachgerechnet.
             Rechnungen p = 11, 13, 17, 19, 23, 29 (Geraden), 5..31 (Lemma T): C, exakt.
repro:       bash scripts/fernziel/lemma_z_huerde1_alle_p/run_all.sh -> "OK: Ausgabe stimmt mit reference.txt ueberein"
             reference.txt SHA-256 5b222d6b137a9c1e3f394d920146f80735902018ff3f32ebe830b6004b3c7fa3
decision_question:
  A) Gegenlese (andere Modellfamilie) von Satz A', Lemma D/Y/E und der Ersetzung in §5; Vorhersage: haelt;
     danach THEOREMS Nr. 435 auf "p >= 13 prim" erweitern; Tabellenwert entfaellt.
  B) Huerde 2 bei x0 = 0: Satz B (C2) fuer r = p+1 Tangenten eines Kegelschnitts verallgemeinern;
     Formel: Paarzaehlung ueber alle C(p+1,2) Schnittpunkte; Vorhersage: offen; Tabellenwert entfaellt.
  C) delta >= 2 ohne Konzentration ueber §7.3 (Anzahl = delta mod p, Vektorsumme 0); Vorhersage: offen.
```
