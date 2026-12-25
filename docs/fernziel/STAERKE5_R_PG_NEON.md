# Stärke 5: (R) in $PG(2,q)$ für alle ungeraden $q$

Außerhalb der Stufen, ungeprüft, kein Status.

25.12.2026 · Neon · Basis `main` · Handbeweis ohne Fremdgegenlese (für $q \ge 7$ vollständig elementar mit Segre; für $q = 5$ Reduktion auf ein eindeutiges lokales $(3,2)$-Büschel, dessen Nichtfortsetzbarkeit aus Nr. 368 bzw. einer kurzen Prüfung auf $[x=1]$ folgt).

Bezug: [`STAERKE5_SS_FABLE.md`](STAERKE5_SS_FABLE.md) (Definition „$a$-/$b$-regulär“, Satz F, Satz 5), [`GEGENLESE_H1_H2_HELIUM.md`](GEGENLESE_H1_H2_HELIUM.md) (Teil 2, Punkt 3), [`THEOREMS.md`](../THEOREMS.md) (Nr. 368).

---

## Ergebnis

**Satz.** Für jede ungerade Primzahlpotenz $q \ge 5$ gilt **(R)** in $PG(2,q)$: Jede Schicht jeder Lage $(PG(2,q), V, \{a,b\})$ ist $a$-regulär oder $b$-regulär (und damit eine der $2(q-1)$ Schichten aus Satz 5 (c)).

Genauer gilt:

1. **Reine Schichten ($q \ge 5$ ungerade):** Besteht eine Schicht ausschließlich aus $a$-ergänzbaren (bzw. ausschließlich aus $b$-ergänzbaren) Bögen, so ist sie $a$-regulär (bzw. $b$-regulär). Insbesondere gilt in $PG(2,q)$ die Implikation **(R1) $\Rightarrow$ (R2)** für alle ungeraden $q \ge 5$.
2. **Streng lokale Reinheit ($q \ge 7$ ungerade):** Kein sichtbarer Punkt $u$ trägt ein gemischtes $q$-Büschel (d. h. $q$ Bögen der Form durch $u$, die paarweise keinen weiteren sichtbaren Punkt teilen und sowohl $a$- als auch $b$-ergänzbare Bögen enthalten). Daraus folgt unmittelbar, dass keine Schicht gemischt sein kann.
3. **Schwellenfall $q = 5$:** Auch für $q = 5$ scheitern alle kollinearen Mischkonfigurationen von Hand. Lokal an einem einzigen Punkt überlebt bis auf Automorphismen der Lage **genau ein** gemischtes $5$-Büschel $P_0$ vom Typ $(3,2)$, in dem die drei Typ-$a$-Bögen ein nicht-kollineares Dreieck im Differenzraum bilden (§5). Dieses lässt sich nicht zu einer Schicht fortsetzen (Nr. 368; bereits auf der Geraden $[x=1]$ verträgt kein kompatibles $5$-Büschel durch $(1,1)$ eines durch $(1,2)$).

*(Bemerkung zu $q = 3$: Bei $q = 3$ gibt es nur $q-1 = 2$ sichtbare Geraden; jede Zweiermenge ist ein Bogen der Form, $Z$ selbst die einzige Schicht, und der Ergänzungspunkt ist nicht eindeutig. Lemma 1, Satz F und (R) sind daher erst ab $q \ge 5$ gestellt.)*

---

## 1. Koordinaten und Verträglichkeit an einem Punkt

Sei $q \ge 5$ ungerade. Da $PGL(3,q)$ transitiv auf Lagen $(V,\{a,b\})$ operiert, sei o. B. d. A. $V = (\infty) = [0:1:0]$, $b = \ell_\infty = [Z=0]$, $a = [X=0]$. Die sichtbaren Geraden sind $[x = c]$ ($c \in \mathbb F_q^*$), die sichtbaren Punkte sind $\mathbb F_q^* \times \mathbb F_q$.

