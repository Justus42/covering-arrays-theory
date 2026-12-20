# Unabhängige Gegenlese von Nr. 302 (Naben-Dichotomie und Reduktion R′)

**Datum:** 20.12.2026  
**Prüfer:** Gemini (Gemini 4 Helium, Reasoning: high)  
**Branch:** `gemini/gegenlese-302`  
**Umfang:** Nr. 302 (Claude Code / Fable, Belegart C): [`claude/R3_TQ_NABEN_DICHOTOMIE_FABLE.md`](claude/R3_TQ_NABEN_DICHOTOMIE_FABLE.md), Zusammenfassung in [`R3_TQ_ABNAHME_2_CLAUDE.md`](R3_TQ_ABNAHME_2_CLAUDE.md) Nachtrag 106 (Z. 1065–1083) und Prüfer [`scripts/fernziel/naben_dichotomie/`](../../scripts/fernziel/naben_dichotomie/).  
**Integrität `verifiers/`:** `sha256sum -c verifiers/SHA256SUMS` 3/3 OK, `git diff main -- verifiers/` leer (`verifiers/ca_verify` lokal nicht kompiliert; reine Theorie-Gegenlese).  
**Nicht geändert:** `docs/THEOREMS.md`, `docs/RUN_LOG.md`, `STATUS.md`, `verifiers/` sowie die bestehenden Prüferskripte.

---

## Teil 1 – Urteil

### Übersicht und Empfehlung zur Belegart

Keine der zentralen Aussagen in §§2–4 enthält eine tragende Beweislücke. Alle Konstanten und Rechenschritte stimmen. Es ergeben sich sieben Präzisierungen bzw. Randfall-Korrekturen (**K1–K7**); keine davon kippt einen Satz. Die Skizzen in §5 (Nebenklassen-Schnitte, Kegel im Korang 5) waren nicht Gegenstand einer Vollprüfung und bleiben **Skizze / C**.

| Aussage | Fundstelle | Urteil | Belegart (Empfehlung) | Geltungsbereich |
|---|---|---|---|---|
| Satz 1 (Paarbilanz, Geradenidentität) | §2, Z. 35–41 | **trägt** (bekannt) | **B** (Bestätigung) | Identitäten: jede duplikatfreie Menge `S ⊆ [q]^{q+2}`, `q ≥ 2`; `n₂ ≥ (q−1)B/2`: zusätzlich geradeneinfach |
| §2 Satz 2 (Schweranteil in alten Richtungen, Schwelle `m₀ = (q−4)/C`) | §2, Z. 43–51; §0 Z. 13; Nachtrag 106 Z. 1070 | **trägt** (**K1**) | **B** | geradeneinfach, `q ≥ 5` (automatisch `C = d/Q > 0`; vgl. **K1** zu `m₀ < 1`) |
| §3 Satz 3 (Naben-Dichotomie, `α(G)`, Matching) | §3, Z. 57–69; §0 Z. 14; Nachtrag 106 Z. 1071 | **trägt mit Korrektur** (**K2**) | **B** (mit explizitem `t ≥ 1`) | geradeneinfach, `q ≥ 5`, **`t ≥ 1`**, `t ≤ (q−4)/(4C)`, Ankerpaar aus Satz 2 (leer wahr für `q < 4C + 4`, insbesondere alle `q ≤ 10`) |
| §3 „Die andere Seite“ (Zahl der Naben) | §3, Z. 71 | **trägt mit Korrektur** (**K3**) | **B** (mit `C = o(q)` bzw. Schranke `(2/3+o(1))C²B/t`) | geradeneinfach, `m₀ > 1` (d. h. `C < q − 4`); Faktor `(1 + o(1))` nur für **`C = o(q)`**; `O_{C,ε}(B/q)` für `t ≥ εq` |
| §4 Korollar 4 (Schichtzählung, Fensterlage) | §4, Z. 77–83; §0 Z. 15; Nachtrag 106 Z. 1072 | **trägt** (**K4**) | **B** | wie Satz 3 (`t ≥ 1`, `t`-nabenarm), zusätzlich `q ≥ 20` (K2-Fenster für `t ≤ q/20`; leer wahr für `q < 4C + 4`) |
| §4 Korollar 5 (Reduktion R′) | §4, Z. 85–91; §0 Z. 16; Nachtrag 106 Z. 1073 | **trägt mit Korrektur** (**K5**) | **B** als Implikation (Voraussetzungen offen) | geradeneinfach, festes `C₀ > 0`, festes `t ≥ 1`, `q ≥ max(20, 4C₀t + 4)`; in `(St)` **`1 ≤ c ≤ KQ/q²`** (bzw. `μQ/q² ≤ c`) |
| §4 Anschluss an Nr. 299 (4) | §4, Z. 93–97; §0 Z. 16; Nachtrag 106 Z. 1073 | **trägt mit Korrektur** (**K6**) | **B** als Implikation; Bemerkung zu Nr. 301 korrigieren | `0 ≤ κ′ < κ − 2/q²` (also `q > √(2/κ)`), `c ≥ 1`, duplikatfreie Schicht `S` |
| Prüfer `scripts/fernziel/naben_dichotomie/` | `check.py`, `out.txt`, `SHA256SUMS` | **trägt** (**K7**) | Repro OK (Identitätentest, kein Asymptotiktest) | 4 kleine Arrays (`m₀ ≤ 0,111 < 1`) |

