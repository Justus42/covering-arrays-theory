# Fremdgegenlese H1–H2 (Helium)

24.12.2026 · Helium (andere Modellfamilie als Fable/Anthropic, Antigravity) · Basis `main @ 026776d` (nach Merge von `#725` und `#726`) · Nur Bericht und eigener Python-Prüfer; keine Änderung an `THEOREMS.md`, `RUN_LOG.md`, `STATUS.md`, `FERNZIEL.md`, `ANSAETZE.md` oder `verifiers/`.

Gegenstand: gebündelte Fremdgegenlese zweier Fable-Berichte (Belegart C):
- **H1:** [`LEMMA_Z_FC0.md`](LEMMA_Z_FC0.md) (Claude Code / Anthropic, Nachtrag 235). Schwerpunkte: Lemma E und F4 (Entleerung), F4a (gleichmäßiger Fast-Code-Fall: `d ≥ (2(q−4)/(2u+5))·Q`), F4b/`(KD)` als Äquivalenz zu `(FC₀)`, F1 (N19 für Spuren von MDS-Codes über Alphabet `Q′ < 3q/2`); Grundlagen [`THEOREMS.md`](../THEOREMS.md) Nr. 139, 141, 302, 370, 371.
- **H2:** [`STAERKE5_SS_FABLE.md`](STAERKE5_SS_FABLE.md) (Claude Code / Anthropic, Nachtrag 236). Schwerpunkte: Satz F (reguläre Schichten sind Parabelnetze einer Fahne), die Reduktion `(R) + (PN) ⇒ (SS)` und `(E) + (PN) ⇒ (D3)`, Satz 5 (`PG(2,q)`, `q` ungerade: genau `q−1` Parabelnetze je Fahne, `2K_{q−1}`); Grundlagen [`THEOREMS.md`](../THEOREMS.md) Nr. 364, 367–369.

Prüfcode: [`verify_h1.py`](../../scripts/fernziel/gegenlese_helium_h1_h2/verify_h1.py), [`verify_h2.py`](../../scripts/fernziel/gegenlese_helium_h1_h2/verify_h2.py), [`run_all.sh`](../../scripts/fernziel/gegenlese_helium_h1_h2/run_all.sh), [`output.txt`](../../scripts/fernziel/gegenlese_helium_h1_h2/output.txt), [`SHA256SUMS`](../../scripts/fernziel/gegenlese_helium_h1_h2/SHA256SUMS).

---

## Teil 1 · Urteil und Befunde

### Gesamtübersicht

| Beitrag | Kernaussage | Urteil | Befunde (Lücken / Präzisierungen) |
|---|---|---|---|
| **H1** | Kostenzerlegung, Überdeckungsform, F2, **F1 (a)–(c)**, **Lemma E**, **F4 (E1)–(E2)**, **F4a**, **F4b / `(KD) ⟺ (FC₀)`** | **alle Kernsätze tragen vollständig** | **1 echte Prosa-Fehlaussage (nicht-tragend für F1, leicht reparierbar)** in Z. 14, 104, 180 (`|K₀| ≤ (4/9)B` bzw. `< B/2` für `Q′ ≥ 3q/2` verwechselt Faser-Mittelwert und Maximum; direkt widerlegt durch Z. 206: `q = 4, Q′ = 8` hat `|K₀| = 128 = 0,500 B` und `max f = 10 < 15 = J`). Dazu 5 kleine Präzisierungs-/Formulierungsbefunde (alle trivial reparierbar). |
| **H2** | Lemma 1, **Satz F**, Lemma M, **Satz 3**, **Satz 4** (`(E) + (PN) ⇒ (D3)`), **Satz 5** (`PG(2,q)`, `2K_{q−1}`), Satz 6, Lemma Q | **trägt vollständig** | **Keine tragende Lücke** in den Beweisen. Alle genannten Sätze sind lückenlos. 6 kleine Präzisierungs-/Darstellungshinweise (alle trivial reparierbar). |

---

### H1 · Fast-Code-Fall `(FC₀)` (`LEMMA_Z_FC0.md`, Nachtrag 235)

**Urteil: Alle Kernsätze tragen vollständig.** Insbesondere sind Lemma E, Satz F4 mit `(E1)` und `(E2)`, Folgerung F4a, Folgerung F4b, die Äquivalenz `(KD) ⟺ (FC₀)`, Satz F1 (a)–(c) sowie Satz F2 und die beiden Umformulierungen aus §1 mathematisch lückenlos. Es gibt eine echte Fehlaussage in der begleitenden Prosa zu F1 für `Q′ ≥ 3q/2` (die die Sätze selbst nicht berührt) sowie fünf kleine Präzisierungen.

#### Prüfung der Kernsätze

