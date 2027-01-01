# Stärke 5, Ordnung 49 – die André-Lücke 16 ≤ s ≤ 30: Satz DL für gemischte halbierte Typtripel

31.12.2026 · Opus (Anthropic) · nach dem Merge von #929 begonnen. Lesestand `main @ 0799096` (Merge #930, 31.12.2026 18:25:57 UTC; #929 = `f3e17c2`, 18:25:59 UTC, ist Vorfahre). `RUN_LOG`, `THEOREMS`, `STATUS` nicht angefasst.

**Ergebnis zuerst.** Die Lücke ist geschlossen, relativ zu den C-Eingängen 413/414, und zwar ohne neue Tests für niedrige Sterne.

1. **Reduktion (H).** Die Eckenzählung DA12 benutzt vom Typ eines Sterns nur, dass seine beiden André-Träger alle sichtbaren Punkte überdecken. Das gilt für jeden André-Stern (34 + 18 − 2 = 50, 26 + 26 − 2 = 50). Für 16 ≤ s ≤ 30 hat eine All-André-Fastebene h = 49 − s ≥ 19 halbierte Sterne. Zwölf davon erzwingen ein gegenseitig gutes Paar a, b mit zwei gemeinsamen guten Nachbarn i, j₀, alle vier halbiert. Gebraucht wird also nur Satz DL für **gemischte halbierte Typtripel**. Gemischte Tripel mit niedrigen Sternen sind nicht nötig.
2. **Satz DLM (N/H).** Für alle 15 noch fehlenden Typtripel (Anker b, Anker a, Drittstern i) aus den drei Halbierungstypen gilt DL: Es gibt keine Auswahl von 46 Tripeln mit vollständigen 48er-Listen, (DD*) und höchstens 11 gleichzeitig A- und B-guten Zeilen. Geprüft wurden alle Paarbahnen, insgesamt **23 941 211** Paar-Typ-Instanzen (Paarbahn mal Drittsterntyp), **0 Treffer, kein CAP**.
3. **Satz AA (H/Ü, bedingt auf C-Eingänge).** Keine additive Fastebene der Ordnung 49 im hypothetischen Stärke-5-Code hat lauter André-Sterne. Für s ≤ 37 liefern DA12 + DLM den Anfang (C ≥ 13), DD12⁺ die Kompatibilität, D2 einen K-Block b ≥ 15 und Nachtrag 414 die volle Starrheit. Für s ≥ 31 gilt MIX31 (Nr. 456). Die Bereiche überdecken 0 ≤ s ≤ 49.
4. **Niedrige Sterne (N).** Die Suchräume des DL-Analogons für niedrige Sterne sind exakt beziffert (§5). Ihr Umfang ist etwa zwölfmal so groß wie die halbierte Rechnung. Gerechnet wurden die homogenen Tests (alle drei Sterne desselben niedrigen Typs) mit kleinem Ankerträger: **alle negativ**, 0 Treffer, 32 CAPs, alle mit 50 > 48 entschieden. Damit gilt DL für homogene niedrige Tripel in jeder Trägerwahl. Für den Schluss wird das nicht gebraucht.

| Nr. | Aussage | Belegart | Geltung / Eingänge |
|---|---|---|---|
| L1 | DA12 ist typfrei: zwölf beliebige André-Sterne erzwingen ein gegenseitig gutes Paar mit zwei gemeinsamen guten Nachbarn in der Menge | H, Zählung N | Zweiträgerüberdeckung; Dot, Nachtrag 407 §4 |
| L2 | Für s ≤ 37 genügen zwölf halbierte Sterne; die Typtripel sind dann halbiert | H | L1 |
| L3 | Satz DLM: DL für alle 18 halbierten Typtripel bis Ankertausch (15 neu, 3 homogen übernommen) | N/H | Listen und Normalform aus Nachtrag 407/413; eigener Prüfer `dltest` |
| L4 | Neuer notwendiger Vorfilter W0 (≥ 35 verschiedene A-, B-, Q-Indizes in Zeilen mit g = 0) und zweistufiger Abdeckungsfilter K1/K2 | H/N | ändern kein Ergebnis (Regression Dickson identisch) |
| L5 | Satz AA: keine All-André-Fastebene, jedes s | H/Ü | DD12⁺, D2, MIX31 (Nr. 456, B), DA12, DL Dickson, D15, B15-dom (Nr. 458, B), DL {1,2,3}, {1,2,5}/{1,2,6} (Nachtrag 413, C), MA19 (Nachtrag 414, C) |
| L6 | Exakte Suchraumgrößen für niedrige Sterne (Listen, Paarbahnen nach Burnside, gegen explizite Zählung geprüft) | N | §5 |
| L7 | Homogene DL-Tests niedriger Sterne mit kleinem Ankerträger | N/H | (S, S) und (S, D) für {1,2}, {1,3}, {3,4}: 0 Treffer; (D, D) ohne Rechnung (C ≥ 15) |

