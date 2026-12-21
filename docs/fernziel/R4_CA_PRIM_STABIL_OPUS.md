# R4: Quantitative Fassung von Nr. 335, `CAN(t, p+2, p) ≥ p^t + c(p, t)`, und `q = 10`

21.12.2026 · CA-PRIM-STABIL · Opus (Claude Code, Cloud-Sitzung), Stufe medium · Basis `9adbc86` · Branch `claude/ca-prim-stabil` · Handbeweise **nicht gegengelesen (C bis zur Gegenlese)**, Rechnungen B-r-Kandidaten mit zwei Programmen. Code: [`scripts/fernziel/ca_prim_stabil/`](../../scripts/fernziel/ca_prim_stabil/) mit `SHA256SUMS` und `output.txt`.

Grundlage: [Nr. 335 (Dot)](R4_GEGENLESE_MDS_PRIM_DOT.md), [Fable, Satz 1–4 (Nr. 331, 333)](R4_MDS_PRIM_FABLE.md), [Lemma 1, μ, Satz B](R4_APLUS_HEBEN_OPUS.md), [Lemma 1′, Satz B_j, Gegenspieler](MDS_Q9_TABELLE_CA_OPUS.md), [Nachträge 140–143](R3_TQ_ABNAHME_2_CLAUDE.md). Einen Nachtrag 144 gibt es am Basis-Commit nicht.

## Ergebnis in Kürze

**Annahme (H):** Jede projektive Ebene der Ordnung `p` ist desarguessch. **Bereich (B335):** `p ≥ 7` prim (dazu `p = 5`, `t = 4` nach Dot), `4 ≤ t`, `p > p_B(t−4)` mit `p_B(x) = ½x⁴ + x³ + x² + 3x/2`, dazu die von Dot geprüften Nebenbedingungen (`t ≤ p−1`, `(t−3)² + 1 < p`, für `t ≥ 6` Ball–Lavrauw). Das ist genau der Bereich von Nr. 335.

| Nr. | Aussage | Belegart |
|---|---|---|
| E | **Lemma E (Kandidaten exakter Fasern).** Unter (H) in (B335) ist jede exakte Faser über `j` Spalten (`2 ≤ j ≤ t−2`) ein linearer Code, äquivalent zu RS auf `p+2−j` Punkten von `PG(1,p)`. Ihre Kandidaten liegen in `j−1` Codes `D_z` der Dimension `t−j+1`. Daher gilt in Satz B_j `G_j ≥ (p−1)p^{t−j}`. | bewiesen (§2), relativ zu Nr. 333/335, Ball–Lavrauw Kor. 25 (gelesen) und Segre bzw. Ball–Lavrauw Satz 3 (über Dot); Kontrolle für `p = 5, 7, 11` mit zwei Programmen |
| A | **Lemma A (exakte Schicht mit Ankern).** Ist eine Schicht exakt, so ist `d ≥ D_E(j)`, das kleinste `d` mit `d ≥ G_j − B_j ⌊d/p^{j−1}⌋`. μ wird dafür nicht gebraucht. | bewiesen (§3) |
| μ | `μ(PRS(p+1, t−1)) = C(p, t−1)/p` für `(p, t) = (5,4), (7,4), (7,5), (11,4), (11,5)`, dazu `(13,5)` mit einem Programm. Das Wort `x^{t−1}` erreicht diesen Wert für alle Primzahlen. | gerechnet, zwei Programme (B-r-Kandidat); obere Schranke bewiesen; Gleichheit allgemein **Vermutung V** |
| S | **Satz S.** Unter (H) in (B335) gilt `CAN(t, p+2, p) ≥ p^t + c(p, t)` mit `c = min(Fall E, Fall O)` aus §3–§5. Werte unten. | bewiesen relativ zu E, A, Satz B_j und den Gegenspieler-Reduktionen; Zahlen mit zwei Programmen |
| 7 | **`p = 7` unbedingt:** `CAN(5, 9, 7) ≥ 16946` (bisher `16808`, KKÖ). `CAN(4, 9, 7) ≥ 2429` wird reproduziert. | wie S; (H) und die Linearität gelten bei `p = 7` ohne Annahme (§6) |
| 10 | **`q = 10`:** Kein `OA(10^t; t, 12, 10)` für `t = 3, 4, 5`. Stärker: `CAN(t, 12, 10) ≥ 10^t + 10^{t−2}`, also `≥ 1010, 10100, 101000`. Für `t ≥ 6` folgt das nur, falls es keine `(12−t)`-MOLS(10) gibt. | bewiesen relativ zu Lam–Thiel–Swiercz 1989 und Bruck 1963 (§7) |

