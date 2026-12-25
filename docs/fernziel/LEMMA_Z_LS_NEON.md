Außerhalb der Stufen, ungeprüft, kein Status.

# Lemma Z: Gilt im Fensterarray `L(S) = O(B)`? Komplementarität zu `(St)`, Gegenprofile bis `L(S) = Θ(qB)` und 3-Punkt-Trennung

25.12.2026 · Neon · Lesestand `main @ c0d697b` · Theoriebeitrag (nur neue Datei, keine bestehenden Dateien geändert). Bezug: [`LEMMA_Z_KD_NEON.md`](LEMMA_Z_KD_NEON.md) (`L(S)`, Korollar S2a, Korollar S2c, Satz S3), [`R3_TQ_ABNAHME_2_CLAUDE.md`](R3_TQ_ABNAHME_2_CLAUDE.md) Nachtrag 250, [`docs/THEOREMS.md`](../THEOREMS.md) Nr. 302, 305, 307, 371, 379 (`(St)` und R″).

---

## 1. Ergebnis und Urteil

Die Frage „Gilt in jedem geradeneinfachen blockierenden Fensterarray `S ⊆ [q]^{q+2}` (`|S| = B + cQ`, `c ≤ C`) der Überdeckungsverlust `L(S) = O_C(B)`?“ bleibt als unbedingter Satz **(a) offen**, wird hier aber auf den beiden anderen Achsen **(b)** und **(c)** scharf entschieden:

1. **Antwort zu (b) — Komplementarität statt Äquivalenz zu `(St)`, plus Elimination von `L(S)` durch `(St_{1/q})` (Satz 1, Korollare 1a–1b).**
   - Für jedes Fensterarray `S` mit `2 < c ≤ C` und jedes Tripel paarweise disjunkter Ankerpaare `e_1, e_2, e_3` gilt mit `M_{\max} := \max_{r \in \{1,2,3\}} \sum_{\lambda \in [q]^2} M^{(r)}_\lambda` die **unbedingte Unschärferelation**
     $$\left(4 + c + \frac{2 L(S)}{B}\right)\frac{M_{\max}}{B} \ge \frac{2}{3} - O\!\left(\frac{C}{q}\right)$$
     sowie — allein aus dem *unbedingten* Teil von Korollar S2c (`m_F ≤ q`, **ohne** die Zusatzannahme `m_F ≤ (q+1)/2` aus der `c = 4`-Aussage von Korollar S2c, vgl. Nachtrag 250) —
     $$M_{\max} \ge \frac{c}{3(c - 2)}\frac{B}{q} - O_c\!\left(\frac{B}{q^2}\right).$$
   - **Keine Reduktion in eine Richtung auf einem festen Array:** `L(S) = O_C(B)` und `(St)` sind **komplementär**. Zusammen erzwingen sie Lemma Z (R″ + Korollar S2a). Gilt aber `L(S) ≤ λ B`, so **verletzt** `S` zwangsläufig `(St)` mit expliziter Konstante `\kappa = \Omega\!\left(\frac{1}{C(C + \lambda)}\right)`. Gilt umgekehrt `(St)` in der Form `M = o(q^2 c)` im Fenster, so **muss** jedes hypothetische Fensterarray `L(S) = \omega(B)` tragen. Zudem lebt `(St)` auf isolierten Schichten `T ⊆ [q]^q`, in denen der Überdeckungssockel wegen existierender `OA(q^{q-2}; q-2, q, q)` negativ (`-(q-1)Q`) ist.
   - **Reduktion durch Verschärfung (Korollar 1b):** Gilt die um Faktor `q` stärkere Schichtaussage **`(St_{1/q})`** — jede geradeneinfache blockierende Schicht `T ⊆ [q]^q` im verbreiterten Fenster `1 ≤ c_T ≤ 3(C - 2) Q / q` erfüllt `M(T) < \frac{1}{7(C - 2)} q c_T` (in Nr. 379 entspricht das `M_W = o(q)` statt `o(q^2)`; in Nr. 307 liegt die Schranke von Satz 4b genau bei `M ≤ q c`) —, so folgt **Lemma Z direkt ohne `(FC₀)` und ohne jede Schranke an `L(S)`**.

2. **Antwort zu (c) — Explizite Gegenprofile und volle `2×2`-SDP-Zeugen bis `L(S) = Θ(qB)` (Sätze 2 und 3).**
   - Das **Loch-Tiefmuldenprofil** (verlustfrei `cov ≤ 2`, `Λ_3 = 0`, `m = \lfloor \mu q \rfloor \le (q+1)/2` mit `\mu \in (2/C, 1/2]`) erreicht **`L(S) = H_0 = (\frac{C\mu}{2} - 1) q B + O_C(B) = \Theta(q B) \gg B`** (und ebenso jedes Zwischenregime `L(S) = \Theta(B/\varepsilon)`) und besteht **sämtliche 23 bekannten lokalen und spektralen Bedingungen** (alle 21 Bedingungen des Tiefmuldenprofils aus Nachtrag 243 inkl. `(V)`, `(L)`, `(G)`, `(FE)`, `(E″)`, `(Q)`, `(P)`, `F4c`, dazu das korrigierte `(L4)`/`(LSK)` und Satz S2) — sowohl bei festem `\varepsilon > 0` als auch im gesättigten Regime `\varepsilon = \beta / q` ab `\beta > 2 + \frac{4}{C\mu - 2}`.
   - Der analytische Zeuge aus Satz S3 überträgt sich auf **`A_S = \gamma q`** (`L(S) = \frac{\gamma}{2} q B`) für jedes feste `\varepsilon \in (0, 1/6)` und bis ins gesättigte Regime `\varepsilon = \beta / q` (exakt ganzzahlig/rational geprüft über **alle `q + 3` Krawtchouk-Grade** bei `q = 256, 512`, u. a. `q = 512, C = 8, \varepsilon = 6/512, \gamma = 2`).
   - Profilseitig existiert ebenso der **komplementäre Mechanismus B** (`H_0 = 0`, `L(S) = \Lambda_3 = \Theta(q B)` über schwere Flächen `m_F > (q+1)/2`), weil `(E″)` und `(L4)` durch `\Lambda_3 > 0` entspannt werden.

