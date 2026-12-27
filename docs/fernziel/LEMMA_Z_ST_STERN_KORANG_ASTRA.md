# Lemma Z – (St*) über Primkörpern bei kleinem Korang

## 0. Ergebnis

**Teilergebnis zu (a), Handbeweis C, ohne Fremdgegenlese.** Schreibe
$d=\delta'$, $1\le d\le D=K(C)$ fest beschränkt. Für hinreichend große
Primzahlen $p$ gilt sogar $\tau_W=d$ in jedem der folgenden Fälle.

1. **Ebenes Modell für beliebiges spannendes K.** Auch für alle $d\ge2$.
2. **Raummodell.** Setze $b=\lceil p/3+10(D+1)^2\sqrt p\rceil$.
   Mindestens $b$ der $p$ Spalten liegen auf jeweils mindestens $b$
   verschiedenen Sekanten. Für $D\le2$ genügt stattdessen
   $b=\lceil p/3+2D+3\rceil$.

In beiden Fällen kann man genau $d$ Punkte löschen und erhält eine Schicht
ohne Konflikt. Insbesondere genügen für jedes feste $\epsilon>0$ bei
großem $p$ schon $(1/3+\epsilon)p$ Spalten mit so vielen Sekanten.
Beispiel ohne reiche Spalten für $d\ge2$ ist $(1,t,t^3)$.
Die Steigungen von $t$ aus sind die Werte von $s^2+st+t^2$ für $s\ne t$,
also zwischen $(p-1)/2$ und $(p+1)/2$ verschiedene Werte.

**Zu (b), Handbeweis C.** Auf der Normkurve muss ein reines Phantom
mindestens $\binom p2-2(p-1)+1$ Punkte außerhalb **jeder** affinen
Ebene haben (§6). Der Ausschluss bleibt offen. Ebenso offen bleibt (a)
ohne Zusatzannahme, auch bei $d=2$. Kein Gegenbeispiel.

Alle folgenden eigenen Aussagen sind Handbeweise C. Zitierte Standardsätze
und endliche Formelkontrollen sind eigens gekennzeichnet.
Ausgangspunkt sind die [Bestandsaufnahme §1](LEMMA_Z_BESTANDSAUFNAHME_OPUS.md),
[282 §2](LEMMA_Z_GROSS_OPUS.md), [286 §§1–3,6,8](LEMMA_Z_GROSS_PHANTOME.md)
und [302, Lemma H](LEMMA_Z_GROSS_ABSCHLUSS.md) samt
[304](GEGENLESE_HALL_HH_GROSS_ABSCHLUSS_DOT.md) zu Nr. 414.
Korollar 2a in 286 betrifft das ebene Modell, Lemma R in 302 hat
Zusatzannahmen. Keines wird hier zur Reduktion des allgemeinen Falls benutzt.

## 1. Modell und Vorprüfung

$K$ besteht aus $p$ verschiedenen spannenden projektiven Spalten in
$\mathbf F_p^r$. Für jeden Zweiraum $U$ aus zwei Spalten trifft $W$
jede Nebenklasse (B). Keine Differenz verschiedener Punkte liegt auf einer
Spaltenachse (G). Konflikte sind Paare in derselben Nebenklasse eines $U$.
Für $r=3$ ist $|W|=p+d$. Löschen einer Knotenüberdeckung lässt höchstens
$p$ Punkte übrig. Damit gilt stets $\tau_W\ge d$.

Kontrolle von Satz A (282) für beide Koränge. Die lineare Spaltenabbildung
hat Fasern der Größe $p^{p-r}$. Jede Koordinatenzweifläche geht bijektiv
auf eine Nebenklasse, jede Koordinatengerade auf eine Gerade der jeweiligen
Spaltenrichtung. Das gibt beide Äquivalenzen für Blockieren und
Geradeneinfachheit. Konflikte heben sich durch Translation um die eindeutige
Zweikoordinatendifferenz zu perfekten Matchings der Fasern, jede
Überdeckung hebt sich zur Überdeckung. Somit
$p^{p-r}M_W\le M(T)\le p^{p-r}\tau_W$ und
$c_T=p^{p-r}(|W|-p^{r-2})$. In (a) folgt $M(T)\le c_T<\theta p c_T$
sobald $p>1/\theta$.

