# Lemma Z · Punkthäufung und Gitter am Rand 4

## Ergebnis zuerst

**[H] Teilausschluss.** Fast alle der $(2+o(1))B$ leeren Geraden
mit zwei schweren Flächen müssen an Gittern beliebiger fester Größe
teilnehmen. An jeder Ecke müssen sich unbeschränkt viele **achsdisjunkte**
Wege der Länge zwei aus schweren Flächen finden lassen. Die zwei
Gittergeraden müssen dabei selbst mit ihren je beiden Nachbarn
mitgenommen werden können. Eine Häufung um beschränkt viele gemeinsame
Nachbarachsen scheidet aus, selbst mit wechselnden Achsen von Punkt zu
Punkt. Die Aussage bleibt nach beliebigem Ausdünnen auf $\Omega(B)$
Geraden erhalten. §2 gibt die Zählung und §3 die Quantoren.

**[H] Modell.** Mit Zusatzsymbolen und überlagerten Kopien gelingt die
Häufung aus [Rand 4, §3](LEMMA_Z_RAND4_ASTRA.md) für jede große
Teilfamilie, mit echten Wörtern, Abstand zwei, Halbflächen und lokal
gerichteten Oktaedern. Der Kern hat Größe $\sim B/(2\log q)$, der
Logarithmus darf beliebig langsam divergieren. Eine Ergänzung erreicht
$B+4Q$ und deckt einen Anteil $1-o(1)$ aller Flächen, erhält die
Häufung und die Pfeile auf den sechs Achsen. Dabei geht die lokale
Trefferkontrolle außerhalb dieser Achsen verloren. Schon der Kern
verletzt das zweite Treffermoment um einen divergierenden Faktor.
Das lässt sich durch Hinzufügen von Wörtern nicht reparieren.

**[O]** Die Modellhäufung sitzt gerade auf den ausgeschlossenen
gemeinsamen Nachbarn. Die Anzahl der relevanten Geraden bleibt um
einen divergierenden Faktor zu klein. Weder ein festes $c>0$ noch
eine blockierende Folge bei 4 folgt. Die relative Deckung allein
ist ein schwaches Ziel, das schon die Grundmenge in §6 erreicht.

Astra · LEMMA-Z-HAEUFUNG · Basis main 4c9905d · [H] Handbeweis C,
Gegenlese offen · [R] endliche Rechnung · [Ü] übernommener Eingang ·
[O] offen.

## 1. Eingänge [Ü]

Wie in [Rand 4, §§1–3](LEMMA_Z_RAND4_ASTRA.md) sei $n=q+2$,
$B=q^q$, $Q=B/q^2$, $S\subseteq[q]^n$ geradeneinfach und
flächenblockierend, $|S|=B+(4+o(1))Q$. Schwer bedeutet
$0{,}49q\le m_F=|S\cap F|\le0{,}51q$. Schreibe $h(y)$ für die
Zahl der Wörter im abgeschlossenen Einheitsball, $s_L$ für die Zahl
schwerer Flächen durch $L$. Wir verwenden

$$
 \sum_{h\ge3} h^2=o(qB),\qquad
 \sum_{s_L\ge3}s_L=o(B).
$$

Behalte wie dort in §2 nur schwere Flächen mit mindestens $q/3$
besetzten Geraden vom Grad höchstens zwei in jeder Richtung.
Es entfallen $o(B/q)$ Flächen. Für den verbleibenden Grad $a_L$
gilt nach der Abschätzung im Anschluss an (1) dort

$$
 \sum_{a_L\ge3}a_L^2=o(B).                                      \tag{1}
$$

Für $3\le a_L<12$ genügt die erste Gradschranke.
Entferne aus den $\sim2B$ leeren Geraden mit $s_L=2$ alle, denen
eine Fläche abhanden kam. Das kostet $o(B)$ Geraden. Sei $M$ eine
beliebige Teilfamilie der übrigen mit $|M|=\Omega(B)$.
Für $W(y)=|\{L\in M:y\in L\}|$ gibt es nach (6) dort eine gemeinsame
Menge $A$ mit

$$
 |A|=o(qB),\qquad \sum_A W^2=\omega(qB),\qquad \sum_y W=q|M|.
                                                               \tag{2}
