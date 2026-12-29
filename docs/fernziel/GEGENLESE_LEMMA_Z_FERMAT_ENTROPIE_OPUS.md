Außerhalb der Stufen. Fremdgegenlese, kein Status. `RUN_LOG`, `THEOREMS`, `STATUS` nicht angefasst.

# Gegenlese Lemma Z: Fermat-Bau (Nachtrag 357) und Entropie (Nachtrag 360)

29.12.2026 · Opus (Claude Code, Anthropic) · Autor der Vorlagen: Astra (OpenAI), also eine andere Modellfamilie · Lesestand `main @ f1f3732`

Gelesen:
- [`LEMMA_Z_KOPPLUNG_ASTRA.md`](LEMMA_Z_KOPPLUNG_ASTRA.md) und [`LEMMA_Z_ENTROPIE_ASTRA.md`](LEMMA_Z_ENTROPIE_ASTRA.md), jeweils vollständig;
- [`LEMMA_Z_BESTANDSAUFNAHME_OPUS.md`](LEMMA_Z_BESTANDSAUFNAHME_OPUS.md) §§0–3;
- [THEOREMS](../THEOREMS.md) Nr. 386 und 417–439;
- [Abnahme 2](R3_TQ_ABNAHME_2_CLAUDE.md), Nachträge 357 und 360;
- [`LEMMA_Z_GROSS_PHANTOME.md`](LEMMA_Z_GROSS_PHANTOME.md), Kopf, Korollar 2a und §7;
- [Z-T-Abnahme](R3_TQ_ZT_ABNAHME_CLAUDE.md), Nachtrag 27 (Nr. 141).

Prüfskripte: [`scripts/fernziel/gegenlese_lemma_z_fermat_entropie_opus/`](../../scripts/fernziel/gegenlese_lemma_z_fermat_entropie_opus/). Es ist eigener Code, Astras Skripte wurden nicht benutzt.

Belegarten:
- **[H✓]**: Handbeweis Zeile für Zeile nachvollzogen.
- **[R]**: eigene exakte Rechnung.
- **[E]**: eigenes Argument dieser Gegenlese, ungeprüft (C).

---

## 0. Urteil in Kürze

| Bericht | Aussage | Urteil |
|---|---|---|
| 357 §1 | Bau: Blockierung, Mindestabstand 2, ≤ 3 Punkte je Fläche, \|T\|, pc/Q = 2 + O(1/p), Lage im alten Fenster | **hält** [H✓, R: p = 5, 8, 9, 17, 32] |
| 357 §1 | Konfliktbegriff passend zu Nr. 417 / Bestandsaufnahme §1.1 | **hält** (geradeneinfach, Konflikte im Abstand 2; zugleich in der Klasse „duplikatfrei, Abstand ≤ 2“) |
| 357 §2 | Involution, Schranke (1), M/(pc) ≥ (1−e⁻²)/4 − o(1), Abstand zu Codes mit Mindestabstand 3 | **hält** [H✓, R]; Zusatz: M/(pc) ≤ 1/4 + o(1), bei p = 5 ist M = 98 (perfekt) |
| 357 §3 | Rechteckfehler (2) ≥ 1/2 − O(1/p) für jeden Graphen, jede Benennung; Vier-Werte-Test (3) | **hält** [H✓, R: p = 5 alle 120 Benennungen, 1260/3125; p = 17 Stichprobe] |
| 357 §4 | Ordnungsalternative: n ∈ {p−1, p}, G elementar abelsch | **hält** [H✓] |
| 357 §5 | punktweise Route A scheitert für allgemeine Alphabete | **hält mit Ergänzung**: Die Folge ist größer (alle p mit p − 1 Primzahlpotenz). Sie enthält auch die **Primzahlpotenzen** q = 2^k mit Mersenne-Primzahl 2^k − 1 und q = 9 (§1.5). |
| 357 §5 | „(St\*) für alle großen Primzahlen ⇒ endlich viele Fermat-Primzahlen“ | **hält** als Implikation (für θ < (1−e⁻²)/4, irgendein K > 2, beliebiges η). Analog für Primzahlpotenzen: ⇒ auch endlich viele Mersenne-Primzahlen. |
| 360 §1 | Satz E (gleichzeitig c_T, M, P₂), Eingang Nr. 386, Übertragung auf r = o(q/log q) | **hält** [H✓, R: Identitäten q = 3, 4, Matrix H(5,3)] |
| 360 §2 | gewichtete Besetzung ≥ (2/C − o(1))q | **hält** [H✓] |
| 360 §3 | Satz G: c_T = 0 oder c_T > Q/(10q), q ≥ 1000 | **hält** [H✓, R: Konstantenkette exakt in ℚ] |
| 360 §4 | Satz U: Ω_{C,K}(q^{1/4}) Modelle, für #867 Ω_C(q) Kopien | **hält** [H✓, R: Lemma C(u,2) ≤ D und (2) an 42 Modellen]; die Konstante hängt auch von K ab (Ω_{C,K}) |

Kein Fehler gefunden, der eine Aussage kippt. Die Ergänzungen in §1.5 und §2.2 ändern aber die Einordnung: Die punktweise Fassung von (St\*) über **Primzahlpotenzen** ist nach der üblichen Mersenne-Heuristik (Lenstra–Pomerance–Wagstaff) **vermutlich falsch** und nicht nur unbeweisbar. Die Teilkörper-Aussage betrifft die Einschätzung in der Bestandsaufnahme, nicht den Registertext von Nr. 418.