1. **Lemma E (Entleerung, Z. 109–111) — trägt lückenlos:**
   - Die Wörter von `K ∩ c` unterscheiden sich wegen Mindestabstand ≥ 3 paarweise in allen drei Koordinaten `{i, j, l}` von `c`; genau `u(c) = q − |K ∩ c|` Werte in `[q]` fehlen in der Projektion auf `i`.
   - Für `r ∈ R ∩ F` (`F` der Richtung `{i, j}` in `c`) ist die `{j, l}`-Fläche durch `r` gleich `{x ∈ c : x_i = r_i}` und genau dann `K`-frei, wenn `r_i` fehlt.
   - Geradeneinfachheit von `R` macht `r ↦ r_i` auf `R ∩ F` injektiv; also liegen höchstens `u(c)` Zeilen von `R ∩ F` in `K`-freien `{j, l}`-Flächen, analog für `{i, l}`. Deckung wird nicht gebraucht.
   - In `verify_h1.py` an allen Flächen × `l` von vier Mengen geprüft (35.580 Einzeltests, 0 Fehler).

2. **Satz F4: `(E1)` und `(E2)` (Z. 116–134) — trägt lückenlos:**
   - Linke Seite von `(E1)`: Nach N14 (Nr. 371, B) ist `Σ_{p∈S} g(p) = (q−1)B + (q²+q−1)d + H₀`. Die Zerlegung `g(p) = Σ_j g_j(p)` ist exakt. Für `x = p + (a − p_j)e_j` (`a ≠ p_j`) ist `ρ = cov(x) − 1` eine ganze Zahl `≥ 0`, also `ρ/(ρ+1) ≤ min(1, ρ/2)` für alle `ρ ≥ 0`; wegen Geradeneinfachheit ist `Σ_{a≠p_j} ρ = w_j(p)` exakt, somit `g_j(p) ≤ min(q−1, w_j(p)/2)`.
   - Schritt (i): `Σ_{k∈K} g(k) ≤ ½ Σ_{k∈K} Σ_j w_j(k) = Σ_{k∈K} Σ_{F∋k}(m_F − 1) = P_KR` (weil jede Fläche höchstens ein Wort von `K` enthält). Koeffizient `1` exakt.
   - Schritt (ii): `Σ_{r∈R, j} δ_j(r) = 2 P_KR`, also höchstens `4 P_KR/q` gute Paare (`δ_j(r) ≥ q/2`), je mit `g_j(r) ≤ q − 1`; Beitrag `≤ (4 − 4/q)·P_KR`. Summe (i)+(ii): `(5 − 4/q)·P_KR` exakt.
   - Schritt (iii): Ein armes Paar `(r, j)` hat `δ_j(r) < q/2`, also `f_j(r) = (q+1) − δ_j(r) > q/2 + 1` `K`-freie Richtungen `{j, l}` (`l ≠ j`). Für festes `F ∋ r` der Richtung `{i, j}` bleiben (nach Wegfall von höchstens `l = i`) echt mehr als `q/2` `K`-freie Richtungen mit `l ∉ {i, j}`. Nach Lemma E (und trivialer Schranke `|R ∩ F|`) zählt `Y(F) = Σ_{l∉{i,j}} min(|R ∩ F|, u(c_l(F)))` höchstens die Paare `(r ∈ R ∩ F, l ∉ {i,j})` mit `K`-freier `{j, l}`-Fläche. Also `|A_j(F)| ≤ 2Y(F)/q` und ebenso `|A_i(F)| ≤ 2Y(F)/q`. Aufsummieren über alle Flächen (`m_F − 1 ≥ 0` wegen Deckung; `k ∈ K` sind nicht in armen Paaren) ergibt `½ Σ_{(r,j) arm} w_j(r) ≤ (2/q) Σ_F (m_F − 1)·Y(F)`.
   - `(E1) ⇒ (E2)`: `(q²+q−1)d + H₀ ≥ 0`, `(5 − 4/q) P_KR ≤ 5 P_KR` und `Y(F) ≤ Σ_{l∉dir(F)} u(c_l(F))`. Die Paare `(F, l)` entsprechen bijektiv `(c, dir(F))` mit `dir(F) ⊂ c`; jede der 3 Richtungen in `c` summiert `m_F − 1` exakt zu `|S ∩ c| − q = k(c)`. Faktor `2/q · 3 = 6/q` exakt.
   - In `verify_h1.py` in exakter `Fraction`-Arithmetik samt aller Teilschritte (i)–(iii), `(E1)`, `(E2)` bestätigt.

3. **Folgerung F4a (gleichmäßiger Defekt, Z. 139–143) — trägt lückenlos:**
   - Aus `u(c) ≤ u` für alle Würfel folgt `Y(F) ≤ qu` (`n − 2 = q` Indizes `l ∉ dir(F)`). Mit `Σ_F (m_F − 1) = Jd` und `P_KR ≤ Jd` in `(E1)` folgt `(q−1)B ≤ (2u+5)·J·d`.
   - Mit `B = q²Q` und `J = (q+2)(q+1)/2` folgt `d/Q ≥ 2q²(q−1)/((q+2)(q+1)(2u+5))`.
   - Das Differenzpolynom `q²(q−1) − (q−4)(q+2)(q+1) = 10q + 8 > 0` (identisch mit Nr. 371 N15) liefert strikt `d/Q > 2(q−4)/(2u+5)` für alle `q ≥ 1`, `u ≥ 0`.
   - Umkehrung im Fenster `d ≤ CQ`: `max_c u(c) ≥ (q−4)/C − 5/2`. Für Hamming-Fasern (`u ≤ 2` nach F1 (c)): `d ≥ (2(q−4)/9)·Q`.

