Außerhalb der Stufen, kein Status. Gegenlese, keine Abnahme.

# Gegenlese: Hall-Ausschluss durch Baer-Kosetten und Hüllkurve (Dot, Nachtrag 335)

29.12.2026 · Opus (Anthropic), andere Modellfamilie als der Autor (Dot, OpenAI) · Branch `claude/busy-tesla-g44nd6` (Basis `main` `aa15da4`). Gegenstand: [`STAERKE5_HALL_BAER_KOPPLUNG_DOT.md`](STAERKE5_HALL_BAER_KOPPLUNG_DOT.md), Prüfer [`scripts/fernziel/staerke5_hall_baer_kopplung_dot/`](../../scripts/fernziel/staerke5_hall_baer_kopplung_dot/). Eingang: THEOREMS Nr. 401, 410–413, 416, 427, 428; [`STAERKE5_ADDITIV_FABLE.md`](STAERKE5_ADDITIV_FABLE.md) Lemma 1, 2a. Eigene Prüfskripte: [`scripts/fernziel/gegenlese_hall_baer_kopplung_opus/`](../../scripts/fernziel/gegenlese_hall_baer_kopplung_opus/). RUN_LOG, THEOREMS, STATUS nicht angefasst.

Bezeichnungen wie bei Dot, mit s statt p für den kleinen Körper: q = s², n = q − s − h sichtbare geerbte, r = s − 1 + h sichtbare Baer-Klassen, |K| = q − s + 1 − h, t = s + 1 + h.

## Teil 1 – Urteil

### Gesamturteil

**Der Ausschluss hält.** Ich habe keinen Fehler gefunden, der eine der behaupteten Aussagen kippt. Es gibt Wortlaut- und Begründungskorrekturen (K1–K4) und Präzisierungen (P1–P3), keine davon ändert ein Ergebnis.

| Aussage (Dot) | Urteil | Belegart nach dieser Gegenlese |
|---|---|---|
| Kein Bogen der Form in Hall(s²), s ≥ 17 ungerade Primzahlpotenz, alle Typen, ohne Additivität | **hält** | Handbeweis Dot, von Hand nachgeprüft (§1–§4, §8); Literatur im Original geprüft |
| Dasselbe für s = 11, 13 (alle Typen) und s = 9 Typ dd | **hält**, Profilteil nur per Codelesung | Handbeweis plus Rechnung Dot (`profiles.py`, reproduziert); Außenseiter-Zellen unabhängig nachgerechnet |
| Dasselbe für s = 7, alle drei Typen | **hält** | Rechnung Dot reproduziert; Vollständigkeit und Stufe 1 unabhängig vollständig nachgerechnet, Stufe 2 für h = 1 vollständig, für h = 2 an 8 von 419 Resten |
| Planaritätslemma (§4) | **hält** | von Hand |
| Kurve (C), Irreduzibilität, Fernform-Widerspruch (§8) | **hält** | von Hand; Kurvenidentität für s = 7, 11, 13 nachgerechnet |
| Dreikanal-Schluss (§6) | nur überflogen, plausibel; nicht mehr nötig | – |
| s = 9 dh/hh, Vermutung B | offen, wie bei Dot | – |

Die Abhängigkeiten sind sauber getrennt, und das ist für die Einordnung wichtig: **s ≥ 17 braucht nur** Fables Lemma 2a (Bogenform), Ball–Lavrauw Satz 39 (Segres Hüllkurve), Segres Ovalsatz und elementare Zählung. Die Kegelschnittschranke aus Ball–Lavrauw, *Planar arcs*, Satz 2 (Schranke (F)) wird nur für s = 7, 9, 11, 13 gebraucht.

### Schwerpunkt 1: §1 Eingang

**A1 „Genau zwei Löcher je sichtbarer Geraden, keine drei kopunktal“ – hält mit Korrektur K1 (Wortlaut).** Die q − 1 Geraden L_j(c) stammen aus q − 1 verschiedenen Parallelklassen der affinen Ebene A(Z_T), schneiden sich also paarweise in genau einem Punkt. Ohne Dreierpunkt liegen auf jeder sichtbaren Geraden q − 2 verschiedene Schnittpunkte, es bleiben genau zwei Punkte, die auf keiner anderen sichtbaren Geraden liegen. Das gilt für Baer-Kosetten und geerbte Geraden gleichermaßen.

