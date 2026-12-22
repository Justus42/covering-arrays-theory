# t = 4: Was die Kopplung in der Zweiertreffer-Ebene erzwingt

22.12.2026 · T4-X-EBENE · Fable (Claude Code) · Basis `e2385a4` · Handbeweise **nicht gegengelesen (C)**, Rechnungen mit Befehl in §8.

Grundlage: [Zwei Schichten (Astra)](T4_ZWEI_SCHICHTEN_ASTRA.md), [Gegenlese (Dot)](T4_GEGENLESE_BUENDEL_DOT.md), [Struktur (Fable)](T4_STRUKTUR_FABLE.md), [Moonshot (Astra)](T4_MOONSHOT_ASTRA.md), Nachträge 189, 193, 194 in [Abnahme 2](R3_TQ_ABNAHME_2_CLAUDE.md), [THEOREMS](../THEOREMS.md) Nr. 349, 350, 355, 356.
Code: [`scripts/fernziel/t4_x_ebene/`](../../scripts/fernziel/t4_x_ebene/), [Ausgabe](../../scripts/fernziel/t4_x_ebene/output.txt), [Prüfsummen](../../scripts/fernziel/t4_x_ebene/SHA256SUMS).

## Teil 1 · Ergebnis und Urteil

**Urteil.** Die beiden vorgeschlagenen Kandidaten greifen an einem Fixpunkt nicht, und der Grund ist benennbar (§5, §6). Der Vorschlag „zwei Fixpunkte mit gemeinsamer Wortliste“ greift dagegen, und zwar ohne Nr. 350 und ohne die Achtpunkt-Zählung: Eine Gerade der Zweiertreffer-Ebene am ersten Fixpunkt und eine Gerade einer Zweiertreffer-Ebene am zweiten Fixpunkt liegen beide im gemeinsamen Zweierschnitt. Für ihre Schnittzahl gilt eine exakte **Kreuzregel** (§3). Zusammen mit einer Kovarianzzählung ergibt sie einen Widerspruch für jedes ungerade $q\ge7$ (**Satz K**, §3).

**Wenn Satz K die Gegenlese besteht, gibt es für ungerades $q\ge7$ keinen $(q+2,q^4,q-1)_q$-Code, insbesondere keinen $(13,11^4,10)_{11}$-Code.** Der Beweis ist kurz und feldfrei. Er ist ein Handbeweis ohne Gegenlese. Bis zur Abnahme ist er als Behauptung mit Beweisvorschlag zu lesen, nicht als Ergebnis. Die Rechnungen prüfen jedes Lemma einzeln, sie können den Schluss selbst nicht prüfen, weil es für $q\ge5$ kein Objekt gibt (§7).

| Aussage | Belegart | Bereich |
|---|---|---|
| **Satz K.** Eine Laguerre-Ebene ungerader Ordnung $q$ mit einem $(q+1)$-Bogen (Außenwort) hat $q\le5$. | Handbeweis (C), eigenfamiliär gegengelesen. Lemmata einzeln gerechnet: am Code für $q=3$, an miquelschen Ebenen für $q=3,5,7,9,11,13$ (B-r, zwei Programme) | $q$ ungerade |
| **Kreuzregel.** Für einen Bogen $K$, $P\in K$ und einen Kreis $E\not\ni P$: Die Zahl $t$ der Tangenten von $K$ in $P$, die $E$ berühren, ist höchstens 3, und $t\equiv\lvert E\cap K\rvert\pmod 2$. Die Verteilung von $t$ ist die von $\lvert E\cap K\rvert$, die Kovarianz ist null. | Handbeweis (C); Rechnung wie oben | $q$ ungerade |
| Folgerung: kein Index-1-OA der Stärke 4 mit $q+2$ Spalten für ungerades $q\ge7$; mit dem bekannten Fall $q=5$ also für ungerades $q\ge5$. Für Stärke $t\ge4$: höchstens $q+t-3$ Spalten. | Folgerung aus Satz K (C); $q=5$ Literatur (Kounias–Petros, im Repo zitiert), $q=7$, $9$ stimmen mit den Repo-Eingängen überein | $q$ ungerade |
| **Satz V (Einordnung).** Astras Regeln (3), (4) sagen genau, dass die Punkte eines Erzeugers im Viereck der Laguerre-Ebene antiregulär sind. Dann ist jeder Punkt des Vierecks antiregulär. $X_{ij}(P)$ ist die Payne–Thas-Ebene $\pi(p_i,p_j)$, also die gewöhnliche Ableitung einer Schwesterebene. | (b) **bekannt** (Bagchi–Brouwer–Wilbrink 1991, Pun–Wong 2012; §9). Übersetzung (a), (c): Handbeweis (C) aus Astra (3), (4) (B); Rechnung an miquelschen Ebenen $q=3,5,7$ | $q$ ungerade |
| Zyklisches Tripel aus den Daten **eines** Fixpunkts erzwingen ist gleichwertig zu „jede Laguerre-Ebene der Ordnung 11 ist miquelsch“ (offen, §9). | Handbeweis (C) aus Satz V, Nr. 350 (B-r) und Chen–Kaerlein (Literatur, zweite Hand) | $q=11$ |
| Achtpunkt-Zählung: $\binom{m-2}2\le q-1$ für $m$ Punkte ohne drei kollineare und ohne drei konkurrente Sekanten disjunkter Paare. Aus den Daten eines Fixpunkts nicht erzwingbar. Auf einem Kegelschnitt von $PG(2,11)$ sind höchstens 6 Punkte möglich. | Zählung bekannt (Feneux–Neri–Santonastaso, Prop. 2.3), hier selbst geführt; Kegelschnitt Rechnung | jede Ebene; $q=7,11,13$ |
| $HL(q)$: Die Paritätsregel gilt auf den Paarwörtern von $HL(7)$ und ist in $HL(11)$, $HL(19)$ verletzt. | Rechnung | $q=3,7,11,19$ |

„Bekannt“ heißt: steht im Repo oder in der Literatur. Die Literaturprüfung steht in §9: Für Satz K wurde keine Quelle gefunden, Satz V (b) ist bekannt. **Die Priorität von Satz K ist damit nicht gesichert**, die Suche war begrenzt.

**Gegenlese bisher.** Ein frischer Agent derselben Modellfamilie hat §1 bis §3 Schritt für Schritt gelesen und mit einem eigenen Programm geprüft (ohne `check.py` zu benutzen): kein Fehler gefunden, (F3) für beliebige Laguerre-Ebenen ungerader Ordnung neu hergeleitet, Kontrolle bei $q=4$ schlägt wie erwartet fehl. Das ist eigenfamiliär und ersetzt keine Gegenlese durch Dot, Astra oder Gemini.

### 1. Rahmen

$q$ ist ungerade. Eine **Laguerre-Ebene** $\mathfrak L$ der Ordnung $q$ ist ein Index-1-OA der Stärke 3 mit $q+1$ Spalten: Erzeuger sind die Spalten, Punkte die Paare (Spalte, Symbol), Kreise die $q^3$ Zeilen. Zwei Punkte heißen parallel, wenn sie auf demselben Erzeuger liegen. Drei paarweise nicht parallele Punkte liegen auf genau einem Kreis. Zwei verschiedene Kreise haben höchstens zwei gemeinsame Punkte. Sie **berühren** sich, wenn sie genau einen gemeinsamen Punkt haben. Ein **Bogen** ist eine Transversale $K$ der Erzeuger mit höchstens drei Punkten auf jedem Kreis ([Astra](T4_MOONSHOT_ASTRA.md)).

