# Stärke 5: Satz R1 für den Typ hh

Stand 26.12.2026 · Opus · Branch `claude/zen-archimedes-y8mwyu`

Grundlage: [Hall-Quotienten, Opus](STAERKE5_HALL_OPUS.md) (Satz R1, Lemma B1, Segres Tangentenlemma, `rank1.c`), [Gegenlese Helium](GEGENLESE_HALL_KOPPLUNG_HELIUM.md) (Teil 2 Punkt 2), [Drittquotient, Dot](STAERKE5_HALL_DRITTQUOTIENT_DOT.md) §1.1, Ball–Lavrauw [arXiv:1908.10772](https://arxiv.org/abs/1908.10772) Satz 39. Rechnungen: [`scripts/fernziel/staerke5_hall_hh/`](../../scripts/fernziel/staerke5_hall_hh/).

**Auftrag.** Satz R1 auf den Typ hh ausdehnen: Rang 1 über einer sichtbaren Baer-Klasse, verborgenes Paar aus zwei geerbten Klassen. Falls das nicht für alle $p$ geht: die stärkste Teilaussage und die genaue Hürde. Probe $p=5,7$ rechnerisch.

## Teil 1 · Ergebnis

(1) **Satz R1-hh ist bewiesen, für $p\ge7$ von Hand und für $p=5$ durch vollständige Rechnung.** Zusammen mit Satz R1 (dd, dh) gilt damit: Kein additiver $(p^2+2,p^{10},p^2-2)_{p^2}$-Code mit Hall-Quotient $A(Z_T)$ hat über einer sichtbaren Baer-Klasse eine Familie vom Rang 1, für jeden Typ des verborgenen Paares und jedes $p\ge5$.

(2) **Bewiesen ist eine geometrische Aussage, die stärker ist (Satz G).** Sei $p\ge7$, $q=p^2$, $b$ eine Baer-Teilgerade einer Geraden $\ell_0$ von $PG(2,q)$ und $K$ ein Bogen, bei dem kein Punkt von $b$ auf einer Sekante liegt. Dann gilt $\lvert K\rvert\le q-p-2$. Nach Lemma B1 ist das Rang-1-Problem mit $h$ verborgenen geerbten Klassen genau die Frage nach einem solchen Bogen mit $q-p+1-h$ Punkten. Satz G schließt also hh ($h=2$) aus und, weil Teilmengen solcher Bögen wieder solche Bögen sind, auch dh und dd.

(3) **Der Weg.** Die beiden fehlenden Tangenten je Bogenpunkt sind nicht „virtuell“, sondern echte Tangenten des Bogens $K$. Deshalb braucht man keine Hüllkurve der Klasse 4 für ein gedachtes System. Man nimmt Segres Hüllkurve der Klasse $2t$ für $K$ selbst, in der Fassung von Ball–Lavrauw (Satz 39). Die $p+1$ Büschel der Punkte von $b$ spalten sich je doppelt ab (Lemma A). Übrig bleibt eine Form $\varphi''$ vom Grad 4. Ihre Einschränkung auf das Büschel jedes Bogenpunkts ist das Quadrat des Produkts der zwei unbekannten Tangenten. Das ist genau die gesuchte Hüllkurve der Klasse 4, und sie existiert als Faktor der echten. Danach geht man die Zerlegungstypen von $\varphi''$ durch. Jeder Typ führt zu einem Widerspruch: über Segres Vorzeichen, einen Kegelschnitt (Zählung wie bei dh), eine Punktzählung auf einem Kegelschnitt, oder über eine Doppeltangenten- bzw. Weil-Schranke für die Quartik.

(4) **Die Hürde bei $p=5$.** Alle Schritte gelten auch bei $p=5$, bis auf den letzten Fall: $\varphi''$ ist eine absolut irreduzible Quartik. Dann bräuchte man mehr als 28 Doppeltangenten oder mehr rationale Punkte, als die Weil-Schranke erlaubt, und $k=19$ reicht dafür nicht. Für $p=5$ trägt deshalb die Rechnung. Zwei unabhängige Programme finden in allen vier hh-Bahnen keine Lösung: `rank1.c` aus Nachtrag 295, von Helium nachgerechnet, und `bfrei.c` hier.

(5) **Zu den Hinweisen aus der Gegenlese.** Das Richtungsdefizit (Helium) ist die richtige Lesart: Schickt man $\ell_0$ ins Unendliche, so bestimmt $K$ keine der $p+1$ Richtungen von $b$. Den Beweis trägt es aber nicht. Die mir bekannten Richtungssätze handeln von Mengen mit $q$ Punkten, hier fehlen $p+1$ Punkte. Was daraus elementar folgt, steht in §6. Dots Tangentenabschluss (§1.1 dort) passt zum Bild: Nach Dot entsprechen die zwei Zusatztangenten an $(m,f(m))$ den zwei verborgenen Komponenten des Nachbarquotienten $Z_{XYm}$. Der Beweis braucht ihn nicht, denn die Hüllkurve liefert die Zusatztangenten ohne Kenntnis ihrer Lage.

(6) **Nebenbefund (Rechnung).** Bei $p=5$ hat der größte Bogen mit $b$ ohne Sekante genau $13=(q+1)/2$ Punkte, über alle Steigungsmengen exakt gerechnet. Das erklärt die Rang-1-Schwelle aus Nachtrag 295: die ersten 11 Klassen lösbar, die ersten 12 nicht. Bei $p=7$ gibt es auf Kegelschnitten solche Bögen mit $25=(q+1)/2$ Punkten, und mehr auf Kegelschnitten nicht. Satz G ist also weit vom wahren Wert entfernt. Vermutung (nicht bewiesen): Das Maximum ist $(q+1)/2$.

## Statustabelle

| Aussage | Belegart | Geltungsbereich |
|---|---|---|
| **Lemma N (Normierung).** Rang-1-Problem mit $h$ verborgenen geerbten Klassen ⇔ Bogen mit $q-p+1-h$ Punkten, kein Punkt von $b$ auf einer Sekante; es genügt je eine Bahn der verborgenen Menge unter $P\Gamma L(2,p)$ | Handbeweis (C) auf Lemma B1 (Nachtrag 295, gegengelesen) | alle ungeraden $p$ |
| **Lemma A (Abspaltung).** Liegt ein Punkt $B\notin K$ auf keiner Sekante des Bogens $K$ und gilt $\lvert K\rvert>2t$, so teilt $\ell_B^2$ die Hüllkurvenform $\varphi$ aus Ball–Lavrauw Satz 39 | Handbeweis (C) auf Ball–Lavrauw Satz 39 (Literatur, Beweis dort); Probe an Kegelschnitten minus $s$ Punkten, $q=25,49$ | $q$ ungerade, $\lvert K\rvert\ge2t+2$ |
| **Lemma K0.** Unter den Voraussetzungen von Satz G ist $K\cap\ell_0=\emptyset$ | Handbeweis (C) | wie Satz G, auch $p=5$ |
| **Satz G.** Bogen in $PG(2,p^2)$ ohne Sekante durch eine Baer-Teilgerade hat höchstens $q-p-2$ Punkte | Handbeweis (C) auf Ball–Lavrauw 39, Weil-Schranke, 28 Doppeltangenten glatter Quartiken (Charakteristik $\ne2$) | $p\ge7$; für $p\ge11$ ohne den Doppeltangentensatz |
| **Satz R1-hh.** Kein Code mit Rang-1-Familie über einer sichtbaren Baer-Klasse bei verborgenem Paar vom Typ hh | aus Satz G und Lemma N (C) | $p\ge7$ |
| Satz R1-hh bei $p=5$: alle 4 hh-Bahnen ohne Lösung (19-Bogen), ebenso dh (20) und dd (21) | Rechnung vollständig, zwei unabhängige Programme (`rank1.c`, `bfrei.c`) | $p=5$ |
| **Korollar.** Satz R1 (dd, dh) folgt auf demselben Weg neu | Handbeweis (C) | $p\ge5$ |
| Größter Bogen ohne Sekante durch $b$ hat 13 $=(q+1)/2$ Punkte | Rechnung vollständig (`bfrei max`, $9{,}3\cdot10^8$ Knoten) | $p=5$ |
| Kegelschnitt-Teilmengen ohne Sekante durch $b$: höchstens $(q+1)/2$, in allen Lagen von $b$ | Rechnung vollständig (`kegel.py`) | $p=5,7$ |
| $p=7$: größter gefundener Bogen 20 (Zufallsgier), auf Kegelschnitten 25; hh direkt im Knotenlimit nicht entschieden | Heuristische Suche; Rechnung mit Knotenlimit | $p=7$ |
| Maximum ist $(q+1)/2$ | **Vermutung**, gestützt durch $p=5$ | — |
| Rang 2 (allgemeiner Fall), voller Hall-Ausschluss | **offen** | — |

Keine Aussage über einen Tabellenwert und kein Array. RUN_LOG, THEOREMS und STATUS sind laut Auftrag nicht geändert. In `docs/ANSAETZE.md` ist die Zeile STAERKE5-HALL fortgeschrieben (RULES §6). Satz G habe ich in der Literatur nicht gefunden. Die Neuheit ist nicht geprüft (§8).

## Teil 2 · Beweise

### 1. Bezeichnungen und Normierung

Wie in [STAERKE5_HALL_OPUS.md](STAERKE5_HALL_OPUS.md) §4: $q=p^2$, $p$ ungerade, duale affine Ebene mit Punkten $(m,c)$, $\ell_0=\{c=0\}$, $b=\{(m_0,0):m_0\in\mathbb F_p\}\cup\{H_\infty\}$ eine Baer-Teilgerade von $\ell_0$, $V_\infty$ der senkrechte Fernpunkt. Bei Rang 1 sei $K=\{(m,f(m)):m\in M\}\cup\{V_\infty\}$, $M$ die sichtbaren geerbten Steigungen. Lemma B1 (gegengelesen) sagt: (I) ⇔ $K$ ist ein Bogen, und (B) ⇔ kein Punkt von $b$ liegt auf einer Sekante von $K$.

**Sprechweise.** $b$ heißt *sekantenfrei* für $K$, wenn kein Punkt von $b$ auf einer Sekante von $K$ liegt. Für einen $k$-Bogen sei $t=q+2-k$ die Zahl der Tangenten je Punkt.

**Lemma N.** *Sei $h\in\{0,1,2\}$. Es gibt genau dann eine Rang-1-Lösung mit verborgener Menge $H\subset\mathbb F_q\setminus\mathbb F_p$, $\lvert H\rvert=h$, wenn es einen $(q-p+1-h)$-Bogen $K$ mit sekantenfreiem $b$ gibt, dessen Projektion aus einem seiner Punkte $\ell_0\setminus(b\cup H)$ ist. Jeder solche Bogen hat diese Form für ein geeignetes $H$. Es genügt, je eine Bahn von $H$ unter $P\Gamma L(2,p)$ (Stabilisator von $b$ auf $\ell_0$) zu prüfen.*

*Beweis.* „⇒“ ist Lemma B1. „⇐“: Der Stabilisator von $(\ell_0,b)$ in $P\Gamma L(3,q)$ enthält alle Translationen der affinen Ebene mit Ferngerade $\ell_0$ und wirkt daher transitiv auf den Punkten außerhalb von $\ell_0$. Ein Bogen mit sekantenfreiem $b$ hat höchstens einen Punkt auf $\ell_0$, denn $\ell_0$ selbst enthält $b$. Also darf man einen Punkt von $K$ nach $V_\infty$ legen. Die Gerade $V_\infty H_\infty$ enthält dann keinen weiteren Punkt von $K$ ($H_\infty\in b$). Jeder andere Punkt ist affin, also von der Form $(m,f(m))$. Dabei ist $m$ sein Bild bei der Projektion aus $V_\infty$ auf $\ell_0$, und die Senkrechten durch $V_\infty$ meiden $b$ genau für $m\notin\mathbb F_p$. Die Kollineationen, die $V_\infty$, $\ell_0$ und $b$ festlassen, induzieren auf $\ell_0$ den ganzen Stabilisator $P\Gamma L(2,p)$ von $b$ und vertauschen mit der Projektion aus $V_\infty$. $\square$

Für $h=0,1,2$ sind das die Typen dd, dh, hh mit $k=q-p+1,\ q-p,\ q-p-1$ und $t=p+1,\ p+2,\ p+3$. `orbits.py` zählt 1, 1, 4 Bahnen bei $p=5$ (wie `hall.py`, Nachtrag 295) und 1, 1, 6 Bahnen bei $p=7$.

### 2. Werkzeuge

**Segres Tangentenlemma** (bewiesen in STAERKE5_HALL_OPUS §4): Für ein Dreieck $P_1P_2P_3$ aus einem $k$-Bogen ist das Produkt der Werte $\lambda\mu\nu$ über alle $t$ Tangenten in den drei Ecken gleich $-1$. Gehen die drei Tangenten in $P_1,P_2,P_3$ durch einen gemeinsamen Punkt $W$, der auf keiner Seite liegt, so tragen sie zusammen $1$ bei.

**Satz BL (Ball–Lavrauw, [arXiv:1908.10772](https://arxiv.org/abs/1908.10772), Satz 39 für $k=3$, $q$ ungerade, $m=2$).** *Sei $K$ ein Bogen in $PG(2,q)$ mit $\lvert K\rvert=q+2-t$ und $\lvert K\rvert\ge2t+2$. Für $y\in K$ sei $f_y(X)$ das Produkt der $t$ Linearformen der Tangenten in $y$. Dann gibt es eine Form $\varphi(Z)$ vom Grad $2t$ in Geradenkoordinaten, mit Koeffizienten in $\mathbb F_q$, sodass $\varphi(X\times y)=c_y\,f_y(X)^2$ mit $c_y\ne0$ für alle $y\in K$.*

Dabei ist $X\times y$ der Koordinatenvektor der Geraden durch $X$ und $y$. Satz 39 schreibt $Z_j=\det_j(X_1,X_2)$; das ist $X\times y$ bis auf Vorzeichen der Koordinaten, also ein fester Koordinatenwechsel. Der Beweis dort stützt sich auf das skalierte koordinatenfreie Tangentenlemma (Lemma 29 dort). Satz BL ist Segres Satz über die Hüllkurve der Klasse $2t$ (Segre 1967) in einer Form, die die Einschränkung auf jedes Büschel genau angibt. Ich habe ihn nicht neu bewiesen. `huelle.py` prüft ihn und Lemma A an echten Bögen (§5).

**Lemma A (Abspaltung).** *Sei $K$ wie in Satz BL mit $\lvert K\rvert>2t$, und $B\notin K$ ein Punkt auf keiner Sekante von $K$. Sei $\ell_B(Z)=B\cdot Z$, d. h. $\ell_B=0$ ist das Büschel $B^*$. Dann teilt $\ell_B^2$ die Form $\varphi$.*

*Beweis.* Für $y\in K$ ist die Gerade $yB$ eine Tangente in $y$, also teilt ihre Linearform $\det(B,X,y)$ das Produkt $f_y(X)$. Die $k$ Geraden $yB$ sind verschieden, denn $B$ liegt auf keiner Sekante. In $\varphi(B\times y)=c_yf_y(B)^2=0$ verschwindet $\varphi$ also an $k>2t$ Punkten der Geraden $B^*$ der dualen Ebene. Damit verschwindet $\varphi$ auf ganz $B^*$, und es gilt $\varphi=\ell_B\psi$. Nun ist $\ell_B(X\times y)=\det(B,X,y)$. Also gilt $\psi(X\times y)\det(B,X,y)=c_yf_y(X)^2$, und $f_y^2$ enthält $\det(B,X,y)^2$. Daher ist $\psi(X\times y)$ durch $\det(B,X,y)$ teilbar und verschwindet bei $X=B$. So verschwindet $\psi$ an denselben $k$ Punkten von $B^*$, und weil $\deg\psi=2t-1<k$ ist, auf ganz $B^*$. $\square$

### 3. Satz G

**Satz G.** *Sei $p\ge7$, $q=p^2$, $b$ eine Baer-Teilgerade der Geraden $\ell_0$ in $PG(2,q)$ und $K$ ein Bogen mit sekantenfreiem $b$. Dann gilt $\lvert K\rvert\le q-p-2$.*

Weil Teilmengen eines solchen Bogens wieder solche Bögen sind, genügt es, $k=\lvert K\rvert=q-p-1$ auszuschließen. Dann ist $t=p+3$. Angenommen, $K$ existiert. Die Zahlenbedingungen unten prüft `schranken.py` für $p\le31$; für größere $p$ folgen sie aus den Formeln.

**Schritt 1 (Hüllkurve).** $k\ge2t+2$ heißt $p^2-3p-9\ge0$, gilt also ab $p=5$. Satz BL liefert $\varphi$ vom Grad $2t=2p+6$. Jeder Punkt $B\in b$ liegt nicht in $K$ (sonst wären die Geraden $By$ Sekanten durch $B$) und auf keiner Sekante. Wegen $k>2t$ gilt Lemma A für alle $p+1$ Punkte von $b$. Die Formen $\ell_B$ sind paarweise nicht proportional, also gilt
$$\varphi=\prod_{B\in b}\ell_B^2\cdot\varphi'',\qquad\deg\varphi''=2p+6-2(p+1)=4,\qquad\varphi''\in\mathbb F_q[Z].$$

**Lemma K0.** *$K\cap\ell_0=\emptyset$.* Sei $y_0\in K\cap\ell_0$. Dann ist $\ell_0$ eine Tangente in $y_0$, denn ein zweiter Punkt auf $\ell_0$ gäbe eine Sekante durch $b$. Für jedes $B\in b$ ist $\det(B,X,y_0)$ proportional zur Linearform $\lambda_0$ von $\ell_0$. Aus Schritt 1 folgt, dass $\lambda_0^{2(p+1)}$ das Produkt $c\,f_{y_0}^2$ teilt. Aber $f_{y_0}$ ist ein Produkt von $t$ paarweise verschiedenen Linearformen und enthält $\lambda_0$ nur einmal. Wegen $2(p+1)>2$ ist das ein Widerspruch. $\square$

**Schritt 2 (Restform).** Für $y\in K$ sind die $p+1$ Geraden $yB$, $B\in b$, verschiedene Tangenten (Lemma K0). Es bleiben genau zwei weitere Tangenten in $y$; sie heißen *Zusatztangenten*. $E_y(X)$ sei das Produkt ihrer Linearformen. Kürzt man in $\varphi(X\times y)=c_yf_y(X)^2$ den Faktor $\prod_B\det(B,X,y)^2$, so erhält man
$$\varphi''(X\times y)=c'_y\,E_y(X)^2,\qquad c'_y\ne0 .$$
In der dualen Ebene sei $\Gamma''=\{\varphi''=0\}$ und $X_y,Y_y$ die beiden Zusatztangenten als Punkte. Dann gilt:
- (E1) $\Gamma''$ schneidet die Gerade $y^*$ genau in $X_y$ und $Y_y$, jeweils mit Schnittvielfachheit 2, und $y^*$ ist keine Komponente von $\Gamma''$.
- (E2) Die $2k$ Punkte $X_y,Y_y$ ($y\in K$) sind paarweise verschieden und $\mathbb F_q$-rational, denn eine Tangente in $y$ enthält keinen weiteren Punkt von $K$. Ihre Menge heißt $\mathcal E$.

**Schritt 3 (Zerlegungstypen von $\varphi''$ über $\overline{\mathbb F}_q$).** $\lambda_A$ bezeichnet die Linearform des Büschels eines Punktes $A$; es gilt $\lambda_A(X\times y)=\det(A,X,y)$, und Kegelschnitte sind nicht ausgeartet.

*(A0) $\lambda_A^4$, $\lambda_A^3\lambda_{A'}$, $\lambda_A^2\lambda_{A'}\lambda_{A''}$.* Aus (E1) und eindeutiger Zerlegung folgt: Bei $\lambda_A^4$ fielen die zwei Zusatztangenten zusammen. In den beiden anderen Fällen müsste $y$ auf der Geraden $AA'$ bzw. $A'A''$ liegen, und das gilt für höchstens zwei Punkte von $K$. Widerspruch.

*(A1) $\lambda_A^2\lambda_{A'}^2$, $A\ne A'$.* Die Zusatztangenten in $y$ sind $yA$ und $yA'$. $A$ ist rational, als Schnitt zweier verschiedener rationaler Geraden $yA,y'A$. $A\notin K$, und $A$ liegt auf keiner Sekante (sonst wäre $yA$ keine Tangente). Dasselbe gilt für $A'$. Nimm ein Dreieck aus $K$. Alle $t$ Tangenten in jeder Ecke gehen durch einen der $p+3$ Punkte von $b\cup\{A,A'\}$, und keiner davon liegt auf einer Seite. Das Produkt in Segres Lemma ist also $1$, es müsste aber $-1$ sein. Widerspruch, weil $q$ ungerade ist.

*(A2) $\lambda_A^2C$ mit einem Kegelschnitt $C$.* Nach (E1) ist die Einschränkung von $C$ auf $y^*$ ein Quadrat, also ist $y^*$ Tangente an $C$ (Charakteristik $\ne2$). Das heißt: $y$ liegt auf dem dualen Kegelschnitt $D=C^\vee$. Also gilt $K\subset D$, und $D$ ist über $\mathbb F_q$ definiert, da er durch mindestens 5 rationale Punkte in allgemeiner Lage geht. Wähle $B\in b\setminus D$; das geht, weil $\lvert b\cap D\rvert\le2<p+1$. Durch $B$ gehen mindestens $(q-1)/2$ Sekanten von $D$. Höchstens $q+1-k=p+2$ Punkte von $D$ fehlen in $K$, und jeder zerstört höchstens eine dieser Sekanten. Es bleiben mindestens $(q-1)/2-(p+2)=(p^2-2p-5)/2>0$ Sekanten von $K$ durch $B$. Das widerspricht der Sekantenfreiheit von $b$.

*(A3) $C^2$ mit einem Kegelschnitt $C$.* Nach (E1) ist $y^*\cap C=\{X_y,Y_y\}$. Also gilt $\mathcal E\subset C$, und $C$ hat höchstens $q+1$ rationale Punkte (höchstens 4, falls $C$ nicht über $\mathbb F_q$ definiert ist). Aber $\lvert\mathcal E\rvert=2k=2q-2p-2>q+1$, ein Widerspruch.

Damit sind alle Typen mit mehrfachem Faktor erledigt: Ein mehrfacher Faktor ist linear (Vielfachheit 2, 3, 4) oder ein Kegelschnitt.

*(B) $\varphi''$ quadratfrei.* Eine reduzierte Quartik hat höchstens 6 singuläre Punkte, und nach (E2) gehört jeder Punkt von $\mathcal E$ zu genau einem $y$. Außer für höchstens $\lvert\mathrm{Sing}\,\Gamma''\rvert$ Punkte $y$ sind $X_y,Y_y$ glatte Punkte von $\Gamma''$, in denen $y^*$ nach (E1) Tangente ist. Für solche $y$ ist $y^*$ also in zwei verschiedenen glatten Punkten tangential. Eine Gerade berührt eine Geradenkomponente nie (sie ist es nicht selbst), einen Kegelschnitt höchstens einmal, eine irreduzible Kubik höchstens einmal (zweimal gäbe Schnittzahl $\ge4>3$).
- *$\Gamma''$ zerfällt.* Zwei Berührpunkte gibt es nur bei zwei Kegelschnitt-Komponenten. Dann ist $y^*$ gemeinsame Tangente beider, und davon gibt es höchstens 4; zwei Kegelschnitte haben höchstens 4 gemeinsame Punkte. In den übrigen zerfallenden Fällen hat jedes $y$ einen singulären Berührpunkt. Also gilt $k\le8$, Widerspruch zu $k\ge19$.
- *$\Gamma''$ absolut irreduzibel, singulär.* Das Geschlecht der Normalisierung ist $g\le2$, und es gibt höchstens $3-g$ singuläre Punkte. Nach Weil gilt $\lvert\Gamma''(\mathbb F_q)\rvert\le q+1+2g\sqrt q+(3-g)\le q+4p+2$. Aber $\mathcal E\subset\Gamma''(\mathbb F_q)$ hat $2k=2q-2p-2$ Elemente, und $2q-2p-2>q+4p+2$ heißt $p^2-6p-4>0$, also $p\ge7$. Widerspruch.
- *$\Gamma''$ glatt.* Jedes $y^*$ ist eine Doppeltangente ($y^*\cdot\Gamma''=2X_y+2Y_y$), verschiedene $y$ geben verschiedene Geraden. Eine glatte ebene Quartik hat in Charakteristik $\ne2$ genau 28 Doppeltangenten (ungerade Thetacharakteristiken; Dolgachev, *Classical Algebraic Geometry*, Kap. 6). Also gilt $k\le28<41\le k$, Widerspruch. Für $p\ge11$ reicht auch Weil: $\lvert\Gamma''(\mathbb F_q)\rvert\le q+1+6p<2k$ heißt $p^2-8p-3>0$.

Alle Fälle führen zum Widerspruch. $\square$

**Satz R1-hh.** *Sei $p\ge7$ und $A(Z_T)$ ein Hall-Quotient eines additiven $(p^2+2,p^{10},p^2-2)_{p^2}$-Codes mit verborgenem Paar vom Typ hh. Dann hat die Familie $N_{XY}$ über keiner (sichtbaren) Baer-Klasse den Rang 1.* — Nach Lemma B1 wäre $K$ ein $(q-p-1)$-Bogen mit sekantenfreiem $b$, im Widerspruch zu Satz G. Für $p=5$ siehe §5. $\square$

**Korollar (dd, dh neu).** Für dd ($k=q-p+1$, $t=p+1$) gibt Schritt 1 $\varphi=c\prod\ell_B^2$. Alle Tangenten gehen durch $b$, und Segres Lemma gibt $1=-1$. Das ist Opus' Schluss. Für dh ($t=p+2$) hat $\varphi''$ den Grad 2 mit $\varphi''(X\times y)=c\,\alpha_y^2$. Möglich sind dann $\lambda_A^2$ (wie A1, Segre-Widerspruch), $\lambda_A\lambda_{A'}$ (wie A0) oder ein Kegelschnitt (wie A2, mit $p+1$ statt $p+2$ fehlenden Punkten). Die Zahlenbedingungen $k\ge2t+2$ und $k>2t$ gelten ab $p=5$. Lemma SK wird so umgangen; der Kegelschnitt kommt jetzt aus der Hüllkurve.

### 4. Wo $p$ eingeht

| Schritt | Bedingung | gilt ab |
|---|---|---|
| Satz BL | $k\ge2t+2$ | $p=5$ |
| Lemma A | $k>2t$ | $p=5$ |
| A2 | $(q-1)/2>p+2$ | $p=5$ |
| A3 | $2k>q+1$ | $p=5$ |
| B zerfallend | $k>8$ | $p=5$ |
| B singulär (Weil, $g\le2$) | $2k>q+4p+2$ | $p=7$ |
| B glatt (28 Doppeltangenten) | $k>28$ | $p=7$ |
| B glatt (nur Weil, $g=3$) | $2k>q+1+6p$ | $p=11$ |

Bei $p=5$ scheitert nur Fall B: $k=19$ liegt unter 28, und $2k=38$ liegt unter der Weil-Schranke (47 bzw. 56). Dieser Fall ist die genaue Hürde für einen Handbeweis bei $p=5$. Dort entscheidet die Rechnung.

### 5. Rechnungen

**5.1 Programme** (neu, nur Standardbibliothek bzw. `gcc`):
- `ff.py`: $\mathbb F_{p^2}$ über ein primitives Element (andere Darstellung als in `rank1.c`).
- `orbits.py`: Bahnen der verborgenen Mengen unter $P\Gamma L(2,p)$ und Eingaben für `bfrei`.
- `bfrei.c`: Bögen mit sekantenfreiem $b$ in der Normierung von Lemma N. Bitmengen-Bereiche, Paartafeln, Ausschluss des kollinearen Werts, Normierung durch Skalierung $c\mapsto ac$ (erster Wert $0$ oder $1$). Jede Lösung wird über alle Paare und Tripel nachgeprüft. Drei Modi: `exist` (alle Steigungen belegt), `max` (Steigungen dürfen fehlen, exaktes Maximum), `greedy` (Zufallsgier). Unabhängig von `rank1.c`: anderer Körper, andere Datenstrukturen, andere Normierung.
- `huelle.py`: löst die linearen Bedingungen „$\varphi|_{y^*}$ proportional zu $f_y^2$“ für $K$ = Kegelschnitt ohne $s$ Punkte, bestimmt die Dimension des Lösungsraums und vergleicht mit $Q(Z)\prod_{m\in S}(m\cdot Z)^2$.
- `kegel.py`: Fall A2 exakt, größte Teilmenge eines Kegelschnitts mit sekantenfreiem $b$, über alle Baer-Teilgeraden auf je einem Vertreter der drei Geradenbahnen.
- `schranken.py`: die Zahlenbedingungen aus §4 für $p\le31$.

**5.2 $p=5$ (Teil B).** `bfrei exist` hat in allen vier hh-Bahnen (19-Bogen) `sols=0` und ist vollständig, mit rund $3\cdot10^4$ Knoten je Bahn. Ebenso dh (20-Bogen) und dd (21-Bogen). Das bestätigt `rank1.c` (Nachtrag 295, Teil D) mit einem zweiten Programm. Positivkontrolle: Die ersten 10 bzw. 11 Steigungen sind lösbar, jede Lösung ist nachgeprüft; 12 und 13 sind unlösbar. Das ist dieselbe Schwelle wie bei `rank1.c`, obwohl die Reihenfolge wegen der anderen Körperdarstellung eine andere ist. Exaktes Maximum über alle Steigungsmengen: 13 Punkte (mit $V_\infty$), vollständig, $9{,}3\cdot10^8$ Knoten, rund 6 min.

**5.3 $p=7$ (Teil C, E).** Die direkte hh-Suche (40 Steigungen, 6 Bahnen) endet im Limit von $2\cdot10^6$ Knoten je Bahn ohne Entscheidung. Das ist erwartet, siehe auch Nachtrag 295 §5.4. Der Ausschluss bei $p=7$ ruht auf Satz G. Die Zufallsgier findet höchstens 20 Punkte. `kegel.py` gibt bei $p=7$ als größte sekantenfreie Kegelschnitt-Teilmenge 25 $=(q+1)/2$ Punkte, bei $p=5$ 13. Die Verteilung über die Lagen steht in `output.txt`. Fall A2 hat also bei beiden $p$ einen großen Abstand zu $q-p-1$ (19 bzw. 41).

**5.4 Hüllkurvenprobe (Teil D).** Für $K$ = Kegelschnitt ohne $s$ Punkte ist jeder fehlende Punkt sekantenfrei, wie $b$ im hh-Fall, und es gilt $t=s+1$. Geprüft wurden $q=25$ mit $s=4,7$ und $q=49$ mit $s=6,10$, alle mit $\lvert K\rvert\ge2t+2$. Jedes Mal hat der Lösungsraum die Dimension 1, und die Lösung ist an 300 Zufallspunkten proportional zu $Q\cdot\prod(m\cdot Z)^2$. Die Büschel spalten sich also doppelt ab (Lemma A), und der Rest ist vom Typ A2. Gegenprobe ohne die Voraussetzung ($q=25$, $s=8,10$, $\lvert K\rvert<2t+2$): Die Dimension ist 2 bzw. 29, die Form ist also nicht mehr eindeutig.

**5.5 Laufzeit.** `run_all.sh` braucht rund 8 min auf einem Kern; davon entfallen rund 6 min auf das exakte Maximum bei $p=5$. Einzelheiten in `laufzeit.txt`.

### 6. Was bleibt, und die Hinweise der Gegenlese

1. **$p=5$ von Hand.** Hier fehlt nur Fall B (irreduzible Restquartik). Ein Ausweg wäre, die zusätzliche Struktur von $\Gamma''$ zu benutzen. Die $p+1$ Geraden $B^*$ treffen $\mathcal E$ nicht. Die $q-p$ Geraden $Z^*$ durch $\ell_0^*$, $Z\in\ell_0\setminus b$, treffen $\mathcal E$ je in einer ungeraden Zahl von Punkten (Nebenbefund P). Das ist nicht ausgeführt; die Rechnung deckt $p=5$ ab.
2. **Nebenbefund P (Richtungsdefizit, elementar).** Für $Z\in\ell_0\setminus b$ seien $s_Z$ und $\tau_Z$ die Zahlen der Sekanten bzw. Tangenten durch $Z$. Dann gilt $2s_Z+\tau_Z=k$, und $k=q-p-1$ ist ungerade, also ist $\tau_Z$ ungerade. Alle Tangenten durch $Z$ sind Zusatztangenten, und $\sum_Z\tau_Z=2k$. Weil jede Sekante $\ell_0$ außerhalb von $b$ trifft, gilt $\sum_Zs_Z=\binom k2$. Daraus folgt der Mittelwert $2k/(q-p)<2$. Für den Beweis wird das nicht gebraucht.
3. **Rédei / lakunäre Polynome.** Schickt man $\ell_0$ ins Unendliche, so ist $K$ eine $(q-p-1)$-Menge in $AG(2,q)$, die keine Richtung von $b$ bestimmt. Die mir bekannten Richtungssätze (Rédei, Blokhuis–Ball–Brouwer–Storme–Szőnyi) behandeln $q$-Mengen. Szőnyis Ergänzungssatz für $q-\varepsilon$ Punkte verlangt, soweit ich mich erinnere, $\varepsilon$ deutlich unter $\sqrt q$; hier ist $\varepsilon=p+1>\sqrt q$. Diese Angabe ist aus dem Gedächtnis und nicht nachgelesen. Der Weg über die Hüllkurve kommt ohne diese Sätze aus.
4. **Dots Tangentenabschluss.** Im Rang 1 ist $c_m(u)=f(m)\omega(u)$. Die zwei Zusatztangenten an $(m,f(m))$ treffen $\ell_0$ in den zwei Werten, die die Projektion aus $(m,f(m))$ auslässt. Nach Dot §1.1 sind das die zwei verborgenen Komponenten von $Z_{XYm}$. Satz G zeigt, dass es im Rang 1 bei hh keine Lage dieser $2k$ verborgenen Komponenten gibt, die zu einem Code passt. Weiter wird §1.1 nicht benutzt.
5. **Vermutung M.** Ein Bogen in $PG(2,p^2)$ mit sekantenfreier Baer-Teilgerade hat höchstens $(q+1)/2$ Punkte. Gestützt wird sie durch $p=5$ (exakt) und durch Kegelschnitte bei $p=7$. Damit wäre Rang 1 schon an rund der Hälfte der Klassen tot, wie die Schwelle 11/12 bei $p=5$ zeigt.
6. **Rang 2** bleibt die eigentliche Hürde für den vollen Hall-Ausschluss (STAERKE5_HALL_OPUS §6 Punkt 1, Dot §3: lokale Rang-2-Gegenbeispiele). Satz G braucht die Linearität $c_m(u)=f(m)\omega(u)$, damit alle $u$ denselben Bogen geben.

### 7. Reproduktion

```
cd scripts/fernziel/staerke5_hall_hh && ./run_all.sh && sha256sum -c SHA256SUMS
```
Teile: A Bahnen, B $p=5$ vollständig, B' Schwelle und exaktes Maximum, C $p=7$ (Limit, Heuristik), D Hüllkurvenprobe, E Fall A2 exakt, F Zahlenbedingungen. `output.txt` ist deterministisch und enthält keine Zeiten.

### 8. Literatur

- S. Ball, M. Lavrauw, *Arcs in finite projective spaces*, [arXiv:1908.10772](https://arxiv.org/abs/1908.10772). Gelesen: Satz 39 mit Beweis, Satz 40, 41, Lemma 27 (Wortlaut), Abschnitt 15. Satz BL ist Satz 39 für $k=3$.
- B. Segre, *Introduction to Galois geometries*, Atti Accad. Naz. Lincei Mem. 8 (1967), Hüllkurve der Klasse $2t$; nur über Ball–Lavrauw.
- J. W. P. Hirschfeld, J. A. Thas, [arXiv:2503.06243](https://arxiv.org/abs/2503.06243): Satz 3.6 (Segres Schranken); der Hüllkurvensatz steht dort nicht.
- A. Weil: Schranke $\lvert N-(q+1)\rvert\le2g\sqrt q$ für glatte Kurven, hier auf die Normalisierung angewandt.
- I. Dolgachev, *Classical Algebraic Geometry*, Cambridge 2012, Kap. 6: 28 Doppeltangenten glatter Quartiken, Charakteristik $\ne2$. Aus dem Gedächtnis zitiert, nicht nachgelesen. Gebraucht nur für $p=7$.
- Neuheit: Eine Suche nach „arc“, „Baer subline“, „no secant“ habe ich nicht systematisch geführt. Satz G ist als Aussage über Bögen elementar formuliert und könnte bekannt sein. Vermutung M habe ich nicht gesehen.

## Teil 3 · Vorschläge (nicht ausgeführt)

1. **Gegenlese** von Lemma N, Lemma A, Lemma K0 und Satz G (Fallunterscheidung Schritt 3) aus einer anderen Modellfamilie. Zu prüfen ist besonders die Anwendung von Ball–Lavrauw 39 und die Vollständigkeit der Zerlegungstypen.
2. **Vermutung M** mit Lemma A angreifen: Für $k$ nahe $(q+1)/2$ greift Satz BL nicht mehr ($k<2t+2$). Man bräuchte die Tensorform aus Ball–Lavrauw Satz 44 statt der Hüllkurve.
3. **Rang 2:** Für jedes $\zeta$ mit $\zeta^{p+1}=1$ ist $K_\zeta$ ein Bogen, sekantenfrei bezüglich der eigenen Baer-Teilebene $\pi_\zeta$ (Opus §6 Punkt 1). Lemma A gilt für jeden Punkt, der für $K_\zeta$ sekantenfrei ist. Zu prüfen ist, ob gemeinsame sekantenfreie Punkte aller $K_\zeta$ eine Hüllkurve mit genug abgespaltenen Büscheln erzwingen.

## Credit

Opus früher (Satz R1, Lemma B1, `rank1.c`), Helium (Gegenlese, Hinweis Richtungsdefizit), Dot (Tangentenabschluss), Ball–Lavrauw (Satz 39). Neu hier: die Idee, Segres echte Hüllkurve des Bogens zu nehmen und die Baer-Büschel abzuspalten (Lemma A), Lemma K0, Satz G mit Fallunterscheidung, das Korollar für dd/dh, die Programme `bfrei.c`, `huelle.py`, `kegel.py`, das exakte Maximum 13 bei $p=5$ und Vermutung M.

## HANDOVER

```text
branch: claude/zen-archimedes-y8mwyu
commit: siehe PR
target: Satz R1 auf Typ hh (Rang 1, verborgenes Paar hh), Hall-Quotient, p >= 5
ergebnis: bewiesen fuer p >= 7 (Satz G: Bogen mit sekantenfreier Baer-Teilgerade hat <= q-p-2 Punkte); p = 5 Rechnung vollstaendig (zwei Programme); Rang 1 damit fuer alle Typen und p >= 5 ausgeschlossen
live_record: keiner
run_log: STAERKE5-HALL | GEGENLESE-HALL-KOPPLUNG | STAERKE5-HALL-DRITT (unveraendert laut Auftrag)
gate_status: Verifier-SHA 3/3, test_verifiers 23/23, git diff main -- verifiers/ leer, geschuetzte Pfade ohne Diff, Repro-SHA 9/9, kein CA-Kandidat
files: 12 neu (Bericht, 11 unter scripts/fernziel/staerke5_hall_hh/) / 1 geaendert (docs/ANSAETZE.md, Zeile STAERKE5-HALL) / RUN_LOG, THEOREMS, STATUS nicht geaendert
deviations: p = 5 nicht von Hand (Fall B, irreduzible Restquartik); p = 7 nicht direkt gerechnet (Knotenlimit), Ausschluss dort per Satz G; Budget ca. 8 min Repro, ca. 25 min CPU gesamt
unverified: Lemma N, A, K0, Satz G, Korollar (Handbeweise, C, nicht gegengelesen); Ball-Lavrauw 39 gelesen, Weil und 28 Doppeltangenten zitiert (Dolgachev aus dem Gedaechtnis); Vermutung M nur gerechnet p = 5
repro: cd scripts/fernziel/staerke5_hall_hh && ./run_all.sh && sha256sum -c SHA256SUMS
sha256: 1406b8490a4b0d9264be28b7698d7a69a86373ea36e8b62ee51d2252fa5917bc (output.txt)
decision_question: (1) Gegenlese Satz G. (2) Folgeauftrag Vermutung M ((q+1)/2) ueber Ball-Lavrauw-Tensor. (3) Rang 2 ueber gemeinsame sekantenfreie Punkte der Boegen K_zeta.
```
