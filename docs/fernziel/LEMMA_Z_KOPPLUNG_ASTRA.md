Außerhalb der Stufen, ungeprüft, kein Status.

# Lemma Z · Ein zusätzliches Symbol und die Ordnung der additiven Gruppe

Astra · Basis main `d997fff` · [H] Handbeweis C ohne Fremdgegenlese · [R] exakte Rechnung · [Ü] übernommen · [O] offen.

## Ergebnis zuerst

**[H] Gegenbeispielmechanismus (c).** Ist $p-1$ eine Primzahlpotenz, so
gibt es bei **Länge und Alphabetgröße p** eine blockierende Schicht T mit
Mindestabstand zwei, $Q=p^{p-2}$, $c=|T|-Q$ und Matchingzahl M mit

$$
 \frac{pc}{Q}=2+O(1/p),\qquad
 \frac{M}{pc}\ge \frac{1-e^{-2}}4-o(1)\quad (0.21616\ldots).
$$

**[H] Additive Kopplung.** Ist $p-1$ eine Zweierpotenz, so kommt in jeder
Zweier-Eingabescheibe eine Addition der Ordnung $p-1$ bis auf $O(1/p)$
Anteil zum Vorschein. Trotzdem hat **jeder** aus T gewählte Graph für
**jede** Wahl der beiden Ausgaben, **jede** koordinatenweise Benennung
in $\mathbb Z/p$ und **jedes** Paar verschiedener Eingaben im gemischten
Rechtecktest Fehler mindestens $1/2-O(1/p)$, sogar je Ausgabekanal.
Der Vier-Werte-Test auf jeder Menge von mindestens zwei Eingaben scheitert
mit Wahrscheinlichkeit mindestens $1/8-O(1/p)$. Die Schranken gelten
bei beliebig fixiertem Rest. Für primes p ist $\mathbb Z/p=\mathbb F_p$.

**[H] Teilantwort zu (b).** Für ein gemeinsames abelsches Gruppenmodell
beider Ausgaben mit homomorphen Einzelbeiträgen auf je $p-O(1)$ alten
Symbolen erzwingen die Projektionen bei kleinem Fehler Gruppenordnung p
oder $p-1$. Im zweiten Fall muss die Gruppe bei primem $p>2$ elementar
abelsch von Zweierpotenzordnung sein. Genau diesen Fall realisiert der Bau.

**Reichweite.** Für allgemeine Alphabetgrößen liefert $p=2^h+1$ unbedingt
eine unendliche Folge. Für **Primzahlen** sind das die Fermat-Primzahlen.
Die Beispiele umfassen insbesondere 17, 257 und 65537. Ob es unendlich
viele Fermat-Primzahlen gibt, ist offen. Eine asymptotische Widerlegung
von $(\mathrm{St}^*)_p$ über Primzahlen wird daher **nicht** behauptet.
Umgekehrt würde schon $M=o(pc)$ für alle großen Primzahlen im Fenster
mit einem festen $K>2$ die Endlichkeit der Fermat-Primzahlen beweisen.

| Aussage | Beleg |
|---|---|
| Blockierung, Größe und Matching | [H] §§1–2, [R] 5 und 17 |
| Fehler unabhängig von Graph und Namen | [H] §3, [R] Schranken §6 |
| Ordnungsalternative mit genauer Modellannahme | [H] §4 |
| Konsequenz für die punktweise Route A | [H/Ü] §5 |
| Beliebige große Primzahlen, Einbettung in ein Gesamtarray | [O] §5 |

## 1. Bau und Überschuss [H]

Wie bei [Dot §§0, 10–11](LEMMA_Z_SYMBOLTRANSPORT_DOT.md) trifft T jede
Fläche mit zwei freien Koordinaten. Konflikte sind Paare im Hammingabstand
eins oder zwei. Wir benutzen p zunächst als ganze Zahl, $n=p-1\ge4$ eine
Primzahlpotenz, $F=\mathbb F_n$. Alphabet $F\cup\{*\}$, Achsen
$F\cup\{\infty\}$. Für $t\in F$ setze

$$
 v_i(t)=(t,it),\quad v_i(*)=(0,1)\quad(i\in F),\qquad
 v_\infty(t)=(0,t),\quad v_\infty(*)=(1,0).
$$

Nimm **alle** Wörter mit $\sum_i v_i(x_i)=0$ in $F^2$.
Jede Spalte ist injektiv, da der Sonderbeitrag außerhalb ihrer gewöhnlichen
Geraden liegt. Somit gibt es keinen Abstand eins. Für zwei freigelassene
Achsen gibt es genau eine Lösung mit beiden Symbolen in F, da die beiden
Richtungen unabhängig sind. Damit ist T blockierend. Jede Fläche hat
höchstens drei Punkte, denn zusätzlich kann es höchstens je eine Lösung
mit Stern in der ersten bzw. zweiten freien Achse geben.

