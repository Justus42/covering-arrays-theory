# Gebündelte unabhängige Gegenlese: Nr. 311–314 (`R3_TQ_GEGENLESE_311_314_GEMINI.md`)

- **Datum:** 20.12.2026
- **Prüfer:** Gemini 4 Helium (Reasoning: high)
- **Modellwechsel gegeben:** Ja. Nr. 311, 312, 314 stammen von Codex/Astra (GPT-Familie), Nr. 313 von ChatGPT/Dot (GPT-Familie).
- **Branch:** `gemini/gegenlese-311-314` (Basis `main` @ `761157e1126d52b81512965da213cad8d60e3e4e`)
- **Lesestand:**
  - `main` (`761157e1126d52b81512965da213cad8d60e3e4e`): enthält Nachtrag 118–119, Nr. 311–313.
  - Offener PR #554 (`claude/methodengrenze-abnahme` @ `880aad3bfd31d2c830fac0dc67f29ad5029b3358`, enthält #553 `ce647523f45aed4c4e4c1e8a3e2b87ce3fd73811`): Nachtrag 120, Nr. 314 (`R3_TQ_METHODENGRENZE_ASTRA.md`, `scripts/fernziel/methodengrenze_tq/`).
  - Nicht geändert: `docs/THEOREMS.md`, `docs/RUN_LOG.md`, `STATUS.md`, `verifiers/`.
- **Hinweis zur Auftragslage:** Da PR #553/#554 zum Zeitpunkt der Prüfung noch offen waren, wurden die Quelldateien zu Nr. 314 schreibgeschützt aus `refs/review/pr554` extrahiert und geprüft; der eigene Branch basiert sauber auf `main`.

---

## Teil 1 – Urteil

### Übersicht

| Nr. | Kurzbezeichnung | Autor (Familie) | Urteil | Korrekturen | Empfehlung Belegart | Geltungsbereich |
|---:|---|---|---|---|---|---|
| **314** | Methodengrenze `L_4` (`d/Q → 4`) | Codex/Astra (GPT) | **trägt mit Korrektur** (keine tragende Lücke) | K1–K4 | **B** (Beweis `d/Q = 4 + O(q^{-1/2})` in `L_4`), **B-r** (`witness.py` & Spaltenkontrollen) | Relaxation `L_4` (§1), alle hinreichend großen ganzen `q` (LP-Obergrenzen in §6 nur numerisch für `q = 4, 5, 6, 7`, nicht neu per HiGHS gelöst wegen K4) |
| **313** | Diagonale zwischen `q` und `2q − 2` | ChatGPT/Dot (GPT) | **trägt** (mit zwei redaktionellen Hinweisen) | K5–K6 | **B** (alle drei Schranken & Schwellenbeweise), **B-r** (`check.py` bytegleich) | (a) B2-Schranke: `q ≥ 3`, `q ≤ t ≤ 2q − 2`; (b) `g(q,t)`: `q ≥ 4`, `t ≥ q` (stärker als exaktes B2 ab `q ≥ 210` im gesamten Zwischenbereich); (c) `Δ(t) ≥ ½·q^{t−1}` ab `t ≥ ⌈11q/6⌉` (`q ≥ 1129`) bzw. `t ≥ ⌈15q/8⌉` (`q ≥ 283`), alle Arrays |
| **311** | Z-T über zwei gewählte Richtungen (Rang 7 und Teilfälle Rang 8) | Codex/Astra (GPT) | **trägt mit Korrektur** (keine tragende Lücke) | K7 | **B** (Satz (1), Rang 7 unbedingt, Rang 8 unter Punkt-/Momentenbedingung), **B-r** (`zt_rang8/check.py` bytegleich) | Periodische lineare Arrays mit Quotiententräger in einer Hyperebene, `d ≥ 6` (`r = d + 1`), hinreichend großes Primzahlpotenz-`q` (gleichmäßig in `d` für (1), in Rang 8 abhängig von festem `a > 0`); `L = q^{1/300}` |
| **312** | Ausreißerschranke in Rang 7 und 8 | Codex/Astra (GPT) | **trägt mit Korrektur** (keine tragende Lücke) | K8 | **B** (Satz inkl. (R), §1–§3), **B-r** (`outliers()` in `zt_rang8/check.py` bytegleich) | Wie Nr. 311 für `d ∈ {6, 7}` (`r ∈ {7, 8}`), festes `C > 0`, hinreichend großes Primzahlpotenz-`q`; Rang 8 zusätzlich unter `# {f : N(f) ≤ 16L} = O(Lq⁵)` für alle `1 ≤ L ≤ q^{1/300}` |

---

### 1. Nr. 314 – Methodengrenze (`L_4`)

