# Gegenlese Satz MAX2 (Dot) und Forschung zu (P4)/(PE) bei q = 49

**Ergebnis zuerst.**

1. **Satz MAX2 hält.** Alle Schritte aus [METHODENPILOT_CA_DOT](METHODENPILOT_CA_DOT.md) §4, §6.1–6.5 und §7 sind von Hand nachvollzogen, ohne Lücke. Vier Präzisierungen, keine ändert die Aussage (Teil 1).
2. **(P4) bzw. (PE) bei p = 7 ist nicht bewiesen.** Ich habe keinen strukturellen Grund gefunden, der einen regulären Zweierquotienten oder eine Ergänzung erzwingt. Das ist ein begründetes Scheitern mit vier Teilergebnissen (Teil 2):
   - **Brückenkorrektur.** Der Weg „Ergänzbarkeit, dann Casse–Thas–Wild oder Penttila–Van de Voorde, dann (P4)“ trägt nicht. Beide Sätze setzen eine desarguessche Projektion voraus und liefern sie nicht. Von (PE) nach (P4) fehlt (PO) bei q = 49, ein offenes Literaturproblem. Für das Fernziel ist (P4) aber nicht nötig: (PE) genügt nach Satz RA (Nr. 403), sogar nur für 651 der 1275 Fastebenen (Nr. 459).
   - **Satz DU (Nullstellen-Dualität).** Punktmenge Ω des Bogens und Punktmenge Θ der dualen Tangenten sind wechselseitig die Nullstellenmengen ihrer Fourier-Transformierten. Daraus folgt eine punktweise Mittelwertgleichung für t, die feiner ist als die Momente aus §4.
   - **Satz G (Lückensatz für Zweiräume).** Jeder Zweiraum I außerhalb des Bogens liegt in κ Tangentenräumen und e Sekantenräumen mit κ + 2e = q oder q − κ − 2e ≥ p. Das verallgemeinert §7 ohne Maximalpunkte.
   - **Satz Σ (symplektisches Kriterium).** Für (P4) genügt statt einer Körperstruktur eine einzige lineare Relation: 48 sichtbare Geraden eines Zweierquotienten in einem linearen Komplex. Zensus über alle 1 650 075 Lagen (S, Paar) des Katalogs: Das tritt nur bei der regulären Spreizung auf und an genau einem Paar der Zassenhaus-Spreizung (Typ 967).

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| MAX2 §4: Momente, t ungerade, Σ(t−1)(t−3) = (q−1)²(q−3) | H (Handprüfung), N (eigene Rechnung p = 3, 5, 7) | jeder Bruck-ergänzbare q-Pseudo-Bogen, q = p² |
| MAX2 §6.1–6.4: Kappe, (TM), Ausschluss von vier und drei Maximalpunkten | H (Handprüfung, keine Lücke) | p ≥ 7 |
| MAX2 §6.5, §7: p ≤ a ≤ q − p − 1, a ungerade | H (Handprüfung) | p ≥ 5 für §6.5 und §7 einzeln |
| Brückenkorrektur: (PE) ⇏ (P4) über CTW/PVdV; (PE) genügt fürs Fernziel | Ü (PVdV im Original, Sätze 7, 8, 12, Hauptsatz) / H | q ungerade |
| Satz DU, Mittelwertgleichung | H; N am klassischen Modell p = 3, 5, 7 | jeder Bruck-ergänzbare q-Pseudo-Bogen |
| Satz G, Folgerungen G1–G3 | H (klassisch nur leer prüfbar) | p ungerade |
| Satz Σ; Zensus Klein-Rang | H + N (alle 1347 Typen, alle 1225 Paare) + Ü (Vollständigkeit des Royle-Katalogs; Ball–Govaerts–Storme aus dem Gedächtnis) | p = 7 |
| (P4), (PE) bei p = 7 | V, offen | — |

