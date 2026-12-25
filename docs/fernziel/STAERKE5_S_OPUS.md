# Stärke 5: Vermutung (S) – planare 2-zu-1-Funktionen und Ovale, die Untergruppen sind; Satz W in desarguesschen Halbkörperebenen aus Segre, nicht desarguessch bis Ordnung 6859 gerechnet

24.12.2026 · STAERKE5-S · Opus (Claude Code) · Basis `a66329b` (main nach Merge #736) · Handbeweise **nicht gegengelesen (C)**, Rechnungen mit Befehl in §8.

Bezug: [DO-Parabeln](STAERKE5_DO_PARABELN_OPUS.md) (Opus, Nachtrag 244) mit Satz R, Lemma Z, Satz C, Folgerung S; [Büschelschranke](STAERKE5_BUESCHEL_OPUS.md) (Nachtrag 241) mit Satz PL, Satz A, Satz W; Literaturwache [GDR Satz W](GDR_LITERATURWACHE_SATZ_W.pdf) (Nachtrag 242). $W=GF(p)^n$, $q=p^n$ ungerade. Eine Funktion heißt **höchstens 2-zu-1**, wenn jeder Wert höchstens zwei Urbilder hat. Für planares $f$ heißt das (Kölsch–Polujan, Prop. 6.1): genau ein Wert hat ein Urbild (der **Einzelpunkt** $x_0$), $(q-1)/2$ Werte haben zwei. **Punktsymmetrisch** heißt $f(a+x)=f(a-x)$ für ein $a$; dann ist $a=x_0$ (Lemma 0 in Nachtrag 244).

**(S)** *Ist $f:W\to W$ planar und höchstens 2-zu-1, so ist $f$ punktsymmetrisch.*

Für den DO-Fall: $Q$ planar und homogen quadratisch, $B(x,y)=Q(x+y)-Q(x)-Q(y)$ (symmetrisch, biadditiv, $B(x,y)=0\Rightarrow x=0$ oder $y=0$), $Q(x)=B(x,x)/2$, $L_c=B(\cdot,c)$, $S=\{L_c:c\in W\}$. Weiter $C(Q)=\{M\text{ additiv}: Q+M\text{ höchstens 2-zu-1}\}$. **Satz W:** $C(Q)=S$. Für $Q$ ist (S) in der EA-Klasse gleichwertig mit Satz W (Satz C (c) in Nachtrag 244).

---

## Teil 1 · Ergebnis und Urteil

1. **(S) nicht entschieden, kein Gegenbeispiel.** Ich habe keine planare 2-zu-1-Funktion gefunden, die nicht punktsymmetrisch ist. Einen Beweis von (S) habe ich nicht, auch nicht von Satz W allgemein.
2. **(S) ist eine Segre-Frage für Ovale, die Untergruppen sind (Satz O, Handbeweis).** In der Ebene $\Pi_f$ einer planaren Funktion (Geraden $x=c$ und $y=f(x-a)+b$) wirkt $H=W\times W$ regulär durch Verschiebungen. Für additives $M$ gilt: $f-M$ ist höchstens 2-zu-1 genau dann, wenn die Untergruppe $\mathrm{Graph}(M)\le H$ zusammen mit $(\infty)$ ein **Oval** von $\Pi_f$ ist. Also heißt (S): Ist die Untergruppe $W\times\{0\}$ ein Oval, dann ist $f$ punktsymmetrisch. Satz W heißt: In der kommutativen Halbkörperebene von $Q$ sind die Untergruppen-Ovale am Punkt $(\infty)$ genau die $q$ Bilder des Standard-Ovals unter Scherungen. Gleichwertig in der Halbkörperebene $\Pi_S$ (Geraden $y=B(x,m)+b$): **$Q+M$ ist höchstens 2-zu-1 ⇔ $\mathrm{Graph}(Q+M)\cup\{(\infty)\}$ ist ein Oval.**
3. **Satz W gilt, wenn $\Pi_S$ desarguessch ist (Satz W$_D$, Handbeweis aus Segre).** Ist der Präsemikörper $(W,B)$ isotop zu $GF(q)$, so ist nach Segre jedes Oval von $\Pi_S\cong PG(2,q)$ ein Kegelschnitt. Ein Kegelschnitt durch $(\infty)$ mit Tangente $\ell_\infty$ hat die Form $Y=aX^2+bX+c$. Additivität von $M$ lässt nur $M=L_c$ übrig. **Folgerungen:**
   - Satz W für **jede** planare DO-Funktion auf $GF(p)^2$ (Halbkörper der Ordnung $p^2$ sind Körper, Literatur).
   - Satz W für jedes $Q$, das linear äquivalent zu $x^2$ ist, in **jeder** ungeraden Ordnung.
   - **(S) gilt für jede planare Funktion, die EA-äquivalent zu $x^2$ ist, für alle ungeraden $q$.** Damit sind alle früheren Satz-W-Rechnungen der Ordnung 9, 25, 49 und $x^2$ über $GF(27),\dots,GF(625)$ Folgen eines Satzes.
4. **Elementarer Teil ohne Segre (Satz K, Handbeweis).** Für $T=-2M$ zerlegen die Kerne $U_z=\ker(T-L_z)$ den Raum $W\setminus\{0\}$ in Teilräume. Die Paare von $Q+M$ mit Differenz in $U_z$ haben alle die Mitte $z/2$. Dual gehören die Komponenten $\langle b,Q+M\rangle$ mit $b$ in einem Teilraum $K_z\subseteq W^\vee$ der gleichen Dimension alle zum Zentrum $z/2$. Ist $Q+M$ höchstens 2-zu-1 und $M\notin S$, so ist die Zahl der Teilpaare, deren Nebenklassen $z+U_z$ sich treffen, gleich der Zahl der Teile (bis auf 1). Daraus folgt: **Die Kernzerlegung ist keine Spreizung.** Für $n=2$ ist das schon Satz W, ohne Segre.
5. **Rechnung: Satz W für weitere nicht desarguessche Halbkörper** (`wsuche.c`, neu geschrieben, Normierung $M(e_0)=0$ statt der Skalierungssymmetrie von `csuche.c`; vollständig über alle additiven $M$; der einzige Fund ist $M=0$):
   - verdrehte Albert-Körper $x^{p^k+1}$: $GF(3^3)$, $GF(3^5)$ ($k=1,2$), $GF(5^3)$, **$GF(3^6)$ ($x^{10}$), $GF(5^5)$, $GF(11^3)$, $GF(13^3)$, $GF(17^3)$, $GF(19^3)$**;
   - Dickson-Halbkörper $GF(p^m)^2$: Ordnung 81, **625, 729, 2401**;
   - **Ganley- und Cohen–Ganley-Tafel, Ordnung 729** (§8).

   Die Ordnung 729 ist damit für vier nicht desarguessche Tafeln gerechnet. Nach den Idealisator-Invarianten (§7) liegen sie in mindestens drei Isotopieklassen (Albert, Ganley, Dickson/Cohen–Ganley). Gegenprobe mit `csuche.c` (andere Symmetrie): $GF(11^3)$, $GF(13^3)$, gleiches $\lvert C\rvert$. **Kein gerechneter nicht desarguesscher Halbkörper verletzt Satz W.**
6. **(S) für alle planaren Funktionen kleiner Ordnung per SAT:** $q=5,7,9,11,13$ unerfüllbar, mit Positiv- und Negativkontrolle. Das bestätigt unabhängig die Aufzählung $q\le9$ aus Nachtrag 244. Ab $q=25$ findet der Löser in 10 min nicht einmal eine planare Funktion. Die Ordnungen 25 und 27 sind damit nicht erfasst; planare Funktionen dieser Ordnungen sind außerhalb von DO und Monomen nicht klassifiziert (Literatur, §7).
7. **Urteil.** Der DO-Fall ist ein Segre-Satz für eine eng umrissene Klasse von Ovalen in kommutativen Halbkörperebenen. Im desarguesschen Fall ist er bewiesen. In den nicht desarguesschen Fällen ist er bis Ordnung 6859 in allen gerechneten Halbkörpern wahr. Ein Beweis müsste Segres Tangentenlemma oder seinen Polynombeweis auf nicht assoziative Koordinaten übertragen. Die Kernzerlegung (Satz K) leistet das nur, wenn die Teile groß sind. Der allgemeine Fall (S) ist eine Frage nach unbekannten planaren Funktionen: Alle bekannten erfüllen (S). Das ist eine Einschätzung.

| Aussage | Belegart | Geltung |
|---|---|---|
| **Satz O (Ovalform).** (a) $f$ planar, $M$ additiv: $f-M$ höchstens 2-zu-1 ⇔ $\mathrm{Graph}(M)\cup\{(\infty)\}$ Oval in $\Pi_f$. (b) $Q+M$ höchstens 2-zu-1 ⇔ $\mathrm{Graph}(Q+M)\cup\{(\infty)\}$ Oval in $\Pi_S$. | Handbeweis (C); (b) gerechnet an Zufallsbeispielen (`struktur.py`, Prüfung (O)) | $q$ ungerade |
| **Satz W$_D$.** Ist $(W,B)$ isotop zu $GF(q)$, so gilt $C(Q)=S$. | Handbeweis (C) aus Segre 1955 (Literatur) | $q$ ungerade |
| **Folgerung D1.** Satz W für alle planaren DO-Funktionen auf $GF(p)^2$. | Satz W$_D$ + „Halbkörper der Ordnung $p^2$ sind Körper“ (Literatur, nicht nachgeschlagen) | $n\le2$ |
| **Folgerung D2.** (S) für jede planare Funktion, die EA-äquivalent zu einem $Q$ mit desarguesscher Ebene ist, insbesondere zu $x^2$. | Satz W$_D$ + Satz C (c) (Nachtrag 244, C) | alle ungeraden $q$ |
| **Satz K (Kernzerlegung).** (a) $\{U_z\setminus0\}$ zerlegt $W\setminus0$; Paare mit Differenz in $U_z$ haben Mitte $z/2$. (b) Duale Zerlegung $K_z$ von $W^\vee\setminus0$ mit $\dim K_z=\dim U_z$; Komponenten in $K_z$ symmetrisch um $z/2$. (c) Höchstens 2-zu-1 ⇔ die Mengen $z+(U_z\setminus0)$ sind paarweise disjunkt. (d) Dann treffen sich genau $m-\varepsilon$ Paare $\{z+U_z,z'+U_{z'}\}$ ($m$ Teile, $\varepsilon\in\{0,1\}$), und jedes Paar komplementärer Teile trifft sich. (e) Also ist bei $M\notin S$ die Kernzerlegung keine Spreizung; für $n=2$ folgt Satz W. | Handbeweis (C); (a)–(c) gerechnet an Zufallsbeispielen (`struktur.py`) | $q$ ungerade |
| **Lemma Δ.** Die Kollisionen $\psi(x)=\psi(y)$ ($\psi(d)=d+\sigma(d)$) zerfallen in Dreier $\{x,y\}\to\{y-x,-x\}\to\{x-y,-y\}$; ihre Zahl ist durch 3 teilbar. | Handbeweis (C), gerechnet (`struktur.py`, (D)) | DO |
| **Lemma F (drittes Moment).** Für planares $g$ mit $S_b=\sum_x\zeta^{\langle b,g(x)\rangle}$ gilt $\sum_{b,b',b+b'\ne0}S_bS_{b'}\overline{S_{b+b'}}=q^2\sum_v m_v(m_v-1)(m_v-2)\ge0$; Gleichheit mit 0 ⇔ höchstens 2-zu-1. | Handbeweis (C), gerechnet $q\le27$ (`struktur.py`, (F)) | $f$ planar |
| **Satz W, nicht desarguessche Fälle** (Liste in Punkt 5) | Rechnung, vollständig, je ein Verfahren (`wsuche`); 1331, 2197 auch mit `csuche`; Ganley 729 zusätzlich in 729 Teilläufen | gerechnete $Q$ |
| Ganley-Tafel nicht isotop zu Albert, Dickson, Cohen–Ganley, Körper (Ordnung 729) | Rechnung (Idealisator-Ordnungen, `run_all.sh` E) | Ordnung 729 |
| **(S) für alle planaren $f$**, $q\in\{5,7,9,11,13\}$ | Rechnung (SAT, CaDiCaL über PySAT, ohne Zertifikat) | gerechnete $q$ |
| (S) allgemein; Satz W für nicht desarguessche Halbkörper allgemein | **offen** | |

