# Astra · Vier Ansätze zur nichtlinearen MDS-Vermutung

**Strategieeinschätzung.** Ich würde die Definition des MDS-Codes beibehalten und die Beweisfrage für den unteren Rand neu stellen. Welche Verträglichkeitsbedingungen müssen die vielen lokalen Zerlegungen eines einzigen hypothetischen Codes gleichzeitig erfüllen?

Das Ziel ist der Ausschluss eines $(q+2,q^4,q-1)_q$-Codes für ungerades $q\ge5$. Durch Verkürzen würde daraus $n\le q+t-3$ für $4\le t<q$ folgen. Das wäre ein Fortschritt am Rand der Vermutung. Für die volle Schranke $n\le q+1$ blieben bei größeren Stärken weitere Fälle.

Meine ersten beiden Prioritäten sind ein allgemeiner Handbeweis über gekoppelte Fast-Einfaktorisierungen und eine vollständige Rechnung bei $q=11$ über maximale Tripelpackungen. Die Reihenfolge unten ist eine Einschätzung. Die Ausgangsbefunde stammen aus dem [ersten Bericht](T4_MOONSHOT_ASTRA.md) und dem [Zwei-Erzeuger-Bericht](T4_ZWEI_ERZEUGER_ASTRA.md).

## 1. Gekoppelte Fast-Einfaktorisierungen

**Handbeweis aus Geminis Skelett.** Normiere das Außenwort einer Laguerre-Schicht auf null. Die $q+1$ Koordinaten bilden die Menge $K$. Zu jedem Paar $AB$ gibt es genau ein Schichtwort $x_{AB}$ mit Nullstellen genau $A,B$. Fixiere $A$ und betrachte die $q$ Wörter $x_{AB}$ als Knoten, indiziert durch $B\ne A$.

Für jede Koordinate $P\ne A$ bleibt der Knoten $P$ allein, denn nur $x_{AP}$ hat dort eine Null. Alle anderen Knoten paaren sich nach gleichem Symbol in $P$. Das folgt aus den Restgraden 0 oder 2. Zwei Knoten können sich höchstens einmal paaren, da ihre Wörter schon in $A$ übereinstimmen. Die $q$ Matchings haben zusammen $q(q-1)/2$ Kanten und zerlegen somit den vollständigen Graphen auf den $q$ Knoten.

**Offene Frage.** Wie lassen sich die $q+1$ Fast-Einfaktorisierungen miteinander verträglich beschriften? Das Wort $x_{AB}$ gehört zugleich zur Faktorisierung bei $A$ und bei $B$. Hinzu kommen die vorgeschriebenen Wörter mit genau drei Nullstellen.

**Erster Test.** Für jedes $P$ und jedes Nichtnullsymbol müssen die zugehörigen Paarwörter auf $K\setminus\{P\}$ disjunkte Zyklen bilden. Ich würde prüfen, ob sich entlang dieser Zyklen eine Paritätsbedingung für die Matchings herleiten lässt, die auch nach beliebiger Umbenennung der Symbole gilt. Der entscheidende Test wäre, ob die Tripelwörter eine damit unvereinbare Parität erzwingen. Eine solche Identität ist bislang offen.

## 2. Maximale 17er-Packungen bei q = 11

**Handbeweis.** An einem Erzeuger bilden die 165 Tripel zehn partielle Steiner-Tripelsysteme auf elf Punkten. Jede Klasse hat 15, 16 oder 17 Tripel. Gegenüber $10\cdot17$ fehlen insgesamt fünf Tripel. Also haben mindestens fünf Klassen Größe 17. Jede davon lässt vier Kanten übrig, die wegen der Restgrade einen Viererzyklus bilden.

**Rechenbefund.** Keine der 22 000 Färbungen für die fest gewählte Wirkung von $C_5$ hat einen Partner, selbst bei freier Wahl der Gegenseite. Die allgemeine SAT-Rechnung blieb offen. Entscheidend für die nächste Rechnung ist daher, wie viel der ersten Färbung vorgegeben sein muss, damit die Partnersuche handhabbar wird.

**Erster Test.** Alle Isomorphietypen einer 17er-Packung bestimmen und die möglichen Lagen des zweiten Ankers unter ihrer Automorphismengruppe unterscheiden. Je Typ zunächst eine Klasse fixieren, dann eine zweite. Nach jedem Schritt messen, wie viele Gegenklassen übrig bleiben und ob sie noch eine exakte Überdeckung erlauben. Für überlebende Fälle einen dritten Erzeuger hinzunehmen. Die Symmetrie einer Startpackung darf dabei nur zur Auswahl von Repräsentanten dienen. Die fertige Färbung kann asymmetrisch sein.

## 3. Zwei vollständige Laguerre-Schichten

**Handbeweis.** Fixiert man dieselbe Spalte des hypothetischen Codes auf zwei verschiedene Symbole und streicht sie, erhält man zwei Laguerre-Ebenen auf denselben Erzeugern. Für Kreise $C$ der ersten und $D$ der zweiten gilt $|C\cap D|\le3$, denn vier gemeinsame Einträge würden den Index 1 verletzen.

**Offene Frage.** Können zwei solche Ebenen existieren? Ein Ausschluss würde für das MDS-Ziel genügen, selbst wenn eine einzelne Ebene ein Außenwort zuließe.

**Erster Test.** Die Matrix $M_{CD}=|C\cap D|$ gemeinsam mit den Schnittmatrizen innerhalb beider Schichten untersuchen. Für zwei Kreise der ersten Schicht würde ich die Verteilung ihrer gleichzeitigen Treffer in der zweiten nach ihrem gegenseitigen Schnitt aufteilen. Erst wenn daraus zusätzliche Einschränkungen über die bekannten Momente hinaus folgen, würde ich ein semidefinites Programm aufbauen.

## 4. Universelle Schranke für den Überdeckungsradius

**Vermutung.** Für jede Laguerre-Ebene $L$ ungerader Ordnung $q\ge5$, aufgefasst als Code, gilt

$$
\rho(L)=\max_w\min_{C\in L}d_H(w,C)\le q-3.
$$

**Handbeweis der Umformulierung.** Bei Wortlänge $q+1$ bedeutet die Schranke, dass jede Transversale von einem Kreis in mindestens vier Punkten getroffen wird. Damit wäre bereits ein einziges Außenwort ausgeschlossen. Für miquelsche Ebenen folgt dies aus Bisi–Rinaldi, Proposition 2, siehe [Literatur im ersten Bericht](T4_MOONSHOT_ASTRA.md). Der allgemeine Fall ist offen.

**Erster Test.** Die Kreise nach Trefferzahl mit einer hypothetischen Transversale aufteilen und zwischen diesen Klassen die Tangentialrelation zählen. Zu prüfen wäre, welche Spektralschranken allein aus den Laguerre-Axiomen oder der Verbindung zu verallgemeinerten Vierecken folgen. Jede aus dem klassischen Modell übernommene Identität braucht eine eigene Begründung für beliebige Ebenen. Das stärkere geometrische Ziel macht diesen Weg besonders interessant, erhöht aber auch das Risiko.