4. **Folgerung F4b und `(KD) ⟺ (FC₀)` (Z. 148–161) — trägt lückenlos:**
   - Aus `(E2)` mit `P_KR ≤ Jd` folgt `Σ_c u(c)k(c) ≥ (q/6)·[(q−1)B − 5Jd]`.
   - Division durch `Σ_c k(c) = C(n,3)·d = [(q+2)(q+1)q/6]·d` ergibt exakt `(q−1)B/((q+2)(q+1)d) − 5/2`, für `d = cQ` also `> (q−4)/c − 5/2`. (Randfall `d = 0` ist bereits durch `(E2)` bzw. F4b ausgeschlossen: `0 ≥ (q/6)(q−1)B > 0`.)
   - `(KD) ⇒ (FC₀)`: Wähle `q₁ = max(q₀, ⌈5C + 8⌉)`. Dann ist `(q−4)/C − 5/2 ≥ q/(2C)` (äquivalent zu `q ≥ 5C + 8`). Ein `K ⊆ S` mit `|K| ≥ (1−ε)B` und `d = cQ ≤ CQ` liefert `d > 0` (für `d = 0` widerspricht `(KD)` direkt: `0 < 0`) und nach F4b `Σ_c u(c)k(c) ≥ ((q−4)/c − 5/2)·C(n,3)d ≥ (q/(2C))·C(n,3)d`, gegen `(KD)`.
   - `(FC₀) ⇒ (KD)`: vakuos wahr, da für `q ≥ q₀` kein solches `(S, K)` existiert.
   - Schärfung aus `(E1)` (Z. 153): `Σ_F (m_F−1)(Y(F)/q) / Σ_F (m_F−1) ≥ (q−1)B/(2Jd) − 5/2 > (q−4)/c − 5/2`, exakt.
   - Korrelationsrechnung (Z. 152): ungewichtetes Mittel `qU/B ≤ εq`, gewichtetes Mittel `≥ (1−o(1))q/C`, Verhältnis `≥ (1−o(1))/(Cε)`. Exakt.

5. **Satz F1 (MDS-Spuren, Z. 83–99) — trägt lückenlos:**
   - **(a):** Für `p ∈ X \ K₀` ist `p ∉ K̃`. In Fall 1 (`d_H(p, K̃) ≥ 2`) sind für festes `i` und `j ≠ j′` die Wörter `w^{ij}` und `w^{ij′}` verschieden (sonst `w^{ij}_j = p_j`), also wegen Mindestabstand ≥ 3 auch `w^{ij}_i ≠ w^{ij′}_i`; höchstens `|F \ 𝔸_i| = Q′ − q` liegen außerhalb `𝔸_i`, summiert `≤ n(Q′ − q)`. In Fall 2 (`d_H(p, K̃) = 1`, eindeutiger Nachbar `w` in Koordinate `k`) sind die `n − 1` Paare `{k, j}` entweder alle frei oder alle belegt; für `{i, j} ∌ k` gilt `d_H(p, w^{ij}) ≥ 2` (sonst `w^{ij} = w`, Widerspruch zu `k ∉ {i, j}`), also wie Fall 1 höchstens `(n−1)(Q′−q)`. Zusammen `≤ (n−1)(Q′−q+1)`.
     - Vergleich der beiden Terme: `(n−1)(Q′−q+1) ≥ n(Q′−q) ⟺ Q′ ≤ 2q + 1`. Für `Q′ ≤ 2q` (insbesondere `Q′ < 3q/2`) ist `f* = (q+1)(Q′−q+1)` und `J/f* − 1 = (3q − 2Q′)/(2(Q′−q+1)) > 0`.
   - **(b):** Doppelzählung über die `J·U₀` `K₀`-freien `X`-Flächen ergibt `|S \ K₀| ≥ JU₀/f*` (ohne Geradeneinfachheit!), und `|S| = |K₀| − |K₀ \ S| + |S \ K₀|` ergibt `|S| − B ≥ U₀(J/f* − 1) − |K₀ \ S|`. Exakt.
   - **(c):** Der `F`-Würfel um `c` enthält `Q′` Wörter von `K̃`, paarweise in allen drei Koordinaten verschieden. Je Koordinate fallen höchstens `Q′ − q` weg, insgesamt höchstens `3(Q′ − q)`. Also `|K₀ ∩ c| ≥ Q′ − 3(Q′ − q) = q − 2(Q′ − q)`, d. h. `u(c) ≤ 2(Q′ − q)`. Schärfe `u(c) = 2(Q′ − q)` für `(q, Q′) = (4, 5)` in `verify_h1.py` explizit konstruiert.
   - **Hinweis zu Z. 103 (Fast-Codes für jedes `q`):** Der Hamming-Code `[Q′+1, Q′−1, 3]_{Q′}` gekürzt auf `n = q + 2` Spalten existiert für jede Primzahlpotenz `Q′ ≥ q + 1`, trifft jede 2-Fläche von `𝔽_{Q'}^n` genau einmal und zerlegt `X = ∏ 𝔸_i` in `Q′²` Spuren mit Mittelwert `B(q/Q′)²`.

