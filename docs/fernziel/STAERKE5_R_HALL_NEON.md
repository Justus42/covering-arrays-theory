Außerhalb der Stufen, ungeprüft, kein Status.

# Stärke 5: (R) in Hall-Ebenen ungerader Ordnung

25.12.2026 · Neon · Branch `neon/staerke5-r-hall` (Basis `main`) · Handbeweise (ohne Fremdgegenlese) + Kontrollrechnungen in [`scripts/fernziel/staerke5_r_hall_neon/`](../../scripts/fernziel/staerke5_r_hall_neon/) (`run_all.sh`, `output.txt`, `SHA256SUMS` 4/4 OK, Laufzeit 14,97 s, nur Python-Standardbibliothek).

Bezug: [`STAERKE5_R_PG_NEON.md`](STAERKE5_R_PG_NEON.md) (§3–§5), [`GEGENLESE_R_PG_OPUS.md`](GEGENLESE_R_PG_OPUS.md), [`HELIUM_REPARATUR_ORDNUNG9.md`](HELIUM_REPARATUR_ORDNUNG9.md) (Teil B), [`THEOREMS.md`](../THEOREMS.md) (Nr. 373, 374, 384, 397).

---

## Kurzfassung

1. **(a) Konkreter Fortsetzungsfehler in `Hall(9)`:** In der Lage `(81, {0, 1})` liegt $V = 81 = (0)$ auf der Translationsgeraden $\ell_\infty$ (`Linie 90`), während $a = [y=0]$ und $b = [y=1]$ affine Geraden sind; **$\ell_\infty$ ist also eine der 8 sichtbaren Geraden**. Alle 432 Bögen der Form dieser Lage laufen durch den **eindeutigen Partnerpunkt** $u = 90 = (\infty) = \sigma_D(V)$ auf $\ell_\infty$; alle 8 übrigen sichtbaren Punkte $82, \dots, 89 \in \ell_\infty \setminus \{81, 90\}$ tragen **0 Bögen**. Deshalb existiert für **jedes** der 336 lokalen 9-Büschel an $u = 90$ (alle 288 gemischten und alle 48 reinen) **kein einziger** verträglicher Restbogen unter den übrigen 423 Bögen: Das Hindernis ist global auf $\ell_\infty$ und bricht sofort beim ersten nächsten Punkt. Alle 288 gemischten `(6,3)`/`(3,6)`-Büschel bilden eine einzige Bahn unter $\mathrm{Stab}_{\mathrm{Aut}(\mathcal{H}(9))}(81, \{0, 1\})$ (Ordnung 864) und entstehen ausschließlich aus der **$q = 3$-Anomalie** nicht-vererbter Ovale (insbesondere der Frobenius-Hyperbeln $(x - x_0)^3(y - y_0) = c$, die ab $q \ge 5$ nie mehr Bögen sind).
2. **(b) Globales Argument für alle Hall-Ebenen $\mathcal{H}(q^2)$ ungerader Ordnung ($q \ge 5$):** Für **vererbte** Bögen der Form (solche ohne $\ge 3$-Sekante durch die Derivations-Baer-Teilgerade $D \subset \ell_\infty$) liefert ein elementarer Handbeweis (gestützt allein auf Segres $Q$-Bogen-Satz wie in Nr. 384, plus drei elementare Lemmas A–C über die Derivation) das genaue globale Gegenstück für **alle 5 Lagentypen mit $V \notin D^*$** (insbesondere Typ IIb, das direkte Gegenstück zu `(81, {0, 1})`, sowie Typ Ib und alle affinen Scheitel Typ IIIa–IIIc): **Keine vererbte Schicht existiert**; in Typ IIb tragen alle $q^2 - q - 2$ Punkte von $\ell_\infty \setminus (D \cup \{V, \sigma_D(V)\})$ genau $0$ vererbte Bögen, und an $u = \sigma_D(V)$ gibt es $0$ gemischte vererbte $q^2$-Büschel. Für die beiden Typen mit $V \in D^*$ (Ia, IIa) scheitern überlebende vererbte Kegelschnitte an ihrem Faserüberschuss $e_V(C) \ge (q-1)^2/2 \ge 8 > 2$.
3. **(c) Bruchstelle für unbedingtes (R) und kleinster Testfall `Hall(25)`:** Ein unbedingter Beweis von (R) für beliebige Schichten in $\mathcal{H}(q^2)$ ($q \ge 5$) bricht an genau einer Stelle: **nicht-vererbte $q^2$-Bögen** (deren affiner Teil in $PG(2, q^2)$ mindestens eine $\ge 3$-Sekante durch $D$ besitzt). Paar-Abzählungen lassen bis zu $\Theta(q^3)$ solcher $3$-Sekanten zu, weit jenseits der $O(q)$-Toleranz von Segres Stabilitätssatz. Der kleinste offene Testfall ist **`Hall(25)`** (explizit konstruiert: 12 Lagenbahnen, Summe $211\,575$): In Typ IIb `(625, {0, 1})` sind alle 600 vererbten Kegelschnitt-Bögen (je 300 Typ $a$/$b$, alle durch $u = \sigma_D(V) = 642$) direkt verifiziert und tragen **0 gemischte** (nur 12+12 reine) $25$-Büschel; die scharfe offene Testfrage ist die Existenz nicht-vererbter $25$-Bögen in Typ IIb (an $u = 642$ bzw. auf $\ell_\infty \setminus \{625, 642\}$) und in Typ Ib.

---

## (a) Der konkrete Fortsetzungsfehler in `Hall(9)`

In [`ebenen9.py`](../../scripts/fernziel/helium_ordnung9/ebenen9.py) ist `Hall(9)` als Translationsebene über dem regulären Fastkörper $N_9 = (\mathbb F_9, +, \circ)$ mit $x \circ m = xm$ ($m \in \mathcal S \cup \{0\}$) und $x \circ m = x^3 m$ ($m \in \mathcal N = \{w, 2+w, 2w, 1+2w\}$, $w^2 = 1 + w$) gegeben. Geometrisch ist das die **Derivation von $PG(2, 9)$ entlang der Baer-Teilgeraden** $D = \mathcal N \subset \ell_\infty$:
- Die $6$ Punkte $\{0, \infty\} \cup \mathcal S = \{81, 90, 82, 83, 85, 89\}$ bilden $\ell_\infty \setminus D$ (geerbte Geraden $y = mx + t$ bzw. $x = c$);
- die $4$ Punkte $\{84, 86, 87, 88\}$ ($m \in \mathcal N$) bilden $D^*$ (derivierte Baer-Unterebenen $y = x^3 m + t$).