$$

## 2. Wie viele verschiedene Nachbarn? [H]

Am Punkt $y$ bilde den Graphen der behaltenen Flächen auf den Achsen.
Jede Gerade aus $M$ durch $y$ liefert einen Weg mit ihrer Richtung
als Mitte und ihren beiden Nachbarn als Enden. Ein Weg heißt hier
erklärt, wenn mindestens eine Endrichtung eine besetzte Gerade mit
ursprünglichem Grad höchstens $K$ hat. $K$ ist zunächst fest.
Es gibt höchstens $Kh(y)$ erklärte Wege, da $y\notin S$ an jeder
betrachteten Inzidenz gilt.

Sei $C_y$ die Anzahl ungeordneter Paare verschiedener Wege mit
gemeinsamer Achse. Achse $i$ wird höchstens $1+a_{L_i(y)}$ Mal
benutzt und bei Grad null gar nicht. Also

$$
 C_y\le \sum_{i\text{ benutzt}} \binom{1+a_{L_i(y)}}2
 \le 9W(y)+ \sum_{i:a_{L_i(y)}\ge3}a_{L_i(y)}^2 .          \tag{3}
$$

Es gibt höchstens $3W$ benutzte Achsen. Nach (1) und (2) ist $\sum_y C_y=O(qB)$.
Insbesondere kann auf $A$ keine beschränkte Zahl von Achsen alle
bis auf $O(1+h)$ Wege treffen, denn deren Gesamtzahl im Quadrat
wäre dort summierbar mit $O(qB)$ nach (1) und $\sum_A h^2=o(qB)$.

Genauer sei $P=\sum_y\binom{W(y)}2=\omega(qB)$. Wähle gleichverteilt
eines dieser Paare samt seinem Punkt. Mit Wahrscheinlichkeit $1-o(1)$
gilt gleichzeitig

$$
 W\to\infty,\qquad h=o(W),\qquad C_y=o(W^2).
$$

Das sind Aussagen in Wahrscheinlichkeit. Beschränktes $W$ kostet
$O(qB)$ Paare, $h\ge\epsilon W$ bei $W>2/\epsilon$ kostet
$o_\epsilon(qB)$, und für $C_y$ reicht (3).
Die beiden gezogenen Wege können mit Wahrscheinlichkeit $1-o(1)$
zu **beliebig vielen fest vorgegebenen** paarweise achsdisjunkten,
unerklärten Wegen ergänzt werden. Denn ziehe insgesamt $b$ verschiedene
Wege am selben Punkt gleichverteilt ohne Zurücklegen. Die Fehlerchance
ist höchstens $bKh/W+\binom b2 C_y/\binom W2$, abgeschnitten bei eins.
Das gilt auch bei Ziehung nur über $A$ mit eigener Normierung nach (2).
Für jede feste Zahl $b$ darf man auch $K=b$ nehmen.

## 3. Von Punkten zu ganzen Gittern [H]

Für jede Koordinatenfläche $F$ seien $u_F,v_F$ die Zahlen der Geraden
aus $M$ in ihren beiden Richtungen. Dann

$$
 P=\sum_F u_Fv_F,\qquad \sum_F(u_F+v_F)=(n-1)|M|.                 \tag{4}
$$

Jedes Paar aus §2 hat genau eine aufspannende Fläche, und in ihr
schneiden sich alle Querpaare. Flächen mit $\min(u_F,v_F)<b$
kosten höchstens $b(n-1)|M|=o(P)$ Paare. Ziehe eine Fläche mit
Gewicht $u_Fv_F$ und darin je $b$ Geraden beider Richtungen ohne
Zurücklegen, mit zufälliger Reihenfolge. Jede der $b^2$ Ecken hat
bis auf den verworfenen Anteil die Verteilung aus §2. Mit
Wahrscheinlichkeit $1-o(1)$ sind also **alle** Ecken gut. Die
Ergänzungen um weitere Wege dürfen von der Ecke abhängen. Die
Nachbarn einer Gittergeraden selbst sind auf ihrer ganzen Länge
fest. Insbesondere sind die Achsenmengen beider Geradenfamilien
einschließlich aller ihrer Nachbarn disjunkt voneinander. Die
Gitterfläche ist nicht schwer, denn sonst wären die beiden
Mittelachsen benachbart ($s_L=a_L=2$).