**Empfehlung insgesamt:** Hochstufung von **Nr. 302** (Sätze 2–3, „Die andere Seite“, Korollare 4–5 und Implikation aus Nr. 299 (4)) auf **B** nach Übernahme von **K1–K6** (insbesondere `t ≥ 1` in Satz 3, `C = o(q)` in „Die andere Seite“, `c ≥ 1` und Quantor in `(St)` sowie die Korrektur der zu pauschalen Nr.-301-Bemerkung in §4 Z. 97). Die beiden Skizzen in §5 bleiben auf **C / Skizze**, ebenso die Vermutungen zu Nabenarmut und `(St)`.

---

### Nummerierte Korrekturen und Präzisierungen (K1–K7)

- **K1 (§2 Satz 2 Z. 43–51; §0 Z. 13 — Präzisierung, nicht tragend):**  
  Die Schwelle `m₀ = (q−4)/C` setzt implizit `C = d/Q > 0` voraus. Das folgt unmittelbar aus Satz 1 für jedes geradeneinfache `CA(B+d; q, q+2, q)` mit `q ≥ 2` (`d = 0` ergäbe `m_F = 1` überall und damit `n₁ = n₂ = 0 < (q−1)B/2`). Aus `2n₂ ≤ qJd` und Satz 1 folgt sogar `C ≥ (q−1)q²/(qJ − q² − q + 1)`, also `C ≥ 1,316` für `q ≥ 5`.  
  Dadurch ist bei `C > q − 4` (für `q = 5` stets!) `m₀ < 1`, sodass `m_F > m₀` in Z. 45 wörtlich auch Einpunktflächen (`m_F = 1`) zählt, während der Beweis in Z. 47 nur `2 ≤ m_F ≤ m₀` als leicht bezeichnet. Beide Lesarten sind richtig (mit `m_F ≥ 2` sogar schärfer, weil `m_F = 1` null Paare beiträgt); `check.py` Z. 146 filtert entsprechend `m >= 2 and m > m0`. In Satz 3 gilt `m₀ ≥ 4t ≥ 4`, dort tritt der Fall nicht auf.

- **K2 (§3 Satz 3 Z. 59–69; §0 Z. 14; Nachtrag 106 Z. 1071 — fehlende Voraussetzung `t ≥ 1` & Leerheitsbereich):**  
  Die Bedingung **`t ≥ 1`** (in Z. 57 bei der Definition der `t`-Nabe genannt) fehlt in der Aussage von Satz 3 (Z. 59), in §0 Z. 14 und in Nachtrag 106 Z. 1071. Für `t ≤ 0` scheitert die Division durch `t` bzw. kehrt sich die Ungleichung um; für `0 < t < 1` wäre Satz 3 leer wahr (jede Zeile in `𝓕_h` hätte `t(p) ≥ 1 > t`). Außerdem sollte in Satz 3 ausdrücklich auf *das* Ankerpaar aus Satz 2 verwiesen werden.  
  **Sprachlich in Z. 65:** Ein *inklusionsmaximales* Matching genügt bereits (seine Endpunkte sind eine Knotenüberdeckung); das Kardinalitätsmaximum erfüllt es erst recht.  
  **Leerheitsbereich:** `1 ≤ t ≤ (q−4)/(4C)` verlangt `q ≥ 4C + 4`. Mit der Satz-1-Untergrenze für `C` gilt `(q−4)/(4C) < 1` für alle `q ≤ 10` (`q = 5`: `≤ 0,190`; `q = 10`: `≤ 0,918`; `q = 11`: `≤ 1,051`). Satz 3 und Korollar 4 sind damit für `q ≤ 10` leer wahr.

