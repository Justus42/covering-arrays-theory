# Unabhängige Gegenlese: Nr. 315 und Nr. 316 (`R3_TQ_GEGENLESE_315_316_GEMINI.md`)

- **Datum:** 20.12.2026
- **Prüfer:** Gemini 4 Helium (Reasoning: high)
- **Modellwechsel gegeben:** Ja. Nr. 315 und Nr. 316 stammen von Codex/Astra (GPT-Familie).
- **Branch:** `gemini/gegenlese-315-316` (Basis `main` @ `bbadf42`, Stand nach Merge von PR #559)
- **Geprüfte Dateien:**
  - [`docs/fernziel/R3_TQ_ECKE_ASTRA.md`](R3_TQ_ECKE_ASTRA.md) (PR #558)
  - [`docs/fernziel/R3_TQ_ABNAHME_2_CLAUDE.md`](R3_TQ_ABNAHME_2_CLAUDE.md) (Nachtrag 122, Z. 1380–1399)
  - [`scripts/fernziel/ecke_tq/`](../../scripts/fernziel/ecke_tq/) (`check.py`, `output.txt`, `SHA256SUMS`)
- **Nicht geändert:** `docs/THEOREMS.md`, `docs/RUN_LOG.md`, `STATUS.md`, `verifiers/`.

---

## Teil 1 – Urteil

### Übersicht

| Nr. | Aussage | Autor (Familie) | Urteil | Befunde | Empfehlung Belegart | Geltungsbereich |
|---:|---|---|---|---|---|---|
| **315** | `Δ(t, t+2, q) ≥ (4 − o(1))(t − q + 1) q^{t−2}` (inkl. `t = 2q − 2`: Faktor `1 − o(1)` vor `q^{t−1}` sowie Dichotomie in §5) | Codex/Astra (GPT) | **trägt** (keine Lücke, kein Fehler; redaktionelle Präzisierungen) | K1–K4, K6 | **B** (§§1–3 und §5); `check.py` **B-r** | Alle duplikatfrei reduzierbaren Arrays, alle ganzen `q ≥ 2` für (6); Asymptotik für `q ≤ t = q + o(q)` bzw. festes `t/q → a > 1`; §5 für `t = q`, `d = (4 + o(1)) q^{q−2}` |
| **316** | `Δ(q−1, q+2, q) ≥ (2 − o(1)) q^{q−3}` (`q` ungerade); `Δ(q−1, q+2, q) = 0` (`q` Zweierpotenz) | Codex/Astra (GPT) | **trägt** (keine Lücke, kein Fehler; redaktionelle Präzisierung) | K5 | **B** (§4); `parity()` in `check.py` **B-r** | Alle Arrays; ungerade `q ≥ 3` für (7) bzw. Zweierpotenzen `q = 2^h` für `Δ = 0` |

Beide Beweise sind schlüssig, lückenlos und außergewöhnlich sauber. Es gibt keinen Rechen-, Zähl- oder Logikfehler; die sechs Befunde K1–K6 betreffen ausschließlich kurze implizite Zwischenschritte, Randbemerkungen und Klarstellungen.

---

### Einzelprüfung der Schwerpunkte

#### 1. §1 – Buchung, Ungleichung (1) und Doppelzählung in (3)

- **Reduktion und Bilanz:** Löschen doppelter Zeilen erhält die Überdeckung aller Koordinaten-2-Flächen und kann `|S|` nur senken. Jede der `J = C(n,2)` Flächenorientierungen zerlegt `[q]^n` in `B = q^t` Flächen mit `m_F ≥ 1`; daher `R = Σ_F (m_F − 1) = Jd`.
- **Gewichtung und (1):** Für `w ∉ S` liefert jedes Paar `{i, j}` besetzter Achsen durch `w` das Gewicht `2/D(w)`. Für `D(w) ≥ 2` ist die Summe `C(D(w),2) · 2/D(w) = D(w) − 1`, für `D(w) ∈ {0, 1}` ist sie `0`; insgesamt also `V = Σ_{w∉S} (D(w) − 1)_+`. Wegen `n = t + 2 ≥ 3` (für `t ≥ 1`) lassen sich die `qB` Geraden jeder Richtung in `B` 2-Flächen bündeln, also sind je Richtung mindestens `B` Geraden besetzt. Subtraktion der `n|S|` Inzidenzen an Punkten aus `S` ergibt `Σ_{w∉S} D(w) ≥ n(qB − |S|)`. Abzug von `q^n − |S| = q²B − |S|` liefert exakt:
  `Σ_{w∉S} (D(w) − 1) ≥ n(qB − |S|) − (q²B − |S|) = (q − 1)(t + 1 − q)B − (t + 1)d`.
  Mit `(D(w) − 1)_+ ≥ D(w) − 1` folgt (1). *(Siehe K1.)*
- **Kopplung und Doppelzählung in (3):**
  - *Vorzeichen `0 ≤ tV − Σ_C W_C`:* Jede Buchung `(w, {i, j})` mit Gewicht `2/D(w) > 0` wird in die genau `t = n − 2` Dreierschnitte `C = C_{ijr}(w)` (`r ∈ [n] \ {i, j}`) durch `F = F_{ij}(w)` kopiert; behalten wird eine Teilmenge dieser Kopien.
  - *Belegung von `F`:* Da `w ∉ S` und beide Geraden `ℓ_i, ℓ_j` durch `w` besetzt sind, liegen zwei Punkte `s_i ∈ ℓ_i ∩ S`, `s_j ∈ ℓ_j ∩ S` in `F \ {w}`. Wegen `ℓ_i ∩ ℓ_j = {w}` ist `s_i ≠ s_j`, also stets `m_F ≥ 2`.
  - *Verlustbedingung je Kopie:* In `C_{ijr}(w)` sind die beiden Querflächen `Q_1 = F_{ir}(w)` (durch `ℓ_i`) und `Q_2 = F_{jr}(w)` (durch `ℓ_j`) wegen `ℓ_i, ℓ_j` besetzt jeweils `≥ 1`-mal getroffen. Eine Kopie geht also genau dann verloren, wenn `m_{Q_1} ≥ 2` oder `m_{Q_2} ≥ 2`. Per Vereinigungsschranke ist der Indikator höchstens `1[m_{Q_1} ≥ 2] + 1[m_{Q_2} ≥ 2]`.
  - *Zählung je Achse:* Die `n − 1` Flächen durch `ℓ_i` entsprechen bijektiv den Richtungen `k ∈ [n] \ {i}`. Eine davon ist `F` (`k = j`) mit `m_F ≥ 2`. Also gibt es genau `h_{ℓ_i} − 1 = (h_{ℓ_i} − 1)_+` Richtungen `r ∈ [n] \ {i, j}` mit `m_{F_{ir}(w)} ≥ 2`.
  - *Summenvertauschung über beide Achsen:* Mit `a_ℓ := (h_ℓ − 1)_+` gilt
    `tV − Σ_C W_C ≤ Σ_{w∉S} Σ_{{i,j}⊆occ(w)} (2/D(w)) · (a_{ℓ_i(w)} + a_{ℓ_j(w)}) = Σ_{ℓ besetzt} a_ℓ Σ_{w∈ℓ\S} 2(D(w)−1)/D(w)`.
    Kontrolle der Gewichte: Für `D(w) = 1` ist `2(D(w)−1)/D(w) = 0 ≤ 2`; für `D(w) ≥ 2` ist es `2 − 2/D(w) < 2` (auch manuell für `D ∈ {1,…,11}` per Python bestätigt). Da jede besetzte Gerade mindestens einen Punkt aus `S` enthält, gilt `|ℓ \ S| ≤ q − 1`. Mit `a_ℓ = (h_ℓ − 1)_+ ≤ h_ℓ` folgt `tV − Σ_C W_C ≤ 2(q − 1) Σ_{ℓ besetzt} h_ℓ`.
  - *Schranke `Σ_{ℓ besetzt} h_ℓ ≤ 4R`:* Die linke Seite zählt Inzidenzpaare `(ℓ, F)` mit `ℓ ⊂ F`, `ℓ` besetzt und `m_F ≥ 2` (über alle `J` Orientierungen in `[q]^n`). In einer 2-Fläche `F` mit `m_F` Punkten aus `S` liegt jeder dieser Punkte auf genau 2 Koordinatengeraden in `F`; jede besetzte Gerade in `F` enthält mindestens einen Punkt von `F ∩ S`. Somit enthält `F` höchstens `2m_F` besetzte Geraden. Für alle ganzen `m ≥ 2` gilt `2m ≤ 4(m − 1)` (scharf bei `m = 2`). Summation über alle `F` mit `m_F ≥ 2` ergibt `≤ 4 Σ_{F: m_F ≥ 2} (m_F − 1) = 4R`.
  - *Zusammenführung:* `2(q − 1) · 4R = 8(q − 1)R`. *(Siehe K2.)*

**Ergebnis §1:** Ungleichung (3) inklusive Doppelzählung über beide Achsen und `Σ h_ℓ ≤ 4R` ist **vollständig korrekt**. Die Kopplung läuft tatsächlich global über alle Spalten (wie im Text bemerkt, kein Widerspruch zu `L_4` / Nr. 314).

#### 2. §2 – Fallklassifikation, Gutschrift `u_F`, Identität (4) und Schranke (5)

- **Fall `k = 0`:** Jede 2-Fläche in `C` hat `m_F = 1`; da jede Buchung in einer Fläche mit `m_F ≥ 2` liegt, ist `W_C = 0 = (3/2) q · 0`.
- **Fall `k > 0`:** Jede der drei Parallelklassen hat Überschuss `k > 0`, also mindestens eine Fläche mit `m_F ≥ 2` und daher höchstens `q − 1` einfach belegte Flächen.
- **Klassifikation `(g, r, s, z)` in `F` (`m_F ≥ 2`):** Die vier Typen sind disjunkt und erschöpfend (`g + r + s + z = m`). Eine besetzte Gerade in `F`, die in einer einfach belegten Querfläche liegt, kann nur genau einen Punkt aus `F ∩ S` enthalten (da die Querfläche nur einen Punkt von `S` enthält). Umgekehrt liegen je zwei Punkte aus `G ∪ R` auf verschiedenen ersten Querflächen (sonst wäre diese Querfläche doppelt belegt), also auf verschiedenen besetzten Geraden in `F`. Es gibt daher **exakt** `g + r` bzw. `g + s` solche Geraden. Ein Kreuzungspunkt dieser beiden Geradenbündel liegt genau dann in `S`, wenn beide Querflächen einfach belegt sind — also genau bei den `g` Punkten aus `G`. Da das globale `D(w) ≥ 2` gilt, wiegt jede Buchung `2/D(w) ≤ 1`. Somit trägt `F` höchstens `(g + r)(g + s) − g` zu `W_C` bei. *(Siehe K3.)*
- **Gutschrift und `u_F`:** Eine einfach belegte Querfläche der ersten Klasse schickt über ihren eindeutigen Punkt `p ∈ F ∩ S` genau `1` Einheit an `F`, falls `p ∈ G`, und `1/2` Einheit, falls `p ∈ R`; also insgesamt `g + r/2`. Die zweite Klasse liefert analog `g + s/2`. Die Hälfte ist `u_F = (2g + (r+s)/2)/2 = g + (r+s)/4`. Da je Klasse höchstens `q − 1` Einheiten verteilt werden und keine Einheit doppelt gezählt wird, gilt `Σ_{F: m_F ≥ 2} u_F ≤ 3(q − 1)/2`.
- **Algebraische Identität (4):** Direktes Ausmultiplizieren ergibt
  `m u − (g + r)(g + s) = (g + r + s)(g + (r+s)/4) + zu − (g² + g(r+s) + rs) = ((r − s)² + g(r + s))/4 + zu ≥ 0`
  (auch für alle `0 ≤ g, r, s, z ≤ 5` exakt per Python geprüft).
- **Schranke (5):** `(g + r)(g + s) − g ≤ mu − g = (m − 1)u + (u − g) = (m − 1)u + (r + s)/4`. Mit `m − 1 ≤ k` und `Σ_{F: m_F ≥ 2} (r + s) ≤ Σ_{F: m_F ≥ 2} m ≤ 2 Σ_{F: m_F ≥ 2} (m − 1) = 6k` folgt `W_C ≤ (3/2)(q − 1)k + (6k)/4 = (3/2) qk`.
- **Globale Summation:** Jede Wahl von 3 Achsen zerlegt `S` in `q^{t−1}` Schnitte, also `Σ_C k_C = C(n,3)(|S| − q^t) = C(n,3)d = (t/3) Jd = tR/3` (wegen `n = t + 2`). Einsetzen in (3) und Teilen durch `t ≥ 1` ergibt (2).

**Ergebnis §2:** Die Fallklassifikation, die Zählung `(g+r)(g+s) − g`, die Identität (4) und die Schranke (5) sind **vollständig korrekt**; beliebige Geradenbesetzungen (einschließlich Mehrfachbelegungen) sind zugelassen.

#### 3. §3 – Schranke (6) und Optimierung

- **Umstellung:** Aus (1) und (2) folgt `(q − 1)(t + 1 − q)B ≤ (P(q, t) + t + 1)d`, wegen `P(q, t) + t + 1 > 0` also (6) für alle `t ≥ q` (und trivial auch für `1 ≤ t < q`).
- **Asymptotik `q ≤ t = q + o(q)`:** Mit `t = q(1 + ε_q)` (`0 ≤ ε_q → 0`) gilt gleichmäßig in `t`:
  - `C(t+2, 2) = (1 + o(1)) q²/2`,
  - `q/2 + 8(q − 1)/t = q/2 · (1 + 16(q−1)/(qt)) = (1 + o(1)) q/2` (da `16(q−1)/(qt) ≤ 16/q`),
  - `t + 1 = o(q³)`,
  somit `P(q, t) + t + 1 = (1 + o(1)) q³/4` und `(q − 1)(t + 1 − q) = (1 − 1/q)q(t − q + 1)`. Es folgt `Δ(t, t+2, q) ≥ (4 − o(1))(t − q + 1) q^{t−2}` (insbesondere Faktoren `4` bei `t = q` und `8` bei `t = q + 1`).
- **Asymptotik `t/q → a > 1` fest:** Zähler `(a − 1 − o(1))q²`, Nenner `(a²/4 + o(1))q³`, Quotient `(4(a − 1)/a² − o(1))/q`.
- **Wert bei `t = 2q − 2` und Symbolschnitt:** `4(a − 1)/a² = 1 − (a − 2)²/a²` hat das globale Maximum `1` bei `a = 2`. An der Stelle `t = 2q − 2` ergibt (6) exakt `q · RHS(6) = q(q−1)² / [q(2q−1)(q/2+4) + 2q − 1] = 1 − 19/(2q) + O(q⁻²)` (eigene Nachrechnung bei `q = 100001`: Differenz zu `1 − 9,5/q` ist `7,42e−9`; Tabellenwert `0,999905` bestätigt). Das Fixieren einer Spalte zerlegt `CA(N; t+1, t+3, q)` in `q` Schichten `CA(N_a; t, t+2, q)`, überträgt also die durch `q^t` normierte Schranke induktiv auf alle größeren `t`. *(Zur Unterscheidung von asymptotischem und endlichem Optimum sowie zum Vergleich mit Nr. 313 siehe K4.)*

**Ergebnis §3:** Vollständig korrekt.

#### 4. §4 – Punktierung, Paritätsargument und Zweierpotenzen

- **Punktierung (`0 ≤ d_i ≤ d`):** `S ⊆ [q]^{q+2}` (duplikatfrei) trifft jede Koordinaten-3-Fläche (`n = q + 2`, `t = q − 1`, `B = q^{q−1}`). Für jede Spalte `i ∈ [n]` bezeichne `π_i : [q]^n → [q]^{n−1}` das Streichen von Koordinate `i` und `S_i := π_i(S)` (Bildmenge, also automatisch duplikatfrei).
  - Das Urbild einer Koordinaten-2-Fläche `F'` in `[q]^{n−1}` unter `π_i` fixiert dieselben `n − 3 = q − 1` Koordinaten in `[n] \ {i}` und ist daher eine Koordinaten-3-Fläche in `[q]^n`. Da `S` jede 3-Fläche trifft, trifft `S_i` jede 2-Fläche in `q + 1` Spalten.
  - Die Grundgröße bleibt `q^{(q+1)−2} = q^{q−1} = B`. Aus der Überdeckung folgt `|S_i| ≥ B`, also `d_i := |S_i| − B ≥ 0`; aus `|S_i| = |π_i(S)| ≤ |S|` folgt `d_i ≤ d`.
  - Für `q ≥ 3` ist `t' = q − 1 ≥ 2` und `n' = t' + 2 = q + 1`, sodass §1 direkt auf `S_i` anwendbar ist (auch für `d_i = 0`, wo `V_i = 0`).
- **Ungleichung (8):** Die ungekürzte Zählung aus §1 ergibt bei `t' = q − 1`: `Σ_{y∉S_i} (D_i(y) − 1) ≥ (q − 1)(0)B − q d_i = −q d_i`. Mit der Identität `|a| = 2a_+ − a` für alle `a ∈ ℝ` und (2) folgt exakt:
  `Σ_{y∉S_i} |D_i(y) − 1| = 2V_i − Σ_{y∉S_i} (D_i(y) − 1) ≤ (2P(q, q − 1) + q) d_i`.
- **Spaltengraph und Grad `= D_i(x_{\hat i})`:** Sei `x ∈ [q]^n` mit `d_H(x, S) ≥ 2`.
  - *Außenpunkt:* Wäre `x_{\hat i} ∈ S_i = π_i(S)`, so existierte `s ∈ S` mit `s_{\hat i} = x_{\hat i}`, also `d_H(x, s) ≤ 1`, Widerspruch. Daher `x_{\hat i} ∉ S_i` für alle `i ∈ [n]`.
  - *Gradgleichheit:* `G_x` ist ein einfacher Graph auf `[n]` (Kante `{i, j}` mit `i ≠ j` genau dann, wenn `F_{ij}(x) ∩ S ≠ ∅`). Für festes `i` entsprechen die Richtungen `j ∈ [n] \ {i}` bijektiv den Koordinatengeraden `ℓ_j^{(i)}` durch `x_{\hat i}` in `[q]^{[n]\{i\}}`. Es gilt `π_i(F_{ij}(x)) = ℓ_j^{(i)}`, somit `ℓ_j^{(i)} ∩ S_i = ℓ_j^{(i)} ∩ π_i(S) = π_i(F_{ij}(x) ∩ S)`. Also ist `ℓ_j^{(i)}` genau dann von `S_i` besetzt, wenn `F_{ij}(x)` von `S` getroffen wird — unabhängig von etwaigen Duplikaten unter `π_i`. Damit exakt `deg_{G_x}(i) = D_i(x_{\hat i})`.
- **Paritätsargument:** Nach dem Handschlaglemma ist `Σ_{i=1}^n deg_{G_x}(i) = 2|E(G_x)|` gerade. Bei ungeradem `q` ist `n = q + 2` ungerade; es können also nicht alle `n` Grade gleich `1` sein. Da alle Summanden nichtnegative ganze Zahlen sind, trägt jedes solche `x` mindestens `1` (tatsächlich eine ungerade Zahl `≥ 1`) zu `Σ_{i=1}^n |D_i(x_{\hat i}) − 1|` bei.
- **Zählung und (7):** Jedes `s ∈ S` hat eine Hammingkugel vom Radius 1 der Größe `b = 1 + n(q − 1)`. Also gibt es mindestens `q^n − b|S| = q³B − b(B + d)` Wörter `x` mit `d_H(x, S) ≥ 2` (für `q ≥ 3` gilt `q³ − b = (q − 1)²(q + 1) > 0`). Jedes `y ∉ S_i` hat unter `π_i` höchstens `q` Urbilder. Damit `q³B − b(B + d) ≤ nq(2P(q, q − 1) + q)d` (wegen `d_i ≤ d` und `2P + q > 0`), umgestellt (7). Asymptotik: `P(q, q−1) = q(q+1)/2 · (q/2 + 8) = q³/4 + O(q²)`, `nq(2P + q) = q⁵/2 + O(q⁴)`, `b = O(q²)`, `q³ − b = (1 − o(1))q³`, also `(2 − o(1))/q²`. *(Siehe K5.)*
- **Zweierpotenzen (Z. 133):** Alle vier Determinantenfälle für die `3 × (q + 2)`-Prüfmatrix über `𝔽_{2^h}` geprüft:
  1. drei Spalten `(1, a, a²)ᵀ`: Vandermonde `(b−a)(c−a)(c−b) ≠ 0`;
  2. zwei davon + `(0, 1, 0)ᵀ`: `b² − a² = (b − a)² ≠ 0` (in Char. 2);
  3. zwei davon + `(0, 0, 1)ᵀ`: `b − a ≠ 0`;
  4. eine davon + beide Zusatzspalten: `1 ≠ 0`.
  Der Kern hat Größe `q^{q−1}` und ergänzt jede `(q−1)`-Vorgabe eindeutig; also `Δ(q−1, q+2, q) = 0` (funktioniert selbst bei `q = 2`). *(Siehe K5.)*

**Ergebnis §4:** Vollständig korrekt.

#### 5. §5 – Die zwei Grenzfälle bei Faktor 4 (ergänzend geprüft)

- Für `t = q`, `d = (4 + o(1))q^{q−2}` liefern (1)–(3) `V ~ qR/2` und `Σ W_C ~ tqR/2 = (3/2) q Σ k_C`. Wegen `3/2 − W_C/(qk_C) ≥ 0` folgt per Markov `W_C/(qk_C) → 3/2` in Wahrscheinlichkeit (bezüglich `∝ k_C`); per Teilfolgenprinzip genügt eine einzelne Schnittfolge mit `W_C/(qk) → 3/2`.
- `k = Θ(q)`: Oben `W_C ≤ 3q²` (je Klasse `Σ(g+r)(g+s) ≤ (Σ(g+r))(Σ(g+s)) ≤ (q−1)² ≤ q²`), also `k ≤ (2+o(1))q`. Unten `W_C ≤ Σ m² ≤ (k+1) Σ m ≤ 6k(k+1)`, also `k ≥ (1/4−o(1))q`.
- Alle drei Verlustbeziehungen (Z. 153–155) folgen direkt aus der nichtnegativen Zerlegung von `(3/2)qk − W_C = o(q²)` und `Σ(r+s)/4 ≤ 3k/2 = O(q)`.
- Die Ableitung `u_α = q/2 + o(q)` (über `u_β + u_γ = q + o(q)`), `m_α − 1 = k − o(q)`, `z_α = o(q)`, die Dichotomie (`r+s = o(q)` ⇒ `m_α/q → 1/2` bzw. `g = o(q)` ⇒ `r, s = q + o(q)`, `m_α/q → 2`) und die Geradenkonzentration im zweiten Fall sind lückenlos. *(Siehe K6.)*
- Beide Beispiele für lokale Schärfe (`q = 2h + 1`: `k = h`, `W_C = 3h(h−1)`, `V = 3h(h+1)`; drei Koordinatenachsen mit Ursprung: `k = 2(q−1)`, `W_C = 3(q−1)²`; ohne Ursprung bei `q = 2`: `k = 1`, `W_C = 3 > 3/2`) sind exakt.

#### 6. §6 – Reproduktion und Codeprüfung

- `scripts/fernziel/ecke_tq/`: `sha256sum -c SHA256SUMS` **2/2 OK**; `python3 check.py | diff -u output.txt -` **bytegleich** (Exit 0, leerer Diff).
- Codeprüfung von `check.py`: `split_bound` berechnet `4u`, `4((g+r)(g+s) − g)` und `4((m−1)u + (r+s)/4)` rein aus den Zeilen des Schnitts und prüft (4) und (5) exakt ganzzahlig; `check` prüft (3), die Schranke `8(q−1)Jd` sowie die exakte Abweichungsidentität (Z. 102); `parity` prüft `d_i`, die Projektionen, `far` und (7)–(8) exakt.
- Eigene exakte `Fraction`-Nachrechnung bestätigt alle fünf Spalten der Tabelle in §6 sowie die Identität (4) und die Summenvertauschung in §1.

---

### Befunde (K1–K6)

| ID | Ort | Art | Befund | Reparatur |
|---|---|---|---|---|
| **K1** | [`R3_TQ_ECKE_ASTRA.md`](R3_TQ_ECKE_ASTRA.md) §1, Z. 23–30 | Präzisierung | Das Bündeln der `qB` Geraden einer Richtung in `B` 2-Flächen setzt `n ≥ 2` voraus (erfüllt durch `t ≥ 1`). Zudem wird die ungekürzte Ungleichung `Σ_{w∉S}(D(w)−1) ≥ (q−1)(t+1−q)B − (t+1)d` in §4 zitiert, in §1 aber nicht explizit ausgeschrieben. Ferner bleibt die kurze Begründung implizit, dass jede gebuchte 2-Fläche `m_F ≥ 2` erfüllt (benötigt für `h_ℓ ≥ 1` in (3) und `W_C = 0` bei `k = 0` in §2). | Ungekürzte Summe als `(1′)` explizit notieren; je ein Satz zu `t ≥ 1` und `m_F ≥ 2`. Nicht tragend. |
| **K2** | [`R3_TQ_ECKE_ASTRA.md`](R3_TQ_ECKE_ASTRA.md) §1, Z. 40–49 | Präzisierung | Im Beweis von (3) bleiben die Vereinigungsschranke `1[m_{Q_1}≥2 ∨ m_{Q_2}≥2] ≤ 1[m_{Q_1}≥2] + 1[m_{Q_2}≥2]`, die einzeilige Summenvertauschung über `{i, j}`, der Übergang `(h_ℓ − 1)_+ ≤ h_ℓ` sowie die Bedingung `m_F ≥ 2` für `2m_F ≤ 4(m_F − 1)` und die Begründung der linken Seite `0 ≤ tV − Σ_C W_C` implizit. Die Konstante `2(q−1)·4R = 8(q−1)R` ist exakt. | Die Summenvertauschung explizit in einer Zeile ausschreiben. Nicht tragend. |
| **K3** | [`R3_TQ_ECKE_ASTRA.md`](R3_TQ_ECKE_ASTRA.md) §2, Z. 66–82 | Präzisierung | Zwei kurze Rechtfertigungen fehlen explizit: (i) die `g + r` Punkte in `G ∪ R` liegen auf paarweise *verschiedenen* besetzten Geraden in `F` (da eine einfach belegte Querfläche nur einen Punkt aus `S` enthält); (ii) `2/D(w) ≤ 1` nutzt den globalen Grad `D(w) ≥ 2` in `[q]^n`, und `Σ_{F:m_F≥2} m_F ≤ 6k` folgt aus `m_F ≤ 2(m_F − 1)` über alle drei Parallelklassen. | Je ein Halbsatz in Z. 66 und Z. 82. Nicht tragend. |
| **K4** | [`R3_TQ_ECKE_ASTRA.md`](R3_TQ_ECKE_ASTRA.md) §3, Z. 100 | Präzisierung | Die Aussage „Insbesondere liefert schon `t = 2q − 2` den Faktor `1 − o(1)` vor `q^{t−1}`“ ist wahr (`1 − 19/(2q) + O(q⁻²)`). Klarzustellen ist: `t = 2q − 2` ist das *asymptotische* Optimum von `4(a−1)/a²`, nicht das *endliche* Maximum von (6) (dieses liegt wegen `8(q−1)/t` nahe `t* ≈ 2q + 7` bzw. `2q + 8`, z. B. `t* = 109` bei `q = 51`, `t* = 1009` bei `q = 501`). Außerdem verdoppelt (6) bei `t = 2q − 2` fast die Konstante aus Nr. 313 (`105/208 ≈ 0,5048` → `1`). | Optionaler Zusatzsatz zur Einordnung. Nicht tragend. |
| **K5** | [`R3_TQ_ECKE_ASTRA.md`](R3_TQ_ECKE_ASTRA.md) §4, Z. 104, 125, 133 | Präzisierung | In Z. 104 sollten `q ≥ 3` (für `t' = q − 1 ≥ 2`) und „Lösche doppelte Zeilen“ explizit stehen; in Z. 125 ist `q³B − b(B + d)` trivial auch im negativen Fall gültig (`q³ − b = (q−1)²(q+1) > 0` für `q ≥ 3`); in Z. 133 könnte in Charakteristik 2 kurz `b² − a² = (b − a)² ≠ 0` vermerkt sein. | Ein Halbsatz in Z. 104 und eine Klammer in Z. 133. Nicht tragend. |
| **K6** | [`R3_TQ_ECKE_ASTRA.md`](R3_TQ_ECKE_ASTRA.md) §5, Z. 148, 160 | Präzisierung | In Z. 148 nutzt `W_C ≤ 3q²` die Ungleichung `Σ_{F∥α}(g_F + r_F) ≤ q − 1` (jede einfach belegte Querfläche trifft höchstens ein `F` der Klasse `α`). In Z. 160 folgt `g + r/2, g + s/2 = u_F + o(q)` aus `|r − s| = o(q)` (dritte Beziehung in Z. 155). | Je ein kurzer Verweis in Z. 148 und Z. 160. Nicht tragend. |

---

## Teil 2 – Was sich ergibt (vermutete Punkte, keine ausgeführten Beweise)

1. **Paritätsidee aus §4 bei `t = q` oder `t = q − 2` (vermutlich nicht direkt tragfähig):**
   - Bei **`t = q`, `k = q + 2`** bricht die Punktierung aus §4 strukturell: `S_i` in `[q]^{q+1}` trifft bereits jede 1-Fläche, sodass `G_x` für jedes Wort im Abstand `≥ 2` der vollständige Graph `K_{q+2}` wäre (kein Paritätsdefekt gegen `1`), und zudem sinkt die Grundgröße auf `q^{q−1}`, sodass `d_i` nicht durch `d` beschränkt ist. Bei `t = q, k = q + 3` ist direktes Spaltenstreichen auf Nr. 315 (`4 − o(1)` vor `q^{q−2}`) ohnehin stärker als Faktor `2`.
   - Bei **`t = q − 2`** (`k = q + 1` oder `k = q + 2`) kippt beim Rückgriff auf §1 der Hauptterm in (1) auf `−(q − 1)B`. Der daraus entstehende Zusatzterm in (8) überwiegt in der Doppelzählung die linke Seite (`(q+1)q(q−1) = q³ − q > q³ − q² + 1` bei `k = q + 1`, bzw. `Θ(q⁵B) ≫ q⁴B` bei `k = q + 2`). Zudem gilt bei `k = q + 1` für Primzahlpotenzen ohnehin `Δ = 0` (RS-MDS).

2. **Die Zweiteilung aus §5 dürfte sich auf die Punktierungen in Nr. 316 vererben:**
   - Nähert sich ein ungerades `CA(N; q−1, q+2, q)` der Schranke `d = (2 + o(1))q^{q−3}` aus Nr. 316, erzwingt die Bilanz in §4 vermutlich gleichzeitig für `1 − o(1)` aller Spalten `i` sowohl fast kollisionsfreie Punktierung (`d_i = (2 − o(1))q^{q−3}`) als auch Sättigung `V_i ~ P(q, q − 1) d_i`. Damit griffe die Dreierschnitt-Dichotomie aus §5 (Teilpermutation `k_C/q → 1/2` oder Geradenkreuz `k_C/q → 2`) auch für fast alle `S_i`, gekoppelt mit fast eindeutigen Grad-1-Abweichungen in `G_x`.

3. **Stark abgesenkte Schwelle für `Δ(t, t+2, q) ≥ ½ q^{t−1}` gegenüber Nr. 313:**
   - Weil (6) den asymptotischen Vorfaktor im gesamten Bereich `t/q → a ∈ (1, 2]` von `2(a − 1)/a²` (bzw. `(105/104) · 2(a − 1)/a²` in Nr. 313) auf `4(a − 1)/a²` nahezu verdoppelt, dürfte sich die Schwelle `Δ(t, t+2, q) ≥ ½ q^{t−1}` (in Nr. 313 `a ≈ 1,822` bzw. `⌈11q/6⌉` ab `q ≥ 1129`) asymptotisch auf `a = 4 − 2√2 ≈ 1,172` (und per Symbolschnitt auf alle größeren `t`) absenken lassen.