**Was das Ergebnis nicht ist.** Kein Beweis von (S) und kein Beweis von Satz W für nicht desarguessche Halbkörper. Satz W$_D$ ruht auf Segres Satz und benutzt außer ihm nur die Additivität von $M$. Für die Büschelschranke heißt das: Der quadratische Teil (Satz A) ist jetzt in jeder Translationsebene, deren Halbkörper isotop zu einem Körper ist, unbedingt bewiesen, also am desarguesschen Punkt. Dort folgt die Schranke ohnehin aus Segre. Für nicht desarguessche Ebenen ändert sich nichts außer der gerechneten Reichweite. Die SAT-Rechnung erfasst nur $q\le13$; für $q=25,27$ gibt es keine Aussage über unbekannte planare Funktionen.

---

## Teil 2 · Beweise, Rechnungen, Einordnung

### 1. Satz O: höchstens 2-zu-1 heißt Untergruppen-Oval

**Ebene einer planaren Funktion.** Für planares $f$ hat $\Pi_f$ die Punkte $W^2$ und die Geraden $x=c$ und $[a,b]:\ y=f(x-a)+b$. Projektiv kommen $\ell_\infty$, der Punkt $(\infty)$ der Senkrechten und je ein Fernpunkt $(a)$ für die Klasse $\{[a,b]:b\in W\}$ hinzu. Die Gruppe $H=\{(x,y)\mapsto(x+u,y+v)\}\cong W\times W$ ist eine Kollineationsgruppe, regulär auf den affinen Punkten, mit $(\infty)$ fest.

