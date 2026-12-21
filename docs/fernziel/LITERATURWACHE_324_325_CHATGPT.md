# Literaturwache zu Nr. 324/325: nichtlineare MDS-Codes über neun Symbolen

**21.12.2026 · ChatGPT, normaler Chat mit GPT-6.2 Sol (nicht Dot; Korrektur Justus) · Ein Ziel: Prioritätsprüfung.** Nur gelesen, keine Änderung im Repo. Keine Gegenlese der Programme von Opus.

## 0. Urteil

| Frage | Urteil | Maßgeblicher Befund |
|---|---|---|
| 1. Kein `(11,9⁵,7)₉` / OA(59049;5,11,9), Index 1 | **Teilweise** | Für lineare und über GF(3) additive Codes bekannt [4,7]; für beliebige Codes keine Fundstelle gefunden. |
| 2. Kein `(11,9⁶,6)₉` / OA(531441;6,11,9), Index 1 | **Teilweise** | Analog [4,7]; für beliebige Codes keine Fundstelle gefunden. |
| 3. Je eine Klasse `(9,9³,7)₉` und `(10,9⁴,7)₉` | **Teilweise** | Für lineare bzw. additiv darstellbare Codes bekannt [4,7]. Der erste Fall ist eine *Laguerre near-plane* der Ordnung 9. Die unbeschränkte Eindeutigkeit beider Fälle wurde nicht gefunden. Zur einschlägigen bedingten Literatur siehe §3. |
| 4. Nichtlineare `(8,9³,6)₉`, `(9,9⁴,6)₉`, `(10,9⁵,6)₉` | **Teilweise** | Der erste existiert nach [4] explizit (additiv, nicht zu einem GF(9)-linearen Code äquivalent). Für die beiden längeren Parameter wurde kein nichtlinearer Code in der Literatur gefunden; diese beiden neuen Klassen wären nach [4] sogar nicht zu GF(3)-additiven Codes äquivalent, falls die behauptete Nichtäquivalenz zu linearen Codes hält. |
| 5. ρ(PRS(10,4)₉)=5 und ρ(PRS(10,5)₉)=4 | **Bekannt** | Direkte Folgerung von Dür 1994 [5] und Hirschfeld–Storme 2001, Tab. 3.7 [7]. Gilt unabhängig davon, dass Dürs in Zhang–Wan wiedergegebene explizite Dimensionsintervalle diese beiden Zellen nicht erfassen. |

**Einordnung:** Im Gegensatz zu Nr. 317 ist hier keine publizierte Erledigung der beiden unbeschränkten Nichtexistenzaussagen aufgefunden worden. Der Kern einer möglichen neuen Einreichung liegt jedoch in der unbeschränkten Klassifikation, insbesondere der nichtadditiven Äquivalenzklasse bei Länge 10, und nicht in den Radien, den linearen Fällen oder in der bloßen Existenz eines nichtlinearen Codes bei Länge 8. Das ist ein negativer Suchbefund innerhalb einer begrenzten Literaturwache, keine Aussage „nachweislich offen“ oder „erstmals bewiesen“.

**Abbruch:** 15 gezielt ausgewertete Fachpublikationen (Verzeichnis §7; verschiedene Fassungen derselben Arbeit zählen als eine). Kein Treffer zu 1 oder 2 *ohne* Linearitäts-/Additivitätsannahme, daher kein vorzeitiger Stopp. Suchtreffer außerhalb des Verzeichnisses wurden nicht als Belege herangezogen. Teilweise waren nur Abstract bzw. relevante Originalpassagen verfügbar; dies ist jeweils angegeben.

## 1. Projektgrundlage und Begriffe

