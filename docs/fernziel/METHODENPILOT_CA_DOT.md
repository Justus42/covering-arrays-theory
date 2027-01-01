# CA: Methodenpilot N2M → MDS und Lemma Z – Tangenten, Hilbertwachstum und gemeinsame Defektprojektoren
Lesestand CA main 10515b76c3948959b060ac9986c3bde9503dd1cc (#947, 1.1.2027), offene #948/#949. Nur lesend, keine Repoänderung, kein Lean-Lauf, keine Fremdgegenlese.
H = hergeleitet, N = nachgerechnet, Ü = übernommen, V = vermutet. Keine Neuheitsbehauptung.

**Mein wichtigstes Ergebnis:** Statt des P5-Volllaufs liegt jetzt eine typfreie, nicht fallweise Tangentenreduktion vor. Für p≥7 genügen bereits drei maximale Tangentenpunkte, um PE zu erhalten. Der Beweis über binäre Indikatorparität in den affinen Fasern ist erheblich stärker als das ursprünglich beabsichtigte Determinantenprodukt. Für Lemma Z wurde der Projektoransatz bis zur exakten globalen Struktur und einer scharfen, realen Gegenprobe verfolgt; die reine Projektoralgebra ist gerade am schwierigen Doppellochzweig zu blind.


| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| **Satz MAX2:** Ein Bruck-ergänzbarer q-Pseudo-Bogen, q=p², p≥7 ungerade, ist zu einem Pseudo-Oval ergänzbar oder besitzt höchstens zwei maximale Tangentenpunkte (statt der bisherigen Momentgrenze p+1). | H/N, §6 | Ebenentypfrei; keine Existenz mindestens dreier Maximalpunkte gezeigt. |
| Falls zwei Maximalpunkte im Nicht-Ergänzungsfall existieren, liegen ihre Übereinstimmungen zwischen p und q−p−1 (ungerade). | H, §§6.5/7 | p≥7; paarweise Lochwahl |
| Der Kollisionsprojektor hat eine exakte globale Zyklusdimension, aber auf isolierten GK-Doppellochzeugen verschwindet die ganze Projektoralgebra: mindestens r²−11r D-Kreuze sind unsichtbar. | H/N, §§8–9 | Lemma-Z-Randbedingungen bzw. echte blockierende lokale GK-Würfel; keine globale Randfolge. |
| Determinantencharakter eines beliebigen vollständigen Spreads, unabhängig vom markierten Element | H/N, Vorläufer Ü | beliebiges h, endlicher Körper |
| Pseudo-Segre für zwei Bruck-Löcher zugleich; allgemeine Defizienz unter Ergänzungsvoraussetzung | H/N, Vorläufer Ü | beliebiges h, Pseudo-Bogen |
| Echte 8–9-Komponenten-P5-Präfixe mit festen Löchern am Anker erfüllen die vollständige paarweise gekoppelte Tangentensignatur | N | p=5, 4 gezielt erzeugte Gegenproben; p=3 Kontrolle |
| Tangenteninzidenz und exakt konzentrierter PE-Rest | H | q=p², Bruck-ergänzbare q-Pseudo-Bögen |
| Intrinsische Hilbertfunktion, universelle Interpolationsuntergrenze, exakte reguläre Formel | H/N | h=2, für untere Schranke beliebiges k-direktes System |
| Kurze echte MR-Hermite-/Twist-Kontrollen erreichen bereits volle Quadrikenränge | H/Ü/N | p=7, 27 bzw. 23 Komponenten |
| Gewöhnliche Schur-Quadrate nicht invariant unter linearem Symbolwechsel | N | p=5,7, reguläre Kontrollen |
| Voller P4-Ausschluss bei p=7 | V, offen | kein Ausschluss durch die Piloten |

## 1. Warum kein neuer Volllauf?

[Ü] P5 (CA docs/fernziel/STAERKE5_P4_P5_OPUS.md, §4) reduziert die 25er Pseudo-Bögen auf zweifach defiziente Spreizungen; #948 enthält eine unabhängige Zweitimplementierung. #949 nennt für p=7 853048 Paarklassen, geschätzte 1,5·10^10 CPU-h. Ziel hier eine algebraische Invariante, nicht dieselbe Suche.

## 2. Determinantenprodukt einer Spreizung

[H] Sei F=F_s, V=F^{2h}, q=s^h und S ein h-Spread mit q+1 Elementen. Wähle je Komponente A ein geordnetes h-Rahmen. Dann ist P(A)=prod_{B∈S\{A}} det[A,B] unabhängig von A. Basiswechsel multipliziert sämtliche P(A) gemeinsam mit prod_B det(M_B), denn det(M_A)^q = det(M_A). Ebenso ist ein gemeinsamer Koordinatenwechsel harmlos.

Normalisiere zwei Komponenten zu Achsen A,B. Die anderen sind Graphen T aus einer Menge von q−1 invertierbaren Matrizen. Für jedes u≠0 laufen Tu durch alle Nichtnullvektoren. Wähle normalisierte projektive Vertreter u. Für T schreibe Tu=c_T(u)v. Der Charakter T↦prod_u c_T(u) ist multiplikativ (T permutiert die projektiven Richtungen). Auf Diagonalskalierung eines Koordinateneintrags um a beträgt er a^{s^{h−1}}=a, auf Elementarmatrix ist er 1 (Ordnung teilt char F; F* hat dazu teilerfremde Ordnung). Diese Matrizen erzeugen GL_h, also ist der Charakter gleich det T. Für jedes feste u ist prod_T c_T(u)=(prod_{a∈F*}a)^N, N=|PG(h−1,s)|. Folglich prod_T det T=(-1)^{N²}=(-1)^h bei s ungerade, 1 bei s gerade. In Achsennormierung gilt P(A)=prod_T det T und P(B)=(-1)^{h² q}; beide gleich. Da A,B beliebig sind, folgt die Behauptung.

[Ü] Dies hat einen klaren Literaturvorläufer: J.A. Thas (2011), Generalized Ovals in PG(3n−1,q), with q Odd, §8 Lemma 8.1, pp.1030–1034, https://intlpress.com/site/pub/files/_fulltext/journals/pamq/2011/0007/0003/PAMQ-2011-0007-0003-a014.pdf (Original gelesen). Dort steht das Determinanten-Tangentenlemma für einen Pseudo-Oval h=2 mit einem fehlenden Spread-Element; in der Herleitung wird genau das Determinantenprodukt des vollen Spreads ausgewertet. Bemerkung 8.2 kündigt die Verallgemeinerung auf alle h an. Unsere Charakterherleitung ist kurz und erlaubt unmittelbar mehrere fehlende Elemente; keine Priorität für die Methode beansprucht.

## 3. Pseudo-Segre mit zwei Löchern und frühe Grenzen

[H] Sei nun V=F^{3h}, n Komponenten U_i, je drei direkt. Vorausgesetzt jede quotiente Teilspreizung bei i ist vollständig ergänzbar. Es fehlen d=q+2−n Komponenten, mit Rahmen H_i^a als Vertreter modulo U_i; bei n=q genau zwei. Definiere
D_ijk=det[U_i,U_j,U_k], T_i(j)=prod_a det[U_i,U_j,H_i^a].
Aus §2 in jedem Quotienten folgt T_i(j) prod_{k≠i,j}D_ijk=κ_i unabhängig von j. Daher T_i(j)/T_j(i)=(-1)^{h(n−2)}κ_i/κ_j. Multiplikation über einen Dreierkreis ergibt
T_i(j)T_j(k)T_k(i)=(-1)^{h(n−2)}T_i(k)T_j(i)T_k(j).
Für h=2 positives Vorzeichen. Dies ist mehr als ein einzelner DD-Test: alle Tangentenprodukte sind über die Sterne konsistent. Die Behauptung für h=1 entspricht der klassischen Segre-Relation.

[H] Früher Filter mit einem festen Anker 0, dessen beide Löcher bekannt sind. Für jedes andere i sind im Dualraum U_i^⊥ zwei komplementäre h-Räume L_i^1,L_i^2 zu wählen, deren Auswertungsmatrizen auf jedem bekannten U_j invertierbar sind. Für h=2 ist ihre Signatur das Produkt der 2×2-Determinanten der Auswertung, skaliert auf g_i(0)=T_0(i). Das Verhältnis entspricht T_i(j)T_0(i)/T_i(0), denn Umrechnung eines primalen Determinantenwerts zur dualen Auswertung hat von j unabhängigen Faktor. Alle Dreiecksgleichungen sind dann genau g_i(j)=g_j(i). Dies ist ein endliches Problem aus echten Lochpaaren, kein bloßes Momentenmodell.

[N] Prüfer check.js:
- Reguläre und halbiert normgeschaltete André-Spreizungen (jeweils vollständig DD geprüft) bei p=3,5,7, Größen 10/26/50, sämtliche Determinantenprodukte in gewählten Basen 1.
- Reguläre affine K-Kegelschnitte mit q Elementen: alle 9/25/49 Sternprodukte konstant; 252/6900/55272 orientierte Dreieckstests erfüllen die Formel.
- Fixiere eine normgeschaltete vollständige, nichtreguläre Spreizung am ersten Stern und zwei echte fehlende Komponenten. Normiere vier Komponenten auf drei Achsen und Diagonale; erzeuge weitere B-Graphen deterministisch zufallsgesteuert, verwerfe bei Rangverlust eines beliebigen Tripels. Bei p=5 ergeben sich vier Präfixe der Länge 9,9,8,9. Für jedes andere i werden sämtliche 806 dualen Geraden von PG(3,5) über RREF erzeugt. Nach Komplementarität zu allen vorhandenen Punkten und paarweiser Komplementarität der beiden Löcher bleiben Signaturlisten der Größe 1247–2633. Die paarweise Festpunkt-Löschung streicht nichts. Eine vollständige gemeinsame Wahl aller Signaturen (somit alle Dreiecksgleichungen) wird im MRV-Suchbaum jeweils in 8–23 Knoten gefunden. p=3: vier Präfixe Länge6, auch nach einigen Löschungen alle erfüllbar (je 6 Knoten). Das sind Gegenproben zur unmittelbaren Frühfilterwirkung, nicht Gegenbeispiele zum P5-Satz oder PE. Es handelt sich nicht um vollständige P5-Lifts.
- Zusätzliche Dreiachsenprobe p=5: wähle primitiven g∈F25*, an jedem der drei Anker zwei verschiedene Skalarmatrizen mit Steigungen g und g³. Das Produkt aller Determinanten ist Norm(g^12)=1. Keine der 8 Möglichkeiten, je eine Tangente zu wählen, hat gemeinsames Nichtnullwort (zyklisches Produkt hat Exponent 3,5,7 oder9, nie 0 mod24). Lokale Komplementarität und Tangentendeterminanten erzwingen nicht einmal die Existenz einer dreifachen Tangentenschnittstelle.

[H] Folgerung: Der in #949 gesuchte Det-Transfer bringt eine exakte globale Identität, aber die Skalare der Determinanten verlieren Matrix- und Richtungsinformation. Die Zusätze müssen tatsächliche Tangentenräume bzw. weitere gekoppelte Daten benutzen, nicht nur den Produktcharakter. Thas, Cor.7.2(ii) und Thm.8.3, unterscheiden schon beim einen Loch Determinante und Perspektivität.

## 4. Inzidenzpreis der beiden Bruck-Lochlinien

[H] q=p², n=q. Bezeichne die zwei Tangenten-Viererräume an i mit H_i^±. Für x≠0 außerhalb aller U_i sei s(x) die Zahl der Paare {i,j}, mit x∈U_i+U_j. Im Quotienten an i liegt x in genau einem sichtbaren Spread-Element oder einem der beiden zusätzlichen Elemente. Jeder Sekantentreffer zählt an zwei Ankern, also t(x):=#{Tangentenräume durch x}=q−2s(x) ist ungerade. Anzahl solcher Vektoren N=(q−1)(q²+1).
Jede Tangente trägt außerhalb der eigenen Komponente q²−q Vektoren, damit Σ_x t(x)=2q²(q−1). Zwei Tangentenräume verschiedener Anker haben Schnittdimension2, denn H_i^a⊕U_j=V, und ihr Schnitt ist disjunkt von sämtlichen U_k. Zwei Tangenten am selben Anker schneiden sich in U_i, außerhalb leer. Damit Σ_x binom(t(x),2)=2q(q−1)². Es folgt exakt
Σ_x (t(x)−1)(t(x)−3)=(q−1)²(q−3).
[H] Jeder Summand ist nichtnegativ. Ein Ergänzungselement U eines Pseudo-Ovals liefert t=q für alle seine q−1 Nichtnullvektoren und verbraucht damit das gesamte Budget; alle anderen Nichtnullvektoren haben t=1 oder3. Umgekehrt reicht ein t=q-Punkt, dessen q beteiligte Tangenten einen gemeinsamen 2D-Raum haben. Dieser Raum trifft keinen Sekantenraum und ergibt exakt eine Ergänzung. Das ist eine genaue strukturelle Restform von PE. Für q=49 müsste der Überschuss auf eine einzige projektive Gerade konzentriert werden. Die ersten beiden Momente allein erzwingen diese Extremalstruktur nicht.

## 5. Schur/Hilbert nach N2M-Fable

[Ü] N2M erkundung/radar/fable-schur-stabilitaet.md §§2,3,6: MAC-K benutzt kleine Hilbertfunktionen echter auswertender Faktoren A^j b auf der Primärseite, VOS-W braucht MDS-/SN-Nebenbedingungen. Gewöhnliches Schurprodukt hängt bei additiven Codes von der Wahl der Symbolalgebra ab.

[H] Intrinsische Alternative: für 2D-Komponenten U_i⊂V, je k direkt, H_d=Rang der Restriktion Sym^d(V*)→⊕_i Sym^d(U_i*). Verzicht auf Funktionsauswertung modulo X^p−X: wir betrachten formale homogene Koeffizienten. Dies bleibt invariant unter GL2-Symbolwechsel und ist die Hilbertfunktion der Vereinigung projektiver Geraden. H_d≥(d+1)min(n,d(k−1)+1). Beweis: wähle m=min(n,d(k−1)+1) Elemente. Um die i-te Komponente abzutrennen, partitioniere die m−1 anderen in d Gruppen zu je höchstens k−1. Je Gruppe kann jede vorgegebene lineare Form auf U_i zu einer linearen Form auf V mit Nullwert auf allen Gruppenkomponenten fortgesetzt werden (Direktheit). Produkte von d solchen Fortsetzungen verschwinden auf allen anderen gewählten Komponenten und spannen am Ziel die binären Formen vom Grad d auf. Also surjektive Restriktion auf die m gewählten Elemente.

[H] Für den vollständigen regulären affinen K-Kegelschnitt mit K=F_p², q=p², liefert die Skalenerweiterung auf K zwei konjugierte Summanden. Im gemischten Grad (a,b), a+b=d, erhält man alle Funktionen t^{i+pj}, 0≤i≤2a, 0≤j≤2b. Exponenten e werden auf K als Funktionen reduziert: e=0 bleibt0, e>0 wird 1+((e−1) mod(q−1)); verschiedene reduzierte Exponenten sind linear unabhängig (Polynome Grad<q). H_d ist die Summe der Anzahlen verschiedener Exponenten je Band. Insbesondere H₂=19 (für p≥5), also zwei gemeinsame Quadriken. Macaulay h₂=19 erlaubt h₃≤45 (tatsächlich44); h₃=44 erlaubt h₄≤86 (p7 tatsächlich85). Keine maximale Wachstumsstufe, die Gotzmann sofort tragen ließe.

[N] Kontrollen mit exakter Fp-Gaußelimination:
| p | Modell | n | H1,H2,H3,H4 | Schurquadrat-Rang über Fp |
|---|---|---:|---|---:|
|5|regulär|25|6,19,44,77|10|
|5|regulär Präfix|14|6,19,42,60|–|
|5|Hermite|14|6,21,44,63|17|
|5|regulär Präfix|11|6,19,36,51|–|
|5|Twist|11|6,18,38,55|12|
|7|regulär|49|6,19,44,85|10|
|7|regulär Präfix|27|6,19,44,84|–|
|7|Hermite|27|6,21,50,91|18|
|7|regulär Präfix|23|6,19,44,83|–|
|7|Twist|23|6,21,48,87|12|
Die Modelle sind die Formen aus CA STAERKE5_MR_KOERPERBLOCK_DOT.md §4, unabhängig aufgebaut. K=F_p[θ] mit θ² erster Nichtquadratrest. Regulär: Auswertung von K-Polynomen Grad<3. Hermite: Fp-Polynome Grad<6, für 1≤b≤(p−1)/2 Auswertung a+bθ, an reellen a das Wertepaar (f(a),f′(a)), bei ∞=(f4,f5); zwei erste nichtreelle Koordinaten entfernen. Twist: f(t)=c0+c1t+c2t²+η conj(c0)t³, Nη Nichtquadrat; t∈{0}∪{N(t) Quadrat}, die ersten zwei entfernen. Drei Nullstellen wären unmöglich (Nullstelle0 senkt den Grad, sonst Normbedingung Nη ΠN(t_i)=1). Hermite-Direktheit folgt aus Teilbarkeit durch drei teilerfremde Grad-2-Faktoren bzw. zwei Faktoren und Fernbedingung. Die verkürzten Modelle sind echte additive MDS-Pseudo-Bögen, aber kürzer als q; sie stimmen mit Typ und Längen der echten MR-Gegenbeispiele überein (bei Twist eigenständig geschnitten, kein identischer voriger Chart beansprucht).
[N] Symbolgegenprobe: für den vollen regulären Code wird an jeder dritten Koordinate a+bθ durch 3a−bθ ersetzt. Das ist invertierbar, daher genau dasselbe geometrische U-System. Das gewöhnliche Schurquadrat hat bei p=5 und 7 nun Rang19 statt10. Folglich ist ungeeignet, rohe Schurquadratränge als typfreie Invariante zu verwenden.

[V] Für den P4-Weg bleibt also die längenabhängige Erzwingung von Quadriken interessant, gerade weil Shult–Thas nach Thas (2011), Theorem3.2, einen Pseudo-Oval auf einer nonsingulären hyperbolischen Quadrik klassisch machen. Das ist keine direkte Aussage für einen q-elementigen Pseudo-Bogen. Kurze echte MR-Modelle erreichen bereits vollen Quadrikenrang21, sodass eine niedrige Wachstumsannahme aus DD/MR allein nicht ohne die beinahe volle Länge folgt. Der Fable-Stabilitätssatz ist als Methode fruchtbar, aber seine erforderliche Sättigung fehlt hier.

**Empfehlung:** Nicht auf weitere Katalogtypen bzw. P5-Tiefe ausweiten. Falls PE weiter verfolgt wird, die in §§6–7 hergeleitete Höchstzahl zwei im Nicht-Ergänzungsfall nutzen und die Existenz mindestens dreier q-Treffer erzwingen. Als zweite strukturelle Route die längenabhängige Erzwingung einer nonsingulären Quadrik statt die rohe Schurquadratform. Beide Ziele offen; die hier geprüften direkten Abkürzungen genügen nicht.

Reproduktion im Unterordner CA/mds: sh run.sh; Referenzausgabe ohne Zeiten. Node.js, keine externen Pakete. Die vier p=5 und vier p=3 Präfixe sind deterministisch erzeugt, keine exhaustive Liste aller Präfixe. Zwei unabhängige Formen von Gegenproben: echte kurz-MR-Modelle und Lochsignaturen mit festem nichtregulärem Anker; keine Signaturen als volle Lifts interpretiert.


## 6. Nachtrag: Maximale Tangentenpunkte im Nicht-Ergänzungsfall, jetzt höchstens zwei

Dieser Nachtrag ist eine eigenständige H-Folgerung aus §4; angeregt durch die gemeinsame Punkt-/Binärsignatur-Idee im Methodenpilot. Geltung p≥7 ungerade prim (ebenso ungerade Primzahlpotenz ≥7, wenn gleiche additive Geometrie verwendet). Projektive Punkte X heißt maximal, wenn ihr Nichtnullvektor t=q hat. Die Formulierung ist unabhängig von der Wahl des Vektors. Behauptung: **Wenn der Pseudo-Bogen nicht zu einem Pseudo-Oval ergänzbar ist, gibt es höchstens zwei maximale Punkte.** Falls es zwei gibt, stimmen ihre beiden Tangentenwahlen an mindestens p (ungerade vielen) Ankern überein. Das ist keine Existenzbehauptung für maximale Punkte und kein Ausschluss des ganzen P4-Restes.

### 6.1 Maximalpunkte sind Kappenpunkte, höchstens vier [H]

Für einen maximalen Punkt liegt er an jedem Anker in genau einer der beiden Tangenten. Gäbe es drei kollineare maximale Punkte, dann liegen an jedem Anker zwei in derselben Tangente. Die ganze projektive Gerade liegt dann in dieser Tangente; ihr zweidimensionaler Vektorraum würde das fehlende Pseudo-Oval-Element liefern. Also keine drei kollinear ohne Ergänzung.

Drei maximale Punkte sind daher unabhängig. Sie können an höchstens einem Anker alle dieselbe Tangente wählen, denn Tangentenräume verschiedener Anker haben Schnittdimension2. Fünf maximale Punkte würden an jedem Anker mindestens ein monochromatisches Tripel liefern (fünf Punkte, zwei Tangentenfarben), aber jedes der zehn Tripel kann höchstens einmal monochromatisch sein. Für q>10 ist das unmöglich. Somit höchstens vier. Vier koplanare Punkte bilden eine Kappe in einer projektiven Ebene. Höchstens vier Anker tragen ein monochromatisches Tripel (jedes Tripel höchstens einmal); alle anderen teilen die vier in zwei Paare. Jede der drei Paarpartitionen kann höchstens an einem Anker vorkommen: die beiden Paargeraden schneiden sich in einem Punkt der gemeinsamen Tangentenintersection U_i. Derselbe Punkt kann nicht in zwei verschiedenen U_i liegen. Es gäbe höchstens sieben Anker, Widerspruch. Vier maximale Punkte sind folglich unabhängig.

### 6.2 Dreier-Monochromie und gemischter Schnitt [H]

Drei maximale Punkte X1,X2,X3, unabhängig wie oben. In W3=span(X1,X2,X3) betrachte projektive Punkte mit allen drei Koeffizienten ungleich0, insgesamt (p−1)^2. Die jeweilige Paargerade span(Xr,Xs) trifft höchstens zwei U_i; drei nichtnullige Vektoren aus drei solchen Komponenten wären linear abhängig, gegen DD. Jeder Schnitt ist höchstens 1D (sonst lägen die Maximalpunkte in U_i). An einem gemischten Anker (2+1 Farben) kann ein voller Punkt nur dann zu einer Tangente gehören, wenn die Kombination der beiden gleichfarbigen Punkte in U_i liegt: die Einzelkomponente hat im Quotienten nichtnulliges Bild. Eine solche Paarrelation entspricht einer festen, von null verschiedenen Koeffizientenratio und einer Geraden von p−1 vollen Punkten. Pro Paartyp gibt es höchstens zwei dieser Verhältnisgeraden, mit verschiedenen Verhältnissen (U_i paarweise disjunkt).

Ohne monochromatischen Anker müssten alle (p−1)^2 vollen Punkte auf diesen höchstens sechs Verhältnisgeraden liegen, da sie nicht in einem U_i liegen können (Einzelfarbe nichtnullig) und t ungerade sein muss. Für p>7 unmöglich durch Zählung; bei p=7 reicht die Gleichheit 6·6=36 nicht, denn sechs Geraden aus höchstens zwei je Paartyp enthalten notwendig zwei sich im vollen Bereich schneidende Geraden verschiedener Typen. Also genau ein monochromatischer Anker i. Weiter: falls eine gemischte Verhältnisgerade vorkommt, kann sie auf ihren ≥6 vollen Punkten höchstens vier andere Verhältnisgeraden verschiedener Typen und höchstens einen Punkt von U_i treffen. (Geraden desselben Typs sind auf vollen Punkten disjunkt; die gesamte Verhältnisgerade geht durch den Einzelpunkt, der nicht in U_i liegt.) Ein verbleibender Punkt hat t=2, unmöglich. Somit gilt:
**(TM)** jedes Tripel unabhängiger Maximalpunkte hat genau einen monochromatischen Anker; bei jedem 2+1-Anker schneidet U_i die Paargerade der gleichfarbigen Punkte trivial.

### 6.3 Vier unabhängige Maximalpunkte fallen [H]

Seien X1,…,X4 unabhängig. Gibt es keinen vollständig monochromatischen Anker, dann hat nach (TM) jedes der vier Tripel seinen eigenen 3+1-Anker. Alle übrigen Anker sind 2+2. In einem 2+2-Anker können die beiden Paarbilder bei einem Punkt mit vier nichtnulligen Koeffizienten nicht verschwinden, nach (TM) je durch Hinzunahme eines Einzelpunkts der Gegenfarbe. Er liefert daher keinen Tangententreffer. In einem 3+1-Anker hat der Schnitt von U_i mit dem 3D-Raum der drei gleichfarbigen Punkte Dimension≤1 (ein 2D-Schnitt träfe jede Paargerade; (TM) mit dem vierten Punkt verbietet dies), und nichtnullige Vektoren darin haben alle drei Koeffizienten nichtnullig. Folglich trägt dieser Anker höchstens p−1 projektive volle Punkte. Der Einzelpunkt verhindert, dass ein voller Punkt überhaupt in U_i liegt. Es wären (p−1)^3 volle Punkte insgesamt, aber nur höchstens 4(p−1) mögliche Treffer. Widerspruch zu ungeradem t. Es gibt also einen Anker i mit allen vier gleichfarbig, und er ist eindeutig nach (TM). Sein Tangentenraum H=span(X1,…,X4) ist genau der 4D-Raum dieser vier unabhängigen Vektoren. Alle anderen Anker teilen die vier in 2+2. Ihre zwei Tangenten schneiden H exakt in den beiden koordinatenweise durch ein Paar erzeugten 2D-Räumen P_j^+,P_j^−: die Schnittdimension ist jeweils2, beide Paarpunkte sind enthalten.

Fixiere einen Nichtnullvektor u eines beliebigen 2D-Komplements von H. Jeder U_j, j≠i, ist ein Graph über diesem Komplement (H trifft kein anderes U_j) und schneidet u+H in genau einem Punkt u+w_j. Die w_j sind verschieden, da die U_j paarweise disjunkt sind. Die andere Tangente von i schneidet u+H in einer affinen 2-Fläche E mit Richtung U_i. Sie enthält kein w_j. In F2 (nur als Koeffizientenkörper für Indikatoren, p bleibt ungerade) definiere D auf H durch die Vereinigung E∪{w_j:j≠i}; Gewicht |D|=2q−1. Außerhalb dieser Zentren ist die Anzahl der Tangententreffer ungerade, an jedem Zentrum genau2; deshalb die exakte Paritätsidentität auf der ganzen affinen Faser:
D(w)=1+Σ_{j≠i}[1_{w_j+P_j^+}(w)+1_{w_j+P_j^−}(w)].
Jede Paarzylinderfunktion hängt nur von zwei der vier X-Koordinaten ab. Also ist D von Supportgrad≤2, d.h. Summe von Funktionen auf höchstens zwei Koordinaten.

Wähle eine Koordinate, deren Restriktion auf U_i nichtnullig ist. Jede der p Schichten D_a enthält die p Punkte einer affinen Geraden aus E; ihre Projektionen auf die übrigen drei Koordinaten sind paarweise disjunkt (sonst enthielte U_i den entsprechenden X-Achsenvektor, unmöglich). Differenzen zweier Schichten haben Supportgrad≤1, sind also Summen von Ein-Koordinaten-Funktionen. Eine solche Nichtnullfunktion auf p³ hat Gewicht mindestens p²: entweder konstant1 oder mindestens eine Koordinate trägt nichtkonstant bei, dann hat jede parallele Gerade mindestens einen Treffer. Deshalb sind alle Schichten mit Gewicht <p²/2 identisch. Jede Schicht hat Gewicht≥p und Gesamtgewicht ist 2p²−1; höchstens floor((p²−1)/((p²+1)/2−p))=floor(2(p+1)/(p−1))=2 Schichten sind schwer (p≥7). Mindestens p−2 identische leichte Schichten enthalten daher gemeinsam die disjunkten p-Punkt-Linien aller dieser Schichten. Gewicht≥p(p−2)^2>2p²−1. Widerspruch.

### 6.4 Drei unabhängige Maximalpunkte fallen [H]

W3=span(X1,X2,X3) liegt im eindeutigen monochromatischen 4D-Tangentenraum H des Ankers i. Andere Anker sind 2+1; ihre Tangentenschnitte mit H sind der koordinatenweise Paar-Zweiraum in W3 und ein komplementärer Zweiraum, dessen Schnitt mit W3 genau der Einzel-X-Achse entspricht (die beiden Schnitte haben trivialen gemeinsamen Schnitt, weil U_j∩H=0). Setze H=W3⊕Fp z. Verwende dieselbe affine-Faser-Paritätsidentität wie oben, mit E und den Zentren. Für jede feste z-Schicht D_z haben die affine Paar-Zylinderfunktion und die affine Einzel-Zylinderfunktion Supportgrad≤2 in den drei X-Koordinaten: der Paar-Zylinder ist entweder abwesend oder eine ganze Koordinatenpaar-Fläche; der Einzel-Zylinder schneidet jede Schicht in einer Linie parallel Einzelachse. Also keine dreifachen gemischten Differenzen von D_z.

**Fall U_i nicht in W3.** In jeder z-Schicht liegt eine p-Punkt-Gerade von E; ihre Richtung ist U_i∩W3 und nicht eine X-Achse. Eine Supportgrad-2-Funktion auf p³, die eine Nicht-Achsen-Gerade enthält, hat Gewicht mindestens 2p für p≥7: hätte sie kleineres Gewicht, schichte nach einer Koordinate, die auf der Geraden variiert. Jede der p Schichten trägt ≥1 Punkt. Zwei verschiedene Schichten haben Differenz von Supportgrad≤1 auf p², mit Mindestgewicht p. Daher alle leichten Schichten (Gewicht<p/2) identisch; höchstens zwei schwere durch Gesamtgewicht≤2p−1 und je Schicht ≥1. Die mindestens p−2 identischen leichten Schichten enthalten die p−2 verschiedenen projizierten Geradenpunkte. Das Gewicht≥(p−2)^2>2p−1 ist ein Widerspruch. In unserer Lage folgte Gesamtgewicht mindestens p·2p=2p², statt 2p²−1.

**Fall U_i⊂W3.** E liegt in einer z-Schicht. Ihre affine Ebene P kann in den drei X-Koordinaten durch Skalierung und Translation als x+y+z=0 beschrieben werden (hier z die dritte X-Koordinate, nicht die vorstehende Schichtkoordinate), weil keine der X-Achsen in U_i liegt. Sei S der zusätzliche Träger von D in dieser Schicht außerhalb P. Für jeden Basispunkt b∈P und d∈Fp* wähle den 8-Ecken-Würfel mit Achseninkrementen d,d,−d. Genau drei Ecken liegen auf P (Basis, Inkrementpaare 1+3 und 2+3). Drei ist ungerade; die dreifache gemischte Differenz einer Supportgrad-2-Funktion ist null, also muss mindestens eine der übrigen fünf Ecken in S liegen. Jeder Punkt w außerhalb P ist in genau fünf solchen Würfeln als Ecke vertreten: die fünf nichtnulligen Summenkoeffizienten 1,1,−1,2,1 bestimmen jeweils eindeutig d und die Basisecke. Exakte Zählung liefert 5|S|≥p²(p−1)>5(p²−1) für p≥7. D hat aber im ganzen 4D-Faserraum Gewicht2p²−1 und enthält alle p² Punkte von P, also |S|≤p²−1. Widerspruch.

Damit sind auch drei maximale Punkte ohne Ergänzung ausgeschlossen: höchstens zwei.

### 6.5 Zwei Maximalpunkte: mindestens p gemeinsame Tangentenwahlen [H]

Seien X1,X2 maximal, L=span(X1,X2). Die Anzahl a der Anker mit gleichfarbiger Wahl ist ungerade: für jeden vollen inneren Punkt der projektiven Geraden L außerhalb aller U_j ist t=a (mindestens p−1−2>0 solcher Punkte). Ohne Ergänzung a<q. Fixiere einen gleichfarbigen Anker i. In H (seine Tangente) enthält U_i die Achsen X1,X2 nicht. Die Tangentenschnitte anderer gleichfarbiger Anker mit H sind L und ein zu L komplementärer Zweiraum; bei gemischten Ankern schneiden beide Tangentenschnitte L jeweils genau in einer X-Achse. Verwende wieder die affine Faserparität D=1+Summe der Tangentenzylinder, |D|=2q−1. Schichte nun nach H/L (q Schichten). In jeder Schicht sind die Beiträge gleichfarbiger Anker Konstanten (L-paralleler Zylinder) und je ein Singleton (komplementärer Zylinder); die Beiträge der gemischten Anker sind entweder leer oder Achsen-Geraden. Daher hat D nach Addition der a−1 Singleton-Toggles in jeder Schicht Supportgrad≤1. Jede dieser a−1 komplementären affine Flächen trifft E genau einmal: ihre Richtungen sind komplementär, da P_j als Tangentenschnitt von j disjunkt zu U_i ist.

Wenn U_i∩L=0, verteilt E genau einen Punkt pro Schicht. Nach Toggles verbleibt mindestens in q−a+1 Schichten ein solcher getroffener Punkt. Jede dieser Schichten hat dann Gewicht≥p (Supportgrad≤1 auf p²), und der gesamte Togglepreis ist höchstens q(a−1). Daher p(q−a+1)≤2q−1+q(a−1)=q(a+1)−1. Für a≤p−2 ist das unmöglich, weil die Differenz der linken und rechten Seiten q(p−a−1)−p(a−1)+1≥3p+1.

Ist dim(U_i∩L)=1, enthält E in p Schichten je eine nicht-achsenparallele Gerade, p Punkte. In diesen p Schichten werden insgesamt ≤a−1 E-Punkte durch Toggles entfernt; bezeichne deren Zahl pro Schicht mit r_c. Eine binäre Supportgrad-1-Funktion auf p² mit ≥p−r_c Einsen auf einer nicht-achsenparallelen Geraden hat mindestens (p²−r_c²)/2 Einsen: bezeichne die Anzahl der Einsen der beiden Ein-Koordinaten-Funktionen (konstanten Beitrag auf einer davon absorbiert) mit k,l. Auf der nicht-achsenparallelen Geraden sind beide Koordinaten Bijektionen; daher p−r_c≤k+l≤p+r_c. Gewicht p(k+l)−2kl≥(p²−r_c²)/2. Summe über p Schichten, Gesamt-Togglepreis dort ≤p(a−1), ergibt D-Gewicht mindestens p³/2−(a−1)²/2−p(a−1). Für a≤p−2 und p≥7 ist dies >2p²−1. (Setze a−1≤p−3: der Unterschied ≥p³/2−7p²/2+6p−7/2>0.) Also beide Fälle a≥p−1, wegen Parität a≥p.

### 6.6 Positivkontrolle und Grenze [N/H/V]

Der unabhängige Prüfer zählt echte Vektoren für den regulären affinen K-Kegelschnitt (Teilraum U_t={(a,ta,t²a):a∈K}, Tangenten b=ta und c=2tb−t²a) exakt vollständig auf. Für p=3: t=1:360, t=3:288, t=9:8; p=5: 7800,7200,24; p=7:58800,56448,48. Sämtliche vier Momentenformeln aus §4 stimmen genau; maximale Vektoren liegen in der missing component U∞ mit q−1 Nichtnullvektoren, wie erwartet. Die Steinwürfelzählung aus §6.4 wurde bei p=3,5,7 über 18/100/294 Würfel geprüft; jeweils exakt drei P-Ecken und jede Off-P-Ecke in genau fünf Würfeln. Die Ungleichung schließt ab p≥7 aus, nicht bei p=3/5. Prüfer inkl. Kontrollfällen, Referenzausgabe, SHA256SUMS identisch.

**Stärkster neuer Zwischenstand:** Entweder ist der Pseudo-Bogen ergänzbar (genau p+1 maximale Projektivpunkte auf seiner Ergänzungsgeraden), oder er besitzt höchstens zwei maximale Projektivpunkte (und bei zweien mindestens p gemeinsame Lochwahlen). Ein Beweis, dass in jedem solchen Bogen mindestens drei maximale Punkte existieren, oder ein anderer Ausschluss der Fälle 0,1,2, würde jetzt PE vollständig entscheiden. Das ist die exakte Hürde; die vorhandenen ersten zwei Inzidenzmomente geben keine solche Untergrenze.

## 7. Zusätzliche Zweipunkt-Kopplung; warum die Momentgleichungen noch nicht fertig sind

[H] Wir schärfen §6.5 mit einem secantenbasierten, von der Paritätsrechnung verschiedenen Argument. Seien X,Y zwei Maximalpunkte ohne Ergänzung, W ihr 2D-Vektorraum. Es seien a die Anker, an denen sie dieselbe Tangente wählen, und d=q−a die anderen. Nach §6.5 gilt a≥p, a ungerade. Insbesondere stimmen sie an mindestens zwei Ankern ab: W ist der Schnitt dieser beiden Tangenten und folglich disjunkt von sämtlichen U_i. Jeder der p−1 gemischten projektiven Punkte auf PG(W) (außer X,Y) liegt bei genau denselben a Ankern in einer Tangente: bei einem verschiedenfarbigen Anker sind die zwei Projektionen in den unterschiedlichen Lochräumen nichtnull und ihre Summe liegt in keinem der beiden.

Für jeden gemischten Punkt w bestimmt daher der Spreizungstest an jedem der d verschiedenfarbigen Anker eindeutig einen anderen sichtbaren Anker k, dessen Sekante U_i+U_k den Punkt w enthält. An k kann w dann nicht in einer Tangente liegen; also gehört k ebenfalls zu den d Ankern. Symmetrie und Eindeutigkeit ergeben ein perfektes Matching auf diesen d Ankern. Die p−1 Matchings für verschiedene gemischte Punkte sind **kantendisjunkt**: Eine Sekante, die zwei verschiedene Projektivpunkte von PG(W) enthielte, enthielte W und damit auch X, einen maximalen Punkt, Widerspruch. Daher

    (p−1)d/2 ≤ binom(d,2).

Da d>0 und gerade, folgt d≥p+1. Zusammen ergibt sich der echte Rest:

    p ≤ a ≤ q−p−1,  a ungerade.

Für p=7 und q=49 also a∈{7,9,11,…,41}; auf d=49−a Ankern existieren sechs paarweise kantendisjunkte vollständige Matchings mit geometrisch festgelegten Sekanten. Keine dieser Matchings darf nur frei als kombinatorischer Graph angenommen werden; die Sekanten entstehen aus denselben U_i. Das ist der nächste konkrete Prüfpunkt, falls tatsächlich zwei Maximalpunkte nachgewiesen werden.

[H] Die Reduktion MAX2 leistet **keinen** Nachweis, dass in jedem Pseudo-Bogen überhaupt ein Maximalpunkt existiert. Das kann nicht allein aus den ersten beiden Momenten folgen. Beispielsweise bei q=49 beträgt die Zahl der projektiven Außenseiter 19 216, die Summe t ist 38 416, die Summe (t−1)(t−3) ist 17 664. Die rein formale Verteilung

    t=1: 11824; t=3: 5184; t=5: 2208

erfüllt alle drei Gleichungen, hat aber keinen einzigen Maximalpunkt. Diese Tabelle ist ausdrücklich keine realisierte Geometrie. Man braucht eine neue räumliche oder rangtheoretische Existenzbedingung. Die bisherigen Quadriken- und Signaturtests mit kurzen Teilbögen liefern diese nicht.

[V] In Bezug auf das additive Stärke-5-Fernziel: PE (Ergänzung eines p²-Pseudo-Bogens) wäre ein wichtiger Schritt in der P4/P5-Kette, aber selbst PE muss noch mit den übrigen Regularitäts-/Erweiterungssätzen verbunden werden. Es ist nicht korrekt, MAX2 bereits als allgemeinen Ausschluss bei q=49 auszugeben. Der in #949 berichtete Volllauf bleibt unnötig groß; die neue Hürde ist wesentlich besser typunabhängig formuliert. Bei p=5 gilt das neue Paritätsargument nicht; die konkrete P5-Rechnung ist dort weiterhin der relevante Ausschluss.

## 8. Methodenpilot Lemma Z: gemeinsame Defektprojektoren

### 8.1 Exakte globale Algebra

[Ü] Rahmen: [Nr.455 / GLOBAL](https://github.com/Justus42/covering-arrays-theory/blob/10515b76c3948959b060ac9986c3bde9503dd1cc/docs/fernziel/LEMMA_Z_GLOBAL_ASTRA.md), [Rand4](https://github.com/Justus42/covering-arrays-theory/blob/10515b76c3948959b060ac9986c3bde9503dd1cc/docs/fernziel/LEMMA_Z_RAND4_ASTRA.md), [K4](https://github.com/Justus42/covering-arrays-theory/blob/10515b76c3948959b060ac9986c3bde9503dd1cc/docs/fernziel/LEMMA_Z_K4_ASTRA.md), [RCH/GK](https://github.com/Justus42/covering-arrays-theory/blob/10515b76c3948959b060ac9986c3bde9503dd1cc/docs/fernziel/LEMMA_Z_RC_DOPPELLOCH_DOT.md) sowie [STREUUNG](https://github.com/Justus42/covering-arrays-theory/blob/10515b76c3948959b060ac9986c3bde9503dd1cc/docs/fernziel/LEMMA_Z_STREUUNG_OPUS.md). N2M-Anstoß: [DP/SD](https://github.com/Justus42/matmul-rank-n2m/blob/1623d26c74609a3b78d7b7a4a56be92978b74945/erkundung/char2-allgemein/chatgpt-defektprojektor-transfer-333.md), echter Defektprojektor statt bloßer Überschusszahl. Wir untersuchen die *anderen* (reellen orthogonalen) Projektoren des CA-Zeilenraums; keine Übertragung der Brent-Identität.

[H] S⊂[q]^{q+2} geradeneinfach und flächenblockierend, N=B+c, B=q^q. Für jedes ausgelassene Koordinatenpaar I ist die Zerlegung von S nach Außenworten eine Partition in exakt B nichtleere Fasern. Auf R^S sei P_I der orthogonale Projektor auf die auf jeder Faser konstanten Funktionen, Q_I=Id−P_I. Damit rank Q_I=c. Für Fasergröße n_I(v) seien d_I(v)=1−1/n_I(v). Die Matrixeinträge sind:

    (Q_I)_{vv}=d_I(v);
    (Q_I)_{vw}=−1/n_I(v), wenn v≠w und v~_I w,
    sonst 0.

Geradeneinfachheit impliziert, dass verschiedene I keine gemeinsame nichtdiagonale Position haben. Daher gilt für verschiedene I,J die Spurformel

    tr(Q_I Q_J)=Σ_v d_I(v)d_J(v).

Für drei paarweise verschiedene I,J,K gilt exakt

    tr(Q_I Q_J Q_K) =
        Σ_v d_I(v)d_J(v)d_K(v)
        − Σ_{v,w,z paarweise verschieden; v~_I w, w~_J z, z~_K v}
          1/[n_I(v)n_J(w)n_K(z)].

Terme mit zwei nichtdiagonalen Faktoren verschwinden wegen der disjunkten Kanten-Träger. Jeder in einem geschlossenen Hamming-2-Dreierpfad geänderte Buchstabenort muss mindestens zweimal vorkommen. Für drei verschiedene Paarlabels ist daher ein tatsächlicher Dreiecksterm nur möglich, wenn I,J,K ein Dreieck auf drei Achsen bilden. Die zweite Spur ist nur Zeilengrad, die dritte enthält ein Vorzeichen und einen echten gemeinsamen Zyklus.

[H/N] Exakte kleine unabhängige Kontrollen: drei Rang-eins-Zweierfaserprojektoren auf einem Stern und auf einem Dreieck haben sämtliche Paarspuren 1/4, aber ihre dritte Spur ist +1/8 bzw. −1/8. Als geradeneinfache Hilfswortmengen über drei Symbolen realisieren 000,110,202,021 den ersten und 000,110,101 den zweiten Fall. Der Prüfer berechnet die Matrixprodukte unabhängig auch dicht mit rationalen Zahlen. Das sind keine überdeckenden Gesamtarrays.

### 8.2 Gemeinsamer Rang = Zykluspreis

[H] Die Summe Q=Σ_I Q_I ist positiv semidefinit. Ihr Kern besteht aus den Funktionen, die auf jeder Faser konstant sind: aus ⟨Qx,x⟩=0 folgt ⟨Q_Ix,x⟩=0 für jedes I. Sei G der vereinigte Kollisionsgraph auf S, in dem Hammingabstand zwei eine Kante liefert. Dann

    rank Q=N−#Komponenten(G).                              (G)

Das ist ein gemeinsames Bild, kein separat je Orientierungswahl bezahlter Defekt. Sei ℋ die Menge aller Fasern von Besetzung mindestens zwei. Jede Faser F trägt einen Kontrastraum A_F={x∈R^{S∩F}:Σx=0}. Die Summenabbildung ⊕_F A_F→R^S hat Bild im Rang (G) und daher Kern der Dimension

    δ_glue = Σ_F(m_F−1) − N + #Komponenten(G)
           = binom(q+2,2)c − N + #Komponenten(G).           (CYC)

Dies ist auch exakt die Zyklusrangzahl des bipartiten Inzidenzgraphen auf S und ℋ mit Kanten (v,F), v∈F: ein Kernelement der Summenabbildung hat sowohl an jedem Faservertex als auch an jedem Wortvertex Summe null, also ist es der gewöhnliche orientierte Zyklenraum (orientiere alle Kanten von F nach v). E−V+cc ergibt dieselbe Formel.

[H/Ü] Bei Rand4 c=(4+o(1))B/q² gilt Σ_F(m_F−1)=(2+o(1))B, also zwingt CYC einen **globalen Relationsraum von mindestens (1+o(1))B Dimensionen**. Das gilt auch, wenn geringe Fasergrößen entfernt werden, sofern die gesamte entfernte Überschussmasse o(B) ist, wie in Nr.455. Diese Beziehungen sind nicht unabhängige lokale Fehler pro Schicht. Die Formel selbst ist ein Euler-Inzidenzsatz, keine neue CA-Untergrenze.

[H] Für zwei disjunkte Orientierungen I,J in einem Vierwürfel zerlegt die tatsächliche Besetzung S∩W die q² Wertepaare der beiden Seiten in einen bipartiten Graphen: jedes Wort ist genau eine Kante. Sind alle Flächen getroffen, haben beide Seiten genau q² nichtisolierte Knoten; der Graph besitzt q²+ε Kanten. Die beiden Projektoren Q_I,Q_J haben je Rang ε im Würfel. Ihr Schnitt besteht genau aus den Kanten-Gewichten mit Summe null an jedem Vertex. Daher

    dim(im Q_I∩im Q_J)=ε−q²+cc,
    rank(im Q_I+im Q_J)=ε+q²−cc,

mit cc als Komponentenzahl des bipartiten Graphen. Auch dies ist eine exakte Gluing-Zahl (Relationen, nicht nur Moment). Der Zyklenraum misst reale Kanten und geschlossene reale Wege, nicht fehlende Kreuzungen.

[Ü/V] Der globale CYC-Satz liefert den richtigen Typ eines Invariants, aber nicht sein gewünschtes Vorzeichen: Die kritische Randfolge hat gerade sehr viele echte gemeinsame Relationen. Ein Ausschluss erforderte, dass diese Relationen mit den regulären Viertausch-/Portbedingungen nicht gleichzeitig realisierbar sind. Weder Zyklengröße noch Zyklusrang allein gibt die nötige obere O(qB)-Schranke für K4. Für kurze Zyklen ist jede geänderte Achse mindestens zweimal zu benutzen; das schränkt ihre Lage ein, zwingt die vielen globalen Relationsdimensionen aber nicht, durch kurze Zyklen erzeugt zu sein.

### 8.3 Ein eigenständiges, scharfes Hindernis: unsichtbare echte Doppellochzeugen

[H] Ein tatsächliches Wort v, das keinen anderen Abstand-zwei-Nachbarn hat, liegt ausschließlich in Singleton-Fasern. Dann Q_I e_v=0 für **alle** I. Die gesamte nichtkommutative Matrixalgebra aus den Q_I (beliebige Wortlängen, Summen, Kommutatoren) vernichtet e_v, sofern kein konstanter Identitätsterm vorkommt; mit Identität ist ihre Wirkung dort nur skalar. Zwei solche „isolierten“ Wörter sind insofern für die reine Kollisionsoperator-Methode ununterscheidbar. Sie können gleichwohl Träger der schwierigen *virtuellen* Doppelloch-Kreuze sein.

[Ü] Der GK-Viererwürfel aus RCH §3 besitzt q=r², r=2^h, r Spezialzeichen und q−r gewöhnliche Zeichen; er ist vollständig blockierend mit 6r ausgezeichneten schweren Flächen, ε=r(q−r), und in einer festen Orientierung ab mindestens r²−5r echte D-D-Kreuzpaare. Jede der nichtgematchten speziellen k,l-Zweiflächen hat genau ein wirkliches Restwort aus dem Spezial-OA. Das ist ein echtes Vier-Koordinaten-Array und **kein** globales Rand4-Modell.

[H] Für jedes der sechs festen Koordinatenpaare existieren genau r gepaarte Spezialwertpaare; das OA auf r Zeichen hat in jedem solchen Paar genau eine Zeile. Also liegen höchstens 6r seiner r² Spezialzeilen in überhaupt einer schweren Fläche. Eine Spezialzeile kann nur einen Abstand-zwei-Nachbarn aus den neuen gemischten Wörtern haben, wenn ihre zwei Spezialwerte in dem betreffenden Koordinatenpaar gepaart sind: sonst sind weder zwei gemeinsame Spezialkoordinaten möglich noch zwei gewöhnliche gemeinsame Koordinaten; Spezial-OA und gewöhnliches OA besitzen unter sich Abstand mindestens drei. Folglich sind mindestens r²−6r Spezialwörter isoliert. Jedes D-D-Kreuz hat genau ein Spezialrestwort (verschiedene Kreuzungen dieser Orientierung verschiedene Wörter). Somit haben mindestens

    r²−11r

D-D-Kreuze einen realen Zeugen, auf dem **alle sechs Kollisionsprojektoren null** wirken. Der Quotient qD_isol/ε≥(r²−11r)/(r−1) divergiert mit r. Der stärkste naive Plan „die lokalen D-Kreuze durch eine Spur/Rangladung des tatsächlichen Basisworts kontrollieren“ ist also widerlegt, sogar bei vollständig blockierendem, rundum regulärem Vierwürfel. Nicht behauptet wird, dass die gesamte Zeilenmenge aus den Q_I plus weiteren Koordinateninformationen nicht rekonstruierbar sei. Es geht exakt um die gegenständliche reine Operatorladung auf diesen Zeugen.

[N] Neue unabhängige Konstruktion und Nachrechnung, ohne Nutzung des alten GK-Generators. Alle Zweierprojektionen und alle Dreierprojektionen aus tatsächlich erzeugten Wortmengen kontrolliert (Blockierung und Geradeneinfachheit). Anzahl D-D und isolierter Zeugen direkt aus den Faserprojektionen ermittelt. q=16,64,256:

| q | Zeilen | ε | Rang Summe aller sechs Q_I | δ_glue | D-D | davon Q-null |
|---:|---:|---:|---:|---:|---:|---:|
|16|304|48|208|80|3|3|
|64|4544|448|1652|1036|31|27|
|256|69376|3840|12796|10244|183|171|

Zusätzliche echte globale, geradeneinfache CA-Kontrollen für q=2,3, n=q+2 aus dem Paritätscode Σ x_i=0 mod q: N=8 bzw.81; alle Faserprojekte stimmen, rank Q=7 bzw.80; δ_glue=17 bzw.460. Sie liegen absichtlich weit oberhalb des kritischen Randprofils und dienen ausschließlich der Verifikation der Rang-/Zyklusformel. Exakte rational gerechnete Paar- und Dreiermomente und die disjunkten-Schnittdimensionen werden in den Referenzen ebenfalls ausgegeben.

## 9. Konsequenz für Lemma Z und weiterer Weg

[H] (ZG) aus WAECHTER: ein echtes Z-Ereignis hat ein ausgewähltes Fremdwort im Abstand zwei; (MP) aus STREUUNG: zwei disjunkte markierte Z-Wege an einem Punkt entsprechen injektiv einem *markierten* Fremdwortpaar im Abstand vier. Eine reine Matrixwortfolge in den Q_I hat außerhalb der Zusammenhangskomponenten des Abstand-zwei-Graphen überhaupt keine nichtdiagonalen Einträge. Insbesondere sind realisierte Z-Wortpaare mit isolierten Zeugen gerade nicht durch solche Wege rekonstruierbar. Der neue GK-Befund trifft die lokale D-D-Reduktion RCH; er ist **nicht** als Gegenbeispiel zur globalen K4-Vermutung aufzufassen (die vier Achsen der GK-Modelle sind keine Länge q+2).

[V] Die nötige Erweiterung wäre ein Operator auf *virtuellen* Wörtern mit einem gemeinsamen echten Zeugenregister statt allein dem Zeilenraum S. Jeder Z-Zeuge muss durch (z,i,{a,b}) markiert bleiben. Ein solcher rechteckiger Transport D von virtuellen Punkten zu realen Zeilen würde mit tr(DᵀD) die erste Anzahl und mit gekoppelten Offdiagonalprodukten die tatsächlichen K4-Paare erfassen. Das allein ist aber genau die Resthürde STREUUNG §7, kein schwächerer Zwischensatz! Der zusätzliche Eingang müsste die vier parallelen Austausche aus K4 (jeweils gemeinsame hohe Last beider Zwischenflächen) über viele Richtungen binden. Hier endet der reine Defektprojektor-Transfer. Es wäre nicht sinnvoll, jetzt Zeit in immer höhere Momente der gleichen Q_I-Matrizen zu investieren.

**Empfehlung für das nächste Lemma-Z-Ziel:** den globalen Zeugen-Transport zwischen virtuellen Punkten und S definieren und nur dann weiterverfolgen, wenn eine *zusätzliche* Rang-/Paritätsrestriktion aus echter Flächenblockierung und den regulären Fortsetzungen über alle q Richtungen gefunden wird. Die alten lokalen GK-/GP-/EW-Gegenproben müssen diese zusätzlichen Annahmen ausdrücklich verletzen. Ein erneuter Versuch mit einer einzelnen vollständig blockierten 4-Fläche ist nach §8.3 nicht tragfähig.

## 10. Gemeinsamer Lean-Baustein und geprüfte Dateien

[V] Die zwei Projektwege liefern konkrete generische mathematische Kandidaten für Lean:

- N2M: Hülle/Stern-Alternative für paarweise fast benachbarte Zeilenräume, anschließend dimensionsbasierte Sektorrechnung.
- CA: der Determinantencharakter ist eine kurze endliche Gruppenidentität; die stärkere MAX2-Parität ist eine Aussage über echte affine Projektionen und minimale Gewichte von Summen von Ein-/Zwei-Koordinaten-Funktionen. Die Projektor-Zyklusformel gehört als einfacher graphalgebraischer Satz in dieselbe Art von Werkzeugbibliothek.
- Ein gemeinsamer Zertifikatskern für Rang, linke Kernzeugen und vollständige Fallabdeckung wäre sinnvoll; er muss aber Normalform- und Semantikbrücken getrennt prüfen. Kein Lean installiert/ausgeführt in diesem Pilot.

[N] ZIP-Unterordner `CA/mds` enthält den vollständigen Node-Prüfer, `CA/lemma_z` den unabhängigen Python-Prüfer. Keine Suche über die 1347 Ordnung-49-Spreizungen, keine neuen Kappenregister. Referenzen deterministisch, ohne Zeiten; POSIX-run.sh und SHA256SUMS. Die beiden Projektberichte gehören zusammen, aber die mathematischen Ergebnisse haben ausdrücklich verschiedene Geltungsbereiche.

**Stärkster nächster Schritt:** Bei MDS nicht mehr versuchen, einzelne Sternspreizungen zu erraten: die typfreie MAX2-Reduktion ist nun da. Es fehlt eine Existenzschranke für mindestens drei maximale Tangentenpunkte oder der Ausschluss der Fälle 0,1,2. Bei Lemma Z ist der direkte Projektoransatz präzise eingegrenzt; für den verbliebenen Doppellochzweig braucht es die globale virtuelle Zeugeninformation. Keine neue Gesamtuntergrenze CAN oder nichtlineare MDS behauptet.


**Abschließende Reproduktion (N):** Gemeinsame ZIP separat nach /tmp extrahiert; `PYTHONSAFEPATH=1 sh run.sh` (POSIX-sh), Rückgabecode 0. Alle 11 SHA256-Einträge und sämtliche drei Referenzvergleiche identisch. Kein Lean-Lauf.
