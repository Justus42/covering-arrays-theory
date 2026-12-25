Außerhalb der Stufen, ungeprüft, kein Status.

# MDS-Moonshot: obere Kante – drei affine Hüllen sind zu viel

25.12.2026 · Ein Ziel: der nichtlineare MDS-Fall `t=q−2`, also Mindestabstand 5 und Länge q+2. Keine Änderung am Repo, keine Lean-Formalisierung.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| Schnitt dreier verschiedener lateinischer Hüllen mit gemeinsamer gelöschter Spalte ist exakt die einfach punktierte MDS-Menge | hergeleitet aus Lemma T/T1 | alle ungeraden q≥5 |
| Vier feste Spalten liefern eine auflösbare K₄-Packung mit dreiecksfreiem kubischem Rest | hergeleitet | alle ungeraden q≥5 |
| Diese lokale Bedingung allein schließt q=7,9,11 nicht aus: konkrete Packungszeugen | nachgerechnet | vier Spalten, nicht globaler Code |
| **Separabler Relationsrang ≤ N−t; Gleichheit erzeugt einen linearen MDS-Code** | hergeleitet | beliebiges Index-1-OA über einem Primzahlalphabet, 2t>N, 1≤N−t |
| **Bei einem hypothetischen Code der oberen Kante hat jede einfache Punktierung höchstens zwei unabhängige separable Relationen; sie ist nicht linear äquivalent** | hergeleitet | q=p prim, p≥7 |
| **Graph der gruppenaffinen Hüllen hat Maximalgrad 2; höchstens p+2 affine Hüllen insgesamt** | hergeleitet | q=p prim, p≥7; beliebige Symbolkarten je Hülle |
| Ausschluss aller hypothetischen Codes | nicht erreicht | insbesondere bleibt eine einzelne affine Hülle (V1) möglich, soweit dieser Bericht reicht |

**Kernaussage.** Eine Lösung der MDS-Vermutung von oben verlangt nun, schon drei affine Hüllen mit einer gemeinsamen Spalte zu erzwingen – nicht die Linearität aller Hüllen, aller Schnitte oder des ganzen Codes. Bei p=11 müssen mindestens 65 von 78 Hüllen nicht gruppenaffin sein; bei p=13 mindestens 90 von 105. Diese neue notwendige Bedingung ist bislang nicht unabhängig gegengelesen. Die Herleitung benötigt weder Desargues-Annahmen über beliebige Ebenen noch gemeinsame Symbolkarten der Hüllen. Sie benutzt Primzahligkeit ausdrücklich.

## 1. Eingänge und Notation

