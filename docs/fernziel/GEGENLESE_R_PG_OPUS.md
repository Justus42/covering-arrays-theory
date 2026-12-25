Außerhalb der Stufen, Gegenlese, kein Status.

# Gegenlese Opus: (R) in PG(2,q) (Neon)

25.12.2026 · Opus (Claude, andere Modellfamilie als der Autor Gemini 4 Neon) · Basis `main` nach Merge von `#742` (`261db2f`).
Geprüft: [`STAERKE5_R_PG_NEON.md`](STAERKE5_R_PG_NEON.md). Definitionen nach [`STAERKE5_SS_FABLE.md`](STAERKE5_SS_FABLE.md) §1 und [`STAERKE5_SCHICHT_FABLE.md`](STAERKE5_SCHICHT_FABLE.md) §1 (THEOREMS Nr. 373, 368); Rechnung Ordnung ≤ 9: Nr. 374; Abnahme: [Nachtrag 249](R3_TQ_ABNAHME_2_CLAUDE.md).
Integrität: `sha256sum -c verifiers/SHA256SUMS` 3/3 OK, `python3 verifiers/test_verifiers.py` 23/23, `git diff main -- verifiers/` leer. Keine bestehende Datei geändert.
Rechnung: [`scripts/fernziel/staerke5_r_pg_gegenlese/`](../../scripts/fernziel/staerke5_r_pg_gegenlese/) (`run_all.sh`, [`output.txt`](../../scripts/fernziel/staerke5_r_pg_gegenlese/output.txt), `SHA256SUMS`, Laufzeit 0,8 s).

---

## Teil 1 – Urteil

**Gesamturteil: Der Beweis hält.** (R) gilt in PG(2,q) für jedes ungerade q ≥ 5. Für q ≥ 7 ist das ein Handbeweis, der nur Segres Satz über q-Bögen benutzt. Für q = 5 ist die Reduktion auf das Büschel P₀ von Hand geführt, der Abschluss aber eine endliche Rechnung. Ich habe keine Lücke und keinen Fehler gefunden. Jede Zeile unten habe ich von Hand nachgerechnet; wo Rechnung dazukommt, steht es dabei.

### 1. §1: Normalform und Verträglichkeit