Ist $K$ ein Bogen der Form, so ist $K \cup \{V\}$ ein $q$-Bogen in $PG(2,q)$. Nach **Segres Satz** ($q \ge 5$ ungerade) ergänzt sich jeder $q$-Bogen in $PG(2,q)$ eindeutig zu einem irreduziblen Kegelschnitt $O = K \cup \{V, R\}$. Da jede sichtbare Gerade bereits zwei Punkte von $O$ trägt ($V$ und einen Punkt von $K$), liegt $R$ auf $(a \cup b) \setminus \{V\}$. Jeder Bogen der Form gehört damit eindeutig zu genau einem von zwei Typen:

- **Typ $a$** ($R \in a \setminus \{V\}$, Tangente $b$ in $V$): Graph $y = cx^2 + mx + t$ mit $c \in \mathbb F_q^*$, $m, t \in \mathbb F_q$ und $E(K) = (0, t) \in a$.
- **Typ $b$** ($R \in b \setminus \{V\}$, Tangente $a$ in $V$; Bild von Typ $a$ unter der Lageninvolution $(x,y) \mapsto (1/x, y/x)$): Graph $y = dx^{-1} + nx + s$ mit $d \in \mathbb F_q^*$, $n, s \in \mathbb F_q$ und $E(K) = [1:n:0] \in b$.

Sei $S = S_a \sqcup S_b$ eine Schicht. Durch jeden sichtbaren Punkt $u = (x_0, y_0)$ gehen genau $q$ Bögen von $S$, die paarweise keinen weiteren sichtbaren Punkt teilen. Mit dem typbewahrenden Automorphismus $(x,y) \mapsto (x/x_0, y - y_0)$ normieren wir $u = (1, 0)$.

Die Bögen von $S$ durch $(1,0)$ zerfallen in $F_a \subseteq S_a$ (Größe $r$) und $F_b \subseteq S_b$ (Größe $s$) mit $r + s = q$:

- Jeder Bogen $f \in F_a$ hat die eindeutige Form
  $$f(x) = (x - 1)(Ax + B), \qquad A \in \mathbb F_q^*,\; B \in \mathbb F_q$$
  (mit $c = A$, $t = -B$, $f'(1) = A + B$).
- Jeder Bogen $g \in F_b$ hat die eindeutige Form
  $$g(x) = \frac{x - 1}{x}(Dx + C), \qquad C \in \mathbb F_q^*,\; D \in \mathbb F_q$$
  (mit $d = -C$, $n = D$, $g'(1) = C + D$).

Bezeichne $\mathcal S = (\mathbb F_q^*)^2$ die Menge der Quadrate und $\mathcal N = \mathbb F_q^* \setminus \mathcal S$ die Menge der Nichtquadrate (je Größe $(q-1)/2$). Die Bedingung „kein weiterer Schnittpunkt in $\mathbb F_q^* \setminus \{1\}$“ lautet:

1. **Typ $a$ – Typ $a$:** Für $f_1 = (A_1, B_1) \ne f_2 = (A_2, B_2) \in F_a$ ist $f_1(x) - f_2(x) = (x-1)\big((A_1-A_2)x + (B_1-B_2)\big)$ genau dann nullstellenfrei auf $\mathbb F_q^* \setminus \{1\}$, wenn
   $$A_1 = A_2 \quad \text{oder} \quad B_1 = B_2 \quad \text{oder} \quad A_1 + B_1 = A_2 + B_2.$$
   (Das sind die drei erlaubten Differenzgeraden im affinen Raum $\mathbb F_q^2$ der Parameter $(A, B)$: konstant $c$, konstant $E(f)$, bzw. gemeinsame Tangente in $(1,0)$.)
2. **Typ $b$ – Typ $b$:** Für $g_1 = (C_1, D_1) \ne g_2 = (C_2, D_2) \in F_b$ analog:
   $$C_1 = C_2 \quad \text{oder} \quad D_1 = D_2 \quad \text{oder} \quad C_1 + D_1 = C_2 + D_2.$$
3. **Gemischt (Typ $a$ – Typ $b$):** Für $f = (A, B) \in F_a$ und $g = (C, D) \in F_b$ gilt auf $\mathbb F_q^* \setminus \{1\}$:
   $$f(x) = g(x) \iff Q_{f,g}(x) := Ax^2 + (B - D)x - C = 0.$$
   Wegen $A, C \ne 0$ hat $Q_{f,g}$ Grad $2$ und $Q_{f,g}(0) = -C \ne 0$. Eine Nullstelle in $\mathbb F_q$ erzwingt auch die zweite in $\mathbb F_q$. Also ist $Q_{f,g}$ genau dann nullstellenfrei auf $\mathbb F_q^* \setminus \{1\}$, wenn entweder $Q_{f,g}$ über $\mathbb F_q$ irreduzibel ist oder $Q_{f,g}(x) = A(x-1)^2$ eine doppelte Nullstelle bei $1$ hat:
   $$\Delta(f, g) := (B - D)^2 + 4AC \in \mathcal N \qquad \text{oder} \qquad (C = -A \;\wedge\; B - D = -2A). \tag{$\ast$}$$

---

## 2. Zwei Hilfssätze

**Lemma 1 (3-Richtungen-Lemma, ungerade Charakteristik).** Sei $q$ ungerade und $\mathcal M \subseteq \mathbb F_q^2$ eine Punktmenge, sodass je zwei verschiedene Punkte von $\mathcal M$ auf einer Geraden der Richtungen $A = \mathrm{const}$, $B = \mathrm{const}$ oder $A + B = \mathrm{const}$ liegen. Ist $|\mathcal M| \ge 4$, so ist $\mathcal M$ kollinear (liegt auf einer einzigen Geraden einer der drei Richtungen). Ist $|\mathcal M| = 3$ und $\mathcal M$ nicht kollinear, so hat $\mathcal M$ die Form $\{(A_1, B_1), (A_1, B_1 + h), (A_1 + h, B_1)\}$ mit $h \in \mathbb F_q^*$.

*Beweis.* Sei $\mathcal M$ nicht kollinear. Für jede Gerade $\ell$ in einer der drei Richtungen existiert $P \in \mathcal M \setminus \ell$. Jeder Punkt $Q \in \mathcal M \cap \ell$ liegt auf einer der beiden Geraden durch $P$ in den anderen zwei Richtungen, und jede schneidet $\ell$ in genau einem Punkt; also $|\mathcal M \cap \ell| \le 2$.

Wähle $P_0 \in \mathcal M$ und verschiebe o. B. d. A. $P_0 = (0,0)$. Jeder andere Punkt von $\mathcal M$ liegt auf einer der drei Geraden $A = 0$, $B = 0$, $A + B = 0$, und jede trägt höchstens einen Punkt aus $\mathcal M \setminus \{(0,0)\}$; somit $|\mathcal M| \le 4$.

Wäre $|\mathcal M| = 4$, so hätte $\mathcal M$ die Form $\{(0,0), (0,b), (a,0), (c,-c)\}$ mit $a, b, c \in \mathbb F_q^*$:
- $(0,b)$ und $(a,0)$ teilen weder $A$ noch $B$, also $A + B$: $b = a$.
- $(0,a)$ und $(c,-c)$ teilen weder $A$ noch $A + B$ ($a \ne 0$), also $B$: $c = -a$.
- $(a,0)$ und $(-a,a)$ haben verschiedene $A$-Koordinaten ($2a \ne 0$, da $q$ ungerade), verschiedene $B$-Koordinaten ($0 \ne a$) und verschiedene $(A+B)$-Koordinaten ($a \ne 0$): Widerspruch.

Also $|\mathcal M| \le 3$. Für ein nicht-kollineares Tripel bilden die drei Seiten alle drei Richtungen; ist $(A_1, B_1)$ der Schnittpunkt der vertikalen und der horizontalen Seite, so lauten die anderen beiden Ecken $(A_1, B_1 + h)$ und $(A_1 + k, B_1)$ mit $h, k \ne 0$, und Gleichheit von $A + B$ erzwingt $k = h$. $\square$

**Lemma 2 (Nichtquadratzählung).** Für ungerades $q$ und $k \in \mathbb F_q^*$ gilt
$$n_-(k) := |\{z \in \mathbb F_q : z^2 + k \in \mathcal N\}| = \begin{cases} \dfrac{q-1}{2}, & \text{falls } -k \in \mathcal S, \\[6pt] \dfrac{q+1}{2}, & \text{falls } -k \in \mathcal N. \end{cases}$$

*Beweis.* Unter der Bijektion $(z,w) \mapsto (u,v) = (w-z, w+z)$ ($2 \ne 0$) entspricht $w^2 - z^2 = k$ der Hyperbel $uv = k$ mit genau $q - 1$ Lösungen in $\mathbb F_q^2$. Zählen nach $n_0 = |\{z : z^2 + k = 0\}|$, $n_+ = |\{z : z^2 + k \in \mathcal S\}|$ und $n_- = n_-(k)$ liefert $n_0 + n_+ + n_- = q$ und $n_0 + 2n_+ = q - 1$, also $n_- = (q + 1 - n_0)/2$. Da $k \ne 0$, ist $n_0 = 2$ für $-k \in \mathcal S$ und $n_0 = 0$ für $-k \in \mathcal N$. $\square$

---

## 3. Reine Schichten sind regulär ($q \ge 5$ ungerade)

Sei $S = S_a$ eine reine Typ-$a$-Schicht (für $S = S_b$ analog per Involution). An jedem sichtbaren Punkt $u = (x_0, y_0)$ (normiert auf $(1,0)$) hat $F_a$ die Größe $q \ge 5 \ge 4$, ist nach Lemma 1 also kollinear auf einer der drei Geraden $A = A_0$, $B = B_0$ oder $A + B = K_0$. Da $A \in \mathbb F_q^*$ nur $q - 1$ Werte zulässt, tragen $B = B_0$ und $A + B = K_0$ höchstens $q - 1$ Bögen. Also liegt $F_a$ auf $A = A_0$: Für jeden Bogen $f \in S$ durch $(x_0, y_0)$ und jedes $\lambda \in \mathbb F_q$ liegt $f(x) + \lambda(x - x_0)$ in $S$.

Wähle $f_1 \in S$ (Leitkoeffizient $c_1$) und zwei verschiedene sichtbare Geraden $x_0 \ne x_1 \in \mathbb F_q^*$ (möglich, da $q - 1 \ge 4$). Zweimalige Anwendung an $(x_0, f_1(x_0))$ und $(x_1, f_1(x_1) + \lambda(x_1 - x_0))$ liefert $f_1(x) + \lambda(x - x_0) + \mu(x - x_1) \in S$ für alle $\lambda, \mu \in \mathbb F_q$. Da $\{x - x_0, x - x_1\}$ alle linearen Polynome aufspannt, enthält $S$ alle $q^2$ Bögen $\{c_1 x^2 + mx + t : m, t \in \mathbb F_q\} = \mathcal N_{c_1}|_a$; wegen $|S| = q^2$ gilt Gleichheit. Somit ist $S$ $a$-regulär. $\square$

---

## 4. Ausschluss gemischter $q$-Büschel für alle ungeraden $q \ge 7$

Sei $q \ge 5$ ungerade und $(F_a, F_b)$ ein gemischtes $q$-Büschel durch $(1,0)$ mit $r = |F_a| \ge 1$, $s = |F_b| \ge 1$, $r + s = q$. Durch eventuelles Vertauschen von $a$ und $b$ sei o. B. d. A. $r \ge s$, also
$$r \ge \frac{q + 1}{2}, \qquad s = q - r \le \frac{q - 1}{2}.$$

**Behauptung.** Ist $F_a$ kollinear (was für $q \ge 7$ wegen $r \ge (q+1)/2 \ge 4$ nach Lemma 1 **erzwungen** ist), so gibt es kein solches gemischtes $q$-Büschel — für **alle** ungeraden $q \ge 5$.

*Beweis.* Wir prüfen die drei möglichen Geraden für $F_a$ gegen ein beliebiges $g = (C, D) \in F_b$ ($C \in \mathbb F_q^*$).

### Fall 1: $F_a$ liegt auf $A = A_0 \ne 0$, also $B \in \mathcal B \subseteq \mathbb F_q$ mit $|\mathcal B| = r$.

Durch Skalierung $y \mapsto A_0^{-1} y$ (typbewahrend) sei o. B. d. A. $A_0 = 1$. Mit $z = B - D$ und $k = 4C \in \mathbb F_q^*$ lautet $(\ast)$: $z^2 + 4C \in \mathcal N$, oder $(C = -1 \wedge z = -2)$.

- Für $C = -1$ ist $-k = 4 = 2^2 \in \mathcal S$, also gibt Lemma 2 genau $(q-1)/2$ Lösungen von $z^2 - 4 \in \mathcal N$; zusammen mit dem einen Sonderwert $z = -2$ (wo $z^2 - 4 = 0 \notin \mathcal N$) sind höchstens $(q+1)/2$ Werte von $B$ erlaubt.
- Für $C \ne -1$ entfällt der Sonderfall; nach Lemma 2 sind höchstens $(q+1)/2$ Werte von $B$ erlaubt, mit Gleichheit genau dann, wenn $-4C \in \mathcal N$ (also $-C \in \mathcal N$).

In beiden Unterfällen folgt $r \le (q+1)/2$, wegen $r \ge (q+1)/2$ also exakt $r = (q+1)/2$ und $s = (q-1)/2$, und jedes $g = (C, D) \in F_b$ muss $\mathcal B$ **voll** ausschöpfen:

- **(1a) $C = -1$:** Hier ist $\mathcal B = D + S_0$ mit $S_0 = \{-2\} \cup \{z \in \mathbb F_q : z^2 - 4 \in \mathcal N\}$. Gäbe es zwei verschiedene Elemente $(-1, D_1), (-1, D_2) \in F_b$, so wäre $\mathcal B$ invariant unter Translation um $h = D_2 - D_1 \ne 0$. Da $h$ in $(\mathbb F_q, +)$ eine Untergruppe der Ordnung $p = \mathrm{char}(\mathbb F_q)$ erzeugt, müsste $p \mid |\mathcal B| = (q+1)/2$ gelten — unmöglich wegen $2 \cdot \frac{q+1}{2} = q + 1 \equiv 1 \pmod p$. Also enthält $F_b$ **höchstens ein** Element vom Typ (1a).
- **(1b) $-C \in \mathcal N$:** Hier ist $R_g(B) := (B - D)^2 + 4C$ ein normiertes quadratisches Polynom mit Diskriminante $-16C \in \mathcal N$, also irreduzibel über $\mathbb F_q$. Insbesondere ist $R_g(B) \ne 0$ für alle $B \in \mathbb F_q$, und nach dem Eulerschen Kriterium gilt für alle $B \in \mathbb F_q$:
  $$R_g(B)^{(q-1)/2} = \begin{cases} -1, & B \in \mathcal B, \\ +1, & B \in \mathbb F_q \setminus \mathcal B. \end{cases}$$
  Für je zwei Elemente $g_1, g_2 \in F_b$ vom Typ (1b) stimmen die beiden Polynome $R_{g_1}(B)^{(q-1)/2}$ und $R_{g_2}(B)^{(q-1)/2}$ vom Grad $2 \cdot \frac{q-1}{2} = q - 1 < q$ an allen $q$ Stellen von $\mathbb F_q$ überein, sind also in $\mathbb F_q[B]$ identisch gleich. Einsetzen einer Nullstelle $\alpha \in \mathbb F_{q^2}$ des irreduziblen Polynoms $R_{g_1}$ ergibt $R_{g_2}(\alpha) = 0$, also $R_{g_1} = R_{g_2}$ in $\mathbb F_q[B]$. Koeffizientenvergleich von $(B - D_1)^2 + 4C_1 = (B - D_2)^2 + 4C_2$ liefert $D_1 = D_2$ und $C_1 = C_2$ (da $2 \ne 0$). Also enthält $F_b$ **höchstens ein** Element vom Typ (1b).

Zusammen folgt $s = |F_b| \le 1 + 1 = 2$.
- Für alle ungeraden $q \ge 7$ ist $s = (q-1)/2 \ge 3 > 2$: **Widerspruch**.
- Für $q = 5$ ($s = 2$) müsste $F_b$ genau ein Element $(-1, D_1)$ vom Typ (1a) und ein Element $(C_2, D_2)$ vom Typ (1b) enthalten. Nach Verschiebung um $-D_1(x-1)$ sei $D_1 = 0$; dann ist $\mathcal B = \{-2\} \cup \{z \in \mathbb F_5 : z^2 + 1 \in \{2,3\}\} = \{1, 3, 4\}$. Die Symmetrie von $R_{g_2}(B) = (B - D_2)^2 - C_2$ um $D_2$ erzwingt für $\{1,3,4\}$ eindeutig $D_2 = 1$ (denn $2\cdot 1 - 3 \equiv 4$ und $2\cdot 1 - 1 = 1$), und $(3 - 1)^2 - C_2 = 4 - C_2 \in \{2,3\}$ zusammen mit $-C_2 \in \{2,3\}$ erzwingt $C_2 = 2$. Die beiden Elemente $g_1 = (4, 0)$ und $g_2 = (2, 1)$ sind jedoch in $F_b$ unverträglich ($4 \ne 2$, $0 \ne 1$, $4 + 0 \ne 2 + 1$ in $\mathbb F_5$; zweiter Schnittpunkt bei $x = 2$): **Widerspruch**.

### Fall 2: $F_a$ liegt auf $B = B_0$, also $A \in \mathcal A \subseteq \mathbb F_q^*$ mit $|\mathcal A| = r$.

Für festes $g = (C, D) \in F_b$ ($C \ne 0$) durchläuft $\phi(A) = (B_0 - D)^2 + 4CA$ bijektiv $\mathbb F_q \setminus \{(B_0 - D)^2\}$, wenn $A$ über $\mathbb F_q^*$ läuft. Da $(B_0 - D)^2 \notin \mathcal N$, liegen genau $|\mathcal N| = (q-1)/2$ Werte von $A \in \mathbb F_q^*$ in $\mathcal N$. Der Sonderfall ($C = -A$ und $B_0 - D = -2A$) liefert höchstens einen zusätzlichen Wert $A = -C$, und zwar nur für $B_0 - D = 2C$.

Also gilt $r \le (q+1)/2$, sodass $r = (q+1)/2$, $s = (q-1)/2 \ge 2$ (für alle $q \ge 5$) und **für jedes** $(C, D) \in F_b$ die Gleichung $D = B_0 - 2C$ gelten muss. Wähle zwei verschiedene $g_1 = (C_1, D_1), g_2 = (C_2, D_2) \in F_b$. Dann ist $C_1 \ne C_2$ (sonst auch $D_1 = D_2$), und wegen $2 \ne 0$:
$$C_1 - C_2 \ne 0, \qquad D_1 - D_2 = -2(C_1 - C_2) \ne 0, \qquad (C_1 + D_1) - (C_2 + D_2) = -(C_1 - C_2) \ne 0.$$
Das widerspricht der Verträglichkeit in $F_b$ (explizit gilt $g_1(2^{-1}) = g_2(2^{-1})$ mit $2^{-1} \in \mathbb F_q^* \setminus \{1\}$). **Widerspruch** für alle ungeraden $q \ge 5$.

### Fall 3: $F_a$ liegt auf $A + B = K_0$, also $B = K_0 - A$ mit $A \in \mathcal A \subseteq \mathbb F_q^*$, $|\mathcal A| = r$.

Für $g = (C, D) \in F_b$ setze $M := K_0 - D$. Dann ist $B - D = M - A$ und
$$\Delta(f, g) = (M - A)^2 + 4CA = A^2 + 2(2C - M)A + M^2 = (A + 2C - M)^2 + 4C(M - C).$$

- Ist $M = C$ (d. h. $K_0 = C + D$), so ist $\Delta(f, g) = (A + C)^2 \notin \mathcal N$ für alle $A$, und nur der Sonderfall $A = -C$ ist möglich; somit $r \le 1 < (q+1)/2$, Widerspruch.
- Ist $M \ne C$, so tritt der Sonderfall ($A + B = C + D$) nie ein. Setze $Q_g(A) := A^2 + 2(2C - M)A + M^2$ und $k' := 4C(M - C) \ne 0$. Wegen $Q_g(0) = M^2 \notin \mathcal N$ hat jedes $A \in \mathbb F_q$ mit $Q_g(A) \in \mathcal N$ automatisch $A \ne 0$. Mit $z = A + 2C - M$ liefert Lemma 2 daher $r \le n_-(k') \le (q+1)/2$.

Wegen $r \ge (q+1)/2$ folgt $r = (q+1)/2$, $s = (q-1)/2 \ge 2$ (für alle $q \ge 5$), und für jedes $g \in F_b$ gilt $-k' = 4C(C - M) \in \mathcal N$ sowie $\mathcal A = \{A \in \mathbb F_q : Q_g(A) \in \mathcal N\}$. Die Diskriminante von $Q_g$ ist $16C(C - M) = -4k' \in \mathcal N$; daher ist $Q_g$ irreduzibel über $\mathbb F_q$, und $Q_g(A)^{(q-1)/2}$ (Grad $q - 1 < q$) nimmt für jedes $g \in F_b$ dieselben Werte $\pm 1$ auf ganz $\mathbb F_q$ an.

Wie in Fall 1 (1b) folgt für je zwei verschiedene $g_1, g_2 \in F_b$ die Polynomidentität $Q_{g_1} = Q_{g_2}$ in $\mathbb F_q[A]$. Koeffizientenvergleich ergibt
$$M_1^2 = M_2^2 \qquad \text{und} \qquad 2C_1 - M_1 = 2C_2 - M_2 \quad (2 \ne 0).$$
- Falls $M_2 = M_1$: dann $D_2 = D_1$ und $C_2 = C_1$, also $g_1 = g_2$, Widerspruch.
- Falls $M_2 = -M_1$ (mit $M_1 \ne 0$): dann $D_2 - D_1 = 2M_1 \ne 0$, $C_2 - C_1 = -M_1 \ne 0$ und $(C_2 + D_2) - (C_1 + D_1) = M_1 \ne 0$ — unverträglich in $F_b$ (zweiter Schnittpunkt bei $x = 2^{-1}$).

Also ist auch Fall 3 für alle ungeraden $q \ge 5$ unmöglich. $\square$

### Abschluss des Beweises für alle ungeraden $q \ge 7$

Für $q \ge 7$ erzwingt $r \ge (q+1)/2 \ge 4$ nach Lemma 1 die Kollinearität von $F_a$, sodass nach obiger Behauptung **kein** sichtbarer Punkt ein gemischtes $q$-Büschel trägt. Enthielte eine Schicht $S = S_a \sqcup S_b$ sowohl ein $f \in S_a$ als auch ein $g \in S_b$, so wähle man zwei Punkte $u \in f$, $v \in g$ auf verschiedenen sichtbaren Geraden (möglich wegen $q - 1 \ge 2$); der eindeutige Bogen $h \in S$ durch $u$ und $v$ macht entweder $u$ (falls $h \in S_b$) oder $v$ (falls $h \in S_a$) zu einem gemischten Punkt — Widerspruch. Also ist $S = S_a$ oder $S = S_b$, und nach §3 ist $S$ regulär. $\square$

---

## 5. Der Schwellenfall $q = 5$ (einziges lokales Mischbüschel)

Bei $q = 5$ gilt nach §4 ebenfalls: An jedem gemischten Punkt $u = (1,0)$ (o. B. d. A. $r \ge s$) ist $r = 4$ unmöglich (Lemma 1 erzwingt Kollinearität, was nach §4 $r \le 3$ gibt), also $(r, s) = (3, 2)$, und $F_a$ kann nicht kollinear sein. Nach Lemma 1 ist $F_a$ daher ein nicht-kollineares Dreieck $\{(A_1, B_1), (A_1, B_1 + h), (A_1 + h, B_1)\}$ ($h \in \mathbb F_5^*$).

Durch die typbewahrende Normierung $B \mapsto B - (B_1 + h)$ (Addition von $-(B_1 + h)(x - 1)$) und Skalierung $y \mapsto (-h)^{-1} y$ erhält man genau drei Kandidaten:
$$F_a = \{(A_0, 0),\; (A_0 - 1, 1),\; (A_0, 1)\}, \qquad A_0 \in \{2, 3, 4\} \subset \mathbb F_5.$$
Die Bedingung $(\ast)$ über $\mathbb F_5$ ($\mathcal N = \{2, 3\}$) liefert für $(C, D) \in \mathbb F_5^* \times \mathbb F_5$ alle mit $F_a$ verträglichen Typ-$b$-Bögen:
- $A_0 = 4$: nur $(4, 3)$ (zu wenig für $s = 2$).
- $A_0 = 3$: nur $(1, 1)$ und $(2, 2)$ (unverträglich in $F_b$: $1 \ne 2$, $1 \ne 2$, $2 \ne 4$).
- $A_0 = 2$: genau $(1, 3)$ und $(4, 0)$, die in $F_b$ verträglich sind ($1 + 3 = 4 = 4 + 0$, gemeinsame Tangente in $(1,0)$).

Bis auf Automorphismen der Lage gibt es in $PG(2,5)$ also **genau ein** lokales gemischtes $5$-Büschel $P_0$ durch $(1,0)$:
$$F_a = \{2x^2 + 3x,\; x^2 + 4,\; 2x^2 + 4x + 4\}, \qquad F_b = \{4x^{-1} + 3x + 3,\; x^{-1} + 4\}.$$

**Nichtfortsetzbarkeit von $P_0$:**
- Aus der vollständigen Aufzählung aller Schichten in $PG(2,5)$ ([THEOREMS.md](../THEOREMS.md) Nr. 368, auch [`STAERKE5_SS_FABLE.md`](STAERKE5_SS_FABLE.md) §4) ist bekannt, dass in $PG(2,5)$ alle $8$ Schichten regulär sind; $P_0$ setzt sich also zu keiner Schicht fort.
- Unabhängig direkt am konkreten $P_0$: Unter den $80$ übrigen Bögen von $PG(2,5)$, die mit allen fünf Bögen von $P_0$ verträglich sind, bilden genau $4$ Fünfermengen ein zulässiges $5$-Büschel durch $(1,1)$ und genau $3$ ein zulässiges $5$-Büschel durch $(1,2)$; keines der $12$ Paare ist paarweise verträglich.

Damit gilt (R) in $PG(2,q)$ für **alle** ungeraden $q \ge 5$.

---

## Status und Grenzen

- **Belegart:** Für $q \ge 7$ ungerade reiner Handbeweis (noch ohne Fremdgegenlese), gestützt allein auf Segres Satz für $q$-Bögen in $PG(2,q)$ (Literatur). Für $q = 5$ Handreduktion auf das eindeutige lokale Büschel $P_0$, Abschluss über Nr. 368 (und direkte endliche Prüfung auf $[x=1]$).
- **Woran die Argumentation außerhalb von $PG(2,q)$ hängt:** In nicht-desarguesschen Ebenen ungerader Ordnung entfällt Segres Satz (Bögen der Form müssen nicht einmal ergänzbar sein, und selbst für ergänzbare Bögen fehlt die algebraische Darstellung als $cx^2 + mx + t$ bzw. $dx^{-1} + nx + s$ mit Grad-$2$-Diskriminante). Das vorliegende Ergebnis schließt (R) in $PG(2,q)$ ab, liefert aber keinen neuen Schritt für nicht-desarguessche Ebenen.
