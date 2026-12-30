Außerhalb der Stufen, Gegenlese, kein Status.

# Gebündelte Gegenlese: Korang-3-Endkern (Nachtrag 363) und Korang-4-δ=2-Teilsatz (Nachtrag 366)

30.12.2026 · Helium (andere Modellfamilie als Autor Claude Opus / Anthropic) · Lesestand `main @ 1d001dc`. Gegenstand:
- **Teil A:** [LEMMA_Z_ENDKERN_OPUS.md](LEMMA_Z_ENDKERN_OPUS.md) (Nachtrag 363, Lemma Z, Korang 3; Kontext: `THEOREMS` Nr. 423, 426, 431).
- **Teil B:** [LEMMA_Z_KORANG4_DELTA2_OPUS.md](LEMMA_Z_KORANG4_DELTA2_OPUS.md) (Nachtrag 366, Lemma Z, Korang 4, δ = 2; Kontext: `THEOREMS` Nr. 435, [LEMMA_Z_HUERDE1_ASTRA.md](LEMMA_Z_HUERDE1_ASTRA.md)).

Eigene unabhängige Nachrechnung (kein Rückgriff auf `scripts/fernziel/`): [`scripts/fernziel/gegenlese_endkern_delta2_helium/`](../../scripts/fernziel/gegenlese_endkern_delta2_helium/). `RUN_LOG`, `THEOREMS` und `STATUS` nicht angefasst.

---

## Teil A — Lemma Z, Korang 3: Endkern (`LEMMA_Z_ENDKERN_OPUS.md`, Nachtrag 363)

### Urteil (zuerst und vollständig)

