# Stärke 5, Ordnung 49 – direkte RA-Route (Baustein C)

**Ergebnis zuerst.** Die Frage ist negativ beantwortet; Abbruch nach je einem vollständigen Versuch in beide Richtungen. Aus MR(k = 2, 3) folgt an einem festen T keine Kopplung, die drei erfolgreiche E-Tests liefert. In einem Code kann das auch nicht anders sein: Nach S5 hat kein T drei Erfolge. Die Frage lässt sich aber umformulieren. Mit S5 und R(3,3) = 6 genügt **ein** Erfolg an **jedem** T. Umgekehrt hat jeder hypothetische Code nach Goodman mindestens 4888 Tripel, an denen alle sechs Tests scheitern. Diese Lage ist also kein Randfall, sondern muss ausgeschlossen werden. Ein lokales Gegenmodell zeigt, dass das nicht lokal geht. Es erfüllt MR(k ≤ 3) auf 46 der 48 sichtbaren Spalten und hat am Anker einen vollständigen echten Stern. Trotzdem scheitern alle zwölf Kandidaten. Was dem Modell fehlt, ist die Fastebenen-Eigenschaft (Stufe 1) an den zwei restlichen Spalten. Diese Eigenschaft würde bei regulärem Stern die Ergänzung erzwingen, in einem Code ist der Stern aber nicht regulär.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| **Gemeinsame Form der sechs Tests:** E_x(N_r) ⇔ ∃L: die q−1 Matrizen α^r_j = C^r_j + Lσ_j haben paarweise invertierbare Differenzen; E_y(N_r) ⇔ ∃L′: dasselbe für β^r_j = (C^r_j − L′)σ_j⁻¹. Die Tests hängen nur von (σ, C^r) ab, also nur von Stufe 1 (k ≤ 1). | H/N | h = 2, p ungerade; Formeln gegen Blockränge geprüft (p = 5, 7) |
| **Stufen:** Die MR-Bedingungen gliedern sich nach \|S ∩ T\| für die Nullstellenmenge S: k = 1 sind die drei Fastebenen, k = 2 die drei Stärke-4-Codes D_s = C_s, k = 3 der Rest. MR(k = 2, 3) koppelt die Tests nur über die Verträglichkeit der drei Fastebenen. | H | allgemein |
| **Erfolgsmuster im Code:** Jedes T trägt ∅, genau einen Erfolg oder zwei Erfolge auf verschiedenen Achsen und Familien; nie drei. Paar-Lemma: Zwei Erfolge auf derselben Achse plus die Paarbedingung (PB) gäben ein OA(q⁴; 4, q+2, q). | Ü (S5, NC, U) / H (Paar-Lemma mit Satz K) | q ≥ 15 ungerade (NC); Paar-Lemma q ≥ 7 ungerade |
| **Ramsey-Reduktion:** „An jedem T ist mindestens eine Fastebene ergänzbar“ genügt für den Widerspruch. Die Anmerkung in Kette §4(C), das reiche nicht, ist falsch. Jeder hypothetische Code hat **mindestens 4888** Tripel T mit Muster ∅ (alle sechs Tests negativ), von 20 825. | H/N | jeder (51, 49⁵, 47)₄₉-Code mit additiver Struktur; allgemein q ≥ 15 ungerade |
| **RS-Rahmen (Stufe 3 auf 47 Spalten):** Das Muster ist an jedem Anker {0x, 1x, 1y, ∞y}. Das sind vier Erfolge, x doppelt belegt (Familien 0, 1) und y doppelt (1, ∞). Genau diese Doppelbelegungen verbietet NC im Code. | N | p = 5, 7, alle Anker |
| **Starrheit des RS-Rahmens:** Unter allen p⁴ Wahlen einer 48. Spalte σ = 1 macht für die Familien 0 und ∞ genau eine (die F_q-lineare) N_r zur Fastebene, für Familie 1 **keine**. | N | p = 5 (625), p = 7 (2401), vollständig |
| **Gegenmodell G46:** Regulärer Stern S_T, RS-Daten auf J0 (q−3 sichtbare Spalten, MR k = 1, 2, 3 dort vollständig), am Anker o vollständiger Stern mit echten Bruck-Löchern und (LY). Alle 12 Kandidaten (2 Achsen × 2 Löcher × 3 Familien) scheitern an Kanten in J0; die Zeugen liegen auf 11 Indizes. | N/H | p = 5 (q = 25) und p = 7 (q = 49) |
| **Lokalitätsschranke:** Es gibt keinen Satz „MR(k ≤ 3) auf ≤ q−3 sichtbaren Spalten + vollständiger Stern an einem Anker ⇒ ein Test gelingt“. Im RS-Rahmen ist q−3 auch die größte Stützmenge eines solchen Modells: an jedem Anker gibt es eines mit \|J0\| = q−3, keines mit \|J0\| = q−2. | N/H | p = 5, 7 |
| **Was fehlt:** Das Modell verletzt nur Bedingungen an den zwei Außenspalten (k = 1: 42/43/44 von 2116 Tripeln je Familie bei q = 49). Wäre Stufe 1 vollständig, so wären die Fastebenen nach Penttila–Van de Voorde ergänzbar, denn S_T ist regulär. In einem Code ist S_T nicht regulär (Nr. 360/403). | N / Ü | — |
| **Resthürde (V∅)**, §5 | V | Ordnung 49, additiv |

