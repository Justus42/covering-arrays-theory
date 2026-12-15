Außerhalb der Stufen, noch nicht gegengelesen.

# Gemeinsame Würfelbilanz für CAN(5,7,5): Untergrenze 3430

**Datum / Phase:** 15.12.2026, R3/R4 (`t = q`, `k = q + 2`). **Lauf-ID:** `KOPPLUNG-575`. **Ausführung:** Claude Code (Opus), Branch `claude/intelligent-goldberg-bj3pra`, Basis `main @ 8928a00`. **Zielzelle:** `CA(N; 5, 7, 5)`. **Vorlage:** Methode aus [`R3_TQ_KOPPLUNG_464_CHATGPT.md`](R3_TQ_KOPPLUNG_464_CHATGPT.md) §3–5, §7 (Form (Kq)), Abnahme [Nachtrag 56](R3_TQ_ABNAHME_2_CLAUDE.md), Nachrechnung [`j4_unabhaengig.c`](../../scripts/fernziel/kopplung464_abnahme/j4_unabhaengig.c).

**Laufdaten (AGENTS §2).**
- **Modus:** exakte Aufzählung (C, `std`-only) plus Handbeweis. Kein Zufall außer dem festen Seed 20261215 der Identitätsprobe und dem Seed 575 der Kontrollzeilen.
- **Parameter:** `c = 5`, `α = 15/7`, `β = 5/3` (Varianten `3/2`, `19/10`), `k ≤ 7`.
- **Hardware:** Intel Xeon, 4 Kerne, gcc 13 `-O2`, Python 3.
- **Laufzeit:** Hauptlauf 4,7 s (31,5 Mio. Kandidaten, gezählt vor dem Lochfilter – Präzisierung nach [Gegenlese](R3_TQ_GEGENLESE_KOPPLUNG_575_CHATGPT.md); ≈ 6,7·10⁶ Mengen/s); Minima-Lauf 66 s; zweite Implementierung `k ≤ 4` 2 min 45 s, `k = 5` 4 × 6 min parallel; Kontrollen < 1 min. Wiederholung aller `enum575`-Läufe byte-gleich.
- **Sitzung:** unter 3 h (Abbruchregel eingehalten).
- **Bestwert:** `min (K5)-Slack = 0` (bei `S_2`); `d ≥ 305`.
- **Belegart:** Rechnung exakt (vollständige Aufzählung mit begründeten Reduktionen) plus Beweis. Status C bis zur Gegenlese.

## 0. Ergebnis

$$\boxed{\operatorname{CAN}(5,7,5)\ \ge\ 3430}$$

Bisher intern 3372 (M6 mit `ρ_5 = 1`, [THEOREMS](../THEOREMS.md) Zeile `ρ_q exakt (A3)`), Obergrenze 4250 (`results/phase7/CA_4250_5_7_5.txt`). Verbesserung **58 Zeilen**, Lücke jetzt 3430–4250. Der Beweis gilt für beliebige Arrays. Er braucht keine Klasse (a), keine Geradeneinfachheit, keine Hülle und kein `ρ_5`. Er hat zwei Teile:

1. **Lokale Ungleichung (K5).** Für jeden lochfreien Dreischnitt `C` (alle 15 Ebenen getroffen, `|C ∩ A| = 5 + k_C`):
   $$21Z_C+45T_C-35r_C\ \ge\ 105\,k_C\qquad\Big(\Leftrightarrow\ Z_C+\tfrac{15}{7}T_C-\tfrac53 r_C\ge 5k_C\Big).$$
   Für `k_C ≥ 8` und `k_C = 0` folgt (K5) aus der exakten Identität (I₅) (§2). Für `k_C = 1…7` folgt sie aus einer vollständigen Aufzählung (§3): **keine** Menge verletzt (K5). Gleichheit tritt nur bei `k_C = 3` auf, an Mengen vom Typ `S_2`.
