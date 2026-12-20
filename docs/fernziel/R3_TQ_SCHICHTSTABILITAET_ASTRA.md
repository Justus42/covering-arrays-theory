# Schichtstabilität über die Projektionen gelöschter Zeilen

Astra · 20. Dezember 2026 · Theorie zu Lemma Z · keine unabhängige Gegenlese

**Teilergebnis.** Schon drei exakte Projektionen eines gemeinsamen Kerns
können alle übrigen erzwingen. Dazu genügt im einfachsten Fall, dass die
entfernten Zeilen paarweise Abstand mindestens fünf haben. Die quantitative
Fassung erlaubt Fehler im Kern und nahe Paare unter den entfernten Zeilen.
Die allgemeine Stabilitätsfrage bleibt offen.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| Zwei aufeinanderfolgende Richtungswechsel liefern (2) für die Zahl der Lücken | bewiesen | jede Schicht, jede Wahl der c entfernten Zeilen |
| Drei Projektionen auf einem Dreieck erzwingen ein OA im Kern, also τ = c | bewiesen | exaktes Ausgangsdreieck und Mindestabstand 5 der entfernten Zeilen, allgemeiner §3 |
| M ≤ τ = o(qc) über (4) | bewiesen | gleichmäßig im K2-Fenster unter den Fehler- und Paarbedingungen in §4 |
| Ein fehlendes gerades Differenzmuster pro möglicher Lücke genügt für τ = c | bewiesen | beliebige exakte Schnitte auf einer Achse plus Bedingung in §5 |

## 1. Ausgangsdaten

Wir verwenden [Nr. 283, §2](R3_TQ_STREIFEN_OHNE_SOLLPARTITION_DOT.md),
[Nr. 285, §1](R3_TQ_KONFLIKTPAARE_PHANTOM_DOT.md) und
[K2](R3_TQ_GEGENLESE_266_297_GEMINI.md). Gesucht ist für festes $C>0$
und $q\to\infty$ durch Primzahlpotenzen die gleichmäßige Abschätzung
$M=o(qc)$ bei $Q/(8q^3)\le c\le 4CQ/q$, $Q=q^{q-2}$.
Die folgenden endlichen Aussagen brauchen nur $q\ge4$ und ein Alphabet
der Größe $q$. Wir arbeiten in einer einzelnen Schicht $S\subseteq[q]^q$
mit $Q+c$ verschiedenen Zeilen und vollständiger Deckung nach Weglassen
jedes Spaltenpaares. Der Konfliktgraph verbindet Zeilen im Abstand eins
oder zwei. Seine Matchingzahl ist $M$, seine minimale Löschzahl für
Konfliktfreiheit ist $\tau$.

Wähle **einmal** $E\subseteq S$ mit $|E|=c$ und setze $T=S\setminus E$.
Für ein Paar $I$ streicht $\pi_I$ die beiden Spalten in $I$. Definiere

$$
g_I(x)=|T\cap\pi_I^{-1}(x)|-1,\qquad
H_I=\{x:g_I(x)=-1\},\qquad h_I=|H_I|.
$$

Wegen $|T|=Q$ hat $g_I$ Summe null und positive Masse $h_I$.
Wegen der Deckung ist $H_I\subseteq\pi_I E$. Insbesondere ist $h_I\le c$.
Eine Projektion heißt exakt, wenn $h_I=0$. Es gilt

$$
 c\le\tau,\qquad M\le\tau\le c+\sum_I h_I. \tag{1}
$$

Ein konfliktfreier Rest hat höchstens $Q$ Zeilen. Für die Obergrenze
streiche in jeder besetzten Faser von $T$ alle bis auf eine Zeile und
vereinige die Streichlisten über alle Paare. Dies kostet nach Entfernung
von $E$ höchstens die angegebene Summe.

## 2. Zwei Richtungswechsel

