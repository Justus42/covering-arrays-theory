Außerhalb der Stufen — unabhängige Gegenlese, kein eigenmächtiger Registerstatus.

# Gegenlese Einkarte (Fable §2, §3 und Lemma E3 in §4.3; Nr. 248–250)

**Datum:** 16.12.2026 · **Phase:** R3/R4 (`t = q`) · **Lauf-ID:** `GEGENLESE-EINKARTE` · **Modell:** Gemini 4 Neon (Reasoning: hoch) · **Zielzelle:** `CA(q^q + d; q, q+2, q)` · **Basis:** `main @ 9623773` (nach Merge von `#484`) · **Branch:** `gemini/gegenlese-einkarte`.

**Gegenstand:** [`docs/fernziel/claude/R3_TQ_EINKARTE_FABLE.md`](claude/R3_TQ_EINKARTE_FABLE.md) (Fable / Claude Code, SHA-256 `c0198aae2c3f7585b41435df0899a573fe9bee80a7f7b2229252862850a9365f`), ausschließlich §2 (Lemma G1, Lemma G2, Korollar G3, Rollen), §3 (Satz E1, Korollar E2, Bedingung Q∥) und Lemma E3 in §4.3 (Nr. 248–250). Nicht geprüft (Skizze bzw. außerhalb des Auftrags): §4.1–§4.2, Isoperimetrie-Grenze in §4.3, §4.4, §5 (Sternwelt, Nr. 251) und §6 (`check.py`).

**Benutzt:** [`R3_TQ_ABNAHME_2_CLAUDE.md`](R3_TQ_ABNAHME_2_CLAUDE.md) (Nachträge 70–72), [`docs/THEOREMS.md`](../THEOREMS.md) (Nr. 237, 241, 242), [`R3_TQ_ORIENTIERUNGEN_ASTRA.md`](R3_TQ_ORIENTIERUNGEN_ASTRA.md) (§2 Auswahllemma), [`R3_TQ_GEGENLESE_ORIENTIERUNGEN_OPUS.md`](R3_TQ_GEGENLESE_ORIENTIERUNGEN_OPUS.md) (§1.1–§1.2, B1, K10–K13). Art der Arbeit: unabhängige Handprüfung (kein Suchlauf; Zeitbudget, Durchsatz und Bestwert entfallen). Die Lieferung, `docs/THEOREMS.md`, `docs/RUN_LOG.md` und `STATUS.md` wurden nicht verändert.

## 0. Gesamturteil

**Alle drei Nummern (248, 249, 250) tragen mit kleineren Textkorrekturen (K1–K7).** Es wurde kein Beweisfehler und keine Lücke gefunden. Alle tragenden Schritte — Inzidenzbilanz und Gleichheitsfall in §2, Hölder-Kette in G3, die Schritte 1–6 von E1 (insbesondere der Abzug über (A4), die Koordinatengeometrie und die Faserschranke $q - 1$), die 2-zu-2-Bilanz in E2, die Implikation Q∥ sowie der Abschlussbeweis von Lemma E3 — wurden einzeln nachgerechnet und sind schlüssig.

| Nr. | Gegenstand | Ergebnis | Fundstellen | Korrekturen |
|---|---|---|---|---|
| 248 | Lokale Fassung: Lemma G1, Lemma G2, Korollar G3, Rollen | **trägt mit Korrektur (Text)** | §2 (Z. 40–68) | K1–K3 |
| 249 | Parallelvervielfachung: Satz E1, Korollar E2, Bedingung Q∥ | **trägt mit Korrektur (Text)** | §3 (Z. 70–99) | K4–K6 |
| 250 | Abschlusslemma E3 (und exakte Anwendung auf $\{i, j\} \mid \text{Rest}$) | **trägt mit Korrektur (Text)** | §4.3 (Z. 124–130) | K7 |

## 1. Vorprüfung (A1)–(A4) und Lemma G1 (§2, Punkt 1): trägt mit Korrektur (Text)

### 1.1 Voraussetzungen (A1)–(A4) gegen Astra §2 und Opus §1.2

Unter den Voraussetzungen von Nr. 242 (geradeneinfach, Fenster $d \le C q^{q-2}$ mit festem $C > 0$, $0 \le h = o(q)$, $T = o(q)$, $N_1 = o(qR)$, festes $0 < \varepsilon < \min(1, 2/C)$, $s = 4(h + \lceil\sqrt{q}\rceil + 1) = o(q)$, $L = \lfloor\sqrt{q/(h+1)}\rfloor \to \infty$) sind (A1)–(A4) (Z. 28–32) durch das Auswahllemma (Astra §2, Opus §1.1–§1.2) vollständig gedeckt:

- **(A1):** In jedem benutzten Würfel $F + L_k$ gibt es keine H-Querfläche (Freiheit von $k$) und keine zweite parallele H-Fläche (Schritt (a) in Opus §1.2). Pro $(F, k)$ und Außenschicht $y_k \neq (z_F)_k$ existiert höchstens ein gewähltes Tripel $(F, k, y)$ (insbesondere $N \le |V|q(q-1)$).
- **(A2):** Beide Querflächen $ik, jk$ durch $y$ haben $L < m \le s$.
- **(A3):** Wegen $q - h \le m_F \le q$ für $F \in V \subseteq H$ gilt $R_V = |V|q(1 - o(1)) = (w + o(1))R$. Da $s < q - h$ für große $q$, sind $V$ und $\{G : L < m_G \le s\}$ disjunkt, also $\sum_{L < m \le s}(m - 1) \le R - R_V = (1 - w + o(1))R$.
- **(A4):** Nach Opus §1.1 hat jedes $F \in V$ höchstens $k_F + E_F < 4/\varepsilon + A = o(q)$ (mit $A = \sqrt{Tq}$) nicht freie Richtungen, gleichmäßig in $F \in V$. Ist $l$ frei für $F \in V$ und enthält $F + L_l$ eine zweite parallele H-Fläche $F' \parallel F$, so projizieren mindestens $m_{F'} - 2h \ge q - 3h$ Punkte von $F'$ längs $l$ auf leere Positionen von $F$ (Geradeneinfachheit schließt Projektion auf besetzte Punkte von $F$ aus) auf zwei belegten Geraden von $F$, liefern also mindestens $q - 3h$ Beiträge zu $N_2$. Da $N_2 = o(qR)$ über alle Paare $(F \in V, l \text{ frei})$ summiert, gibt es höchstens $N_2/(q - 3h) = o(R)$ solche Paare $(F, l)$.

