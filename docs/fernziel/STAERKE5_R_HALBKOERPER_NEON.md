# Stärke 5: Übertragbarkeit von (R) auf kommutative Halbkörperebenen ungerader Ordnung

Außerhalb der Stufen, ungeprüft, kein Status.

25.12.2026 · Neon · Basis `main` · Handanalyse ohne Fremdgegenlese (Faktorisierungs- und Nukleusidentitäten an `tw27` und Dickson 81 stichprobenartig rechnerisch gegengeprüft).

Bezug: [`STAERKE5_R_PG_NEON.md`](STAERKE5_R_PG_NEON.md) (§§1–4), [`THEOREMS.md`](../THEOREMS.md) (Nr. 373, 374, 376, 378, 380).

---

## Kurzantwort

**Nein, nicht vollständig — aber der gesamte DO-Sektor am Translationspunkt trägt sogar einfacher als in $PG(2,q)$, und die Bruchstellen lassen sich exakt lokalisieren.**

Für eine **echte** (nicht-desarguessche) kommutative Halbkörperebene $\Pi(K)$ ungerader Ordnung $q = p^n$ ($n \ge 3$) mit Translationspunkt $V = (\infty)$ und Translationsgerade $\ell_\infty$ gilt:

1. **Unbedingter Teil (Satz 1, Lage Typ I: $V = (\infty)$, $a = [x=0]$, $b = \ell_\infty$):**
   - Auf der Menge $\mathcal D$ der DO-Parabelbögen $y = (x \circ A) \circ x + x \circ m + t$ ($A \in N_m(K)^*$, $m, t \in K$) gelten die **Faktorisierung am beliebigen Punkt $u = (x_0, y_0)$** (ohne $x_0$-Normierung!), **Lemma 1** (3-Richtungen-Lemma) und **§3** (reine Schichten sind regulär) **wortgleich und unbedingt** (ohne Satz W und ohne (H-DO)).
   - In jedem gemischten Büschel $F_{\mathrm{DO}} \sqcup F_{\mathrm{rest}}$ mit $|F_{\mathrm{DO}}| \ge \max(4, |N_m(K)|)$ (insbesondere ab $|F_{\mathrm{DO}}| \ge (q+1)/2$) entfallen **§4 Fälle 2 und 3** durch reine Größenzählung wegen $|N_m(K)| - 1 \le \sqrt{q} - 1 < (q+1)/2$ — ohne $F_{\mathrm{rest}}$ überhaupt zu untersuchen.
2. **Bedingter Beweis von (R) am Translationspunkt $V = (\infty)$ (Satz 2):**
   - Unter den drei Voraussetzungen **(E$_{\mathrm{Bogen}}$)** (jeder Bogen der Schicht ist zu einem Oval ergänzbar), **(H-DO)** (jede Parabel an $(V,a)$ und $(V,b)$ ist quadratisch + affin) und **Satz W** gilt **(R)** in allen Lagen mit $V = (\infty)$:
     - **Typ I** ($\{a,b\} = \{[x=c], \ell_\infty\}$): An der Nicht-Scherungsfahne $(V,a)$ gibt es **null** DO-Parabeln (Lemma A), also $S_b = \emptyset$ — **Lemma 2 und ganz §4 werden gar nicht benötigt**; jede Schicht ist $a$-regulär.
     - **Typ II** ($\{a,b\} = \{[x=c_1], [x=c_2]\}$): Beide Fahnen tragen null DO-Parabeln, also $S_a = S_b = \emptyset$ (leer wahr).
3. **Vier genaue Bruchstellen** verhindern einen unbedingten Beweis von (R):
   - **(B1, vor §1)** **Ergänzbarkeit** ($q$-Bogen $\to$ Oval): Satz PL (Nr. 376) gilt nur für Ovale, nicht für vollständige $q$-Bögen.
   - **(B2, §1 & Lemma 1)** **Nicht-DO-Parabeln / Satz W**: Ohne (H-DO) + Satz W bricht die Faktorisierung von $f_1 - f_2$ und damit Lemma 1.
   - **(B3, Lemma 2 & §4 Fall 1)** **Mischung von DO-Bögen ($A = A_0$) mit nicht-DO-Parabeln oder vollständigen $q$-Bögen**: Gegen allgemeines $g \in F_{\mathrm{rest}}$ fehlen sowohl die 2-zu-1-Schranke (Bézout $\le 4$ statt Lemma 2) als auch das Euler-Kriterium / Gradargument in $K[B]$ (Fall 1 (1b)).
   - **(B4, andere Lagen)** **Lagen mit $V \ne (\infty)$**: Bei Typ III ($V \in \ell_\infty \setminus \{(\infty)\}$, $b = \ell_\infty$) greift Satz PL nur an $(V,b)$, nicht an $(V,a)$; bei Typ IV–VI an keiner Fahne.