- **K3 (§3 „Die andere Seite“ Z. 71 — fehlende Wachstumsbedingung an `C` und ungenauer Inzidenzanteil):**  
  Aus `|H| · t(m₀ − 1) < 2n₂^alt ≤ q · C(q,2) · d` folgt exakt
  `|H| < [C²B / (2t)] · (q − 1) / (q − 4 − C)`.
  Das setzt erstens **`m₀ > 1`** (d. h. `C < q − 4`) voraus und liefert den Faktor **`(1 + o(1))`** zweitens nur für **`C = o(q)`** (etwa festes `C` im Fenster, nicht für beliebiges `C` wie in Satz 2). Allein unter den Voraussetzungen von Satz 3 (`m₀ ≥ 4t ≥ 4`) ergibt sich nur `(q−1)/(q−4−C) ≤ (4/3)(q−1)/(q−4)`, also `|H| ≤ (2/3 + o(1))·C²B/t`.  
  Entsprechend ist „Für `t ≥ εq` sind das `O(B/q)` Zeilen“ als `O_{C,ε}(B/q)` bei `C = o(q)` zu lesen (und nur für `ε < 1/(4C)` mit der Obergrenze `t ≤ (q−4)/(4C)` aus Satz 3 verträglich).  
  Zudem ist „mindestens ein Viertel aller schweren Inzidenzen“ zwar wahr, aber **untertrieben/schief**: Ist `S` nicht `t`-nabenarm, tragen die `t`-Naben nach Definition sogar **mehr als die Hälfte** (`> I_h/2`) aller schweren Inzidenzen `I_h` — und *absolut* `> (1 − 4/q)B/4`.

- **K4 (§4 Korollar 4 Z. 77–83; §0 Z. 15; Nachtrag 106 Z. 1072 — Präzisierung, nicht tragend):**  
  Alle Konstanten stimmen exakt. Im Beweis Z. 81 wird stillschweigend `c_λ ≥ 0` benutzt (folgt sofort aus vollständiger 2-Deckung jeder Schicht). Die Zwischenungleichung `μq² ≥ 2C` gilt bereits ab `q ≥ 8` (für `q ≥ 20` sogar `μq² ≥ 5C`). In Z. 83 ist „konstanter Faktor `1600Ct²`“ nur bei festem `C` und `t` zu verstehen.

- **K5 (§4 Korollar 5 Z. 85–91; §0 Z. 16; Nachtrag 106 Z. 1073 — Randfall `c = 0`, Quantor und Auslassung in §0):**  
  **(a)** In `(St)` („Jede Schicht … mit `c ≤ KQ/q²` hat `M < κq²c`“) ist `c = 0` wörtlich **falsch** (`0 < 0`). Es muss **`1 ≤ c ≤ KQ/q²`** heißen (oder gleich mit der Untergrenze aus Korollar 4 **`μQ/q² ≤ c ≤ KQ/q²`**, vgl. Teil 2 Punkt 1). Ferner sollte `(St)` ausdrücklich duplikatfreie bzw. geradeneinfache Schichten nennen.  
  **(b)** Im zweiten Satz von Korollar 5 (Z. 89) bedeutet „sind Fensterarrays stets `t(C₀)`-nabenarm“ präzise: für jedes feste `C₀ > 0` gibt es ein **von `q` unabhängiges** `t(C₀) ≥ 1`, sodass für alle großen `q` jedes geradeneinfache Array mit `d ≤ C₀Q` bezüglich **des** Ankerpaars aus Satz 2 `t(C₀)`-nabenarm ist. (Wächst `t(C₀)` mit `q`, muss `(St)` auch für entsprechend `q`-abhängige `(K, κ)` gelten.)  
  **(c)** In der Kurzfassung §0 Z. 16 fehlt neben `B ≤ κ′qc` die zweite Bedingung `Σ p_ij ≤ κ′q²c/2` (samt `0 ≤ κ′ < κ − 2/q²`); in §4 Z. 95 und Nachtrag 106 Z. 1073 steht sie korrekt.