*K1.* Dot begründet „keine drei kopunktal“ mit „ein von null verschiedenes Wort mit fünf Nullstellen“. Das setzt Additivität voraus (c − z muss ein Codewort sein). Für die beanspruchte Fassung ohne Additivität lautet der Schluss: Liegt z auf drei der Geraden, so stimmen die Codewörter c und z an X, Y und drei Stellen aus J überein, also an fünf Stellen; bei Mindestabstand q − 2 folgt c = z, aber z_W = 0 ≠ c_W. Das ist der Inhalt von Fable Lemma 2 (a) (dort ebenfalls als c − z geschrieben). Ebenso ist A(Z_T) ohne Additivität zwar eine affine Ebene (Bruck-Ergänzung des Netzes der Defizienz 2, q > 4), aber nicht notwendig eine Translationsebene; das stört nicht, weil die Annahme ohnehin „isomorph zur Hall-Ebene“ lautet und die Bogenform rein inzidenzgeometrisch ist.

**A2 Dualbogen K und t – hält.** Die Gerade y = mx + c entspricht dem Punkt (m, c, 1) der dualen Ebene, die Ferngerade dem Punkt V∞ = (0, 1, 0); drei Geraden sind genau dann kopunktal, wenn die Dualpunkte kollinear sind. Zwei geerbte Geraden haben verschiedene Steigungen, also liegt V∞ auf keiner Verbindung zweier Bogenpunkte. |K| = n + 1 = q − s + 1 − h, t = s + 1 + h.

*P1 (Präzisierung, trägt §8 und §9).* Punkte der ursprünglichen Ebene sind Geraden der K-Ebene. Ein affiner Punkt z ist genau dann eine Tangente von K, wenn genau eine geerbte sichtbare Gerade durch z geht. Dots „Tangentenpunkt“ meint genau das, und Φ ist damit ein Polynom in den Punktkoordinaten (x, y, 1) der Hall-Ebene. Ein Punkt der Ferngeraden ist genau dann eine Tangente in V∞, wenn seine Richtung keine sichtbare geerbte Steigung ist: die s + 1 reellen Richtungen und die h verborgenen geerbten. Diese Übersetzung steht bei Dot nur implizit; sie sollte in einer Endfassung ausdrücklich stehen.

### Schwerpunkt 2: §2 Hüllkurve, freie Punkte, globale Schranke

**Literatur im Original geprüft** (arXiv-PDFs lokal in Text umgewandelt und gelesen):

- Ball–Lavrauw, *Arcs in finite projective spaces*, arXiv:1908.10772v2, Theorem 39: „Let m ∈ {1, 2} such that m − 1 = q modulo 2. If A is an arc of PG(k − 1, q) of size q + k − 1 − t, where |A| ≥ mt + k − 1, then there is a homogeneous polynomial in k variables φ(Z), of degree mt, […] with the property that for all {y_1, …, y_{k−2}} ⊂ A: G(X, y_1, …, y_{k−2}) = f_{\{y_1,…,y_{k−2}\}}(X)^m. Moreover, φ(Z) is unique.“ Mit k = 3, m = 2 (q ungerade): |K| ≥ 2t + 2, Grad 2t, Einschränkung auf das Büschel von y gleich dem Quadrat des (skalierten) Tangentenprodukts f_y; f_y ist nicht null. Dots Größenbedingung s² − 3s − 3 − 3h ≥ 0 ist richtig umgerechnet und gilt ab s = 7.
- Ball–Lavrauw, *Planar arcs*, arXiv:1705.10940v4 (= JCTA 160 (2018)), Theorem 2 wörtlich: „An arc in PG(2, q), q = p^{2h}, p ≠ 2, of size at least q − √q + 3 + √q/p is contained in a conic.“ Einzige Voraussetzung p ≠ 2; „at least“, keine untere Schranke für q. Schwellen: q = 49: 46, q = 81: 78, q = 121: 114, q = 169: 160. Damit ist ein nicht konischer Bogen höchstens q − s + 3 groß (s prim) bzw. q − s + 2 + s/ℓ (s = ℓ^a), und (F) f ≤ 2 + h bzw. f ≤ 1 + h + s/ℓ (s = 9: f ≤ 4 + h) ist richtig.

*K2 (Zitierhinweis).* Die arXiv-Seite von 1705.10940v4 vermerkt: „The error in the differentiation argument has been corrected.“ Dot verlinkt die Fassung auf der Autorenseite (`web.mat.upc.edu`, von hier aus nicht erreichbar) und zitiert JCTA. Ich habe v4 gelesen. Für die Endfassung bitte v4 als gelesene Fassung nennen. Satz 2 selbst ist in v4 wie oben.

*Nebenbefund.* Theorem 40 in 1908.10772v2 ist gedruckt als „size at least mq/(m − 1) + k − 1“, für m = 1 sinnlos und für m = 2 leer. Dot vermeidet Satz 40 bewusst und leitet die gemeinsame Erweiterung selbst her. Das ist richtig so.