Damit ist auch ein zufälliges Ausgangspaar bis auf Anteil $o(1)$
in so einem Gitter enthalten, durch Wahl der jeweils ersten Geraden.
Sogar fast jede Gerade aus $M$ gehört für festes $b$ zu solchen
Gittern an $\omega(q)$ verschiedenen Paaren mit Quergeraden.
Sonst hätten auf einer Teilfolge $\Omega(B)$ Geraden höchstens
$Dq$ solche Partner für festes $D$. Wiederhole §§1–3 nur für diese
Geraden. Ihre internen guten Paare zählen $\omega(qB)$, jedes
bleibt in $M$ gut, Widerspruch. Dasselbe Argument gibt für fast
jede Gerade $\omega(1)$ verschiedene Gitterflächen und Eckpunkte,
da pro Fläche bzw. Punkt höchstens $q+1$ Partner möglich sind.
Die Aussage über $A$ aus §2 verlangt nicht, dass ganze Gitter in
der ursprünglichen spektralen Menge $A$ liegen.

[O] Die Lücke in diesem Test ist präzise. (1) bezahlt gemeinsame
Achsen. Bei disjunkten Wegen kann (3) sogar mit $C_y=0$ erfüllt
sein. Auf einer Gitterfläche kann ein einziges blockierendes Wort
außerhalb aller gewählten Zeilen und Spalten liegen. Die Kopplung
an weiteren Punkten müsste auch diesen Fall belasten.
## 4. Ein Modell mit vielen gemeinsamen Nachbarn [H]

Setze $q=s^5$, $t=s^3$, $m=q-t$ für Zweierpotenzen $s\to\infty$.
Es gibt $m$ gewöhnliche Buchstaben und $t$ Zusatzsymbole aus
$\mathbb Z/t$. Reserviere in allen möglichen Weisen genau $t$
Positionen für Zusatzsymbole und belege sie beliebig damit. Das
gibt $L=\binom nt t^t$ Schichten. In jeder Schicht bleiben $m+2$
Positionen in natürlicher Reihenfolge.

**Wörter in den Schichten.** Verwende [Rand 4, §4](LEMMA_Z_RAND4_ASTRA.md)
[Ü] auf den gewöhnlichen Positionen mit Gruppengröße $r=s^3(s+1)$, also $m/r=s-1$.
Dort werden nur $r\mid m$, $r\to\infty$ und $r=o(m)$ benötigt.
Ein Knoten ist eine freie Position mit allen gewöhnlichen Buchstaben
außerhalb, einem davon doppelt. Es gibt
$M_0=(m+2)\binom{m+1}2 m!$ Knoten. Die Vorzeichenwahl markiert
die Hälfte, auf einer durchschnittlichen Permutationsfläche je
Richtung $m/2$ mit mittlerem absolutem Fehler $o(m)$. Als Kanten
dienen Wörter mit zwei verschiedenen Doppelbuchstaben derselben
Gruppe, deren vier Knoten markiert sind. Nach der Gradkürzung
dort sind die Grade höchstens $D=(r-1)/8$, ihre Summe ist
$(1-o(1))DM_0/2$, die Codegrade sind höchstens eins.

Wir brauchen $t$ kantendisjunkte Matchings, jedes mit
$(1-o(1))M_0/8$ Kanten. Entferne nach jedem Schritt nur die
verwendeten Kanten und wende das [Rundungslemma, §5](LEMMA_Z_KAPPA_R_ASTRA.md)
[Ü] mit Gewicht $1/D$ erneut an. Vor jedem Schritt sind höchstens
$t=o(D)$ Kanten je Knoten verloren. Die Fehlerschranke ist
gleichmäßig, denn auch eine Folge jeweils schlechtester Schritte
erfüllt die Voraussetzungen des Lemmas.

Benutze das Matching mit Index gleich der Summe der Zusatzsymbole
modulo $t$. Ändert man nur ein Zusatzsymbol, wechselt das Matching
und dasselbe gewöhnliche Wort kann nicht wieder auftreten.
Ein Wechsel zwischen den Alphabeten ändert die Zahl der Zusatzstellen.
Innerhalb einer Schicht gilt Abstand mindestens zwei nach Rand 4.
Damit hat die Vereinigung $S_0$ Mindestabstand mindestens zwei und
Größe $\sim M/8$ mit $M=LM_0$.