- **K6 (§4 „Anschluss an Nr. 299“ Z. 93–97; Nachtrag 106 Z. 1073 — zu pauschale Aussage zu Nr. 301 & Bedingung an `κ′`):**  
  Die Herleitung aus Nr. 299 (4) stimmt exakt, mit den impliziten Bedingungen `0 ≤ κ′ < κ − 2/q²` (also `q > √(2/κ)`) und `c ≥ 1`.  
  **Korrektur in Z. 97 (übernommen in Nachtrag 106 Z. 1073):** *„Die Beispiele aus Nr. 301 haben `B ~ c`, also `B/(qc) → 0`, und erfüllen die neue Bedingung.“* Das prüft nur **`B ≤ κ′qc`**, nicht **`Σ p_ij ≤ κ′q²c/2`**.  
  - Am unteren Rand ([`Nr. 301`](R3_TQ_BTERM_ASYMPTOTISCH_ASTRA.md) §3, `m = Q/q⁴`, `p ≈ 1/q⁴`) gilt auch `Σ p_ij = o(q²c)`.  
  - Für die **kanonische Kernwahl** `E = {N_k y : y ∈ D, k ≠ a}` aus Nr. 301 §2 mit typisch/zufällig gewähltem `D` der Dichte `p ≈ K/q³` (`c ≈ KQ/q²`, also genau im R′-Fenster!) und erst recht bei `p ≈ K/q²` (`c ≈ KQ/q`, Nr. 301 §4) wird die zweite Bedingung **`Σ p_ij ≤ κ′q²c/2`** dagegen für kleines `κ′` **verletzt**: Zu festem `y₁ ∈ D`, `{i, j} ⊂ U` und `k ∈ U \ {i, j}` (`q − 4` Wahlen) gibt es für jedes `l ∈ U \ {i, j, k}` (`q − 5` Wahlen) in `P = OA(q^{q−2}; q, q, q−2)` mindestens `q² − 4q` Wörter `y₂ ∈ P`, die außerhalb `{a, b, i, j, k, l}` mit `y₁` übereinstimmen, auf `a, b, i, j` von `y₁` abweichen und `(y₂)_k = π_k((y₁)_k)` sowie `(y₂)_l = π_l⁻¹((y₁)_l)` erfüllen (für verschiedene `l` paarweise disjunkt, zusammen `≥ (q−5)(q²−4q) = (1−o(1))q³` Kandidaten; analog für `Δ(y₁,y₂) = {a,b,i,j}` bei `p ≈ K/q²` mit `q − 2` verschiedenen Projektionen). Für `u = N_k y₁, v = N_l y₂ ∈ E` gilt dann `Δ(π_{ij}u, π_{ij}v) = {a, b}`; die Wahrscheinlichkeit mindestens eines Treffers liegt bei `1 − e^{−K} − o(1)` (und Projektionskollisionen `π_{ij}(N_k y₁) = π_{ij}(N_{k′} y₁′)` treten je `(y₁, i, j, k)` höchstens `q − 2` Mal in `P` auf, also mit Wahrscheinlichkeit `O(K/q²) = o(1)`). Folglich liegt `E[Σ p_ij]` bei `(1 − e^{−K} − o(1))·C(q−2,2)·c`. Für `K = 80C₀t ≥ 80` ist `1 − e^{−K} ≈ 1`, weit über `κ′ < 1/(3200C₀t²)`. Ob eine *andere* Wahl von `E, a, b` beide Bedingungen in Nr. 301 erfüllt, bleibt offen. (An `Nr. 301` selbst ändert das nichts; dort war `M ≤ τ ≤ qm = o(qc)`.)

