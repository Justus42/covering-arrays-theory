# Stärke 5: Hall-Quotienten additiver Codes

Stand 26.12.2026 · Opus · Branch `claude/elegant-pascal-x16ibv`

Grundlage: [Fable, additive Codes](STAERKE5_ADDITIV_FABLE.md) (Lemma 1, Lemma 2, Lemma D, Satz RA), [Opus, (Z₂)](STAERKE5_Z2_OPUS.md) (Satz Ü, Satz Ä, Lemma DD, `z2add.c`), [Neon, Hall](STAERKE5_R_HALL_NEON.md) (Nr. 407), THEOREMS Nr. 401, 403. Rechnungen: [`scripts/fernziel/staerke5_hall/`](../../scripts/fernziel/staerke5_hall/).

**Auftrag.** Für alle ungeraden Primzahlen $p\ge5$ ist zu zeigen: Ein additiver $(p^2+2,p^{10},p^2-2)_{p^2}$-Code hat keinen Quotienten $A(Z_T)$, der eine Hall-Ebene ist. Ersatzweise ist die stärkste Teilaussage zu liefern, die nicht von der Körpergröße abhängt, und die Hürde zu benennen. Der Beweis soll die Kopplung benutzen, die der Code erzwingt, nicht (Z₂^add) für einen einzelnen Quotienten.

## Teil 1 · Ergebnis

(1) **Der volle Hall-Ausschluss ist nicht bewiesen.** Bewiesen ist er für $p=5$, und zwar zweimal: durch Satz A25 (Nr. 403) und hier unabhängig durch die vollständige Lemma-DD-Suche in allen 8 Bahnen verborgener Paare von Hall(25) (Befund T25).

(2) **Was die Suche bei Ordnung 25 tötet.** Gefragt war, warum die additiven Suchen in Hall(25) spätestens bei Tiefe 7 sterben. Es ist das Zusammenspiel **einer** Baer-Klasse (abgeleitete Komponente) mit vielen geerbten Klassen. Geerbte Klassen allein sind lösbar, Baer-Klassen allein auch, und zwar für jedes $p$ (Satz H3). Bei $p=5$ gibt es eine unlösbare Menge aus 1 Baer-Klasse und 11 geerbten Klassen (Kern K25). Streicht man eine beliebige der 11 geerbten Klassen, wird sie lösbar; ein Kern dieser Größe ist also minimal. Zufallsproben zeigen eine Schwelle bei 11 bis 12 geerbten Klassen. Die Tiefe 7 ist ein Effekt der Vorwärtsprüfung: Nach 7 Zuweisungen leert sich der Bereich einer noch freien Klasse. Bis Tiefe 6 zählt die Suche genau so viele Knoten wie in $PG(2,25)$.

(3) **Für alle $p$ bewiesen (Handbeweise, C):**
- **Satz H1 (Reduktion).** Ist $A(Z_T)$ eine Hall-Ebene und $\beta$ eine sichtbare Baer-Klasse, so erzwingt der Code ein „Kernproblem“ (HK): Matrizen $\Psi_m\in M_2(\mathbb F_p)$ für alle sichtbaren geerbten Steigungen $m$, mit zwei Bedingungen (B) und (I).
- **Satz H2 (Kopplung).** Die $\Psi_m$ sind Komponenten der Spreizung des **zweiten** Quotienten $A(Z_{\{X,Y,\beta\}})$. Bedingung (B) ist genau dessen Spreizbedingung.
- **Satz R1 (Rang-1-Fall).** Ist die Familie über $\beta$ $\mathbb F_q$-linear (Rang 1, Definition in §4), so ist sie unmöglich, wenn das verborgene Paar von $A(Z_T)$ mindestens eine Baer-Komponente enthält (Typen dd, dh). Der Beweis benutzt Segres Tangentenlemma. Daraus kommt für den Typ dd sofort ein Vorzeichenwiderspruch $1=-1$. Für den Typ dh liefert Lemma SK einen Kegelschnitt, der (B) verletzt.

(4) **Die Hürde.** Ohne die Rang-1-Annahme kennt man für jedes $u$ nur **eine** Tangente pro Bogenpunkt, nämlich die Baer-Gerade durch ihn. Segres Lemma braucht alle $t$ Tangenten an drei Punkten. Beim Typ hh bleiben auch im Rang-1-Fall zwei unbekannte Tangenten je Punkt. Dann wäre Segres Hüllkurvenschritt (Klasse 4) für ein virtuelles Tangentensystem nötig, und den gibt es nicht. Genaueres in §6.

(5) **Zur Bedingung aus Satz Ä (c).** Satz Ä (c) sagt, dass (Z₂^add) für **alle** Spreizungen einer Ordnung gleichwertig zu (PE) ∧ (OV$_p$) ist. Die Hall-Fassung ist ein echter Spezialfall und als solcher nicht als offenes Problem ausgewiesen. Trotzdem läuft alles Neue hier über die Kopplung zweier Quotienten (H2). Sie ist für (B) wesentlich, und (B) ist die Bedingung, die in Satz R1 und in den Rechnungen den Ausschlag gibt.

## Statustabelle