Im Code: $C$ sei ein $(q+2,q^4,q-1)_q$-Code, $s$ eine Koordinate, $b\ne i$ zwei Symbole. Die Schicht $\mathfrak L=\{u:u_s=b\}$ ist eine Laguerre-Ebene, jedes Wort $K$ mit $K_s=i$ ist darin ein Bogen. Satz K braucht nur eine Schicht und **ein** Außenwort.

Drei bekannte Tatsachen werden benutzt.

- **(F1) Berührbüschel.** Für einen Punkt $Y$ ist „gleich oder berührend in $Y$“ eine Äquivalenzrelation auf den Kreisen durch $Y$. Jede Klasse hat $q$ Kreise und überdeckt jeden zu $Y$ nicht parallelen Punkt genau einmal ([Fable, Satz 1](T4_STRUKTUR_FABLE.md); B).
- **(F2) Ein Berührer je Büschel.** Sei $E$ ein Kreis und $Y\notin E$. Jedes Berührbüschel in $Y$ enthält genau einen Kreis, der $E$ berührt. *Beweis.* Die $q$ zu $Y$ nicht parallelen Punkte von $E$ verteilen sich auf die $q$ Kreise des Büschels, jeder Kreis bekommt 0, 1 oder 2. Weil $q$ ungerade ist, bekommt einer genau 1. Es gibt $q(q^2-1)$ Paare ($Y\notin E$, Büschel in $Y$). Andererseits berühren $(q+1)(q-1)$ Kreise $E$, jeder hat $q$ Punkte außerhalb von $E$ und liegt dort in genau einem Büschel. Das sind ebenfalls $q(q^2-1)$. Also genau einer je Büschel. $\square$ (Astra §3, „ungerade Bündelzählung“; B.)
- **(F3) Höchstens zwei gemeinsame Berührer durch $P$.** Seien $P$ ein Punkt und $E\ne E'$ zwei Kreise, die $P$ nicht enthalten. Dann berühren höchstens zwei Kreise durch $P$ beide. Das sind Astras Regeln (3) und (4), angewandt auf $\mathfrak L$ und den Erzeuger $g$ von $P$: Die „Schichten“ dort sind hier die Kreise durch die einzelnen Punkte von $g$ ([Astra §2, §3](T4_ZWEI_SCHICHTEN_ASTRA.md), [Dot A1, A3](T4_GEGENLESE_BUENDEL_DOT.md); B, Nr. 355, 356). Weil die Quelle von Schichten eines Codes spricht, hier der Beweis für eine beliebige Laguerre-Ebene ungerader Ordnung.

  *Beweis.* Für einen Punkt $p\in g$ sei $\mathcal Z_p$ die Menge der Kreise durch $p$. Für zwei Kreise $A,B$, die $p$ nicht enthalten, zählt $\sum_{C\in\mathcal Z_p}\lvert C\cap A\rvert\,\lvert C\cap B\rvert$ die Tripel $(C,u,v)$ mit $u\in A$, $v\in B$ außerhalb von $g$ und $u,v\in C$. Das sind $q$ für $u=v$, keines für $u\ne v$ parallel, sonst eines. Die Summe ist $q\lvert A\cap B\setminus g\rvert+q(q-1)$. Die Zahl $z_p(A,B)$ der Kreise durch $p$, die $A$ und $B$ berühren, ist modulo 2 gleich dieser Summe, also

  $$z_p(A,B)\equiv\lvert A\cap B\setminus g\rvert\pmod 2. \tag{$*$}$$

  *Regel (3).* Seien $p\ne p'$ auf $g$ und $A\ne B$ in $\mathcal Z_{p'}$. Berühren sich $A,B$ in $p'$, so ist $z_p=0$, denn jeder Kreis durch $p$ berührt nach (F2) genau einen Kreis jedes Büschels in $p'$. Sonst haben $A,B$ genau einen gemeinsamen Punkt außerhalb von $g$, und $z_p$ ist ungerade. Für festes $A$ ist $\sum_{B\ne A}z_p(A,B)=q(q-1)$: $A$ hat $q$ Berührer durch $p$ (F2), jeder berührt $q-1$ weitere Kreise durch $p'$. Es gibt $q^2-q$ Kreise $B$ außerhalb des Büschels von $A$. Also ist dort $z_p=1$.

  *Regel (4).* Seien $p,p',p''$ verschiedene Punkte von $g$, $A\in\mathcal Z_{p'}$, und $B$ durchlaufe $\mathcal Z_{p''}$. Dann ist $\sum_Bz_p(A,B)=q\cdot q$. Nach $(*)$ ist $z_p$ genau dann ungerade, wenn $B$ den Kreis $A$ berührt, das sind $q$ Kreise (F2). Weiter ist $\sum_Bz_p(A,B)^2$ die Zahl der Tripel $(C,C',B)$ mit $C,C'\in\mathcal Z_p$ Berührer von $A$ und $B\in\mathcal Z_{p''}$ Berührer von beiden. Für $C=C'$ sind das $q\cdot q$. Für $C\ne C'$ liegen $C,C'$ in verschiedenen Büscheln in $p$, nach Regel (3) mit vertauschten Rollen gibt es genau ein $B$: $q(q-1)$. Zusammen $2q^2-q$. Also ist $\sum_B\bigl(z^2-2z+[z\text{ ungerade}]\bigr)=0$. Jeder Summand ist $\ge0$ und nur für $z\in\{0,1,2\}$ gleich null.

  Treffen $E,E'$ den Erzeuger $g$ im selben Punkt, so gibt Regel (3) höchstens einen gemeinsamen Berührer durch $P$, sonst gibt Regel (4) höchstens zwei. $\square$

Dazu der Satz von Qvist: In einer projektiven Ebene ungerader Ordnung liegt jeder Punkt außerhalb eines Ovals auf genau 0 oder 2 Tangenten.

### 2. Drei Lemmata

Durchweg sei $P$ ein Punkt von $\mathfrak L$ auf dem Erzeuger $g$, $\mathcal Z$ die Menge der $q^2$ Kreise durch $P$ und $\mathcal E$ die Menge der $q^3-q^2$ übrigen Kreise.

**Lemma V (Zählungen an $P$).**

- (a) Jeder Kreis $C\in\mathcal Z$ wird von genau $q(q-1)$ Kreisen aus $\mathcal E$ berührt.
- (b) Haben $C\ne C'\in\mathcal Z$ einen zweiten gemeinsamen Punkt $w$, so berühren genau $q-1$ Kreise aus $\mathcal E$ beide.
- (c) Haben $C_1,C_2,C_3\in\mathcal Z$ paarweise einen zweiten gemeinsamen Punkt, aber keinen zweiten Punkt zu dritt, so berührt genau ein Kreis aus $\mathcal E$ alle drei.
- (d) Sei $C\in\mathcal Z$ und $u\notin g$ ein Punkt. Genau $q-1$ Kreise aus $\mathcal E$ gehen durch $u$ und berühren $C$.

*Beweis.* (a) $C$ hat $q$ Punkte $Y\ne P$. Das Büschel von $C$ in $Y$ enthält $q-1$ weitere Kreise (F1). Keiner enthält $P$, sonst träfe er $C$ in $Y$ und $P$. Berührer in $P$ liegen in $\mathcal Z$.

(b) Sei $Y\in C$, $Y\ne P,w$. Dann ist $Y\notin C'$. Nach (F2) berührt genau ein Kreis $D$ des Büschels von $C$ in $Y$ den Kreis $C'$. Es ist $D\ne C$ und $P\notin D$. Umgekehrt berührt jeder gemeinsame Berührer aus $\mathcal E$ den Kreis $C$ in einem Punkt $Y\ne P$. Wäre $Y=w$, so berührte er auch $C'$ in $w$, und nach (F1) berührten sich $C$ und $C'$ in $w$. Die $q-1$ Punkte $Y$ geben $q-1$ verschiedene Kreise.

(c) Sei $w$ der zweite Punkt von $C_1\cap C_2$ und $S$ die Menge der $q-1$ Kreise aus (b). Sei $\mathfrak b$ das Berührbüschel von $C_3$ in $P$. Es enthält weder $C_1$ noch $C_2$, denn beide treffen $C_3$ ein zweites Mal.

- Jedes $E\in S$ berührt genau einen Kreis von $\mathfrak b$ (F2, denn $P\notin E$).
- Zwei verschiedene $E,E'\in S$ berühren nie denselben Kreis $D\in\mathfrak b$. Sonst berührten die drei verschiedenen Kreise $C_1,C_2,D$ durch $P$ beide, gegen (F3).
- Der Punkt $w$ liegt auf genau einem Kreis $D_w\in\mathfrak b$ (F1), und $D_w\ne C_1,C_2$. Kein $E\in S$ berührt $D_w$. Denn zunächst ist $w\notin E$, sonst berührte $E$ beide Kreise $C_1,C_2$ in $w$, und nach (F1) berührten sich $C_1,C_2$ in $w$. In der Ableitung bei $P$ bilden die $q$ Punkte von $E$ außerhalb von $g$ mit dem Fernpunkt der Erzeuger ein Oval, weil jeder Kreis durch $P$ den Kreis $E$ höchstens zweimal trifft. $C_1,C_2,D_w$ wären drei Tangenten durch den Punkt $w$ außerhalb des Ovals, gegen Qvist.

Also bildet „berührter Kreis“ die Menge $S$ injektiv in $\mathfrak b\setminus\{D_w\}$ ab. Beide Mengen haben $q-1$ Elemente. Nach Voraussetzung ist $C_3\ne D_w$. Also berührt genau ein $E\in S$ den Kreis $C_3$.

(d) Ist $u\in C$, so sind es die $q-1$ übrigen Kreise des Büschels von $C$ in $u$. Ist $u\notin C$, so hat $C$ genau $q$ zu $u$ nicht parallele Punkte $v$, darunter $P$. Durch $u$ geht je genau ein Kreis des Büschels von $C$ in $v$ (F1). Das sind alle Berührer von $C$ durch $u$. Der zu $v=P$ enthält $P$, die übrigen $q-1$ nicht. $\square$

**Lemma T (Tangenten eines Bogens).** Sei $K$ ein $(q+1)$-Bogen, $P\in K$ und $K_O=K\setminus\{P\}$.

- (a) Jeder Kreis aus $\mathcal Z$ trifft $K_O$ in höchstens zwei Punkten. Zu jedem $u\in K_O$ gibt es genau einen Kreis $\tau_u\in\mathcal Z$ mit $\tau_u\cap K_O=\{u\}$. Sei $T=\{\tau_u\}$, also $\lvert T\rvert=q$.
- (b) Zwei verschiedene Kreise aus $T$ haben einen zweiten gemeinsamen Punkt. Keine drei haben einen zweiten Punkt gemeinsam.

*Beweis.* (a) Ein Kreis durch $P$ hat mit $K$ höchstens drei Punkte gemeinsam. Durch $P$ und $u$ gehen $q$ Kreise. Jeder weitere Punkt $u'\in K_O$ bestimmt einen davon, und verschiedene $u'$ verschiedene, sonst lägen vier Bogenpunkte auf einem Kreis. Es bleibt genau einer. (b) In der Ableitung bei $P$ sind die Punkte außerhalb von $g$ die affinen Punkte, die Kreise aus $\mathcal Z$ und die Erzeuger die Geraden. $K_O$ und der Fernpunkt $V$ der Erzeuger bilden ein Oval mit der Ferngeraden als Tangente in $V$, und $T$ sind seine affinen Tangenten ([Astra A](T4_MOONSHOT_ASTRA.md)). Qvist für die Fernpunkte $\ne V$ gibt: keine zwei Kreise aus $T$ sind parallel. Qvist für affine Punkte gibt: keine drei gehen durch einen Punkt. $\square$

Für $E\in\mathcal E$ setze

$$
k(E)=\lvert E\cap K\rvert=\lvert E\cap K_O\rvert\in\{0,1,2,3\},\qquad t(E)=\#\{C\in T:\ C\text{ berührt }E\}.
$$

**Lemma P (Parität).** Für jedes $E\in\mathcal E$ ist $t(E)\equiv k(E)\pmod 2$.

*Beweis.* Für $C\in\mathcal Z$ sind $a_C=\lvert C\cap K_O\rvert$ und $b_C=\lvert C\cap E\rvert$ in $\{0,1,2\}$. Es ist $C\in T$ genau für $a_C=1$, und $C$ berührt $E$ genau für $b_C=1$. Also ist $t(E)\equiv\sum_{C\in\mathcal Z}a_Cb_C\pmod 2$. Die Summe zählt Tripel $(C,u,v)$ mit $u\in K_O$, $v\in E$ und $u,v\in C$. Der Punkt von $E$ auf $g$ ist nicht $P$ und liegt auf keinem Kreis durch $P$. Für die übrigen $q$ Punkte $v$ von $E$ gilt: Ist $v=u$, so gibt es $q$ Kreise durch $P$ und $u$. Ist $v\ne u$ parallel zu $u$, keinen. Sonst genau einen. Für festes $u$ sind das $q\,[u\in E]+(q-1)$. Die Summe ist $q\,k(E)+q(q-1)\equiv k(E)$. $\square$

### 3. Satz K

**Satz K.** Sei $q$ ungerade und $\mathfrak L$ eine Laguerre-Ebene der Ordnung $q$ mit einem $(q+1)$-Bogen. Dann ist $q\le5$.

*Beweis.* Sei $K$ der Bogen, $P\in K$, und $T$, $k$, $t$ wie oben. Alle Summen laufen über $E\in\mathcal E$.

**Schritt 1: Momente von $k$.** Durch einen Punkt von $K_O$ gehen $q^2$ Kreise, davon $q$ durch $P$. Durch zwei Punkte von $K_O$ gehen $q$ Kreise, davon einer durch $P$. Durch drei Punkte von $K_O$ geht ein Kreis, und er enthält $P$ nicht. Also

$$
\sum k=q^2(q-1),\qquad \sum\binom k2=\binom q2(q-1),\qquad \sum\binom k3=\binom q3 .
$$

Mit $n_j=\#\{E:k(E)=j\}$ folgt $n_3=\binom q3$, $n_2=\binom q2$, $n_1=q^2(q-1)/2$. Die Zahl der $E$ mit ungeradem $k$ ist $n_1+n_3=q(q-1)(2q-1)/3$.

**Schritt 2: Momente von $t$.** Nach Lemma V (a), (b), (c) und Lemma T (b) ist

$$
\sum t=q\cdot q(q-1),\qquad \sum\binom t2=\binom q2(q-1),\qquad \sum\binom t3=\binom q3 .
$$

Das sind dieselben Werte wie in Schritt 1.

**Schritt 3: $t\le3$.** Für ganze $t\ge0$ sei $f(t)=[t\text{ ungerade}]-t+2\binom t2-4\binom t3$. Es ist $f(0)=f(1)=f(2)=f(3)=0$, und für $t\ge4$ ist $f(t)=[t\text{ ungerade}]-t(t-2)(2t-5)/3<0$. Nach Lemma P ist die Zahl der $E$ mit ungeradem $t$ gleich $n_1+n_3$. Also

$$
\sum f(t)=\frac{q(q-1)(2q-1)}3-q^2(q-1)+q(q-1)^2-\frac{2q(q-1)(q-2)}3=0 .
$$

Jeder Summand ist $\le0$. Also ist $t(E)\le3$ für alle $E$, und $t$ hat dieselbe Verteilung wie $k$: $m_3=\binom q3$, $m_2=\binom q2$, $m_1=q^2(q-1)/2$.

**Schritt 4: Kovarianz.** $\sum t\,k$ zählt Tripel $(C,u,E)$ mit $C\in T$, $u\in K_O\cap E$, $E$ berührt $C$. Nach Lemma V (d) gibt es zu jedem $C$ und jedem $u$ genau $q-1$ solche $E$. Also

$$
\sum t\,k=q\cdot q\cdot(q-1)=q^2(q-1).
$$

**Schritt 5: Schluss.** Aus den Schritten 1, 2, 4 folgt

$$
\sum(t-k)^2=2\Bigl(q^2(q-1)+q(q-1)^2\Bigr)-2q^2(q-1)=2q(q-1)^2 .
$$

Nach Schritt 3 und Lemma P ist $(t-k)^2\in\{0,4\}$, und $t\ne k$ ist nur möglich, wenn $k\ge2$ oder $t\ge2$ ist. Die Zahl der $E$ mit $k\ge2$ ist $n_2+n_3=\binom{q+1}3$, ebenso für $t$. Also

$$
2q(q-1)^2\ \le\ 4\cdot2\binom{q+1}3=\frac43\,q(q-1)(q+1),
$$

das heißt $3(q-1)\le2(q+1)$, also $q\le5$. $\square$

**Die Kreuzregel in der Sprache der Zweiertreffer-Ebenen.** Im Code sei $P=(g,a)$, $R=(s,b)$, $K$ ein Wort mit $K_g=a$, $K_s=i\ne b$ und $E$ ein Wort mit $E_s=b$, $E_g=a'\ne a$. Der Zweierschnitt $Z$ der Wörter durch $P$ und $R$ ist $\mathcal Z$. Die Menge $T$ ist die Gerade von $K$ in Astras Ebene $X_{bi}(P)$. Die Menge der Kreise aus $\mathcal Z$, die $E$ berühren, ist die Gerade von $E$ in der Ebene $X_{aa'}(R)$ am zweiten Fixpunkt, gebildet mit den Schichten der Koordinate $g$. Beide Geraden sind Teilmengen von $Z$. Die Kreuzregel sagt: Sie haben $t\in\{0,1,2,3\}$ gemeinsame Punkte, $t\equiv\lvert\operatorname{agr}(K,E)\rvert\pmod 2$, und $t$ ist über alle $E$ unkorreliert mit $\lvert\operatorname{agr}(K,E)\rvert$. Das ist Dots Vorschlag (2). Innerhalb **eines** Fixpunkts lautet die entsprechende Regel (4), dort sind beide Zahlen höchstens 2 und es entsteht kein Widerspruch.