2. **Globale Bilanz.** Exakt gilt `76d = 12500 + Z + G − 5R + H_0` (§4). Die Summe von (K5) über alle 21 875 Dreischnitte ergibt mit den exakten Überlappungsvielfachheiten `Z + G − 5R ≥ 35d`. Daraus folgt `41d ≥ 12500`, also `d ≥ 305` und `N ≥ 3125 + 305 = 3430`.

**Größter Grundlastfaktor:** `c = 5 = q`. Mehr geht nicht, denn `S_2(5)` hat `r = T = 0` und `Z = 15 = 5k` (Barriere Nr. 221). Gleichheitsvertreter in der Aufzählung: 8, alle bei `k = 3`, alle `S_2`-artig (zwei partielle Permutationsebenen der Größe 4 in verschiedenen Klassen).

**Wiederholungspreis:** `β = 5/3 = 2q/(q+1)` ist der kleinste Preis, mit dem die globale Summe `−5R` deckt. Ein größerer Preis ist zulässig: (K5) mit `c = 5` hält auch bei `β = 19/10` (gerechnet). Er bringt aber nichts. Ein kleinerer Preis (`3/2`) lässt (K5) gelten, schwächt aber die Bilanz (LP: `d ≥ 256`). **Optimalität innerhalb der Methode** (§5): Ein gebrochener Punkt `P(d*)` mit `d* = 12500/41` erfüllt alle exakten globalen Identitäten. Er erfüllt auch die Summe jeder lokalen linearen Ungleichung in `Z_C, T_C, r_C, k_C, V_j(C), 1`, die an `S_2` und an der Transversale gilt. Rein lokale lineare Kopplung plus Bilanz liefert also höchstens 3430.

**Belegart:** Handbeweis (Identität, Vielfachheiten, Bilanz; von mir selbst hergeleitet, §1–4) plus endliche Restprüfung mit zwei Implementierungen:
- `enum575.c` (Reduktionen E1–E3) deckt `k = 1…7` ab.
- `bf575.c` zählt direkt aus Punkten, Geraden und Ebenen, nur mit Symmetriereduktion, und deckt `k = 1…5` ab.

Für `k ≤ 5` stimmen die exakten Minima beider Programme überein. Für `k = 6, 7` gibt es nur `enum575`. Dessen Reduktionen reproduzieren bei `q = 4` alle fünf Minima von (J4) exakt.

Positivkontrolle am `CA(4250; 5, 7, 5)` aus dem Repo: alle 11 Prüfungen bestanden. Zusätzlich lief eine Kontrolle mit `R > 0`, und die Negativkontrolle greift (§6). **Status-Empfehlung:** C bis zur Gegenlese durch eine zweite Modellfamilie; danach B wie Nr. 219. `THEOREMS.md` wird hier nicht geändert (Auftrag).

## 1. Bezeichnungen und Koeffizienten (selbst hergeleitet)

`A ⊆ [5]^7` ist die Menge verschiedener Zeilen eines CA der Stärke 5. Identische Zeilen dürfen gestrichen werden. `N = |A| = 3125 + d`, `n = 7`.

- **2-Fläche** `F`: fünf Koordinaten fest, zwei frei. Es gibt `C(7,2) = 21` Orientierungen mit je `5^5` Flächen. Jede Fläche ist belegt (Stärke 5). `δ_F = 5(m_F − 1) − (a_F b_F − m_F) = 6m_F − 5 − a_F b_F ≥ 0`. Dabei sind `a_F, b_F` die Anzahlen belegter Werte der beiden freien Koordinaten. `Z = Σ_F δ_F`.
- **Achsgerade** `ℓ`: eine freie Koordinate. `r(ℓ) = (|A ∩ ℓ| − 1)_+`, `R = Σ_ℓ r(ℓ)`.
- **Dreischnitt** `C`: drei frei, vier fest. Es gibt `C(7,3) = 35` Orientierungen mit je `5^4 = 625` Schnitten, zusammen 21 875. `m_C = 5 + k_C`. `Z_C` summiert über die 15 Ebenen, `r_C` über die 75 Geraden des Schnitts. `T_C = V_3(C)` zählt die unbelegten Punkte mit drei belegten Schnittgeraden, `V_j(C)` die mit genau `j`.
- Für `w ∉ A` ist `t(w)` die Zahl der belegten Achsgeraden durch `w` (`0 ≤ t ≤ 7`). `X = Σ C(t,2)`, `G = Σ_{t≥1} C(t−1,2)`, `H_0 = #{t = 0}`.

