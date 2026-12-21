# Das nichtlineare MDS-Problem
## Forschungsdossier für Gemini · Covering-Arrays-Projekt · 21. Dezember 2026

**Quellenstand:** öffentliches Repository [covering-arrays-theory][repo], Commit `9ccf75498cb57c0e53348fb0b1e8800e288d1866`, bis Nachtrag 158. Zusammenstellung von OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Dieses Dossier ist eine Synthese, kein neuer Rechenlauf, kein formaler Beweisexport und keine Prioritätsbehauptung. „Reproduziert“ bezieht sich auf die in den verlinkten Berichten dokumentierten Gegenläufe.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| Die Längengrenze 10 gilt über einem Alphabet der Größe 9 auch ohne Linearität oder Additivität, im nichttrivialen Bereich. | Randfälle aus der Literatur; Projektbeweise mit exakter, reproduzierter Enumeration für die mittleren Dimensionen. | Länge 11 ausgeschlossen für Stärke 2–8; größere nichttriviale Parameter folgen durch Punktierung bzw. Kugelpackung. |
| 215 Äquivalenzklassen in 15 Parameterzellen. | Vertreter, MDS und Verschiedenheit geprüft; Vollständigkeit aus den Klassifikationsketten, nicht aus dem schlanken Datensatzprüfer. | q = 9, Stärke ≥ 2, Distanz ≥ 5. |
| Quantitativer Abstand zum Index-1-Array: mindestens 36, 210, 729, 729 Zusatzzeilen. | Gegenlesung und unabhängige Kontrollrechnungen; nicht Lean, keine exakten CAN-Werte. | q = 9, 11 Spalten, Stärke 4, 5, 6, 7. |
| Über Primzahlordnungen: geometrische bedingte Ausschlüsse und unbedingte notwendige Bedingungen. | Literatur + gegen­gelesene Projektlemmata; bei einzelnen kleinen p zusätzlich endliche Rechnungen. | Keine allgemeine Lösung für Primzahlordnungen. |
| Die stärkste offene Prüfaufgabe bei q = 9 ist ein kurzer, unabhängig nachprüfbarer Vollständigkeitsnachweis, insbesondere der erste Hebeschritt bei Stärke 7. | Projektbefund; Lean-Bauplan und Pilot, keine durchgehende Kernelzertifizierung. | H4 vollständig abschließen, explizit voraussetzen oder durch eine belegte schwächere Voraussetzung ersetzen. |

## 1. Was „nichtlinear“ hier bedeutet

Ein Code `C ⊆ Σⁿ` auf q Symbolen mit `|C| = qᵗ` und Mindestabstand `d = n−t+1` ist genau ein orthogonales Array `OA(qᵗ; t,n,q)` mit Index 1: Jede Projektion auf t Spalten enthält jedes Tupel genau einmal. Äquivalenz bedeutet Spaltenpermutation und unabhängige Bijektionen der Symbole in jeder Spalte. Eine konkrete nichtlineare Darstellung kann deshalb zu einem linearen Code äquivalent sein. „Unbeschränkt“ heißt hier **beliebige** Codes, einschließlich der linearen. Bei q = 9 unterscheidet der Datensatz drei Fälle: äquivalent zu einem GF(9)-linearen Code, nur zu einem GF(3)-additiven Code oder nicht einmal zu einem solchen. Gruppenaffinität über andere Gruppen ist eine separate Eigenschaft; „nicht GF(3)-additiv“ bedeutet nicht automatisch „nicht gruppenaffin“.

Zwei Operationen sind verschieden: **Verkürzen** fixiert ein Symbol und entfernt die betreffende Spalte; Stärke und Länge sinken um eins, d bleibt. **Punktieren** entfernt nur die Spalte; bei den hier verwendeten Parametern bleibt die Stärke, d sinkt um eins. Ein Zweierschnitt nach Verkürzung ist ein Netz: ein Index-1-OA der Stärke 2 auf q² Zeilen, äquivalent zu einer Menge von n−2 MOLS (paarweise orthogonalen lateinischen Quadraten) bei n verbliebenen Spalten.