---

## Teil 1A. Fermat-Bau (Nachtrag 357)

### 1.1 Bau (§1) — hält

Bezeichnungen: n = p − 1 Primzahlpotenz, F = 𝔽_n, Achsen F ∪ {∞}, Symbole F ∪ {∗}. Die gewöhnlichen Richtungen sind (1, i) für i ∈ F und (0, 1) für ∞. Das sind die n + 1 = p Punkte der projektiven Geraden über F, je zwei sind unabhängig. Die Sonderbeiträge (0,1) bzw. (1,0) liegen nicht auf der eigenen Geraden der Spalte.

**Mindestabstand 2.** Jede Spalte ist injektiv: Der Sonderbeitrag liegt nicht auf ⟨Richtung⟩. Zwei Wörter im Abstand 1 hätten dieselbe Summe nur bei gleichem Beitrag. [H✓]

**Blockierung und ≤ 3 Punkte je Fläche.** Wir betrachten zwei freie Achsen k, l und ein Zielsyndrom s.
- Beide Symbole gewöhnlich: genau eine Lösung, da die Richtungen unabhängig sind.
- a = ∗: b ist eindeutig (v_l injektiv), höchstens eine Lösung. Ebenso für b = ∗.
- Der Doppelstern zählt in beiden Fällen mit. Gibt es ihn, so fehlen die gemischten Sternlösungen, weil v_l(∗) nicht auf der Geraden von l liegt.

Also 1 bis 3 Punkte je Fläche. [H✓; R: alle Achsenpaare, alle Syndrome, p = 5, 8, 9, 17, 32, Minimum 1, Maximum 3]

**|T|.** Für j ≥ 2 gewöhnliche Achsen ist die Abbildung F^j → F² surjektiv mit n^{j−2} Lösungen. Die Summe aller Sonderbeiträge ist n·(0,1) + (1,0) = (1,0), da char F | n. Bei j = 1 gilt:
- Achse ∞ mit Wert 0: Summe (1,0) − (1,0) + (0,0) = 0.
- Endliche Achse i mit Wert t: (1+t, it − 1) = 0 ⇔ t = −1, i = −1.

Daher ist |T| = 2 + (p^p − 1 − pn)/n². [H✓; R: DP nach Teilsummen gleich der Formel für p = 5, 8, 9, 17, 32. Volle Aufzählung bei p = 5 (196 Wörter) und p = 8 (342 393 Wörter), jeweils mit Abstand ≥ 2 und allen Projektionen surjektiv.] Der Wert für p = 17 stimmt mit Astras 3 231 407 272 993 502 986 überein.

**pc/Q.** Es gilt pc/Q = (n+1)(2n+1)/n² + O(1/Q) = 2 + 3/n + 1/n². Damit liegt T für feste η > 0, K > 2 und große p im alten Fenster ηQ/p³ ≤ c ≤ KQ/p. [H✓; R]

**Konfliktbegriff.** Nr. 417 und Bestandsaufnahme §1.1 verlangen (St\*) in zwei Fassungen:
- für geradeneinfache Arrays: geradeneinfache T, M über Abstand 2;
- für beliebige Arrays: duplikatfreie T, Konflikte im Abstand ≤ 2.

T hat Mindestabstand genau 2. Es liegt also in der engeren Klasse, und die beiden Konfliktgraphen fallen zusammen. Astras „Konflikte sind Paare im Hammingabstand eins oder zwei“ ist die weitere Fassung und für T gleichwertig. **Übereinstimmung.**

### 1.2 Matching (§2) — hält, mit Zusatz

**Involution.** Sei a die erste endliche Achse mit Wert 0 oder ∗.
- Tausch 0 → ∗ addiert (0,1). Ausgleich: x_∞ ↦ x_∞ − 1.
- Tausch ∗ → 0 subtrahiert (0,1). Ausgleich: x_∞ ↦ x_∞ + 1.

Die Achsen vor a bleiben ungeeignet, a bleibt geeignet, x_∞ bleibt gewöhnlich. Die Abbildung ist also eine fixpunktfreie Involution im Abstand 2. [H✓; R: je Fall etwa 1 400–1 700 Zufallswörter von T: Bild in T, Abstand 2, involutiv]

**Schranke (1).** Zwei Klassen sind ausgenommen:
- Stern bei ∞: höchstens 3p^{p−3}. Zwei endliche Achsen bleiben frei, jede Fläche hat höchstens 3 Punkte.
- Keine geeignete Achse: höchstens (p−2)^{p−2}. p − 2 endliche Werte ungleich 0 sind frei, die letzte endliche Achse und ∞ sind dann eindeutig.

Exakte Zählung [R]:

| p | x_∞ = ∗ | ohne geeignete Achse | Involutionspaare | M_inv/(pc) | (1)/(2pc) mit \|T\| | (1)/(2pc) mit Q (Astras Tabelle) |
|---:|---:|---:|---:|---:|---:|---:|
| 5 | 39 | 21 | 68 | 0.191549 | 0.132394 | — |
| 8 | 42 799 | 39 990 | 129 802 | 0.202186 | 0.153765 | — |
| 9 | 672 605 | 720 601 | 2 330 120 | 0.203783 | 0.158977 | — |
| 17 | 1.90·10¹⁷ | 4.11·10¹⁷ | 1 315 399 484 998 561 808 | 0.209701 | 0.182406 | 0.152995 |
| 32 | — | — | 6.37·10⁴⁴ | 0.212758 | 0.197240 | — |

Die Paarzahl bei p = 17 stimmt mit Astras Zahl überein, ebenso die Tabellenwerte für 17, 257 und 65537 (G5). Grenzwert: (1 − e⁻²)/4 = 0.216166.

**Zusatz [E].** Trivial gilt M ≤ |T|/2 = (Q/2)(1 + 2/p + O(1/p²)), also M/(pc) ≤ 1/4 + O(1/p). Die Konstante 0.216 ist damit bis auf den Faktor 1,16 scharf. Bei p = 5 ist das exakte Maximum-Matching perfekt, M = 98 [R, Blütenalgorithmus, eigener Code]. Es übertrifft die Involution (68) deutlich.

**Abstand zu Codes mit Mindestabstand 3:** Jede Matchingkante hat höchstens ein Ende in P. **Hält.** Der Anteil 1 − 2/p erhaltener Kanten bei einer fixierten Achse ist exakt. **Hält.**

### 1.3 Gemischter Test (§3) — hält

**Affine Form.** Jeder gewöhnliche Ausgabekanal hat die Form g = C + Ax + By mit A, B ≠ 0. Grund: Keine Eingaberichtung ist zu einer Ausgaberichtung parallel, also hat jede Eingaberichtung in der Basis der beiden Ausgaberichtungen zwei Komponenten ungleich null. [H✓]

**Abweichstellen.** Je gewöhnliche Zeile gibt es höchstens zwei Stellen mit genau einem Ausgabestern. Im Quadrat gibt es höchstens eine Doppelsternstelle. [R, p = 17: Maxima 2 bzw. 1]

**§3.1.** Die Verschiebung y ↦ y + t mit t = B⁻¹A(x′ − x) erfüllt g(x′, y) = g(x, y + t). In Charakteristik 2 gilt außerdem g(x′, y + t) = g(x, y). Die Zeilen tauschen also auf jedem Paar ihre beiden Werte, und D nimmt dort ±(N(β) − N(α)) an. Diese Werte sind ungleich null und verschieden, weil p ungerade ist.

Die Abzählung „jeder Wert höchstens p − h₀ Mal“ ist richtig. Jedes unbeschädigte Paar trägt einen Wert höchstens einmal. Daraus folgen (Σ freq²)/p² ≤ ((p−h₀)² + h₀²)/p² und (2). Mit n = 2^h ≥ 16 ist h₀ = n/2 − 4 > 0. [H✓]

[R]
- p = 5: Für **alle** Ausgabepaare, Eingabepaare, Restwerte und alle 120 Ausgabebenennungen ist die Zahl fehlerhafter Rechtecke genau 1260 von 3125. Astras Fall (Ausgaben 3, ∞, Eingaben 0, 1) ist darin enthalten. Der Wert hängt hier weder von der Benennung noch von der Lage ab.
- p = 17: Gewöhnlicher Graph, 41 Benennungen je Fall, sechs Fälle. Minimum 0.678871 ≥ 0.413788, das ist die Schranke mit h₀ = n/2.
- p = 17, abweichende Graphen (Sternwahl, Zufallswahl): Minimum 0.700183 ≥ R₁₇ = 0.261491.

**§3.2.** Teleskop: Mit a = u + (a−u) und b = v + (b−v) zerfällt Δ_aΔ_b f(z) in vier Terme Δ_sΔ_t f(z′). In jedem Term ist das Tripel (s, t, z′) gleichverteilt, also gilt die Vereinigungsschranke 4ρ_m. Die Schranke d_m ≥ R_p/4 folgt, weil ein Rechteck nur bei einer abweichenden Ecke scheitert und jede Ecke gleichverteilt ist. [H✓; R, p = 17, vier Fälle mit zufälligen Ein- und Ausgabenamen: ρ_rect ≤ 4ρ₂ und ρ₂ ≥ R_p/4, kleinstes Verhältnis ρ₂/ρ_rect = 1,14]

**Folgerung für V/S.** Separable Modelle erfüllen jedes gemischte Rechteck. Damit kostet jede lokale affin-isotope MDS-Wahl mindestens R_p/4. **Hält**, und es passt zu Nr. 436: Dort setzt Satz A einen Abstand u = o(1) voraus, hier ist u ≥ R_p/4 ≈ 1/8.

### 1.4 Ordnungsalternative (§4) — hält

Der Beweis hat zwei Schritte. [H✓]

**Projektionen sind bijektiv.** Bei Nichtinjektivität hätte das Bild höchstens die halbe Größe. Dann ergäben sich ≥ (1/2 − δ)n^{p−2} Wiederholungen in einer Projektion von T. Jede Projektion von T hat aber genau c Wiederholungen, denn T ist blockierend. Widerspruch zu (4).

