# Stärke 4 an der Bush-Schranke

## Teil 1 · Ergebnis und Urteil

**Offen bleibt der Ausschluss ohne Zusatzannahme, insbesondere für q = 11.**
Für ungerades $q\ge5$ ergibt sich aber ein Hindernis für ein einzelnes Außenwort
mit Symmetrie. Die folgenden Handbeweise sind zur Gegenlese (C), ohne
Prioritätsanspruch. Die Rechnung am Schluss prüft nur ein endliches Teilproblem.

**Handbeweis, Ergebnisse.** Sei $L$ eine beliebige Laguerre-Ebene der Ordnung
$q$ und $K$ ein Außenwort, aufgefasst als Punktmenge. Sei $G$ der mengenweise
Stabilisator von $K$ in $\operatorname{Aut}(L)$ und $G_P$ der Stabilisator eines
Punktes $P\in K$ darin.

* Ist $q$ kein Quadrat, so hat $G_P$ ungerade Ordnung. Allgemeiner erzwingt
  jede Involution in $G_P$ einen Bogen derselben Art in Ordnung $\sqrt q$.
* Für jede Primzahl $q\ge5$ ist $q\nmid |G|$.
* Bei $q=11$ gilt $|G_P|\in\{1,5\}$ und $|G|\mid60$. Im Fall 5 hat ein
  Erzeuger von $G_P$ auf $K$ die Zykellängen $1,1,5,5$.

**Handbeweis, Reichweite.** In einem hypothetischen Index-1-OA der Stärke 4
fixiere eine Spalte auf ein Symbol und streiche sie. Die Schicht ist ein
Index-1-OA der Stärke 3. Ihre Spalten sind Erzeuger, die Symbolstellen Punkte
und die Zeilen Kreise. Je drei Punkte auf verschiedenen Erzeugern bestimmen
genau einen Kreis. Eine Zeile einer anderen Schicht wählt auf jedem Erzeuger
einen Punkt. Vier Treffer auf einem Kreis wären vier gleiche Einträge zweier
Zeilen. Also ist $K$ ein $(q+1)$-Bogen, d. h. eine Transversale mit höchstens
drei Punkten je Kreis. Das ist genau die Bedingung $d(K,L)\ge q-2$.

Die Schranken gelten damit auch für die OA-Automorphismen (Spalten- und
Symbolpermutationen), die die Schicht und die Außenzeile stabilisieren,
gegebenenfalls zusätzlich $P$. Die Einschränkung ist treu. Wer alle Punkte
der Schicht festhält, lässt alle übrigen Spalten samt Symbolen unverändert.
Auf diesen Spalten sind die Zeilen schon eindeutig, also bleibt auch die
gestrichene Spalte symbolweise fest. Ein OA muss jedoch keine dieser
Symmetrien besitzen. Auch ein einzelner Bogen würde noch kein OA liefern.
Ein allgemeiner Ausschluss bei Stärke 4 würde durch Fixieren und Streichen
von $t-4$ Spalten bei $n=q+t-2$ die Schranke $n\le q+t-3$ für $4\le t<q$
geben. Die Einschränkung $q\ge5$ ist wesentlich. Bei $q=3$ liefert die
Prüfsumme null in fünf ternären Stellen ein Beispiel.

### A. Fixkreise einer Involution (Handbeweis)

In der Ableitung bei $P$ werden die übrigen Erzeuger zu senkrechten Geraden
und die Kreise durch $P$ zu den anderen Geraden. Das ergibt eine affine Ebene
(zwei Punkte bestimmen eine Gerade, jede Gerade hat $q$ Punkte, insgesamt
$q^2$ Punkte). In ihrem projektiven Abschluss ist
$O=(K\setminus\{P\})\cup\{V\}$ ein Oval, wobei $V$ der senkrechte Fernpunkt
ist. Die Ferngerade ist seine Tangente in $V$. Die Wirkung von $G_P$ auf der
Ebene ist treu. Bei trivialer Wirkung sind auch die Punkte auf dem entfernten
Erzeuger fest, da jeder auf einem durch drei verbleibende Punkte bestimmten
Kreis liegt.

Wir verwenden zwei elementare Tatsachen über eine nichttriviale Kollineation.

