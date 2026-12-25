Außerhalb der Stufen, ungeprüft, kein Status.

# Lemma Z: Widerlegung der Vermutung `(Ref_α)` (OA-Verklebung, minimale Sternkette, Sternbrücke)

25.12.2026 · Neon · Lesestand `main @ cb6b561` (nach Merge von `#761`) · Theoriebeitrag (nur neue Datei, keine bestehenden Dateien geändert). Bezug: [`GEGENLESE_259_260_OPUS.md`](GEGENLESE_259_260_OPUS.md) (Teil 2, Punkt 3), [`docs/THEOREMS.md`](../THEOREMS.md) Nr. 305, Nr. 307 (Satz 2a–c mit Gegenlese K2/K3), Nr. 393 (Korollar 1b, verbreitertes Fenster).

---

## 1. Kurzergebnis (Antwort: (c) — `(Ref_α)` ist falsch)

**Frage.** Gilt `(Ref_α)`: Gibt es ein festes $\alpha > 0$, sodass jede geradeneinfache blockierende Schicht $T \subseteq [q]^q$ ($|T| = Q + c_T$, $Q = q^{q-2}$) im Bereich $q \le c_T \le 3(C - 2) Q/q$ ein exaktes $\mathrm{OA}(Q; q-2, q, q)$ $C_0$ besitzt, relativ zu dem alle Komponenten von $T \triangle C_0$ Radius $\le \alpha q$ haben?

**Urteil.**
1. **Vorprüfung von Nr. 307 Satz 2b (§2):** Die Implikation „`(Ref_α)` $\implies M(T) \le C(\alpha) c_T \implies$ `(St_{1/q})`“ gilt **genau dann**, wenn `(Ref_α)` mit drei Präzisierungen gelesen wird: **(i)** festes $\alpha \in (0, \alpha^*)$ mit $\alpha^* \approx 0{,}41747779$ (und $q \ge q_0(\alpha)$); **(ii)** $G_{\le 2}([q]^q)$-Zusammenhangskomponenten $Z_\ell = R_\ell \sqcup A_\ell$ von $T \triangle C_0$; **(iii)** $\operatorname{rad}_H(R_\ell) \le \alpha q$ für den entfernten Teil $R_\ell = Z_\ell \cap (C_0 \setminus T)$ genügt (und wird durch $\operatorname{rad}_H(Z_\ell) \le \alpha q$ impliziert). Dann folgt sogar $M(T) \le \tau(T) \le |A| \le \frac{C(\alpha)+1}{2} c_T$.
2. **Widerlegung — Antwort (c) (§§3–5):** Die Vermutung `(Ref_α)` ist **falsch** (in beiden Radiusfassungen, sowohl für $\operatorname{rad}_H(Z_\ell)$ als auch für das schwächere $\operatorname{rad}_H(R_\ell)$) — für jedes feste $\alpha \in (0, \alpha^*)$ bereits ab **$c_T = 3(q - 2)$** und inklusionsminimal ab **$c_T = \Theta(q^2)$** bis **$c_T = Q/q$** (und via OA-Verklebung $T^{(r)}$ sogar **unbedingt für jedes $\alpha < \frac{1}{2}$**, ohne Rückgriff auf Satz 2b):

| Konstruktion | Überschuss $c_T$ | Voraussetzungen | Inklusionsminimal? | Radiusuntergrenze für **jedes** exakte OA $C_0$ | Matching $M(T)$ |
|---|---|---|---|---|---|
| **Satz 1:** Korang-$r$-Verklebung $T^{(r)}$ ($1 \le r \le q-3$) | $r Q / q^r$ ($r=1$: $Q/q$; $r=2$: $2Q/q^2$) | feldfrei (beliebiges exaktes OA $C_1$, $q \ge r+3$) | **ja** | $\operatorname{rad}_H(R_\ell) \ge \lceil \frac{q-r-2}{2} \rceil$ **unbedingt** (alle $\alpha < \frac{1}{2}$ bei festem $r$) | $M \le \tau \le \frac{r+1}{r} c_T \le 2 c_T$ |
| **Satz 2:** Minimale Sternkette $T_{\mathrm{chain}}^*$ | $(q-2)(m+1) \approx \frac{q^2}{3}$ (bzw. $\approx \frac{2\alpha}{3} q^2$) | feldfrei (beliebiges exaktes OA $C_1$, $q \ge 5$) | **ja** | $\operatorname{rad}_H(R_\ell) > \alpha q$ für alle $\alpha < \alpha^*$, $q \ge q_1(\alpha)$ | $M \le \tau \le \frac{q-1}{q-2} c_T$ |
| **Satz 3:** Sternbrücke $T_{\mathrm{bridge}}$ ($2 \le k \le q-1$) | $(2k-1)(q-2)$ ($k=2$: **$3q - 6$**) | linear über $\mathbb{F}_q$ (Primzahlpotenz $q \ge \max(5, k+1)$) | nein ($q-2$ Brückenpunkte löschbar) | $\operatorname{rad}_H(R_\ell) > \alpha q$ für alle $\alpha < \alpha^*$, $q \ge q_1(\alpha)$; rel. $C_1$: $\lceil (1-\frac{1}{k})q \rceil$ | $M \le \tau \le c_T + k$ |

3. **Folge für `(St_{1/q})` und Lemma Z (§6):** Keine der drei Familien verletzt `(St_{1/q})`: Alle erfüllen sogar $M(T) \le \tau(T) \le |T \setminus C_1| \le 2 c_T$. Widerlegt ist damit **nicht** `(St_{1/q})`, sondern der Zwischenschritt über `(Ref_α)` + Nr. 307 Satz 2b. Die Konstruktionen decken zwei unabhängige Ursachen auf: **(i)** $G_{\le 2}$-Komponenten sind nicht stabil gegen $O(q)$ löschbare Zusatzpunkte (Satz 3), und **(ii)** auch inklusionsminimale Schichten bilden makroskopisch perkolierende $G_{\le 2}$-Komponenten ohne Verlust an $L^1$-Nähe (Sätze 1–2). Das enge Restintervall $q \le c_T < (2+\alpha)q - 7$ (Scharfheit für $|R|=2$ in §6) bleibt an die offene Phantom-/MDS-Frage aus Nr. 305 gekoppelt.

---

## 2. Vorprüfung: Voraussetzungen von Nr. 307 Satz 2b vs. `(Ref_α)`

Notation: $Q = q^{q-2}$. Eine **geradeneinfache blockierende Schicht** ist eine Menge $T \subseteq [q]^q$ mit $|T| = Q + c_T$, Mindestabstand $d_{\min}(T) \ge 2$ (höchstens ein Punkt je achsenparalleler Gerade) und surjektiver Projektion $\pi_I(T) = [q]^{q-2}$ für jedes Spaltenpaar $I \in \binom{[q]}{2}$. Relativ zu einem exakten $\mathrm{OA}(Q; q-2, q, q)$ $C_0$ setzen wir $R := C_0 \setminus T$, $A := T \setminus C_0$ ($|A| - |R| = c_T$) und $Z := T \triangle C_0 = R \sqcup A$.

Ein Abgleich von [`GEGENLESE_259_260_OPUS.md`](GEGENLESE_259_260_OPUS.md) (Teil 2, Punkt 3) mit [`R3_TQ_ST_PACKUNG_GEMINI.md`](R3_TQ_ST_PACKUNG_GEMINI.md) §3 und [`R3_TQ_GEGENLESE_307_DOT.md`](R3_TQ_GEGENLESE_307_DOT.md) (K2, K3) ergibt vier notwendige Präzisierungen:

1. **Schwellenwert $\alpha < \alpha^*$ (entscheidend):** Nr. 307 Satz 2b gilt **nicht** für beliebiges $\alpha > 0$, sondern nur für **festes $\alpha \in (0, \alpha^*)$** und $q \ge q_0(\alpha)$, wobei $\alpha^* \approx 0{,}41747779$ die eindeutige Wurzel von $2\alpha^4 - 6\alpha^3 + 6\alpha^2 - 4\alpha + 1 = 0$ in $(0, \frac{1}{2})$ ist (K2/K3: kein Endpunktsatz bei $\alpha = \alpha^*$). Für die Folgerung $M(T) \le C(\alpha) c_T$ muss `(Ref_α)` daher als „es gibt ein festes $\alpha \in (0, \alpha^*)$ …“ formuliert sein.
2. **Komponentenbegriff ($G_{\le 2}$, nicht $G_2$ und nicht $G(T)$):** In Nr. 307 Satz 2a/2b sind $Z_\ell = R_\ell \sqcup A_\ell$ die Zusammenhangskomponenten von $Z = T \triangle C_0$ im **Abstand-$\le 2$-Graphen $G_{\le 2}([q]^q)$**. Weil jede $2$-Ebene $\pi_I^{-1}(z)$ eine Clique in $G_{\le 2}([q]^q)$ ist, schneidet sie höchstens ein $Z_\ell$; daraus folgt, dass jedes $T_\ell := (C_0 \setminus R_\ell) \cup A_\ell$ selbst eine blockierende Schicht mit $c_\ell := |A_\ell| - |R_\ell| \ge 0$ und $\sum_\ell c_\ell = c_T$ ist. Obwohl in geradeneinfachen Schichten $d_H(A, A) \ge 2$ und $d_H(R, R) \ge 3$ gilt, treten zwischen $A$ und $R$ regulär Abstand-$1$-Kanten auf — genau sie verknüpfen Komponenten in $G_{\le 2}$.
3. **Radiusbegriff ($\operatorname{rad}_H(R_\ell)$ vs. $\operatorname{rad}_H(Z_\ell)$) und Schärfung der Konstanten:** Für nichtleeres $X \subseteq [q]^q$ ist $\operatorname{rad}_H(X) := \min_{x_0 \in [q]^q} \max_{x \in X} d_H(x_0, x)$ (für $R_\ell = \emptyset$ gilt $|A_\ell| + |R_\ell| = c_\ell$ ohne Radiusannahme). Satz 2b verlangt nur $\operatorname{rad}_H(R_\ell) \le \alpha q$ (schwächer als $\operatorname{rad}_H(Z_\ell) \le \alpha q$, da $R_\ell \subseteq Z_\ell$). Gilt dies für alle Komponenten $Z_\ell$ von $T \triangle C_0$ (bei festem $\alpha < \alpha^*$, $q \ge q_0(\alpha)$), so ergibt Satz 2b $\sum_\ell (|A_\ell| + |R_\ell|) \le C(\alpha) c_T$. Da $C_0 \setminus R$ in $G(T)$ unabhängig ist, bildet $A$ eine Knotenüberdeckung von $G(T)$, also folgt sogar
   $$M(T) \le \tau(T) \le |A| = \frac{|A| + |R| + c_T}{2} \le \frac{C(\alpha) + 1}{2}\, c_T \le C(\alpha)\, c_T.$$
   Für $q > \frac{7}{2}(C - 2)(C(\alpha) + 1)$ liegt dies strikt unter der `(St_{1/q})`-Schranke $\frac{q}{7(C-2)} c_T$ aus Nr. 393 Korollar 1b.
4. **Existenz von $C_0$ und Fensterrand:** Für Nicht-Primzahlpotenzen $q$ (z. B. $q = 6$) kann ein exaktes $\mathrm{OA}(Q; q-2, q, q)$ fehlen (K3); unsere Widerlegungen greifen jedoch bereits für alle Primzahlpotenzen (und feldfrei für jedes $q$ mit einem exakten OA). Zum Fensterrand $c_T \le 3(C - 2) Q/q$: Bei $C \in (2, \frac{7}{3})$ ist $3(C-2) < 1$, sodass $c_T = Q/q$ oberhalb des Fensters liegt; für $r = 2$ ($c_T = 2Q/q^2$), für Satz 2 ($c_T \approx q^2/3$) und für Satz 3 ($c_T = 3q - 6$) liegt $c_T$ für **jedes** feste $C > 2$ und alle hinreichend großen $q$ strikt im Fenster $q \le c_T \le 3(C - 2) Q/q$.

Die folgenden Sätze widerlegen `(Ref_α)` bereits für die schwächere, genau zu Satz 2b passende Bedingung $\operatorname{rad}_H(R_\ell) \le \alpha q$ (und damit erst recht für $\operatorname{rad}_H(Z_\ell) \le \alpha q$).

---

## 3. Satz 1: Korang-$r$-OA-Verklebung $T^{(r)}$ ($c_T = r Q / q^r$, feldfrei, inklusionsminimal)

Für $x \in [q]^q$, $i \in [q]$ und $s \in [q]$ bezeichnet $x[i \leftarrow s]$ das aus $x$ durch Ersetzen der $i$-ten Koordinate durch $s$ entstehende Wort.

**Satz 1 (OA-Verklebung in Kodimension $r$).** *Sei $q \ge 4$, $C_1 \subseteq [q]^q$ ein beliebiges (nicht notwendig lineares) exaktes $\mathrm{OA}(Q; q-2, q, q)$ und $1 \le r \le q - 3$. Wähle zwei verschiedene Symbole $0 \neq 1 \in [q]$ und eine fixpunktfreie Permutation $\sigma : [q] \to [q]$. Setze für $a \in [q]^r$ den Teilwürfel $H_a := \{x \in [q]^q : (x_1, \dots, x_r) = a\}$ sowie*
$$R := C_1 \cap H_{0^r}, \qquad A_i := \{x[i \leftarrow 1] : x \in R\} \;\; (1 \le i \le r), \qquad A_{r+1} := \{x[r+1 \leftarrow \sigma(x_{r+1})] : x \in R\}.$$
*Dann gilt für $T^{(r)} := (C_1 \setminus R) \cup A_1 \cup \dots \cup A_{r+1}$:*
1. *$T^{(r)}$ ist eine geradeneinfache, **inklusionsminimale** blockierende Schicht mit Überschuss $c_{T^{(r)}} = r \frac{Q}{q^r}$.*
2. *Für **jedes** exakte $\mathrm{OA}(Q; q-2, q, q)$ $C_0 \subseteq [q]^q$ besitzt $T^{(r)} \triangle C_0$ eine $G_{\le 2}$-Komponente $Z_\ell = R_\ell \sqcup A_\ell$ mit*
   $$|R_\ell| \ge 2^{q - r - 2}, \qquad |A_\ell| \ge 2^{q - r - 2}, \qquad \operatorname{rad}_H(R_\ell) \ge \left\lceil \frac{q - r - 2}{2} \right\rceil, \qquad \operatorname{rad}_H(Z_\ell) \ge \left\lceil \frac{q - r - 1}{2} \right\rceil.$$
   *(Relativ zu $C_0 = C_1$ gilt sogar exakt $\operatorname{rad}_H(R) = q - r$.) Insbesondere verletzt $T^{(r)}$ für jedes feste $r \ge 1$ die Vermutung `(Ref_α)` **unbedingt für jedes $\alpha < \frac{1}{2}$** und alle hinreichend großen $q$, ohne Benutzung von Nr. 307 Satz 2b.*
3. *Für die Matchingzahl und Knotenüberdeckung gilt*
   $$\frac{\lfloor (r+1)/2 \rfloor}{r}\, c_{T^{(r)}} \le M(T^{(r)}) \le \tau(T^{(r)}) \le \frac{r + 1}{r}\, c_{T^{(r)}} \le 2\, c_{T^{(r)}}.$$

