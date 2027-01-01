# Lemma Z am Rand 4 – Rücktransport mit vollem Koordinatenabgleich

**Ergebnis [H], Gegenmodell für die drei Tests.** In einem einzigen
$[q]^{q+2}$ lassen sich G2, O und R aus
[Nr. 460](LEMMA_Z_GITTER_KOPPLUNG_DOT.md) gleichzeitig realisieren,
mit $\sim4B/q$ schweren Flächen und $\sim2B$ leeren Grad-2-Geraden.
Beide Pfadflächen jeder ausgewählten Geraden haben $q-o(q)$ saubere
Erweiterungen. Für **jede** Auswahl von $\Omega(B)$ dieser Geraden
liefert schon $I$ einen quadratischen Preis $\Omega(q^{11/10}B)$.
Die rückwärts kompatiblen Portpaare aus
[Nachtrag 416 §1](LEMMA_Z_PORTKOPPLUNG_ASTRA.md) haben sogar Anzahl
$\Omega(q^{21/10}B)$. Alle Koordinaten, auch die rekonstruierten
Symbole, stimmen an den wirklichen Schnittpunkten überein.

Wie in 416 sind Schwere, Sauberkeit, Besetzung und leichte Blocker
Modellmarkierungen. Die Geometrie einschließlich aller unbeabsichtigten
Kreuze ist global. Die Wortbelegungen sind schichtweise. Eine gemeinsame
Rand-4-Wortmenge ist ausgeschlossen, denn **auch die besetzten
Geraden häufen sich** (§6). Ein fester Abstand bleibt offen.

Basis main 0799096 · H Handbeweis C zur Gegenlese · Ü übernommen ·
N Nachrechnung (kein Such- oder Rechenlauf) · V offen.

## 1. Obere Zählung im Array [H/Ü]

[Ü] Setze $n=q+2$, $B=q^q$, $Q=B/q^2$. Für die geradeneinfache,
flächenblockierende Folge mit $|S|=B+(4+o(1))Q$ verwende die
Streichungen aus 416 §1 und die behaltenen Grade $a_L$ aus
[Nr. 457 §§1–3](LEMMA_Z_HAEUFUNG_ASTRA.md). Sei $M$ eine positive
Teilauswahl der leeren Pfade. Zähle nur die Bilder der dortigen
Rückkonstruktion, je Kreuz mit disjunkten Tripeln und zulässigem $k$
jeweils über das kleinere Ende. Nenne die Anzahl verschiedener
Bilder $D^*(M)$. Somit
$$
(q-o(q))(P(M)-O(qB))/2\le D^*(M)\le qP(M).
$$
Die rechte Seite zählt Urbilder. Die linke benutzt die höchstens zwei
Zuordnungen der Abweichungen und die eindeutigen Rückkanten.

[H] Schreibe $W(y)$ für die Zahl der Mitten aus $M$ durch $y$.
Sei $Z(y)$ die Zahl darunter mit beiden Endgeraden leer. Bei den
übrigen Wegen wähle eine besetzte Endgerade kleinsten behaltenen
Grades. Sei $J_L(y)$ die Zahl der Zuweisungen an $L$ vom Grad
$a_L>2$, $J=\sum_L J_L$. Sei $T(y)$ die Zahl besetzter Geraden
durch $y$ von behaltenem Grad zwei, auf $S$ auf null gesetzt. Dann
$$
\sum_y (W-Z-J)^2+\sum_y T^2=O(qB),\qquad
\sum_{y,L}J_L(y)^2=o(qB).
$$
Denn $T\le h$ außerhalb der Wörter und $\sum T=O(qB)$ durch
die Flächeninzidenzen. Für $h\le2$ reicht $T^2\le2T$, sonst
gilt das hohe zweite Moment aus [Nr. 455](LEMMA_Z_GLOBAL_ASTRA.md).
Analog ist $W-Z-J\le2h$ auf seinem Träger und $\sum W=q|M|$.
Schließlich gilt $J_L\le a_L$ und $q\sum_{a_L>2}a_L^2=o(qB)$.

Setze $U=Z+J$. Aus $\sum U=o(qB)$ (Komplementarität der
Endprojektionen aus Nr. 455 und hohe Grade) folgt durch Kappen bei
einer hinreichend langsam wachsenden Folge $b_q$ für jede feste
Konstante $C>0$
$$
 D^*(M)\le O_C(q^2B)+O(q)
 \sum_{y:U>b_q,\ U>CT} U(y)^2. \tag{1}