| Punkt | Stelle | Urteil | Begründung |
|---|---|---|---|
| Segre-Schritt: K ∪ {V} ist ein q-Bogen, liegt in genau einem irreduziblen Kegelschnitt O = K ∪ {V, R}, und R liegt auf (a ∪ b) \ {V} | §1, Z. 29 | **hält** | Benutzt wird nicht Segres Ovalsatz, sondern **Segres Satz über q-Bögen**: In PG(2,q), q ungerade, lässt sich jeder q-Bogen zu einem Kegelschnitt ergänzen (Segre; zitiert z. B. als Theorem 2 in [arXiv:2105.10994](https://arxiv.org/abs/2105.10994)). Eindeutig, weil q ≥ 5 Punkte den Kegelschnitt festlegen. Für q = 5 ist der Schritt trivial. Rechnerisch ohne Segre bestätigt für q = 5, 7, 9, 11, 13 (Teil A: jeder Bogen der Form durch (1,0), (2,0) ist Typ a oder b, je q − 1). R liegt auf a oder b: Jede sichtbare Gerade trägt schon V und einen Punkt von K. |
| Typ a: y = cx² + mx + t, E = (0,t); Typ b: y = d/x + nx + s, E = [1:n:0] | §1, Z. 31–32 | **hält** | Kegelschnitt durch [0:1:0] mit Tangente Z = 0: kein Y², kein XY, also Y·Z = quadratische Form in X, Z; mit Tangente X = 0 entsprechend kein YZ, also XY = quadratische Form in X, Z. Irreduzibel genau für c ≠ 0 bzw. d ≠ 0. (x,y) ↦ (1/x, y/x) ist [X:Y:Z] ↦ [Z:Y:X], vertauscht a und b und die Typen. |
| Normierung u = (1,0) durch (x,y) ↦ (x/x₀, y − y₀) | §1 | **hält** | Kollineation, fixiert V, a, b, erhält beide Typen; Schichten gehen in Schichten über. Benutzt werden später noch die Scherung y ↦ y + λ(x − 1) (B ↦ B + λ, D ↦ D + λ), die Streckung y ↦ αy und die Lageninvolution (fixiert (1,0)). Alle erhalten Lage, Punkt und Verträglichkeit. |
| Parameter f = (x−1)(Ax+B), g = (x−1)(Dx+C)/x | §1 | **hält** | g = Dx + (C − D) − C/x, also n = D, d = −C, s = C − D; eindeutig. |
| a–a- und b–b-Bedingung (drei Richtungen) | §1, Punkt 1–2 | **hält** | Die einzige Nullstelle −(B₁−B₂)/(A₁−A₂) muss fehlen (A₁ = A₂), bei 0 (B₁ = B₂) oder bei 1 liegen (A₁+B₁ = A₂+B₂). Für b ebenso. |
| Gemischte Bedingung (∗), Sonderfall doppelte Nullstelle bei x = 1 | §1, Punkt 3, Z. 55 | **hält** | Für x ∉ {0,1}: f = g ⇔ Ax² + (B−D)x − C = 0. Q(0) = −C ≠ 0; liegt eine Nullstelle in F_q, dann auch die zweite (Produkt −C/A). Erlaubt sind nur Nullstellen in {1}, also Q irreduzibel oder Q = A(x−1)², das heißt C = −A und B − D = −2A. Eine doppelte Nullstelle ≠ 1 fällt zu Recht heraus. |

### 2. §2: Hilfssätze

| Punkt | Stelle | Urteil | Begründung |
|---|---|---|---|
| Lemma 1, \|𝓜∩ℓ\| ≤ 2 bei Nichtkollinearität | §2, Z. 61 ff. | **hält** | Für P ∉ ℓ liegt jedes Q ∈ 𝓜∩ℓ auf einer der zwei Geraden durch P in den anderen Richtungen, und jede trifft ℓ einmal. |
| Lemma 1, \|𝓜\| ≤ 4 und Ausschluss von 4 | ebd. | **hält** | Die drei Geraden durch P₀ tragen je ≤ 1 weiteren Punkt. Für 4 Punkte erzwingen die drei Paarbedingungen b = a und c = −a; das Paar (a,0), (−a,a) verletzt dann alle drei Richtungen. Hier wird 2a ≠ 0 benutzt, also q ungerade. |
| Lemma 1, Form des nicht kollinearen Tripels | ebd. | **hält** | Zwei Seiten gleicher Richtung wären gleich, also hat das Tripel drei verschiedene Richtungen; aus A + B gleich folgt k = h. |
| Lemma 2 (n₋(k)) | §2, Z. 74 ff. | **hält** | uv = k hat q − 1 Lösungen; n₀ + 2n₊ = q − 1, n₀ + n₊ + n₋ = q, also n₋ = (q+1−n₀)/2 mit n₀ ∈ {0, 2}. |

### 3. §4: gemischte Büschel

| Punkt | Stelle | Urteil | Begründung |
|---|---|---|---|
| O. B. d. A. r ≥ s | §4, Z. 91 | **hält** | Die Lageninvolution fixiert (1,0) und vertauscht F_a und F_b. |
| Fall 1, Zählung r ≤ (q+1)/2 (beide Unterfälle) | Z. 98–105 | **hält** | Für A₀ = 1 nach Streckung. Bei C = −1 ist −2 kein Lösungswert von z² − 4 ∈ 𝒩 (dort ist der Wert 0), also kommt er genau einmal dazu. Weil \|𝓑\| = r ≥ (q+1)/2 ist, muss die erlaubte Menge jedes g gleich 𝓑 sein. Das schließt C ≠ −1 mit −C ∈ 𝒮 aus. (1a) und (1b) sind disjunkt, weil −(−1) = 1 ein Quadrat ist. |
| (1a) Teilbarkeit p ∣ (q+1)/2 | Z. 107 | **hält** | Aus 𝓑 = D₁ + S₀ = D₂ + S₀ folgt 𝓑 + h = 𝓑, also ist 𝓑 eine Vereinigung von Nebenklassen von ⟨h⟩ (Ordnung p). Wegen p ∤ q + 1 ist das unmöglich. Zwei (1a)-Elemente wären untereinander verträglich (gleiches C); der Widerspruch kommt also nur aus der Translation, und so ist er auch geführt. |
| (1b) Euler-Kriterium und Polynomgleichheit | Z. 108–112 | **hält** | Diskriminante −16C ∈ 𝒩, also R_g irreduzibel und ohne Nullstelle in F_q. R_g^{(q−1)/2} ist −1 auf 𝓑 und +1 sonst. Zwei solche Polynome vom Grad q − 1 < q, die auf ganz F_q übereinstimmen, sind gleich. Eine Nullstelle α ∈ F_{q²} von R_{g₁} ist dann Nullstelle von R_{g₂}; zwei normierte irreduzible Quadratpolynome mit gemeinsamer Nullstelle sind gleich. Der Koeffizientenvergleich gibt D₁ = D₂ (2 ≠ 0), dann C₁ = C₂. |
| s ≤ 2, Widerspruch für q ≥ 7 | Z. 113 | **hält** | s = (q−1)/2 ≥ 3. |
| Fall 1 bei q = 5 | Z. 114 | **hält** | Nachgerechnet: S₀ = {3} ∪ {1, 4}, also 𝓑 = {1,3,4}. Unter B ↦ 2D₂ − B bleibt 𝓑 nur für D₂ = 1 fest; daraus folgt C₂ = 2 (Probe B = 4: 9 − 2 = 2 ∈ 𝒩). Die Bögen (4,0) und (2,1) schneiden sich bei x = 2. |
| Fall 2 | Z. 116–122 | **hält** | φ(A) = (B₀−D)² + 4CA trifft 𝒩 für genau (q−1)/2 Werte von A ∈ F_q^*. Der Sonderwert A = −C hat Δ = 0, wird also nicht doppelt gezählt. Gleichheit erzwingt D = B₀ − 2C für alle g, und zwei solche g schneiden sich bei x = 1/2. Gilt für q ≥ 5 (s ≥ 2). |
| Fall 3 | Z. 124–139 | **hält** | Die Umformung Δ = (A+2C−M)² + 4C(M−C) stimmt. Für M = C bleibt nur der Sonderwert, also r ≤ 1. Für M ≠ C tritt der Sonderfall nie ein (er erzwingt M = −A = C). Weil Q_g(0) = M² ∉ 𝒩 ist, ändert der Ausschluss von A = 0 die Zählung nicht. Die Diskriminante ist 16C(C−M) = −4k′ ∈ 𝒩. Die Polynomgleichheit gibt M₁² = M₂² und 2C₁ − M₁ = 2C₂ − M₂. Der Fall M₂ = −M₁ ≠ 0 gibt Differenzen 2M₁, −M₁, M₁ und einen Schnitt bei x = 1/2. |
| Abschluss q ≥ 7: r ≥ 4 ⇒ kollinear | Z. 141 ff. | **hält** | Lemma 1 mit r ≥ (q+1)/2 ≥ 4. |

Rechnung zu §4 (Teil B, vollständige Cliquensuche über alle 2q(q−1) Bögen durch (1,0); Verträglichkeit direkt aus Funktionswerten, nicht aus (∗); GF(9) als F₃[i]/(i²+1) mit Axiomtest): gemischte q-Büschel **0** für q = 7, 9, 11, 13; für q = 5 sind es 40. Positivkontrolle: reine q-Büschel genau 2(q − 1), wie Lemma 1 voraussagt.

### 4. §3, Abschluss und §5

| Punkt | Stelle | Urteil | Begründung |
|---|---|---|---|
| §3: reine Schicht ⇒ Büschel auf A = A₀ | §3, Z. 83 | **hält** | Lemma 1 mit q ≥ 5 ≥ 4. Die Geraden B = const und A + B = const enthalten nur q − 1 zulässige Punkte (A ≠ 0). Zurücktransformiert ist das f + λ(x − x₀) ∈ S für alle λ. |
| §3: zwei Punkte erzeugen alle q² Bögen, S = 𝒩_{c₁}\|_a | Z. 85 | **hält** | Die zweite Anwendung erfolgt am Punkt (x₁, f₁(x₁) + λ(x₁ − x₀)) des Bogens f₁ + λ(x − x₀), richtig. x − x₀ und x − x₁ spannen die linearen Polynome auf. Wegen \|S\| = q² gilt Gleichheit. a-regulär: Gleiches t heißt Differenz (m−m′)x, also punktfremd auf den sichtbaren Geraden. |
| Abschluss „lokal ⇒ Schicht“ | Z. 143 | **hält** | Jedes Punktpaar auf verschiedenen sichtbaren Geraden liegt in genau einem Bogen der Schicht (Zählung aus „paarweise ≤ 1 Punkt“ und \|S\| = q²). Der Bogen h durch u ∈ f und v ∈ g macht u oder v gemischt; das Büschel dort besteht aus genau den q Bögen der Schicht durch diesen Punkt. Der Typ ist durch Segre eindeutig. |
| §5: (r,s) = (3,2), F_a nicht kollinear, Normalform mit A₀ ∈ {2,3,4} | §5, Z. 149–153 | **hält** | r = 4 ist kollinear (Lemma 1), §4 gibt dann r ≤ 3. Von Hand: Verschiebung um −(B₁+h), Streckung mit (−h)⁻¹, A₀ = −A₁/h. Dass A₀ − 1 ≠ 0 sein muss, schließt A₀ = 1 aus. |
| §5: Liste der verträglichen Typ-b-Bögen | Z. 154–157 | **hält** | Teil C1: A₀ = 4 gibt {(4,3)}, A₀ = 3 gibt {(1,1),(2,2)} (unverträglich), A₀ = 2 gibt {(1,3),(4,0)} (verträglich). Direkt und über (∗) dasselbe. |
| §5: „genau ein P₀ bis auf Automorphismen“ | Z. 159 | **hält** | Teil C2: Die Gruppe (x,y) ↦ (x, αy + λ(x−1)), zusammen mit der Involution, hat Ordnung 40. Die Bahn von P₀ hat 40 Elemente und ist genau die Menge der 40 gemischten 5-Büschel aus Teil B. In allen 40 ist die Mehrheitsseite nicht kollinear (C2b). |
| §5: Nichtfortsetzbarkeit, Weg 1 (Nr. 368) | Z. 162 | **hält** | Der Verweis trägt über Nr. 374 (alle Lagen von PG(2,5), alle Schichten regulär, B-r) und über „Befund PG“ im Bericht zu Nr. 368 (für q = 5 ist die Bogenliste ohne Segre vollständig). Die THEOREMS-Zeile Nr. 368 selbst nennt PG(2,5) nicht; tragend ist Nr. 374. |
| §5: Nichtfortsetzbarkeit, Weg 2 ([x=1]) | Z. 163 | **hält** | Teil C3, nachgerechnet: 80 Bögen ohne (1,0), die mit P₀ verträglich sind; 4 zulässige Büschel durch (1,1), 3 durch (1,2); 0 der 12 Paare sind verträglich. Der Schluss ist richtig, denn eine Schicht über P₀ braucht je ein Büschel durch (1,1) und durch (1,2). Andere Punktpaare auf [x=1] haben verträgliche Büschelpaare (bis 3); das Argument braucht aber nur ein Paar. Belegart: endliche Rechnung, kein Handbeweis. |

**Belegart nach dieser Gegenlese:**
- q ≥ 7: Handbeweis mit einer Literaturstütze (Segres q-Bogen-Satz), fremdgegengelesen.
- q = 5: Handreduktion plus Rechnung (Nr. 374 oder Teil C3).
- Die Rechnungen in Teil A bis C prüfen die Aussagen nur für die gerechneten q, nicht den Beweis.

---

## Teil 2 – Was sich ergibt (vermutet, nicht bewiesen)

1. **§3 ((R1) ⇒ (R2)) überträgt sich vermutlich auf jede Ebene ungerader Ordnung, in der an jedem Punkt eine kombinatorische Fassung von Lemma 1 gilt.**
   - (R2) ist eine lokale Aussage: Die q Bögen einer Schicht durch u haben paarweise verschiedene Ergänzungspunkte.
   - Für a-ergänzbare Bögen durch u gibt es in jeder Ebene zwei Äquivalenzrelationen, „gleiches E“ und „gleiche Tangente in u“.
   - Ein verträgliches Büschel mit nur einem E oder nur einer Tangente hat höchstens q − 1 Bögen: Auf einer sichtbaren Geraden ist der Punkt auf der Geraden uE bzw. auf der Tangente verboten. Das ist eine Skizze, nicht ausgeführt.
   - Gebraucht würden zwei Dinge: Die dritte Klasse (in PG „gleiches c“, Schnitt nur in {V, u}) müsste eine Äquivalenzrelation mit Transversalität sein. Und das so entstehende partielle 3-Netz am Punkt u dürfte kein geschlossenes Viereck enthalten; das ist die Stelle, an der Lemma 1 2a ≠ 0 benutzt.
   - Kandidat für eine erste Prüfung: Halbkörperebenen am Translationspunkt mit den Bögen x∘x + m∘x + t (Nr. 368, Satz H).
2. **Lokale Reinheit ist vermutlich auch in den nicht desarguesschen Ebenen der Ordnung 9 richtig.**
   - Vermutung: In Hall(9), der dualen Hall-Ebene und Hughes(9) trägt kein sichtbarer Punkt ein gemischtes 9-Büschel. Das ist stärker als Nr. 374, das nur ganze Schichten prüft.
   - Mit den vorhandenen Geradenlisten wäre das eine Rechnung im Umfang von `mixed.py`.
   - Fällt die Vermutung dort, so muss ein Beweis von (R) außerhalb von PG global argumentieren, wie hier bei q = 5.
3. **Der Kern von §4 ist eine Starrheit.**
   - Zwei Typ-b-Bögen, die dieselben (q+1)/2 Bögen eines kollinearen Typ-a-Büschels meiden, sind gleich oder unverträglich. In PG folgt das aus dem Euler-Kriterium.
   - Vermutung: Das ist die lokale Form von Fables (X) („a-reguläre und b-reguläre Schichten sind nie verträglich“). Für nicht desarguessche Ebenen wäre dies die passende Zielaussage.
   - Dann folgte (R) aus drei Zutaten: (R1) für alle Bögen (Ergänzbarkeit, der Bogenteil von (E)), Punkt 1 und dieser lokalen Starrheit, jedenfalls für q ≥ 7.
   - Wegen Nr. 374 darf ein allgemeiner Beweis ohnehin q ≥ 11 annehmen.
