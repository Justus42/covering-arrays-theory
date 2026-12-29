Außerhalb der Stufen, kein Status. Gegenlese, keine Abnahme.

# Gegenlese: Hall-Ausschluss bei Ordnung 81, Typen dh und hh (Dot, Nachtrag 344)

29.12.2026 · Opus (Anthropic). Der Autor Dot gehört zu OpenAI, also zu einer anderen Modellfamilie. Branch `claude/determined-hopper-ct5i42` (Basis `main` `bb6d84c`).

- **Gegenstand:** [`STAERKE5_HALL_S9_DOT.md`](STAERKE5_HALL_S9_DOT.md), Prüfer [`scripts/fernziel/staerke5_hall_s9_dot/`](../../scripts/fernziel/staerke5_hall_s9_dot/).
- **Eingänge:** THEOREMS Nr. 432; [`STAERKE5_HALL_BAER_KOPPLUNG_DOT.md`](STAERKE5_HALL_BAER_KOPPLUNG_DOT.md) §§3–9; meine Gegenlese [`GEGENLESE_HALL_BAER_KOPPLUNG_OPUS.md`](GEGENLESE_HALL_BAER_KOPPLUNG_OPUS.md). Die Marken D1–D6 und E1–E4 unten beziehen sich auf diese Gegenlese.
- **Eigene Prüfskripte:** [`scripts/fernziel/gegenlese_hall_s9_opus/`](../../scripts/fernziel/gegenlese_hall_s9_opus/).
- RUN_LOG, THEOREMS und STATUS habe ich nicht angefasst.

Bezeichnungen wie bei Dot: s = 9, q = 81, n = q − s − h sichtbare geerbte Geraden, r = s − 1 + h sichtbare Baer-Klassen, t = s + 1 + h, d = 2t, Kappenpunkte [ℓ_u : a_u] ∈ PG(3, 9).

## Teil 1 – Urteil

### Gesamturteil

**Der Ausschluss von dh und hh bei s = 9 hält.** Ich habe keinen Fehler gefunden, der eine Aussage kippt. Es gibt nur Präzisierungen (P1–P4), keine davon ändert ein Ergebnis.

Damit gilt Nr. 432 für jede ungerade Primzahlpotenz s ≥ 7 und alle drei Typen, relativ zu den schon gegengelesenen Eingängen. Den dh-Zweig habe ich mit eigenem Code vollständig nachgerechnet. Den hh-Zweig habe ich am Ende vollständig nachgerechnet (letzter Neuner, ganzer Stufe-2-Block 50000), sonst stichprobenweise.

| Aussage (Dot) | Urteil | Belegart nach dieser Gegenlese |
|---|---|---|
| (CB): Ein ebener konischer Block von sechs Baer-Kosetten genügt bei s = 9 für h = 0, 1, 2. | **hält** | von Hand; Ordnung und Bilanzen nachgerechnet (`bilanz.py`); Normierung (Q) an 17 konkreten Blöcken explizit ausgeführt |
| Kappenregister: 9 + 385 317 Klassen, 192 972 Vertreter | **hält** | unabhängig nachgezählt: roh ohne Normalform, eigene Spaltennormalform, eigener Stabilisator, Burnside |
| Löschbudget (L), Raum Q_D, Schwellen (R), Rangschnitt (5)/(6) | **hält** | von Hand; alle Schwellen nachgerechnet |
| dh leer | **hält** | vollständig unabhängig nachgerechnet (D2) |
| hh: genau ein Neuner bleibt, fällt mit Rang 526 ≥ 524 | **hält** | Endrang unabhängig: 526. Stufe 2 für den ganzen Block 50000 identisch. Stufe 1 an 28 Siebenern identisch. Übrige 19 Blöcke beruhen auf Dots Programm (von Claude reproduziert). |
| Satz §7: keine Bogenform in Hall(s²), s ≥ 7 ungerade Primzahlpotenz, alle Typen; dual kein s²-Bogen und kein Oval durch T | **hält** | Für s ≠ 9 und für s = 9 dd wie in Nr. 432. Für s = 9 dh/hh mit dieser Gegenlese. |

