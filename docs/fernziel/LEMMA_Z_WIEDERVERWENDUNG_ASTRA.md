# Lemma Z am Rand 4 – Wiederverwendung mit derselben Gegenfläche

**Ergebnis [H, V].** (K4) bleibt offen. Für den Beweis genügt jetzt
der Ausschluss einer Familie, die unter dem folgenden Test bestehen
bleibt. Bei jeder der vier Achsenwahlen muss auf mindestens einer
Seite eine beliebig große Zahl von Ersatzflächen **mit derselben
Gegenfläche wieder markierte Paare der Familie** bilden. Beide
Zwischenflächen brauchen dabei viele verschiedene Änderungsrichtungen,
auch nach Abzug der durch ein Wort erklärten Richtungen. Die Seite
bestimmt der aktuelle markierte Grad. Der Test lässt sich bis zum
Stillstand wiederholen, mit insgesamt $O(qB)$ Verlust bei festen
Schwellen (§§1–2).

In Gegenrichtung realisiert §3 diesen Test und die vier Bedingungen
aus 434 gleichzeitig in einer geradeneinfachen Wortmenge. Sämtliche
Pfadwürfel sind regulär. Die markierte Masse übersteigt $q$ mal die
Geradenzahl um einen wachsenden Faktor. **Kein B-Gegenmodell** ergibt
sich daraus. Pro schwerer Fläche werden nur $p=o(q)$ Pfadgeraden
in einer Mittenrichtung genutzt. Der Verlust bei der Umrechnung auf
das Flächenbudget ist größer als der Gewinn. Auch das Kugelgesetz
und die sauberen Fortsetzungen scheitern separat.

Basis `main` nach #951, `b385f79`. H = Handbeweis zur Gegenlese (C),
Ü = übernommen, V = offen, N = numerische Nachrechnung (hier keine).
Alle Zählungen sind symbolisch.

## 1. Preis für konzentrierte Richtungen [Ü, H]

[Ü] Rahmen aus [Nr. 455 §2](LEMMA_Z_GLOBAL_ASTRA.md),
[Nr. 457 §1](LEMMA_Z_HAEUFUNG_ASTRA.md),
[Nr. 460 §§2–3, 5.3](LEMMA_Z_GITTER_KOPPLUNG_DOT.md) und
[Nr. 465 §1](LEMMA_Z_ABGLEICH_ASTRA.md) samt den dort verlinkten
Streichungen. Es gelten $n=q+2$, $B=q^q$, $Q=B/q^2$ und
$|S|=B+(4+o(1))Q$ bei Geradeneinfachheit und Flächenblockierung.
Die behaltenen schweren Flächen $\mathcal H$ haben je Richtung
mindestens $q/3$ besetzte Geraden von ursprünglichem Grad höchstens
zwei. Es gelten
$$
 |\mathcal H|=O(B/q),\quad \sum_L a_L^2=O(B),\quad
 \sum_F m_F(m_F-1)=O(qB).
$$
Hier zählt $a_L$ behaltene Flächen durch $L$, $m_F$ Wörter in $F$.
Beide Pfadflächen jeder ausgewählten leeren Grad-zwei-Geraden haben
in der betreffenden Portkopie $q-o(q)$ Anschlüsse. Diese Voraussetzung
bleibt für das Ziel bestehen, auch wenn die folgende Abschätzung
weniger braucht.

[H] Wir führen die verwendeten Schritte aus
[434 §§1–2](LEMMA_Z_K4_ASTRA.md) erneut aus. Für eine Fläche $X$
mit freien Achsen $I$ sei $r_j$ die Zahl ihrer behaltenen parallelen
Nachbarn bei Änderung genau der festen Stelle $j$, $D=\sum_j r_j$.
Fixiere ein Wort in $X$. Eine belegte Richtung ist erklärt, wenn eine
der beiden Geraden von $X$ durch das Wort in einer behaltenen
Querfläche mit $j$ liegt. Sei $e$ die Zahl erklärter Richtungen und
$H=D-e$ die Last aus 434. Definiere
$$
 C_X=e^2+\sum_j r_j^2,\qquad
 R_X=D^2/C_X
$$
mit Wert null bei leerer Nachbarschaft. Dann gilt
$$
 \sum_X C_X=O(qB).                                                   \tag{1}
$$
Für $e^2$ genügen die Quadrate der beiden Geradengrade mit Faktor
zwei. Jede besetzte Gerade kommt höchstens $n-1$ Mal vor.