Der hier untersuchte ungerade Längenrand ist `n = q+2`. Linear ist das eine Frage über Bögen und Generator­matrizen; für beliebige Symbolarrays darf man weder lineare Dualität noch gemeinsame Symbolkoordinaten voraussetzen. Bei geradem q sind die üblichen Ausnahmeparameter gesondert zu behandeln. Der Satz über q = 9 beansprucht nichts über andere Alphabetgrößen oder über triviale Paritätscodes bei `d = 2`. Für Covering Arrays (CA) wird nur verlangt, dass jedes t-Tupel mindestens einmal vorkommt; bei exakt qᵗ Zeilen wird der CA automatisch zum Index-1-OA. OA-Nichtexistenz ergibt daher zunächst nur `CAN ≥ qᵗ+1`.

## 2. Alphabetgröße 9: welche Sätze den Rand schließen

| Stärke t bei Länge 11 | Warum ausgeschlossen | Herkunft und Kontrolle |
|---:|---|---|
| 2 | Mehr Parallelklassen als in einem Netz der Ordnung 9 möglich. | Klassische MOLS-Schranke. |
| 3 | Bush-Schranke für ungerades q. | Klassisch. |
| 4 | Der verkürzte Code müsste der eindeutige `[10,3,8]₉` sein. Ein Außenwort müsste auf zehn alten Koordinaten Abstand ≥ 7 von dieser Schicht haben; ihr Überdeckungsradius ist 6. | [Steinke 1992, Satz C, S. 259][steinke] + [Dür 1994][duer]; separater Projektlauf [Nr. 317][t4] mit 11 → 1 → 0 Klassen. |
| 5 | Über alle möglichen Verkürzungen bei festem d = 7: 15 → 1 → 1 → 0 Klassen. | [Nr. 324][t56], unabhängige [Gegenlese][audit56]. |
| 6 | Bei d = 6: 56 → 5 → 3 → 3 → 0 Klassen. | [Nr. 325][t56], [Gegenlese][audit56]. |
| 7 | Bei d = 5: 96 → 6 → 6 → 3 → 1 → 0 Klassen. Letzte Schicht ist die eindeutige lineare `[10,6,5]₉`; es gibt kein Außenwort im nötigen Abstand ≥ 4. | [Nr. 330][t7], [unabhängiger Gegenlauf][audit7]. |
| 8 | Allgemeine Nichtexistenz am ungeraden Rand `(q+2,q^(q−1),4)_q`. | [Bespalov 2022][bespalov], nicht der offene Distanz-5-Fall. |

**Hergeleitete Gesamtaussage:** Für 2 ≤ t ≤ 8 würde jeder längere MDS-Code nach Punktieren auf Länge 11 einen der ausgeschlossenen Codes ergeben. Ist t ≥ 9 und n ≥ t+2, punktiere auf n′ = t+2; die Radius-1-Kugeln um die qᵗ Wörter sind disjunkt. Bei q = 9 müsste dann `1+8(t+2) ≤ 81` gelten, was unmöglich ist. Damit ist über neun Symbolen `n ≤ 10` für nichttriviale MDS-Codes mit t ≥ 2 und d ≥ 3 belegt, ohne Linearitätsannahme. Die Aussage ist mathematisch von der veröffentlichten Klassifikation und der Korrektheit der dokumentierten exakten Suche abhängig; sie steht nicht als durchgehend in Lean formalisiertes Resultat fest.

### Wie die endliche Hebung funktioniert

1. **Startklassifikation:** Bei Verkürzung bis Stärke 2 startet man für t = 4/5/6/7 mit 7/6/5/4-MOLS(9). Zahlen der Startklassen: 11/15/56/96. Die Eingänge sind die Klassifikation der Ebenen der Ordnung 9 (Lam–Kolesova–Thiel), Netzvervollständigung und die Listen von [Egan–Wanless][ew]. In der 96er-Liste sind 74 nicht maximale und 22 maximale 4-MOLS-Spezies; 27 der 96 sind in Ebenen einbettbar. Bei 5-MOLS sind es 20 einbettbare und 36 maximale.
2. **Kandidaten:** Wähle eine Repräsentantenschicht X der Stärke s−1 auf den alten Spalten. Ein neues Wort darf mit keinem Wort aus X auf s oder mehr alten Spalten übereinstimmen, sonst gäbe es ein wiederholtes s-Tupel. Projektionstabellen liefern die verbotenen Werte direkt.
3. **Vollständiger Hebetest:** Auf allen s alten Spalten müssen die noch fehlenden Tupel exakt einmal ergänzt werden. DLX/Algorithm X sucht die Vereinigung der übrigen acht Schichten. In dieser Vereinigung werden zwei Wörter verbunden, wenn sie in mindestens s−1 alten Koordinaten übereinstimmen. Eine zulässige Aufteilung in acht gleich große unabhängige Klassen ergibt die acht übrigen Symbole der neuen Spalte. Damit gelten auch die Projektionen mit der neuen Spalte. Die tatsächliche Rechnung verwendet Symmetrien und kanonische Formen; ein unabhängiger Prüfer muss sowohl Suchvollständigkeit als auch die Vollständigkeit der Startliste berücksichtigen. Gleiche Hashes oder das Bestehen aller OA-Tests an gefundenen Kandidaten allein reichen nicht.