4. **Kleinster Testfall:**
   - **Ordnung $q = 25$ entfällt**, da jeder endliche Halbkörper der Ordnung $p$ oder $p^2$ ein Körper ist (§1).
   - **Ordnung $q = 27$ (`tw27`)** ist die kleinste echte kommutative Halbkörperebene ungerader Ordnung; dort sind (H-DO) und Satz W an $V = (\infty)$ (Nr. 376) sowie (E$_{\mathrm{Bogen}}$) und (R) (Nr. 369) bereits vollständig erledigt.
   - **Kleinste offene Testfälle für (B1)–(B4):** **Dickson 81** ($q = 81 = 3^4$, $|N_m| = 9$, kleinster offener Fall in Charakteristik $3$) und **Albert 125** ($q = 125 = 5^3$, $|N_m| = 5$, kleinster Fall mit $p \ge 5$, wo Satz W nach Nr. 382/383 bereits gilt und nur (B1), (B2), (B4) offen sind).

---

## 1. Rahmen, Ordnungen und Lagen in kommutativen Halbkörperebenen

Sei $(K, +, \circ)$ ein endlicher kommutativer Halbkörper ungerader Ordnung $q = p^n$ ($p$ ungerade Primzahl). Durch Übergang zum kommutativen Einselement-Isotop $x \circ' y := R_a^{-1}(x) \circ R_a^{-1}(y)$ ($a \ne 0$, $R_a(x) = x \circ a$; Isomorphismus $\Pi(K,\circ) \xrightarrow{\sim} \Pi(K,\circ')$ fest auf $(\infty), [x=0], \ell_\infty$) sei o. B. d. A. ein Einselement $1 \in K$ vorhanden.

**Bemerkung (keine echten Halbkörper der Ordnung $p$ oder $p^2$).** Wegen $1 \in K$ liegt der Primkörper $\mathbb F_p \cdot 1$ in allen Nuklei $N_l = N_r \subseteq N_m := \{c \in K : (x \circ c) \circ y = x \circ (c \circ y)\ \forall x, y \in K\}$. Ist $n = 2$, so hat $K$ über $\mathbb F_p$ eine Basis $\{1, e\}$ mit $e \circ e = \alpha + \beta e$ ($\alpha, \beta \in \mathbb F_p$); die Distributivität erzwingt $K \cong \mathbb F_p[t]/(t^2 - \beta t - \alpha) \cong \mathbb F_{p^2}$. Insbesondere gibt es **keine nicht-desarguessche Halbkörperebene der Ordnung $9$, $25$ oder $49$**. Jeder echte kommutative Halbkörper ungerader Ordnung hat also $n \ge 3$ und $q \ge 27$. Zudem ist $N_m(K)$ ein echter Teilkörper von $K$, sodass $[K : N_m(K)] \ge 2$ und
$$|N_m(K)| \le \sqrt{q}.$$

**Koordinaten und Selbstdualität.** In $\Pi = \Pi(K)$ bestehen die affinen Punkte aus $K \times K$, die Fernpunkte aus $\{(m) : m \in K\} \cup \{(\infty)\}$, die vertikalen Geraden aus $[x = c] = \{(c,y) : y \in K\} \cup \{(\infty)\}$ und die nicht-vertikalen Geraden aus $[m, t] = \{(x, x \circ m + t) : x \in K\} \cup \{(m)\}$. Die Ebene $\Pi(K)$ ist zugleich Translationsebene (Translationsgerade $\ell_\infty$) und duale Translationsebene (Translationspunkt $V = (\infty)$, Elationsgruppe $E_V = \{(x,y) \mapsto (x, y + x \circ d + e)\}$). Wegen der Kommutativität von $\circ$ ist $\Pi(K)$ explizit selbstdual via
$$(x, y) \longleftrightarrow [x, -y]^* = \{Y = X \circ x - y\}, \qquad [m, t] \longleftrightarrow (m, -t), \qquad [x = c] \longleftrightarrow (c), \qquad \ell_\infty \longleftrightarrow (\infty)^*.$$
Für nicht-desarguessches $K$ sind $(\infty)$ der **einzige** Translationspunkt und $\ell_\infty$ die **einzige** Translationsgerade von $\Pi(K)$.

**Klassifikation der Lagen $(V, \{a, b\})$:**

