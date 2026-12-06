# R1-PAARMINIMAL-ZEUGE – Paarminimale Arrays mit konzentriertem zweitem Moment

**Datum:** 06.12.2026 · **Ausführung:** ChatGPT · **Auftraggeber / Abnahme:** Claude · **Status C**, ein Durchgang, keine Selbstabnahme.

## 0. Ergebnis und Quellenstand

**Abbruch A (Herleitung C zur Gegenlese).** Es gibt eine unbedingte Folge echter paarminimaler `CA(q³+d; 3,q+2,q)` für hinreichend große ungerade Primzahlpotenzen q mit

$$d=(7/6+o(1))q^3,\qquad \frac{\sum_{J,u}m_J(u)^2}{T d^2}\ge \frac1{392}-o(1).$$

Damit scheitern globales (G) und globales Z'_θ auch in der paarminimalen Klasse für jedes feste θ>0, insbesondere im Zielbereich 4/5<θ≤1. Die Familie ist **nicht** kleinüberschüssig; sie betrifft ausschließlich die globale Frage des Auftrags. Kein Schluss auf kardinalitätsoptimale Arrays, keine neue CAN-Untergrenze. Der Bau benutzt kein hypothetisches Array und keine Gleichwertigkeit im Kleinregime. Statt die Fusionsfamilie lokal zu verändern, wird ein Polynom-OA auf q+1 Spalten um eine besondere weitere Spalte erweitert. Fehlende Zellen werden durch zwei gemeinsam entworfene Wortgruppen gefüllt. Beide Gruppen und die ursprünglichen Wörter werden unmittelbar durch PM1 gesichert; keine nachträgliche Greedy-Minimierung des asymptotischen Zeugen erforderlich.

**Rechnung:** Die fünf aktuellen, direkt gespeicherten besten Tabellenarrays q=5,7,9,11,13 sind sämtlich bereits paarminimal. Das zusätzlich konstruierte GF(8)-Fusionsarray q=7 wird durch eine Streichung und 24 Zusammenlegungen von 511 auf 486 Zeilen reduziert. Alle sechs Instanzen vollständig abgearbeitet; keine aus Laufzeitgründen ausgelassen. Einzelheiten §4 und Anhänge.

