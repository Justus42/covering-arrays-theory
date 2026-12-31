# Stärke 5, Ordnung 49 – der 15er-Dicksonrest über drei harmonische Pencilzentren

**Ergebnis zuerst:** Weg (b) trägt. Der in Nachtrag 400 §4.3 isolierte 15er-K-Block mit mindestens zwölf nichtpassenden Dickson-Sternen ist unmöglich. Tatsächlich besitzt **jeder 15er-Bogen in PG(2,49) höchstens drei harmonische Pencilzentren** der Art, die der maximale Dickson-Drittträgertreffer erzwingt. Die vollständige Dreiachsenrechnung liefert nur acht normierte, verankerte positive Blätter mit drei solchen Zentren, keines mit vier. Eine zweite, anders aufgebaute Rechnung liefert exakt dieselben acht Blätter. Der Prüfaufwand ist klein (wenige Millionen elementare Matching-Knoten, keine Kappenregister).

Damit genügt in einem System lauter halbierter André-Sterne bereits der aus DD12 stammende kompatible 13-Nachbar-Anfang für volle Starrheit. Eine Erhöhung der Anfangsschwelle auf 14 gemeinsame Nachbarn ist nicht mehr nötig. **Die Existenz des Anfangs ist weiterhin offen** (Paley-Relaxierung aus Nachtrag 400). Für gemischte Systeme verschärft sich die Restform: Bei maximalem Block b=15 müssten wenigstens elf seiner Sterne niedrig gewechselt und über den kleinen alternativen K-Träger passend sein; nicht wenigstens zwölf Dickson-Drittträger.

| Ergebnis | Belegart | Geltungsbereich / offene Teile |
|---|---|---|
| Satz HP: Maximaler Dickson-Drittträgertreffer 14 ist eine projektive Kopie von {0,∞}∪μ₁₂ in der K-induzierten Pencil | H/N, Ü (S3⁺) | p=7, echte André-/Dickson-Normalform, nichtpassender Träger |
| Satz H15: Ein 15er-K-Bogen hat höchstens drei HP-Zentren | H/N | alle 15er-Bögen in PG(2,49); vollständige kleine Dreiachsengauge, 2 unabhängige Programme |
| Schärfe und Zusatz | N | acht normierte verankerte Blätter mit genau 3 HP-Zentren; keines mit 4; Achsen vermeiden die anderen HP-Zentren; kein ganzes 49er-System |
| **Der b=15-Rest aus Nachtrag 400 §4.3 fällt** | H/N/Ü | Systeme lauter halbierter André-Sterne; ab kompatiblem 13-Nachbar-Anfang volle Starrheit |
| B15-MIX | H/Ü/N | jeder 15er-Block in einem André-System hat ≥12 passende Sterne; mindestens 11 niedrig-alt, höchstens ein hoch-passender Stern; kein niedrig-dominant passender Stern |
| Neue bedingte Abschlüsse | H/Ü/N | ein K-Block b≥15 mit niedrig-dominant passendem Stern genügt; bei ≤10 niedrigen Sternen genügt jeder K-Block b≥15 |
| Allgemeiner Ausschluss ohne kompatiblen Anfang | V | nicht erreicht; keine neue Behauptung über die Paley-Relaxierung oder andere Ebenen |

H = hergeleitet, N = nachgerechnet, Ü = übernommen, V = vermutet. Die Rechnungen sind eigene exakte Prüfungen; eine Fremdgegenlese der neuen Aussagen steht aus. Kein Lean-Lauf, keine Änderung am Repo.