Für den zweiten Term betrachte eine Faser von $t$ behaltenen
$I$-Flächen im Schnitt mit freien Achsen $I\cup\{j\}$. Schreibe
$I=\{i,a\}$ mit $i<a$. Zähle für jeden festen $a$-Wert in der
$ij$-Fläche $F$ die brauchbaren besetzten $i$-Geraden dieser
$t$ Flächen, Anzahl $b_F$. Dann $qt^2/9\le\sum_F b_F^2$ durch
Cauchy. Global ist $\sum t=q|\mathcal H|$, die Diagonale kostet
höchstens $q\sum t$. Ein geordnetes Paar verschiedener solcher
Geraden in $F$ legt zwei Wörter fest. Die erste Gerade erlaubt
höchstens zwei Wahlen von $a$ wegen ihres ursprünglichen Grades.
Auch bei beiden Orientierungen von $F$ kostet die Nebendiagonale
also höchstens $4\sum_F m_F(m_F-1)$. Somit $\sum t^2=O(B)$.
Jede Faser hat $q$ Stellen mit $r_j\le t$, was (1) beweist.

Bei $R_X>K\ge4$ gilt $D>K$ und $e<D/\sqrt K$. Die unerklärten
Richtungen tragen mehr als $(1-1/\sqrt K)D$ Nachbarn. Cauchy
erzwingt mehr als $(\sqrt K-1)^2$ solche Richtungen. Selbst
beliebige $s$ Richtungen tragen höchstens $D\sqrt{s/K}$.
Insbesondere ist $H>K/2$. Dies verschärft den Lasttest auch bei
unsauberen Fasern. Über alle $X$ mit $R_X\le K$ kosten sämtliche
geordneten Nachbarpaare höchstens $K\sum C_X$.

## 2. Gemeinsames Streichen in vier Graphen [H]

Wie in [432 §2](LEMMA_Z_STREUUNG_OPUS.md) zählen wir geordnete
Paare ausgewählter Geraden durch $y$ mit disjunkten Tripeln
$(i,a,b),(j,c,d)$ und je zwei leeren Endgeraden am Punkt.
Die Punktmenge und jede weitere Einschränkung der Paare sind frei.
Ecken lassen sich vorweg für $O(qB)$ entfernen, da jede Gerade nur
eine Ecke und dort höchstens $n-1$ Partner hat. Für den Bezug zu
$Z^2$ braucht man aus 432 nur AS und die Zerlegung (1.1) samt
Definition von $N$ (ÄQ). Tatsächlich kosten gemeinsame Achsen nach
Nr. 457 (3) summiert $O(q|M|+q\sum a_L^2)$, ebenso reicht für die
Diagonale $q|M|$. Für die Deutung durch echte Zeugen genügt MP
aus 432, denn die beiden Wörter weichen auf den zwei disjunkten
Endpaaren ab und bestimmen mit den Marken den Mischpunkt. FW und
BD werden hier nicht vorausgesetzt.

Sortiere die Enden jedes Pfads. Für jede der vier Wahlen $u,v$
nach Listenposition bilde einen eigenen bipartiten Graphen je
Vierwürfel $W$ und geordneter Zerlegung $I=\{i,u\},J=\{j,v\}$.
Die Knoten sind die behaltenen parallelen Flächen beider Sorten.
Jedes gezählte Paar liefert eine Kante zwischen seinen Pfadflächen
$E,G$. Halte zusätzlich die Position der Mitte im jeweiligen
sortierten freien Paar als Graphindex fest. So sind die Graphen
einfach, denn $E,G$ bestimmen $y$ und die Mitten bestimmen beide
Geraden. Die Gesamtzahl der Knoten mit Kopien ist $O(q^2|\mathcal H|)$.

Für einen Knoten $E$ zähle als $b(E)$ die anderen Knoten seiner
Seite, die nur in einer Stelle abweichen oder bei zwei Abweichungen
an mindestens einer der beiden Mischungen $R_X\le K$ haben. Diese
Zahlen werden **vor** dem Streichen festgelegt. Es gilt
$$
 \sum_E (1+b(E))=O_K(qB).                                          \tag{2}
$$
Eine Abweichung kostet $O(q\sum t^2)$ durch Wahl der zweiten Achse.
Bei zwei Abweichungen bestimmt das geordnete Nachbarpaar an der
Mischung beide Änderungsachsen und damit den Vierwürfel. Es bleiben
nur konstant viele Graphindizes. Nun greift (1). Dies ist die
Buchung aus 434 §2 mit dem neuen Test.