**Gruppenstruktur.** Je zwei Spalten bilden einen Isomorphismus G² → G², denn ein Kernvektor gäbe zwei Modellwörter im Abstand ≤ 2 mit gleicher Projektion. Auf H = G[ℓ] liegen p injektive Bilder in H², außerhalb der Null disjunkt. Also p(|H| − 1) ≤ |H|² − 1 und |H| ≥ p − 1. Eine echte Untergruppe hätte höchstens n/2 ≤ p/2 < p − 1 Elemente (p ≥ 4).

**Fermat-Schluss.** Für ungerades primes p und n = p − 1 ist n eine Zweierpotenz, und 2^h + 1 prim erzwingt h = 2^m. Richtig.

**Hinweis.** Die Aussage braucht wörtlich gemeinsame Homomorphismen beider Kanäle. Astra sagt das selbst. Sie ist keine Strukturaussage über beliebige Schichten.

### 1.5 Reichweite (§5) — hält mit Ergänzung

**Route A punktweise.** Aus θC + C/(2K) + η/2 < 1/2 folgen θ < 1/(2C) und K > C. Für C ≥ 3 liegt die Fermat-Schicht also im Fenster, denn pc/Q → 2 < K. Sie verletzt M < θpc, denn M/(pc) ≥ 0.216 > 1/6 ≥ θ. Bei C ≥ 4 und p = 65537 gilt das auch für Astras Beispielkonstanten (θ < 5/64). [H✓, R: G5]

**Ergänzung 1 (größere Folge).** §§1–2 brauchen nur, dass n = p − 1 eine Primzahlpotenz ist; nur §3 braucht n = 2^h. Die unbedingte Folge für allgemeine Alphabete ist daher {p : p − 1 Primzahlpotenz}, zum Beispiel 5, 6, 8, 9, 10, 12, 14, 17, 18, 20, …. [R: p = 8 (n = 7) und p = 32 (n = 31) mit Primkörper]

**Ergänzung 2 (Primzahlpotenzen).** Sind p und p − 1 beide Primzahlpotenzen, so ist eine davon gerade. Nach Mihăilescu (Catalan) bleibt:
- p Fermat-Primzahl,
- p = 9 (n = 8),
- **p = 2^k mit 2^k − 1 Mersenne-Primzahl.**

Der Bau widerlegt (St\*) daher für die Primzahlpotenzen q = 8, 9, 17, 32, 128, 257, 8192, 65537, 2¹⁷, 2¹⁹, 2³¹, …, 2¹²⁷, …. Bei großen q greift dieselbe Konstante 0.216 (G5). Dieselbe Abhängigkeit von Mersenne- und Fermat-Primzahlen stand schon bei Nr. 141 (Nachtrag 27, Bau mit q = Q − 1).

Folgen:
- Für Primzahlpotenzen liegt die Schwelle q₀(C) der punktweisen Fassung oberhalb jeder bekannten Mersenne-Zahl 2^k. Der größte mir bekannte Exponent ist k = 136 279 841 (Stand Ende 2024; nicht neu nachgeprüft). Die Schwelle 65537 gilt nur für die Primzahlfassung.
- Gibt es unendlich viele Mersenne-Primzahlen, wie Lenstra–Pomerance–Wagstaff vermuten, so ist die punktweise Fassung über Primzahlpotenzen **falsch**.

**„(St\*) für alle großen Primzahlen ⇒ endlich viele Fermat-Primzahlen“.** Als Implikation korrekt. Sie braucht θ < (1 − e⁻²)/4, ein festes K > 2 und beliebiges η; die Route-A-Konstanten erfüllen das. Beweis: Kontraposition über die Fermat-Schichten. Sie sagt nichts über die Wahrheit von (St\*)_p, wohl aber über die Beweisbarkeit: Ein Beweis würde ein offenes klassisches Problem lösen. Analog: (St\*) über alle großen Primzahlpotenzen ⇒ endlich viele Mersenne-Primzahlen.

**[O] bleibt richtig.** Weder die gemittelte Route A noch Lemma Z sind widerlegt. Die Einbettung vieler solcher Schichten in ein Gesamtarray ist offen.

---

## Teil 1B. Entropie (Nachtrag 360)

### 1.6 Satz E — hält

**Matrixidentität.** Es gilt A² = (q+2)(q−1)I + (q−2)A + 2A₂. Einsetzen ergibt (A + 2I)(A − (q−2)I) = (q² − q + 2)I + 2A + 2A₂. Die Eigenwerte (q+2)(q−1) − qj treffen bei j = q und j = q + 1 genau die Ränder q − 2 und −2, keiner liegt dazwischen. Der Konstanteneigenwert ist q³(q+1). Der Raum hat q^{q+2} = q²B Punkte, also ist die J-Konstante q³(q+1)/(q²B) = q(q+1)/B. Das ist genau Nr. 386 (M₀ ⪰ 0), Satz S1: |K| ≤ B(q² − q + 2)/(q(q+1)) ⇔ U ≥ 2(q−1)B/(q(q+1)). [H✓; R: Identität und min. Eigenwert von M₀ bei H(5,3) voll (−2·10⁻¹⁴); Eigenwertlage geschlossen für q ≤ 60]