### Literatur und Priorität

- [Kokkala–Krotov–Östergård][kko] und [Kokkala–Östergård][ko] sind der Vergleich für die kleinen Alphabetgrößen, äquivalenzbasierte Klassifikation und Linearisierung über Primkörpern. Insbesondere das Paket für q = 7 und 8 ist kein neuer Beitrag des Projekts.
- Für q = 9, t = 4 ist der Nichtexistenzschluss aus den klassischen Zutaten bekannt bzw. direkt abzuleiten; **nicht** als Erstbeweis beanspruchen. Der direkte Segre-Beweis des Projektberichts ist ein anderer Zugang. Eine desarguessche Ableitung einer Laguerre-Ebene ist in dieser Frage mit dem miquelschen Fall über Chen–Kaerlein zu verbinden, nicht mit beliebigen Netzen.
- Die begrenzten Literaturwachen fanden keinen älteren unbeschränkten Ausschluss für t = 5, 6, 7 oder eine komplette Klassifikation mit demselben Umfang. „Nicht gefunden“ ist kein Beweis der Priorität. [Ball–Gamboa–Lavrauw][bgl] behandeln additive Codes; ihre Ergebnisse ersetzen keine unbeschränkte Enumeration. Ihr additiv-nichtlinearer 8-Spalten-Code steht schon in der Literatur; der 7-Spalten-Vertreter entsteht durch Punktieren.
- Steinke 2000 wurde über [Penttila–Van de Voorde, Satz 10 und Ref. 25][pvdv] ausgewertet: bedingte eindeutige Vervollständigung einer Laguerre-Near-Ebene bei desarguesschen Ableitungen. Kein unbedingter Satz über alle Near-Ebenen, kein Satz über Stärke 7. Originalvolltext in der Wache nicht eingesehen. Siehe die [Wachen 317][lit4], [324–325][lit56], [330][lit7].

## 3. Der q=9-Katalog: mehr als ein Nichtexistenzsatz

Zellen: **alle Klassen / GF(9)-linear bis auf Äquivalenz / GF(3)-additiv bis auf Äquivalenz**, letzte Zahl einschließlich der linearen. Leer bedeutet außerhalb des dargestellten Bereichs `d ≥ 5`.

| Länge n | t = 2 | t = 3 | t = 4 | t = 5 | t = 6 | t = 7 |
|---:|---:|---:|---:|---:|---:|---:|
| 6 | 96/2/5 | | | | | |
| 7 | 56/1/4 | 6/3/4 | | | | |
| 8 | 15/1/3 | 5/2/3 | 6/5/5 | | | |
| 9 | 11/1/2 | 1/1/1 | 3/2/2 | 3/2/2 | | |
| 10 | 7/1/2 | 1/1/1 | 1/1/1 | 3/2/2 | 1/1/1 | |
| 11 | 0 | 0 | 0 | 0 | 0 | 0 |

**Nachgerechnet laut Datensatzbericht:** 215 Vertreter, davon 26 linear und 38 additiv; 177 nichtadditive Klassen. Es gibt explizite nichtadditive Vertreter etwa bei (n,t,d) = (8,4,5), (9,5,5) und (10,5,6). Bei letzterer Zelle sind die beiden linearen Klassen RS und Glynn; Glynn ist hier **nicht** die nichtadditive Klasse. Unter den t ≥ 3 vorliegenden Klassen sind genau die beiden bei (7,3) und (8,3) additiv, aber nicht linear. Keinen dieser Befunde über `d ≥ 5` hinaus extrapolieren.