**Lesestand.** main @ `b385f79` (nach #951). Gelesen: STATUS, AGENTS, RULES, ANSAETZE (STAERKE5-Zeilen), FELD; THEOREMS Nr. 357–364, 403, 459, 461–464, 467, 468, 470; [Methodenpilot](METHODENPILOT_CA_DOT.md) ganz; [Machbarkeit p = 7](STAERKE5_P4_P7_MACHBARKEIT_OPUS.md), [Körperblock-Kern](STAERKE5_KOERPERBLOCK_KERN_OPUS.md), [P4 bei p = 5](STAERKE5_P4_P5_OPUS.md) ganz; Nachtrag 438. Extern im Original: Penttila–Van de Voorde, [arXiv:1512.04826](https://arxiv.org/abs/1512.04826) (HTML-Fassung bis Anfang §7; Korollar 20 nur aus zweiter Hand). Thas 2011 (PAMQ) war nicht erreichbar (Host gesperrt).

H = hergeleitet, N = nachgerechnet, Ü = übernommen, V = vermutet/offen. Keine Fremdgegenlese dieses Berichts. RUN_LOG, THEOREMS und STATUS sind nicht angefasst.

## Bezeichnungen

V = F_p⁶, q = p². Ein q-Pseudo-Bogen ist eine Familie von q Zweiräumen U_i, je drei direkt. Am Anker i ist V/U_i ≅ F_p⁴ mit q − 1 sichtbaren Spreizungsgeraden und zwei Bruck-Löchern. Deren Urbilder sind die Tangentenräume H_i^± (Dimension 4, H_i^+ ∩ H_i^- = U_i, H_i^± ∩ U_j = 0). Für x ∉ ∪U_i ist t(x) die Zahl der Tangentenräume durch x und s(x) die Zahl der Sekantenräume U_i + U_j durch x. Ω = ∪U_i. Dual: D_i = U_i^⊥ und T_i^± = (H_i^±)^⊥ in V*, Θ = ∪T_i^±.

## Teil 1 – Gegenlese von Satz MAX2

Urteil je Schritt. „Hält“ heißt: Ich habe den Schritt selbst hergeleitet und komme zum selben Ergebnis.

| Schritt | Urteil | Anmerkung |
|---|---|---|
| §4, t = q − 2s ungerade | hält | Am Anker i liegt x in genau einem Spreizungselement von V/U_i. Sekanten zählen an zwei Ankern. |
| §4, N = (q−1)(q²+1), Σt = 2q²(q−1) | hält | Ein Tangentenraum trifft kein fremdes U_j. |
| §4, ΣC(t,2) = 2q(q−1)² | hält | dim(H_i^a ∩ H_j^b) = 2 folgt aus H_i^a ⊕ U_j = V; der Schnitt trifft kein U_k. |
| §4, Σ(t−1)(t−3) = (q−1)²(q−3) | hält | Nachgerechnet: (q−1)[4q(q−1) − 6q² + 3(q²+1)] = (q−1)²(q−3). |
| §4, Ergänzung verbraucht das Budget; Umkehrung | hält | Ein Zweiraum in je einer Tangente jedes Ankers trifft keinen Sekantenraum. |
| §6.1, keine drei kollinearen Maximalpunkte | hält | Schubfach je Anker. |
| §6.1, höchstens vier; vier sind unabhängig | hält | Zehn Tripel je höchstens einmal monochromatisch, q > 10. Koplanar: höchstens 4 + 3 = 7 Anker. |
| §6.2, höchstens sechs Verhältnisgeraden, monochromatischer Anker existiert | hält | p > 7 durch Zählung. Bei p = 7 schneiden sich zwei Verhältnisgeraden verschiedenen Typs stets in einem vollen Punkt. |
| §6.2, (TM) | hält | Auf einer Verhältnisgeraden hat ein voller Punkt t = 2 + (Zahl weiterer Verhältnisgeraden). Höchstens vier solche Punkte plus einer in U_i, aber p − 1 ≥ 6. |
| §6.3, 4+0-Anker existiert | hält | (p−1)³ volle Punkte gegen höchstens 4(p−1) Treffer; gilt ab p ≥ 5. |
| §6.3, Paritätsidentität D = 1 + Σ Zylinder, \|D\| = 2q − 1 | hält | Zentren tragen genau zwei Treffer, E enthält kein Zentrum. |
| §6.3, Schichtargument, Widerspruch | hält | Höchstens 2(p+1)/(p−1) schwere Schichten, also zwei ab p ≥ 7; p(p−2)² > 2p² − 1. |
| §6.4, Supportgrad ≤ 2 je z-Schicht | hält | Q_j ∩ W₃ = ⟨X_t⟩, weil P_j ∩ Q_j = 0. |
| §6.4, Fall U_i ⊄ W₃ | hält | Jede z-Schicht hat Gewicht ≥ 2p, zusammen 2p² > 2p² − 1. |
| §6.4, Fall U_i ⊂ W₃ (Würfel) | hält | Drei Ecken auf P, jede Außenecke in fünf Würfeln (nachgezählt p = 3, 5, 7); p²(p−1) > 5(p²−1) ab p ≥ 7. |
| §6.5, a ungerade, a ≥ p | hält | Beide Fälle nachgerechnet. |
| §7, d = q − a ≥ p + 1 | hält | p − 1 kantendisjunkte perfekte Matchings auf d Ankern. |

**Präzisierungen.**

- **P1 (Voraussetzung).** „Bruck-ergänzbar“ ist bei Defizienz 2 und p ≥ 5 automatisch erfüllt (Bruck 1963, im Repo Nr. 359 SY′). MAX2 gilt also für jeden q-Pseudo-Bogen mit p ≥ 7.
- **P2 (wo p ≥ 7 gebraucht wird).** Nur an drei Stellen: (TM) in §6.2 (p − 1 ≥ 6), die Zahl schwerer Schichten in §6.3 und die Würfelungleichung in §6.4. §6.5 und §7 gelten schon ab p = 5.
- **P3 (§6.4, erster Fall).** Die Ungleichung (p−2)² > 2p − 1 ist nicht nötig. Die p − 2 identischen leichten Schichten haben je Gewicht ≥ p − 2 > p/2, das widerspricht „leicht“ direkt.
- **P4 (Potenzen).** Die Erweiterung auf ungerade Primzahlpotenzen als Grundkörper habe ich nicht geprüft.

Damit steht: Ein q-Pseudo-Bogen in PG(5, p), p ≥ 7, ist ergänzbar oder hat höchstens zwei Maximalpunkte; bei zweien gilt p ≤ a ≤ q − p − 1, a ungerade. Die Grenze aus §7 bleibt richtig: MAX2 sagt nichts über die Existenz eines Maximalpunkts.

## Teil 2 – Forschung

### 2.1 Brückenkorrektur (Ü/H)

- **Casse–Thas–Wild** (bei PVdV Satz 7): Ist eine der affinen Ebenen eines Pseudo-Ovals desarguessch, so ist es ein Pseudo-Kegelschnitt. **PVdV Hauptsatz und Satz 12:** Ein Pseudo-Bogen mit mehr als m′₂(qⁿ) Elementen, bei dem eine Projektion sich zu einer desarguesschen Spreizung ergänzt, liegt in einem Pseudo-Kegelschnitt. Beide haben die desarguessche Projektion als Voraussetzung.
- Aus (PE) folgt (P4) deshalb nur mit (PO): „jedes Pseudo-Oval in PG(5, 7) ist elementar“. So steht es schon in [Körperblock-Kern](STAERKE5_KOERPERBLOCK_KERN_OPUS.md) §4. (PO) ist die offene Klassifikation der Translationsvierecke ungerader Ordnung s bei s = 49. Die Einordnung in Nachtrag 438 („PVdV bzw. CTW wären die Brücke“) ist in dieser Richtung nicht richtig.
- Für das Fernziel braucht man (P4) nicht. Satz RA (Nr. 403): (PE₄₉) ⇒ kein additiver (51, 49⁵, 47)-Code. Nach Nr. 459 genügen 651 ergänzbare Fastebenen, nach Nr. 464 ein Erfolg an jedem Dreierschnitt. **Das richtige Ziel hinter MAX2 ist (PE), nicht (P4).**
- (PE) ist in der Literatur offen. PVdV, Bemerkung nach Satz 8: „it makes sense to investigate whether complete pseudo-arcs of size qⁿ in PG(3n−1, q) exist“. Gerechnet ist dort nur PG(5, 3).
- PVdV Satz 8: Jeder qⁿ-Pseudo-Bogen liefert ein verallgemeinertes Viereck der Ordnung (qⁿ − 1, qⁿ + 1), ohne Paritätsannahme. Punkte sind die n-Räume durch ein Bogenelement, Geraden die affinen Punkte und die 2n-Räume durch eine Tangente. [H] Die Gleichung t = q − 2s aus §4 ist genau das Vierecksaxiom für zwei affine Punkte mit Differenz x. Die Momente aus §4 enthalten also nicht mehr als dieses Viereck.

### 2.2 Satz DU: Nullstellen-Dualität und Mittelwertgleichung (H)

Sei ψ ein nichttrivialer additiver Charakter von F_p. Für y ∈ V* sei n(y) die Zahl der i mit y ∈ D_i.

**Satz DU.**

1. Jedes y ≠ 0 liegt in höchstens zwei D_i. Θ ∖ 0 ist genau die Menge der y mit n(y) = 1.
2. Σ_{x ∈ Ω∖0} ψ(y(x)) = q(n(y) − 1). Für y ≠ 0 verschwindet das genau auf Θ ∖ 0.
3. F(x) := Σ_{y ∈ Θ∖0} ψ(y(x)) = q(t(x) − 2) für x ∉ Ω, F = 0 auf Ω ∖ 0, F(0) = 2q(q − 1). F verschwindet genau auf Ω ∖ 0.
4. **Mittelwertgleichung.** Für jedes x ∈ V gilt Σ_{u ∈ Ω∖0} F(x + u) = 0. Für x ∉ Ω ∪ {0} heißt das

       Σ_{u ∈ Ω∖0, x+u ∉ Ω} (t(x + u) − 2) = 0.

   Über die q(q − 2) + t(x) Nachbarn x + u außerhalb des Bogens ist der Mittelwert von t also genau 2.
5. (PE) ⇔ es gibt einen Vierraum in V*, der q der 2q Geraden von Θ enthält ⇔ F ist auf einem Zweiraum ohne 0 konstant q(q − 2).

*Herleitung.* (1) Drei D_i schneiden sich trivial (dual zu „je drei direkt“). Ein y ∈ D_i ∖ 0 ist eine Ebene von PG(V/U_i). Jede Ebene von PG(3, p) enthält genau eine Gerade einer Spreizung. Diese Gerade ist sichtbar (dann y ∈ D_j für genau ein j) oder ein Loch (dann y ∈ T_i^±). (2) Die Summe über U_i ∖ 0 ist q − 1 für y ∈ D_i und sonst −1. (3) Ebenso über die 2q Geraden T; für x ∈ U_i ∖ 0 enthält x^⊥ genau T_i^+ und T_i^-, für x ∉ Ω ist t ungerade. (4) Vertauschen der Summen gibt Σ_{y ∈ Θ∖0} ψ(y(x)) · q(n(y) − 1) = 0 nach (1). (5) ist die Definition der Ergänzung, dual gelesen. □

[H] Einordnung:

- Die ersten beiden Momente aus §4 sind F(0) und die Parseval-Gleichung für F. (4) ist eine Gleichung je Punkt und damit echt feiner.
- **Parität ist ausgeschöpft.** Die Punkt-Hyperebenen-Inzidenzmatrix A von PG(5, p) erfüllt AAᵀ = p⁴·I + (1 + p + p² + p³)·J ≡ I (mod 2). Die Aussage „t ungerade außerhalb Ω“ ist daher gleichwertig zu (1). MAX2 gewinnt seine Kraft aus Parität plus der Gewichtsschranke 2q − 1 in einer affinen Faser, und die setzt einen Maximalpunkt voraus.
- **Kongruenzen modulo p sind leer.** Alle beteiligten Schnittzahlen sind ≡ 1 (mod p). Die Potenzsummen Σ τ(ℓ, u_j, u_k)^{p−1} über Plücker-Vektoren liefern nur Identitäten, die schon für jedes einzelne Paar gelten.
- **Produktidentitäten sind ausgeschöpft.** Die Abelisierung von GL₂(p) ist die Determinante (p ≥ 5). Eine feinere multiplikative Segre-Identität als die aus §2–3 des Piloten gibt es über Spreizmengen nicht.

### 2.3 Satz G: Lückensatz für Zweiräume (H)

Sei I ein Zweiraum mit I ∩ U_i = 0 für alle i. κ(I) sei die Zahl der Tangentenräume, e(I) die Zahl der Sekantenräume U_i + U_k, die I enthalten, und g = q − κ − 2e.

**Satz G.** Es gilt g = 0 oder g ≥ p. Genauer: Für jeden Punkt w von I sei τ(w) die Zahl der übrigen g Anker, an denen w in einer Tangente liegt. Dann ist τ(w) ≡ g (mod 2), Σ_w τ(w) ≤ 2g, und die Sekanten durch w bilden ein perfektes Matching auf den restlichen g − τ(w) Ankern; die p + 1 Matchings sind kantendisjunkt.

*Herleitung.* Am Anker i ist das Bild Ī von I eine Gerade von PG(V/U_i). Drei Fälle: Ī ist ein Loch (i zählt zu κ), Ī ist eine sichtbare Gerade ℓ_k (dann I ⊂ U_i + U_k, und i, k bilden eines der e Paare), oder Ī ist keine Spreizungsgerade. Im dritten Fall liegen die p + 1 Punkte von Ī auf p + 1 verschiedenen Spreizungsgeraden, höchstens zwei davon Löcher. Liegt w an einem Anker i des dritten Falls auf der Sekante U_i + U_k, so ist auch k vom dritten Fall: An k liegt w nicht in einer Tangente, und wäre I ⊂ U_k + U_l, so wäre l = i und i vom zweiten Fall. Eine Sekante durch zwei Punkte von I enthält I. Also Σ_w (g − τ(w))/2 ≤ C(g, 2) und Σ_w τ(w) ≤ 2g, zusammen (p − 1)g ≤ g(g − 1). Parität: t(w) = κ + τ(w) ist ungerade und κ + g ist ungerade. □

**Folgerungen.**

- **G1.** Für zwei Maximalpunkte ist I ihre Verbindung, e = 0 und κ = a. Das ist §7 des Piloten. Nötig ist a ≥ 2, damit I keinen Bogenpunkt trifft; das liefert §6.5.
- **G2.** Jede Schnittgerade I = H_i^a ∩ H_j^b zweier Tangentenräume erfüllt κ + 2e = q oder κ + 2e ≤ q − p.
- **G3.** Liegen drei Punkte mit t ≥ q − c₁, q − c₂, q − c₃ auf einer Geraden L und ist c₁ + c₂ + c₃ < p, so liegt L in mehr als q − p Tangentenräumen, trifft also kein U_i, und g(L) = 0: L liegt in κ Tangentenräumen und e Sekantenräumen mit κ + 2e = q. Das verallgemeinert §6.1 auf fast-maximale Punkte.

Offen bleibt der Fall g = 0, e ≥ 1 („Pseudo-Ergänzung“): I liegt an q − 2e Ankern in einer Tangente und in e disjunkten Sekantenräumen. Die Momente schließen ihn nicht aus.

### 2.4 Satz Σ: symplektisches Kriterium (H/N/Ü)

Ein Zweierquotient ist eine Menge S′ von p² − 1 paarweise windschiefen Geraden in PG(3, p). r(S′) sei der Rang ihrer Plücker-Vektoren in F_p⁶.

**Satz Σ.** Sei p eine ungerade Primzahl und r(S′) ≤ 5.

1. Die Geraden von S′ sind total isotrop für eine nicht ausgeartete alternierende Form β.
2. Die beiden Bruck-Löcher ℓ, ℓ′ sind entweder beide total isotrop, oder ℓ′ = ℓ^⊥ ist ein hyperbolisches Paar.
3. Im ersten Fall ist die ergänzte Spreizung symplektisch und damit regulär (Ball–Govaerts–Storme 2006: Ovoide von Q(4, p), p prim, sind elliptische Quadriken). Dann ist r = 4.
4. Bei p = 7: Unter allen 1347 · 1225 = 1 650 075 Lagen (S, Paar) hat genau die reguläre Spreizung r = 4 (alle 1225 Paare), genau eine Lage r = 5 (Typ 967, Zassenhaus, das Paar aus der Bahn der Länge 2), alle anderen r = 6.

*Herleitung.* (1) Eine Hyperebene des Klein-Raums ist ein linearer Komplex. Ein spezieller Komplex (alle Geraden treffen eine feste Gerade) enthält höchstens p + 1 paarweise windschiefe Geraden. (2) Sei P ein Punkt von ℓ. Ist ℓ ⊄ P^⊥, so trifft jede der p² − 1 sichtbaren Geraden die Ebene P^⊥ in genau einem Punkt (eine total isotrope Gerade in P^⊥ ginge durch P). Die Punktzahl p² + p + 1 = (p² − 1) + 1 + |ℓ′ ∩ P^⊥| gibt ℓ′ ⊂ P^⊥ für jedes P ∈ ℓ, also ℓ′ = ℓ^⊥. (3) Ü. (4) N, `klein_rang.py`. □

[H] Folge für das Ziel: Bei p = 7 gilt

> **(P4σ) ⇒ (P4).** Hat ein additiver [50, 4]-MDS-Code über F₄₉ einen Zweierquotienten mit r ≤ 5, der nicht die Zassenhaus-Lage ist, so ist dieser regulär.

Verlangt ist damit eine einzige lineare Relation zwischen 48 Vektoren in F₇⁶ (eine alternierende Form) statt einer Körperstruktur. In Matrixform: Mit zwei sichtbaren Geraden als Achsen liegt die Spreizmenge in einem dreidimensionalen Teilraum M⁻¹·Sym₂ von M₂(F₇); regulär heißt zweidimensional. Eine natürliche Quelle für eine solche Form habe ich nicht gefunden. Die koordinatenweise Form Σ c_i det(x_i, y_i) ist es nicht: Am RS-Code ist sie der Imaginärteil einer hermiteschen Form und verschwindet auf den K-Geraden nur trivial.

Die Zassenhaus-Lage ist die bekannte maximale partielle Ovoide der Größe p² − 1 von Q(4, 7) (Spreizmenge = binäre Oktaedergruppe in SL₂(7)). Dass es bei p = 7 keine weitere gibt, folgt hier aus dem Zensus und der Vollständigkeit des Katalogs (Ü, Mathon–Royle).

### 2.5 Warum es nicht weiter ging

- **Maximalpunkte haben keine Quelle.** Im klassischen Fall sind die einzigen Maximalpunkte die der Ergänzung selbst. Der Schritt „ein Maximalpunkt existiert“ ist das Gegenstück zu Segres Satz für q-Bögen. Der braucht die algebraische Hüllkurve über F_q, und die fehlt bei Spreizmengen über F_p. Ein rein ebenenkombinatorischer Ergänzungssatz für q-Bögen in beliebigen Ebenen ist mir nicht bekannt (nicht recherchiert); ein Beweis muss nach aller Erwartung die F_p-Linearität des Bogens benutzen, wie es MAX2 tut.
- **Im Code gibt es keine natürlichen Kandidaten.** Ein Maximalpunkt einer Fastebene N_ab ist eine Hyperebene von N_ab, die an jedem c eine der beiden Klassen Z_{abc}^± enthält. Die naheliegenden Hyperebenen (Bedingung an einer Koordinate c) enthalten N_abc und liegen damit im Bogen.
- **Fälle 1 und 2.** Genau einen oder genau zwei Maximalpunkte konnte ich nicht ausschließen. Satz G gibt für zwei nur die Schranke aus §7 zurück.

### 2.6 Präzise Vermutungen

- **(PE₇).** Jeder 49-Pseudo-Bogen in PG(5, 7) ist ergänzbar. Gleichwertig nach Satz DU (5): Θ enthält 49 Geraden in einem Vierraum. Ein Gegenbeispiel gäbe nach PVdV Satz 8 ein verallgemeinertes Viereck der Ordnung (48, 50), das nicht aus der Ergänzung kommt.
- **(MAX0).** Ein nicht ergänzbarer q-Pseudo-Bogen, p ≥ 7, hat keinen Maximalpunkt. Das wäre der Ausschluss der Fälle 1 und 2.
- **(P4σ)** wie in §2.4.

### 2.7 Kleinste Rechnungen

| Aussage | kleinste bestätigende Rechnung | Stand |
|---|---|---|
| MAX2, Zählungen und Schwellen | Dots `run.sh` (4 s) und `identitaeten.py` (3 s) | gelaufen, identisch bzw. ok |
| Satz DU | `identitaeten.py`, Mittelwertgleichung an allen 7⁶ Vektoren | gelaufen, ok (nur klassisches Modell) |
| Satz Σ (4) | `klein_rang.py` über den Katalog (26 s) | gelaufen |
| Satz G | am klassischen Modell leer (κ + e ≤ 1 für jeden Zweiraum, der kein K-Punkt ist) | nicht prüfbar, nur H |
| Ausnahme in (P4σ) | Lift-Suche der einen Paarklasse (967, Zweierbahn) aus `lift7.c`; Stabilisator der Ordnung 2304 wirkt transitiv auf den 48 Variablen | nicht gelaufen; ohne Symmetrie ≈ 1,7·10⁴ CPU-h (Nachtrag 436), mit Bahnreduktion geschätzt 10–100 CPU-h (V) |
| (PE₇), (P4) | keine kleine Rechnung bekannt; nur Teilfall mit Symmetrie (Machbarkeit §6 Punkt 2) | offen |

## Reproduktion

```bash
sh scripts/fernziel/gegenlese_max2_fable/run_all.sh
```

Etwa 30 s auf einem Kern. Braucht python3 und numpy. Vergleicht mit `referenz.txt`; `SHA256SUMS` deckt die Skripte und die Referenz ab, der Katalog wird über seine eigenen Prüfsummen geprüft.

## Prüfstatus und Quellen

- Neu und nicht gegengelesen: Satz DU, Satz G mit G1–G3, Satz Σ (1)–(2), die Reduktion (P4σ).
- Im Original gelesen: Penttila–Van de Voorde, *Extending pseudo-arcs in odd characteristic*, Finite Fields Appl. 22 (2013) 101–113, arXiv:1512.04826 (Sätze 7, 8, 12, Hauptsatz; Korollar 20 nur aus zweiter Hand).
- Aus dem Gedächtnis zitiert, nicht nachgelesen: Ball–Govaerts–Storme, *On ovoids of parabolic quadrics*, Des. Codes Cryptogr. 38 (2006); De Beule–Gács (2008) und Coolsaet–De Beule–Siciliano (2013) zu partiellen Ovoiden der Größe q² − 1 von Q(4, q); dass für ungerades s nur AS(s) als Viereck der Ordnung (s − 1, s + 1) bekannt ist. Satz Σ (4) hängt bei p = 7 nicht an diesen Quellen, nur an der Vollständigkeit des Katalogs.
- Nicht gelesen: Thas, *Generalized ovals in PG(3n−1, q), with q odd* (2011).