| Aussage | Fundstelle | Urteil | Kern der Begründung |
|---|---|---|---|
| **Lemma A** (Autarkie der Komponenten) | §2.1 | **hält** | Zu `ρ_D(z)` tragen nur Geraden mit `|Λ ∩ D| ≥ 3` bei; jeder ihrer Punkte liegt mit `z` in einem Dreier, also in derselben Komponente `Γ`. Daher `Λ ∩ D = Λ ∩ Γ` und `ρ_D(z) = ρ_Γ(z)`. Für `ε < 1` überleben keine isolierten Punkte, jede Komponente von `C_ε` ist Fixpunkt. |
| **Lemma 1K** (eine Komponente von `D_U`) | §2.2 | **hält** | Für `η < 1/4` und großes `p` sichern `|U| − 3 − 3ηp > 0` (im Beweis konservativer `−4`) und `|U| − 2 − 2ηp > 0` den gemeinsamen sicheren Partner `w ∈ U`. Bei `w ∉ ab` sind `[b−a], [w−a], [w−b]` drei verschiedene kollineare Punkte in `D_U`. Alle sicheren Richtungen an `a` liegen in einem `Γ(a)`, und `Γ(a) = Γ(w) = Γ(a′)`. |
| **Doppeldreier** (kleinste nichtkollineare Komponente) und Beispiele | §2.3 | **hält** | Erste Richtungsänderung längs eines Dreierwegs liefert zwei Dreier auf verschiedenen Geraden mit genau einem gemeinsamen Punkt (5 Punkte); nach dem Kopplungslemma (Nr. 431) ist mindestens eine Gerade Tangente. Beide Beispiele (`p = 11`, `p = 19`) projektiv exakt bestätigt. |
| **Mindestgröße nichtkollinearer Komponenten im iterativen Kern** (**Lemma S**: `|Γ| ≥ 2 + 2√((1−ε)p)`) | §2.3 | **hält mit Korrektur** | Beweis trägt, sogar strikt (`>`), und das Kreuz ist bis auf `O(1)` scharf (`|Kreuz| = 2s − 1 ≈ 2 + 2√θ`). Präzisierung: vorausgesetzt ist stillschweigend `θ ≥ 0` (für `C_ε` mit `ε ∈ (0,1)` erfüllt), und die Summe in `ρ_Γ(w)` ist auf schwere Geraden `s_Λ ≥ 3` einzuschränken, damit `s_Λ − 2 > 0` vor dem Einsetzen in die disjunkten Mengen `Λ ∩ (Γ ∖ (ℓ ∪ {w}))` gilt. |
| **Satz BH** (beschränkte Kopplung `h₀ ≤ p^{1/8}/2 ⇒ τ_W = d`) inkl. Büschellemma (§3.1) und Lemma G (§3.2) | §3 | **hält** | Vollständig nachvollzogen: Markov liefert `|W ∖ G| ≤ 12B_d p^{0,995}`, `G ⊂ U` ab `p₀(d, ε)`; Lemma G nutzt Lemma X (und Tangentenfassung; Sekanten sind kernfrei) für `|W ∩ m| ≤ (p−1)/2 + ηp` (das `+1` ist überflüssig, unschädlich). Fall A liefert `L₁ ∪ L₂` mit `≤ 2h₀² + 3 ≤ 2h₀² + 4` Geraden durch `a` und `|X₁ ∪ X₂| ≤ 4λ√p + |W ∖ U| ≤ 6λ√p + O(√p)`. Fall B1 (`L′(a₁) ∩ L′(a₂)`) liefert `≤ h₀⁴ + 6λ√p + O(√p)`, Fall B2 (`L(a) ∩ L(a′)`) liefert `≤ h₁² + 12λ√p + O(√p)` außerhalb `aa′`. Mit `4h₀⁴ ≤ √p/4` greift Satz E für `p ≥ p₀(d, ε)`. |
| **Satz R** (Restklasse mit Sternpunkt, inkl. §3.4 Doppelschwer) | §2.4, §3.4 | **hält** | Alle drei Punkte folgen lückenlos: (1) aus KH und Lemma 1K (plus Satz E gegen kollineares `D_U`); (2) im Büschellemma (§3.1) liegen alle drei Richtungen tatsächlich in `D_U` (nicht nur in `C_ε`), also liefert Satz E mindestens zwei schwere `D_U`-Geraden, nach Kopplungslemma mindestens eine Tangente; (3) Kontraposition von Satz BH liefert `z* ∈ C_ε` mit `> p^{1/8}/2` schweren `C_ε`-Geraden; im Graphchart von `z*` bleiben nach Abzug von `ℓ_{z*}` mehr als `p^{1/8}/2 − 1` Vertikalen mit je `≥ 2` affinen Nuklei, also Berührordnung `r ≥ 3` (geprüft gegen [LEMMA_Z_ST_STERN_RESTFALL_DOT.md](LEMMA_Z_ST_STERN_RESTFALL_DOT.md) §7: `|Z_aff ∩ (x=a)| ≤ r − 1`). |
| **Satz N** (`p = 11, 13` vollständig; `p = 17, 19` Stichproben; `p = 7` Gegenprobe) | §5 | **hält** (vollständig für `p = 7, 11, 13`; Stichprobe für `p = 17, 19`) | Normierung TT/TI ist vollständig für alle nicht kollinearen `K` mit Doppeldreier (affine Stabilisatoren `(x,y) ↦ (αx+β, γy+δx+ε)`). Eigene C99-Rückverfolgung + projektive Python-Auswertung bestätigt `p = 7, 11, 13` **exakt**: `10/4`, `14/4`, `68/56` (linear = `p − 1`), alle `|Z| ≤ 6` (`p = 11, 13`), `heavy ∈ {(3,3), (3,3,3)}`, `max_deg ≤ 2`, `max_rho ≤ 4`, alle fünf `C_ε` ohne nichtkollineare Komponente (`p = 7`: `|Z| = 7`, `C_{3/4}` mit 6-Punkt-Dreieckskomponente). Zweiter Python-Suchweg stimmt für `p = 7, 11` mengengenau überein; Vollauszählung aller `7⁵ = 16 807` Graphen bei `p = 7` ergibt `588`. Stichproben bei `p = 17, 19` ohne Abweichung. |

Kein Fehler gefunden, der Satz BH, Satz R, Lemma S oder Satz N umwirft. Die einzige Korrektur in Teil A ist die explizite Präzisierung (`θ ≥ 0`, Summe über `s_Λ ≥ 3`) im Beweis von Lemma S.

### Detailhinweise und eigene Nachrechnung (Teil A)

