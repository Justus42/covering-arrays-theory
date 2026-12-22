# Zwei vollständige Laguerre-Schichten

## Teil 1 · Ergebnis und Urteil

**Die allgemeine Paarfrage bleibt offen, insbesondere bei $q=11$.**
Der Test mit gleichzeitigen Treffern liefert für ungerades $q$ eine
exakte Zahl. Treffen sich zwei Kreise der ersten Schicht in $P,Q$, so
gibt es **genau einen** Kreis der zweiten Schicht durch $P$, der beide
je genau zweimal trifft. Treffen sie sich nur in $P$, gibt es keinen.
Die Zweiertreffer definieren selbst eine affine Ebene (§2, B). Für ungerades $q\ge5$
muss **auch diese Ebene nichtdesarguessch** sein. Das folgt durch
Übertragung auf die ursprüngliche Ableitung mittels Fourierinversion
und anschließender Segre-Zählung (§3a, B).

**Für die letzte Schicht gibt es ein Kriterium ohne Suche** (§1, B).
Bei $q-1$ kompatiblen Schichten genügt es, an jedem Punktpaar die
Komposition von Bijektionen zu prüfen. Bestehen alle Prüfungen, so ist
die letzte Schicht eindeutig und explizit rekonstruierbar. Der Satz gilt
für beide Paritäten. Bei ungeradem $q$ gelten zusätzlich eine
Dreiecksregel schon für Teilsysteme und eine Summenformel für alle
$q$ Schichten (§3). Sämtliche lokalen Matrixregeln **an einem festen
Punkt** haben für jede ungerade Primzahlpotenz ein Modell. Ein SDP allein
mit diesen Daten kann daher keinen Ausschluss liefern (§4, B).

