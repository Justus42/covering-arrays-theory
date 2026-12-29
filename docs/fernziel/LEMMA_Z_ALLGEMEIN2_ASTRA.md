# Lemma Z über Primkörpern mit wechselnden Prüfmatrizen

## Ergebnis und Belegarten

**Nachtrag zur affinen Approximation (Sätze A und R, Handbeweise C,
Gegenlese offen).** Wähle zwei Ausgabekoordinaten. Über jedem Wort
der übrigen $N=p-2$ Eingaben wähle aus T beliebig ein Ausgabepaar f.
Das ist wegen der Blockierung möglich. Zerlege die Eingaben in zwei
nichtleere Blöcke X,Y und setze $h=\min(|X|,|Y|)$.
Sei $d_X$ der mittlere relative Abstand von f zur besten affinen
Abbildung auf X bei festem Y und umgekehrt für $d_Y$.
Die lokalen Abbildungen dürfen völlig unabhängig gewählt werden,
auch mit entarteten Spalten. Alle Tests benutzen dieselbe Benennung
der Symbole. Setze $u=c/Q+d_X+d_Y$.

* **A (§§8–11).** Für eine absolute Konstante $a>0$ erzwingt
  $u\le a\max(h/p,p^{-0.48})$ ein gemeinsames affines Blatt P
  auf allen p Achsen mit paarweise unabhängigen Prüfspalten und
  $|T\setminus P|\ll uQ$. Insbesondere ist $M\ll uQ$.
  Bei zwei Blöcken linearer Größe genügt eine kleine Konstante.
  In diesem Bereich kommt der Beweis ohne externen Inzidenzsatz aus.
* **R (§12).** Sei $d_m$ der mittlere lokale Abstand bei einer
  gleichverteilten m-Menge freier Eingaben, $3\le m\le N$.
  Ein Gegenbeispiel im Fenster mit $M\ge\theta pc$ muss für
  **jede** Wahl von Ausgaben, Symbolnamen und f erfüllen
  $d_m\gg_\theta\min((m/p)^2,mc/Q)$.
  Dieselbe Untergrenze gilt für die Fehlerwahrscheinlichkeit eines
  Tests mit vier Funktionswerten. Bei $c\le KQ/p^3$ beträgt
  die untere Schranke $\gg_{\theta,K} mc/Q$ für alle diese m.

* **Schnittfassung (§13, C).** Bei zwei Blöcken mit jeweils
  mindestens p/4 Eingaben je Schnitt gilt in V
  $L\ll c+B\sum_w(d_{X,w}+d_{Y,w})$ für geeignete Blätter.
  Auch die Ausgabepaare dürfen mit w wechseln.

Das sind notwendige Bedingungen für großes Matching. Eine unbedingte
obere Schranke für die Testfehler fehlt. (St*) bleibt allgemein offen.
Die frühere Fassung bis §7 behandelte folgende andere Voraussetzung.

**Teilergebnis (Handbeweis C, Gegenlese offen).** In Satz S aus
[Struktur](LEMMA_Z_STRUKTUR_ASTRA.md) kann bei wenigen fixierten
Koordinaten **jeder Schnitt seine eigene Prüfmatrix** bekommen.
Das gilt auch für wachsende arithmetische Listen aus
[Reparatur](LEMMA_Z_REPARATUR_ASTRA.md). Die neue Aussage betrifft
das Verkleben. Sie benötigt im Hauptsatz überhaupt keine Listen.

Sei p prim, hinreichend groß, T eine Menge in $\mathbb F_p^p$, die jede
Fläche mit zwei freien Koordinaten trifft. Setze $Q=p^{p-2}$,
$c=|T|-Q$. Konflikte haben Hammingabstand 1 oder 2. M ist die
Matchingzahl, τ die minimale Größe einer Knotenüberdeckung.
Fixiere auf J mit $1\le r=|J|\le\sqrt p/10$ die Werte w.
Es bleiben $n=p-r$ Achsen. Setze $B=p^{n-2}$, $c_w=|T_w|-B\ge0$.
Nach einer gemeinsamen koordinatenweisen Symbolumbenennung wähle für
**jedes** w ein affines Blatt $P_w$ der Kodimension zwei mit paarweise
unabhängigen Prüfspalten. Setze

$$
L=\sum_w |T_w\setminus P_w|.
$$

**Satz V (C).** Gleichmäßig in allen diesen Wahlen gilt

$$
M\le\tau\ll r p^{0.49} L+r\sqrt p\,c. \tag{V}
$$

Für eine Zeile Z (alle w bei Variation einer Achse aus J) schreibe
$L_Z,c_Z$ für die entsprechenden Teilsummen. Gilt überall
$L_Z\le p^{0.51}B$, entfällt $p^{0.49}$. Insbesondere gilt dies bei
$r=1$ schon für $L\le p^{0.51}Q/p$.

**Folgen (C).**

* Ein Gegenbeispiel $M\ge\theta pc$, $c>0$, verlangt für
  $r=o(\sqrt p)$ stets $L\gg_\theta p^{0.51} c/r$, selbst für die
  jeweils beste affine Approximation. Bei $r=1$ gilt sogar
  $L\gg_\theta\min(pc,p^{0.51}B)$.
* Wähle je w eine eigene Matrix und bis zu drei Syndrome oder eine
  arithmetische Folge von k Syndromen mit
  $k^2\log\log p=o(\log p)$ (gleichmäßig). Innerhalb eines Schnitts
  darf keine Differenz verschiedener Listenelemente parallel zu einer
  freien Prüfspalte sein. Bei insgesamt e Punkten außerhalb gilt
  $L\le p^{o(1)}(\sqrt p\,c+p^{3/4}e)$ für geeignete Blätter.
  Das ist die lokale Aussage (L) aus Struktur §§1–3 bzw. (8) und
  der Anfang von §6 aus Reparatur, jeweils mit aufgerundetem
  $m=\sqrt p$. Im zweiten Fall wird die fehlende Differenzrichtung
  zu ∞. Die Reserve aus §2 passt, da $r\sqrt p(\log p)^4=o(p)$
  für die nachfolgend verwendeten r. Für größere r wird diese
  Folgerung hier nur für Dreierlisten beansprucht.