| Lage | Beschreibung | Satz PL an $(V, b)$? | Satz PL an $(V, a)$? |
|---|---|---|---|
| **Typ I** | $V = (\infty)$, $a = [x=c]$ (o. B. d. A. $[x=0]$), $b = \ell_\infty$ | Ja (primal, Scherungsfahne) | Ja (dual via $V = (\infty)$) |
| **Typ II** | $V = (\infty)$, $a = [x=c_1]$, $b = [x=c_2]$ ($c_1 \ne c_2$) | Ja (dual) | Ja (dual) |
| **Typ III** | $V = (m_0) \in \ell_\infty \setminus \{(\infty)\}$, $b = \ell_\infty$, $a$ affin | Ja (primal via $\ell_\infty$) | **Nein** |
| **Typ IV–VI** | $V \ne (\infty)$, weder $a$ noch $b$ ist $\ell_\infty$ | **Nein** | **Nein** |

---

## 2. Was trägt: Unbedingter DO-Sektor an Lage Typ I (Satz 1)

Betrachte Lage **Typ I**: $V = (\infty)$, $a = [x=0]$, $b = \ell_\infty$. Sichtbare Punkte sind $K^* \times K$. Für $A \in N_m(K)^*$ setze
$$Q_A(x) := (x \circ A) \circ x = x \circ (A \circ x).$$
*(Vorsicht: Für $A \in N_m \setminus N_l$ — etwa in Dickson 81 mit $|N_l| = 3 < 9 = |N_m|$ — gilt $(x \circ A) \circ x \ne A \circ (x \circ x)$; nur die mittlere Klammerung liefert eine Parabel.)*

Sei $\mathcal N_A := \{Q_A(x) + x \circ m + t : m, t \in K\}$ das zugehörige DO-Parabelnetz der Fahne $((\infty), \ell_\infty)$ (nach Nr. 376 Satz A(b) ohne Satz W ein Parabelnetz, da $\beta(c) = L_{2A \circ c}$ symmetrisch ist) und
$$\mathcal D := \bigsqcup_{A \in N_m(K)^*} \mathcal N_A|_a$$
die Menge der $(|N_m(K)| - 1) q^2$ DO-Parabelbögen auf $K^*$.

**Satz 1 (Übertragung von Faktorisierung, Lemma 1, §3 und §4 Fällen 2–3 auf $\mathcal D$).** *Sei $(K, +, \circ)$ ein kommutativer Halbkörper mit Eins der ungeraden Ordnung $q \ge 5$, und $\Pi(K)$ in Lage Typ I ($V = (\infty)$, $a = [x=0]$, $b = \ell_\infty$).*

1. *(Faktorisierung ohne $x_0$-Normierung.)* An jedem sichtbaren Punkt $u = (x_0, y_0)$ ($x_0 \in K^*$) hat jeder Bogen $f \in \mathcal D$ durch $u$ die eindeutige Darstellung
   $$f(x) = y_0 + (x - x_0) \circ (A \circ x + B), \qquad A \in N_m(K)^*,\quad B = A \circ x_0 + m \in K.$$
   Zwei verschiedene Bögen $f_1 = (A_1, B_1), f_2 = (A_2, B_2) \in \mathcal D$ durch $u$ teilen genau dann keinen weiteren sichtbaren Punkt in $K^* \setminus \{x_0\}$, wenn mit $\tilde A_i := A_i \circ x_0 \in N_m(K)^* \circ x_0$ gilt:
   $$\tilde A_1 = \tilde A_2 \quad \text{oder} \quad B_1 = B_2 \quad \text{oder} \quad \tilde A_1 + B_1 = \tilde A_2 + B_2.$$
2. *(Reine DO-Schichten — Lemma 1 und §3 tragen 100 %.)* Jede Schicht $S \subseteq \mathcal D$ ist $a$-regulär, genauer $S = \mathcal N_{A_0}|_a$ für ein eindeutiges $A_0 \in N_m(K)^*$.
3. *(Ausschluss der Fälle 2 und 3 in gemischten Büscheln.)* Ist $K$ kein Körper (also $q \ge 27$, $|N_m(K)| \le \sqrt{q}$) und $S = S_{\mathrm{DO}} \sqcup S_{\mathrm{rest}}$ eine beliebige Schicht mit $S_{\mathrm{DO}} = S \cap \mathcal D$, so erzwingt $|F_{\mathrm{DO}}(u)| \ge \max(4, |N_m(K)|)$ an einem sichtbaren Punkt $u$ (insbesondere bereits $|F_{\mathrm{DO}}(u)| \ge (q+1)/2$), dass $F_{\mathrm{DO}}(u)$ kollinear auf einer Geraden **$A = A_0$** (Fall 1) liegt; die Fälle 2 ($B = B_0$) und 3 ($\tilde A + B = K_0$) sind durch reine Größenzählung ausgeschlossen.