*Geometrische Deutung ($r = 1$).* Mit $C_2 := \sigma_2(C_1)$ (Anwendung von $\sigma$ in Koordinate $2$) ist $T^{(1)} = (C_1 \setminus H_0) \cup (C_2 \cap H_0) \cup A_1$ die exakte Verklebung zweier disjunkter OAs $C_1, C_2$ entlang der Hyperebene $H_0$, versiegelt durch die Naht $A_1 \subseteq H_1$ der Größe $Q/q$ (bei linearem $C_1 = \ker H$ ein Korang-$3$-Lift in $\mathbb{F}_q^3$). Für $r = 2$ liegt $c_{T^{(2)}} = 2 Q/q^2$ für **jedes** feste $C > 2$ ab $q > \max(4, \frac{2}{3(C-2)})$ sowohl im alten `(St)`-Fenster als auch im verbreiterten `(St_{1/q})`-Fenster.

**Beweis.**
*Zu 1 (Größe, Geradeneinfachheit, Blockierung, Minimalität).*
- *Disjunktheit und Größe:* Da $C_1$ Stärke $q - 2 \ge r$ hat, ist $|R| = Q/q^r$. Die Mengen $A_1, \dots, A_r, A_{r+1}$ liegen in den paarweise disjunkten Teilwürfeln $H_{e_1}, \dots, H_{e_r}, H_{0^r}$ (wobei $e_i$ der $i$-te Einheitsvektor in $[q]^r$ ist). Jeder Punkt $w \in A_i$ ($1 \le i \le r+1$) hat Abstand $1$ zu seinem Urbild $x \in R \subseteq C_1$, liegt also wegen $d_{\min}(C_1) = 3$ nicht in $C_1$. Somit sind $C_1 \setminus R, A_1, \dots, A_{r+1}$ paarweise disjunkt und $|T^{(r)}| = Q - |R| + (r+1)|R| = Q + r Q/q^r$.
- *Geradeneinfach ($d_{\min}(T^{(r)}) \ge 2$):* Innerhalb $C_1 \setminus R$ und innerhalb jedes $A_i$ (Isometrie von $R$) ist der Mindestabstand $\ge 3$. Für $u \in C_1 \setminus R$ und $w \in A_i$ (Urbild $x \in R$) gilt $u \neq x \in C_1$, also $d_H(u, w) \ge d_H(u, x) - 1 \ge 2$. Für $w \in A_i$ (Urbild $x \in R$) und $w' \in A_j$ (Urbild $x' \in R$) mit $1 \le i < j \le r+1$ gilt: bei $x = x'$ ist $\Delta(w, w') = \{i, j\}$, also $d_H(w, w') = 2$; bei $x \neq x'$ liegt $\Delta(x, x')$ ganz in $\{r+1, \dots, q\}$ mit Größe $\ge 3$. Für $j \le r$ unterscheiden sich $w, w'$ in $i, j$ und ganz $\Delta(x, x')$ ($d_H \ge 5$); für $j = r+1$ unterscheiden sie sich in $i$ ($1 \neq 0$) und mindestens $|\Delta(x, x')| - 1 \ge 2$ Koordinaten aus $\{r+1, \dots, q\}$ ($d_H \ge 3$).
- *Blockierung:* Fixiere $I \in \binom{[q]}{2}$ und $z \in [q]^{q-2}$. Trifft $I$ die Menge $\{1, \dots, r+1\}$ in einem Index $i$, so gilt $\pi_I(A_i) = \pi_I(R)$, und $(C_1 \setminus R) \cup A_i$ surjektiert bereits auf $[q]^{q-2}$. Ist $I \cap \{1, \dots, r+1\} = \emptyset$, so legt $z$ die Koordinaten $z_1, \dots, z_{r+1}$ fest. Für $(z_1, \dots, z_r) \neq 0^r$ liegt das eindeutige $x \in C_1$ mit $\pi_I(x) = z$ in $C_1 \setminus R \subseteq T^{(r)}$. Für $(z_1, \dots, z_r) = 0^r$ bilde $z'$ aus $z$ durch Ersetzen von $z_{r+1}$ durch $\sigma^{-1}(z_{r+1})$; das eindeutige $x \in C_1$ mit $\pi_I(x) = z'$ liegt in $R$, und sein Bild $w \in A_{r+1}$ erfüllt $\pi_I(w) = z$.
- *Inklusionsminimalität ($r \le q - 3 \implies \{q-1, q\} \cap \{1, \dots, r+1\} = \emptyset$):*
  - $w \in A_{r+1}$ ist in $\pi_{\{q-1, q\}}^{-1}(\pi_{\{q-1, q\}}(w)) \subseteq H_{0^r}$ eindeutig, da nur $A_{r+1}$ den Teilwürfel $H_{0^r}$ trifft und dort ein exaktes OA bildet.
  - $w \in A_i$ ($1 \le i \le r$, Urbild $x \in R$) ist eindeutig in $P := \pi_{\{i, q\}}^{-1}(\pi_{\{i, q\}}(x))$: Der eindeutige Punkt von $C_1$ in $P$ ist $x \notin T^{(r)}$; jedes $A_j$ ($j \le r, j \neq i$) hat $x_j = 1 \neq 0$; jedes $w' \in A_i \cap P$ hat dasselbe Urbild $x' = x$; ein $w' \in A_{r+1} \cap P$ (Urbild $x' \in R$) hätte $x'_j = x_j$ für alle $j \notin \{r+1, q\}$ (auch in $i$, da $x'_i = 0 = x_i$), also $d_H(x', x) \le 2$ trotz $x'_{r+1} = \sigma^{-1}(x_{r+1}) \neq x_{r+1}$, Widerspruch zu $d_{\min}(C_1) = 3$.
  - $u \in C_1 \setminus R$: Liegt $(u_1, \dots, u_r) \notin \{0^r, e_1, \dots, e_r\}$, so trifft kein $A_i$ den Teilwürfel $H_{(u_1, \dots, u_r)}$, also ist $u$ eindeutig in $\pi_{\{q-1, q\}}$. Gilt $(u_1, \dots, u_r) = e_i$, so ist $u$ eindeutig in $\pi_{\{i, r+1\}}$: Kein $A_j$ ($j \le r, j \neq i$) trifft diese Faser (da $x_j = 1 \neq 0 = u_j$), und ein $w \in (A_i \cup A_{r+1})$ (Urbild $x \in R$) in dieser Faser hätte $\pi_{\{i, r+1\}}(x) = \pi_{\{i, r+1\}}(w) = \pi_{\{i, r+1\}}(u)$, also $d_H(x, u) \le 2$ trotz $x \neq u \in C_1$, Widerspruch.

*Zu 2 (Ausschluss jedes exakten OA $C_0$).* Sei $C_0 \subseteq [q]^q$ ein beliebiges exaktes $\mathrm{OA}(Q; q-2, q, q)$. Wir zeigen zuerst: Es existiert ein $a \in [q]^r \setminus \{e_1, \dots, e_r\}$ mit $C_0 \cap H_a \neq T^{(r)} \cap H_a$.

Angenommen, $C_0 \cap H_a = T^{(r)} \cap H_a$ für alle $a \in [q]^r \setminus \{e_1, \dots, e_r\}$. Wähle ein $w \in A_{r+1} = C_0 \cap H_{0^r}$ (Urbild $x \in R$). Für jedes $j \in \{r+2, \dots, q\}$ (mindestens $q - r - 1 \ge 2$ Indizes) sei $u^{(j)} \in C_1$ der eindeutige Punkt mit $\pi_{\{1, j\}}(u^{(j)}) = \pi_{\{1, j\}}(w)$. Da $1, j \notin \{2, \dots, r\}$, gilt $(u^{(j)}_2, \dots, u^{(j)}_r) = 0^{r-1}$.
- $u^{(j)}_1 \neq 0$: Sonst stimmt $u^{(j)}$ mit $w$ auf $[q] \setminus \{j\}$, also mit $x$ auf $[q] \setminus \{r+1, j\}$ überein ($d_H(u^{(j)}, x) \le 2$) bei $u^{(j)}_{r+1} = \sigma(x_{r+1}) \neq x_{r+1}$, Widerspruch zu $d_{\min}(C_1) = 3$.
- Höchstens ein $j \in \{r+2, \dots, q\}$ hat $u^{(j)}_1 = 1$: Aus $u^{(j)}_1 = u^{(j')}_1 = 1$ ($j \neq j'$) folgt, dass $u^{(j)}$ und $u^{(j')}$ auf $[q] \setminus \{j, j'\}$ übereinstimmen, also $u^{(j)} = u^{(j')}$ (wegen $d_{\min}(C_1) = 3$); dann stimmt $u^{(j)}$ mit $w$ auf $[q] \setminus \{1\}$ und daher mit $x$ auf $[q] \setminus \{1, r+1\}$ überein ($d_H(u^{(j)}, x) \le 2$) bei $u^{(j)}_1 = 1 \neq 0 = x_1$, Widerspruch.

Wegen $|\{r+2, \dots, q\}| \ge 2$ existiert also ein $j$ mit $\gamma := u^{(j)}_1 \notin \{0, 1\}$. Für $a := (\gamma, 0, \dots, 0) \notin \{0^r, e_1, \dots, e_r\}$ gilt damit $u^{(j)} \in C_1 \cap H_a = T^{(r)} \cap H_a = C_0 \cap H_a \subseteq C_0$. Zugleich liegt $w \in C_0 \cap H_{0^r} \subseteq C_0$ mit $\pi_{\{1, j\}}(w) = \pi_{\{1, j\}}(u^{(j)})$ und $w_1 = 0 \neq \gamma = u^{(j)}_1$, also $1 \le d_H(w, u^{(j)}) \le 2$, im Widerspruch zu $d_{\min}(C_0) = 3$.

Damit existiert ein $a \in [q]^r \setminus \{e_1, \dots, e_r\}$ mit $U := C_0 \cap H_a \neq V := T^{(r)} \cap H_a$. In $H_a \cong [q]^n$ ($n := q - r \ge 3$) sind sowohl $U$ als auch $V$ (für $a = 0^r$ ist $V = A_{r+1}$, sonst $V = C_1 \cap H_a$) exakte $\mathrm{OA}(q^{n-2}; n-2, n, q)$. Wähle eine $G_{\le 2}$-Komponente $W$ von $U \triangle V \neq \emptyset$ in $H_a$ und sei $Z_\ell = R_\ell \sqcup A_\ell$ die $W$ enthaltende $G_{\le 2}$-Komponente von $T^{(r)} \triangle C_0$ in $[q]^q$ ($U \cap W \subseteq R_\ell$, $V \cap W \subseteq A_\ell$). Da jede $2$-Ebene in $H_a$ eine Clique in $G_{\le 2}(H_a)$ ist, hat $f := \mathbf{1}_{U \cap W} - \mathbf{1}_{V \cap W} \not\equiv 0$ alle $(n-2)$-Marginalen $0$ in $[q]^n$. Nach dem Nullmarginalen-Lemma (Nr. 307 Satz 2c, Beweis zu 3) gilt:
- $|R_\ell| \ge |U \cap W| \ge 2^{n-2} = 2^{q-r-2}$ und $|A_\ell| \ge |V \cap W| \ge 2^{q-r-2}$.
- Zu beliebigem $x \in U \cap W$ existiert $y \in W$ mit $d_H(x, y) \ge n - 1 = q - r - 1$ (also $\operatorname{diam}_H(Z_\ell) \ge q - r - 1$). Liegt $y \in U \cap W$, so gilt bereits $\operatorname{diam}_H(R_\ell) \ge q - r - 1$. Liegt $y \in V \cap W$, so stimmen $x, y$ auf höchstens einer aktiven Koordinate aus $\{r+1, \dots, q\}$ überein; wähle ein Paar $I \subseteq \{r+1, \dots, q\}$, das diese höchstens eine Koordinate enthält. Aus $\pi_I(f) = 0$ und $f(y) = -1$ folgt die Existenz eines $z \in U \cap W$ mit $\pi_I(z) = \pi_I(y)$; dann stimmt $z$ auf allen $n - 2$ aktiven Koordinaten außerhalb $I$ mit $y$ überein, und alle diese liegen in $\Delta(x, y)$, also $d_H(x, z) \ge n - 2 = q - r - 2$.

Mit $\operatorname{rad}_H(X) \ge \lceil \operatorname{diam}_H(X)/2 \rceil$ folgen $\operatorname{rad}_H(R_\ell) \ge \lceil (q - r - 2)/2 \rceil$ und $\operatorname{rad}_H(Z_\ell) \ge \lceil (q - r - 1)/2 \rceil$.

*Zusatz für $C_0 = C_1$:* Für beliebiges Zentrum $w \in [q]^q$ gibt es $(q-1)^{q-r-2}$ Wahlen von $(x_{r+1}, \dots, x_{q-2}) \in \prod ([q] \setminus \{w_i\})$, jede legt $(x_{q-1}, x_q)$ in $R = C_1 \cap H_{0^r}$ eindeutig fest; höchstens je $(q-1)^{q-r-3}$ davon erfüllen $x_{q-1} = w_{q-1}$ bzw. $x_q = w_q$. Wegen $(q-1)^{q-r-2} - 2(q-1)^{q-r-3} = (q-3)(q-1)^{q-r-3} > 0$ (für $q \ge 4$) existiert $x \in R$ mit $d_H(w, x) \ge q - r$. Da $w = 0^q \in H_{0^r}$ Abstand $\le q - r$ zu ganz $R$ hat, gilt exakt $\operatorname{rad}_H(R) = q - r$.

*Zu 3 (Matchingzahl).* Da $C_1 \setminus R$ in $G(T^{(r)})$ unabhängig ist, bildet $A = A_1 \cup \dots \cup A_{r+1}$ eine Knotenüberdeckung der Größe $(r+1)|R| = \frac{r+1}{r} c_{T^{(r)}}$. Umgekehrt bilden für jedes $x \in R$ die $r+1$ Bilder in $A_1, \dots, A_{r+1}$ eine Clique $K_{r+1}$ in $G(T^{(r)})$, was $\lfloor (r+1)/2 \rfloor |R|$ paarweise disjunkte Kanten liefert. $\square$

---

## 4. Satz 2: Minimale Sternkette $T_{\mathrm{chain}}^*$ ($c_T = \Theta(q^2)$, feldfrei, inklusionsminimal)

Satz 1 zeigt das Scheitern von `(Ref_α)` bei $c_T = r Q/q^r$ (exponentiell in $q$ bei festem $r$). Die folgende Konstruktion senkt $c_T$ bei **erhaltener Inklusionsminimalität und Feldfreiheit** bis auf quadratisches $c_T = \Theta(q^2)$.

**Satz 2 (Minimale Sternkette).** *Sei $q \ge 5$, $C_1 \subseteq [q]^q$ ein beliebiges exaktes $\mathrm{OA}(Q; q-2, q, q)$ und $1 \le m \le \lfloor (q - 1)/3 \rfloor$. Dann existiert eine geradeneinfache, **inklusionsminimale** blockierende Schicht $T_{\mathrm{chain}}^* \subseteq [q]^q$ mit Überschuss*
$$c_{T_{\mathrm{chain}}^*} = (q - 2)(m + 1)$$
*und Matchingzahl*
$$\left\lfloor \frac{q - 1}{2} \right\rfloor (m + 1) \le M(T_{\mathrm{chain}}^*) \le \tau(T_{\mathrm{chain}}^*) \le (q - 1)(m + 1) = \frac{q - 1}{q - 2}\, c_{T_{\mathrm{chain}}^*},$$
*sodass $T_{\mathrm{chain}}^* \triangle C_1$ eine einzige $G_{\le 2}$-Komponente $Z_1 = R \sqcup A$ mit $\operatorname{diam}_H(R) = 3m$ und $\operatorname{rad}_H(R) \ge \lceil 3m/2 \rceil$ bildet.*

*Insbesondere widerlegt $T_{\mathrm{chain}}^*$ mit $m = \lfloor 2\alpha q / 3 \rfloor + 1$ (für festes $\alpha \in (0, \alpha^*)$, $c_T \approx \frac{2\alpha}{3} q^2$) bzw. mit $m = \lfloor (q-1)/3 \rfloor$ ($c_T \approx \frac{1}{3} q^2$, gleichzeitig für alle $\alpha < \alpha^*$) die Vermutung `(Ref_α)` für jedes feste $\alpha \in (0, \alpha^*)$ und alle $q \ge q_1(\alpha)$.*

**Beweis.**
*Konstruktion von $R$ (feldfrei).* Fixiere ein $x^{(0)} \in C_1$. Für $r = 0, \dots, m - 1$ konstruieren wir $x^{(r+1)} \in C_1$ aus $x^{(r)}$, indem wir die $q - 2$ Koordinaten außerhalb $\{3r+2, 3r+3\}$ festlegen: gleich $x^{(r)}$ außerhalb von $\{3r+1, 3r+2, 3r+3\}$, und in Koordinate $3r+1$ auf ein beliebiges Symbol $\neq x^{(r)}_{3r+1}$. Weil $C_1$ Stärke $q - 2$ hat, existiert ein eindeutiges solches $x^{(r+1)} \in C_1$; wegen $d_{\min}(C_1) = 3$ und $x^{(r+1)}_{3r+1} \neq x^{(r)}_{3r+1}$ gilt exakt $\Delta(x^{(r)}, x^{(r+1)}) = \{3r+1, 3r+2, 3r+3\}$. Da diese $m$ Dreierblöcke paarweise disjunkt sind und in $\{1, \dots, q-1\}$ liegen (Koordinate $q$ bleibt unberührt!), gilt $d_H(x^{(r)}, x^{(s)}) = 3|r - s|$ für alle $0 \le r, s \le m$. Setze $R := \{x^{(0)}, \dots, x^{(m)}\}$.

*Konstruktion der minimalen Sterne (ohne Koordinate $q$).* Für jedes $r \in \{0, \dots, m\}$ und jedes $i \in \{1, \dots, q - 1\}$ wähle ein Symbol $s_{r, i} \in [q] \setminus \{x^{(r)}_i\}$ wie folgt:
- Für $r < m$ und $i = 3r + 1$: setze $s_{r, 3r+1} := x^{(r+1)}_{3r+1}$. Dann erfüllt $w^{(r)} := x^{(r)}[3r+1 \leftarrow s_{r, 3r+1}]$ exakt $d_H(w^{(r)}, x^{(r+1)}) = 2$.
- Für $r \ge 1$ und $j \in \{3r-2, 3r-1, 3r\}$: wähle $s_{r, j} \in [q] \setminus \{x^{(r)}_j, x^{(r-1)}_j\}$ (möglich ab $q \ge 3$; diese Koordinaten sind disjunkt von $\{3r+1, 3r+2, 3r+3\}$, daher kein Konflikt zur ersten Regel).
- Für alle übrigen $(r, i)$: beliebiges $s_{r, i} \neq x^{(r)}_i$.

Setze $\operatorname{St}'(x^{(r)}) := \{x^{(r)}[i \leftarrow s_{r, i}] : i \in [q - 1]\}$, $A := \bigcup_{r=0}^m \operatorname{St}'(x^{(r)})$ und $T_{\mathrm{chain}}^* := (C_1 \setminus R) \cup A$.

*Abstände ($d_{\min}(T_{\mathrm{chain}}^*) \ge 2$) und Größe.*
- Innerhalb $C_1 \setminus R$: $d_H \ge 3$. Innerhalb jedes $\operatorname{St}'(x^{(r)})$: $d_H = 2$.
- Zwischen $C_1 \setminus R$ und $\operatorname{St}'(x^{(r)})$: $d_H \ge 3 - 1 = 2$ (insbesondere $A \cap C_1 = \emptyset$).
- Zwischen $u = x^{(r)}[i \leftarrow s_{r, i}] \in \operatorname{St}'(x^{(r)})$ und $v = x^{(s)}[j \leftarrow s_{s, j}] \in \operatorname{St}'(x^{(s)})$ ($r < s$):
  - Für $s - r \ge 2$: $d_H(x^{(r)}, x^{(s)}) \ge 6 \implies d_H(u, v) \ge 4$.
  - Für $s = r + 1$: Setze $B := \Delta(x^{(r)}, x^{(r+1)}) = \{3r+1, 3r+2, 3r+3\}$. Ist $j \in B$, so gilt $s_{r+1, j} \notin \{x^{(r)}_j, x^{(r+1)}_j\}$: bei $i \neq j$ unterscheiden sich $u, v$ sowohl auf $j$ als auch auf der dritten Koordinate in $B \setminus \{i, j\}$ ($d_H \ge 2$); bei $i = j$ auf beiden Koordinaten in $B \setminus \{i\}$ ($d_H \ge 2$). Ist $j \notin B$, so unterscheiden sich $u, v$ bei $i \neq j$ auf $j$ und mindestens zwei Koordinaten von $B \setminus \{i\}$ ($d_H \ge 3$), bei $i = j$ auf ganz $B$ ($d_H \ge 3$).

Alle Sterne sind damit paarweise disjunkt, also $|A| = (q-1)(m+1)$ und $c_{T_{\mathrm{chain}}^*} = (q-2)(m+1)$.

*Blockierung.* Für jedes $I \in \binom{[q]}{2}$ enthält $I$ mindestens eine Koordinate $i \in [q - 1]$, sodass der $i$-te Strahl von $\operatorname{St}'(x^{(r)})$ die Projektion $\pi_I(x^{(r)})$ abdeckt.

*Inklusionsminimalität ($q \ge 5$).*
- *Für $u = x^{(r)}[i \leftarrow s_{r, i}] \in \operatorname{St}'(x^{(r)})$:* Betrachte die Faser $P := \pi_{\{i, q\}}^{-1}(\pi_{\{i, q\}}(x^{(r)}))$. Ihr eindeutiger $C_1$-Punkt ist $x^{(r)} \notin T_{\mathrm{chain}}^*$; kein anderer Strahl von $\operatorname{St}'(x^{(r)})$ liegt in $P$ (Koordinate $q$ fehlt). Läge ein $v \in \operatorname{St}'(x^{(s)})$ ($s \neq r$) in $P$, so hätte $v$ — da $q \notin \Delta(x^{(r)}, x^{(s)})$ und $v$ kein $q$-Strahl ist — $v_q = x^{(s)}_q = x^{(r)}_q$, stimmte also mit $x^{(r)}$ auf $[q] \setminus \{i\}$ überein, d. h. $d_H(v, x^{(r)}) \le 1$, im Widerspruch zu $d_H(x^{(s)}, x^{(r)}) \ge 3$ und $d_H(v, x^{(s)}) = 1$. Somit ist $u$ eindeutig in $P$.
- *Für $u \in C_1 \setminus R$:* Ein $x^{(r)} \in R$ kann nur dann einen Strahl im Abstand $2$ zu $u$ besitzen, wenn $d_H(u, x^{(r)}) = 3$ ist (höchstens $3$ Strahlen je solchem $x^{(r)}$). Wegen $d_H(x^{(r)}, x^{(s)}) = 3|r - s|$ liegen höchstens $3$ Punkte von $R$ im Abstand $3$ von $u$ (sonst gäbe es $r, s$ mit $3|r - s| \ge 9 > 6$, Widerspruch zur Dreiecksungleichung). Höchstens $9$ der $\binom{q}{2}$ Ebenen durch $u$ treffen also $A$; für $q \ge 5$ ist $\binom{q}{2} \ge 10 > 9$, also ist $u$ in mindestens einer Ebene eindeutig.

*Komponente, Radius und Ausschluss aller $C_0 \neq C_1$ (für $\alpha < \alpha^*$).* Relativ zu $C_1$ verbindet $x^{(r)} \xrightarrow{d_H = 1} w^{(r)} \xrightarrow{d_H = 2} x^{(r+1)}$ alle Punkte von $R$ in einer einzigen $G_{\le 2}$-Komponente $Z_1 = R \sqcup A$ mit $\operatorname{diam}_H(R) = d_H(x^{(0)}, x^{(m)}) = 3m$, also $\operatorname{rad}_H(R) \ge \lceil 3m/2 \rceil > \alpha q$ (für $m = \lfloor 2\alpha q/3 \rfloor + 1$ bzw. $m = \lfloor (q-1)/3 \rfloor$ ab $q > \frac{3}{1-2\alpha}$).

Gäbe es für ein festes $\alpha \in (0, \alpha^*)$ ein anderes exaktes OA $C_0 \neq C_1$, sodass jede $G_{\le 2}$-Komponente $Z_\ell$ von $T_{\mathrm{chain}}^* \triangle C_0$ den Radius $\operatorname{rad}_H(R_\ell) \le \alpha q$ hat, so lieferte **Nr. 307 Satz 2b** für alle $q \ge q_0(\alpha)$:
$$|T_{\mathrm{chain}}^* \triangle C_0| \le C(\alpha)\, c_{T_{\mathrm{chain}}^*}.$$
Mit der Dreiecksungleichung für symmetrische Differenzen folgt
$$|C_0 \triangle C_1| \le |C_0 \triangle T_{\mathrm{chain}}^*| + |T_{\mathrm{chain}}^* \triangle C_1| \le C(\alpha)(q - 2)(m + 1) + q(m + 1) \le (C(\alpha) + 1)\, q^2.$$
Andererseits hat $\mathbf{1}_{C_0} - \mathbf{1}_{C_1} \not\equiv 0$ alle $(q-2)$-Marginalen $0$, sodass das Nullmarginalen-Lemma (Nr. 307 Satz 2c) $|C_0 \triangle C_1| \ge 2^{q-1}$ erzwingt — Widerspruch für alle $q \ge q_1(\alpha)$ mit $2^{q-1} > (C(\alpha) + 1) q^2$.

*Matchingzahl.* $A$ ist eine Knotenüberdeckung der Größe $(q-1)(m+1)$, und die $m + 1$ disjunkten Cliquen $\operatorname{St}'(x^{(r)}) \cong K_{q-1}$ enthalten ein Matching der Größe $\lfloor (q-1)/2 \rfloor (m + 1)$. $\square$

---

## 5. Satz 3: Sternbrücke $T_{\mathrm{bridge}}$ ($c_T = 3q - 6$ bis $(2k-1)(q-2)$, linear in $q$)

Verzichtet man auf Inklusionsminimalität (die in `(Ref_α)` nicht gefordert wird), so fällt der Überschuss bis an den unteren Rand des Fensters auf **$c_T = 3(q - 2)$** — und durch $k$ Äste lässt sich der Radius relativ zu $C_1$ sogar beliebig nahe an $q$ treiben.

**Satz 3 (Sternbrücke über die fehlende Syndromrichtung).** *Sei $q \ge 5$ eine Primzahlpotenz und $2 \le k \le q - 1$. Dann existiert eine geradeneinfache blockierende Schicht $T_{\mathrm{bridge}} \subseteq \mathbb{F}_q^q$ mit Überschuss*
$$c_{T_{\mathrm{bridge}}} = (2k - 1)(q - 2)$$
*(für $k = 2$: $c_T = 3q - 6$) und Matchingzahl*
$$k \left\lfloor \frac{q - 1}{2} \right\rfloor \le M(T_{\mathrm{bridge}}) \le \tau(T_{\mathrm{bridge}}) \le c_{T_{\mathrm{bridge}}} + k,$$
*sodass relativ zu einem linearen $[q, q-2, 3]_q$-MDS-Code $C_1$ die Differenz $T_{\mathrm{bridge}} \triangle C_1$ eine einzige $G_{\le 2}$-Komponente $Z_1 = R \sqcup A$ mit $|R| = k$ und exaktem Radius*
$$\operatorname{rad}_H(R) = \left\lceil \left(1 - \frac{1}{k}\right) q \right\rceil$$
*bildet. Für jedes feste $\alpha \in (0, \alpha^*)$ und alle $q \ge q_1(\alpha)$ widerlegt bereits $k = 2$ ($c_T = 3q - 6$, $\operatorname{rad}_H(R) = \lceil q/2 \rceil$) die Vermutung `(Ref_α)` (für alle exakten OAs $C_0$).*

**Beweis.**
*Code und fehlende Syndromrichtung.* Enumeriere $\mathbb{F}_q = \{a_1, \dots, a_q\}$ und setze
$$H := \begin{pmatrix} 1 & 1 & \dots & 1 \\ a_1 & a_2 & \dots & a_q \end{pmatrix} \in \mathbb{F}_q^{2 \times q}, \qquad C_1 := \ker H.$$
Dann ist $C_1$ ein exaktes $\mathrm{OA}(Q; q-2, q, q)$. Der Vektor $s^* := (0, 1)^T \in \mathbb{F}_q^2$ liegt in keiner der $q$ Spaltengeraden $\mathbb{F}_q h_i$. Folglich hat jeder Punkt $b \in D^* := \{x \in \mathbb{F}_q^q : H x \in \mathbb{F}_q^\times s^*\}$ Abstand $d_H(b, C_1) \ge 2$ (denn $H(b - u) = H b \notin \{0\} \cup \bigcup_i \mathbb{F}_q^\times h_i$ für alle $u \in C_1$).

*Wahl eines vollgewichtigen Codeworts $y \in C_1$ mit sicherer Brücke.* Für $y = (y_1, \dots, y_q) \in C_1$ und $t \in \{1, \dots, q-2\}$ definiere $z_t := -\sum_{i=1}^t y_i$, $\lambda_t := \sum_{i=1}^t y_i (a_i - a_q)$ und
$$b_t := (y_1, \dots, y_t, 0, \dots, 0, z_t) \in \mathbb{F}_q^q.$$
Dann gilt $H b_t = (0, \lambda_t)^T = \lambda_t s^*$, also $b_t \in D^* \iff \lambda_t \neq 0$. Wir wählen $y_1, \dots, y_{q-2}$ schrittweise so, dass alle vier Bedingungen gelten: (i) $y_i \neq 0$ für alle $i \in [q]$, (ii) $\lambda_t \neq 0$ für $1 \le t \le q-2$, (iii) $z_2 = -(y_1 + y_2) \neq 0$, und (iv) $y_{q-2} + y_{q-1} \neq 0$ (äquivalent zu $z_{q-3} - y_q \neq 0$, da $z_{q-3} = y_{q-2} + y_{q-1} + y_q$):
- $t = 1$: $y_1 \neq 0$ ($\le 1$ verbotener Wert; $\lambda_1 = y_1(a_1 - a_q) \neq 0$ automatisch).
- $t = 2$: $y_2 \neq 0$, $y_1 + y_2 \neq 0$, $\lambda_2 = \lambda_1 + y_2(a_2 - a_q) \neq 0$ ($\le 3 < 5 \le q$ verbotene Werte).
- $3 \le t \le q - 3$: $y_t \neq 0$, $\lambda_t \neq 0$ ($\le 2 < q$ verbotene Werte).
- $t = q - 2$: Aus $H y = 0$ folgt $y_{q-1} = -\frac{\lambda_{q-2}}{a_{q-1} - a_q}$ (insbesondere $y_{q-1} \neq 0 \iff \lambda_{q-2} \neq 0$), $y_q = -\sum_{i=1}^{q-2} y_i - y_{q-1}$. Alle vier Ausdrücke $y_{q-2}$, $y_{q-1}$, $y_q$ und $y_{q-2} + y_{q-1}$ sind affin-linear in $y_{q-2}$ mit nicht verschwindenden Steigungen $1$, $-\frac{a_{q-2}-a_q}{a_{q-1}-a_q}$, $\frac{a_{q-2}-a_{q-1}}{a_{q-1}-a_q}$ und $\frac{a_{q-1}-a_{q-2}}{a_{q-1}-a_q}$. Sie verbieten höchstens $4 < 5 \le q$ Werte für $y_{q-2}$.

*Aufbau von $T_{\mathrm{bridge}}$.* Wähle $c_0 = 0$ und $k - 1$ paarweise verschiedene Skalare $c_1, \dots, c_{k-1} \in \mathbb{F}_q^\times$. Setze
$$R := \{c_r y : 0 \le r \le k - 1\} \subseteq C_1, \qquad B := \{c_r b_t : 1 \le r \le k - 1,\; 1 \le t \le q - 2\} \subseteq D^*.$$
Für jedes $r \in \{0, \dots, k - 1\}$ bilde einen minimalen Stern $\operatorname{St}'(c_r y) = \{(c_r y)[i \leftarrow s_{r, i}] : i \in [q] \setminus \{2\}\}$ (ohne Koordinate $2$; wegen $q \ge 5$ ist $2 \notin \{1, q-1, q\}$) mit $s_{r, i} \neq (c_r y)_i$ und den folgenden Sperren:
- für $r = 0$: $s_{0, 1} \notin \{0\} \cup \{c_s y_1 : 1 \le s \le k-1\}$ und $s_{0, q} \notin \{0\} \cup \{-c_s y_1 : 1 \le s \le k-1\}$ (je $k$ verbotene Werte; möglich wegen $q \ge k + 1$);
- für $r \ge 1$: $s_{r, q-1} \notin \{c_r y_{q-1}, 0\}$ und $s_{r, q} \notin \{c_r y_q, c_r z_{q-2}\}$ (je $2$ verbotene Werte; möglich ab $q \ge 3$).

Setze $A := B \cup \bigcup_{r=0}^{k-1} \operatorname{St}'(c_r y)$ und $T_{\mathrm{bridge}} := (C_1 \setminus R) \cup A$.

*Abstandsprüfung ($d_{\min}(T_{\mathrm{bridge}}) \ge 2$).*
- $B \subseteq D^* \implies d_H(B, C_1) \ge 2$. Zwischen $C_1 \setminus R$ und jedem $\operatorname{St}'(c_r y)$ gilt $d_H \ge 3 - 1 = 2$.
- Innerhalb $\operatorname{St}'(c_r y)$ gilt $d_H = 2$; zwischen $\operatorname{St}'(c_r y)$ und $\operatorname{St}'(c_s y)$ ($r \neq s$) gilt $d_H(c_r y, c_s y) = q \ge 5 \implies d_H \ge q - 2 \ge 3$.
- Zwischen $c_r b_t$ und $c_s b_{t'}$ ($(r, t) \neq (s, t')$, o. B. d. A. $t \le t'$):
  - $r = s$: bei $t' - t \ge 2$ unterscheiden sie sich auf $\{t+1, \dots, t'\}$ ($d_H \ge 2$); bei $t' = t + 1$ exakt auf $\{t+1, q\}$ ($d_H = 2$, da $z_{t+1} - z_t = -y_{t+1} \neq 0$).
  - $r \neq s$: auf $\{1, \dots, t'\}$ unterscheiden sie sich in allen $t'$ Koordinaten (für $i \le t$: $c_r y_i \neq c_s y_i$; für $t < i \le t'$: $0 \neq c_s y_i$). Für $t' \ge 2$ folgt $d_H \ge 2$; für $t = t' = 1$ unterscheiden sie sich auf Koordinate $1$ und Koordinate $q$ ($-c_r y_1 \neq -c_s y_1$, also $d_H = 2$).
- Zwischen $c_s b_t$ und $\operatorname{St}'(c_r y)$:
  - $r = 0$: $\operatorname{wt}(c_s b_t) = \operatorname{wt}(b_t) \ge 3$ für $t \ge 2$ (bei $t = 2$ wegen $z_2 \neq 0$), also $d_H \ge 2$; für $t = 1$ hat $c_s b_1 = (c_s y_1, 0, \dots, 0, -c_s y_1)$ Gewicht $2$, und die Sperre für $s_{0, 1}, s_{0, q}$ schließt Abstand $1$ aus.
  - $r \ge 1, s \neq r$: auf allen $q - 1$ Koordinaten $\{1, \dots, q-1\}$ stimmt $c_s b_t$ nirgends mit $c_r y$ überein, also $d_H(c_s b_t, c_r y) \ge q - 1 \ge 4 \implies d_H \ge 3$.
  - $r \ge 1, s = r$: $d_H(c_r b_t, c_r y) = (q - 1 - t) + \mathbf{1}_{z_t \neq y_q}$. Für $t \le q - 4$ ist das $\ge 3$ ($d_H \ge 2$); für $t = q - 3$ gilt $z_{q-3} - y_q = y_{q-2} + y_{q-1} \neq 0$, also $d_H(c_r b_{q-3}, c_r y) = 3$ ($d_H \ge 2$); für $t = q - 2$ unterscheiden sich $c_r b_{q-2}$ und $c_r y$ exakt auf $\{q-1, q\}$, und die Sperre für $s_{r, q-1}, s_{r, q}$ schließt Abstand $1$ aus.

Insbesondere sind alle Teile von $T_{\mathrm{bridge}}$ paarweise disjunkt, also $|A| = k(q-1) + (k-1)(q-2)$, $c_{T_{\mathrm{bridge}}} = |A| - k = (2k - 1)(q - 2)$, und $T_{\mathrm{bridge}}$ ist geradeneinfach. Da jeder minimale Stern alle $\binom{q}{2}$ Ebenen seines Zentrums deckt, ist $T_{\mathrm{bridge}}$ blockierend.

*Zusammenhang, exakter Radius und Ausschluss aller $C_0 \neq C_1$.* Für jedes $r \in \{1, \dots, k-1\}$ bildet
$$0^q \xrightarrow{d_H = 2} c_r b_1 \xrightarrow{d_H = 2} c_r b_2 \xrightarrow{d_H = 2} \dots \xrightarrow{d_H = 2} c_r b_{q-2} \xrightarrow{d_H = 2} c_r y$$
einen $G_{\le 2}$-Pfad in $T_{\mathrm{bridge}} \triangle C_1$, und jeder Strahl von $\operatorname{St}'(c_r y)$ hat Abstand $1$ zu $c_r y$. Also ist $T_{\mathrm{bridge}} \triangle C_1$ eine einzige $G_{\le 2}$-Komponente. Für jedes Zentrum $w \in \mathbb{F}_q^q$ stimmt $w_i$ in jeder Koordinate $i \in [q]$ mit höchstens einem der $k$ paarweise verschiedenen Werte $(c_0 y)_i, \dots, (c_{k-1} y)_i$ überein, also $\sum_{r=0}^{k-1} d_H(w, c_r y) \ge (k-1)q$, woraus $\operatorname{rad}_H(R) \ge \lceil (1 - 1/k)q \rceil$ folgt (Gleichheit durch koordinatenweise gleichmäßige Aufteilung auf die $k$ Codewörter).

Für festes $\alpha \in (0, \alpha^*)$ und $k = 2$ gilt $\operatorname{rad}_H(R) = \lceil q/2 \rceil > \alpha q$, sodass $C_0 = C_1$ ausscheidet. Für jedes andere exakte OA $C_0 \neq C_1$ mit $\operatorname{rad}_H(R_\ell) \le \alpha q$ auf allen Komponenten von $T_{\mathrm{bridge}} \triangle C_0$ liefert Nr. 307 Satz 2b ab $q \ge q_0(\alpha)$:
$$2^{q-1} \le |C_0 \triangle C_1| \le |C_0 \triangle T_{\mathrm{bridge}}| + |T_{\mathrm{bridge}} \triangle C_1| \le 3 C(\alpha)(q - 2) + (3q - 2),$$
Widerspruch für alle $q \ge q_1(\alpha)$.

*Matchingzahl.* $A$ ist Knotenüberdeckung der Größe $|A| = c_{T_{\mathrm{bridge}}} + k$, und die $k$ Cliquen $\operatorname{St}'(c_r y) \cong K_{q-1}$ liefern mindestens $k \lfloor (q-1)/2 \rfloor$ Matchingkanten. $\square$

---

## 6. Restintervall $q \le c_T < 3q - 6$, Kontrollrechnungen und Konsequenz für Lemma Z

### 6.1 Scharfheit der linearen Skala $\Theta(q)$ bei $|R| = 2$ und offenes Restintervall

In Satz 3 ist die lineare Ordnung $c_T = \Theta(q)$ bei $|R| = 2$ im Wesentlichen optimal:

**Beobachtung (Untergrenze für $|R| = 2$).** *Ist $T = (C_1 \setminus \{x, y\}) \cup A$ eine geradeneinfache blockierende Schicht mit $R = \{x, y\} \subseteq C_1$, $d_H(x, y) = D \ge 5$, und liegen $x, y$ in derselben $G_{\le 2}$-Komponente von $T \triangle C_1$, so gilt*
$$c_T \ge 2q - 7 + \left\lceil \frac{D}{2} \right\rceil.$$
*Insbesondere erzwingt $\operatorname{rad}_H(\{x, y\}) = \lceil D/2 \rceil > \alpha q$ bereits $c_T \ge (2 + \alpha) q - 7$.*

*Beweis.* Setze $A_x := \{a \in A : d_H(a, x) \le 2\}$ und $A_y := \{a \in A : d_H(a, y) \le 2\}$; wegen $D \ge 5$ gilt $A_x \cap A_y = \emptyset$. Da $T$ geradeneinfach ist, liegen die $k_1$ Punkte von $A_x$ im Abstand $1$ von $x$ auf $k_1$ verschiedenen Achsen durch $x$. Auf den $u := q - k_1$ übrigen Achsen bleiben $\binom{u}{2}$ Ebenen durch $x$ ungedeckt; jeder Punkt im Abstand $2$ von $x$ deckt genau eine davon, also $|A_x| \ge (q - u) + \binom{u}{2} = q - 1 + \frac{(u-1)(u-2)}{2} \ge q - 1$, und analog $|A_y| \ge q - 1$. Ein kürzester $G_{\le 2}$-Pfad $x = v_0, v_1, \dots, v_L = y$ in $R \sqcup A$ hat Länge $L \ge \lceil D/2 \rceil \ge 3$, und wegen Minimalität liegen $v_2, \dots, v_{L-2}$ in $A \setminus (A_x \cup A_y)$. Daraus folgt $|A| \ge 2(q - 1) + (L - 3)$ und $c_T = |A| - 2 \ge 2q - 7 + \lceil D/2 \rceil$. $\square$

Das verbleibende schmale Anfangsintervall $q \le c_T < 3q - 6$ (bzw. unterhalb von $(2 + \alpha)q - 7$) ist für `(Ref_α)` durch unsere Konstruktionen nicht entschieden. Ein Gegenbeispiel dort bräuchte $|R| \ge 3$ ohne isolierte Sternkosten (also echte Überlagerung / nicht-löschbare Phantome) — genau die offene Stabilitätsfrage aus Nr. 305.

### 6.2 Kleine Kontrollrechnungen ($q = 5, 7$)

Zur direkten Plausibilitätsprüfung der Abstands-, Blockierungs-, Minimalitäts- und Komponentenbehauptungen wurden konkrete Instanzen über $\mathbb{F}_5$ und $\mathbb{F}_7$ vollständig gegen die Definitionen (Geradeneinfachheit, alle $\binom{q}{2}$ Projektionen, $G_{\le 2}$-Komponenten, bei kleinem $|T|$ auch Inklusionsminimalität und bipartites Matching zwischen $A$ und $C_1 \setminus R$) ausgewertet (Belegart: kleine Kontrollrechnung, kein Ersatz für die allgemeinen Beweise):

- **Satz 1 ($T^{(r)}$):** $q = 5, r = 1$: $|T| = 150$, $c_T = 25$, $0$ löschbare Punkte, $1$ Komponente mit $|R| = 25, |A| = 50$, $\operatorname{rad}_H(R) = 4$, $M(T) = \tau(T) = 50 = 2 c_T$. $q = 5, r = 2$: $|T| = 135$, $c_T = 10$, $0$ löschbare Punkte, $1$ Komponente mit $|R| = 5, |A| = 15$, $\operatorname{rad}_H(R) = 3$, $M(T) = \tau(T) = 15 = \frac{3}{2} c_T$. Ebenso $q = 7, r = 1$ ($c_T = 2401$, $0$ löschbare Punkte) und $q = 7, r = 2$ ($c_T = 686$, $0$ löschbare Punkte).
- **Satz 2 ($T_{\mathrm{chain}}^*$):** $q = 5, m = 1$: $c_T = 6$, $0$ löschbare Punkte, $1$ Komponente ($|R|=2, |A|=8$, $\operatorname{diam}_H(R) = 3$, $\operatorname{rad}_H(R) = 2$), $M = \tau = 8$. $q = 7, m = 2$: $c_T = 15$, $0$ löschbare Punkte, $1$ Komponente ($|R|=3, |A|=18$, $\operatorname{diam}_H(R) = 6$), $M = \tau = 18$.
- **Satz 3 ($T_{\mathrm{bridge}}$):** $q = 5$: $k = 2$ ($c_T = 9$, $\operatorname{rad}_H(R) = 3$, $M = \tau = 11$), $k = 3$ ($c_T = 15$, $\operatorname{rad}_H(R) = 4$, $M = \tau = 18$), $k = 4$ ($c_T = 21$, $\operatorname{rad}_H(R) = 4$, $M = \tau = 25$). $q = 7$: $k = 2$ ($c_T = 15$, $\operatorname{diam}_H(R) = 7$, $M = \tau = 17$), $k = 3$ ($c_T = 25$, $M = \tau = 28$), $k = 4$ ($c_T = 35$, $M = \tau = 39$).

### 6.3 Konsequenz für das Lemma-Z-Programm (`GEGENLESE_259_260_OPUS.md` Teil 2, Punkt 3)

1. **Der Weg `(Ref_α) + Nr. 307 Satz 2b → (St_{1/q})` ist geschlossen.** Selbst auf inklusionsminimalen, geradeneinfachen Schichten im ursprünglichen `(St)`-Fenster ($c_T = 2 Q/q^2$) wie auch weit darunter ($c_T \approx \frac{2\alpha}{3} q^2$, ohne Minimalität bereits bei $c_T = 3q - 6$) erzwingt kein exaktes OA $C_0$ kleine $G_{\le 2}$-Komponentenradien.
2. **Kein Gegenbeispiel zu `(St_{1/q})`:** Alle drei Gegenbeispiele zu `(Ref_α)` haben sogar $M(T) \le \tau(T) \le 2 c_T$ (Faktor $\Theta(q)$ unterhalb der `(St_{1/q})`-Schwelle).
3. **Bessere Ersatz-Vermutung statt `(Ref_α)`:** In allen drei Konstruktionen existiert durchaus ein nahes Bezugs-OA $C_1$ im **$L^1$-Sinn** ($|T \setminus C_1| \le 2 c_T$), nur zerfällt $T \triangle C_1$ nicht in kleine $G_{\le 2}$-Kugeln. Da für **jedes** exakte OA $C_0$ ohne jede Komponentenbedingung bereits $M(T) \le \tau(T) \le |T \setminus C_0|$ gilt, wäre eine tragfähige Zwischenbehauptung für `(St_{1/q})` nicht die lokale Kugelradius-Bedingung `(Ref_α)`, sondern unmittelbar die **globale $L^1$-OA-Stabilität**
   $$\min_{C_0 \text{ exaktes OA}} |T \setminus C_0| < \frac{q}{7(C - 2)}\, c_T$$
   (oder stärker $\le K c_T$) im verbreiterten Fenster $q \le c_T \le 3(C - 2) Q/q$ — für welche bislang kein Gegenbeispiel bekannt ist.