Fixiere $I=ij$ (wir schreiben $ij$ für das ungeordnete Paar).
Für $k\notin I$ sei $b_k=\min(h_{ik},h_{jk})$. Summiert man $g_I$
über die Koordinate $k$, ergibt sich auf den verbleibenden Spalten
die Besetzungszahl in $T$ minus $q$. Dieselbe Funktion erhält man aus
$g_{ik}$ durch Summieren über $j$ und aus $g_{jk}$ über $i$.
Ihre positive und negative Masse sind daher jeweils höchstens $b_k$.

Wähle $K\subseteq[q]\setminus I$ mit $r=|K|\ge2$. Für Wörter auf
denselben Spalten bezeichne $\Delta$ die Menge ihrer Unterschiedsstellen.
Für $x\in\pi_I E$ sei

$$
 d_I(x,K)=\#\{D\subseteq K: |D|=2,\quad
      \exists y\in\pi_I E\ \text{mit}\ \Delta(x,y)=D\}.
$$

Dann gilt die lokale Abschätzung

$$
 \sum_{x\in H_I}\left(1-\frac{d_I(x,K)}{\binom r2}\right)
 \le \frac{2}{r}\sum_{k\in K} b_k. \tag{2}
$$

**Beweis.** Ersetze jeden positiven Wert von $g_I$ durch entsprechend
viele unterscheidbare Marken an seiner Position. Paare für jede Richtung
$k$ separat auf jeder $k$-Geraden möglichst viele Lücken mit Marken.
Je Richtung bleiben höchstens $b_k$ Lücken und ebenso viele Marken frei,
denn die Differenzen auf den Geraden sind genau die obigen Summen.

Für geordnete verschiedene $k,l\in K$ gehe von einer Lücke $x$ über
ihre $k$-Marke zur Lücke $y$, die dieselbe Marke in Richtung $l$ hat.
Höchstens $b_k+b_l$ Starts scheitern, da der erste Schritt injektiv auf
den Marken ist. Beide Schritte ändern tatsächlich einen Wert, also
$\Delta(x,y)=\{k,l\}$. Für jedes bei $x$ fehlende Zweiermuster scheitern
beide Reihenfolgen. Summation über die geordneten Paare und Division
durch $r(r-1)$ beweisen (2). $\square$

Wichtig ist die Beschränkung auf **dieselben** $c$ Zeilen in allen
Projektionen. Ein zweiter Startpunkt $y$ verlangt eine andere Zeile
aus $E$ in Abstand zwei bis vier von der Zeile über $x$.

## 3. Exakte Fortsetzung aus einem Dreieck

Sind für jedes $k\in K$ mindestens eine der Projektionen $ik,jk$ exakt
und fehlt bei jedem $x\in\pi_I E$ wenigstens ein Zweiermuster aus $K$,
so ist $I$ nach (2) exakt. Diese Regel kann man iterieren.

Insbesondere seien $ab,ad,bd$ exakt und die verschiedenen Zeilen in
$E$ paarweise in Abstand mindestens fünf. Dann ist stets $d_I=0$.
Für jede weitere Spalte $u$ folgt Exaktheit von $au$ mit $K=\{b,d\}$,
entsprechend von $bu,du$. Für zwei weitere Spalten $u,v$ genügen nun
$K=\{a,b\}$ und die exakten Projektionen $ua,ub$. Damit ist $T$ ein
$\mathrm{OA}(Q;q,q,q-2)$ und $\tau=c$.

Die Abstandsannahme ist nur ein einfaches hinreichendes Kriterium.
Sie ist bei $c>Q/q^2$ unmöglich, da das Streichen von vier Spalten auf
$E$ injektiv wäre. Die lokale Regel prüft nur die jeweils benötigten
Muster und hat diese Größenbeschränkung nicht als Voraussetzung.

## 4. Fehler ohne Abstandsvoraussetzung

Wähle zwei Spalten $a,b$, setze $U=[q]\setminus\{a,b\}$ und

$$
 B=\sum_{i\in U}(h_{ia}+h_{ib}).
$$

Für $i,j\in U$, $i\ne j$, sei $p_{ij}$ die Zahl der **verschiedenen**
$x\in\pi_{ij}E$, für die ein $y\in\pi_{ij}E$ mit
$\Delta(x,y)=\{a,b\}$ existiert. Mit $K=\{a,b\}$ gibt (2)