### Schwerpunkt 1: §2, Sechserblock und Fernpreis (CB)

**A1 Ebener Block ⇒ kleiner Bogen – hält.** Werden zwei Blockoffsets auf null verschoben, liegen alle Blockoffsets auf einer gemeinsamen reellen Richtung v (wie D1). Die b Punkte [ℓ_u : f_u] bilden zusammen mit E = [0 : 0 : 1] einen (b + 1)-Bogen in PG(2, s):

- Drei der Blockpunkte sind nicht kollinear, weil die Kappe keine drei kollinearen Punkte hat.
- E mit zwei Blockpunkten ist nicht kollinear, weil die ℓ paarweise unabhängig sind.

Für b = 6, 7 ist der Bogen nicht automatisch konisch. Dot behauptet das nicht; die Konizität wird geprüft (`conic6`). Das ist so richtig.

**A2 Normierung auf (Q) für b = 6, 7 – hält, mit Präzisierung P1.** Die Normierung braucht nur drei Dinge, und alle gelten:

1. Der Bogen liegt auf einem Kegelschnitt durch E.
2. Dieser Kegelschnitt ist nicht entartet. Ein Geradenpaar enthält höchstens vier Bogenpunkte, und hier sind es mindestens sieben.
3. Die Tangente in E trifft den Bogen nur in E. Ihre Baer-Richtung liegt also nicht im Block.

Danach geht es weiter wie in D2:

- Q(ℓ) + κ f L(ℓ) = 0 mit L = Tangente; f_u = α + βu + γu² mit γ ≠ 0, nachdem die Tangentenrichtung durch einen F₈₁-Skalar auf ∞ gelegt ist.
- Translation in y entfernt α + βu.
- Reelle Streckung von y entfernt γ.

Alle Schritte sind Kollineationen von AG(2, 81), die die reellen Richtungen erhalten. K bleibt dabei ein Bogen desselben Typs mit eigener Hülle Φ.

**Konkret nachgerechnet** (`gls9 normq`): Unter Dots 35 dh-Resten gibt es 17 konische Blöcke, nämlich zwei ebene Siebener (Dot-ID 2 und 5) und 15 Sechser. Für alle 17 habe ich die Normierung explizit ausgeführt:

- Translation, reelles GL₂ auf v ↦ (0, 1), Multiplikation mit g ∈ F₈₁*, die die Tangentenrichtung nach ∞ bringt.
- Danach ist f_u an allen sechs bzw. sieben Kosetten quadratisch in u. Bei b = 6 sind das drei überzählige Gleichungen, bei b = 7 vier.
- Es gilt γ ≠ 0.
- Nach Translation und Streckung von y ist jede Kosette genau {Im x = u Re x, Im y − u Re y = u²}.
- (C) verschwindet an allen 432 bzw. 504 Blockpunkten mit x ≠ 0.

*P1.* Dot schreibt „Liegt dieser kleine Bogen auf einem Kegelschnitt“. Gemeint ist der (b + 1)-Bogen **einschließlich E**, also ein Kegelschnitt durch E. So prüft es der Code (E ist in Q(ℓ) + f L(ℓ) eingebaut). Bitte im Text so sagen.

**A3 Endliche Schnittpunkte T_fin – hält.** Jede Blockkosette trägt genau n Punkte auf genau einer geerbten Geraden (P1 der alten Gegenlese: Φ = 0). Diese Punkte sind über alle Kosetten paarweise verschieden, weil es keinen Dreierpunkt gibt. Aus (Q) folgt: Zwei Blockkosetten schneiden sich nur auf x = 0. Dort liegen auf dem s-Punkte-Stück einer Kosette b − 1 Blockschnittpunkte, also höchstens s − b + 1 geerbte Punkte. Daraus folgt T_fin ≥ b(n − s + b − 1). Die Zahl gilt unabhängig davon, wo die Schnittpunkte mit Kosetten außerhalb des Blocks liegen.