* Somit bei $r\le p^{0.01-\gamma}$ für festes $0<\gamma<0.01$
  und $e=0$ schon $M\le p^{1-\gamma+o(1)}c$, also (St*) im
  ganzen Fenster. Bei $r=1$, $c\le KQ/p$ und
  $e\le p^{-0.24-\gamma}c$ folgt sogar
  $M\le p^{0.51+o(1)}c$ über die Zeilenfassung. Für eine gemeinsame
  Matrix bleiben die Ausnahmenschranken von (S+) stärker.

Beispielsweise darf man bei $r=1$ die p−1 freien Richtungen in jedem
Schnitt unabhängig permutieren und alle Spalten unabhängig skalieren.
Bei größerem r gibt es keinerlei Verträglichkeitsforderung an die
Matrizen in benachbarten Schnitten. Die Blockierung bleibt vorausgesetzt.

**Offen.** Ich kann bei allgemeinen Schichten weder L nach oben
abschätzen noch ein Gegenbeispiel konstruieren. Auch vier beliebige
Syndrome im selben Schnitt bleiben offen. Die Rechnungen in §6 sind
Kontrollen C. Der einzige externe Satz im neuen Beweis ist der
Inzidenzsatz in §1 (Z). Alle Zwischenschlüsse sind Handbeweise C.

## 1. Reiche Geraden in beliebiger Dimension

In einer projektiven Punktmenge von höchstens p Punkten über dem
Primkörper gibt es weniger als $\lceil p^{0.96}\rceil$ Geraden
mit mindestens $p^{0.48}$ Punkten.

**Beweis.** Andernfalls wähle genau $N=\lceil p^{0.96}\rceil$
solche Geraden. Projiziere mit einer zufälligen linearen Abbildung
in einen dreidimensionalen Vektorraum, dann projektiv in die Ebene.
Für ein festes Paar verschiedener Punkte ist die Wahrscheinlichkeit
linear abhängiger Bilder $O(p^{-2})$. Im Erwartungswert gibt es
$O(1)$ solche Paare. Eine feste Gerade kollabiert mit Wahrscheinlichkeit
$O(p^{-2})$. Zwei verschiedene Geraden haben mit Wahrscheinlichkeit
$O(1/p)$ dasselbe Geradenbild, da schon drei unabhängige Vektoren
aus ihrer Vereinigung abhängig werden müssen. Damit kann man zugleich
$o(N)$ Geraden wegen Kollaps oder Kollision entfernen und $O(1)$
Punkte wegen Nullbild oder Kollision (Markov mit konstantem Faktor).
Eine zufällige Ferngerade kostet im Mittel höchstens zwei weitere
Punkte und höchstens eine Gerade. Es bleiben $\asymp N$ affine
Geraden mit je $\gg p^{0.48}$ Punkten. Fülle auf p Punkte auf.

Nach Stevens–de Zeeuw, [Theorem 3](https://arxiv.org/abs/1609.06284)
(Wortlaut auch in der [Gegenlese](GEGENLESE_ST_STERN_RESTFALL_OPUS.md)),
ist die Inzidenzzahl $O((pN)^{11/15})$. Es gelten
$p^{7/8}<n'<p^{8/7}$ und $p^{-2}(n')^{13}\ll p^{15}$ für die
verbliebene Geradenzahl $n'\asymp N$. Der Exponent
$1.96\cdot11/15<1.44$ widerspricht der unteren Schranke. ∎

## 2. Fast vollständige Überdeckung durch Hyperebenen

Fixiere eine Zeile Z und schreibe $D=L_Z/B\le p^{0.51}$.
Betrachte nur die Konflikte innerhalb der Zeile, die die variierte
Achse i benutzen. Für jede freie Achse j projiziere die p Blätter
durch Weglassen von j. Das ergibt p affine Hyperebenen der Größe B
in einem Raum der Größe pB. Die Projektion auf jedem Blatt ist bijektiv
auf ihr Bild. Die Summe der Vielfachheiten über eins (Verlust)
ist gleich der Zahl unbedeckter Stellen, also höchstens DB.
Denn T deckt beim Weglassen von i,j alles, und jeder Punkt außerhalb
der Blätter kann nur eine Stelle ergänzen.

**Behauptung.** Für jedes j sind $p-O(D)$ Bilder entweder parallel
oder enthalten denselben affinen Unterraum der Kodimension zwei
(Büschel).

Entferne Wiederholungen zu Kosten höchstens D Bildern. Eine
Parallelklasse der Größe $s\ge p^{0.52}/2$ erzwingt
$(p-D-s)s/p\le D$, da jedes andere Bild den Anteil s/p in der
Klasse hat. Das zählt nur Verluste, selbst wenn andere Bilder
einander überlappen. Also $s=p-O(D)$, zunächst $s=p-o(p)$ und
dann durch erneutes Einsetzen.

Sonst gibt es $\gg p^2$ nichtparallele Paare. Schreibe m(x) für
die Belegung ohne Wiederholungen. Stellen mit $m(x)<p^{0.48}$
tragen höchstens $p^{0.48}DB=o(pB)$ zur Summe von
$\binom{m(x)}2$ bei. Jedes nichtparallele Paar trägt B/p bei.
Ordne jeder Hyperebene den projektiven Punkt ihrer affinen Gleichung
(einschließlich Konstante) zu. Auf der Geraden zweier nichtparalleler
Gleichungen liegen genau die Gleichungen, die ihren Schnitt enthalten.
Sind dort weniger als $p^{0.48}/2$ Punkte, so ist auf dem Schnitt
der Erwartungswert der **übrigen** Belegung höchstens 1, da jede
weitere Hyperebene höchstens den Anteil 1/p trifft. Nach Markov
entfällt auf hohe Belegung dann nur $O(p^{-0.48})$ des Schnitts.

Somit liegen $\gg p^2$ Paare auf Geraden mit mindestens
$p^{0.48}/2$ Punkten. §1 gilt unverändert mit diesem konstanten
Faktor. Eine solche Gerade trägt $\gg p^{1.04}$ Paare, also
$s\gg p^{0.52}$ Bilder in einem Büschel. Außerhalb des gemeinsamen
Schnitts sind die Bilder disjunkt. Ein Bild außerhalb des Büschels
trifft dort mindestens $(s-1)(1-1/p)B/p$ Stellen (höchstens eine
Parallele, höchstens B/p² je Schnitt im Zentrum). Wie zuvor folgt
$s=p-O(D)$. Dies beweist die Behauptung.

