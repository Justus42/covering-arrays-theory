# Lemma Z, Rand 4: Doppellochzweig, Wächter und Defektalphabete (Opus)

**Ergebnis zuerst.** Kein fester Abstand. Ein Teil des Doppellochzweigs lässt sich aber schließen. Der GK-Mechanismus besteht aus Doppellöchern, deren Defektsymbole in einem festen dünnen Sonderalphabet je Achse liegen. Über unbeschränkt viele Achsen ist er ausgeschlossen, sobald das Alphabet höchstens Größe $O(\sqrt q)$ hat. Allgemeiner reicht eine Häufungsstufe von mindestens dem Neunfachen der Alphabetgröße. Das folgt aus Dots Wächterungleichung (U) allein (Satz TA), zusammen mit einer Streichung, die die Auswahl $M$ datenabhängig verkleinert (Lemma ST). Offen bleiben zwei Fälle, genau benannt in §6. Im ersten sind die Alphabete größer als $\sqrt q$ und die Häufungsstufe liegt unter ihrer Größe. Dort liegen die Schichtmodelle, die über $T$ bezahlen. Im zweiten sind die Defektvektoren gestreut, also an keine $o(q)$ festen Koordinaten gebunden. Die Resthürde ist eine präzise Aussage über Defektalphabete auf vielen Achsen, die Aussage (DS).

| Ergebnis | Belegart | Geltung |
|---|---|---|
| **PB** Punktbild: $Z$, $T$, $W$ über den Schwerflächengraphen $G(y)$ und die besetzten Richtungen $O(y)$ | H, N | Rand 4, jede positive Auswahl $M$ |
| **ZG** Zeugen: Jedes echte Doppelloch hat ein Fremdwort $z$ im Abstand 2, $(y,i)\mapsto(z,i,\{a,b\})$ ist injektiv. Das Defektsymbol ist eine Koordinate von $z$. | H, Ü (D-V), N | Rand 4; Ecken getrennt |
| **ST** Streichung: Tragen die $Z$-Häufungen nur $o(B)$ Geraden, so bleibt nach ihrer Streichung nur der $J$-Preis. | H | jede positive Auswahl |
| **TA** Dünnalphabet-Satz: Fast alle Portknoten haben weniger als $\kappa$ ($\kappa\ge9\rho$, $\kappa\to\infty$) feste Symbole in vorgegebenen Alphabeten der Größe $\le\rho$. Das gilt auch für $e^{o(\kappa)}$ Alphabetsysteme je Anker. | H (aus (U), Ü) | Rand 4, $\kappa=9\rho\to\infty$ oder $\kappa\ge b_q$ |
| **TA-Z, TA-Φ** Folgerungen: Dünne Häufungen berühren nur $o(B)$ Geraden. Liegen die Defektmengen der Geraden aus $M$ in festen Alphabeten mit $\rho\sum Z=O(qB)$, insbesondere bei $\rho=O(\sqrt q)$, so trägt der $Z$-Zweig nach Streichung $O(qB)$. Es bleibt nur $J$. | H | Rand 4 |
| **GK-Punktrechnung** $q=16,64$: alle Defektsymbole im Sonderalphabet ($\lvert A\rvert=\sqrt q$), $\max Z=4$, D-V-Zeugen für alle echten Doppellöcher, injektiv | N | GK, vier Achsen |
| **Schwelle** von TA exakt: Erfassung $\approx1$, Maß $\to0$ erst ab $\kappa\approx4$–$8\rho$; im Schichtregime $\kappa\ll\rho$ ist das Maß 1 | N | Zahlenbeispiele |
| **Kopplung über den Link** ($L$ aus (U)) mit D-V: zu schwach um den Faktor $q^2$ | H | Rand 4 |
| **(DS)** Resthürde: gestreute Defektvektoren und das Regime $\sqrt q\ll\rho$ | V | offen |