3. **Welche Zusatzinformation `L(S) ≫ B` töten müsste (Satz 4 & §5).**
   - Die `2×2`-Spektraltheorie ist blind für den Unterschied zwischen `H_0` (`g = -1`) und `\Lambda_3` (`g \ge 2`). Erst der **3-Eck-Stern-Zähler** `T_3^\star(S) = \sum_{x \notin S}\binom{\mathrm{cov}(x)}{3} = \sum_G N_3(G)` (reine 3-Punkt-Invariante in der Terwilliger-Algebra von `H(q+2, q)`) trennt beide exakt: `\Lambda_3(S) \le T_3^\star(S) \le \frac{q+2}{3}\Lambda_3(S)`, insbesondere `\Lambda_3 = 0 \iff T_3^\star(S) = 0`.
   - Jedes Kugelloch `x \in \mathrm{Hol}_0(S)` unterliegt auf **jeder** seiner `q + 2` Koordinatengeraden dem exakten Zwang `\sum_{z \in L_i(x)\setminus\{x\}}(\mathrm{cov}(z) - 1) = 2 + e(L_i(x)) \ge 2` (summiert `\ge 2(q+2)` doppelt überdeckte Nachbarn in `X`, bei `P_{KR} = 0` alle in `\mathrm{Hol}(K)`, und `d_2(x, R) \ge q + 2`).
   - Zum Töten von Mechanismus A (`H_0 \gg B`, `cov ≤ 2`) braucht man ein **3-Punkt-/Terwilliger-SDP** (das `T_3^\star(S) = 0` und den Kugelloch-Geradenzwang sieht) oder **5-Spalten-Kreuzungsstarrheit** bei voller Sättigung (`\sigma \to 1`, `u_p = q`, `a = (q-m)^2`). Zum Töten von Mechanismus B (`\Lambda_3 \gg B`, `H_0 = 0`) braucht man eine obere Schranke an `T_3^\star(S) = \sum_G N_3(G)` (das direkte Gegenstück zu Ruzsa–Szemerédi / Triangle Removal in 3-Flachs `[q]^3`).
   - **High-Risk-Ausblick (§5.3):** Ein versuchter direkter Aufblähungsbeweis („existiert ein Fensterarray `S_0`, so existiert eines mit `L(S_1) = \Omega(q B)`“, was `L(S) = O_C(B) \iff \text{Lemma Z}` zeigen würde) reduziert sich auf eine einzige, genau lokalisierte Hürde: die Bootstrap-Schließung der Typ-(a)-Flächen in einem 3-Kodimension-Teilwürfel `C_3 \cong [q]^{q-1}`.

| Aussage | Status / Belegart | Kern |
|---|---|---|
| **Satz 1** (Unschärferelation `L(S)` vs. `M_{\max}`) | Handbeweis (6 Zeilen aus R″ + Satz S2 / unbedingtem S2c) | `(4 + c + 2 L(S)/B)(M_{\max}/B) \ge 2/3 - O(C/q)` und `M_{\max} \ge \frac{c}{3(c-2)}\frac{B}{q} - O_c(B/q^2)` |
| **Korollar 1a** (Komplementarität) | Folgerung aus Satz 1 | `L(S) = O_C(B)` und `(St)` reduzieren sich nicht aufeinander; zusammen `\Rightarrow` Lemma Z |
| **Korollar 1b** (`(St_{1/q}) \Rightarrow` Lemma Z) | Handbeweis (Markov + Satz 1) | `M(T) < \frac{1}{7(C-2)} q c_T` auf `1 \le c_T \le 3(C-2) Q/q` eliminiert `(FC₀)` und `L(S)` |
| **Satz 2** (Loch-Tiefmuldenprofil `L(S) = Θ(qB)`) | Zählprofil, exakt rational geprüft (23/23 Bedingungen) | `H_0 = \Theta(q B)`, `cov ≤ 2`, besteht alle lokalen Bilanzen + `(L4)` + Satz S2 bis `\varepsilon = O(1/q)` |
| **Satz 3** (`2×2`-SDP-Zeuge bei `L(S) = Θ(qB)`) | Analytisch + exakt ganzzahlig geprüft (`q = 256, 512`, alle `q+3` Grade) | volles `2×2`-Krawtchouk-SDP erfüllbar bei `L(S) = \frac{\gamma}{2} q B` bis `\varepsilon = \beta/q` |
| **Satz 4** (3-Punkt-Trennung & Kugelloch-Geradenzwang) | Handbeweis + exakt an `q = 2, 3` geprüft | `\Lambda_3 \le T_3^\star = \sum_G N_3(G) \le \frac{q+2}{3}\Lambda_3`; `\sum_{L_i(x)\setminus\{x\}}(\mathrm{cov}-1) = 2 + e(L_i(x))` |
| **Frage (a)** (`L(S) ≤ λ(C) B` unbedingt) | **offen** (erfordert 3-Punkt-/5-Spalten-Information) | — |

---

## 2. Teil I (b): Unschärferelation zwischen `L(S)` und `(St)`

Notation wie in [`LEMMA_Z_KD_NEON.md`](LEMMA_Z_KD_NEON.md) und Nr. 302/371: `n = q + 2`, `B = q^q`, `Q = q^{q-2} = B/q^2`, `J = \binom{q+2}{2}`. Sei `S ⊆ [q]^{q+2}` geradeneinfach und blockierend mit `|S| = B + d`, `d = c Q` (`c \le C`), und
$$L(S) := H_0 + \Lambda_3 = H_0 + \sum_{x \notin S}\binom{\mathrm{cov}(x) - 1}{2} = 2 P_2(S) - (q - 1)B - (q^2 + q - 1)d \ge 0.$$
Für ein Ankerpaar `e = \{a, b\} \subseteq [q+2]` und `\lambda \in [q]^2` sei `S_{e,\lambda} = \{x_{\setminus e} : x \in S,\; x_e = \lambda\} \subseteq [q]^q` die Ankerschicht mit `|S_{e,\lambda}| = Q + c^{(e)}_\lambda`, `\sum_\lambda c^{(e)}_\lambda = d`, und `M^{(e)}_\lambda = \nu(G_2(S_{e,\lambda}))` die maximale Zahl zeilendisjunkter Abstand-2-Paare in `S_{e,\lambda}`.