**Satz O (a).** Sei $M$ additiv. Die Gerade $[a,b]$ trifft $\mathrm{Graph}(M)$ in
$$\#\{x: f(x-a)+b=M(x)\}=\#\{u: (f-M)(u)=M(a)-b\}\qquad(u=x-a).$$
Senkrechte treffen $\mathrm{Graph}(M)$ einmal, $\ell_\infty$ trifft $\mathrm{Graph}(M)\cup\{(\infty)\}$ nur in $(\infty)$. Also ist $\mathrm{Graph}(M)\cup\{(\infty)\}$ ($q+1$ Punkte) genau dann ein Oval, wenn $f-M$ höchstens 2-zu-1 ist. $\mathrm{Graph}(M)$ ist eine Untergruppe von $H$, das Oval ist die Bahn von $(0,0)$ unter ihr, ergänzt um $(\infty)$. $\square$

Mit $M=0$: **(S) heißt, aus „$W\times\{0\}$ ist ein Oval von $\Pi_f$“ folgt „$f$ ist punktsymmetrisch“.** Die Menge $C(f)$ aus Nachtrag 244 ist, bis aufs Vorzeichen, die Menge der additiven $M$, deren Graph ein Oval ist. Satz C dort sagt, welche davon punktsymmetrische $f-M$ geben.

**Satz O (b), DO-Fall.** Für $f=Q$ geht $\Pi_Q$ durch $(x,y)\mapsto(x,y-Q(x))$ in die Halbkörperebene $\Pi_S$ über, mit den Geraden $y=B(x,m)+b$ und $x=c$: Es ist $Q(x-a)+b-Q(x)=-B(x,a)+Q(a)+b$. Direkt: Die Gerade $y=B(x,m)+b$ trifft $\mathrm{Graph}(Q+M)$ in $\#\{x:(Q+M-L_m)(x)=b\}$ Punkten. Wegen $(Q+M)(x-m)=Q(x)-B(x,m)+M(x)+\mathrm{const}$ ist $Q+M-L_m$ eine Verschiebung von $Q+M$ plus Konstante. Also gilt: **$Q+M$ ist höchstens 2-zu-1 ⇔ $\mathrm{Graph}(Q+M)\cup\{(\infty)\}$ ist ein Oval von $\Pi_S$.** Insbesondere ist $C(Q)$ eine Vereinigung von Nebenklassen von $S$. $\square$

Die Ovale $O_M=\mathrm{Graph}(Q+M)\cup\{(\infty)\}$ sind Bahnen der Gruppen $G_M=\{\tau_t:(x,y)\mapsto(x+t,\ y+B(x,t)+Q(t)+M(t))\}$. Das sind Kollineationen von $\Pi_S$ (Verschiebung mal Scherung), $G_M\cong(W,+)$. Satz W fragt also, welche Komplemente $G_M$ der Elationsgruppe $\{(x,y)\mapsto(x,y+v)\}$ in $H$ eine Bahn haben, die ein Oval ist. Das ist die Sprache der Elationsschichten (Fable, Satz E und Satz H, Nr. 368).

### 2. Satz W$_D$: der desarguessche Fall aus Segre

**Satz W$_D$.** Es gebe additive Bijektionen $\alpha,\beta,\gamma:W\to GF(q)$ mit $\gamma(B(x,y))=\alpha(x)\beta(y)$. Dann ist $C(Q)=S$.

*Beweis.* $\Phi(x,y)=(\alpha(x),\gamma(y))$ bildet die Gerade $y=B(x,m)+b$ auf $Y=\beta(m)X+\gamma(b)$ ab und Senkrechte auf Senkrechte. Weil $\beta$ und $\gamma$ bijektiv sind, ist $\Phi$ ein Isomorphismus $\Pi_S\to AG(2,q)$. Er setzt sich zu $PG(2,q)$ fort, mit $(\infty)\mapsto(0{:}1{:}0)$. Sei $M\in C(Q)$. Nach Satz O (b) ist $\Phi(O_M)$ ein Oval von $PG(2,q)$, nach Segre (1955, $q$ ungerade) also ein Kegelschnitt $F(X,Y,Z)=0$.

- **Form des Kegelschnitts.** Er enthält $(0{:}1{:}0)$, also fehlt $Y^2$. Seine Tangente dort ist $\ell_\infty:Z=0$, denn $\ell_\infty$ trifft $\Phi(O_M)$ nur in $(0{:}1{:}0)$. Die Tangente in $(0{:}1{:}0)$ ist $F_X X+F_Z Z=0$, mit den Koeffizienten von $XY$ und $YZ$. Also fehlt $XY$, und $YZ$ kommt vor. Affin bleibt $Y=aX^2+bX+c$ mit $a\ne0$ (nicht ausgeartet). Somit ist $\gamma\circ(Q+M)\circ\alpha^{-1}(X)=aX^2+bX+c$.
- **Vergleich mit $M=0$.** $Q$ selbst ist gerade und planar, also höchstens 2-zu-1 (Lemma 0), und $\gamma Q\alpha^{-1}(X)=a_0X^2+b_0X+c_0$. Aus $Q(0)=0$ folgt $c_0=0$; weil $\gamma Q\alpha^{-1}$ gerade ist, folgt $b_0=0$.
- **Additivität.** Die Differenz $\gamma M\alpha^{-1}(X)=(a-a_0)X^2+bX+c$ ist additiv. Also ist $c=0$, und $(a-a_0)\cdot2XY=0$ für alle $X,Y$ gibt $a=a_0$.
- **Schluss.** $M(x)=\gamma^{-1}(b\,\alpha(x))=B(x,\beta^{-1}(b))=L_{\beta^{-1}(b)}(x)$.