**Warum die Zählung trägt (Einschätzung).** $k$ nimmt die Werte $0,1,2,3$ mit Anteilen von etwa $\tfrac13,\tfrac12,0,\tfrac16$ an, $t$ ebenso. Bei gleicher Parität sind die geraden Fälle fast immer $(0,0)$. Die ungeraden Fälle allein erzwingen dann $\sum tk\ge\tfrac43\lvert\mathcal E\rvert$ für große $q$. Die Berührzählung gibt aber genau $\lvert\mathcal E\rvert$.

**Grenzfälle.**

- $q=3$: $n=(5,9,3,1)$, verlangt ist $\sum tk=18$. Am Code $\{x\in\mathbb Z_3^5:\sum x=0\}$ ist die gemeinsame Verteilung in allen 3 240 Fällen $(k,t)$: $(0,0)$ zweimal, $(0,2)$ und $(2,0)$ je dreimal, $(1,1)$ neunmal, $(3,3)$ einmal (Rechnung).
- $q=5$: Gleichheit. Jedes $E$ mit $k=3$ hat $t=1$, jedes mit $k=2$ hat $t=0$, und umgekehrt. Satz K schließt $q=5$ nicht aus. Der Fall ist bekannt (Kounias–Petros 1975 nach [LITERATURE_CHECK_CAN_QPLUS2](../LITERATURE_CHECK_CAN_QPLUS2.md); Ebenen der Ordnung 5 sind desarguessch, dann Bisi–Rinaldi).
- $q\ge7$: Widerspruch. Bei $q=7$ ist $\sum tk=294$ verlangt, bei gleichen Rändern und gleicher Parität aber mindestens 322. Bei $q=11$: 1 210 gegen mindestens 1 430.
- Gerades $q$: nicht erfasst. (F2), Qvist und Lemma P benutzen ungerades $q$.

