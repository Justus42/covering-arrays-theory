# Stärke 5: Sind die Parabeln am Translationspunkt quadratisch? Durchmesser-Kriterium, eine Vermutung (S) statt zwei, C(f) für alle bekannten planaren Funktionen bis Ordnung 243 und für Coulter–Matthews 729

24.12.2026 · STAERKE5-DO-PARABELN · Opus (Claude Code) · Basis `befa2ff` (main nach Merge #732) · Handbeweise **nicht gegengelesen (C)**, Rechnungen mit Befehl in §8.

Bezug: [Büschelschranke](STAERKE5_BUESCHEL_OPUS.md) (Opus, Nachtrag 241) mit Satz PL, Satz W, Satz A, Reduktion, Befund CM, C-Kriterium; Begriffe ($W$, $\Phi$, $\varphi_k$, $T$, $C(f)$, DO, quadratisch) wie dort. $q=p^n$ ist ungerade. „Parabel“ heißt hier stets: $f:W\to W$ mit $f(0)=0$, $f(x)\ne0$ für $x\ne0$ und $f-\varphi_k$ höchstens 2-zu-1 für alle $\varphi_k\in\Phi$ (also $f\in T$); jede Parabel am Translationspunkt ist nach Translation und Abzug einer additiven Abbildung von dieser Form.

---

## Teil 1 · Ergebnis und Urteil

1. **Frage nicht entschieden, kein Gegenbeispiel.** Ich kann nicht zeigen, dass jede Parabel am Translationspunkt quadratisch ist. Ich habe auch keine nichtquadratische Parabel und keine nichtquadratische planare Funktion mit $\lvert C(f)\rvert\ge2$ gefunden.
2. **Durchmesser-Kriterium (Satz R, Handbeweis).** Zu jeder Richtung $k$ zerfallen die Sehnen der Richtung $k$ in Paare $\{x,y\}$ mit $f(x)-\varphi_k(x)=f(y)-\varphi_k(y)$. Eine Parabel ist genau dann quadratisch mit $\Phi=\{B_f(\cdot,c)\}$, wenn für jede Richtung die Mittelpunkte der Sehnen dieser Richtung auf **einer** Senkrechten liegen (einem „Durchmesser“, Gerade durch $P$). Gleichwertig: Jede der $q$ Funktionen $g_k=f-\varphi_k$ ist **punktsymmetrisch**, $g_k(w_k-x)=g_k(x)$. Schon zwei symmetrische Richtungen $k,l$ liefern eine Gleichung zweiten Grades: Die Ableitung $x\mapsto f(x+w_k-w_l)-f(x)$ ist affin. Die Richtungen mit Mittelpunkt-Eigenschaft haben paarweise verschiedene Zentren $w_k$, und deren Differenzen liegen im Teilraum $A(f)=\{w:\ x\mapsto f(x+w)-f(x)\text{ affin}\}$. Erzeugen die Differenzen ganz $W$, ist $f$ quadratisch.
3. **Eine Vermutung statt zwei.** Die Reduktion aus Nachtrag 241 brauchte „alle Parabeln quadratisch“ **und** Satz W. Beides folgt aus einer einzigen Aussage über planare Funktionen:
   **(S)** *Jede planare Funktion mit Bildgröße $(q+1)/2$ (gleichwertig: 2-zu-1 bis auf einen Punkt) ist punktsymmetrisch: $g(w-x)=g(x)$ für ein $w$.*
   Für $p=3$ heißt das: Die Fasern sind die Geraden von $AG(n,3)$ durch den Einzelpunkt, jeweils ohne diesen Punkt. Satz W ist (S) für die EA-Klassen quadratischer Funktionen. Unter (S) gilt (Satz R und Satz A): Jede Parabel ist quadratisch, $\Phi$ ist die Spreizmenge eines kommutativen Präsemikörpers, $\lvert T\rvert=\lvert A\rvert-1\le q-1$. Damit gelten Büschelschranke und (PN) am Translationspunkt. Die Umkehrung „gerade planare Funktionen sind 2-zu-1“ steht in der Literatur (Kölsch–Polujan 2023, Prop. 6.3; Weng–Zeng 2012 für DO). **(S) selbst fand die Literaturwache weder als Satz noch als Vermutung noch als Gegenbeispiel.**
4. **Das C-Kriterium allgemein (Satz C, Handbeweis).** Für jede planare Funktion $f$ ist die Menge $C_{\rm sym}(f)$ der $M\in C(f)$ mit $f+M$ punktsymmetrisch entweder leer oder eine Nebenklasse der Größe $\lvert A(f)\rvert=p^{\dim A(f)}$. (S) für die EA-Klasse von $f$ ist gleichwertig mit $C(f)=C_{\rm sym}(f)$. Folgerung N: **Eine nichtquadratische Parabel braucht mindestens $q-q/p$ Gegenbeispiele zu (S) in ihrer eigenen Klasse $f+\{\text{additiv}\}$.** Grund: Höchstens $\lvert A(f)\rvert\le q/p$ der $q$ Richtungen sind symmetrisch.
5. **Rechnung: $C(f)=C_{\rm sym}(f)$ in allen gerechneten Fällen** (`csuche.c`, vollständige Suche über alle additiven $M$, jedes Element einzeln nachgeprüft):
   - **Ordnung 81:** alle CCZ-Klassen planarer Funktionen nach der Tabelle von Andreoli u. a. ($x^2$, Dickson $x^{36}+2x^{10}+2x^4$, Coulter–Matthews $x^{14}$). Je zwei Verfahren.
   - **Ordnung 243:** alle acht CCZ-Klassen der Tabelle ($x^2,x^4,x^{10},x^{14},x^{10}\pm x^6-x^2,x^{90}+x^2,x^{162}+x^{108}+2x^{84}+x^2$).
   - **Ordnung 729:** Coulter–Matthews $x^{122}$.
   - **Kleine Ordnungen:** alle planaren Funktionen der Ordnung $\le9$, vollständig aufgezählt (Ordnung 9: 11 664 mit $f(0)=0$, alle DO; davon 1296 2-zu-1, alle punktsymmetrisch). Dazu Körper und Albert-Zwillingskörper der Ordnung 25, 49, 125, 343, 625.
   - **Befund:** Die DO-Klassen haben $\lvert C\rvert=q$ und $C=\{B_Q(\cdot,c)\}$ (Satz W). Die Coulter–Matthews-Funktionen haben $\lvert C\rvert=\lvert A\rvert=1$. Bis auf EA-Äquivalenz gibt es in diesen Ordnungen keine weitere bekannte nichtquadratische planare Funktion. Also ist **keine bekannte nichtquadratische planare Funktion der Ordnung $\le729$ in irgendeiner EA-Variante Parabel einer Translationsebene** (eine Parabel braucht $\lvert C\rvert\ge q$). (S) gilt für jede Funktion, die zu einer bekannten planaren Funktion der Ordnung 25, 27, 49, 81 oder 243 oder zu Coulter–Matthews 729 EA-äquivalent ist (25, 49: Satz W für alle DO-Funktionen aus Nachtrag 241). Für planare Funktionen fällt CCZ- mit EA-Äquivalenz zusammen (Kyureghyan–Pott, Literatur, nicht gelesen), also reicht je Klasse ein Vertreter.
6. **Urteil.** Die Verträglichkeit mit allen $q$ Komponenten gibt genau dann eine Gleichung zweiten Grades, wenn die Sehnenmittelpunkte auf Durchmessern liegen. Ohne diese Eigenschaft sehe ich keine Gleichung. $\lvert C(f)\rvert\ge2$ allein zwingt nichts, solange die Elemente von $C(f)$ nicht symmetrisch sind. Die Frage ist damit eine Segre-Frage ohne Gruppe: Enea–Korchmáros (1997) zeigen „Parabel ⇒ quadratisch“ nur unter einer 2-fach transitiven Gruppe. Der nächste Schritt ist (S), zuerst für $p=3$ in der Geradenform. Das ist eine Einschätzung.

| Aussage | Belegart | Geltung |
|---|---|---|
| **Satz R (Durchmesser).** Für eine Parabel $f$ sind gleichwertig: (i) alle $g_k=f-\varphi_k$ punktsymmetrisch; (ii) für jede Richtung liegen die Sehnenmittelpunkte auf einer Senkrechten; (iii) $f$ homogen quadratisch und $\Phi=\{B_f(\cdot,c):c\in W\}$. Quadratisch (DO + affin) ist $f$ schon, wenn die symmetrischen Richtungen Zentren haben, deren Differenzen $W$ erzeugen. | Handbeweis (C) | $q$ ungerade, Translationspunkt |
| **Lemma Z (Zentren).** Symmetrische Richtungen haben paarweise verschiedene Zentren; Differenzen der Zentren liegen in $A(f)$; also gibt es höchstens $\lvert A(f)\rvert$ symmetrische Richtungen. | Handbeweis (C) | wie oben |
| **Satz C (Struktur von $C_{\rm sym}$).** $C_{\rm sym}(f)=\emptyset$ oder $\lvert C_{\rm sym}(f)\rvert=\lvert A(f)\rvert$; für gerades $f$ ist $C_{\rm sym}(f)=\{M_w:w\in A(f)\}$ mit $M_w(x)=\tfrac12\,(f(x-w)-f(x)-f(-w)+f(0))$. | Handbeweis (C) | $f$ planar, $p$ ungerade |
| **Folgerung S.** (S) ⇒ Satz W; (S) ⇒ jede Parabel am Translationspunkt quadratisch, $\Phi$ kommutativer Präsemikörper; (S) ⇒ Büschelschranke und (PN) am Translationspunkt. | Handbeweis (C), bedingt; benutzt Satz A (b)–(d) aus Nachtrag 241 | $q$ ungerade |
| **Folgerung N.** Eine nichtquadratische Parabel hat mindestens $q-q/p$ nicht symmetrische Richtungen, also so viele Gegenbeispiele zu (S) in $f+\{\text{additiv}\}$. | Handbeweis (C) | wie oben |
| **(S) für $q\le9$.** Alle planaren $f$ der Ordnung 3, 5, 7, 9 sind DO + affin; jede 2-zu-1 ist punktsymmetrisch. | Rechnung, vollständige Aufzählung | $q\le9$ |
| **$C=C_{\rm sym}$ für alle bekannten planaren Funktionen der Ordnung 81 und 243** (je CCZ-Klasse ein Vertreter; die Liste ist die Tabelle von Andreoli u. a., dort für $3^n$, $n\le5$, als Klassifikation der kommutativen Halbkörper angegeben). DO: $\lvert C\rvert=q$, $C$ Spreizmenge; Coulter–Matthews $x^{14}$: $\lvert C\rvert=\lvert A\rvert=1$. | Rechnung, vollständig; 81 mit zwei Verfahren, 243 $x^{14}$ mit und ohne Symmetriereduktion | $q=81,243$ |
| **Coulter–Matthews 729.** $x^{122}$ über $GF(729)$: $\lvert C\rvert=\lvert A\rvert=1$. | Rechnung, vollständig (`lauf729.sh`) | $q=729$ |
| **Satz W, weitere Fälle.** $x^2$ über $GF(25),GF(49),GF(125),GF(343),GF(625)$, $x^6$ über $GF(125)$, $x^8$ über $GF(343)$: $\lvert C\rvert=q$, $C=C_{\rm sym}$. | Rechnung, vollständig | wie angegeben |
| (S) allgemein; „jede Parabel am Translationspunkt quadratisch“; Satz W allgemein | **offen** | |

**Was das Ergebnis nicht ist.** Kein Beweis, dass Parabeln quadratisch sind, und kein Beweis von (S). Die Rechnung prüft (S) nur für Funktionen, die zu bekannten planaren Funktionen EA-äquivalent sind (und für alle der Ordnung $\le9$). Unbekannte planare Funktionen der Ordnung 25, 27, 49, 81, … sind nicht erfasst. Coulter–Matthews ab $GF(3^7)$ ist nicht gerechnet. Die Klassenlisten der Ordnung 81 und 243 sind aus der Literatur übernommen, nicht nachgeprüft.

---

## Teil 2 · Beweise, Rechnungen, Einordnung

### 1. Sehnen, Paare, Mittelpunkte

Sei $f$ eine Parabel (Graph-Oval von $\sigma$ mit Tangente $\ell_\infty$ in $P$, normiert wie oben). Für jede Richtung $(k)\in\ell_\infty\setminus\{P\}$ ist $g_k=f-\varphi_k$ planar (Satz PL; Abzug einer additiven Abbildung erhält Planarität) und genau 2-zu-1 bis auf einen Punkt $x_k$, den Berührpunkt der Tangente der Richtung $k$. Begründung: $(k)$ liegt auf $\ell_\infty$, also (Qvist) auf genau einer affinen Tangente; jede andere Gerade der Richtung $k$ ist Sekante oder Passante. Die Fasern von $g_k$ sind die Sehnen der Richtung $k$. Nach Satz PL (ii) gibt es zu jedem $d\ne0$ genau eine Sehne $\{x,x+d\}$ der Richtung $k$, nämlich $x=s_k(d)$ mit $f(x+d)-f(x)=\varphi_k(d)$.

**Mittelpunkt.** Die Translationsgruppe von $\sigma$ ist elementar-abelsch, und $v\mapsto c-v$ ist für jedes $c$ eine Kollineation (zentrale Symmetrie: $-1$ liegt im Kern $GF(p)$). Der Mittelpunkt $\tfrac12(u+v)$ zweier Punkte ist also geometrisch erklärt. Für $p=3$ ist er der dritte Punkt der $AG(2n,3)$-Geraden durch $u,v$. Diese liegt in der $\sigma$-Geraden durch $u,v$, weil $\sigma$-Geraden Nebenklassen von $GF(p)$-Teilräumen sind.

$g_k$ heißt **punktsymmetrisch mit Zentrum $w_k$**, wenn $g_k(w_k-x)=g_k(x)$ für alle $x$. Dann ist der Einzelpunkt $x_k=w_k/2$, und die Sehnen der Richtung $k$ sind $\{x,w_k-x\}$. Ihre Mittelpunkte haben die Abszisse $w_k/2$ und liegen auf der Senkrechten durch den Berührpunkt. Umgekehrt: Liegen alle Sehnenmittelpunkte der Richtung $k$ auf einer Senkrechten $x=c$, dann ist jede Sehne $\{x,2c-x\}$, also $g_k(2c-x)=g_k(x)$ für $x\ne x_k$. Der verbleibende Einzelpunkt ist dann $x_k=c$, und die Gleichung gilt überall. **Punktsymmetrie von $g_k$ ⇔ Durchmesser-Eigenschaft der Richtung $k$.**

### 2. Satz R und Lemma Z

**Lemma Z.** (a) Sind $g_k,g_l$ ($k\ne l$) punktsymmetrisch mit Zentren $w_k,w_l$, so ist $w_k\ne w_l$, und $x\mapsto f(x+w_k-w_l)-f(x)$ ist affin. (b) $A(f)=\{w:\ x\mapsto f(x+w)-f(x)\text{ affin}\}$ ist eine Untergruppe von $W$. (c) Die symmetrischen Richtungen haben Zentren in einer Nebenklasse von $A(f)$; es gibt höchstens $\lvert A(f)\rvert$ von ihnen.

*Beweis.* (a) Aus $g_k(x)=g_k(w_k-x)$:
$$f(x)-f(w_k-x)=\varphi_k(x)-\varphi_k(w_k-x)=\varphi_k(2x-w_k)\qquad(\ast)$$
ebenso für $l$. Bei $w_k=w_l=w$ gibt die Differenz $(\varphi_k-\varphi_l)(2x-w)=0$ für alle $x$. Da $2x-w$ ganz $W$ durchläuft, folgt $\varphi_k=\varphi_l$, Widerspruch. Sei $y=w_l-x$. Dann ist
$$f(x+w_k-w_l)=f(w_k-y)\overset{(\ast)}{=}f(y)-\varphi_k(2y-w_k),\qquad f(y)=f(w_l-x)\overset{(\ast_l)}{=}f(x)-\varphi_l(2x-w_l).$$
Also ist $f(x+w_k-w_l)-f(x)=-\varphi_l(2x-w_l)-\varphi_k(2w_l-2x-w_k)$ affin in $x$. (b) $f(x+u+v)-f(x)=[f((x+v)+u)-f(x+v)]+[f(x+v)-f(x)]$; Summe und Verschiebung affiner Abbildungen sind affin, ebenso $-u$ wegen $f(x-u)-f(x)=-[f((x-u)+u)-f(x-u)]$. (c) folgt aus (a) und (b). $\square$

**Satz R.** Für eine Parabel $f$ sind gleichwertig:
1. alle $g_k$ sind punktsymmetrisch (Durchmesser-Eigenschaft für alle Richtungen);
3. $f$ ist homogen quadratisch, und $\Phi=\{B_f(\cdot,c):c\in W\}$ mit $B_f(x,c)=f(x+c)-f(x)-f(c)$.

Außerdem gilt schwächer: 2. Gibt es eine Menge $K$ symmetrischer Richtungen, deren Zentrendifferenzen $W$ erzeugen, dann ist $f=Q+L$ mit $Q$ homogen quadratisch und $L$ additiv, und $L=0$, falls $0\in K$.

*Beweis.* 2: Nach Lemma Z ist $A(f)=W$, alle ersten Ableitungen sind affin. Dann ist jede zweite Ableitung $f(x+u+v)-f(x+u)-f(x+v)+f(x)$ in $x$ konstant (Differenz zweier affiner Abbildungen mit gleichem linearen Teil). Also ist $B(u,v)=f(u+v)-f(u)-f(v)+f(0)$ biadditiv, und $f-B(x,x)/2$ hat konstante erste Ableitungen, ist also affin ($p$ ungerade). Mit $f(0)=0$ gilt $f=Q+L$, $Q$ homogen quadratisch, $L$ additiv. Ist $0\in K$, so ist $g_0=f$ punktsymmetrisch mit Einzelpunkt $0$ (denn $f(x)\ne0=f(0)$ für $x\ne0$), also gerade: $L(x)=L(-x)=-L(x)$, $L=0$.
1 ⇒ 3: Nach Lemma Z sind die $q$ Zentren paarweise verschieden, also alle Punkte von $W$; ihre Differenzen erzeugen $W$, und $0\in K$. Nach 2 ist $f=Q$. Aus $(\ast)$ mit $Q(w-x)=Q(w)-B(w,x)+Q(x)$ folgt $2\varphi_k(x)=B(x,w_k)+\varphi_k(w_k)-Q(w_k)$. Bei $x=0$ ist $\varphi_k(w_k)=Q(w_k)$, also $\varphi_k=B(\cdot,w_k/2)$. Die $q$ Zentren sind verschieden, daher $\Phi=\{B(\cdot,c)\}$.
3 ⇒ 1: $Q(x)-B(x,c)=Q(x-c)-Q(c)$ ist symmetrisch um $c$ (Fasern $\{c\pm u\}$, Satz W „⊇“ in Nachtrag 241). $\square$

**Bemerkung.** In 3 ⇒ 1 steckt der Unterschied zu „$f$ quadratisch“: Ist $f=Q$ quadratisch, aber $\Phi\ne\{B_Q(\cdot,c)\}$, dann wäre ein $g_k=Q-\varphi_k$ 2-zu-1, aber nicht symmetrisch, also ein Gegenbeispiel zu Satz W. Satz R ersetzt die Reduktion aus Nachtrag 241 („quadratisch + Satz W“) durch die eine Bedingung 1. Im Fall von Satz R ist $\sigma$ eine kommutative Halbkörperebene mit Scherungspunkt $P$. Jede Involution der Sehnen der Richtung $k$ ist dann die Einschränkung der affinen Spiegelung $(x,y)\mapsto(w_k-x,\ y+\varphi_k(w_k)-2\varphi_k(x))$ mit Achse Durchmesser und Zentrum $(k)$. Das ist eine Kollineation genau dann, wenn $\Phi$ unter $\varphi\mapsto2\varphi_k-\varphi$ abgeschlossen ist. Für alle $k$ (mit $0\in\Phi$) heißt das: $\Phi$ ist additiv abgeschlossen. Das ist das klassische Bild der Parabel mit schiefen Spiegelungen.

### 3. Satz C: das C-Kriterium für beliebige planare Funktionen

Für planares $f$ sei $C(f)$ wie in Nachtrag 241 und $C_{\rm sym}(f)=\{M\in C(f): f+M\text{ punktsymmetrisch}\}$.

**Lemma 0.** Eine punktsymmetrische planare Funktion $h$ (Zentrum $w$) ist 2-zu-1 bis auf $w/2$. *Beweis:* Für $d\ne0$ ist $\{w/2-d/2,\ w/2+d/2\}$ ein Paar gleichen Werts mit Differenz $d$. Nach Planarität ist es das einzige, und diese Paare sind disjunkt. (Für gerades $h$ ist das Kölsch–Polujan, Prop. 6.3.) $\square$

**Satz C.** Sei $f$ planar. (a) Ist $f$ gerade, so ist $C_{\rm sym}(f)=\{M_w:\ w\in A(f)\}$ mit $M_w(x)=\tfrac12\,(f(x-w)-f(x)-f(-w)+f(0))$, und $w\mapsto M_w$ ist injektiv. (b) Allgemein ist $C_{\rm sym}(f)$ leer oder $M_0+C_{\rm sym}(f_0)$ mit einem geraden Verschobenen $f_0$ von $f+M_0$, also $\lvert C_{\rm sym}(f)\rvert\in\{0,\lvert A(f)\rvert\}$. (c) Für die EA-Klasse von $f$ ($A_1\circ f\circ A_2+A_3$, $A_1,A_2$ affine Bijektionen, $A_3$ affin) gilt: Jedes 2-zu-1-Element ist punktsymmetrisch genau dann, wenn $C(f)=C_{\rm sym}(f)$.

*Beweis.* (a) Sei $M\in C_{\rm sym}(f)$, $h=f+M$ symmetrisch mit Zentrum $c'$. Aus $h(x)=h(c'-x)$ und $f(c'-x)=f(x-c')$ folgt $f(x-c')-f(x)=M(x)-M(c'-x)=2M(x)-M(c')$. Also ist $-c'\in A(f)$ und $M=M_{c'}$; nach $M(0)=0$ ist $M(c')=-(f(-c')-f(0))$, und das passt. $w\mapsto M_w$ ist injektiv: Das Zentrum von $f+M_w$ ist $w$. Umgekehrt sei $w\in A(f)$. Dann ist $M_w$ additiv, und $f+M_w=\tfrac12(f(x)+f(x-w))+\text{const}$ ist symmetrisch um $w$, nach Lemma 0 also in $C(f)$. (b) Ist $f+M_0$ symmetrisch um $c$, dann ist $f_0(x)=(f+M_0)(x+c/2)$ gerade, $C(f)=M_0+C(f+M_0)$, und $C$, $C_{\rm sym}$, $A$ ändern sich unter Verschiebung des Arguments nicht. Bei $f(x+b)+M(x)=(f+M)(x+b)-M(b)$ sind Fasern und Symmetrie nur verschoben, und $A(f(\cdot+b))=A(f)$. Außerdem $A(f+M_0)=A(f)$. (c) $g=A_1 f A_2+A_3$ mit linearen Teilen $A,B$ von $A_1,A_2$ ist genau dann 2-zu-1 bzw. symmetrisch, wenn $f+A^{-1}LB^{-1}$ es ist ($L$ linearer Teil von $A_3$). $\square$

**Folgerung N.** Sei $f$ eine nichtquadratische Parabel (nicht DO + affin). Dann ist $A(f)\ne W$, also $\lvert A(f)\rvert\le q/p$. Nach Lemma Z sind höchstens $q/p$ der $q$ Funktionen $g_k$ symmetrisch. Die übrigen mindestens $q(1-1/p)$ sind planar, 2-zu-1 und nicht symmetrisch: Gegenbeispiele zu (S) in $f+\{\text{additiv}\}$. Insbesondere $\lvert C(f)\rvert\ge q>\lvert C_{\rm sym}(f)\rvert$.

**Folgerung S.** Gelte (S) für alle planaren Funktionen auf $W$. Dann ist jedes $g_k$ jeder Parabel symmetrisch. Nach Satz R ist jede Parabel homogen quadratisch mit $\Phi=\{B_f(\cdot,c)\}$, das ist Satz A (a) aus Nachtrag 241, ohne Satz W. Satz A (b)–(d) liefern $T\leftrightarrow A\setminus\{0\}$, $\lvert T\rvert\le q-1$, (C) und (TT), also die Büschelschranke und (PN) am Translationspunkt. Satz W ist (S) für die Funktionen $Q+M$: Für homogen quadratisches planares $Q$ ist $A(Q)=W$ und $M_w=-\tfrac12B_Q(\cdot,w)$, also nach Satz C (a) $C_{\rm sym}(Q)=\{B_Q(\cdot,c):c\in W\}$; unter (S) ist $C(Q)=C_{\rm sym}(Q)$, das ist Satz W.

**Was „$\lvert C(f)\rvert\ge2$“ allein gibt.** Gibt es $M\ne0$ in $C(f)$ mit $f+M$ symmetrisch, dann hat $f$ eine affine Ableitung (eine „quadratische Richtung“, Satz C (a)). Ohne Symmetrie habe ich keine Gleichung gefunden: Die Paarungen $\{x,x+d\}$ von $f+M$ bilden einen „Starter“ der Gruppe $W$, nämlich eine Zerlegung von $W\setminus\{x_0\}$ in Paare, deren Differenzen $\pm d$ jedes $d\ne0$ einmal treffen. Kombinatorisch gibt es viele nicht symmetrische Starter. Was sie ausschließen müsste, ist die Planarität.

### 4. Ansätze, die nicht tragen

- **Summe über alle Richtungen.** Mit $S^g_\psi(\chi)=\sum_x\psi(g(x))\chi(x)$ und der Fasersumme $\sum_{\{x,y\}}\chi(x+y)$ über die Paare von $g$ gilt $\sum_{\{x,y\}}\chi(x+y)=\frac1{2q}\sum_{\psi\ne1}S^g_\psi(\chi)\overline{S^g_\psi(\bar\chi)}$ für $\chi\ne1$. Wegen $\lvert S\rvert=\sqrt q$ ist das höchstens $(q-1)/2$, mit Gleichheit für alle $\chi$ genau bei Symmetrie. Summiert über alle Richtungen $k$ durchläuft $\chi\cdot\psi\circ\varphi_k$ alle Charaktere (Spreizung). Die Summe ist $0$ für $\chi\ne1$, die triviale Identität „jedes Paar $\{x,y\}$ ist Sehne genau einer Richtung“. Die Spreizung geht nur über diese Summe ein und erzwingt nichts.
- **Walsh-Werte.** Die Bedingung „$g_k$ 2-zu-1“ ist eine Aussage über $S^f_\psi$ an den Stellen $\psi\circ\varphi_k$: Die Fourier-Umkehr muss eine 0-1-2-Verteilung geben. Die Betragsbedingung ist für jede planare Funktion automatisch. Die Bedingung an die Phasen habe ich nicht in eine Gleichung für $f$ übersetzen können.
- **Mittelpunktzählung.** Sei $m(Z)$ die Zahl der Sehnen mit Mittelpunkt $Z$. Dann ist $\sum_Zm(Z)=q(q-1)/2$, und $m(Z)=\tfrac12\lvert O\cap\rho_Z(O)\rvert_{\rm aff}$ mit der zentralen Symmetrie $\rho_Z$. Unter (S) ist $m\le1$. Die Paritätsregel (Lemma Q) für $O,\rho_Z(O)$ gibt $1+2m\equiv1+\tau(Z)$ ($\tau$ = Tangenten durch $Z$), also nichts.
- **Literatur.** Laut Literaturwache (Teilagent, §7) gilt der Satz „Parabel ⇒ quadratisch“ in Translationsebenen ungerader Ordnung nur mit Gruppe: Enea–Korchmáros (1997, Stabilisator 2-fach transitiv auf den affinen Punkten ⇒ kommutative Halbkörperebene, Oval $\{(x,x\circ x)\}$), Biliotti–Jha–Johnson (2002). Ohne Gruppe fand sie keinen Segre-Satz. Über Primkörpern sind alle planaren Funktionen quadratisch (Gluck; Hiramine; Rónyai–Szőnyi), also auch alle Parabeln (dort ist $\sigma$ desarguesch, Segre).

### 5. (S) für $p=3$: Fasern sind Geraden

Für $p=3$ ist der Mittelpunkt von $x,y$ gleich $-(x+y)$, der dritte Punkt ihrer $AG(n,3)$-Geraden. (S) für $g$ mit Einzelpunkt $x_0$ heißt: Jedes Paar gleichen Werts bildet mit $x_0$ eine Gerade. Die $(q-1)/2$ Paare sind dann genau die $(q-1)/2$ Geraden durch $x_0$ ohne $x_0$. Für eine Parabel der Charakteristik 3: Die Sehnen der Richtung $k$ liegen auf den $(q-1)/2$ Geraden von $AG(n,3)$ durch den Berührpunkt $x_k$, und der dritte Punkt jeder Sehnen-Geraden von $\sigma$ (in $AG(2n,3)$) liegt auf der Senkrechten durch den Berührpunkt. Das ist die kombinatorisch einfachste Form der offenen Frage; ich habe sie nicht bewiesen.

### 6. Rechnungen

**Programm `csuche.c`** (C, Standardbibliothek und POSIX-Threads):
- Körper $GF(p^n)$ über dem ersten primitiven Polynom; $f$ als Summe $\sum c\,x^e$, $c\in GF(p)$.
- Gibt aus: Planarität, gerade?, $f(x^p)=f(x)^p$?, $\lvert A(f)\rvert$.
- **Suche:** Für $d\ne0$ hat $f+M$ genau ein Paar $\{x,x+d\}$ gleichen Werts, $x$ aus $f(x+d)-f(x)=-M(d)$. $f+M$ ist höchstens 2-zu-1 genau dann, wenn diese Paare ($d$ bis auf Vorzeichen) disjunkt sind.
  - Tiefensuche über $M(e_0),\dots,M(e_{n-1})$ mit $e_i=\alpha^i$. Ebene $i$ markiert die Paare der neuen $d=u+je_i$ ($u$ im Spann der früheren Basisvektoren, $1\le j\le(p-1)/2$) und bricht bei einer Kollision ab.
  - **Symmetriereduktion:** Mit $M$ liegen auch $M(x^p)^{1/p}$ (Koeffizienten in $GF(p)$), $-M$ ($f$ gerade) und bei Monomen $c\,x^e$ auch $\lambda^{-e}M(\lambda x)$ in $C(f)$. Gesucht werden nur kanonische $M$, also $M(1)$ minimal unter allen $\pm(\lambda^{-e}M(\lambda))^{p^j}$. Das wird auf jeder Ebene für die schon bekannten $\lambda$ geprüft.
  - $C(f)$ ist der Abschluss der Funde unter diesen Abbildungen. Jedes Element wird einzeln nachgeprüft (Fasern gezählt, genau ein Einzelpunkt) und auf Punktsymmetrie getestet. Für $\lvert C\rvert\le800$ wird geprüft, ob $C$ Spreizmenge ist.
- **Gegenprobe `brute`:** alle $q^n$ additiven $M$ einzeln, für $q=27$ ($x^2,x^4$) und $q=81$ ($x^2$, $x^{14}$, Dickson), gleiche Ergebnisse wie die Tiefensuche. Das ältere, unabhängig geschriebene `cmenge.c` (Nachtrag 241) gab für $x^{14}$ und $x^2$ über $GF(81)$ ebenfalls 1 und 81.
- **Teilläufe:** `TEIL=i/K` bearbeitet nur jede $K$-te Aufgabe (Aufgabe = Paar $(M(e_0),M(e_1))$) und gibt die Funde aus; `zusammen` liest die Funde aller Teile, bildet den Abschluss und prüft jedes Element nach. Für $x^{14}$ über $GF(243)$ zusätzlich die Suche ohne Skalierungsreduktion, gleiches Ergebnis.
- **`alle`:** alle planaren $f$ mit $f(0)=0$ für $q\le9$ (Tiefensuche mit Planaritätsprüfung). Prüft DO-Form (zweite Ableitungen konstant), 2-zu-1 und Punktsymmetrie.

**Ergebnisse** (`output.txt`, `lauf729_output.txt`):

| $q$ | $f$ | Klasse | $\lvert A(f)\rvert$ | $\lvert C(f)\rvert$ | davon symm. | $C$ Spreizmenge |
|---|---|---|---|---|---|---|
| 27 | $x^2$, $x^4$ | Körper, Albert | 27 | 27 | 27 | ja |
| 81 | $x^2$ | Körper | 81 | 81 | 81 | ja |
| 81 | $x^{36}+2x^{10}+2x^4$ | Dickson | 81 | 81 | 81 | ja |
| 81 | $x^{14}$ | Coulter–Matthews | 1 | 1 | 1 | – |
| 243 | $x^2,x^4,x^{10}$ | Körper, Albert | 243 | 243 | 243 | ja |
| 243 | $x^{10}\pm x^6-x^2$ | Coulter–Matthews/Ding–Yuan | 243 | 243 | 243 | ja |
| 243 | $x^{90}+x^2$, $x^{162}+x^{108}+2x^{84}+x^2$ | weitere DO-Klassen der Tabelle | 243 | 243 | 243 | ja |
| 243 | $x^{14}$ | Coulter–Matthews | 1 | 1 | 1 | – |
| 729 | $x^{122}$ | Coulter–Matthews ($k=5$) | 1 | 1 | 1 | – |
| 25, 49, 125, 343, 625 | $x^2$; $x^6$ (125), $x^8$ (343) | Körper, Albert | $q$ | $q$ | $q$ | ja |

Alle planaren $f$ mit $f(0)=0$: $q=3$: 6, $q=5$: 20, $q=7$: 42, $q=9$: 11 664. Alle sind DO + affin. 2-zu-1 sind 6, 20, 42 bzw. 1296, alle punktsymmetrisch. Die Zahl 11 664 ist $144\cdot81$ (144 planare homogen quadratische $Q$ aus Nachtrag 241, mal 81 additive $L$); 1296 ist $144\cdot9$, also $Q+B_Q(\cdot,c)$, wie Satz W sagt.

**Liste der Klassen.** Für $GF(81)$ und $GF(243)$ sind die gerechneten $f$ die Vertreter aller CCZ-Klassen planarer Funktionen in Tabelle 1 von Andreoli, Budaghyan, Coulter, Haukenes, Kaleyski, Piccione (arXiv 2407.03170, 2024), übernommen aus der Literaturwache. Dort heißt es, die kommutativen Halbkörper der Ordnung $3^n$, $n\le5$, seien klassifiziert und die CM-Monome seien die einzigen bekannten Nicht-DO-Beispiele. Ob die Vertreter in meinem Körpermodell dieselben Klassen sind, habe ich nicht geprüft. Geprüft ist nur, dass jedes gerechnete $f$ planar ist; $\lvert C\rvert$ und $C=C_{\rm sym}$ sind invariant unter EA-Äquivalenz (Satz C (c)). Coulter–Matthews: $x^{(3^k+1)/2}$ planar für $k$ ungerade, $\gcd(k,n)=1$. Als Funktionen auf $GF(3^n)$ sind für $n=4,5$ alle diese Exponenten bis auf Frobenius $x^2$ oder $x^{14}$, für $n=6$ $x^2$ oder $x^{122}$ (gerechnet von Hand: z. B. $n=5$: $k=7$ gibt $x^{126}=(x^{14})^9$).

### 7. Literatur (Literaturwache durch Teilagent; Originale von mir nicht gelesen)

- L. Kölsch, A. Polujan, *Value distributions of perfect nonlinear functions*, Combinatorica (2023), arXiv:2302.03121: Prop. 6.1 ($\lvert\mathrm{Im}\rvert\ge(q+1)/2$, Gleichheit ⇔ 2-zu-1), Prop. 6.3 (planar und gerade ⇒ 2-zu-1), Thm. 6.4. Die Umkehrung (S) ist dort nicht behandelt, auch nicht in den offenen Problemen (§7).
- G. Weng, X. Zeng, DCC 63 (2012), Thm. 2.3 (DO-Fall); G. Kyureghyan, A. Pott, WAIFI 2008 (zitiert).
- E. Enea, G. Korchmáros, *Ovals in commutative semifield planes*, Arch. Math. 69 (1997) 259–264; M. Biliotti, V. Jha, N. L. Johnson, Arch. Math. 79 (2002) 232–240.
- C. Andreoli u. a., *On a classification of planar functions in characteristic three*, arXiv:2407.03170 (2024): Klassenlisten 81, 243; „CM die einzigen bekannten Nicht-DO-Beispiele“.

### 8. Reproduktion

```sh
cd scripts/fernziel/staerke5_do_parabeln && sha256sum -c SHA256SUMS && ./run_all.sh | diff -u output.txt - && ./lauf729.sh && git diff --exit-code lauf729_output.txt
```

`run_all.sh` → `output.txt` (etwa 2 min mit 4 Kernen, jede Einzelrechnung unter 1 min; zwei Läufe bytegleich). `lauf729.sh` → `lauf729_output.txt`: vier Teilläufe `TEIL=i/4` (Aufgaben $a$ mit $a\equiv i \bmod 4$, je etwa 22 min mit 4 Kernen), danach `zusammen` (Abschluss und Nachprüfung der Funde). Erwartet: überall „Fehler 0“.

Gelaufen: `run_all.sh` dreimal, bytegleich, 26-mal „Fehler 0“, kein anderer Fehlerwert, je etwa 2 min. `lauf729.sh` einmal, Exit 0: Teilläufe 1320 s, 1274 s, 1267 s, 1245 s (zusammen 85 min; Knoten je Teil $5{,}57$ bis $5{,}63\cdot10^{10}$, zusammen $2{,}24\cdot10^{11}$), Funde nur $M=0$, nach Abschluss $\lvert C(x^{122})\rvert=1$, „Fehler 0“. Ein früherer Teillauf `TEIL=0/16` (324 s) fand ebenfalls nur $M=0$. Ein erster Einzellauf ohne Teilung (ältere, langsamere Fassung) wurde nach 55 min abgebrochen und ist nicht verwertet.

**Was die Rechnung nicht prüft.** Die Handbeweise (Satz R, Lemma Z, Satz C, Folgerungen); die Vollständigkeit der Klassenlisten (Literatur); planare Funktionen, die zu keiner bekannten EA-äquivalent sind (außer $q\le9$); Coulter–Matthews ab $GF(3^7)$; DO-Klassen der Ordnung 729.

---

## Teil 3 · Was sich ergibt (Vorschläge, nicht ausgeführt)

1. **(S) für $p=3$ angreifen** (Geradenform, §5): Ist eine planare 2-zu-1-Funktion auf $GF(3)^n$ auf den Geraden durch ihren Einzelpunkt konstant? Kleinster offener Fall sind die planaren Funktionen der Ordnung 27. Eine vollständige Aufzählung der 2-zu-1-planaren Funktionen der Ordnung 25 oder 27 ist ein möglicher Rechenauftrag (Aufwand nicht geschätzt).
2. **Literaturwache (Gemini) zu (S)** und zur Frage, ob ein Segre-Satz für Parabeln in Translationsebenen ohne Gruppe bekannt ist.
3. **Folgerung N quantitativ nutzen:** Eine nichtquadratische Parabel braucht $\ge q(1-1/p)$ nicht symmetrische 2-zu-1-Elemente in einer Klasse $f+\{\text{additiv}\}$. Eine Schranke $\lvert C(f)\setminus C_{\rm sym}(f)\rvert<q(1-1/p)$ für planare $f$ würde genügen und ist schwächer als (S).
4. **Gegenlese** von Satz R, Lemma Z, Satz C durch eine andere Modellfamilie.

## Credit

Satz PL, Satz W (Rechnung), Satz A, Reduktion, C-Kriterium, Befund CM: Opus (Nachtrag 241). Lemma Q, (PN), (C), (TT): Fable (Nachtrag 236). Planare Funktionen und Bildgröße: Kyureghyan–Pott, Weng–Zeng, Kölsch–Polujan; Parabeln mit Gruppe: Enea–Korchmáros, Biliotti–Jha–Johnson; Klassenlisten 81, 243: Andreoli u. a.; Coulter–Matthews; Gluck, Hiramine, Rónyai–Szőnyi (Literatur). Literaturwache: Teilagent (Claude) in dieser Sitzung. Hier neu für das Repo (Opus): Satz R (Durchmesser-Kriterium), Lemma Z, Satz C, Vermutung (S) als gemeinsame Ursache von „Parabeln quadratisch“ und Satz W, Folgerung N, die Geradenform für $p=3$, das Programm `csuche.c` und die Rechnungen.

## HANDOVER

```text
branch: claude/nifty-curie-gzmmza (von main befa2ff)
commit: siehe PR
target: CA(q^5;5,q+2,q), q ungerade: sind Parabeln am Translationspunkt quadratisch (Reduktion der Bueschelschranke, Nachtrag 241); Theorie und Modellrechnung, kein Suchlauf
ergebnis: nicht entschieden, kein Gegenbeispiel (keine nichtquadratische Parabel, keine Nicht-DO-Funktion mit |C| >= 2).
  Satz R: Parabel quadratisch mit Phi = {B_f(.,c)} <=> alle f - phi_k punktsymmetrisch (Sehnenmittelpunkte jeder Richtung auf einer Senkrechten);
  zwei symmetrische Richtungen k, l => x -> f(x + w_k - w_l) - f(x) affin (Lemma Z); Zentrendifferenzen erzeugen W => f quadratisch.
  Vermutung (S): planar und 2-zu-1 => punktsymmetrisch; (S) => Satz W und alle Parabeln quadratisch => Bueschelschranke, (PN) am Translationspunkt.
  Satz C: |C_sym(f)| in {0, |A(f)|}; nichtquadratische Parabel braucht >= q - q/p Gegenbeispiele zu (S) in f + {additiv}.
  Rechnung: C(f) = C_sym(f) fuer alle CCZ-Klassen der Ordnung 81 (3), 243 (8) laut Andreoli u. a. und fuer CM x^122 ueber GF(729);
  CM: |C| = |A| = 1 (81, 243, 729), DO: |C| = q; alle planaren f, q <= 9: DO, (S) gilt.
live_record: keiner
run_log (letzte 3, unveraendert): STAERKE5-R-PN | LEMMA-Z-KD | STAERKE5-BUESCHEL
gate_status: verifiers SHA 3/3, test_verifiers 23/23, git diff main -- verifiers/ leer; run_all.sh Exit 0, 26x "Fehler 0", dreimal bytegleich (je ~2 min);
  lauf729.sh Exit 0, "Fehler 0" (einmal gelaufen, 4 Teillaeufe 1245-1320 s)
files: 7 neu (1 Bericht, 6 unter scripts/fernziel/staerke5_do_parabeln/) / 1 geaendert (docs/ANSAETZE.md, Zeile STAERKE5) / geschuetzte Pfade leer
deviations: THEOREMS, RUN_LOG, STATUS, FERNZIEL laut Auftrag nicht geaendert (weicht von AGENTS.md §2 ab); keine Gegenlese;
  lauf729.sh nur einmal (zweiter Lauf 85 min nicht gemacht), kompiliert vor einer reinen Kommentar-/Hilfetext-Aenderung von csuche.c;
  erster Einzellauf 729 (alte Fassung) nach 55 min abgebrochen, nicht verwertet; CM ab GF(3^7) und DO-Klassen der Ordnung 729 nicht gerechnet;
  Literatur nur ueber Teilagent (Abstracts/Volltexte arXiv, zbMATH), Originale nicht selbst gelesen; Budget: Rechnung ~3 h Wandzeit (729: 85 min + 55 min Abbruch + 5 min Probe)
unverified: Satz R, Lemma Z, Satz C, Folgerungen S und N (Handbeweis C, nicht gegengelesen); (S) allgemein (Vermutung, gerechnet nur fuer bekannte Klassen und q <= 9);
  Vollstaendigkeit der Klassenlisten 81, 243 und "CM einzige Nicht-DO" (Literatur); CCZ = EA fuer planare Funktionen (Literatur); Klassenzugehoerigkeit der Vertreter im eigenen Koerpermodell (nur Planaritaet geprueft)
repro: cd scripts/fernziel/staerke5_do_parabeln && sha256sum -c SHA256SUMS && ./run_all.sh | diff -u output.txt - && ./lauf729.sh && git diff --exit-code lauf729_output.txt
sha256 (output.txt): 690ab7f312c0adc101d5716bc5433fbdbb9effdc13a1a702b8e375592017d852
sha256 (lauf729_output.txt): 200ed208da0673970f72eea315462bd7cceb44e43914eeecdb14a73e0ac57f3d
decision_question: Was zuerst? (kein Tabellenwert in allen Optionen)
  A: (S) fuer p = 3 beweisen (Fasern = Geraden durch den Einzelpunkt); Formel C(f) = C_sym(f); Vorhersage: wahr (alle bekannten Klassen bis 729).
  B: Vollstaendige Aufzaehlung der planaren 2-zu-1-Funktionen der Ordnung 25 oder 27 (Test von (S) ueber bekannte Klassen hinaus); Formel |C \ C_sym| = 0; Vorhersage: keine Ausnahme, Aufwand unklar.
  C: Fremdgegenlese Satz R, Lemma Z, Satz C und Literaturwache (Gemini) zu (S); Formel (S) => Bueschelschranke; Vorhersage: haelt, (S) in der Literatur offen.
```