*Beweis.*
1. Da in $\Pi(K)$ die Abbildung $x \mapsto x \circ x_0^{-1}$ im Allgemeinen keine Kollineation ist, rechnen wir direkt bei $x_0 \in K^*$. Für $A \in N_m(K)$ und kommutatives $\circ$ gilt
   $$x \circ (A \circ x_0) = (x \circ A) \circ x_0 = x_0 \circ (x \circ A) = x_0 \circ (A \circ x).$$
   Ausmultiplizieren ergibt daher exakt
   $$(x - x_0) \circ (A \circ (x + x_0)) = x \circ (A \circ x) - x_0 \circ (A \circ x_0) = Q_A(x) - Q_A(x_0),$$
   also $f(x) - y_0 = (Q_A(x) - Q_A(x_0)) + (x - x_0) \circ m = (x - x_0) \circ (A \circ x + B)$ mit $B = A \circ x_0 + m$. Für zwei Bögen durch $u$ ist
   $$f_1(x) - f_2(x) = (x - x_0) \circ \big((A_1 - A_2) \circ x + (B_1 - B_2)\big).$$
   Da $K$ nullteilerfrei ist, verschwindet die Differenz für $x \in K^* \setminus \{x_0\}$ genau dann nicht, wenn entweder $A_1 = A_2$ (also $\tilde A_1 = \tilde A_2$), oder $A_1 \ne A_2$ und die eindeutige Lösung $x \in K$ von $(A_1 - A_2) \circ x = -(B_1 - B_2)$ in $\{0, x_0\}$ liegt: $x = 0 \iff B_1 = B_2$; $x = x_0 \iff (A_1 - A_2) \circ x_0 + (B_1 - B_2) = 0 \iff \tilde A_1 + B_1 = \tilde A_2 + B_2$. Da $L_{x_0}$ additiv bijektiv ist, identifiziert $A \mapsto \tilde A = A \circ x_0$ die Menge $N_m(K)^*$ bijektiv mit $N_m(K)^* \circ x_0 \subseteq K^*$.
2. **Lemma 1** aus [`STAERKE5_R_PG_NEON.md`](STAERKE5_R_PG_NEON.md) (§2) verwendet ausschließlich, dass $(K, +)$ eine abelsche Gruppe ohne Elemente der Ordnung $2$ ist ($2a = 0 \Rightarrow a = 0$); sein Beweis gilt wörtlich für Teilmengen $\mathcal M \subseteq K \times K$. Für $S \subseteq \mathcal D$ hat $F_{\mathrm{DO}}(u)$ an jedem sichtbaren Punkt $u = (x_0, y_0)$ die Größe $q \ge 5 \ge 4$, ist also kollinear in $(\tilde A, B)$. Da $\tilde A$ nur $|N_m(K)| - 1 \le q - 1 < q$ Werte annimmt, scheiden $B = B_0$ und $\tilde A + B = K_0$ aus. Also liegt $F_{\mathrm{DO}}(u)$ auf $A = A_0$ mit allen $q$ Werten von $B \in K$, d. h. $f(x) + (x - x_0) \circ \lambda \in S$ für alle $\lambda \in K$. Wähle $f_1 \in S$ (Parameter $A_0$) und zwei verschiedene sichtbare Geraden $x_0 \ne x_1 \in K^*$ (möglich für $q - 1 \ge 4$). Zweimalige Anwendung liefert $f_1(x) + (x - x_0) \circ \lambda + (x - x_1) \circ \mu \in S$ für alle $\lambda, \mu \in K$. Zu gegebenen $m, t \in K$ hat das System $\lambda + \mu = m$, $x_0 \circ \lambda + x_1 \circ \mu = -t$ die eindeutige Lösung $(x_0 - x_1) \circ \lambda = -t - x_1 \circ m$ (da $x_0 - x_1 \ne 0$ und $L_{x_0 - x_1}$ bijektiv ist). Somit enthält $S$ alle $q^2$ Bögen von $\mathcal N_{A_0}|_a$; wegen $|S| = q^2$ gilt $S = \mathcal N_{A_0}|_a$.
3. Ist $r = |F_{\mathrm{DO}}(u)| \ge \max(4, |N_m(K)|)$, so erzwingt Lemma 1 die Kollinearität von $F_{\mathrm{DO}}(u)$. Auf $B = B_0$ und $\tilde A + B = K_0$ liegen je höchstens $|N_m(K)| - 1 < r$ Punkte; wegen $|N_m(K)| - 1 \le \sqrt{q} - 1 < (q+1)/2$ (da $(\sqrt{q}-1)^2 + 2 > 0$) gilt dies stets bei $r \ge (q+1)/2$. Es bleibt nur Fall 1 ($A = A_0$). $\square$

