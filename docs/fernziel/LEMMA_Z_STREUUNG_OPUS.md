# Lemma Z, Rand 4: Streuung der Defektvektoren (R2) (Opus)

**Ergebnis zuerst.** (R2) ist nicht geschlossen, und es gibt keinen festen Abstand. Der Kandidat aus Nachtrag 430, ein Kugelgesetz im Abstand 4 für die Fremdwörter regulärer Würfel, ist **keine Reduktion**. Er ist bis auf $O(qB)$ **äquivalent** zum $Z$-Teil von (DS) (Satz ÄQ). Bewiesen sind vier Schritte.
- Paare von $Z$-Pfaden mit gemeinsamer Achse kosten nach Nr. 457 (3) nur $O(qB)$ (Satz AS).
- Der Rest ist genau die Zahl markierter Würfelpaare mit disjunkten Achsentripeln. Für echte Doppellöcher sind das Fremdwortpaare im exakten Abstand 4 (Lemma MP), und sie liegen in leichten Gitterflächen (Lemma GF).
- Die Defektmengen jedes regulären Würfels sind genau die Lochkoordinaten seiner $o(q)$ Fremdwörter (Lemma FW).
- Der $Z$-Zweig schließt sich ohne jede Alphabetannahme, sobald ein positiver Anteil der Geraden beschränkte Defektmengen hat (Satz BD).

Offen bleibt daher nur der Fall, dass fast alle Defektmengen unbeschränkt wachsen. Dort fehlt gegenüber der trivialen Schranke genau der Faktor der mittleren Defektgröße. Kein vorhandener Eingang sieht die markierten Paare. Sie liegen in keinem gemeinsamen Teilwürfel einer Dimension $\le3$, die einzige exakte Abstand-4-Identität zählt alle Abstand-4-Paare, und das Defektereignis ist nicht portstabil (Befund BL). Die Resthürde ist (K4) in §7. (R1) habe ich nach dem Auftrag nicht angegriffen.