### 1.2 Prüfung von Lemma G1 (Z. 42–52)

- **Höchstens ein Tripel je Dreierwürfel durch $y$:** Fixiere $y \in S$ und eine 3-Menge $\{a, b, c\}$ von Richtungen, also den Dreierwürfel $W = y + L_a + L_b + L_c$. Gehört ein gewähltes Tripel $(F, k, y) \in \mathcal{T}_y$ mit $F \parallel ij$ zu $\{i, j, k\} = \{a, b, c\}$, so gilt $F + L_k = W$. Nach (A1) ist $F$ die einzige H-Fläche in $W$. Damit liegen $F$, ihre Orientierung $\{i, j\} = \mathrm{dir}(F)$ und der Mittelpunkt $k = \{a, b, c\} \setminus \{i, j\}$ eindeutig fest. **Hält.**
- **Inzidenzen:** Eine Inzidenz an $y$ ist ein Paar $(e, c)$ aus einer Kante $e = \{a, b\} \in E(\Lambda_y)$ und einer dritten Richtung $c \in [q+2] \setminus \{a, b\}$. Jede Kante hat $(q + 2) - 2 = q$ dritte Richtungen, also gibt es $q \cdot |E(\Lambda_y)|$ Inzidenzen an $y$. Ein Tripel $(F, k, y) \in \mathcal{T}_y$ ($F \parallel ij$) hat nach (A2) die beiden verschiedenen Kanten $\{i, k\}, \{j, k\} \in E(\Lambda_y)$ und benutzt die beiden verschiedenen Inzidenzen $(\{i, k\}, j)$ und $(\{j, k\}, i)$. Da eine Inzidenz $(e, c)$ die 3-Menge $e \cup \{c\}$ und damit den Dreierwürfel $W$ durch $y$ festlegt, bestimmt jede Inzidenz nach dem ersten Punkt **höchstens ein** Tripel in $\mathcal{T}_y$; verschiedene Tripel in $\mathcal{T}_y$ benutzen daher verschiedene Inzidenzen. Über alle $y \in S$ folgt exakt
  $$2N = q \cdot \sum_{y \in S} |E(\Lambda_y)| - U, \qquad U \ge 0.$$
  **Hält.**
- **Kantenzahl und Schranke für $U$:** Jede Kante $\{a, b\} \in E(\Lambda_y)$ entspricht bijektiv der $ab$-Fläche $G = y + L_a + L_b$ mit $L < m_G \le s$, also $\sum_{y \in S} |E(\Lambda_y)| = \sum_{L < m_G \le s} m_G$. Für große $q$ ist $L \ge 1$, also für jede ganze Zahl $m_G > L$ stets $m_G \ge L + 1 \ge 2$ und $m_G / (m_G - 1) \le 1 + 1/L$. Mit (A3) und $L \to \infty$ folgt
  $$\sum_{y \in S} |E(\Lambda_y)| \le \left(1 + \frac{1}{L}\right)\sum_{L < m_G \le s}(m_G - 1) \le \left(1 + \frac{1}{L}\right)(1 - w + o(1)) R = (1 - w + o(1)) R.$$
  Zusammen mit $2N = (2w + o(1)) qR$ ergibt sich exakt
  $$U = q \sum_{y \in S} |E(\Lambda_y)| - 2N \le (1 - 3w + o(1)) qR.$$
  **Hält.**
- **Folgerungen (Z. 52):** Aus $U \ge 0$ und $qR > 0$ (für $q \ge 2$ gilt $d \ge 1$ nach K3′) folgt $w \le 1/3 + o(1)$, also insbesondere $1 - w \ge 2/3 - o(1) > 0$. Mit $w \ge 2/C - \varepsilon - o(1)$ und $\varepsilon \downarrow 0$ folgt $C \ge 6$. Der benutzte Inzidenzanteil ist $2N / (q \sum_y |E(\Lambda_y)|) \ge 2w/(1 - w) - o(1)$ (bei $w = 2/C$ der Wert $4/(C - 2)$). Textpräzisierung **K1** (fehlendes $-o(1)$ beim Nutzungsanteil; Abgrenzung des Geltungsbereichs gegen Nr. 237).
- **Rollen (Z. 68):** Für $G \parallel ik$, $G \notin H$ und $j \notin \{i, k\}$ mit eindeutiger H-Fläche $F \subseteq W = G + L_j$ gibt es genau die drei Orientierungen $F \parallel ik$ ($G$ Schicht), $F \parallel ij$ ($G$ Querfläche mit Mittelpunkt $k$) und $F \parallel kj$ ($G$ Querfläche mit Mittelpunkt $i$). Alle $y \in S \cap G$ bestimmen denselben Würfel $W$ und dieselbe H-Fläche $F$, haben dort also dieselbe geometrische Rolle. In Schichtrolle ($F \parallel ik$) hat ein etwaiges Tripel in $W$ den Mittelpunkt $j$ und Paar $\{i, k\}$, benutzt also die Inzidenzen $(\{i, j\}, k)$ und $(\{k, j\}, i)$, aber **nicht** $(\{i, k\}, j)$; die kleine Fläche $G$ verliert daher für jeden ihrer Punkte die dritte Richtung $j$. **Hält.**

## 2. Lemma G2 (§2, Punkt 2): trägt mit Korrektur (Text)

Sei $\Lambda = (V, E)$ ein einfacher Graph auf $n$ Ecken und $\mathcal{T}$ eine Menge von Kirschen mit Mittelpunkt, höchstens eine je 3-Menge.