| `p` | `t` | Fall E (exakte Schicht) | Fall O (keine exakte Schicht) | **`c(p, t)`** | **`CAN(t, p+2, p) ≥`** | Grenze der Methode |
|---|---|---|---|---|---|---|
| 5 | 4 | 77 | 21 | 21 | 646 (Kontrolle: Satz B, unbedingt) | 25 |
| 7 | 4 | 159 | 28 | 28 | 2429 | 49 |
| 7 | 5 | 1413 | 139 | **139** | **16946** | 294 |
| 11 | 4 | 416 | 44 | 44 | 14685 | 121 |
| 11 | 5 | 5765 | 315 | 315 | 161366 | 1210 |
| 13 | 4 | 91 | 49 | 49 | 28610 | 169 |
| 13 | 5 | 9682 | 442 | 442 | 371735 | 2028 |
| 17 | 4 | 119 | 65 | 65 | 83586 | 289 |
| 17 | 5 | 1734 | 711 | 711 | 1420568 | 4624 |
| 19 | 4 | 133 | 73 | 73 | 130394 | 361 |
| 19 | 5 | 2166 | 836 | 836 | 2476935 | 6498 |
| 23 | 4 | 161 | 89 | 89 | 279930 | 529 |
| 23 | 5 | 3174 | 1227 | 1227 | 6437570 | 11638 |
| 101 | 4 | 707 | 401 | 401 | 101⁴ + 401 | 10201 |
| 101 | 5 | 61206 | 23769 | 23769 | 101⁵ + 23769 | 1020100 |
| 101 | 6 | 1020100 | 706404 | 706404 | 101⁶ + 706404 | 1030301 |
| 101 | 7 | 22666622 | 6619684 | 6619684 | 101⁷ + 6619684 | 103030100 |

- Fall E ist überall größer als Fall O. Die Schranke kommt also aus dem Fall ohne exakte Schicht. **μ wird für `c` nicht gebraucht**; Lemma A allein hält Fall E über Fall O. Wo μ gerechnet ist, steht in Spalte E der Wert aus Lemma 1′, sonst der aus Lemma A.
- Für `t = 4` ist `c` genau Satz B aus `R4_APLUS_HEBEN_OPUS.md`, jetzt für alle `p` in (B335). Für `p ≥ 13` ergibt die Rechnung `c(p, 4) = 4p − 3`.
- Größenordnung (§5, aus der geschlossenen Folgerung F in §4): `c(p, t) = Ω(p^{⌊t/2⌋})` für festes `t ≥ 5`. Die Methode reicht höchstens bis `O(p^{⌈t/2⌉})` (letzte Spalte).
- Rechenzeit: `run_all.sh` 616 s auf 4 Kernen; dazu μ(13, 5) 1452 s. Insgesamt etwa 1 h Wanduhr und 2,7 CPU-Stunden, davon etwa 0,5 für einen abgebrochenen und neu gestarteten Lauf.

## 1. Bezeichnungen

`A` ist ein `CA(N; t, p+2, p)` mit `N = p^t + d`. Für eine Spaltenmenge `J` und `α ∈ [p]^J` ist die Faser `W_α` die Menge der Zeilen mit `α` auf `J`. Es gilt `|W_α| = p^{t−|J|} + E_α` mit `E_α ≥ 0`, `Σ_α E_α = d` und Randsummen `E_{α∖i} = Σ_x E_{α(i→x)}`. Exakt heißt `E_α = 0`. Eine exakte Faser über `j ≤ t−2` Spalten ist auf den übrigen `p+2−j` Spalten ein `OA(p^{t−j}; t−j, p+2−j, p)` mit Index 1, also ein MDS-Code `Y = (p+2−j, p^{t−j}, p+3−t)_p`. Für `j = 1` ist das eine exakte Schicht `X = (p+1, p^{t−1}, p+3−t)_p`.

`Cand(Y)` ist die Menge der Wörter auf den `p+2−j` freien Spalten, die mit keinem Wort von `Y` an mehr als `t−j` Stellen übereinstimmen. `U = Y ∪ Cand(Y)`.

**Satz B_j** (`MDS_Q9_TABELLE_CA_OPUS.md` §3.3; der Beweis dort benutzt `q = 9` nur als Zahl und gilt wörtlich für jedes `p`). Ist `W_α` exakt, `2 ≤ j ≤ t−2`, so gilt

`d ≥ G_j − B_j · L(α)`, mit `L(α) = Σ_{i∈J} E_{α∖i}`, `B_j = C(p+2−j, t−j+1) − 1`, `G_j = p^{t−j} + j(p^{t−j+1} − p^{t−j}) − max_Y min_S |U_S|`.

## 2. Lemma E: Struktur der exakten Fasern (bewiesen)

**Lemma E.** Es gelte (H) und (B335), und es sei `2 ≤ j ≤ t−2`. Ist `W_α` eine exakte Faser über `j` Spalten, so gilt:
1. `Y` ist linear: Nach Symbolumbenennung je Spalte ist `Y` ein `F_p`-linearer `[p+2−j, t−j]`-MDS-Code.
2. Die Spalten einer Erzeugermatrix liegen auf einer Normkurve. `Y` ist also äquivalent zu `RS_P = {(F(x))_{x∈P}}`, wobei `F` die binären Formen vom Grad `t−j−1` durchläuft und `P ⊂ PG(1,p)` aus `p+2−j` Punkten besteht.
3. Sei `Z = PG(1,p) ∖ P` mit `|Z| = j−1`, und für `z ∈ Z` sei `ℓ_z` die Linearform mit Nullstelle `z`. Dann ist `D_z = {(v_x b(x)/ℓ_z(x))_{x∈P}}`, `b` über die binären Formen vom Grad `t−j` und `v_x` die Spaltenfaktoren von `Y`, ein Code der Dimension `t−j+1` mit `Y ⊂ D_z`, und es gilt `Cand(Y) ⊆ ⋃_{z∈Z} (D_z ∖ Y)`.
4. Folglich gilt für jede `t`-Menge `S` freier Spalten `|U_S| ≤ p^{t−j} + (j−1)(p^{t−j+1} − p^{t−j})`, und damit `G_j ≥ (p−1)p^{t−j}`.