**Basis:** `main @ 38e508c` (Merge von #937). Nr. 455, 457, 460, 465 und 466 sind B und werden übernommen (Ü). H ist Handbeweis zur Gegenlese, N eigene Nachrechnung (kein Suchlauf), V Vermutung oder offen. Nicht verwendet werden M3, eine Lockerung von Nr. 460 §5.3 und unabhängige Polarisation (Nachtrag 427).

---

## 0. Rahmen [Ü]

Es gelten $n=q+2$, $B=q^q$, $Q=B/q^2$ und $V=q^2B$. $S\subseteq[q]^n$ ist geradeneinfach und blockierend mit $|S|=B+(4+o(1))Q$. $\mathcal L$ sind die leeren Grad-2-Geraden nach den Streichungen aus Nr. 465 (Astra 416 §1). $M\subseteq\mathcal L$ heißt **positiv**, wenn $|M|\ge cB$ für ein festes $c>0$ gilt. Eine Gerade $L\in M$ in Richtung $i$ liegt in genau zwei behaltenen schweren Flächen $E_{ia}$ und $E_{ib}$. Der reguläre Würfel $U=U(L)$ hat die Achsen $\{i,a,b\}$ und als dritte schwere Fläche $E_{ab}$, bei $i$-Wert $t=t(U)$. $L$ ist die Schnittgerade $E_{ia}\cap E_{ib}$. Die Defektmenge ist

$$\Delta_i(U)=[q]\setminus\big(\pi_i(E_{ia})\cup\pi_i(E_{ib})\big),\qquad |\Delta_i(U)|=o(q)\ \text{gleichmäßig (Nr. 455 §2)}.$$

Astras Punktgrößen aus Nr. 465 sind $W_M(y)$, $Z_M(y)$, $J_M(y)$, $T(y)$ und $U_M=Z_M+J_M$. Dabei hängt $T$ nicht von $M$ ab. Die Zuweisung eines Wegs an $J$ hängt nur vom Weg ab, nicht von $M$. Zu festem $C>0$ und einer langsam wachsenden Folge $b_q$ mit $b_q\sum U_{\mathcal L}=O(qB)$ setze

$$\mathrm{Acc}(M)=\{y:\ U_M(y)>b_q,\ U_M(y)>CT(y)\},\qquad \Phi(M)=\sum_{y\in\mathrm{Acc}(M)}U_M(y)^2 .$$

**(P)** [Ü, Nr. 465 (1) mit Sandwich, Nr. 460 G2; Gegenlese Teil 2, 3.] Gilt $\Phi(M)=O(qB)$ für **eine** positive, auch datenabhängige Auswahl $M$, so folgt $d\ge(4+c)Q$.

Dots Wächterungleichung (U) aus Nr. 465 gilt für beliebige, datenabhängige $R_i\subseteq[n]\setminus\{i\}$ mit $|R_i|\le r<q$ und beliebige $A_i\subseteq[q]^{R_i}$ mit Maß $a_i$:

$$(q-r)\,C\le\Delta+\frac{2B}{q}\Big(4\sum_ia_i+L\Big),\qquad \Delta=o(B),\ L=o(q).\tag{U}$$

Hier zählt $C$ die Portknoten $(i,F_{ij})$ mit $j\notin R_i$, deren feste Symbole auf $R_i$ in $A_i$ liegen. Es gibt $(8+o(1))B/q$ Portknoten.

## 1. Punktbild des Doppellochzweigs [H, N]

Für $y\notin S$ sei $G(y)$ der Graph auf den Achsen mit einer Kante $\{i,a\}$ für jede behaltene schwere Fläche mit freien Achsen $i,a$ durch $y$. $O(y)$ ist die Menge der Richtungen, deren Gerade durch $y$ ein Wort trägt, also $|O(y)|=h(y)$.

**Lemma PB.** Sei $L=L_i(y)\in M$ mit Flächen $E_{ia},E_{ib}$.
1. $i$ hat in $G(y)$ genau den Grad 2, mit $N(i)=\{a,b\}$, und es gilt $i\notin O(y)$.
2. Die $a$-Gerade durch $y$ liegt in $E_{ia}$. Sie ist genau dann besetzt, wenn $y_i\in\pi_i(E_{ia})$. Für $b$ gilt das Gleiche.
3. Also ist $(y,i)$ genau dann eine $Z$-Inzidenz, wenn $N(i)\cap O(y)=\varnothing$. Insgesamt gilt
   $$Z_M(y)=\#\{i:\ L_i(y)\in M,\ N_{G(y)}(i)\cap O(y)=\varnothing\},\qquad T(y)=\#\{j\in O(y):\ \deg_{G(y)}j=2\}.$$
4. Für $y_i\notin\Delta_i(U)$ ist mindestens ein Nachbar von $i$ besetzt. Bis auf die $o(q)$ Werte im Schnitt der beiden Projektionen ist es genau einer.

*Beweis.* (1) Der Grad der Geraden ist die Zahl der schweren Flächen, die sie enthalten. (2) Die $a$-Gerade durch $y$ hat dieselben festen Koordinaten wie $E_{ia}$ außer $a$ und den $i$-Wert $y_i$. Ein Wort auf ihr liegt in $E_{ia}$ mit $i$-Koordinate $y_i$. Umgekehrt liegt jedes Wort von $E_{ia}$ mit $i$-Koordinate $y_i$ auf ihr. (3) folgt aus (1) und (2). (4) ist die Komplementarität. $\square$

**Lesart.** Eine $Z$-Häufung bei $y$ bedeutet: $G(y)$ hat viele Grad-2-Ecken $i_1,\dots,i_Z$, deren abgeschlossene Nachbarschaften ganz leer sind. $U>CT$ heißt zusätzlich, dass es wenige besetzte Grad-2-Ecken gibt. Insbesondere hat $G(y)$ mindestens $Z$ Kanten, denn jede $Z$-Ecke hat zwei eigene Kanten. Die Defektsymbole sind die Koordinaten $y_{i_1},\dots,y_{i_Z}$ desselben Punktes. Jedes liegt in der Defektmenge $\Delta_{i_s}(U_s)$ **seines** Würfels. Diese Menge hängt von allen Koordinaten von $y$ außer $i_s,a_s,b_s$ ab, also auch von den anderen Defektsymbolen. Diese Abhängigkeit ist der Kern der Resthürde in §6.

**Ecken und echte Doppellöcher.** Jede Gerade $L$ hat genau einen Punkt auf allen drei schweren Flächen von $U$, die **Ecke** $y^c(L)$ mit $y_i=t$. Dort ist die $ab$-Fläche durch $y$ schwer, und D-V greift nicht. Alle übrigen $Z$-Inzidenzen heißen **echte Doppellöcher**. Die Zerlegung ist $Z=Z_c+Z_e$ mit $\sum Z_c\le|M|$. Satz TA unten unterscheidet die beiden Arten nicht.

**Lemma ZG (Zeugen).** [H, mit D-V aus Nr. 465, Ü] Sei $(y,i)$ ein echtes Doppelloch mit $N(i)=\{a,b\}$.
1. Die $ab$-Fläche $F$ durch $y$ ist nicht schwer. Sie enthält ein Wort $z$ mit $d(y,z)=2$, das sich von $y$ genau in $a$ und $b$ unterscheidet. Es gilt also $z_i=y_i\in\Delta_i(U)$.
2. $z$ liegt in $U$, aber in keiner der drei schweren Flächen von $U$ (ein **Fremdwort**). $y'=z_{i\leftarrow t}$ ist ein schlechter schwerer Nachbarpunkt im Sinn von D-V.
3. Die Abbildung $(y,i)\mapsto(z,i,\{a,b\})$ ist injektiv.

*Beweis.* (1) Die $a$- und die $b$-Gerade durch $y$ sind nach PB leer. Also liegt das blockierende Wort von $F$ auf keiner der beiden. (2) ist D-V. (3) $(z,i,\{a,b\})$ bestimmt den Würfel $U$, damit $L$ als Schnitt der beiden schweren $i$-Flächen und $y$ als den Punkt von $L$ mit $i$-Koordinate $z_i$. $\square$

**Folge für die Defektsymbole.** Eine $Z_e$-Häufung bei $y$ besteht aus $Z_e$ verschiedenen Fremdwörtern $z_s$ in der Abstand-2-Sphäre von $y$, aus $Z_e$ verschiedenen regulären Würfeln. Jedes $z_s$ stimmt mit $y$ außerhalb von $\{a_s,b_s\}$ überein. Also trägt **jedes** Zeugenwort auf allen anderen $Z$-Achsen, bis auf höchstens zwei, die Defektsymbole der anderen Würfel. Die Defektsymbole sind damit gemeinsame Koordinaten einer Familie von Fremdwörtern mit paarweisem Abstand $\le4$. Die D-V-Punkte $y'_s$ sind paarweise verschieden, denn $(y'_s,i_s)$ bestimmt $z_s$.

