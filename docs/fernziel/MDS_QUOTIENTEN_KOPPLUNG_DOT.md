Außerhalb der Stufen, ungeprüft, kein Status.

# Stärke 5: gemeinsame Quotienten-Spreizungen statt isolierter Matrixbögen

26.12.2026 · Dot (ChatGPT) · Repo ausschließlich gelesen. Verwendete Eingänge bytegleich mit main-Commit `11101814c6975e8b006f696797a9c21f3297b036`. Keine Lean-Formalisierung.

## Urteil

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| Der Abbruch von `z2add.c` ist **Überdeckung eines gesamten Matrixraums durch verschobene singuläre Kegel**. Kein weiterer Kandidat der betreffenden Klasse kann alle schon festgelegten Tripel erfüllen. | hergeleitet; sämtliche Tiefenhistogramme unabhängig nachgerechnet | allgemein p; Rechnung p=5, alle 20 nichtdesarguesschen Vertreter |
| **Quotientenkopplung Q:** Aus zwei normierten Familien auf derselben Ebene entsteht zu jedem gemeinsamen Ankerpaar eine weitere partielle Spreizung aus Matrixquotienten. Bei drei Familien gilt zusätzlich die multiplikative Dreiecksregel; dazu eine gemeinsame 6×6-Rangbedingung. | hergeleitet | p beliebig, im gegebenen additiven MDS-Rahmen |
| **Die Kopplung allein auf den Siebenerschichten scheitert in allen 20 Ebenen.** 6.790 lokale Familienzweige, 1.461.530 ungeordnete Paare, 112.325 nach der punktweisen Prüfung; 99.374 durch zwei erzwungene kollidierende Quotientenstrahlen und 12.951 durch einfache Ausschlussfortpflanzung verworfen. Keine Kante. | nachgerechnet, vollständiger endlicher Test für das Bezugspaar {25,0} je Klasse | Ordnung 25; die gesamte Liste der 21 Ebenenklassen wird aus Nr. 401 übernommen |
| **Lemma F (gemeinsamer Körper):** Bei drei gekoppelten normierten André-Spreizungen mit hinreichend vielen gleichzeitig unverdrehten Klassen müssen ihre drei eingebetteten Körper übereinstimmen. Daraus folgt eine neue Paritätsbedingung für die zwei Ergänzungsklassen jeder Spreizung. | hergeleitet; endliche algebraische Gegenproben p=5,7,11 | alle ungeraden p unter der in §3 formulierten Mengenbedingung |
| **Nicht-Hall-Familie:** Bei drei markierten doppelt abgeleiteten André-Spreizungen sind für p≥11 ungerade viele gemischte Ergänzungspaare unmöglich. | hergeleitet (bedingter Struktursatz über ein gekoppeltes Dreierpaket) | allgemeines p≥11; keine Aussage über eine beliebige einzelne André-Ebene |
| Ordnung 49: Siebener-Pilot lässt 4.920 Paar-Kanten; entsprechender **Neuner-Pilot lässt null**. Die erzwungenen Domänen treten im Neunerrand wieder auf. | nachgerechnet, **kein Volltest** | André mit zwei gewechselten Normklassen, vier vorgegebene Anfangszweige, je 30 Präfixe pro Tiefe |
| Ausschluss der gesamten nichtklassischen Familie für alle p; Aufhebung der Markierungs-/Typvoraussetzung | offen | nicht durch diesen Bericht gedeckt |

**Einordnung.** Das neue Ergebnis ist der gemeinsame Quotiententest, nicht ein neuer Nachweis von OV₅. Insbesondere braucht er keine Antwort auf Open problem 3 für einen isolierten Quotienten. Bei p=5 liefert er einen anderen, rein lokalen Widerspruch **vor** der achten Zuweisung: Die beiden jeweils für sich noch nicht verworfenen Familien können nicht aus demselben additiven Code stammen. Bei p>5 liefert er eine strukturelle Bedingung; ein vollständiger allgemeiner Ausschluss einer einzelnen nichtdesarguesschen Ebenenfamilie ist damit noch nicht erreicht.

## Eingänge und Bezeichnungen

Übernommen (Fundstellen im Repo):

