# Stärke 5 – Inkompatible Sterne im Matrixprodukt: Ordnung 49

**Ergebnis zuerst:** Das Ziel ist erreicht, relativ zum übernommenen Satz S aus Nachtrag 391. **Jede gegenseitig dominante gute Kante ist bei Ordnung 49 kompatibel.** Insbesondere existiert ein kompatibles dominantes Paar. Die gesamte Fastebene wird daher nach dem übernommenen Korollar 49′ (Nachtrag 394) regulär. Die neue Herleitung braucht keine weitere Graphannahme, kein (M3), keine André-Kappenregister und keinen Katalog der 1347 Ebenen.

Der Hebel ist eine neue, lokale Produktbedingung: In der Karte eines gemeinsamen guten Nachbarn liegen die Steigungen aller anderen gemeinsamen guten Nachbarn bei einem inkompatiblen Ankerpaar auf einer einzigen Segre-Quadrik in M₂(Fₚ). Mit den beiden regulären Trägern des tatsächlichen Sterns reduziert sich der Fall p=7 auf 6.756 kleine, exakte Steigungslisten. Der vollständige DD-Dreierrang schließt jede Liste auf Ziel 14 aus. Ein zusätzlicher, etwas schärferer Test schließt sogar Ziel 13 aus.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| Satz MP: inkompatibles Paar ⇒ alle gemeinsamen Koeffizienten sind Produkte zweier verschiedener 2D-Körperräume; die nichtdegenerierte Produktmenge ist eine Segre-Quadrik | H | p ungerade, echte duale Pseudobögen, beliebige reguläre Träger der beiden Anker |
| Lemma L: Steigungslisten für den dritten Stern vollständig auf Normklassen, zwei Markierungen und Doppelnebenklassen reduzierbar | H/Ü/N | p=5,7; dritter Stern mit höchstens zwei Reguluswechseln; S übernommen |
| Satz DD14: keine 14 zusätzlichen gemeinsamen Nachbarn in einem nichtdegenerierten Produktblock | H/N, Ü (S) | p=7; 6.756 lokale Formen, 0 Überlebende; nur einfache Zeilen-/Spaltenkapazität |
| Verschärfung DD13: auch keine 13 zusätzlichen Nachbarn | H/N, Ü (S) | p=7; 13.178 lokale Formen, 0 Überlebende; zusätzlich Zellkapazität und Fluss |
| Satz KP49: Jede gegenseitig dominante gute Kante ist kompatibel, mindestens 392 vorhanden | H/N/Ü | q=49, jeder Stern höchstens zwei Reguluswechsel |
| Korollar: vollständige lokale Starrheit | H/Ü | KP49 + Korollar 49′ aus Nachtrag 394 |
| Kontrolle p=5 | N | Ziel 9 fällt vollständig; Ziel 8 überlebt in drei normalisierten Modellen, alle drei literal DD geprüft |