$$
Das folgt aus $2P\le\sum W^2$ durch Aufteilen nach den beiden
Schwellen. Die Restquadrate lassen sich bis auf Faktor zwei und
$o(qB)$ auf reine Doppelomissionen und Paare **verschiedener**
hochgradiger besetzter Endgeraden beschränken, durch
$U^2\le2Z^2+2J^2$ und die Diagonalschranke. Dies ist die
Punktversion des Ladungsversuchs [RCH](LEMMA_Z_RC_DOPPELLOCH_DOT.md).
Insbesondere ist mit $U\le q+2$ nur $o(q^3B)$ erreicht.
Der Vergleich mit $T$ fragt, ob Konzentration der leeren Pfade
ohne entsprechende Konzentration der besetzten möglich ist.

## 2. Schichten mit wechselnder Symbolzuordnung [H]

Nimm $s$ eine wachsende Zweierpotenz und
$$
q=s^{10},\quad p=s^8,\quad g=s,\quad m=q-p=gr,\quad
\delta=s^{-3},\quad K=\left\lfloor\frac{\delta r^r}{r\,r!}\right\rfloor,
\quad \lambda=K r!/r^r\sim\delta/r .
$$
Teile die gewöhnlichen Symbole in $g$ Blöcke zu $r$ und die
$p$ Zusatzsymbole in $g$ Klassen zu $t=p/g$, beide mit denselben
Indizes. Ein Paket enthält alle Wahlen von $p$ inaktiven Stellen
mit Zusatzwerten. Für Block $A$ sei $D_A$ die Liste der inaktiven
Stellen mit Werten der Klasse $A$, einschließlich ihrer Werte.

Für jedes Paar $(A,D_A)$ lege $K$ unabhängige Karten an. Eine
Karte ist eine Familie unabhängiger uniformer Permutationen der
$r$ Blocksymbole, eine je Achse, zum Dekodieren. Verschiedene
Paare erhalten unabhängige Familien. Eine Schicht wählt zu ihrer
inaktiven Belegung eine Karte je Block. Auf den $m+2$ übrigen
Achsen gilt nach Dekodierung die Permutationskonstruktion aus 416.
Eine rohe schwere Fläche hat außen alle $m$ Buchstaben einmal,
eine Knotengerade alle mit genau einem Doppel. Ihre Enden sind
die beiden Stellen des Doppels. Freie Achsen laufen über ganz $[q]$.

[Ü] Verwende je Schicht die Wahl und das Matching aus
[Rand 4 §4](LEMMA_Z_RAND4_ASTRA.md) mit den Blöcken als Gruppen
($r\mid m$, $r\to\infty$, $r=o(m)$, wie in
[Häufung §4](LEMMA_Z_HAEUFUNG_ASTRA.md)). Die Hälfte der Knoten
ist unmarkiert und leer, bis auf $o(1)$ relativen Verlust ist
die andere Hälfte durch Matchingwörter besetzt. Der Tausch der
Mitte mit einem Buchstaben außerhalb des Doppelblocks wechselt
die Markierung. Fast alle Flächen tragen $(1/2+o(1))q$ Wörter,
fast alle aktiven Erweiterungen haben das reguläre Profil aus
416 §3. Die Wahl kann vor der Kodierung erfolgen.

[H] Mit Vielfachheiten hat ein Paket
$$
N=\binom np p^p K^g(m+2)\binom{m+1}2 m!
$$
Knoten und $N/m$ rohe Flächen. Es gilt $N=o(B)$.
Tatsächlich ist $N/B$ bis auf einen Faktor $O(q^5)$ höchstens
$\lambda^g$, durch Einsetzen von $K$ und
$m!r^m/(r!)^g\le m^m$ sowie $\binom np p^p m^m\le q^n$.
Nimm $\lfloor4B/N\rfloor$ unabhängige Pakete, jedes zusätzlich
mit unabhängigen uniformen Symbolumbenennungen je Achse.
Alle Vergleiche erfolgen danach in denselben physischen Koordinaten.

## 3. Eindeutigkeit, O und R [H]

Für einen vorgegebenen rohen Eintrag konditioniere auf seine
gewählten Karten. In einem ausgewogenen Block mit $r$ festen
Stellen hat eine weitere Karte Erfolgswahrscheinlichkeit $r!/r^r$.
Bei $r-1$ Stellen für einen aktiven Dreierschnitt ist sie
$r!/r^{r-1}$, bei $r+1$ für einen Knoten höchstens
$(r+1)r!/r^r$ durch Weglassen einer Stelle. Die inaktiven Stellen
sind in allen drei Fällen durch die festen Zusatzsymbole bestimmt.
Somit kostet jede Mehrdeutigkeit in irgendeinem Block zusammen
$O(g\lambda+r\lambda)=o(1)$. Beim aktiven Dreierschnitt kann
eine weitere rohe Fläche nur durch Einsetzen eines gewöhnlichen
Symbols im Defizitblock entstehen. Bei eindeutiger Karte sind
es genau die drei vorgesehenen Flächen. Beim Knoten müssen
die zwei möglichen Partnerachsen der Mitte aus dem Überschussblock
stammen (je Fläche eine), also bleiben genau die beiden Enden.