### 4. Folgerungen (aus Satz K, C)

1. **Kein Außenwort.** Für ungerades $q\ge7$ hat keine Laguerre-Ebene der Ordnung $q$ einen $(q+1)$-Bogen, ob miquelsch oder nicht. Für miquelsche Ebenen ist das Bisi–Rinaldi, Prop. 2 (dort mit Segre). Für $q=7$ und $q=9$ stimmt es mit den Repo-Eingängen überein ([Zwei Erzeuger](T4_ZWEI_ERZEUGER_ASTRA.md), [Nr. 317](LITERATURWACHE_317_DOT.md)).
2. **Kein Code.** Für ungerades $q\ge5$ gibt es kein Index-1-OA der Stärke 4 mit $q+2$ Spalten über $q$ Symbolen, also keinen $(q+2,q^4,q-1)_q$-Code ($q=5$ aus der Literatur). Zwei kompatible Schichten gibt es dann erst recht nicht, die Ebenen $X_{ij}$ aus Nr. 355 existieren für $q\ge7$ nicht.
3. **Bush um eins verbessert.** Fixieren von $t-4$ Spalten gibt: Ein Index-1-OA der Stärke $t\ge4$ über ungeradem $q\ge5$ hat höchstens $q+t-3$ Spalten. Für $t=4$ ist das die Schranke $q+1$ der MDS-Vermutung, ohne Linearität.
4. **Untergrenzen.** $CAN(t,k,q)\ge q^t+1$ für ungerades $q\ge5$, $t\ge4$, $k\ge q+t-2$.

Keine dieser Folgerungen ist eingetragen. Sie hängen an der Gegenlese von Satz K.

### 5. Einordnung der Zweiertreffer-Ebene

Die Frage war, welche feldfreie Struktur die Kopplung in $X_{ij}$ erzwingt. Die Antwort an **einem** Fixpunkt ist ein bekanntes Objekt.