1. **Prüfung der Beweisdetails von Satz BH (§3).**
   - *Fall A:* `(Ebene(a,b,b′) ∪ L₁) ∩ (Ebene(a,b,b″) ∪ L₂)`: Jeder Schnittpunkt liegt entweder in `L₁`, in `L₂` oder in `Ebene(a,b,b′) ∩ Ebene(a,b,b″) = ab ⊂ L₁ ∩ L₂`. Damit genügt sogar `|L₁ ∪ L₂| ≤ (h₀² + 2) + (h₀² + 2) − 1 = 2h₀² + 3 ≤ 2h₀² + 4`. Da `W ∖ U` in beiden `X_i` vorkommt, gilt `|X₁ ∪ X₂| ≤ 4λ√p + |W ∖ U| ≤ 6λ√p + O(√p)`.
   - *Fall B1:* Für `a ∈ G` mit `S_a ⊂ Π` (`a ∈ Π`) gilt `W ∖ Π ⊂ (W ∖ G) ∪ N_conflict(a)`, also `|W ∖ Π| ≤ |W ∖ G| + λ√p = o(p)` ohne zusätzliches `+1`. Wegen `η = ε/8 < 1/8` ist `(p−1)/2 + ηp + 1 < (5/8)p + 1 < p − o(p)`, sodass `S_{a₁} ∩ Π` nicht auf einer Geraden liegt (sonst `U ⊂ m` und Satz E sofort). Die Geraden `L′(a₁)` und `L′(a₂)` liegen nicht in `Π`, können also nicht übereinstimmen (ihre Verbindung wäre `a₁a₂ ⊂ Π`), daher `|L′(a₁) ∩ L′(a₂)| ≤ h₀⁴`.
   - *Fall B2:* Für zwei verschiedene `a, a′ ∈ G` ist `ℓ = ℓ′` nur für `ℓ = aa′` möglich; alle anderen Paare liefern höchstens einen Punkt. Mit `h₁ ≤ 2h₀² + 4` folgt `h₁² ≤ 4h₀⁴ + 16h₀² + 16 ≤ √p/4 + 4p^{1/4} + 16`. Zusammen mit `12p^{0,505} + O(√p)` gilt `r + d ≤ t = ⌊p^{0,51}⌋` ab `p₀(d, ε)`.
   - *Einordnung von Nr. 431 §1.2:* Kollineare Komponenten erlauben höchstens `h₀ = 1` schwere Gerade je Punkt; für `p ≥ 256` ist `1 ≤ p^{1/8}/2`, kleinere `p` absorbiert `p₀(d, ε)`.
   - *Nicht nachgeprüft:* Die Eingänge P, E, KH, Lemma X und das Kopplungslemma wurden als Belegart **B** aus `THEOREMS` Nr. 423, 426, 431 übernommen (die Definition der Berührordnung `r` und `|Z_aff ∩ (x=a)| ≤ r − 1` wurde in [LEMMA_Z_ST_STERN_RESTFALL_DOT.md](LEMMA_Z_ST_STERN_RESTFALL_DOT.md) §7 direkt gegengelesen).