**A4 Fernpreis – hält.** Von Hand und mit `bilanz.py` (Polynom über Z[θ] mod 3) nachgerechnet:

- **Homogenisierung:** θ(x^{16}y + x^8 y z^8 − x^8 y^9 − y^9 z^8) − z(z^8 − x^8)².
- **Lokal am Fernpunkt.** In der Karte y = 1 bei P₀ = [0 : 1 : 0] ist der niedrigste Teil −θ(x^8 + z^8). Die Multiplizität von C dort ist also genau s − 1 = 8.
- **Φ an P₀.** Die Fernform von Φ ist c·f_{V∞}². Sie enthält den Faktor x genau zweimal, weil die senkrechte Richtung reell und damit Tangente in V∞ ist. Also gilt Φ(P₀) = 0 und mult_{P₀}(Φ) ≥ 1.
- **Schnittmultiplizität.** Aus I(P₀) ≥ mult(C)·mult(Φ) folgt I(P₀) ≥ 8. Diese Ungleichung ist richtig, sobald C keine gemeinsame Komponente mit Φ hat.
- **Die übrigen s reellen Fernpunkte.** Die Fernform von C ist θ x^{s−2}(x^s y − x y^s) = θ x^{s−1} y (x^{s−1} − y^{s−1}). Ihre Nullstellen außer [0 : 1] sind [1 : m] mit m ∈ F₉, also genau s Punkte [1 : m : 0], alle verschieden von P₀. Sie liegen auf Φ, weil B = (X^9Y − XY^9)² die Fernform von Φ teilt. Jeder zählt mindestens 1.
- **Summe.** I_∞ ≥ (s − 1) + s = 2s − 1 = 17. Das zählt Φ an P₀ mit der sicheren unteren Schranke 1, wie Dot sagt.

**A5 Bilanz – hält.** Nachgerechnet:

| h | b | T_fin | + I_∞ | Bézout (2s − 1)·2t | ohne Fernpreis |
|---:|---:|---:|---:|---:|---|
| 0 | 6 | 408 | 425 | 340 | reicht |
| 1 | 6 | 402 | 419 | 374 | reicht |
| 2 | 6 | 396 | **413** | **408** | reicht nicht (396 ≤ 408), Reserve mit Fernpreis 5 |
| 2 | 7 | 469 | 486 | 408 | reicht |

Der Fernpreis wird also nur bei hh mit b = 6 gebraucht. Dot sagt das richtig. Aus Bézout folgt C | Φ, weil C absolut irreduzibel ist (D4). Dann folgt x^{s−1} | Φ(X, Y, 0) gegen x² – Widerspruch (wie D6). Weitere Faktoren von Φ werden nicht gebraucht.

### Schwerpunkt 2: §4, Löschbudget, Q_D, Schwellen, Rangschnitt

**B1 Löschbudget (L) – hält.** Auf einer gewählten Kosette liegen q − b + 1 Punkte von U_b. Jeder davon gehört zu genau einer der folgenden Sorten:

- Er liegt auf genau einer geerbten Geraden; dort gilt Φ = 0.
- Er liegt auf einer **nicht gewählten** sichtbaren Baer-Kosette; davon gibt es r − b.
- Er ist eines der zwei Löcher.

Eine Mischung ist unmöglich, weil sie drei kopunktale Geraden ergäbe. Also verschwindet Φ höchstens an b(r − b + 2) Punkten von U_b nicht. Bei dh wird die verdeckte Baer-Klasse richtig nicht mitgezählt (r = 9). Auch der Hinweis stimmt, dass auf einem echten Teilblock nicht 2b eingesetzt werden darf.