Für eine feste Menge von $j\ge2$ gewöhnlich besetzten Achsen gibt es
$n^{j-2}$ Lösungen. Die Summe aller Sonderbeiträge ist $(1,0)$, weil
$n=0$ in F. Das reine Sternwort fällt aus. Bei nur einer gewöhnlichen
Achse funktionieren genau $\infty$ mit Wert 0 und die endliche Achse
$-1$ mit Wert $-1$. Somit

$$
 |T|=2+\sum_{j=2}^p {p\choose j}n^{j-2}
     =2+\frac{p^p-1-pn}{n^2}.
$$

Division durch Q liefert $|T|/Q=(p/n)^2+O(1/Q)$.
Insbesondere gilt das Fenster $\eta Q/p^3\le c\le KQ/p$ für beliebige
feste $\eta>0$, $K>2$ und genügend große p dieser Bauart.

## 2. Matching ohne Abstand eins [H]

Betrachte alle Wörter in T mit gewöhnlichem $x_\infty$ und mindestens
einer endlichen Achse mit Wert 0 oder Stern. Wähle die erste solche
Achse in einer festen Ordnung. Tausche dort 0 und Stern und korrigiere
$x_\infty$ um $-1$ beim Einfügen bzw. $+1$ beim Entfernen des Sterns.
Die Summe bleibt null, die erste geeignete Achse bleibt dieselbe.
Das ist eine fixpunktfreie Involution in Abstand zwei.

Mit Stern bei $\infty$ gibt es höchstens $3p^{p-3}$ Wörter, indem man
zwei endliche Achsen freilässt. Bei gewöhnlichem $x_\infty$ und ohne
geeignete Achse gibt es höchstens $(p-2)^{p-2}$ Wörter, da nach Wahl
von $p-2$ endlichen Nichtnullwerten die übrigen beiden gewöhnlichen
Symbole eindeutig sind. Also

$$
 2M\ge |T|-3Q/p-(p-2)^{p-2}\ge Q-3Q/p-(p-2)^{p-2}. \tag{1}
$$

Das gibt die angekündigte Konstante. Zusätzlich hat T Abstand mindestens
M (gezählt als $|T\setminus P|$) von jedem Code P mit Mindestabstand
drei, unabhängig von Linearität oder Benennung. Schon innerhalb einer
Familie mit einer fixierten Achse bleiben alle Matchingkanten erhalten,
die diese Achse nicht ändern. Im Mittel über die fixierte Achse ist
dies der Anteil $1-2/p$.

## 3. Gemischter Test trotz fast exakter kleiner Gruppe [H]

Seien a,b die Ausgaben, i,j zwei andere Achsen. Fixiere alle übrigen
Eingaben beliebig. Wähle für jedes Eingabewort irgendein Ausgabepaar aus
T. Wenn beide Eingaben $x,y$ auf i,j gewöhnlich sind, ist das eindeutige
gewöhnliche Ausgabepaar eine affine Funktion über F. Jeder der beiden
Kanäle hat die Form

$$
 g(x,y)=C+A x+B y,\qquad A,B\ne0,
$$

denn keine Eingaberichtung ist parallel zu einer Ausgaberichtung.
Auf dem $n\times n$-Quadrat gibt es höchstens $2n+1$ Stellen, an denen
die Auswahl abweichen kann. Für festes x und genau einen Ausgabestern
löst man nach y und dem übrigen gewöhnlichen Ausgabesymbol auf, also
höchstens zwei Stellen je Zeile. Für zwei Ausgabesterne löst man nach
x und y auf, also insgesamt höchstens eine Stelle. Unter Einbezug von
Sterneingaben ist der Anteil außerhalb des gewöhnlichen Modells höchstens
$(p^2-n^2+2n+1)/p^2$. Bei Wahl der gewöhnlichen Ausgaben ist der Fehler
auf dem alten Quadrat sogar null. Die Randrichtungen sind alle vorhanden.

### 3.1 Ein Fehler, der jede Umbenennung übersteht

Nun $n=2^h\ge16$. Benenne die Symbole jeder Achse beliebig bijektiv
in $\mathbb Z/p$. Eingabenamen ändern die gleichverteilte Rechteckprobe
nicht. Schreibe f für einen benannten Ausgabekanal. Verwirf eine gewöhnliche
Zeile, die die mögliche Doppelsternstelle enthält (sonst eine beliebige).
Wähle verschiedene verbliebene Zeilen $x,x'$. Die Spaltenverschiebung

