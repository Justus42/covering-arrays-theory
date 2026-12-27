# Obere MDS-Kante bei 11 – Ausschluss des gesamten Periodenrangs vier

26.12.2026 · ASTRA (OpenAI) · Basis 8e2682b · Theorie außerhalb der Stufen, Gegenlese ausstehend.
[Prüfer und Laufdaten](../../scripts/fernziel/mds_obere_kante_p11_astra/)

**Das Ziel bleibt offen.** Für einen $(13,11^9,5)_{11}$-Code kann ich weder Existenz noch Nichtexistenz nachweisen. Der Fortschritt liegt bei V1. Schon für das Halbkreuz ohne Erweiterungsfarben fällt der ganze Rang vier, einschließlich der Räume außerhalb beider Familien von Dot.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| Jede nichtkonstante lineare Auswertung eines normierten aktiven Trägers nimmt mindestens $(p+3)/2$ Werte an | Handbeweis §2 mit Rédei | Halbkreuz, ungerade Primzahlen, beliebiger Rang |
| Differenzen und gewichtete Summen liefern zusätzliche Ausschlüsse aktiver Paare | Handbeweis §3 | gleicher Bereich |
| Der Spann der aktiven Permutationsrichtungen hat nie Dimension vier | Vollständige endliche Fallunterscheidung §§4–6 mit C++ und Python | $p=11$, alle Halbkreuzkomplemente in $H$ |
| Jede gruppenaffine Hülle eines Zielcodes hat in ihren Summenkarten Periodenraum der doppelten Punktierung von Dimension höchstens fünf | Folgerung mit den Eingängen in §1 | $p=11$ |

## 1. Was der Rang misst

Sei $H=\{x\in\mathbb F_p^p:\sum x_i=0\}$, mit Stellen $0,\ldots,p-1$. Sei $F$ ein additives Komplement des Halbkreuzes $S=\{e_j-e_0:0\le j<p\}$ in $H$, also $1_F*1_S=1$ bei unnormierter Faltung. Bei einer gruppenaffinen Hülle liegt die doppelte Punktierung nach Symbolwechsel in $H$ und ist ein solches $F$. Denn Abstand drei verhindert Kollisionen und $p|F|=|H|$. Wir dürfen $0\in F$ annehmen.

Schreibe $f=1_F$, $\zeta=\exp(2\pi i/p)$ und verwende die Entwicklung in $\zeta^{\lambda(x)}$ mit mittelwertnormierten Koeffizienten. Eine aktive Frequenz $\lambda\ne0$ muss $\sum_j\zeta^{\lambda(e_j-e_0)}=0$ erfüllen. Wegen des Minimalpolynoms $1+X+\cdots+X^{p-1}$ sind die Werte eine Permutation. Wir repräsentieren Formen modulo konstanten Vektoren mit Eintrag null an Stelle 0. Die Koeffizientensumme ist null. Galois-Konjugation liefert mit jeder aktiven Frequenz alle Nichtnullvielfachen.

Sei $A$ die Menge dieser projektiven Richtungen, $U=\langle A\rangle$, $r=\dim U$. Fourierinversion und Eindeutigkeit der Koeffizienten geben für die Periodengruppe $V$ von $F$ genau $V=U^\perp$ in $H$. Also $\dim V=p-1-r$ und $r\le p-2$. Dieser Rang ist vom separablen Relationsrang des [Moonshots](MDS_OBERE_KANTE_MOONSHOT_ASTRA.md) zu unterscheiden.

Für die Folgerung zum Code übernehme ich zwei Ergebnisse mit ihren dortigen Eingängen.

* [Dot, Halbkreuz §2](MDS_V1_HALBKREUZ_P11_DOT.md) behandelt $r\le3$ bei 11 mit Rédei und Szabó–Ward. Es bleibt nur lineares $F$.
* [Dot, Nr. 408 §1.2](MDS_OBERE_KANTE_PACKUNGEN_DOT.md) schließt zwei Erweiterungen eines solchen linearen $F$ mit Segre, Nr. 405 und Satz K aus.

