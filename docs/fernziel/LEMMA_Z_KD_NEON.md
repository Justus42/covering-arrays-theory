Außerhalb der Stufen, ungeprüft, kein Status.

# Lemma Z, Bedingung (KD): Spektraler Beweis für beschränkten Überdeckungsverlust und scharfe 2-Punkt-Barriere

25.12.2026 · Neon · Lesestand `main @ 8e63c6a` · Theoriebeitrag (nur neue Datei, keine bestehenden Dateien geändert). Bezug: [`docs/THEOREMS.md`](../THEOREMS.md) Nr. 371 (Reduktion R″) und Nr. 372 (F4b: `(FC₀) ⇔ (KD)`), [`R3_TQ_ABNAHME_2_CLAUDE.md`](R3_TQ_ABNAHME_2_CLAUDE.md) Nachträge 240 & 243 (Satz M, Muldenprofil, Tiefmuldenprofil).

---

## 1. Ergebnis und Urteil

**Die Spektralmethode im Hamming-Schema `H(q+2, q)` entscheidet `(KD)`/`(FC₀)` ohne Zählbilanzen unter einer klaren strukturellen Zusatzannahme, widerlegt sämtliche Tabellenzeilen des Mulden- und Tiefmuldenprofils, verschärft die unbedingte Schranke für alle Fensterarrays — und markiert zugleich mit Faktor 1,000 die genaue Grenze, an der jede 2-Punkt-Spektralmethode scheitert.**

1. **Ein einziger positiv semidefiniter Operator (`Satz S1` und `Satz S2`).** Die Adjazenzmatrix `A` des Hamming-Graphen `H(q+2, q)` hat keinen Eigenwert im offenen Intervall `(-2, q - 2)`. Daher ist
   $$M_0 := (A + 2I)(A - (q-2)I) - \frac{q(q+1)}{B}\mathbf{J} = (q^2 - q + 2)I + 2A + 2A_2 - \frac{q(q+1)}{B}\mathbf{J} \succeq 0$$
   auf `\mathbb{R}^{[q]^{q+2}}` (ohne Gruppenstruktur auf `[q]`). Die `2×2`-Gram-Matrix von `(1_K, 1_S)` bezüglich `M_0` liefert sofort:
   - **Satz S1 (Delsarte-Schranke & Starrheit):** Für jeden Code `K ⊆ [q]^{q+2}` mit Mindestabstand `≥ 3` gilt `U = B - |K| ≥ \frac{2(q-1)}{q(q+1)} B` (tötet den gesamten Bereich `ε < 2/q` unabhängig von `S`). Gleichheit bei `q = 3, |K| = 18` erzwingt `1_K ∈ V_0 ⊕ V_3 ⊕ V_4`, also `u(c) ≡ 1` in drei Zeilen ohne CP-SAT.
   - **Satz S2 (Gekoppelte Spektralschranke):** Mit dem **gesamten Überdeckungsverlust**
     $$L(S) := H_0 + \sum_{x \notin S} \binom{\mathrm{cov}(x) - 1}{2} = \frac{1}{2}\sum_x g(x)(g(x) - 1), \qquad g := (I + A)1_S - \mathbf{1},$$
     gilt für jedes geradeneinfache blockierende `S` mit `|S| = B + cQ` (`c ≤ C`) und jeden Code `K ⊆ S` mit `|K| = (1 - ε)B`:
     $$\frac{2 L(S)}{B} + c \ge \frac{4(1 - \varepsilon)}{\varepsilon} - O\!\left(\frac{c}{\varepsilon q}\right).$$
2. **Beweis von `(KD)`/`(FC₀)` unter Zusatzannahme `L(S) ≤ λB` (Korollar S2a).** Gilt `L(S) ≤ λB` (insbesondere für alle straff verlustfreien Arrays mit `cov ∈ {1, 2}`, also `λ = 0`), so folgt
   $$\varepsilon \ge \frac{4}{4 + C + 2\lambda} - O\!\left(\frac{C}{q}\right).$$
   Damit sind `(FC₀)` und `(KD)` für diese Klasse vollständig bewiesen.
3. **Widerlegung des Tiefmuldenprofils (Korollar S2b).** Alle sechs Tabellenzeilen des Tiefmuldenprofils (Nachtrag 243: `q = 64…4096`, `C = 5, 8, 16`, `ε = 1/10…1/1000`) haben `cov ≤ 2` und `H_0 = O(B)` (`L(S)/B ∈ [0; 4,01]`). Satz S2 widerlegt jede dieser sechs Zeilen für alle zulässigen `P_{KR} ≤ Jd` — bei `q = 4096, C = 5, ε = 1/1000` um Faktor `1301`.
4. **Unbedingte Verschärfung für alle Fensterarrays (Korollar S2c).** Ohne jede Annahme an `L(S)` erzwingt `2 P_2(S) ≤ q J d`:
   $$U \ge \left(2 + \frac{4}{c - 2} - O\!\left(\frac{c}{q}\right)\right)\frac{B}{q} \qquad (c > 2),$$
   eine Verschärfung gegenüber Lemma 5a (`1/q`), F2 (`(1 + \frac{1}{c-1})/q`) und Delsarte (`2/q`). Gilt `m_F ≤ (q+1)/2` für alle Flächen (z. B. `cov ≤ 2` bei beliebigem `H_0`), folgt bei `c = 4` sogar `(FC₀)` unbedingt (`ε ≥ \frac{2}{5} - O(1/q)`), und `U ≥ (2 + \frac{8}{c-4} - o(1))\frac{B}{q}` für `c > 4`.