**B1 Nichtkonizität (§2.1) – hält.** Nachgerechnet: K ∩ Π = {V∞} und keine K-Sekante unter den Π-Geraden (ein Punkt einer sichtbaren Baer-Kosette liegt auf höchstens einer geerbten Geraden; reelle Fernpunkte liegen auf keiner geerbten). Ein Kegelschnitt durch V∞ hat die Form c(αm + βz) + Q(m, z); beide Gruppen ≠ 0. Er kann nicht für Π₀ und Π₁ = diag(1, λ, 1)Π₀ zugleich über F_s definiert sein (Quotient der Koeffizientengruppen ändert sich um λ ∉ F_s). Für das andere Π: höchstens 4 Π-Punkte und 4 Π-Tangenten; Inzidenzen 2S + U = q + 1 + s(a + 1), Sekanten brauchen einen fehlenden Punkt, also S ≤ a(s + 1) + (s + h − a) = s + h + sa. Daraus q − s − 3 − 2h − sa ≤ 0, mit a ≤ 3 falsch für s ≥ 7. Richtig.

**B2 Freie Punkte als doppelte Linienfaktoren – hält.** P frei ⇒ Φ verschwindet auf P^⊥ an den |K| verschiedenen Punkten P^⊥ ∩ y^⊥ (Py Tangente, verschieden, weil P auf keiner Sekante liegt), |K| > 2t, also P^⊥ | Φ; nach Abteilen verschwindet der Rest (Grad 2t − 1 < |K|) an denselben Punkten, weil P^⊥ auf y^⊥ einfach bei Py verschwindet und f_y² dort doppelt. Umkehrung: P^⊥ | Φ ⇒ alle Py Tangenten ⇒ P frei (P ∉ K; für P ∈ K ist Φ|_{P^⊥} = c f_P² ≠ 0). Folgerung f ≤ t aus dem Grad: richtig, und **das ist alles, was §4 braucht**.

**B3 Simultane Erweiterung – hält.** Nachgeprüft: Ψ (Hülle von K ∪ {P}, Grad 2t − 2, Größenbedingung erst recht erfüllt) und Φ/(P^⊥)² stimmen auf jedem y^⊥ bis auf c_y überein; an y^⊥ ∩ z^⊥ (Sekante yz) sind beide Werte ≠ 0, weil P nicht auf yz liegt; also gleiche Konstante, Differenz verschwindet auf |K| > 2t − 2 Geraden. Ein weiterer freier Q bleibt Linienfaktor von Ψ und ist wegen der Umkehrung (jetzt mit P als Bogenpunkt) frei bezüglich K ∪ {P}. Iteration richtig; K ∪ {freie Punkte} ist ein Bogen, nicht konisch (B1), Größe ≤ q − s + 3. Also (F).

**B4 Paritätspunkt – hält.** |K| − τ(P) = 2σ(P). |K| ≡ 1 + h (mod 2), weil s² − s gerade ist. Für h gerade ist τ ungerade ≤ 2t, also ≤ 2t − 1; nach Abzug der V∞-Tangente L = 2t − 2 = 2t − 1 − e mit e = 1. Für h ungerade L = 2t − 1. Die V∞-Tangente ist bei P = P(E) stets vorhanden, weil g_E reelle Richtung hat (P1).

### Schwerpunkt 3: §3–§4 Kappe, Projektionsebenen, Planarität

**C1 Kappe S ⊂ PG(3, s) – hält.** Kosette von β_λ: {z ∈ W ⊗ V : (ℓ_λ ⊗ id)(z) = a_λ}, Kern λV. (ℓ_1, ℓ_2) ist ein Isomorphismus W → F_s², tensoriert W ⊗ V → V², also schneiden sich zwei Kosetten in genau einem Punkt, und eine dritte geht genau dann hindurch, wenn die (bis auf Skalar eindeutige) Relation der drei ℓ auch die a annulliert, d. h. die drei Punkte [ℓ : a] kollinear sind.

**C2 Ebenen ↔ gewöhnliche Geraden g_E – hält.** Eine Ebene mit zwei Kappenpunkten enthält J nicht (die Projektion auf W* wäre sonst eindimensional). Also E: ℓ(b) + v(a) = 0, v ≠ 0, und g_E = {v(z) = −b} ist eine F-Gerade mit reeller Steigung. Schnitt mit einer Kosette: die Abbildung z ↦ ((ℓ_λ ⊗ id)z, (id ⊗ v)z) hat Rang 3 (Kern ker ℓ_λ ⊗ ker v eindimensional), Bild {(a, w) : v(a) = ℓ_λ(w)}. Lösbar genau für P_λ ∈ E, dann s Punkte. Die k Schnittgeraden in g_E ≅ AG(2, s) haben verschiedene Richtungen, schneiden sich paarweise, ohne Dreierpunkt. Richtig.