- **Ungleichung $2|\mathcal{T}| \le (n - 2)|E|$:** Für $n < 2$ gilt $E = \emptyset$, $\mathcal{T} = \emptyset$ und $0 \le 0$. Für $n \ge 2$ zählt jede Kante $e \in E$ genau $n - 2$ Inzidenzen $(e, v)$ mit $v \in V \setminus e$. Jede Kirsche in $\mathcal{T}$ benutzt zwei verschiedene Inzidenzen derselben 3-Menge; da je 3-Menge höchstens eine Kirsche in $\mathcal{T}$ liegt, sind die benutzten Inzidenzen paarweise verschieden. **Hält.**
- **Gleichheitsfall bei $E \neq \emptyset$ ($\Rightarrow$):**
  1. Bei Gleichheit wird jede Inzidenz $(e, v)$ ($e \in E, v \notin e$) von einer Kirsche $T \in \mathcal{T}$ auf $e \cup \{v\}$ benutzt, die $e$ enthält.
  2. Enthält eine 3-Menge $W$ mindestens eine Kante $e$, so trägt $W$ eine Kirsche $T \in \mathcal{T}$ und somit mindestens zwei Kanten. Enthielte $W$ alle drei Kanten, bliebe die dem Mittelpunkt von $T$ gegenüberliegende Kante $e'$ mit dem Mittelpunkt $m$ als unbenutzte Inzidenz $(e', m)$, weil $W$ höchstens eine Kirsche in $\mathcal{T}$ trägt — Widerspruch. Also enthält jede 3-Menge mit mindestens einer Kante **genau zwei** Kanten.
  3. Wähle wegen $E \neq \emptyset$ eine Kante $\{a, c\} \in E$. Setze $A = N(c)$ und $B = N(a)$. Da $\Lambda$ einfach ist, gilt $a \in A$, $c \in B$, $c \notin A$, $a \notin B$. Für jede weitere Ecke $x \in V \setminus \{a, c\}$ hat $\{a, c, x\}$ die Kante $ac$, also genau eine der Kanten $ax, cx$. Daher gilt $A \cap B = \emptyset$ und $A \cup B = V$ (mit $|A|, |B| \ge 1$).
  4. Innerhalb von $A$ gibt es keine Kante (sonst Dreieck mit $c$); analog gibt es innerhalb von $B$ keine Kante (sonst Dreieck mit $a$).
  5. Seien $v \in A = N(c)$ und $u \in B = N(a)$.
     - Ist $u = c$, so ist $vu = vc \in E$ direkt nach Definition von $v \in N(c)$ (**K2**).
     - Ist $u \neq c$, so sind $v, u, c$ wegen $A \cap B = \emptyset$ paarweise verschieden; die 3-Menge $\{v, u, c\}$ enthält $cv \in E$ und nicht $cu$ (da $u, c \in B$), also genau zwei Kanten, somit $vu \in E$.
  6. Damit ist $\Lambda = K_{A, B}$ vollständig bipartit auf **allen** $n$ Ecken (mit beiden Seiten nicht leer). In $K_{A, B}$ enthält jede 3-Menge mit Kante genau zwei Kanten, also eine eindeutige Kirsche; da jede solche 3-Menge eine Kirsche in $\mathcal{T}$ trägt, enthält $\mathcal{T}$ alle Kirschen von $\Lambda$.
- **Umkehrung ($\Leftarrow$):** Sei $\Lambda = K_{a, b}$ mit $a + b = n$, $a, b \ge 1$ ($E \neq \emptyset$, $|E| = ab$), und enthalte $\mathcal{T}$ alle Kirschen. Da $K_{a, b}$ dreiecksfrei ist, trägt jede 3-Menge höchstens eine Kirsche. Die Zählung ergibt exakt
  $$2|\mathcal{T}| = 2a\binom{b}{2} + 2b\binom{a}{2} = ab(b - 1) + ab(a - 1) = ab(a + b - 2) = (n - 2)|E|.$$
  **Hält vollständig (mit Textkorrektur K2 für $u = c$).**

## 3. Korollar G3 (§2, Punkt 3): trägt mit Korrektur (Text)

- **Kanten-/Tripelschranke $e(y, k) \le \binom{|D_k(y)|}{2}$:** Für festes $(y, k)$ liefert jedes Tripel $(F, k, y) \in \mathcal{T}_y$ mit $F \parallel ij$ nach (A2) ein ungeordnetes Paar $\{i, j\} \subseteq D_k(y)$. Zwei verschiedene Tripel an $(y, k)$ können nicht dasselbe Paar $\{i, j\}$ haben, da sie sonst im selben Dreierwürfel $y + L_i + L_j + L_k$ lägen, im Widerspruch zu Lemma G1. Somit gilt
  $$e(y, k) \le \binom{|D_k(y)|}{2} = \frac{|D_k(y)|(|D_k(y)| - 1)}{2} \le \frac{|D_k(y)|^2}{2}$$
  für alle ganzen Zahlen $|D_k(y)| \ge 0$, also $|D_k(y)| \ge \sqrt{2 e(y, k)}$. **Hält.**
- **Gradsumme:** Nach dem Handschlaglemma je Graph $\Lambda_y$ und der Schranke aus Lemma G1 gilt
  $$\sum_{y, k} |D_k(y)| = 2 \sum_y |E(\Lambda_y)| \le (2(1 - w) + o(1)) R.$$
  Für große $q$ ist wegen $w \ge 2/C - \varepsilon - o(1) > 0$ (festes $\varepsilon < 2/C$) gewiss $N = (w + o(1))qR > 0$, also $\sum_{y, k} |D_k(y)| > 0$. **Hält.**