Kontrolle von Lemma 6 und Satz 6 (286). Projektion längs $k$ ist nach
(G) injektiv auf $W$. Die $m_k$ Sekanten durch $k$ liefern nach (B)
vollständig getroffene Parallelklassen. Ergänze die übrigen Fernpunkte.
Das blockiert auch die Ferngerade, da $m_k\le p-1$. Für
$2m_k\ge p+2d$ liegt die Größe $2p+1+d-m_k$ unter $3(p+1)/2$.
Nach Blokhuis (1994, zitiert) liegt eine Gerade darin. Ihr Fernpunkt
entspricht einer Tangente an $K$. Zwei solche Projektionen geben daher
zwei verschiedene Ebenen mit je $p$ Punkten, mindestens $p-d$ davon
gemeinsam. Ihre Schnittgerade ist konfliktfrei, denn $p-d>d+1$
und keine Konfliktfaser hat mehr als $d+1$ Punkte. Das bestätigt
$\tau_W\le2d$. Der folgende Beweis benötigt keine reichen Spalten.

## 2. Das Überschusspolynom auf einem Büschel

Für eine Linearform $u$ bilde
\[
 R(T,u)=\prod_{w\in W}(T-u(w)),\qquad
 G(T,u)=\sum_{j=0}^d [T^{p+d-j}]R(T,u)\,T^{d-j}.
\]
$G$ ist homogen vom Grad $d$ und normiert in $T$. Bei jeder
Sekantennormalen ist $R=(T^p-T)G$, durch (B) und Koeffizientenvergleich
wie in Lemma H. Auf einem zweidimensionalen Formenraum mit $m$
solchen projektiven Richtungen verschwinden die Koeffizienten mit
$d<j<m$, $j<p-1$ identisch, da binäre Formen vom Grad $j$ höchstens
$j$ Nullstellen haben, wenn sie nicht null sind. Newton liefert dort
\[
 \sum_W u(w)^n=\sum_{G(\alpha,u)=0}\alpha^n
 \quad(0\le n\le\min(m-1,p-2)).
 \tag{1}
\]
Wurzeln zählen mit Vielfachheit, bei $n=0$ gilt $p+d=d$ im Körper.

**Behauptung.** Bei $m\ge b$ zerfällt die Einschränkung von $G$
in lineare Faktoren über dem Grundkörper.

Zunächst hat jeder irreduzible homogene Faktor vom Grad $e$ mindestens
$em-e(e-1)$ rationale projektive Punkte. In jeder der $m$ Fasern
spaltet er vollständig, Verzweigungsverluste sind durch die Schnittzahl
mit seiner $T$-Ableitung beschränkt (Bézout, $p>d$, kein Punkt über
$u=0$). Ein geometrisch reduzibler irreduzibler Faktor hat nur
$O_D(1)$ rationale Punkte, da diese auf zwei konjugierten Komponenten
liegen. Sonst liefert Hasse–Weil auf der Normalisierung höchstens
$p+1+(e-1)(e-2)\sqrt p+e(e-1)$ Punkte einschließlich einer Reserve
für Singularitäten (Geschlechtsschranke für ebene Kurven, Bézout,
alle zitiert). Das schließt $e\ge3$ aus. Für $D\le2$ entfällt dieser
Schritt. Die absolut irreduziblen Quadriken schließt §3 aus.

## 3. Warum auch Kegelschnitte ausscheiden

