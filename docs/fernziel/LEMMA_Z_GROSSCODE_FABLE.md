Außerhalb der Stufen, ungeprüft, kein Status.

# Lemma Z, große Codes in Fensterarrays: Landebilanz, Fremdecken, Tiefmulden

24.12.2026 · Claude Code (Anthropic) · Lesestand `main @ befa2ff` (nach #732) · Theorieauftrag, keine Gegenlese, kein Lean. Ausgangspunkt: [(KD)](LEMMA_Z_KD_OPUS.md) (Nachtrag 240: (H), (P), (Q), (E′), F4c, Satz M, Muldenprofil), [(FC₀)](LEMMA_Z_FC0.md) (Nr. 372), [Nabenreich](LEMMA_Z_NABENREICH_FABLE.md) (Nr. 371), Nr. 139, 141, 302–307, 366, 370. Prüfer: [`scripts/fernziel/lemma_z_grosscode/`](../../scripts/fernziel/lemma_z_grosscode/).

## Teil 1. Ergebnis und Urteil

**Ausschließen lässt sich hier weder, dass ein Fensterarray einen Code mit `(1−ε)B` Wörtern und Mindestabstand 3 enthält, noch, dass ein solcher Code ungleichmäßig liegt. Neu ist eine exakte lokale Bilanz (Landebilanz), die das Muldenprofil aus Nachtrag 240 in der gerechneten Form verbietet, und zwar alle vier Tabellenzeilen. Ein korrigiertes Profil mit tieferen Mulden besteht alle bekannten und die neuen Bedingungen. Der Fast-Code-Fall bleibt offen.**

1. **Landebilanz (L).** Für jeden Teilwürfel `Z` mit `τ` freien Spalten gilt `Σ_{x∈Z∖S}(cov(x) − 1) = (q−1)q^{τ−2} + ((τ−1)q − 1)·k_Z + Σ_e k_{Z×e}`. Für `τ = q+2` ist das N14, für eine Fläche `F` ist es `Σ_{x∈F∖S}(cov(x) − 1) = (q−1)·m_F + Σ_l k(c_l(F))`. Jede Zeile einer Fläche verlangt also `q − 1` Einheiten Überdeckungsüberschuss **in dieser Fläche**, dazu kommen die Überschüsse der `q` Würfel um sie. N14 ist die Summe; die Flächenform sagt, wo der Überschuss liegen muss.
2. **Fremdecken (FE).** Mit `Z` = Kreuz der Zeilen von `F` und `W` = Rest ist `Σ_{x∈W}(cov(x) − 1) ≥ |Σ_l k(c_l(F)) − m_F(q − m_F)| − Σ_{x∈Z}(cov(x) − 2)_+`. Eine schwere Fläche mit `m > √q` Zeilen enthält außerhalb ihrer Kreuze mindestens `m² − q` doppelt überdeckte Zellen, wenn auf den Kreuzen nichts dreifach überdeckt ist. Jede dieser Zellen ist Ecke einer anderen Mehrfachfläche, die `F` nur in diesem Punkt trifft. Schwere Flächen stehen nicht für sich: Sie werden von anderen an deren Ecken gekreuzt.
3. **Mit Marke `K` (E″).** Für eine `K`-freie Fläche mit `r` Zeilen aus `R` ist bei `P_KR = 0` `|Hol ∩ F| ≥ r(2q − r) + |Σ_l k − r(q − r)| − Λ₃(F)`, bei kleinstem Würfelüberschuss und ohne dreifach überdeckte Löcher also `r(2q − r) + |r² − q|`. (E′) aus Nachtrag 240 gibt nur `r(2q − r)`. Löcher von `F` genau auf den Kreuzen sind nur für `r² = q` möglich.
4. **Verlustfreier Fall (V).** Ist kein Wort mehr als doppelt überdeckt, so hat jede Fläche höchstens `(q+1)/2` Zeilen, und `d ≥ 4(q−1)B/(q³+q+6)`. `CA(33; 3, 5, 3)` nimmt das an (`d = 6`, alle Mehrfachflächen mit zwei Zeilen); für ungerade `q ≤ 10001` ist Gleichheit aus Teilbarkeitsgründen nur bei `q = 3` möglich.
5. **Das Muldenprofil aus Nachtrag 240 ist nicht realisierbar.** Es setzt Löcher = Kreuze und Ecken der Vielfachheit 2 an. Bei `C = 4` (`q = 64, 256, 1024`) ist `m = q/2 + 1` und verletzt (V); bei `C = 8`, `q = 4096` fehlen je schwerer Fläche `1 044 480` Einheiten in (L). In allen vier Zeilen verlangt (FE) rund `m²` Löcher außerhalb der Kreuze, das Profil hat keine.
6. **Tiefmuldenprofil (Negativbefund).** Setzt man die Mulden so tief an, wie (E″) verlangt (alle Löcher außerhalb der Kreuze sind Fremdecken, Würfeldefekt um schwere Flächen `≥ 2m − 1` statt `2m − m²/q`), so besteht das Profil Lemma 5a, F2, N14, N18 (d), (H), (P), (Q), F4c, das Würfelbudget **und** (L), (V), (FE), die Geradenform, gerechnet für `q = 64 … 4096`, `C = 5, 8, 16`, `ε` ab `≈ 1,3/q … 4/q`. Die Mulden werden dabei fast oder ganz `K`-leer. (KD) wird stärker verletzt als zuvor.
7. **Sternrelaxation.** Eine schwere Fläche mit ihren `q` Würfeln, als 0/1-Problem mit allen Bedingungen innerhalb des Sterns (Deckung, Geradeneinfachheit, `K` konfliktfreier Code, verlustfrei auf `F`): Für `q = 5, 7, 9, 11` und alle `2 ≤ m ≤ (q+1)/2` ist „Löcher = Kreuze“ unerfüllbar außer bei `m² = q` (`q = 9`, `m = 3`, erfüllbar), und die Höchstzahl der `K`-Wörter um `F` ist genau `(q−m)² − |m² − q|`. Die Schranke aus (E″) ist dort scharf; 15 Zeugen, ohne Löser geprüft.
8. **Einordnung.** (FC₀) enthält den gesättigten Bereich `U = Θ(B/q)` als Spezialfall; festes `ε` erleichtert nichts. Um die schweren Flächen ist `K` nach (E″) dünn oder leer, die lokale Lage ist dort die eines beliebigen Fensterarrays. Auf der Seite von `K` ist nichts zu holen: `K` ist bis auf `2P_KR + H₀` Punkte eine perfekte Kugelpackung des Komplements von `B₁(R)`, und eine robuste Fassung von F4a trägt nur bis `|K₀ ∖ K| < (q−1)B/(4J) ≈ B/(2q)` gestrichene Wörter (Satz R).

| Aussage | Belegart | Geltungsbereich |
|---|---|---|
| **(L) Landebilanz:** `Σ_{x∈Z∖S}(cov(x) − 1) = (q−1)q^{τ−2} + ((τ−1)q − 1)k_Z + Σ_{e∉T} k_{Z×e}`; für Flächen `(q−1)m_F + Σ_l k(c_l(F))` | C, Handbeweis (Doppelzählung); exakt nachgerechnet an allen Flächen und allen Würfeln von 52 Mengen, Stufe `n` als N14 | `S` geradeneinfach; Deckung wird nicht gebraucht |
| **(G) Geradenform:** `Σ_{x∈L∖S}(cov(x) − 1) = [L ∩ S = ∅] + Σ_{F⊃L}(m_F − 1)` | C, Handbeweis; exakt nachgerechnet an allen Geraden | `S` geradeneinfach |
| **(FE) Fremdecken:** `Σ_{x∈W}(cov − 1) = m_F(q − m_F) + Σ_l k_l − Λ_Z`, `Λ_Z ≤ 2Σ_l k_l`, `Λ_Z ≤ 2m_F(q − m_F) + Σ_Z(cov − 2)_+`, also `Σ_{x∈W}(cov − 1) ≥ \|Σ_l k_l − m_F(q − m_F)\| − Σ_Z(cov − 2)_+` | C, Handbeweis; alle vier Aussagen exakt nachgerechnet an allen Flächen | `S` geradeneinfach blockierend |
| **(LK):** `Σ_{x∈(Hol∩F)∖R}(c(x) − 1) = (q−1)(r_F + κ_F) + Σ_l k_l − N_nh(F)` | C, Folgerung aus (L); exakt nachgerechnet | `K ⊆ S` Code |
| **(E″):** `\|Hol ∩ F\| ≥ r_F(2q − r_F) + \|Σ_l k_l − r_F(q − r_F)\| − Λ₃(F) − 2N_nh(F)` für `K`-freie `F`; `≥ (2r_F − 1)q − Λ₃ − N_nh` | C, Folgerung aus (FE) und (LK); nachgerechnet an allen `K`-freien Flächen | `S` geradeneinfach blockierend, `K ⊆ S` Code |
| **(LS):** `Σ_{x∉S}(cov(x) − 1)·E(x) = (q−1)·Σ_F m_F(m_F − 1) + 3·Σ_c k(c)²`; mit Marke (LSK), daraus (L4) | C, Folgerung aus (L); exakt nachgerechnet | `S` geradeneinfach; (LSK), (L4): `K ⊆ S` Code |
| **(V):** `cov ≤ 2` auf `F ∖ S` ⟹ `m_F ≤ (q+1)/2`; verlustfrei ⟹ `d ≥ 4(q−1)B/(q³+q+6)`, je Gerade `Σ_{F⊃L}(m_F − 1) ≤ q − 1` | C, Folgerung aus (L), (G); nachgerechnet (21 verlustfreie Mengen) | `S` geradeneinfach blockierend |
| `CA(33; 3, 5, 3)` und alle 21 Testmengen mit `N = 33` sind verlustfrei und straff | Rechnung exakt | einzelne Mengen, `q = 3` |
| Straffe verlustfreie Arrays nur für `q = 3` | Teilbarkeit `(q³+q+6) \| 4(q−1)q^q`, gerechnet für ungerade `q ≤ 10001` | — |
| **Satz R (robustes F4a):** `K₀` Code mit `u₀(c) ≤ u`, `K = K₀ ∩ S`, `D = K₀ ∖ S`: `(q−1)B + (q²+q−1)d + H₀ ≤ (2u + 9)·J·d + 4J·\|D\|` | C, Handbeweis auf F4 (Nr. 372, B); alle Zwischenschritte exakt nachgerechnet an 10 Paaren `(S, K₀)` | `S` geradeneinfach blockierend |
| Muldenprofil aus Nachtrag 240 verletzt (L), (FE), bei `C = 4` auch (V) | Zählprofil, exakt mit Brüchen | die vier Tabellenzeilen |
| Tiefmuldenprofil erfüllt alle Bedingungen aus Nachtrag 240 §4 und (L), (V), (FE), (G) | Zählprofil (kein Array), exakt mit Brüchen | `q = 64 … 4096` |
| Sternrelaxation: „Löcher = Kreuze“ unerfüllbar für `m² ≠ q`; Höchstzahl `(q−m)² − \|m² − q\|` wird angenommen | Unerfüllbarkeit und Schranke: Handbeweis (Folgerung L3); Erfüllbarkeit: 15 Zeugen, ohne Löser geprüft; INFEASIBLE zusätzlich laut CP-SAT | `q = 5, 7, 9, 11`, `2 ≤ m ≤ (q+1)/2` |
| (FC₀); (KD) | offen | — |

Notation wie in [(KD)](LEMMA_Z_KD_OPUS.md): `n = q+2`, `B = q^q`, `Q = q^{q−2}`, `J = C(n,2)`. `S ⊆ [q]^n` ist geradeneinfach (keine zwei Zeilen im Abstand 1), blockierend heißt: `S` trifft jede Koordinaten-2-Fläche. `|S| = B + d`, `m_F = |S ∩ F|`. Ein Würfel `c` ist ein Dreierschnitt, `k(c) = |S ∩ c| − q`; `c_l(F)` ist der Würfel `dir F ∪ {l}` um `F`. Mit Marke: `K ⊆ S` Code mit Mindestabstand 3, `R = S ∖ K`, `U = B − |K|`, `u(c) = q − |K ∩ c|`, `Hol` = Wörter im Abstand `≥ 2` von `K`, `P_KR` = Paare aus `K × R` im Abstand 2. Neu:

- `cov(x)` = Zahl der Zeilen von `S` im Abstand genau 1 von `x`; für `x ∈ S` ist `cov(x) = 0`. `c(x)` = Zahl der Zeilen von `R` im Abstand 1. `X = {x ∉ S : cov(x) ≥ 2}`.
- Für einen Teilwürfel `Z` mit freier Spaltenmenge `T`, `|T| = τ ≥ 2`: `k_Z = |S ∩ Z| − q^{τ−2}`; `Z×e` ist der Teilwürfel mit freien Spalten `T ∪ {e}` um `Z`.
- Für eine Fläche `F` mit `m = m_F` Zeilen: Das **Kreuz** `Z(F)` besteht aus den Zellen von `F ∖ S` auf einer der zwei Geraden in `F` durch eine Zeile von `F`; `W(F) = F ∖ (S ∪ Z(F))`. Die Zeilen von `F` haben paarweise verschiedene Koordinaten in beiden Richtungen, also `|W| = (q−m)²`; `m(m−1)` Zellen von `Z` liegen auf zwei Zeilengeraden (**Ecken** von `F`), `2m(q−m)` auf einer. `ι(x) ∈ {0, 1, 2}` zählt die Zeilen von `F` auf den zwei Geraden durch `x`. `Λ_Z(F) = Σ_{x∈Z}(cov(x) − ι(x))` zählt die **Landungen** von außen auf dem Kreuz.
- `r_F = |R ∩ F|`, `κ_F = |K ∩ F| ∈ {0,1}`. `N_nh(F) = Σ c(x)` über die Zellen von `F`, die weder Loch noch Wort von `K` sind (jeder Summand ist ein Konflikt `K`–`R` im Abstand 2). `Λ₃(F) = Σ_{x∈Hol∩F}(c(x) − 2)_+`.
- `E(x) = Σ_{F∋x}(m_F − 1)` wie in Nachtrag 240. **Verlustfrei** heißt `cov(x) ≤ 2` für alle `x`.

### 1. Landebilanz

**Satz L.** Sei `S ⊆ [q]^n` geradeneinfach, `Z` ein Teilwürfel mit `τ ≥ 2` freien Spalten `T`. Dann

`Σ_{x∈Z∖S}(cov(x) − 1) = (q−1)·q^{τ−2} + ((τ−1)q − 1)·k_Z + Σ_{e∉T} k_{Z×e}`.

*Beweis.* Gezählt werden Paare `(p, x)` mit `p ∈ S`, `x ∈ Z`, Abstand 1. Eine Zeile `p ∈ Z` hat `τ(q−1)` solche `x`. Eine Zeile `p ∉ Z` hat ein solches `x` genau dann, wenn sie von den festen Koordinaten von `Z` in genau einer Stelle `e` abweicht, also in `(Z×e) ∖ Z` liegt, und dann genau eines. Wörter von `S` haben `cov = 0`. Also

`Σ_{x∈Z∖S} cov(x) = τ(q−1)·|S ∩ Z| + Σ_{e∉T}(|S ∩ (Z×e)| − |S ∩ Z|)`.

Mit `|S ∩ Z| = q^{τ−2} + k_Z`, `|S ∩ (Z×e)| = q^{τ−1} + k_{Z×e}` und `|Z ∖ S| = q^τ − q^{τ−2} − k_Z` bleibt `q^{τ−2}(n(q−1) − q² + 1) + k_Z(τq − n + 1) + Σ_e k_{Z×e}`, und `n(q−1) − q² + 1 = q − 1`, `τq − n + 1 = (τ−1)q − 1`. ∎

- **Fläche (`τ = 2`).** `k_F = m_F − 1`, also **(L)** `Σ_{x∈F∖S}(cov(x) − 1) = (q−1)·m_F + Σ_{l∉dir F} k(c_l(F))`.
- **Würfel (`τ = 3`).** `Σ_{x∈c∖S}(cov(x) − 1) = q(q−1) + (2q−1)·k(c) + Σ_e k(σ_e(c))` mit den Viererschnitten `σ_e(c) = c×e`.
- **Ganzer Raum (`τ = n`).** `(q−1)B + (q²+q−1)d`. Das ist N14 (Nr. 371); Kugellöcher stehen links mit `−1`.
- **Gerade.** Dieselbe Zählung gibt **(G)** `Σ_{x∈L∖S}(cov(x) − 1) = [L ∩ S = ∅] + e(L)`, `e(L) = Σ_{F⊃L}(m_F − 1)`.
- Lesart: Die Bilanz N14 gilt in jedem Teilwürfel für sich, mit den Überschüssen der umgebenden Teilwürfel als Quelle. In einer überschussfreien Fläche mit einer Zeile ist der Wert `q − 1`; das ist der Schubfachschluss von Bush an dieser Zeile. Die Flächenform ist linear in Dreierschnitt-Daten und dürfte in der Sache in den Schubfach- und Kq-Bilanzen stecken (Nr. 120, 142, 226); in dieser Form je Fläche habe ich sie im Register nicht gefunden. Neu ist jedenfalls die Auswertung in §§2–3.

**Folgerung L1.** Ist `S` blockierend, so ist `k(c_l(F)) ≥ m_F − 1` für jeden Würfel um `F`, also `Σ_{x∈F∖S}(cov(x) − 1) ≥ (2m_F − 1)q − m_F`.

**Folgerung L2 (verlustfrei, (V)).** Ist `cov ≤ 2` auf `F ∖ S`, so ist `q² − m_F ≥ (2m_F − 1)q − m_F`, also `m_F ≤ (q+1)/2`. Ist `S` verlustfrei, so folgt aus (G) `e(L) ≤ q − 1` für jede Gerade. Zwei Zeilen im Abstand 2 haben genau zwei gemeinsame Nachbarn, also `Σ_F m_F(m_F − 1) = Σ_{x∉S} C(cov(x), 2) = |X|`; mit N14 (`|X| − H₀ = (q−1)B + (q²+q−1)d`) und `m_F ≤ (q+1)/2`:

`(q−1)B + (q²+q−1)d ≤ ((q+1)/2)·J·d`, also `d ≥ 4(q−1)B/(q³+q+6) = (4 − O(1/q))·Q`.

- Die Konstante 4 für alle Arrays steht in Nr. 315; hier fällt sie im verlustfreien Fall in zwei Zeilen an, und (V) gilt je Fläche. Für gerades `q` ist `m_F ≤ q/2`, und es folgt `d/Q ≥ 4q²(q−1)/(q³ − q² − 2q + 4) > 4`.
- Gleichheit verlangt, dass jede Mehrfachfläche genau `(q+1)/2` Zeilen hat und `(q³+q+6) | 4(q−1)q^q`. Für `q = 3` ist das `36 | 216`, `d = 6 = 2Q`, und `CA(33; 3, 5, 3)` ist ein solches Array: `cov ≤ 2`, `H₀ = 0`, jede Mehrfachfläche hat zwei Zeilen. Dasselbe gilt für alle 21 Testmengen mit `N = 33` (§8). Für ungerade `5 ≤ q ≤ 10001` ist die Teilbarkeit verletzt (`profil2.py`, Teil 1c).

### 2. Kreuz und Fremdecken

**Folgerung L3 (FE).** Sei `S` geradeneinfach und blockierend, `F` eine Fläche der Richtung `{i,j}` mit `m` Zeilen.

(a) `Σ_{x∈W(F)}(cov(x) − 1) = m(q−m) + Σ_l k(c_l(F)) − Λ_Z(F)`.

(b) `Λ_Z(F) ≤ 2·Σ_l k(c_l(F))`.

(c) `Λ_Z(F) ≤ 2m(q−m) + Σ_{x∈Z(F)}(cov(x) − 2)_+`.

(d) `Σ_{x∈W(F)}(cov(x) − 1) ≥ |Σ_l k(c_l(F)) − m(q−m)| − Σ_{x∈Z(F)}(cov(x) − 2)_+`.

*Beweis.* (a) Auf `Z` ist `cov = ι + (Landungen)`, und `Σ_Z(ι − 1) = m(m−1)` (Ecken). Also `Σ_Z(cov − 1) = m(m−1) + Λ_Z`, und (L) gibt den Rest: `(q−1)m − m(m−1) = m(q−m)`. (b) Eine Zeile `p ∈ c_l(F) ∖ F` landet genau dann auf dem Kreuz, wenn sie mit einer Zeile `r` von `F` die `i`-Koordinate oder die `j`-Koordinate teilt. Im ersten Fall liegt sie mit `r` in der Ebene `{x_i = r_i}` von `c_l(F)`. Die Zahl solcher `p` ist höchstens die Summe der `(m_P − 1)` über die Ebenen dieser Richtung, und die ist `k(c_l(F))`, weil jede Ebene eine Zeile enthält. Ebenso für `j`. (c) Eine Kreuzzelle mit `ι = 1` trägt `cov − 1 ≤ 1 + (cov − 2)_+` Landungen, eine Ecke `cov − 2`. (d) Aus (a) und (b) folgt `≥ m(q−m) − Σ_l k_l`, aus (a) und (c) `≥ Σ_l k_l − m(q−m) − Σ_Z(cov − 2)_+`. ∎

- **Zwei Regime.** Mit `Σ_l k_l ≥ q(m−1)` ist `Σ_l k_l − m(q−m) ≥ m² − q`. Für `m > √q` gewinnt das Kreuz: Es kann höchstens `2m(q−m)` Landungen verlustfrei aufnehmen, es kommen aber mindestens `q(q−1)` Zeilen von außen. Für `m < √q` und kleinste Würfelüberschüsse gewinnt der Würfel: Er lässt nur `2(m−1)` Landungen auf dem Kreuz zu. Null ist die rechte Seite nur bei `Σ_l k_l = m(q−m)`, bei kleinsten Überschüssen also nur für `m² = q`.
- **Fremdecken.** Eine Zelle `x ∈ W` mit `cov(x) ≥ 2` hat zwei Nachbarn `p, p′` außerhalb von `F`, in Würfeln `c_l(F)`, `c_{l′}(F)` mit `l ≠ l′` (Geradeneinfachheit). Sie liegen in der Fläche der Richtung `{l, l′}` durch `x`; diese trifft `F` nur in `x`, und `x` ist eine ihrer Ecken. Ist `cov ≤ 2` auf `F ∖ S`, so enthält `W` mindestens `|Σ_l k_l − m(q−m)|` solche Zellen. In einem verlustfreien Array, in dem jede Mehrfachfläche genau `m ≥ √q` Zeilen hat, wird also jede von mindestens `m² − q` anderen an deren Ecken gekreuzt, und im Mittel liegt jede Ecke in mindestens `(m² − q)/(m(m−1))` weiteren Mehrfachflächen außerhalb der Kreuze.
- **Volle Flächen sind nie verlustfrei.** Für `m = q` ist `W` leer, und (a) gibt `Σ_{x∈F∖S}(cov(x) − 2) = Λ_Z = Σ_l k_l ≥ q(q−1)`: Die `q² − q` Zellen einer vollen Fläche sind im Mittel mindestens dreifach überdeckt.
- **Richtung der Kreuzung.** Kreuzen sich zwei Flächen `F`, `F′` mit disjunkten Richtungen in `x ∉ S` und ist `cov(x) = 2`, so ist `x` Ecke von höchstens einer der beiden. Die Fremdecken definieren einen gerichteten Graphen auf den Mehrfachflächen; im Viererschnitt um `F` und `F′` gibt es je Paar höchstens einen Pfeil.
- Im Fenster ist `m ≈ 2q/C ≫ √q`. Der Anteil der Zellen außerhalb der Kreuze, die Fremdecken sein müssen, ist bei voller Sättigung der Kreuze `(m² − q)/(q−m)²`, ohne Sättigung `(2mq − m² − q)/(q−m)²`; der zweite Wert übersteigt 1 für `m > (1 − 1/√2)q ≈ 0,293 q`.

**Globale Form.** Multipliziert man (L) mit `m_F − 1` und summiert über alle Flächen, so steht links `Σ_{x∉S}(cov(x) − 1)·E(x)` und rechts `(q−1)Σ_F m_F(m_F − 1) + Σ_c k(c)·Σ_{F⊂c}(m_F − 1)`; jede der drei Richtungen in `c` hat Überschuss `k(c)`. Also

**(LS)** `Σ_{x∉S}(cov(x) − 1)·E(x) = (q−1)·Σ_F m_F(m_F − 1) + 3·Σ_c k(c)²`.

- Wegen `Σ_F m_F(m_F − 1) = Σ_{x∉S} C(cov(x), 2)` heißt das `Σ_{x∉S}(cov(x) − 1)·[E(x) − ((q−1)/2)·cov(x)] = 3Σ_c k(c)² ≥ 0`: Mehrfach überdeckte Wörter liegen, mit `cov − 1` gewichtet, im Mittel in Flächen mit Sternüberschuss mindestens `(q−1)·cov/2`. Die rechte Seite von (LS) ist mindestens `(q−1)²B`, die Gesamtmasse ist `Σ_x E(x) = q²Jd ≈ (C/2)q²B`. Im verlustfreien Fall tragen die `≈ qB` Wörter von `X` (Anteil `1/q` aller Wörter) also mindestens den Anteil `≈ 2/C` des Sternüberschusses.
- (LS) ist das Gegenstück zu (HS) aus Nachtrag 240 (`3Σ_c u·k = Σ_{x∈Hol}E(x) + (q−1)P_KR`): dort Löcher gegen Sternüberschuss, hier Überdeckung gegen Sternüberschuss.

### 3. Mit der Marke `K`

**Satz LK.** Sei `K ⊆ S` ein Code mit Mindestabstand 3. Für jede Fläche `F` ist

`Σ_{x∈(Hol∩F)∖R}(c(x) − 1) = (q−1)(r_F + κ_F) + Σ_l k(c_l(F)) − N_nh(F)`.

*Beweis.* Ein Wort `x ∉ S` ist Loch (dann `cov = c`) oder hat genau einen Nachbarn in `K` (dann `cov = c + 1`); zwei Nachbarn in `K` hätten Abstand `≤ 2`. Die Nichtlöcher tragen in (L) also `c(x)` bei, zusammen `N_nh(F)`. ∎

**Folgerung L4 (E″).** Sei `S` blockierend, `F` eine `K`-freie Fläche mit `r` Zeilen. Dann

`|Hol ∩ F| ≥ r(2q − r) + |Σ_l k(c_l(F)) − r(q − r)| − Λ₃(F) − 2N_nh(F)`,

und die Zahl der Löcher in `W(F)` mit `c ≥ 2` ist mindestens `|Σ_l k_l − r(q−r)| − Λ₃(F) − N_nh(F)`.

*Beweis.* `F` ist `K`-frei, also `m_F = r`. In (FE) (d) trägt ein Nichtloch aus `W` den Wert `c(x)` bei, ein Loch `c(x) − 1 ≤ [c ≥ 2] + (c − 2)_+`. Auf dem Kreuz ist `(cov − 2)_+ = (c − 2)_+` für Löcher und `c − 1 ≤ c` für Nichtlöcher. Das gibt die zweite Aussage. Das Kreuz samt Zeilen hat `r(2q − r)` Zellen; jede, die kein Loch ist, hat einen Nachbarn in `R ∩ F` und zählt in `N_nh`. ∎

- Für `P_KR = 0` und `cov ≤ 2` auf `F`: `|Hol ∩ F| ≥ r(2q − r) + (r² − q)_+`, für `r² ≥ q` also `(2r − 1)q`. (E′) gibt `r(2q − r)`. Der mittlere Defekt der `q` Würfel um `F` ist damit mindestens `2r − 1` statt `2r − r²/q`; für `r = q/2` ist das `q − 1` statt `3q/4`. Mit Satz H liegen um eine solche Fläche höchstens `q(q + 1 − 2r)` Wörter von `K`, für `r = (q+1)/2 − o(q)` also `o(q²)`.
- **Löcher = Kreuze ist starr.** Bei `P_KR = 0` verlangt `|Hol ∩ F| = r(2q − r)`, dass `Σ_l k_l = r(q − r)` ist oder Löcher in `F` dreifach überdeckt sind. Bei kleinsten Würfelüberschüssen ist das `r² = q`.
- An den Testmengen (alle weit außerhalb des Fensters, `q ≤ 5`) greift (E″) selten: `(2r − 1)q − Λ₃ − N_nh` liegt an 19 Flächen in 5 Mengen über `r(2q − r)`, sonst darunter, weil `Λ₃` und `N_nh` groß sind (§8).

**Gewichtete Form.** Aus (LS) und Satz LK: **(LSK)** `Σ_{x∈Hol∖R}(c(x) − 1)·E(x) = (q−1)Σ_F m_F(m_F − 1) + 3Σ_c k(c)² − Σ_F(m_F − 1)N_nh(F)`. Mit (HS) und `(c − 1) ≤ 1 + (c − 2)_+`:

**(L4)** `3Σ_c u(c)k(c) − (q−1)P_KR + Σ_{x∈Hol}(c(x) − 2)_+E(x) ≥ (q−1)Σ_F m_F(m_F − 1) + 3Σ_c k(c)² − Σ_F(m_F − 1)N_nh(F)`.

- Im verlustfreien, konfliktfreien Fall: `Σ_c k(c)(u(c) − k(c)) ≥ ((q−1)/3)·Σ_F m_F(m_F − 1) ≥ ((q−1)²/3)·B`. Wegen `Σ_c k(c) = qJd/3` ist der mit dem Überschuss gewichtete Defekt dann mindestens `(q−1)²B/(qJd) + k̄` (`k̄` = mit `k` gewichtetes Mittel von `k`), im Fenster `d = cQ` also mindestens `2(q−5)/c + k̄`. F4c gibt allgemein `(3/2)(q−4)/c − 27/4` und ohne Flächen über `q/2` Zeilen `2(q−4)/c − 9`.

### 4. Das Muldenprofil aus Nachtrag 240

Das Profil ([(KD)](LEMMA_Z_KD_OPUS.md) §4, `lemma_z_kd/profil.py`) setzt an: `P_KR = 0`; je Richtung `h = d/(m−1)` schwere `K`-freie Flächen mit `m` Zeilen; jede Ecke `c = 2`, jeder andere Nachbar von `R` hat `c = 1`; Würfel um schwere Flächen mit Defekt `u_p = ⌈2m − m²/q⌉`, also Löcher der schweren Fläche = Kreuze; `m` die kleinste Zahl, die N14 erfüllt.

[`profil2.py`](../../scripts/fernziel/lemma_z_grosscode/profil2.py), Teil 1, rechnet dieselben vier Zeilen:

| `q` | `C` | `m` | (V): `2m ≤ q+1` | (L): Bedarf `(2m−1)q − m` | Angebot `m(m−1) + 2m(q−m) + (q·u_p − m(2q−m))` | Fehlbetrag | (FE): Löcher in `W` nötig | im Profil |
|---:|---:|---:|---|---:|---:|---:|---:|---:|
| 64 | 4 | 33 | verletzt | 4127 | 3103 | 1024 | 1025 | 1 |
| 256 | 4 | 129 | verletzt | 65 663 | 49 279 | 16 384 | 16 385 | 1 |
| 1024 | 4 | 513 | verletzt | 1 049 087 | 786 943 | 262 144 | 262 145 | 1 |
| 4096 | 8 | 1025 | erfüllt | 8 391 679 | 7 347 199 | 1 044 480 | 1 046 529 | 2049 |

- Das Angebot ist großzügig gerechnet: jede Ecke `+1`, jede andere Kreuzzelle `+1` (volle Sättigung, im Profil nicht vorgesehen), jedes weitere Loch `+1`. Der Fehlbetrag ist `m² − q` bis auf Rundung von `u_p`.
- Bei `C = 4` braucht N14 mit Ecken der Vielfachheit 2 `m = q/2 + 1` Zeilen; nach (V) hat eine verlustfreie Fläche höchstens `q/2` (`q` gerade). Verlustfrei verlangt `d/Q ≥ 4,0019` (`q = 64`), `4,00012` (`q = 256`), `4,000008` (`q = 1024`); `C = 4` liegt knapp darunter.
- Der Befund aus Nachtrag 240 („diese Zählungen entscheiden (KD) nicht“) bleibt richtig, der Zeuge dafür war aber kein mögliches Zählbild eines Arrays.

**Tiefmuldenprofil.** `profil2.py`, Teil 2, ändert zwei Dinge. Erstens darf ein Anteil `σ` der Kreuzzellen gesättigt sein (`s = 2σm(q−m)` Landungen, das verlangt im Mittel `D = 1 + σ(q−m)/(m−1)` schwere Flächen je Zeile und Achse, zulässig bis `(q−1)/(m−1)` nach (G) und bis `s ≤ 2q(m−1)` nach (FE) (b)). Zweitens liegen in `W` genau `a = 2mq − m² − q − s` Löcher, alle Fremdecken; `|Hol ∩ F| = m(2q − m) + a`, `u_p = |Hol ∩ F|/q`. Gewählt ist das kleinste `σ` mit `a ≤ (q−m)²`. Geprüft werden alle Bedingungen aus Nachtrag 240 §4 mit der neuen Tiefe und dazu (V), (L) als `0 ≤ a ≤ (q−m)²`, die Sättigungsschranken, `D ≤ t`, sowie die Zahl der Flächen je Ecke gegen `C(n−2, 2)`.

| `q` | `C` | `ε` | `m` | `σ` | Fremdecken `a` je schwerer Fläche | `u_p` | `t` | alle Bedingungen |
|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 64 | 5 | 1/10 | 26 | 0,579 | 1444 `= (q−m)²` | 64 `= q` | 26,9 | erfüllt |
| 256 | 5 | 1/20 | 103 | 0,586 | 23 409 `= (q−m)²` | 256 `= q` | 51,0 | erfüllt |
| 1024 | 5 | 1/100 | 410 | 0,583 | 376 996 `= (q−m)²` | 1024 `= q` | 251,2 | erfüllt |
| 4096 | 5 | 1/1000 | 1639 | 0,584 | 6 036 849 `= (q−m)²` | 4096 `= q` | 2503 | erfüllt |
| 4096 | 8 | 1/100 | 1025 | 0 | 7 342 079 | 3586 | 400,7 | erfüllt |
| 4096 | 16 | 1/100 | 514 | 0 | 3 942 396 | 1926 | 802,1 | erfüllt |

- Bei `C = 5` sind die Mulden `K`-leer (`u_p = q`): Um jede schwere Fläche liegt kein Wort von `K`, jede Zelle außerhalb der Kreuze ist Fremdecke, und die Zeilen der schweren Flächen sind zu 58 % gesättigt. Bei `C = 8` und `16` genügt `σ = 0`; die Mulden haben Tiefe `0,88 q` bzw. `0,47 q`.
- Kleinstes `ε` (Raster `1/1000`, `C = 5`): `0,025` (`q = 64`), `0,005` (`q = 256`), `0,002` (`q = 1024`), `0,001` (`q = 4096`), also `εq ≈ 1,3 … 4,1` wie in Nachtrag 240.
- Das Budget bindet weiterhin nicht: Je Tripel kosten die Mulden `3h·u_p ≤ 3hq = 3qd/(m−1) ≈ (3C²/2)·Q`, verfügbar ist `U ≥ B/(q+1) ≈ qQ`.
- Das Profil ist kein Array und behauptet keine Existenz. Es zeigt: Auch mit (L), (FE), (V), (G) schließen Flächen-, Würfel-, Loch- und Punktbilanzen den Fast-Code-Fall nicht aus. Was sie erzwingen, ist ein bestimmtes Bild: tiefe, im Grenzfall `K`-leere Mulden, deren schwere Flächen einander an den Ecken kreuzen.

### 5. Sternrelaxation

[`stern.py`](../../scripts/fernziel/lemma_z_grosscode/stern.py) (CP-SAT, nicht Teil von `run_all.sh`) nimmt eine Fläche `F₀` mit `m` Zeilen aus `R` und ihre `q` Würfel. Unbekannt sind die Zeilen der Würfel außerhalb von `F₀` mit Marke `K` oder `R`. Verlangt wird alles, was ein geradeneinfaches blockierendes `S = K ⊔ R` mit `P_KR = 0` innerhalb des Sterns erfüllen muss: (a) jede Ebene jedes Würfels trägt eine Zeile, jede Gerade höchstens eine; (b) jeder Würfel hat Überschuss `m − 1`; (c) `K` hat höchstens ein Wort je Ebene und höchstens eine Landung je Zelle; (d) ein Wort von `K` ist allein in seinen drei Ebenen und auf seiner Landezelle, und diese liegt in `W`; (e) `cov ≤ 2` auf `F₀`.

- Modus **opus**: zusätzlich ist jede Zelle von `W` ein Nichtloch (Löcher = Kreuze).
- Modus **tief**: maximiere die Zahl `κ` der Wörter von `K` um `F₀`.

Nach (FE) (d) mit `Σ_l k_l = q(m−1)` und `cov ≤ 2` enthält `W` mindestens `|m² − q|` doppelt belegte Zellen, und nach (d) trägt keine davon ein Wort von `K`. Also `κ ≤ (q−m)² − |m² − q|`, und „opus“ ist für `m² ≠ q` unerfüllbar.

| `q` | `m` | opus | `κ` (tief, gefunden) | `(q−m)² − \|m² − q\|` |
|---:|---:|---|---:|---:|
| 5 | 2 / 3 | unerfüllbar / unerfüllbar | 8 / 0 | 8 / 0 |
| 7 | 2 / 3 / 4 | unerfüllbar (alle) | 22 / 14 / 0 | 22 / 14 / 0 |
| 9 | 2 / 3 / 4 / 5 | unerfüllbar / **erfüllbar** / unerfüllbar / unerfüllbar | 44 / 36 / 18 / 0 | 44 / 36 / 18 / 0 |
| 11 | 2 / 3 / 4 / 5 / 6 | unerfüllbar (alle) | 74 / 62 / 44 / 22 / 0 | 74 / 62 / 44 / 22 / 0 |

- In allen 14 Fällen wird die Schranke angenommen; (E″) ist in der Sternrelaxation scharf. Bei `m = (q+1)/2` ist der Stern `K`-leer und erfüllbar: Die straffe Tiefmulde ist lokal widerspruchsfrei.
- `q = 9`, `m = 3` ist der einzige Fall mit `m² = q`; dort gibt es einen Stern mit Löchern genau auf den Kreuzen und 36 Wörtern von `K`.
- „Unerfüllbar“ folgt aus (FE); CP-SAT meldet in den 13 Fällen INFEASIBLE (0,1 s bis 6,8 s). Die 15 Zeugen (14 tief, 1 opus) prüft [`check_stern.py`](../../scripts/fernziel/lemma_z_grosscode/check_stern.py) ohne Löser gegen alle Bedingungen, gegen (L) an `F₀` und gegen die Schranke.
- Grenze der Aussage: Der Stern enthält keine Bedingung an die Flächen, die `F₀` nicht berühren. Er zeigt lokale Erfüllbarkeit im Radius 1 und nicht mehr.

### 6. Robuste Fassung von F4a

Nachtrag 240, Teil 2, Punkt 2 fragt, ob eine robuste Fassung von F4a (gestrichene Wörter eines gleichmäßigen Codes zählen eins zu eins) den Fall schließt.

**Satz R.** Sei `S` geradeneinfach und blockierend, `K₀ ⊆ [q]^n` ein Code mit Mindestabstand 3 und `u₀(c) = q − |K₀ ∩ c| ≤ u` für alle Würfel, `K = K₀ ∩ S`, `D = K₀ ∖ S`. Dann

`(q−1)B + (q²+q−1)d + H₀ ≤ (2u + 9)·J·d + 4J·|D|`.

*Beweis.* Wie F4 (Nr. 372) mit `K₀` an Stelle von `K`. `R = S ∖ K`. Die linke Seite ist `Σ_{p∈S}Σ_j g_j(p)` (N14), `g_j(p) ≤ min(q−1, w_j(p)/2)`. (i) `Σ_{k∈K} g(k) ≤ P_KR ≤ Jd`. (ii) Für `r ∈ R` sei `δ⁰_j(r)` die Zahl der Flächen durch `r`, deren Richtung `j` enthält und die ein Wort von `K₀` tragen. `Σ_{r,j}δ⁰_j(r) = 2(P_KR + Π_D)` mit `Π_D = Σ_{w∈D}Σ_{F∋w} m_F`; eine Fläche durch `w ∈ D` enthält kein Wort von `K`, alle ihre Zeilen liegen in `R`. Paare mit `δ⁰_j ≥ q/2` gibt es höchstens `4(P_KR + Π_D)/q`, jedes hält `g_j ≤ q − 1`. (iii) Lemma E gilt für `K₀` wörtlich (der Beweis braucht `K₀ ⊆ S` nicht). Für die übrigen Paare folgt wie in F4 `Σ g_j ≤ (2/q)Σ_F(m_F − 1)Y⁰(F) ≤ 2u·Jd`. (iv) Jede Fläche enthält höchstens ein Wort von `D`, also `Π_D = J|D| + Σ_{w∈D}Σ_{F∋w}(m_F − 1) ≤ J|D| + Jd`. Zusammen `≤ Jd + 4(Jd + J|D| + Jd) + 2uJd`. ∎

- Für `D = ∅` ist `Π_D = 0`, und der Beweis gibt F4a zurück (`2u + 5`). Die Aussage trägt, solange `4J|D| < (q−1)B`, also `|D| < (q−1)B/(4J) ≈ B/(2q)`: Ein Code, der bis auf weniger als `≈ B/(2q)` Wörter in einem Array liegt und Defekt `≤ u` in jedem Würfel hat, erzwingt `d ≥ ((q−1)B − 4J|D|)/((2u+9)J)`.
- Darüber hinaus trägt sie nicht, und der Grund ist sachlich: Eine Zeile von `R` im Abstand 1 von einem gestrichenen Wort `w` hat `q + 1` gemeinsame Flächen mit `w` und ist an dieser Achse kostenlos „gut“. Weil jeder Code `U₀ ≥ B/(q+1)` hat, sind Streichungen der Ordnung `B/q` von der Größe des ohnehin vorhandenen Defekts. Die Einbettungsfrage aus Nachtrag 240 („bis auf `o(B)` Wörter in einem gleichmäßigen Code“) hilft daher auf diesem Weg nicht; gebraucht würde `o(B/q)`.

### 7. Einordnung

**Wo der Fall sitzt.** (FC₀) verbietet Codes mit `(1−ε)B` Wörtern, also insbesondere solche mit `(1 − c₁/q)B` Wörtern für jedes feste `c₁`. In diesem gesättigten Bereich liegen das Zählprofil aus Nr. 371 §6 (`≈ 2B/q` Nabenzeilen) und die Schnittstatistik des `L_4`-Zeugen (Nr. 371 §3: über 98 % der `≈ B` schweren Inzidenzen an Zeilen mit `t(p) > q`, also an höchstens `≈ B/q` Zeilen). F2 schließt ihn nur bis `U < (C/(C−1))·B/(q+2)`. Ein Beweis von (FC₀) muss diesen Bereich mit erledigen; festes `ε` ist keine Erleichterung.

**Gestalt des Codes.** Für `P_KR = 0`, `H₀ = 0` sind die Kugeln um `K` genau eine Zerlegung von `[q]^n ∖ B₁(R)`; allgemein bis auf `2P_KR + H₀` Punkte. `K` ist ein perfekter Code im punktierten Raum, und jede Strukturaussage über `K` ist eine über `R`. Stabilitätssätze für fast perfekte Codes greifen nur nahe der Kugelpackungsschranke, und dort ist der Fall durch F2 geschlossen. Dazwischen ist die Klasse nach Satz M (a) nach unten abgeschlossen, und Satz R zeigt, wie wenig Abstand zu einem gleichmäßigen Code genügt, um F4a zu verlieren. Eine kurze Literatursuche (alphaXiv, ein Durchgang) fand nichts zu Codes mit Mindestabstand 3 in `[q]^{q+2}` unterhalb der Packungsschranke; arXiv:2608.25716 ist im Register schon geschlossen (`TQ-TILING`).

**Lage der Löcher.** (E″) und (FE) sagen mehr als (E′): Die Löcher einer schweren Fläche sind ihre Kreuze **und** mindestens `|Σ_l k_l − r(q−r)|` Zellen außerhalb, und diese sind Ecken kreuzender Flächen. Die Lochmenge (gemeinsamer Träger der `K`-leeren Geraden, Nachtrag 240) enthält also um jede schwere Fläche ein zweites Geschlecht von Ecken. Die Bilanzen zwingen das Bild und verbieten es nicht.

**Ungleichmäßigkeit.** Sie ist erzwungen und stärker als bisher bekannt: mittlerer Defekt `≥ 2m − 1` um jede verlustfreie schwere Fläche, bei `m ≈ q/2` ist der Stern `K`-leer. Um die schweren Flächen ist `K` damit ohne Einfluss, und die lokale Aufgabe ist die eines beliebigen Fensterarrays. Der Fast-Code-Fall ist dort nicht leichter als Lemma Z selbst; leichter ist er höchstens in der Bilanz über alle Flächen, und die ist nach §4 erfüllbar.

**Wechselwirkung mit (St).** (St) ist die Gegenaussage in Dimension `q`: `τ(G_λ) ≤ 2M_λ`, also heißt `M_λ < κq²c_λ` für jedes `κ`, dass eine Schicht mit `c_λ ≤ KQ/q²` einen Code mit `(1 − 2κK)Q` Wörtern enthält. (St) sagt „Schichten sind Fast-Codes“, (FC₀) sagt „das Array ist keiner“. Die Landebilanz gilt in einer Schicht mit `q` statt `n` Spalten in der Form `Σ_{x∈F∖S}(cov_λ(x) − 1) = (q+1)m_F − 2q + Σ_l k(c_l(F))`; für `m_F = 1` ist das `−(q−1)` plus Würfelüberschüsse (ein exakter MDS-Code überdeckt nicht). Eine Kopplung beider Aussagen über (L) habe ich nicht gefunden: Der aus N17 gewonnene Code muss über die Schichten eines Ankerpaars nicht gleichmäßig sein, und F4a braucht Gleichmäßigkeit je Würfel.

### 8. Rechnungen

[`check.py`](../../scripts/fernziel/lemma_z_grosscode/check.py), [`profil2.py`](../../scripts/fernziel/lemma_z_grosscode/profil2.py), [`check_stern.py`](../../scripts/fernziel/lemma_z_grosscode/check_stern.py), gemeinsame Ausgabe [`output.txt`](../../scripts/fernziel/lemma_z_grosscode/output.txt). Ganze Zahlen und Brüche; Gleitkomma nur in der Anzeige. Keine Suche in `run_all.sh`.

- **Testmengen.** Dieselben 52 wie in Nachtrag 240: `CA(33)`, `CA(35)`, `CA(45)` plus und minus, `CA(4250; 5, 7, 5)` mit gierigem Teilcode; fünf Ergänzungen aus `lemma_z_fc0/witness`; drei ausgedünnte Paritätsmengen (`q = 3, 4, 5`, Seed `20261224 + q`); 39 CP-SAT-Zeugen aus `lemma_z_kd/witness`.
- **Kontrollen je Menge.** (L) an allen `J·B` Flächen; (L3) an allen `C(n,3)·q^{q−1}` Würfeln; Stufe `n` (N14); (G) an allen `n·q^{q+1}` Geraden; (LK); (LS), (LSK); (HS) erneut, (L4); (E″) in drei Fassungen; (V) je Fläche; (FE): Identität (a), beide Schranken für `Λ_Z`, Betragsschranke (d); Zahl der Fremdecken in `K`-freien Flächen. Für verlustfreie Mengen zusätzlich `max m ≤ (q+1)/2` und `d(q³+q+6) ≥ 4(q−1)B`.
- **Satz R.** Zehn Paare `(S, K₀)`: Hamming-Faser `Q′ = 4` gegen fünf Mengen bei `q = 3`; Hamming-Faser `Q′ = 5` gegen drei Mengen bei `q = 4`; die Spur `{Σx_i = 0, Σ i·x_i = 0}` über `F_7` auf `{0,…,4}^7` (1601 Wörter) gegen `CA(4250)` und die ausgedünnte Menge. Geprüft: N14 als Summe der Guthaben (mit 420 erweitert), `Π_D ≤ J|D| + Jd`, `Σδ⁰_j = 2(P_KR + Π_D)`, Guthaben der `K`-Zeilen, Zahl guter Paare, Lemma E für `K₀` an allen Flächen, Guthaben der armen Paare, Schlussungleichung. Rechts/links zwischen 7,4 und 11,6; die Tests prüfen den Beweis, nicht die Schärfe.
- Zusammen 1131 Einzelkontrollen in `check.py`, 136 in `check_stern.py`; keine schlägt fehl.

| Menge | `d` | max `cov` | `cov` = 0 / 1 / 2 / ≥ 3 | Verlust `Σ C(cov−1, 2)` | max `m` | `K`-freie Flächen mit `r ≥ 2` | davon Löcher | Fremdecken |
|---|---:|---:|---|---:|---:|---:|---:|---:|
| `CA(33; 3, 5, 3)` | 6 | 2 | 0 / 90 / 120 / 0 | 0 | 2 | 12 | 68 | 4 |
| `CA(35; 3, 5, 3)` | 8 | 4 | 0 / 84 / 108 / 16 | 20 | 3 | 35 | 210 | 9 |
| `CA(45; 3, 5, 3)` + | 18 | 5 | 3 / 41 / 89 / 65 | 153 | 3 | 99 | 652 | 18 |
| `CA(4250; 5, 7, 5)` | 1125 | 5 | 0 / 40 625 / 23 500 / 9750 | 14 125 | 4 | 12 597 | 271 240 | 45 430 |
| Faser `q = 4`, `Q′ = 5` + Ergänzung | 106 | 5 | 17 / 1414 / 1847 / 456 | 539 | 4 | 405 | 2776 | 110 |
| ausgedünnt, `q = 5` | 4026 | 7 | 8903 / 3902 / 12 805 / 45 364 | 126 049 | 5 | 36 392 | 746 504 | 74 296 |

- Alle 21 Mengen mit `N = 33` (`q = 3`) sind verlustfrei, haben `H₀ = 0`, 120 doppelt überdeckte Wörter und nur Mehrfachflächen mit zwei Zeilen. Das Optimum bei `q = 3` ist straff verlustfrei.
- `CA(4250; 5, 7, 5)` ist weit vom verlustfreien Fall (9750 Wörter mit `cov ≥ 3`); kein Array liegt im Fenster.
- **Sternrelaxation.** OR-Tools 9.15.6755, vier Threads, Seed `20261224`, Zeitlimit 300 s je Fall; Protokoll [`stern_log.txt`](../../scripts/fernziel/lemma_z_grosscode/stern_log.txt). Die Suche im Modus „tief“ endet, sobald die bewiesene Schranke erreicht ist (Status dann FEASIBLE); längster Fall 32 s, Lösezeit aller 28 Fälle zusammen 2,4 min. Ein Erstlauf mit 120 s Limit und ohne diesen Abbruch ([`stern_log_erstlauf.txt`](../../scripts/fernziel/lemma_z_grosscode/stern_log_erstlauf.txt), nach `q = 11`, `m = 3` abgebrochen) gab bis dahin dieselben Werte von `κ` und meldete OPTIMAL für `(q, m) = (5,2), (5,3), (7,4), (9,3), (9,5)`. An ihm fiel auf, dass die erste Fassung der Schranke (`q(q+1−2m)`, nur für `m² ≥ q` richtig) bei `m = 2` nicht erreicht wird; das führte auf (FE) (b).
- Python 3.13.18, NumPy 2.5.3, vier Kerne. `check.py` 6,3 s, `profil2.py` und `check_stern.py` unter 2 s; Ausgabe bytegleich wiederholt.

```bash
cd scripts/fernziel/lemma_z_grosscode
./run_all.sh
```

### 9. Urteil

**Zur Frage.** Nein in beiden Teilen. Ein Fensterarray mit einem Code aus `(1−ε)B` Wörtern lässt sich mit den hier gefundenen Mitteln nicht ausschließen, und dass der Code ungleichmäßig liegt, ist nicht auszuschließen, sondern erzwungen (F4b, jetzt mit der Tiefe aus (E″)).

**Was neu feststeht.** Die Bilanz N14 gilt in jedem Teilwürfel einzeln (Satz L). Auf Flächen gibt das drei Dinge, die über Nachtrag 240 hinausgehen: Löcher schwerer Flächen liegen nicht nur auf den Kreuzen; schwere Flächen kreuzen einander an Ecken, mindestens `m² − q`-mal je Fläche im verlustfreien Fall; verlustfreie Flächen haben höchstens `(q+1)/2` Zeilen. Das Muldenprofil aus Nachtrag 240 verletzt alle drei.

**Was nicht folgt.** Ein Widerspruch. Das Tiefmuldenprofil erfüllt alles, und die Sternrelaxation zeigt, dass die Schranken lokal angenommen werden. Auf den Stufen `τ ≥ 3` bindet die Landebilanz im verlustfreien Fall nicht mehr (Zellenvorrat `q^τ` gegen Bedarf `O(q^{τ−1})`); die Fläche ist die schärfste Stufe, und sie ist jetzt ausgewertet.

**Was ein Beweis bräuchte.** Eine Aussage über das Kreuzungsmuster: Jede schwere Fläche hat `≈ m²` einlaufende und `≈ m²` auslaufende Kreuzungen, je Viererschnitt höchstens eine je Flächenpaar und nur in einer Richtung. Ob ein solcher gerichteter Graph über allen `C(q, 2)` Viererschnitten um eine Fläche zugleich bestehen kann, ist eine Frage über mindestens fünf Spalten (zwei kreuzende Flächen und eine dritte Richtung). Das deckt sich mit Nr. 371 §3 und (FC₀) §5; die Landebilanz liefert dafür die erste exakte Zählgröße.

## Teil 2. Drei weiterführende Punkte

1. **Kreuzungsgraph im Fünferschnitt (offen).** Drei schwere Flächen mit paarweise disjunkten Richtungen brauchen sechs Spalten, zwei kreuzende Flächen und eine Zeile einer dritten fünf. Zu prüfen: ob die Bedingung „jede Zelle von `W(F)` ist Ecke höchstens einer kreuzenden Fläche und landet in höchstens zwei Würfeln“ zusammen mit der Sättigung der Kreuze eine Obergrenze für die Zahl der Fremdecken je Fläche unter `m² − q` gibt. Erster Test: die Sternrelaxation um zwei kreuzende Flächen erweitern (beide Sterne, gemeinsamer Viererschnitt).
2. **Verlustfreie Arrays als Testklasse (mittel).** `cov ≤ 2` ist die Klasse, in der die Profile aus Nr. 371 §6 und Nachtrag 240 leben. Dort ist `T = S ∪ X` eine Menge mit `|T ∩ L| = 1 + e(L)` für jede Gerade, `e(L) ≤ q − 1`, und jede Fläche hat `m ≤ (q+1)/2`. „Lemma Z für verlustfreie Arrays“ ist eine saubere Teilaussage; bei `q = 3` gibt es solche Arrays (`CA(33)`), für `q ≥ 5` kenne ich keines.
3. **(FE) gegen den `L_4`-Zeugen (klein).** (FE) (a) ist linear in Dreierschnitt-Daten; (c) und (d) brauchen die Verteilung von `cov` auf dem Kreuz, also das Punktgesetz zusammen mit der Fläche. Zu prüfen ist, ob der `L_4`-Zeuge (Nr. 314) die Folgerung für volle Flächen erfüllt (im Mittel dreifach überdeckte Zellen in jeder vollen Fläche) und ob (FE) mit der Marke `K` dort etwas abschneidet.

## Credit

(FC₀), F1, F2, Lemma E, F4, F4a, F4b, (KD): [LEMMA_Z_FC0](LEMMA_Z_FC0.md) (Nr. 372). (H), (HS), (Q), (P), (E′), F4c, Satz M, Muldenprofil, CP-SAT-Zeugen: [LEMMA_Z_KD_OPUS](LEMMA_Z_KD_OPUS.md) (Opus, Nachtrag 240). N14–N19, R″, Zählprofil der Nabenwelt: Fable (Nr. 371). Schubfachbilanz und Lokalisierung: Fable (Nr. 120, 142). Kq-Bilanz: ChatGPT, Opus (Nr. 226). `L_4`: Astra (Nr. 314); Konstante 4: Astra (Nr. 315). Lemma 5a: Fable und ChatGPT (Nr. 139). Hamming-Fasern: ChatGPT (Nr. 141). Hinweis auf den Punktträger leerer Geraden: Dot (Nachtrag 237). Satz L mit (G), Folgerungen L1–L4, (FE), (E″), (LS), (LSK), (L4), (V) mit dem Befund zu `CA(33)`, Satz R, Auswertung des Muldenprofils, Tiefmuldenprofil, Sternrelaxation, Rechnungen: Claude Code, dieser Auftrag.