2. **Eigene Nachrechnung (`teil_a_doppeldreier.c` + `teil_a_analyse.py`).**
   - *Konkrete Beispiele:* `p = 11` (§2.3) und `p = 19` (§2.3) ergeben projektiv exakt die angegebenen 5-Punkt-Mengen `Z`, `heavy = [3, 3]`, `max_deg = 2`, `max_rho = 4`. Das `p = 13`-Dreieck (§5.2) ergibt `|Z| = 6`, `heavy = [3, 3, 3]`, `max_deg = 2`, `max_rho = 4`. Alle fünf `C_ε` (`1/10, 1/4, 1/2, 3/4, 1−2/p`) haben keine nichtkollinearen Komponenten.
   - *Lemma S / Kreuz:* Für `θ ∈ {2, 6, 12, 20, 50, 100}` liegt das kleinste Kreuz mit `(s−1)(s−2) > θ` bei `7, 9, 11, 13, 17, 23` und damit `0,858` bis `2,172` über `2 + 2√θ`.
   - *Satz N vollständig (`p = 7, 11, 13`):*
     - `p = 7`: TT 1 062 Knoten (79 Lös.), TI 199 Knoten (25 Lös.); vereinigt 10 verschieden, 6 linear, 4 nichtlinear, Python-Gegenprobe identisch; `|Z| = [7]`, `heavy = [(3,3,3)]`, `max_deg = 2`, `max_rho = 4`, `C_{3/4}` nichtkollinear in allen 4 Fällen (Komponentengröße 6). Vollauszählung `7⁵ = 16 807`: `1` linear, `588` nichtlinear mit Doppeldreier = `588` mit nichtkollinearer 6-Punkt-Komponente in `C_{3/4}`.
     - `p = 11`: TT 103 938 Knoten (409 Lös.), TI 7 014 Knoten (81 Lös.); vereinigt 14 verschieden, 10 linear, 4 nichtlinear, Python-Gegenprobe identisch; `|Z| = [5]`, `heavy = [(3,3)]`, `max_deg = 2`, `max_rho = 4`, alle `C_ε` ohne nichtkollineare Komponente.
     - `p = 13`: TT 1 137 068 Knoten (778 Lös.), TI 55 862 Knoten (125 Lös.); vereinigt 68 verschieden, 12 linear, 56 nichtlinear; `|Z| ∈ {5, 6}`, `heavy ∈ {(3,3), (3,3,3)}`, `max_deg = 2`, `max_rho = 4`, alle `C_ε` ohne nichtkollineare Komponente.
   - *Stichproben (`p = 17, 19`):*
     - `p = 17`: TI komplett (`b2 = 2..16`, 5 342 117 Knoten, 225 Lös., 0 nichtlinear — entspricht genau `15 × 15` linearen `f(x) = mx`); TT vier Scheiben `(b2, b3) ∈ {(2,1), (2,5), (5,2), (9,4)}` (zusammen 5 130 098 Knoten, 52 Lös., 0 nichtlinear). Die 20 nichtlinearen Lösungen bei `p = 17` liegen also außerhalb dieser Scheiben und wurden nicht neu aufgefunden.
     - `p = 19`: TI Scheibe `b2 = 2..6` (18 718 762 Knoten, 91 Lös., **6 nichtlinear**); TT Scheiben `(2,1)` und `(3,4)` (zusammen 30 682 230 Knoten, 35 Lös., **4 nichtlinear**). Alle 10 nichtlinearen Lösungen haben `|Z| = 5`, `heavy = [(3,3)]`, `max_deg = 2`, `max_rho = 4` und kein nichtkollineares `C_ε`.
   - *Hinweis zur Reichweite von Satz N:* Für `p = 17, 19` wurden hier nur Stichproben gerechnet (Auftrag); der vollständige rechnerische Beleg von Satz N für `p = 17, 19` stützt sich weiterhin auf Opus' Lauf (`lemma_z_endkern`).

---

## Teil B — Lemma Z, Korang 4, δ = 2 (`LEMMA_Z_KORANG4_DELTA2_OPUS.md`, Nachtrag 366)

### Urteil (zuerst und vollständig)