**Nachrechnung (N).** Das gilt in GK für $q=16$ und $64$ (`gk_punkte.py`, alle Punkte auf schweren Flächen):

| $q$ | $\sum W$ | $\sum Z$ | Ecken | echte Doppellöcher | davon D-V-Zeuge / injektiv | Defektsymbol in $A$ ($\lvert A\rvert=\sqrt q$) | $\max Z$ |
|---|---|---|---|---|---|---|---|
| 16 | 624 | 78 | 27 | 51 | 51 / 51 | 78 von 78 | 4 |
| 64 | 5568 | 522 | 75 | 447 | 447 / 447 | 522 von 522 | 4 |

Auch die Äquivalenz in PB (3) ist an jeder Inzidenz geprüft. GK ist also genau ein **festes dünnes Alphabet** der Größe $\sqrt q$ je Achse, und die Dimension deckelt $Z\le4$.

## 2. Streichung [H]

Sei $Y_Z(M)=\{y\in\mathrm{Acc}(M): Z_M(y)\ge U_M(y)/2\}$. $\Lambda$ sei eine Menge von Geraden aus $M$, die an jedem Punkt einer Menge $Y'\subseteq Y_Z(M)$ alle dort in $Z_M$ gezählten Geraden enthält. Setze $M'=M\setminus\Lambda$.

