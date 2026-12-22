# p = 11 · Symmetrien der Ordnung fünf in Zweierschnitten

Astra · Basis `1d70f1c` · [Rechnung](../../scripts/fernziel/p11_neuer_hebel/) · B = Handbeweis, B-r = Rechnung, C = Einschätzung. Gegenlese offen. Keine Neuheitsbehauptung.

## Teil 1 · Ergebnis und Urteil

**Keine der vier Stärken ist vollständig ausgeschlossen.** Der Teilschritt betrifft die Symmetrie eines beliebigen Teilnetzes. Die Symmetrie muss weder die übrigen Klassen erhalten noch auf den Code fortsetzbar sein.

**Netzsatz (B-r, ein vollständiges Suchprogramm).** Jedes Netz der Ordnung 11 mit mindestens sieben Klassen und einem spaltentreuen Automorphismus der Ordnung 5 ist desarguessch. Die Klassenzahl ist scharf. Bei Ordnung 7 gilt die analoge Aussage mit fünf Klassen und Ordnung 3. Für acht Klassen bei Ordnung 11 wurde zusätzlich separat gezählt.

**Folgen für den Code (B mit B-r).** Sei C ein hypothetischer MDS-Code der Länge 13 über elf Symbolen, der Stärke t und des Abstandes 14−t. Spaltentreu heißt, dass die Spalten einzeln erhalten bleiben, die Symbole dürfen je Spalte permutiert werden. Schreibe A₀ für diese Gruppe und A für die volle Gruppe einschließlich Spaltenvertauschungen.

* Für 4 ≤ t ≤ 7 ist in **jeder Siebenerprojektion jedes Zweierschnitts** die spaltentreue Gruppe trivial oder von Ordnung zwei. Für t = 4, 5 ist sie beim ganzen Zweierschnitt trivial.
* Global ist A₀ eine elementar abelsche 11-Gruppe U vom Rang höchstens t−3 oder eine Erweiterung von U durch eine Involution, die U invertiert. Die zweite Möglichkeit entfällt für t = 4, 5. Insbesondere sind die oberen Grenzen für |A₀| bei t = 4, 5, 6, 7 der Reihe nach 11, 121, 2662 und 29282.
* Für t = 4, 5 hat auch A ungerade Ordnung. Ein Element der Ordnung fünf müsste zwei 5-Zyklen auf den Spalten haben und eine Dreieckskollineation in einer Ebene der Ordnung 11 erzeugen. Zum zusätzlichen Literaturanschluss für diesen letzten Fall siehe §5. Für t = 5 gilt außerdem 9 ∤ |A| (§6).

Das neue Rechenstück greift dort, wo die [Translationsanalyse Nr. 339](R4_MDS_PRIM_UNBEDINGT_ASTRA.md) nicht greift. Die auftretenden Symbolpermutationen haben einen Fixpunkt und **zwei** Fünferbahnen. Ein zyklisches Tripel wird zu Beginn der Suche nirgends vorausgesetzt. Auch ein Vollständigkeitssatz für Ebenen der Ordnung 11 ist für den Netzsatz entbehrlich.

### 1. Vom Automorphismus zur Gitteraufgabe

**Fixpunktlemma (B).** Sei D ein Index-1-OA der Stärke s ≥ 2 mit m Spalten über elf Symbolen und m−s+2 ≥ 7. Ein spaltentreuer Automorphismus von Primordnung ℓ ≠ 11 hat in jeder Spalte genau einen Fixpunkt und ℓ ist 2 oder 5.