[Übernommen] Fable, [R4_MDS_MOONSHOT_FABLE.md, §§3.6–3.8](https://github.com/Justus42/covering-arrays-theory/blob/main/docs/fernziel/R4_MDS_MOONSHOT_FABLE.md), Blob ee640d85146db1b03c0af85e997f692e8113c5e9, insbesondere Lemma T und T1 sowie V1. Das Dokument wurde gelesen. V1 verlangt den Ausschluss bereits bei **einer** gruppenaffinen Hülle; es wird hier nicht als Eingang verwendet.

[Übernommen] [Satz K, registrierter Eintrag PALOMAR-2026-12-23-000114](https://palomar-registry.org/entry?id=PALOMAR-2026-12-23-000114&version=1), THEOREMS Nr. 357: kein Index-1-OA(q⁴;4,q+2,q) für ungerades q≥7. Für Primzahlen kann stattdessen der ältere lineare MDS-Satz von Ball (2012) verwendet werden, siehe §6. Es wird hier nur die **lineare** Konsequenz (über Dualität) benötigt.

[Hergeleitet/Definition] Sei C ein hypothetischer (q+2,q^{q−2},5)-Code. N=q+2, I={1,…,N}, E_i=C punktiert in i, F_ij=C punktiert in i,j. E_i hat Länge q+1, Abstand 4; F_ij Länge q, Abstand 3. Beides sind Index-1-OA derselben Stärke t=q−2. Für i≠j sei L_ij die Vereinigung von F_ij und den Wörtern im Abstand ≥2 von F_ij, der lateinische Hyperwürfel nach T1. Bei Aussagen über vollständige Wörter bezeichnet L_ij zusätzlich dessen Zylinder, also ohne Einschränkung an den beiden gestrichenen Stellen.

[Definition] Für q=p prim bedeutet „gruppenaffin“ hier: Es gibt je verbleibender Koordinate eine *beliebige* Bijektion auf F_p, sodass die Hülle durch Summe dieser Werte = 0 definiert ist. Das ist genau die Isotopie zum Summen-Null-Code über Z/pZ; keine gemeinsame Karte wird im Voraus festgelegt. Bei zusammengesetztem q wird dieses Wort in den Relationssätzen nicht verwendet.

## 2. Angriff A: die Hüllen als ein gemeinsames System

### 2.1 Der Dreifach-Stern

[Hergeleitet] Für festes i gilt in der Wortmenge der Länge q+1:

**E_i = L_ij ∩ L_ik ∩ L_iℓ** für je drei paarweise verschiedene j,k,ℓ≠i. Dabei sind die Hüllen als Zylinder auf den q+1 Koordinaten von E_i verstanden.

Begründung, vollständig:

* Ist w∈E_i, so liegt jede Punktierung von w in F_ij. Alle Hüllen sind erfüllt.
* Hat w Abstand 1 von E_i, so gibt es wegen Mindestabstand 4 genau einen nächsten Codepunkt mit Abweichungsposition j. Punktieren in j liefert ein Wort von F_ij. Punktieren in k≠j liefert ein Wort in Abstand genau 1 von F_ik: Abstand 0 würde einen weiteren Codepunkt von E_i in Abstand ≤1 liefern. Somit ist genau die Hülle j erfüllt.
* Hat w Abstand ≥2, so liefert Lemma T (ungerades q) eine Paarung disjunkter Abweichungspaare der E_i-Wörter in Abstand 2, mit genau 0 oder 2 ungepaarten Positionen. Insbesondere gibt es einen Codepunkt in Abstand 2 (q≥5). Nach Punktieren in j ist w nie selbst ein F_ij-Wort. Es liegt genau dann in Abstand 1 von F_ij, wenn j in einem Abweichungspaar vorkommt. Sonst liegt es in der Lochmenge. Somit sind genau 0 oder 2 Hüllen erfüllt.

Daraus folgt die behauptete exakte Schnittgleichheit. Es genügt nicht, nur drei Hüllen einzeln zu zählen; die Gleichheit gilt punktweise.

[Hergeleitet] Auf den **vollständigen** Wörtern x gilt für die Indikatoren: 1_{L_ij}(x) 1_{L_ik}(x) 1_{L_iℓ}(x) = 1_C(x)+∑_{y:d(x,y)=1, Abweichung in i} 1_C(y). Die rechte Seite ist wegen Abstand 5 höchstens 1. Der Schnitt ist damit exakt der i-Zylinder von C.

[Kontrolle der übernommenen Voraussetzung] T benutzt die ersten zwei Momente der Zahl m der nächsten Paare für w in Abstand ≥2. Mit n'=q+1, |E|=q^{q−2} gibt es |E|q²(q−1) solche Wörter. Die Summen sind |E| binom(n',2)(q−1)² und 6|E|binom(n',4)(q−1) für m bzw. m(m−1). Die zweite Abzählung kommt von geordneten Paaren von Codepunkten im Abstand 4 mit sechs Zwischenwörtern. Damit ist E[(n'−2m)(n'−2m−2)]=0. Für ungerades q sind alle Summanden nichtnegativ. T1 folgt ebenfalls aus dieser Paarung: für ein Loch w der Punktierung bleibt die gelöschte Koordinate in jeder Fortsetzung ungepaart; die q Fortsetzungen liefern q(q−1)/2 verschiedene Codepunkte von F in Abstand 2. Diese treffen je zwei verschiedene Nachbarn von w, ohne Doppelbelegung wegen Mindestabstand 3. Alle Nachbarn liegen deshalb in Abstand 1 zu F. Die Löcher sind untereinander nicht benachbart; F samt Löchern ist unabhängig im Hamminggraphen, hat q^{q−1} Wörter und ist somit eine MDS-Hülle vom Abstand 2.

### 2.2 Vier-Spalten-Test: gemeinsame Packung statt einzelner Momente

[Hergeleitet] Fixiere c∈C, nenne seine Symbole in jeder Spalte 0. Sei U eine Vierermenge von Positionen. Ändere nur Symbole in U.

Für {a,b}⊂U, {i,j}=U\{a,b}, liefert L_ij nach Fixierung der anderen q−2 Koordinaten eine Bijektion zwischen den Symbolen in a,b (Abstand 2, Stärke q−1). Sie enthält (0,0), also ist ihre Einschränkung auf Nichtnullsymbole ein perfektes Matching zwischen zwei Gruppen der Größe m=q−1.

Die sechs Matchings bilden einen einfachen 4-partiten kubischen Graphen. Er ist **dreiecksfrei**. Denn ein Dreieck auf den drei Koordinaten a,b,c∈U mit Nichtnullsymbolen erfüllt L_{i,a}, L_{i,b}, L_{i,c}, wobei i die vierte U-Koordinate ist. Die Dreifach-Stern-Gleichheit verlangt, dass das Wort mit drei Änderungen gegenüber der Punktierung des Ausgangscodeworts in E_i liegt. Das widerspricht Abstand 4.

Für jeden Punkt h außerhalb von U betrachte die C-Wörter, die auf dem Komplement von U∪{h} mit c übereinstimmen. Es werden genau t−1=q−3 Koordinaten fixiert, also erhält man genau q Wörter, davon q−1 andere als c. Jeder dieser q−1 Punkte unterscheidet sich auf allen fünf freien Koordinaten von c, und in jeder freien Koordinate sind seine Symbole paarweise verschieden. Die Projektion auf U bildet folglich eine Parallelklasse von m Viererblöcken (jeder Block ein K₄ im 4-partiten Graphen).

Verschiedene h liefern kantendisjunkte Klassen: Eine Übereinstimmung in zwei U-Positionen würde bedeuten, dass die beiden Codewörter im Vereinigungs-Träger von sechs Positionen an höchstens vier Stellen differieren. Außerdem benutzt keine dieser Klassen eine der sechs Hüllenkanten, weil das Wort mit nur den beiden betreffenden Änderungen durch die Projektion des zugehörigen Codeworts von F_ij im Abstand 1 (Änderung h) liegt. Abstand 0 ist wegen Abstand 3 von F_ij ausgeschlossen, denn c projiziert auf ein Wort im Abstand 2.

Je Gruppenpaar gibt es genau m−1=q−2 Klassen, jede mit m Kanten. Es bleiben genau m Kanten übrig, also genau das Hüllenmatching. Insgesamt ist der vollständige 4-partite Graph auf vier Gruppen der Größe m in m−1 K₄-Parallelklassen und eine dreiecksfreie 3-reguläre Reststruktur zerlegt.

[Nachgerechnet] Das folgende Muster erfüllt **alle** Bedingungen dieses lokalen Tests für m=10 (q=11). Für jedes Tripel (x,b,c) in der Liste bilde eine Parallelklasse aus den m Blöcken
(a,a+x,a+b,a+c) modulo m, a=0,…,m−1.
Die Liste ist:
```
(0,0,0) (1,2,3) (2,1,6) (3,6,8) (4,8,5)
(5,7,1) (6,3,9) (7,5,4) (8,4,7)
```
Der Rest besitzt pro Gruppenpaar genau zehn Kanten und kein Dreieck. Entsprechende Zeugen für m=6,8 sind im Prüflauf enthalten. Der negative Ausgang für m=4 betrifft nur den zyklischen Ansatz, nicht alle Packungen. Das ist keine Konstruktion eines globalen Codes. Es zeigt vielmehr, dass die Kopplung über **verschiedene** Vierermengen U hinweg noch wesentlich ist.

### 2.3 Wo die feldfreie Methode hängt

[Hergeleitet] Die vollständigen Hüllengraphen an einem Wort x sind wie folgt strukturiert. Für x∈C ist der Graph vollständig; im Abstand 1 ein Stern um die Abweichungsstelle; im Abstand 2 besteht er aus der Kante des eindeutigen Abweichungspaars plus disjunkten Kreisen auf dem Komplement; im Abstand 3 aus disjunkten Kreisen (isolierte Ecken erlaubt). Für Abstand 2 folgt die einzelne Kante durch Punktierung beider Fehler, die übrigen Inzidenzen über T auf den Punktierungen; eine gemischte Kante würde eine Punktierung im Abstand 1 zu F ergeben. Für Abstand 3 liegt keine doppelte Punktierung in F; T gibt daher Grad 0 oder 2 an jeder Position. Die Nachbarschaft und die Codepunktstruktur sind also nicht unabhängig.

[Hergeleitet] Entlang einer Symbolgeraden (Koordinate i beweglich) mit festem w in Abstand 2 von E_i seien M(w) die Abweichungspaare. Ihre zugehörigen C-Wörter haben **verschiedene i-Symbole** (sonst Abstand höchstens 4). Genau |M| Geradenpunkte liegen so im Abstand 2, der Rest im Abstand 3. Für jedes Paar e von Positionen außerhalb i trifft L_e diese Symbolgerade genau einmal, weil L_e lateinisch ist. Ist e∈M, ist dieser Treffer die isolierte Fehlerkante beim entsprechenden Abstand-2-Wort; sonst ist er eine Lochkante. Die 0 oder 2 ungepaarten Positionen haben in jedem Punkt der Symbolgeraden Hüllenkanten nach i. Die verbleibenden Kanten von K_{q+1}\M verteilen sich auf diese q Punkte als Kreise bzw. (bei zwei ungepaarten Punkten) Wege zwischen den beiden festen Endpunkten und Kreise. Am Abstand-2-Punkt sind außerdem die beiden Positionen der isolierten Fehlerkante von der restlichen Zerlegung ausgeschlossen.

Dieser genaue Zeilenverband ist eine zusätzliche Kopplung für einen späteren globalen Test. Die lokale Viererpackung (§2.2) oder diese einzelne Symbolgerade allein liefert hier keinen Widerspruch. Ich habe keinen Test über alle überlappenden Vierermengen aufgebaut.

## 3. Angriff B (Hauptergebnis): ein Primzahl-Relationslemma

Der folgende Schritt ist unabhängig von Abstand 5 und setzt keine Linearität voraus.

[Hergeleitet] Sei A ein Alphabet mit p Elementen, p prim, und D ein beliebiges Index-1-OA(p^t;t,N,p) mit t<N und 2t>N. Fixiere d⁰∈D. Über F_p definiere den Vektorraum
```
V(D) = { (f_1,…,f_N) : f_i:A→F_p, f_i(d_i⁰)=0,
                          Σ_i f_i(d_i)=0 für alle d∈D }.
```
Dann gelten:

1. Jede von null verschiedene Relation besitzt **mindestens t+1 bijektive Komponenten**.
2. dim V(D) ≤ N−t.
3. Bei Gleichheit existiert ein linearer [N,N−t,t+1]_p-MDS-Code.

**Begründung von 1.** Sei S der Träger der nichtidentisch verschwindenden Komponenten, s=|S|. Wegen Normierung ist jede davon nichtkonstant. Wäre s≤t, könnten wir alle s Symbole frei einstellen, die Relation auf ein einziges frei verändertes Symbol reduzieren und f_i=0 für jedes i∈S erhalten. Daher s>t.

Setze ζ=exp(2πi/p) und b_i=|p⁻¹∑_{a∈A} ζ^{f_i(a)}|. Für i∈S ist 0≤b_i<1: Gleichheit im Dreiecksargument wäre Konstanz von ζ^{f_i(a)}, also auch von f_i.

Teile S in eine beliebige t-Menge T und S\T der Größe s−t. Beide Mengen haben höchstens t Elemente, weil 2t>N≥s. Die beiden Teilsummen der Relation sind an jedem D-Wort negatives Gegenstück voneinander. Über die gleichverteilten D-Wörter sind die Symbole innerhalb jeder Teilmenge unabhängig und gleichverteilt. Erwartungswert von ζ hoch Teilsumme bilden und Betrag nehmen liefert deshalb
```
∏_{i∈T} b_i = ∏_{i∈S\T} b_i     (für jedes T⊂S, |T|=t).
```
Wären alle b_i>0, tauscht man in T eine beliebige Position i gegen j∉T. Division der beiden Produktgleichungen ergibt b_i²=b_j², also b_i=b_j. Alle b_i hätten denselben Wert b∈(0,1). Nun ist t>s−t, und b^t≠b^{s−t}; Widerspruch.

Gibt es mindestens eine, aber höchstens t Nullstellen, wähle T so, dass es alle Nullstellen enthält. Das linke Produkt ist 0, das rechte wegen s>t positiv. Also sind mindestens t+1 der b_i null.

Für p prim ist b_i=0 äquivalent dazu, dass die Häufigkeiten m_r der p Werte von f_i alle gleich sind. Denn ∑_{r=0}^{p−1}m_r ζ^r=0 und das Minimalpolynom von ζ über Q ist 1+X+…+X^{p−1} (Irreduzibilität etwa per Eisenstein nach X↦X+1). Die Häufigkeiten summieren sich zu p und sind deshalb alle 1. Somit sind mindestens t+1 Komponenten bijektiv.

**Begründung von 2.** Setze r=N−t. Wähle r beliebige verschiedene Koordinaten und in jeder zwei verschiedene Symbole x_i,y_i. Die lineare Abbildung V(D)→F_p^r mit Koordinaten f_i(x_i)−f_i(y_i) ist injektiv: Eine nichtnull Relation im Kern hätte mindestens r nichtbijektive Komponenten, aber nach 1 höchstens N−t−1=r−1. Also dim V(D)≤r.

**Begründung von 3.** Wähle bei dim V(D)=r eine Basis (f^{(a)})_{a=1}^r. Wähle in *jeder* Koordinate zwei verschiedene Symbole und bilde die r×N-Matrix G mit Spalten (f_i^{(a)}(x_i)−f_i^{(a)}(y_i))_{a}. Nach 2 sind beliebige r Spalten unabhängig. Die Zeilen erzeugen daher den behaupteten linearen MDS-Code. Dieselbe Aussage gilt für jede Wahl der Symbolpaare.

[Hergeleitet, allgemeiner Übertrag] Ist N=p+2 und 2t>N mit 2≤N−t≤p, ist Gleichheit ausgeschlossen durch Balls linearen MDS-Satz. Es gilt also dim V(D)≤N−t−1. Für t=p−2, p≥7 ergibt das dim V(C)≤3. Hier wird keine Dualität für nichtlineare Codes unterstellt: Der neue *lineare* Code stammt aus den Auswertungsfunktionalen, nicht aus einem nichtlinearen Dual.

[Wichtig] Primzahligkeit wird nur, aber entscheidend, im Schluss von b_i=0 auf Bijektivität benutzt. Bei q=p² und Ziel F_p kann b_i=0 auch eine p-fach belegte Karte bedeuten. Die Abbildung in 2 ist dann nicht notwendig injektiv. Eine direkte Übertragung des Satzes auf Primzahlpotenzalphabete ist damit nicht begründet.

## 4. Scharfe Punktierung: Rang drei ist ausgeschlossen

[Hergeleitet] Für das hypothetische C der oberen Kante über p prim, p≥7, gilt für **jede** einfach punktierte Menge E_i:
```
dim V(E_i) ≤ 2.
```

Zunächst gibt §3 dim≤3, da N'=p+1, t=p−2 und 2t>N'. Angenommen, die Dimension ist 3. Mit einer Basis f^{(1)}, f^{(2)}, f^{(3)} und der jeweiligen Normierung definiere v_j(a)=(f_j^{(1)}(a),f_j^{(2)}(a),f_j^{(3)}(a)) in F_p³. Nach dem Injektivitätsbeweis sind je drei Differenzvektoren v_j(a)−v_j(b) aus verschiedenen Positionen für beliebige a≠b linear unabhängig. Insbesondere sind alle betreffenden Differenzen nichtnull.

Wähle in allen p+1 Positionen je eine solche Differenz. Die projektiven Punkte bilden ein Oval in PG(2,p). Nach [Segre 1955, Theorem I](https://doi.org/10.4153/CJM-1955-045-x) ist es ein Kegelschnitt. Ersetze den gewählten Differenzvektor in einer einzigen Position j beliebig. Es entsteht erneut ein Oval und damit ein Kegelschnitt. Beide haben p gemeinsame Punkte; schon fünf Punkte ohne kollineares Tripel bestimmen einen nichtsingulären Kegelschnitt eindeutig. (Äquivalent: zwei verschiedene irreduzible Kegelschnitte haben höchstens vier Schnittpunkte.) Da p≥7, ist es derselbe Kegelschnitt, und der einzige noch freie Punkt ist der ursprüngliche für j. Daher liegen *alle* Differenzen an j in einer festen eindimensionalen Richtung F_p h_j.

Wegen v_j(d_j⁰)=0 und weil keine Differenz verschiedener Symbole verschwindet, gibt es eine Bijektion g_j:A→F_p mit v_j(a)=g_j(a)h_j. Die drei Relationen sagen zusammen
```
Σ_j h_j g_j(d_j)=0 für alle d∈E_i.
```
Nach Umbenennung der Symbole liegt E_i somit im Kern einer Rang-drei-Matrix. Dieser Kern hat p^{p−2} Wörter, genauso viele wie E_i; die Inklusion ist Gleichheit. **Maximaler Relationsrang einer solchen Punktierung erzwingt also Linearität bis auf Symbolkarten.**

[Übernommen] Alderson–Gács, *On the maximality of linear codes*, Theorem 1: Aus einer (auch nichtlinearen) Ein-Spalten-Erweiterbarkeit eines linearen Codes mit um eins steigendem Mindestabstand folgt lineare Erweiterbarkeit. Volltext, S. 2, Satz gelesen: [Autorenfassung](https://www.unb.ca/faculty-staff/directory/_resources/pdf/sase/alderson/maximal-codes.pdf).

[Hergeleitet, eigener kurzer Beweis für den hier benötigten Primzahlfall] E_i sei bis auf Symbolkarten linear, als Raum U über F_p. Die fehlende Koordinate des hypothetischen C definiert eine Färbung U→A. Auf jeder affinen Geraden mit einer Richtung v von Minimalgewicht 4 haben alle p Wörter verschiedene Farben, sonst läge ein Paar von C-Wörtern in Abstand 4. Fixiere eine Farbe und deren Indikator F:U→{0,1}. Er hat Mittel 1/p, ist nicht konstant, und für jede solche Richtung v gilt ∑_{a∈F_p} F(u+av)=1 für alle u. Mit den additiven Charakteren von U wird die linke Seite bei einer Frequenz λ mit λ(v)=0 durch den Faktor p multipliziert, sonst verschwindet sie. Folglich ist jeder nichtkonstante Fourierkoeffizient an einer Frequenz λ, die auf irgendeiner Minimalgewichtsrichtung verschwindet, gleich 0. Fourierinversion und Nichtkonstanz liefern mindestens einen nichtnull Koeffizienten λ≠0. Genau diese lineare Form λ verschwindet auf **keinem** Minimalgewichtswort. Ergänzung des linearen E_i um die Koordinate λ ergibt einen linearen [p+2,p−2,5]_p-Code. Sein gewöhnliches lineares Dual ist [p+2,4,p−1]_p, ausgeschlossen durch Satz K (oder direkt Ball). Das schließt die Annahme dim=3 aus.

Derselbe Erweiterungsschluss zeigt unabhängig vom Relationslemma, dass eine einzige *lineare einfache Punktierung* unmöglich ist. Neu ist die Erkennung dieser Linearität durch den maximalen separablen Relationsrang.

## 5. Drei affine Hüllen: ein Widerspruch aus dem Stern

[Hergeleitet] Sei p≥7 prim. Der Graph Γ habe die p+2 ursprünglichen Koordinaten als Ecken und eine Kante ij genau dann, wenn L_ij gruppenaffin ist. Dann hat Γ maximalen Grad 2.

Angenommen, i hat drei verschiedene Nachbarn a,b,c. Jede der drei Hüllen liefert eine separable Relation auf E_i. Dabei setze die Komponente der zusätzlich gestrichenen Position j gleich null, und ziehe von jeder anderen Bijektion ihren Wert am gewählten Normierungswort ab. Die Summe ist weiterhin null auf E_i, weil das Normierungswort selbst in der Hülle liegt. Schreibe diese drei Relationen als r_a,r_b,r_c.

Ihre Träger unterscheiden sich exakt in der jeweils fehlenden Komponente. Sie sind also paarweise nicht proportional. Insbesondere sind r_a und r_b unabhängig. Nach §4 ist V(E_i) höchstens zweidimensional, also ist r_c eine Linearkombination von r_a,r_b.

Die Gleichungen r_a=r_b=0 (gemeint: die Summe der jeweiligen Funktionen ist null) definieren auf der Länge p+1 eine Menge von genau p^{p−1} Wörtern: Wähle alle Symbole außer in a,b beliebig. Die Gleichung r_a enthält nicht a, aber eine Bijektion in b; sie bestimmt b eindeutig. Die Gleichung r_b bestimmt a eindeutig, unabhängig von b. Die dritte Gleichung folgt aus der linearen Relation und schränkt nichts weiter ein. Dies ist der Schnitt der drei Hüllen. Nach §2.1 ist der Schnitt aber exakt E_i mit p^{p−2} Wörtern. Widerspruch.

[Hergeleitet] Summation der Grade liefert |E(Γ)|≤p+2. Also müssen wenigstens (p+2)(p−1)/2 Hüllen nicht gruppenaffin sein. Konkrete Werte:

| p | Hüllen insgesamt | höchstens gruppenaffin | mindestens nicht gruppenaffin |
|---:|---:|---:|---:|
| 7 | 36 | 9 | 27 |
| 11 | 78 | 13 | 65 |
| 13 | 105 | 15 | 90 |
| 17 | 171 | 19 | 152 |
| 19 | 210 | 21 | 189 |

Die affine Teilstruktur kann nur aus Wegen, Kreisen und isolierten Punkten bestehen. Insbesondere ist eine Hypothese, nach der alle Hüllen gruppenaffin sind, weit stärker als nötig. Auch eine einzelne Sternstruktur aus drei Hüllen genügt. Die Hüllen dürfen in ihren gemeinsamen Spalten **verschiedene** Symbolkarten benutzen. Das ist der Gewinn des Relationsraums gegenüber dem bloßen Versuch, lineare Gleichungen derselben Karte zu kombinieren.

## 6. Angriff C: eine affine Hülle allein (V1) – genaue Hängestelle

[Hergeleitet] Falls L_ab gruppenaffin ist, normiere seine p verbleibenden Koordinaten so, dass H=L_ab={x∈F_p^p: Σ x_i=0}. Die doppelte Punktierung F⊂H hat p^{p−2} Wörter. Jede affine Gerade von H mit Richtung e_i−e_j schneidet F in genau einem Punkt: die p−2 übrigen Koordinaten sind fest und die MDS-Eigenschaft bestimmt genau ein F-Wort; das Wort muss in H liegen.

Für den Indikator 1_F auf H folgt per Fourierinversion wie in §4: Sein Fourierträger besteht aus der konstanten Frequenz und ausschließlich solchen λ∈(F_p^p)/⟨(1,…,1)⟩, deren p Einträge **paarweise verschieden** sind. Das folgt, weil die Summe entlang jeder Richtung e_i−e_j konstant 1 ist. Dieses Spektrum ist exakt die untere Eigenwertschicht des Cayleygraphen mit diesen Geradenrichtungen. Eine lineare F wäre durch eine einzige projektive Frequenzrichtung beschrieben. Aus der Trägerbedingung allein ist in diesem Angriff nicht hergeleitet, dass F linear sein muss oder weitere L gruppenaffin werden.

[Hergeleitet] Es gibt (p−1)! solcher Frequenzen modulo Addition der konstanten Karte, denn die p! Permutationen sind unter den p Verschiebungen frei. Die bloße Aufzählung aller zugelassenen Frequenzen hilft somit nicht: Man benötigt zusätzlich die Boolean-Bedingung 1_F²=1_F und die Verträglichkeit der zwei verlorenen Koordinaten mit sämtlichen F-Wörtern. Weder diese Fourierträger-Bedingung noch §5 liefert bisher eine zweite und dritte affine Hülle. V1 bleibt im Ein-Hüllen-Fall offen. Ich behaupte nicht, dass die Spektralbedingung unabhängig von der MDS-Eigenschaft ein neues Resultat sei.

[Übernommen] Die klassischen Eingänge in diesem Bericht sind bewusst klein:
- B. Segre, *Ovals in a finite projective plane*, Can. J. Math. 7 (1955), 414–416, [DOI](https://doi.org/10.4153/CJM-1955-045-x); Original-PDF, Satz I auf S. 414 gelesen. Nur Ovale in der desarguesschen projektiven Ebene werden verwendet; diese Ebene entsteht hier aus dem Relationsraum, nicht aus einer angenommenen Geometrie des nichtlinearen Codes.
- T. L. Alderson, A. Gács, *On the maximality of linear codes*, [Autorenfassung](https://www.unb.ca/faculty-staff/directory/_resources/pdf/sase/alderson/maximal-codes.pdf), Theorem 1 auf S. 2 gelesen. Der benötigte Primzahlfall ist in §4 zusätzlich selbst hergeleitet.
- S. Ball, *On sets of vectors of a finite vector space in which every subset of basis size is a basis*, JEMS 14 (2012), 733–748, [Verlag](https://ems.press/journals/jems/articles/4400). Abstract/Verlagsangabe gesehen: p+2 Vektoren in F_p^r mit r≤p können nicht beliebige r als Basis haben, für 2≤r≤p. Nur als alternativer Eingang bzw. für den allgemeinen Übertrag von §3 benutzt; den Beweis des Originals nicht nachgerechnet.
- Satz K, wie §1. Keine vollständige Prioritätsrecherche für das neue Relationslemma oder das Drei-Hüllen-Kriterium. Keine Aussage über Neuheit gegenüber der gesamten Literatur.

## 7. Prüfer und Gegenproben

[Nachgerechnet] Python 3, nur Standardbibliothek, kein Zufall. `run.sh` führt sämtliche Rechnungen aus und vergleicht die Ausgabe exakt mit `ref/referenz.txt`. Das Programm arbeitet nicht mit einem vermeintlichen Code C der Länge p+2, sondern mit echten Kontrollcodes und den ausdrücklich begrenzten lokalen Packungen.

| Rechnung | geprüfte Eigenschaft | Ergebnis |
|---|---|---|
| Syndrome des linearen [p+1,p−2,4] für p=5,7,11,13 | Hüllen aus der Definition über F und Loch, Hüllenschnitt; nichtnull projektive Syndrome besitzen höchstens zwei Hüllen | für alle vier p bestätigt; Häufigkeiten in Referenz |
| Eine Ovalposition ersetzen | alle möglichen neuen Punkte exakt enumeriert, jede neue Dreierdeterminante nichtnull | einzig ursprünglicher Punkt erlaubt |
| [8,5,4]_7 mit 16.807 Wörtern | sämtliche 3-Spalten-Auswertungen des Relationsraums implizit über alle 342 nichtnull Relationen geprüft; tatsächliche OA-Stärke 5 geprüft | Dimension 3, jedes Komponentenbild Rang 1; Zahl schlechter Komponenten 0/1/2 mit 126/48/168 Relationen |
| Derselbe Code mit nichtaffiner Umbenennung der Symbole | Relationsraum muss invariant bleiben | gesamte Histogramme und Ränge stimmen |
| Fünfeck-Code über F_11, 1331 Wörter (Konstruktion aus Fables P11_TRIPELZWANG_FABLE.md; OA-Stärke 3 direkt geprüft) | Relationsraum bei nichtlinearer Eingabe | Dimension 1, alle zehn nichtnull Relationen bijektiv in allen fünf Komponenten |
| Erweiterungsfunktionale an RS [5,2], [6,3] über F_5 und [7,4], [8,5] über F_7 | alle Minimalgewichtsrichtungen und linearen Funktionale exakt | (5,4), (15,0), (35,6), (70,0), jeweils Anzahl Richtungen und geeigneter Funktionale |
| Zyklischer Packungstest §2.2 | sämtliche Paarprojektionen, Restgrade und Dreiecke | Zeugen für m=2,6,8,10; im beschränkten zyklischen Modell kein m=4 |
| Gegenprobe 1 | reguläre K₄-Packung über GF(4) mit einer ausgelassenen Parallelklasse | 16 verbotene Restdreiecke, trotz korrekter Paarzahlen |
| Gegenprobe 2 | balanced, aber nicht bijektive F_3-Karte auf 9 Symbolen | Häufigkeiten (3,3,3), zeigt exakt die nicht übertragbare Primzahlstufe |

Der vollständige Lauf mit `PYTHONSAFEPATH=1 sh run.sh` endete mit Rückgabecode 0 und benötigte rund 2,1 Sekunden.

Die Auswertung in §3 ist ein theoretischer Beweis, die Kontrollen prüfen Beispiele, nicht alle Codes. In der linearen Kontrolle wird die Nullraumdimension bis zum erwarteten Rang durch Zeilenelimination begrenzt und anschließend jede der gefundenen Basisrelationen an **allen** Codewörtern verifiziert; dadurch ist die Dimension exakt, nicht nur eine numerische Rangschätzung.

## 8. Entscheidung zum nächsten Schritt

[Vermutet] Der lohnendste nächste Angriff ist die Frage, ob ein einziger affine Hülle mit dem Spektrum aus §6 weitere zwei Hüllen im selben Stern erzwingt. Dafür sollte man die Gleichungen der beiden wieder eingesetzten Koordinaten als Färbungen der Wurzelgeraden behandeln und in derselben Fourierzerlegung koppeln. Die bisherige Spektralbedingung allein reicht nicht als Eingang für Linearität.

[Vermutet] Für zusammengesetzte ungerade Alphabete ist die feldfreie Viererpackung die sinnvollere Alternative; gesucht ist eine Kompatibilitätsbedingung für die Restmatchings benachbarter U, nicht noch eine Abzählung an einem einzelnen Wort. Die drei positiven Packungszeugen verhindern, diesen lokalen Test fälschlich als Ausschluss zu verwenden.

**Urteil zum Moonshot:** ein neuer struktureller Ausschluss für die obere Kante bei beliebig großen Primzahlalphabeten, eine genaue feldfreie Kopplung und ein konkret benannter Rest. Die gesamte nichtlineare MDS-Vermutung folgt daraus nicht. Kein globaler Code ausgeschlossen, wenn keinerlei affine Hülle bekannt ist. Hier endet der Angriff nach den drei beschriebenen Wegen; die Aussagen sollten vor Weiterverwendung gegengelesen werden.