### Satz 1 (Unbedingte Unschärferelation `L(S)` vs. `(St)`)

Sei `S ⊆ [q]^{q+2}` ein geradeneinfaches blockierendes Fensterarray mit `|S| = B + c Q` (`0 < c \le C`, `q \ge \max(4, 2C + 2)`). Für je drei paarweise disjunkte Ankerpaare `e_1, e_2, e_3 \subseteq [q+2]` und `M_{\max} := \max_{r \in \{1,2,3\}} \sum_{\lambda \in [q]^2} M^{(r)}_\lambda` gilt:

1. **Gekoppelte Unschärferelation:**
   $$\left(4 + c + \frac{2 L(S)}{B}\right)\frac{M_{\max}}{B} \ge \frac{2}{3} - \frac{2 + \frac{4}{3} c}{q}.$$
2. **Unbedingte Untergrenze (für `c > 2`, ohne jede Annahme an `L(S)` oder `m_F`):**
   $$M_{\max} \ge \frac{1}{6}\left(2 + \frac{4}{(c - 2) + \frac{2c + 3}{q}} - O\!\left(\frac{c}{q}\right)\right)\frac{B}{q} = \frac{c}{3(c - 2)}\frac{B}{q} - O_c\!\left(\frac{B}{q^2}\right).$$

*Beweis.* Wie in Reduktion R″ (Nr. 371) streiche man für jedes `r \in \{1,2,3\}` und jedes `\lambda \in [q]^2` die beiden Endpunkte der `M^{(r)}_\lambda` Kanten eines maximalen Matchings in `G_2(S_{e_r, \lambda})`. Gestrichen werden insgesamt höchstens `2 \sum_{r=1}^3 \sum_\lambda M^{(r)}_\lambda \le 6 M_{\max}` Zeilen. Jedes Abstand-2-Paar in `S` unterscheidet sich in genau zwei Spalten, stimmt also auf mindestens einem der drei disjunkten Ankerpaare `e_1, e_2, e_3` überein und wird getroffen. Der Rest `K \subseteq S` ist somit ein Code mit Mindestabstand `\ge 3` und `|K| = (1 - \varepsilon)B \ge |S| - 6 M_{\max} > B - 6 M_{\max}`, also `\varepsilon \le 6 m_0` mit `m_0 := M_{\max}/B` (und `\varepsilon > 0` nach Satz S1).

**(1)** Ist `\varepsilon > 1 - \frac{c}{q - 1}`, so folgt `m_0 > \frac{1}{6} - \frac{c}{6(q-1)}`, also `(4 + c)m_0 \ge \frac{4 + c}{6}(1 - \frac{c}{q-1}) \ge \frac{2}{3} - \frac{c(4+c)}{6(q-1)}` (für `c \ge 2` sogar `> 1 - O(c^2/q)`). Sei daher `\varepsilon \le 1 - \frac{c}{q - 1}`, sodass `2(q - 1)(1 - \varepsilon) - (1 + \frac{1}{q})(\varepsilon + \frac{2}{q}) c \ge 2(q - 1)(1 - \varepsilon) - 2c \ge 0` für `q \ge 4`. Aus Satz S2 ([`LEMMA_Z_KD_NEON.md`](LEMMA_Z_KD_NEON.md), Korollar S2a) folgt mit `q(q+1)\varepsilon - 2(q-1) < q(q+1)\varepsilon`:
$$\frac{2 L(S)}{B} + c \ge \frac{\big(2(q - 1)(1 - \varepsilon) - 2c\big)^2}{(1 - \varepsilon) q(q + 1)\varepsilon} \ge \frac{4(1 - \varepsilon)}{\varepsilon}\left(1 - \frac{3}{q}\right) - \frac{8c}{\varepsilon q}.$$
Multiplikation mit `\varepsilon` beseitigt `\varepsilon` im Fehlerterm:
$$\varepsilon\left(4 + c + \frac{2 L(S)}{B}\right) \ge \varepsilon\left(4\left(1 - \frac{3}{q}\right) + c + \frac{2 L(S)}{B}\right) \ge 4 - \frac{12 + 8c}{q}.$$
Mit `6 m_0 \ge \varepsilon` folgt `(4 + c + 2 L(S)/B) m_0 \ge \frac{2}{3} - \frac{2 + \frac{4}{3} c}{q}`.

**(2)** Nach dem **unbedingten** Teil von Korollar S2c (`2 P_2(S) \le q J d`, also `A_S \le (c - 2)q + 2c + 2 + O(c/q)`, ohne Annahme an `m_F` oder `L(S)`) gilt für denselben Code `K \subseteq S`:
$$\varepsilon \ge \left(2 + \frac{4}{(c - 2) + \frac{2c + 3}{q}} - O\!\left(\frac{c}{q}\right)\right)\frac{1}{q}.$$
Mit `m_0 \ge \varepsilon / 6` und `2 + \frac{4}{c - 2} = \frac{2c}{c - 2}` folgt Behauptung (2). ∎

*(Bemerkung: Durch Partition von `[q+2]` in `\lfloor (q+2)/2 \rfloor` disjunkte Paare und Mittelung gelten (1) und (2) bis auf Faktor `1 + O(1/q)` auch für das Mittel `\bar{M}` über alle `\binom{q+2}{2}` Ankerpaare.)*

### Korollar 1a (Komplementarität von `L(S) = O(B)` und `(St)`)

