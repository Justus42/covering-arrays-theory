# Kleine Defekte in Ankerschichten: Schwellen-Dichotomie, Reduktion auf reine Mehrfachphantome und Gruppen-Synchronisation

Gemini (Gemini 4 Neon, Reasoning: high) · 20. Dezember 2026 · Theorie und kleine exakte Rechnungen zu Lemma Z · keine unabhängige Gegenlese

**Kurzergebnis.** Die allgemeine unbedingte Frage bleibt **offen**; sie reduziert sich jedoch für jedes feste $c_0$ und große $q$ exakt auf die Nichtexistenz reiner $m$-fach-Phantome ($1 \le m \le c_0$), deren gute Scheiben auf keiner Achse zu einem gemeinsamen $\mathrm{OA}$ zusammenkleben. Unbedingt und feldfrei werden bewiesen: (1) eine scharfe **Schwellen-Dichotomie** ($M(S) \le c$ oder $M(S) \ge \lfloor q/2 \rfloor$, ohne Zwischenbereich), (2) zwei **Reduktionen** (Slice-Reduktion auf reine $m$-fach-Phantome sowie Abstieg bis $n_0 = \max(4, \lfloor\log_2 c\rfloor + 3)$ via Nr. 299 §5), (3) ein **feldfreies Ein-Achsen-Kriterium** und ein **feldfreier Box-Ausschluss** für beliebiges festes $c$ ab $q \ge (c-1)^2 + 6$, sowie (4) der unbedingte Fall **$q = 5, c = 2$** ($\tau(S) = 2$, $M(S) \le 2$) samt scharfer Kontrastbeispiele bei $q = 4, c = 2$ ($M = 4, 5, 6$). Unter der klaren Zusatzannahme **(G)** (Gruppenaffinität der exakten guten Scheiben, u. a. alle linearen, additiven und Translationsebenen-MDS-Codes) folgt $M(S) \le \tau(S) = c$ für jedes feste $c_0$ ab $q \ge c_0 + \max(5, \lfloor\log_2 c_0\rfloor + 2)$; zugleich zeigen wir explizit für alle ungeraden Primzahlquadrate $q = p^2 \ge 9$, dass nicht-gruppenaffine $(q-1, q^{q-3}, 3)_q$-MDS-Codes existieren, sodass **(G)** nicht automatisch gilt.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| Schwellen-Dichotomie (Satz 1): entweder $P \subseteq S$ ($\tau(S) = c, M(S) \le c$) oder $P \not\subseteq S$ ($M(S) \ge \lfloor q/2\rfloor$, bei $u \ge 1$ leeren Achsen $M(S) \ge q - u + \binom{u}{2}$) | bewiesen | allgemein, feldfrei, alle $c \ge 1$, $q \ge c + \lfloor\log_2 c\rfloor + 2$ |
| Slice-Reduktion auf reine $m$-fach-Phantome (Satz 2a) und Abstiegssatz bis $n_0 = \max(4, \lfloor\log_2 c\rfloor + 3)$ (Satz 2b) | bewiesen | allgemein, feldfrei; (2a): $q \ge c + \lfloor\log_2 c\rfloor + 2$; (2b): $n \ge 4$, $c < 2^{n-3}$ |
| Ein-Achsen-Kriterium für reine $m$-fach-Phantome (Satz 3a) und feldfreier Box-Ausschluss ohne Linearität (Satz 3b) | bewiesen | allgemein, feldfrei; (3a): $n \ge 4, m \ge 1$; (3b): $q \ge (c-1)^2 + 6$ (scharf $q \ge 4, 5, 8$ für $c = 1, 2, 3$) |
| Gruppen-Synchronisation (Satz 4): unter Zusatzannahme (G) für gute Scheiben gilt $P \subseteq S$, $\tau(S) = c$, $M(S) \le c$ | bewiesen | unter Zusatzannahme (G), alle festen $c_0 \ge 1$, $q \ge c_0 + \max(5, \lfloor\log_2 c_0\rfloor + 2)$ |
| $q = 5, c = 2$: jede $5$-spaltige Schicht mit $127$ Zeilen ist vollständig löschbar ($\tau(S) = 2, M(S) \le 2$); keine $4$-spaltigen $m$-fach-Phantome für $q = 4$ ($m \le 3$) und $q = 5$ ($m \le 4$) | bewiesen + gerechnet | unbedingt, feldfrei; erschöpfende Suche doppelt unabhängig verifiziert (`scripts/fernziel/kleine_defekte/`) |
| $q = 4, c = 2$ (und allgemein $4$ Spalten, $c = 2$): nicht löschbare Schichten mit $M(S) = 4$ (ohne $2$-Wort-$P$, allgemein für Primzahlpotenzen $q \ge 4$ in $4$ Spalten) sowie $M(S) = 5, 6$ (mit $2$-Wort-$P$, $d_H \in \{3, 4\}$) | gerechnet (Zeugen + erschöpfend für $d_H \le 2$) | $q = 4, n = 4, c = 2$ vollständig nach $d_H(p_1, p_2)$; $2$-Zeilen-Tausch allgemein für Primzahlpotenzen $q \ge 4$ in $n = 4$ Spalten |
| Explizite nicht-gruppenaffine $(n, q^{n-2}, 3)_q$-MDS-Codes $C^*$ (auch für $n = q - 1, q$); direkter Phantom-Umbau in $M^{(0)}$ bei $q = 9, n = 4, 5, 6$ durch Zusammenhang von $\Gamma$ ausgeschlossen | bewiesen ($C^*$) + gerechnet ($\Gamma$ bei $q = 9$) | $C^*$ für alle ungeraden Primzahlquadrate $q = p^2 \ge 9$ und $5 \le n \le q$; $\Gamma$-Ausschluss für $q = 9, n \in \{4, 5, 6\}$ mit linearem $A_1$ |

---

## 1. Ausgangslage und Notation

Eine **Schicht** der Länge $n \ge 4$ über dem Alphabet $[q]$ ($q \ge 3$) ist eine duplikatfreie Teilmenge $S \subseteq [q]^n$, die unter jeder Projektion $\pi_I : [q]^n \to [q]^{n-2}$ (Weglassen eines Spaltenpaares $I = \{i, j\} \in \binom{[n]}{2}$) ganz $[q]^{n-2}$ überdeckt; wir schreiben $|S| = q^{n-2} + c$ (für den Hauptfall $n = q$ also $Q = q^{q-2}$ und $|S| = Q + c$). Zwei verschiedene Zeilen $x, y \in S$ bilden eine **Konfliktkante**, wenn ihr Hamming-Abstand $d_H(x, y) \le 2$ ist. Mit $M(S)$ bezeichnen wir die Größe eines größten Matchings im Konfliktgraphen, mit $\tau(S)$ die minimale Knotenüberdeckung (kleinste Löschzahl bis Mindestabstand $3$).