Wir arbeiten über dem algebraischen Abschluss. Die Potenzsummen eines
Faktors definieren ein lineares Funktional auf Polynomen in den beiden
Punktkoordinaten bis Grad $N=\min(m-1,p-2)$. Man vergleicht in (1)
die Koeffizienten von $(u_1x+u_2y)^n$ und dividiert durch die
Binomialkoeffizienten, die für $n<p$ invertierbar sind. Ein linearer
Faktor gibt Punktauswertung. Für eine glatte Quadrik haben die beiden
Wurzeln nach quadratischer Ergänzung die Gestalt
$\ell(u)\pm\sqrt{u'_1u'_2}$ mit unabhängigen Linearformen $u'_i$,
denn das binäre Quadrat unter der Wurzel hätte sonst Rang höchstens eins.
In den entsprechenden affinen Punktkoordinaten ergibt die halbe Summe
das Funktional
\[
 L(x^i y^j)=\begin{cases}1/\binom{2i}{i}&i=j,\\0&i\ne j.\end{cases}.
\]
Mit $Q=4xy-1$ gilt für jede konstante Richtungsableitung $\partial$
\[
 L(Q\partial f-\tfrac12(\partial Q)f)=0. \tag{2}
\]
Für $\partial_x$ tragen nur $f=x^{i+1}y^i$ bei, und
$(4i+2)/\binom{2i+2}{i+1}=(i+1)/\binom{2i}{i}$.
Die andere Ableitung folgt durch Symmetrie. (2) gilt auch nach
Rücktransformation, stets innerhalb der Gradgrenze. Verschiedene
normierte Quadriken geben verschiedene Kurven $Q=0$ in der Punktebene.
Tatsächlich ist $Q$ bis auf Skalar die Diskriminante der binären Form
$G_i(u(w),u)$ für den jeweiligen Faktor $G_i$, also die duale Quadrik
(in Normalform $(u_1x+u_2y)^2-u_1u_2$). Dualisieren ist bei invertiblen
symmetrischen Matrizen involutiv.

**Kein Annullator kleinen Grades.** Es gibt kein $h\ne0$ vom Grad
$O_D(\sqrt p)$ mit $L(hf)=0$ für alle $f$ bis Grad $N-O_D(\sqrt p)$.
In Normalform benutzen wir den Operator
$x\partial_x-y\partial_y$. Er hat auf jedem Monom den Eigenwert
$i-j$, und $L$ verschwindet auf seinem Bild. Deshalb annulliert auch
jede einzelne Gewichtskomponente von $h$ alle Tests derselben Gradgrenze
(man teste mit Monomen). Eine nichtverschwindende Komponente ist nach
eventuellem Tausch $x^a P(xy)$. Durch Testen mit $y^a f$ erhält man
einen univariaten Annullator $H(Q)=(xy)^aP(xy)$ gegen beliebige Tests
mit Verlust $a$.

Schreibe $A_k=L(Q^k)$. Einsetzen von $xQ^{k-1}$ in (2) ergibt
$(2k-1)A_k=-(2k-3)A_{k-1}$, also
$A_k=(-1)^{k+1}/(2k-1)$ einschließlich $k=0$.
Für $s=\deg H$ liefern die Tests $1,Q,\ldots,Q^s$ die Matrix
$(A_{i+j})_{0\le i,j\le s}$. Bis auf Vorzeichen ist dies eine
Cauchy-Matrix. Sie ist invertierbar, da die $2i$ verschieden sind,
die $2j-1$ verschieden sind und keine Summe null ist ($4s+2<p$).
Damit ist $H=0$, ein Widerspruch.

**Trennung mehrerer Quadriken.** Wähle durch die projizierten Punkte
und alle linearen Wurzelpunkte ein nichtverschwindendes Polynom vom
Grad $O_D(\sqrt p)$ (mehr Koeffizienten als Bedingungen). Multipliziert
man Tests damit, so liefert (1) bei vorhandenen Quadriken eine Relation
$\sum_i L_i(h_i f)=0$ mit sämtlichen $h_i\ne0$ von Grad $O_D(\sqrt p)$,
zunächst skalare Vielfache dieses Polynoms. Fasse gleiche Faktoren
zusammen, ihre Vielfachheiten verschwinden nicht modulo $p$.

Um Index 1 zu entfernen, setze $B=h_1\prod Q_i$ und teste mit
\[
 B\partial f+
 \left(\partial B+B\,\partial h_1/h_1
                 -\tfrac32 B\,\partial Q_1/Q_1\right) f .
\]
Alle Koeffizienten sind Polynome. Nach (2) mit $(h_iB/Q_i)f$ bleiben
als neue Koeffizienten
\[
 h_i B\left(\frac{\partial h_1}{h_1}-\frac{\partial h_i}{h_i}
 -\frac32\frac{\partial Q_1}{Q_1}+\frac32\frac{\partial Q_i}{Q_i}\right).
\]
Der erste verschwindet. Für alle anderen ist der Ausdruck ungleich null,
wenn $\partial Q_1\ne0$. Längs $Q_1$ ist der Koeffizient des
logarithmischen Pols
$\operatorname{ord}_{Q_1}h_1-\operatorname{ord}_{Q_1}h_i-3/2$,
wegen der Gradgrenze ungleich null modulo $p$. Bei jedem Schritt
steigen maximaler Grad und Testgradverlust um höchstens den bisherigen
Maximalgrad plus $2D+2$. Nach höchstens $D$ Schritten sind beide noch
$O_D(\sqrt p)$, während $N\ge p/3-1$. Der letzte Term widerspricht
der Annullatoraussage. Das beweist die Behauptung.

