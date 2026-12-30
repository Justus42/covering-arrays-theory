# Lemma Z · Quadratisches Wachstum der Würfelkonstanten

## Ergebnis zuerst

**[H] Satz (b).** Für jedes feste $r\ge4$ gilt

$$
 \boxed{\displaystyle K_r\ \ge\ \liminf_{q\to\infty}\kappa_r(q)
                  \ \ge\ \frac12\binom r2=\frac{r(r-1)}4.}
$$

Hier ist $K_r=\limsup_{q\to\infty}\kappa_r(q)$. Für $r=6$ ergibt
sich beispielsweise $15/2$ gegenüber 7 aus der Gitterkonstruktion.
Die Erweiterung auf alle großen Alphabete steht am Ende von §6.

Damit ist die Bedingung (K) in [Nr. 449, Korollar H3](LEMMA_Z_ANKERKOPPLUNG_OPUS.md#3-satz-h-würfelhierarchie-h-r)
falsch. **Lemma Z bleibt offen.** Mit [Ü] H2(a) existiert der Grenzwert
von $K_r/(r(r-1))$. Er liegt zwischen $1/4$ und $1/3$
([Ü] W3), nach [Astra §5](LEMMA_Z_KAPPA4_ASTRA.md#5-ein-strikter-verlust-in-dimension-fünf)
sogar höchstens bei $1/3-1/30000000$ (Stand C).
Ein iterierter Gewinn beim Übergang zwischen Dimensionen kann den
normierten Wert also höchstens bis $1/4$ drücken. Der aus H1 mit
festem $r$ und $K_r$ gewonnene asymptotische Faktor vor $Q$ ist höchstens 4.

**Idee.** In seltenen Dreierschnitten legen wir auf jeder der drei
Orientierungen eine Fläche mit $q/2$ Wörtern an. An jeder Achse benutzen
die zwei beteiligten Flächen komplementäre Symbolhälften. Das deckt in
diesem Schnitt alle Flächen. Der schwierige Teil ist die gleichzeitige
Wahl der Hälften in allen Schnitten durch dieselbe Fläche (§2).
Der zweite Teil des Beweises ergänzt die übrigen Flächen. Dabei kostet
jede der $\binom r2$ Orientierungen in erster Ordnung **denselben**
Überschuss, und jede liefert einen eigenen Beitrag zu $D$.
**Fast der gesamte Beitrag stammt von Punkten mit genau zwei Treffern**
(§6). Auch eine Kappung bei zwei Treffern lässt daher quadratisches
Wachstum zu.

Astra · Basis main `51c2975` · [H] Handbeweis C, Fremdgegenlese ausstehend ·
[R] endliche Rechnung · [Ü] übernommener Eingang · [O] offen.
Die Konstruktion und der Rundungsbeweis unten sind in sich geschlossen.

## 1. Parameter und Zielgrößen [Ü, H]

[Ü] Wie in [Nr. 449](LEMMA_Z_ANKERKOPPLUNG_OPUS.md) muss
$W\subseteq[q]^r$ jede Fläche mit zwei freien Achsen treffen und darf
auf jeder Koordinatengeraden höchstens ein Wort haben. Schreibe
$N=q^{r-2}$, $\varepsilon=|W|-N$, $h(y)=|W\cap B_1(y)|$ im Hammingraum
und $D=\sum_y(h(y)-1)_+$. Für $\varepsilon>0$ geht $D/(q\varepsilon)$
in das Maximum $\kappa_r(q)$ ein.

[H] Setze $R=[r]$, $b=\binom r2$. Großbuchstaben $A,B$ bezeichnen
Achsenpaare, $T$ ein Achsentripel. Mit $x_{-A}$ meinen wir alle
Koordinaten außerhalb von $A$. Eine $A$-Fläche ist durch $x_{-A}$
bestimmt. Analog sprechen wir von $T$-Schnitten. Funktionen auf
Projektionen lesen wir auch als Funktionen auf dem ganzen Würfel.
$\mathbb E_y$ bezeichnet das gleichmäßige Mittel über den Würfel.

Wähle eine hinreichend große Primzahl $p$, $L=2^d$ und

$$
 q=pL,\qquad [q]\simeq\mathbb F_p\times\mathbb F_2^d,\qquad m=q/2.
$$

Wir nennen die zwei Komponenten grob und fein. Alle $O$-Konstanten
dürfen von $r$ abhängen. Erst geht $d\to\infty$ bei festem $p$, dann
$p\to\infty$. Für jedes hinreichend große $p$ und alle hinreichend
großen $d$ konstruieren wir

$$
 \varepsilon=\frac N{2p}+O(N/p^2),\qquad
 D=\frac{bqN}{4p}+O(qN/p^2). \tag{1}
$$

## 2. Die ausgezeichneten Flächen und ihre Hälften [H]

**Grobe Komponente.** Verwende als Code $C$ die Auswertungen von
Polynomen vom Grad $<r-4$ an $r$ verschiedenen Stellen in $\mathbb F_p$.
Für $r=4$ sei $C=\{0\}$. Je $r-4$ Koordinaten setzen sich eindeutig
zu einem Codewort fort. Sei $I_T$ der Indikator, dass die groben
Symbole außerhalb von $T$ zu einem Codewort passen. Es ist
$\mathbb E_y I_T=1/p$. Zwei verschiedene solche Bedingungen haben
gemeinsam Maß $1/p^2$, denn jede hat eine eigene Koordinate, die
durch die anderen eindeutig bestimmt wird.

**Feine Komponente.** Auf jeder Achse $\ell$ reserviere je ein eigenes
Bit für alle $(T,i)$ mit $\ell\notin T$, $i\in T$. Dafür genügt
$d\ge3\binom{r-1}3$. Schreibe $u_{T,i}$ für das XOR der so bezeichneten
Bits über alle $\ell\notin T$. Zu $A=\{i,j\}$ und $k\notin A$ setze

$$
 f_{A,i}^k=u_{A\cup\{k\},i}\oplus [j>k],
 \qquad f_{A,j}^k=u_{A\cup\{k\},j}\oplus [i>k].
$$

Verlange auf den feinen Symbolen außerhalb von $A$, dass für jeden
der beiden Endpunkte alle $r-2$ Werte, die man durch Variation von
$k$ erhält, gleich sind. Das sind $2(r-3)$ Gleichungen. Ergänze sie
für dieses $A$ wie folgt. Auf jeder Achse $\ell\notin A$ kommen darin
genau die $2(r-3)$ Bits zu $(A\cup\{k\},i)$ und $(A\cup\{k\},j)$,
$k\notin A\cup\{\ell\}$, vor. Ordne die übrigen Bits dieser Achse
in beliebiger fester Reihenfolge. Verlange für jede Listenposition
XOR null über alle Achsen außerhalb von $A$.

Damit lässt sich **jedes einzelne fehlende feine Symbol** eindeutig
ergänzen. Fehlt Achse $\ell$, so stehen beide gemeinsamen Werte schon
durch $k=\ell$ fest. Jeder andere Vergleich bestimmt genau eines der
reservierten Bits auf $\ell$. Die Restliste ergibt sich bitweise.
Dieselbe Bitstelle darf für ein anderes $A$ anders verwendet werden,
da wir pro Orientierung eine eigene Menge von Flächen definieren.

**Auswahl.** Sei $J_A$ der Indikator, dass außerhalb von $A$ die groben
Symbole zu $C$ passen und die feinen die eben angegebenen Gleichungen
erfüllen. Die Flächen mit $J_A=1$ heißen ausgezeichnet. Für jedes
$T=A\cup\{k\}$ gibt es bei festem $x_{-T}$ genau $I_T$ Werte von
$x_k$, die $J_A=1$ ergeben. Insbesondere

$$
 \mathbb E_{x_k}J_A=I_T/q,\qquad \mathbb E_y J_A=1/(pq).
 \tag{2}
$$

Auf jeder ausgezeichneten Fläche erhalte der Endpunkt $i$ die Hälfte
aller Symbole, deren erstes feines Bit der gemeinsame Wert $f_{A,i}^k$
ist, analog für $j$. Bei $I_T=1$ sind auf jeder Achse $i\in T$ die
beiden Hälften der zwei beteiligten ausgezeichneten Flächen komplementär.
Beide lesen dasselbe $u_{T,i}$, aber genau einer der Vergleiche
$[j>k],[k>j]$ ist wahr.

**Vorgabe.** Lege unabhängig auf jeder ausgezeichneten Fläche ein
gleichverteiltes perfektes Matching ihrer beiden Hälften an.
Die Wörter bilden zunächst eine Multimenge $P$ mit Herkunftsfläche,
$|P|=bN/(2p)$. Für eine $B$-Fläche sei $d_B$ ihre Wortzahl in $P$.
Es gilt exakt

$$
 d_B=mJ_B+\sum_{T\supset B} I_T+X_B, \tag{3}
$$

wobei $X_B$ die Beiträge der zu $B$ disjunkten Herkunftspaare zählt.
Denn im $T$-Schnitt mit $I_T=1$ liefern die beiden anderen Orientierungen
zusammen für jedes Symbol der Achse $T\setminus B$ genau ein Wort.
Für $I_T=0$ liefern sie keines. Das erklärt auch die Wahl $m=q/2$.

## 3. Fehler der Vorgabe [H]

Setze $Z=\sum_T I_T+\sum_B X_B$. Wir können die Matchings so wählen,
dass gleichzeitig gilt

1. $\mathbb E_y Z(Z-1)=O(p^{-2})$.
2. In jedem $T$-Schnitt und für jedes $B\subset T$ ist der Mittelwert
   von $X_B$ über die Achse $T\setminus B$ höchstens $O(1/p)$.
3. Durch Entfernen von $O(N/p^2)$ Einträgen wird $P$ geradeneinfach
   und frei von Doppelungen.

**Zu 1.** Für festes $y_{-B}$ und $A\cap B=\varnothing$ gibt es
höchstens $L$ mögliche Herkunftsflächen vom Typ $A$. Die $r-4$
gemeinsamen groben Symbole bestimmen beide fehlenden groben Symbole,
und bei den feinen ist eines frei, das andere bestimmt. Auf jeder
solchen Fläche ist ein konkretes Matchingpaar vorgegeben, mit
Wahrscheinlichkeit höchstens $1/m$. Also ist der Erwartungswert von
$X_B$ punktweise $O(1/p)$. Dies erledigt die gemischten Terme mit
$I_T$. Die Paare verschiedener $I_T$ wurden in §2 gezählt.

Für zwei verschiedene vorgegebene Matchingeinträge ist die gemeinsame
Wahrscheinlichkeit höchstens $1/(m(m-1))$, auch innerhalb desselben
Matchings. Das ergibt bei $O(L^2)$ Paaren wiederum $O(1/p^2)$.
Derselbe Eintrag wird im faktoriellen Moment nur für $B\ne B'$
zweimal gezählt. Je Eintrag erfüllen höchstens $q^{|B\cap B'|}\le q$
Punkte beide Projektionsbedingungen. Nach Mittelung kostet dies
$O(q|P|/q^r)=O(1/(pq))$.

**Zu 2.** Bei festem $x_{-T}$ zähle die Wörter aus einer Orientierung
$A$ disjunkt zu $B$. Trifft $A$ die dritte Achse von $T$, gibt es
wie oben höchstens $L$ Herkunftsflächen und wegen des einen festen
Endpunkts je höchstens ein Wort. Ist $A$ disjunkt zu $T$, gibt es
höchstens $qL=pL^2$ Herkunftsflächen. Für jeden der $q$ Werte auf
$T\setminus B$ wenden wir Teil 1 an. Die Listen sind disjunkt, da
diese Achse außerhalb von $A$ liegt. Beide Endpunkte sind fest.
Die Zahl der Treffer ist eine Summe unabhängiger Indikatoren mit
Erwartungswert höchstens $qL/m=2L$. Die Wahrscheinlichkeit für
mindestens $8L$ Treffer ist höchstens
$\binom{qL}{8L}m^{-8L}\le(e/4)^{8L}$. Die Vereinigung über
$O(q^{r-3})$ Fälle kostet $o(1)$. Division durch $q$ gibt die Aussage.

**Zu 3.** Betrachte ein erzeugtes Wort $w$ aus Orientierung $A$ und
eine andere Orientierung $B$. Innerhalb derselben Orientierung können
keine Konflikte auftreten, denn verschiedene ausgezeichnete Projektionen
unterscheiden sich nach §2 in mindestens zwei Stellen.

* Bei Abweichung auf genau einer Achse außerhalb von $B$ kommt je
  Achse höchstens eine ausgezeichnete $B$-Fläche in Frage. Sie muss
  das vorgegebene Paar $w_B$ treffen. Bedingt auf das Matching von
  $w$ hat dies Wahrscheinlichkeit höchstens $1/m$.
* Bei Übereinstimmung außerhalb von $B$ (einschließlich Doppelungen)
  ist $J_B(w)=1$ nötig. Für $A\cap B\ne\varnothing$ bestimmt dies
  auf jeder ausgezeichneten $A$-Fläche höchstens ein Symbol des
  Endpunkts in $A\setminus B$, also höchstens ein Wort. Bei disjunkten
  Paaren gibt es höchstens $L$ mögliche Endpunktpaare wie in Teil 1,
  also im Mittel höchstens $L/m$ solche Wörter je Matching. Jedes
  trifft höchstens zwei Wörter des anderen Matchings in mindestens
  einem Endpunkt.

Der Erwartungswert der Konfliktzahl ist somit $O(|P|/p)$.
Streiche je Konflikt einen Eintrag. Mit Markov für 1 und 3 (je
vierfacher Erwartungswert als Schranke) und der hohen Wahrscheinlichkeit
in 2 folgt die gemeinsame Wahl. Wir rechnen zunächst weiter mit
dem **ungestrichenen** $P$.

## 4. Gleichzeitige Ergänzung der Projektionen [H]

Gesucht ist zunächst eine gebrochene Belegung der übrigen Flächen.
Ihr Sollwert auf der $B$-Projektion sei

$$
 g_B=1+mJ_B-d_B=1-\sum_{T\supset B}I_T-X_B.
 \tag{4}
$$

Er kann negativ sein. Entscheidend ist die Verträglichkeit. Mittelt
man über die dritte Achse eines Tripels $T\supset B$, so ergibt sich
für alle drei $B$ derselbe Wert. Das folgt für $J_B$ aus (2) und für
$d_B$ durch Zählen im gemeinsamen Schnitt. Dasselbe gilt auf jeder
kleineren Koordinatenmenge, denn alle Paare im Komplement sind durch
Wechsel jeweils einer Achse verbunden.

Schreibe $M_U$ für Mittelung über alle Achsen außerhalb von $U$.
Ziehe von den Sollwerten die Projektionen der Funktion
$S=1-\sum_T I_T$ ab. Für $U=R\setminus B$ bleibt

$$
 a_U=g_B-M_US=\frac{\binom r3-(r-2)}p-X_B.
$$

Jeder Term mit $T\not\supset B$ mittelt sich nämlich zu $1/p$.
Für $|V|<r-2$ definiere $a_V=M_V a_U$ mit beliebigem $U\supset V$
der Größe $r-2$. Dies ist wohldefiniert und nach §3.2 gleichmäßig
$O(1/p)$. Setze

$$
 F=S+\sum_{|U|\le r-2}\ \sum_{V\subseteq U}
                      (-1)^{|U|-|V|}a_V.
 \tag{5}
$$

Dann ist $M_{R\setminus B}F=g_B$. In der Tat verschwindet die innere
Summe bei Mittelung über irgendeine Achse von $U$ durch paarweise
Kürzung. Die übrigen Summen für $U\subseteq R\setminus B$ ergeben
durch Inklusion und Exklusion genau $a_{R\setminus B}$. Zugleich gilt
**punktweise**

$$
 F=1-Z+O(1/p).
$$

Das Abziehen von $S$ verhindert, dass ein einziger ausgezeichneter
Dreierschnitt in dieser Formel dreimal abgezogen wird.

**Abschneiden.** Setze $F$ auf $\{Z\ge1\}$ auf null. Auf $\{Z=0\}$
liegt $F$ für große $p$ zwischen 0 und 2. Der mittlere Absolutfehler
ist nach §3.1 und $\mathbb E_y Z=O(1/p)$ höchstens

$$
 \mathbb E_y (Z-1)_+ + O(1/p)\Pr_y(Z\ge1)=O(1/p^2).
$$

Dabei folgt das erste Moment schon aus $\mathbb E_y X_B\le |P|/N$.
Jede von $P$ getroffene Fläche hat überall $Z\ge1$, auch im Fall
$J_B=1$ nach (2). Ihr Gewicht ist jetzt null. Jede freie Fläche hatte
Sollwert 1. Gib jedem Wort den abgeschnittenen Wert geteilt durch $q^2$
als Gewicht. Falls eine Flächensumme über 1 liegt, reduziere Gewichte
dort bis zur Summe 1. Über alle Orientierungen kosten diese Kürzungen
höchstens $O(N/p^2)$, da das mittlere absolute Projektionsdefizit
einschließlich der Überhänge höchstens der mittlere Absolutfehler ist
und Kürzungen keine neuen Überhänge erzeugen.

Es bleiben Gewichte $0\le w_x\le 2/q^2$ mit Last höchstens 1 auf jeder
Fläche, disjunkt von allen Projektionen von $P$, und mit Gesamtmasse

$$
 M=N\,\mathbb E_y F+O(N/p^2)
  =N+\frac N{2p}-|P|+O(N/p^2). \tag{6}
$$

Die zweite Gleichheit folgt durch Mittelung von (4) und (2).
Insbesondere ist der Sollüberschuss nur einmal zu zahlen.

## 5. Von Gewichten zu Wörtern [H]

Bilde einen Hypergraphen mit den $bN$ Flächen als Knoten. Jedes Wort
positiven Gewichts ist eine Kante aus seinen $b$ Flächen. Zwei verschiedene
Knoten liegen gemeinsam in Kanten vom Gesamtgewicht höchstens $2/q$,
denn zwei verschiedene Flächen haben höchstens $q$ gemeinsame Punkte.

**Rundungslemma (Nibble).** Bei fester Kantengröße $b\ge2$,
$O(N)$ Knoten, Knotenlasten höchstens 1 und maximaler gemeinsamer
Last zweier verschiedener Knoten $\delta=o(1)$ gibt es ein Matching
der Größe mindestens $M-o(N)$, wobei $M$ die gesamte Kantenmasse ist.

*Beweis.* Fixiere $0<\eta<1/b$ und $s=1-\eta$. Aktiviere Kanten $e$
unabhängig mit Wahrscheinlichkeit $\eta w_e$. Übernimm alle aktivierten
Kanten ohne aktivierten Nachbarn. Ihre erwartete Zahl ist mindestens
$\eta(1-b\eta)M$ durch die Vereinigungsabschätzung. Lösche alle von
aktivierten Kanten berührten Knoten, auch bei Kollisionen. Jeder Knoten
$v$ überlebt mit Wahrscheinlichkeit $p_v\ge s$. Dünne die Überlebenden
unabhängig mit Beibehaltungswahrscheinlichkeit $s/p_v$ weiter aus.

Für jede Menge $U$ von höchstens $2b$ Knoten beträgt die gemeinsame
Überlebenswahrscheinlichkeit

$$
 s^{|U|}\prod_{e:\,|e\cap U|\ge2}
       (1-\eta w_e)^{1-|e\cap U|}=s^{|U|}+O_b(\delta).
$$

Dies folgt durch Division durch das Produkt der Einzelwahrscheinlichkeiten,
da die beteiligten Kantengewichte zusammen höchstens
$\binom{|U|}2\delta$ sind. Multipliziere die überlebenden Kantengewichte
mit $s^{1-b}$. Die erwartete Gesamtmasse ist nun $sM+o(N)$.

Bedingt auf das Überleben von $v$ hat seine neue Last Erwartungswert
gleich der alten Last bis auf $O_b(\delta)$ und Varianz $O_b(\delta)$.
Für das zweite Moment haben Kantenpaare durch $v$, die noch einen
Knoten teilen, zusammen Produktgewicht höchstens $(b-1)\delta$
(pro erster Kante die übrigen Knoten durchgehen, einschließlich des
Diagonalterms). Für die anderen Paare ist die bedingte Kovarianz der
Überlebensindikatoren nach der Produktformel $O_b(\delta)$.
Daher kostet das Kürzen aller Lasten auf höchstens 1 im Mittel
$O_b(\sqrt\delta)$ je Knoten. Die gemeinsame Last steigt höchstens
um den Faktor $s^{1-b}$.

Nach jeder festen Zahl von Runden ist somit die gemeinsame Last immer
noch $o(1)$, mit gleichmäßigen Fehlern über alle bisherigen Verläufe.
Nach $t$ Runden ist die erwartete Matchinggröße mindestens

$$
 (1-b\eta)(1-s^t)M-o(N).
$$

Für beliebig kleinen gewünschten relativen Verlust wähle erst $\eta$
klein und dann $t$ groß, beides fest vor dem Grenzübergang. Wegen
$M=O(N)$ folgt das Lemma. ∎

Nimm aus dem Matching nötigenfalls nur $\lfloor M\rfloor$ Wörter.
Bei festem $p$ kann der Verlust für große $d$ kleiner als $N/p^2$
gehalten werden. Die neuen Wörter haben paarweise Abstand mindestens
drei und auch von $P$ Abstand mindestens drei. Nach den Streichungen
aus §3.3 ist die Vereinigung geradeneinfach und hat nach (6) Größe
$N+N/(2p)+O(N/p^2)$.

**Wie viele Flächen fehlen?** Vor den Streichungen gilt mit
$V_B=1-g_B$ die Identität

$$
 \#\{\text{von }P\text{ getroffene }B\text{-Flächen}\}
 =N\,\mathbb E_y\left[V_B-(V_B-1)_+\right]
 =N(1-\mathbb E_y F)+O(N/p^2).
$$

Denn $0\le V_B\le Z$ und $V_B>0$ ist nach (3) äquivalent zu $d_B>0$.
Das Matching trifft zusätzlich $M-O(N/p^2)$ Flächen je Orientierung,
die Streichungen kosten höchstens $O(N/p^2)$. Es fehlen insgesamt
$O(N/p^2)$ Flächen.

## 6. Reparatur und Kugelzählung [H]

**Reparatur.** Anfangs hat jeder Dreierschnitt $O(q)$ Wörter. Für
$P$ folgt dies durch Summation von (3) über die dritte Achse mit
(2) und §3.2, für das Matching aus der Schranke eins je Fläche.
Gehe alle anfangs leeren Flächen in fester Reihenfolge durch. Ist eine
$B$-Fläche noch leer, wähle gleichmäßig unter den Wörtern der Fläche,
die die Geradeneinfachheit erhalten. Stoppe vorzeitig, sobald ein
Dreierschnitt mehr als $Kq$ Wörter enthält, mit hinreichend großem
festem $K=K(r)$. Bis dahin gibt es mindestens $q^2-(r-2)Kq\ge q^2/2$
Wahlmöglichkeiten. Jedes verbietende Wort muss in einem der
$r-2$ angrenzenden Dreierschnitte liegen und sperrt nur einen Punkt,
da die Fläche noch leer ist.

Für einen festen $T$-Schnitt und $a=|B\setminus T|$ schneiden höchstens
$q^{1+a}$ Flächen dieser Orientierung den Schnitt. Jede trägt bedingt
auf die Vorgeschichte mit Wahrscheinlichkeit höchstens $2/q^a$ ein
Wort bei, auch wenn übersprungene Schritte und Schritte nach Stopp
als Null gezählt werden. Für die Zunahme $Y$ im Schnitt folgt daher
$\mathbb E\exp(Y)\le\exp(2b(e-1)q)$ durch schrittweises Bedingen.
Wähle $K$ größer als die anfängliche Schranke in Einheiten $q$ plus
$2b(e-1)+1$. Die Stoppwahrscheinlichkeit ist höchstens
$\binom r3 q^{r-3}\exp(-q)<1$ für große $q$. Somit gelingt die
Reparatur mit höchstens $O(N/p^2)$ weiteren Wörtern. Das beweist
die erste Hälfte von (1).

**Kreuzungen.** In jedem ursprünglichen Matching auf einer ausgezeichneten
Fläche liefern die $m$ Wörter $m(m-1)$ verschiedene Kreuzungen, durch
Kombination des ersten Endpunkts eines Wortes mit dem zweiten eines
anderen. Jede Streichung kostet höchstens $2(m-1)$ davon. Die verbliebenen
Kreuzungen haben $h\ge2$. Für die Vereinigung über alle Orientierungen
ziehen wir paarweise Überschneidungen ab. Bei $A\ne B$ gilt

$$
 \Pr_y(J_A=J_B=1)\le \frac1{pq^2}.
$$

Wähle eine Achse in $A\setminus B$. Sie ist für $J_A$ frei, für $J_B$
gibt es bei festen übrigen Symbolen höchstens eine Wahl. Mit (2)
folgt die Schranke. Innerhalb einer Orientierung gibt es keine
Doppelzählung. Insgesamt folgt

$$
 D\ge \#\{y:h(y)\ge2\}
 \ge \frac{bN}{pq}m(m-1)-O(qN/p^2)-O(N/p).
$$

**Genau zwei Treffer.** Schreibe $n_F$ für die endgültige Wortzahl
einer Fläche und $t_F$ für die Zahl der auf dieser Fläche ursprünglich
vorgegebenen und nicht gestrichenen Matchingwörter (null auf allen
anderen Flächen). Pro Orientierung gilt

$$
 \sum_F \big(n_F-1-(t_F-1)_+\big)=O(N/p^2).
$$

Alle Summanden sind nichtnegativ. Die erste Summe $\sum_F(n_F-1)$
ist $\varepsilon$, die zweite liegt zwischen $N(m-1)/(pq)-O(N/p^2)$
und $N(m-1)/(pq)$, da nur Streichungen sie mindern. Auf den ganzen
Zahlen von 1 bis $q$ wächst $n(n-1)$ je Schritt um höchstens $2q$.
Vergleiche $n_F$ mit $\max(1,t_F)$. Über alle Orientierungen folgt

$$
 \sum_y\binom{h(y)}2=\sum_F n_F(n_F-1)
 \le \frac{bN}{pq}m(m-1)+O(qN/p^2).
$$

Die Identität zählt die zwei Kreuzungen jedes Wortpaars im Abstand
zwei. Der Abstand eins ist ausgeschlossen. Zwischen der unteren Schranke
für $\#\{h\ge2\}$ und dieser oberen Schranke liegt $D$. Außerdem
ist $\binom h2-1\ge h-1$ für $h\ge3$. Damit folgt (1) und sogar

$$
 \sum_{h(y)\ge3}(h(y)-1)=O(qN/p^2),\qquad
 \frac{\#\{y:h(y)=2\}}{q\varepsilon}=\frac b2+O(1/p).
$$

Für festes $r$ ist $\varepsilon>0$ bei hinreichend großem $p$ und
danach hinreichend großem $d$. Somit gilt $K_r\ge b/2-O(1/p)$ für
jedes solche $p$, also $K_r\ge b/2$.

**Alle großen Alphabete.** Fixiere nun auch $d\ge3\binom{r-1}3$.
Vergrößere die feine Komponente zu
$\mathbb F_2^d\times\mathbb Z/t\mathbb Z$ und verlange bei jeder
Orientierung zusätzlich, dass die zyklischen Komponenten außerhalb
des Paars Summe null haben. Auch diese Bedingung bestimmt ein
fehlendes Symbol eindeutig. Die Hälften liest man weiter am ersten
Bit ab. Damit gelten §§2–6 unverändert mit $L=2^dt$ und $t\to\infty$
anstelle von $d\to\infty$. Insbesondere wächst $L$ in §3 weiterhin
linear mit der Alphabetgröße bei festem $p$.

Zu beliebigem großem $q$ verwende zunächst
$q_0=p2^d\lfloor q/(p2^d)\rfloor$ Symbole. Im größeren Würfel
bleibt die Geradeneinfachheit erhalten und jeder Dreierschnitt enthält
weiterhin $O(q)$ Wörter (beim ersten Reparaturdurchgang wurde die
Stoppschwelle eingehalten). Pro Orientierung fehlen höchstens
$q^{r-2}-q_0^{r-2}=O_{r,p,d}(q^{r-3})$ Flächen. Wiederhole die Reparatur
mit entsprechend erhöhter Stoppschwelle. Der Überschuss ändert sich
um $o(N)$ bei festem $r,p,d$, und $D$ nimmt nicht ab. Auch die Zahl
der Punkte mit genau zwei Treffern fällt um höchstens $o(qN)$, denn
jedes ergänzte Wort berührt nur $1+r(q-1)$ Punkte. Wegen $q_0/q\to1$
folgt $\liminf_q\kappa_r(q)\ge b/2-O(1/p)$, und $p$ darf beliebig
groß gewählt werden. ∎

**[O] Reichweite.** Das Argument benötigt großes Alphabet bei festem
$r$. Schon die Anzahl der reservierten Bits hängt von $r$ ab. Es
liefert kein Fensterarray in Länge $q+2$. Offen bleiben der genaue
Grenzwert der normierten Hierarchie und Lemma Z selbst.

## 7. Kontrollrechnungen [R]

Aufruf aus dem Repository mit Bash, Python ab 3.10 und NumPy

    bash scripts/fernziel/lemma_z_kappa_r_astra/run_all.sh

[Prüfer](../../scripts/fernziel/lemma_z_kappa_r_astra/check.py) und
[Referenzausgabe](../../scripts/fernziel/lemma_z_kappa_r_astra/reference.txt).
Das Skript vergleicht seine Ausgabe mit der Referenz. Lauf
LEMMA-Z-KAPPA-R-ASTRA am 30.12.2026, Theorie R3, keine CA-Tabellenzelle,
kein Suchlauf. Python 3.12.14, NumPy 2.3.5, AMD EPYC 9V74, ein Prozess.
Referenzlauf 8,15 s, Wiederholungen 7,42 s und 9,39 s.

* **Hälften.** Für $r=4,5,6,8,12$ je ein Satz feiner Symbole pro
  Tripel (Seed 449), mit zwei zusätzlichen Bits pro Achse. Geprüft
  werden alle Gleichungen, die komplementären Hälften und die erneute
  Ergänzung nach Löschen einer Achse. Bei $r=12$ werden dafür je
  Paar zwei Löschungen geprüft, sonst alle.
* **Rundung.** Auf fünf gewichteten Dreierkanten an sechs Knoten
  werden für $\eta=1/5$ alle 2048 Ausgänge der Aktivierungen und
  Zusatzlöschungen mit rationalen Wahrscheinlichkeiten durchlaufen.
  Die Produktformel aus §5 stimmt für alle 64 Knotenmengen. Die
  erwartete Zahl übernommener Kanten ist $33131/135000$.
* **Vollrechnung auf einem Würfel.** Bei $r=4$, $p=5$, $d=3$ werden
  die ausgezeichneten Flächen durch direktes Testen der Bitgleichungen
  ermittelt, die Matchings mit Seed 387 festgelegt. Für alle 960
  Vorgaben wird (3) über Wortprojektionen geprüft. Auf allen
  $40^4$ Punkten wird (5) ganzzahlig mit Nenner $40^2$ ausgewertet.
  Alle sechs Randverteilungen stimmen exakt. Die vorzeichenbehaftete
  Masse ist $1600+160-960=800$. Nach Abschneiden bleiben
  $10720503/16000$, hier ohne weitere Kürzungen.
* **Endliche Ergänzung.** Als separate Funktionskontrolle wählt der
  Prüfer Wörter gierig auf dem positiven Träger und repariert in
  lexikographischer Reihenfolge. Von 960 Vorgaben bleiben 926, hinzu
  kommen 737 gepackte und 1143 Reparaturwörter. Geprüft werden alle
  Geraden- und Flächenbedingungen, 16 962 verschiedene verbliebene
  Kreuzungen, die Paaridentität und das vollständige Histogramm von
  $h$. Es ergeben sich $\varepsilon=1206$ und $D=76855$.
  Diese gierige Ergänzung hat keine asymptotische Garantie. Der
  Existenzbeweis verwendet dafür das Rundungslemma und die zufällige
  Reparatur.

Die Kontrollen prüfen einzelne Identitäten und Beispiele. Die
Grenzübergänge und die Existenz der gleichzeitigen Wahl in §3 sind
Handbeweise. Eine unabhängige Gegenlese steht aus.