6. **Satz F2 (Packungsdefekt, Z. 60–74) und §1/§5 — tragen lückenlos:**
   - Alle Identitäten (`|Hol| = U(q²+q−1) − (q−1)B`, `N = (q−1)(nU−B) − d`, `X = n(q−1)|R| − 2P_KR`, `P₂ + P_KR ≤ (q/2)Jd`), Jensen `4P₂N ≥ X(X−N)`, Ausschluss von `N = 0` über Lemma 5a (Nr. 139: `U ≥ B/(q+1) > B/n`), Monotonie (`X₀ − N₀ = (q−1)B − 2nd ≥ 0`) und die Asymptotik `d/Q ≥ (1 − 4/q − O(C/q²))·(1+γ)/γ` stimmen exakt.
   - Kostenzerlegung `J·d = P_KR + O`, Knotenüberdeckungs-Äquivalenz zu `(FC₀)` und Budgetrechnung in §5 (Vorrat `2Cεq^{q−1}`, Anteil `≥ 1/(2C) − o(1)` des Überschusses, `k(c) ≤ q² − q`, Bedarf `q^{q−4}/2`, Faktor `4Cεq³`) stimmen exakt.
   - Auch die Bemerkung Z. 55 („Die Zeilen einer Überdeckung halten im Mittel nur `O(q)`“) stimmt unter `d ≤ CQ` wegen `H₀ ≤ (C/2)qB` aus Nr. 371 (N14).

#### Befunde zu H1

1. **Z. 14, Z. 104, Z. 180 — Echte Prosa-Fehlaussage (nicht-tragend für F1, leicht reparierbar):**
   - *Stellen:* Z. 14 („diese Codes haben aber höchstens etwa `(4/9)q^q` Wörter“), Z. 104 („Diese Spuren haben nur etwa `B(q/Q′)² ≤ (4/9)B` Wörter“), Z. 180 („Diese Spuren haben weniger als die Hälfte von `B`“).
   - *Art:* Verwechslung von **Faser-Mittelwert** und **Faser-Obergrenze** (dazu die pauschale Formulierung zu tiefen Löchern).
   - *Beleg:* Die Zahl `B(q/Q′)²` ist nur das Mittel über alle `Q′²` Fasern. **Direktes Gegenbeispiel in H1s eigener Tabelle (Z. 206):** `q = 4, Q′ = 8` (also `Q′ ≥ 3q/2 = 6`) mit einem 2-dimensionalen `𝔽_2`-Unterraum `𝔸_i ⊂ 𝔽_8` liefert (auch von `verify_h1.py` unabhängig bestätigt) **32 Fasern der Größe `|K₀| = 128 = 0,500 B`**, also sowohl echt über `(4/9)B ≈ 0,444 B` als auch nicht unter `B/2`. Zudem ist dort `max f = 10 < 15 = J` (nicht jede Spur mit `Q′ ≥ 3q/2` hat tiefe Löcher). Auch für `(q, Q′) = (4, 7)` liefert eine andere Spaltenwahl als in Z. 205 `|K₀| = 94` (statt `89`, mit `max f = 15 = J`).
   - *Reparierbar?* Ja, trivial: „im Mittel `B(q/Q′)² ≤ (4/9)B`“ schreiben und den Ausnahmefall strukturierter/additiver Spuren (`|K₀| = B/2` bei `(4, 8)`) ausdrücklich erwähnen. Offen bleibt damit auch, ob *nichtlineare* MDS-Spuren mit `Q′ ≈ 3q/2` groß genug (`(1−ε)B`) werden können.

2. **Z. 103 (Folgerung aus F1) — implizite Voraussetzung (trivial reparierbar):**
   - `d ≥ (1−o(1))·U₀·q/(2(Q′−q+1)) = Ω(B/q^{0,53})` setzt stillschweigend `K₀ ⊆ S` (also `|K₀ \ S| = 0`) sowie Lemma 5a (`U₀ ≥ B/(q+1)`, Nr. 139) voraus. Ohne `K₀ ⊆ S` steht links `d + |K₀ \ S|`.

3. **Z. 99 (Beweis F1 (c)) — ausgelassener Einzelschritt (trivial):**
   - „Je Koordinate fallen höchstens `Q′ − q` weg“ ⇒ explizit ergänzen: `|K₀ ∩ c| ≥ Q′ − 3(Q′ − q) = q − 2(Q′ − q)`, also `u(c) ≤ 2(Q′ − q)`.

4. **Z. 145 (Folgerung F4a) — Quantor zu `ε` (trivial):**
   - `2(q−4)/(2εq+5) = (1−4/q)/(ε+5/(2q))` gibt `d ≥ (1−o(1))·Q/ε` nur für **festes** `ε > 0` (bzw. `u = ω(1)`). Für beschränktes `u` (etwa `u = 1`, `ε = 1/q`) dominiert `+5` und liefert `2(q−4)/7·Q`, nicht `(1−o(1))·qQ`.