## 4. Vom Büschel zum Raum

Wende §2 auf $u(k)=0$ für alle mindestens $b$ guten Spalten an.
Auch global zerfällt $G$. Dazu wähle zwei gute Spalten $a,c$.
Auf ihren beiden Formenebenen gibt es jeweils höchstens $d$ lineare
Wurzeln. Je zwei kompatible Wurzeln bestimmen eindeutig eine Linearform
auf dem ganzen Formenraum. Jede weitere gute Spalte außerhalb der
projektiven Geraden $ac$ hat auf ihrer Formenebene eine Wurzel, die
mit einer dieser höchstens $d^2$ Formen übereinstimmt. Denn ihre
Einschränkungen auf die beiden Schnittgeraden sind Wurzeln der dortigen
Produkte und diese Geraden sind verschieden.

Sind höchstens $d^3$ gute Spalten außerhalb von $ac$, so liegen mindestens
$b-d^3$ Spalten darauf. Jede Spalte außerhalb sieht diese auf verschiedenen
Sekanten. Dort gilt der Zerfall aus §§2–3 ebenfalls (die konstante
Verringerung ändert die strikten asymptotischen Abschätzungen nicht).
Nimm dann als neues Paar eine Spalte auf der Geraden und eine außerhalb.
Jetzt gibt es mehr als $d^3$ weitere zerfallende Büschel außerhalb
der neuen Verbindungsgeraden. Somit ist eine Kandidatenform auf mehr
als $d$ Ebenen Wurzel. Einsetzen ergibt ein Polynom vom Grad $d$ mit
mehr als $d$ verschiedenen linearen Teilern, also null. Teile den
gefundenen Faktor ab und wiederhole mit denselben Ebenen.

Schreibe die Wurzeln als $u(z_i)$. Nach (1) verschwindet die Differenz
der Potenzsummen vom Grad $n\le b-1$ auf mindestens $b$ Ebenen,
also identisch. Multinomialvergleich gibt für die ganzzahlige Gewichtung
$\mu=1_W-\sum_i 1_{\{z_i\}}$
\[
 \sum_x\mu(x)f(x)=0\pmod p\qquad(\deg f\le t=b-1).
 \tag{3}
\]
Außerdem hat jede Sekantennebenklasse ganzzahlig Gewicht 1.
Der Träger $S$ hat höchstens $p+2d$ Punkte und jedes Gewicht darauf
ist modulo $p$ ungleich null.

**Der Träger liegt in einer Ebene.** Wir dürfen über dem algebraischen
Abschluss arbeiten. Nach (3) kann kein Punkt mit einem Polynom vom Grad
$\le t$ von allen übrigen getrennt werden. Fixiere $x\in S$.
Die Vektoren $y-x$ für $y\ne x$ lassen sich daher nicht in $t$
Gruppen aus jeweils linear unabhängigen Vektoren partitionieren. Sonst gäbe es zu jeder
Gruppe eine affine Hyperebene durch die entsprechenden $y$, die $x$
meidet, und das Produkt trennt. Nach dem Matroid-Partitionssatz
(Edmonds, zitiert, Kriterium $|A|\le t\,\mathrm{rk}(A)$ für jede
Teilmenge) und $|S|\le3t$ gibt es also eine Gerade mit mindestens
$t+2$ Punkten oder eine Ebene mit mindestens $2t+2$ Punkten.