**C3 Ungleichung (H) – hält.** Auf C_λ ∩ g_E liegen k − 1 Baer–Baer-Punkte; jeder weitere Punkt liegt auf keiner weiteren Kosette (sonst läge deren P_μ in E), ist also Loch oder liegt auf genau einer geerbten Geraden, ist dann Tangente durch P(E), verschieden von der V∞-Tangente. Für nicht freies P(E) also k(s − k + 1) − H(E) ≤ L. Richtig.

**C4 Planarität für s ≥ 17 – hält.** Nachgerechnet:
- Zwangsfreiheit: H_k > 2k ⇔ k(s − k − 1) > L; Minimum über k ∈ [3, s − 4] ist 3s − 12; L = 2s, 2s + 3, 2s + 4 für h = 0, 1, 2; 3s − 12 > 2s + 4 ⇔ s ≥ 17 (bei s = 17, h = 2: 39 > 38).
- Fall m ≤ s − 4: Projektion von a ∈ S liefert r − 1 verschiedene, nicht kollineare Punkte (sonst Dreiergerade bzw. S eben); nach de Bruijn–Erdős (Dots Beweis über MMᵀ = J + diag(d_i − 1), positiv definit, ist richtig) mindestens r − 1 Verbindungsgeraden, also mindestens r − 1 aufgespannte Ebenen durch a, alle mit 3 ≤ k ≤ m ≤ s − 4, alle frei. Zählung r(r − 1) ≤ f(s − 4) ≤ t(s − 4); Differenzen r(r − 1) − t(s − 4) = 6, s + 8, 2s + 12 nachgerechnet. Widerspruch.
- Fall m ≥ s − 3: Ebenen durch a ∉ E₀ und ein Paar aus E₀ ∩ S sind paarweise verschieden (Schnitt mit E₀ ist eine Gerade, trägt höchstens zwei Kappenpunkte); jede hat 3 ≤ k ≤ r − m + 2 ≤ 6 ≤ s − 4 Punkte (braucht s ≥ 10), ist also frei; C(s − 3, 2) > s + 3 ≥ t. Widerspruch.

Damit ist S eben. Dieser Teil benutzt nur f ≤ t (B2), nicht (F).

### Schwerpunkt 4: §8 Normalform, Kurve, Bézout – der Kern

**D1 Ebener Block ⇒ Kegelschnitt – hält.** Nach Verschieben zweier Blockkosetten durch 0 erzwingt die Ebene durch die Anker (ℓ_1, 0), (ℓ_2, 0) b = 0 (ℓ_1, ℓ_2 unabhängig), also v(a_λ) = 0 für alle Blockkosetten: alle Offsets auf einer reellen Geraden ker v. Die b Punkte [ℓ : f] mit E = [0 : 0 : 1] bilden einen Bogen in PG(2, s). Für b = s + 1 (hh, ganzer sichtbarer Block) unmöglich (s + 2 Punkte, s ungerade). Für b + 1 = s + 1: Segre. Für b + 1 = s: Dots Zählbeweis (§6) nachgerechnet: ohne freien Punkt haben alle q² + 1 Außenpunkte τ ∈ {1, 3} (Parität, Lemma D mit t = 2, Größe s ≥ 6), daher (s² − 1)/2 Dreifachpunkte und 3(s² − 1)/2 Tangentenpaare mit Außenschnitt, gegenüber direkt C(2s, 2) − s = 2s² − 2s; Differenz (s − 1)(s − 3)/2 > 0. Ein freier Punkt ergänzt zum Oval. Richtig, für jede ungerade Primzahlpotenz s ≥ 7.

**D2 Normalform (Q) – hält.** Die Tangente in E ist eine ℓ-Richtung außerhalb des Blocks (sie muss nicht im ganzen Netz fehlen; das braucht der hh-Rest bei s = 7). Alle benutzten Umformungen (gemeinsamer F-Skalar, reelle GL₂ auf V, Translation, reelle Streckung von y) sind Kollineationen der desarguesschen Ebene, die die Ferngerade festlassen und reelle/nichtreelle Steigungen erhalten; damit bleibt K ein Bogen desselben Typs und hat seine eigene Hülle Φ. Kegelschnitt durch E mit Tangentenrichtung ℓ_∞: Q(ℓ_1, ℓ_2) + κ f ℓ_2 = 0, ohne ℓ_1²-Term entartet, also f_t = α + βt + γt², γ ≠ 0. Nach Abziehen von α + βt (Translation in y) und Streckung: Im x = t Re x, Im y − t Re y = t². Richtig.