Fremde Pakete liefern auf einer festen Fläche im Mittel $O(q^{-3})$
rohe Auszeichnungen, durch Gleichverteilung der festen Einträge
und gleiche Anzahlen je Orientierung. Auf allen Flächen durch
eine Gerade oder in einem Dreierschnitt sind es $O(q^{-2})$.
Diese Rechnungen betreffen Anteile der rohen Register, daher
genügt Linearität des Erwartungswertes.

Behalte eindeutige schwere Flächen im Toleranzfenster, als sauber
nur eindeutige aktive Profilschnitte mit allen drei Flächen
behalten und allen drei Schnittgeraden eindeutig vom Grad zwei
schon im rohen Register. Es fehlen $o(B)$ gerichtete Ports.
Denn die inaktiven Richtungen kosten $O(pB/q)$, pro verlorener
Fläche gehen höchstens $q$ eigene aktive Schnitte verloren und
pro schlechter Knotenkopie nur ein eigener Pfadschnitt. Für die
Geraden behalten wir nur eindeutige Knoten mit sauberem Pfadschnitt
und $q-o(q)$ sauberen Erweiterungen an jeder Pfadfläche.
Dies kostet $o(B)$ bei langsam gewählten Toleranzen, da jede
Fläche $2m$ eigene Knoten trägt. Weitere Streichungen in §4
betreffen nur die Auswahl der leeren Geraden.

R gilt durch die tatsächlichen Symboltausche in einer Schicht,
einschließlich der Regenbogen-Injektivität und nach der
Löschrechnung aus Nr. 460 §3.2 des Kerns mit Minimalgrad
$(1/2-o(1))q$ und mindestens dessen abgerundeter Fakultät an
Knoten je Kernkomponente. Für O gehören benachbarte saubere
Zustände wegen der eindeutigen gemeinsamen Fläche derselben
Schicht an. Im aktiven Viererschnitt wechseln die zwei fehlenden
dekodierten Buchstaben entlang jeder Kante. Bei einer inaktiven
Achse muss jeder saubere Zustand diese festsetzen. Es gibt also
keinen ungeraden zu bezahlenden Zyklus.

## 4. Alle leichten Kreuzungsflächen [H]

Eine feste Fläche enthält im Mittel $O(1/q)$ Knotengeraden
fremder Pakete, da diese insgesamt $O(B)$ Knoten gleichmäßig
über $nqB$ Geraden verteilen. Streiche jede ausgewählte Gerade,
bei der auf einer der $n-1$ Flächen mehr als $q/10$ fremde
Knotenkopien liegen. Dies kostet im Mittel $O(B/q)$ nach Markov
und Summation. Für eine leichte Fläche mit ausgewählter
$i$-Gerade im eigenen Paket und Querrichtung $j$ gibt es
höchstens $\max(p,r)$ verschiedene eigene Knotengeraden je
Richtung. In der Tat sind außen entweder $p-1$ Zusatzstellen
(dann ist ein Zusatzsymbol nötig) oder $p$. Im zweiten Fall
ist der gewöhnliche Rest entweder unausgewogen mit genau einem
Defizitblock, der das einzusetzende Symbol bestimmt bis auf
$r$ Möglichkeiten, oder ausgewogen. Im ausgewogenen Fall muss
der Rest im Block des eingesetzten Symbols schon eine Permutation
sein, damit die Fläche roh schwer ist. Ist er das in keiner Karte,
kann nur dieser fehlerhafte Block ergänzt werden. Wären alle
Blöcke in irgendeiner Karte gültig, wäre die Fläche roh schwer
und wegen der Eindeutigkeit am ausgewählten Knoten eine seiner
behaltenen Pfadflächen. Damit ist $u+v\le2\max(p,r)+q/10$.