In der Lage `(V = 81, {a = 0, b = 1})` gilt:
- $V = 81 = (0) \in \ell_\infty \setminus D$, $a = [y = 0]$, $b = [y = 1]$ (zwei parallele geerbte Geraden).
- **Die 8 sichtbaren Geraden** sind die 7 affinen Waagerechten $y = 2, \dots, 8$ (`Linien 2..8`) **und die Translationsgerade $\ell_\infty$ (`Linie 90`)**.
- Der eindeutige Partnerpunkt $u = 90 = (\infty)$ auf $\ell_\infty$ ist die **Baer-Konjugierte** $u = \sigma_D(V) \in \ell_\infty \setminus D$ von $V = (0)$ (in `Hall(9)` bildet `Aut(Hall(9))` der Ordnung $311\,040$ alle 10 Punkte von $\ell_\infty$ transitiv aufeinander ab und zerlegt $\ell_\infty$ imprimitiv in die 5 Paare $\{(81,90), (82,83), (84,87), (85,89), (86,88)\}$; dadurch verschmelzen die ab $q \ge 5$ getrennten Lagentypen $V \in D^*$ und $V \in \ell_\infty \setminus D$ bei $q = 3$ zu einer einzigen Bahn der Länge $10 \cdot \binom{9}{2} = 360$).

### Einheitliches Hindernis: sofortiges Scheitern auf $\ell_\infty$ und an jedem zweiten Punkt

Die vollständige Prüfung in [`verify_hall9_obstruction.py`](../../scripts/fernziel/staerke5_r_hall_neon/verify_hall9_obstruction.py) (auf Basis der exakten Bogenliste aus `helium_ordnung9`) zeigt:

1. **Globales Hindernis auf der sichtbaren Geraden $\ell_\infty$ (`Linie 90`):**
   Alle **432 Bögen der Form** in `(81, {0, 1})` laufen durch den **einen** sichtbaren Punkt $u = 90 \in \ell_\infty$. Jeder der **8 übrigen sichtbaren Punkte**
   $$w \in \ell_\infty \setminus \{81, 90\} = \{82, 83, 84, 85, 86, 87, 88, 89\}$$
   trägt **0 Bögen der Form**. Da eine Schicht auf jeder sichtbaren Geraden durch **jeden** sichtbaren Punkt genau $Q = 9$ Bögen erfordert, existiert in `(81, {0, 1})` überhaupt keine Schicht — weder gemischt noch rein.
2. **Sofortiger Kollaps für jedes einzelne 9-Büschel (nicht einmal ein 10. Bogen ist zulässig):**
   Sei $\mathcal P$ eines der 336 lokalen 9-Büschel durch $u = 90$ (egal ob eines der 288 gemischten oder eines der 48 reinen). Dann ist **kein einziger der 423 übrigen Bögen der Form** mit $\mathcal P$ verträglich (**0/423**):
   - *Dreizeiliger Beweis:* Die 9 Bögen von $\mathcal P$ partitionieren die $7 \cdot 9 = 63$ affinen sichtbaren Punkte auf $y = 2, \dots, 8$. Jeder weitere Bogen $K \notin \mathcal P$ läuft ebenfalls durch $u = 90$ und trifft jede der 7 affinen sichtbaren Geraden in einem bereits von einem $K' \in \mathcal P$ überdeckten Punkt, teilt also mit mindestens einem (tatsächlich jedem affin getroffenen) $K' \in \mathcal P$ mindestens zwei sichtbare Punkte ($90$ und einen affinen Punkt).
   - Äquivalent am **jeden** affinen sichtbaren Punkt $w = (x, y)$ ($y \in \{2, \dots, 8\}$): Alle 48 Bögen durch $w$ laufen auch durch $90$; genau einer liegt in $\mathcal P$, die übrigen 47 teilen $\{w, 90\}$ mit ihm — es gibt **0** verträgliche Bögen durch $w$.
   - Konkrete Maximal-Schnitt-Verteilung der 423 Restbögen gegen $\mathcal P$: für jedes gemischte Büschel exakt `{2: 39, 3: 198, 4: 186}`, für jedes reine Büschel exakt `{2: 81, 3: 162, 4: 180}` (Stichprobe über alle 336 Büschel identisch).
3. **Kontrast zu $PG(2, 5)$ (`STAERKE5_R_PG_NEON.md` §5):** In $PG(2, 5)$ besaß das eindeutige gemischte 5-Büschel $P_0$ noch 80 verträgliche Restbögen sowie 4 zulässige 5-Büschel durch $(1, 1)$ und 3 durch $(1, 2)$ und scheiterte erst an der Verträglichkeit zwischen $(1, 1)$ und $(1, 2)$. In `Hall(9)` `(81, {0, 1})` bricht die Fortsetzung **schon an einem einzigen zweiten Punkt** (0 Bögen auf $\ell_\infty \setminus \{81, 90\}$, 0 verträgliche Bögen an jedem affinen Punkt).

### Symmetrie und Ursprung der 288 gemischten `(6, 3)`/`(3, 6)`-Büschel ($q = 3$-Anomalie)

Der Lagenstabilisator $\mathrm{Stab}_{\mathrm{Aut}(\mathcal{H}(9))}(81, \{0, 1\})$ hat Ordnung $311\,040 / 360 = 864$ und operiert **transitiv** auf:
- allen **432 Bögen** (1 Bahn, Punktstabilisator Ordnung 2),
- allen **288 gemischten 9-Büscheln** (1 Bahn, Stabilisator Ordnung 3),
- allen **48 reinen 9-Büscheln** (1 Bahn, Stabilisator Ordnung 18).

Relativ zum Ausgangsraum $PG(2, 9)$ (vor der Derivation an $D = \mathcal N$) zerfallen die 432 Bögen (ergänzt zu 10-Bögen/Ovalen $O = K \cup \{81, E\}$) exakt in drei Klassen:

| Klasse relativ zu $PG(2, 9)$ | Typ $a$ | Typ $b$ | Max. Kollinearität in $PG(2, 9)$ | Algebraische Form ($y_0 \in \{0, 1\}$) |
| :--- | ---: | ---: | :--- | :--- |
| **Vererbte Kegelschnitte** | 36 | 36 | `2` (0 Mehrsekanten) | $(x - x_0)(y - y_0) = c$, $c \in \mathcal S$ |
| **Frobenius-Hyperbeln** | 36 | 36 | `4` (zwei 4-Sekanten durch $D$) | $(x - x_0)^3(y - y_0) = c$, $c \in \mathcal N$ |
| **Übrige $\mathrm{Aut}(N_9)$-Bilder** | 144 | 144 | `3` (vier 3-Sekanten durch $D$) | Bilder unter $\mathrm{Aut}(N_9)$ ($|\mathrm{Aut}(N_9)| = 6$) |

- **Unter den 72 vererbten Kegelschnitten allein gibt es 0 gemischte 9-Büschel** (und genau 4 rein-$a$ sowie 4 rein-$b$ Büschel) — direkt erzwungen durch `STAERKE5_R_PG_NEON.md` §4 für $PG(2, 9)$.
- **Jedes der 288 gemischten Büschel** mischt alle drei $PG(2, 9)$-Klassen. Am Zeugen aus `HELIUM_REPARATUR_ORDNUNG9.md` ist der Stabilisator der Ordnung 3 exakt die $x$-Translationsgruppe $H = \langle 2 + w \rangle = \{0, 2+w, 1+2w\} \le (\mathbb F_9, +)$, und das `(6, 3)`-Büschel zerfällt in **drei $H$-Bahnen der Länge 3**:
  - 3 vererbte Kegelschnitte (Typ $a$) mit Asymptoten $x_0 \in H$,
  - 3 `pg_max=3`-Bögen (Typ $a$) mit denselben Asymptoten $x_0 \in H$,
  - 3 Frobenius-Hyperbeln (Typ $b$) mit Asymptoten $x_0 \in 2 + H = \{2, 1+w, 2w\}$.

