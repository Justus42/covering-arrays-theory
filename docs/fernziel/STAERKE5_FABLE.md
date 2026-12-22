# Stärke 5 mit q + 2 Spalten, ungerades q: Rückführung auf die Ergänzbarkeit von Laguerre-Fastebenen

22.12.2026 · STAERKE5 · Fable (Claude Code) · Basis `de0c098` · Handbeweise **nicht von einer anderen Modellfamilie gegengelesen (C)**, Rechnungen mit Befehl in §8.

Grundlage: [Satz K (Fable)](T4_X_EBENE_FABLE.md), [Gegenlese Satz K (Dot)](T4_GEGENLESE_SATZ_K_DOT.md), [Moonshot (Fable), Satz A′](R4_MDS_MOONSHOT_FABLE.md), [THEOREMS](../THEOREMS.md) Nr. 320, 324, 357, Nachträge 197, 198 in [Abnahme 2](R3_TQ_ABNAHME_2_CLAUDE.md).
Code: [`scripts/fernziel/staerke5/`](../../scripts/fernziel/staerke5/), [Ausgabe](../../scripts/fernziel/staerke5/output.txt), [Prüfsummen](../../scripts/fernziel/staerke5/SHA256SUMS).

## Teil 1 · Ergebnis und Urteil

**Urteil.** Die Frage ist **nicht entschieden**. Es gibt weiterhin keinen Beweis, dass für ungerades $q$ kein $(q+2,q^5,q-2)_q$-Code existiert. Erreicht ist eine Rückführung auf eine einzige, feldfreie Frage:

> **(E)** Lässt sich jede Laguerre-Fastebene ungerader Ordnung $q$, also jedes $OA(q^3;3,q,q)$ vom Index 1, um eine Spalte zu einer Laguerre-Ebene ergänzen?

**Wenn (E) für die Fastebenen des Codes gilt, gibt es für ungerades $q\ge15$ keinen $(q+2,q^5,q-2)_q$-Code** (Satz S5, §5). Der Beweis benutzt weder Körper noch Desargues noch Miquel. Er hat zwei Teile:

1. Eine **robuste Fassung von Satz K** (Satz K′, §3). Eine Transversale einer Laguerre-Ebene, die in einem ihrer Punkte ein Oval der abgeleiteten Ebene ist und jeden Kreis höchstens viermal trifft, hat mindestens $q(q-1)(q-5)/72$ Vierpunktkreise. Das ist Dots Hinweis, ausgeführt: Der Spielraum von Satz K ist kubisch, ein quadratischer Fehler wird verkraftet.
2. Einen **Schubfachschluss über drei Fixpunkte** (§4, §5). Jede ergänzte Fastebene $N(X,Y)$ zeichnet auf jedem Dreierschnitt eine der beiden Zusatzklassen aus. Satz K′ zeigt, dass zwei Fastebenen mit gemeinsamem Fixpunkt verschiedene Klassen auszeichnen (Lemma NC). Ein Dreierschnitt hat drei Fastebenen und nur zwei Klassen.

Der zweite Vorschlag des Auftrags (Kreuzregel und Momente direkt in der Fastebene) trägt allein nicht, und der Grund ist benennbar (§6.3). Der erste Vorschlag trägt, wenn man „die Außenwörter werden zu Bögen“ durch die Zählung mit Fehlerterm ersetzt. Die Außenwörter werden im Allgemeinen keine Bögen, das zeigt schon das Reed–Solomon-Modell.

| Aussage | Belegart | Bereich |
|---|---|---|
| **Satz K′.** $\mathfrak L$ Laguerre-Ebene ungerader Ordnung $q$, $K$ Transversale, $P\in K$. Trifft jeder Kreis durch $P$ die Menge $K$ in höchstens 3 und jeder Kreis in höchstens 4 Punkten, so gibt es mindestens $q(q-1)(q-5)/72$ Kreise mit 4 Punkten von $K$. | Handbeweis (C) auf den Lemmata von Nr. 357 (B). Zertifikat und Arithmetik gerechnet; die Schranke ist für die benutzten Gleichungen LP-optimal (Rechnung, $q\le41$) | $q$ ungerade |
| **Lemma NC.** $D$ ein $OA(q^4;4,q+1,q)$, $P,P'$ zwei Punkte in verschiedenen Spalten, beide Fastebenen $N_P$, $N_{P'}$ (Wörter durch $P$ bzw. $P'$) ergänzt. Dann zeichnen die beiden Ergänzungen auf $Z(P,P')$ verschiedene Zusatzklassen aus. | Handbeweis (C). Im RS-Modell gerechnet für $q=5,7,11,13,17$ (dort bekannt) | $q$ ungerade, $q\ge15$ |
| **Satz S5.** $C$ ein $OA(q^5;5,q+2,q)$, $X,Y,W$ drei Punkte in verschiedenen Spalten. Dann sind nicht alle drei Fastebenen $N(X,Y)$, $N(X,W)$, $N(Y,W)$ ergänzbar. | Handbeweis (C), Folgerung aus Lemma NC | $q$ ungerade, $q\ge15$ |
| Folgerung: Unter (E) kein $(q+2,q^5,q-2)_q$-Code; für Stärke $t\ge5$ höchstens $q+t-4$ Spalten. | Folgerung (C), **bedingt** | $q$ ungerade, $q\ge15$ |
| Folgerung: Sind $N(X,Y)$ und $N(Y,W)$ ergänzbar, so gibt jedes Wort durch $X$ und $W$, nicht durch $Y$, einen **vollständigen** $q$-Bogen in der Ebene über $Z(X,Y,W)$. | Handbeweis (C), unbedingt | $q$ ungerade, $q\ge15$ |
| (E) gilt für $q\le9$, $q\ne4$. | Literatur: Steinke 2000 für $q\le7$ (zbMATH-Referat selbst gelesen). $q=9$: Nr. 324 im Repo (B-r), dort ist die Klasse $(9,9^3,7)_9$ eindeutig | $q\le9$ |
| (E) für $q\ge11$: offen. Bekannt nur mit einer desarguesschen Ableitung (Steinke 2000). | Literatur (Referat) | $q$ ungerade $\ge7$ |
| Lemma Λ (Tangentenpaare eines $q$-Bogens, §6.4): notwendige Bedingung für (E), in jeder Fastebene als Ungleichung gültig (ohne Bruck). | Handbeweis (C); Gleichheit im RS-Modell gerechnet | $q$ ungerade |
| $q=11$, $q=13$: Die Zählung aus Satz K′ reicht dort nicht (verlangt 10 bzw. 18 Vierpunktkreise, möglich sind bis 13 bzw. 20). | Rechnung | $q=11,13$ |
| Kalibrierung: Für $q=3$ existiert der Code ($[3]^5$), alle Fastebenen sind ergänzbar, Koinzidenz tritt auf, und die daraus gebaute Transversale ist ein echter 4-Bogen. | Rechnung, vollständig | $q=3$ |