**Auszeichnungen.** Eine Fläche ist ausgezeichnet, wenn der feste
Teil genau $t$ Zusatzstellen und alle gewöhnlichen Buchstaben je
einmal hat. Sie enthält nur Wörter ihrer Schicht. Die $M$ Knoten
sind jetzt ganze $q$-Geraden mit festem Schichtrest. Jeder liegt
in zwei ausgezeichneten Flächen, jede solche Fläche enthält $2m$
Knoten. Also gibt es $M/m$ ausgezeichnete Flächen, fast alle mit
$(1/2+o(1))q$ Wörtern. Jede andere Fläche enthält höchstens
$2t$ Wörter. Bei $t$ festen Zusatzstellen fehlt dann ein gewöhnlicher
Buchstabe, der auf einer der beiden freien Stellen stehen muss,
also gibt es höchstens zwei Wörter. Bei weniger Zusatzstellen muss
eine freie Stelle ein Zusatzsymbol tragen, was höchstens $2t$
Geraden ergibt. Mehr als $t$ sind unmöglich.

Ein ausgezeichneter Dreierschnitt hat im festen Teil die $t$
Zusatzstellen und $m-1$ verschiedene gewöhnliche Buchstaben.
Hier gilt die gesamte lokale Rechnung aus Rand 4, §4 [Ü].
Die drei freien Symbole eines gleichverteilten Punktes sind mit
Wahrscheinlichkeit $1-o(1)$ gewöhnlich, und die Gruppenkollisionen
kosten $O(r/m)$. Die Verluste durch fehlende Matchingknoten sind
gleichmäßig $o(1)$. Somit hat fast jeder solche Schnitt
$(3/2+o(1))q$ Wörter und je Orientierung $q-o(q)$ einfach
blockierte Flächen. An fast jeder Punkt-Schnitt-Inzidenz entstehen
die acht Tripel der drei Doppelpaare und die gerichteten Viererkreise
zwischen ihnen. An den sechs umgestellten Punkten mit zwei
Doppelpaaren ist eine Änderung einer Zusatzstelle zu einem anderen
Zusatzsymbol harmlos, da die beiden Doppelbuchstaben verschiedenen
Gruppen angehören. Die Aussage bezieht sich auf ausgezeichnete
Tripel und den lokalen Test, nicht auf eine Zerlegung aller Achsen
am zufälligen Raumpunkt.

**Die Häufung.** Setze auf einer Knotengeraden ein Zusatzsymbol
ein. Die Menge $A_0$ aller so erhaltenen Punkte hat genau

$$
 |A_0|=Mt/(t+1),
$$

denn jede der $t+1$ Zusatzstellen kann freigelassen werden. Alle
diese Wege haben dieselben beiden Enden, die Positionen des
doppelten gewöhnlichen Buchstabens. Deren Geraden sind leer,
denn sie lassen $t+1$ feste Zusatzstellen zurück. Für jede Auswahl
von $u$ leeren Knoten gilt durch Cauchy

$$
 \sum_{A_0} W^2\ge u^2 t(t+1)/M.                              \tag{5}
$$

Bei $u=\Omega(M)$ ist dies $\omega(qM)$. Die Rechnung für die
$\sim M/2$ **besetzten** Knoten ergibt gleichzeitig
$\sum_{A_0}h^2\ge(1/4-o(1))Mt^2$. Jeder Punkt liegt außerhalb
von $S_0$, verschiedene treffende Geraden liefern verschiedene
Wörter. Genau hier ist der Preis des Modells zu sehen.

## 5. Überlagerung bis auf einen langsam wachsenden Faktor [H]