*Beweis.*
1. *Linear.* Ein Zweierschnitt von `Y` entsteht durch Festhalten von `t−j−2` weiteren Spalten. Er ist eine exakte Faser von `A` über `t−2` Spalten, also ein `OA(p²; 2, p+4−t, p)`, ein Netz mit Defizienz `t−3`. Nach Bruck (Defizienz 1 stets, sonst `p > p_B(t−4)`) liegt es in einer affinen Ebene, nach (H) in `AG(2,p)`. Mindestens eine Richtung bleibt frei, also ist es desarguessch im Sinn von Fable §2.1 (Dot, Nr. 335, Schritt 1).
   - Bei `t−j = 2` ist `Y` selbst dieser Zweierschnitt und damit linear.
   - Bei `t−j ≥ 3` greift Fables Satz 3 für `Y`: Dimension `t−j ≥ 3`, Abstand `p+3−t ≥ 4`, `p+1−(p+3−t) = t−2 < (p+3)/2`, und `R(p, p+5−t)` gilt in (B335) nach Satz 4 mit Ball–Lavrauw (Nr. 335, Schritt 2–3).
2. *Normkurve.* Die Spalten bilden einen Bogen `K` der Größe `p+2−j` in `PG(t−j−1, p)`.
   - Bei `t−j = 2` ist nichts zu zeigen.
   - Bei `t−j = 3` ist `K` ein ebener Bogen der Größe `p+2−j ≥ p+5−t`.
   - Bei `t−j ≥ 4` sind die Projektionen aus `t−j−3` Punkten von `K` ebene Bögen der Größe `p+2−j − (t−j−3) = p+5−t`.
   - Ebene Bögen der Größe `≥ m := p+5−t` liegen in (B335) auf Kegelschnitten (`t = 4, 5`: Segre für `p+1`- und `p`-Bögen; `t ≥ 6`: Ball–Lavrauw Satz 3, `m > p − √p + 7/2`; so bei Dot, K5). Nach [Ball–Lavrauw, *Arcs in finite projective spaces*, Kor. 25](https://arxiv.org/pdf/1908.10772) (`k ≥ 4`, `q ≥ k+1`) liegt `K` auf einer Normkurve `N_K`. Diese ist eindeutig, weil `|K| ≥ k+2` (dort Lemma 5).
3. *Kandidaten.* Sei `w ∈ Cand(Y)`, `k' = t−j`.
   - `w` stimmt mit keinem Wort von `Y` an `k'+1` Stellen überein, ebenso jedes `λw` mit `λ ≠ 0`. Also hat `Y + F_p w` Minimalabstand `≥ n' − k'` und ist ein MDS-Code der Dimension `k'+1`.
   - Seine Spalten `(κ_x, w_x)` bilden mit `Q = (0, …, 0, 1)` einen Bogen der Größe `n'+1 = p+3−j` in `PG(k', p)`. Eine `(k'+1)`-Teilmenge mit `Q` ist unabhängig, weil `K` ein Bogen ist.
   - Wie in Schritt 2 haben die Projektionen aus `k'−2` Punkten die Größe `p+3−j − (k'−2) = p+5−t`, bei `k' = 2` ist der Bogen selbst eben mit Größe `p+3−j ≥ p+5−t`. Also liegt der Bogen auf einer Normkurve `N′` durch `Q`.
   - Parametrisiere `N′` durch Formen `ψ = (ψ_0, …, ψ_{k'})` vom Grad `k'` auf `PG(1,p)` und sei `u_Q` der Parameter von `Q`. Die ersten `k'` Komponenten verschwinden bei `u_Q`, also `(ψ_0, …, ψ_{k'−1}) = ℓ·φ` mit `ℓ(u_Q) = 0` und `φ` vom Grad `k'−1`.
   - `φ` parametrisiert die Projektion von `N′` aus `Q`. Das ist eine Normkurve durch `K`, also `N_K`. Nach Umparametrisierung durch `PGL(2,p)` ist `φ` die Standardparametrisierung `ν` von `N_K`.
   - Die Projektion ist auf `N′ ∖ {Q}` injektiv mit Bild `N_K ∖ {ν(u_Q)}` (`ν(u_Q)` ist das Bild der Tangente in `Q`). Weil `K` im Bild liegt, ist `z := u_Q ∉ P`, also `z ∈ Z`.
   - Für `x ∈ P` ist die Spalte `(v_x ν(x), w_x)` proportional zu `ψ(x) = (ℓ(x)ν(x), ψ_{k'}(x))`, also `w_x = v_x ψ_{k'}(x)/ℓ(x)`. Mit den Spaltenfaktoren `v_x` von `Y` ist das `w ∈ D_z`. `D_z` enthält `Y` (`b = ℓ_z F`) und hat `p^{k'+1}` Wörter.
4. *Zählung.* Auf einer `t`-Menge `S` ist `Y_S` ein Unterraum der Dimension `k'` und jedes `(D_z)_S` einer der Dimension `k'+1`, der ihn enthält. Die Vereinigung von `j−1` solchen hat höchstens `p^{k'} + (j−1)(p^{k'+1} − p^{k'})` Elemente. Einsetzen in `G_j` ergibt `G_j ≥ p^{t−j} + j(p^{t−j+1} − p^{t−j}) − p^{t−j} − (j−1)(p^{t−j+1} − p^{t−j}) = (p−1)p^{t−j}`. `□`

**Bemerkungen.**
- Bei `j = 2` ist `D_z` eindeutig, bei `t = 4` sind es Fables Parabeln (Satz B in `R4_APLUS_HEBEN_OPUS.md`). Bei `j = 3` gibt es zwei Kandidatenfamilien. Das passt zu `q = 9`, Zelle `(8, 9², 7)`: `|Cand| ≤ 1296 = 2·648`, und `G_3 = 648 = (q−1)q²` (`MDS_Q9_TABELLE_CA_OPUS.md` §3.3).
- Ohne Ball–Lavrauw Kor. 25 wäre Schritt 2 offen: Die Klassifikation der `(p+1)`-Bögen in höherer Dimension ist allgemein offen (dort Vermutung 22). In (B335) reicht aber die Projektion auf Bögen der Größe `m`.

**Rechenkontrolle (B-r-Kandidat).** Gezählt werden die Nebenklassen tiefer Löcher von `RS_P`, mit `P = PG(1,p)` ohne `j−1` affine Punkte (`PGL(2,p)` ist dreifach transitiv, also genügt ein `P`). Vorhersage: `(j−1)(p−1)` Nebenklassen.

| `p` | `(t, j)` | `k'` | Programm 1 (`mu.c`, Dualwörter, alle Nebenklassen) | Programm 2 (`holes2.py`, Lagrange, Zugehörigkeit zu `D_z`) |
|---|---|---|---|---|
| 5 | (4, 2) | 2 | 4 | 4, alle in `D_z` |
| 7 | (4, 2) | 2 | 6 | 6, alle in `D_z` |
| 7 | (5, 2) | 3 | 6 | 6, alle in `D_z` |
| 7 | (5, 3) | 2 | 12 | 12, je 6 in `D_5`, `D_6` |
| 11 | (4, 2) | 2 | 10 | 10, alle in `D_z` |
| 11 | (5, 2) | 3 | 10 | 10, alle in `D_z` |
| 11 | (5, 3) | 2 | 20 | 20, je 10 in `D_9`, `D_10` |

`holes2.py` gibt projektive Zahlen aus (1 bzw. 2); die Tabelle multipliziert mit `p−1`.

## 3. Fall E: eine exakte Schicht

### 3.1 Lemma A (bewiesen)

**Lemma A.** Unter (H) in (B335) sei die Schicht von `a` in Spalte `c` exakt. Dann gilt für jedes `2 ≤ j ≤ t−2`: `d ≥ G_j − B_j ⌊d/p^{j−1}⌋` mit `G_j = (p−1)p^{t−j}`.

*Beweis.* Die Schicht `X` ist ein `OA(p^{t−1}; t−1, p+1, p)` mit Index 1.
- Wähle `J' ` aus `j−1` weiteren Spalten und `β ∈ [p]^{J'}`. Die Faser über `J = {c} ∪ J'` mit `α = (a, β)` hat in `X` genau `p^{t−j}` Zeilen, ist also exakt.
- Für `i ∈ J'` enthält `α ∖ i` noch `(c, a)`. Diese Faser ist ebenfalls exakt, also `E_{α∖i} = 0`.
- Es bleibt `L(α) = E_{α∖c} = E_β`, der Überschuss der Faser `β` über `J'`.
- `Σ_β E_β = d` über `p^{j−1}` Zellen, also gibt es `β` mit `E_β ≤ ⌊d/p^{j−1}⌋`.
- Satz B_j mit Lemma E ergibt die Behauptung. `□`

`D_E(j)` ist das kleinste `d`, das die Ungleichung erfüllt. Die Bedingung ist monoton in `d`, weil die linke Seite wächst und die rechte fällt. Als Formel: Für jedes ganze `σ ≥ 1` gilt `D_E(j) ≥ min(σ p^{j−1}, G_j − (σ−1)B_j)`.

### 3.2 Lemma 1′ mit μ (bewiesen) und μ (gerechnet)

Unter (H) in (B335) ist `X` linear (Fable Satz 3, `t−1 ≥ 3`) und nach Lemma E, Schritt 2 (Projektionen aus `t−4` Punkten haben Größe `p+5−t`) äquivalent zum erweiterten RS-Code `PRS(p+1, t−1)`. Lemma 1′ gilt wörtlich (`MDS_Q9_TABELLE_CA_OPUS.md` §3.2, mit `10` durch `p+1` ersetzt):

`(C(p+1, t) − μ) d ≥ μ (p^t − p^{t−1})`, mit `μ = min_{w ∉ X} #{t-Mengen S : w|_S ∈ X|_S}`.

**Obere Schranke für μ (bewiesen).** `X` = Polynome vom Grad `≤ t−2` auf `F_p`, an `∞` der `x^{t−2}`-Koeffizient. Sei `w = x^{t−1}` mit `w(∞) = s`.
- Auf affinen `t`-Mengen ist die `(t−1)`-te dividierte Differenz von `w` gleich 1, also nie 0.
- Auf `{∞} ∪ {x_1, …, x_{t−1}}` hat das Interpolationspolynom den Koeffizienten `Σ x_i` bei `x^{t−2}`. Übereinstimmung heißt `Σ x_i = s`.
- Für `p` prim und `1 ≤ t−1 ≤ p−1` verteilt die Verschiebung `x ↦ x+1` (sie ändert die Summe um `t−1 ≢ 0`) die `(t−1)`-Teilmengen gleichmäßig auf die Summen.
- Also gilt `m(w) = C(p, t−1)/p` und damit `μ ≤ C(p, t−1)/p`.

**Rechnung (zwei Programme, B-r-Kandidat).**

| `p` | `t` | `C(p+1,t)` | μ (`mu.c`: alle Nebenklassen) | μ (`mu2.py`: Normierung über Nullstellen) | `C(p,t−1)/p` | kleinste Werte (Nebenklassen, `mu.c`) | Lemma 1′: `d ≥` |
|---|---|---|---|---|---|---|---|
| 5 | 4 | 15 | 2 | 2 | 2 | 2 (60), 3 (40), 5 (24) | 77 |
| 7 | 4 | 70 | 5 | 5 | 5 | 5 (504), 7 (2016), 8 (2184) | 159 |
| 7 | 5 | 56 | 5 | 5 | 5 | 5 (336), 7 (1008), 9 (672) | 1413 |
| 11 | 4 | 495 | 15 | 15 | 15 | 15 (1320), 24 (13200), 26 (52800) | 416 |
| 11 | 5 | 792 | 30 | 30 | 30 | 30 (1320), 47 (13200), 48 (13200) | 5765 |
| 13 | 5 | 1287 | 55 | – (nicht gerechnet) | 55 | 55 (2184), 87 (6552), 92 (52416) | 9682 |

- `p = 5, 7, t = 4` reproduzieren die Histogramme aus `R4_APLUS_HEBEN_OPUS.md` §1.
- `mu.c` zählt alle `p^{p+2−t} − 1` Nebenklassen (Kontrollzahl in `output.txt`). Damit ist bei diesen `p` auch `μ ≥ 1` (Ball 2012) nachgerechnet.
- `mu2.py` benutzt `μ ≥ 1` (Ball 2012) zur Normierung und rechnet mit dividierten Differenzen statt Dualwörtern.
- Bei `p = 11` (`t = 4, 5`), `(7, 5)` und `(13, 5)` sind es genau `(p−1)p(p+1)` minimierende Nebenklassen, bei `(5, 4)` und `(7, 4)` mehr (60, 504).

**Vermutung V (C).** Für jede Primzahl `p` und `4 ≤ t ≤ p−1` gilt `μ(PRS(p+1, t−1)) = C(p, t−1)/p`. Dann liefert Lemma 1′ asymptotisch `d ≳ t·p^{t−2}`.

## 4. Fall O: keine exakte Schicht

Jede Spalte trägt `p` Schichten mit Überschuss `≥ 1`, also gilt `d ≥ p` (Spaltenbilanz). Mehr liefert Satz B_j mit Lemma E über einen Gegenspieler. Er wählt `E ≥ 0` auf `[p]^J` mit `Σ E = d`. Er gewinnt bei `d`, wenn jede exakte Zelle `L(α) ≥ s(d) = ⌈(G_j − d)/B_j⌉` erfüllt. Gewinnt er bei keinem `d < D`, so gilt `d ≥ D`. Alle Bedingungen sind monoton in `d`: Ein Gewinn bei `d` bleibt einer bei `d+1`, weil `s` fällt und Masse frei zugelegt werden kann.

**j = 2 (bewiesen, Reduktion wie `MDS_Q9_TABELLE_CA_OPUS.md` §3.4).** Es seien `e_a` die Zeilen- und `f_b` die Spaltensummen. Billige Zellen (`e_a + f_b < s`) müssen nicht exakt sein. Weil keine Schicht exakt ist, gilt `e_a, f_b ≥ 1`.
- Zulässig heißt: Jede Zeile hat höchstens `e_a` billige Zellen, jede Spalte höchstens `f_b`.
- Mit `x = min e`, `y = min f` ist das gleichwertig zu: `#{b : f_b < s−x} ≤ x` und `#{a : e_a < s−y} ≤ y`.
- **Lemma G.** Gibt es eine Lösung mit Minima `(x, y)`, so gibt es auch eine zweistufige. In ihr ist `e_a = x` auf `min(y, p)` Plätzen (bzw. überall, falls `x ≥ s−y`), sonst `max(x, s−y)`, und der Rest der Masse liegt auf einem Platz; ebenso für `f`.
  *Beweis:* Eine Lösung hat mindestens `p−y` Einträge `≥ s−y` und sonst `≥ x`. Die Summe des zweistufigen Vektors ist also nicht größer. Er erfüllt die reduzierten Bedingungen, und diese sind hinreichend. `□`
- `bounds.py` prüft die reduzierte Bedingung in geschlossener Form. `bounds2.py` baut die zweistufigen Vektoren und zählt die ursprünglichen Bedingungen direkt aus.
- Mehr als `p²` gibt `j = 2` nicht: Mit `E ≡ 1` ist keine Zelle exakt.

**j ≥ 3 (bewiesen, Mittelung mit Kantenterm, wie dort für `j = 3`).** Sei `𝒩` die Menge der nicht exakten Zellen, `m = |𝒩| ≤ d`.
- Es gilt `Σ_{α∉𝒩} L(α) = Σ_{β∈𝒩} E_β |nb(β) ∖ 𝒩| ≤ j(p−1)d − 2e(𝒩)`. Dabei ist `nb(β)` die Menge der `j(p−1)` Zellen, die mit `β` eine Gerade teilen, und `e(𝒩)` die Kantenzahl im Hamminggraphen `H(j, p)`.
- Nach Konvexität gilt `e(𝒩) ≥ e_min(m) = j Σ_ℓ C(c_ℓ, 2)` bei gleichmäßiger Verteilung von `m` auf die `p^{j−1}` Geraden je Richtung.
- Der Gegenspieler braucht ein `m ≤ min(d, p^j)` mit `(p^j − m) s(d) + 2e_min(m) ≤ j(p−1)d`.
- Die linke Seite ist konvex in `m` mit Steigung `−s + 2j⌊m/p^{j−1}⌋`. `bounds.py` wertet sie deshalb nur am Knick aus, `bounds2.py` läuft über alle `m`.

**Folgerung F (geschlossene Form, bewiesen, schwächer als die Tabelle).** Für jedes `2 ≤ j ≤ t−2` gilt mit `σ = (t−j+1)!`

`c(p, t) ≥ min{ C(p+2−j, t−j+1) − 1 , ⌈σ p^j / (j(p−1) + σ)⌉ }`.

*Beweis.*
- Es gilt `G_j ≥ σ B_j`: `σ·C(p+2−j, t−j+1)` ist das fallende Produkt `(p+2−j)(p+1−j)⋯(p+2−t)`, und das ist höchstens `p(p−1)p^{t−j−1} ≤ (p−1)p^{t−j} = G_j`.
- Für `d < B_j` folgt `s(d) > (G_j − B_j)/B_j ≥ σ − 1`, also `s(d) ≥ σ`.
- *Fall O:* Mittelung ohne Kantenterm mit `m ≤ d` gibt `(p^j − d)σ ≤ j(p−1)d`, also `d ≥ σp^j/(j(p−1)+σ)`. Das gilt auch für `j = 2`.
- *Fall E:* Bei `d < σp^{j−1}` ist `⌊d/p^{j−1}⌋ ≤ σ−1`, also nach Lemma A `d ≥ G_j − (σ−1)B_j ≥ B_j`. Wegen `σp^{j−1} ≥ σp^j/(j(p−1)+σ)` ist Fall E nie kleiner. `□`

`bounds.py` prüft `G_j ≥ σB_j` und `F ≤ c` für alle Tabellenzeilen. Beispiele: `F(11, 5) = 119`, `F(101, 7) = 3764375` (Tabelle: 315, 6619684).

**Grenze der Methode.** Mit `E ≡ 1` auf `[p]^J` ist keine `j`-Faser exakt, bei `d = p^j`. Für `d ≥ G_j` ist Satz B_j leer. Mehr als `max_j min(p^j, G_j)` liefert dieser Weg also nicht (letzte Spalte der Tabelle).

## 5. Satz S und Größenordnung

**Satz S (bewiesen relativ zu den genannten Bausteinen).** Unter (H) in (B335) gilt `CAN(t, p+2, p) ≥ p^t + c(p, t)` mit

`c(p, t) = min( max(D1, max_j D_E(j)), max(D_O(2), max_{j≥3} D_O(j)) )`.

Dabei ist `D1` der Wert aus Lemma 1′, nur wo μ gerechnet ist. `D_E(j)` kommt aus Lemma A, `D_O(2)` vom exakten Gegenspieler `j = 2`, `D_O(j)` aus der Mittelung, alle über `2 ≤ j ≤ t−2`.

*Beweis.* Gibt es eine exakte Schicht, so gilt Fall E (§3). Sonst gilt Fall O (§4). `□`

Die Werte stehen oben in der Tabelle, einzeln in `output.txt` (§5 dort). Beide Programme stimmen überein: `bounds2.py` prüft jeden Eintrag `D` mit „zulässig bei `D`, unzulässig bei `D−1`“.

**Größenordnung (bewiesen, aus Folgerung F).** Für festes `t` und `p → ∞` gibt Folgerung F

`c(p, t) ≥ (1 − o(1)) · min{ p^{t−j+1}/(t−j+1)! , (t−j+1)! p^{j−1}/j }`.

Mit `j = ⌊t/2⌋ + 1` (zulässig für `t ≥ 5`) ist das `Ω(p^{⌊t/2⌋})`. Bei `t = 4` gibt es nur `j = 2` und `c = Θ(p)`, gerechnet `4p − 3` für `p ≥ 13`. Fall E ist in führender Ordnung um den Faktor `j` größer als Fall O. Mit Vermutung V wäre er sogar `≈ t p^{t−2}`.

## 6. Vergleich bei `p = 7` (unbedingt)

Bei `p = 7` braucht keine Stufe eine Annahme:
- Die Ebene der Ordnung 7 ist eindeutig, also gilt (H).
- KKÖ 2015 (Thm. III.7) macht jeden `(n, 7^k, d)_7`-Code mit `k, d ≥ 3` linear. Damit entfällt Fables Satz 3 für `Y`, und Netze mit Defizienz `≤ 2` liegen nach Bruck (`7 > p_B(1) = 4`) in `AG(2, 7)`.
- Schritt 2 und 3 von Lemma E brauchen nur Segre für 7- und 8-Bögen. Außerdem sind alle drei Fälle `(t, j) = (4,2), (5,2), (5,3)` mit beiden Programmen vollständig nachgezählt (§2).

| | bisher (Repo, Literatur) | hier |
|---|---|---|
| `CAN(4, 9, 7)` | `≥ 2429` (Satz B, `R4_APLUS_HEBEN_OPUS.md`) | `≥ 2429` (gleich; Satz S mit `t = 4` ist Satz B) |
| `CAN(5, 9, 7)` | `≥ 16808` (`7⁵ + 1`, KKÖ Kor. III.8, [`LITERATURE_CHECK_CAN_QPLUS2.md`](../LITERATURE_CHECK_CAN_QPLUS2.md)) | **`≥ 16946`** (`+139`; Fall O, `j = 3`) |

Belegart von `16946`: Handbeweis C bis Gegenlese; Rechenteile B-r-Kandidat. Abgleich mit der ca-tools-Tabelle **nicht gemacht** (keine Tabellenkopie im Repo). Er ist vor jeder Meldung nötig (`RULES.md`, „Meldung nach außen“, 2a).

## 7. Ziel B: `q = 10`

**Quellen:** Lam–Thiel–Swiercz 1989 (keine projektive Ebene der Ordnung 10; rechnergestützt). Bruck 1963, Thm. 4.3 mit Korollar: Ein Netz der Ordnung `n` mit Defizienz `δ ≥ 1` und `n > p_B(δ−1)` ist in eine affine Ebene einbettbar. Bei `δ = 1` gilt das für jedes `n`, bei `δ = 2` für `n > 4`. Beides aus zweiter Hand (Fable §2.9, Dot); nicht im Original gelesen.

**Satz T (bewiesen relativ zu LTS und Bruck).** Für `t = 3, 4, 5` gibt es kein `OA(10^t; t, 12, 10)` mit Index 1. Stärker: In jedem `CA(N; t, 12, 10)` mit `t ∈ {3, 4, 5}` ist keine Faser über `j ≤ t−2` Spalten exakt, und es gilt

`CAN(t, 12, 10) ≥ 10^t + 10^{t−2} · ε(14−t)` mit `ε(k) = CAN(2, k, 10) − 100 ≥ 1`,

also `CAN(3, 12, 10) ≥ 1010`, `CAN(4, 12, 10) ≥ 10100`, `CAN(5, 12, 10) ≥ 101000`.

*Beweis.*
1. *Verkürzung.* Ein `OA(10^t; t, 12, 10)` mit Index 1 gibt durch Festhalten von `t−2` Spalten ein `OA(100; 2, 14−t, 10)`, also ein Netz der Ordnung 10 mit `14−t` Parallelklassen. Seine Defizienz ist `11 − (14−t) = t−3`.
   - `t = 3`: Defizienz 0, eine affine Ebene der Ordnung 10. Widerspruch zu LTS.
   - `t = 4`: Defizienz 1, nach Bruck vervollständigbar. Widerspruch.
   - `t = 5`: Defizienz 2 und `10 > p_B(1) = 4`, nach Bruck vervollständigbar. Widerspruch.
2. *Fasern.* Eine exakte Faser eines CA über `j ≤ t−2` Spalten ist ein `OA(10^{t−j}; t−j, 12−j, 10)`. Ihre Zweierschnitte sind wieder `OA(100; 2, 14−t, 10)`, nach 1 unmöglich. Also hat jede der `10^{t−2}` Fasern über `t−2` Spalten Überschuss `≥ 1`.
   - Genauer ist jede solche Faser auf den übrigen `14−t` Spalten ein `CA(100 + E; 2, 14−t, 10)`, also `E ≥ ε(14−t)`.
   - Summieren über die Zellen ergibt `d ≥ 10^{t−2} ε(14−t)`. `□`

Für `t = 3` ist das die Aussage „jede Schicht ist ein `CA(100+e; 2, 11, 10)` mit `e ≥ 1`“, für `t = 4` „jede Zweierfaser ist ein `CA(100+e; 2, 10, 10)`“. Werte `ε ≥ 2` würden die Schranke verdoppeln. Dafür müssten Phantome im Sinn von Lemma 2 (`R4_APLUS_HEBEN_OPUS.md` §3) für Stärke 2 und Ordnung 10 ausgeschlossen werden; das ist hier nicht gemacht.

**`t ≥ 6` (Herleitung, keine Rechnung).**
- Der Zweierschnitt hat Defizienz `t−3 ≥ 3`. Brucks Schranke verlangt dann `10 > p_B(2) = 23`, also greift sie nicht.
- Ein `OA(10^t; t, 12, 10)` liefert nur `(12−t)`-MOLS(10): sechs bei `t = 6`, fünf bei `t = 7`, vier bei `t = 8`, drei bei `t = 9`.
- Aus LTS mit Bruck folgt `N(10) ≤ 6`, denn 7 oder 8 MOLS(10) wären Netze mit Defizienz 2 bzw. 1 und ließen sich vervollständigen. Ob es 6-MOLS(10) gibt, ist offen; bekannt ist nur `N(10) ≥ 2`.
- **Bedingte Aussage (bewiesen wie Satz T):** Gibt es keine `(12−t)`-MOLS(10), so gibt es kein `OA(10^t; t, 12, 10)`, und es gilt `CAN(t, 12, 10) ≥ 10^t + 10^{t−2}`. Für `t = 6` ist das genau die Frage nach 6-MOLS(10). Die Fälle `t = 7, 8, 9` hängen an 5-, 4- und 3-MOLS(10), alle offen.
- `t = 10`: Bush (`t ≥ q` ⇒ `k ≤ t+1 = 11`) schließt das OA aus, also `CAN(10, 12, 10) ≥ 10^{10} + 1`. Das folgt nicht aus der Netzkette, denn 2-MOLS(10) existieren.
- `t = 11`: Der Summencode über `Z_10` ist ein `OA(10^{11}; 11, 12, 10)`, also `CAN(11, 12, 10) = 10^{11}`.

**Einordnung.** Satz T ist eine direkte Folge zweier bekannter Sätze. Neuheit ist nicht geprüft, ebenso wenig der Abgleich mit der ca-tools-Tabelle. Die Zahlen sind deshalb nur als „folgt aus LTS + Bruck“ zu führen.

## 8. Rechnungen, Reproduktion, Gates

| Programm | Zweck | Methode |
|---|---|---|
| `mu.c` | μ und tiefe Löcher (Programm 1) | Dualwörter mit Träger `S` per Gauß; alle Nebenklassen (Vertreter null auf den ersten `k` Positionen), modulo Skalar; inkrementelle Spaltenaddition, OpenMP |
| `mu2.py` | μ (Programm 2) | dividierte Differenzen; Normierung `{∞, 0, 1, λ, …}` ⊆ Nullstellen, `λ` aus den anharmonischen Bahnen; numpy |
| `holes2.py` | tiefe Löcher (Programm 2) | Lagrange-Interpolation; Vertreter null auf den letzten `k'` Positionen; Aussieben; Rangtest gegen `D_z` |
| `bounds.py` | Tabelle `c(p, t)` | Formeln §3–§4, Bisektion, Kontrolle gegen `q = 9` (36 und 210 wie dort) |
| `bounds2.py` | Zweitrechnung der Tabelle | je Eintrag „zulässig bei `D`, unzulässig bei `D−1`“; `j = 2` über explizite Vektoren, `j ≥ 3` über alle `m` |

- **Reproduktion:** `cd scripts/fernziel/ca_prim_stabil && ./run_all.sh > output.txt` (Laufzeiten nach stderr, 616 s); `sha256sum -c SHA256SUMS`.
- **μ(13, 5) = 55** mit `mu.c` allein (`LONG=1 ./run_all.sh`, alle 13¹⁰ − 1 Nebenklassen, 1452 s auf 4 Kernen): [`mu13_5.txt`](../../scripts/fernziel/ca_prim_stabil/mu13_5.txt). Ein Programm; geht nur in Spalte E der Tabelle ein, die `c` nicht bestimmt.
- **Hardware:** Intel Xeon @ 2,3 GHz, 4 Kerne, gcc 13.3 `-O3 -fopenmp`, Python 3 mit numpy 2.5.
- **Gates:** `sha256sum -c verifiers/SHA256SUMS` 3/3 OK, `git diff origin/main -- verifiers/` leer. Kein Array erzeugt, also kein Verifierlauf.
- **Nicht geändert** (Auftrag): `docs/THEOREMS.md`, `docs/RUN_LOG.md`, `STATUS.md`, `FERNZIEL.md`, `ANSAETZE.md`, `INDEX.md`. Der Eintrag in RUN_LOG fehlt deshalb und ist bei der Abnahme nachzutragen.

## 9. Offen

1. Gegenlese: Lemma E (vor allem Schritt 3, die Parametrisierung), Lemma A, Lemma G, Übertragung von Satz B_j auf beliebiges `p`.
2. Vermutung V (μ) beweisen. Für `c` ist sie nicht nötig, sie zeigt aber, wie viel Luft Fall E hat.
3. Fall O ist der Engpass. Ein exakter Gegenspieler für `j ≥ 3` (bei `q = 9`, `t = 5`: 210 gegen höchstens 243) oder eine Kombination mehrerer Ankermengen `J` könnte `c` bis zur Grenze `max_j min(p^j, G_j)` heben.
4. `q = 10`: `ε(11), ε(10), ε(9) ≥ 2` würde Satz T verdoppeln. Abgleich mit der ca-tools-Tabelle und Literaturwache zu `CAN(3, 12, 10)`.

## HANDOVER

```
branch: claude/ca-prim-stabil
commit: siehe PR
target: CAN(t, p+2, p) unter (H) im Bereich Nr. 335; q = 10, CAN(t, 12, 10)
ergebnis: Satz S: CAN(t,p+2,p) >= p^t + c(p,t), Tabelle p = 5..101 (z.B. c(11,5) = 315, c(101,7) = 6619684);
  p = 7 unbedingt: CAN(5,9,7) >= 16946 (bisher 16808), CAN(4,9,7) >= 2429 (gleich);
  q = 10: kein OA fuer t = 3,4,5, CAN(t,12,10) >= 10^t + 10^(t-2); t >= 6 nur bedingt (MOLS(10))
live_record: keiner
run_log (letzte 3, unveraendert): siehe docs/RUN_LOG.md (nicht geaendert, Auftrag)
gate_status: verifiers SHA 3/3 OK, git diff origin/main -- verifiers/ leer; kein Array
files: neu docs/fernziel/R4_CA_PRIM_STABIL_OPUS.md, scripts/fernziel/ca_prim_stabil/ / geaendert keine / geschuetzte Pfade: leer
deviations: Nachtrag 144 existiert am Basis-Commit nicht; THEOREMS/RUN_LOG/STATUS/... nicht geaendert (Auftrag);
  mu(13,5) nur ein Programm (bestimmt c nicht); ca-tools-Tabellenabgleich nicht gemacht;
  Budget ca. 1 h Wanduhr / 2,7 CPU-h (Auftrag: ca. 2 h Rechenzeit)
unverified: Lemma E, A, G, Satz B_j fuer allgemeines p, Satz S, Satz T (Handbeweise, C bis Gegenlese);
  Vermutung V (mu); Bruck/LTS/Segre/KKO aus zweiter Hand
repro: cd scripts/fernziel/ca_prim_stabil && ./run_all.sh > output.txt; sha256sum -c SHA256SUMS
decision_question: Gegenlese (Lemma E Schritt 3, Lemma A) vor Eintrag in THEOREMS; Option: exakter Gegenspieler j=3
  (Vorhersage p=7, t=5: c zwischen 139 und 294)
```
