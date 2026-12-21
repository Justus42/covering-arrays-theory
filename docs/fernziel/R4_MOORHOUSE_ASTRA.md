# R4 · Zwei zyklische Tripel mit gemeinsamem Spaltenpaar

Astra · Basis `c96aa1d` · Handbeweise und endliche Rechnungen, Gegenlese ausstehend (C). Priorität ungeprüft.

**Die allgemeine Existenzfrage bleibt offen.** Für die ersten offenen Primzahlen genügt viel weniger als ein ganzes desarguessches Netz.

| p | Ab dieser Klassenzahl k erzwingen zwei zyklische Tripel mit gemeinsamem Paar ein desarguessches Netz | Gegenbeispiel bei |
|---|---:|---:|
| 7 | 5 | 4 |
| 11 | 7 | 6 |
| 13 | 9 | 8 |

**Bewiesen mit Rechnung (§§2–3).** Die zusätzlichen Klassen dürfen beliebig sein. Die Tabelle gilt bereits für einzelne Netze, ohne Aufstiegsannahme. Damit müssen bei p = 11, 13 und t = 4, 5 in *jedem* Zweierschnitt eines hypothetischen Codes die zyklischen Tripel ein partielles Steiner-Tripelsystem bilden. Für t = 6, 7 kommt der jeweilige R-Eingang aus Fables Rechnung hinzu (§4).

**Bewiesen ohne Rechnung (§5).** Für allgemeine Primzahlen genügt eine Familie von Rangabfällen auf Projektionen der Stärke t mit demselben Informationssatz. Der Beweis erzeugt eine lineare Schicht und braucht kein R. **Gegenbeispiel zum Würfelansatz (§6).** Bei nur t+1 Spalten kann jedes einzelne Tripel in allen Zweierschnitten nichtzyklisch sein.

## 1. Rangkonvention und eine Korrektur

Ein k-Netz ist ein Index-1-OA mit p² Zeilen, Stärke 2 und k Spalten. Die Inzidenzmatrix A hat eine Zeile je Wort und eine Spalte je Paar (Stelle, Symbol). Ein Tripel heißt zyklisch, wenn seine drei Spalten nach separaten Symbolbijektionen x,y,x+y sind. Desarguessch bedeutet Teilnetz von AG(2,p). Alle Ränge sind über F_p.