**D3 Kurve (C) vom Grad 2s − 1 – hält.** Von Hand nachgerechnet: aus d′a² − b′ac = b′² mit a = (x + x^s)/2, b′ = (x − x^s)/(2θ) usw. folgt nach Multiplikation mit 4θ² genau θ(x + x^s)(x^s y − x y^s) − (x − x^s)² = 0 (die innere Klammer vereinfacht sich zu 2(x^s y − x y^s)), nach Division durch x² die Form (C). Höchste Form θ x^{s−1}(x^{s−1} y − y^s): x-Multiplizität genau s − 1. Rechnerisch: alle Punkte mit x ≠ 0 der s Kosetten (Q) liegen auf F = 0 (294, 1210, 2028 Punkte für s = 7, 11, 13; eigenes Modell F_s[θ]/(θ² − N)).

**D4 Absolute Irreduzibilität – hält.** y = xz gibt z^s − z = R(x) = −(1 − x^{s−1})²/(θ x^s (1 + x^{s−1})). An einer Nullstelle x₀ von 1 + x^{s−1}: einfache Nullstelle (Ableitung (s − 1)x₀^{s−2} ≠ 0), Zähler 4 ≠ 0, also einfacher Pol. Mit w = 1/z und Multiplikation mit π w^s: (πR) w^s + π w^{s−1} − π, Eisenstein am Bewertungsring von x₀ (Leitkoeffizient Einheit, übrige durch π teilbar, Absolutglied Bewertung 1). Inhalt von F als Polynom in y: ggT(1 + x^{s−1}, (1 − x^{s−1})²) = 1. Gauß. Gilt für s = ℓ^a.

**D5 Tangentenzählung und Bézout – hält.** Jede Blockkosette hat q − 2 = (r − 1) + n Punkte auf weiteren sichtbaren Geraden; n davon auf genau einer geerbten (P1: Tangentenpunkte, Φ = 0). Alle Blockschnittpunkte liegen auf x = 0 (aus Im x = t Re x = t′ Re x folgt x = 0); auf dem s-Punkte-Stück einer Kosette auf x = 0 liegen b − 1 Blockschnittpunkte, also höchstens s − b + 1 Tangentenpunkte. Mindestens b(n − s + b − 1) Tangentenpunkte mit x ≠ 0, alle auf F = 0 und Φ = 0. Zahlen nachgerechnet: dd 240 > 208, dh 280 > 234, hh mit b = s 273 > 260 bei s = 7; allgemein (s − 1)(s − 2) > 2(2s − 1) für s ≥ 7 und s³ − 5s² − 13s + 6 > 0 für s ≥ 7. Fₕ irreduzibel ⇒ Fₕ | Φ.

**D6 Fernform-Widerspruch – hält.** Φ(x, y, 0) ist die Einschränkung auf V∞^⊥, nach Satz 39 gleich c f_{V∞}², c ≠ 0, das Produkt über die t Tangentenrichtungen in V∞ (P1). Die senkrechte Richtung (0 : 1 : 0) ist reell, also Tangente; die übrigen t − 1 Richtungen sind von ihr verschieden. Damit teilt x die Fernform genau zweimal. Fₕ | Φ ⇒ x^{s−1} | Φ(x, y, 0), s − 1 ≥ 6 > 2. Widerspruch. Kein Eingang über weitere Faktoren von Φ nötig.

*P2.* „Multiplikation mit 4θ²“ ist richtig (8θ, dann θ/2). „Für s ≥ 9 sogar b = s − 1 in jedem h ≤ 2“: nachgerechnet (s = 9, h = 2: 8 · 68 = 544 > 408); bei s = 7, h = 2 gilt es nicht (228 ≤ 260), wie Dots Gegenprobe zeigt. Für den Satz nicht nötig.

### Schwerpunkt 5: §9 Ordnung 49

**E1 Vollständigkeit der Kappenenumeration – hält, unabhängig nachgerechnet.** Eigenes Programm `kappen.c`: eigene F₄₉ = F₇[i]/(i² + 1) mit θ := 2i (θ² = 3, Dots Modell ist dazu isomorph), Kosetten als Punktmengen, Kappentest geometrisch über Punktvielfachheiten (nicht über die ℓ-Relation), Normalform als **Spaltenstufenform** unter GL₂(F₇) (nicht Zeilen-RREF), Bahnen unter allen 96 Abbildungen z ↦ gz, z ↦ g z^7 über **alle** Richtungsmengen (nicht nur Bahnvertreter der Masken), Bildkosetten aus Punkten neu bestimmt. Ergebnis, identisch mit Dot:

| h | Richtungsmengen | nichtebene Kappen je Menge (mod GL₂, Translation) | Bahnen | Bahnsumme |
|---|---:|---:|---:|---:|
| 0 | 28 | 1855 | 3338 | 51 940 |
| 1 | 8 | 64 905 | 32 580 | 519 240 |
| 2 | 1 | 1 965 258 | 123 490 | 1 965 258 |

Rohgegenprobe ohne jede Normalform (h = 0, Maske 63, alle 7⁸ Offsetmatrizen): 3 739 680 Kappen vom Rang 2 = 1855 · |GL₂(F₇)| = 1855 · 2016. Dazu 96 ebene Kappen. Dass Rang ≤ 1 genau „eben“ heißt, folgt aus D1 (b = 0 in der Ankernormierung).

**E2 Rangtest auf Q_D, Schwelle C − a + 1 – hält.** Begründung nachvollzogen: Φ hat Fernform durch B = (X^7Y − XY^7)² teilbar (die acht reellen Richtungen sind Tangenten in V∞), also liegt {Φg : deg g ≤ 5} (Dimension 21, Polynomring nullteilerfrei) in Q_D. Auf U_A (Punkte auf genau einer sichtbaren Baer-Kosette, r(q − r + 1) Stück) verschwindet Φ außer an höchstens 2r Löchern; das Bild dieses Raums unter der Auswertung hat Dimension ≤ 2r, sein Schnitt mit dem Kern also Dimension ≥ a = 21 − 2r, und Rang ≤ C − a. Rang ≥ C − a + 1 schließt aus, unabhängig von der Lage der Löcher. C = C(D + 2, 2) − 16 und die Schwellen 229, 278, 331 nachgerechnet. Invarianz des Rangs unter reeller GL₂, Translation, F₄₉-Skalar (B wird skaliert) und Frobenius (Koeffizienten konjugiert) richtig.

Unabhängige Rechnung mit `kappen.c` (eigene Basisauswertung, Gauß über eigener Tafel, Abbruch bei Erreichen der Schwelle) auf **allen** Bahnvertretern: h = 0: 0 Reste; h = 1: 8 Reste, h = 2: 419 Reste. Nach Umrechnung von Dots Restlisten in meine Bahnnormalform (`kappen canon`) sind die Restmengen **identisch** (h = 1 und h = 2).

**E3 Zweite Stufe – hält.** Logik nachgeprüft:
- Doppelte Nullstelle der Fernform G = (Fernform)/B in jeder verborgenen nichtreellen Richtung m: G(1, m) = 0 und ∂_yG(1, m) = 0 ist die richtige Bedingung, auch in Charakteristik 7. Für g mit deg g < 5 ist die Fernform null und die Bedingung leer; deshalb ist die Forderung „irgendein Element von J hat Fernform ≠ 0“ richtig begründet (ein g ≠ 0 im Lochannullator mal Monom auf Grad genau 5).
- Außentangenten-Bilanz: die 2n Löcher der geerbten Geraden sind verschiedene Tangentenpunkte außerhalb der Baer-Vereinigung. Alle Φg (g im Lochannullator, Dimension ≥ a) verschwinden dort; die Auswertungsvektoren bezüglich einer Basis von J liegen im Annullator dieses Teilraums, Dimension ≤ e′ − a. Obere Schranke über die größten (49^c − 1)/48 Vielfachheiten plus Nullvektoren ist eine gültige obere Schranke.
- Gemeinsame Geraden: mehr als D gemeinsame Nullstellen auf einer Geraden ⇒ Faktor jedes Elements von J. Linienfaktoren von Φ entsprechen freien Punkten (B2; ein Bogenpunkt kann es nicht sein), also höchstens 2 + h (das braucht **(F) bei q = 49**, also *Planar arcs* Satz 2); die übrigen teilen jedes g im Lochannullator, b Stück lassen höchstens Dimension C(5 − b + 2, 2). Richtig.

Unabhängig nachgerechnet (`stufe2.py`, eigene Arithmetik, eigener Kern): alle 8 h = 1-Reste × 42 Steigungen fallen durch die Bilanz (Kern 10, größte obere Schranke 63 < 2n = 82, wie bei Dot). h = 2: Stichprobe von 8 der 419 Reste (21044 und jede 60. Zeile): 3 fallen schon in Stufe 1 der Geradenprüfung (9 > 7 gemeinsame Geraden), 4 mit Kodimension < 0 für alle 861 Wahlen; 21044 überlebt alle 861 Wahlen mit Kodimension 27 und Schranke 2037, wie bei Dot. Die übrigen 411 h = 2-Reste beruhen auf Dots Programm (reproduziert, Code gelesen).