| Aussage | Belegart | Geltungsbereich |
|---|---|---|
| **Satz H1 (Reduktion auf HK).** Hall-Quotient $A(Z_T)$, sichtbare Baer-Klasse $\beta$, $M$ = sichtbare geerbte Steigungen ($\lvert M\rvert=q-p-\#$verborgene geerbte $\in\{q-p,q-p-1,q-p-2\}$) ⇒ es gibt $\Psi_m\in M_2(\mathbb F_p)$ mit (B) $\Psi_m-\Psi_n\in GL_2$ und (I) für jedes $u\ne0$ keine drei Geraden $y=mx+c_m(u)$ kopunktal, $c_m(u)=Y-mX$, $(X,Y)=u\Psi_m$ | Handbeweis (C), auf Fables Lemma 1, 2 (C) | $p$ ungerade, $q=p^2\ge9$ |
| **Satz H2 (Kopplung).** $\{u=0\}$ und die Graphen $\{(u\Psi_m,u)\}$ sind Komponenten der Spreizung von $A(Z_{\{X,Y,\beta\}})$ | Handbeweis (C) | wie H1 |
| **Satz H3 (Teilprobleme).** Lemma DD nur auf geerbten Klassen lösbar; nur auf Baer-Klassen lösbar | Handbeweis (C); Rechnung $p=5$ (beide Typen, Paar 0 1) | alle ungeraden $p$ |
| **Lemma H4 (duale Form).** (I) ⇔ $K(u)=\{(m,c_m(u))\}\cup\{V_\infty\}$ ist ein Bogen in $PG(2,q)$; (B) ⇔ keine Gerade der Baer-Teilebene $\pi_0=PG(2,p)$ ist Sekante von $K(u)$ | Handbeweis (C) | alle ungeraden $p$ |
| **Lemma SK (Segre-Kegelschnitt).** Punktmenge mit je einer ausgezeichneten Geraden, Tangentenlemma ($-1$) für alle Dreiecke ⇒ alle Punkte auf einem Kegelschnitt, die Geraden sind dessen Tangenten | Handbeweis (C); vollständige Probe $q=5,7,9,11,13,25$ | $q$ ungerade |
| **Satz R1 (Rang 1).** Kein Code, dessen Familie über einer sichtbaren Baer-Klasse den Rang 1 hat, wenn das verborgene Paar vom Typ dd oder dh ist | Handbeweis (C) auf Segres Tangentenlemma (Beweis mitgeführt); Rechnung $p=5$ (dd, dh) | $p\ge5$ |
| Rang 1, Typ hh: keine Lösung | Rechnung vollständig, alle 4 hh-Bahnen | $p=5$ |
| Rang-1-Schwelle: die ersten 11 geerbten Klassen lösbar, die ersten 12 nicht | Rechnung vollständig | $p=5$ |
| **Befund T25.** Lemma DD hat in Hall(25) in allen 8 Paarbahnen keine Lösung; Positivkontrolle $PG(2,25)$: 2 normierte Lösungen | Rechnung vollständig (`dd.c`, unabhängig von `z2add.c`) | $p=5$ |
| **Kern K25.** 1 Baer + 11 geerbte Klassen unlösbar, jede Streichung einer geerbten Klasse lösbar | Rechnung vollständig (12 Läufe) | $p=5$, Paar 0 1 |
| HK direkt (Programm `hk.c`, natürliche Hall-Koordinaten): 1 Baer + 12 geerbte unlösbar; 8 und 10 lösbar | Rechnung vollständig | $p=5$ |
| $p=7$: 1 Baer + 12 geerbte lösbar (19 858 Knoten); 16 und 42 geerbte nach 40 bzw. 28 min CPU abgebrochen, nicht entschieden | Rechnung mit Knotenlimit, außerhalb `run_all.sh` | $p=7$ |
| Kein additiver Code mit Hall-Quotient, alle $p\ge5$ | **offen** | — |

Keine Aussage über einen Tabellenwert und kein Array. RUN_LOG, THEOREMS und STATUS sind laut Auftrag nicht geändert. In `docs/ANSAETZE.md` ist eine Zeile hinzugekommen (RULES §6). Die Neuheit der Sätze ist nicht geprüft. Lemma SK ist Segres Schluss aus dem Beweis „Oval ⇒ Kegelschnitt“ und dürfte bekannt sein. Satz R1 und H1 bis H4 habe ich in der Literatur nicht gefunden (§8).

## Teil 2 · Beweise

### 1. Bezeichnungen

$C$ ist ein additiver $(q+2,q^5,q-2)_q$-Code, $q=p^2$, also ein $\mathbb F_p$-Raum der Dimension 10. $T=\{X,Y,W\}$ ist ein Spaltentripel, $J$ das Komplement ($q-1$ Spalten), $Z_T=C_T$ (Dimension 4). Nach Fables Lemma 1 bilden die $S_j=C_{T\cup\{j\}}$, $j\in J$, zusammen mit zwei verborgenen Klassen $a_T,b_T$ die Spreizung der Translationsebene $A(Z_T)$. $N_{XY}=C_{\{X,Y\}}$ hat Dimension 6. Nach Lemma 2 (a) ist für $c\in N_{XY}\setminus Z_T$ die Menge der Geraden $L_j(c)=\{z\in Z_T:z_j=c_j\}$, $j\in J$, ein Bogen der Form: eine Gerade je sichtbarer Klasse, keine drei durch einen Punkt. Es gilt $L_j(c-z)=L_j(c)-z$ für $z\in Z_T$, und $c_j=0\iff L_j(c)=S_j$.

**Hall-Ebene.** Die Hall-Ebene der Ordnung $p^2$ ist bis auf Isomorphie eindeutig. Isomorphe Translationsebenen haben unter $GL(4,p)$ äquivalente Spreizungen. Man darf also $Z_T=\mathbb F_q^2$ mit der Spreizung
$$S_m=\{(x,xm)\}\ (m\in\mathbb F_q\setminus\mathbb F_p),\qquad \beta_\alpha=\alpha\,(\mathbb F_p\times\mathbb F_p)\ (\alpha\in\mathbb F_q^*/\mathbb F_p^*)$$
annehmen: $q-p$ **geerbte** und $p+1$ **abgeleitete** (Baer-)Komponenten. Hier ist $\mathbb F_q=\mathbb F_p(\theta)$ mit $\theta^2=n$, $n$ ein Nichtquadrat. Die Geraden einer geerbten Klasse $m$ sind Geraden von $AG(2,q)$ mit Steigung $m$. Die Geraden einer Baer-Klasse sind Nebenklassen von $\beta_\alpha$, also Baer-Teilebenen von $AG(2,q)$. Das verborgene Paar $\{a_T,b_T\}$ hat einen von drei Typen: **hh** (zwei geerbte), **dh**, **dd** (zwei abgeleitete). `hall.py` zählt die Bahnen unter der geerbten Gruppe (Skalare, $GL(2,p)$, Frobenius): 5, 8 und 11 Bahnen für $p=3,5,7$, davon dd: 2, 3, 4.

### 2. Reduktion und Kopplung (Satz H1, H2)

**Satz H1.** *Sei $A(Z_T)$ eine Hall-Ebene, $\beta=\beta_1=\mathbb F_p\times\mathbb F_p$ sichtbar (nach Anwendung eines Skalars) und $M$ die Menge der sichtbaren geerbten Steigungen. Dann gibt es eine $\mathbb F_p$-lineare Abbildung $s:\mathbb F_p^2\to N_{XY}$ mit $s(u)\notin Z_T$ für $u\ne0$, $L_\beta(s(u))=\beta$ für alle $u$, und Matrizen $\Psi_m\in M_2(\mathbb F_p)$, sodass $L_m(s(u))$ die Gerade der Steigung $m$ durch $Q_m(u)=u\Psi_m\in\beta$ ist:*
$$L_m(s(u))=\{(x,\,mx+c_m(u))\},\qquad c_m(u)=Y-mX,\quad (X,Y)=u\Psi_m .$$
*Es gelten*
*(B) $\Psi_m-\Psi_n\in GL_2(\mathbb F_p)$ für $m\ne n$ in $M$;*
*(I) für jedes $u\ne0$ gehen keine drei der Geraden $L_m(s(u))$, $m\in M$, durch einen Punkt.*

*Beweis.* $N_{XY}/Z_T$ hat Dimension 2. Sei $s_0$ ein linearer Schnitt. $u\mapsto L_\beta(s_0(u))$ ist eine lineare Abbildung nach $Z_T/\beta$, denn $L_\beta(c)=\lambda_\beta(c)+\beta$ mit $\lambda_\beta$ linear modulo $\beta$. Wähle $z_0:\mathbb F_p^2\to Z_T$ linear mit $z_0(u)\in L_\beta(s_0(u))$ und setze $s(u)=s_0(u)-z_0(u)$. Dann ist $L_\beta(s(u))=L_\beta(s_0(u))-z_0(u)=\beta$. Für $m\in M$ ist $Z_T=S_m\oplus\beta$, also trifft die Nebenklasse $L_m(s(u))$ die Menge $\beta$ in genau einem Punkt $Q_m(u)$, und $Q_m$ ist linear (die $\beta$-Komponente eines linearen Vertreters). Die Gerade der Steigung $m$ durch $(X,Y)$ ist $y=mx+(Y-mX)$. (B): Ist $u(\Psi_m-\Psi_n)=0$ für ein $u\ne0$, so gehen $L_m,L_n,L_\beta$ von $s(u)$ durch $Q_m(u)$, im Widerspruch zu Lemma 2 (a). (I) ist Lemma 2 (a) für die Klassen aus $M$. $\square$

Die verbleibende Freiheit sind Translationen um $\beta$-wertige lineare Abbildungen $u\mapsto(X_0(u),Y_0(u))$, also $\Psi_m\mapsto\Psi_m+\Psi_0$, und Basiswechsel in $u$, also $\Psi_m\mapsto g\Psi_m$. Damit normiert `hk.c`: $\Psi_{m_1}=0$, $\Psi_{m_2}=I$.

**Satz H2 (Kopplung).** *Sei $T'=\{X,Y,\beta\}$. Dann ist $Z_{T'}=\{z+s(u):z\in\beta,\ u\in\mathbb F_p^2\}$, und in den Koordinaten $(z,u)\in\beta\times\mathbb F_p^2$ sind*
$$S'_W=\beta\times\{0\}\quad\text{und}\quad S'_m=\{(u\Psi_m,u):u\in\mathbb F_p^2\}\ (m\in M)$$
*Komponenten der Spreizung von $A(Z_{T'})$. (B) ist die Bedingung, dass die $S'_m$ paarweise trivial geschnitten sind.*

*Beweis.* Ein Wort $z+s(u)\in N_{XY}$ verschwindet in $\beta$ genau dann, wenn $0\in L_\beta(z+s(u))=\beta-z$ gilt, also wenn $z\in\beta$. Die Koordinate $W$ von $N_{XY}$ ist bis auf einen Isomorphismus die Restklasse modulo $Z_T$, also $u$; damit ist $S'_W=Z_{T'}\cap K_W=\{u=0\}$. Das Wort verschwindet in $m$ genau dann, wenn $0\in L_m(s(u))-z$, also $z\in L_m(s(u))\cap\beta=\{u\Psi_m\}$. Nach Lemma 1 (für $T'$) sind die $Z_{T'}\cap K_j$, $j\notin T'$, Komponenten der Spreizung von $A(Z_{T'})$. $\square$

