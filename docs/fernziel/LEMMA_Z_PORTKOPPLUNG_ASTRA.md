# Lemma Z am Rand 4 – was die Portkopplung noch braucht

**Ergebnis [H].** In einer Relaxierung sind R, O und G2 gleichzeitig
erfüllbar, mit $(4+o(1))B/q$ schweren Flächen, $(2+o(1))B$ leeren
Grad-2-Geraden und $q-o(q)$ sauberen Erweiterungen an **jeder** ihrer
beiden Pfadflächen. Für jede Auswahl von $\Omega(B)$ dieser Geraden tragen allein die
unsauberen Erweiterungen $\Omega(q^{6/5}B)$ zur Quadratsumme bei.
Die Gitter sitzen auf denselben Geraden wie die Ports. Auf jeder
Gitterecke sind alle dort gekoppelten Wege paarweise achsdisjunkt.

Die Relaxierung identifiziert Punkte verschiedener Permutationsschichten
ohne Abgleich aller festen Koordinaten. In einem Array erzwingt genau
dieser Abgleich $\omega(q^2B)$ Paare von Portknoten mit zwei abweichenden
festen Symbolen (§1). Das Modell verletzt den Abgleich an **jeder**
solchen Gitterecke (§5). Der feste Abstand bleibt offen. Insbesondere
folgt hieraus keine Verträglichkeit von G2 und R bei Einbettung in
denselben Hammingraum.

Basis `cdc3fe9` · H = Handbeweis zur Gegenlese · Ü = übernommen ·
N = nachgerechnet (hier kein Rechenlauf) · V = offen.

## 1. Versuch im gemeinsamen Raum [H/Ü]

[Ü] Es gelten die Annahmen aus [Dot §§1–3](LEMMA_Z_GITTER_KOPPLUNG_DOT.md),
$n=q+2$, $B=q^q$, $Q=B/q^2$, $|S|=B+(4+o(1))Q$. Verwende
[Nr. 455](LEMMA_Z_GLOBAL_ASTRA.md) und
[Nr. 457 §§1–3](LEMMA_Z_HAEUFUNG_ASTRA.md).
Streiche aus $\mathcal L$ noch alle Geraden, bei denen eine der
beiden schweren Flächen in der betreffenden Portgraphkopie mehr als
$\epsilon_q q$ fehlende Kanten hat. Wegen $o(B)$ fehlender gerichteter
Ports und höchstens $q$ Geraden pro Richtung kostet dies $o(B)$
für hinreichend langsam fallendes $\epsilon_q$. Die Portkopie einer
$i$-Geraden ist hier die mit gestrichener Achse $i$.

[H] Zähle für jede Achse $k$ im Portgraphen mit gestrichenem $k$
ungeordnete Knotenpaare verschiedener Farben $i,j$, deren feste
Einträge außerhalb $i,j,k$ an **genau zwei** Stellen abweichen.
Sei $D_2$ die Summe über $k$. Entferne auch Geraden ohne Pfadkante. Dies kostet höchstens $o(B)$,
da jede fehlende Erweiterung im regulären Schnitt höchstens eine
solche Schnittgerade pro Port bestimmt. Für jede positive Auswahl $M$ nach
obiger Streichung gilt mit $P(M)=\sum_F u_Fv_F$

$$
 2D_2\ \ge\ (q-o(q))\big(P(M)-O(qB)\big).
 \tag{1}
$$

Denn bis auf $O(qB)$ Paare haben die beiden sich in $y$ kreuzenden
Geraden disjunkte Achsentripel. Wähle je den kleineren Endindex
$a$ bzw. $c$ der Wege mit Mitten $i$ bzw. $j$. Für alle bis auf
$o(q)$ Achsen $k$ außerhalb der Tripel gibt es beide R-Schritte

$$
 E_{ia}\longrightarrow E'_{ik},\qquad
 E_{jc}\longrightarrow E'_{jk}.
$$

Der erste Schritt füllt $a$ mit einem anderen Symbol als $y_a$,
weil der Port mit Symbol $y_a$ bereits zur zweiten Pfadfläche führt.
Analog wechselt $c$. Alle übrigen
gemeinsam festen Einträge sind die von $y$.

Ordne die Ausgabe nach $i<j$. Für die beiden Abweichungen gibt es
höchstens zwei Zuweisungen zu $a,c$. In der Kopie mit gestrichenem
$i$ bestimmt Farbe $a$ am Knoten $E'_{ik}$ die Rückkante eindeutig,
analog für $j$. Die beiden zurückgewonnenen Flächen mit disjunkten
freien Achsen schneiden sich in höchstens einem Punkt. Er liefert
beide Geraden und das verbuchte Kreuz. Das beweist (1).