**Warum die Frobenius-Hyperbeln ab $q \ge 5$ verschwinden (4-Zeilen-Beweis):**
In den Koordinaten $D_{\mathrm{norm}} = \{z \in \mathbb F_{q^2}^* : z^{q+1} = 1\}$ (derivierte Geraden $y = \gamma x^q + t$ mit $\gamma \in D_{\mathrm{norm}}$, geerbte Geraden $y = mx + t$ mit $m \notin D_{\mathrm{norm}}$) ist jede Kurve $x^q y = c$ ($c \in \mathbb F_{q^2}^*$) gegen jede derivierte Gerade verträglich ($\gamma(x^q)^2 + t x^q - c = 0$ hat Grad 2 in $x^q$). Eine geerbte Gerade $y = mx$ ($m \ne 0$, $m \notin D_{\mathrm{norm}}$) trifft sie in $m x^{q+1} = c$, also in genau **$q + 1$ Punkten**, sobald $m = c/r \notin D_{\mathrm{norm}}$ für ein $r \in \mathbb F_q^*$ gilt. Da $c/r \in D_{\mathrm{norm}} \iff r^2 = c^{q+1}$ höchstens 2 Lösungen $r \in \mathbb F_q^*$ besitzt, verbleiben mindestens $(q - 1) - 2 = q - 3$ solche geerbten Geraden: für $q = 3$ ist $q - 3 = 0$, aber für **alle ungeraden $q \ge 5$** ist $q - 3 \ge 2$, sodass **keine** Frobenius-Hyperbel ein Bogen in $\mathcal{H}(q^2)$ ist.

---

## (b) Globales Argument für alle Hall-Ebenen ungerader Ordnung $\mathcal{H}(q^2)$

Sei $q \ge 3$ ungerade, $Q = q^2$, und $\mathcal{H}(q^2) = \mathrm{Der}_D(PG(2, q^2))$ die Derivation von $PG(2, q^2)$ an der Baer-Teilgeraden $D = \mathbb F_q \cup \{\infty\} \subset \ell_\infty$ mit Baer-Involution $\sigma_D(z) = z^q$ (und $\sigma_D(\infty) = \infty$). Die affinen Baer-Unterebenen durch $D$ sind die Nebenklassen $B_\alpha + (a, b)$ von $B_\alpha = \{(\alpha s, \alpha t) : s, t \in \mathbb F_q\}$ ($[\alpha] \in \mathbb F_{q^2}^* / \mathbb F_q^*$); sie liefern die $q + 1$ derivierten Punkte $D^*$ auf $\ell_\infty$, während $\ell_\infty \setminus D = \mathbb F_{q^2} \setminus \mathbb F_q$ ($q^2 - q$ Punkte) unverändert bleibt. Die ererbte Kollineationsgruppe aus $\mathrm{Aut}(PG(2, q^2))_D$ enthält alle affinen Translationen, $GL(2, q)$ (wirkt $3$-transitiv auf $D$ und transitiv auf $\ell_\infty \setminus D$), die Skalierungen $(x, y) \mapsto (\lambda x, \lambda y)$ ($\lambda \in \mathbb F_{q^2}^*$, fixieren $\ell_\infty$ punktweise und permutieren $D^*$ transitiv) und den Frobenius $(x, y) \mapsto (x^q, y^q)$.

Wir bezeichnen $\chi: \mathbb F_{q^2}^* \to \{\pm 1\}$ und $\chi_{\mathbb F_q}: \mathbb F_q^* \to \{\pm 1\}$ als die quadratischen Charaktere; es gilt $\chi(z) = \chi_{\mathbb F_q}(z^{q+1})$, $\mathbb F_q^* \subset (\mathbb F_{q^2}^*)^2$, und $-1 \in (\mathbb F_{q^2}^*)^2$ für jedes ungerade $q$.

**Definition.** Ein Bogen der Form $K$ einer Lage $(V, \{a, b\})$ von $\mathcal{H}(q^2)$ heiße **vererbt**, wenn sein affiner Teil $K_{\mathrm{aff}} = K \setminus \ell_\infty$ auch in $PG(2, q^2)$ ein Bogen ist (äquivalent: keine affine Gerade von $PG(2, q^2)$ durch $D$ trifft $K_{\mathrm{aff}}$ in $\ge 3$ Punkten).

### Drei elementare Derivations-Lemmas (ohne Hasse–Weil, ohne Fremdliteratur zu Hall-Ebenen)

**Lemma A (Sekantenkegelschnitte außerhalb von $D$, alle ungeraden $q \ge 3$).**
Sei $C$ ein nicht-ausgearteter Kegelschnitt in $PG(2, q^2)$ mit $C \cap \ell_\infty = \{V, u\} \subset \ell_\infty \setminus D$, und sei $E \in C_{\mathrm{aff}}$ ein beliebiger einzelner Punkt (oder $E = \emptyset$). Dann ist $C_{\mathrm{aff}} \setminus \{E\}$ genau dann ein Bogen in $\mathcal{H}(q^2)$, wenn
$$u = \sigma_D(V) \qquad \text{und alle } q + 1 \text{ Punkte von } D \text{ innere Punkte von } C \text{ sind}$$
(in Standardkoordinaten $(y - Vx)(y - V^q x) = c$: genau für $u = V^q$ und $c \in \mathbb F_{q^2}^* \setminus (\mathbb F_{q^2}^*)^2$). In diesem Fall ist $C_{\mathrm{aff}} \cup \{V, V^q\}$ ein Oval von $\mathcal{H}(q^2)$.

*Beweis.* Verschiebe den Pol von $\ell_\infty$ nach $(0, 0)$, sodass $C: (y - Vx)(y - ux) = c$ ($c \in \mathbb F_{q^2}^*$).