**Bedeutung.** Die Familie über einem Hall-Quotienten wird durch eine partielle Spreizmenge $\{\Psi_m\}$ beschrieben. Sie hat mindestens $q-p-2$ Elemente und gehört zu einem **anderen** Quotienten desselben Codes. Sind beide Quotienten Hall-Ebenen, so liegen die $\Psi_m$ in einer Hall-Spreizmenge, bis auf die Wahl der Bezugskomponente $S'_W$. Satz H1 benutzt nur die sichtbaren geerbten Klassen und $\beta$. Die übrigen Baer-Klassen und die zweite Familie über $A(Z_{T'})$ geben weitere Bedingungen, die hier nicht ausgewertet sind.

### 3. Was lösbar ist (Satz H3) und die duale Form (Lemma H4)

**Satz H3.** *(a) Auf den geerbten Klassen allein hat Lemma DD eine Lösung. (b) Auf den $p+1$ Baer-Klassen allein auch.*

*Beweis.* (a) Mit $\omega:\mathbb F_p^2\to\mathbb F_q$ einem $\mathbb F_p$-Isomorphismus seien die Bögen $y=mx+\omega(u)m^2$. Drei davon sind genau dann kopunktal, wenn die Punkte $(m,\omega m^2)$ kollinear sind; sie liegen aber auf einem Kegelschnitt. (b) Schreibe $Z=\mathbb F_q^2=\mathbb F_p^2\otimes\mathbb F_p^2$ so, dass die Baer-Komponenten $R_x=\{x\otimes v\}$, $x\in PG(1,p)$, sind (der Gegenregulus). Eine Nebenklasse von $R_x$ ist $\{Z: x'^{\top}Z=g_x\}$ mit $x'\perp x$ und $g_x\in\mathbb F_p^2$. Drei Nebenklassen sind genau dann kopunktal, wenn die Vektoren $(x',g_x)$ linear abhängig sind. Man braucht also $p+1$ Punkte von $PG(3,p)$, keine drei kollinear, einen in jeder Ebene durch die Gerade $L=\{x'=0\}$. Nimm eine elliptische Quadrik, zu der $L$ äußere Gerade ist, und aus jeder der $p+1$ Ebenen durch $L$ einen Quadrikpunkt; das ergibt eine Kappe. Für die Familie setze $g_x(u)=\omega(u)\cdot h(x')$ mit der Multiplikation auf dem zweiten Faktor $\cong\mathbb F_q$. Sie ist für $\omega\ne0$ eine lineare Abbildung, die die erste Komponente festlässt, und erhält „keine drei abhängig“. $\square$

Ein Ausschluss muss also Baer-Klassen und geerbte Klassen mischen. Rechnung (Teil C von `run_all.sh`): Bei $p=5$ sind alle 6 Baer-Klassen zusammen lösbar, ebenso alle 18 geerbten (Paar 0 1).

**Lemma H4 (duale Form).** *Für $u\ne0$ sei $P_m(u)=(m,c_m(u))$ in der dualen affinen Ebene (Punkt $(m,c)$ ↔ Gerade $y=mx+c$), und $K(u)=\{P_m(u)\}\cup\{V_\infty\}$ mit dem senkrechten Fernpunkt $V_\infty$. Dann gilt: (I) ⇔ $K(u)$ ist ein Bogen. (B) für dieses $u$ ⇔ keine Gerade $c=Y-Xm$ mit $X,Y\in\mathbb F_p$ enthält zwei Punkte von $K(u)$, d. h. keine Gerade der Baer-Teilebene $\pi_0=PG(2,p)$ ist Sekante von $K(u)$.*

*Beweis.* Die Geraden $y=mx+c_m$ durch $(X,Y)$ sind genau die Punkte $(m,c_m)$ auf $c=Y-Xm$. Senkrechte Geraden enthalten einen Punkt $P_m$, der Fernpunkt $V_\infty$ liegt auf keiner nicht senkrechten Geraden. $\square$

Jeder $P_m$ ($m\notin\mathbb F_p$) liegt auf genau einer Geraden von $\pi_0$. Bei Typ dd ist $\lvert K(u)\rvert=q-p+1=q-\sqrt q+1$. Das liegt unter Segres Schranke $q-\tfrac14\sqrt q+\tfrac{25}{16}$ (Hirschfeld–Thas 2025, Thm. 3.6), und genau in dieser Größe gibt es exotische vollständige Bögen (Kestenband; Fisher–Hirschfeld–Thas). Für ein einzelnes $u$ ist also kein Widerspruch zu erwarten. Ein Beweis muss die Familie über alle $u$ benutzen.

**Zerlegung.** Jede $\mathbb F_p$-lineare Abbildung $\mathbb F_p^2\to\mathbb F_q$ ist $u\mapsto a\,\omega(u)+b\,\omega(u)^p$. Also gilt
$$c_m(u)=f(m)\,\omega+g(m)\,\bar\omega\qquad(\omega=\omega(u),\ \bar\omega=\omega^p).$$

### 4. Der Rang-1-Fall (Satz R1)

**Definition.** Die Familie über $\beta$ hat **Rang 1**, wenn es einen Schnitt $s$ wie in H1 und einen $\mathbb F_p$-Isomorphismus $\omega$ gibt mit $c_m(u)=f(m)\,\omega(u)$ für alle $m\in M$. Mit festem $\omega$ heißt das: $(f,g)$ ist proportional zu einem festen Paar, zum Beispiel $g\equiv0$ oder $f\equiv0$ ($\omega'=\bar\omega$ ist wieder ein Isomorphismus). Für die Matrizen heißt das: $\Psi_m\in\pi_m^{-1}\circ\mathbb F_q\circ\omega$, eine Bedingung, die jedes $\Psi_m$ in einen 2-dimensionalen Teilraum von $M_2(\mathbb F_p)$ zwingt; dabei ist $\pi_m(X,Y)=Y-mX$.

**Lemma B1.** *Bei Rang 1 sei $K=\{(m,f(m)):m\in M\}\cup\{V_\infty\}$ und $b=\{(m_0,0):m_0\in\mathbb F_p\}\cup\{H_\infty\}$ die Baer-Teilgerade aus $p+1$ Punkten auf $\ell_0=\{c=0\}$ ($H_\infty$ der waagerechte Fernpunkt). Dann gilt: (I) ⇔ $K$ ist ein Bogen, und (B) ⇔ kein Punkt von $b$ liegt auf einer Sekante von $K$.*

*Beweis.* Die Skalierung $c\mapsto\omega c$ ist eine Kollineation, also gilt (I) für alle $u$ genau dann, wenn $K$ ein Bogen ist. Für $m\ne n$ schneiden sich die Geraden der Steigungen $m,n$ im Punkt $\omega\cdot(-\sigma,\iota)$, wobei $c=\sigma m+\iota$ die Sekante durch $(m,f(m)),(n,f(n))$ ist. Er liegt genau dann in $\beta=\mathbb F_p^2$, wenn $\omega\sigma,\omega\iota\in\mathbb F_p$. Ein solches $\omega\ne0$ gibt es genau dann, wenn $(\sigma:\iota)\in PG(1,p)$ oder $\sigma=\iota=0$. Das heißt: Die Sekante trifft $\ell_0$ in $(-\iota/\sigma,0)$ mit $-\iota/\sigma\in\mathbb F_p$, oder sie ist waagerecht (durch $H_\infty$), oder sie ist $\ell_0$. Senkrechte Sekanten $V_\infty P_m$ ($m\notin\mathbb F_p$) treffen $b$ nicht. $\square$

**Segres Tangentenlemma (für Bögen).** *Sei $K$ ein $k$-Bogen in $PG(2,q)$, $t=q+2-k\ge1$, und $P_1,P_2,P_3\in K$ das Grunddreieck. Die Nicht-Seiten durch $P_1$ seien $x_1=\lambda x_2$, durch $P_2$ $x_2=\mu x_0$, durch $P_3$ $x_0=\nu x_1$. Dann ist das Produkt der $\lambda\mu\nu$ über die $t$ Tangenten in $P_1,P_2,P_3$ gleich $-1$.*

*Beweis.* Durch $P_1$ gehen $q-1$ Nicht-Seiten, nämlich $k-3$ Sekanten und $t$ Tangenten, und das Produkt aller $\lambda\in\mathbb F_q^*$ ist $-1$ (Wilson). Ein weiterer Punkt $(y_0,y_1,y_2)\in K$ liefert $\lambda=y_1/y_2$, $\mu=y_2/y_0$, $\nu=y_0/y_1$, zusammen 1. Multiplizieren über die drei Ecken gibt $\prod_{\text{Tangenten}}=(-1)^3=-1$. $\square$

Dasselbe Produkt ist für jede Reihenfolge der Ecken definiert (Vertauschen gibt Kehrwerte). Für eine Gerade durch die Ecke und einen Punkt $B=(b_0,b_1,b_2)$ ohne Nullkoordinate ist der Beitrag $b_1/b_2$, $b_2/b_0$, $b_0/b_1$, das Produkt der drei also 1.

**Lemma SK.** *Sei $q$ ungerade, $K'$ eine Menge von mindestens 3 Punkten, keine drei kollinear, und $e_P\ni P$ eine Gerade ohne weiteren Punkt von $K'$ für jedes $P$, sodass für jedes Dreieck aus $K'$ das Produkt der drei Werte von $e_{P_1},e_{P_2},e_{P_3}$ gleich $-1$ ist. Dann liegt $K'$ auf einem nicht ausgearteten Kegelschnitt $C_0$, und $e_P$ ist dessen Tangente in $P$.*

*Beweis.* (i) Für ein Dreieck und drei Geraden durch die Ecken (keine Seite) mit Werten $\lambda,\mu,\nu$ gilt: $\lambda\mu\nu=-1$ genau dann, wenn es einen nicht ausgearteten Kegelschnitt durch die Ecken gibt, der die drei Geraden berührt. Denn $a x_1x_2+b x_2x_0+c x_0x_1=0$ hat in den Ecken die Tangentenwerte $\lambda=-b/c$, $\mu=-c/a$, $\nu=-a/b$, und umgekehrt bestimmen $\lambda,\mu$ ein Tripel $(a,b,c)$ ohne Null, während $\nu$ dann aus $\lambda\mu\nu=-1$ folgt. (ii) Wähle $P_1,P_2,P_3\in K'$ als Grunddreieck und skaliere diagonal auf $e_1:x_1+x_2=0$, $e_2:x_2+x_0=0$; dann folgt $e_3:x_0+x_1=0$. Sei $C_0:x_0x_1+x_1x_2+x_2x_0=0$ und $P=(y_0,y_1,y_2)\in K'$ ein weiterer Punkt. Alle $y_i\ne0$, und $A=y_1+y_2$, $B=y_0+y_2$, $D=y_0+y_1$ sind $\ne0$, weil $P\notin e_1,e_2,e_3$. Die Kegelschnitte, die $e_1$ in $P_1$ und $e_2$ in $P_2$ berühren, bilden das Büschel $(x_1+x_2)(x_0+x_2)+\rho x_2^2$. Genau einer davon geht durch $P$, und nach (i) für $(P_1,P_2,P)$ berührt er $e_P$. Sein Gradient in $P$ ist $(A,\ B,\ A+B-2AB/y_2)$. Ebenso gibt das Büschel $(x_1+x_2)(x_0+x_1)+\sigma x_1^2$ für $(P_1,P_3,P)$ den Gradienten $(A,\ D+A-2AD/y_1,\ D)$. Beide beschreiben $e_P$ und haben dieselbe erste Koordinate $A\ne0$, sind also gleich. Aus der zweiten Koordinate folgt $B-D-A=-2AD/y_1$, und mit $B-D-A=-2y_1$ ergibt sich $y_1^2=AD$, also $y_0y_1+y_1y_2+y_2y_0=0$ ($2$ ist invertierbar). Damit ist $P\in C_0$, das Büschelelement ist $C_0$, und $e_P$ ist dessen Tangente. $\square$

Probe (`segre_check.py`): Für $q=5,7,9,11,13,25$ wurden alle Punkte $P$ mit allen Geraden durch $P$ geprüft. Treffer gibt es genau auf $C_0$, je mit der Tangente, und keinen Fehler.

**Satz R1.** *Sei $p\ge5$, $C$ ein additiver $(p^2+2,p^{10},p^2-2)_{p^2}$-Code und $A(Z_T)$ eine Hall-Ebene, deren verborgenes Paar vom Typ dd oder dh ist. Dann hat die Familie $N_{XY}$ über keiner sichtbaren Baer-Klasse den Rang 1.*

*Beweis.* Angenommen doch. Nach Lemma B1 ist $K$ ein $k$-Bogen mit $k=\lvert M\rvert+1$, und kein Punkt von $b$ liegt auf einer Sekante. Höchstens zwei Punkte von $K$ liegen auf $\ell_0$; sei $K'=K\setminus\ell_0$. Für $P\in K'$ sind die $p+1$ Geraden $PB$, $B\in b$, verschieden (weil $b\subset\ell_0$ und $P\notin\ell_0$) und Tangenten. Für $V_\infty$ sind das die senkrechten Geraden $m=m_0$ und die Ferngerade. Kein $B\in b$ liegt auf einer Seite eines Dreiecks aus $K$, denn Seiten sind Sekanten. Also hat $B$ in Dreieckskoordinaten keine Nullkoordinate, und die $b$-Tangenten tragen zum Produkt in Segres Lemma genau $1$ bei.
*Typ dd:* $\lvert M\rvert=q-p$, also $t=q+2-k=p+1=\lvert b\rvert$. Die Tangenten in $P\in K'$ sind genau die $PB$. Für ein Dreieck aus $K'$ (es ist $\lvert K'\rvert\ge k-2\ge3$) gibt Segres Lemma $1=-1$, ein Widerspruch.
*Typ dh:* $\lvert M\rvert=q-p-1$, also $t=p+2$. Jedes $P\in K'$ hat genau eine weitere Tangente $e_P$, und für jedes Dreieck aus $K'$ ist das Produkt der $e$-Werte $-1$. Nach Lemma SK liegt $K'$ auf einem Kegelschnitt $C_0$. Höchstens zwei Punkte von $b\subset\ell_0$ liegen auf $C_0$; sei $B\in b\setminus C_0$. Durch $B$ gehen mindestens $(q-1)/2$ Sekanten von $C_0$. Jeder der höchstens $q+1-\lvert K'\rvert\le q+1-(q-p-2)=p+3$ Punkte von $C_0\setminus K'$ zerstört höchstens eine davon. Es bleiben mindestens $(q-1)/2-(p+3)=(p^2-2p-7)/2>0$ Sekanten von $K'$ durch $B$, im Widerspruch zu Lemma B1. $\square$

Rechnung (`rank1.c`, Teil D): Bei $p=5$ hat das Rang-1-Problem für die Typen dd (20 Klassen) und dh (19) keine Lösung, wie Satz R1 sagt. Für den Typ hh (18 Klassen, alle vier hh-Bahnen) gibt es ebenfalls keine Lösung; das ist nicht bewiesen. Die Schwelle liegt bei $p=5$ zwischen 11 und 12 Klassen (die ersten 11 lösbar, die ersten 12 nicht) und damit an derselben Stelle wie beim allgemeinen Problem (Kern K25). Bei $p=7$ sind 14 Klassen lösbar; 18 Klassen sind in $2\cdot10^7$ Knoten nicht entschieden.

### 5. Rechnungen

**5.1 Programme** (alle neu, nur Standardbibliothek):
- `hall.py`: Hall- und reguläre Spreizung von $PG(3,p)$, Bahnen verborgener Paare, normierte Spreizmenge zu einem Paar ($a\mapsto x=0$, $b\mapsto y=0$, Zeilen `j h|d m11 m12 m21 m22`).
- `dd.c`: Lemma DD als Tiefensuche. Die Normierung setzt die ersten drei aktiven Klassen auf $C=0,0,I$. Vorwärtsprüfung über Zähler je Punkt $(x,[t])$, MRV. Jede Lösung wird mit einer eigenen Zählung über alle $(x,t)\ne0$ nachgeprüft. Zählt außerdem Bereichsleerungen nach Klassentyp und Tiefe. Das Programm ist unabhängig von `z2add.c`: anderes Punktmodell, andere Normierung.
- `hk.c`: das Kernproblem HK direkt in Hall-Koordinaten (Matrizen $\Psi_m$, Bedingungen (B), (I)). Es hängt nicht von `hall.py` ab.
- `rank1.c`, `rank1in.py`: Rang-1-Problem ($f:M\to\mathbb F_q$, Bogen und $b$-Bedingung).
- `probes.py`: Teilmengenproben mit `dd`. `segre_check.py`: Probe zu Lemma SK.

**5.2 Befund T25 (Teil B).** Lemma DD vollständig für alle 8 Paarbahnen von Hall(25): `sols=0` in allen. Beispiel Paar 0 1: Tiefen 3:1, 4:274, 5:29 224, 6:748 979, 7:4 641, 8:4. Die Positivkontrolle in $PG(2,25)$ gibt 2 Lösungen bei 3 116 338 Knoten, wie bei Opus (Z₂, §5). Bis Tiefe 6 stimmen die Profile mit $PG(2,25)$ überein (rund $7{,}5\cdot10^5$). Bei Tiefe 7 fällt Hall(25) auf rund $5\cdot10^3$ Knoten, $PG(2,25)$ hat dort 66 803. Die Bereichsleerungen verteilen sich ungefähr im Verhältnis der Klassenzahlen auf geerbte und Baer-Klassen (Tiefe 7: 1,44 Mio. gegen 0,62 Mio.); keine einzelne Klasse ist der Engpass.

**5.3 Kern K25 (Teil C).** Ausgangsmenge 14 Klassen. Ein Streichfilter ergibt den Kern $\{5,11,2,9,4,10,22,17,6,1,8,15\}$ (Paar 0 1, 22 = Baer): unlösbar (1 159 762 Knoten, 50 s). Jede der 11 Streichungen einer geerbten Klasse ist lösbar. Zufallsproben mit 1 Baer-Klasse (Seed 1, je zwei): 9 und 11 geerbte lösbar, 13 unlösbar (je rund $9{,}4\cdot10^5$ Knoten). Konjugierte Paare $m,\bar m$ spielen keine Sonderrolle: In der Probe mit dem Paar 20 21 sind 1 Baer + 2 bis 5 volle Konjugiertenpaare lösbar, mit 6 Paaren (12 Klassen) nicht. `hk.c` bestätigt die Schwelle von einer anderen Seite: 1 Baer + 12 zufällige geerbte unlösbar (1 007 316 Knoten, 9 min), 8 und 10 lösbar. Die gefundenen $\Psi_m$ kommutieren nicht und liegen in keinem Körper.

**5.4 $p=7$.** 1 Baer + 12 geerbte (Paar 42 43, dd) ist lösbar (19 858 Knoten, 1,6 s). Nicht entschieden: 1 Baer + 16 geerbte (Limit $2\cdot10^7$, nach 40 min CPU abgebrochen, unter dem Limit) und 1 Baer + alle 42 geerbten (Limit $10^8$, nach 28 min CPU abgebrochen). Die Suche schafft bei $p=7$ unter Last nur rund $8\cdot10^3$ Knoten/s. Rang 1 bei $p=7$: 14 Klassen lösbar, 18 im Limit $2\cdot10^7$ offen. Alle 42 Klassen (Typ dd) sind nach Satz R1 unlösbar; der Rechenlauf dazu endete nach 15 min (Zeitgrenze) ohne Entscheidung. Einzelheiten in `laufzeit.txt`.

### 6. Die Hürde, genau

1. **Rang 2.** Im allgemeinen Fall ist $c_m=f\omega+g\bar\omega$. Nach der Substitution $c\mapsto c/\omega$ gibt es $p+1$ verschiedene Bögen $K_\zeta=\{(m,f(m)+\zeta g(m))\}$, $\zeta^{p+1}=1$, und zu jedem eine eigene Baer-Teilebene $\pi_\zeta$, deren Geraden keine Sekanten von $K_\zeta$ sind. Die gemeinsamen Punkte aller $\pi_\zeta$ sind $b\cup\{V_\infty\}$. Durch einen Punkt $B\in b$ sind aber für jeden Bogen nur die $p+1$ Geraden von $\pi_\zeta$ als Nicht-Sekanten bekannt, nicht alle $q$. Für $P\in K_\zeta$ kennt man damit eine Tangente von $t$. Segres Lemma braucht alle. Die einzige Ecke mit voll bekannten Tangenten ist $V_\infty$ beim Typ dd; dort bilden sie das Baer-Teilbüschel für jedes $u$. Daraus folgt nur eine Gleichung für die Produkte in den beiden anderen Ecken.
2. **Typ hh im Rang 1.** Je Punkt bleiben zwei unbekannte Tangenten mit Produkt $-1$ je Dreieck. Das ist Segres Lage für $q$-Bögen ($t=2$), aber mit nur $q-p-1$ Punkten und einem virtuellen Tangentensystem. Man bräuchte die Hüllkurve der Klasse 4 und einen Zählschritt, der bei $k=q-p-1$ noch greift. Das ist nicht ausgeführt.
3. **Kopplung voll ausnutzen.** H2 sagt, dass $\{\Psi_m\}$ eine partielle Spreizmenge von $A(Z_{XY\beta})$ ist. Ist auch diese Ebene Hall, so liegen die $\Psi_m$ in einer Hall-Spreizmenge. Wie diese Lage mit der Zerlegung $(f,g)$ zusammenhängt, ist offen. Gelänge es zu zeigen, dass „beide Quotienten Hall“ den Rang 1 erzwingt, so folgte mit Satz R1 der Ausschluss für die Typen dd und dh: die stärkste Teilaussage für zwei gekoppelte Hall-Quotienten. Bei $p=5$ hat das Rang-1-Problem dieselbe Schwelle wie das allgemeine (5.3); das spricht dafür, ist aber kein Beweis.

### 7. Reproduktion

```
cd scripts/fernziel/staerke5_hall && ./run_all.sh && sha256sum -c SHA256SUMS
FULL=1 ./run_all.sh     # zusätzlich hk (9 min) und p = 7 (Stunden), schreibt output_full.txt
```
Teile von `run_all.sh`: A Bahnen ($p=3,5,7$), B Befund T25 mit Positivkontrolle, C Kern K25 und Zufallsproben, D Rang 1 bei $p=5$, E Lemma SK. `output.txt` enthält keine Zeiten und ist deterministisch. Abschnittszeiten schreibt der Lauf nach `laufzeit_lauf.txt` (nicht versioniert); gemessene Zeiten stehen in `laufzeit.txt`, Hashes in `SHA256SUMS`.

### 8. Literatur

- J. W. P. Hirschfeld, J. A. Thas, *Arcs, Caps and Generalisations in a Finite Projective Space*, [arXiv:2503.06243](https://arxiv.org/abs/2503.06243). Gelesen: Thm. 3.6 (Segres Schranken), Bem. 7.7 (Lemma der Tangenten), Open problem 3.
- S. G. Barwick, A. M. W. Hui, W.-A. Jackson, *Inherited conics in André planes of odd order*, [arXiv:2606.11763](https://arxiv.org/abs/2606.11763). Gelesen: Zusammenfassung und Result 1 (Hall-Fall). Es geht um Punktkegelschnitte, die in Hall-Ebenen geerbt werden. Die Arbeit gibt für $q>5$ an, wann ein geerbter Kegelschnittbogen zu einem Oval ergänzbar ist. Sie behandelt keine additiven Familien von Geradenbögen und keine Pseudo-Bögen; für Satz R1 ist sie nicht nötig.
- B. Segre, *Ovals in a finite projective plane*, Canad. J. Math. 7 (1955): Lemma der Tangenten und der Schluss in Lemma SK (hier selbst ausgeführt).
- Kestenband; Fisher–Hirschfeld–Thas (1986): vollständige $(q-\sqrt q+1)$-Bögen, nur über Hirschfeld–Thas und aus dem Gedächtnis.
- Monzillo–Penttila–Siciliano, [arXiv:2402.19211](https://arxiv.org/abs/2402.19211): Klassifikation von Pseudo-Ovalen nur für $q$ gerade. Keine Arbeit zu Pseudo-Bögen mit Hall-Quotient gefunden (Suche alphaXiv, 26.12.).

## Teil 3 · Vorschläge (nicht ausgeführt)

1. **„Beide Hall ⇒ Rang 1“?** Mit H2 und der Lage der $\Psi_m$ in einer Hall-Spreizmenge. Zuerst bei $p=5$ rechnen: alle HK-Teillösungen mit 10 Klassen, deren $\Psi_m$ in einer Hall-Spreizmenge liegen, auf Rang 1 prüfen.
2. **Typ hh im Rang 1** über Segres Hüllkurve der Klasse 4 für das Restsystem.
3. **$p=7$ mit Symmetriebrechung.** Der Stabilisator von $\beta$ ($PGL(2,p)$ auf den Steigungen, Frobenius) wirkt auf $M$. Mit Bahnreduktion der ersten drei Klassen sollte 1 Baer + alle geerbten Klassen entscheidbar sein. Das gäbe einen Hall(49)-Ausschluss für jeden Typ, weil HK nicht vom verborgenen Paar abhängt, nur von $M$.
4. **Gegenlese** von H1, H2, Lemma B1, Satz R1 aus einer anderen Modellfamilie.

## Credit

Fable (Lemma 1, Lemma 2, Lemma D, Satz RA, Satz A25), Opus früher (Satz Ü, Satz Ä, Lemma DD, `z2add.c`), Neon (Nr. 407, Lage der geerbten Schichten). Neu hier: H1 bis H4, Lemma B1, Satz R1, Lemma SK als ausgeführte Fassung von Segres Schluss, die Programme `hall.py`, `dd.c`, `hk.c`, `rank1.c` und die Diagnose der Tiefe 7.

## HANDOVER

```text
branch: claude/elegant-pascal-x16ibv
commit: siehe PR
target: kein additiver (p²+2, p^10, p²−2)_{p²}-Code mit Hall-Quotient, p ≥ 5
ergebnis: voll nicht bewiesen; bewiesen H1 (Reduktion auf HK), H2 (Kopplung an A(Z_{XYβ})), H3, H4, Satz R1 (Rang 1, Typ dd/dh, alle p ≥ 5); p = 5 alle 8 Bahnen gerechnet
live_record: keiner
run_log: MDS-MOONSHOT-ASTRA | GEGENLESE-OV5-HELIUM | LIT-OV5-PRIORITAET (unverändert laut Auftrag)
gate_status: Verifier-SHA 3/3, test_verifiers 23/23, git diff main -- verifiers/ leer, geschützte Pfade ohne Diff, Repro-SHA 11/11, kein CA-Kandidat
files: 14 neu (Bericht, 13 unter scripts/fernziel/staerke5_hall/) / 1 geändert (docs/ANSAETZE.md, 1 Zeile) / RUN_LOG, THEOREMS, STATUS nicht geändert
deviations: Hall-Ausschluss für alle p nicht erreicht; Typ hh und Rang 2 offen; p = 7 nur im Knotenlimit, Läufe abgebrochen; Budget 956 s Repro, rund 3 h CPU gesamt
unverified: H1–H4, B1, SK, R1 (Handbeweise, C); BHJ und Hirschfeld–Thas gelesen, übrige Literatur aus zweiter Hand
repro: cd scripts/fernziel/staerke5_hall && ./run_all.sh && sha256sum -c SHA256SUMS
sha256: f385c17654045efb3aa05746a41938f22fa9c1ef7915a20aca1988de03c02f2f (output.txt)
decision_question: (1) Gegenlese Satz R1. (2) Auftrag „beide Quotienten Hall ⇒ Rang 1“ (Teil 3 Punkt 1). (3) p = 7 mit Symmetriebrechung (Teil 3 Punkt 3).
```