„Bedingt“ heißt durchweg: unter (E) für die drei Fastebenen eines einzigen Dreierschnitts. Keine dieser Aussagen ist eingetragen.

**Was das Ergebnis nicht ist.** Es ist kein Fortschritt bei den ersten offenen Fällen $q=11$ und $q=13$. Dort fehlt beides, (E) und eine schärfere Zählung. Für alle **bekannten** Laguerre-Ebenen ungerader Ordnung (sie sind miquelsch) folgt die bedingte Aussage schon aus Satz A′ mit Segre, für alle ungeraden $q\ge7$. Neu ist, dass die Annahme „miquelsch“ oder „desarguessch“ ganz entfällt und nur die Ergänzbarkeit bleibt.

### 1. Rahmen

$q$ ist ungerade. $C$ sei ein $(q+2,q^5,q-2)_q$-Code, gleichbedeutend ein $OA(q^5;5,q+2,q)$ vom Index 1: Zwei verschiedene Wörter stimmen an höchstens 4 Stellen überein, und je 5 Stellen mit vorgegebenen Symbolen liegen in genau einem Wort. Ein **Punkt** ist ein Paar (Spalte, Symbol). „Wort durch $X$“ heißt, das Wort hat in der Spalte von $X$ das Symbol von $X$.

Für Punkte $X,Y,W$ in drei verschiedenen Spalten:

- $D_X$: die Wörter durch $X$ auf den übrigen $q+1$ Spalten. Ein $OA(q^4;4,q+1,q)$.
- $N(X,Y)$: die Wörter durch $X$ und $Y$ auf den übrigen $q$ Spalten. Ein $OA(q^3;3,q,q)$, also eine **Laguerre-Fastebene** der Ordnung $q$ (Steinke): $q$ Erzeuger, $q^3$ Kreise, drei paarweise nicht parallele Punkte liegen auf genau einem Kreis.
- $Z(X,Y,W)$: die $q^2$ Wörter durch alle drei auf den übrigen $q-1$ Spalten $J$. Zwei von ihnen stimmen auf $J$ an höchstens einer Stelle überein. Sie heißen **unverbunden**, wenn an keiner.

Eine Fastebene $N$ heißt **ergänzbar**, wenn es eine Abbildung $\omega$ von ihren Kreisen nach $[q]$ gibt, so dass $N$ mit der Spalte $\omega$ ein $OA(q^3;3,q+1,q)$ ist, also eine Laguerre-Ebene $\mathfrak L=N+\omega$. Gleichwertig: Die Kreise zerfallen in $q$ Klassen von je $q^2$ Kreisen, die sich paarweise in höchstens einem Punkt treffen.

In einer Laguerre-Ebene gelten (F1) Berührbüschel, (F2) ein Berührer je Büschel, (F3) höchstens zwei gemeinsame Berührer durch einen Punkt, sowie die Lemmata V, T, P aus [T4_X_EBENE](T4_X_EBENE_FABLE.md) §1, §2 (Nr. 357, B). Sie werden hier unverändert benutzt.

### 2. Die zwei Zusatzklassen

**Lemma Z2.** Sei $N$ eine Fastebene mit Ergänzung $\mathfrak L=N+\omega$, $P'$ ein Punkt von $N$ und $Z$ die Menge der $q^2$ Kreise durch $P'$. Zwei Kreise aus $Z$ heißen unverbunden, wenn sie in $N$ außer $P'$ keinen Punkt gemeinsam haben (für $Z(X,Y,W)$ ist das die Definition aus §1).

- (a) Die Fasern von $\omega$ auf $Z$ sind $q$ Mengen von je $q$ paarweise unverbundenen Kreisen (die **ω-Klasse**).
- (b) Die Berührbüschel von $\mathfrak L$ in $P'$ sind ebenfalls $q$ Mengen von je $q$ paarweise unverbundenen Kreisen (die **Büschelklasse**). Sie ist von der ω-Klasse verschieden.
- (c) Jede Zerlegung von $Z$ in $q$ Mengen von je $q$ paarweise unverbundenen Kreisen ist eine dieser beiden.

*Beweis.* (a) Durch $P'$ und einen Punkt $\omega_j$ der neuen Spalte gehen $q$ Kreise, sie haben keinen dritten Punkt gemeinsam. (b) ist (F1): Die $q$ Kreise eines Büschels treffen sich nur in $P'$, in $\mathfrak L$ und damit in $N$. Ein Kreis liegt mit einem zweiten nicht zugleich im selben Büschel und in derselben ω-Faser, denn im Büschel haben sie verschiedene ω-Werte. (c) Die abgeleitete Ebene von $\mathfrak L$ in $P'$ ist eine affine Ebene, in der $Z$ die Menge der nicht senkrechten Geraden ist. Zwei Kreise aus $Z$ sind genau dann unverbunden, wenn sie in derselben ω-Faser oder im selben Büschel liegen. Sei $S$ eine Menge von $q\ge3$ paarweise unverbundenen Kreisen, $x,y\in S$ etwa in derselben ω-Faser $\alpha$. Ein dritter Kreis $z\in S$ außerhalb von $\alpha$ läge im Büschel von $x$ und im Büschel von $y$. Diese sind disjunkt. Also $S=\alpha$. Liegen $x,y$ im selben Büschel, so gilt dasselbe mit vertauschten Rollen. Eine Zerlegung kann nicht beide Sorten mischen, denn eine ω-Faser und ein Büschel haben einen Kreis gemeinsam. $\square$

Ohne (E) gilt für $q\ge5$: Das Netz $Z$ (Grad $q-1$, Defizienz 2) liegt in genau einer affinen Ebene mit zwei zusätzlichen Parallelklassen (Bruck 1963; im Repo [Moonshot](R4_MDS_MOONSHOT_FABLE.md) §3.4). Die beiden Klassen gibt es also immer. Offen ist nur, ob sie sich über die Fastebene hinweg stimmig als „ω“ und „Büschel“ benennen lassen. Für das Folgende genügt Lemma Z2.

### 3. Satz K′: Satz K mit Fehlerterm

Für ganze $t\ge0$ sei

$$
g(t)=t-2\binom t2+4\binom t3-[t\text{ ungerade}],\qquad h(t)=\binom t2-2\binom t3 .
$$

Es ist $g(0)=g(1)=g(2)=g(3)=0$ und $g(t)=t(t-2)(2t-5)/3-[t\text{ ungerade}]>0$ für $t\ge4$, mit $g(4)=8$. ($g=-f$ aus Satz K, Schritt 3.)

**Satz K′.** Sei $\mathfrak L$ eine Laguerre-Ebene ungerader Ordnung $q$, $K$ eine Transversale der Erzeuger und $P\in K$ mit

- **(i)** jeder Kreis durch $P$ trifft $K$ in höchstens 3 Punkten,
- **(ii)** jeder Kreis trifft $K$ in höchstens 4 Punkten.