## 3. Rückkehr von Projektionen zu Blättern

Ein Blatt hat einen zweidimensionalen Raum U affiner Gleichungen.
Das Bild bei Weglassen von j hat als Gleichung den projektiven Punkt
$u_j$ von U mit verschwindendem j-Koeffizienten. Diese Punkte sind
paarweise verschieden, auch nach Übergang zum linearen Teil, wegen
der Spaltenbedingung. Entferne identische Blätter bis auf je eines
(≤ D Stück nach einer Projektion).

Wähle für jedes j eine der Familien aus §2. Bei mindestens n/2
Parallelfamilien wähle ein Blatt, das in allen bis auf $O(D)$
dieser Familien vorkommt (Mittelung). Bis auf $O(D)$ Blätter kommen
alle mit ihm in mindestens zwei solchen Familien vor, denn jedes
andere Verhalten kostet $\gg p$ Fehlstellen in insgesamt $O(pD)$.
Zwei Übereinstimmungen der linearen Teile als projektive Punkte
erzwingen denselben linearen Zeilenraum. Damit haben $p-O(D)$
Blätter dieselbe Matrix.

Sonst benutze die mindestens n/2 Büschel. Wähle zwei verschiedene
Blätter U,V, die in allen bis auf $O(D)$ davon vorkommen, jeweils
unter den verschiedenen Vertretern aus §2. Für $p-O(D)$ Blätter W
gilt bei $\gg p$ Indizes j gleichzeitig

$$
u_j\ne v_j,\qquad w_j\in\langle u_j,v_j\rangle .
$$

Treffen sich U,V in einer Vektorgeraden, liegt jedes solche W in
ihrem dreidimensionalen Summenraum, schon wegen zweier Punkte.
Enthält der Summenraum eine von null verschiedene konstante Funktion,
haben alle diese W denselben linearen Zeilenraum. Sonst bilden sie
im gemeinsamen affinen Quotienten nach drei unabhängigen affinen
Formen Geraden durch null. Der Quotient ist surjektiv.

Es bleibt $U\cap V=0$. Dann liegt W in der direkten Summe.
Für $W\ne U,V$ haben beide Projektionen von W auf die Summanden
Rang zwei. Bei Rang eins müssten alle bis auf höchstens einen der
betrachteten Punkte dieselbe projektive Projektion haben. Also ist
W Graph eines Isomorphismus von U nach V. Zwei solche Isomorphismen
stimmen projektiv überein, denn beide schicken $u_j$ auf $v_j$
für mindestens drei **gemeinsame** j. Präzise wählt man oben nur W
mit weniger als n/10 Ausfällen unter den Büscheln, was ebenfalls
nur $O(D)$ Ausschlüsse kostet. Drei verschiedene projektive Punkte
bestimmen die Projektivität.

Wähle eine Basis A von U als Paar affiner Formen und ihre Bilder F
unter einem dieser Isomorphismen als Basis von V. Damit sind die
$p-O(D)$ Blätter von der Form

$$
(A+tF)(x)=0\quad(t\in\mathbb F_p),\qquad F(x)=0\quad(t=\infty).
$$

Für $\gg p$ Indizes j sind die Spalten $F_j=\lambda_j A_j$
mit $\lambda_j\ne0$, weil die beiden Koeffizientenkombinationen
zum Annullieren der j-Spalte gleich sind. Die Richtungen $[A_j]$
sind verschieden. Diese Konfiguration wird nun ausgeschlossen.

## 4. Die fehlenden Parameter

Für jeden der genannten j fehlt das Blatt mit Gleichung
$F-\lambda_j A=0$, da seine j-Spalte null wäre. Im Projektionsraum
betrachte alle Stellen mit

$$
F(x)-\lambda_j A(x)\in\langle A_j\rangle,\qquad
A(x)\notin\langle A_j\rangle. \tag{1}
$$

Beide Tests sind unabhängig von der Wahl des j-Werts. Die beiden
skalaren Formen modulo der Richtung sind linear unabhängig in ihren
linearen Teilen. Tatsächlich sind die Gleichungen der Projektionen
von U und V für die betrachteten j verschiedene Mitglieder desselben
Büschels, also nicht parallel (wir behalten nur diese j).
Damit gibt es $(1-1/p)B$ Stellen. Kein Familienblatt erreicht sie,
wie Reduktion der Gleichungen modulo $\langle A_j\rangle$ zeigt.

Die Blockierung muss alle diese Stellen mit insgesamt $O(DB)$
Punkten außerhalb der Familie treffen. Hier zählen wir auch die
höchstens B Blattpunkte je ausgeschlossenem Schnitt hinzu.
Für jeden solchen Punkt x berechne (1) für alle betrachteten j.
Ist die Matrix mit Spalten $A(x),F(x)$ singulär, so kann (1)
für viele j gelten, wenn $F(x)=\lambda_j A(x)$. Daher muss man
diese Punkte gesondert behandeln.

**Ausschluss der Nullwerte.** Für festes j hat
$F(x)-\lambda_j A(x)=0$ unter (1) höchstens B/p Projektionsstellen,
sofern der lineare Teil von $F-\lambda_j A$ Rang zwei hat. Bei Rang
eins ist die Gleichung unlösbar, da die beiden affinen Formen als
Vektoren unabhängig sind (direkte Summe). Rang null ist unmöglich.
Wir fordern deshalb in (1) zusätzlich einen von null verschiedenen
Differenzvektor. Es bleiben mindestens $(1-2/p)B$ Stellen, jetzt
nur mit invertibler Matrix.

Für invertierbare Matrizen definiert
$\lambda\mapsto[F(x)-\lambda A(x)]$ eine Projektivität.
Sie trifft für jede erfüllte Bedingung das Paar
$(\lambda_j,[A_j])$. Fixiere j. Es gibt weniger als
$\lceil p^{0.96}\rceil$ Projektivitäten durch dieses Paar, die
mindestens $p^{0.48}$ Paare treffen. Denn bringe beide Einträge
des festen Paars auf ∞, streiche alle Paare mit einem unendlichen
Eintrag und wende §1 auf die Graphen der affinen Abbildungen an.
Es geht höchstens ein Treffer pro Abbildung verloren. Die Paare
sind verschieden.