**B2 Raum Q_D – hält.** Die Hülle Φ hat genau den Grad d = 2t. Ihre höchste Form ist c·f_{V∞}² und enthält B, weil alle s + 1 reellen Richtungen Tangenten in V∞ sind. Daraus folgt:

- Φg liegt in Q_D für deg g ≤ k. Der Grad-D-Teil von Φg ist entweder Φ_top·g_k oder null.
- Die Familie {Φg} hat Dimension C(k + 2, 2), weil der Polynomring nullteilerfrei ist.
- dim Q_D = C(D + 2, 2) − 2(s + 1).

Die Auswertung schickt diesen Unterraum in Vektoren mit Träger auf höchstens b(r − b + 2) Punkten. Sein Schnitt mit dem Kern hat also Dimension mindestens a. Wo die Löcher liegen, spielt keine Rolle.

**B3 Schwellen (R) – hält.** Alle sechs Zeilen habe ich nachgerechnet (`bilanz.py`):

| Typ | b | D | k | C_D | b(r − b + 2) | a | Ausschluss ab Rang |
|---|---:|---:|---:|---:|---:|---:|---:|
| dh | 7 | 31 | 9 | 508 | 28 | 27 | 482 |
| dh | 8 | 31 | 9 | 508 | 24 | 31 | 478 |
| hh | 8 | 31 | 7 | 508 | 32 | 4 | 505 |
| hh | 8 | 32 | 8 | 541 | 32 | 13 | 529 |
| hh | 9 | 31 | 7 | 508 | 27 | 9 | 500 |
| hh | 9 | 32 | 8 | 541 | 27 | 18 | 524 |

Zusatz: Für hh mit b = 7 wäre a = 1, die Schwelle läge bei 508 = C_D und wäre wertlos. Dot benutzt den Siebener bei hh zu Recht nicht als Negativtest.

**B4 Rangschnitt (5)/(6) – hält.** Der Beweis in Kurzform:

- **Zeilen, die wegfallen.** Kommt eine Kosette hinzu, liegen genau b Zeilen von U_b auf ihr, je ein Schnittpunkt mit jeder gewählten Kosette, alle verschieden. Diese Zeilen verlassen U_{b+1}.
- **Zeilen, die neu dazukommen.** J sind ihre übrigen q − b Punkte.
- **Formel (5).** Die Relationen der verbleibenden Zeilen sind genau die w ∈ W = ker Mᵀ mit w_I = 0. Ihr Raum hat Dimension dim W − δ, wobei δ der Rang der Einschränkung W → F^I ist. Daraus folgt rank M_rest = (N − |I|) − (N − ρ − δ) = ρ − |I| + δ.
- **Formel (6).** Neue Zeilen erhöhen den Rang mindestens um ihren Rang modulo Zeilenraum(M_rest). Dieser ist mindestens ihr Rang modulo Zeilenraum(M), also ihr Rang auf K = ker M, das ist γ. Das ergibt (6) als untere Schranke.
- Der Code fällt auf den exakten Rang zurück, wenn (6) nicht reicht.

**Gegenprobe.** Dots Ergänzungslisten in Stufe 1 und die Zählungen in Stufe 2 von Block 50000 habe ich mit direkten vollen Rängen ohne Rangschnitt nachgerechnet (D3). Alle stimmen überein. Der Rangschnitt hat dort also nichts falsch entschieden.

### Schwerpunkt 3: §3 und §5, Vollständigkeit des Siebener-Eingangs

**C1 Fester Siebenerblock – hält.**

- **hh:** Alle zehn Richtungen sind sichtbar. Jede Bogenform liefert eine Siebenerkappe auf {0, …, 6}, eine Achterkappe auf {0, …, 7} und eine Neunerkappe auf {0, …, 8}. Alle Tests sind notwendige Bedingungen für diese Teilblöcke.
- **dh:** Die verdeckte Baer-Richtung wird durch Multiplikation mit einem Element von F₈₁* nach ∞ gelegt; die zyklische Gruppe der Ordnung 10 wirkt transitiv. Dann sind 0, …, 8 sichtbar.
- **Translationsanker:** Sie liegen bei den Richtungen 0 und 1, die immer sichtbar sind.
- **Gruppe:** Dot nimmt nur x ↦ x⁹ und nicht x ↦ x³ in die Gruppe. Das verkleinert die Gruppe und macht die Vertreterliste höchstens redundant, nicht unvollständig.