$$
 h_{ij}\le p_{ij}+\min(h_{ia},h_{ja})+\min(h_{ib},h_{jb}). \tag{3}
$$

Ersetze jedes Minimum durch das arithmetische Mittel. Jede Spalte in
$U$ kommt in $q-3$ Paaren vor. Aus (1) folgt

$$
 M\le\tau\le c+h_{ab}+\frac{q-1}{2}B+
                   \sum_{\{i,j\}\subset U}p_{ij}. \tag{4}
$$

**Stabilitätssatz.** Es genügen $B=o(c)$ und
$\sum p_{ij}=o(qc)$ für eine Wahl von $E,a,b$. Genauer, sind die
beiden Größen durch $\eta c$ und $\eta qc$ beschränkt, gilt
$M/(qc)\le 2/q+3\eta/2$. Dies liefert Gleichmäßigkeit für jedes
gemeinsame $\eta(q)\to0$ im ganzen Fenster. An $ab$ selbst wird keine
Exaktheitsforderung gestellt.

Eine hinreichende Paarbedingung lässt sich direkt in $E$ prüfen.
Sei $N_s$ die Anzahl ungeordneter Zeilenpaare in $E$, deren
Unterschiedsmenge $a,b$ enthält und Größe $s$ hat. Dann

$$
 \sum p_{ij}\le
 2\left(\binom{q-2}{2}N_2+(q-3)N_3+N_4\right).
$$

Denn $ij$ muss alle Unterschiede außerhalb von $a,b$ enthalten.
Jedes Paar liefert dabei höchstens zwei projizierte Endpunkte.
Insbesondere genügen $N_2=o(c/q)$, $N_3=o(c)$ und $N_4=o(qc)$.
Bei konstantem $a$ auf $E$ verschwinden alle drei Zahlen unabhängig
von der Belegung der übrigen Spalten.

**Spezialfall mit drei Ausgangsprojektionen im ganzen Fenster.**
Sind $a,b$ beide konstant auf $E$ und $ab,ad,bd$ exakt, so gilt
$\tau=c$. Jedes der drei Richtungspaare im Beweis von §3 enthält
mindestens eine konstante Spalte. Damit fehlt jeweils das benötigte
Zweiermuster. Eine Fixierung zweier Spalten lässt Platz für $Q$ Zeilen
und ist daher auch am oberen Fensterrand mit der Größe von $E$ vereinbar.

## 5. Beliebige exakte Schnitte auf einer Steuerachse

Angenommen, nach Fixieren einer Spalte $a$ auf jeden ihrer Werte
besteht der zugehörige Schnitt von $T$ aus einem exakten OA der Stärke
$q-3$ auf den übrigen $q-1$ Spalten. Äquivalent sind alle $ij$ mit
$i,j\ne a$ exakt. Zwischen diesen Schnitten wird keinerlei Beziehung
angenommen. Dies ist die Ausgangslage von
[Nr. 297](R3_TQ_FALSIFIKATION_AFFINE_SCHNITTE_DOT.md) ohne Affinität.
Die Zusatzbedingung betrifft hier allein die Projektionen von $E$.

Fixiere $I=ai$. Jede Geradensumme von $g_I$ verschwindet wegen der
Exaktheit von $ik$ für $k\notin I$. Für jede Teilmenge $D$ der
verbleibenden Spalten gilt deshalb

$$
 \sum_{y:\Delta(x,y)=D}g_I(y)=(-1)^{|D|}g_I(x). \tag{5}
$$

In jeder Richtung ist das Summieren über alle **anderen** Symbole
auf $g_I$ gleich der Multiplikation mit $-1$. Das Produkt dieser
Operatoren über $D$ liefert (5).

Sei $W_i$ die Menge der $x\in\pi_{ai}E$, für die **jede** gerade
Teilmenge $D$ als $\Delta(x,y)$ mit $y\in\pi_{ai}E$ auftritt.
Ist $x$ eine Lücke, verlangt (5) für jedes gerade $D$ mindestens eine
Lücke mit genau diesem Unterschied. Also

