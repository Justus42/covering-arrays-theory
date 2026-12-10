# VIERWÜRFEL — lokale Verträglichkeit von Teilpermutations-Arrays

**Ergebnis:** Dots 19-Wort-Menge erfüllt sämtliche Bedingungen (L1)–(L4) für `(q,m)=(4,2)`. Drei der vier verlangten Extremwertprobleme sind vollständig entschieden; beim vierten ist das Minimum exakt, das Maximum bleibt zwischen 48 und 62. Insbesondere gibt es für `m=2` in allen drei Alphabetgrößen Arrays, bei denen *jede* Fläche schwer ist und *jeder* Punkt in sechs schweren Flächen liegt. Für `(6,3)` ist dagegen jeder Punkt in höchstens vier schweren Flächen; ein weiteres Schnittargument schließt 64 Punkte aus. **Keine globale Folgerung für Lemma Z ohne zusätzliche Argumente.**

## 0. Lesestand, Rahmen, Rechenbudget

Repository `Justus42/covering-arrays-theory`, Zweig `main`, festgelegter Commit [`49354cc6225d2f3e09fa86546d0cf7f64cf533b7`](https://github.com/Justus42/covering-arrays-theory/commit/49354cc6225d2f3e09fa86546d0cf7f64cf533b7). Alle vier Dokumente wurden an dieser Revision gelesen:

- [Auftrag](https://github.com/Justus42/covering-arrays-theory/blob/49354cc6225d2f3e09fa86546d0cf7f64cf533b7/docs/fernziel/AUFTRAG_CHATGPT_VIERWUERFEL.md).
- [`claude/R3_TQ_LEMMA_Z_FABLE.md` §§2–3](https://github.com/Justus42/covering-arrays-theory/blob/49354cc6225d2f3e09fa86546d0cf7f64cf533b7/docs/fernziel/claude/R3_TQ_LEMMA_Z_FABLE.md).
- [`R3_TQ_GEGENLESE_LEMMA_Z_CHATGPT.md` §§3–4](https://github.com/Justus42/covering-arrays-theory/blob/49354cc6225d2f3e09fa86546d0cf7f64cf533b7/docs/fernziel/R3_TQ_GEGENLESE_LEMMA_Z_CHATGPT.md).
- [`R3_TQ_DUAL_FASTVOLL_ABNAHME_CLAUDE.md`](https://github.com/Justus42/covering-arrays-theory/blob/49354cc6225d2f3e09fa86546d0cf7f64cf533b7/docs/fernziel/R3_TQ_DUAL_FASTVOLL_ABNAHME_CLAUDE.md), insbesondere die nicht überbrückte Schwelle `δL≈1`.

Ein Durchgang durch die Teilfragen; nur die vier verlangten Parameterpaare, kein `q=7`. Keine Änderung des Repos. Die Rechnungen arbeiten mit Alphabeten, nicht mit Körpern, außer bei den expliziten q=4,5-Konstruktionen. Kein globaler `𝔓_k`-Regelmäßigkeitszwang im 4-Würfel. Die SAT/SMT-Rechnung benutzt Z3 4.13.3.0 über die C-API (`libz3.so.4`), Logik QF_FD, boolesche Kardinalitäten; Python 3.13.5. OR-Tools/PySAT waren nicht installiert, ein Installationsversuch blieb erfolglos. Die erschöpfende OA-Negativkontrolle ist in C++17 implementiert. Die Zeugenprüfung ist vom Solver unabhängig und zählt direkt alle Flächen, Geraden, Gitterzellen und Punktgrade.

**Budget:** Der Auftragsrahmen beträgt höchstens 600 Sekunden Rechenzeit pro `(q,m)`. Für q=6 wurden kürzere einzelne Solverlimits benutzt, zunächst 45 s, danach 12–25 s, siehe jede Rohausgabe. Summe der abgeschlossenen Solver-Wandzeiten für `(6,2)` 62,212 s; konservativ weitere 45 s für einen vom äußeren Tooltimeout unterbrochenen Lauf ohne Ausgabe. Für `(6,3)` 370,404 s für die Hauptmodelle, 88,106 s für die Orbitmodelle, 0,029 s für eine 3D-Schnittkontrolle; konservativ weitere 90 s für zwei unterbrochene Läufe ohne Ausgabe: zusammen höchstens ca. 549 s angesetzte Solverzeit (zuzüglich kleinem Modellbau und Zeugencheck). Mehrere Läufe liefen parallel, weshalb die Summen konservativer als die reine Solver-Wandzeit sind. Die vollständige Enumeration der lateinischen Quadrate wurde einmal gemeinsam für beide q=6-Fälle ausgeführt. Die q=4,5-Konstruktionen wurden unmittelbar geprüft; die zusätzlichen beiden SAT-Gates benötigten 0,145 bzw. 0,474 s. Drei leere Logdateien stammen von der unterbrochenen ersten Parallelgruppe; sie sind beigefügt und zählen nicht als Ergebnisse. `unknown` ist niemals ein UNSAT-Beleg. Die Rechenzeitangaben sind die gemessenen `Z3_eval_smtlib2_string`-Zeiten, nicht hardwareunabhängige CPU-Zertifikate.

## Vorprüfung: Folgerung aus den globalen Bedingungen

**Status: Beweis.** Fixiere alle Koordinaten eines echten globalen Arrays bis auf vier. Jede lokale 2-Fläche ist genau eine globale 2-Fläche; sie ist nichtleer (L1), und weder globale Geradeneinfachheit (L2) noch die einheitliche schwere Größe m (L3) gehen durch diese Einschränkung verloren. Eine lokale leere Gitterzelle hat bereits zwei belegte Geraden in ihrer 2-Fläche; die globale Typ-2-Bedingung verbietet jede weitere belegte Gerade, insbesondere die beiden übrigen lokalen (L4). Die lokale Zahl schwerer Flächen durch einen Punkt muss nicht mit dem globalen k übereinstimmen, und muss nicht einmal im Ausschnitt konstant sein. Kein zusätzlicher Zwang wurde im Hauptmodell eingeführt.

Für das Modell ist folgende Äquivalenz nützlich. Unter (L2) ist (L4) genau die Bedingung, dass jeder Punkt außerhalb S höchstens zwei belegte Koordinatengeraden besitzt. Denn zwei belegte Geraden in verschiedenen Richtungen durch einen leeren Punkt enthalten verschiedene S-Punkte; die gemeinsame 2-Fläche ist schwer und der leere Punkt liegt in ihrem Gitter. Eine dritte belegte Gerade würde daher (L4) verletzen. Umgekehrt sind die beiden Gittergeraden jeder leeren Gitterzelle definitionsgemäß belegt; wenn kein leerer Punkt mehr als zwei belegte Geraden besitzt, ist ihr Typ exakt zwei.

## 1. Positivkontrolle (q=4, 19 Wörter)

**Status: vollständig bestätigt.** Die gegebene Wortliste ist

```
0033 0121 0130 0211 0302 1001 1010 1122 1233 1323 2021 2113 2200 2232 2310 3012 3103 3220 3331
```

Alle 96 Flächen sind nichtleer: 78 Singletons und 18 Zweierflächen, also genau drei schwere je Orientierung. Keine Mehrfachgerade (76 belegte, 180 leere Geraden). Sämtliche 36 leeren Gitterzellen haben Typ 2. Die Typverteilung aller 237 leeren Punkte lautet `(t0,t1,t2,t3,t4)=(45,156,36,0,0)`. Die Zahl schwerer Flächen durch einen S-Punkt hat Verteilung `{0:2, 1:4, 2:8, 3:4, 4:1}`, Mittelwert `36/19`. Damit bestehen L1, L2, L3 (mit m=2) und L4 ohne Vorbehalt. Dot hat tatsächlich einen gültigen Vierwürfel für das lokale Modell geliefert, nicht bloß eine Menge mit vielen Dreibeinen. Die Aussage über globale Fortsetzbarkeit ist damit nicht bewiesen.

## 2. Exakte Suche und analytische Abschlüsse

### 2.1 Äquivalentes SAT-Modell und Zielfunktionen

Für jedes Wort x eine Boolesche Variable `X_x`. Für jede Koordinatengerade eine Boolesche Variable `Y_l`, äquivalent zur Disjunktion ihrer X-Variablen, und Kardinalität höchstens 1. Für jede 2-Fläche F eine Boolesche Variable `H_F`; die Belegungssumme ist exakt m bei `H_F=true`, sonst exakt 1. Das kodiert L1–L3. Für jedes Wort x und jedes Tripel der vier Richtungen gilt `X_x ∨ ¬Y_i(x) ∨ ¬Y_j(x) ∨ ¬Y_k(x)`. Diese vier Klauseln pro Wort kodieren L4 nach der eben bewiesenen Äquivalenz.

Sei `N=|S|`. Für jede Orientierung partitionieren q² Flächen die Menge, daher

`N = q² + (m−1)h`,

wobei h die Zahl schwerer Flächen *jeder* Orientierung ist. Die sechs h-Werte müssen also gleich sein; im SAT-Modell wird pro Orientierung genau h erzwungen. Das fixiert N, keine gesonderte Summenbedingung ist nötig. Die Punkt-Flächen-Inzidenzen liefern exakt

`k̄ = 6mh/N = 6m(N−q²)/[(m−1)N]`.

Sowohl h als auch k̄ wachsen streng mit N. Es genügt also, N zu minimieren bzw. maximieren; die anderen beiden verlangten Maxima ergeben sich daraus. Aus der Flächenbelegung folgt stets `q²≤N≤mq²`, und `N≡q² mod(m−1)`. Bei N=q² gibt es keine schweren Flächen; (L3) und (L4) sind dann leer erfüllt. Der Auftrag fordert ausdrücklich nicht, dass schwere Flächen existieren; daher wird N=q² als zulässiger Kandidat behandelt.

Bei N>q² ist ohne Einschränkung eine schwere Fläche auf Fixwerten 0,0 normierbar, mit den m Worten `00tt` (t=0,…,m−1), wegen Teilpermutationslage. Die anderen Werte der ersten Fixkoordinate werden nur nach Zahl schwerer Flächen in ihren Schnitten sortiert; alle sind symmetrisch vertauschbar. Bei N=q² kann die erste 3D-Schicht unabhängig auf Diagonalwörter normiert werden. Diese Normalisierungen sind im unbeschränkten SAT-Modell zulässig. Explizit markierte Zusatzmodi (`RESTRICT`, `orbit.py`) dienen nur der Zeugensuche; ihre UNSAT-Resultate sind im Allgemeinen keine Unlösbarkeitsnachweise für das Hauptmodell. Alle ausgegebenen Vierwürfelzeugen werden danach ohne solche Annahmen gegen L1–L4 geprüft.

### 2.2 (q,m)=(4,2) und (5,2): exakte Minima und Maxima

**Status: Beweis durch Konstruktion und triviale Endgrenzen.** Für q=4 gibt es eine OA mit 16 Punkten, beispielsweise über F4 mit `(a,b,a+b,a+ωb)`. Für q=5 gibt es eine OA mit 25 Punkten `(a,b,a+b,a+2b)`. Jede Projektion auf zwei Koordinaten ist bijektiv, also erfüllen sie sämtliche Bedingungen. Beide sind direkt im Code geprüft. Für q=4 realisiert der 32-Punkte-Zeuge die obere Grenze `2q²`. Er ist der Kern einer additiven Abbildung von vier zweidimensionalen binären Koordinatengruppen nach F2³: Die vier Koordinatenbilder sind die vier Ebenen mit Normalen `001,010,100,111`. Je zwei Ebenen erzeugen F2³, je drei haben trivialen gemeinsamen Schnitt; jede einzelne Koordinatenabbildung ist injektiv. Daher ist jede Fixwertfläche genau zweifach belegt, jede Gerade höchstens einfach, und ein Nichtnullsyndrom liegt in höchstens zwei der vier Ebenen (L4). Der Code erzeugt und prüft alle 32 Wörter, zusätzlich wurde ein unabhängiger SAT-Zeuge für N=32 gefunden.

Für q=5 ist der 50-Punkte-Zeuge die Vereinigung der zwei affinen OAs

`(a,b,a+b+s,a+2b+3s)`, `a,b∈F5`, `s∈{0,1}`.

Jede Projektion auf zwei Koordinaten enthält je einen Punkt pro OA. Innerhalb einer OA gibt es keine zwei Punkte in Hammingdistanz <3. Zwischen den OAs ist Distanz 1 ausgeschlossen: Die Syndromdifferenz (1,3) liegt auf keiner der vier Koordinatenrichtungen mit Syndromlinien der Steigungen 1,2,0,∞. Jede leere Zelle besitzt höchstens eine belegte Richtung aus jeder OA, folglich Typ ≤2. Beide Grenzen sind exakt erreicht; alle 50 Wörter wurden geprüft.

### 2.3 q=6: exakter Ausschluss der Größe 36

**Status: erschöpfende Rechnung mit vollständigem Code.** Eine Menge mit N=36 und L1 ist eine OA(36;2,4,6). Durch Benutzung der ersten beiden Koordinaten als Zeile/Spalte erhält man aus den letzten beiden Koordinaten zwei lateinische Quadrate, die orthogonal sein müssen. Umgekehrt erzeugt ein orthogonales Paar eine solche OA. Jedes erste lateinische Quadrat lässt sich durch Permutation der Symbole und Zeilen so normieren, dass die erste Zeile und erste Spalte `0,1,…,5` lauten; Orthogonalität bleibt erhalten.

`mols6.cpp` zählt alle reduzierten Quadrate durch rekursive Zellenbelegung mit exakten Zeilen- und Spaltenbitmasken. Für jedes Quadrat werden alle Transversalen aufgezählt (je eine Zelle pro Zeile, Spalte und Symbol). Ein orthogonales zweites Quadrat ist genau eine Partition in sechs Transversalen, indem dessen sechs Symbole als Klassen dienen. Die exakte Cover-Rekursion verzweigt über alle noch disjunkten Transversalen einer unbedeckten Zelle; die Wahl einer Zelle mit wenigsten Kandidaten ändert den Suchraum nicht. Eine Zelle ohne Kandidaten beendet nur den betreffenden Zweig. Das Programm hat alle **9.408** reduzierten Quadrate und insgesamt 64.512 Transversalen gefunden, davon 7.308 Quadrate mit wenigstens einer Transversale; kein einziges mit einer orthogonalen Mate. Das ist eine eigene vollständige Negativkontrolle, keine Berufung allein auf einen bekannten Nicht­existenzsatz. Die Zählung betrifft nur N=36 und keinen weiteren q=6-Wert.

### 2.4 (q,m)=(6,2): beide Extreme exakt

**Status: Beweis (Grenzen und geprüfte SAT-Zeugen).** N=36 ist nach 2.3 unmöglich, ein gültiger Zeuge mit N=37 ist gefunden. Die obere Grenze `N≤2q²=72` wird ebenfalls erreicht. Für N=37 existieren sogar zwei ausgegebene Zeugen; der 72er-Zeuge stammt aus einer Zeugensuche auf zwei ternären OA-Nebenklassen (je Koordinate mod 3), besteht aber die unabhängige volle L1–L4-Prüfung. Das genügt für Exaktheit der Extremwerte, unabhängig von den Zeitüberschreitungen der unbeschränkten Solverläufe. Bei N=72 sind alle 216 Flächen schwer, jeder Punkt hat sechs schwere Flächen. Die Wortlisten stehen in §2.7 und vollständig im Rohprotokoll.

### 2.5 (q,m)=(6,3): lokaler Gradzwang und Ausschluss von N=38 und N≥64

**Status: Beweis.** Für einen S-Punkt p bilde einen einfachen Graphen `G_p` auf den vier freien Koordinatenrichtungen; eine Kante ij steht für eine schwere Fläche durch p mit freien Richtungen i,j. Für eine Richtung i liefert jede solche Kante ij genau m−1 verschiedene andere i-Werte aus den weiteren Punkten der Teilpermutation. Diese Wertmengen müssen für verschiedene j disjunkt sein: Bei einem gemeinsamen Wert wäre der leere Punkt auf der i-Geraden durch p mit diesem Wert gleichzeitig in Richtung i (durch p), j und j′ belegt. Das verletzt L4; leer ist er wegen L2. Somit

`deg_i(G_p)(m−1)≤q−1`.

Für q=6,m=3 folgt `deg_i≤2`, also `k(p)=|E(G_p)|≤4`. Der Graph mit vier Kanten ist ein 4-Zyklus. Mit der Inzidenzgleichung aus 2.1:

`Σ_p k(p)=9(N−36)≤4N`, daher `N≤324/5=64,8`. Da N gerade ist, zunächst `N≤64`.

**N=38 ausgeschlossen:** Dann existiert je Fixkoordinatenpaar genau eine schwere Fläche. Fixiere eine Koordinate i. Für jedes andere j muss die Position des einen schweren Paares (i,j) in i dieselbe sein: Die Häufigkeit eines i-Wertes ist q bzw. q+2, ermittelt durch Summieren seiner q Paarbelegungen in (i,j), und genau ein Wert hat Häufigkeit q+2. Nenne diese vier ausgezeichneten Werte zusammen z. Alle sechs schweren Flächen sind damit genau die Koordinatenebenen durch z. Ist z in S, so hat es Grad 3 in jeder Richtung, verboten. Liegt ein S-Punkt auf einer Koordinatengeraden durch z, so liegt er in den drei schweren Ebenen mit dieser freien Richtung, ebenfalls verboten. Deshalb sind die drei schweren Flächen in der 3D-Schicht `x_i=z_i` (die drei Fixpaare mit i) auf S paarweise disjunkt: Ihre Schnittgeraden gehen durch z und tragen keinen Punkt. Sie enthalten zusammen 9 Punkte, aber die ganze Schicht hat nur q+2=8 Punkte. Widerspruch. Zusammen mit 2.3 und der Kongruenz N gerade folgt N≥40.

**N=64 ausgeschlossen:** Sei `N_{i,a}` die Zahl der Punkte in einer 3D-Schicht `x_i=a`. Jede der drei Orientierungen in ihr hat genau `h_{i,a}=(N_{i,a}−6)/2` schwere Flächen. Die lokale schwere Punktgradzahl `k_i(p)` zählt die Kanten von `G_p`, die nicht an i hängen. Für einen 4-Zyklus ist `k_i=2`; nur ein Dreieck auf den drei anderen Richtungen kann `k_i=3` ergeben, und dann ist die vierte Richtung i isoliert. Sonst `k_i≤2`. Bezeichne mit `T_{i,a}` die Zahl solcher Dreieckspunkte in der Schicht. Durch Zählen der Inzidenzen innerhalb der Schicht:

`5 h_{i,a}−12 = 9 h_{i,a}−2(6+2 h_{i,a}) = Σ_{p in Schicht}(k_i(p)−2) ≤ T_{i,a}`.

Da jeder Dreieckspunkt genau eine isolierte Richtung besitzt und globalen Grad 3 hat, folgt

`Σ_{i,a} max(5h_{i,a}−12,0) ≤ Σ_{i,a} T_{i,a} ≤ Σ_p(4−k(p)) = 324−5N`.

Für jedes feste i gilt `Σ_a h_{i,a}=(N−36)/2`. Für ganzzahlige h≥0 gilt `max(5h−12,0)≥3(h−2)`. Bei N=64 ist die Summe je i mindestens `3(14−12)=6`, also über vier Richtungen mindestens 24. Die rechte Seite beträgt aber 4. Widerspruch. Damit N≤62.

**Notwendige Normalform bei N=62 (für die letzte SAT-Suche):** Die rechte Seite ist 14; jede Richtung trägt mindestens 3 zur linken Seite bei. Wenn für eine Richtung ein h-Wert ≤1 wäre, müssten bei Summe 13 mindestens zwei Einheiten über 2 ausgeglichen werden, und ihr Beitrag wäre mindestens 6; mit den anderen drei Richtungen wären es ≥15. Also alle sechs h-Werte ≥2, genau einer 3. Die ausgezeichneten Werte lassen sich unabhängig als Symbol 0 bezeichnen; der Modus `h13` ist damit eine notwendige Normalisierung für N=62. Der Modus `h13light` fixiert zusätzlich die Paare (0,0) als leicht und einige schwere Paare und ist lediglich ein Zeugenversuch. Ein kleiner separater 3D-SAT-Test zeigt, dass eine 12-Punkte-Schicht mit drei schweren Schichten je Orientierung und genau drei Dreieckspunkten lokal möglich ist; er hebt die 4D-Hürde nicht auf.

### 2.6 (q,m)=(6,3): SAT-Befund, exaktes Minimum, offenes Maximum

**Status: Minimum exakt, Maximum nicht entschieden.** Der SAT-Zeuge mit N=40 besteht sämtliche Bedingungen; damit ist das Minimum nach §2.5 exakt 40. Zur Zeugensuche für h=2 wurden die Schwerflächenmatrizen auf einfache Muster fixiert: pro Koordinate entweder zwei ausgezeichnete Werte oder ein Wert mit doppelter schwerer Inzidenz; bei zwei ausgezeichneten Werten ist die schwere Paarmatrix eine 2×2-Permutation. Die sechs ausprobierten normalisierten Fälle sind im Code dokumentiert; `h2_3` liefert den Zeugen. Es ist nicht erforderlich, eine vollständige Klassifikation der Muster zu beanspruchen, denn der Untergrenzenbeweis ist unabhängig.

Ein unbeschränkter SAT-Lauf liefert N=48, mit sechs schweren Flächen je Orientierung und Punktgradverteilung `{1:6,2:26,3:14,4:2}`. Für N=50,52,54,56,58,60 und 62 konnte im verbleibenden Budget weder ein größerer gültiger Zeuge noch ein vollständiger allgemeiner UNSAT-Beweis gefunden werden. Einzelne restriktive Modelle sind UNSAT, mehrere unbeschränkte oder notwendige normalisierte Modelle laufen ins Timeout. Das lässt die betreffende Größe im Hauptmodell offen. Zusätzliche symmetrische Orbitmodelle reduzieren simultane zyklische Alphabetverschiebungen, sind aber ausschließlich Zeugensuche; auch sie wurden innerhalb des Budgets beendet. **Kein Maximum 48 behauptet.** Zusammen mit §2.5 ist `48≤N_max≤62`, entsprechend `6≤h_max≤13`, und `9/4≤k̄_max≤117/31` (letzteres ≈3,77419). Der tatsächlich erreichte maximale Einzelpunktgrad 4 im 48er-Zeugen zeigt, dass die lokale Punktgradschranke 4 scharf ist, auch wenn der mittlere Maximalgrad offen bleibt.

### 2.7 Ergebnistabelle und Zeugen

| q | m | kleinstes N | größtes N | größtes h je Orientierung | größtes mittleres k̄ | größter Einzelpunktgrad | Status |
|---:|---:|---:|---:|---:|---:|---:|---|
|4|2|16|32|16|6|6|exakt|
|5|2|25|50|25|6|6|exakt|
|6|2|37|72|36|6|6|exakt|
|6|3|40|[48,62]|[6,13]|[9/4,117/31]|4|Minimum und Einzelgrad exakt; übrige Maxima offen|

Jedes Intervall ist eine Schranke für das jeweilige Maximum, nicht die Behauptung, dass jeder Zwischenwert erreichbar ist. Der Wert N=36 ist durch die exhaustive MOLS-Prüfung ausgeschlossen, N=38 bei m=3 durch den Handbeweis. Die Wortlisten der Extrem- bzw. besten bekannten Zeugen sind nachfolgend aus den unveränderten Ausgaben extrahiert; die Ausgaben selbst folgen im Anhang.

**q=4, m=2, N=16 (Minimum)**

```text
0000 0112 0223 0331 1011 1103 1232 1320 2022 2130 2201 2313 3033 3121 3210 3302
```

**q=4, m=2, N=32 (Maximum)**

```text
0000 0031 0110 0121 0212 0223 0302 0333 1011 1020 1101 1130 1203 1232 1313 1322 2012 2023 2102 2133 2200 2231 2310 2321 3003 3032 3113 3122 3211 3220 3301 3330
```

**q=5, m=2, N=25 (Minimum)**

```text
0000 0112 0224 0331 0443 1011 1123 1230 1342 1404 2022 2134 2241 2303 2410 3033 3140 3202 3314 3421 4044 4101 4213 4320 4432
```

**q=5, m=2, N=50 (Maximum)**

```text
0000 0013 0112 0120 0224 0232 0331 0344 0401 0443 1011 1024 1123 1131 1230 1243 1300 1342 1404 1412 2022 2030 2134 2142 2204 2241 2303 2311 2410 2423 3033 3041 3103 3140 3202 3210 3314 3322 3421 3434 4002 4044 4101 4114 4213 4221 4320 4333 4432 4440
```

**q=6, m=2, N=37 (Minimum)**

```text
0012 0051 0143 0204 0320 0405 0530 1000 1111 1222 1333 1444 1555 2025 2100 2213 2354 2432 2541 3003 3135 3250 3342 3421 3514 4034 4152 4245 4301 4410 4523 5040 5124 5231 5315 5453 5502
```

**q=6, m=2, N=72 (Maximum)**

```text
0003 0010 0145 0152 0224 0251 0333 0340 0415 0422 0501 0534 1021 1044 1103 1120 1215 1242 1311 1354 1430 1453 1505 1532 2002 2035 2114 2141 2213 2250 2325 2352 2404 2431 2523 2540 3030 3043 3112 3125 3204 3231 3300 3313 3442 3455 3521 3554 4014 4051 4133 4150 4202 4235 4324 4341 4400 4423 4512 4545 5022 5055 5101 5134 5220 5243 5305 5332 5411 5444 5510 5553
```

**q=6, m=3, N=40 (Minimum)**

```text
0012 0030 0054 0120 0205 0343 0401 0500 1021 1103 1131 1145 1211 1310 1452 1514 2001 2110 2222 2355 2444 2533 3013 3102 3240 3324 3435 3551 4041 4104 4253 4332 4410 4525 5015 5150 5234 5301 5423 5542
```

**q=6, m=3, N=48 (bester gefundener Zeuge, kein Maximumbeweis)**

```text
0000 0011 0022 0103 0255 0334 0404 0544 1024 1110 1133 1155 1200 1321 1420 1542 2052 2141 2213 2221 2234 2300 2451 2555 3054 3132 3202 3315 3412 3513 3521 3540 4013 4025 4050 4134 4205 4342 4435 4531 5014 5030 5042 5123 5245 5353 5443 5501
```

## 3. Deutung (zwei Sätze)

Die Vierwürfelbedingungen erlauben für m=2 bei q=4,5,6 sogar maximal dichte schwere Struktur (sechs schwere Flächen durch jeden Punkt), während für q=6,m=3 die lokale Disjunktheit der Gitterzellen den Punktgrad auf vier und den Gesamtumfang auf höchstens 62 zwingt. Die Existenz des gültigen 40er- und 48er-Zeugen für m=3 und die m=2-Maximalzeugen widerlegen einen pauschalen lokalen Unmöglichkeitshebel, nicht aber eine stärkere Hürde für asymptotische m≈q/k oder die gleichzeitige Fortsetzbarkeit in allen überlappenden Vierwürfeln eines globalen `𝔓_k`-Arrays.

## Abschluss / Abbruchregel

Alle Teilfragen bearbeitet, drei Parameterfälle vollständig gelöst, letzter Fall mit bewiesenem Minimum und ehrlichem Intervall für das Maximum. Kein q=7 und keine Fortsetzung nach den beschriebenen lokalen Suchen. Es wurde keine neue Zusatzbedingung als Teil des Auftragsmodells ausgegeben. Kein neues allgemeines Lemma-Z-Ergebnis. Die verbleibende rechnerische Lücke ist exakt das Maximum für `(6,3)`; sie wird nicht durch Timeout oder restriktives UNSAT geschlossen. Die erste Parallelgruppe wurde vom äußeren Tooltimeout unterbrochen; die drei leeren Dateien werden als solche dokumentiert. Die zwei kurzen q=4,5-SAT-Gates und der Z3-Smoke-Test waren Konsolenausgaben ohne Dateiumleitung, ihre wörtlichen Konsolentexte stehen in den `console_*_raw.txt`-Dateien (keine neu erzeugten Solverwerte). Alle anderen nichtleeren Logdateien sind direkt umgeleitete und unveränderte Ausgaben. Die frühen Codeversionen v2–v5 wurden jeweils vor Änderung gesichert, v1 aus v2 durch Rücknahme der dokumentierten Ergänzungen rekonstruiert; deshalb ist v1 als Rekonstruktion des ursprünglichen Codes und nicht als unveränderter damals gespeicherter Dateihash gekennzeichnet. Die reproduzierbaren Hauptmodelle, alle Zeugenprüfungen und alle tatsächlichen Resultate sind enthalten.

## Anhang A — Reproduktion und Zuordnung der Läufe

Python benötigt nur die Standardbibliothek und `libz3.so.4`. C++: `g++ -O3 -std=c++17 mols6.cpp -o mols6 && ./mols6 > mols6_raw.txt 2>&1`. Ausführen im Begleitordner. Die Skripte wurden iterativ für dasselbe Modell um optional eingeschränkte Zeugensuchen ergänzt; Versionsdateien dokumentieren diese Änderungen. Beispielbefehle (Timeout in ms):

```bash
python -u check_v1.py control
python -u check_v1.py 4 2 32 5000
python -u check_v1.py 5 2 25 5000
python -u extra.py
RESTRICT=near0 python -u check_v3.py 6 2 37 20000
RESTRICT=ternary2 python -u check_v2.py 6 2 72 12000
RESTRICT=h2_3 python -u check_v4.py 6 3 40 16000
python -u check_v2.py 6 3 48 18000
RESTRICT=h13 python -u check_v4.py 6 3 62 25000
python -u orbit.py 60 1 22000
```

Zuordnung aller Logdateien: v1: `control_raw`, `console_oa_sat_raw`, `q5max_raw`, `q6m2max_raw`, `q6m2min_raw`, `q6m3max_raw`, `q6m3min_raw`, `q6m2_N37`, `q6m2_N72`, `q6m3_N38`, `q6m3_N64`. v2: `q6m2_ternary54`, `q6m2_oa546`, `q6m3_oa548`, `q6m3_N48`, `q6m2_ternary72`, `q6m2_ternary68`, `q6m2_oa538`, `q6m3_N60`. v3: `q6m3_ternary64`, `q6m3_ternary3_64`, `q6m2_near2_37`, `q6m3_near2_38`, `q6m2_near0_37`, `q6m2_near1_37`, `q6m3_ternary3_62`, `q6m3_ternary3_60`, `q6m3_ternary3_40`. v4: `q6m3_h2_0` bis `q6m3_h2_5`, `q6m3_h13_62`, `q6m3_h12_60`, `q6m3_N58`, `q6m3_N56`. v5: `q6m3_sym1_60`, `q6m3_sym2_60`, `q6m3_sym3_60`, `q6m3_sym3_58`, `q6m3_N52`, `orbit*.txt` (Orbitcode importiert nur den unveränderten Zeugenprüfer). Endstand `check.py`: `q6m3_N50`, `q6m3_N54`, `q6m3_h13light62`. `slice_raw` von `slice_check.py`, `mols6_raw` von `mols6.cpp`, `q5_construct_raw` von `extra.py`, `console_smoke_raw` von `test_z3.py`.

Die Anfangsproben `q5max_raw` (N65) und `q6m2max_raw` (N96) wurden vor Verwendung der einfachen Flächenobergrenze durchgeführt; sie sind trivial UNSAT, weil h>q², keine neue mathematische Schranke. Die leeren Dateien `q6m2min_raw`, `q6m3max_raw`, `q6m3min_raw` gehören zu den initialen Kandidaten N36 (m2) bzw. N80 und N38 (m3), jeweils 45000 ms Timeout, deren Toolaufruf unterbrochen wurde. Bei allen anderen Solverprotokollen stehen q,m,N, das gewählte Timeout und ab v2 die optionale Beschränkung in der Ausgabe. SAT-Modelle sind mit dem angegebenen Seed konstruiert, zeitabhängige Ergebnisse können hardwarebedingt variieren. Die expliziten Zeugen und die analytischen Grenzen bleiben davon unberührt.

## Anhang B — SHA-256-Prüfsummen

```text
1ba2a3fda48a44c11c070a051e28416e267ebbf416e1c05af3c381fee02e66e6  check.py
7d4abca9225e24eeffc729833170371764d90a549ef6e18ddf7008483625eced  check_v1.py
460f21fc01487fb4766c8111c30e17427815a4d63419c47861f6baa844be3b7a  check_v2.py
b5dc5f6a0a3f91ea19bf467b3f890804b60633ba29254e35827015858d6853ae  check_v3.py
3c3de7754eabff3b7054267786b733f2657d724d20faf684815bfa879d4afee9  check_v4.py
83c4f44edb82e0dfe1c8fff69ea8962e0428ddc11b88dba547fecf05724c540e  check_v5.py
0afe915f856fc126110ebd418258c9848d9d47c6e7752906381ab0525f9be68e  extra.py
42ddb1e5e3c80a8367f533caeed5749b1825f960104fa9a81293b64fa5137079  mols6.cpp
9371496a908c9f2fea9cc8ff20178c770659fd96522e9b226e28c259dd7ad6c9  orbit.py
386064d74a8b79595a4f19beceaa76cb531a713fabd34676fc63f77f49525e3e  slice_check.py
1f22e1a5fe2b79e89a33ff36f5ece53e41cd69c779655f0332eb2a7f5078c779  test_z3.py
96181c9e70c56c3a9c669af4094a2a33fb897b1104c779b8b7bd1c66ba3c4f53  console_oa_sat_raw.txt
6d88a0f064d3978d1f0c926a9fd20c14a9cac706b02aa6b8af46a8ed41276a30  console_smoke_raw.txt
57156fc0206083bfab1ea7d3dfe77a7562395872daac8ef9bb0f41f897f6f120  control_raw.txt
585e0c24567f50155ee326a4260e75a8d7c8afd32cdd96b55ad577e44e153e8e  mols6_raw.txt
823e19d56114ca6c491a5b06ba9ea20b5a9171982729794c76e726d368f229e7  orbit54_2.txt
37f2868910fdc131d925cfe7bbc6359bbac812e6d8e84f4d50099cf6470c1725  orbit56_3.txt
6646b3d523338eceb5417925a8433ced07f2538c0fea6053e1738221fa66d449  orbit60_1.txt
b109a59da9c7ffab984db50eee234fa778ca0ad58eac8c28b107c0e965e54e87  orbit60_2.txt
8bccaa6101dabbf20e24bb87c9babef47b72dc64a722ccbd35be8515a4af5b70  q5_construct_raw.txt
f3ef970c82b1fd0d6bb82299c42c1bb47100663ce83aaa914b911dbe256e66ce  q5max_raw.txt
b15d7dd540b02b070245c73a3b61f0b370af206a31badbb51695839ae3af0494  q6m2_N37.txt
e046cb00425d8e30cecdff792e4ddb1c236301575bd2ec2f18e7c3b5d924af46  q6m2_N72.txt
fcdbc4c9d040c800f9323a5e33b4bd67b63ec3bcdb025c4758a338889d651579  q6m2_near0_37.txt
7c0358c23147f1d62e6161319ffac92bdf6c29786f01c54f840e80c7dd65839f  q6m2_near1_37.txt
1f3b47d95d6660c33ff3ef88005bc7ca201b37393cb59a8f19e307ae4f07fc7b  q6m2_near2_37.txt
3a1c49d7401e52b9db95c5c8b968ac147da0aae9a23e151dab0f2f5d98c7d049  q6m2_oa538.txt
b3787f003c942762a3506b2bb4422755b42c7e39af81fbee58bb1c7632cc47d7  q6m2_oa546.txt
fb3b7d0f01a226902860da7f050146209290f91fcf7c41c682114cc8d24ef3fe  q6m2_ternary54.txt
e7c7e08351711d88552867e528d8db731783718f6964c40950108f7b656c8597  q6m2_ternary68.txt
27c397dd4eca330fdb5bb126cc1ca3331de8ffa882c773ddc4f4669cf19a8d55  q6m2_ternary72.txt
41cc9c7d1cb8491783baae1c1873911acfcbfbd4afaad23b2708ebaa49971cf3  q6m2max_raw.txt
e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855  q6m2min_raw.txt
00a91d7401a6c5887cc9decff8119842afd58f9a3b689fe19d23ba447c182e46  q6m3_N38.txt
243daab849d351c31100855a3c9645c65ae0578f82822eb2a2b31ea2df0b80cc  q6m3_N48.txt
6df9120ea949f42fc13aa413d7587800da488e67370b4949351f8caa6510e9ee  q6m3_N50.txt
9e6b2e2e31659cf8fce766dc3be784a48f70b5688d940be65c60af5961b630b3  q6m3_N52.txt
9d53e4c6b35d4a0c1e847afb1d158067ad98fd3a6ccdeb0f462f72a0a533e7a9  q6m3_N54.txt
b7bd042f958161947208960e465d4fa22f591eb5ce65c741301d1b310da72190  q6m3_N56.txt
057d5d5f89330196ca8f3568bd5ff5d812658987d91b619afb1df0691ea142e1  q6m3_N58.txt
ffb6a754f5f84105a720ce9369568ed197d6a3c8e7ad5917e3064f817385e418  q6m3_N60.txt
6e27240a1e35212c570557c3350bd34b3520065dc65b6f8b8e5bfb07f221bc22  q6m3_N64.txt
a15280601f7a474ce6cd2f18d0f324b12b78b75b67ed52adf4a0523186eef68d  q6m3_h12_60.txt
0ef93ec78333e2c534119d7de446cf699ac2678a75080e5750d2dea29e6f7bfb  q6m3_h13_62.txt
7440ed95c439ab7b75cbc24271cf435c6284f521617d3bf3e0394022763a1ae7  q6m3_h13light62.txt
917b32700d6f54e9b0b981335d975f219377ae4f1bf6aa538bf137c2f7879920  q6m3_h2_0.txt
3b55297cdc167e42d985ee05d18d4ee1c8f149f0a6f998f729f4b59e225ec703  q6m3_h2_1.txt
296def77a5bdbe27b1fa1fb33352203791a47189779d38867fc5de9fd41fc554  q6m3_h2_2.txt
1cd9811d9b2e3f7eaf915c2d74f0243f5401474c7213d199dccabeee81e6a6c5  q6m3_h2_3.txt
f6dad45c73ec19d3daddb25889630227f9de7b60a22f9f9e9f409ac882618162  q6m3_h2_4.txt
c7d25bc2fe874b97a01abf2f0940357e84df6407b3a6d5284f17b8c4f08276cd  q6m3_h2_5.txt
8a8a29265f711f1b4ab60d23c365731232c3297d4052e7c60b918942206e1b29  q6m3_near2_38.txt
6080a38de599147b3e6cf7e94e65500d0318d1cddb256650c9af9ce9a2c3b5f4  q6m3_oa548.txt
e36ca16762971b422e7e494f1b69ed7ed54de57da7a3f1d57442f93602388e39  q6m3_sym1_60.txt
051e06c6a157e91a4961064dcc2f9bd14312a4ab89b040519ef36c2101e04414  q6m3_sym2_60.txt
fdfd8885ff84d2aed1f6d1dccc274cc9edab17ae35a0e3bd2fec2c5ffe73bbdc  q6m3_sym3_58.txt
f2cf8c8319a62b1fb2a2b8c075aa560f7e5e294ef3b1fe3eeaca2cb86dfc3951  q6m3_sym3_60.txt
4f9f179ef3bca5afeccfa65b8b506247666c539d3e2b4421ca861f3558597069  q6m3_ternary3_40.txt
cd6c221dd0ac0640001b32c19fdbafbba72b1a5ff8e7aec162c055b635d19941  q6m3_ternary3_60.txt
b73e292b941db1e00ae3351b7dffff002ec3f7b480a78a743d8601d9e04cfd3b  q6m3_ternary3_62.txt
8bf36e1fde4619d81f17559b3ee850f92d97f6d1aea3d71ca7f52a67ca04e764  q6m3_ternary3_64.txt
f073a8ddb33f4735b1025e2ef72fb6bb82f4a0de5cb266c4bfe96ccb897ffe9e  q6m3_ternary64.txt
e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855  q6m3max_raw.txt
e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855  q6m3min_raw.txt
7671a0eefc604b95969bb0a56b32021ab6bea6a2407ee8cfb235129dcae8015e  slice_raw.txt
```

## Anhang C — vollständiger Code (alle verwendeten Versionen)

### `check.py`

```python
import os
import itertools as it, collections as co, ctypes as C, re, sys, time, concurrent.futures as cf
from fractions import Fraction
from math import floor

def words(q): return list(it.product(range(q),repeat=4))
PAIRS=list(it.combinations(range(4),2))

def check(S,q,m=None):
 S=set(S); W=words(q); planes={}; lines={}
 for ij in PAIRS:
  for ab in it.product(range(q),repeat=2): planes[ij,ab]=[x for x in S if tuple(x[i] for i in ij)==ab]
 for i in range(4):
  for a in it.product(range(q),repeat=3): lines[i,a]=[x for x in S if x[:i]+x[i+1:]==a]
 hist=co.Counter(map(len,planes.values())); lh=co.Counter(map(len,lines.values()))
 bad=[]; types=co.Counter(); celltypes=co.Counter(); nheavy=co.Counter()
 for x in W:
  if x not in S: types[sum(bool(lines[i,x[:i]+x[i+1:]]) for i in range(4))]+=1
 for (ij,ab),P in planes.items():
  if len(P)<2:continue
  nheavy[ij]+=1
  free=[i for i in range(4) if i not in ij]
  for a,b in it.product(*[sorted({x[i] for x in P}) for i in free]):
   x=list(P[0]);x[free[0]]=a;x[free[1]]=b;x=tuple(x)
   if x in S:continue
   dirs=[i for i in range(4) if lines[i,x[:i]+x[i+1:]]]; celltypes[len(dirs)]+=1
   if len(dirs)!=2:bad.append((''.join(map(str,x)),ij,ab,dirs))
 degree=co.Counter(sum(len(planes[ij,tuple(x[i] for i in ij)])>1 for ij in PAIRS) for x in S)
 print('CHECK',q,m,'N',len(S),'face_hist',sorted(hist.items()),'line_hist',sorted(lh.items()),'empty_types',sorted(types.items()),'celltypes',sorted(celltypes.items()),'heavy_by_fixed_pair',[nheavy[ij] for ij in PAIRS],'point_degrees',sorted(degree.items()),flush=True)
 print('L1',not hist[0],'L2',max(lh)<=1,'L3',all(k in (1,m) for k in hist if k>=1) if m else len([k for k in hist if k>=2])<=1,'L4',not bad,'bad_cells',bad,flush=True)
 if m is not None:assert not hist[0] and max(lh)<=1 and all(k in (1,m) for k in hist) and not bad
 return len(S),degree

def show(S,q,m):
 check(S,q,m);print('WORDS',' '.join(''.join(map(str,x)) for x in sorted(S)),flush=True)

def oa(q):
 if q==4:
  mul2=[0,2,3,1];return [(a,b,a^b,a^mul2[b]) for a,b in it.product(range(q),repeat=2)]
 return [(a,b,(a+b)%q,(a+2*b)%q) for a,b in it.product(range(q),repeat=2)]

def max4():
 # Four 2-dimensional syndrome subspaces with normals 001,010,100,111.
 U=[[x for x in range(8) if (x&n).bit_count()%2==0] for n in (1,2,4,7)]
 return [x for x in words(4) if U[0][x[0]]^U[1][x[1]]^U[2][x[2]]^U[3][x[3]]==0]

def smt(q,m,N,ms):
 W=words(q); idx={x:i for i,x in enumerate(W)}; X=['x%d'%i for i in range(len(W))]
 def Xs(L):return [X[idx[x]] for x in L]
 def card(op,k,L):return '((_ '+op+' '+str(k)+') '+' '.join(L)+')'
 def eq(k,L):return '(and '+card('at-most',k,L)+' '+card('at-least',k,L)+')'
 a=['(set-logic QF_FD)','(set-option :timeout %d)'%ms,'(set-option :random-seed 123)']
 a += ['(declare-const '+x+' Bool)' for x in X]
 Y={}
 for i in range(4):
  for b in it.product(range(q),repeat=3):
   y='y%d_%s'%(i,''.join(map(str,b)));Y[i,b]=y;a.append('(declare-const '+y+' Bool)')
   L=Xs([b[:i]+(v,)+b[i:] for v in range(q)])
   a+=['(assert (= '+y+' (or '+' '.join(L)+')))','(assert '+card('at-most',1,L)+')']
 H={}
 for i,j in PAIRS:
  for b,c in it.product(range(q),repeat=2):
   h='h%d%d_%d%d'%(i,j,b,c);H[i,j,b,c]=h;a.append('(declare-const '+h+' Bool)')
   L=Xs([x for x in W if x[i]==b and x[j]==c])
   a+=['(assert (ite '+h+' '+eq(m,L)+' '+eq(1,L)+'))']
  a.append('(assert '+eq((N-q*q)//(m-1),[H[i,j,b,c] for b,c in it.product(range(q),repeat=2)])+')')
 for x in W:
  L=[Y[i,x[:i]+x[i+1:]] for i in range(4)]
  for T in it.combinations(L,3):a.append('(assert (or '+X[idx[x]]+' '+' '.join('(not '+y+')' for y in T)+'))')
 # Normalisation under coordinate/symbol permutations: a heavy face if there is any.
 if not os.environ.get('RESTRICT') and N>q*q:
  for t in range(m):a.append('(assert '+X[idx[0,0,t,t]]+')')
  # Sort numbers of occupied points in slices of coordinate 0 (excluding 0), using
  # counts of heavy faces fixed in 0,1. Safe, but no additional sorting elsewhere.
  for b in range(1,q-1):
   L=[H[0,1,b,c] for c in range(q)]; R=[H[0,1,b+1,c] for c in range(q)]
   for k in range(1,q+1):a.append('(assert (=> '+card('at-least',k,R)+' '+card('at-least',k,L)+'))')
 elif not os.environ.get('RESTRICT'):
  # OA: independently relabel 3 other coordinates on slice x0=0.
  for t in range(q):a.append('(assert '+X[idx[0,t,t,t]]+')')
 mode=os.environ.get('RESTRICT','')
 if m==3 and q==6:
  # Redundant consequence of L4: at most two heavy planes through an occupied
  # point containing any given free axis (each uses two distinct other values).
  for x in W:
   for i in range(4):
    hs=[H[j,k,x[j],x[k]] for j,k in PAIRS if i not in (j,k)]
    a.append('(assert (or (not '+X[idx[x]]+') '+' '.join('(not '+h+')' for h in hs)+'))')
 if mode.startswith('h2_'):
  assert (q,m,N)==(6,3,40)
  kind=int(mode[3:]); special=kind>=4
  # With h=2, all axes have two heavy values or exactly one axis has a single heavy value.
  # Pairwise two-by-two matchings are normalized by switches and axis permutations.
  for i,j in PAIRS:
   if special and i==0:good={(0,0),(0,1)}
   else:
    if special: flip=int(kind==5 and (i,j)==(2,3))
    else: flip=int((i,j) in [(1,2),(1,3),(2,3)][:kind])
    good={(0,flip),(1,1-flip)}
   for b,c in it.product(range(q),repeat=2):a.append('(assert '+('' if (b,c) in good else '(not ')+H[i,j,b,c]+('' if (b,c) in good else ')')+')')
 if mode.startswith('sym'):
  # restricted witness searches; simultaneous symbol permutations
  shift=int(mode[3:]);assert q==6
  for x in W:
   y=tuple((v+shift)%6 for v in x)
   if x!=y:a.append('(assert (= '+X[idx[x]]+' '+X[idx[y]]+'))')
 if mode in ('h13','h12','h13light'):

  assert (q,m,N)==(6,3,62 if mode.startswith('h13') else 60)
  # h13 is necessary up to symbol symmetry (proved in report); h12 only witness restriction.
  for i,j in PAIRS:
   for b in range(q):
    a.append('(assert '+eq(3 if mode.startswith('h13') and b==0 else 2,[H[i,j,b,c] for c in range(q)])+')')
    a.append('(assert '+eq(3 if mode.startswith('h13') and b==0 else 2,[H[i,j,c,b] for c in range(q)])+')')

 if mode=='h13light':
  for i,j in PAIRS:a.append('(assert (not '+H[i,j,0,0]+'))')
  for j in range(1,4):
   for b in (1,2,3):a.append('(assert '+H[0,j,0,b]+')')
 if mode.startswith('near'):
  # N=q^2+m-1; one heavy face per pair, sharing a common tuple.
  assert N==q*q+m-1
  tails={'near0':(0,0,0),'near1':(0,0,1),'near2':(0,1,2)}
  z0=(0,)+tails[mode]
  for i,j in PAIRS:a.append('(assert '+H[i,j,z0[i],z0[j]]+')')
  for t in range(q):a.append('(assert '+X[idx[1,t,t,t]]+')')
 if mode in ('ternary2','ternary3'):
  # two ternary OA cosets; only a restricted witness search
  for x in W:
   a0,b,c,d=(v%3 for v in x)
   if (c-a0-b)%3 not in ((0,1) if mode=='ternary2' else (0,1,2)) or (d-a0-2*b)%3!=0:a.append('(assert (not '+X[idx[x]]+'))')
 if mode=='oa5':
  # fix one F5 OA in the alphabet subset; only a restricted witness search.
  for x in oa(5):a.append('(assert '+X[idx[x]]+')')
 a+=['(check-sat)'];return '\n'.join(a),X,W

def solve(q,m,N,ms):
 z=C.CDLL('libz3.so.4'); P=C.c_void_p; S=C.c_char_p
 def bind(n,r,*a):
  f=getattr(z,n);f.restype=r;f.argtypes=a;return f
 cfg=bind('Z3_mk_config',P)();ctx=bind('Z3_mk_context',P,P)(cfg)
 run=bind('Z3_eval_smtlib2_string',S,P,S)
 script,X,W=smt(q,m,N,ms); start=time.monotonic();res=run(ctx,script.encode()).decode().strip(); elapsed=time.monotonic()-start
 print('SAT_RESULT',q,m,N,'timeout_ms',ms,'restriction',os.environ.get('RESTRICT','none'),'result',repr(res),'seconds',round(elapsed,3),flush=True)
 if res=='sat':
  raw=run(ctx,('(get-value ('+' '.join(X)+'))').encode()).decode();values=dict(re.findall(r'\((x\d+) (true|false)\)',raw));assert len(values)==len(W)
  S=[x for name,x in zip(X,W) if values[name]=='true'];assert len(S)==N;show(S,q,m)
 elif res=='unknown':print('REASON',run(ctx,b'(get-info :reason-unknown)').decode().strip(),flush=True)
 bind('Z3_del_context',None,P)(ctx);bind('Z3_del_config',None,P)(cfg)
 return res

if __name__=='__main__':
 if sys.argv[1]=='control':
  print('PYTHON',sys.version,flush=True)
  dot='0033 0121 0130 0211 0302 1001 1010 1122 1233 1323 2021 2113 2200 2232 2310 3012 3103 3220 3331'
  check([tuple(map(int,x)) for x in dot.split()],4)
  print('q4 OA');show(oa(4),4,2);print('q4 maximum construction');show(max4(),4,2);print('q5 OA');show(oa(5),5,2)
 else:
  q,m,N,ms=map(int,sys.argv[1:]);solve(q,m,N,ms)
```

### `check_v1.py`

```python
import itertools as it, collections as co, ctypes as C, re, sys, time, concurrent.futures as cf
from fractions import Fraction
from math import floor

def words(q): return list(it.product(range(q),repeat=4))
PAIRS=list(it.combinations(range(4),2))

def check(S,q,m=None):
 S=set(S); W=words(q); planes={}; lines={}
 for ij in PAIRS:
  for ab in it.product(range(q),repeat=2): planes[ij,ab]=[x for x in S if tuple(x[i] for i in ij)==ab]
 for i in range(4):
  for a in it.product(range(q),repeat=3): lines[i,a]=[x for x in S if x[:i]+x[i+1:]==a]
 hist=co.Counter(map(len,planes.values())); lh=co.Counter(map(len,lines.values()))
 bad=[]; types=co.Counter(); celltypes=co.Counter(); nheavy=co.Counter()
 for x in W:
  if x not in S: types[sum(bool(lines[i,x[:i]+x[i+1:]]) for i in range(4))]+=1
 for (ij,ab),P in planes.items():
  if len(P)<2:continue
  nheavy[ij]+=1
  free=[i for i in range(4) if i not in ij]
  for a,b in it.product(*[sorted({x[i] for x in P}) for i in free]):
   x=list(P[0]);x[free[0]]=a;x[free[1]]=b;x=tuple(x)
   if x in S:continue
   dirs=[i for i in range(4) if lines[i,x[:i]+x[i+1:]]]; celltypes[len(dirs)]+=1
   if len(dirs)!=2:bad.append((''.join(map(str,x)),ij,ab,dirs))
 degree=co.Counter(sum(len(planes[ij,tuple(x[i] for i in ij)])>1 for ij in PAIRS) for x in S)
 print('CHECK',q,m,'N',len(S),'face_hist',sorted(hist.items()),'line_hist',sorted(lh.items()),'empty_types',sorted(types.items()),'celltypes',sorted(celltypes.items()),'heavy_by_fixed_pair',[nheavy[ij] for ij in PAIRS],'point_degrees',sorted(degree.items()),flush=True)
 print('L1',not hist[0],'L2',max(lh)<=1,'L3',all(k in (1,m) for k in hist if k>=1) if m else len([k for k in hist if k>=2])<=1,'L4',not bad,'bad_cells',bad,flush=True)
 if m is not None:assert not hist[0] and max(lh)<=1 and all(k in (1,m) for k in hist) and not bad
 return len(S),degree

def show(S,q,m):
 check(S,q,m);print('WORDS',' '.join(''.join(map(str,x)) for x in sorted(S)),flush=True)

def oa(q):
 if q==4:
  mul2=[0,2,3,1];return [(a,b,a^b,a^mul2[b]) for a,b in it.product(range(q),repeat=2)]
 return [(a,b,(a+b)%q,(a+2*b)%q) for a,b in it.product(range(q),repeat=2)]

def max4():
 # Four 2-dimensional syndrome subspaces with normals 001,010,100,111.
 U=[[x for x in range(8) if (x&n).bit_count()%2==0] for n in (1,2,4,7)]
 return [x for x in words(4) if U[0][x[0]]^U[1][x[1]]^U[2][x[2]]^U[3][x[3]]==0]

def smt(q,m,N,ms):
 W=words(q); idx={x:i for i,x in enumerate(W)}; X=['x%d'%i for i in range(len(W))]
 def Xs(L):return [X[idx[x]] for x in L]
 def card(op,k,L):return '((_ '+op+' '+str(k)+') '+' '.join(L)+')'
 def eq(k,L):return '(and '+card('at-most',k,L)+' '+card('at-least',k,L)+')'
 a=['(set-logic QF_FD)','(set-option :timeout %d)'%ms,'(set-option :random-seed 123)']
 a += ['(declare-const '+x+' Bool)' for x in X]
 Y={}
 for i in range(4):
  for b in it.product(range(q),repeat=3):
   y='y%d_%s'%(i,''.join(map(str,b)));Y[i,b]=y;a.append('(declare-const '+y+' Bool)')
   L=Xs([b[:i]+(v,)+b[i:] for v in range(q)])
   a+=['(assert (= '+y+' (or '+' '.join(L)+')))','(assert '+card('at-most',1,L)+')']
 H={}
 for i,j in PAIRS:
  for b,c in it.product(range(q),repeat=2):
   h='h%d%d_%d%d'%(i,j,b,c);H[i,j,b,c]=h;a.append('(declare-const '+h+' Bool)')
   L=Xs([x for x in W if x[i]==b and x[j]==c])
   a+=['(assert (ite '+h+' '+eq(m,L)+' '+eq(1,L)+'))']
  a.append('(assert '+eq((N-q*q)//(m-1),[H[i,j,b,c] for b,c in it.product(range(q),repeat=2)])+')')
 for x in W:
  L=[Y[i,x[:i]+x[i+1:]] for i in range(4)]
  for T in it.combinations(L,3):a.append('(assert (or '+X[idx[x]]+' '+' '.join('(not '+y+')' for y in T)+'))')
 # Normalisation under coordinate/symbol permutations: a heavy face if there is any.
 if N>q*q:
  for t in range(m):a.append('(assert '+X[idx[0,0,t,t]]+')')
  # Sort numbers of occupied points in slices of coordinate 0 (excluding 0), using
  # counts of heavy faces fixed in 0,1. Safe, but no additional sorting elsewhere.
  for b in range(1,q-1):
   L=[H[0,1,b,c] for c in range(q)]; R=[H[0,1,b+1,c] for c in range(q)]
   for k in range(1,q+1):a.append('(assert (=> '+card('at-least',k,R)+' '+card('at-least',k,L)+'))')
 else:
  # OA: independently relabel 3 other coordinates on slice x0=0.
  for t in range(q):a.append('(assert '+X[idx[0,t,t,t]]+')')
 a+=['(check-sat)'];return '\n'.join(a),X,W

def solve(q,m,N,ms):
 z=C.CDLL('libz3.so.4'); P=C.c_void_p; S=C.c_char_p
 def bind(n,r,*a):
  f=getattr(z,n);f.restype=r;f.argtypes=a;return f
 cfg=bind('Z3_mk_config',P)();ctx=bind('Z3_mk_context',P,P)(cfg)
 run=bind('Z3_eval_smtlib2_string',S,P,S)
 script,X,W=smt(q,m,N,ms); start=time.monotonic();res=run(ctx,script.encode()).decode().strip(); elapsed=time.monotonic()-start
 print('SAT_RESULT',q,m,N,'timeout_ms',ms,'result',repr(res),'seconds',round(elapsed,3),flush=True)
 if res=='sat':
  raw=run(ctx,('(get-value ('+' '.join(X)+'))').encode()).decode();values=dict(re.findall(r'\((x\d+) (true|false)\)',raw));assert len(values)==len(W)
  S=[x for name,x in zip(X,W) if values[name]=='true'];assert len(S)==N;show(S,q,m)
 elif res=='unknown':print('REASON',run(ctx,b'(get-info :reason-unknown)').decode().strip(),flush=True)
 bind('Z3_del_context',None,P)(ctx);bind('Z3_del_config',None,P)(cfg)
 return res

if __name__=='__main__':
 if sys.argv[1]=='control':
  print('PYTHON',sys.version,flush=True)
  dot='0033 0121 0130 0211 0302 1001 1010 1122 1233 1323 2021 2113 2200 2232 2310 3012 3103 3220 3331'
  check([tuple(map(int,x)) for x in dot.split()],4)
  print('q4 OA');show(oa(4),4,2);print('q4 maximum construction');show(max4(),4,2);print('q5 OA');show(oa(5),5,2)
 else:
  q,m,N,ms=map(int,sys.argv[1:]);solve(q,m,N,ms)
```

### `check_v2.py`

```python
import os
import itertools as it, collections as co, ctypes as C, re, sys, time, concurrent.futures as cf
from fractions import Fraction
from math import floor

def words(q): return list(it.product(range(q),repeat=4))
PAIRS=list(it.combinations(range(4),2))

def check(S,q,m=None):
 S=set(S); W=words(q); planes={}; lines={}
 for ij in PAIRS:
  for ab in it.product(range(q),repeat=2): planes[ij,ab]=[x for x in S if tuple(x[i] for i in ij)==ab]
 for i in range(4):
  for a in it.product(range(q),repeat=3): lines[i,a]=[x for x in S if x[:i]+x[i+1:]==a]
 hist=co.Counter(map(len,planes.values())); lh=co.Counter(map(len,lines.values()))
 bad=[]; types=co.Counter(); celltypes=co.Counter(); nheavy=co.Counter()
 for x in W:
  if x not in S: types[sum(bool(lines[i,x[:i]+x[i+1:]]) for i in range(4))]+=1
 for (ij,ab),P in planes.items():
  if len(P)<2:continue
  nheavy[ij]+=1
  free=[i for i in range(4) if i not in ij]
  for a,b in it.product(*[sorted({x[i] for x in P}) for i in free]):
   x=list(P[0]);x[free[0]]=a;x[free[1]]=b;x=tuple(x)
   if x in S:continue
   dirs=[i for i in range(4) if lines[i,x[:i]+x[i+1:]]]; celltypes[len(dirs)]+=1
   if len(dirs)!=2:bad.append((''.join(map(str,x)),ij,ab,dirs))
 degree=co.Counter(sum(len(planes[ij,tuple(x[i] for i in ij)])>1 for ij in PAIRS) for x in S)
 print('CHECK',q,m,'N',len(S),'face_hist',sorted(hist.items()),'line_hist',sorted(lh.items()),'empty_types',sorted(types.items()),'celltypes',sorted(celltypes.items()),'heavy_by_fixed_pair',[nheavy[ij] for ij in PAIRS],'point_degrees',sorted(degree.items()),flush=True)
 print('L1',not hist[0],'L2',max(lh)<=1,'L3',all(k in (1,m) for k in hist if k>=1) if m else len([k for k in hist if k>=2])<=1,'L4',not bad,'bad_cells',bad,flush=True)
 if m is not None:assert not hist[0] and max(lh)<=1 and all(k in (1,m) for k in hist) and not bad
 return len(S),degree

def show(S,q,m):
 check(S,q,m);print('WORDS',' '.join(''.join(map(str,x)) for x in sorted(S)),flush=True)

def oa(q):
 if q==4:
  mul2=[0,2,3,1];return [(a,b,a^b,a^mul2[b]) for a,b in it.product(range(q),repeat=2)]
 return [(a,b,(a+b)%q,(a+2*b)%q) for a,b in it.product(range(q),repeat=2)]

def max4():
 # Four 2-dimensional syndrome subspaces with normals 001,010,100,111.
 U=[[x for x in range(8) if (x&n).bit_count()%2==0] for n in (1,2,4,7)]
 return [x for x in words(4) if U[0][x[0]]^U[1][x[1]]^U[2][x[2]]^U[3][x[3]]==0]

def smt(q,m,N,ms):
 W=words(q); idx={x:i for i,x in enumerate(W)}; X=['x%d'%i for i in range(len(W))]
 def Xs(L):return [X[idx[x]] for x in L]
 def card(op,k,L):return '((_ '+op+' '+str(k)+') '+' '.join(L)+')'
 def eq(k,L):return '(and '+card('at-most',k,L)+' '+card('at-least',k,L)+')'
 a=['(set-logic QF_FD)','(set-option :timeout %d)'%ms,'(set-option :random-seed 123)']
 a += ['(declare-const '+x+' Bool)' for x in X]
 Y={}
 for i in range(4):
  for b in it.product(range(q),repeat=3):
   y='y%d_%s'%(i,''.join(map(str,b)));Y[i,b]=y;a.append('(declare-const '+y+' Bool)')
   L=Xs([b[:i]+(v,)+b[i:] for v in range(q)])
   a+=['(assert (= '+y+' (or '+' '.join(L)+')))','(assert '+card('at-most',1,L)+')']
 H={}
 for i,j in PAIRS:
  for b,c in it.product(range(q),repeat=2):
   h='h%d%d_%d%d'%(i,j,b,c);H[i,j,b,c]=h;a.append('(declare-const '+h+' Bool)')
   L=Xs([x for x in W if x[i]==b and x[j]==c])
   a+=['(assert (ite '+h+' '+eq(m,L)+' '+eq(1,L)+'))']
  a.append('(assert '+eq((N-q*q)//(m-1),[H[i,j,b,c] for b,c in it.product(range(q),repeat=2)])+')')
 for x in W:
  L=[Y[i,x[:i]+x[i+1:]] for i in range(4)]
  for T in it.combinations(L,3):a.append('(assert (or '+X[idx[x]]+' '+' '.join('(not '+y+')' for y in T)+'))')
 # Normalisation under coordinate/symbol permutations: a heavy face if there is any.
 if not os.environ.get('RESTRICT') and N>q*q:
  for t in range(m):a.append('(assert '+X[idx[0,0,t,t]]+')')
  # Sort numbers of occupied points in slices of coordinate 0 (excluding 0), using
  # counts of heavy faces fixed in 0,1. Safe, but no additional sorting elsewhere.
  for b in range(1,q-1):
   L=[H[0,1,b,c] for c in range(q)]; R=[H[0,1,b+1,c] for c in range(q)]
   for k in range(1,q+1):a.append('(assert (=> '+card('at-least',k,R)+' '+card('at-least',k,L)+'))')
 elif not os.environ.get('RESTRICT'):
  # OA: independently relabel 3 other coordinates on slice x0=0.
  for t in range(q):a.append('(assert '+X[idx[0,t,t,t]]+')')
 mode=os.environ.get('RESTRICT','')
 if mode=='ternary2':
  # two ternary OA cosets; only a restricted witness search
  for x in W:
   a0,b,c,d=(v%3 for v in x)
   if (c-a0-b)%3 not in (0,1) or (d-a0-2*b)%3!=0:a.append('(assert (not '+X[idx[x]]+'))')
 if mode=='oa5':
  # fix one F5 OA in the alphabet subset; only a restricted witness search.
  for x in oa(5):a.append('(assert '+X[idx[x]]+')')
 a+=['(check-sat)'];return '\n'.join(a),X,W

def solve(q,m,N,ms):
 z=C.CDLL('libz3.so.4'); P=C.c_void_p; S=C.c_char_p
 def bind(n,r,*a):
  f=getattr(z,n);f.restype=r;f.argtypes=a;return f
 cfg=bind('Z3_mk_config',P)();ctx=bind('Z3_mk_context',P,P)(cfg)
 run=bind('Z3_eval_smtlib2_string',S,P,S)
 script,X,W=smt(q,m,N,ms); start=time.monotonic();res=run(ctx,script.encode()).decode().strip(); elapsed=time.monotonic()-start
 print('SAT_RESULT',q,m,N,'timeout_ms',ms,'restriction',os.environ.get('RESTRICT','none'),'result',repr(res),'seconds',round(elapsed,3),flush=True)
 if res=='sat':
  raw=run(ctx,('(get-value ('+' '.join(X)+'))').encode()).decode();values=dict(re.findall(r'\((x\d+) (true|false)\)',raw));assert len(values)==len(W)
  S=[x for name,x in zip(X,W) if values[name]=='true'];assert len(S)==N;show(S,q,m)
 elif res=='unknown':print('REASON',run(ctx,b'(get-info :reason-unknown)').decode().strip(),flush=True)
 bind('Z3_del_context',None,P)(ctx);bind('Z3_del_config',None,P)(cfg)
 return res

if __name__=='__main__':
 if sys.argv[1]=='control':
  print('PYTHON',sys.version,flush=True)
  dot='0033 0121 0130 0211 0302 1001 1010 1122 1233 1323 2021 2113 2200 2232 2310 3012 3103 3220 3331'
  check([tuple(map(int,x)) for x in dot.split()],4)
  print('q4 OA');show(oa(4),4,2);print('q4 maximum construction');show(max4(),4,2);print('q5 OA');show(oa(5),5,2)
 else:
  q,m,N,ms=map(int,sys.argv[1:]);solve(q,m,N,ms)
```

### `check_v3.py`

```python
import os
import itertools as it, collections as co, ctypes as C, re, sys, time, concurrent.futures as cf
from fractions import Fraction
from math import floor

def words(q): return list(it.product(range(q),repeat=4))
PAIRS=list(it.combinations(range(4),2))

def check(S,q,m=None):
 S=set(S); W=words(q); planes={}; lines={}
 for ij in PAIRS:
  for ab in it.product(range(q),repeat=2): planes[ij,ab]=[x for x in S if tuple(x[i] for i in ij)==ab]
 for i in range(4):
  for a in it.product(range(q),repeat=3): lines[i,a]=[x for x in S if x[:i]+x[i+1:]==a]
 hist=co.Counter(map(len,planes.values())); lh=co.Counter(map(len,lines.values()))
 bad=[]; types=co.Counter(); celltypes=co.Counter(); nheavy=co.Counter()
 for x in W:
  if x not in S: types[sum(bool(lines[i,x[:i]+x[i+1:]]) for i in range(4))]+=1
 for (ij,ab),P in planes.items():
  if len(P)<2:continue
  nheavy[ij]+=1
  free=[i for i in range(4) if i not in ij]
  for a,b in it.product(*[sorted({x[i] for x in P}) for i in free]):
   x=list(P[0]);x[free[0]]=a;x[free[1]]=b;x=tuple(x)
   if x in S:continue
   dirs=[i for i in range(4) if lines[i,x[:i]+x[i+1:]]]; celltypes[len(dirs)]+=1
   if len(dirs)!=2:bad.append((''.join(map(str,x)),ij,ab,dirs))
 degree=co.Counter(sum(len(planes[ij,tuple(x[i] for i in ij)])>1 for ij in PAIRS) for x in S)
 print('CHECK',q,m,'N',len(S),'face_hist',sorted(hist.items()),'line_hist',sorted(lh.items()),'empty_types',sorted(types.items()),'celltypes',sorted(celltypes.items()),'heavy_by_fixed_pair',[nheavy[ij] for ij in PAIRS],'point_degrees',sorted(degree.items()),flush=True)
 print('L1',not hist[0],'L2',max(lh)<=1,'L3',all(k in (1,m) for k in hist if k>=1) if m else len([k for k in hist if k>=2])<=1,'L4',not bad,'bad_cells',bad,flush=True)
 if m is not None:assert not hist[0] and max(lh)<=1 and all(k in (1,m) for k in hist) and not bad
 return len(S),degree

def show(S,q,m):
 check(S,q,m);print('WORDS',' '.join(''.join(map(str,x)) for x in sorted(S)),flush=True)

def oa(q):
 if q==4:
  mul2=[0,2,3,1];return [(a,b,a^b,a^mul2[b]) for a,b in it.product(range(q),repeat=2)]
 return [(a,b,(a+b)%q,(a+2*b)%q) for a,b in it.product(range(q),repeat=2)]

def max4():
 # Four 2-dimensional syndrome subspaces with normals 001,010,100,111.
 U=[[x for x in range(8) if (x&n).bit_count()%2==0] for n in (1,2,4,7)]
 return [x for x in words(4) if U[0][x[0]]^U[1][x[1]]^U[2][x[2]]^U[3][x[3]]==0]

def smt(q,m,N,ms):
 W=words(q); idx={x:i for i,x in enumerate(W)}; X=['x%d'%i for i in range(len(W))]
 def Xs(L):return [X[idx[x]] for x in L]
 def card(op,k,L):return '((_ '+op+' '+str(k)+') '+' '.join(L)+')'
 def eq(k,L):return '(and '+card('at-most',k,L)+' '+card('at-least',k,L)+')'
 a=['(set-logic QF_FD)','(set-option :timeout %d)'%ms,'(set-option :random-seed 123)']
 a += ['(declare-const '+x+' Bool)' for x in X]
 Y={}
 for i in range(4):
  for b in it.product(range(q),repeat=3):
   y='y%d_%s'%(i,''.join(map(str,b)));Y[i,b]=y;a.append('(declare-const '+y+' Bool)')
   L=Xs([b[:i]+(v,)+b[i:] for v in range(q)])
   a+=['(assert (= '+y+' (or '+' '.join(L)+')))','(assert '+card('at-most',1,L)+')']
 H={}
 for i,j in PAIRS:
  for b,c in it.product(range(q),repeat=2):
   h='h%d%d_%d%d'%(i,j,b,c);H[i,j,b,c]=h;a.append('(declare-const '+h+' Bool)')
   L=Xs([x for x in W if x[i]==b and x[j]==c])
   a+=['(assert (ite '+h+' '+eq(m,L)+' '+eq(1,L)+'))']
  a.append('(assert '+eq((N-q*q)//(m-1),[H[i,j,b,c] for b,c in it.product(range(q),repeat=2)])+')')
 for x in W:
  L=[Y[i,x[:i]+x[i+1:]] for i in range(4)]
  for T in it.combinations(L,3):a.append('(assert (or '+X[idx[x]]+' '+' '.join('(not '+y+')' for y in T)+'))')
 # Normalisation under coordinate/symbol permutations: a heavy face if there is any.
 if not os.environ.get('RESTRICT') and N>q*q:
  for t in range(m):a.append('(assert '+X[idx[0,0,t,t]]+')')
  # Sort numbers of occupied points in slices of coordinate 0 (excluding 0), using
  # counts of heavy faces fixed in 0,1. Safe, but no additional sorting elsewhere.
  for b in range(1,q-1):
   L=[H[0,1,b,c] for c in range(q)]; R=[H[0,1,b+1,c] for c in range(q)]
   for k in range(1,q+1):a.append('(assert (=> '+card('at-least',k,R)+' '+card('at-least',k,L)+'))')
 elif not os.environ.get('RESTRICT'):
  # OA: independently relabel 3 other coordinates on slice x0=0.
  for t in range(q):a.append('(assert '+X[idx[0,t,t,t]]+')')
 mode=os.environ.get('RESTRICT','')
 if mode.startswith('near'):
  # N=q^2+m-1; one heavy face per pair, sharing a common tuple.
  assert N==q*q+m-1
  tails={'near0':(0,0,0),'near1':(0,0,1),'near2':(0,1,2)}
  z0=(0,)+tails[mode]
  for i,j in PAIRS:a.append('(assert '+H[i,j,z0[i],z0[j]]+')')
  for t in range(q):a.append('(assert '+X[idx[1,t,t,t]]+')')
 if mode in ('ternary2','ternary3'):
  # two ternary OA cosets; only a restricted witness search
  for x in W:
   a0,b,c,d=(v%3 for v in x)
   if (c-a0-b)%3 not in ((0,1) if mode=='ternary2' else (0,1,2)) or (d-a0-2*b)%3!=0:a.append('(assert (not '+X[idx[x]]+'))')
 if mode=='oa5':
  # fix one F5 OA in the alphabet subset; only a restricted witness search.
  for x in oa(5):a.append('(assert '+X[idx[x]]+')')
 a+=['(check-sat)'];return '\n'.join(a),X,W

def solve(q,m,N,ms):
 z=C.CDLL('libz3.so.4'); P=C.c_void_p; S=C.c_char_p
 def bind(n,r,*a):
  f=getattr(z,n);f.restype=r;f.argtypes=a;return f
 cfg=bind('Z3_mk_config',P)();ctx=bind('Z3_mk_context',P,P)(cfg)
 run=bind('Z3_eval_smtlib2_string',S,P,S)
 script,X,W=smt(q,m,N,ms); start=time.monotonic();res=run(ctx,script.encode()).decode().strip(); elapsed=time.monotonic()-start
 print('SAT_RESULT',q,m,N,'timeout_ms',ms,'restriction',os.environ.get('RESTRICT','none'),'result',repr(res),'seconds',round(elapsed,3),flush=True)
 if res=='sat':
  raw=run(ctx,('(get-value ('+' '.join(X)+'))').encode()).decode();values=dict(re.findall(r'\((x\d+) (true|false)\)',raw));assert len(values)==len(W)
  S=[x for name,x in zip(X,W) if values[name]=='true'];assert len(S)==N;show(S,q,m)
 elif res=='unknown':print('REASON',run(ctx,b'(get-info :reason-unknown)').decode().strip(),flush=True)
 bind('Z3_del_context',None,P)(ctx);bind('Z3_del_config',None,P)(cfg)
 return res

if __name__=='__main__':
 if sys.argv[1]=='control':
  print('PYTHON',sys.version,flush=True)
  dot='0033 0121 0130 0211 0302 1001 1010 1122 1233 1323 2021 2113 2200 2232 2310 3012 3103 3220 3331'
  check([tuple(map(int,x)) for x in dot.split()],4)
  print('q4 OA');show(oa(4),4,2);print('q4 maximum construction');show(max4(),4,2);print('q5 OA');show(oa(5),5,2)
 else:
  q,m,N,ms=map(int,sys.argv[1:]);solve(q,m,N,ms)
```

### `check_v4.py`

```python
import os
import itertools as it, collections as co, ctypes as C, re, sys, time, concurrent.futures as cf
from fractions import Fraction
from math import floor

def words(q): return list(it.product(range(q),repeat=4))
PAIRS=list(it.combinations(range(4),2))

def check(S,q,m=None):
 S=set(S); W=words(q); planes={}; lines={}
 for ij in PAIRS:
  for ab in it.product(range(q),repeat=2): planes[ij,ab]=[x for x in S if tuple(x[i] for i in ij)==ab]
 for i in range(4):
  for a in it.product(range(q),repeat=3): lines[i,a]=[x for x in S if x[:i]+x[i+1:]==a]
 hist=co.Counter(map(len,planes.values())); lh=co.Counter(map(len,lines.values()))
 bad=[]; types=co.Counter(); celltypes=co.Counter(); nheavy=co.Counter()
 for x in W:
  if x not in S: types[sum(bool(lines[i,x[:i]+x[i+1:]]) for i in range(4))]+=1
 for (ij,ab),P in planes.items():
  if len(P)<2:continue
  nheavy[ij]+=1
  free=[i for i in range(4) if i not in ij]
  for a,b in it.product(*[sorted({x[i] for x in P}) for i in free]):
   x=list(P[0]);x[free[0]]=a;x[free[1]]=b;x=tuple(x)
   if x in S:continue
   dirs=[i for i in range(4) if lines[i,x[:i]+x[i+1:]]]; celltypes[len(dirs)]+=1
   if len(dirs)!=2:bad.append((''.join(map(str,x)),ij,ab,dirs))
 degree=co.Counter(sum(len(planes[ij,tuple(x[i] for i in ij)])>1 for ij in PAIRS) for x in S)
 print('CHECK',q,m,'N',len(S),'face_hist',sorted(hist.items()),'line_hist',sorted(lh.items()),'empty_types',sorted(types.items()),'celltypes',sorted(celltypes.items()),'heavy_by_fixed_pair',[nheavy[ij] for ij in PAIRS],'point_degrees',sorted(degree.items()),flush=True)
 print('L1',not hist[0],'L2',max(lh)<=1,'L3',all(k in (1,m) for k in hist if k>=1) if m else len([k for k in hist if k>=2])<=1,'L4',not bad,'bad_cells',bad,flush=True)
 if m is not None:assert not hist[0] and max(lh)<=1 and all(k in (1,m) for k in hist) and not bad
 return len(S),degree

def show(S,q,m):
 check(S,q,m);print('WORDS',' '.join(''.join(map(str,x)) for x in sorted(S)),flush=True)

def oa(q):
 if q==4:
  mul2=[0,2,3,1];return [(a,b,a^b,a^mul2[b]) for a,b in it.product(range(q),repeat=2)]
 return [(a,b,(a+b)%q,(a+2*b)%q) for a,b in it.product(range(q),repeat=2)]

def max4():
 # Four 2-dimensional syndrome subspaces with normals 001,010,100,111.
 U=[[x for x in range(8) if (x&n).bit_count()%2==0] for n in (1,2,4,7)]
 return [x for x in words(4) if U[0][x[0]]^U[1][x[1]]^U[2][x[2]]^U[3][x[3]]==0]

def smt(q,m,N,ms):
 W=words(q); idx={x:i for i,x in enumerate(W)}; X=['x%d'%i for i in range(len(W))]
 def Xs(L):return [X[idx[x]] for x in L]
 def card(op,k,L):return '((_ '+op+' '+str(k)+') '+' '.join(L)+')'
 def eq(k,L):return '(and '+card('at-most',k,L)+' '+card('at-least',k,L)+')'
 a=['(set-logic QF_FD)','(set-option :timeout %d)'%ms,'(set-option :random-seed 123)']
 a += ['(declare-const '+x+' Bool)' for x in X]
 Y={}
 for i in range(4):
  for b in it.product(range(q),repeat=3):
   y='y%d_%s'%(i,''.join(map(str,b)));Y[i,b]=y;a.append('(declare-const '+y+' Bool)')
   L=Xs([b[:i]+(v,)+b[i:] for v in range(q)])
   a+=['(assert (= '+y+' (or '+' '.join(L)+')))','(assert '+card('at-most',1,L)+')']
 H={}
 for i,j in PAIRS:
  for b,c in it.product(range(q),repeat=2):
   h='h%d%d_%d%d'%(i,j,b,c);H[i,j,b,c]=h;a.append('(declare-const '+h+' Bool)')
   L=Xs([x for x in W if x[i]==b and x[j]==c])
   a+=['(assert (ite '+h+' '+eq(m,L)+' '+eq(1,L)+'))']
  a.append('(assert '+eq((N-q*q)//(m-1),[H[i,j,b,c] for b,c in it.product(range(q),repeat=2)])+')')
 for x in W:
  L=[Y[i,x[:i]+x[i+1:]] for i in range(4)]
  for T in it.combinations(L,3):a.append('(assert (or '+X[idx[x]]+' '+' '.join('(not '+y+')' for y in T)+'))')
 # Normalisation under coordinate/symbol permutations: a heavy face if there is any.
 if not os.environ.get('RESTRICT') and N>q*q:
  for t in range(m):a.append('(assert '+X[idx[0,0,t,t]]+')')
  # Sort numbers of occupied points in slices of coordinate 0 (excluding 0), using
  # counts of heavy faces fixed in 0,1. Safe, but no additional sorting elsewhere.
  for b in range(1,q-1):
   L=[H[0,1,b,c] for c in range(q)]; R=[H[0,1,b+1,c] for c in range(q)]
   for k in range(1,q+1):a.append('(assert (=> '+card('at-least',k,R)+' '+card('at-least',k,L)+'))')
 elif not os.environ.get('RESTRICT'):
  # OA: independently relabel 3 other coordinates on slice x0=0.
  for t in range(q):a.append('(assert '+X[idx[0,t,t,t]]+')')
 mode=os.environ.get('RESTRICT','')
 if m==3 and q==6:
  # Redundant consequence of L4: at most two heavy planes through an occupied
  # point containing any given free axis (each uses two distinct other values).
  for x in W:
   for i in range(4):
    hs=[H[j,k,x[j],x[k]] for j,k in PAIRS if i not in (j,k)]
    a.append('(assert (or (not '+X[idx[x]]+') '+' '.join('(not '+h+')' for h in hs)+'))')
 if mode.startswith('h2_'):
  assert (q,m,N)==(6,3,40)
  kind=int(mode[3:]); special=kind>=4
  # With h=2, all axes have two heavy values or exactly one axis has a single heavy value.
  # Pairwise two-by-two matchings are normalized by switches and axis permutations.
  for i,j in PAIRS:
   if special and i==0:good={(0,0),(0,1)}
   else:
    if special: flip=int(kind==5 and (i,j)==(2,3))
    else: flip=int((i,j) in [(1,2),(1,3),(2,3)][:kind])
    good={(0,flip),(1,1-flip)}
   for b,c in it.product(range(q),repeat=2):a.append('(assert '+('' if (b,c) in good else '(not ')+H[i,j,b,c]+('' if (b,c) in good else ')')+')')
 if mode in ('h13','h12'):
  assert (q,m,N)==(6,3,62 if mode=='h13' else 60)
  # h13 is necessary up to symbol symmetry (proved in report); h12 only witness restriction.
  for i,j in PAIRS:
   for b in range(q):
    a.append('(assert '+eq(3 if mode=='h13' and b==0 else 2,[H[i,j,b,c] for c in range(q)])+')')
    a.append('(assert '+eq(3 if mode=='h13' and b==0 else 2,[H[i,j,c,b] for c in range(q)])+')')

 if mode.startswith('near'):
  # N=q^2+m-1; one heavy face per pair, sharing a common tuple.
  assert N==q*q+m-1
  tails={'near0':(0,0,0),'near1':(0,0,1),'near2':(0,1,2)}
  z0=(0,)+tails[mode]
  for i,j in PAIRS:a.append('(assert '+H[i,j,z0[i],z0[j]]+')')
  for t in range(q):a.append('(assert '+X[idx[1,t,t,t]]+')')
 if mode in ('ternary2','ternary3'):
  # two ternary OA cosets; only a restricted witness search
  for x in W:
   a0,b,c,d=(v%3 for v in x)
   if (c-a0-b)%3 not in ((0,1) if mode=='ternary2' else (0,1,2)) or (d-a0-2*b)%3!=0:a.append('(assert (not '+X[idx[x]]+'))')
 if mode=='oa5':
  # fix one F5 OA in the alphabet subset; only a restricted witness search.
  for x in oa(5):a.append('(assert '+X[idx[x]]+')')
 a+=['(check-sat)'];return '\n'.join(a),X,W

def solve(q,m,N,ms):
 z=C.CDLL('libz3.so.4'); P=C.c_void_p; S=C.c_char_p
 def bind(n,r,*a):
  f=getattr(z,n);f.restype=r;f.argtypes=a;return f
 cfg=bind('Z3_mk_config',P)();ctx=bind('Z3_mk_context',P,P)(cfg)
 run=bind('Z3_eval_smtlib2_string',S,P,S)
 script,X,W=smt(q,m,N,ms); start=time.monotonic();res=run(ctx,script.encode()).decode().strip(); elapsed=time.monotonic()-start
 print('SAT_RESULT',q,m,N,'timeout_ms',ms,'restriction',os.environ.get('RESTRICT','none'),'result',repr(res),'seconds',round(elapsed,3),flush=True)
 if res=='sat':
  raw=run(ctx,('(get-value ('+' '.join(X)+'))').encode()).decode();values=dict(re.findall(r'\((x\d+) (true|false)\)',raw));assert len(values)==len(W)
  S=[x for name,x in zip(X,W) if values[name]=='true'];assert len(S)==N;show(S,q,m)
 elif res=='unknown':print('REASON',run(ctx,b'(get-info :reason-unknown)').decode().strip(),flush=True)
 bind('Z3_del_context',None,P)(ctx);bind('Z3_del_config',None,P)(cfg)
 return res

if __name__=='__main__':
 if sys.argv[1]=='control':
  print('PYTHON',sys.version,flush=True)
  dot='0033 0121 0130 0211 0302 1001 1010 1122 1233 1323 2021 2113 2200 2232 2310 3012 3103 3220 3331'
  check([tuple(map(int,x)) for x in dot.split()],4)
  print('q4 OA');show(oa(4),4,2);print('q4 maximum construction');show(max4(),4,2);print('q5 OA');show(oa(5),5,2)
 else:
  q,m,N,ms=map(int,sys.argv[1:]);solve(q,m,N,ms)
```

### `check_v5.py`

```python
import os
import itertools as it, collections as co, ctypes as C, re, sys, time, concurrent.futures as cf
from fractions import Fraction
from math import floor

def words(q): return list(it.product(range(q),repeat=4))
PAIRS=list(it.combinations(range(4),2))

def check(S,q,m=None):
 S=set(S); W=words(q); planes={}; lines={}
 for ij in PAIRS:
  for ab in it.product(range(q),repeat=2): planes[ij,ab]=[x for x in S if tuple(x[i] for i in ij)==ab]
 for i in range(4):
  for a in it.product(range(q),repeat=3): lines[i,a]=[x for x in S if x[:i]+x[i+1:]==a]
 hist=co.Counter(map(len,planes.values())); lh=co.Counter(map(len,lines.values()))
 bad=[]; types=co.Counter(); celltypes=co.Counter(); nheavy=co.Counter()
 for x in W:
  if x not in S: types[sum(bool(lines[i,x[:i]+x[i+1:]]) for i in range(4))]+=1
 for (ij,ab),P in planes.items():
  if len(P)<2:continue
  nheavy[ij]+=1
  free=[i for i in range(4) if i not in ij]
  for a,b in it.product(*[sorted({x[i] for x in P}) for i in free]):
   x=list(P[0]);x[free[0]]=a;x[free[1]]=b;x=tuple(x)
   if x in S:continue
   dirs=[i for i in range(4) if lines[i,x[:i]+x[i+1:]]]; celltypes[len(dirs)]+=1
   if len(dirs)!=2:bad.append((''.join(map(str,x)),ij,ab,dirs))
 degree=co.Counter(sum(len(planes[ij,tuple(x[i] for i in ij)])>1 for ij in PAIRS) for x in S)
 print('CHECK',q,m,'N',len(S),'face_hist',sorted(hist.items()),'line_hist',sorted(lh.items()),'empty_types',sorted(types.items()),'celltypes',sorted(celltypes.items()),'heavy_by_fixed_pair',[nheavy[ij] for ij in PAIRS],'point_degrees',sorted(degree.items()),flush=True)
 print('L1',not hist[0],'L2',max(lh)<=1,'L3',all(k in (1,m) for k in hist if k>=1) if m else len([k for k in hist if k>=2])<=1,'L4',not bad,'bad_cells',bad,flush=True)
 if m is not None:assert not hist[0] and max(lh)<=1 and all(k in (1,m) for k in hist) and not bad
 return len(S),degree

def show(S,q,m):
 check(S,q,m);print('WORDS',' '.join(''.join(map(str,x)) for x in sorted(S)),flush=True)

def oa(q):
 if q==4:
  mul2=[0,2,3,1];return [(a,b,a^b,a^mul2[b]) for a,b in it.product(range(q),repeat=2)]
 return [(a,b,(a+b)%q,(a+2*b)%q) for a,b in it.product(range(q),repeat=2)]

def max4():
 # Four 2-dimensional syndrome subspaces with normals 001,010,100,111.
 U=[[x for x in range(8) if (x&n).bit_count()%2==0] for n in (1,2,4,7)]
 return [x for x in words(4) if U[0][x[0]]^U[1][x[1]]^U[2][x[2]]^U[3][x[3]]==0]

def smt(q,m,N,ms):
 W=words(q); idx={x:i for i,x in enumerate(W)}; X=['x%d'%i for i in range(len(W))]
 def Xs(L):return [X[idx[x]] for x in L]
 def card(op,k,L):return '((_ '+op+' '+str(k)+') '+' '.join(L)+')'
 def eq(k,L):return '(and '+card('at-most',k,L)+' '+card('at-least',k,L)+')'
 a=['(set-logic QF_FD)','(set-option :timeout %d)'%ms,'(set-option :random-seed 123)']
 a += ['(declare-const '+x+' Bool)' for x in X]
 Y={}
 for i in range(4):
  for b in it.product(range(q),repeat=3):
   y='y%d_%s'%(i,''.join(map(str,b)));Y[i,b]=y;a.append('(declare-const '+y+' Bool)')
   L=Xs([b[:i]+(v,)+b[i:] for v in range(q)])
   a+=['(assert (= '+y+' (or '+' '.join(L)+')))','(assert '+card('at-most',1,L)+')']
 H={}
 for i,j in PAIRS:
  for b,c in it.product(range(q),repeat=2):
   h='h%d%d_%d%d'%(i,j,b,c);H[i,j,b,c]=h;a.append('(declare-const '+h+' Bool)')
   L=Xs([x for x in W if x[i]==b and x[j]==c])
   a+=['(assert (ite '+h+' '+eq(m,L)+' '+eq(1,L)+'))']
  a.append('(assert '+eq((N-q*q)//(m-1),[H[i,j,b,c] for b,c in it.product(range(q),repeat=2)])+')')
 for x in W:
  L=[Y[i,x[:i]+x[i+1:]] for i in range(4)]
  for T in it.combinations(L,3):a.append('(assert (or '+X[idx[x]]+' '+' '.join('(not '+y+')' for y in T)+'))')
 # Normalisation under coordinate/symbol permutations: a heavy face if there is any.
 if not os.environ.get('RESTRICT') and N>q*q:
  for t in range(m):a.append('(assert '+X[idx[0,0,t,t]]+')')
  # Sort numbers of occupied points in slices of coordinate 0 (excluding 0), using
  # counts of heavy faces fixed in 0,1. Safe, but no additional sorting elsewhere.
  for b in range(1,q-1):
   L=[H[0,1,b,c] for c in range(q)]; R=[H[0,1,b+1,c] for c in range(q)]
   for k in range(1,q+1):a.append('(assert (=> '+card('at-least',k,R)+' '+card('at-least',k,L)+'))')
 elif not os.environ.get('RESTRICT'):
  # OA: independently relabel 3 other coordinates on slice x0=0.
  for t in range(q):a.append('(assert '+X[idx[0,t,t,t]]+')')
 mode=os.environ.get('RESTRICT','')
 if m==3 and q==6:
  # Redundant consequence of L4: at most two heavy planes through an occupied
  # point containing any given free axis (each uses two distinct other values).
  for x in W:
   for i in range(4):
    hs=[H[j,k,x[j],x[k]] for j,k in PAIRS if i not in (j,k)]
    a.append('(assert (or (not '+X[idx[x]]+') '+' '.join('(not '+h+')' for h in hs)+'))')
 if mode.startswith('h2_'):
  assert (q,m,N)==(6,3,40)
  kind=int(mode[3:]); special=kind>=4
  # With h=2, all axes have two heavy values or exactly one axis has a single heavy value.
  # Pairwise two-by-two matchings are normalized by switches and axis permutations.
  for i,j in PAIRS:
   if special and i==0:good={(0,0),(0,1)}
   else:
    if special: flip=int(kind==5 and (i,j)==(2,3))
    else: flip=int((i,j) in [(1,2),(1,3),(2,3)][:kind])
    good={(0,flip),(1,1-flip)}
   for b,c in it.product(range(q),repeat=2):a.append('(assert '+('' if (b,c) in good else '(not ')+H[i,j,b,c]+('' if (b,c) in good else ')')+')')
 if mode.startswith('sym'):
  # restricted witness searches; simultaneous symbol permutations
  shift=int(mode[3:]);assert q==6
  for x in W:
   y=tuple((v+shift)%6 for v in x)
   if x!=y:a.append('(assert (= '+X[idx[x]]+' '+X[idx[y]]+'))')
 if mode in ('h13','h12'):

  assert (q,m,N)==(6,3,62 if mode=='h13' else 60)
  # h13 is necessary up to symbol symmetry (proved in report); h12 only witness restriction.
  for i,j in PAIRS:
   for b in range(q):
    a.append('(assert '+eq(3 if mode=='h13' and b==0 else 2,[H[i,j,b,c] for c in range(q)])+')')
    a.append('(assert '+eq(3 if mode=='h13' and b==0 else 2,[H[i,j,c,b] for c in range(q)])+')')

 if mode.startswith('near'):
  # N=q^2+m-1; one heavy face per pair, sharing a common tuple.
  assert N==q*q+m-1
  tails={'near0':(0,0,0),'near1':(0,0,1),'near2':(0,1,2)}
  z0=(0,)+tails[mode]
  for i,j in PAIRS:a.append('(assert '+H[i,j,z0[i],z0[j]]+')')
  for t in range(q):a.append('(assert '+X[idx[1,t,t,t]]+')')
 if mode in ('ternary2','ternary3'):
  # two ternary OA cosets; only a restricted witness search
  for x in W:
   a0,b,c,d=(v%3 for v in x)
   if (c-a0-b)%3 not in ((0,1) if mode=='ternary2' else (0,1,2)) or (d-a0-2*b)%3!=0:a.append('(assert (not '+X[idx[x]]+'))')
 if mode=='oa5':
  # fix one F5 OA in the alphabet subset; only a restricted witness search.
  for x in oa(5):a.append('(assert '+X[idx[x]]+')')
 a+=['(check-sat)'];return '\n'.join(a),X,W

def solve(q,m,N,ms):
 z=C.CDLL('libz3.so.4'); P=C.c_void_p; S=C.c_char_p
 def bind(n,r,*a):
  f=getattr(z,n);f.restype=r;f.argtypes=a;return f
 cfg=bind('Z3_mk_config',P)();ctx=bind('Z3_mk_context',P,P)(cfg)
 run=bind('Z3_eval_smtlib2_string',S,P,S)
 script,X,W=smt(q,m,N,ms); start=time.monotonic();res=run(ctx,script.encode()).decode().strip(); elapsed=time.monotonic()-start
 print('SAT_RESULT',q,m,N,'timeout_ms',ms,'restriction',os.environ.get('RESTRICT','none'),'result',repr(res),'seconds',round(elapsed,3),flush=True)
 if res=='sat':
  raw=run(ctx,('(get-value ('+' '.join(X)+'))').encode()).decode();values=dict(re.findall(r'\((x\d+) (true|false)\)',raw));assert len(values)==len(W)
  S=[x for name,x in zip(X,W) if values[name]=='true'];assert len(S)==N;show(S,q,m)
 elif res=='unknown':print('REASON',run(ctx,b'(get-info :reason-unknown)').decode().strip(),flush=True)
 bind('Z3_del_context',None,P)(ctx);bind('Z3_del_config',None,P)(cfg)
 return res

if __name__=='__main__':
 if sys.argv[1]=='control':
  print('PYTHON',sys.version,flush=True)
  dot='0033 0121 0130 0211 0302 1001 1010 1122 1233 1323 2021 2113 2200 2232 2310 3012 3103 3220 3331'
  check([tuple(map(int,x)) for x in dot.split()],4)
  print('q4 OA');show(oa(4),4,2);print('q4 maximum construction');show(max4(),4,2);print('q5 OA');show(oa(5),5,2)
 else:
  q,m,N,ms=map(int,sys.argv[1:]);solve(q,m,N,ms)
```

### `extra.py`

```python
from check import *
# A two-syndrome OA construction over F5.
S=[(a,b,(a+b+s)%5,(a+2*b+3*s)%5) for a,b,s in it.product(range(5),range(5),range(2))]
print('q5 maximum construction');show(S,5,2)
```

### `mols6.cpp`

```cpp
#include <array>
#include <vector>
#include <cstdint>
#include <iostream>
#include <algorithm>
using namespace std;
constexpr int q=6; constexpr uint64_t ALL=(1ULL<<36)-1;
int a[q][q], rm[q], cm[q]; long long squares=0, transversal_total=0, with_transversals=0, with_mate=0, cover_nodes=0;
vector<uint64_t> tr; array<vector<uint64_t>,36> by_cell;
void trans(int row,int cols,int symbols,uint64_t mask){
 if(row==q){tr.push_back(mask);return;}
 for(int col=0;col<q;col++)if(!(cols>>col&1)&&!(symbols>>a[row][col]&1))trans(row+1,cols|(1<<col),symbols|(1<<a[row][col]),mask|(1ULL<<(row*q+col)));
}
bool cover(uint64_t used){++cover_nodes;if(used==ALL)return true;
 int best=-1,n=10000;
 for(int i=0;i<36;i++)if(!(used>>i&1)){int k=0;for(auto t:by_cell[i])if(!(t&used))++k;if(!k)return false;if(k<n){n=k;best=i;}}
 for(auto t:by_cell[best])if(!(t&used)&&cover(used|t))return true;
 return false;
}
void inspect(){++squares;tr.clear();trans(0,0,0,0);transversal_total+=tr.size();if(tr.empty())return;++with_transversals;
 for(auto &v:by_cell)v.clear();for(auto t:tr)for(int i=0;i<36;i++)if(t>>i&1)by_cell[i].push_back(t);
 if(cover(0))++with_mate;
}
void fill(int pos){if(pos==25){inspect();return;}int i=1+pos/5,j=1+pos%5;int avail=63&~(rm[i]|cm[j]);
 for(int s=0;s<q;s++)if(avail>>s&1){a[i][j]=s;rm[i]|=1<<s;cm[j]|=1<<s;fill(pos+1);rm[i]^=1<<s;cm[j]^=1<<s;}}
int main(){for(int i=0;i<q;i++){a[0][i]=a[i][0]=i;rm[i]=cm[i]=1<<i;}rm[0]=cm[0]=63;fill(0);cout<<"reduced_squares "<<squares<<"\ntransversal_total "<<transversal_total<<"\nwith_transversals "<<with_transversals<<"\ncover_nodes "<<cover_nodes<<"\nwith_orthogonal_mate "<<with_mate<<"\n";return with_mate!=0;}
```

### `orbit.py`

```python
# Witness search only: simultaneous cyclic alphabet shift of order 2,3,6.
import itertools as it,ctypes as C,sys,re,time
from check import check,show
q=6;m=3;N,shift,ms=map(int,sys.argv[1:]);W=list(it.product(range(q),repeat=4)); pairs=list(it.combinations(range(4),2)); order=q//shift
assert N%order==0 and (N-36)//2%order==0

def rep(x):return min(tuple((v+s)%q for v in x) for s in range(0,q,shift))
def var(p,x):return p+''.join(map(str,rep(x)))
X={x:var('x',x) for x in W};Y={(i,b):var('y%d_'%i,b) for i in range(4) for b in it.product(range(q),repeat=3)};H={(i,j,b,c):var('h%d%d_'%(i,j),(b,c)) for i,j in pairs for b,c in it.product(range(q),repeat=2)}
def card(op,k,L):return '((_ '+op+' '+str(k)+') '+' '.join(L)+')'
def eq(k,L):return '(and '+card('at-most',k,L)+' '+card('at-least',k,L)+')'
a=['(set-logic QF_FD)','(set-option :timeout %d)'%ms,'(set-option :random-seed 123)']+['(declare-const '+x+' Bool)' for x in sorted(set(X.values())|set(Y.values())|set(H.values()))]
for i in range(4):
 for b in it.product(range(q),repeat=3):
  if b!=rep(b):continue
  y=Y[i,b];L=[X[b[:i]+(v,)+b[i:]] for v in range(q)];a+=['(assert (= '+y+' (or '+' '.join(L)+')))','(assert '+card('at-most',1,L)+')']
for i,j in pairs:
 for b,c in it.product(range(q),repeat=2):
  if (b,c)!=rep((b,c)):continue
  h=H[i,j,b,c];L=[X[x] for x in W if x[i]==b and x[j]==c];a.append('(assert (ite '+h+' '+eq(m,L)+' '+eq(1,L)+'))')
 a.append('(assert '+eq((N-36)//2//order,sorted({H[i,j,b,c] for b,c in it.product(range(q),repeat=2)}))+')')
for x in W:
 if x!=rep(x):continue
 L=[Y[i,x[:i]+x[i+1:]] for i in range(4)]
 for T in it.combinations(L,3):a.append('(assert (or '+X[x]+' '+' '.join('(not '+y+')' for y in T)+'))')
 for i in range(4):
  hs=[H[j,k,x[j],x[k]] for j,k in pairs if i not in (j,k)];a.append('(assert (or (not '+X[x]+') '+' '.join('(not '+h+')' for h in hs)+'))')
a+=['(assert '+X[0,0,0,0]+')','(assert '+H[0,1,0,0]+')','(assert '+eq(N//order,sorted(set(X.values())))+')','(check-sat)']
z=C.CDLL('libz3.so.4'); P=C.c_void_p; S=C.c_char_p
def bind(n,r,*a):
 f=getattr(z,n);f.restype=r;f.argtypes=a;return f
cfg=bind('Z3_mk_config',P)();ctx=bind('Z3_mk_context',P,P)(cfg);run=bind('Z3_eval_smtlib2_string',S,P,S)
t=time.monotonic();res=run(ctx,'\n'.join(a).encode()).decode().strip();print('ORBIT_RESULT q=6 m=3 N',N,'shift',shift,'timeout_ms',ms,'result',repr(res),'seconds',round(time.monotonic()-t,3),flush=True)
if res=='sat':
 V=sorted(set(X.values()));values=dict(re.findall(r'\((x\d+) (true|false)\)',run(ctx,('(get-value ('+' '.join(V)+'))').encode()).decode()));assert len(values)==len(V)
 sol=[x for x in W if values[X[x]]=='true'];assert len(sol)==N;show(sol,q,m)
elif res=='unknown':print('REASON',run(ctx,b'(get-info :reason-unknown)').decode().strip())
```

### `slice_check.py`

```python
# Additional necessary slice test for N=62, q=6,m=3 (not a new global model).
import itertools as it,ctypes as C,time
q=6;W=list(it.product(range(q),repeat=3)); X={x:'x'+''.join(map(str,x)) for x in W}
def card(op,k,L):return '((_ '+op+' '+str(k)+') '+' '.join(L)+')'
def eq(k,L):return '(and '+card('at-most',k,L)+' '+card('at-least',k,L)+')'
a=['(set-logic QF_FD)','(set-option :timeout 10000)']+['(declare-const '+x+' Bool)' for x in X.values()];Y={}
for i in range(3):
 for b in range(q):a.append('(assert '+eq(3 if b<3 else 1,[X[x] for x in W if x[i]==b])+')')
 for b in it.product(range(q),repeat=2):
  y='y%d_%d%d'%(i,*b);Y[i,b]=y;a.append('(declare-const '+y+' Bool)');L=[X[b[:i]+(v,)+b[i:]] for v in range(q)];a+=['(assert (= '+y+' (or '+' '.join(L)+')))','(assert '+card('at-most',1,L)+')']
for x in W:
 L=[Y[i,x[:i]+x[i+1:]] for i in range(3)];a.append('(assert (or '+X[x]+' '+' '.join('(not '+y+')' for y in L)+'))')
 if sum(v<3 for v in x)<2:a.append('(assert (not '+X[x]+'))')
a.append('(assert '+eq(3,[X[x] for x in W if all(v<3 for v in x)])+')');a.append('(check-sat)')
z=C.CDLL('libz3.so.4'); P=C.c_void_p; S=C.c_char_p
def bind(n,r,*a):
 f=getattr(z,n);f.restype=r;f.argtypes=a;return f
cfg=bind('Z3_mk_config',P)();ctx=bind('Z3_mk_context',P,P)(cfg);run=bind('Z3_eval_smtlib2_string',S,P,S)
t=time.monotonic();res=run(ctx,'\n'.join(a).encode()).decode().strip();print('slice N=12 h=3 exactly 3 triangle points timeout_ms=10000',res,'seconds',round(time.monotonic()-t,3))
if res=='sat':
 import re
 values=dict(re.findall(r'\((x\d+) (true|false)\)',run(ctx,('(get-value ('+' '.join(X.values())+'))').encode()).decode()));print('WORDS',' '.join(k[1:] for k,v in values.items() if v=='true'))
```

### `test_z3.py`

```python
import ctypes as C
z=C.CDLL('libz3.so.4')
def bind(n,r,*a):
 f=getattr(z,n);f.restype=r;f.argtypes=a;return f
P=C.c_void_p; S=C.c_char_p; I=C.c_int
cfg=bind('Z3_mk_config',P)(); ctx=bind('Z3_mk_context',P,P)(cfg)
run=bind('Z3_eval_smtlib2_string',S,P,S)
print(run(ctx,b'(set-logic QF_FD)(declare-const x Bool)(declare-const y Bool)(assert ((_ at-most 1) x y))(assert x)(check-sat)(get-value (x y))').decode())
```

## Anhang D — unveränderte Rohausgaben

### `console_oa_sat_raw.txt`

```text
SAT_RESULT 4 2 32 timeout_ms 5000 result 'sat' seconds 0.145
CHECK 4 2 N 32 face_hist [(2, 96)] line_hist [(0, 128), (1, 128)] empty_types [(0, 32), (2, 192)] celltypes [(2, 192)] heavy_by_fixed_pair [16, 16, 16, 16, 16, 16] point_degrees [(6, 32)]
L1 True L2 True L3 True L4 True bad_cells []
WORDS 0000 0011 0103 0122 0221 0230 0312 0333 1002 1013 1101 1120 1223 1232 1310 1331 2020 2033 2111 2132 2203 2210 2302 2321 3022 3031 3113 3130 3201 3212 3300 3323
SAT_RESULT 5 2 25 timeout_ms 5000 result 'sat' seconds 0.474
CHECK 5 2 N 25 face_hist [(1, 150)] line_hist [(0, 400), (1, 100)] empty_types [(0, 200), (1, 400)] celltypes [] heavy_by_fixed_pair [0, 0, 0, 0, 0, 0] point_degrees [(0, 25)]
L1 True L2 True L3 True L4 True bad_cells []
WORDS 0000 0111 0222 0333 0444 1021 1104 1230 1342 1413 2034 2123 2241 2310 2402 3012 3140 3203 3324 3431 4043 4132 4214 4301 4420
```

### `console_smoke_raw.txt`

```text
sat
((x true)
 (y false))
```

### `control_raw.txt`

```text
PYTHON 3.13.5 (main, Jul 15 2026, 20:25:40) [GCC 14.2.0]
CHECK 4 None N 19 face_hist [(1, 78), (2, 18)] line_hist [(0, 180), (1, 76)] empty_types [(0, 45), (1, 156), (2, 36)] celltypes [(2, 36)] heavy_by_fixed_pair [3, 3, 3, 3, 3, 3] point_degrees [(0, 2), (1, 4), (2, 8), (3, 4), (4, 1)]
L1 True L2 True L3 True L4 True bad_cells []
q4 OA
CHECK 4 2 N 16 face_hist [(1, 96)] line_hist [(0, 192), (1, 64)] empty_types [(0, 48), (1, 192)] celltypes [] heavy_by_fixed_pair [0, 0, 0, 0, 0, 0] point_degrees [(0, 16)]
L1 True L2 True L3 True L4 True bad_cells []
WORDS 0000 0112 0223 0331 1011 1103 1232 1320 2022 2130 2201 2313 3033 3121 3210 3302
q4 maximum construction
CHECK 4 2 N 32 face_hist [(2, 96)] line_hist [(0, 128), (1, 128)] empty_types [(0, 32), (2, 192)] celltypes [(2, 192)] heavy_by_fixed_pair [16, 16, 16, 16, 16, 16] point_degrees [(6, 32)]
L1 True L2 True L3 True L4 True bad_cells []
WORDS 0000 0031 0110 0121 0212 0223 0302 0333 1011 1020 1101 1130 1203 1232 1313 1322 2012 2023 2102 2133 2200 2231 2310 2321 3003 3032 3113 3122 3211 3220 3301 3330
q5 OA
CHECK 5 2 N 25 face_hist [(1, 150)] line_hist [(0, 400), (1, 100)] empty_types [(0, 200), (1, 400)] celltypes [] heavy_by_fixed_pair [0, 0, 0, 0, 0, 0] point_degrees [(0, 25)]
L1 True L2 True L3 True L4 True bad_cells []
WORDS 0000 0112 0224 0331 0443 1011 1123 1230 1342 1404 2022 2134 2241 2303 2410 3033 3140 3202 3314 3421 4044 4101 4213 4320 4432
```

### `mols6_raw.txt`

```text
reduced_squares 9408
transversal_total 64512
with_transversals 7308
cover_nodes 9432
with_orthogonal_mate 0
```

### `orbit54_2.txt`

```text
ORBIT_RESULT q=6 m=3 N 54 shift 2 timeout_ms 22000 result 'unknown' seconds 22.022
REASON (:reason-unknown "timeout")
```

### `orbit56_3.txt`

```text
ORBIT_RESULT q=6 m=3 N 56 shift 3 timeout_ms 22000 result 'unknown' seconds 22.056
REASON (:reason-unknown "timeout")
```

### `orbit60_1.txt`

```text
ORBIT_RESULT q=6 m=3 N 60 shift 1 timeout_ms 22000 result 'unknown' seconds 22.009
REASON (:reason-unknown "timeout")
```

### `orbit60_2.txt`

```text
ORBIT_RESULT q=6 m=3 N 60 shift 2 timeout_ms 22000 result 'unknown' seconds 22.019
REASON (:reason-unknown "timeout")
```

### `q5_construct_raw.txt`

```text
q5 maximum construction
CHECK 5 2 N 50 face_hist [(2, 150)] line_hist [(0, 300), (1, 200)] empty_types [(0, 75), (1, 200), (2, 300)] celltypes [(2, 300)] heavy_by_fixed_pair [25, 25, 25, 25, 25, 25] point_degrees [(6, 50)]
L1 True L2 True L3 True L4 True bad_cells []
WORDS 0000 0013 0112 0120 0224 0232 0331 0344 0401 0443 1011 1024 1123 1131 1230 1243 1300 1342 1404 1412 2022 2030 2134 2142 2204 2241 2303 2311 2410 2423 3033 3041 3103 3140 3202 3210 3314 3322 3421 3434 4002 4044 4101 4114 4213 4221 4320 4333 4432 4440
```

### `q5max_raw.txt`

```text
SAT_RESULT 5 2 65 timeout_ms 45000 result 'unsat' seconds 0.297
```

### `q6m2_N37.txt`

```text
SAT_RESULT 6 2 37 timeout_ms 12000 result 'unknown' seconds 12.03
REASON (:reason-unknown "timeout")
```

### `q6m2_N72.txt`

```text
SAT_RESULT 6 2 72 timeout_ms 12000 result 'unknown' seconds 12.024
REASON (:reason-unknown "timeout")
```

### `q6m2_near0_37.txt`

```text
SAT_RESULT 6 2 37 timeout_ms 20000 restriction near0 result 'sat' seconds 13.1
CHECK 6 2 N 37 face_hist [(1, 210), (2, 6)] line_hist [(0, 716), (1, 148)] empty_types [(0, 531), (1, 716), (2, 12)] celltypes [(2, 12)] heavy_by_fixed_pair [1, 1, 1, 1, 1, 1] point_degrees [(0, 27), (1, 9), (3, 1)]
L1 True L2 True L3 True L4 True bad_cells []
WORDS 0012 0051 0143 0204 0320 0405 0530 1000 1111 1222 1333 1444 1555 2025 2100 2213 2354 2432 2541 3003 3135 3250 3342 3421 3514 4034 4152 4245 4301 4410 4523 5040 5124 5231 5315 5453 5502
```

### `q6m2_near1_37.txt`

```text
SAT_RESULT 6 2 37 timeout_ms 20000 restriction near1 result 'sat' seconds 3.985
CHECK 6 2 N 37 face_hist [(1, 210), (2, 6)] line_hist [(0, 716), (1, 148)] empty_types [(0, 531), (1, 716), (2, 12)] celltypes [(2, 12)] heavy_by_fixed_pair [1, 1, 1, 1, 1, 1] point_degrees [(0, 27), (1, 9), (3, 1)]
L1 True L2 True L3 True L4 True bad_cells []
WORDS 0015 0032 0103 0201 0341 0450 0524 1000 1111 1222 1333 1444 1555 2043 2120 2235 2354 2412 2501 3021 3134 3253 3310 3405 3542 4051 4145 4214 4302 4423 4530 5004 5152 5240 5325 5431 5513
```

### `q6m2_near2_37.txt`

```text
SAT_RESULT 6 2 37 timeout_ms 15000 restriction near2 result 'unknown' seconds 15.022
REASON (:reason-unknown "timeout")
```

### `q6m2_oa538.txt`

```text
SAT_RESULT 6 2 38 timeout_ms 12000 restriction oa5 result 'unsat' seconds 1.453
```

### `q6m2_oa546.txt`

```text
SAT_RESULT 6 2 46 timeout_ms 18000 restriction oa5 result 'sat' seconds 1.441
CHECK 6 2 N 46 face_hist [(1, 156), (2, 60)] line_hist [(0, 680), (1, 184)] empty_types [(0, 450), (1, 680), (2, 120)] celltypes [(2, 120)] heavy_by_fixed_pair [10, 10, 10, 10, 10, 10] point_degrees [(0, 1), (1, 8), (2, 15), (3, 11), (4, 7), (5, 3), (6, 1)]
L1 True L2 True L3 True L4 True bad_cells []
WORDS 0000 0112 0155 0224 0331 0443 0520 1011 1123 1145 1230 1254 1342 1404 1535 2022 2035 2134 2241 2303 2354 2410 2552 3033 3140 3202 3251 3314 3421 3505 4044 4101 4122 4213 4320 4415 4432 4541 4553 5042 5050 5131 5225 5305 5453 5514
```

### `q6m2_ternary54.txt`

```text
SAT_RESULT 6 2 54 timeout_ms 18000 restriction ternary2 result 'sat' seconds 0.914
CHECK 6 2 N 54 face_hist [(1, 108), (2, 108)] line_hist [(0, 648), (1, 216)] empty_types [(0, 378), (1, 648), (2, 216)] celltypes [(2, 216)] heavy_by_fixed_pair [18, 18, 18, 18, 18, 18] point_degrees [(2, 5), (3, 12), (4, 19), (5, 14), (6, 4)]
L1 True L2 True L3 True L4 True bad_cells []
WORDS 0040 0145 0201 0303 0330 0412 0455 0524 1054 1123 1150 1215 1242 1341 1433 1505 1532 2005 2052 2134 2141 2243 2325 2332 2401 2414 2513 2520 3000 3033 3152 3224 3251 3310 3343 3425 3531 4011 4103 4202 4235 4321 4354 4450 4545 5022 5104 5111 5210 5302 5355 5431 5444 5553
```

### `q6m2_ternary68.txt`

```text
SAT_RESULT 6 2 68 timeout_ms 12000 restriction ternary2 result 'sat' seconds 0.789
CHECK 6 2 N 68 face_hist [(1, 24), (2, 192)] line_hist [(0, 592), (1, 272)] empty_types [(0, 252), (1, 592), (2, 384)] celltypes [(2, 384)] heavy_by_fixed_pair [32, 32, 32, 32, 32, 32] point_degrees [(4, 3), (5, 18), (6, 47)]
L1 True L2 True L3 True L4 True bad_cells []
WORDS 0000 0043 0115 0142 0234 0251 0310 0333 0422 0455 0504 0521 1021 1054 1103 1120 1235 1242 1311 1344 1433 1450 1502 1515 2002 2025 2111 2210 2223 2332 2355 2404 2431 2543 3013 3030 3125 3152 3201 3224 3303 3340 3412 3445 3531 3554 4014 4041 4130 4153 4212 4324 4351 4400 4423 4545 5035 5052 5101 5134 5240 5253 5305 5322 5414 5441 5513 5520
```

### `q6m2_ternary72.txt`

```text
SAT_RESULT 6 2 72 timeout_ms 12000 restriction ternary2 result 'sat' seconds 0.738
CHECK 6 2 N 72 face_hist [(2, 216)] line_hist [(0, 576), (1, 288)] empty_types [(0, 216), (1, 576), (2, 432)] celltypes [(2, 432)] heavy_by_fixed_pair [36, 36, 36, 36, 36, 36] point_degrees [(6, 72)]
L1 True L2 True L3 True L4 True bad_cells []
WORDS 0003 0010 0145 0152 0224 0251 0333 0340 0415 0422 0501 0534 1021 1044 1103 1120 1215 1242 1311 1354 1430 1453 1505 1532 2002 2035 2114 2141 2213 2250 2325 2352 2404 2431 2523 2540 3030 3043 3112 3125 3204 3231 3300 3313 3442 3455 3521 3554 4014 4051 4133 4150 4202 4235 4324 4341 4400 4423 4512 4545 5022 5055 5101 5134 5220 5243 5305 5332 5411 5444 5510 5553
```

### `q6m2max_raw.txt`

```text
SAT_RESULT 6 2 96 timeout_ms 45000 result 'unsat' seconds 0.716
```

### `q6m2min_raw.txt`

```text
```

### `q6m3_N38.txt`

```text
SAT_RESULT 6 3 38 timeout_ms 12000 result 'unknown' seconds 12.034
REASON (:reason-unknown "timeout")
```

### `q6m3_N48.txt`

```text
SAT_RESULT 6 3 48 timeout_ms 18000 restriction none result 'sat' seconds 14.913
CHECK 6 3 N 48 face_hist [(1, 180), (3, 36)] line_hist [(0, 672), (1, 192)] empty_types [(0, 504), (1, 528), (2, 216)] celltypes [(2, 216)] heavy_by_fixed_pair [6, 6, 6, 6, 6, 6] point_degrees [(1, 6), (2, 26), (3, 14), (4, 2)]
L1 True L2 True L3 True L4 True bad_cells []
WORDS 0000 0011 0022 0103 0255 0334 0404 0544 1024 1110 1133 1155 1200 1321 1420 1542 2052 2141 2213 2221 2234 2300 2451 2555 3054 3132 3202 3315 3412 3513 3521 3540 4013 4025 4050 4134 4205 4342 4435 4531 5014 5030 5042 5123 5245 5353 5443 5501
```

### `q6m3_N50.txt`

```text
SAT_RESULT 6 3 50 timeout_ms 24000 restriction none result 'unknown' seconds 24.036
REASON (:reason-unknown "timeout")
```

### `q6m3_N52.txt`

```text
SAT_RESULT 6 3 52 timeout_ms 22000 restriction none result 'unknown' seconds 22.054
REASON (:reason-unknown "timeout")
```

### `q6m3_N54.txt`

```text
SAT_RESULT 6 3 54 timeout_ms 24000 restriction none result 'unknown' seconds 24.034
REASON (:reason-unknown "timeout")
```

### `q6m3_N56.txt`

```text
SAT_RESULT 6 3 56 timeout_ms 25000 restriction none result 'unknown' seconds 25.053
REASON (:reason-unknown "timeout")
```

### `q6m3_N58.txt`

```text
SAT_RESULT 6 3 58 timeout_ms 25000 restriction none result 'unknown' seconds 25.041
REASON (:reason-unknown "timeout")
```

### `q6m3_N60.txt`

```text
SAT_RESULT 6 3 60 timeout_ms 12000 restriction none result 'unknown' seconds 12.025
REASON (:reason-unknown "timeout")
```

### `q6m3_N64.txt`

```text
SAT_RESULT 6 3 64 timeout_ms 12000 result 'unknown' seconds 12.024
REASON (:reason-unknown "timeout")
```

### `q6m3_h12_60.txt`

```text
SAT_RESULT 6 3 60 timeout_ms 25000 restriction h12 result 'unknown' seconds 25.033
REASON (:reason-unknown "timeout")
```

### `q6m3_h13_62.txt`

```text
SAT_RESULT 6 3 62 timeout_ms 25000 restriction h13 result 'unknown' seconds 25.039
REASON (:reason-unknown "timeout")
```

### `q6m3_h13light62.txt`

```text
SAT_RESULT 6 3 62 timeout_ms 24000 restriction h13light result 'unknown' seconds 24.057
REASON (:reason-unknown "timeout")
```

### `q6m3_h2_0.txt`

```text
SAT_RESULT 6 3 40 timeout_ms 16000 restriction h2_0 result 'unsat' seconds 3.39
```

### `q6m3_h2_1.txt`

```text
SAT_RESULT 6 3 40 timeout_ms 16000 restriction h2_1 result 'unsat' seconds 3.92
```

### `q6m3_h2_2.txt`

```text
SAT_RESULT 6 3 40 timeout_ms 16000 restriction h2_2 result 'unsat' seconds 3.317
```

### `q6m3_h2_3.txt`

```text
SAT_RESULT 6 3 40 timeout_ms 16000 restriction h2_3 result 'sat' seconds 9.853
CHECK 6 3 N 40 face_hist [(1, 204), (3, 12)] line_hist [(0, 704), (1, 160)] empty_types [(0, 528), (1, 656), (2, 72)] celltypes [(2, 72)] heavy_by_fixed_pair [2, 2, 2, 2, 2, 2] point_degrees [(0, 16), (1, 12), (2, 12)]
L1 True L2 True L3 True L4 True bad_cells []
WORDS 0012 0030 0054 0120 0205 0343 0401 0500 1021 1103 1131 1145 1211 1310 1452 1514 2001 2110 2222 2355 2444 2533 3013 3102 3240 3324 3435 3551 4041 4104 4253 4332 4410 4525 5015 5150 5234 5301 5423 5542
```

### `q6m3_h2_4.txt`

```text
SAT_RESULT 6 3 40 timeout_ms 16000 restriction h2_4 result 'unsat' seconds 2.988
```

### `q6m3_h2_5.txt`

```text
SAT_RESULT 6 3 40 timeout_ms 16000 restriction h2_5 result 'unsat' seconds 4.059
```

### `q6m3_near2_38.txt`

```text
SAT_RESULT 6 3 38 timeout_ms 15000 restriction near2 result 'unsat' seconds 2.041
```

### `q6m3_oa548.txt`

```text
SAT_RESULT 6 3 48 timeout_ms 18000 restriction oa5 result 'unsat' seconds 2.104
```

### `q6m3_sym1_60.txt`

```text
SAT_RESULT 6 3 60 timeout_ms 16000 restriction sym1 result 'unknown' seconds 16.037
REASON (:reason-unknown "timeout")
```

### `q6m3_sym2_60.txt`

```text
SAT_RESULT 6 3 60 timeout_ms 16000 restriction sym2 result 'unknown' seconds 16.035
REASON (:reason-unknown "timeout")
```

### `q6m3_sym3_58.txt`

```text
SAT_RESULT 6 3 58 timeout_ms 16000 restriction sym3 result 'unknown' seconds 16.036
REASON (:reason-unknown "timeout")
```

### `q6m3_sym3_60.txt`

```text
SAT_RESULT 6 3 60 timeout_ms 16000 restriction sym3 result 'unknown' seconds 16.052
REASON (:reason-unknown "timeout")
```

### `q6m3_ternary3_40.txt`

```text
SAT_RESULT 6 3 40 timeout_ms 20000 restriction ternary3 result 'unknown' seconds 20.036
REASON (:reason-unknown "timeout")
```

### `q6m3_ternary3_60.txt`

```text
SAT_RESULT 6 3 60 timeout_ms 20000 restriction ternary3 result 'unsat' seconds 3.277
```

### `q6m3_ternary3_62.txt`

```text
SAT_RESULT 6 3 62 timeout_ms 20000 restriction ternary3 result 'unsat' seconds 2.759
```

### `q6m3_ternary3_64.txt`

```text
SAT_RESULT 6 3 64 timeout_ms 15000 restriction ternary3 result 'unsat' seconds 1.985
```

### `q6m3_ternary64.txt`

```text
SAT_RESULT 6 3 64 timeout_ms 15000 restriction ternary2 result 'unsat' seconds 1.172
```

### `q6m3max_raw.txt`

```text
```

### `q6m3min_raw.txt`

```text
```

### `slice_raw.txt`

```text
slice N=12 h=3 exactly 3 triangle points timeout_ms=10000 sat seconds 0.029
WORDS 001 014 042 103 115 122 210 231 252 320 400 521
```