Somit müsste $D_2=\omega(q^2B)$ gelten. Es genügt sogar, nur Paare
zu zählen, bei denen die Rückkanten existieren und die rückwärtigen
Flächen sich in einem Punkt mit den verlangten Geraden aus $M$
treffen. Bei der Rückkehr müssen insbesondere die beiden rekonstruierten
$k$-Symbole übereinstimmen. Die Injektivität der Regenbogenwege
vergleicht Wege **vom selben Start**. Hier stammen die Rückkanten
aus zwei Kopien mit verschiedenen gestrichenen Achsen. Die Zählung
ergibt keine obere Schranke für diese Übereinstimmungen.

## 2. Definition der Relaxierung [H]

Wir behalten ganze Permutationsschichten samt Symbolen, schweren
Flächen, Geraden, regulären Dreierschnitten und den Paarungen in
Viererschnitten. R und O werden innerhalb dieser Schichten geprüft.
Zusätzlich werden ganze Geraden an Gitter angeheftet. Ihre $q$
Punkte behalten dabei die Symbole der freien Achse. Die gemeinsame
Punktmenge entsteht durch die unten angegebenen Identifizierungen.
Es gibt keine weiteren schichtübergreifenden Gleichsetzungen.

Für GQ und G2 zählen wir **alle** Kreuzungen der ausgewählten
Geraden in dieser Inzidenzstruktur. Eine Erweiterung entlang einer
inaktiven Achse ist immer unsauber. Ihr Preis wird an der wirklichen
Inzidenz (schwere Fläche, Erweiterungsachse) der Schicht abgebucht.
Blocker leichter Kreuzungsflächen sind lokale Markierungen. Eine
gemeinsame Wortmenge für alle leichten Flächen, eine Vervollständigung
aller unsauberen Schnitte und ein globales Kugelgesetz werden nicht
vorausgesetzt. Die Dichteangaben beziehen sich auf die absoluten
Anzahlen zur Skala $B$, nicht auf eine Packung der Schichten im Raum.

## 3. Schichten und simultane Fortsetzung [H/Ü]

Setze wie in [Häufung §4](LEMMA_Z_HAEUFUNG_ASTRA.md)
$q=s^5$, $p=s^3$, $m=q-p$ für Zweierpotenzen $s$. Teile das Alphabet
in $m$ gewöhnliche und $p$ Zusatzsymbole $Z$.
Eine Schicht hat $p$ inaktive Achsen $T$ mit festen Werten
$z\in Z^T$. Auf den $m+2$ aktiven Achsen ist eine Fläche ausgezeichnet,
wenn außerhalb ihrer zwei freien Stellen jeder gewöhnliche Buchstabe
genau einmal vorkommt. Die freien Achsen laufen über alle $q$ Werte.
Eine Knotengerade hat außerhalb ihrer aktiven Mitte alle gewöhnlichen
Buchstaben, einen davon doppelt. Die beiden Positionen des Doppels
sind ihre Enden. Genau die beiden entsprechenden ausgezeichneten
Flächen enthalten sie. Pro Schicht gibt es

$$
 N=(m+2)\binom{m+1}{2}m!,\qquad N/m
$$

Knotengeraden bzw. ausgezeichnete Flächen. In jeder aktiven
Erweiterung fehlt außen ein Buchstabe. Einsetzen dieses Buchstabens
an jeweils einer der drei Stellen gibt die drei Partnerflächen.

[Ü] Verwende in jeder Schicht dieselbe Konstruktion aus
[Rand 4 §4](LEMMA_Z_RAND4_ASTRA.md) mit Gruppengröße $s^3(s+1)$
wie in Häufung §4. Sie markiert die Hälfte der Knoten und besetzt
bis auf $o(N)$ alle markierten, keinen unmarkierten Knoten durch
ein geradeneinfaches Matching. Fast alle ausgezeichneten Flächen
tragen $(1/2+o(1))q$ Wörter. Fast alle ausgezeichneten Dreierschnitte
haben das dortige asymptotische Profil mit $q-o(q)$ einfach
getroffenen Flächen je Orientierung. Für einen unmarkierten Knoten
wechselt die Markierung beim Tausch der Mitte mit jedem Buchstaben
außerhalb der Gruppe des Doppels.