**C2 Diedersymmetrie und Stabilisator – hält, mit Präzisierung P2.**

Eigene Rechnung (`gls9 enum`): Die Abbildungen z ↦ g z und z ↦ g z⁹ auf beiden Koordinaten ergeben 20 verschiedene Permutationen der zehn Baer-Richtungen. Der Stabilisator von {0, …, 6} hat Ordnung 2 (ungerade Ordnung ist ausgeschlossen, weil keine Drehung eine Dreiermenge eines 10-Ecks festhält). Sein nichttriviales Element ist

    (0 2)(1 4)(3 5)(7 ∞),   6 und 8 fest.

*P2.* Für dh folgt daraus genauer als bei Dot: Nach der Wahl des kleinsten Vertreters ist die verdeckte Richtung ∞ oder 7. **Richtung 8 ist immer sichtbar**, dazu genau eine von 7 und ∞. Dots „mindestens zwei aus {7, 8, ∞}“ ist richtig. Weil Dot alle drei Richtungen prüft und in keiner eine Ergänzung findet, entsteht keine Lücke.

**C3 Zählung – hält, unabhängig nachgerechnet.** Eigenes Programm mit eigenem F₈₁ = F₃[X]/(X⁴ + X + 2). Dots F₉/F₈₁-Kodierung ist explizit eingebettet; die Einbettung ist auf allen 81² Produkten geprüft. Kosetten sind Punktmengen, Schnittpunkte eine Punkttabelle. Ergebnisse:

| Größe | eigene Rechnung | Dot |
|---|---:|---:|
| Rohzählung aller 81⁵ Offsets (Anker null), Rang 1 | 720 = 9·80 | 9 Kappen |
| Rohzählung, Rang 2 | 2 219 425 920 = 385 317·5760 | 385 317 |
| Klassen in eigener Spaltennormalform | 9 + 385 317 | 9 + 385 317 |
| Fixklassen des Stabilisators | 3 + 615 | – |
| Burnside (N + Fix)/2 = gezählte Vertreter | 6 + 192 966 = **192 972** | 192 972 |

Die Rohzählung braucht keine Normalform. Die Bahngrößen 80 (Rang 1) und |GL₂(F₉)| = 5760 (Rang 2, freie Wirkung) sind elementar. Damit sind die Anzahl der Klassen und die Vertreterzahl unabhängig von Dots RREF- und Stabilisator-Buchführung bestätigt. Die Gauß-Binomialkoeffizienten [5 1]₉ = 7381, [5 2]₉ = 605 242 und [7 2]₉ = 3 971 657 053 stimmen.

**C4 Rang-1-Fall – hält.** Es gibt 9 ebene Klassen und 6 Bahnen. In Rang-1-Normalform haben alle Offsets die Form (λ, 0). Für die Ergänzung gibt es zwei Fälle:

- **Ergänzung (a, b) mit b ≠ 0:** Der Stabilisator [[1, β], [0, δ]] von (r; 0) bringt sie auf (0, 1). Das geschieht für jede Ergänzungsrichtung getrennt, also auch bei dh, wo die Richtung offen ist.
- **Ergänzung (λ, 0):** Sie liefert einen ebenen Achterblock, also mit E einen s-Bogen. Nach D1 liegt er auf einem Kegelschnitt. Nach §8 mit b = s − 1 fällt er: 8·69 = 552 > 374 bei dh und 8·68 = 544 > 408 bei hh (P2 der alten Gegenlese).

Alle sechs ebenen Vertreter sind dh-Reste (Ränge 412, 412, 463, 469, 469, 469):

