Außerhalb der Stufen, Gegenlese, kein Status.

# Gegenlese: Lemma Z – Hürde 1 für die Normkurve bei δ ∈ {0, 1} (Astra, Nachtrag 345)

29.12.2026 · Claude Code (Anthropic, andere Modellfamilie als der Autor Astra/OpenAI) · Lesestand `main @ bb6d84c` (nach #856). Gegenstand: [LEMMA_Z_HUERDE1_ASTRA.md](LEMMA_Z_HUERDE1_ASTRA.md) (Nachtrag 345) mit den Kontrollen [`scripts/fernziel/lemma_z_huerde1_astra/`](../../scripts/fernziel/lemma_z_huerde1_astra/). Bezug: [Nachtrag 338](LEMMA_Z_KORANG4_OPUS.md) (Modell §1.1, (M₄), Satz E₄), [Nachtrag 343](LEMMA_Z_KORANG4_NORMKURVE_OPUS.md) (Satz A, Satz B, R₄\*). Prüfskripte: [`scripts/fernziel/gegenlese_lemma_z_huerde1_opus/`](../../scripts/fernziel/gegenlese_lemma_z_huerde1_opus/). `RUN_LOG`, `THEOREMS`, `STATUS` nicht angefasst.

Vorgehen: Beide Preprints zu Literaturinput Z im LaTeX-Quelltext von arXiv gelesen (Satz, Voraussetzungen, Fallunterscheidung nach p). Jeden Beweisschritt in §§1–7 von Hand nachvollzogen. Die Teilschritte, die man klein rechnen kann, mit eigenem Code nachgerechnet (Prüfungen (a)–(l), §5 unten), ohne Astras Skripte zu benutzen. Astras `run_all.sh` läuft zusätzlich ohne Diff. §8 nur auf Plausibilität, mit Blick in den Quelltext von arXiv:2612.43509 §2. Die Abbruchregel kam nicht zur Anwendung: Schwerpunkt 4 (§§5–7) ist vollständig gelesen.

## Teil 1: Urteil

### Übersicht

| Aussage | Urteil | Kern der Begründung |
|---|---|---|
| Literaturinput Z (§3), Wortlaut | **hält** | beide Theorem 1.1 wörtlich: Primzahl `p`, echte Menge `S ⊆ F_p³`, `\|S\| = p²`, jede affine Ebene `≡ 0 mod p` ⇒ `p` parallele Geraden. Keine Gewichte. |
| Literaturinput Z, Anwendung | **hält** | Indikator geprüft in §4 (Graph) und §5 (eine Doppelung hebt das negative Gewicht auf). §7.3 benutzt Z nicht. |
| Literaturinput Z, Belegart | **hält mit Korrektur** | zwei unbegutachtete Preprints vom 8./9.11.2026; beide nennen KI aus der Astra-Familie, Sziklai zusätzlich Claude Opus 5.5. Die Belegzeile sollte das sagen. |
| §1 Korrektur und Notation | hält | Doppelklasse = Bild von `P`, Bild von `μ` in jedem `E/U_ab` konstant 1 |
| §2 Lemma T | **hält mit Korrektur (Geltung)** | Beweis vollständig. Gilt für **jede** Primzahl `p ≥ 13`; `p ≡ 1 mod 3` spielt in §2 keine Rolle. Bei `p = 5, 7, 11` schließt die Bilanz nicht. |
| §2.1 (1), (2) | hält | Grad- und Nullstellenzählung, Indikatorformel |
| §2.2 (3), (4) | hält | Varianzidentität exakt, auch für negative Gewichte (a); Restklassenschranke ohne Positivität (b) |
| §2.3 (5) und Tabelle | hält | eigene Aufzählung aller Formen in `H_0` ergibt dieselben Zahlen (c); grobe Schranke ab `p = 37` (d) |
| §3 Elementare Richtungsgrenze | hält | klassischer Satz von Rédei–Megyesi; Astras Beweis stimmt, `s ≤ (p−1)/2` geprüft (j), (k) |
| §3 Höchstens drei sichere Geraden durch einen Punkt | hält | für `p ≥ 19` aus Satz A; eigene Zählung `p = 13`: 157 Geraden, Maximum 2; `p = 19`: 343, Maximum 2 |
| §4 Affinität bei δ = 0 | **hält** | Zylinder ⇒ `f = L + h∘ℓ`, Zerlegung `W = S_A ⊕ S_B`, ebene Faktorisierung (l), Achse, `Y` kollinear |
| §4 Bezug auf Satz A | hält | benutzt wird nur die Folgerung „≤ 3 sichere Geraden durch einen Punkt“. Schon „< (p+3)/2“ würde genügen (Teil 2, Punkt 1). |
| §4 Codeform | hält | `ker Λ = RS_{p−4}`, Abstand 3 ⇔ bijektive Quotienten, Singleton |
| §5 Lemma P | **hält** | Projektion längs `e` ergibt eine echte `p²`-Menge; Schluss über (7) nachgerechnet (f) |
| §6 unabhängiges Paar | **hält** | `Σ A·B = 0` (g) gegen gemischtes zweites Moment `0` und `A(0)B(0) = 1` |
| §7.1 Stammform | **hält** | `dF = V` an allen Punkten nachgerechnet (e); p-te Potenz auf Zweiräumen |
| §7.2 zwei zusätzliche Geraden | **hält** | Verschiedenheit, Verklebung; Rang auf echter Geometrie mit zufälligen `e, e′`: 6, 4, 3 (h) |
| §7.3 Widerspruch am Ursprung | **hält** | Anzahl `≡ 1 mod p` (Lemma T), Vektorsumme 0 (8), Doppelzählung |
| **Satz H** | **hält** (Belegart C, unter Z) | alle Bausteine tragen. Die Voraussetzung `p ≡ 1 mod 3` wird nur über Satz A in §3 gebraucht. |
| §8 Chen–Huang–Wu–Zhang | plausibel | Parameterstelle `b+s−1 = q` steht so im Preprint; die Abweichung `b+s−1 = p−2` ist richtig gerechnet |
| §9 Reproduktion | hält | Astras `run_all.sh` ohne Diff; Zahlen unabhängig bestätigt |

Ich habe keinen Fehler gefunden, der eine Aussage umwirft. Die Korrekturen betreffen die Belegart von Z und die Geltungsangabe von Lemma T (sie ist weiter als angegeben). Nebenbefund zu Nachtrag 343: siehe §4 unten.

### 1. Literaturinput Z (§3), Schwerpunkt 1

**Wortlaut.** Gelesen im LaTeX-Quelltext (arXiv e-print) und im PDF.

- Deng–Li–Zhang, arXiv:2611.11414v1, eingereicht 8.11.2026, *Theorem 1.1*: „Let `p` be a prime, and let `S ⊆ F_p³` satisfy `|S| = p²`, `|S ∩ Γ| ≡ 0 (mod p)` for every affine plane `Γ` of `F_p³`. Then `S` is a cylinder.“ Dabei ist ein Zylinder „the union of `p` distinct parallel affine lines“ (Einleitung). Die Arbeit beweist `p ≥ 11` selbst. Für `p = 2, 3` zitiert sie De Beule–Demeyer–Mattheus–Sziklai, für `p = 5, 7` Kurz–Mattheus (Prop. 41, 52). Theorem 1.2 ist Rédeis Faktorisierungsvermutung in Dimension 3, die Astra nicht benutzt.
- Sziklai, arXiv:2611.12153v1, eingereicht 9.11.2026, *Theorem 1.1*: „Let `p` be prime. If `S ⊆ F_p³` has `p²` points and every affine plane meets `S` in a multiple of `p` points, then `S` is a union of `p` distinct parallel affine lines.“ Der Text betont: „The prime-field assumption is essential.“ Das Argument trennt in `p = 2, 3` (elementar) und `p ≥ 5`.

**Voraussetzungen im Abgleich.**

| Punkt | Preprints | Astra §3 |
|---|---|---|
| Körper | Primkörper `F_p`, jede Primzahl | `p` prim, `p ≥ 13` |
| Objekt | echte Menge `S`, keine Vielfachheiten | „gewöhnliche Punktmengen“, ausdrücklich |
| Größe | `\|S\| = p²` | `p²` |
| Schnittbedingung | jede **affine** Ebene, `≡ 0 mod p` | jede affine Ebene, Vielfaches von `p` |
| Schluss | `p` verschiedene parallele affine Geraden | wörtlich gleich |

Gewichtete Fassungen kommen in den Sätzen nicht vor. Die nächstliegende gewichtete Aussage, Kiss–Markó–Nagy–Somlai Thm. 1.12 (ganzzahlige Kombination von Zylindern), zitiert Deng–Li–Zhang nur. Sie würde den Schluss „ein Zylinder“ nicht liefern. Astra benutzt sie nicht.

**Anwendungen.** Z wird an genau zwei Stellen benutzt. In beiden ist das Bildgewicht ein Indikator.

1. §4, δ = 0, Projektion längs `k_b`. Wegen (G) ist `W → E/⟨k_b⟩` injektiv, das Bild ist der Graph `(x, f(x))` mit `p²` verschiedenen Punkten. Affine Ebenen in `E/⟨k_b⟩` sind Bilder affiner Hyperebenen durch die Richtung `k_b`. Lemma T mit `μ = 1_W` gibt die Teilbarkeit.
2. §5, Lemma P, δ = 1, `0 ∉ W`, Projektion längs `e ∈ E_ab`. Zwei W-Punkte haben dasselbe Bild nur bei Differenz in `⟨e⟩ ⊂ U_ab`, also nur `e, e′` in der Doppelklasse, und nur wenn `e′ ∈ ⟨e⟩`. Im ersten Fall hebt `e ↦ 0` das Gewicht `−1` in 0 auf, `e′` bleibt einfach. Im zweiten Fall bleibt in 0 das Gewicht `2 − 1 = 1`. Das Bild ist also die Indikatorfunktion einer echten Menge mit `p²` Punkten. Lemma T für `μ` gibt die Teilbarkeit. §6 benutzt dieselben Projektionen.

§7.3 projiziert `W` (nicht `μ`) mit `p² + 1` Punkten und benutzt nur Lemma T und (8), nicht Z. Das ist richtig so, denn dort ist Z nicht anwendbar.

**Vererbung von Lemma T.** Für eine lineare Projektion `π: E → E/⟨v⟩` ist das Urbild einer affinen Ebene eine affine Hyperebene, und die Masse des Bildgewichts ist die μ-Masse des Urbilds. Hält.

**Belegart (Korrektur).** Beide Preprints sind sieben Wochen alt und nicht begutachtet. Ihre Erklärungen zur KI-Nutzung lauten:
- Deng–Li–Zhang: „OpenAI GPT-6 Astra … to help develop the proofs, particularly for the interpolation arguments in Section 5“, dazu Lean-4-Formalisierungen, deren Umfang ich nicht geprüft habe.
- Sziklai: „ChatGPT Astra and Claude Opus 5.5“.

Z ist also weder von der Modellfamilie des Autors noch von meiner unabhängig. Ich habe die Beweise von Z nicht nachgeprüft. Vorschlag für die Belegzeile in §0: „Literatur, zwei unbegutachtete Preprints (Nov. 2026, je Theorem 1.1, mit KI-Beteiligung der Astra-Familie), hier nicht nachbewiesen“.

### 2. Lemma T (§2), Schwerpunkt 2

**§2.1.** Für `u ∈ H_a ∩ H_b = U_ab^⊥` faktorisiert `u` über `E/U_ab ≅ F_p²`, wo das Bild von `μ` konstant 1 ist. Also `M_j(u) = Σ_{x∈F_p²} ū(x)^j = p·Σ_t t^j ≡ 0` für jedes `j`, auch `j = 0, p−1`. Eine binäre Form vom Grad `j ≤ p` mit `p+1` Nullstellen ist null. Auf `H_a` sind die `p−1` Geraden `H_a ∩ H_b` verschieden (drei Spalten unabhängig). Eine ternäre Form vom Grad `j` ist also durch `∏_{b≠a} L_b` teilbar. Daraus folgen (1) und `M_j = 0` für `j ≤ p−2` (Teilbarkeit durch alle `p` Faktoren `L_a`). (2): `1_{z=t} = 1 − (z−t)^{p−1}`, Binomialentwicklung, `M_0 = p² ≡ 0`, alle Mittelterme null. Es bleibt `n_t ≡ −M_{p−1}(u)`, unabhängig von `t`. Hält.

**§2.2.** `Σ m² ≤ p² + 2`: Bei δ = 0 oder `0 ∈ W` ist `m` ein Indikator. Bei `0 ∉ W` ist `m = 1_{π(W)} − 1_{π(0)}` mit injektivem `π` auf `W`. Liegt ein W-Punkt auf `⟨k_a⟩`, so ist `m(0) = 0` und `Σm² = p²`, sonst `Σm² = p² + 2`. Identität (3): Ein Paar `x ≠ y` wird von den `p+1` Formen mit `u(x−y) = 0` gezählt, gleiche Punkte von allen `p²+p+1`. Zentrieren mit `Σ_t n_t = p²` gibt `p²(Σm² − p)`. Nachgerechnet für zufällige signierte Gewichte bei `p = 5, 7` (a). Die Restklassenschranke folgt aus `Σ(n_t−p)² − Σ(n_t−r)(n_t−r−p) = pr(p−r)` bei `Σ n_t = p²`. Positivität wird nicht gebraucht (b). (4) ist `p·ΣF ≤ p⁴ − p³ + 2p²`. `M_{p−1}` ist auf projektiven Punkten wohldefiniert (Grad `p−1`). Hält.

**§2.3.** Eine Form `u ∈ H_0` trägt nur bei, wenn `0` die einzige Nullstelle von `f_u` in `F_p` ist. Monisch sind das `t, t², t³` und `t·q` mit irreduziblem `q`, insgesamt `3 + p(p−1)/2`. Produktformel: `∏_{b∈F_p} q(b) = −(ρ^p − ρ)² = −4D`, also `∏_{b≠0} b·q(b) = −1 · (−4D/(h²−D)) = 4/(z−1)`. Die Verteilung von `z = h²/D`: `z = 0` genau `(p−1)/2`-mal, jedes Nichtquadrat `z` genau `(p−1)`-mal, Quadrate `z ≠ 0` nie. Die Summe (5) ist **gleich** der linken Seite von (4), da alle übrigen Formen `F(0) = 0` beitragen.

Prüfung (c) zählt ohne diese Fallunterscheidung alle `p³ − 1` Vektoren `u` mit `u_0 = 0`, bildet `∏_{b≠0} f_u(b)` direkt und minimiert über `C ≠ 0`. Ergebnis für `p = 13, 19, 31`: 2106, 8892, 68820 gegen 2054, 6536, 28892, wie bei Astra. Die Abstandsschranke (`i`-tes Argument hat Abstand `≥ ⌈i/2⌉`, `F ≥ pi/4`) gibt `(p−1)p(p²−1)/32` und schlägt das Budget genau für `p ≥ 37` (d). Hält.

**Rolle von `p ≡ 1 mod 3` und `p ≥ 13` (Korrektur der Geltungsangabe).** §2 benutzt `p ≡ 1 mod 3` nirgends: Weder die Momentenrechnung noch die Formenliste hängen davon ab. Prüfung (c) für alle Primzahlen von 5 bis 43:

| p | 5 | 7 | 11 | 13 | 17 | 19 | 23 | 29 | 31 | 37 | 41 | 43 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| min (5) | 60 | 210 | 1122 | 2106 | 6256 | 8892 | 19734 | 52200 | 68820 | 137640 | 207460 | 253098 |
| Budget (4) | 110 | 308 | 1232 | 2054 | 4658 | 6536 | 11684 | 23606 | 28892 | 49358 | 67322 | 77744 |
| T folgt | nein | nein | nein | ja | ja | ja | ja | ja | ja | ja | ja | ja |

Lemma T gilt also mit demselben Beweis für **jede** Primzahl `p ≥ 13`. Die Schwelle `p ≥ 13` ist echt, denn bei `p = 5, 7, 11` liegt das Minimum unter dem Budget, und der Beweis schließt nicht. Ob Lemma T dort falsch ist, ist damit nicht gesagt. Bei `p = 13` beträgt der Abstand nur 52. Die Zeile in Astras §0-Tabelle („wie Satz H“) ist also zu eng. Richtig ist „`p ≥ 13` prim“.

### 3. Affinität bei δ = 0 (§§3–4), Schwerpunkt 3

**Richtungsgrenze.** Der Satz ist klassisch (Rédei–Megyesi, Lovász–Schrijver). Astras eigener Beweis stimmt. `deg(X^l h^k) = l + kd = p − 1`, also ist `Σ_x x^l h^k = −lc ≠ 0`. `C(s,k) ≢ 0` wegen `s < p`. Eine fehlende Richtung macht die Form auf dem Graphen bijektiv, und dann ist `Σ t^s = 0` für `1 ≤ s ≤ p−2`. Die senkrechte Richtung ist dabei mitgezählt (`A = 1, B = 0`). Die Abschätzung `l ≤ k(d−2)` in den drei Fällen ergibt `2k(d−1) ≥ p−1`, also `s = p−1−k(d−1) ≤ (p−1)/2`. Erschöpfend bei `p = 5, 7` (j), die `s`-Schranke an Zufallsgraphen bei `p = 11, 13` (k).

**Sichere Geraden durch einen Punkt.** Zwei imaginäre Sehnen sind windschief (vier Kurvenpunkte über `F̄_p` unabhängig). Zwei imaginäre Achsen `π_θ ∩ π_{θ^p}` und `π_η ∩ π_{η^p}` treffen sich genau dann, wenn die vier Schmiegebenen einen Punkt teilen, also wenn die Formen `(t−·)³` abhängig sind. Für vier verschiedene Parameter und `p > 3` sind sie unabhängig. Mit `T∞` sind das höchstens drei. Eigene Zählung, unabhängig von Astras RREF-Durchlauf (für jeden sicheren Punkt die übrigen nach Geraden gruppiert, bei `p ≤ 13` zusätzlich dual über Büschel):

| p | p mod 3 | sichere Geraden | max. durch einen Punkt |
|---|---|---|---|
| 7 | 1 | 71 | 4 |
| 11 | 2 | 122 | 4 |
| 13 | 1 | 157 | 2 |
| 17 | 2 | 290 | 4 |
| 19 | 1 | 343 | 2 |

`p = 23` (einmalig, nicht im Prüflauf wegen der Laufzeit): 530 Geraden, Maximum 4. Für `p = 13, 19` hält Astras Aussage mit Spielraum (2 statt 3).

**§4 im Einzelnen.**
- *Zylinder ⇒ Graphform.* Die Achse `(x₀, c)` ist nicht senkrecht, da das Bild ein Graph über `X` ist. Aus `f(x + x₀) = f(x) + c` folgt `f − L = h∘ℓ` mit `L(x₀) = c`, `ℓ(x₀) = 0`. Hält.
- *ℓ, m unabhängig.* Mit der dualen Basis `e₁, e₂` und `eᵢ′ = eᵢ + L(eᵢ)k_a + M(eᵢ)k_b` ist `w = (s e₁′ + h(s) k_a) + (t e₂′ + j(t) k_b)`. Das ist `S_A ⊕ S_B` mit `A = ⟨e₁′, k_a⟩`, `B = ⟨e₂′, k_b⟩` und `E = A ⊕ B`. Hält.
- *Wahl von `U_cd`.* `k_c ∉ A ∪ B` (je höchstens zwei Spalten). `k_d` außerhalb von `(A+⟨k_c⟩) ∪ (B+⟨k_c⟩)`, die zusammen höchstens 5 Spalten enthalten, also braucht man `p ≥ 7`. Dann ist `U_cd ∩ A = U_cd ∩ B = 0`. Hält.
- *Ebene Faktorisierung.* Das ist Rédeis Satz für `F_p²`. Astras Charakterbeweis stimmt: Eine verschwindende Summe `Σ n_t ζ^t` mit `Σ n_t = p` und `n_t ≥ 0` hat alle `n_t = 1`. Also fehlt jede Richtung in einem der Faktoren, und zwei nichtkollineare Faktoren fehlen zusammen höchstens `p−1 < p+1` Richtungen. Erschöpfend bei `p = 5` (l). Hält.
- *ℓ, m abhängig.* `v = x₀ + L(x₀)k_a + M(x₀)k_b` ist Periode. Hält.
- *Y kollinear.* Exakt heißt: Alle Differenzen von `W` sind sichere Punkte. Mit `W + ⟨v⟩ = W` liegen alle Vektoren von `⟨d, v⟩ ∖ 0` in `W − W`, also ist `P⟨d,v⟩` eine sichere Gerade durch `[v]`. Verschiedene Richtungen von `Y` geben verschiedene Geraden. Das Dreiecksargument ist richtig. Hält.
- *Codeform.* `Σ_a f(a)a^j = 0` für `deg f < p−4`, `j ≤ 3` (Grad `≤ p−2`), dazu Dimensionsgleichheit. Eine Differenz in `U_ab ∖ 0` ist `Λ` eines Worts vom Gewicht `≤ 2`. Hält.

**Bezug auf Satz A (Nachtrag 343).** Astra benutzt aus Satz A nur die Liste der sicheren Geraden und daraus die Schranke durch einen Punkt. Satz A ist von Hand für `p ≥ 17` bewiesen, also für `p ≥ 19` in der Restklasse; `p = 13` ist gerechnet (F1 in 343, hier unabhängig bestätigt). Der Schluss braucht weniger: Ist `Y` nicht kollinear, so bestimmt `Y` mindestens `(p+3)/2` Richtungen. Im ebenen Fall ist das Rédei–Megyesi. Spannt `Y` den Raum, so projiziert man längs einer von `Y` nicht bestimmten Richtung injektiv auf eine Ebene mit nichtkollinearem Bild. Also genügt „weniger als `(p+3)/2` sichere Geraden durch jeden Punkt“. Siehe Teil 2, Punkt 1.

**Nebenbefund zu Nachtrag 343, Rechnung F1.** Dort steht für `p = 11`: „Die Ebene `x₀ = 0` trägt dort 12 sichere Geraden, alle durch `P∞`.“ Die Zahl 12 stimmt, aber „alle durch `P∞`“ nicht: Durch jeden Punkt der Ebene gehen höchstens zwei der 12 Geraden, durch `P∞` genau eine (`T∞`). Prüfung in `safe_lines.py`. Für Hürde 2 ändert das nur die Beschreibung der Lage, nicht die Zahl `r(π∞) = 12 > 2`.

### 4. Überschuss 1 (§§5–7), Schwerpunkt 4

**Ausgangslage.** Nach Verschiebung ist `Σ w = 0`, die Doppelklasse in `E/U_ab` ist `U_ab` selbst, `E_ab = W ∩ U_ab` hat zwei Punkte, wenn `0 ∉ W`. `V(u) = −Σ_{u(w)=0} w`. Für `u ∈ U_ab^⊥` liegt die Summe in `U_ab`, denn die Bildsumme auf der Geraden `ū = 0` ist die Summe einer Geraden durch 0 in `F_p²`, also 0 (die Doppelklasse ist 0). Bei drei Nullstellen gilt (6). Hält.

**Lemma P.** Indikator: siehe Teil 1 §1. `Y → X = E/U_ab` ist bijektiv, also ist `Y` ein Graph und der Zylinder nicht senkrecht. Für `u` mit Nullstellen `a, b, c` ist `π(V(u)) = −Σ_{y∈Y, ū(y)=0} y`, wobei `e ↦ 0` nichts beiträgt. Also ist die Vektorsumme von `Y` über `ker ū` null. Bei `ker ū ≠ ker ℓ` ist `ℓ` darauf bijektiv, also `Σ h = 0`. Schlussschritt: Ebenen durch die Achse schneiden volle Geraden (Summe `p·y = 0`). Die anderen Ebenen erhält man als Projektion der Vertreter `r_t` längs der Achse, mit `Σ r_t = (0, Σh) = 0`. Prüfung (f) bestätigt bei `p = 5, 7, 11`: Vektorsumme 0 auf allen linearen Ebenen genau dann, wenn `Σh = 0`. Hält.

**§6.** `Y_f = {(x, A(x))}` mit `A(0) = 1` (aus `e ↦ (0,1)`), ebenso `Y_e`. `Σ LM = 0` (quadratische Form über `F_p²`, `p` ungerade). `Σ_x L(x) j(m(x)) = 0`, weil jede Niveaugerade `p` Punkte hat. `Σ h(ℓ) j(m) = Σh·Σj` oder `p·(…)`. Prüfung (g). Gemischtes zweites Moment: `M_2 ≡ 0` als Polynom, Polarisation (`p` ungerade) gibt `Σ μ(w) ε(w)φ(w) = 0`. Die Punkte `e, f, 0` tragen 0 bei, also `Σ_{x≠0} AB = 0`, gegen `Σ_x AB = 0` und `A(0)B(0) = 1`. Hält.

**§7, Vorbereitung.** `e, λe` auf einer Spaltenachse verletzt (G). Ein W-Punkt auf `⟨k_a⟩` läge in `E_ab`, dessen Richtung keine Spalte ist. `[e]` liegt auf keiner zweiten Sekante (`U_ab ∩ U_cd = 0`, `U_ab ∩ U_ac = ⟨k_a⟩`). Hält.

**§7.1 Stammform.** Die Ableitung von `((Σ w_i u_i)^p − Σ w_i^p u_i^p)/p` nach `u_k` ist `w_k u(w)^{p−1} − w_k^p u_k^{p−1}`. Nach Reduktion und Summation verschwindet der zweite Teil wegen `Σ μ w_k^p ≡ Σ μ w_k = 0`. Prüfung (e) rechnet `F` als Polynom aus und vergleicht `∂F/∂u_k` mit `V(u)_k` an allen `p⁴` Punkten (`p = 5, 7`). Wenn auf einem Zweiraum `D` gilt `V(u) ∈ D^⊥`, verschwinden die partiellen Ableitungen von `F|_D` als binäre Formen vom Grad `p−1` an `p+1` Punkten, also identisch. Dann ist `F|_D = αu₁^p + βu₂^p = (αu₁ + βu₂)^p`. Hält.

**§7.2.** Verschiedenheit: `e^⊥ ∩ H_c = e′^⊥ ∩ H_c` ⇔ `k_c ∈ ⟨e, e′⟩`, ausgeschlossen. `e^⊥ ∩ H_c = H_i ∩ H_c` ⇔ `e ∈ U_ci`, ausgeschlossen, da `[e]` nur auf der Sekante `ab` liegt. Auf alten Geraden liefert §5 `V ∈ U_ci = D^⊥`, auf neuen liefert Lemma P `V ∈ ⟨e⟩ ⊂ D^⊥`. Verklebung: Frobenius ist auf `F_p` bijektiv, also stimmen die Wurzeln im Schnittpunkt überein. Keine drei alten Geraden sind konkurrent (vier Spalten). Eine neue Gerade trifft die `p−1` alten in `≥ (p−1)/2 ≥ 2` Punkten. `F|_{H_c} − L^p` hat Grad `p` und verschwindet auf `p+1` Geraden, ist also null. Daraus folgt (8). Prüfung (h) auf echter Geometrie: `e = αk_1 + βk_2`, `e′ = γk_3 + δk_4` mit zufälligen Koeffizienten, zufälliges zulässiges `c`, generische Basis von `H_c`. Kerndimension nach `p−1`, `p`, `p+1` Geraden: 6, 4, 3 bei `p = 7, 13, 19`. Das bestätigt Astras Rechnung mit anderer Parametrisierung. Hält.

**§7.3.** `0 ∉ Y`, `|Y| = p² + 1` (keine W-Punkte auf `⟨k_c⟩`, Injektivität aus (G)). Für `u ∈ H_c` ist `|Y ∩ ker ū| = μ(ker u) + 1 ≡ 1 mod p`, und die Vektorsumme ist das Bild von `−V(u) ∈ ⟨k_c⟩`, also 0. Ein einzelner Punkt hätte Summe `≠ 0`. Also hat jede der `p²+p+1` linearen Ebenen mindestens `p+1` Punkte. Doppelzählung: `(p²+1)(p+1) ≥ (p²+p+1)(p+1)`, Widerspruch. Hält. Damit ist `0 ∈ W`, `W ∖ {0}` ist exakt, und §4 schließt.

**Gebrauchte Schranken an `p` in §§5–7:** `p ≥ 5` (zwei disjunkte Paare, `M_2 = 0`), `p ≥ 7` (Wahl von `c`). `p ≡ 1 mod 3` wird in §§5–7 nicht gebraucht.

### 5. Chen–Huang–Wu–Zhang (§8), nur Plausibilität

Im Quelltext von arXiv:2612.43509 steht in §2 (Parameter `n = k + ℓ = q + 2`, `s = k − 2`, `b = ℓ + 1`, also `ℓ + s = q`) im Beweis von Lemma 2.3 (`lem:pol`): „the coefficient of `u^{s−j}` in `h_s(t_R + u𝟏)` is `C(b+s−1, s−j) h_j(t_R)` … Since `b+s−1 = q` and `s < q`, only `j = s` survives.“ Für Länge `p`, `k = 4`, `ℓ = p − 4` ist `b + s − 1 = p − 2`. Der Koeffizient von `u¹` ist `(p−2)h₁ = −2h₁ ≢ 0`. Astras Beobachtung stimmt also wörtlich, und die Translationsunabhängigkeit, auf der Lemma 2.3 aufbaut, fehlt. Die Zuordnung „§4 = Charakteristik 3“ stimmt mit der Abschnittsüberschrift überein („Invariant hyperplanes in characteristic three“). Ein Urteil über den Preprint gebe ich nicht ab. Astras Schluss, dass §8 für Satz H nichts beiträgt und nichts voraussetzt, ist plausibel: §7 verwendet keine Minimalrelationsidentität.

### 6. Reproduktion

- Astra: `bash scripts/fernziel/lemma_z_huerde1_astra/run_all.sh` läuft ohne Diff gegen `reference.txt`.
- Eigene Prüfungen: `bash scripts/fernziel/gegenlese_lemma_z_huerde1_opus/run_all.sh` (etwa 2 min, nur Standardbibliothek). Das Skript prüft zuerst `SHA256SUMS` und vergleicht dann mit `reference.txt` (ohne Zeiten).

| Prüfung | Datei | Inhalt |
|---|---|---|
| (a) | `lemma_t.py` | Varianzidentität (3) für signierte Gewichte, `p = 5, 7` |
| (b) | `lemma_t.py` | Restklassenschranke, `p = 13, 19, 31` |
| (c) | `lemma_t.py` | Bilanz (5) gegen (4) durch Aufzählung aller Formen, `5 ≤ p ≤ 43` |
| (d) | `lemma_t.py` | grobe Schranke für `37 ≤ p < 5000` |
| — | `safe_lines.py` | sichere Geraden, Maximum durch einen Punkt, `p = 7, 11, 13, 17, 19`; Ebene `x₀ = 0` bei `p = 11` |
| (j), (k), (l) | `directions.py` | Richtungsgrenze erschöpfend `p = 5, 7`; `s`-Schranke `p = 11, 13`; ebene Faktorisierung `p = 5` |
| (e)–(i) | `delta1.py` | Stammform; Zylinderschluss; `Σ AB = 0`; Verklebungsrang auf echter Geometrie `p = 7, 13, 19`; Zählung §7.3 |

Belegart aller eigenen Rechnungen: C (Rechnung an endlichen Fällen). Die symbolischen Schritte für allgemeines `p` sind von Hand gelesen, nicht formal geprüft.

## Teil 2: Was sich ergibt (vermutet, nicht ausgeführt)

1. **`p ≡ 1 mod 3` ist für Satz H wohl entbehrlich: Satz H dürfte für jede Primzahl `p ≥ 13` gelten.** Lemma T gilt für jedes `p ≥ 13` (§2 oben), §§5–7 brauchen nur `p ≥ 7`. §4 braucht nur weniger als `(p+3)/2` sichere Geraden durch jeden Punkt (§3 oben). Bei `p ≡ 2 mod 3` treten nach dem Beweis von Satz A (Fall C₃ zerfallend) die reellen Achsen an die Stelle der imaginären. Durch einen Punkt gehen dann höchstens `T∞`, eine imaginäre Sehne und so viele reelle Achsen, wie es Paare unter den höchstens drei rationalen Schmiegebenen durch den Punkt gibt. Das sind höchstens 5. Gezählt wurde das Maximum 4 bei `p = 11, 17, 23`. Folge: Für δ ≤ 1 wäre `τ_W = δ` bei `p ≡ 2 mod 3` erreicht, ohne Hürde 2 und ohne Satz B. Zu beweisen bleibt die Klassifikation der sicheren Geraden für `p ≡ 2 mod 3`, `p ≥ 17` (Weil-Schritt wie in Satz A (d)).
2. **Reichweite über die Normkurve hinaus.** Lemma T §2.1–2.2 braucht nur, dass je vier Spalten unabhängig sind (ein `p`-Bogen in `PG(3,p)`). Nur §2.3 und §3 sind kurvenspezifisch. Nach Thas (1968) liegt für ungerades `q` jeder `k`-Bogen in `PG(3,q)` mit `k > q − √q/4 + 9/4` auf einer eindeutigen Normkurve. Die Schranke ist vor Gebrauch nachzuschlagen. Für `k = p` hieße das `p > 81`. Da `PGL(2,p)` auf den Kurvenpunkten transitiv ist und die W-Schicht-Bedingungen nur von Unterräumen abhängen, würde Satz H dann für **jede** Spaltenmenge mit vier unabhängigen Spalten gelten, sobald `p > 81` (bei `p ≡ 1 mod 3`, mit Punkt 1 für alle `p`).
3. **δ ≥ 2: Lemma T trägt weiter, der Engpass ist das Vorzeichen.** §2 benutzt von `μ` nur „Bild in jedem `E/U_ab` konstant 1“ und eine Schranke `Σ m² ≤ p² + O(δ²)`. Zerfällt `G` aus (M₄) in Linearfaktoren mit Wurzeln `z_1, …, z_δ` (Nachtrag 338 §2.7, Skizze), so hat `μ = 1_W − Σ 1_{z_i}` diese Eigenschaft. Der Varianzschritt hat bei großem `p` Reserve von der Ordnung `p⁴/32` gegen ein Budget `p³ + O(δ²p)`. Lemma T dürfte dann für `δ ≪ √p` gelten. Offen bleibt der Schritt aus §5: Eine Projektion längs eines Doppelpaars hebt nur **ein** negatives Gewicht auf, Z gibt es nur für echte Mengen, und die gewichtete Zylinderzerlegung (KMNS Thm. 1.12) liefert keinen einzelnen Zylinder. Für die Verallgemeinerung ist §7.3 vermutlich der tragende Baustein: Anzahl `≡ δ mod p` plus Vektorsumme null je Ebene.