**($\Leftarrow$):** Sei $u = V^q$ und $c \notin (\mathbb F_{q^2}^*)^2$; setze $T = V + V^q \in \mathbb F_q$, $N = V^{q+1} \in \mathbb F_q$. Wähle $\theta \in \mathbb F_{q^2}$ mit $\theta^2 = \omega \in \mathbb F_q \setminus (\mathbb F_q^*)^2$. Für eine derivierte Gerade $\pi = B_\alpha + (a, b)$ schreibe $a/\alpha + s = U + a_1 \theta$, $b/\alpha + t = W + b_1 \theta$ ($U, W, a_1, b_1 \in \mathbb F_q$). Zerlegung von $(W + b_1\theta)^2 - T(U + a_1\theta)(W + b_1\theta) + N(U + a_1\theta)^2 = c/\alpha^2$ in $\theta$- und $1$-Anteil liefert:
$$(2 b_1 - T a_1) W + (2 N a_1 - T b_1) U = \mathrm{Im}(c/\alpha^2), \qquad (W^2 - T U W + N U^2) + \omega(b_1^2 - T a_1 b_1 + N a_1^2) = \mathrm{Re}(c/\alpha^2).$$
Die Koeffizientenmatrix $\begin{pmatrix} 2 & -T \\ -T & 2N \end{pmatrix}$ hat Determinante $4N - T^2 = -(V - V^q)^2 \ne 0$ ($V \notin \mathbb F_q$).
- Ist $(a_1, b_1) = (0, 0)$, so folgt $\mathrm{Im}(c/\alpha^2) = 0$, also $c/\alpha^2 \in \mathbb F_q^* \subset (\mathbb F_{q^2}^*)^2$, im Widerspruch zu $c \notin (\mathbb F_{q^2}^*)^2$: **0 Lösungen**.
- Ist $(a_1, b_1) \ne (0, 0)$, so liefert der $\theta$-Anteil eine nicht-triviale lineare Gleichung in $(U, W)$, die die über $\mathbb F_q$ irreduzible quadratische Form $W^2 - TUW + NU^2 = \mathrm{const}$ in einer echten quadratischen Gleichung einer Variablen schneidet: **$\le 2$ Lösungen**.

**($\Rightarrow$):** Sei $C_{\mathrm{aff}} \setminus \{E\}$ ein Bogen in $\mathcal{H}(q^2)$.

*Schritt 1 (Kein Punkt von $D$ ist äußerer Punkt von $C$).* Angenommen, ein Punkt $P_0 \in D$ sei äußerer Punkt von $C$. Per $PGL(2, q)$-Transitivität auf $D$ sei $P_0 = (\infty)$. Die vertikalen Geraden $x = x_0$ treffen $C$ mit Diskriminante $(V - u)^2 x_0^2 + 4c$; „$(\infty)$ äußerer Punkt“ heißt $-4c \in (\mathbb F_{q^2}^*)^2$, also $c = \gamma^2 \in (\mathbb F_{q^2}^*)^2$. Skalierung $(x, y) \mapsto (\gamma x, \gamma y)$ normiert auf $C: (y - Vx)(y - ux) = 1$.

Für $x \in \mathbb F_q$ setze $f(x) = (x - V)(x - u) \in \mathbb F_{q^2}^*$. Da $|\mathbb F_q| = q \ge 3 > 2$, gibt es nach dem Schubfachprinzip $x_1 \ne x_2 \in \mathbb F_q$ mit $\chi(f(x_1)) = \chi(f(x_2))$, also $f(x_1) f(x_2) \in (\mathbb F_{q^2}^*)^2$. Setze
$$s = \frac{2}{x_2 - x_1} \in \mathbb F_q^*, \qquad t = \frac{x_1 + x_2}{x_2 - x_1} \in \mathbb F_q, \qquad a = t - Vs, \qquad b = t - us.$$
Wegen $V, u \notin \mathbb F_q$ und $s \in \mathbb F_q^*$ gilt $a, b \notin \mathbb F_q$ (insbesondere $a^2, b^2 \ne 1$) und $a - b = (u - V)s \ne 0$. Mit $t - 1 = s x_1$, $t + 1 = s x_2$ und $r := \frac{1 - ab}{a - b}$ folgt die Identität
$$1 - r^2 = \frac{(a - b)^2 - (1 - ab)^2}{(a - b)^2} = \frac{(a^2 - 1)(1 - b^2)}{(a - b)^2} = -\frac{s^4 f(x_1) f(x_2)}{(a - b)^2} \in (\mathbb F_{q^2}^*)^2.$$
Wähle $\delta \in \mathbb F_{q^2}^*$ mit $\delta^{-2} = 1 - r^2$, und setze $M = \frac{V+u}{2}$, $\Delta = \frac{V-u}{2} \ne 0$, $x_0 = r\delta/\Delta$, $y_m = M x_0$. Dann gilt $\delta^2 - \Delta^2 x_0^2 = \delta^2(1 - r^2) = 1$, und die drei paarweise verschiedenen Punkte ($2\delta \ne 0$, $\delta s \ne 0$)
$$T_+ := \big\{(x_0, y_m + \delta),\; (x_0, y_m - \delta),\; (x_0 + \delta s, y_m + \delta t)\big\}$$
liegen sowohl auf $C$ (für den dritten Punkt: $(-\Delta x_0 + \delta a)(\Delta x_0 + \delta b) = \delta^2(a - r)(b + r) = \delta^2(1 - r^2) = 1$) als auch in der derivierten Baer-Unterebene $\pi_+ := B_\delta + (x_0, y_m) \in \mathcal B$.

*Paritätsargument für das Streichen von $E$:* Die Punktspiegelung $\iota(x, y) = (-x, -y)$ erhält $C_{\mathrm{aff}}$ **fixpunktfrei** (da $(0, 0) \notin C$) und bildet $T_+ \subset \pi_+$ auf $T_- := -T_+ \subset \pi_- := -\pi_+ \in \mathcal B$ ab. Ist $T_+ \cap T_- = \emptyset$, so überlebt mindestens eines der beiden Tripel in $C_{\mathrm{aff}} \setminus \{E\}$. Ist $T_+ \cap T_- \ne \emptyset$, so ist $T_+ \cap T_-$ eine $\iota$-invariante Teilmenge von $C_{\mathrm{aff}}$, hat also gerade Größe $\ge 2$; als Geraden von $\mathcal{H}(q^2)$ mit $\ge 2$ gemeinsamen Punkten stimmen $\pi_+$ und $\pi_-$ überein, und $T_+ \cup T_- \subset \pi_+$ hat gerade Größe $> 3$, also $\ge 4$. Nach Streichen von $E$ bleiben $\ge 3$ Punkte in $\pi_+ \cap (C_{\mathrm{aff}} \setminus \{E\})$: Widerspruch.

*Schritt 2 (Alle Punkte von $D$ innerlich $\Rightarrow u = V^q$).* Da $(\infty) \in D$ innerlich ist, gilt $\chi(c) = -1$. Für jedes $m \in \mathbb F_q$ haben die Geraden $y = mx + t$ gegen $C$ die Diskriminante $(V - u)^2 t^2 + 4c(m - V)(m - u)$; „$(m)$ innerlich“ ergibt $\chi(-4c(m - V)(m - u)) = -1$, also $\chi((m - V)(m - u)) = +1$. Über die Norm $\chi(z) = \chi_{\mathbb F_q}(z^{q+1})$ und $m^q = m$ lautet dies
$$P_V(m) \cdot P_u(m) \in (\mathbb F_q^*)^2 \qquad \forall m \in \mathbb F_q,$$
wobei $P_V(X) = (X - V)(X - V^q)$ und $P_u(X) = (X - u)(X - u^q)$ die normierten irreduziblen Minimalpolynome von $V$ bzw. $u$ über $\mathbb F_q$ sind. Wie in `STAERKE5_R_PG_NEON.md` §4 (1b) liefert das Eulersche Kriterium $P_V(m)^{(q-1)/2} = P_u(m)^{(q-1)/2}$ für alle $m \in \mathbb F_q$. Beide Polynome in $\mathbb F_q[X]$ haben Grad $q - 1 < q$, sind also in $\mathbb F_q[X]$ identisch gleich. Einsetzen von $X = V \in \mathbb F_{q^2}$ erzwingt $P_u(V) = 0$, wegen $u \ne V$ also $u = V^q = \sigma_D(V)$. $\square$