**Vielfachheiten** (exakt, ohne Annahme an `A`):

| Größe | Wert | Grund |
|---|---|---|
| `Σ_C k_C` | `35 d` | jede der 35 Orientierungen zerlegt `A` in 625 Schnitte, jeder mit `≥ 5` Punkten |
| `Σ_C Z_C` | `5 Z` | jede 2-Fläche liegt in `n − 2 = 5` Dreischnitten (dritte freie Achse aus fünf) |
| `Σ_C r_C` | `15 R` | jede Achsgerade liegt in `C(6,2) = 15` Dreischnitten |
| `Σ_C T_C` | `Σ_w C(t(w),3) ≤ (7/3) G` | `w` ist in einem Schnitt durch `w` genau dann Dreifachanschluss, wenn alle drei freien Achsen belegt sind; `C(t,3) = (t/3)·C(t−1,2) ≤ (7/3)C(t−1,2)` für `t ≤ 7` |

**Koeffizienten.** Summiere `Z_C + α T_C − β r_C` über alle Schnitte. Das ergibt `5Z + αΣT_C − 15βR ≤ 5Z + (7α/3) G − 15βR`. Für `α = 15/7` und `β = 5/3` ist das genau `5(Z + G − 5R)`. Damit sind beide Koeffizienten durch die Vielfachheiten bestimmt. Das ist die Form (Kq) aus §7 der Vorlage mit `3q/n = 15/7` und `2q/(q+1) = 5/3`, die ich unabhängig bestätige. Für `q = 4` ergibt dieselbe Rechnung `α = 2`, `β = 8/5`, also (J4) mal 1/5.

## 2. Lokale Identität (I₅) und große `k_C`

In einem lochfreien Schnitt `C ⊆ [q]^3` mit `m = q + k` Punkten:

- (a) Die belegten Geraden sind `3m − r` Stück. Jede mit `s` Punkten hat `q − s` freie Punkte. Daher `V_1 + 2V_2 + 3V_3 = q(3m − r) − 3m`.
- (b) Zwei belegte Geraden durch einen freien Punkt liegen in genau einer Ebene. Die freien Kreuzungen in Ebene `F` sind `a_F b_F − m_F`. Daher `V_2 + 3V_3 = Σ_F (a_F b_F − m_F) = 3qk − Z_C`, denn je Klasse ist `Σ_F (m_F − 1) = k`.

Elimination von `V_2` ergibt

$$2Z_C = 3(q+1)k_C - 3q(q-1) + q\,r_C + V_1 - 3V_3 .\tag{I_q}$$

Für `q = 4` ist das (I) der Vorlage. Für `q = 5`, mit `T_C = V_3`:

$$42\Big(Z_C+\tfrac{15}{7}T_C-\tfrac53 r_C-5k_C\Big)=168k_C-1260+35r_C+21V_1+27T_C .\tag{I'_5}$$

Alle Zusatzterme sind `≥ 0`, weil `q/2 − β = 5/6 ≥ 0` und `α − 3/2 = 9/14 ≥ 0`. Für `k_C ≥ 8` gilt `168k_C ≥ 1344 > 1260`, also (K5). Für `k_C = 0` liegt in jeder Ebene genau ein Punkt, und es gilt `Z_C = T_C = r_C = 0`. (I_q) und die beiden Zählidentitäten (a), (b) sind an 3 000 Zufallsmengen (`|S| = 5…40`), an allen benannten Mengen und an allen 21 875 Schnitten der beiden Kontrollarrays nachgezählt (`ctrl575.py`), ohne Fehler.

Kontrolle an `S_2(5)`: `k = 3`, `r = T = 0`, `V_1 = 36`. Dann ist `504 − 1260 + 756 = 0`: Gleichheit.

## 3. Endliche Restprüfung `k_C = 1…7`

### 3.1 Reduktionen von `enum575.c` (Beweis)

Skaliert mit `K = 2·b_d·(q+2)·c_d`, mit `β = b_n/b_d` und `c = c_n/c_d`. Die Flächenbeiträge sind ganzzahlig: `Gf(F) = 2b_d δ_F − b_n(2m_F − a_F − b_F)`. Es gilt `Σ_F (2m_F − a_F − b_F) = 2r_C`, denn jede Gerade liegt in genau zwei Ebenen des Schnitts, und die Wiederholungen einer Ebene in ihren zwei Richtungen sind `m − b` und `m − a`. Also ist `Z_C − βr_C = (W_x + W_y + W_z)/(2b_d)`, wobei `W_c` die `Gf` der Ebenenklasse `c` summiert.

- **E1 (`k`-Schranke).** Nach (I_q) braucht `V < 0` die Bedingung `(3(q+1) − 2c)k < 3q(q−1)`. Für `c = 5` heißt das `k ≤ 7`.
- **E2 (Achse mit kleinstem `W`).** Für `β < 2` gilt `Gf(F) ≥ Gf_min(m) ≥ 0`. Dabei ist `Gf_min(m) = 2b_d (m−1)(q−m)` für `m ≤ q` und `(2b_d(q+1) − 2b_n)(m − q)` für `m > q`. Der Beweis: `Gf` ist in `a` und `b` fallend, wenn die jeweils andere Größe `> β/2` ist, also wird es bei `a = b = min(m, q)` minimal. Eine Achsenvertauschung macht `x` zur Klasse mit kleinstem `W`. Dann braucht `V < 0` (mit `T ≥ 0`) die Bedingung `3c_d W_x < 2b_d c_n k`. Am Ende wird `W_x ≤ W_y, W_z` geprüft.
- **E3 (Wertsymmetrie, wie R3/R3b in [RHO_EXAKT](R3_TQ_RHO_EXAKT.md) §2, eigener Code).** Die `x`-Ebenen der Größe `≥ 2` stehen zuerst, mit nicht steigender Größe. `P_1` ist minimal in seiner Bahn unter `H = (S_5 × S_5) ⋊ ⟨y↔z⟩`. Die Bahnen bestimmt eine Union-Find-Rechnung mit fünf Erzeugern über die `H`-abgeschlossene Musterliste; `Gf` ist `H`-invariant. `P_2` ist minimal unter `Stab_H(P_1)`, und gleich große Folgeebenen sind sortiert. Einzelpunktebenen stehen zuletzt mit nicht fallender Zelle.

Ausgewertet wird jede Menge exakt: `W_y`, `W_z` über die Ebenenformeln und `T = Σ_x |U ∩ (Zeilen(P_x) × Spalten(P_x)) \ P_x|` mit `U = ∪P_x`.

### 3.2 Zweite Implementierung `bf575.c`

`bf575.c` hat keine Schranken-Reduktion, keine Ebenenformeln und keine Identität. Die `x`-Ebenen sind nach Größe sortiert. Die erste Ebene ist ein Bahnvertreter: Union-Find über **alle** Masken ihrer Größe. Gleich große Folgeebenen sind sortiert. `Z`, `r`, `T` werden aus dem 3D-Punktfeld neu gezählt. Ausgegeben wird das exakte Minimum von `F = 42Z + 90T − 70r`, also `2·(21Z + 45T − 35r)`, je `k`. Für `k = 5` lief der Code in vier Teilen; das Gesamtminimum ist das Minimum der Teile.

### 3.3 Ergebnisse

| `k_C` | exaktes Minimum von `21Z+45T−35r` | Soll `105k` | Reserve | Quelle |
|---:|---:|---:|---:|---|
| 1 | 189 | 105 | 84 | `bf575` |
| 2 | 252 | 210 | 42 | `bf575` = `enum575` |
| 3 | **315** | 315 | **0** | `bf575` = `enum575` (Gleichheit: `S_2`) |
| 4 | 432 | 420 | 12 | `bf575` = `enum575` |
| 5 | 618 | 525 | 93 | `bf575` = `enum575` (siehe §6.2) |
| 6 | 762 | 630 | 132 | `enum575` |
| 7 | 864 | 735 | 129 | `enum575` |

Die Werte für `enum575` stammen aus dem Lauf mit Schwelle `c = 7` und `k ≤ 7`: Alle Minima liegen unter `7k`, also werden die Minimierer gefunden. Für `k = 1` findet `enum575` bei `c = 7` nichts, das Minimum ist also `≥ 147`. Das ist verträglich mit 189.

| Lauf | Mengen ausgewertet | `V < 0` | Laufzeit |
|---|---:|---:|---:|
| `enum575 5 5 1` (**Hauptlauf**, `c = 5`, `β = 5/3`) | 31 548 175 | **0** | 4,7 s |
| `enum575 5 51 10` (Gleichheitsmengen) | 36 060 150 | 8 (alle `k = 3`, `V = 0` bei `c = 5`, alle `S_2`-artig, `T = r = 0`) | 5 s |
| `enum575 5 7 1 10 6 7` (Minima je `k`) | 573 425 387 | 7 445 | 66 s |
| `enum575 5 5 1 3 2` (`β = 3/2`) | 28 377 150 | 0 | 4 s |
| `enum575 5 5 1 19 10` (`β = 19/10`) | 33 393 850 | 0 | 4 s |
| `enum575 4 7 1 8 5 5` (`q = 4`, Abgleich J4) | 1 336 041 | Minima ×12: 30/40/60/91/112, **gleich J4** | 0,1 s |
| `enum575 4 4 1` (`q = 4`, `c = 4`) | 56 760 | 0 | < 1 s |
| `bf575 4 5` (`q = 4`) | `k ≤ 5` | Minima `F/6`: 30/40/60/91/112, **gleich J4** | 6 s |
| `bf575 5 4` (`q = 5`) | 61 766 104 (`k ≤ 4`) | Minima 378/504/630/864 | 2 min 45 s |
| `bf575 5 5 5 p 4`, `p = 0…3` (`k = 5`) | 622 849 438 | Minimum 1236 | 4 × 6 min (parallel) |

Hardware: Intel Xeon (4 Kerne), `cc -O2` (gcc 13), Python 3. Deterministisch, ohne Zufall; der Zufall in `ctrl575.py identity` läuft mit festem Seed.

## 4. Globale Bilanz für `q = 5` (selbst hergeleitet)

- Die belegten Achsgeraden sind `7N − R` Stück, also `Σ_{w∉A} t(w) = 5(7N − R) − 7N = 28N − 5R`.
- Außenpunkte: `5^7 − N`, davon `H_0` mit `t = 0`. Also `X − G = Σ_{w∉A}(t−1)_+ = 28N − 5R − (78125 − N − H_0)`.
- Jede 2-Fläche hat `X_F = a_F b_F − m_F = 5(m_F − 1) − δ_F`, und je Orientierung ist `Σ(m_F − 1) = d`. Daher `X = 105d − Z`.

Mit `N = 3125 + d` folgt

$$76d = 12500 + Z + G - 5R + H_0 .\tag{B_5}$$

Allgemein gilt `[qC(q+2,2) − (q²+q−1)] d = (q−1)q^q + Z + G − qR + H_0`, wie in §7 der Vorlage (bestätigt). Die Summe von (K5) über alle Schnitte ist `5Z + (15/7)ΣT_C − 25R ≥ 175d`. Mit `ΣT_C ≤ (7/3)G` folgt `Z + G − 5R ≥ 35d`. In (B₅) eingesetzt, mit `H_0 ≥ 0`, ergibt das `41d ≥ 12500`, also `d ≥ ⌈304,878…⌉ = 305`.

**`N ≥ 3430`.** Ein hypothetisches Array mit `N = 3429` (`d = 304`) hätte `41·304 = 12464 < 12500`, ein Widerspruch.

Paarform wie (Paar) der Vorlage: Jede 2-Fläche hat 5 Erweiterungsschnitte, also 10 Paare, zusammen 656 250 Paare. Jeder Schnitt liegt in `15·4 = 60` Paaren. Die Paarsumme ist also 60-mal (K5), ohne neuen Inhalt. Die Paarungleichung `21(Z_C+Z_C') + 45(T_C+T_C') − 35(r_∪ + r_F) ≥ 105(k_C+k_C')` ist an beiden Kontrollarrays auf allen Paaren geprüft (§6).

## 5. Wiederholungspreis und Grenze der Methode

- **Preis.** Die globale Summe deckt `−5R` genau dann, wenn `β·C(6,2)/5 ≥ 5`, also `β ≥ 5/3`. Mit `β > 5/3` bleibt `c = 5` gültig (gerechnet bis `19/10`). Die Bilanz wird dadurch nicht besser, denn die zusätzliche Last `(3β − 5)R ≥ 0` steht auf der falschen Seite. Mit `β < 5/3` gilt (K5) ebenfalls (`3/2` gerechnet). Dann fehlt global aber `(5 − 3β)R`, und das LP fällt auf `d ≥ 256` (`β = 3/2`) bzw. 285 (`β = 1,6`). Optimal ist also `β = 5/3`.
- **Optimalität innerhalb der Methode** (exakt geprüft in `bilanz575.py`). Setze `d* = 12500/41`, `R = 0`, `n_2 = 12500 + 29d*`, `n_1 = 75000 − d* − n_2` (Außenpunkte nur mit `t = 1, 2`) und `Z = 105d* − n_2 = 35d*`. Dieser Punkt erfüllt Zählung, Inzidenzzahl, `X = 105d − Z` und (B₅).
  - Jede lokale Größe `V_j(C)` ist nach (a), (b) linear in `Z_C, T_C, r_C, k_C, 1`. Jede lokale lineare Ungleichung hat daher die Form `aZ_C + αT_C − βr_C + γ ≥ c k_C`. Ihre globale Summe stimmt mit der Summe über die `n_t` überein; die globalen Identitäten sind Summen der lokalen.
  - Gilt sie an der Transversale, dann ist `γ ≥ 0`. Gilt sie an `S_2`, dann ist `15a + γ ≥ 3c`.
  - Ihre Summe am Punkt ist `35d*(5a − c) + 21875γ`. Für `c ≤ 5a` ist das `≥ 0`. Für `c > 5a` ist es `≥ (c − 5a)(65625 − 35d*) > 0`.
  - Keine solche Ungleichung schließt also `d < 305` aus. **3430 ist das Maximum dieser Methode bei `q = 5`.** Ein float-LP-Scan bestätigt das: `d_min = 304,878` für jedes `β ≥ 5/3`.
- **Was darüber hinausginge.** Nur nichtlineare oder nicht lokale Information über die Außenpunkte: `H_0 > 0`, Punkte mit `3 ≤ t < 7` (der Verlust in `C(t,3) ≤ (7/3)C(t−1,2)`), oder Last, die von der Verträglichkeit mehrerer Schnitte abhängt (Vorlage §7, „nächster Schritt“). Am 4250er-Array ist `Z + G − 5R = 73 000` gegen das Soll `35d = 39 375`. Der Hauptüberschuss sitzt im lokalen Slack.

## 6. Kontrollen

### 6.1 Positivkontrolle `CA(4250; 5, 7, 5)`

Gates: `sha256sum -c verifiers/SHA256SUMS` 3/3 OK, `python3 verifiers/test_verifiers.py` 23/23, `git diff main -- verifiers/` leer. Auf dem Kontrollarray geben `./verifiers/ca_verify … 5 5` und `verify_independent.py … -n 4250 -k 7` jeweils `VERIFIED` mit Exit 0.

Datei: `results/phase7/CA_4250_5_7_5.txt`, SHA-256 `0fb696c821d25467be4d6625b37f81d0cb7956afb47350ed9f035ca9104505ec`. Vollständige Zählung mit `ctrl575.py` (Standardbibliothek): 21 Fünferprojektionen voll (je 3125 Tupel), 21 875 Schnitte, 656 250 Schnittpaare.

| Größe | `CA(4250)` | `+3 Zeilen` (`N = 4253`, `R > 0`) |
|---|---:|---:|
| `d` | 1125 | 1128 |
| `Σk_C / ΣZ_C / ΣT_C / Σr_C` | 39 375 / 294 375 / 16 500 / 0 | 39 480 / 295 555 / 16 533 / 105 |
| min lokaler Slack (K5) (alle / `k > 0`) | 0 / 42 | 0 / 42 |
| min Paar-Slack (alle / `r_F > 0`) | 0 / — | 0 / 266 |
| `R / G / H_0 / X / Z` | 0 / 14 125 / 0 / 59 250 / 58 875 | 7 / 14 152 / 0 / 59 329 / 59 111 |
| `Z + G − 5R` (Soll `≥ 35d`) | 73 000 (≥ 39 375) | 73 228 (≥ 39 480) |
| `76d = 12500 + Z + G − 5R + H_0` | 85 500 = 85 500 | 85 728 = 85 728 |

Alle 11 Prüfungen sind `OK`: `Σk = 35d`, `ΣZ_C = 5Z` (mit `Z` direkt aus allen 2-Flächen), `Σr_C = 15R`, `ΣT_C = ΣC(t,3)`, `ΣT_C ≤ (7/3)G`, `X = 105d − Z`, (B₅), `Z + G − 5R ≥ 35d`, (I₅) auf allen Schnitten, (K5) auf allen Schnitten, Paarungleichung auf allen Paaren.

Das 4250er-Array ist geradeneinfach (`R = 0`). Deshalb gibt es die zweite Kontrolle, bei der drei neue Zeilen angehängt sind (Seed 575, `mkcontrols.py`). Sie erzeugt `R = 7` und `Σr_F = 420` und prüft damit die Wiederholungsterme.

**Negativkontrolle:** Wird die letzte Zeile gestrichen (`N = 4249`), bricht `ctrl575.py` ab (`not a CA of strength 5`, Exit ≠ 0).

**Negativkontrollen der Aufzählung:**
- Schwelle `51/10` statt 5: `enum575` findet die 8 Gleichheitsmengen.
- Schwelle 7: 7 445 Verletzungen.
- Das Programm erkennt Verletzungen also. `ctrl575.py sets` zählt die Zeugen nach (`k = 3`: `L21 = 0`; `k = 4`: 12; `k = 7`: 129), und die Werte stimmen mit §3.3 überein.

### 6.2 Zweite Implementierung bei `k = 5`

`bf575 5 5 5 p 4` lief in vier Teilen, aufgeteilt nach dem Paar `(P_1, P_2)`, parallel in je rund 6 min 15 s. Die Teile zählen 155 907 887 + 157 091 862 + 154 919 921 + 154 929 768 = **622 849 438** lochfreie reduzierte Mengen. Die Minima von `F` sind 1236 / 1236 / 1278 / 1236, das Gesamtminimum also **1236**. Das ergibt `21Z + 45T − 35r = 618`, genau wie bei `enum575` (Lauf `c = 7`). Damit sind `k = 1…5` von zwei unabhängig geschriebenen Programmen abgedeckt. `k = 6, 7` hat nur `enum575` (Reserve 132 bzw. 129).

## 7. Reproduktion

```bash
cd scripts/fernziel/kopplung575 && ./run.sh
```

`run.sh` baut beide Programme und schreibt alle Ausgaben nach `out/`. SHA-256 der Quellen und Ausgaben stehen in `out/SHA256SUMS`. Der Hauptlauf allein dauert 5 s:

```bash
cc -O2 -o build/enum575 enum575.c && ./build/enum575 5 5 1
```

Die Bilanz allein: `python3 bilanz575.py`. Der LP-Scan darin ist optional (scipy) und kein Beweisbestandteil.

## 8. Offene Punkte

- **Gegenlese:** Die Reduktion E2 (Vorzeichen von `Gf`, Wahl der Achse mit kleinstem `W`) und E3 (R3b mit Stabilisator) sind Argumente. Sie sind an `q = 4` (alle Minima gleich J4) und `q = 5` (`k ≤ 5` gleich der symmetriereduzierten Direktzählung) gegengeprüft.
- **Literatur:** Für `CAN(5,7,5)` habe ich keinen Abgleich gemacht. Der ca-tools-Boden war 3126 (BODEN_ABGLEICH, `ea7b0e2`). Vor externer Verwendung ist ein Abgleich nötig.
- **`q = 6`:** Dieselbe Bilanz ergäbe bei `c = 6` die Schranke `71d ≥ 233280`, also `d ≥ 3286` und `CAN(6,8,6) ≥ 49942` (bisher 49410). Sie braucht die Aufzählung bei `q = 6` mit `β = 12/7`, `k ≤ 9`; **nicht gerechnet**. Das ist nur eine Vorhersage.

## HANDOVER

```
HANDOVER
run: KOPPLUNG-575 (15.12.2026)
branch: claude/intelligent-goldberg-bj3pra (Basis main @ 8928a00)
commit: siehe PR (letzter Commit des Branches)
target: CAN(5,7,5) untere Schranke ueber (Kq), q = 5
live_record: intern >= 3372 (M6, rho_5 = 1); Obergrenze 4250 (results/phase7); ca-tools-Boden 3126 @ ea7b0e2 (nicht neu abgeglichen)
result: (K5) 21Z+45T-35r >= 105k fuer alle lochfreien Dreischnitte; c = 5 maximal (S_2); 41d >= 12500, d >= 305, CAN(5,7,5) >= 3430
method_limit: 3430 ist Maximum jeder lokalen linearen Ungleichung + exakter Bilanz (Punkt P(12500/41), bilanz575.py)
run_log (letzte 3): UEBER-A-GEGENLESE-ABNAHME | KOPPLUNG-464 | KOPPLUNG-575
gate_status: verifiers sha256sum -c 3/3, test_verifiers 23/23, git diff origin/main -- verifiers/ leer; ca_verify + verify_independent auf CA_4250 Exit 0
files: 29 neu (Bericht; scripts/fernziel/kopplung575/: 7 Quellen, 21 Ausgaben inkl. SHA256SUMS) / 3 geaendert (STATUS.md, docs/ANSAETZE.md, docs/RUN_LOG.md) / geschuetzte Pfade: leer (gegen origin/main)
deviations: THEOREMS.md nicht geaendert (Auftrag; RULES §6 verlangt sonst die Zeile); k = 6, 7 nur mit einem Programm (enum575), zweites Programm bis k = 5; kein Literaturabgleich; LP-Scan float (optional, kein Beweisteil); STATUS.md: Links bei #101/#111/#113/#142 entfernt (Zeichengrenze). Budget: Sitzung < 3 h, Erstlaeufe ~12 min CPU-Wand, Repro enum byte-gleich (~1,5 min)
unverified: Reduktionen E2/E3 (Argument, §3.1; gegengeprueft an q = 4 gegen J4 und q = 5 k <= 5 gegen bf575); Handbeweis §1-4 und Optimalitaetsargument §5 ohne Gegenlese (C); q = 6-Vorhersage 49942 nicht gerechnet
repro: cd scripts/fernziel/kopplung575 && ./run.sh   (Hauptlauf: ./build/enum575 5 5 1; enum575.c c5be9dff..., out/enum_q5_c5.txt 6c988b3d..., volle Liste out/SHA256SUMS)
decision_question: (a) Gegenlese (ChatGPT) von §1-5 und E1-E3, danach Registerzeile CAN(5,7,5) >= 3430 (Formel 41d >= 12500, Vorhersage 3430, bisher 3372, Tabelle 3126); (b) q = 6 rechnen: Formel 71d >= 233280, Vorhersage CAN(6,8,6) >= 49942, bisher 49410, Tabelle 47952; Aufzaehlung k <= 9 (RHO_EXAKT brauchte 20 min auf 4 Kernen ohne r-Term)
```