Lesestand: main nach dem Merge von [#923](https://github.com/Justus42/covering-arrays-theory/pull/923), `cdc3fe9`. Vor Arbeitsbeginn geprüft, dass #923 gemergt ist. Gelesen: [STAERKE5_ADDITIV49_KETTE_DOT.md](STAERKE5_ADDITIV49_KETTE_DOT.md) §§1, 3, 4; [STAERKE5_ERGAENZBARKEIT_TRANSPORT_DOT.md](STAERKE5_ERGAENZBARKEIT_TRANSPORT_DOT.md) (Satz G, L, P, M); [STAERKE5_DEFEKTUEBERLAPPUNG_DOT.md](STAERKE5_DEFEKTUEBERLAPPUNG_DOT.md) §§1–4; [STAERKE5_FABLE.md](STAERKE5_FABLE.md) §§4–5 (NC, S5, Folgerung 5); [GEGENLESE_STAERKE5_TRANSPORT_HELIUM.md](GEGENLESE_STAERKE5_TRANSPORT_HELIUM.md) (M3 widerlegt, nicht verwendet); THEOREMS Nr. 357–360, 364. H = hergeleitet, N = nachgerechnet, Ü = übernommen, V = vermutet. Keine Doppelung von Baustein (B) (Dot) oder des gemischten André-Rests; keine André-, Hall- oder Katalogannahme.

## 1. Die sechs Tests in σ und C^r

### 1.1 Normalform und Testformeln

[Ü] Normalform am festen T = {a, b, c} (Nachtrag 380, Satz G): Koordinaten (x, y, t_a, t_b, t_c) ∈ (F_7²)⁵. Die j-te sichtbare Spalte ist das Funktional y − xσ_j − Σ_r t_r C^r_j. σ_j ∪ {0} ist eine Spreizmenge, nämlich die Sternspreizung S_T mit den Bruck-Löchern x = 0 und y = 0. Weiter gilt U^r_ij = (C^r_i − C^r_j)(σ_j − σ_i)⁻¹ und V^r_ij = C^r_i + U^r_ij σ_i. Nach Satz L und Lemma D hat ein dünner Raum über der x-Achse die Form x = t_r L, über der y-Achse die Form y = t_r L′.

[H] Die Ergänzungsspalte ist das Funktional g_x = x − t_r L bzw. g_y = y − t_r L′. Ein Nichtnullwort von N_r mit Nullstellen bei g_x, i und j erfüllt t_r(α_i − α_j) = 0 mit α_j = C^r_j + Lσ_j. Ebenso erfüllt ein Wort mit Nullstellen bei g_y, i und j die Gleichung t_r(β_i − β_j) = 0 mit β_j = (C^r_j − L′)σ_j⁻¹. Dreiermengen mit der t_r-Spalte sind automatisch unabhängig. Also:

    E_x(N_r) ⇔ ∃ L:  α^r_i − α^r_j ∈ GL₂ für alle i ≠ j,   α^r_j = C^r_j + Lσ_j,
    E_y(N_r) ⇔ ∃ L′: β^r_i − β^r_j ∈ GL₂ für alle i ≠ j,   β^r_j = (C^r_j − L′)σ_j⁻¹.     (T6)

Gleichwertig: det(L − U^r_ij) ≠ 0 bzw. det(L′ − V^r_ij) ≠ 0 (Nachtrag 380, (3x)/(3y)). Wegen α_i − α_j = (L − U_ij)(σ_i − σ_j) ist der Test also genau „{I, α^r} ist eine Teilspreizung“. Die Kandidaten L sind die zwei x-Löcher an einem beliebigen Stern; die y-Kandidaten folgen aus (LY). [N] Abschnitt F des Prüfers vergleicht alle vier Formen mit dem direkten Blockrang der drei Spalten {g, i, j}: 3969 Fälle bei p = 5, 3843 bei p = 7, alle gleich.

### 1.2 Stufen der MR-Bedingung

[H] Ein Nichtnullwort mit fünf Nullstellen S hat \|S ∩ T\| = 3 − k Nullstellen in T und k + 2 sichtbare. Daher:

- **Stufe 0** (k = 0): σ ist eine Spreizmenge.
- **Stufe 1** (k = 1, R = {r}): N_r ist eine Fastebene. Das ist genau „(I, σ_j, C^r_j) je drei unabhängig“.
- **Stufe 2** (k = 2, R = T∖{s}): Zusammen mit Stufe 0 und 1 ist das die Stärke 4 des Codes D_s = C_s der Länge q+1 (Spalten T∖{s} und J).
- **Stufe 3** (k = 3): je fünf sichtbare Blockspalten (I, σ, C^a, C^b, C^c) sind unabhängig.

(T6) hängt nur von Stufe 0 und der eigenen Stufe 1 ab. Die drei Tests sind Eigenschaften der drei einzelnen Fastebenen. Stufe 2 und 3 können nur entscheiden, welche Tripel (N_a, N_b, N_c) auf gemeinsamem Z nebeneinander bestehen dürfen. Jede Kopplung im Sinn der Aufgabe muss also so aussehen: Stufe 2/3 verbietet das Ergebnistripel (negativ, negativ, negativ).

### 1.3 Erfolgsmuster im Code und das Paar-Lemma

[Ü] Lemma U (Nr. 359): Eine Fastebene ungerader Ordnung q ≥ 5 hat höchstens eine Ergänzung, also höchstens einen Erfolg unter ihren zwei Achsentests. Lemma NC (Nr. 358, q ≥ 15): Zwei ergänzte Fastebenen eines Tripels zeichnen verschiedene Klassen von Z aus, also verschiedene Achsen. Daraus folgt [H]: Das Erfolgsmuster an jedem T eines Codes ist

    ∅,   {(r, x)},   {(r, y)},   oder {(r, x), (s, y)} mit r ≠ s.          (EM)

Drei Erfolge treten nie auf (das ist S5).

[H] **Paar-Lemma.** Gelten E_x(N_r) mit L_r und E_x(N_s) mit L_s (r ≠ s, u der dritte Index), dann erweitert g = x − t_r L_r − t_s L_s den Stärke-4-Code D_u genau dann zu Länge q+2, wenn

    (PB)   die Blöcke (I, α^r_j, α^s_j) je drei unabhängig sind.

Beweis: Bei Vierermengen mit g und einer T-Spalte gibt es nichts zu zeigen ({g, t_r, t_s, j}) oder die Bedingung ist E_x(N_s) bzw. E_x(N_r). Bei {g, i, j, k} folgt x = t_r L_r + t_s L_s und y = t_r α^r_j + t_s α^s_j an jeder Nullstelle j. Das ist genau (PB). Nach Satz K (Nr. 357) gibt es kein OA(q⁴; 4, q+2, q) für ungerades q ≥ 7. Also verletzen zwei gleichachsige Erfolge in einem Code stets (PB). NC sagt mehr: Für q ≥ 15 gibt es solche Erfolge gar nicht. Das Paar-Lemma zeigt, dass der lineare Kern von NC der Satz K ist, und gilt schon ab q = 7. Für die Erzwingung von Erfolgen liefert es nichts. Stufe 2 koppelt die Tests nachweislich nur **negativ** (Ausschluss von Doppelerfolgen).

## 2. Ramsey-Reduktion: ein Erfolg je T genügt, ∅ ist unvermeidlich

[H] Färbe die 1275 Spaltenpaare XY nach E(N_XY). Bei additiven Codes hängt E nur vom Spaltenpaar ab, denn alle Translate sind isomorph. Nach S5 hat der E-Graph kein Dreieck. Hätte auch der Nicht-E-Graph kein Dreieck, so wäre K₅₁ ohne einfarbiges Dreieck gefärbt; das ist wegen R(3,3) = 6 ≤ 51 unmöglich. Also gilt:

> **Satz R.** Lässt sich in einem (q+2, q⁵, q−2)_q-Code mit ungeradem q ≥ 15 an jedem Tripel T **eine** ergänzbare Fastebene erzwingen, so existiert der Code nicht.

Das ist schwächer als die bisherigen Zielgrößen „drei Ergänzungen an einem T“ und „≥ 651 Ergänzungen“. Die Bemerkung in [Kette §4 (C)](STAERKE5_ADDITIV49_KETTE_DOT.md), „mindestens ein E aus jedem Tripel“ reiche nicht aus, weil „beide Farben auf allen Tripeln vorkommen“ könnten, ist daher **falsch**: Bei 51 Spalten ist das ausgeschlossen. Auch der Hinweis aus Nachtrag 380 („wichtiger Zwischenschritt, noch nicht S5“) gilt nur für ein einzelnes T. Erzwingt man den Schritt an allen T, ist er bereits hinreichend.

[H] Quantitativ nach Goodman: Die Zahl nicht einfarbiger Dreiecke ist höchstens ½ Σ_v d_v(50 − d_v) ≤ ½ · 51 · 625, also höchstens 15 937. Damit sind mindestens 20 825 − 15 937 = **4888** Dreiecke einfarbig. Wegen S5 gehören alle zum Nicht-E-Graphen:

> **Folgerung G.** Jeder hypothetische (51, 49⁵, 47)₄₉-Code mit additiver Struktur hat mindestens 4888 Tripel T (≈ 23,5 %), an denen alle drei Fastebenen nicht ergänzbar sind, also alle sechs Tests negativ. Er enthält zudem mindestens 625 nicht ergänzbare additive Fastebenen der Ordnung 49 (Mantel).

[N] Abschnitt R des Prüfers rechnet die Zahlen nach und prüft R(3,3) = 6 vollständig (K₅ mit Fünfeck-Färbung ohne einfarbiges Dreieck; alle 2¹⁵ Färbungen von K₆ haben eines).

**Konsequenz für Aufgabe 1:** Ein Satz „MR(k = 2, 3) an T erzwingt drei Erfolge“ wäre wegen (EM) gleichbedeutend mit „Stufe 3 an T ist widersprüchlich“, also mit der Nichtexistenz selbst. Eine schwächere Kopplung, die drei Erfolge liefert, gibt es nicht. Das richtige lokale Ziel ist der **Ausschluss von ∅**: entweder an jedem T, oder in weniger als 4888 Tripeln.

## 3. Richtung 1: Erzwingt MR(k = 2, 3) einen Erfolg? (negativ)

### 3.1 Der Versuch

[H] Angenommen, an T scheitern alle sechs Tests. Nach Satz L hat jedes der sechs linearen Systeme (LL) Rang 4 und ist inkonsistent, oder es ist konsistent und sein Kandidat fällt im quadratischen Basistest durch. Zu jedem der zwölf Lochkandidaten gibt es eine Zeugenkante (Nachtrag 380 §3.3). Stufe 2 liefert für Kandidatenpaare verschiedener Familien die Sätze M1/M2 (Nachtrag 380) und die Sätze A–C aus Nachtrag 385. Alle diese Sätze begrenzen oder erzwingen **gemeinsame Defekte**. Keiner erzeugt aus Defekten einen konstanten Lochwert. Der Grund ist strukturell: Nach §1.2 ist ein Erfolg eine Stufe-1-Eigenschaft einer einzelnen Familie. Stufe 2/3 enthält keine Gleichung, deren Lösung eine Spalte g_x oder g_y einer einzelnen N_r ist. Die einzige solche Konstruktion aus Stufe 2 ist das Paar-Lemma. Es braucht zwei Erfolge als Eingabe und verbietet sie.

### 3.2 Der RS-Rahmen: woher Erfolge in bekannten Strukturen kommen

[N] Der RS-Code der Länge q+1 und Dimension 5 hat mit T = {0, 1, ∞} die Normalform σ = u, C⁰ = 1/u, C¹ = −1/(u−1), C^∞ = −(u²+u+1) für u ∈ F_q∖{0,1}. Hergeleitet aus f(u) = t₀(1−u) + t₁u + t_∞(u⁴−u) + u(u−1)(α+βu) durch Division der sichtbaren Spalte durch u(u−1). Dort gilt MR k = 1, 2, 3 auf allen q−2 sichtbaren Spalten (Vandermonde; bei p = 5 vollständig nachgerechnet, bei p = 7 an jedem 97. Tupel). Die Sterne haben drei Löcher. Prüft man an jedem Anker o jedes der drei Löcher als x- und als y-Kandidat gegen alle RS-Kanten, so ergibt sich bei p = 5 und 7 **an jedem Anker** dasselbe Muster:

| Familie | x-Erfolge | y-Erfolge |
|---|---|---|
| 0 | 1 | 0 |
| 1 | 1 | 1 (anderes Loch) |
| ∞ | 0 | 1 |

[H, Deutung, nicht einzeln nachgerechnet] Das ist Fables Folgerung 5 (Nr. 358 §5) in Koordinaten: Im RS-Code gehören die Tangentialklassen zu den **Punkten** t_∞ (x-Achse, dient N₀ und N₁) und t₀ (y-Achse, dient N₁ und N_∞). Die Erfolge in der bekannten Struktur kommen also von Spalten des Codes und sind doppelt belegt. NC verbietet genau diese Doppelbelegung im Code der Länge q+2.

[N] **Starrheit.** Ergänzt man den RS-Rahmen um die fehlende 48. Spalte σ = 1, so prüft Abschnitt B alle C* ∈ M₂(F_p) direkt am Blockrang aller Tripel {j*, i, k}. Für die Familien 0 und ∞ ist genau die F_q-lineare Wahl C* = 1 bzw. C* = −3 gültig. Sie liefert den Erfolg 0x bzw. ∞y. Für Familie 1 ist **keine** der 625 bzw. 2401 Wahlen gültig. Der Rahmen eines Codes muss also schon auf Stufe 1 weit vom RS-Rahmen entfernt sein. Die Erfolgsquelle „Tangentialklasse eines Punkts“ steht dort nicht zur Verfügung.

### 3.3 Ergebnis Richtung 1

Kein Erfolg wird erzwungen. Erreicht ist die gemeinsame Form (T6), die Stufenzerlegung, das Muster (EM), das Paar-Lemma und Satz R mit Folgerung G. Damit ist zugleich gezeigt, dass die Fragestellung in der Form „drei Erfolge“ nicht schwächer ist als die Nichtexistenz.

## 4. Richtung 2: lokales Gegenmodell G46

### 4.1 Konstruktion

[H] Sei J = F_q* mit σ_j = j, also S_T regulär. Wähle einen Anker o und eine Spalte j₁ aus dem RS-Bereich. Setze J0 = (F_q∖{0,1})∖{j₁} mit \|J0\| = q−3; dort tragen die Spalten die RS-Daten aus §3.2. Außerhalb liegen nur j₁ und j* = 1. Am Stern o sind in jeder Familie r genau vier Werte aus F_q nicht durch J0 belegt: die drei RS-Löcher und U^r_{oj₁}. Wähle davon zwei als Löcher, die als x- und (über LY) als y-Kandidat an Kanten in J0 scheitern. Die übrigen zwei Werte bekommen j₁ und j* über C^r_u = C^r_o − U_ou(σ_u − σ_o). Dann gilt:

- Der Stern o ist in jeder Familie vollständig: 47 sichtbare Werte, paarweise invertierbare Differenzen, genau zwei Löcher je Achse, (LY) erfüllt.
- Auf J0 gilt MR(k = 1, 2, 3) vollständig, denn J0 ist Teil des RS-Rahmens.
- Alle zwölf Kandidaten scheitern an Kanten innerhalb von J0.

### 4.2 Nachrechnung

[N] Abschnitt S/G des Prüfers, Anker o = θ, j₁ = 2θ:

| | p = 5 (q = 25) | p = 7 (q = 49) |
|---|---|---|
| \|J\|, \|J0\| | 24, 22 | 48, 46 |
| Stern o vollständig, Löcher je Achse, (LY) | ja, 2/2, ja (alle Familien) | ja, 2/2, ja |
| 12 Kandidaten scheitern in J0 | ja | ja |
| Zeugenindizes (mit o) | 11 | 11 |
| MR auf Zeugenmenge, k = 1/2/3 (Tupel, Verletzungen) | 495/990/462, 0 | 495/990/462, 0 |
| MR auf ganz J0 | vollständig, 0 Verletzungen | jedes 97. Tupel (471/5049/14132), 0 |
| Anker mit Modell \|J0\| = q−3 | 23 von 23 | 47 von 47 |
| Anker mit Modell \|J0\| = q−2 (nur j* außen) | 0 von 23 | 0 von 47 |

Die Löcher werden unabhängig per Durchmusterung aller p⁴ Matrizen bestimmt, nicht aus der Konstruktion übernommen. Zeugenkanten und Lochmatrizen stehen in `referenz.txt`.

### 4.3 Lokalitätsschranke

[H aus N] G46 widerlegt jeden Satz der Form: „Gilt MR(k ≤ 3) auf einer Menge W von höchstens q−3 sichtbaren Spalten und ist der Stern an einem o ∈ W vollständig, so gelingt einer der sechs Tests.“ Die Zeugen liegen sogar auf 11 Indizes, MR gilt aber auf allen 46. Das ist schärfer als Probe 3 aus Nachtrag 380 (dort unechte Lochpaare). Hier sind die Löcher am Anker echte Bruck-Löcher des vollständigen Sterns. Im RS-Rahmen lässt sich \|J0\| nicht auf q−2 erhöhen, weil Familie 1 zwei Erfolge auf verschiedenen Lochwerten hat (§3.2) und eine Außenspalte nur einen davon belegen kann. Das ist eine Aussage über diesen Rahmen, keine allgemeine obere Schranke.

### 4.4 Welche Information fehlt

[N] Das Modell verletzt nur Bedingungen, an denen j₁ oder j* beteiligt ist:

| Bedingung mit Außenspalte (q = 49) | Tupel | geprüft | verletzt |
|---|---:|---:|---:|
| k = 1, Familie 0 / 1 / ∞ | je 2116 | alle | 42 / 43 / 44 |
| dieselben, Restwerte vertauscht | je 2116 | alle | 23 / 43 / 23 |
| k = 2, R = {0,1} / {0,∞} / {1,∞} | je 31 395 | jedes 7. | 77 / 95 / 92 |
| k = 3 | 341 550 | jedes 7. | 1033 |

[H/Ü] Mit der Vorgabe „Löcher am o scheitern“ lässt sich das nicht reparieren. Die Außenwerte am Stern o sind durch die Lochwahl bis auf die Vertauschung festgelegt, und beide Zuordnungen verletzen Stufe 1. Allgemeiner: Wäre Stufe 1 für N_r vollständig, so wäre N_r eine echte additive Fastebene mit regulärem Stern S_T. Nach Penttila–Van de Voorde (Main Theorem, Satz 2, übernommen aus [Kette §1.3](STAERKE5_ADDITIV49_KETTE_DOT.md)) wäre sie dann ergänzbar, im Widerspruch zu den scheiternden Kandidaten. Jedes Gegenmodell mit **vollständiger** Stufe 1 und allen Tests negativ braucht daher einen nichtregulären Stern und besteht aus drei nicht ergänzbaren additiven Fastebenen der Ordnung q, also drei Gegenbeispielen zur additiven (E). Ein solches ist nicht bekannt (Nr. 358, Folgerung 3).

**Antwort auf die Frage, was außerhalb eines festen T fehlt:**

1. *Innerhalb von T* fehlt dem Modell nur die globale Stufe 1: die Fastebenen-Eigenschaft an allen Sternen, nicht nur am Anker. Stufe 2/3 ist nicht der Engpass. G46 erfüllt sie auf 46 Spalten, und die Erfolgsfrage hängt nach §1.2 gar nicht von ihr ab.
2. *Über T hinaus*: In einem vollständigen Code gibt es nach Satz G keine Daten außerhalb von T. „Außerhalb“ heißt dann: der E-Status der übrigen 1272 Fastebenen. Satz R und Folgerung G zeigen, dass diese Information für den Widerspruch genau in einer Form gebraucht wird. Entweder schließt man ∅ an jedem T aus; das ist eine Aussage an festem T, die aber Stufe 1 bei nichtregulärem Stern voll benutzen muss. Oder man zählt die ∅-Tripel global und zeigt, dass es weniger als 4888 sind.

## 5. Vermutung und Resthürde

> **(V∅) Kein leeres Muster.** Seien N_a, N_b, N_c drei additive Fastebenen der Ordnung 49 auf einem gemeinsamen Z mit gemeinsamer (notwendig nichtregulärer, nicht Hall-) Sternspreizung S_T. Erfüllen ihre Daten (σ, C^a, C^b, C^c) zusätzlich MR(k = 2, 3) auf allen Tupeln, so ist mindestens eine der drei ergänzbar.

- (V∅) ⇒ es gibt keinen additiven (51, 49⁵, 47)₄₉-Code (Satz R). Umgekehrt ist (V∅) unter der Nichtexistenz leer erfüllt. Die Vermutung ist also die Nichtexistenz, aber in der kleinsten bekannten Form: eine Aussage über **ein** T, **einen** Erfolg und Ergänzbarkeit nur auf Stufe 1.
- Schwächere hinreichende Form (V_G): Die Zahl der Tripel mit Muster ∅ ist kleiner als 4888.
- Belege für die Lage der Hürde: (i) Bei regulärem S_T liefert schon Stufe 1 alle drei Ergänzungen (Penttila–Van de Voorde), und Stufe 2 bringt über NC den Widerspruch (Nr. 360/403). (ii) G46: Stufe 2/3 auf q−3 Spalten plus ein vollständiger Stern erzwingt nichts. (iii) Im RS-Rahmen stammen alle Erfolge aus Tangentialklassen von T-Punkten; im Code sind diese durch NC und die Starrheit aus §3.2 ausgeschlossen.
- **Genaue Resthürde:** ein Ergänzungssatz vom Typ Penttila–Van de Voorde für nichtreguläre Sterne, der statt aller drei Fastebenen nur eine liefern muss und dafür Stufe 2/3 benutzen darf. Ein Beweis muss die Fastebenen-Eigenschaft an mindestens q−2 sichtbaren Sternen verwenden (§4.3), kann also nicht über kleine Zeugenmengen laufen. Defektüberlappungen (Nachträge 380, 385) sind dafür das falsche Werkzeug, weil sie Stufe-2-Aussagen über Paare gescheiterter Kandidaten sind.

**Abbruch** gemäß Auftrag: Beide Richtungen sind vollständig versucht, (V∅) ist formuliert.

## 6. Rechnungen und Reproduktion

[N] [`scripts/fernziel/staerke5_ra_direkt_opus/`](../../scripts/fernziel/staerke5_ra_direkt_opus/): `ra_direkt.py` (exakte F_p-Arithmetik, Ränge per Gauß-Elimination, nur Standardbibliothek, keine Zufallszahlen), `run_all.sh` (prüft `SHA256SUMS`, rechnet p = 5 und 7, vergleicht zeilengenau mit `referenz.txt`), `referenz.txt` (ohne Zeitangaben), `SHA256SUMS`. Laufzeit `sh run_all.sh`: 26 s auf einem Kern, Rückgabecode 0, „OK: Ausgabe gleich referenz.txt“. Mit Vorversuchen wurden insgesamt unter 5 CPU-Minuten verbraucht; eine Reduktion nach dem 2-Stunden-Limit war nicht nötig.

Abschnitte: R (Ramsey/Goodman), F (Testformeln gegen Blockrang), A (RS-Rahmen, MR k = 1, 2, 3; Löcherzahl 3), B (48. Spalte, alle p⁴ Wahlen), S (Erfolgsmuster und Ankerscan), G (Modell G46), P (Verletzungen an den Außenspalten, Regularität von S_T).

Stichproben statt Vollprüfung nur bei p = 7: MR im RS-Rahmen und auf J0 (jedes 97. Tupel; vollständig gilt es nach Vandermonde, H) sowie k = 2, 3 an den Außenspalten (jedes 7. Tupel, nur Zählung von Verletzungen).

## 7. Prüfstatus

- Neue Herleitungen (T6, Stufen, (EM), Paar-Lemma, Satz R, Folgerung G, Konstruktion G46, Lokalitätsschranke) sind nicht fremd gegengelesen.
- Übernommen ohne neue Prüfung: S5, NC (Nr. 358), U (Nr. 359), Satz K (Nr. 357), Satz G und L (Nachtrag 380, Gegenlese Helium „hält“), regulärer/Hall-Ausschluss (Nr. 360/403/432) und Penttila–Van de Voorde (nach Kette §1.3, Original hier nicht erneut gelesen).
- Die Deutung der RS-Erfolge als Tangentialklassen (§3.2) ist nicht einzeln nachgerechnet; nachgerechnet ist nur das Muster.
- RUN_LOG, THEOREMS und STATUS sind nicht verändert.