5. **Scharfe 2-Punkt-Spektralbarriere (Satz S3).** Sobald `L(S) = (1 + η)\frac{2(1-ε)}{ε} B` erlaubt wird (für festes `ε ∈ (0, 1/6)` und beliebiges `η > 0`), existiert für alle hinreichend großen `q` ein analytisch angegebener, exakter Zeuge `(M_w)_{w=0}^{q+2}` für das **gesamte** `2×2`-Hamming-Schema-SDP über **alle `q + 2` Krawtchouk-Grade `K_0, …, K_{q+2}`** (`M_w ⪰ 0`, `a_i^{KK}, a_i^{KR}, a_i^{RR} ≥ 0` für alle `0 ≤ i ≤ q+2`, `P_{KR} = 0`, und Verletzung von `(KD)`/`(KD*)` und F4c). Die Konstante `\frac{2(1-ε)}{ε}` aus Satz S2 ist damit im 2-Punkt-Assoziationsschema **asymptotisch exakt (Faktor 1,000)**.
6. **Einordnung von Stabilität und Polynommethode (§5).** Naive Stabilität zu linearen MDS-Codes ist falsch (doppelt-exponentiell viele nichtlineare perfekte Codes über `\mathbb{F}_{q+1}`), während Einbettbarkeit in eine (auch nichtlineare) MDS-Spur über `Q' < 3q/2` bis auf `εB` Wörter bereits über F1(b) ausreicht. Direkte Polynommethoden über `\mathbb{F}_q` scheitern an Grad/Volumen und Verlust der Positivität mod `p`; die eigentliche verbleibende Engstelle für `(KD)` ist die Kontrolle von `L(S) = Ω(B/ε)` jenseits von 2-Punkt-Distanzen.

| Aussage | Status / Belegart | Schranke / Geltungsbereich |
|---|---|---|
| **Satz S1** (Delsarte & Starrheit) | Handbeweis (5 Zeilen, `M_0 ⪰ 0`), exakt an `[2]^4, [3]^5` geprüft | jeder Code `K ⊆ [q]^{q+2}` mit `d_{min} ≥ 3`: `U ≥ \frac{2(q-1)}{q(q+1)} B` |
| **Satz S2** (`g_{KS}^2 ≤ g_{KK} g_{SS}`) | Handbeweis (5 Zeilen, `2×2`-Gram-Matrix von `M_0`), exakt geprüft | jedes geradeneinfache `S` (`|S| = B + d`), `K ⊆ S` Code |
| **Korollar S2a** (`(KD)` bei `L(S) ≤ λB`) | Folgerung aus Satz S2 | `ε ≥ \frac{4}{4 + C + 2λ} - O(C/q)`; `λ = 0` für `cov ∈ {1, 2}` |
| **Korollar S2b** (Tiefmuldenprofil tot) | Auswertung von Satz S2 an allen 6 Tabellenzeilen (Nachtrag 243) | alle 6 Zeilen widerlegt (`A_{KS}^2 > A_K A_S` für alle `P_{KR} ≤ Jd`) |
| **Korollar S2c** (unbedingt im Fenster) | Folgerung aus Satz S2 mit `2 P_2(S) ≤ q J d` bzw. `m_F ≤ (q+1)/2` | `U ≥ (2 + \frac{4}{c-2} - o(1))\frac{B}{q}`; für `m_F ≤ \frac{q+1}{2}, c = 4`: `ε ≥ \frac{2}{5} - o(1)` |
| **Satz S3** (`2×2`-SDP-Barriere) | Analytischer Beweis für alle `q ≥ q_0(C, ε, η)`; exakt ganzzahlig geprüft (`q = 512, 1024, 2048`) | volles Krawtchouk-SDP erfüllbar ab `L(S) ≥ (1+η)\frac{2(1-ε)}{ε} B` |
| **`(KD)` allgemein (ohne Schranke an `L(S)`)** | **offen** (reduziert auf `L(S) ≥ \frac{2(1-ε)}{ε} B` jenseits 2-Punkt-SDP) | — |

---

## 2. Notation und der Operator `M_0`

Notation wie in Nr. 371–372 und Nachtrag 240/243: `n = q + 2`, `B = q^q`, `Q = q^{q-2}`, `J = \binom{n}{2} = \frac{(q+2)(q+1)}{2}`. `S ⊆ [q]^n` ist geradeneinfach (keine Paare im Hamming-Abstand 1) und blockierend (trifft jede 2-Fläche), `|S| = B + d` mit `d = c Q = c B / q^2`, `c ≤ C`. `K ⊆ S` ist ein Code mit Mindestabstand `≥ 3`, `R = S \setminus K`, `|K| = B - U = (1 - ε)B`, `|R| = U + d`. `P_2(S)` zählt ungeordnete Paare aus `S` im Abstand 2, `P_{KR}` Paare aus `K × R` im Abstand 2; `H_0 = |\{x \notin S : \mathrm{cov}(x) = 0\}|`.

Für `x \notin S` ist `\sum_{x \notin S}(\mathrm{cov}(x) - 1) = (q - 1)B + (q^2 + q - 1)d` (N14) und `\sum_{x \notin S}\binom{\mathrm{cov}(x)}{2} = 2 P_2(S)` (jedes Paar im Abstand 2 hat genau zwei gemeinsame Nachbarn). Subtraktion liefert die exakte Verlustidentität:
$$L(S) := H_0 + \sum_{x \notin S} \binom{\mathrm{cov}(x) - 1}{2} = 2 P_2(S) - (q - 1)B - (q^2 + q - 1)d \ge 0.$$
Mit `g := (I + A)1_S - \mathbf{1}` gilt `g(x) = 0` für `x ∈ S` und `g(x) = \mathrm{cov}(x) - 1` für `x \notin S`, also `\sum_x g(x)(g(x) - 1) = 2 L(S)`. Somit misst `2 L(S)` genau den Abstand von `g` zu einer `{0, 1}`-Funktion (`L(S) = 0 ⇔ \mathrm{cov}(x) ∈ \{1, 2\}` für alle `x \notin S`).