**Das Viereck.** Zu einer Laguerre-Ebene $\mathfrak L$ ungerader Ordnung $q$ gehört das verallgemeinerte Viereck $\mathcal Q(\mathfrak L)$ der Ordnung $(q,q)$: Punkte sind ein Symbol $x_\infty$, die Punkte und die Kreise von $\mathfrak L$. Geraden sind die Erzeuger (mit $x_\infty$) und die Berührbüschel (mit ihrem Punkt). Kollinear heißt: parallel, inzident oder berührend. Das Viereckaxiom ist (F1) mit (F2). $x_\infty$ ist antiregulär, das heißt jede Triade durch $x_\infty$ hat 0 oder 2 Zentren (Payne–Thas; zur Fundstelle §9).

**Satz V.** Sei $\mathfrak L$ eine Laguerre-Ebene ungerader Ordnung.

- (a) Die Regeln (3) und (4) von Astra für die Kreise durch die Punkte eines Erzeugers $g$ sind gleichwertig dazu, dass jeder Punkt von $g$ in $\mathcal Q(\mathfrak L)$ antiregulär ist. Die Summenregel (5) ist das Viereckaxiom $\lvert\{y,z\}^\perp\rvert=q+1$.
- (b) Jeder Punkt von $\mathcal Q(\mathfrak L)$ ist antiregulär (bekannt, Bagchi–Brouwer–Wilbrink 1991; der Beweis unten ist nur der Übersicht halber da).
- (c) Für zwei Punkte $p_i\ne p_j$ von $g$ ist die Zweiertreffer-Ebene der Kreise durch $p_i$ gegen die Kreise durch $p_j$ die Ebene $\pi(p_i,p_j)$ von Payne–Thas: Punkte sind die zu $p_i$ kollinearen Punkte außerhalb von $g$, Geraden die Spuren $\{p_i,D\}^\perp\setminus\{p_j\}$ für $D$ kollinear zu $p_j$ und die Geraden durch $p_i$.