**E4 Letzter hh-Rest – hält.** 21044 (Dot: Maske 255, Zeilen `100000`, `011531`): eigenes F₇-Rangprogramm, alle acht Kappenpunkte Rang 4, Kappeneigenschaft bestätigt, **genau** nach Weglassen von t = 2 sind sieben Punkte eben. Das ist der Siebenerblock b = s = 7 bei h = 2; nach D1 Kegelschnitt durch E mit Tangentenrichtung t = 2, nach D5/D6 fällt er (273 > 260, x⁶ gegen x²), unabhängig von den verborgenen Steigungen.

**Ergebnis s = 7:** dd: alle nichtebenen Kappen fallen in Stufe 1, ebene nach §8 (240 > 208). dh: 8 Reste fallen in Stufe 2, ebene nach §8 (280 > 234). hh: ebene sind (s + 2)-Bögen, nichtebene fallen in Stufe 1/2 bis auf 21044, der nach §8 fällt. Hält.

### Schwerpunkt 6: §5 (s = 11, 13), §7 (Primzahlpotenzen, s = 9)

**F1 (P1)/(P2) – hält.** Jedes Kappentripel liegt in genau einer aufgespannten Ebene; zwei Ebenen teilen höchstens zwei Kappenpunkte. Lochbudget: ein Loch H von λ bestimmt mit Q_{λμ} die reelle Gerade g_E (H und Q_{λμ} in derselben Baer-Kosette, Differenz in λV, reelle Steigung); verschiedene Ebenen mit demselben H haben disjunkte μ-Mengen, Σ(k − 1) ≤ r − 1. Beide Löcher einer Kosette bestimmen eine reelle Gerade, also gemeinsam höchstens eine Ebene. Die drei Ungleichungen (P2) folgen.

**F2 Maximalschnitt-Budget und `profiles.py` – hält, per Codelesung.** Das Außenseiter-Budget 2(r − 1) + 2⌊m/2⌋ je a ∉ E₀ ist richtig begründet. In `profiles.py` geprüft: Dreierbilanz C(r, 3), Inzidenz ≥ r(r − 1), N_k = 0 für H_k > 2k, Bonferroni-Schranke, Zerlegung nach Innenpunkten i = 0, 1, 2 mit exakten Summen C(m, 2)(r − m), m C(r − m, 2), C(r − m, 3), gewichtetes Lochbudget nur für nichtfreie Ebenen mit i = 2. Unabhängig nachgerechnet habe ich nur das Außenseiter-Kriterium (`aussenseiter.py`); die als „outsider“ markierten Zellen stimmen für s = 9, 11, 13 und alle h genau überein, die als „profile“ markierten (s = 11: m = 3, 4 / 3–6 / 3–8; s = 13: m = 3–5 für h = 1, 2; s = 9 dd: m = 3–5) beruhen auf Dots Programm. Das ist eine gelockerte Rechnung (notwendige Bedingungen), richtig als solche ausgewiesen.

**F3 §7, s = ℓ^a – hält.** §1–§4 und §8 benutzen die Primzahleigenschaft nirgends (Eisenstein braucht s − 1 ≢ 0 mod ℓ, ℓ ungerade). (F) wird zu f ≤ 1 + h + s/ℓ; für s ≥ 17 wird es nicht gebraucht. Zwischen 13 und 17 liegt keine ungerade Primzahlpotenz. s = 9 dd: Profil leer mit f ≤ 4, ebene Kappen nach §8 dd ((s − 1)(s − 2) = 56 > 34); Nichtkonizität (§2.1) gilt bei s = 9 (81 − 36 − 3 > 0). Hält. s = 9 dh/hh offen, wie angegeben.

### Kurz: §6 Dreikanal-Schluss

Überflogen. Die Rangzählung (V-wertige Polynome vom Grad ≤ 2 in t, Bilddimension ≤ 6 gegen 8) ist plausibel; ich habe sie nicht im Einzelnen geprüft. Sie wird für keine Aussage mehr gebraucht und sollte in einer Endfassung als Anhang mit dieser Kennzeichnung stehen.

### Weitere Korrekturen

