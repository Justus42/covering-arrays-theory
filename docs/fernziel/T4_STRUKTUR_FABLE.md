# t = 4 an der Bush-Schranke: Paarwörter über alle Schichten

22.12.2026 · T4-STRUKTUR · Fable (Claude Code) · Basis `6d3a005` · Handbeweise **nicht gegengelesen (C)**, Rechnungen mit Befehl in §7.

Grundlage: [Moonshot (Astra)](T4_MOONSHOT_ASTRA.md), [Zwei Erzeuger (Astra)](T4_ZWEI_ERZEUGER_ASTRA.md), [SAT (Opus)](T4_SAT_OPUS.md), [Gemini-Gegenlese zu #625](GEMINI_GEGENLESE_625_2026-12-21.md), Nachträge 165, 167, 179 in [Abnahme 2](R3_TQ_ABNAHME_2_CLAUDE.md), [R4-Moonshot (Fable)](R4_MDS_MOONSHOT_FABLE.md) §3.2–3.3.
Code: [`scripts/fernziel/t4_struktur/`](../../scripts/fernziel/t4_struktur/), [Ausgabe](../../scripts/fernziel/t4_struktur/output.txt), [Prüfsummen](../../scripts/fernziel/t4_struktur/SHA256SUMS).

## Teil 1 · Ergebnis und Urteil

**Urteil.** Kein Ausschluss eines $(q+2,q^4,q-1)_q$-Codes für eine unendliche Familie. Der Weg „die Kopplung der Schichten erzwingt miquelsche Ebenen“ trägt nicht. Der Grund ist benennbar (Satz 3): Auf der Ebene der Berührkreise lassen sich alle $q+2$ Sichten auf ein Codewort zugleich miquelsch wählen, sobald $q\equiv3\pmod 4$. Neu sind drei Dinge.

1. **Ein kleineres Objekt.** Die Wörter, die mit einem festen Codewort an genau zwei Stellen übereinstimmen, über alle Schichten zugleich. Sie erfüllen vier exakte Regeln B, H, P2, D (§4.1). Die Regel H ist neu im Repo: Zwei solche Wörter mit genau einer gemeinsamen Nullstelle stimmen sonst an genau 0 oder 2 Stellen überein.
2. **Ein Modell für $q\equiv3\pmod 4$.** Das harmonische Gegenbeispiel von Gemini lässt sich auf alle $q-1$ Schichten und alle $q+2$ Koordinaten heben (Modell $HL(q)$). Es erfüllt B, H und P2. Es scheitert an D (disjunkte Paare, ab $q=7$) und, für $3\nmid q$, an der Tripelzählung modulo 3.
3. **Zwei Unerfüllbarkeiten ohne Tripelwörter.** Bei $q=5$ sind schon B und H unerfüllbar. Bei $q=7$ sind B, H, P2, D unerfüllbar, wenn die Berührstrukturen Seiten haben wie in der miquelschen Ebene (Annahme (S), §4.4). Beides ist Rechnung mit geprüftem DRAT-Zertifikat. Ohne (S) blieb $q=7$ in 50 Minuten je Lauf ohne Ergebnis.

| Aussage | Belegart | Bereich |
|---|---|---|
| **Satz 1.** „Stimmen genau auf dem Paar $e$ überein“ ist eine Äquivalenzrelation mit Klassen der Größe $q$ (Berührbündel). | Handbeweis (C); Rechnung am Code für $q=3$ | jedes $q$, jedes Alphabet |
| **Satz 2.** Regeln um ein Codewort: (a) 0 oder 2 Tangenten, (b) Horozykel-Regel 0/2, (c) Parallelpaarung. Folgerung: je Koordinate eine Berührstruktur $\Sigma_A$ mit $q^2-1$ Punkten und Blöcken. | (a) bekannt (Qvist; Nachträge 165, 167). (b), (c) Handbeweis (C); Rechnung für $q=3$ am Code, für $q=3,5,7,11,13$ an miquelschen Ebenen | $q$ ungerade |
| **Satz 3.** $HL(q)$ erfüllt B, H, P2. | Handbeweis (C); Rechnung für $q=3,7,11,19$ | Primzahlpotenzen $q\equiv3\pmod 4$ |
| $HL(q)$ verletzt D mit bis zu 5 gleichen Stellen. | Rechnung | $q=7,11,19$ |
| $HL(q)$ lässt keine Tripelwörter zu. | Handbeweis (C) aus Geminis Konstruktion und Astras Kongruenz; Rechnung für $q=5,7,11,13$ | $3\nmid q$ |
| B und H zusammen sind unerfüllbar. | Rechnung, DRAT mit `drat-trim` geprüft, mit und ohne Symmetriebrechung | $q=5$ |
| B, H, P2, D und (S) zusammen sind unerfüllbar. | Rechnung, DRAT mit `drat-trim` geprüft | $q=7$ |
| B, H, P2, D ohne (S). | **kein Befund** (Zeitlimit 50 min, zwei Läufe) | $q=7$ |
| Binärer Quotient für $q\equiv1\pmod 4$: Schnitte sind symmetrische Konferenzmatrizen. Bei $q=5$ unlösbar, bei $q=9$ lösbar. | Handbeweis (C) für die Äquivalenz und für $q=5$; Rechnung für $q=5$ (UNSAT) und $q=9$ (Zeuge geprüft) | Teil 2, Punkt 1 |
| Pol- und Transitivitätsklauseln im Ein-Schicht-Gerüst: kein Gewinn. | Rechnung (Konfliktzahlen, §6) | $q=7$ |

„Bekannt“ heißt: steht im Repo oder ist klassisch. Zur Neuheit der übrigen Aussagen gibt es keine Literaturprüfung (§8).

### 1. Rahmen

$C\subseteq S^N$ sei ein $(q+2,q^4,q-1)_q$-Code über einem Alphabet $S$ mit $q$ Symbolen, $N$ die Menge der $q+2$ Koordinaten. Je vier Koordinaten bestimmen das Codewort, zwei Codewörter stimmen an höchstens drei Stellen überein. $\operatorname{agr}(u,v)$ ist die Menge der Stellen, an denen $u$ und $v$ übereinstimmen.

- **Schicht.** Für $A\in N$, $a\in S$ ist $L_A^a=\{u:u_A=a\}$ eine Laguerre-Ebene der Ordnung $q$: Erzeuger sind die Koordinaten $\ne A$, Punkte die Paare (Koordinate, Symbol), Kreise die Wörter (Nachtrag 165).
- **Zweierschnitt.** Für ein Paar $e=\{A,B\}$ und Werte $(a,b)$ bilden die $q^2$ Wörter mit diesen Werten eine affine Ebene ohne eine Parallelklasse: Punkte $(m,\sigma)$ mit $m\notin e$, Geraden die Wörter und die $q$ Senkrechten $\{m\}\times S$. Sie ist die Ableitung von $L_A^a$ im Punkt $(B,b)$ und zugleich die von $L_B^b$ in $(A,a)$.
- **Schon im Repo, hier nicht wiederholt.** Für ungerades $q\ge5$ ist kein Zweierschnitt desarguessch ([R4](R4_MDS_MOONSHOT_FABLE.md), Satz A, mit Segre). Also ist keine Schicht miquelsch. Für Primzahlen folgt der Ausschluss aus der Vermutung, dass Ebenen von Primzahlordnung desarguessch sind. Für $q=9$ folgt er aus Steinkes Klassifikation (Nr. 317).

Alle Aussagen unten sind symmetrisch in den $q+2$ Koordinaten. Die „Schichtspalte“ der bisherigen Berichte ist keine ausgezeichnete Koordinate.

### 2. Satz 1: Berührbündel

**Satz 1.** Sei $e\subseteq N$ ein Paar. Auf $C$ ist die Relation „$u=v$ oder $\operatorname{agr}(u,v)=e$“ eine Äquivalenzrelation. Jede Klasse hat $q$ Wörter. Die Klassen innerhalb eines Zweierschnitts sind dessen fehlende Parallelklasse.

*Beweis.* Sei $W$ ein Zweierschnitt zu $e$. Zwei Wörter aus $W$ stimmen außerhalb von $e$ an höchstens einer Stelle überein. Wir sagen dann, sie treffen sich.

Sei $u\in W$. Zu jeder Stelle $m\notin e$ gibt es genau $q-1$ weitere Wörter in $W$ mit dem Wert $u_m$ an $m$. Diese Mengen sind für verschiedene $m$ disjunkt. Also treffen genau $q(q-1)$ Wörter das Wort $u$, und die Menge $D(u)$ der übrigen hat $q-1$ Elemente.

Sei $v\in D(u)$ und $m\notin e$. Unter den $q$ Wörtern von $W$ mit dem Wert $v_m$ an $m$ gibt es zu jeder Stelle $m'\notin e\cup\{m\}$ genau eines mit dem Wert $u_{m'}$ an $m'$ (vier Stellen bestimmen das Wort). Diese $q-1$ Wörter sind von $v$ verschieden, weil $v$ das Wort $u$ nicht trifft. Sie sind paarweise verschieden, weil kein Wort $\ne u$ das Wort $u$ zweimal trifft. Also trifft jedes Wort $\ne v$, das $v$ trifft, auch $u$.