| Aussage | Fundstelle | Urteil | Kern der Begründung |
|---|---|---|---|
| **Lemma Q** (`p ≥ 7`: `rank Q|_{U_ab^⊥} ≤ 1 ∀ab ⇒ rank Q ≤ 1`) | §2 | **hält** | Spaltenschritt über dualen Kegelschnitt `C_a` (Bézout: `p − 1 ≥ 6 > 4`), Berührrichtung `k_b′`, Hermite-Unabhängigkeit `[k_a, k_b, k_a′, k_b′]` (für alle `C(p,2)` Paare bei `p = 5..19` zusätzlich gerechnet), global `rank Q ≤ 3` und Ausschluss von Rang 3 (4 Hyperebenen) bzw. Rang 2 (3 Spalten). Bei `p = 7` vollständig bestätigt (`2401 = 7⁴`, nur Rang `≤ 1`); Gegenbeispiel bei `p = 5` bestätigt (`745`, davon `120` vom Rang 3). Spaltenschritt bei `p = 7, 11, 13` bestätigt (`p³ + p − 1`, kein Rang 2, alle Rang-3-Formen mit Berührrichtung `k_b′`). |
| **Satz Z₂** (Zerfall bei `δ = 2`, `p ≥ 7`: `G = (T − u(z₁))(T − u(z₂))` mit rationalen `z_i`) | §2 | **hält** | Lokal folgt `R = (T^{p²}−T^p)G` auf `U_ab^⊥` schon für `p ≥ 3` (weil `p + 2 < p²`), Vergleich der Koeffizienten von `T^{p²+1}, T^{p²}` gibt `Q|_{U_ab^⊥} = (ū(x_ab))²` nach Zentrierung. Aus Lemma Q folgt `Q = λy²` mit rationalem `y`; Auswerten auf `U_ab^⊥` mit `y ∉ U_ab` (existiert wegen `⋂ U_ab = 0`) erzwingt `λ = κ²`. Eindeutigkeit und Überschuss-Multimenge `{z̄₁, z̄₂}` folgen aus der Faktorialität von `F_p[u][T]` bzw. `F_p[U_ab^⊥][T]`. |
| **Satz H₂ (Teil)** (`p ≥ 13`, Punkte 1–3, plus Folgerung aus `R₄*`) | §3 | **hält** (unter Literaturinput Z) | Fall (A) reduziert auf Satz H (`δ = 0`); Fälle (B) und (D) liefern eine `δ = 1`-Schicht `W″` mit Doppelpunkt `P = ∑ W″ = z₂ ∉ W″` bzw. `z ∉ W″`, Widerspruch zu Satz H (`δ = 1`). Umkehrung (Punkt 3) folgt aus Verschwinden der Koeffizientendifferenz (Grad `≤ 2`) auf allen `H_c ∩ H_d` (`p − 1 ≥ 3`) und damit auf allen `H_c` (`p ≥ 3`). Die Folgerung `|W ∖ Π| ≥ p − 3` stimmt (`2 ≤ √p/2` ab `p ≥ 19` für `p ≡ 1 mod 3` bzw. `p ≥ 17` für `p ≡ 2 mod 3`, `π∞ ≠ {x₀ = 0}`). |
| **Lemma T₂ / T_δ** (Teilbarkeit der `μ`-Massen durch `p`) | §4 | **hält mit Korrektur** | Beweis und Bilanz (4.1) sind korrekt: für `δ = 2` trägt `p ≥ 17` allgemein, und bei `p = 13` besteht Gleichstand `2106 = 2106` genau bei `s = 6` (`min_C = 26 104 < 29 068` in der vollen Varianz `P(E*)` bestätigt). **Korrektur zur Voraussetzung in Lemma T_δ:** Z. 103 verlangt `δ < p − 2`, doch schon die Tabelle (`p = 29: d_max = 30 > 27`, `p = 61: d_max = 112 > 59`) und Z. 136 (`p = 1009: d_max = 5571 > 1007`) überschreiten `p − 2`. Für den Beweis von Lemma T_δ unter vorausgesetztem Zerfall genügt tatsächlich `δ < p² − p` (nur zur Trennung von `T^{p²}G` und `T^pG`). Für `δ ≤ √p` bleibt beides erfüllt. |
| **§5 Bausteine** (Lemma K, Lemma Φ, Satz W, Lemma Z′, Auslöschung §5.6, Budget §5.7, Lemma R) | §5.1–§5.7 | **hält mit Korrektur** (kleine Formulierungspräzisierungen) | Alle tragenden Schlüsse stimmen: `d(ℓ_c N_c) = 0` auf `P(H_c)` erzwingt `ℓ_c = 0` (Hilbert-Funktion von `P²(F_p)` ist in Grad `p − 1` voll, `ℓ_c N_c` hat Vielfachheiten `≤ 2 < p`); Lemma Φ gilt, weil `ν_t(t^p − t) ≡ 0 (mod p)`; Budget (5.3) `≤ p² + 3p` gilt sowohl in Fall C (`Σ m_c² − p² ≥ 0`) als auch in Fall D′ (`6 − 4τ_c ≥ 2`). Präzisierungen: (i) in Lemma R (§5.7) gilt `F̃ = 𝒩_{c₀} M` nur, wenn `c₀` existiert — sonst gilt `F̃ = γ𝒩` (Sonderfall `M = γ L_{c₀}`); (ii) in Satz W und Lemma Z′ werden Punkte auf `⟨z₂⟩` bzw. `⟨y₂⟩` nicht nur `(p+1)`- bzw. `1`-mal, sondern `(p²+p+1)`- bzw. `(p+1)`-mal überdeckt (die Ungleichung hält also erst recht). |
| **Satz C₂** (Defektspalte `ℓ_c ≠ 0` und Varianzextremalität, `p ≥ 17`, Fall C) | §5.8 | **hält** | Aus Lemma R + Satz W existiert `c ≠ c₀` mit `ℓ_c ≠ 0`. Punkt 1 ist Kontraposition von §5.6 (unter Literaturinput Z; dass `v ∉ ⟨d_a⟩` und ein Paar `{a, b}` mit `v ∉ ⟨d_a, d_b⟩` existiert, sowie `Σ t_i = 0` trägt). Punkt 2: `φ_c = 0` würde Kosten `≥ p² − p + 6 > p² − p + 4 − 2τ_c` erzwingen, also ist `λ_c` keine Spaltengerade; Subtraktion von `n₀ + n₁ + n₂ = p + 1` und `n₁ + 2n₂ = p − 1` gibt `φ_c = 2 + κ_c`. Punkt 3: `ν_t ≥ 0` (wegen `n_t ≥ −2` und `n_t ≡ 0 mod p`), gerade Kosten, Überschussbudget `(p²−p+4−2τ_c) − 2(3+p(p−1)/2−φ_c) = 2φ_c − 2 − 2τ_c`. |

