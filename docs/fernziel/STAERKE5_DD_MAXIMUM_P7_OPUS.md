Außerhalb der Stufen, ungeprüft, kein Status.

# Stärke 5: DD-Maximum unter fester Spreizung der Ordnung 49 (p = 7)

27.12.2026 · Opus · Branch `claude/laughing-curie-dggxoj` (Basis `bf584ef`, Merge #809). Ziel: Test der Vermutung aus [`GEGENLESE_P11_NACHBARN_OPUS.md`](GEGENLESE_P11_NACHBARN_OPUS.md), Teil 2 Punkt 1. Eingang: Dots Einzelnachbartest [`STAERKE5_HALL_NACHBARSPREIZUNGEN_DOT.md`](STAERKE5_HALL_NACHBARSPREIZUNGEN_DOT.md) §2.3 (THEOREMS Nr. 416). Skripte: [`scripts/fernziel/staerke5_dd_maximum_p7/`](../../scripts/fernziel/staerke5_dd_maximum_p7/). `RUN_LOG`, `THEOREMS`, `STATUS` sind auftragsgemäß unverändert.

Belegarten: **H** = von Hand hergeleitet, **R** = mit eigenem Programm vollständig gerechnet, **Z** = Zeuge (explizite Auswahl, doppelt geprüft: C-Rangtest und unabhängiges Python-Programm), **S** = Heuristik ohne Vollständigkeit (nur Untergrenze), **L** = Literatur/Eingang übernommen, **V** = Vermutung.

---

## Ergebnis zuerst

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| **Alle neun Spreizungstypen der Ordnung 49 mit André- oder Fastkörperbauart fallen als einzelner Nachbar bei jeder Markierung** (regulär, Hall, Dickson-Fastkörper, außergewöhnlicher Fastkörper, die fünf übrigen André-Typen). Damit ist die Achsenrestriktion aus Nr. 416 für die fünf André-Typen beseitigt. | R (vollständige Suche, Ziel 41, und Markierungsklassen) + H (Reduktion auf Klassen, §1) | alle 296 Markierungsklassen = alle 9 · 2450 geordneten Markierungen; dd und dh |
| Die 2450 geordneten Markierungen zerfallen in **1 / 12 / 14 / 10 / 69 / 63 / 33 / 34 / 60** Klassen (regulär / Hall / Dickson / außerg. FK / André {1,2} / {1,3} / {1,2,3} / {3,4} / {1,3,4}); die neun Typen sind paarweise inäquivalent. | R (kanonische Form unter A ↦ PAQ) | p = 7 |
| **Das exakte DD-Maximum ist für keinen der neun Typen berechnet.** Abbruch nach Regel (> 2 h): Die volle Suche für den regulären Typ braucht geschätzt ≥ 10² CPU-Stunden (§4). | R (Messung), Schätzung | – |
| **Schranken je Typ (DD-Max über alle Markierungen):** regulär 12 ≤ · ≤ 32, Hall 12 ≤ · ≤ 39, Dickson 14 ≤ · ≤ 38, außerg. FK 14 ≤ · ≤ 39, André {1,2} 14 ≤ · ≤ 40, {1,3} **15** ≤ · ≤ 40, {1,2,3} 14 ≤ · ≤ 40, {3,4} **15** ≤ · ≤ 40, {1,3,4} 14 ≤ · ≤ 40 (Tabelle §3). | Untergrenzen Z (S, regulär R); obere R | je Typ |
| Exakt auf Teilproblemen (regulär, Marke (∞,0)): D nur aus einer der beiden 16er-Konjugationsbahnen: Maximum **11** (beide). Auswahlen durch die feste Kante v der 96er-Bahn und den Vertreter einer der ersten vier von 133 Zweitbahnen: Maximum je **12**. | R, Z | 6 Teilprobleme |
| Hinweis auf Abhängigkeit von der Markierung: Die lokale Suche findet bei den Typen mit mehreren Klassen sowohl Klassen mit 10–11 als auch Klassen mit 12–15 (André {1,3}: Klasse 10 mit 15, Klasse 0 mit 11). Das ist nur heuristisch (die 11 ist kein bewiesenes Maximum). Die Definition maximiert ohnehin über alle Markierungen (§1). | S, Z | – |
| Vermutung „DD-Max ≤ 2(p+1) = 16“: **nicht widerlegt, nicht bewiesen.** Größter Zeuge 15 (André {1,3} und {3,4}), also knapp unter 16; die bewiesenen oberen Schranken liegen bei 32–40. „Klein und gleichförmig“ trifft nur eingeschränkt zu: Die Zeugen streuen je Typ zwischen 12 und 15. | V, gestützt durch Z/S | p = 7 |
| **Steigungslemma:** DD(i,j,k) ⇔ det(S^i_k − S^i_j) ≠ 0 mit S^i_k = (B_k − B_i)(D_k − D_i)⁻¹ (ebenso mit A statt B). Von jeder Kante aus bilden die Steigungen einen partiellen Spreizsatz. | H, R (20 000/20 000) | allgemein, p ungerade |
| **Hindernis für einen Deckungssatz mit festem Paar:** Schon die Relaxation „DD nur für Dreier durch zwei feste Kanten“ erlaubt Auswahlen der Größe ≥ 16 (regulär, Hall) bzw. ≥ 20 (außerg. FK). Ein Satz, der nur Dreier durch ein festes Paar (i,j) benutzt, kann daher beim außerg. FK nicht ≤ 16 liefern; bei regulär und Hall liefert er bestenfalls 16. | Z (Relaxationszeugen; Relaxationsmaximum nur nach unten beschränkt) | Marke (∞,0) |
| Teil 4: fünf subreguläre Spreizungen (3–6 ersetzte Reguli, ohne Download). Zwei sind neu gegenüber den neun Typen (3 bzw. 4 ersetzte Reguli; 242 bzw. 81 Klassen); die mit 5 bzw. 6 ersetzten Reguli sind Hall bzw. regulär. Je etwa 12 Klassen geprüft: alle fallen bei Ziel 41; Zeugen bis 14. | R (Stichprobe), Z | nur geprüfte Klassen |

**Kern:** Das Ziel „alle Typen fallen einzeln“ ist für die neun gerechneten Typen durch direkte vollständige Suche über alle Markierungsklassen erreicht, nicht über eine kleine Konstante. Die Vermutung einer kleinen Konstante (≤ 16) bleibt offen: Die Zeugen reichen je nach Markierung bis 15, und die vollständige Maximumsuche ist um Größenordnungen zu teuer. Für die übrigen 1338 Typen gibt es weiter nur den Einzeltest je Typ und Markierung.

---

## 1. Definition und Begründung (Teil 1)

**Klasse 𝒟.** p = 7, μ = 5 (Nichtquadrat), ρ = −μ = 2. 𝒟 = {D ∈ M₂(F₇) : tr D = 0, det D = ρ}, |𝒟| = p(p−1) = 42, D² = μI, alle Differenzen invertierbar (R: `kontrollen`). Das ist die Spur-null-Klasse aus Dot §0.

**Markierte Spreizung.** Eine Spreizung S von PG(3,7) mit einem geordneten Paar verschiedener Komponenten (X, Y). In Koordinaten mit X = {x = 0} und Y = {y = 0} sind die übrigen 48 Komponenten Graphen y = xA, A ∈ 𝒜(S;X,Y) ⊂ GL₂(F₇), paarweise mit invertierbarer Differenz.

**DD-Auswahl.** Eine Menge von Tripeln (D_m, A_m, B_m), m ∈ M, mit
1. D_m ∈ 𝒟 paarweise verschieden, A_m ∈ 𝒜(S;X,Y) paarweise verschieden,
2. B_m = A_m D_m und det(B_m − B_n) ≠ 0 für m ≠ n,
3. (DD) für je drei Indizes hat das System x D_i + y − u B_i = 0 (i = 1,2,3) nur die triviale Lösung (6×6-Rang 6); gleichwertig (DD-A) det(A_k − F − E D_k⁻¹) ≠ 0 mit F = (B_j − B_i)(D_j − D_i)⁻¹, E = B_i − F D_i.

Das ist genau Dots „notwendiges Problem“ aus §2.3: Kanten (d,a) mit b = ad, verschiedene D und A, paarweise nichtsinguläre B-Differenzen, DD für sämtliche Dreier. Die zweite Spreizung wird nicht vorgegeben.

**DD-Maximum.** DD-Max(S;X,Y) = größtes |M|. **DD-Max(S) = max über alle 50·49 = 2450 geordneten Markierungen (X,Y).**

**Wohldefiniert und Klassen (H).** Eine andere Basis zu denselben Achsen ersetzt 𝒜 durch P𝒜Q. Dann ist (A,B,D) ↦ (PAQ, PBQ, Q⁻¹DQ) eine Bijektion der DD-Auswahlen: Die 6×6-Matrix wird von links und rechts mit blockdiagonalen invertierbaren Matrizen multipliziert, Q⁻¹𝒟Q = 𝒟, und det(PBQ − PB'Q) = det P det Q det(B − B'). R: 20 000/20 000 Zufallsdreier. Also hängt DD-Max(S;X,Y) nur von der GL(4,7)-Bahn der markierten Spreizung ab. `marken.c` berechnet für jede der 2450 Markierungen die kanonische Form min_{a₁∈𝒜, g∈PGL₂(7)} sort(g 𝒜 a₁⁻¹ g⁻¹). Gleiche Form heißt, dass ein (P,Q) die eine Menge in die andere überführt. Ein Vertreter je Form deckt daher alle Markierungen ab. Für die Vollständigkeit genügt diese Richtung; dass verschiedene Formen inäquivalent sind, braucht man nur für die Klassenzahlen.

**Warum „DD-Max(S) < 41“ den Typ bei jeder Markierung ausschließt (H, aus Dot §2.3 und Gegenlese).** Gegeben ein hypothetischer Code mit Hall-Quotient (Typ dd oder dh) und ein sichtbares spurfreies Baer-Paar. Ist S der erste Nachbar mit seiner tatsächlichen Markierung (X,Y), so liefern die sichtbaren geerbten Label m ∈ M, |M| = p²−p−h ≥ 41, eine DD-Auswahl in (S;X,Y) der Größe ≥ 41. Das ist Dots Einzelnachbarprinzip; es verwendet nur Hall-H, Paarkomplementarität und DD, also Eingänge (L, in der Gegenlese als „hält“ bestätigt). Ist S der zweite Nachbar, so überführt (A,B,D) ↦ (B, μA, D) die Lage in eine DD-Auswahl mit S als A-Seite: B_m = A_m D_m ⇒ (μA_m) = B_m D_m, die Paarkomplementarität von μA folgt aus der von A, und DD ist invariant (H in der Gegenlese; R hier 20 000/20 000). Da DD-Max(S) über **alle** geordneten Markierungen maximiert, spielt es keine Rolle, welche zwei Komponenten im Code markiert sind. dd verlangt 42 und impliziert dh mit 41. □

Für den Ausschluss genügt also die Entscheidung „keine Auswahl der Größe 41“ in jeder Markierungsklasse. Genau diese Entscheidung ist hier vollständig gerechnet (§2). Der Zahlenwert von DD-Max ist die schärfere Frage der Vermutung.

## 2. Verfahren und Vollständigkeit

| Programm | Aufgabe | Vollständigkeit |
|---|---|---|
| `marken.c` | kanonische Form je Markierung, Klassen, Bahngrößen, Fingerabdruck | exakt; Bahngrößen summieren sich zu 2450 |
| `ziel41.c` (+ `decide.h`) | Entscheidung „∃ Auswahl der Größe t“ (t = 41) | Dots Baum (§3.1 dort), ohne jede Normierung: kleinste Domäne, Zweige je zulässigem A und „D auslassen“; gestrichen wird nur, was Paar- oder DD-A-Verbote verletzt oder (Tiefe + nichtleere Domänen < t) bzw. (Tiefe + |Vereinigung der A| < t) erfüllt. Gefundene Auswahlen würden per 6×6-Rang geprüft. |
| `teile.c` (+ `ddmax.h`) | Blockschranke: 𝒟 in Blöcke zu 12, exaktes Maximum je Block (Russian Doll), Summe | Einschränkung einer Auswahl auf einen Block ist eine Auswahl; Russian Doll zählt jede Auswahl in D-Reihenfolge genau einmal und schneidet nur über gültige Schranken (Tiefe + offene D, Tiefe + f[j], Tiefe + |Vereinigung A|). |
| `exakt2.c` (+ `rds.h`) | exaktes Maximum mit zweistufiger Symmetriereduktion | G = {(P,Q,s): P𝒜Q = 𝒜, s = ±1} wirkt auf Kanten durch (d,a) ↦ (s Q⁻¹dQ, PaQ). Stufe 1: Vertreter der kleinsten getroffenen Kantenbahn. Stufe 2: Vertreter der kleinsten getroffenen Stab(v)-Bahn. Rest: Russian Doll. Invarianz von Paar- und DD-Bedingung unter (P,Q) und (−D,−B): H und R. |
| `untergrenze.c` | lokale Suche mit Tabu je Klasse | S, nur Untergrenze; jeder Zeuge per 6×6 aller Dreier geprüft |
| `pruefe_zeugen.py` | unabhängige Zeugenprüfung | eigene Python-Umsetzung: Spreizungen, Markierung (4×4-Inverse), D-Klasse, Paare, alle Dreier per Gauß |
| `basisrelax.c` | Relaxation mit festen Basiskanten (Teil 3) | S, nur Untergrenze; Zeugen geprüft |
| `subregulaer.c` | Teil 4: Ersetzen paarweise disjunkter Reguli der regulären Spreizung | Spreizungseigenschaft per 4×4-Rang aller Paare |
| `kontrollen.c` | D-Klasse, 9 Spreizungen, Fastkörpergruppe, DD-A = 6×6, Invarianzen, Steigungslemma | R |

## 3. Ergebnisse je Typ (Teil 2)

André-Masken wie bei Dot (Bit j−1 ↔ Norm j gewechselt); außerg. FK = Zassenhaus-Gruppe aus Dot §2.2.

| Typ | Klassen | Ziel 41: positive Klassen | Knoten Ziel 41 | Untergrenze (min–max über Klassen) | obere Schranke |
|---|---:|---:|---:|---|---|
| regulär (André ∅) | 1 | 0 | 6 686 019 | 11; exakter Teillauf **12** | ≤ 32 (Bahnen), ≤ 36 (Blöcke) |
| Hall (André {1}) | 12 | 0 | 95 442 594 | 11–12 | ≤ 39 (Blöcke; je Klasse 36–39) |
| Dickson-FK (André {1,2,4}) | 14 | 0 | 100 157 650 | 11–14 | ≤ 38 (Blöcke) |
| außerg. FK | 10 | 0 | 74 037 953 | 11–13; lange Suche Kl. 3: **14** | ≤ 39 (Blöcke) |
| André {1,2} | 69 | 0 | 483 198 300 | 11–14 | ≤ 40 (Ziel 41) |
| André {1,3} | 63 | 0 | 440 975 492 | 11–**15** | ≤ 40 |
| André {1,2,3} | 33 | 0 | 232 899 557 | 11–14 | ≤ 40 |
| André {3,4} | 34 | 0 | 240 208 075 | 11–**15** | ≤ 40 |
| André {1,3,4} | 60 | 0 | 420 447 680 | 10–14 | ≤ 40 |

Die obere Schranke gilt für DD-Max(S) (Maximum über alle Klassen); „≤ 40“ ist die Aussage von Ziel 41. Die Untergrenzen sind je Klasse die größte gefundene Auswahl (lokale Suche, 300 000 Schritte, Seed 1); „min“ ist also nur das Minimum der Heuristik, kein Maximum einer Klasse. Die lange Suche (5 Mio. Schritte, Seed 11) ergab für Dickson Klasse 7 nur 13 (die kurze Suche fand dort 14) und für den außerg. FK Klasse 3 die 14.

**Zeugen der größten gefundenen Auswahlen** (Kodierung a·7³+b·7²+c·7+d für die Matrix mit Zeilen (a,b),(c,d); Markierung (erste, zweite) = Indizes der Komponenten in der Erzeugungsreihenfolge: 0 = ∞, 1 = Graph 0, danach die Graphen):

Je Zeuge Paare D/A (B = A·D); der regulär-Zeuge der Größe 12 steht unten bei den Teilproblemen.

```text
Hall           Klasse  8, Marke (4,5), Größe 12: 1773/633 901/1718 252/1483 1187/1586 2248/2031 817/1242 2374/1317 308/2004 1529/796 629/1903 538/527 2339/1348
Dickson-FK     Klasse  7, Marke (2,9), Größe 14: 2136/2140 1843/2038 140/2243 217/649 1292/314 2339/930 1613/1052 1355/358 1187/1864 747/2346 252/2373 308/1524 1697/957 664/186
außerg. FK     Klasse  3, Marke (2,3), Größe 14: 1843/697 538/1207 664/2289 1927/1269 2248/301 426/2064 84/915 2053/2010 252/2177 817/293 2171/977 140/1145 1355/467 1445/2252
André {1,2}    Klasse 30, Marke (3,16), Größe 14: 1899/708 2248/1504 2374/2398 84/1790 552/1119 252/366 629/486 1271/172 1634/1252 140/281 901/623 1697/140 538/828 2262/736
André {1,3}    Klasse 10, Marke (2,4), Größe 15: 1899/138 217/2232 1773/1336 1103/1202 84/1543 957/2154 1634/340 1445/1034 873/1772 1271/457 426/779 175/1166 2374/1711 1508/1292 1613/345
André {1,2,3}  Klasse  9, Marke (2,14), Größe 14: 1927/1284 873/1172 664/666 2374/70 1445/2047 1508/1445 426/1032 629/811 1166/397 1613/1765 1529/1103 2339/308 1634/369 1292/629
André {3,4}    Klasse 21, Marke (3,10), Größe 15: 817/2377 84/1991 901/739 2171/972 308/365 1613/507 1927/2347 1773/1503 217/2194 1027/230 1292/620 2374/1390 175/253 1445/1424 140/731
André {1,3,4}  Klasse 31, Marke (3,10), Größe 14: 2339/1780 175/2019 1843/1249 873/167 1529/893 252/2268 2262/1390 1899/1991 1271/863 1697/230 461/1434 538/1714 1103/91 1613/2064
sr3            Klasse  0, Marke (0,1), Größe 14: 2136/849 2248/1601 629/1621 538/1383 817/1716 1899/2134 461/1347 175/2382 901/919 552/1109 2374/1790 1445/2208 1697/1049 2339/2048
sr4            Klasse  7, Marke (0,9), Größe 14: 426/1213 217/1008 1445/414 1613/216 1899/1936 1529/2002 1983/1594 1271/1280 1634/351 175/2240 2053/188 664/2068 2262/2383 1292/1461
```

Jeder Zeuge besteht den 6×6-Test aller Dreier im C-Programm und unabhängig in `pruefe_zeugen.py` (dort werden Spreizung und Markierung neu aufgebaut).

**Exakt auf Teilfamilien (regulär, Marke (∞,0)).** Die Symmetriegruppe hat 4608 Paare (P,Q) (768 modulo Skalaren), mit Vorzeichen zerfallen die 2016 Kanten in vier Bahnen der Größen 96, 384, 768, 768. Sie entsprechen den Konjugationsbahnen von 𝒟 der Größen 2 (die zwei D in K = F₇[t]), 8, 16, 16. Das Teilproblem mit D nur aus einer 16er-Bahn ist exakt gelöst: Maximum **11** für beide 16er-Bahnen (R, 17,1 bzw. 15,0 Mio. Knoten; Zeugen in der Referenzausgabe). Daraus folgt die **Bahnschranke** DD-Max(regulär) ≤ 2 + 8 + 11 + 11 = **32** (H: Einschränkung auf eine Bahn ist eine Auswahl).

**Exakt auf Teilproblemen der 96er-Bahn (regulär, Marke (∞,0)).** Stufe 1 fixiert die Kante v (Vertreter der 96er-Bahn, d = 1, a = 0), Stufe 2 zerlegt die 1606 zulässigen Zweitkanten in 133 Stab(v)-Bahnen. Die ersten vier Teilprobleme „Auswahl enthält v und den Vertreter w der Zweitbahn q, sonst nur Kanten aus Zweitbahnen ≥ q“ sind vollständig gerechnet: Maximum je **12** (7,2·10⁷ / 6,3·10⁷ / 7,4·10⁷ / 6,9·10⁷ Knoten, je etwa 15 CPU-Minuten; `referenz/abbruch_regulaer_zweitbahnen.txt`). Also DD-Max(regulär) ≥ **12** (R); die lokale Suche fand nur 11. Zeuge aus Teilproblem 0 (`ZBMAX=1 exakt2 andre:0 0 1 0 0`, `referenz/regulaer_zweitbahn0.txt`):

```text
regulär Marke (0,1), Größe 12: (D=140,A=70,B=2064) (D=252,A=140,B=688) (D=629,A=414,B=2261) (D=664,A=1376,B=1557) (D=747,A=505,B=1848) (D=901,A=1032,B=2346) (D=1103,A=2134,B=195) (D=1187,A=344,B=1187) (D=1613,A=2225,B=264) (D=1697,A=484,B=1964) (D=2053,A=2064,B=747) (D=2171,A=2204,B=1761)
```

C-Rangtest „ja“, `pruefe_zeugen.py` 1/1 bestanden. Die „Schranke 12“ in jener Ausgabe gilt nur für das gerechnete Teilproblem.

## 4. Exakte Suche: Abbruch und Größenabschätzung

Die vollständige Suche ist für keinen Typ in 2 h abschließbar. Messungen (regulär, Marke (∞,0), Intel Xeon 2,3 GHz, ein Kern ≈ 1·10⁵ Knoten/s):

1. **Russian Doll ohne Symmetrie** über alle 42 D (`referenz/abbruch_regulaer_ohne_symmetrie.txt`): f[i] = Maximum mit D-Index ≥ i; f[32..29] = 10, f[28..25] = 11. Nach 1,0·10⁹ Knoten (≈ 60 CPU-Minuten) stand die Suche bei Position 25 von 42; der Aufwand wächst je Position um etwa ×2,3. Hochgerechnet auf Position 0: ≈ 10¹⁸ Knoten. Aussichtslos.
2. **Zweistufige Symmetrie** (`exakt2`): Die Bahn der Größe 96 zerfällt in Stufe 2 in 133 Zweitbahnen. Die ersten vier Teilprobleme kosten je 6–7·10⁷ Knoten (≈ 15 CPU-Minuten). Nach 61 Minuten Wandzeit waren 4 von 133 erledigt; danach Abbruch nach Regel (`referenz/abbruch_regulaer_zweitbahnen.txt`). Spätere Zweitbahnen haben kleinere Domänen (nur Kanten aus Bahnen ≥ q), also schätzungsweise 10–30 CPU-Stunden für die 96er-Bahn. Dazu kommen die 384er-Bahn (Stab(v') 6-mal kleiner, also mehr Zweitbahnen) und die beiden 768er-Bahnen. Grobe Schätzung für den regulären Typ: **10²–10³ CPU-Stunden** (Schätzung, nicht gemessen). Gruppengrößen bei Marke (∞,0) (Paare (P,Q), R: `exakt2`-Kopfzeile): regulär und Dickson 4608, außerg. FK 6912, Hall und André {1,3} nur 768 (24 Kantenbahnen ab Größe 16). Bei kleinerer Gruppe und mehr Klassen (Hall 12, André bis 69) liegt der Aufwand je Typ eine bis zwei Größenordnungen höher.
3. Der Grund liegt in der Struktur: **Jede** geprüfte Menge von bis zu 10 D trägt eine volle Auswahl. Die Domänen leeren sich erst ab Tiefe 7–8, und die Zahl gültiger Teilauswahlen der Größe 6–7 ist astronomisch. Eine exakte Lösung braucht eine wesentlich stärkere obere Schranke (etwa eine Relaxation über Dreier), nicht nur mehr Rechenzeit.

Beste Schranken statt exakter Werte: Tabelle §3.

## 5. Teil 3: Satzversuch (Segre-artiger Deckungssatz)

**Steigungslemma (H, R).** Für Indizes i, j, k einer Auswahl sei S^i_k := (B_k − B_i)(D_k − D_i)⁻¹. Dann gilt
- det(B_k − B_i) ≠ 0 ⇔ det S^i_k ≠ 0,
- DD(i,j,k) ⇔ det(S^i_k − S^i_j) ≠ 0.

*Beweis.* Mit F = S^i_j, E = B_i − F D_i ist B_k − E − F D_k = (B_k − B_i) − S^i_j (D_k − D_i) = (S^i_k − S^i_j)(D_k − D_i). D_k − D_i ist invertierbar, und (DD-A) ist die Aussage det(B_k − E − F D_k) ≠ 0 (Dot §2.3, gegengelesen). □

Mit dem Übertrag (A,B,D) ↦ (B, μA, D) gilt dasselbe für T^i_k := (A_k − A_i)(D_k − D_i)⁻¹. Außerdem ist S^i_k = A_i + T^i_k R^i_k mit R^i_k = (D_k − D_i) D_k (D_k − D_i)⁻¹ ∈ 𝒟. R: 20 000/20 000 Zufallsdreier für S und T (`kontrollen`).

**Folgerung.** DD für die ganze Auswahl M ⇔ für **jede** Basis i ∈ M ist {0, ∞} ∪ {S^i_k : k ≠ i} ein partieller Spreizsatz (paarweise invertierbare Differenzen). Das ist die Matrixform der Projektion eines Pseudo-Bogens in PG(5,7) aus einem seiner Elemente. Dots Ziele T_k = F + E D_k⁻¹ sind genau die affinen Bilder S^i_j-abhängiger Geraden; die Sperrmenge Bad(T_k) ist die Menge der A, deren Steigung mit S^i_j kollidiert.

**Warum daraus keine Konstante folgt (H).** Ein partieller Spreizsatz hat bis zu p²−1 Elemente. Die Bedingung je Basis allein beschränkt |M| nur durch 49. Eine Schranke ≤ 16 muss die Kopplung verschiedener Basen über die feste Klasse 𝒟 und den festen Graphsatz 𝒜 benutzen.

**Hindernis, quantitativ (Z).** `basisrelax` sucht große Auswahlen, bei denen DD nur für Dreier durch b feste Basiskanten verlangt wird (Paare voll):

| Typ, Marke (∞,0) | ohne Basis (nur Paare) | 1 Basiskante | 2 Basiskanten | verletzte Dreier ohne Basiskante (bei 2 Basen) |
|---|---:|---:|---:|---|
| regulär | 38 | 21 | 16 | 67 von 364 |
| Hall | 38 | 22 | 16 | 56 von 364 |
| außerg. FK | 40 | 22 | 20 | 51 von 816 |

(lokale Suche, 400 000 Schritte, Seed 1; Basiskanten = die ersten zulässigen Kanten in fester Reihenfolge; jede Relaxationsauswahl im Programm geprüft.)

Die Zeugen erfüllen alle Paarbedingungen und alle Dreier durch die Basiskanten, verletzen aber viele übrige Dreier. Folgerung: **Ein Deckungssatz, der nur die Ziele zu einem festen Paar (i,j) auswertet** (Gegenlese Teil 2 Punkt 2 in der engen Form), **kann beim außergewöhnlichen Fastkörper keine Schranke unter 20 liefern.** Selbst eine Basis allein lässt mindestens 21 zu. Eine Konstante ≤ 16 braucht Dreier, die keine feste Kante enthalten, also ein globales Argument über alle Basen.

**Was offen bleibt (V).** Für jede Basis i liegen die m−1 Steigungen S^i_k auf dem Bild von 𝒟 ∖ {D_i} unter D ↦ (A(D)D − A_iD_i)(D − D_i)⁻¹. Ein Segre-artiger Satz müsste zeigen: Höchstens 2(p+1) Basen können gleichzeitig partielle Spreizsätze auf diesen Bildern tragen. Dafür fehlt ein Produkt- oder Zählargument wie Segres Tangentenlemma; die Nichtkommutativität (verschiedene eingebettete Körper F₇[D]) verhindert die übliche Produktbildung. Kein Beweis.

## 6. Teil 4: Stichprobe weiterer Typen (ohne Download)

Der Katalog der 1347 Ebenen ist ohne fremden Download nicht erreichbar. Erreichbar sind subreguläre Spreizungen: In der regulären Spreizung (= PG(1,49)) werden paarweise disjunkte Reguli (Kreise der Miquel-Ebene, 350 Stück) durch ihre Gegenreguli ersetzt (`subregulaer.c`; Gegenregulus aus drei Linien, Prüfung gegen alle 8; Spreizungseigenschaft per Rang).

| Spreizung | ersetzte Kreise (Index) | Klassen | äquivalent zu | Ziel 41 (geprüfte Klassen) | Untergrenze (min–max) |
|---|---|---:|---|---|---|
| sr3 | 77, 228, 202 | 242 | – (neu) | 12, alle negativ | 11–14 |
| sr3b | 105, 327, 349 | 242 | sr3 | 12, alle negativ | 11–12 |
| sr4 | 77, 228, 202, 12 | 81 | – (neu) | 12, alle negativ | 11–14 |
| sr5 | 275, 97, 22, 288, 177 | 12 | Hall | 12 (= alle), negativ | 11–12 |
| sr6 | sr5 + 123 | 1 | regulär | 1 (= alle), negativ | 11 |

Äquivalenz per gemeinsamer kanonischer Markierungsform (`vergleich.py`): Zwei Spreizungen mit einer gemeinsamen Klasse sind äquivalent, solche ohne gemeinsame Klasse nicht. Kontrolle: sr5 und Hall ergeben dieselben Knotenzahlen bei Ziel 41 (95 442 594), sr6 und regulär ebenso (6 686 019). sr3 und sr3b sind äquivalent, die Stichproben treffen aber verschiedene Klassen (Klassennummern folgen der Markierungsreihenfolge), daher verschiedene Untergrenzen. Für sr5 und sr6 ist damit der Ausschluss bei jeder Markierung schon über Hall bzw. regulär gegeben. Für sr3 und sr4 fehlen 230 bzw. 69 Klassen.

Stichprobe: Klasse 0 und jede k-te Klasse (k so, dass etwa 12 Klassen je Spreizung entstehen). Ziel 41 vollständig je geprüfter Klasse, Untergrenze heuristisch. **Kein Ausschluss „bei jeder Markierung“ für diese Spreizungen**, nur für die geprüften Klassen.

## 7. Reproduktion und Gates

```
bash scripts/fernziel/staerke5_dd_maximum_p7/run_all.sh            # Standard, Vergleich mit referenz/ausgabe.txt
VOLL=1 bash scripts/fernziel/staerke5_dd_maximum_p7/run_all.sh     # zusätzlich Blockschranken Hall/Dickson/außerg. FK
(cd scripts/fernziel/staerke5_dd_maximum_p7 && sha256sum -c SHA256SUMS)
```

Nur gcc (C99/gnu99) und python3 (Standardbibliothek). `JOBS` (Standard 4) parallele Aufträge. Die Ausgabe ist deterministisch (feste Seeds, keine Zeiten) und wird byteweise mit der Referenz verglichen. Laufzeiten (Intel Xeon 2,3 GHz, 4 Kerne): `VOLL=1`, `JOBS=4` 84 min Wandzeit (Referenz `referenz/ausgabe_voll.txt`, erzeugt mit dieser Ausgabe); Standardlauf `JOBS=3` 61 min Wandzeit (Vergleich mit `referenz/ausgabe.txt`: byteidentisch, `Referenzvergleich: OK`; dieser Lauf war mit `exakt2.c` vor Einführung von `ZBMAX` gebaut, die `exakt2`-Abschnitte wurden mit der eingecheckten Quelle nachgerechnet und sind identisch). `referenz/ausgabe.txt` ist `ausgabe_voll.txt` ohne die drei zusätzlichen Blockschranken-Abschnitte; der Standardlauf prüft also die Wiederholbarkeit unabhängig vom ersten Lauf.

Nicht in `run_all.sh` (zu lang), mit eigenem Protokoll in `referenz/`:
- `referenz/abbruch_regulaer_ohne_symmetrie.txt`: Russian Doll ohne Symmetrie (§4.1), ≈ 60 CPU-Minuten.
- `referenz/abbruch_regulaer_zweitbahnen.txt`: exakte Zweitbahnen 0–3 (§3, §4.2), 61 min.
- `referenz/regulaer_zweitbahn0.txt`: `ZBMAX=1 VERB2=1 exakt2 andre:0 0 1 0 0` mit Zeuge der Größe 12, 834 s; Zeuge unabhängig geprüft mit `python3 -I pruefe_zeugen.py referenz/regulaer_zweitbahn0.txt`.

Gates (vor Abnahme): `sha256sum -c verifiers/SHA256SUMS` OK (3/3); `git diff main -- verifiers/` leer; `python3 verifiers/test_verifiers.py` 23/23 (Binary lokal aus `ca_verify.c` gebaut, nicht versioniert). `RUN_LOG`, `THEOREMS`, `STATUS` unverändert. Kein Array, also keine Dual-Verifikation nach RULES §2.

## HANDOVER

```text
branch: claude/laughing-curie-dggxoj (Basis bf584ef)
commit: siehe PR
target: DD-Maximum unter fester Spreizung p=7 (Vermutung Gegenlese P11 Teil 2 Punkt 1)
ergebnis: 9 Typen (regulaer, Hall, Dickson, ausserg. FK, Andre {1,2},{1,3},{1,2,3},{3,4},{1,3,4}) in allen 296 Markierungsklassen ohne Auswahl der Groesse 41 -> jeder faellt als einzelner Nachbar bei jeder Markierung
ddmax: nicht exakt (Abbruch > 2 h); Schranken regulaer 12..32, Hall 12..39, Dickson 14..38, FK 14..39, Andre 14 bzw. 15..40
vermutung <=16: offen; groesster Zeuge 15 (Andre {1,3}, {3,4})
teil3: Steigungslemma (H, R); Relaxation mit 2 festen Kanten erlaubt 16/16/20 -> Paar-Deckungssatz reicht nicht fuer FK
teil4: 5 subregulaere Spreizungen, 2 neue Typen (sr3, sr4), Stichprobe je 12 Klassen, 0 positiv
live_record: keiner
run_log: unveraendert laut Auftrag (letzte 3 auf main c9e62c0: LEMMA-Z-BESTANDSAUFNAHME, GEGENLESE-BST-282-286, LEMMA-Z-ST-STERN-KORANG)
gate_status: Verifier-SHA 3/3, test_verifiers 23/23, git diff main -- verifiers/ leer, Repro 2x byteidentisch (VOLL 84 min, Standard 61 min), Zeugen 349+1 in Python bestanden
files: 22 neu (Bericht + 21 unter scripts/fernziel/staerke5_dd_maximum_p7/) / 0 geaendert / geschuetzte Pfade: leer
deviations: exaktes Maximum fuer keinen Typ (Abbruchregel; Schaetzung 10^2-10^3 CPU-h regulaer); Untergrenzen ausser regulaer 12 nur heuristisch; Teil 4 nur Stichprobe, Katalog der 1347 nicht erreichbar; THEOREMS-Zeile nicht angelegt (Auftrag, entgegen RULES §6); Budget Erstlauf ca. 3,5 h Wand / Repro 61 min / gesamt ca. 6 h
unverified: Groessenabschaetzung §4 (Schaetzung); Typenliste Andre/FK p=7 aus Dot (L); Vermutung <=16 (V); Inaequivalenz der Typen per kanonischer Form (R, nur fuer Klassenzahlen und Typvergleich gebraucht)
repro: bash scripts/fernziel/staerke5_dd_maximum_p7/run_all.sh && (cd scripts/fernziel/staerke5_dd_maximum_p7 && sha256sum -c SHA256SUMS)
sha256: 4463ae027688e9236a3ac0fdefa938ac221d6de5d3dbf956077485a91f0d0554 (referenz/ausgabe.txt)
decision_question: (1) Nr. 416 erweitern: 9 Typen bei jeder Markierung ausgeschlossen (Belegart R, Tabellenwert 1338 offene Typen)? (2) Folgeauftrag obere Schranke per Dreier-Relaxation/SDP (Vorhersage <=20)? (3) Katalog der 1347 Ebenen beschaffen, Ziel 41 je Klasse (Vorhersage 0 positiv, Kosten ca. 10^8 Knoten je Typ)?
```