H = hergeleitet, N = nachgerechnet (eigene exakte Rechnung), Ü = übernommen. Nicht fremd gegengelesen. Kein Lean-Lauf, kein Katalog, keine Kappenregister.

## 1. Ausgangslage [Ü]

Bezeichnungen wie in Nr. 456, 458 und den Nachträgen 404, 407, 413, 414. Ein André-Stern hat zwei reguläre Träger mit gemeinsamen Achsen. Bei |U| = 2 (niedrig) haben sie 34 (dominant, D) und 18 (klein, S) Komponenten, bei |U| = 3 (halbiert, hoch) je 26. Ein Paar a, b ist gegenseitig gut in gewählten Trägern, wenn b im gewählten Träger von a liegt und umgekehrt; gemeinsame gute Nachbarn liegen in beiden gewählten Trägern.

Die Schlusskette nach einem **Anfang** (gegenseitig gutes Paar mit C ≥ 13 gemeinsamen guten Nachbarn, beliebige Träger):

- DD12⁺ (Nr. 456 §3): Das Paar ist kompatibel, ausdrücklich auch für nicht dominante Träger.
- D2 (Nr. 453): K-Block mit b ≥ 2 + C ≥ 15.
- Nachtrag 414 (C): In einem All-André-System erzwingt jeder K-Block mit b ≥ 15 volle K-Starrheit (B20, B15-dom, Mischtabelle 404, MA19). Dann ist die Fastebene regulär, im Widerspruch zu Nr. 360/403.

Offen war nach [Kette §2.2](STAERKE5_ADDITIV49_KETTE_DOT.md) und Nachtrag 414 nur, den Anfang für 16 ≤ s ≤ 30 zu erzwingen. Bisher war er erzwungen, wenn **ein** Halbierungstyp mindestens 12 Sterne hat (DA12 + homogenes DL). Das gilt sicher erst ab h ≥ 34, also s ≤ 15.

## 2. Reduktion auf halbierte Typtripel [H]

**L1 (DA12 typfrei).** Dots Beweis (Nachtrag 407 §4) wählt für jedes geordnete Paar (x, y) einer Zwölfermenge S an x einen Träger, der y enthält, und färbt so die 11 anderen Punkte an x mit zwei Farben. Eine Ecke x des Dreiecks xyz ist gut, wenn y und z an x dieselbe Farbe haben. Je Stern gibt es mindestens min_x [C(x,2) + C(11−x,2)] = 25 gute Eckenpaare, zusammen 300. Ein Dreieck mit t guten Ecken liefert C(t,2) ≥ t − 1 Beiträge (Paar, gemeinsamer guter Nachbar). Das ergibt mindestens 300 − 220 = 80 > 66 = C(12,2) Beiträge, also ein Paar mit zwei Nachbarn. Benutzt wird nur, dass jeder Punkt an x in mindestens einem der beiden Träger liegt. Das gilt für jeden André-Stern, denn beide Träger zusammen enthalten alle 50 Komponenten (`zaehlung.py`).

**L2.** Ist h ≥ 12, wähle S als zwölf halbierte Sterne. Das erzwungene Paar a, b und der Nachbar i sind dann halbiert, j₀ ist beliebig (in DL nur als Normierung I). DL wird für das Typtripel (Typ von b, Typ von a, Typ von i) gebraucht. Die Listen A (Stern b) und B (Stern a) tragen ihre Marken im gewählten Träger, Q (Stern i) ist beliebig markiert, genau wie in Nachtrag 407 §1.1.