Kein Fehler gefunden, der Lemma Q, Satz Z₂, Satz H₂ (Teil), Lemma T₂ oder Satz C₂ umwirft. Wesentliche Korrektur in Teil B ist die zu enge Voraussetzung `δ < p − 2` in Lemma T_δ gegenüber den eigenen `d_max`-Zahlen (statt `δ < p² − p`).

### Detailhinweise und eigene Nachrechnung (Teil B)

1. **Lemma Q und Satz Z₂ (`teil_b_verify.py`, `teil_b_lemma_q.c`).**
   - *Spaltenschritt `H₀` (alle `p⁶` symmetrischen 3×3-Formen, C99; `p = 5, 7` zusätzlich unabhängig in Python):*
     - `p = 5`: `137` gültig (`{0: 1, 1: 124, 2: 0, 3: 12}`), nur `4` der `12` Rang-3-Formen treffen die Tangentenrichtung `k_b′` (wegen nicht eindeutigem Kegelschnitt durch 4 Punkte).
     - `p = 7`: `349 = 7³ + 7 − 1` (`{0: 1, 1: 342, 2: 0, 3: 6}`), alle `6` mit Berührrichtung `k_b′`.
     - `p = 11`: `1341 = 11³ + 11 − 1` (`{0: 1, 1: 1330, 2: 0, 3: 10}`), alle `10` mit Berührrichtung `k_b′`.
     - `p = 13`: `2209 = 13³ + 13 − 1` (`{0: 1, 1: 2196, 2: 0, 3: 12}`), alle `12` mit Berührrichtung `k_b′`.
   - *Global `E*` (alle `p⁴` Ergänzungen `(q₀₀, q₀₁, q₀₂, q₀₃)` jeder gültigen `H₀`-Form, vollständig über alle `p¹⁰` Formen):*
     - `p = 7`: genau `2401 = 7⁴` gültig (`{0: 1, 1: 2400}`), keine Form vom Rang `≥ 2`. Lemma Q bei `p = 7` bestätigt.
     - `p = 5`: genau `745` gültig (`{0: 1, 1: 624, 3: 120}`). Konkretes Gegenbeispiel (Matrix von `Q` auf `E*`):
       `[[2, 1, 1, 3], [1, 0, 0, 0], [1, 0, 1, 1], [3, 0, 1, 1]]` über `F_5`: Rang `3`, auf allen `C(5,2) = 10` Ebenen `U_ab^⊥` explizit Rang `≤ 1` geprüft.
   - *Hermite-Unabhängigkeit:* `rk[k_a, k_b, k_a′, k_b′] = 4` für alle `C(p,2)` Paare bei `p = 5, 7, 11, 13, 17, 19`.