- **K7 (`scripts/fernziel/naben_dichotomie/check.py` Z. 45–46, Z. 187 — Doku-Mängel im Prüfer, nicht tragend):**  
  Der Docstring von `greedy_matching` (Z. 45–46) kündigt einen „Verbesserungsdurchgang ueber freie Knoten“ an, der nicht implementiert ist. Der eine Durchlauf über nach Größe sortierte Cliquen liefert aber bereits ein inklusionsmaximales Matching der Cliquenvereinigung (in jeder Clique bleibt höchstens ein ungenutzter Knoten), sodass `assert 4 * s[6] >= s[2] - s[3]` (Z. 192) mathematisch garantiert ist. In Z. 187 fehlt im Ausgabetext eine öffnende Klammer: `Nr. 283: (q-1)B-2q^2 d)/(2(q^2-1))`.

---

### Einzelprüfung der Beweisschritte

1. **Prüferlauf & Nachrechnung:**  
   `sha256sum -c scripts/fernziel/naben_dichotomie/SHA256SUMS` ergibt 2/2 OK; `python3 scripts/fernziel/naben_dichotomie/check.py | diff -u scripts/fernziel/naben_dichotomie/out.txt -` liefert leeren Diff. Die Werte der Tabelle in §7 (Z. 142–145) stimmen mit `out.txt` überein (`2n₂/N` und `g/N` korrekt gerundet). Da alle vier Testarrays `m₀ ≤ 0,111 < 1` haben, testet `check.py` tatsächlich nur die Identitäten (und `greedy_matching`), nicht die Asymptotik oder den nicht-leeren Bereich von Satz 3.

2. **§2 Satz 1 & Satz 2 (Z. 35–51):**  
   - Kugelbilanz: `|B₁(p)| = 1 + (q+2)(q−1) = q²+q−1`, `|[q]^n| = q²B`, also `Σ_x(cov(x)−1) = (q−1)B + (q²+q−1)d`. Schnitt zweier Radius-1-Kugeln hat Größe `q` (Abstand 1), `2` (Abstand 2), sonst `0`, also `Σ_x C(cov(x),2) = qn₁ + 2n₂` (duplikatfrei). Wegen `C(k,2) ≥ k−1` für alle `k ≥ 0` und `n₁ = 0` (geradeneinfach) folgt `n₂ ≥ (q−1)B/2`.  
   - Geradenidentität: Für `p ∈ S` trifft `B₁(p)` die Gerade `L` in `q` Punkten (`p ∈ L`), in `1` Punkt (`p ∈ F \ L` für eindeutiges `F ⊃ L`), sonst `0`. Summieren ergibt `Σ_{x∈L} cov(x) = qm_L + Σ_{F⊃L}(m_F − m_L) = −m_L + Σ_{F⊃L} m_F`, nach Abzug von `q = (q+1) − 1` exakt `1 − m_L + Σ_{F⊃L}(m_F − 1)`.  
   - Mittelung über Ankerpaare: Jedes Abstand-2-Paar legt genau zwei Spalten fest und wird von `C(q,2)` der `J = C(q+2,2)` Ankerpaare gemieden. Vergleich `C(q,2)/J = q(q−1)/((q+2)(q+1))` gegen `1 − 4/q = (q−4)/q`: Kreuzmultiplikation gibt Differenz `q²(q−1) − (q−4)(q²+3q+2) = 10q + 8 > 0` für alle `q ≥ 1`. (Sogar `> 1 − 4/(q+2)` gilt ab `q ≥ 1`, sodass Satz 2 mit dieser Konstante schon ab `q ≥ 3` gälte; für `1 − 4/q` ist `q ≥ 5` genau die Positivitätsgrenze.)  
   - Leicht/Schwer-Aufteilung: Wegen `n₁ = 0` ist `n₂^alt = Σ_{F alt} C(m_F,2)`. Die leichten Flächen (`2 ≤ m_F ≤ m₀`) erfüllen `C(m_F,2) ≤ (m₀/2)(m_F−1)`. Mit `Σ_{F alt}(m_F−1) = C(q,2)d` und `m₀ = (q−4)/C` (`C = d/Q > 0`, **K1**) folgt `(m₀/2)C(q,2)d = ((q−4)Q/(2d))·(q(q−1)/2)·d = (1−4/q)(q−1)B/4`. Subtraktion lässt `Σ_{F alt, m_F > m₀} C(m_F,2) ≥ (1−4/q)(q−1)B/4`. Geradeneinfachheit erzwingt `m_F ≤ q`, also `C(m_F,2) ≤ m_F(q−1)/2` und nach Division durch `(q−1)/2 > 0` exakt `I_h ≥ (1−4/q)B/2`. Exakt.

