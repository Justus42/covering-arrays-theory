# Lemma Z: Gitterkopplung, Paritätskosten und Grenzen eines lokalen Ausschlusses

**Urteil zuerst.** Ein fester Abstand zur Untergrenze $4$ ist noch nicht hergeleitet. Der Angriff macht aber die global fehlende Bedingung genauer und liefert zugleich eine erhebliche negative Erkenntnis: Das Vorkommen beliebig großer, auch vollständig blockierter Gitter mit vielen achsdisjunkten Pfaden und kleinem lokalem zweiten Treffermoment kann **nicht für sich** den Widerspruch liefern. Ich konstruiere solche Gitter in echten Arrays. Der entscheidende Hebel ist die globale Dichte der regulären Kopplungen und ihr gemeinsamer Fehlerpreis, nicht ein größerer isolierter Würfel.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| GQ: Gitterkreuzungen müssen auf eine divergierende quadratische Häufung von Außenwort- oder irregulären Erweiterungsinzidenzen zurückgehen, selbst nach beliebiger positiver Ausdünnung | H/Ü | Rand 4, Nr. 455/457; genaue Ungleichung §2 |
| P4: Kreuzungen mit regulärer disjunkter Erweiterung liegen im großen Paarmaß nur in Viererwürfeln mit unbeschränkt vielen regulären Schnitten in beiden betreffenden Richtungen | H/Ü | Rand 4, bedingt auf reguläre Erweiterungen |
| O: jede kurze ungerade Kopplungsschleife regulärer Dreierschnitte bezahlt einen linearen Deckungsdefekt; in vollständig regulären 4-Würfeln sind beschränkte Komponenten nur mit gerader Größe je Klasse möglich | H, N | allgemeine blockierende geradeneinfache Mengen; §3 |
| R: Die Typen der Anschlüsse an einer schweren Fläche lassen sich als Portgraph transportieren; in fast allen Knoten gibt es einen Kern vom Minimalgrad $(1/2-o(1))q$. Alle Regenbogenwege von einem Knoten haben verschiedene Endpunkte; Komponenten im Kern haben mindestens $\lfloor(1/2-o(1))q\rfloor!$ Knoten | H/Ü, N | globaler Rand 4; keine affine Annahme |
| V4: explizite vollständig blockierte Viererwürfel mit *allen* Dreierschnitten regulär, vielen disjunkten leeren Kreuzen und vernachlässigbarem hohen Treffermoment | H, N | $q=2r$, $q\to\infty$; je Kreuz ein schwerer Nachbar pro Mittelachse |
| V6+: echte geradeneinfache, vollständig blockierende Würfel mit $b\times b$ Gittern, $t$ zusätzlichen achsdisjunkten Pfaden an jeder Ecke, regulären Pfad-Dreierschnitten und kleinem hohen Treffermoment | H, N | Zweierpotenzen; sogar $b,t$ langsam wachsend, z.B. $\lfloor q^{1/30}\rfloor$ |
| Einbettung solcher Gitter auch in die lokal asymptotisch extremalen Modelle aus Nr. 451, ohne deren führende Überschuss- oder Kugelbilanz zu verändern | H/Ü | feste Würfeldimension $r$, diagonal langsam wachsend möglich |
| Ausschluss des globalen Randes $4$ und Lemma Z | offen (V) | genaue Resthürde in §6 |

H = hergeleitet, N = nachgerechnet, Ü = übernommen, V = vermutet/offen. Keine neue Statusvergabe im Repo. Lesestand: main nach Merge #921, `1494e581be27ac8f81149eb63b09018335b6b57f`; Nr. 455 und 457 sind die relevanten abgenommenen Eingänge. Keine Änderung am Repo, kein Lean-Lauf. Die neuen H-Aussagen sind zur unabhängigen Gegenlese bestimmt.

## 1. Was wirklich ausgeschlossen werden muss

[Ü] $n=q+2$, $B=q^q$, $Q=B/q^2$. Eine geradeneinfache flächenblockierende Menge $S\subseteq[q]^n$ im Rand $|S|=B+(4+o(1))Q$ treffe jede Koordinaten-2-Fläche mindestens einmal und jede Koordinatengerade höchstens einmal. $h(y)=|S\cap B_1(y)|$ bezeichnet die Zahl der Kugeltreffer. Für eine Fläche $F$ setze $m_F=|S\cap F|$, $e_F=m_F-1$. Schwer heißt $0{,}49q\le m_F\le0{,}51q$. Eine 3-Fläche (Dreierschnitt) $U$ hat $k_U=|S\cap U|-q$.