Markiere auf jeder leichten Kreuzungsfläche einmal für die volle
Auswahl einen Blocker außerhalb aller ausgewählten Geraden und
aller schweren Querflächen der beteiligten sauberen Erweiterungen.
Je Koordinate sind höchstens $3(u+v)<q$ Werte verboten, denn
jede der $2(u+v)$ Erweiterungen sperrt bei Sauberkeit je einen
Wert zusätzlich. Damit gilt GQ auch für jede Ausdünnung, da
eine saubere Achse höchstens zwei Inzidenzen liefert. Diese
Blocker sind lokale Marken wie in 416.

Für das erste Moment von $I$ genügt die Portrechnung aus §3
mit höchstens $2q$ Buchungen je unsauberer Flächenerweiterung.
Für $A$ zählen wir je ausgewählter $i$-Gerade die Querachsen
mit leichter Kreuzung. Fremde Partner kosten im Mittel $O(1)$
Achsen. Inaktive Achsen und der Doppelblock $A_0$ kosten
höchstens $p+r+1$. Sei also $j$ in einem anderen gewöhnlichen
Block $D$. Eine eigene kreuzende $j$-Gerade muss an $i$ ein
Symbol aus $D$ tragen, da sonst ein Defizit bleibt. In $A_0$
und allen unveränderten Blöcken ist die Karte durch die
Eindeutigkeit des $i$-Knotens erzwungen. In $D$ ist die
ursprüngliche Karte für genau einen Ersatzwert gültig. Dies
ist der Tausch mit der Mitte und ergibt einen markierten
Partner. Die Wahrscheinlichkeit einer anderen Karte für
irgendeinen Ersatzwert ist höchstens $r\lambda$, durch den
Test auf $r-1$ Stellen vor jeder Streichung. Somit kosten
alle leichten Kreuzungsflächen zusammen $o(qB)$ Inzidenzen
im Mittel. Alle bisherigen Verlust- und Momentabschätzungen
gelten gleichzeitig für eine Realisierung durch Markov mit
langsam wachsenden Faktoren. Fixiere sie. Es bleiben
$|\mathcal L|\sim2B$ leere und $\sim2B$ besetzte Knoten.

## 5. Gemeinsame Ecken und Rückkanten [H]

Auf jeder Knotengeraden mit Doppelblock $A$ betrachte die $t$
Punkte mit einem Zusatzsymbol der Klasse $A$ an der Mitte.
An einem solchen Punkt gibt es $p+1$ Zusatzstellen. Beim
Wechsel der Mitte zwischen Zusatzstellen dieser Klasse bleibt
jede Kartenfamilie außer der von $A$ unverändert. Dort ändert
sich die Liste $D_A$. Damit ist das Endpaar nicht mehr durch
eine einzige Dekodierung des gemeinsamen Restes vorgeschrieben.

Entscheidend ist eine **obere** Schranke für die Zahl möglicher
Punkte. Zähle pro Paket die Zusatzbelegung, den Überschussblock,
die Aufteilung der übrigen Achsen und die möglichen Werte.
Im Überschussblock erlaube alles, sonst muss eine der $K$
Karten eine Permutation ergeben. Das gibt höchstens
$$
H=\binom n{p+1}p^{p+1}g
\frac{(m+1)!}{(r+1)!(r!)^{g-1}}\,
r^{r+1}(K r!)^{g-1},
\qquad
\frac HN=\frac p{p+1}\frac{2}{(r+1)\lambda}
=O(1/\delta).
$$
Die Karten der übrigen Blöcke sind hier **vor** Wahl der
Mitte bekannt. Genau das erspart einen Faktor für die möglichen
Mitten. Auch nach den Umbenennungen genügen insgesamt $O(B/\delta)$
Punkte, mit Paketindex gezählt.

Für jedes $M\subseteq\mathcal L$ positiver Dichte zähle an diesen
Punkten nur die genannten Inzidenzen im jeweiligen Paket.
Ihre Summe ist $t|M|$. Nach Cauchy gibt es mindestens
$$
\Omega(t^2\delta B)=\Omega(s^{11}B)
$$
ungeordnete Paare nach Abzug der Diagonale. Kein Paar wird
doppelt gezählt, denn die Geraden sind eindeutig und schneiden
sich nur einmal. Die beiden Mitten sind für die jeweils andere
Schicht inaktiv. Die Fläche ist leicht, da beide Pfadflächen
der jeweiligen Gerade aktive Achsen haben und ihr Grad zwei ist.
Sind auf einer solchen Fläche $u',v'$ Geraden beider Richtungen
an gezählten Paaren beteiligt, so ist $I_M/2\ge u'+v'$.
Daher dominiert die Quadratsumme das Vierfache der Paarzahl.
Dies beweist G2 mit dem verlangten Quantor.