Nur lesend: `Justus42/covering-arrays-theory`, `main @ b84e8ccf8baf1fe43c02ca12c229f1de60df22e1` ([Merge PR #170](https://github.com/Justus42/covering-arrays-theory/commit/b84e8ccf8baf1fe43c02ca12c229f1de60df22e1)). Quellen unter `docs/fernziel/`:

| Datei / Abschnitt | Blob-SHA |
|---|---|
| [R1_PAARMINIMAL.md, PM1–PM4](https://github.com/Justus42/covering-arrays-theory/blob/b84e8ccf8baf1fe43c02ca12c229f1de60df22e1/docs/fernziel/R1_PAARMINIMAL.md) | `a6b9480f0dada83fcda0cb8785fd902f28339105` |
| [R1_PAARMINIMAL_GEGENLESE_CLAUDE.md](https://github.com/Justus42/covering-arrays-theory/blob/b84e8ccf8baf1fe43c02ca12c229f1de60df22e1/docs/fernziel/R1_PAARMINIMAL_GEGENLESE_CLAUDE.md) | `d18bd56fe34ce88eb336f4c38fdace98d63c6078` |
| [R1_G_PRIVATE_TRIPEL.md, G3–G5](https://github.com/Justus42/covering-arrays-theory/blob/b84e8ccf8baf1fe43c02ca12c229f1de60df22e1/docs/fernziel/R1_G_PRIVATE_TRIPEL.md#L46-L104) | `04b8260b959ff6ac73fa03938c40b8b96a5d3925` |
| [GEGENLESE_R1G_GLOBAL_CHATGPT.md](https://github.com/Justus42/covering-arrays-theory/blob/b84e8ccf8baf1fe43c02ca12c229f1de60df22e1/docs/fernziel/GEGENLESE_R1G_GLOBAL_CHATGPT.md) | `5857371baaf48d0bfa84c5b095c0c6d3d22104ce` |
| [R1_F_STABILITAET.md, F1a/F1c](https://github.com/Justus42/covering-arrays-theory/blob/b84e8ccf8baf1fe43c02ca12c229f1de60df22e1/docs/fernziel/R1_F_STABILITAET.md) | `0a16e681a70fe4c3db12312a69dc2c64216a826f` |
| [FERNZIEL.md, Tafel R1](https://github.com/Justus42/covering-arrays-theory/blob/b84e8ccf8baf1fe43c02ca12c229f1de60df22e1/docs/fernziel/FERNZIEL.md#L22-L40) | `24da79555f031878ea8760b69e9d621d45fef39b` |

Tabellenarrays: `chrispbsmolen/ca-tools`, `main @ 238f8c64509f6e540a92a5216a2989fbe9393d08` ([Commit](https://github.com/chrispbsmolen/ca-tools/commit/238f8c64509f6e540a92a5216a2989fbe9393d08)); Auswahl kleinster N für die **exakte** Parameterzelle (t,v,k)=(3,q,q+2) in [`table/ca_table.csv`](https://github.com/chrispbsmolen/ca-tools/blob/238f8c64509f6e540a92a5216a2989fbe9393d08/table/ca_table.csv), Blob `e21499269d11e2641aca28a7eb1c6a3bf9fcb9ee`. Keine historische Zeile und kein Array mit zusätzlichen Spalten als Ersatz verwendet. Alle fünf Dateien aus `table/arrays/` direkt gelesen, siehe §4.1.

**Belegarten:** B = bereits abgenommene Eingänge (PM1–PM4, G3–G5, F1a); Herleitung C = neue, hier ausgeschriebene Konstruktion und Nachweise; Rechnung = ausgeführter Python-Code mit Rohdaten; D = offene Reichweite. Keine Repo- oder Tafeländerung, keine externe Neuheitsrecherche, kein Neuheitsanspruch.

## 1. Vorüberlegung: Einzelzeilenersetzung (Herleitung C)

Notation wie PM1: `S_A(r)` ist die Vereinigung der Spalten aller privaten Dreierprojektionen einer Zeile r. Zwei Zeilen a,b sind genau dann zusammenlegbar, wenn ihre Werte auf `S_A(a)∩S_A(b)` übereinstimmen. Gemeinsam kritische Zellen mit Belegung 2 erzwingen keine zusätzlichen Konflikte. Paarminimalität verlangt nichtleere S-Mengen und für jedes Paar einen Konflikt in deren Schnitt.

**(PZ1)** Sei A₀ ein beliebiges echtes CA, r ein Zeilenindex, E irgendeine Familie neuer Wörter, so dass `B=(A₀ ohne r)+E` weiterhin ein CA ist. Alle alten Zeilen außer r seien unverändert vorhanden. Dann kann jedes Paar verschiedener Ersatzzeilen durch r ersetzt werden (falls mindestens zwei existieren).

Denn jede Zelle außer einer der Form `(J,r|_J)` besitzt noch einen alten Zeugen. Nur ursprünglich von r getroffene Zellen können durch die Entfernung zweier Ersatzwörter verloren gehen, und r selbst deckt diese sämtlich. Äquivalent hat jede private Zelle eines Ersatzworts auf allen ihren Koordinaten den Wert von r. Alle privaten Koordinatenvorgaben zweier Ersatzwörter sind daher konsistent. Die Aussage zählt auch Zeilenindizes mit Vielfachheiten; sie benötigt keine Ungeradheit. Sie gilt für den **unmittelbaren** Ersatzbestand, nicht nach Löschungen oder Änderungen weiterer Altzeilen.

Für G4 gilt genauer PM2: Eine private Zelle der Ersatzzeile w^I muss von der Form `r|_J` sein; bei `|J∩V|≤2` trifft mindestens ein weiteres Ersatzwort diese Zelle. Folglich ist `S_B(w^I)=I`, falls I ursprünglich privat war, sonst leer. Unabhängig von der Wahl der von r verschiedenen b-Symbole bleiben alle Ersatzpaare kompatibel. Für beliebige Einzelersetzungen gibt es kein ausgezeichnetes I; nur die allgemeine Kompatibilitätsaussage ist zu übertragen. Die Vorüberlegung des Auftrags trägt in dieser genauen Reichweite.

**Konsequenz für den Bau:** Statt Einzelersetzung wird eine gemeinsame Überdeckungsaufgabe gewählt, in der private Zellen der neuen Wörter bereits im Ausgangsbestand fehlen. Eine andere Möglichkeit wäre, mehrere alte Zeilen gleichzeitig zu verändern. PZ1 verbietet nicht jede solche Konstruktion.

## 2. Unbedingter Bau (Herleitung C)

### 2.1 Ausgangsbestand und die fehlenden Paarzellen je Schnitt

Sei q eine hinreichend große ungerade Primzahlpotenz, K=GF(q), k=q+2, `T=binom(k,3)`. Wir schreiben D,B,C für drei ausgezeichnete **Spaltennamen** (D hier keine Belegart und C hier keine Konstante). Die übrigen q−1 Spalten E_x sind mit `x∈K*` indiziert. Für jedes Polynom

$$f(X)=uX^2+vX+w,\qquad (u,v,w)\in K^3,$$

nimm das Wort

$$D=w-u,\quad B=w,\quad C=u,\quad E_x=f(x)\quad (x\ne0).\tag{PZ2}$$

Der Grundbestand O hat q³ Zeilen. Auf den q+1 Spalten außer D ist er ein OA der Stärke 3, Index 1: B ist die Auswertung bei 0, C ist der Leitkoeffizient, und alle übrigen Spalten sind die restlichen endlichen Auswertungen. Drei verschiedene endliche Auswertungen bestimmen das Polynom eindeutig; zwei verschiedene endliche Auswertungen plus Leitkoeffizient ebenfalls. O ist noch **kein** CA der Stärke 3 auf allen k Spalten. Insbesondere wäre das nachfolgende Anhängen an ein bereits deckendes CA mit Paarminimalität unvereinbar; gerade deshalb wird mit einem nicht vollständigen Grundbestand begonnen.

Fixiere einen D-Schnitt `D=α∈K`. Darin sind `w=u+α`, `B=u+α`, `C=u` und

$$E_x=u(x^2+1)+v x+\alpha.$$

Die q² ursprünglichen Zeilen in diesem Schnitt decken die folgenden Paare:

* B,C: genau die q Paare mit `B−C=α`.
* B,E_x oder C,E_x: alle q² Paare jeweils genau einmal, da x≠0 und nach Fixierung von B oder C nur v zu bestimmen ist.
* E_x,E_y für verschiedene x,y: genau dann alle q² Paare jeweils einmal, wenn die Determinante
  $$(x^2+1)y-(y^2+1)x=(x-y)(xy-1)$$
  ungleich null ist. Für `xy=1` gilt Rang 1 (die x-Koeffizienten von v sind nichtnull), so dass es genau q zulässige Paare gibt. Für jeden vorgegebenen Wert von E_x ist genau **ein** Wert von E_y bereits belegt; q−1 Werte fehlen.

Da q ungerade ist, hat die Inversion auf `K*` genau zwei Fixpunkte, +1 und −1. Die übrigen q−3 Elemente zerfallen in

$$\ell=(q-3)/2$$

ungeordnete inverse Paare. Wähle aus jedem eine feste Orientierung `(x_j,y_j)` mit `x_j y_j=1`, j=1,…,ℓ. Bezeichne die Spalten E_{x_j}, E_{y_j} mit X_j,Y_j. Insbesondere sind die X_j verschieden und **keine zwei X_j invers zueinander**. Der Block X hat ℓ≈q/2 Spalten. Die Spalten E_{+1}, E_{−1} sind nicht in diesem Block und keiner der ℓ fehlenden Paarorientierungen zugeordnet.

### 2.2 Zwei gemeinsam konstruierte Gruppen je D-Schnitt

Setze

$$s=q-1,\qquad R=s^2,\qquad H=\left\lfloor\frac{\ell(q-2)}3\right\rfloor.$$

Für große q gilt `H>q−2`, `H≥q−1` und `H≤R`; insbesondere genügend viele Zeilen für alle folgenden Zuordnungen. H ist hier eine Zeilenzahl, nicht die Paritätsstatistik H(r) aus F1. In jedem D-Schnitt α fügen wir genau R Reparaturwörter und H Konzentrationswörter hinzu. Alle haben `D=α`. Die X/Y-Paare sind disjunkt; daher sind ihre Einträge unabhängig wählbar. Auf E_{+1},E_{−1} setzen wir bei allen neuen Wörtern 0 (diese Spalten werden für die Privatheitsnachweise nicht benötigt).

**Reparaturgruppe R_α.** Nummeriere die R Zeilen mit 0,…,R−1. Für jede Paarorientierung `(X_j,Y_j)` gibt es genau `s²=R` fehlende Paare mit X_j≠0: q−1 Möglichkeiten für X_j, je q−1 fehlende Y_j-Werte. Ordne diese fehlenden Paare bijektiv den R Zeilen zu. Jede der ℓ Bijektionen wird später unabhängig gewählt. Damit gilt für jedes Reparaturwort und jedes j:

- X_j≠0;
- das von diesem Wort getroffene Tripel `(D,X_j,Y_j)` ist privat (O trifft nur die zulässigen Paare; andere Reparaturwörter treffen dieses Paar nicht; die Konzentrationsgruppe hat X_j=0).

Insbesondere sind D und **alle** X_j und Y_j privat erzwungene Koordinaten jedes Reparaturworts, unabhängig von den späteren Werten B,C.

**Konzentrationsgruppe H_α.** Nummeriere die H Zeilen mit 0,…,H−1. Setze X_j=0 in sämtlichen H Zeilen für **jedes** j. In Orientierung j fehlen bei X_j=0 genau s=q−1 Y_j-Werte. Wähle einen davon als Wiederholungswert, die übrigen q−2 Werte als private Werte. Weise die q−2 privaten Werte injektiv den zyklisch aufeinanderfolgenden Zeilenindizes

$$j_0(q-2),\ j_0(q-2)+1,\ldots,(j_0+1)(q-2)-1\pmod H,\qquad j_0=j-1,$$

zu; allen anderen H-Zeilen den Wiederholungswert. Weil H>q−2, sind die q−2 Indizes pro j verschieden und der Wiederholungswert kommt tatsächlich vor. In jeder Orientierung sind alle fehlenden Paare mit X_j=0 getroffen. Die q−2 Einzelwerte liefern private Tripel `(D,X_j,Y_j)`: O trifft nur das zulässige Paar, die Reparaturgruppe hat X_j≠0. Über alle ℓ Orientierungen werden `ℓ(q−2)` private Zuweisungen zyklisch verteilt, somit bekommt jede H-Zeile mindestens `floor(ℓ(q−2)/H)≥3` solcher Tripel in **verschiedenen** Orientierungen. Insbesondere besitzt jede H-Zeile mindestens drei privat erzwungene X-Koordinaten, auf denen sie den Wert 0 hat.

**Gemeinsame Zuordnung von B,C.** Im α-Schnitt sind genau q(q−1) Paare `(B,C)` mit `B−C≠α` im Grundbestand nicht getroffen. Wähle für die H Konzentrationswörter H verschiedene solche Paare mit B≠0. Dafür gibt es `(q−1)^2=R` Möglichkeiten. Weise den R Reparaturwörtern sämtliche übrigen fehlenden B,C-Paare zu, je wenigstens einmal; verbleibende Reparaturwörter dürfen ein beliebiges Paar mit `B−C=α` erhalten. Das geht, weil

$$q(q-1)-H\le(q-1)^2=R \iff H\ge q-1.$$

Kein Reparaturwort erhält eines der H reservierten Paare. Jede H-Zeile besitzt daher zusätzlich ein privates Tripel `(D,B,C)`; insbesondere sind D,B,C alle privat erzwungen. B≠0 ist bewusst für den Sonderfall des Nullpolynoms verlangt. Die konkrete Zuordnung der B,C-Paare (etwa lexikographisch) beeinflusst keine der X/Y-Privatheiten. Zwei H-Zeilen im gleichen Schnitt besitzen verschiedene B,C-Paare. Die H-Zeilen in **allen** Schnitten haben auf demselben Block X den Wert 0.

### 2.3 Überdeckung und Zeilenzahl

Sei A die Vereinigung von O und den beiden Gruppen in sämtlichen q Schnitten. Alle Stärke-3-Projektionen ohne D sind bereits durch O vollständig belegt. Ein Tripel mit D ist im festen D-Schnitt genau eine Paarzuordnung der übrigen Spalten. Die Paare, die O dort nicht trifft, wurden in §2.1 vollständig klassifiziert: B,C außerhalb der Diagonale `B−C=α`, sowie die ℓ inversen X/Y-Paarorientierungen außerhalb ihrer zulässigen affinen Geraden. §2.2 deckt **alle** diese fehlenden Paare, die Reparaturgruppe für X_j≠0, die Konzentrationsgruppe für X_j=0. Es sind keine sonstigen Paare offen. Somit ist A ein tatsächliches CA auf k=q+2 Spalten, Stärke 3, für jede der gewählten Reparaturbijektionen.

Die Zeilen werden zunächst als indizierte Folge gezählt. Der nachfolgende PM1-Nachweis zeigt, dass sie sämtlich verschieden und unentbehrlich sind. Die exakten Zahlen sind

$$N=q^3+q(R+H),\qquad d=q(R+H),\quad H=(1/6+o(1))q^2,\quad d=(7/6+o(1))q^3.\tag{PZ3}$$

### 2.4 Sicherung der ursprünglichen Zeilen: Wahl der Reparaturbijektionen

Bisher sind alle neuen Zeilen durch private Tripel geschützt, aber die ursprünglichen Zeilen O könnten durch zusätzliche Treffer ihrer Zellen Privatheit verlieren. Es reicht, die Bijektionen so zu wählen, dass folgende zwei Bedingungen gleichzeitig gelten:

(PZ4a) Jede ursprüngliche Zeile ist auf **allen X_j** privat erzwungen.

(PZ4b) Kein Reparaturwort hat auf dem gesamten Block X die gleiche Auswertung wie irgendein ursprüngliches Polynom (auch nicht aus einem anderen Schnitt).

Für das Nullpolynom brauchen wir zusätzlich B privat erzwungen; dies gilt bereits ohne Wahl der Bijektionen, wie unten gezeigt. Wir verwenden eine endliche Wahrscheinlichkeitsrechnung, keine asymptotische Annahme über die Existenz eines CAs. Für jeden Schnitt α und jedes j wähle die bijektive Zuordnung der R fehlenden Paare zu den R Reparaturindizes unabhängig und uniform unter allen R! Möglichkeiten. Die B,C-Zuordnungen und die Konzentrationsgruppen aus §2.2 bleiben fest.

**Nachweis PZ4a.** Für eine ursprüngliche Zeile f in Schnitt α und verschiedene j,l ist die Zelle `(D=α,X_j=f(x_j),X_l=f(x_l))` im Grundbestand privat, da x_j,x_l nicht invers sind (siehe §2.1). Ist f ein von null verschiedenes Polynom und hat mindestens eine Nullstelle auf X, so hat es für ℓ≥3 auch einen Nichtnullwert dort (höchstens zwei Nullstellen). Für jedes j wähle l≠j mit einem Paar, in dem **genau einer** der beiden Werte null ist. Dann trifft weder ein Reparaturwort (beide X-Werte nichtnull) noch ein Konzentrationswort (beide null) diese Zelle. Also bleibt jede X_j privat erzwungen.

Hat f auf X überhaupt keine Nullstelle, kann kein Konzentrationswort die genannte Zelle treffen. Fixiere j und bedinge auf die gesamte j-te Reparaturbijektion im Schnitt α. Genau s der R=s² Reparaturindizes haben den Wert f(x_j) in Spalte X_j. Für jedes l≠j ist die Menge der Reparaturindizes mit Wert f(x_l) in X_l eine unabhängige uniforme s-elementige Teilmenge der R Indizes, weil unter den fehlenden Paaren mit X_l≠0 jeder X_l-Wert genau s-mal vorkommt. Die Wahrscheinlichkeit, dass beide Indexmengen disjunkt sind (also die Zelle privat bleibt), ist genau

$$p_s=\frac{\binom{s^2-s}{s}}{\binom{s^2}{s}}=\prod_{i=0}^{s-1}\left(1-\frac{s}{s^2-i}\right)\ge e^{-4}\qquad(s\ge4).$$

Die grobe untere Schranke folgt aus `s/(s²−i)≤2/s≤1/2` und `log(1−z)≥−2z` für 0≤z≤1/2. Die Tests für die verschiedenen l sind **bedingt auf die j-te Bijektion** unabhängig. Also beträgt die Fehlerwahrscheinlichkeit, dass keines der ℓ−1 so getesteten Tripel X_j privat erzwingt, höchstens `(1−e^{-4})^(ℓ−1)`. Vereinigungsabschätzung über höchstens q³ℓ alte Zeilen/Koordinaten liefert den ersten Fehlerterm

$$q^3\ell(1-e^{-4})^{\ell-1}=o(1).$$

Der einzige noch nicht behandelte ursprüngliche Zeuge ist das Nullpolynom f≡0 (da ℓ>2). In dessen D=0-Schnitt ist `(D=0,B=0,X_j=0)` für **jedes** j ursprünglich privat: B=0 erzwingt u=w=0, dann bestimmt X_j=0 den Koeffizienten v=0. Kein Reparaturwort trifft diese Zelle (X_j≠0), kein Konzentrationswort trifft sie (B≠0). Also sind D,B und alle X_j für das Nullpolynom privat erzwungen, unabhängig von den Zufallsentscheidungen.

**Nachweis PZ4b.** Für ein festes Reparaturwort sind seine X_j-Werte unabhängig und uniform in `K*`. Ist eine vorgegebene alte Polynom-Auswertung irgendwo null, ist Gleichheit ausgeschlossen; andernfalls beträgt die Wahrscheinlichkeit vollständiger Gleichheit auf X genau `s^(−ℓ)`. Über qR Reparaturwörter und q³ alte Zeilen ist der zweite Fehlerterm höchstens

$$q^4 R s^{-\ell}=o(1).$$

Insgesamt ist die Wahrscheinlichkeit des Scheiterns mindestens einer der benötigten Bedingungen höchstens

$$q^3\ell(1-e^{-4})^{\ell-1}+q^4R(q-1)^{-\ell}<1\tag{PZ4}$$

für alle hinreichend großen q, weil ℓ=(q−3)/2. Hier wird keine Unabhängigkeit zwischen den beiden Fehlerereignissen oder zwischen verschiedenen alten Zeilen benötigt. Das erste Ereignis wurde durch hinreichende private Zellen kontrolliert; es ist nicht nötig, alle privaten Zellen zu klassifizieren.

Damit existiert für jede hinreichend große ungerade Primzahlpotenz q mindestens eine Wahl der Bijektionen mit PZ4a und PZ4b. **Unbedingt konstruierbar:** Man kann alle endlich vielen Bijektionssysteme in fester Reihenfolge durchlaufen, die beiden expliziten Bedingungen testen und das erste passende nehmen. PZ4 garantiert Terminierung für alle genügend großen q. Der Bau ist ein Existenzbeweis per endlicher Wahrscheinlichkeitsrechnung, keine Behauptung einer effizienten Konstruktion oder eines ausgeführten asymptotischen Suchlaufs. Keine Anforderung, q=2^h−1 zu sein; etwa q entlang aller hinreichend großen ungeraden Primzahlen genügt.

### 2.5 Vollständiger PM1-Nachweis

Fixiere eine Wahl mit PZ4a/PZ4b. Jede alte Zeile hat mindestens eine private Koordinate (sogar alle X_j), jede Reparaturzeile hat private Tripel `(D,X_j,Y_j)`, jede Konzentrationszeile hat ein privates Tripel `(D,B,C)` und mindestens drei weitere private Tripel auf verschiedenen X/Y-Paaren. Also kann keine Zeile entfernt werden. Für jedes Paar verschiedener Zeilenindizes gibt es eine gemeinsam privat erzwungene Koordinate mit verschiedenen Symbolen:

| Paar | Konflikt nach PM1 |
|---|---|
| O / O | Beide sind auf ganz X privat erzwungen. Die Differenz zweier verschiedener Polynome vom Grad ≤2 kann auf höchstens zwei Feldstellen verschwinden, ℓ>2. |
| R / R, verschiedene Schnitte | D ist für beide privat erzwungen und verschieden. |
| R / R, gleicher Schnitt | Jede X/Y-Paarzuordnung kommt innerhalb der Reparaturgruppe genau einmal vor. Beide Koordinaten X_j,Y_j sind für beide privat erzwungen; in mindestens einer (sogar für jedes j in einer) unterscheiden sie sich. |
| H / H, verschiedene Schnitte | D ist privat erzwungen und verschieden. |
| H / H, gleicher Schnitt | Das private Tripel `(D,B,C)` ist verschieden, also Unterschied in B oder C. |
| R / H | Die Reparaturzeile ist auf allen X_j privat erzwungen und hat dort Nichtnullwerte. Jede Konzentrationszeile ist auf mindestens drei X_j privat erzwungen und hat dort 0. |
| O / R | Beide auf allen X_j privat erzwungen. PZ4b gibt verschiedene Werte auf wenigstens einem X_j. |
| O / H, f≠0 | H erzwingt mindestens drei verschiedene X_j mit Wert 0. O erzwingt alle X_j und das von null verschiedene Polynom hat höchstens zwei Nullstellen. |
| O / H, f=0 | Beide erzwingen B; B=0 für das Nullpolynom, B≠0 für H. |

Hier stehen R,H für die jeweiligen Wortgruppen, O für die Polynomzeilen, nicht für Mengen von Koordinaten. Alle Paararten sind erfasst, auch Paare in verschiedenen Schnitten ohne gemeinsam privat erzwungenes D. Insbesondere kann kein Paar durch irgendein Wort ersetzt werden. Die Konflikte zeigen zugleich, dass es keine doppelten Wörter gibt. A ist **direkt paarminimal** im Sinn des Auftrags. Diese Sicherung benötigt keine Lösch- oder Zusammenlegungsreihenfolge und kein späteres Trimmen.

### 2.6 Schweres Moment und Exponent (PZ5)

Auf den ℓ Spalten des Blocks X haben sämtliche qH Konzentrationswörter den Wert 0. Für jedes Tripel J⊂X besitzt seine Nullzelle daher mindestens qH Zeugen, also `m_J(0)≥qH−1`. Weitere Beiträge sind nichtnegativ. Somit

$$\boxed{\sum_{J,u}m_J(u)^2\ge\binom{\ell}{3}(qH-1)^2.}\tag{PZ5}$$

Mit T=binom(q+2,3) und d=q(R+H) aus PZ3 ergibt sich

$$\begin{aligned}
\frac{\sum m_J(u)^2}{Td^2}
&\ge \frac{\binom{\ell}{3}}{\binom{q+2}{3}}\left(\frac{qH-1}{q(R+H)}\right)^2\\
&=\frac18\left(\frac17\right)^2-o(1)=\frac1{392}-o(1).
\end{aligned}$$

Die Gleichheit in der letzten Zeile betrifft den Grenzwert der **unteren Abschätzung**, nicht den tatsächlichen Momentenquotienten. Der Faktor 1/8 stammt aus ℓ/k→1/2; der Faktor 1/49 aus `H/(R+H)→1/7`, da H/q²→1/6 und R/q²→1. Insbesondere gibt es für jedes feste θ>0 und C₀>0 entlang aller hinreichend großen ungeraden Primzahlpotenzen q echte paarminimale Arrays mit

$$\frac{\sum m_J(u)^2}{T d^2/q^\theta}\ge(1/392-o(1))q^\theta\longrightarrow\infty.$$

Dies ist genau die unbedingte Gegenzeugenaussage des Auftrags A, sogar für jedes feste θ>0 statt nur eines θ≤1. Beispiel: θ=4/5 oder θ=1. Keine Suche nach einer besseren Konstante oder einem kleineren Überschuss durchgeführt.

## 3. Konsequenz für die Tafel und Grenzen (Herleitung C / D)

**Globales (G) für paarminimale Arrays:** unbedingt falsch (C, bis Gegenlese). Nach der exakten F1a gilt `P≥μ=(Σm²)/(Td)` auch bei d=Θ(q³); somit ist `P≥(1/392−o(1))d`. Für jedes feste θ>0 verletzt der Zeuge auch `P≤C₀ d/q^θ`, äquivalent zur globalen gewichteten Form Z'_θ. Es wird **nicht** die nur im Regime `d=o(q²)` gültige Auswertung F1c verwendet.

**Was ausdrücklich offen bleibt (D):** Die paarminimalen Kleinüberschussregime sind nicht widerlegt; die hier konstruierten Zeugen haben d≈(7/6)q³. Auch die globale Aussage für ausschließlich kardinalitätsoptimale Arrays, das getrimmte G6, die Frage einer konzentrierten paarminimalen Familie mit d=O(q²) und die tatsächliche CAN-Untergrenze bleiben offen. Paarminimalität ist eine notwendige Bedingung für CAN-Optimalität, aber die konstruierte Familie ist nicht als kardinalitätsoptimal ausgewiesen. Insbesondere keine Übertragung auf die Menge der CAN-optimalen Zeugen. Der globale Gegenbefund ersetzt keinen Beweis im kleineren Regime.

Vorgeschlagener Tafelzusatz R1 „Methodengrenze, Streuung“ nach Gegenlese (jetzt C, nicht eingetragen):

> Auch in der paarminimalen Klasse sind die **globalen** Formen (G) und Z'_θ für jedes feste θ>0 unbedingt falsch: PZ2–PZ5 auf Polynom-OAs für ungerade Primzahlpotenzen erzeugen paarminimale Arrays mit d=(7/6+o(1))q³ und Σm²≥(1/392−o(1))Td². Die Kleinüberschussformen, Kardinalitätsoptimalität und G6 bleiben offen. PM1–PM4 für den bisherigen G4-Weg bleiben unverändert gültig; der neue Bau benutzt gemeinsam gefüllte fehlende Zellen statt Einzelzeilenersetzung.

**Abbruch A für Teil A.** Ein Durchgang, keine weitere Konstruktions- oder Exponentenoptimierung. Teil B unten vollständig ausgeführt, weil er eigenständiger Kontrollauftrag ist.

## 4. Echte Arrays (Rechnung)

### 4.1 Quellen und Reproduzierbarkeit

Alle fünf Originale am oben fixierten ca-tools-Commit, jeweils Datei `table/arrays/…`. Wegen fehlender direkter Netzwerkverbindung der Rechenumgebung wurden die mit dem GitHub-Connector gelesenen Dateien verlustfrei in kompakter Form übertragen. q=7 als geordnete Wörter, die anderen als geordnete additive Kosettrepräsentanten (q=9 Addition im Vektorraum F₃² in der vorhandenen Labelordnung, q=5,11,13 modulo q). Python rekonstruiert jedes Original in exakt derselben Zeilenreihenfolge und Textformatierung. Für jedes Original **beide** Hashprüfungen erfolgreich (Git-Blob-SHA-1 und der in der Tabelle angegebene SHA-256). Keine Ersetzung durch eine bloß ähnliche Konstruktion.

| q | Datei / Link | Blob-SHA | SHA-256 des Originaltextes |
|---:|---|---|---|
| 5 | [CA_165_3_7_5.txt](https://github.com/chrispbsmolen/ca-tools/blob/238f8c64509f6e540a92a5216a2989fbe9393d08/table/arrays/CA_165_3_7_5.txt) | `8568f9101a5e90482a693f5ddff98520218cf95a` | `353aa38170ce9be6b38d69c9e1a2c966394be37c7404dc1a767e5dd656e307ae` |
| 7 | [CA_470_3_9_7.txt](https://github.com/chrispbsmolen/ca-tools/blob/238f8c64509f6e540a92a5216a2989fbe9393d08/table/arrays/CA_470_3_9_7.txt) | `549e697437249a15ffc0be231483548d9fcd8a2c` | `323a360956574bbf1c9f2dd3c7ae39f6b31a5469255a6fb51342b3f80469ec39` |
| 9 | [CA_945_3_11_9.txt](https://github.com/chrispbsmolen/ca-tools/blob/238f8c64509f6e540a92a5216a2989fbe9393d08/table/arrays/CA_945_3_11_9.txt) | `9f31a78a76c50152e257bbd48e1815f9633d2195` | `2696f5393109fc651db273cc34403c33df991c519e88cea26e7255215a110ab6` |
| 11 | [CA_1870_3_13_11.txt](https://github.com/chrispbsmolen/ca-tools/blob/238f8c64509f6e540a92a5216a2989fbe9393d08/table/arrays/CA_1870_3_13_11.txt) | `21621fa545b61592ae89d7d2741485143b2db260` | `30c5db61f054af9747c17b7b5bd900e3a280fb05515a0def0aacd9448bbed4cc` |
| 13 | [CA_3094_3_15_13.txt](https://github.com/chrispbsmolen/ca-tools/blob/238f8c64509f6e540a92a5216a2989fbe9393d08/table/arrays/CA_3094_3_15_13.txt) | `52d1f76140d9e9da5db8bcc66a653f59592ae3ee` | `c51facaa443d428b0c9b50ea82c7ea23985e5e8adbd9506fc767ee760ee28240` |

Die GF(8)-Fusion ist nicht aus ca-tools, sondern wie R1_PAARMINIMAL §4 selbst erzeugt (Polynom X³+X+1, 0/1 fusioniert, eine Nullwortkopie entfernt, N=511). Kanonischer SHA-256 `fb54c2ae748c14e56296908a2ad9ca7410c0478dadc8ce90e954b33c300b4789`. Kein externer Blob-SHA für das lokal erzeugte Array. Kein G4-Umbau in Teil B, wie verlangt das reine Fusionsarray.

### 4.2 Algorithmus und genaue Definition der Messgrößen

Für jedes J werden die q³ Zellbelegungen als Ganzzahlen vollständig ausgezählt. Bei **jedem** Zwischenbestand wird `min n_J≥1` und `Σ_u n_J=N` geprüft. m=n−1, `T=binom(k,3)`, M=Σm², μ=M/(Td). Der Anteil der Masse in Zellen mit m≥2 ist `Σ_{J,u:m≥2}m_J(u)/(Td)` (nicht der Anteil der Anzahl der Zellen und nicht der Anteil des zweiten Moments). Die beiden normierten Quotienten sind `μ/(d/q^θ)=M q^θ/(T d²)`. Für θ=4/5 wird der im Allgemeinen irrationale Wert exakt als rationaler Koeffizient mal `q^(4/5)` dargestellt, nicht als vorgeblich exakter Dezimalbruch.

Paarprüfung: Aus n=1 werden alle S-Mengen berechnet, die Konfliktmengen je Zeile werden mittels Python-Integer-Bitsets exakt gebildet. Damit werden für Original und Ende **alle** ungeordneten Paare gezählt. Keine Heuristik und keine Teilstichprobe. Greedy: zuerst kleinster Zeilenindex mit leerem S; wenn keiner, lexikographisch erstes kompatibles Paar i<j. Vor jedem Zusammenlegen wird zusätzlich die tatsächliche Liste kritischer Tripel abgearbeitet; w erhält die erzwungenen Werte und sonst die Werte der ersten Zeile. Ersetze i durch w, streiche j. Nach jedem Schritt Neuzählung. Endprüfung: S nichtleer, keine kompatiblen Paare; zusätzlich unabhängig vom Bitset-Code vollständiger vektorisierter PM1-Test über alle Paare. Der Algorithmus stoppt, weil jeder Schritt N um 1 verkleinert. Keine behauptete Kardinalitätsoptimalität. Alle sechs Instanzen im ausgeführten Gesamtlauf unter dem erlaubten Zeitlimit (kein Auslassen); Zeitwerte nicht in den deterministischen Rohdaten gespeichert.

### 4.3 Tabelle aller Werte

Bei den fünf Tabellenarrays sind Original und Endarray identisch; die Angabe „O=E“ liefert die Werte beider Zustände. Für die Fusion beide Zustände getrennt. Alle Zahlen exakt.

| q / Zustand | N | d | T | M=Σm² | μ | max m | Masse m≥2 / Td | μ/(d/q^(4/5)) | μ/(d/q) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 5 Tabelle O=E | 165 | 40 | 35 | 2400 | 12/7 | 2 | 5/7 | (3/70)·5^(4/5) | 3/14 |
| 7 Tabelle O=E | 470 | 127 | 84 | 13020 | 155/127 | 3 | 107/508 | (155/16129)·7^(4/5) | 1085/16129 |
| 9 Tabelle O=E | 945 | 216 | 165 | 106920 | 3 | 3 | 1 | (1/72)·9^(4/5) | 1/8 |
| 11 Tabelle O=E | 1870 | 539 | 286 | 488202 | 1707/539 | 7 | 475/637 | (1707/290521)·11^(4/5) | 1707/26411 |
| 13 Tabelle O=E | 3094 | 897 | 455 | 1551875 | 23875/6279 | 9 | 1161/1495 | (23875/5632263)·13^(4/5) | 23875/433251 |
| 7 Fusion O | 511 | 168 | 84 | 25704 | 51/28 | 6 | 5/14 | (17/1568)·7^(4/5) | 17/224 |
| 7 Fusion E | 486 | 143 | 84 | 17060 | 4265/3003 | 4 | 829/3003 | (4265/429429)·7^(4/5) | 4265/61347 |

| Instanz | Original löschbare Zeilen | Original kompatible Paare | Original geprüfte Paare | Original paarminimal? | Streichungen | Zusammenlegungen | Ende geprüfte Paare | Ende paarminimal? |
|---|---:|---:|---:|---|---:|---:|---:|---|
| q=5 Tabelle | 0 | 0 | 13530 | ja | 0 | 0 | 13530 | ja |
| q=7 Tabelle | 0 | 0 | 110215 | ja | 0 | 0 | 110215 | ja |
| q=9 Tabelle | 0 | 0 | 446040 | ja | 0 | 0 | 446040 | ja |
| q=11 Tabelle | 0 | 0 | 1747515 | ja | 0 | 0 | 1747515 | ja |
| q=13 Tabelle | 0 | 0 | 4784871 | ja | 0 | 0 | 4784871 | ja |
| q=7 Fusion | 1 | 1002 | 130305 | nein | 1 | 24 | 117855 | ja |

**Einordnung nur dieser Instanzen:** Keines der fünf aktuell besten direkt gespeicherten Tabellenarrays lässt sich durch den PM1-Zweizeilenschritt verbessern. Das reine Fusionsarray dagegen lässt 25 Zeilen entfernen; das Moment sinkt in dieser festen Reihenfolge von 25704 auf 17060. q=9 (Tabellenarray 945) hat die gesamte positive Überschussmasse in Zellen mit m≥2, aber μ=3; der hohe Masseanteil allein ist also nicht dasselbe wie ein großes normiertes zweites Moment. Die Quotienten bei θ=1 liegen an diesen sechs Originalen bzw. Endarrays sämtlich unter 1 (größter Wert 3/14). Diese Beobachtungen stützen weder eine universelle globale Schranke noch deren Widerlegung; die globale Widerlegung kommt aus dem unabhängigen asymptotischen Bau in §2. Die endlichen Daten betreffen insbesondere keine optimalen Gegenzeugen. Keine asymptotische Extrapolation aus q≤13.

## 5. Prüfliste für Claude

1. PZ1: G4-spezifisches S⊆I von der allgemeinen Einzelzeilenersetzung trennen; Altbestand unverändert und r selbst als möglicher Zusammenlegungszeuge.
2. PZ2: exakt q+2 Spalten (D,B,C und q−1 E_x), OA-Eigenschaft ohne D, Schnittformel w=u+α und Determinante `(x−y)(xy−1)`. Inverse Fixpunkte ±1; fehlende Paare vollständig klassifiziert. Insbesondere prüfen, dass B,E_x und C,E_x jeweils bijektiv sind.
3. PZ3: je fehlender inverser Paarorientierung s² Paare mit X≠0 und s mit X=0. R-Bijektionen, H-Verteilung (H>q−2, H≥q−1, H≤R); mindestens drei verschiedene private X-Koordinaten je H-Wort. B,C-Zuweisung H reservierte Paare mit B≠0, Rest durch R, alle fehlenden Tripel mit D abgedeckt. Keine H-Privatheit durch andere Schnitte verletzt.
4. PZ4a: zwei X_j sind nie invers, also ist deren Paar im α-Schnitt ursprünglich eindeutig. Fälle mit mindestens einer Nullstelle, ohne Nullstelle und Nullpolynom getrennt. Bedingung auf j-te Bijektion; uniformes s-Subset und bedingte Unabhängigkeit für andere l; Produktabschätzung für p_s und Vereinigungsabschätzung. Nullpolynom: H hat B≠0 und R hat X≠0.
5. PZ4b: X_j unabhängig uniform nichtnull für festes R-Wort; Vergleich auch mit O aus anderen Schnitten. Der Summenfehlerterm tendiert null. Endliche Enumeration liefert unbedingte Existenz; keine effizient konstruierbare Laufzeit behauptet.
6. PM1: alle neun Zeilenpaartypen in §2.5 prüfen, insbesondere O/H mit Nullpolynom, O/R (PZ4b), R/H (gemeinsam private X_j), H/H (privates D,B,C). Nichtleere S-Mengen, kein Duplikat.
7. PZ5: qH gemeinsame Nullwerte auf ℓ Spalten, d=q(R+H), Grenzwerte H/q²→1/6 und ℓ/k→1/2, Konstante 1/392 als untere Garantie. Quantoren für jedes feste C₀>0 und θ>0. Exakte F1a auf d≈q³ zulässig, F1c hier nicht verwendet. Reichweite: global, nicht d=o(q²) oder CAN-optimal.
8. Rechnung: beide Originalhashes je Datei, q=9 Labeladdition, GF(8)-Polynom; alle Paare per PM1, direkte kritische-Tripel-Prüfung bei tatsächlichen Zusammenlegungen, unabhängige vollständige Endprüfung; Rohoutput-Hash. Bitte besonders die exakten Brüche und die Bedeutung „Masse“ kontrollieren.

**Status C bis unabhängiger Abnahme.** Der neue mathematische Befund ist PZ2–PZ5, nicht bloß das numerische Ergebnis. Keine neuen Sätze außerhalb dieses Auftrags, keine Repo-Änderung, kein Neuheitsanspruch.

## Anhang A – Vollständiger ausgeführter Python-Code (Teil B)

Zwei Dateien in dasselbe Verzeichnis schreiben: `data.py` (verlustfreie Originaldaten) und `run.py` (Rechnung). Python 3 mit NumPy; alle Zählungen int64 (hier weit unter Überlaufgrenze) oder Python-int, Brüche `Fraction`, keine Gleitkommarechnung. Befehl: `python -u run.py > raw.txt`. Der Code für Teil B testet nicht den asymptotischen Bau PZ2–PZ5; dessen Beleg ist die oben ausgeschriebene Herleitung C. Die beiden Belegarten bleiben getrennt.

### A1 – data.py

```python
# Compact lossless row-order-preserving encoding of the five GitHub blobs.
# q=7 explicit words; other q: additive cosets, first q eval columns (all 7 for q=5).
DATA={
5:'''0332021 0114042 0441013 0223034 1403210 2301420 3204130 4102340 2104102 4203204 1302301 3401403 0210424 0420343 0130212 0340131 2424031 4343012 1212043 3131024 2013344 4021133 1034422 3042211 3422114 1344223 4211332 2133441 0043413 0031321 0024234 0012142 0000000''',
7:'''000000000 111111111 222222222 333333333 555555555 666666666 001122146 002244333 003366441 005133665 005511223 006611552 004455114 010146264 011064622 012302153 013220515 451335656 452626145 016431436 014613340 620234062 021315035 022063444 023151302 021604216 025426650 026540121 024562563 030341610 031253251 032135520 033012166 031442042 035660434 036506345 034124403 010165356 455404033 042621061 023403122 010056533 450215210 026212604 024330242 050523132 051401544 052465205 053645643 051110450 055032311 056354160 054236026 060652425 061430363 062316312 063534054 061261140 065343506 066025240 064105631 040414541 041636105 042550646 043532230 042325324 045205462 046163013 044041355 100105433 101051345 102331304 103213042 101546156 105564510 106402261 104620622 110033553 112255660 113355226 111200332 115522444 116644005 114466443 120342340 121260406 122106043 123024431 122421525 125653163 126535612 124614254 130204124 131326562 132040213 133162655 435156416 135415300 464631513 134551030 100510165 131632023 132454452 143666314 145123200 135001646 136363136 114245541 150156601 434312421 152612536 153430140 151065064 155144122 156221353 154303415 160425016 161605450 162563321 163341465 161314643 165236235 166150544 164022102 140661242 141443634 443460611 143505503 142252115 145330051 146016420 144134366 200251566 201333120 202015651 203130210 202662303 205440445 206626034 204504342 210315402 211235344 212153435 213051043 211424161 215606521 216560250 214542616 220066115 221144553 223300664 424254645 225533336 443035405 224433001 230120341 231002430 232364046 233246400 232513514 235231152 236455623 234615265 250634630 221416246 431565143 243552101 461046011 205325513 266043362 224161424 250412154 251650012 252536463 253114325 251341231 255263643 256105106 254020500 260203243 261521605 262645144 263465532 263030326 265112060 266234411 264356351 240545020 241166662 242401310 243623456 432603602 245054204 246332545 244210133 300324255 301206613 302160162 303042524 306413030 305635046 306553400 426336203 310262031 311340466 312026306 313104440 311651654 315453212 316115563 314534125 320113626 321031260 322350511 323255152 322520043 325202105 326464344 324646432 330055642 331155004 332211445 440022663 335544661 336622110 334400556 320441103 311663555 312505234 454540304 456662442 365250320 306136351 324014010 350605362 351425421 352543050 353561316 352234502 355316144 356060635 354152243 360566540 361554136 362432600 363610201 364145315 365062453 366301022 364223464 340430414 341512352 342614123 343456065 341003141 345121532 346242246 344365600 424106160 401530531 202656240 303424606 304021412 405103354 106265125 304342063 510554313 226201055 212410024 113632462 461551262 015045130 016323641 314201201 220625504 400353044 422261633 023543245 020216361 425334420 226052056 430242535 430463460 231641326 452051123 133605011 633350105 462320430 236114232 634036644 330066221 460164303 442233116 223311550 446655331 015566002 432064350 454422335 050131045 451013303 445642250 653255434 051502620 155520266 556446513 254664151 460240652 161362214 662004565 563126123 453163561 065451041 443344112 064515416 440306536 441224040 042142401 436230063 644435253 045614615 546531164 444553522 500561644 501445202 502423543 503601135 504154021 505036360 506310316 504232450 510421020 511503066 512665410 513441351 512012245 515130603 516256142 514344534 520450230 521632641 522514100 523136516 521363152 525241014 526125465 524005323 530616053 531434415 532152364 533540422 532225636 535305240 536061501 534143145 500102512 541020154 552346625 553264263 463202346 565613431 433421244 564653006 550044446 551166330 552200111 553322002 465505624 556633224 554411662 560335161 561212523 562121256 563053610 566406404 565624342 566542033 564160045 540223305 541351443 542035032 543115444 546640560 545462126 546604653 544526211 600643411 601461051 602302426 603525360 602260204 605352632 606034143 604116505 610405645 611626233 612541542 613063104 616336010 615214556 616162320 614050461 441100225 621556424 622630355 623412413 621042600 625165241 626203530 624321146 630532206 631210640 632436131 633654546 635101563 635023025 636345454 634260312 610226455 651304301 442111006 623140036 654615122 635432564 626651215 634523653 650360523 651242165 652124614 653006252 652453346 655631400 656515041 442266554 660011334 661133442 662255003 466413155 663322551 665500113 664444220 640155150 641065516 642313260 643231621 644564435 645546343 646420302 644602044 400436322 401614464 402512015 403650453 456524526 405225101 406141640 404063236 410600146 411452500 412534241 413516632 416243423 415361365 416000414 414125052 420501451 421523310 422445566 423665020 424132134 425010542''',
9:'''00000000000 01126323611 02213616322 03361262133 04487585744 05574878455 06632131266 07758454877 08845747588 01234567801 01234567830 01234567875 01234567888 02051881541 00147274252 04505436634 05322750326 03418143011 07863308767 08680622433 06776015131 02168735402 02168735444 02168735457 02168735460 00285158171 01072442782 05436604535 03553027262 04340311866 08707863368 06824286022 07611570613 03625814703 03625814720 03625814748 03625814777 04712207414 05808521125 06083773853 07170166522 08266480261 00354645686 01441038323 02537352033 04856172304 04856172321 04856172333 04856172350 05643465044 03730788655 07227041454 08014334164 06101657756 01588210587 02375503272 00462826818 05781346205 05781346222 05781346263 05781346280 03877630874 04664053585 08152518055 06248802646 07035225315 02420477188 00516761737 01303184481 06317428506 06317428510 06317428555 06317428584 07404712217 08521105828 00678387343 01765671066 02882064616 03046556476 04133840132 05250233711 07542683107 07542683111 07542683136 07542683140 08338076747 06455360458 01810855244 02606248842 00723532565 04271724077 05067117627 03184401383 08473251608 08473251612 08473251666 08473251670 06560544377 07386837088 02744120745 00831413424 01657706151 05115082878 03202375573 04028668238''',
11:'''0287a66a78270 03aa301646171 0412757214072 05350a2992a73 0658448560974 0770893139875 0893139807776 0906584485677 0a2992a053578 0041275721479 01646103aa37a 0315499451380 043883402a281 055018a7a8182 0673525376083 0796970a44a84 0809216612985 0921661290886 0a44a07969787 0067352537688 018a7a8105589 02a204388348a 07682aa286790 0880645954691 09a3a90522592 0a163361a0493 0039781879394 0151027447295 0274472015196 0397818793097 040a163361a98 0522509a3a999 064595460889a 09341551439a0 0a575a08118a1 007a94649a7a2 01922910686a3 02056377365a4 0328a823044a5 0440328a823a6 05637736502a7 06860192291a8 07a94649a70a9 081180a575aaa 0149533594105 0261989162015 0384224830a25 04a767a409945 051aa15087855 0632360755735 0755706323605 0878051aa1515 09904a767a435 0a03842248365 0026198916225 0453911935406 0576267503346 0699602181236 0701a5885a116 08243a3428036 09477490a6a56 0a6a094774926 008243a342806 01a5885a10726 0218120699666 0330576267516 0591344319507 0591344319517 0591344319527 0591344319537 060479aa97447 0727035665357 084a480233267 0962826901147 0a8517158a047 00a8517158a47 0110962826947 02332084a4847 0356653072747 0479aa9740647 062a8778a2608 0742112470518 0865568049448 0988903717328 0aa0259395208 00136a4a63128 0136a4a631058 025939520aa38 0371730988918 0494086556838 0507421124768 08a672276a809 0919078338709 0a31413a06619 0054869684519 0177104252429 029a55a920339 03029a55a9249 0425240177159 0548696845069 0660a31413a29 0783387091939 0a72688627a0a 0095a232a593a 010837997383a 022071454172a 034306a11a62a 046640589851a 058985046644a 06a11a603431a 071454170225a 083799738010a 095a232a5906a 0000000000042 0000000000050 0000000000061 0000000000004 0000000000023 0123456789a41 0123456789a50 0123456789a63 0123456789a14 0123456789a22 02468a1357940 02468a1357951 02468a1357963 02468a1357902 02468a1357934 0369147a25842 0369147a25853 0369147a25864 0369147a25802 0369147a25813 0369147a25820 0369147a25831 04815926a3743 04815926a3750 04815926a3764 04815926a3712 04815926a3721 05a4938271644 05a4938271651 05a4938271663 05a4938271600 05a4938271632 061728394a540 061728394a551 061728394a562 061728394a514 061728394a533 073a629518443 073a629518451 073a629518462 073a629518410 073a629518424 0852a74196344 0852a74196352 0852a74196361 0852a74196303 0852a74196320 097531a864244 097531a864252 097531a864260 097531a864211 097531a864233 0a98765432143 0a98765432154 0a98765432162 0a98765432101 0a98765432130''',
13:'''03c19a44a91c380 041402ab55ba281 053747350188182 065a8c9c8a56083 0770c4263624c84 08933980b2c2b85 09b671176b90a86 0a09b671176b987 0b2c2b089339888 0c4263624c07789 0065a8c9c8a568a 01881053747358b 02ab55ba204148c 057628bb8267590 069960453b35491 07bca5acb703392 08021a3663a1293 092552901c7c194 0a489727984a095 0b6b0c814418c96 0c814418c0b6b97 00a489727984a98 01c7c1092552999 021a3663a12089a 03307bca5acb79b 0453b354069969c 06b25788752b6a0 07059c1221c95a1 08280479aa974a2 094b490356653a3 0a61816a02332a4 0b84c6c48b011a5 0ca73b5b37ac0a6 00ca73b5b37aca7 0110b84c6c48ba8 023320a61816aa9 0356653094b49aa 0479aa9740828ab 059c1221c9507ac 072b865568b27b0 0841cbbc14806b1 09643346905b5b2 0a8778a049294b3 0baab037c5c73b4 0cc0259171952b5 00136a282a631b6 0136a282a6310b7 02591719520ccb8 037c5c730baabb9 0492940a8778aba 05b5096433469bb 060841cbbc148bc 09a314cc413a9c0 0ac65956ca088c1 0b1991b076a67c2 0c3c064722746c3 00524ba1ab425c4 0175833857104c5 0298c89203bb3c6 03bb30298c892c7 0401758338571c8 0524ba1ab4250c9 0647227460c3cca 076a670b1991bcb 0880ac65956cacc 01493caac394126 026c74347c62016 0382b99b2830c36 04a52125a40bb06 05c8668c50a9a46 061bab160977926 073113708545816 085458073113746 09779061bab1656 0a9a05c8668c566 0bb04a52125a406 0c0382b99b28336 0026c74347c6276 02856b77b658217 03a8a3016226137 04cb18681bc4007 051150c29792c57 063495594360b27 07570ab3cc3ba27 087a424a7809907 099087a424a7837 0ab3cc3ba075747 0b0634955943667 0c29792c0511547 004cb18681bc477 016226103a8a317 043ac9119ca3408 055031784871318 06737602c44c258 0796bb69701a168 08b923c329b8038 090c685aa586c28 0a22a0b45154b78 0b45154b0a22a38 0c685aa586c0918 008b923c329b848 01a10796bb69748 02c44c206737608 031784871305528 0867b5225b76819 098a2a890744749 0aa062138312629 0bc3a77a3cb0519 0c161c04b88b459 0039546b6459329 015c99c51027239 0272015c99c5149 039546b64593009 04b88b40c161c09 050bc3a77a3cb69 06213831260aa39 07447098a2a8979 0a1c439934c1a0a 0b328823b09c95a 0c55c08a696a86a 00783514153874a 019b7a7b910661a 02b1b2054aa452a 0304276cc67244a 04276cc6724030a 054aa4502b1b23a 066019b7a7b911a 07835141538702a 08a696a80c55c7a 09c90b328823b3a 0b5872662785b3b 0c7bb7c0a353a2b 00912c575c2193b 01b464b108cc85b 0207a948849a74b 032a11a2306862b 04405639b93650b 05639b93650441b 0686032a11a236b 07a948849a7020b 08cc801b464b17b 0912c575c21901b 0a353a0c7bb7c4b 0c94a1331a49c5c 00b7169a9617b6c 010a5b2442b5a7c 0220938bcb8395c 03430815775185c 0466407c232c70c 0466407c232c71c 0466407c232c72c 0466407c232c73c 0466407c232c74c 05898506acca65c 06acca60589855c 07c232c7046645c 08157751803435c 0938bcb8390225c 0a5b2442b5a015c 0b7169a9617b05c 000000000000055 000000000000064 000000000000073 000000000000002 000000000000010 000000000000041 0123456789abc53 0123456789abc65 0123456789abc74 0123456789abc02 0123456789abc10 0123456789abc11 02468ac13579b50 02468ac13579b64 02468ac13579b75 02468ac13579b11 02468ac13579b32 02468ac13579b43 0369c258b147a52 0369c258b147a60 0369c258b147a75 0369c258b147a13 0369c258b147a21 0369c258b147a34 048c37b26a15954 048c37b26a15960 048c37b26a15971 048c37b26a15972 048c37b26a15905 048c37b26a15943 05a27c4916b3853 05a27c4916b3861 05a27c4916b3872 05a27c4916b3800 05a27c4916b3815 05a27c4916b3824 06c5b4a39281750 06c5b4a39281763 06c5b4a39281775 06c5b4a39281701 06c5b4a39281722 06c5b4a39281744 0718293a4b5c654 0718293a4b5c661 0718293a4b5c672 0718293a4b5c620 0718293a4b5c633 0718293a4b5c645 083b6194c72a552 083b6194c72a565 083b6194c72a571 083b6194c72a574 083b6194c72a523 083b6194c72a530 0951a62b73c8453 0951a62b73c8461 0951a62b73c8470 0951a62b73c8404 0951a62b73c8422 0951a62b73c8435 0a741b852c96353 0a741b852c96364 0a741b852c96375 0a741b852c96311 0a741b852c96330 0a741b852c96342 0b97531ca864254 0b97531ca864262 0b97531ca864273 0b97531ca864225 0b97531ca864231 0b97531ca864240 0cba98765432151 0cba98765432165 0cba98765432170 0cba98765432103 0cba98765432112 0cba98765432114'''
}
BLOBS={5:'8568f9101a5e90482a693f5ddff98520218cf95a',7:'549e697437249a15ffc0be231483548d9fcd8a2c',9:'9f31a78a76c50152e257bbd48e1815f9633d2195',11:'21621fa545b61592ae89d7d2741485143b2db260',13:'52d1f76140d9e9da5db8bcc66a653f59592ae3ee'}
HASHES={5:'353aa38170ce9be6b38d69c9e1a2c966394be37c7404dc1a767e5dd656e307ae',7:'323a360956574bbf1c9f2dd3c7ae39f6b31a5469255a6fb51342b3f80469ec39',9:'2696f5393109fc651db273cc34403c33df991c519e88cea26e7255215a110ab6',11:'30c5db61f054af9747c17b7b5bd900e3a280fb05515a0def0aacd9448bbed4cc',13:'c51facaa443d428b0c9b50ea82c7ea23985e5e8adbd9506fc767ee760ee28240'}
```

### A2 – run.py

```python
from itertools import product, combinations
from fractions import Fraction
from hashlib import sha256, sha1
from math import comb
import numpy as np
import sys
from data import DATA, BLOBS, HASHES

def canonical(A):
    return ''.join(' '.join(map(str,row))+'\n' for row in A).encode()

def load(q):
    def add(x,y):
        if q==9: return (x%3+y%3)%3+3*((x//3+y//3)%3)
        return (x+y)%q
    A=[tuple(int(x,16) for x in z) for z in DATA[q].split()]
    if q!=7:
        A=[tuple(add(x,v) if i<(q+2 if q==5 else q) else x
                 for i,x in enumerate(z)) for z in A for v in range(q)]
    raw=canonical(A)
    assert sha256(raw).hexdigest()==HASHES[q]
    assert sha1(f'blob {len(raw)}\0'.encode()+raw).hexdigest()==BLOBS[q]
    return np.array(A,dtype=np.int64)

def fusion():
    def mul(a,b):
        z=0
        while b:
            if b&1: z^=a
            b>>=1; a<<=1
            if a&8: a^=0b1011
        return z
    def fuse(a): return max(0,a-1)
    A=[tuple(fuse(c^mul(b,x)^mul(a,mul(x,x))) for x in range(8))+(fuse(a),)
       for a,b,c in product(range(8),repeat=3)]
    assert A[0]==A[1]==(0,)*9
    del A[1]
    assert len(A)==511
    return np.array(A,dtype=np.int64)

def state(A,q,J):
    assert A.ndim==2 and A.shape[1]==q+2 and np.all((0<=A)&(A<q))
    n,k=A.shape
    S=np.zeros((n,k),dtype=bool)
    counts=[]
    for i,j,l in J:
        c=A[:,i]*q*q+A[:,j]*q+A[:,l]
        b=np.bincount(c,minlength=q**3)
        assert len(b)==q**3 and b.min()>=1 and int(b.sum())==n
        p=b[c]==1
        S[:,i]|=p; S[:,j]|=p; S[:,l]|=p
        counts.append(b)
    return S, np.array(counts,dtype=np.int64)

def pair_status(A,S,all_pairs):
    # PM1: for every row, bitset of rows with a private-coordinate conflict.
    n,k=A.shape
    full=(1<<n)-1
    p=[0]*k; vals=[{} for _ in range(k)]
    for i in range(n):
        bit=1<<i
        for j in np.flatnonzero(S[i]):
            v=int(A[i,j]); p[j]|=bit; vals[j][v]=vals[j].get(v,0)|bit
    total=0; first=None
    for i in range(n):
        bad=0
        for j in np.flatnonzero(S[i]):
            bad|=p[j]^vals[j][int(A[i,j])]
        good=full&~bad&~((1<<(i+1))-1)
        if good:
            if first is None:
                first=(i,(good&-good).bit_length()-1)
                if not all_pairs: return first,None
            total+=good.bit_count()
    return first,total

def direct(A,i,j,q,J,C):
    # Independent check of actual critical triples for a proposed merge.
    a,b=A[i],A[j]; force={}
    for t,cols in enumerate(J):
        x=tuple(int(a[c]) for c in cols); y=tuple(int(b[c]) for c in cols)
        for u in set((x,y)):
            z=u[0]*q*q+u[1]*q+u[2]
            if int(C[t,z])!=int(x==u)+int(y==u): continue
            for c,s in zip(cols,u):
                if c in force: assert force[c]==s
                force[c]=s
    return force

def metrics(A,q,J,C):
    n=len(A); d=n-q**3; T=len(J)
    m=C-1; M=int((m*m).sum()); mass=int(m[m>=2].sum())
    assert int(m.sum())==T*d
    assert d>0
    mu=Fraction(M,T*d); r=mu/d
    # q^(4/5)*r is exact, no rounding.
    print('N',n,'d',d,'T',T,'M',M,'mu',mu,'max_m',int(m.max()),
          'mass_ge2',mass,'mass_share',Fraction(mass,T*d),
          'ratio_4/5',str(r)+'*'+str(q)+'^(4/5)',
          'ratio_1',r*q,'sha256',sha256(canonical(A)).hexdigest(),flush=True)

def run(q,A,label):
    print('INSTANCE',label,'q',q,flush=True)
    J=list(combinations(range(q+2),3))
    S,C=state(A,q,J)
    first,total=pair_status(A,S,True)
    deletable=int(np.count_nonzero(~S.any(axis=1)))
    print('original deletable',deletable,'compatible_pairs',total,'pairs_checked',comb(len(A),2),'pairminimal',deletable==0 and total==0)
    metrics(A,q,J,C)
    deletes=merges=0
    while True:
        ix=np.flatnonzero(~S.any(axis=1))
        if len(ix):
            A=np.delete(A,int(ix[0]),axis=0); deletes+=1
        else:
            first,_=pair_status(A,S,False)
            if first is None: break
            i,j=first
            demands=direct(A,i,j,q,J,C)
            w=A[i].copy()
            for c,s in demands.items(): w[c]=s
            assert all(int(w[c])==s for c,s in demands.items())
            A[i]=w; A=np.delete(A,j,axis=0); merges+=1
        S,C=state(A,q,J)
    S,C=state(A,q,J)
    first,total=pair_status(A,S,True)
    assert S.any(axis=1).all() and first is None and total==0
    assert len(set(map(tuple,A)))==len(A)
    # Independent exhaustive pair check using direct private masks (NumPy).
    for i in range(len(A)-1):
        assert np.all(np.any((A[i+1:]!=A[i]) & S[i+1:] & S[i],axis=1))
    print('final deletes',deletes,'merges',merges,'deletable',0,'compatible_pairs',0,'pairs_checked',comb(len(A),2),'pairminimal',True)
    metrics(A,q,J,C)

if __name__=='__main__':
    for arg in sys.argv[1:] or ['5','7','9','11','13','fusion']:
        if arg=='fusion': run(7,fusion(),'fusion-GF8')
        else:
            q=int(arg); run(q,load(q),'table-'+str(q))
```

## Anhang B – Vollständige Rohausgabe

SHA-256 von `raw.txt` (UTF-8, LF, abschließender Zeilenumbruch): `31cd14dfb907e78d99659b0cc5d6dcce88f0053e31a74b8ac9c036a3cffb0367`.

```text
INSTANCE table-5 q 5
original deletable 0 compatible_pairs 0 pairs_checked 13530 pairminimal True
N 165 d 40 T 35 M 2400 mu 12/7 max_m 2 mass_ge2 1000 mass_share 5/7 ratio_4/5 3/70*5^(4/5) ratio_1 3/14 sha256 353aa38170ce9be6b38d69c9e1a2c966394be37c7404dc1a767e5dd656e307ae
final deletes 0 merges 0 deletable 0 compatible_pairs 0 pairs_checked 13530 pairminimal True
N 165 d 40 T 35 M 2400 mu 12/7 max_m 2 mass_ge2 1000 mass_share 5/7 ratio_4/5 3/70*5^(4/5) ratio_1 3/14 sha256 353aa38170ce9be6b38d69c9e1a2c966394be37c7404dc1a767e5dd656e307ae
INSTANCE table-7 q 7
original deletable 0 compatible_pairs 0 pairs_checked 110215 pairminimal True
N 470 d 127 T 84 M 13020 mu 155/127 max_m 3 mass_ge2 2247 mass_share 107/508 ratio_4/5 155/16129*7^(4/5) ratio_1 1085/16129 sha256 323a360956574bbf1c9f2dd3c7ae39f6b31a5469255a6fb51342b3f80469ec39
final deletes 0 merges 0 deletable 0 compatible_pairs 0 pairs_checked 110215 pairminimal True
N 470 d 127 T 84 M 13020 mu 155/127 max_m 3 mass_ge2 2247 mass_share 107/508 ratio_4/5 155/16129*7^(4/5) ratio_1 1085/16129 sha256 323a360956574bbf1c9f2dd3c7ae39f6b31a5469255a6fb51342b3f80469ec39
INSTANCE table-9 q 9
original deletable 0 compatible_pairs 0 pairs_checked 446040 pairminimal True
N 945 d 216 T 165 M 106920 mu 3 max_m 3 mass_ge2 35640 mass_share 1 ratio_4/5 1/72*9^(4/5) ratio_1 1/8 sha256 2696f5393109fc651db273cc34403c33df991c519e88cea26e7255215a110ab6
final deletes 0 merges 0 deletable 0 compatible_pairs 0 pairs_checked 446040 pairminimal True
N 945 d 216 T 165 M 106920 mu 3 max_m 3 mass_ge2 35640 mass_share 1 ratio_4/5 1/72*9^(4/5) ratio_1 1/8 sha256 2696f5393109fc651db273cc34403c33df991c519e88cea26e7255215a110ab6
INSTANCE table-11 q 11
original deletable 0 compatible_pairs 0 pairs_checked 1747515 pairminimal True
N 1870 d 539 T 286 M 488202 mu 1707/539 max_m 7 mass_ge2 114950 mass_share 475/637 ratio_4/5 1707/290521*11^(4/5) ratio_1 1707/26411 sha256 30c5db61f054af9747c17b7b5bd900e3a280fb05515a0def0aacd9448bbed4cc
final deletes 0 merges 0 deletable 0 compatible_pairs 0 pairs_checked 1747515 pairminimal True
N 1870 d 539 T 286 M 488202 mu 1707/539 max_m 7 mass_ge2 114950 mass_share 475/637 ratio_4/5 1707/290521*11^(4/5) ratio_1 1707/26411 sha256 30c5db61f054af9747c17b7b5bd900e3a280fb05515a0def0aacd9448bbed4cc
INSTANCE table-13 q 13
original deletable 0 compatible_pairs 0 pairs_checked 4784871 pairminimal True
N 3094 d 897 T 455 M 1551875 mu 23875/6279 max_m 9 mass_ge2 316953 mass_share 1161/1495 ratio_4/5 23875/5632263*13^(4/5) ratio_1 23875/433251 sha256 c51facaa443d428b0c9b50ea82c7ea23985e5e8adbd9506fc767ee760ee28240
final deletes 0 merges 0 deletable 0 compatible_pairs 0 pairs_checked 4784871 pairminimal True
N 3094 d 897 T 455 M 1551875 mu 23875/6279 max_m 9 mass_ge2 316953 mass_share 1161/1495 ratio_4/5 23875/5632263*13^(4/5) ratio_1 23875/433251 sha256 c51facaa443d428b0c9b50ea82c7ea23985e5e8adbd9506fc767ee760ee28240
INSTANCE fusion-GF8 q 7
original deletable 1 compatible_pairs 1002 pairs_checked 130305 pairminimal False
N 511 d 168 T 84 M 25704 mu 51/28 max_m 6 mass_ge2 5040 mass_share 5/14 ratio_4/5 17/1568*7^(4/5) ratio_1 17/224 sha256 fb54c2ae748c14e56296908a2ad9ca7410c0478dadc8ce90e954b33c300b4789
final deletes 1 merges 24 deletable 0 compatible_pairs 0 pairs_checked 117855 pairminimal True
N 486 d 143 T 84 M 17060 mu 4265/3003 max_m 4 mass_ge2 3316 mass_share 829/3003 ratio_4/5 4265/429429*7^(4/5) ratio_1 4265/61347 sha256 c936772c02685f89809973df18243a76d47052a4d04b3b078b869657683336d1
```