„$\supseteq$“: $Q+L_c=Q(\cdot+c)-Q(c)$ ist punktsymmetrisch und planar, also höchstens 2-zu-1. $\square$

**Folgerungen.** (D1) Jeder Halbkörper der Ordnung $p^2$ ist ein Körper (klassisch; nach Menichetti 1977 sind die Halbkörper der Ordnung $p^3$ Körper oder verdrehte Körper; beides aus der Literatur, nicht nachgeschlagen). Also gilt Satz W für jede planare DO-Funktion auf $GF(p)^2$. Das deckt die Rechnungen „alle 144 / 4800 / 42 336 planaren DO-$Q$ der Ordnung 9 / 25 / 49“ aus Nachtrag 241. (D2) Ist $Q=A_1\circ x^2\circ A_2$ ($A_i$ linear bijektiv), so ist $(W,B)$ isotop zu $GF(q)$. Nach Satz C (c) gilt dann (S) für jede planare Funktion, die EA-äquivalent zu $Q$ ist. (D3) Satz W$_D$ benutzt von $Q$ nur die Isotopie. Er greift nicht für die verdrehten Körper (ab Ordnung 27), Dickson (ab 81) und alle anderen nicht desarguesschen kommutativen Halbkörper.

**Warum Segre nicht weiterträgt.** Segres Tangentenlemma benutzt, dass das Produkt aller Elemente von $GF(q)^*$ gleich $-1$ ist, also die assoziative Multiplikation der Koordinaten. In $\Pi_S$ sind die Steigungen Elemente eines nicht assoziativen Präsemikörpers. Den Teilebenen-Ansatz (Desarguessche Teilebene über dem Zentrum $F$) habe ich geprüft. Er braucht $M(F)\subseteq F$ und gibt dann nur $M|_F=L_c|_F$; die Bilder der Teilebene unter Verschiebung und Scherung bringen nur $M+L_c$ statt $M$ (§6).

### 3. Satz K: die Kernzerlegung (elementar, ohne Segre)

Sei $T=-2M$. Für $d\ne0$ sei $\sigma(d)$ das eindeutige $z$ mit $B(z,d)=T(d)$ ($L_d$ ist bijektiv). Es ist $\sigma(\lambda d)=\sigma(d)$ für $\lambda\in GF(p)^*$.

**(a) Paare.** $(Q+M)(x)-(Q+M)(y)=\tfrac12B(x+y,x-y)+M(x-y)=\tfrac12\big(B(x+y,d)-T(d)\big)$ mit $d=x-y$. Also gilt $(Q+M)(x)=(Q+M)(y)$, $x\ne y$, genau dann, wenn $x+y=\sigma(x-y)$; die Mitte ist $\sigma(d)/2$. Die Faser $\sigma^{-1}(z)\cup\{0\}=\{d:B(z,d)=T(d)\}=\ker(T-L_z)=:U_z$ ist ein Teilraum. Die $U_z\setminus0$ ($U_z\ne0$, die **Teile**) zerlegen $W\setminus0$.

**(b) Dual.** Sei $\langle\cdot,\cdot\rangle$ eine nicht ausgeartete Paarung und $K_z=\ker(T-L_z)^\top\subseteq W^\vee$; dann ist $\dim K_z=\dim U_z$ (Rang). Für $b\in K_z$ gilt $\langle b,Tx\rangle=\langle b,B(z,x)\rangle$, also
$$\langle b,(Q+M)(x)\rangle=\langle b,\,Q(x)-\tfrac12B(z,x)\rangle=\langle b,\,Q(x-z/2)-Q(z/2)\rangle:$$
Die Komponente ist symmetrisch um $z/2$. Für $b\ne0$ ist $z\mapsto L_z^\top b$ bijektiv, denn die Komponente $\langle b,Q\rangle$ ist eine nicht ausgeartete quadratische Form (planar ⇒ bent). Also zerlegen die $K_z\setminus0$ den Raum $W^\vee\setminus0$. Satz W heißt: **alle Komponenten haben dasselbe Zentrum.**

**(c) Kriterium.** Mit $\psi(d)=d+\sigma(d)$ ist $2x$ für jedes Paar $\{x,y\}$ mit $d=x-y$ gleich $\psi(d)$. Also ist $Q+M$ genau dann höchstens 2-zu-1, wenn $\psi$ auf $W\setminus0$ injektiv ist. Auf $U_z\setminus0$ ist $\psi$ die Verschiebung um $z$. Das Kriterium lautet also: **die punktierten Nebenklassen $A_z^*=z+(U_z\setminus0)$ sind paarweise disjunkt.** Sie überdecken dann $W$ ohne einen Punkt $y_0$.