**(1a), (1b).** Geradeneinfach heißt 1ᵀA1 = 0 und 1ᵀA₂1 = 2P₂. Daraus folgt (1a) mit |S| ≥ B. Die Enden eines inklusionsmaximalen Matchings bilden eine Knotenüberdeckung. Der Rest hat Mindestabstand 3, und S1 gibt (1b). Für die Flächenschranke gilt: Eine Fläche ist eine partielle Permutation, also m_F ≤ q und 2P₂ ≤ q·C(q+2,2)·d. [H✓; R: (1a), (1b) und die Flächenschranke an eigenen Arrays q = 3 (\|S\| = 57) und q = 4 (\|S\| = 691)]

Die Arrays entstehen aus dem Summe-null-Code durch Streichen entbehrlicher Zeilen in **absteigender** Reihenfolge. Sie haben dieselben Kennzahlen wie Astras aufsteigende (P₂ = 402 bzw. 11 400, Matching 28 bzw. 345).

**Entropie.** Die Subadditivität Σ_e D(X_e) ≤ D(X) gilt, weil der Rest D ≥ 0 hat. Eine zufällige Paarung macht jedes Paar gleich wahrscheinlich. Pinsker (TV ≤ √(D/2), natürliche Logarithmen) und Jensen geben O(√(log q/q)). [H✓; R: Subadditivität für eine feste Paarung an allen drei Verteilungen, q = 3, 4]

**Die drei Verteilungen.**
1. Exakte Marginalidentität Pr(Y_e = λ) = c_{e,λ}/d. Je Label liefern die Q Wörter der Projektion zusammen Q + c_{e,λ} Urbilder. Die Min-Entropie log(d/q²) gibt D(Y) ≤ 4 log q + O(1). [R: exakt für alle e in der Projektion, q = 3, 4]
2. Matchingenden: D ≤ log(q^{q+2}/m) = 3 log q + O(1). Erhaltene Kanten mit Label λ bilden ein Matching der Schicht.
3. Kantenanfänge: Die Punktmasse ist ≤ C(q+2,2)(q−1)²/P₂(S). Erhaltene Kanten sind genau die Abstand-2-Paare der Schicht. [R: Gleichheit „erhaltene Kanten = P₂(Schicht)“ für alle (e, λ)]

Der Verlust ohne Neunormierung ist im Mittel genau 1 − C(q,2)/C(q+2,2). [R: 7/10 bzw. 3/5 exakt] Er geht additiv in E|q²p − 1| ein.

**Gleichzeitigkeit.** Markov und Vereinigung über drei Größen plus Fubini für die geschachtelte Form. Richtig. Konstanten: c_T = (1 + o(1))d/q², M ≥ m·p′ ≈ m/q² ≥ (1 − o(1))Q/q, P₂ ≥ P₂(S)/q² ≥ (1/2 − o(1))qQ. Richtig.

**Mehr Anker, r = o(q/log q).** Mit Blöcken der Größe r gilt E D(X_R) ≤ D(X)/⌊n/r⌋ = O(r log q/q). Die Totalvariation O(√(r log q/q)) ist genau dann o(1), wenn r log q = o(q). Der Kantenverlust ist ≈ 2r/(q+2), der Projektionsverlust ≈ 2r/q. Die Größen Q_r = B/q^r, M ≥ Q_r/q und P₂ ≥ qQ_r/2 sind richtig skaliert. **Hält.**

**Präzisierungen** (keine Fehler):
- (i) Satz E braucht Geradeneinfachheit nur für 1ᵀA1 = 0 in (1a). Die Route gilt also nur für geradeneinfache Arrays, anders als Route A. Für Lemma Z in der Fassung des Repos (geradeneinfach) genügt das.
- (ii) Die untere Schranke für c_T ist in (E) entbehrlich. Wegen 2P₂(T) ≤ q·C(q,2)·c_T erzwingt schon P₂ ≥ qQ/4 die Schranke c_T ≥ Q/(q(q−1)). Mit der vollen Konstante aus (E) folgt c_T ≥ (2 − o(1))Q/q². [E]

### 1.7 §2 (Besetzung) — hält

Es gilt 2P₂ = Σ_F m_F(m_F − 1), denn jedes Abstand-2-Paar liegt in genau einer Fläche. Außerdem ist Σ_{F∥ij}(m_F − 1) = c_T je Richtungspaar, da jede Fläche besetzt ist. Der gewichtete Mittelwert ist daher ≥ (2/C − o(1))q, und weil alle Richtungspaare dasselbe Gewicht c_T tragen, ist er ≤ Mittel der b_ij. Wegen b_ij ≤ q hat mindestens ein Anteil 1/C − o(1) der Richtungspaare eine Fläche mit ≥ q/C Punkten. [H✓]

### 1.8 Satz G — hält