Im Ebenenfall hat der Rest höchstens $t-2$ Punkte und erfüllt durch
Multiplikation mit der Ebenengleichung (3) bis Grad $t-1$ mit
nichtverschwindenden Gewichten. Einzelne Punkte lassen sich durch je
einen linearen Faktor entfernen, also ist der Rest leer. Im Geradenfall
schneide mit einer Ebene durch die Gerade, die alle restlichen Punkte
meidet (unendlicher Erweiterungskörper). Diese höchstens $2t-2$
Restpunkte erfüllen analog (3) bis Grad $t-1$. Dasselbe
Partitionsargument erzwingt bei nichtleerem Rest eine zweite Gerade
mit mindestens $t+1$ Restpunkten. Nach erneutem Abschneiden bleiben
höchstens $t-3$ Punkte, also keine. Sind die beiden Geraden windschief,
gibt es eine affine Funktion mit Werten 0 und 1 auf ihnen.
Beide Gewichtssummen sind daher durch $p$ teilbar. Auf jeder Geraden
liegen mehr als $2d$ Trägerpunkte, also ist jede Summe positiv, im
Widerspruch zu Gesamtgewicht $p$. Damit liegt $S$ in einer Ebene,
die durch lineare Algebra auch über dem Grundkörper gewählt werden kann.

## 5. Abschluss in der Ebene

Für Fall 1 aus §0 beginnt man direkt in der affinen Ebene von $W$.
Für Fall 2 benutzt man die Ebene von $S$. Sei $\ell$ ihre Ferngerade.
Zwei Spalten auf $\ell$ sind unmöglich, weil dann alle Punkte in
einer einzigen Sekantennebenklasse lägen. Liegt genau eine Spalte
darauf, so hat die Ebene nach (G) höchstens $p$ Punkte von $W$.
In Fall 1 ist das unmöglich, in Fall 2 erzwingt Gesamtgewicht $p$
bereits das Fehlen negativer Gewichte.

Sonst liegt $K$ affin. Seine bestimmten Richtungen auf $\ell$ haben
Anzahl $m\ge(p+3)/2$. Denn $K$ samt diesen Richtungen blockiert
jede Gerade (unbestimmte Richtungen geben Bijektionen) und enthält
bei fehlender Richtung keine ganze Gerade, da $K$ spannend ist.
Blokhuis wie in §1 liefert die Schranke, bei voller Richtungsmenge
gilt sie direkt. Jede dieser Richtungen liefert auf der Trägerebene
eine vollständig getroffene Parallelklasse, in Fall 2 mit Gewicht 1
je Gerade. In Fall 1 wende §§2–3 in zwei Koordinaten an und bilde
$\mu$ wie in §4. In beiden Fällen gilt nun (3) in der Ebene bis
$t=\min(m-1,p-2)$, da die gewichteten Potenzsummen in den $m$
Richtungen verschwinden und der binäre Grad kleiner als $m$ ist.

**Der Träger liegt auf einer Kurve vom Grad höchstens zwei.**
Hier die Interpolationsdetails. Wähle eine ebene projektive Kurve
minimalen Grades $s$ durch $S$ über dem algebraischen Abschluss.
Es gilt $s=O(\sqrt p)$ durch Dimensionszählung. Sie ist reduziert.
Für eine Komponente vom Grad $e$ seien $n_e$ die Punkte ausschließlich
auf dieser Komponente (pro Komponente gezählt). Sie sind nicht leer
und erfüllen nach Abschneiden der anderen Komponenten (3) bis Grad
$t-s+e$. Es gibt eine zweite Kurve vom Grad
$j=\lfloor n_e/e\rfloor+e$ durch diese Punkte ohne diese Komponente,
denn $\binom{j+2}2-\binom{j-e+2}2>n_e$.

Auf dem Schnitt der beiden Kurven kann man spätestens in Grad
$e+j-2$ beliebige Werte an den verschiedenen Schnittpunkten vorschreiben.
Zur Kontrolle wähle die Ferngerade disjunkt vom Schnitt. Die beiden
höchsten binären Teile sind teilerfremd, ihre Vielfachen spannen
in jedem Grad $l\ge e+j-1$ alle binären Formen (Dimensionszählung,
gemeinsame Vielfache sind Vielfache des Produkts). So reduziert man
beliebige Interpolationspolynome modulo den Kurven auf Grad $e+j-2$.
Homogenisieren liefert insbesondere einen Trenner auch im ursprünglichen
Koordinatensystem. Also $e+j-2>t-s+e$, somit
$n_e>e(t-2s)$ und $p+2d\ge|S|>s(t-2s)$. Wegen $t\ge(p+1)/2$
folgt $s\le2$ für große $p$.

Ein negativer Punkt bräuchte in jeder der $m$ Richtungen mindestens
zwei weitere positive Punkte auf der Geraden durch ihn, da positive
Gewichte höchstens 1 sind. Jede solche Gerade wäre eine Komponente,
unmöglich bei Grad höchstens zwei. Also ist $\mu$ die Indikatorfunktion
von $p$ Punkten in $W$, konfliktfrei wegen Gewicht 1 je Nebenklasse.
Das beweist §0.