**(d) Treffpaare.** Für zwei Teile $z\ne z'$ ist $U_z\cap U_{z'}=0$, also treffen sich $A_z=z+U_z$ und $A_{z'}$ in höchstens einem Punkt $y=z+u=z'+u'$. Unter (c) ist $u=0$ oder $u'=0$, nicht beides. Der Treffpunkt ist also Basispunkt genau eines der beiden Teile und liegt im punktierten Teil des anderen. Umgekehrt liegt jeder Basispunkt $z\ne y_0$ in genau einem $A_{z'}^*$ ($z'\ne z$, denn $z\notin A_z^*$). Also ist
$$\#\{\{z,z'\}: A_z\cap A_{z'}\ne\emptyset\}=m-[y_0\text{ ist Basispunkt}]\le m .$$
Sind $U_z,U_{z'}$ komplementär ($U_z\oplus U_{z'}=W$), so treffen sich $A_z$ und $A_{z'}$ immer. Algebraisch: $A_z\cap A_{z'}\ne\emptyset\iff\sigma(z-z')-z\in U_{z'}\iff\sigma(z-z')-z'\in U_z$; dafür wird $B$ symmetrisch gebraucht.

**(e) Folgerung.** Ist $M\notin S$, so gibt es mindestens zwei Teile, nach Zerlegungstheorie sogar $m\ge p+1\ge4$. Wären alle Teile $n/2$-dimensional (eine Spreizung), träfen sich alle $\binom m2>m$ Paare, im Widerspruch zu (d). **Die Kernzerlegung einer Ausnahme $M\notin S$ ist also keine Spreizung.** Für $n=2$ sind die Teile Geraden oder $W$; also gilt Satz W für $n=2$ elementar, ohne Segre. Für $n=3$ bleibt zum Beispiel „eine Ebene und neun Geraden“ oder „dreizehn Geraden“ ($p=3$). Dort zählt (d) nicht, weil sich zwei Geraden im Raum meist nicht treffen.

**Lemma Δ (Dreier).** Aus $\psi(x)=\psi(y)$, $x\ne y$, folgt $\psi(y-x)=\psi(-x)$ und $\psi(x-y)=\psi(-y)$.

*Beweis.* Sei $a=\sigma(x)$, $b=\sigma(y)$, $a-b=y-x$. Zu zeigen ist $\sigma(y-x)=b-x$, also $T(y-x)=B(b-x,y-x)$. Es ist $T(y-x)=B(b,y)-B(a,x)$ und $B(b-x,y-x)=B(b,y)-B(b,x)-B(x,y)+B(x,x)$. Die Differenz ist $B(b-a+y-x,\,x)=B(0,x)=0$; dabei wird $B(x,y)=B(y,x)$ benutzt. Damit ist $\psi(y-x)=(y-x)+(b-x)=a-x=\psi(-x)$ (wegen $a=b+y-x$ und $\sigma(-x)=\sigma(x)$). Der dritte Teil folgt ebenso. $\square$

Geometrisch: $\psi(x)=\psi(y)$ heißt, $P_0,P_x,P_y$ auf $O_M$ sind kollinear. Die Gruppe $G_M$ verschiebt das Tripel zu $P_{-x},P_0,P_{y-x}$. Die Zahl der Kollisionen ist durch 3 teilbar ($p=3$ eingeschlossen, die Bahn hat stets Länge 3). Gerechnet: `struktur.py`, Prüfung (D).

### 4. Lemma F: das dritte Moment, allgemein für planare Funktionen

Für $g:W\to W$ sei $m_v=\lvert g^{-1}(v)\rvert$ und $S_b=\sum_x\zeta_p^{\langle b,g(x)\rangle}$. Dann ist $\sum_v m_v^3=q^{-2}\sum_{b,c}S_bS_{c-b}\overline{S_c}$. Für planares $g$ ist $\lvert S_b\rvert^2=q$ ($b\ne0$), also $\sum m_v^2=2q-1$ (die Paarzahl-Identität aus dem Auftrag). Die Terme mit $b=0$, $c=0$ oder $c=b$ geben zusammen $4q^3-3q^2$. Mit $\sum m(m-1)(m-2)=\sum m^3-3\sum m^2+2\sum m=\sum m^3-4q+3$ folgt
$$R(g):=\sum_{b,b'\ne0,\ b+b'\ne0}S_bS_{b'}\overline{S_{b+b'}}=q^2\sum_v m_v(m_v-1)(m_v-2).$$
**$g$ ist höchstens 2-zu-1 ⇔ $R(g)=0$.** Für $g=Q+M$ ist $S_b=\eta_b\gamma\,\zeta^{-c_b}$ ($\eta_b=\pm1$, $\gamma$ fest, $c_b=\langle b,Q(m_b)\rangle$ mit dem Zentrum $-m_b$ der Komponente $b$). Satz W heißt dann: $\sum\eta_b\eta_{b'}\eta_{b+b'}\zeta^{c_{b+b'}-c_b-c_{b'}}=0$ erzwingt, dass $b\mapsto c_b$ additiv ist. Die Summe ist reell und nichtnegativ. Eine Abschätzung, die sie für nicht additives $c$ positiv macht, habe ich nicht gefunden. Gerechnet: `struktur.py`, Prüfung (F), $q\le27$.

### 5. Zum allgemeinen Fall (S)

- **Was gilt.** (S) gilt für jede planare Funktion, die EA-äquivalent zu einem DO-$Q$ ist, für das Satz W bekannt ist. Bewiesen ist das für die desarguesschen Fälle (§2), gerechnet für die Fälle in §8 und Nachtrag 244. Für Coulter–Matthews $x^{14}$ (81, 243) und $x^{122}$ (729) ist $C=\{0\}$ gerechnet (Nachtrag 244). Über $GF(p)$ sind alle planaren Funktionen quadratisch (Gluck, Hiramine, Rónyai–Szőnyi), also gilt (S) für $n=1$; die SAT-Rechnung bestätigt das für $p\le13$.
- **Was fehlt.** Ein Gegenbeispiel bräuchte eine planare Funktion, die zu keiner DO-Funktion mit Satz W EA-äquivalent ist. Für $p\ge5$ ist keine nicht-DO-planare Funktion bekannt (Dembowski–Ostrom-Vermutung offen). Für $p=3$ sind die Coulter–Matthews-Monome die einzigen bekannten (Andreoli u. a. 2024). Die sind gerade, und ihre Klassen erfüllen (S), soweit gerechnet.
- **Ovalform als Ansatz.** Nach Satz O (a) ist (S) eine Aussage über ein einzelnes Oval in $\Pi_f$, das eine Untergruppe der regulären Gruppe $H$ ist. Für desarguessches $\Pi_f$ gibt Segre einen Kegelschnitt. Um daraus „punktsymmetrisch“ zu machen, müsste man wissen, wie $H$ in $P\Gamma L(3,q)$ liegt. Skizze für $p\nmid n$: $H$ ist eine abelsche Untergruppe der Ordnung $q^2$ einer Sylowgruppe $U$, die das Zentrum $Z(U)$ (die Elationen mit Zentrum $(\infty)$) enthält. Wegen des Kommutators $(a,b),(a',b')\mapsto ab'-a'b$ ist $H/Z(U)$ eine $GF(q)$-Gerade. Für die Gerade der Verschiebungsgruppe wäre $\ell_\infty$ punktweise fest; für jede der übrigen $q$ Geraden ist $H$ zur Gruppe von $x^2$ konjugiert. Das würde (S) für jedes $f$ mit desarguesschem $\Pi_f$ geben, wenn $p\nmid n$. Den Schritt „Paar $(\Pi_f,H)$ bestimmt $f$ bis auf EA-Äquivalenz“ habe ich nicht ausgeführt. **Skizze, nicht Teil der Ergebnisse.**

### 6. Ansätze, die nicht tragen