1. **`L(S) = O(B)` und `(St)` sind auf einem Fensterarray komplementär, nicht äquivalent:**
   - Gilt `L(S) \le \lambda B`, so erzwingt Satz 1(1) `M_{\max} \ge \frac{2}{3(4 + C + 2\lambda)} B - O(CB/q)`, also eine Verletzung von `(St)` mit expliziter Konstante `\kappa = \Omega\!\left(\frac{1}{C(C + \lambda)}\right)`.
   - Gilt umgekehrt `(St)` in der asymptotischen Form `M(T) = o(q^2 c_T)` im Fenster (wie in Nr. 302), sodass in jedem Fensterarray `M_{\max} = o(B)` erzwungen ist, so muss jedes (hypothetische) Fensterarray **`L(S) = \omega(B)`** haben.
   - **Zusammen** implizieren `(St)` (bereits für festes `\kappa(C, \lambda)`) und `L(S) \le \lambda B` sofort **Lemma Z**.
2. **Struktureller Grund der Trennung:** In den Ankerschichten `S_{e,\lambda} \subseteq [q]^q` begrenzt `(St)` die **Matchingzahl** `M_\lambda = \nu(G_2(S_{e,\lambda}))` auf der Skala `o(q^2 c_\lambda)` (Summe `o(B)`), während `L(S)` den **Kantenüberschuss** über dem unvermeidlichen Sockel `(q - 1)B` misst:
   $$\frac{1}{\binom{q+2}{2}}\sum_e \sum_{\lambda \in [q]^2} 2 P_2(S_{e,\lambda}) = \frac{q(q-1)}{(q+2)(q+1)}\big((q - 1)B + (q^2 + q - 1)d + L(S)\big) \approx (q - 5 + c)B + L(S).$$
   Bei maximalem Grad `\Delta(G_2(S_\lambda)) \le \binom{q}{2}(q - 1) \approx q^3/2` sind kleines Matching (`o(B)`) und große Kantenmasse (`(q-1)B + \Theta(qB)`) graphentheoretisch vollständig verträglich (kleine Knotenüberdeckung `R = S \setminus K` aus Nabenzeilen). In einer isolierten Schicht `T \subseteq [q]^q` ist zudem `\sum_{x \notin T}(\mathrm{cov}_T(x) - 1) = -(q - 1)Q + (q^2 - q + 1)c_T` negativ (ein exaktes `OA(q^{q-2}; q-2, q, q)` hat `c_T = P_2(T) = 0`), sodass `L(S)` kein positives Schicht-Analogon besitzt.

### Korollar 1b (Verschärfung `(St_{1/q})` eliminiert `(FC₀)` und `L(S) = O(B)` vollständig)

Sei `C > 2` fest. Gilt die um Faktor `q` verschärfte Schichtaussage **`(St_{1/q})`**:
> Für jede geradeneinfache blockierende Schicht `T \subseteq [q]^q` mit `|T| = Q + c_T` im verbreiterten Fenster `1 \le c_T \le 3(C - 2) Q / q` gilt `M(T) \le \frac{1}{7(C - 2)}\, q c_T`,

so existiert für alle hinreichend großen `q \ge q_0(C)` **kein** geradeneinfaches blockierendes Fensterarray `S \subseteq [q]^{q+2}` mit `|S| \le B + C Q` — **Lemma Z folgt unbedingt ohne `(FC₀)` und ohne jede Schranke an `L(S)`**.

*Beweis.* Sei `|S| = B + c Q` mit `0 < c \le C`. Für `c \le 2` gilt `2 P_2(S) \le q J d = (q + 3 + 2/q)B`, also `L(S) \le 2 B + O(B/q)`, und Satz 1(1) gibt `M_{\max} \ge \frac{1}{15} B - O(B/q)`. Für `2 < c \le C` sei `e_r` das Ankerpaar mit `\sum_\lambda M^{(r)}_\lambda = M_{\max}` und `K := 3(C - 2)`. Zerlege die `q^2` Schichten `\lambda \in [q]^2` (mit `\sum_\lambda c_\lambda = c B / q^2`):
- `c_\lambda = 0`: `S_{e_r, \lambda}` ist ein exaktes `OA(q^{q-2}; q-2, q, q)` mit Mindestabstand `3`, also `M^{(r)}_\lambda = 0`.
- `1 \le c_\lambda \le K Q / q`: Nach `(St_{1/q})` ist `\sum M^{(r)}_\lambda \le \frac{1}{7(C - 2)} q \sum c_\lambda = \frac{c}{7(C - 2)}\frac{B}{q} \le \frac{c}{7(c - 2)}\frac{B}{q}`.
- `c_\lambda > K Q / q`: Nach Markov gibt es höchstens `d / (K Q / q) = c q / K` solche Schichten, jede mit trivialem `M^{(r)}_\lambda \le (Q + c_\lambda)/2`. Deren Summe ist höchstens `\frac{c q}{K}\cdot\frac{Q}{2} + \frac{d}{2} = \frac{c}{6(C - 2)}\frac{B}{q} + \frac{c}{2 q^2} B \le \frac{c}{6(c - 2)}\frac{B}{q} + \frac{C}{2 q^2} B`.

Addition ergibt `M_{\max} \le \left(\frac{13}{42}\frac{c}{c - 2} + \frac{C}{2 q}\right)\frac{B}{q}`, im Widerspruch zu Satz 1(2) (`\frac{14}{42}\frac{c}{c - 2}\frac{B}{q} - O_c(B/q^2)`) — und für `c \le 2` erst recht im Widerspruch zu `M_{\max} \ge \frac{1}{15} B`. ∎

*(Einordnung gegen Nr. 305, 307, 379: Das verbreiterte Fenster `c_T \le K Q / q` statt `K Q / q^2` ist unvermeidlich, damit schwere Schichten nicht allein `M_{\max} = \Theta(B/q)` tragen. Die Schwelle `M(T) = o(q c_T)` liegt exakt eine Stufe unter Nr. 307 Satz 4b (`M \le q c`, bei Zentrenabstand `\ge 4`) und entspricht für Lifts `T = \Lambda^{-1}(W)` aus Nr. 379 der Verschärfung `M_W = o(q)` statt `M_W = o(q^2)` in `(St_4)`.)*

---

## 3. Teil II (c): Zählprofile und volle `2×2`-SDP-Zeugen mit `L(S) = Θ(qB)`