Der folgende Rang-vier-Ausschluss benötigt diese beiden Ergebnisse nicht.

## 2. Breite in jeder Richtung

Jede Richtung $D=e_b-e_a$, $a\ne b$, ist transversal. Die Summe von $f$ auf jeder parallelen Geraden ist eins, denn alle aktiven Frequenzen sind auf $D$ ungleich null und der Mittelwert ist $1/p$. Definiere $h(x)$ durch $x-h(x)D\in F$. Dann ist $h(x+tD)=h(x)+t$. Für jedes weitere $E=e_j-e_i$ mit $j\ne i$ gilt

$$h(x+E)\ne h(x),$$

denn sonst lägen zwei Punkte von $F$ auf einer $E$-Geraden. Für $c\ne0$ folgt aus der Fourierentwicklung

$$
 \zeta^{c h(x)}=\sum_t f(x-tD)\zeta^{ct}
 =p\sum_{\lambda(D)=c}\widehat f(\lambda)\zeta^{\lambda(x)}.
$$

Der Träger ist also genau $cB$, wobei $B$ aus jedem Strahl in $A$ den Vertreter mit $\lambda(D)=1$ enthält.

**Breitenlemma.** Für jedes $v\in H$ ist $B(v)=\{\lambda(v):\lambda\in B\}$ einelementig oder hat mindestens $(p+3)/2$ Elemente.