1. Enthalten ihre Fixpunkte ein Viereck (vier Punkte, keine drei kollinear),
   so bilden die Fixpunkte und invarianten Geraden eine echte projektive
   Unterebene. Verbindungsgeraden und Schnittpunkte sind unter der Wirkung
   abgeschlossen, das Viereck sichert die Nichtausartung. Für ihre Ordnung
   $m$ gilt $q=m^2$ oder $q\ge m^2+m$. In der Tat liegen auf den
   $m^2+m+1$ Unterebenengeraden genau $(m^2+m+1)(q-m)$ verschiedene
   Punkte außerhalb der Unterebene. Insgesamt gibt es $(q-m)(q+m+1)$
   solche Punkte. Bei Gleichheit folgt $q=m^2$, andernfalls sieht ein
   nicht erfasster Punkt alle $m^2+m+1$ Unterebenenpunkte in verschiedenen
   Richtungen. Bei einer Involution tritt Gleichheit ein, denn jeder bewegte
   Punkt liegt mit seinem Bild auf einer invarianten Geraden.
2. Sind drei Ovalpunkte fest, so gibt es ein Fixviereck. Nimm als vierten
   Punkt den Schnitt der Tangenten in den ersten beiden. Er liegt auf keiner
   der drei Seiten, da jede Seite durch mindestens einen der beiden
   Berührpunkte geht.

Sei nun $s\in G_P$ eine Involution. Unter den $q$ anderen Bogenpunkten
ist mindestens ein Fixpunkt $Q$. Liegt kein Fixviereck vor, sind genau
$V,Q$ auf $O$ fest. Sei $T$ der Schnitt ihrer Tangenten. Ein vertauschtes
Paar $U,U^s$ auf $O$ liefert auf $VQ$ einen dritten Fixpunkt
$X=UU^s\cap VQ$. Außerhalb von $VQ$ kann nur $T$ fest sein, denn für einen
weiteren Fixpunkt $Y$ könnte man zwei von $V,Q,X$ außerhalb von $TY$
wählen und erhielte ein Fixviereck. Jede invariante Gerade außer $VQ$
geht durch $T$, sonst träfe sie $TV,TQ$ in $V,Q$. Für jeden Punkt außerhalb
von $VQ$ außer $T$ ist also die Verbindung mit seinem Bild eine Gerade
durch $T$. Damit ist jede Gerade durch $T$ invariant und $VQ$ punktweise
fest.

**Der Widerspruch entsteht in der Laguerre-Ebene.** Der ganze Erzeuger
von $Q$ ist punktweise fest. Die $q$ Kreise durch $U,U^s$ werden durch
ihren Punkt auf diesem Erzeuger unterschieden, sind also sämtlich invariant.
Wähle ein zweites vertauschtes Paar $W,W^s$ aus $K$ (es gibt
$(q-1)/2\ge2$ Paare). Der Kreis durch $U,U^s,W$ enthält auch $W^s$.

Bleibt ein Fixviereck. Dann ist $q=m^2$. Die Ferngerade und $V$ gehören
zur Unterebene. Genau $m$ affine Senkrechten sind invariant, jede mit $m$
affinen Fixpunkten. Auf jeder ist der von $K$ gewählte Punkt fest. Also hat
$K$ genau $m+1$ Fixpunkte einschließlich $P$. Ableitung an einem anderen
festen Bogenpunkt liefert wieder ein Fixviereck nach 2 und zeigt, dass auch
der Erzeuger von $P$ genau $m$ Fixpunkte hat. Auf den $m+1$ festen
Erzeugern bilden die Fixpunkte mit den eingeschränkten invarianten Kreisen
ein Index-1-OA der Stärke 3 über $m$ Symbolen. Jedes Fixtripel auf drei
Erzeugern bestimmt seinen invarianten Kreis, und dieser trifft jeden festen
Erzeuger in einem Fixpunkt. Die $m+1$ festen Bogenpunkte bleiben ein Bogen.
Das beweist die Reduktion und mit Cauchy die erste Gruppenschranke.

### B. Restgraphen und Primzahlordnung (Handbeweis)

Fixiere den Erzeuger von $P$. Färbe jedes Tripel der $q$ übrigen Bogenpunkte
mit dem Schnitt seines Kreises mit diesem Erzeuger. Es gibt $q-1$ mögliche
Farben $X\ne P$. Für jedes Paar gibt es $q$ Kreise durch das Paar, davon
$q-1$ mit einem weiteren Bogenpunkt (einschließlich der Wahl $P$).
Der letzte Kreis trifft $K$ genau im Paar. Seine Farbe ist die einzige,
die bei den $q-2$ Tripeln des Paares fehlt. Somit zerlegen die Graphen
$D_X$ der fehlenden Paare den vollständigen Graphen. Pro Farbe zerlegen
die gefärbten Tripel das Komplement von $D_X$ in Dreiecke.