Das Tiefmuldenprofil aus Nachtrag 243 scheiterte an Satz S2 (Korollar S2b) **ausschließlich**, weil es `m` minimal für `N14` wählte (`H_0 = O(B)`). Hebt man `m` an — ohne die Verlustfreiheit `cov ≤ 2` (`\Lambda_3 = 0`) oder `(V)` (`2 m \le q + 1`) zu verlassen —, so explodiert `L(S) = H_0` bis zur maximalen verlustfreien Größenordnung `\Theta(q B)`, und **alle** bekannten lokalen und 2-Punkt-spektralen Bilanzen bleiben zugleich erfüllt.

### Satz 2 (Loch-Tiefmuldenprofil mit `L(S) = H_0 = Θ(qB)`)

Seien `C > 4`, `\mu \in (2/C, 1/2]` und `m = \lfloor \mu q \rfloor` (also `2 m \le q` und `(V)` erfüllt). Im **Loch-Tiefmuldenprofil** (`P_{KR} = 0`, `cov \in \{0, 1, 2\}`, `\Lambda_3 = 0`; je Richtung `h = d/(m - 1)` schwere `K`-freie Flächen mit `m` Zeilen aus `R`; minimale Kreuzsättigung `\sigma` mit `a = 2mq - m^2 - q - 2\sigma m(q-m) \le (q-m)^2` Fremdecken in `W(F)`; Muldentiefe `u_p = (m(2q-m)+a)/q`) gilt:
$$L(S) = H_0 = m J d - (q - 1)B - (q^2 + q - 1)d = \left(\frac{C\mu}{2} - 1\right) q B + O_C(B) = \Theta(q B).$$
Für alle hinreichend großen `q` erfüllt dieses Profil **sämtliche 23 Bedingungen**:
- alle 21 Zähl- und Lokalbilanzen aus Nachtrag 240 & 243 (`(V)`, `m \le q`, Lemma 5a, `F2`, `N14`, exakte Lochbilanz, `(L)` mit `0 \le a \le (q-m)^2`, `(G)`, `(FE)`, `D \le t`, `u_p \le q`, Lochbedarf `\le |\mathrm{Hol}|`, Würfelbudget `U - 3 h u_p \ge 0`, `\bar{u} \ge 1`, `(Q)`, `t \le J`, `(P)`, globale Fremdecken- und `K`-Flächen-Schranken, Verletzung von `(KD)`),
- die gewichtete Landebilanz **`(L4)`/`(LSK)`** (`3 \sum_c u k = q J d u_p \ge (q - 1) J d m + q J d (m - 1) \iff u_p \ge 2m - 1 - m/q`, was für `m \le (q+1)/2` und `u_p = q` stets erfüllt ist),
- **und die gekoppelte Spektralschranke Satz S2** — sowohl für jedes feste `\varepsilon \in (0, 1/2)` als auch bis ins gesättigte Regime `\varepsilon = \beta / q` für jedes `\beta > 2 + \frac{4}{C\mu - 2}` (exakte Grenze aus Korollar S2c!).

Ebenso genügt im **Zwischenregime** `L(S) = H_0 = (1+\eta)\frac{2(1-\varepsilon)}{\varepsilon} B` bereits eine konstante Anhebung `m = \lceil \frac{2}{C}(q + \frac{2(1+\eta)(1-\varepsilon)}{\varepsilon}) \rceil`.

**Exakte rationale Nachprüfung (`fractions.Fraction`, alle 23 Bedingungen inkl. `(L4)` und Satz S2):**

| Regime | `q` | `C` | `\varepsilon` | `m` | `\sigma` | `u_p / q` | `H_0 / B` | `H_0 / (qB)` | `A_K A_S / A_{KS}^2` | Urteil |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Zwischen (`S2`-Rand) | 256 | 5 | `1/20` | 120 | 0,867 | 1,0000 | 43,51 | 0,1699 | 1,015 | 23/23 erfüllt |
| Zwischen (`S2`-Rand) | 1024 | 5 | `1/20` | 425 | 0,648 | 1,0000 | 37,61 | 0,0367 | 1,012 | 23/23 erfüllt |
| Zwischen (`S2`-Rand) | 4096 | 5 | `1/50` | 1678 | 0,626 | 1,0000 | 98,07 | 0,0239 | 1,001 | 23/23 erfüllt |
| Zwischen (`S2`-Rand) | 4096 | 8 | `1/100` | 1077 | 0,000 | 0,9132 | 208,15 | 0,0508 | 1,018 | 23/23 erfüllt |
| Zwischen (`S2`-Rand) | 4096 | 16 | `1/100` | 539 | 0,000 | 0,4915 | 204,15 | 0,0498 | 1,016 | 23/23 erfüllt |
| Maximal (`m = q/2`) | 256 | 5 | `1/20` | 128 | 0,992 | 1,0000 | 63,74 | 0,2490 | 1,461 | 23/23 erfüllt |
| Maximal (`m = q/2`) | 1024 | 5 | `1/50` | 512 | 0,998 | 1,0000 | 255,75 | 0,2498 | 2,374 | 23/23 erfüllt |
| Maximal (`m = q/2`) | 4096 | 5 | `1/200` | 2048 | 1,000 | 1,0000 | 1023,75 | 0,2499 | 2,326 | 23/23 erfüllt |
| Maximal (`m = q/2`) | 4096 | 8 | `1/500` | 2048 | 1,000 | 1,0000 | 4095,00 | 0,9998 | 3,101 | 23/23 erfüllt |
| Maximal (`m = q/2`) | 4096 | 16 | `1/1000` | 2048 | 1,000 | 1,0000 | 12285,00 | 2,9993 | 3,140 | 23/23 erfüllt |
| Gesättigt (`\varepsilon = 6/q`) | 4096 | 8 | `6/4096` | 2048 | 1,000 | 1,0000 | 4095,00 | 0,9998 | 2,002 | 23/23 erfüllt |
| Gesättigt (`\varepsilon = 12/q`) | 4096 | 5 | `12/4096` | 2048 | 1,000 | 1,0000 | 1023,75 | 0,2499 | 1,256 | 23/23 erfüllt |

### Satz 3 (Volle `2×2`-Krawtchouk-SDP-Zeugen bei `L(S) = Θ(qB)` bis `\varepsilon = Θ(1/q)`)