- [STAERKE5_Z2_OPUS.md](https://github.com/Justus42/covering-arrays-theory/blob/main/docs/fernziel/STAERKE5_Z2_OPUS.md), §1.1 Normalform, §2.1 Lemma DD, §2.2 Satz Ä, §5.3 Befund 9/25, §5.4 Kosten 49; `scripts/fernziel/staerke5_z2/z2add.c`, `mkpair.py`, `z2lib.py`, `spreads49.py`, `output.txt`.
- [STAERKE5_ADDITIV_FABLE.md](https://github.com/Justus42/covering-arrays-theory/blob/main/docs/fernziel/STAERKE5_ADDITIV_FABLE.md), §1.2 Bruck-Ergänzung, §1.3 Lemma 2 (Familien), §2.2 die 21 Klassen, §3.1 Lemma D, §3.2 Satz RA. Lemma Λ ist, wie dort, die Translationen-Aussage hinter der Bruck-Ergänzung. Die Eingabe `scripts/fernziel/staerke5_additiv/c25.txt` stammt von Fable.
- [THEOREMS.md](https://github.com/Justus42/covering-arrays-theory/blob/main/docs/THEOREMS.md), Nr. 401, 403, 409; [OV5_PRIORITAET_DOT.md](https://github.com/Justus42/covering-arrays-theory/blob/main/docs/fernziel/OV5_PRIORITAET_DOT.md). Aus Nr. 401/403 stammen Klassenvollständigkeit und bisheriger Ausschluss, aus Nr. 409 die Einordnung von OV₅. Satz Ä (b) identifiziert Z₂^ext mit OV_p; Satz Ä (c) identifiziert Z₂^add mit der Konjunktion PE und OV_p. Somit ist eine bloße Umschreibung von DD für eine einzelne Ebene kein Ausweg.

Schreibe q=p², V=F_p² (Zeilenvektoren), Σ* = {σ_j: j∈J} mit |J|=q−1, σ_j∈GL₂(F_p), paarweise invertierbare Differenzen. Die beiden ursprünglichen verborgenen Klassen sind x=0 und y=0. Nach einem Basiswechsel an Z=V×V ist die sichtbare Klassenrichtung S_j der Graph y=xσ_j. Im Sinn von Lemma DD ist eine additive Familie durch Matrizen C_j bestimmt; ihre Geraden für Parameter t∈V haben y=xσ_j+tC_j.

## 1. Was im Suchbaum tatsächlich stirbt

### 1.1 Exakte geometrische Lesart der Vorwärtsprüfung (hergeleitet)

Für zwei bereits zugewiesene Klassen i,k definiere für eine noch freie Klasse j den Interpolanten

    P_ik(j) = C_i + (C_k−C_i)(σ_k−σ_i)^(-1)(σ_j−σ_i).

Das ist eine matrixwertige affine Funktion von σ_j, nicht eine kommutative Interpolation. Aus dem Schnitt der beiden Geraden folgt x(σ_k−σ_i)=−t(C_k−C_i). Die dritte Gerade geht genau dann durch den Schnitt, wenn

    t(C_j−P_ik(j)) = 0.

Für irgendein t≠0 ist das äquivalent zu det(C_j−P_ik(j))=0. Somit ist die Kandidatenmenge nach einer Teilbelegung I exakt

    D_j(I) = ⋂_{i<k in I} {M∈M₂(F_p) : det(M−P_ik(j)) ≠ 0}.       (1)

Ein noch unzugewiesenes j mit D_j=∅ schließt jede Fortsetzung aus. Geometrisch ist die verbotene Menge die Vereinigung der verschobenen singulären Determinantenkegel. Der singuläre Kegel hat p³+p²−p Punkte, hier 145 von 625. Das einzelne Tripel erklärt also nicht die Starrheit. Entscheidend ist die **gleichzeitige Überdeckung** in einer freien Klasse.

Genau das tut Opus' Programm: Für jede projektive Richtung [t] und jedes x zählt es den Wert y; bei der zweiten Inzidenz werden alle C_j entfernt, die dieselbe dritte Inzidenz erzeugen würden. Weil [t] alle p+1 Richtungen durchläuft, ist diese Punktzählung äquivalent zu (1). Nach der Wahl von C_0=C_1=0 darf wegen DD C_2 invertierbar und durch unabhängige Wahl der t-Basis gleich I gesetzt werden. Das reproduziert die Normierung von Opus. MRV wählt anschließend die kleinste noch freie Kandidatenmenge (bei Gleichheit erstes j).

**Kontrolle des klassischen Falles.** Wenn alle σ_j im gleichen eingebetteten Körper liegen und C_j=σ_j², dann ist C_j−P_ik(j)=(σ_j−σ_i)(σ_j−σ_k) stets invertierbar. Der zulässige Wert C_j bleibt für alle bereits festgelegten Paare derselbe. Bei C_j=σ_j^(-1) ergibt sich ebenso ein nichtverschwindender Körperwert. Diese Kohärenz erklärt, warum die reine Anzahl verbotener Kegel nicht genügt; in regulären Ebenen können ihre Löcher aufeinander abgestimmt sein.

### 1.2 Unabhängige Nachrechnung (gerechnet)

`search.cpp` zählt nicht die Punkte des ursprünglichen Programms. Es berechnet (1) über Tabellen der Matrixoperationen und Bitmengen der nichtsingulären Differenzen. Bei jedem Schritt werden nur die neuen Paare gegen alle freien Klassen angewendet. Abgebrochene Zuweisungen haben bereits eine leere Menge; alle weiteren Richtungen wären überflüssig. Die Reihenfolge der Updates ist gegenüber `z2add.c` verschieden, aber die vollständig erhaltenen Mengen, MRV-Knoten und Tiefenzahlen sind identisch.

Bei den 20 nichtdesarguesschen Vertretern ergibt sich zusammen:

| aktuelle Tiefe | lebende Knoten | versuchte nächste Zuweisungen | davon sofort eine freie Domäne leer |
|---:|---:|---:|---:|
|3|20|5.480|0|
|4|5.480|583.591|0|
|5|583.591|15.099.181|159.045|
|6|14.940.136|40.721.028|40.714.238|
|7|6.790|6.790|6.790|

Die 6.790 Siebenerpräfixe haben je 17 noch nicht festgelegte Klassen. Von deren insgesamt 115.430 Kandidatenmengen sind **69.287 Einermengen**, 32.325 Zweiermengen, 10.131 Dreiermengen; nur eine hat Größe 13. Jedes Präfix hat mindestens eine erzwungene achte Zuweisung. Bei den meisten sind bereits 8–13 zusätzliche Werte erzwungen. Der nächste Wert stirbt ausnahmslos an einer anderen Domäne, obwohl alle Tripel innerhalb des Siebenerpräfixes zulässig sind.

Das beantwortet Teilfrage 1 genau: Der Konflikt liegt nicht in einem festen kleinen Regulus; es sind die Paarinterpolanten der bisher gewählten Geraden, deren singuläre Kegel zusammen einen freien Klassenraum überdecken. Das ist eine lokale Bedingung an höchstens sieben oder acht zugewiesene 2×2-Matrizen plus eine freie Klasse, nicht ein Satz über die gesamte Ebene. **Warum** diese Überdeckung für jede beliebige nichtklassische Spreizung bei größerem p eintreten sollte, folgt daraus nicht. §2 benutzt jedoch die erzwungenen Werte, ohne den achten Schritt auszuführen.

## 2. Zwei und drei gekoppelte Quotienten

### 2.1 Lemma Q (hergeleitet, unabhängig von p)

Sei C ein hypothetischer F_p-linearer (q+2,q⁵,q−2)_q-MDS-Code. Fixiere drei Spalten T={a,b,c}. Die Projektion auf T ist surjektiv, Kern Z von Dimension 4. Für r∈T wähle einen linearen Schnitt der r-Koordinate im Teilcode, in dem die beiden anderen T-Koordinaten null sind. Seine Bilddimension ist 2. Die drei so gewählten Bilder sind modulo Z direkt, weil ihre Projektionen auf T disjunkte Koordinaten sind. In der Normalform von §1 hat daher jede sichtbare Koordinate j eine Gleichung für das Nullwerden:

    y = x σ_j + t_a C^a_j + t_b C^b_j + t_c C^c_j.                (2)

Hier sind x,y und alle t_r unabhängig in V. Die r-Koordinate ist t_r, bis auf den gewählten Isomorphismus; die jeweiligen Matrizen der drei Familien kommen tatsächlich aus den drei Teilcodes des Lemmas 2 von Fable.

Wähle nun zwei verschiedene sichtbare Anker i,k. Setze

    R^r_j = C^r_j − P^r_ik(j)     (j∉{i,k}).

Die R^r_j sind invertierbar, denn das ist DD für i,k,j in der einzelnen Familie. Für r≠s definiere

    Q^{rs}_j = R^r_j (R^s_j)^(-1).                               (Q)

**Behauptung.** Die Graphen (v,vQ^{rs}_j) für j∈J\{i,k}, zusammen mit den zwei Achsen, bilden eine partielle Spreizung mit Defizienz zwei. Insbesondere müssen für j≠l die Differenzen Q^{rs}_j−Q^{rs}_l invertierbar sein. Bei drei Familien gilt für jedes gemeinsame j

    Q^{ab}_j Q^{bc}_j = Q^{ac}_j.                                (H)

Hinzu kommt für drei verschiedene j,l,m außerhalb der beiden Anker die gemeinsame invertierbare 6×6-Blockmatrix

    [ R^a_j   R^a_l   R^a_m ]
    [ R^b_j   R^b_l   R^b_m ].                                  (G)
    [ R^c_j   R^c_l   R^c_m ]

**Beweis.** Setze die dritte T-Koordinate null und die sichtbaren Koordinaten i,k null. Die beiden letzteren bestimmen x,y aus den verbleibenden t_r,t_s. In der Koordinate j lautet die verbleibende Nullbedingung t_r R^r_j+t_s R^s_j=0, also t_s=−t_r Q^{rs}_j. Das Minuszeichen ist ein gemeinsamer Achsenbasiswechsel und ändert die Spreizungseigenschaft nicht. Wäre eine Differenz Q_j−Q_l singulär, gäbe es ein nichtnull t_r und zugehöriges t_s, also ein nichtnull Codewort mit fünf Nullstellen (die dritte T-Koordinate, i,k,j,l). Das widerspricht MDS. Die Achsen sind wegen der Invertierbarkeit der R ebenfalls komplementär. Es sind q−3 Graphen und zwei Achsen, also q−1 Komponenten. Die Bruck-Ergänzung ist diejenige aus Lemma 1, hier auf dem Dreierschnitt mit den beiden sichtbaren Ankern und der dritten T-Koordinate. Identität (H) folgt direkt durch Kürzen der inversen Matrizen; sie gilt vor auch nach kohärenten Basiswechseln. Lässt man alle drei t_r frei, so würden fünf Nullstellen i,k,j,l,m genau durch einen nichttrivialen Kern in (G) erzeugt. Also ist (G) invertierbar. □

**Normierung.** Für i=0,k=1 kann man die drei Schnitte getrennt durch Verschiebung in Z und linke Multiplikation der zugehörigen Matrizen verändern, sodass C^r_0=C^r_1=0 und C^r_2=I gilt. Diese Änderungen sind voneinander unabhängig und ändern den Code nicht. Dann ist R^r_j=C^r_j und Q^{rs}_2=I. Die neue notwendige Bedingung ist insbesondere det(C^r_j−C^s_j)≠0 für j≠0,1,2. Noch stärker: Alle Q^{rs}_j müssen paarweise komplementär sein. Die Gleichheit zweier normalisierter Familien auf irgendeinem j≥3 ist damit ausgeschlossen.

**Wesentliche Abgrenzung.** (Q) ist keine Bedingung an einen einzelnen Matrixbogen. Es ist die Forderung, dass zwei gleichzeitig vorhandene Matrixbögen tatsächlich einen anderen Dreierschnitt desselben Codes bilden. (H) koppelt drei dieser Schnitte mit gleicher Beschriftung. Die vollständige Rekonstruktion des Codes würde auch (G) und alle weiteren Ankerwahlen brauchen. Für den folgenden Ausschluss reicht bereits (Q) mit i=0,k=1.

### 2.2 Erzwungene Quotientenstrahlen und Restfortpflanzung (hergeleitet)

Für zwei teilweise gewählte Familien A,B nehme die Domänen aus (1), für schon belegte Stellen jeweils die Einermenge mit dem belegten Wert. Für jedes j≥2 ist jede Matrix dort invertierbar. Definiere die Menge möglicher Quotienten

    U_j = {X Y^(-1): X∈D^A_j, Y∈D^B_j}.                         (3)

Die Achsen und der festgelegte Quotient U_2={I} gehören fest zur neuen Spreizung. Notwendig ist, dass man aus allen U_j je einen Wert ziehen kann, dessen Differenzen untereinander invertierbar sind.

- **Punktweiser Test:** Für jedes j≥3 muss ein X,Y mit det(X−Y)≠0 existieren.
- **Einermengenpreis:** Sind U_j={P}, U_l={Q} und det(P−Q)=0, so sterben die beiden ganzen Präfixe als Paar. Die entsprechenden neuen Graphen schneiden sich in einem nichtnull Vektor; es sind keine zwei Spreizkomponenten.
- **Fortpflanzung:** Streiche aus U_j jedes P, für das es in irgendeinem anderen U_l kein Q mit det(P−Q)≠0 gibt. Wiederhole bis zur Ruhe oder bis eine Menge leer ist.

Die Fortpflanzung ist ein einseitig gültiger Ausschlusstest: Jede wirkliche gekoppelte Lösung überlebt jeden Schritt, weil ihr eigener Wert in U_l eine Stütze für ihren Wert in U_j bildet. Sie setzt keinerlei Unabhängigkeit der ursprünglichen Wahl voraus. In Wahrheit sind die Quotientenmengen stärker gekoppelt als diese Entspannung. Eine leere Menge genügt zum Widerspruch; nichtleere Mengen sind noch kein Zeuge. Optional wird in `couple.cpp` zusätzlich für jede projektive Zeilenrichtung t ein Matching von den freien Klassen zu ihren möglichen Werten tQ_j gesucht; auch diese notwendige Bedingung folgt aus der Spreizung. Sie war Ordnung 25 nicht mehr nötig.

## 3. Ein allgemeiner Satz über nicht-Hall'sche André-Dreierpakete

Dieser Teil ist ein **bedingtes mathematisches Teilergebnis**, nicht der Ausschluss einer isoliert gegebenen André-Ebene. Gerade die simultane Existenz der drei Quotienten ist die Voraussetzung. Hall wird hier nicht behandelt.

### 3.1 Lemma F: Gemeinsamer Körper aus drei Produkten (hergeleitet)

Betrachte drei eingebettete Kopien K₁,K₂,K₃ von F_{p²} in M₂(F_p), jeweils mit Einheitsmatrix I. Angenommen, es gibt s Tripel X_i∈K₁*, Y_i∈K₂*, Z_i∈K₃* mit X_iY_i=Z_i; innerhalb jeder der drei Folgen seien alle Matrizen verschieden. Dann gilt:

    s>2(p−1)  ⇒  K₁=K₂=K₃.                                     (F)

**Beweis.** Sind genau zwei Körper gleich, so liegt diejenige der drei Matrizen, die im anderen Körper liegt, im Schnitt beider Körper, also in F_p*I. Es gibt höchstens p−1 solche Matrizen.

Sind alle verschieden, schreibe K₁=<I,A>, K₂=<I,B>, K₃=<I,D> mit A,B,D nichtskalar. Für X=uI+vA≠0 existiert ein Y∈K₂* mit XY∈K₃* genau dann, wenn die beiden 2-dimensionalen Räume XK₂ und K₃ einen nichttrivialen Schnitt haben. Notwendig ist daher

    0 = det_4(I,D,X,XB)
      = v·[u det_4(I,D,A,B)+ v det_4(I,D,A,AB)],

wobei die vier Matrizen in M₂ als vier Vektoren aufgefasst werden. Das homogene Polynom zweiten Grades kann nicht identisch null sein: Andernfalls lägen B und AB im 3-Raum W=<I,A,D>. Weil B nicht in <I,A> liegt, ist W=<I,A,B>. Linksmultiplikation mit A erhält W (A²∈<I,A>, AB∈W), also ist W ein K₁-Vektorraum. Seine F_p-Dimension müsste gerade sein, im Widerspruch zu dim W=3. Das Polynom hat somit höchstens zwei Nullrichtungen [u:v]∈PG(1,p), und jede Richtung liefert p−1 verschiedene X. Das widerspricht s>2(p−1). □

### 3.2 Typ der André-Spreizung und markierte Löcher (hergeleitet)

Bezeichne F=F_{p²}, N:F*→F_p* die Norm. Die kanonische André-Spreizung mit r gewechselten Normklassen besteht aus den Graphen der Abbildungen

    x ↦ xλ               (nicht gewechselt)
    x ↦ x^p λ             (gewechselt),

für λ∈F*, je nach N(λ), und den beiden Achsen. Jede Normklasse umfasst p+1 Elemente. Das ist eine Spreizung: Für x≠0 haben die Werte in der Normklasse ν stets Norm N(x)ν, und innerhalb einer Normklasse ist die Auswertung bijektiv; so sind alle Werte für verschiedene λ verschieden. Die unveränderten Graphen gehören zu einer regulären Spreizung S₀. Die gewechselten Graphen bilden mit den Achsen eine Teilmenge einer zweiten regulären Spreizung S₁ (Basiswechsel durch Frobenius).

**Dass zwei Wechsel keine Hall-Ebene ergeben.** Für p≥5 und r=2 schneiden S₀ bzw. S₁ die André-Spreizung in q+1−2(p+1) bzw. 2(p+1)+2 Komponenten. Jede weitere reguläre Spreizung schneidet jede der beiden regulären Spreizungen in höchstens p+1 Komponenten: Normalisiert man drei gemeinsame Komponenten zu den Achsen und I, sind beide reguläre Spreizungen Feldspreizungen; eine weitere nichtskalare gemeinsame Matrix erzwingt denselben Körper. Haben sie mehr als p+1 gemeinsame Komponenten, muss eine solche Matrix vorkommen. Also schneidet jede weitere reguläre Spreizung die André-Spreizung in höchstens 2(p+1) Komponenten. Alle drei Obergrenzen sind für p≥5 kleiner als q−p, die kanonische Schnittgröße einer Hall-Spreizung mit ihrer regulären Ausgangsspreizung. Die maximale Schnittgröße mit regulären Spreizungen ist unter GL(4,p) invariant. Die hier behandelte Familie ist daher weder regulär noch Hall.

### 3.3 Satz A-Kopplung (hergeleitet)

Seien drei gekoppelte Quotienten aus Lemma Q gegeben (gleiche sichtbare Anker, gleiche Beschriftung j, Gleichung H). Angenommen, jeder vervollständigte Quotient ist eine André-Spreizung mit r₁,r₂,r₃ gewechselten Normklassen und die in Lemma Q sichtbaren Achsen sind jeweils die kanonischen André-Achsen. Damit sind die beiden **fehlenden** Graphen wirkliche Normtyp-Markierungen. Fordere

    p²−3 − (p+1)(r₁+r₂+r₃) > 2(p−1).                           (4)

Dann gilt nach einem kohärenten Basiswechsel ein gemeinsamer eingebetteter Körper für alle drei Quotienten. Schreibe ε_rs∈{0,1} für die Anzahl der gewechselten Graphen unter den beiden fehlenden Klassen des Quotienten modulo 2. Notwendig ist

    ε_ab + ε_bc + ε_ac = 0 mod 2.                               (5)

Insbesondere gibt es **für jedes p≥11 kein solches Dreierpaket aus drei doppelt gewechselten André-Spreizungen mit ungerade vielen gemischten fehlenden Paaren** (ein gemischtes Paar enthält einen gewechselten und einen ungewechselten Graphen). Alle drei Ebenen sind nach §3.2 nicht-Hall.

**Beweis.** Es gibt q−3 gemeinsame beschriftete Graphen. Von diesen sind in Spreizung rs höchstens r_rs(p+1) gewechselt. Also sind mindestens so viele wie links in (4) gleichzeitig ungewechselt. Wähle eine solche Referenzstelle j*. Ändere die drei t-Basen kohärent, sodass Q^{rs}_{j*}=I für alle drei Paare; explizit kann man links und rechts mit R^r_{j*}^(-1) bzw. R^s_{j*} multiplizieren. Die Produktregel H bleibt richtig. Jeder dominante reguläre Teil enthält jetzt die Achsen und I, ist also ein eingebetteter Körper K_rs. In der André-Normalform sind nach dieser Normierung die gewechselten Graphen Elemente der anderen Nebenklasse im Normalisator K_rs*⋊<Frob>; das folgt durch Konjugation der ursprünglichen Multiplikationsmatrizen und der Frobeniusabbildung. Für die gleichzeitig ungewechselten Stellen erfüllt H den Eingang von Lemma F, und (4) erzwingt denselben Körper K für alle drei Paare.

Im gemeinsamen Normalisator gibt es nun den Gruppenhomomorphismus χ:K*⋊<Frob>→F₂, der den Frobenius-Typ anzeigt. An jeder gemeinsamen Stelle gilt χ(Q_ab)+χ(Q_bc)+χ(Q_ac)=0. Die Summe über alle Stellen ist null. In der vervollständigten Spreizung sind r_rs(p+1) Graphen vom gewechselten Typ, eine gerade Zahl; die Summe über die tatsächlich sichtbaren Graphen ist folglich gerade die Parität der zwei fehlenden Graphen. Das ergibt (5). Für r₁=r₂=r₃=2 ist (4) äquivalent zu p²−8p−7>0, also für ungerade Primzahlen p≥11 erfüllt. □

Eine weitere, multiplikative Version folgt aus der Norm auf dem gemeinsamen semilinearen Normalisator: N(λ) ist auch bei Frobenius-Multiplikation ein Homomorphismus. Das Produkt über alle nichtnull Graphen einer André-Spreizung ist 1, da jede Norm ν genau p+1-mal vorkommt. Die beiden fehlenden Normprodukte müssen deshalb die gleiche Dreiecksidentität erfüllen. Diese Version liegt nahe an Fables Determinanten-Lemma DT; die neue Information in (5) ist der semilineare Typ selbst, nicht nur die Determinante.

**Grenze des Satzes.** Die MDS-Eigenschaft erzwingt (Q) und (H), aber ich kann noch nicht herleiten, dass alle drei vervollständigten Spreizungen André-Typ mit passenden Achsen sind, oder dass die zwei fehlenden Graphen in mindestens ungerade vielen der drei Spreizungen gemischt sind. Für eine beliebige einzelne doppelt gewechselte André-Ebene (auch für eine mit gemischtem Paar im ursprünglichen Schnitt) ist das daher **kein** vollständiger Ausschluss. Das ist die fehlende strukturelle Brücke. Für p=5,7 mit drei Doppelwechseln ist (4) ebenfalls nicht erfüllt. Wenn die Körper in den gewählten Achsenbasen bereits übereinstimmen, ist (5) natürlich schon ohne (4) nötig.

## 4. Vollständiger Siebenertest bei 25 und begrenzte Rechnung bei 49

### 4.1 Ordnung 25 (gerechnet)

Die Klassenkennungen entsprechen Fables `c25.txt`. Bei allen 20 verwende ich genau das Bezugspaar {25,0}, die Opus-Normierung und sämtliche bis Tiefe 7 erhaltenen Präfixe. Ich brauche weder eine achte Zuweisung noch eine vollständig existierende einzelne Familie, um das Paarargument anzuwenden. In der Rechnung werden dennoch auch die einzelnen achten Versuche gezählt, um den ursprünglichen Befund exakt abzugleichen. Die Regulus-/Hall-Sondertheorie wird nicht wiederholt; Klasse 7 erscheint nur in der verlangten Gesamtprobe.

In der folgenden Tabelle bedeutet P4 die punktweise Prüfung aus §2.2 (nicht der vollständige Vier-Spalten-Test für alle Ankerpaare). Danach prüft der Rechner ausschließlich (3) mit Ankern 0,1. Die Spalten „Einermenge“ und „Fortpflanzung“ sind disjunkte Ausschlussgründe; jede Zeile endet ohne Kante.

| Klasse | Siebenerpräfixe | P4 | Einermenge | Fortpflanzung |
|---:|---:|---:|---:|---:|
|0|274|1414|1412|2|
|1|293|1428|1423|5|
|2|271|1183|1180|3|
|3|318|1911|1878|33|
|7|1102|80869|68209|12660|
|8|318|1946|1912|34|
|11|327|2321|2273|48|
|16|274|1273|1269|4|
|17|291|1486|1483|3|
|41|368|3312|3249|63|
|213|320|1814|1803|11|
|214|303|1563|1553|10|
|5362|293|1318|1317|1|
|7680|260|1001|999|2|
|7686|295|1569|1561|8|
|7688|310|1673|1667|6|
|7690|299|1580|1570|10|
|8495|327|2222|2181|41|
|8812|275|1200|1198|2|
|8814|272|1242|1237|5|
| **Summe** | **6.790** | **112.325** | **99.374** | **12.951** |

Unter den 20 Klassen gibt es überhaupt keine Paare der Tiefe-7-Domänen, die den neuen Spreizungstest bestehen. Identische Präfixe brauchen nicht gesondert miteinander kombiniert zu werden: Sie haben mindestens eine gemeinsame belegte Stelle j≥3, was P4 unmittelbar verletzt. Jede wirkliche normalisierte Familie würde einen dieser Präfixe erzeugen; jede zweite wirkliche Familie einen anderen. Somit ist der Ausschluss widerspruchsfrei vollständig für die gewählten 20 markierten Vertreter. **Andere Paare derselben Ebene** wurden hier nicht erneut gerechnet. Ihr Ausschluss ist bereits der übernommene, stärkere Befund Nr. 401 mit 237 Paarbahnen insgesamt. Diese neue Rechnung ist nicht als unabhängige Wiederholung jener Gesamtabdeckung auszugeben.

**Zwei explizite lokale Zertifikate (Klasse 0)** aus `trace.py`, Positionen und Präfixe nullbasiert in der protokollierten Reihenfolge:

1. Präfixpaar Nr. 0 und 49. Zwingende Quotienten an den Positionen 4 und 20 sind die Matrizen ((4,0),(3,4)) und ((4,1),(3,3)). Ihre Differenz hat Determinante null. Die zwei neuen Graphstrahlen können daher nicht nebeneinander liegen.
2. Präfixpaar Nr. 84 und 227 (nach P4, keine anfängliche Einermengenkollision). U_3 hat zwei Werte. Der Stütztest gegen U_4 reduziert diese auf einen, der Stütztest gegen U_8 reduziert auf null. Mehr als diese beiden Fortpflanzungsschritte werden nicht gebraucht. Die komplette Anfangsgrößenliste ist `trace.py` / Referenzausgabe.

Das ist die gesuchte strukturelle Interpretation des frühen Abbruchs: Die Kegelüberdeckung produziert schon sieben Zuweisungen tief immense Zwangsdichte. Zwei unabhängige Familien dürfen diese vielen erzwungenen Quotientenrichtungen nicht beliebig kombinieren. Die eigentliche Kopplung erzwingt ein **weiteres Spreizungsproblem**, und dieses scheitert fast immer an zwei bereits erzwungenen Teilräumen. Bei den 19 Nicht-Hall-Klassen sind es 31.165 von 31.456 P4-Paaren (>99 %); die 291 übrigen fallen durch die Fortpflanzung. Keine statistische Unabhängigkeitsannahme steckt im Ausschluss.

**Kontrollen.**
- Alle 20 Einzel-Tiefenhistogramme stimmen mit Opus' unabhängigem Punktzähler aus `output.txt` überein. Für 40 Präfixe (erstes und letztes je Klasse) berechnet `controls.py` sämtliche freien Domänen unabhängig durch direkte Inzidenzen über alle x und [t] nach.
- Die klassische Klasse 83 besitzt im Volltest genau zwei normalisierte Lösungen. Die zwei bekannten Körperfamilien σ² und σ⁻¹ bestehen unabhängig den echten Vier-Spalten-Blockrangtest über alle 10.626 Vierermengen der 24 sichtbaren Klassen, und auch den Quotiententest. Die Kopplung ist also nicht leer und nicht bloß ein versteckter Einzelbogen-Ausschluss. Dies ergibt gerade den richtigen Kontrast: Zwei Familien können koexistieren, aber nicht die für Stärke 5 geforderten drei.
- Eine absichtlich gleichgesetzte vierte Matrix zerstört den Rangtest und wird vom Quotiententest verworfen. Dieselben positiven/negativen Kontrollen für p=7 (dort alle Vierermengen mit dem festen Ankerpaar).
- `alignment.py` prüft die algebraische Kernaussage von Lemma F über sämtliche eingebetteten quadratischen Körper für p=5,7,11 (10,21,55 Körper). Für je drei verschiedene Körper sind höchstens zwei projektive X-Richtungen möglich. Außerdem prüft es am konstruierten Zwei-Normklassen-Wechsel paarweise Komplementarität und die Typformel an diesen drei Primzahlen. Die markierte Dreierkonfiguration mit je einem Loch beider Typen scheitert an (5), wenn die drei Körper bereits kohärent sind; p=11 erlaubt zusätzlich den theoretischen Ausrichtungsschluss.

### 4.2 Nicht-Hall-Ebene bei Ordnung 49 (gerechnet, begrenzt)

Mit `spreads49.py andre_1_2` (zwei gewechselte Normklassen, keine Hall-Ebene) normiere ich die gemeinsamen Achsen. Vier ausdrücklich vorgegebene Werte der vierten Matrix, in Basis-7-Codierung 57, 114, 168, 224, werden aus ihrer tatsächlichen Domäne gewählt, paarweise mit invertierbaren Differenzen. Je Wert speichere ich die ersten 30 Präfixe der Tiefe 7; dies ist absichtlich **kein vollständiger Suchlauf**. Er beginnt je in einem anderen vierten Zweig, damit die Paarprüfung nicht schon trivial an der gleichen vierten Matrix scheitert.

Von 120 Präfixen bzw. 7.140 Paaren bestehen 5.220 den punktweisen P4-Test. 300 fallen an zwei festen Quotientenstrahlen; **4.920 bestehen** die Entspannung der Quotientenkopplung einschließlich Stütztest und Matchings aller Zeilenrichtungen. Der zugehörige Paargraph enthält 79.200 Dreiecke (nur Paarverträglichkeit, nicht (H) oder (G)). Das ist kein echter Matrixbogen und kein Code. Es zeigt vielmehr sehr deutlich, dass die Siebenertiefe bei Ordnung 49 kein Ersatz für die Suche ist: Die Zwangsdichte bei Ordnung 25 entsteht in dieser frühen Tiefe bei größerem p noch nicht. **Zusatzprobe Tiefe 9.** Aus denselben vier Anfangszweigen werden unabhängig die ersten je 30 Präfixe der Tiefe 9 erzeugt (nicht notwendig Fortsetzungen der zuerst gespeicherten Siebener). Die 120 Präfixe ergeben diesmal 1.035 P4-Paare, 986 fallen durch Einermengenkollisionen und die übrigen 49 durch Stützfortpflanzung. Keine Kante. Während im Siebener-Pilot sämtliche 4.920 unbesetzten Domänen zwischen 20 und 76 Werte umfassen und keine Einermenge vorkommt, haben im Neuner-Pilot 1.572 der 4.680 unbesetzten Domänen Größe 1; alle Domänen liegen zwischen 1 und 9. Jedes Neunerpräfix hat 6–20 weitere erzwungene Werte. Genau derselbe Mechanismus wie bei p=5 wird damit in diesem Fenster bei p=7 sichtbar.

Das motiviert, für den ersten gekoppelten Suchschnitt eher die Zwangsdichte oder vorläufig Tiefe p+2 statt einer festen Tiefe 7 zu wählen. **Die allgemeine Gültigkeit dieser Tiefenwahl ist nicht geprüft.** Die ausgewählten 120 Neunerpräfixe sind keine vollständige Liste, also kein Ausschluss der Ebene der Ordnung 49. Der Volltest bleibt offen. Der allgemeine Satz §3 ist trotzdem anwendbar, sofern seine expliziten Strukturbedingungen erfüllt werden.

## 5. Reproduktion und Abgrenzung

Beiliegendes ZIP: `search.cpp` (unabhängiger DD-Matrixsucher), `couple.cpp` (gemeinsame Quotientendomänen), `summary.py`, `controls.py`, `trace.py`, `alignment.py`, `choose49.py`, `deep49.cpp` (derselbe Sucher mit Aufzeichnung an Tiefe 9), POSIX-`run.sh` / `run_core.sh` / `run_deep_core.sh`, Referenzausgaben. Als fremde Eingaben sind gekennzeichnet mitgeliefert: Fables `c25.txt` und Opus' `mkpair.py`, `z2lib.py`, `spreads49.py`, `opus-output.txt` (Vergleichsdaten, nicht als neues Programm ausgegeben). Die Datei `SOURCE_SHA256.txt` identifiziert die gelesenen Originale.

Der Lauf ist vollständig deterministisch, keine Zufallsauswahl kein SAT-Timeout. Nur die in §4.2 ausdrücklich beschränkten Piloten stoppen nach 30 Präfixen je Anfangswert und Tiefe. Die Ordnung-25-Prüfung kennt kein Limit. Die Daten der 21 Ebenevertreter sind übernommen; ihre vollständige Klassifikation wird nicht neu aufgezählt. Alle Programme laufen lokal, keine Netzverbindung beim Reproduzieren nötig.

```sh
PYTHONSAFEPATH=1 sh run.sh
```

Der Prüfer zählt zunächst alle Einzelpräfixe, vergleicht die Tiefenhistogramme mit Opus' Referenz und prüft dann sämtliche Paare auf der Siebenerliste. Die beiden Paarstufen verwenden vollständige Mengen (3), keine heuristischen Filter. `run.sh` vergleicht das Gesamtergebnis byteweise mit der eigenen beigelegten Referenz. Beide Referenzvergleiche mit gesetztem PYTHONSAFEPATH sind nachgelaufen, Rückgabecode 0. Basislauf 176,3 s, Neuner-Zusatz 6,3 s, insgesamt rund 3:03 min auf einem Kern (die beiden Module getrennt gemessen). Keine Repo-Änderung, kein Palomar-Eintrag, keine Lean-Prüfung. Literaturpriorität der neuen Kopplungslemmas nicht untersucht.

## Was sich ergibt

1. **Nächster konkreter p49-Hebel:** nicht die isolierte Bogensuche weiter vertiefen, sondern die aus zwei Familien entstehenden Quotientendomänen schon ab mittlerer Tiefe in der Klassifikation der Spreizungen (1347 Klassen nach Mathon–Royle) einschränken und die gemeinsame dritte Familie mit (H), (G) einbauen. Der Neuner-Pilot legt einen späteren Kopplungsschnitt nahe; für eine vollständige Rechnung wäre zuerst die enorme Zahl der möglichen Präfixe symmetrisch zu reduzieren oder die Kopplung früher zu propagieren.
2. Lemma F liefert einen vom kleinen p unabhängigen Weg, die gemeinsame Körperstruktur tatsächlich aus einer Kopplung zu erzwingen. Falls die Typen und die zwei fehlenden Graphen eines hypothetischen Codes systematisch bestimmt werden können, wäre die Frobenius-Parität ein zusätzlicher Widerspruch, der nicht aus dem skalaren Tangentenlemma folgt.
3. Der wesentlich größere Satz wäre: Ein nichtregulärer gemeinsamer Schnitt erzwingt im Netz der benachbarten Quotienten ein derartiges unzulässiges markiertes Paket (oder eine reguläre Nachbarspreizung, über die der vorhandene Steinke/RA-Weg greift). Das ist vermutet, nicht aus diesem Bericht ableitbar. Kein Anspruch auf OV₇ oder die allgemeine additive MDS-Vermutung.