---

## 3. Bedingter Beweis von (R) am Translationspunkt (Lemma A und Satz 2)

Überraschenderweise verschwinden im DO-Sektor eines **echten** kommutativen Halbkörpers sämtliche Typ-$b$-Bögen — dadurch entfallen Lemma 2 und §4 vollständig.

**Lemma A (keine DO-Parabeln an Nicht-Scherungsfahnen bei $V = (\infty)$).** *Sei $(K, +, \circ)$ ein endlicher kommutativer Halbkörper mit Eins ungerader Ordnung $q$, und es gelte Satz W (Nr. 376/380) auf $(K, +)$. Trägt die Fahne $((\infty), [x = c])$ von $\Pi(K)$ für ein $c \in K$ eine DO-Parabel (in Koordinaten der dualen Translationsebene $\Pi(K)^*$), so ist $K$ ein Körper.*

*Beweis.* Unter der expliziten Selbstdualität $\Pi(K) \xrightarrow{\sim} \sigma = \Pi(K)$ aus §1 (mit Qvist, $q$ ungerade) entspricht eine Parabel der Fahne $((\infty), [x = c])$ einem Oval der Translationsebene $\sigma$, das $\ell_\infty^\sigma$ im Punkt $P_c = (c)$ berührt. Nach Satz A(a) (Nr. 376, unter Satz W) erzwingt $T_{DO}(P_c) \ne \emptyset$, dass die Spreizmenge $\Phi_{P_c}$ von $\sigma$ bezüglich der senkrechten Komponente $C_{P_c}$ additiv abgeschlossen ist.

Die Scherung $(X, Y) \mapsto (X, Y - X \circ c)$ von $\sigma$ bildet $P_c$ auf $P_0 = (0)$ ab und fixiert $(\infty)$ sowie $\ell_\infty^\sigma$. Vertauschen der Koordinaten $(X, Y) \mapsto (Y, X)$ bringt $C_{P_0} = K \times \{0\}$ in die Senkrechte $\{0\} \times K$; die übrigen Komponenten werden $K \times \{0\}$ (Steigung $0$) und $\{(X \circ m, X)\} = \{(u, L_m^{-1}(u))\}$ ($m \in K^*$). Also ist $\Phi_{P_0} = \{0\} \cup \{L_m^{-1} : m \in K^*\}$ additiv abgeschlossen.

Sei $u \in K \setminus \{0, 1\}$ und $a := 1 - u \in K \setminus \{0, 1\}$. Da $L_a^{-1} \in \Phi_{P_0}$ und $-I = L_{-1}^{-1} \in \Phi_{P_0}$ ($L_a^{-1} \ne I$), existiert $d \in K^*$ mit $L_a^{-1} - I = L_d^{-1}$. Multiplikation von links mit $L_a$ und von rechts mit $L_d$ liefert $(I - L_a) L_d = L_a$, also $L_u L_d = I - L_u$ und damit $L_u (L_d + I) = L_u L_{d+1} = I$, d. h. $L_u^{-1} = L_{d+1} \in \Phi_\infty := \{L_m : m \in K\}$. Mit $L_1^{-1} = L_1$ folgt $\Phi_{P_0} = \Phi_\infty$.

Für jedes $a \in K \setminus \{0, 1\}$ liegen somit $L_a^{-1}$ und $L_{1-a}^{-1}$ in $\Phi_\infty$; ihre Summe ist $\ne 0$ (sonst $L_a = -L_{1-a} = L_{a-1}$, also $a = a - 1$). Da $\Phi_\infty = \Phi_{P_0}$ unter Addition und Inversion $T \mapsto T^{-1}$ ($T \ne 0$) abgeschlossen ist, liegt $(L_a^{-1} + L_{1-a}^{-1})^{-1}$ in $\Phi_\infty$. Weil $L_{1-a} = I - L_a$ mit $L_a$ kommutiert, gilt
$$(L_a^{-1} + L_{1-a}^{-1}) \cdot (L_a L_{1-a}) = L_{1-a} + L_a = I,$$
also $L_a - L_a^2 = L_a L_{1-a} = (L_a^{-1} + L_{1-a}^{-1})^{-1} \in \Phi_\infty$ und damit $L_a^2 \in \Phi_\infty$. Auswerten bei $1$ ergibt $L_a^2 = L_{a \circ a}$, also $a \circ (a \circ x) = (a \circ a) \circ x$ für alle $a, x \in K$ (für $a \in \{0, 1\}$ trivial). Als endlicher kommutativer alternativer Divisionsring ist $K$ nach Artin–Zorn ein Körper. $\square$

