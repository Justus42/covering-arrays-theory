# Lemma Z: Agreement-Pilot – Wächter, Porttransport und globale Packung

**Urteil zuerst.** Ein neuer typfreier Satz schließt eine Klasse konzentrierter Rand-4-Modelle aus: Die gemeinsamen Symbolprojektionen der schweren Flächen sind, mit zufälliger Orientierung und sogar mit achsenspezifisch gewählten Wächtern, auf $o(q)$ Achsen asymptotisch gleichverteilt. Bei einer festen positiven Achsenfraktion folgt noch eine quantitative Dichtebeschränkung. Ein durch subexponentiell viele permutative Modelle beschriebener schwerer Kern fällt damit selbst bei $o(q)$ fehlerhaften Symbolen.

Die Methode der lokalen Übereinstimmung hat aber eine präzise Grenze: Eine einzige Symbolverdrehung liefert ein System **echter Koordinatenflächen über allen $q+2$ Achsen**, in dem jeder Portknoten bis auf höchstens einen Anschluss vollständig ist, aber die fehlenden Symbole nicht annähernd konstant transportiert werden. Und bei natürlicher Dichte kann eine Überlagerung von Portsystemen selbst fast alle kleinen Projektionen perfekt nachahmen, ohne bei verschwindender lokaler Fehlerquote in eine vollständige Geometrie reparierbar zu sein. Der globale Viererkreis-/Oktaedertest unterscheidet diese Überlagerung tatsächlich. **Weder ein fester Abstand zu 4 noch Lemma Z allgemein folgt.**

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| U: Wächterungleichung und bedingte Orientierungs-Gleichverteilung | H/Ü, N | Rand 4, alle Alphabete, geradeneinfach; asymptotisch Nr. 455/457 |
| U': Totalvariation zur Gleichverteilung auf beliebigen $o(q)$ Wächterachsen, Dichtebeschränkung bei festem Achsenanteil | H/Ü | keine Modellannahme |
| P: Ausschluss subexponentiell vieler relabelter Permutationsmodelle, robust gegen $o(q)$ defekte Symbolstellen | H | positive Rand-4-Portmasse, Wächter mit $\alpha q$ Achsen, $0<\alpha<1$ |
| T: Rotation der zwei Löcher und exakter Transport eines Permutations-Portblocks; Robustheitskonstante höchstens $3q$ | H, N | vollständige Permutationskomponente an einem festen Anker; zusätzliche Quellenübereinstimmung |
| TW: explizite Verdrehung aller Flächen, höchstens ein fehlender Anschluss je Fläche, alle Symbolports injektiv; globale Reparatur des fehlenden Symbols bei festgehaltenem Anker erfordert asymptotisch 1/2 der Werte | H, N | echte Flächen, aber **kein** behauptetes Array $S$ |
| R: Gegenmodell zur dimensionsfreien Portreparatur bei natürlicher Knotenzahl $8B/q^2$, auch mit uniformen Wächtermarginalen bis zu jeder festen Achsenfraktion | H, N | ein fester Anker, echte geometrische Geraden; nicht der globale Rand |
| C: zufällige Überlagerung solcher Portsysteme verfehlt den Viererkreis-Test mit Anteil $1-e^{-1}+o(1)$ | H, N | Zufallsmodell, nicht beliebige gezielte Packung |
| Erzwingung der globalen Struktur / fester Abstand zu 4 | V, offen | nicht als erreicht ausgegeben |

