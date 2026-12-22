# p = 11 – gebündelte Gegenlese: Stufe 6, Rangroute und Symmetrie Ordnung 5

Dot · 22.12.2026 · Repo `Justus42/covering-arrays-theory`, main, nach #655 · nur gelesen.

## Teil 1 – Urteil

**Hauptergebnis:** Die unabhängige Phasensuche bestätigt den entscheidenden Siebener-Netzsatz. Es gibt genau 52 Lösungen an 162 Vertretern bzw. 2520 gewichtete normierte Netze; der zusätzliche Achterlauf bestätigt 36 an 333 und ebenfalls 2520; die affine Untergrenze schöpft diese Zahl vollständig aus. Die Rangroute trägt, mit einem wichtigen Literaturanschluss und einer kleinen Einschränkung ihres Geltungsbereichs. Der zyklenfreie Sechsspalten-Kegel ist tatsächlich ein Gegenbeispiel zur Stufe 6; sein Erweiterungshindernis ist unabhängig reproduziert, enthält im Original aber eine falsche Angabe zum betroffenen Wort. Ein unbedingter Ausschluss eines der vier Ziel-MDS-Codes folgt aus dem Bündel nicht.

| Gegenstand | Urteil | Belegart dieser Gegenlese | Literaturstatus / Reichweite |
|---|---|---|---|
| A, Lemma 1 (Gewicht 3) | trägt | hergeleitet | elementares Translationsargument |
| A, Satz K | trägt mit Präzisierung K1 | hergeleitet | geometrische Kegelbeschreibung; Neuheit nicht geklärt |
| A, Nr. 6–7, Satz 8 | trägt mit Präzisierung K2 | Eingangsaufzählung übernommen; Erweiterungen und Zyklizität unabhängig nachgerechnet | p=11; Kegel, kein allgemeiner 7-Spalten-Ausschluss |
| A, Nr. 10 | trägt | hergeleitet aus Nr. 3 und Fable Nr. 5 (Eingänge übernommen) | nur im Translationstyp |
| B, R⁺ | trägt mit Präzisierung K3 | hergeleitet | Gram-Identität bekannt (Peeters); Diskriminantenschritt hier geprüft |
| B, Lemma G und Folgerungen | trägt | hergeleitet | Moorhouse Thm. 3.4 (Nullsummen); Peeters Lem. 6, Kor. 8, Lem. 11; Isotropie dort im Kontext einer Ebene |
| B, Komplement-Identität | trägt | hergeleitet; Originalquelle gelesen | **bekannt, Peeters 1993, Thm. 12**, sogar allgemeiner |
| B, Satz S / S8 | trägt mit Präzisierung K4 | hergeleitet, Nr. 350 übernommen | mindestens so stark wie Desargues-Frage bei Ordnung 11 |
| B, Lemma F | trägt | hergeleitet; Originalquelle gelesen | **bekannt, Moorhouse 2010, Lem. 3.5**; Autokorrelationsform äquivalent |
| B, Familie Z(p) | trägt mit Präzisierung K5 | hergeleitet; sechs Ränge unabhängig nachgerechnet | Orthomorphismenkonstruktion bekannter Bauart; keine Prioritätsbehauptung |
| B, Kopplungslemma | trägt mit Präzisierung K6 | hergeleitet | Dimensionsschluss; keine globale Code-Relation bewiesen |
| C, Fixpunktlemma | trägt | hergeleitet | Teilquadrat- und OA-Argument |
| C, Normalform und Büschelzahl | trägt | hergeleitet und unabhängig nachgerechnet | genaue normierte Zählobjekte, keine Isomorphieklassenzahlen |
| C, Vollständigkeit nets.cpp und Netzsatz p=11,k=7,8 | trägt | Code-Gegenlese + **zweite vollständige, logisch anders organisierte Läufe** | affine Erweiterungsgrenze Lovász–Schrijver; neue Aufzählung, Priorität nicht behauptet |
| C, Schärfe | trägt | hergeleitet | Evans/Pott-Bauart (übernommen) |
| C, §4 | trägt | hergeleitet; Nr. 339/349 übernommen | konditioniert auf hypothetischen Code sowie diese Eingänge |
| C, §5 | trägt mit Präzisierung K7 | hergeleitet; Literatur teils indirekt | Involutionssatz übernommen; Dreiecksfall im Original offen verifiziert |
| C, §6 | trägt | hergeleitet | keine neue Klassifikation aller Automorphismen |

K1–K7 unten. Ein Urteil „trägt“ über eine Kette übernimmt die ausdrücklich genannten Eingänge, nicht automatisch deren gesamte frühere Aufzählung. Der unabhängige Lauf für C verwendet keine Trefferlisten von Astra als Eingabe. A und B sind zusätzlich durch kleine eigene Prüfer abgesichert.

### Quellenanker