## 6. Korang 4 und die Grenze des Arguments

Kontrolle von Satz 1 (286). Für $|W|=p^{r-2}+1$ ist in jedem Quotienten
genau eine Klasse doppelt. Die Summe aller Quotientenelemente ist null
für ungerades $p$, daher ist die Doppelklasse das Bild von $\sum W$.
Verschiebe diesen Punkt nach null. Ist er in $W$, genügt seine Löschung.

Sei nun $0\notin W$, $r=4$, $k_t=(1,t,t^2,t^3)$. Je vier Spalten
sind unabhängig (Vandermonde). Also liegt ein Nichtnullvektor auf
höchstens einem $U_{ij}$, außer auf einer Spaltenachse, wo es $p-1$
sind. Kontrolle von Lemma 8 (286). Sind $n$ Achsen besetzt, je mit
einem Punkt nach (G), liefern Paare unbesetzter Achsen
$\binom{p-n}2$ disjunkte Konflikte. Bei $n<p$ paare jede besetzte
Achse mit derselben unbesetzten. Die Doppelklassen liefern $n$ weitere
disjunkte Kanten, da die zweiten Punkte auf keiner Achse liegen.
Bei $n=p$ bilden die Achsenpunkte eine Clique. Das gibt
$M_W\ge\lfloor p/2\rfloor$. Die Schnittbegründung gilt für beliebige
Spalten mit je vier unabhängig, nicht automatisch für alle spannenden $K$.

**Ebenenschranke.** Sei $A$ eine affine Ebene mit Richtungsraum $V$.
Schneidet $V$ ein $U_{ij}$ nichttrivial, trifft $A$ höchstens $p$
seiner Klassen, also $|A\cap W|\le p+1$. Sonst sei $x\in W\setminus A$
(existiert wegen der Größe). Für jedes Paar gibt es genau einen Punkt
$h_{ij}\in A\cap(x+U_{ij})$. Außer wenn $x\in U_{ij}$ ist dies ein
Loch in $A$, denn nur die Nullklasse darf doppelt sein. Das kostet
höchstens $p-1$ Paare. Die Bilder der Spalten modulo $V$ sind paarweise
unabhängig. Daher kann $x-h_{ij}$ nur für höchstens einen Spaltenindex
auf dessen Achse liegen, da das Bild von $x-A$ fest und ungleich null
ist. Verwirf auch diese höchstens $p-1$ Paare. Alle übrigen Löcher
sind verschieden nach Vandermonde. Dies beweist die Schranke aus §0.

**Genaue Hürde.** Im Raum braucht §4 genügend Büschel sowohl für die
Zerlegung als auch für $3t\ge |S|$. Unterhalb eines Drittels schließen
die Faserzahlen in §2 kubische Faktoren nicht mehr aus. Selbst bei
bereits linearem Zerfall liefert (3) mit kleinerem $t$ keinen Zwang
zu einer Ebene durch die Partition. Eine untere Schranke für die Zahl
guter Spalten beliebiger $K$ wird hier nicht behauptet. In Korang 4
ist schon der Träger von Größenordnung $p^2$, während der
Momentenvergleich unterhalb Grad $p$ bleibt. Die Ebenenschranke lässt
weit verteilte Phantome zu.

## 7. Kontrollen

Belegart Rechnung, deterministische Formeltests, keine CA-Suche.
Vom Repo-Stamm aus
[run_all.sh](../../scripts/fernziel/lemma_z_st_stern_astra/run_all.sh)
ausführen (Python 3, Standardbibliothek). Für $p=11,13,17,29,43$
prüft das Skript (2) auf Monomen, die Rekursion durch direkte
Binomialentwicklung, die Vandermonde-Produkte und die Matchingzahl
als Untergrenze aus der Fallunterscheidung. Für die Kubik prüft es (B)
und einen konfliktfreien Kern in der Ebene $x=0$ mit $d=2$.
(G) folgt aus der ersten Spaltenkoordinate 1. Minima und Maxima der
Büschelgrößen sind (5,6), (6,7), (8,9), (14,15), (21,22).
Diese Kontrollen testen keine asymptotische Schwelle.