Gelesen (main, Blob-SHAs, keine Änderung):
- [MDS_Q9_REST_OPUS.md](https://github.com/Justus42/covering-arrays-theory/blob/main/docs/fernziel/MDS_Q9_REST_OPUS.md), Blob `c293282828ff9309d8f86fe6dd2978392f197b5a`, insbesondere §§2–3, 6 und 8.
- [R3_TQ_ABNAHME_2_CLAUDE.md](https://github.com/Justus42/covering-arrays-theory/blob/main/docs/fernziel/R3_TQ_ABNAHME_2_CLAUDE.md), Blob `b83e132c31432f59b640164835c9ac31bea64775`, Nachtrag 134.
- [LITERATURWACHE_317_DOT.md](https://github.com/Justus42/covering-arrays-theory/blob/main/docs/fernziel/LITERATURWACHE_317_DOT.md), Blob `183d8f131bce41bb9d542c89305103a07a11c320`.

Ein (n,9ᵏ,n−k+1)₉-MDS-Code ist ein OA(9ᵏ;k,n,9) mit Index 1. „Unbeschränkt“ bedeutet hier: keine auf dem Alphabet vorgegebene algebraische Struktur. Äquivalenz meint Permutationen der Koordinaten und unabhängige Symbolpermutationen in jeder Koordinate, wie bei OA-Isomorphie bzw. Kokkala–Östergård [1, §1]. „Nichtlinear“ ist für die Neuheitsfrage als **zu keinem GF(9)-linearen Code äquivalent** zu verstehen. Bloß nichtlineare Repräsentanten einer linearen Klasse sind nicht der interessante Befund.

„Additiv“ bei [4] bedeutet eine additive Untergruppe von GF(9)ⁿ, also GF(3)-linear (Theorem 2 im arXiv-v1 / §3 der Autorenfassung). Andere mögliche Gruppenstrukturen auf einem neunelementigen Alphabet, insbesondere Z/9Z, sind nicht durch diese Verwendung automatisch mitgemeint.

## 2. Punkte 1 und 2: Nichtexistenz bei Länge 11

### 2.1 Was bereits bekannt ist

Ball–Gamboa–Lavrauw [4], arXiv:2012.06183v1, §7, Theorem 16 (in der späteren Autorenfassung Theorem 7.1), beweisen die MDS-Vermutung für additive Codes über GF(9). Für die hier nichttrivialen Dimensionen 5 und 6 und Distanz mindestens 3 heißt das unabhängig von einer GF(9)-Linearitätsannahme, aber **mit GF(3)-Additivität**, n ≤ 10. Das schließt beide Parameter aus, ebenso jede Hamming-äquivalente Darstellung eines solchen hypothetischen Codes.

Hirschfeld–Storme [7], §3, Tab. 3.7, Zeile q=9: Die maximale Länge eines Bogens in PG(N,9) ist 10 für N=2,3,4,5,6,7. Insbesondere sind 11-Bögen in PG(4,9) und PG(5,9) ausgeschlossen. Das ist der lineare Fall der beiden Fragen und wird überdies für §5 gebraucht. Die Tabelle bezieht sich auf Bögen in projektiven Räumen über dem Körper und gerade nicht auf beliebige OA.

Kokkala–Östergård [1], §1 und §4, Tabellen 1–4 (q=7,8): Ihre unbeschränkte Klassifikation endet bei Alphabetgröße 8. q=9 kommt im Zusammenhang mit den bereits klassifizierten zweidimensionalen Codes (MOLS) vor. Kokkala 2017 [2], §5.1, S. 33–35, Tab. 5.1–5.3, bestätigt diesen Umfang. Die Arbeit löst die MDS-Vermutung für q=7 und 8, nicht allgemein für q=9.

### 2.2 Egan–Wanless: vollständige Anfangsstufe, kein Endsatz

Egan–Wanless [3], §6, Tabellen 5 und 6 im arXiv-v2, geben für die Spezies (= Paratopismusklassen) folgende Zahlen:

| MOLS der Ordnung 9 | Alle Spezies | Maximale Spezies | Nicht maximale Spezies |
|---|---:|---:|---:|
| 6 | 15 | 0 | 15 |
| 5 | 56 | 36 | 20 |
| 4 | 96 | 22 | 74 |

Dies sind genau die Anfangszahlen der Ketten im Opus-Bericht. Ein Satz von l MOLS entspricht OA(81;2,l+2,9). Die Zuordnung zur Code-Spezies wird durch Aufnahme der Zeilen- und Spaltenkoordinaten und der Quadratsymbole gewonnen. Das MOLS-Erweiterungsproblem von [3] erweitert die Länge bei Stärke 2, nicht die Stärke durch Schichtvereinigung.

Für Frage 1 ergibt dreimalige Verkürzung (11→8, Dimension 5→2) eine 6-MOLS-Spezies. Für Frage 2 ergibt viermalige Verkürzung (11→7, Dimension 6→2) eine 5-MOLS-Spezies. Die publizierte Klassifikation deckt somit den Start, entscheidet aber weder die höheren Schichten noch die beiden Nichtexistenzfragen. Insbesondere bedeutet „maximale MOLS“ nur, dass kein weiteres lateinisches Quadrat orthogonal hinzugefügt werden kann. Daraus folgt nicht, dass der zugehörige Code nicht auf höhere Dimension angehoben werden kann. In der Studie sind keine entsprechenden höherdimensionalen MDS-Endresultate gefunden worden; auch die Volltextsuche nach „MDS“ ergibt keinen Treffer.

### 2.3 Was neu übrig bleibt

Es fehlt in den ausgewerteten Quellen die Aussage für beliebige Alphabetsymbole. Für 1 genügt die unbeschränkte Klassifikation in Frage 3 für (10,9⁴,7)₉, denn der Endradius ist schon bekannt. Für 2 benötigt man entweder unbeschränkte Informationen über alle (10,9⁵,6)₉-Codes oder einen anderen universellen Ausschluss. Der bloße lineare bzw. additive Ausschluss ist dafür nicht hinreichend.

Die Aussagen würden unmittelbar CAN(5,11,9) ≥ 59050 bzw. CAN(6,11,9) ≥ 531442 ergeben: Bei genau 9ᵏ Zeilen erzwingt die Überdeckung jeder k-Spaltenprojektion Index 1.

## 3. Punkt 3: Eindeutigkeit und der geometrische Namenswechsel

### 3.1 Lineares / additives Teilresultat

- [7], Tab. 3.7: Für q=9 sind alle 10-Bögen in PG(3,9) normale rationale Kurven. Also ist jeder lineare [10,4,7]₉-Code zum projektiven RS-Code äquivalent.
- [4], Tab. 3 (q=9): Bei Bogengröße 9 gibt es sowohl bei Punktbögen in PG(2,9) als auch bei Linienbögen in PG(5,3) je genau eine Klasse. Der entsprechende lineare [9,3,7]₉-Code ist der punktierte Kegelschnittcode. Ein 9-Punkt-Teilstück des Kegelschnitts existiert und liefert daher den Vertreter der einen Klasse, auch unter GF(3)-additiver Darstellung.
- [4], Text unmittelbar nach Tab. 3, vor Tab. 4 (spätere Autorenfassung S. 13–14), schließt nichtlinear-additiv darstellbare Codes mit k≥3, d≥4 bis auf die dort aufgezählten vier Parameter aus. [10,4,7]₉ gehört nicht dazu. Damit ergibt sich auch die additive Klassifikation der zweiten Zelle aus [4,7].

### 3.2 Der präzise Name: Laguerre near-plane

Steinke 1992 [10], S. 259, Theorem C, klassifiziert *Laguerre-Ebenen* der Ordnung 9 als miquelianisch. Dies ist der bereits bekannte Fall (10,9³,8)₉, also nicht die heutige Zelle (9,9³,7)₉.

Steinke 1998 [11], Abschnitt über Laguerre near-planes, definiert dagegen genau das heutige Objekt: q² Punkte in q Generatoren je q Punkte; jeder Kreis trifft jeden Generator einmal und je drei Punkte in verschiedenen Generatoren bestimmen einen Kreis. Ein OA(9³;3,9,9) mit Index 1 ist genau eine solche near-plane der Ordnung 9. Die Äquivalenz ist direkt: Punkte sind (Koordinate, Symbol), Generatoren die Koordinaten und Kreise die Codewörter. Die Isomorphie ist die OA-Äquivalenz.

Die alte Klassifikation voller Laguerre-Ebenen genügt nicht: Aus einer vollen Ebene entsteht durch Weglassen eines Generators eine near-plane, der Umkehrschluss erfordert jedoch einen Erweiterungssatz. Steinke 1998 weist auf Schwierigkeiten bei der Umkehrung hin; für Ordnung 4 werden ausdrücklich auch nicht erweiterbare near-planes konstruiert (nicht auf Ordnung 9 übertragbar).

**Gezielter Literaturhinweis mit offener Zugriffslücke:** Steinke 2000 [12], *Finite Laguerre Near-planes of Odd Order Admitting Desarguesian Derivations*, ist für den ersten Unterpunkt wesentlich näher als Steinke 1992. Den vollständigen Originaltext konnte ich nicht einsehen (DOI-Zugriff fehlgeschlagen). Steinkes eigener Bericht 1999 über near-planes der Ordnung 4 [13], §1, nennt präzise die zusätzliche Hypothese des Resultats: Es muss ein Punkt existieren, dessen abgeleitete Inzidenzstruktur zu einer **desarguesschen** affinen Ebene vervollständigt werden kann. Ohne diese Zusatzhypothese darf das Ergebnis nicht verwendet werden. Die Einleitung von [13] nennt ausdrücklich Laguerre semi-planes als verwandte Benennung und unterscheidet near-planes von den vollen Ebenen. Auch die 2002 publizierte Klassifikation der Ordnung 4 betrifft nicht q=9.

In unserem Fall entsteht aus einer near-plane durch Fixieren eines Punktes (Verkürzung) ein 8-spaltiges OA der Stärke 2, also ein Netz mit 8 Parallelklassen. Bruck [9] lässt es eindeutig zur affinen Ebene der Ordnung 9 ergänzen. Diese muss jedoch nicht desarguessch sein. Die in Opus nachgerechnete Elimination der übrigen Spezies ist daher nicht durch Bruck oder durch die genannte Zusatzhypothese von Steinke ersetzt. Für die Priorität der unbeschränkten Klassifikation ist [12] der wichtigste noch im Volltext zu beschaffende Titel; die Hypothese und die Übertragbarkeit auf q=9 samt nichtdesarguesschen Residuen sind gesondert zu prüfen.

### 3.3 Höhere Kreis- und Kettengeometrien

Ein Index-1-OA(9ᵏ;k,n,9) ist ein transversales k-Design mit n Gruppen der Größe 9: Jeder Block trifft jede Gruppe einmal; aus k Punkten in verschiedenen Gruppen entsteht genau ein Block. Dies ist auch die richtige algebraunabhängige Übersetzung für die Suche nach OA(6561;4,10,9) oder OA(59049;5,10,9).

- Adriaensen 2022 [14], Definition 2.1, nennt Möbius-, Laguerre- und Minkowski-Ebenen mit 0, 1 bzw. 2 Parallelrelationen; ihre Punktresiduen sind affine Ebenen, und drei paarweise nichtparallele Punkte bestimmen einen Kreis. Ovoidale Kreisgeometrien werden aus quadratischen Mengen in PG(3,q) gewonnen. Die Erweiterung auf Polynome höheren Grades in dieser Arbeit ist eine Extremalaussage zu Schnittfamilien, keine Klassifikation beliebiger Index-1-OA höherer Stärke. Die Minkowski-Ebene hat zudem (q+1)² Punkte und (q−1)q(q+1) Kreise, also andere Parameter.
- Blunck–Havlicek [15], §1, CS2 und CS3, verallgemeinern Kettengeometrien über Ringen. Im üblichen Fall bestimmen drei paarweise distante Punkte eine Kette; im verallgemeinerten Fall kann die Eindeutigkeit bereits für drei Punkte verloren gehen. Die hierbei auftretenden affinen Räume in Residuen sind keine Aussage zur Stärke 4 oder 5 beliebiger transversaler Designs.

Keine Fundstelle in diesen Linien, die ohne Zusatzannahmen die gesuchte Klassifikation OA(9⁴;4,10,9) oder die beiden Nichtexistenzen enthält. Insbesondere sind „höherdimensionale algebraische Modelle“ allein keine Klassifikation aller abstrakten Designs. Der Befund zu [12] bleibt eine ausdrückliche Einschränkung der Wache.

## 4. Punkt 4: nichtlineare Codes mit Mindestdistanz 6

### 4.1 Länge 8 ist bereits belegt

Ball–Gamboa–Lavrauw [4], Tab. 3 und anschließend (arXiv-v1 S. 17; spätere Autorenfassung S. 13), geben eine konkrete 6×16-Generatormatrix über GF(3) für einen (8,9³,6)₉-Code (je zwei Spalten entsprechen einem Symbol über GF(9)). Der Code ist nicht zu einem GF(9)-linearen Code PΓL-äquivalent und ist bis zu dieser geometrischen Äquivalenz der einzige solche additive Code der Parameter. Die Autoren geben zusätzlich eine Beschreibung in GF(9)-Koordinaten mit kubischen Frobenius-Termen.

Die zwei linearen Klassen bei n=8, k=3 sind ebenfalls in Tab. 3 bekannt (2 Punktbogenklassen bei Größe 8). Die Tabellenzeile für Linienbögen enthält 3 Klassen, also zwei lineare und einen zusätzlichen additiven Typ unter der angegebenen geometrischen Äquivalenz. Opus berichtet fünf unbeschränkte Klassen, davon zwei lineare. Die *Existenz* einer nichtlinearen Klasse ist also alt; eine vollständige Klassifikation mit fünf Klassen wäre ein anderer Befund. Ein konkreter Isomorphieabgleich des publizierten additiven Codes mit den drei nichtlinearen Repo-Vertretern wurde hier nicht vorgenommen.

**Äquivalenzpräzisierung (eigene elementare Folgerung für additive MDS-Codes, nicht als neues Literaturzitat):** [4, Theorem 5 bzw. 3.4 und anschließende Diskussion] unterscheidet PΓL-Äquivalenz von uneingeschränkter Koordinaten-/Symboläquivalenz; für allgemeine additive Codes wird die Umkehrung dort nicht vorausgesetzt. Für die hier interessanten additiven MDS-Codes mit k≥2 und n>k lassen sich beliebige Symbolpermutationen, die einen additiven MDS-Code auf einen additiven MDS-Code abbilden, nach Translationen zu GF(3)-linearen Symbolpermutationen normalisieren:

Wähle die ersten k Positionen als Informationsmenge und ziehe das Bild des Nullwortes vom Zielcode ab; dieses liegt im additiven Zielcode. Dann fixieren die Symbolpermutationen σᵢ null. Jede zusätzliche Koordinate j ist in beiden Codes von der Form Σᵢ Aᵢⱼ(xᵢ) bzw. Σᵢ Bᵢⱼ(yᵢ), wobei alle Aᵢⱼ und Bᵢⱼ additive Bijektionen von GF(9) sind (das MDS-Axiom bei Ersetzen einer Informationskoordinate durch j). Die Äquivalenz impliziert

σⱼ(Σᵢ Aᵢⱼ(xᵢ)) = Σᵢ Bᵢⱼ(σᵢ(xᵢ)).

Mit nur einem nichtnullen xᵢ gilt σⱼ Aᵢⱼ = Bᵢⱼ σᵢ. Mit zwei frei variierten Eingängen folgt σⱼ(u+v)=σⱼ(u)+σⱼ(v), da die Aᵢⱼ bijektiv sind. Also ist σⱼ GF(3)-linear; die Identität mit einem Eingang macht auch jedes σᵢ GF(3)-linear. Dasselbe gilt für alle weiteren j. Somit ist eine solche Äquivalenz durch einen GF(3)-linearen Wechsel in den Symbolblöcken und eine Koordinatenpermutation realisierbar und induziert eine projektiv-lineare Äquivalenz der Linienbögen. Das reicht hier aus, um den additiven Nichtlinearitätsbefund von [4] auch unter der breiteren OA-Äquivalenz zu verstehen.

### 4.2 Längen 9 und 10: die wichtige Abgrenzung

[4], spätere Autorenfassung S. 14, Text unmittelbar vor Tab. 4 (arXiv-v1 S. 18), klassifiziert die GF(3)-additiv darstellbaren, nicht GF(9)-linear darstellbaren MDS-Codes mit k≥3, d≥4. Es bleiben nur
- (7,9³,5)₉, (8,9³,6)₉,
- deren additive Duale (7,9⁴,4)₉, (8,9⁵,4)₉.

Namentlich wird der additive Lift (9,9⁴,6)₉ des (8,9³,6)₉-Codes ausgeschlossen. Die beiden gesuchten Parameter (9,9⁴,6)₉ und (10,9⁵,6)₉ fallen nicht in die Liste. **Falls** die Opus-Klassen zu keinem GF(9)-linearen Code Hamming-äquivalent sind, folgt daher bereits aus der publizierten Klassifikation, dass sie auch zu keinem GF(3)-additiven Code Hamming-äquivalent sind. Dazu muss man nicht zusätzlich eine vollständige Additivitätsprüfung für jede mögliche Symbolbeschriftung rechnen (wohl aber den Nichtlinearitäts- und Vollständigkeitsnachweis des Repos gegenlesen). Eine direkte Prüfung ist als Kontrolle willkommen.

Vorsicht: Die verkürzte Aussage „additive nichtlineare Codes über GF(9) haben höchstens Länge 8“ ist nur im hier einschlägigen Bereich k≥3, d≥4 richtig. [4], Tab. 4, gibt auch nichtklassische additive Codes bei k=2, n=9,10 und dual bei d=3 an. Für eine Einreichung die Bereichsbedingung stets nennen.

### 4.3 Glynn: nicht Reed–Solomon ist nicht nichtlinear

Glynn [8] hat bereits 1986 einen nichtklassischen 10-Bogen in PG(4,9) angegeben. [7], Theorem 3.2, reproduziert dessen Klassifikation: Jeder 10-Bogen in PG(4,9) ist entweder eine normale rationale Kurve oder projektiv äquivalent zum Glynn-Bogen

L = { (1,t,t²+ηt⁶,t³,t⁴) : t ∈ GF(9) } ∪ { (0,0,0,0,1) },  η⁴ = −1.

Beide liefern **GF(9)-lineare [10,5,6]₉-Codes**; der zweite ist nur nichtklassisch bzw. nicht-GRS. Der Glynn-Code kann deshalb nicht der dritte, wirklich nichtlineare Typ aus Opus §3 sein, sofern dessen Vergleich mit allen linearen Klassen korrekt ist. Die zwei linearen Klassen der Rechnung sind (bis zur geprüften Äquivalenz) die aus [7,8] bekannten; einen direkten Repräsentantenvergleich hat diese Literaturwache nicht ausgeführt.

## 5. Punkt 5: beide Überdeckungsradien sind bereits bekannt

Dür [5], *On the covering radius of Reed—Solomon codes*, Originalabstract (Volltext-Satznummer nicht verifiziert): Bei einem doppelt erweiterten RS-Code über GF(q), n=q+1, 3≤d≤q, ist ρ entweder d−1 oder d−2. Die Gleichheit ρ=d−2 gilt genau dann, wenn der (q+1)-Bogen der normalen rationalen Kurve in PG(d−2,q) vollständig ist. Es geht um die Prüfmatrixgeometrie, nicht die Erzeugermatrixgeometrie.

Hirschfeld–Storme [7], *The packing problem ... update 2001*, Tabellen 3.6–3.7; insbesondere Tab. 3.7, Zeile q=9: m(N,9)=10 für jedes N=2,...,7. Damit ist jeder 10-Bogen in PG(4,9) und PG(5,9) vollständig. Der Normalbogen ist ein solcher Bogen; folglich durch Dür:

| Code | d | Prüfmatrixgeometrie | ρ |
|---|---:|---|---:|
| PRS(10,4)₉ | 7 | PG(5,9) | 5 |
| PRS(10,5)₉ | 6 | PG(4,9) | 4 |

Dies ist eine unmittelbare Folgerung zweier alter publizierter Aussagen. Die Zahlen müssen nicht wörtlich in einer Radius-Tabelle stehen, um bekannt zu sein. [7] ist im Originaltext mit der exakten Tabellenzeile eingesehen. Der Beweis der in dieser Übersichtsarbeit zusammengetragenen alten Bogensätze wurde nicht erneut gegengelesen.

Zhang–Wan [6], Proposition 1.4 und Theorem 1.5 (arXiv-v1 S. 2), geben Dürs explizite Bereiche mit 2≤k<√q/4+39/16 oder 6√(q ln q)−2≤k≤q−2 wieder; bei q=9 ist der erste obere Grenzwert 51/16, der zweite Bereich leer. Ihr eigener Satz für q=p² deckt 2≤k≤2p−3 ab, bei p=3 also k≤3. Beide enthalten k=4,5 nicht. **Das sagt nichts über die Einzelfälle aus**, denn diese sind aus der alten Bogentabelle bekannt. Nachtrag 134 ist in genau diesem Sinne zu ergänzen.

Zusatz für den Endschritt bei Frage 2: Nicht nur PRS, sondern *jeder* lineare [10,5,6]₉-Code C hat ρ≤4. Gäbe es ein Wort u mit Abstand ≥5 von C, so ergäbe {(c+au,a): c∈C, a∈GF(9)} einen linearen [11,6,6]₉-MDS-Code. Bei a=0 haben Nichtnullwörter Abstand mindestens 6; bei a≠0 garantiert der Abstand von u zu C mindestens 5 in den ersten zehn Koordinaten, die Zusatzkoordinate liefert 1. Ein solcher Code ist durch [7] ausgeschlossen. Somit gilt die obere Schranke auch für den Glynn-Code. Das gleiche Argument liefert für lineare [10,4,7]₉-Codes ρ≤5. Es hängt nicht an einer neuen Suche nach Tiefenlöchern.

Für beliebige hypothetische längere Codes gilt dagegen nur das Verkürzungsargument: Wählt man eine Symbolschicht und ein Wort einer anderen Schicht, so muss das punktierte Wort von allen Wörtern der verkürzten Schicht Abstand mindestens d−1 haben. Deshalb schließt ρ≤d−2 eine solche Schicht als Start eines Lifts aus, unabhängig von Linearität des Lifts. Die nichtlineare (10,9⁵,6)₉-Klasse erfordert weiterhin einen eigenen universellen Endschritt.

## 6. Bruck 1963 im Original: Defizienz 2

R. H. Bruck [9], *Finite nets. II. Uniqueness and imbedding*, Pacific J. Math. 13 (1963), 421–457.

- Auf S. 422, Aussagen (A),(B), trennt Bruck Eindeutigkeit einer vorhandenen Vervollständigung (n>(d−1)²) von garantierter Existenz (n>p(d−1)).
- Gleichung (4.17), S. 441, im Originalscan geprüft:
  p(x) = x⁴/2 + x³ + x² + 3x/2.
- Theorem 4.3 und Korollar, S. 446–447: Ein Netz der Ordnung n mit Defizienz d≥2 und n>p(d−1) lässt sich **eindeutig** in eine affine Ebene der Ordnung n einbetten; der Komplementärgraph ist das komplementäre Netz. Die Bedingung ist strikt. Für d=1 gilt der gesonderte triviale Fall n>1.
- Für d=2: p(1)=4, mithin ist jedes Netz der Ordnung n>4 mit zwei fehlenden Parallelklassen eindeutig vervollständigbar. Die 6-MOLS(9) haben 8 Parallelklassen, Defizienz 10−8=2. Es gilt 9>4. Nach Anschluss der Ferngeraden ergibt sich also eine projektive Ebene der Ordnung 9, nicht automatisch die desarguessche.
- Für d=3: p(2)=23, somit greift der Existenzsatz bei n=9 nicht. Dies erklärt, warum die 5-MOLS-Kette die maximalen Spezies von [3] benötigt. Die Eindeutigkeitsaussage unter der Voraussetzung, dass eine Vervollständigung existiert, greift dagegen auch bei d=3, denn 9>4.
- S. 422 nennt Bruck die Existenzschranke für d=2 als scharf (mit Verweis auf Shrikhande); es ist keine pauschale Vervollständigbarkeit bei n=4 behauptet.

Damit war Opus' Zitat in §6 inhaltlich richtig; die Original-Fundstelle und der zusätzliche Eindeutigkeitsbefund liegen nun vor. Bruck ersetzt nicht die Schichtklassifikation bei t≥3.

## 7. Nachweis der ausgewerteten Quellen (15)

Bei „Original“ bedeutet „relevante Abschnitte“ ausdrücklich nicht das vollständige Lesen jedes Beweises.

1. J. I. Kokkala, P. R. J. Östergård, *Further Results on the Classification of MDS Codes*, Advances in Mathematics of Communications 10 (2016), 489–498. [DOI](https://doi.org/10.3934/amc.2016020), [arXiv:1504.06982](https://arxiv.org/pdf/1504.06982). Originalpreprint §§1–4 und Tabellen 1–4 geprüft.
2. J. I. Kokkala, *Computational Methods for Classification of Codes*, Aalto University, Dissertation 159/2017. [URN](https://urn.fi/URN:ISBN:978-952-60-7580-8), [Volltext](https://aaltodoc.aalto.fi/bitstreams/c0efcd4c-4022-4619-bf04-9d02c430e69b/download). Original, §5.1, S. 33–35 und Vermutung 1 eingesehen.
3. J. Egan, I. M. Wanless, *Enumeration of MOLS of small order*, Math. Comp. 85 (2016). [arXiv:1406.3681v2](https://arxiv.org/pdf/1406.3681). Original §6, Tab. 5/6, §7; Volltextsuche. Die verlinkten Datendateien wurden im Rahmen dieser Literaturwache nicht erneut geprüft.
4. S. Ball, G. Gamboa, M. Lavrauw, *On additive MDS codes over small fields*. [arXiv:2012.06183v1](https://arxiv.org/pdf/2012.06183), [spätere Autorenfassung](https://web.mat.upc.edu/simeon.michael.ball/smalladditiveAiM.pdf), Original §§3, 6–7, Tab. 3/4, Theorem 16 bzw. 7.1 geprüft.
5. A. Dür, *On the covering radius of Reed—Solomon codes*, Discrete Math. 126 (1994), 99–105. [DOI](https://doi.org/10.1016/0012-365X(94)90256-9). Originalabstract mit Äquivalenzsatz eingesehen; keine nummerierte Volltext-Satzstelle verifiziert.
6. J. Zhang, D. Wan, *On Deep Holes of Projective Reed-Solomon Codes*, 2016, [arXiv:1605.02423v1](https://arxiv.org/pdf/1605.02423), Original S. 2, Proposition 1.4 und Theorem 1.5.
7. J. W. P. Hirschfeld, L. Storme, *The packing problem in statistics, coding theory and finite projective spaces: update 2001*, in Finite Geometries (Developments in Mathematics 3), 2001, 201–246. [Autoren-PDF](https://cage.ugent.be/~ls/max2000finalprocfilejames.pdf), §3, Theorem 3.2 und Tab. 3.7 (PDF S. 11), Originalübersicht eingesehen. Ältere Primärbeweise der Tabelle nicht einzeln erneut aufgesucht.
8. D. G. Glynn, *The non-classical 10-arc of PG(4,9)*, Discrete Math. 59 (1986), 43–51, [DOI](https://doi.org/10.1016/0012-365X(86)90067-1). Originalabstract; exakte Klassifikation aus [7], Theorem 3.2, nicht aus einer vorgetäuschten Lektüre des kompletten Glynn-Originals.
9. R. H. Bruck, *Finite nets. II. Uniqueness and imbedding*, Pacific J. Math. 13 (1963), 421–457. [Originalscan](https://msp.org/pjm/1963/13-2/pjm-v13-n2-p05-s.pdf), S. 422, 441, 446–447, insbesondere (4.17) und Korollar zu Theorem 4.3. Gelesen und Formel anhand des Scans geprüft.
10. G. F. Steinke, *A Remark on Benz Planes of Order 9*, Ars Combin. 34 (1992), 257–267. [Originalscan, S. 259](https://combinatorialpress.com/article/ars/Volume%20034/volume-34-paper-26.pdf#page=3), Theorem C erneut visuell eingesehen.
11. G. F. Steinke, *Finite Möbius near-planes*, Australas. J. Combin. 18 (1998), 77–96. [Autorenversion](https://ir.canterbury.ac.nz/server/api/core/bitstreams/6b12d8ad-34ca-496d-ad18-91d0f2b9431d/content), Abschnitt zu Laguerre near-planes (Scan S. 17–20), eingesehen.
12. G. F. Steinke, *Finite Laguerre Near-planes of Odd Order Admitting Desarguesian Derivations*, Eur. J. Combin. 21 (2000), 543–554. [DOI](https://doi.org/10.1006/eujc.1999.0354), [Abstract/Metadaten](https://www.researchgate.net/publication/220296131_Finite_Laguerre_Near-planes_of_Odd_Order_Admitting_Desarguesian_Derivations). Kein verfügbarer vollständiger Originaltext; Geltungsbereich zusätzlich aus dem eigenen Bericht [13], §1.
13. G. F. Steinke, *Laguerre near-planes of order four*, Research Report (1999); verwandte publizierte Fassung *A classification of Laguerre near-planes of order four*, Australas. J. Combin. 25 (2002), 145–166. [Original-Research-Report](https://ir.canterbury.ac.nz/server/api/core/bitstreams/ef72cbd9-7932-4abf-9641-165b546b2efc/content), §1 und Literaturverzeichnis eingesehen; Zeitschriftenfassung nicht gesondert geprüft.
14. S. Adriaensen, *Erdős-Ko-Rado theorems for ovoidal circle geometries and polynomials over finite fields*, Linear Algebra Appl. 643 (2022), 1–38. [DOI](https://doi.org/10.1016/j.laa.2022.02.013). Originalabstract und Definition 2.1 (sichtbarer Volltextausschnitt) eingesehen.
15. A. Blunck, H. Havlicek, *Extending the Concept of Chain Geometry*. [Originaltext, §1](https://www.geometrie.tuwien.ac.at/havlicek/pub/extendingconcept.pdf), [arXiv:1304.0091](https://arxiv.org/abs/1304.0091). Originalpassagen Abstract und Axiome CS1–CS3, insbesondere die Dreipunktbedingung.

Suchbegriffe zusätzlich zu den exakten Parametern: unrestricted MDS codes, nonlinear/nonadditive MDS, orthogonal arrays of strength 4 and 5, transversal designs, Laguerre near-planes, Laguerre semi-planes, generalized Laguerre/Minkowski planes, ovoidal circle geometries, chain geometries, complete arcs, normal rational curves, projective Reed–Solomon covering radius, finite nets deficiency two. Keine erschöpfende Zitationsketten- oder Paywall-Recherche; die negative Wache bleibt entsprechend begrenzt.

## 8. Formulierungsvorschlag für eine Einreichung

**Erst nach unabhängiger Gegenlese der Schichtklassifikation und der Nichtlinearitätsprüfung:**

> Wir untersuchen die MDS-Vermutung für Codes über einem Alphabet mit neun Elementen, ohne Linearitäts- oder Additivitätsannahme. Während die Vermutung über GF(9) für additive Codes bereits von Ball, Gamboa und Lavrauw bewiesen wurde, liefert unsere erschöpfende Schichtklassifikation die Nichtexistenz von (11,9⁵,7)₉- und (11,9⁶,6)₉-MDS-Codes im unbeschränkten Fall. Ausgangspunkt sind die vollständig klassifizierten Mengen von sechs bzw. fünf MOLS der Ordnung 9 nach Egan und Wanless; für Defizienz 2 gilt zudem Brucks Einbettungssatz. Bei Stärke 5 erhalten wir insbesondere genau eine Äquivalenzklasse in den Vorgängerparametern (9,9³,7)₉ und (10,9⁴,7)₉. Bei Stärke 6 erhalten wir fünf, drei und drei Klassen in den Parametern (8,9³,6)₉, (9,9⁴,6)₉ und (10,9⁵,6)₉. Die beiden linearen Klassen bei Länge 10 sind die klassischen Reed–Solomon- und Glynn-Codes; die dritte ist zu keinem GF(3)-additiven Code äquivalent. Die Existenz eines additiv-nichtlinearen Codes bei Länge 8 ist bereits bekannt. Für die linearen Endfälle nutzen wir die bekannten maximalen Bogengrößen (Hirschfeld–Storme) und Dürs Radius-Kriterium; die nichtlineare Endklasse behandeln wir separat. Als Folgerungen ergeben sich CAN(5,11,9) ≥ 59050 und CAN(6,11,9) ≥ 531442.

Das Wort „erstmals“ erst nach einer vertieften Überprüfung insbesondere von Steinke 2000 und dem geometrischen Umfeld verwenden. Der eigentliche Schwerpunkt sollte die unbeschränkte Äquivalenzklassifikation sein, nicht die Neuberechnung bekannter Radien oder die linearen Bogenklassen. In der Einreichung bitte auch festhalten, dass der t=7-Fall durch diese beiden Rechnungen allein nicht entschieden wird.

**Empfehlung für die Reihenfolge:** (i) Nichtlinearitäts- und Äquivalenzabgleich mit [4,7,8]; (ii) unabhängige Gegenlese der Kette, bei Stärke 6 ausdrücklich einschließlich EW-Daten und Färbungsschritt; (iii) Steinke 2000 im Volltext nachbeschaffen und ggf. Neuheitsformulierung von Punkt 3 einschränken; (iv) erst dann die Einreichung der unbeschränkten Resultate. Keine Repo- oder externe Einreichung wurde vorgenommen.