**Lemma B (Tangenten-Kegelschnitte an $V \in \ell_\infty \setminus D$, alle ungeraden $q \ge 5$).**
Sei $C$ ein Kegelschnitt in $PG(2, q^2)$, der $\ell_\infty$ in $V \in \ell_\infty \setminus D$ berührt, und $E \in C_{\mathrm{aff}}$ ein beliebiger Punkt. Dann ist $C_{\mathrm{aff}} \setminus \{E\}$ **kein** Bogen in $\mathcal{H}(q^2)$.

*Beweis.* Jeder Punkt $d \in D$ liegt auf der Tangente $\ell_\infty$, ist also äußerer Punkt von $C$ und trägt genau eine affine Tangente von $C$. Die $q + 1 \ge 6$ zugehörigen Berührpunkte auf $C_{\mathrm{aff}}$ sind paarweise verschieden; wähle einen Berührpunkt $P_0 \in C_{\mathrm{aff}} \setminus \{E\}$. Bewege den Schnittpunkt $d \in D$ seiner Tangente per $PGL(2, q)$ nach $(\infty)$ und verschiebe $P_0$ nach $(0, 0)$. Dann lautet $C: x = \alpha(y - Vx)^2$ ($\alpha \in \mathbb F_{q^2}^*$).

Für $\pi = B_\lambda = \{(\lambda s, \lambda t) : s, t \in \mathbb F_q\}$ liefert Einsetzen $s = \alpha\lambda(t - Vs)^2$, also neben $(0, 0)$ für $s \ne 0$ und $w = t/s \in \mathbb F_q$ die Bedingung $(w - V)^2 \in (\alpha\lambda)^{-1}\mathbb F_q^*$. Die Abbildung $w \mapsto [w - V]$ bettet $\mathbb F_q$ injektiv in die zyklische Gruppe $\mathbb F_{q^2}^*/\mathbb F_q^*$ (gerader Ordnung $q + 1$) ein; das Quadrieren auf dieser Gruppe ist exakt $2$-zu-$1$. Zwei Elemente $w_1 \ne w_2 \in \mathbb F_q$ liefern genau dann dieselbe Nebenklasse von $(w - V)^2$, wenn $\big(\frac{w_1 - V}{w_2 - V}\big)^q = -\frac{w_1 - V}{w_2 - V}$, also $w_2 = \frac{Tw_1 - 2N}{2w_1 - T}$ ($T = V+V^q$, $N = V^{q+1}$). Diese Involution hat keinen Fixpunkt in $\mathbb F_q$ (da $P_V$ irreduzibel ist) und bildet nur $w_1 = T/2$ auf $\infty$ ab; die übrigen $q - 1$ Elemente von $\mathbb F_q \setminus \{T/2\}$ zerfallen also in exakt $(q - 1)/2$ Paare $\{w_1, w_2\}$, die zu $(q - 1)/2$ **verschiedenen** Nebenklassen $[\lambda] \in \mathbb F_{q^2}^*/\mathbb F_q^*$ führen. Jedes solche $B_\lambda$ trifft $C_{\mathrm{aff}}$ in **3 Punkten** (darunter $P_0 = (0, 0)$). Für $q \ge 5$ ist $(q - 1)/2 \ge 2$; zwei verschiedene solche derivierte Geraden $B_{\lambda_1}, B_{\lambda_2}$ schneiden sich nur in $P_0 \ne E$, sodass mindestens eine von ihnen $E$ meidet und $C_{\mathrm{aff}} \setminus \{E\}$ in 3 Punkten trifft. $\square$

**Lemma C (Gemischte Sekanten $C \cap \ell_\infty = \{V, d\}$ mit $V \in \ell_\infty \setminus D$, $d \in D$, alle ungeraden $q \ge 5$).**
Sei $C$ ein Kegelschnitt in $PG(2, q^2)$ mit $C \cap \ell_\infty = \{V, d\}$ ($V \in \ell_\infty \setminus D$, $d \in D$), und $E \in C_{\mathrm{aff}}$ ein beliebiger Punkt (oder $E = \emptyset$). Dann ist $C_{\mathrm{aff}} \setminus \{E\}$ **kein** Bogen in $\mathcal{H}(q^2)$.

*Beweis.* Per $PGL(2, q)$ und Translation sei $d = (\infty)$ und $C: x(y - Vx) = c$ ($c \in \mathbb F_{q^2}^*$). Eine waagerechte Sekante $y = y_0$ trifft $C$ in $(x_m \pm \delta, 2Vx_m)$ mit $x_m = y_0/(2V)$ und $\delta^2 = x_m^2 - c/V$. Mit $r := x_m/\delta$ lautet die Existenzbedingung für $\delta \in \mathbb F_{q^2}^*$: $\chi(r^2 - 1) = \chi(c/V)$ (mit $r^2 \ne 1$). Die eindeutige derivierte Baer-Unterebene $\pi_+ = \{(x_m + \delta s, 2Vx_m + \delta t) : s, t \in \mathbb F_q\}$ enthält $(x_m \pm \delta, 2Vx_m)$ und trifft $C$ in einem dritten Punkt $(s, t) \in \mathbb F_q \times \mathbb F_q^*$ genau dann, wenn $rt + st + V(1 - s^2) = 0$.

Für jedes Paar $u_1 \ne u_2 \in \mathbb F_q^*$ setze $w = \frac{2}{u_1 - u_2} \in \mathbb F_q^*$, $s = \frac{u_1 + u_2}{u_1 - u_2} \in \mathbb F_q \setminus \{\pm 1\}$ (wegen $u_1, u_2 \ne 0$), $t = \frac{s^2 - 1}{w} \in \mathbb F_q^*$ und $r = -s + Vw$. Dann gilt $rt + st + V(1 - s^2) = 0$ sowie
$$r^2 - 1 = (Vw - (s + 1))(Vw - (s - 1)) = w^2(V - u_1)(V - u_2) \ne 0,$$
also $\chi(r^2 - 1) = \chi(V - u_1)\chi(V - u_2) = \chi_{\mathbb F_q}(P_V(u_1))\chi_{\mathbb F_q}(P_V(u_2))$. Nach Lemma 2 aus [`STAERKE5_R_PG_NEON.md`](STAERKE5_R_PG_NEON.md) nimmt das irreduzible quadratische Polynom $P_V(u)$ auf $\mathbb F_q$ genau $(q + 1)/2$ Nichtquadrate und $(q - 1)/2$ Quadrate an. Nach Streichen von $u = 0$ bleiben auf $\mathbb F_q^*$ mindestens $(q - 1)/2 \ge 2$ Nichtquadrate und $(q - 3)/2 \ge 1$ Quadrate (für $q \ge 5$). Also nimmt $\chi(V - u_1)\chi(V - u_2)$ auf Paaren $u_1 \ne u_2 \in \mathbb F_q^*$ **beide** Werte $+1$ und $-1$ an und trifft $\chi(c/V)$. Dies liefert ein Tripel $T_+ \subset \pi_+ \cap C_{\mathrm{aff}}$. Da $\iota(x, y) = (-x, -y)$ fixpunktfrei auf $C_{\mathrm{aff}}$ wirkt, sichert dasselbe Paritätsargument wie in Lemma A, dass auch $C_{\mathrm{aff}} \setminus \{E\}$ in mindestens 3 Punkten von $\pi_+$ oder $-\pi_+$ getroffen wird. $\square$