**Gedeckelte Fälle.** Dots Argument 50 > 48 (Nachtrag 407 §3.3) benutzt nur gemeinsame Achsen an beiden Ankern und die Zweiträgerüberdeckung an a und b. Es gilt typfrei.

**Kombinationen.** Bei drei Typen gibt es 27 geordnete Typtripel. Der Ankertausch (A, B, Q) ↦ (B, A, Q⁻¹) erhält (DD*) und den Gutpreis, und jede Q-Familie ist invers-abgeschlossen (Nachtrag 413 §2). Es bleiben 18 Klassen, davon 3 homogen (Nachtrag 407, 413) und **15 neu**.

Warum nicht niedrig: Für s ≤ 30 gibt es stets mindestens 19 halbierte Sterne, und schon zwölf genügen. Niedrige Typtripel würden erst für s ≥ 38 gebraucht; dort greift MIX31.

## 3. Prüfer [H/N]

`dltest.cpp` ist eine Neuschreibung des Prüfers aus Nachtrag 413 (`typtest.cpp`) für drei getrennte Listenfamilien. Normalform, Zeilenregel (I-Zeile), (DD*), Suche und Hall-Tests (`search.hpp`) sind unverändert übernommen.

| Stufe | Bedingung | Notwendigkeit |
|---|---|---|
| K1 | höchstens 2 der 48 Q-Werte unter den 384 häufigsten Nichtprodukten (Bitscheiben, Q-Listen in Blöcken zu 4096, AVX-512) | Teilmenge von K |
| K2 | höchstens 2 Nichtprodukte insgesamt (exakt nachgezählt) | K (Dot) |
| F1 | ≥ 46 verschiedene A- und B-Indizes | Dot |
| W0 | ≥ 35 verschiedene A-, B- und Q-Indizes in Zeilen mit g = 0 | neu, siehe unten |
| W | Paarungen ≥ 35 aus Zeilen mit g = 0, alle drei Projektionen | Nachtrag 413 §4.2 |
| H | Paarungen ≥ 46, alle drei Projektionen | Nachtrag 413 §4.2 |
| S | vollständige Verzweigung, Knotendeckel 2·10⁵ mit CAP-Meldung | Nachtrag 413 |

**W0 [H].** Eine zulässige Auswahl hat höchstens 11 Zeilen mit g = 1, also mindestens 35 mit g = 0. Diese sind in jeder Koordinate verschieden. W0 folgt also aus W und ist nur ein billiger Vortest.

**K1/K2 [H].** Hat eine Q-Liste schon drei Werte unter einer Teilmenge der Nichtprodukte, fällt sie in K. K1 ist daher notwendig, K2 entscheidet exakt. Die Zählerstände sind von K1 unabhängig (gemessen für K1 = 128, 192, 256, 384, 600: identisch).

**Laufzeit.** Vorab per Stichprobe (8450 Paare der Kombination {1,2,3}/{1,2,5}, Q = {1,2,5}) gemessen: alter Prüfer 2,4 ms je Paar, also etwa 8 CPU-h für alle 15 Kombinationen. Das lag über der Grenze. Abdeckung K war 85 % der Zeit, und zwar rechengebunden: rund 850 Nichtprodukte je Paar, 2412 Wörter je Element. Mit K1/K2 und einer Registerfassung (drei Bitebenen in 24 zmm-Registern, `vpternlogq`) sind es 0,68 ms je Paar. Schätzung danach: 2,2 CPU-h. Tatsächlich: Die 15 Kombinationen liefen mit 4 Prozessen in 49 min Wand (höchstens 3,3 CPU-h). Die Schätzung lag also zu niedrig, die Grenze von etwa 3 CPU-h ist knapp überschritten; die Ursache der Abweichung habe ich nicht untersucht. Der ganze Lauf mit niedrigen Tests braucht 63 min Wand auf 4 Kernen.

**Regression [N].** Auf Dicksons homogenem Test (Listen und Paare wie Nachtrag 413) liefert `dltest` exakt die alten Zahlen: 99 085 Paare, 94 418 mit Q, 3 098 426 Tripel nach K, 307 920 nach F1, 335 durchsucht, 260 304 Knoten, 0 Treffer, derselbe CAP (120, 2652, 8945), mit 50 > 48 entschieden. Die Positivkontrolle aus Nachtrag 413 (Kegelschnitt, künstliche Gutmarkierung, genau 11 gute Zeilen; Annahme bei L = 11, Ablehnung bei L = 10) läuft unverändert mit.