2. **Lemma T₂ / T_δ (`teil_b_verify.py`).**
   - Direkte Aufzählung aller `p² + p + 1` projektiven Formen in `P(H₀)` stimmt für alle Primzahlen `5 ≤ p ≤ 31` exakt mit Formel (5) überein (`p = 11`: `1122 < 1232`; `p = 13`: `2106` gegen `2054 / 2080 / 2106`, `d_max = 1`; `p = 17`: `6256` gegen `4658 / 4692 / 4726`, `d_max = 9`; `p = 19`: `8892` gegen `6536 / 6574 / 6612`, `d_max = 10`; `p = 31`: `68 820`, `d_max = 35`; `p = 61`: `1 004 304`, `d_max = 112`).
   - Grobe Schranke `(p−1)p(p²−1)/32 > p(p² − p + ⌊√p⌋ + ⌊√p⌋²)` hält für alle Primzahlen `37 ≤ p < 5000` ohne Ausnahme. Bei `p = 1009` stimmt die Grenze `5571` (`5572` scheitert), liegt aber wie ab `p = 29` (`30 > 27`) über `p − 2`.
   - `p = 13`, Gleichstand (i): `min_{C≠0} Σ_{P(E*)} F(−C 𝒩₀(u)) = 26 104 < 29 068 = 13²(13² + 3)`. Schließt nicht, exakt bestätigt.

3. **Satz C₂ / §5 (`teil_b_verify.py`).**
   - `φ = 2 + κ` an allen Nicht-Spaltengeraden von `P(H₀)` bestätigt:
     - `p = 13` (171 Geraden): `{2: 2, 6: 60, 7: 102, 8: 7}` (exakt wie in 366 §9).
     - `p = 17` (291 Geraden): `{2: 2, 8: 112, 9: 168, 10: 9}`.
     - `p = 19` (363 Geraden): `{2: 2, 9: 144, 10: 207, 11: 10}`.
   - Wurzelfreie Formen `(p³−p)/3 + (p²−p)/2 + 1` direkt gezählt für `p = 5..19`; `lhs > (p² + 3p)/2` falsch bei `p = 5` (`20 = 20`), wahr ab `p = 7` (`77 > 35`).
   - Lemma-Φ-Identität `F(u) = Φ(u) − λ(u)` an signierter Summe von Zylindern für alle `156` (`p = 5`) bzw. `400` (`p = 7`) projektiven Formen in `P(E*)` exakt bestätigt.
   - Zählungsungleichungen Satz W (`p²(p−2) > 0`) und Lemma Z′ (`p(p−2) > 0`) für `p = 3..23` bestätigt.

4. **Nicht nachgeprüft (Teil B):** Die Beweise der beiden Preprints zu Literaturinput Z (arXiv:2611.11414v1, 2611.12153v1), die CP-SAT-Läufe (`cpsat/`, nicht in `run_all.sh`), `schichten.py` (Konstruktion der trivialen `δ = 2`-Schichten) und die Gewichtsversion-Zeugen (§7).

---

## Reproduktion

```bash
bash scripts/fernziel/gegenlese_endkern_delta2_helium/run_all.sh
```

Standardbibliothek (Python 3) + `gcc -O2 -std=c99`. Deterministisch, ohne Zeiten in der Referenzausgabe; vergleicht exakt gegen `reference.txt`. Prüfsummen in `scripts/fernziel/gegenlese_endkern_delta2_helium/SHA256SUMS`.

---

## Was sich ergibt (vermutet, nicht ausgeführt)

