# Stärke 5: Bögen der Form $B_P(d)$ in der Hall-Ebene der Ordnung 25

23.12.2026 · Opus (Claude Code) · Basis `14b2ecb` (main nach Merge #700; Auftrag ab #695)

Grundlage: [Gegenlese Opus, Teil 2, Punkt 2](STAERKE5_2SAT_GEGENLESE_OPUS.md#teil-2--was-sich-ergibt-vermutet-keine-ausgeführten-beweise), [Astra §4](STAERKE5_2SAT_ASTRA.md#4-was-die-drei-außenwortfamilien-im-code-erzwingen-c), [THEOREMS](../THEOREMS.md) Nr. 360, [Satz A′](R4_MDS_MOONSHOT_FABLE.md#34-satz-a-für-tge5-mit-netzen-der-defizienz-t-3).
Code: [`scripts/fernziel/staerke5_hall25/`](../../scripts/fernziel/staerke5_hall25/), [Ausgabe](../../scripts/fernziel/staerke5_hall25/output.txt), [Prüfsummen](../../scripts/fernziel/staerke5_hall25/SHA256SUMS).

## Ergebnis

**In der Hall-Ebene $H$ der Ordnung 25 und in ihrer dualen Ebene $H^*$ liegt kein nicht kollineares Tripel $\tau$ in drei Bögen der verlangten Form, in keiner Lage $(V,\{a,b\})$.** Jedes $\tau$ liegt in höchstens zwei solchen Bögen. Zwei Bögen durch dasselbe $\tau$ schneiden sich immer genau in $\{V\}\cup\tau$, und ihre Ergänzungspunkte liegen auf verschiedenen Zusatzgeraden, wie in $PG(2,q)$. In jeder Lage liegen mindestens 96 % der $\tau$ in keinem Bogen. In der Lage, die zur Translationslinie passt ($\Pi=H^*$, $V$ die Ferngerade von $H$), gibt es überhaupt keinen Bogen der Form.

Ein Code verlangt nach Nr. 360 drei Bögen für **jedes** $\tau$. Hall(25) und die duale Ebene scheiden damit als Ebene $\Pi(Z)$ eines Dreierschnitts in einem $OA(25^5;5,27,25)$ aus, und zwar für jede Wahl von $V$ und der Zusatzgeraden. Das ist der punktweise Ausschluss wie bei Satz A′, hier für eine nicht desarguessche Ebene.

Außerdem gibt es in $H$ und $H^*$ **keinen vollständigen 25-Bogen**. Jeder Bogen der Form hat genau einen Ergänzungspunkt auf $a$ oder $b$. Da jeder 25-Bogen für jeden seiner Punkte ein Bogen der Form ist, liegt jeder 25-Bogen beider Ebenen in einem Oval. Zeugen vom Typ ⊥ (vollständiger $q$-Bogen) kommen in Hall(25) also gar nicht vor.

**Der Grund ist aber kein neuer.** Jedes Oval von $H$ ist ein Kegelschnitt von $PG(2,25)$, und jedes Oval von $H^*$ besteht aus den Tangenten eines Kegelschnitts von $PG(2,25)$. Für die Ovale verhält sich Hall(25) also wie die desarguessche Ebene, aus der sie abgeleitet ist, und „höchstens zwei Bögen je $\tau$“ ist die Kegelschnitt-Eindeutigkeit. Als Hinweis, dass Typ ⊥ auch in Ebenen mit wirklich nicht klassischen Ovalen ausfällt, taugt Hall(25) deshalb nur schwach (§6).

| Aussage | Belegart | Bereich |
|---|---|---|
| $H$ ist eine projektive Ebene der Ordnung 25, nicht desarguessch; $H^*$ ebenso | Rechnung: Axiome vollständig geprüft, Desargues-Zeuge ausgegeben | $H$, $H^*$ |
| Die 9 Erzeuger von $G=T\rtimes G_0$ sind Kollineationen von $H$; unter $G$ gibt es 12 Bahnen von Lagen $(V,\{a,b\})$ in $H$ und 12 in $H^*$ | Rechnung (Bahnlängen summieren sich zu $651\cdot\binom{26}{2}=211\,575$) | $H$, $H^*$ |
| Vollständige Liste aller Bögen der Form in allen 24 Lagenbahnen; Bogenzahl je Lage 0 bis 600 | Rechnung, vollständige Aufzählung (Startpaare über Bahnen einer Untergruppe, Ausrollen mit Kontrollsumme) | $H$, $H^*$, alle Lagen |
| Jedes $\tau$ in höchstens 2 Bögen, nie 3; zwei Bögen durch $\tau$ schneiden sich genau in $\{V\}\cup\tau$ und werden auf verschiedenen Zusatzgeraden ergänzt | Rechnung, alle $30\,360\,000$ $\tau$ je Lage | $H$, $H^*$, alle Lagen |
| Lage zur Translationslinie ($H^*$, $V=\ell_\infty$): kein Bogen der Form, für alle 8 Paarbahnen | Rechnung, vollständig | $H^*$ |
| Jeder Bogen der Form ist zu einem Oval ergänzbar; also kein vollständiger 25-Bogen in $H$, $H^*$ | Rechnung, vollständig (Ergänzungspunkt gegen alle 651 Punkte getestet) | $H$, $H^*$ |
| Zahl der Ovale: je 75 000 in $H$ und in $H^*$ | Rechnung, abgeleitet aus den Bogenzahlen und Bahnlängen | $H$, $H^*$ |
| Jedes Oval von $H$ ist ein nicht ausgearteter Kegelschnitt von $PG(2,25)$; jedes Oval von $H^*$ ist die Tangentenmenge eines solchen | Rechnung für alle Ovale der Lagenvertreter; auf alle Ovale übertragen, weil $G$ in $A\Gamma L(2,25)$ liegt (Argument) | $H$, $H^*$ |
| Hall(25) und $H^*$ sind nicht $\Pi(Z)$ eines Dreierschnitts eines $OA(25^5;5,27,25)$ | Folgerung aus der Rechnung und Nr. 360 §4 (B) | $q=25$ |
| Positivkontrollen: $PG(2,5)$, $PG(2,7)$ alle Lagen und alle $\tau$; $PG(2,25)$ Translationslage alle $\tau$, homogene $PG(2,25)$ Stichprobe: je $\tau$ genau zwei Bögen | Rechnung | $q=5,7,25$ |

Keine Aussage über Neuheit. Kein Tabellenwert, kein CAN-Wert. Die Ebenen der Ordnung 25 sind nicht klassifiziert; der Ausschluss gilt nur für $H$ und $H^*$.

## 1. Fragestellung

Sei $C$ ein $OA(q^5;5,q+2,q)$ vom Index 1, $X,Y,W$ drei Fixpunkte, $Z=Z(X,Y,W)$ der Dreierschnitt. $Z$ ist ein Netz der Defizienz 2. Bruck ergänzt es zu einer affinen Ebene $A$ der Ordnung $q$. Die Ebene $\Pi=\Pi(Z)$ ist die duale Ebene des projektiven Abschlusses von $A$. Der Punkt $V$ ist die Ferngerade von $A$, die $q+1$ Geraden durch $V$ sind die Parallelklassen von $A$: $q-1$ sichtbare Erzeuger und die beiden Zusatzgeraden $a,b$.

Ein **Bogen der Form** ist ein $q$-Bogen, der $V$ und genau einen Punkt auf jedem sichtbaren Erzeuger enthält. Seine Tangenten in $V$ sind dann genau $a$ und $b$. Die Bögen $B_W(d)$ der drei Außenwortfamilien haben diese Form (Gegenlese §1). Nach Nr. 360 §4 liegt jedes nicht kollineare Tripel $\tau$ sichtbarer Punkte auf drei verschiedenen Erzeugern in drei solchen Bögen, die sich paarweise genau in $\{V\}\cup\tau$ schneiden. In $PG(2,q)$ gibt es je $\tau$ nur zwei.

**Folgerung für den Ausschluss.** Eine Lage $(\Pi,V,\{a,b\})$ scheidet als $\Pi(Z)$ aus, sobald **ein** $\tau$ weniger als drei paarweise genau in $\{V\}\cup\tau$ schneidende Bögen hat. Die Frage „in welchem Anteil der $\tau$“ ist daher für den Ausschluss nicht nötig. Sie wird hier trotzdem vollständig beantwortet.

**Welche Lagen.** $A$ kann jede affine Ebene der Ordnung 25 sein, die aus $H$ oder $H^*$ durch Streichen einer Geraden entsteht. Für $\Pi$ kommen also $H^*$ (wenn der Abschluss von $A$ die Hall-Ebene ist) und $H$ (wenn er die duale Hall-Ebene ist) in Frage, $V$ beliebig. Die Lage „passend zur Translationslinie“ ist $A=$ affine Hall-Ebene, also $\Pi=H^*$ und $V=\ell_\infty$. Gerechnet sind alle Lagen beider Ebenen.

## 2. Aufbau der Ebenen

$\mathbb F_{25}=\mathbb F_5[w]/(w^2+w+2)$, Körperaxiome vollständig geprüft. Die Vektoren sind $(x,y)\in\mathbb F_{25}^2=\mathbb F_5^4$.

- **Desarguessche Faserung:** $L_m=\{(x,mx)\}$ für $m\in\mathbb F_{25}$ und $L_\infty=\{(0,y)\}$.
- **Hall-Faserung:** Der Regulus $\{L_m: m\in\mathbb F_5\}\cup\{L_\infty\}$ wird durch den Gegenregulus $M_t=\{(\alpha t,\beta t):\alpha,\beta\in\mathbb F_5\}$, $t\in\mathbb F_{25}^*/\mathbb F_5^*$, ersetzt. Geprüft: 26 Untergruppen der Ordnung 25, paarweise nur $0$ gemeinsam, zusammen alle 625 Vektoren.

Die Translationsebene hat als Punkte die 625 Vektoren und 26 Fernpunkte (einer je Faser), als Geraden die Nebenklassen der Fasern mit ihrem Fernpunkt und die Ferngerade. Nummerierung: $(x,y)\mapsto x+25y$, Fernpunkte $625+i$; die Fasern $0$–$5$ sind die Ableitungsmenge $D$ (bei Hall die $M_t$), $6$–$25$ die übrigen Richtungen $S$. Geraden $0$–$149$ haben Richtung in $D$, $150$–$649$ in $S$, $650$ ist die Ferngerade.

**Prüfungen** (Ausgabe §2):

- Axiome für $H$, $H^*$, die desarguessche Translationsebene $D_{25}$, ihre duale Ebene und die homogen gebaute $PG(2,25)$: 651 Punkte und Geraden, jede Gerade 26 Punkte, jedes Punktpaar auf genau einer Geraden, je zwei Geraden in genau einem Punkt.
- Desargues: 3000 zufällige perspektive Dreieckspaare. $PG(2,25)$, $D_{25}$, $D_{25}^*$: 0 Verletzungen. $H$: 2559 Verletzungen, $H^*$: 2603. Der erste Zeuge ist ausgegeben.
- Kollineationen: drei Matrizen aus $GL(2,5)$ koordinatenweise, der Skalar $w$, der Frobenius $x\mapsto x^5$ und vier Translationen. Für jede wird geprüft, dass sie jede Gerade auf eine Gerade abbildet. $G$ bezeichnet die erzeugte Gruppe. Punktbahnen in $H$: affine Punkte (625), Fernpunkte in $D$ (6), Fernpunkte in $S$ (20). Geradenbahnen: Richtung in $D$ (150), in $S$ (500), Ferngerade (1).
- Lagenbahnen: Der Stabilisator von $V$ in $G$ wird exakt bestimmt (Schreier-Erzeuger), dann seine Bahnen auf den Paaren von Geraden durch $V$. In $H$ und in $H^*$ je 12 Bahnen, die Bahnlängen summieren sich zu $651\cdot325$. $G$ ist eine Untergruppe der vollen Kollineationsgruppe. Ihre Bahnen sind höchstens feiner als die wahren (zum Beispiel zerfallen die 15 Paare aus $D$ hier in Bahnen 6, 6, 3). Das kostet nur Rechenzeit, die Abdeckung aller Lagen bleibt vollständig.

## 3. Verfahren

**Aufzählung ([`arcs.c`](../../scripts/fernziel/staerke5_hall25/arcs.c)).** Je Erzeuger eine Bitmaske der noch zulässigen Punkte. Wird ein Punkt $p$ gewählt, streicht jede Gerade $p c$ zu einem schon gewählten Punkt $c$ ihren Schnittpunkt auf jedem freien Erzeuger. Verzweigt wird am Erzeuger mit den wenigsten Kandidaten. Das ist genau die Bedingung „keine drei kollinear“. Geraden durch $V$ sind die Erzeuger selbst und tragen nur einen Bogenpunkt. Das Programm prüft beim Einlesen die Axiome der Ebene noch einmal selbst.

**Vollständigkeit über Bahnen ([`run.py`](../../scripts/fernziel/staerke5_hall25/run.py)).** Jeder Bogen hat genau einen Punkt auf zwei festen Erzeugern $g_1,g_2$. Sei $K_2$ eine Untergruppe von $G$, die $V$, $\{a,b\}$, $g_1$ und $g_2$ festhält (30 zufällige Schreier-Erzeuger, fester Startwert; jede Untergruppe genügt). Aufgezählt werden die Bögen durch je einen Vertreter jeder $K_2$-Bahn der Startpaare $(p_1,p_2)\in g_1\times g_2$. Danach werden sie mit $K_2$ zu ihren Bahnen ausgerollt. Kontrollsumme: Die Zahl der ausgerollten Bögen ist gleich $\sum_t |\text{Bahn}_t|\cdot(\text{Bögen durch Vertreter }t)$. Sie stimmt in allen Lagen. Zusammen sind es 369 Startpaare für die 24 Hall-Lagen.

**Zählung je $\tau$ ([`taustat.c`](../../scripts/fernziel/staerke5_hall25/taustat.c)).** Für jede Lage werden alle $\binom{24}{3}(25^3-25^2)=30\,360\,000$ nicht kollinearen $\tau$ gezählt. Für jedes $\tau$ mit mindestens zwei Bögen wird die größte Menge paarweise genau in $\tau$ schneidender Bögen bestimmt. Außerdem wird gezählt, ob zwei Bögen durch $\tau$ auf derselben Zusatzgeraden ergänzt werden.

**Ergänzungspunkt.** Für jeden aufgezählten Bogen werden alle 651 Punkte getestet. Ein Punkt ergänzt, wenn keine Sekante durch ihn geht. Geprüft wird, dass es höchstens einen gibt und dass er auf $a$ oder $b$ liegt.

## 4. Ergebnisse

Bezeichnungen: $V$ und $a,b$ als Nummern in der jeweiligen Ebene. In $H^*$ sind die Punkte die Geraden von $H$ und umgekehrt. „Bögen“ ist die Zahl aller Bögen der Form in der Lage. „$\tau$ mit 1 / 2“ ist die Zahl der $\tau$ mit genau einem bzw. zwei Bögen, von $30\,360\,000$.

**$\Pi=H$** (Abschluss von $A$ ist die duale Hall-Ebene):

| $V$ | $\{a,b\}$ | Typ | Bahnlänge $V$ / Paar | Bögen (Ergänzung auf $a$ / $b$) | $\tau$ mit 1 | $\tau$ mit 2 |
|---|---|---|---|---|---|---|
| 0 (affin) | {0,25} | $D,D$ | 625 / 6 | 0 | 0 | 0 |
| 0 | {0,75} | $D,D$ | 625 / 6 | 0 | 0 | 0 |
| 0 | {0,100} | $D,D$ | 625 / 3 | 0 | 0 | 0 |
| 0 | {0,150} | $D,S$ | 625 / 120 | 144 (144 / 0) | 291 456 | 0 |
| 0 | {150,175} | $S,S$ | 625 / 60 | 288 (144 / 144) | 576 432 | 3 240 |
| 0 | {150,200} | $S,S$ | 625 / 60 | 288 (144 / 144) | 575 424 | 3 744 |
| 0 | {150,325} | $S,S$ | 625 / 60 | 288 (144 / 144) | 575 424 | 3 744 |
| 0 | {150,625} | $S,S$ | 625 / 10 | 288 (144 / 144) | 572 544 | 5 184 |
| 625 (Fernpunkt in $D$) | {0,1} | zwei Parallelen | 6 / 300 | 0 | 0 | 0 |
| 625 | {0,650} | Parallele, Ferngerade | 6 / 25 | 0 | 0 | 0 |
| 631 (Fernpunkt in $S$) | {150,151} | zwei Parallelen | 20 / 300 | 600 (300 / 300) | 1 141 800 | 36 300 |
| 631 | {150,650} | Parallele, Ferngerade | 20 / 25 | 300 (0 / 300) | 607 200 | 0 |

**$\Pi=H^*$** (Abschluss von $A$ ist die Hall-Ebene; $V$ ist eine Gerade von $H$, $a,b$ sind Punkte von $H$ auf ihr):

| $V$ | $\{a,b\}$ | Typ | Bahnlänge $V$ / Paar | Bögen (Ergänzung auf $a$ / $b$) | $\tau$ mit 1 | $\tau$ mit 2 |
|---|---|---|---|---|---|---|
| 0 (Gerade, Richtung $D$) | {0,1} | zwei affine Punkte | 150 / 300 | 0 | 0 | 0 |
| 0 | {0,625} | affiner Punkt, Fernpunkt | 150 / 25 | 0 | 0 | 0 |
| 150 (Gerade, Richtung $S$) | {0,37} | zwei affine Punkte | 500 / 300 | 288 (144 / 144) | 573 348 | 4 782 |
| 150 | {0,631} | affiner Punkt, Fernpunkt | 500 / 25 | 444 (300 / 144) | 880 224 | 9 216 |
| 650 (Ferngerade, **Translationslage**) | {625,626}, {625,628}, {625,629} | $D,D$ | 1 / 6, 6, 3 | 0 | 0 | 0 |
| 650 | {625,631} | $D,S$ | 1 / 120 | 0 | 0 | 0 |
| 650 | {631,632}, {631,633}, {631,638}, {631,650} | $S,S$ | 1 / 60, 60, 60, 10 | 0 | 0 | 0 |

In allen 24 Lagen gilt: kein $\tau$ mit drei Bögen. Jedes Paar von Bögen durch dasselbe $\tau$ schneidet sich genau in $\{V\}\cup\tau$ (Paare mit größerem Schnitt: 0). Die beiden Bögen werden auf verschiedenen Zusatzgeraden ergänzt (Tripel mit zwei Ergänzungen auf derselben Zusatzgeraden: 0). Kein Bogen ist vollständig. Der größte Anteil von $\tau$ mit mindestens einem Bogen ist $1\,178\,100/30\,360\,000\approx3{,}9\,\%$ ($H$, $V=631$, zwei Parallelen), der größte Anteil mit zwei Bögen $36\,300/30\,360\,000\approx0{,}12\,\%$.

**Zahl der Ovale.** Jedes Oval $O$ gibt für jedes $V\in O$ und $R\in O\setminus\{V\}$ genau einen Bogen der Form, nämlich $O\setminus\{R\}$ in der Lage $(V,\{t_V,VR\})$. Umgekehrt hat jeder gefundene Bogen genau einen Ergänzungspunkt. Also ist $650\cdot\#\text{Ovale}=\sum_{\text{Lagen}}|\text{Bahn }V|\cdot|\text{Bahn Paar}|\cdot\#\text{Bögen}$. Für $H$ ergibt das $48\,750\,000/650=75\,000$, für $H^*$ ebenfalls $75\,000$. Zum Vergleich: $PG(2,25)$ hat $25^5-25^2=9\,765\,000$ Kegelschnitte, also $30\,000$ Bögen je Lage.

**Ovale sind Kegelschnitte.** Für jeden Bogen aller Lagenvertreter wird das Oval $O=\text{Bogen}\cup\{V,R\}$ in die Koordinaten von $PG(2,25)$ übertragen: affiner Punkt $(x,y)\mapsto(x:y:1)$, Fernpunkt der Faser $y=mx$ ($m\notin\mathbb F_5$) $\mapsto(1:m:0)$; in $H^*$ die affine Gerade $y=mx+c$ $\mapsto[m:-1:c]$. Ergebnis (Ausgabe §7): In $H$ sind alle 2196 so erhaltenen Ovale (eines je Bogen) nicht ausgeartete Kegelschnitte, in $H^*$ alle 732 Tangentenmengen solcher. Kein Oval von $H$ enthält einen Fernpunkt aus $D$, kein Oval von $H^*$ eine Gerade von $H$ mit Richtung in $D$ oder die Ferngerade. Die Kollineationen aus $G$ sind semilineare Abbildungen von $AG(2,25)$ und bilden Kegelschnitte auf Kegelschnitte ab. Da jedes Oval zu einem Oval eines Lagenvertreters $G$-äquivalent ist, gilt die Aussage für alle Ovale (Argument).

Daraus erklärt sich „höchstens zwei Bögen je $\tau$“: Ein Bogen mit Ergänzungspunkt auf $a$ liegt auf einem Kegelschnitt durch $V$ und $\tau$ mit Tangente $b$ in $V$. Fünf Bedingungen legen den Kegelschnitt fest. Also gibt es höchstens einen Bogen je Seite, wie in $PG(2,q)$.

## 5. Kontrollen

- **$PG(2,5)$, $PG(2,7)$, homogene Koordinaten, ohne Gruppe:** alle 465 bzw. 1596 Lagen (alle $V$, alle Paare $a,b$), alle Startpaare. Je Lage $2(q-1)q^2$ Bögen (200 bzw. 588), je zur Hälfte auf $a$ und auf $b$ ergänzt. Jedes nicht kollineare $\tau$ liegt in genau zwei Bögen, beide ergänzbar, auf verschiedenen Zusatzgeraden, Schnitt genau $\{V\}\cup\tau$. Das sind $186\,000$ bzw. $9\,384\,480$ geprüfte $\tau$.
- **$PG(2,25)$:** Die desarguessche Translationsebene in derselben Lage wie die Translationslage von $H^*$ (gleiche Programme, gleiche Gruppe), zwei Paarbahnen: je $30\,000=2\cdot24\cdot625$ Bögen, jedes der $30\,360\,000$ $\tau$ in genau zwei. Die homogen gebaute $PG(2,25)$, drei zufällige Lagen mit je vier $\tau$: je genau zwei Bögen, einer auf $a$, einer auf $b$ ergänzt.
- **Hall-Ebene, Ovale aus Kegelschnitten:** Kegelschnitte von $AG(2,25)$, deren Fernpunkte nicht in $D$ liegen, sind teils Ovale von $H$ (3 unter den ersten 205 geprüften). Für jedes dieser Ovale, jedes $V\in O$ und jedes $R\ne V$ wird $O\setminus\{R\}$ mit der Gruppe auf den Lagenvertreter abgebildet. Alle 1950 Bögen stehen in der Aufzählung der zugehörigen Lage. Das zeigt, dass Aufzählung und Ausrollen Bögen in $H$ finden, wo es sie gibt.
- **Unabhängiger Gegenprüfer ([`check_arcs.py`](../../scripts/fernziel/staerke5_hall25/check_arcs.py)):** Eigene Dualisierung, Punktmasken der ganzen Ebene statt Schnitttabellen, eigene Ovalsuche. Für einzelne $\tau$ werden die Bogenmengen mit `arcs.c` verglichen: vier $\tau$ auf einem Oval von $H$ in vier verschiedenen Lagen (Ovalbogen jeweils gefunden), ein zufälliges $\tau$ in $H$, zwei zufällige $\tau$ in der Translationslage von $H^*$, ein $\tau$ in $PG(2,25)$ mit zwei Bögen. Alle Mengen stimmen überein.

**Was die Rechnung nicht prüft.** Nur $H$ und $H^*$, keine weiteren Ebenen der Ordnung 25 (andere Translationsebenen, Ebenen ohne Translationsstruktur). Die Zuordnung „Code → Lage“ steht auf Nr. 360 §4 (Belegart B) und Bruck; sie ist hier nicht nachgerechnet. Die Bahnen sind die einer Untergruppe; ob sie mit den Bahnen der vollen Kollineationsgruppe übereinstimmen, ist für die Abdeckung unerheblich und nicht geprüft.

## 6. Einordnung

**Frage 3 des Auftrags.** Es gibt kein $\tau$ mit drei Bögen, weder mit paarweise genauem Schnitt noch überhaupt. Das gilt für alle $\tau$ in allen Lagen, durch vollständige Aufzählung und nicht nur über Bahnvertreter von $\tau$. Hall(25) und die duale Ebene sind damit als $\Pi(Z)$ eines Dreierschnitts eines $OA(25^5;5,27,25)$ ausgeschlossen. Schon die Bogenzahl schließt sie aus: Ein Code verlangt je Lage $3q^2(q-1)=45\,000$ verschiedene Bögen der Form ([Satz A′](R4_MDS_MOONSHOT_FABLE.md#34-satz-a-für-tge5-mit-netzen-der-defizienz-t-3), Zählung), hier gibt es höchstens 600. Auch $PG(2,25)$ hat mit $30\,000$ zu wenige.

**Typ ⊥.** In Hall(25) gibt es keinen vollständigen 25-Bogen, Zeugen vom Typ ⊥ entstehen dort also gar nicht. Zwei Bögen durch $\{V\}\cup\tau$ werden nie auf derselben Zusatzgeraden ergänzt; zwei Ovale mit vier gemeinsamen Punkten und gemeinsamer Tangente in $V$ kommen in dieser Form nicht vor. Hall(25) hat sogar weniger Bögen als $PG(2,25)$: höchstens 600 statt $30\,000$ je Lage.

**Warum das nur ein schwacher Hinweis ist.** Die Starrheit stammt hier aus $PG(2,25)$. Jedes Oval von $H$ und $H^*$ ist ein Kegelschnitt bzw. ein dualer Kegelschnitt der desarguesschen Ebene, aus der $H$ abgeleitet ist. Die Ableitung zerstört Ovale (von $9\,765\,000$ Kegelschnitten bleiben $75\,000$ Ovale), erzeugt aber keine neuen. Die Vermutung aus der Gegenlese (Teil 2, Punkt 2), außerhalb von $PG(2,q)$ fehle die Starrheit, ist damit für Hall(25) widerlegt. Für Ebenen mit nicht klassischen Ovalen sagt die Rechnung nichts.

Nach der Lesart des Auftrags bleibt es ein **Hinweis**, dass Typ ⊥ auch außerhalb von $PG(2,q)$ ausfällt, kein Beweis. Die Ebenen der Ordnung 25 sind nicht klassifiziert. Für $q=9$ nennt die [Literaturwache](GDR_LITERATURWACHE_ERGAENZBARKEIT_E.pdf) vollständige 9-Bögen in nicht desarguesschen Ebenen (hier nicht nachgeprüft). Für die Code-Frage bei $q=25$ bleiben alle übrigen affinen Ebenen der Ordnung 25 offen. Der Weg über diese Zählung ist für $q=25$ also **nicht** zu. Er schließt jede Ebene aus, deren Bögen man aufzählen kann.

**Nächste Schritte (Vorschläge, nicht gerechnet).**
1. Dieselbe Rechnung für die übrigen bekannten Translationsebenen der Ordnung 25 und ihre dualen Ebenen, vor allem für solche, die nicht durch Ableitung aus $PG(2,25)$ entstehen. Die Programme sind ebenenunabhängig. Für Translationsebenen ist die Lage $V=\ell_\infty$ in der dualen Ebene mit einem Startpaar erledigt (etwa 10 s).
2. Hall(9) und die übrigen Ebenen der Ordnung 9 als Gegenprobe zu den vollständigen 9-Bögen der Literaturwache. Das ist zugleich Auftrag 2 aus Satz A′ für $(5,11,9)$.
3. Für alle Hall-Ebenen ungerader Ordnung $q=r^2$ beweisen, dass jeder $q$-Bogen in einem Kegelschnitt der Ausgangsebene liegt (Gegenstück zu Segre). Dann folgt der Ausschluss dieser Ebenen und ihrer dualen Ebenen als $\Pi(Z)$ ohne Rechnung, wie bei Satz A′. Einstieg: Barwick–Hui–Jackson zu geerbten Kegelschnitten in Hall- und André-Ebenen ungerader Ordnung ([Nachtrag 220](R3_TQ_ABNAHME_2_CLAUDE.md), GDR-Screening, nicht nachgeprüft). Ob dort schon steht, dass jedes Oval geerbt ist, habe ich nicht geprüft.

## 7. Reproduktion

```sh
cd scripts/fernziel/staerke5_hall25
sha256sum -c SHA256SUMS
./run_all.sh | diff -u output.txt -
```

`run_all.sh` übersetzt `arcs.c` und `taustat.c` in ein temporäres Verzeichnis, ruft `run.py` und `check_arcs.py` auf und schreibt nur die Ausgabe. Nur C- und Python-Standardbibliothek, deterministisch (feste Startwerte), vier Prozesse (`JOBS=4`).

Lauf `STAERKE5-HALL25-OPUS`, 23.12.2026. Zielzelle $CA(q^5;5,q+2,q)$, hier $q=25$; Modellrechnung zu Nr. 360 §4, kein Suchlauf. Python 3.13.18, gcc 13.3.0, Intel Xeon 2,30 GHz, 4 Threads. Keine Einzelrechnung über 1 h (Teilaufträge zu höchstens 4 Startpaaren; gemessen: erster Teilauftrag der größten Lage 54 s). Erstlauf 1807 s, Reproduktion 1378 s (bytegleich), zusammen 3185 s (53 min). Suchknoten in §4: $3{,}84\cdot10^{10}$ (24 Hall-Lagen), $3{,}86\cdot10^{10}$ mit den zwei Kontrolllagen, etwa $7{,}7\cdot10^6$ Knoten/s je Thread (gemessen am selben Teilauftrag). Kein Bestwert. Belegart: vollständige Aufzählung mit Positivkontrollen und unabhängigem Gegenprüfer. Laut Auftrag kein Eintrag in RUN_LOG, STATUS, THEOREMS, FERNZIEL, ANSAETZE.

## HANDOVER

```text
branch: claude/cool-shannon-fo3fjf (von main 14b2ecb; Auftrag ab 91b5095/#695)
commit: siehe PR
target: CA(q^5;5,q+2,q), q=25: Hall(25) und dual als Pi(Z) (Nr. 360 §4); Modellrechnung, kein Suchlauf
ergebnis: in allen 24 Lagenbahnen (H, H*) jedes tau in <=2 Boegen, nie 3; 2 Boegen schneiden genau in {V}+tau,
  Ergaenzung auf verschiedenen Zusatzgeraden; Translationslage (H*, V=Ferngerade) 0 Boegen; jeder Bogen ergaenzbar
  (kein vollstaendiger 25-Bogen); alle Ovale = Kegelschnitte bzw. duale Kegelschnitte von PG(2,25)
live_record: keiner
run_log (letzte 3, unveraendert): PALOMAR-SATZ-K | LEAN-MDS-Q9-5B1 | GDR-METHODEN-A-B
gate_status: verifiers SHA 3/3, test_verifiers 23/23, git diff origin/main -- verifiers/ leer;
  run.py Fehler 0, check_arcs.py Fehler 0, Repro bytegleich; PG(2,5), PG(2,7), PG(2,25) je tau genau 2
files: 10 neu (docs/fernziel/STAERKE5_HALL25_OPUS.md, scripts/fernziel/staerke5_hall25/{arcs.c,taustat.c,planes.py,
  orbits.py,run.py,check_arcs.py,run_all.sh,output.txt,SHA256SUMS}) / 0 geaendert / geschuetzte Pfade leer
deviations: THEOREMS, RUN_LOG, STATUS, FERNZIEL, ANSAETZE laut Auftrag nicht geaendert (weicht von AGENTS.md §2 ab);
  Sitzungsbranch; Bahnen einer Untergruppe G (feiner als volle Gruppe, Abdeckung vollstaendig);
  PG(2,25) homogen nur Stichprobe (3 Lagen x 4 tau); Budget Erstlauf 1807 s, Repro 1378 s, gesamt 3185 s
unverified: Zuordnung Code -> Lage (Nr. 360 §4, Belegart B, nicht nachgerechnet); Uebertrag "Ovale = Kegelschnitte"
  von Lagenvertretern auf alle Ovale (Argument: G semilinear); Literaturangaben q=9, Barwick-Hui-Jackson (nicht geprueft)
repro: cd scripts/fernziel/staerke5_hall25 && sha256sum -c SHA256SUMS && ./run_all.sh | diff -u output.txt -
sha256 (output.txt): 8cc93a377a0d577ba0538afb177a8b49e49947961e589d677e561b1aa0370a4e
decision_question: Was zuerst?
  A: Ausschluss H, H* als Pi(Z) fuer q=25 eintragen (Nr. 360 §4 + Rechnung); keine Formel, kein CAN-Wert, kein Tabellenwert.
  B: Rechnung auf weitere Translationsebenen der Ordnung 25 und ihre dualen Ebenen; Vorhersage offen
     (bei Ableitung aus PG(2,25) wieder <=2); kein Tabellenwert.
  C: Beweis "jeder q-Bogen einer Hall-Ebene liegt in geerbtem Kegelschnitt" (Barwick-Hui-Jackson pruefen);
     bei Erfolg Ausschluss aller Hall-Ebenen ungerader Ordnung ohne Rechnung; kein Tabellenwert.
```