- **Teilebenen.** Die desarguessche Teilebene über dem Zentrum $F$ eines Halbkörpers trifft $O_M$ in einem Oval der Teilebene, wenn $M(F)\subseteq F$. Dann gibt Segre $M|_F=L_c|_F$. Bilder der Teilebene unter Verschiebungen und Scherungen ersetzen nur $M$ durch $M+L_c$. Teilebenen $\{(\lambda a,\mu b)\}$ über $F$ geben bei $F$-linearem $M$ nur die schon bekannte Form $(\lambda^2+\lambda\mu)Q(a)$. Kein Zugriff auf $M$ außerhalb von $F$.
- **Potenzsummen (Hermite).** $\psi$ ist genau dann eine Bijektion $W\setminus0\to W\setminus\{y_0\}$, wenn $\sum_{d\ne0}F(\psi(d))=\sum_wF(w)-F(y_0)$ für alle Polynomfunktionen $F$. Grad 1 und 2 geben $\sum_P\sigma(P)=y_0$ und $Q(\sum_P\sigma(P))=\sum_PQ(\sigma(P))$ (Summe über $PG(W)$). Beides ist für konstantes $\sigma$ trivial wahr und erzwingt sonst nichts Sichtbares. Höhere Grade habe ich nicht ausgewertet; im Körperfall ist das Hermites Kriterium für $x+\sum_{i\ge1}m_ix^{p^i-1}$, und dort hilft ohnehin Segre.
- **Zählung (Satz K (d)) allein.** Sie gibt einen Widerspruch nur, wenn viele Teilpaare komplementär sind. Für $p=3$, $n\ge3$ und Teile der Dimension 1 erwartet man bei zufälliger Lage etwa $q/2$ Treffpaare bei $m\approx q/2$ Teilen. Die Zählung trennt dann nicht.
- **Ebenen-Lemma.** Liegen für eine Ebene $\pi\subseteq W$ alle $\sigma(d)$, $d\in\pi\setminus0$, in einer Nebenklasse $z_0+\pi$, dann ist $\sigma$ auf $\pi$ konstant (Beweis wie Satz K (e) für $n=2$). Solche Ebenen kann ich nicht erzwingen.
- **SAT für $q=25$.** Die volle Kodierung (planar, 2-zu-1, nicht gerade, mit Symmetriebrechung durch $GL(W)\times GL(W)$) hat 17 000 Variablen und 213 000 Klauseln. Schon die Positivkontrolle (eine planare Funktion finden) lief 10 min ohne Ergebnis. Kein Befund für 25 und 27.

### 7. Literatur

- B. Segre, *Ovals in a finite projective plane*, Canad. J. Math. 7 (1955) 414–416: jedes Oval von $PG(2,q)$, $q$ ungerade, ist ein Kegelschnitt (Standardsatz, aus dem Gedächtnis).
- G. Menichetti (1977): Halbkörper der Ordnung $p^3$ (Körper oder verdrehte Körper); „Halbkörper der Ordnung $p^2$ sind Körper“ (Dickson). Aus dem Gedächtnis, nicht nachgeschlagen.
- L. Kölsch, A. Polujan, Combinatorica 44 (2024), Prop. 6.1, 6.3 (wie Nachtrag 242).
- C. Andreoli u. a., arXiv:2407.03170 (2024): bekannte planare Funktionen in Charakteristik 3; Davidova–Kaleyski (WCC 2022): DO-planare Polynome mit Primkörperkoeffizienten über $GF(3^n)$, $n\le7$, rechnerisch klassifiziert; Coulter–Henderson: planare DO über $GF(p^2)$, $GF(p^3)$. Laut Websuche (24.12.) ist **keine vollständige Klassifikation aller planaren Funktionen der Ordnung 27** bekannt. Quellen nur über Suchergebnis und Abstract, nicht gelesen.
- Halbkörper-Bauarten (Dickson, Ganley, Cohen–Ganley) aus dem Gedächtnis. Jede Tafel ist im Programm auf Kommutativität, Biadditivität und Planarität ($x\mapsto B(x,d)$ bijektiv) geprüft. Ob die Ganley- und Cohen–Ganley-Tafeln die gleichnamigen Klassen sind, habe ich nicht in der Literatur nachgeprüft. Gerechnet ist eine Isotopie-Invariante, die Ordnungen der Idealisatoren $I_l=\{A:AS\subseteq S\}$ und $I_r=\{A:SA\subseteq S\}$ der Spreizmenge (`run_all.sh`, Teil E). Sie ist (Körper $GF(729)$) $(3^6,3^6)$, (Albert $x^{10}$) $(3^2,3^2)$, (Ganley-Tafel) $(3,3)$, (Cohen–Ganley-Tafel) $(3,3^3)$, (Dickson $GF(27)^2$) $(3,3^3)$. Die Ganley-Tafel ist also zu keiner der anderen isotop. Die Cohen–Ganley-Tafel hat dieselben Invarianten wie die Dickson-Tafel; ob die beiden isotop sind, ist nicht geprüft. Die Albert- und Dickson-Tafeln aller übrigen Ordnungen haben $\lvert I_l\rvert=p$, also sind sie keine Körper.

### 8. Rechnungen

**`wsuche.c`** (C, Standardbibliothek und POSIX-Threads):
- **Eingabe.** Präsemikörper als Tafel $B(x,y)$; Bauarten `koerper p n k` ($x^{p^k}y+xy^{p^k}$ über $GF(p^n)$), `dickson p m s`, `ganley r`, `cg r`.
- **Prüfungen.** Prüft Kommutativität, Biadditivität und Planarität.
- **Suche.** Alle additiven $M$ mit $M(e_0)=0$ (eine Nebenklasse von $S$ je Fund, §1), Tiefensuche über $M(e_1),\dots,M(e_{n-1})$. Auf Ebene $i$ werden die Paare der neuen $d=u+je_i$ markiert; eine Kollision bricht ab.
- **Ergebnis.** $\lvert C(Q)\rvert=q\cdot\#\text{Funde}$; Satz W ⇔ einziger Fund $M=0$.
- **Invarianten.** Mit `IDEAL=1` rechnet das Programm nur die Ordnungen der Idealisatoren von $S$ (lineares Gleichungssystem über $GF(p)$ in $A$ und den Koeffizienten von $AL_{e_i}$ bzw. $L_{e_i}A$ in der Basis $L_{e_j}$).
- **Nachprüfung.** Jeder Fund und $Q$ selbst werden durch Faserzählung geprüft, dazu 20 Stichproben $L_c$.
- **Teilläufe.** `TEIL=i/K` geht nur über die Ebene-1-Werte $m\equiv i\pmod K$.

**`sat_s.py`** (PySAT, CaDiCaL 1.9.5): Kodierung in §6. Positivkontrolle `kontrolle` (ohne „nicht gerade“) ist erfüllbar mit geradem Zeugen. Negativkontrolle `ohneplanar:…` (ohne Planarität) ist erfüllbar mit nicht geradem Zeugen. Die Fälle $q=5,7,11,13$ ($n=1$, Partner $\lambda e_1$, $\lambda=2,\dots,p-2$) und $q=9$ (Partner unabhängig) sind unerfüllbar.

**`struktur.py`** prüft an Zufallsbeispielen (Seed 1) Satz O (b), Satz K (a)–(c), die Dimensionsgleichheit in (b), Lemma Δ und Lemma F. Beispiele: Körper 9, 25, 27; Albert 27, 125; Dickson 81. Ergebnis 0 Fehler.