Als bekannt verwenden wir ohne Neuherleitung:
- **Nr. 286 / 288 / 290** ([`R3_TQ_KONFLIKTPAARE_PHANTOM_DOT.md`](R3_TQ_KONFLIKTPAARE_PHANTOM_DOT.md) §2, [`R3_TQ_PHANTOM_VIERER_DOT.md`](R3_TQ_PHANTOM_VIERER_DOT.md)): Struktur von $c = 1$-Phantomen ($M \ge \lfloor q/2 \rfloor$), Existenz bei $q = 3$, Nichtexistenz bei $q = 4, 5, 6, 7$.
- **Nr. 287** ([`R3_TQ_KONFLIKTPAARE_PHANTOM_DOT.md`](R3_TQ_KONFLIKTPAARE_PHANTOM_DOT.md) §3): Für $c + \lfloor\log_2 c\rfloor \le n - 2$ (hier im Hauptfall $n = q$) existiert ein **eindeutiges** Korrekturmultiset $P$ aus $c$ Wörtern in $[q]^n$, sodass für jedes Spaltenpaar $I$ das Projektionsüberschussmultiset exakt $\pi_I(S) - \mathbf{1}_{[q]^{n-2}} = \pi_I(P)$ ist. (Der Beweis in Nr. 287 hängt nur von der Projektionsstärke $n - 2$ ab, nicht von $n = q$.)
- **Nr. 290 / 291** ([`R3_TQ_PHANTOM_Q7_ZWEI_ZEILEN_DOT.md`](R3_TQ_PHANTOM_Q7_ZWEI_ZEILEN_DOT.md), [`R3_TQ_Q7_DREI_ZEILEN_DOT.md`](R3_TQ_Q7_DREI_ZEILEN_DOT.md)): Bei $q = 7$ sind für $c \le 3$ alle Zusatzzeilen löschbar ($\tau(S) = c$, $M(S) \le c$).
- **Nr. 299** ([`R3_TQ_SCHICHTSTABILITAET_ASTRA.md`](R3_TQ_SCHICHTSTABILITAET_ASTRA.md) §1, §5): $c \le \tau(S)$ und $M(S) \le \tau(S) \le c + \sum_I h_I$; im Komponentenkriterium (§5) gilt bei exakten Schnitten auf einer Steuerachse $a$ die Schranke $\tau(S) \le c + (n-1)L$, wobei $L$ die Zeilenzahl in Komponenten der Größe $\ge 2^{n-3}$ ist.

Für ein Korrekturmultiset $P$ sei $P_0 = \operatorname{supp}(P)$ die Menge der verschiedenen Wörter in $P$, $m(p) \ge 1$ die Vielfachheit von $p$ in $P$ ($\sum_{p \in P_0} m(p) = c$), $D_i = \{p_i : p \in P_0\}$ ($|D_i| \le c$), $G_i = [q] \setminus D_i$ die Menge der **guten** Symbole in Spalte $i$, und $D = \prod_{i=1}^n D_i$ die **Defektbox**. Für jedes $i$ und jedes $a \in G_i$ ist die gute Scheibe $S_i(a) = \{x_{-i} : x \in S, \, x_i = a\}$ ein exaktes $\mathrm{OA}(q^{n-3}; n-3, n-1, q)$ (Mindestabstand $\ge 3$).

---

## 2. Schwellen-Dichotomie für kleine Defekte (Satz 1, unbedingt)

**Satz 1 (Schwellen-Dichotomie).** *Sei $S \subseteq [q]^n$ eine Schicht mit $|S| = q^{n-2} + c$ und $n \ge c + \lfloor\log_2 c\rfloor + 2$ (insbesondere $n = q$ für jedes feste $c_0$ und alle $q \ge c_0 + \lfloor\log_2 c_0\rfloor + 2$). Mit dem eindeutigen Korrekturmultiset $P$ aus Nr. 287 gilt genau einer der beiden Fälle:*
1. *$P \subseteq S$ als Multiset (d. h. alle $m(p) = 1$ und $P_0 \subseteq S$): Dann ist $S \setminus P_0$ ein exaktes $\mathrm{OA}(q^{n-2}; n-2, n, q)$ und es gilt $M(S) \le \tau(S) = c$.*
2. *$P \not\subseteq S$ als Multiset (d. h. es existiert $p \in P_0$ mit $\mu(p) := m(p) - \mathbf{1}_{p \in S} \ge 1$): Sei $n_i(p) = |\{x \in S : \Delta(x, p) = \{i\}\}|$ und $u(p) = |\{i \in [n] : n_i(p) = 0\}|$ die Zahl leerer Achsen durch $p$. Dann gilt*
   $$M(S) \ge \begin{cases} \lfloor n / 2 \rfloor, & u(p) = 0, \\ (n - u(p)) + \binom{u(p)}{2}, & u(p) \ge 1, \end{cases}$$
   *und in jedem Fall $M(S) \ge \lfloor n / 2 \rfloor$.*

**Beweis.** Fall 1 ist unmittelbar: Da $S$ duplikatfrei ist und $P_0 \subseteq S$ mit lauter Vielfachheiten $1$ liegt, hat $S \setminus P_0$ in jeder Projektion $\pi_I$ die Belegung $\mathbf{1}_{[q]^{n-2}}$, also Mindestabstand $\ge 3$. Damit zerstört das Löschen von $P_0$ alle Konfliktkanten, also $M(S) \le \tau(S) = c$.

Für Fall 2 wähle $p \in P_0$ mit $\mu(p) = m(p) - \mathbf{1}_{p \in S} \ge 1$. Die Mengen $A_i = \{x \in S : \Delta(x, p) = \{i\}\}$ ($i \in [n]$) und $B_{ij} = \{x \in S : \Delta(x, p) = \{i, j\}\}$ ($\{i, j\} \in \binom{[n]}{2}$) sind paarweise disjunkte Teilmengen von $S \setminus \{p\}$. Für jedes Paar $I = \{i, j\}$ liegen in $\pi_I^{-1}(\pi_I(p)) \cap (S \setminus \{p\})$ mindestens $1 + m(p) - \mathbf{1}_{p \in S} = 1 + \mu(p) \ge 2$ Zeilen, also
$$n_i(p) + n_j(p) + |B_{ij}| \ge 2 \qquad \forall \{i, j\} \in \binom{[n]}{2}.$$
Sei $U = \{i \in [n] : n_i(p) = 0\}$, $u = |U|$.
- Ist $u = 0$, wähle je ein $a_i \in A_i$ ($i = 1, \dots, n$). Je zwei verschiedene $a_i, a_j$ erfüllen $\Delta(a_i, a_j) = \{i, j\}$, also $d_H(a_i, a_j) = 2$, und bilden eine Clique $K_n$ im Konfliktgraphen; sie enthält ein Matching der Größe $\lfloor n / 2 \rfloor$.
- Ist $u \ge 1$, fixiere ein $k_0 \in U$. Für jedes Paar $\{k, l\} \in \binom{U}{2}$ gilt $n_k = n_l = 0$, also $|B_{kl}| \ge 2$; zwei verschiedene Zeilen in $B_{kl}$ stimmen außerhalb $\{k, l\}$ mit $p$ überein, haben also Abstand $\le 2$ und liefern eine Kante in $B_{kl}$ (zusammen $\binom{u}{2}$ Kanten). Für jedes $i \in [n] \setminus U$ gilt entweder $n_i \ge 2$ (zwei Zeilen aus $A_i$ haben Abstand $1$ und bilden eine Kante in $A_i$) oder $n_i = 1$ (dann erzwingt $n_i + n_{k_0} + |B_{i, k_0}| \ge 2$ ein $y \in B_{i, k_0}$, das mit dem einzigen $x \in A_i$ außerhalb $\{i, k_0\}$ übereinstimmt, also $d_H(x, y) \le 2$ und eine Kante in $A_i \cup B_{i, k_0}$). Alle gewählten Knotenmengen $B_{kl}$ ($\{k, l\} \subset U$), $A_i$ ($i \notin U$) und $B_{i, k_0}$ ($i \notin U$) sind paarweise disjunkt. Das liefert $(n - u) + \binom{u}{2} \ge n - 1 \ge \lfloor n/2 \rfloor$ disjunkte Konfliktkanten. $\square$

