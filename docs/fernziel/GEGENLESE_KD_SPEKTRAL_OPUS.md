Außerhalb der Stufen, Gegenlese, kein Status.

# Gegenlese Opus: (KD) spektral (Neon, Nachtrag 250)

25.12.2026 · Claude Code (Anthropic, Opus) · Lesestand `main @ c0d697b` (nach #746) · Gegenstand: [`LEMMA_Z_KD_NEON.md`](LEMMA_Z_KD_NEON.md) (Gemini 4 Neon), Abnahme und Einwände in [`R3_TQ_ABNAHME_2_CLAUDE.md`](R3_TQ_ABNAHME_2_CLAUDE.md), Nachtrag 250. Prüfer: [`scripts/fernziel/lemma_z_kd_spektral_gegenlese/`](../../scripts/fernziel/lemma_z_kd_spektral_gegenlese/) (`run_all.sh`, `SHA256SUMS`, 435 s auf 1 Kern, Xeon 2,3 GHz). Anderes Modell als der Autor. THEOREMS, RUN_LOG, STATUS und FERNZIEL sind nicht geändert.

Notation wie bei Neon: `n = q+2`, `B = q^q`, `Q = q^{q−2}`, `J = C(n,2)`, `|S| = B + d`, `d = cQ`, `|K| = (1−ε)B`, `A_K, A_S, A_KS` die durch `B` geteilten Gram-Einträge.

---

## Teil 1 – Urteil

| Nr. | Aussage bei Neon | Urteil |
|---|---|---|
| 1a | Lemma: `M₀ ⪰ 0`, Kern `V₀ ⊕ V_q ⊕ V_{q+1}`, Darstellung über `A`, `A₂` | **hält** |
| 1b | Satz S1 (Delsarte-Schranke, Spektralidentität, `L²`-Würfelstabilität) | **hält** |
| 1c | Folgerung `q = 3`, `|K| = 18` ⇒ `u(c) ≡ 1` | **hält** |
| 2a | Satz S2: drei Gram-Auswertungen | **hält** |
| 2b | Verlustidentität `2P₂(S) = (q−1)B + (q²+q−1)d + L(S)` | **hält** (Schreibweise von `L` präzisieren) |
| 3a | Korollar S2a (`ε ≥ 4/(4+C+2λ) − O(C/q)` unter `L ≤ λB`) | **hält** (Fehlerglied ungenau, Folgerung unberührt) |
| 3b | Korollar S2b (sechs Tiefmuldenzeilen widerlegt, `L` aus dem Profil) | **hält**; Spalte `ε_min` nicht reproduzierbar |
| 4a | Korollar S2c, unbedingter Teil `U ≥ (2 + 4/(c−2) − o(1))B/q` | **hält**; Größenordnung `ε = O(1/q)`, nichts für (FC₀) |
| 4b | Korollar S2c, „(FC₀) unbedingt an der Kante `c = 4`“ | **falsch als „unbedingt“**; bedingt richtig, aber nur ein Spezialfall von S2a (`λ = 1`) |
| 5a | Satz S3: Zeuge und Krawtchouk-Abschätzung `3 ≤ i ≤ q+2` | **hält** für `C > 2`; Voraussetzung `C > 0` zu schwach; zwei der vier Kontrollläufe mit `η = 1/20` nicht nachvollziehbar |
| 5b | Satz S3 als Barriere für „jede 2-Punkt-Methode“, „Faktor 1,000“, „Kapitel abgeschlossen“ | **Lücke** (bewiesen nur für das aufgelistete Relax) |

### 1. Lemma, Satz S1, Folgerung `q = 3`

**1a hält.** `K₁(w) = (q+2)(q−1) − qw` gibt `K₁(q) = q−2`, `K₁(q+1) = −2`, `K₁(q−1) = 2q−2`, also keinen Eigenwert in `(−2, q−2)`. `(K₁+2)(K₁−(q−2)) = q(q+1−w)·q(q−w)`; auf `V_{q+2}` `2q²`, auf `V₀` `q³(q+1)`, und genau das nimmt `q(q+1)J/B` weg (`J` hat auf `V₀` den Eigenwert `q^{q+2} = q²B`). `A² = n(q−1)I + (q−2)A + 2A₂` gibt die Darstellung `(q²−q+2)I + 2A + 2A₂ − q(q+1)J/B`. Rechnerisch: Eigenwertformel `(q²−q+2) + 2K₁ + 2K₂ = q²(q−w)(q+1−w)` für alle `w` und `q = 2 … 60` exakt (`s1_spektrum.py`). Die Bemerkung zur Eindeutigkeit (bis auf Skalierung einziges nichtnegatives Polynom vom Grad 2 mit Nullstellen `q`, `q+1`) stimmt.

**1b hält.** `⟨1_K, A1_K⟩ = ⟨1_K, A₂1_K⟩ = 0` für Mindestabstand 3; daraus `⟨1_K, M₀1_K⟩ = |K|(q(q+1)U − 2(q−1)B)/B`. Mit `‖Π_w 1_K‖² = E_w/q^{q+2}` folgt die Spektralidentität. An allen 44 Codes der Zeugenverzeichnisse (`q = 3, 4, 5`) per DFT bestätigt. Die `L²`-Würfelstabilität habe ich neu hergeleitet: Für die Koordinatenmenge `T` (`|T| = q−1`) der festen Stellen ist `Σ_a |K ∩ c_a|² = q³‖P_T 1_K‖²`; jede Stützmenge vom Gewicht `w` liegt in `C(q+2−w, 3)` solchen `T`. Das gibt `Σ_c (u − ū)² = q^{−(q−1)} Σ_{w=1}^{q−1} C(q+2−w,3) E_w`, dann `C(q+2−w,3) ≤ (q+1)/6·(q−w)(q+1−w)` und `|K| ≤ B`.

**1c hält.** Ein Dreierschnitt fixiert `q−1 = 2` Stellen; sein Indikator liegt in `V₀ ⊕ V₁ ⊕ V₂`. Gleichheit in S1 gibt `E₁ = E₂ = E₅ = 0`, also `|K ∩ c| = |K|·27/243 = 2`, `u(c) = 1`. An den drei 18-Wort-Codes der Zeugen ist `E₁ = E₂ = E₅ = 0` gemessen.

### 2. Satz S2 und Verlustidentität

**2a hält.** Von Hand nachgerechnet:
- `g_SS`: `(q²−q+2)(B+d) + 4P₂ − q(q+1)(B+d)²/B`. Mit `4P₂ = 2(q−1)B + 2(q²+q−1)d + 2L` heben sich die `B`-Glieder weg, es bleibt `2L + (q²−q)d − q(q+1)d²/B`.
- `g_KS`: `⟨1_K, A₂1_S⟩ = ⟨1_K, A₂1_R⟩ = P_KR`, weil `K` keine Paare im Abstand 2 hat. Dabei zählt `P_KR` jedes Paar aus `K × R` einmal.
- `g_KK`: wie in S1.

An 53 geradeneinfachen blockierenden Mengen (`q = 3, 4, 5`) ist `g_KS² ≤ g_KK·g_SS` exakt erfüllt (`messen.py`). Das Verhältnis ist meist weit unter 1 (bei `q = 4, 5` höchstens 0,12). Gleichheit tritt einmal auf (`q = 3`, `|S| = 33`, `|K| = 15`): Dort liegt `1_R` im Kern von `M₀`.

**2b hält.** N14 kommt aus der Geradeneinfachheit: Alle `n(q−1)` Nachbarn einer Zeile liegen außerhalb von `S`. Zwei Zeilen im Abstand 2 haben genau zwei gemeinsame Nachbarn, beide außerhalb von `S`. Für die Subtraktion gilt `C(c,2) − (c−1) = C(c−1, 2)` für `c ≥ 1`, und der Wert 1 für `c = 0`. An allen 53 Mengen ist die Identität ganzzahlig bestätigt.

*Präzisierung.* Neon schreibt `L = H₀ + Σ_{x∉S} C(cov−1, 2)`. Liest man `C(−1,2) = 1` wörtlich, ist `H₀` doppelt gezählt. Gemeint ist die Summe über `cov ≥ 1`; dann gilt auch `L = ½Σ g(g−1)`.

Zusätzlich exakt bestätigt ist die **Flächenform**
`L = Σ_F (m_F − 1)² − (q−1)B − (q²−q−4)d/2`.
Sie folgt aus `2P₂ = Σ_F m_F(m_F−1)` und `Σ_F (m_F−1) = Jd`.

### 3. Korollare S2a und S2b

**3a hält**, mit zwei Präzisierungen:
- **Rolle von `P_KR ≤ Jd`.** Blockierend und Mindestabstand 3 heißen: höchstens ein Wort von `K` je Fläche, also `P_KR = Σ_F |K∩F|(m_F−1) ≤ Jd`. Die Schranke geht nur in die untere Abschätzung von `A_KS` ein und kostet relativ `O(C/q)`. In der Tabelle aus 3b ändert `P_KR = Jd` statt `0` das Verhältnis `A_KS²/(A_K A_S)` um höchstens 9 %.
- **Fehlerglied.** Die exakte Schwelle ist `A_S ≥ A_KS²/A_K ≈ 4(1−ε)/(ε − 2/q)`. Die Korrektur ist relativ `2/(εq)`, nicht `O(C/q)`. Für die Folgerung `ε ≥ const` ist das harmlos: Die rechte Seite fällt in `ε` (Zähler fällt, Nenner `(1−ε)(q(q+1)ε − 2(q−1))` steigt bis `ε ≈ ½`, und `4(1−ε)/ε` fällt überall). Bei `εq` von der Ordnung 1, wie in den Profilzeilen, ist die wahre Schwelle aber bis zum Doppelten größer als `4(1−ε)/ε`.

„(FC₀) und (KD) für diese Klasse bewiesen“ ist richtig gelesen als: Kein `S` mit `L(S) ≤ λB` und `d ≤ CQ` enthält einen Code mit `ε < 4/(4+C+2λ) − o(1)`. Nach Satz M ist das für diese `S` auch (KD).

**3b hält.** Prüfung, ob `L(S)` richtig aus dem Profil bestimmt ist (`profil2.py`, Teil 2):
- Das Profil setzt `P_KR = 0` an, schwere Flächen mit genau `m` Zeilen (also `2P₂ = Jdm`) und `m = opus_m(q, d)` minimal mit N14.
- Jede Nicht-Zeile hat `cov ≤ 2`: Ecken, Fremdecken und gesättigte Kreuzzellen haben `cov = 2`, also `Λ₃ = 0`.
- Damit ist `L = H₀ = Jdm − (q−1)B − (q²+q−1)d`, genau die Zeile „N14 mit H0“ in `lemma_z_grosscode/output.txt` (`q = 64`: 0,00170898; `q = 256`: 0,505981).
- `(V)` (`2m ≤ q+1`) ist im Profil erfüllt, also verträglich mit `cov ≤ 2`.

Zwei Zeilen exakt nachgerechnet (`s2b_tabelle.py`, Brüche):

| Zeile | `L/B` | `A_K` | `A_S` | `A_KS` (`P_KR = 0` / `Jd`) | `A_KS²` | `A_K·A_S` | Faktor |
|---|---:|---:|---:|---:|---:|---:|---:|
| `q = 64, C = 5, ε = 1/10, m = 26` | `7/4096 = 0,0017` | 261 | 4,9191 | 117,970 / 112,733 | 13 917,0 / 12 708,8 | 1 283,9 | 10,8 / 9,9 |
| `q = 4096, C = 16, ε = 1/100, m = 514` | `4 203 011/1 048 576 = 4,0083` | 158 026,89 | 24,0127 | 8 123,94 / 8 107,93 | 65 998 464,0 / 65 738 563,7 | 3 794 650,0 | 17,4 / 17,3 |

Die übrigen vier Zeilen stimmen in `A_KS²` und `A_K·A_S` mit Neons Tabelle überein (Faktoren 15,1; 98,7; 1301,6; 52,1 bei `P_KR = 0`). Alle sechs Zeilen sind auch bei `P_KR = Jd` widerlegt. Die vier Zeilen des Muldenprofils aus Nachtrag 240 ebenso (Faktoren 6,1 bis 61), das „erst recht“ stimmt.

**Nicht reproduzierbar ist die Spalte `ε_min`.** Meine Werte, bei `P_KR = 0` bzw. `P_KR = Jd`:

| `q`, `C` | 64, 5 | 256, 5 | 1024, 5 | 4096, 5 | 4096, 8 | 4096, 16 |
|---|---:|---:|---:|---:|---:|---:|
| `P_KR = 0` | 0,4729 | 0,4068 | 0,4463 | 0,4004 | 0,3339 | 0,1436 |
| `P_KR = Jd` | 0,4377 | 0,3990 | 0,4441 | 0,3999 | 0,3333 | 0,1430 |

Neon hat 0,4485 / 0,4003 / 0,4447 / 0,4000 / 0,3333 / 0,1428. Die Abweichung beträgt bis 0,035; das Urteil berührt sie nicht.

*Zur Reichweite:* S2b tötet die Zeilen mit minimalem `m`, nicht die Profilidee. Neons eigener Ausweg in §6 (`m` um `⌈4/(Cε)⌉` anheben) reicht bei endlichem `q` nicht immer: Er verletzt bei `q = 64` (V) und erfüllt S2 bei `q = 1024, ε = 1/100` noch nicht. Der Grund ist die Korrektur `ε − 2/q` aus 3a.

### 4. Korollar S2c

**4a hält.**
- Geradeneinfach gibt `m_F ≤ q`, also `2P₂ ≤ qJd` und `A_S ≤ (c−2)q + 2c + 2 + O(c/q)`.
- Mit `ε = x/q` in S2 folgt `x ≥ 2 + 4/(c−2) − O(c/q)` für festes `c > 2`.
- Das ist eine Schranke der Ordnung `U = Θ(B/q)`, also `ε = O(1/q)`. Für (FC₀), das festes `ε > 0` verlangt, liefert sie nichts.
- Dieselbe Rechnung mit `L ≥ 0` gibt `c ≥ 2 − O(1/q)` für jedes geradeneinfache blockierende `S`. Nr. 315 gibt sogar `c ≥ 4 − o(1)`.

**4b ist als „unbedingt“ falsch, bedingt richtig und dann ohne Mehrwert:**
1. Die Aussage setzt `m_F ≤ (q+1)/2` für alle Flächen voraus. Die Überschrift in §1 (Punkt 4) und die Formulierung „(FC₀) unbedingt an der Kante `c = 4`“ sind daher falsch. Der Abnahme-Einwand in Nachtrag 250 trifft zu.
2. Die Voraussetzung erzwingt selbst `c ≥ 4 − 4/q − O(1/q²)`, denn `L ≥ 0` und `2P₂ ≤ (q+1)Jd/2` geben `L/B ≤ (c/4 − 1)q + 1 + O(c/q)`. Die Aussage betrifft also nur die Schicht `4 − O(1/q) ≤ c ≤ 4`. Dort ist `L ≤ (1 + O(1/q))B`, und `ε ≥ 2/5` ist genau S2a mit `λ = 1`: `4/(4+4+2) = 2/5`.
3. Für `c > 4` bleibt auch mit der Voraussetzung nur Ordnung `1/q`, nämlich `2 + 8/(c−4)`, und das stimmt.
4. „Insbesondere für `cov ≤ 2`, auch bei beliebigem `H₀`“ ist richtig, wird aber bei Neon nicht begründet. Es ist Fables (V) (Nr. 377, B). Ein kurzer zweiter Beweis ist die **lokale Flächenidentität**: `Σ_{x∈F∖S} cov(x) = 2m_F(q−1) + Σ_{F′} m_{F′}`, summiert über die `q(q−1)` parallelen Nachbarflächen `F′` (eine feste Stelle geändert). Wegen `m_{F′} ≥ 1` folgt `Σ_{x∈F∖S}(cov(x) − 2) ≥ q(2m_F − q − 1)`. Bei `cov ≤ 2` heißt das `m_F ≤ (q+1)/2`. Die Identität und die Ungleichung sind an allen Flächen aller 53 Mengen exakt bestätigt. Jede Fläche mit `m_F > (q+1)/2` enthält dort einen Punkt mit `cov ≥ 3` (bei `CA(4250;5,7,5)`: 250 von 250).

**Was wirklich unbedingt ist:** S1 (`ε ≥ 2(q−1)/(q(q+1))`) und 4a (`ε ≥ (2 + 4/(c−2) − o(1))/q`). Beide sind von der Ordnung `1/q`. Jede Aussage mit festem `ε` braucht eine Schranke an `L`.

### 5. Satz S3

**5a, Zeuge und Krawtchouk-Abschätzung: hält für `C > 2`.**
- **Gleichungen `i = 0, 1, 2`.** Die drei Gleichungen sind `Σ e_w`, `Σ (q−w)(q+1−w) e_w` und `Σ C(n−w,2) e_w`, für alle drei Paare. Sie legen `e_q`, `e_{q+1}`, `x_q`, `x_{q+1}`, `x_{q+2}` fest. Neons Formeln stimmen; die Hilfsidentitäten `2K₂ + 2(q+1)K₁ + (q+1)(q+2) = 2q²C(n−w,2)` (Flächenoperator) und `2K₂ + 2K₁ + (q²−q+2) = q²(q−w)(q+1−w)` gelten für alle `w`.
- **PSD.** Die Asymptotik bei `w = q−1, q, q+1, q+2` ist nachgerechnet, ebenso `det_{q+1} ∼ (3/2)θε(1−ε)q⁴`.
- **Krawtchouk.** Die Abschätzung ist richtig: Vandermonde für `i−a ≥ 3`, die Sonderfälle `i ≤ 5` von Hand. Die Konstante 34 ist großzügig. Exakt ist `max (q−1)³|K_i(w)|/K_i(0) = 3,91` für `9 ≤ q ≤ 200`; der Grenzwert ist 6, bei `i = 3`, `w = q−1`.
- **Dominanzschritt.** Für `KR` ist der Fehler nur `O(√ε/q)`, nicht `O(ε/q)`: Für die Nebendiagonale braucht man Cauchy–Schwarz. Er geht trotzdem gegen 0; `q₀` wird größer.
- **Fourierform von `Σ_c u(c)k(c)`** neu hergeleitet (wie in 1b); der gewichtete Defekt `(6α/C + ε)q` stimmt.
- **Exakt (Brüche, ganzzahlige Krawtchouk-Werte, alle `0 ≤ i ≤ q+2`).** Neons ausgeschriebener Lauf `q = 2048, C = 5, ε = 1/20, α = 3/10, η = 1/20` besteht vollständig: `L/B = 37,4012`, gewichteter Defekt 838,60.
- **Faktor.** Der Faktor „1,054“ ist gegen die asymptotische Schwelle 35,50 gerechnet. Die exakte S2-Schwelle bei diesem `q` ist `L/B ≈ 36,30`, der Faktor also 1,030.
- **Die weiteren Kontrollläufe** `q = 512` (`ε = 1/20`), `q = 1024` (`ε = 1/50`) und `q = 2048` (`ε = 1/100`) nennen kein `η`. Mit `η = 1/20` verletzen die ersten beiden PSD bei `w = q−1` und `w = q+2`. Der Grund: Die exakte S2-Schwelle verlangt dort `η > 0,089`, `0,110` bzw. `0,109`. Mit `η = 1/5` bestehen alle drei. Der Satz selbst (`q ≥ q₀(C, ε, α, η)`) ist davon nicht berührt; die Angabe „ebenso exakt verifiziert“ ist es.
- **Voraussetzung `C > 0` ist zu schwach.** Für `C ≤ 2` verletzt der Zeuge die gültige quadratische Ungleichung `Σ_F (m_F−1)(q − m_F) ≥ 0`, also `2P₂ ≤ qJd` (gerechnet bei `C = 3/2` und `C = 2`). Bei `C = 3/2` verletzt er zusätzlich `Σ_c |K∩c|·k(c) ≥ 0`, das braucht `α ≤ (1−ε)C/6`. Inhaltlich harmlos, weil jedes Array `c ≥ 2 − O(1/q)` hat. Es fehlt aber die Voraussetzung `C > 2`.
- **„verletzt F4c“ ist ein Wortfehler.** F4c ist eine bewiesene **untere** Schranke für den gewichteten Defekt. Der Zeuge liegt darüber, deshalb `α > 1/4`: Er **erfüllt** F4c und verletzt die Annahmen (KD) und (KD*).

**5b, Reichweite: Lücke.** Bewiesen ist die Barriere für das aufgelistete Relax: PSD je Grad, `a_i ≥ 0`, die Gleichungen für `i ≤ 2` und die Fourierform. „Jede 2-Punkt-Spektral- bzw. Delsarte-SDP-Schranke“ ist mehr. Zu den 2-Punkt-Daten gehören auch alle translationsinvarianten quadratischen Ungleichungen, die aus lokal gültigen Ungleichungen entstehen: Produkte gültiger linearer Schranken auf Flächen und Würfeln, symmetrisierte lokale Bilanzen. Sie folgen nicht aus Delsarte. Ein Beispiel ist `2P₂ ≤ qJd`, das bei `C ≤ 2` gerade den Zeugen abschneidet.

Ich habe acht solche Ungleichungen am Zeugen ausgewertet: die Flächenungleichung, die sechs Produkte aus `0 ≤ |K∩c| ≤ q`, `q ≤ |S∩c| ≤ q²` und F4 aus Nr. 372. Bei `C = 5` hält der Zeuge alle acht. Ein Gegenbeispiel zur Barriere ist das also nicht. Die symmetrisierten Fassungen von (E′), (E″), (L), (FE) sind nicht geprüft, bei Neon nicht und hier nicht. „Faktor 1,000“ und „schließen das Kapitel der 2-Punkt-Methoden vollständig ab“ sind deshalb nur für das genannte Relax belegt.

### 6. Messung `L(S)/B` (`messen.py`)

**Geltungsbereich.** Geprüft wurden alle vorhandenen `CA(N; q, q+2, q)` und CP-SAT-Zeugen im Repo. Geradeneinfach und blockierend sind 53 Mengen, davon 23 verschieden. Nicht geradeneinfach und daher nicht ausgewertet: `CA(34)`, `CA(36)`, `CA(40)` aus `kriterium_b_naben`, `CA(328;4,6,4)`, beide `CA(380;4,6,4)`, `CA(4550;5,7,5)` und die `R_beliebig`-Ergänzungen. `CA(420;4,6,4)` hat doppelte Zeilen.

| Menge | `q` | `d = |S|−B` | `c` | `H₀` | `Λ₃` | `L` | `L/B` | `L/d` | `L/(q²d)` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `CA(33;3,5,3)` (und 8 weitere mit `d = 6`) | 3 | 6 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |
| `CA(35;3,5,3)` Dot (und 4 CP-SAT-Mengen) | 3 | 8 | 2,67 | 0 | 16 | 20 | 0,741 | 2,50 | 0,278 |
| FC0 `q3_Q7` | 3 | 8 | 2,67 | 1 | 17 | 18 | 0,667 | 2,25 | 0,250 |
| CP-SAT `N = 36` (4 Mengen) | 3 | 9 | 3 | 1–2 | 20–26 | 27–37 | 1,00–1,37 | 3,00–4,11 | 0,33–0,46 |
| `CA(45;3,5,3)±` Dot | 3 | 18 | 6 | 3 | 65 | 156 | 5,778 | 8,67 | 0,963 |
| `CA(362;4,6,4)` (Faser + Ergänzung) | 4 | 106 | 6,63 | 17 | 456 | 556 | 2,172 | 5,25 | 0,328 |
| FC0 `q4_Q7` (404 Zeilen) | 4 | 148 | 9,25 | 149 | 977 | 1546 | 6,039 | 10,45 | 0,653 |
| `CA(4250;5,7,5)` | 5 | 1125 | 9 | 0 | 9750 | 14 125 | 4,520 | 12,56 | 0,502 |

**Antwort auf die Frage.**
- **Ist `L(S) = O(B)`?** An allen Mengen ist `L(S)/B ≤ 6,04`. `L` wächst ungefähr linear mit dem Überschuss: `L/B` liegt zwischen 0 und `0,97·c`, also `L ≤ 0,97·q²·(|S| − B)`.
- **Verhältnis zu `|S| − B`.** `L/(|S| − B)` liegt zwischen 0 und 12,6 und wächst wie `q²`. Jede Zeile über `B` kostet bis zu etwa `q²` Verlusteinheiten; das ist die Zahl der Überdeckungen, die eine Zeile neu beiträgt.
- **Wer trägt den Verlust.** Der Verlust kommt fast ganz aus dreifach überdeckten Punkten (`Λ₃`), kaum aus Löchern: `H₀/B ≤ 0,58`, bei `CA(4250)` ist `H₀ = 0`.
- **Vorbehalt.** Alle Mengen liegen bei `q ≤ 5` und weit außerhalb des asymptotischen Fensters. Für große `q` belegt das nichts.

---

## Teil 2 – Was sich ergibt (vermutet, nicht bewiesen)

1. **Linearer Verlust (LV).**
   - *Vermutung:* Es gibt ein absolutes `κ` mit `L(S) ≤ κ·q²·(|S| − B)` für jedes geradeneinfache blockierende `S ⊆ [q]^{q+2}`. Gemessen ist `κ ≤ 0,97` für `q ≤ 5`.
   - *Folge:* Mit S2a ergäbe das (FC₀) und (KD) mit `ε ≥ 4/(4 + (1+2κ)C) − o(1)`.
   - *Gleichwertige Form* (nach der Flächenform aus 2b): Das überschussgewichtete Mittel von `m_F − 1` liegt höchstens um eine Konstante über dem erzwungenen Wert `2(q−1)/c`. Schwere Flächen sind also nicht schwerer, als N14 verlangt.
   - Das ist eine Aussage über `S` allein, ohne `K`.

2. **Engstelle sind die Dreifachüberdeckungen, nicht die Löcher.**
   - *Messung:* An allen gemessenen Mengen entsteht `L` aus `Λ₃`, und jede Fläche mit `m_F > (q+1)/2` erzwingt lokal Verlust `q(2m_F − q − 1)`.
   - *Vermutung:* Ein Beweis von (LV) läuft über die Umkehrung: Verlust sitzt nur an Flächen mit `m_F > (q+1)/2`, plus `O(cB)`.
   - *Folge für Neons Gegenprofil-Test (§6, „Loch-Tiefmulde“ mit `H₀ ≈ 2B/ε`):* Er sollte mit der endlichen Schwelle `2(1−ε)/(ε − 2/q)` gerechnet werden, nicht mit `2/ε`. Besteht er dann die lokalen Bilanzen (L), (FE), (E″), so entscheiden S2 und die lokalen Bilanzen zusammen (KD) nicht. Die Frage liegt dann ganz bei `H₀ = O(B)` bzw. (LV).

3. **Was ein Schritt über S3 hinaus sehen muss.**
   - Der gewichtete Defekt ist exakt `εq − (q³/(C(n,3)C))·Σ_{w=1}^{q−1} C(q+2−w, 3)·x_w`. S2 kontrolliert davon nur die Ecke `w ∈ {q−1, q+2}`, über `x_{q−1}² ≤ e^K_{q−1}e^S_{q−1}`. Der Zeuge aus S3 legt die ganze `K`–`S`-Korrelation auf `w = q−1` und setzt alle niedrigeren Grade null.
   - *Vermutung:* Ein 3-Punkt- bzw. Würfel-SDP, das die Lage von `R` relativ zu den Löchern sieht (`1_R ≤ 1_Hol`), muss gerade `e^S_{q−1}` beschränken, die Spektralmasse von `S` im obersten Würfelgrad. Eine Schranke `e^S_{q−1} = O(1)` gäbe (KD*) für kleines `ε` schon ohne Schranke an das ganze `L`.