Schreibe $f=\log q$ oder wähle $1\ll f\ll t^2/q$.
Nimm $N=\lfloor4B/(fM)\rfloor$ unabhängige Kopien unter
gleichverteilten Symbolpermutationen je Achse. Nach Stirling ist
$M/B=\exp(-q+o(q))$. Setze $T=NM\sim4B/f$.
Lösche alle Wörter, die zu einem Wort einer anderen Kopie Abstand
null oder eins haben. Für ein festes Wort ist die erwartete Zahl
solcher Konflikte höchstens
$(1+n(q-1))N|S_0|/(q^2B)=O(1/f)$. Somit gehen mit hoher
Wahrscheinlichkeit nur $o(T)$ Wörter verloren. Der Kern hat
$\sim T/8$ Wörter.

Hier und im Folgenden zählen wir zunächst mit Kopienindex.
Die folgenden Fehler haben sämtlich verschwindenden mittleren
Anteil und können daher gleichzeitig klein gehalten werden.

* Ein gelöschtes Wort berührt vier ausgezeichnete Flächen seiner
  Kopie und vier Knoten. Auf einer vorgegebenen Fläche ist die
  erwartete Fremdbelegung $O(1/f)$, auf einer Geraden $O(1/(qf))$.
  Folglich bleiben fast alle ausgezeichneten Flächen schwer und
  fast alle leeren Knoten leer. Auf den $n-1$ Flächen durch einen
  Knoten reichen zusammen $o(q)$ Fremdwörter für fast alle Knoten
  (Erwartung $O(q/f)$). Wegen der Schranke $2t$ bleiben dann
  genau die beiden vorgesehenen schweren Flächen, sofern diese
  selbst gut sind. Doppelt gezählte Knoten sind vernachlässigbar,
  denn ein fester Knoten liegt mit Wahrscheinlichkeit
  $O(T/(nqB))$ in einer weiteren Kopie (Symmetrie der Achsen
  für die Knotenmenge).
* Pro ausgezeichnetem Schnitt kommen im Mittel $O(q/f)$
  Fremdwörter hinzu. Verlorene eigene Wörter kosten im Mittel
  $o(q)$ je Schnitt, da jedes auf einer der drei ausgezeichneten
  Flächen liegt und jede solche Fläche $m$ Erweiterungen hat.
  Bei den Oktaedertests aus §4 werden nur konstant viele
  umgestellte Punkte geprüft. Deren Kugeln treffen fremde Kopien
  mit Wahrscheinlichkeit $O(1/f)$. Gelöschte eigene Treffer
  kosten $o(1)$ nach derselben gleichverteilten Knotenwahl wie
  in Rand 4, §4. Dies erhält die lokalen Tests im Kern.
* Auch unbeabsichtigte schwere Flächen lassen sich zählen.
  Auf einer festen Fläche sei $X$ die Summe der Beiträge der
  Kopien, die sie nicht auszeichnen, jeweils vor Löschungen.
  Die unabhängigen Summanden liegen in $[0,2t]$, und
  $\mathbb E X=O(1/f)$. Aus
  $\exp(x/(2t))\le1+(e-1)x/(2t)$ auf diesem Intervall folgt
  $\Pr(X>q/5)\le\exp(-q/(10t)+O(1/(tf)))$.
  Selbst nach Multiplikation mit $\binom n2 B$ ist dies
  $o(T/q)$. Markov genügt. Die Zahl der übrigen ausgezeichneten
  Flächen, die von mehreren Kopien stammen, ist ebenfalls
  $o(T/q)$, durch die Fremdbelegung für gute Flächen und
  die $o(T/q)$ schlechten Auszeichnungen.

Somit gibt es $\sim T/q$ schwere Flächen und $\sim T/2$ leere
Geraden vom Grad zwei. Für die obere Schranke beachte, dass jede
Auszeichnung nur $2t$ Nichtknoten enthält, schlechte Auszeichnungen
und zusätzliche schwere Flächen insgesamt $o(T)$ Geraden beitragen
und nur $o(T)$ besetzte Knoten verloren gehen.