**Lesestand:** [Merge #916](https://github.com/Justus42/covering-arrays-theory/pull/916), [4c9905dd62df3137d5edc5a0621d4f3a6f57d39d](https://github.com/Justus42/covering-arrays-theory/commit/4c9905dd62df3137d5edc5a0621d4f3a6f57d39d), 31.12.2026 09:55:23 UTC, vor Beginn kontrolliert. Eingänge: [STAERKE5_ANDRE3_DOT.md](https://github.com/Justus42/covering-arrays-theory/blob/4c9905dd62df3137d5edc5a0621d4f3a6f57d39d/docs/fernziel/STAERKE5_ANDRE3_DOT.md), insbesondere §§2,4,5 (Nachtrag 400, C), [STAERKE5_REGULAERE_DICHTE_DOT.md](https://github.com/Justus42/covering-arrays-theory/blob/4c9905dd62df3137d5edc5a0621d4f3a6f57d39d/docs/fernziel/STAERKE5_REGULAERE_DICHTE_DOT.md) (D2,R⁺) und [STAERKE5_REGULAERE_ACHSEN_DOT.md](https://github.com/Justus42/covering-arrays-theory/blob/4c9905dd62df3137d5edc5a0621d4f3a6f57d39d/docs/fernziel/STAERKE5_REGULAERE_ACHSEN_DOT.md) (KQ,AB). Nr. 454 ist nach #915 B; die neuen Sätze von Nachtrag 400 werden hier ausdrücklich als noch gegenzulesende Eingänge geführt, nicht als B ausgegeben. (M3) wird nicht verwendet.

## 1. Was der 14-Treffer wirklich geometrisch bedeutet [H]

Arbeite wie Nachtrag 400 in V=F₇⁶ mit 49 Zweiräumen L_i, jede Dreiersumme direkt (DD). Ein globaler Körperblock B bezüglich K=F₄₉ ist ein Bogen in PG(2,K). Im Quotienten eines Blockpunkts i liefert der Block b−1 verschiedene K-Linien einer regulären Spreizung R. Der Stern i wird passend genannt, wenn R einer seiner beiden wirklichen André-Träger ist.

Bei b=15 und nichtpassendem i gilt nach S3⁺: Die 14 sichtbaren Blocklinien sind genau der maximale Drittträgertreffer in einer Dickson-Halbierung. Es gibt keine zusätzlichen K-Linien in diesem Stern, und die beiden gemeinsamen Achsen sind Blockrichtungen. Wir benötigen die genaue Struktur der 14 Linien in **R-Koordinaten**, nicht in den ursprünglichen André-Koordinaten.

### Satz HP (harmonischer Pencil)

Sei S eine André-Spreizung der Ordnung 49, R ihr nichtpassender regulärer Drittträger mit |R∩S|=14. Identifiziert man R als PG(1,K), so ist R∩S eine projektive Kopie von

    H = {0,∞} ∪ {z∈K*: z¹²=1}.

**Herleitung.** In den ursprünglichen K₀=F₄₉-Koordinaten haben die beiden André-Träger R₀,R₁ die gemeinsame Achsenform x=0, y=0 mit Graphen y=cx bzw. y=c bar(x). Wähle θ²=η∈F₇* nonsquare. Ihre Feldgeneratoren sind A₀=diag(θ,θ) und A₁=diag(θ,−θ), wobei die Einträge als Multiplikationsoperatoren in K₀ zu verstehen sind.

Aus S3⁺ und seiner Herleitung (§2 in Nachtrag 400) folgt für einen maximalen Drittträger: Beide regulären Schnitte mit R₀ und R₁ haben je acht Komponenten, enthalten die zwei gemeinsamen Achsen, und ihre Vereinigung von 14 Komponenten liegt vollständig in S. Andernfalls wäre 14 unerreichbar. Der normierte Generator T der Körperstruktur R hat die Form

    T=diag(b₁,b₂) F₀,    Norm(b₁)=Norm(b₂)=η,

mit komponentenweiser K₀-Konjugation F₀. Insbesondere T²=ηI und T A_d=−A_d T für d=0,1. Das folgt direkt aus bar(θ)=−θ.

Wechsle nun auf R-Koordinaten K (T wirkt als Multiplikation mit einer Wurzel √η). Die beiden gemeinsamen Achsen bleiben K-Linien und können auf 0,∞ normiert werden. Da A₀ und A₁ mit T antikommutieren, sind sie K-antilinear. Da beide die Achsen invariant lassen und A₁ auf einer der beiden Achsen genau das negative A₀ ist, erhalten wir in diesen Koordinaten

    A₀=diag(c₁,c₂) F,  A₁=diag(c₁,−c₂) F,

mit F der K-Konjugation; c₁,c₂ sind nichtnullig. (Welches Vorzeichen auf welcher Achse liegt, ändert nichts.)

Die endlichen, von null verschiedenen K-Graphen y=zx liegen in R₀ bzw. R₁ genau dann, wenn

    z/bar(z)= c₂/c₁   bzw.    z/bar(z)= −c₂/c₁.

Beide Gleichungen haben eine F₇*-Nebenklasse als Lösung. Sei z₀ eine Lösung der ersten, z₁ der zweiten. Dann (z₁/z₀)/bar(z₁/z₀)=−1; also z₁/z₀ ist ein nichtnulliger spurfreier Skalar. Damit ist die Vereinigung der Lösungen

    z₀ (F₇* ∪ √η F₇*) = z₀ μ₁₂.

Denn die beiden disjunkten Teilmengen haben je sechs Elemente und (√η)¹²=η⁶=1. Nach Skalierung mit z₀⁻¹ ergibt sich H, zusammen mit den gemeinsamen Achsen. Fertig.

Diese Eigenschaft ist stärker als „Vereinigung zweier Baer-Teilgeraden mit denselben zwei Achsen“: Die beiden Nichtachsenmultiplikatoren unterscheiden sich gerade um eine spurfreie Richtung. Die harmonische Lage ist zwingend, sonst wäre der folgende Penciltest nicht zulässig.

**Literalrechnung [N].** normalforms.py konstruiert unabhängig von der Gleichungsrechnung beide Dickson-Normmuster (Quadrate/Nichtquadrate) als tatsächliche 50 F₇-Zweiraumkomponenten in F₇⁴. Für alle 8² Paare b₁,b₂ mit Norm=3 konstruiert es R mit den Achsenbasen (1,b_i) und vergleicht die Vektormengen der 50 Komponenten. Alle beteiligten Spreizungen partitionieren die 2400 Nichtnullvektoren. Unter den 128 Fällen ergeben sich 64 Schnitte der Größe 2 und 64 der Größe 14, sämtliche 14er-Schnitte sind in R-Koordinaten skaliert genau H. Es handelt sich nicht um fiktive Richtungsfarben.

Gegenprobe: Die 14 Punkte {0,∞}∪F₇*∪(1+θ)F₇* sind ebenfalls die Vereinigung zweier Baer-Teilgeraden mit zwei gemeinsamen Achsen, aber nicht projektiv äquivalent zu H. Der Prüfer kontrolliert das direkt gegen die gesamte kleine Menge der 4900 HP-Pencils; die Harmonieannahme kann also nicht beliebig gelockert werden.

## 2. Satz H15: höchstens drei harmonische Pencilzentren [H/N]

Nenne einen Punkt i eines 15er-Bogens B in PG(2,K) **HP-Zentrum**, wenn die 14 Sekantenrichtungen von i zu den anderen Punkten eine projektive Kopie von H sind. Nach HP ist jeder nichtpassende Stern in einem 15er-K-Block eines André-Systems ein solches Zentrum.

Satz H15: Bei K=F₄₉ besitzt B höchstens drei HP-Zentren. Die Schranke ist für die bloße Bogengeometrie scharf. Das ist eine endliche, vollständige Dreiachsengauge, keine Aussage aufgrund zufälliger Kappen.

### 2.1 Verlustfreie Markierung [H]

Angenommen, es gibt mindestens drei HP-Zentren. Wähle zwei als i,j und ein drittes als k. Jede dieser drei Linien ist eine K-Linie im gemeinsamen V. Da B ein Bogen ist, sind i,j,k nichtkollinear. Sende i,j auf (1,0,0),(0,1,0), also auf zwei Punkte der Ferngeraden. Alle übrigen 13 Punkte haben affine Koordinaten (a,b,1), alle a verschieden, alle b verschieden (keine drei kollinear mit einem der beiden Ferngeradenpunkte).

Die Pencilrichtungen von i sind b, zu j kommt ∞ hinzu. Analog sind die von j durch die a-Koordinate gegeben. Beide 14er-Pencils sind HP-Sets mit enthaltenem ∞. Bis auf affine Koordinatenänderung besitzen sie je nur zwei Formen. In der Standardform H sind die möglichen Urbilder des ∞-Punkts entweder eine der beiden Achsen oder einer der zwölf Nichtachsenpunkte. Multiplikation mit μ₁₂ ist auf Nichtachsen transitiv; Inversion vertauscht die beiden Achsen. Deshalb kann ∞ entweder Urbild ∞ oder Urbild 1 haben. Nach einer projektiven Abbildung 1↦∞ (z↦1/(z−1)) ergibt sich

    L0 = H ∖ {∞},
    L1 = {1/(z−1): z∈H∖{1}},  mit Bild(∞)=0.

Beide sind 13-elementige Mengen in K. Die Normalisierung der a- und der b-Koordinate kann unabhängig durch die affine Transformation (a,b)↦(u a+v,w b+t) mit u,w≠0 vorgenommen werden; sie erhält i,j und alle kollinearen Inzidenzen. Also gibt es vier (geordnete) Listentypen Lr,Ls, r,s∈{0,1}. Jeder Bogen ist in mindestens einem solchen Chart vertreten.

Der dritte ausgewählte HP-Punkt k=(a₀,b₀,1) ist eines der 13² Rasterfelder. Die Richtungen von k zu i,j sind 0,∞; die zwölf übrigen sind

    z=(b−b₀)/(a−a₀).

Wegen Verschiedenheit beider Koordinaten liegen diese in K*. Die vollständige HP-Pencil bei k ist eine Projektivkopie von H mit 0,∞. Alle solche Möglichkeiten entstehen durch Wahl verschiedener a,b∈H als Urbilder von 0,∞ und einer Skalierung c∈K*:

    z ↦ c (z−a)/(z−b),

mit den üblichen ∞-Konventionen. Dies sind höchstens 14·13·48 Rohbilder; dedupliziert genau 364 verschiedene Mengen. Die folgende Rechnung nimmt die vollständige Menge, nicht einen ausgesuchten Ausschnitt.

Somit ist jeder 15er-Bogen mit mindestens drei HP-Zentren erfasst durch:

* vier Listentypen;
* je 169 Wahlen der dritten Verankerung;
* je 364 HP-Pencils bei der dritten Verankerung;
* einen perfekten Matching der übrigen 12 a-Werte mit den übrigen 12 b-Werten, wobei die Richtungsbedingung in der dritten Pencil gilt;
* den literal erzwungenen Ausschluss kollinearer Dreier unter den endlichen Punkten.

Die Zahl der Vorinstanzen beträgt nur 4·169·364 = 246.064. Es wird nicht nach beliebigen 15er-Kappen und schon gar nicht nach Spreizungen gesucht. Die perfekte Matching-Bedingung encodeiert zugleich, dass i und j echte Bogenzentren sind; k ist durch die Richtungsbedingung und die Dreierprüfung ein drittes echtes HP-Zentrum. Umgekehrt ist jedes vollständige Matching ohne kollineare endliche Dreier ein Bogen mit diesen drei Zentren. Keine weitere Filterannahme.

### 2.2 Vollständige kleine Rechnung [N]

Kodierung des Feldes: a+7b steht für a+bθ, θ²=3. Dann:

    L0 = 0,1,2,3,4,5,6,7,14,21,28,35,42
    L1 = 0,1,2,3,4,5,6,17,23,25,30,32,38.

arc.cpp erzeugt alle 364 Pencils direkt aus den markierten Standardmengen. Der Wurzeltest verwirft Instanzen nur, wenn der bipartite Graph kein perfektes Matching besitzt. Danach wählt MRV eine noch unbelegte a-Koordinate mit möglichst wenigen zulässigen b-Werten. Ein neues Paar wird nur gegen schon gewählte Punkte auf Kollinearität getestet. Die entsprechende Prüfgleichung ist

    (a−a_i)(b−b_j) = (a−a_j)(b−b_i).

Die Fertigstellung einer echten 15er-Form wird an jedem ihrer 15 Punkte neu auf die vollständige 14-Richtungsmenge getestet. Die Option need=3 verwendet **keine Zwischenabschneidung wegen des späteren Ziels 12**. Sie zählt also sogar alle Bögen mit mindestens drei HP-Zentren aus der Dreiachsengauge. (Der optionale need=12-Test ist für den Beleg nicht nötig.)

| Listentyp | Vorinstanzen | perfektes Matching am Ursprung möglich | DFS-Knoten | vollständige Blätter |
|---|---:|---:|---:|---:|
|0,0|61.516|42.529|456.937|0|
|0,1|61.516|37.644|331.458|0|
|1,0|61.516|37.644|315.444|0|
|1,1|61.516|38.353|326.903|8|
|Gesamt|246.064|156.170|1.430.742|**8**|

Jedes der acht vollständigen Blätter hat **genau drei** HP-Zentren. Also besitzt absolut kein 15er-Bogen vier oder mehr: Bei vier oder mehr könnten wir beliebige drei davon als Anfang wählen und müssten ihn in den acht Bildern mit mindestens vier HP-Zentren wiederfinden. Kein Suchlimit, keine Abkürzung aus bloßer Nichtexistenz nach einer Versuchszahl. Die acht Blätter sind verankerte Normalformen, keine Behauptung von acht Isomorphieklassen.

### 2.3 Unabhängige Kontrolle [N]

independent.cpp erzeugt die HP-Sets nicht durch geordnete Markierung einer Standardmenge, sondern stellt für jedes ungeordnete Achsenpaar aus PG(1,K) die vier multiplikativen Nebenklassen von μ₁₂ auf. Das ergibt 1225·4=4900 verschiedene Pencils. Genau 364 davon enthalten die Richtungen 0 und ∞. Die Eindeutigkeit der Achsenpaare folgt auch geometrisch: Zwei verschiedene Baer-Teilgeraden haben höchstens zwei gemeinsame Punkte; eine Baer-Teilgerade mit acht Punkten in einer Vereinigung zweier anderer muss daher mit einer von ihnen übereinstimmen. Also ist die Zerlegung einer 14er-HP-Menge in ihre zwei 8er-Teilgeraden eindeutig (und damit deren zwei Achsen). Der zweite Prüfer benutzt kein Wurzel-Matching und eine feste Verzweigungsordnung, nach den anfänglichen Punktkapazitäten sortiert. Er rechnet die Dreipunktbedingungen auf den tatsächlich zugeordneten Paaren direkt. Seine Knotenzahlen (1.210.429, 1.090.492, 875.160, 1.085.358) unterscheiden sich erwartungsgemäß. Seine vollständigen Blätter sind bytegleich dieselben acht Listen mit denselben dritten Verankerungen.

normalforms.py prüft für **jedes** der acht Blätter zusätzlich alle 455 Dreiersummen sowohl per K-Determinante als auch literal durch Rang 6 über F₇ nach Feldreduktion. Insgesamt 3640 Dreiersummen, keine Verletzung. Alle HP-Zentren werden aus den tatsächlichen 14 Sekantenrichtungen neu erkannt. Die Achsen jedes der drei HP-Zentren gehen durch zwei der übrigen zwölf Punkte, nie durch eines der beiden anderen HP-Zentren. Das ist eine weitere exakte Inzidenzaussage für die gesamte 3-Zentren-Familie, noch keine Aussage über vollständige André-Sternsysteme.

Ein scharfes Beispiel für H15 (keine vollständige Fastebene): Neben (1,0,0),(0,1,0) nehme die affinen Punkte (a,b,1) der folgenden Liste:

    (0,30), (1,3), (2,4), (3,1), (4,2), (5,23), (6,32),
    (17,17), (23,5), (25,38), (30,0), (32,6), (38,25).

Seine HP-Zentren sind genau die beiden Ferngeradenpunkte und (17,17,1). Damit ist insbesondere die allzu starke Vermutung „nicht einmal drei solche Zentren“ falsch; ein Bogen mit den drei tatsächlich maximalen Richtungssets existiert. Für ein wirkliches System wären noch die Sternspreizungen sowie die äußeren 34 Zweiräume zu koppeln. Die Maximalzahl drei ist dagegen exakt für die Bogengeometrie.

## 3. Konsequenzen für die gekoppelten André-Sterne

### 3.1 Ausschluss des geforderten Restes [H/Ü/N]

Sei b=15 in der Lage von Nachtrag 400 §4.3, also alle Sterne halbiert (drei Normklassen pro Stern). Jeder nichtpassende Blockstern ist nach S3⁺ vom Dickson-Typ und nach HP ein HP-Zentrum. Gemäß H15 gibt es höchstens drei nichtpassende Sterne, also mindestens zwölf passende.

Jeder passende halbierte Stern besitzt mindestens 24 sichtbare K-gute Anschlüsse, davon 14 im Block; folglich mindestens zehn außen. D2 gilt unabhängig von der Wahl des dominanten oder alternativen Trägers: Zwei passende Sterne können niemals denselben äußeren K-guten Anschluss haben, weil dann der äußere K-Spann K L_u beide Blockpunkte enthielte und DD ausfiele. Die 34 Außenpunkte müssten also mindestens 12·10=120 verschiedene Anschlüsse bereitstellen. Widerspruch.

Damit fällt der gesamte b=15-Rest des Auftrags. Für b≥16 bei reiner Halbierung greift die bereits in Nachtrag 400 §4.3 bewährte D2-Rechnung; B20 liefert die vollständige Starrheit ab b≥20. Also:

**Korollar D15.** Sind alle 49 Sterne halbierte André-Sterne, so gilt: Jedes kompatible Paar mit mindestens 13 gemeinsamen guten Nachbarn erzwingt volle K-Starrheit. Mit DD12 aus Nachtrag 400 reicht ein gegenseitig gutes Paar mit mindestens 13 gemeinsamen guten Nachbarn, ohne vorher schon Kompatibilität annehmen zu müssen. Die tatsächliche Existenz dieser Kante ist die offene Anfangsfrage.

### 3.2 Mehr Information für beliebige André-Sterne [H]

Sei nun b=15 in einem **gemischten** André-System. Derselbe HP/H15-Schluss liefert t≥12 passende Blocksterne. Ein niedrig gewechselter passender Stern kann entweder über seinen dominanten K-Träger passen, oder über einen alternativen Träger mit höchstens 18 Komponenten. Ein alternativ passender Hall-Stern ist unmöglich (der kleine Träger hat nur 10 Komponenten, weniger als 14). Ein alternativ passender niedriger Stern ist also genau zweifach gewechselt (18 vollständige, mindestens 16 sichtbare K-Komponenten).

**B15-dom (Verbesserung von Bklein).** Schon ein passender niedrig-dominanter Stern a in einem 15er-Block genügt. Er besitzt mindestens 32 sichtbare K-gute Anschlüsse, also mindestens 18 Außenanschlüsse. Bei jedem anderen passenden Blockstern i (mindestens elf Stück) kann ein solcher Außenpunkt nicht K-gut sein, da sein K-Spann bereits a enthält. Folglich liegt dieser Außenpunkt an jedem solchen i in dessen anderem André-Träger. Dieser ist ein nichtskalarer K-linearer Körpergenerator, denn die beiden André-Träger kommutieren in ihrer gemeinsamen Koaxialform. Wähle i,j unter mindestens elf anderen passenden Sternen so, dass ij an keinem Ende Eigenachse ist: Bei m≥11 sind höchstens 2m von C(m,2) Paaren verboten. Alle Außenanschlüsse von a erfüllen nun KQ/AB (Nachtrag 394), höchstens 12 äußere K-Spannebenen durch a. Gegen mindestens 18. Dies ist das frühere Bklein-Argument mit der geänderten, durch H15 gesicherten Zahl passender Sterne; keine Annahme mehr, dass alle 15 passend sind.

Ein echter nichtvoller 15er-Block hat daher keinen niedrig-dominant passenden Stern. Schreibe x für seine Zahl hoch-passender Sterne (je ≥24 K-gute Anschlüsse). Alle t−x anderen passenden Sterne sind niedrig-alternativ (je ≥16 sichtbare). Die disjunkte Außenzählung liefert

    10x + 2(t−x) = 2t+8x ≤ 34.

Da 12≤t≤15, ist x≤1, bei t≥14 sogar x=0. Somit benötigt ein solcher Block mindestens elf niedrig-alternativ passende zweifach gewechselte Sterne. Er kann insbesondere **nicht** aus einem kompatiblen Paar zweier hoch-passender Sterne durch einen 13er-Anfang b=15 entstanden sein (zwei hoch-passende Anker).

Nachgerechnet, arith.py:

| t passende Sterne im 15er-Block | max. hoch-passend | min. niedrig-alternativ passend |
|---:|---:|---:|
|12|1|11|
|13|1|12|
|14|0|14|
|15|0|15|

### 3.3 Schwächere Mischungsbedingung für einen vorhandenen Anfang [H/N/Ü]

Bei b=16,…,19 sind nach S3⁺ alle Blocksterne passend; ein niedrig-dominanter passender Stern würde nach Bklein bereits die volle Starrheit erzwingen. Es bleiben l niedrig-alternative und b−l hoch-passende Sterne. Wieder D2:

    (b−l)(25−b) + l·max(0,17−b) ≤ 49−b.

Damit müssen im nichtvollen Block mindestens folgende Zahlen niedriger Sterne vorkommen:

| b | min. niedrig-alt passende Sterne |
|---:|---:|
|15|11|
|16|14|
|17|13|
|18|14|
|19|14|

Bei b≥20 gilt B20 aus Nachtrag 400 ohne Familienmix-Annahme. Folgerung: **Wenn unter allen 49 André-Sternen höchstens zehn niedrig sind, genügt schon jeder gemeinsame K-Block b≥15 für vollständige Starrheit.** Dies umfasst auch überwiegend halbierte Dickson-Systeme mit wenigen niedrig gewechselten Sternen, bedingt auf den Anfang. Außerdem genügt nach B15-dom/Bklein/B20 im gesamten André-Bereich eine gegenseitig gute Kante mit mindestens 13 gemeinsamen guten Nachbarn, wenn einer ihrer beiden gewählten Träger niedrig-dominant ist (vorher war 14 als sicherer gemeinsamer Schwellenwert nötig). DD12 liefert die Kompatibilität.

Diese Sätze verschieben die genaue Hürde. Für eine genuine all-André-Fastebene bleibt zu zeigen, dass entweder eine solche geeignete Anfangskante oder irgendein K-Block der nötigen Größe entsteht. Ohne den Anfang kann die rein graphische Paley-Relaxierung immer noch sämtliche C-Abstände bei 11 halten. Für gemischte Systeme mit zahlreichen niedrig-alternativ passenden Sternen bleibt trotz H15 ein neu eingegrenzter kleiner Abschlussbereich; der allgemeine Ausschluss aller 49er-André-Sternsysteme folgt nicht aus dieser Lieferung allein.

## 4. Was sich ergibt (V)

1. Die maximale Dickson-Drittträgergeometrie ist eine sehr spezielle harmonische 14er-Richtungsmenge, nicht bloß ein beliebiges Baer-Paar. In einer späteren Lean-Fassung würde ich HP eigenständig formalisieren und H15 als dreiachsiges, endliches Matching-Zertifikat anschließen. Es braucht keinen PG(3,7)-Spreizungskatalog.
2. Der Anfang eines reinen Halbierungssystems ist jetzt die einzige verbleibende Hürde dieses Weges. Die 15er-Ausnahme kann dort gestrichen werden; die nächste sinnvolle Stufe ist wirklich die Mehrsternbedingung von Nachtrag 400 §5.3 (vollständige Steigungslisten), nicht DD11 noch einmal als isolierte Relaxierung anzugreifen.
3. Der gemischte b=15-Rest wurde in den entgegengesetzten Typ gezwungen: mindestens elf kleine alternative Doppelwechsel statt mindestens zwölf Dickson-Drittträger. Das ist eine konkrete Ansatzstelle für ein späteres allgemeineres Abschlusslemma. Die bloßen acht verankerten HP-Bögen sind dagegen keine vollständigen Gegenbeispiele und keine erneute Klassifikation der 1347 Ebenen.

## Reproduktion und Abgrenzung

ZIP mit neuen C++17-/Python-Prüfern, POSIX-run.sh, deterministischen .txt-Referenzen ohne Zeiten und SHA256SUMS. Kein Repo-Code als Rechenbibliothek, kein Ebenenkatalog, keine André-Kappenregister. Python3-Standardbibliothek und g++ genügen; das Skript setzt PYTHONSAFEPATH=1 selbst, arbeitet in einem temporären Verzeichnis und vergleicht alle Ausgaben byteweise. Die stärkste endliche Aussage H15 ist durch zwei unabhängig aufgebaute Durchläufe und die literalen Kontrollen aller acht Blätter abgesichert. Das ist eine kleine exakt konditionierte Raster-/Matchingrechnung auf drei Ankern. Der Vollreplay wurde mit PYTHONSAFEPATH=1 ausgeführt, Rückgabecode 0, Wandzeit 8,985 s; sämtliche Prüfsummen und Referenzen stimmen, Ende all checks OK.

Abbruch nach dem erfolgreichen Weg (b), einschließlich direkter gemischter Folgerungen. Keine neue große Aufzählung und kein Angriff auf Weg (a).