Die [Daten][data] enthalten komprimierte Wortlisten, Metadaten, Prüfsummen und einen kleinen Standardbibliothek-Prüfer. Er prüft Eigenschaften und Nichtäquivalenz, **nicht** die Vollständigkeit, Automorphismenordnungen oder sämtliche Abstammungsangaben. Insbesondere verwendet er Zyklentypen von Schleifen zwischen zwei Koordinaten-Geraden durch ein Wort. Transitive Translationen machen diese Invariante additiver Codes auf den Wörtern konstant; ein Zeugenpaar mit verschiedenem Wert schließt Additivität aus. Eine zweite CA-Kontrolle prüft sämtliche 215 Vertreter auf Überdeckung; sie beweist allein weder Nichtäquivalenz noch Exhaustivität. Nach Nachtrag 157 sind die vier zunächst fehlenden Bau-Dateien vorhanden; 227/227 Prüfsummen wurden bestätigt. Siehe [Datensatzbericht][catalog] und [Klassentabelle][table].

## 4. Von OA-Nichtexistenz zu echten CA-Untergrenzen

| Stärke | qᵗ | Bewiesene Untergrenze für CAN(t,11,9) | Erzwingt mindestens |
|---:|---:|---:|---:|
| 4 | 6 561 | 6 597 | +36 |
| 5 | 59 049 | 59 259 | +210 |
| 6 | 531 441 | 532 170 | +729 |
| 7 | 4 782 969 | 4 783 698 | +729 |

Der Trick in [Nr. 336][table] ist, zwei oder drei Ankerspalten auf einmal zu fixieren. Bei einer **exakten Faser** sind Außenwörter mit zu vielen Übereinstimmungen verboten; ihre Zahl wird über die möglichen exakten Codes abgeschätzt. **Ohne exakte Faser** hat jede Faser Überschuss; die übrigen Projektionen koppeln die Margen. Der Gegenspieler-Test ist stärker als die bloße „+1 je Faser“-Summation. Bei t = 4 stammt das Kandidatenmaximum 648 aus **allen 11** Netzspezies, nicht nur der desarguesschen. Der optionale μ-Rechenfehler, den die [Gegenlese][audit336] festhält, ist nicht Teil dieser vier Schranken.

Weitere Anwendungen: [Nr. 341–342][ca_prim] geben unbedingt `CAN(5,9,7) ≥ 16946` und `CAN(4,9,7) ≥ 2429`. Für q = 10 folgt `CAN(t,12,10) ≥ 10ᵗ+10^(t−2)` bei t = 3, 4, 5 aus der Nichtexistenz der projektiven Ebene der Ordnung 10 und Netzvervollständigung. Für 6 ≤ t ≤ 9 ist die entsprechende MOLS-Nichtexistenz nur eine **hinreichende** Voraussetzung, kein Äquivalenzsatz. Die [Gegenlese zu 340–345][audit345] trennt diese Voraussetzungen.

**Abgrenzung zu Lemma Z:** Die endlichen, exakten Schichtklassifikationen lösen nicht das asymptotische CA-Stabilitätsproblem bei Stärke t = q. Übertragbar ist die Frage, ob mehrere Fasern dieselben Reparaturzeilen benutzen können und welchen Preis gemeinsame Projektionen erzwingen. Nicht übertragbar ohne neuen Beweis ist die Annahme, dass bei kleinem Überschuss überhaupt eine exakte oder hinreichend starre Faser vorhanden ist.

## 5. Über q=9 hinaus: Primzahlordnungen

**5.1 Geometrischer Weg.** [Fable 331–335][prime] trennt zwei Hebel. Über GF(p) zwingen drei feste Koordinatenfamilien mit durchgehend affinen Hyperebenenschnitten unter den Satzvoraussetzungen globale Linearität. KKÖs älterer Satz zur Hebung aller Dreierschnitte ist ein eigener, verwandter Eingang. Stärker für die Suche: Schon **ein** desarguesscher Zweierschnitt kann genügen, wenn die betreffende Familie dreidimensionaler Schnitte unter `R(p,d+2)` rigide ist. Kegelschnitt- und Büschelargumente liefern dies in einem kontrollierten Längenbereich; die [Gegenlese][auditprime] präzisiert die Karten, die Gram-Bedingung und die Propagation. Ball schließt schließlich den linearen Code aus. Bei Stärke 4 gibt es den separaten direkten [Segre-Weg][seg].