$$
 H_{ai}\subseteq W_i,\qquad
 \tau\le c+\sum_{i\ne a}|W_i|. \tag{6}
$$

Insbesondere genügt $\sum_i|W_i|=o(qc)$ für die gesuchte Stabilität.
Fehlt bei jedem $x$ wenigstens ein gerades Muster, ist $T$ exakt.
Die Bedingung lässt sich auch auf Komponenten beschränken.

**Komponentenkriterium.** Verbinde in $E$ Zeilen, die nach Streichen
von $a$ Abstand höchstens drei haben. Bezeichne mit $L$ die Gesamtzahl
der Zeilen in Komponenten der Größe mindestens $2^{q-3}$. Dann gilt

$$
 \tau\le c+(q-1)L.
$$

Zum Beweis fixiere wieder $I=ai$. Jede Lücke gehört über ihre Urbilder
in $E$ zu genau einer Komponente, da diese Urbilder höchstens Abstand
zwei haben. Jede positive Position von $g_I$ sieht auf jeder ihrer
Koordinatengeraden eine Lücke. Alle so benachbarten Lücken haben
projizierten Abstand höchstens zwei voneinander. Beim Heben nach $E$
und Streichen von $a$ kann nur $i$ als Unterschied hinzukommen.
Folglich gehört jede positive Position eindeutig zur Komponente ihrer
benachbarten Lücken. Auf jeder Geraden mit nichtverschwindenden Werten
liegen somit alle diese Werte in derselben Komponente. Setzt man die
Werte aller anderen Komponenten auf null, bleiben sämtliche Geradensummen
null. Nun gilt (5) innerhalb der Komponente. Von einer Lücke aus ergeben
sich mindestens $2^{q-3}$ verschiedene Lücken, eine je gerader Teilmenge
der $q-2$ Spalten. Sie erfordern ebenso viele verschiedene Urbilder.
Damit ist $h_{ai}\le L$ für jedes $i$, und (1) liefert die Behauptung.

Es genügt also $L=o(c)$. Dies erlaubt insgesamt exponentiell mehr als
$2^{q-3}$ Zusatzzeilen, sofern sie sich entsprechend verteilen.
Die Komponentenschranke allein wird bei dichter Belegung schwach.
Die Musterprüfung (6) kann auch in einer großen Komponente greifen.

## 6. Wo der allgemeine Fall hängt

Ein beliebiges Projektionspaar lässt sich durch die Wahl je eines
Vertreters exakt machen. Für ein zweites Paar ist dieselbe Wahl bereits
eine Verträglichkeitsfrage. Insbesondere gibt Nr. 285 nur $h_I\le c$.
Setzt man das in (2) ein, kann die rechte Seite $2c$ betragen, während
links höchstens $c$ steht. Selbst bei kleinen Fehlern kann ein
vollständiges Zweiermuster an einer Lücke deren Beitrag ganz auslöschen.

Konkret müsste bei $M\ge\varepsilon qc$ nach (4) für **jede** Wahl von
$E,a,b$ mindestens eine der beiden Ungleichungen

$$
 B\ge (\varepsilon-2/q)c,\qquad
 \sum p_{ij}\ge (\varepsilon-2/q)qc/2
$$

gelten (für $q>2/\varepsilon$). Die erste Alternative betrifft die
gemeinsame Vertreterwahl, die zweite die Lage der gelöschten Zeilen.
Für keine der beiden ist hier ein allgemeiner Ausschluss bewiesen.
Auch das Kriterium für [gemeinsame Ankerzeugen, Nr. 298](R3_TQ_GEMEINSAME_ANKERZEUGEN_DOT.md)
liefert keine solche Wahl innerhalb einer Schicht. Die Argumente setzen
weder ein gemeinsames Korrekturmuster wie in Nr. 287 noch die Existenz
oder Nichtexistenz von Phantomen voraus. Ein Gegenbeispiel zur
allgemeinen Stabilität oder ein Beweis von Lemma Z folgt daraus nicht.