[H] Als schwer behalten wir die ausgezeichneten Flächen innerhalb
einer langsam schrumpfenden Toleranz um $q/2$. Als sauber gelten die
ausgezeichneten aktiven Schnitte mit dem genannten Profil und drei
behaltenen Flächen. Dies sind Modellprädikate, insbesondere dürfen
einzelne leichte Flächen ungedeckt sein. Durch gleichmäßige Inzidenz
fehlen $o(N)$ gerichtete Ports. Tatsächlich kostet der inaktive Anteil $O(pN/m)$, und jede
verlorene aktive Erweiterung kostet nur konstant viele Ports.
Die Kanten im Portgraphen tauschen
die freie Stelle mit dem dort einzusetzenden Buchstaben. Alle
$m$ möglichen Symbole sind verschieden. Rückwärts füllt man auf
einem Regenbogenweg die letzte Stelle mit dem Startsymbol dieser
Stelle und erhält die eindeutige Rückkante. Die Löschrechnung von
[R §3.2](LEMMA_Z_GITTER_KOPPLUNG_DOT.md) liefert nach Summation
den Kern mit Minimalgrad $(1/2-o(1))q$ und Komponenten von mindestens
$\lfloor(1/2-o(1))q\rfloor!$ Knoten.

Für O hat jeder aktive Viererschnitt mit einem ausgezeichneten
Zustand außen $m-2$ verschiedene gewöhnliche Buchstaben. Die beiden
fehlenden Buchstaben färben die Zustände bipartit, denn jede
Partnerkante wechselt den Buchstaben. Löschen erhält dies. Bei einer
inaktiven freien Achse können nur Zustände regulär sein, die sie
festsetzen, also entsteht ebenfalls kein Zyklus. Somit gibt es
keinen ungeraden Zyklus mit Zahlungspflicht.

Nimm als Kandidaten die unmarkierten Geraden mit sauberem
Pfadschnitt, deren beide Flächen jeweils $q-o(q)$ saubere
Erweiterungen haben. Mit langsam gewählten Toleranzen bleiben
$(1/2+o(1))N$ nach derselben Inzidenzzählung wie in §1.

## 4. Globale Zuordnung und Kosten [H]

Bilde für jedes $(T,z)$ ein Paket aus $m+2$ Kopien mit zyklisch
verschobenen aktiven Achsen. Damit ist die Kandidatenzahl pro
aktiver Mitte exakt gleich. Wiederhole die gesamte Familie von
Paketen
$$
 \left\lfloor\frac{4B}{\binom np p^p(m+2)N}\right\rfloor
$$
Mal. Der Nenner geteilt durch $B$ ist nach Stirling
$\exp(-q+o(q))$. Die Rundung kostet also relativ $o(1)$.
Insgesamt gibt es $\sim4B$ Knoten und $\sim4B/q$ schwere Flächen.

**Gleichzeitige Belegung.** Gruppiere die Kandidaten nach
$C=T\cup\{i\}$ mit Mitte $i$. Für jedes $i\in C$ und jeden
Vektor $z\in Z^{C\setminus\{i\}}$ gibt es eine Liste derselben
Länge $H$. Ordne sie für festes $i$ identisch über alle $z$,
denn die Schichtkonstruktion hängt nicht von diesen Werten ab.
Pro Außenachse stehen in jeder Liste höchstens $O(H/m)$ Einträge,
die sie als Ende verwenden. Das folgt schon vor der Kandidatenwahl
aus dem Anteil $2/(m+1)$ unter allen Knoten dieser Mitte und
der Halbierung bis auf $o(1)$ im Paket.

Wähle rundenweise je einen Listenindex pro $i$, gleichzeitig für
alle zugehörigen $z$. Verlange, dass die Endpaare der $p+1$ Mitten
untereinander disjunkt sind. Innerhalb einer Runde sperren früher
gewählte Enden höchstens $O(pH/m)$ Einträge jeder weiteren Liste.
Solange mehr als diese Schranke übrig sind, gelingt die Runde.
Verwirf den Rest. So gehen nur $o(B)$ Geraden verloren. Die benutzten
Geraden bilden $\mathcal L$ mit $|\mathcal L|\sim2B$.

Jede Runde zu $C$ liefert einen Würfel $Z^C$. Seine $i$-Gerade
mit Rest $z$ ist der ausgewählte Listeneintrag, verlängert auf
$q$ Symbole. Identifiziere an jedem $w\in Z^C$ die $p+1$
entsprechenden Punkte. In ihrer Schicht hatten diese Punkte nur
**eine** Knotengerade, denn die aktive Zusatzstelle muss frei sein.
Also gibt es keine Ketten weiterer Identifizierungen. An jeder
Ecke liegen $p+1$ achsdisjunkte Wege. Die Endgeraden sind in
ihrer Schicht leer, da sie eine aktive Zusatzstelle festhalten.