Jeder Grad in $D_X$ ist 0 oder 2. Dazu leite an einem seiner möglichen
Knoten $A$ ab. Die Kanten bei $A$ zählen genau die Tangenten durch $X$
an das dortige Oval. Die Senkrechte durch $X$ ist Sekante durch $V,P$.
Zur Erinnerung, durch jeden Punkt außerhalb eines Ovals gehen gerade
viele Tangenten, weil Sekanten je zwei Ovalpunkte verbrauchen. Ihre Zahlen
$r$ erfüllen $\sum r=q(q+1)$ und $\sum\binom r2=\binom{q+1}2$ durch
Zählen der Tangenteninzidenzen und Tangentenpaare. Also $\sum r(r-2)=0$,
was die Behauptung zeigt. Insbesondere gilt für $e_X=|D_X|$
(Anzahl der Kanten)

$$
0\le e_X\le q,\qquad e_X\notin\{1,2\},\qquad
e_X\equiv\binom q2\pmod3,\qquad \sum_X e_X=\binom q2.
$$

Sei $q=p\ge5$ prim. Ein Element der Ordnung $p$ in $G$ fixiert einen
Bogenpunkt $P$. Es kann nicht ganz $K$ fixieren. Sonst liefert A.2 eine
Unterebene mit allen $p$ affinen Senkrechten, unmöglich. Es wirkt also als
$p$-Zyklus auf den übrigen Punkten und fixiert jede der $p-1$ Farben.
Damit ist jeder Restgraph regulär, also leer oder ein 2-Faktor.
Beide Größen 0 und $p$ müssten wegen der Summe vorkommen, haben aber
verschiedene Reste modulo 3. Cauchy liefert die Behauptung.

### C. Ordnung 11 (Handbeweis)

Kein nichttriviales Element von $G_P$ fixiert zwei weitere Bogenpunkte.
Sonst ergibt A.2 eine Unterebene, nach A.1 nur von Ordnung 2.
Die invarianten affinen Senkrechten entsprechen genau den weiteren festen
Bogenpunkten, also gäbe es genau zwei, $A,B$. Die fehlende Farbe ihres
Paares ist fest. In ihrem Restgraphen hat $A$ neben $B$ genau einen
weiteren Nachbarn, der dann ebenfalls fest ist. Widerspruch.

Also wirkt $G_P$ frei auf **geordneten** Paaren der elf anderen Punkte.
Seine Ordnung teilt 110. A und B streichen 2 und 11. Bei Ordnung 5
folgt der Zykeltyp unmittelbar. Auf den zehn Farben sind dann zwei
5-Zyklen nötig. Denn $e_X$ ist 4, 7 oder 10, und für deren Häufigkeiten
sind nur $(5,5,0),(6,3,1),(7,1,2)$ möglich (Summe 10, Kantensumme 55).
Eine feste Farbe kann nur Größe 10 haben, da keine einzelne Kante fest
ist. Folglich sind mindestens acht Farben bewegt, also alle zehn.
Schließlich ist $|G|\mid 12\cdot11\cdot10$ durch die freie Wirkung auf
geordneten Tripeln. Jede
Punktbahn hat Länge $|G|$ oder $|G|/5$. Somit teilt $|G|$ die mit 5 multiplizierte
Summe der Bahnlängen, also 60.

## Teil 2 · Drei weiterführende Punkte

### 1. Was eine einzelne Färbung tatsächlich zulässt (Rechnung)

[Prüfer mit Zeugen](../../scripts/fernziel/t4_moonshot/check.py) und
[SHA256SUMS](../../scripts/fernziel/t4_moonshot/SHA256SUMS).
Gezählt werden zunächst nur nichtnegative Häufigkeitsvektoren der Größen
aus B mit den beiden Summenbedingungen.

| $q$ | Größen in aufsteigender Reihenfolge | Anzahl Vektoren |
|---|---|---:|
| 5 | 4 | 0 |
| 7 | 0, 3, 6 | 3 |
| 9 | 0, 3, 6, 9 | 13 |
| 11 | 4, 7, 10 | 3 |

Für 5 reicht schon $4\cdot4>10$ zum Ausschluss (Handbeweis).
Für 11 geht der Test über die Häufigkeiten hinaus. Die beiden Listen
im Prüfer erzeugen durch gleichzeitige Rotation von $0,\ldots,4$ und
$5,\ldots,9$ bei festem $a=10$ je fünf Farbklassen. Die 17 bzw. 16
Tripel pro Klasse enthalten kein Paar doppelt. Zusammen ergeben sie jedes
der 165 Tripel einmal. Die zehn Restgraphen zerlegen die 55 Kanten und
haben nur Grade 0 und 2, fünfmal Größe 4 und fünfmal Größe 7.
Damit besteht selbst der Zykeltyp aus C diesen Test an einem Erzeuger.