**Reichweite unter Desargues-Annahme.** Für hypothetische Länge p+2 bleibt nach dem Zweierschnitt ein Netz mit Defizienz δ = t−3. Unter der Annahme, dass jede projektive Ebene der Ordnung p desarguessch ist, genügt im bewiesenen Bereich p ≥ 7 die **strikte** Schranke
\[
p>\min\left(\tfrac12(\delta-1)^4+(\delta-1)^3+(\delta-1)^2+\tfrac32(\delta-1),
\ \tfrac{8\delta^3-18\delta^2+8\delta+4}{3}\right).
\]
Das sind [Bruck][bruck] bzw. [Metsch][metsch]; die übrigen Bogenbedingungen sind in diesem Bereich nachgeprüft, nicht durch Behauptung einer allgemeinen Netzklassifikation ersetzt. Für p = 11, 13, 17, 19, 23 erhält man t = 4–5, für p = 101 t = 4–7; erster Gewinn durch Metsch bei einer Primzahl: p = 199, t = 8. Asymptotisch liefert Metsch t bis `(3p/8)^(1/3)+O(1)`, nicht √p. Die Bogen- und Gram-Bedingungen würden erst bei besserer Netz-Einbettung zum Engpass. Der Gegenstand und die Rekonstruktion aus älterer Literatur stehen in [Literaturwache 335][lit335]. Kein Beweis der Desargues-Vermutung und keine uneingeschränkte Primzahl-MDS-Lösung.

**5.2 Unbedingter Hebel: eine affine Schicht genügt zum Widerspruch.** Nach [Astra 337][astra] reicht ein affiner (t−1)-Raum in den Symbolkoordinaten eines hypothetischen Codes. Nach Translation ist er ein Unterraum U. Ein Wort w außerhalb liefert `U + ⟨w⟩`: Bei einem von null verschiedenen Koeffizienten von w ist das Gewicht dasselbe wie das Gewicht eines skalaren Vielfachen von `w−u` mit `u∈U`. Also erbt der aufgespannte lineare Code den nötigen Mindestabstand. Im von Ball ausgeschlossenen Bereich kann es folglich nicht einmal die affine Schicht geben; das Lemma behauptet nicht, der ursprüngliche Code sei linear. Korollare begrenzen den p-Anteil der Automorphismengruppen (spaltentreu höchstens `p^(t−2)`, voll höchstens `p^(t−1)`). Zentralisatortests liefern für p = 11, 13 und t = 5 strengere lokale Schranken; nicht auf alle t ausdehnen. Eingänge, Korrekturen und Rechenkontrolle in [Gegenlese 336–339][audit336].

**5.3 Unbedingter Hebel: zyklische Tripel und Ränge.** Ein Tripel Parallelklassen gibt ein lateinisches Quadrat. Über Primzahlordnung bezeichnet „zyklisch“ Isotopie zur Additions­tafel von Z/p. Teilen zwei zyklische Tripel ein Klassenpaar, erzwingt das nach [Astra 343][moor] eine gemeinsame Symbolkarte; ab 5/7/9 Klassen bei p = 7/11/13 folgt Desargues. Die Schranken für **Netze** sind scharf: Evans/Pott-Beispiele eine Klasse darunter. Die Inzidenzrangschranke für ein 4-Netz mit zyklischem Tripel lautet `4p−6` in der verwendeten Rangkonvention, nicht `4p−3` wie in [Moorhouse, Thm. 1.6(iii)][moorpdf]; seine späteren Sätze und die direkten Ränge bestätigen die Korrektur. Ein weiterer Hebel koppelt Rangabfälle **über denselben Informationssatz**, um eine affine Schicht zu erzwingen. Das Gegenbeispiel bei nur t+1 Spalten zeigt, dass die zweite Kontrollspalte wirklich relevant ist, nicht dass der Satz bei t+2 scheitert.

**Offene Engstelle:** Ein beliebiges Netz mit sieben Klassen bei p = 11 muss nach bisherigem Stand nicht nachweislich zwei zyklische Tripel mit gemeinsamem Paar besitzen. Weder „es gibt ein zyklisches Tripel“ noch „es gibt viele Tripel insgesamt“ löst das. Ein sinnvolles Ziel ist, die Tripel in **einem tatsächlichen Zweierschnitt eines hypothetischen OA** zu erzwingen, mittels der Kopplung benachbarter Schnitte oder über den Informationssatz. Der bloße Befund für Netze ist kein globaler OA-Ausschluss.

## 6. Komposites Alphabet: positive Konstruktionen und echte Gegenbeispiele