Für die Anwendung von 416 §1 müssen gemeinsame Enden kontrolliert
werden. Dazu folgt noch eine Abschätzung im Zufallsexperiment
von §3, die bei der Wahl der Realisierung mitverlangt wird.
Fixiere eine rohe Knotenkopie und einen ihrer $t$ Punkte.
Für jede der höchstens $p$ anderen möglichen Mitten ist die
Familie in $A$ unabhängig von den gewählten Karten, da ein
anderes Paar aus Stelle und Wert aus der Zusatzliste entfällt.
Damit ein vorgegebenes altes Ende wieder Ende ist, müssen nach
Streichen dieser Stelle die übrigen $r$ Symbole in $A$ eine
Permutation ergeben. Das kostet höchstens $\lambda$ per
Vereinigung über die Karten. Die Mitten selbst sind Zusatzstellen
und können keine Enden sein. Insgesamt entstehen im Mittel
$O(Btp\lambda)=o(qB)$ solche Paarinzidenzen. Bei Mehrdeutigkeit
zählt hier nur die Existenz, da später nur eindeutige Geraden
verwendet werden. Es bleiben also $\Omega(s^{11}B)$ disjunkte
Kreuze in jeder positiven Auswahl. Der Beweis von 416 §1
greift wörtlich, weil der Schnittpunkt ein einziges Wort ist.
Insbesondere werden beim Rücktransport in beiden Kopien
dieselben $k$-Werte rekonstruiert.

## 6. Was das Modell verletzt und was offen bleibt

[H] Wende §5 auf die besetzten Knoten an. Ihre Matchingwörter
liegen jeweils bei gewöhnlichem Mittensymbol, also außerhalb
der betrachteten Zusatzpunkte auf der Geraden. Verschiedene
Geraden durch einen solchen Punkt liefern verschiedene Treffer
im Abstand eins. Die Vereinigung aller vorgeschriebenen Wörter
hat daher schon $\sum_{h\ge3}h^2=\Omega(s^{11}B)$, denn die
Beiträge bei höchstens zwei gezählten Inzidenzen kosten nur
$O(tB)$. Dabei kann man nach dem Quadrieren der lokalen Zahlen
über Pakete summieren, da alle behaltenen Geraden verschieden
sind. Selbst eine Löschung, die noch $\Omega(B)$ dieser besetzten
Geraden samt ihrem jeweiligen Treffer erhält, genügt nicht.
Das widerspricht dem globalen Kugelgesetz aus Nr. 455.
Insbesondere wird keine gemeinsame geradeneinfache Blockierung
mit Randprofil behauptet.

**Prüfsteine [Ü/H].** Die Einzelabschätzungen in (1) benutzen
die gemeinsame Wortmenge über alle Achsen, das hohe Treffermoment
und die Gradquadrate. Die folgenden Modelle liefern dafür keine
Gegenbeispiele.

* [GK und GP](LEMMA_Z_RC_DOPPELLOCH_DOT.md) realisieren die
  Doppelomissionen in vier Achsen. Der Schritt zu $q-o(q)$
  Rücktransporten je Pfad und zur positiven globalen Dichte
  fehlt. (1) gibt gerade keinen lokalen Preis für diese Löcher.
* [TW](LEMMA_Z_AGREEMENT_DOT.md) liefert Symbolanschlüsse,
  aber keine globale Belegung der Endgeraden mit dem Kugelgesetz.
  Schon die eine Karte ist exponentiell zu dünn. Die dortige
  Gegenprobe R erreicht die Dichte an einem Anker. Ihr
  Inzidenzmoment an diesem Anker kontrolliert keine Summe von
  Treffern derselben Wortmenge über alle Mitten.
* [KM](LEMMA_Z_KONTEXT_SCHATTEN_DOT.md) scheitert bereits vor
  (1) am Übergang zu den eindeutigen Rückkanten. Nach LP kosten
  die intern wiederholten Symbole $\Theta(B)$ Paarinzidenzen
  auf hochgradigen Geraden. Kompatible Marginalen ersetzen
  diesen Schritt nicht.

[V] Es fehlt für eine positive Auswahl die Schranke
$\sum_{U>b_q,\ U>CT}U^2=O(qB)$ aus (1), oder ein anderer
Ausschluss der dort verbleibenden Paare. Sie würde über 416
und Nr. 457 den Rand ausschließen. Der Modellbau zeigt, warum
die Rückkanten trotz voller Koordinatengleichheit allein nicht
reichen. Zu erklären bleibt, ob sich die Häufung der leeren
Pfade im echten Array von der Häufung der besetzten trennen
lässt. Kein Einsatz von M3, kein Schluss auf einen Wert von $c$.