### Lemma (Positivität von `M_0`)

Sei `A` die Adjazenzmatrix des Hamming-Graphen `H(n, q)` (`n = q + 2`), `A_2` die Distanz-2-Adjazenzmatrix und `\mathbf{J}` die Einsmatrix auf `\mathbb{R}^{[q]^n}`. Die Eigenräume von `H(n, q)` sind `V_0, V_1, …, V_n` (`V_0 = \mathrm{span}\{\mathbf{1}\}`), auf `V_w` hat `A` den Krawtchouk-Eigenwert `K_1(w) = (q + 2)(q - 1) - q w`. Dann gilt:

1. Der Operator
   $$M_0 := (A + 2I)(A - (q - 2)I) - \frac{q(q + 1)}{B}\mathbf{J}$$
   ist symmetrisch und **positiv semidefinit** (`M_0 ⪰ 0`), mit Kern `\ker M_0 = V_0 \oplus V_q \oplus V_{q+1}` und Eigenwert `q^2(q - w)(q + 1 - w)` auf `V_w` für `1 ≤ w ≤ q - 1` sowie `2 q^2` auf `V_{q+2}`.
2. Es gilt die exakte Darstellung
   $$M_0 = (q^2 - q + 2)I + 2A + 2A_2 - \frac{q(q + 1)}{B}\mathbf{J}.$$

*Beweis.* (1) Es ist `K_1(q) = q - 2` und `K_1(q + 1) = -2`. Für alle übrigen `w ∈ \{0, …, q + 2\}` gilt `(K_1(w) + 2)(K_1(w) - (q - 2)) = q(q + 1 - w) \cdot q(q - w) = q^2(q - w)(q + 1 - w) > 0` (bei `w = q + 2`: `q^2(-2)(-1) = 2 q^2`). Auf `V_0` ist dieser Eigenwert `q^3(q + 1)`, und `\frac{q(q+1)}{B}\mathbf{J}` hat auf `V_0` den Eigenwert `\frac{q(q+1)}{B} \cdot q^2 B = q^3(q + 1)` und auf `V_0^\perp` den Eigenwert `0`.

(2) Im Hamming-Graphen gilt `A^2 = n(q - 1)I + (q - 2)A + 2 A_2`. Einsetzen in `(A + 2I)(A - (q - 2)I) = A^2 - (q - 4)A - 2(q - 2)I` gibt `((q + 2)(q - 1) - 2(q - 2))I + ((q - 2) - (q - 4))A + 2A_2 = (q^2 - q + 2)I + 2A + 2A_2`. ∎

*(Bemerkung zur Eindeutigkeit: Im Grad 2 ist `P(w) = (q - w)(q + 1 - w)` bis auf Skalierung das einzige nichtnegative Polynom, das gleichzeitig beide dominanten Eigenräume `V_q` und `V_{q+1}` auslöscht.)*

---

## 3. Hauptsätze S1 und S2

### Satz S1 (Delsarte-Schranke und spektrale Starrheit)

Für jeden Code `K ⊆ [q]^{q+2}` mit Mindestabstand `≥ 3` und `|K| = B - U` gilt (mit `E_w(K) := q^{q+2}\|\Pi_w 1_K\|_2^2`):
$$\sum_{w=1}^{q-1} (q - w)(q + 1 - w) E_w(K) + 2 E_{q+2}(K) = |K|\big(q(q + 1)U - 2(q - 1)B\big) \ge 0.$$
Insbesondere gilt für jeden solchen Code (ohne ein umgebendes Array `S`):
$$|K| \le \frac{q^2 - q + 2}{q(q + 1)} B, \qquad U \ge \frac{2(q - 1)}{q(q + 1)} B.$$

*Beweis.* Aus `M_0 ⪰ 0` folgt `0 \le \langle 1_K, M_0 1_K \rangle`. Wegen `\langle 1_K, A 1_K \rangle = \langle 1_K, A_2 1_K \rangle = 0` ergibt Teil (2) des Lemmas:
$$\langle 1_K, M_0 1_K \rangle = (q^2 - q + 2)|K| - \frac{q(q + 1)}{B}|K|^2 = \frac{|K|}{B}\big(q(q + 1)U - 2(q - 1)B\big).$$
Multiplikation mit `B` und spektrale Zerlegung `\langle 1_K, M_0 1_K \rangle = q^{-2} B^{-1}\big(\sum_{w=1}^{q-1} q^2(q-w)(q+1-w) E_w(K) + 2 q^2 E_{q+2}(K)\big)` liefert die Identität. ∎