## 4. Satz DLM: Ergebnis [N]

Paarbahnen explizit (`pairs.cpp` mit Ankertausch bei gleichem Typ, `mpairs.cpp` sonst). Die gerichteten Zahlen stimmen mit einer unabhängigen Burnside-Zählung überein (`fixcount.cpp`, `suchraum.py`):

| Ankertypen (A, B) | Paarbahnen | Herkunft |
|---|---:|---|
| {1,2,3}, {1,2,3} | 850 254 | ungeordnet |
| {1,2,5}, {1,2,5} | 3 370 254 | ungeordnet |
| {1,2,4}, {1,2,4} | 99 085 | ungeordnet |
| {1,2,3}, {1,2,5} | 3 379 707 | gerichtet = alle |
| {1,2,4}, {1,2,3} | 575 994 | gerichtet = alle |
| {1,2,4}, {1,2,5} | 1 144 974 | gerichtet = alle |

| A (Stern b) | B (Stern a) | Q (Stern i) | Paare | nach K | F1 | W0 | W | H = durchsucht | Knoten | Treffer | CAP |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| {1,2,3} | {1,2,3} | {1,2,5} | 850 254 | 98 733 275 | 13 147 412 | 36 222 | 1 791 | 241 | 379 606 | 0 | 0 |
| {1,2,3} | {1,2,3} | {1,2,4} | 850 254 | 18 173 294 | 2 125 621 | 16 442 | 840 | 84 | 95 969 | 0 | 0 |
| {1,2,5} | {1,2,5} | {1,2,3} | 3 370 254 | 205 059 024 | 26 125 377 | 39 236 | 2 803 | 271 | 1 036 341 | 0 | 0 |
| {1,2,5} | {1,2,5} | {1,2,4} | 3 370 254 | 72 445 977 | 8 509 250 | 24 889 | 289 | 13 | 367 427 | 0 | 0 |
| {1,2,4} | {1,2,4} | {1,2,3} | 99 085 | 6 260 598 | 680 292 | 8 083 | 65 | 0 | 0 | 0 | 0 |
| {1,2,4} | {1,2,4} | {1,2,5} | 99 085 | 12 402 302 | 1 390 830 | 12 834 | 405 | 9 | 68 | 0 | 0 |
| {1,2,3} | {1,2,5} | {1,2,3} | 3 379 707 | 217 586 453 | 26 086 987 | 48 025 | 1 972 | 428 | 497 805 | 0 | 0 |
| {1,2,3} | {1,2,5} | {1,2,5} | 3 379 707 | 412 448 279 | 52 108 583 | 88 616 | 5 788 | 476 | 1 497 556 | 0 | 0 |
| {1,2,3} | {1,2,5} | {1,2,4} | 3 379 707 | 73 089 427 | 8 409 887 | 20 060 | 1 438 | 266 | 351 744 | 0 | 0 |
| {1,2,4} | {1,2,3} | {1,2,3} | 575 994 | 37 680 442 | 4 208 807 | 15 628 | 511 | 77 | 94 626 | 0 | 0 |
| {1,2,4} | {1,2,3} | {1,2,5} | 575 994 | 69 724 050 | 8 388 664 | 26 650 | 458 | 10 | 311 091 | 0 | 0 |
| {1,2,4} | {1,2,3} | {1,2,4} | 575 994 | 14 972 186 | 1 311 711 | 12 369 | 204 | 0 | 0 | 0 | 0 |
| {1,2,4} | {1,2,5} | {1,2,3} | 1 144 974 | 71 188 312 | 8 375 086 | 23 397 | 445 | 250 | 318 585 | 0 | 0 |
| {1,2,4} | {1,2,5} | {1,2,5} | 1 144 974 | 144 142 047 | 16 924 034 | 46 819 | 1 089 | 20 | 474 432 | 0 | 0 |
| {1,2,4} | {1,2,5} | {1,2,4} | 1 144 974 | 29 872 709 | 2 683 462 | 17 892 | 208 | 0 | 0 | 0 | 0 |
| **Summe** | | | **23 941 211** | 1 483 778 375 | 180 476 003 | 437 162 | 18 306 | 2 145 | 5 425 250 | **0** | **0** |