Seien `C > 2`, `\gamma \in (0, C - 2]` (bzw. `\gamma \in (0, (C - 4)/2]` für den verlustfreien Bereich `2 P_2 \le \frac{q+1}{2} J d`) und `\alpha \in (1/4, 1/3)` fest. Setzt man in der expliziten Familie `(M'_w)_{w=0}^{q+2}` aus Satz S3 ([`LEMMA_Z_KD_NEON.md`](LEMMA_Z_KD_NEON.md) §4) statt `A_S = (1+\eta)\frac{4(1-\varepsilon)}{\varepsilon}` den linearen Verlust **`A_S := \gamma q`** (also `L(S) = \frac{\gamma}{2} q B - O_C(B)`), so erfüllt `(M'_w)_{w=0}^{q+2}` für alle hinreichend großen `q` das **gesamte `2×2`-Hamming-Schema-SDP über alle `q + 3` Krawtchouk-Grade** (`M'_w \succeq 0`, `a_i^{KK}, a_i^{KR}, a_i^{RR} \ge 0` für alle `0 \le i \le q + 2`, `P_{KR} = 0`, und Verletzung von `(KD)`/`(KD*)`/F4c):

1. für **jedes** feste `\varepsilon \in (0, 1/6)` mit `\alpha < (1 - \varepsilon)/3` (ohne jede obere Einschränkung an `\gamma`), und
2. im **gesättigten Regime `\varepsilon = \beta / q`** für jedes feste `\beta > \max\!\left(2 + \frac{4}{\gamma},\; \frac{2 - 3\alpha}{3\alpha}(\gamma + 2),\; 34\right)`.

*Beweis.* Die exakten Gleichungen für `i = 0, 1, 2` gelten identisch zu Satz S3. Mit `\theta = \alpha/(1 - \varepsilon) < 1/3` ist `1 - 3\theta > 0`, sodass `e_q^S = (1 + \frac{1 - 3\theta}{2}\gamma)q + O(1) > q` sogar streng größer als in Satz S3 bleibt.
- **Fall (1), festes `\varepsilon \in (0, 1/6)`:** Es gilt `e_{q-1}^K e_{q-1}^S = \Theta(\varepsilon\gamma q^3) \gg \alpha^2 q^2 = x_{q-1}^2`, ebenso für `w = q + 2` und `w = q`; bei `w = q + 1` dominiert `\frac{3}{2}\theta\varepsilon(1-\varepsilon) q^4` die `O(\gamma q^3)`-Korrektur. Die Krawtchouk-Abschätzung `\frac{|K_i(w)|}{K_i(0)} \le \frac{34}{(q-1)^3}` (`3 \le i \le q + 2`) liefert `e_0^{RR} = \varepsilon^2 \gg O(\varepsilon / q)`.
- **Fall (2), `\varepsilon = \beta / q`:** Hier ist `A_K \sim (\beta - 2) q` und `A_S = \gamma q`, also `e_{q-1}^K e_{q-1}^S - x_{q-1}^2 \sim \alpha^2(\frac{(\beta - 2)\gamma}{4} - 1) q^2 > 0` genau für `\beta > 2 + 4/\gamma` (ebenso `w = q + 2`); `e_q^K e_q^S = \Theta(\beta q^2)` dominiert `x_q^2` für `\beta > 2 + 4/\gamma` (tatsächlich `e_q^K \sim (\frac{1 - 3\alpha}{2}\beta + 3\alpha)q` und `e_q^S \sim (1 + \frac{1 - 3\alpha}{2}\gamma)q`); und für `w = q + 1` liefert direkte Auswertung `e_{q+1}^K e_{q+1}^S - x_{q+1}^2 = \left(\frac{3}{2}\alpha\beta - (2 - 3\alpha) - (1 - \frac{3}{2}\alpha)\gamma\right) q^3 + O(q^2) > 0 \iff \beta > \frac{2 - 3\alpha}{3\alpha}(\gamma + 2)`. Für alle `3 \le i \le q + 2` gilt `e_0^{RR} = (\beta/q)^2 + O(q^{-3})` gegen `\sum_{w \ge 1} \frac{|K_i(w)|}{K_i(0)} e_w^R \le \frac{34 \beta q}{(q-1)^3}`, positiv ab `\beta > 34` (analog `KK, KR`). ∎

**Exakte rationale Nachprüfung über alle `q + 3` Krawtchouk-Grade (`\alpha = 3/10`, `P_{KR} = 0`):**

| `q` | `C` | `\varepsilon` | `\gamma` | `L(S)/(qB)` | gew. Defekt (`>` F4c) | `M'_w \succeq 0` & alle `q + 3` Krawtchouk |
|---:|---:|---:|---:|---:|---:|---|
| 256 | 5 | `1/20` | `1/2` | 0,2403 | 103,9 (`>` 68,8) | 259/259 exakt erfüllt |
| 512 | 5 | `1/50` | `1/2` | 0,2451 | 193,5 (`>` 145,7) | 515/515 exakt erfüllt |
| 512 | 5 | `12/512` | `1/2` | 0,2451 | 195,2 (`>` 145,7) | 515/515 exakt erfüllt |
| 512 | 8 | `6/512` | `2` | 0,9922 | 120,5 (`>` 88,5) | 515/515 exakt erfüllt |
| 512 | 5 | `7/512` | `3` | 1,4951 | 190,2 (`>` 145,7) | 515/515 exakt erfüllt |

**Mechanismus B (`H_0 = 0`, `L(S) = \Lambda_3 = \Theta(qB)`):** Lässt man verlustbehaftete Flächen mit `m_F > (q+1)/2` zu (bis `m_F = q`, wie in der letzten Zeile der Tabelle mit `\gamma = 3 = C - 2`), so entsteht `L(S) = \Lambda_3 = (\frac{C}{2} - 1) q B` ganz **ohne Kugellöcher** (`H_0 = 0`). Da `\Lambda_3 > 0` sowohl `(E″)` (dort `-\Lambda_3(F)` rechts) als auch `(L4)` (dort `+\sum (c-2)_+ E(x)` links) entspannt, genügt ein Beweis von `H_0 = O(B)` allein **nicht** für `L(S) = O(B)`.