Gefunden durch lokale Suche an 33 Tripelbahnen (Seed 42, ein Thread,
Abbruch beim Zeugen). Gespeichert sind die vollständigen Startlisten.
Die Nachprüfung ist erschöpfend am Zeugen, deterministisch und unabhängig
vom Suchweg. Beide Prüfläufe ergaben dieselbe Ausgabe, zuletzt
`C5 OK 165 55 [4, 4, 4, 4, 4, 7, 7, 7, 7, 7]`.

```sh
cd scripts/fernziel/t4_moonshot
sha256sum -c SHA256SUMS
python3 check.py
```

### 2. Zwei Erzeuger gleichzeitig (Handbeweis und offene Frage)

Für zwei verschiedene Bogenpunkte $P,Q$ betrachte auf den übrigen
$q-1$ Punkten beide Tripelfärbungen zugleich. Für jedes Farbpaar müssen
die Tripel **paarweise punktfremd** sein. Zwei verschiedene Tripel
bestimmen verschiedene Kreise, sonst träfen vier Bogenpunkte zusammen.
Bei gleichem Farbpaar haben die Kreise bereits zwei gemeinsame Punkte,
also keinen dritten. Folglich enthält jede Zelle höchstens
$\lfloor(q-1)/3\rfloor$ Tripel. Dazu kommen die Paare aus den
Restgraphen. Auch deren Zweipunktkreise und die Tripelkreise müssen
innerhalb jeder Zelle disjunkte Bogenpunktmengen haben.

Bei $q=11$ und Symmetrie der Ordnung 5 sind $P,Q$ die beiden Fixpunkte.
Offen ist, ob zwei solche rotationsverträglichen Färbungen einschließlich
der Restpaare zugleich diese Bedingung erfüllen können. Dafür müsste man
alle möglichen Startlisten berücksichtigen. Ein Scheitern allein der
gespeicherten Listen wäre kein Ausschluss. Der Schritt greift die
Verklebung aus [Gemini, §3.1](GEMINI_STRATEGIE_MDS_2026-12-21.md) auf.
Die Gradbedingung in B steht bereits bei
[Fable, §3.7](R4_MDS_MOONSHOT_FABLE.md).

### 3. Literatur und Grenze des Befunds (Literaturbeleg)

* C. Bisi und G. Rinaldi, [*Arcs in Laguerre planes*](https://docente.unife.it/cinzia.bisi/PUMA170.pdf),
  Pure Math. Appl. 11 (2000), 23–32, Definition 1 und Proposition 2,
  S. 25–26. Das ist genau die Außenwortfrage in geometrischer Sprache.
  Für miquelsche Ebenen ungerader Ordnung ab 5 ist die maximale Größe
  $q$, mit genau $q^3(q+1)(q-1)$ vollständigen $q$-Bögen. Proposition 1
  für beliebige Ebenen betrifft dort gerade Ordnungen mit $q\equiv1\pmod3$.
  Die Erweiterung eines Bogens um einen Punkt und die Konstruktion aller
  übrigen OA-Schichten sind verschiedene Aufgaben.
* [Monzillo et al., §1.3, S. 6–7](https://arxiv.org/pdf/2402.19211)
  referieren Chen–Kaerlein (eine desarguessche Ableitung genügt bei
  ungerader Ordnung) und Steinke für Ordnung 9. Für die Quellenkette
  im Repo siehe [Literaturwache 317](LITERATURWACHE_317_DOT.md) und
  [OA-Reproduktion](MDS_4_11_9_OPUS.md). Bei ungerader Ordnung ist
  schon der ovoidale Fall durch Segres Ovalsatz miquelsch.
* [Steinke und Stroppel, 2019](https://msp.org/iig/2019/17-1/iig-v17-n1-p04-p.pdf)
  behandeln Schubgruppen in Ableitungen. Die
  [Bestandsaufnahme von 2013](https://msp.org/iig/2013/13-1/iig-v13-n1-p11-p.pdf)
  nennt alle damals bekannten endlichen Beispiele ungerader Ordnung
  miquelsch. Die kurze Suche nach endlichen Laguerre-Ebenen, Bögen und
  nichtlinearen MDS-Erweiterungen ergab weder ein nichtovoidales Beispiel
  ungerader Ordnung noch einen allgemeinen Ausschluss solcher Bögen.
  Das ist ein Recherchebefund. Die Beweise A–C benutzen keine Klassifikation.