*K3.* „Ergebnis zuerst“ nennt „sämtliche ungeraden Primzahlen p ≥ 7“; der Abschnitt nennt zu Recht auch alle ungeraden Primzahlpotenzen s ≥ 11. Für die Registerzeile empfehle ich die Fassung: *Keine Bogenform in Hall(s²) für jede ungerade Primzahlpotenz s ≥ 7, s ≠ 9; für s = 9 nur Typ dd* (s = 5 nach Nr. 401).

*K4.* §10: die duale Fassung ist richtig und klärt den Inhalt: Bogenform in Hall(q) ⇔ q-Bogen der dualen Hall-Ebene durch den Translationspunkt T (dual zur Ferngeraden). Folgerung: die duale Hall-Ebene der Ordnung s² (s wie in K3) hat kein Oval durch T. Diese Folgerung fehlt im Text; sie macht den Satz auch für die Literaturwache greifbar.

*P3 (Reproduktion).* Dots `run.sh` lief hier vollständig: Exit 0, alle 19 Referenzvergleiche identisch, 320 s Wandzeit (4 Threads). `SHA256SUMS` des Archivs geprüft (OK).

## Teil 2 – Was sich ergibt (vermutet, höchstens drei Punkte)

1. **Ordnung 81, dh/hh über einen ebenen Achterblock.** §8 trägt bei s = 9 mit b = s − 1 = 8 in jedem h (h = 1: 8 · 69 = 552 > 374; h = 2: 544 > 408), und ein Block von s − 1 Kosetten liefert mit E einen s-Bogen, der sich nach D1 zum Kegelschnitt ergänzt. Kleinere Blöcke helfen so nicht: ein 8-Bogen in PG(2, 9) muss nicht auf einem Kegelschnitt liegen (vollständige 8-Bögen, aus dem Gedächtnis). Offen sind also nur nichtebene Kappen von 9 bzw. 10 Punkten in PG(3, 9) ohne acht koplanare. Vermutlich reicht der §9-Rangtest auf U_A (≈ 720 Punkte) mit etwas größerem k dafür; die Zahl der Kappen mod GL₂(F₉), Translation und F₈₁*/Frobenius vorher abschätzen.
2. **Duale Fassung als Probe und für die Literaturwache.** „Kein Oval der dualen Hall-Ebene durch den Translationspunkt“ (K4) ist eine handliche Aussage. Prüfbar an bekannten Ovalen dualer Hall-Ebenen (Korchmáros-Ableitung, Aguglia–Giuzzi): ein bekanntes Oval durch T wäre ein Widerspruch. Für q = 25 ist die Aussage durch Nr. 401 bereits rechnerisch bestätigt; für q = 9 liegt sie außerhalb der Methode (s ≥ 7) und wäre ein kleiner Grenztest.
3. **Folge für das Register.** Mit dem Hall-Ausschluss für q = 49 sind der Hall-Einzelnachbartest (Nr. 416), die Baer-Brücke (Nr. 427) und Vermutung B (Nr. 428) für die Frage „Dreierschnitt Hall?“ nicht mehr nötig; sie bleiben nur als eigene Fragen. Offen für Stärke 5 bleiben die nicht-Hall-Ebenen der Ordnung 49 (Stand Nr. 427: 197 von 1347 geprüft). Ob das Paar „Hüllraum-Rang + Fernfaktor“ auf André-Ebenen mit einem Reguluswechsel übertragbar ist, hängt daran, ob die Kosetten eines Wechsels wieder eine ebene Kappe erzwingen; die Zählung (H) braucht dafür n ≈ q − s sichtbare gewöhnliche Geraden.

## Prüfskripte

[`scripts/fernziel/gegenlese_hall_baer_kopplung_opus/`](../../scripts/fernziel/gegenlese_hall_baer_kopplung_opus/), Aufruf `sh run_all.sh` (C-Compiler mit OpenMP, Python 3 mit NumPy). Referenzausgaben ohne Zeiten in `ref/`, Prüfsummen in `SHA256SUMS`.

| Datei | Inhalt |
|---|---|
| `kappen.c` | eigene F₄₉ (i² = −1, θ = 2i); Modi `count` (Kappen, Bahnen), `brute` (Rohgegenprobe), `rank` (Stufe 1 auf allen Vertretern), `canon` (Dots Reste in eigene Normalform) |
| `stufe2.py` | Kern, verborgene Steigungen, Fernform-Bedingung, Außentangenten-Bilanz, gemeinsame Geraden |
| `block_kurve.py` | Siebenerblock von 21044, Kappeneigenschaft; Kurvenidentität (C) für s = 7, 11, 13; Bézout-Bilanzen |
| `aussenseiter.py` | Zwangsfreiheit (H) und Außenseiter-Kriterium für s = 7, 9, 11, 13, 17, 19 |