Je zwei Mitten und feste übrige Würfelwerte geben eine leichte
Gitterfläche mit $p$ Geraden je Richtung. Ihre lokale
$q\times q$-Ergänzung verwendet an beiden freien Stellen gewöhnliche
Symbole für den Blocker, also keine ausgewählte Gerade durch ihn.
Jede der beiden Pfadflächen einer beteiligten Gerade wird hier
entlang einer inaktiven Achse erweitert. Für jede Auswahl $M$
gilt daher auf diesen Flächen
$$
 A_M=0,\qquad I_M=2(u_F+v_F).
$$
Eine Gerade belastet jede ihrer $p$ inaktiven Richtungen genau
einmal pro Pfadfläche. Eine unsaubere Flächenerweiterung trägt
höchstens $2m$ solche Buchungen, da ihre Fläche nur $2m$
Knotengeraden enthält. Insgesamt stehen dafür $O(pB/q)=o(B)$
Flächenerweiterungen im Modell.

**Übrige Kreuze.** Innerhalb einer Schicht kreuzen sich Kandidaten
nur an gewöhnlichen aktiven Punkten. Dort kommen alle Buchstaben
vor. Bei einem dreifachen Buchstaben oder bei Mitten aus verschiedenen
Doppelpaaren ist die aufgespannte Fläche ausgezeichnet und als
Pfadfläche behalten. Sonst stehen beide Mitten auf demselben
Doppelbuchstaben $b$, das andere Doppel sei $a$. Die Fläche hat
außen $a$ doppelt und $b$ fehlt. Es gibt nur eine Knotengerade je
Richtung, da jeweils $b$ einzusetzen ist. Beide können nur dann
unmarkiert sein, wenn $a,b$ derselben Gruppe angehören
(Tauschregel). Daher gibt es höchstens $O(s^3(s+1)B)=o(qB)$
solche Kreuze. Markiere hier den Blocker mit zwei Zusatzsymbolen.
In beiden Erweiterungen durch eine Position von $a$ fehlt außen
$b$, also liegt die Markierung außerhalb aller drei ausgezeichneten
Flächen. Jede der zwei Achsen liefert entweder eine A-Buchung oder
zwei I-Inzidenzen. Damit gilt GQ auch hier. Diese lokalen Markierungen
verlangen keine Fortsetzung als Matching. Es verbleibt keine weitere
Art von Kreuzung.

**Robustheit gegen Ausdünnung.** Alle Würfel zusammen haben
$|\mathcal L|p/(p+1)$ Ecken, und jede Gerade trifft genau $p$
davon. Für beliebiges $M\subseteq\mathcal L$ mit $|M|=\Omega(B)$
folgt auf diesen Ecken
$$
 \sum_w W(w)^2\ge
 \frac{p(p+1)|M|^2}{|\mathcal L|},\qquad
 \sum_w W(w)=p|M|.
$$
Daher ist $\sum_{F\ \mathrm{Gitter}}u_Fv_F=\sum_w\binom{W(w)}2
=\Omega(p^2 B)$. Weglassen einseitiger Flächen ändert diese
Summe nicht. Auf den verbleibenden Gitterflächen ist
$(A_M+I_M/2)^2=(u_F+v_F)^2\ge4u_Fv_F$.
Das ergibt G2 mit $p^2/q=q^{1/5}$, während die ersten Momente
zusammen höchstens $2p|M|+o(qB)=o(qB)$ betragen. Insbesondere
tragen die Gitter die volle positive Dichte aus
[Dot §5.3](LEMMA_Z_GITTER_KOPPLUNG_DOT.md) im Sinne der
Geradenanzahl und der sauberen Pfaderweiterungen.

## 5. Exakter Bruch und Resthürde

[H] Außerhalb $C$ stehen für jede angeheftete Gerade $m+1$
gewöhnliche Symbole, davon eines doppelt. Sein Positionspaar ist
genau das Endpaar. Bei gleicher Außenbelegung wären sämtliche
Endpaare **gleich**. Die Rundenwahl macht sie dagegen disjunkt.
Schon die Gleichheit der Außenprojektionen an einem Kreuz scheitert,
obwohl alle Symbolwechsel entlang der Portwege innerhalb der
Schichten erhalten bleiben. Das erklärt auch den Unterschied zu
[Häufung §4](LEMMA_Z_HAEUFUNG_ASTRA.md), wo die gemeinsamen Enden
gerade das Hindernis waren.

[V] Für echte Arrays reicht nach (1) eine Schranke $O(q^2B)$
für die dort rückwärts kompatiblen Paare auf einer positiven
Auswahl. Sie müsste die Gleichheit der Außenprojektionen zusammen
mit den beiden Rücktransporten auswerten. Die Modellrechnung
schließt einen Beweis allein aus den Grad-, Zyklus- und
Momentbedingungen der Relaxierung aus. Ob die gemeinsame
Koordinateneinbettung die benötigte Schranke erzwingt, bleibt offen.