Der lineare Teil von $(A,F)$ hat Rang d gleich 3 oder 4.
Bei Rang 4 besitzt jede Projektivität höchstens p Matrixvertreter,
bei Rang 3 höchstens einen im affinen Bild, da dieses eine Hyperebene
abseits von null ist (Unabhängigkeit der vier affinen Formen).
Jeder Vertreter hat $p^{n-d}$ Urbilder. Pro Projektivität ergibt
das höchstens $B/p$ Punkte, also auch höchstens so viele Stellen.
Damit decken die Punkte mit vielen Treffern für jedes j nur $o(B)$
Stellen. Alle anderen decken zusammen über alle j höchstens
$O(p^{0.48}DB)=o(pB)$. Widerspruch. ∎

## 5. Kosten der übrig gebliebenen Fälle

Entferne für die Zeile alle Ausnahmen und die ausgeschlossenen
Blattanteile zu Kosten $O(DB)$. Es bleiben $s=p-O(D)$ Blätter.
Wir arbeiten mit ihren **vollen** Projektionen. Deren Verlust
bleibt für jedes j höchstens DB.

**Gemeinsame Matrix.** Die s verschiedenen Syndrome bilden eine
ebene Punktmenge. In jeder freien Spaltenrichtung ist die Summe
der Klassengrößen minus eins je nichtleerer Parallelklasse höchstens
D, da übereinstimmende Projektionsbilder je Wiederholung B kosten.
Bei $t=\lfloor\sqrt p\rfloor$ gibt es eine Gerade mit mindestens
t Punkten oder alle Paare zusammen zählen höchstens
$s(r+1)t/2+ntD/2$. Hier wäre der zweite Term für $D=p^{0.51}$
zu groß. Verwende deshalb vor der Paarzählung nur Schnitte mit
mindestens $3B/4$ tatsächlich vorhandenen Blattpunkten. Die
zusätzlichen Ausschlüsse kosten $O(DB)$, weil auf allen Blättern
zusammen $L_Z-c_Z$ Punkte fehlen. Wie in Struktur §4 kostet jede
Wiederholung jetzt mindestens B/2 **tatsächlichen** Verlust,
und dieser beträgt genau $c_Z$ je j. Setze $d_0=2c_Z/B$.
Die Paargrenze mit $d_0$ statt D erzwingt im Fall kurzer Geraden
$d_0\gg\sqrt p$ (weiterhin $s=p-o(p)$). Dann darf man alle
Blätter zu Kosten $O(\sqrt p\,c_Z)$ löschen. Auf einer langen
Geraden sieht jeder Außenpunkt mindestens $t-r-1$ Geradenpunkte
in verschiedenen freien Richtungen. In jeder Richtung mit Treffer
zählt er als Wiederholung, indem man den Geradenpunkt behält.
Also gibt es höchstens $nd_0/(t-r-1)$ Außenpunkte. Lösche diese
und bei freier Geradenrichtung noch alle bis auf einen Geradenpunkt
(≤ $d_0$ weitere). Nun sind alle Bilder je j disjunkt.

**Gemeinsamer dreidimensionaler Quotient.** Bezeichne seine
Spaltenrichtungen mit $h_j$ und die Richtungen der s Geraden durch
null mit $a_w$ in der projektiven Ebene. Die $h_j$ sind verschieden,
und kein $a_w$ liegt auf einer Sekante zweier $h_j$, denn die
Projektion modulo $a_w$ hat paarweise unabhängige Spalten.
Insbesondere sind $a_w\ne h_j$. Zwei Bilder bei Weglassen von j
stimmen genau dann überein, wenn ihre Richtungen mit $h_j$
kollinear sind (Urbild der Ebene aufgespannt von $a_w,h_j$).
Nach derselben Dichteauswahl gilt wieder die Grenze $d_0$ je j.

Durch jedes $a_w$ laufen genau r+1 Geraden ohne $h_j$. Daher gilt
dieselbe Paargrenze für kurze Geraden, mit den Klassen durch
$h_j$ anstelle von Parallelklassen. Auf einer langen Geraden mit
einem $h_j$ lösche alle Geradenpunkte bis auf einen, nachdem die
Außenpunkte entfernt sind. Für die Zählung der Außenpunkte gilt
wieder die Grenze $nd_0/(t-r-1)$, weil jede der t Verbindungen
bis auf höchstens r+1 ein $h_j$ enthält. Ist $h_j$ selbst auf der
langen Geraden, kann es auf keiner dieser Verbindungen liegen.
Damit gibt es keine identischen Bilder mehr.

Verschiedene Bilder schneiden sich hier noch im Bild des gemeinsamen
Kerns (Urbild von null im affinen Quotienten). Denn die beiden
Ebenen schneiden sich genau in der Richtung $h_j$, die durch Ändern
der j-Koordinate herausgenommen werden kann. Lösche deshalb die
Kernpunkte aller Blätter zu Kosten höchstens $sB/p$. Dies liegt
in $O(DB)$, da schon der Verlust der vollen Bilder bei einem j
mindestens $(s-1)B/p$ beträgt. Falls alle Blätter gelöscht wurden,
entfällt dieser Schritt.

**Summe.** Disjunkte Bilder für jedes j verhindern auch Abstand eins
auf i. Die Kosten pro Zeile betragen $O(L_Z+\sqrt p\,c_Z)$.
Bei $D>p^{0.51}$ lösche einfach die ganze Zeile zu Kosten
$pB+c_Z\le p^{0.49}L_Z+c_Z$. Summiere über Zeilen je i und dann
über i. Innerhalb eines Schnitts bleibt ein Blatt mit Mindestabstand
drei. Konflikte mit zwei geänderten J-Achsen kosten zusätzlich
höchstens $\binom r2 c$, durch Löschen bis auf einen Punkt je
Fläche, für jedes solche Paar separat auf T. Dies beweist (V). ∎


## 6. Kontrollen (Rechnung C)