5. **Z. 78 (Bemerkung F2) — Mittelwert vs. Maximum (trivial):**
   - `γ = 1 + q/(q+1)²` gilt exakt für die *mittlere* Hamming-Faser (`|K₀| = q^{q+2}/(q+1)²`); für die *größte* Faser gilt `γ ≤ 1 + q/(q+1)²` (bei `q = 3`: `|K₀| = 18`, `γ = 2/3` statt `19/16`).

6. **Z. 163 (§5 Budget) — Quantor „je Tripel“ (trivial):**
   - Die Schranke `≤ 2Cεq^{q−1}` arme Würfel gilt *je Tripel*, der Überschussanteil `≥ 1/(2C) − o(1)` folgt aus F4b zunächst im Mittel über die `C(n,3)` Tripel, also für *mindestens ein* Tripel (was für den Budgetvergleich genügt).

*Nicht geprüft:* CP-SAT-Läufe in `solve.py` (Z. 220–229, im Bericht selbst als „nur laut CP-SAT“ markiert) sowie die vollständige Wiederholung von `check.py` an den zehn `witness/`-Dateien (stattdessen wurden in `verify_h1.py` vier eigene geradeneinfache Mengen und vier eigene Spurfamilien geprüft).

---

### H2 · Vermutung `(SS)` (`STAERKE5_SS_FABLE.md`, Nachtrag 236)

**Urteil: trägt vollständig.** Lemma 1, Satz F, Lemma M, Satz 3, Satz 4 (`(E) + (PN) ⇒ (D3)`), Satz 5 (`PG(2,q)`, `q` ungerade, `2K_{q−1}`), Satz 6 und Lemma Q enthalten keine tragende Lücke.

#### Prüfung der Kernsätze

1. **Lemma 1 (Z. 49–51) — trägt lückenlos:**
   - Für `R ≠ S` auf `(a ∪ b) \ {V}` treffen die `q − 1` Geraden von `S` zu den Punkten von `K` das Oval `O = K ∪ {V, R}` in je einem Punkt von `K` (keine Sekante, weil `S` ergänzt; nicht `V`, weil `K` keine Punkte von `a ∪ b` enthält; höchstens eine durch `R`). Mindestens `q − 2 ≥ 3` Tangenten von `O` durch `S ∉ O` widersprechen Qvist (in ungerader Ordnung hat jeder Außenpunkt 0 oder 2 Tangenten, elementar ohne Desargues).

2. **Satz F (Fahnenzerlegung, Z. 57–67) — trägt lückenlos:**
   - **(a):** `(R2)` liefert je `A ∈ a \ {V}` paarweise punktfremde Bögen zu je `q − 1` der `q(q − 1)` sichtbaren Punkte, also `|S_A| ≤ q`. Wegen `|a \ {V}| = q` und `|S| = q²` gilt `|S_A| = q` für alle `A` und Partition der sichtbaren Punkte. Je zwei Parabeln aus `S⁺` teilen bei gleichem `E` nur `E(K)` (Größe 1), sonst nur Punkte in `K ∩ K′` (Größe `≤ 1`), sind also verschieden (`q ≥ 5`) und bilden ein Parabelnetz.
   - **(b):** Für jede Senkrechte `a′` von `(V, b)` ist `P \ a′` ein Bogen der Form in `(V, {a′, b})`, ergänzt durch `P ∩ a′`. Gleichheit `P \ a′ = P′ \ a′` erzwingt `|P ∩ P′| ≥ q − 1 > 1`, also `P = P′`; die `q²` Bögen teilen paarweise `≤ 1` Punkt (Schicht). Gleicher Punkt auf `a′` erzwingt `(P \ a′) ∩ (P′ \ a′) = ∅` (`(R2)`).
   - **(c):** Wohldefiniertheit von `S ↦ S⁺`, `(𝒩|_a)⁺ = 𝒩`, Disjunktheit von `a`- und `b`-regulär sowie „bogenfremd ⟺ Netze disjunkt“ folgen sämtlich aus Lemma 1 (siehe Hinweis 2 unten). Zahl der regulären Schichten ist `ν(V, a) + ν(V, b)`.

3. **Lemma M (Tangentenpaarung, Z. 79–81) — trägt lückenlos:**
   - Durch `u ∈ Ω_b` gehen genau `q` Parabeln von `𝒩` (`q(q − 1)` Punkte auf den übrigen Senkrechten, je `q − 1` pro Parabel). Jede Gerade `z ∋ u` mit `V ∉ z` hat `q − 1` weitere Punkte in `Ω_b`, die paarweise verschiedene Sekantenparabeln festlegen; exakt `1` Parabel berührt `z` in `u`. Umgekehrt hat jedes Oval `P ∪ {V}` durch `u` die Sekante `Vu` und `q − 1` weitere Sekanten unter den `q` Geraden `z ∌ V`, also genau `1` Tangente. Gilt für jedes `q`.