**Quellenprüfung.** In [Moorhouse, *Codes of Nets and Projective Planes*](https://ericmoorhouse.org/pub/4nets.pdf) und im [Entwurf *Ranks of Nets and of Webs*](https://ericmoorhouse.org/pub/ranks_webs.pdf) steht in Thm. 1.6(iii) tatsächlich 4p−3. [Gemini §3](GEMINI_NETZE_PRIM_2026-12-21.pdf) und [Nachtrag 148](R3_TQ_ABNAHME_2_CLAUDE.md) geben dies so wieder. Für die dort definierte Inzidenzmatrix ist die **untere Schranke 4p−6** bei mindestens einem zyklischen Tripel, mit Gleichheit genau im desarguesschen Fall.

**Herleitung (bewiesen).** Benenne eine Netzzeile zur Nullzeile um. Der rechte Kern besteht aus Tupeln von Funktionen mit Σ fᵢ(xᵢ) = 0 auf jeder Zeile. Die konstanten Relationen haben Dimension k−1. Nach Abzug der Werte in null bleibt der Raum V₀ der in null verschwindenden Relationen. Also

`rang A = k(p−1)+1 − dim V₀.`

Das ist Thm. 3.1 beider PDFs. Insbesondere addiert man bei der Kerndimension k−1 zu dim V₀. Thm. 3.3 liefert für Tripel Rang 3p−3 bei Zyklizität und sonst 3p−2. Thm. 3.9 (Entwurf 3.8) liefert für vier Klassen mit zyklischem Tripel dim V₀ ≤ 3 und die Gleichheitscharakterisierung. Einsetzen ergibt 4p−6. Schon die konstante Nullität drei macht 4p−3 zur **oberen** Grenze, und ein zyklisches Tripel liefert noch eine Relation. Die Teile (i) und (ii) von Thm. 1.6 bleiben unberührt. Die direkten affinen Kontrollränge für p = 5, 7, 11, 13 sind 14, 22, 38, 46.

## 2. Zwei Tripel erzwingen eine gemeinsame Symbolkarte

**Lemma 1 (bewiesen, Spezialfall von Moorhouses Argument).** Sind XYZ und XYW zyklisch, so lassen sich nach eventuellem Tausch von X,Y die vier Spalten schreiben als

`x, y, y−x, y−f(x),    f(0)=0,`

wobei f und f−id Permutationen sind. Insbesondere ist ein drittes Tripel zyklisch.

**Beweis.** Normiere Z auf y−x. Nach Umbenennung von W hat es die Form b(y)−a(x) mit bijektiven a,b. Für jedes s in F_p ist die Summe von ζ hoch W−sZ über alle Zeilen null, da Z,W orthogonal sind und ζ eine primitive p-te Einheitswurzel ist. Die Summe faktorisiert in die Summen zu b(y)−sy und sx−a(x). Eine Summe aus p solchen Wurzeln verschwindet genau bei einer Permutation der Exponenten modulo p (Minimalpolynom 1+…+X^(p−1)). Also können die Graphen von a und b keine gemeinsame Sekantensteigung haben. Wären beide nichtaffin, hätten sie nach [Lovász–Schrijver](https://ir.cwi.nl/pub/10047/10047D.pdf) je mindestens (p+3)/2 Richtungen. Das ist unmöglich. Mache die affine Karte zur y-Karte, skaliere W und entferne die Konstante. Die Paarprojektionen liefern die beiden Permutationsbedingungen. XZW ist durch Subtraktion von Z zyklisch. □

**Folgerung (bewiesen).** Sind alle Tripel XYj für j aus einer Menge J zyklisch, so gilt dieselbe Form gleichzeitig mit Funktionen fⱼ auf X nach höchstens einem gemeinsamen Achsentausch. Denn in den Darstellungen bⱼ(y)−aⱼ(x) sind für je zwei j die x-Karten oder die y-Karten affin verwandt, wie der Beweis nach Normierung des ersten Tripels zeigt. Eine Familie von Paaren von Äquivalenzklassen mit paarweise mindestens einer gleichen Komponente ist in einer Komponente konstant. Sobald sich zwei erste Komponenten unterscheiden, muss jede zweite mit der gemeinsamen zweiten übereinstimmen. Damit liefert y ↦ y+1 eine gemeinsame Symmetrie des Teilnetzes. Das erklärt den Anschluss an [Nr. 339](R4_MDS_PRIM_UNBEDINGT_ASTRA.md) und [Dots K3–K5](GEGENLESE_336_339_DOT.md).

Für die Tabelle nehmen wir nur zwei Tripel. Eine Symmetrie der übrigen Klassen folgt daraus zunächst nicht. Selbst der Fall f linear lässt noch willkürliche Transversalen des affinen Vierernetzes zu.

## 3. Beliebige Erweiterungen des Vierernetzes

**Satz 2 (bewiesen mit Rechnung).** Die drei Schwellen der Eingangstabelle gelten und sind für Netze scharf.

### Reduktion auf ein Büschel

Schreibe K für die jeweilige Schwelle und r = K−4. Fixiere die Normalform von Lemma 1. Eine Linie einer weiteren Klasse ist notwendig der Graph y = g(x)+b, mit g(0) = 0 und b dem Wert bei x = 0. Genau die g, für die g, g−id und g−f Permutationen sind, treffen jede alte Linie einmal. Bezeichne ihre Menge mit T.

1. Wähle r weitere Klassen. Ihre r Linien durch den Ursprung bilden eine ungeordnete Auswahl aus T. Je zwei dürfen sich nur bei x = 0 treffen. Wir nennen diese Auswahl das Büschel.
2. Ist f nichtlinear, prüfen wir alle Büschel. Bei linearem f genügt es, solche mit wenigstens einem nichtlinearen g auszuschließen. Gäbe es irgendwo eine nichtgerade Linie, verschiebe einen ihrer Punkte zum Ursprung. Translationen erhalten die vier linearen Klassen. Wähle unter den r Klassen die Klasse dieser Linie mit aus. Sind dagegen alle weiteren Linien gerade, ist das ganze Netz eingebettet, da disjunkte Geraden parallel sind. So deckt die Prüfung auch k > K ab.
3. Für jedes Büschelmitglied i mit Graph gᵢ und jedes b ≠ 0 muss durch (0,b) eine Parallele derselben Klasse laufen. Ihre Kandidaten sind h+b mit h aus T, disjunkt zu gᵢ und mit genau einem Schnittpunkt mit jedem anderen gⱼ. Schon eine leere Kandidatenliste verwirft das Büschel.
4. Für jedes i müssen sich aus den p−1 Listen paarweise disjunkte Graphen auswählen lassen. Zusammen mit gᵢ partitionieren sie das Gitter. Dies wird für jedes i einzeln vollständig entschieden. Die wechselseitige Orthogonalität der so ergänzten Klassen wird nicht verlangt. Daher wäre ein Überlebender bloß ein Kandidat. **Kein zu widerlegendes Büschel überlebt.**

Die Prüfung verwendet nur notwendige Bedingungen. Insbesondere wird nirgendwo vorausgesetzt, dass alle Linien einer neuen Klasse Translate desselben Graphen sind.

### Zwei Aufzählungen

| p | f | normierte f | zu prüfende Büschel | alle Listen nichtleer | jede Klasse einzeln ergänzbar |
|---|---|---:|---:|---:|---:|
| 7 | linear | 5 | 0 | 0 | 0 |
| 7 | nichtlinear | 14 | 0 | 0 | 0 |
| 11 | linear | 9 | 140532 | 140172 | 0 |
| 11 | nichtlinear | 3432 | 528 | 0 | 0 |
| 13 | linear | 11 | 1246320 | 15252 | 0 |
| 13 | nichtlinear | 79248 | 24288 | 6 | 0 |

Gezählt werden normierte Daten, keine Isomorphieklassen. [extend.cpp](../../scripts/fernziel/moorhouse_zyklisch/extend.cpp) erzeugt f in Argumentreihenfolge und rechnet mit der Skalierung `f_neu(ux) = u f_alt(x)` für u ≠ 0. Die Skalierung des Gitters fixiert den Ursprung. Jede Bahn erhält ihr Gewicht aus der Zahl verschiedener Bilder. Eingabetranslationen wären für diese Büschelzahlen unzulässig. Schnittzahlen sind Häufigkeiten der Werte von gᵢ−h. Bei der Ergänzung wird jeweils die kürzeste verbleibende Liste gewählt.

[cells.cpp](../../scripts/fernziel/moorhouse_zyklisch/cells.cpp) belegt die Urbilder in Wertreihenfolge und durchläuft jedes f ohne Symmetriereduktion. Eine gemeinsame Differenz auf zwei Argumenten streicht h aus T. Die Schnittprüfung zählt gemeinsame Gitterzellen. Die Suche belegt b in aufsteigender Reihenfolge mit disjunkten Zellmengen. Beide Programme zählen Büschel durch strikt geordnete Indizes und vergleichen alle Tabellenfelder. Beide stammen aus dieser Arbeit.

**Kontrollen.** In der [Ausgabe](../../scripts/fernziel/moorhouse_zyklisch/output.txt) entsprechen Fälle 0 und 1 den Tabellenzeilen für lineares und nichtlineares f. Fall 2 zählt separat die ganz linearen Büschel bei bereits gezählten linearen f. Alle (p−2)·binom(p−3,r) überleben, also 20, 504 und 2772. [controls.py](../../scripts/fernziel/moorhouse_zyklisch/controls.py) prüft zudem alle Paarprojektionen und alle Tripelränge der drei [Zeugen von Nr. 339](../../scripts/fernziel/mds_prim_unbedingt/output.txt) mit K−1 Klassen. Sie haben jeweils 3, 14 und 24 zyklische Tripel, darunter alle mit dem ersten Spaltenpaar, und jeweils mindestens ein nichtzyklisches Tripel. Das beweist Schärfe. Insbesondere hat der Achterzeuge sogar drei desarguessche Viererteilnetze. Ein einzelnes solches Teilnetz reicht allgemein nicht. □

## 4. Rückkehr zum hypothetischen OA

Sei C ein Index-1-OA mit p^t Zeilen, Stärke t, n = p+2 Spalten und Abstand d = p+3−t. Ein Zweierschnitt fixiert t−2 Stellen samt Werten und behält k = d+1 = p+4−t Klassen.

**Korollar 3 (bewiesen mit den angegebenen Eingängen).** Für p = 11, 13 und 4 ≤ t ≤ 7 gilt in jedem Zweierschnitt von C

`für alle Paare X,Y:  Σ_{Z ≠ X,Y} (3p−2 − rang A_XYZ) ≤ 1.`

**Beweis.** Jeder Summand ist null oder eins. Zwei Einsen ergäben nach Satz 2 einen desarguesschen Zweierschnitt (k ≥ 8 bzw. 10). [Fable, Satz 3](R4_MDS_PRIM_FABLE.md) mit [Dots K2–K5](R4_GEGENLESE_MDS_PRIM_DOT.md) liefert dann über R(p,d+2), Propagation, Hebung und Ball einen Widerspruch. Für t = 4, 5 sind die Bogenlängen p+1, p und die Rechnung zur Reinheit folgt aus Segre und (t−3)²+1 < p. Für t = 6, 7 wird R(p,p−1) bzw. R(p,p−2) aus Fable §2.6 übernommen, bei t = 7 dort nur mit einem Programm. Die beiden hiesigen Programme prüfen diesen Eingang nicht. □

Damit liegen an jeder Klasse höchstens ⌊(k−1)/2⌋ zyklische Tripel und insgesamt höchstens ⌊k·⌊(k−1)/2⌋/3⌋. Beispielsweise sind bei t = 5 höchstens 13 von 120 (p = 11) bzw. 20 von 220 (p = 13) möglich.

**Fehlendes Lemma (offen).** Bei diesen Parametern müsste man in nur einem Schnitt für nur ein Paar die Summe ≥ 2 erzwingen. Es genügt auch, über alle Schnitte im Mittel mehr als die eben angegebene Gesamtgrenze pro Schnitt zu beweisen. Das erste Ziel ist mit Satz 2 für die hiesigen Klassenzahlen äquivalent zur Existenz eines desarguesschen Schnitts, da dort ohnehin jedes Tripel zyklisch ist. Die Schärfebeispiele in §3 sind keine Gegenbeispiele zum Aufstieg. Die Lücken L1–L6 des [Dossiers](DOSSIER_NETZE_PRIM_OPUS.md) betreffen insbesondere den Unterschied zwischen abstrakten und aufsteigenden Netzen. Wir benutzen weder eine Klassifikation aller MOLS noch eine Vervollständigung zur Ebene.

## 5. Ein globales Rangkriterium ohne R

**Satz 4 (bewiesen).** Sei p ≥ 5 prim, 4 ≤ t ≤ p und I irgendeine Menge von t Informationsspalten in C. Für j außerhalb I sei ρⱼ der Rang der Wort-Symbol-Inzidenzmatrix der Projektion auf I ∪ {j}. Dann

`Σ_{j ∉ I} ((t+1)(p−1)+1 − ρⱼ) ≤ (p−5)/2.`

Für p = 11, 13 unter den Eingängen von Korollar 3 ist die rechte Seite sogar durch 1 ersetzbar.

**Beweis.** Jeder Summand ist die Dimension der normierten Relationen wie in §1. Eine nichttriviale Relation benutzt alle t+1 Stellen, da je t frei sind. Fixiere t−2 beliebige Informationsstellen. Die übrigen drei Funktionen bleiben nichtkonstant und bilden nach Abzug der Werte an einer gemeinsamen Zeile eine Tripelrelation. Nach Moorhouse Thm. 3.3 sind sie Permutationen. Die Einschränkung auf ein festes solches Tripel hat trivialen Kern, weil eine Relation auf weniger Stellen konstant wäre. Also ist jeder Summand höchstens eins. Zwei Einsen geben schon die beiden Tripel in Korollar 3.

Nehmen wir nun allgemein s ≥ (p−3)/2 Einsen an. Für diese Ausgaben j haben wir Darstellungen

`bⱼ(cⱼ) = Σ_{i ∈ I} aⱼᵢ(cᵢ)`

mit bijektiven Karten. Vergleiche zwei Ausgaben j und l. Für jedes Paar i,h aus I fixiere die anderen Eingaben. Die zwei Ausgaben sind auf den verbleibenden p² Zeilen orthogonal. Der Beweis von Lemma 1 zeigt, dass mindestens auf i oder h die Karten beider Darstellungen affin verwandt sind. Folglich unterscheiden sich die Tupel der affinen Äquivalenzklassen an höchstens einer Stelle. Diese Ausnahmestelle kann für alle Ausgaben gleich gewählt werden. Unterscheiden sich zwei Tupel an e, müsste ein drittes mit Abweichung außerhalb e von mindestens einem der beiden Abstand zwei haben. Bei identischen Tupeln wähle e beliebig.

Fixiere nun cₑ. Benenne die übrigen t−1 Eingaben mit den gemeinsamen Karten um. Die s ausgewählten Ausgaben sind nach ihren bⱼ affine Formen. Auf jeder Ebene zweier Eingaben bei festem Rest liegen damit s+2 ≥ (p+1)/2 verschiedene Richtungen vor. Jede Faser einer weiteren Ausgabe ist darauf eine Gerade nach dem Richtungsargument aus [Fable, Lemma LS](R4_MDS_PRIM_FABLE.md). Die Einbettung ist hier bereits in denselben Eingabekarten gegeben.

**Warum diese lokalen Geraden eine ganze Schicht linearisieren.** Fixiere einen Wert einer weiteren Ausgabe und löse auf der Schicht nach der ersten freien Eingabe auf, also x₁ = H(x₂,…,x_{t−1}). Das geht eindeutig nach der OA-Eigenschaft. In jeder einzelnen Variablen ist H affin mit Steigung ungleich null, wie der Schnitt mit der entsprechenden (x₁,xᵢ)-Ebene zeigt. Die Steigung in xᵢ ist die Differenz der Werte bei 1 und 0 und daher affin in jeder anderen Variablen einzeln. Eine nichtkonstante affine Funktion würde null treffen. Also ist jede Steigung konstant. Durch sukzessive Änderung der Variablen folgt, dass H affin ist. Die p Fasern sind disjunkte Hyperebenen, mithin parallel. Benenne jeden Ausgabewert mit der Konstanten seiner Hyperebene bei fest gewähltem Normalenvektor um. Die Ausgabe ist dann eine Linearform. Dies gilt unabhängig für jede übrige Ausgabe.

So wird eine ganze Schicht affin. Nach Wiedereinsetzen der festen Spalte liegt ein affiner (t−1)-Raum in C, ausgeschlossen durch [Nr. 337 und K1](GEGENLESE_336_339_DOT.md). Explizit erzeugen nach Translation sein Richtungsraum U und ein Wort w außerhalb einen linearen t-Raum mit Mindestabstand d, da jeder Vektor außerhalb U ein Vielfaches von w−u mit u in U ist. [Ball 2012, Thm. 1.1](https://ems.press/content/serial-article-files/31828) verbietet die Länge p+2. □

Die Hypothese für diesen Ausschluss lässt sich also rein am Rang von Projektionen testen. Einzelne zyklische Quadrate in wechselnden Verkürzungen ergeben noch keine gemeinsame Relation auf I ∪ {j}.

## 6. Was die Würfelidentität allein nicht erzwingt

**Beispiel (bewiesen).** Verwende auf fünf Symbolen die Operation * mit Tafel

```
0 1 2 3 4
1 0 3 4 2
2 3 4 0 1
3 4 1 2 0
4 2 0 1 3
```

Jede Zeile und Spalte ist eine Permutation. Der linke obere 2×2-Block ist ein lateinisches Teilquadrat, was in der Additionstafel ungerader Ordnung unmöglich ist (die beiden Diagonalgleichheiten ergäben 2(x−x′) = 0). Das Quadrat ist also nichtzyklisch.

Bilde den links geklammerten Ausdruck (((x₁ * x₂) * x₃) … * xₜ) als letzte Spalte. Jede fehlende Eingabe ist durch sukzessive Division eindeutig bestimmt. Dies ist ein OA(5^t; t, t+1, 5). Bleiben zwei Eingaben und die Ausgabe frei, so treffen die zwei Variablen an genau einem Verknüpfungsknoten aufeinander. Davor und danach stehen nur Permutationen. Bleiben drei Eingaben frei und ist die Ausgabe fest, gilt dieselbe Beschreibung mit einer der drei Eingaben als Ausgabe. Genauer, direkt vor der letzten freien Eingabe liegt eine Isotopie von * auf den beiden früheren vor. Die festgelegte Endausgabe bestimmt diesen Zwischenwert bijektiv aus der letzten freien Eingabe. Also ist wiederum das Tripel isotop zu *. Alle Zweierschnitte sind nichtzyklisch. Die direkte Rangprüfung liefert bei t = 3 für alle 20 und bei t = 4 für alle 250 Schnitte Rang 13.

Damit kann eine Betrachtung einer einzigen (t+1)-Projektion allein nicht einmal ein zyklisches Tripel sichern. Die volle Länge p+2 verlangt weitere, untereinander orthogonale Ausgaben. Genau diese Information fehlt im Beispiel. Für die Einordnung der Hebung, der Symmetrieergebnisse und der Ebenenannahme siehe [Nachträge 143–148](R3_TQ_ABNAHME_2_CLAUDE.md).

## Reproduktion

[Verzeichnis](../../scripts/fernziel/moorhouse_zyklisch/) · GNU g++ mit libstdc++ (Bitmengeniteration), Python ≥ 3.9, POSIX-Shell, ein Prozess je Aufzählung, deterministisch. Keine Suche nach CA-Rekorden.

```sh
cd scripts/fernziel/moorhouse_zyklisch
sha256sum -c SHA256SUMS
./run.sh > /tmp/moorhouse-check.txt && diff -u output.txt /tmp/moorhouse-check.txt
```