Anteil entschiedener Paarbahnen: 100 % in allen 15 Kombinationen. Kein Treffer, kein CAP. W0 nimmt 99,8 % der F1-Tripel weg, W danach 96 %, H 88 % des Rests. Die Suche selbst ist klein (2145 Instanzen, 5,4 Mio. Knoten).

**Satz DLM [N/H].** Sind a, b, i halbierte André-Sterne beliebiger Typen, a, b gegenseitig gut mit den gemeinsamen guten Nachbarn i, j₀, so gibt es eine Wahl der Ankerträger mit mindestens 13 gemeinsamen guten Nachbarn. Lochlagen, Markierung von i, j₀ und alle übrigen Sterne sind beliebig. Zusammen mit Dot (Dickson, Nachtrag 407) und Nachtrag 413 ({1,2,3}, {1,2,5}/{1,2,6}) sind damit alle 27 geordneten halbierten Typtripel entschieden.

## 5. Niedrige Sterne: exakte Suchräume [N]

Listen mit `lists2.cpp`, einer Verallgemeinerung von `lists.cpp` auf beliebige Normmengen. Sie reproduziert die Listen von {1,2,3} byteweise. Die drei niedrigen Typen sind die Quotientenklassen 2/4, 3/5 und 6 der gewechselten Zweiermenge U, Vertreter {1,2}, {1,3}, {3,4} (6, 6 und 3 Normmengen). Der gute Träger ist entweder der dominante (D, Normmenge = Komplement von U) oder der kleine (S, Normmenge U). Die Gutmarkierung ist eindeutig: Der gewählte Träger trifft die Liste in 32 (D) bzw. 16 (S) Elementen, jeder andere Körper in höchstens 10.

| Typ | Träger | A/B-Bahnen | A/B-Listen | Q-Bahnen | Q-Listen |
|---|---|---:|---:|---:|---:|
| niedrig {1,2} | D (34) | 1188 | 47 124 | 1722 | 154 350 |
| niedrig {1,2} | S (18) | 168 | 6426 | (dieselbe Q-Familie) | |
| niedrig {1,3} | D (34) | 1152 | 47 124 | 1659 | 154 350 |
| niedrig {1,3} | S (18) | 159 | 6426 | (dieselbe Q-Familie) | |
| niedrig {3,4} | D (34) | 576 | 23 562 | 840 | 77 175 |
| niedrig {3,4} | S (18) | 90 | 3213 | (dieselbe Q-Familie) | |
| halbiert {1,2,3} | 26 | 516 | 20 475 | 720 | 77 175 |
| halbiert {1,2,5}/{1,2,6} | 26 | 1011 | 40 950 | 1407 | 154 350 |
| halbiert {1,2,4} Dickson | 26 | 187 | 6825 | 265 | 25 725 |

Alle Q-Familien sind invers-abgeschlossen.

Paarbahnen (gerichtet, Burnside; der volle Ausdruck steht in `ref/suchraum.txt`):

| A-Familie | × {1,2,3} | × {1,2,5} | × {1,2,4} | × S desselben Typs | × D desselben Typs |
|---|---:|---:|---:|---:|---:|
| {1,2} D | 3 906 144 | 7 779 024 | 1 325 808 | 1 235 520 | 8 990 784 |
| {1,2} S | 536 778 | 1 068 138 | 182 796 | 170 028 | – |
| {1,3} D | 3 881 412 | 7 734 852 | 1 313 784 | 1 214 244 | 8 885 808 |
| {1,3} S | 530 595 | 1 057 095 | 179 790 | 165 951 | – |
| {3,4} D | 1 940 706 | 3 867 426 | 656 892 | 310 554 | 2 221 452 |
| {3,4} S | 272 511 | 541 431 | 93 402 | 44 307 | – |

Explizit nachgezählt (`mpairs`, gleich): (S, S) gerichtet 170 028 / 165 951 / 44 307, tauschfest 1086 / 1077 / 549, also ungeordnet **85 557 / 83 514 / 22 428**; (S, D) 1 235 520 / 1 214 244 / 310 554.