4. **Satz 3 (Reduktion, Z. 95–108) — trägt lückenlos:**
   - **(a) `(C) ⇒ (PN)`:** Die `q²` Geraden in `Z` und `k` paarweise verträgliche Parabelnetze geben `(k+1)q²` Wörter in `[q]^q` (auf den `q` Senkrechten) mit paarweise höchstens 2 Übereinstimmungen (Gerade/Gerade `≤ 1`, Gerade/Parabel `≤ 2`, gleiches Netz `≤ 1`, verschiedene Netze `≤ 2` nach `(C)`). Alle Wörter sind verschieden (`q ≥ 5 > 2`); Singleton gibt `(k+1)q² ≤ q³`, also `k ≤ q − 1`.
   - **(b) `(TT) ⇒ (PN)`:** Wähle `u ∈ Ω_b`, `z ∋ u` mit `V ∉ z`, und eine Senkrechte `ℓ ∌ u`. Lemma M gibt `k` verschiedene Parabeln `P_i ∈ 𝒩_i` mit `P_i ∩ z = {u}`. Die Punkte `P_i ∩ ℓ` liegen in `ℓ \ {V, z ∩ ℓ}` (Größe `q − 1`) und sind nach `(TT)` paarweise verschieden; also `k ≤ q − 1`.
   - **(c) `(R) ∧ (PN) ⇒ (SS)`:** Partition der bogenfremden Schichten in `a`- und `b`-reguläre (Lemma 1), je höchstens `q − 1` nach Satz F (c) und `(PN)`.
   - **(d) `(R) ∧ (C) ∧ (X) ⇒` höchstens zwei Cliquen der Größe `≤ q − 1`:** Innerhalb einer Fahne gibt `(C)` paarweise Verträglichkeit (erst recht auf den sichtbaren Geraden) und nach (a) Größe `≤ q − 1`; zwischen den Fahnen verbietet `(X)` jede Kante.

5. **Satz 4 (Familien und `(E)`, `(E) ∧ (PN) ⇒ (D3)`, Z. 112–119) — trägt lückenlos:**
   - `N = Z ∪ ℱ` mit Schichtspalte hat `q³` Wörter auf `q` Spalten mit paarweise `≤ 2` Übereinstimmungen, ist also ein `OA(q³; 3, q, q)` (Laguerre-Fastebene).
   - Eine ergänzende `(q+1)`-ste Spalte `e` erzwingt für `z, z′ ∈ Z` mit `e(z) = e(z′)`, dass sie sich nicht sichtbar treffen, also auf `(a ∪ b) \ {V}`. Jede Klasse von `e` auf `Z` hat `≤ q`, also genau `q` Geraden (Partition der sichtbaren Punkte).
   - „Treffen sich auf `a`“ (`∼_a`) ist auf jeder Klasse transitiv, weil eine Gerade `z₂ ∈ Z` die Gerade `a` nur in einem Punkt trifft; analog `∼_b`. Zwei Äquivalenzrelationen, die einen vollständigen Graphen überdecken, erzwingen, dass eine total ist (elementarer Dreizeiler; zudem in `verify_h2.py` für alle Paare bei `m ≤ 5` erschöpfend geprüft). Also ist jede Klasse ein volles Büschel an `a \ {V}` oder `b \ {V}`. Ein Büschel an `A ∈ a \ {V}` und eines an `B ∈ b \ {V}` teilen die Gerade `AB ∈ Z`, also gehören alle Klassen zu derselben Zusatzgeraden (o. B. d. A. `a`), d. h. `e(z) = z ∩ a`.
   - Jede Gerade `z ≠ a` durch `A = e(K)` liegt in `Z` mit `e(z) = e(K)` und trifft `K` höchstens einmal (`A` ergänzt `K`); zwei Bögen derselben Schicht mit gleichem `e` stimmen in Schichtspalte und `e` überein, sind also punktfremd (`(R2)`). Zwei Bögen verschiedener Schichten von `ℱ` stimmen auf den sichtbaren Spalten und `e` (den `q` Senkrechten von `(V, b)`) höchstens zweimal überein (`(C)`).
   - In einer Lokalform `L3` (Nr. 364, `STAERKE5_OHNE_E_FABLE.md` Z. 63–68) teilen Bögen verschiedener Familien höchstens `3 < q − 1` sichtbare Punkte; die `3(q − 1)` Schichten sind also paarweise bogenfremd. Unter `(E)` gehören nach Schubfach zwei der drei Familien zur selben Fahne und liefern nach Satz F (c) `2(q − 1) > q − 1` paarweise disjunkte Parabelnetze, gegen `(PN)`.