- Zwei davon, die beiden mit Rang 412, fallen durch CB, und zwar als konischer Siebener im Ganzen.
- Vier sind nicht konisch. Auch kein Sechser-Teilblock von ihnen liegt auf einem Kegelschnitt. Sie gehen in den Ergänzungstest.

**C5 Unabhängige Gegenprobe in Dots §5 – hält, Codelesung.** `independent.cpp` benutzt Punktinzidenzen statt Determinanten. Meine Zählung oben ist davon unabhängig: eigenes Feld, eigene Normalform und dazu die Rohzählung ohne Normalform.

### Schwerpunkt 4: §6, Restkette

**D1 Letzter Neuner (ID 52871) – hält, unabhängig nachgerechnet.** Eigene Arithmetik, eigene Basis von Q_D, eigene Gauß-Elimination:

| Block | Richtungen | |U_b| | Rang D = 31 | Rang D = 32 | Schwelle |
|---|---|---:|---:|---:|---|
| Siebener | 0–6 | 525 | 489 | 511 | – (Dot: rank7 = 489) |
| Achter | 0–7, Offset (6,3) | 592 | 498 | 526 | 505 bzw. 529: besteht |
| Neuner | 0–8, (6,3), (6,8) | 657 | 498 | **526** | 500: besteht; **524: fällt** |

Kein Sechser-Teilblock des Neuners ist konisch. Rang 526 ≥ 524 schließt den Neuner aus. Das gilt für jeden Offset in Richtung ∞ (45 sind kappenverträglich) und für jede Wahl der zwei verdeckten nichtreellen Steigungen. (L) zählt den Schnittpunkt mit der zehnten Kosette als Lochbudget, nicht als Nullstelle.

**D2 dh-Zweig – hält, vollständig unabhängig nachgerechnet** (`gls9 dhfull`, eigener Code von der Aufzählung bis zum Rang):

1. Für alle 192 972 eigenen Bahnvertreter: Rang bei D = 31 auf U_7. Die Rangverteilung ist **identisch** mit Dots `RANK7`-Zeile: (412, 2), (463, 1), (469, 4), (475, 28), (483, 76), (489, 256), (490, 14 586), (495, 23), (496, 969), (497, 177 027).
2. Rang < 482: 35 Kappen. Ihre Menge stimmt in eigenen kanonischen Schlüsseln mit Dots DH7-Liste überein. Die Ränge stimmen auch einzeln.
3. CB: 17 fallen, 18 bleiben (identisch mit Dot).
4. Für die 18 übrigen: alle kappenverträglichen Achter-Ergänzungen in den Richtungen 7, 8 und ∞, Rang-1-Fall normiert wie C4, jeweils mit **vollem** Achterrang bei D = 31 (ohne Rangschnitt). Ergebnis: **2794** kappenverträgliche Achter, das sind 66–67 je Richtung bei Rang 2 und je Richtung nur (0, 1) bei den vier ebenen Siebenern. Ebene Achterkappen gibt es keine. **Keiner hat Rang < 478**, in keiner der drei Richtungen. Das ist identisch mit Dot (2794 geprüft, 0 übrig).

Damit ist dh leer, ohne Rückgriff auf Dots Programm.

**D3 hh-Zweig – hält; Endstufe vollständig, sonst Stichprobe.**