*(Bemerkung zu $q = 3$: In Lemma C ist $(q - 3)/2 = 0$, sodass $\chi_{\mathbb F_3}(P_V(u))$ auf $\mathbb F_3^*$ konstant sein kann — genau dadurch überlebt der Fall `C2` bei $q = 3$ und erzeugt die 144 vererbten vollständigen $9$-Bögen in `Hall(9)` Lage `(81, {0, 90})`.)*

### Hauptsatz für vererbte Bögen und Schichten in $\mathcal{H}(q^2)$ ($q \ge 5$ ungerade)

Die Lagen $(V, \{a, b\})$ von $\mathcal{H}(q^2)$ zerfallen für $q \ge 5$ nach der Lage von $V$ und $\{a, b\}$ relativ zu $\ell_\infty = D^* \sqcup (\ell_\infty \setminus D)$ in 7 Typen:
- **Typ Ib / IIb** ($V \in \ell_\infty \setminus D$, mit $\ell_\infty \in \{a, b\}$ bzw. $\ell_\infty \notin \{a, b\}$),
- **Typ IIIa / IIIb / IIIc** ($V \notin \ell_\infty$ affin; $a, b$ treffen $D^*$ bzw. $\ell_\infty \setminus D$),
- **Typ Ia / IIa** ($V \in D^*$, mit $\ell_\infty \in \{a, b\}$ bzw. $\ell_\infty \notin \{a, b\}$).

**Satz (Globales Hindernis für vererbte Bögen in $\mathcal{H}(q^2)$, alle ungeraden $q \ge 5$).**
Sei $q \ge 5$ ungerade und $\mathcal{H}(q^2) = \mathrm{Der}_D(PG(2, q^2))$.
1. **Typ IIb** ($V \in \ell_\infty \setminus D$, $a, b$ geerbte Geraden, $\ell_\infty$ sichtbar — direktes Gegenstück zu `Hall(9)` `(81, {0, 1})`):
   - Jeder vererbte Bogen der Form, der $\ell_\infty \setminus D$ trifft, läuft durch den **eindeutigen** Punkt $u = \sigma_D(V) \in \ell_\infty \setminus D$; alle $q^2 - q - 2 \ge 18$ übrigen Punkte von $\ell_\infty \setminus (D \cup \{V, \sigma_D(V)\})$ tragen **0** vererbte Bögen der Form.
   - An $u = \sigma_D(V)$ existieren unter den vererbten Bögen der Form **0 gemischte $q^2$-Büschel** (und genau $(q^2 - 1)/2$ rein-$a$ sowie $(q^2 - 1)/2$ rein-$b$ Büschel).
   - **Keine** Schicht dieser Lage kann an allen Punkten von $\ell_\infty \setminus D$ aus vererbten Bögen bestehen; insbesondere existiert **keine vererbte Schicht**.
2. **Typ Ib** ($V \in \ell_\infty \setminus D$, $b = \ell_\infty$, $a$ geerbt):
   - Jeder vererbte Bogen der Form ergänzt sich am **einzigen** Punkt $E = \sigma_D(V) \in \ell_\infty \setminus \{V\}$ (insbesondere $0$ vererbte Typ-$a$-Parabeln und $0$ vererbte vollständige $q^2$-Bögen).
   - Folglich trägt **kein** sichtbarer Punkt ein vererbtes $q^2$-Büschel (alle Bögen durch $u$ und $E$ meiden die Verbindungsgerade $uE$, lassen also höchstens $q^2 - 1$ paarweise disjunkte Bögen auf jeder anderen sichtbaren Geraden zu); es existiert **keine vererbte Schicht**.
3. **Typ IIIa, IIIb, IIIc** ($V$ affin):
   - Wähle einen sichtbaren Punkt $w \in \ell_\infty \setminus D$, dessen Konjugierte $\sigma_D(w)$ ebenfalls sichtbar ist (mindestens $q^2 - q - 4 \ge 16$ solche Punkte existieren).
   - Jeder vererbte Bogen der Form durch $w$ muss **auch** $\sigma_D(w)$ enthalten.
   - In jeder Schicht ist daher **höchstens ein** Bogen durch $w$ vererbt; insbesondere existiert **keine vererbte Schicht**.

*Beweis.* In allen drei Teilen (also allen 5 Lagentypen mit $V \notin D^*$) ist für jeden betrachteten vererbten Bogen $K$ die Menge $A = K \cup \{V\}$ ein **$q^2$-Bogen in $PG(2, q^2)$** (denn $K_{\mathrm{aff}}$ ist nach Voraussetzung ein Bogen in $PG(2, q^2)$, und alle in $A \cap \ell_\infty$ liegenden Punkte liegen in $\ell_\infty \setminus D$, sodass geerbte Geraden durch sie $K_{\mathrm{aff}}$ höchstens einmal treffen). Nach **Segres $Q$-Bogen-Satz** ($Q = q^2 \ge 25 \ge 5$ ungerade) liegt $A$ in einem eindeutigen Kegelschnitt $C$ von $PG(2, q^2)$ mit $A = C \setminus \{E\}$ für einen eindeutigen Punkt $E \in C$.
- In **1 (Typ IIb)** für $u \in \ell_\infty \setminus (D \cup \{V\})$ enthält $C$ die zwei Punkte $\{V, u\} \subset \ell_\infty \setminus D$, und $A_{\mathrm{aff}} = C_{\mathrm{aff}} \setminus \{E\}$ ist ein Bogen in $\mathcal{H}(q^2)$. **Lemma A** erzwingt $u = \sigma_D(V)$ (und alle Punkte von $D$ innerlich). An $u = \sigma_D(V)$ sind alle vererbten Bögen Kegelschnitte von $PG(2, q^2)$, weshalb [`STAERKE5_R_PG_NEON.md`](STAERKE5_R_PG_NEON.md) §4 ($Q = q^2 \ge 25 \ge 7$) jedes gemischte $q^2$-Büschel ausschließt.
- In **2 (Typ Ib)** enthält $C$ den Punkt $V \in \ell_\infty \setminus D$. Wäre $C$ Tangente an $\ell_\infty$, widerspricht dies **Lemma B**; träfe $C$ die Menge $D$, widerspricht dies **Lemma C**; also trifft $C$ die Gerade $\ell_\infty$ in $\{V, u\} \subset \ell_\infty \setminus D$, und **Lemma A** erzwingt $u = \sigma_D(V) = E$.
- In **3 (Typ III)** enthält $C$ den Punkt $w \in \ell_\infty \setminus D$. Nach **Lemmas B, C, A** gilt $C \cap \ell_\infty = \{w, \sigma_D(w)\}$. Da $\sigma_D(w)$ sichtbar ist (nicht auf $a \cup b$), kann $E \in (a \cup b) \setminus \{V\}$ nicht gleich $\sigma_D(w)$ sein, also liegt $\sigma_D(w) \in A \setminus \{V\} = K$. Zwei Bögen einer Schicht durch $w$ können sich nicht zusätzlich in $\sigma_D(w)$ schneiden, daher ist höchstens ein Bogen der Schicht durch $w$ vererbt. $\square$