6. **Satz 5 (`PG(2,q)`, Z. 125–135) — trägt lückenlos:**
   - **(a):** Kegelschnitte durch `(∞) = [0:1:0]` mit Tangente `ℓ_∞: Z = 0` sind exakt `y = cx² + mx + t`, `c ≠ 0` (auch in Charakteristik 2). Durch `(x₀, v)` gehen genau `q` Parabeln von `𝒩`. Differenzen zweier Polynome verschwinden in `x₀` und sonst nirgends in `𝔽_q`, liegen also in `⟨x − x₀⟩` oder `⟨(x − x₀)²⟩`. Eine Mischung `λ(x − x₀)` und `μ(x − x₀)²` (`λ, μ ≠ 0`) ergibt als Differenz `(x − x₀)(μ(x − x₀) − λ)` mit zweiter Nullstelle `x₀ + λ/μ ≠ x₀` (gilt auch in Charakteristik 2!). Also ist die Fasermenge eine volle Nebenklasse; `p₀ + ⟨(x − x₀)²⟩` enthält ein lineares Polynom (`p₀ − c(x − x₀)²`), Widerspruch. Zweimalige Anwendung an `x₀ ≠ x₁` liefert `𝒩_c ⊆ 𝒩`, und `|𝒩_c| = q² = |𝒩|`. Gilt für jedes `q ≥ 3` (bei `q = 2` fällt `(x − x₀)² = x − x₀` als Funktion zusammen).
   - **(b):** Mit Segre (ungerade Ordnung: jedes Oval ist ein Kegelschnitt) und Transitivität von `PGL(3,q)` auf Fahnen folgt `ν(V, b) = q − 1` an jeder Fahne. `(C)`: Differenz zweier Parabeln aus `𝒩_c, 𝒩_{c'}` (`c ≠ c'`) hat Grad 2, also `≤ 2` Nullstellen. `(TT)`: gemeinsame Tangente `y = αx + β` in `x₀` (senkrechte Geraden sind keine Tangenten) erzwingt Differenz `(c − c')(x − x₀)²`, einzige Nullstelle `x₀`.
   - **(c):** Transitivität von `PGL(3,q)` auf Lagen liefert o. B. d. A. `V = (∞), b = ℓ_∞, a = [x=0]`. Die Kollineation `[X:Y:Z] ↦ [Z:Y:X]`, affin `(x, y) ↦ (1/x, y/x)`, fixiert `(∞)`, vertauscht `ℓ_∞` und `[x=0]` und bildet `cx² + mx + t` auf `c/x + tx + m` ab. Schnittbedingung: `cx³ + (m − m′)x² + (t − t′)x − c′ = 0` hat drei verschiedene Nullstellen `r₁, r₂, r₃ ∈ 𝔽_q*` genau dann, wenn `r₁r₂r₃ = c′/c` (`m, t` dann frei wählbar, `m′ = t′ = 0`). Für `q ≥ 7` verbieten `r₂ = r₁`, `r₂² = α/r₁` (≤ 2) und `r₂ = α/r₁²` höchstens 4 Werte aus `𝔽_q*` (`|𝔽_q*| ≥ 6`). Für `q = 5` liefern die vier 3-Teilmengen von `𝔽_5*` die Produkte `{1, 2, 3, 4}`. Nach Lemma 1 sind alle `2(q − 1)` Schichten paarweise bogenfremd; ihr Graph ist `2K_{q−1}`.

7. **Satz 6, Lemma Q, `PG(2,8)`-Zeuge und Relaxation (§4–§6) — stimmen ebenfalls:**
   - Satz 6 (a)–(c) und Lemma Q sind korrekt (in Lemma Q haben `O, O′` die **zwei** gemeinsamen Punkte `V` und `u` und die zwei gemeinsamen Tangenten `b` und `z`, sodass `2 ≡ 2 (mod 2)` exakt dieselbe Parität für die *weiteren* gemeinsamen Punkte und Tangenten liefert).
   - `PG(2,8)`-Zeuge `y = x²` und `y = c′x⁴ + 1 + c′`: für alle 6 Werte `c′ ∈ 𝔽_8 \ {0, 1}` in `verify_h2.py` bestätigt (beides Parabeln, einzige Tangentenberührung bei `(1, 1)`, zweiter Schnittpunkt bei `x² = (c′+1)/c′`).
   - Relaxation `j = 3` in `PG(2,q)` für `q = 7, 9, 11, 13` (plus Kontrolle `j = 2` für `q = 5, 7, 9, 11`) mit eigenem DFS unabhängig nachgerechnet: exakt `42, 72, 40, 48` Bögen (`18, 24, 30, 36` Kegelschnitte; `24, 48, 10, 12` vollständige `(q−1)`-Bögen), Graphen exakt `q = 7`: zusammenhängend, 159 Kanten, größte Clique 6; `q = 9`: `9 K_8`; `q = 11`: `4 K_{10}`; `q = 13`: `4 K_{12}`.

#### Hinweise zu H2 (alle nicht-tragend, trivial reparierbar)