Aufruf im Repository mit
`bash scripts/fernziel/lemma_z_allgemein2_astra/run_all.sh`.
Das Skript vergleicht die Ausgabe mit
[referenz.txt](../../scripts/fernziel/lemma_z_allgemein2_astra/referenz.txt).
Python 3.12.14, Standardbibliothek, ein Thread, Intel Xeon Platinum
8370C, kein Zufall. Lauf 1,91 s, Wiederholung 1,77 s. Kein CA-Suchlauf.

| Prüfung | p = 5 | p = 7 |
|---|---:|---:|
| §3, Geraden in PG(3,p) mit Treffern auf mindestens drei der p+1 Verbindungsgeraden der Identität | 6 von 806 | 8 von 2850 |
| §4, verbleibende Stellen pro j im Modell mit Rang 3 | 3 | 5 |
| §4, verbleibende Stellen pro j im Modell mit Rang 4 | 16 | 36 |
| §5, identische Bilder / Schnitt nur im Kernbild | 72 / 288 | 18 / 87 |

In §3 wird die ganze Geradenmenge mit den erwarteten Graphen samt
beiden Summanden verglichen. In §4 sind die Spalten
$((1,j),\lambda_j(1,j))$ für alle j im Primkörper gewählt.
Bei Rang 3 gilt $F_0-A_1=1$ und $\lambda_j=j$, bei Rang 4
alterniert $\lambda_j$ zwischen 1 und 2. Die Tests zählen die
verstärkten Lücken aus (1), prüfen Disjunktheit zu allen erlaubten
Familienblättern und zählen Treffer je Projektivität mit Vertreter
im Bild. Insbesondere gibt es bei Rang 3 genau eine Projektivität
mit p Treffern. Eine punktweise konstante Trefferschranke wäre falsch.
Bei §5 dienen p−2 Spalten $(1,j,j^2)$ als Beispiel. Getestet werden
alle zulässigen Richtungspaare und alle diese Spalten. Die Beispiele
prüfen lokale Identitäten, weder Blockierung einer Gesamtschicht
noch den asymptotischen Inzidenzsatz.

## 7. Ausgangspunkt für den Nachtrag

Für eine einzelne fixierte Achse würde im Fenster bereits
$L=o(\min(pc,p^{0.51}Q/p))$ für eine geeignete Wahl bei großem
Matching zum Widerspruch führen. Die Bedingung muss nur bei großem
Matching nachgewiesen werden. Das Problem sitzt jetzt schon in der
Approximation der einzelnen Schnitte, auch wenn ihre linearen
Zeilenräume völlig unabhängig optimiert werden dürfen. §2 benutzt
die kleinen Projektionsverluste voller affiner Blätter. Für die
tatsächlichen Projektionen beliebiger Schnitte fehlt insbesondere
die Alternative aus Parallelklasse und Büschel. Bei mehreren
fixierten Achsen kommt der Verlust durch Zeilen mit
$L_Z>p^{0.51}B$ hinzu. Der Faktor $p^{0.49}$ in (V) stammt allein
aus deren vollständiger Löschung.

## 8. Von zwei Familien lokaler Modelle zu einem Polynom (C)

Die folgenden Beweise gelten für hinreichend große Primzahlen.
Abstände von Funktionen sind Anteile verschiedener Wertepaare.
Sei G der Graph von f, also $|G|=Q$, $|T\setminus G|=c$.
Ändert man f an einem Anteil e der Eingaben und erhält einen Graphen
H, so gilt $|T\setminus H|\le c+eQ$. **Jede** Projektion von H
durch Weglassen zweier Achsen hat daher höchstens $c+eQ$ Lücken.
Wir werden auch benutzen, dass *dieselben* Zusatzpunkte alle
Projektionen ergänzen müssen.

### Affinitätstest

Für eine Funktion g zwischen Vektorräumen über dem Primkörper
sei $\rho$ die Fehlerwahrscheinlichkeit für

$$
g(z+s+t)-g(z+s)-g(z+t)+g(z)=0
$$

bei unabhängigen gleichverteilten z,s,t. Der Abstand zu einer
affinen Funktion ist höchstens $12\rho$. Umgekehrt ist $\rho$
höchstens viermal der Abstand.

Zum Beweis fixiere einen Basispunkt z mit bedingter Fehlerquote
höchstens $\rho$. Für $b(s)=g(z+s)-g(z)$ scheitert die Additivität
bei höchstens diesem Anteil aller Paare. Falls $\rho\ge1/12$ ist
nichts zu zeigen. Für festes x und unabhängige u,v stimmen
$b(x+u)-b(u)$ und $b(x+v)-b(v)$ mit Wahrscheinlichkeit mindestens
$1-2\rho$ überein. Benutze die Additionsgleichungen für
$(x+u,v)$ und $(x+v,u)$. Der häufigste Wert L(x) hat deshalb
Masse mindestens $1-2\rho$. Durch Teleskopieren der Differenzen
von u nach $u+x$ und weiter nach $u+x+y$ folgt
$L(x+y)=L(x)+L(y)$, denn mit Wahrscheinlichkeit mindestens
$1-6\rho$ stimmen alle drei Differenzen mit ihren häufigsten
Werten überein. Somit ist L linear über dem Primkörper. Aus der
mittleren Fehlerquote folgt
$\Pr_x[b(x)\ne L(x)]\le\rho/(1-2\rho)$.
Rücktranslation beweist die Behauptung. Die Gegenrichtung ist
die Vereinigungsschranke.

### Zusammenfügen

Seien $A_y(x)$ und $B_x(y)$ optimale lokale Modelle. Dann ist
$\Pr[A_y(x)\ne B_x(y)]\le d_X+d_Y$. Wende den Test in y auf
$y\mapsto A_y$ mit Zielraum der *affinen Abbildungen* in x an.
Eine von null verschiedene affine Abbildung ist auf mindestens
$1-1/p$ der x ungleich null. Nach Auswertung bei zufälligem x
kann der Test nur scheitern, wenn mindestens einer der vier Werte
vom entsprechenden Wert von $B_x$ abweicht. Daher ist die
Fehlerquote im Funktionenraum höchstens $4(d_X+d_Y)/(1-1/p)$.
Wir erhalten ein in beiden Blöcken separat affines Modell