**Lemma ST.** Für jedes $y\in\mathrm{Acc}(M')$ gilt $y\in\mathrm{Acc}(M)$. Weiter gilt:
- $U_{M'}(y)\le J_M(y)$ für $y\in Y'$,
- $U_{M'}(y)<2J_M(y)$ für $y\notin Y_Z(M)$,
- $U_{M'}(y)\le 2Z_M(y)$ sonst.

Ist $|\Lambda|=o(B)$, so ist $M'$ positiv und
$$\Phi(M')\le\sum_{y\in Y_Z(M)\setminus Y'}4Z_M(y)^2+4\sum_{y\in\mathrm{Acc}(M)}J_M(y)^2 .$$

*Beweis.* $U_{M'}\le U_M$ punktweise, und $T$ hängt nicht von $M$ ab. Also gilt $\mathrm{Acc}(M')\subseteq\mathrm{Acc}(M)$. Auf $Y'$ gilt $Z_{M'}=0$ und $J_{M'}\le J_M$. Außerhalb von $Y_Z(M)$ gilt $Z_M<J_M$. $\square$

**Folgerung (Erblichkeit).** Mit $Y'=Y_Z(M)$: Haben alle $Z$-Geraden an $Z$-dominierten Häufungspunkten zusammen nur $o(B)$ Elemente, so bleibt $\Phi(M')\le4\sum_{\mathrm{Acc}(M)}J_M^2$. Der $Z$-Zweig kann also nur tragen, wenn seine Häufungen eine **positive Dichte von Geraden** berühren, und das dann auch in jeder positiven Teilauswahl. Eine datenabhängige Auswahl hilft also genau dann, wenn man zeigen kann, dass die gestrichenen Geraden nur $o(B)$ sind. Der Vorschlag der Gegenlese (Teil 2, 3.), Geraden zu meiden, deren Pfadschnitt einen Defektwert mit einem anderen Pfad derselben Ecke teilt, ist in TA-Z und TA-Φ in schärferer Form umgesetzt. Gestrichen werden die Geraden an Häufungspunkten mit dünnem Defektvektor, und TA liefert die Schranke $o(B)$ für ihre Zahl.

## 3. Satz TA: keine dünnen Alphabete bei hoher Häufung [H]

**Satz TA.** Sei $\rho=\rho_q\ge1$ und $\kappa=\kappa_q\ge9\rho$ mit $\kappa\to\infty$. Für jeden Anker $i$ sei $\mathcal A_i$ eine Familie von Alphabetsystemen $(A_k)_{k\ne i}$ mit $A_k\subseteq[q]$ und $|A_k|\le\rho$. Die Familie darf in Kenntnis von $S$ gewählt werden und habe $\log|\mathcal A_i|=o(\kappa)$. Ein Portknoten $v=(i,F_{ij})$ heißt **dünn**, wenn für ein System aus $\mathcal A_i$ mindestens $\kappa$ Achsen $k\notin\{i,j\}$ ein festes Symbol $F_{ij}(k)\in A_k$ tragen. Dann gibt es nur $o(B/q)$ dünne Portknoten.

*Beweis.* Sei $X$ die Menge der dünnen Knoten. Wähle $\varepsilon=\varepsilon_q\to0$ mit $\varepsilon\kappa\to\infty$ und $\log|\mathcal A_i|=o(\varepsilon\kappa)$, etwa $\varepsilon=\max\big(\kappa^{-1/2},(\max_i\log|\mathcal A_i|/\kappa)^{1/2}\big)$. Ziehe $R\subseteq[n]$ gleichverteilt mit $|R|=r=\lceil\varepsilon n\rceil=o(q)$ und setze $R_i=R\setminus\{i\}$, $\mu=r\kappa/n\ge\varepsilon\kappa$ und $w=\lceil\mu/2\rceil$. Sei
$$A_i^*=\bigcup_{(A_k)\in\mathcal A_i}\{v\in[q]^{R_i}:\ \#\{k\in R_i: v_k\in A_k\}\ge w\}.$$
*Maß.* Die Vereinigungsschranke über $w$-Teilmengen gibt
$$a_i\le|\mathcal A_i|\binom rw\Big(\frac\rho q\Big)^w\le|\mathcal A_i|\Big(\frac{er\rho}{qw}\Big)^w\le|\mathcal A_i|\Big(\frac{2en}{q}\frac\rho\kappa\Big)^w\le|\mathcal A_i|\,(0{,}91)^w\to0 .$$
Hier geht $\kappa\ge9\rho$ und $n/q\le3/2$ ein, und es gilt $2e\cdot\tfrac32/9<0{,}91$.
*Erfassung.* Für $v\in X$ mit Trefferachsen $H_v$, $|H_v|\ge\kappa$, ist $|R\cap H_v|$ hypergeometrisch mit Mittel $\ge\mu$ und Varianz $\le$ Mittel. Chebyshev gibt $\Pr(|R\cap H_v|<\mu/2)\le4/\mu$. Weiter gilt $\Pr(j\in R)\le r/n$. Also wird $v$ mit Wahrscheinlichkeit $\ge1-4/\mu-r/n=1-o(1)$ in $C$ gezählt. Für ein passendes $R$ ist daher $C\ge(1-o(1))|X|$.
*Schluss.* (U) gilt für jedes feste $R$ und gibt $(q-r)C\le o(B)+\frac{2B}q\big(4n\max_ia_i+o(q)\big)=o(B)$. Mit $q-r=(1-o(1))q$ folgt $|X|=o(B/q)$. $\square$

**Bemerkungen.**
1. Unter gleichverteilten festen Symbolen ist die erwartete Trefferzahl $\le n\rho/q\approx\rho$. TA besagt, dass kein positiver Anteil der Portknoten das Neunfache davon erreicht. Die Konstante 9 ist nicht optimiert; siehe die Zahlen in §5.
2. Nötig sind viele Achsen: $\kappa\to\infty$ und $r\to\infty$ mit $r=o(q)$. Verwendet wird nur (U). Die Eingänge von (U) sind $\Delta=o(B)$, $L=o(q)$ und die Portstruktur am Rand 4.
3. Familien mit $e^{o(\kappa)}$ Systemen erfassen **verborgene Variable** mit so vielen Werten. Ein Beispiel ist ein Paketindex wie in Astra 425, dort mit $\log(\#\text{Pakete})=O(s\log s)\ll\kappa$.

**Korollar TA-Z (Geraden).** Sei $\Lambda_{\mathcal A}(M)$ die Menge der Geraden $L\in M$ in Richtung $i$, auf denen ein Punkt $y$ liegt, an dem mindestens $\kappa+2$ $Z$-Achsen $k\ne i$ ein Defektsymbol $y_k\in A_k$ für ein System aus $\mathcal A_i$ tragen. Dann gilt $|\Lambda_{\mathcal A}(M)|=o(B)$.

*Beweis.* Der Knoten $(i,E_{ia})$ mit dem kleineren Nachbarindex $a$ enthält $y$. Seine festen Symbole außerhalb von $\{i,a\}$ sind die Koordinaten von $y$. Er ist also dünn. Jeder Knoten trägt höchstens $q$ Geraden in Richtung $i$. $\square$

**Korollar TA-Φ (GK-Mechanismus über viele Achsen).** Sei $M$ positiv. Seien $A_k\subseteq[q]$ feste Alphabete mit $|A_k|\le\rho$ (anker-unabhängig, datenabhängig). Für jede Gerade $L\in M$ gelte $\Delta_i(U(L))\subseteq A_i$, bis auf $o(B)$ Geraden. Setze $\kappa=\max(9\rho,b_q)$. Gilt
$$\kappa\sum_yZ_M(y)=O(qB),\tag{R}$$
so gibt es eine positive Auswahl $M'\subseteq M$ mit $\Phi(M')\le O(qB)+4\sum_{\mathrm{Acc}(M)}J_M^2$. Nach Streichen der Ausnahmegeraden hat jede Gerade $L\in M$ genau $|\Delta_i(U(L))|\le\rho$ $Z$-Punkte, also $\sum_yZ_M(y)\le\rho|M|$. Damit gilt (R) insbesondere für $\rho=O(\sqrt q)$.

*Beweis.* Streiche zuerst die $o(B)$ Ausnahmegeraden. Teile $Y_Z(M)$ in zwei Teile. In $Y_\alpha$ gilt $Z_M\le2\kappa+4$; dort ist $\sum4Z_M^2\le4(2\kappa+4)\sum Z_M=O(qB)$ nach (R). In $Y_\beta$ gilt $Z_M>2\kappa+4$, und jede $Z$-Achse trägt ein Symbol in $A$. Jede dort gezählte Gerade liegt in $\Lambda_{\mathcal A}(M)$, also sind es $o(B)$ Geraden. Lemma ST mit $Y'=Y_\beta$ und $\Lambda=\Lambda_{\mathcal A}(M)$ gibt die Behauptung. Für $\rho=O(\sqrt q)$ und $\kappa=9\rho$ gilt $\kappa\sum Z\le9\rho^2|M|=O(qB)$. Für $\kappa=b_q$ gilt $\kappa\sum Z\le b_q\sum U_{\mathcal L}=O(qB)$ nach Wahl von $b_q$. $\square$

Mit (P) heißt das: **Ein GK-artiges festes Sonderalphabet der Größe $O(\sqrt q)$ je Achse kann den Rand 4 über viele Achsen nicht tragen, es sei denn über den $J$-Zweig.** Der $J$-Zweig ist durch RCH-M und RCH-L eingeschränkt, aber nicht geschlossen.

## 4. Was die Kopplung mit D-V über den Link gibt [H]

Der naheliegende Versuch koppelt U′ mit D-V über den Linkterm $L$ in (U). Jeder D-V-Punkt $y'$ hat einen gestörten Link, also mindestens eine Achse $k$ mit $|H_k(y')|\ne4$. Die D-V-Punkte sind nach ZG (3) höchstens $\sum Z_e=o(qB)$ viele, also ein Anteil $o(1/q)$ der $V=q^2B$ Punkte. Sie erzwingen in $L=\sum_k\mathbb E_y\big||H_k(y)|-4\big|$ daher nur einen Beitrag der Ordnung $o(1/q)$. Zulässig ist $L=o(q)$. In (U) steht $L$ zudem nur im Fehlerglied mit Gewicht $2B/q$. Der erzwungene Beitrag ist also um den Faktor $q^2$ zu klein, um irgendetwas zu bezahlen. D-V liefert schlechte **Punkte**, (U) sieht Punkte aber nur gemittelt über den ganzen Raum.

Der Schluss in §3 umgeht das. Er benutzt nicht die schlechten Punkte, sondern die **festen Symbole der schweren Flächen** durch den Häufungspunkt. Diese sind Daten der Portknoten und damit in (U) mit dem Gewicht einer ganzen Fläche sichtbar. Dass die Häufung eine positive Dichte von Knoten berührt, liefert ST.

## 5. Prüfung gegen GK, GP und die Schichtmodelle [H, N]

| Modell | Was TA/TA-Φ dort sieht | Woran der Schluss scheitert |
|---|---|---|
| **GK** (Nr. 466) | Festes Sonderalphabet $A$, $\lvert A\rvert=r=\sqrt q$, auf allen vier Achsen. Alle Defektsymbole liegen in $A$ (N, §1). Das ist genau der von TA-Φ erfasste Typ mit $\rho=\sqrt q$, also an der Grenze von (R). | **Feste Dimension:** $Z\le4$, also keine Stufe $\kappa\to\infty$ und keine wachsende Wächtermenge $R$ mit $r=o(q)$. Die Eingänge von (U) ($q+2$ Achsen, $\Delta=o(B)$, $L=o(q)$) fehlen im Viererwürfel. Das Maß des Wächterereignisses bleibt bei $n=4$ zwischen 0,04 und 0,24 (N, `ta_schwelle.py` (4)). |
| **GP** (Nr. 466) | Festes Markenalphabet $\{0,\dots,t-1\}$ auf den Achsen $k,l$, also $\rho=t=o(q)$. | Ebenfalls die feste Dimension. Über viele Achsen fortgesetzt, wäre es für $t=O(\sqrt q)$ durch TA-Φ ausgeschlossen. Für $t\gg\sqrt q$ läge es in der Lücke (R1) aus §6. |
| **Schichtmodelle** (Astra 416/425; Lesart H nach 425 §§2, 5, 6) | Häufungspunkte sind Zusatzpunkte. Beide Endgeraden sind dort leer, weil die Matchingwörter gewöhnliche Mittensymbole tragen; es ist also $Z$-Häufung. Die Mitten der gehäuften Geraden sind Zusatzstellen der Klasse $A$, die Defektsymbole Zusatzwerte dieser Klasse. Je Paket und Achse ist das ein Alphabet der Größe $\rho\approx t=s^7$, die Stufe ist $\kappa\approx$ mittleres $W\approx t\delta=s^4$, und $q=s^{10}$. | **Regime:** $\kappa\approx s^4\ll\rho\approx s^7$, und $\rho\gg\sqrt q=s^5$. Das Wächterereignis hat Maß $\approx1$ (N, `ta_schwelle.py` (3), auch bei $r=n$). Die Paketumbenennung ist als verborgene Variable zulässig (Bemerkung 3), sie ist also nicht der Grund. Das Modell bezahlt über $T\asymp U$ (Nr. 465, Gegenlese zu 425 §6). Ein Argument für die Lücke (R1) **muss** daher $T$ oder das Kugelgesetz aus Nr. 455 benutzen. |

So scheitert TA an GK nur wegen der festen Dimension. An den Schichtmodellen scheitert TA am Regime. Dort zahlt $T$, und genau deshalb muss die Resthürde (R1) $T$ einbinden. Die zweite Lücke, die Streuung (R2), ist allgemein. Für sie kenne ich kein Modell, weder eines, das mit $T$ bezahlt, noch eines, das ohne $T$ durchkommt.

**Zahlen zur Schwelle** (N, exakt mit `Fraction`, `ta_schwelle.py`). Bei $q=4096$, $\rho=64$ und $r=512$ ist die Erfassung bei allen Stufen $\ge0{,}97$. Das Maß des Wächterereignisses hängt dagegen stark von $\kappa/\rho$ ab:

| $\kappa/\rho$ | 1 | 2 | 4 | 8 | 16 |
|---|---|---|---|---|---|
| Maß | 0,96 | 0,55 | $7{,}7\cdot10^{-3}$ | $7{,}6\cdot10^{-11}$ | $7{,}9\cdot10^{-37}$ |

Die Trennung setzt also zwischen $\kappa=4\rho$ und $\kappa=8\rho$ ein. Die 9 im Satz ist eine bequeme Schranke. Bei $\kappa=16\rho$ und wachsendem $q$ ($\rho=\sqrt q$) fällt das Maß weiter: $7\cdot10^{-22}$, $2\cdot10^{-38}$, $7\cdot10^{-72}$ für $q=256$, 1024 und 4096. Diese Zeile verwendet $r=q/4$ nur zur Illustration; der Satz braucht $r=o(q)$. Im Schichtregime ($s=2$: $q=1024$, $\rho=t=128$, $\kappa=16$) ist das Maß 1,000, bei Erfassung 0,99.

## 6. Resthürde [V]

Nach (P), ST, TA und TA-Φ bleiben im $Z$-Zweig genau die Häufungspunkte, deren Defektvektoren **nicht** auf $o(q)$ festen Koordinaten dünn sind. Dazu kommen die niedrigen Stufen, wenn (R) verletzt ist. Präzise:

**Aussage (DS) – Defektalphabete auf vielen Achsen.** Es gibt eine positive Auswahl $M$, eine Stufe $\kappa\ge b_q$ mit $\kappa\sum Z_M=O(qB)$ und je Anker eine Familie $\mathcal A_i$ mit $\log|\mathcal A_i|=o(\kappa)$ von Alphabetsystemen der Achsengröße $\le\kappa/9$, so dass gilt:
$$\sum_{y\in Y^{\rm st}}Z_M(y)^2=O(qB).$$
Dabei ist $Y^{\rm st}$ die Menge der $Z$-dominierten Häufungspunkte mit $Z_M(y)>2\kappa+4$, an denen für jede Richtung $i$ einer gezählten Geraden weniger als $\kappa+2$ Defektsymbole in einem System aus $\mathcal A_i$ liegen.

**Satz (bedingt, H).** (DS) zusammen mit $\sum_{\mathrm{Acc}(M)}J_M^2=O(qB)$ gibt $d\ge(4+c)Q$.

*Beweis.* Wie bei TA-Φ: $Y_\alpha$ nach der Stufenbedingung, $Y_\beta\setminus Y^{\rm st}$ nach TA-Z und ST, $Y^{\rm st}$ nach (DS). Dann (P). $\square$

(DS) zerfällt in zwei Hürden. Beide sind echte Lücken und nicht nur Beweisnot:

- **(R1) Regime $\sqrt q\ll\rho$.** Sind die Defektmengen je Würfel groß ($\lvert\Delta\rvert\asymp\rho\gg\sqrt q$), so erzwingt $\kappa\sum Z=O(qB)$ eine Stufe $\kappa\lesssim qB/(\rho B)=q/\rho\ll\rho$. TA braucht aber $\kappa\ge9\rho$. Zwischen $q/\rho$ und $9\rho$ ist weder die Zählung erster Momente noch der Wächter wirksam. Die Schichtmodelle liegen genau dort (§5) und sind nur über $T$ ausgeschlossen. **Benötigt** wird also eine Kopplung: $Z$-Häufung auf der Stufe $\kappa\in(q/\rho,9\rho)$ erzwingt $T\gtrsim Z$ oder ein hohes Treffermoment. Nach PB ist das die Frage, ob viele leere Grad-2-Ecken mit leerer Nachbarschaft in $G(y)$ ohne besetzte Grad-2-Ecken auskommen. Generisch hat jede leere Grad-2-Ecke genau einen besetzten Nachbarn (PB 4). Die $Z$-Ecken sind genau die Ausnahme davon.
- **(R2) Streuung (Nichtlokalität).** Nach ZG ist das Defektsymbol $y_k\in\Delta_k(U_k(y))$ eine Koordinate eines Fremdworts. $\Delta_k(U_k(y))$ hängt von allen Koordinaten außer $k,a_k,b_k$ ab, also von $q-1$ Koordinaten. Das Ereignis „$y_k$ ist Defekt“ ist daher **kein Wächterereignis**. (U) verlangt, dass jeder Port $F_{ij}\to F_{ik}$ mit $j,k\notin R_i$ das Ereignis erhält. Das gilt nur für Ereignisse auf den Koordinaten $R_i$. Die Defektmengen der Wächterachsen hängen aber auch von $j$ und $k$ ab. Damit ist der Abschluss des gezählten Knotensatzes verloren. Hinge $\Delta_k$ nur von $o(q)$ festen Koordinaten ab, so wäre (U) anwendbar, sofern die Wächter eine $Z$-Achse samt ihrer Abhängigkeitsmenge erfassen: Das Ereignis hätte dann Maß $\le\rho/q\to0$. Umgekehrt verlieren codeartige Defektmengen den Produktgewinn. Jede Gerade in Richtung $k$ trifft $\{v:\ v_k\in\Delta_k(v_{-k})\ \forall k\in W\}$ höchstens $\rho$-mal, die Menge kann aber die Dichte $\rho/q$ statt $(\rho/q)^{|W|}$ haben. Ein Beispiel mit $\rho=1$ ist $\{\sum_{k\in W}v_k\equiv0\}$. Eine Vereinigung über viele verborgene Muster ist dann nicht mehr bezahlbar. Ein **verborgener Code** unter den Defektvektoren, der nicht von $o(q)$ portstabilen Koordinaten abhängt, ist für (U) unsichtbar. Das ist dieselbe Unsichtbarkeit, mit der $S$ selbst auf wenigen Koordinaten gleichverteilt aussieht.

**Genaue Formulierung der Resthürde.** Es fehlt eine Aussage, die für Fremdwortfamilien gilt, also für die Zeugen $z_s$ aus ZG: paarweiser Abstand $\le4$, gemeinsame Defektsymbole auf $Z\to\infty$ Achsen, aus $Z$ verschiedenen regulären Würfeln. Sie muss zeigen, dass solche Familien an Punkten mit $U>CT$ nur das Gewicht $O(qB)$ tragen. Insbesondere muss sie in (R1) die besetzte Häufung $T$ und in (R2) eine Langstreckenkopplung der Fremdwörter über ihre gemeinsamen Koordinaten liefern. (U) und U′ allein reichen dafür nicht. Sie sehen nur Ereignisse auf $o(q)$ portstabilen Koordinaten und haben einen additiven Fehler $o(1)$.

**Hinweis für den nächsten Versuch (V).** Für (R2) ist der erste Kandidat eine Zählung der Zeugenfamilien: Jedes Paar $z_s,z_{s'}$ ist ein Abstand-$\le4$-Paar von Wörtern mit gemeinsamem Punkt $y$. Nach ZG (3) ist die Zuordnung injektiv. Das zweite Moment $\sum Z_e^2$ ist also höchstens die Zahl solcher markierter Wortpaare. Eine Schranke $O(qB)$ dafür wäre ein Kugelgesetz im Abstand 4, eingeschränkt auf Fremdwörter regulärer Würfel. Dem Kugelgesetz aus Nr. 455 (Abstand 1) fehlt genau diese Einschränkung. Für (R1) wäre der Kandidat ein Tauschargument entlang der leeren Geraden $L_{i_s}$. Nach PB (4) hat $L_{i_s}$ außerhalb von $\Delta$ an jedem Punkt einen besetzten Nachbarn. Zu zeigen wäre, dass diese besetzten Nachbarn nicht alle hochgradig sein können, ohne $J$ zu füllen.

Abbruch nach diesem vollständigen Versuch, wie verlangt.

## 7. Rechnungen [N]

Skripte unter [`scripts/fernziel/lemma_z_doppelloch_waechter_opus/`](../../scripts/fernziel/lemma_z_doppelloch_waechter_opus/). Sie nutzen nur die Standardbibliothek und sind deterministisch.
- `gk_punkte.py`: baut GK unabhängig von Dots Code (wie in der Gegenlese `gk.py`). An jedem Punkt auf einer schweren Fläche berechnet es $G(y)$, $O(y)$, $W$, $Z$, $T$ und prüft PB (3), das Sonderalphabet, D-V-Zeugen und Injektivität. Das geschieht für $q=16$ und $64$.
- `ta_schwelle.py`: exakte hypergeometrische Erfassung und Binomial-Schwanzmaße für die Parameter in §5.

Reproduktion: `sh scripts/fernziel/lemma_z_doppelloch_waechter_opus/run_all.sh`. Das Skript prüft `SHA256SUMS` und vergleicht die Ausgabe ohne Zeiten mit `referenz.txt`. Laufzeit etwa 2 s, Python 3.13, ein Prozess, Intel Xeon 2,3 GHz. Das ist kein Suchlauf, daher gibt es keinen Eintrag in `RUN_LOG`, `THEOREMS` oder `STATUS`.

SHA-256:
- `gk_punkte.py`: `6a75b68ce0426b60f3364e8a8a8a8fca7d67198731d8aa76315005c2376137bd`
- `ta_schwelle.py`: `b27d2b515f35083e1ed82e828aa8c5de55f1b310ca8a064ff59a6f35d01d23da`
- `referenz.txt`: `4a16c3c696304637a46a1b620f6330e0f443e8427a62ab2ccb4fb1bace2dd92b`
- `run_all.sh`: `59e3694856e639bd05178a7eae1dc97be510c33609afcddf8f03468b5d41fbca`