| Ergebnis | Belegart | Geltung |
|---|---|---|
| **AS** Achsenschnittpaare: $\sum_y 2P^\cap_M(y)=O(qB)$ | H (aus Nr. 457 (3), Ü) | Rand 4, jede positive Auswahl $M$ |
| **MP** Markierte Paare: disjunkte $Z_e$-Paare $\leftrightarrow$ Fremdwortpaare im Abstand genau 4, injektiv | H (aus ZG, Ü) | Rand 4 |
| **ÄQ** $\sum_{Y}Z^2=N(Y)+O(qB)$; der Abstand-4-Kandidat ist äquivalent zum $Z$-Teil von (DS) | H | jede Punktmenge $Y$ |
| **FW** Fremdwörter erklären die Defekte: $\Delta_k(U)\setminus\{t_k\}$ ist genau die Menge der Lochkoordinaten von Fremdwörtern in Achse $k$, $f_U\le5\eta_qq$, die Zeugen sind genau die Wörter von $P_{y_i}$ | H; N ($q=16,64$: 48/48, 96/96) | jeder reguläre Würfel |
| **LP** Lochprofil: Ein Nichtloch gibt ein leichtes Abstand-2-Paar (nur erstes Moment). In GK haben alle Zeugen drei Lochachsen. | H; N (51 und 447 Zeugen) | Rand 4; GK |
| **GF** Gitterform: $N(Y)=2\sum_F\lvert R_F\cap Y\rvert$ über leichte Gitterflächen, trivial $N\le(n-1)\sum_yZ_M(y)$ | H | Rand 4 |
| **BD** Beschränkte Defekte: $\lvert\Delta_L\rvert\le K$ auf $cB$ Geraden ⇒ $\Phi(M')\le O(qB)+2\sum J^2$ | H | Rand 4, $K$ fest |
| **BL** Blindheit der Eingänge für markierte Paare | H (Struktur), Heuristik für die Größenordnung | Rand 4 |
| **AS in GK** alle $Z$-Paare teilen eine Achse, $C_y$-Schranke an allen Punkten | N | GK, $q=16,64$ |
| **(K4)** Resthürde: markierte Würfelpaare auf $\{U>CT\}$ tragen $O(qB)$, im Regime $\lvert\Delta_L\rvert\to\infty$ | V | offen |

**Basis:** `main @ 5b26f4e` (Merge von #941). Nr. 455, 457, 460, 465 und 466 sind B. Aus Nachtrag 430 (C) übernehme ich PB, ZG, ST und TA wörtlich (Ü). H ist Handbeweis zur Gegenlese, N eigene Nachrechnung (kein Suchlauf), V offen. Nicht verwendet werden M3, eine Lockerung von Nr. 460 §5.3 und unabhängige Polarisation (Nachtrag 427).

---

## 0. Rahmen [Ü]

Bezeichnungen wie in [Nachtrag 430 §0](LEMMA_Z_DOPPELLOCH_WAECHTER_OPUS.md): $n=q+2$, $B=q^q$, $Q=B/q^2$, $V=q^2B$. $S$ ist geradeneinfach und blockierend mit $|S|=B+(4+o(1))Q$. $M\subseteq\mathcal L$ ist positiv, $U(L)$ ist der reguläre Würfel einer Geraden $L\in M$ in Richtung $i$ mit Achsentripel $T_L=\{i,a,b\}$, und es gilt $L=E_{ia}\cap E_{ib}$. $E_{ab}$ ist die dritte schwere Fläche, bei $i$-Wert $t_i$. Analog liegt $E_{ia}$ bei $b=t_b$ und $E_{ib}$ bei $a=t_a$. Die **Ecke** von $U$ ist $(t_i,t_a,t_b)$. $\Delta_L=\Delta_i(U)$ ist die Defektmenge.

Eine **$Z$-Inzidenz** $(y,i)$ ist ein Punkt $y\in L=L_i(y)\in M$ mit $N_{G(y)}(i)\cap O(y)=\varnothing$. Nach PB (3) ist das genau $y_i\in\Delta_L$. $\mathcal Z(y)$ ist die Menge der $Z$-Inzidenzen an $y$, und $Z(y)=Z_M(y)=|\mathcal Z(y)|$. Also gilt

$$\sum_yZ_M(y)=\sum_{L\in M}|\Delta_L|.\tag{0.1}$$

Regulär heißt wie in Nr. 455 §2: $|k_U/q-1/2|\le\eta_q$, und in jeder Orientierung gilt $k_U-(m_F-1)\le\eta_qq$ für eine Fläche, mit $\eta_q\to0$.

## 1. Achsenschnittpaare [H, aus Nr. 457 (3)]

Zerlege die ungeordneten Paare verschiedener Inzidenzen aus $\mathcal Z(y)$ nach ihren Tripeln: $P^\cap(y)$ zählt die Paare mit $T\cap T'\ne\varnothing$, $P^{\rm d}(y)$ die mit disjunkten Tripeln. Dann gilt

$$Z(y)^2=Z(y)+2P^\cap(y)+2P^{\rm d}(y).\tag{1.1}$$

**Satz AS.** $\sum_y2P^\cap(y)=O(qB)$ für jede positive Auswahl $M$.

*Beweis.* Jede $Z$-Inzidenz ist ein Weg im Sinn von Nr. 457 §2: eine Gerade aus $M$ durch $y$, ihre Richtung als Mitte, ihre beiden Nachbarn als Enden. Also gilt $P^\cap(y)\le C_y$, und nach Nr. 457 (3) ist
$$C_y\le9W(y)+\sum_{i:\,a_{L_i(y)}\ge3}a_{L_i(y)}^2 .$$
Summiert ergibt das $9q|M|+q\sum_{a_L\ge3}a_L^2=O(qB)+o(qB)$, nach Nr. 457 (1). Die Grade $a_L$ sind die behaltenen Grade aus Nr. 457 §1. Die Streichungen von Nr. 465 (Astra 416 §1) setzen darauf auf (Ü). $\square$

**Bemerkung.** Nach Nr. 457 §2 sind die Wege an einem gleichverteilt gezogenen Häufungspaar mit Wahrscheinlichkeit $1-o(1)$ paarweise achsdisjunkt ($C_y=o(W^2)$). AS entfernt also nur einen Rand. Die Masse der Häufung liegt in $P^{\rm d}$.

## 2. Markierte Paare und Äquivalenz [H]

**Lemma MP.** Seien $(y,i),(y,j)\in\mathcal Z(y)$ mit disjunkten Tripeln $\{i,a,b\}$ und $\{j,c,d\}$. Beide seien echte Doppellöcher mit den nach ZG fest gewählten Zeugen $z,z'$.
1. $z$ und $z'$ unterscheiden sich **genau** in $A=\{a,b,c,d\}$. Es gilt $|A|=4$, $z_i=z'_i=y_i\in\Delta_i(U)$ und $z_j=z'_j=y_j\in\Delta_j(U')$.
2. $y$ ist der Mischpunkt: $y=z'$ auf $\{a,b\}$ und $y=z$ außerhalb von $\{a,b\}$. Die Abbildung $\{(y,i),(y,j)\}\mapsto\{(z,i,\{a,b\}),(z',j,\{c,d\})\}$ ist injektiv.
3. (Parallellage) $z\notin U'$. $z$ liegt in dem zu $U'$ parallelen $\{j,c,d\}$-Würfel durch $z$, und zwar an der Stelle $y_{\{j,c,d\}}$, also dort, wo in $U'$ der $Z$-Punkt $y$ liegt.