**Satz.** Für feste $K\ge4$ und ganze $l\ge1$ lösche bei einem Knoten
mit aktuellem Grad
$$
 0<d(E)\le l(1+b(E))
$$
alle dortigen Paare gleichzeitig in ihren vier Darstellungen.
Bis zum Stillstand verschwinden insgesamt $O_{K,l}(qB)$ Paare.
In jeder verbleibenden Kante $EG$ mit $d(G)\ge d(E)$ haben mehr als
$l-1$ weitere Nachbarn von $G$ zwei Abweichungen von $E$ und beide
Mischungen mit $R_X>K$. Genauer sind es mindestens
$d(G)-1-b(E)>(1-1/l)d(G)$ für $l>1$, und mindestens einer für $l=1$.

Jeder zahlende Knoten fällt endgültig auf Grad null, also genügt (2).
Am Ende folgt die Behauptung durch Abziehen von $E$ und seinen
höchstens $b(E)$ Ausnahmen. Bei anderer Gradordnung tausche die Seiten.
Damit gilt die Aussage in allen vier Darstellungen und die Ersatzpaare
bestehen selbst alle Tests. Auf $G$ bleiben die beiden festen
$I$-Werte gleich, darunter das Defektsymbol $y_i$ der ersetzten
Seite. Die neuen Schnittpunkte ändern beide $J$-Werte. Insbesondere
entstehen verschiedene Schnittpunkte gegenüber dem Ausgangspunkt,
und die $j$-Gerade durch den neuen Punkt ist eine andere als zuvor.

Die Wahl nach markiertem Grad muss nicht der Wahl
aus 434 entsprechen. Will man beides, streicht man **zuerst** die
Ausnahmen aus 434 für feste Last- und Anzahlschwellen. Zur Kontrolle
dieses C-Schritts wähle $K$ größer als das Doppelte der Lastschwelle.
Hat die zahlenmäßig größere Seite Größe $r$ und ein Knoten dort
weniger als $l$ zulässige Partner, so ist $r\le l+b(E)$.
Seine höchstens $r$ Kanten sind durch (2) bezahlt. Die ursprüngliche
Bedingung bezieht sich auf alle behaltenen Flächen und bleibt beim
anschließenden Streichen erhalten.

Im Übrigen bestimmen zwei Mischungen als ungeordnetes Paar die
beiden ursprünglichen parallelen Flächen eindeutig durch Rücktausch.
Die Vielfachheit für dieses Paar liegt also in der Zahl **gemeinsamer
markierter Gegenflächen** und den konstant vielen Indizes.
Der Satz erzwingt viele Alternativen an einer Gegenfläche, ohne
eine große Zahl gemeinsamer Gegenflächen je Alternative zu behaupten.

## 3. Gegenversuch mit drei Listen pro Block [H]

Sei $p$ eine wachsende Zweierpotenz, $m=p^2$, $n=3mp=q+2$.
Teile die Achsen in $m$ Blöcke mit je drei Listen $A,B',C$ von
je $p$ Achsen in dieser Listenreihenfolge. Jede Liste ist mit der additiven Gruppe
$P=\mathbb F_2^{\log_2 p}$ indiziert. Die speziellen Symbole sind
$P$, die gewöhnlichen bilden zwei Hälften $O_0,O_1$ der Größe
$h_0=(q-p)/2$. Summen spezieller Symbole sind Gruppensummen.
Die Blocksumme ist die Summe aller Einträge im Block. Fixiere
eine Teilmenge $D_0$ von $P$ ohne null der Größe $r=\lfloor\sqrt p\rfloor$.

**Flächen und Wörter.** Zeichne eine Fläche aus, wenn ihre freien
Achsen in zwei verschiedenen Listen desselben Blocks liegen, alle
festen Werte speziell sind, alle anderen Blöcke Summe in $D_0$ haben
und die Summe der beiden freien Indizes gleich der Symbolsumme der
dritten Liste dieses Blocks ist. Setze folgende Wörter ein.

1. In jeder ausgezeichneten Fläche ein Matching gewöhnlicher
   Symbole. Orientiere die Listen zyklisch $A\to B'\to C\to A$.
   Nutze am Anfang $O_0$, am Ende $O_1$. Nummeriere die Hälften
   zyklisch und verschiebe um die Nummer der Summe aller festen
   Symbole unter einer festen Bijektion $P\to\{0,\ldots,p-1\}$.
