# Stärke 5: Vermutung (SS) – Fahnenzerlegung regulärer Schichten, Reduktion auf (R) und (PN), Relaxation mit drei Zusatzgeraden

24.12.2026 · STAERKE5-SS · Fable (Claude Code) · Basis `ce4eb2e` (main nach Merge #720) · Handbeweise **nicht von einer anderen Modellfamilie gegengelesen (C)**, eigenfamiliär gegengelesen (§8), Rechnungen mit Befehl in §8.

Grundlage: [THEOREMS](../THEOREMS.md) Nr. 358–360, 364, 367–369; [Lokalform-Kandidaten (Opus)](STAERKE5_LOKALFORM_KANDIDATEN_OPUS.md) (Vermutung (SS), Bild der zwei Cliquen); [Schicht](STAERKE5_SCHICHT_FABLE.md) (Lemma Z, Satz E, H, P); [BZ](STAERKE5_BZ_FABLE.md) (Lemma P, Satz 8); [Sternkriterium (Sol)](STAERKE5_2SAT_ASTRA.md) §1–§3; [Stärke 5](STAERKE5_FABLE.md) (Lemma NC, Satz S5).
Code: [`scripts/fernziel/staerke5_ss/`](../../scripts/fernziel/staerke5_ss/), [Ausgabe](../../scripts/fernziel/staerke5_ss/output.txt), [Prüfsummen](../../scripts/fernziel/staerke5_ss/SHA256SUMS).

## Teil 1 · Ergebnis und Urteil

**Urteil.** (SS) ist **nicht bewiesen und nicht widerlegt**, auch nicht für eine Klasse von Ebenen über $PG(2,q)$ hinaus (dort folgt (SS) aus Segre). Das Bild der zwei Cliquen lässt sich als Satz fassen, aber nur für **reguläre** Schichten (jeder Bogen ergänzbar, Bögen mit gleichem Ergänzungspunkt punktfremd) und nur als Zerlegung, nicht als Schranke. Der Bericht liefert fünf Dinge.

1. **Die zwei Cliquen sind die zwei Fahnen (§2).** Eine reguläre Schicht, deren Ergänzungspunkte auf $a$ liegen, ist dasselbe wie ein **Parabelnetz der Fahne $(V,b)$**: $q^2$ Ovale durch $V$ mit Tangente $b$, von denen je zwei außer $V$ höchstens einen Punkt teilen. Die Zusatzgerade $a$ kommt darin nicht mehr vor. Die regulären Schichten einer Lage $(V,\{a,b\})$ sind also die Parabelnetze der Fahne $(V,b)$ und die der Fahne $(V,a)$ (Satz F). Das erklärt alle Zahlen bei Opus: $PG(2,q)$ hat $q-1$ Netze je Fahne, `tw27` hat zwei an der Fahne $((\infty),\ell_\infty)$ und keines an den Fahnen $((\infty),[x=c])$.
2. **Eine Reduktion (§3).** (SS) folgt aus zwei Aussagen: **(R)** jede Schicht ungerader Ordnung ist regulär; **(PN)** eine Fahne trägt höchstens $q-1$ paarweise disjunkte Parabelnetze. (PN) folgt aus jeder von zwei Aussagen über Paare von Netzen (beide nur hinreichend): **(C)** Parabeln verschiedener Netze teilen höchstens zwei Punkte (dann Singleton), oder **(TT)** zwei Parabeln verschiedener Netze, die dieselbe Gerade im selben Punkt berühren, teilen keinen weiteren Punkt (dann Schubfach). Das Bild der zwei Cliquen folgt aus (R), (C) und **(X)** (Netze verschiedener Fahnen sind nie verträglich).
3. **Wo es hängt (§3, §5, §7).** (R) enthält den Bogenteil von (E): Unter (E) ist jede Schicht einer Familie regulär, und der Zeuge „vollständiger $q$-Bogen“ aus Nr. 360 ist ein nicht ergänzbarer Bogen einer Schicht. (PN) an einem Translationspunkt ist die Frage, wie viele Parabeln eine Translationsebene ungerader Ordnung hat; (SS) ist dort gleich (BZ). In $PG(2,8)$ sind **alle 5950 Netze regulär**, und doch gibt es 70 paarweise disjunkte an einer Fahne; (TT) ist dort in jedem Paar reiner Netze verschiedener Familien verletzt. Die Ungeradheit muss also in (PN) eingehen; in dem einen gerechneten Fall gerader Ordnung fällt (R) nicht. Die Parität allein liefert weder (C) noch (TT) (§7).
4. **Ein Negativbefund an einer Relaxation (§6).** Lässt man drei statt zwei Zusatzgeraden zu, so heißt die entsprechende Aussage $(SS_3)$: höchstens $3(q-1)$ paarweise bogenfremde Schichten. Sie ist in $PG(2,q)$ für $q=7,9,11,13$ **falsch** (42, 72, 40, 48 statt 18, 24, 30, 36) und für $q=17,19,23,25,27$ richtig. Die zusätzlichen Schichten bestehen aus vollständigen $(q-1)$-Bögen, sind also nicht regulär, und bilden eigene Familien: für $q=9$ neun Cliquen $K_8$ statt drei, für $q=11,13$ vier. Jeder Beweis von (SS), der wörtlich auch mit drei Zusatzgeraden und gleichmäßig in $q$ liefe (also auch für $q\le13$), scheidet aus. Ein Beweis muss benutzen, dass dem Bogen genau ein Punkt zum Oval fehlt, oder eine Schwelle in $q$ haben.
5. **Daten (§4).** Alle bekannten Schichten ungerader Ordnung sind regulär: die $2(q-1)$ in $PG(2,q)$ für $q\le27$, die zwei in `tw27`, die acht bekannten in der Dickson-Ebene der Ordnung 81, die eine bekannte in der Coulter–Matthews-Ebene der Ordnung 81. (C) und (TT) gelten in allen Paaren gleicher Fahne, (X) in allen Paaren verschiedener Fahnen.

| Aussage | Belegart | Bereich |
|---|---|---|
| **Satz F (Fahnenzerlegung).** $a$-reguläre Schichten der Lage $(V,\{a,b\})$ entsprechen eineindeutig den Parabelnetzen der Fahne $(V,b)$; die Zahl $\nu(V,b)$ hängt nicht von $a$ ab; die Lage hat $\nu(V,a)+\nu(V,b)$ reguläre Schichten. | Handbeweis (C) | $q$ ungerade, $q\ge5$ |
| **Lemma M (Tangentenpaarung).** In einem Parabelnetz ist „berührt in $u$“ eine Bijektion zwischen den $q$ Geraden und den $q$ Parabeln durch $u$. | Handbeweis (C) | jedes $q$ |
| **Satz 3 (Reduktion).** (C) ⇒ (PN); (TT) ⇒ (PN); (R) ∧ (PN) ⇒ (SS); (R) ∧ (C) ∧ (X) ⇒ höchstens zwei Cliquen der Größe höchstens $q-1$. | Handbeweis (C) | $q$ ungerade, $q\ge5$ |
| **Satz 4 (Familien).** Ist die Fastebene einer Familie ergänzbar, so sind ihre $q-1$ Schichten regulär, gehören zur selben Fahne und sind als Netze paarweise verträglich. Also (E) ∧ (PN) ⇒ (D3). | Handbeweis (C); Schubfach wie Lemma NC, Satz S5 (Nr. 358) | $q$ ungerade, $q\ge5$ |
| **Satz 5 ($PG(2,q)$).** Die Parabelnetze einer Fahne aus Kegelschnitten sind genau die $q-1$ Mengen $\{cx^2+mx+t\}$, $c\ne0$ fest. Für ungerades $q$: $\nu=q-1$ an jeder Fahne, (C), (TT), (PN) gelten, jede Lage hat genau $2(q-1)$ reguläre Schichten, ihr Verträglichkeitsgraph ist $2K_{q-1}$. | Handbeweis (C) mit Segre (Literatur); Rechnung $q\le27$ | $q$ ungerade |
| **Satz 6 (Gruppen).** An einem Translationspunkt ist die Elationsbahn eines ergänzbaren Bogens regulär. Die Schichten aus Satz H und Satz P (Nr. 368) sind regulär. Am Translationspunkt ist (PN) gleichwertig zu: Die duale Translationsebene hat höchstens $q^2(q-1)$ Parabeln mit gegebenem Fernpunkt. | Handbeweis (C) | $q$ ungerade |
| **Lemma Q (Parität zweier Ovale).** In einer Ebene ungerader Ordnung ist $\lvert O\cap O'\rvert$ kongruent modulo 2 zur Zahl der Tangenten von $O$, die $O'$ in genau einem Punkt treffen. Für (TT): Zahl der weiteren gemeinsamen Punkte ≡ Zahl der weiteren gemeinsamen Tangenten. | Handbeweis (C) | $q$ ungerade |
| **Befund regulär.** $PG(2,q)$, $q=5,\dots,27$ ungerade: alle $2(q-1)$ Schichten regulär, je $q-1$ je Fahne; gleiche Fahne: verträglich, (TT) nie verletzt; verschiedene Fahnen: nie verträglich. `tw27`: 2 Schichten, Dickson 81: 8, Coulter–Matthews 81: 1, alle $a$-regulär ($a=[x=0]$), paarweise verträglich, (TT) nie verletzt. | Rechnung, vollständig für die genannten Schichten (ein Programm, Gegenprogramm in der Gegenlese) | wie genannt |
| **Befund 8.** $PG(2,8)$: alle 5950 Netze sind $a$- und $b$-regulär. Unter den 70 reinen Netzen: 210 verträgliche Paare (die der zehn Familien); (TT) ist an beiden Fahnen in allen 2205 übrigen Paaren verletzt und in den 210 nicht. | Rechnung, vollständig | $q=8$ |
| **Befund Relaxation.** $PG(2,q)$, drei Zusatzgeraden: Bögen der Form durch ein Punktpaar 42, 72, 40, 48 für $q=7,9,11,13$ ($3(q-1)=18,24,30,36$) und genau $3(q-1)$ für $q=17,19,23,25,27$. Die überzähligen Bögen sind mit $V$ vollständige $(q-1)$-Bögen. Jede Elationsbahn ist eine Schicht, die Bahnen sind paarweise bogenfremd. Verträglichkeitsgraph: $q=9$ neun $K_8$, $q=11$ vier $K_{10}$, $q=13$ vier $K_{12}$, $q=7$ zusammenhängend mit größter Clique 6. Vier Zusatzgeraden: verletzt für $q=9,11,13$, erfüllt für $q=7,17,19$. | Rechnung, vollständig (Tiefensuche, Gegenprogramm in der Gegenlese) | wie genannt |
| **Beobachtung (T∥).** In jedem gerechneten Parabelnetz haben parallele (punktfremde) Parabeln in ihren Punkten auf $a$ parallele Tangenten. | Rechnung an allen Netzen aus „Befund regulär“ und „Befund 8“; kein Beweis | wie dort |
| (R), (PN), (C), (TT), (X) allgemein; (SS) | **offen** | $q$ ungerade |

Keine Aussage über Neuheit. Kein Tabellenwert, kein CAN-Wert. Nichts davon ist eingetragen.

**Was das Ergebnis nicht ist.** Kein Beweis von (SS), (D3) oder (BZ) für ein $q\ge11$ und kein Ausschluss eines Codes. Die Reduktion ersetzt (SS) durch zwei Aussagen, von denen die eine ((R)) mit (E) verwandt ist und die andere ((PN)) am Translationspunkt eine Zählschranke von der Art von (BZ) ist (Satz 6 (c)); leichter sind sie dadurch nicht erwiesen. Die Relaxation mit drei Zusatzgeraden betrifft nicht den Code, sondern die Beweismittel. Dass in $PG(2,q)$ **jede** Schicht regulär ist, steht für $q\le27$ auf der Rechnung aus Nr. 368 (Befund PG), nicht auf einem Beweis.

### 1. Rahmen und Begriffe

Bezeichnungen wie in [Schicht](STAERKE5_SCHICHT_FABLE.md) §1. Eine **Lage** ist $(\Pi,V,\{a,b\})$ mit einer projektiven Ebene $\Pi$ der Ordnung $q$; im ganzen Bericht ist $q\ge5$ und, wo nicht anders gesagt, ungerade. Sichtbare Geraden und Punkte, Bogen der Form, Schicht, verträglich, Teilfamilie, Familie und $Z$ (die $q^2$ Geraden außerhalb von $V$) sind wie dort erklärt. Zwei Schichten heißen **bogenfremd**, wenn sie keinen Bogen gemeinsam haben.

Neu sind die folgenden Begriffe. Sie hängen nur von einer **Fahne** $(V,b)$ ab ($b$ eine Gerade durch $V$).

- Die **Senkrechten** der Fahne sind die $q$ Geraden durch $V$ außer $b$. $\Omega_b$ ist die Menge der $q^2$ Punkte außerhalb von $b$.
- Eine **Parabel der Fahne $(V,b)$** ist eine Menge von $q$ Punkten aus $\Omega_b$, je einer auf jeder Senkrechten, keine drei kollinear. Mit $V$ ist sie ein Oval, dessen Tangente in $V$ die Gerade $b$ ist, und jedes solche Oval entsteht so.
- Ein **Parabelnetz der Fahne $(V,b)$** ist eine Menge von $q^2$ Parabeln der Fahne, von denen je zwei höchstens einen Punkt teilen. Gleichwertig (Abzählen: $q^2\binom q2$ Punktpaare): Je zwei Punkte von $\Omega_b$ auf verschiedenen Senkrechten liegen auf genau einer Parabel des Netzes. $\nu(V,b)$ ist die Zahl der Parabelnetze der Fahne.
- Ein Punkt $A\in a\setminus\{V\}$ **ergänzt** einen Bogen der Form $K$, wenn $K\cup\{V,A\}$ ein Oval ist, das heißt, wenn jede Gerade durch $A$ außer $a$ den Bogen $K$ höchstens einmal trifft. Dann ist $K\cup\{A\}$ eine Parabel der Fahne $(V,b)$. Entsprechend für Punkte von $b$.
- Eine Schicht $S$ der Lage heißt **$a$-regulär**, wenn es eine Abbildung $E:S\to a\setminus\{V\}$ gibt mit (R1) $E(K)$ ergänzt $K$ und (R2) Bögen mit gleichem $E$ sind punktfremd. Entsprechend **$b$-regulär**. Eine Schicht heißt **regulär**, wenn sie $a$- oder $b$-regulär ist. Die **Fahne** einer $a$-regulären Schicht ist $(V,b)$: Die Ergänzungspunkte liegen auf $a$, die Tangente in $V$ ist $b$.

**Lemma 1 (ein Ergänzungspunkt; Nr. 360, §1 bei Sol).** Für ungerades $q\ge5$ hat ein Bogen der Form höchstens einen Ergänzungspunkt auf $a\cup b$.

*Beweis.* Seien $R\ne S$ zwei Ergänzungspunkte von $K$ und $O=K\cup\{V,R\}$. Die $q-1$ Geraden von $S$ zu den Punkten von $K$ sind verschieden und treffen $K$ nur einmal. Höchstens eine von ihnen geht durch $R$ (und keine durch $V$). Mindestens $q-2\ge3$ sind also Tangenten des Ovals $O$ durch den Punkt $S\notin O$. In ungerader Ordnung liegt ein Punkt außerhalb eines Ovals auf höchstens zwei Tangenten. $\square$

Für ungerades $q$ ist $E$ in (R1) also eindeutig, und keine Schicht ist zugleich $a$- und $b$-regulär. Für gerades $q$ liegt jeder ergänzbare Bogen in einem Hyperoval und hat einen Ergänzungspunkt auf $a$ und einen auf $b$; „$a$-regulär“ ist dann mit dem Punkt auf $a$ gemeint. Dass es je Seite nur einen gibt, ist hier nur für $q=8$ benutzt und dort gerechnet (alle 4480 Bögen: genau einer auf $a$, genau einer auf $b$).

### 2. Satz F: reguläre Schichten sind Parabelnetze einer Fahne

**Satz F (Fahnenzerlegung).** Sei $q\ge5$ ungerade.

- (a) Ist $S$ eine $a$-reguläre Schicht der Lage $(V,\{a,b\})$, so ist $S^+=\{K\cup\{E(K)\}:K\in S\}$ ein Parabelnetz der Fahne $(V,b)$. Jeder Punkt von $a\setminus\{V\}$ ist Ergänzungspunkt von genau $q$ Bögen, und diese zerlegen die sichtbaren Punkte.
- (b) Ist $\mathcal N$ ein Parabelnetz der Fahne $(V,b)$ und $a'$ irgendeine Senkrechte, so ist $\mathcal N|_{a'}=\{P\setminus a':P\in\mathcal N\}$ eine $a'$-reguläre Schicht der Lage $(V,\{a',b\})$ mit $E(P\setminus a')=P\cap a'$.
- (c) Die Abbildungen in (a) und (b) (mit $a'=a$) sind zueinander invers. Die Zahl der $a$-regulären Schichten der Lage $(V,\{a,b\})$ ist $\nu(V,b)$, unabhängig von $a$. Die Lage hat genau $\nu(V,a)+\nu(V,b)$ reguläre Schichten. Zwei $a$-reguläre Schichten sind genau dann bogenfremd, wenn ihre Netze disjunkt sind.

*Beweis.* (a) Die Bögen mit gleichem $E$ sind nach (R2) paarweise punktfremd und haben je $q-1$ der $q(q-1)$ sichtbaren Punkte; es sind also höchstens $q$. Weil $a\setminus\{V\}$ nur $q$ Punkte hat und $\lvert S\rvert=q^2$ ist, sind es je genau $q$, und sie zerlegen die sichtbaren Punkte. Zwei Parabeln $K\cup\{E(K)\}$, $K'\cup\{E(K')\}$ teilen bei gleichem $E$ genau diesen Punkt, sonst keinen Punkt von $a$ und höchstens einen sichtbaren. $q^2$ Parabeln mit paarweise höchstens einem gemeinsamen Punkt sind ein Netz.

(b) $P\setminus a'$ hat je einen Punkt auf den $q-1$ übrigen Senkrechten und keine drei kollinearen, ist also ein Bogen der Form der Lage $(V,\{a',b\})$, und $P\cap a'$ ergänzt ihn. Zwei Parabeln des Netzes mit gleicher Einschränkung teilen $q-1\ge2$ Punkte, sind also gleich; die $q^2$ Bögen sind verschieden und teilen paarweise höchstens einen Punkt, bilden also eine Schicht. Zwei mit gleichem Punkt auf $a'$ teilen keinen weiteren Punkt; das ist (R2).