Sei $x$ die Zahl der Kreise mit genau 4 Punkten von $K$. Dann ist

$$
x\ \ge\ \frac{q(q-1)(q-5)}{72}.
$$

Für $x=0$ ist das Satz K. Dort ist (i) von selbst erfüllt.

*Beweis.* Bezeichnungen wie in [T4_X_EBENE](T4_X_EBENE_FABLE.md) §2, §3: $K_O=K\setminus\{P\}$, $\mathcal Z$ die Kreise durch $P$, $\mathcal E$ die übrigen, $k(E)=\lvert E\cap K\rvert$ für $E\in\mathcal E$. Wegen (i) liegen die Vierpunktkreise in $\mathcal E$.

*Tangenten.* Lemma T und sein Beweis benutzen nur (i): Zu jedem $u\in K_O$ gibt es genau einen Kreis $\tau_u\in\mathcal Z$ mit $\tau_u\cap K_O=\{u\}$, und $K_O$ mit dem Fernpunkt $V$ ist ein Oval der Ableitung in $P$. Nach Qvist haben zwei Kreise aus $T=\{\tau_u\}$ einen zweiten gemeinsamen Punkt, keine drei einen gemeinsamen zweiten. Sei $t(E)$ die Zahl der Kreise aus $T$, die $E$ berühren.

*Parität.* Der Beweis von Lemma P benutzt $\lvert C\cap K_O\rvert\le2$ für $C\in\mathcal Z$, das ist (i), und sonst nur die Ebene. Also $t(E)\equiv k(E)\pmod 2$.

*Momente von $t$.* Lemma V (a), (b), (c) hängt nicht von $K$ ab. Wie in Schritt 2:

$$
\sum t=q^2(q-1),\qquad\sum\binom t2=\binom q2(q-1),\qquad\sum\binom t3=\binom q3 .
$$

*Momente von $k$.* Wie in Schritt 1 gelten dieselben drei Werte für $k$. Für das dritte Moment: Durch drei Punkte von $K_O$ geht genau ein Kreis, und er enthält $P$ wegen (i) nicht. Neu ist $\sum\binom k4=x$. Mit $n_j=\#\{E:k(E)=j\}$ folgt

$$
n_4=x,\quad n_3=\binom q3-4x,\quad n_2=\binom q2+6x,\quad n_1=\frac{q^2(q-1)}2-4x .
$$

*Die Bilanz von $g$.* Die ersten drei Momente und die Zahl der ungeraden Werte stimmen für $t$ und $k$ überein. Also

$$
\sum_E g(t(E))=\sum_E g(k(E))=8x. \tag{1}
$$

*Kovarianz.* Lemma V (d) gibt wie in Schritt 4 $\sum tk=q^2(q-1)$, also unverändert

$$
\sum_E(t-k)^2=2q(q-1)^2. \tag{2}
$$

*Zertifikat.* Sei $a(0)=a(1)=0$, $a(2)=a(3)=4$, $a(4)=16$ und $b(t)=4h(t)+3g(t)$. Für alle $k\in\{0,\dots,4\}$ und alle $t\ge0$ gleicher Parität gilt

$$
(t-k)^2\ \le\ a(k)+b(t). \tag{3}
$$

Begründung: $b(0)=b(1)=0$, $b(2)=b(3)=4$, und allgemein $b(t)=t(2t^2-9t+16)/3-3\,[t\text{ ungerade}]$. Für $t\le3$ sind die zehn Fälle direkt zu prüfen. Für gerades $t\ge4$ ist die linke Seite abzüglich $a(k)$ höchstens $t^2$, und $b(t)-t^2=t(t-2)(t-4)\cdot\tfrac23\ge0$. Für ungerades $t\ge5$ ist sie höchstens $(t-1)^2$, und $b(t)-(t-1)^2=\tfrac23(t-1)(t-2)(t-3)\ge0$.

*Schluss.* Aus den Momenten folgt $\sum h(t)=\binom q2(q-1)-2\binom q3=\binom{q+1}3$, mit (1) also $\sum b(t)=4\binom{q+1}3+24x$. Weiter $\sum a(k)=4(n_2+n_3)+16n_4=4\binom{q+1}3+24x$. Mit (2) und (3):

$$
2q(q-1)^2\ \le\ 8\binom{q+1}3+48x,\qquad\text{also}\qquad 48x\ \ge\ \tfrac23\,q(q-1)(q-5).\qquad\square
$$

**Schärfe der Zählung.** Minimiert man $x$ über alle gemeinsamen Verteilungen von $(k,t)$, die die Randverteilung von $k$, die drei Momente von $t$, die Parität und $\sum tk$ erfüllen, so ist das Minimum genau $q(q-1)(q-5)/72$ (LP, $q\le41$, §8). Mit diesen Gleichungen allein ist nicht mehr zu holen.

**Folgerung K″ (Fastbogen).** Sei $\mathfrak L$ wie oben, $e$ ein Erzeuger und $K$ eine Transversale, für die $K\setminus e$ ein $q$-Bogen der Fastebene $\mathfrak L\setminus e$ ist (jeder Kreis trifft $K\setminus e$ in höchstens 3 Punkten). Gibt es einen Punkt $P\in K\setminus e$ mit (i), so ist $q\le13$.

*Beweis.* (ii) gilt, und jeder Vierpunktkreis enthält den Punkt $A=K\cap e$ und, wegen (i), nicht $P$, also drei der $q-1$ Punkte von $K\setminus(e\cup\{P\})$. Zwei Vierpunktkreise durch denselben Punkt $u$ haben $A$ und $u$ gemeinsam, also sonst nichts. Sie belegen disjunkte Paare der $q-2$ übrigen Punkte. Durch $u$ gehen daher höchstens $(q-3)/2$ von ihnen, zusammen $x\le(q-1)(q-3)/6$. Mit Satz K′ folgt $q(q-5)\le12(q-3)$, also $q\le13$. $\square$

| $q$ | 7 | 9 | 11 | 13 | 15 | 17 | 19 |
|---|---|---|---|---|---|---|---|
| verlangt $x\ge$ | 2 | 4 | 10 | 18 | 30 | 46 | 67 |
| möglich $x\le$ | 4 | 8 | 13 | 20 | 28 | 37 | 48 |

### 4. Lemma NC: zwei Fixpunkte teilen keine ω-Klasse

**Lemma NC.** Sei $q\ge15$ ungerade und $D$ ein $OA(q^4;4,q+1,q)$ vom Index 1. Seien $P,P'$ Punkte in verschiedenen Spalten, $N_P$ und $N_{P'}$ die Fastebenen der Wörter durch $P$ bzw. $P'$, beide ergänzt zu $\mathfrak L_P=N_P+\omega_P$ und $\mathfrak L_{P'}=N_{P'}+\omega_{P'}$. Sei $Z=N_P\cap N_{P'}$. Dann ist die ω-Klasse von $\mathfrak L_P$ auf $Z$ verschieden von der ω-Klasse von $\mathfrak L_{P'}$ auf $Z$. Gleichwertig: Die ω-Klasse der einen ist die Büschelklasse der anderen.