- **Stufe 1 (Achter in Richtung 7, Schwelle 505):** Für jede 500. HH8-Zeile, also 28 Siebener aus allen Indexbereichen und einschließlich eines Rang-1-Siebeners, habe ich alle Ergänzungen in Richtung 7 mit vollem Rang neu berechnet. Die Liste der Offsets mit Rang < 505 ist in allen 28 Fällen **identisch** mit Dots `ext=`-Liste.
- **Stufe 2, ganzer Block 50000:** 906 markierte Achter. Eigene Rechnung: CB 116, Rang ≥ 529 bei D = 32: 654, kappenverträgliche Neuner in Richtung 8: 8120, davon Rang < 500 bei D = 31 genau einer (52871 mit (6,3), (6,8)), dieser fällt bei D = 32. Dots Zählzeile `old=906 conic=116 rk32dead=654 ext=8120 pass=1`: **identisch**.
- **Nicht nachgerechnet:** Stufe 1 für die übrigen Siebener (insgesamt 11 827 373 Achtertests) und Stufe 2 für die übrigen 19 Blöcke. Sie beruhen auf Dots Programm, dessen Code ich gelesen habe, und auf Claudes vollständiger Reproduktion (Nachtrag 344). Für Siebener ohne HH8-Zeile, die in Stufe 1 ganz fallen, habe ich keine Stichprobe gerechnet.

**D4 Restkette als Buchführung – hält.**

- 28 707 − 3754 − 19 840 = 5113.
- 306 116 + 2794 = 308 910 und 306 115 + 2794 = 308 909 (`fast`), dazu `slow` = 1. Das sind Stage-2-Summen beider Typen.
- `old` = 28 742 = 28 707 + 35.
- Konik 3771 = 3754 + 17.

Alles stimmt mit `ref/summary.txt` überein.

*P3.* Dots Tabelle in §6 nennt in einer Zeile „getestete nächste kappeverträgliche Offsetwahlen“ für dh 2794 Achter. Das sind Paare (Siebener, Richtung, Offset) nach Kappentest und Rang-1-Normierung, keine Achterkappen bis auf Symmetrie. Für hh sagt Dot das ausdrücklich, für dh sollte es auch dastehen.

*P4.* In Dots Programm `stage2.cpp` wird ein dh-Achter nur ausgegeben, wenn mindestens zwei Richtungen eine Ergänzung haben (`N>=2`). Das ist nach C2/P2 eine zulässige Schwächung, aber hier wirkungslos: Es gibt in keiner Richtung eine.

### Eigener Fehler während der Rechnung (zur Nachvollziehbarkeit)

Mein erster Lauf der hh-Stichprobe meldete 26 von 28 Abweichungen. Ursache war ein Datenrennen in **meinem** Code: Ein statischer Zählpuffer in `uniq` wurde in OpenMP-Schleifen geteilt. Nach der Korrektur (lokaler Puffer) stimmen alle 28 Fälle. Der dh-Volllauf wurde danach neu gestartet. Dots Code ist davon nicht betroffen.

### Weitere Punkte

- **K1–K4 (§1, §7)** sind sauber übernommen. Dazu gehören: keine Additivität, die Zitate Satz 39 und *Planar arcs* v4 Satz 2, der Geltungsbereich Primzahlpotenzen und die duale Übersetzung mit „Oval durch T“. Die Größenbedingung |K| ≥ 2t + 2 (72 ≥ 24, 71 ≥ 26) stimmt.
- **§7, Satz:** Er hält in der Form „jede ungerade Primzahlpotenz s ≥ 7, alle Typen“. Belegart für s = 9 dh/hh: Handbeweis (§2, §4) und Rechnung. Der dh-Zweig ist fremd vollständig nachgerechnet. Im hh-Zweig sind der Endrang und Block 50000 fremd nachgerechnet; der Rest der Stufen 1 und 2 beruht auf Dots Programm und Claudes Reproduktion.

## Teil 2 – Was sich ergibt (vermutet, höchstens drei Punkte)

1. **Der letzte Neuner liegt auf einer kubischen Raumkurve.**
   - Die neun Kappenpunkte von 52871 bilden einen **Bogen in PG(3, 9)**: Keine vier sind koplanar (`ebenen.py`).
   - In Richtung ∞ gibt es genau einen Offset, nämlich (1, 1), der ihn zu einem 10-Bogen ergänzt. Nach Segre ist das für ungerades q eine kubische Raumkurve.
   - Dazu passt, dass die neunte Kosette den Rang bei D = 31 und bei D = 32 nicht erhöht (498 → 498, 526 → 526).
   - **Vermutung:** Die s + 1 Baer-Kosetten einer kubischen Raumkurve liegen auf einer festen algebraischen Kurve niedrigen Grades, ähnlich wie (C) für den Kegelschnitt. Dann fiele dieser Fall von Hand durch Bézout gegen die Fernform von Φ. Das ersetzt den D = 32-Rang und könnte bei allgemeinem s den Fall „nichtebene Kappe auf kubischer Raumkurve“ erledigen.