$$
F(x,y)=b+\sum_i a_i z_i+\sum_{i\in X,j\in Y} b_{ij}x_i y_j,
\qquad z=(x,y),
$$

mit Vektorkoeffizienten in der Ausgabeebene und
$\Pr[F\ne f]\le 100(d_X+d_Y)$. Setze H gleich seinem Graphen,
$E=T\setminus H$, $\epsilon=|E|/Q\le100u$.

## 9. Welche gemischten Terme sind möglich? (C)

Schreibe $D_i$ für den Vektorkoeffizienten von $z_i$ bei festem
anderen Block. Eine Eingabe heiße richtungsfest, wenn alle Werte
von $D_i$ in einer festen Vektorgeraden liegen. Kein $D_i$ ist
identisch null und keine seiner beiden Komponenten ist identisch
null. Sonst fehlen bei Weglassen von i und einer Ausgabe mindestens
$(1-1/p)Q$ Stellen. Wir setzen hier und bis §11 $\epsilon<1/10$
voraus. Die Richtung einer richtungsfesten Eingabe unterscheidet
sich somit von beiden Ausgabeachsen.

Für $b_{ij}\ne0$ muss mindestens einer der beiden Indizes
richtungsfest mit Richtung $[b_{ij}]$ sein. Halte alle anderen
Eingaben fest. Auf dem Paar steht bis auf Translation

$$
v s+w t+b_{ij}st.
$$

Wenn v,w beide nicht parallel zu $b_{ij}$ sind, hat eine skalare
Projektion quer zu $b_{ij}$ die Form $\alpha s+\beta t$ mit
beiden Koeffizienten ungleich null. Auf jeder ihrer Niveaulinien
ist die zweite Komponente echt quadratisch, also werden höchstens
$(p+1)/2$ Werte getroffen. Falls keiner der beiden Indizes die
behauptete Eigenschaft hat, passiert dies mit Wahrscheinlichkeit
mindestens $1-2/p$, da die beiden Determinanten nicht identisch
verschwindende affine Funktionen sind. Das widerspricht der
Lückenschranke für das Paar i,j. Beide zugleich können die
Eigenschaft ebenfalls nicht haben, sonst liegt die ganze Bildmenge
jeweils in einer Geraden.

## 10. Das Richtungsargument (C)

**Geradenlemma.** Seien $l\le p$ affine Funktionen einer Variablen
über $\mathbb F_p$ gegeben, darunter zwei verschiedene Konstanten.
Sind ihre Werte bis auf b Argumente paarweise verschieden und
$2b<l$, so sind alle Funktionen konstant.

Nimm b als tatsächliche Zahl schlechter Argumente. Bei $b=0$
folgt die Aussage durch Schnitt mit einer Konstanten. Sonst bilde

$$
R(Z,t)=\prod_{i=1}^l(Z-f_i(t)).
$$

Dividiere $Z^p-Z$ in $\mathbb F_p[t][Z]$ durch R und multipliziere R
mit dem Quotienten. Das Produkt P ist normiert vom Grad p in Z
und hat Gesamtgrad höchstens p, da die Division durch das normierte
R den Gesamtgrad der Zwischenreste nicht erhöht. Für jedes gute t
ist $P(Z,t)=Z^p-Z$. Die Koeffizienten von $Z^k$ in der Differenz
haben Grad höchstens $p-k$ in t und verschwinden daher identisch
für $k>b$. Bei schlechtem t folgt $P(Z,t)=Z^p+g(Z)$ mit
$\deg g\le b$. Die Anzahl r der verschiedenen Werte ist höchstens b,
da sie Nullstellen von $Z+g(Z)$ sind. Dieses Polynom ist nicht null,
weil eine doppelte Nullstelle von P vorliegt. Die Ableitung von P
ist nicht identisch null, sonst hätten alle Funktionen denselben
Wert (unmöglich wegen der Konstanten). Sie hat Grad höchstens b−1
und mindestens l−r Nullstellen mit Vielfachheiten. Widerspruch. ∎

**Anwendung.** Fixiere einen richtungsfesten Index i und nenne den
gegenüberliegenden Block W. Bei zufälliger Belegung des Blocks von i
sind mit Wahrscheinlichkeit mindestens $1-2\epsilon$ alle
$D_j$, $j\in W$, und beide Ausgabeachsen paarweise unabhängige
Spalten. Tatsächlich ist H bei dieser Belegung ein affiner Graph
über W. Bei Abhängigkeit zweier Spalten verfehlt er in der
entsprechenden Projektion mindestens den Anteil $1-1/p$.
Die nötigen Punkte von E liegen sämtlich bei derselben Belegung.
Dies erlaubt die Wahl des fehlerhaften Paars **nach** der Belegung.