**Folgerung für die Ausgangsfrage (drei statt zwei mögliche Regimes).** Für $n = q$ und festes $c_0$ ist die Existenz *irgendeiner* $q$-unabhängigen Schranke $M(S) \le f(c_0)$ für alle großen $q$ **äquivalent** zur scharfen Löschbarkeit $P \subseteq S$ (also $M(S) \le \tau(S) = c \le c_0$) ab einem $q_0(c_0)$: Denn ab $q > \max(2 f(c_0) + 1, \, c_0 + \lfloor\log_2 c_0\rfloor + 2)$ schließt $M(S) \le f(c_0) < \lfloor q/2 \rfloor$ Fall 2 aus. Zugleich zeigt Satz 1 eine logische Feinheit der Entweder-Oder-Frage: Existiert ein $c = 1$-Phantom für unendlich viele $q$ mit $u(p) = 0$ (wie beim $4$-Schnitt für $q = 6$ in Nr. 288, wo $n_1 = \dots = n_4 = 1$ gilt), so ist $M(S) = \lfloor q/2 \rfloor$ exakt — dann wären *beide* Alternativen der Fragestellung falsch ($M(S)$ unbeschränkt, aber $o(q^2)$). Sobald jedoch $u(p) \ge \varepsilon q$ gilt (insbesondere falls eine Achse $n_i \ge 2$ trägt bei $c = 1$), liefert Satz 1 sofort $M(S) \ge \binom{\lceil\varepsilon q\rceil}{2} = \Omega(q^2)$.

---

## 3. Zwei feldfreie Reduktionen (Satz 2, unbedingt)

Wir definieren ein **reines $m$-fach-Phantom** in $n$ Spalten über $[q]$ ($n \ge 4, m \ge 1$) als eine duplikatfreie Schicht $S' \subseteq [q]^n \setminus \{0^n\}$ mit $|S'| = q^{n-2} + m$, deren Projektionsüberschuss auf jedem Paar $I$ gleich $m \cdot \delta_{0^{n-2}}$ ist. (Man beachte die elementare Obergrenze $m \le 2q - 3$: In der Faser $\pi_{\{1,2\}}^{-1}(0^{n-2})$ dürfen wegen Kapazität $1$ auf $(0, \dots, a, \dots, 0)$ weder in Spalte $1$ noch in Spalte $2$ Nichtnullsymbole wiederholt werden, also $n_1 + m_{12} \le q - 1$ und $n_2 + m_{12} \le q - 1$, woraus $m + 1 = n_1 + n_2 + m_{12} \le 2(q - 1)$ folgt.)

**Satz 2a (Slice-Reduktion auf reine $m$-fach-Phantome).** *Sei $S \subseteq [q]^q$ eine Schicht mit $|S| = Q + c$, $q \ge c + \lfloor\log_2 c\rfloor + 2$ und eindeutigem Korrekturmultiset $P$. Ist $P \not\subseteq S$ als Multiset, so existiert ein $m \in \{1, \dots, c\}$ und ein reines $m$-fach-Phantom $S' \subseteq [q]^n \setminus \{0^n\}$ der Länge $n \ge q - c + m$ (entstehend durch Fixieren von höchstens $c - m$ Koordinaten von $S$ und ggf. Streichen des einen Wortes $p^*$, falls $p^* \in S$ mit $m(p^*) \ge 2$).*