2. Alle rein speziellen Wörter, deren drei Listensummen über sämtliche
   Blöcke gleich sind.

Die Menge ist geradeneinfach. Bei verschiedenen gewöhnlichen
Trägerpaaren unterscheiden sich mindestens zwei Stellen, ebenso
gegenüber speziellen Wörtern. Bei gleichem Träger und nur einer
äußeren Änderung sind die Matchings disjunkt durch die Verschiebung.
Eine einzelne Änderung in einem speziellen Wort zerstört die Gleichheit.

Genau die ausgezeichneten Flächen sind schwer für genügend großes
$p$. Bei speziellem Außenwort sind höchstens $p$ spezielle Wörter
möglich, bei zwei verschiedenen freien Listen genau eines durch
Auflösen der zwei Gleichungen. Gewöhnliche Wörter bei speziellem
Außenwort benötigen die ausgezeichnete Fläche selbst. Bei einer
festen gewöhnlichen Stelle gibt es höchstens zwei Möglichkeiten
für die zweite Trägerstelle und je höchstens $p$ Werte für die
übrige freie Stelle, dann greift das Matching. Bei zwei festen
gewöhnlichen Stellen bleiben höchstens $p$ Wörter durch
Geradeneinfachheit auf speziellen freien Werten. Mehr feste
gewöhnliche Stellen sind unmöglich. Jede Gerade liegt in höchstens
zwei schweren Flächen, da die dritte Liste den Partnerindex je
anderer Liste bestimmt. Damit sind alle schweren Flächen brauchbar.