3. **§3 Satz 3 & „Die andere Seite“ (Z. 57–73):**  
   - Fixiere Ankerpaar aus Satz 2, `t ≥ 1` (**K2**), `W′ = {p ∈ S : 1 ≤ t(p) ≤ t}`. Wegen `Σ_{t(p)>t} t(p) ≤ I_h/2` gilt `t|W′| ≥ Σ_{p∈W′} t(p) ≥ I_h/2`, also `|W′| ≥ I_h/(2t)`.  
   - Jede Kante von `G` auf `W′` verbindet zwei Zeilen in einer gemeinsamen alten Fläche `F ∈ 𝓕_h`; sie teilen das Ankerlabel und unterscheiden sich wegen `n₁ = 0` in beiden freien alten Spalten (alter Abstand exakt `2`).  
   - Unabhängige Menge `U ⊆ W′`: Jede Zeile `p ∈ U` liegt in mindestens einem `F(p) ∈ 𝓕_h`; die Abbildung `p ↦ F(p)` ist injektiv, sonst wären zwei Zeilen aus `U` benachbart. Also `α(G) ≤ |𝓕_h| < I_h/m₀` (strikt wegen `𝓕_h ≠ ∅` und `m_F > m₀ > 0`).  
   - Matching-Schranke: Endpunkte eines (inklusions-)maximalen Matchings `ℳ` bilden eine Knotenüberdeckung, also `|W′| − 2ν ≤ α(G)`, `ν ≥ (|W′| − α(G))/2 ≥ (I_h/2)(1/(2t) − 1/m₀) ≥ I_h/(8t)` wegen `m₀ ≥ 4t`. Mit Satz 2 folgt `Σ_λ M_λ ≥ ν ≥ (1−4/q)B/(16t)`. Exakt.  
   - „Die andere Seite“: Für eine `t`-Nabe `p` sind die Nachbarn in verschiedenen Flächen `F ∈ 𝓕_h` durch `p` paarweise disjunkt (die 2-elementige Unterschiedsmenge legt `F` eindeutig fest) und haben wegen `n₁ = 0` exakt Abstand `2`; also `deg₂^alt(p) > t(m₀−1)`. Zusammen mit `2n₂^alt = Σ_{F alt} m_F(m_F−1) ≤ q·C(q,2)d = C(q−1)B/2` ergibt das `|H| < [C²B/(2t)]·(q−1)/(q−4−C)` (**K3**).  
   - Vergleich mit [`Nr. 283`](R3_TQ_STREIFEN_OHNE_SOLLPARTITION_DOT.md): `Σ_λ M_λ ≥ (1/2 − o(1))B/q` vs. `(1−4/q)B/(16t)`; asymptotische Schwelle `1/(16t) > 1/(2q) ⇔ t < q/8` exakt.