*Beweis.* $Z$ sind die Kreise von $\mathfrak L_P$ durch $P'$ und zugleich die Kreise von $\mathfrak L_{P'}$ durch $P$. $J$ seien die $q-1$ Spalten außer denen von $P$ und $P'$. Nach Lemma Z2 (c), angewandt auf $\mathfrak L_P$, ist die ω-Klasse von $\mathfrak L_{P'}$ auf $Z$ die ω-Klasse oder die Büschelklasse von $\mathfrak L_P$. Angenommen, die ω-Klassen stimmen überein (**Koinzidenz**). Dann gibt es eine Bijektion $\beta$ der Punkte der Spalte $\omega_P$ auf die der Spalte $\omega_{P'}$ mit $\omega_{P'}(z)=\beta(\omega_P(z))$ für alle $z\in Z$.

Sei $E$ ein Wort durch $P'$, nicht durch $P$ (es gibt $q^3-q^2$). Es ist ein Kreis von $\mathfrak L_{P'}$. Setze

$$
K=\{E_j:j\in J\}\ \cup\ \{P'\}\ \cup\ \{A\},\qquad A=\beta^{-1}(\omega_{P'}(E)).
$$

$K$ ist eine Transversale der $q+1$ Erzeuger von $\mathfrak L_P$ (die Spalten $J$, die Spalte von $P'$, die Spalte $\omega_P$).

*(i) in $P'$.* Ein Kreis von $\mathfrak L_P$ durch $P'$ ist ein $z\in Z$ mit seinem Punkt $\omega_P(z)$. Er trifft $K\setminus\{P'\}$ in den gemeinsamen $J$-Stellen von $z$ und $E$ und in $A$ genau dann, wenn $\omega_{P'}(z)=\omega_{P'}(E)$. Das ist die Zahl der gemeinsamen Punkte der beiden verschiedenen Kreise $z$, $E$ von $\mathfrak L_{P'}$ außerhalb der Spalte von $P$, also höchstens 2.

*(ii).* Ein Kreis $c$ von $\mathfrak L_P$, der $P'$ nicht enthält, ist ein Wort durch $P$, nicht durch $P'$. Die Wörter $c$ und $E$ von $D$ stimmen an höchstens 3 Stellen überein, und zwar nur in $J$. Dazu kommt höchstens der Punkt $A$. Also $\lvert c\cap K\rvert\le4$.

$K\setminus\{A\}$ ist ein $q$-Bogen der Fastebene $N_P$: Ein $z\in Z$ und $E$ stimmen in $D$ an höchstens 3 Stellen überein, eine davon ist $P'$. Ein Wort $c$ durch $P$, nicht durch $P'$, stimmt mit $E$ an höchstens 3 Stellen überein, alle in $J$. (Das gilt auch ohne Koinzidenz.) Folgerung K″, angewandt auf die Ebene $\mathfrak L_P$, den Erzeuger $e=\omega_P$ und den Punkt $P'$ in der Rolle von $P$, gibt $q\le13$. $\square$

In einem $OA(q^4;4,q+2,q)$ (das es nach Satz K für $q\ge7$ nicht gibt) wäre Koinzidenz die Regel: Dort ist die fehlende Spalte die gemeinsame Ergänzung aller Fastebenen. Im Reed–Solomon-Code $D$ der Länge $q+1$ gilt Lemma NC sichtbar: $\omega_P$ ist die Berührung zweiter Ordnung in $P$, $\omega_{P'}$ die in $P'$ (§7).

### 5. Satz S5: drei Fastebenen, zwei Klassen

**Satz S5.** Sei $q\ge15$ ungerade, $C$ ein $OA(q^5;5,q+2,q)$ vom Index 1 und $X,Y,W$ drei Punkte in verschiedenen Spalten. Dann ist mindestens eine der Fastebenen $N(X,Y)$, $N(X,W)$, $N(Y,W)$ nicht ergänzbar.

*Beweis.* Angenommen, alle drei sind ergänzt, mit Spalten $\omega_{XY}$, $\omega_{XW}$, $\omega_{YW}$. Sei $Z=Z(X,Y,W)$. Jede der drei Spalten zerlegt $Z$ in $q$ Mengen von je $q$ paarweise unverbundenen Kreisen (Lemma Z2 (a), in $N(X,Y)$ am Punkt $W$ und entsprechend). Nach Lemma Z2 (c), angewandt auf $N(X,Y)+\omega_{XY}$ am Punkt $W$, gibt es nur zwei solche Zerlegungen. Zwei der drei stimmen also überein.

Andererseits liegen $N(X,Y)$ und $N(Y,W)$ beide in $D_Y$, als die Fastebenen der Wörter durch $X$ bzw. durch $W$. Lemma NC in $D_Y$ mit $P=X$, $P'=W$ sagt: $\omega_{XY}$ und $\omega_{YW}$ zerlegen $Z$ verschieden. Ebenso in $D_X$ für $\omega_{XY}$, $\omega_{XW}$ und in $D_W$ für $\omega_{XW}$, $\omega_{YW}$. Die drei Zerlegungen sind paarweise verschieden. Widerspruch. $\square$

**Folgerungen.**

1. **Bedingt: Stärke 5.** Gilt (E) für die Ordnung $q$, ungerade, $q\ge15$, so gibt es keinen $(q+2,q^5,q-2)_q$-Code. Es genügt (E) für drei Fastebenen eines einzigen Dreierschnitts. Eindeutigkeit der Ergänzung wird nicht gebraucht.
2. **Bedingt: Bush um zwei verbessert.** Unter derselben Annahme hat ein Index-1-OA der Stärke $t\ge5$ über $q$ Symbolen höchstens $q+t-4$ Spalten (Fixieren von $t-5$ Spalten). Unbedingt gilt nach Satz K $q+t-3$.
3. **Unbedingt: Struktur eines Gegenbeispiels.** In einem $(q+2,q^5,q-2)_q$-Code mit ungeradem $q\ge15$ ist der Graph „$\{X,Y\}$ mit ergänzbarem $N(X,Y)$“ auf den $q(q+2)$ Punkten dreiecksfrei. Insbesondere enthält der Code nicht ergänzbare Laguerre-Fastebenen ungerader Ordnung. Nach meiner Kenntnis ist keine solche bekannt (nicht geprüft, §9).
4. **Unbedingt: vollständige $q$-Bögen.** Sei $q\ge15$ ungerade und seien $N(X,Y)$ und $N(Y,W)$ ergänzbar. Dann ist für jedes Wort $F$ durch $X$ und $W$, nicht durch $Y$, der $q$-Bogen $F_J\cup\{V\}$ in der projektiven Ebene über $Z(X,Y,W)$ **vollständig**, er liegt in keinem Oval. *Begründung.* Ein ergänzender Punkt läge auf einer Tangente in $V$, also auf einer der beiden Zusatzgeraden. Nach Lemma NC sind das die ω-Gerade von $N(X,Y)$ und die ω-Gerade von $N(Y,W)$. Folgerung K″ in $D_X$ (Ebene $N(X,Y)+\omega_{XY}$, Punkt $W$, Wort $F$) schließt jeden Punkt der ersten aus, K″ in $D_W$ (Ebene $N(Y,W)+\omega_{YW}$, Punkt $X$) jeden der zweiten. Satz S5 ist der Sonderfall, dass $F$ als Kreis einer Ergänzung von $N(X,W)$ ergänzbar wäre. In $PG(2,q)$ gibt es für ungerades $q$ keine vollständigen $q$-Bögen (Segre).
5. **Was die Tangentialspalten sind.** In einem hypothetischen Code braucht jede Fastebene $N(X,Y)$ eine eigene Spalte $\omega_{XY}$. Die Spalten gehören zu **Paaren** von Fixpunkten. Ein Dreierschnitt hat drei Paare und zwei Klassen. Im Code der Länge $q+1$ (Polynome vom Grad $\le4$) gehören die Tangentialklassen zu **Punkten**, ein Dreierschnitt hat dort drei Punkte und Defizienz 3.

### 6. Einordnung

#### 6.1 Was über (E) bekannt ist

- **Steinke 2000** (Referat Teirlinck, Zbl 0959.51007, selbst gelesen): Jedes $TD(3,k,k)$ mit $k\le7$, $k\ne4$, ist eindeutig zur miquelschen Laguerre-Ebene ergänzbar. Jedes $TD(3,k,k)$ mit ungeradem $k\ge7$, bei dem **eine** abgeleitete Struktur in einer desarguesschen affinen Ebene liegt, ist eindeutig zur miquelschen Ebene ergänzbar.
- **$q=9$:** Nach Nr. 324 (B-r) ist die Klasse $(9,9^3,7)_9$ eindeutig und linear. Das ist die RS-Fastebene, sie ist ergänzbar.
- **$q=4$:** Es gibt nicht ergänzbare Fastebenen (Steinke 2002, Klassifikation der Ordnung 4; nur Referat). Gerades $q$ ist hier nicht Thema.
- **$q\ge11$ ungerade:** offen. Das ist „Steinke ohne Desargues“.

#### 6.2 Verhältnis zu Satz A′

Satz A′ ([Moonshot](R4_MDS_MOONSHOT_FABLE.md) §3.4, C) schließt den Code aus, sobald **ein** Dreierschnitt in $AG(2,q)$ liegt, für ungerades $q\ge7$. Mit Steinke 2000 ist das gleichwertig zu: eine Fastebene des Codes ist zur miquelschen Ebene ergänzbar. Daraus folgt unbedingt, für ungerades $q\ge7$:

- Kein Dreierschnitt eines $(q+2,q^5,q-2)_q$-Codes ist desarguessch.
- Jede ergänzbare Fastebene des Codes hat eine **nicht miquelsche** Ergänzung. Eine nicht miquelsche Laguerre-Ebene ungerader Ordnung ist nicht bekannt.

Satz S5 betrifft genau den Rest: Ergänzungen, die nicht miquelsch sind. Er ersetzt Segre durch Satz K′. Der Preis ist die Schwelle $q\ge15$.

| $q$ | $(q+2,q^5,q-2)_q$ | Grund |
|---|---|---|
| 3 | existiert ($[3]^5$) | $t\ge q$ |
| 5 | existiert nicht | Kugelpackung: $29>25$; Bush für $t\ge q$ |
| 7 | existiert nicht | Kokkala–Krotov–Östergård; auch Steinke 2000 mit Satz A′ |
| 9 | existiert nicht | Nr. 324 (B-r) |
| 11, 13 | **offen** | (E) offen, und Satz K′ reicht nicht |
| $\ge15$ | offen; unter (E) nein | Satz S5 |

#### 6.3 Warum die Zählung in der Fastebene allein nicht trägt

1. **Ein Gegenmodell für jede Zählung mit nur einer Spalte.** Die Fastebene $N(X,Y)$ liegt mit all ihren Außenwörtern einer Sorte in **einem** $D_X$. Der RS-Code der Länge $q+1$ ist ein solches $D$: Fastebene = Polynome vom Grad $\le2$ auf $\mathbb F_q$, Außenwörter = kubische Polynome, lauter $q$-Bögen. Jede Zählung, die nur eine Fastebene und ihre $q$-Bögen aus einem $D$ benutzt, gilt dort und gibt keinen Widerspruch. Das trifft jedes Paar von Wörtern: Zwei Wörter, die in einem Dreierschnitt beide Bögen sind, haben einen gemeinsamen Fixpunkt und liegen in einem $D$. Erst drei Bögen der drei Sorten benutzen den ganzen Code.
2. **Die Außenwörter werden keine $(q+1)$-Bögen.** Im RS-Modell hat kein kubisches Polynom eine Fortsetzung auf den neuen Erzeuger, die ein Bogen der miquelschen Ebene wäre. Geprüft für $q\le17$: Für kein Paar (Wort, neuer Punkt) gilt auch nur (i) (§7).
3. **In der Fastebene fehlen die zweiten Momente.** Satz K benutzt Lemma V (b), (c): Die Zahl der Kreise, die zwei oder drei gegebene Kreise durch $P$ berühren, hängt nur von deren Lage ab. In der Fastebene gibt es an jedem Punkt zwei Klassen statt eines Büschels, und die entsprechende Zahl $\theta$ ist nicht bestimmt: Für zwei unverbundene Kreise $d,d'$ durch $u$ ist die Zahl der Kreise außerhalb $u$, die jeden der beiden genau einmal treffen, gleich $4N_4(d,d')-(q-1)(q-2)(q-5)$, wobei $N_4$ die Vierecke mit je zwei Ecken auf $d$ und $d'$ zählt (Handrechnung, C). In einer ergänzten Ebene ist $\theta=(q-1)^2$ auf der ω-Klasse und $2(q-1)$ auf der Büschelklasse. Die Ergänzung ist genau die Information, die diese Zahl festlegt.

#### 6.4 Ein notwendiges Kriterium für (E)

**Lemma Λ.** Sei $\Pi$ eine projektive Ebene ungerader Ordnung $q$ und $\mathcal K$ ein $q$-Bogen durch $V$ mit den Tangenten $a,b$ in $V$. Die übrigen $q-1$ Punkte haben je zwei Tangenten. Sei $\Lambda$ die Zahl der Paare dieser $2(q-1)$ Tangenten aus verschiedenen Punkten, die sich auf $a\cup b$ schneiden. Dann

$$
\Lambda\le\frac{q^2-1}2,
$$

mit Gleichheit genau dann, wenn jeder Punkt der Sekanten durch $V$ außerhalb des Bogens auf 1 oder 3 Tangenten liegt. Lässt sich $\mathcal K$ durch einen Punkt von $a\cup b$ zu einem Oval ergänzen, so gilt Gleichheit.

*Beweis.* Ein Punkt $Q\ne V$ einer Sekante durch $V$, nicht auf $\mathcal K$, liegt auf einer ungeraden Zahl $t(Q)$ der Tangenten, denn die $q-2$ Bogenpunkte außerhalb dieser Sekante verteilen sich auf die $q$ übrigen Geraden durch $Q$. Es gibt $(q-1)^2$ solche Punkte, und $\sum t(Q)=2(q-1)(q-2)$. Die $2(q-1)(q-2)$ Tangentenpaare aus verschiedenen Bogenpunkten schneiden sich in einem $Q$ oder auf $a\cup b$. Also $\Lambda=2(q-1)(q-2)-\sum\binom{t(Q)}2$. Für ungerades $t$ ist $\binom t2\ge\tfrac32(t-1)$ mit Gleichheit für $t\in\{1,3\}$, und $\sum(t(Q)-1)=(q-1)(q-3)$. Liegt ein Punkt $A\in a$ auf $q-1$ Tangenten, so liegen auf $a$ mindestens $\binom{q-1}2+\tfrac{q-1}2$ Paare und auf $b$ mindestens $q-1$, weil jeder Punkt von $a\cup b$ auf einer geraden Zahl dieser Tangenten liegt. Die Summe ist $(q^2-1)/2$. $\square$

**In der Fastebene, ohne Ebene.** Sei $N$ eine Fastebene ungerader Ordnung $q\ge3$, $W$ ein Punkt, $Z_W$ die Kreise durch $W$ und $c$ ein Kreis außerhalb $W$. Die Zählung oben braucht die umgebende Ebene nicht: „Tangente“ heißt ein $d\in Z_W$ mit genau einem gemeinsamen Punkt mit $c$ (zwei je Punkt von $c$ außerhalb des Erzeugers von $W$), $Q$ läuft über die Punkte von $N$ außerhalb $c$ und außerhalb des Erzeugers von $W$, und zwei Tangenten aus verschiedenen Punkten haben entweder einen gemeinsamen Punkt $Q$ oder sind unverbunden. $\Lambda(c)$ sei die Zahl der unverbundenen Paare. Wörtlich wie oben folgt $\Lambda(c)\le(q^2-1)/2$. Ist $N$ ergänzbar, so liegen $q-1$ der Tangenten in einer ω-Faser (die Kreise durch $W$ und den ω-Punkt von $c$), und es gilt Gleichheit. Summiert über $c$: Der Mittelwert von $\theta(d,d')$ über die $q^2(q-1)$ unverbundenen Paare durch $W$ ist in jeder Fastebene höchstens $(q^2-1)/2$, und (E) verlangt Gleichheit an jedem Punkt. Das ist eine rechnerisch prüfbare Bedingung an $N_4$.

### 7. Kalibrierung

- **$q=3$.** $C=[3]^5$ ist ein $OA(3^5;5,5,3)$. Jede Fastebene ist $[3]^3$ und hat genau 4 Ergänzungen (die 24 lateinischen Würfel der Ordnung 3 geben 4 Zerlegungen). Ein Dreierschnitt hat genau zwei Zusatzklassen. Für alle $4^3=64$ Wahlen der drei Ergänzungen tritt Koinzidenz an einer Ecke (48) oder an allen drei (16) auf. In jedem der 576 Fälle (Koinzidenz an der Ecke $Y$, Wort $E$) ist die Transversale $K$ aus dem Beweis von Lemma NC ein 4-Bogen von $\mathfrak L_P$, und alle Gleichungen von Satz K′ gelten mit $x=0$. Das ist die Kette „Schubfach, Koinzidenz, Bogen“ an einem Objekt, das existiert. Satz K lässt $q=3$ zu. Die Frage des Auftrags, ob es bei $q=3$ Codes mit $q+2$ Spalten in kleiner Stärke gibt: genau für $t\in\{4,5\}$, also im Bereich $t\ge q$. Für $t=2,3$ verbietet Bush fünf Spalten.
- **RS-Modell für $D$** (kubische Polynome auf $PG(1,q)$), $q=5,7,11$ vollständig für die angegebenen Punktpaare, $q=13,17$ mit Stichprobe über die Wörter: Die Jet-Spalte ergänzt jede Fastebene zur Laguerre-Ebene. $Z(P,P')$ hat genau zwei Zusatzklassen, die Jets in $P$ und in $P'$. Sie sind verschieden (Lemma NC im Modell), und die Büschelklasse von $\mathfrak L_P$ in $P'$ ist die Jetklasse von $P'$. Jeder $q$-Bogen hat $\Lambda=(q^2-1)/2$ und einen Punkt mit $q-1$ Tangenten auf der ω-Geraden. Für kein Paar $(E,A)$ gilt (i): 0 von 500, 2 058, 13 310, 3 770, 1 921 Fällen.
- **Miquelsche Ebenen, Oval ohne Bogen**, $q=5,7,11,13$: Für $K_O$ = affiner Teil eines Kreises gelten Lemma T, Parität, alle Momente, $\sum tk$, (2) und die Bilanz $\sum g(t)=\sum g(k)$. Das prüft die Gleichungen von Satz K′, die nicht von (ii) abhängen.
- **$q=5$:** $(7,5^5,3)_5$ scheitert an der Kugelpackung. **$q=7$, $q=9$:** bekannt (§6.2).

**Was fehlt.** Eine Kontrolle von Satz K′ an einem Objekt mit $x>0$. In miquelschen Ebenen erfüllt nach Segre nur ein Kreis mit einem versetzten Punkt die Bedingung (i), dort ist $k=q$ und (ii) verletzt. Wie bei Satz K prüfen die Rechnungen die Lemmata, das Zertifikat und die Arithmetik, nicht den Schluss.

### 8. Rechnungen und Reproduktion

```sh
cd scripts/fernziel/staerke5
sha256sum -c SHA256SUMS
./run_all.sh | diff -u output.txt -
gegenlese/run.sh | diff -u gegenlese/output.txt -
python3 lp_schwelle.py | diff -u lp_output.txt -     # optional, braucht NumPy und SciPy
```

- [`check.py`](../../scripts/fernziel/staerke5/check.py), nur Standardbibliothek, 8 s.
  - Teil A: Zertifikat (3) für $k\le4$, $t\le3000$; geschlossene Form von $b$; Momente und Summen mit $x$ für ungerade $q<1000$; Tabelle „verlangt gegen möglich“; Widerspruch für alle ungeraden $15\le q<1000$.
  - Teil B: miquelsche Ebenen, Oval ohne Bogen.
  - Teil C: RS-Modell, dazu $\theta=4N_4-(q-1)(q-2)(q-5)$ und die beiden Werte von $\theta$ (§6.3).
  - Teil D: $q=3$.
  - Teil E: Kugelpackung für $t=q$.
- [`lp_schwelle.py`](../../scripts/fernziel/staerke5/lp_schwelle.py): LP (HiGHS) für das kleinste $x$, $q=5,\dots,41$. Stimmt mit $q(q-1)(q-5)/72$ überein.
- [`gegenlese/`](../../scripts/fernziel/staerke5/gegenlese/): Zweitprogramm der eigenfamiliären Gegenlese (siehe unten), Aufruf `gegenlese/run.sh`, nur Standardbibliothek, 16 s.

Lauf STAERKE5, 22.12.2026. Ziel: $OA(q^5;5,q+2,q)$, hier Prüfung von Identitäten und Modellen, kein Suchlauf. Deterministisch, kein Seed. Python 3.13.18, Intel Xeon 2,10 GHz, 4 Kerne, ein Thread. Laufzeit `check.py` 8 s, `gegenlese/ref.py` 16 s, `lp_schwelle.py` 2 s. Keine Moves, kein Bestwert. Belegart: Rechnung für Zertifikat, Arithmetik und Modelle; Handbeweis ohne fremde Gegenlese (C) für Satz K′, Lemma NC, Satz S5.

**Gegenlese bisher.** Ein frischer Agent derselben Modellfamilie hat §2 bis §5 und §6.4 Schritt für Schritt gelesen und mit einem eigenen Programm geprüft, ohne `check.py` zu lesen ([`gegenlese/ref.py`](../../scripts/fernziel/staerke5/gegenlese/ref.py), [Ausgabe](../../scripts/fernziel/staerke5/gegenlese/output.txt), 16 s). Urteil: kein Fehler gefunden, die Kette Z2, K′, K″, NC, S5 trägt. Seine Präzisierungen sind eingearbeitet: „unverbunden“ in Lemma Z2 ausdrücklich, der Büschelfall in Z2 (c), die Begründung für „$K\setminus\{A\}$ ist $q$-Bogen“ und die Rollen bei der Anwendung von K″ in Lemma NC, und Lemma Λ in der Fastebene ohne Bruck. Sein Hinweis: Das Zertifikat (3) ist bei ungleicher Parität falsch, etwa bei $(k,t)=(0,1)$ oder $(3,0)$. Lemma P ist also tragend. Sein Programm prüft zusätzlich die Konstruktion aus Lemma NC bei $q=3$ unter echter Koinzidenz in $D=[3]^4$: 5 184 Fälle, stets (i), (ii), $x=0$ und alle Gleichungen von Satz K′. Im RS-Modell findet es die beiden Zusatzklassen durch Suche (Cliquen und exakte Überdeckung), nicht durch Einsetzen der Jets, für alle 750 Punktpaare bei $q=5$. Nicht geprüft hat er F1 bis F3 und Lemma V (als gegeben benutzt), Bruck und das LP. Das ist eigenfamiliär und ersetzt keine Gegenlese durch Dot, Astra oder Gemini.

### 9. Literatur

| Quelle | benutzt für | Lesestand |
|---|---|---|
| G. F. Steinke, *Finite Laguerre near-planes of odd order admitting Desarguesian derivations*, Eur. J. Combin. 21 (2000) 543–554, doi 10.1006/eujc.1999.0354 | (E) für $k\le7$, $k\ne4$; (E) bei einer desarguesschen Ableitung, $k\ge7$ ungerade | zbMATH-Referat (Teirlinck, Zbl 0959.51007), selbst über die zbMATH-API gelesen. Volltext nicht zugänglich |
| G. F. Steinke, *A classification of Laguerre near-planes of order four*, Australas. J. Combin. 25 (2002); *The automorphism groups …*, 36 (2006) | Ordnung 4: fünf Fastebenen | zbMATH-Referate (Bödi, Rinaldi), selbst gelesen. Dass darunter nicht ergänzbare sind, steht dort nicht wörtlich, es folgt aus der Zahl 5 gegen die eindeutige Laguerre-Ebene der Ordnung 4 (eigene Lesart, ungeprüft) |
| T. Penttila, G. Van de Voorde, *Extending pseudo-arcs in odd characteristic*, arXiv 1512.04826 | verwandt: Ergänzung unter einer desarguesschen Annahme; Verbindung $q$-Bogen, Laguerre-Ebene, OA, verallgemeinertes Viereck | nur Abstract (arXiv, selbst gelesen). Im Moonshot irrtümlich Steinke zugeschrieben |
| R. H. Bruck, *Finite nets II*, Pacific J. Math. 13 (1963) | Netz der Defizienz 2 liegt für $q>4$ in genau einer affinen Ebene | Gedächtnis, wie im [Moonshot](R4_MDS_MOONSHOT_FABLE.md) §3.4; hier nicht beweistragend |
| Qvist 1952; Segre 1955 | 0 oder 2 Tangenten; Einordnung von Satz A′ | Standardsätze, wie in [T4_X_EBENE](T4_X_EBENE_FABLE.md) §9 |
| Y. Chen, G. Kaerlein 1973 | miquelsch genau bei desarguesscher Ableitung (§6.2) | zweite Hand, wie im Repo |
| Kokkala, Krotov, Östergård, arXiv 1411.5822 | $q=5,7$ | im Repo gelesen ([LITERATURE_CHECK_CAN_QPLUS2](../LITERATURE_CHECK_CAN_QPLUS2.md)), hier nicht erneut |
| R. H. F. Denniston 1971 (vollständige 9-Bögen in der Hughes-Ebene) | Hinweis, dass „jeder $q$-Bogen ist ergänzbar“ in beliebigen Ebenen ungerader Ordnung nicht gilt | **Gedächtnis, ungeprüft** |

**Neuheit.** Nicht geprüft. Eine arXiv-Abfrage nach „Laguerre near-plane“ gab keinen Treffer, das sagt wenig, weil die einschlägigen Arbeiten in Zeitschriften stehen. Ob Satz K′, Lemma NC oder der Schubfachschluss bekannt sind, weiß ich nicht. Sie hängen an Satz K, dessen Priorität selbst offen ist (Nr. 357).

## Teil 2 · Drei weiterführende Punkte

### 1. (E) für die Fastebenen des Codes

Das ist jetzt die ganze Frage für $q\ge15$. Drei Zugänge, nach Aufwand geordnet:

- **Falsifikation.** Gibt es eine nicht ergänzbare Laguerre-Fastebene ungerader Ordnung? Für $q\le9$ nicht (§6.1). Bei $q=11$ wäre eine Klassifikation der $(11,11^3,9)_{11}$-Codes die Antwort, in der Art von Nr. 324. Sie hängt an Netzen der Ordnung 11 mit 10 Klassen, also an den Ebenen der Ordnung 11, und ist deshalb nicht in Reichweite. Erreichbar ist ein Test der notwendigen Bedingung aus Lemma Λ an Fastebenen, die jemand findet.
- **Im Code beweisen.** Die Fastebenen eines Codes sind nicht beliebig: $N(X,Y)$ liegt in $D_X$ und $D_Y$ und trägt $2(q-1)q^3$ $q$-Bögen. Zu zeigen wäre, dass jeder Kreis außerhalb $W$ in der Ebene des Dreierschnitts ein ergänzbarer Bogen ist, also einen Punkt mit $q-1$ Tangenten hat. Lemma Λ sagt, was dafür extremal sein muss. Mir fehlt die Zählung, die $\Lambda$ von unten beschränkt.
- **Umgehen.** Satz S5 braucht (E) nur an einem Dreieck. Es genügte also, in einem Code **ein** Dreieck ergänzbarer Fastebenen zu finden.

### 2. Gegenlese und die Lücke bei $q=11$, $13$

Satz K′, Lemma NC und Satz S5 sind kurz, aber ungelesen. Die Stellen, an denen ein Fehler am ehesten säße: (a) die Behauptung, dass Lemma T und Lemma P nur (i) brauchen; (b) die Identifikation der beiden abgeleiteten Ebenen im Koinzidenzfall und damit (i) für $K$; (c) Lemma Z2 (c), auf dem das Schubfach steht. Für $q=11$ und $13$ verlangt die Zählung 10 bzw. 18 Vierpunktkreise, möglich sind 13 bzw. 20. Das LP zeigt, dass die benutzten Gleichungen ausgeschöpft sind. Nötig wäre eine weitere exakte Gleichung, etwa ein gemischtes Moment $\sum t\binom k2$ (nach meiner Rechnung nicht allein aus den Axiomen bestimmt) oder eine schärfere Schranke für die Vierpunktkreise durch $A$.

### 3. Größere Stärke und gerades $q$ (Skizze, D)

Für Stärke $t$ und $q+2$ Spalten hat ein $(t-2)$-facher Schnitt Defizienz $t-3$, also $t-3$ Zusatzklassen (Bruck, für $q$ groß gegen $t$). Jeder der $t-2$ Fixpunkte $s$ zeichnet eine Klasse aus: die Büschelklasse der Ergänzung der $(t-3)$-fachen Verkürzung ohne $s$. Die Verallgemeinerung von Lemma NC wäre: Zwei Fixpunkte haben verschiedene Büschelklassen. Dann stehen $t-2$ Punkte gegen $t-3$ Klassen. Bei $t=4$ ist es ein Punktpaar gegen eine Klasse, das ist Satz K selbst. Der Fehlerterm wächst mit $t$ (bis zu $t-4$ neue Punkte auf der Transversale), bleibt aber quadratisch in $q$. Nichts davon ist ausgeführt. Für gerades $q$ kehren sich die Paritäten um, und es gibt Gegenmodelle in kleiner Ordnung ($q=4$).

## Credit

Satz K und seine Lemmata: Fable (T4-X-EBENE), gegengelesen Dot. Hinweis auf den kubischen Spielraum und auf „Stärke 5 ohne Verlust einer Spalte“: Dot. Satz A′ und das Bild „drei Sorten Bögen, zwei Tangenten“: Fable (Moonshot). Laguerre-Fastebenen und ihre Ergänzung: Steinke. Satz K′, Lemma NC, Satz S5, Lemma Λ und die Rechnungen hier: Fable.

## HANDOVER

~~~
branch: claude/staerke5 (von main de0c098)
commit: siehe PR
target: OA(q^5; 5, q+2, q), q ungerade, d. h. (q+2, q^5, q-2)_q-Code
ergebnis: Frage nicht entschieden. Satz K' (Fehlerterm), Lemma NC, Satz S5: fuer ungerades q >= 15 sind nie alle drei
  Fastebenen eines Dreierschnitts ergaenzbar; unter (E) kein Code. q = 11, 13: Zaehlung reicht nicht, (E) offen.
live_record: keiner
run_log (letzte 3, unveraendert): T4-X-EBENE | GEGENLESE-SATZ-K | LEAN-CI-AUFTEILUNG
gate_status: verifiers SHA 3/3, test_verifiers 23/23, git diff main -- verifiers/ leer, Repro-SHA 8/8, kein CA-Kandidat
files: 10 neu (1 Bericht, 9 unter scripts/fernziel/staerke5/) / 1 geaendert (docs/ANSAETZE.md, Zeile STAERKE5) / geschuetzte Pfade leer
deviations: THEOREMS, RUN_LOG, STATUS, FERNZIEL laut Auftrag nicht geaendert (weicht von AGENTS.md §2 ab);
  Branch claude/staerke5 laut Auftrag statt Sitzungsbranch; kein Suchlauf; Budget 8 s + 16 s + 2 s Erstlauf, gleiche Zeit Repro;
  lp_schwelle.py braucht SciPy (nicht in run_all.sh); gerades q und t >= 6 nicht behandelt; (E) nicht angegriffen ausser Lemma Lambda;
  Steinke 2000 nur als zbMATH-Referat gelesen, Volltext nicht zugaenglich
unverified: Satz K', Folgerung K'', Lemma NC, Satz S5, Folgerungen 1-4, Lemma Z2, Lemma Lambda (Handbeweis C, nur eigenfamiliaer
  gegengelesen); alles haengt an Nr. 357 (Satz K, B); kein Testobjekt mit x > 0 (Schluss von K' nur von Hand);
  Satz A' (C) fuer "kein Dreierschnitt desarguessch"; (E) bei q = 9 ueber Nr. 324 (B-r); theta-Formel (Handrechnung, im RS-Modell gerechnet);
  "nicht ergaenzbare Fastebenen ungerader Ordnung unbekannt", Denniston 1971, Ordnung 4 (Gedaechtnis bzw. eigene Lesart); Neuheit nicht geprueft
repro: cd scripts/fernziel/staerke5 && sha256sum -c SHA256SUMS && ./run_all.sh | diff -u output.txt - && gegenlese/run.sh | diff -u gegenlese/output.txt -
sha256 (output.txt): 4d677bd570e8b724f6abcd5f1d72499cad60262b0b9c164f18516c5c2377b815
decision_question: Was zuerst?
  Option A (Gegenlese K', NC, S5 durch Dot): bei Bestand bedingter Satz "(E) => k <= q+t-4 fuer t >= 5, q ungerade >= 15";
    Formel CAN(5,q+2,q) >= q^5+1 nur unter (E); kein Tabellenwert betroffen (nicht abgerufen).
  Option B ((E) angreifen: Lemma Lambda im Code, oder Falsifikation an Fastebenen der Ordnung 11): entscheidet, ob Option A etwas wert ist.
  Option C (Zaehlung fuer q = 11, 13 schaerfen): verlangt x >= 14 bzw. 21, vorhanden 10 bzw. 18; ohne (E) ohne Folge.
~~~