**Umfang.** Das Analogon von DL für niedrige Sterne umfasst Anker D oder S jedes niedrigen Typs, gemischt mit beliebigen anderen André-Typen, und sechs Q-Familien. (D, D) zweier niedriger Sterne braucht keine Rechnung, denn C ≥ 47 − 16 − 16 = 15 (Nr. 456 §5.1). Schon die Kombinationen mit einem dominanten niedrigen und einem halbierten Anker ergeben 2,1·10¹³ Paar-Q-Prüfungen, alle Ankerpaare mit einem niedrigen Stern außer (D, D) zusammen 2,9·10¹³. Für alle 18 halbierten Klassen sind es 2,4·10¹², für die 15 neuen 1,8·10¹². Bei der gemessenen Rate (≈ 6·10⁻⁹ s je Prüfung) wären das etwa 36 bzw. 50 CPU-h. Das liegt weit über der Grenze. Es ist auch nicht nötig (§2).

**Homogene Tests mit kleinem Ankerträger [N].** Gerechnet für alle drei niedrigen Typen, Anker (S, S) und (S, D), Drittstern desselben Typs:

| Typ | Anker (A, B) | Paare | nach K | F1 | W0 | W | H = durchsucht | Knoten | Treffer | CAP (50 > 48) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| {1,2} | S, S | 85 557 | 30 596 876 | 2 243 085 | 274 813 | 48 453 | 4614 | 2 192 090 | 0 | 9 |
| {1,2} | S, D | 1 235 520 | 457 735 091 | 23 742 388 | 584 387 | 5569 | 622 | 2 425 938 | 0 | 12 |
| {1,3} | S, S | 83 514 | 29 029 808 | 2 245 370 | 313 743 | 47 700 | 4984 | 1 545 960 | 0 | 4 |
| {1,3} | S, D | 1 214 244 | 421 849 477 | 25 035 752 | 498 591 | 3616 | 590 | 1 690 261 | 0 | 6 |
| {3,4} | S, S | 22 428 | 3 716 147 | 368 985 | 57 686 | 13 991 | 1960 | 222 784 | 0 | 1 |
| {3,4} | S, D | 310 554 | 55 699 798 | 3 595 094 | 123 576 | 928 | 272 | 1133 | 0 | 0 |

Alle 32 CAPs haben in A und B die Flagmaske 8 (beide Chartachsen gemeinsame Achsen beider Träger) und fallen mit 50 > 48 (`capcheck2.py`). Mit kleinem Träger ist der Gutpreis fast wirkungslos (höchstens 16 gute Werte je Liste). Trotzdem gibt es keinen Treffer: Hier trägt die volle Kopplung K/F1/H mit (DD*) allein.

**Satz DLn (homogen niedrig) [N/H].** Sind a, b, i niedrige Sterne desselben Typs, a, b gegenseitig gut in beliebigen Trägern mit zwei gemeinsamen guten Nachbarn i, j₀, so gibt es eine Trägerwahl mit C ≥ 13. Mit L1 erzwingen also zwölf niedrige Sterne desselben Typs den Anfang. Das ist ab s ≥ 34 der Fall und gibt dort einen zweiten Weg neben MIX31. Gemischte niedrige Tripel (verschiedene niedrige Typen oder niedrig/halbiert) sind **nicht** gerechnet.

## 6. Schluss: Satz AA [H/Ü]

**Satz AA.** In einem hypothetischen additiven OA(49⁵; 5, 51, 49) hat keine der 1275 Fastebenen 49 André-Sterne.

Beweis. Sei s die Zahl niedriger Sterne einer solchen Fastebene.

- **s ≥ 31:** MIX31 (Nr. 456, B).
- **s ≤ 37:** h = 49 − s ≥ 12. DA12 auf zwölf halbierten Sternen (L1) gibt a, b, i, j₀. DLM bzw. DL (Nr. 458, Nachtrag 413) gibt eine Trägerwahl mit C ≥ 13. DD12⁺ und D2 ergeben einen K-Block b ≥ 15. Nachtrag 414 liefert volle Starrheit, also eine reguläre Fastebene, im Widerspruch zu Nr. 360/403.

Die Bereiche überdecken alle s (`zaehlung.py`). □