**Ergebnisse Satz W** (`output.txt`, `lang_output.txt`):

| $q$ | Halbkörper | desarguessch | Funde | $\lvert C(Q)\rvert$ | Satz W | Laufzeit (4 Kerne) |
|---|---|---|---|---|---|---|
| 27, 243, 81, 25 | Körper | ja | 1 | $q$ | gilt | < 1 s |
| 27 | Albert $x^4$ | nein | 1 | 27 | gilt | < 1 s |
| 243 | Albert $x^4$, $x^{10}$ | nein | 1 | 243 | gilt | je 2 s |
| 81 | Dickson $GF(9)^2$ | nein | 1 | 81 | gilt | < 1 s |
| 125 | Albert $x^6$ | nein | 1 | 125 | gilt | < 1 s |
| 625 | Dickson $GF(25)^2$ | nein | 1 | 625 | gilt | 1 s |
| 1331 | Albert $x^{12}$ | nein | 1 | 1331 | gilt | < 1 s |
| 2197 | Albert $x^{14}$ | nein | 1 | 2197 | gilt | 1 s |
| 2401 | Dickson $GF(49)^2$ | nein | 1 | 2401 | gilt | 1 s |
| 4913 | Albert $x^{18}$ | nein | 1 | 4913 | gilt | 4 s |
| 6859 | Albert $x^{20}$ | nein | 1 | 6859 | gilt | 7 s |
| 729 | Albert $x^{10}$ ($k=2$) | nein | 1 | 729 | gilt | 1128 s, $6{,}0\cdot10^{10}$ Knoten |
| 729 | Ganley-Tafel | nein | 1 | 729 | gilt | 1270 s, $6{,}0\cdot10^{10}$ Knoten |
| 729 | Cohen–Ganley-Tafel | nein | 1 | 729 | gilt | 1151 s, $6{,}0\cdot10^{10}$ Knoten |
| 729 | Dickson $GF(27)^2$ | nein | 1 | 729 | gilt | 1019 s, $6{,}0\cdot10^{10}$ Knoten |
| 3125 | Albert $x^6$ | nein | 1 | 3125 | gilt | 1073 s, $1{,}3\cdot10^{10}$ Knoten |

Gegenprobe mit `csuche.c` aus Nachtrag 244 (Skalierungssymmetrie, ohne Normierung): $x^{12}$ über $GF(11^3)$ und $x^{14}$ über $GF(13^3)$ ergeben $\lvert C\rvert=q$, alle punktsymmetrisch, Fehler 0. Die übrigen Fälle bis 625 wurden dort schon mit `csuche` gerechnet, mit gleichem Ergebnis.

**Reproduktion.**
```sh
cd scripts/fernziel/staerke5_s && sha256sum -c SHA256SUMS && ./run_all.sh | diff -u output.txt - && ./lauf_lang.sh | diff -u lang_output.txt -
```
`run_all.sh` → `output.txt` (etwa 1 min). `lauf_lang.sh` → `lang_output.txt` (die Fälle über 10 min, je Einzelrechnung unter 1 h). Erwartet ist überall „Fehler 0“ und „Satz W: gilt“. `sat_s.py` braucht `pip install python-sat`.

**Laufnotiz.**
- **Hardware.** Container mit 4 Kernen, `gcc -O2`, PySAT 1.9.dev27 mit CaDiCaL 1.9.5. `run_all.sh` lief in der Endfassung dreimal mit Exit 0 (je etwa 45 s), die Ausgaben waren bytegleich.
- **Langläufe.** Die Zeilen der Ordnungen 729 und 3125 stammen aus Einzelläufen der Fälle von `lauf_lang.sh`, mit der eingecheckten Fassung von `wsuche.c` und 4 Threads (Wandzeit 17–22 min je Fall). `lang_output.txt` setzt deren stdout in der Reihenfolge von `lauf_lang.sh` zusammen. `lauf_lang.sh` als Ganzes (etwa 1,5 h) habe ich nicht laufen lassen.
- **Ganley 729, zweite Aufteilung.** Dasselbe Verfahren, zusätzlich gerechnet in 729 Teilläufen (`TEIL=i/729`, je 1 Thread, je höchstens 8,2 s, zusammen 4372 s): 728 ohne Fund, einer mit dem Fund $M=0$. Die Summe der Knoten (60 050 327 427) ist gleich der des Volllaufs.
- **Verworfene Läufe.**
  - Eine frühere Fassung zählte „Knoten je Ebene“ mit einem gemeinsamen Atomzähler und war mit 4 Threads etwa dreimal langsamer. Ganley und Cohen–Ganley 729 brachen damit an der Zeitgrenze von 55 min ab; der Ganley-Lauf lief dabei versehentlich doppelt. Einen Dickson-729-Lauf mit dieser Fassung habe ich nach 1 min abgebrochen. Keiner dieser Läufe ist verwertet.
  - Ältere Fassungen gaben für Albert 729 (1892 s) und $GF(5^5)$ (1337 s) dasselbe Ergebnis und dieselben Knotenzahlen.
- **Behobener Fehler.** Ein Feld `jm[16]` war für $p\ge17$ zu klein: Bei $p=17$ wurde über das Feldende geschrieben, $p=19$ stürzte ab. Nach der Korrektur auf `jm[64]` (mit Abbruch bei $p>61$) ist $GF(17^3)$ in `run_all.sh` neu gelaufen, mit gleicher Ausgabe.
- **SAT.** Je Fall unter 10 s für $q\le13$. Für $q=25$ fand der Löser nach 10 min auch in der Positivkontrolle keine Lösung (§6); dieser Lauf ist nicht in `run_all.sh`.

**Was die Rechnung nicht prüft.**
- Die Handbeweise (Satz O, W$_D$, K, Lemma Δ, F); Segres Satz und die Isotopie-Fakten (Literatur).
- Halbkörper außerhalb der Liste, insbesondere kommutative Halbkörper der Ordnung $3^7$ und höher und weitere Klassen der Ordnung 729 aus der Literatur (zum Beispiel Budaghyan–Helleseth, Zha–Kyureghyan–Wang, Coulter–Henderson–Kosick; aus dem Gedächtnis, nicht geprüft, ob sie zu einer gerechneten Tafel isotop sind).
- Planare Funktionen der Ordnung $\ge25$, die zu keiner der gerechneten EA-äquivalent sind.
- Die SAT-Unerfüllbarkeit ist nicht zertifiziert (kein DRAT-Beweis).

---