1. **Einheitliche `O(1)`-Defektanalyse in Teil B über die zwei extremen Geraden `φ_c = 2`.** Auf den zwei Geraden in `P(H_c)` mit `φ_c = 2` (`κ_c = 0`, also dual zu `k_c′` und `P∞`) beträgt das gesamte Abweichungsbudget in Satz C₂ (3) höchstens `2 − 2τ_c ≤ 2`. Selbst falls `ℓ_c` nicht eine dieser beiden Geraden trifft, zeigt die exakte `φ_c`-Verteilung, dass `φ_c` stark konzentriert um `p/2` liegt; eine Kombination der Extremalbedingung `|W ∩ {u = t₂}| ≤ 2` über zwei benachbarte freie Formen in `P(H_c)` könnte die fehlende additive Differenz `2φ_c − 2 − 2τ_c` schließen, ohne auf einen allgemeinen gewichteten Zylindersatz zu warten.
2. **Strengere Beschneidung für Sternpunkte in Teil A (`p = 23, 29`).** Nach Satz R (3) hat jeder Sternpunkt im Graphchart mindestens drei (für großes `p` mehr als `p^{1/8}/2 − 1`) Vertikalen mit je `≥ 2` affinen Nuklei. Eine direkte Rückverfolgung mit *drei* gekoppelten Vertikalen (sechs Fast-Orthomorphismen zugleich) dürfte für `p = 23` und `p = 29` um Größenordnungen schneller sein als die volle Doppeldreier-Suche TT und Vermutung D gezielt gegen Sternpunkte testen.
3. **Register-Abgleich (Entscheidung Justus).** Beide Berichte (Nachträge 363 und 366) halten der Fremdgegenlese mit je einer kleinen Präzisierung (Lemma S: `θ ≥ 0` und `s_Λ ≥ 3`; Lemma T_δ: `δ < p² − p` statt `δ < p − 2`; Lemma R: Sonderfall ohne `c₀`) stand. Damit könnten Satz BH, Satz R, Satz Z₂, Satz H₂ (Teil, unter Z), Lemma T₂ (`p ≥ 17`) und Satz C₂ bei der nächsten Abnahme nach `THEOREMS` übernommen werden — wobei Satz N für `p = 17, 19` hier nur an Stichproben nachgerechnet wurde.

```
HANDOVER
branch:      helium/gegenlese-endkern-delta2 (von main @ 1d001dc)
commit:      siehe PR
target:      Gegenlese Nachtraege 363 (Endkern) und 366 (Korang 4, delta = 2)
live_record: unveraendert (keine Arrays)
run_log -3:  nicht angefasst (Auftrag)
gate_status: sha256sum -c verifiers/SHA256SUMS 3/3 OK; git diff main -- verifiers/ leer; kein Array-Lauf
files:       1 Doku neu (docs/fernziel/GEGENLESE_ENDKERN_DELTA2_HELIUM.md) + 1 Skriptordner neu
             (scripts/fernziel/gegenlese_endkern_delta2_helium/) / 0 geaendert / geschuetzte Pfade: leer
deviations:  RUN_LOG/THEOREMS/STATUS nicht angefasst (Auftrag); p = 17, 19 in Satz N wie beauftragt
             nur an Stichproben (p = 17: TI voll + 4 TT-Scheiben, 0 nichtlin.; p = 19: TI b2=2..6 + 2 TT-Scheiben, 10 nichtlin.);
             Budget: Erstlauf + Repro je ca. 2.5 min
unverified:  Preprints zu Literaturinput Z; Eingaenge P, E, KH, Lemma X (Belegart B);
             CP-SAT-Laeufe aus 366; schichten.py; Satz N voll fuer p = 17, 19 (nur Stichproben)
repro:       bash scripts/fernziel/gegenlese_endkern_delta2_helium/run_all.sh
             reference.txt SHA-256 1ea07523425f1e8e0d2d28f7054fa27ba2caad87751c845b3cdc6444f078e810
decision_question:
  A) Nachtraege 363/366 (mit den genannten Praezisierungen) in THEOREMS uebernehmen; Vorhersage: haelt; Tabellenwert entfaellt.
  B) Naechster Angriff: 3-Vertikalen-Sternsuche (Korang 3, p = 23, 29) oder Extremalitaet Satz C2 (Korang 4, delta = 2); Tabellenwert entfaellt.
```