Alle drei Hauptdokumente liegen unter [docs/fernziel](https://github.com/Justus42/covering-arrays-theory/tree/main/docs/fernziel): `P11_STUFE6_OPUS.md` (Nr. 353), `P11_RANGROUTE_FABLE.md` (Nachtrag 183), `P11_NEUER_HEBEL_ASTRA.md` (Nr. 354). Eingänge: `P11_TRIPELZWANG_FABLE.md`, `P11_FOLGEN_OPUS.md`, `P11_VOLLLAUF_CLAUDE.md`, `R4_MDS_PRIM_UNBEDINGT_ASTRA.md`, `P11_GEGENLESE_FOLGEN_348_DOT.md`. Originalskripte in `scripts/fernziel/p11_stufe6/`, `p11_rangroute/`, `p11_neuer_hebel/`. Das Repo wurde nicht verändert.

---

## C – Ordnung fünf (prioritär)

### C1. Fixpunktlemma

**Hergeleitet.** Für eine spaltentreue Wirkung von Primordnung l≠11 auf einem OA der Stärke s mit m−s+2≥7 sind die Fixbuchstabenzahlen positiv, weil l∤11. Jede s-Auswahl bestimmt die feste Wortzahl als Produkt der Fixbuchstabenzahlen. Durch Austausch einer Spalte folgt ein gemeinsames f. Es gilt f<11, sonst wäre der Automorphismus trivial. Fixieren von s−2 festen Symbolen in der Menge fester Wörter liefert ein Index-1-Netz der Ordnung f, mindestens sieben Klassen. Bei f>1 haben sieben Geraden durch einen Punkt disjunkte übrige Punktmengen, also 7(f−1)≤f²−1 und f≥6.

In einem beliebigen Tripel dieser Klassen ist das Teilquadrat der Ordnung f echt im lateinischen Quadrat der Ordnung 11. Eine äußere Zeile hat unter den f inneren Spalten f verschiedene äußere Einträge (alle inneren Einträge der jeweiligen Spalte sind schon im Teilquadrat verbraucht). Also f≤11−f, Widerspruch. Damit f=1, und die restlichen zehn Buchstaben werden in l-Bahnen zerlegt, l∈{2,5}. Für p=7 und l=3 bleibt analog nur f=1 (f=4 ist zu groß).

### C2. Normalform und Büschel

**Hergeleitet.** Beschrifte zwei Klassen so, dass die Wirkung auf den Punktkoordinaten (x,y) genau (3x,3y) modulo 11 ist. Es gibt einen festen Punkt. In jeder Zusatzklasse gibt es eine feste Linie durch ihn, die wegen Orthogonalität zu beiden Achsen eine Permutation f mit f(0)=0 darstellt. Die Bedingung f(3x)=3f(x) charakterisiert genau E, die 50 Permutationen, welche die zwei Fünferbahnen erhalten oder vertauschen und je eine Phase wählen. Mit f⁻¹ auf der y-Achse normalisieren wir eine Ursprungslinie zur Diagonalen; dadurch bleibt die Wirkung erhalten.

Für k Klassen werden k−2 Ursprungslinien gewählt, eine ist die Diagonale. Im bahnerhaltenden Typ kann jedes Bild von 1 bzw. 2 nur einmal vorkommen; nach der Diagonalen stehen je h−1 Möglichkeiten zur Verfügung. Beim bahnvertauschenden Typ je h. Kreuzungen der Typen außerhalb des Ursprungs sind ausgeschlossen. Daraus folgt exakt
```
sum_{j+l=k-3} binom(h-1,j)^2 j! binom(h,l)^2 l!.
```
Bei p=11,k=7 ergibt das 27024 und bei k=8 72720 Büschel. Diese Zahlen sind vor jeder Symmetriereduktion.

### C3. Vollständigkeit der Originalsuche und unabhängiger Phasentest

**Hergeleitet, Code gelesen; nachgerechnet.** In Astras `nets.cpp` ist die Vierfachverträglichkeit der beiden Linienbahnen zweier Klassen der eigentliche Test, nicht nur der Maskenvorfilter. Alle Ursprungslinien werden per Büschel gewählt. Jede weitere Linie ist eine Permutation; ihre fünf gedrehten Bilder sind genau dann disjunkt, wenn die elf Punkte verschiedene der 24 nichttrivialen Punktbahnen treffen. Eine Linienbahn hat genau einen Vertreter mit g(0)=1 oder g(0)=2. Die eigene Ursprungslinie lässt zwei Punktbahnen unbesetzt; von jedem anderen Ursprungspaar wird genau eine Bahn getroffen. Der zweite Linienbahnträger ist vollständig durch das Komplement in den verbleibenden 22 Bahnen bestimmt. Die beiden ausgewählten Linienbahnen derselben Klasse sind disjunkt und partitionieren diese 22 Bahnen. Es gibt keine zusätzliche innere Verträglichkeitsbedingung. Die Klasse ist dann vollständig, jede Klasse wird genau einmal gelabelt (durch die Ursprungslinie).

Die Normalisierungen f↦u⁻¹f, Inversion (Achsentausch), gemeinsame Konjugation durch den Normalisator von <3> bilden zulässige Probleme bijektiv ineinander ab. Es genügt, Äquivalenzklassen für diese Normalisierungen zu gewichten; keine Behauptung, dass dies alle Netzisomorphismen erfasst.

**Zweite Suche (`phase.cpp`, Anhang I).** Ich habe Astras vorgeschlagene Phasenformulierung umgesetzt und unabhängig die Ursprungsbüschel sowie ihre Äquivalenzkomponenten erzeugt. Anders als beim Original werden keine Punktmengen miteinander geschnitten:
1. Nummeriere die 24 Punktbahnen und in jeder Bahn die fünf Positionen 0,…,4. Erzeuge Permutationen per Zeilen-DFS, der sowohl bereits verwendete y-Werte als auch bereits verwendete Punktbahnen ausschließt. Jede ausgegebene Phase ist ein eindeutiger Vertreter einer Linienbahn. Anfangswerte 1 oder 2 sind die eindeutige Wahl ihrer Bahn.
2. Erzeuge die Büschel aus E und disjunkten Ursprungspaaren; verbinde exakt alle Büschel, die durch einen der Generatoren erreicht werden. DSU (Union-Find) berechnet die transitive Hülle. Generatoren: die beiden unabhängigen zyklischen Verschiebungen auf den zwei Symbolbahnen, deren Austausch, gemeinsames Potenzieren der Phasen mit 2 (erzeugt die Einheiten mod 5), Inversion und die Normierung an jedem Büschelmitglied. Der lexikographisch erste Vertreter wird gewählt. Jede Komponente erhält als Gewicht ihre Mächtigkeit; die Summe wird geprüft.
3. Je Klasse entsteht eine Liste aus komplementären Maskenpaaren; jede Maske enthält eine Liste der möglichen Phasenvektoren. Ein Maskenpaar aus verschiedenen Klassen ist nur dann zulässig, wenn alle vier Kreuzungen fünf gemeinsame Bahnen haben.
4. Seien auf den fünf gemeinsamen Bahnen die Phasen zweier ausgewählter Graphen a_i,b_i. Der Schnitt des ersten Graphen mit der um z gedrehten zweiten Linie hat exakt so viele Punkte, wie a_i−b_i=z gilt. Daher ist Orthogonalität genau die **AllDifferent-Bedingung** auf den fünf Differenzen mod 5. Der Test `orth` prüft das auf jeder der vier Kreuzungen. Kein probabilistischer Filter.
5. Die Suche wählt die Klasse mit kleinster aktueller Zahl von Masken-/Phasenpaaren, prüft jede Belegung und propagiert die beiden Phasenvariablen in alle übrigen Domänen. Sind nur noch die zwei Bahnen der letzten Klasse zu wählen, können die Restgrößen multipliziert werden, weil die beiden Masken disjunkt sind. Der Algorithmus ist eine vollständige endliche Fallzerlegung, keine heuristische Abbruchsuche.

Die Anzahl der Phasenbelegungen für eine Maske ist höchstens 45, also genügen 64-Bit-Domänen; dies wird vor dem Lauf assertiert. Die beiden Anfangsfarben sind durch die Bahn von (0,1)/(0,2) unterscheidbar. Die gemeinsamen Masken haben genau fünf Bits, bevor der Phasentest aufgerufen wird. Keine Gleitkommarechnung oder Zufallszahl.

### C4. Auswertung und Schluss auf Desargues

Die Ausgabe für den Siebenerlauf stimmt nicht nur in den Gesamtwerten, sondern in den vorausgesagten Vertreterzahlen und der maskenweisen Linienerzeugung. Vollständige Ausgabe im Anhang. Der unabhängige Phasentest ist ein zweiter Vollbeleg für p=11,k=7; die partielle Ordnung-7-Kalibrierung aus Astra habe ich nicht neu gerechnet. Auch der vollständige Achterlauf ist positiv: 36 Lösungen an 333 Vertretern, gewichtet 2520. Beide Rechnungen sind abgeschlossen; 251,097 s für k=7 und 162,976 s für k=8 (Wallclock).

**Hergeleitet.** Astras affine Untergrenze hat eine Injektivität, nicht bloß eine Parameterzählung: nimm a(0)=0, a(1)=1 und a(3x)=3^d a(x), d=1,…,4. Das Bild von 2 hat genau fünf Möglichkeiten in der anderen Bahn. Wähle k−3 weitere Steigungen aus den neun von 0 und 1 verschiedenen. Die Diagonalklasse in diesen Koordinaten ist die Partition nach a(y)−a(x); gleiche Partition für a,b impliziert, dass b∘a⁻¹ die Differenz nur von der Differenz abhängig macht. Mit Wert 0 bei 0 ergibt das Additivität, mit Wert 1 bei 1 über dem Primkörper die Identität. Erst danach sind auch die Steigungen gleich. Damit sind 20·binom(9,k−3)=2520 verschiedene affine, normierte Netze vorhanden. 2520 als Obergrenze im Volltest schließt jedes nichtaffine Netz dieser Symmetrieklasse aus.

Der Schritt von sieben auf mehr Klassen benötigt keinen zweiten Volltest: In der affinen Darstellung des Siebenerteilnetzes kann jede weitere Linie nur die übrigen fünf Richtungen bestimmen. Der Richtungssatz von Lovász–Schrijver verlangt für eine nichtkollineare p-Punkt-Menge mindestens (p+3)/2=7 Richtungen. Also sind die zusätzlichen Linien gerade und liegen im selben affinen Gitter. Für Ordnung 7 mit fünf Klassen ist das analog (drei statt mindestens fünf Richtungen). Quelle: [Lovász–Schrijver, 1981](https://ir.cwi.nl/pub/10047).

**Schärfe hergeleitet:** Bei p=11 sind für (a,b)=(2,6) und c=0,1,7,8 die Produkte (a−c)(b−c) tatsächlich 1,5,5,1 modulo 11. Somit ist θ−c·id bijektiv; die Gitterklassen x und y−θ(x) zusammen mit den vier linearen Klassen geben ein 6-Netz mit Automorphismus (x,y)↦(3x,3y). Die Klassen x,y,y−x legen die additive Karte fest, θ ist jedoch nicht linear. Es ist nicht desarguessch. Analog p=7: (3,5) liefert für c=0,1 jeweils 1 modulo 7. Das erklärt die Schärfe bei fünf bzw. sieben Klassen, aber keinen zyklenfreien Kandidaten. Bekannte Konstruktionsart nach Evans/Pott, wie in Nr. 347 zitiert.

### C5. Gruppenstruktur (§4)

**Hergeleitet, Nr. 339/349 als Eingänge übernommen.** Eine Ordnung-5-Wirkung auf der punktierten/verkürzten Stärke s überträgt sich nach Fixieren von s−2 festen Symbolen treu auf einen Zweierschnitt. Dieser besitzt mindestens sieben Klassen und ist nach C3 desarguessch, gegen Satz F1. Folglich nur 2 und 11 als Primteiler der spaltentreuen Gruppe G.

Eine 2-Untergruppe fixiert in einer Spalte mindestens ein Symbol (ungerade Bahnensumme). Auf den anderen zehn Symbolen wirkt sie frei: ein nichttrivialer Stabilisator enthielte eine Involution mit zwei Fixsymbolen, gegen C1. Daher höchstens Ordnung 2. Die 11-Sylowgruppe U ist normal; ihre Projektion auf jede Symbolmenge ist wegen 11! nur trivial oder C_11. Die gemeinsame treue Wirkung identifiziert U mit einem Unterraum von F_11^m. Die Involution normalisiert jedes bewegte Spalten-C_11 und hat dort affine Gestalt a x+b; a=−1, da sie nicht trivial auf dieser Spalte sein kann (C1). Auf U wirkt sie daher durch Inversion. Das begründet die Produktstruktur, nicht nur eine Schranke für die Gruppenordnung.

Ein nichttrivialer Vektor von U, der auf s−2 Stellen verschwindet, gäbe die nach Nr. 339 ausgeschlossene Translation in einem Zweierschnitt. Also dim U≤s−2. Im Fall des ganzen Codes würde Gleichheit einen linearen MDS-Code der Länge 13 über F_11 und Dimension t−2 erzeugen: alle Projektionen auf t−2 Stellen wären injektiv und bijektiv. [Ball 2012, Satz 1.1](https://ems.press/content/serial-article-files/31828) schließt dies für die hier vorkommenden Dimensionen aus. Damit dim U≤t−3. Die Zahlen 11,121,2662,29282 für |A₀| benutzen zusätzlich den Involutionsausschluss von C6 bei t=4,5. Für einen Zweierschnitt bzw. seine Siebenerprojektion ergibt s=2 bereits U=0.

Wichtig: Die neue Suche benötigt weder die Vollständigkeit von Nr. 348 noch R(11,9/10). Die Anwendung auf den hypothetischen Code benötigt dagegen F1 und somit dessen Eingänge.

### C6. Spaltenvertauschungen (§5) und K7

**Hergeleitet.** Brucks Einbettung (hier 11- bzw. 10-Netze, Defizienzen 1 bzw. 2) greift. Die Ergänzung ist eindeutig: Eine neue Linie einer Ergänzung hat alle ihre Punktpaare in fehlenden Richtungen der anderen Ergänzung. Eine nichtkollineare Dreiermenge bestimmt aber drei verschiedene Richtungen. Bei höchstens zwei fehlenden Richtungen ist die Linie daher auch in der anderen Ergänzung eine Linie. Das reicht, um jede Netzsymmetrie auf die eindeutige Ebene zu übertragen.

Involution: Die Verkürzung auf einem vertauschten Paar mit kompatiblen Buchstaben ist invariant; bei t=5 kommt eine feste Spalte und ein festes Symbol hinzu. Ohne Spaltentausch reichen t−2 feste Spalten. Die Wirkung bleibt nichttrivial: Ein punktweise fester Schnitt erlaubt wegen voller Paarprojektionen keinen nichttrivialen Spaltentausch auf den freien Koordinaten und keine nichttriviale Symbolpermutation dort. Die freien Koordinaten bestimmen bereits das ganze Wort. Damit wäre die globale Wirkung trivial. Folglich würde die Ebene eine Involution haben. Der Literaturanschluss schließt sie aus. Bei ungerader Ordnung 11 ist eine Involution eine Homologie (Baer-Unterebene würde quadratische Ordnung verlangen); der bekannte Satz über Ebenen mit involutorischer Homologie ist daher anwendbar.

Ordnung 5: Wähle t−2 der mindestens drei festen Spalten, fixiere je ein fixes Symbol. Die Kollineation hat weiterhin Ordnung fünf. Hat sie eine Gerade mit mindestens drei Fixpunkten, so besitzt diese, wegen 12≡2 mod 5, mindestens sieben Fixpunkte. Mit ihr als Ferngerade findet der Netzsatz ein desarguessches Siebenerteilnetz und damit eine desarguessche ganze Ebene. Ein einzelner Fünferzyklus auf den Spalten fällt, da auf der alten Ferngeraden mindestens sieben Punkte fest bleiben (die ein oder zwei Ergänzungsklassen bleiben einzeln fest). Bei zwei Fünferzyklen bleiben genau zwei feste Fernpunkte und wenigstens ein affiner Fixpunkt. Ein vierter Fixpunkt gäbe ein Viereck ohne kollineares Tripel; Schnittpunkte gegenüberliegender Seiten wären weitere Fixpunkte, darunter ein dritter auf einer Seite. Also genau ein Fixdreieck.

**K7 – Präzisierung, keine Lücke der behaupteten Reduktion.** Die Reduktion bis zum Fixdreieck trägt. Für den zusätzlichen Ausschluss des Fixdreiecks selbst bleibt der Primärbeleg offen. Astras Literaturtrennung ist richtig. Gelesen: [Hiramine 2001, S. 49](https://www.kurims.kyoto-u.ac.jp/~kyodo/kokyuroku/contents/pdf/1214-6.pdf#page=4), der für Ordnung 11 die Resultate über eine Homologie der Ordnung 5 und über eine Kollineation mit Fixdreieck referiert, sowie [Moorhouse, Reconstructing Projective Planes from Semibiplanes](https://ericmoorhouse.org/pub/reconstr.pdf), der den Satz von Matulić-Bedenić über involutorische Homologien nennt. Die doppelte Autorenangabe zu demselben Titel in Hiramines Literaturverzeichnis wurde nicht zu einer Originalpublikation aufgelöst. Die Homologie-/Involutionsausschlüsse sind Literatur, keine eigene neue Klassifikation; der Satz über ein einzelnes Fixdreieck sollte bis zum Originalnachweis nicht als eigenständig nachgeprüfter allgemeiner Ausschluss von 5| |A| geführt werden.

### C7. Weitere Gruppenverbote (§6)

**Hergeleitet.** Bei t=5 und einem Element der Ordnung 3 mit mindestens vier Fixspalten: eine nichttriviale Dreierbahn existiert wegen §1; Verkürzung auf ihre drei kompatiblen Symbole liefert je eine Ebene, insgesamt 11 solcher Verkürzungen. Jede induzierte Kollineation ist nichttrivial und hat mindestens vier feste Fernpunkte und mindestens einen affinen Fixpunkt (121≡1 mod 3). Hätte sie zwei affine Fixpunkte, so bilden diese mit zwei festen Fernpunkten außerhalb ihrer Verbindungsrichtung ein Fixviereck. Die festen Punkte/Geraden bilden dann eine echte Unterebene. Deren Ordnung u ist mindestens 3 wegen der vier festen Fernpunkte und u²≤11 (von einem äußeren Punkt auf einer Unterebenengeraden gehen u² verschiedene Geraden zu den Punkten der Unterebene außerhalb dieser Geraden aus). Nur u=3 wäre möglich, aber die Zahl 4 der festen Punkte einer Unterebenengeraden ist nicht 12 mod 3. Widerspruch. Somit hat jede der elf Verkürzungen genau ein festes Wort, insgesamt elf.

Gegenrechnung: vier feste Spalten mit mindestens zwei festen Symbolen je Spalte ergeben mindestens 16 invariante Viererbelegungen, jede mit elf Fortsetzungen, folglich mindestens zwei feste Fortsetzungen pro Belegung. Das sind mindestens 32 feste Wörter. Damit müssen alle Ordnung-3-Elemente vier Dreierzyklen haben. Ein Ordnung-9-Element hat eine dritte Potenz mit höchstens neun bewegten Spalten, ausgeschlossen. Jede Untergruppe der Ordnung neun wäre also C_3², deren mittlere Fixpunktzahl (13+8)/9 nicht ganzzahlig ist. Jede größere 3-Gruppe enthält eine solche Untergruppe. Daraus 9∤|A|.

Ordnung 7 bei t=4,5,6: sechs Fixspalten mit mindestens vier Fixsymbolen, daher ≥4^t feste Wörter; ihre Werte auf dem Siebenerzyklus bestimmen das Wort und gestatten nur elf Belegungen. Ordnung 13 bei t=6: ein einziger Zyklus gewährt höchstens elf Fixwörter; die Kongruenz 11^6≡12 mod 13 erzwingt dagegen mindestens zwölf. Beide Ausschlüsse tragen. Die Aussagen über A sind nicht die Aussagen über A₀; insbesondere folgt nicht, dass jeder hypothetische Code einen nichttrivialen Automorphismus haben muss.

---

## A – Stufe sechs

### A1. Lemma 1 (Gewicht 3), Nr. 10

**Hergeleitet.** Ein Ordnung-p-Automorphismus mit p>5 (hier p=11) ist auf fünf Spalten spaltentreu und nach Symbolkarten eine Translation. Bei Gewicht drei fixiert er zwei Spalten a,b. Verkürze a. Für zwei bewegte Spalten j,k gilt in der durch b,j,k gegebenen Latin-Square-Darstellung
```
L(y,z+1)=L(y,z)+1, also L(y,z)=z+f(y).
```
Die Latin-Eigenschaft garantiert, dass f bijektiv ist. Das Quadrat ist zyklisch bis auf Isotopie. Das Argument betrifft genau Translationen, keine beliebige Spaltensymmetrie bei kleinen p.

Nr. 10: Im Sechsspalten-Code ist Gewicht≥4 wegen des Mindestabstands. Gewicht vier würde nach Punktieren einer bewegten Spalte einen Fünfspalten-Code mit Gewicht drei ergeben. Gewicht fünf ergibt durch Punktieren einer bewegten Spalte Gewicht vier. Unter der übernommenen vollständigen Klassifikation von Opus Nr. 3 ist diese Punktierung der Fünfeck-Code. Dessen einzige Erweiterung (Fable, `P11_TRIPELZWANG_FABLE.md`, Nr. 5) hat 440/660 zyklische Tripel. Beide widersprechen der Zyklenfreiheit des Sechsspalten-Codes. **Folglich Gewicht sechs.** Die Fünfeck-Erweiterung war in der vorangehenden Gegenlese unabhängig überprüft. Die lange vollständige Gewicht-vier-Klassifikation von Opus wurde in diesem Bündel nicht erneut ausgeführt; Nr. 10 stützt sich ausdrücklich darauf.

### A2. Satz K; K1

Schreibe L=<1> und V=F_p^n/L. Für jedes projektive v∈S ist die Urbild-Ebene L+<v> zweidimensional. p+1 verschiedene Ebenen haben nur L gemeinsam; (p+1)(p²−p)+p=p³. Für jeden Dreischnitt T bildet sich der Raum der Wörter mit Nullen auf T injektiv auf F_T ab, da er L nur in 0 trifft. Also ist ein nichttrivialer Unterschied zweier Wörter mit drei gemeinsamen Stellen genau dann möglich, wenn sein projektives Bild in F_T liegt. Innerhalb einer Ebene entstehen die Punkte auf S, zwischen zwei verschiedenen Ebenen alle Punkte ihrer Sekante (mit Null-Koeffizient an einem Ende entsprechend der ersten Fallart). Dies ist die erklärte geometrische Bedingung, in beide Richtungen. Abstand≥n−2 bei Größe p³ ist MDS.

**K1 – Präzisierung:** Teil 3 gilt für p=11 (oder allgemeiner einen erzeugenden Skalar der multiplikativen Gruppe). In der allgemeinen n-Formulierung steht F_11^{n−1}, nicht F_11^4. Das Quotientenbild hat p² Punkte, und p²≡1 mod p−1; mit Skalareninvarianz muss 0 vorkommen. Die übrigen p²−1 Punkte sind genau p+1 vollständige punktierte Geraden. Das ergibt die Kegelbeschreibung und repariert den impliziten Ursprungsschritt. In der beabsichtigten Anwendung n=5 oder 6 keine materielle Lücke.

### A3. Vollständigkeit des Kegel-Ausschlusses und eigener Test; K2

**Übernommen:** Nr. 6 zählt über zwei verschiedene Suchräume zyklenfreie Kegel der Länge fünf vollständig: Orbit-Exact-Cover in `untergruppe.c`, Cliquen in `kegel_suche.c`. In der letzteren Reduktion ist der Ausschluss eines Punktes/Paars durch die Rahmenunterräume genau Satz K; die Symmetrie S_5 erhält die verbotenen Unterräume. Ein Vertreter aus der kleinsten besetzten Punktbahn kann in jeder Clique erzwungen werden, danach geordnete Ergänzungen. Die Teilaufzählung n=6 in PG(4,11) ist hierfür nicht nötig. Ich habe die publizierte n=5-Klassifikationszählung nicht komplett neu laufen lassen; sie bleibt ein Eingang (zwei Repo-Programme). Für die folgenden Erweiterungsschritte habe ich **keine Trefferdaten** aus deren Erweiterungssuche übernommen.

**Nachgerechnet:** Aus den expliziten Projektrichtungslisten habe ich die 1331 Wörter von A, B und A⁺ erzeugt und für jede Dreierprojektion genau eine Belegung nachgeprüft. Je Kurzcode wurden alle Kürzungen an einer Stelle und alle Tripel auf den übrigen Stellen geprüft. Für jedes lateinische Quadrat normiert der eigene Gruppentest die erste Zeilenpermutation zur Identität und vergleicht die Menge der elf Zeilenabbildungen mit der von einem nichttrivialen Mitglied erzeugten zyklischen Gruppe. Dies ist ein exakter Isotopietest, weil die normierte Zeilenmenge einer zyklischen Latin Square (nach Spalten- und Symbolpermutation) eine konjugierte reguläre zyklische Gruppe ist, und umgekehrt. Bei p prim genügt jedes Nichtidentitätselement, wenn die Gruppe zyklisch ist.

Für den Erweiterungstest: Die Faser zu einem neuen Symbol muss eine 121-Wort-Teilmenge sein, in der jede Paarprojektion jede Belegung genau einmal trifft. Ich verwende ein Exact-Cover-Problem mit einem Item für jedes (Spaltenpaar, Symbolpaar); jede Originalzeile ist eine Menge solcher Items. Algorithm X mit reversiblen Listen (DLX) listet alle Fasern exakt. Eine zweite Exact-Cover-Suche mit den Wortindizes als Items prüft sämtliche Partitionen in solche Fasern, also sämtliche neuen Spalten modulo neuer Symbolnamen. Der Prüfer `cone_check.cpp` ist im Anhang II vollständig enthalten.

| Code | Stärke 3 | zyklisch | Fasern | Partitionen | Fasern durch Nullwort | Fasern durch Wort Index 1 |
|---|---|---:|---:|---:|---:|---:|
| A | ja | 0/220 | 17 | 1 | 7 | 1 |
| B | ja | 0/220 | 51 | 0 | 31 | 2 |
| A⁺ | ja | 0/660 | 6 | 0 | **6** | **0** |

**K2 – konkreter Fehler, leicht reparabel:** In §3 Tabelle und §4 steht beim Kegel A⁺, dass Wort 0 in keinem Netz liegt. Bei der lexikographischen Sortierung liegt das Nullwort tatsächlich in **allen sechs** Netzen; Index 1 = (0,0,1,1,2,2) liegt in keinem. Das Original-`output.txt` bestätigt bereits die richtige Zuordnung (Wort 0: 6, Wort 1: 0). Mein Prüfer reproduziert beide Zahlen. Er findet sogar 660 Wörter ohne mögliche Faser. Unabhängig davon reichen sechs Fasern nicht für eine Zerlegung in elf. Ersetze den Satz „Wort 0“ durch „Wort Index 1“; die Nichtfortsetzbarkeit bleibt vollständig bestehen.

Die Histogramme der Netze je Wort stimmen für A,B und A⁺ (Anhang). Sie sind tatsächliche Isotopieinvarianten. Die Projektion von A⁺ ohne letzte Spalte ist ausdrücklich die Richtungsliste von A; dessen einzige Erweiterung muss folglich A⁺ sein. Eine beliebige Punktierung eines Kegels zu Länge≥5 bleibt ein Kegel: Unter der MDS-Eigenschaft kann kein Kollaps der p³ Wörter auftreten. Das schließt auch einen Kollaps zweier Quotientenrichtungen aus. Zyklenfreiheit vererbt sich, denn die betreffenden Zweierschnitte und Tripel sind bereits im größeren Code enthalten. Damit führt jeder zyklenfreie Sechsspalten-Kegel über A oder B; B nicht erweiterbar, A eindeutig zu A⁺. Ein Siebenspalten-Kegel könnte daher nicht existieren. **Satz 8 trägt**, mit der vollständigen n=5-Aufzählung als ausdrücklich übernommenem Eingang. Das Gegenbeispiel Z_3(11,6) ist dagegen unabhängig direkt verifiziert und braucht Nr. 6 nicht. Keine Aussage über beliebige zyklenfreie Siebenspalten-Codes.

---

## B – Rangroute

### B1. R⁺ und Diskriminante; K3

**Hergeleitet.** W bezeichne den Spaltenraum der Punkt-Geraden-Inzidenzmatrix M in F_p^{p²}, d=dim W. Über den ganzen Zahlen gilt
```
MᵀM = p I + (J_k−I_k)⊗J_p.
```
Modulo p hängt die Paarung damit nur von den Klassensummen s(x) ab; sie ist β=J_k−I_k auf F_p^k. Die Abbildung auf Klassensummen ist surjektiv. Für p∤(k−1) ist β nichtausgeartet (det= (−1)^{k−1}(k−1)), und s verschwindet auf ker M, ist also auf W wohldefiniert. Rad=W∩W^⊥ hat Dimension d−k. W+W^⊥=Rad^⊥ folgt aus Inklusion und Dimension; nach Quotientieren nach Rad erhält man die orthogonale Summe von W/Rad und W^⊥/Rad, letztere mit Dimension p²+k−2d.

Für ungerades p darf man die d−k hyperbolischen Ebenen aus dem Raum abspalten; jede hat Determinantenklasse −1, die Standardform Determinantenklasse 1. Rad^⊥/Rad hat somit Determinantenklasse (−1)^{d−k}. Nach Division durch die Determinantenklasse von β erhält man, modulo Quadrate, (−1)^{d−1}(k−1). Bei Gleichheit d=(p²+k)/2 hat der Rest Dimension null, seine Determinantenklasse ist 1. Für p=11,k=9 wäre d=65 und die Restklasse 8 (Nichtquadrat: Quadrate 1,3,4,5,9), Widerspruch. **Unbedingt d≤64**, v=91−d≥27.

**K3 – Geltungsbereich:** Satz R⁺ als Diskriminantenargument ausdrücklich auf **ungerade** Primzahlen beschränken und „Diskriminante“ als Determinantenquadratklasse verstehen. Die üblichen Aussagen zur Klassifikation symmetrischer Formen in Charakteristik 2 dürfen hier nicht ohne Zusatzargument eingesetzt werden. Der Rangteil ist elementar auch ohne diesen Zusatz; p=11 bleibt unverändert. Die Moorhouse-Spalte in der Tabelle ist dort, wo sie sich auf die Zuwachsvermutung stützt, als bedingt zu lesen, nicht mit der unbedingten R⁺-Spalte zu vermischen.

Literatur: R⁺ benutzt den bekannten Gram-Baustein Peeters Lem. 6. Die konkrete Verschärfung über die Determinantenklasse wurde hier nachgeprüft, nicht als neues Literaturresultat deklariert.

### B2. Lemma G, Zuwachs, Komplement-Identität

**Hergeleitet.** Für f∈ker M ergibt Summieren über eine Linie in Klasse i die Bedingung Σ_{j≠i}s_j(f)=0. Daher sind alle s_i gleich S und (k−1)S=0, also alle null unter der Voraussetzung. Hebe f,g ganzzahlig an. Beide M-Bilder sind durch p teilbar, somit ihr Skalarprodukt durch p². Die Gram-Identität gibt
```
0 = p (f̃·g̃) + Σ_{i≠j} s_i(f̃)s_j(g̃) mod p².
```
Der Kreuzterm verschwindet mod p². Also f·g=0 mod p. V=ker M ist total isotrop. Aus dem Rang des zusammengesetzten M Mᵀ folgt d−dim(V∩V^⊥)=2d−kp. Die Überlappungsformel bei genau einer gemeinsamen Klasse folgt direkt. Auch der Zuwachs d_k−d_{k−1}≥1 trägt: Die neuen Relationen modulo Konstanten und alten Relationen injizieren in die Nullsummenfunktionen der letzten Klasse modulo Konstanten, Dimension p−2. Das ist jeweils für p∤k−1 zu benutzen (hier alle betreffenden Schritte).

Bei komplementären Netzen einer affinen Ebene M Mᵀ+M′M′ᵀ=J+pI. Über F_p unterscheiden sich die beiden Ränge höchstens um 1. Die Differenz 2(d−d′)−(k−k′)p ist für ungerades p gerade; damit null. Daraus d−d′=(k−k′)p/2. Für k=p lässt sich M Mᵀ nach den Linien der fehlenden Klasse als (J_p−I_p)⊗J_p anordnen; der Rang ist p und d=(p²+p)/2. Die letzte Schreibweise ist eine Identität nach Indexierung der Punktmenge entlang der fehlenden Parallelklasse.

**Literaturabgleich, Primärquelle tatsächlich gelesen:** René Peeters, *On the p-ranks of Latin square graphs*, Tilburg memorandum, 1993, [Original-PDF](https://pure.uvt.nl/ws/files/598158/P-RANKS_.PDF), S. 9–10 (Theorem 12 auf der PDF-Seite 10). 
- Lemma 6 enthält die Klassensummen-/Gram-Struktur; Korollar 8 gibt den Rangzuwachs mindestens eins. Der Nullsummenschluss für beliebige Netze ungerader Primzahlordnung steht auch ausdrücklich in Moorhouse, [Theorem 3.4](https://ericmoorhouse.org/pub/4nets.pdf#page=8).
- Lemma 11 liefert die Isotropie im Kontext der Teilnetze einer affinen Ebene der Ordnung n, wobei p∥n. Der obige Beweis von G ist ausdrücklich für ein beliebiges Netz der Primzahlordnung gegeben, nicht nur für ein bereits ergänztes.
- **Theorem 12** enthält für komplementäre Teilnetze N_k und N_{n+1−k} einer affinen Ebene der Ordnung n, p∥n, die Gleichheit
```
r_p(N_k) − nk/2 = r_p(N_{n+1−k}) − n(n+1−k)/2.
```
Das ist genau Fables Komplement-Identität, mit sogar weiterem Geltungsbereich. Keine Neuheit für diese Identität. Fables eigener Paritätsbeweis für den Primzahlfall trägt. Für den Randfall einer fehlenden Klasse besteht ebenfalls Literaturanschluss. Keine Annahme der Desargues-Eigenschaft nötig.

### B3. S8, Konsequenzen und K4

**Hergeleitet.** Jeder 8-Netz-Rang ist nach Satz R höchstens 64. Somit ist die Forderung, dass jedes zyklenfreie 8-Netz Rang≥65 hat, logisch äquivalent zur Nichtexistenz solcher Netze. Falls eine nichtdesarguessche Ebene der Ordnung 11 existiert, hat nach dem übernommenen Nr. 350 keines ihrer Richtungstripel ein zyklisches Quadrat, andernfalls wäre die Ebene desarguessch. Die Ebene würde zyklenfreie 8-Netze liefern. Daher ist S8 mindestens so stark wie die Eindeutigkeit der Ebene. Umgekehrt folgt S8 nicht aus der bloßen Eindeutigkeit, solange die Ergänzbarkeit eines 8-Netzes nicht gezeigt ist.

Für den Profiltest der Komplement-Identität in einer hypothetischen nichtdesarguesschen Ebene:
- k=9, Komplement k′=3, Rang 3p−2=31 wegen Nichtzyklizität: 31+33=64.
- k=10, Komplement k′=2, Rang 2p−1=21: 21+44=65.
- k=8, Komplement k′=4: 41−v′+22=63−v′.
- k=7, Komplement k′=5: 51−v′+11=62−v′.
Die Profilangaben tragen; sie sind kompatibel mit den unbedingten Rangschranken.

Unter Moorhouses Zuwachsvermutung, nicht unbedingt, erzwingt R⁺ bei k=9 die Gleichheit in jedem Zuwachs ab drei Klassen. Jedes der 126 Viererteilnetze hätte Rang 39, folglich v=2. Das ist ein sinnvoller bedingter Engpass. In Moorhouse 2010 ist die Computerprüfung für p=11 insbesondere eine Prüfung der 4-Netz-Aussagen, **keine Verifikation der gesamten Zuwachsvermutung für alle k bei p=11**.

**K4 – Präzisierung der strategischen Aussage in §3:** „Die Invarianten können ... nicht ausschließen“ ist nur im Sinn der Verträglichkeit mit dem hypothetischen Rangprofil bewiesen, nicht als allgemeines Unmöglichkeitstheorem über Beweise. Insbesondere §3 „für t=4,5 gibt es keine Eigenschaft, die Zweierschnitte von Teilnetzen einer Ebene trennt“ zu stark formuliert: jeder dieser Zweierschnitte lässt sich zu einer Ebene ergänzen, aber nicht jedes solche Teilnetz muss als Zweierschnitt eines globalen MDS-Codes realisierbar sein. Kopplungsbedingungen können weiterhin unterscheiden. Satz S selbst unverändert.

### B4. Lemma F – Originalliteratur und Autokorrelation

**Hergeleitet.** Jede Paarprojektion einer 4-Netz-Relation durchläuft alle p² Wertepaare. Für die Zählmaße ν_i der vier Funktionswerte folgt ν_1*ν_2 gleich der gespiegelten Faltung ν_3*ν_4, und analog für jede Paarung. Bei einem nichttrivialen additiven Charakter ergibt das die drei Produktgleichungen mit komplexer Konjugation. Das Fourierbild einer ν_i ist null genau dann, wenn ν_i konstant 1 ist: das Polynom hat Grad≤p−1 und muss durch das p-te Kreisteilungspolynom teilbar sein. Ist eines null, müssen insgesamt mindestens drei null sein. Andernfalls erzwingen alle drei Gleichungen gleiche Beträge. Für jeden nichttrivialen Charakter gilt das ebenso; am trivialen Charakter ist der Wert p. Inverse Fouriertransformation liefert gleiche Autokorrelationsfunktionen. Also 0,3 oder 4 bijektive Komponenten. Eine Identifikation der Verteilungen selbst (statt ihrer Autokorrelationen) folgt nicht.

**Literatur:** Das Fourierargument ist schon bei [G. Eric Moorhouse, *Codes of Nets and Projective Planes*, 2010, Lemma 3.5](https://ericmoorhouse.org/pub/4nets.pdf#page=8) in genau dieser Form enthalten (verschwindende Exponentialsummen bzw. gleiche nichtverschwindende Beträge). Die Autokorrelationsfassung ist die unmittelbar äquivalente Fourierform. Neuheit von Lemma F daher nicht behaupten.

**Zusätzlicher konkret relevanter Literaturbefund:** [Moorhouse, Nets and Latin Squares of Order 11, Stand 10.02.2006](https://ericmoorhouse.org/pub/nets11/) gibt eine vollständige Liste *der* 4-Netze an, deren nichttrivialer Relationenraum eine Relation von Typ (X,X,X,X) enthält (X=Bijektion, vgl. Konvention in §3 seines Artikels). Es sind 4_2,4_3,4_4,4_5,4_6,4_7,4_10. In der dortigen Tabelle ist von diesen lediglich 4_2 zyklenfrei (kein Teilnetz Typ 3_1); es hat Rang 40, also v=1. Das ist eine konkret nutzbare Abgrenzung für die Suche nach zyklenfreien 4-Netzen mit v=2: ein solches Netz kann nach dieser Liste **keine Relation mit vier bijektiven Komponenten** besitzen. Es genügt nicht, nur nach dieser Relationenform zu suchen, wie Fables Teil 2 Punkt 2 vorschlägt. Der Befund ist eine übernommene vollständige Teilklassifikation auf der Autorenseite, nicht meine erneute Aufzählung aller 4-Netze. Sie deckt nicht die 0- und 3-Bijektionen-Fälle ab. Die allgemeinen Erweiterungslisten auf derselben Seite sind ausdrücklich nicht als vollständiger Katalog aller Netze zu lesen; ich benutze nur das explizit vollständig gezählte Vierer-Teilproblem. Bei einer Einreichung die Reichweite und die externe Rechenabhängigkeit genau nennen. Bei p=13 kann dieser Schluss nicht übertragen werden.

### B5. Familie Z(p); K5

**Hergeleitet.** Die Menge S auf den Achsen besteht aus p Punkten. Der Kern von λ_g−λ_h hat Steigung gh, ein von null verschiedenes Quadrat. Die Sekanten von S haben entweder horizontale/vertikale Richtung oder Steigung −eQ, Nichtquadrate. Daher ist λ_g−λ_h bijektiv auf S. Die Klassen c_g=τ+λ_g(s) sind paarweise orthogonal. Bei einem Tripel identifiziert x=(λ_g−λ_h)(s) die p Punkte von S; die drei Klassen haben dann Form y,y−x,y−ψ(x). Zyklizität ist genau Affinität von ψ (übernommenes Lemma Q aus `P11_TRIPELZWANG_FABLE.md`, nachvollziehbar durch die gemeinsame Translationswirkung). Die Konstante ist null am Nullpunkt; S spannt die Ebene auf. Damit wäre das gleichbedeutend mit drei kollinearen Punkten (g,1/g) auf dem Kegelschnitt XY=1, ausgeschlossen.

Für Relationen der Ordnung m liefert binomisches Entwickeln wegen uw=0 die Bedingungen Σ_g a_g g^i=0 für −m≤i≤m, hinreichend für Σ_g a_g c_g^m=0. Mindestens k−(2m+1) linear unabhängige Koeffizientensätze, wenn dies positiv ist. Die Grade m liegen unter p; Potenzfunktionen verschiedener Grade sind unabhängig modulo Konstanten, so dass die Dimensionen addiert werden können. Ihre Summe ist floor((k−2)²/4).

**K5 – Präzisierung:** „Dasselbe für jede Teilmenge“ heißt mit der **neuen Klassenzahl** s=|G| und der Schranke floor((s−2)²/4), nicht der Relationenzahl der vollen Klasse. Nichtleere Teilnetze gemeint. Die Konstruktion aus quadratischen Orthomorphismen ist bekannte Bauart; der hier gegebene Ranguntergrenzen-Beweis für Relationen wurde nachvollzogen. Ein vollständiger Prioritätscheck der konkreten Formel ist nicht Gegenstand dieses Bündels.

**Nachgerechnet:** Ein eigenes kurzes Mod-p-Gaussprogramm (Anhang III) liefert die folgenden Ränge der unmittelbar aus der Formel konstruierten Inzidenzmatrizen:
| p | k | d | v |
|---|---:|---:|---:|
| 7 | 3 | 19 | 0 |
| 11 | 5 | 49 | 2 |
| 13 | 6 | 69 | 4 |
| 17 | 8 | 120 | 9 |
| 19 | 9 | 151 | 12 |
| 23 | 11 | 223 | 20 |

Das bestätigt die sechs Gleichheitswerte unabhängig. Keine Gleichheit für alle Primzahlen oder alle zyklenfreien Netze hergeleitet.

### B6. Kopplungslemma; K6

**Hergeleitet.** Für die p Wörter auf ℓ ist jede gemeinsame Koordinate j eine Bijektion auf das Alphabet. Daher liefert ein einziger Komponentenraum der Nullsummenfunktionen modulo Konstanten bereits eine surjektive Auswertung auf die gleichartigen Funktionen auf ℓ. Die Summe der k−1 Komponenten hat also Kern der Dimension (k−1)(p−2)−(p−2)=(k−2)(p−2). Eine Relation des Netzes N_i wird durch Weglassen ihrer i-Komponente in diesen Kern geschickt: auf ℓ ist die i-Komponente konstant und nach G haben alle Komponenten Summe 0. Die Einschränkung ist injektiv modulo konstanten Relationen, da eine Relation mit nur einer nichtkonstanten Komponente wegen der Surjektivität der Klasse unmöglich ist. Bei mehreren eingebetteten Räumen ist die Summe der Dimensionen größer als die Zieldimension genau die genannte hinreichende Bedingung für eine lineare Abhängigkeit ihrer Bilder. Für zwei folgt die angegebene untere Schnittdimension.

Rechnung für p=11:
| t | k | v≥ | dim Λ | kleinste erzwungene Zahl Netze | Überschuss |
|---|---:|---:|---:|---:|---:|
| 4 | 11 | 45 | 81 | 2 | 9 |
| 5 | 10 | 36 | 72 | 3 | 36 |
| 6 | 9 | 27 | 63 | 3 | 18 |
| 7 | 8 | 17 | 54 | 4 | 14 |

**K6 – Präzisierung:** Bei t=5 ist 2·36=72, „fehlt eine Dimension“ bedeutet, dass >72 statt ≥72 gebraucht würde. Es ist keinerlei positive Schnittdimension zweier Bilder erzwungen. Bei t=7 sind es 51 gegenüber 54 für drei Netze, also vier zusätzliche Dimensionen zum strikten Überschreiten. Diese Kopplung betrifft genau die gemeinsame Gerade ℓ und die identischen Spaltenalphabete auf ihr; die gemeinsamen Funktionstupel sind **nicht** automatisch Relationen im ganzen Dreierschnitt. Für zwei Schnitte können die fehlenden Komponenten unterschiedliche Funktionen auf unterschiedlichen Spalten sein. Das ist der bleibende Hebel, nicht bereits die Lösung. Im benachbarten Gram-Abschnitt ist „genau dann“ für paarweises |A∪B|≤t als Garantie allein aus OA-Axiomen zu lesen; besondere Codes können weitergehende feste Gram-Einträge besitzen. Keine zusätzliche Behauptung über vollständige Klassifikation gemischter Familien geprüft.

---

## Teil 2 – Was sich ergibt (vermutet, keine neuen Beweise)

1. **Rangroute anders zuschneiden.** Der Moorhouse-Katalog legt nahe, dass der t=6-Engpass (unter der Zuwachsvermutung Rang 39 in allen Viererteilnetzen) nicht über eine Relation mit vier Bijektionen gesucht werden sollte. Interessanter sind Relationenräume mit ausschließlich 0- oder 3-Bijektionen-Typen und ihre gleichzeitigen Einschränkungen auf überlappende Viererklassen. Ob diese Typen im relevanten Netz tatsächlich erzwungen oder ausgeschlossen werden können, bleibt offen.
2. **Symmetrie als Folge von Kopplung, nicht weitere isolierte Symmetriesuche.** Der durch zwei vollständige Aufzählungen gesicherte Siebener-Netzsatz ist ein echter scharfer Filter. Vermutet lohnt es sich mehr, über mehrere verkürzte Schnitte eine gemeinsame Ordnung-5-Wirkung zu erzwingen, als immer größere isolierte symmetrische Netze zu klassifizieren. Ein hypothetischer Code mit trivialen lokalen Gruppen passiert alle heutigen Filter.
3. **Stufe 7 mit Translation.** A⁺ zeigt, dass sechs Spalten allein nicht genügen. Vermutet ist die nächste gut falsifizierbare Frage, ob ein zyklenfreier Siebenspalten-Code mit Translation eine Kegel-Punktierung oder eine andere der vollständig ausgeschlossenen Sechsspalten-Normalformen erzwingt. Der bisherige Kegelbeweis liefert dafür noch keine allgemeine Strukturaussage.

---

## Reproduktionsanhänge

Die folgenden Dateien sind eigenständige Programme. Codeblöcke jeweils unverändert unter dem angegebenen Dateinamen speichern. Kein Repo-Checkout und keine Daten aus fremden Programmausgaben erforderlich. Aufruf:

```sh
g++ -O3 -march=native -std=c++17 phase.cpp -o phase
./phase 7
./phase 8
g++ -O3 -std=c++17 cone_check.cpp -o cone_check
./cone_check
python3 zcheck.py
```

Der Phasenlauf kann einige Minuten pro Klassenzahl beanspruchen. Das Fortschrittsprotokoll landet auf stderr und die deterministischen Treffer auf stdout. Die Zahl der rekursiven Suchknoten ist nur ein interner Zähler und nicht mit Astras Paarzahl vergleichbar.

### I. phase.cpp – unabhängiger Volltest

| p | k | Büschel | Vertreter | Lösungen an Vertretern | gewichtet | affine Untergrenze | Wandzeit (s) |
|---|---:|---:|---:|---:|---:|---:|---:|
| 11 | 7 | 27024 | 162 | 52 | 2520 | 2520 | 251,097 |
| 11 | 8 | 72720 | 333 | 36 | 2520 | 2520 | 162,976 |

Zwei vollständige Läufe, Exitcode 0. Die Rohzahlen sind dieselben wie bei Astra. Die Laufzeiten sind Einzelmessungen in der verwendeten Umgebung, mit etwas Überlappung beim Start des zweiten Laufs.

```cpp
#include <array>
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <vector>
#include <unordered_map>
#include <chrono>
using namespace std;
using U=uint64_t;
using Mask=uint32_t;
constexpr int p=11,h=5,m=50;
using Perm=array<int,p>;
struct Phase{U a=0,b=0; void put(int i,int q){if(i<12)a|=U(q)<<(3*i);else b|=U(q)<<(3*(i-12));}int get(int i)const{return i<12?(a>>(3*i))&7:(b>>(3*(i-12)))&7;}};
struct Block{Mask mask;vector<Phase> L;};
struct Entry{int i,j;U a,b;};
struct Domain{int cls;vector<Entry> e;};
struct UF{vector<int> a;UF(int n):a(n){iota(a.begin(),a.end(),0);}int root(int i){return a[i]==i?i:a[i]=root(a[i]);}void join(int i,int j){i=root(i);j=root(j);if(i!=j)a[j]=i;}};
int orb[p][p],ph[p][p]; Mask full=(1u<<24)-1,origin[m];
vector<Perm> E;int mult[m][m],iv[m];vector<Block> blocks;vector<int> idx(1<<24,-1);long long linecount=0;
int pc(Mask x){return __builtin_popcount(x);}int bc(U x){return __builtin_popcountll(x);}U bit(int x,int y){return 1u<<orb[x][y];}
int id(const Perm& f){auto it=find(E.begin(),E.end(),f);assert(it!=E.end());return it-E.begin();}
Perm comp(const Perm& a,const Perm& b){Perm f;for(int x=0;x<p;x++)f[x]=a[b[x]];return f;}
Perm inverse(const Perm& a){Perm b;for(int x=0;x<p;x++)b[a[x]]=x;return b;}
void prepare(){
 for(auto& row:orb)fill(begin(row),end(row),-1);int next=0;
 for(int x=0;x<p;x++)for(int y=0;y<p;y++)if((x||y)&&orb[x][y]<0){int u=x,v=y;for(int k=0;k<h;k++){orb[u][v]=next;ph[u][v]=k;u=3*u%p;v=3*v%p;}next++;}
 assert(next==24);
 for(int a=1;a<p;a++)for(int b=1;b<p;b++){Perm f{};int x=1,y=2,z=a,w=b;for(int i=0;i<h;i++){f[x]=z;f[y]=w;x=3*x%p;y=3*y%p;z=3*z%p;w=3*w%p;}Perm s=f;sort(s.begin(),s.end());if(adjacent_find(s.begin(),s.end())==s.end())E.push_back(f);}
 assert(E.size()==50&&E[0][1]==1&&E[0][2]==2);for(int i=0;i<m;i++){origin[i]=bit(1,E[i][1])|bit(2,E[i][2]);iv[i]=id(inverse(E[i]));for(int j=0;j<m;j++)mult[i][j]=id(comp(E[i],E[j]));}
}
void genpencil(int need,int start,Mask used,U key,vector<U>& out){if(!need){out.push_back(key);return;}for(int i=start;i<m;i++)if(!(used&origin[i]))genpencil(need-1,i+1,used|origin[i],key|(U(1)<<i),out);}
vector<pair<U,int>> reps(int r){vector<U> all;genpencil(r-1,1,origin[0],1,all);unordered_map<U,int> lookup;for(int i=0;i<(int)all.size();i++)lookup.emplace(all[i],i);UF d(all.size());
 vector<array<int,m>> actions;
 // Independent orbit closure under every elementary normalizer generator.
 vector<Perm> gens;
 for(auto ab: {pair<int,int>(3,2),pair<int,int>(1,6),pair<int,int>(2,1)}){Perm f{};int x=1,y=2,a=ab.first,b=ab.second;for(int i=0;i<h;i++){f[x]=a;f[y]=b;x=3*x%p;y=3*y%p;a=3*a%p;b=3*b%p;}gens.push_back(f);}
 Perm u{};for(int a:{1,2}){int x=a,b=a;for(int i=0;i<h;i++){u[x]=b;x=3*x%p;b=9*b%p;}}gens.push_back(u);
 for(auto g:gens){array<int,m>a;auto inv=inverse(g);for(int i=0;i<m;i++)a[i]=id(comp(g,comp(E[i],inv)));actions.push_back(a);}
 for(int i=0;i<(int)all.size();i++){
  vector<int> z;for(U b=all[i];b;b&=b-1)z.push_back(__builtin_ctzll(b));
  U a=0;for(int v:z)a|=U(1)<<iv[v];d.join(i,lookup.at(a));
  for(int v:z){a=0;for(int w:z)a|=U(1)<<mult[iv[v]][w];d.join(i,lookup.at(a));}
  for(auto& act:actions){a=0;for(int v:z)a|=U(1)<<act[v];d.join(i,lookup.at(a));}
 }
 // Lexicographic first sorted list is the pencil order used by Astra.
 auto less=[](U a,U b){if(a==b)return false;U low=(a^b)&-(a^b);return bool(a&low);};
 vector<U> best(all.size(),0);vector<int> weight(all.size(),0);for(int i=0;i<(int)all.size();i++){int k=d.root(i);weight[k]++;if(!best[k]||less(all[i],best[k]))best[k]=all[i];}
 vector<pair<U,int>> out;for(int i=0;i<(int)all.size();i++)if(weight[i])out.push_back({best[i],weight[i]});sort(out.begin(),out.end(),[&](auto a,auto b){return less(a.first,b.first);});int sum=0;for(auto a:out)sum+=a.second;assert(sum==(int)all.size());
 cout<<"pencils "<<all.size()<<" representatives "<<out.size()<<" weightsum "<<sum<<endl;return out;
}
void genline(int x,Mask usedY,Mask usedO,Phase phase){
 if(x==p){int j=idx[usedO];if(j<0){idx[usedO]=j=blocks.size();blocks.push_back({usedO,{}});}blocks[j].L.push_back(phase);linecount++;return;}
 for(int y=0;y<p;y++)if(!(usedY>>y&1)&&!(usedO&bit(x,y))){Phase q=phase;q.put(orb[x][y],ph[x][y]);genline(x+1,usedY|1u<<y,usedO|bit(x,y),q);}
}
void lines(){for(int a:{1,2}){Phase f;f.put(orb[0][a],ph[0][a]);genline(1,1u<<a,bit(0,a),f);}size_t mx=0;for(auto& b:blocks)mx=max(mx,b.L.size());cout<<"line phase assignments "<<linecount<<" masks "<<blocks.size()<<" max block "<<mx<<endl;assert(mx<=64);}
bool orth(const Phase&x,const Phase&y,Mask common){int seen=0;while(common){int i=__builtin_ctz(common);common&=common-1;int d=x.get(i)-y.get(i);if(d<0)d+=h;int b=1<<d;if(seen&b)return false;seen|=b;}return true;}
U compat(const Phase& a,Mask ma,int ib,U mask){auto& b=blocks[ib];Mask c=ma&b.mask;assert(pc(c)==h);U o=0;for(U x=mask;x;x&=x-1){int j=__builtin_ctzll(x);if(orth(a,b.L[j],c))o|=U(1)<<j;}return o;}
U avail(int i){size_t n=blocks[i].L.size();return n==64?~U(0):(U(1)<<n)-1;}
long long cost(const Domain& d){long long n=0;for(auto a:d.e)n+=(long long)bc(a.a)*bc(a.b);return n;}
long long ans=0,nodes=0;
void search(vector<Domain> dom){nodes++;if(dom.empty()){ans++;return;}
 int first=0;long long best=cost(dom[0]);for(int i=1;i<(int)dom.size();i++){long long x=cost(dom[i]);if(x<best){best=x;first=i;}}if(!best)return;
 Domain selected=move(dom[first]);dom.erase(dom.begin()+first);
 // With one class left, choices from each pair's two phase domains are independent.
 if(dom.empty()){ans+=best;return;}
 for(auto e:selected.e){Mask ma=blocks[e.i].mask,mb=blocks[e.j].mask;
  vector<Domain> reduced;bool ok=true;
  for(auto& d:dom){Domain z{d.cls,{}};for(auto f:d.e)if(pc(ma&blocks[f.i].mask)==h&&pc(ma&blocks[f.j].mask)==h&&pc(mb&blocks[f.i].mask)==h&&pc(mb&blocks[f.j].mask)==h)z.e.push_back(f);if(z.e.empty()){ok=false;break;}reduced.push_back(move(z));}
  if(!ok)continue;
  // Pick one phase variable per class orbit; use MRV propagation after the pair.
  for(U aa=e.a;aa;aa&=aa-1){auto& a=blocks[e.i].L[__builtin_ctzll(aa)];vector<Domain> A;bool good=true;
   for(auto& d:reduced){Domain z{d.cls,{}};for(auto f:d.e){U u=compat(a,ma,f.i,f.a);if(!u)continue;U v=compat(a,ma,f.j,f.b);if(v)z.e.push_back({f.i,f.j,u,v});}if(z.e.empty()){good=false;break;}A.push_back(move(z));}
   if(!good)continue;
   for(U bb=e.b;bb;bb&=bb-1){auto& b=blocks[e.j].L[__builtin_ctzll(bb)];vector<Domain> B;bool fit=true;
    for(auto& d:A){Domain z{d.cls,{}};for(auto f:d.e){U u=compat(b,mb,f.i,f.a);if(!u)continue;U v=compat(b,mb,f.j,f.b);if(v)z.e.push_back({f.i,f.j,u,v});}if(z.e.empty()){fit=false;break;}B.push_back(move(z));}
    if(fit)search(move(B));
   }
  }
 }
}
long long solve(U key){vector<int> q;for(U x=key;x;x&=x-1)q.push_back(__builtin_ctzll(x));vector<Domain> D;for(int e:q)D.push_back({e,{}});
 for(int j=0;j<(int)blocks.size();j++){Mask m=blocks[j].mask;if(!(m&bit(0,1)))continue;int miss=-1;bool ok=true;
  for(int c=0;c<(int)q.size();c++){int s=pc(m&origin[q[c]]);if(s==2||(s==0&&miss>=0)){ok=false;break;}if(s==0)miss=c;}
  if(!ok||miss<0)continue;int a=idx[full^origin[q[miss]]^m];if(a<0)continue;D[miss].e.push_back({j,a,avail(j),avail(a)});
 }
 ans=0;search(move(D));return ans;
}
int main(int argc,char**argv){int k=argc>1?atoi(argv[1]):7;prepare();auto R=reps(k-2);lines();long long raw=0,weighted=0;int done=0;for(auto [key,w]:R){auto a=solve(key);raw+=a;weighted+=a*w;done++;if(a)cout<<"hit rep "<<done-1<<" pencil "<<key<<" weight "<<w<<" count "<<a<<endl;if(done%10==0)cerr<<"progress "<<done<<"/"<<R.size()<<" nodes "<<nodes<<endl;}
 cout<<"k "<<k<<" raw "<<raw<<" weighted "<<weighted<<" nodes "<<nodes<<endl;}

```

Ausgabe k=7:

```text
pencils 27024 representatives 162 weightsum 27024
line phase assignments 972400 masks 65520 max block 45
hit rep 15 pencil 17041441 weight 100 count 4
hit rep 16 pencil 67373089 weight 100 count 4
hit rep 21 pencil 17180133409 weight 100 count 4
hit rep 43 pencil 83888161 weight 50 count 4
hit rep 48 pencil 17196648481 weight 100 count 4
hit rep 49 pencil 137455732769 weight 100 count 4
hit rep 101 pencil 34360002625 weight 50 count 4
hit rep 102 pencil 4398046775361 weight 25 count 4
hit rep 159 pencil 4398063552513 weight 1 count 20
k 7 raw 52 weighted 2520 nodes 615
```

Ausgabe k=8:

```text
pencils 72720 representatives 333 weightsum 72720
line phase assignments 972400 masks 65520 max block 45
hit rep 75 pencil 84150305 weight 120 count 4
hit rep 81 pencil 17196910625 weight 120 count 4
hit rep 82 pencil 137455994913 weight 60 count 4
hit rep 83 pencil 4398063552545 weight 30 count 4
hit rep 85 pencil 17247242273 weight 60 count 4
hit rep 86 pencil 137506326561 weight 30 count 4
hit rep 88 pencil 281475044083745 weight 120 count 4
hit rep 102 pencil 281492156844065 weight 30 count 4
hit rep 183 pencil 154635601953 weight 60 count 4
k 8 raw 36 weighted 2520 nodes 570
```

### II. cone_check.cpp – direkte Kegelprüfung und exakter Erweiterungstest

```cpp
#include <array>
#include <vector>
#include <algorithm>
#include <iostream>
#include <set>
#include <cassert>
#include <numeric>
#include <map>
using namespace std;
using Row=vector<int>;
const int p=11;
vector<Row> AS={{0,1,1,2},{1,0,2,1},{1,1,3,3},{1,2,10,7},{1,3,6,4},{1,4,5,2},{1,5,7,0},{1,6,9,5},{1,7,8,6},{1,8,4,9},{1,9,0,8},{1,10,1,10}};
vector<Row> BS={{0,1,7,7},{1,0,1,4},{1,1,8,0},{1,2,4,7},{1,3,0,3},{1,4,3,2},{1,5,6,10},{1,6,7,5},{1,7,2,6},{1,8,10,9},{1,9,9,1},{1,10,5,8}};
vector<Row> APS(){auto a=AS;int x[]={2,2,4,5,7,6,1,8,10,3,9,0};for(int i=0;i<12;i++)a[i].push_back(x[i]);return a;}
vector<Row> words(vector<Row> S){set<Row>a;for(auto v:S)for(int t=0;t<p;t++)for(int l=0;l<p;l++){Row r={t};for(int x:v)r.push_back((t+l*x)%p);a.insert(r);}return {a.begin(),a.end()};}
bool cyclic(const array<array<int,p>,p>& L){array<int,p> inv;for(int y=0;y<p;y++)inv[L[0][y]]=y;set<array<int,p>> rs;for(auto r:L){array<int,p>x;for(int j=0;j<p;j++)x[j]=r[inv[j]];rs.insert(x);}assert(rs.size()==p);array<int,p> one,g; iota(one.begin(),one.end(),0);for(auto r:rs)if(r!=one){g=r;break;}set<array<int,p>> generated;auto x=one;for(int k=0;k<p;k++){generated.insert(x);for(int j=0;j<p;j++)x[j]=g[x[j]];}return generated==rs;}
void checkOA(const vector<Row>& C){int n=C[0].size();assert(C.size()==1331);for(int a=0;a<n;a++)for(int b=a+1;b<n;b++)for(int c=b+1;c<n;c++){vector<int> hits(1331);for(auto& x:C)hits[121*x[a]+11*x[b]+x[c]]++;assert(all_of(hits.begin(),hits.end(),[](int h){return h==1;}));}int cyc=0,total=0;for(int i=0;i<n;i++)for(int v=0;v<p;v++)for(int a=0;a<n;a++)if(a!=i)for(int b=a+1;b<n;b++)if(b!=i)for(int c=b+1;c<n;c++)if(c!=i){array<array<int,p>,p> L;for(auto& r:L)r.fill(-1);for(auto& r:C)if(r[i]==v){assert(L[r[a]][r[b]]==-1);L[r[a]][r[b]]=r[c];}for(auto r:L)assert(find(r.begin(),r.end(),-1)==r.end());cyc+=cyclic(L);total++;}cout<<"n "<<n<<" OA yes, cyclic "<<cyc<<"/"<<total<<endl;assert(!cyc);}
// All possible new-symbol fibres are exact covers of pair-value items.
struct DLX{vector<int> l,r,u,d,col,row,size;int m;vector<int> sel;vector<vector<int>> ans;long long nodes=0;
 DLX(int m):m(m){l.resize(m+1);r.resize(m+1);u.resize(m+1);d.resize(m+1);col.resize(m+1);row.resize(m+1,-1);size.resize(m+1);for(int i=0;i<=m;i++){l[i]=(i?i-1:m);r[i]=(i==m?0:i+1);u[i]=d[i]=i;col[i]=i;}}
 void add(int v,const vector<int>& a){int first=-1,last=-1;for(int z:a){int c=z+1,i=l.size();l.push_back(i);r.push_back(i);u.push_back(u[c]);d.push_back(c);col.push_back(c);row.push_back(v);d[u[c]]=i;u[c]=i;size[c]++;if(first==-1)first=i;else{r[last]=i;l[i]=last;r[i]=first;l[first]=i;}last=i;}}
 void cover(int c){r[l[c]]=r[c];l[r[c]]=l[c];for(int i=d[c];i!=c;i=d[i])for(int j=r[i];j!=i;j=r[j]){u[d[j]]=u[j];d[u[j]]=d[j];size[col[j]]--;}}
 void unc(int c){for(int i=u[c];i!=c;i=u[i])for(int j=l[i];j!=i;j=l[j]){size[col[j]]++;u[d[j]]=j;d[u[j]]=j;}r[l[c]]=c;l[r[c]]=c;}
 void solve(){nodes++;if(r[0]==0){auto a=sel;sort(a.begin(),a.end());ans.push_back(move(a));return;}int c=r[0];for(int j=r[c];j;j=r[j])if(size[j]<size[c])c=j;if(!size[c])return;cover(c);for(int i=d[c];i!=c;i=d[i]){sel.push_back(row[i]);for(int j=r[i];j!=i;j=r[j])cover(col[j]);solve();for(int j=l[i];j!=i;j=l[j])unc(col[j]);sel.pop_back();}unc(c);}
};
void extend(const vector<Row>& C){int n=C[0].size(),k=n*(n-1)/2;DLX X(121*k);for(int i=0;i<(int)C.size();i++){vector<int> a;int j=0;for(int u=0;u<n;u++)for(int v=u+1;v<n;v++,j++)a.push_back(j*121+C[i][u]*11+C[i][v]);X.add(i,a);}X.solve();for(auto& a:X.ans)assert(a.size()==121);sort(X.ans.begin(),X.ans.end());assert(adjacent_find(X.ans.begin(),X.ans.end())==X.ans.end());DLX Y(C.size());map<int,int> h;vector<int> frequency(C.size());for(int i=0;i<(int)X.ans.size();i++){Y.add(i,X.ans[i]);for(int j:X.ans[i])frequency[j]++;}for(int x:frequency)h[x]++;Y.solve();cout<<"net fibres="<<X.ans.size()<<" nodes="<<X.nodes<<" covers="<<Y.ans.size()<<" zero-word fibres="<<frequency[0]<<" word1 fibres="<<frequency[1]<<" histogram:";for(auto [x,y]:h)cout<<" "<<x<<":"<<y;cout<<endl;}
int main(){for(auto a:{AS,BS,APS()}){auto C=words(a);checkOA(C);extend(C);}}

```

Ausgabe (Exitcode 0):

```text
n 5 OA yes, cyclic 0/220
net fibres=17 nodes=5938 covers=1 zero-word fibres=7 word1 fibres=1 histogram: 1:660 2:660 7:11
n 5 OA yes, cyclic 0/220
net fibres=51 nodes=10221 covers=0 zero-word fibres=31 word1 fibres=2 histogram: 2:550 3:550 14:220 31:11
n 6 OA yes, cyclic 0/660
net fibres=6 nodes=1283 covers=0 zero-word fibres=6 word1 fibres=0 histogram: 0:660 1:660 6:11
```

### III. zcheck.py – unabhängige Rangprüfung Z(p)

```python
def rank(a,p):
    a=[r[:] for r in a]; k=0
    for j in range(len(a[0])):
        i=next((i for i in range(k,len(a)) if a[i][j]%p),None)
        if i is None:continue
        a[k],a[i]=a[i],a[k]
        inv=pow(a[k][j]%p,-1,p)
        a[k]=[(z*inv)%p for z in a[k]]
        for i in range(k+1,len(a)):
            t=a[i][j]%p
            if t:a[i]=[(x-t*y)%p for x,y in zip(a[i],a[k])]
        k+=1
        if k==len(a):break
    return k
for p in (7,11,13,17,19,23):
    q=sorted({x*x%p for x in range(1,p)})
    e=next(x for x in range(1,p) if (-x)%p not in q)
    S=[(u,0) for u in [0]+q]+[(0,e*w%p) for w in q]
    C=[[ (t+g*u+w*pow(g,-1,p))%p for g in q] for u,w in S for t in range(p)]
    k=len(q)
    M=[[int(c[j]==a) for j in range(k) for a in range(p)] for c in C]
    d=rank(M,p)
    assert k*(p-1)+1-d==(k-2)**2//4
    print(p,k,d,k*(p-1)+1-d)
```

Ausgabe (Exitcode 0):

```text
7 3 19 0
11 5 49 2
13 6 69 4
17 8 120 9
19 9 151 12
23 11 223 20
```