$$
 y\mapsto y+t,\qquad t=B^{-1}A(x'-x)\ne0
$$

zerlegt F in $n/2$ Paare. Wegen Charakteristik zwei vertauscht sie die
beiden gewöhnlichen Ausgabewerte der Zeilen. Höchstens vier Paare werden
durch abweichende Ausgabewahlen beschädigt. Auf mindestens $h_0=n/2-4$
disjunkten Paaren nimmt $D(y)=f(x',y)-f(x,y)$ also entgegengesetzte
Nichtnullwerte an. Diese sind verschieden, da p ungerade ist.

Auf allen p Spalten zusammen kommt daher jeder Wert höchstens $p-h_0$
Mal vor. Die Summe der quadrierten Häufigkeiten ist höchstens
$(p-h_0)^2+h_0^2$ (Konzentration bis zur Obergrenze). Ein Rechteck
scheitert genau bei $D(y)\ne D(y')$. Mit unabhängiger Ziehung einschließlich
Wiederholungen folgt

$$
 \rho_{ij}\ge R_p:=
 \frac{(n-1)(n-2)\,2h_0(p-h_0)}{p^4}
 =\tfrac12-O(1/p). \tag{2}
$$

Das gilt kanalweise und somit für den Paarwert. Für die gewöhnliche
Graphwahl kann man alle n Zeilen und $h_0=n/2$ benutzen.

### 3.2 Vier Werte, affine Blätter und lokale Namen

Auf einem beliebigen Block von $m\ge2$ Eingaben bei festem Rest sei
$\rho_m$ die Fehlerquote von $\Delta_s\Delta_t f(z)=0$ für unabhängige
gleichverteilte z,s,t im Block und $\Delta_s f(z)=f(z+s)-f(z)$.
Für feste Schritte a,b zerlege $a=u+(a-u)$, $b=v+(b-v)$ mit unabhängigen
gleichverteilten u,v. Zweimaliges Teleskopieren liefert vier Differenzen
mit Schritt aus $\{u,a-u\}$ und $\{v,b-v\}$, jeweils am entsprechend
verschobenen z. Jedes Schrittpaar ist gleichverteilt und unabhängig,
der Startpunkt bedingt auf u,v gleichverteilt. Daher ist der Fehler für
a,b bei zufälligem z höchstens $4\rho_m$. Mitteln über Einzelschritte
auf i,j ergibt

$$
 \rho_m\ge R_p/4,\qquad d_m\ge R_p/4. \tag{3}
$$

Die zweite Ungleichung folgt direkt aus (2), da eine affine Approximation
jedes Rechteck erfüllt und jede der vier Ecken höchstens ihren relativen
Abstand kostet. Für prime p ist dies genau der lokale Abstand aus
[Astra §12](LEMMA_Z_ALLGEMEIN2_ASTRA.md). Sogar ein separables Modell in
den gewählten Namen erfüllt jedes gemischte Rechteck. Namen und Ausgaben
dürfen **pro Schnitt** neu gewählt werden. Insbesondere kostet jede lokale
affin-isotope MDS-Wahl auf mindestens vier Restachsen mindestens
$R_p/4$ der dortigen Graphgröße an Punkten außerhalb des Blatts.
Damit ist die Eingangsvoraussetzung von V und S hier tatsächlich teuer.

## 4. Welche kleinere Gruppe kann überleben? [H]

Eine genaue Fassung für ein gemeinsames Modell beider Kanäle. Sei p prim
und G eine endliche abelsche Gruppe der Ordnung $2\le n\le p$.
Wähle auf jeder Achse n alte Symbole und identifiziere sie bijektiv mit G.
Auf den $n^{p-2}$ alten Eingabewörtern sei bis auf Anteil $\delta$ ein
Graph aus T durch das Modell

$$
 f(x)=b+\sum_i A_i(x_i)\in G^2,\qquad A_i:G\to G^2
 \text{ Homomorphismen}
$$

gegeben. Ausgabesterne zählen als Fehler. Falls

$$
 \delta+c/n^{p-2}<1/2, \tag{4}
$$

dann ist $n=p$ oder $n=p-1$, und G ist elementar abelsch.

**Beweis.** Projiziere den Modellgraphen durch Weglassen beliebiger
zwei der p Achsen. Seine Projektion ist ein affiner Homomorphismus
zwischen gleich großen Gruppen. Bei Nichtinjektivität hat sie höchstens
$n^{p-2}/2$ Bilder. Die mit T übereinstimmenden Modellpunkte erzeugten
dann mindestens $(1/2-\delta)n^{p-2}$ Wiederholungen in dieser Projektion.
Jede Projektion von T hat wegen der Blockierung genau c Wiederholungen
über die erste Besetzung hinaus. Widerspruch zu (4).

Ergänze die $A_i$ um die beiden negativen Achseneinbettungen für die
Ausgaben. Je zwei der p Spalten bilden also zusammen einen Isomorphismus
$G^2\to G^2$, da ein Kernvektor sonst einen Unterschied zweier Modellwörter
auf höchstens zwei Achsen gäbe. Für jeden Primteiler $\ell$ von n sei
$H=G[\ell]$ die Untergruppe der von $\ell$ annullierten Elemente.
Auf H sind die p Bilder in $H^2$ injektiv und außerhalb der Null disjunkt.
Somit $p(|H|-1)\le |H|^2-1$, also $p-1\le |H|\le n\le p$.
Eine echte Untergruppe hätte Größe höchstens $p/2$. Daher $H=G$ und
die Behauptung folgt.

Für $n=p-O(1)$ ist $c/n^{p-2}=O(1/p)$ im Fenster. Bei ungeradem primem p
muss $n=p-1$ also eine Zweierpotenz sein, und deren Exponent selbst
eine Zweierpotenz (sonst faktorisiert $2^h+1$ über einen ungeraden Teiler
von h größer eins). Umgekehrt realisiert §1 auf dem alten Würfel genau
dieses Modell mit $\delta=0$ bei gewöhnlicher Graphwahl. Die Aussage
setzt gemeinsame Homomorphismen voraus. Aus einem kleinen Assoziator
allein sind diese nicht hergeleitet.

## 5. Reichweite für Lemma Z [H/Ü/O]

[Ü] [Opus §1.1](LEMMA_Z_BESTANDSAUFNAHME_OPUS.md) trennt die punktweise
Fassung für allgemeine q von der Primzahlfassung. Für Route A müssen
$\theta C+C/(2K)+\eta/2<1/2$ gelten.

[H] Für jedes feste $C\ge3$ folgt $K>C$ und $\theta<1/(2C)\le1/6$.
Damit **scheitert die punktweise Schichtenforderung dieser Route für
allgemeine Alphabetgrößen**, sogar bei Mindestabstand zwei, an der
unendlichen Folge $p=2^h+1$. Für die Primzahlfassung und etwa $C\ge4$,
$\eta\le1$ erzwingt bereits das Beispiel 65537 eine Schwelle oberhalb
65537. Das gilt auch bei den Beispielkonstanten $K=4C$, $\eta=1/8$,
$\theta<5/(16C)$.

[O] Für einen asymptotischen Widerspruch über Primzahlen auf diesem Weg
bräuchte man unendlich viele Fermat-Primzahlen oder einen anderen Bau.
Die Schranke (4) erklärt, weshalb das bloße Ersetzen des kleinen Körpers
durch eine beliebige abelsche Gruppe mit homomorphen Beiträgen nicht
ausreicht. Das engere Fenster $K\le2$ wird vom Bau nicht erreicht.
Die Schichten sind isoliert konstruiert. Dass viele davon gleichzeitig
in einem Gesamtarray auftreten, ist offen. Insbesondere wird weder die
gemittelte Route A noch Lemma Z selbst widerlegt.

## 6. Reproduktion [R]

Aus dem Repo, Python 3.10+ und Bash, keine Zufallswahl:

    bash scripts/fernziel/lemma_z_kopplung_astra/run_all.sh

Das Skript vergleicht mit `reference.txt`. Bei 5 vollständige Punkt- und
Flächenprüfung über $\mathbb F_4$, 196 Punkte, 68 explizite Matchingpaare.
Für den gewöhnlichen Graphen mit Ausgaben 3 und $\infty$ scheitern im
Kanal 3 bei Eingaben 0,1 genau 1260 von 3125 Rechtecken für jede der
120 Ausgabebenennungen. Bei 17 werden alle Richtungspaare und Syndrome
über $\mathbb F_{16}$ geprüft. Eine dynamische Zählung nach Teilsummen
liefert 3 231 407 272 993 502 986 Punkte und 1 315 399 484 998 561 808
Paare der Involution. Keine Maximalaussage für das Matching.

Ganzzahlige Auswertung der Formeln, auf sechs Stellen abgerundet.
Die zweite Spalte ist der Quotient, die letzten beiden sind Untergrenzen
aus der schwächeren rechten Seite von (1) bzw. (2).

| p | pc/Q | M/(pc) | Rechteckfehler |
|---:|---:|---:|---:|
|17|2.191406|0.152995|0.261491|
|257|2.011734|0.211740|0.489716|
|65537|2.000045|0.216148|0.499961|

Bei 257 und 65537 werden nur Formeln und Primzahleigenschaft geprüft.