**Sofortfolgen aus Satz S1:**
- **Ausschluss von `ε < 2/q`:** Jeder Wert `ε < \frac{2(q-1)}{q(q+1)}` (also der Bereich `ε ≈ 1,3/q … 2/q` in Nachtrag 240 und 243) ist für jeden Code in `[q]^{q+2}` unmöglich.
- **Dreizeilen-Beweis für `q = 3, |K| = 18` (Nachtrag 240, CP-SAT):** Bei `q = 3` ist `\frac{q^2-q+2}{q(q+1)} B = \frac{8}{12}\cdot 27 = 18`. Gleichheit erzwingt `E_1(K) = E_2(K) = E_5(K) = 0`. Da ein Dreierschnitt in `[3]^5` genau zwei Koordinaten fixiert, hängt die Würfelzahl `|K \cap c| = 3 - u(c)` nur von `V_0, V_1, V_2` ab; aus `E_1 = E_2 = 0` folgt sofort `u(c) \equiv 1` für alle Dreierschnitte `c`.
- **Allgemeine `L^2`-Würfelstabilität nahe der Delsarte-Grenze:** Mit `\Delta := U - \frac{2(q-1)}{q(q+1)} B \ge 0` gilt
  $$\sum_c \big(u(c) - \bar{u}\big)^2 = q^{-(q-1)}\sum_{w=1}^{q-1} \binom{q + 2 - w}{3} E_w(K) \le \frac{q + 1}{6} q^{-(q-1)} \sum_{w=1}^{q-1} (q - w)(q + 1 - w) E_w(K) \le \frac{q^2(q + 1)^2}{6} \Delta.$$

### Satz S2 (Gekoppelte Spektralschranke für `K ⊆ S`)

Sei `S ⊆ [q]^{q+2}` geradeneinfach mit `|S| = B + d` und `K ⊆ S` ein Code mit Mindestabstand `≥ 3` und `|K| = B - U`. Dann gilt:
$$\Big(2(q - 1)B|K| + q(q + 1)|K|d - 2 B P_{KR}\Big)^2 \le |K|\big(q(q + 1)U - 2(q - 1)B\big)\cdot\Big(2 B L(S) + (q^2 - q)B d - q(q + 1)d^2\Big).$$

*Beweis.* Da `M_0 ⪰ 0`, ist die `2×2`-Gram-Matrix `G = (\langle v_a, M_0 v_b \rangle)_{a,b \in \{K,S\}}` positiv semidefinit, also `\langle 1_K, M_0 1_S \rangle^2 \le \langle 1_K, M_0 1_K \rangle \cdot \langle 1_S, M_0 1_S \rangle`. Auswertungen nach Teil (2) des Lemmas:
1. `\langle 1_K, M_0 1_K \rangle = \frac{|K|}{B}\big(q(q + 1)U - 2(q - 1)B\big)` (Satz S1).
2. Wegen `\langle 1_S, A 1_S \rangle = 0` und `\langle 1_S, A_2 1_S \rangle = 2 P_2(S)` sowie `2 P_2(S) = (q - 1)B + (q^2 + q - 1)d + L(S)`:
   $$\begin{aligned}
   \langle 1_S, M_0 1_S \rangle &= (q^2 - q + 2)(B + d) + 4 P_2(S) - \frac{q(q + 1)}{B}(B + d)^2 \\
   &= 2 L(S) + (q^2 - q)d - \frac{q(q + 1)}{B} d^2.
   \end{aligned}$$
3. Wegen `K ⊆ S`, `\langle 1_K, A 1_S \rangle = 0` und `\langle 1_K, A_2 1_S \rangle = P_{KR}` (kein Paar in `K × K` hat Abstand 2):
   $$\langle 1_K, M_0 1_S \rangle = (q^2 - q + 2)|K| + 2 P_{KR} - \frac{q(q + 1)}{B}|K|(B + d) = 2 P_{KR} - 2(q - 1)|K| - \frac{q(q + 1)}{B}|K| d.$$
Multiplikation von `\langle 1_K, M_0 1_S \rangle^2 \le \langle 1_K, M_0 1_K \rangle \cdot \langle 1_S, M_0 1_S \rangle` mit `B^2` liefert die Behauptung. ∎

*(Prüfung: Alle drei Gram-Identitäten wurden zusätzlich per exakter DFT über `\mathbb{Z}_q^{q+2}` an realen geradeneinfachen Mengen und Codes in `[2]^4` und `[3]^5` — u. a. der 18-Wort-Hamming-Faser in `[3]^5` samt 33-Wort-Ergänzung — exakt bestätigt.)*

### Korollar S2a (Beweis von `(FC₀)` und `(KD)` bei beschränktem Überdeckungsverlust)

Ist `S` zusätzlich blockierend (also `P_{KR} ≤ J d`), `d = c Q` (`c ≤ C`) und `|K| = (1 - ε)B`, so gilt für `2(q - 1)(1 - ε) > (1 + 1/q)(ε + 2/q) c`:
$$\frac{2 L(S)}{B} + \left(1 - \frac{1}{q}\right) c - \frac{q + 1}{q^3} c^2 \ge \frac{\Big(2(q - 1)(1 - \varepsilon) - \big(1 + \frac{1}{q}\big)\big(\varepsilon + \frac{2}{q}\big) c\Big)^2}{(1 - \varepsilon)\big(q(q + 1)\varepsilon - 2(q - 1)\big)}.$$
Gilt die **Zusatzannahme `L(S) ≤ λ B`** (mit festem `λ ≥ 0`), so folgt für alle hinreichend großen `q`:
$$\varepsilon \ge \frac{4}{4 + C + 2\lambda} - O\!\left(\frac{C}{q}\right).$$
Insbesondere gilt **`(FC₀)` und `(KD)` für alle straff verlustfreien Fensterarrays (`cov ∈ {1, 2}`, d. h. `L(S) = 0`) mit `\varepsilon \ge \frac{4}{C + 4} - O(C/q)`**.