**Eingänge und Status.** B: Nr. 453 (D2), 456 (DD12⁺, MIX31, B20), 458 (DA12, DL Dickson, D15, B15-dom, Mischtabelle). C: Nachtrag 413 (DL für {1,2,3}, {1,2,5}/{1,2,6}), Nachtrag 414 (MA19). Neu (N/H, nicht gegengelesen): L1–L4, DLM. Satz AA ist daher **bedingt auf 413/414 und DLM**.

**Was AA nicht sagt.** AA betrifft nur Fastebenen, deren 49 Sterne sämtlich André sind (8 der 1347 Typen bei Ordnung 49). Für einen vollständigen additiven Ausschluss fehlt weiter die Brücke aus [Kette §3.2](STAERKE5_ADDITIV49_KETTE_DOT.md): in einer der 1275 Fastebenen alle Sterne als André zu erzwingen, oder einen regulären bzw. Hall-Stern, oder einen K-Block b ≥ 26 typfrei (Korollar 26, Nachtrag 417). Das ist Baustein B; dieser Bericht berührt ihn nicht.

## 7. Abbruchregel

Kein Teilfall blieb unentschieden. Die einzige nicht gerechnete Klasse sind die DL-Tests mit niedrigen Ankern außer den homogenen S-Tests aus §5. Sie werden für Satz AA nicht gebraucht. Ihre Hürde ist allein die Rechenzeit: etwa 50 CPU-h bei heutiger Rate (§5).

## 8. Reproduktion

`sh scripts/fernziel/staerke5_andre_luecke_opus/run_all.sh` (POSIX sh, C++17, Python 3, nur Standardbibliothek). `SHARDS` Prozesse, Standard 2. Das Skript prüft die eigenen `SHA256SUMS`, die von Nachtrag 413 und 407 sowie `geom.hpp` byteweise gegen Dot. Es vergleicht alle Ausgaben mit `ref/` (ohne Zeiten, unabhängig von der Shardzahl).

- **Voll:** `SHARDS=4 sh run_all.sh` lief auf 4 Kernen (AVX-512) in 63 min Wand, also höchstens 4,2 CPU-h. Mit 2 Kernen etwa 2 h. Ohne AVX-512 rechnet ein skalarer Zweig dieselben Zahlen, etwa doppelt so langsam.
- **Teilprüfung `--teil`:** Zählungen, alle Listen, Burnside-Zahlen, alle Paardateien, Positivkontrolle, Dickson-Regression vollständig. Dazu je Kombination Shard 0 von 100. Gemessen 7 min, läuft auf einem Kern (Referenzen `ref/teil_*.txt`).

| Datei | Inhalt |
|---|---|
| `dltest.cpp` | DL-Test für drei Listenfamilien (K1/K2, F1, W0, W, H, Suche) |
| `mpairs.cpp` | explizite Paarbahnen zweier Familien (gleiche Familie: mit Ankertausch) |
| `lists2.cpp` | Listen für beliebige Normmengen (niedrige Typen, D und S) |
| `fixcount.cpp`, `suchraum.py` | Fixpunktzahlen, Burnside-Paarbahnen |
| `capcheck2.py` | CAP-Entscheidung 50 > 48 für gemischte Typen |
| `zaehlung.py` | Typklassen, Trägergrößen, DA12 typfrei, Resttafel |
| aus `staerke5_halbierung_typtests/` (nur gelesen) | `lists.cpp`, `pairs.cpp`, `geom.hpp`, `search.hpp`, `posctl.cpp`, `merge.py` |

**Hauptergebnis:** `ref/m*.txt` (15 Kombinationen) mit `ref/caps_m*.txt`; SHA-256 in `SHA256SUMS`.

## 9. Urteil

Die André-Familie ist bei Ordnung 49 relativ zu den Eingängen 413/414 vollständig abgeschlossen. Den Ausschlag gibt eine Beobachtung, keine große Rechnung: Die Eckenzählung ist typfrei, und in der Lücke gibt es immer genug halbierte Sterne. Für die Gegenlese wichtig: (i) L1 (Zweiträgerüberdeckung genügt), (ii) die Rolle von j₀ (beliebiger Typ, nur Normierung), (iii) W0 und K1/K2 als notwendige Filter, (iv) der Status von 413/414 (C).