Die Umkehrung lautet: Wer $u$ nicht trifft und von $v$ verschieden ist, trifft $v$ nicht. Also liegt $(D(u)\cup\{u\})\setminus\{v\}$ in $D(v)$. Beide Mengen haben $q-1$ Elemente, sind also gleich. Damit ist $D(u)\cup\{u\}=D(v)\cup\{v\}$, und die Relation ist transitiv. $\square$

Das ist die Vervollständigung eines Netzes der Defizienz 1 (Bruck) und zugleich das Berühraxiom der Laguerre-Ebene $L_A^a$ im Punkt $(B,b)$. Der Beweis oben braucht beides nicht.

**Folgerungen.**
- **Genau-eins-Regel.** Zwei verschiedene Wörter, die auf $e$ übereinstimmen, stimmen an genau einer weiteren Stelle überein oder liegen im selben Bündel zu $e$. Mit einer virtuellen Spalte $\infty_e$, die jedem Wort sein Bündel zuordnet, heißt das: genau eine weitere Übereinstimmung in $(N\setminus e)\cup\{\infty_e\}$.
- **Projektiver Abschluss.** Jeder Zweierschnitt ist eine volle affine Ebene mit $q+1$ Parallelklassen: $q$ aus den Stellen $m\notin e$ (Dreierbündel: $q$ Wörter mit drei festen Werten) und eine aus den Paarbündeln.

### 3. Satz 2: Drei Regeln um ein Codewort

Sei $q$ ungerade, $c\in C$ und $A\in N$. Alle drei Regeln spielen in der Laguerre-Ebene $L=L_A^{c_A}$, in der $c$ ein Kreis ist. Benutzt wird der Satz von Qvist: In einer projektiven Ebene ungerader Ordnung liegt jeder Punkt außerhalb eines Ovals auf genau 0 oder 2 Tangenten.

**Satz 2.**