- **Hölder-Kette:** Mit $e = e(y, k)$ und $d = |D_k(y)|$ gilt $\sum_{y, k} e = N$ und $\sum_{\text{Tripel}} |D_k(y)| = \sum_{y, k} e \cdot d$. Cauchy–Schwarz auf $e = e^{3/4} \cdot e^{1/4}$ liefert
  $$N^2 = \left(\sum e\right)^2 \le \left(\sum e^{3/2}\right)\left(\sum e^{1/2}\right).$$
  Aus $d \ge \sqrt{2e}$ folgen $\sum e^{1/2} \le \frac{1}{\sqrt{2}} \sum d$ und $\sum e \cdot d \ge \sqrt{2}\sum e^{3/2}$, zusammen exakt
  $$\sum_{y, k} e \cdot d \ge \sqrt{2} \sum e^{3/2} \ge \sqrt{2} \cdot \frac{N^2}{\sum e^{1/2}} \ge \frac{2N^2}{\sum d}.$$
  Wegen $1 - w \ge 2/3 - o(1) > 0$ (aus G1) und $N = (w + o(1))qR$ folgt
  $$\frac{2N^2}{\sum d} \ge \frac{2(w + o(1))^2 q^2 R^2}{(2(1 - w) + o(1)) R} = \left(\frac{w^2}{1 - w} - o(1)\right) q^2 R.$$
  Abzug von $2N = O(qR) = o(q^2 R)$ ergibt $M_1 = \sum_{\text{Tripel}}(|D_k(y)| - 2) \ge (w^2/(1 - w) - o(1)) q^2 R$. Da $w$ von $0$ getrennt ist, gilt $q^2 R = (1/w + o(1)) qN$ und damit $M_1 \ge (p_0 - o(1)) qN$ mit $p_0 = w/(1 - w)$. **Hält.**
- **Anteil $p_0/2 - o(1)$:** Wegen $D_k(y) \subseteq [q+2] \setminus \{k\}$ gilt stets $|D_k(y)| \le q + 1$. Sei $\alpha$ der Anteil der Tripel mit $|D_k(y)| \ge p_0 q/2$. Aus $\frac{1}{N}\sum_{\text{Tripel}} |D_k(y)| = (M_1 + 2N)/N \ge (p_0 - o(1))q$ folgt
  $$(p_0 - o(1)) q \le \alpha (q + 1) + (1 - \alpha)\frac{p_0 q}{2} \le \alpha (q + 1) + \frac{p_0 q}{2},$$
  also $\alpha \ge (p_0/2 - o(1)) \cdot \frac{q}{q+1} = p_0/2 - o(1)$. **Hält (mit Präzisierung K3).**

## 4. Satz E1, Korollar E2 und Bedingung Q∥ (§3, Punkt 4): trägt mit Korrektur (Text)

### 4.1 Satz E1, Schritte 1–6 (Z. 72–88)