*Beweis.* Mit `P_{KR} ≤ J d = \frac{(q+2)(q+1)}{2} d` ist
$$2(q - 1)|K| + \frac{q(q+1)}{B}|K|d - 2 P_{KR} \ge 2(q - 1)(1 - \varepsilon)B - (q + 1)(q\varepsilon + 2)\frac{c}{q^2} B.$$
Division von Satz S2 durch `B^4` ergibt die erste Ungleichung. Für festes `ε > 0` und `q → ∞` strebt die rechte Seite gegen `\frac{4(1-ε)}{ε}`, also `2λ + c ≥ \frac{4(1-ε)}{ε} - o(1)`, woraus `ε ≥ \frac{4}{4 + c + 2λ} - o(1)` folgt. ∎

### Korollar S2b (Widerlegung aller Tabellenzeilen des Tiefmuldenprofils)

Im Tiefmuldenprofil (Nachtrag 243) gilt `cov ≤ 2` (`\Lambda_3 = 0`), `P_{KR} = 0` und `2 P_2(S) = J d m`, wobei `m` minimal mit `J d m ≥ (q - 1)B + (q^2 + q - 1)d` gewählt ist, also `L(S) = H_0 = J d m - (q - 1)B - (q^2 + q - 1)d = O(B)`. Die exakte Auswertung von Satz S2 (mit `A_{KS} := g_{KS}/B`, `A_K := g_{KK}/B`, `A_S := g_{SS}/B`) ergibt für alle sechs Tabellenzeilen aus Nachtrag 243:

| `q` | `C` | `ε` | `m` | `H_0 / B` | `A_{KS}^2` (`P_{KR}=0`) | `A_K \cdot A_S` | `S2`-Urteil (für **alle** `P_{KR} ≤ Jd`) | `\varepsilon_{\min}` aus S2 |
|---:|---:|---:|---:|---:|---:|---:|---|---:|
| 64 | 5 | 1/10 | 26 | 0,002 | 13 917,0 | 1 283,9 | **widerlegt** | 0,4485 |
| 256 | 5 | 1/20 | 103 | 0,506 | 239 383,7 | 15 822,7 | **widerlegt** | 0,4003 |
| 1024 | 5 | 1/100 | 410 | 0,000 | 4 122 909,3 | 41 786,6 | **widerlegt** | 0,4447 |
| 4096 | 5 | 1/1000 | 1639 | 0,500 | 67 023 796,1 | 51 492,1 | **widerlegt** (1301×) | 0,4000 |
| 4096 | 8 | 1/100 | 1025 | 0,001 | 65 869 812,0 | 1 264 369,1 | **widerlegt** (52×) | 0,3333 |
| 4096 | 16 | 1/100 | 514 | 4,008 | 65 998 464,0 | 3 794 650,0 | **widerlegt** (17×) | 0,1428 |

Keines der sechs Tiefmuldenprofile (und erst recht kein Muldenprofil aus Nachtrag 240) ist als Array realisierbar — auch dann nicht, wenn man `P_{KR} > 0` beliebig bis `Jd` zulässt.

### Korollar S2c (Unbedingte Schranke für beliebige Fensterarrays)

Für **jedes** geradeneinfache blockierende `S ⊆ [q]^{q+2}` mit `|S| = B + c Q` (`c > 2`, ohne jede Annahme an `L(S)`) und jeden Code `K ⊆ S` mit Mindestabstand `≥ 3` gilt:
$$U \ge \left(2 + \frac{4}{c - 2} - O\!\left(\frac{c}{q}\right)\right)\frac{B}{q}.$$
Gilt zusätzlich `m_F ≤ (q + 1)/2` für alle 2-Flächen `F` (insbesondere für jedes verlustfreie Array `cov ≤ 2`, **auch bei beliebigem `H_0`**), so gilt:
- für `c = 4`: `\varepsilon \ge \frac{2}{5} - O(1/q)` (`(FC₀)` unbedingt an der Kante `c = 4`!),
- für `c > 4`: `U \ge \left(2 + \frac{8}{c - 4} - O\!\left(\frac{c}{q}\right)\right)\frac{B}{q}`.

*Beweis.* Jede Fläche enthält höchstens `q` Zeilen von `S` (Geradeneinfachheit), also `2 P_2(S) = \sum_F m_F(m_F - 1) ≤ q J d`. Einsetzen in `A_S = \frac{4 P_2(S)}{B} - 2(q - 1) - (q^2 + 3q - 2)\frac{d}{B} - q(q + 1)\frac{d^2}{B^2}` liefert
$$A_S \le (c - 2)q + 2c + 2 + O(c/q).$$
Satz S2 ergibt `4(1 - ε)^2 q^2 - O(c q) ≤ (1 - ε)\big(q(q + 1)ε - 2(q - 1)\big)\big((c - 2)q + O(c)\big)`, und Division durch `(1 - ε)q^2` gibt `(q + 1)ε ≥ 2 + \frac{4}{c - 2} - O(c/q)`. Mit `m_F ≤ (q + 1)/2` ist `2 P_2(S) ≤ \frac{q + 1}{2} J d`, also `A_S ≤ (\frac{c}{2} - 2)q + c + 2 + O(c/q)`. Bei `c = 4` ist `A_S ≤ 6 + O(1/q)`, woraus `\frac{4(1 - ε)}{ε} ≤ 6 + O(1/q)`, also `ε ≥ \frac{2}{5} - O(1/q)` folgt; für `c > 4` analog `2 + \frac{8}{c - 4}`. ∎

---

## 4. Scharfe 2-Punkt-Spektralbarriere (Satz S3)