*(Geometrische Kurzform: $\Phi_{P_0}$ additiv abgeschlossen $\Leftrightarrow$ $P_0$ zweiter Scherungspunkt auf $\ell_\infty^\sigma$ $\Leftrightarrow$ $\sigma$ endliche Moufang-Ebene $\Leftrightarrow$ desarguessch.)*

**Satz 2 (Bedingter Beweis von (R) am Translationspunkt).** *Sei $(K, +, \circ)$ ein echter kommutativer Halbkörper mit Eins der ungeraden Ordnung $q = p^n$ ($n \ge 3$), und sei $(V, \{a, b\})$ eine Lage von $\Pi(K)$ mit $V = (\infty)$ (Typ I oder Typ II). Für eine Schicht $S$ dieser Lage gelte:*
- **(E$_{\mathrm{Bogen}}$):** *Jeder Bogen $K_0 \in S$ ist zu einem Oval $K_0 \cup \{V, R\}$ ($R \in (a \cup b) \setminus \{V\}$) ergänzbar.*
- **(H-DO):** *Jede Parabel an den beiden Fahnen $(V, a)$ und $(V, b)$ ist (in den jeweiligen Satz-PL-Koordinaten) quadratisch plus affin.*
- **(Satz W):** *Satz W gilt für alle planaren homogen quadratischen Funktionen auf $(K, +)$.*

*Dann ist $S$ regulär (Typ I: $S = \mathcal N_{A_0}|_a$ für ein $A_0 \in N_m(K)^*$; Typ II: keine solche Schicht existiert).*

*Beweis.* Nach (E$_{\mathrm{Bogen}}$) und Lemma 1 aus Nr. 373 zerfällt $S = S_a \sqcup S_b$ eindeutig in Parabelbögen der Fahne $(V, b)$ und der Fahne $(V, a)$.
- Nach Lemma A trägt keine Fahne $((\infty), [x = c])$ eine DO-Parabel; mit (H-DO) folgt für Typ II sofort $S_a = S_b = \emptyset$, und für Typ I ($a = [x=0]$, $b = \ell_\infty$) sofort $S_b = \emptyset$.
- An $((\infty), \ell_\infty)$ ist $\Pi(K)$ selbst eine Translationsebene mit Spreizmenge $\Phi_\infty = \{L_m : m \in K\}$. Nach Satz PL und Satz A(a)–(b) (Nr. 376, mit (H-DO) und Satz W) ist jede Parabel bis auf Translation $(x,y) \mapsto (x+u, y+v)$ von der Form $f_\beta(x) = \frac{1}{2}\beta(x)(x)$ mit additiv bijektivem $\beta(y) = L_{\tau(y)}$ und $x \circ \tau(y) = y \circ \tau(x)$. Einsetzen von $y = 1$ gibt $\tau(x) = x \circ c$ ($c := \tau(1) \in K^*$); Wiedereinsetzen gibt $x \circ (c \circ y) = (x \circ c) \circ y$, also $c \in N_m(K)^*$. Rücktranslation liefert $f(x) = \frac{1}{2}((x-u)\circ c)\circ(x-u) + v = Q_A(x) + x \circ m + t$ mit $A = \frac{1}{2} c \in N_m(K)^*$, $m = -c \circ u$, $t = \frac{1}{2}(u\circ c)\circ u + v$.
- Daher gilt $S = S_a \subseteq \mathcal D$, und Satz 1 (2) liefert $S = \mathcal N_{A_0}|_a$. $\square$

**Folgerung (`tw27`).** In `tw27` ($q = 27$) sind (H-DO) und Satz W am Translationspunkt $V = (\infty)$ durch Nr. 376 vollständig verifiziert ($|T| = |T_{DO}| = 2$ an $P = \infty$, $|T| = 0$ an allen übrigen 27 Fahnen). Satz 2 beweist dort also unmittelbar **(E$_{\mathrm{Bogen}}$) $\Rightarrow$ (R)** an allen Lagen mit $V = (\infty)$ — ohne Rückgriff auf §4.

---

## 4. Genaue Kartierung der vier Bruchstellen