**Pfade.** Betrachte alle rein speziellen Punkte $y$ mit jeder
Blocksumme in $D_0$, Anzahl $Y=r^m p^{n-m}$. In jedem Block und für jeden
Mittenindex $i$ in $C$ wähle die Endindizes
$$
 a=i+S_{B'},\qquad b=i+S_A
$$
in $A,B'$, mit lokalen Listensummen $S$. Bei lokaler Blocksumme $t$
gilt $a+b=S_C+t$.
Die beiden Mittenflächen durch $y$ sind ausgezeichnet. Die dritte
liegt bei $y_i+t$. Im Tripel gibt es je
Orientierung genau eine solche Fläche, weil die Gleichung der
dritten Liste den fehlenden Wert eindeutig bestimmt. Die Wörter des Würfels außer den drei gewöhnlichen Matchings sind genau $p$ spezielle Wörter, eines je Wert
jeder Achse durch die globalen Listengleichungen. Somit ist jede
Zweifläche dort blockiert und
$$
 |S\cap U|=3h_0+p=q+h_0,\qquad m_F=h_0+1
$$
auf den drei schweren Flächen. Das ist regulär bei Toleranz
mindestens $p/(2q)$. Die Ecke unterscheidet sich von $y$ genau an $i$.

Beschränke die Punkte auf paarweise verschiedene globale Listensummen.
Bei gegebenen Blocksummen sind die ersten beiden globalen Summen
unabhängig uniform, die dritte folgt aus der Gesamtsumme. Jede
Gleichheit kostet daher höchstens $Y/p$ Punkte. An den übrigen
Punkten ist die Einheitskugel leer, da eine Änderung höchstens
eine Listensumme betrifft und Matchingwörter zwei gewöhnliche Werte
brauchen. Alle $mp$ Mitten geben echte Doppellöcher, mit dem
speziellen Wort bei festem $y_i$ als Zeugen. Es weicht an beiden
Enden ab. Die Pfade am Punkt sind sogar achsdisjunkt, da die
beiden Indexabbildungen Translationen sind.

**Wiederverwendung.** Wähle alle geordneten Paare aus verschiedenen
Blöcken an diesen Punkten. In jeder der vier Darstellungen halte
$G$ fest und ändere die beiden Werte auf $J=\{j,v\}$.
Für jede neue erlaubte Blocksumme gibt es $p$ Wahlen. Der Index
$v$ bleibt Endindex, weil er nur von $j$ und der unveränderten
gegenüberliegenden Liste abhängt. Der andere Endindex darf wechseln.
Die Pfadflächen des ersten Blocks bleiben an den neuen Außenwerten
ausgezeichnet. Von den $rp$ Wahlen scheiden höchstens $3p$ durch
Gleichheit globaler Summen aus. Bei festem neuen Summenwert können
die beiden geänderten Listensummen zwar stets gleich sein, doch
das betrifft nur einen Summenwert. Die Gleichheiten mit der dritten
Liste kosten je höchstens $r$ Wahlen. Dasselbe gilt in Gegenrichtung.
Damit sind beide Grade mindestens $(r-3)p$.

Alle $rp$ möglichen parallelen Flächen je Seite sind ausgezeichnet,
denn nur die Blocksumme im fremden Block ist zu prüfen. Bei zwei
Abweichungen hat jede Mischung $X$ ein spezielles Außenwort und
einen speziellen Blocker durch die globalen Listengleichungen.
Ist der gemischte Block außerhalb $D_0$, so erlauben genau seine
$3p$ Stellen je $r$ Reparaturen. Andernfalls erlauben mindestens
$3p(m-1)$ Stellen je $r-1$ Änderungen. Stets gilt $e\le4$ und
$\max r_j\le p$, also $R_X\ge D^2/(16+pD)\to\infty$.
Folglich $b(E)\le2(r-1)$ durch die beiden einstelligen Änderungen
(je Stelle höchstens $r-1$). Kein Löschschritt startet bei festen
Schwellen und großem $p$. Auch 434 gilt auf beiden Seiten.

Sogar **dieselben beiden Mischungen** werden vielfach benutzt.
Wähle zu einer Kante einen Ersatz mit zwei Änderungen am selben
$G$. Variiere nun die beiden $I$-Werte bei gleichbleibender
Blocksumme. Bei den zwei bereits markierten Punkten bleiben die
jeweils beiden mitveränderten globalen Summen untereinander
verschieden, weil beide um dasselbe Gruppenelement verschoben
werden. Höchstens vier Parameter erzeugen eine Gleichheit mit
der dritten Summe. So entstehen mindestens $p-4$ gemeinsame
Gegenflächen zu denselben beiden parallelen Flächen.

**Bilanz und Scheitern.** Pro Mittenachse hat jedes projizierte
Außenwort genau $r$ Fortsetzungen vor dem Test auf verschiedene
Summen. Die Zahl $N$ genutzter Geraden ist somit asymptotisch
$mpY/r$ (die Verlustschranke $3Y/p$ gilt auch vor Projektion).
Die Zahl der schweren Flächen ist exakt $F_*=3mY/r$. Je Block
und Listenpaar gibt es $p^2$ Indexpaare, lokal $p^{3p-3}$
Außenwörter je Paar durch eine Summengleichung und in jedem
anderen Block $rp^{3p-1}$ Möglichkeiten. Für die Paarzahl $P_*$
folgt
$$
 P_*\sim m(m-1)p^2Y,\qquad
 \frac{P_*}{qN}\sim\frac r3,\qquad
 \frac{P_*}{q^2 F_*}\sim\frac{r}{27m}.
$$
Auch jede positive Teilwahl behält $\Omega(mpY)$ Inzidenzen,
da die Zahl verlorener Punktinzidenzen insgesamt $O(mY)$ ist.
Cauchy über die $Y$ Punkte gibt $\Omega(m^2p^2Y)$ geordnete
Paare, wovon höchstens $mp^2Y$ im selben Block liegen. Dies
betrifft die Paarzahl, die Prüfung des Löschens oben gilt für
die volle Wahl.

Die natürliche Skalierung $N\asymp B$ würde das Flächenbudget
um Ordnung $q/p$ überziehen. Schon jede einzelne Pfadfläche hat
in den $3p(m-1)$ fremden Richtungen keine schwere Querfläche.
Die speziellen Wörter allein erzeugen an $(p-1)p^{n-2}$ Punkten
mit genau den ersten beiden globalen Summen gleich und der dritten
verschieden mindestens $mp$ Kugeltreffer durch Änderung in der
dritten Liste. Ihr hohes Moment übersteigt sogar $qN$ um einen
divergierenden Faktor, da $Y=p^n(r/p)^m$. Schließlich bleiben
Flächen mit drei festen gewöhnlichen Einträgen leer. Die Menge
hat auch nicht die Randgröße (sie enthält $p^{n-2}$ spezielle
und $h_0 F_*$ gewöhnliche Wörter, zusammen $o(B)$).
Es gibt keine Hochrechnung dieser Konstruktion auf ein Array.

## 4. Gegenproben und Abbruch [Ü, H, V]

Vergleich nach [Nr. 466](../THEOREMS.md) und den angegebenen
Konstruktionen. Die Schranken (1)–(2) sind globale Summen. Die
folgende Tabelle nennt jeweils die Grenze ihrer Anwendung und
den Unterschied zum Mechanismus in §3.

| Prüfung | Befund |
|---|---|
| [GK, GP](LEMMA_Z_RC_DOPPELLOCH_DOT.md) | Es gibt nur zwei Änderungsachsen, also $R_X\le2$ selbst bei dicken Fasern. Es fehlen disjunkte Tripel. Die lokalen D-Kreuze bleiben möglich. Der Blockwechsel aus §3 braucht weitere Achsen. |
| [TW, R](LEMMA_Z_AGREEMENT_DOT.md) | TW besitzt die Portgeometrie, R kontrolliert einen Anker. Aus beidem folgt keine gemeinsame Wortbelegung für die brauchbaren Geraden und das Kugelmoment in (1). §3 hat gemeinsame Wörter, scheitert aber schon an den Anschlüssen zwischen Blöcken. |
| [KM](LEMMA_Z_KONTEXT_SCHATTEN_DOT.md) | Kompatible Marginalen liefern keine simultanen tatsächlichen Blocker und Geradengrade für (1). Bereits $R_*=o(B)$ scheitert dort. In §3 existieren die Blocker an den Mischungen, global fehlen ganze Flächen. |
| [Schicht 416](LEMMA_Z_PORTKOPPLUNG_ASTRA.md) | Ohne Abgleich der festen Symbole ist der Rücktausch der Mischungen nicht definiert. §3 benutzt dieselben Außenwörter für alle Alternativen. |
| [Schicht 425](LEMMA_Z_ABGLEICH_ASTRA.md) | Der Rücktausch ist möglich. Die schichtweisen Besetzungen häufen besetzte Geraden und liefern keine globale Kugelbilanz für (1). In §3 sind die gewählten Punkte selbst Kugellöcher, die hohen Treffer entstehen anderswo. |
| [434 §3](LEMMA_Z_K4_ASTRA.md) | Beide Seiten haben Größe eins, der erste Löschschritt reicht. Dort sind die Pfadflächen privat. §3 hier gewinnt den Faktor $p$ bei der Nutzung, benötigt für das Budget aber Größenordnung $q$. |

**Resthürde [V].** Auf der gestreuten Auswahl nach ST und TA-Z
aus [Nr. 469](LEMMA_Z_DOPPELLOCH_WAECHTER_OPUS.md) mit
[der Korrektur aus 431](GEGENLESE_KERN_DOPPELLOCH_HELIUM.md)
genügt für feste $K,l$ eine Schranke $O(qB)$ für die nach §2
verbleibenden Paare. Äquivalent kann man jede Teilfamilie mit
$d(E)>l(1+b(E))$ an allen benutzten Knoten aller vier Graphen
beschränken, da eine solche Familie beim Streichen erhalten bleibt.
Der gesuchte Preis lässt sich exakt gewichten. Fixiere eine der vier
Darstellungen und $l\ge2$. Ordne jede Restkante dem Endknoten $G$
größeren Grades zu (Gleichstand fest brechen), schreibe $E$ für den
anderen. Summiere in allen Graphen dieser Darstellung über beide
Seiten und über geordnete parallele Paare $E,E'$ mit zwei Änderungen
und beiden $R_X>K$ den Ausdruck
$$
 \sum_{G\in N(E)\cap N(E'):\ EG\text{ zu }G\text{ geordnet}}
 \frac{1}{d(G)} .
$$
Hier bezeichnet $N$ die Nachbarschaft im Restgraphen. Jede Restkante
trägt nach §2 zwischen $1-1/l$ und eins zur Gesamtsumme bei. Der
Rücktausch gibt für jedes Mischungspaar nur zwei Reihenfolgen je
Graph. Eine Schranke $O(qB)$ für diese Summe ist somit notwendig
und hinreichend für die Restzählung.

Offen ist der Preis für die gemeinsamen Gegenflächen eines festen
Mischungspaars bei gleichzeitig $q-o(q)$ sauberen Anschlüssen
beider Pfadflächen und globalem Kugelgesetz. §3 zeigt, weshalb
selbst wiederholtes Ersetzen innerhalb der Markierungen allein
die Normierung pro Gerade verfehlt. Es erfüllt die Voraussetzungen
von Nr. 460 §5.3 für den globalen Angriff nicht. Hier endet der
Versuch in beiden Richtungen.

Ein Schluss zum Abstand bräuchte zusätzlich den $J$-Teil und (DS)
mit „für mindestens eine Richtung $i$“ im Erfassungstest bzw. auf der bereinigten Auswahl nach
Nr. 469. Weder (K4) noch ein fester Abstand wird behauptet.
