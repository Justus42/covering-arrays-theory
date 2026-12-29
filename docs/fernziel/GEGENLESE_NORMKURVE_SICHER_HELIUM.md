Außerhalb der Stufen, Gegenlese, kein Status.

# Gegenlese: Sichere Geraden der Normkurve und Satz H für alle p ≥ 13 (Opus, Nachträge 343 und 351)

29.12.2026 · Helium (andere Modellfamilie als Autor Claude Opus / Anthropic) · Lesestand `main @ 4a6e7d8` (nach #862). Gegenstand: [LEMMA_Z_KORANG4_NORMKURVE_OPUS.md](LEMMA_Z_KORANG4_NORMKURVE_OPUS.md) (Nachtrag 343: Satz A und Folgerungen), [LEMMA_Z_HUERDE1_ALLE_P_OPUS.md](LEMMA_Z_HUERDE1_ALLE_P_OPUS.md) (Nachtrag 351: Satz A′, Lemma D, Lemma Y, Ausdehnung von Satz H auf alle `p ≥ 13`, Korollar R₄\* bei `p ≡ 2 mod 3`, Hürde 2) sowie deren Eingriff in [LEMMA_Z_HUERDE1_ASTRA.md](LEMMA_Z_HUERDE1_ASTRA.md) (§4, THEOREMS Nr. 435). Bezug: [LEMMA_Z_KORANG4_OPUS.md](LEMMA_Z_KORANG4_OPUS.md) (Nachtrag 338, §3.2 und Satz E₄), [GEGENLESE_LEMMA_Z_HUERDE1_OPUS.md](GEGENLESE_LEMMA_Z_HUERDE1_OPUS.md) (Nachtrag 347). Eigene Prüfskripte: [`scripts/fernziel/gegenlese_normkurve_sicher_helium/`](../../scripts/fernziel/gegenlese_normkurve_sicher_helium/) (ohne Rückgriff auf vorhandene Skripte in `scripts/fernziel/`). `RUN_LOG`, `THEOREMS` und `STATUS` nicht angefasst.

---

## Teil 1: Urteil

### Übersicht

| Aussage | Fundstelle | Urteil | Kern der Begründung |
|---|---|---|---|
| Definition „sicher“ (primal ⇔ dual) | 343 §1 | **hält** | `V ∩ U_L = {0} ⇔ V^⊥ ∩ U_L^⊥ = {0}` für `dim V = dim U_L = 2`; `P∞ ∉ S`. |
| **Satz A** (sichere Geraden, `p ≡ 1 mod 3`, `p ≥ 17`: `p² − p + 1`) | 343 §2 | **hält mit Korrektur** | Klassifikation und Zählung stimmen (`p = 13, 19` vollständig primal und dual bestätigt). Im Fall `C₃`, nicht zerfallend, fehlt der Faktor `λ ∈ T` (bzw. Normierung der Ziel-Cayley-Abbildung); in (a)–(b) ist stillschweigend genutzt, dass ein konjugierter Basispunkt ein quadratisches Büschel unmöglich macht. |
| Satz A, Ebenenschranke (`r(π_u) ≤ 2`) | 343 §2 | **hält** | Alle freien Kubiktypen abgedeckt; `PGL(2,p)`-Transitivität auf `x + {ρ, ρ^p}` trägt; bestätigt für `p = 13, 19`. |
| Folgerung „wenige sichere Geraden durch einen Punkt“ | 343 / 345 §3 | **hält mit Korrektur (Zuordnung)** | Nachtrag 343 beweist nur die **Ebenenschranke** (`≤ 2`), nicht die **Punktschranke**. Die Punktschranke `≤ 3` stammt aus Astra 345 §3 (Vandermonde); Nachtrag 351 Lemma D schärft sie auf `≤ 2`. |
| F1-Nebenbemerkung `p = 11`: „12 sichere Geraden, alle durch `P∞`“ | 343 §2 (Z. 80), Handover (Z. 283) | **falsch** | Zahl `12` stimmt, aber die 12 Geraden in `x₀ = 0` sind die Tangenten eines Kegelschnitts: max. `2` je Punkt, nur `T∞` (`1`) durch `P∞` (wie 347 und 351 §6.3 bereits vermerken). |
| **Satz A′** (sichere Geraden, `p ≡ 2 mod 3`, `p ≥ 17`: `p² + 1`) | 351 §2 | **hält mit Korrektur** | Klassifikation und Zählung stimmen (`p = 11, 17, 23` vollständig primal und dual bestätigt). Präzision: im nicht zerfallenden `C₃`-Fall werden zwei Cayley-Abbildungen (Quelle und Ziel) genutzt; Aubry–Perret deckt auch den singulären Fall `g = 0` ab. |
| **Lemma D** (max. `4` bei `p ≡ 2 mod 3`, max. `2` bei `p ≡ 1 mod 3`, `C(p+1,3)` Punkte mit `4`) | 351 §3 | **hält mit Korrektur** | (1)–(5) sind vollständig schlüssig; Formel an jedem Punkt von `PG(3,p)` für `p = 11, 13, 17, 19, 23` bestätigt. Verschärfung: `T∞` ist zu jeder imaginären Sehne windschief, daher ist `≤ 2` auf `T∞` und das Fehlen der `3` in der Verteilung für **alle** `p ≡ 2 mod 3` bewiesen (nicht nur gerechnet). |
| **Lemma Y** (`p` Punkte, `≤ N` Richtungen, `N(N−2) < p − 1` ⇒ kollinear) | 351 §4 | **hält mit Korrektur** | Elementarer Beweis vollständig und für jede Primzahl sowie jedes `N ≥ 0` gültig (gemeint sind `p` *verschiedene* Punkte). Die Nebenbemerkung zu `N < (p+3)/2` (Z. 102) nennt `p ≥ 11`, tatsächlich greift `N < (p+3)/2` bei `N = 4` schon ab `p ≥ 7`. |
| **Trägt §4 von Astra für alle `p ≥ 13`?** (Satz H alle `p`) | 351 §5 / Astra §4 | **hält** (Belegart C, unter Z) | Einzige Nutzung von `p ≡ 1 mod 3` in Astra ist §3 → §4 (`≤ 3` sichere Geraden je Punkt). Mit Satz A′, Lemma D (`N ≤ 4`) und Lemma Y (`8 < p − 1` ab `p ≥ 11`) trägt §4 für alle `p ≥ 17`, `p ≡ 2 mod 3` (ohne Weil-Lücke). Lemma T gilt für alle `p ≥ 13`. Weiterhin abhängig von Literaturinput Z. |
| **Lemma E** (freie Ebenen, `p ≡ 2 mod 3`, `p ≥ 17`) | 351 §6.1 | **hält** | Beweis über Kubus vs. Nicht-Kubus und Vandermonde lückenlos; für `p = 11, 17, 23` exakt bestätigt. |
| **Korollar R₄\*** (`p ≡ 2 mod 3`, `p ≥ 17`, `δ ≤ √p/2`, `π∞ ≠ {x₀ = 0}`) | 351 §6.2 | **hält** (Belegart C, unter E₄ und Z) | Beide Fälle (`π∞ = O_a` und übrige freie `π∞`) tragen. Im Fall `π∞ = O_a` folgt `τ_W = δ` allein aus E₄ (5); die Aussage `W₀ = σ₀` nutzt Satz H (`δ = 0`), erbt also Literaturinput Z. Satz B (343 §3) nachgerechnet (444 Fälle `11 ≤ p < 200`). |
| **Benennung von Hürde 2** (`x₀ = 0`, `p ≡ 2 mod 3`) | 351 §6.3 / 343 / 338 §3.2 | **hält mit Korrektur (Begriffstrennung)** | Geometrie von `x₀ = 0` (`p + 1` Tangenten an `3x₂² = 4x₁x₃`, dual `Y² = 3XZ`, max. `2` je Punkt, `1` durch `P∞`) ist exakt. „Hürde 2“ bezeichnet aber in 338 §3.2 (`(Eb_β)` für schmale Fernlinien) und in 351 §6.3 (Ersatz für Satz B bei `r = p + 1`) zwei verschiedene Beweispflichten über derselben Hyperebene. |

Kein Fehler gefunden, der Satz A, Satz A′, Lemma D, Lemma Y, Lemma E, Satz H (alle `p ≥ 13`) oder Korollar R₄\* umwirft. Falsch war allein die bereits in 347/351 berichtigte Lagebeschreibung „alle durch `P∞`“ in Nachtrag 343 F1/Handover.

---

### Einzelprüfung

#### 1. Nachtrag 343: Definition „sicher“, Satz A und Punktschranke

- **Definition (§1).** Mit `K = {(1, t, t², t³) : t ∈ F_p}`, `S = ⋃_{a≠b} k_a k_b` und `u ↔ f_u(t) = u₀ + u₁t + u₂t² + u₃t³` gilt für `ℓ = P(V)` (`dim V = 2`): `ℓ ∩ S = ∅ ⇔ V ∩ U_{ab} = {0}` für alle `a ≠ b ⇔ V + U_{ab} = F_p⁴ ⇔ V^⊥ ∩ U_{ab}^⊥ = {0}`, also hat jedes `f ∈ V^⊥ ∖ {0}` höchstens eine verschiedene Nullstelle in `F_p`. Der fehlende Punkt `P∞ = (0,0,0,1)` liegt nicht in `S`, da auf jeder Sekante `x₀ = 0` genau `x₁ ≠ 0` erzwingt. **Hält.**
- **Satz A (§2), Fälle (a)–(c).** In (a) ist `B = (t−a)B′`; hat `B′` keinen Basispunkt, besitzt die zugehörige Grad-2-Abbildung (`p` ungerade) mindestens `(p−1)/2` geteilte rationale Fasern, von denen mindestens eine zwei von `a, ∞` verschiedene Punkte liefert (`p ≥ 7`, tatsächlich schon `p ≥ 5` für eine affine Nullstelle `≠ a`). Hat `B′` einen Basispunkt `b`, muss `b ∈ P¹(F_p)` sein, denn ein konjugiertes Paar `{b, b^p}` lässt nur einen eindimensionalen Raum quadratischer Formen übrig (kein Büschel). Analog in (b) mit Basispunkt `∞` (`≥ (p−3)/2 ≥ 2` rein affine geteilte Fasern für `p ≥ 7`, bei doppeltem Basispunkt `∞` genau `T∞ = {deg ≤ 1}`). In (c) erzwingt ein konjugiertes Paar `{ρ, ρ^p}` genau `B = q·{αt + β}` (imaginäre Sehne, sicher); ein dritter Basispunkt ist aus Dimensionsgründen unmöglich. Die Fälle (a)–(d) sind vollständig.
- **Satz A (§2), Fall (d).** Wegen `p > 3` ist die Grad-3-Abbildung `φ: P¹ → P¹` separabel. `C_φ = {(f₁(s)f₂(t) − f₁(t)f₂(s))/(s−t) = 0} ⊂ P¹ × P¹` hat Bigrad `(2,2)` und arithmetisches Geschlecht `p_a = 1`. Transitive Untergruppen von `S₃` sind nur `S₃` und `C₃`.
  - *Fall `S₃`:* Zweifache Transitivität macht `C_φ` über `F̄_p` irreduzibel (und separabel reduziert). **Prüfung auf Singularitäten:** Nach Riemann–Hurwitz (`Σ(e_x − 1) = 4`) hat `φ` entweder Profil `(2,2,2,2)` (`C_φ` glatt, `g = 1`) oder `(3,2,2)` (`C_φ` mit Knoten auf der Diagonale am dreifach verzweigten Punkt, `g = 0`). In beiden Fällen gilt Aubry–Perret `|C_φ(F_p)| ≥ p + 1 − 2p_a√p = p + 1 − 2√p` (für `g = 0` sogar `|C_φ(F_p)| ≥ p`). Abgezogen werden höchstens `4` Diagonalpunkte (Wronskian, Schnittzahl `(2,2)·(1,1) = 4`) und höchstens `2 + 2` Punkte mit `s = ∞` oder `t = ∞` (keine identische Verschwindung, da `φ` nicht konstant). Für `p ≥ 17` ist `p − 7 − 2√p ≥ 10 − 2√17 ≈ 1,75 > 0`. (Bei `p = 13`: `6 − 2√13 ≈ −1,21 < 0`, durch direkte Aufzählung abgedeckt.)
  - *Fall `C₃`:* Zahme zyklische Grad-3-Überlagerung ⇒ genau zwei total verzweigte Punkte `r₁, r₂ ∈ P¹(F̄_p)` mit `φ(r₁) ≠ φ(r₂)`. Im zerfallenden Fall (`r₁, r₂ ∈ P¹(F_p)`) ist `φ` über `F_p` zu `c·x³` äquivalent; bei `p ≡ 1 mod 3` gibt `(F_p^*)³` Fasern mit drei rationalen Punkten (mind. zwei affin), also unsicher. Im nicht zerfallenden Fall (`r₂ = r₁^p`) bildet die Cayley-Abbildung `x ↦ (x−r₁)/(x−r₁^p)` die Menge `P¹(F_p)` bijektiv auf `T = {z ∈ F_{p²}^* : z^{p+1} = 1}` ab; mit der analogen Abbildung `y ↦ (y−φ(r₁))/(y−φ(r₁)^p)` (zulässig wegen `φ(r₁) ≠ φ(r₂) = φ(r₁)^p`) wird `φ` zu `z ↦ λ z³` mit **`λ ∈ T`** (nicht notwendig `z ↦ z³` wie in 343 Z. 76; eine Umskalierung der Ziel-Cayley-Abbildung um `λ⁻¹ ∈ T` normalisiert `λ = 1`). Wegen `3 ∤ p + 1` ist dies bijektiv auf `T`, also sicher. Das Büschel `⟨(t−r₁)³, (t−r₁^p)³⟩ ∩ F_p[t]` bestimmt `{r₁, r₂}` eindeutig (kein weiteres Element ist ein reiner Kubus, da `p ≠ 3`).
- **Satz A, Ebenenschranke (§2, Z. 78).** `T∞ ⊂ π_u ⇔ deg f_u ≤ 1`; Sehne `q` in `π_u ⇔ q | f_u`; Achse in `π_u ⇔ div(f_u)` ist eine rationale Faser der Achse. Im Fall `p ≡ 1 mod 3` liegen die beiden nicht rationalen Wurzeln `ω z₀, ω² z₀` einer Faser `z³ = −λ^{p−1}` nicht in `T` (weil `(ω z₀)^{p+1} = ω² ≠ 1`) und bilden ein konjugiertes Paar (weil `ω ∈ F_p`, `(ω z₀)^p = ω z₀⁻¹ = (ω² z₀)⁻¹`). Doppelzählung `(p+1)(p²−p)/2` und Transitivität von `PGL(2,p)` (Stabilisator von `ρ` ist der Torus der Ordnung `p+1`, regulär auf `P¹(F_p)`) zeigen: jeder Divisor `x + {ρ, ρ^p}` liegt auf genau einer imaginären Achse. Die Aufzählung der freien Kubiken (`deg ≤ 1`; `q`, `(t−a)q`; irred. Kubik, `(t−a)²`, `(t−a)³`) ist erschöpfend. **Hält.**
- **Punktschranke (Zuordnung).** In Nachtrag 343 wird nirgends eine obere Schranke für sichere Geraden *durch einen Punkt* bewiesen (nur die Ebenenschranke `≤ 2`). Die Punktschranke `≤ 3` für `p ≡ 1 mod 3`, `p ≥ 19` beweist Astra in [Nachtrag 345](LEMMA_Z_HUERDE1_ASTRA.md) §3 (je zwei imaginäre Sehnen bzw. imaginäre Achsen sind nach Vandermonde windschief, dazu höchstens `T∞`); Nachtrag 351 Lemma D verschärft dies auf `≤ 2`. Die F1-Aussage „12 sichere Geraden, alle durch `P∞`“ bei `p = 11` (343 Z. 80, Handover Z. 283) ist **falsch** (s. u. Abschnitt 3).

#### 2. Nachtrag 351: Satz A′, Lemma D, Lemma Y und Astras §4 für alle `p ≥ 13`

- **Satz A′ (§2).** Die Fälle (a)–(c) und `S₃` in (d) sind unabhängig von `p mod 3` (`p ≥ 17` genügt; bei `p = 17` gibt es keine Weil-Lücke). Im Fall `C₃` zerfallend ist `x ↦ c·x³` bei `p ≡ 2 mod 3` (`3 ∤ p − 1`) bijektiv auf `P¹(F_p)`, also jede reelle Achse `A_{ab} = O_a ∩ O_b = ⟨ℓ_a³, ℓ_b³⟩` (`a ≠ b ∈ P¹(F_p)`, mit `O_∞ = {x₀ = 0}`, `ℓ_∞ = 1`) sicher; `C(p+1, 2) = (p²+p)/2` paarweise verschiedene Büschel (eindeutige Verzweigungsstellen). Im Fall `C₃` nicht zerfallend ist `z ↦ λ z³` (`λ ∈ T`, mit Quellen- und Ziel-Cayley-Abbildung) wegen `3 | p + 1` genau 3-zu-1 auf die Nebenklasse `λ T³` der Größe `(p+1)/3 ≥ 1`; jede dieser Fasern hat drei verschiedene rationale Punkte (mind. zwei affin), also sind imaginäre Achsen unsicher. Summe: `1 + (p²−p)/2 + (p²+p)/2 = p² + 1`. **Hält** (mit den gleichen Präzisionshinweisen zu Aubry–Perret und den zwei Cayley-Abbildungen wie bei Satz A).
- **Lemma D (§3).** `g_P(s) = −x₀s³ + 3x₁s² − 3x₂s + x₃` (Nullstelle `∞ ⇔ x₀ = 0`; `g_P ≠ 0` für `P ≠ 0` wegen `p > 3`; `g_{k_a} = −ℓ_a³`).
  - (1) Zwei imaginäre Sehnen sind windschief (4 unabhängige Kurvenpunkte über `F_{p²}`). Hält.
  - (2) Reelle Achsen durch `P`: genau `C(ρ, 2)`; imaginäre Achsen (`p ≡ 1 mod 3`): höchstens eine, genau bei konjugiertem Nullstellenpaar von `g_P`. Hält.
  - (3) `P ∈ T∞ = {x₀ = x₁ = 0} ⇒ g_P = −3x₂s + x₃`, also `∞` mindestens doppelte Nullstelle. Hält.
  - (4) Schranken `≤ 4` (`p ≡ 2 mod 3`) und `≤ 2` (`p ≡ 1 mod 3`). Hält.
  - (5) Jeder rationale Punkt auf der imaginären Sehne zu `{ρ₀, ρ₀^p}` hat die Form `P = λ k_{ρ₀} + λ^p k_{ρ₀^p}` (`λ ∈ F_{p²}^*/F_p^*`), und `g_P(s) = 0 ⇔ ((s−ρ₀)/(s−ρ₀^p))³ = −λ^{p−1} ∈ T`. Da `λ ↦ λ^{p−1}` eine Bijektion `F_{p²}^*/F_p^* → T` ist und `−1 = (−1)³ ∈ T³`, haben genau `(p+1)/3` Punkte jeder Sehne `ρ = 3` (und die übrigen `2(p+1)/3` haben `ρ = 0`). Zusammen `(p²−p)/2 · (p+1)/3 = C(p+1, 3)` verschiedene Punkte. Umgekehrt bestimmt jedes Tripel `{a, b, c} ⊂ P¹(F_p)` genau einen Punkt `O_a ∩ O_b ∩ O_c` (Vandermonde, `p > 3`, auch mit `ℓ_∞³ = 1`), und das Tripel ist die Nullstellenmenge von `g_P`. Also sind dies *alle* Punkte mit `ρ = 3`; keiner liegt auf `T∞`, jeder trägt genau `1 + 3 = 4` sichere Geraden. **Hält.**
  - *Zusätzliche Begründung für das Fehlen der `3`:* `T∞` trifft **keine** imaginäre Sehne, denn `P = λ k_{ρ₀} + λ^p k_{ρ₀^p}` mit `x₀ = x₁ = 0` gibt `λ + λ^p = 0` und `λ ρ₀ + λ^p ρ₀^p = 0`, was wegen `ρ₀ ≠ ρ₀^p` nur `λ = 0` zulässt. Damit tragen Punkte auf `T∞` bei `p ≡ 2 mod 3` höchstens `1 + 0 + 1 = 2` sichere Geraden (`1` bei `P∞`, `2` bei den `p` übrigen Punkten), und `3` tritt für **alle** `p ≡ 2 mod 3` nie auf (nicht nur rechnerisch).
- **Lemma Y (§4).** Annahme: `Y` (`p` *verschiedene* Punkte in `AG(d,p)`) nicht kollinear, `≤ N` Richtungen. Jede Gerade `g` mit `k ≥ 2` Punkten aus `Y` hat einen Außenpunkt `z ∈ Y`; die `k` Richtungen von `z` nach `Y ∩ g` und die Richtung von `g` sind `k + 1` verschiedene Richtungen, also `k ≤ N − 1`. Für `N ≤ 2` ist das sofort widersprüchlich (`k ≥ 2`). Für `N ≥ 3` zerlegen die Geraden durch ein `y ∈ Y` die `p − 1` übrigen Punkte in Klassen der Größe `k − 1 ≤ N − 2`; verschiedene Geraden durch `y` haben verschiedene Richtungen, also `(p−1)/(N−2) ≤ N`, gegen `N(N−2) < p − 1`. **Hält.** (Nebenbemerkung zu Z. 102: Die Vergleichsschranke `N < (p+3)/2` aus 347 ist für `N = 4` bereits ab `p ≥ 7` erfüllt, nicht erst ab `p ≥ 11`; beide greifen für `p ≥ 11`.)
- **Trägt §4 von Astra für alle `p ≥ 13`?** Ich habe jedes Vorkommen von `p mod 3` in [LEMMA_Z_HUERDE1_ASTRA.md](LEMMA_Z_HUERDE1_ASTRA.md) geprüft; die 8 Stellen in 351 §5 sind vollständig:
  - §§1, 2 (Lemma T): nutzen `p mod 3` nirgends. Meine eigene Vollauszählung in `H₀` bestätigt `min (5)` vs. Budget `(4)` für `p = 11, 13, 17, 19, 23, 29, 31` (`p = 11`: `1122 < 1232`, `T` schließt nicht; ab `p = 13` immer `min > Budget`), dazu die grobe Schranke `(p−1)p(p²−1)/32 > p²(p−1) + 2p` für alle 292 Primzahlen `37 ≤ p < 2000`.
  - §3 (Literaturinput Z, Richtungsgrenze): jede Primzahl.
  - §3 „höchstens drei sichere Geraden je Punkt“ → §4 (`Y` kollinear): **einzige** mathematische Benutzung von `p ≡ 1 mod 3`. Bei `p ≡ 2 mod 3`, `p ≥ 17` (`p = 13` ist `1 mod 3`, also gibt es keine Weil-Lücke für `p ≥ 13`) ersetzt Lemma D (`N ≤ 4`) + Lemma Y (`4·2 = 8 < p − 1` ab `p ≥ 11`) das Dreiecksargument exakt. Die Hebung von Richtungen von `Y = W/⟨v⟩` zu sicheren Geraden durch `[v]` nutzt nur `δ = 0` und `W + ⟨v⟩ = W`.
  - §§5–7 (`δ = 1`): nutzen `p mod 3` nirgends (nur `p ≥ 7`, Lemma T und Z). Die Codeform und `P = Σ_{w∈W} w` (wegen `Σ_{x+V} w = p²x + pΣ_{v∈V} v = 0`) tragen ebenso.
  - **Ergebnis:** **Hält** (Belegart C, weiter unter Literaturinput Z: Deng–Li–Zhang arXiv:2611.11414v1 und Sziklai arXiv:2611.12153v1, Nov. 2026, unbegutachtet, KI-Beteiligung Astra bzw. Astra und Claude Opus 5.5, hier nicht nachbewiesen). Bei `p = 11` bleibt Satz H offen (Lemma T schließt nicht).

#### 3. Korollar R₄\* bei `p ≡ 2 mod 3` und Hürde 2 (`x₀ = 0`)

- **Lemma E (351 §6.1).** Für `f ∈ ⟨ℓ_a³, ℓ_b³⟩ ∩ ⟨ℓ_c³, ℓ_d³⟩` mit `{a,b} ≠ {c,d}` erzwingt die lineare Unabhängigkeit von 3 bzw. 4 Kuben (`p > 3`, Vandermonde), dass `f` ein Kubus ist. Ist `f = ℓ_a³`, enthält `π_u` genau die `p` Achsen `A_{ab}` (`b ≠ a`), keine Sehne, und `T∞` genau bei `a = ∞` (`O_∞ = {x₀ = 0}`). Sonst (`f_u` kein Kubus): für `deg ≤ 1` ist `f_u = c(t−a)` (Doppelnullstelle `∞`, keine Achse da `αℓ_b³ + βℓ_c³` für `αβ ≠ 0` und `p ≠ 3` drei verschiedene Wurzeln über `F̄_p` hat), also `r = 1`; für `deg ≥ 2` höchstens eine Sehne und eine Achse, also `r ≤ 2`. **Hält.**
- **Korollar R₄\* bei `p ≡ 2 mod 3` (351 §6.2).** `|W ∖ Π| ≤ p − 2 − δ` liefert mit Satz E₄ (338 §2.4, Belegart C): `r′ ≤ δ`, `π∞` frei, `W₀ = W ∩ Π` ist A3-Schicht mit `δ₀ = δ − r′`, `τ_W ≤ r′ + τ_{A3}(W₀)`.
  - *Fall `π∞ = O_a`, `a ∈ F_p`:* Da `k_a ∈ O_a`, gibt E₄ (5) `r′ = δ`, `τ_W = δ` und `W₀` exakt im A3-Sinn (ohne Z). Wegen E₄ (2) ist `H₀ ∩ U_L = ⟨d_L⟩`, also ist `W₀` konfliktfrei in `F_p⁴` und bei `|W₀| = p²` eine exakte W-Schicht. Satz H (`δ = 0`, unter Literaturinput Z) gibt `W₀ = σ₀` als sichere 2-Fläche mit `|W ∖ σ₀| = δ`.
  - *Fall `π∞` frei, keine Schmiegebene:* Lemma E gibt `r(π∞) ≤ 2`, und `d = |D|` ist `C(p,2)` (ohne Spalte in `π∞`) bzw. `C(p−1,2) + 1` (mit Spalte in `π∞`, keine 4 Kurvenpunkte komplanar). Satz B (343 §3) ist anwendbar — ich habe (1)–(4) und (C0)–(C2) im Handbeweis nachvollzogen (kleine Notiz: in 343 Z. 106 steht `R = |W₀ ∖ σ₀| ≤ δ₀ + X/(pS₀)`, schlüssig mit Z. 114) und (C0)–(C2) exakt rational für alle `11 ≤ p < 200` (444 Fälle) bestätigt. Es folgen `r(π∞) ≥ 1`, `σ₀ ⊂ W₀`, `τ_{A3}(W₀) = δ₀`, also `τ_W = δ` und `|W ∖ σ₀| = δ`. **Hält** (Belegart C, unter E₄ und — für `W₀ = σ₀` im Fall `π∞ = O_a` — Z).
- **Hürde 2 (`x₀ = 0`).** Offen für R₄\* bei `p ≡ 2 mod 3` ist genau `π∞ = O_∞ = {x₀ = 0}`, `δ ≥ 2`, `δ₀ = δ − r′ ≥ 1` (ab `p ≥ 17`, da `δ ≤ √p/2`). Die `p + 1` sicheren Geraden darin sind `T∞` (`x₁ = 0`, Linienkoordinaten `[1, 0, 0]`) und `O_∞ ∩ O_a` (`3a²x₁ − 3ax₂ + x₃ = 0`, `[3a², −3a, 1]`). Alle `p + 1` erfüllen die nicht entartete duale Kegelschnittgleichung `Y² = 3XZ` (`p > 3`), sind also die `p + 1` Tangenten des Kegelschnitts `3x₂² = 4x₁x₃` (Diskriminante von `g_P(s)` bei `x₀ = 0`: `9x₂² − 12x₁x₃`). Durch jeden Punkt von `x₀ = 0` gehen `0`, `1` oder `2` davon, durch `P∞ = (0,0,0,1)` nur `T∞`. Das berichtigt 343 F1/Handover.
  - **Korrektur zur Benennung:** „Hürde 2“ wird in [Nachtrag 338](LEMMA_Z_KORANG4_OPUS.md) §3.2 für `(Eb_β)` bei schmalen Fernlinien (`max_m |D ∩ m| = (p+1)/2`) und in [Nachtrag 351](LEMMA_Z_HUERDE1_ALLE_P_OPUS.md) §6.3 für einen Ersatz von Satz B bei `r = p + 1` Tangenten eines Kegelschnitts verwendet. Beide betreffen dieselbe Fernebene `x₀ = 0` (`|D ∩ m| = 0` sind genau die `p + 1` sicheren Geraden), verlangen aber verschiedene Sätze; eine Trennung (z. B. Hürde 2a / 2b) vermeidet Missverständnisse.

---

### Unabhängige Rechnung (`p = 11, 13, 17, 19, 23`)

Eigener Python-Code (Standardbibliothek, ohne Nutzung von `scripts/fernziel/`) prüft für jedes `p ∈ {11, 13, 17, 19, 23}` **beide** Definitionen aus 343 §1 vollständig auf allen `(p²+1)(p²+p+1)` Geraden (2×4-RREF über 6 Schubert-Zellen):
1. **Primal:** Direkter Schnitttest jeder Geraden `ℓ` gegen `S = ⋃_{a≠b} k_a k_b`.
2. **Dual:** Prüfung jedes Formenbüschels `B` auf `≤ 1` affine Nullstelle je Element, dann Abgleich `B^⊥` mit (1).
3. **Klassenabgleich:** Explizite Konstruktion von `T∞`, imaginären Sehnen (`q` irred.), reellen Achsen (`O_a ∩ O_b`) und imaginären Achsen (`Re/Im((t−θ)³)` über `F_{p²}`); Gleichheit als Mengen.
4. **Punkte und Ebenen:** Exakte Verteilung je Punkt von `PG(3,p)`, Abgleich mit der Formel aus Lemma D an **jedem** Punkt, Windschiefe (`T∞` ∩ imag. Sehne = `∅`), freie Ebenen (Satz A / Lemma E) sowie für `p ≡ 2 mod 3` die Kegelschnitt-Inzidenzverteilung in `x₀ = 0` (`Y² = 3XZ`, `9x₂² − 12x₁x₃`).

| `p` | `p mod 3` | Geraden | sicher | `T∞` | imag. Sehnen | reelle Achsen | imag. Achsen | sporad. | max. je Punkt | Verteilung je Punkt (`#sichere: #Punkte`) | `r(x₀=0)` |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| 11 | 2 | 16 226 | 122 | 1 | 55 | 66 | 0 | 0 | 4 | `0: 671, 1: 562, 2: 11, 4: 220` | 12 |
| 13 | 1 | 31 110 | 157 | 1 | 78 | 0 | 78 | 0 | 2 | `0: 1274, 1: 14, 2: 1092` | 1 |
| 17 | 2 | 89 030 | 290 | 1 | 136 | 153 | 0 | 0 | 4 | `0: 2465, 1: 1922, 2: 17, 4: 816` | 18 |
| 19 | 1 | 137 922 | 343 | 1 | 171 | 0 | 171 | 0 | 2 | `0: 3800, 1: 20, 2: 3420` | 1 |
| 23 | 2 | 293 090 | 530 | 1 | 253 | 276 | 0 | 0 | 4 | `0: 6095, 1: 4578, 2: 23, 4: 2024` | 24 |

In allen 5 Fällen: `primal == dual == Klassen` (0 sporadische, 0 fehlende), Lemma D an jedem Punkt exakt, `T∞` meidet alle imaginären Sehnen. Ebene `x₀ = 0` für `p = 11, 17, 23`: `P∞` hat `1` sichere Gerade; Tangentenverteilung `(0 / 1 / 2)` = `55/12/66`, `136/18/153`, `253/24/276` (jeweils `p(p−1)/2`, `p+1`, `p(p+1)/2`); freie Ebenen `p = 11, 17, 23`: `{0, 1, 2, p, p+1}` mit `p`-mal `r = p` und `1`-mal `r = p + 1`.

**Zusatzprüfung (`verify_lemma_t_satz_b.py`):** Lemma-T-Bilanz (direkte Aufzählung in `H₀` = Formel (5) vs. Budget (4)) für `p = 11, 13, 17, 19, 23, 29, 31`: `1122/1232` (nein), `2106/2054`, `6256/4658`, `8892/6536`, `19734/11684`, `52200/23606`, `68820/28892` (je ja); grobe Schranke `(p−1)p(p²−1)/32 > p²(p−1)+2p` für alle 292 Primzahlen `37 ≤ p < 2000` OK; Satz B (C0)–(C2) exakt rational für `11 ≤ p < 200` (444 Fälle) OK; Lemma Y-Schwelle `N = 2, 3, 4` ab `p = 3, 5, 11`.

**Nicht geprüft:** Aubry–Perret, Klassifikation der Monodromie in Grad 3, die Beweise der beiden Preprints zu Literaturinput Z sowie Satz E₄ (Nachtrag 338).

**Reproduktion:** `bash scripts/fernziel/gegenlese_normkurve_sicher_helium/run_all.sh` (Standardbibliothek, deterministisch, ca. 12 s) prüft `SHA256SUMS` und vergleicht ohne Zeiten gegen `reference.txt` (SHA-256 `87f82fa797dc23af3a622bb3cfa23c208b4afa64663d3b90a5a97bbf39a190dd`).

---

## Teil 2: Was sich ergibt (vermutet, nicht ausgeführt)

1. **Vollständige Punktstruktur der sicheren Geraden.** Bei `p ≡ 1 mod 3` scheinen die `(p²−p)/2` imaginären Sehnen und die `(p²−p)/2` imaginären Achsen exakt dieselben `(p³−p)/2` Punkte zu überdecken (jeder dieser Punkte liegt auf genau einer Sehne und einer Achse; die `p + 1` Punkte mit `1` sind `T∞`). Bei `p ≡ 2 mod 3` scheinen die verbleibenden `p²` Punkte außerhalb von `T∞` und außerhalb der imaginären Sehnen jeweils genau eine reelle Achse zu tragen (`1: 1 + 2(p²−p)(p+1)/6 + p²`).
2. **Duale Kegelschnitt-Bündelung für Hürde 2 (`x₀ = 0`, `p ≡ 2 mod 3`).** Im Fourier-Raum der Ebene `x₀ = 0` konzentriert sich die Energie `T − X` auf die `p + 1` Punkte des dualen Kegelschnitts `Y² = 3XZ` statt auf höchstens zwei Punkte. Eine Paarzählung analog zu Satz B (C2) über alle `C(p+1, 2)` Schnittpunkte (Tangentenpaare) oder eine Kegelschnitt-Inzidenzschranke könnte eine Variante von Satz B für `δ ≥ 2` liefern.
3. **Abnahme / Register nach diesem PR.** Sobald diese Gegenlese abgenommen ist, ließe sich `THEOREMS` Nr. 435 auf alle Primzahlen `p ≥ 13` erweitern (mit Trennung des Achsentypus nach `p mod 3` sowie explizitem Verweis auf Literaturinput Z und die beiden Teilpflichten Hürde 2a/2b).

## HANDOVER

```
HANDOVER
branch:      helium/gegenlese-normkurve-sicher (von main @ 4a6e7d8)
commit:      siehe git log (Dokument + Skriptordner)
target:      Gegenlese Nachtraege 343 (Satz A) und 351 (Satz A', D, Y, E, R4*, Huerde 2, Astra §4)
live_record: keiner (Gegenlese Theorie)
run_log -3:  2026-12-29 LEMMA-Z-HUERDE1-ALLE-P | 2026-12-29 LEMMA-Z-ALLGEMEIN2 | 2026-12-29 LEMMA-Z-SYMBOLTRANSPORT
gate_status: sha256sum -c verifiers/SHA256SUMS 3/3 OK; git diff main -- verifiers/ leer; ca_verify nicht gebaut (kein Array)
files:       1 Dokument neu (docs/fernziel/GEGENLESE_NORMKURVE_SICHER_HELIUM.md), 1 Ordner neu
             (scripts/fernziel/gegenlese_normkurve_sicher_helium/: 2 .py, run_all.sh, reference.txt, SHA256SUMS)
             / 0 geaendert / geschuetzte Pfade: leer
deviations:  RUN_LOG/THEOREMS/STATUS nicht angefasst (Auftrag). test_verifiers.py nicht gruen mangels
             kompiliertem verifiers/ca_verify (kein Array-Lauf). Budget: ca. 1 min Erstlauf, 12 s Repro.
unverified:  Aubry-Perret, Monodromie Grad 3, Preprints zu Literaturinput Z, Satz E4 (338);
             Handbeweise C in 343/345/351 nur gelesen; Rechnungen C nur p = 11, 13, 17, 19, 23 (T bis 31/2000, B bis 200).
repro:       bash scripts/fernziel/gegenlese_normkurve_sicher_helium/run_all.sh -> "OK: Ausgabe stimmt mit reference.txt ueberein"
             reference.txt SHA-256 87f82fa797dc23af3a622bb3cfa23c208b4afa64663d3b90a5a97bbf39a190dd
decision_question:
  A) THEOREMS Nr. 435 auf alle Primzahlen p >= 13 erweitern (unter Z) und Huerde 2a/2b trennen; Vorhersage: haelt; Tabellenwert entfaellt.
  B) Ersatz fuer Satz B (C2) bei r = p+1 Kegelschnitt-Tangenten in x0 = 0 (delta >= 2, p = 2 mod 3) verfolgen; Vorhersage: offen; Tabellenwert entfaellt.
```