- **Nongruppenaffine Familie:** [Nr. 305 §7.2][ng] mit [K8][ngreview] behandelt explizite Codes `(n,q^(n−2),3)_q` für ungerade Primzahlquadrate q = p² und 5 ≤ n ≤ q, die nicht zu einem gruppenaffinen Code äquivalent sind. Das ist eine **Konstruktion unterhalb** der vermuteten Längengrenze, keine Widerlegung der Vermutung. Die [Literaturwache 305][nglit] fand bei [Potapov][switch] bereits einschlägige Switching-Konstruktionen im kurzen Bereich bis p+1, keinen Treffer mit exakt derselben Stärke im ganzen Bereich p+2 bis q. Erst den Äquivalenzbegriff prüfen, dann Neuheit beanspruchen. Lindströms gruppenbasierte nicht-feldlineare Beispiele sind kein Beleg für „nicht gruppenaffin“.
- **Berechnete Tripelstruktur bei q = 9:** Im untersuchten Katalog `d ≥ 5` kommen bei t ≥ 3 keine zu Z/9 isotopen Tripel vor. Die gruppenisotopen Tripel in sämtlichen Zweierschnitten charakterisieren in diesem Katalog die additiven Klassen; die auftretenden Nicht-Gruppen-Quadrate bilden eine Hauptklasse. Die Auswertung von [Nr. 346–347][triples] wurde reproduziert. Das ist kein Strukturgesetz für beliebige q.
- **Generalisierung widerlegt:** Nachtrag 154: Auswertung von Polynomen vom Grad ≤ 2 über Z/49 an 0,…,6 ergibt einen `(7,49³,5)`-MDS-Code, da die Vandermonde-Differenzen Einheiten sind. Seine Tripel sind zyklisch (Z/49), obwohl er nicht GF(7)-additiv bis auf Äquivalenz ist. Ein Produkt zweier 7er-4-Netze mit an verschiedenen Stellen liegendem nichtzyklischem Tripel ergibt zudem genau zwei zum elementar-abelschen Gruppenquadrat isotope Tripel. Diese Gegenbeispiele widerlegen V1–V3 als allgemeine Regeln, nicht die Zählungen bei q = 9. Ein q=9-Pilot darf daher nicht als asymptotischer Beweis dienen.

## 7. Was vor Einreichung und Formalisierung noch zu tun ist

1. **Klassifikation vs. Lean.** Der [Lean-Bauplan][lean] lässt H4 als namentlich benannten literaturgestützten Eingang stehen: Jede 4-MOLS(9) gehört zu einer der 96 Spezies. Ein Pilot zum Überdeckungsradius der letzten linearen Schicht ist nicht die vollständige formale Kette. Die 96er-Liste bloß zu verifizieren beweist H4 nicht. Der erste Hebeschritt K7.1 ist der teure Schritt; der Plan nennt rund 132 Mio. Suchknoten und eine Kernel-Kostenschätzung, keinen abgeschlossenen Lauf. Eine kleine Zertifikatssprache für den exakten Hebetest ist wertvoller als ein umetikettierter großer nativer Lauf.
2. **Unabhängige Geometrie, wo sie realistisch ist.** Der [H4-Moonshot][h4] isoliert Satz L: Ein tatsächlicher 11er bei t = 7 kann keinen in eine Ebene einbettbaren Zweierschnitt besitzen. Die 27 einbettbaren Startfälle folgen aus der Ebenenklassifikation; die Hebung aus ihnen erreicht bereits alle sechs Klassen der nächsten Länge. Nur die rein nicht einbettbaren Starts erfordern den breiteren Eingang. HP ist schwächer als H4: Jeder 4-MOLS(9) enthält ein planares lateinisches Quadrat. HP wird gegenwärtig aus denselben EW-Daten gestützt. Eine zusätzliche Rechnung B4, die alle Partnertripel der elf planaren Quadrate erfasst, ist noch nicht durchgeführt. HP ist kein unabhängiger Beweis.
3. **Nicht noch einmal allein die lokalen Momente zählen.** Die untersuchten Tripel-/SDP- und Paarbedingungen sowie ein einzelnes hypothetisches tiefes Loch lassen numerische Konfigurationen im kritischen q=9-Fall zu (siehe [H4-Bericht][h4]). Das sind erlaubte Relaxationspunkte, keine Codes. Aussichtreicher sind echte Beziehungen zwischen überlappenden Schnitten, mindestens Vierpunkt-Konsistenz oder ein kleiner Beweisgraph, der die nicht einbettbaren Startfälle separiert.