---

## 4. Welche Zusatzinformation `L(S) ≫ B` töten müsste (3-Punkt-Trennung)

Das `2×2`-SDP (Satz 3) ist aus einem einfachen algebraischen Grund blind für `L(S) \gg B`: Es sieht nur quadratische Momente von `g = (I + A)1_S - \mathbf{1}`, und die quadratische Funktion `g(g - 1)` identifiziert `g = -1` (Kugellöcher `H_0`) mit `g = 2` (dreifache Überdeckung `\Lambda_3`).

### Satz 4 (Kubische 3-Punkt-Trennung und Geradenzwang für Kugellöcher)

Sei `S \subseteq [q]^{q+2}` geradeneinfach und blockierend.

1. **Exakte 3-Punkt-Trennung über 3-Eck-Sterne:** Sei `T_3^\star(S)` die Anzahl der ungeordneten Tripel `\{y_1, y_2, y_3\} \subseteq S` mit paarweisem Hamming-Abstand `2`, die **nicht** in einer gemeinsamen 2-Fläche liegen (äquivalent: `y_1, y_2, y_3` besitzen einen eindeutigen gemeinsamen Abstand-1-Nachbarn `x \notin S`, bilden also eine 3-Ecke in einem 3-Flach `G`). Mit `N_3(G) := |\{x \in G \setminus S : \mathrm{cov}_G(x) = 3\}|` gilt exakt:
   $$T_3^\star(S) = \sum_{x \notin S}\binom{\mathrm{cov}(x)}{3} = \sum_{\text{3-Flachs } G} N_3(G), \qquad \Lambda_3(S) \le T_3^\star(S) \le \frac{q + 2}{3}\Lambda_3(S).$$
   Insbesondere ist **Verlustfreiheit (`\Lambda_3 = 0`) eine reine 3-Punkt-Bedingung (`T_3^\star(S) = 0`)**, und das kubische Moment von `g` trennt `H_0` mit umgekehrtem Vorzeichen von `\mathrm{cov} \ge 4`:
   $$\sum_{x \notin S} g(x)(g(x) - 1)(g(x) - 2) = -6 H_0 + 6 \sum_{x \notin S}\binom{\mathrm{cov}(x) - 1}{3}.$$
2. **Punktweiser Geradenzwang an jedem Kugelloch:** Für jedes Kugelloch `x \in \mathrm{Hol}_0(S)` (`x \notin S`, `\mathrm{cov}_S(x) = 0`) und **jede** der `q + 2` Koordinatengeraden `L_i(x)` durch `x` gilt exakt:
   $$\sum_{z \in L_i(x) \setminus \{x\}} \big(\mathrm{cov}_S(z) - 1\big) = 2 + e(L_i(x)) \ge 2, \qquad \sum_{z \sim x}\big(\mathrm{cov}_S(z) - 1\big) = 2(q + 2) + 2 E(x) \ge 2(q + 2).$$
   Ist zusätzlich `S = K \sqcup R` (`d_{\min}(K) \ge 3`) mit `P_{KR} = 0` und `cov \le 2`, so trägt jedes Kugelloch `x \in \mathrm{Hol}_0(S)` mindestens `2(q + 2)` doppelt überdeckte Nachbarn in `X \subseteq \mathrm{Hol}(K)` (mindestens zwei auf jeder Koordinatengeraden `L_i(x)`) sowie `d_2(x, R) \ge q + 2` Abstand-2-Nachbarn in `R`.

*Beweis.* (1) Ein Tripel `\{y_1, y_2, y_3\} \subseteq S` mit paarweisem Abstand `2`, das nicht in einer 2-Fläche liegt, stimmt auf `q - 1` Koordinaten überein und ändert in den übrigen drei Koordinaten `{i, j, k}` genau ein gemeinsames Basiswort `x \notin S` in je einer Koordinate; `x` ist eindeutig und zählt in `\binom{\mathrm{cov}(x)}{3}` sowie in `N_3(G)` für das eindeutige 3-Flach `G` zu `{i, j, k}` durch `x`. Die Ungleichung folgt aus `\binom{r}{3} = \frac{r}{3}\binom{r-1}{2}` für `r \ge 3` (`r \le q + 2`), die kubische Identität punktweise aus `g(g-1)(g-2) = 0` für `g \in \{0, 1, 2\}` und `-6` für `g = -1`.

(2) Für `x \in \mathrm{Hol}_0(S)` trifft keine Gerade `L_i(x)` die Menge `S`. Die Geradenform `(G)` ([`LEMMA_Z_GROSSCODE_FABLE.md`](LEMMA_Z_GROSSCODE_FABLE.md) §1) ergibt `\sum_{z \in L_i(x)}(\mathrm{cov}_S(z) - 1) = 1 + e(L_i(x))`; Herausnehmen von `z = x` (Beitrag `-1`) liefert `\sum_{z \in L_i(x)\setminus\{x\}}(\mathrm{cov}_S(z) - 1) = 2 + e(L_i(x))`. Summierung über `i = 1, \dots, q + 2` gibt `2(q + 2) + 2 E(x)`. Mit `d_2(x, S) = J + E(x) \ge J` und `2 d_2(x, K) \le (q+2)(q-1)` folgt `d_2(x, R) \ge J - \frac{(q+2)(q-1)}{2} = q + 2`; bei `P_{KR} = 0` liegt jeder doppelt überdeckte Punkt `z \in X` in `\mathrm{Hol}(K)`. ∎

*(Exakte Kontrolle: Alle drei Identitäten aus Satz 4 wurden am vollen Raum für reale geradeneinfache Mengen in `[2]^4` (`|S| = 8` und `6`) sowie `[3]^5` (`|S| = 40`, `56` Kugellöcher) ohne Abweichung geprüft.)*

---

## 5. Synthese: Was `L(S) ≫ B` tatsächlich stoppen müsste — und eine High-Risk-Warnung

