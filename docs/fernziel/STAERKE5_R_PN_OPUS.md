# Stärke 5: die Ebenenaussagen (R) und (PN) – Netze sind selbstdual, Büschelschranke am Translationspunkt, Ordnung 9 vollständig, Dickson 81

24.12.2026 · STAERKE5-R-PN · Opus (Claude Code) · Basis `026776d` (main nach Merge #726) · Handbeweise **nicht gegengelesen (C)**, Rechnungen mit Befehl in §9.

Bezug: [(SS)](STAERKE5_SS_FABLE.md) (Fable, Nachtrag 236) mit Satz F, Lemma M, Lemma Q, Satz 3–6; Begriffe (Lage, Bogen der Form, Schicht, Fahne, Senkrechte, $\Omega_b$, Parabel, Parabelnetz, $Z$, regulär, (R1), (R2), (C), (TT)) wie dort §1 und §3. $q$ ist ungerade und $q\ge5$, wo nicht anders gesagt.

---

## Teil 1 · Ergebnis und Urteil

1. **(PN): nicht bewiesen; die Ungeradheit geht nachweisbar über einen neuen Satz ein (§2–§4).** **Satz D:** In einem Parabelnetz ungerader Ordnung haben je zwei Parabeln genau so viele gemeinsame Tangenten wie gemeinsame Punkte (0 oder 1). Folgen: Die Tangentenmengen der Parabeln eines Netzes bilden ein Netz der dualen Fahne; (PN) ist selbstdual; für zwei disjunkte Netze stimmen die ersten zwei Momente der Tangentenübereinstimmung mit denen der Punktübereinstimmung überein (Satz K). In $PG(2,8)$ ist Satz D in allen 403 200 geprüften Paaren falsch. Die Momente entscheiden aber weder (C) noch (TT) (Lemma K3). Beide Wege der Aufgabe, (C) mit Singleton und (TT) mit Schubfach, sind als Schluss von der Ordnung unabhängig; in $PG(2,8)$ sind (C), (TT) und (PN) falsch, die Ungeradheit muss also in den Beweis von (C) bzw. (TT) selbst eingehen. Satz D und Lemma Q sind die einzigen Stellen, an denen ich sie eingehen sehe. **Satz T:** Am Translationspunkt ist (PN) gleich der Büschelschranke $\lvert T(u,z)\rvert\le q-1$ (Ovale durch $V$ und $u$ mit Tangenten $b$ und $z$), und (TT) für die Elationsnetze gleich „je zwei Ovale des Büschels teilen nur $u$“. Die Fassungen ohne Netze sind in Ordnung 9 falsch (Hall(9): Büschel mit 24 Ovalen, bis zu 4 gemeinsame Punkte), dort gibt es aber kein Netz: Ein Beweis von (PN) muss die Netzeigenschaft benutzen.
2. **(R): kein Gegenbeispiel (§5–§7).** Rechnung vollständig: alle Lagen in $PG(2,5)$, $PG(2,7)$ und in allen vier Ebenen der Ordnung 9 (Schichten nur in $PG(2,9)$: 65 520, alle regulär), $PG(2,8)$ eine Lage (5950 Schichten, alle regulär; zweites Programm zu Fables Befund 8). Dickson-Ebene der Ordnung 81 am Translationspunkt: Alle Bögen der Form, die unter einer von drei Kollineationsgruppen (Ordnung 16, 4, 4) festbleiben, sind ergänzbar, und ihre Elationsschichten sind die bekannten; eine vierte Gruppe (Ordnung 4) bis zum Abbruch nach 1400 s ebenso. Theorie: Eine Schicht ist auf genau drei Arten nicht regulär (ein Bogen nicht ergänzbar; alle ergänzbar, aber auf beiden Seiten; (R1) ohne (R2)). Für ergänzbare Schichten gelten Zählidentitäten (Satz Z), (R2) ist eine Aussage über Berührungen der ergänzten Ovale (Lemma R2). Am Translationspunkt sind alle Elationsschichten genau dann regulär, wenn kein vollständiger $q$-Bogen durch $V$ geht (Satz 6′). Eine Irregularität widerspricht der Ungeradheit nicht erkennbar: Vollständige $q$-Bögen gibt es in ungerader Ordnung reichlich (Hall(9): 77 760), sie liegen nur in keiner gerechneten Schicht; in $PG(2,8)$ gilt (R) ebenfalls.
3. **Urteil: (PN) ist näher an einem Beweis** (§8). (PN) hat eine nachgewiesene Eintrittsstelle der Ungeradheit, eine selbstduale Form und am Translationspunkt eine Fassung mit einem einzigen Büschel; offen ist eine Packungsaussage über zwei Parabeln aus verschiedenen Netzen. (R) enthält den Bogenteil von (E) und am Translationspunkt die Frage nach vollständigen $q$-Bögen durch einen Punkt; dafür sehe ich kein Werkzeug. Das ist eine Einschätzung.

| Aussage | Belegart | Geltung |
|---|---|---|
| **Lemma B (Tangentenbijektion).** Jeder Punkt von $b\setminus\{V\}$ liegt auf genau einer Tangente einer Parabel außer $b$. | Handbeweis (C) aus Qvist (Literatur) | $q$ ungerade |
| **Satz D (Netze sind selbstdual).** In einem Parabelnetz gilt $ct(P,P')=m(P,P')$ für je zwei Parabeln. | Handbeweis (C); Rechnung: alle Netzpaare in $PG(2,q)$, $q=5,\dots,13$ (eine Fahne), $PG(2,9)$ (alle 910 Fahnen, 7280 Netze), `tw27` (2 Netze); in $PG(2,8)$ in 403 200 von 403 200 geprüften Paaren falsch | $q$ ungerade |
| **Folgerung D′.** Je zwei Geraden aus $Z$ mit verschiedenem Punkt auf $b$ berühren genau eine Parabel des Netzes; jede Parallelklasse zerlegt $Z$; $\mathcal N\mapsto\mathcal N^*$ ist eine Bijektion der Netze von $(V,b)$ in $\Pi$ auf die von $(b^*,V^*)$ in $\Pi^*$. | Handbeweis (C) | $q$ ungerade |
| **Satz K (Kreuzmomente zweier disjunkter Netze).** $\sum m=q^4$, $\sum\binom m2=q^3(q-1)/2$, $q^3$ Berührtripel (jedes $q$); $\sum ct=q^4$ (jedes $q$); $\sum\binom{ct}2=q^3(q-1)/2$ und $m\equiv ct$ ($q$ ungerade). Unter (C): $(TT)\Leftrightarrow$ jedes Paar mit $m=1$ berührt sich. | Handbeweis (C); Rechnung wie Satz D, $PG(2,8)$: $\sum\binom{ct}2=14336=8\cdot1792$ | wie angegeben |
| **Lemma K3.** Die Identitäten aus Satz K und Lemma Q entscheiden weder (C) noch (TT). | Handbeweis (C) (eine Verschiebung) | $q\ge3$ |
| **Satz T (Translationspunkt).** Größte Zahl disjunkter Netze $=\lvert T(u,z)\rvert$ für jedes $(u,z)$; (PN) $\Leftrightarrow\lvert T(u,z)\rvert\le q-1$; (TT) für die Elationsnetze $\Leftrightarrow$ das Büschel $T(u,z)$ ist paarweise nur in $u$ geschnitten. | Handbeweis (C) auf Satz 6 (Fable) | $q$ ungerade |
| **Befund 9P.** Ordnung 9, alle 910 Fahnen aller vier Ebenen: $PG(2,9)$ hat an jeder Fahne 648 Parabeln, 8 Netze, $\lvert T\rvert\le8$, $m\le2$. Hall(9), dual, Hughes(9): kein Netz, aber $\lvert T\rvert$ bis 24, 24, 12 und $m$ bis 4, 3, 4. | Rechnung, vollständig | $q=9$ |
| **(PN) und (R) in Ordnung 9.** | Rechnung vollständig an den vier Ebenen; dass es genau vier Ebenen der Ordnung 9 gibt: Literatur (Lam–Kolesova–Thiel 1991, aus dem Gedächtnis) | $q=9$ |
| **Lemma P, Lemma 2, Satz Z, Lemma R2** (Zählidentitäten für Bögen und ergänzbare Schichten). | Handbeweis (C) | Lemma 2, R2: jedes $q$; P, Z: $q$ ungerade |
| **Satz 6′.** Am Translationspunkt $V$: Alle Elationsschichten der Lagen an $V$ sind regulär $\Leftrightarrow$ kein vollständiger $q$-Bogen enthält $V$. | Handbeweis (C) auf Satz E (Nr. 368) und Satz 6 (Fable) | $q$ ungerade |
| **Befund R.** Alle Lagen von $PG(2,5)$, $PG(2,7)$, $PG(2,9)$, Hall(9), dual, Hughes(9); $PG(2,8)$ eine Lage: jede Schicht regulär. | Rechnung, vollständig | wie genannt |
| **Befund D81.** Dickson 81, Lage $((\infty),\{[x=0],\ell_\infty\})$: $G$-invariante Bögen für $\lvert G\rvert=16$ (2 Bögen) und zwei Gruppen der Ordnung 4 (je 18): alle über $a$ ergänzbar, keiner vollständig, alle in den 8 bekannten Schichten. | Rechnung, vollständig für die genannten $G$; $\langle h_i\rangle$ nach 1400 s abgebrochen (8 Bögen, die bekannten), $\langle h_{-1}\rangle$ nach 120 s (0 Bögen) | $q=81$ |
| (R), (PN), (C), (TT) allgemein | **offen** | $q$ ungerade |

---

## Teil 2 · Beweise, Rechnungen, Einordnung

### 1. Bezeichnungen

Fahne $(V,b)$, Senkrechte, $\Omega_b$, Parabel, Netz wie bei Fable. Für eine Parabel $P$ ist $O_P=P\cup\{V\}$ ein Oval mit Tangente $b$ in $V$. Die **Tangenten von $P$** sind die $q$ Tangenten von $O_P$ in den Punkten von $P$; sie liegen in $Z$ (Geraden nicht durch $V$), denn jede Gerade durch $V$ außer $b$ ist eine Senkrechte und Sekante. Für zwei Parabeln: $m(P,P')=\lvert P\cap P'\rvert$, $ct(P,P')$ die Zahl gemeinsamer Tangenten in $Z$. $P,P'$ **berühren sich in $u$**, wenn $u\in P\cap P'$ und die Tangenten in $u$ gleich sind. $T(u,z)$ ist die Menge der Parabeln der Fahne, die die Gerade $z\in Z$ im Punkt $u\in z\cap\Omega_b$ berühren (ein Büschel von Ovalen mit zwei festen Fahnen $(V,b)$, $(u,z)$).

### 2. Lemma B und Satz D: Netze ungerader Ordnung sind selbstdual

**Lemma B (Tangentenbijektion).** Sei $q$ ungerade und $P$ eine Parabel der Fahne $(V,b)$. Jeder Punkt $B\in b\setminus\{V\}$ liegt auf genau einer Tangente von $P$. Also ist $u\mapsto(\text{Tangente in }u)\cap b$ eine Bijektion $P\to b\setminus\{V\}$, und zwei Tangenten von $P$ schneiden sich außerhalb von $b$.

*Beweis.* $B\notin O_P$ liegt auf der Tangente $b$. Ein Punkt außerhalb eines Ovals ungerader Ordnung liegt auf 0 oder 2 Tangenten (Qvist), $B$ also auf genau einer weiteren. $\square$

In gerader Ordnung gehen alle Tangenten von $O_P$ durch den Nukleus, der auf $b$ liegt; Lemma B ist dort falsch.

**Satz D.** Sei $q$ ungerade und $\mathcal N$ ein Parabelnetz der Fahne $(V,b)$. Für je zwei Parabeln $P\ne P'$ von $\mathcal N$ gilt $ct(P,P')=m(P,P')\in\{0,1\}$.

*Beweis.* (i) Lemma Q (Fable §7) für $O_P,O_{P'}$: $\lvert O_P\cap O_{P'}\rvert=m+1$; die Tangenten von $O_P$, die $O_{P'}$ in genau einem Punkt treffen, sind $b$ und die gemeinsamen Tangenten in $Z$ (eine Tangente von $O_P$ in $Z$, die $O_{P'}$ einmal trifft, ist Tangente von $O_{P'}$). Also $m\equiv ct\pmod 2$. Wegen $m\le1$ folgt $ct\ge m$ für jedes Paar.
(ii) Nach Lemma M berührt in jedem der $q$ Punkte von $z\cap\Omega_b$ genau eine Parabel des Netzes die Gerade $z\in Z$, und eine Parabel berührt $z$ höchstens in einem Punkt. Jedes $z\in Z$ ist also Tangente von genau $q$ Parabeln des Netzes, und $\sum_{\{P,P'\}}ct=\lvert Z\rvert\binom q2=q^2\binom q2$.
(iii) Durch jeden Punkt von $\Omega_b$ gehen genau $q$ Parabeln des Netzes (Fable, Beweis von Satz 5 (a)), also $\sum_{\{P,P'\}}m=q^2\binom q2$.
Gleiche Summen und $ct\ge m$ in jedem Summanden geben $ct=m$. $\square$

**Folgerung D′.** Sei $q$ ungerade und $\mathcal N$ ein Netz der Fahne $(V,b)$.

- (a) Je zwei Geraden $z,z'\in Z$ mit $z\cap b\ne z'\cap b$ sind gemeinsame Tangenten genau einer Parabel von $\mathcal N$; zwei Geraden mit gleichem Punkt auf $b$ berühren keine gemeinsame Parabel.
- (b) Die $q$ Parabeln einer Parallelklasse von $\mathcal N$ (paarweise punktfremd; zusammen mit den Senkrechten ist $\mathcal N$ eine affine Ebene auf $\Omega_b$) haben paarweise keine gemeinsame Tangente; ihre Tangentenmengen zerlegen $Z$.
- (c) In der dualen Ebene $\Pi^*$ ist $P^*=\{$Tangenten von $P\}$ eine Parabel der Fahne $(b^*,V^*)$, und $\mathcal N^*=\{P^*:P\in\mathcal N\}$ ist ein Netz dieser Fahne. $\mathcal N\mapsto\mathcal N^*$ ist eine Bijektion, die Disjunktheit erhält; also $\nu_\Pi(V,b)=\nu_{\Pi^*}(b^*,V^*)$, und **(PN) ist selbstdual**. Unter der Bijektion geht (C) in die Aussage (C\*) „Parabeln verschiedener Netze haben höchstens zwei gemeinsame Tangenten“ über, (TT) in (TT\*) „berühren sich zwei Parabeln verschiedener Netze in $u$, so haben sie keine weitere gemeinsame Tangente“.

*Beweis.* (a) Zwei Tangenten einer Parabel haben nach Lemma B verschiedene Punkte auf $b$. Jede Parabel liefert $\binom q2$ Paare, zusammen $q^2\binom q2$ (mit Vielfachheit). Nach Satz D teilen zwei Parabeln höchstens eine Tangente, kein Paar wird also doppelt gezählt. Die Zahl der Paare in $Z$ mit verschiedenem Punkt auf $b$ ist $\binom{q^2}2-q\binom q2=q^2\binom q2$ (durch jeden Punkt von $b\setminus\{V\}$ gehen $q$ Geraden aus $Z$). (b) Satz D mit $m=0$; $q$ Mengen von je $q$ Tangenten, paarweise disjunkt, in $\lvert Z\rvert=q^2$. (c) Die Senkrechten der Fahne $(b^*,V^*)$ sind die Punkte $B\in b\setminus\{V\}$ (als Geraden von $\Pi^*$), $\Omega_{V^*}$ ist $Z$. $P^*$ hat nach Lemma B genau einen Punkt auf jeder Senkrechten, und keine drei Tangenten eines Ovals ungerader Ordnung gehen durch einen Punkt (Qvist). Zwei Parabeln von $\mathcal N^*$ teilen nach Satz D höchstens einen Punkt. Die Rückrichtung ist dieselbe Konstruktion in $\Pi^*$, und die Tangenten von $P^*$ sind die Punkte von $P$. $\square$

**Gerade Ordnung.** In $PG(2,8)$ (Fahne 72/72, 200 der 5950 Netze geprüft) ist $ct\ne m$ in allen 403 200 Paaren innerhalb eines Netzes: Alle Tangenten einer Parabel gehen durch ihren Nukleus auf $b$. Satz D ist damit die erste Stelle, an der (PN) nachweisbar die Ungeradheit benutzt.

### 3. Zwei disjunkte Netze: Momente, (C), (TT)

**Satz K.** Seien $\mathcal N_1,\mathcal N_2$ disjunkte Netze derselben Fahne. Summiert wird über die $q^4$ Paare $(P_1,P_2)\in\mathcal N_1\times\mathcal N_2$.

- (a) Für jedes $q$: $\sum m=q^4$, $\sum\binom m2=q^3(q-1)/2$, $\sum ct=q^4$, und es gibt genau $q^3$ Berührtripel $(P_1,P_2,u)$.
- (b) Für ungerades $q$: $\sum\binom{ct}2=q^3(q-1)/2$, und $m\equiv ct\pmod2$ für jedes Paar.
- (c) Gilt (C), so haben genau $q^3$ Paare $m=1$, $q^3(q-1)/2$ Paare $m=2$, die übrigen $m=0$; und (TT) gilt genau dann, wenn jedes Paar mit $m=1$ sich (in seinem Punkt) berührt.
- (d) (C) gilt genau dann, wenn die Mengen der nicht kollinearen Punktetripel auf drei verschiedenen Senkrechten, die $\mathcal N_1$ bzw. $\mathcal N_2$ überdecken, disjunkt sind. Jedes Netz überdeckt den Anteil $1/(q-1)$ dieser Tripel (das ist Fables Singleton-Schluss).

*Beweis.* (a) Jeder Punkt von $\Omega_b$ liegt auf $q$ Parabeln jedes Netzes: $\sum m=q^2\cdot q\cdot q$. Jedes Punktpaar auf verschiedenen Senkrechten liegt auf genau einer Parabel jedes Netzes, Paare auf einer Senkrechten auf keiner: $\sum\binom m2=q^2\binom q2$. Jedes $z\in Z$ berührt $q$ Parabeln jedes Netzes (Beweis von Satz D (ii)): $\sum ct=q^2\cdot q\cdot q$. Zu jedem $(u,z)$ gibt es in jedem Netz genau eine berührende Parabel (Lemma M): $q^2\cdot q$ Berührtripel. (b) Folgerung D′ (a) in jedem Netz: Jedes Paar von Geraden aus $Z$ mit verschiedenem Punkt auf $b$ ist gemeinsames Tangentenpaar genau einer Parabel jedes Netzes, andere Paare von keiner; $\sum\binom{ct}2=q^2\binom q2$. Parität: Lemma Q wie in Satz D (i). (c) Aus $n_1+2n_2=q^4$, $n_2=q^3(q-1)/2$ folgt $n_1=q^3$. Unter (TT) hat jedes berührende Paar $m=1$ und genau ein Berührtripel; $q^3$ Berührtripel auf $q^3$ Paaren mit $m=1$ heißt: jedes berührt sich. Umgekehrt verbrauchen die $q^3$ Paare mit $m=1$ alle Berührtripel, ein Paar mit $m=2$ berührt sich dann nicht. (d) Zwei Parabeln eines Netzes teilen höchstens einen Punkt, also kein Tripel; ein Netz überdeckt $q^2\binom q3$ Tripel. Nicht kollinear sind $q^3\binom q3-q^2\binom q3=q^2(q-1)\binom q3$ (die $q^2$ Geraden aus $Z$ tragen die kollinearen). $\square$

In $PG(2,8)$ gilt (a) (gerechnet: 4096, 1792, 4096, 512 je Paar disjunkter Netze), (b) nicht: $\sum\binom{ct}2=14336=8\cdot1792$, und 18 277 600 der 40 435 712 Kreuzpaare haben $m\not\equiv ct$. In allen gerechneten Fällen ungerader Ordnung gilt (b) mit Gleichheit (Tabelle §9).

**Lemma K3 (die Momente entscheiden nicht).** Die Identitäten aus Satz K (a), (b) und die Parität verbieten weder ein Paar mit $m=3$ (also (C) verletzt) noch ein berührendes Paar mit $m=2$ ((TT) verletzt).

*Beweis.* Ausgehend von einer Verteilung, die alle Identitäten erfüllt (die aus Satz K (c) mit $ct=m$ in jedem Paar, wie in $PG(2,q)$), ändert die Verschiebung „ein Paar mehr mit $(m,ct)=(3,3)$, drei Paare weniger mit $(2,2)$, drei mehr mit $(1,1)$, eines weniger mit $(0,0)$“ weder die Paarzahl noch $\sum m$, $\sum\binom m2$, $\sum ct$, $\sum\binom{ct}2$ ($3-6+3=0$, $3-3=0$) noch eine Parität. Für (TT): Die Identitäten sagen nicht, welche Paare die $q^3$ Berührtripel tragen; ein Berührtripel von einem Paar $(1,1)$ auf ein Paar $(2,2)$ zu verlegen, ändert keine Summe, und ein berührendes Paar mit $m=2$ hat nach der Parität eine weitere gemeinsame Tangente, also $(2,2)$. $\square$

**Wo die Ungeradheit eingehen muss.** Der Schluss (C) ⇒ (PN) (Singleton, Satz K (d)) und der Schluss (TT) ⇒ (PN) (Schubfach, Fable Satz 3 (b)) benutzen die Ordnung nicht. In $PG(2,8)$ sind (PN), (C) und (TT) falsch (70 disjunkte Netze an einer Fahne; in den 9872 disjunkten Paaren unter 200 geprüften Netzen 2 652 692 Kreuzpaare mit $m\ge3$ und 1 297 608 berührende mit $m\ge2$). Jeder Beweis von (C) oder (TT) muss also eine Aussage benutzen, die in $PG(2,8)$ falsch ist. Die mir bekannten sind Lemma Q, Lemma B, Satz D und Satz K (b). Lemma K3 zeigt, dass sie als Zählaussagen nicht reichen. Ein Beweis müsste sie lokal einsetzen, etwa an einem Paar berührender Parabeln mit Satz D in beiden Netzen zugleich. Das habe ich versucht und nicht geschlossen.

### 4. Satz T: (PN) am Translationspunkt ist eine Büschelschranke

**Satz T.** Sei $q$ ungerade, $V$ ein Translationspunkt (Elationsgruppe $E_V$ der Ordnung $q^2$) und $(V,b)$ eine Fahne.

- (a) Für jedes $u\in\Omega_b$ und jede Gerade $z\in Z$ durch $u$ ist die Zahl der Parabeln der Fahne gleich $q^2\lvert T(u,z)\rvert$, und die größte Zahl paarweise disjunkter Netze ist $\lvert T(u,z)\rvert$. Also: **(PN) an $(V,b)$ $\Leftrightarrow\lvert T(u,z)\rvert\le q-1$** für ein (jedes) $(u,z)$.
- (b) (TT) für die Elationsnetze an $(V,b)$ ist gleichwertig mit: Je zwei Ovale aus $T(u,z)$ teilen außer $V$ nur $u$ (für jedes $(u,z)$). Dann gilt (PN) nach dem Schubfach.

*Beweis.* (a) Nach Fable Satz 6 (c) zerlegen die Elationsbahnen die Parabeln der Fahne in Netze. Jedes Netz enthält nach Lemma M genau eine Parabel aus $T(u,z)$, verschiedene Bahnen verschiedene. Also ist die Zahl der Bahnen $\lvert T(u,z)\rvert$, und $k$ disjunkte Netze enthalten $k$ verschiedene Parabeln aus $T(u,z)$. (b) Zwei Parabeln aus $T(u,z)$ liegen in verschiedenen Bahnen, also in disjunkten Netzen; (TT) für diese Netze ist genau die Aussage. $\square$

In $PG(2,q)$ ist $T(u,z)$ das Büschel der $q-1$ nicht ausgearteten Kegelschnitte, die $b$ in $V$ und $z$ in $u$ berühren (gerechnet: $\max\lvert T\rvert=q-1$ für $q=5,\dots,13$), je zwei schneiden sich nur in $V$ und $u$. In $PG(2,8)$ ist $\lvert T(u,z)\rvert=70$. Satz T verschärft Fables Satz 6 (c) („Zahl der Parabeln einer Translationsebene“) auf ein einzelnes Büschel: Es genügt, die Ovale mit zwei festen Fahnen zu zählen. Für `tw27` an $((\infty),\ell_\infty)$ folgt aus $\nu=2$ (Nr. 368, 369) $\lvert T(u,z)\rvert=2$; in der dualen Hall-Ebene der Ordnung 9 hat jede Fahne am Translationspunkt keine Parabel (gerechnet, §9), passend zu „keine Schicht“.

**Befund 9P: Die Fassungen ohne Netze sind falsch.** Ordnung 9, alle 910 Fahnen jeder Ebene (Tabelle §9): In $PG(2,9)$ hat jede Fahne 648 Parabeln (alle Kegelschnitte), 8 Netze, $\lvert T\rvert\le8$, $m\le2$, kein berührendes Paar mit $m\ge2$. In Hall(9) hat jede Fahne höchstens 216 Parabeln (also nie mehr als $q^2(q-1)=648$), aber an 900 Fahnen ein Büschel mit mehr als $q-1$ Ovalen (bis 24), Paare mit bis zu 4 gemeinsamen Punkten und berührende Paare mit $m\ge2$; ebenso in der dualen Hall-Ebene (bis 24, $m\le3$ an den Fahnen mit 216 Parabeln) und in Hughes(9) (bis 12 an 702 Fahnen, $m$ bis 4). Keine dieser drei Ebenen hat ein Netz. Also sind die Büschelschranke für beliebige Fahnen, „zwei Parabeln einer Fahne teilen höchstens zwei Punkte“ und „berührende Parabeln teilen keinen weiteren Punkt“ in ungerader Ordnung falsch; (PN), (C), (TT) gelten in Ordnung 9 (in drei Ebenen leer). Am Translationspunkt fallen nach Satz T Büschelschranke und (PN) zusammen; ein Beweis an beliebigen Punkten muss die Netzeigenschaft benutzen.

### 5. (R): Was eine Schicht irregulär macht

Sei $S$ eine Schicht der Lage $(V,\{a,b\})$. Für einen Bogen $K$ und einen Punkt $A\in(a\cup b)\setminus\{V\}$ sei $n_A(K)$ die Zahl der Geraden durch $A$ außer $a,b$, die $K$ in genau einem Punkt treffen.

**Lemma P (Parität eines Bogens).** Für jedes $q$ hat ein Bogen der Form in jedem Punkt genau zwei Tangenten in $Z$, und $\sum_{A\in a\setminus V}n_A(K)=\sum_{B\in b\setminus V}n_B(K)=2(q-1)$. Für ungerades $q$ ist jedes $n_A(K)$ gerade, und $A$ ergänzt $K$ genau dann, wenn $n_A(K)=q-1$.

*Beweis.* Durch $u\in K$ gehen die sichtbare Gerade, $q-2$ Sekanten und zwei Geraden aus $Z$, die $K$ nur in $u$ treffen; jede trifft $a$ und $b$ in genau einem Punkt außer $V$. Die $q$ Geraden durch $A$ außer $a$ treffen $K$ zusammen $(q-1)$-mal, je 0-, 1- oder 2-mal; die Zahl der Einser ist $\equiv q-1\equiv0$. $A$ ergänzt genau dann, wenn keine Gerade zweimal trifft, also $q-1$ Einser und eine Null. $\square$

**Lemma 2 (Tangentenpaarung in einer Schicht).** Für jedes $q$: Jede Gerade $z\in Z$ durch einen sichtbaren Punkt $u$ berührt genau zwei Bögen der Schicht in $u$. Also ist $\sum_K n_A(K)=2q(q-1)$ für jeden Punkt $A$.

*Beweis.* Durch $u$ gehen $q$ Bögen; jeder deckt mit $u$ die $q-2$ Paare $(u,w)$, $w$ auf den anderen sichtbaren Geraden. Die $q-2$ übrigen sichtbaren Punkte von $z$ liegen je auf genau einem Bogen durch $u$, jeder Bogen trifft $z$ außer in $u$ höchstens einmal. Also treffen $q-(q-2)=2$ Bögen $z$ nur in $u$. Durch $A$ gehen $q$ Geraden aus $Z$ mit je $q-1$ sichtbaren Punkten. $\square$

**Die drei Arten der Irregularität.** Für ungerades $q$ hat jeder Bogen höchstens einen Ergänzungspunkt (Lemma 1). $S$ ist genau dann nicht regulär, wenn

- (I1) ein Bogen nicht ergänzbar ist; gleichwertig: $K\cup\{V\}$ ist ein **vollständiger $q$-Bogen** (ein Punkt $X$ mit $K\cup\{V,X\}$ Bogen liegt auf einer Geraden durch $V$, die $K$ nicht trifft, also auf $a$ oder $b$); oder
- (I2) alle Bögen ergänzbar sind, aber nicht alle auf derselben Seite (gemischt); oder
- (I3) alle Bögen über $a$ ergänzbar sind (oder alle über $b$), aber zwei Bögen mit gleichem Ergänzungspunkt einen sichtbaren Punkt teilen ((R1) ohne (R2)).

**Satz Z (ergänzbare Schichten).** Sei $q$ ungerade und jeder Bogen von $S$ über $a$ ergänzbar, $E(K)$ der Ergänzungspunkt, $O_K=K\cup\{V,E(K)\}$, $S_A=\{K:E(K)=A\}$, $\beta(K)$ der Schnitt der Tangente von $O_K$ in $E(K)$ mit $b$.

- (a) Jeder Punkt $B\in b\setminus\{V\}$ ist $\beta(K)$ für genau $q$ Bögen.
- (b) $\lvert S_A\rvert=2q-2e_A/(q-1)$, wobei $e_A$ die Zahl der $K\notin S_A$ ist, für die $A$ ein äußerer Punkt von $O_K$ ist. Insbesondere $\lvert S_A\rvert\le2q$ (Fable §7.2), und $\lvert S_A\rvert=q$ genau dann, wenn $e_A=q(q-1)/2$.

*Beweis.* (a) $B$ liegt auf der Tangente $b$ von $O_K$, also auf genau einer weiteren Tangente $t$ (Qvist). Die übrigen Geraden durch $B$ außer $b$ sind Sekanten oder Passanten von $O_K$; eine Sekante durch $E(K)$ trifft $K$ einmal, jede andere Sekante zweimal. Ist $\beta(K)=B$, so ist $t=BE(K)$ und $n_B(K)=0$; sonst ist $t$ Tangente in einem Punkt von $K$ und $BE(K)$ eine Sekante, $n_B(K)=2$. Mit Lemma 2: $2(q^2-c_B)=2q(q-1)$, $c_B=q$. (b) Für $K\in S_A$ ist $n_A(K)=q-1$. Für $K\notin S_A$ ist $a$ die Sekante $VE(K)$ von $O_K$, $A$ liegt nicht auf $O_K$, und $n_A(K)$ ist die Zahl der Tangenten von $O_K$ durch $A$: 2, wenn $A$ äußerer, 0, wenn $A$ innerer Punkt ist. Lemma 2: $(q-1)\lvert S_A\rvert+2e_A=2q(q-1)$. $\square$

**Lemma R2.** Sei jeder Bogen von $S$ über $a$ ergänzbar. In einem sichtbaren Punkt $u$ hat jeder der $q$ Bögen $K\ni u$ zwei Tangenten in $Z$: die „Sehne“ $uE(K)$ und die Tangente von $O_K$ in $u$. Nach Lemma 2 ist jede der $q$ Geraden aus $Z$ durch $u$ genau zweimal Tangente. Folgende Aussagen sind gleichwertig: (R2) in $u$; die Sehnenabbildung $K\mapsto uE(K)$ ist injektiv; die Ovaltangentenabbildung ist injektiv; keine zwei ergänzten Ovale $O_K,O_{K'}$ berühren sich in $u$; $\lvert T_S(u,z)\rvert=1$ für jede Gerade $z\in Z$ durch $u$ (die Zahl der $O_K$, die $z$ in $u$ berühren). Gilt für jedes $q$.

*Beweis.* (R2) in $u$ heißt, dass die Bögen durch $u$ verschiedene $E(K)$ haben, also verschiedene Sehnen. Der bipartite Graph „Bögen durch $u$ – Geraden durch $u$“ ist 2-regulär und die Vereinigung von Sehnen- und Ovaltangentenzuordnung. Ist eine davon eine perfekte Paarung, so auch die andere. $\square$

(I3) heißt also: Zwei ergänzte Ovale der Schicht berühren sich in einem sichtbaren Punkt. Eine Verschärfung von Satz D auf „fast-Netze“ $S^+$ würde (I3) ausschließen. Ich habe sie nicht: Ohne (R2) teilen zwei Ovale $O_K,O_{K'}$ mit $E(K)=E(K')$ bis zu zwei Punkte außerhalb von $V$, und Lemma Q gibt dann nur $ct\equiv m$, nicht $ct\ge m$.

**Satz 6′ (Translationspunkt).** Sei $q$ ungerade, $V$ ein Translationspunkt. Für einen Bogen der Form $K$ der Lage $(V,\{a,b\})$ ist die Elationsschicht $E_VK$ (Satz E, Nr. 368) genau dann regulär, wenn $K\cup\{V\}$ kein vollständiger $q$-Bogen ist. Also: **Alle Elationsschichten an $V$ sind regulär genau dann, wenn kein vollständiger $q$-Bogen $V$ enthält.**

*Beweis.* Ist $K$ ergänzbar, so ist $E_VK$ nach Fable Satz 6 (a) regulär. Ist $E_VK$ regulär, so ist $K$ nach (R1) ergänzbar. Nach (I1) ist „nicht ergänzbar“ dasselbe wie „$K\cup\{V\}$ vollständig“. Jeder $q$-Bogen durch $V$ hat in $V$ genau zwei Tangenten, liegt also in genau einer Lage an $V$ als $K\cup\{V\}$. $\square$

Am Translationspunkt ist (R) für Elationsschichten also die Frage, ob eine Ebene mit Translationspunkt $V$ einen vollständigen $q$-Bogen durch $V$ hat. Ob jede Schicht an einem Translationspunkt eine Elationsschicht ist, ist offen (Fable (T′)).

**Widerspricht Irregularität der Ungeradheit?** Ich sehe keinen Widerspruch.

- (I1) braucht einen vollständigen $q$-Bogen. Die gibt es in ungerader Ordnung: In Hall(9) und dual je 699 840 Bögen der Form mit $K\cup\{V\}$ vollständig, also je 77 760 vollständige 9-Bögen, in Hughes(9) 454 896 bzw. 50 544 (§9; ihr Vorkommen steht schon im dritten Durchgang, [ohne (E)](STAERKE5_OHNE_E_FABLE.md)). Sie liegen in keiner Schicht, weil diese Ebenen keine Schicht haben.
- (I2) und (I3) sind mit allen Identitäten aus Lemma P, Lemma 2 und Satz Z verträglich. Für (I2) heben sich die Beiträge beider Seiten in $\sum_AT_A$ genau weg, und Satz Z (b) erlaubt jedes $\lvert S_A\rvert\in[0,2q]$ mit passendem $e_A$.
- Die Ungeradheit geht in (R) nur über Lemma 1 (eindeutiger Ergänzungspunkt), Lemma P und Qvist in Satz Z ein. In $PG(2,8)$ gilt (R) ebenfalls (alle 5950 Schichten $a$- und $b$-regulär; hier mit zweitem Programm bestätigt). Die Ungeradheit ist für (R) also nicht nötig.

Fables Relaxation (drei Zusatzgeraden, $q\le13$) zeigt, dass ein Beweis von (R) benutzen muss, dass dem Bogen genau ein Punkt zum Oval fehlt.

### 6. (R): Rechnungen

Gerechnet mit eigenem Programm [`fahne.c`](../../scripts/fernziel/staerke5_r_pn/fahne.c) (Modus `lage`): alle Bögen der Form jeder Lage (Tiefensuche), je Bogen die Ergänzungspunkte auf $a$ und $b$, alle Schichten (exakte Überdeckung), jede Schicht auf $a$-, $b$-Regularität, gemischt und (R1) ohne (R2).

| Ebene | Lagen | Bögen der Form | davon $K\cup V$ vollständig (Lagen) | Schichten | regulär |
|---|---|---|---|---|---|
| $PG(2,5)$ | 465 | 93 000 | 0 | 3 720 | 3 720 |
| $PG(2,7)$ | 1 596 | 938 448 | 0 | 19 152 | 19 152 |
| $PG(2,9)$ | 4 095 | 5 307 120 | 0 | 65 520 | 65 520 |
| Hall(9) | 4 095 | 1 574 640 | 699 840 (3 330) | 0 | – |
| Hall(9) dual | 4 095 | 1 574 640 | 699 840 (4 050) | 0 | – |
| Hughes(9) | 4 095 | 707 616 | 454 896 (3 900) | 0 | – |
| $PG(2,8)$, Lage 72/64/72 | 1 | 4 480 (alle beidseitig ergänzbar) | 0 | 5 950 | 5 950 ($a$- und $b$-regulär) |

In $PG(2,q)$, $q=5,7,9$, hat jede Lage genau $2(q-1)$ Schichten (Fable Satz 5; Nr. 368). Die Höchstzahlen je Lage in Ordnung 9 (1 080, 408, 324) stimmen mit Nr. 363 überein, „keine Schicht in Ordnung 9 außer $PG(2,9)$“ mit Nr. 368. In der dualen Hall-Ebene hat keine der 45 Lagen am Translationspunkt einen Bogen: Nach Satz E wäre jede Elationsbahn eine Schicht (gerechnet für die Lage 90/81/90 und für alle 10 Fahnen dort, §9).

Da es genau vier projektive Ebenen der Ordnung 9 gibt (Literatur), gilt **(R) in Ordnung 9**: vollständig gerechnet, in drei Ebenen leer.

**Dickson-Ebene der Ordnung 81** ([`dickson81.c`](../../scripts/fernziel/staerke5_r_pn/dickson81.c)). Halbkörper $GF(9)^2$, $(a,b)\circ(c,d)=(ac+j(bd)^3,ad+bc)$, $j$ Nichtquadrat; das Programm prüft kommutativ, distributiv, nullteilerfrei, nicht assoziativ. Lage $((\infty),\{a=[x=0],b=\ell_\infty\})$, $(\infty)$ ist Translationspunkt. Eine volle Suche aller Bögen der Form ist mit meinem Verfahren nicht machbar. Gesucht sind die Bögen, die unter einer Gruppe $G$ festbleiben. $G$ wird aus $h_l:(x,y)\mapsto(lx,l^2y)$ ($l^4=1$) und den Automorphismen $\varphi_k:(a,b)\mapsto(a^3,kb^3)$ erzeugt; jede Erzeugende wird an allen 6561 Geraden als Kollineation geprüft. Am Translationspunkt ist jeder gefundene Bogen nach Satz 6′ ergänzbar oder ein Gegenbeispiel zu (R).

| $G$ (Maske) | $\lvert G\rvert$ | Bahnen auf den 80 sichtbaren Geraden | Knoten | $G$-invariante Bögen | über $a$ ergänzbar | vollständig | neue Elationsschichten |
|---|---|---|---|---|---|---|---|
| alle 5 Erzeugenden (31) | 16 | 7 | 19 | 2 | 2 | 0 | 0 |
| $\langle\varphi_k,\varphi_{k'}\rangle$ (24) | 4 | 23 | 490 333 | 18 | 18 | 0 | 0 |
| $\langle\varphi_k\rangle$ (8) | 4 | 23 | 490 333 | 18 | 18 | 0 | 0 |
| $\langle\varphi_{k'}\rangle$ (16) | 4 | 23 | 490 333 | 18 | 18 | 0 | 0 |
| $\langle h_i\rangle$ (6) | 4 | 20 | abgebrochen nach 1400 s, 47,6 Mio. | 8 (bis dahin) | 8 | 0 | 0 (genau die 8 bekannten) |
| $\langle h_{-1}\rangle$ (1) | 2 | 40 | abgebrochen nach 120 s, 8,6 Mio. Knoten, 0 Bögen | – | – | – | – |

„Neue Elationsschichten“: Jeder gefundene Bogen wird auf die Normalform seiner Elationsbahn $\{f+x\circ m+t\}$ gebracht und mit den acht bekannten Schichten $(x\circ\mu)\circ x+m\circ x+t$ (Nr. 368, Folgerung H) verglichen. Alle gefundenen Bögen liegen in bekannten Schichten. Der Lauf zu $\langle h_i\rangle$ liegt außerhalb von `run_all.sh` ([Protokoll](../../scripts/fernziel/staerke5_r_pn/dickson81_langlauf_hi.txt)); er ist unvollständig und fand bis zum Abbruch genau die acht bekannten Bögen $(x\circ\mu)\circ x$.

**Nicht gerechnet: Ordnung 25, 27, 49.** Die volle Aufzählung der Parabeln einer Fahne in $PG(2,25)$ lief über 9 CPU-Minuten ohne Ergebnis und wurde abgebrochen; für Ordnung 25 und 27 bleiben die Daten aus Nr. 362, 368, 369 (alle Schichten der gerechneten Lagenbahnen, alle regulär nach Fable §4). Für Ordnung 49 gibt es keine echten Halbkörper (Primzahlquadrat $p^2$, $p\ge5$: jeder Halbkörper der Ordnung $p^2$ ist ein Körper, aus dem Gedächtnis). Eine Tiefensuche ohne Gruppe ist dort weit jenseits einer Stunde; Fastkörper- und andere Translationsebenen der Ordnung 49 habe ich nicht gebaut. Eine Gruppenreduktion wie bei Dickson 81 wäre der Weg; das ist ein eigener Lauf.

### 7. Was nicht trägt

1. **Ebenenfassungen von (C), (TT), Büschelschranke**: falsch in Ordnung 9 (Befund 9P). Eine Aussage über beliebige Parabeln einer Fahne reicht nicht; es braucht die Netze.
2. **Momente** (Satz K) entscheiden weder (C) noch (TT) (Lemma K3). Mit Satz D bekommt man für $m$ und $ct$ dieselben zwei Momente; das dritte Moment $\sum\binom m3$ ist genau die Zahl gemeinsam überdeckter Tripel (Satz K (d)) und damit (C) selbst.
3. **Dualität** (Folgerung D′) verdoppelt die Aussagen, beweist aber keine: (C) und (C\*) sind verschiedene Aussagen über dasselbe Paar von Netzen, und (PN) geht in sich über.
4. **(R1) ⇒ (R2)** über Satz-D-artige Zählung: Ohne (R2) haben die ergänzten Ovale paarweise bis zu zwei gemeinsame Punkte; die Parität gibt dann keine Ungleichung $ct\ge m$, und die Summen schließen nicht.

### 8. Einordnung: welche Aussage ist näher an einem Beweis?

**(PN) ist näher.** Gründe:

- Die Ungeradheit, die (PN) nach $PG(2,8)$ braucht, geht nachweisbar über Satz D ein, eine scharfe Identität, die in $PG(2,8)$ in jedem Paar fällt. Für (R) gibt es keine solche Stelle: (R) gilt auch in $PG(2,8)$.
- (PN) ist selbstdual (Folgerung D′), und am Translationspunkt reduziert Satz T sie auf ein Büschel mit zwei festen Fahnen. In $PG(2,q)$ ist das Büschel ein Kegelschnittbüschel mit $q-1$ Gliedern; eine Schranke für Ovale mit zwei festen Fahnen ist eine endliche Frage über eine kleine Konfiguration.
- (PN) gilt in allen gerechneten Fällen und in Ordnung 9 vollständig. Der fehlende Schritt ist eine Packungsaussage über zwei Netze ((C), (TT) oder eine andere), die die Netzeigenschaft beider Netze benutzt.
- (R) enthält den Bogenteil von (E) (Fable Satz 4) und am Translationspunkt die Frage nach vollständigen $q$-Bögen durch $V$ (Satz 6′). Vollständige $q$-Bögen gibt es in ungerader Ordnung; die Aussage muss also die Schicht benutzen, und dafür habe ich nur die Identitäten aus §5, die irreguläre Schichten nicht ausschließen.

Das ist eine Einschätzung. Bewiesen ist keine der beiden Aussagen, auch nicht für eine Klasse über $PG(2,q)$ hinaus.

### 9. Rechnungen und Reproduktion

Lauf-ID `STAERKE5-R-PN`, 24.12.2026, Modell-/Theoriearbeit, kein Suchlauf nach Covering Arrays. Zielzelle: $CA(q^5;5,q+2,q)$, $q$ ungerade, über (SS) ⇒ (D3) (Nr. 364). Python 3.13.18, gcc 13.3.0 (`-O2`), Intel Xeon 2,10 GHz, 4 Threads, Rechnungen einfädig. `run_all.sh`: etwa 4 min. Längste Einzelrechnung in `run_all.sh`: $PG(2,9)$ alle Lagen, etwa 70 s. Außerhalb von `run_all.sh`: Dickson 81 mit $\langle h_i\rangle$, Zeitgrenze 1400 s (abgebrochen, 47,6 Mio. Knoten), und Vorläufe mit Zeitgrenze 120 s; keine Einzelrechnung über 1 h. Durchsatz der Dickson-Suche: etwa 30 000 Knoten/s.

Dateien unter [`scripts/fernziel/staerke5_r_pn/`](../../scripts/fernziel/staerke5_r_pn/):

- [`ebenen.py`](../../scripts/fernziel/staerke5_r_pn/ebenen.py): baut $PG(2,q)$ ($q=5,7,8,9,11,13,25,27$), Hall(9), Hughes(9), die Fastkörper-Ebene 25, `tw27` ($x*m=xm+x^3m^9$) und Duale als Geradenlisten und prüft die Axiome jeder Ebene.
- [`fahne.c`](../../scripts/fernziel/staerke5_r_pn/fahne.c): Modus `parab` (Parabeln, $m$, $ct$, $T(u,z)$, Berührpaare, Netze durch exakte Überdeckung, Satz D in jedem Netz, Satz K und (C), (TT), Parität für jedes Paar disjunkter Netze; je Fahne höchstens 200 Netze geprüft), Modus `datei` (dasselbe für eine Parabelliste), Modus `lage` (§6). Jede Parabel, jeder Bogen, jedes Netz und jede Schicht wird an der Geradenliste nachgeprüft; jede Abweichung zählt in „Fehler“.
- [`tw27netze.py`](../../scripts/fernziel/staerke5_r_pn/tw27netze.py): die 1458 Parabeln $\pm x^4+x*m+t$ der zwei bekannten Netze von `tw27`.
- [`dickson81.c`](../../scripts/fernziel/staerke5_r_pn/dickson81.c): §6; [`dickson81_langlauf_hi.txt`](../../scripts/fernziel/staerke5_r_pn/dickson81_langlauf_hi.txt): Protokoll des Laufs zu $\langle h_i\rangle$.
- [`run_all.sh`](../../scripts/fernziel/staerke5_r_pn/run_all.sh), [`output.txt`](../../scripts/fernziel/staerke5_r_pn/output.txt), [`SHA256SUMS`](../../scripts/fernziel/staerke5_r_pn/SHA256SUMS).

**(PN)-Rechnungen, eine Fahne $((\infty),\ell_\infty)$:**

| Ebene | Parabeln | Netze | Paare im Netz mit $ct\ne m$ | disjunkte Netzpaare | je Paar $\sum m$, $\sum\binom m2$, $\sum ct$, $\sum\binom{ct}2$, Berührtripel | Kreuzpaare $m\ge3$ / berührend $m\ge2$ / $m\not\equiv ct$ |
|---|---|---|---|---|---|---|
| $PG(2,5)$ | 100 | 4 | 0 von 1 200 | 6 | 625, 250, 625, 250, 125 | 0 / 0 / 0 |
| $PG(2,7)$ | 294 | 6 | 0 von 7 056 | 15 | 2401, 1029, 2401, 1029, 343 | 0 / 0 / 0 |
| $PG(2,9)$ | 648 | 8 | 0 von 25 920 | 28 | 6561, 2916, 6561, 2916, 729 | 0 / 0 / 0 |
| $PG(2,11)$ | 1 210 | 10 | 0 von 72 600 | 45 | 14641, 6655, 14641, 6655, 1331 | 0 / 0 / 0 |
| $PG(2,13)$ | 2 028 | 12 | 0 von 170 352 | 66 | 28561, 13182, 28561, 13182, 2197 | 0 / 0 / 0 |
| `tw27` (2 bekannte Netze) | 1 458 | 2 | 0 von 530 712 | 1 | 531441, 255879, 531441, 255879, 19683 | 0 / 0 / 0 |
| $PG(2,8)$ | 4 480 | 5 950 (200 geprüft) | 403 200 von 403 200 | 9 872 | 4096, 1792, 4096, **14336**, 512 | 2 652 692 / 1 297 608 / 18 277 600 |

**Ordnung 9, alle 910 Fahnen** (Signatur: Parabeln, $\max m$, $\max\lvert T\rvert$, berührende Paare mit $m\ge2$, Netze: Zahl der Fahnen):

| Ebene | Signaturen | Netze |
|---|---|---|
| $PG(2,9)$ | (648, 2, 8, 0, 8): 910 | 7 280, Satz D in allen |
| Hall(9) | (96, 4, 12, 192, 0): 810; (216, 4, 24, 864, 0): 90; (0, 0, 0, 0, 0): 10 | 0 |
| Hall(9) dual | (96, 4, 12, 192, 0): 810; (216, 3, 24, 864, 0): 90; (0, 0, 0, 0, 0): 10 (die Fahnen am Translationspunkt) | 0 |
| Hughes(9) | (54, 4, 6, 54, 0): 52; (36, 4, 12, 60, 0): 702; (0, 0, 0, 0, 0): 156 | 0 |

**Kontrollen.** Jede Ebene wird beim Bau und beim Einlesen gegen die Axiome geprüft. Jeder Abschnitt der Ausgabe endet mit „Fehler 0“. Die Zahlen $q^2(q-1)$ Parabeln je Fahne und $q-1$ Netze in $PG(2,q)$ (Fable Satz 5) sowie 4480 Parabeln und 5950 Netze in $PG(2,8)$ (Nr. 367, Fable Befund 8) werden reproduziert. Satz K (a) ist in allen Fällen erfüllt, in $PG(2,8)$ eingeschlossen; das prüft die Netzaufzählung. In Dickson 81 findet jede Suche die bekannten Bögen, die unter $G$ festbleiben, und jeder gefundene Bogen wird an allen Punktpaaren nachgeprüft.

**Was die Rechnung nicht prüft.** Dass Hall(9), Hughes(9), `tw27` und die Dickson-Ebene die Ebenen dieses Namens sind, steht auf der Bauart (geprüft: Ebenenaxiome; die Höchstzahlen der Bögen je Lage in Ordnung 9 stimmen mit Nr. 363 überein). Die Ordnung-9-Aussagen über „alle Ebenen“ stehen auf der Klassifikation (Literatur). In $PG(2,8)$ sind von 5950 Netzen 200 auf Satz D und Satz K geprüft. Dickson 81 ist nur für $G$-invariante Bögen und eine Lagenart vollständig. Satz D, Folgerung D′, Satz K, Lemma K3, Satz T, Lemma P, Lemma 2, Satz Z, Lemma R2 und Satz 6′ sind Handbeweise ohne Gegenlese.

**Reproduktion.** `cd scripts/fernziel/staerke5_r_pn && sha256sum -c SHA256SUMS && ./run_all.sh | diff -u output.txt -` (Laufzeiten gehen auf stderr; die Ausgabe ist bytegleich zu erwarten).

---

## Teil 3 · Was sich ergibt (Vorschläge, nicht ausgeführt)

1. **Gegenlese** von Satz D, Folgerung D′, Satz T und Satz Z durch eine andere Modellfamilie. Die Beweise sind kurz und brauchen nur Qvist, Lemma M und Lemma Q.
2. **Büschelschranke am Translationspunkt (Satz T)** in einer Klasse beweisen, etwa für Halbkörperebenen: Ovale durch $(\infty)$ mit Tangente $\ell_\infty$, durch $(0,0)$ mit Tangente $y=0$, also Funktionen $f$ mit $f(0)=0$, $f(x)\ne0$ für $x\ne0$, $\lvert\{f=x\circ m+t\}\rvert\le2$. Gerechnet für einzelne Ebenen: ein Büschel statt aller Parabeln, also um den Faktor $q^2$ kleiner als Fables Satz 6 (c).
3. **(TT) über Satz D in beiden Netzen**: An einem Berührpunkt $u$ zweier Parabeln aus disjunkten Netzen liefert Folgerung D′ (a) in jedem Netz für jede weitere Gerade eine eindeutige Partnerparabel. Ein Zählargument über die $q-1$ übrigen Geraden durch $u$ könnte die zweite gemeinsame Tangente ausschließen. Nicht geschlossen.
4. **Dickson 81, $\langle h_i\rangle$ und $\langle h_{-1}\rangle$** mit besserer Ordnung der Bahnen oder mit Elationsnormalform (Bögen mit $f(1)=f(2)=0$, Faktor $q^2$) vollständig rechnen. Dann wären alle Elationsschichten mit dieser Symmetrie bekannt.

## Credit

Satz F, Lemma M, Lemma Q, Satz 3–6, die Reduktion auf (R) und (PN), (C), (TT), Befund 8: Fable (Nachtrag 236). Satz E, Satz H, Folgerung H, die bekannten Schichten der Ordnung 27 und 81: Fable und Gegenleser (Nr. 368, 369). Lemma 1: Sol (Nr. 360). Qvist, Segre, Klassifikation der Ebenen der Ordnung 9: Literatur. Hier neu für das Repo (Opus): Lemma B, Satz D, Folgerung D′ (Dualität der Netze, (PN) selbstdual), Satz K (c), (d) und die Kreuzmomente in (a), (b), Lemma K3, Satz T, Befund 9P, Lemma P, Lemma 2, Satz Z, Lemma R2, Satz 6′, die Ordnung-9-Rechnungen auf Fahnenebene, die Dickson-81-Suche nach $G$-invarianten Bögen, zweites Programm zu Befund 8.

## HANDOVER

```text
branch: claude/quirky-dirac-j40rh8 (von main 026776d)
commit: siehe PR
target: CA(q^5;5,q+2,q), q ungerade: Ebenenaussagen (R) und (PN) aus STAERKE5-SS; Theorie und Modellrechnung, kein Suchlauf
ergebnis: (R) und (PN) nicht bewiesen, kein Gegenbeispiel.
  (PN): Satz D (Netz, q ungerade: ct = m je Paar; Tangentenmengen = Netz der dualen Fahne, (PN) selbstdual); Satz K (Kreuzmomente);
  Lemma K3 (Momente entscheiden (C), (TT) nicht); Satz T (Translationspunkt: (PN) <=> |T(u,z)| <= q-1). PG(2,8): Satz D in 403200/403200 Paaren falsch.
  Ordnung 9, alle Fahnen: Ebenenfassungen falsch (Hall(9) |T| bis 24, m bis 4), dort kein Netz.
  (R): drei Arten der Irregularitaet, Satz Z, Lemma R2, Satz 6' (Elationsschichten regulaer <=> kein vollstaendiger q-Bogen durch V).
  Daten: Ordnung 9 alle Lagen aller vier Ebenen (65520 Schichten, alle regulaer), PG(2,5), PG(2,7) alle Lagen; Dickson 81 G-invariante Boegen
  (|G| = 16, 4, 4): alle ergaenzbar, nur die 8 bekannten Schichten. Urteil: (PN) naeher an einem Beweis (Einschaetzung).
live_record: keiner
run_log (letzte 3, unveraendert): LEMMA-Z-FC0 | STAERKE5-SS | GUNUGANTI-PILOT
gate_status: verifiers SHA 3/3, test_verifiers 23/23, git diff main -- verifiers/ leer; run_all.sh Exit 0, "Fehler 0" in 33 Abschnitten, zwei Laeufe bytegleich
files: 9 neu (1 Bericht, 8 unter scripts/fernziel/staerke5_r_pn/) / 1 geaendert (docs/ANSAETZE.md, Zeile STAERKE5) / geschuetzte Pfade leer
deviations: THEOREMS, RUN_LOG, STATUS, FERNZIEL laut Auftrag nicht geaendert (weicht von AGENTS.md §2 ab); keine Gegenlese; keine Literatursuche;
  Ordnung 25, 27, 49 nicht gerechnet (PG(2,25) Fahne > 9 CPU-min abgebrochen); Dickson 81 nur G-invariant, <h_i> nach 1400 s, <h_-1> nach 120 s abgebrochen;
  PG(2,8) Satz D/K an 200 von 5950 Netzen; Budget: run_all.sh zweimal je 230 s, Langlauf 1400 s, Vorlaeufe ca. 25 min
unverified: Lemma B, Satz D, Folgerung D', Satz K, Lemma K3, Satz T, Lemma P, Lemma 2, Satz Z, Lemma R2, Satz 6' (Handbeweis C, nicht gegengelesen);
  (R), (PN), (C), (TT) (Vermutung); Qvist, Klassifikation Ordnung 9, Halbkoerper der Ordnung p^2 (Literatur, aus dem Gedaechtnis); Namen der Ebenen (Bauart)
repro: cd scripts/fernziel/staerke5_r_pn && sha256sum -c SHA256SUMS && ./run_all.sh | diff -u output.txt -
sha256 (output.txt): 85e6f84190f00024dabc1a6b1bf88427b3951658eeb77cea1f575d4f530503ee
decision_question: Was zuerst? (kein Tabellenwert in allen Optionen)
  A: Fremdgegenlese Satz D, Folgerung D', Satz T, Satz Z; Formel ct(P,P') = m(P,P') im Netz; Vorhersage: haelt (Rechnung q <= 13, tw27 ohne Abweichung).
  B: Buendel am Translationspunkt rechnen (Funktionen f, f(0)=0, f != 0 sonst, <= 2 Punkte je Gerade); Formel |T(u,z)| = nu; Vorhersage: tw27 2, Dickson 81 8.
  C: Dickson 81 <h_i>, <h_-1> vollstaendig mit Elationsnormalform f(1) = f(2) = 0; Vorhersage: alle Boegen ergaenzbar, keine neue Schicht.
```