Die Übertragung von [`STAERKE5_R_PG_NEON.md`](STAERKE5_R_PG_NEON.md) auf $\Pi(K)$ scheitert nicht an einer einzigen Stelle, sondern an vier klar getrennten Hindernissen:

| Baustein aus `STAERKE5_R_PG_NEON.md` | Verhalten in $\Pi(K)$ (echt, $q = p^n$, $n \ge 3$) bei $V = (\infty)$, Typ I | Bruchstelle |
|---|---|---|
| **§1 (Segre Teil 1: $q$-Bogen $\to$ Oval)** | **Bricht** | **(B1)** Satz PL gilt nur für **Ovale** ($(q+1)$-Bögen). Ein vollständiger $q$-Bogen $K_0 \cup \{V\}$ hat in jedem Punkt **zwei** Tangenten (in $V$ sowohl $a$ als auch $b$); Qvist und Lemma Q versagen. Segres Tangentenlemma beruht auf Menelaos/Assoziativität von $\mathbb F_q^*$. |
| **§1 (Segre Teil 2) & Lemma 1** | **Trägt in $\mathcal D$; bricht für nicht-DO-Parabeln** | **(B2)** Ohne (H-DO) + Satz W faktorisiert $f_1(x) - f_2(x)$ für nicht-quadratische planare Parabeln nicht als $(x-x_0)\circ(\text{affin})$. Zwei Ovale $O_1, O_2$ durch $V, u$ mit Tangente $b$ können sich in genau $\{V, u\}$ schneiden ($|O_1 \cap O_2| = 2$ gerade, nach Lemma Q z. B. bei einer gemeinsamen Tangente anderswo), **ohne** gemeinsame Tangente in $u$ und **ohne** $E(O_1) = E(O_2)$: die 3-Richtungen-Bedingung von Lemma 1 fällt weg. |
| **§3 (Reine Schichten)** | **Trägt 100 % in $\mathcal D$** | Keine (im DO-Sektor unbedingt, Satz 1 (2)). |
| **§4 Fälle 2 & 3** | **Trägt sogar einfacher in $\mathcal D$** | Keine (für echte Halbkörper erzwingt $|N_m| - 1 \le \sqrt{q} - 1 < (q+1)/2$ sofort Fall 1, Satz 1 (3)). |
| **Lemma 2 & §4 Fall 1 ($A = A_0$ gegen $F_{\mathrm{rest}}$)** | **Entfällt unter (E$_{\mathrm{Bogen}}$)+(H-DO)+Satz W; bricht gegen allgemeines $g \in F_{\mathrm{rest}}$** | **(B3)** Siehe Analyse unten. |
| **Andere Lagen ($V \ne (\infty)$)** | **Bricht an $(V,a)$ (Typ III) bzw. an beiden Fahnen (Typ IV–VI)** | **(B4)** Satz PL erfordert Translationspunkt $V$ oder Translationsgerade als Tangente. (Bei Typ III liefert Lemma A immerhin $S_a = \emptyset$ im DO-Sektor von $(V, \ell_\infty)$, lässt aber $(V, a)$ unkontrolliert.) |

**Detail zu Bruchstelle (B3) (Lemma 2 und §4 Fall 1).** Angenommen, in Lage Typ I überlebt ein Bogen $g \in F_{\mathrm{rest}}$ (etwa eine hypothetische nicht-DO-Parabel an $(V,a)$ oder ein nicht-ergänzbarer $q$-Bogen) neben $r$ DO-Bögen $f_B(x) = y_0 + (x-x_0)\circ(A_0\circ x + B)$ ($B \in \mathcal B \subseteq K$) aus Fall 1. Da $L_{x - x_0}$ für $x \ne x_0$ bijektiv ist, lautet die Schnittbedingung $f_B(x) = g(x)$ ($x \in K^* \setminus \{x_0\}$) exakt
$$B = \psi_g(x) := L_{x - x_0}^{-1}\big(g(x) - y_0\big) - A_0 \circ x.$$
Damit $g$ mit allen $f_B$ ($B \in \mathcal B$) verträglich ist, muss $\mathcal B \cap \operatorname{Im}(\psi_g) = \emptyset$ gelten, also $r \le q - |\operatorname{Im}(\psi_g)|$. Genau hier brechen beide Werkzeuge aus [`STAERKE5_R_PG_NEON.md`](STAERKE5_R_PG_NEON.md):
1. **Bruch von Lemma 2 (Größenschranke $|\operatorname{Im}(\psi_g)| \ge (q-1)/2$):** In $PG(2,q)$ liefert Bézout $|O_{f_B} \cap O_g| \le 4$ (also höchstens $2$ Schnittpunkte auf $K^* \setminus \{x_0\}$), d. h. $\psi_g$ ist höchstens $2$-zu-$1$, und Lemma 2 zählt exakt $n_-(4C) \le (q+1)/2$. In $\Pi(K)$ fehlt für ein allgemeines Oval oder einen $q$-Bogen $g$ jeder Bézout-Satz: Hat $\psi_g$ Fasern der Größe $\ge 3$, so kann $|\operatorname{Im}(\psi_g)|$ unter $(q-1)/2$ fallen und $r > (q+1)/2$ zulassen.
2. **Bruch von Fall 1 (1b) (Eindeutigkeit von $g$ bei Gleichheit $r = (q+1)/2$):** Selbst wenn $|\operatorname{Im}(\psi_g)| = (q-1)/2$ gilt, gibt es in $\Pi(K)$ weder die Lageninvolution $(x,y) \mapsto (1/x, y/x)$ (eine Parabel an $(V,a)$ ist nach Satz PL nur in *dualen* Koordinaten Graph einer planaren Funktion, nicht primal als $dx^{-1}+nx+s$), noch eine assoziative Gruppe $(K^*,\circ)$, noch das Eulersche Kriterium $R_g(B)^{(q-1)/2} = \pm 1$ oder die Grad-Nullstellenschranke in $K[B]$. Das Polynomidentitäts-Argument aus Fall 1 (1b) hat kein Gegenstück.