1. **Injektivität und Normierung:** richtig. Jedes Symbol tritt auf, da zwei andere Achsen frei bleiben.
2. **A_I = G.** Aus b − A_J ⊆ A_I und b − A_I ⊆ A_J folgt A_I = b − A_J. Daraus folgt A_I − a = A_I für a ∈ A_k, k ∉ I ∪ J. Achsen in J werden über ein anderes J′ erreicht; das braucht fünf Achsen, also q ≥ 5. Die Invarianz unter I erbt A_I von A_J. Eine nichtleere G-invariante Teilmenge ist G. [H✓; R: Fermat-Modell p = 5, 17: alle Zweiersummen = G = 𝔽_n²]
3. **c_T ≥ DQ/q².** Jedes Restsyndrom kommt ≥ q^{q−4} Mal vor. Bei D = 0 gibt es genau eine Darstellung, also c_T = 0. [H✓; R: Fermat D = 2q − 1, c ≥ DQ/q²]
4. **Kollisionen.** Es gilt Σ_{g≠0} r_i r_j = Σ_z s(s − 1) ≤ D(D + 1), die Konzentration auf eine Stelle ist maximal. Außerdem L = q²(q − 1), Σ_{g≠0} R² ≥ L²/q², qL − L²/q² = q²(q − 1) ≤ q³. [H✓; R: Identität exakt am Fermat-Modell]
5. **Konstanten** für q ≥ 1000, D ≤ q/10 [R, exakt in ℚ; alle Terme fallen in q]:
   - Summe/q⁴ ≤ 0.0111 ≤ 0.012;
   - Markov: < 0.75q Achsen schlecht, also ≥ 3 gute Achsen;
   - Masse außerhalb U ≤ 0.16q², daher |U| ≥ 0.84q;
   - Dreiecksungleichung |A Δ (A+g)| = 2(q − r(g)) ⇒ r ≥ 0.8q auf H, also |H| ≤ 1.25q < 1.26q = 1.5·0.84q (knapp, aber richtig).
6. **Untergruppe.** Die Translate U − u, U − v ⊆ H überlappen in > |U|/2. Zwei Mengen U ∩ (U + h) der Größe > |U|/2 schneiden sich, daher ist H differenzabgeschlossen. [H✓]
7. **Quadrat.** Trivialer Schnitt, weil sonst 0.64q² ≤ D(D + 1) ≤ 0.0101q². Damit gilt |H_i||H_j| ≥ 0.7056q² > |G|/2, also H_i ⊕ H_j = G. Bei drei Untergruppen sind alle gleich groß, |G| ist ein Quadrat, aber (q−1)² < q² − D < q². [H✓]

**Lage zum neuen Fenster.** D > q/10 gibt c_T > Q/(10q) ≫ 2CQ/q², sobald q > 20C. Für den Fermat-Bau ist c/(8Q/q²) ≈ 4,7 / 65 / 16 385 bei p = 17 / 257 / 65537 (G4). **Hält.**

### 1.9 Satz U — hält

1. **Lemma C(u,2) ≤ D_jk.** Zwei Elemente x ≠ y im Schnitt geben zwei verschiedene Darstellungen derselben Summe. Bei festem Summenwert w mit P_w solchen Paaren ist s(w) ≥ 2P_w, also s(w) − 1 ≥ P_w, und summiert ΣP_w ≤ D_jk. [H✓]
2. **Ungleichung (2).** Cauchy auf N(a) = #{j : a ∈ U_j}, dazu u ≤ 1 + √(2D) und Jensen über alle geordneten Paare. Es gilt s ≤ q(q − 1) ≤ q². [H✓]
3. **(3).** Abschätzung m_F(m_F − 1) ≤ a_ij(m_F − 1) + q·e_F mit m_F ≤ q. Je Richtungspaar ist Σ(m_F − 1) = c_T und Σe_F = e. [H✓]
4. **Folgerung.** Mit Ē a ≥ (2/C − o(1))q und Ē t ≤ O_K(q^{3/4}) folgt r = Ω_{C,K}(q^{1/4}); die Konstante hängt auch von K ab. Mit t ≤ 3 folgt r ≥ (2/(3C) − o(1))q. Ein Modell mit D̄ = o(q²) hat Ē t = o(q). [H✓]

[R] Lemma und (2) wurden an 42 Modellen geprüft:
- Fermat p = 5 (alle Achsen) und p = 17 (acht Achsen), dort ist max t_ij = 3;
- 40 Zufalls- und Nebenklassenmodelle in ℤ/N, q = 6, 7, 9, 11.

**Präzisierung.** Die Kopfzeile nennt „Summenmengen der Größe mindestens q² − O(q)“, der Beweis braucht nur das Mittel D̄_l ≤ Kq je Modell. Das ist schwächer und genügt.

---

## Teil 2. Strategieprüfung

### 2.1 Reicht „keine blockierende Schicht mit (E)“ für Lemma Z? — Ja

**Zielsatz (Z_E)** [E, Formulierung mit Reserve]. Für jedes C ≥ 4 gibt es q₀(C), so dass für q ≥ q₀(C) keine Schicht T ⊆ [q]^q mit diesen Eigenschaften existiert:
- (i) Mindestabstand ≥ 2;
- (ii) T trifft jede 2-Fläche;
- (iii) c_T ≤ 2CQ/q²;
- (iv) M(T) ≥ Q/(2q);
- (v) P₂(T) ≥ qQ/4.

**(Z_E) ⇒ Lemma Z.** Ein geradeneinfaches Fensterarray mit d ≤ CQ liefert nach Satz E für q ≥ q₁(C) eine Schicht mit c_T ≤ (C + o(1))Q/q², M ≥ (1 − o(1))Q/q und P₂ ≥ (1/2 − o(1))qQ, also mit (i)–(v). Die o(1) sind explizit O(√(log q/q)), q₁ ist effektiv. Eine untere Schranke für c_T ist nicht nötig (§1.6 (ii)). (Z_E) darf punktweise in q gelten. Für Primzahlen allein folgt Lemma Z für Primzahlen.