**Mögliche Einreichungsformulierung:** „Unter Verwendung publizierter Netz- und MOLS-Klassifikationen und reproduzierbarer exakter Hebetests schließen wir für Alphabetgröße 9 die verbleibenden unbeschränkten Fälle der Länge 11 aus. Für Stärke 4 geben wir zusätzlich einen unabhängigen Rechenweg zu einer Folgerung aus bekannten Sätzen. Für Mindestdistanz mindestens 5 stellen wir 215 überprüfbare Klassenvertreter und ihren Klassifikationsweg bereit. Getrennt davon leiten wir quantitative Untergrenzen für Covering Arrays her.“ Keine Behauptung einer bereits abgeschlossenen Lean-Verifikation, einer Lösung für alle q oder einer nachgewiesenen externen Priorität.

## Auftrag zum Kopieren in Gemini

> Prüfe dieses Dossier als unabhängige mathematische Gegenlese, nicht als Zusammenfassung. Trenne Literaturbeleg, erschöpfende Rechnung und offene Vermutung. Priorität 1: Kannst du für q=9 die Ableitung der **vollen** Längengrenze und die Vollständigkeit der Hebeschritte für t=5,6,7 bestätigen oder eine konkrete Lücke mit Fundstelle nennen? Priorität 2: Gibt es einen kurzen unabhängigen Hebel, der im hypothetischen (11,9⁷,5)-Code mindestens einen in eine Ebene einbettbaren Zweierschnitt erzwingt? Wenn nein, formuliere die kleinste überprüfbare Kopplungsbedingung, die in den bisherigen lokalen Relaxationen fehlt. Priorität 3: Nenne höchstens zwei externe Primärquellen, die Priorität oder Reichweite substanziell ändern. Bei jeder Aussage: Parameter, Äquivalenzbegriff, genaue Quelle und Belegart. Keine Rückübertragung von q=9-Daten auf alle q ohne Beweis.

**Leseeinstieg:** Erst [Nr. 330][t7] und [Gegenlese][audit7], dann [Datensatz und Prüfgrenzen][catalog] und [H4][h4]. Für Primzahlordnungen: [bedingte Reichweite][lit335], [Astra 337–339][astra] und [Moorhouse-Paket][moor]. Laufende Entscheidungen und Korrekturen stehen im [Journal, Nachträge 135–158][journal].