Kann man das Ergebnis aus Satz S2 verbessern, indem man höhere Krawtchouk-Polynome `K_3, …, K_{q+2}`, `a_i^{KK}, a_i^{KR}, a_i^{RR} ≥ 0`, oder die exakte Fourier-Darstellung des gemischten Moments `\sum_c u(c)k(c)` hinzunimmt? **Nein.**

Im Hamming-Schema `H(n, q)` ist jede 2-Punkt-Spektral- bzw. Delsarte-SDP-Schranke für das Paar `(1_K, 1_R)` (bzw. `(1_K, 1_S)`) eine Relaxation der `2×2`-Matrizen
$$M'_w := \frac{1}{B^2}\begin{pmatrix} E_w(K) & \langle \hat{1}_K, \hat{1}_S \rangle_w \\ \langle \hat{1}_S, \hat{1}_K \rangle_w & E_w(S) \end{pmatrix} = \begin{pmatrix} e_w^K & x_w \\ x_w & e_w^S \end{pmatrix} \succeq 0 \qquad (w = 0, \dots, n),$$
unter allen Krawtchouk-Nichtnegativitätsbedingungen
$$a_i^{KK} = \sum_w K_i(w) e_w^K \ge 0,\quad a_i^{KR} = \sum_w K_i(w)(x_w - e_w^K) \ge 0,\quad a_i^{RR} = \sum_w K_i(w)(e_w^S - 2x_w + e_w^K) \ge 0$$
für alle `i = 0, …, n` (mit `a_1^{KK} = a_2^{KK} = a_0^{KR} = a_1^{KR} = a_1^{RR} = 0`, `a_2^{KR} = q^2 P_{KR}/B`), sowie der exakten Fourier-Form von `\sum_c u(c)k(c)`:
$$\sum_c u(c)k(c) = \binom{n}{3}\frac{U d}{q^{q-1}} - q B \sum_{w=1}^{q-1}\binom{q + 2 - w}{3} x_w.$$

### Satz S3 (Asymptotische Schärfe von Satz S2 im vollen `2×2`-Hamming-Schema-SDP)

Seien `C > 0`, `\varepsilon \in (0, 1/6)`, `\alpha \in (1/4, (1-\varepsilon)/3)` und `\eta > 0` fest. Setze `\theta := \frac{\alpha}{1 - \varepsilon} \in (0, 1/3)` und `A_S := (1 + \eta)\frac{4(1 - \varepsilon)}{\varepsilon}` (also `L(S)/B = (1 + \eta)\frac{2(1 - \varepsilon)}{\varepsilon} - \frac{C}{2} + O(C/q)`). Dann existiert für alle hinreichend großen `q ≥ q_0(C, ε, α, η)` eine Familie `M'_w \succeq 0` (`w = 0, …, q + 2`), getragen allein auf `w \in \{0, q - 1, q, q + 1, q + 2\}`, die **alle** obigen `2×2`-SDP- und Krawtchouk-Bedingungen (`0 ≤ i ≤ q + 2`) mit `P_{KR} = 0` und `d = C Q` erfüllt und zugleich den gewichteten Defekt
$$\frac{\sum_c u(c)k(c)}{\sum_c k(c)} = \left(\frac{6\alpha}{C} + \varepsilon - O\!\left(\frac{1}{q}\right)\right) q > \frac{3}{2C} q$$
erreicht — also sowohl `(KD)` als auch `(KD*)` und F4c verletzt.

*Beweis.* Setze `e_w^K = e_w^S = x_w = 0` für `1 ≤ w ≤ q - 2`, `d_B := C/q^2`, `K_B := 1 - \varepsilon`, `S_B := 1 + d_B`, `R_B := \varepsilon + d_B`, und definiere auf `\{0, q - 1, q, q + 1, q + 2\}`:
- `e_0^S = S_B^2`, `e_{q-1}^S = \frac{\theta}{2} A_S`, `e_{q+2}^S = \frac{1-\theta}{2} A_S`, `e_q^S = e_{q+2}^S + (q - 1) - 2 d_B - (q + 1) d_B^2 - 2 e_{q-1}^S = q + O(1/\varepsilon)`, `e_{q+1}^S = q^2 S_B - \sum_{w \neq q+1} e_w^S = q^2 - q + O(1/\varepsilon)`.
- Mit `A_K := K_B\big(q(q+1)\varepsilon - 2(q-1)\big) \sim \varepsilon(1-\varepsilon) q^2`: `e_0^K = K_B^2`, `e_{q-1}^K = \frac{\theta}{2} A_K`, `e_{q+2}^K = \frac{1-\theta}{2} A_K`, `e_q^K = J K_B \varepsilon - 3 e_{q-1}^K \sim \frac{1 - 3\theta}{2}\varepsilon(1-\varepsilon) q^2 > 0` (da `\theta < 1/3`), `e_{q+1}^K = q^2 K_B - \sum_{w \neq q+1} e_w^K \sim (1-\varepsilon)\big(1 - (1 - \frac{3}{2}\theta)\varepsilon\big) q^2`.
- `x_0 = K_B S_B`, `x_{q-1} = -\alpha q`, `x_q = -3 x_{q-1} - J K_B d_B = 3\alpha q + O(C)`, `x_{q+2} = -x_{q-1} - (q - 1) K_B - \frac{q(q+1)}{2} K_B d_B = -(1 - \varepsilon - \alpha) q + O(C)`, `x_{q+1} = q^2 K_B - \sum_{w \neq q+1} x_w = (1 - \varepsilon) q^2 + O(q)`.