---

## 5. Kleinste Testfälle

1. **Warum $q = 25$ kein Testfall ist:** Es gibt keinen echten Halbkörper der Ordnung $25 = 5^2$ (§1); in $PG(2,25)$ ist (R) bereits bewiesen.
2. **Kleinster echter kommutativer Halbkörper: `tw27` ($q = 27 = 3^3$, $|N_m| = 3$):**
   Bereits vollständig erledigt: Satz W und (H-DO) an $V = (\infty)$ gelten nach Nr. 376 (also (E$_{\mathrm{Bogen}}$) $\Rightarrow$ (R) nach Satz 2), und nach Nr. 369 existieren an Typ I überhaupt nur die $1458 = 2 \cdot 27^2$ Bögen aus $\mathcal D$ (also keine vollständigen $27$-Bögen der Form) und an allen anderen Lagen keine Schichten.
3. **Kleinster offener Testfall in Charakteristik $3$: Dickson-Ebene der Ordnung $q = 81 = 3^4$** ($K = \mathbb F_9 \times \mathbb F_9$, $(a,b)\circ(c,d) = (ac + \omega(bd)^3, ad + bc)$, $\omega \in \mathbb F_9^* \setminus (\mathbb F_9^*)^2$; $|N_m| = 9$, $|N_l| = 3$).
   - Nach Satz 1 ist jede Schicht aus den $8 \cdot 81^2 = 52\,488$ Bögen von $\mathcal D$ unbedingt $a$-regulär, und nach Lemma A trägt $((\infty), [x=0])$ unter Satz W keine DO-Parabeln.
   - **Konkrete offene Prüfziele an Dickson 81:**
     - **(B1):** Gibt es an Typ I $((\infty), \{[x=0], \ell_\infty\})$ überhaupt einen nicht-ergänzbaren Bogen der Form (vollständiger $81$-Bogen durch $(\infty)$)?
     - **(B2):** Gibt es an $((\infty), \ell_\infty)$ oder $((\infty), [x=0])$ eine nicht-quadratische Parabel? (In $p = 3$ existieren nicht-DO planare Funktionen; Satz W ist für die Dickson-Parabel in Nr. 376 geprüft, aber (H-DO) ist dort nicht erschöpfend geprüft.)
     - **(B4):** Lagen außerhalb von $V = (\infty)$, insbesondere Typ III ($V \in \ell_\infty \setminus \{(\infty)\}$, $b = \ell_\infty$).
4. **Kleinster offener Testfall in Charakteristik $p \ge 5$: Alberts kommutativer verdrehter Körper der Ordnung $q = 125 = 5^3$** ($x \star y = x^5 y + x y^5$ über $\mathbb F_{125}$, Einselement-Isotop; $|N_m| = 5$).
   - Hier gilt Satz W bereits (Nr. 382 für $n = 3 \le p = 5$ bzw. Nr. 383 für Albert-Monome), sodass Satz 2 die Frage am Translationspunkt rein auf **(B1)** (Ergänzbarkeit von $125$-Bögen) und **(B2)** ((H-DO), Ovalfassung der DO-Vermutung für $p = 5$) zuspitzt.