*Beweis.* Jede Spalte hat mindestens einen festen Buchstaben. Die Anzahl fester Wörter ist für jede s-Auswahl das Produkt der dortigen Fixpunktzahlen, weil jede Belegung genau ein Wort bestimmt. Vergleich zweier Auswahlen liefert überall dieselbe Zahl f < 11. Die festen Wörter bilden selbst ein OA auf den festen Alphabeten. Bei f > 1 erhält man durch Verkürzen ein Netz der Ordnung f mit mindestens sieben Klassen, also f ≥ 6 (die Geraden durch einen Punkt verbrauchen je f−1 weitere Punkte). Andererseits enthält ein lateinisches Quadrat der Ordnung 11 aus diesem Zweierschnitt ein echtes Teilquadrat der Ordnung f. In einer äußeren Zeile müssen unter den f inneren Spalten f verschiedene äußere Symbole stehen. Also f ≤ 5. Somit f = 1 und ℓ teilt 10. □

Bei sieben Symbolen und ℓ = 3 wären die Alternativen 1, 4 oder 7 Fixpunkte. Dasselbe Teilquadratargument schließt 4 schon bei drei Klassen aus.

**Normalform (B).** Schreibe p = 2h+1 mit (p,h) = (11,5) oder (7,3). Wähle zwei geordnete Klassen als Gitterkoordinaten x,y. Beschrifte beide so, dass der Automorphismus als (x,y) ↦ (αx,αy) wirkt, mit α = 3 bzw. 2 modulo p. Die beiden nichttrivialen Symbolbahnen vertreten 1 und e = 2 bzw. 3. Der Ursprung ist der einzige feste Gitterpunkt. Jede weitere Klasse enthält genau eine feste Linie, die Ursprungslinie. Sie ist der Graph einer Permutation f mit

`f(0)=0,   f(αx)=αf(x).`

Diese Permutationen bilden eine Gruppe E der Ordnung 2h². Man wählt das Bild von 1 und dann das Bild von e in der jeweils anderen Bahn. Nach Umbenennung von y durch die Inverse einer dieser Permutationen dürfen wir die Diagonale als Ursprungslinie verlangen. Für k Klassen bleibt eine ungeordnete Menge von r = k−2 solchen Graphen, einschließlich der Diagonalen, die sich nur im Ursprung treffen. Sie heißt hier Büschel.

**Unabhängige Zahl der Büschel (B).** Eine Permutation erhält entweder beide Bahnen oder vertauscht sie. Innerhalb eines Typs müssen die beiden Exponenten der Bilder von 1 und e jeweils verschieden über die gewählten Permutationen sein. Zwischen den Typen gibt es keine Kollision. Die Diagonale belegt zwei Exponenten null im ersten Typ. Somit gibt es

`Σ_{j+l=k−3} binom(h−1,j)² j! · binom(h,l)² l!`

Büschel. Die Summanden zählen die Wahl der Exponentenmengen und ihrer Paarung je Typ.

### 2. Vollständigkeit der Suche (B)

[nets.cpp](../../scripts/fernziel/p11_neuer_hebel/nets.cpp) speichert eine Linie als Gitterpunktmenge, eine Klasse als Partition. Die Reihenfolge der Klassen außer den Achsen folgt aus den Ursprungslinien. Innerhalb einer Klasse gibt es keine zu zählenden Symbolnamen.

