Außerhalb der Stufen — unabhängige Gegenlese, kein eigenmächtiger Registerstatus.

# Gegenlese KOPPLUNG-686: CAN(6,8,6) ≥ 49942

**Datum:** 16.12.2026. **Modell:** Gemini 4 Hydrogen (Reasoning: hoch). **Lesestand:** `Justus42/covering-arrays-theory`, `main` bei [`2ebfbbcabea7025332dbb27883ae0aa6142c8725`](https://github.com/Justus42/covering-arrays-theory/commit/2ebfbbcabea7025332dbb27883ae0aa6142c8725) (nach Merge von `#460`). **Branch:** `gemini/gegenlese-kopplung-686`. `docs/THEOREMS.md`, `docs/fernziel/R3_TQ_KOPPLUNG_686_OPUS.md` und `scripts/fernziel/kopplung686/` wurden nicht verändert.

## 0. Urteil

| Prüfpunkt | Urteil | Ergebnis |
|---|---|---|
| A.1 Lokale Identität `(I₆)`/`(I′₆)`, `k_C = 0` und `k_C ≥ 10` | **hält** | Vollständiger Handbeweis einschließlich aller Koeffizienten und Vorzeichen. |
| A.2a Endliche Restprüfung `k_C = 1…9` (eigener C++17-Enumerator, Schranken (P1) & (P2), Symmetrie) | **hält** | Eigener C++17-Code [`gegenlese686.cpp`](../../scripts/fernziel/kopplung686_gegenlese/gegenlese686.cpp) beendet alle `k = 1…9` (`0` Verletzungen von `(K6)`); alle neun Minima `336, 504, 567, 672, 875, 1200, 1469, 1682, 1839` exakt reproduziert; alle Zeugen direkt im 216-Punkte-Würfel nachgezählt; zusätzliche P1-only-Ablation ohne `(P2)` bestätigt `k = 1…8` (`0` Verletzungen). |
| A.2b Symmetriereduktion R3b in `enum686.c` und Normalform in `bf686.cpp` | **hält** | Beide Reduktionen vollständig nachbewiesen (kein Bahnenverlust). |
| A.2c Zählkonvention `cand` / `full` / `pass` / `under` | **hält** | In der Lieferung §4.1 korrekt erklärt (`cand` zählt Blätter vor dem Lochfilter). Unterschiedliche Rohzahlen gegenüber `enum686.c` rühren von der Prüfstelle von `(P2)` und der Stabilisator-Ordnung her; `under = 0` und alle Minima stimmen exakt überein. |
| A.2d Explizite Mengenformel für `S₂(6)` in §4.4 | **hält mit Korrektur (Text)** | In §4.4 steht `S = {(0,i,i) : i < 5} ∪ {(x,0,z_x) : x = 1…5}`; dort fehlt die Ebene `y = 5` (Loch!). Der tatsächliche Zeuge in §4.3 (`k = 4`, `100804020100 ...`) ist `{(0,i+1,i) : i < 5} ∪ {(x,0,z_x)}`, der lochfrei ist und exakt `Z = 24, r = T = 0, V₁ = 54, L = 672` ergibt. |
| A.3 Globale Bilanz `(B₆)`, Summation `Z + G − 6R ≥ 56d`, Schluss `d ≥ 3286`, `N ≥ 49942` | **hält** | Handbeweis und exakte Rationalrechnung (`Fraction`) bestätigt; `71·3285 = 233235 < 233280 ≤ 233306 = 71·3286`. |
| B Optimalität der Methode (§6, Nr. 226) am gebrochenen Punkt `d* = 233280/71` | **hält** (mit Präzisierung) | Der gebrochene Punkt erfüllt alle exakten globalen Identitäten sowie die Summe jeder lokalen linearen Ungleichung in den summierbaren Kennzahlen `(Z_C, T_C, r_C, V₀, V₁, V₂, k_C, 1)`, die an Transversale und `S₂(6)` gilt (sein Schnittmittel ist deren Konvexkombination mit Gewicht `θ = 15/142 ∈ [0,1]`). |

**Gesamtergebnis:** Die lokale Ungleichung `(K6)` gilt für jeden lochfreien Dreischnitt `C ⊆ [6]^3`, die globale Bilanz liefert **`CAN(6,8,6) ≥ 49942` für beliebige Arrays** (ohne Klasse `(a)`, Geradeneinfachheit oder `ρ₆`). Die Abbruchregel musste nicht ausgelöst werden (`k = 1…9` komplett geprüft).

**Belegart-Empfehlung:**
- **Nr. 225 (`CAN(6,8,6) ≥ 49942`):** **C → B** (Handbeweis + zwei Programme der Lieferung + unabhängige Reproduktion mit eigenem C++17-Enumerator über alle `k = 1…9`, selbst begründeten Schranken (P1) und (P2), direkter Würfel-Nachzählung und eigener P1-only-Ablation für `k = 1…8`; kein formalisiertes Zertifikat).
- **Nr. 226 (`c = 6` maximal und Optimalität innerhalb der Methode):** **C → B** (mit der Präzisierung der Ungleichungsklasse auf lineare Ungleichungen in `(Z_C, T_C, r_C, V_j, k_C, 1)`).
- Nicht Gegenstand dieser Gegenlese: Kontrollarrays `CA_RS7`/`CA_PAR`/`ctrl686.c` (§7.1), Literaturabgleich (Nachtrag 57), Vorhersage `q = 7`.

## 1. Quellen und Abgrenzung der unabhängigen Rechnung

- Geprüfte Lieferung: [`docs/fernziel/R3_TQ_KOPPLUNG_686_OPUS.md`](R3_TQ_KOPPLUNG_686_OPUS.md) (§§0–9).
- Vorlagen: [`docs/fernziel/R3_TQ_GEGENLESE_KOPPLUNG_575_CHATGPT.md`](R3_TQ_GEGENLESE_KOPPLUNG_575_CHATGPT.md), Nachtrag 58 und 60 in [`docs/fernziel/R3_TQ_ABNAHME_2_CLAUDE.md`](R3_TQ_ABNAHME_2_CLAUDE.md).
- Die Skripte unter [`scripts/fernziel/kopplung686/`](../../scripts/fernziel/kopplung686/) (`enum686.c`, `bf686.cpp`, `bilanz686.py`, `out/`) wurden **erst nach Abschluss aller eigenen Rechenläufe** (`out_c6.txt`, `out_minima.txt`, `out_c7.txt`, `out_c6_nop2_k1_8.txt`, `out_witnesses.txt`, `out_bilanz.txt`) eingesehen, ausschließlich zum Zähl- und Beweisabgleich. Kein Repo-Code wurde kopiert, eingebunden oder ausgeführt.

## 2. Teil A.1 – Handprüfung der lokalen Identität `(I₆)`, `k_C = 0` und `k_C ≥ 10`

Sei `C ⊆ [6]^3` ein lochfreier Dreischnitt mit `m = |C| = 6 + k_C` (`k_C ≥ 0`). Jede der 18 Koordinatenebenen `F` enthält `m_F ≥ 1` Punkte und `a_F, b_F ∈ {1,…,6}` belegte Zeilen- bzw. Spaltenwerte. Da `(6 − m_F)(m_F − 1) ≥ 0` für `1 ≤ m_F ≤ 6` und `a_F b_F ≤ 36 < 7m_F − 6` für `m_F > 6`, gilt stets `δ_F := 6(m_F − 1) − (a_F b_F − m_F) = 7m_F − 6 − a_F b_F ≥ 0`. Jede der drei Geradenrichtungen hat `∑ (s_ℓ − 1)_+ = m − L_dir`, sodass `3m − r_C` der 108 Achsgeraden belegt sind (`r_C = ∑_ℓ (s_ℓ − 1)_+`).

1. **Inzidenzzählung (belegte Gerade, unbesetzter Punkt darauf):** Jede belegte Gerade mit `s_ℓ` Punkten trägt `6 − s_ℓ` leere Punkte. Summiert über alle `3m − r_C` belegten Geraden (da jeder der `m` Punkte in `C` auf genau drei belegten Geraden liegt):
   $$V_1 + 2V_2 + 3T_C = 6(3m - r_C) - 3m = 15m - 6r_C = 90 + 15k_C - 6r_C.\tag{a}$$
2. **Inzidenzzählung (unbesetzter Punkt, Paar belegter Achsgeraden dadurch):** Ein unbesetzter Punkt mit `j` belegten Geraden bildet `C(j, 2)` geordnete Schnittpaare in der eindeutigen gemeinsamen Koordinatenebene `F`. In `F` gibt es genau `a_F b_F − m_F = 6(m_F − 1) − δ_F` solcher leeren Kreuzungen. Da jede der drei Ebenenklassen `C` in 6 Ebenen zerlegt (`∑_{F ∥ dir} (m_F − 1) = k_C`), folgt:
   $$V_2 + 3T_C = \sum_F (a_F b_F - m_F) = 18k_C - Z_C.\tag{b}$$
3. **Elimination `(a) − 2(b)`:**
   $$V_1 - 3T_C = 90 - 21k_C - 6r_C + 2Z_C \quad \Longleftrightarrow \quad 2Z_C = 21k_C - 90 + 6r_C + V_1 - 3T_C.\tag{I₆}$$
4. **Skalierung auf `L_C := 28Z_C + 63T_C − 48r_C`:** Multiplikation von `(I₆)` mit 14 gibt `28Z_C = 294k_C − 1260 + 84r_C + 14V_1 − 42T_C`, also:
   $$L_C - 168k_C = 126k_C - 1260 + 36r_C + 14V_1 + 21T_C.\tag{I′₆}$$

Alle Zusatzkoeffizienten `36, 14, 21` sind positiv. Für `k_C ≥ 10` folgt sofort `L_C − 168k_C ≥ 126(k_C − 10) ≥ 0`. Für `k_C = 0` (`m = 6`) hat jede der 18 Ebenen genau `m_F = 1` Punkt (`δ_F = 0`, `Z_C = 0`, `r_C = 0`), und zwei belegte Geraden verschiedener Richtung durch einen leeren Punkt würden zwei Punkte in ihrer gemeinsamen Ebene verlangen, also `T_C = V_2 = 0` und `L_C = 0 = 168·0` (in `(I′₆)`: `V_1 = 90`, `14·90 = 1260`). **Urteil A.1: hält.**

## 3. Teil A.2 – Unabhängige Restprüfung `k_C = 1…9` und eigene Begründung von `(P1)`, `(P2)`

### 3.1 Eigene Herleitung der Kostenschranke `(P1)` und der Identitätsschranke `(P2)`

- **Kostenschranke `(P1)`:** Jede Gerade liegt in genau zwei Koordinatenebenen. Eine Ebene `F` mit `n_F` Punkten hat `2n_F − a_F − b_F` Geradenwiederholungen. Setzt man `w(F) := 7δ_F − 6(2n_F − a_F − b_F) = 37n_F − 42 − 7a_F b_F + 6a_F + 6b_F`, so summiert sich dies über alle drei Ebenenklassen zu `W_x + W_y + W_z = 7Z_C − 12r_C`, und:
  $$L_C = 4(W_x + W_y + W_z) + 63T_C.$$
  Bei festem `n ≥ 1` ändert sich `w` bei Erhöhung von `a` um 1 um `6 − 7b ≤ −1` (ebenso für `b`), sodass das Minimum bei `a = b = min(n, 6)` liegt: `w_min(n) = 7(n−1)(6−n)` für `1 ≤ n ≤ 6` und `37(n−6)` für `n > 6` (stets `≥ 0`). Durch Achsenvertauschung wählen wir `W_x ≤ W_y, W_z`, womit wegen `T_C ≥ 0` gilt:
  $$L_C \ge 12 W_x \implies W_x \le \lfloor M / 12 \rfloor$$
  für jedes Ziel `L_C ≤ M` (für `L_C < 168k` also `W_x ≤ 14k − 1`, i. e. `13, 27, 41, 55, 69, 83, 97, 111, 125`).
- **Identitätsschranke `(P2)` (eigene Begründung):** Seien die `x`-Ebenen für `x ∈ I` bereits gesetzt und noch `j = (6 + k) − ∑_{x ∈ I} n_x` Punkte in den restlichen `x`-Ebenen zu setzen; `U_I = ⋃_{x ∈ I} S_x ⊆ [6]^2` sei die bisherige `yz`-Projektion, `U = ⋃_{x=0}^5 S_x` die endgültige. Es gilt `U_I ⊆ U` und `|U ∖ U_I| ≤ j`. Aus `(I′₆)` folgt:
  1. `r_C ≥ r_I := ∑_{x ∈ I}(2n_x − a_x − b_x) + ∑_{c ∈ U_I} (#{x ∈ I : c ∈ S_x} − 1)`, da gesetzte `y`/`z`-Geraden feststehen und `x`-Geraden durch weitere Punkte nur wachsen (`(s−1)_+` monoton).
  2. Alle leeren Punkte `(x, c)` mit `x ∉ I` tragen `≥ 0` zu `14V_1 + 21T_C` bei und dürfen weggelassen werden. Für `x ∈ I` und `c ∉ S_x` ist die Zahl `ℓ(x, c) ∈ {0, 1, 2}` der belegten `y`/`z`-Geraden in Ebene `x` bereits endgültig; die `x`-Gerade ist genau dann belegt, wenn `c ∈ U`. Somit trägt `(x, c)` für `c ∈ U` bei `ℓ = 0` den Wert `14`, bei `ℓ = 2` den Wert `21` (sonst `0`), und für `c ∉ U` bei `ℓ = 1` den Wert `14` (sonst `0`).
  3. Summiert über `x ∈ I` mit `c_ℓ(c) := #{x ∈ I : c ∉ S_x, ℓ(x, c) = ℓ}` ist der Beitrag von `c ∈ U_I` exakt `14c₀(c) + 21c₂(c)`. Für `c ∉ U_I` beträgt er `14c₁(c)`, falls `c ∉ U`, und fällt bei `c ∈ U ∖ U_I` höchstens um `(14c₁(c) − 14c₀(c) − 21c₂(c))_+`. Da höchstens `j` Zellen zu `U ∖ U_I` gehören, folgt:
     $$L_C \ge 294k - 1260 + 36r_I + \sum_{c \in U_I}(14c_0(c) + 21c_2(c)) + \sum_{c \notin U_I}14c_1(c) - \mathrm{top}_j\big\{(14c_1 - 14c_0 - 21c_2)_+(c) : c \notin U_I\big\}.$$
  Mit Faktor `2` ergibt sich wörtlich die Ungleichung aus §3.2 der Lieferung. Am Blatt (`j = 0`) stimmt die Schranke exakt mit `L_C` überein (im eigenen Code per `assert` an jedem `pass`-Blatt geprüft).

### 3.2 Eigene Symmetriereduktion und Abgleich der Reduktionen von A und B

- **Eigene Implementierung ([`gegenlese686.cpp`](../../scripts/fernziel/kopplung686_gegenlese/gegenlese686.cpp)):**
  - `x`-Ebenen nach Größe nicht steigend sortiert (`n₀ ≥ … ≥ n₅ ≥ 1`). Für `k ≤ 9` gilt `m ≤ 15`, also `n₁ ≤ ⌊(15−4)/2⌋ = 5`; die 36-Bit-Masken `pats[n]` werden daher nur für `n ≤ 5` per Gosper-Hack aufgebaut.
  - `firsts[n]` (`n = 1…10`) erzeugt direkt zeilensortierte Matrizen (`r₀ ≥ … ≥ r₅`) und behält genau das eindeutige Minimum jeder Bahn unter `H = (S₆ × S₆) ⋊ ⟨y↔z⟩` (explizite Schleife über alle 1440 Paare `(t, σ)` mit Zeilensortierung).
  - Für Ebene 1 (`i = 1`) wird die minimale Maske unter `Stab_H(P₀)` gefiltert: Zu jedem stabilisierenden `(t, σ)` werden die Zeilen von `σ(P₁^t)` innerhalb jedes konstanten Zeilenblocks von `P₀` absteigend sortiert (eindeutiges Maskenminimum über alle gültigen Zeilenpermutationen, ohne Aufzählung von bis zu `5! = 120` Zeilenpermutationen je `(t, σ)`).
  - Für `i ≥ 2` bei `sz[i] == sz[i−1]` wird `p.mask ≥ pick[i−1].mask` verlangt (für `i = 2` nach Wahl des global minimalen `(j*, h*) ∈ {j ≥ 1 : sz[j] = sz[1]} × Stab_H(P₀)` verlustlos).
  - Blattbewertung unabhängig über Paarprojektionsgrade `nx[y], nz[z], degy[y], degz[z]` und Rechteckschnitte `rect_x & uni`, mit `assert` für `L == 4(W_x+W_y+W_z) + 63T` und `(I′₆)` (über direkte Bitmasken-Bestimmung von `V₁`).
- **Prüfung der offenen Punkte aus §9 der Lieferung:**
  - *R3b in `enum686.c`:* Verlustlos, da man für jede Bahn `P₀` kanonisch wählt, anschließend das Minimum über `Stab_H(P₀)` und alle Positionen `j ≥ 1` mit `sz[j] = sz[1]` an Position 1 setzt (damit sind alle weiteren Ebenen derselben Größe automatisch `≥ P₁`) und ab Position 2 blockweise sortiert.
  - *Normalform in `bf686.cpp`:* Jede Matrix lässt sich durch (1) ggf. Transposition auf `R ≥_lex C` (sortierte Zeilen-/Spaltengrade), (2) Spaltenpermutation auf `cdg[0] ≥ … ≥ cdg[5]` (erhält `R` und `C`), (3) Zeilenpermutation auf nicht fallende Zeilenwerte (erhält Spaltengrade `cdg` und `R, C`) in die Normalform überführen; ab Position 1 wird nach Größe/Maske sortiert. Verlustlos.

### 3.3 Ergebnisse und Tabellenvergleich (Zählkonvention)

**Zählkonvention:** In `enum686.c` und `bf686.cpp` zählt `cand` alle erreichten Blätter **vor** dem Lochfilter; `full` zählt die lochfreien Blätter (`A = B = 63`); `pass` zählt die lochfreien Blätter mit `W_x ≤ W_y, W_z`; `under` zählt die Blätter in `pass` unter der jeweiligen Schwelle (`L < 168k` im Hauptlauf, `L ≤ M_k` im Minima-Lauf). In `gegenlese686.cpp` entspricht `raw` genau `cand`; im Minima-Lauf prüft `strict_under` zusätzlich `L < M_k`.

**Hauptlauf `c = 6` (`L < 168k`) und P1-only-Ablation ohne `(P2)` (`k = 1…8`):**

| `k` | Budget `W_x` | Opus A `cand/full/pass/under` | Opus B `cand/full/pass/under` | Eigen (P1+P2) `raw/full/pass/under` | Opus A ohne (P2) `cand/under` | Eigen ohne (P2) `raw/full/pass/under` |
|---:|---:|---|---|---|---|---|
| 1 | 13 | 0 / 0 / 0 / **0** | 0 / 0 / 0 / **0** | 0 / 0 / 0 / **0** | 0 / **0** | 0 / 0 / 0 / **0** |
| 2 | 27 | 0 / 0 / 0 / **0** | 0 / 0 / 0 / **0** | 0 / 0 / 0 / **0** | 0 / **0** | 0 / 0 / 0 / **0** |
| 3 | 41 | 0 / 0 / 0 / **0** | 0 / 0 / 0 / **0** | 0 / 0 / 0 / **0** | 0 / **0** | 0 / 0 / 0 / **0** |
| 4 | 55 | 3 / 0 / 0 / **0** | 496121 / 176215 / 176215 / **0** | 4856 / 1128 / 1128 / **0** | 205507 / **0** | 180988 / 62272 / 62272 / **0** |
| 5 | 69 | 0 / 0 / 0 / **0** | 4943772 / 2874266 / 2857478 / **0** | 1132 / 1092 / 1090 / **0** | 2653130 / **0** | 2580430 / 1311124 / 1310441 / **0** |
| 6 | 83 | 0 / 0 / 0 / **0** | 2339365 / 2295315 / 2274025 / **0** | 0 / 0 / 0 / **0** | 9474627 / **0** | 9443950 / 6501936 / 6499956 / **0** |
| 7 | 97 | 0 / 0 / 0 / **0** | 9370 / 9370 / 7810 / **0** | 0 / 0 / 0 / **0** | 154915222 / **0** | 152017713 / 119594038 / 119574732 / **0** |
| 8 | 111 | 0 / 0 / 0 / **0** | 0 / 0 / 0 / **0** | 0 / 0 / 0 / **0** | 2441223184 / **0** | 2347902192 / 2143870902 / 2143586482 / **0** |
| 9 | 125 | 0 / 0 / 0 / **0** | 0 / 0 / 0 / **0** | 0 / 0 / 0 / **0** | 23869837593 / **0** | *(k=1…8 gerechnet; k=9 mit P2 geprüft)* |

**Exakte Minima (`L ≤ M_k`, `strict_under = 0` für alle `k = 1…9`) und Negativkontrolle `c = 7` (`L < 196k`):**

| `k` | `M_k` | Opus A `cand/full/pass/under` | Opus B `under` | Eigen `raw/full/pass/under` (`strict_under`) | Eigen `c=7` `under` (Opus A `c=7`) | Eigen-Zeuge (6 `x`-Ebenen in Hex, Bit `6y+z`) |
|---:|---:|---|---|---|---:|---|
| 1 | **336** | 149306 / 543 / 543 / 543 | 1776 | 4293 / 423 / 423 / 351 (`0`) | 0 (0) | `000000042 000000004 000001000 000200000 010000000 800000000` |
| 2 | **504** | 74258 / 76 / 76 / 76 | 216 | 19926 / 2833 / 2833 / 46 (`0`) | 0 (0) | `000001084 000000008 000000010 000040000 001000000 800000000` |
| 3 | **567** | 700 / 3 / 3 / 3 | 12 | 30059 / 5796 / 5796 / 1 (`0`) | 1 (3) | `000042108 000000001 000000010 000000020 001000000 040000000` |
| 4 | **672** | 12 / 9 / 9 / 9 | 10 | 5609 / 1443 / 1443 / 4 (`0`) | 4 (9) | `001084210 000000020 000000800 000020000 000800000 800000000` |
| 5 | **875** | 2 / 2 / 2 / 2 | 12 | 2334 / 1593 / 1582 / 2 (`0`) | 39 (39) | `042108420 000000001 000000002 000000004 000000008 000000010` |
| 6 | **1200** | 2 / 2 / 2 / 2 | — | 7564 / 6012 / 5934 / 2 (`0`) | 0 (0) | `041084230 000000001 000000001 000000002 000000004 000000008` |
| 7 | **1469** | 2 / 2 / 2 / 2 | — | 5443 / 4533 / 4499 / 2 (`0`) | 0 (0) | `041042138 000000001 000000001 000000001 000000002 000000004` |
| 8 | **1682** | 2 / 2 / 2 / 2 | — | 2437 / 2377 / 2368 / 2 (`0`) | 0 (0) | `0410410bc 000000001 000000001 000000001 000000001 000000002` |
| 9 | **1839** | 1 / 1 / 1 / 1 | — | 36 / 36 / 36 / 1 (`0`) | 0 (0) | `04104107e 000000001 000000001 000000001 000000001 000000001` |

*(Hinweis zur Differenz der Roh-/Trefferzahlen: `gegenlese686.cpp` verwendet `r₀ ≥ … ≥ r₅` als Zeilenordnung, `enum686.c` hingegen `key6` und zudem eine andere Stellenordnung beim Stabilisator; ferner prüft `enum686.c` die `(P2)`-Schranke beim Übergang in die Tiefe, `gegenlese686.cpp` am Knoteneintritt für `i ≤ 5` und wendet bei `k = 4` eine frühe Lochmachbarkeits-Prüfung `pc(A)+rem ≥ 6` an. Die exakten Minima und `strict_under = 0` bzw. `under = 0` bei `c = 6` sind in allen Läufen identisch.)*

### 3.4 Direkte Nachzählung im 216-Punkte-Würfel und Textkorrektur zu `S₂(6)`

[`verify_witnesses.py`](../../scripts/fernziel/kopplung686_gegenlese/verify_witnesses.py) zählt sowohl alle 9 eigenen Zeugen (`out_minima.txt`) als auch alle 9 Zeugen aus §4.3 der Lieferung direkt über die 216 Punkte, 18 Ebenen und 108 Achsgeraden in `[6]^3` nach (ohne Gewichts- oder Projektionsformeln). Alle 18 Zeugen sind lochfrei und liefern exakt:

- `k = 1`: `Z = 12, r = 0, T = 0, V₁ = 93, V₂ = 6, V₀ = 110, L = 336`
- `k = 2`: `Z = 18, r = 0, T = 0, V₁ = 84, V₂ = 18, V₀ = 106, L = 504`
- `k = 3`: `Z = 18, r = 0, T = 1, V₁ = 66, V₂ = 33, V₀ = 107, L = 567`
- `k = 4`: `Z = 24, r = 0, T = 0, V₁ = 54, V₂ = 48, V₀ = 104, L = 672`
- `k = 5`: `Z = 20, r = 0, T = 5, V₁ = 40, V₂ = 55, V₀ = 105, L = 875`
- `k = 6`: `Z = 39, r = 3, T = 4, V₁ = 36, V₂ = 57, V₀ = 107, L = 1200`
- `k = 7`: `Z = 56, r = 6, T = 3, V₁ = 28, V₂ = 61, V₀ = 111, L = 1469`
- `k = 8`: `Z = 71, r = 9, T = 2, V₁ = 16, V₂ = 67, V₀ = 117, L = 1682`
- `k = 9`: `Z = 84, r = 12, T = 1, V₁ = 0, V₂ = 75, V₀ = 125, L = 1839`

**Korrektur (Text) zu §4.4 (`S₂(6)`):** Die wörtliche Menge `S = {(0,i,i) : i < 5} ∪ {(x,0,z_x) : x = 1…5}` mit `z_x ∈ {0,1,2,3,5}` hat ein Loch in der Ebene `y = 5` (beide Teile nutzen nur `y ∈ {0,1,2,3,4}`). Der tatsächliche `k = 4`-Zeuge aus §4.3 (`100804020100 000000000001 … 000000000020`) lautet **`S = {(0, i+1, i) : i < 5} ∪ {(x, 0, z_x) : x = 1…5}`** (`z_x ∈ {0,1,2,3,5}`, alternativ im ersten Teil `(0,i,i)` und im zweiten `y = 5`); dieser ist lochfrei und liefert direkt nachgezählt `Z = 24, r = T = 0, V₁ = 54, L = 672`. **Urteil A.2: hält (mit dieser Textkorrektur in §4.4).**

## 4. Teil A.3 – Globale Bilanz und Schluss auf `CAN(6,8,6) ≥ 49942`

Sei `A ⊆ [6]^8` nach Streichen identischer Zeilen (erhält Stärke 6, verkleinert `N` höchstens) mit `N = |A| = 6^6 + d = 46656 + d`. Alle `28 · 6^6` 2-Flächen und alle `56 · 6^5 = 435456` Dreischnitte sind belegt bzw. lochfrei (`k_C ≥ 0`).

1. **Globale Bilanz `(B₆)`:** Es gibt `8N − R` belegte Achsgeraden, jede mit `6 − |A ∩ ℓ|` Außenpunkten, also `∑_{w ∉ A} t(w) = 6(8N − R) − 8N = 40N − 6R`. Mit `X = ∑_{w ∉ A} C(t,2)`, `G = ∑_{t ≥ 1} C(t−1,2)` und `H_0 = #{t = 0}` folgt wegen `C(t,2) − C(t−1,2) = t − 1`:
   $$X - G = (40N - 6R) - (6^8 - N - H_0) = 41N - 1679616 - 6R + H_0.$$
   Andererseits zählt `X = ∑_F (a_F b_F − m_F) = ∑_F (6(m_F − 1) − δ_F) = 6·28d − Z = 168d − Z`. Mit `41·46656 − 1679616 = 5·46656 = 233280` entsteht:
   $$168d - Z - G = 233280 + 41d - 6R + H_0 \quad \Longleftrightarrow \quad 127d = 233280 + Z + G - 6R + H_0.\tag{B₆}$$
2. **Summation von `(K6)`:** Exakte Vielfachheiten: `∑_C k_C = 56d`, `∑_C Z_C = 6Z`, `∑_C r_C = 21R`, und `∑_C T_C = ∑_{w ∉ A} C(t(w), 3) ≤ (8/3)G` (da `t ≤ 8` und `C(t,3) = (t/3)C(t−1,2)` für `t ≥ 3`, `0` für `t ≤ 2`). Summiert man `(K6)` dividiert durch 28 (`Z_C + (9/4)T_C − (12/7)r_C ≥ 6k_C`) über alle 435 456 Dreischnitte, folgt mit `(9/4)·(8/3) = 6` und `(12/7)·21 = 36`:
   $$6Z + 6G - 36R \ge 336d \quad \Longleftrightarrow \quad Z + G - 6R \ge 56d.$$
3. **Untergrenze:** Mit `H_0 ≥ 0` in `(B₆)` ergibt sich `127d ≥ 233280 + 56d`, also `71d ≥ 233280`. Da `71·3285 = 233235 < 233280 ≤ 233306 = 71·3286`, folgt `d ≥ 3286` und `N ≥ 46656 + 3286 = 49942` (auch in [`check_bilanz_opt.py`](../../scripts/fernziel/kopplung686_gegenlese/check_bilanz_opt.py) exakt in `Fraction` bestätigt). **Urteil A.3: hält.**

## 5. Teil B – Kurze Prüfung des Optimalitätsarguments (§6, Nr. 226)

Gesetzt wird der gebrochene Punkt `d* = 233280/71`, `N* = 46656 + d* = 3545856/71`, `R = G = H₀ = 0`, `n_t = 0` für `t ∉ {1, 2}`, `n₂ = 41N* − 6^8 = 26127360/71 > 0`, `n₁ = 6^8 − N* − n₂ = 89579520/71 > 0` und `Z = 56d* = 13063680/71`.

1. **Exakte globale Identitäten:** In [`check_bilanz_opt.py`](../../scripts/fernziel/kopplung686_gegenlese/check_bilanz_opt.py) mit `Fraction` nachgeprüft: `n₁ + n₂ = 6^8 − N*`, `n₁ + 2n₂ = 40N*`, `X = n₂ = 168d* − Z`, `∑ T_C = 0 = (8/3)G`, `127d* = 233280 + Z + G − 6R + H₀` sowie `∑_C V₂ = 6n₂`, `∑_C V₁ = 21n₁ + 30n₂`, `∑_C V₀ = 35n₁ + 20n₂`.
2. **Jede lokale lineare Ungleichung an Transversale und `S₂(6)`:** Über `(a)`, `(b)` und `V₀ + V₁ + V₂ + T_C = 210 − k_C` ist jede lineare Ungleichung in den global summierbaren Kennzahlen `(Z_C, T_C, r_C, V₀, V₁, V₂, k_C, 1)` äquivalent zur Form `aZ_C + αT_C − βr_C + γ ≥ c′k_C`. Gilt sie an der Transversale (`γ ≥ 0`) und an `S₂(6)` (`24a + γ ≥ 4c′`), so besitzt der gebrochene Punkt pro Schnitt exakt das Gewichtsmittel der Konvexkombination `(1 − θ)·Transversale + θ·S₂(6)` mit `θ = (56d*)/(4·435456) = 15/142 ∈ [0, 1]` (geprüft für alle `(k_C, Z_C, T_C, r_C, V₀, V₁, V₂)`). Insbesondere summiert sich die Ungleichung über alle 435 456 Schnitte zu `56d*(6a − c′) + 435456γ ≥ 0` (für `c′ > 6a` mindestens `(c′ − 6a)(4·435456 − 56d*) = (c′ − 6a)·110605824/71 > 0`).

**Urteil Teil B: hält** (mit der Präzisierung, dass lokale Ungleichungen in den global summierbaren Schnittkennzahlen `(Z_C, T_C, r_C, V_j, k_C, 1)` betrachtet werden; schnittübergreifende Kompatibilität oder nichtlineare Schranken wie `H₀ > 0` liegen außerhalb der Methode).

## 6. Laufzeiten, Reproduktion und SHA-256

Hardware der Gegenlese: Intel Xeon @ 2,30 GHz, 4 Kerne (1 Thread genutzt), GCC 13.3 (`-O3 -Wall -Wextra -march=native -std=c++17`), Assertions aktiviert (kein `-DNDEBUG`), Python 3.12.

- **Laufzeiten:**
  - `mode = 6` (`c = 6`, P1+P2, `k = 1…9`): Setup `0,258 s`, Suche `0,876 s`, **gesamt `1,134 s`**.
  - `mode = 0` (Minima `L ≤ M_k`, P1+P2, `k = 1…9`): Setup `0,152 s`, Suche `12,915 s`, **gesamt `13,067 s`**.
  - `mode = 7` (Negativkontrolle `c = 7`, P1+P2, `k = 1…9`): **gesamt `3,53 s`**.
  - `mode = 6` ohne `(P2)` (P1-only-Ablation, `k = 1…8`): `k = 1…7` **`13,50 s`**, `k = 8` **`213,53 s`**, zusammen **`227,03 s`** (`0` Verletzungen, `2,348·10⁹` Blätter bei `k = 8`).
  - `verify_witnesses.py` und `check_bilanz_opt.py`: jeweils **< `0,1 s`**.

```bash
g++ -O3 -Wall -Wextra -march=native -std=c++17 scripts/fernziel/kopplung686_gegenlese/gegenlese686.cpp -o /tmp/gegenlese686
/tmp/gegenlese686 1 9 6 1 > scripts/fernziel/kopplung686_gegenlese/out_c6.txt
/tmp/gegenlese686 1 9 0 1 > scripts/fernziel/kopplung686_gegenlese/out_minima.txt 2> scripts/fernziel/kopplung686_gegenlese/err_minima.txt
/tmp/gegenlese686 1 9 7 1 > scripts/fernziel/kopplung686_gegenlese/out_c7.txt
/tmp/gegenlese686 1 7 6 0 > /tmp/p1_1_7.txt && /tmp/gegenlese686 8 8 6 0 > /tmp/p1_8.txt
python3 scripts/fernziel/kopplung686_gegenlese/verify_witnesses.py > scripts/fernziel/kopplung686_gegenlese/out_witnesses.txt
python3 scripts/fernziel/kopplung686_gegenlese/check_bilanz_opt.py > scripts/fernziel/kopplung686_gegenlese/out_bilanz.txt
(cd scripts/fernziel/kopplung686_gegenlese && sha256sum -c SHA256SUMS)
```

**SHA-256 (`scripts/fernziel/kopplung686_gegenlese/SHA256SUMS`):**
- `gegenlese686.cpp`: `f6d9d7f4474ad9e540369008acc887173745c3d1c5c5a0888acc82326d622fcb`
- `verify_witnesses.py`: `adc9e9c26ce1f271e4f34af7b272a6b7204002c921783db4868a2bba3a63cf6f`
- `check_bilanz_opt.py`: `b44f6f890780313692cb07e0760d21abb570b22b1e3499f232f23cc5ff8062c4`
- `out_c6.txt`: `45b85ba14600fac986704286656c6b2396643de22001a6fd848591e9da2c1a9b`
- `out_minima.txt`: `1f7c55443aa2c2f45b340e5b08b731e2cb358a0824b38c7396669a0888c9fd65`
- `out_c7.txt`: `e0e9c0522cabf3ac6390294974c529d8c1d5b7a0597f819b61f2430a42b92078`
- `out_c6_nop2_k1_8.txt`: `eb0b480ab136720d6d0f25d50909b61a32fa8901e282e91e2730f0790d8c54de`
- `out_witnesses.txt`: `b4dc316cd702f99fa0825d03fb4456cb9ecd45301eeb1217e52afd66d5c927f7`
- `out_bilanz.txt`: `b1aaf0f3131a532c061c88d6aec1f1491900a5797ad592de20c90fa5c4640bbe`
- `err_minima.txt`: `cb93957268438565ba16b82c2978f9593357eed727c3d77decfb3ae7f1ecbec6`