[t4]: https://github.com/Justus42/covering-arrays-theory/blob/9ccf75498cb57c0e53348fb0b1e8800e288d1866/docs/fernziel/MDS_4_11_9_OPUS.md
[t56]: https://github.com/Justus42/covering-arrays-theory/blob/9ccf75498cb57c0e53348fb0b1e8800e288d1866/docs/fernziel/MDS_Q9_REST_OPUS.md
[audit56]: https://github.com/Justus42/covering-arrays-theory/blob/9ccf75498cb57c0e53348fb0b1e8800e288d1866/docs/fernziel/MDS_GEGENLESE_324_325_GEMINI.md
[t7]: https://github.com/Justus42/covering-arrays-theory/blob/9ccf75498cb57c0e53348fb0b1e8800e288d1866/docs/fernziel/MDS_Q9_T7_OPUS.md
[audit7]: https://github.com/Justus42/covering-arrays-theory/blob/9ccf75498cb57c0e53348fb0b1e8800e288d1866/docs/fernziel/GEGENLESE_330_326_GEMINI.md
[lit4]: https://github.com/Justus42/covering-arrays-theory/blob/9ccf75498cb57c0e53348fb0b1e8800e288d1866/docs/fernziel/LITERATURWACHE_317_DOT.md
[lit56]: https://github.com/Justus42/covering-arrays-theory/blob/9ccf75498cb57c0e53348fb0b1e8800e288d1866/docs/fernziel/LITERATURWACHE_324_325_CHATGPT.md
[lit7]: https://github.com/Justus42/covering-arrays-theory/blob/9ccf75498cb57c0e53348fb0b1e8800e288d1866/docs/fernziel/LITERATURWACHE_330_DOT.md
[catalog]: https://github.com/Justus42/covering-arrays-theory/blob/9ccf75498cb57c0e53348fb0b1e8800e288d1866/docs/fernziel/DATENSATZ_MDS_Q9_OPUS.md
[table]: https://github.com/Justus42/covering-arrays-theory/blob/9ccf75498cb57c0e53348fb0b1e8800e288d1866/docs/fernziel/MDS_Q9_TABELLE_CA_OPUS.md
[audit336]: https://github.com/Justus42/covering-arrays-theory/blob/9ccf75498cb57c0e53348fb0b1e8800e288d1866/docs/fernziel/GEGENLESE_336_339_DOT.md
[ca_prim]: https://github.com/Justus42/covering-arrays-theory/blob/9ccf75498cb57c0e53348fb0b1e8800e288d1866/docs/fernziel/R4_CA_PRIM_STABIL_OPUS.md
[audit345]: https://github.com/Justus42/covering-arrays-theory/blob/9ccf75498cb57c0e53348fb0b1e8800e288d1866/docs/fernziel/GEGENLESE_340_345_DOT.md
[prime]: https://github.com/Justus42/covering-arrays-theory/blob/9ccf75498cb57c0e53348fb0b1e8800e288d1866/docs/fernziel/R4_MDS_PRIM_FABLE.md
[auditprime]: https://github.com/Justus42/covering-arrays-theory/blob/9ccf75498cb57c0e53348fb0b1e8800e288d1866/docs/fernziel/R4_GEGENLESE_MDS_PRIM_DOT.md
[seg]: https://github.com/Justus42/covering-arrays-theory/blob/9ccf75498cb57c0e53348fb0b1e8800e288d1866/docs/fernziel/R4_MDS_MOONSHOT_FABLE.md
[lit335]: https://github.com/Justus42/covering-arrays-theory/blob/9ccf75498cb57c0e53348fb0b1e8800e288d1866/docs/fernziel/LITERATURWACHE_335_DOT.md
[astra]: https://github.com/Justus42/covering-arrays-theory/blob/9ccf75498cb57c0e53348fb0b1e8800e288d1866/docs/fernziel/R4_MDS_PRIM_UNBEDINGT_ASTRA.md
[moor]: https://github.com/Justus42/covering-arrays-theory/blob/9ccf75498cb57c0e53348fb0b1e8800e288d1866/docs/fernziel/R4_MOORHOUSE_ASTRA.md
[ng]: https://github.com/Justus42/covering-arrays-theory/blob/9ccf75498cb57c0e53348fb0b1e8800e288d1866/docs/fernziel/R3_TQ_KLEINE_DEFEKTE_GEMINI.md
[ngreview]: https://github.com/Justus42/covering-arrays-theory/blob/9ccf75498cb57c0e53348fb0b1e8800e288d1866/docs/fernziel/R3_TQ_GEGENLESE_305_DOT.md
[nglit]: https://github.com/Justus42/covering-arrays-theory/blob/9ccf75498cb57c0e53348fb0b1e8800e288d1866/docs/fernziel/LITERATURWACHE_305_DOT.md
[triples]: https://github.com/Justus42/covering-arrays-theory/blob/9ccf75498cb57c0e53348fb0b1e8800e288d1866/docs/fernziel/DREITEILNETZE_DATEN_OPUS.md
[lean]: https://github.com/Justus42/covering-arrays-theory/blob/9ccf75498cb57c0e53348fb0b1e8800e288d1866/docs/fernziel/LEAN_MDS_Q9_BAUPLAN_OPUS.md
[h4]: https://github.com/Justus42/covering-arrays-theory/blob/9ccf75498cb57c0e53348fb0b1e8800e288d1866/docs/fernziel/H4_MOONSHOT_FABLE.md
[journal]: https://github.com/Justus42/covering-arrays-theory/blob/9ccf75498cb57c0e53348fb0b1e8800e288d1866/docs/fernziel/R3_TQ_ABNAHME_2_CLAUDE.md
[repo]: https://github.com/Justus42/covering-arrays-theory/tree/9ccf75498cb57c0e53348fb0b1e8800e288d1866
[data]: https://github.com/Justus42/covering-arrays-theory/tree/9ccf75498cb57c0e53348fb0b1e8800e288d1866/data/mds_q9
[steinke]: https://combinatorialpress.com/article/ars/Volume%20034/volume-34-paper-26.pdf#page=3
[duer]: https://www.sciencedirect.com/science/article/pii/0012365X94902569
[bespalov]: https://sciact.math.nsc.ru/public/article/2184/en
[ew]: https://arxiv.org/abs/1406.3681
[kko]: https://arxiv.org/abs/1411.5822
[ko]: https://arxiv.org/abs/1504.06982
[bgl]: https://web.mat.upc.edu/simeon.michael.ball/smalladditiveAiM.pdf
[pvdv]: https://arxiv.org/pdf/1512.04826#page=9
[bruck]: https://msp.org/pjm/1963/13-2/pjm-v13-n2-p05-s.pdf#page=26
[metsch]: https://doi.org/10.1007/BF00157614
[moorpdf]: https://ericmoorhouse.org/pub/4nets.pdf
[switch]: https://arxiv.org/abs/1510.06212