**Arbeitsstand:** 31.12.2026, main von [covering-arrays-theory, cdc3fe9d](https://github.com/Justus42/covering-arrays-theory/commit/cdc3fe9d1b03b0ab53f47a2e1625f100bd37e119), THEOREMS bis Nr. 458. Nur lesend. H = eigene Herleitung, N = eigene Nachrechnung (exakte kleine Kontrollfälle), Ü = übernommener Eingang, V = Vermutung bzw. nächster Angriff. Eigene Aussagen sind noch nicht fremd gegengelesen. Lean nicht ausgeführt.

## 1. Was die externe Mathematik hier anbietet [Ü/H]

1. Dinur–Filmus–Harsha, [Agreement tests on graphs and hypergraphs](https://arxiv.org/html/1711.09426), insbesondere Theorem 1.2, Lemma 1.4 und §3, Theorem 3.1 (Original gelesen). Das sind Konsistenztests auf gleichverteilten Teilmengen mit zufälligem gemeinsamem Ausschnitt, nicht bloß auf Nachbarkanten eines beliebigen Graphen. Beim eindimensionalen Test steht im Fehlerterm der Faktor $1/\min(t/k,1-t/k)$, wenn die Überlappungsgröße $t$ an die lokale Größe $k$ heranrückt. Die Reverse Union Bound hilft, einen ganzen Teil von Unstimmigkeiten durch Stichproben zu erkennen. Übertragbar sind konditionale Fehlerrechnung, die Wahl gemeinsamer Koordinatengruppen und die Frage nach einer globalen Dekodierung. Ein direktes Einsetzen in Nr. 457 ist nicht legitim: Die lokalen Views hängen von den Symbolen *außerhalb* des Schnitts ab, und es gibt noch keine dimensionsfreie Langstreckenübereinstimmung. §3 liefert eine konkrete, injektive Gegenprobe gegen einen solchen Kurzschluss.
2. Dikstein–Dinur, [Coboundary and cosystolic expansion without dependence on dimension or degree](https://eccc.weizmann.ac.il/report/2023/043/) (Originalseite und Abstract gelesen), arbeiten mit Einschränkung von Farbklassen. Gotlib–Kaufman, [List Agreement Expansion from Coboundary Expansion](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ITCS.2023.61), Abstract: bloße paarweise Übereinstimmung mehrerer Listen ist nicht die versprochene globale Liste. Die Voraussetzungen einer geeigneten expandierenden Struktur sind entscheidend. Keine der beiden Arbeiten wird als fertiger Satz für unsere Portgraphen benutzt. §4 zeigt, warum wir diese Voraussetzung nicht aus hoher Portdichte allein ableiten dürfen.
3. Grishin–Zabokritskiy, [Quantitative Tiling Stability From Quadratic Discrepancy In Hamming Spaces](https://arxiv.org/html/2608.25716v3), v3 vom 05.11.2026, §2 und §§7–8 gelesen. Die Arbeit vergleicht quadratische Kugelabweichungen über alle Radien, insbesondere bei perfekten Codeparametern. Sie kontrolliert Fehler des Vielfachheitenprofils, nicht automatisch die Distanz zu einem exakten Code; diese Frage steht ausdrücklich am Schluss. Für unser Rand-4-Problem sind die gewöhnlichen Zweipunktmomente bereits sehr weit ausgeschöpft (Nr. 386/387, Glied, Rand 4). Kein direkter neuer Vorfaktor aus dem Stabilitätssatz. Der Vergleich mit einer neuen Referenzpackung (§5) ist hingegen sinnvoll.
4. Alpöge–Anonymous–Claude: [lesbare Edition bei Andrew Sutherland](https://github.com/AndrewVSutherland/alpoge-anon-claude), [Sernau-Edition](https://github.com/lsernau/abc-lean), [MIT-Verifikation](https://math.mit.edu/~drew/alpoge-anon-claude/release/index.html), [Rubinsteins Beschreibung vom 19.12.](https://math.uwaterloo.ca/~mrubinst/alpoge_41_statements/), [Askianakis](https://arxiv.org/html/2612.00887v1). Readmes, Beschreibung, Verifikationsübersicht und Askianakis-Abstract/Einleitung/Gliederung gelesen, nicht die Millionen Lean-Zeilen ausgeführt oder Satz für Satz überprüft. Die fruchtbare Lehre ist die Suche nach einem gemeinsamen mathematischen Objekt, das mehrere notwendige Rechnungen trägt, sowie die Trennung von exakter Satzformulierung und Kontrolle. Hier ist dieses Objekt der gemeinsam markierte Porttransport samt Wächter. Eine arithmetische Wittkoordinaten-Ungleichung wird nicht in die Kombinatorik umgedeutet; ein direkter mathematischer Transfer von Alpöges zahlentheoretischen Sätzen ist noch nicht identifiziert.

## 2. Satz U: globale Wächterprojektion

### 2.1 Eingang und Notation [Ü]

Sei $n=q+2,\ B=q^q,\ Q=B/q^2,\ V=q^n=q^2 B$. Es sei $S$ geradeneinfach und blockiere alle Koordinatenflächen, mit $|S|=B+(4+o(1))Q$. Schwere Flächen und reguläre Dreierschnitte genau wie in Nr. 455 und 457 (G, Rand 4). Behalte die schweren Flächen wie in Rand4 §2 und in der vorigen Lieferung GITTER_KOPPLUNG §3.2. Ein Portknoten ist $v=(i,F_{ij})$: nach Löschen von $i$ eine $j$-Gerade im Raum der übrigen $q+1$ Achsen. Die Farbe ist $j$. Zwei Knoten $F_{ij},F_{ik}$ desselben Ankers $i$ sind verbunden, wenn der gemeinsame reguläre $ijk$-Schnitt drei behaltene schwere Flächen hat und die Schnittgerade auf $i$ Grad genau zwei besitzt.

Schreibe $G_i$ für diese Graphen und $M_i$ für ihre Knotenzahlen. Jeder Knoten hat höchstens einen Anschluss je anderer Farbe und je Symbol der freien Koordinate. Die übernommenen globalen Bilanzen sind

$$
 M=\sum_i M_i=(8+o(1))B/q,\qquad
 \Delta=\sum_i\sum_{v\in G_i}(q-\deg v)=o(B).
$$

Die zweite folgt aus den $o(B)$ verlorenen Flächen-Schnitt-Inzidenzen und dem Konzentrationsausschluss $R_*=o(B)$. Am gleichverteilten Raumpunkt $y$ ist $H_i(y)$ der Link von Achse $i$: Kanten $jk$, deren $ijk$-Schnitt durch $y$ regulär ist (Nr. 455, §5). Ein Portgraphanschluss ist eine solche Kante auf dem ganzen Dreierwürfel. Es gilt

$$
 L=\sum_i\mathbb E_y\left|\ |H_i(y)|-4\ \right|=o(q).
$$

Denn der Link ist bis auf einen verschwindenden Anteil gleichverteilter Achse-Punkt-Paare ein Viererkreis; sein Gesamtmittel ist $4+o(1)$ je Achse. Beide Aussagen zusammen implizieren die absolute Abweichung, auch ohne punktweise obere Schranke.

### 2.2 Wächterungleichung [H]

Für jede Achse $i$ wähle **beliebig und in Kenntnis des Arrays** eine feste Achsenmenge $R_i\subseteq[n]\setminus\{i\}$, mit $|R_i|\le r<q$, und eine beliebige Menge $A_i\subseteq[q]^{R_i}$. Setze $a_i=|A_i|/q^{|R_i|}$.

Sei $C$ die Zahl der Knoten $(i,F_{ij})$, für die $j\notin R_i$ und der auf $R_i$ festgelegte Symbolvektor in $A_i$ liegt. Dann gilt die exakte Ungleichung

$$
 \boxed{ (q-r) C\ \le\ \Delta+
       {2B\over q}\left(4\sum_i a_i+L\right). }\tag{U}
$$

**Herleitung.** In einem gezählten Knoten führen mindestens $q-r-(q-\deg v)$ Anschlüsse in Farben $k\notin R_i$. Da entlang eines Anschlusses nur die alte und neue freie Koordinate umgestellt werden, bleibt der Wächter unverändert. Also endet jeder solche Anschluss wieder in einem gezählten Knoten. Mindestens $((q-r)C-\Delta)/2$ ungeordnete Anschlüsse werden so gezählt. Ihr jeweiliger Dreierwürfel enthält $q^3$ Punkte, alle mit $y_{R_i}\in A_i$. Die Summe dieser Punkt-Link-Inzidenzen ist höchstens

$$
 V \sum_i \mathbb E[1_{A_i}(y_{R_i})|H_i(y)|]
 \le V (4\sum_i a_i+L).
$$

Da $V/q^3=B/q$, folgt (U). Der Beweis setzt kein zufälliges/unabhängiges Modell für die Wächter oder für die Flächen voraus. Es sind beliebige Mengen von gemeinsamen Symbolwerten.

### 2.3 Bedingte Orientierungs-Gleichverteilung [H]

Setze $J_i=[n]\setminus(\{i\}\cup R_i)$, $m_i=|J_i|$, $M_{i,j,a}$ = Zahl der Knoten Farbe $j\in J_i$ mit Wächterwert $a$; setze $M_{i,a}=\sum_{j\in J_i}M_{i,j,a}$. Bei festen $i,j,k,a$ bilden die Portanschlüsse zwischen den betreffenden Farbklassen ein Matching und erhalten $a$. Die Anzahl Knoten, die keinen solchen Anschluss haben, bezahlt die Differenz der Klassenstärken. Über alle Paare $j,k$ und Werte $a$ ergibt das

$$
 \sum_{i,a}\sum_{j\in J_i}
   |M_{i,j,a}-M_{i,a}/m_i|
 \le {2\Delta\over q+1-r}.\tag{UC}
$$

Genau: je $i,a$ durch Mittelung über $k$ links höchstens $m_i^{-1}\sum_{j,k}|M_{i,j,a}-M_{i,k,a}|$, und die Summe über ungeordnete Paare ist höchstens der gerichtete Portverlust. Dieselbe Rechnung mit $R_i=\varnothing$ zeigt, dass die Zahl der Knoten mit $j\in R_i$ höchstens $rM/(q+1)+2\Delta/(q+1)$ ist.

**Korollar U'.** Für $r=o(q)$ ist die Verteilung eines gleichverteilten Portknotens, nach Ausschluss des Ereignisses $j\in R_i$, auf $(i,j,a)$ in Totalvariation $o(1)$ von folgender gemeinsamer Referenzverteilung entfernt: $i$ gleichverteilt, $j$ gleichverteilt in $J_i$, $a$ gleichverteilt in $[q]^{R_i}$, unabhängig von $j$ bei festem $i$. Beweis: (U), dividiert durch $M$, gibt für **jede** Wahl von $A_i$ die obere Schranke $n^{-1}\sum a_i+o(1)$, mit uniformem Fehler; die fehlende Masse ist $o(1)$. Durch Wahl der Mengen positiver Differenzen erhält man Totalvariation, anschließend (UC). Das umfasst auch die Vereinigung mehrerer Kontrollen, solange die Zahl der insgesamt fest gewählten Wächterachsen $o(q)$ bleibt. Anders als bei einem bloßen Mittel über zufällige Anchors darf die Wahl achsenspezifisch und datenabhängig sein.

Für $r\le\alpha q$, $0<\alpha<1$ fest, folgt noch

$$
 {C\over M}\le {(1+o(1))\over 1-\alpha}\,{1\over n}\sum_i a_i+o(1).
 \tag{U-alpha}
$$

Der Nenner $1-\alpha$ ist wesentlich; keine Totalvariation $o(1)$ für linear viele Wächterachsen behauptet. Für die verbleibende Masse mit $j\notin R_i$ liefert (UC) weiter die bedingte Uniformität. Das ist kein Satz über die Zahl *aller* Zeilen, sondern über die durch schwere Flächen und reguläre Kopplungen getragene Masse.

### 2.4 Korollar P: exponentieller Modellpreis [H]

Eine Permutationskarte bedeutet hier: achsenweise Symbolpermutationen, unter denen die festen Symbole der Fläche paarweise verschieden sind. Das ist genau die Eigenschaft des Ausgangsmodells in Rand4 §4. Beschränke eine solche Karte auf $r=\lfloor\alpha q\rfloor$ Wächterachsen. Ihr Wächterträger hat relativen Umfang

$$
 { (q)_r\over q^r}
 =\exp(-q I(\alpha)+o(q)),\qquad
 I(\alpha)=\alpha+(1-\alpha)\log(1-\alpha)>0.
$$

Auch bis auf $b=o(q)$ falsche Stellen bleibt dieser Umfang $\le\exp(-qI(\alpha)+o(q))$: Wähle die $s\le b$ entfernten Stellen, lasse diese beliebig und fordere Verschiedenheit auf $r-s$ Stellen; summiere $\binom r s(q)_{r-s}/q^{r-s}$. Die Binomialsumme kostet $\exp(o(q))$.

Seien für jedes $i$ bei festem $R_i$ höchstens $K$ solcher Karten erlaubt, auch verschiedene Karten je $i$. Dann trägt die Vereinigung aller so erklärten Knoten mit $j\notin R_i$ höchstens

$$
 {1+o(1)\over1-\alpha}\,\min(1,K\exp(-qI(\alpha)+o(q)))+o(1)
$$

der gesamten Portmasse. Für einen festen positiven Anteil sind also $K\ge\exp(q I(\alpha)-o(q))$ nötig. Insbesondere reichen subexponentiell viele Karten nicht. Auch für $r=o(q)$ mit $r/\sqrt q\to\infty$ und ohne Symbolfehler kostet Verschiedenheit $\exp(-r(r-1)/(2q))$; eine entsprechend kleine Kartenzahl fällt.

**Abgrenzung:** Es muss auf *einem* gemeinsam festgelegten Wächter $R_i$ je Anker erklärt werden. Wähler, die für jeden einzelnen Knoten erst eine günstige andere Achsenmenge aussuchen, werden nicht erfasst. Bei linear vielen Wächterachsen zählen wir nur die Knoten, deren freie Orientierung außerhalb davon liegt. Kennt man eine Modellbeschreibung für die ganzen festen Symbolwörter, bleibt ein positiver Anteil: z. B. wähle für jeden $i$ einen zufälligen Wächteranteil $\alpha$, dann liegt im Mittel $1-\alpha$ der so erklärten Knoten außerhalb. Die Karten dürfen auf die gewählten Wächter eingeschränkt werden. Kein Ausschluss exponentiell vieler Karten, keine Behauptung, jedes Randarray habe eine solche Permutationsbeschreibung.

## 3. Permutationskomponente: exakt klebbar, aber nicht mit dimensionsfreiem Fehler

### 3.1 T — fehlendes Symbol als gemeinsamer Parameter [H]

Fixiere den Anker $i$ und $q+1$ andere Achsen. In einer vollständigen Permutationskomponente (nach festen Symbolumbenennungen) hat ein Knoten eine freie Stelle und an allen $q$ anderen Stellen die $q$ verschiedenen Symbole. Jeder andere Farbport stellt die freie Stelle um und füllt die alte mit dem Symbol der neu freien Stelle. Eine Kante hat zwei freie Stellen und $q-1$ verschiedene feste Symbole. Sei $t$ das einzige fehlende Symbol. Der zugehörige reguläre Dreierschnitt besitzt eine dritte schwere Fläche, deren $i$-Symbol $\lambda_t(w)$ sei. Dabei ist $w$ das Wort mit zwei Löchern.

Fülle die beiden Löcher mit zwei **verschiedenen** bereits vorkommenden Symbolen. Es entsteht ein Wort mit zwei Doppelpaaren. Durch Entfernen je einer Stelle aus jedem Paar entstehen vier Kantenwörter mit demselben $t$. Der Link des Punktes auf der ursprünglichen $i$-Geraden enthält die vier Kanten eines $C_4$. Wenn diese Kanten alle vom selben eindeutigen Doppeltreffer auf der $i$-Geraden stammen (genau die Quellenbedingung in G, §5), müssen die vier $\lambda_t$-Werte übereinstimmen.

Ein beliebiges Umsetzen eines Lochs in $w$ auf eine besetzte Stelle wird durch eine solche Viererprobe realisiert: Wähle zusätzlich ein anderes bereits vorkommendes Symbol für das zweite Loch. Alle Wörter mit denselben $q-1$ Symbolen und zwei nicht unterscheidbaren Löchern sind durch solche Lochtauschzüge verbunden. Jede Permutation der $q+1$ Plätze lässt sich mit höchstens $q$ Transpositionen erzeugen, die sich mit je höchstens drei Lochtauschzügen (ein Loch als Puffer) ausführen lassen. Also ist bei **exakter** Viererübereinstimmung $\lambda_t$ nur von $t$ abhängig. Für einen Knoten mit einem Loch laufen bei seinen $q$ verschiedenen Anschlüssen die fehlenden Symbole einmal durch alle $q$ Symbole. Die Schnittgeraden in der zweiten freien Richtung müssen verschieden sein; deshalb sind $\lambda_t$ paarweise verschieden. Die Zuordnung ist eine Symbolpermutation auf Achse $i$.

Folge: Ergänzt man die Komponente nach der Quellenregel, entsteht die volle Permutations-Flächenfamilie auf allen $q+2$ Achsen: für jedes Paar freier Achsen sind die $q$ anderen Symbole verschieden, nach den insgesamt $q+2$ festen Umbenennungen.

### 3.2 Quantitative Grenze [H]

Für jedes $t$ sei $\varepsilon_t$ der Anteil der Lochtauschkanten, auf denen die Werte verschieden sind (gerichtete gleichverteilte Kante). Der Lochtauschgraph ist vertex- und kantentransitiv unter Platzpermutationen. Wähle unabhängige gleichverteilte Zustände $x,z$, einen Weg der Länge höchstens $3q$ zwischen beiden, und wende darauf eine unabhängige gleichverteilte Platzpermutation an. Jede vorhandene Wegkante ist dann gleichverteilt. Die Union Bound gibt

$$
 1-\max_a\Pr(\lambda_t=a)
 \le \Pr(\lambda_t(x)\ne\lambda_t(z))
 \le 3q\varepsilon_t.\tag{T}
$$

Wird stattdessen ein gleichverteiltes Doppelpaarewort mit fehlendem $t$ getestet, sei $\delta_t$ der Anteil mit nicht konstanten vier Werten. Kanten der Viererprobe sind durch Symmetrie gleichverteilt im Lochtauschgraphen. Es gilt $\varepsilon_t\le\delta_t\le4\varepsilon_t$, und (T) gilt mit $\delta_t$ rechts. Ein Fehler $o(1/q)$ würde daher die fehlende Symbolzuordnung im Mittel bis auf $o(1)$ erzwingen. Ein bloßes $o(1)$ genügt nicht. Das entspricht dem Überlappungsfaktor in Agreement Tests, Theorem 3.1; hier ist der Verlust an $q$ durch die Geometrie selbst gegeben.

### 3.3 TW — injektive Verdrehung auf allen Achsen [H, N]

Gegenprobe mit tatsächlichen Koordinatenflächen, nicht nur abstrakten Graphen. Nenne die ausgezeichnete Achse 0, die übrigen $m=q+1$ Achsen $1,\ldots,m$, und das ausgezeichnete Symbol 0. Teile die gewöhnlichen Achsen in zwei Mengen $P$, $P^c$ der Größen $h=\lfloor m/2\rfloor$, $m-h$. Sei $\pi$ eine zyklische Permutation aller $q-1$ Nichtnullsymbole, die 0 festlässt, $q\ge3$.

Behalte alle Flächen $F_{0j}$ der unverdrehten Permutationskomponente. Für $F_{jk}$, $j,k\ne0$, seien die $q-1$ übrigen gewöhnlichen Symbole verschieden und $t$ fehle. Setze das Symbol an 0 auf

$$
 \lambda_t(w)=
 \begin{cases}
 t,&t=0\text{ oder }\operatorname{pos}_w(0)\notin P,\\
 \pi(t),&t\ne0,\ \operatorname{pos}_w(0)\in P.
 \end{cases}
$$

An jedem vollständigen Knoten des Ankers 0 ist die Position von 0 bei allen Anschlüssen mit $t\ne0$ dieselbe. Der Anschluss mit $t=0$ hat Wert 0. Alle $q$ Werte sind folglich verschieden: **die zusätzliche Symbolinjektivität für alle $t$ gleichzeitig bleibt erhalten**.

Die gleiche Flächenmenge erfüllt auch global die Portgeometrie fast exakt. Ein Dreierschnitt mit Achse 0 hat stets drei Flächen, wenn die übrigen Symbole verschieden sind. Bei einem Dreierschnitt ohne 0 sind die $q-2$ übrigen gewöhnlichen Symbole fest. Falls eines doppelt vorkommt, gibt es keine Fläche. Sind sie verschieden und enthalten 0, dann entscheidet eine einzige gemeinsame Permutation $\pi$ oder id, welches der beiden fehlenden Symbole der Schnitt mit dem festen 0-Wert erlaubt; es gibt entweder genau drei Flächen oder keine. Fehlt 0, sind die beiden fehlenden Symbole 0 und $b\ne0$. Bei festem 0-Wert 0 ergänzen alle drei Orientierungen das Symbol $b$. Bei anderen Werten ergänzt jede Orientierung 0 genau dann, wenn ihr für diese Ergänzung festzulegender Platz in der richtigen Gruppe liegt. Liegt die Menge der drei Plätze ganz in einer Gruppe, bleibt es bei einem weiteren regulären Schnitt. Sonst zerfällt genau ein regulärer Schnitt in zwei irreguläre Schnitte mit einer bzw. zwei Flächen.

Für jede Fläche mit freiem Paar $j,k$, $0\notin\{j,k\}$, können nur Erweiterungen an der Position des Symbols 0 (falls dieses gewöhnlich festliegt) irregulär sein. Für alle anderen Erweiterungen ist der Symbolport das festgelegte Symbol der erweiterten Stelle, für die Erweiterung über die ausgezeichnete Achse ist es das fehlende Symbol $t$. Für die möglicherweise irreguläre Erweiterung ist der eventuelle Anschluss ebenfalls genau am Symbol 0. Bei Flächen mit freier Achse 0 sind die Ports in der gewöhnlichen Richtung wegen der Permutationseigenschaft verschieden und in Richtung 0 wegen der Injektivität der $\lambda_t$ verschieden. Die Ports sind daher auf beiden Flächenrichtungen paarweise verschieden. Keine Gerade hat mehr als zwei Flächen; hätte sie drei, lägen zwei Partnerflächen in zwei verschiedenen Erweiterungen durch dieselbe Gerade. Die Flächen an einem Dreierschnitt sind orientierungsweise eindeutig. Damit fehlt höchstens **ein** Schnitt je Fläche und höchstens **ein** Port je Anker-Flächen-Knoten. Es ist eine globale Flächenfamilie der Größe $\binom{q+2}{2}q!$.

Der genaue Zahlpreis: Setze

$$
 s_*=\big[\binom m3-\binom h3-\binom{m-h}3\big](q-1)! .
$$

Es entfallen $s_*$ ursprünglich reguläre Schnitte, und $2s_*$ irreguläre entstehen. Genau $3s_*$ Flächen haben nur $q-1$ reguläre Erweiterungen, die anderen $q$. In den irregulären Schnitten bleiben vier der sechs ehemaligen Grad-2-Inzidenzgeradenzuweisungen ohne zweite Fläche (die beiden Flächen des 2er-Schnitts teilen ihre Schnittgerade). Es gibt deshalb genau $4s_*$ Grad-1-Geraden. Alle übrigen Grad-2. Das ist auch direkt enumeriert, ohne diese Zahlen als Eingabe zu nehmen.

Im Mittel über $t$ ist der Anteil nichtkonstanter Lochtauschkanten

$$
 \bar\varepsilon={1\over q}\,{2h(m-h)\over m(m-1)},\qquad
 \bar\delta=2\bar\varepsilon.
$$

Denn nur ein Tausch des ausgezeichneten Symbols 0 ändert seine Position; im nichttrivialen Fall $t\ne0$ ist diese Tauschchance $1/(q-1)$ und die beiden Positionen müssen in verschiedenen Gruppen liegen. In einer Viererprobe kommt 0 mit Wahrscheinlichkeit $2/(q-1)$ doppelt vor. Der Abstand zur jeweils häufigsten konstanten Zuordnung ist dagegen

$$
 {q-1\over q}\,{h\over m}\longrightarrow1/2.
$$

Damit ist eine dimensionsfreie Stabilität von T **auch bei allen injektiven Symbolports und über sämtliche Achsen fast vollständig regulärer Flächengeometrie** widerlegt. Der Abstand bezieht sich auf die Wertzuordnung bei festgehaltener Ankerkomponente; ich behaupte keine Schranke gegen Reparaturen, die die Ankerkomponente entfernen. Die Familie ist viel zu dünn, um alle Rand-4-Bilanzen zu erfüllen. Keine Wortmenge $S$ mit Blockierung, keine tatsächlichen Doppeltreffer und keine Gleichheit des zweiten Treffermoments behauptet.

## 4. Reparaturgrenze bei der richtigen Portdichte

### 4.1 Ein fehlender Farbport [H]

Dieser zweite Gegenversuch benutzt echte **projizierte Geraden** am festen Anker $i$. Gewöhnliche Farben $1,\ldots,q$, Sonderfarbe $e$; alle ursprünglichen Geraden haben gewöhnliche freie Stelle $j$, festen $e$-Wert $a$ und an den anderen $q-1$ gewöhnlichen Stellen eine Permutation der Symbole $0,\ldots,q-2$ (achsenweise relabelt). Alle $q$ Symbole sind auf einer freien Geraden zugelassen. Es sind $N_0=q!$ Geraden. Jede hat $q-1$ reguläre Anschlüsse an die anderen gewöhnlichen Farben, alle verschieden, und keinen Anschluss an $e$. Jedes Punktwort im Schnitt $e=a$ liegt auf höchstens zwei dieser Geraden.

Eine vollständige geometrische Portfamilie muss zu jedem behaltenen ursprünglichen Knoten auch einen Anschluss an $e$ besitzen. Eine neu hinzugenommene $e$-Gerade kann **höchstens eine** der ursprünglichen Geraden mit $e$-Wert $a$ bedienen: ihre Portsymbole sind verschieden. Folglich kostet jede Reparatur in eine vollständige Portfamilie mindestens $N_0$ Editierungen (entfernte plus hinzugefügte Geraden), denn für jeden behaltenen ursprünglichen Knoten braucht man eine neue $e$-Gerade. Die leere Familie kostet genau $N_0$, wenn man sie als zulässiges vollständiges, aber leeres Modell mitzählt. Lokaler Verlust nur $1/q$. Der einzelne Farbverlust ist in einem bloßen Mittel über alle Ports unsichtbar.

### 4.2 Dichte und Wächtermarginalen gleichzeitig [H]

Nun $B=q^q$, wähle $K=\lfloor8B/(q^2q!)\rfloor$ unabhängig relabelte Kopien, jeweils mit eigenem $e$-Wert gleichverteilt in $[q]$, und in jeder gewöhnlichen Achse unabhängig eine gleichverteilte zyklische Symbolverschiebung. Die rohe Knotenzahl $N=Kq!\sim8B/q^2$ ist gerade die Rand-4-Größenordnung an einem typischen Anker (aus $|H_i|\approx4$ und Portbilanz). Kein Anspruch, dass alle Anker eines Arrays dieselbe Kopplung gleichzeitig besitzen.

Zähle $I'$ als Paare von Geraden-Punkt-Inzidenzen verschiedener Kopien mit gleichem gewöhnlichem Wort, ungeachtet des $e$-Wertes. Eine Kopie besitzt $qN_0$ Inzidenzen. Für zwei Kopien liegen die resultierenden gewöhnlichen Wörter unabhängig gleichverteilt in $[q]^q$. Daher

$$
 \mathbb E I'=\binom K2 q^2N_0^2/B\le q^2N^2/(2B)=O(N).
$$

Zähle $I$ nur Paare mit gleichem $e$-Wert. Dann $\mathbb E I=\mathbb E I'/q$. Man kann also Kopien mit $I'=O(N), I=o(N)$ gemeinsam wählen (Markov). Das Entfernen identischer Geraden kostet höchstens $I/q=o(N)$: jede Identität bringt $q$ Kollisionen. Alte Anschlüsse können nur verlorengehen, wenn eine identische Gerade wegfällt, eine andere Gerade einer der zwei Orientierungen im gemeinsamen Zweierwürfel auftaucht oder am Schnittpunkt eine dritte Gerade liegt. Im zweiten Fall schneidet die störende Gerade den anderen Endknoten; im dritten einen der beiden am alten Schnittpunkt. Jede Fremdkollision kann nur konstant viele solche alten Anschlussverluste erklären (je Endknoten höchstens ein alter Anschluss für die Farbe der Fremdgeraden und einer am Schnittpunkt). Mit einem großzügigen Preis von sechs verlorenen ungerichteten Kanten je Fremdkollision einschließlich der Duplikate ergibt sich für das Vereinigungsregister

$$
 \Delta_{\rm port}\le N+12 I=(1+o(1))N .
$$

Wir benutzen nur eindeutig markierte gewöhnliche Zweierwürfel mit genau einer Gerade je beteiligter Orientierung und Grad zwei am Schnittpunkt. Das garantiert Symbol- und Farbeninjektivität: falls zwei Kandidaten derselben Zielfarbe vorhanden wären, wäre die Orientierung im betreffenden Würfel nicht eindeutig. Also fehlen relativ $O(1/q)$ der Ports. Das hohe lokale Inzidenzmoment ist klein: hatte ein Punkt rohe Vielfachheit $d\ge3$, trägt jede Kopie höchstens zwei dazu bei; mindestens $d^2/5$ der Paare sind kopienübergreifend (direkt für $d=3,4$, allgemein aus $\sum d_c^2\le2d$). Folglich $\sum_{d\ge3}d^2\le5I=o(N)$ im Bereich gleicher $e$-Werte, nach Duplikatlöschung erst recht. Das ist das Moment der **Geraden-Punkt-Inzidenzen** in diesem Modell, nicht das Kugeltreffermoment von $S$.

Die Wächtermarginalen können zugleich fast gleichverteilt sein, sogar auf $|R|\le\alpha q$, $\alpha<1$ fest. Bedingt auf eine gewöhnliche Farbe $j\notin R$ liefert jede Kopie auf $r$ gewöhnlichen Wächterstellen die Gleichverteilung auf $(q-1)_r$ Symbolvektoren, nach ihren Verschiebungen; falls $e\in R$, ist dort ihr einziger fester Wert. Bei einem festen Testvektor ist die Trefferwahrscheinlichkeit

$$
 p_R=(q-1)_r/q^r
 \quad\text{bzw.}\quad p_R/q .
$$

Die Anzahl zutreffender Kopien ist binomial, und $K p_R$ (auch mit dem Faktor $1/q$) ist mindestens $\exp(q(1-I(\alpha))+o(q))$, also exponentiell groß (Stirling). Die Multiplikativ-Chernoff-Schranke bzw. elementare Exponential-Markov-Rechnung für Binomialzahlen liefert mit Wahrscheinlichkeit $1-\exp(-\exp(\Omega(q)))$ für jeden fest vorgegebenen Test einen relativen Fehler $o(1)$. Selbst die Union über alle Wächter, Farben und Werte kostet nur $\exp(O(q\log q))$. Gleichzeitig erfüllen daher alle diese Marginalen die Uniformität, auch nach Entfernung von insgesamt $o(N)$ Duplikaten (dann im Totalvariationssinn über die Gesamtmasse; für jede einzelne Farbklasse ist damit kein separater relativer Fehler behauptet). Der ganz fehlende Farbport $e$ kostet in der Orientierungsverteilung nur $1/(q+1)$. **U allein ist also nicht hinreichend.**

### 4.3 Quantitativer Reparaturpreis der Überlagerung [H]

Für ein gewöhnliches Wort $w$ sei $k(w)$ die Anzahl verschiedener $e$-Werte, bei denen mindestens eine ursprüngliche Gerade durch $w$ läuft. Setze $J=\sum_w\binom{k(w)}2\le I'=O(N)$. Eine neue $e$-Gerade mit festem $w$ kann höchstens $k(w)$ alte Knoten bedienen. Für $m$ solche neue Geraden und $R_*$ behaltene alte Knoten in einer vollständigen Portfamilie ergibt sich

$$
 R_*\le m+\sqrt{2m J}.
$$

Herleitung: für $k\ge1$ gilt $(k-1)^2\le2\binom k2$; Cauchy über die gewählten $w$. Falls insgesamt $d_{\rm edit}$ Knoten geändert wurden, gilt $d_{\rm edit}\ge N_{\rm distinct}-R_*+m$, also

$$
 N_{\rm distinct}-d_{\rm edit}\le\sqrt{2d_{\rm edit}J}.
$$

Für $J\le c N_{\rm distinct}$ folgt $d_{\rm edit}/N_{\rm distinct}\ge(\sqrt{c+2}-\sqrt c)^2/2>0$. Dies ist keine untere Schranke für Lemma Z, sondern ein Hindernis gegen eine robuste **globale Dekodierung der Portgraphen** aus dem lokalen prozentualen Anschlussverlust. Es greift bei tatsächlichen eingebetteten Geraden, natürlicher Knotenzahl und annähernd uniformen Wächtern. Die Konstruktion nutzt einen Anker und eine fehlende Farbe. Die Kopplung *aller* Anker und die typischen Link-Viererkreise sind nicht erfüllt.

## 5. Der wirkliche globale Test: fast exakte Packung statt lokale Konsistenz [H, V]

Im vorigen Überlagerungsmodell erzeugt eine einzelne Kopie am projizierten Punkt im richtigen $e$-Schnitt einen $C_4$ im Link, wenn unter den $q$ gewöhnlichen Symbolen genau $q-2$ verschiedene der $q-1$ erlaubten vorkommen, davon zwei doppelt. Es gibt genau

$$
 b_q=(q-1)\binom{q-2}{2}q!/4
$$

solche Punkte. Die zwei Doppelsymbole definieren die zwei Paare, zwischen denen der Viererkreis läuft. Die anderen Fälle, in denen mindestens ein Linkport vorhanden sein kann, haben mindestens $q-2$ erlaubte verschiedene Symbole, aber höchstens ein Doppelpaar, ein Dreifachsymbol oder mindestens ein verbotenes Symbol. Die entsprechenden Multinomialzahlen sind $O(q^2q!)=o(b_q)$. Die ganze $i$-gelöschte Umgebung hat $qB$ mögliche Punkte. Mit $p=b_q/(qB)$ ist bei den unabhängigen Kopien $Kp\to1$, die Zahl der Viererkreis-Kopien an jedem festen Punkt binomial. Damit haben im Erwartungswert

- $e^{-1}+o(1)$ der Punkte **keinen** Viererkreis aus einer solchen Kopie,
- $e^{-1}+o(1)$ **genau einen**,
- $1-2/e+o(1)$ mindestens zwei.

Diese Anteile konzentrieren sich: das Ersetzen einer Kopie beeinflusst die jeweilige Raumfraktion um höchstens $2p$, die Summe der quadratischen Einflüsse ist $O(Kp^2)=o(1)$ (Efron–Stein / Martingaldifferenzen). Die anderen Treffer eines einzelnen Komponentenlinks kosten zusammen $K\cdot o(p)=o(1)$ Punktwahrscheinlichkeit. Die wenigen verlorenen bzw. neuen Querverbindungen ändern die Linkfunktion ebenfalls nur auf einer $o(1)$-Fraktion: je geänderter Kante $q^2/(qB)=q/B$ der projizierten Punkte, bei $O(I)=o(N)$ Änderungen; auch $O(N)$ genügte. Neue Kanten benötigen eine Fremdkreuzung und sind daher durch $I$ beschränkt. Zwei erhaltene Viererkreise verschiedener Komponenten können nicht identisch sein, da eine reguläre Paarorientierung im projizierten Zweierwürfel eindeutige Geraden besitzt. Duplikate und die von ihnen beeinflussten Kopienkanten wurden schon bezahlt; die verbleibende Vereinigung hat mehr als vier Kanten. Die Zufallskonstruktion hat folglich nur $e^{-1}+o(1)$ korrekte Viererkreislinks. Sie erfüllt Nr. 455 **nicht**, obwohl hohe Portdichte, lokales Geradenmoment und Wächteruniformität genügen.

Dasselbe numerische Bild erscheint bei vollständig regulären Permutationskomponenten: nach Löschen eines Ankers wählt man $q-1$ verschiedene unter $q$ Symbolen in $q+1$ Stellen, zwei davon doppelt. Die Anzahl ist $q\binom{q-1}{2}(q+1)!/4$. Ein globales System aus ungefähr $4B/[q\binom{q+2}{2}q!]$ solchen vollständigen Flächenkomponenten hat bei unabhängigen Umbenennungen wiederum erwartete Viererkreis-Vielfachheit $1+o(1)$. Im ursprünglichen Wort mit genau drei Doppelpaaren und einem fehlenden Symbol erzeugt die Komponente einen ganzen Oktaeder auf sechs Achsen. Ein System bei Rand 4 müsste fast an jedem Wort diese Oktaeder **disjunkt zu einer Achsenpartition** packen, und zugleich am zugehörigen Doppeltreffer die Quellen koppeln. Die Formel für vollständige Komponenten ist hier nur ein Zählvergleich, kein zusätzlicher Bau eines vollständigen Arrays.

**V (Packungsstarrheit / Langstreckenübereinstimmung):** Kann eine Familie tatsächlich eingebetteter, fast vollständiger und symbolinjektiver Portkomponenten der Größenskala $\sim8B/q^2$ pro Anker ihre $C_4$-Treffermengen nahezu exakt einfach überdecken und gleichzeitig über alle Anker zu gerichteten Oktaedern koppeln, mit dem gemeinsamen Wort- und Fehlstellenpreis aus Nr. 457? Für Permutationskomponenten ist dies eine konkrete Packungsaufgabe über relabelte Mehrfach-Permutationsmengen. Für beliebige Portkomponenten fehlt zusätzlich eine Typstruktur. Ein Nachweis, dass jede solche Packung eine positive Fehlstellenfraktion bezahlt (oder dass ihre weiträumigen Lochtauschproben übereinstimmen), wäre ein echter Schritt zum Ausschluss von Rand 4. **Ich habe nicht gezeigt, dass jede gezielte Packung scheitert.** Die zufällige Überlagerung verfehlt die gewünschte Struktur, aber ist kein unterer Grenznachweis gegen optimale Packungen.

## 6. Nachrechnung und genaue Abgrenzung

Alle Prüfprogramme neu geschrieben, Python-Standardbibliothek, kein Solver. check.py enumeriert bei $q=3,4,5,6$ die Flächen, Geraden, sämtliche Dreierschnitte und die komplette Lochtransportprobe (einschließlich der simultanen Injektivität sämtlicher $q$ Symbole). Die geschlossenen Zählformeln aus §3.3 werden unabhängig gegen die direkten Zählungen verglichen. Dazu die vollständig blockierten V4-Würfel aus der heutigen Vorgängerlieferung (eigene explizite Rekonstruktion bis $q=32$), auf denen die endlichen Zählschritte von U und UC mit tatsächlich gezählten Portanschlüssen geprüft werden. Der frühere V6+-Bau wurde als strukturelle Gegenprobe gelesen; nicht noch einmal seine große Ergänzungsrechnung durchgeführt. U ist eine exakte endliche Zählung und kann auch auf diese Modelle angewendet werden, ohne sie fälschlich als globalen Rand-4-Fall zu deklarieren. Bei V4 ist die freie Dimension nur 4; der maximale Portgrad ist dort 2 statt q. Der Prüfer benutzt die entsprechende endliche Variante mit Dimension minus 2.

Beispiele aus check.ref:

| q | TW Flächen | reguläre Schnitte | irreguläre Schnitte | durchschnittliche Lochtauschfehler | Abstand zur häufigsten konstanten Zuordnung |
|---:|---:|---:|---:|---:|---:|
| 3 | 60 | 52 | 16 | 2/9 | 1/3 |
| 4 | 360 | 426 | 108 | 3/20 | 3/10 |
| 5 | 2520 | 3768 | 864 | 3/25 | 2/5 |
| 6 | 20160 | 36720 | 7200 | 2/21 | 5/14 |

Unverdrehte Gegenkontrollen haben jeweils Fehler 0, Abstand 0, sämtliche Ports vorhanden. Die größte verdrehte Probe hat bei $q=6$ genau 10 800 Flächen mit fünf regulären Erweiterungen und 9 360 mit sechs; 14 400 Geraden haben Grad eins und 113 760 Grad zwei, keine Grad drei.

pack.py zählt tatsächliche projizierte Geraden, echte Kreuzungen, eindeutige 2-Würfel und die Portdefekte für Überlagerungen (auch alle Kopien in derselben Schicht als unabhängige Gegenprobe). Es enumeriert außerdem die Viererkreis-Treffermengen direkt über Multimengen und vergleicht ihre Summe mit der geschlossenen Formel. Das liefert kleine Tests, keine asymptotische Zufallsrechnung als numerischen Ersatz. Bei $q=6$, 14 zufälligen Kopien, sind in der gemischten Probe 9 905 verschiedene Geraden, $J=8\,274$; die Schranke aus §4.3 verlangt mindestens 2 936 Geradenänderungen. Bei Wahl aller Kopien in nur einer Schicht hat man 9 130 verschiedene Geraden, $J=0$, Mindestpreis 9 130. Die kleinen $q$ sind noch nicht im asymptotischen Gradfenster. pack.ref enthält auch die analytische binomiale Erwartung für größere $q$ (Ausgabe dezimal gerundet, Formel und kleine Zählungen exakt). Keine vollständige Suche nach optimalen Permutationspackungen.

run.sh ist POSIX und vergleicht Ausgaben bytegenau; SHA256SUMS umfasst die Programme und Referenzen. Kein Repo verändert. Gegenlese, Lean und die Packungs-Vermutung stehen aus.

## 7. Was sich ergibt

- **[H] Neues Arbeitswerkzeug:** Wähle Wächtergruppen nicht mehr nur zufällig oder mit wenigen Stellen, sondern datenabhängig mit beliebiger Symbolrestriktion. (U) und (UC) eliminieren konzentrierte Modelle, auch bei linear großen Projektionen, und verlangen exponentielle Kartenvielfalt für die Permutationsroute.
- **[H] Präzise Barriere:** Die sonst naheliegende globale Dekodierung aus fast vollständiger lokaler Portübereinstimmung scheitert, sogar an echten gedrehten Flächen mit simultan injektiven Symbolports. Es fehlt eine Langstreckenprobe mit dimensionsfreiem Fehlerpreis, nicht noch eine lokale Gleichung oder ein isolierter Würfel.
- **[V] Nächster Angriff:** Nicht die Permutationsmodelle weiter klassifizieren, sondern den globalen Preis ihrer fast exakten $C_4$/Oktaeder-Packung (oder einen typfreien Ersatz) herleiten. Als Prüfstein sowohl die Verdrehung TW als auch die dichte Mischüberlagerung R benutzen. Ein Fortschritt über $4+o(1)$ wäre wichtig; die für Lemma Z nötige Divergenz ist noch ein weiterer Schritt.

## Repo-Quellen

- [THEOREMS Nr. 315, 441, 446–451, 455, 457](https://github.com/Justus42/covering-arrays-theory/blob/cdc3fe9d1b03b0ab53f47a2e1625f100bd37e119/docs/THEOREMS.md)
- [GLOBAL](https://github.com/Justus42/covering-arrays-theory/blob/cdc3fe9d1b03b0ab53f47a2e1625f100bd37e119/docs/fernziel/LEMMA_Z_GLOBAL_ASTRA.md), [RAND4](https://github.com/Justus42/covering-arrays-theory/blob/cdc3fe9d1b03b0ab53f47a2e1625f100bd37e119/docs/fernziel/LEMMA_Z_RAND4_ASTRA.md), [HAEUFUNG](https://github.com/Justus42/covering-arrays-theory/blob/cdc3fe9d1b03b0ab53f47a2e1625f100bd37e119/docs/fernziel/LEMMA_Z_HAEUFUNG_ASTRA.md): Eingänge gelesen.
- [GITTER_KOPPLUNG](https://github.com/Justus42/covering-arrays-theory/blob/cdc3fe9d1b03b0ab53f47a2e1625f100bd37e119/docs/fernziel/LEMMA_Z_GITTER_KOPPLUNG_DOT.md), insbesondere §3.2 und §§4–5; eigener früherer Bericht, kein unabhängiger Status.
- [KAPPA_R](https://github.com/Justus42/covering-arrays-theory/blob/cdc3fe9d1b03b0ab53f47a2e1625f100bd37e119/docs/fernziel/LEMMA_Z_KAPPA_R_ASTRA.md), [GLIED](https://github.com/Justus42/covering-arrays-theory/blob/cdc3fe9d1b03b0ab53f47a2e1625f100bd37e119/docs/fernziel/LEMMA_Z_GLIED_ASTRA.md), [SPEKTRUM](https://github.com/Justus42/covering-arrays-theory/blob/cdc3fe9d1b03b0ab53f47a2e1625f100bd37e119/docs/fernziel/LEMMA_Z_SPEKTRUM_ASTRA.md), [ZE_OHNE_LIFT](https://github.com/Justus42/covering-arrays-theory/blob/cdc3fe9d1b03b0ab53f47a2e1625f100bd37e119/docs/fernziel/LEMMA_Z_ZE_OHNE_LIFT_ASTRA.md): Begrenzungen und einschlägige Abschnitte gelesen.