**Zusatz zu Typ Ia und IIa ($V \in D^*$):**
Für $V \in D^*$ liefert ein vererbter Bogen $K$ (in Typ Ia rein affin; in Typ IIa durch $u \in \ell_\infty \setminus D$) keinen $q^2$-Bogen, sondern einen $(q^2 - 1)$-Bogen in $PG(2, q^2)$ (der für $Q = q^2 \ge 25 \ge 13$ nach Segres $(Q-1)$-Bogen-Satz immer noch in einem Kegelschnitt $C$ mit $\le 2$ fehlenden affinen Punkten liegt). Jede überlebende vererbte Kegelschnittklasse erfüllt für alle ungeraden $q \ge 5$ einen großen Faserüberschuss $e_V(C) := \sum_{\pi \in V} \max(0, |\pi \cap C_{\mathrm{aff}}| - 1)$ über der Parallelklasse $V \in D^*$:
- Für `C3` (vererbte Ovale $C_{\mathrm{aff}} \cup \{u, u^q\}$): nach Qvists Satz liegt $V \in D^*$ auf genau $(q^2 - 1)/2$ affinen Sekanten, also $e_V(C) = (q^2 - 1)/2 \ge 12 > 2$.
- Für `C1` (vollständige $(q^2 - 1)$-Bögen $xy = c$, $c \in \mathcal N$): direkte Diskriminantenzählung mit Lemma 2 ergibt $e_V(C) = (q - 1)^2/2 \ge 8 > 2$.
- Rechnerisch in `verify_hall25_and_lemmas.py` über alle 14 repräsentativen Kegelschnitttypen von $PG(2, q^2)$ bestätigt: $\min e_V(C) = 4$ für $q = 5$ und $\min e_V(C) = 6$ für $q = 7$ (also stets $> 2$), während bei $q = 3$ tatsächlich $\min e_V(C) = 0$ auftritt.

---

## (c) Wo der unbedingte Beweis von (R) bricht, und der kleinste Testfall `Hall(25)`

### Die genaue Bruchstelle

Der Satz in (b) beweist **nicht** unbedingtes **(R)** für beliebige Schichten in $\mathcal{H}(q^2)$ ($q \ge 5$), sondern genau die **vererbte** Fassung („keine vererbte Schicht in den 5 Lagentypen $V \notin D^*$, und insbesondere kein vererbtes gemischtes Büschel in Typ IIb“). Die einzige, aber entscheidende Bruchstelle ist:

> **Offene Lücke:** Ein allgemeiner $q^2$-Bogen $A = K \cup \{V\}$ in $\mathcal{H}(q^2)$ ($q \ge 5$ ungerade) muss **nicht** a priori vererbt sein — sein affiner Teil $A_{\mathrm{aff}}$ darf in $PG(2, q^2)$ auf den $(q + 1) q^2$ affinen Geraden durch $D$ durchaus $\ge 3$-Sekanten besitzen (genau genommen bildet $m \cap A_{\mathrm{aff}}$ auf jeder solchen Geraden $m \cong AG(2, q)$ lediglich einen Bogen in $AG(2, q)$, hat also Größe $\le q + 1$).

Warum lokale Abzählung und Segres Stabilitätssatz diese Lücke allein nicht schließen:
1. **Existenz bei $q = 3$:** In `Hall(9)` existieren nicht-vererbte Ovale (`360/432` Bögen in `(81, {0, 1})`) und nicht-vererbte vollständige $9$-Bögen (`720/864` in `(81, {0, 90})`) tatsächlich. Obwohl wir in (a) und Lemma C gezeigt haben, dass die beiden konkreten `Hall(9)`-Mechanismen (Frobenius-Hyperbeln $x^q y = c$ und `C2`-Sekanten) ab $q \ge 5$ **alle** brechen und $\mathrm{Aut}(\mathcal{H}(q^2))$ für $q \ge 5$ die Menge $D^*$ fixiert, schließt dies bislang keine neuartigen nicht-vererbten $q^2$-Bögen für $q \ge 5$ aus.
2. **Quantitative Barriere für Segre-Stabilität:** Durch jeden Punkt $P \in A_{\mathrm{aff}}$ laufen $q^2 - q$ geerbte Geraden (je $\le 1$ weiterer Punkt von $A_{\mathrm{aff}}$) und $q + 1$ derivierte Baer-Ebenen (je $\le 1$ weiterer Punkt). Folglich liegen zwischen $q - 1$ und $q + 1$ weitere Punkte von $A_{\mathrm{aff}}$ auf den $q + 1$ $PG(2, q^2)$-Geraden durch $P$ nach $D$. Aufsummiert über $P \in A_{\mathrm{aff}}$ ergibt dies
   $$\sum_{i \ge 2} i(i - 1)\, n_i \in \big[(q - 1)|A_{\mathrm{aff}}|,\; (q + 1)|A_{\mathrm{aff}}|\big] \approx q^3,$$
   was bis zu $\approx q^3 / 6$ Dreisekanten ($n_3$) zulässt — weit jenseits der $O(\sqrt{Q}) = O(q)$ Punkte, die man vor Anwendung von Segres Stabilitätssatz in $PG(2, Q)$ streichen dürfte.
3. **Warum `STAERKE5_R_PG_NEON.md` §3–§4 ohne Vererbung nicht greift:** Für nicht-vererbte $q^2$-Bögen entfällt Segres Satz (vollständige $q^2$-Bögen brechen (R1)), und es fehlt die quadratische Normalform $y = cx^2 + mx + t$ bzw. $y = d/x + nx + s$ für das 3-Richtungen-Lemma und das Eulersche Kriterium.

### Kleinster Testfall nach `Hall(9)`: `Hall(25)` ($q = 5$, $Q = 25$)

In [`verify_hall25_and_lemmas.py`](../../scripts/fernziel/staerke5_r_hall_neon/verify_hall25_and_lemmas.py) wurde `Hall(25)` explizit als Derivation von $PG(2, 25)$ an $D = \mathbb F_5 \cup \{\infty\}$ konstruiert ($n = 651$ Punkte/Geraden, Axiome geprüft, `419/500` Desargues-Verletzungen). Die ererbte Kollineationsgruppe (9 geprüfte Erzeuger, Punktbahnen `[6, 20, 625]`, Geradenbahnen `[1, 150, 500]`) zerlegt alle $651 \cdot \binom{26}{2} = 211\,575$ Lagen in exakt **12 Bahnen**:

| Typ | Vertreter `(V, {a, b})` | Bahnlänge | Bemerkung |
| :--- | :--- | ---: | :--- |
| **Typ IIb** | `(625 [inh], {0 [inh], 1 [inh]})` | `6.000` | Direktes Gegenstück zu `Hall(9)` `(81, {0, 1})` |
| **Typ Ib** | `(625 [inh], {0 [inh], 650 [inf]})` | `500` | Direktes Gegenstück zu `Hall(9)` `(81, {0, 90})` |
| **Typ IIa** | `(645 [der], {500 [der], 501 [der]})` | `1.800` | Ab $q = 5$ von Typ IIb getrennt |
| **Typ Ia** | `(645 [der], {500 [der], 650 [inf]})` | `150` | Ab $q = 5$ von Typ Ib getrennt |
| **Typ IIIc (konj.)** | `(0 [aff], {0 [inh], 425 [inh]})` | `6.250` | $625 \cdot 10$ Baer-konjugierte Richtungspaare |
| **Typ IIIc (sonst)** | 3 Bahnen `(0, {0, 25/50/125})` | `3 × 37.500` | Nicht-konjugierte geerbte Richtungspaare |
| **Typ IIIb** | `(0 [aff], {0 [inh], 500 [der]})` | `75.000` | Gemischt geerbt/deriviert |
| **Typ IIIa** | 3 Bahnen `(0, {500, 525/550/625})` | `3.750 + 3.750 + 1.875` | Zwei derivierte Richtungen ($D_6$ auf $D^*$) |

**Direkt geprüfte Befunde an `Hall(25)`:**
- In Typ IIb `(625, {0, 1})` wurden alle **600 vererbten Kegelschnitt-Bögen** (`300` Typ $a$, `300` Typ $b$) direkt an der Inzidenztafel von `Hall(25)` als Ovale verifiziert; alle 600 laufen durch $u = \sigma_D(625) = 642$, und die vollständige Cliquensuche unter diesen 600 Bögen liefert exakt **12 rein-$a$**, **12 rein-$b$** und **0 gemischte $25$-Büschel** (Grad jedes Knotens im Verträglichkeitsgraphen ist `191`).
- Alle `24/24` Frobenius-Hyperbeln $(x - x_0)^5(y - y_0) = c$ scheitern in `Hall(25)` an $6$-Sekanten unter den geerbten Geraden.
- Alle 14 Kegelschnitttypen von $PG(2, 25)$ erfüllen Lemmas A, B, C (inkl. `-1 Punkt`) und $\min e_V(C) = 4 > 2$.

**Schärfste offene Testfragen an `Hall(25)` (als gezielter nächster Rechenschritt):**
1. **Typ IIb `(625, {0, 1})` — nicht-vererbte $25$-Bögen auf $\ell_\infty \setminus \{625, 642\}$:** Existiert ein (notwendig nicht-vererbter) $25$-Bogen in `Hall(25)` durch $V = 625$ und ein $w \in \{626, \dots, 650\} \setminus \{642\}$ (je ein Vertreter in $\ell_\infty \setminus D$ und in $D^*$)? Falls nein, gilt das globale Fortsetzungshindernis aus (a) in `Hall(25)` Typ IIb **unbedingt**.
2. **Typ IIb `(625, {0, 1})` — lokale Reinheit an $u = 642$:** Existiert ein nicht-vererbter $25$-Bogen durch $\{625, 642\}$? Falls nein, gilt in `Hall(25)` Typ IIb sogar **strenge lokale Reinheit** (und `Hall(9)` mit seinen 288 gemischten Büscheln ist eine isolierte $q = 3$-Ausnahme).
3. **Typ Ib `(625, {0, 650})` und Typ Ia `(645, {500, 650})`:** Existiert ein nicht-vererbtes Oval mit Tangente $\ell_\infty$ (Parabel) oder ein nicht-vererbter vollständiger $25$-Bogen?

---

## Belegart und Reproduktion

- **Belegart:**
  - Teil (a): Vollständige Rechnung auf `Hall(9)` (`verify_hall9_obstruction.py`, konsistent mit `helium_ordnung9` / Nr. 397 und Nr. 374) + dreizeiliger kombinatorischer Beweis für `0/423`.
  - Teil (b): Elementarer Handbeweis (Lemmas A, B, C + Satz für alle 5 Lagentypen mit $V \notin D^*$, gestützt auf Segres $Q$-Bogen-Satz; Frobenius-Ausschluss ab $q \ge 5$; Faserüberschuss $e_V(C)$ für `C3`/`C1`), rechnerisch gegengeprüft für $q = 3, 5, 7$; noch ohne Fremdgegenlese.
  - Teil (c): Konstruktion und Bahnenzerlegung von `Hall(25)` sowie Verifikation der 600 vererbten Bögen und `0` gemischten $25$-Büschel vollständig gerechnet (`verify_hall25_and_lemmas.py`); Existenz beliebiger nicht-vererbter $25$-Bögen in `Hall(25)` offen.
- **Reproduktion:**
  ```bash
  ./scripts/fernziel/staerke5_r_hall_neon/run_all.sh
  (cd scripts/fernziel/staerke5_r_hall_neon && sha256sum -c SHA256SUMS)
  ```
- **Verifier-Integrität:** `sha256sum -c verifiers/SHA256SUMS` 3/3 OK; `python3 verifiers/test_verifiers.py` 23/23 OK; `git diff main -- verifiers/` leer. Keine bestehende Datei verändert.

---

## HANDOVER

```text
branch: neon/staerke5-r-hall
base: main
target: (a) Fortsetzungsfehler Hall(9) (81,{0,1}), (b) globales Argument Hall(q^2), (c) Bruchstelle & Hall(25)
files: 6 neu (STAERKE5_R_HALL_NEON.md, staerke5_r_hall_neon/{verify_hall9_obstruction.py,verify_hall25_and_lemmas.py,run_all.sh,output.txt,SHA256SUMS}) / 0 geaendert / geschuetzte Pfade: leer
gate_status: verifiers SHA256 3/3 OK; test_verifiers.py 23/23 OK; git diff main -- verifiers/ leer; staerke5_r_hall_neon SHA256 4/4 OK
deviations: keine (Laufzeit run_all.sh 14.97 s; keine bestehenden Dateien geaendert gemaess Auftrag)
unverified: Fremdgegenlese offen; Lemmas A-C und Satz (b) sind Handbeweise (geprueft fuer q=3,5,7); unbedingtes (R) fuer nicht-vererbte Boegen ab q>=5 offen
repro: ./scripts/fernziel/staerke5_r_hall_neon/run_all.sh (14.97 s); sha256sum output.txt siehe staerke5_r_hall_neon/SHA256SUMS
decision_question: Fremdgegenlese von (a)-(c); danach ggf. gezielter Test auf nicht-vererbte 25-Boegen in Hall(25) Typ IIb (625,{0,1}) und Typ Ib (625,{0,650})
```