1. **Exakte Bedingungen für `i = 0, 1, 2`:** Nach Konstruktion sind die Identitäten `2 K_2 + 2(q+1) K_1 + (q+1)(q+2) = 2 q^2 \binom{n-w}{2}` und `2 K_2 + 2 K_1 + (q^2-q+2) = q^2(q-w)(q+1-w)` sowie die Parseval-Summe exakt erfüllt; daher gilt `a_0^{KK} = q^2 K_B`, `a_0^{KR} = 0`, `a_0^{RR} = q^2 R_B`, `a_1^{KK} = a_1^{KR} = a_1^{RR} = 0`, `a_2^{KK} = a_2^{KR} = 0` (`P_{KR} = 0`), `a_2^{RR} > 0`.
2. **Positiv-Semidefinitheit `M'_w \succeq 0`:**
   - `w = 0`: `\det = 0`.
   - `w = q - 1`: `e_{q-1}^K e_{q-1}^S \sim \frac{\theta^2}{4}\cdot\varepsilon(1-\varepsilon)q^2 \cdot (1+\eta)\frac{4(1-\varepsilon)}{\varepsilon} = (1+\eta)\theta^2(1-\varepsilon)^2 q^2 = (1+\eta)\alpha^2 q^2 > \alpha^2 q^2 = x_{q-1}^2`.
   - `w = q + 2`: `e_{q+2}^K e_{q+2}^S \sim (1+\eta)(1-\theta)^2(1-\varepsilon)^2 q^2 = (1+\eta)(1-\varepsilon-\alpha)^2 q^2 > x_{q+2}^2`.
   - `w = q`: `e_q^K e_q^S = \Theta(\varepsilon(1-3\theta) q^3) \gg 9\alpha^2 q^2 \sim x_q^2`.
   - `w = q + 1`: `e_{q+1}^K e_{q+1}^S - x_{q+1}^2 \sim \frac{3}{2}\theta\varepsilon(1-\varepsilon) q^4 > 0`.
3. **Krawtchouk-Nichtnegativität für alle `3 ≤ i ≤ q + 2`:** Für `w \in \{q-1, q, q+1, q+2\}` sei `m := n - w \in \{0, 1, 2, 3\}`. Aus `K_i(w) = \sum_{a} (-1)^{i-a}\binom{m}{a}\binom{w}{i-a}(q-1)^a` folgt für jedes Glied `T_a := \binom{m}{a}\binom{w}{i-a}/\big(\binom{n}{i}(q-1)^{i-a}\big)`:
   - Ist `i - a \ge 3`, so ist `\binom{m}{a}\binom{w}{i-a} \le \binom{n}{i}` (Vandermonde), also `T_a \le (q-1)^{-3}`.
   - Ist `i - a \le 2` (nur für `i \in \{3, 4, 5\}` und `1 \le a \le m \le 3`), so gilt `\binom{w}{i-a}/\binom{n}{i} = i^{\underline{a}}(n-i)^{\underline{m-a}}/n^{\underline{m}} \le i^{\underline{a}}/n^{\underline{a}}` (da `a \le i`), also `T_a \le \binom{3}{a} \cdot 60 / (q-1)^3` (konkret `\sum_a T_a \le 34/(q-1)^3` für alle `q \ge 9`).

   Damit gilt `\frac{|K_i(w)|}{K_i(0)} \le \frac{34}{(q-1)^3}` für **alle** `3 \le i \le q+2` und `w \in \{q-1, q, q+1, q+2\}`. Da `\sum_{w \ge 1} e_w^R \le q^2 R_B = O(\varepsilon q^2)` und entsprechend für `K` und `KR`, dominiert der `w = 0`-Term (`e_0^{RR} = R_B^2 \ge \varepsilon^2`, `e_0^{KR} = K_B R_B`, `e_0^{KK} = K_B^2`) alle übrigen Terme (`O(\varepsilon / q)`), sobald `q \ge q_0(C, \varepsilon, \alpha, \eta)`.
4. **Verletzung von `(KD)`/`(KD*)`/F4c:** `\frac{\sum_c u(c)k(c)}{\binom{n}{3} d} = \varepsilon q - \frac{q}{\binom{q+2}{3} C/q^2}(-\alpha q) = \left(\frac{6\alpha}{C} + \varepsilon - O(1/q)\right) q > \frac{3}{2C} q` wegen `\alpha > 1/4`. ∎

*(Exakte ganzzahlige Kontrollläufe: u. a. `q = 2048, C = 5, ε = 1/20, α = 3/10, η = 0,05`: alle `2051` Krawtchouk-Ungleichungen für `KK, KR, RR` sowie alle `2×2`-PSD-Bedingungen exakt erfüllt bei `L(S)/B = 37,40` gegen die S2-Schranke `35,50` — Faktor `1,054` — und gewichtetem Defekt `838,6 > 613,2` (F4c) `> 409,6` (`KD*`). Ebenso exakt verifiziert bei `q = 512` (`ε = 1/20`), `q = 1024` (`ε = 1/50`) und `q = 2048` (`ε = 1/100`).)*

---

## 5. Warum Stabilität fast-MDS-artiger Codes und Polynommethoden nicht direkt durchkommen