**Quellen:** `docs/fernziel/R3_TQ_METHODENGRENZE_ASTRA.md`, `scripts/fernziel/methodengrenze_tq/` (aus PR #554 @ `880aad3`), Vergleich mit Nr. 283 ([`R3_TQ_STREIFEN_OHNE_SOLLPARTITION_DOT.md`](R3_TQ_STREIFEN_OHNE_SOLLPARTITION_DOT.md)).

#### Einzelprüfung der Pflichtfragen

1. **Ist `L_4` (§1) eine gültige Relaxation?** — **Ja (mit Präzisierung K2).**
   - **Schnitte:** Mittelung eines echten, duplikatfreien `CA(N; q, q+2, q)` über alle Spaltenpermutationen (`S_n`), Symbolpermutationen (`(q!)^n`) und Festwerte ergibt ein symmetrisches Wahrscheinlichkeitsmaß auf 0/1-Teilmengen von `[q]^4`, die jede 2-Fläche treffen. Einschränkung auf kleinere Schnitte (`≤ 3` freie Spalten) ist eindeutig und konsistent. Die Erwartungswerte der Projektionen auf `j ≤ 4` behaltene Spalten betragen `q^{4−j} · (N/V) = N/q^j`.
   - **Punkte & Ränder:** Die Definition der blinden Ecke im Text („Teilpermutation der Größe `2` bis `q − 1`, beide Werte von `w` unbenutzt“) gilt für *alle* echten Arrays (auch nicht geradeneinfache) und lässt sich im 3-Schnitt prüfen. Für 3 Ecken ist der induzierte einfache Markierungsgraph bis auf Achsenpermutation eindeutig durch die Kantenzahl `j ∈ {0, 1, 2, 3}` bestimmt (`K_3^c`, `K_2 ⊔ K_1`, `P_3`, `K_3`). Damit erfassen `A_C` (1 belegte Achse, 1 Kante) und `I_{j,C}` (0 belegte Achsen, `j = 1, 2, 3` Kanten) plus Subtraktion für 0 Kanten den vollen symmetrischen Dreier-Rand.
   - **Teilkern (1):** Für ein festes Ankerpaar `{u, v}` und ein echtes Array `S` bildet man einen größtmöglichen kollisionsfreien Teilkern `K ⊆ S` (Größe `B − h`) und ergänzt `K` auf eine Vertretermenge `R ⊆ S` mit genau einer Zeile pro altem Wort (`|R| = B`). Im Konfliktgraphen `G` auf `R` (gleiches Ankerlabel und alter Hammingabstand `1` oder `2`) ist `K` eine größte unabhängige Menge, also `h = τ(G)` (minimale Knotenüberdeckung) und `M = ν(G)` (maximales Matching). Daraus folgen `0 ≤ h ≤ B`, `M ≤ h ≤ 2M`, `2M ≤ B`. Jede Kante von `G` liegt in mindestens einer alten 2-Fläche (bei Abstand 2 eindeutig, bei Abstand 1 in `q − 1` wählbaren); wegen Knotendisjunktheit der Matchingkanten können in jeder alten 2-Fläche `F` höchstens `⌊|R ∩ F|/2⌋ ≤ ⌊m_F/2⌋` Kanten gebucht werden. Die roten Punktbedingungen (höchstens ein roter Punkt in jeder alten oder Anker-2-Fläche, Abstand `≥ 2`) sind für `K` erfüllt. `(q² − 1)h + 2q²d ≥ (q − 1)B` ist Nr. 283. *(K2: Reihenfolge der `S_n`-Mittelung vor Wahl von `K` explizit machen.)*
   - **Bilanzkontrolle:** Alle drei Punkte nachgerechnet:
     - `Σ_C I_{j,C} = Σ_w F_j`, `Σ_C A_C = Σ_w t e`, `Σ_C B_C = q Σ_w e` (jede Kante liegt in `n − 2 = q` Tripeln).
     - `Σ_C (k_C, Z_C, r_C, T_C) = (C(n,3)d, q Σ_F Z_F, C(n−1,2)R_1, Σ_{w∉S} C(t,3))`, `Σ_{w∉S} t = n(q−1)N − qR_1`, `Σ_{w∉S} C(t,2) = qJd − Σ_F Z_F`. Die einfache Schranke `q(J+n)d ≥ (q−1)B` folgt aus `C(t,2) ≥ t − 1`, `Z_F ≥ 0` (`a_F b_F − m_F ≤ q(m_F − 1)` für alle `m_F ≥ 1`), `R_1 ≤ nd` und `n(q−1)N − (V − N) = (q−1)B + (q²+q−1)d`.
     - `Σ_w (c − 1) = (1 + (q+2)(q−1))(B+d) − q²B = (q−1)B + (q²+q−1)d` und `Σ_w C(c,2) = qP_1 + 2P_2` (Abstand-1-Paare teilen eine Gerade mit `q` Zentren, Abstand-2-Paare ein Rechteck mit `2` Gegenecken).

2. **Sind die Ränder der Typen O, P, D, H konsistent?** — **Ja (mit Präzisierung K3).**
   - **O** (`OA(q²; 2, 4, q)`): Existenz für alle `q ≥ 7` (Bose–Shrikhande–Parker 1960; tatsächlich alle `q ∉ {2, 6}`). Größe `q²`, jede 2-Fläche size 1, Mindestabstand 3, alle Blind- und Besetzungszahlen 0.
   - **P** (`{(a,a,b,b)} ∪ {(a,b,a,b)}`): Größe `2q² − q`, Mindestabstand 2, geradeneinfach, jede 2-Fläche überdeckt. Im 3-Schnitt `(0,t,t) ∪ (t,0,t)`: 2 volle Ebenen (`x=0`, `y=0`), `q − 1` Zweier (`z = c ≠ 0`), Rest Größe 1. Blindzahlen: `A = I_2 = I_3 = 0`, `I_1 = (q−1)(q−2)² = s` (exakt). Besetzungsdichten: 2 Achsen `(2q(q−1) + 2(q−1))/(3q³) = 2(q−1)(q+1)/(3q³)`, 3 Achsen `(q−1)/q³` (nur `(0,0,t)`, `t ≠ 0`), 4 Achsen `0` (zwei erfüllte Gleichheiten aus verschiedenen Paarungen teilen eine Koordinate, decken also nur 3 Stellen).
   - **D** (O + symbolpermutierte Kopie minus Abstand `≤ 1`): Die Radien-1-Kugeln um O sind disjunkt (Mindestabstand 3), Größe `q²(1 + 4(q−1))`, also ist der erwartete Löschverlust exakt `4q − 3 = 1 + 4(q−1)`. Eine Permutation mit `k ≤ 4q − 3` gelöschten Punkten existiert. Abstand `≥ 2`, geradeneinfach, alle 2-Flächen Größe 1 oder 2. Besetzungsdichten: 2 Achsen `2(6q² − O(q))/(6q⁴) = (2 − O(1/q))/q²`; 3 und 4 Achsen **exakt 0** (nach Schubfachprinzip lägen zwei von drei Nachbarn in derselben Kopie, hätten aber Abstand 2 < 3).
   - **H** (`Σ x_i ≡ 0 mod q`): Größe `q³`, jede 2-Fläche voll, Blindzahlen 0, alle Besetzungsdichten `(q−1)/q` (jeder Außenpunkt hat alle 4 Achsen besetzt).
   - Unabhängig per reinem Python nachgezählt (`flat_stats` mit exakten Brüchen) für `q = 5, 7, 9, 11` (P, O, D) und `q = 5` (H): **alle Werte exakt**.

3. **Sind die Blindzahlen (2) für D richtig?** — **Ja (mit Präzisierung K3).**
   - In einem 3-Schnitt von D mit `k_C` gelöschten Kopiezeilen gilt `E[k_C] = k/q ≤ 4` und `0 ≤ k_C ≤ q`. Jede gelöschte Kopiezeile erzeugt genau 3 Einzelebenen, es bleiben `3q − 3k_C` Zweiterebenen.
   - Pro Zweiterebene liefert jede der beiden Transversalen `q − O(1)` bzw. `q − k_C − O(1)` Treffer (die 2 verbotenen Werte pro Querkoordinate streichen höchstens 4 — tatsächlich höchstens 3 — Zeilen pro Transversale; Doppel-Achstreffer sind durch Mindestabstand 2 ausgeschlossen).
   - Wegen `A_D ≤ 6q²` (trivial) und `(3q − 3k_C)(2q − k_C − 6) ≥ 6q² − 3q(3k_C + 6)` folgt **`A_D = 6q² + O(q)`** sogar im Worst-Case beliebiger Löschkonzentration (bzw. `E[k_C²] ≤ q E[k_C] ≤ 4q = O(q)`).
   - `I_1 + I_2 ≤ E[3k_C] · q² ≤ 12q² = O(q²)`. Die Zahl der Punkte mit mindestens einer besetzten Achse ist `≤ 3 · 2q · q = 6q²`, also `q³ − 18q² ≤ I_3 ≤ q³`, d. h. **`I_3 = q³ + O(q²)`**.
   - Für das explizite ungerade D in `witness.py` (`a = {(i,j,i+j,i+2j)}`, `b = a + (0,0,1,3)`): Determinanten der 6 Spaltenpaare sind `±1, 2` (für alle ungeraden `q` invertierbar), Mindestabstand `≥ 2` für alle ungeraden `q ≥ 5` (bei `q = 3` wäre `3 ≡ 0`), `A = 6q(q−3)`, `I_1 = I_2 = 0`, `I_3 = q³ − 6q² + 10q`. Für `q = 5, 7, 9, 11` exakt bestätigt (sowie Abstand `≥ 2` für `q = 15, 21`).

4. **Ist die Momentinversion mit `p_j ≥ 0` zulässig?** — **Ja (und der Markierungsgraph in §4 ist exakt).**
   - Die ersten 4 Binomialmomente `m_0, …, m_4` bestimmen eindeutig das gesamte symmetrische 4-Achsen-Bitgesetz der Außenpunkte (Inklusions-Exklusions-Inversion: `V_k = C(n,4)^{−1} Σ_{i=k}^4 (−1)^{i−k} C(i,k) C(n−i,4−i) m_i`).
   - `z = xr/((n − t_*)q²)` mit `t_* = r + 3` ergibt exakt `m_4/m_3 = ((n−3)/4)·(r/(n − t_* + r)) = r/4 = (t_* − 3)/4 = C(t_*,4)/C(t_*,3)`. Somit `C(t_*,4) p_{t_*} = m_4` exakt.
   - Asymptotik mit `r = ⌊√q⌋`, `a = 3 + 12/r`: `m_0 − m_1 = −1/q + O(q^{−2})`, `m_2 = a/(3q) + O(q^{−2})`, `m_3 = a/(6q) + O(q^{−3/2})`. Damit `p_{t_*} ~ 3q^{−5/2} > 0`, `p_2 ~ 1/q > 0`, `p_1 → 1 > 0`, und über `C(t_*−1,2)/C(t_*,3) = 3/t_*`:
     `p_0 = m_0 − m_1 + m_2 − (3/t_*) m_3 = (4/r − 3/(2r))/q + O(q^{−2}) = (5/2 + o(1))q^{−3/2} > 0`.
   - **Markierungsgraph (§4):** Auf `m = n − 1 = q + 1` leeren Achsen (alle bei `t = 1`) hat das Matching `⌊m/2⌋(m−2)` Tripel mit genau 1 Kante (`F_2 = F_3 = 0`), `K_{b,m−b}` (`b = ⌊m/2⌋`) genau `b(m−b)(m−2)/2` Tripel mit 2 Kanten (`F_1 = F_3 = 0`), und `K_m` genau `C(m,3)` Tripel mit 3 Kanten (`F_1 = F_2 = 0`). Die Gesamtmassen `U_1/F_1 ~ 1/q`, `U_2/F_2 = O(q^{−3})`, `U_3/F_3 ~ 1/q²` sind nichtnegativ und passen zusammen in `p_1 → 1`. Die Wahl von `y` erzwingt exakt `U_1 + 2U_2 + 3U_3 = (q−1)D_A`, was wegen `m − 2 = q − 1` genau die bedienten Markierungen `D_A` trifft. Die 0-Kanten-Tripel folgen durch Subtraktion, weil die 3-Achsen-Bitränder bereits durch die Momentinversion stimmen.

5. **Sind die Teilkern-Bedingungen (1) im Zeugen erfüllt (und ist die `q^4`-Rundung zulässig)?** — **Ja.**
   - Färbe auf O alle Punkte rot mit bedingter Wahrscheinlichkeit `2/[3(1 − x − y − z)]` (für große `q` nahe `2/3 ∈ (0,1)`), sonst keine; P, D, H bleiben farblos.
   - Da O ein `OA(q²; 2, 4, q)` ist, enthält jede 2-Fläche genau 1 roten Punkt und der Mindestabstand ist 3 (keine zwei roten Punkte in Abstand 1 oder in derselben 2-Fläche — egal ob alt, Anker oder gemischt). Die Färbung ist völlig `S_n`-symmetrisch, also für alle Ankerpaare und Einschränkungen konsistent.
   - Rote Punktmasse: `(2/3) · (1/q²) = (2/3)B/V = (B − B/3)/V`, also `h = B/3`.
   - Mit `M = B/4`: `0 ≤ B/3 ≤ B`, `B/4 ≤ B/3 ≤ B/2`, `B/2 ≤ B`.
   - `(q² − 1)(B/3) + 2q²d ≥ ((q² − 1)/3)B ≥ (q − 1)B` gilt für alle `q ≥ 2`.
   - Matchingkapazität: Allein Typ D trägt `C(q,2) · B · y(1 − O(1/q)) ~ (q²/2) · B · (1/q²) = B/2 > B/4 = M` (für große `q`).
   - **`q^4`-Rundung (§5):** Aufrunden von `d` auf ein Vielfaches von `q^4` skaliert `(x, y, z)` gemeinsam mit `α = d_rund/d = 1 + O(q^{6−q})`. Dadurch bleiben `y/x` und `z/x` (also beide exakten Verhältnisse in §§3–4) exakt erhalten, `N_rund/q^j ∈ ℤ` für alle `j ≤ 4`, alle Positivitäten und (1) bleiben erhalten (weil `α ≥ 1`).

6. **Gilt `d/Q → 4`?** — **Ja.**
   - `x = (3 + 12/r)/q²`, `y/x = 1/3 + O(1/q)`, `z = xr/((n − t_*)q²) ~ 3q^{−9/2}`.
   - `d/Q = q²[x(1 − 1/q) + y(1 − O(1/q)) + z(q − 1)] = 3 + 1 + O(q^{−1/2}) = 4 + O(q^{−1/2}) → 4`.
   - Eigene exakte `Fraction`-Nachrechnung bis `q = 100001`: `d/Q = 8.420183` (`q=11`), `7.445154` (`17`), `6.896357` (`31`), `5.522225` (`101`), `4.509477` (`1001`), `4.159379` (`10001`), `4.050572` (`100001`); `q^{1.5} p_0 → 2.5` (`2.495483` bei `q=100001`).

**Prüflauf:** `sha256sum -c SHA256SUMS` 3/3 OK; `witness.py` reproduziert die unteren 6 Zeilen von `output.txt` bytegleich. *(Siehe K4 zu `check.py`.)*

---

### 2. Nr. 313 – Diagonale zwischen `q` und `2q − 2`

**Quellen:** [`R3_DIAGONALE_ZWISCHENBEREICH_DOT.md`](R3_DIAGONALE_ZWISCHENBEREICH_DOT.md), [`scripts/fernziel/diagonale_zwischen/`](../../scripts/fernziel/diagonale_zwischen/), [`K3D_KOPPLUNG.md`](K3D_KOPPLUNG.md) §3.3 & §4.1, [`K3D_GEGENLESE_CLAUDE.md`](K3D_GEGENLESE_CLAUDE.md), [`R3_DIAGONALE.md`](R3_DIAGONALE.md) D1–D3.

#### Einzelprüfung der Pflichtfragen

1. **Ableitung `(t − q + 1)/(3q²)` aus B2 (§1):** — **Trägt vollständig.**
   - Für `u = t + 1` und `q ≤ t ≤ 2q − 2` (d. h. `q + 1 ≤ u ≤ 2q − 1`) ist der Nenner `D(u) = q C(u,2) + u − q` streng wachsend in `u`. Bei `u = 2q − 1` gilt `D(2q − 1) = (q − 1)(2q² − q + 1) = 2q³ − 3q² + 2q − 1 < 2q³` für alle `q ≥ 1`.
   - Für `q ≥ 3` gilt `q − 1 ≥ 2q/3`, somit `f_q(t) ≥ (2q/3)(u − q)/(2q³) = (t − q + 1)/(3q²)`.
   - Bei `t ~ αq` (`1 < α < 2`) liefert B2 `f_q(t) = (2(α−1)/α² − o(1))/q`, also `Δ(t) ≥ (2(α−1)/α² − o(1))q^{t−1}`.
   - Die ungerundete Maximierer-Identität `D(u) − (u−q)(2q²−q+1) = (q/2)(u − (2q−1))(u − 2q) ≥ 0` stimmt exakt.

2. **Gewichtung `W(k)` mit Konstante `104` (§2):** — **Trägt vollständig (redaktioneller Hinweis K5).**
   - In `K3D_KOPPLUNG.md` §3.3 sind die fünf erschöpfenden Fälle für `q ≥ 4`: Fall I (`1`), Fall II (`97`), Fall III (`104`, benötigt `H − 1 ≥ q/4`, d. h. `q ≥ 4`), Fall IV (`17`, benötigt `q ≥ 4`), Fall V (`61`, benötigt `q ≥ 4`). Das Maximum ist tatsächlich **`104`** (in `K3D_KOPPLUNG.md` Z. 282 ausdrücklich als „sogar `O_G ≤ 104 L_G`“ festgehalten; `K3D_GEGENLESE_CLAUDE.md` bestätigt alle fünf Konstanten).
   - Punktweise Abschätzung `W(k) = C(k,2)(1 + (n−k)/(104(n−2))) ≥ (105/104)(k−1)` für alle `n ≥ 3` und alle ganzen `0 ≤ k ≤ n`:
     - `k = 0`: `0 ≥ −105/104`;
     - `k = 1`: `0 = 0`;
     - `k = 2`: `1 · (1 + 1/104) = 105/104`;
     - `3 ≤ k ≤ n`: `W(k) ≥ C(k,2) = (k/2)(k−1) ≥ (3/2)(k−1) > (105/104)(k−1)`.

3. **Schranke `g(q, t)` (§2):** — **Trägt vollständig.**
   - Aus `Σ_w C(D(w),2)(n−D(w)) ≤ 104(n−2)(qJd − C)` folgt nach Division durch `104(n−2)` und Addition von `C`: `qJd ≥ Σ_w W(D(w)) ≥ (105/104)(T − V)`.
   - Mit `T ≥ n((q−1)B − d)` (D9) und `V = (q² − 1)B − d` ergibt sich `T − V ≥ (q−1)(n − q − 1)B − (n − 1)d`.
   - Auflösen nach `δ = d/B` liefert exakt `g(q, t) = 105(q−1)(n − q − 1)/(104qJ + 105(n−1))` (Nenner `> 0`).

4. **Endliche Schwellen und Vergleich mit exaktem B2 (§3):** — **Trägt vollständig (Hinweis K6).**
   - `g(q,t) ≥ 1/(2q) ⇔ P(q,n) = 210q(q−1)(n−q−1) − 52qn(n−1) − 105(n−1) ≥ 0`. Der Koeffizient von `n²` ist `−52q < 0`, also ist `P` konkav in `n`. Für `t = ⌈aq⌉` liegt `n = t + 2` in `[aq + 2, aq + 3)`, daher genügen beide Endpunkte. Die Entwicklung von `P(q, aq + b)` in `check.py` (Z. 26–27) wurde Glied für Glied nachgerechnet und stimmt exakt.
   - Die Übertragung auf alle `t ≥ ⌈aq⌉` (auch jenseits der oberen Nullstelle `≈ 2.216q` von `g(q,t) = 1/(2q)`) ist durch D1 (`δ_t ≥ δ_{t−1}`) korrekt gedeckt.
   - Asymptotik: `2·(105/104)·(α−1)/α² = 1/2 ⇔ 26α² − 105α + 105 = 0`, Diskriminante `105(105 − 104) = 105`, kleinere Wurzel `2(105 − √105)/104 ≈ 1.82217` (beide `11/6 ≈ 1.8333` und `15/8 = 1.875` liegen strikt darüber).
   - Vergleich mit linearem B2: `105[qC(n−1,2) + n − q − 1] − [104qC(n,2) + 105(n−1)] = qn(n − 211)/2` exakt nachgerechnet. Strikt positiv genau für `n > 211`, im gesamten Bereich `t ≥ q` also ab `q ≥ 210` (für `q = 209, t = 209` ist `n = 211` Gleichheit).
   - Vergleich mit exaktem B2: Mit `y = d/q − θ` (`θ ∈ [0,1)`), `r(s−r) ≤ (q−1)²/4` und linearem Anstieg `A = qj + u − q > qj` ist `d ≥ Bf_q(t) + q + (q−1)²/4 + 1` hinreichend für exaktes B2. Für `q ≥ 210` und `q ≤ t ≤ 2q − 2` sind die Nenner `< 2q³` und `< 210q³` und der Differenzzähler `≥ q(q−1)(q+2)/2 ≥ q³/2` (stärker als `q³/4`), somit `g − f_q(t) ≥ 1/(1680q³)` (sogar `1/(840q³)`), was `(q + (q−1)²/4 + 1)/q^q` ab `q = 210` um mehr als 470 Größenordnungen übertrifft.

**Prüflauf:** `sha256sum -c SHA256SUMS` 2/2 OK; `python3 check.py | diff -u out.txt -` leer (bytegleich).

---

### 3. Nr. 311 & Nr. 312 – Z-T über zwei gewählte Richtungen (Rang 7 und 8)

**Quellen:** [`R3_TQ_ZT_RANG8_CODEX.md`](R3_TQ_ZT_RANG8_CODEX.md), [`R3_TQ_ZT_AUSREISSER_CODEX.md`](R3_TQ_ZT_AUSREISSER_CODEX.md), [`scripts/fernziel/zt_rang8/check.py`](../../scripts/fernziel/zt_rang8/check.py).

#### 3a. Nr. 311 (`R3_TQ_ZT_RANG8_CODEX.md`)

- **§1 (Aussage & Rückübersetzung):** Korrekt. Für `d ≥ 6`, `n = q + 1` (alle Spalten außerhalb von `H`, d. h. `q + 1` normierte Spalten) oder `n = q + 2` (höchstens eine Spalte in `H`, also ebenfalls mindestens `q + 1` normierte Spalten) erzwingt das Schubfachprinzip `m(f) ≥ 1` für alle `f ∈ H^*`. Surjektivität von `Λ` sichert das Aufspannen von `H`. `C(q+2, 2) ≤ q²` gilt ab `q = 4`. Der Überschussquotient ist `s/(b/q²) = d_lang/(B/q²) = δ/R`. *(K7: In Z. 31 ist „Träger im Quotienten“ als `supp(W) ⊆ H` gemeint; bei Nullspalte oder gleichen normierten Spalten gilt `W = H`, was `δ = (q−1)q^{d−1} > LR` trivial erfüllt.)*
- **§2 (Spektrum & Klassen):** Alle Parseval-Identitäten und Schranken exakt nachgerechnet: `Σ X(f) ≥ q⁵R²/2`, `T_v ≤ q^{d−1}(q−1)δ ≤ Lq³R²`, `k ≥ q²/(2L)`, `m(0) = k > 4L`, Energie auf `m > 4L` höchstens `q⁵R²/4`, kleine Klassen (`Y < qR²/(256L)`) höchstens `(q/(q−1))·q⁵R²/16 ≤ q⁵R²/8`, verbleibend `≥ q⁵R²/8`. Nach Streichen schwacher Richtungen (`< q³R²/16`) verbleibt Inzidenzgewicht `≥ q⁵R²/16`, woraus mit `T_v ≤ Lq³R²` und `Y([f]) ≤ (q−1)δ² < qL²R²` exakt `g ≥ q²/(16L)` und `n_v ≥ q²/(16L²)` folgen.
- **§3 (Dreifache Auswahl — besonders geprüft):** **Vollständig sauber.**
  - `Y([f]) + δ² = q Σ_a h_a² ≤ q δ max_a h_a` (gilt auch über beliebigen Erweiterungskörpern `F_q`) liefert `max_a h_a ≥ R/(256L²)` und damit insbesondere `δ ≥ R/(256L²)` (sogar `δ ≥ R/16` aus `T_v`) sowie `E_v(M̄_f)/δ ≥ 1/(256L³) =: p`.
  - Die Menge `S_0 = {y ∈ H/v : α(y) ≥ p/2}` hat Masse `E_v(S_0) ≥ pδ/2`.
  - In den drei Auswahlschritten `i = 1, 2, 3` hat der bisherige Spann `V_{i−1} ⊂ v^⊥` Dimension `i − 1 ≤ 2`, enthält also höchstens `(q² − 1)/(q − 1) = q + 1` projektive Klassen. Da `pn_v/4 ≥ q²/(16384L⁵) ≫ q + 1` (`L = q^{1/300}`), liegt jedes `y ∈ Z_{i−1} ⊆ S_0` in mindestens `pn_v/4` noch zulässigen Hyperebenen; Mittelung hält jeweils Faktor `p/4`.
  - Nach drei Schritten ist `M = E_v(Z_3) ≥ (p/4)³ · (pδ/2) = p⁴δ/128 ≥ c L^{−14} R = β R`.
  - Für eine vierte unabhängige Normale `[f] ∉ V_3` ist `B̄_v ∩ M̄_f` in `H/v` ein affiner Raum der Kodimension 4 (Dimension `d − 5 ≥ 1` wegen `d ≥ 6`), also `E_v(Z_3 ∩ M̄_f) ≤ q^{d−5}(q−1) < q^{d−4} = R/q`. Da `R/q = o(L^{−17}R) = o(pM)`, müssen mindestens `pn_v/4 ≫ q²/L⁵` große Klassen in `V_3 = U_v^⊥` liegen. `|D ∩ U_v| ≤ 4L` folgt aus einer beliebigen solchen Klasse.
- **§4 (Inklusionsschranken (3) und (4) — besonders geprüft):** **Vollständig sauber.**
  - Hilfsrechnung (Cauchy–Schwarz): `I² ≤ M_0(I + n²b_0) ≤ M_0 I + I²/2 ⇒ n ≤ 2M_0/a_0` exakt.
  - **(3) Obere Inklusion (`U_v ⊂ T`, `codim T = 2`):** Alle Nebenklassen von `T` sind Vereinigungen von `v`-Geraden, also `F(C) ≥ 0` und `F(C_v) ≥ F(B_v) ≥ βR`. Höchstens `L/β` relevante Nebenklassen; deren Vereinigung hat Zählmaß `|W ∩ Ω| ≤ δ + (L/β)R ≤ (1 + 1/β)LR`. Verschiedene `B_v` schneiden sich in `≤ R/q` Punkten; `L/q = o(β³)` (braucht `L^{43} = o(q)`, erfüllt mit `43/300`). Das liefert `O(L/β²) = O(L^{29})` verschiedene `B_v`; multipliziert mit `|D ∩ U_v| ≤ 4L` folgt `≪ L^{30}`.
  - **(4) Untere Inklusion (`Q ⊂ U_v`, `codim Q = 5`):** `dim Q = d − 5 ≥ 1`, `dim Q^⊥ = 5`. Liegt ein `v_0 ∈ D ∩ Q`, liefert `T_{v_0} ≤ Lq³R²` die Schranke. Sonst `z = |D̄|` in `H/Q`: Für `z ≤ q^{3/2}` genügt `z · Lq³R² ≤ Lq^{9/2}R²`. Für `z > q^{3/2}` hat `m̄(f)` auf `Q^⊥` Mittel `z/q > q^{1/2} ≫ 8L` und Varianz `≤ z/q` (paarweise Unabhängigkeit verschiedener 1D-Richtungen); Tschebyschow gibt `≤ 4q⁶/z < 4q^{9/2}` Formen mit `m(f) ≤ 4L`. Mit `X(f) ≤ δ² ≤ L²R²` (gilt für alle `f ∈ H^*`, weil `h_a ≥ 0`!) folgt `Σ_{f∈Q^⊥, m≤4L} X(f) ≪ L²q^{9/2}R²`. Jedes gezählte `v` steuert `≫ q³R²/L⁶` bei, Mehrfachzählung höchstens `4L` ⇒ `≪ L⁹q^{3/2}`.
- **§5 (Adaptive Kreuzung und zweiter Einsatz von (5) — besonders geprüft):** **Vollständig sauber.**
  - Für `n ≫ q²/L^{61}` und beliebiges `w ∈ D` gilt `E_w(P_v) = F(B_v + w) ≥ F(B_v) ≥ βR` (auch für `v = w`). Cauchy–Schwarz auf `H/w` gibt `Σ_{v,v'} E_w(P_v ∩ P_{v'}) ≥ n²β²R/L`, also mindestens `n²β²/(2L²)` geordnete Paare mit Schnittmasse `≥ a_0 = β²R/(2L)`.
  - Kodimension `≥ 4` trägt `< R/q < a_0` (`L^{29} = o(q)`). Kodimension 2 erfordert `P_v = P_{v'}` (`U_{v'} ⊂ U_v + w = T`); nach (3) höchstens `O(nL^{30}) = o(n²β²/L²)` Paare (`n/L^{30} ≫ q²/L^{91} ≫ L^{30}`).
  - Für Kodimension 3 liefert die Hilfsrechnung (`M_0 = δ ≤ LR`, `b_0 = R/q`, `L/q = o(β⁴/L²)`, braucht `L^{59} = o(q)`) höchstens `O(L²/β²)` verschiedene Schnitte. Schubfachprinzip gibt einen Schnitt `S^*` in `≫ n²β⁴/L⁴` Paaren; Division durch `n` liefert `≫ n/L^{60}` verschiedene `v` mit `A ⊆ U_v + w`, also `dim(A ∩ U_v) ≥ (d − 3) − 1 = d − 4` (auch bei Paaren `(v, v)` mit `w ∈ U_v` korrekt).
  - **Zweiter Einsatz von (5):** Erstes `(5)` reduziert `n_0 = g ≫ q²/L` auf `n_1 ≫ q²/L^{61}` mit festem `A_1` (`codim 3`). Weil `D` den Raum `H` aufspannt, gibt es `w_2 ∈ D` mit `w_2 ⊄ A_1`. Zweites `(5)` liefert `A_2` mit `w_2 ⊂ A_2` (also zwingend `A_2 ≠ A_1`) und `n_2 ≫ q²/L^{121}`.
  - **Dualraum-Schluss:** `X_1 = A_1^⊥`, `X_2 = A_2^⊥`, `Y = U_v^⊥` sind 3-dimensional, `X_1 ≠ X_2`, und `E_i = X_i ∩ Y` haben Dimension `≥ 2`. Also `dim(E_1 ∩ E_2) ≥ 1`, damit `dim(X_1 ∩ X_2) ∈ {1, 2}`. Bei `dim = 1` ist `E_1 ≠ E_2`, also `Y = E_1 + E_2 ⊆ X_1 + X_2` (`dim 5`, ergibt (4)). Bei `dim = 2` ist entweder `E_1 ≠ E_2` (`Y ⊆ X_1 + X_2`, `dim 4 ≤ 5`, auf 5 ergänzen → (4)) oder `E_1 = E_2 = X_1 ∩ X_2` (`dim 2` → (3)). Widerspruch wegen `q²/L^{121} ≫ L⁹q^{3/2} + L^{30}` (`L^{130} = q^{13/30} = o(q^{1/2})`).
- **§6 (Anwendungen `d = 6, 7`):** Tschebyschow für `d = 6` (`≤ 8Lq⁵ < 16Lq⁵`) und viertes zentrales Moment für `d = 7` exakt nachvollzogen: Durch Addition einer gleichverteilten Konstanten wird `(c, f)` auf je 8 affin unabhängigen Punkten bijektiv auf i.i.d. Gleichverteilung abgebildet. Die vier überlebenden Graphentypen (4-fache Kante, 2 Doppelkanten, Dreieck + Doppelkante, 4-Kreis) geben exakt die abgedruckte Formel `O(q²)`; mit `EZ ≫ q` folgt `P(m ≤ 4L) = O(q^{−2})`, also `O(q⁵) < 16Lq⁵`.

#### 3b. Nr. 312 (`R3_TQ_ZT_AUSREISSER_CODEX.md`)

- **Reduktion auf (R):** `L = min(q^{1/300}, (R/(uθ))^{1/20})` erfüllt alle vier Bedingungen von (R). Wegen `a ≤ 1 + 2/q < d` gilt stets `θ ≥ 1/q`, also `u ≤ qR/L^{20}`.
- **§1 (Verluste am abgeschnittenen Spektrum — besonders geprüft):** **Vollständig sauber (Präzisierung K8).**
  - `G_v = E_v^+ − E_v^-` mit `E_v^- ∈ {0, 1}`, `Σ E_v^- ≤ u`, `0 ≤ E_v^+ ≤ q − 1`, `Σ E_v^+ ≤ δ` exakt.
  - `T_v ≤ A((q−1)δ + u) ≤ 2Lq³R²`, `Σ X ≥ q⁵R²/2`, `Σ NX ≤ 2Lq⁵R²` (mit `C(n,2) ≤ q²`), Energie auf `N ≤ 16L` mindestens `3q⁵R²/8`, `k ≥ q²/(4L)`.
  - Truncation `X' = min(X, 4L²R²)`: Auf `v^⊥` folgt aus `X > 4L²R²` wegen `|Ê_v^+| ≤ Σ E_v^+ ≤ δ ≤ LR` per Dreiecksungleichung `|Ê_v^-| ≥ |F̂| − LR > |F̂|/2`, also `X − X' ≤ X ≤ 4|Ê_v^-|²`. Summiert über `v ∈ D` und per Parseval auf `H/v`: `Σ (X − X') ≤ Σ m(X − X') ≤ 4kAu ≤ 4q⁵R²/L^{20} = o(q⁵R²)`.
  - Nach Streichen von Klassen mit `Y' < ηqR²/L` *(K8: in Rang 8 hängt `η` von der impliziten Konstante `C_1` in `O(Lq⁵)` ab, nicht absolut, was durch die Satzaussage gedeckt ist)* verbleibt Energie `≥ q⁵R²/8`.
  - Beim Streichen von Inzidenzen `(v, [f])` mit `Y_v^+ < Y'/4` gilt per Minkowski-Ungleichung in `ℓ²(F_q^×)`: `√Y' ≤ √Y ≤ √Y_v^+ + √Y_v^- ⇒ √Y_v^- > ½√Y' ⇒ Y' < 4Y_v^-`. Summiert über alle `(v, [f])` wieder höchstens `4kAu ≤ 4q⁵R²/L^{20} = o(q⁵R²)`.
  - Die positiven Maße `E_v^+` haben Masse `0 < δ_v^+ ≤ δ ≤ LR` und `Y_v^+ ≥ ηqR²/(4L)`. §3 funktioniert verbatim (mit `p' = η/(4L³)` und `β = c'L^{−14}`, wobei `c'` nur von `C_1` abhängt). Da `B_v/v` genau `q^{d−4} = R/q` Geraden enthält und `E_v^- ≤ 1`, gilt `F(B_v) = E_v^+(B_v/v) − E_v^-(B_v/v) ≥ βR − R/q`. In (4) stimmen alle Schranken mit `X' ≤ 4L²R²` und `16L`.
- **§2 (Ersatz (3R)):** Die Projektion `π_i(z,x) = x − zc_i` erzeugt `M_i ≥ 1_{W_0}` mit Masse `A + δ`, wobei jede `v`-Gerade (für `v = c_i − c_j`) genau einer Paarebenenklasse entspricht (`M_i(ℓ) ≥ 1`). Pro Endpunkt `i` gibt es höchstens `2L/β` Nebenklassen von `T` mit `(M_i − 1/q)(C) ≥ βR/2`, deren Vereinigung `|W_0 ∩ Ω_i| ≤ M_i(Ω_i) ≤ (1 + 2/β)LR` erfüllt. Summation über `≤ q + 2` Endpunkte liefert `≪ qL^{30}`. In §5 ist `qL^{30} = o(q²/L^{91})` (`q/L^{121} → ∞`), im dualen Schluss `qL^{30} = o(q²/L^{151})`.
- **§3 (Richtungswahl bei Löchern):** Die absteigende Dimensionsreduktion erzeugt `S` mit `|S| ≥ q^{1/d}` (`binom(|S|,2) ≫ 16L`, also `K ⊄ U_v`). Die Bedingungen für beide Fehlschlagereignisse sind korrekt (insbesondere ist `x = c` in `x − c ∈ A_1` enthalten). Im Fall `K ⊂ A_1` (zweiter Durchgang) wählen `c_1, c_2, c_3` eine Basis von `H/A_1`; versagen alle drei Tests, enthält `K + U_v` (`dim = d − 2`) den festen Raum `P = K + ⟨c_1−x_0, c_2−x_0, c_3−x_0⟩` der Dimension `dim K + 3 ≥ 4 ≥ d − 3` (hier geht `d ∈ {6, 7}` ein!). Ein fester `(d−3)`-Raum `A_2 ⊆ P` mit `c_1 − x_0 ∈ A_2` erfüllt `A_2 ≠ A_1` und `dim(U_v ∩ A_2) ≥ 2(d−3) − (d−2) = d − 4`, also durch (3R) und (4) nur `o(n')` Ausnahmen. Erwarteter Lochverlust pro bedientem `v` ist `≤ uθ ≤ R/L^{20} = o(βR)`; Markov + `F(B_v) ≥ βR − R/q` liefert `(T)` mit `βR/4` für einen festen Anteil.

**Prüflauf:** `python3 scripts/fernziel/zt_rang8/check.py` läuft ohne Fehler durch; Ausgabe-SHA-256 ist `9f313004f2868991bb5796c2e3c60c608205346afebe2c753ebc995a06b0c3ac` (bytegleich zu Nachtrag 118).

---

### Nummerierte Korrekturen und Präzisierungen

- **K1 (Nr. 314, §6 Tabelle — Zahlenfehler):** In der Tabelle zu `witness.py` stehen für `q^{3/2} p_0` die Werte `2,0681` (`q = 17`) und `2,4977` (`q = 10001`). Sowohl `scripts/fernziel/methodengrenze_tq/output.txt` als auch die eigene `Fraction`-Nachrechnung ergeben `2,068768` (`q = 17`) und `2,480116` (`q = 10001`). Alle Aussagen und Grenzwerte bleiben unberührt.
- **K2 (Nr. 314, §1 Teilkern — Präzisierung der Gültigkeit):** Für ein allgemeines (nicht `S_n`-symmetrisches) echtes Array `S` muss man vor Wahl von `K` gleichmäßig über alle Spaltenpermutationen `π ∈ S_n` (und Symbolpermutationen) mitteln und dann für ein festes Ankerpaar `{u, v}` den größten Teilkern `K(π(S), {u, v})` wählen. Nur so sind die unmarkierten Ränder für alle Ankerpaare identisch. Da alle Bedingungen in (1) linear in `(h, M, d, E⌊m_F/2⌋)` sind, bleiben sie unter Erwartungsbildung über `π` erhalten.
- **K3 (Nr. 314, §2 Gl. (2) & §6 — Präzisierung):** Im Beweis von `A_D = 6q² + O(q)` für allgemeines `D` sollte ausdrücklich vermerkt werden, dass der Kreuzterm `E[3k_C²]` wegen `k_C ≤ q` durch `3q·E[k_C] ≤ 12q = O(q)` beschränkt ist (oder einfach `A_D ≤ 6q²` und `A_D ≥ 6q² − 3q(3E[k_C] + 6)` verwendet wird). Zudem gilt die explizite `witness.py`-Konstruktion von `D` ab ungeradem `q ≥ 5` (bei `q = 3` ist `(0,0,1,3) ≡ (0,0,1,0)`, Abstand 1).
- **K4 (Nr. 314, Prüfumgebung — Dokumentation):** In dieser VM sind `numpy`/`scipy` nicht installiert, sodass der `HiGHS`-LP-Teil von `check.py` (`q = 4, 5, 6, 7`) hier nicht erneut ausgeführt wurde. `witness.py` und sämtliche kombinatorischen Spalten- und Formelnachweise wurden in reinem Python (`fractions.Fraction`) reproduziert und der LP-Aufbau in `check.py` Z. 97–126 algebraisch Zeile für Zeile bestätigt.
- **K5 (Nr. 313, Quellenverweis):** Der Verweis auf `K3D_GEGENLESE_CLAUDE.md §3.3` bezeichnet die Tabellenzeile `3.3` in `§1` der Gegenlese (die eigentliche Herleitung steht in `K3D_KOPPLUNG.md §3.3`). Inhaltlich stimmt die Konstante `104` exakt für `q ≥ 4`.
- **K6 (Nr. 313, §3 — Verschärfungshinweis):** Im exakten B2-Vergleich (`q ≥ 210`, `q ≤ t ≤ 2q − 2`) ist der Differenzzähler sogar `≥ q(q−1)(q+2)/2 ≥ q³/2` (nicht nur `q³/4`); die Differenz beträgt somit sogar `≥ 1/(840q³)`. Die Aussage `≥ 1/(1680q³)` stimmt erst recht.
- **K7 (Nr. 311, §1 Rückübersetzung — Präzisierung):** „Träger im Quotienten in einer Hyperebene `H`“ meint `supp(W) ⊆ H` (nicht die Spaltenvektoren); bei einer Nullspalte oder zwei gleichen normierten Spalten gilt `W = H`, was `δ = (q−1)q^{d−1} > LR` trivial erfüllt. Für `n = q + 1` ist die Bedingung „alle Spalten außerhalb von `H`“ wesentlich, damit `q + 1` normierte Spalten für das Schubfachprinzip bereitstehen.
- **K8 (Nr. 312, §1 — Präzisierung Konstantenabhängigkeit):** In Z. 58 heißt es „genügend kleine absolute Konstante `η > 0`“. In Rang 7 ist `η` absolut (`C_1 = 16`). In Rang 8 hängt `η = 1/(16C_1)` (und damit die Konstante `c'` in `β`) von der impliziten Konstante `C_1` in der Voraussetzung `# {f : N(f) ≤ 16L} = O(Lq⁵)` ab. Dies ist von der Satzaussage („Konstante darf von `C` und den festen Parametern der Spaltenbedingung abhängen“) vollständig gedeckt.

---

## Teil 2 – Was sich ergibt (höchstens drei Punkte, nur vermutet)

1. **Der konkrete Nr.-314-Zeuge steht in `L_5` vor einem echten Realisierungshindernis — ein *allgemeines* `L_5` ist damit aber noch nicht ausgeschlossen.** *(Vermutung)* In einem 5-Schnitt erzwingt schon eine einzige P-Scheibe (etwa `x_5 = 0`) in *allen* `4q` orthogonalen 4-Schnitten eine volle 2-Fläche der Größe `q` (nämlich `(a_0, a_0, b, b, 0)` für jedes `a_0` bzw. `(a, a, b_0, b_0, 0)` für jedes `b_0`). Beschränkt man die 4-Schnitte auf den Zeugen-Träger `{O, P, D, H}`, dürfen diese `4q` orthogonalen Schnitte nur P oder H sein: Hat nur eine Richtung eine P-Scheibe, ergibt das im 5-Schnitt höchstens `1/4` P-Anteil gegenüber `P ∪ H` (im Widerspruch zu `x ~ 3/q² ≫ z ~ 3q^{−9/2}`). Haben mindestens zwei Richtungen eine P-Scheibe, müssen sogar *alle* `5q` 4-Schnitte in `{P, H}` liegen; das bräuchte ein 5D-Analogon des Matching-Paars P (was für ungerades `5` nicht einfach als Paar-Produkt entsteht), wäre aber eine konkrete endliche Ausschlussfrage. In einem *unbeschränkten* `L_5` könnte ein fünfter Schnitttyp (O plus eine einzelne volle 2-Fläche, Überschuss nur `q − 1`) dieses Hindernis möglicherweise lokal auffangen.

2. **Die naheliegendste Kopplung in `L_5` ist die orthogonale Kopplung voller 2-Flächen kombiniert mit konsistenten Teilkern-Konflikten auf vier alten Spalten.** *(Vermutung)* Das reine Aufblasen von `L_4` auf fünf Spalten ohne Strukturkopplung dürfte erst dann über die Konstante `4` hinauskommen, wenn zwei Mechanismen gleichzeitig greifen: (a) die Ausbreitung von `m_F = q`-Flächen aus P-artigen Schnitten auf ihre `q − 2` orthogonalen 4-Schnitte (und die zugehörige 4-Achsen-Koppelung der blinden Ecken, weil D dort `K_4` erzeugt, P dagegen nur ein Matching); (b) eine echte Kopplung der Teilkern-Matchingpartner (statt des skalaren Kontos `M` in (1)) über sich schneidende alte 2-Flächen hinweg, da der Nr.-314-Zeuge sein ganzes Matchingbudget `B/2` aus unkorrelierten Typ-D-Schnitten bezieht.

3. **Selbst eine wirksame `L_5`-Kopplung verschiebt vermutlich zunächst nur die Konstante — für Lemma Z bräuchte man wachsende Tiefe oder globale Projektion.** *(Vermutung)* Ähnlich wie der Übergang von Nr. 226 (`3`) zu Nr. 314 (`4`) ist zu befürchten, dass feste Relaxationen `L_r` mit kleinem `r` nur konstante Verbesserungen von `d/Q` liefern, solange keine Eigenschaft die globale Realisierbarkeit auf allen `q + 2` Spalten nutzt (analog zur globalen Projektion `π_i` in Nr. 312 §2, die dort `(3R)` erzwingt). Umgekehrt ist genau diese Gegenüberstellung — **feste Schnittbreite `L_4` (Nr. 314) vs. globale Spaltenprojektion (Nr. 312)** — ein nützlicher Kompass für künftige Versuche bei Lemma Z.