1. **Z. 92, Z. 98 (Satz 3 (b) / `(TT)`) — Domäne der Fahne `(u, z)`:** Explizit `u ∈ Ω_b` und `V ∉ z` hinzusetzen (wie in Lemma M), da eine Gerade durch `V` stets Sekante und nie Tangente einer Parabel ist.
2. **Z. 67 (Satz F (c)) — Einsatz von Lemma 1 bei „bogenfremd“:** Lemma 1 wird nicht nur für die Wohldefiniertheit von `S ↦ S⁺` und die Trennung `a`-/`b`-regulär benutzt, sondern auch für „zwei `a`-reguläre Schichten mit gemeinsamem Bogen `K` teilen `K ∪ {E(K)}`“ (weil `E(K)` eindeutig ist). Ein kurzer Halbsatz macht das explizit.
3. **Z. 119 (Satz 4) — Transitivität von `∼_a`:** Ein Halbsatz („da `z₂ ∈ Z` die Gerade `a` in nur einem Punkt trifft, ist `∼_a` transitiv“) macht den Beweis noch klarer.
4. **Z. 119 (Satz 4) — „disjunkt“ bei Familien:** Gemeint ist disjunkt *als Mengen von Bögen* (folgt aus `(L-ii)` mit `q − 1 ≥ 4 > 3` in Nr. 364), sodass die `2(q − 1)` Schichten paarweise bogenfremd sind.
5. **Z. 131 (Satz 5 (a)) — Rückrichtung und `q = 2`:** Dass jedes `𝒩_c` (`c ≠ 0`) tatsächlich ein Parabelnetz ist, ist ein Einzeiler (Differenz hat Grad ≤ 1, also ≤ 1 Nullstelle); ein Hinweis auf `(x − x₀)² = x − x₀` bei `q = 2` erklärt die Schärfe von `q ≥ 3`.
6. **Z. 145 (Satz 6 (c)) — freier Angriff von `E_V` auf Parabeln:** Ein Halbsatz („eine Elation in `E_V`, die `P` festlässt, fixiert `P ∩ a` und `P ∩ s` für eine sichtbare Gerade `s`, ist also `id`“) sichert explizit die Bahngröße `q²`.

*Nicht geprüft:* `tw27`, Dickson 81 und Coulter–Matthews 81, vollständige Aufzählung aller 5950 Netze von `PG(2,8)`, Relaxation für `q ≥ 17` und `j = 4`, Vollständigkeit der Schichtlisten (Nr. 368, 369) sowie die Literaturangaben (Segre 1955, Größen vollständiger `(q−1)`-Bögen).

---

## Teil 2 · Was sich ergibt (höchstens drei vermutete Punkte, keine ausgeführten Beweise)

1. **(H1 — MDS-Spuren mit `Q′ ≥ 3q/2`) Nicht-uniforme Spuren jenseits von `B(q/Q′)²`:** Das Beispiel `(q, Q′) = (4, 8)` erreicht `|K₀| = B/2` statt des Mittelwerts `B/4`. Zu prüfen wäre (als endlicher Test bzw. Schranke), ob lineare Spuren bei `Q′ = 2q` (`q = 2^a`, `𝔸_i` `𝔽_2`-Unterraum) stets auf `|K₀| ≤ B/2` beschränkt bleiben und ob *nichtlineare* MDS-Codes über `Q′ ≈ 3q/2` Spuren der Größe `(1−ε)B` mit stark konzentriertem Würfeldefekt liefern können.
2. **(H1 — Lemma E / `(E1)`) Gewichtete Defektkopplung über Flächen:** Da `(E1)` nur von `Y(F) = Σ_l min(|R ∩ F|, u(c_l(F)))` abhängt, wäre die nächste Vermutung eine Kopplung zwischen dem `u`-Defekt und der Zahl *schwerer* Zeilen innerhalb desselben Würfels (statt nur `|R ∩ F|`). Als erster kleiner Test bietet sich an, diese Größe an den `(q, Q′) = (4, 7)`-Zeugen und im Schnitt-LP zu messen.
3. **(H2 — Satz 5 (a) ohne Regularität) „Jede Schicht in `PG(2,q)` ist regulär“ für alle ungeraden `q`:** Der Beweis von Satz 5 (a) erzwingt für Kegelschnitte derselben Fahne die Differenzgerade `⟨x − x₀⟩`. Vermutung: Eine entsprechende Fallunterscheidung über die drei möglichen Differenzgeraden (für `a`-reguläre, `b`-reguläre und ggf. weitere Typen von `q`-Bögen nach Segre) könnte `(R)` in `PG(2,q)` ohne Rechnung für alle ungeraden `q` entscheiden — oder genau diejenige Mischkonfiguration freilegen, die auch in nicht desarguesschen Ebenen zu erwarten ist.

---

## Reproduktion

```bash
cd scripts/fernziel/gegenlese_helium_h1_h2
sha256sum -c SHA256SUMS
./run_all.sh | diff -u output.txt -
```

- Laufzeit: unter 5 s (Python 3.12.16 stdlib, ohne externe Pakete, ein Prozess, deterministisch).
- SHA-256 `output.txt`: `41d7157e414b71e6ac15d41b624f71947b43f692db22073b8bf83b09bae211c9` (geführt in `scripts/fernziel/gegenlese_helium_h1_h2/SHA256SUMS`).

## Credit

Gegenstand H1: Claude Code / Anthropic (`LEMMA_Z_FC0.md`, Nachtrag 235), aufbauend auf Nr. 139, 141, 302, 370, 371. Gegenstand H2: Claude Code / Anthropic (`STAERKE5_SS_FABLE.md`, Nachtrag 236), aufbauend auf Nr. 364, 367–369. Diese Fremdgegenlese (Belegart C) samt unabhängigen Python-Prüfern `verify_h1.py` und `verify_h2.py`: Helium (Antigravity).