4. **§4 Korollar 4 (Z. 77–83):**  
   - Für `q ≥ 20`: `1 − 4/q ≥ 4/5`, also `μ = (1−4/q)/(16t) ≥ 1/(20t)`.  
   - `Σ_λ M_λ ≥ μq²Q` (`B = q²Q`), `M_λ ≤ (Q + c_λ)/2`. Für `𝓖 = {λ : M_λ ≥ μQ/2}` tragen die übrigen `≤ q²` Schichten strikt `< μq²Q/2` (auch wenn `𝓖` alle `q²` Schichten enthält, da `μq²Q/2 > 0`). Also `Σ_𝓖 M_λ > μq²Q/2`, damit `|𝓖|Q + d ≥ |𝓖|Q + Σ_𝓖 c_λ > μq²Q` (`c_λ ≥ 0`, **K4**), also `|𝓖| > μq² − C`.  
   - Aus `t ≤ (q−4)/(4C)` folgt `μq² = q(q−4)/(16t) ≥ Cq/4 ≥ 5C > 2C` (für `q ≥ 20`; `2C` ab `q ≥ 8`), insbesondere `μq² − C > 0`. Markov auf `Σ_λ c_λ = d` ergibt `< (μq²−C)/2` Schichten mit `c_λ > 2d/(μq²−C)`. Es bleiben `> (μq²−C)/2 ≥ μq²/4 ≥ q²/(80t)` Schichten mit `c_λ ≤ 4d/(μq²) = (4C/μ)Q/q² ≤ 80Ct·Q/q²`.  
   - Daraus `M_λ ≥ μQ/2 ≥ (μ²/(8C))q²c_λ ≥ q²c_λ/(3200Ct²)`. Die Untergrenze `c_λ ≥ μQ/q²` folgt aus `M_λ ≤ C(q,2)c_λ < q²c_λ/2` ([`Nr. 285`](R3_TQ_KONFLIKTPAARE_PHANTOM_DOT.md) §1). Faktor zur trivialen Obergrenze: `(1/2)/(1/(3200Ct²)) = 1600Ct²`. Für `t ≤ q/20`: `μQ/q² ≥ Q/(20tq²) ≥ Q/q³ > Q/(8q³)` und `80Ct·Q/q² ≤ 4CQ/q` (K2-Fenster exakt).

5. **§4 Korollar 5 & Anschluss an Nr. 299 (4) (Z. 85–97):**  
   - Monotonie in `C ≤ C₀`: `80Ct ≤ 80C₀t = K` und `1/(3200Ct²) ≥ 1/(3200C₀t²) = κ`. Für `q ≥ max(20, 4C₀t + 4)` sind die Voraussetzungen von Korollar 4 erfüllt; bei `q²/(80t) ≥ 1` (für `C₀ ≥ 1` automatisch, da `q²/(80t) ≥ C₀q/20 ≥ 1`) liefert Korollar 4 mindestens eine Schicht mit `c_λ ≤ KQ/q²` und `M_λ ≥ κq²c_λ`, Widerspruch zu `(St)`. Randfall `c = 0` und Quantor: **K5**.  
   - [`Nr. 299`](R3_TQ_SCHICHTSTABILITAET_ASTRA.md) (4): `M ≤ τ ≤ c + h_ab + ((q−1)/2)B + Σ p_ij`. Mit `h_ab ≤ c`, `B ≤ κ′qc`, `Σ p_ij ≤ κ′q²c/2` folgt `M ≤ 2c + κ′q²c − (κ′/2)qc = (κ′ + 2/q² − κ′/(2q))q²c < κq²c` für `0 ≤ κ′ < κ − 2/q²` und `c ≥ 1` (**K6**). Triviale Schranken `B ≤ 2(q−2)c` und `Σ p_ij ≤ C(q−2,2)c` (wegen `p_ij ≤ |π_{ij}E| ≤ c`) sind exakt.

6. **Geradeneinfachheit und Schwellen `q ≥ 5` bzw. `q ≥ 20`:**  
   - **Geradeneinfachheit (`M = 1`)** ist im vorliegenden Beweis *wesentlich*: Satz 2 nutzt sowohl `n₁ = 0` (für `n₂ ≥ (q−1)B/2` und `n₂^alt = Σ C(m_F,2)`) als auch `m_F ≤ q`; Satz 3 nutzt `n₁ = 0` für „alter Abstand exakt 2“; „Die andere Seite“ nutzt `m_F ≤ q` und `n₁ = 0` für disjunkte Abstand-2-Nachbarn. Ohne `M = 1` scheitern diese Schritte unmittelbar (wie `CA(328)` mit `n₁ = 108` und `m_F = 6 > q = 4` zeigt).  
   - **`q ≥ 5` (Sätze 2–3):** nötig für `1 − 4/q > 0` und `m₀ = (q−4)/C > 0` (Satz 2); nicht-leer wird Satz 3/Korollar 4 wegen Satz 1 erst ab `q ≥ 11` (bei `C ≥ 2`: `q ≥ 12`; bei `C ≥ 3`: `q ≥ 16`).  
   - **`q ≥ 20` (Korollar 4):** exakt die Schwelle für `1 − 4/q ≥ 4/5`, also `μ ≥ 1/(20t)` (und liefert `μq² ≥ 5C > 2C`).  
   - **Nachtrag 106 (Z. 1065–1083):** Gibt Nr. 302 inhaltlich treffend wieder; **K2**, **K5**, **K6** gelten dort analog (`THEOREMS.md` Z. 86 und `STATUS.md` Z. 31 führen Nr. 302 bereits als C, nicht in der B-Tabelle).