**Beweis.** Wähle $p^* \in P_0$ mit $m_0 := m(p^*) \ge 1$ und $m_0 - \mathbf{1}_{p^* \in S} \ge 1$. Für jedes andere Wort $p' \in P_0 \setminus \{p^*\}$ wähle eine Trennkoordinate $i(p') \in [q]$ mit $p'_{i(p')} \neq p^*_{i(p')}$. Die Menge $R = \{i(p') : p' \in P_0 \setminus \{p^*\}\}$ hat Größe $|R| \le |P_0| - 1 \le c - m_0$. Setze $n = q - |R| \ge q - c + m_0$ und bilde den Schnitt $S_R = \{x_{[q] \setminus R} : x \in S, \, x_R = p^*_R\} \subseteq [q]^n$. Für jedes Paar $I \subset [q] \setminus R$ liefert die Einschränkung der Gleichung $\pi_I(S) = \mathbf{1}_{[q]^{q-2}} + \pi_I(P)$ auf $x_R = p^*_R$ wegen $p'_R \neq p^*_R$ für alle $p' \neq p^*$ exakt
$$\pi_I(S_R) = \mathbf{1}_{[q]^{n-2}} + m_0 \cdot \delta_{p^*_{[q] \setminus (R \cup I)}}.$$
Benenne die Symbole so um, dass $p^*_{[q] \setminus R} = 0^n$.
- Ist $p^* \notin S$, so gilt $0^n \notin S_R$, und $S' = S_R$ ist ein reines $m$-fach-Phantom mit $m = m_0$ und $n \ge q - c + m$.
- Ist $p^* \in S$, so gilt $m_0 \ge 2$ und $0^n \in S_R$; dann ist $S' = S_R \setminus \{0^n\}$ ein reines $m$-fach-Phantom mit $m = m_0 - 1 \ge 1$ und $n \ge q - c + m_0 = q - c + m + 1 > q - c + m$. $\square$

*(Durch weiteres Fixieren von Koordinaten auf $0$ kann man ein reines $m$-fach-Phantom von Länge $n$ stets auf jede kleinere Länge $n' \in \{4, \dots, n\}$ einschränken — insbesondere auf $4$ Spalten; dabei gehen allerdings die Nichtnull-Scheiben der fixierten Achsen verloren.)*

**Satz 2b (Abstiegssatz ohne Nr. 287, via Nr. 299 §5).** *Sei $n \ge 4$ und $S \subseteq [q]^n$ eine Schicht mit $|S| = q^{n-2} + c$ und $c < 2^{n-3}$. Ist $S$ nicht vollständig löschbar ($\tau(S) > c$), so existiert zu jeder Spalte $a \in [n]$ mindestens ein Symbol $v \in [q]$, für das die $(n-1)$-spaltige Scheibe $S_a(v)$ (mit Überschuss $1 \le c_v \le c$) ebenfalls nicht vollständig löschbar ist ($\tau(S_a(v)) > c_v$). Iteration liefert für jede nicht löschbare Schicht $S \subseteq [q]^q$ mit $c < 2^{q-3}$ eine nicht löschbare $n_0$-spaltige Teilschicht mit $n_0 = \max(4, \lfloor\log_2 c\rfloor + 3)$ und Überschuss $1 \le c^* \le c$.*

**Beweis.** Angenommen, für eine Spalte $a \in [n]$ wäre jede Scheibe $S_a(v)$ ($v \in [q]$) löschbar, d. h. es gäbe $E_v \subseteq S_a(v)$ mit $|E_v| = c_v := |S_a(v)| - q^{n-3} \ge 0$, sodass $S_a(v) \setminus E_v$ ein exaktes $\mathrm{OA}(q^{n-3}; n-3, n-1, q)$ ist. Dann hat $E = \bigcup_{v \in [q]} (\{v\} \times E_v) \subseteq S$ Größe $\sum_v c_v = c$, und alle $a$-Schnitte von $T = S \setminus E$ sind exakte OAs (also $h_{ij} = 0$ für alle $i, j \neq a$). Der Beweis des Komponentenkriteriums in Nr. 299 §5 gilt wörtlich für allgemeine Spaltenzahl $n \ge 4$ (die Anzahl gerader Teilmengen von $[n] \setminus \{a, i\}$ ist $2^{n-3}$). Wegen $|E| = c < 2^{n-3}$ hat keine Komponente von $E$ Größe $\ge 2^{n-3}$, also $L = 0$ und $\tau(S) \le c$, Widerspruch. $\square$

---

## 4. Ein-Achsen-Kriterium und feldfreier Box-Ausschluss (Satz 3, unbedingt)

Beide Ergebnisse dieses Abschnitts kommen **vollständig ohne Linearität, Körper- oder Gruppenstruktur** aus und verwenden ausschließlich den Mindestabstand $d_{\min} \ge 3$ eines exakten $\mathrm{OA}$.

**Satz 3a (Ein-Achsen-Kriterium für reine $m$-fach-Phantome).** *Sei $S' \subseteq [q]^n \setminus \{0^n\}$ ($n \ge 4, m \ge 1$) ein reines $m$-fach-Phantom. Dann existiert auf **keiner einzigen Achse** $i \in [n]$ ein (beliebiges, auch nichtlineares) exaktes $\mathrm{OA}(q^{n-2}; n-2, n, q)$ $C$, das auf allen $q - 1$ guten Scheiben $a \neq 0$ mit $S'$ übereinstimmt ($C_i(a) = S'_i(a)$ für alle $a \in [q] \setminus \{0\}$).*

**Beweis.** Sei o. B. d. A. $i = 1$ und $C$ ein exaktes $\mathrm{OA}(q^{n-2}; n-2, n, q)$ mit $C_1(a) = S'_1(a)$ für alle $a \neq 0$. Fixiere eine beliebige andere Koordinate $r \in \{2, \dots, n\}$ und ein beliebiges $b \in [q] \setminus \{0\}$. Dann sind $A := C_r(b)$ und $B := S'_r(b)$ zwei exakte $\mathrm{OA}(q^{n-3}; n-3, n-1, q)$, die auf allen $q - 1$ Scheiben $x_1 = a$ ($a \neq 0$) übereinstimmen. Setze $A_0 = \{x_{-1} : (0, x_{-1}) \in A\}$ und $B_0 = \{x_{-1} : (0, x_{-1}) \in B\}$ (beide als Teilmengen von $[q]^{n-2}$ auf den Koordinaten $[n] \setminus \{1, r\}$). Für jede Koordinate $j \in [n] \setminus \{1, r\}$ gilt
$$\pi_j(A_0) = \pi_{1, j}(A) - \sum_{a \neq 0} \pi_j(A_a) = \mathbf{1}_{[q]^{n-3}} - \sum_{a \neq 0} \pi_j(B_a) = \pi_j(B_0).$$
Angenommen, es gäbe $x \in A_0 \setminus B_0$. Wegen $n \ge 4$ gibt es zwei verschiedene Koordinaten $j_1, j_2 \in [n] \setminus \{1, r\}$. Aus $\pi_{j_\ell}(x) \in \pi_{j_\ell}(B_0)$ folgen Punkte $y_1, y_2 \in B_0$ mit $\pi_{j_1}(y_1) = \pi_{j_1}(x)$ und $\pi_{j_2}(y_2) = \pi_{j_2}(x)$. Wegen $x \notin B_0$ gilt $\Delta(x, y_1) = \{j_1\}$ und $\Delta(x, y_2) = \{j_2\}$, also $y_1 \neq y_2$ und $d_H(y_1, y_2) = 2$, im Widerspruch zu $d_{\min}(B_0) \ge d_{\min}(B) \ge 3$.

Also gilt $A_0 = B_0$, d. h. $C_r(b) = S'_r(b)$ für alle $r \in \{2, \dots, n\}$ und alle $b \neq 0$. Da jeder Punkt in $[q]^n \setminus \{0^n\}$ mindestens eine Nichtnull-Koordinate hat, folgt $S' \setminus \{0^n\} = C \setminus \{0^n\}$. Mit $0^n \notin S'$ ergibt das $|S'| = |C \setminus \{0^n\}| \le |C| = q^{n-2}$, Widerspruch zu $|S'| = q^{n-2} + m$. $\square$

**Satz 3b (Feldfreier Box-Ausschluss für allgemeines festes $c$).** *Sei $S \subseteq [q]^q$ eine Schicht mit $|S| = Q + c$, $P$ ein Korrekturmultiset der Masse $c$ mit $\pi_I(S) = \mathbf{1} + \pi_I(P)$ für alle Paare $I$, und $D = \prod_{i=1}^q D_i$ die Defektbox ($|D_i| \le c$). Gibt es ein (beliebiges, auch nichtlineares) exaktes $\mathrm{OA}(Q; q-2, q, q)$ $C$, das außerhalb von $D$ mit $S$ übereinstimmt ($S \setminus D = C \setminus D$), und gilt*
$$q \ge (c - 1)^2 + 6 \quad \text{(scharf: } q \ge 4 \text{ für } c = 1, \; q \ge 5 \text{ für } c = 2, \; q \ge 8 \text{ für } c = 3\text{)},$$
*so gilt $C \subseteq S$, also $\tau(S) = c$ und $M(S) \le c$ (und unter $q \ge c + \lfloor\log_2 c\rfloor + 2$ zudem $S \setminus C = P$).*

**Beweis.** Setze $B = \mathbf{1}_S - \mathbf{1}_C - P$; nach Voraussetzung liegt $\operatorname{supp}(B) \subseteq D$, und alle $(q-2)$-Marginalen von $B$ verschwinden. Für $c = 1$ ist $D$ ein einzelner Punkt und eine nichttriviale Nullmarginale auf einem Punkt unmöglich, also $B = 0$. Sei nun $c \ge 2$, und angenommen, es gäbe ein $y \in C \setminus S$. Dann ist $B(y) = -1 - P(y) \le -1 < 0$, also $y \in D$.

Betrachte für jedes Tripel $J = \{i, j, k\} \in \binom{[q]}{3}$ den $3$-Schnitt $D_J(y) = \{z \in D : z_l = y_l \; \forall l \notin J\}$. Wie in Nr. 291 §2 verschwinden alle eindimensionalen Marginalen von $B|_{D_J(y)}$ (sie sind $(q-2)$-Marginalen von $B$), und die negativen Stellen von $B|_{D_J(y)}$ können nicht alle auf einer einzigen Koordinatengeraden durch $y$ liegen: Lägen alle negativen Stellen etwa auf $\{z_j = y_j, z_k = y_k\}$, so erzwängen die Nullmarginalen für $z_j \neq y_j$ und $z_k \neq y_k$ das Verschwinden von $B$ abseits dieser Geraden, und die Nullmarginale bei $z_i = y_i$ gäbe $0 = B(y) \le -1$, Widerspruch.

Nenne ein Tripel $J$ **gut**, wenn es ein $z_J \in C \cap D$ mit $\Delta(y, z_J) = J$ gibt, und sonst **schlecht**.
1. *Schlechte Tripel:* Jede negative Stelle $z \neq y$ in $D_J(y)$ liegt in $C \cup P_0$; wegen $d_{\min}(C) \ge 3$ und da $J$ schlecht ist, liegt keine zweite $C$-Zeile in $D_J(y)$. Also müssen Wörter aus $P_0$ mindestens zwei Bewegungskoordinaten in $J$ relativ zu $y$ liefern: Entweder existiert $p \in P_0$ mit $\Delta(p, y) \subseteq J$ und $|\Delta(p, y)| \in \{2, 3\}$, oder zwei Wörter $p_1, p_2 \in P_0$ mit $|\Delta(p_1, y)| = |\Delta(p_2, y)| = 1$ auf verschiedenen Achsen in $J$. Seien $a, b_2, b_3$ die Anzahlen der $p \in P_0$ im Abstand $1, 2, 3$ zu $y$ ($a + b_2 + b_3 \le c$). Jedes der höchstens $\binom{a}{2} + b_2$ Paare trifft $q - 2$ Tripel, jedes der $b_3$ Tripel trifft eines. Wegen $q - 2 \ge 2 > 1$ wird $(\binom{a}{2} + b_2)(q - 2) + b_3$ bei $b_3 = 0$ maximiert, und zwar durch $M_c (q - 2)$ mit $M_2 = 2$ (bei $b_2 = 2$) und $M_c = \binom{c}{2}$ für $c \ge 3$ (Konvexität in $a \in [0, c]$). Somit $\#\{\text{schlechte } J\} \le M_c (q - 2)$.
2. *Gute Tripel:* Fixiere ein Paar $\{i, j\} \in \binom{[q]}{2}$. Für zwei verschiedene gute Tripel $J_1 = \{i, j, k_1\}$ und $J_2 = \{i, j, k_2\}$ ($k_1 \neq k_2$) können die Paare $((z_{J_1})_i, (z_{J_1})_j)$ und $((z_{J_2})_i, (z_{J_2})_j)$ aus $(D_i \setminus \{y_i\}) \times (D_j \setminus \{y_j\})$ nicht übereinstimmen — sonst hätten $z_{J_1}, z_{J_2} \in C$ Unterschiedsmenge $\{k_1, k_2\}$, also $d_H(z_{J_1}, z_{J_2}) = 2$, Widerspruch zu $d_{\min}(C) \ge 3$. Je Paar $\{i, j\}$ gibt es daher höchstens $(c - 1)^2$ gute Tripel. Doppelzählung über alle $\binom{q}{2}$ Paare liefert
   $$\#\{\text{gute } J\} \le \frac{(c - 1)^2}{3} \binom{q}{2}.$$
3. *Widerspruch:* Summation ergibt $\binom{q}{3} \le \frac{(c-1)^2}{3}\binom{q}{2} + M_c (q - 2)$, äquivalent zu
   $$q(q - 1)\big(q - 2 - (c - 1)^2\big) \le 6 M_c (q - 2).$$
   Für $c = 2$ ($M_2 = 2$) steht $q(q-1)(q-3) \le 12(q-2)$, was für $q \ge 5$ scheitert ($40 > 36$ bei $q = 5$). Für $c = 3$ ($M_3 = 3$) steht $q(q-1)(q-6) \le 18(q-2)$, was für $q \ge 8$ scheitert ($112 > 108$ bei $q = 8$). Für beliebiges $c \ge 3$ und $q \ge (c-1)^2 + 6$ gilt $q - 2 - (c-1)^2 \ge 4$ und $q(q-1)/(q-2) > q + 1 \ge c^2 - 2c + 8$, also
   $$\text{LHS} > 4(q - 2)(c^2 - 2c + 8) = (q - 2)(4c^2 - 8c + 32) > (q - 2)(3c^2 - 3c) = 6\binom{c}{2}(q - 2) = \text{RHS},$$
   da $c^2 - 5c + 32 = (c - 5/2)^2 + 103/4 > 0$.

Also fehlt keine Zeile von $C$ in $S$, d. h. $C \subseteq S$. Damit ist $E = S \setminus C$ eine Menge von $c$ Zeilen mit konfliktfreiem Rest $C$, also $\tau(S) = c$ und $M(S) \le c$; wegen $\pi_I(E) = \pi_I(P)$ folgt unter Nr. 287 sofort $E = P$. $\square$

*Bemerkung.* Satz 3b ersetzt für $c = 3$ ab $q \ge 8$ die endliche $\mathbb{F}_7$-Computerrechnung aus Nr. 291 durch ein 10-zeiliges, feldfreies Zählargument und gilt unmittelbar für alle festen $c$.

---

## 5. Stärkstes bedingtes Ergebnis: Gruppen-Synchronisation (Satz 4)

Die Kombination aus Satz 1, Satz 2a und Satz 3a reduziert das Problem vollständig auf die Frage, ob die guten Scheiben eines reinen $m$-fach-Phantoms auf einer Achse zu einem gemeinsamen $\mathrm{OA}$ zusammenkleben. Wir formulieren nun die **klare strukturelle Zusatzannahme** an die exakten guten Scheiben:

> **Zusatzannahme (G) (Gruppenaffinität guter Scheiben).** Jede gute Scheibe $S_i(a)$ ($i \in [q], a \in G_i$) von $S$ ist nach unabhängigen koordinatenweisen Symbolumbenennungen $[q] \to G$ äquivalent zu einer Nebenklasse einer Untergruppe von $G^{q-1}$ für eine endliche Gruppe $G$ der Ordnung $q$.

*(Bemerkung: Jede Gruppe $G$, die einen gruppenaffinen Abstand-$3$-MDS-Code der Dimension $d \ge 2$ trägt, ist automatisch **abelsch**: In systematischer Form liefert das Fixieren von $d - 2$ Eingaben einen Homomorphismus $\psi : G \times G \to G$, der in jedem Argument bijektiv ist; aus $\psi_1(x)\psi_2(y) = \psi(x, e)\psi(e, y) = \psi(x, y) = \psi(e, y)\psi(x, e) = \psi_2(y)\psi_1(x)$ folgt die Kommutativität von $G$. Insbesondere umfasst (G) nicht nur lineare MDS-Codes über $\mathbb{F}_q$, sondern auch sämtliche additiven $\mathbb{F}_p$-linearen MDS-Codes sowie alle nicht-desarguesschen Translationsebenen-/Spread-Set-Codes über $q = p^r$! Für $q = 5, 7$ gilt (G) nach Kokkala–Krotov–Östergård unbedingt.)*

**Satz 4 (Gruppen-Synchronisation und volle Löschbarkeit unter (G)).** *Sei $c_0 \ge 1$ fest und $q \ge c_0 + \max(5, \lfloor\log_2 c_0\rfloor + 2)$. Erfüllt eine Schicht $S \subseteq [q]^q$ mit $|S| = Q + c$ ($c \le c_0$) die Zusatzannahme (G), so gilt $P \subseteq S$, $\tau(S) = c$ und $M(S) \le c$.*

**Beweis.** Angenommen, $P \not\subseteq S$ als Multiset. Wegen $q \ge c_0 + \lfloor\log_2 c_0\rfloor + 2$ liefert Satz 2a (Slice-Reduktion) ein reines $m$-fach-Phantom $S' \subseteq [q]^n \setminus \{0^n\}$ mit $1 \le m \le c_0$ und
$$n \ge q - c_0 + 1 \ge 6.$$
Da jedes Verkürzen (Fixieren von Koordinaten) einer Nebenklasse einer Untergruppe wieder eine Nebenklasse einer Untergruppe ist, erfüllt jede gute Scheibe $S'_i(a)$ ($i \in [n], a \neq 0$) von $S'$ ebenfalls die Gruppenaffinität (als $(n-1, q^{n-3}, 3)_q$-MDS-Code der Dimension $n - 3 \ge 3$). Wir führen dies in drei Schritten zum Widerspruch mit Satz 3a:

1. *Starrheit von Isotopien (Dimension $d \ge 2$):* Seien $A \subset G_1^{d+2}$ und $B \subset G_2^{d+2}$ ($d \ge 2$) gruppenaffine Abstand-$3$-MDS-Codes über (automatisch abelschen) Gruppen $G_1, G_2$ der Ordnung $q$, und sei $g = (g_1, \dots, g_{d+2})$ eine spaltenweise Bijektion mit $g(A) = B$. Schreibe $A$ systematisch als $u_{d+1} = b + \sum_{j=1}^d \varphi_j(u_j)$ mit Gruppenautomorphismen $\varphi_j \in \operatorname{Aut}(G_1)$ (Bijektivität folgt aus $d_{\min} \ge 3$), und analog $B$ mit $\varphi'_j \in \operatorname{Aut}(G_2)$. Fixiere $u_3 = \dots = u_d = 0$ (möglich wegen $d \ge 2$) und setze $x = \varphi_1(u_1)$, $y = \varphi_2(u_2)$, $f(z) = g_{d+1}(b + z) - g_{d+1}(b)$, $h_1(x) = \varphi'_1(g_1(\varphi_1^{-1}(x))) - \varphi'_1(g_1(0))$, $h_2(y) = \varphi'_2(g_2(\varphi_2^{-1}(y))) - \varphi'_2(g_2(0))$. Dann gilt $f(x + y) = h_1(x) + h_2(y)$ für alle $x, y \in G_1$. Einsetzen von $y = 0$ bzw. $x = 0$ gibt $h_1 = f$ und $h_2 = f$, also $f(x + y) = f(x) + f(y)$: $f : G_1 \xrightarrow{\sim} G_2$ ist ein Gruppenisomorphismus. Somit sind $G_1 \cong G_2$ und alle Komponenten $g_1, \dots, g_{d+2}$ gruppenaffin (Gruppenisomorphismus plus Translation).

2. *Globale Synchronisation der Koordinaten ($n \ge 6$):* Wie in Nr. 290 §2 wähle drei Achsen $1, 2, 3$ und gute Scheiben $J = S'_2(b_0)$, $K = S'_3(c_0)$ ($b_0, c_0 \neq 0$). Identifiziere die Alphabete außerhalb Spalte $2$ mit einer festen abelschen Gruppe $G$, sodass $J$ gruppenaffin ist. Sei $g = (g_r)_{r \neq 3}$ eine Umbenennung, die $K$ gruppenaffin macht. Auf $J \cap K$ (einem $(n-2, q^{n-4}, 3)_q$-Code der Dimension $n - 4 \ge 2$) erzwingt Schritt 1, dass $g_r$ für alle $r \notin \{2, 3\}$ gruppenaffin ist. Globales Anwenden von $g_2$ auf Spalte $2$ lässt $J$ gruppenaffin und macht $K$ gruppenaffin. Für jede gute Scheibe $S'_1(a)$ ($a \neq 0$) zeigt Vergleich ihrer eigenen Gruppen-Umbenennung mit $J$ und $K$ (jeweils auf Schnitten der Dimension $n - 4 \ge 2$), dass alle Komponenten außerhalb Spalte $1$ gruppenaffin sind; somit ist $S'_1(a)$ in denselben globalen Koordinaten gruppenaffin. Da nun auf drei Achsen $1, 2, 3$ gruppenaffine Referenzscheiben vorliegen, werden analog **alle** guten Scheiben $S'_l(a)$ ($l \in [n], a \neq 0$) in derselben globalen Gruppe $G$ gruppenaffin.

3. *Parallelität und Ein-Achsen-Erweiterung:* Für jedes $a \in G \setminus \{0\}$ sei $S'_1(a) = v_a + K_a$ mit einer Untergruppe $K_a \subset G^{n-1}$ der Ordnung $q^{n-3}$ und Mindestabstand $\ge 3$. Für jedes $j \in \{2, \dots, n\}$ und ein festes $b \neq 0$ ist $S'_j(b) = w_b + L_b$ eine Nebenklasse; für zwei beliebige $a, a' \neq 0$ sind $S'_1(a) \cap S'_j(b)$ und $S'_1(a') \cap S'_j(b)$ die Fasern $x_1 = a$ und $x_1 = a'$ derselben Nebenklasse $w_b + L_b$, also beide Nebenklassen derselben Untergruppe $L_b \cap \{x_1 = 0\}$. Daraus folgt
   $$K_a \cap \{x_j = 0\} = L_b \cap \{x_1 = 0\} = K_{a'} \cap \{x_j = 0\} \qquad \forall j \in \{2, \dots, n\}.$$
   Zu jedem $v \in K_a$ existiert (da $K_a$ Stärke $n - 3$ hat und $n \ge 5$) ein eindeutiges $w \in K_a$ mit $w_2 = 0$ und $w_l = v_l$ für alle $l \in \{5, \dots, n\}$ (zusammen $1 + (n - 4) = n - 3$ Koordinaten). Dann liegt $w \in K_a \cap \{x_2 = 0\} = K_{a'} \cap \{x_2 = 0\}$ und $v - w \in K_a \cap \{x_5 = 0\} = K_{a'} \cap \{x_5 = 0\}$, also $v = w + (v - w) \in K_{a'}$. Somit gilt $K_a = K_{a'} =: K_1$ für alle $a \neq 0$.

   Sei $\phi : G^{n-1} \to Q_1 := G^{n-1} / K_1$ der kanonische Quotient ($|Q_1| = q^2$), sodass $\phi(x_{-1}) = s(a)$ auf $S'_1(a)$ konstant ist ($a \neq 0$). Auf $S'_2(b_0) = w_0 + L_0$ ist die Abbildung $x \mapsto \phi(b_0, x_3, \dots, x_n)$ gruppenaffin und konstant auf jeder $x_1$-Faser (da $L_0 \cap \{x_1 = 0\} = K_1 \cap \{x_2 = 0\} \subseteq \ker \phi$). Da $S'_2(b_0)$ surjektiv auf $x_1 \in G$ projiziert, definiert dies eine eindeutig bestimmte gruppenaffine Abbildung $\tilde{s}(x_1) = \tilde{s}(0) + \alpha(x_1)$ ($\alpha \in \operatorname{Hom}(G, Q_1)$) mit $\tilde{s}(a) = s(a)$ für alle $a \neq 0$. Setze
   $$C' := \{(x_1, x_{-1}) \in G^n : \phi(x_{-1}) = \tilde{s}(x_1)\}.$$
   Offenbar gilt $|C'| = q \cdot |K_1| = q^{n-2}$ und $C'_1(a) = S'_1(a)$ für alle $a \neq 0$. Wir prüfen $d_{\min}(C') \ge 3$: Hätte ein von $0$ verschiedenes $(x_1, x_{-1})$ in $K' = \{\phi(x_{-1}) = \alpha(x_1)\}$ Gewicht $\le 2$, so erzwänge $x_1 = 0$ sofort $x_{-1} \in K_1 \setminus \{0\}$ (unmöglich wegen $d_{\min}(K_1) \ge 3$). Bei $x_1 \neq 0$ hätte $x_{-1}$ Gewicht $\le 1$, also $x_{-1} = y e_j$ ($j \in \{2, \dots, n\}, y \in G$) und $\alpha(x_1) = \phi(y e_j)$. Da $q \ge 3$, wähle $a \in G \setminus \{0, -x_1\}$ und setze $a' = a + x_1 \neq 0$. Für jedes $z \in S'_1(a)$ gilt dann $\phi(z + y e_j) = s(a) + \alpha(x_1) = s(a')$, also $z + y e_j \in S'_1(a')$, und damit $\pi_j(S'_1(a)) = \pi_j(S'_1(a'))$. Folglich deckte $\pi_{1, j}(S')$ alle $q^{n-3} \ge 27$ Tupel von $\pi_j(S'_1(a))$ mehrfach ab — Widerspruch dazu, dass in einem reinen $m$-fach-Phantom ausschließlich das eine Tupel $0^{n-2}$ mehrfach getroffen wird.

   Also ist $C'$ ein exaktes $\mathrm{OA}(q^{n-2}; n-2, n, q)$ mit $C'_1(a) = S'_1(a)$ für alle $a \neq 0$. Das widerspricht Satz 3a! $\square$

---

## 6. Exakte kleine Fälle: $q = 5, c = 2$ (unbedingt) und $q = 4, c = 2$

Alle Rechnungen liegen reproduzierbar unter [`scripts/fernziel/kleine_defekte/`](../../scripts/fernziel/kleine_defekte/) mit [`SHA256SUMS`](../../scripts/fernziel/kleine_defekte/SHA256SUMS) und Protokoll [`out.txt`](../../scripts/fernziel/kleine_defekte/out.txt) (Aufruf: `bash scripts/fernziel/kleine_defekte/run_all.sh`).

### 6.1 Unbedingter Satz für $q = 5, c = 2$ (ohne Linearitätsannahme)

**Satz 5 ($q = 5, c = 2$).** *Jede duplikatfreie Schicht $S \subseteq [5]^5$ der Stärke $3$ mit $|S| = 5^3 + 2 = 127$ Zeilen ist vollständig löschbar: $P \subseteq S$, $S \setminus P$ ist ein exaktes $\mathrm{OA}(125; 3, 5, 5)$, $\tau(S) = 2$ und $M(S) \le 2$.*

**Beweis.** Wegen $c + \lfloor\log_2 c\rfloor = 2 + 1 = 3 = q - 2$ greift Nr. 287. Wäre $P \not\subseteq S$, so lieferte Satz 2a (Slice-Reduktion) für $m = 1$ ein $4$-spaltiges $1$-fach-Phantom über $[5]$ (oder für $m = 2$ ein $5$-spaltiges, nach Fixieren einer Koordinate auf $0$ also ein $4$-spaltiges $2$-fach-Phantom über $[5]$). Beide werden durch erschöpfende Backtracking-Suche ausgeschlossen:
- `phantom_multi_sym.c` (exakte Symmetriebrechung auf der $(0,0,*,*)$-Faser nach geordneten Typen $(n_2 \ge n_3, m_{23})$, da kein Nichtnullsymbol in Spalte $2$ oder $3$ doppelt auftreten kann):
  - $q = 5, m = 1$ ($26$ Zeilen): `NONE` in $3.612.866$ Knoten (unabhängige Bestätigung von Nr. 288).
  - $q = 5, m = 2$ ($27$ Zeilen): `NONE` in $375.172$ Knoten ($6$ Wurzeln).
  - Ergänzend: $q = 5, m = 3$ ($28$ Zeilen): `NONE` ($10.079$ Knoten); $q = 5, m = 4$ ($29$ Zeilen): `NONE` ($39.496$ Knoten).
  - Positivkontrolle: $q = 6, m = 1$ ($37$ Zeilen): `WITNESS FOUND` in $552.104$ Knoten (explizites $4$-spaltiges Phantom mit $n_2 = n_3 = 0, m_{23} = 2$).
- `phantom_indep_verify.c` (unabhängig geschriebene zweite Implementierung mit expliziter Teilmengenverzweigung ohne `used`-Mutation):
  - $q = 4, m = 1, 2, 3$ vollständig **ohne** jede Symmetriebrechung: jeweils `NONE` ($31.130 / 23.039 / 9.008$ Knoten).
  - $q = 5, m = 2$ über alle $10$ geordneten $(n_2, n_3, m_{23})$-Wurzeln (ohne Spaltentausch $2 \leftrightarrow 3$): `NONE` in $621.493$ Knoten.

Damit sind beide Zweige der Slice-Reduktion leer; es folgt $P \subseteq S$, $\tau(S) = 2$ und $M(S) \le 2$. $\square$

*(Für $q = 5, c = 3$ greift Nr. 287 nicht mehr ($3 + 1 = 4 > 3$). Satz 2b zeigt immerhin, dass jede hypothetische nicht löschbare $(5, 128)$-Schicht auf jeder Koordinate eine nicht löschbare $4$-Scheibe mit Überschuss $c_v \in \{2, 3\}$ besitzen müsste.)*

### 6.2 Kontrast bei $q = 4, c = 2$ und in $4$ Spalten

Bei $q = 4, c = 2$ ($18$ Zeilen, Stärke $2$) gilt Nr. 287 nicht ($2 + 1 = 3 > 2$), und die Schranke $M(S) \le c$ ist **falsch** (verifiziert in `kleine_defekte_checks.py`):
1. **Ohne $2$-Wort-Korrekturmuster ($4$ Spalten, beliebiges Primzahlpotenz-$q \ge 4$):** Starte im linearen $\mathrm{OA}(q^2; 2, 4, q)$ $\{(x, y, x + y, x + \alpha y)\}$ ($\alpha \notin \{0, 1\}$), ersetze die beiden Zeilen $(0, 0, 0, 0)$ und $(0, 1, 1, \alpha)$ durch $(0, 0, 1, 0), (0, 1, 0, \alpha), (2, 0, 0, 0), (3, 1, 1, \alpha)$ (wobei $2, 3 \in \mathbb{F}_q \setminus \{0, 1\}$ verschieden). Die $q^2 + 2$ Zeilen sind duplikatfrei, decken alle $6$ Paarprojektionen, besitzen **kein** $2$-Wort-Korrekturmuster $P$ und enthalten vier knotendisjunkte Konfliktkanten (also $M(S) \ge 4 > 2$; bei $q = 4$ exakt $M(S) = \tau(S) = 4$). Verifiziert für $q = 4, 5, 7, 8, 9$. (Bei $n \ge 5$ Spalten schlägt derselbe Tausch fehl, da jede Koordinate in mindestens einer gebrochenen Projektion erhalten bleibt und daher die entfernten Zeilen selbst wieder erzwungen werden.)
2. **Mit $2$-Wort-Korrekturmuster $P = \{0000, p_2\}$ bei $q = 4, c = 2$ ($0000 \notin S$):** Erschöpfende Klassifikation nach $d = d_H(0000, p_2) \in \{0, 1, 2, 3, 4\}$:
   - $d = 0$ ($m = 2$, Doppelphantom): `NONE` ($1.331$ bzw. $23.039$ Knoten; auch $m = 3$: `NONE`).
   - $d = 1$ ($p_2 = 1000$): `NONE` ($30.735$ Knoten).
   - $d = 2$ ($p_2 = 1100$): `NONE` ($52.933$ Knoten).
   - $d = 3$ ($p_2 = 1110$): **Zeuge gefunden** ($1.056$ Knoten), $0000, 1110 \notin S$, exakt $M(S) = \tau(S) = 5$.
   - $d = 4$ ($p_2 = 1111$): **Zeuge gefunden** ($65$ Knoten), $0000, 1111 \notin S$, exakt $M(S) = \tau(S) = 6$.
   Die Existenz für $d = 3, 4$ bei $q = 4$ beruht darauf, dass das Fixieren einer Trennkoordinate hier ein **$3$-spaltiges** Phantom (Stärke $1$) erzeugt — solche existieren für alle $q \ge 3$ —, während ab $q = 5$ mindestens $4$-spaltige Phantome erzwungen werden.

---

## 7. Wo der allgemeine Fall hängt: Nicht-gruppenaffine gute Scheiben

Durch Satz 1, Satz 2a, Satz 3a und Satz 4 ist die genaue Blockade für eine unbedingte Entscheidung lokalisiert:

1. **Einzige offene Lücke:** Existiert für große $q$ (und $n = q - O(1)$) ein reines $m$-fach-Phantom $S' \subseteq [q]^n \setminus \{0^n\}$ ($1 \le m \le c_0$), dessen gute Scheiben $S'_i(a)$ ($a \neq 0$) auf *keiner* Achse zu einem gemeinsamen $\mathrm{OA}(q^{n-2}; n-2, n, q)$ ergänzbar sind?
2. **Warum (G) für allgemeine $q$ nicht von selbst gilt (expliziter Beweis für $q = p^2 \ge 9$):**
   Sei $p \ge 3$ prim, $q = p^2$, $G = \mathbb{F}_p^2$, $5 \le n \le q$, und $u_1, \dots, u_{n-1} \in \mathbb{F}_p^2$ paarweise verschieden (mit $(0,0), (0,1), (1,0)$ darunter). Wähle ein Nichtquadrat $\alpha \in \mathbb{F}_p^\times$ und setze
   $$M_0 = \begin{pmatrix} 0 & 1 \\ \alpha & 0 \end{pmatrix}, \qquad M_1 = \begin{pmatrix} 0 & 1 \\ (\alpha - 1)/4 & 1 \end{pmatrix}.$$
   Beide Matrizen haben Diskriminante $\alpha$ (Nichtquadrat), also keine Eigenwerte in $\mathbb{F}_p$, und $M_1 \notin \operatorname{span}_{\mathbb{F}_p}(I, M_0)$ (Vergleich der Diagonaleinträge $(0, 0)$ und $(1, 1)$ gibt $\mu = 0$ und $\mu = 1$). Setze $M(0) = M_0$ und $M(a_1) = M_1$ für $a_1 \in \mathbb{F}_p \setminus \{0\}$, und definiere
   $$C^* = \left\{ \big((a_1, a_2), \, x_1, \dots, x_{n-1}\big) \in (\mathbb{F}_p^2)^n : \sum_{i=1}^{n-1} x_i = 0, \; a_1 = \sum_{i=1}^{n-1} u_i \cdot x_i, \; a_2 = \sum_{i=1}^{n-1} (u_i M(a_1)) \cdot x_i \right\}.$$
   - *Exaktes $\mathrm{OA}(q^{n-2}; n-2, n, q)$:* Zwei verschiedene Wörter mit $\sum x_i = 0$ haben auf den letzten $n - 1$ Koordinaten Abstand $0$ (dann gleiches $(a_1, a_2)$) oder $\ge 2$. Bei Abstand $2$ (Differenz $\pm\Delta \neq 0$ auf $\{i, j\}$) ist entweder $a'_1 - a_1 = (u_i - u_j) \cdot \Delta \neq 0$, oder $a'_1 = a_1$ und dann $a'_2 - a_2 = ((u_i - u_j) M(a_1)) \cdot \Delta \neq 0$, da $u_i - u_j$ und $(u_i - u_j) M(a_1)$ wegen fehlender Eigenwerte linear unabhängig sind. In beiden Fällen gilt $x'_0 \neq x_0$, also Gesamtabstand $\ge 3$.
   - *Nicht äquivalent zu irgendeinem gruppenaffinen Code:* Wäre $g(C^*)$ für spaltenweise Bijektionen $g = (g_0, g_1, \dots, g_{n-1})$ gruppenaffin über einer Gruppe $H$, so müssten nach Satz 4 Schritt 1 (angewendet auf die $\mathbb{F}_p$-affine $(n-1)$-Scheibe $C^*_0(0, 0)$ der Dimension $n - 3 \ge 2$) alle $g_1, \dots, g_{n-1}$ gruppenaffin $\mathbb{F}_p^2 \xrightarrow{\sim} H$ sein. Dann wären $C^*_0(0, 0)$ und $C^*_0(1, 0)$ bereits in $(\mathbb{F}_p^2)^{n-1}$ parallele Nebenklassen, was $u_i M_1 = \lambda u_i M_0 + \mu u_i + w$ für alle $i \le n - 1$ und wegen der affinen Basis $(0,0), (0,1), (1,0)$ sofort $M_1 = \lambda M_0 + \mu I$ erzwänge — Widerspruch!

   Insbesondere sind für jedes ungerade Primzahlquadrat $q = p^2 \ge 9$ auch die verkürzten Codes der Länge $q - 1$ echte **nicht-gruppenaffine** $(q-1, q^{q-3}, 3)_q$-MDS-Codes (analog existieren laut Kokkala–Krotov–Östergård bereits bei $q = 8$ genau $8$ Äquivalenzklassen von $(7, 8^5, 3)_8$-Codes, darunter nicht-additive; für Primzahlen $q = p \ge 11$ ist die Klassifikation offen).

3. **Warum der direkte Umbau von $C^*$ bei $q = 9$ dennoch kein Phantom liefert:**
   Versucht man bei $q = 9$ ($p = 3$), $C^*$ nur auf den drei Scheiben $a_1 = 0$ zu einem $c = 1$-Phantom bei $0^n$ umzubauen, so erzwingen die Projektionen $\pi_{0, j}$ ($j = 1, \dots, n - 1$) zunächst $S_{\text{bad}} \subseteq (\{0\} \times \mathbb{F}_3) \times M^{(0)}$ mit $M^{(0)} = \{\sum x_i = 0, \, \sum u_i \cdot x_i = 0\}$. Da jede $\pi_{j, k}$-Faser von $M^{(0)}$ Größe $3$ hat, ist ein solcher Umbau äquivalent zu zwei exakten $\mathrm{OA}(9^{n-3}; n-3, n-1, 9)$ $A_1, A_2 \subset M^{(0)}$ mit $A_1 \cap A_2 = \{0^{n-1}\}$ (dann ist $A_0 = M^{(0)} \setminus (A_1 \cup A_2)$ automatisch das fehlende $(n-1)$-spaltige Phantom). Hält man $A_1 = \{x \in M^{(0)} : L(x) = 0\}$ linear fest, reduziert sich die Wahl von $A_2 \setminus \{0^{n-1}\} \subset R = M^{(0)} \setminus A_1$ auf eine $2$-Färbung des Faser-Graphen $\Gamma$ (Kanten = die beiden $R$-Punkte jeder $(j, k)$-Faser über $z \neq 0^{n-3}$), bei der sämtliche Gewicht-$2$-Vektoren $\pm v_{jk}$ dieselbe Farbe $A_0$ erhalten. In `kleine_defekte_checks.py` ergibt sich für $q = 9$:
   - $n = 4$: $|R| = 18$, $3$ Komponenten, davon $1$ mit beiden $L$-Werten auf Gewicht-$2$-Vektoren (`bad_comps = 1`);
   - $n = 5$: $|R| = 162$, **zusammenhängend** (`comps = 1`, `bad_comps = 1`);
   - $n = 6$: $|R| = 1458$, **zusammenhängend** (`comps = 1`, `bad_comps = 1`).
   Der direkte Umbau in $M^{(0)}$ scheitert also; ob ein nicht-additives Phantom (etwa bei $q = 8$ oder $q = 9$ mit gleichzeitiger Störung mehrerer Achsen) existiert oder ob eine gruppenfreie Synchronisation für $(q-1, q^{q-3}, 3)_q$-MDS-Codes gilt, bleibt offen.