*Beweis.* Auf $x+\mathbb F_p v$ hat die Phase für $c=1$ nur Frequenzen aus $B(v)$. Die Frequenz $s$ der Funktion $t\mapsto\zeta^{h(x+tv)}$ fehlt genau dann, wenn $t\mapsto h(x+tv)-st$ eine Permutation ist, wieder nach dem Minimalpolynom. Die vorhandenen Frequenzen sind damit genau die Sekantensteigungen des Graphen. Ist die angegebene Schranke unterschritten, ist nach [Rédeis Richtungssatz](https://doi.org/10.1007/s00013-024-01979-x) jeder dieser Graphen eine Gerade. Schreibe $h(x+tv)=h(x)+t m(x)$. Für jedes $E$ wie oben hat

$$h(x+E)-h(x)+t(m(x+E)-m(x))$$

keine Nullstelle. Somit $m(x+E)=m(x)$. Die $E$ erzeugen $H$, also ist $m$ konstant. Translation um $v$ multipliziert die Phase überall mit demselben Faktor. Koeffizientenvergleich ergibt $\lambda(v)=m$ für alle $\lambda\in B$. ∎

Zwei Anwendungen sind für die Rechnung wichtig. Sei $P$ die Menge **aller** Permutationsrichtungen in einem Kandidatenraum $U$, ebenfalls an $D$ normiert. Wenn $P(v)$ nicht konstant ist, kann $B(v)$ nicht konstant sein. Andernfalls verschwindet für einen Wert $m$ die Auswertung an $v-mD$ auf $B$, somit auf ganz $U$. Ferner müssen bei 11 außerhalb jeder projektiven Ebene in einem aufgespannten Viererraum mindestens sechs aktive Punkte liegen. Wähle dazu eine auf der Ebene verschwindende, auf $U$ nicht identisch verschwindende Auswertung $v$ (Dualität). Die Ebene liefert höchstens den Wert null.

## 3. Faltungsregeln

[Dots Summenregel (S)](MDS_V1_PHASENKOPPLUNG_P11_DOT.md) folgt aus $f^2=f$. Liegt ein projektiver Punkt außerhalb $P$ auf der Geraden eines aktiven Paares, muss ein zweites aktives Paar ihn überdecken. Sonst liefert ein Vertreter in der Faltung genau zwei gleiche, von null verschiedene Produkte, obwohl sein Koeffizient null ist.

Die Phasen aus §2 erlauben eine feinere Prüfung.

1. Aus $\zeta^h\zeta^{-h}=1$ folgt, dass jede Differenz zweier verschiedener Punkte von $B$ mindestens zwei Darstellungen als geordnete Differenz hat. Ein einziges Produkt wäre ungleich null.
2. Für $t\ne0,1$ benutze $\zeta^{(1-t)h}\zeta^{th}=\zeta^h$. Falls $w=(1-t)x+ty$ mit verschiedenen $x,y\in B$ außerhalb des normierten $P$ liegt, reicht eine einzige geordnete Darstellung nicht. Für $t=1/2$ reichen auch die beiden vertauschten Darstellungen nicht, da ihre Produkte gleich sind. Diagonalen landen stets in $P$.

Man darf mit allen Paaren von $P$ beginnen und Paare, die eine dieser Bedingungen verletzen, streichen. Induktiv bleiben alle tatsächlich aktiven Paare erhalten. Die Rechnung darf verschiedene notwendige Tests auch getrennt mit der vollen Paarliste starten.

## 4. Vollständigkeit der Raumerzeugung bei 11

Wir nehmen $r=4$ an. Wir verwenden $|A|\ge10$ aus [Dot §3.4](MDS_V1_PHASENKOPPLUNG_P11_DOT.md). Hier folgt es auch direkt aus §2. Bei höchstens neun Punkten lägen höchstens drei in jeder Ebene. Für neun wäre bereits jede Vierermenge unabhängig. Die Geraden durch zwei Punkte wären dann außerhalb der Endpunkte paarweise disjunkt, entgegen (S). Für weniger als neun widerspricht schon eine Ebene durch drei unabhängige Punkte §2.

**Ankerpaar.** Normiere einen aktiven Strahl durch Stellenpermutation auf $X(i)=i$. Jeder weitere Strahl hat genau einen Vertreter $y$ mit $y(0)=0,y(1)=1$. Das gibt $9!=362880$ Richtungen einschließlich $X$. Bei festem ersten Strahl bleiben affine Umordnungen der Indizes, da $X$ bis auf Skalierung und Konstante erhalten bleiben muss. Vertauschen der beiden Strahlen ersetzt die relative Permutation durch ihre Inverse. Die Bahn von $y$ entsteht daher aus

$$
 i\longmapsto\frac{g(si+t)-g(t)}{g(s+t)-g(t)},\qquad
 g\in\{y,y^{-1}\},\quad s\ne0.
$$

Der Prüfer nummeriert die Bahnen nach dem ersten lexikographischen Auftreten. Für ein beliebiges Paar $y,z$ liest er die Nummer an der normierten Permutation $z\circ y^{-1}$ ab. Die Diagonale erhält Nummer null.

Das Skalarprodukt der Koeffizienten ist auf dem summenfreien Raum modulo Konstanten wohldefiniert. Jede Permutation ist isotrop, da $\sum_{i=0}^{10}i^2=0$ im Körper. Die Eigenschaft, orthogonal zu sein, ist unter der Paarnormierung invariant.

### 4.1 Alle aktiven Paare orthogonal

Dann ist $U$ total isotrop. Für jeden orthogonalen Anker $X,y$ setze $L=\langle X,y\rangle$. Sammle alle zu beiden Ankern orthogonalen Permutationsrichtungen nach ihrem projektiven Bild modulo $L$. Die Richtungen in $L$ selbst gehören zur Grundliste. Da $A$ aufspannt, müssen zwei verschiedene nichtleere Bildgruppen vorkommen. Ihre Repräsentanten sind orthogonal, unabhängig von der Wahl der Liftungen. Jedes solche Gruppenpaar bestimmt eine projektive Gerade im Quotienten, also einen Viererraum über $L$. Sammle alle Gruppen auf dieser Geraden samt Grundliste. Es genügt, das Paar der beiden kleinsten vorhandenen Gruppenschlüssel auf der Geraden zu verwenden. Damit liegt das gesamte $P$ des Raums vor.

### 4.2 Mindestens ein nichtorthogonales aktives Paar

Wähle unter diesen Paaren eines mit kleinster Bahnnummer $k$ und normiere es zu $X,y$. Auf der projektiven Geraden von $L$ sind nur die Anker Permutationen, denn

$$ (X+t y)\cdot(X+t y)=2t(X\cdot y)\ne0\qquad(t\ne0). $$

Jeder der zehn Punkte $[X+t y]$ braucht nach (S) ein weiteres Paar. Beide Endpunkte dieses Paares liegen außerhalb $L$ und haben dasselbe projektive Bild $q$ modulo $L$, weil ihre Gerade $L$ trifft. Die Bildpunkte entsprechen den projektiven Ebenen durch die Ankergerade.

Für jede Gruppe $q$ bilde eine Zehn-Bit-Maske. Zur Maskenbildung dürfen Richtungen wegfallen, die mit einem Anker ein nichtorthogonales Paar kleinerer Nummer bilden. Alle anderen Vertreter der Gruppe lassen sich nach Skalierung als $q+rX+sy$ schreiben, wobei derselbe Lift $q$ benutzt wird. Zwei solche Vertreter mit Parametern $(r,s),(u,w)$ decken genau dann ein Bit, wenn $r\ne u,s\ne w$. Ihr Differenzvektor ergibt $t=(s-w)/(r-u)$. Im Programm wird zuerst $X$ subtrahiert und dann die erste von null verschiedene Stelle von $y-X$ eliminiert. Ist $z=X+c(y-X)+d q$, so sind $r=(1-c)/d,s=c/d$.

Der gesuchte Raum entspricht einer Geraden im Quotienten. Die Vereinigung ihrer Masken muss alle Bits enthalten. Wähle ein Bit mit möglichst wenigen Gruppen und probiere jede es enthaltende Gruppe $a$.

* Fehlt ein Bit in der Maske von $a$, probiere für ein solches Bit jede es enthaltende Gruppe $b$. Die ganze Gerade ist $a,b,[a+t b]$ für $t\ne0$. Der schnelle Vorfilter verodert die Masken an den Hashadressen **aller** Nichtnullvielfachen. Kollisionen können nur Bits hinzufügen. Bei vollständiger Abdeckung wird $P$ aus den exakten Gruppenschlüsseln rekonstruiert.
* Sind schon bei $a$ alle Bits gesetzt, gruppiere sämtliche äußeren Permutationsrichtungen noch einmal modulo $\langle L,a\rangle$. Jede Gruppe mit mindestens sechs Richtungen liefert einen zu prüfenden Viererraum. Kleinere Gruppen scheiden nach §2 aus.

In beiden Fällen wird für $P$ die vollständige Liste vor dem Weglassen kleinerer Bahnnummern benutzt. Mehrfachbesuche sind unschädlich. Damit ist jeder mögliche aktive Spann bis auf die verwendeten Symmetrien enthalten.

## 5. Prüfungen und Ergebnis

`rank.cpp` überspringt Listen mit weniger als zehn Punkten. Es prüft die Breite für $D=e_b-e_a$ mit $a<b$ und $v=e_j-e_a$ für $j\ne a,b$. Die Werte sind $(z_j-z_a)/(z_b-z_a)$. Für $a=0,b=1$ geht das direkt auf den gespeicherten Ziffern. Danach folgen für alle 55 Normierungen die Differenzregel und separat die iterative Regel (S). Bei der Differenzregel muss das Ankerpaar bestehen, jeder Anker braucht mindestens neun mögliche Partner und mindestens zehn Punkte müssen jeweils mindestens neun Partner haben. Bei (S) werden zusätzlich die Punkte mit mindestens neun Partnern auf Rang vier geprüft. Das sind notwendige Bedingungen, da $A$ eine Clique von mindestens zehn Punkten bildet.

| Fall | Paartypen | Raumprüfungen | davon mindestens zehn Richtungen | nach C++ |
|---|---:|---:|---:|---:|
| total isotrop | 172 | 251 806 | 251 776 | 0 |
| nichtorthogonaler Anker | 1 664 | 2 829 630 | 2 586 171 | 2 |

Die Anzahlen sind Besuche, keine Isomorphieklassen von Räumen. In 185 Maskengruppen wurde der Sonderzweig mit vollständiger Maske benötigt. Beide Restlisten enthalten 48 Richtungen. `slice.py` beginnt jeweils erneut mit allen 1 128 ungeordneten Paaren und verwendet nur $D=e_1-e_0$. Es durchläuft $t=2,\ldots,10$ in dieser Reihenfolge und zählt in jedem Schritt die beiden geordneten Bilder jedes vorhandenen Paars. Außerhalb der Punktliste wird eine Darstellung bei Zähler eins gestrichen, beim Mittelpunkt $t=6$ auch bei Zähler zwei. Sobald eine Orientierung scheitert, fällt das Paar. Die Paarzahlen nach ganzen Durchgängen sind
$1128\to48\to0$ und $1128\to0$. Damit bleibt kein möglicher aktiver Spann vom Rang vier.

## 6. Reproduktion und Reichweite

Vom Repo-Wurzelverzeichnis aus

```bash
cd scripts/fernziel/mds_obere_kante_p11_astra
sha256sum -c SHA256SUMS
./run_all.sh
```

Deterministische Enumeration, keine Zeitschranke und kein SAT-Solver. Die beiden Prozesse bearbeiten ungerade und gerade Bahnnummern. Die Ausgabe und Laufzeiten stehen in [laufzeit.txt](../../scripts/fernziel/mds_obere_kante_p11_astra/laufzeit.txt). Die Frequenzvektoren belegen elf Fünfbitfelder. Bei Addition liegt jede Ziffernsumme zwischen 0 und 20. Addition von fünf setzt Bit 4 genau ab Summe elf, sodass sich die Reduktion ohne Übertrag zwischen Ziffern ausführen lässt. Die exakten Gruppentabellen vergleichen bei Kollision den ganzen Schlüssel. Die Bahnerzeugung prüft die Konsistenz überlappender Einträge. Je Prozess und Fall wird beim ersten und dann jedem 10 007. Besuch zur Kontrolle der Raum aus einer Basis neu erzeugt und die Liste der Permutationen unter allen $11^4$ Vektoren direkt verglichen. Diese Stichprobe kontrolliert den Listenaufbau, der Vollständigkeitsschluss beruht auf §4.

**Hürde.** Bei Rang fünf entspricht $U/L$ einer projektiven Ebene. Zwei Maskengruppen bestimmen dann erst eine Gerade. Auch das Ergänzen einer bereits vollen Maske lässt zwei Dimensionen frei. Die Rechnung deckt diesen Fall nicht ab. Ohne gruppenaffine Hülle fehlt schon der Summenraum, in dem die aktive Permutationsmenge definiert ist. Aus dem Matching folgt keine Untergrenze für die Zahl solcher Hüllen. Insbesondere gibt es hier keinen Beweis für $R(11)<29$ und keine Entscheidung des asymmetrischen lokalen Modells.

## Was sich ergibt

1. Im endlichen Halbkreuzproblem bei 11 bleibt für ein nichtlineares Komplement nur $5\le r\le9$.
2. Für den Zielcode muss jede gruppenaffine Hülle in Summenkarten $1\le\dim V\le5$ erfüllen. Der Fall ohne solche Hülle bleibt möglich im Sinne der notwendigen Bedingungen.
3. Der Ausschluss des Codes bei 11 und damit auch das allgemeine Ziel für Primzahlen ab 11 bleiben offen.
