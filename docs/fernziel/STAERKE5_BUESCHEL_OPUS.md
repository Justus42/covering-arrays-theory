# Stärke 5: die Büschelschranke am Translationspunkt – Parabeln sind planare Funktionen, der quadratische Teil ist beschränkt, Ordnung 25, 27, 49, 81 gerechnet

24.12.2026 · STAERKE5-BUESCHEL · Opus (Claude Code) · Basis `c8e42e4` (main nach Merge #729) · Handbeweise **nicht gegengelesen (C)**, Rechnungen mit Befehl in §9.

Bezug: [(R) und (PN)](STAERKE5_R_PN_OPUS.md) (Opus, Nachtrag 239) mit Lemma B, Satz D, Satz T; [(SS)](STAERKE5_SS_FABLE.md) (Fable, Nachtrag 236) mit Lemma M, Lemma Q, Satz 6. Begriffe (Fahne $(V,b)$, Senkrechte, $\Omega_b$, Parabel, Netz, $Z$, $T(u,z)$, (C), (TT), (PN)) wie dort. $q$ ist ungerade.

---

## Teil 1 · Ergebnis und Urteil

1. **Büschelschranke: nicht bewiesen, kein Gegenbeispiel.** An keiner gerechneten Fahne mit Netzen hat ein Büschel mehr als $q-1$ Ovale. Gerechnet sind die Fahnen am Translationspunkt (dort trägt jede Fahne mit einer Parabel Netze, Fable Satz 6) der dualen Ebenen von $PG(2,q)$ ($q=9,13,25,27$), Hall(9), fünf Translationsebenen der Ordnung 25 (alle 26 Fahnen je Ebene, vollständig), fünf der Ordnung 27 (darunter die zwei Halbkörperebenen `tw27`, `tw27op`; alle Fahnen, vollständig), sieben der Ordnung 49 und drei der Ordnung 81 (nur der quadratische Teil). Gefunden: $\lvert T\rvert\in\{0,\,q-1\}$ in allen André-, Fastkörper- und desarguesschen Ebenen (Ordnung 49, 81: quadratischer Teil), $\lvert T\rvert=2$ in `tw27` und `tw27op` an einer Fahne, $\lvert T\rvert\ge8$ in Dickson 81 an einer Fahne. Ein Büschel über $q-1$ an einer Fahne mit Netzen gibt es in diesen Daten nicht.
2. **Satz D ist am Translationspunkt genau die Planarität (Satz PL, Handbeweis).** In Koordinaten der dualen Translationsebene ist jede Parabel der Graph einer **planaren Funktion** $f$ der Translationsgruppe ($x\mapsto f(x+a)-f(x)$ bijektiv für $a\ne0$). Das Büschel $T$ ist die Menge der planaren $f$ mit $f(0)=0$, $f(x)\ne0$ für $x\ne0$ und $\lvert\{f=\varphi_k+t\}\rvert\le2$ für jede Spreizabbildung $\varphi_k$. Satz D sagt etwas über eine einzelne Parabel, die Schranke über die Zahl der Parabeln; **Satz D allein beweist sie nicht** (er gilt an jedem Translationspunkt, die Schranke ist offen). Was fehlt, ist eine Aussage über **Differenzen** zweier Büschelelemente: Haben je zwei Ovale des Büschels außer $u$ keinen gemeinsamen Punkt ((TT) nach Satz T (b)), folgt $\lvert T\rvert\le q-1$ durch Schubfach.
3. **Der quadratische Teil ist beschränkt (Satz A, Handbeweis unter Satz W).** Sind die Elemente von $T$ quadratisch (Dembowski–Ostrom-Form, kurz DO), dann gilt unter **Satz W** („$Q+M$ ist höchstens 2-zu-1 genau für $M=B_Q(\cdot,c)$“, gerechnet für alle planaren DO-Funktionen der Ordnung 9, 25, 49 und für die DO-Parabeln von `tw27` und Dickson 81): $T_{DO}$ ist leer, außer die Ebene ist am Punkt $P$ eine **kommutative Halbkörperebene**, und dann ist $T_{DO}\cong A\setminus\{0\}$ für einen Teilraum $A$ von $\mathrm{End}(W)$, dessen Elemente $\ne0$ invertierbar sind. Also $\lvert T_{DO}\rvert=\lvert A\rvert-1\le q-1$, und im DO-Teil gelten (C) und (TT). Gerechnet: $\lvert A\rvert=\lvert N_m\rvert$ (mittlerer Nukleus) in allen sechs Fällen ($PG(2,27)$, $PG(2,81)$: $q$; `tw27`, `tw27op`: 3; Dickson 81 und Gegen-Halbkörper: 9). **Folgerung (Reduktion):** Die Büschelschranke am Translationspunkt folgt aus „jede Parabel am Translationspunkt ist quadratisch“ und Satz W. Für $p\ge5$ wäre der erste Teil eine Folge der offenen Dembowski–Ostrom-Vermutung (Literatur); für $p=3$ ist die Coulter–Matthews-Funktion $x^{14}$ über $GF(81)$ planar und nicht quadratisch, aber keine ihrer EA-Varianten ist eine Parabel (Rechnung).
4. **Die Netzeigenschaft, die zählt, ist eine untere Schranke.** Nach Lemma M trifft jedes Netz jedes Büschel genau einmal. $k$ disjunkte Netze erzwingen also $\min_{(u,z)}\lvert T(u,z)\rvert\ge k$; (PN) ist eine Aussage über das **kleinste** Büschel, die Büschelschranke über das **größte**. In Hall(9) liegen die großen Büschel (bis 24) an Fahnen, deren kleinstes Büschel leer ist; dort gibt es kein Netz, und (PN) gilt leer. Erst am Translationspunkt sind alle Büschel einer Fahne gleich groß (Bahnenzählung), dann fallen beide zusammen. Die **netzfreie Fassung, die (PN) impliziert und in Ordnung 9 gilt**, ist (PZ): An jeder Fahne gibt es höchstens $q^2(q-1)$ Parabeln, gleichwertig: das **mittlere** Büschel hat höchstens $q-1$ Ovale. In Ordnung 9 ist das Maximum 648, 216, 216, 54 (bei Schranke 648).
5. **Urteil.** Am Translationspunkt ist die Frage jetzt eine Frage über planare Funktionen: Schließen Sie nichtquadratische Parabeln aus (oder zeigen Sie (TT) direkt), dann bleibt Satz W, und der ist in allen gerechneten Fällen wahr. Das ist eine Einschätzung; der Beweis von Satz W ist nicht gelungen (§7).

| Aussage | Belegart | Geltung |
|---|---|---|
| **Satz PL (Parabeln sind planar).** Am Translationspunkt ist jede Parabel in Koordinaten Graph einer planaren Funktion; je Steigung $k$ und $a\ne0$ hat sie genau eine Sehne $\{x,x+a\}$ der Steigung $k$; das Bild hat $(q+1)/2$ Elemente. Die Translationsbahnen sind genau dann Netze, wenn $f$ planar ist; Satz PL ist also Satz D am Translationspunkt. | Handbeweis (C) aus Qvist (Literatur) und Lemma Q (Fable) | $q$ ungerade, $V$ Translationspunkt |
| **Lemma G (Gruppe).** Gibt es eine Kollineationsgruppe $G$ der Ordnung $q-1$, die $P$, $S_0$, den Ursprung und eine weitere Komponente $C_*$ festlässt und auf $C_*\setminus\{0\}$ regulär wirkt, dann ist $\lvert T\rvert=(q-1)N$ mit $N=\#\{f\in T:f(x^*)=y^*\}$. | Handbeweis (C); die Voraussetzung ist je Ebene und Punkt gerechnet | wie angegeben |
| **Folgerung G.** In André-Ebenen (auch Hall, regulärer Fastkörper; verallgemeinerte André-Ebenen der Ordnung 27) und der Ausnahme-Fastkörperebene der Ordnung 25 ist $\lvert T\rvert\equiv0\pmod{q-1}$ an jeder Fahne am Translationspunkt. | André: Handbeweis (C); die Gruppen je Ebene und Punkt gerechnet (`treiber.py`) | André allgemein; sonst die gerechneten Ebenen |
| **Satz W.** Für planares homogen quadratisches $Q$: $Q+M$ ($M$ additiv) ist höchstens 2-zu-1 $\Leftrightarrow M\in\{B_Q(\cdot,c)\}$. | „$\Leftarrow$“ Handbeweis; „$\Rightarrow$“ **Rechnung**: alle planaren DO-$Q$ für $q=9$ (144), 25 (4800), 49 (42 336); $x^2$ über $GF(27)$, $GF(81)$; die DO-Parabeln von `tw27`, Dickson 81. Kein Beweis | gerechnete Fälle |
| **Satz A (DO-Teil).** Unter Satz W: $T_{DO}\ne\emptyset\Rightarrow$ Spreizmenge $\Phi$ additiv und Spreizmenge eines kommutativen Präsemikörpers; $T_{DO}\leftrightarrow A\setminus\{0\}$, $\lvert T_{DO}\rvert=\lvert A\rvert-1\le q-1$, $\lvert A\rvert$ eine $p$-Potenz; je zwei Elemente teilen nur $0$; (C), (TT) im DO-Teil. Ohne Satz W: $\lvert T\rvert\ge\lvert A\rvert-1\ge\lvert N_m\rvert-1$. | Handbeweis (C) | $q$ ungerade |
| **Reduktion.** Sind alle Parabeln am Translationspunkt quadratisch und gilt Satz W, so gilt dort die Büschelschranke und (PN). | Handbeweis (C), bedingt | $q$ ungerade |
| **Befund 25.** `hall25`, `nf25`, `andre25`, `anf25`: an allen 26 Fahnen am Translationspunkt $\lvert T\rvert=0$; $PG(2,25)$: 24. | Rechnung, vollständig (Suche über alle $f$ mit Normierung $f(x^*)=y^*$, Lemma G) | $q=25$ |
| **Befund 27.** `tw27`, `tw27op`: $\lvert T\rvert=2$ an $P=\infty$ (die zwei Ovale teilen nur $u$), $0$ an $P=0,1$ (nach Autotopismen alle übrigen Fahnen); `gandre27a`, `gandre27b`: $0$ an allen 28 Fahnen; $PG(2,27)$: 26 (normiert $N=1$, eine Fahne). | Rechnung, vollständig (`lauf27.sh`, Teilläufe je unter 1 h) | $q=27$ |
| **Befund 49, 81 (DO-Teil).** $\lvert T_{DO}\rvert$: $PG(2,49)$ 48, sechs Nicht-Halbkörperebenen der Ordnung 49 0 (alle 50 Fahnen); Dickson 81 und Gegen-Halbkörper: 8 an $P=\infty$, 0 an $P=0,1$; $PG(2,81)$ 80. | Rechnung (49: alle DO-$Q$; 81: symmetrische $\beta$, untere Schranke für $\lvert T\rvert$) | $q=49,81$ |
| **Befund CM.** $x^{14}$ über $GF(81)$ ist planar, $\lvert C(x^{14})\rvert=1$; keine EA-Variante ist Parabel einer Translationsebene. | Rechnung + Handargument (C-Kriterium) | $q=81$ |
| **(PZ) netzfrei.** (PZ) $\Rightarrow$ (PN) an jeder Fahne; am Translationspunkt (PZ) $\Leftrightarrow$ Büschelschranke; in Ordnung 9 erfüllt. | Handbeweis (C); Rechnung Ordnung 9 (alle Fahnen, vier Ebenen) | $q$ ungerade |
| Büschelschranke, (PN) allgemein; Satz W allgemein; „alle Parabeln quadratisch“ | **offen** | $q$ ungerade |

**Was das Ergebnis nicht ist.** Kein Beweis der Büschelschranke, auch nicht am Translationspunkt; kein Gegenbeispiel. Die Reduktion verschiebt die Frage auf zwei Aussagen über planare Funktionen, von denen die eine (alle Parabeln quadratisch) eine Verwandte der offenen Dembowski–Ostrom-Vermutung ist. In Ordnung 9 tragen nur die Fahnen von $PG(2,9)$ Netze (Vorbericht, alle Fahnen); Fahnen außerhalb eines Translationspunkts sind in Ordnung $\ge13$ nicht gerechnet (eine Fahne von $PG(2,25)$ in der Geradenliste brauchte über 30 min, abgebrochen).

---

## Teil 2 · Beweise, Rechnungen, Einordnung

### 1. Bild am Translationspunkt

Sei $V$ ein Translationspunkt von $\Pi$, also $\sigma=\Pi^*$ eine Translationsebene mit Translationsgerade $\ell_\infty=V^*$. Die Fahne $(V,b)$ wird zum Punkt $P=b^*\in\ell_\infty$. Eine Parabel $\mathcal P$ der Fahne ist ein Oval $O_{\mathcal P}=\mathcal P\cup\{V\}$ mit Tangente $b$ in $V$; die Tangenten von $O_{\mathcal P}$ bilden in $\sigma$ ein Oval (Qvist, $q$ ungerade), und $V$ mit Tangente $b$ wird zu $P$ mit Tangente $\ell_\infty$. **Parabeln der Fahne $\leftrightarrow$ Ovale von $\sigma$, die $\ell_\infty$ in $P$ berühren.** Die Elationen von $\Pi$ mit Zentrum $V$ sind die Translationen von $\sigma$.

Koordinaten: $\sigma$ auf $W\oplus W$ mit Spreizung; $P$ ist die Richtung der senkrechten Komponente $C_P=\{0\}\oplus W$, $S_0$ eine weitere Komponente als $x$-Achse, die übrigen Komponenten $C_k=\{(x,\varphi_k(x))\}$ mit additiven $\varphi_k$, $\varphi_k-\varphi_l$ bijektiv ($k\ne l$), $\varphi_{S_0}=0$; $\Phi=\{\varphi_k\}$ hat $q$ Elemente. Ein Oval, das $\ell_\infty$ in $P$ berührt, trifft jede Senkrechte $x=c$ in genau einem affinen Punkt, ist also $\{(x,f(x))\}\cup\{P\}$, und die Ovalbedingung lautet $\lvert\{x:f(x)=\varphi_k(x)+t\}\rvert\le2$ für alle $k,t$. Durch Dualisieren wird ein Paar $(u,z)$ (Punkt $u\in\Omega_b$, Gerade $z\in Z$ durch $u$) zu einem Paar (affiner Punkt $z^*$, nicht senkrechte Gerade $u^*$ durch $z^*$); nach Wahl der Koordinaten ist $z^*$ der Ursprung und $u^*=S_0$. Also

$$T\;=\;\{f:W\to W\;:\;f(0)=0,\ f(x)\ne0\ (x\ne0),\ \lvert\{f=\varphi_k+t\}\rvert\le2\ \ \forall k,t\}.$$

Die Translationen $f\mapsto f(\cdot-a)+b$ bilden jedes Oval auf $q^2$ verschiedene ab, und jede Bahn hat genau ein Element in $T$: Der Punkt $(0)=S_0\cap\ell_\infty$ liegt nicht auf dem Oval, aber auf seiner Tangente $\ell_\infty$, also (Qvist) auf genau einer weiteren Tangente $y=t$; die Translation, die deren Berührpunkt in den Ursprung schiebt, ist die einzige. Das ist Satz T (a) aus dem Vorbericht in Koordinaten: $\lvert T\rvert$ = Zahl der Bahnen = größte Zahl disjunkter Netze.

### 2. Satz PL: Parabeln am Translationspunkt sind planare Funktionen

**Satz PL.** Sei $q$ ungerade und $\{(x,f(x))\}\cup\{P\}$ ein Oval von $\sigma$ mit Tangente $\ell_\infty$ in $P$. Dann ist $f$ planar auf $(W,+)$: Für jedes $a\ne0$ ist $x\mapsto f(x+a)-f(x)$ bijektiv.

*Beweis.* Sei $O$ das Oval und $v=(a,b)$ mit $a\ne0$. Jeder Punkt $(k)\in\ell_\infty\setminus\{P\}$ liegt nicht auf $O$, aber auf $\ell_\infty$, also (Qvist) auf genau einer affinen Tangente $t_k$ von $O$; die affine Tangente von $O+v$ durch $(k)$ ist $t_k+v$. Es ist $t_k+v=t_k$ genau dann, wenn $v$ in der Komponente der Richtung $(k)$ liegt; $v$ liegt nicht in $C_P$, also in genau einer Komponente $C_k$. Also haben $O$ und $O+v$ außer $\ell_\infty$ genau eine gemeinsame Tangente. Nach Lemma Q (Fable §7: Für zwei Ovale ungerader Ordnung ist die Zahl der gemeinsamen Punkte kongruent zur Zahl der gemeinsamen Tangenten modulo 2) und weil $P$ und $\ell_\infty$ beiden gemeinsam sind, ist $r(v)=\lvert\{x:f(x+a)=f(x)+b\}\rvert$ ungerade, also $\ge1$. Für festes $a$ ist $\sum_b r(a,b)=q$ (jedes $x$ liefert ein $b$) über $q$ Werte $b$. Also $r(a,b)=1$ für alle $b$, und $x\mapsto f(x+a)-f(x)$ ist bijektiv. $\square$

**Folgerungen.** (i) Zwei Elemente $f(\cdot-a)+b$, $f(\cdot-a')+b'$ einer Translationsbahn teilen $r(a'-a,b'-b)$ Punkte, also $1$ bei $a\ne a'$ und $0$ bei $a=a'$, $b\ne b'$: Die Bahn ist ein Netz genau dann, wenn $f$ planar ist. Satz D (im Netz $ct=m$) ist hier $ct(O,O+v)=1=r(v)$. Satz PL beweist Fables Satz 6 (c) („Elationsbahnen sind Netze“) am Translationspunkt ein zweites Mal, ohne Lemma M.
(ii) Je Steigung $k$ und $a\ne0$ gibt es genau ein $x$ mit $f(x+a)-f(x)=\varphi_k(a)$, also genau eine Sehne $\{x,x+a\}$ der Richtung $(k)$.
(iii) $f(x)=0$ nur für $x=0$ ($S_0$ ist Tangente), und jede andere waagrechte Gerade $y=t$ ist Sekante oder Passante: Das Bild hat $1+(q-1)/2=(q+1)/2$ Elemente.
(iv) In gerader Ordnung ist der Beweis falsch: Der Nukleus liegt auf der Tangente $\ell_\infty$, bleibt unter Translationen fest, und $O$, $O+v$ haben alle Tangenten gemeinsam.

**Folgerung für die Frage nach Satz D.** Satz PL gilt an jedem Translationspunkt ungerader Ordnung, die Büschelschranke ist offen. Satz D (= Planarität jedes einzelnen Elements) reicht also allein nicht; was die Zahl beschränkt, muss zwei **verschiedene** Bahnen vergleichen. Die einfachste solche Aussage ist (TT) im Büschel: $f\ne g\in T\Rightarrow f(x)\ne g(x)$ für $x\ne0$. Dann sind die Werte $f(x^*)$ ($x^*\ne0$ fest) paarweise verschieden und $\ne0$, also $\lvert T\rvert\le q-1$ (Satz T (b)). In allen gerechneten Büscheln gilt (TT) (`ptsuche.c`: alle Paare haben außer $P$, $u$ keinen gemeinsamen Punkt; `buendel.c` in $PG(2,9)$ ebenso; `do_beta.py` für den DO-Teil der Ordnung 27, 81).

### 3. Lemma G: Gruppen machen das Büschel zu einem Vielfachen von $q-1$

**Lemma G.** Sei $C_*\ne S_0,C_P$ eine Komponente und $G$ eine Kollineationsgruppe von $\sigma$ der Ordnung $q-1$, die den Ursprung, $P$, $S_0$ und $C_*$ festlässt und auf $C_*\setminus\{0\}$ regulär wirkt. Sei $(x^*,y^*)\in C_*\setminus\{0\}$. Dann ist $\lvert T\rvert=(q-1)\cdot\#\{f\in T:f(x^*)=y^*\}$.

*Beweis.* $G$ fixiert $\ell_\infty$ (Translationsgerade), $P$, den Ursprung und $S_0$, bildet also $T$ auf sich ab. Für $f\in T$ ist $C_*$ weder Tangente im Ursprung (das ist $S_0$) noch senkrecht, also Sekante: Sie trifft den Graphen in genau einem Punkt $c(f)\ne0$. Die Abbildung $c:T\to C_*\setminus\{0\}$ ist $G$-äquivariant, $G$ wirkt regulär auf dem Ziel, also sind alle Fasern gleich groß. $\square$

**Gruppen.** André-Ebenen ($x\circ m=xm$ oder $x^{q_0}m$ je nach Normklasse von $m$, $q=q_0^2$): $G_0=\{(x,y)\mapsto(xa,ya)\}$ fixiert alle unverdrehten Komponenten, $H=\{(x,y)\mapsto(xa,ya^{q_0})\}$ alle verdrehten; $S_0=C_0$ bzw. $C_\infty$ ist für beide fest. Beide sind Kollineationen: $(x,y)\mapsto(xa,ya)$ bildet $y=x^{q_0}m$ auf $y=x^{q_0}\,m a^{1-q_0}$ ab, und $N(a^{1-q_0})=a^{1-q}=1$, die Normklasse bleibt; für $H$ ebenso. Auf $C_*\setminus\{0\}$ ($C_*$ unverdreht für $G_0$, verdreht für $H$) wirken sie regulär. Ausnahme-Fastkörper (Matrixdarstellung $\{(gx,gy)\}$ bzw. $\{(gx,M_0gM_0^{-1}y)\}$ mit $g$ aus der Fastkörpergruppe). Für jede Ebene und jeden Punkt $P$ prüft `treiber.py`, dass $G$ aus Kollineationen besteht, $P$, $S_0$, $C_*$ und den Ursprung festlässt, $\lvert G\rvert=q-1$ ist und regulär auf $C_*\setminus\{0\}$ wirkt. Für $q_0=27$ (verallgemeinerte André-Ebenen `gandre27`, Normexponent 13, Verdrehung $x^3$ bzw. $x^9$) ebenso.

**Folgerung G.** In diesen Ebenen ist $\lvert T\rvert\in\{0,q-1,2(q-1),\dots\}$; mit (TT) wäre $\lvert T\rvert\in\{0,q-1\}$. Gerechnet: $N\in\{0,1\}$, $N=1$ nur in $PG(2,q)$.

### 4. Satz W und Satz A: der quadratische Teil

$Q:W\to W$ heißt **quadratisch** (DO), wenn $B_Q(x,c)=Q(x+c)-Q(x)-Q(c)$ biadditiv ist; dann $Q(x)=B_Q(x,x)/2$. Für $f$ mit Graph-Oval sei $C(f)=\{M\text{ additiv}:f+M\text{ höchstens 2-zu-1}\}$. Dann ist $f+L$ ($L$ additiv) genau dann Parabel zu $P$ in einer Translationsebene mit Spreizmenge $\Phi$, wenn $L-\varphi_k\in C(f)$ für alle $k$, also $\Phi\subseteq L-C(f)$ (die Ovalbedingung je Komponente). **C-Kriterium:** $\lvert C(f)\rvert$ und die größte in $C(f)$ enthaltene Menge mit paarweise bijektiven Differenzen ändern sich nicht unter $f\mapsto A\circ f\circ B+L$ ($A,B$ additiv bijektiv, $L$ affin); eine Parabel braucht eine solche Menge mit $q$ Elementen. Für planares quadratisches $Q$ gilt $Q(x+d)-Q(x)=B_Q(x,d)+Q(d)$, bijektiv in $x$ für $d\ne0$, mit der einzigen Lösung von $Q(x+d)=Q(x)$ bei $x=-d/2$: **$Q$ ist genau 2-zu-1 außer in $0$, die Fasern sind $\{\pm x\}$.**

**Satz W (Rechnung).** Für planares quadratisches $Q$ ist $C(Q)=\{B_Q(\cdot,c):c\in W\}$.

„$\supseteq$“: $Q(x)+B_Q(x,c)=Q(x+c)-Q(c)$ hat die Fasern von $Q$, verschoben. „$\subseteq$“ ist gerechnet (`do_suche.c`, `cmenge.c`), nicht bewiesen: für alle homogen quadratischen $Q$ (in $GF(p)$-Koordinaten) mit $q=9$ (144 planare von 729), $q=25$ (4800 von 15 625), $q=49$ (42 336 von 117 649); für $x^2$ über $GF(27)$, $GF(81)$; für die DO-Parabel von `tw27` und von Dickson 81 an $P=\infty$. Jedes Mal $\lvert C(Q)\rvert=q$.

**Satz A.** Sei $q$ ungerade und Satz W gelte für alle planaren quadratischen $Q$ auf $W$. Sei $T_{DO}=\{f\in T:f\text{ quadratisch plus affin}\}$.

- (a) Jedes $f\in T_{DO}$ ist homogen quadratisch, und $\Phi=\{B_f(\cdot,c):c\in W\}$. Insbesondere ist $\Phi$ additiv abgeschlossen ($\sigma$ ist Halbkörperebene mit Scherungspunkt $P$), und $B(x,c)=\beta(c)(x)$ mit $\beta(c)=B_f(\cdot,c)$ ist ein **kommutativer Präsemikörper** mit Spreizmenge $\Phi$.
- (b) $T_{DO}$ steht in Bijektion mit den additiven Bijektionen $\beta:W\to\Phi$ mit $\beta(c)(x)=\beta(x)(c)$ (**symmetrische $\beta$**), über $f_\beta(x)=\beta(x)(x)/2$. Die Richtung $\beta\mapsto f_\beta\in T$ gilt ohne Satz W.
- (c) Ist $\beta_0$ symmetrisch und $A=\{\tau\in\mathrm{End}(W):\beta_0(\tau c)(x)=\beta_0(\tau x)(c)\ \forall x,c\}$, so ist $A$ ein $GF(p)$-Teilraum, jedes $\tau\in A\setminus\{0\}$ invertierbar, $T_{DO}\leftrightarrow A\setminus\{0\}$, also $\lvert T_{DO}\rvert=\lvert A\rvert-1\le q-1$.
- (d) Je zwei Elemente von $T_{DO}$ stimmen nur in $0$ überein ((TT) im Büschel), und zwei Parabeln aus disjunkten Elationsnetzen mit quadratischen Vertretern teilen höchstens zwei Punkte ((C)).

*Beweis.* (a) Sei $f=Q+L+c_0\in T$, $Q$ homogen quadratisch, $L$ additiv. $f(0)=0$ gibt $c_0=0$; $Q$ ist planar nach Satz PL. Die Komponente $S_0$ ($\varphi=0$) verlangt $L\in C(Q)$, nach Satz W $L=B_Q(\cdot,c_1)$, also $f(x)=Q(x+c_1)-Q(c_1)$. Die Faser von $0$ ist $\{x:Q(x+c_1)=Q(c_1)\}=\{0,-2c_1\}$, nach $f(x)\ne0$ für $x\ne0$ also $c_1=0$, $f=Q$. Jede andere Komponente verlangt $-\varphi_k\in C(Q)=\{B_Q(\cdot,c)\}$, und diese Menge ist unter $M\mapsto-M$ abgeschlossen; also $\Phi\subseteq\{B_Q(\cdot,c)\}$, beide Mengen haben $q$ Elemente ($c\mapsto B_Q(\cdot,c)$ ist injektiv, weil $Q$ planar ist), also gleich. $B_Q$ ist biadditiv und symmetrisch, und $x\mapsto B_Q(x,c)$ ist für $c\ne0$ bijektiv: ein kommutativer Präsemikörper.
(b) Für $f\in T_{DO}$ ist $\beta_f(c)=B_f(\cdot,c)$ nach (a) eine additive Bijektion $W\to\Phi$, symmetrisch, und $f=f_{\beta_f}$. Umgekehrt: Für symmetrisches $\beta$ ist $B(x,c)=\beta(c)(x)$ biadditiv und symmetrisch, $f_\beta(x)=B(x,x)/2$ quadratisch mit $B_{f_\beta}=B$; $f_\beta$ ist planar, weil $\beta(d)\in\Phi\setminus\{0\}$ bijektiv ist; $f_\beta(x)=\beta(x)(x)/2\ne0$ für $x\ne0$; und $-\varphi_k=\beta(-c)=B(\cdot,-c)\in C(f_\beta)$ nach „$\supseteq$“ von Satz W. Also $f_\beta\in T$, ohne Satz W.
(c) Jedes symmetrische $\beta$ ist $\beta_0\circ\tau$ mit $\tau=\beta_0^{-1}\beta\in GL(W)$, und $\beta_0\circ\tau$ ist genau für $\tau\in A$ symmetrisch ($\beta_0(\tau c)(x)=B_0(x,\tau c)$, $\beta_0(\tau x)(c)=B_0(\tau x,c)$; $\tau$ ist $B_0$-selbstadjungiert). $A$ ist ein Teilraum. Sei $\tau\in A$ und $\tau c=0$ für ein $c\ne0$. Dann ist für alle $x$: $0=B_0(x,\tau c)=B_0(\tau x,c)=\beta_0(c)(\tau x)$, und $\beta_0(c)\in\Phi\setminus\{0\}$ ist bijektiv, also $\tau x=0$: $\tau=0$. Für $w\ne0$ ist $\tau\mapsto\tau w$ auf $A$ injektiv (Differenzen sind invertierbar), also $\lvert A\rvert\le q$.
(d) $f_{\beta_0\tau}(x)=B_0(x,\tau x)/2$ ist linear in $\tau$: $f_\tau-f_{\tau'}=f_{\tau-\tau'}$, und $f_{\tau-\tau'}(x)\ne0$ für $x\ne0$. Für (C): $f_\tau(x)-f_{\tau'}(x-a)-b=f_{\tau-\tau'}(x)+B_0(x,\tau'a)+\text{const}$, und $B_0(\cdot,\tau'a)=B_0(\cdot,(\tau-\tau')c)$ für $c=(\tau-\tau')^{-1}\tau'a$; das ist $f_{\tau-\tau'}(x+c)+\text{const}$, höchstens 2-zu-1. $\square$

**Nukleus.** Ist $B_0$ (nach Koordinatenwechsel auf $S_0$, der $\lvert A\rvert$ nicht ändert) ein kommutativer Halbkörper mit Eins und $n$ im mittleren Nukleus $N_m$, so ist $\tau=L_n$ in $A$: $(n x)c=(xn)c=x(nc)$. Also $\lvert A\rvert\ge\lvert N_m\rvert$ und ohne Satz W $\lvert T\rvert\ge\lvert N_m\rvert-1$ (Handbeweis (C); den Schritt zum Halbkörper mit Eins habe ich nur skizziert). Gerechnet ist $\lvert A\rvert=\lvert N_m\rvert$ in allen Fällen: $PG(2,27)$ 27, $PG(2,81)$ 81, `tw27`, `tw27op` 3, Dickson 81 und sein Gegen-Halbkörper 9 (`do_beta.py`, `nuklei.py`). Vermutung: $A=L(N_m)$; dann wäre $\lvert T_{DO}\rvert=\lvert N_m\rvert-1$. Die untere Schranke ist Fables Satz H (Nr. 368: kommutative Halbkörperebenen tragen am Translationspunkt $\lvert N_m\rvert-1$ verträgliche Schichten) in der Sprache des Büschels; neu ist die obere Schranke $\lvert A\rvert\le q$ und, unter Satz W, dass es außer diesen keine quadratischen Parabeln gibt.

**Reduktion.** Sind an $(V,b)$ alle Parabeln quadratisch und gilt Satz W auf $W$, dann ist $T=T_{DO}$, $\lvert T\rvert\le q-1$, und (PN), (C), (TT) gelten an $(V,b)$ für die Elationsnetze. Zu „alle Parabeln quadratisch“: Für $p\ge5$ würde es aus der Dembowski–Ostrom-Vermutung folgen (jede planare Funktion ist EA-äquivalent zu einer quadratischen; EA-Bilder quadratischer Funktionen sind quadratisch plus affin). Die Vermutung ist offen; bewiesen ist die Klassifikation planarer Funktionen über $GF(p)$ (Gluck, Hiramine, Rónyai–Szőnyi: quadratisch), planarer Monome über $GF(p^2)$ (Coulter) und quadratischer planarer Funktionen über $GF(p^2)$, $GF(p^3)$ (Coulter–Henderson) – nach der Übersicht in Beierle–Beyne, arXiv 2407.04570, die Originale habe ich nicht gelesen. Für $p=3$ ist sie falsch (Coulter–Matthews $x^{(3^k+1)/2}$); dazu Befund CM.

**Befund CM.** $x^{14}$ über $GF(81)$ ist planar (gerechnet) und nicht quadratisch. $\lvert C(x^{14})\rvert=1$ (`cmenge.c`, alle $81^4$ additiven $M$), also enthält $C(x^{14})+L$ keine Spreizmenge mit $81$ Elementen: Keine Funktion $A\circ x^{14}\circ B+L$ ($A,B$ additiv bijektiv, $L$ affin) ist Parabel einer Translationsebene der Ordnung 81 (Handargument: $\lvert C\rvert$ ändert sich unter $A,B,L$ nicht). Zum Vergleich $x^2$: $\lvert C\rvert=81$, Spreizmenge der Größe 81 enthalten.

### 5. Die Netzeigenschaft und Hall(9)

**Untere, nicht obere Schranke.** Lemma M: Jedes Netz der Fahne hat genau eine Parabel in jedem $T(u,z)$. Also gilt für $k$ paarweise disjunkte Netze $\lvert T(u,z)\rvert\ge k$ **für jedes** $(u,z)$, also folgt (PN) an $(V,b)$ schon aus der **Minimum-Schranke** $\min_{(u,z)}\lvert T(u,z)\rvert\le q-1$; die Büschelschranke ist eine Maximum-Schranke und viel stärker. Die Netzeigenschaft sagt nichts gegen große Büschel; sie zwingt kleine Büschel nach oben. In Hall(9) (alle 910 Fahnen, `buendel.c`) ist an jeder Fahne $\min\lvert T\rvert=0$: Es gibt dort kein Netz, die großen Büschel (12 an 810 Fahnen, 24 an 90) stehen neben leeren. Beispiel: die erste Fahne der Liste, 96 Parabeln, Verteilung der $q^3=729$ Büschel $0{:}209$, $1{:}384$, $3{:}128$, $12{:}8$ (Summe $9\cdot96$). Ebenso Hall(9) dual und Hughes(9).

**Warum der Translationspunkt anders ist.** Dort ist jede Bahn ein Netz und trifft jedes Büschel einmal; alle Büschel einer Fahne sind gleich groß ($\lvert T(u,z)\rvert$ = Zahl der Bahnen). Ein großes Büschel an einer Fahne mit Netzen wäre dort also ein großes Netzsystem.

**(PZ) netzfrei.** An jeder Fahne gilt $\sum_{(u,z)}\lvert T(u,z)\rvert=q\cdot\#\text{Parabeln}$ über $q^3$ Paare (jede Parabel hat $q$ Punkte mit je einer Tangente). (PZ) „höchstens $q^2(q-1)$ Parabeln je Fahne“ ist also „mittleres Büschel $\le q-1$“; $k$ disjunkte Netze haben $kq^2$ Parabeln, also (PZ) $\Rightarrow$ (PN). Am Translationspunkt ist (PZ) Fables Fassung (Satz 6 (c)) und gleich der Büschelschranke. Ordnung 9: höchstens 648 ($PG(2,9)$), 216 (Hall(9), dual), 54 (Hughes(9)) Parabeln je Fahne, also gilt (PZ). In gerader Ordnung falsch ($PG(2,8)$: 4480 > 448).

### 6. Rechnungen (Befunde)

**Ordnung 9, Geradenliste (`buendel.c`).** $PG(2,9)$: 648 Parabeln je Fahne, $\lvert T\rvert=8$ in allen $(u,z)$. Signaturen (Parabeln, $\min\lvert T\rvert$, $\max\lvert T\rvert$) über alle 910 Fahnen: Hall(9) $(96,0,12){:}810$, $(216,0,24){:}90$, $(0,0,0){:}10$; Hall(9) dual gleich; Hughes(9) $(54,0,6){:}52$, $(36,0,12){:}702$, $(0,0,0){:}156$. Am Translationspunkt der dualen Hall-Ebene (in `hall9` die Fahnen $(P,\ell_\infty)$): $\lvert T\rvert=0$ an $P=(\infty),(0),(1),(4)$ (Geradenliste) und $P=\infty,0,1$ (Koordinaten).

**Koordinatensuche (`ptsuche.c`).** Tiefensuche über $f$ mit $f(0)=0$, Ovalbedingung je Komponente, wahlweise mit Planaritätsbeschneidung (Satz PL); jede Lösung wird als Oval und auf Planarität nachgeprüft. Mit und ohne Beschneidung gleiche Lösungen: $PG(2,9)$ 8, Hall(9) 0 (P = $\infty$, 0, 1), $PG(2,13)$ 12; ohne Beschneidung findet die Suche nur planare Lösungen, wie Satz PL sagt.

**Ordnung 25 (`treiber.py`, Lemma G).** Je Ebene alle 26 Punkte $P$, Normierung $f(x^*)=y^*$: $PG(2,25)$ $N=1$ ($\lvert T\rvert=24$); `hall25`, `nf25` (regulärer Fastkörper), `andre25` (André, zwei Normklassen), `anf25` (Ausnahme-Fastkörper): $N=0$ an allen 104 Punkten. **An keiner Fahne am Translationspunkt dieser vier Ebenen gibt es eine Parabel**; (PN) gilt dort leer.

**Ordnung 27 (`lauf27.sh`).** `tw27`, `tw27op` ohne Gruppe an $P=\infty,0,1$; die übrigen 25 Punkte liegen nach den 26 geprüften Autotopismen $(x,y)\mapsto(ax,aby)$ (`bahnen.py`, $C_m\mapsto C_{bm}$) in der Bahn von $P=1$. Je Punkt etwa 31 min, $3{,}7\cdot10^8$ Knoten: $\lvert T\rvert=2$ an $P=\infty$, die beiden Ovale haben außer $u$ (und $P$) keinen gemeinsamen Punkt ((TT)), zwei Parabeln der beiden Elationsnetze teilen höchstens 2 Punkte ((C)); $\lvert T\rvert=0$ an $P=0,1$. `gandre27a`, `gandre27b` (verallgemeinerte André-Ebenen: $x\circ m=x^{3^k}m$ für $m^{13}=-1$, $k=1,2$) mit Lemma G (Gruppe der Ordnung 26), alle 28 Punkte, je $1{,}4\cdot10^7$ Knoten: $N=0$, also $\lvert T\rvert=0$. Teilläufe 1848 s bis 2153 s, 62-mal „Fehler 0“. $PG(2,27)$ normiert an $P=\infty$: $N=1$, $\lvert T\rvert=26$ (`run_all.sh`). Die Werte stimmen mit dem DO-Teil (`do_beta.py`: 2, 0, 0, 26) überein, also sind alle Parabeln der Ordnung 27 an diesen Fahnen quadratisch, und für `tw27` ist $\nu=2$ (Nr. 368, 369) auf neuem Weg bestätigt.

**Ordnung 49, DO-Teil (`do_suche.c`).** Alle 117 649 homogen quadratischen $Q$ über $GF(7)^2$, 42 336 planar, Satz W für alle; $\lvert T_{DO}\rvert$ an allen 50 Punkten: $PG(2,49)$ 48; `hall49`, `nf49`, `andre49a/b/c`, `anf49` 0. Ordnung 25 ebenso (4800 planar, $PG(2,25)$ 24, sonst 0). Die volle Suche ist für 49 zu teuer (geschätzt über 1 h je Punkt).

**Ordnung 81, DO-Teil (`do_beta.py`).** Dickson 81, Gegen-Halbkörper: $\lvert T_{DO}\rvert=8$ an $P=\infty$ (je zwei teilen nur 0), $\Phi$ nicht additiv an $P=0,1$; $PG(2,81)$ 80. Satz W an der Dickson-Parabel: $\lvert C(Q)\rvert=81$. Das bestätigt Opus' Vorhersage $\nu=8$ für Dickson 81 als **untere Schranke** $\lvert T\rvert\ge8$ (Satz A (b) braucht Satz W nicht).

### 7. Was nicht trägt

- **Satz D allein.** Planarität ist eine Eigenschaft je Parabel; sie gilt an jedem Translationspunkt, und die Zahl $\lvert T\rvert$ hängt an der Spreizung. Ein Beweis muss zwei Bahnen vergleichen ((TT), (C) oder Satz W).
- **Satz W per Zentren.** Für $M\in C(Q)$ hat $Q+M$ Fasern $\le2$, also (Planarität von $Q+M$) Fasern $\{x,w-x\}$ mit einem Zentrum $w(d)$ je Differenz; Ziel wäre $w$ konstant. Über Charaktersummen (Fasern $\le2$ und Planarität geben $\lvert\widehat{Q+M}\rvert^2$-Momente) kam ich nicht zur Konstanz. Nicht geschlossen.
- **Nichtquadratische Parabeln.** Ich sehe kein Argument, das sie am Translationspunkt ausschließt, außer der DO-Vermutung (offen für $p\ge5$, falsch für $p=3$). Gerechnet gibt es keine: In allen vollständig gerechneten Büscheln ($q\le27$) sind die Elemente quadratisch (Ordnung 25: $\lvert T\rvert=\lvert T_{DO}\rvert$ an allen 130 Punkten; Ordnung 27: an allen 112 Fahnen von `tw27`, `tw27op`, `gandre27a/b`).
- **Fahnen ohne Translationspunkt mit Netzen.** Nicht gerechnet außer $PG(2,q)$; in Ordnung 9 gibt es keine.

### 8. Einordnung

Satz PL ist ein Gegenstück zu Satz P (Gegenlese zu Nr. 368: in der Ebene einer geraden planaren Funktion $f$ ist $-f(x-a)+b$ eine Schicht): Satz P macht aus planaren Funktionen Schichten, Satz PL macht am Translationspunkt aus jeder Parabel eine planare Funktion. Am Translationspunkt sind Büschelschranke, (PN) und Fables Satz 6 (c) dieselbe Aussage; Satz PL macht sie zu einer Frage über planare Funktionen mit Ovalbedingung zu einer Spreizung. Der quadratische Teil ist durch Satz A gelöst bis auf Satz W, und Satz W ist eine Aussage über eine einzelne planare quadratische Funktion (kein Bezug zur Spreizung), überall gerechnet richtig. Der nichtquadratische Teil ist eine Ovalversion der DO-Frage; hier könnte die Ovalbedingung mehr hergeben als Planarität allein (Befund CM: die nichtquadratische planare Funktion $x^{14}$ hat $\lvert C\rvert=1$). An Nicht-Translationspunkten gibt es keine Bahnenzählung; die netzfreie Ersatzaussage (PZ) überlebt Ordnung 9 und ist der natürliche Kandidat.

### 9. Rechnungen und Reproduktion

Programme in [`scripts/fernziel/staerke5_bueschel/`](../../scripts/fernziel/staerke5_bueschel/) (C und Python, nur Standardbibliothek):

- `ebenen.py`: Quasikörper und Geradenlisten ($PG$, André/Hall, regulärer und Ausnahme-Fastkörper, verallgemeinerte André der Ordnung 27, Zwillingskörper `tw27`, Dickson 81, Gegen-Halbkörper, Hughes(9), Dualisierung); jede Ebene wird auf Ebenenaxiome bzw. Quasikörpergesetze geprüft.
- `buendel.c`: Büschel $T(u,z)$ in einer Geradenliste (Bitmengen, Tiefensuche mit Vorwärtsprüfung; Paarprüfung standardmäßig an, Umgebungsvariable `PAAR=0` schaltet sie ab, Ergebnisse gleich), alle $(u,z)$ einer Fahne, alle Fahnen.
- `koord.py`: Koordinaten $(S_0,C_P,\Phi)$ einer Translationsebene; prüft Zerlegung, Additivität, Spreizeigenschaft.
- `ptsuche.c`: Koordinatensuche nach $T$ (mit/ohne Planarität, mit Normierung $f(x^*)=y^*$), Nachprüfung jeder Lösung, Paare mit gemeinsamem Punkt.
- `treiber.py`: Gruppen für Lemma G (geprüft), ruft `ptsuche` je Punkt.
- `do_suche.c`: alle homogen quadratischen $Q$, Planarität, $C(Q)$, Satz W, $T_{DO}$ je Instanz mit Nachprüfung.
- `do_beta.py`: symmetrische $\beta$ (Satz A) für Ordnung 27, 81; Nachprüfung jedes $f_\beta$ als Oval und planar.
- `cmenge.c`: $C(f)$ über alle additiven $M$, größte Spreizmenge in $C(f)$ (Cliquensuche).
- `nuklei.py`: Nuklei des Isotops mit Eins.
- `bahnen.py`: Autotopismen von `tw27`, `tw27op` (Reduktion der Punkte $P$ auf $\infty,0,1$).
- `run_all.sh` → `output.txt` (etwa 20 min mit 4 Kernen; jede Einzelrechnung unter 6 min); `lauf27.sh` → `lauf27_output.txt` (Ordnung 27, 8 Teilläufe, je unter 1 h).

**Kontrollen.** Jede gefundene Parabel wird unabhängig von der Suche als Oval mit der verlangten Tangente und auf Planarität geprüft; jeder Abschnitt endet mit „Fehler 0“. $PG(2,q)$ liefert $q-1$ ($q=9,13,25,27$ vollständig bzw. normiert, $q=49,81$ im DO-Teil), Hall(9) 0 wie die Geradenliste (Opus, Vorbericht), `tw27` an $P=\infty$ 2 wie $\nu=2$ aus Nr. 368, 369.

```sh
cd scripts/fernziel/staerke5_bueschel && sha256sum -c SHA256SUMS && ./run_all.sh | diff -u output.txt - && ./lauf27.sh && git diff --exit-code lauf27_output.txt
```

**Was die Rechnung nicht prüft.** Die Handbeweise (Satz PL, Lemma G, Satz A, Reduktion, (PZ)); Satz W über die gerechneten $Q$ hinaus; die Vollständigkeit der Ebenenauswahl (es gibt 21 Translationsebenen der Ordnung 25 und 1347 der Ordnung 49, gerechnet sind 5 bzw. 7 – Anzahlen aus dem Gedächtnis); Ordnung 49 und 81 nur quadratisch; keine Fahne außerhalb eines Translationspunkts in Ordnung $\ge13$. Die Namen der Ebenen sind Bauarten, nicht gegen Tabellen abgeglichen.

---

## Teil 3 · Was sich ergibt (Vorschläge, nicht ausgeführt)

1. **Satz W beweisen.** Eine Aussage über eine einzelne planare quadratische Funktion: Ist $Q+M$ höchstens 2-zu-1, so ist $M=B_Q(\cdot,c)$. Gerechnet in jedem Fall wahr. Mit Satz A gibt sie die Büschelschranke für den quadratischen Teil jedes Translationspunkts.
2. **$A=L(N_m)$ beweisen** (gerechnet in sechs Fällen). Dann wäre $\lvert T_{DO}\rvert=\lvert N_m\rvert-1$, also $=q-1$ nur in $PG(2,q)$.
3. **Nichtquadratische Parabeln ausschließen** oder (TT) im Büschel direkt zeigen. Die Ovalbedingung ist stärker als Planarität ($x^{14}$); ein Ansatz: $C(f)$ für planare $f$ abschätzen ($\lvert C(f)\rvert\ge q$ ist für eine Parabel nötig).
4. **Fahnen mit Netzen außerhalb des Translationspunkts**: Gibt es sie außerhalb $PG(2,q)$? In Ordnung 9 nein. Ein Rechner für Ordnung 25 bräuchte eine bessere Normierung als die Geradenliste.
5. **Gegenlese** von Satz PL, Lemma G, Satz A durch eine andere Modellfamilie.

## Credit

Lemma M, Lemma Q, Satz 6, (C), (TT), (PN): Fable (Nachtrag 236). Lemma B, Satz D, Satz T, Befund 9P: Opus (Nachtrag 239). Qvist, Planare Funktionen und die DO-Vermutung, Coulter–Matthews, Klassifikationen (Gluck, Hiramine, Rónyai–Szőnyi, Coulter, Coulter–Henderson), kommutative Halbkörper und Nuklei: Literatur. Hier neu für das Repo (Opus): Satz PL (Parabeln am Translationspunkt sind planare Funktionen; Satz D dort = Planarität), Lemma G, Satz W (Rechnung), Satz A, die Reduktion, Befund CM, die Antwort zu Hall(9) (Minimum statt Maximum, (PZ)), die Rechnungen der Ordnung 25, 27, 49, 81.

## HANDOVER

```text
branch: claude/epic-ritchie-4kt41x (von main c8e42e4)
commit: siehe PR
target: CA(q^5;5,q+2,q), q ungerade: Bueschelschranke |T(u,z)| <= q-1 und (PN) aus STAERKE5-R-PN; Theorie und Modellrechnung, kein Suchlauf
ergebnis: Bueschelschranke nicht bewiesen, kein Gegenbeispiel (kein Bueschel > q-1 an einer Fahne mit Netzen).
  Satz PL: am Translationspunkt ist jede Parabel Graph einer planaren Funktion (Satz D dort = Planaritaet); Satz D allein beschraenkt |T| nicht.
  Lemma G: Gruppe der Ordnung q-1 => |T| = (q-1) N (Andre-Ebenen allgemein).
  Satz A (unter Satz W, gerechnet): quadratische Parabeln <-> A \ {0}, A Teilraum invertierbarer Abbildungen, |T_DO| = |A|-1 <= q-1,
  nur in kommutativen Halbkoerperebenen; (C), (TT) im DO-Teil. Reduktion: Schranke <= alle Parabeln quadratisch + Satz W.
  Hall(9): Netze geben nur eine untere Schranke (Lemma M: jedes Netz trifft jedes Bueschel einmal); netzfrei (PZ) <= q^2(q-1) Parabeln je Fahne, gilt in Ordnung 9.
  Daten: Ordnung 25 (5 Ebenen, 130 Fahnen) und 27 (5 Ebenen, alle Fahnen) vollstaendig am Translationspunkt: |T| in {0, 2, q-1}
  (2 nur tw27, tw27op); Ordnung 49 (7 Ebenen), 81 (3) quadratischer Teil: q-1 in PG, 8 in Dickson 81, sonst 0; |A| = |N_m| in 6 Faellen;
  Satz W fuer alle planaren DO-Funktionen q = 9, 25, 49; CM x^14 (GF(81)): |C| = 1, keine EA-Variante ist Parabel.
live_record: keiner
run_log (letzte 3, unveraendert): GUNUGANTI-PILOT | GEGENLESE-H1-H2 | STAERKE5-R-PN
gate_status: verifiers SHA 3/3, test_verifiers 23/23, git diff main -- verifiers/ leer; run_all.sh Exit 0, 144x "Fehler 0", kein anderer Fehlerwert,
  zwei Laeufe bytegleich (22 min je Lauf); lauf27.sh Exit 0, 62x "Fehler 0" (einmal gelaufen, 8 Teillaeufe 1848-2153 s)
files: 16 neu (1 Bericht, 15 unter scripts/fernziel/staerke5_bueschel/) / 1 geaendert (docs/ANSAETZE.md, Zeile STAERKE5) / geschuetzte Pfade leer
deviations: THEOREMS, RUN_LOG, STATUS, FERNZIEL laut Auftrag nicht geaendert (weicht von AGENTS.md §2 ab); keine Gegenlese;
  lauf27.sh nur einmal gelaufen (Bytegleichheit nicht durch zweiten Lauf geprueft, 70 min); Ordnung 49 und 81 nur quadratischer Teil;
  Fahnen ausserhalb des Translationspunkts ab Ordnung 13 nicht gerechnet (PG(2,25) in der Geradenliste > 30 min abgebrochen);
  Literatur nur ueber eine Uebersicht (Beierle-Beyne, arXiv 2407.04570), Originale nicht gelesen; Budget: run_all.sh 2 x 22 min, lauf27.sh 70 min, Vorlaeufe ca. 60 min
unverified: Satz PL, Lemma G, Satz A, Reduktion, (PZ) => (PN), N_m in A (Handbeweis C, nicht gegengelesen); Satz W allgemein (nur Rechnung);
  A = L(N_m), alle Parabeln am Translationspunkt quadratisch (Vermutung); Anzahl der Translationsebenen 25/49 (aus dem Gedaechtnis); Namen der Ebenen (Bauart)
repro: cd scripts/fernziel/staerke5_bueschel && sha256sum -c SHA256SUMS && ./run_all.sh | diff -u output.txt - ; ./lauf27.sh && git diff --exit-code lauf27_output.txt
sha256 (output.txt): c2b61c7b979c2c08a8e00bfcb229b3ac49590e9a8707cbf942c8847e51dbb79d
sha256 (lauf27_output.txt): ef8ef515a72449cbcdcf0675d0c2e975f99f56097cde38ca49b363672701b2a5
decision_question: Was zuerst? (kein Tabellenwert in allen Optionen)
  A: Satz W beweisen (Q planar quadratisch, Q + M hoechstens 2-zu-1 => M = B_Q(.,c)); Formel C(Q) = {B_Q(.,c)}; Vorhersage: wahr (gerechnet q = 9, 25, 49 alle Q).
  B: Fremdgegenlese Satz PL, Satz A; Formel |T_DO| = |A| - 1 <= q - 1; Vorhersage: haelt (Rechnung 27, 81 ohne Abweichung).
  C: Nichtquadratische Parabeln: C(f) fuer planare Nicht-DO-Funktionen (p = 3, CM-Familie) und volle Bueschelsuche Ordnung 49 an einer Fahne
     mit Gruppe; Formel |C(f)| >= q noetig; Vorhersage: keine nichtquadratische Parabel.
```