**Ist (Z_E) schwächer als (St\*)?** Ja, in zwei Richtungen:
- Fenster: c_T ∈ [Q/(q(q−1)), 2CQ/q²] statt [ηQ/q³, KQ/q], also um den Faktor q kleiner.
- Zusatzannahme (v): Ein positiver Anteil der Richtungspaare hat Flächen mit Θ(q) Punkten.

(iv) ist für sich (St\*) mit θ = 1/(4C) auf diesem Teilfenster. **Keine bekannte Konstruktion verletzt (Z_E).**
- Fermat: Faktor q zu groß (Satz G).
- Baer und Korang-3-Lifts: c_T ≥ Q/q, außerhalb.
- Additive Modelle: Satz G.
- Vereinigungen weniger Modelle: Satz U.

**Was der Übergang kostet.**
- Nur geradeneinfache Arrays (§1.6 (i)).
- Die gemeinsame Realisierung in S geht verloren, wie Astra sagt.

**Verschärfung [E].** Man darf (Z_E) zusätzlich unter die Erblichkeitsannahme stellen: Für r = o(q/log q) erfüllen fast alle Teilschichten von T (weitere r − 2 Achsen fixiert) die r-Anker-Fassung von (E). Das folgt aus Satz E mit r Ankern und Fubini, denn eine r-Anker-Schicht von S ist eine (r−2)-Teilschicht einer 2-Anker-Schicht. Damit ist das Ziel noch einmal schwächer.

**Was genau zu beweisen ist.** Eine Strukturaussage für blockierende, geradeneinfache T mit kleinem Überschuss c_T = O(Q/q²), in denen für einen Anteil ≥ 1/C der Richtungspaare Flächen mit ≥ q/C Punkten liegen. Daraus muss ein Widerspruch zu (iv) oder (v) folgen. Die fehlende Brücke ist die in Astras §5: gemeinsame Symbolmengen schwerer Flächen aus **verschiedenen** Restkontexten in eine gemeinsame Summenstruktur zwingen. Danach greifen G und U.

**Vorbehalt.** Ob (Z_E) für allgemeine Alphabete wahr ist, ist ungeprüft. Der Fermat-Bau hat gezeigt, dass solche Ziele an Sonderalphabeten kippen können. Das ist Auftrag 2 in §2.4.

### 2.2 Vom Fermat-Bau berührte Einträge Nr. 417–439

| Nr. | Inhalt | berührt? |
|---|---|---|
| 417 | Korollar 1b′, Route A | **Reduktion gültig (B).** Der Zusatz „offen bleibt (St\*) im Fenster“ ist als **Ziel** überholt. Punktweise ist (St\*) für allgemeine Alphabete falsch, für Primzahlpotenzen falsch, falls es unendlich viele Mersenne-Primzahlen gibt, und für Primzahlen nur um den Preis der Fermat-Frage beweisbar. Neues Ziel: (Z_E). Die gemittelte Fassung (§6.3) ist nicht widerlegt. |
| 418 | Korang 3/4, Baer, Lemma 8 | **Registertext gültig.** Korollar 2a („reines Phantom im ebenen Modell ⇒ K ist F_s-Unterraum“) ist ein Satz **innerhalb** des Korang-3-Modells; T ist kein Lift über 𝔽_p. **Widerlegt** ist die Einschätzung „alle bekannten Mechanismen mit wachsendem M/c_T brauchen einen echten Teilkörper; bei Primzahlen keiner bekannt“. Sie steht in der Bestandsaufnahme §0.4, §1.2 „Teilerfolg“ und den Zeilen 349/360, ähnlich in `GROSS_PHANTOME` §7.4. Bei q = 17, 257, 65537 ist M/c_T ≈ q/4 ohne Teilkörper; der Mechanismus ist ein **fremder Körper** 𝔽_{q−1} plus ein Zusatzsymbol. Nachtrag 357 sagt „Nr. 418 ist für Primzahlen falsch“; das ist zu stark und betrifft nur die Einschätzung. |
| 419, 422, 423, 426, 431 | (St\*) Korang 3 über Primkörpern | gültig, nicht berührt (Klasse der Korang-3-Lifts) |
| 433, 434 | zwei/drei parallele Blätter | gültig. Die Fermat-Schicht liegt nicht in der Klasse: Sie ist über 𝔽_{p−1} linear, nicht über 𝔽_p. Außerdem greifen die Schranken erst ab p > 2^{117}. |
| 435 | Normkurve, δ ≤ 1 | gültig, nicht berührt |
| 436, 437 | Blattmodell, Benennung | gültig. §3.2 des Fermat-Berichts bestätigt, dass die Eingangsvoraussetzung von Satz A/V hier verletzt ist (u ≥ R_p/4). |
| 420, 421, 424, 425, 427–430, 432, 438, 439 | MDS p = 11, Stärke 5 | nicht berührt |

### 2.3 Korang-Ergebnisse im neuen Fenster

Für einen Korang-r-Lift gilt c_T = δq^{q−r}. Das neue Fenster c_T ∈ [Q/(q(q−1)), 2CQ/q²] entspricht δ ≈ (c_T q²/Q)·q^{r−4}. Außerdem verlangt (iv) wegen M(T) ≤ q^{q−r}τ_W die Schranke τ_W ≥ q^{r−3}/2. [E]