Die Vereinigung $A'$ der Kopien von $A_0$ hat Größe höchstens
$T=o(qB)$. Für jede Auswahl von $\Omega(T)$ dieser leeren Geraden
bleiben $\Omega(T)$ verschiedene Knoten mit je $t$ Stellen in $A'$.
Damit ist $\sum_{A'} W^2=\Omega(Tt^2)=\omega(qB)$, sogar mit der
ursprünglichen rechten Skala. Auf fast allen Knoten bleiben beide
Endgeraden an diesen Stellen bis auf $o(t)$ Ausnahmen leer, durch
die Fremdbelegung einer Geraden und Markov. Andererseits bleiben
$\sim T/2$ besetzte Knoten. Bei der Zählung ihrer Treffer auf $A'$
kann ein Punkt selbst in einer anderen Kopie besetzt sein nur wenn
das zugehörige eigene Wort gelöscht wurde. Für die überlebenden
Wörter ist das ausgeschlossen. Also ist auch
$\sum_{A'}h^2=\omega(qB)$ und schon der Teil bei $h\ge3$ hat diese
Größe.
## 6. Ergänzung und genaue Grenze [H, O]

Wähle als Grundmenge den Kern zweier linearer Prüfgleichungen
über dem Körper der Ordnung $q$. Benutze als Spalten alle $(1,x)$
für $x$ im Körper und wiederhole zwei verschiedene Spalten je
einmal. Die Grundmenge hat $B$ Wörter und Abstand mindestens zwei.
Außer in den zwei Orientierungen mit proportionalen Spalten trifft
sie jede Fläche genau einmal. Die erste Prüfgleichung allein gibt
eine Hyperebene mit $qB$ Punkten und Abstand mindestens zwei.

Wähle eine zufällige Nebenklasse und lösche daraus alle
Wörter in den Einheitskugeln des Modells aus §5. Im Mittel kostet
dies $O(T)$ Wörter, denn jeder Punkt gehört mit Wahrscheinlichkeit
$1/q^2$ zur Nebenklasse. Wähle die Nebenklasse so, dass der Verlust
$O(T)$ ist und die unten genannten Anteilsfehler verschwinden
(Markov mit festem großem Faktor für den Verlust).

Um exakt $B+4Q$ zu erreichen, entferne gegebenenfalls weitere
$O(T)$ Grundwörter. Falls Wörter fehlen, ergänze sie in der
mitverschobenen Hyperebene der ersten Prüfgleichung. Bei zufälliger
Verschiebung liegen im Mittel $O(qT)$ verbotene Punkte aus den
Modellkugeln darin (Punktwahrscheinlichkeit $1/q$). Mit hoher
Wahrscheinlichkeit bleiben nach Ausschluss dieser Punkte und der
Grundwörter mindestens $qB/2$ Möglichkeiten. Wähle die fehlenden
$O(T)$ Wörter gleichverteilt ohne Zurücklegen daraus.

Hier sind die Anteilsfehler im Einzelnen. Auf einer vorgegebenen
Geraden liegt mit Wahrscheinlichkeit höchstens $1/q$ ein Grundwort
und bedingt mit Wahrscheinlichkeit $O(T/(qB))$ ein Zusatzwort
aus der Ergänzung, da die Hyperebene jede Gerade einmal trifft.
Das genügt für die leeren Knoten, ihre beiden Endgeraden an
Zusatzstellen und die endlich vielen Pfeiltests pro Oktaeder.
Auf jeder Fläche außerhalb der beiden Ausnahmeorientierungen liegt
höchstens ein Grundwort. Die Hyperebene hat dort $q$ Punkte, die
Wahrscheinlichkeit von mindestens $k=\lceil q/5\rceil$ Ergänzungswörtern
aus der Stichprobe ist höchstens $\binom qk(O(T/(qB)))^k$ durch
Wahl von $k$ Punkten. Damit kommen außerhalb der Ausnahmen nur
$o(T/q)$ unbeabsichtigte schwere Flächen hinzu nach §5. In den
beiden Ausnahmen liegen die Grundwörter vor Löschung auf je $B/q$
Flächen mit je $q$ Wörtern. Diese Zahl wäre zu groß gegenüber
$T/q$. Um das Schwellenfenster zu erreichen, müssen jedoch
mindestens $0{,}49q$ Wörter je solcher Fläche gelöscht werden.

Für die Aussagen über die Modellgeraden genügt eine einfachere
Trennung. Verwerfe alle Modellknoten in den höchstens vier betroffenen
Richtungen, insgesamt $O(T/q)$ nach Symmetrie. Keine Fläche durch
die übrigen Knoten hat Ausnahmeorientierung. Die beiden eigenen
Halbflächen bleiben fast immer im Fenster (mittlere Zusatzbelegung
$O(1)$), und auf den anderen Flächen durch einen solchen Knoten
reicht die obige Stichprobenschranke zusammen mit der in §5
kontrollierten eigenen Fremdbelegung. Daher bleiben $\sim T/2$
ausgezeichnete leere Knoten vom tatsächlichen Grad zwei. Für jede
Auswahl von $\Omega(T)$ davon gilt weiter (5) in der Form aus §5.
Wir behaupten für die Ergänzung keine Asymptotik der Zahl aller
schweren Flächen. Auch die Pfeile zwischen den sechs gegebenen
Achsen bleiben an fast allen Modelltests erhalten. Zusätzliche
Treffer in anderen Richtungen und zusätzliche Wörter in den
Dreierschnitten sind jetzt zu erwarten.

In jeder der übrigen Orientierungen fehlen höchstens $O(T)$
Flächen durch die Löschungen. Insgesamt ist der ungedeckte Anteil
$O(1/f+q^{-2})$. Vollständige Deckung ist für alle hinreichend
großen Ordnungen dieser Folge ausgeschlossen. Sonst gälte auf
einer Teilfolge §1, im Widerspruch zum schon im Kern zu großen
Treffermoment aus §5, das unter Erweiterung nur wachsen kann.

[O] Für den Schritt zur Blockierung müsste insbesondere die
Häufung von den gemeinsamen Endachsen gelöst werden. Die
Konstruktion bezahlt jede zusätzliche Wahl einer freien Stelle
bei den leeren und den besetzten Knoten zugleich. Der Gittertest
erlaubt hingegen, dass alle zusätzlichen Wege disjunkt sind und
an ihren Enden keine Treffer vorliegen.

## 7. Kontrollen [R]

[Prüfer und Referenz](../../scripts/fernziel/lemma_z_haeufung_astra/)
verwenden die Eingabedaten und Quotientengeometrie aus
[Global, §7](LEMMA_Z_GLOBAL_ASTRA.md) [Ü]. Für $q=4$ zählen
wir direkt, für $5,7$ ohne Liftfaktor. Die Testschwellen
$m_F\ge2,3$ ersetzen nur für die Rechnung das asymptotische Fenster.
Gezählt werden alle leeren Geraden vom Grad zwei, alle Paare aus
(4), die Paare mit gemeinsamer Achse, alle $2\times2$-Gitter und
diejenigen mit disjunkten Wegen an jeder Ecke. Jede Fläche wird
über beide Geradenschlüssel rekonstruiert. Geprüft werden (4)
und die Paarabschätzung über die Benutzung jeder Achse aus §2.

| $q$ | Wörter im Test | Schwelle | Paare | davon mit gemeinsamer Achse | Gitter | an allen Ecken disjunkt |
|---:|---:|---:|---:|---:|---:|---:|
|4|344|2|976|928|0|0|
|4|352|2|1072|1008|16|0|
|5|34|2|135|128|9|0|
|7|68|2|1092|918|655|24|
|7|68|3|15|15|0|0|

Ein einzelnes disjunktes Rechteck reicht somit beim endlichen
Test mit Schwelle zwei nicht zum Widerspruch. Beim Schichtentest
$m=4,t=2,r=2$ teilen wir die erlaubten Wörter der festen
Vorzeichenwahl aus Rand 4 gierig auf zwei Matchings zu je 16 auf.
Alle 1 792 Wörter haben Abstand mindestens zwei. Unter den
107 520 Zusatzpunkten haben 320, 2 304, 8 768 bzw. 96 128 genau
0, 1, 2 bzw. 3 leere Knoten. Beide gemeinsamen Endgeraden sind
immer leer. Hier zählen wir die vorgegebenen Knoten, ohne
Schwellenannahme an die Flächengröße.

Reproduktion mit Python ab 3.10, Standardbibliothek, ein Prozess,
deterministisch ohne Seed oder Suchbudget, AMD EPYC 9V74, etwa
zwei Sekunden. Keine Suche nach einem Tabelleneintrag.

~~~bash
bash scripts/fernziel/lemma_z_haeufung_astra/run_all.sh
~~~