1. **Stabilität eines fast-MDS-Codes (`|K| = (1 - ε)B` in `[q]^{q+2}`).**
   - *Keine Stabilität zu linearen Codes:* Ist `Q' = q + 1` eine Primzahlpotenz, so trägt `H(Q'+1, Q')` doppelt-exponentiell viele nichtlineare perfekte 1-fehlerkorrigierende Codes `\tilde{K}` (Vasil'ev / Schönheim / Phelps). Deren Spuren `K_0 = \tilde{K} \cap [q]^{q+2}` haben `(1 - 2/q) B` Wörter und Hamming-Abstand `\Omega(B)` zu jeder linearen MDS-Spur.
   - *Einbettbarkeit vs. Satz R:* F1 (Nr. 372) braucht keine Linearität. Ist `K` bis auf `εB` Wörter in eine (auch nichtlineare) MDS-Spur `K_0` über `Q' < 3q/2` einbettbar, so liefert **bereits F1(b)** `d ≥ U_0(J/f^* - 1) - |K_0 \setminus S| = \Omega(B)` (anders als Satz R, der nur `|K_0 \setminus K| < B/(2q)` verträgt, weil er nur `u_0(c) ≤ u` statt der punktweisen Schranke `f_0(p) ≤ f^*` nutzt).
   - *Grenze:* Nach Satz M (a) ist die Klasse der Codes mit `(1-ε)B` Wörtern nach unten abgeschlossen; Stabilität ohne `S` kann daher nur als *Einbettbarkeit in eine MDS-Spur* (oder als `L^2`-Stabilität nahe `2/q` wie in Satz S1) formuliert werden. Ein Beweis, dass jeder nicht erweiterbare Code mit `(1-ε)B` Wörtern in `[q]^{q+2}` nahe einer MDS-Spur über `Q' < 3q/2` liegt, ist nicht bekannt und bereits für `n = 4` (MOLS) falsch.

2. **Polynommethode und Rangargumente über `\mathbb{F}_q`.**
   - *Verschwindungspolynome (Alon–Füredi / Chevalley–Warning):* Ein Polynom in `q + 2` Variablen mit Einzelgrad `≤ q - 1`, das auf `|S| ≈ q^q` Punkten verschwindet, benötigt nach Monomzählung (Zentraler Grenzwertsatz für `\sum_{i=1}^{q+2} \alpha_i`) Gesamtgrad `\approx \frac{q^2}{2} - c q^{3/2}\sqrt{\log q}`. Für 2-Flächen-Blockierungsargumente bräuchte man Grad `≤ 2(q - 1)`; die Lücke ist faktor `q`.
   - *Lineare Algebra mod `p`:* Das Verschwinden der Projektion `m_F - 1` mod `p` auf 2-Flächen entspricht der Koeffizientenbedingung an Monome mit mindestens zwei Exponenten `q - 1`, verliert aber die Positivität `m_F - 1 ≥ 0`, die erst die Schranke `|S| = B + CQ` mit dem Fenster koppelt.
   - *Eigentlicher algebraischer Kern:* Über `\mathbb{R}` hat der Operator `I + A` die exakten Identitäten `1_{\mathrm{Hol}} = \mathbf{1} - (I + A)1_K` und `g = (I + A)1_S - \mathbf{1} = (I + A)1_R - 1_{\mathrm{Hol}}`. Satz S2 nutzt die quadratische Positivität von `(I + A + I)(I + A - (q-1)I)` aus; das Scheitern des `2×2`-SDPs ab `L(S) = \frac{2(1-ε)}{ε} B` (Satz S3) entsteht exakt dadurch, dass die 2-Punkt-Theorie weder die Booleschheit von `1_{\mathrm{Hol}}` noch die punktweise Ungleichung `1_R \le 1_{\mathrm{Hol}}` noch die Trennung von `H_0` (`g = -1`) und `\Lambda_3` (`g \ge 2`) sieht.

---

## 6. Verbleibende Engstelle

Satz S2 und Satz S3 schließen das Kapitel der 2-Punkt-Spektralmethoden vollständig ab und spitzen `(KD)` auf eine einzige Frage zu:

> **Engstelle `L(S) = \Omega(B/\varepsilon)`:** Kann ein Fensterarray `S` (`d \le C Q`) mit einem Code `K \subseteq S` aus `(1 - \varepsilon)B` Wörtern einen Gesamtverlust `L(S) = H_0 + \sum_{x \notin S}\binom{\mathrm{cov}(x)-1}{2} \ge \frac{2(1-\varepsilon)}{\varepsilon} B` tragen?

- **Für einen Gegenprofil-Test (sofort prüfbar):** Schon das Tiefmuldenprofil aus Nachtrag 243 lässt sich formal an Satz S2 vorbeischieben, wenn man `cov ≤ 2` beibehält, aber `m` um eine Konstante `\lceil \frac{4}{C\varepsilon} \rceil` anhebt und damit `H_0 \approx \frac{2}{\varepsilon} B` Kugellöcher zulässt (nur Anteil `O(1/(\varepsilon^2 q^2))` aller Löcher `|\mathrm{Hol}| \approx \varepsilon q^2 B`). Ob ein solches **Loch-Tiefmuldenprofil** noch alle lokalen Bilanzen erfüllt, ist leicht zu prüfen.
- **Für einen Beweis von `(KD)`:** Jedes strukturelle Argument muss Information jenseits der `2×2`-Hamming-Schema-Daten von `(1_K, 1_S)` nutzen — entweder ein **3-Punkt-/Terwilliger-SDP** (das `1_R \le 1_{\mathrm{Hol}}` bzw. Tripelkonfigurationen in `H(q+2, q)` sieht), eine strukturelle **Obergrenze `L(S) = o(B/\varepsilon)`** aus der Blockierung im Fenster, oder eine **MDS-Einbettungsstabilität** für Codes mit `(1-\varepsilon)B` Wörtern.