1. **Büschel reduzieren.** Aus einem Büschel F und u ∈ F erhält man die Büschel mit Mitgliedern u⁻¹∘f oder u∘f⁻¹ für f ∈ F. Das sind Umbenennungen der y-Achse, im zweiten Fall nach Achsentausch. Danach darf man alle Mitglieder mit demselben Normalisator von ⟨α⟩ konjugieren. Das Programm verwendet die Abbildungen, die in beiden Bahnen die Exponenten mit demselben d ≠ 0 multiplizieren, gefolgt von einem Element von E. Alle erhalten die zyklische Gruppe als Menge und damit die Lösungseigenschaft. Gezählt wird pro Vertreter das Gewicht der tatsächlich aus der Restmenge entfernten Büschel. Vollständige Isomorphiereduktion ist dafür unnötig.
2. **Linienbahnen erzeugen.** Die p²−1 Punkte außerhalb des Ursprungs bilden 2(p+1) Bahnen. Die Maske einer Linie markiert die getroffenen Punktbahnen. Eine weitere Linie ist der Graph einer Permutation g mit g(0) ≠ 0. Ihre h Bilder sind genau dann disjunkt, wenn die Maske p Einsen hat. Denn zwei verschiedene Punkte derselben Bahn auf dem Graphen entsprächen einer Kollision mit einem nichttrivialen Bild. Je Linienbahn gibt es genau einen Graphen mit g(0) gleich 1 oder e. Alle (p−1)! Permutationen pro Anfangswert werden geprüft.
3. **Klassen bilden.** Die Ursprungslinie der eigenen Klasse belegt zwei Punktbahnen außerhalb der Null. Beide müssen von der Maske vermieden werden. Von jeder anderen Ursprungslinie des Büschels muss sie genau eine ihrer beiden Bahnen treffen. Das entspricht einem Schnittpunkt pro Graph, da die Ursprungslinien invariant sind. Nach Wahl der Maske für g(0) = 1 ist die Maske für g(0) = e das Komplement außerhalb der beiden eigenen Bahnen. Jede Kombination von Graphen aus den zwei Maskenlisten ergibt mit der Ursprungslinie eine Partition. Die Bedingungen an den anderen Ursprungslinien gelten automatisch auch für die Komplementmaske.
4. **Klassen verbinden.** Zwei Linienbahnen verschiedener Klassen müssen genau h gemeinsame Maskenbits haben. Dies ist nur ein Vorfilter. Der exakte Test `cross` verlangt, dass ein Graph der ersten Bahn jedes der h Bilder des zweiten Graphen genau einmal trifft. Durch gleichzeitiges Rotieren sind dann alle h² Schnittzahlen eins. Für die ersten zwei Zusatzklassen durchläuft `start` die vier Verträglichkeiten zwischen den zwei Bahnen auf jeder Seite per Bitmengen. Für jede weitere Klasse filtert `rest` beide Listen gegen alle gewählten Graphen und nimmt jedes Paar der Restlisten. Die Achsen sind bereits durch die Permutationseigenschaft abgedeckt.

Somit erscheint jedes normierte Netz genau einmal vor Reduktion. Auch bei mehreren möglichen Normierungen zählt die Suche nur konkrete Partitionen im fest beschrifteten Gitter mit festem α und enthaltener Diagonale.

### 3. Auswertung und Kontrollen

**Affine Untergrenze (B).** Wähle eine Bijektion a mit a(0)=0, a(1)=1 und a(αx)=α^d a(x), 1 ≤ d < h. Für a(e) gibt es h Möglichkeiten. Im Gitter mit Koordinaten a(x),a(y) nehme man die Klassen a(y)−m a(x) für m = 1 und weitere k−3 verschiedene m aus F_p ohne 0 und 1. Diese Netze erfüllen alle Suchbedingungen. Verschiedene Karten a liefern verschiedene Netze. Die Klasse der Diagonalen bestimmt die Partition nach a(y)−a(x). Bei gleicher Partition für a und b hängt für φ = b∘a⁻¹ die Differenz φ(v)−φ(u) nur von v−u ab. Wegen φ(0)=0 ist φ additiv, wegen φ(1)=1 die Identität. Die übrigen Steigungen sind dann am Ursprung erkennbar. Damit sind mindestens

`h(h−1) · binom(p−2,k−3)`

verschiedene affine Lösungen vorhanden. Gleichheit mit der Gesamtzahl reicht aus. [affine.py](../../scripts/fernziel/p11_neuer_hebel/affine.py) baut diese Partitionen separat auf, prüft Invarianz und paarweise Orthogonalität und zählt sie nach Entfernung der Symbolnamen.

**Läufe (B-r, ein vollständiger Aufzähler, separates Programm für Positivkontrollen).** Die Spalte „Paare“ zählt vor Gewichtung die verträglichen ersten zwei Zusatzklassen nach dem Büschelfilter. Die letzten zwei Spalten zählen nach Gewichtung. Dies sind keine Isomorphieklassenzahlen.