*Beweis.* (1) $z=y$ außerhalb von $\{a,b\}$, $z\ne y$ auf $a$ und $b$ (ZG (1)). Dasselbe gilt für $z'$ mit $\{c,d\}$. Auf $a$ ist also $z_a\ne y_a=z'_a$, und analog auf $b$, $c$, $d$. Außerhalb von $A$ stimmen beide mit $y$ überein. (2) folgt aus (1) und ZG (3). (3) $z$ stimmt auf $\{j,c,d\}$ mit $y$ überein und weicht auf $\{a,b\}\not\subseteq\{j,c,d\}$ von $U'$ ab. $\square$

**Definition.** Ein **markiertes Würfelpaar** an $y$ ist ein geordnetes Paar $(L,L')$ von Geraden aus $M$ durch $y$ mit disjunkten Tripeln, beide $Z$ an $y$. Sei
$$N(Y)=\sum_{y\in Y}2P^{\rm d}(y)$$
die Zahl der markierten Paare an Punkten aus $Y$. $N_{ee}(Y)$ zählt die Paare, in denen beide Inzidenzen echt sind. Nach MP ist das genau die Zahl der **markierten Fremdwortpaare**, also des Objekts aus dem Hinweis in Nachtrag 430 §6. $N-N_{ee}$ zählt Paare mit mindestens einer Ecke. Dort gibt es keinen Zeugen, und das Würfelpaar selbst ist das Objekt.

**Satz ÄQ.** Für jede Punktmenge $Y$ gilt
$$\sum_{y\in Y}Z(y)^2=N(Y)+O(qB),\qquad N_{ee}(Y)\le N(Y)\le\sum_{y\in Y}Z(y)^2 .$$
Insbesondere ist die Aussage „markierte Paare an Punkten mit $U>CT$ tragen $O(qB)$“ für $Y=Y^{\rm st}$ **gleichwertig** mit dem $Z$-Teil von (DS).

*Beweis.* (1.1), Satz AS und $\sum Z=o(qB)$. $\square$

**Lesart.** Ein Kugelgesetz im Abstand 4 auf Fremdwörtern ist also keine schwächere Zwischenstufe. Es ist die Resthürde selbst, in Wortsprache. Die Einschränkung auf Fremdwörter regulärer Würfel ist dabei der gesamte Inhalt. Ohne sie wäre die Aussage falsch (siehe BL (ii)).

## 3. Fremdwörter erklären die Defekte [H, N]

Für einen regulären Würfel $U$ sei $\Phi_U$ die Menge seiner **Fremdwörter**: Wörter in $U$, die in keiner der drei schweren Flächen liegen. Sei $f_U=|\Phi_U|$. Für $k\in T_U$ und $\alpha\in[q]$ sei $P^{(k)}_\alpha$ die Fläche von $U$ mit $k$-Wert $\alpha$, deren freie Achsen die beiden anderen Achsen von $U$ sind. Eine Achse $k$ heißt **Lochachse** von $x\in\Phi_U$, wenn $x_k$ in keiner $k$-Projektion der beiden schweren Flächen von $U$ liegt, die $k$ benutzen.

**Lemma FW.**
1. $f_U\le5\eta_q q$.
2. Für jedes $k\in T_U$ gilt
$$\Delta_k(U)\setminus\{t_k\}=\{x_k:\ x\in\Phi_U,\ k\text{ Lochachse von }x\}\setminus\{t_k\}.$$
Insbesondere gilt $\sum_{k\in T_U}|\Delta_k(U)|\le3f_U+3\le15\eta_qq+3$.
3. Ist $(y,i)$ ein echtes Doppelloch in $U$, so ist die Zeugenmenge aus ZG genau $S\cap P^{(i)}_{y_i}$. Die $ab$-Fläche durch $y$ ist $P^{(i)}_{y_i}$. Jedes ihrer Wörter ist ein Fremdwort im Abstand genau 2 von $y$ und hat $i$ als Lochachse.

*Beweis.* (1) Die drei schweren Flächen haben je $m_F\ge k_U+1-\eta_qq$ Wörter und schneiden sich paarweise in Geraden, also in höchstens einem Wort. Ihre Vereinigung hat daher mindestens $3k_U-3\eta_qq$ Wörter. Es folgt $f_U\le q+k_U-3k_U+3\eta_qq\le5\eta_qq$, denn $k_U\ge(1/2-\eta_q)q$.
(2) „$\subseteq$“: Sei $\alpha\in\Delta_k(U)$ mit $\alpha\ne t_k$. $P^{(k)}_\alpha$ ist blockiert, enthält also ein Wort $x$. $x$ liegt nicht in der schweren Fläche ohne $k$, denn diese liegt bei $k=t_k\ne\alpha$. $x$ liegt auch in keiner der beiden anderen, denn sonst wäre $\alpha=x_k$ in deren $k$-Projektion. Also ist $x\in\Phi_U$, $k$ ist Lochachse von $x$, und $x_k=\alpha$. „$\supseteq$“ ist die Definition der Lochachse. Jedes Fremdwort liegt in genau einer Fläche $P^{(k)}_\alpha$ je Achse. Daraus folgt die Summenschranke.
(3) Sei $x\in S\cap P^{(i)}_{y_i}$. Nach (2) ist $x\in\Phi_U$. Wäre $x_a=y_a$, so läge $x$ auf der $b$-Geraden durch $y$. Die ist nach PB leer. Also gilt $x_a\ne y_a$ und ebenso $x_b\ne y_b$. Umgekehrt liegt jeder Zeuge aus ZG in der $ab$-Fläche durch $y$. $\square$

FW gibt die gleichmäßige Schranke $|\Delta|=o(q)$ aus Nr. 455 §2 mit expliziter Konstante zurück. Die Zeugenwahl in ZG ist genau die Wahl eines Worts aus $P^{(i)}_{y_i}$.

**Lemma LP (Lochprofil).** Sei $x\in\Phi_U$ und $k\in T_U$ keine Lochachse von $x$. Dann gibt es ein Wort $w$ in einer schweren Fläche von $U$ mit $d(x,w)=2$. Die beiden Wörter unterscheiden sich genau in $T_U\setminus\{k\}$, und die Fläche durch $x$ mit diesen freien Achsen ist leicht. Die Zahl solcher Paare (Wort, Würfel, Achse) ist höchstens
$$\sum_{(x,w)\ \text{leicht},\ d=2}\big(a_{L_u(w)}+a_{L_v(w)}\big),$$
summiert über geordnete leichte Abstand-2-Paare mit Differenzachsen $u,v$. Also ist sie $o(qB)$ bis auf die hohen Grade.

*Beweis.* $w$ liegt in der schweren Fläche, die $k$ benutzt und $x_k$ in der $k$-Projektion hat, mit $w_k=x_k$. Beide liegen in $U$ und unterscheiden sich höchstens in den zwei übrigen Achsen. Sie unterscheiden sich in beiden, denn $S$ ist geradeneinfach und $x\notin$ dieser Fläche. Die Fläche durch $x$ ist $P^{(k)}_{x_k}$ mit $x_k\ne t_k$, denn $x$ liegt nicht in der schweren Fläche ohne $k$. Also ist sie nicht schwer. Zur Vielfachheit: $(x,w)$ bestimmt $\{u,v\}$. $k$ ist eine Achse, für die die Fläche durch $w$ mit freien Achsen $\{k,u\}$ oder $\{k,v\}$ schwer ist. Dafür gibt es höchstens $a_{L_u(w)}+a_{L_v(w)}$ Möglichkeiten. Nach (0) und (4) aus Nr. 455 gilt $\sum_{F\ \text{leicht}}m_Fe_F=\sum_Fm_Fe_F-\sum_{F\in\mathcal F}m_Fe_F=(1+o(1))qB-(1+o(1))qB=o(qB)$. $\square$

Das ist Dots Nichtloch-Helfer (Nachtrag 421 §2) in Würfelform. Er liefert nur ein **erstes** Moment. Zeugen mit drei Lochachsen sieht er gar nicht. **Nachrechnung (N):** In GK haben alle 51 ($q=16$) bzw. 447 ($q=64$) Zeugen echter Doppellöcher drei Lochachsen. FW (2) gilt dort als Gleichheit an allen 48 bzw. 96 Würfelachsen, mit $\max f_U=3$ bzw. $7=r-1$.

## 4. Gitterform und beschränkte Defekte [H]

**Lemma GF.** Seien $(y,i),(y,j)$ ein disjunktes Paar aus $\mathcal Z(y)$. Die $ij$-Fläche $F$ durch $y$ ist leicht. $y$ ist ein Kreuzungspunkt der Geraden $L_i(y)$ und $L_j(y)$ aus $M$ in $F$, und $y$ bestimmt das Paar. Sei $R_F$ die Menge der Punkte von $F$, an denen beide Geraden von $F$ durch den Punkt in $M$ liegen, beide $Z$ sind und disjunkte Tripel haben. Dann gilt
$$N(Y)=2\sum_F|R_F\cap Y|,\qquad N(Y)\le2(n-1)\sum_{L\in M}|\Delta_L|=2(n-1)\sum_yZ_M(y).\tag{4.1}$$

*Beweis.* Wäre $F$ schwer, so wäre $\{i,j\}$ eine Kante von $G(y)$, also $j\in N(i)=\{a,b\}$. Das widerspricht der Disjunktheit. Die Zuordnung ist klar. Für die Schranke: Jede $i$-Gerade $L\in M$ liegt in $n-1$ Flächen und hat in jeder höchstens $|\Delta_L|$ $Z$-Punkte. Jeder Punkt aus $R_F$ ist ein $Z$-Punkt seiner Geraden in der kleineren Richtung von $F$. Am Schluss steht (0.1). $\square$

In einer Gitterfläche mit $i$-Geraden $L_\beta$ und $j$-Geraden $L'_\alpha$ ist $R_F$ die Relation $\{(\alpha,\beta):\ \alpha\in\Delta_{L_\beta},\ \beta\in\Delta_{L'_\alpha}\}$. Das ist die **gegenseitige Defektinzidenz** zweier Geradenscharen. Die Kreuzungen insgesamt haben die Masse $P(M)=\sum_Fu_Fv_F=\omega(qB)$ (Nr. 457). Die Resthürde verlangt Masse $O(qB)$ für $R_F$.