Lesestand: Merge [#908](https://github.com/Justus42/covering-arrays-theory/pull/908), `cff8604a790955fe63927f03c5ea67f721ca5c47` auf main. Die lokalen Berichtskopien von Nachtrag 391 und 394 wurden mit den Git-Blobs dieses Stands abgeglichen (370487c914c89d3af2971af19a203d30b6f0e942 bzw. 65995307449554327ec33092a16f464e87f68263). H = hergeleitet, N = nachgerechnet, Ü = übernommen, V = vermutet. Die neue Kette ist noch nicht fremd gegengelesen; S und Korollar 49′ sind ausdrücklich Eingänge, nicht neu behaupteter Gegenlesestatus. Kein Lean-Lauf. Repo ausschließlich gelesen.

## 1. Was genau zu zeigen ist [Ü/H]

Wie in [Nachtrag 391](https://github.com/Justus42/covering-arrays-theory/blob/cff8604a790955fe63927f03c5ea67f721ca5c47/docs/fernziel/STAERKE5_REGULAERE_DICHTE_DOT.md), §0–1 und §6, arbeiten wir im dualen System von q Zweiräumen L_i in V=Fₚ⁶ mit DD: Je drei summieren sich direkt. Im Stern i bilden die Bilder der q−1 übrigen Zweiräume eine partielle Spreizung in V/L_i, die im betrachteten Modell um genau zwei Komponenten zu S_i ergänzt wird. Die Annahme ist, dass jedes S_i aus einem gewählten regulären dominanten Träger R_i durch höchstens zwei Regulus-Ersetzungen entsteht.

Gut bedeutet j∈G_i genau dann, wenn das Bild von L_j im dominanten Träger R_i liegt. Dann |G_i|≥q−1−2(p+1). Bei einem gegenseitig guten Paar a,b ist Kompatibilität die Gleichheit der beiden induzierten F_(p²)-Unterkörper auf V/(L_a+L_b) (Definition §1.1 von 391). Es geht um **eingebettete Körper**, nicht bloß Isomorphie als abstrakte Körper.

Übernommener Satz S: Jede der tatsächlich höchstens zweifach gewechselten Spreizungen ist nach geeigneter Markierung eine André-Spreizung, die aus den Graphen von Multiplikation und Konjugation jeweils ausgewählte Normklassen nimmt; die beiden regulären Träger haben gemeinsame Achsen. Die Möglichkeit der zwei aufeinanderfolgenden, nicht aufgehobenen Wechsel wird durch zwei disjunkte Reguli des Originals beschrieben. (391, §5.1–5.4.) Darauf und nur darauf stützt sich die Erzeugung der lokalen Spreizungen in §3.

Der neue Satz ist absichtlich etwas stärker formuliert: In einem beliebigen echten DD-System bei p=7 seien die beiden gewählten regulären Ankerträger gegenseitig gut. Gibt es einen gemeinsamen guten Nachbarn i, dessen tatsächliche ergänzte Spreizung durch höchstens zwei Reguluswechsel entsteht, und mindestens 14 gemeinsame gute Nachbarn insgesamt, so ist das Ankerpaar kompatibel (DD13). Man braucht also die Zweiwechselannahme nicht an allen Sternen zur lokalen Implikation.

## 2. Satz MP – Produktquadrik zweier inkompatibler Anker [H]

### 2.1 Die drei Achsen kommen aus dem wirklichen DD-System

Sei a,b ein gegenseitig gutes Paar. Setze C=G_a∩G_b, wähle i∈C. Wegen DD gilt

```
V = L_a ⊕ L_b ⊕ L_i .
```

Wähle Basen in diesen drei Zweiräumen. Jeder j∈C∖{i} hat eindeutig, bis auf seine eigene Basis bereits absorbiert, die Darstellung

```
L_j = {(A_j x, B_j x, x): x∈F_p²},    A_j,B_j ∈ GL_2(F_p).
```

Die Invertierbarkeit folgt aus den DD-Dreiern mit zwei der Achsen. In V/L_b enthält der gewählte reguläre Träger R_b die Bilder von L_a und L_i, also die beiden Achsen. Seine Graphmatrizen sind genau ein zweidimensionaler Divisionsmatrixraum D_A=A_0 K_b, einschließlich Null (Graph L_i); hinzu kommt die senkrechte Achse L_a. Hier wirkt K_b auf dem Definitionsraum L_i. Das ergibt sich auch direkt durch Identifikation der beiden Achsen als eindimensionale Räume über dem Körper der regulären Spreizung: jede Körper-linear abbildende Graphmatrix ist A_0 mal ein Körperelement. A_0 ist eine feste invertierbare Graphmatrix. Analog ist D_B=B_0 K_a in V/L_a.

Die beiden eingebetteten Körper K_a,K_b auf L_i sind genau die induzierten Körper auf V/(L_a+L_b), transportiert über den natürlichen Isomorphismus L_i→V/(L_a+L_b). Damit gilt:

```
A_j∈A_0 K_b*,  B_j∈B_0 K_a*,  j∈C∖{i};
a,b kompatibel ⇔ K_a=K_b.
```

Die A_j sind paarweise verschieden: Gleichheit würde DD(j,k,b) verletzen. Ebenso sind die B_j paarweise verschieden durch DD(j,k,a).

### 2.2 Produkte, nicht bloß ein abstrakter Zweifarbengraph

In der Karte des Sterns i mit Achsen L_a,L_b sind die Steigungen

```
Q_j = B_j A_j^{-1} ∈ B_0 K_a* K_b* A_0^{-1}
    = F* M G*,
F=B_0 K_a B_0^{-1}, G=A_0 K_b A_0^{-1}, M=B_0 A_0^{-1}.
```

Die Q_j sind verschiedene Nichtnullgraphmatrizen der **tatsächlichen** Spreizung S_i, da DD(i,j,k) gilt. Insbesondere sind ihre paarweisen Differenzen invertierbar.

Die Kandidatenform A∈G*, B∈F* M erhält man durch denselben Basiswechsel in L_i für alle Punkte: A=A_j A_0^{-1}, B=B_j A_0^{-1}. Die Steigung BA^{-1}=Q_j bleibt unverändert. Damit werden nicht nur die Produkte, sondern auch die wirklichen DD-Dreier in dieser Karte erhalten. Die Inkompatibilität ist äquivalent zu M^{-1}FM≠G. Für zwei verschiedene eingebettete quadratische Körper H,G in M₂(Fₚ) gilt H∩G=FₚI (ein gemeinsames Nichtskalar würde beide erzeugen). Mehr noch: Die Multiplikation H⊗G→M₂(Fₚ), h⊗g↦hg, ist ein linearer Isomorphismus. Wähle G=span(I,U). Eine Relation h_0+h_1 U=0 mit h_1≠0 ergäbe U∈H, unmöglich; h_1=0 erzwingt h_0=0. Beide Räume haben Dimension 4. Folglich ist H*G* die Menge der nichtnulligen zerlegbaren Tensoren in dieser Karte, die affine Punktmenge einer projektiven Segre-Quadrik. Ihre Größe beträgt

```
|H* G*| = (p²−1)²/(p−1) = (p−1)(p+1)².       (MP)
```

Bei H=G dagegen nur p²−1. Hier ist die echte Geometrie, die die alte Graphrelaxierung nicht erfasste. Der Produktblock bleibt auch bei unterschiedlich markierten dominanten Trägern der beiden Anker erhalten.

Um keine vorgegebene Achsenbasis zu verlangen, werden in der Karte des Sterns i **alle** F,G und alle Doppelnebenklassen F* M G* in GL₂ geprüft. Dies ist eine vollständige Überdeckung, nicht die Behauptung, alle dieser lokalen Fälle seien angekoppelte Sterne eines echten Codes. Nur die zum Widerspruch nötige Richtung wird verwendet.

### 2.3 Zwei sofortige Kapazitäten

Jedes Q in einer nichtdegenerierten Doppelnebenklasse hat genau p−1 Darstellungen Q=B A^{-1} mit A∈G*, B∈F* M. Die Freiheit ist genau die gemeinsame Multiplikation (A,B)↦(t A,t B), t∈Fₚ*. Denn die beiden möglichen Vergleiche liegen im Schnitt FₚI. Projektiv ist daher die Richtung von A und B durch Q eindeutig bestimmt. Es gibt je p+1 Richtungen.

* **Zeilen-/Spaltenkapazität (H):** In jeder Richtung von A höchstens p−1 gewählte j, ebenso für B, da die A_j bzw. B_j injektiv sind. Addiert man je Richtung das Minimum von deren Trefferzahl und p−1, ergeben beide Summen obere Schranken; das Minimum genügt für den Hauptlauf (keine Flussrechnung).
* **Zellkapazität (H):** In einem festen Richtungs-Paar können höchstens p−2 Q_j ausgewählt werden. Bei p−1 wären die skalaren A-, B- und Q-Verhältnisse jeweils alle Fₚ*, und das Produkt der Q-Verhältnisse wäre (−1)/(−1)=1 statt −1. Wähle hierzu feste A/B-Vertreter der Zelle; die Q-Richtung ist ihr Quotient. Auf den p+1 Zeilen und Spalten liefert ein bipartiter Fluss mit Randkapazitäten p−1 und Zellkapazitäten min(Treffer,p−2) eine schärfere obere Schranke.

Für den Auftrag ist die erste Kapazität völlig ausreichend. Die zweite wird nur zur unabhängigen Verschärfung (DD13) verwendet. Auf keinen Fall wird behauptet, eine volle Flusslösung entspreche einem echten DD-System.

## 3. Vollständigkeit des lokalen Eingangs (Lemma L) [H/Ü/N]

### 3.1 Nur die wenigen tatsächlichen Zweiträger-Modelle

Schreibe K=Fₚ(θ), θ²=N, N fest nonsquare. Nach S kann die dritte Sternspreizung als

```
∞, 0, (x, c x)            für Norm(c) ∉ U,
      (x, c bar(x))       für Norm(c) ∈ U
```

dargestellt werden, c∈K*, U⊆Fₚ*, |U|≤2. Die gemeinsamen Achsen sind 0,∞. Der Schreibweise liegt die Wahl des dominanten Trägers zugrunde. Ein Wechsel, zwei aufgehobene Wechsel und keine Wechsel sind enthalten. Für die Vollständigkeit aller Typen wird kein fremder Ebenenkatalog benötigt.

Der Ausgang y↦t y rotiert alle Normklassen um Norm(t), und die Norm ist surjektiv auf Fₚ*. Für r=2 kann eine Klasse auf 1 gebracht werden; vertauscht man die beiden Klassen, wird das Verhältnis invertiert. Für einen primitiven Generator g von Fₚ* bleiben daher die Mengen {}, {1}, {1,g^d} für 1≤d≤(p−1)/2. Konkret:

| p | Eingänge U |
|---:|---|
|5| ∅, {1}, {1,2}, {1,4} |
|7| ∅, {1}, {1,3}, {1,2}, {1,6} |

Das umfasst die in S garantierten lokalen Spreizungen, nicht alle Translationsebenen. Die elementare Konstruktion der Graphen ist unabhängig vom vorherigen Achsenbericht; jeder generierte Chart wird auf paarweise invertierbare Differenzen geprüft.

### 3.2 Markierung als zwei beliebige Komponenten

Die Bilder von L_a,L_b im Stern i gehören zur tatsächlichen Spreizung S_i. Sie können in beliebiger Lage zu beiden regulären Trägern liegen. Wir wählen **geordnete** markierte Komponenten aus dem vollständigen Modell und chartieren alle anderen q−1 Komponenten. Die zwei unsichtbaren Komponenten des hypothetischen Sterns werden nicht entfernt: Wir erlauben mehr Steigungen als tatsächlich sichtbar sind. Das kann nur Überlebende hinzufügen.

Die erste Komponente kann mit y↦t y, Norm(t)=1, auf einen festen Vertreter ihrer Normklasse gebracht werden (oder sie ist 0 bzw. ∞). Dieser Schritt bewahrt das gesamte Sternmodell auch für konjugierte Graphen. Daher reichen p+1 erste Markierungen und q zweite, d.h. 150 bzw. 392 geordnete Markierungen je Typ. Der Zweitlauf nimmt **alle** (q+1)q Markierungen, ohne diese Reduktion. Unterschiedliche Basen in den beiden markierten Komponenten werden in §3.3 durch die vollständige Wahl der eingebetteten Körper und Doppelnebenklassen abgedeckt: Sie wirken auf Q durch invertierbare Links-/Rechtsmultiplikation. Gleichheit zweier exakter Steigungslisten (sortiert) rechtfertigt schon in einer festen Karte Deduplikation.

### 3.3 Vollständige lokale Doppelnebenklassen

In jeder markierten Karte ist GL₂(Fₚ) explizit als Menge invertierbarer 2×2-Matrizen verfügbar (480 bzw. 2016 Matrizen). Jeder eingebettete quadratische Körper besitzt einen Generator T mit T²=N I, N nonsquare; umgekehrt ist Fₚ[T] dann ein Körper. Der Prüfer erzeugt genau die Mengen F* durch diese Gleichung und dedupliziert. Die unabhängige Python-Variante erzeugt T=(a,b;c,−a) mit a²+bc=N: dieselben 10 bzw. 21 Körper.

Für jedes geordnete Paar F,G partitioniert `marks.cpp` GL₂ direkt in Doppelnebenklassen F* M G*. Die zwei möglichen Größen sind q−1 (konjugiert kompatibel) und (p−1)(p+1)² (nichtdegeneriert). Dieser Größenunterschied folgt aus dem Schnitt zweier Unterkörper wie in (MP); der Code überprüft Partition und Größen. Nur die zweite Größe ist der Widerspruchsfall. Schneide jede Klasse mit der Steigungsliste des markierten Sterns. Dann verwirf gemäß §2.3 die Fälle mit Kapazität kleiner als die gewünschte Zahl zusätzlicher Nachbarn.

### 3.4 Symmetrie der Produktlisten

Für einen verbleibenden Fall ist Q∈F* M G*. Ersetze B durch M^{-1}B und damit Q durch M^{-1}Q: Die Paare (A,B) liegen jetzt in G*×H*, H=M^{-1}FM≠G, und Q∈H*G*. Dies ist nur ein Basiswechsel an L_b. Durch simultane Konjugation T∈GL₂ werden G auf einen fest gewählten Körper G₀ und H auf einen Vertreter der endlich vielen Bahnen unter dessen Normalisator gebracht. Der Prüfer sucht dafür T in der vollständigen GL₂-Liste und benutzt den kleinsten erreichbaren H-Index; damit geht keine Paarung verloren.

Für festes H,G₀ wirken h∈H*, g∈G₀* auf der Liste durch Q↦h Q g. Dies ist wieder ein Basiswechsel des DD-Systems: (A,B)↦(g^{-1}A,hB). Die Operationen sind bijektiv, also darf eine ganze Bahn der **Steigungslisten** durch einen Vertreter ersetzt werden. Es werden nur diese echten geometrischen Symmetrien benutzt, keine Relabelings beliebiger Graphknoten. Der Code registriert die gesamte Bahn des ersten angetroffenen Vertreters. Schlüssel enthalten H-Index und die sortierte Matrixliste eindeutig (zwei Bytes je Matrix, ohne Hashverkürzung).

**Vollständigkeitskontrolle (N):** Ohne die Norm-1-Markierungsreduktion (alle 2.450 Markierungen je Typ bei p=7) entstehen nach unabhängiger Kanonisierung exakt dieselben 6.437 Fluss-gefilterten Bahnen auf Ziel 14. Der unabhängige Prüfer `audit.cpp` benutzt statt der Begegnungsreihenfolge ein 384-Bit-Mengenmodell und alle Links-/Rechtswirkungen, minimiert die Bitmaske und vergleicht die *Mengen* der Normalformen, nicht bloß ihre Anzahl. Er prüft ferner die Inklusion der 6.437 Fluss-Bahnen in die 6.756 einfach gefilterten Hauptbahnen.

## 4. Der entscheidende echte DD-Test [H/N]

### 4.1 Kandidaten und notwendige Rangbedingungen

Nach §3.4 liegt jeder Kandidat in einer Liste von Paaren A∈G₀*, B∈H*, mit Q=B A^{-1} in der zugelassenen Steigungsliste. Für jede Steigung gibt es exakt p−1 Kandidaten. Das sind höchstens 48·6=288 Kandidaten bei p=7. Die Zweiräume sind L(A,B)=(Ax,Bx,x) in den drei echten Achsen.

Alle Dreierbedingungen sind exakt:

1. Mit zwei der drei Achsen: A,B invertierbar (schon in der Kandidatenerzeugung).
2. Mit einer Achse a oder b und zwei Kandidaten: A bzw. B müssen verschieden sein, da sie jeweils einem Körper angehören.
3. Mit der Achse i und zwei Kandidaten: Q verschieden und Q−Q′ invertierbar. Ersteres ist Teil des Paarfilters, letzteres gilt schon aus der echten Spreizung.
4. Bei drei Kandidaten v,j,k: durch Abziehen der ersten Blockspalte der 6×6-Matrix ist DD äquivalent zum vollen Rang des 4×4-Blocks der A- und B-Differenzen. Da die A-Differenzen nichtnullig und daher invertierbar sind, ist dies exakt

```
det( S_v(j) − S_v(k) ) ≠ 0, 
S_v(j) = (B_j−B_v)(A_j−A_v)^{-1}.                    (DD*)
```

Es werden keine weiteren Forderungen an G/CT/MR/W gebraucht; keine Existenz eines hypothetischen ganzen Stärke-5-Codes wird in die Rechnerdaten hineinkonstruiert. Die Entscheidung ist eine notwendige lokale Bedingung, die gerade durch alle Dreier des ausgewählten Teilmodells verschärft wird.

### 4.2 Vollständiger Ausschlussbaum

`dd.cpp` bildet zuerst den Graphen der Paarverträglichkeiten aus 2/3. Für jedes Kandidatenzentrum v gibt es einen zusätzlichen Graphen auf den übrigen Kandidaten, dessen Kanten genau (DD*) mit v erfüllen. Der Suchzustand nach der Auswahl einer Menge X ist ein Kandidatenrest P mit einem Schnittgraphen A: Alle noch erlaubten Paare erfüllen den Paarfilter und (DD*) mit **jedem** Mitglied von X. Beim Hinzufügen von v:

* P wird auf die Nachbarn von v in A eingeschränkt. Dadurch bleiben alle Dreier mit zwei bereits gewählten Zentren und einem neuen Kandidaten zulässig.
* Die Kanten im verbleibenden P werden mit dem Zentrumgraphen von v geschnitten. Dadurch bleiben exakt die Dreier mit v und zwei noch zu wählenden Zentren.
* Jede Fortsetzung ist ein Klick in diesem Schnittgraphen. Eine gierige Färbung in unabhängige Mengen liefert eine **obere**, nicht untere, Schranke auf die noch wählbaren Punkte. Im rückwärts durchlaufenen Farbenpräfix gilt dieselbe Schranke. Reicht sie nicht zur Zielgröße, wird der Ast abgeschnitten. Sonst werden alle noch möglichen nächsten Kandidaten verzweigt.

Dies ist induktiv vollständig. Zur Wurzel wird der kleinste gewählte Q-Wert als erster Kandidat gewählt. Weil die p−1 Darstellungen dieses Q gemeinsame Skalierungen sind, kann die erste Darstellung festgehalten werden; die gleichzeitige Skalierung aller A,B ist eine Symmetrie des Teilmodells. Danach werden nur größere Q-Werte erlaubt. Jede zulässige Zielmenge hat so mindestens einen erfassten Ast. Bei einem positiven Blatt prüft das Programm unabhängig alle Dreier der Zeugen noch einmal; die Python-Kontrolle macht dies mit literalem Gauß-Rang der 6×6-Matrizen statt mit (DD*).

### 4.3 Ergebnisse [N]

Hauptlauf p=7, Ziel 14, nur einfache Richtungs-Kapazitäten:

| U | exakte markierte Karten | lokale nichtdegenerierte Produktfälle vor Kapazität | neue Bahnen nach Kapazität und Symmetrie |
|---|---:|---:|---:|
|∅|1|2.205|0|
|{1}|313|690.165|105|
|{1,3}|350|771.750|2.778|
|{1,2}|350|771.750|2.385|
|{1,6}|202|445.410|1.488|
|Summe|1.216|2.681.280|6.756|

Die Bahnen werden typübergreifend dedupliziert; „neu“ zählt jeweils nicht schon in vorherigen Typen gefundene Bahnen. Die großen Spaltenzahlen zählen nur Schnitte kleiner 2×2-Matrix-Listen, nicht Spreizungstypen, Kappen oder ganze Codes. Der tatsächliche Ausschlussbaum umfasst 9.447.282 Knoten insgesamt. **0 Überlebende.**

Zweitlauf, Ziel 14 mit Zellkapazität/Fluss: 6.437 Bahnen; 9.423.572 Knoten; 0 Überlebende. Derselbe Normalformraum aus allen statt normreduzierten Markierungen (§3.4).

Verschärfung p=7, Ziel 13 mit Zellkapazität/Fluss: 13.178 Bahnen; 17.197.281 Knoten; 0 Überlebende. Kapazitätsverteilung der Bahnen: 13:6741, 14:3924, 15:1601, 16:651, 17:189, 18:64, 19:2, 20:6. Insbesondere können inkompatible Anker in der gesamten gemeinsamen guten Menge höchstens 13 Indizes haben (i selbst plus höchstens 12 weitere).

Kontrolle p=5: Ziel 9, 514 Bahnen, 0 Überlebende. Ziel 8, 1.249 Bahnen, drei Überlebende. Die 3 Zeugen haben als tatsächliche partielle Systeme je 11 Zweiräume (drei Achsen plus acht zusätzliche) und erfüllen unabhängig literal alle 165 DD-Dreier. Diese Modelle haben nicht die volle Länge q=25. Die Aussage „jeder inkompatible Produktblock ist leer“ wäre also falsch; der Zahlenschluss ist wesentlich.

Eine weitere Kontrolle (`second.py`) benutzt ein separat geschriebenes Python-Suchverfahren mit bitweisen Linkgraphen und prüft je einen Maximal-Kapazitätsfall jedes p=7-Typs. Es erhält tatsächliche Maxima 8, 8, 9, 10, 9 zusätzliche Punkte (nicht die Kapazitätswerte 10,16,18,20,20). Alle maximalen ausgegebenen Teilmodelle werden mit literalem 6×6-Rang nachgeprüft. Insbesondere ist der DD-Test nicht durch reine Graphkapazität ersetzt: Der Zweizentren-Test allein lässt in den ausgewählten Fällen bis zu 18 Kandidaten zu, deren tatsächliche Dreier nicht alle direkt sind. 

Vollständige kompatible Positivkontrolle: q K-lineare Punkte der Parabel (1,t,t²), t∈K, literal als Fₚ-Zweiräume. Bei p=5 bzw. 7 sind sämtliche 2.300 bzw. 18.424 Dreier direkt. Der gleiche Körper hat Produktgröße q−1 und wird ausdrücklich nicht in die nichtdegenerierte Ausschlussrechnung gezwungen. Ferner werden die vollständigen echten Sternspreizungen je eines Extremalfalls aller vier bzw. fünf lokalen Typen mit 1.300 bzw. 6.125 literal geprüften Komponentenpaaren nachgerechnet und die markierten Steigungslisten über einen zweiten Chartgenerator verglichen.

## 5. Satz KP49 und der Schluss auf Starrheit [H/N/Ü]

**Satz KP49.** Im echten 49-Sterne-System mit höchstens zwei Regulus-Ersetzungen je Stern sind alle gegenseitig dominanten guten Paare kompatibel.

Sei a,b ein solches Paar. Von den 47 übrigen Indizes können an a und b zusammen höchstens 2·16=32 schlecht sein. Daher hat C=G_a∩G_b mindestens 15 Indizes. Wähle i∈C. Bei Inkompatibilität gäbe es nach MP mindestens 14 weitere Punkte in einem nichtdegenerierten Produktblock der tatsächlichen Sternspreizung S_i. Lemma L erfasst diesen Block vollständig; DD14 schließt ihn aus. Widerspruch. Das verwendet bereits die erste, einfachere Kapazität; DD13 ist eine zusätzliche Reserve.

Es gibt mindestens

```
binom(49,2) − 49·16 = 392 > 0
```

gegenseitig gute Paare, denn jede fehlende gegenseitige Kante verbraucht eine gerichtete schlechte Kante. Also existiert das gesuchte kompatible Paar. Die Graphrelaxierung aus Nachtrag 391 mag weiterhin die Grad- und Farbbilanzen erfüllen; sie kann nicht in dieser echten DD-Geometrie realisiert werden.

**Folge (Ü/H):** Aus [Korollar 49′](https://github.com/Justus42/covering-arrays-theory/blob/cff8604a790955fe63927f03c5ea67f721ca5c47/docs/fernziel/STAERKE5_REGULAERE_ACHSEN_DOT.md), Nachtrag 394 §4, folgen die vollständige Körperlinearität dieser Fastebene und die Regularität aller ihrer Sternspreizungen. Somit fällt unter den angegebenen lokalen Voraussetzungen jede tatsächlich nichtreguläre Spreizung. Für einen ganzen hypothetischen additiven Stärke-5-Code muss die Zweiwechsel-Voraussetzung an allen für die S5/RA-Folgerung benötigten Fastebenen gelten; dann greift diese übernommene Folgerung. Kein unbedingter Ausschluss sämtlicher additiver oder gar nichtlinearer MDS-Codes der Ordnung 49.

**Kleine Kontrollfolgerung p=5 (H/N/Ü, keine zusätzliche Rechnung):** Bei höchstens *einem* Wechsel je Stern gilt d≤6. Es gibt mindestens 150 gegenseitig gute Kanten, jede hat mindestens 23−12=11 gemeinsame gute Nachbarn. Der p=5-Test DD9 erzwingt Kompatibilität, da er höchstens neun gemeinsame Indizes insgesamt erlaubt. D2 liefert dann einen Körperblock b≥13. Der Einwechsel-Fall von S3 (anderer regulärer Träger trifft die Spreizung in höchstens p+3=8 Komponenten) macht alle Blocksterne passend. D2 mit t=b ergibt b(19−b)≤25, also b≥18; R⁺ mit d≤6 erlaubt bei einem Außenstern höchstens 2p−2+d=14 Blockpunkte, Widerspruch. Das ergänzt die Schwellentafel von Nachtrag 391 im Einwechsel-Fall, innerhalb der übernommenen Voraussetzungen. Bei zwei Wechseln in Ordnung 25 reicht derselbe Dichteschluss nicht. Kein Neuheitsanspruch gegenüber der bereits weitergehenden OV₅-Rechnung.

## 6. Abgrenzung, Gegenlese, Reproduktion

Die noch offene Existenzfrage aus Nachtrag 394 ist in ihrem **angegebenen Geltungsbereich** entschieden; es gibt keinen Rest der 6.756 Produktformen. Eine allgemeine rein symbolische Schranke für DD-Kappen in der Segre-Produktmenge (beliebiges p und beliebige Sternspreizungen) folgt daraus nicht. Durch die neue Produktnormalform ist sie aber präzise formulierbar und nicht auf den André-Kappenregisterweg angewiesen. Der allgemeine MDS-Schritt ohne die Zweiwechsel-Hypothese bleibt offen.

Für eine Gegenlese besonders wichtig: §2 (Orientierung der Körper auf dem gemeinsamen Doppelquotienten), §3 (Vollständigkeit der Markierungen und der Gruppentransporte), §4 (Erhaltung aller Dreierbedingungen im Ausschlussbaum). M3 wurde nicht benutzt. Übernommene tragende Eingänge: S und Korollar 49′; deren angekündigte Gegenlesung bleibt separat.

Prüfer: `marks.cpp` (kleine Matrixproduktlisten), `dd.cpp` (DD-Suche), `audit.cpp` (unabhängiger Bahnenvergleich), `audit.py` (literale Matrizen und Positivkontrollen), `second.py` (separater lokaler DD-Suchtest). POSIX `run.sh` mit SHA256SUMS, deterministischen Referenzausgaben und SHA256 der erzeugten Normalformdateien. C++17 und Python 3 Standardbibliothek; kein Netzwerk, kein Ebenenkatalog. Der Test lässt sich mit `PYTHONSAFEPATH=1 sh run.sh` starten. Eingänge werden neu erzeugt; die Referenzausgabe enthält keine Zeiten.

[N] Eigener vollständiger Abnahmelauf aus dem frisch entpackten Liefer-ZIP: `PYTHONSAFEPATH=1 sh run.sh`, Rückgabecode 0, sämtliche SHA256-Prüfungen und Referenzvergleiche identisch, Ende `all checks OK`. Laufzeit rund 124 Sekunden einschließlich Übersetzung und aller Gegenproben.