---

## Teil 2 – Was sich ergibt (nur vermutet, keine ausgeführten Beweise)

1. **Plausibilität von `(St)` — scharfer Unterschied zwischen `c = Θ(Q/q²)` und dem unteren Rand `c = o(Q/q²)`:**  
   Im typischen R′-Bereich `c = Θ(Q/q²)` (etwa `c = KQ/q²` mit `K = 80C₀t`, `κ = 1/(3200C₀t²)`) erzwingt ein Gegenbeispiel zu `(St)` ein Matching der Größe `M ≥ κq²c = κKQ = Q/(40t)` — also einen **festen Anteil aller `Q` Zeilen** bei nur `O(Q/q²)` Zusatzzeilen und gleichzeitig `r_λ ≥ 2κq²` nahezu voll ausgelasteten Richtungen. Naheliegende gestörte OA-Schichten (Nr. 292–297, Nr. 301) bleiben mit `M = o(qc)` weit darunter; insofern wirkt `(St)` im Bereich `c = Θ(Q/q²)` strukturell deutlich plausibler als `M = o(qc)` (wobei es nach Korollar 4 natürlich mindestens so schwer ist wie der Ausschluss `t`-nabenarmer Fensterarrays). Am **unteren Rand (`c = 1` bzw. `c = o(Q/q²)`)**, den Korollar 5 unnötigerweise einschließt, wäre dagegen schon ein einzelnes `c = 1`-Phantom mit `u = q` leeren Achsen aus Nr. 285 §2 (ohne Abstand-1-Paare; `M = C(q,2) ≈ q²/2`, Existenz für `q ≥ 5` offen, für `q = 4` bzw. `q = 7, c ≤ 3` ausgeschlossen) ein Verstoß gegen `(St)` für jedes `κ < 1/2`. Daher vermutet `(St)` besser mit der Untergrenze `μQ/q² ≤ c ≤ KQ/q²` fassen.

2. **Der Engpass bei Nr. 299 (4) verlagert sich auf `Σ p_ij`:**  
   Wie **K6** zeigt, kann in Nr. 301 die kanonische Kernwahl `E` bereits im R′-Bereich `c ~ KQ/q²` die Bedingung `Σ p_ij ≤ κ′q²c/2` verfehlen, obwohl `B = o(qc)` und sogar `M = O(c) ≪ κq²c` gelten. Vermutlich genügt die Zerlegung über ein festes Sternpaar `{a, b}` in Nr. 299 (4) also auch bei der abgeschwächten Schranke `κq²c` nur dann, wenn man `E` gezielt auf kleines `p_ij` (statt nur kleines `B`) optimiert — oder wenn man eine Annahme `M ≥ κq²c` direkt über die fast konstante Richtungsabdeckung (`Ω(q²)` genutzte alte Paare) statt über `E` angreift.

3. **Abgleich der Naben-Gegenseite gegen bestehende Stern-/Mittelpunkt-Ausschlüsse:**  
   Im nicht-nabenarmen Zweig mit `t = Θ(q)` tragen `O_{C,ε}(B/q)` Zeilen mehr als die Hälfte aller schweren Inzidenzen und haben je `Ω_{C,ε}(q²)` Nachbarn im alten Abstand `2`. Vermutlich lohnt es sich zu prüfen, ob dieses extrem zweigeteilte Gradprofil (wenige Zeilen fast gesättigt in schweren Flächen) direkt mit den bestehenden Schranken zu Nabenpreis, Mittelpunkten und Sternwelt (Nr. 203, 216, 252–254) kollidiert — insbesondere ohne das alte Zusatzkriterium `(V)`.