**Satz BD (beschränkte Defekte).** Es gebe $K<\infty$ und $c>0$, so dass mindestens $cB$ Geraden $L\in\mathcal L$ die Schranke $|\Delta_L|\le K$ erfüllen. Sei $M'$ die Menge dieser Geraden. Dann gilt
$$\Phi(M')\le O(qB)+2\sum_{y\in\mathrm{Acc}(\mathcal L)}J_{\mathcal L}(y)^2 .$$
Gilt also zusätzlich $\sum_{\mathrm{Acc}}J^2=O(qB)$, so folgt mit (P) die Schranke $d\ge(4+c')Q$. Das braucht **keine** Alphabetannahme, und die Defektvektoren dürfen beliebig gestreut sein.

*Beweis.* Nach (1.1), AS und (4.1) gilt $\sum_yZ_{M'}(y)^2\le\sum Z_{M'}+O(qB)+2(n-1)K|M'|=O(qB)$. Punktweise gilt $U_{M'}\le U_{\mathcal L}$ und $J_{M'}\le J_{\mathcal L}$, und $T$ hängt nicht von der Auswahl ab (wie in ST). Also ist $\mathrm{Acc}(M')\subseteq\mathrm{Acc}(\mathcal L)$ und $\Phi(M')\le2\sum Z_{M'}^2+2\sum_{\mathrm{Acc}(\mathcal L)}J_{\mathcal L}^2$. $\square$

BD ist der Fall $\kappa\approx n/2$ von Bedingung (R) in TA-Φ, zusammen mit der datenabhängigen Auswahl. Mit FW (2) gilt: Die Streuungslücke (R2) liegt nur dort, wo **für fast alle Geraden** $|\Delta_L|\to\infty$ gilt, also wo fast alle regulären Würfel unbeschränkt viele Fremdwörter mit Lochkoordinaten tragen. Dort ist (4.1) genau um den Faktor $\bar\rho=\sum_L|\Delta_L|/|M|\to\infty$ zu schwach. Gebraucht wird im Mittel $O(1)$ gegenseitige Defektkreuzung je Paar (Gerade, Gitterfläche) statt bis zu $|\Delta_L|$. In GK ist $|\Delta|\approx r=\sqrt q$, also liegt GK in diesem Regime, nur in fester Dimension.

## 5. Was die Eingänge sehen (Befund BL) [H, eine Heuristik markiert]

Ich prüfe, welche B-Eingänge eine obere Schranke für $N$ oder $N_{ee}$ geben könnten.

(i) **Geradeneinfachheit, Blockierung, Komplementarität, Regularität, $k_U$, $f_U$ und die Identitäten (0) und (2) aus Nr. 455.** Das sind Summen über Teilwürfel der Dimension $\le3$ von Funktionen von $S\cap K$. Ein markiertes Fremdwortpaar unterscheidet sich in vier Koordinaten. Es liegt also in keinem gemeinsamen Teilwürfel der Dimension $\le3$. Der kleinste gemeinsame ist der Vierwürfel $W_A(y)$. Solche Eingänge zerfallen über die beiden Wörter und geben keine quadratische Information über das Paar. Sie liefern die ersten Momente FW und LP, mehr nicht.

(ii) **Kugelgesetz.** Die Identität $\sum_y\binom{h(y)}2=\sum_Fm_Fe_F$ übersetzt Paare im Radius 1 in Flächenbesetzungen, also in Dimension 2. Die rechte Seite ist über die schweren Flächen am Rand 4 festgelegt. Das exakte Gegenstück im Abstand 2 lautet
$$\sum_y\#\{(z,z')\in(S\cap S_2(y))^2:\ \text{Differenzpaare disjunkt}\}=12A_4 ,$$
mit $A_4$ der Zahl der Wortpaare im Abstand 4. Jedes geordnete Paar hat sechs Teilungen seiner Differenzmenge, und jede Teilung bestimmt $y$. Die rechte Seite zählt **alle** Abstand-4-Paare. Bei annähernder Gleichverteilung auf Vierwürfeln hat jedes Wort $\Theta(q^6)$ Partner im Abstand 4 (Heuristik, nicht bewiesen), die markierten Paare sind also ein Anteil der Ordnung $q^{-5}$. Am Rand 4 legt die Zählung nur $\sum_Wk_W=\binom n4d$ fest, also im Mittel $k_W=4$ je Vierwürfel, und kein zweites Moment der Vierwürfel. Damit ist auch klar, dass der Kandidat **ohne** die Einschränkung auf Fremdwörter falsch wäre.

(iii) **Nr. 457 (3) und $C_y$** sehen nur Paare mit gemeinsamer Achse. Das ist AS. Disjunkte Paare sind unsichtbar.

(iv) **Wächterungleichung (U), UC, U′.** FW macht das Defektereignis explizit. „$y_k\in\Delta_k(U_k(y))$“ heißt: Die leichte Fläche durch $y$ mit den freien Achsen $N_{G(y)}(k)$ enthält ein Fremdwort. Dieses Ereignis hängt von den festen Koordinaten dieser Fläche ab, also von $n-2$ Koordinaten, und ist nicht portstabil (Nachtrag 430 §6, (R2)).

(v) **Transport über R-Schritte** (Astra (1), $D^*$). Der Schritt $E_{ia}\to E'_{ik}$ erhält die $i$-Projektion nur bis auf eine Menge der Größe $o(q)$, nach Komplementarität in beiden Würfeln. Das Defektereignis lebt genau auf dieser Skala. FW zeigt: $\Delta_i(U)$ und $\Delta_i(U^k)$ werden von **verschiedenen** Fremdwortmengen erklärt, und nichts koppelt sie. Die Abbildung von Kreuzen auf Portpaare ($D^*\le qP$) hat außerdem die falsche Richtung.

**Folgerung.** Jeder vorhandene Eingang gehört zu einer von drei Arten. Er hat Ordnung $\le3$ bzw. ist ein erstes Moment in der Fremdwortstruktur, oder er sieht nur Achsenschnitte, oder er sieht nur portstabile Ereignisse. $N$ ist ein quadratisches Maß über Paaren regulärer Würfel mit disjunkten Tripeln und gemeinsamem Punkt. Das ist ein Objekt der Dimension 6 ($T\cup T'$), in Wortform der Dimension 4. Dafür gibt es keine Identität und keine Ungleichung.

## 6. Prüfung gegen GK/GP, TW, R und die Schichtmodelle [H, N]

| Schritt | GK, GP (Nr. 466) | TW, R (Nr. 466) | Schichtmodelle (Astra 416/425) |
|---|---|---|---|
| **AS** | In Dimension 4 schneiden sich je zwei Tripel. Alle $Z$-Paare sind Achsenschnittpaare (N: 45/45 bei $q=16$, 165/165 bei $q=64$). Die $C_y$-Schranke gilt dort lokal an allen Punkten mit $Z\ge2$ (N: 12/12, 40/40), alle Grade sind $\le2$. AS schließt GK nicht aus, denn dort ist $Z\le4$. | AS benutzt $\sum a_L^2=o(B)$ aus dem Kugelgesetz, also eine gemeinsame blockierende Wortmenge. TW und R haben keine. | An Gitterecken sind die gekoppelten Wege paarweise achsdisjunkt (Astra 416, Ergebnis). AS trägt dort nichts, die ganze Masse liegt in $N$. |
| **MP, ÄQ, GF** | Es gibt keine disjunkten Tripel, also $N=0$. ÄQ wird trivial, **wegen der festen Dimension**. | Zeugen brauchen die Blockierung der $ab$-Fläche (ZG). Sie fehlt, also ist MP nicht definiert: **fehlende Blockierung**. | Die Blocker leichter Flächen sind lokale Markierungen ohne gemeinsame Wortmenge. Wortpaare sind nicht definiert. Die Würfelpaarzahl $N$ ist groß, wird aber über $T\asymp U$ bezahlt und fällt für großes $C$ aus $\{U>CT\}$: **wegen $T$**. |
| **FW, LP** | N: Gleichheit in FW (2) an allen Achsen, alle Zeugen mit drei Lochachsen. Das leichte Abstand-2-Gesetz ist dort blind. | FW braucht die Blockierung von $P^{(k)}_\alpha$. Sie fehlt. | FW gilt nur schichtweise. Die Defektwerte sind Zusatzwerte (Regime (R1), nicht (R2)). |
| **BD** | $|\Delta|\approx\sqrt q$ wächst, BD greift nicht. Das ist das offene Regime, aber in fester Dimension. | nicht anwendbar | $\rho\approx s^7$ wächst, BD greift nicht. Bezahlt wird über $T$. |
| **BL** | – | – | Die Relaxierung erfüllt alle Eingänge der Ordnung $\le3$ schichtweise, aber weder eine gemeinsame Wortmenge noch das Kugelgesetz. Ein Beweis von (K4) muss also entweder die gemeinsame Wortmenge in Dimension $\ge4$ benutzen oder $T$. |

Jeder bewiesene Schritt kann also an GK nur wegen der Dimension, an den Schichtmodellen nur wegen $T$ und an TW/R nur wegen der fehlenden Blockierung scheitern. Er schließt aber auch keines dieser Modelle aus. Für (R2) selbst, also für gestreute Defektvektoren mit $|\Delta_L|\to\infty$ über viele Achsen, kenne ich weiterhin kein Modell.

## 7. Resthürde [V]

**Aussage (K4) – Würfelpaar-Kopplung.** Für eine positive Auswahl $M$, deren Geraden fast alle $|\Delta_L|\to\infty$ haben und die nach ST und TA-Z bereinigt ist, gilt
$$N(Y^{\rm st})=2\sum_{F\ \text{leicht}}|R_F\cap Y^{\rm st}|=O(qB).$$
Gleichwertig (ÄQ, MP): Die markierten Würfelpaare an Punkten mit $U>CT$ und gestreutem Defektvektor tragen $O(qB)$. Für echte Doppellöcher sind das die markierten Fremdwortpaare im Abstand 4.

Nach BD, ÄQ und dem bedingten Satz aus Nachtrag 430 §6 gibt (K4) zusammen mit $\sum_{\mathrm{Acc}}J^2=O(qB)$ die Schranke $d\ge(4+c)Q$. (K4) ist dabei keine Teilaussage von (DS) mehr. Es ist der $Z$-Teil von (DS) im einzig offenen Regime.

**Was genau fehlt.** Gebraucht wird ein quadratischer Eingang über Paare regulärer Würfel $(U,U')$ mit disjunkten Tripeln, deren Schnittgeraden $L_U,L_{U'}$ sich in einem Punkt kreuzen. Er muss den Faktor $\bar\rho$ in (4.1) gewinnen: im Mittel $O(1)$ gegenseitige Defektkreuzungen je (Gerade, Gitterfläche) statt $|\Delta_L|$. Nach BL hat kein vorhandener Eingang die nötige Dimension. Zwei konkrete Kandidaten für einen nächsten Versuch, beide V:
- **Exakter Transport.** Ein Lemma, das die Fremdwörter von $U$ und von $U^k$ (R-Schritt entlang einer dritten Achse) koppelt. Dann würde das Defektereignis beim Transport erhalten, und $N$ ließe sich über die Portpaare aus Astras (1) von **oben** zählen. Dafür müsste die Komplementarität auf der Skala der Fremdwörter exakt sein und nicht nur bis auf $o(q)$.
- **Fremdwortzählung im Vierwürfel.** Eine Aussage der Form „zwei Fremdwörter verschiedener regulärer Würfel im Abstand 4 mit disjunkten Differenzpaaren erzwingen einen Überschuss $k_{W_A}$, der nur endlich oft wiederverwendet wird“. Mit $\sum_Wk_W=\binom n4d$ gäbe das die fehlende zweite Stufe. In GK ist es nicht prüfbar, weil es dort keine disjunkten Paare gibt.

## 8. (R1) [nicht angegriffen]

Nach dem Auftrag nur, falls (R2) fällt oder ein gemeinsamer Weg sichtbar wird. (R2) fällt nicht. Ein gemeinsamer Weg zeigt sich in folgender Form: Nach ÄQ und GF sind (R1) und (R2) Aussagen über dieselbe Relation $R_F$. TA schließt den Fall, dass die Zeilen $\Delta_{L_\beta}$ in festen dünnen Alphabeten liegen, BD den Fall beschränkter Zeilen. Ein gemeinsamer Beweis müsste den Faktor $\bar\rho$ unabhängig vom Alphabet gewinnen, also genau (K4). Einen solchen Weg sehe ich nicht. Abbruch nach diesem vollständigen Versuch, wie verlangt.

## 9. Rechnungen [N]

Skripte unter [`scripts/fernziel/lemma_z_streuung_opus/`](../../scripts/fernziel/lemma_z_streuung_opus/). Nur Standardbibliothek, deterministisch.
- `gk_streuung.py`: baut GK mit derselben Konstruktion wie `gk_punkte.py` aus Nachtrag 430 (übernommen). Es bestimmt die regulären Würfel (in jeder Orientierung genau eine schwere Fläche), $\Phi_U$, $f_U$ und $\Delta_k(U)$, und prüft FW (2) als Inklusion und als Gleichheit. Für alle Zeugen echter Doppellöcher (alle Wörter von $P^{(i)}_{y_i}$) rechnet es das Lochprofil und leichte Partner bei Nichtloch. An allen Punkten mit $Z\ge2$ prüft es, ob die Paare eine Achse teilen und ob die $C_y$-Schranke aus Nr. 457 (3) gilt. Das geschieht für $q=16$ und $64$.

| $q$ | reguläre Würfel | $\sum f_U$ | $\max f_U$ | $\sum\lvert\Delta\rvert$ | FW Inklusion / Gleichheit | Zeugen, davon 3 Lochachsen | Punkte mit $Z\ge2$ | $Z$-Paare, davon Achsenschnitt | $C_y$-Schranke |
|---|---|---|---|---|---|---|---|---|---|
| 16 | 16 | 24 | 3 | 105 | 48/48, 48/48 | 51, 51 | 12 | 45, 45 | 12/12 |
| 64 | 32 | 168 | 7 | 585 | 96/96, 96/96 | 447, 447 | 40 | 165, 165 | 40/40 |

Die Zeugenzahlen stimmen mit den echten Doppellöchern aus Nachtrag 430 §1 überein (51, 447).

Reproduktion: `sh scripts/fernziel/lemma_z_streuung_opus/run_all.sh`. Das Skript prüft `SHA256SUMS` und vergleicht die Ausgabe ohne Zeiten mit `referenz.txt`. Laufzeit etwa 3 s, Python 3.13, ein Prozess, Intel Xeon 2,8 GHz. Das ist kein Suchlauf, daher gibt es keinen Eintrag in `RUN_LOG`, `THEOREMS` oder `STATUS`.

SHA-256:
- `gk_streuung.py`: `bf1251cba7d4232321b7ebd54790f3f1103cffe5cc7430436e34e932434f64db`
- `referenz.txt`: `2755758daadc7aac825b617db437e0059433edc45046b09f6f48e7bb537616c2`
- `run_all.sh`: `5cd01fe33566916b4aba3ebe296278e52e83e82accfa87e4dbc78185c4280a1e`