*Beweis.* (a) Sei $p\in g$. Punkte, die nicht kollinear zu $p$ sind, sind Punkte $u\notin g$ und Kreise, die $p$ nicht enthalten. Triade $(p,u,u')$: Zentren sind $x_\infty$ und der Kreis durch $p,u,u'$. Triade $(p,u,D)$ mit $u\notin D$: Zentren sind die Kreise durch $p$ und $u$, die $D$ berühren, nach Qvist in der Ableitung bei $p$ sind es 0 oder 2. Triade $(p,D,E)$ mit $D,E$ nicht berührend: Treffen $D,E$ den Erzeuger $g$ im selben Punkt, so ist dieser ein Zentrum, und nach (3) kommt genau ein Kreis durch $p$ dazu. Sonst sind die Zentren die Kreise durch $p$, die beide berühren, nach (4) sind es 0 oder 2. Umgekehrt liest man (3) und (4) aus den Triaden ab. Zu (5): Zwei Kreise mit $h$ gemeinsamen Punkten haben $q+1-h$ gemeinsame Berührer (Astra, Beweis von Satz 4).

(b) Sei $p\in g$. Weil $p$ antiregulär ist, bilden die zu $p$ kollinearen Punkte $\ne p$ mit den nicht kollinearen Punkten als Kreisen wieder eine Laguerre-Ebene $\mathfrak L_p$ der Ordnung $q$ (Payne–Thas; hier: Astra, Satz 3, „Wechsel des Punktmodells“). Zwei ihrer Kreise $y,z$ berühren sich genau dann, wenn sie in $\mathcal Q$ kollinear sind: Sind sie kollinear, so liegt auf ihrer Geraden genau ein zu $p$ kollinearer Punkt. Sind sie es nicht, so hat die Triade $(p,y,z)$ 0 oder 2 Zentren. Also ist $\mathcal Q(\mathfrak L_p)=\mathcal Q(\mathfrak L)$ mit $p$ in der Rolle von $x_\infty$. Nach (a), angewandt auf $\mathfrak L_p$, ist jeder zu $p$ kollineare Punkt antiregulär. Jeder Punkt des Vierecks ist zu einem Punkt eines Erzeugers kollinear.

(c) Die zu $p_i$ kollinearen Punkte außerhalb von $g$ sind die Kreise durch $p_i$. Für einen Kreis $D$ durch $p_j$ besteht $\{p_i,D\}^\perp$ aus $p_j$ und den Kreisen durch $p_i$, die $D$ berühren. Das ist die Spalte von $D$ in $X_{ij}$. $\square$

**Lesart.** Die Ebenen $\mathfrak L_p$ nenne ich Schwesterebenen (der Name stammt von Schroth, dort für topologische Ebenen). $X_{ij}(P)$ ist die gewöhnliche Ableitung der Schwesterebene der Schicht $\{u:u_g=a\}$ zum Punkt $(s,i)$, abgeleitet in $(s,j)$. Im Code ist $X_{ij}(P)$ also keine zweite, unabhängige Ebenenfamilie. Die Daten eines Fixpunkts mit allen $q$ Schichten sind genau ein Viereck der Ordnung $q$ mit lauter antiregulären Punkten, nicht mehr. Die Nebeninzidenz $N_i$ und die Regeln (4), (5) sind darin enthalten. Für einen vollen Code folgt Nr. 355 damit auch aus Chen–Kaerlein, angewandt auf die Schwesterebene. Astras Beweis braucht dagegen nur zwei Schichten.

**Zwei Schichten an einem Punkt.** Dann hat man drei Mengen mit je $q^2$ Elementen in $q$ Klassen: die Punkte $U$ außerhalb von $g$, die Kreise $\mathcal C_i$, $\mathcal C_j$ durch $P$. Die drei Inzidenzen $N_i$, $N_j$, $X_{ij}$ erfüllen (3), und nach (4) ist jede das Muster der Einsen im Produkt der beiden anderen. Die Voraussetzungen sind symmetrisch in den drei Mengen. Astras Fourier-Schritt (§3a) überträgt „desarguessch“ von einer der drei Ebenen auf die nächste. Also sind $X_{ij}$, die Ableitung von $L_i$ und die von $L_j$ bei $P$ zugleich desarguessch oder zugleich nicht (C, Rollentausch in einem gegengelesenen Beweis). Im Vierecksbild sind die drei Mengen die Nachbarschaften dreier Punkte einer Geraden.

### 6. Die beiden Kandidaten

#### 6.1 Zyklisches Richtungstripel in $X_{ij}$

**In Kreis-Sprache.** Die Parallelklassen von $X_{ij}(P)$ sind die Klasse $W$ der $i$-Bündel und für jedes $j$-Bündel $\beta$ die Klasse seiner $q$ Kreise. Ein Tripel $(W,\beta,\beta')$ ist zyklisch, wenn das lateinische Quadrat

$$
(D,D')\ \mapsto\ \text{Bündel des einzigen Kreises von }L_i\text{ durch }P\text{, der }D\text{ und }D'\text{ je genau einmal sonst trifft}\qquad(D\in\beta,\ D'\in\beta')
$$

zu $\mathbb Z_{11}$ isotop ist. Bei $(\beta,\beta',\beta'')$ tritt an die Stelle des Bündels der Kreis aus $\beta''$, der diesen gemeinsamen Berührer berührt. In der Ableitung von $L_i$ bei $P$ sind $D,D'$ zwei Ovale mit gemeinsamer Tangente in $V$ und einem gemeinsamen affinen Punkt, und der Eintrag ist die Richtung ihrer zweiten gemeinsamen Tangente. Zyklisch heißt Thomsen-Schließung für diese Tangentenrichtungen.

**Warum es an einem Fixpunkt nicht greift.** Nach Satz V ist $X_{ij}(P)$ eine Ableitung einer Laguerre-Ebene der Ordnung 11, und jede Laguerre-Ebene ist ihre eigene Schwester zum Punkt $x_\infty$. Eine Aussage „die Daten eines Fixpunkts erzwingen ein zyklisches Tripel in $X_{ij}$“ wäre also ein Satz über alle Laguerre-Ebenen der Ordnung 11. Mit Nr. 350 und Chen–Kaerlein wäre er gleichwertig zu „jede Laguerre-Ebene der Ordnung 11 ist miquelsch“:

- Ein zyklisches Tripel macht die Ableitung desarguessch (Nr. 350), also die Schwester und damit das Viereck klassisch, also $\mathfrak L$ miquelsch.
- Umgekehrt haben miquelsche Ebenen desarguessche Ableitungen und damit zyklische Tripel.

Das ist die Klassifikationsfrage der Ordnung 11, ohne Abkürzung über $N_i$. Ein lokales Modell ohne zyklisches Tripel wäre eine nicht miquelsche Laguerre-Ebene der Ordnung 11. Ich kenne keine, und für zwei Schichten bräuchte man eine nichtdesarguessche Ebene der Ordnung 11 (§5). Der Kandidat scheitert also nicht an einem Gegenmodell, er ist an einem Fixpunkt so schwer wie das bekannte offene Problem. Mit zwei Fixpunkten ist die Kreuzregel die zusätzliche Information, und sie reicht ohne Nr. 350.

#### 6.2 Achtpunkt-Zählung

**Die Zählung (Handbeweis; Feneux–Neri–Santonastaso, Prop. 2.3).** Seien $m$ Punkte einer projektiven Ebene der Ordnung $q$ gegeben, keine drei kollinear, keine drei Sekanten paarweise disjunkter Paare durch einen Punkt. Eine Sekante hat $q-1$ Punkte außerhalb der Menge. Die $\binom{m-2}2$ zu ihr disjunkten Sekanten treffen sie dort in verschiedenen Punkten. Also $\binom{m-2}2\le q-1$. Für $m=8$ ist $q\ge16$. Für $q=11$ ist $m\le7$.

**In Kreis-Sprache.** In der Ableitung von $L_i$ bei $P$: acht Punkte außerhalb des Erzeugers von $P$, keine drei auf einem Kreis von $L_i$ durch $P$. Für je drei disjunkte Paare dürfen die drei Kreise durch $P$ und je ein Paar weder einen zweiten gemeinsamen Punkt haben noch im selben Bündel liegen. In $X_{ij}(P)$: acht Kreise von $L_i$ durch $P$, keine drei mit gemeinsamem Berührer aus $L_j$ durch $P$ oder im selben Bündel, und für drei disjunkte Paare haben die drei gemeinsamen Berührer keinen gemeinsamen Berührer in $L_i$.

**Warum es nicht greift.**

1. Die Zählung ist ein Satz über jede Ebene der Ordnung 11. Ein Widerspruch entstünde nur, wenn die Kopplung acht solche Punkte **erzwingt**. Im lokalen Modell sind alle drei Ebenen $PG(2,11)$, dort gibt es keine. Aus den Daten eines Fixpunkts ist die Konfiguration also nicht erzwingbar.
2. Die Kopplung liefert Schranken nach oben für Treffer von Kreisen. Die Bögen, die sie in den Ebenen bereitstellt, sind Ovale (Kreise anderer Schichten, Spalten von $N_i$). Auf einem Oval ungerader Ordnung liegt jeder Punkt außerhalb auf mindestens $(q-1)/2$ Sekanten. Das ist das Gegenteil der verlangten Lage.
3. Rechnung: Auf einem Kegelschnitt von $PG(2,11)$ haben 660 der 924 Sechsermengen drei konkurrente disjunkte Sehnen. Es gibt 264 Sechsermengen ohne solche und keine Siebenermenge. Bei $q=7$ und $q=13$ hat jede Sechsermenge drei konkurrente disjunkte Sehnen.

Die Bedingung von Brakensiek–Gopi–Makam ist eine Generizitätsbedingung. Ich sehe in der Kopplung keine Quelle für Generizität.

### 7. Positivkontrollen

Verlangt war: Jede Obstruktion muss an den lokalen Modellen scheitern oder die globale Bedingung benutzen.

- **Lokales Modell (Astra §4), gleich miquelsche Ebene.** Die Lemmata V, P und die Kovarianzzählung in Schritt 4 brauchen nur, dass $K_O$ in der Ableitung bei $P$ ein Oval ist. Sie gelten im Modell für jede Parabel als $K_O$ (Rechnung, $q\le13$). Dort ist $K_O$ aber selbst der affine Teil eines Kreises $E_0\in\mathcal E$ mit $k(E_0)=t(E_0)=q$. Der Widerspruch braucht Schritt 1, also dass $K$ ein Bogen ist: Jedes Tripel von $K_O$ liegt auf einem eigenen Kreis, kein Kreis trägt vier Punkte. Das ist die globale Bedingung. Im Modell gibt es kein solches $K$ (Bisi–Rinaldi).
- **$HL(q)$ (Fable, Satz 3).** $HL(q)$ enthält nur Paarwörter, also $T$ und die Kreise mit $k=2$. Satz K benutzt die Tripelkreise ($n_3=\binom q3$) und die ganze Schicht. Auf den Paarwörtern verlangt die Kreuzregel $t\in\{0,2\}$. $HL(7)$ erfüllt das ($t=0$: 1 008, $t=2$: 8 064 Fälle), $HL(11)$ und $HL(19)$ verletzen es (bei 11: 26 400 Fälle mit ungeradem $t$, 66 000 mit $t>3$). Das ist kein neuer Befund über $HL$, denn $HL(q)$ verletzt für $q\ge7$ schon D. Es zeigt, dass die Kreuzregel über B, H, P2 hinausgeht und disjunkte Paare benutzt, wie in [Fable, §5](T4_STRUKTUR_FABLE.md) verlangt.
- **$q=3$.** Der Code existiert, und Satz K lässt ihn zu. Alle Schritte sind dort an allen Schichten, Außenwörtern und Fixpunkten gerechnet.

Was fehlt: eine Kontrolle des Schlusses selbst an einem Objekt mit $q\ge5$. Es gibt keines. Der Schluss in Schritt 5 ist Arithmetik und für alle ungeraden $q\le99$ nachgerechnet.

### 8. Rechnungen und Reproduktion

```sh
cd scripts/fernziel/t4_x_ebene
sha256sum -c SHA256SUMS
./run_all.sh > /tmp/t4-x-repro.txt && diff -u output.txt /tmp/t4-x-repro.txt
```

- [`check.py`](../../scripts/fernziel/t4_x_ebene/check.py), nur Standardbibliothek.
  - Teil A: Code $\{x\in\mathbb Z_3^5:\sum x=0\}$, 15 Schichten, je 54 Außenwörter, je 4 Fixpunkte. Geprüft: $t\le3$, Parität, alle Momente aus den Schritten 1, 2, 4, die Zahl der $E$ mit $t\ne k$.
  - Teil B: miquelsche Ebenen für $q=3,5,7,11,13$ mit drei Parabeln als $K_O$: Lemma P, Lemma V (a) bis (d) über die Momente, dazu (b) und (c) für Paare und Tripel von Geraden (vollständig für $q\le7$, Stichprobe darüber). Für $q\le7$: Viereck, alle Punkte antiregulär, $\pi(p_i,p_j)$ ist affine Ebene.
  - Teil C: Momente, $f$-Identität und kleinste mögliche $\sum tk$ für ungerade $q\le99$.
  - Teil D: Achtpunkt-Bedingung auf Kegelschnitten für $q=7,11,13$.
- [`hl_parity.py`](../../scripts/fernziel/t4_x_ebene/hl_parity.py): Kreuzregel auf den Paarwörtern von $HL(q)$, benutzt `mp_model.HL` aus [`t4_struktur`](../../scripts/fernziel/t4_struktur/mp_model.py).
- [`gegenlese/`](../../scripts/fernziel/t4_x_ebene/gegenlese/): Zweitprogramm der eigenfamiliären Gegenlese (`ref.py`, `extra.py`, NumPy), ohne Kenntnis von `check.py` geschrieben, Aufruf `gegenlese/run.sh`. Es prüft (F1), (F2), (F3) und Lemma V (a) bis (d) direkt, nicht über Momente: an allen Punkten der miquelschen Ebenen für $q=5,7,9$ (mit $\mathbb F_9$), (F3) an allen Punkten für $q=11$ (96,5 Mio. Kreispaare), Lemma V an einem Punkt für $q=11,13$. Dazu alle $(q-1)q^2$ Parabeln als $K_O$ für $q\le11$ und Teil A am Code für $q=3$. Negativkontrolle $q=4$: (F2) scheitert in allen 3 840 Fällen, (F3) zeigt 4 gemeinsame Berührer. Keine Abweichung, [Ausgabe](../../scripts/fernziel/t4_x_ebene/gegenlese/output.txt). Laufzeit 66 s.

Lauf T4-X-EBENE, 22.12.2026. Ziel: Index-1-OA der Stärke 4 mit $q+2$ Spalten, hier Prüfung von Identitäten, kein Suchlauf. Deterministisch, kein Seed. Python 3.13.18, Intel Xeon 2,10 GHz, 4 Kerne, ein Thread. Laufzeit `check.py` 19 s, `hl_parity.py` 63 s. Keine Moves, kein Bestwert. Belegart: Rechnung mit zwei getrennt geschriebenen Programmen derselben Modellfamilie (B-r) für die Lemmata, Handbeweis ohne fremde Gegenlese (C) für Satz K. Der zweite Lauf desselben Programms ist keine unabhängige Prüfung.

Nicht gerechnet: irgendeine Aussage an einer nicht miquelschen Laguerre-Ebene ungerader Ordnung (es ist keine bekannt) oder an einem Bogen für $q\ge5$ (es gibt keinen bekannten).

### 9. Literatur

| Quelle | benutzt für | Lesestand |
|---|---|---|
| B. Qvist 1952 | 0 oder 2 Tangenten | Standardsatz, wie in [Fable §8](T4_STRUKTUR_FABLE.md) |
| S. E. Payne, J. A. Thas, *Generalized quadrangles with symmetry*, Simon Stevin 49 (1975/76); *Finite Generalized Quadrangles* (1984) | Viereck einer Laguerre-Ebene ungerader Ordnung, antireguläre Punkte, Ebene $\pi(x,y)$ | zbMATH-Referat (Zbl 0328.50017) über Hilfsagent; Buch nicht zugänglich, Nummern 1.3.2 und 5.2.7 aus dem Gedächtnis, **ungeprüft** |
| F. Mazzocca 1974; Payne–Thas | $\mathcal S\cong Q(4,s)$ genau dann, wenn eine Ebene $\pi(x,y)$ zu einem antiregulären $x$ desarguessch ist | Zitat in Pun–Wong, nur Suchausschnitt; zweite Hand |
| B. Bagchi, A. E. Brouwer, H. A. Wilbrink, Geom. Dedicata 39 (1991) 339–355; S. Pun, P. Wong, Des. Codes Cryptogr. 64 (2012) 255–263 | Satz V (b): ein antiregulärer Punkt gibt lauter antireguläre Punkte (Vierecke ungerader Ordnung $(s,s)$) | Abstract bzw. Referat über Hilfsagent, nicht selbst gelesen |
| A. E. Schroth, *Sisterhoods of flat Laguerre planes*, Geom. Dedicata 58 (1995) | Name „Schwester“; dort nur topologische Ebenen | Referat über Hilfsagent |
| Y. Chen, G. Kaerlein, Geom. Dedicata 2 (1973) | desarguessche Ableitung gibt miquelsche Ebene | zweite Hand, wie in [Dot C](T4_GEGENLESE_BUENDEL_DOT.md) |
| C. Bisi, G. Rinaldi, Pure Math. Appl. 11 (2000) | kein $(q+1)$-Bogen in miquelschen Ebenen ungerader Ordnung $\ge5$; Vergleich mit Satz K | zweite Hand, wie in [Astra](T4_MOONSHOT_ASTRA.md) |
| J. Brakensiek, S. Gopi, V. Makam, arXiv 2107.10822, IEEE Trans. Inf. Theory 68 (2022) | MDS(3)-Bedingung | nicht geöffnet; nach Feneux–Neri–Santonastaso, Lemma 2.2 |
| Feneux, Neri, Santonastaso, *Explicit higher order MDS codes of dimension three in every characteristic*, arXiv 2612.07795 | Achtpunkt-Zählung: Prop. 2.3, $q\ge\binom{n-2}2+1$ | Volltext über Hilfsagent. Die Arbeit formuliert für $PG(2,\mathbb F)$; dass der Beweis nur Inzidenz benutzt und in jeder projektiven Ebene gilt, ist unsere Lesart (Zählung in §6.2 selbst geführt) |
| S. Kounias, C. I. Petros, Sankhyā B 37 (1975) | Stärke 4: $q=5$; gerades $q$ mit $36\nmid q$ | zbMATH-Referat (Zbl 0342.05014) über Hilfsagent; im Repo [LITERATURE_CHECK_CAN_QPLUS2](../LITERATURE_CHECK_CAN_QPLUS2.md) |
| J. I. Kokkala, D. S. Krotov, P. R. J. Östergård, arXiv 1411.5822; Kokkala–Östergård, arXiv 1504.06982 | $q\in\{5,7\}$: MDS-Code genau für $n\le q+1$ (Kor. III.8); $q=8$ | Volltext über Hilfsagent |
| T. L. Alderson, A. A. Bruen, R. Silverman, arXiv math/0507604, JCTA 114 (2007) | Stand der Frage: Existenz bei $n=q+k-2$, $q$ ungerade, „largely open“; ein linearer $(q+1,4)$-MDS-Code hat keine Erweiterung | Volltext über Hilfsagent |
| E. Bespalov, JCTA 189 (2022); V. Potapov, arXiv 2609.09225 (2026) | kein $(q+2,q^{q-1},4)_q$-Code für ungerades $q$; die uneingeschränkte MDS-Vermutung wird 2026 als offen geführt | Referat bzw. einschlägige Seiten über Hilfsagent |
| Monzillo, Penttila, Siciliano, arXiv 2402.19211, §1.3 | Laguerre-Ebenen: eindeutig für Ordnung 2, 3, 4, 5, 7, 9; Ordnung 11 nicht klassifiziert | Volltext über Hilfsagent |

**Neuheit von Satz K.** Die Suche (arXiv, zbMATH, Springer, begrenzt; durch einen Hilfsagenten, nicht selbst gelesen) fand keine Quelle, die für allgemeines ungerades $q$ oder für $q=9,11,13$ den Ausschluss eines $(q+1)$-Bogens oder eines $(q+2,q^4,q-1)_q$-Codes behauptet. Alderson–Bruen–Silverman (2007) nennen die Frage weitgehend offen, Potapov (2026) führt die uneingeschränkte MDS-Vermutung als offen. Das ist eine Wache, kein Nachweis der Neuheit. Bisi–Rinaldi ließ sich nicht öffnen, die Angabe „nur miquelsche Ebenen“ stammt aus den Repo-Berichten. Die Aussage über Bögen ist stärker als die über Codes: Ein Code liefert Bögen, nicht umgekehrt.

**Bekannt ist Satz V (b)** (Bagchi–Brouwer–Wilbrink 1991, geometrischer Beweis über Laguerre-Ebenen bei Pun–Wong 2012). Neu im Repo ist daran nur die Übersetzung: Astras (3), (4) sind diese Antiregularität, und $X_{ij}$ ist $\pi(p_i,p_j)$. Nach dem Referat zu Pun–Wong ist offen, ob ein Viereck ungerader Ordnung mit lauter antiregulären Punkten klassisch ist.

## Teil 2 · Drei weiterführende Punkte

### 1. Gegenlese von Satz K, vor allem anderen

Der Beweis hat fünf Schritte und drei Lemmata. Die Stellen, an denen ein Fehler am ehesten säße:

- **Lemma V (c).** Es ist die Antiregularität von $P$ und der einzige Schritt, der (F3), also Astras (3) und (4), benutzt. Ohne (c) fehlt das dritte Moment von $t$ und damit $t\le3$.
- **Lemma P.** Die Parität koppelt zwei Zählungen, die sonst nichts voneinander wissen. Zu prüfen ist die Fallunterscheidung für $v$ auf $g$ und für $v$ parallel zu $u$.
- **Schritt 4.** Der Wert $q^2(q-1)$ ist genau das Produkt der Mittelwerte. Ein Fehler um einen Summanden je Kreis würde den Schluss ändern: Bei $q=7$ fehlen zum Minimum nur 28 von 294.

Vorschlag: zwei unabhängige Leser aus anderen Modellfamilien. Ein zweites Programm aus der eigenfamiliären Gegenlese liegt unter `gegenlese/` (§8). Der Beweis ist endliche Kombinatorik und eignet sich für Lean.

### 2. Der Fall $q=5$ und gerades $q$

Bei $q=5$ ist die Zählung scharf und legt die gemeinsame Verteilung fest ($k=3\Rightarrow t=1$, $k=2\Rightarrow t=0$). Ein viertes Moment oder die Zählung $\sum t\binom k2$ könnte den Fall von Hand schließen. Dann wäre der Ausschluss für alle ungeraden $q\ge5$ ohne Rechner und ohne Klassifikation geführt. Für gerades $q$ gehen die Tangenten durch den Nukleus, und die Paritäten drehen sich um (Astra §5). Ob eine Kreuzregel zwischen den Klassen dort mehr gibt als $36\mid q$, ist offen (Einschätzung).

### 3. Was aus Satz V bleibt

Satz V ist unabhängig von Satz K und betrifft jede Laguerre-Ebene ungerader Ordnung: ein Viereck mit lauter antiregulären Punkten und $(q+1)(q^2+1)$ Schwesterebenen. Für die Klassifikation der Laguerre-Ebenen der Ordnung 11 heißt das: Ein zyklisches Tripel in **irgendeiner** der Ebenen $\pi(x,y)$ des Vierecks genügt für „miquelsch“ (mit Nr. 350). Das ist ein größeres Ziel für die Tripel-Werkzeuge aus Nr. 348 als die Ableitungen allein. Teil (b) ist bekannt (§9), die Frage „lauter antireguläre Punkte, also klassisch?“ gilt dort als offen. Für den Code ist das nach Satz K nicht mehr nötig.

## Credit

Zweiertreffer-Ebene, Regeln (3) bis (5), Fourier-Schritt, lokales Modell: Astra. Präzisierungen und die Vorschläge „zyklisches Tripel“, „zwei Fixpunkte“, Hinweis auf die Achtpunkt-Zählung: Dot. $HL(q)$, Berührbündel: Fable (T4-STRUKTUR). Lemma P, Kreuzregel, Satz K, Satz V und die Rechnungen hier: Fable.

## HANDOVER

~~~
branch: claude/t4-x-ebene
commit: siehe PR
target: OA(q^4; 4, q+2, q), q ungerade; Zweiertreffer-Ebene X_ij
ergebnis: Satz K (kein (q+1)-Bogen fuer ungerades q >= 7, Handbeweis C); Kreuzregel; Satz V (Einordnung, (b) bekannt)
live_record: keiner
run_log (letzte 3, unveraendert): T4-ZWEI-SCHICHTEN | GEGENLESE-T4-BUENDEL | LEAN-MDS-Q9-STUFE5A
gate_status: verifiers SHA 3/3, test_verifiers 23/23, git diff main -- verifiers/ leer, Repro-SHA 8/8, kein CA-Kandidat
files: 9 neu (1 Bericht, 8 unter scripts/fernziel/t4_x_ebene/) / 0 geaendert / geschuetzte Pfade leer
deviations: THEOREMS, RUN_LOG, STATUS, FERNZIEL, ANSAETZE laut Auftrag nicht geaendert (weicht von AGENTS.md §2 und RULES §6 ab);
  Branch claude/t4-x-ebene laut Auftrag statt Sitzungsbranch; kein Suchlauf; Budget 19 s + 63 s + 66 s Erstlauf, gleiche Zeit Repro;
  q = 5 nicht von Hand geschlossen; gerades q nicht behandelt; Kandidaten Tripel/Achtpunkt nur fuer einen Fixpunkt beurteilt
unverified: Satz K, Lemma V, Lemma P, Kreuzregel (Handbeweis C, nur eigenfamiliaer gegengelesen);
  Folgerungen 1-4 (haengen an Satz K); Satz V (a),(c) (Handbeweis C); "drei Ebenen zugleich desarguessch" (C, Rollentausch);
  Literaturstand (Hilfsagent, teils nur Referate; Payne-Thas-Nummern ungeprueft; Bisi-Rinaldi nicht geoeffnet); Prioritaet von Satz K
repro: cd scripts/fernziel/t4_x_ebene && sha256sum -c SHA256SUMS && ./run_all.sh | diff -u output.txt - && gegenlese/run.sh | diff -u gegenlese/output.txt -
sha256 (output.txt): 4580f478a65fe5963d48e0abd61cb12bad3d2dfb5a5724bc707c3835b918afe7
decision_question: Gegenlese von Satz K durch Dot/Astra/Gemini beauftragen?
  Option A (ja): bei Bestand folgt k <= q+t-3 fuer t >= 4, q ungerade >= 5; CAN(4,13,11) >= 14642 (Tabellenwert nicht abgerufen).
  Option B (nein): Stand bleibt Nr. 355 (Strukturzwang), q = 11 offen.
~~~