Sei a die feste Richtung von i, dargestellt durch einen Vektor.
Beim Variieren von $z_i=t$ ändert sich jede Spalte von W um ein
Vielfaches von a. In einer projektiven Karte mit $[a]$ als
Fernpunkt sind daher alle Richtungen affine Funktionen von t,
falls keine Spalte parallel zu a ist. Letzteres muss man prüfen.
Eine Spalte mit $b_{ij}\ne0$ kann bei speziellen Restbelegungen
parallel zu a sein. Wähle einen solchen Index j mit
$b_{ij}\ne0$ zum Widerspruch. Nach §9 ist seine Determinante
mit a als Funktion der Restbelegung nicht identisch null.
Mit Wahrscheinlichkeit mindestens $1-1/p$ ist sie ungleich null.
Wähle eine solche Restbelegung mit höchstens $4\epsilon p$
schlechten t (Mittelung). Entferne aus der Liste diejenigen
Spalten, die für alle t parallel zu a sind. Es gibt höchstens eine,
weil es ein gutes t gibt. Die beiden Ausgabeachsen bleiben als
verschiedene Konstanten, ebenso die nichtkonstante Funktion zu j.
Explizit wird $v+t\lambda a$ in der Basis $(a,a')$ durch
$(v_1+t\lambda)/v_2$ dargestellt. Das Geradenlemma liefert

$$
8\epsilon p\ge |W|+1. \tag{2}
$$

Damit ist für $\epsilon<h/(8p)$ jeder gemischte Term ausgeschlossen.
Ist F affin, erzwingt die Lückenschranke die Unabhängigkeit jedes
Spaltenpaars. Der Graph selbst ist das gesuchte Blatt. Dies beweist
bereits den Teil von A mit der Schwelle $a h/p$.

## 11. Auch ein Block mit nur einer Eingabe (C)

Sei $|X|\le |Y|$ und $\epsilon\le p^{-0.48}$. Nach (2) kann
kein richtungsfester Index aus X an einem gemischten Term beteiligt
sein. Somit sind alle beteiligten Indizes aus Y richtungsfest.
Auch die übrigen Y-Spalten sind konstant. Ihre Richtungen sind
paarweise verschieden, da bei mindestens einer Belegung von X
alle Y-Spalten und beide Ausgaben paarweise unabhängig sind.

Angenommen, j in X ist an einem gemischten Term beteiligt. Seine
Spalte $D_j(y)$ ist nicht richtungsfest. Fixiere alle X-Eingaben
außer j so, dass der Anteil von E, gemessen an der Graphgröße
dieses Schnitts, höchstens $\epsilon$ ist. Schreibe $t=x_j$,
$z=(y,\text{Ausgaben})$, $B'=p^{|Y|}$. In dieser Zeile gilt
$|E_{\rm Zeile}|\le\epsilon pB'$ und die Graphblätter haben
Gleichungen

$$
A(z)+tF_1(z)=0,\qquad F_1(z)=D_j(y).
$$

Hier ist A der Modellwert bei null minus Ausgabepaar.
Durch Translation von t wähle das Blatt bei null mit paarweise
unabhängigen Prüfspalten. Das geht durch die Belegungszählung
aus §10 innerhalb der Zeile. Die vier affinen Formen sind unabhängig,
da A die Ausgaben enthält und $D_j$ nicht richtungsfest ist.

**Konstante Spalten.** Für alle bis auf $o(p)$ Indizes i in Y
ist $(F_1)_i\ne0$. Zum Beweis betrachte einen Index mit
$(F_1)_i=0$ und $a=A_i$. Für mindestens den Anteil
$(1-1/p)/p$ der Belegungen von $Y\setminus\{i\}$ ist
$D_j$ ein von null verschiedenes Vielfaches von a, mit höchstens
einer Ausnahme unter den Richtungen. Denn das Bild von $D_j$
ist entweder die ganze Ebene oder eine affine Gerade abseits
von null. Im zweiten Fall entfällt nur deren Parallelrichtung.
Auf diesen Belegungen trifft H beim Weglassen von i,j höchstens
p der $p^2$ Ausgabepaare. Pro Index braucht man daher mindestens
$(1-1/p)^2 B'$ Ergänzungen. Ein Punkt aus E zahlt nur für
eine solche Richtung, weil $D_j$ am Punkt selbst bereits ein
nichtverschwindendes Vielfaches von a sein muss. Somit gibt es
höchstens $1+O(\epsilon p)$ konstante Spalten in Y.

**Variable Spalten.** Für $\gg p$ Indizes gilt also
$(F_1)_i=\lambda_i A_i$ mit $\lambda_i\ne0$. In §4 war das
singuläre Blatt ganz abwesend. Hier ist es vorhanden, hat aber
in der Projektion zu kleines Bild. Betrachte die verschärften
Stellen (1) mit $F_1$ anstelle von F und i anstelle des dortigen j.
Die beiden skalaren Formen quer zu $A_i$ haben unabhängige lineare
Teile, weil A die Ausgaben enthält und $D_j$ modulo $A_i$ nicht
konstant ist. Für Letzteres streiche gegebenenfalls die eine
Parallelrichtung des affinen Geradenbilds.

Die Bedingungen sind invariant unter Änderung von $y_i$.
Kein t erreicht eine solche Stelle. Reduktion modulo $A_i$
erzwingt $t=-1/\lambda_i$, und dann widerspricht die volle
Gleichung der Forderung $F_1-\lambda_i A\ne0$.
Nach §4 sind es je i mindestens $(1-2/p)B'$ Stellen.
Die dortige Zählung der Projektivitäten gilt unverändert für
die vier unabhängigen affinen Formen auf $|Y|+2$ Variablen.
Punkte mit mindestens $p^{0.48}$ Treffern decken pro i nur
$O(p^{-0.04}B')$. Alle anderen zusammen kosten höchstens
$\epsilon p^{1.48}B'$ Treffer. Für $\epsilon=o(p^{-0.48})$
oder bereits für $\epsilon\le a' p^{-0.48}$ mit genügend
kleinem absolutem $a'>0$ ist das unmöglich. Dies beweist A
zusammen mit §10 und $\epsilon\le100u$. ∎

## 12. Zufällige kleine Koordinatenmengen (Satz R, C)

Hier liefert ein anderer Zugriff auf §8 eine quantitative
Bedingung in allen Dimensionen. Sei $\rho_m$ die Fehlerquote des
Affinitätstests mit gleichverteiltem z und unabhängigen s,t auf
derselben zufälligen m-Menge der N Eingaben, sonst null.
Es gilt $d_m\le12\rho_m\le48d_m$ nach §8.

**Erste Schranke.** Teile die Eingaben nach zufälliger Permutation
in $k=\lceil N/\lfloor m/2\rfloor\rceil$ Stücke der Größe
höchstens $\lfloor m/2\rfloor$. Zerlege zwei gleichverteilte
Vollschritte in die entsprechenden Teilschritte. Die gemischte
Differenz ist durch zweimaliges Teleskopieren eine Summe von
$k^2$ gemischten Differenzen, je an einem um die vorangegangenen
Teilschritte verschobenen Punkt. Bedingt auf sämtliche Schritte
ist dieser Punkt gleichverteilt. Ergänze die Vereinigung der
beiden jeweiligen Stücke zufällig auf m Indizes. Sie ist nach
Ergänzung gleichverteilt. Eine dort optimale affine Funktion
annulliert die betreffende Differenz, auch wenn beide Schritte
im selben Stück liegen. Jeder der vier Punkte kostet im Mittel
höchstens $d_m$ Fehlerwahrscheinlichkeit. Also

$$
d_N\le12\rho_N\le48k^2d_m.
$$

**Verbesserung nach der ersten Approximation.** Sei $\alpha=d_N$
und g ein optimales globales Modell. Für eine zufällige m-Fläche
der Eingaben sei U der relative Fehler von g darauf. Dann

$$
\mathbb E[U(1-U)]\ge(m/N)\alpha(1-\alpha).
$$

In der orthogonalen Produktzerlegung des Fehlerindikators wird
bei Mittelung in den m Achsen jeder nichtkonstante Anteil mit
Wahrscheinlichkeit mindestens m/N vernichtet (eine seiner aktiven
Achsen genügt). Die erwartete verlorene Varianz ist die linke
Seite. Dies folgt auch durch Entwicklung in den Produktcharakteren.

Ist das optimale lokale Modell die Einschränkung von g, so kostet
es U. Andernfalls kostet es mindestens $1-U-1/p$, und durch
Optimalität ist dann $U\ge(1-1/p)/2$. Somit gilt

$$
d_m\ge (m/N)\alpha(1-\alpha)-2\alpha/(p-1).
$$

Für $m\ge3$ und $\alpha\le1/8$ folgt $d_m\gg(m/N)\alpha$.
In diesem Fall ist g im Fenster ein zulässiges Blattmodell, weil
$\alpha+c/Q<1-1/p$ sonst der Lückenschranke widerspräche.
Also $M\le c+\alpha Q$. Für $M\ge\theta pc$ folgt die
behauptete Grenze. Bei $\alpha>1/8$ genügt die erste Schranke. ∎

**Reichweite.** Für $m$ von der Größenordnung p ist die Bedingung
von R schon durch die erste Schranke gegeben. Für kleine m spart
die zweite Schranke nach Eintritt in $\alpha\le1/8$ einen Faktor
der Größenordnung p/m. Satz A verwendet nur zwei vorgegebene
komplementäre Blöcke und braucht keine Zufallsauswahl. Ein
gemischter Term $x_i y_j$ allein ist bei beiden lokalen Tests
unsichtbar. Hier ist die Blockierung in §§9–11 wesentlich.

**Verbleibende Hürde.** Es fehlt selbst bei großem Matching ein
Verfahren, die Symbolnamen und Ausgabekoordinaten so zu wählen,
dass die beiden lokalen Abstände in A klein genug werden oder
der Vierpunktfehler aus R unter seine notwendige Schwelle fällt.
Die Blockierung liefert für sich zunächst nur fast bijektive
Projektionen. Ein solcher Schluss auf additive Identitäten wurde
hier nicht gezeigt. Die Ergebnisse verlangen keine Vorgabe von
Syndromlisten.

## 13. Anwendung auf die einzelnen Schnitte von V (C)

Für jeden Schnitt w aus V darf man die zwei Ausgabekoordinaten,
die Wahl des Graphen und die Aufteilung der restlichen Eingaben
unabhängig treffen. Die Symbolnamen bleiben gemeinsam. Fordere
für beide Blöcke mindestens p/4 Eingaben. Schreibe
$D=B\sum_w(d_{X,w}+d_{Y,w})$.
Dann gibt es eine Wahl der Blätter in V mit

$$
L\ll c+D.
$$

Denn §§8–10 gelten wörtlich für die $p-r$ freien Koordinaten
mit B statt Q und $c_w$ statt c. Die Zahl der Geraden ist noch
höchstens p. Überschreitet $c_w/B+d_{X,w}+d_{Y,w}$ die konstante
Schwelle, genügt ein beliebiges zulässiges Blatt, weil dann
$B+c_w\ll c_w+B(d_{X,w}+d_{Y,w})$. Summation gibt die Behauptung.
Dieselbe Aussage gilt mit den beiden lokalen Vierpunktfehlern
anstelle der Abstände nach §8.

Insbesondere verlangt bei $r=1$ ein Gegenbeispiel im Fenster

$$
D\gg_{\theta,K}\min(pc,p^{0.51}B).
$$

Hier kann der Summand c absorbiert werden, weil $c\le KB$ gilt.
Für $r=o(\sqrt p)$ folgt allgemeiner
$D\gg_\theta p^{0.51}c/r$ aus V. Damit ist die in §7 benötigte
Approximation auf lokale additive Tests zurückgeführt, auch wenn
kein gemeinsames Ausgabepaar in den Schnitten vorgegeben wird.

## 14. Kontrollen zum Nachtrag (Rechnung C)

[approximation.py](../../scripts/fernziel/lemma_z_allgemein2_astra/approximation.py)
läuft mit dem Befehl aus §6. Die dortigen Laufzeiten betreffen nur
den ursprünglichen Teil. Mit Nachtrag dauerte der Vergleich mit
der Referenz rund 5,3 s auf derselben Maschine.

* §8. Alle 19 683 skalaren Funktionen auf der Ebene über dem
  Dreierkörper erfüllen beide Testungleichungen. Abstand und
  Fehlerquote werden durch vollständige Zählung bestimmt.
* §10. Nach Normierung der zwei Konstanten auf 0,1 werden für
  p=5,7 alle Mengen von 3 bis p verschiedenen affinen Funktionen
  mit diesen Konstanten und mindestens einer Steigung ungleich
  null geprüft. Bei p=7 und sieben Funktionen sind es 1 533 938
  Familien, mit mindestens vier schlechten Argumenten.
* §§8–10. Für p=5 werden bei festen linearen Spalten (1,1),
  (1,2), (1,3) alle 625 Paare von Vektorkoeffizienten zu tx und
  ty durchlaufen. Alle sind auf beiden Blöcken separat affin.
  Unter den 624 mit gemischtem Term beträgt der kleinste maximale
  Projektionsverlust 20 von 125.
* §11. Bei $A=(x+y-u,x+2y-v)$ und $F_1=(x+2y,x+4y)$ werden
  für alle t einschließlich der singulären Parameter die Bilder
  direkt aufgezählt. Je Eingabe liegen bei p=5 bzw. 7 alle
  16 bzw. 36 verschärften Stellen außerhalb der Bilder.

Die Kontrollen prüfen weder die asymptotischen Konstanten noch
die Existenz geeigneter Symbolnamen für allgemeine Schichten.