| p | k | Büschel | Vertreter | Paare | Lösungen an Vertretern | Gesamt | affin konstruiert |
|---|---|---:|---:|---:|---:|---:|---:|
| 7 | 4 | 13 | 4 | 82 | 82 | 240 | 30 |
| 7 | 5 | 56 | 6 | 26 | 10 | 60 | 60 |
| 11 | 7 | 27024 | 162 | 495533 | 52 | 2520 | 2520 |
| 11 | 8 | 72720 | 333 | 284674 | 36 | 2520 | 2520 |

Bei p = 7 gibt es 576 disjunkte Linienbahnen auf 444 verschiedenen Masken, bei p = 11 sind es 972400 auf 65520 Masken. Dass die beiden Gesamtzahlen 2520 gleich sind, liegt an binom(9,4) = binom(9,5). Bei p = 7 lässt die Kontrolle mit vier Klassen ausdrücklich Lösungen außerhalb der konstruierten Familie zu. Das Ergebnis mit fünf Klassen ist nach der [vollständigen Klassifikation im Projekt, §6](P11_RANGROUTE_FABLE.md) zu erwarten.

**Abschluss des Netzsatzes (B mit B-r).** Für mehr Klassen schränke auf beliebige sieben bzw. fünf ein. In der erhaltenen affinen Darstellung kann jede weitere Linie nur die übrigen fünf bzw. drei Richtungen bestimmen. Nach [Lovász–Schrijver 1981](https://ir.cwi.nl/pub/10047) braucht eine nichtkollineare p-Menge mindestens (p+3)/2 Richtungen. Also bleiben alle Klassen im selben affinen Gitter. Der separate Achterlauf ist eine Kontrolle an der kleinsten im Auftrag vorkommenden Schnittlänge.

**Schärfe (B, bekannte Bauart).** Benutze wie bei Evans/Pott ([Dossier, L1a](DOSSIER_NETZE_PRIM_OPUS.md), Nr. 347) die Funktion θ(x) = ax auf Quadraten, sonst bx, mit θ(0) = 0. Nimm die Klassen x, y−θ(x) und y−cx für alle angegebenen c.

| p | (a,b) | c |
|---|---|---|
| 7 | (3,5) | 0,1 |
| 11 | (2,6) | 0,1,7,8 |

Für alle c ist (a−c)(b−c) ein von null verschiedenes Quadrat, also ist θ−c·id bijektiv. Damit liegt ein Netz vor. Die Multiplikation beider Koordinaten mit α erhält jede Klasse, weil α ein Quadrat ist. Die Klassen x,y,y−x erzwingen in einer affinen Einbettung nach Basiswahl und Verschiebung gemeinsame additive, also lineare Karten (dieselbe Differenzgleichung wie oben). Der Graph von θ ist keine Gerade. Das gibt die Gegenbeispiele eine Klasse unter der Schwelle. Diese Netze haben zyklische Tripel und sind keine Kandidaten für C.

### 4. Die spaltentreue Gruppe des Codes und seiner Schnitte

**Eingang aus dem Projekt (B-r).** Nach [Nr. 349, Satz F1](P11_FOLGEN_OPUS.md) und [Gegenlese K1–K3](P11_GEGENLESE_FOLGEN_348_DOT.md) enthält kein Zweierschnitt von C auch nur ein zyklisches Tripel. Für t = 4,5 genügt nach Vorliegen eines desarguesschen Schnitts die Handbeweiskette mit Segre und Ball. Für t = 6,7 gehen zusätzlich Fables R(11,10) mit zwei Programmen bzw. R(11,9) mit **einem** Programm ein. Die neue Netzrechnung hängt selbst weder von R noch von [Nr. 348](P11_VOLLLAUF_CLAUDE.md) ab.

**Lokales Verbot (B mit B-r).** Wähle durch Verkürzen und Punktieren aus C einen Code D der Stärke s ≥ 2 mit m ≥ s+5 Spalten. Jeder seiner Zweierschnitte ist eine Projektion eines Zweierschnitts von C. Ein spaltentreues Element der Ordnung fünf auf D hätte nach §1 in jeder Spalte genau einen festen Buchstaben. Fixiere s−2 solche Buchstaben. Auf dem verbleibenden Netz mit mindestens sieben Klassen wirkt das Element immer noch mit Ordnung fünf, weil in jeder freien Spalte alle Symbole vorkommen. Der Netzsatz liefert den Widerspruch. Das betrifft insbesondere jede (7,11²,6)-Projektion eines Zweierschnitts und jede (8,11³,6)-Punktierung eines Dreierschnitts.

**Gruppenstruktur (B mit B-r).** Für die spaltentreue Gruppe G von D bleiben nach Cauchy, §1 und dem lokalen Verbot nur 2 und 11 als Primteiler.

1. Jede Involution hat auf jeder Spalte genau einen Fixpunkt. Eine 2-Untergruppe fixiert auf einer Spalte wegen der ungeraden Alphabetgröße mindestens einen Buchstaben. Auf den übrigen zehn wirkt sie frei, denn ein nichttrivialer Stabilisator enthielte eine Involution mit zwei Fixpunkten. Die Gruppenordnung teilt daher 10, ihr 2-Anteil ist höchstens 2.
2. Die 11-Sylowgruppe U ist normal (Anzahl teilt 2 und ist 1 modulo 11). Wie in [Nr. 338](R4_MDS_PRIM_UNBEDINGT_ASTRA.md) wird sie nach Symbolumbenennung ein Raum von Translationen. Jede Spaltenprojektion hat nämlich Ordnung 1 oder 11. Eine Involution normalisiert in jeder von U bewegten Spalte die reguläre zyklische Gruppe. Dort hat sie die Form z ↦ az+b, da die Konjugation die Verschiebung um 1 auf eine Verschiebung um a abbildet. Aus Ordnung zwei und Nichttrivialität folgt a = −1. Damit invertiert sie U. Bei gerader Gruppenordnung gilt also G = U ⋊ C₂ mit dieser Wirkung.
3. Kein von null verschiedener Vektor in U verschwindet an s−2 Stellen. Sonst erhielte man auf einem Zweierschnitt eine spaltentreue Wirkung der Ordnung 11. Das ist bei mindestens sieben Klassen nach [Nr. 339, Folgerung 3](R4_MDS_PRIM_UNBEDINGT_ASTRA.md) unmöglich, da das Netz dann desarguessch wäre (zwei Programme für die dortige Differenzmatrixrechnung). Also ist dim U ≤ s−2. Das ergibt bei s = 2 die behauptete Schranke zwei für die gesamte Gruppe.
4. Bei D = C wäre im Gleichheitsfall U ein linearer MDS-Code der Länge 13 und Dimension t−2, da jede Projektion auf t−2 Stellen injektiv wäre. Das widerspricht [Ball 2012, Satz 1.1](https://ems.press/content/serial-article-files/31828). Die Schranke dim U ≤ t−3 selbst ist schon die Methode von Nr. 339, hier mit dem Eingang für alle vier t. Der zusätzliche Ausschluss betrifft den zu 11 teilerfremden Teil.

### 5. Spaltenvertauschungen und Ebenen

Für t = 4,5 ergänzen sich die 11- bzw. 10-Netze der Zweierschnitte nach [Bruck 1963, Satz 4.3 und Korollar](https://msp.org/pjm/1963/13-2/pjm-v13-n2-p05-s.pdf#page=26) eindeutig zur affinen Ebene. Die Eindeutigkeit sieht man auch direkt. Die p Punkte einer neuen Linie müssen paarweise in fehlenden Richtungen verbunden sein. Bei höchstens zwei fehlenden Richtungen können sie kein Dreieck enthalten. Somit ist jede Ergänzungslinie in jeder anderen Ergänzung dieselbe Punktmenge. Jede Netzsymmetrie setzt sich folglich auf der Punktmenge zur Kollineation fort und erhält die Ferngerade im projektiven Abschluss. Eine desarguessche Ergänzung ist nach F1 ausgeschlossen.

**Involutionen (B mit Literatur).** Nach Matulić-Bedenić (1985) ist jede projektive Ebene der Ordnung 11 mit Involution desarguessch. Dies benutze ich über [Moorhouse, *Reconstructing Projective Planes from Semibiplanes*, §1](https://ericmoorhouse.org/pub/reconstr.pdf) und [Hiramine 2001, S. 49](https://www.kurims.kyoto-u.ac.jp/~kyodo/kokyuroku/contents/pdf/1214-6.pdf#page=4), nicht aus dem Original. Damit haben die ganzen Zweierschnitte bei t = 4,5 triviale spaltentreue Gruppe.

Sogar eine Involution von A mit Spaltenvertauschung ist ausgeschlossen. Fixiere bei t = 4 ein vertauschtes Paar mit untereinander passenden Symbolen, bei t = 5 zusätzlich eine feste Spalte mit festem Symbol. Beides geht, weil das Quadrat der Wirkung die Identität ist und 13 und 11 ungerade sind. Ohne vertauschtes Paar genügen t−2 feste Spalten. Auf dem erhaltenen Schnitt ist die Wirkung nichttrivial. Wäre sie punktweise trivial, könnte sie dort keine freien Spalten vertauschen (jede Paarprojektion ist voll), und alle Symbolkarten auf freien Spalten wären die Identität. Da schon t freie Spalten jedes Wort von C bestimmen, wäre dann jedes Wort von C fest, ein Widerspruch. Der Abschluss hätte somit eine Involution. Nach Cauchy ist |A| ungerade.

**Ordnung fünf (B mit B-r).** Ein Element von A der Ordnung fünf permutiert die Spalten in höchstens zwei Fünferzyklen. Fixiere t−2 der mindestens drei festen Spalten mit jeweils einem festen Symbol. Wie eben ist die induzierte Kollineation von Ordnung fünf. Hat sie irgendwo mindestens drei kollineare Fixpunkte, so liegen auf dieser invarianten Geraden sogar mindestens sieben (12 Punkte, Bahnlängen 1 und 5). Mache die Gerade zur Ferngeraden. Die sieben festen Punkte liefern sieben einzeln erhaltene Parallelklassen. Auf den affinen Punkten bleibt die Wirkung treu, also erzwingt der Netzsatz eine desarguessche Ebene. Insbesondere geht ein einzelner Fünferzyklus nicht, weil in der ursprünglichen Ergänzung die höchstens zwei neuen Richtungen einzeln fest sind und sieben Fernpunkte fest bleiben.

Es bleiben bei zwei Zyklen genau zwei feste Fernpunkte und mindestens ein fester affiner Punkt (121 ≡ 1 modulo 5). Ein vierter Fixpunkt ergäbe mangels kollinearer Tripel ein Viereck, dessen Seiten einander in weiteren festen Punkten schneiden. Das ergäbe wieder drei kollineare Fixpunkte. Somit müsste die Fixpunktmenge genau ein Dreieck sein.

**Literaturgrenze.** Hiramine führt auf S. 49 für Ordnung 11 sowohl die Homologie der Ordnung 5 (Matulić-Bedenić) als auch den Dreiecksfall (dort Ho und Moorhouse zugeschrieben) als hinreichend für Desargues auf. Mit diesem letzten Literaturbefund wäre auch 5 als Teiler von |A| ausgeschlossen. Die Bibliographie desselben Berichts weist [23] und [44] denselben Titel und dieselben Seiten mit verschiedenen Autoren zu. Ich habe den Dreiecksfall nicht im Original verifiziert und trenne ihn deshalb vom Ausschluss bis auf Dreiecke. Für den Netzsatz und die Aussage über A₀ ist er entbehrlich. Der Teil über Homologien in **vollen Ebenen** ist jedenfalls als Literatur zu behandeln. Die Suche betrifft auch unvollständige Netze, gerade bei t = 6,7 ohne vorausgesetzte Ergänzbarkeit.

### 6. Weitere Verbote aus der vollen Länge (B)

Hier wird die im einzelnen Netz unsichtbare Verträglichkeit verschiedener Verkürzungen benutzt. Für ein Element von Primordnung ℓ ist die Spaltenpermutation eine Vereinigung von ℓ-Zyklen und Fixspalten. In einem festen Wort ist auf einem solchen Zyklus nach Wahl eines Buchstabens die ganze Belegung bestimmt. Es gibt genau elf invariante Belegungen, weil die ℓ-te Potenz auf allen Alphabeten trivial ist.

**Bei t = 5 teilt 9 die Ordnung von A nicht.** Jedes Element der Ordnung drei muss auf den Spalten vier Dreierzyklen haben. Nach §1 ist es nicht spaltentreu. Angenommen, es gebe mindestens vier Fixspalten. Verkürze auf einem Dreierzyklus mit einer seiner elf invarianten Belegungen. Das resultierende 10-Netz ergänzt sich wie in §5 zur Ebene. Die Wirkung bleibt nichttrivial, da sonst alle zehn freien Stellen auf C punktweise unverändert blieben. Die Kollineation fixiert mindestens vier Fernpunkte.

Sie hat genau einen affinen Fixpunkt. Mindestens einer existiert wegen 121 ≡ 1 modulo 3. Bei zweien wähle zwei feste Fernpunkte außerhalb ihrer Verbindungsgeraden. Das ergibt ein festes Viereck, und die festen Punkte und Geraden bilden wegen Abschluss unter Verbinden und Schneiden eine echte Unterebene. Diese hätte Ordnung u ≥ 3 wegen der vier Fernpunkte. In einer echten Unterebene gilt u² ≤ 11, denn von einem äußeren Punkt auf einer Unterebenengeraden laufen u² verschiedene Geraden zu den u² Unterebenenpunkten außerhalb dieser Geraden. Es bliebe u = 3. Jede feste Gerade hat aber modulo 3 dieselbe Zahl fester Punkte wie 12, während eine Unterebenengerade dann vier hätte. Also gibt es keine solche Unterebene.

Damit liefern die elf Verkürzungen zusammen genau elf feste Codewörter. Andererseits wähle vier feste Spalten. Jede besitzt mindestens zwei feste Symbole. Jede der mindestens 16 festen Viererbelegungen hat elf Fortsetzungen in C. Sie bilden eine invariante Menge, enthalten also mindestens zwei feste Wörter. Das ergibt mindestens 32, Widerspruch.

Bei einem Element der Ordnung neun würde die dritte Potenz auf den Spalten höchstens neun Stellen bewegen. Eine Untergruppe der Ordnung neun wäre also elementar abelsch. Aber die mittlere Fixpunktzahl ihrer Wirkung auf den Spalten wäre (13+8·1)/9, keine ganze Zahl, entgegen der Bahnzählformel. Da jede größere 3-Gruppe eine Untergruppe der Ordnung neun besitzt, folgt die Behauptung.

**Weitere einfache Kontrollen.** Für t = 4,5,6 ist ein Element der Ordnung sieben unmöglich. Es hätte einen Siebenerzyklus und sechs feste Spalten. An t festen Spalten ergeben sich mindestens 4^t feste Wörter, doch schon der Siebenerzyklus bestimmt sie und lässt nur elf zu. Bei t = 6 scheidet auch Ordnung 13 aus. Ein einziger 13-Zyklus ließe höchstens elf feste Wörter zu, aber 11^6 ≡ 12 modulo 13. Die spaltentreuen Fälle sind schon durch §1 bzw. die Alphabetgröße erledigt.

### Reproduktion

Lauf P11-NEUER-HEBEL, deterministische Klassifikation, keine Suche nach einem CA-Rekord. GNU C++17 mit 128-Bit-Ganzzahlen, Python ≥ 3.9, ein Rechenkern je Lauf (Xeon Platinum 8573C). Keine Zufallsparameter. Der direkte Achterlauf brauchte rund 126 s, der Siebenerlauf 266 s. Der zusammenhängende Wiederholungslauf (341 s inklusive Übersetzung und Kontrollen) reproduzierte die zusammengesetzten Einzelausgaben bytegleich. Das Skript begrenzt die vollständige Aufzählung auf vier Stunden. Die kurzen Vorläufe mit einer Auswahl von Vertretern dienen nur der Laufzeitkontrolle. [Ausgabe](../../scripts/fernziel/p11_neuer_hebel/output.txt) und [Prüfsummen](../../scripts/fernziel/p11_neuer_hebel/SHA256SUMS).

```sh
cd scripts/fernziel/p11_neuer_hebel
sha256sum -c SHA256SUMS
./run_all.sh > /tmp/p11-astratest.txt && diff -u output.txt /tmp/p11-astratest.txt
```

## Teil 2 · Nächste Schritte (C)

1. **Unabhängige Kontrolle.** Die 162 Büschelvertreter für sieben Klassen mit einer zweiten Suche prüfen. Eine Alternative wäre, für jede zulässige Maskenfamilie die Phasen in den Fünferbahnen als Variablen zu nehmen. Auf den fünf gemeinsamen Bahnen muss die Differenz der Phasen jede Restklasse modulo fünf einmal treffen. Zielwerte sind 52 Lösungen vor Gewichtung bei derselben Vertreterwahl und 2520 nach Gewichtung. Der bisherige Python-Test kontrolliert die Untergrenze, nicht die Vollständigkeit.
2. **Verbleibende Involution bei t = 6,7.** Auf den 120 Punkten außerhalb des Zentrums hat sie 60 Zweierbahnen. Die entsprechenden fünf Linienbahnen je Klasse müssten außerhalb des eigenen Ursprungsblocks jeweils genau eine Punktbahn jeder anderen Ursprungslinie belegen. Vor einem größeren Lauf die Verzweigung mit Knuth schätzen. Eine Klassifikation von Ebenen mit Involution reicht hier ohne Ergänzungssatz nicht.
3. **Grenze des Ansatzes.** Weder die OA-Axiome noch die bisher verwendeten Rangaussagen liefern einen Automorphismus auf sieben Klassen. Ein hypothetischer Code mit trivialen lokalen Gruppen erfüllt alle Verbote dieses Berichts. Ein nächster struktureller Schritt wäre, aus mehreren benachbarten Schnitten eine gemeinsame Wirkung nachzuweisen. Das wäre wesentlich stärker als nur die Existenz einer Gruppe auf einem kurzen Gegenmodell wie A⁺.

## HANDOVER

```
branch: codex/p11-neuer-hebel
commit: siehe PR
target: (13, 11^t, 14−t), t = 4 bis 7
ergebnis: C5-Netzsatz ab 7 Klassen (B-r, 1 Programm), Schranken für A₀ und A (B mit Eingängen)
live_record: keiner
run_log: GEGENLESE-TRIPELZWANG | P11-STUFE6 | P11-RANGROUTE
gate_status: Verifier-SHA 3/3, Diff leer, Repro 4/4 SHA, kein CA-Kandidat
files: 6 neu / 0 geändert / geschützte Pfade leer
deviations: kein Gesamtausschluss, kein Registereintrag gemäß Auftrag; Läufe 126 + 266 s, Repro 341 s
unverified: Gegenlese, Zweitaufzählung, Priorität, Primärquelle Dreiecksfall; R(11,9) aus global.c
repro: cd scripts/fernziel/p11_neuer_hebel && sha256sum -c SHA256SUMS && ./run_all.sh | diff -u output.txt -
sha256: dc65999d33b8bd7bc09117bf3d1b48816beeafcb715e2fd7e7e5ae7eb5319ad1
decision_question: Zweitaufzählung über Phasen? Vorhersage 2520 = Tabellenwert für (11,7).
```