**Stand nach Ordnung.** Hier geht es um $q\ge3$. Bei $q=3$ liefern die
drei Summenklassen in $\mathbb F_3^4$ alle Schichten (B). Für
$4,5,7,8$ scheitert bereits ein Außenwort nach
[Zwei Erzeuger, Tabelle 1](T4_ZWEI_ERZEUGER_ASTRA.md) und
[SAT-Kontrollen](T4_SAT_OPUS.md). Für $9$ schließen
Steinkes Klassifikation und Dürs Radius 6 schon ein Außenwort aus,
siehe [Nr. 317](LITERATURWACHE_317_DOT.md). Für ungerades $q\ge5$
schließt das bekannte [Bogenverbot von Bisi–Rinaldi](T4_MOONSHOT_ASTRA.md#3-literatur-und-grenze-des-befunds-literaturbeleg) eine miquelsche
Schicht aus. Dies sind übernommene Ergebnisse. Für gerade Ordnungen
gibt §5 eine notwendige Kopplung der beiden Klasseneinteilungen.
Für **alle** $q$ Schichten bei geradem $q>2$ ist $36\mid q$
schon aus der Literatur notwendig. Keine der hier hergeleiteten
Bedingungen entscheidet die allgemeine Existenz bei größeren Ordnungen.

**Konvention.** B bedeutet Handbeweis, B-r Rechnung mit einem Programm,
C Einschätzung. Literatur und Repo-Eingänge sind gesondert bezeichnet.
Die Priorität der hier bewiesenen Aussagen ist ungeprüft.

### 1. Die letzte Schicht aus Punktpaaren (B)

Auf $q+1$ Erzeugern mit je $q$ Punkten sei $L_i$ eine Menge von
$q^3$ Transversalen (Kreisen), die jedes Tripel auf verschiedenen
Erzeugern genau einmal überdeckt. Für verschiedene Schichten sei
$M_{CD}=|C\cap D|\le3$. Eine Familie von $q$ solchen Schichten ist
äquivalent zum gesuchten OA der Stärke 4. Man fügt die Schichtnummer
als Spalte hinzu. Vier gleiche Stellen sind ausgeschlossen und die
Wortzahl ist $q^4$.

Fixiere $P,Q$ auf verschiedenen Erzeugern. Pro Schicht bleiben $q$
Kreise, die in jeder der $q-1$ freien Spalten alle Symbole durchlaufen.
Für $C\in L_i$ durch $P,Q$ gibt es genau einen Partner
$\mu_{ij}(C)\in L_j$ mit Schnitt **genau** $P,Q$. Denn jede freie
Stelle von $C$ benennt einen anderen der $q$ Kreise in $L_j$ durch
das Paar. Die Symmetrie gibt die Umkehrabbildung $\mu_{ji}$.

**Satz 1.** Eine Familie aus $q-1$ kompatiblen Schichten lässt sich
genau dann auf $q$ ergänzen, wenn für jedes $P,Q$ und alle
verschiedenen vorhandenen $i,j,k$ gilt

$$
\mu_{jk}\circ\mu_{ij}=\mu_{ik}. \tag{1}
$$

Die Ergänzung ist eindeutig. Insbesondere ergänzt sich bei $q=3$
jedes kompatible Paar.

*Notwendigkeit.* Bei $q$ Schichten bilden die Wörter durch $P,Q$
einschließlich der Schichtspalte ein OA der Stärke 2 mit $q$ Spalten.
Die Relation „gleich oder ohne gemeinsamen Eintrag“ ist die fehlende
Parallelklasse ([Fable, Satz 1](T4_STRUKTUR_FABLE.md), Netz der Defizienz 1).
Ihre Klassen realisieren (1). Das gilt nach Einschränkung auf jede
Teilfamilie.

*Hinreichende Richtung, zunächst bei festem Paar.* Durch (1) zerfallen
die $q(q-1)$ Wörter in $q$ Gruppen zu je $q-1$ Wörtern, je eines
pro Schicht. Innerhalb einer Gruppe gibt es keinen gemeinsamen Eintrag
in den freien Spalten oder der Schichtspalte. Zwischen verschiedenen
Gruppen gibt es genau einen, bei gleicher Schicht die Schichtnummer.

Ein Block sei die Menge der Wörter mit einem bestimmten Wert in einer
freien Spalte. Er hat $q-1$ Elemente, verteilt auf verschiedene Gruppen.
In jeder anderen freien Spalte fehlt dem Block genau ein Wert. Die
fehlenden Werte bilden zwischen zwei Spalten eine Bijektion, weil auch
in umgekehrter Richtung genau ein Wert fehlt.

Seien $A,B$ zwei solche Blöcke verschiedener Spalten zu einem
fehlenden Wertepaar, also disjunkt. **Sie lassen dieselbe Gruppe aus.**
Dazu genügt die folgende Zählung. Unter den $(q-1)^2$ geordneten
Paaren aus $A\times B$ liegen höchstens $q-1$ in derselben Gruppe.
Alle übrigen treffen sich genau einmal in einer der $q-2$ übrigen
Spalten einschließlich der Schichtspalte, mit höchstens $q-1$
Treffern je Spalte. Wegen

$$
(q-1)^2=(q-1)+(q-2)(q-1)
$$

herrscht überall Gleichheit. Damit stimmen auch die Wertemengen von
$A,B$ in jeder weiteren freien Spalte überein. Anders gesagt, wenn
$x,y$ und $x,z$ fehlende Paare sind, fehlt auch $y,z$.
Für zwei freie Spalten ist diese Implikation leer.

*Von Paaren zu Wörtern.* Nenne ein Viertupel auf vier Erzeugern frei,
wenn es bisher nirgends vorkommt. Jedes Tripel $U$ hat auf jedem
weiteren Erzeuger genau eine freie Ergänzung, da die bisherigen
$q-1$ Kreise durch $U$ dort verschiedene Werte haben. Fasse alle
diese Ergänzungen zu einem Wort $w(U)$ zusammen.

Sind $P,Q,X,Y$ und $P,Q,X,Z$ frei, so ist nach der Blockzählung
auch $P,Q,Y,Z$ frei. Durch Wahl der anderen beiden Anker aus dem
gemeinsamen Tripel sind damit **alle** Viertupel der fünf Punkte frei.
Ersetzt man in $U$ einen Punkt durch eine seiner Ergänzungen, so
liefert das neue Tripel daher dasselbe Wort, auch an jeder weiteren
Stelle. Auf den Dreiermengen von Stellen kommt man durch solche
Einzelwechsel überallhin. Folglich erzeugt jedes Tripel von $w(U)$
wieder $w(U)$, und jedes seiner Viertupel ist frei. Für $q=3$
genügt dafür bereits das einzige Viertupel. Die verschiedenen Wörter
bilden also eine Schicht, überdecken jedes Tripel genau einmal und sind
mit allen alten Schichten kompatibel. Jeder Eintrag war erzwungen. $\square$

**Grenze des Arguments (B, Kontrolle B-r).** Schon für $q=4$ kann ein
isolierter Ausschnitt bei $P,Q$ alle paarweisen Bedingungen erfüllen
und (1) verletzen. Die Zeilen je Schicht in den drei freien Spalten sind

$$
A=(000,111,222,333),\quad B=(012,103,231,320),\quad
C=(021,130,213,302).
$$

Jede Spalte ist eine Permutation, kreuzweise gibt es höchstens einen
Treffer. Aber $000\mapsto231\mapsto302$, während der direkte Partner
von $000$ in $C$ das Wort $213$ ist. Das Beispiel betrifft nur
diese zwölf Zeilen. Ob bei vollständigen $q-1$ Schichten (1) bereits
automatisch gilt, bleibt offen.

### 2. Gleichzeitige Treffer in einer zweiten Schicht (B, $q$ ungerade)

Fixiere jetzt **nur $P$**. In jeder Schicht $i$ gibt es $q^2$
Kreise durch $P$. Bündel sind die Klassen gleicher oder außerhalb
von $P$ disjunkter Kreise. Wie in §1 sind es $q$ Klassen der Größe
$q$. Als weiteren Index $\infty$ nehmen wir die $q^2$ Punkte
auf den übrigen Erzeugern, gruppiert nach Erzeuger. Schreibe $G_i$
für die Matrix der Gruppengleichheit einschließlich Diagonale, $J$
für die Einsmatrix und $N_i$ für die Inzidenz der Kreise durch $P$
mit den übrigen Punkten. Abzählen gibt

$$
N_iN_i^t=qI+J-G_i,\qquad N_i^tN_i=qI+J-G_\infty,\qquad
G_iN_i=N_iG_\infty=J. \tag{2}
$$

Zwischen verschiedenen Schichten setzen wir

$$
H_{ij}=N_iN_j^t=M|_{P,P}-J,\qquad
X_{ij}=[H_{ij}=1],\qquad X_{i\infty}=N_i,\quad X_{\infty i}=N_i^t.
$$

Die Klammer ist ein eintragsweiser Indikator. $H$ zählt 0, 1 oder 2
weitere Treffer. Pro Zeile beträgt die Summe der Treffer $q^2$, die
Summe ihrer Zweierkombinationen $\binom q2$, da jedes Paar auf zwei
Erzeugern einen Kreis durch $P$ festlegt. Also gibt es genau $q$
Einsen. In jedem gegnerischen Bündel ist die Treffergesamtsumme $q$
ungerade, also liegt darin genau eine Eins. Dasselbe gilt spaltenweise.

**Satz 2.** Für alle verschiedenen Indizes, einschließlich $\infty$, gilt

$$
X_{ij}G_j=G_iX_{ij}=J,\qquad
X_{ij}X_{ji}=qI+J-G_i. \tag{3}
$$

*Beweis.* Für endliche Indizes ist $X_{ij}\equiv N_iN_j^t\bmod2$.
Also

$$
X_{ij}X_{ji}\equiv N_i(qI+J-G_\infty)N_i^t
\equiv N_iN_i^t\pmod2,
$$

denn die beiden konstanten Beiträge sind $q^2J$ und $qJ$.
Kreise im selben Bündel haben keinen gemeinsamen Nachbarn, da jede
Spalte genau eine Eins pro Bündel hat. Für jedes andere Bündel sind
alle gemeinsamen Nachbarzahlen ungerade. Nach Abzug der Diagonale
$q$ bleiben je Zeile $q^2-q$ auf genau so viele positive Einträge
zu verteilen. Das beweist (3). $\square$

**Lesart.** Auf den Kreisen von $i$ durch $P$ bilden die Bündel
und die Spaltenträger von $X_{ij}$ die Geraden einer affinen Ebene.
Jedes Punktepaar liegt auf genau einer Geraden. Die $q$ weiteren
Parallelklassen sind die Bündel von $j$. Für zwei Kreise mit Schnitt
$P,Q$ könnte der gemeinsame Nachbar durch $P$ nur dann auch $Q$
enthalten, wenn beide Kreise denselben Partner bei $P,Q$ hätten.
Das schließt die Bijektivität von $\mu_{ij}$ aus.
Die beiden Nachbarn sind also verschieden. Über gemeinsame Nachbarn,
die weder $P$ noch $Q$ enthalten, macht (3) keine Aussage.

**Vergleich mit den Momenten.** Für zwei verschiedene Kreise von $i$
durch $P$ seien $u,v$ ihre weiteren Treffer mit einem variablen
Kreis von $j$ durch $P$, $h$ ihr gegenseitiger weiterer Schnitt.
Die Randverteilungen sind $(q(q-1)/2,q,q(q-1)/2)$, und
$\sum uv=q(q-1)+qh$ folgt aus (2). Bei $q=5,h=1$ hätte auch

$$
\begin{pmatrix}5&0&5\\0&5&0\\5&0&5\end{pmatrix}
$$

diese Ränder und dieses gemischte Moment. Der mittlere Eintrag ist
jedoch nach (3) zwingend 1. Das zeigt den Gewinn gegenüber diesen
Momenten, ohne Realisierbarkeit der Beispieltabelle zu behaupten.

### 3. Wechsel des Punktmodells und Summe über alle Schichten (B, $q$ ungerade)

**Satz 3.** Für je drei verschiedene Indizes, auch mit $\infty$, gilt

$$
Z=X_{ij}X_{jk}\in\{0,1,2\}^{q^2\times q^2},\qquad [Z=1]=X_{ik}. \tag{4}
$$

*Beweis.* Modulo 2 ist $Z\equiv X_{ik}$. Für drei endliche Indizes
ist die Rechnung dieselbe wie in (3) mit $N_k^t$ rechts. Für
$j=\infty$ ist es die Definition, für $k=\infty$ benutzt man
$N_i(qI+J-G_\infty)=qN_i+(q-1)J$, und Transposition erledigt den Rest.
Jede Zeile hat Summe $q^2$, genau $q$ ungerade Einträge und
Quadratsumme $2q^2-q$ nach der Diagonale von
$X_{ij}(qI+J-G_j)X_{ji}$. Also verschwindet zeilenweise

$$
\sum_z \bigl(z^2-2z+(z\bmod 2)\bigr).
$$

Jeder Summand ist nichtnegativ und verschwindet genau für $0,1,2$.
Damit folgt (4). $\square$

Man kann nun **jeden Index $j$ als Punktmenge** verwenden. Seine
Gruppen sind die $q$ Erzeuger, die Zeilen von $X_{ij}$ für festes
$i\ne j$ sind Transversalen. Nach (3) treffen sich zwei davon
höchstens einmal, nach (4) zwei aus verschiedenen Familien höchstens
zweimal. Hängt man den Familienindex als Symbol einer weiteren Spalte
an, entsteht bei $q$ Schichten eine Laguerre-Ebene, denn es sind
$q^3$ Wörter mit paarweise höchstens zwei Treffern.

Für drei endliche Indizes gibt es bei $C\in L_i,D\in L_k$ mit
$C\cap D=\{P,Q\}$ genau **einen** Kreis $E\in L_j$ durch $P$
mit $|E\cap C|=|E\cap D|=2$. Die Zusatzforderung (1) besagt hier
genau, dass $E$ auch $Q$ enthält. Damit lässt sich der Unterschied
zwischen dem Dreieckstest und der Ergänzbarkeit an einem Kreis ablesen.

**Satz 4.** Bei $q$ Schichten gilt für $i\ne k$

$$
\sum_{j\ne i,k} X_{ij}X_{jk}=(q-1)J. \tag{5}
$$

Die Summe läuft im System der $q+1$ Indizes. Auf einer Null von
$X_{ik}$ müssen also genau $(q-1)/2$ der Beiträge 2 sein.

*Beweis.* Wähle als Punktmenge einen Index $b\ne i,k$ und bilde wie
oben die Laguerre-Ebene. Darin sei $T$ die Relation „gleich oder
genau ein gemeinsamer Punkt“. Ihre Diagonalblöcke sind $G_a$, ihre
anderen Blöcke nach (4) die $X_{ac}$, jeweils ohne Index $b$.

Zwei verschiedene Kreise $C,D$ mit $h$ gemeinsamen Punkten haben
$q+1-h$ gemeinsame $T$-Nachbarn. Dazu betrachte an jedem Punkt
$Y$ von $C$ das Bündel von $C$ durch $Y$. Liegt $Y$ nicht
auf $D$, so ist genau ein Bündelmitglied zu $D$ tangential.
Das folgt aus der ungeraden Bündelzählung vor (3), angewandt mit dem
Erzeuger von $Y$ als Schichtspalte der eben gebildeten Laguerre-Ebene.
Bei $h=0,2$ ist dieses Mitglied stets von $C$ verschieden. Ein
gemeinsamer Punkt trägt bei $h=2$ nichts bei, weil $D$ dort in
einem anderen Bündel liegt. Bei $h=1$ liefert das gemeinsame Bündel
alle $q$ Nachbarn, denn an jeder anderen Stelle ist der einzige
Treffer $C$ selbst. Damit ist die Zählung vollständig.

Für die Blöcke $i,k$ ist $h=(X_{ib}X_{bk})_{CD}$. Aus dem Block
von $T^2$ fallen $G_iX_{ik}+X_{ik}G_k=2J$ heraus, und der fehlende
Summand über $b$ addiert genau $h$ zurück. Das ergibt (5). $\square$

### 3a. Auch die Ebene der Zweiertreffer muss nichtdesarguessch sein (B)

**Folgerung für zwei Schichten.** Sei $q\ge5$ ungerade. Schon wenn
für **ein** $P$ die in §2 aus $X_{ij}$ gebildete affine Ebene
desarguessch ist, gibt es kein kompatibles Schichtenpaar. Es wird keine
Linearität der beiden Ausgangsschichten vorausgesetzt.

*Übergang zwischen zwei Ebenen.* In der Ebene auf den Kreisen von
$i$ seien die $i$-Bündel die Senkrechten. Ihre anderen Geraden
sind die Spalten von $X_{ij}$. Betrachte auf derselben Punktmenge
die $q^2$ Spalten von $N_i$ als Punktmengen. Jede trifft jede
Senkrechte einmal und jede andere Gerade höchstens zweimal, Letzteres
nach (4) für $X_{ji}X_{i\infty}$. Je zwei Punkte auf verschiedenen
Senkrechten liegen nach (2) auf genau einer dieser Punktmengen.

Ist die erste Ebene desarguessch, so wähle affine Koordinaten über
$\mathbb F_q$. Jede der Punktmengen bildet mit dem senkrechten
Fernpunkt ein Oval mit der Ferngeraden als Tangente. Nach Segres
Ovalsatz ist es ein Kegelschnitt. Seine affine Gleichung hat daher die
Form $y=ax^2+bx+c$ mit $a\ne0$. Tatsächlich verschwinden in der
homogenen Gleichung wegen des Punkts $(0:1:0)$ und seiner Tangente
$Z=0$ die Terme $Y^2,XY$, und der Koeffizient von $YZ$ ist
ungleich null.

**Alle $q^2$ Polynome haben dasselbe $a$.** Sei $f$ der Indikator
ihrer Koeffiziententripel in $\mathbb F_q^3$. Für $x\ne y$ ist
die Auswertung an $x,y$ auf dieser Menge bijektiv. Damit verschwindet
die Fouriertransformierte von $f$ bei jedem von null verschiedenen
Vektor im Spann von $v_x=(x^2,x,1)$ und $v_y=(y^2,y,1)$.
Denn für einen festen nichttrivialen additiven Charakter $\psi$
ist die entsprechende Summe genau
$\sum_{s,t\in\mathbb F_q}\psi(\alpha s+\beta t)=0$, sofern
$(\alpha,\beta)\ne(0,0)$.

Projektiv ergänzen sich die $v_x$ mit $v_\infty=(1,0,0)$ zu
einem Kegelschnitt. Durch einen Punkt außerhalb gehen mindestens
$(q-1)/2$ Sekanten, weil höchstens zwei Tangenten durch ihn gehen
(die Berührpunkte liegen auf seiner Polaren). Höchstens eine Sekante
geht durch $v_\infty$. Für $q\ge5$ bleibt mindestens eine mit
beiden Endpunkten endlich. Die $v_x$ selbst sind ebenfalls erfasst.
Der Fourierträger liegt somit auf der Achse von $v_\infty$.
Fourierinversion zeigt, dass $f$ nur von $a$ abhängt. Wegen der
Größe $q^2$ kommt genau ein Wert vor.

Die Abbildung $(x,y)\mapsto(x,y-ax^2)$ macht nun die Spalten von
$N_i$ zu allen nichtsenkrechten Geraden. Also ist auch die Ebene
aus $N_i$ mit den Bündeln desarguessch. Die Ableitung auf den
ursprünglichen Punkten ist dazu die duale Netzbeschreibung. Konkret
werden die Geraden $y=mx+b$ zu Punkten $(m,b)$, die Richtungen
zu Senkrechten und die Geradenbüschel zu Geraden $b=y-xm$.
Die Gruppierung der Spalten von $N_i$ nach Erzeugern ist genau
die Parallelität nach (2).

*Abschluss mit der Segre-Zählung* aus [Fable, Satz A](R4_MDS_MOONSHOT_FABLE.md),
hier mit nur zwei Schichten. In dieser letzten Ableitung liefern die
$q^3-q^2$ Kreise von $i$ außerhalb von $P$ lauter verschiedene
Parabeln. Für die $q^2$ Kreise von $j$ durch $P$ gilt dasselbe,
da sie die Geraden der Ableitung außerhalb von $P$ höchstens zweimal
treffen. Eine Wiederholung zwischen den Familien ergäbe $q>3$
gemeinsame Punkte. Es gibt aber nur $(q-1)q^2$ Parabeln. $\square$

Der Fourier-Schritt und diese Zählung haben unterschiedliche Aufgaben.
Die Zählung benutzt die Kreise von $i$ **außerhalb** von $P$.
Darum steht das Ergebnis im Einklang mit der folgenden Positivkontrolle.

### 4. Wo ein lokales SDP enden würde (B)

Für jede ungerade Primzahlpotenz benutze als übrige Erzeuger
$x\in\mathbb F_q$ und in Familie $i$ alle Graphen

$$
y=ix^2+sx+t,\qquad s,t\in\mathbb F_q.
$$

Zwei Punkte verschiedener Erzeuger bestimmen $s,t$ eindeutig.
Verschiedene Familien schneiden sich höchstens zweimal. Das sind
sämtliche Voraussetzungen der Rechnungen (2)–(5) an einem Punkt.
Sie gelten also sogar mit ganzzahligen Inzidenzmatrizen und mit allen
positiv semidefiniten Gram-Matrizen dieser Konfiguration. Das erklärt
die Entscheidung gegen ein SDP auf **dieser** Ebene.

Die noch fehlende Bedingung lässt sich exakt formulieren. Gib für
jeden Punkt $P$ solche lokalen Familien vor, allgemein mit der
Zweipunkteigenschaft innerhalb und höchstens zwei Treffern zwischen
Familien. Die Koordinaten und Symbole außerhalb des Erzeugers von
$P$ seien die ursprünglichen. Setze $P$ wieder ein. Für jedes
$P,Q,i$ müssen die $q$ so erhaltenen Wörter von Familie $i$
durch beide Punkte **als ganze Wörter** mit den von $Q$ aus
gewonnenen übereinstimmen. Das ist auch hinreichend. Jedes Tripel
bestimmt dann von jedem seiner Punkte aus dasselbe eindeutige Wort.
Vier Treffer zwischen Schichten würden schon nach Wahl eines der
Treffer als Fixpunkt die lokale Schranke verletzen. Ein SDP mit
mehreren Fixpunkten oder mit globalen Verteilungen bleibt davon
unberührt.

### 5. Gerade Ordnung und eine zusätzliche gemeinsame Spalte (B)

**Satz 5.** Für gerades $q$ zerfällt jede Schicht in $q$ Klassen
von je $q^2$ Kreisen, innerhalb deren sich verschiedene Kreise genau
einmal treffen. Bei zwei kompatiblen Schichten gibt es eine eindeutige
Bijektion dieser Klassen, so dass zwischen zugeordneten Klassen nur
0 und 2 Treffer auftreten, zwischen anderen Klassen nur 0, 1 und 3.
Die Klassenbezeichnung kann man daher beiden Schichten als gemeinsame
weitere Spalte anfügen, ohne die Schranken 2 bzw. 3 zu verletzen.

*Geometrischer Eingang.* In der bei $P$ abgeleiteten affinen Ebene
sind die Erzeuger die senkrechten Geraden, die Kreise durch $P$ die
übrigen Geraden. Eine Transversale der $q$ Senkrechten mit höchstens
zwei Treffern pro weiterer Geraden bildet mit dem senkrechten Fernpunkt
ein Oval. Seine Tangenten sind bei geradem $q$ konkurrent (bekannter
Nukleussatz). Kurzbeweis: Jeder äußere Punkt liegt auf ungerade vielen
Tangenten, indem man die $q+1$ Ovalpunkte von ihm aus zählt. Die
$q+1$ Tangenten überdecken also die Ebene. Nach der ersten Geraden
muss jede weitere genau $q$ neue Punkte beitragen, was Konkurrenz
erzwingt. Die Ferngerade ist Tangente, also bilden die affinen
Tangenten genau ein Bündel.

*Klassen.* Sind $C,D$ an verschiedenen Punkten eines Kreises $E$
tangential, so leite am Berührpunkt von $C,E$ ab. Der Graph von
$D$ liefert das eben beschriebene Oval. Mit $E$ ist auch die
parallele Gerade $C$ Tangente. Bei gleichem Berührpunkt folgt die
Aussage direkt aus der Bündelrelation. Damit ist „gleich oder
tangential“ transitiv. Jede Klasse hat $1+(q+1)(q-1)=q^2$ Kreise
und ist selbst ein OA der Stärke 2, da zwei Punkte auf verschiedenen
Erzeugern in höchstens einem Klassenkreis liegen. Dies ist die
bekannte Erweiterung einer Schicht um die Klassenbezeichnung.

*Zuordnung über die Schichtgrenze.* Für $K$ aus der Gegenschicht
sei $x_{PQ}$ der eindeutige Kreis mit Schnitt $P,Q$ mit $K$.
Für festes $P\in K$ liefern die $q$ Kreise $x_{PQ}$ genau die
affinen Tangenten des von $K$ in der Ableitung bei $P$ erzeugten
Ovals. Sie liegen also in einer Klasse. Da $x_{PQ}=x_{QP}$, gilt
das für **alle** Paare auf $K$ zugleich. In dieser Klasse hat jeder
Kreis mit einem Treffer schon zwei, denn durch jeden Punkt von $K$
sind alle $q$ Klassenkreise erfasst. Außerhalb gibt es keinen
Zweiertreffer mit $K$.

Jeder Kreis hat folglich $\binom{q+1}2>q^2/2$ Zweiertreffer in
einer einzigen Gegenklasse. Wären zwei Kreisen derselben Klasse zwei
verschiedene Gegenklassen zugeordnet, wähle aus jeder Gegenklasse
einen ihrer Zweiertreffer. Diese beiden Gegenkreise haben ihrerseits
je mehr als die Hälfte der Ausgangsklasse als Zweiertreffer. Ein
gemeinsamer Kreis müsste zwei Gegenklassen haben, ein Widerspruch.
Symmetrie liefert die Bijektion. $\square$

**Folgen.** Für $K$ und jede nicht zugeordnete Klasse bilden die
Dreiertreffer ein Steiner-Tripelsystem auf $q+1$ Punkten. Jedes Paar
ist genau einmal abgedeckt. Also scheidet $q\equiv1\bmod3$ bei
geradem $q$ aus, schon durch die Zählung mit einem Außenwort.
Bei $q$ Schichten komponieren die Klassenbijektionen nach (1),
denn die Partner durch $P,Q$ realisieren die Zuordnung und jede
Klasse enthält einen solchen Kreis. Die Zusatzspalte ergibt dann
Länge $q+3$ bei Stärke 4.

**Literaturgrenze.** Für die Erweiterung voller Codes bei geradem
$q$ siehe T. L. Alderson, [Extending MDS Codes](https://www.unb.ca/faculty-staff/directory/_resources/pdf/sase/alderson/mds-codes.pdf),
Theorem 8, und für $36\mid q$ bei Länge $q+3$, Stärke 4 und
$q>2$ dort Theorem 1(e) nach Bruen–Silverman. Die Teilbarkeit
wird hier nur für den vollen geraden Fall verwendet. Satz 1 dieses
Berichts ergänzt **Wörter** bei bereits feststehender Spaltenzahl.
Alderson erweitert um eine **Spalte**.

### 6. An welchen Schichten scheitert $HL(q)$?

Grundlage ist [Fable, §4.2](T4_STRUKTUR_FABLE.md), mit gewöhnlichen
Erzeugern $\mathbb F_q\cup\{\infty\}$ und Schichtspalte $i$.
Das Modell enthält Paarwörter, also nur Teile von Schichten.
Die Wörter mit Nullpaar $\{A,B\}$ ohne $i$ haben Schichtwert
$\lambda\ne0$, die mit Nullpaar $\{i,A\}$ haben Schichtwert 0.
Es sei $q\equiv3\bmod4$ eine Primzahlpotenz.

**Lokale Positivkontrolle (B).** Bei $P=(\infty,0)$ sieht man
$x^\lambda_{\infty B}$ und $x^\lambda_{i\infty}$. Invertiert man
alle von null verschiedenen Werte einschließlich des Schichtsymbols,
so erhält man $(x-B)^2/\lambda$ mit Leitkoeffizient $1/\lambda$
und die Konstante $1/\lambda$ mit Leitkoeffizient 0. Das passt in
§4. Bei $q=3$ haben sogar alle Paarwörter einschließlich Schichtwert
Summe 0 modulo 3, liegen also im vollen Modell.

**Innerhalb jeder Nichtnullschicht (B).** Vergleiche die Paare
$\{\infty,0\},\{1,d\}$ bei gleichem $\lambda$, mit $d\ne0,1$.
An einer gemeinsamen freien Stelle $x$ bedeutet Gleichheit

$$
(x-1)(x-d)=\pm x(1-d).
$$

Die zwei quadratischen Gleichungen haben zusammen vier verschiedene
Lösungen genau dann, wenn $1-d$ und $d(d-1)$ von null verschiedene
Quadrate sind. Keine Lösung liegt in $\{0,1,d\}$, und die beiden
Gleichungen haben keine gemeinsame Lösung. Äquivalent sind
$u^2=-d,\ v^2=1-d$ mit $uv\ne0$. Aus
$(v-u)(v+u)=1$ erhält man $q-1$ Lösungen, zwei mit $u=0$,
keine mit $v=0$. Es bleiben $(q-3)/4$ Werte für $d$.
Ab $q=7$ scheitert damit jede Nichtnullschicht für sich. Das
verschärft die Lokalisierung des bekannten D-Verstoßes.

**Zwischen Nullschicht und jeder Nichtnullschicht (B).** Vergleiche
$x^c_{i\infty}$ mit $x^\lambda_{01}$. Für $c=\lambda/r^2$
sind vier Treffer gleichbedeutend mit vier verschiedenen Wurzeln von
$x(x-1)=\pm r$. Es genügen zwei verschiedene von null verschiedene
Quadrate $1+4r,1-4r$. Die Gleichung $u^2+v^2=2$ hat als Normfaser
von $\mathbb F_{q^2}^\times$ genau $q+1$ Lösungen, da $-1$
kein Quadrat ist. Höchstens vier haben eine Nullkoordinate und vier
weitere $u^2=v^2$. Für $q\ge11$ bleibt eine Lösung mit
$r=(u^2-1)/4\ne0$. Das ist ein echter schichtübergreifender Verstoß,
auch für $q=27$, wo die Kongruenz modulo 3 nichts entscheidet.

**Vollständige Zählung der ungeordneten Konfliktpaare im Gerüst
(B-r, 1 Programm).** Verglichen werden die gewöhnlichen Spalten nach
Weglassen von $i$. Die Schwelle ist $>2$ innerhalb und $>3$
zwischen Schichten.

| $q$ | innerhalb | 0 gegen Nichtnull | verschiedene Nichtnullwerte | Wörter durch $(\infty,0)$ im lokalen Modell |
|---:|---:|---:|---:|---:|
| 3 | 0 | 0 | 0 | 8 |
| 7 | 252 | 0 | 0 | 48 |
| 11 | 3 300 | 6 600 | 3 300 | 120 |
| 19 | 61 560 | 123 120 | 307 800 | 360 |

Bei 7 würde ein reiner Vergleich zwischen Schichten alle hier gezählten
Konflikte übersehen. Das sagt nichts über die Ergänzbarkeit anderer
Gerüste aus.

### 7. Kalibrierung und Reproduktion (B-r, ein Programm)

[check.py](../../scripts/fernziel/t4_zwei_schichten/check.py) prüft
zuerst das Summenmodell bei $q=3$ an allen zwölf Punkten und allen 54
Punktpaaren. Nach Löschen je einer Schicht gewinnt es diese dreimal
exakt zurück. Der isolierte Ausschnitt aus §1 verletzt wie vorgesehen
die Komposition.

Ein getrennter Test enumeriert Außenwörter der projektiven
Reed–Solomon-Schicht $(ax^2+bx+c)_{x\in\mathbb F_q}$ mit Endwert
$a$. Durch Subtraktion des eindeutigen Schichtworts auf den ersten
drei Stellen darf man diese auf 0 setzen. Jede Bahn hat $q^3$
Elemente. Für 4 wird $\mathbb F_2[z]/(z^2+z+1)$ verwendet.

| $q$ | normalisierte Wörter | davon außen | Außenwörter insgesamt |
|---:|---:|---:|---:|
| 3 | 3 | 2 | 54 |
| 4 | 16 | 0 | 0 |
| 5 | 125 | 0 | 0 |
| 7 | 16 807 | 0 | 0 |

Das reproduziert die erwartete Richtung für diese konkreten Schichten.
Die allgemeinen kleinen Ausschlüsse oben sind Repo-Eingänge. Es gab
keinen erneuten SAT- oder Packungslauf.

Im Modell aus §4 werden (3)–(5) bei $3,5,7,11$ geprüft. Bei 11
sind z. B. unter den $\binom{121}2$ Kreispaaren der ersten Familie
605 ohne weiteren Schnitt und ohne gemeinsamen Nachbarn sowie 6 655
mit einem weiteren Schnitt und genau einem gemeinsamen Nachbarn.
Die [Ausgabe](../../scripts/fernziel/t4_zwei_schichten/output.txt)
enthält auch die vollständigen Häufigkeiten für §6.

Lauf T4-ZWEI-SCHICHTEN, 22.12.2026. Ziel OA der Stärke 4 mit
$q+2$ Spalten und Index 1. Deterministische Tests ohne Seed,
Python 3.12.14, NumPy 2.3.5, Xeon Platinum 8573C, ein Thread.
Limit je 4 h, Erstlauf 2,50 s, Wiederholung 2,87 s, Ausgabe bytegleich.
Kein Optimierungslauf, daher keine Moves oder Bestwerte. Das zweite
Ausführen desselben Programms ist keine unabhängige Verifikation.

~~~sh
cd scripts/fernziel/t4_zwei_schichten
sha256sum -c SHA256SUMS
./run_all.sh > /tmp/t4-zs-repro.txt && diff -u output.txt /tmp/t4-zs-repro.txt
~~~

## Teil 2 · Weiterführende Punkte (C)

1. **Zwei Fixpunkte bei 11.** Die gleiche Konstruktion aus §4 an
   $P$ und $Q$ mit beiden Fixwerten 0 und dem jeweils anderen
   Erzeuger bei $x=0$ liefert bereits identische Wortlisten durch
   $P,Q$. Daher zusätzlich alle Vergleiche zwischen Kreisen nur
   durch $P$ und Kreisen nur durch $Q$ erzwingen. Genau dort
   scheitert diese Kopie (B). Wählt man auf beiden Seiten dasselbe
   Polynom mit konstantem Term ungleich null, stimmen die Wörter
   an allen zehn übrigen Stellen überein.
2. **Drei Schichten bei ungeradem $q$.** Für jeden Zweiertreffer $P,Q$ gibt es nach
   (4) je einen gemeinsamen Nachbarn in der dritten Schicht bei $P$
   und bei $Q$. Zum Ausbau auf alle Schichten müssen diese beiden
   Nachbarn identisch sein. Der erste offene Schritt ist, diese
   Identität aus der vollständigen Schichtstruktur herzuleiten oder
   eine Verletzung nachzuweisen. Bei $q-1$ Schichten würde die
   Identität nach Satz 1 bereits genügen.
3. **Gerades $q$.** Für ein Klassenpaar aus Satz 5 mit Zuordnung
   ist $M-J$ eine Vorzeichenmatrix der Ordnung $q^2$ mit
   $(M-J)(M-J)^t=q^2I$ (B). Denn jede Zeile von $M$ hat Summe
   $q(q+1)$, und das Skalarprodukt zweier Zeilen ist
   $q(q+1)+qh$ bei $h$ gemeinsamen Punkten der Ausgangskreise,
   nach dem OA der Stärke 2. Interessant wäre die simultane Kopplung
   dieser Hadamard-Matrizen mit den Steiner-Tripelsystemen der übrigen
   Klassen.

## HANDOVER

~~~
branch: codex/t4-zwei-schichten
commit: siehe PR
target: OA(q^4, q+2, q, 4), zwei bis q Schichten
ergebnis: Ergänzungskriterium (1), Matrizen (3)–(5), §3a, Klassenpaarung, HL(q) (B), Kontrollen (B-r, 1 Programm)
live_record: keiner
run_log: LEMMA-Z-KOPPLUNG | T4-STRUKTUR | LEMMA-Z-STAPELHOEHE
gate_status: Verifier-SHA 3/3, Diff leer, Repro-SHA 3/3, kein CA-Kandidat
files: 5 neu / 0 geändert / geschützte Pfade leer
deviations: kein Gesamtausschluss, kein SDP (§4), keine Registeränderung, 2,50 + 2,87 = 5,37 s
unverified: Gegenlese der Handbeweise (B), Zweitprogramm (B-r), Priorität
repro: cd scripts/fernziel/t4_zwei_schichten && sha256sum -c SHA256SUMS && ./run_all.sh | diff -u output.txt -
sha256: 13c17da5955198d38d1eeb8e94b7d101337d007b2c7371738b38303a310f92b5
decision_question: Zwei Fixpunkte bei 11? Kopie aus §4 ergibt 10 Treffer, Schranke 2 in einer Schicht.
~~~