Nach [Nr. 455, Satz G](https://github.com/Justus42/covering-arrays-theory/blob/1494e581be27ac8f81149eb63b09018335b6b57f/docs/fernziel/LEMMA_Z_GLOBAL_ASTRA.md) gelten:

- $|\mathcal F|=(4+o(1))B/q$ schwere Flächen, außerhalb davon $\sum e_F=o(B)$.
- $\sum_{h\ge3} h^2=o(qB)$, $|\{h=2\}|\sim qB$.
- Bis auf eine Toleranz $\eta_q\to0$ besitzt ein regulärer 3-Schnitt Überschuss $k_U=(1/2+o(1))q$, genau drei schwere Flächen (eine je Orientierung), jede mit $m_F-1=k_U-o(q)$. Alle Toleranzen hier gemeinsam und gleichmäßig wählen. Die Summe $k_U$ über nichtreguläre Schnitte ist $o(qB)$; die Zahl der Inzidenzen schwerer Flächen mit nichtregulären Erweiterungen ist $o(B)$.
- [Nr. 457, Rand4 §2 und Häufung §1–3](https://github.com/Justus42/covering-arrays-theory/blob/1494e581be27ac8f81149eb63b09018335b6b57f/docs/fernziel/LEMMA_Z_HAEUFUNG_ASTRA.md): Nach Weglassen von $o(B/q)$ schlecht nutzbaren schweren Flächen sei $a_L$ der *behaltene* Flächengrad einer Gerade. Dann gilt $\sum_{a_L\ge3}a_L^2=o(B)$. Es verbleibt eine Menge $\mathcal L$ von $(2+o(1))B$ leeren Geraden mit exakt zwei schweren Flächen, beide behalten, deren gemeinsamer 3-Schnitt regulär ist (fast alle der leeren Grad-2-Geraden; $R_*=o(B)$ und G §5).

[Ü] Für **jede** Teilfamilie $\mathcal M\subset\mathcal L$ mit $|\mathcal M|=\Omega(B)$ ist $W(y)=|\{L\in\mathcal M:y\in L\}|$ so konzentriert, dass $\sum_y W(y)^2=\omega(qB)$. Da $\sum W=q|\mathcal M|$, ist

$$ P(\mathcal M)=\sum_y\binom{W(y)}2=\omega(qB). $$

Häufung §3 drückt dies als Gitter aus und zeigt, dass im Paarmaß fast alle beteiligten Pfade achsdisjunkt gewählt werden können (die Paare mit gemeinsamer Achse kosten $O(qB)$). Wir müssen eine *einheitliche* Teilfamilie positiver Dichte mit $P=O(qB)$ finden, oder eine andere unvereinbare globale Anforderung.

Es genügt ausdrücklich **nicht**, eine einzelne Gitterecke oder eine seltene lokale Gitterkonfiguration als ungewöhnlich zu erkennen. Der allgemeine Schlusssatz Nr. 449 für Lemma Z bleibt $N^S(a,b)=o(B)$ für alle festen positiven Schwellwerte $a$ und festen Konfliktgrad $b$. Der Rand-4-Schluss allein würde zunächst nur $4+c$ für ein $c>0$ (geradeneinfache Klasse) liefern. Der nicht geradeneinfache Zweig wäre separat zu behandeln.

## 2. Zwei positive Gitter-Kopplungen

### 2.1 Satz GQ: Gitterpreis am Blocker

[H] In einer Fläche $F$ mit freien Achsen $i,j$ seien $u_F,v_F$ die Zahlen der Geraden aus $\mathcal M$ in beiden Richtungen. Exakt gilt $P(\mathcal M)=\sum_F u_Fv_F$. Schwere Flächen kosten insgesamt höchstens $q^2|\mathcal F|=O(qB)$. Im Folgenden betrachten wir nur **nichtschwere** Flächen mit $u_Fv_F>0$.

Wähle für jede solche Fläche irgendein Wort $x_F\in S\cap F$ (den Blocker). Bezeichne die beiden i-/j-Geraden durch diesen Blocker mit $J_i,J_j$. Für jede ausgewählte Gerade in $F$ und jede ihrer zwei behaltenen schweren Nachbarflächen $E$ entsteht genau ein 3-Schnitt $\langle F,E\rangle$ mit zusätzlicher Achse $k$; $k\ne i,j$, da $F$ nicht schwer ist.

Nenne eine Erweiterung **sauber**, wenn der 3-Schnitt regulär ist und alle drei schweren Flächen behalten wurden. Die Zahl der Inzidenzen $(L,E)$ mit unsauberer Erweiterung sei $I_{\mathcal M}(F)$. Schreibe $A_{\mathcal M}(F)$ für die Zahl *verschiedener* zusätzlicher Achsen $k$, die wenigstens eine saubere solche Inzidenz liefern und bei denen $x_F$ außerhalb aller drei schweren Flächen des 3-Schnitts liegt.

**Exakte Ungleichung**

$$
2(u_F+v_F)\le 2 A_{\mathcal M}(F)+2(a_{J_i}+a_{J_j})+I_{\mathcal M}(F).\tag{GQ}
$$

Beweis: Links werden die zwei Nachbarflächen je Gerade verbucht. Ein sauberer 3-Schnitt liefert höchstens zwei Inzidenzen, je eine aus jeder Orientierung. Falls $x_F$ außerhalb seiner schweren Flächen liegt, buche diese auf $A$. Andernfalls liegt das Wort auf mindestens einer der beiden schweren Querflächen; die schwere Fläche parallel zu $F$ kann das Wort nicht enthalten, da gerade $F$ nicht schwer ist. Die Querfläche enthält eine der Geraden $J_i,J_j$. Jede solche Fläche bestimmt $k$ eindeutig; man kann auf eine beliebige davon buchen. Damit sind höchstens $a_{J_i}+a_{J_j}$ weitere Achsen möglich. Alle unsauberen sind in $I$. Das genügt ohne Annahme eindeutiger Blocker auf leichten Flächen.

Summiere über die betrachteten Flächen $\mathcal G(\mathcal M)$. In einer gewählten besetzten Gerade $J$ kann nur ihr einziges Wort Blocker sein, und $J$ liegt in höchstens $n-1$ Flächen verschiedener Querachsen. Daher

$$
\sum_{F\in\mathcal G}(a_{J_i}+a_{J_j})^2
\le 2(n-1)\sum_{J\text{ besetzt}} a_J^2=O(qB).
$$

Die letzte Gleichung nutzt Nr. 457: die Grade $\ge3$ tragen $o(B)$ zum Quadrat, die übrigen $O(B)$, weil $\sum_J a_J\le2q|\mathcal F|=O(B)$. Die Unterscheidung zwischen ursprünglichen und behaltenen Graden ist wesentlich; darum fordern wir bei sauberer Erweiterung alle drei behaltenen Flächen.

Aus $2\sqrt{uv}\le u+v$ und der Dreiecksungleichung in $\ell^2$ folgt

$$
2\sqrt{\sum_{F\in\mathcal G}u_Fv_F}\le
\left(\sum_{F\in\mathcal G}(A_{\mathcal M}(F)+I_{\mathcal M}(F)/2)^2\right)^{1/2}
+O(\sqrt{qB}).
$$

Somit **notwendige neue Lokalisierung**:

$$
\boxed{\sum_{F\in\mathcal G(\mathcal M)}
(A_{\mathcal M}(F)+I_{\mathcal M}(F)/2)^2=\omega(qB)
\quad\text{für jede }|\mathcal M|=\Omega(B).}\tag{G2}
$$

Zugleich sind die ersten Momente beider Terme $o(qB)$.

- Bei $A$: Ein Außenwort eines regulären Schnitts liefert über höchstens drei seiner Flächen einen gewählten Blocker; pro Schnitt nur $o(q)$ Außenwörter, gleichmäßig. Die Zahl der regulären Schnitte ist $\Theta(B)$.
- Bei $I$: Die Summe der schweren Flächeninzidenzen mit irregulären Schnitten ist $o(B)$. Durch das Entfernen von $o(B/q)$ schweren Flächen gehen zusätzlich nur $o(B)$ reguläre Schnittinzidenzen verloren, da jede Fläche in q Erweiterungen liegt. Jede der unsauberen Inzidenzen $(E,U)$ liefert höchstens $2q$ Linien/Flächenbuchungen in U. Also $\sum I=o(qB)$.

[H] Das ist der Kern des gezielten Anschlusses an [GLIED, §§3,5](https://github.com/Justus42/covering-arrays-theory/blob/1494e581be27ac8f81149eb63b09018335b6b57f/docs/fernziel/LEMMA_Z_GLIED_ASTRA.md): Dort treten Außenwörter und überlagerte 3-Würfel bereits auf. GQ verknüpft deren zweite Momente **nur auf den tatsächlichen Gitterflächen und dort nur für die ausgewählten Geraden** mit der neuen Punkthäufung. Nicht die globale Außenwortkonzentration an sich ist neu, sondern ihr Zwang in jeder positiven Ausdünnung der Gitterfamilie, zusammen mit dem expliziten irregulären Fehlerkanal.

**Konkreter hinreichender Zwischensatz:** Es genügt, für eine positive Teilfamilie die beiden Quadratsummen aus G2 auf $O(qB)$ zu begrenzen. Insbesondere wäre beschränkte Vielfachheit der beiden Fehlerarten auf diesen Flächen mehr als ausreichend (ihre ersten Momente sind klein). Man darf $I$ aber nicht streichen; die vollständigen lokalen Gegenmodelle in §5 verletzen genau diese Zusatzannahme.

### 2.2 Satz P4: Wo reguläre achsdisjunkte Kreuze sitzen

[H] Sei $F$ eine nichtschwere ij-Fläche und eine Gitterkreuzung zwischen ausgewählter i- und j-Gerade gegeben, deren beiden Nachbarpaare achsdisjunkt sind. Nehme an, von der i-Geraden gibt es eine saubere Erweiterung von F durch eine ihrer Nachbarachsen $k$, von der j-Geraden entsprechend $l$. Wähle diese deterministisch; $k,l,i,j$ verschieden.

Betrachte den 4-Schnitt K mit freien Achsen i,j,k,l. Der Schnitt U mit freien i,j,k bei festgehaltenem l-Symbol enthält eine schwere ij-Fläche; analog U' mit freiem i,j,l. Diese beiden schweren ij-Flächen sind verschieden und unterscheiden sich in ihren zweifach festgelegten Koordinaten in beiden Positionen: F selbst ist nicht schwer, also muss in U das k-Symbol und in U' das l-Symbol jeweils wechseln.

Für ein festes K und einen freien ij-Typ seien $r_k,r_l$ die Zahlen regulärer 3-Schnitte bei fester k- bzw. l-Koordinate. Je Paar solcher Schnitte ist F eindeutig bestimmt und jede der beiden Partnergeraden eindeutig bestimmt, da es je Orientierung nur eine schwere Fläche gibt. Höchstens zwei gekreuzte Zuordnungen sind möglich. Also höchstens $2r_kr_l$ solcher Kreuzungen. Dabei gilt $r_k,r_l\le \varepsilon(K)/(c q)$ für eine feste Konstante $c>0$, etwa $c=0{,}49$ bei hinreichend großer Ordnung, da $\sum k_U=\varepsilon(K)=|S\cap K|-q^2$ in jeder freien Orientierung.

Daher: Für festes A tragen die Fälle $\min(r_k,r_l)\le A$ höchstens

$$
6\sum_K \frac{2A\varepsilon(K)}{c q}=O_A(qB)
$$

Kreuzungen, denn aus Nr. 449 Satz K folgt
$\sum_K\varepsilon(K)=\binom n4 d=O(q^2B)$.
Die sechs Orientierungen sind nur ein konstanter Faktor.

[H] **Dichotomie:** Falls die regulär beidseitig anschließbaren achsdisjunkten Kreuze ein nichtverschwindender Anteil des P-Maßes sind, muss dieses Maß in Viererschnitten mit unbeschränkt vielen regulären Schnitten *in beiden betreffenden Richtungen* sitzen. Eine Beschränkung nur der regulären Dreierschnitte pro Viererwürfel, insbesondere in isolierten kleinen Blöcken, kann den Rest nicht modellieren. Die andere Möglichkeit sind Kreuze mit auf mindestens einer Seite zwei unsauberen Erweiterungen. Für diese ist gerade $I_{\mathcal M}$ aus §2.1 relevant. Die Irregularität allein hat noch keine ausreichende Quadratschranke.

## 3. Parität und Porttransport der schweren Flächen

### 3.1 Satz O: ungerade Kopplung kostet Deckung

[H] Hier sei K ein beliebiger 4-Schnitt einer geradeneinfachen, vollständig blockierenden Menge. Beschränke die Zustände auf seine vier freien Achsen (1 bis 4). Ein Knoten $(i,a)$ entspricht dem 3-Schnitt in K mit festgelegtem Symbol a auf Achse i. Ist er regulär, hat er für jede andere Achse j genau eine schwere Fläche mit festem j-Symbol $b=f_{ij}(a)$. Ist der Partner-Schnitt $(j,b)$ auch regulär, ist dieser Bezug wechselseitig: die schwere Fläche ist dasselbe Objekt. Erzeuge eine Kante zwischen beiden Zuständen. Je Paar Achsen ist dies eine partielle Paarung, nicht eine unabhängige Wahl.

Fixiere eine ausgelassene Achse j. Im Graphen auf den anderen drei Klassen betrachte eine geschlossene Zusammenhangskomponente C, in der jeder Knoten beide Partner in den anderen zwei Klassen besitzt. Sie ist ein Zyklus der Länge $\ell=3h$ (der nächste Schritt geht jeweils in die dritte Klasse). Setze
$J_C=\{f_{ij}(a):(i,a)\in C\}$.
Für einen regulären Knoten v=(i,a) definiere

- $r_{v,j}$ = Summe der Überschüsse auf den anderen (nicht als schwer ausgezeichneten) Flächen der j-Orientierung von U_v,
- $o_v$ = Zahl der Wörter außerhalb aller drei schweren Flächen in U_v,
- $d_v=\sum_{x\in U_v\cap S}(\#\text{ schwerer Flächen durch }x-1)_+$.

Wegen Geradeneinfachheit schneiden sich zwei schwere Flächen in U_v in höchstens einem Wort, also $d_v\le3$. Dann gilt für jeden ungeraden solchen Zyklus

$$
\boxed{q-|J_C|\le\sum_{v\in C}(r_{v,j}+o_v+d_v).}\tag{O}
$$

**Herleitung.** Für jedes j-Symbol b außerhalb $J_C$ muss die Fläche mit festen Symbolen $(i,a),(j,b)$ für jeden Knoten v∈C mindestens ein Wort enthalten. Wenn es genau ein Wort je Knoten gibt und dieses in genau einer der schweren Flächen des Knotens liegt, verbindet es v mit genau einem seiner beiden Nachbarn im Zyklus. Es kann nicht über die j-Achse verbunden sein, da b≠f_{ij}(a). Der Bezug ist wechselseitig, und auch beim Nachbarknoten muss es dieses eine Wort sein. Ein fehlerfreies b lieferte somit ein perfektes Matching des ungeraden Zyklus. Das ist unmöglich.

Für jedes b braucht es also mindestens eine Einheit: eine Mehrbelegung einer nichtschweren Fläche (Preis r), ein Außenwort (o) oder einen Mehrfachtreffer auf schweren Flächen (d). Verschiedene b zählen disjunkte solche Inzidenzen; sämtliche Zählungen sind am Wortbestand, keine Graphrelaxation. Summieren ergibt O. Für mehrere disjunkte ungerade Zyklen addiert sich der Preis.

[H] Im gleichmäßigen Rand-4-Profil ist $r_{v,j}+o_v+d_v=o(q)$ für jeden regulären Knoten. Da $|J_C|\le\ell$, fordert O

$$ \ell\ge \frac{q}{1+\max_{v\in C}(r_{v,j}+o_v+d_v)}. $$

Es gibt also keine beschränkten ungeraden Zyklen regulärer 3-Schnitte. Das passt auch zur Komplementarität der Symbolhälften entlang des gemeinsam freien Koordinatenindex; O macht den Fehlerpreis aber deckungsbezogen und unabhängig von einer exakten Zweifärbung explizit.

[H] **Spezialfolge für kleine geschlossene 4-Klassen-Komponenten.** Hat eine Komponente des vollständigen vierklassigen Partnergraphen alle drei Anschlüsse je Knoten und beschränkte Größe, dann haben alle vier Teile gleich viele Knoten, diese Zahl ist gerade (die Zykluspartition jedes Dreiklassenteils hat nur Längen durch 6 teilbar). Bei zwei Knoten je Klasse normiere die drei Paarungen vom ersten Teil als Identität; die drei übrigen Paarungen müssen dann alle die beiden Elemente vertauschen, sonst gibt es einen Dreizyklus. Es ist genau der bipartite Doppelüberzug des vollständigen Graphen auf vier Klassen.

Darin haben zwei nicht durch eine schwere Fläche verbundene Zustände in zwei verschiedenen Klassen **identische Partner** in den beiden übrigen Klassen. Für P4 heißt das: Die beiden regulären Schnitte bei k0 und l0 können in einer solchen Zweierkomponente keinen Kreuzungspunkt mit disjunkten Nachbarpaaren erzeugen. Ihre Partnergeraden in der Basisfläche würden sich eine Nachbarachse teilen. Folglich benötigt ein disjunktes Kreuz entweder größere Komponenten (mindestens vier Zustände je Klasse in derselben geschlossenen Komponente), verschiedene Komponenten oder eine unsaubere Erweiterung. Die Graphform erlaubt ausdrücklich verschiedene Komponentensysteme; §4 zeigt sie in echten Wörtern.

[N] Kontrolliert an den expliziten Viererwürfeln aus §4 und vier kleinen exakten MILP-Zeugen (nur positive Zeugen übernommen). Bei q=4 und einem aktiven Zustand je Klasse treten tatsächlich vier Dreierzyklen (je eine ausgelassene Klasse) auf, und ihr Preis ist 12 gegen ein Fehlerbudget 36. Der Preis ist also nicht einfach ein unbedingtes Verbot ungerader Zyklen bei kleinen Ordnungen. Das Programm prüft O zudem je Symbol b, nicht nur nach Summation.

### 3.2 Satz R: der globale Portgraph hat gewaltige Komponenten

[H] Fixiere eine Achse i des Gesamtarrays. Pro behaltene schwere ij-Fläche E (j≠i) bilde nach Streichen von i einen Knoten; der Knoten ist eine Koordinatengerade in $[q]^{n-1}$, ihre Farbe ist j. Alle anderen Koordinaten hat sie fest. Für k≠i,j entsteht eine Kante zur schweren ik-Fläche im gemeinsamen regulären ijk-Schnitt genau dann, wenn dessen drei schwere Flächen behalten sind und die gemeinsame ursprüngliche i-Gerade Grad genau zwei besitzt.

Jeder Knoten hat höchstens eine Kante je anderer Farbe (eindeutiger regulärer Schnitt). Die beim Betreten/Verlassen des Knotens benutzten Symbole seiner freien Koordinate sind für verschiedene Kanten verschieden: sonst lägen mindestens drei schwere Flächen auf derselben i-Geraden. Eine Kante lässt sich daher **invertierbar** als Umschalten des freien Koordinatenplatzes j auf k lesen: man füllt j mit dem einen Schnitt-Symbol, macht k frei, und alle restlichen Koordinaten bleiben unverändert.

Nenne einen Weg regenbogenförmig, wenn seine Knotenfarben alle verschieden sind.

**Regenbogen-Injektivität.** Bei gegebenem Startknoten haben zwei verschiedene Regenbogenwege (beliebiger Länge) nie denselben Endknoten.

Beweis: Vor dem ersten Besuch jeder vom Start verschiedenen Farbe k ist das ursprüngliche Symbol auf Koordinate k unverändert. Um den letzten Schritt zurückzunehmen, muss man also die freie Endkoordinate mit dem ursprünglichen Symbol aus dem Start füllen. Die Symbol-Kanten-Injektivität bestimmt genau eine Rückkante. Das Argument wiederholt sich, bis die ursprüngliche Startfarbe erreicht wird; bei einem Regenbogenweg ist dies genau der Start. Es rekonstruiert den ganzen Weg einschließlich seiner Länge. Weiter hat jede innere besuchte Farbe im Endknoten ihr Symbol gewechselt, da der Eintritts- und Austrittsanschluss an ihr verschieden sind.

[H/Ü] Zähle nun die disjunkte Vereinigung der Portgraphen über alle i. Sie besitzt $2|\mathcal F_{\rm behalten}|=(8+o(1))B/q$ Knoten, jeder hat q mögliche Ports (n−2). Es fehlen insgesamt $o(B)$ gerichtete Ports:

- Unsaubere Erweiterungen liefern $o(B)$ nach Nr. 455/457, wie in §2.1.
- Schnittgeraden vom ursprünglichen Grad mindestens drei liefern $o(B)$ reguläre Paare nach $R_*=o(B)$, und je Paar zwei gerichtete Ports. 

Setze $D=\sum_v(q-\deg v)=o(B)$. Entferne iterativ Knoten mit Grad kleiner als $(1/2-\delta)q$, für zunächst festes $0<\delta<1/2$. Bei jeder Entfernung eines Knotens vom Grad m verändert sich D um $2m-q\le-2\delta q$. Daher verschwinden höchstens $D/(2\delta q)=o(B/q)$ Knoten. Bei langsam fallendem $\delta_q$ bleibt ebenfalls fast die ganze Menge. Im Rest ist der Minimalgrad $s=\lfloor(1/2-o(1))q\rfloor$.

Von jedem verbliebenen Knoten lassen sich Wege der Länge s mit paarweise verschiedenen Farben wählen: nach r Schritten sind höchstens r verbotene frühere Farben schon benutzt, höchstens eine Kante pro Farbe. Mindestens $s!$ verschiedene Wege entstehen. Nach Regenbogen-Injektivität liegen mindestens $s!$ verschiedene Endknoten in seiner Komponente. 

**Folge:** Die lokale Oktaederzerlegung von Nr. 455 am typischen Punkt ist keine Zerlegung in kleine unabhängige Familien schwerer Flächen. Im globalen *Portgraphen* braucht fast jede schwere Fläche eine extrem große Komponente. Der Raum der echten Kopplungen ist damit viel stärker eingeschränkt, als es unabhängige Gitter oder Farben anzeigen. Dies allein ist kein Ausschluss: Permutationsanordnungen (Astras Modell) liefern genau solche großen Portgraphen. Es ist aber ein konkret nutzbarer Transport für künftige Angriffe, ohne quadratische Rechnung.

[N] Im Komponentengraph der Permutationsanordnung (q verschiedene Buchstaben, ein freier Platz) wurden von einer Startgerade sämtliche Regenbogenwege bis q=7 enumeriert und rückwärts allein aus den Startsymbolen und Endknoten rekonstruiert. Endpunktzahlen 5, 16, 65, 326, 1957, 13700 für q=2,…,7; sie sind exakt $\sum_{k=0}^q q!/(q-k)!$. Gegenprobe: drei konkurrente Geraden, deren zwei Ports dasselbe Symbol benutzen, machen zwei Regenbogenwege 0→2 und 0→1→2 mit gleichem Endpunkt möglich. Die Grad-2-Portbedingung ist unverzichtbar.

## 4. Gegenprobe V4: lokaler Paritäts- und Preisangriff allein greift nicht

[H] Ich gebe eine explizite **vollständig blockierende** Viererwürfel-Familie für gerade q=2r. Jedes Symbol ist (a,u) mit a∈[r], u∈{0,1}. Schreibe A=(a,u), B=(b,v) und B'=(b,1−v). Legt man a≠b fest (geordnet), dann nehme folgende Wörter:

- (A,A,B,B') und (A,B,B',A), wenn u=v;
- (A,B,A,B'), wenn u≠v.

Für jedes a nehme zusätzlich die acht Wörter mit allen vier Grobsymbolen a und gerader Bitparität. Es sind $6r(r-1)+8r=6r^2+2r$ Wörter; $\varepsilon=2r^2+2r$.

**Vollständige Blockierung.** Für ein festes Koordinatenpaar mit verschiedenen Grobsymbolen gibt es zwei mögliche Ergänzungen aus den drei Paarungsarten der vier Stellen (die feste Paarung selbst ist ausgeschlossen). Genau eine der beiden wird gewählt: Die Bitgleichungswahl wechselt zwischen den beiden Ergänzungen, nach den angegebenen Regeln. Dies gilt für alle sechs Koordinatenpaare und wird unten mit sämtlichen Bitwerten direkt gerechnet. Für gleiche Grobsymbole ist ein Paar ausgezeichnet (schwer), wenn die Bits bei einem Paar mit Koordinate 1 übereinstimmen, sonst wenn sie verschieden sind. Es gibt je solchem Paar $r-1$ Ergänzungen mit einer zweiten groben Klasse und zwei All-gleich-Paritätswörter: Belegung $r+1$. Jedes nichtausgezeichnete Paar gleicher grober Klasse hat genau zwei All-gleich-Wörter. Somit sind *alle* Paarprojektionen getroffen und die Belegungen sind exakt $1,2,r+1$. Geradeneinfachheit: verschiedene grobe Muster können sich nicht in nur einer Stelle unterscheiden, da jede grobe Klasse gerade Vielfachheit hat; die ausgewählten Bitwörter jedes einzelnen Musters haben Mindestabstand mindestens zwei.

**Reguläre Schnitte und Moment.** Jeder 3-Schnitt hat bei r groß in jeder Orientierung genau eine schwere Fläche mit $r+1$ Wörtern und eine leichte mit zwei Wörtern, die übrigen einfach. Sein Überschuss ist $r+1$, der Rest pro Orientierung exakt 1. Damit sind ausnahmslos alle Schnitte im asymptotischen regulären Profil. Das hohe Kugelmoment in K ist $O(q^2)=o(q\varepsilon)$: Grobmuster mit vier verschiedenen Klassen können in einem Schritt kein gültiges gerades Vielfachheitsmuster erreichen; bei 2+1+1 können höchstens die beiden Einzelpositionen einen Treffer liefern; bei 2+2 ist bei beiden gültigen Paarbits nur die Paritätswahl möglich, bei einem ungültigen Paarbit kann höchstens eine einstufige Korrektur aufgenommen werden, bei beiden keine. Nur 3+1 und 4 können also mehr als zwei Treffer haben. Diese Fälle zählen $O(q^2)$ Punkte und jeder hat höchstens vier Treffer. (Tatsächlich ist das nachgerechnete hohe Moment hier nur $64q$.)

**Disjunkte leere Kreuze.** Fixiere irgendein Koordinatenpaar mit unterschiedlichen Grobsymbolen. Die zugehörige nichtschwere Fläche hat genau ein Wort aus einer der beiden möglichen quer gepaarten Ergänzungen. Die *andere* quer gepaarte Ergänzung y gehört nicht zum Code; alle vier Richtungsgeraden durch y sind leer: ein Grobwechsel bräche die geraden Vielfachheiten, ein Bitwechsel bräche die ausgewiesenen Paarbits. Bei y liegen zwei schwere Flächen mit disjunkten freien Achsen. In der gewählten Basisfläche bilden die beiden leeren Kreuzgeraden deshalb ein disjunktes Nachbarpaar (je ein Nachbar in K). Es gibt $6q(q-2)$ solche orientierten Basisflächen, jeweils mit einer expliziten Kreuzung. Insbesondere kann man nicht lokal einheitlich $O(\varepsilon/q)$ solcher Einzelnachbar-Kreuze verlangen, obwohl alle Schnitte regulär sind und das hohe Moment klein ist. Der Quotient wächst linear in q.

Der vierklassige Zustandsgraph aus §3.1 zerfällt genau in die Doppelüberzüge je grober Klasse (nach Normierung der Bits). Alle lokalen Paritätsbedingungen sind erfüllt. Die Kreuze verbinden gerade verschiedene solche Komponenten. Das ist der angekündigte echte Gegenzeuge gegen den Versuch, aus O oder aus einer bloßen Viererwürfel-Kopplung allein die disjunkten Kreuze auszuschließen.

**Abgrenzung:** Es sind zunächst Einzelnachbar-Kreuze, keine zwei vollständigen Grad-2-Pfade in einem realen großen Array. §5 erzeugt auch letztere. V4 ist ein isolierter Viererwürfel, nicht das hypothetische Gesamtarray der Länge q+2.

[N] Alle Paarprojektionen, Linien, Kugeltreffer und die $6q(q-2)$ leeren Kreuze wurden für q=4,6,8,16,32 exakt geprüft. Die kleine Ergänzungssuche mit MILP war ein Vorversuch; nur positive Zeugen q=4 und q=6 wurden verwendet, Zeitgrenzen sind ausdrücklich keine negativen Entscheidungen. Die asymptotische Formel oben benötigt keinen Solver.

## 5. Gegenprobe V6+: vollständige Gitter sind auch in größeren Würfeln möglich

### 5.1 Lokales Gitter mit regelmäßigem Dreierschnitt an jedem Pfad

[H] Seien q gerade, $m=q/2$, $b\le m-2$ und t eine nichtnegative ganze Zahl. Benutze zwei Gitterachsen i,j, für jede der b ausgewählten i-Geraden zwei private Nachbarachsen, für jede der b ausgewählten j-Geraden zwei andere private Nachbarachsen, und für jede der $b^2$ Gitterecken t weitere Dreiergruppen privater Achsen. Gesamtzahl

$$r=2+4b+3tb^2,\qquad G=2b+tb^2.$$

Alle anderen Symbole am Gitter zunächst null, die Zeilen- bzw. Spaltenlagen in $\{0,\ldots,b-1\}$. Jede der G Gruppen bestimmt einen 3-Schnitt U. Die ausgewählte Mittelgerade variiert in seiner ersten Achse; die beiden anderen sind ihre Nachbarn. In einer Zeilen-/Spaltengruppe sollen die b Eckensymbole der Mittelachse fehlen, in einer Zusatzgruppe nur das Symbol 0.

**Baustein U.** Schreibe die freien Achsen als (i,k,l), M⊂[q] die zu verfehlenden Mittelwerte ($|M|=b$ oder 1). Wähle c∉M. Zwei Mengen I,J vom Umfang m aus $[q]\setminus(M\cup\{c\})$ sollen zusammen diese gesamte Restmenge abdecken (m und q−|M|−1 erlauben das). Wähle A⊂[q]\setminus\{0\} mit m Symbolen, B=$[q]\setminus A$ ebenfalls m, also 0∈B. Lege drei Matchings der Größe m an:

1. in der Fläche l=0 mit den i-/k-Symbolmengen I,A,
2. in der Fläche k=0 mit den i-/l-Symbolmengen J,A,
3. in der Fläche i=c mit den k-/l-Symbolmengen B,B, zyklisch verschoben, damit kein Wort (c,0,0) vorkommt.

Für jedes missende i-Symbol h∈M füge genau ein Außenwort (h,a_h,b_h) hinzu, mit $a_h,b_h\in A$ verschieden zwischen den h (je Koordinate). So blockiert U jede 2-Fläche: auf i sind I,J,c,M ausgeschöpft; auf k,l sind A,B ausgeschöpft. Die Wortzahl ist $3m+|M|$. Alle drei hervorgehobenen Flächen haben m Wörter; in jeder Orientierung bleibt außerhalb davon nur $|M|+1$ Überschuss. (Einfach: $k_U=m+|M|$, schwere Einzelüberschüsse $m-1$.) Für $b=o(q)$ ist U ein regulärer 3-Schnitt.

Geradeneinfachheit: innerhalb jeder schweren Fläche ein Matching. Die ersten beiden Gruppen unterscheiden sich in k,l (beide A-Symbole nichtnull). Die dritte hat i=c, in den anderen beiden nicht verwendet, und disjunkte k- oder l-Projektion zu diesen, falls die weitere Koordinate nicht schon verschieden ist. Die Außenwörter vermeiden I,J,c, haben beide Endkoordinaten in A, und sind untereinander im Abstand 3. Daher keine Distanz-1-Kollision und kein Doppelwort. An jeder missenden Stelle (h,0,0) enthält der Einheitsball kein Wort; insbesondere sind die drei fraglichen Geraden leer.

**Gleichzeitigkeit.** Platziere diesen Baustein in sämtlichen G Gruppen. Zwei verschiedene Zeilengruppen haben unterschiedliches festes Zeilensymbol und benutzen disjunkte private Achsen; jedes Wort jeder Gruppe hat mindestens eine nichtnullte private Koordinate. Ihr Abstand ist ≥3. Dasselbe für Spaltengruppen. Zeilen- und Spaltengruppen treffen sich nur an ihrer gemeinsamen Gitterecke; jeder ihrer Wortbestände vermeidet deren Einheitsball, und die freien Achsen sind disjunkt, also Abstand ≥4. Jede Zusatzgruppe hat mindestens zwei nichtnullte private Koordinaten und ist mit allen anderen Gruppen mindestens im Abstand drei verträglich (bei derselben Ecke sogar vier). Keine Gruppe kontaminiert den 3-Schnitt einer anderen. Kein solches Wort belegt eine fremde zusätzliche, bisher nicht hervorgehobene 2-Fläche durch eine der markierten Mittelgeraden: außerhalb der Achse der Mittelgeraden unterscheidet es sich in mindestens zwei Stellen von ihr. Das folgt für andere gleichgerichtete Zeilen/Spalten aus dem anderen festen Achsenwert plus privater Stelle, für Kreuzgruppen aus ihrer Einheitsballvermeidung an der gemeinsamen Ecke, und für Zusatzgruppen genauso.

Wir haben jetzt ein **echtes** geradeneinfaches Wortmuster mit b×b Gitter, t+2 vollständig achsdisjunkten Pfaden an jeder Ecke (alle drei involvierten Achsen des Pfads dort leer), regulären Pfad-Dreierschnitten und ausgewählten Mittelgeraden mit ihren genau zwei vorgesehenen schweren Flächen. Noch fehlt die globale Blockierung des r-Würfels. Es werden $O(Gq)$ Wörter angelegt.

### 5.2 Vollständige Blockierung, ohne hohen Treffermomentpreis

[H] Zuerst q eine Zweierpotenz und $r\le q$, später G,r auch wachsend unter der unten genannten Grenze. Verwende als Grundmenge $C_0$ den linearen MDS-Code der Länge r, Dimension r−2, Mindestabstand 3, z.B. den Kern der 2×r-Prüfmatrix mit Spalten $(1,\alpha)$ für verschiedene $\alpha\in\mathbb F_q$. Jede 2-Fläche hat genau ein Grundwort, jeder 3-Schnitt q Grundwörter.

Entferne alle Grundwörter in den G geschützten 3-Schnitten (höchstens Gq), und alle Grundwörter im Einheitsball eines importierten Worts (höchstens eins pro importiertem Wort, wegen Mindestabstand 3). Dann füge die G Bausteine ein. Die ursprünglich leeren Mittelgeraden liegen vollständig in den geschützten 3-Schnitten. Die anderen 2-Flächen durch diese Mittelgeraden schützen wir zusätzlich gegen Mehrbelegung: sie sind jetzt höchstens einfach belegt. Hier können keine fremden importierten Wörter liegen, wie oben gezeigt. Für den Beweis genügt auch, diese wenigen Grundwortbelegungen vorab zu entfernen.

**Reparatur.** Betrachte alle noch leeren 2-Flächen (höchstens $\binom r2$ mal die Zahl der entfernten Grundwörter, also $O(G r^2 q)$). Jede solche Fläche ist nicht in einem geschützten 3-Schnitt enthalten (der ist bereits vollständig blockiert). Wähle auf ihr einen Punkt, der
- weder in einen geschützten 3-Schnitt fällt,
- noch eine schon getroffene zusätzliche 2-Fläche durch eine markierte Mittelgerade trifft,
- noch Abstand ≤1 zu einem vorhandenen Wort hat.

Es gibt für q hinreichend groß stets solche Punkte. Eine verschiedene geschützte Fläche oder ein nicht enthaltender 3-Schnitt verbietet höchstens q Punkte. Es gibt G geschützte Schnitte und höchstens $Gr$ zusätzliche geschützte Flächen. Grundwörter können nur aus einem benachbarten 3-Schnitt kommen, in dessen einer festen Achse sie abweichen; je solchem 3-Schnitt gibt es q, jedes verbietet nur einen Punkt der leeren Fläche. Also höchstens $(r-2)q$ Verbote von verbliebenen Grundwörtern. Importierte und Reparaturwörter liefern höchstens $O(G r^2 q)$ weitere Verbote, je bisherigem Wort höchstens eins, weil die aktuelle Fläche leer ist. Somit mindestens $q^2-O(G r^2 q)$ Möglichkeiten. Insbesondere dürfen wir nach jeder Reparatur die geschützten Flächen aktualisieren und können bei $q\gg G r^2$ beliebige leere Flächen in endlicher Folge füllen.

Es entsteht ein vollständig blockierender geradeneinfacher r-Würfel mit

$$|S|=q^{r-2}+\varepsilon,\qquad
q/2-1\le\varepsilon=O(G r^2 q).$$

Die Untergrenze folgt schon aus einer schweren Fläche, da deren Überschuss den Gesamtüberschuss in ihrer Orientierung nicht übersteigen kann. Die Pfad-Schnitte bleiben *genau* unverändert. Die Mittelgeraden bleiben leer, Grad genau zwei; die anderen 2-Flächen durch sie bleiben einfach belegt. Alle Ecke-Nachbarlinien liegen in geschützten 3-Schnitten und bleiben leer.

**Momentabschätzung.** Wähle die Reparatur jeweils gleichverteilt unter den mindestens $q^2/2$ Möglichkeiten. Für jedes andere nicht zum Grundcode gehörige bereits vorhandene Wort gibt es höchstens $2q-1$ Punkte der leeren Fläche im Abstand ≤2 davon: wenn es in genau einer festen Achse abweicht, darf noch eine freie Koordinate abweichen; bei zwei festen Abweichungen höchstens ein Punkt. Also ist die bedingte Wahrscheinlichkeit eines Distanz-2-Paares $O(1/q)$. Über $O(G r^2 q)$ neue Wörter ergibt das im Erwartungswert $O(G^2r^4q)$ Paare zwischen verschiedenen Neu-Gruppen unter Einschluss der Reparaturen. Distanz-2-Paare eines neuen Wortes mit verbliebenem Grundcode sind höchstens $\binom r2$, da jede Fläche genau ein ursprüngliches Grundwort hatte.

Innerhalb jedes importierten Bausteins entstehen $O(q)$ Distanz-2-Paare **zwischen** den drei schweren Matchings oder mit Außenwörtern: zwei Wörter aus verschiedenen schweren Flächen im 3-Schnitt müssen für Abstand 2 in mindestens einer Achse gleich sein, je freier Symbolwert höchstens einmal; es gibt höchstens $3q$ entsprechende Paarungen zwischen zwei solchen Matchings. Ein Außenwort liegt nicht in diesen Ebenen, es kann daher nur mit einem der beiden freien Werte zusammenfallen (höchstens zwei Wörter je Matching). Die Außenwörter haben untereinander Abstand drei. Zwischen verschiedenen Bausteinen gibt es gar keine Distanz-2-Paare. 

Teile das endgültige S in den verbliebenen Grundcode, die einzelnen schweren Matchings und die Außen-/Reparaturwörter als Einzelgruppen. Jede Gruppe liefert in einem Einheitsball höchstens zwei Treffer (der Grundcode höchstens einen). Bei $h\ge3$ gibt es daher mindestens $(h^2-2h)/2\ge h^2/6$ Trefferpaare aus verschiedenen Gruppen. Jedes Distanz-2-Paar besitzt genau zwei gemeinsame Einheitsballzentren, also

$$\sum_{h\ge3}h^2\le12 P_{\mathrm{zwischen\ Gruppen}}.$$

Somit existiert eine Wahl der Reparatur mit hohem Moment $O(G^2 r^4 q)=o(q\varepsilon)$, wann immer $G^2 r^4=o(q)$. Für feste b,t gilt dies. Sogar mit $b=t=\lfloor q^{1/30}\rfloor$ wächst $G,r=O(q^{1/10})$, und die Bedingungen $q\gg Gr^2$, $G^2r^4=o(q)$ bleiben erfüllt. Die Dimension ist dann größer als jedes feste r, aber deutlich kleiner als q+2. Der Test kann beliebig viele disjunkte Pfade **je** Gitterecke vereinen, nicht bloß gemeinsame Endachsen. 

[N] Der beigefügte Prüfer benutzt kein gigantisches $q^{r-2}$-Array: Er behandelt den Grundcode symbolisch durch seine zwei Prüfgleichungen, ermittelt jedes gelöschte Grundwort, deckt jede dadurch möglicherweise leer gewordene 2-Fläche exakt und überprüft sämtliche importierten Schnitte und geschützten Geraden. Alle übrigen Flächen behalten ihr eindeutiges ursprüngliches Grundwort. Der Kugelmoment-Prüfer findet sämtliche Punkte mit mindestens drei Treffern über Distanz-2-Paare verschiedener Gruppen, ohne den gesamten Würfel zu enumerieren. Der große 22er-Test prüft die volle Blockierung, den Gitteraufbau und den Geradeneinfachheitsnachweis, nicht dessen exaktes Moment.

### 5.3 Sogar ein fast extremaler lokaler Hintergrund kann den Gitterkeim tragen

[H/Ü] Der Reparaturteil ist nicht an einen linearen Grundcode gebunden. Angenommen ein beliebiger vollständig blockierender geradeneinfacher Hintergrund in Dimension r (fest) hat in jedem 3-Schnitt höchstens Kq Wörter. Dann können wir dieselben endlich vielen Gitterbausteine einpflanzen: lösche alle Wörter in den geschützten Schnitten und auf den anderen geschützten 2-Flächen durch die Mittelgeraden (Kosten $O_{K,r,b,t}(q)$). Lösche zusätzlich alle Wörter im Einheitsabstand von importierten (je importiertem Wort höchstens r+1 Treffer nach Geradeneinfachheit). Repariere wie oben; jeweils höchstens $(r-2)Kq$ Verbote durch den Hintergrund. Somit ändern sich nur $O_{K,r,b,t}(q)$ Wörter. Die geschützten Schnitte, Grad-2-Geraden und alle leeren Pfade bleiben erhalten.

[Astra Nr. 451 §6](https://github.com/Justus42/covering-arrays-theory/blob/1494e581be27ac8f81149eb63b09018335b6b57f/docs/fernziel/LEMMA_Z_KAPPA_R_ASTRA.md) liefert für jedes feste r≥4 solche Hintergründe, die bei wachsendem Alphabet und langsam wachsendem groben Parameter asymptotisch die lokale Konstante $r(r-1)/4$ erreichen. Die uniforme Schranke $K(r)q$ in allen Dreierschnitten ist ausdrücklich Bestandteil der Reparatur dort; das hohe Treffermoment ist $o(q\varepsilon)$ (r fest, der grobe Parameter wächst langsam). Für r≥6 kann man die Ordnung so wachsen lassen, dass $\varepsilon\gg q^2$. Eine Änderung von $O_r(q)$ Wörtern verändert das Einheitsballgesetz nur an $O_r(q^2)$ Inzidenzen; da h≤r außerhalb der Wörter, gilt dieselbe Größenordnung für die Veränderung des hohen Moments sowie D. Auch der dominante schwere Flächenüberschuss bleibt in führender Ordnung erhalten: nur $O_r(q)$ betroffene Flächen, jede mit Belegung ≤q, also höchstens $O_r(q^2)$ Unterschied selbst bei Wechsel der Schwereklasse. Folglich behalten die Hintergründe nach Einpflanzung sowohl ihre asymptotische lokale Konstante als auch die vernachlässigbaren hohen Treffer und den schweren Überschussanteil. Diese Folgerung benutzt Nr. 451, ist keine neue Ausführung dessen großer Rundungsrechnungen. Bei Wahl einer entsprechend langsam wachsenden Diagonalfolge kann die Würfeldimension und die feste Gittergröße stufenweise erhöht werden.

**Das ist die scharfe negative Aussage für den vorgeschlagenen isolierten Gitterpilot:** Vollständige Blockierung, Geradeneinfachheit, reguläre Pfad-Schnitte, lokale Überschuss-/Kugelbilanz nahe dem Extremum und Existenz eines beliebig großen Gitters können gleichzeitig vorliegen. Eine Behauptung, dass *ein* solcher Würfel unzulässig sei, ist daher falsch. Eine echte globale Aussage muss auf Dichte/Überlagerung bzw. auf die simultane Port-Kopplung der Nachbarflächen in fast allen weiteren Achsen achten. Die eingepflanzten Gitter sind seltene Ausnahmen im Hintergrund; sie erfüllen gerade nicht die Behauptung aus Nr. 457 für jede positive Teilauswahl der globalen Geraden. Ihre schweren Pfadflächen haben auch nicht zwangsläufig saubere Erweiterungen in fast allen übrigen Achsen. Das ist diejenige zusätzliche Bedingung, die man beim nächsten Angriff **nicht lockern darf**.

## 6. Ergebnis des Angriffs und nächste Hürde

[H] Es gibt keinen Ausschluss des Randes 4 aus diesen Sätzen. Insbesondere erlauben die Gittergegenproben sogar echtes Blockieren in allen Orientierungen eines wachsenden, aber wesentlich kürzeren Würfels; nicht nur relatives Blockieren wie in manchen bisherigen Modellen. Unzulässig wäre es, deren geringe globale Dichte zu übersehen oder sie als Gegenbeispiele zu Lemma Z zu bezeichnen.

**Was ich als nächsten Angriff wählen würde (V, noch nicht hergeleitet):**

1. G2 und R zusammen benutzen: Die hohen Werte $A_{\mathcal M}$, $I_{\mathcal M}$ auf den tatsächlichen Gitterflächen sind in einem fast q-regulären System riesiger Portkomponenten zu lokalisieren. Für die sauberen Erweiterungen gibt es die konkreten Paarungen der Zustandsschnitte im Viererwürfel. Man sollte zeigen, dass disjunkte Nachbarschaften zwischen vielen isolierten Zweierzyklen (V4) nicht gleichzeitig durch die anderen q−2 Erweiterungen kohärent fortsetzbar sind, oder ihren Preis auf die globalen irregulären Erweiterungen verbuchen. Das ist eine Fortsetzungsfrage für reguläre Portgraphen, nicht eine bloße Existenzfrage von Sechsergittern. Eine Schranke $O(qB)$ auf die G2-Summe für irgendeine positive Auswahl liefert bereits den festen Randabstand.

2. Die zwei Fehlerarten getrennt angreifen. Die bereits ungewöhnliche Außenwortvarianz aus GLIED wird nun in §2.1 auf die wirklichen Gitterflächen konzentriert. Ein Preis für die **gemeinsamen** Außenwörter im Verhältnis zu mehrfach benutzten Ports statt ein Preis je Gitterecke ist der kleinste noch fehlende Satz. Die unsauberen Erweiterungen dürfen nicht über eine erste Momentabschätzung weggeworfen werden: das explizite lokale Modell zeigt, dass gerade diese sämtliche Kreuzungen tragen kann. Die Quadratsumme ist der fehlende Faktor.

3. Danach erst auf beliebiges festes C wechseln: Prüfen, ob ein analoger Port-/Außenwortpreis bei schweren Flächen mit kleinen Konfliktgraden aus Nr. 448/449 gilt, ohne Halbflächen- und Oktaederannahmen. Exaktes allgemeines Ziel bleibt $N^S(a,b)=o(B)$; die Randverbesserung allein ist nicht das Fernziel.

Ich würde die Suche nach einer *verbotenen festen Gitterform* und weitere isolierte Würfelkonstanten hier abbrechen. Die neue Kopplung verlangt einen globalen Satz. Eine brauchbare kurze Normalform dafür ist der Portgraph mit injektiven Symbolports und den robusten Odd-Cycle-Preisen; aus ihr kann man die simultane Fortsetzung der lokalen Matchings an vielen Achsen untersuchen. Nicht bewiesen ist, dass diese Bedingungen G2 widersprechen.

### Quellen, Kontrollen und Abgrenzung

Gelesene Haupttexte im Repo (gepinnt):
- [THEOREMS Nr. 315, 441, 448–451, 455, 457](https://github.com/Justus42/covering-arrays-theory/blob/1494e581be27ac8f81149eb63b09018335b6b57f/docs/THEOREMS.md).
- [ASTRA, LEMMA_Z_GLOBAL §§2,5](https://github.com/Justus42/covering-arrays-theory/blob/1494e581be27ac8f81149eb63b09018335b6b57f/docs/fernziel/LEMMA_Z_GLOBAL_ASTRA.md).
- [ASTRA, LEMMA_Z_RAND4 §§2–4](https://github.com/Justus42/covering-arrays-theory/blob/1494e581be27ac8f81149eb63b09018335b6b57f/docs/fernziel/LEMMA_Z_RAND4_ASTRA.md).
- [ASTRA, LEMMA_Z_HAEUFUNG §§1–6](https://github.com/Justus42/covering-arrays-theory/blob/1494e581be27ac8f81149eb63b09018335b6b57f/docs/fernziel/LEMMA_Z_HAEUFUNG_ASTRA.md).
- [Opus, Gegenlese Rand 4](https://github.com/Justus42/covering-arrays-theory/blob/1494e581be27ac8f81149eb63b09018335b6b57f/docs/fernziel/GEGENLESE_RAND4_OPUS.md), [ANKERKOPPLUNG](https://github.com/Justus42/covering-arrays-theory/blob/1494e581be27ac8f81149eb63b09018335b6b57f/docs/fernziel/LEMMA_Z_ANKERKOPPLUNG_OPUS.md) und die bereits oben verlinkten Texte GLIED und KAPPA_R.
- Kein neuer Literaturprioritätsanspruch.

Reproduktion: ZIP mit `run.sh`, `referenz.txt`, `SHA256SUMS`. Die Hauptprüfung benötigt nur Python 3 (Standardbibliothek) und übliche Kommandozeilenwerkzeuge; die optionale MILP-Suche verwendet SciPy, ist nicht Teil des Replays. Klassifikation von 3-Schnitten im kleinen Modellprüfer nutzt die eindeutige schwere Fläche je Orientierung; das exakte asymptotische Profil der implantierten Schnitte folgt aus §5.1. Die kleinen Ordnungen sind Gegenproben, nicht Aussagen über den asymptotischen Schwellwert. Keine Auszählung der großen Hintergrundmodelle; ihre Eigenschaften aus Nr. 451 sind Ü. 

### Kleine Prüfresultate [N], Auszug

| q | Dimension r | Gitter b×b | Zusatzpfade t je Ecke | Überschuss ε | hohes Treffermoment ∑ h² (h≥3) |
|---:|---:|---:|---:|---:|---:|
| 16 | 6 | 1×1 | 0 | 364 | 1580 |
| 32 | 6 | 1×1 | 0 | 791 | 1764 |
| 64 | 6 | 1×1 | 0 | 1586 | 3015 |
| 128 | 6 | 1×1 | 0 | 3201 | 5445 |
| 32 | 10 | 2×2 | 0 | 5393 | 15314 |
| 64 | 10 | 2×2 | 0 | 10891 | 17286 |
| 64 | 12 | 1×1 | 2 | 16500 | 27444 |
| 32 | 22 | 2×2 | 1 | 44734 | nicht ausgezählt |

In sämtlichen diesen Modellen sind alle 2-Flächen getroffen. Die Gitterprüfung liefert für die Basisfläche mit b=1 die Werte (u,v,A,I,a_i,a_j)=(1,1,0,4,0,0), bei b=2 (2,2,0,8,0,0). Sie verwendet für den endlichen Kontrolltest schwere Belegung ≥0,49q und die eindeutige schwere Fläche je Richtung; das Herleitungskriterium GQ gilt mit beiden Konventionen. Dies sind konkrete Gegenproben zum Weglassen von I in GQ. Die asymptotische Graft-Herleitung zeigt zusätzlich, dass die verlangte lokale Momentbedingung keine bloße Eigenheit dieser kleinen Ordnungen ist.

Vollständiger Replay nach Entpacken des ZIP, mit gesetztem PYTHONSAFEPATH=1 und POSIX-sh: Rückgabecode 0. SHA256SUMS stimmen, Referenzausgabe zeilengleich, keine Zeiten in der Referenz.