- **(a) Tangentenzahl (bekannt).** Seien $x\ne y$ Stellen $\ne A$ und $\sigma\ne c_x$, $\tau\ne c_y$. Unter den $q$ Wörtern mit $(u_A,u_x,u_y)=(c_A,\sigma,\tau)$ stimmen genau 0 oder 2 mit $c$ an genau zwei Stellen überein.
- **(b) Horozykel-Regel.** Seien $u,u'\in C$ mit $\operatorname{agr}(c,u)=\{A,B\}$ und $\operatorname{agr}(c,u')=\{A,B'\}$, $B\ne B'$. Dann stimmen $u$ und $u'$ außerhalb von $A$ an genau 0 oder 2 Stellen überein.
- **(c) Parallelpaarung.** Sei $i\ne A$ eine Stelle, $s\ne c_i$ und $\pi$ der Zweierschnitt $(u_A,u_i)=(c_A,s)$. Zu jedem $B\notin\{A,i\}$ gibt es genau ein $t_B\in\pi$ mit $\operatorname{agr}(c,t_B)=\{A,B\}$. Die $t_B$ liegen in $q$ verschiedenen Bündeln zu $\{A,i\}$. Im Bündel von $t_B$ stimmen $(q-1)/2$ der übrigen Wörter mit $c$ außerhalb von $A$ an genau zwei Stellen überein, die anderen an keiner. Diese Stellenpaare bilden ein perfektes Matching von $N\setminus\{A,i,B\}$.

*Beweis.* (a) Leite $L$ im Punkt $(x,\sigma)$ ab. Die Geraden sind die Wörter mit $u_A=c_A$, $u_x=\sigma$. Das Wort $c$ geht nicht durch $(x,\sigma)$. Jede Gerade stimmt mit $c$ schon an $A$ überein, trifft den Graphen von $c$ also höchstens zweimal. Mit dem Fernpunkt $V$ der Senkrechten ist der Graph ein Oval, und die Ferngerade $\ell_\infty$ berührt es in $V$. Der Punkt $(y,\tau)$ liegt nicht auf dem Oval. Die Geraden durch ihn sind die $q$ genannten Wörter und die Senkrechte. Die Senkrechte ist Sekante. Qvist.

(b) Leite $L$ im Punkt $(B,c_B)$ ab. $c$ und $u$ sind Geraden, und sie sind parallel, denn sie liegen im selben Bündel zu $\{A,B\}$ (Satz 1). $u'$ geht nicht durch $(B,c_B)$, ist also wie in (a) ein Oval $O'$ mit Tangente $\ell_\infty$ in $V$. Die Gerade $c$ trifft $O'$ nur in $(B',c_{B'})$, ist also Tangente. Der Fernpunkt $\delta$ von $c$ liegt auf den Tangenten $\ell_\infty$ und $c$, nach Qvist auf keiner dritten. Die Gerade $u$ geht durch $\delta$ und ist weder $c$ noch $\ell_\infty$. Also ist sie Sekante oder Passante von $O'$.

(c) Leite $L$ in $(i,s)$ ab. $c$ ist ein Oval, $t_B$ seine Tangente im Punkt $(B,c_B)$. Jeder Fernpunkt $\delta\ne V$ liegt auf der Tangente $\ell_\infty$ und nach Qvist auf genau einer weiteren Tangente. Das gibt die Bijektion zwischen den $q$ Bündeln und den $q$ affinen Ovalpunkten. Die übrigen $q-1$ Geraden durch $\delta$ sind Sekanten oder Passanten. Jeder der $q-1$ übrigen affinen Ovalpunkte liegt auf genau einer von ihnen. $\square$

In der Sprache eines Bogens $K$ in einer Schicht (Astra): (c) ordnet jedem Tripelwort $x_{ACD}$ und jedem seiner Punkte $A$ einen **Pol** $B=\mathrm{pol}_A(CD)\notin\{A,C,D\}$ zu. $x_{ACD}$ und $x_{AB}$ stimmen dann nur in $A$ überein. Für festes $(A,B)$ bilden die Paare $\{C,D\}$ mit Pol $B$ ein perfektes Matching. Das ist eine zweite Fast-Einfaktorisierung je Bogenpunkt neben der von Gemini und Opus (dort: Tangenten, die sich auf einer Senkrechten treffen; hier: Sekanten parallel zu einer Tangente).

**Folgerung (Berührstruktur).** Für $c$ und $A$ sei $\Sigma_A(c)$ die Inzidenzstruktur mit den Punkten $(m,\sigma)$, $m\ne A$, $\sigma\ne c_m$, und den Wörtern $u$ mit $\operatorname{agr}(c,u)=\{A,B\}$ für ein $B$ als Blöcken. Es gibt $q^2-1$ Punkte und $q^2-1$ Blöcke, jeder Block hat $q$ Punkte, jeder Punkt liegt auf $q$ Blöcken. Zwei Punkte liegen nach (a) auf 0 oder 2 gemeinsamen Blöcken, zwei Blöcke haben nach (b) und Satz 1 genau 0 oder 2 gemeinsame Punkte. Jede Zusammenhangskomponente ist also ein Semibiplan. In der miquelschen Ebene sind es zwei Komponenten mit je $(q^2-1)/2$ Punkten, die beiden Seiten des Kreises (Rechnung, $q\le13$). Ob das in jeder Laguerre-Ebene ungerader Ordnung so ist, weiß ich nicht.

**Bemerkung (gerades $q$; Handbeweis, Rechnung nur für $q=4$).** Dort gehen alle Tangenten eines Ovals durch den Nukleus. In (b) ist $\delta$ der Nukleus von $O'$, also ist $u$ Tangente: $u$ und $u'$ stimmen außerhalb von $A$ an genau einer Stelle überein.

### 4. Das Paarwort-Gerüst über alle Schichten

#### 4.1 Definition und Regeln

Benenne die Symbole jeder Spalte so um, dass $c$ das Nullwort ist. Für jedes Paar $e\subseteq N$ gibt es genau $q-1$ Codewörter mit Nullstellen genau $e$. Nach Satz 1 bilden sie mit $c$ ein Bündel. $MP(q)$ ist das folgende Objekt: zu jedem der $\binom{q+2}2$ Paare $e$ ein Bündel aus $q-1$ Wörtern $N\setminus e\to\{1,\dots,q-1\}$, mit den Regeln

- **B.** In jeder Spalte $x\notin e$ tragen die $q-1$ Wörter des Bündels $e$ alle Werte genau einmal.
- **H.** Für $e\cap e'=\{A\}$ stimmen je zwei Wörter der Bündel $e$, $e'$ an genau 0 oder 2 Stellen überein.
- **P2.** Zu $A$ und zwei Punkten $(x,\sigma)$, $(y,\tau)$ mit $x\ne y$ gehen genau 0 oder 2 Wörter mit Nullstelle $A$ durch beide.
- **D.** Für $e\cap e'=\emptyset$ stimmen zwei Wörter an höchstens 3 Stellen überein.

B folgt aus Satz 1, H aus Satz 2(b), P2 aus Satz 2(a), D aus dem Mindestabstand. Ein Code liefert also zu jedem Codewort eine Lösung von $MP(q)$.

**Verhältnis zum Ein-Schicht-Modell.** Die Wörter mit festem Wert $s$ an einer Stelle $i$ sind das Paarwort-Skelett von Gemini und Opus (Modell `pairs`). Zwei benachbarte Paarwörter derselben Schicht stimmen in $i$ überein, nach H also an genau einer weiteren Stelle. Das ist die bekannte Regel „genau einmal“. P2 ist der Restgrad 0 oder 2. Neu ist H zwischen **verschiedenen** Schichten: Dort ist die Zahl 0 oder 2, und jedes Wort des Bündels $\{A,B\}$ stimmt mit genau $(q-1)/2$ Wörtern des Bündels $\{A,B'\}$ zweimal überein.

Bei $q=5$ ist D leer (zwei Wörter zu disjunkten Paaren haben nur drei gemeinsame Stellen).

#### 4.2 Satz 3: das gehobene harmonische Modell

Sei $q$ eine ungerade Primzahlpotenz und $N=\mathbb F_q\cup\{\infty\}\cup\{i\}$. Für $\lambda\in\mathbb F_q^\times$ und $A,B,C\in\mathbb F_q$ setze

$$
x^\lambda_{AB}(C)=\lambda\Bigl(\frac{A-B}{(C-A)(C-B)}\Bigr)^{2},\qquad x^\lambda_{AB}(i)=\lambda,\qquad x^\lambda_{iA}(C)=\lambda\,(C-A)^{-4}.
$$

Kommt $\infty$ vor, streicht man die Faktoren mit $\infty$: $x^\lambda_{\infty B}(C)=\lambda(C-B)^{-2}$, $x^\lambda_{AB}(\infty)=\lambda(A-B)^2$, $x^\lambda_{i\infty}(C)=\lambda$, $x^\lambda_{iA}(\infty)=\lambda$. Das ist $HL(q)$.

Die Wörter $x^\lambda_{AB}$ mit festem $\lambda$ und $A,B\ne i$ sind Geminis harmonisches Paarwortmodell, mit $\lambda$-fachen Quadraten statt Klassen modulo $\pm1$.

**Satz 3.** Für $q\equiv3\pmod 4$ erfüllt $HL(q)$ die Regeln B, H und P2. Für $q\equiv1\pmod 4$ verletzt es H.

*Beweis.* B ist klar, weil $\lambda$ als Faktor auftritt. H und P2 betreffen je nur die Wörter mit einer gemeinsamen Nullstelle $A$, also die Struktur $\Sigma_A$. Es genügt zu zeigen, dass jedes $\Sigma_A$ nach Umbenennung der Symbole je Spalte die miquelsche Berührstruktur $\mathcal H(q)$ ist:

> Spalten $t\in\mathbb F_q\cup\{\infty\}$; Blöcke $\mu(t-b)^2$ für $b\in\mathbb F_q$ (ohne Wert in $t=b$, mit Wert $\mu$ in $t=\infty$) und die Konstanten $\mu$ (ohne Wert in $t=\infty$).

In $\mathcal H(q)$ gelten H und P2 durch direkte Rechnung. Zwei Blöcke $\lambda(t-b)^2$, $\mu(t-b')^2$ stimmen in $t$ überein, wenn $\rho(t)^2=\mu/\lambda$ mit $\rho(t)=(t-b)/(t-b')$. $\rho$ bildet die $q-1$ gemeinsamen Spalten bijektiv auf $\mathbb F_q^\times$ ab (mit $\rho(\infty)=1$). Das gibt 2 Lösungen, wenn $\mu/\lambda$ ein Quadrat ist, sonst keine. Mit einer Konstanten $\mu$ lautet die Gleichung $\lambda(t-b)^2=\mu$. P2 geht ebenso: Durch $(x,\sigma)$ und $(y,\tau)$ gehen die Blöcke mit $((x-b)/(y-b))^2=\sigma/\tau$.

*$A\in\mathbb F_q$.* Setze $t=1/(C-A)$ für $C\in\mathbb F_q\setminus\{A\}$, $t=0$ für $C=\infty$ und $t=\infty$ für die Spalte $i$. Benenne in Spalte $C\in\mathbb F_q$ um durch $s\mapsto(C-A)^{-4}/s$, in den Spalten $\infty$ und $i$ durch $s\mapsto1/s$. Mit $\mu=1/\lambda$ wird aus

- $x^\lambda_{AB}$, $B\in\mathbb F_q$: $\mu(A-B)^{-2}\bigl(\tfrac{C-B}{C-A}\bigr)^2=\mu\,(t-b)^2$ mit $b=1/(B-A)$, in Spalte $\infty$ der Wert $\mu b^2$, in Spalte $i$ der Wert $\mu$;
- $x^\lambda_{A\infty}$: $\mu t^2$, in Spalte $i$ der Wert $\mu$;
- $x^\lambda_{Ai}$: die Konstante $\mu$.

Das ist $\mathcal H(q)$. Die Koordinate $i$ nimmt den Platz von $A$ ein. Für $A=\infty$ genügt $s\mapsto1/s$ in allen Spalten, mit $t=C$. Dieser Teil gilt für jedes ungerade $q$.

*$A=i$.* Die Blöcke sind $\lambda(C-A)^{-4}$ und die Konstanten. Sei $q\equiv3\pmod 4$. Dann ist $-1$ kein Quadrat, jedes Quadrat $x$ hat genau eine Wurzel $\sqrt x$, die selbst ein Quadrat ist, und $x\mapsto\sqrt x$ ist multiplikativ auf den Quadraten. Setze $\vartheta(\varepsilon x)=\varepsilon/\sqrt x$ für $\varepsilon=\pm1$ und Quadrate $x$. $\vartheta$ ist eine Bijektion von $\mathbb F_q^\times$, und $\vartheta(\lambda w^{-4})=\vartheta(\lambda)\,w^2$. Umbenennen aller Spalten mit $\vartheta$ macht aus $\lambda(C-A)^{-4}$ den Block $\vartheta(\lambda)(C-A)^2$. Das ist $\mathcal H(q)$ mit $t=C$.

*$q\equiv1\pmod 4$.* $x^\lambda_{iA}$ und $x^\mu_{iA'}$ stimmen in $C$ überein, wenn $((C-A')/(C-A))^4=\mu/\lambda$. Der Bruch durchläuft $\mathbb F_q^\times$ bijektiv. Für $\mu=\lambda$ sind das vier gleiche Stellen. $\square$

**Rechnung.** [`mp_model.py`](../../scripts/fernziel/t4_struktur/mp_model.py) baut $HL(q)$ für Primzahlen und zählt Verstöße je Regel, ohne den Beweis zu benutzen.

| $q$ | $q\bmod4$ | Verstöße B / H / P2 / D | größte Übereinstimmung disjunkter Paare |
|---:|---:|---|---:|
| 3 | 3 | 0 / 0 / 0 / 0 | 1 |
| 5 | 1 | 0 / 60 / 60 / 0 | 3 |
| 7 | 3 | 0 / 0 / 0 / 252 | 5 |
| 11 | 3 | 0 / 0 / 0 / 13 200 | 5 |
| 13 | 1 | 0 / 3 276 / 3 276 / 39 312 | 5 |
| 17 | 1 | 0 / 9 792 / 9 792 / 225 216 | 5 |
| 19 | 3 | 0 / 0 / 0 / 492 480 | 5 |

Bei $q=7$ verletzen 252 von 13 608 Wortpaaren zu disjunkten Paaren die Regel D. Die fünf Stellen sind $i$ und bis zu vier Lösungen von $\rho(C)=\pm1$ für eine Möbiusfunktion $\rho$.

#### 4.3 $q=5$ und die Tripelwörter

**$q=5$ (Rechnung).** [`pilot_mp.py`](../../scripts/fernziel/t4_struktur/pilot_mp.py) kodiert $MP(q)$ direkt: eine Variable je Wort, Spalte und Wert, Übereinstimmungsbits mit voller Definition. Der Wortindex im Bündel ist der Wert an der kleinsten freien Koordinate. Mit `sym` werden zusätzlich die Symbole der Spalten $x\ge1$ über ein festes Bündel benannt. Beides ist wegen B ohne Verlust.

| Regeln | `sym` | Variablen / Klauseln | Ergebnis | Konflikte | Zertifikat |
|---|---|---:|---|---:|---|
| B, H | ja | 8 400 / 100 068 | UNSAT | 10 807 (Glucose 4), 12 026 (CaDiCaL 1.9.5) | DRUP, `drat-trim`: `s VERIFIED` |
| B, H, P2 | ja | 89 040 / 335 268 | UNSAT | 539 (Glucose 4), 955 (CaDiCaL 1.9.5) | DRUP, `drat-trim`: `s VERIFIED` |
| B, H | nein | 8 400 / 100 044 | UNSAT | 1 272 600 (Glucose 4) | DRUP (302 MB, nicht abgelegt), `drat-trim`: `s VERIFIED` |
| B, H, P2, D bei $q=3$ | ja | 840 / 4 348 | SAT, Zeuge geprüft | 0 | — |

Das Ein-Schicht-Paarmodell ist bei $q=5$ erfüllbar (harmonisches Modell, Opus Teil 4). Die Kopplung der vier Schichten durch H schließt $q=5$ also schon auf Paarebene aus, ohne Tripelwörter und ohne die Kongruenz modulo 3. Der Fall selbst ist bekannt.

**Tripelwörter (Handbeweis mit Rechnung).** Im harmonischen Modell ist jeder Restgraph zu einer benutzten Farbe ein 2-Faktor auf allen $q$ Punkten (Gemini), und nur $(q-1)/2$ der $q-1$ Farben je Spalte werden benutzt. Die Restgrößen sind also $q$ und $0$. Tripelwörter verlangen $e_X\equiv\binom q2\pmod 3$ für jede Farbe (Astra). Für $q\equiv1\pmod 3$ verletzt $e_X=q$ die Kongruenz, für $q\equiv2\pmod 3$ verletzen sie beide Werte. Für $3\mid q$ sind beide zulässig. Dasselbe gilt für jede Schicht von $HL(q)$.

#### 4.4 Einseitige Lösungen und $q=7$

**Annahme (S).** Jedes $\Sigma_A$ hat genau zwei Komponenten („Seiten“). Jede enthält aus jeder Spalte und aus jedem Bündel die Hälfte. Die Seiten stimmen über die Sichten hinweg überein: Ein Punkt $(C,s)$ liegt in allen $\Sigma_A$ auf derselben Seite. In der miquelschen Ebene gilt der erste Teil. $HL(q)$ erfüllt (S) ganz, mit dem quadratischen Charakter als Seite.

**Lemma (Handbeweis).** Unter B, H, P2 und (S) treffen sich zwei Wörter derselben Seite mit genau einer gemeinsamen Nullstelle an **genau zwei** Stellen. Umgekehrt geben zwei Kopien einer Lösung des einseitigen Modells $MP^+(q)$ auf disjunkten Symbolhälften eine Lösung von B, H, P2, (S).

$MP^+(q)$: $(q-1)/2$ Symbole je Spalte, $(q-1)/2$ Wörter je Bündel, Regel B und statt H die Regel $H^+$ (genau zwei gleiche Stellen).

*Beweis.* Sei $u$ ein Block von $\Sigma_A$. Jedes der $\binom q2$ Punktepaare von $u$ liegt nach P2 auf genau einem weiteren Block. Nach H trifft jeder dieser Blöcke $u$ in genau einem Paar. Also trifft $u$ genau $\binom q2$ Blöcke anderer Bündel, alle in seiner Komponente. Die Komponente enthält genau $q\cdot\frac{q-1}2=\binom q2$ Blöcke aus den $q$ anderen Bündeln. Also trifft $u$ jeden von ihnen, und zwar in zwei Punkten. Umkehrung: Die Inzidenzmatrix $M$ einer Seite von $\Sigma_A$ erfüllt $M^{\mathsf T}M=qI+2(J-I\otimes J)$ und vertauscht mit $J$ und mit $I\otimes J$ (jeder Block hat in jeder fremden Spalte genau einen Punkt, in der eigenen keinen). Also ist $MM^{\mathsf T}=M^{\mathsf T}M$ ($M$ ist invertierbar), und das ist P2. $\square$

**Rechnung** ([`pilot_plus.py`](../../scripts/fernziel/t4_struktur/pilot_plus.py); bei SAT wird die verdoppelte Lösung mit `mp_model.violations` geprüft).

| Modell | Variablen / Klauseln | Ergebnis | Konflikte (CaDiCaL / Glucose) | Zertifikat |
|---|---:|---|---:|---|
| $MP^+(5)$ | 2 100 / 14 334 | UNSAT | 233 / 243 | DRUP, `s VERIFIED` |
| $MP^+(7)$ | 15 876 / 187 620 | SAT, Zeuge geprüft; verdoppelt B/H/P2 = 0, D 252 Verstöße | 10 802 | — |
| $MP^+(7)$ mit D | 32 886 / 255 660 | **UNSAT** | 335 767 / 122 501 | DRUP (23 MB), `s VERIFIED` |
| $MP^+(7)$ mit Schranke 4 statt 3 in D | 32 886 / 242 052 | UNSAT | 318 245 | — |
| $MP(7)$: B, H, D | — | kein Befund, Zeitlimit 50 min | — | — |
| $MP(7)$: B, H, P2, D | — | kein Befund, Zeitlimit 50 min | — | — |

Bei $q=7$ gilt also: Eine Lösung von B, H, P2, D verletzt (S). Schärfer: Jede einseitige Lösung hat zwei Wörter zu disjunkten Paaren, die an allen fünf gemeinsamen Stellen übereinstimmen. Der von CaDiCaL gefundene Zeuge für $MP^+(7)$ hat genau so viele D-Verstöße wie $HL(7)$. Ob er zu $HL(7)$ äquivalent ist, habe ich nicht geprüft.

Grenze der Kontrolle: Für die D-Klauseln gibt es keine Positivkontrolle mit aktiver Schranke, weil D bei $q\le5$ leer ist und für $q\ge7$ keine Lösung bekannt ist. Die Klauseln sind „höchstens 3 von 5 Übereinstimmungsbits“ in direkter Form.

### 5. Antworten auf die drei Leitfragen

**Müssen die Schichten miquelsch sein?** In einem hypothetischen Code mit ungeradem $q\ge5$ ist keine Schicht miquelsch und kein Zweierschnitt desarguessch (§1). „Miquelsch erzwingen“ ist daher dasselbe wie der Ausschluss. Die Kopplung liefert positiv nur, was schon bekannt war: Jeder Zweierschnitt ist Ableitung zweier Schichten. Satz 3 zeigt, warum ein lokales Argument nicht weiterkommt: Die Berührstruktur eines Kreises kann in allen $q+2$ Schichten durch ein Codewort zugleich die miquelsche sein, ohne dass die Schichten zusammenpassen. In $HL(q)$ trägt $N\setminus\{A\}$ für jedes $A$ eine projektive Gerade, und $i$ springt jeweils auf den Platz von $A$. Ein Bezug zur $p$-Rang-Frage ergibt sich nicht. Für Primzahlen bleibt es bei der bedingten Aussage aus §1.

**Wie verträgt sich ein Bogen mit den Nachbarschichten?** Auf Paarebene genau durch H: Die Tangenten-Tableaus der $q-1$ Schichten (je Bogenpunkt $A$ die $q$ Paarwörter $x_{AB}$) sind paarweise „0/2-orthogonal“. Für $q\equiv3\pmod 4$ ist das erfüllbar (Satz 3), für $q=5$ nicht.

**Was erzwingt Stärke 4 über die Paarbedingungen hinaus?** Für $q\equiv3\pmod 4$ überlebt das harmonische Gegenbeispiel auch die Kopplung aller Schichten. Es bricht an zwei Stellen: an D ab $q=7$ und an der Tripelzählung für $3\nmid q$. Ein Beweis für diese Restklasse muss also disjunkte Paare oder Tripelwörter benutzen. Bei $q=7$ genügen unter (S) die disjunkten Paare. Für $q=27$ (allgemein $q=3^h$, $h$ ungerade) trifft die Tripelzählung nicht, es bleibt nur D.

### 6. Für die Kodierung

1. **Positivkontrolle.** $HL(q)$ für $q\equiv3\pmod 4$ ist für jede Kodierung, die Paarwörter mehrerer Schichten enthält, das, was das harmonische Modell für eine Schicht ist. `mp_model.HL(q)` liefert die Wörter, `mp_model.violations` zählt die Verstöße. Es erfüllt B, H, P2 und verletzt D.
2. **Neue exakte Klausel bei mehreren Schichten.** H: 0 oder 2 gleiche Stellen für Paarwörter mit einer gemeinsamen Nullstelle aus verschiedenen Schichten. Innerhalb einer Schicht ist sie schon kodiert.
3. **Einseitiges Modell als bedingtes Ziel.** $MP^+(q)$ mit D hat bei $q=11$ nur 21 450 Wortvariablen ($78\cdot5$ Wörter). Ein UNSAT hieße: Jeder $(13,11^4,10)_{11}$-Code verletzt (S) in jedem Codewort. Das ist kein Ausschluss. Ein Versuch mit je 15 Minuten ($MP^+(9)$ und $MP^+(11)$ mit D) endete ohne Ergebnis.
4. **Pol und Transitivität im Ein-Schicht-Gerüst bringen nichts Messbares.** [`pilot_pol.py`](../../scripts/fernziel/t4_struktur/pilot_pol.py) hängt an Opus’ `skel`-CNF (`--sym 4`) die Polvariablen aus Satz 2(c) mit der Genau-eins-Regel (`pol`) und die Transitivität der Berührrelation in Punkten außerhalb des Bogens (`trans`). Gleicher Solver (CaDiCaL 1.9.5 über python-sat), Konflikte bis UNSAT:

   | $q=7$ | Basis | `def` | `pol` | `pol,trans` |
   |---|---:|---:|---:|---:|
   | Fall 0 | 1 778 | 1 735 | 1 468 | 1 535 |
   | Fall 1 | 1 272 | 1 280 | 1 326 | 1 900 |

   `def` ist nur die volle Definition der Übereinstimmungsbits. Kontrolle: Bei $q=3$ bleibt das Modell mit `pol,trans` erfüllbar. Größere $q$ habe ich nicht gerechnet.
5. **Das volle $MP(q)$ ist kein besseres SAT-Ziel als das Ein-Schicht-Gerüst.** $MP(7)$ mit D lief zweimal 50 Minuten ohne Ergebnis, das Ein-Schicht-Gerüst fällt bei $q=7$ in unter einer Sekunde. Gebrochen ist nur die Symbolsymmetrie, nicht $S_{q+2}$.
6. **„UNKNOWN“ sagt hier nichts.** Die Solver finden bekannte Lösungen nicht: $MP^+(11)$ und das gruppenentwickelte Modell über $\mathbb Z_5$ (beide durch $HL(11)$ erfüllbar) blieben in 3 Mio. Konflikten ohne Ergebnis.

### 7. Rechnungen und Reproduktion

```sh
cd scripts/fernziel/t4_struktur
sha256sum -c SHA256SUMS
./run_all.sh            # check.py, nur Standardbibliothek, ca. 15 s
python3 -m pip install python-sat==1.9.dev27
./run_all.sh sat        # kurze Piloten, ca. 1 min
./run_all.sh cert       # baut drat-trim (2e3b2dc), prüft vier Beweise
NOSYM=1 ./run_all.sh cert   # dazu q = 5 ohne Symmetriebrechung (302 MB Beweis)
./run_all.sh lang       # die Läufe ohne Befund
```

- [`check.py`](../../scripts/fernziel/t4_struktur/check.py): Satz 1 und Satz 2 am Code $\{x\in\mathbb Z_3^5:\sum x=0\}$; Satz 2 und die Seiten an miquelschen Ebenen für $q=3,5,7,11,13$; Restgrößen des harmonischen Modells für $q=5,7,9,11,13$; $HL(q)$ für $q\le19$; gerades $q=4$. Alle Zeilen `OK`.
- Hardware: Intel Xeon 2,30 GHz, 4 Kerne, 16 GB, je Lauf ein Thread. Python 3.13.18, python-sat 1.9.dev27 (CaDiCaL 1.9.5, Glucose 4.1), GCC 13.3.0. Reihenfolgen sind deterministisch, keine Zufallsstarts. Konfliktzahlen hängen vom Solver-Build ab.
- CNF-Prüfsummen (SHA-256) stehen in [`output.txt`](../../scripts/fernziel/t4_struktur/output.txt), Zeilen `cnf_sha256`.
- **Läufe ohne Befund** (Zeitlimit oder Konfliktbudget erreicht): $MP(7)$ mit D, mit und ohne P2 (je 50 min); $MP(9)$ mit B, H (abgebrochen nach 20 min zugunsten von $MP^+$); $MP^+(9)$ und das gruppenentwickelte Modell über $\mathbb Z_4$ und $\mathbb Z_2^2$ (je 3 Mio. Konflikte). Dazu $MP^+(9)$ und $MP^+(11)$ mit D (je 15 min) und der binäre Quotient bei $q=13$ (8 Mio. Konflikte). Die Zeilen stehen am Ende von `output.txt`.
- Nicht gerechnet: irgendeine Aussage an einem Code der Länge $q+2$ mit $q\ge5$ (es gibt keinen bekannten). Satz 2 ist außerhalb von $q=3$ nur an miquelschen Ebenen geprüft.

### 8. Literatur

| Quelle | benutzt für | Lesestand |
|---|---|---|
| B. Qvist, *Some remarks concerning curves of the second degree in a finite plane*, Ann. Acad. Sci. Fenn. 134 (1952) | 0 oder 2 Tangenten | Gedächtnis, Standardsatz. Beweis in zwei Zeilen: Parität je Punkt, dann Abzählen auf einer Tangente |
| R. H. Bruck, *Finite nets II* (1963) | Einordnung von Satz 1 | Gedächtnis; Satz 1 ist oben ohne Bruck bewiesen |
| B. Segre 1955; S. Ball, JEMS 14 (2012) | Rahmen (§1), linearer Fall | über [R4](R4_MDS_MOONSHOT_FABLE.md) §3.10, nicht neu gelesen |
| Y. Chen, G. Kaerlein 1973; G. F. Steinke 1992; C. Bisi, G. Rinaldi, Pure Math. Appl. 11 (2000) | Rahmen (§1): keine Schicht miquelsch, $q=9$ | zweite Hand, wie in Nachtrag 165 und Nr. 317 |
| D. R. Hughes, *On biplanes and semibiplanes* (1978) | Begriff Semibiplan; die Seiten von $\mathcal H(q)$ haben die Parameter des Homologie-Semibiplans | Gedächtnis; Isomorphie nicht geprüft |
| Belevitch; Paley (Konferenzmatrizen) | Teil 2, Punkt 1 | Gedächtnis, Standardbegriffe |
| Gemini, [Gegenlese #625](GEMINI_GEGENLESE_625_2026-12-21.md) | harmonisches Modell, Restgraphen als 2-Faktoren | im Repo gelesen |

**Neuheit: nicht geprüft.** Satz 2(b) ist ein Zweizeiler aus Qvist und vermutlich Folklore in der Laguerre-Geometrie. $HL(q)$ und die Unterscheidung nach $q$ modulo 4 habe ich nirgends gesucht.

## Teil 2 · Drei weiterführende Punkte

### 1. $q\equiv1\pmod 4$: Konferenzmatrizen

$HL(q)$ scheitert für $q\equiv1\pmod 4$ an einer vierten Potenz, und $q=5$ fällt schon auf Paarebene. Das legt die Frage nahe, ob B und H für jedes $q\equiv1\pmod 4$ unerfüllbar sind. **Dafür habe ich außer $q=5$ keinen Beleg, und der binäre Kern des Hindernisses verschwindet bei $q=9$.**

**Binärer Quotient (Handbeweis).** Sei $h=(q-1)/2$ gerade. Eine Lösung von $MP^+(q)$ heiße über einer abelschen Gruppe $G$ der Ordnung $h$ entwickelt, wenn die Wörter jedes Bündels die Form $g+\varphi_e$ haben. $H^+$ sagt dann: $\varphi_e-\varphi_{e'}$ nimmt auf den $q-1$ gemeinsamen Stellen jedes Gruppenelement genau zweimal an. (Für $q\equiv3\pmod 4$ ist jede Seite von $HL(q)$ von dieser Form, mit $G$ = Quadrate.) Ein Homomorphismus $G\to\mathbb Z_2$ macht daraus Vektoren $v_e\in\mathbb F_2^{N\setminus e}$ mit: $v_e$ und $v_{e'}$ unterscheiden sich an genau $h$ der $q-1$ gemeinsamen Stellen.

- Komplementieren von $v_e$ erhält die Bedingung. Da $q$ ungerade ist, darf man jedes $v_e$ mit geradem Gewicht wählen.
- Weil $h$ gerade ist, folgt dann $v_{AB}(B')=v_{AB'}(B)$. Also ist $t(A,B,C)=v_{AB}(C)$ eine Funktion auf den 3-Mengen von $N$.
- Die Bedingung heißt jetzt: Für jedes $A$ ist $C_A=\bigl((-1)^{t(A,B,C)}\bigr)_{B,C\ne A}$, mit Nulldiagonale, eine **symmetrische Konferenzmatrix** der Ordnung $q+1$, und alle Zeilensummen sind $\equiv1\pmod 4$.

Symmetrische Konferenzmatrizen der Ordnung $q+1$ gibt es nur für $q\equiv1\pmod 4$; für Primzahlpotenzen liefert Paley sie. Die Restklasse hat also eine eigene Struktur.

**$q=5$ von Hand.** Die Paargrade $p(A,B)=\#\{C:t(A,B,C)=1\}$ sind gerade, und aus $C_A^2=5I$ folgt $\sum_B(5-2p(A,B))^2=30$. Jede Zeile von $(p(A,B))$ ist also $(0,2,2,2,2,2)$ oder $(4,4,4,2,2,2)$. Die Nullen paaren die Zeilen der ersten Art, ihre Zahl ist gerade. Die Vieren bilden auf den Zeilen der zweiten Art einen 3-regulären Graphen, ihre Zahl ist auch gerade. Zusammen sind es 7 Zeilen. Widerspruch. Bei $q=5$ ist jede Lösung von $MP^+$ binär, das ist also ein Handbeweis für $MP^+(5)$.

**$q=9$ (Rechnung).** Der binäre Quotient ist lösbar ([`pilot_bin.py`](../../scripts/fernziel/t4_struktur/pilot_bin.py), Zeuge mit 86 Tripeln geprüft). Über $\mathbb Z_4$ und $\mathbb Z_2^2$ gibt es keine Lösung, die unter der Drehung der 11 Koordinaten fest bleibt ([`pilot_grp.py`](../../scripts/fernziel/t4_struktur/pilot_grp.py) `--cyc`, UNSAT nach 55 140 bzw. 51 594 Konflikten, ohne Zertifikat). Ohne diese Symmetrie: kein Befund. Bei $q=13$ blieb der binäre Quotient nach 8 Mio. Konflikten ohne Befund.

**Entscheidung.** Ohne neue Idee lohnt der Strang nicht. Eine Idee wäre: Unter der Annahme, dass jedes $\Sigma_A$ die miquelsche Struktur ist, wird der Übergang zwischen zwei Sichten $A$, $B$ in jeder Spalte durch eine einzige Permutation $\Lambda_{AB}$ von $\mathbb F_q^\times$ bestimmt, und für je drei Sichten gilt in jeder gemeinsamen Spalte $C$

$$\Lambda_{AD}(s)=a(C)\,\Lambda_{BD}\bigl(b(C)\,\Lambda_{AB}(c(C)\,s)\bigr)$$

mit Quadraten $a,b,c$ von Möbiusfunktionen in $C$. Das ist eine Funktionalgleichung, keine Suche. Sie setzt aber miquelsche Berührstrukturen voraus, und das ist für nicht miquelsche Schichten unbewiesen.

### 2. $q\equiv3\pmod 4$: Seiten und disjunkte Paare

Die Aussage „(S) gilt in jedem Code“ ist eine klar benannte geometrische Frage: **Zerfällt die Berührstruktur eines Kreises in jeder Laguerre-Ebene ungerader Ordnung in zwei Seiten, und stimmen die Seiten der $q+2$ Schichten durch ein Codewort überein?** Unter (S) ist $q=7$ auf Paarebene ausgeschlossen (§4.4), und $q=11$ wird ein SAT-Problem mit 390 Wörtern statt 286 Wörtern mit Tripeln. Zwei Warnungen:

- Für den ersten Teil von (S) kenne ich kein Argument außerhalb der miquelschen Ebene. Ein Semibiplan mit Blockgröße $q$ hat mindestens $\binom q2+1$ Punkte. $\Sigma_A$ hat also höchstens zwei Komponenten, aber eine einzige ist nicht ausgeschlossen.
- Der zweite Teil (Übereinstimmung der Seiten) ist eine echte Zusatzannahme. Leicht zu sehen ist nur: Die Seiten zweier Sichten $A$, $B$ stimmen in allen Spalten außerhalb von $\{A,B\}$ überein oder in keiner, denn beide Zerlegungen kommen von den Wörtern des Bündels $\{A,B\}$.

Ohne (S) ist offen, ob B, H, P2, D bei $q=7$ erfüllbar sind. Ein Zeuge wäre ein Paarwort-Gerüst ohne Seitenstruktur und würde zeigen, dass auch D nicht reicht.

### 3. Charakteristik 3

Für $q=3$ existiert der Code. Für $q=3^h$ mit ungeradem $h$ besteht $HL(q)$ die Paarregeln, und die Kongruenz modulo 3 greift nicht. $q=27$ ist damit der kleinste Fall, in dem von den bekannten lokalen Bedingungen nur D übrig bleibt. Wer einen Beweis für alle ungeraden $q$ sucht, sollte ihn zuerst an $q=27$ messen: Ein Argument, das dort nichts verbietet, kann nicht allgemein sein (Einschätzung).

## Credit

Reduktion auf Laguerre-Bögen, Restgraphen, Kongruenz modulo 3: Astra (Nachträge 165, 167). Skelett und harmonisches Modell: Gemini. SAT-Kodierung `skel`, auf der `pilot_pol.py` aufsetzt: Opus (Nachtrag 179). Sätze 1 bis 3, $MP(q)$, $HL(q)$, (S), binärer Quotient und alle Rechnungen hier: Fable.