(c) Nach Lemma 1 ist $E$ durch $S$ bestimmt, also $S\mapsto S^+$ wohldefiniert, und $(S^+)|_a=S$, $(\mathcal N|_a)^+=\mathcal N$. Ein gemeinsamer Bogen $K$ zweier $a$-regulärer Schichten gibt die gemeinsame Parabel $K\cup\{E(K)\}$ und umgekehrt. Keine Schicht ist $a$- und $b$-regulär (Lemma 1). $\square$

**Was Satz F sagt.** Der „Typ“ einer regulären Schicht ist die Tangente ihrer Ovale in $V$. Eine Schicht vom Typ $b$ weiß nichts von $a$: Dasselbe Netz gibt in jeder der $q$ Lagen $(V,\{a',b\})$ eine Schicht. Die zwei Cliquen in Opus' Bild sind in allen gerechneten Fällen die Netze der Fahne $(V,b)$ und die der Fahne $(V,a)$:

| Ebene, Lage | $\nu(V,b)$ | $\nu(V,a)$ | reguläre Schichten | bei Opus (Nr. 369) |
|---|---|---|---|---|
| $PG(2,q)$, $q$ ungerade | $q-1$ | $q-1$ | $2(q-1)$ | zwei $K_{q-1}$ |
| `tw27`, $((\infty),\{[x=c],\ell_\infty\})$ | 2 (dieselben zwei Netze für alle 27 Lagen) | 0 | 2 | ein $K_2$ |
| `tw27`, $((\infty),\{[x=c],[x=c']\})$ | 0 | 0 | 0 | kein Bogen (Nr. 368) |

Für `tw27` ist $\nu((\infty),\ell_\infty)=2$ und $\nu((\infty),[x=c])=0$ aus Nr. 368 und 369 abgelesen (dort sind alle Schichten bestimmt, und sie sind regulär, §4). Dass die 351 Lagen mit zwei affinen Zusatzgeraden keinen Bogen tragen, passt dazu, erklärt wird es durch Satz F nicht.

**Lemma M (Tangentenpaarung).** Sei $\mathcal N$ ein Parabelnetz der Fahne $(V,b)$ und $u\in\Omega_b$. Jede der $q$ Geraden durch $u$ außerhalb von $V$ berührt genau eine der $q$ Parabeln von $\mathcal N$ durch $u$ (trifft sie nur in $u$), und jede dieser Parabeln hat in $u$ genau eine Tangente. Gilt für jedes $q$.

*Beweis.* Durch $u$ gehen genau $q$ Parabeln des Netzes: Die $q(q-1)$ Punkte auf den anderen Senkrechten liegen je mit $u$ auf genau einer, und jede Parabel durch $u$ trägt $q-1$ von ihnen. Eine Gerade $z$ durch $u$ außerhalb von $V$ hat $q-1$ weitere Punkte in $\Omega_b$, je einen auf jeder anderen Senkrechten. Jeder liegt mit $u$ auf genau einer Parabel des Netzes, und eine Parabel durch $u$ enthält höchstens einen weiteren Punkt von $z$. Also sind genau $q-1$ der $q$ Parabeln durch $u$ Sekanten von $z$ und genau eine berührt. Ein Oval hat in jedem Punkt genau eine Tangente. $\square$

In der Lage ist der 2-reguläre Tangentengraph einer $a$-regulären Schicht in einem sichtbaren Punkt $u$ ([Schicht](STAERKE5_SCHICHT_FABLE.md) §6, Punkt 3) damit die Vereinigung zweier perfekter Paarungen: „echte Tangente“ (Lemma M) und „Sehne durch den Ergänzungspunkt“ ($z\ni u$ und der Bogen durch $u$ mit $E(K)=z\cap a$).

### 3. Reduktion von (SS) und des Bildes der zwei Cliquen

Fünf Aussagen, alle für Ebenen ungerader Ordnung $q\ge5$:

> **(R)** Jede Schicht jeder Lage ist regulär.
> **(PN)** Jede Fahne trägt höchstens $q-1$ paarweise disjunkte Parabelnetze.
> **(C)** Zwei disjunkte Parabelnetze derselben Fahne sind verträglich: Parabeln aus verschiedenen Netzen teilen höchstens zwei Punkte.
> **(TT)** Sind $\mathcal N_1,\mathcal N_2$ disjunkte Parabelnetze derselben Fahne und berühren $P_1\in\mathcal N_1$, $P_2\in\mathcal N_2$ dieselbe Gerade im selben Punkt $u$, so ist $P_1\cap P_2=\{u\}$.
> **(X)** Eine $a$-reguläre und eine $b$-reguläre Schicht derselben Lage sind nie verträglich.

**Satz 3 (Reduktion).**

- (a) (C) ⇒ (PN). Genauer: Paarweise verträgliche Parabelnetze einer Fahne gibt es höchstens $q-1$.
- (b) (TT) ⇒ (PN). Es genügt (TT) für eine einzige Fahne $(u,z)$ und die Parabeln, die $z$ in $u$ berühren.
- (c) (R) ∧ (PN) ⇒ (SS).
- (d) (R) ∧ (C) ∧ (X) ⇒ Der Verträglichkeitsgraph einer Menge paarweise bogenfremder Schichten einer Lage ist die disjunkte Vereinigung von höchstens zwei Cliquen mit je höchstens $q-1$ Ecken (die Schichten der Fahne $(V,b)$ und die der Fahne $(V,a)$).

*Beweis.* (a) Die $q^2$ Geraden außerhalb von $V$, gelesen auf den $q$ Senkrechten, und die Parabeln von $k$ paarweise verträglichen Netzen sind $(k+1)q^2$ verschiedene Wörter der Länge $q$, die paarweise an höchstens zwei Stellen übereinstimmen (Gerade und Gerade: höchstens eine; Gerade und Parabel: höchstens zwei; im selben Netz: höchstens eine; über Kreuz: höchstens zwei). Ein Code der Länge $q$ mit Abstand mindestens $q-2$ hat höchstens $q^3$ Wörter (Singleton). Also $k+1\le q$.

(b) Seien $\mathcal N_1,\dots,\mathcal N_k$ paarweise disjunkt, $u\in\Omega_b$ und $z$ eine Gerade durch $u$ außerhalb von $V$. Nach Lemma M gibt es in jedem $\mathcal N_i$ genau eine Parabel $P_i$, die $z$ in $u$ berührt; die $P_i$ sind verschieden. Sei $\ell$ eine Senkrechte, die nicht durch $u$ geht. Der Punkt $P_i\cap\ell$ liegt nicht auf $z$. Nach (TT) sind die $k$ Punkte $P_i\cap\ell$ verschieden, und $\ell$ hat außer $V$ und $z\cap\ell$ nur $q-1$ Punkte.

(c) Seien $S_1,\dots,S_k$ paarweise bogenfremde Schichten. Nach (R) ist jede $a$- oder $b$-regulär. Die $a$-regulären geben nach Satz F paarweise disjunkte Parabelnetze der Fahne $(V,b)$, nach (PN) höchstens $q-1$; ebenso die $b$-regulären.

(d) Schichten derselben Fahne sind nach (C) verträglich (höchstens zwei gemeinsame Punkte auf den $q$ Senkrechten, erst recht auf den sichtbaren Geraden), Schichten verschiedener Fahnen nach (X) nicht. Die Größe folgt aus (a). $\square$

(C) und (TT) sind voneinander unabhängige hinreichende Bedingungen; ich kann keine aus der anderen herleiten. (TT) ist die schwächere Forderung an ein Paar von Parabeln (ein Bezout-Satz für zwei Ovale mit zwei gemeinsamen Fahnen statt für alle), verlangt sie aber für alle Paare von Netzen.

**Satz 4 (Familien und (E)).** Sei $\mathcal F$ eine Familie der Lage $(V,\{a,b\})$, also $q-1$ paarweise verträgliche Schichten. Dann ist $N=Z\cup\mathcal F$ mit der Schichtspalte eine Laguerre-Fastebene $OA(q^3;3,q,q)$. Ist $N$ ergänzbar, so gilt:

- (a) Alle Schichten von $\mathcal F$ sind regulär und gehören zur selben Fahne.
- (b) Als Parabelnetze sind sie paarweise verträglich; mit (a) aus Satz 3 ist $\mathcal F$ eine größte Menge paarweise verträglicher Netze dieser Fahne.

Unter (E) gehört also jede Familie zu einer der beiden Fahnen, zwei der drei Familien einer Lokalform gehören zur selben Fahne, und es gilt **(E) ∧ (PN) ⇒ (D3)** für alle ungeraden $q\ge5$.

*Beweis.* $N$ hat $q^3$ Wörter auf $q$ Spalten mit paarweise höchstens zwei Übereinstimmungen (in der Schichtspalte stimmen genau die Wörter derselben Schicht überein, und die teilen höchstens einen sichtbaren Punkt), ist also ein MDS-Code und ein $OA(q^3;3,q,q)$. Sei $e$ die ergänzende Spalte. Zwei Wörter von $Z$ stimmen in der Schichtspalte überein, also auf den sichtbaren Spalten und $e$ zusammen höchstens einmal. Geraden mit gleichem $e$ sind also auf den sichtbaren Geraden punktfremd, treffen sich demnach auf $a$ oder auf $b$; jede Klasse von $e$ hat höchstens $q$ Geraden, also genau $q$. „Treffen sich auf $a$“ und „treffen sich auf $b$“ sind Äquivalenzrelationen, die zusammen jede Klasse von $e$ überdecken; eine von beiden ist dann auf der Klasse total, die Klasse ($q$ Geraden) ist ein volles Büschel, und weil ein Büschel an $a$ und eines an $b$ eine Gerade teilen, sind alle Klassen Büschel derselben Zusatzgeraden. Bis auf Umbenennung ist $e$ auf $Z$ also $z\mapsto z\cap a$ oder $z\mapsto z\cap b$; sei es $a$. Für einen Bogen $K$ einer Schicht und jede Gerade $z$ mit $e(z)=e(K)$ teilen $K$ und $z$ höchstens einen sichtbaren Punkt: Der Punkt $e(K)$ von $a$ ergänzt $K$. Zwei Bögen derselben Schicht mit gleichem $e$ stimmen in zwei Spalten überein, sind also punktfremd. Das ist (a). Zwei Bögen verschiedener Schichten stimmen auf den sichtbaren Spalten und $e$ höchstens zweimal überein; das ist (b). Die drei Familien einer Lokalform sind disjunkt (Nr. 364), zwei zur selben Fahne geben $2(q-1)$ paarweise disjunkte Netze. $\square$

**Verhältnis zum Bestand.** Der Schubfachschluss „drei Familien, zwei Fahnen“ ist der von Satz S5 (Nr. 358): Lemma NC zeigt dort für $q\ge15$ im Code, dass zwei ergänzte Fastebenen verschiedene Zusatzklassen auszeichnen, und benutzt dafür die Zählung aus Satz K′. Satz 4 fügt nur hinzu, dass derselbe Schluss aus (PN) folgte, ohne Code und ohne die Schranke $q\ge15$; (PN) ist aber offen. In der anderen Richtung ist (R) für Schichten in Familien **notwendig** für (E), und der Zeuge „vollständiger $q$-Bogen“ für eine leere Paartabelle (Nr. 360, §2 bei Sol) ist genau ein nicht ergänzbarer Bogen in einer Schicht einer Familie. Die übrigen Bedingungen des Sternkriteriums (gleiche Zusatzgerade für alle Bögen durch einen Punkt, gleiche Klasse am zweiten Punkt) folgen aus (R) allein nicht; (R) ⇒ (E) behaupte ich nicht.

### 4. Bekannte Schichten: alle regulär

**Satz 5 ($PG(2,q)$).** Sei $V=(\infty)$, $b=\ell_\infty$. Die Parabeln der Fahne, die Kegelschnitte sind, sind die Graphen $y=cx^2+mx+t$, $c\ne0$.

- (a) Ein Parabelnetz $\mathcal N$ aus solchen Kegelschnitten ist eine der $q-1$ Mengen $\mathcal N_c=\{cx^2+mx+t:m,t\in\mathbb F_q\}$. (Jedes $q\ge3$.)
- (b) Für ungerades $q$ ist jede Parabel ein Kegelschnitt (Segre). Also $\nu(V,b)=q-1$ an jeder Fahne; (C), (TT) und (PN) gelten in $PG(2,q)$, (PN) mit Gleichheit.
- (c) Für ungerades $q\ge5$ hat jede Lage genau $2(q-1)$ reguläre Schichten, die Elationsbahnen aus Nr. 368; sie sind paarweise bogenfremd, und ihr Verträglichkeitsgraph ist $2K_{q-1}$.

*Beweis.* (a) Durch jeden Punkt $(x_0,v)$ gehen genau $q$ Parabeln von $\mathcal N$ (die $q(q-1)$ Punkte auf den anderen Senkrechten liegen je auf genau einer, jede trägt $q-1$ davon). Die Differenz zweier dieser Polynome verschwindet in $x_0$ und sonst nirgends in $\mathbb F_q$, ist also ein Vielfaches von $x-x_0$ oder von $(x-x_0)^2$ (ein quadratisches Polynom mit einer Nullstelle in $\mathbb F_q$ hat beide dort). Liegen $p_1-p_0$ in $\langle x-x_0\rangle$ und $p_2-p_0$ in $\langle(x-x_0)^2\rangle$, beide nicht null, so liegt $p_2-p_1$ in keiner der beiden Geraden. Die $q$ Polynome bilden also eine volle Nebenklasse $p_0+\langle x-x_0\rangle$ oder $p_0+\langle(x-x_0)^2\rangle$. Die zweite enthält ein Polynom mit Leitkoeffizient 0, das keine Parabel ist. Also gilt für jedes $p_0\in\mathcal N$, jedes $x_0$ und jedes $\lambda$: $p_0+\lambda(x-x_0)\in\mathcal N$. Zweimal angewandt (mit $x_0\ne x_1$) liegt $p_0+mx+t$ für alle $m,t$ in $\mathcal N$; das sind schon $q^2$ Parabeln.

(b) Zwei Parabeln aus $\mathcal N_c$, $\mathcal N_{c'}$, $c\ne c'$, unterscheiden sich um ein quadratisches Polynom, teilen also höchstens zwei Punkte; berühren beide dieselbe Gerade in $x_0$, so ist die Differenz $(c-c')(x-x_0)^2$. (PN) folgt aus (a).

(c) Nach Satz F und (b) angewandt auf beide Fahnen (die Kollineation $(x,y)\mapsto(1/x,y/x)$ vertauscht $\ell_\infty$ und $[x=0]$ und die Bögen $cx^2+mx+t$ mit $c/x+tx+m$). Zwei Bögen $cx^2+mx+t$ und $c'/x+m'x+t'$ stimmen in den Nullstellen $\ne0$ von $cx^3+(m-m')x^2+(t-t')x-c'$ überein. Für $q\ge7$ gibt es drei verschiedene $r_1,r_2,r_3\ne0$ mit $r_1r_2r_3=c'/c$ (zu $r_1$ sind höchstens vier Werte von $r_2$ verboten), also zu jedem Paar von Schichten verschiedener Fahnen zwei Bögen mit drei gemeinsamen Punkten. Für $q=5$ haben die vier Tripel verschiedener Elemente von $\mathbb F_5^*$ die Produkte 1, 3, 2, 4, also alle Werte. $\square$

Für alle ungeraden $q$ ist damit bewiesen: Die **regulären** Schichten von $PG(2,q)$ bilden genau Opus' Bild. Dass es in $PG(2,q)$ keine anderen Schichten gibt, ist für $q\le27$ gerechnet (Befund PG in Nr. 368) und für allgemeines $q$ offen; (SS) selbst gilt in $PG(2,q)$ ohnehin, weil $N_{\rm Form}=2q^2(q-1)$ ist (Segre).

**Satz 6 (Schichten mit Gruppe).**

- (a) Sei $V$ ein Translationspunkt und $K$ ein Bogen der Form, den ein Punkt $A\in a$ ergänzt. Dann ist die Elationsschicht $E_VK$ (Satz E, Nr. 368) $a$-regulär, mit $E(\varepsilon K)=\varepsilon(A)$.
- (b) Die Schichten aus Satz H, Folgerung H und Satz P (Nr. 368) sind $a$-regulär für $a=[x=c]$; ihre Netze sind die Funktionenmengen $\{x\circ x+m\circ x+t\}$, $\{(x\circ\mu)\circ x+m\circ x+t\}$, $\{-f(x-a)+b\}$ auf ganz $\mathbb F_q$. Die Netze aus Folgerung H erfüllen paarweise (C) und (TT).
- (c) An einem Translationspunkt $V$ ist die größte Zahl paarweise disjunkter Parabelnetze der Fahne $(V,b)$ gleich der Zahl der Parabeln der Fahne geteilt durch $q^2$. In der dualen Ebene $\pi$, einer Translationsebene mit Ferngerade $V$, entsprechen die Parabeln der Fahne $(V,b)$ den Ovalen von $\pi$, die die Ferngerade im Punkt $b$ berühren. (PN) an $V$ sagt also: **Eine Translationsebene ungerader Ordnung $q$ hat zu jedem Fernpunkt höchstens $q^2(q-1)$ Parabeln.**

*Beweis.* (a) Eine Elation $\varepsilon$ mit Zentrum $V$ lässt $a$ fest; $\varepsilon(A)$ ergänzt $\varepsilon K$. Ist $\varepsilon(A)=\varepsilon'(A)$, so hat $\varepsilon^{-1}\varepsilon'$ den Fixpunkt $A\ne V$, also die Achse $a$ oder ist die Identität, und $\varepsilon K$, $\varepsilon'K$ sind nach Lemma Z (b) punktfremd oder gleich. (b) Die genannten Funktionen sind auf ganz $\mathbb F_q$ erklärt und treffen jede Gerade höchstens zweimal (Satz H (b), Satz P (a)); der Punkt über $x=c$ ergänzt. Zwei Funktionen des Netzes mit gleichem Wert in $c$ unterscheiden sich um $n\circ(x-c)$ bzw. um $f(x-a')-f(x-a)$ mit einer Nullstelle in $c$, die nach Nullteilerfreiheit bzw. Planarität die einzige ist. Zwei Funktionen aus $\mathcal S_\mu$, $\mathcal S_\nu$ unterscheiden sich um $g_{\mu-\nu}(x-h)+{\rm const}$ (quadratische Ergänzung wie in Satz H (b)), das hat höchstens zwei Nullstellen, und bei gemeinsamer Berührung in $x_0$ ist es $g_{\mu-\nu}(x-x_0)$ mit der einzigen Nullstelle $x_0$. (c) Jede Parabel der Fahne gibt nach (a) über ihre Elationsbahn ein Netz, die Bahnen zerlegen die Menge der Parabeln, und $k$ disjunkte Netze enthalten $kq^2$ Parabeln. Ein Oval durch $V$ mit Tangente $b$ ist dual eine Menge von $q+1$ Geraden von $\pi$, keine drei durch einen Punkt, die die Ferngerade enthält; in ungerader Ordnung bilden die Berührpunkte einer solchen Menge ein Oval und umgekehrt die Tangenten eines Ovals eine solche Menge. Dieses Oval berührt die Ferngerade im Punkt $b$. $\square$

**Befund regulär** ([Ausgabe](../../scripts/fernziel/staerke5_ss/output.txt), Teil A; Lage $((\infty),\{a=[x=0],b=\ell_\infty\})$). [`typ.c`](../../scripts/fernziel/staerke5_ss/typ.c) prüft je Schicht die Schicht- und Bogeneigenschaft an der Geradenliste, bestimmt zu jedem Bogen alle Ergänzungspunkte auf $a$ und $b$ durch Probieren, prüft (R2), und vergleicht alle Paare von Schichten.

| Ebene | Schichten | $a$-regulär / $b$-regulär / nicht regulär | Paare gleicher Fahne: verträglich, (TT) verletzt | Paare verschiedener Fahnen: verträglich |
|---|---|---|---|---|
| $PG(2,q)$, $q=5,7,9,11,13,17,19,23,25,27$ | $2(q-1)$ | $q-1$ / $q-1$ / 0 | alle $(q-1)(q-2)$, nie | keines der $(q-1)^2$ (größte Übereinstimmung 3) |
| `tw27` | 2 | 2 / 0 / 0 | 1 von 1, nie | — |
| Dickson 81 | 8 (Folgerung H) | 8 / 0 / 0 | 28 von 28, nie | — |
| Coulter–Matthews 81 | 1 (Satz P) | 1 / 0 / 0 | — | — |

In `tw27` sind das alle Schichten der Lage (Nr. 369), in $PG(2,q)$ für $q\le27$ ebenfalls (Nr. 368). In den beiden Ebenen der Ordnung 81 sind es die bekannten; weitere sind nicht ausgeschlossen. Eine nicht reguläre Schicht ungerader Ordnung ist nicht bekannt.

**Beobachtung (T∥).** Für einen Bogen $K$ einer $a$-regulären Schicht sei $B^*(K)$ der Punkt von $b$ auf der Tangente des Ovals $K\cup\{V,E(K)\}$ in $E(K)$. In allen gerechneten Netzen (auch in den 5950 von $PG(2,8)$) gilt: Bögen mit gleichem $B^*$ sind punktfremd, und zu jedem Punkt von $b$ gehören $q$ Bögen. Die zweite Parallelklasse der Schicht (neben den Fasern von $E$) besteht also aus den Bögen mit paralleler Tangente im Punkt auf $a$; nach Satz F gilt dasselbe auf jeder Senkrechten. Für Elationsschichten an einem Translationspunkt folgt das aus der Gruppe (die Elationen mit Achse $b$ lassen $B^*$ fest). In $PG(2,8)$ ist $B^*$ der Nukleus, also der Ergänzungspunkt auf $b$, und (T∥) dasselbe wie die $b$-Regularität. Einen Beweis ohne Gruppe für ungerades $q$ habe ich nicht.

### 5. Gerade Ordnung: (R) gilt in PG(2,8), (PN) nicht

**Befund 8** ([Ausgabe](../../scripts/fernziel/staerke5_ss/output.txt), A.3). Die 5950 Netze von $PG(2,8)$ (Nr. 367) sind mit `ueberdeckung.c` neu aufgezählt (70 reine, 5880 gemischte). **Jedes** ist $a$-regulär und $b$-regulär: Jeder Bogen hat einen Ergänzungspunkt auf $a$ und einen auf $b$ (Hyperoval), und Bögen mit gleichem Punkt sind punktfremd, auch in den gemischten Netzen. Jedes der 5950 Netze ist also ein Parabelnetz der Fahne $(V,b)$ und eines der Fahne $(V,a)$.

Unter den 70 reinen Netzen sind alle 2415 Paare bogenfremd und 210 verträglich (die Paare innerhalb der zehn Familien). An jeder der beiden Fahnen ist (TT) in allen 2205 übrigen Paaren verletzt und in keinem der 210 verträglichen.

**Ein Zeuge von Hand.** Über $\mathbb F_8$ sei $P_1:y=x^2$ und $P_2:y=c'x^4+1+c'$ mit $c'\notin\{0,1\}$. Beide sind Parabeln der Fahne $((\infty),\ell_\infty)$ aus verschiedenen reinen Netzen (Lemma P: $g=x^2$ und $g=x^4$). Beide berühren die Gerade $y=1$ im Punkt $(1,1)$: $x^2+1=(x+1)^2$ und $c'x^4+c'=c'(x+1)^4$. Sie teilen einen zweiten Punkt: $c'x^4+x^2+1+c'=(x^2+1)(c'x^2+c'+1)$, also $x^2=(c'+1)/c'\notin\{0,1\}$.

**Folgerung.** Für gerades $q$ ist (PN) falsch (70 statt 7) und (R) in dem einen gerechneten Fall wahr. Der Unterschied zwischen gerader und ungerader Ordnung, den Lemma P verlangt, liegt in der Reduktion aus §3 also in (PN); in $PG(2,8)$ jedenfalls nicht in (R). ((C) und (TT) sind nur hinreichend für (PN); belegt ist, dass in $PG(2,8)$ alle drei falsch sind.) In $PG(2,8)$ hat die Fahne zehn Arten reiner Netze ($q+2$ nach Lemma P: je nachdem, welcher Punkt des Hyperovals der Nukleus des Kegelschnitts ist), in ungerader Ordnung in allen bekannten Fällen eine.

### 6. Relaxation: drei Zusatzgeraden

Eine **Lage mit $j$ Zusatzgeraden** ist $(\Pi,V,\{a_1,\dots,a_j\})$; die übrigen $q+1-j$ Geraden durch $V$ sind sichtbar, Bögen der Form und Schichten sind wie für $j=2$ erklärt ($q^2$ Bögen, paarweise höchstens ein gemeinsamer Punkt; gleichwertig jedes Punktpaar genau einmal). Lemma Z und Satz E (Nr. 368) gelten wörtlich: An einem Translationspunkt ist die Elationsbahn jedes Bogens der Form eine Schicht, und die Bahnen sind paarweise bogenfremd. Die größte Zahl paarweise bogenfremder Schichten ist dort also die Zahl der Bögen durch ein Punktpaar.

> **$(SS_j)$** In einer Lage mit $j$ Zusatzgeraden einer Ebene ungerader Ordnung $q$ gibt es höchstens $j(q-1)$ paarweise bogenfremde Schichten.

$(SS_2)$ ist (SS). In $PG(2,q)$ liefert jede Zusatzgerade $q-1$ Schichten (die Kegelschnitte durch $V$ mit dieser Tangente, ohne ihre Punkte auf den Zusatzgeraden), also mindestens $j(q-1)$. Für $q+1-j\ge4$ (dann bestimmt der Bogen den Kegelschnitt) gilt $(SS_j)$ in $PG(2,q)$ genau dann, wenn jeder $(q+2-j)$-Bogen durch $V$, dessen übrige Punkte auf den sichtbaren Geraden liegen, in einem Kegelschnitt liegt.

**Befund Relaxation** ([Ausgabe](../../scripts/fernziel/staerke5_ss/output.txt), Teil B; [`relax.c`](../../scripts/fernziel/staerke5_ss/relax.c) zählt alle Bögen der Form durch ein Punktpaar und bestimmt zu jedem, um wie viele Punkte auf Zusatzgeraden er sich erweitern lässt). Zusatzgeraden $\ell_\infty$, $[x=0]$, $[x=1]$; in $PG(2,q)$ sind alle Tripel von Geraden durch $V$ gleichwertig.

| $q$ | 7 | 9 | 11 | 13 | 17 | 19 | 23 | 25 | 27 |
|---|---|---|---|---|---|---|---|---|---|
| Bögen durch ein Punktpaar = bogenfremde Elationsschichten | **42** | **72** | **40** | **48** | 48 | 54 | 66 | 72 | 78 |
| $3(q-1)$ | 18 | 24 | 30 | 36 | 48 | 54 | 66 | 72 | 78 |
| davon in einem Oval (Kegelschnitt) | 18 | 24 | 30 | 36 | 48 | 54 | 66 | 72 | 78 |
| davon mit $V$ ein vollständiger $(q-1)$-Bogen | 24 | 48 | 10 | 12 | 0 | 0 | 0 | 0 | 0 |
| Verträglichkeitsgraph der Elationsschichten | zusammenhängend, größte Clique 6 | $9\,K_8$ | $4\,K_{10}$ | $4\,K_{12}$ | nicht gerechnet | | | | |

Die Kontrolle mit zwei Zusatzgeraden gibt $2(q-1)$ für $q=5,\dots,19$ und den Graphen $2K_{q-1}$ für $q\le13$. Mit vier Zusatzgeraden ($[x=2]$ dazu): 24, **288**, **320**, **96**, 64, 72 für $q=7,9,11,13,17,19$ gegen $4(q-1)=24,32,40,48,64,72$.

- **$(SS_3)$ ist für $q=7,9,11,13$ falsch und für $q=17,\dots,27$ richtig.** Das passt zu den bekannten Größen des zweitgrößten vollständigen Bogens in $PG(2,q)$ (für $q=7,9,11,13$ gibt es vollständige $(q-1)$-Bögen, ab $q=17$ nicht; Literatur, aus dem Gedächtnis, nicht nachgeschlagen). Die Zahlen hier sind unabhängig davon gezählt.
- **Die überzähligen Schichten sind nicht regulär.** Ihre Bögen lassen sich um keinen Punkt erweitern. Es gibt also in ungerader Ordnung Schichten (einer Lage mit drei Zusatzgeraden an einem Translationspunkt) aus nicht ergänzbaren Bögen.
- **Die überzähligen Schichten bilden eigene Cliquen.** Die Bahn eines Bogens unter allen Zentralkollineationen mit Zentrum $V$ ist nach Satz E (b) eine Teilfamilie aus $q-1$ Schichten. Für $q=9$ gibt es neun solche Familien statt drei, für $q=11$ und $q=13$ vier, und dort sind je zwei Schichten verschiedener Familien unverträglich. Für $q=7$ sind es sieben Familien mit Verträglichkeiten über Kreuz. Auch „höchstens $j$ Cliquen“ ist in der Relaxation falsch.

**Was das für (SS) heißt.** (SS) ist der Fall $j=2$ einer Aussage, die für $j=3$ bei $q\le13$ falsch ist. In $PG(2,q)$ trennt die beiden Fälle Segres Satz: Ein $q$-Bogen liegt in einem Kegelschnitt, ein $(q-1)$-Bogen erst ab $q=17$. Ein Beweis von (SS) oder von (R) in beliebigen Ebenen kann daher nicht aus Mitteln bestehen, die für $j=3$ und für alle $q$ ebenso gelten; ein Argument mit einer Schwelle ($q\ge17$) ist dadurch nicht ausgeschlossen. Dazu gehören: die Netzeigenschaft der Schicht und Brucks Klassen, Gruppenbahnen (Lemma Z, Satz E), jede Abzählung über Punktpaare und Fahnen. Ohne Schwelle muss er benutzen, dass durch jeden Punkt des Bogens genau zwei Tangenten gehen (dem Bogen fehlt genau ein Punkt zum Oval). In $PG(2,q)$ ist das Segres Tangentenlemma. Die Lage ist damit dieselbe wie bei (BZ) ([BZ](STAERKE5_BZ_FABLE.md) §7): Es fehlt ein Ersatz für das Tangentenlemma ohne Körper.

### 7. Was nicht trägt, und warum

Die Wege, die der Auftrag nennt, einzeln:

1. **Parallelklassen.** Eine Schicht ist ein Netz der Defizienz 2 und hat nach Bruck zwei Klassensysteme. In einer regulären Schicht ist das eine die Faserung nach dem Ergänzungspunkt, das andere in allen Daten die nach der Tangentenrichtung (Beobachtung (T∥)). Für eine beliebige Schicht kenne ich keine geometrische Deutung der Klassen; die Relaxation zeigt, dass aus den Klassen allein keine folgt.
2. **Ergänzungspunkte.** Das ist (R). (R) für Schichten in Familien ist notwendig für (E) (Satz 4), und (E) ist ab $q=11$ offen (Nr. 358–360). Ob schon aus (R1) allein (R2) folgt, also ob zwei Bögen einer Schicht mit gleichem Ergänzungspunkt punktfremd sein müssen, habe ich nicht entscheiden können. Abzählen gibt nur: Höchstens zwei Bögen einer Schicht mit gleichem Ergänzungspunkt $A$ gehen durch einen sichtbaren Punkt (beide sind dort Tangenten an die Gerade durch $A$, und es gibt nur zwei), also höchstens $2q$ Bögen je Punkt $A$.
3. **Elationen.** An einem Translationspunkt genügt ein ergänzbarer Bogen (Satz 6 (a)), und (SS) ist dort (BZ). Ob jeder Bogen der Form an einem Translationspunkt ergänzbar ist, ist offen; in der Relaxation ist die Antwort nein. Übrig bleibt die Zahl der Parabeln einer Translationsebene (Satz 6 (c)).
4. **Parität.** Lemma Q unten ist die Paritätsaussage für zwei Ovale. Sie verbietet die Konfiguration von (TT) nicht.
5. **Abzählung über mehrere Schichten.** Jede Identität, die über die Schichten additiv ist (Punktpaare, Fahnen, innere und äußere Punkte), gilt für jede Zahl bogenfremder Schichten gleich. Eine Schranke braucht eine Packung (Singleton unter (C), Schubfach unter (TT)), und die verlangt eine Aussage über zwei Parabeln aus verschiedenen Netzen. Über die weiß man ohne weitere Annahme nur, dass sie verschieden sind.

**Lemma Q (Parität zweier Ovale).** Seien $O,O'$ Ovale einer Ebene ungerader Ordnung. Dann ist $\lvert O\cap O'\rvert$ modulo 2 gleich der Zahl der Tangenten von $O$, die $O'$ in genau einem Punkt treffen.

*Beweis.* Zähle die Paare $(p,t)$ mit $p\in O'$, $t$ Tangente von $O$ durch $p$. Ein Punkt von $O'\cap O$ liegt auf einer Tangente von $O$, ein Punkt von $O'\setminus O$ auf keiner oder zweien. Andererseits trägt jede Tangente $\lvert t\cap O'\rvert\in\{0,1,2\}$ bei. $\square$

Für zwei Parabeln derselben Fahne, die eine Gerade $z$ im selben Punkt $u$ berühren, sind $b$ und $z$ gemeinsame Tangenten; jede weitere Tangente von $O$, die $O'$ einmal trifft, ist eine gemeinsame Tangente. Also: **Die Zahl der weiteren gemeinsamen Punkte ist modulo 2 gleich der Zahl der weiteren gemeinsamen Tangenten.** (TT) verlangt, dass die erste Zahl null ist. Ein weiterer gemeinsamer Punkt mit einer weiteren gemeinsamen Tangente ist mit der Parität verträglich. Dieselbe Rechnung für Bögen der Form steht als $T^{\mathsf T}T\equiv I+J+D'$ in [Schicht](STAERKE5_SCHICHT_FABLE.md) §6.

**Einschätzung.** Ich halte (SS) für wahr und (R), (PN) für den richtigen Schnitt, weil er in allen Daten sauber ist und in gerader Ordnung genau eine der beiden Hälften fällt. Beweisbar ist mit den vorhandenen Mitteln keine Hälfte. Das ist eine Einschätzung.

### 8. Rechnungen und Reproduktion

```sh
cd scripts/fernziel/staerke5_ss
sha256sum -c SHA256SUMS
./run_all.sh | diff -u output.txt -       # etwa 8 min auf einem Kern (gemessen 447 s und 505 s)
```

- [`koerper.py`](../../scripts/fernziel/staerke5_ss/koerper.py): $\mathbb F_{p^n}$ als Tabellen, eigene Arithmetik.
- [`lagen.py`](../../scripts/fernziel/staerke5_ss/lagen.py): schreibt eine Lage als Wortliste (jede Gerade außerhalb von $V$ mit ihren Punkten auf $a$, $b$ und den sichtbaren Geraden) und die bekannten Schichten: $PG(2,q)$, `tw27` ($x*m=xm+x^3m^9$, Schichten $\pm x^4+x*m+b$), Coulter–Matthews 81 ($x^{14}$), Dickson 81 (Mittelkern durch Probieren bestimmt, acht Elemente), alle Netze von $PG(2,8)$ über [`ueberdeckung.c`](../../scripts/fernziel/staerke5_bz/ueberdeckung.c) (unverändert aus `staerke5_bz`). Eigener Bau, nicht aus `ebenen.py` oder `ebenen_lf.py`.
- [`typ.c`](../../scripts/fernziel/staerke5_ss/typ.c): prüft die Geradenliste (jedes Punktpaar auf genau einer Geraden, beide Klassen), jede Schicht (Paarüberdeckung, Bogeneigenschaft), Ergänzungspunkte, (R2), die Tangentenpaarung aus Lemma M, $B^*$, und je Paar von Schichten gemeinsame Bögen, größte Übereinstimmung mit und ohne Spalte $E$, und (TT).
- [`relax.c`](../../scripts/fernziel/staerke5_ss/relax.c), [`relax.py`](../../scripts/fernziel/staerke5_ss/relax.py): Tiefensuche über die sichtbaren Geraden einer Lage mit $j$ Zusatzgeraden (kleinste Auswahl zuerst), Erweiterbarkeit auf den Zusatzgeraden; Elationsbahnen, direkte Schichtprüfung jeder Bahn, Verträglichkeitsgraph.

**Kontrollen.** `typ.c` prüft jede Eingabe als Ebene und jede Schicht als Schicht; jeder Abschnitt endet mit „Fehler 0“. $PG(2,q)$: je Fahne $q-1$ reguläre Schichten, wie Satz 5; die Zahl der Schichten in $PG(2,8)$ (5950, davon 70 rein) stimmt mit Nr. 367 überein. `relax.c` gibt für $j=2$ die Zahl $2(q-1)$ aus Nr. 368 und für $j=3$, $q\ge17$ die Zahl $3(q-1)$; die Tangentenpaarung aus Lemma M ist in jedem Punkt jedes Bogens jeder regulären Schicht geprüft.

**Was die Rechnung nicht prüft.** Dass `tw27`, die Dickson- und die Coulter–Matthews-Ebene die Ebenen dieses Namens sind, steht auf der Bauart; geprüft ist, dass die Wortlisten Ebenen und die Wörter Schichten sind. Die Vollständigkeit der Schichtlisten steht auf Nr. 368 und 369 ($PG(2,q)$, `tw27`); in Ordnung 81 sind nur bekannte Schichten geprüft. Satz F, Lemma M, Satz 3 bis 6 und Lemma Q sind Handbeweise; Segres Satz und Bruck sind Literatur.

Lauf `STAERKE5-SS`, 24.12.2026. Zielzelle $CA(q^5;5,q+2,q)$, hier Modellrechnung zur Vermutung (SS) für $q=5$ bis 27 und 81, kein Suchlauf. Vollständige Aufzählung, deterministisch, kein Startwert. Python 3.13.18, gcc 13.3.0, Intel Xeon 2,10 GHz, 1 Thread. Zeitlimit: keine Einzelrechnung über 1 h; die längste (`relax`, $q=27$, $j=3$, $5{,}2\cdot10^8$ Knoten) läuft etwa 5 min, Durchsatz etwa $1{,}7\cdot10^6$ Knoten/s. Kein Bestwert. Belegart: vollständige Rechnung mit Kontrollen; Handbeweise C. Laut Auftrag kein Eintrag in RUN_LOG, STATUS, THEOREMS, FERNZIEL.

**Gegenlese bisher.** Ein frischer Agent derselben Modellfamilie hat §1 bis §8 Schritt für Schritt gelesen und die Zahlen mit eigenen Programmen nachgerechnet, ohne die Programme dieses Verzeichnisses zu benutzen ([`gegenlese/`](../../scripts/fernziel/staerke5_ss/gegenlese/), `run.sh` etwa 10 min, [Ausgabe](../../scripts/fernziel/staerke5_ss/gegenlese/output.txt)).

- **Beweise:** keine Lücke gefunden in Lemma 1, Satz F, Lemma M, Satz 3, Satz 4, Satz 5, Satz 6, Lemma Q.
- **Zahlen:** keine Abweichung. Bestätigt sind die Relaxation mit drei Zusatzgeraden für $q=7$ bis 27 (Bögen je Punktpaar, Zahl in Kegelschnitten, vollständige Bögen), die Kontrollen mit zwei und vier Zusatzgeraden, die Graphen ($q=9$: neun $K_8$, davon sechs aus vollständigen Bögen; $q=11,13$: vier Cliquen, eine aus vollständigen Bögen; $q=7$: zusammenhängend, 159 Kanten, größte Clique 6), Typ, (R2), Verträglichkeit, (TT), Lemma M und (T∥) in $PG(2,q)$ für $q=5$ bis 27 und in `tw27`, in $PG(2,8)$ die 70 reinen Netze, die Zahlen 210, 2205 und das Handbeispiel für alle sechs $c'$, und mit eigenem Algorithmus X alle 5950 Netze samt ihrer Regularität. Die Suche des Gegenlesers arbeitet nach demselben Schema wie `relax.c` (gleiche Knotenzahlen bis $q=23$); deshalb zählt dort ein zweites, naives Programm für $q\le19$ noch einmal. Für $q=23,25,27$ gibt es damit zwei Programme gleicher Bauart.
- **Eingearbeitete Präzisierungen:** „(PN) gleich (BZ) am Translationspunkt“ war zu stark (gleich ist (SS)); „die Ungeradheit geht in (C) oder (TT) ein, nicht in (R)“ ist nur für (PN) belegt; (C) und (TT) hießen „schwächer“ als (PN), sie sind hinreichend; die Gleichwertigkeit in §6 braucht $q+1-j\ge4$, und die Relaxation trifft nur Beweise ohne Schwelle in $q$; (T∥) folgt aus der Gruppe nur für Elationsschichten; in Lemma M fehlte die Zählung der Parabeln durch einen Punkt; in Satz 4 ist Bruck durch ein direktes Argument ersetzt; $q=5$ in Satz 5 (c) ist jetzt ein Argument statt einer Rechnung.
- **Nicht geprüft hat er:** die Dickson- und die Coulter–Matthews-Ebene der Ordnung 81, die Vollständigkeit der Schichtlisten (Nr. 368, 369), die Graphen der Relaxation für $q\ge17$ und für vier Zusatzgeraden, die Literaturangaben, die Programme dieses Verzeichnisses selbst.

Das ist eigenfamiliär und ersetzt keine Gegenlese durch Dot, Sol oder Gemini.

## Teil 2 · Was sich ergibt (Vorschläge, nicht ausgeführt)

1. **Fremdgegenlese.** Satz F, Lemma M, Satz 3 und Satz 5 (a) sind kurz und brauchen nur Abzählen. Die Zahlen der Relaxation lassen sich mit einem eigenen Programm in Sekunden prüfen ($q\le13$).
2. **Parabeln in Translationsebenen (Satz 6 (c)).** (PN) am Translationspunkt ist eine Frage über Translationsebenen ungerader Ordnung: höchstens $q^2(q-1)$ Ovale, die die Ferngerade in einem gegebenen Punkt berühren. Gerechnet ist die Zahl in $PG(2,q)$ ($q^2(q-1)$), in `tw27` ($2q^2$ bzw. 0) und in sieben weiteren Ebenen (0, Nr. 368). Eine Literaturwache zu Ovalen in Translationsebenen (Anzahl, Parabeln, Translationsovale) wäre der nächste Schritt; ich habe nicht gesucht.
3. **(R1) ⇒ (R2)?** Ob in einer Schicht ungerader Ordnung zwei Bögen mit gleichem Ergänzungspunkt punktfremd sein müssen, ist eine kleine, scharf gestellte Frage. Liegen alle Ergänzungspunkte auf $a$, so ist das gleichwertig dazu, dass in keinem sichtbaren Punkt zwei Bögen der Schicht dieselbe echte Tangente haben (jede Gerade durch einen sichtbaren Punkt $u$ berührt dort genau zwei Bögen, als echte Tangente oder als Sehne durch den Ergänzungspunkt, und jeder Bogen durch $u$ hat von jeder Art eine). Ebenso offen ist, ob die Ergänzungspunkte einer Schicht immer auf derselben Zusatzgeraden liegen. Ein Beweis beider Aussagen machte „regulär“ gleich „jeder Bogen ergänzbar“.
4. **Beobachtung (T∥) beweisen oder widerlegen.** Sie sagt, dass die Tangentenpaarung aus Lemma M nur von der Senkrechten abhängt. Mit ihr hätte jedes Parabelnetz eine Art Ableitung; das wäre ein Ansatz für (TT).
5. **$PG(2,q)$: jede Schicht regulär, für alle ungeraden $q$.** Für $q\le27$ gerechnet (Nr. 368). Der Beweis von Satz 5 (a) zeigt den Weg: Die $q$ Bögen der Schicht durch einen sichtbaren Punkt unterscheiden sich paarweise um Elemente weniger Geraden im Raum der Polynome. Ohne Regularität sind es drei Richtungen je Typ und gemischte Paare; die Fallunterscheidung ist endlich, aber nicht ausgeführt.
6. **Für THEOREMS (Entscheidung beim Abnehmer).** In Frage kämen: Satz F mit Lemma M; Satz 5; der Befund zur Relaxation; Befund 8 als Ergänzung zu Nr. 367. (SS), (R), (PN), (C), (TT), (X) sind Vermutungen und gehören in die Zeile STAERKE5 von ANSAETZE (dort eingetragen).

## Credit

Vermutung (SS) und das Bild der zwei Cliquen: Opus (Nr. 369, Nachtrag 232). Lokalform, Schichten, Satz E, H, P: Fable und der Gegenleser von Nr. 368. Eindeutigkeit des Ergänzungspunkts und das Sternkriterium: Sol (Nr. 360). Der Schubfachschluss über zwei Zusatzklassen: Fable (Lemma NC, Satz S5, Nr. 358). Segre, Bruck, Singleton: Literatur. Hier neu für das Repo (Fable): die Begriffe regulär und Parabelnetz, Satz F, Lemma M, die Reduktion auf (R) und (PN) mit (C), (TT), (X), Satz 5 (a), Satz 6 (c), Befund 8 zur Regularität aller Netze von $PG(2,8)$, die Relaxation mit $j$ Zusatzgeraden und ihr Befund.

## HANDOVER

```text
branch: claude/vigilant-feynman-z1zf8x (von main ce4eb2e)
commit: siehe PR
target: CA(q^5;5,q+2,q), q ungerade: Vermutung (SS) (hoechstens 2(q-1) paarweise bogenfremde Schichten je Lage); Theorie und Modellrechnung, kein Suchlauf
ergebnis: (SS) nicht bewiesen, nicht widerlegt.
  Satz F: a-regulaere Schichten der Lage (V,{a,b}) = Parabelnetze der Fahne (V,b); regulaere Schichten je Lage = nu(V,a) + nu(V,b).
  Reduktion: (R) und (PN) => (SS); (C) => (PN) (Singleton); (TT) => (PN) (Schubfach); (R),(C),(X) => hoechstens zwei Cliquen; (E) und (PN) => (D3).
  Satz 5: PG(2,q), q ungerade: nu = q-1 je Fahne, regulaere Schichten bilden 2 K_{q-1}. Satz 6: Translationspunkt, (PN) = Zahl der Parabeln der dualen Translationsebene.
  Daten: alle bekannten Schichten ungerader Ordnung regulaer (PG q <= 27, tw27, Dickson 81, CM 81); PG(2,8): 5950 Netze regulaer, (TT) in 2205 von 2415 Paaren reiner Netze verletzt.
  Relaxation, drei Zusatzgeraden, PG(2,q): 42, 72, 40, 48 bogenfremde Schichten fuer q = 7, 9, 11, 13 (3(q-1) = 18, 24, 30, 36); genau 3(q-1) fuer q = 17..27.
live_record: keiner
run_log (letzte 3, unveraendert): SDP3 | STAERKE5-LOKALFORM | LEMMA-Z-NABENREICH
gate_status: verifiers SHA 3/3, test_verifiers 23/23, git diff origin/main -- verifiers/ leer; run_all.sh Exit 0, "Fehler 0" in 15 Abschnitten;
  Gegenlese (eigenfamiliaer, eigene Programme): 0 Abweichungen in den Zahlen, 0 Luecken, 6 Praezisierungen, eingearbeitet
files: 17 neu (1 Bericht, 8 unter scripts/fernziel/staerke5_ss/, 8 unter gegenlese/) / 1 geaendert (docs/ANSAETZE.md, Zeile STAERKE5) / geschuetzte Pfade leer
deviations: THEOREMS, RUN_LOG, STATUS, FERNZIEL laut Auftrag nicht geaendert (weicht von AGENTS.md §2 ab); kein Beweis von (SS), auch nicht fuer eine
  Klasse ueber PG(2,q) hinaus; Fassung nach der Einarbeitung nicht erneut gegengelesen; keine Literatursuche; Graph der Relaxation nur q <= 13;
  Budget: Vorlaeufe ca. 10 min, run_all.sh zweimal (447 s, 505 s; gleich bis auf eine nachtraeglich ergaenzte Ausgabespalte), Gegenlese run.sh ca. 10 min
unverified: Satz F, Lemma M, Satz 3-6, Lemma Q (Handbeweis C, nur eigenfamiliaer gegengelesen); (R), (PN), (C), (TT), (X), (T||) (Vermutung bzw. Beobachtung);
  "jede Schicht in PG(2,q) regulaer" nur q <= 27 ueber Nr. 368; Vollstaendigkeit der Schichtlisten aus Nr. 368, 369 uebernommen; Segre, Bruck, Groessen
  vollstaendiger Boegen (Literatur, teils Gedaechtnis); Namen der Ebenen (Bauart); Ordnung 81 nur bekannte Schichten, nicht vom Gegenleser geprueft
repro: cd scripts/fernziel/staerke5_ss && sha256sum -c SHA256SUMS && ./run_all.sh | diff -u output.txt -
sha256 (output.txt): 436b8cdd9aa058c0a5436d9af9d47fc4d920d651ae510134ecd9fbf889cfac73
decision_question: Was zuerst? (kein Tabellenwert in allen Optionen)
  A: Fremdgegenlese von Satz F, Satz 3, Satz 5 (a) und Wiederholung der Relaxation (q <= 13 in Sekunden); keine Formel.
  B: Literaturwache "Parabeln/Ovale in Translationsebenen ungerader Ordnung": Schranke q^2 (q-1) je Fernpunkt; Vorhersage: keine bekannte Schranke.
  C: (R1) => (R2) und "jede Schicht in PG(2,q) regulaer" fuer alle ungeraden q (Fallunterscheidung ueber drei Richtungen); Vorhersage: machbar.
```