## Teil 3 · Was sich ergibt (Vorschläge, nicht ausgeführt)

1. **Gegenlese** von Satz O, Satz W$_D$ (insbesondere Kegelschnittform und Additivitätsschluss) und Satz K durch eine andere Modellfamilie.
2. **Satz W$_D$ in die Büschel-Reduktion einbauen.** Satz A gilt ohne Rechnung in jeder Ebene, deren Halbkörper isotop zu einem Körper ist. Für Nachtrag 241 heißt das: Die Rechnungen „Satz W, Ordnung 9, 25, 49“ sind jetzt Handbeweise mit Segre.
3. **Segre für Untergruppen-Ovale in verdrehten Körperebenen.** Kleinster offener Fall mit Beweisaussicht: $n=3$, $Q=x^{p+1}$ über $GF(p^3)$. Dort ist Satz K (Teile: eine Ebene und Geraden, oder nur Geraden) die einzige elementare Handhabe. Gesucht ist eine Zählung von Treffpaaren für Geraden im $AG(3,p)$, die die Algebra von $\sigma$ benutzt.
4. **(S) für $q=25,27$** braucht eine bessere Suche als SAT. Ein Ansatz ist die Starter-Zerlegung: erst die Paarung (keine Spiegelung), dann die Werte.
5. **Skizze §5** (desarguessches $\Pi_f$, $p\nmid n$) ausarbeiten: Dann gälte (S) für jede planare Funktion mit desarguesscher Ebene.

## Credit

Satz R, Lemma Z, Satz C, Vermutung (S): Opus (Nachtrag 244). Satz PL, Satz A, Satz W (Rechnung): Opus (Nachtrag 241). Elationsschichten (Satz E, H): Fable (Nr. 368). Ovale in $PG(2,q)$: Segre; Halbkörper-Klassifikationen: Dickson, Menichetti; planare Funktionen: Kölsch–Polujan, Andreoli u. a., Coulter–Henderson, Davidova–Kaleyski, Gluck, Hiramine, Rónyai–Szőnyi (Literatur). Hier neu für das Repo (Opus): Satz O (Untergruppen-Ovale; (S) und Satz W als Segre-Fragen), Satz W$_D$ mit den Folgerungen D1, D2, Satz K (Kernzerlegung, duale Zerlegung, Treffpaare, keine Spreizung, $n=2$ elementar), Lemma Δ, Lemma F, die Programme `wsuche.c`, `sat_s.py`, `struktur.py` und die Rechnungen bis Ordnung 6859 und die Idealisator-Invarianten.

## HANDOVER

```text
branch: claude/tender-volta-0r9vk7 (von main a66329b)
commit: siehe PR
target: Vermutung (S) (planar und hoechstens 2-zu-1 => punktsymmetrisch) und Satz W (C(Q) = S); Theorie und Modellrechnung, kein Suchlauf
ergebnis: (S) nicht entschieden, kein Gegenbeispiel.
  Satz O: f - M hoechstens 2-zu-1 <=> Graph(M) u {(inf)} Oval in Pi_f; DO: Q + M 2-zu-1 <=> Graph(Q + M) u {(inf)} Oval in Pi_S.
  Satz W_D: Halbkoerper isotop zu GF(q) => C(Q) = S (Segre); also Satz W fuer q = p^2 und fuer Q ~ x^2, (S) fuer EA-Klasse von x^2.
  Satz K: Kerne U_z = ker(-2M - L_z) zerlegen W; M nicht in S => keine Spreizung; n = 2 ohne Segre. Lemma Delta, Lemma F (drittes Moment).
  Rechnung: Satz W fuer Albert 27..6859 (u. a. 729, 3125), Dickson 81, 625, 729, 2401, Ganley- und Cohen-Ganley-Tafel 729;
  (S) fuer alle planaren f, q in {5,7,9,11,13} (SAT); Idealisatoren: Ganley 729 nicht isotop zu Albert/Dickson/CG.
live_record: keiner
run_log (letzte 3, unveraendert): GDR-SATZ-W | LEMMA-Z-GROSSCODE | STAERKE5-DO-PARABELN
gate_status: verifiers SHA 3/3, test_verifiers 23/23, git diff main -- verifiers/ leer; run_all.sh Exit 0, 27x "Fehler 0",
  dreimal bytegleich (je ~45 s); Langlaeufe 5 Faelle je 17-22 min, 5x "Fehler 0"; Ganley 729 zusaetzlich in 729 Teillaeufen
files: 9 neu (1 Bericht, 8 unter scripts/fernziel/staerke5_s/) / 1 geaendert (docs/ANSAETZE.md, Zeile STAERKE5) / geschuetzte Pfade leer
deviations: THEOREMS, RUN_LOG, STATUS, FERNZIEL laut Auftrag nicht geaendert (weicht von AGENTS.md §2 ab); keine Gegenlese;
  lauf_lang.sh nicht als Ganzes gelaufen, lang_output.txt aus Einzellaeufen derselben Befehle und Fassung;
  q = 25, 27 per SAT ohne Ergebnis (10 min); Ganley/CG mit langsamer Fassung 2x 55 min abgebrochen, nicht verwertet;
  Budget: Rechnung ~4,5 h Wandzeit (Langlaeufe ~1,5 h verwertet, ~2 h Abbrueche und alte Fassungen, Rest Proben)
unverified: Satz O, Satz W_D, Satz K, Lemma Delta, Lemma F (Handbeweis C, nicht gegengelesen); Segre, Dickson, Menichetti (Literatur,
  nicht nachgeschlagen); Skizze §5 (desarguessches Pi_f); Namen der Ganley-/CG-Tafeln; SAT-UNSAT ohne DRAT-Zertifikat
repro: cd scripts/fernziel/staerke5_s && sha256sum -c SHA256SUMS && ./run_all.sh | cmp - output.txt && ./lauf_lang.sh | cmp - lang_output.txt
  output.txt a5af3e8e23386409ef3196a15198294e1820e02109fb7672a5f028bc671a34f6
  lang_output.txt e6f80bd6e6cae165390872e5b21ef8a6ceee3f24bbc8a6943b3c89074337419f
decision_question: (A) Gegenlese Satz O, W_D, K (Vorhersage: haelt; deckt Satz W fuer alle q = p^2 und x^2);
  (B) Satz W fuer x^(p+1) ueber GF(p^3) per Satz K beweisen (Formel C(x^(p+1)) = S; gerechnet p = 3..19, |C| = q);
  (C) (S) fuer q = 25, 27 mit Starter-Zerlegung statt SAT (Vorhersage: kein Gegenbeispiel; Tabellenwert SAT q <= 13 UNSAT)
```