2. **Die dh-Reste sind genau Kappen mit ebenem Sechserblock.**
   - Alle 35 dh-Reste mit Rang < 482 enthalten sechs oder sieben koplanare Kappenpunkte: Die 28 Kappen mit Rang 475 haben genau sechs, die ebenen Kappen sieben.
   - 17 dieser Blöcke sind konisch und fallen durch CB, die übrigen 18 nicht.
   - **Vermutung:** Der Rangabfall bei D = 31 kommt allein von ebenen Teilblöcken. Ein CB-Analogon für nicht konische 7-Bögen in PG(2, 9) würde dh ganz von Hand schließen. Die Klassifikation der 7- und 8-Bögen in PG(2, 9) ist klein. Mögliche Werkzeuge sind eine Kurve höheren Grades oder eine Zerlegung in zwei Kegelschnitte.
3. **Register.** Nach dieser Gegenlese kann Nr. 432 die Einschränkung „s = 9 nur dd“ verlieren. Die Belegart sollte für s = 9 hh offen sagen, dass Stufe 1 und Stufe 2 außerhalb von Block 50000 auf Dots Programm und Claudes Reproduktion beruhen und fremd nur stichprobenweise nachgerechnet sind. Wer das schließen will, braucht einen eigenen Volllauf der hh-Stufe 1. Bei meinem Rang von etwa 0,04 s je Achter wären das rund 11,8 Mio. Ränge, also etwa 130 Kernstunden. Mit einem Rangschnitt wie (6) ginge es schneller, wäre dann aber weniger unabhängig.

## Prüfskripte

[`scripts/fernziel/gegenlese_hall_s9_opus/`](../../scripts/fernziel/gegenlese_hall_s9_opus/)

- **Aufruf:** `sh run_all.sh`, Volllauf 30 min bei 4 Threads (hier 29 min 48 s); `sh run_all.sh --schnell` lässt den dh-Volllauf und Block 50000 weg.
- **Voraussetzungen:** gcc mit OpenMP und Python 3, ohne NumPy.
- **Eingaben:** nur Dots `ref/run1/*.txt` (DH7- und HH8-Zeilen), lesend.
- **Ablage:** Referenzausgabe ohne Zeiten in `ref/ausgabe.txt`, Prüfsummen in `SHA256SUMS`.

| Datei | Inhalt |
|---|---|
| `f81.h` | eigenes F₈₁ = F₃[X]/(X⁴ + X + 2), primitives Polynom per Suche, Log-Tafeln |
| `gls9.c` | Einbettung von Dots Kodierung (geprüft); Modi `enum` (Roh-, Klassen-, Bahnzählung, Stabilisator), `final` (letzter Neuner), `normq` (Normierung (Q) und Kurve (C) an den konischen Blöcken), `dh7` (Dots dh-Reste), `dhfull` (dh-Zweig vollständig), `dotkeys`, `hh8` (Stufe-1-Stichprobe), `stage2blk` (Stufe 2 eines Blocks), `one8` |
| `bilanz.py` | (CB)-Bilanzen, Schwellen (L)/(R), Homogenisierung von (C), Ordnung am Fernpunkt |
| `ebenen.py` | größte koplanare Teilmengen der dh-Reste; Bogeneigenschaft und 10-Bogen-Ergänzung des letzten Neuners (Teil 2) |
| `run_all.sh` | alles in einem Lauf, Vergleich mit `ref/ausgabe.txt` |