| Korang | Lage im neuen Fenster | Folge für Nr. 418–435 |
|---|---|---|
| 3 | δ′ = c_T q/Q ≤ 2C/q < 1: **kein** Lift mit c_T > 0 | Nr. 418 (Korang-3-Teil), 419, 422, 423, 426, 431 bleiben gültig, werden für Lemma Z über (Z_E) aber **nicht mehr gebraucht** |
| 4 | δ ∈ [2, 2C] (beschränkt, ≥ 2 wegen (v)); nötig wäre τ_W ≥ q/2 | Lemma 8 (Nr. 418), Normkurventeil von 419 und Nr. 435 behandeln δ ≤ 1. Das liegt **unterhalb** des Fensters, die Sätze sind nur noch Methode und Basisfall. Offen ist (St\*) für Korang 4 bei 2 ≤ δ ≤ 2C mit τ_W < q/2, für beliebige Spaltenmengen. |
| 5 | δ = Θ(q) | bisher nichts |
| allgemein | Nr. 433, 434 (alle c), 436 Satz V/A, 437 | gültig. 433 und 434 schließen (E) in ihren Klassen direkt aus: M ≤ Õ(√p)·c bzw. Õ(p^{2/3})·c, also o(Q/p) im neuen Fenster. 436 Satz R wird schwach: d_m ≫ min((m/p)², mc/Q) ≈ m/p². |

### 2.4 Nächste Aufträge (höchstens drei)

1. **Korang 4 im neuen Fenster (Lift-Teil von (Z_E)).** Für Primzahlen p ≥ p₀(C), jede zulässige Spaltenmenge K ⊂ 𝔽_p⁴ und jede W-Schicht mit 2 ≤ δ ≤ 2C ist τ_W < p/2 zu zeigen (schon τ_W = o(p) genügt). Erster Schritt: Normkurve, δ = 2, als Fortsetzung von Nr. 435. Vorhersage: machbar mit den Werkzeugen aus Nr. 419/435; schließt die einzige Lift-Klasse im Fenster.
2. **Gegenprobe zu (Z_E) (Moonshot, wie #867).** Gesucht sind unendlich viele Alphabetgrößen q mit einer Schicht, die (i)–(v) erfüllt, oder ein Hindernis, warum das nicht geht. Additive Bauten scheiden aus (G, U). Kandidaten sind nichtadditive: Quasigruppen- oder Loop-Modelle, verkettete Fermat-Bauten mit mehreren Zusatzsymbolen. Dazu eine exakte kleine Messung (q = 4, 5, SAT/ILP): größtes P₂ und M unter c_T ≤ 2CQ/q². Fällt (Z_E) für allgemeine q, gilt dasselbe Urteil wie für (St\*).
3. **Strukturlemma für schwere Flächen (Astras §5).** Unter (i)–(v) und der Erblichkeit aus §2.1 ist zu zeigen: Schwere Flächen in vielen Richtungen erzwingen auf Ω(q) Symbolen je Achse eine gemeinsame approximative Summenstruktur mit kleinen D̄. Danach schließen Satz G und Satz U den Fall. Das ist der eigentliche offene Kern.

Vor jeder Arbeit an (Z_E): Satz E, G und U nach dieser Gegenlese als B eintragen (Abnehmer). Für Nr. 417 den Zielvermerk anpassen und die Einschätzung zu Teilkörpern in der Bestandsaufnahme korrigieren.

---

## Reproduktion

```
bash scripts/fernziel/gegenlese_lemma_z_fermat_entropie_opus/run_all.sh
```

Python 3.10+ mit numpy, keine Zufallswahl ohne festen Seed, etwa 55 s. Das Skript prüft zuerst `SHA256SUMS` und vergleicht dann mit `referenz.txt` (ohne Zeiten); SHA-256 von `referenz.txt`: `7801fba7c9467eecf9c24d6a65c14c9395c37b46fe57b37ed72c7d03f8686a05`.

| Datei | Inhalt |
|---|---|
| `feld.py` | 𝔽_n (prim, 2^k) und der Bau |
| `matching.py` | Blütenalgorithmus mit Selbsttest (Petersen, Dreieck, Fünfkreis) |
| `g1_fermat_bau.py` | §§1–2 (lokal, DP, Involution, volle Aufzählung p = 5, 8, Maximum-Matching p = 5) |
| `g2_rechtecktest.py` | §3 (p = 5 vollständig, p = 17 Stichprobe, Vier-Werte-Test) |
| `g3_satz_e.py` | Satz E: Matrixidentität, (1a), (1b), Marginalidentität, Subadditivität, Schichtzählungen |
| `g4_satz_g_u.py` | Satz G (Konstanten exakt, Fermat-Modell), Satz U (Lemma, (2)), Fensterlage |
| `g5_reichweite.py` | Tabelle 17/257/65537 exakt, Route-A-Konstanten, Primzahlpotenz-Alphabete |

Nicht gerechnet: Maximum-Matching für p ≥ 8 (nur die untere Schranke durch die Involution); die Rechteckschranke für p = 17 nur an Stichproben von Benennungen (alle 17! sind nicht machbar); Satz G und U asymptotisch nur als Handbeweis.