- **Schritt 1 (Indexmenge):** Ein Index $(G, k, \{i, j\})$ wählt eine kleine Fläche $G$ ($L < m_G \le s$, Anzahl $\#G$), eine ihrer $2$ Richtungen als $k$ (damit liegt die andere Richtung $l$ von $G$ fest) und ein ungeordnetes Paar $\{i, j\} \subseteq [q+2] \setminus \{k, l\}$ ($\binom{q}{2}$ Möglichkeiten). Die exakte Indexzahl ist daher $2\binom{q}{2} \cdot \#G = q(q-1)\cdot \#G$. Da $m_G \ge L + 1$ für jede gezählte Fläche gilt, folgt $1 \le (m_G - 1)/L$ und mit (A3)
  $$\#G \le \frac{1}{L}\sum_{L < m \le s}(m - 1) \le \frac{(1 - w + o(1)) R}{L}, \qquad \#\text{Indizes} \le \frac{(1 - w + o(1)) q^2 R}{L}.$$
  **Hält.**
- **Schritt 2 (Besetzung und Abzug über (A4)):**
  - *Eindeutigkeit und Bijektion:* Für einen Index $(G, k, \{i, j\})$ (mit $G \parallel kl$) und $y \in S \cap G$ bestimmt $(y, k, \{i, j\})$ den Dreierwürfel $y + L_i + L_j + L_k$ und nach Lemma G1 höchstens ein gewähltes Tripel $(F_y, k, y)$ mit $F_y \parallel ij$. Umgekehrt bestimmt jedes Tripel $(F, k, y)$ ($F \parallel ij$) zusammen mit einem guten $l \in D_k(y) \setminus \{i, j\}$ eindeutig den Index $(G, k, \{i, j\})$ mit $G = y + L_k + L_l$ ($L < m_G \le s$, $\{i, j\} \cap \{k, l\} = \emptyset$) und $y \in S \cap G$. Damit gilt exakt
    $$\sum n(G, k, \{i, j\}) = \#\bigl\{((F, k, y), l) : (F, k, y) \in \mathcal{T},\; F \parallel ij,\; l \in D_k(y) \setminus \{i, j\},\; l \text{ gut für } F\bigr\}.$$
  - *Gesamtzahl ohne „gut“:* Wegen (A2) gilt $i, j \in D_k(y)$ für jedes Tripel $(F, k, y)$, also $|D_k(y) \setminus \{i, j\}| = |D_k(y)| - 2$. Die Summe ohne die Gut-Bedingung ist exakt $M_1$.
  - *Abzug nicht guter $l$ über (A4):* Für $F \in V$ ($F \parallel ij$) und $l \notin \{i, j\}$ kann „$l$ gut für $F$“ genau auf zwei Weisen scheitern:
    1. *$l$ ist nicht frei für $F$:* Nach (A4) betrifft dies gleichmäßig höchstens $4/\varepsilon + A = o(q)$ Richtungen je $F \in V$. Über alle $N = (w + o(1)) qR$ Tripel gehen höchstens $N \cdot (4/\varepsilon + A) = o(q^2 R)$ Paare verloren.
    2. *$l$ ist frei für $F$, aber $F$ ist nicht die einzige H-Fläche in $F + L_l$:* Da $l$ frei ist, enthält $F + L_l$ keine H-Querflächen ($\parallel il, jl$), also muss eine zweite **parallele** H-Fläche ($\parallel ij$) in $F + L_l$ liegen. Nach (A4) gibt es höchstens $N_2/(q - 3h) = o(R)$ solche Paare $(F, l)$ mit freiem $l$. Zu einem festen $(F, l)$ kommen höchstens $q - 1$ Richtungen $k \notin \{i, j, l\}$ und je $(F, k)$ nach (A1) höchstens $q - 1$ Schichten, also höchstens $(q - 1)^2 \le q(q - 1)$ Tripel $(F, k, y)$ in Frage. Der Verlust beträgt höchstens $o(R) \cdot q(q - 1) = o(q^2 R)$.
  - Zusammen mit Korollar G3 ergibt sich $\sum n \ge M_1 - o(q^2 R) \ge (w^2/(1 - w) - o(1)) q^2 R$. **Hält vollständig (Textpräzisierung K4).**
- **Schritt 3 (Cauchy):** Für große $q$ ist $\sum n > 0$, also $\#\text{Indizes} > 0$. Cauchy–Schwarz liefert mit Schritt 1–2 und $1 - w \ge 2/3 - o(1)$:
  $$\mathcal{Z} := \sum n(n - 1) \ge \frac{(\sum n)^2}{\#\text{Indizes}} - \sum n \ge \frac{(w^2/(1 - w) - o(1))^2 q^4 R^2}{((1 - w + o(1))/L) q^2 R} - \sum n = \left(\frac{w^4}{(1 - w)^3} - o(1)\right) L q^2 R - \sum n.$$
  Für den Abzug gilt sogar exakt $\sum n \le M_1 \le N(q - 1) \le |V|q(q-1)^2 = wR(q-1)^2 < w q^2 R$ (nach (A1) und $|D_k(y)| \le q + 1$). Wegen $L \to \infty$ ist $w q^2 R = o(L q^2 R)$, also $\mathcal{Z} \ge (w^4/(1 - w)^3 - o(1)) L q^2 R$. **Hält.**
- **Schritt 4 (Geometrie: $y'_l \neq y_l$ und $\kappa' \neq \kappa$):** Seien $y \neq y'$ in $S \cap G$ (mit $G \parallel kl$) beide in $n(G, k, \{i, j\})$ gezählt, mit den zugehörigen Tripeln $(F, k, y)$ und $(F', k, y')$ ($F, F' \parallel ij$, $l$ gut für $F$ und $F'$).
  - *Übereinstimmung außerhalb $\{k, l\}$:* Aus $y \in F + L_k$ und $F \parallel ij$ folgt $(z_F)_c = y_c$ für alle $c \notin \{i, j, k\}$, analog $(z_{F'})_c = y'_c$. Da $y, y' \in G \parallel kl$, stimmen $y$ und $y'$ in allen Koordinaten $c \notin \{k, l\}$ überein. Somit gilt $(z_{F'})_c = (z_F)_c$ für alle $c \notin \{i, j, k, l\}$, und in Koordinate $l$ gilt $(z_F)_l = y_l$, $(z_{F'})_l = y'_l$. Mit $\kappa := (z_F)_k$ und $\kappa' := (z_{F'})_k$ unterscheiden sich $z_{F'}$ und $z_F$ höchstens in den Koordinaten $k$ und $l$.
  - *$y'_l \neq y_l$:* Wäre $y'_l = y_l$, so stimmten $y$ und $y'$ (die bereits außerhalb $\{k, l\}$ gleich sind) in allen Koordinaten außer $k$ überein, lägen also auf derselben $k$-Geraden — Widerspruch zu $y \neq y'$ und Geradeneinfachheit ($|S \cap \ell| \le 1$). Insbesondere folgt $F' \neq F$.
  - *$\kappa' \neq \kappa$:* Wäre $\kappa' = \kappa$, so unterschieden sich $z_{F'}$ und $z_F$ **nur** in Koordinate $l$ (wegen $y'_l \neq y_l$). Dann wäre $F' \subset F + L_l$ mit $F' \neq F$ und $F' \in V \subseteq H$ eine zweite H-Fläche im Würfel $F + L_l$ — Widerspruch dazu, dass $l$ gut für $F$ ist.
  - Also gilt $(F, F', k, l) \in \mathcal{D}_2$ (und wegen der Symmetrie für $(y', y)$ ebenso $(F', F, k, l) \in \mathcal{D}_2$). **Hält.**
- **Schritt 5 (Faser $\le q - 1$):** Betrachte die Abbildung $\Phi : ((G, k, \{i, j\}), y, y') \mapsto (F_y, F_{y'}, k, l) \in \mathcal{D}_2$ auf den $\mathcal{Z}$ geordneten Paaren aus Schritt 3–4. Fixiere ein Bild $(F, F', k, l) \in \mathcal{D}_2$.
  1. Durch $F$ liegt $\{i, j\} = \mathrm{dir}(F)$ eindeutig fest; $k$ und $l$ sind als dritte und vierte Komponente gegeben.
  2. Da $(F, k, y)$ ein gewähltes Tripel ist, gibt es nach (A1) für das feste Paar $(F, k)$ in jeder der $q - 1$ Außenschichten von $F + L_k$ höchstens ein Tripel, also **höchstens $q - 1$** mögliche Punkte $y$.
  3. Durch $y$, $k$ und $l$ liegt die Fläche $G = y + L_k + L_l$ eindeutig fest.
  4. Innerhalb von $G$ (freie Richtungen $k, l$) muss $y' \in S \cap G$ nach Schritt 4 den $l$-Wert $y'_l = (z_{F'})_l$ haben. Diese Gleichung definiert eine einzelne $k$-Gerade in $G$. Wegen Geradeneinfachheit liegt auf ihr **höchstens ein** Punkt $y' \in S$.
  Damit hat jede Faser von $\Phi$ höchstens $q - 1$ Elemente, also
  $$|\mathcal{D}_2| \ge \frac{\mathcal{Z}}{q - 1} \ge \frac{(w^4/(1 - w)^3 - o(1)) L q^2 R}{q - 1} \ge \left(\frac{w^4}{(1 - w)^3} - o(1)\right) L q R.$$
  **Hält.**
- **Schritt 6 (Mittel):** Zu jedem $F \in V$ gibt es exakt $q(q - 1)$ geordnete Paare $(k, l)$ verschiedener Außenrichtungen, insgesamt also $|V|q(q - 1) = w R (q - 1)$ Tripel $(F, k, l)$. Für jedes solche $(F, k, l)$ zählt $b_2(F; k, l)$ exakt die $F' \in V$ mit $(F, F', k, l) \in \mathcal{D}_2$, also gilt exakt $\sum_{F, (k, l)} b_2(F; k, l) = |\mathcal{D}_2|$. Division durch $w R (q - 1)$ ergibt mit $q/(q - 1) > 1$ und der Trennung von $w$ von $0$:
  $$\mathbb{E} b_2 = \frac{|\mathcal{D}_2|}{w R (q - 1)} \ge \left(\frac{w^3}{(1 - w)^3} - o(1)\right) L = (p_0^3 - o(1)) L.$$
  (Da $b_2(F; k, l) = b_2(F; l, k)$, stimmt dieses Mittel exakt mit dem gleichverteilten Mittel über ungeordnete Viererwürfel $F + L_k + L_l$ aus §0 überein.) **Hält (mit K4).**

### 4.2 Korollar E2 (Z. 92–96)

- **Summe $\sum_P u(P) = |V|q(q - 1)$:** Summiert wird über alle Koordinaten-2-Flächen $P$ aller Orientierungen $ij$ (**K5**). Jedes $F \in V$ hat genau $q(q - 1)$ parallele Nachbarschichten $P$ im Hamming-Abstand 1 (eine der $q$ Außenrichtungen und einer der $q - 1$ anderen Werte). Doppelzählung liefert $\sum_P u(P) = |V|q(q - 1)$. **Hält.**
- **Zweites Moment $\sum_P u(P)(u(P) - 1) \ge |\mathcal{D}_2|$:** Die Summe $\sum_P u(P)(u(P) - 1)$ zählt alle Tripel $(P, F, F')$ mit $F \neq F' \in V$ parallel zu $P$ und $d_H(z_F, z_P) = d_H(z_{F'}, z_P) = 1$. Für jedes $(F, F', k, l) \in \mathcal{D}_2$ (Abstand $2$ in Koordinaten $k, l$) definiere $P$ durch Ändern der $k$-Koordinate von $z_F$ auf $(z_{F'})_k$ (d. h. $z_P = z_F + \gamma e_k$). Dann gilt $d_H(z_P, z_F) = 1$ (Unterschied nur in $k$) und $d_H(z_P, z_{F'}) = 1$ (Unterschied nur in $l$). Umgekehrt bestimmt ein solches $(P, F, F')$ mit $d_H(z_F, z_{F'}) = 2$ die Richtung $k$ (einzige Koordinate mit $z_P \neq z_F$) und $l$ (einzige Koordinate mit $z_P \neq z_{F'}$) eindeutig. Dies ist eine exakte Bijektion auf den Abstands-2-Teil von $\sum_P u(P)(u(P) - 1)$ (äquivalenterweise wird jedes geordnete Paar $(F, F')$ im Abstand 2 genau zweimal in $\sum_P u(u - 1)$ und genau zweimal in $\mathcal{D}_2$ gezählt, über $(k, l)$ und $(l, k)$). Paare im Abstand 1 tragen nichtnegativ bei, also $\sum_P u(P)(u(P) - 1) \ge |\mathcal{D}_2|$. **Hält (mit K5).**
- **Mittel über $(F, k, \text{Schicht})$:** Die Paare $(F, P)$ mit $F \in V$, $P \parallel F$, $d_H(z_F, z_P) = 1$ entsprechen bijektiv den $|V|q(q - 1)$ Tripeln $(F, k, \text{Schicht})$. Je Paar $(F, P)$ ist $u(P) - 1$ die Zahl weiterer V-Nachbarn von $P$. Ihr Mittel ist
  $$\frac{1}{|V|q(q - 1)} \sum_{(F, P)} (u(P) - 1) = \frac{\sum_P u(P)(u(P) - 1)}{w R (q - 1)} \ge \frac{|\mathcal{D}_2|}{w R (q - 1)} \ge (p_0^3 - o(1)) L.$$
  **Hält.**
- **Bemerkung Z. 96 (K5):** „Ihre Punkte sind Außenpunkte aller benachbarten V-Flächen zugleich, in verschiedenen Außenrichtungen“ trifft auf Paare im Abstand 2 (also aus $\mathcal{D}_2$) zu, nicht zwingend auf zwei parallele V-Nachbarn im Abstand 1 (diese liegen in derselben Außenrichtung $k$ von $P$, was global nicht verboten, sondern nur nach (A4) selten ist). Die Sätze E1, E2, Q∥ hängen von dieser Bemerkung nicht ab.

### 4.3 Bedingung Q∥ (Z. 98)

Sei eine Fensterfolge $d \le C q^{q-2}$ mit den Voraussetzungen von §1 ($M = 1$, $h = o(q)$, $T = o(q)$, $N_1 = o(qR)$) gegeben. Für $C < 6$ existiert bereits nach G1 (bzw. Nr. 237) keine solche Folge; sei daher $C \ge 6$, also $w_0 = 2/C \in (0, 1/3]$ (**K6**).

- **Fassung $\mathbb{E} b_2 = o(L)$:** Fixiere ein $\varepsilon \in (0, w_0)$. Für jede zulässige Auswahl gilt nach §1 $w \ge w_0 - \varepsilon - o(1) > 0$, und Satz E1 liefert $\mathbb{E} b_2 \ge (p_0(w)^3 - o(1)) L$. Gilt für eine zulässige Auswahl $\mathbb{E} b_2 = o(L)$, so folgt $p_0(w)^3 \to 0$, also $w \to 0$, im Widerspruch zu $w \ge w_0 - \varepsilon - o(1)$.
- **Fassung mit festem Abstand $\delta > 0$:** Da $w \mapsto p_0(w)^3 = (w/(1 - w))^3$ auf $[0, 1)$ stetig und streng wachsend ist, wähle festes $\varepsilon \in (0, w_0)$ so klein, dass $p_0(w_0 - \varepsilon)^3 > p_0(w_0)^3 - \delta/2$. Dann gilt für jede zulässige Auswahl zu diesem $\varepsilon$ nach Satz E1 $\mathbb{E} b_2 \ge (p_0(w_0 - \varepsilon)^3 - o(1)) L > (p_0(w_0)^3 - \delta) L$ für alle großen $q$. Gilt für mindestens eine zulässige Auswahl $\mathbb{E} b_2 \le (p_0(w_0)^3 - \delta) L$, folgt ein Widerspruch.

**Hält vollständig (mit Präzisierung K6, analog zu Opus K10/K13).**

## 5. Lemma E3 (§4.3, Punkt 5): trägt mit Korrektur (Text)

**Voraussetzungen:** $q \ge 1$, $m \ge 1$ (**K7**), $\mathcal{V} \subseteq [q]^m$ nicht leer mit Mindestabstand $\ge 2$; für jedes $z' \in N(\mathcal{V}) := \{z \in [q]^m : d_H(z, \mathcal{V}) = 1\}$ enthält jede der $m$ Koordinatengeraden durch $z'$ einen Punkt von $\mathcal{V}$.

- **Abgeschlossenheit von $X := \mathcal{V} \cup N(\mathcal{V})$ im Hamming-Graphen $H(m, q)$:** Sei $x \in X$ und $z'' \in [q]^m$ mit $d_H(x, z'') = 1$.
  - Fall 1: $x \in \mathcal{V}$. Dann liegt $z''$ direkt in $N(\mathcal{V}) \subseteq X$ (**K7**).
  - Fall 2: $x = z' \in N(\mathcal{V})$. Da $d_H(z', z'') = 1$, liegen $z'$ und $z''$ auf einer gemeinsamen Koordinatengeraden $\ell$. Nach Voraussetzung enthält $\ell$ einen Punkt $v \in \mathcal{V}$. Da sowohl $z''$ als auch $v$ auf $\ell$ liegen, gilt entweder $z'' = v \in \mathcal{V} \subseteq X$ oder $d_H(z'', v) = 1$, also $z'' \in N(\mathcal{V}) \subseteq X$.
- **Zusammenhang:** Da $H(m, q)$ zusammenhängend und $X \supseteq \mathcal{V} \neq \emptyset$ unter Nachbarschaft abgeschlossen ist, folgt $X = [q]^m$.
- **Jede Gerade genau einmal getroffen:**
  - *Höchstens einmal:* Zwei verschiedene Punkte auf derselben Geraden haben Hamming-Abstand 1, im Widerspruch zum Mindestabstand $\ge 2$.
  - *Mindestens einmal:* Enthielte eine Gerade $\ell$ keinen Punkt von $\mathcal{V}$, so läge wegen $X = [q]^m$ jeder Punkt $z' \in \ell$ (existent wegen $q \ge 1$) in $N(\mathcal{V})$; dann müsste $\ell$ nach Voraussetzung doch einen Punkt von $\mathcal{V}$ enthalten — Widerspruch.
- **Kardinalität:** Zerlegt man $[q]^m$ in die $q^{m-1}$ parallelen Geraden einer festen Richtung (möglich wegen $m \ge 1$), trägt jede genau einen Punkt von $\mathcal{V}$, also $|\mathcal{V}| = q^{m-1}$. **Hält vollständig (unbedingtes endliches Lemma, mit K7).**
- **Einordnung der Anwendung auf $\{i, j\} \mid \text{Rest}$ (Z. 130):** Unter den Idealannahmen von §4 ($U = 0$, keine verworfenen Schichten, $\mathcal{V}_{ij} \neq \emptyset$, Mindestabstand $\ge 2$ aus (A1) auf allen $q$ Außenrichtungen) ist jede Nachbarschicht $P \in N(\mathcal{V}_{ij})$ eine Nabenschicht mit V-Nachbarn in allen $q$ Richtungen; Lemma E3 mit $m = q$ liefert $|\mathcal{V}_{ij}| = q^{q-1}$. Nach Lemma S gilt für eine einzelne Orientierung $d = \sum_{F \parallel ij}(m_F - 1) \ge |\mathcal{V}_{ij}|(q - h - 1) = (q - h - 1) q^{q-1}$. Diese Rechnung ist unter den Idealannahmen exakt, bleibt aber Teil der Skizze §4; die Isoperimetrie-Bemerkung (Z. 132) wurde nicht geprüft.

## 6. Nummerierte Korrekturen (K1–K7)

- **K1 (§2, Lemma G1, Z. 52):** Beim Nutzungsanteil fehlt der Fehlerterm: $2N / (q\sum_y |E(\Lambda_y)|) \ge 2w/(1-w) - o(1)$ (bzw. $4/(C-2) - O(\varepsilon) - o(1)$). Klarstellen, dass die Konstante $6$ hier unter den Voraussetzungen von §1 (einschließlich Fenster und $N_1 = o(qR)$) hergeleitet wird, während Nr. 237 schwächere Voraussetzungen braucht. Explizit vermerken, dass G1 sofort $1 - w \ge 2/3 - o(1) > 0$ liefert (zusammen mit $w \ge 2/C - \varepsilon - o(1) > 0$ aus Astra §2 die Trennung von $0$ und $1$ für G3 und E1).
- **K2 (§2, Lemma G2, Z. 56):** Im Beweis der Vollständigkeit zwischen $N(c)$ und $N(a)$ den Fall $u = c$ abtrennen: Für $u = c$ ist $\{v, u, c\}$ keine 3-Menge, sondern $vu = vc \in E$ gilt unmittelbar wegen $v \in N(c)$; für $u \neq c$ sind $v, u, c$ paarweise verschieden und der 3-Mengen-Schluss trägt wörtlich.
- **K3 (§2, Korollar G3, Z. 60–66):** Bei der Hölder-Kette explizit festhalten: $\sum |D_k(y)| > 0$ (aus $N > 0$), $1 - w \ge 2/3 - o(1)$ (aus G1) und $w$ von $0$ getrennt (für $o(1)q^2 R = o(1)qN$). In der Registerkurzfassung von Nr. 248 die Fehlerterme $w \le 1/3 + o(1)$ und Anteil $p_0/2 - o(1)$ angeben.
- **K4 (§3, Satz E1, Z. 84–88):** (i) In Schritt 2 bei den Paaren $(F, l)$ mit zweiter paralleler H-Fläche „mit freiem $l$“ aus (A4) ergänzen (nicht freie $l$ sind bereits im ersten Term abgezogen); je solchem Paar gibt es höchstens $(q-1)^2 \le q(q-1)$ Tripel. (ii) In Schritt 3 folgt $\sum n \le w R (q-1)^2 < w q^2 R$ direkt aus (A1) und $|D_k(y)| \le q + 1$. (iii) In Schritt 4/6 ist $z_{F'} - z_F = \delta e_l + \gamma e_k$ ($\delta, \gamma \neq 0$) als bloße Koordinatenungleichheit auf $[q]^q$ ohne Gruppenstruktur zu lesen; in Schritt 6 gilt exakt $\sum_{F, (k, l)} b_2 = |\mathcal{D}_2|$ (über geordnete Paare $(k, l)$), mit Trennung von $w$ von $0$ beim Teilen durch $wR(q-1)$.
- **K5 (§3, Korollar E2 und Z. 92–96):** (i) $\sum_P$ in E2 läuft über alle Koordinaten-2-Flächen $P$ aller Orientierungen. (ii) Im Beweis von E2 die exakte 2-zu-2-Zuordnung bzw. die Bijektion $(F, F', k, l) \mapsto (z_F + \gamma e_k, F, F')$ auf den Abstands-2-Teil von $\sum_P u(u-1)$ ausschreiben (in Nachtrag 72 ist „Gleichwertig“ entsprechend als Folgerung bzw. Äquivalenz der Ausschlussbedingung zu präzisieren). (iii) Die Bemerkung Z. 96 („in verschiedenen Außenrichtungen“) gilt für Paare im Abstand 2 (aus $\mathcal{D}_2$), nicht zwingend für zwei parallele V-Nachbarn von $P$ im Abstand 1.
- **K6 (§3, Bedingung Q∥, Z. 98 / Registerfassung Nr. 249):** Die Registerfassung von Nr. 249 muss — wie Nr. 242 / Opus K10, K13 — explizit alle Voraussetzungen aus §1 nennen: geradeneinfach, Fenster $d \le C q^{q-2}$, $h = o(q)$, $T = o(q)$ **und $N_1 = o(qR)$** (automatisch für $h = O(\sqrt{q})$, nach B1 für $T \cdot h^2 = o(q^2)$). „Schließt das Fenster aus“ bezieht sich auf Fensterfolgen unter diesen Voraussetzungen. Für die Fassung mit festem Abstand ist $p_0(w_0)$ ab $C > 2$ wohldefiniert und ab $C \ge 6$ nicht bereits leer ($C < 6$ ausgeschlossen durch G1 / Nr. 237).
- **K7 (§4.3, Lemma E3, Z. 126–130):** (i) In Lemma E3 ausdrücklich $m \ge 1$ (und $q \ge 1$) voraussetzen. (ii) Im Beweis der Abgeschlossenheit von $X = \mathcal{V} \cup N(\mathcal{V})$ den trivialen Fall $x \in \mathcal{V}$ nennen. (iii) Für Nr. 250 klar trennen: Lemma E3 selbst gilt unbedingt; die Folgerung für $\{i, j\} \mid \text{Rest}$ ($d \ge (q - h - 1) q^{q-1}$) gilt unter den Idealannahmen von §4 (Skizze); die Isoperimetrie-Grenze in §4.3 ist ungeprüfte Skizze.

## 7. Empfehlung zur Belegart je Nummer

Modellwechsel Claude (Fable) $\to$ Gemini 4 Neon erfüllt.

| Nr. | Empfehlung | Begründung und Registerfassung |
|---|---|---|
| **248** | **C → B** (mit K1–K3) | Handbeweis vollständig nachgerechnet, kein Beweisfehler. **G2** unbedingt (endliches Graphlemma für $E \neq \emptyset$); **G1, G3, Rollen** bedingt unter den Voraussetzungen von Nr. 242 ($M = 1$, Fenster, $h = o(q)$, $T = o(q)$, $N_1 = o(qR)$), mit Fehlertermen $w \le 1/3 + o(1)$ und Anteil $p_0/2 - o(1)$ für $\lvert D_k(y)\rvert \ge p_0 q/2$. |
| **249** | **C → B (bedingt)** (mit K4–K6) | Handbeweis vollständig nachgerechnet, kein Beweisfehler. **E1, E2** und die **Implikation Q∥** tragen bedingt unter den Voraussetzungen von Nr. 242 (einschließlich $N_1 = o(qR)$; automatisch für $h = O(\sqrt{q})$, nach B1 für $T \cdot h^2 = o(q^2)$), Q∥ mit Quantoren wie K13 ($C \ge 6$). Die Bedingung Q∥ selbst bleibt offen. |
| **250** | **C → B** (nur Lemma E3, mit K7) | Lemma E3 vollständig nachgerechnet, trägt unbedingt für alle $q \ge 1, m \ge 1$. Die Anwendung auf $\{i, j\} \mid \text{Rest}$ trägt unter den Idealannahmen von §4 und bleibt als Skizze eingeordnet; die Isoperimetrie-Bemerkung in §4.3 bleibt ungeprüfte Skizze. |