Aus den Sätzen 1–4 ergeben sich **drei konkrete Ansatzpunkte** jenseits aller bisherigen Bilanzen und jenseits des `2×2`-SDPs:

1. **Gegen Mechanismus A (`H_0 \gg B`, `\Lambda_3 = 0`, Loch-Tiefmuldenprofil):**
   - **Terwilliger-/3-Punkt-SDP für `(1_K, 1_R, 1_{\mathrm{Hol}_0})`:** Es muss gleichzeitig `T_3^\star(S) = 0`, die Booleschheit `1_{\mathrm{Hol}_0} \cdot (I + A)1_S = 0` und die Geradenkopplung `A 1_X \ge 2(q+2) 1_{\mathrm{Hol}_0}` (Satz 4(2)) erzwingen.
   - **5-Spalten-Kreuzungsstarrheit bei voller Sättigung (`\sigma \to 1`):** Anders als im Tiefmuldenprofil aus Nachtrag 243 (`\sigma \approx 0{,}58` bei `C = 5`, `\sigma = 0` bei `C = 8, 16`) treibt das maximale Loch-Tiefmuldenprofil (`m = q/2`, `H_0 = \Theta(q B)`) die schweren Flächen bei **jedem** `C > 4` in volle Sättigung (`\sigma = 1 - O(1/q)`, `u_p = q`, `a = (q - m)^2`). Jede einzelne Nicht-Kreuz-Zelle ist Fremdecke einer kreuzenden schweren Fläche, und fast jede Kreuzzelle trägt genau eine externe Landung. Der gerichtete Kreuzungsgraph schwerer Flächen im Vierer-/Fünferschnitt (Nachtrag 243 §9) steht hier unter maximaler Spannung.

2. **Gegen Mechanismus B (`\Lambda_3 \gg B`, `H_0 = 0`):**
   - Nach Satz 4(1) ist `\Lambda_3(S) = O_C(B)` eng an `T_3^\star(S) = \sum_G N_3(G)` gekoppelt. In einem einzelnen 3-Flach `G \cong [q]^3` ist `N_3(G) = 0` exakt das **Ruzsa–Szemerédi-`(6,3)`-Problem** (paarweise kantendisjunkte Dreiecke im dreiteiligen Graphen auf `[q] \sqcup [q] \sqcup [q]` ohne weitere Dreiecke): Nach dem Triangle Removal Lemma hat jedes 3-Flach mit `|S \cap G| \ge \alpha q^2` mindestens `\delta(\alpha) q^3` Punkte mit `\mathrm{cov}_G = 3`. Umgekehrt zeigt Satz 4(1): Gilt `L(S) \le \lambda B`, so existieren über **alle `\binom{q+2}{3}` Typen zusammen** höchstens `\frac{\lambda}{3\delta(\alpha)} Q` solche `\alpha`-schweren 3-Flachs. Um Mechanismus B zu töten, bräuchte man eine obere Schranke an `T_3^\star(S)` (insbesondere den Ausschluss von Flächen `m_F > (q+1)/2`, die nach `(FE)` zwangsläufig `\Lambda_3(F) = \Omega(q^2)` erzwingen).

3. **High-Risk-Warnung (offene Reduktion `L(S) = O_C(B) \iff \text{Lemma Z}` via `C_3`-Überlagerung):**
   - In Klasse `(L)` (ohne Geradeneinfachheit, vgl. Nr. 366) liefert das Aufsetzen einer Paritätshyperebene `A = \{x \in C_3 : \sum_{i=4}^{q+2} \sigma_i(x_i) \equiv s \pmod q\}` in einem 3-Kodimension-Teilwürfel `C_3 \cong [q]^{q-1}` (`|A| = Q`, `2 P_2(A) = \binom{q-1}{2}(q-1)Q \approx \frac{1}{2} q B`) sofort ein neues Array mit Zusatzkosten `+Q` und `2 P_2 \ge \frac{1}{2} q B`.
   - Versucht man dieselbe Chirurgie **geradeneinfach** auf einem hypothetischen Fensterarray `S_0` mit `L(S_0) \le \lambda B`, so gelingen drei von vier Teilen exakt:
     1. Externe Konflikte `D_1 = S_0 \cap (B_1(A) \setminus C_3)` löschen jeweils nur **einen** Punkt `\pi(z)` aus `A` (`\mathbb{E}[|D_1|] \le \frac{3}{q} Q`).
     2. Schlechte Punkte `D_0^{\mathrm{bad}} \subseteq D_0 = S_0 \cap C_3` (bei denen eine Richtung `i \in \{1,2,3\}` keinen einfach überdeckten Nachbarn `\mathrm{cov}_{S_0} = 1` bietet) haben Dichte `O(1/q)` in `D_0` (`\mathbb{E}[(q-1)|D_0^{\mathrm{bad}}|] \le \frac{6}{q} Q`) und können in `S_1` verbleiben.
     3. Für alle übrigen `z \in D_0^{\mathrm{good}} \setminus A` reparieren drei einfach überdeckte Nachbarn `w_r(z) = z + \delta_r e_r` (`r = 1, 2, 3`) **100 % aller Typ-(b)- und Typ-(c)-Flächen** konfliktfrei zu Kosten `\le 3 |D_0| \approx \frac{3}{q} Q`.
   - Die **einzige offene Hürde** ist die Bootstrap-Schließung der **Typ-(a)-Flächen** `F \subseteq C_3` (die leer werden, falls `F \cap A` ganz in den blockierten Punkten `M = (B_1(S_0 \setminus C_3) \cup B_1(D_0^{\mathrm{bad}})) \cap C_3` liegt, mit `\mathbb{E}[|M|] \le \frac{9}{q}|C_3|`). Lässt sich diese Schließung bei `\le \frac{1}{3}|D_0|` rückgeholten Zeilen stoppen, so folgt **`L(S) = O_C(B) \iff \text{Lemma Z}`** (und dann ist **(a)** so schwer wie Lemma Z selbst). Umgekehrt markiert gerade diese Typ-(a)-Rückkopplung den Grund, warum Geradeneinfachheit (anders als Klasse `(L)` in Nr. 366) bisher keine triviale Explosion von `L(S)` erzwingt.
