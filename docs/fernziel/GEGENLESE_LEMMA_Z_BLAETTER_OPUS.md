Außerhalb der Stufen, Gegenlese, kein Status.

# Gegenlese: Lemma Z – zwei Blätter, Reparatur, Struktur (Astra)

29.12.2026 · Claude Code (Anthropic, andere Modellfamilie als der Autor Astra/OpenAI) · Lesestand `main @ e16916b` (nach #849). Gegenstand: [ALLGEMEIN](LEMMA_Z_ALLGEMEIN_ASTRA.md) (Nachtrag 339), [REPARATUR](LEMMA_Z_REPARATUR_ASTRA.md) und [STRUKTUR](LEMMA_Z_STRUKTUR_ASTRA.md) (Nachtrag 340). Bezug: [THEOREMS](../THEOREMS.md) Nr. 417 (Route A), Satz G in [LEMMA_Z_GROSS_OPUS.md](LEMMA_Z_GROSS_OPUS.md) §5. Prüfskripte: [`scripts/fernziel/gegenlese_lemma_z_blaetter_opus/`](../../scripts/fernziel/gegenlese_lemma_z_blaetter_opus/).

Vorgehen: Jeder Beweisschritt der Schwerpunkte 1–3 von Hand nachvollzogen; die Teilschritte, die man klein rechnen kann, in neun eigenen Prüfungen P1–P9 nachgerechnet (§5). Die Astra-Skripte habe ich nicht benutzt. Schwerpunkt 4 nur auf Plausibilität. Die Abbruchregel kam nicht zur Anwendung: 1–3 sind vollständig gelesen.

## Teil 1: Urteil

### Übersicht

| Aussage | Urteil | Kern der Begründung |
|---|---|---|
| ALLGEMEIN Reservelemma (§1) | hält | Gitterbeweis vollständig; Newton/kgV-Teilbarkeit gilt (P1); Primzahlsatz durch Tschebyschow ersetzbar |
| ALLGEMEIN Produktlemma und Folgerung (§2) | hält | Bobkov-Ungleichung mit Tensorisierung über Minkowski; Ein-Faktor-Schritte nachgerechnet (P2, P3) |
| **ALLGEMEIN Satz 1** | **hält, Konstante präzisiert** | genau `τ ≤ (2 + 256√p + 2H_p)c`; `H_p ≤ 9·10¹² (log₂p)^{10}` nach den Konstanten des Berichts |
| ALLGEMEIN Folge (St*) im Fenster | **hält mit Korrektur** | gilt für jedes feste θ und jedes `c`, η und K spielen keine Rolle; mit den Konstanten des Berichts erst für `p > 2^{117}` (P8); nur für Schichten, die in zwei Blättern liegen |
| ALLGEMEIN Satz 2 (§5.1), Schnittkriterium (§5.2) | hält (tragende Schritte), Plausibilität | Induktion mit additivem Fehler nur auf Plausibilität gelesen |
| REPARATUR §1 (Produktrechnung (1), (2)) | hält | exakt nachgerechnet (P4) |
| REPARATUR §§2–3 (Reserve, k getrennte Phasen) | hält | rationales Gleichungssystem, Hadamard, Adjunkte; Bedingungen `N > r²`, `(2N)^{r−1} < p` erfüllt |
| REPARATUR §4 (3), §5 (4)–(8) | hält | Lagrange-Schranke (P6); Sonderindex der Fremdsyndrome korrekt |
| REPARATUR §6 (Verkleben zu exaktem OA) | hält | Faktor 2, Projektion ohne ∞ und eine endliche Achse |
| **REPARATUR Satz A**, Wachstum von k, Ausnahmen bis `p^{1/3−γ}c` | **hält** | alle `k`-Abhängigkeiten `exp(O(k² log log p))` |
| REPARATUR Korollar B | hält | — |
| STRUKTUR §2 (kleine Träger) | hält | — |
| STRUKTUR §3.1 Dreiecksargument | hält | `c₀ = 1/200` mit Spielraum (P5: Minimum ≈ 0,26) |
| STRUKTUR §3 Wahl der Richtung je Charakter | hält | sechs Klassen nach führendem Paar, Liste hängt nur von der Klasse ab |
| STRUKTUR §3.2 Verwerfen unvollständiger Gitter | hält | beide Fälle `d ≥ p/8`, `d < p/8` nachgerechnet |
| STRUKTUR §4 (G) | hält | (3) und alle drei Fälle geprüft; Paarzählungen (P7) |
| **STRUKTUR Satz S**, Folgerungen 1–3, (S+), (N) | **hält** | Folgerung 1 (drei beliebige Blätter) mit `r ≤ 3` |
| ALLGEMEIN §5 (Strategie) | plausibel | durch REPARATUR §7 und STRUKTUR (N) ausgeführt; offen bleibt ein Strukturbeweis |

Ich habe keinen Fehler gefunden, der eine Aussage umwirft. Die eine Korrektur betrifft die Reichweite der Folge (St*) (Schwelle, Klasse), nicht ihre Richtigkeit.

### 1. ALLGEMEIN, Satz 1

**Normierung und Verschiebungen (§1).** Mit `Hy = (0,1)` und Skalierung der Koordinaten (Syndrome bleiben dabei gleich) sind die `p` Spalten entweder alle `(1,t)`, `t ∈ F_p`, oder `(0,1)` und `p − 1` Werte `t`. Der Vektor mit Syndrom `(0,1)` auf `{i,j}` ist `(e_i − e_j)/(i − j)`, auf `{i,∞}` ist er `e_∞`. Jede 2-Fläche enthält genau einen Punkt von `C` (MDS, Stärke `p − 2`) und genau einen von `y + C`. Daraus folgt `B + y_ij ⊆ A` für alle Paare und umgekehrt, und `|A| − |B| = c`. Hält.

**Reservelemma, Teil 1 (Gitter).** Nachgerechnet:
- Hebung: `|B_j(k)| ≤ N·p/(10N) = p/10`; für `k > l` sind `B_j(k) − B_j(l)` und `(k − l)·[Steigung − s]` kongruent und beide `≤ p/10` im Betrag, also gleich. Dafür braucht man alle Paare einer Stufe in `R`; das ist gegeben.
- Teilbarkeit der Newton-Koeffizienten `c_d` durch `kgV(1,…,d)`: Das ist die bekannte Charakterisierung kongruenzerhaltender Funktionen, auf endlichen Intervallen mit derselben Induktion. P1 prüft alle Folgen mit `|B| ≤ V` bis `d = 6` (über 3,4 Mio. Folgen, 0 Fehler).
- `|Δ^D B| ≤ 2^D p/10 < kgV(1,…,D)` mit `D = 50m`: Der Primzahlsatz ist nicht nötig, eine Tschebyschow-Schranke `log kgV(1,…,D) ≥ 0,9D` für große `D` reicht. P8 zeigt `kgV(1,…,50m) > 2^{51m}` exakt ab `m = 5`.
- `P_{j+1}(2x) = 2P_j(x)` an `D + 1` Stellen bei Grad `< D` ergibt eine Polynomidentität; Leitkoeffizienten `κ_J = κ_0·2^{−J(d−1)}`; `|Δ^d P_0(0)| ≥ 2^{J(d−1)}` gegen `≤ 2^d p/10` ist für `d ≥ 2`, `J = 3m` widersprüchlich. Hält.
- Zusammenbau: Die Formulierung „für jeden gewünschten Punkt `t` (Vertreter 2 bis `p − 1`)“ ist so zu lesen, dass nur die Punkte von `U` gewünscht sind. Nur dann gilt `r = O(m⁴)`: `≤ 1 + 40m²` Gitter mit je `(N+1)(J+1) ≈ 300m²` Punkten. Jedes neue Gitter enthält Start und Mittelpunkt, die schon festgelegt sind (Stufe 1, `k = 1`). Hält.

**Teil 2 (Hoeffding).** Bedingt auf `i ∉ U` sind die Argumente `1/(i − j)` gleichverteilt auf `F_p^*`, Mittel `−1/(p−1)`; Hoeffding mit Abweichung `1/2` gibt `e^{−5m} ≤ p^{−7,2}`, die Vereinigung über `< p²` Paare `(i,k)` ist `< 1`. Die Verschiebung von `R` samt `U` lässt die Eigenschaft unverändert. Hält.

**Produktlemma (§2).** Ein Faktor: `P(x ∉ S, x − z ∈ S) = α(1−α) − Σ_{ξ≠0}|φ̂(ξ)|² Re E χ_ξ(z) ≥ α(1−α)/2` (P2: Minimum des Quotienten 1,28 über 377 zulässige Gesetze bei `p = 5, 7, 11`). Integration über die Niveaumengen von `g = (f − b)_+` und `h = (b − f)_+` (Median `b`, Dichte jeweils `≤ 1/2`), Cauchy–Schwarz, `(g′−g)_+² + (h−h′)_+² ≤ (f′−f)_+²` ergeben `Var f ≤ 64 E(Gf)²` (P2: größtes Verhältnis 2,5). Die Induktion ist die übliche Tensorisierung der Bobkov-Ungleichung: `G_i(E_y f) ≤ E_y G_i f` (Minkowski) und die Dreiecksungleichung der äußeren Norm. Die Folgerung über Indikatoren `1_{f>t}`: `I(1_S) = 0`, der Gradient lebt auf `{f ≤ t < g}`, und es gilt `Var ∫ ≤ ∫ Var`. Hält (P3).

**Beweis von Satz 1 (§3) und Konstanten.** Schnitte nach `x_∞ = w`, `c_w = |A_w| − |B_w| ≥ 0` über eine endliche Paarverschiebung, `Σ c_w = c`. Interne Paare geben `g ≥ f`, gemischte Paare `g(x) ≥ f(x − e_i/(i−j))`, also nach §2 `Var f ≤ 128√p·c_w/L`. Innere Faser: `|(F+y) Δ (F+y₀)| ≤ 2(g − f)`, und der Kontrapositionsschluss aus Teil 1 mit `s = a·y₀` gibt ein `y` mit Sehne `|χ(y−y₀) − 1| ≥ 4/(10N)`, also `E I(f) ≤ H_p·E(g − f)`. Die Varianzzerlegung `I(Ef) = E I(f) + Var f` liefert `Lβ(1−β) ≤ (128√p + H_p)c_w`. Löschen des kleineren Blattteils kostet `≤ c_w + 2Lβ(1−β)`. Zwischen Schnitten sind die einzigen Konflikte Paare `(x, x + e_∞)` mit `x ∈ C ∖ B`, `x + e_∞ ∈ A`; es sind genau `|A| − |B| = c` (wegen `B + e_∞ ⊆ A`). Ergebnis:

```
τ(T) ≤ (2 + 256√p + 2H_p)·c,   H_p = 2·binom(r,2)·(10N/4)²,   r ≤ (1+40m²)(N+1)(J+1).
```

Mit `N = 100m`, `J = 3m` ist `H_p ≲ 9·10¹²·m^{10}`. Der Satz ist so richtig, wie er dasteht (`O(log^{10} p)`).

**Folge (St\*) – Korrektur der Reichweite.**
1. Die Schranke hängt nicht von `c` ab. (St\*) gilt daher für jedes feste θ und jedes `c ≥ 0`, sobald `2 + 256√p + 2H_p ≤ θp`. η und K spielen keine Rolle; „im ganzen Fenster“ ist richtig, aber schwächer als das Bewiesene.
2. Mit den Konstanten des Berichts und θ = 5/48 (Nr. 417 mit `C = 3`, θ < 5/(16C)) gilt das erst für `p > 2^{117}` (P8). Jede Folgerung über Route A ist rein asymptotisch und sagt für erreichbare `q` nichts. Das widerspricht nichts, gehört aber in den Eintrag.
3. Die Folge gilt nur für Schichten, die nach koordinatenweiser Umbenennung in zwei Nebenklassen **eines** linearen `[p, p−2, 3]`-Codes liegen. Route A verlangt (St\*) für jede geradeneinfache blockierende Schicht im Fenster. Diese Klasse wird von Lemma Z nicht erzwungen. Der Bericht sagt das selbst („Für allgemeine Schichten bleibt (St\*) offen“), die Kopfzeile von TQ-STSTERN-ZWEIBLATT sollte es ebenso sagen.

**Voraussetzungen gegen Lemma Z.**
- *p prim:* Das ist wesentlich, nicht nur technisch, denn das Gitterlemma hebt Restklassen modulo `p` zu ganzen Zahlen. Lemma Z betrifft beliebige `q` (Nr. 283/285 ausdrücklich „ohne Körper“). Für Primpotenzen und Nichtprimpotenzen sagt Satz 1 nichts; für `q = p^h` bleibt nur Satz G (`c < pq`).
- *Länge n = p, Alphabet:* passt zu `T ⊆ [q]^q`, `Q = q^{q−2}`.
- *Trefferbedingung:* identisch (jede 2-Fläche getroffen).
- *Konflikte:* Satz 1 zählt Abstand 1 und 2, also eine Obermenge der Kanten aus Korollar 1b. „Geradeneinfach“ wird nicht gebraucht. Das stärkt die Aussage.
- Satz 1 verallgemeinert Satz G (gleiche Klasse `T = (C ∖ B) ∪ A₂`) im Primfall auf alle `c`, mit Faktor `O(√p)` statt 1.

**Zur Schärfe (P9).** Ein Schwellenbeispiel in genau dieser Klasse: `φ: F_p → {0,1}` mit `(p−1)/2` Einsen, `S(x) = Σ_{i≤p−2} φ(x_i)`, `B = {x ∈ C : S ≤ τ}`, `A = {x ∈ y+C : S ≤ τ+2}`. Da `y_ij` höchstens zwei Koordinaten ändert, gilt `B + y_ij ⊆ A`. Mit `τ` so, dass `c ≈ Q/p` (im Fenster), ist das wahre `τ(T) ≤ 2c` (Rand `τ < S ≤ τ+4`), während die Methode „kleineren Blattteil löschen“ etwa `0,07–0,15·√p·c` kostet (bei `p = 100003`: `21c`). Die Ungleichung `Lβ(1−β) ≤ 128√p·c` aus §3 ist hier bis auf `√log p` ausgeschöpft. Der Faktor `√p` ist also ein Verlust der Methode, nicht der Klasse (Teil 2, Punkt 1).

**ALLGEMEIN Satz 2 und §5.2 (Plausibilität, tragende Schritte nachgerechnet).** `E_x q_i ≤ e_w/L` (disjunkte Flächen eines festen Paares), `V_i ≤ (g−f)_+ ≤ D` wegen `h ≥ 0`, innere Faser `|(F+y) Δ (F+y₀)| ≤ 2(D + h)`, Restkonflikte über `e_∞` je Fläche eines festen Paares `(∞, j)` höchstens eine Kante, Summe `≤ b`. `A_p`, `B_p` stimmen. Die Induktion der Hilfsrechnung mit additivem Fehler habe ich nur auf Plausibilität gelesen: Die gemeinsame Konvexität von `(a − b − q)_+` trägt sie. Schnittkriterium §5.2: Überlebenswahrscheinlichkeit `ρ`, die drei Zeilen der Tabelle, „erklärt“ ab `e_S ≤ θb_S/2048` und ab `b_S ≥ p^{n−2}/(2λp−1)`, `(ρ − 1/4)M`: alles richtig. Reparaturkriterium §5.3 (`m_S ≤ b_S + r`): hält. Die behauptete Äquivalenz „Linien + Ebenen ⇔ OA“ habe ich nicht geprüft; sie wird später nicht benutzt.

### 2. REPARATUR

**§1 Produktrechnung.** In der Efron–Stein-Zerlegung wird `f_S` mit `t^{|S|}` gewichtet; daraus folgen `Var f = ∫ Σ_i ⟨∂_i f, W_i⟩ dt/t` und `∫ Σ‖W_i‖² dt/t² = Σ |S|/(2|S|−1)‖f_S‖² ≤ Var f`. Punktweise (2): `W_i(x) = t(h_i(x_i) − h̄_i)`, Varianz des `i`-ten Versuchs `t(1−t)Δ² + (1−t)Var_u h_i`, Orthogonalität der ersten Hoeffding-Terme. Die Folgerungen `O(√l)E G` bzw. für `P_iG` (Integrale π und 2) und `(Σ‖R_i‖²·Var f)^{1/2}` für Restterme sind richtig. P4 prüft (1) und (2) exakt auf `F_3³`, `F_5²`, `F_2⁴` (größte Ausschöpfung 0,14 der Schranke).

**§2 Reserve.** Normierung (Translation, Zeilenoperationen, Skalierung) richtig; die Spalte parallel zu `d` ist ∞. Eintrag `(v − ju)/(i − j) = u + (v − iu)/(i − j)` richtig. Hoeffding ohne Zurücklegen mit Abweichung `4√(log p/m)` gibt `p^{−8}` je Fall. `|R| = O(mL³)`, Liste `O(mL⁴)`. Die verbotenen Verschiebungen `(p^{1/4}+1)|R| ≤ p^{11/12+o(1)} = o(p)` brauchen `m ≤ p^{2/3}`. Das ist die eigentliche Rolle der oberen Grenze für `m` (neben der Optimierung in §7). Hält.

**§3 k getrennte Phasen.** Das Argument „kleine Steigungen ⇒ affin“ ist wörtlich das aus ALLGEMEIN. Mehrere Zentren: Jede rationale Lösung des Systems `(v−q)X_{qv} + (w−v)X_{vw} − (w−q)X_{qw} = 0` sind Steigungen eines Graphen; mit `≤ r` Steigungswerten und `N > r²` ist jede Stufe kollinear; benachbarte Stufen teilen die Sekante `(u, u + h_j)`; jedes Zentrum ist selbst eine Steigung des Gitters. Also ist der Lösungsraum konstant, Rang `r − 1`. Hadamard gibt `1 ≤ |det B| ≤ (2N)^{r−1} < p`. Die Adjunkte zeigt, dass alle Steigungen von `(det B)a` innerhalb `r(2N)^{r−1}δ < 1/(10N)` liegen, das ist ein Widerspruch. Hält. Für wachsendes `k` braucht man `N > k²` und `(200L)^k < p`; beides folgt aus `k² log log p = o(log p)`.

**§4 Innere Fasern (3).** `−1 ≤ Z_y ≤ k − 1`, Mittel `D − h`, Negativteil `≤ h`, zweites Moment `≤ kD + h`; Fourieridentität mit Potenzen `χ(y−y₀)^a`. Die Einträge der inversen Vandermonde-Matrix sind `≤ 2^{k−1}/(4δ)^{k−1}` (P6: größtes Verhältnis 0,47). Hält; Ganzzahligkeit geht genau hier ein.

**§5 Zwischen den Fasern.** (4): Die Punkte des vollen `a`-Blatts über `x` parametrisieren die Flächen bijektiv, der Blattwechsel ist eine Translation. Hält auch für nichtkonstante `h_g`. (5): Gram-Matrix mit Nebeneinträgen `|Mittel_j χ_{t(b′−b)λ}(1/(i−j))| ≤ ε`, kleinster Eigenwert `≥ 1/2`. (6): beide Richtungen nachgerechnet, einschließlich des weggelassenen `−P_i h`. (7): `‖(K−P_i)f_b‖ ≤ ε‖∂_i f_b‖`. Fremdsyndrome: Variablenwechsel `x ↦ x − z e_i` innerhalb der Erwartung, höchstens ein Index mit `v − iu = 0` (Beitrag `≤ t`), sonst `m` verschiedene Schritte, also `Mittel_j W² ≤ (p/m)P_iW_i²`. Das Integral gibt `1 + 2p/√m`. Abschluss mit `V ≤ 2A + B` und `pε² = O(p log p/m) ≤ O(√p log p)`. (8) hält.

**§6 Verkleben.** Größter Anteil, die übrigen je `≤ (1+μ)/2`, Kosten `≤ 4·(8)` bzw. `≤ 3μ`. Mit ∞: Projektion ohne ∞ und eine endliche Achse; gleiche rechte Seiten haben gleiche Bilder, verschiedene disjunkte; Blockierung der Flächen `(i, ∞)` erzwingt `(p − r)B ≤ L₀`; Austausch der Wiederholungen kostet `≤ L₀`; danach ist `w ↦ t_w − w` eine Permutation und `A` exakt (endliche Paare im Schnitt, Paare mit ∞ über die Permutation). `|T ∖ A| ≤ 2L₀`. Hält.

**Satz A, Folgen.** Hält, einschließlich wachsendem `k` mit Vorfaktor `exp(O(k² log log p)) = p^{o(1)}`. Ausnahmen bis `p^{1/3−γ}c`: mit `m = ⌊p^{2/3}⌋` ist `|T∖A| ≤ p^{o(1)}(p^{2/3}c + 2p^{2/3}e) = o(pc)`. Die wechselnden Anfänge und Schrittweiten auf der Geraden (dritte Folge) halten, denn die Beweise benutzen im Schnitt nur endliche Paare. Korollar B und die Ungleichung `ρM ≤ F p^{2/3}(c + E_J Σ_S e_S)` halten.

**Voraussetzungen.** `p` prim wie oben. `p − p^{1/4} ≤ n ≤ p` deckt `n = p` aus Lemma Z und die Schnitte aus §7 (`j ≤ p^{1/4}`). Trefferbedingung und Konfliktbegriff wie in Satz 1. Satz A verlangt Konzentration auf eine arithmetische Folge **bezüglich einer selbst gewählten** Prüfmatrix; nichts in Lemma Z erzwingt sie (§7 des Berichts sagt das).

### 3. STRUKTUR

**§2 Kleine Träger.** Ein Charakter bleibt unter der Mittelung über `C_U` erhalten, wenn `U` einen minimalen Träger verfehlt (Wahrscheinlichkeit `≥ 1 − md/n ≥ 3/4`). R §5 braucht nur Eigenschaft 1 der Reserve, `|U| ≥ 2` für `D ≥ 0` und verschiedene Punkte in `U`; das Gitter (Eigenschaft 2) wird nicht benutzt. Die einzige Änderung gegenüber R, nämlich beliebige Hauptsyndrome, ist durch die Zulässigkeit gedeckt: `v − iu ≠ 0` für jede Hauptdifferenz und jede Spalte `(1,i)`. Der Erwartungswert `(r+1)/(n−1)` geht in `ε` auf, weil `ε ≥ p^{−1/3}√log p ≫ p^{−1/2}`. Hält.

**§3.1 Dreiecksargument.** Für `B′ < A/4` trivial; sonst `||A+B′ζ|² − C′²| ≤ 3ηA²`, ein Intervall für `Re ζ` der Länge `≤ 12η`, zwei Punkte auf demselben Halbkreis, `Δ² ≤ 144η² + 24η`. `c₀ = 1/200` gilt. P5 sucht adversarial und findet als Minimum von `max_I ||A+B′ζ_I| − C′|/(Δ²A)` etwa 0,26. Das Minimum über `ξ_I` ist `||A+B′ζ_I| − C′|`, daher darf `ξ_I` frei bleiben. Hält.

**§3 Wahl der Richtung je Charakter.** Die tragenden Schritte:
1. Die Phase `ζ_I` hängt bis auf eine von `I` unabhängige Drehung nur von `χ(y_I(g₂ − g₁))` ab, wegen `y_I(g₂) − y_I(g₁) = y_I(g₂ − g₁)`.
2. Das führende geordnete Paar `(g₁, g₂)` hängt nur von `χ`, nicht von `I` ab. Für jedes der höchstens sechs Paare wird eine eigene Listenverteilung benutzt, normiert auf `g₂ − g₁ ↦ (0,1)`. Durch die Zulässigkeit sind alle Spalten endlich.
3. Das Budget (2) gilt für **jedes** `I`, unabhängig von `χ`. Daher ist `Σ_{χ in Klasse} E_Liste Σ_I |Ẑ_I(χ)|² ≤ |Liste|·(2b+a)/B`, und Summation über sechs Klassen kostet den Faktor 6.
4. `d(χ)` ist invariant unter Zeilenoperationen und Skalierung, und „affin“ bezieht sich in jeder Normierung auf den Zeilenraum `{α + βi}`.

Hält.

**§3.2 Verwerfen unvollständiger Gitter.**
- *`d ≥ p/8`:* Die Bilder von `0, 1, v` bilden ein gleichverteiltes geordnetes Tripel verschiedener Punkte. Bedingt auf die ersten beiden ist der dritte gleichverteilt auf den übrigen `p − 2`; die affine Funktion durch die ersten beiden weicht an `≥ d` vorhandenen Stellen ab. Verlust durch fehlende Gitterpunkte `≤ (log p)^{O(1)} r/(p−1) = o(1)`. Affinität auf allen Gittern verklebt sich über je zwei gemeinsame Punkte zu Affinität auf dem Tripel.
- *`0 < d < p/8`:* `P(x ∈ Δ) = d/p`; `x + h` und `x + 2h` sind Bilder von 1 und 2 in Stufe 0 des Startgitters, bedingt jeweils gleichverteilt außerhalb `x`; mit Wahrscheinlichkeit `≥ 1 − 2(d+r)/(p−1) − o(1) ≥ 3/4 − o(1)` liegen beide auf `ℓ` und alle Gitterpunkte sind vorhanden. Drei Punkte, von denen genau einer nicht auf `ℓ` liegt, sind nicht affin.

Beide Fälle geben `≥ c₁d/p`. R §3 mit `k = 3` braucht nur die Stufenpaare des nichtaffinen Gitters. Hält. Die Verwerfung kostet nur `o(1)`, weil die Gitter polylogarithmisch klein sind und `r ≤ √p/10`.

**§4 Zählung dichter Schnitte (G).** Nachgerechnet:
- Entfernen: `L` Punkte außerhalb der Blätter; dünne Schnitte kosten `≤ 3(L − c)`, denn jeder fehlt `≥ B/4`.
- Konflikte mit Träger in `J`: über die Flächen eines Paares in `J` höchstens `c` je Paar; Abstand-1-Konflikte in `J` liegen in solchen Flächen.
- (3): Eine Klasse von `u ≥ 2` dichten Schnitten mit gleichem Bild hat `≥ (u−1)B/2` überzählige Projektionen; die Projektion der Zeile ohne `i, j` hat genau `c_Z` überzählige Einträge; der Überschuss einer Teilmenge ist höchstens der Überschuss der Gesamtmenge. Also `D_j ≤ 2c_Z/B`. Wiederholte `X` kosten `≤ 2c_Z` und beseitigen die Abstand-1-Konflikte auf `i`.
- *Wenige Werte:* `p/2 ≤ #dünn + #wiederholt ≤ 6L_Z/B` (mit `c_Z ≤ L_Z`), Kosten `sB ≤ 8t²B = O(t²L_Z/p)`.
- *Lange Gerade:* Ein Außenpunkt sieht die `u ≥ t` Geradenpunkte in verschiedenen Richtungen, davon `≥ t/2` frei; je Richtung und Außenpunkt eine Einheit `D_j`; `#Außen ≤ 4pc_Z/(tB)`. Die Geradenrichtung tritt nicht auf. Ist sie frei, kostet das Löschen bis auf einen Punkt `≤ 2c_Z`.
- *Kurze Geraden:* fehlende Richtungen `≤ (r+1)st/2 ≤ s²/32` Paare, also `≥ s²/4` Paare in freien Richtungen, je Richtung `≤ tD_j/2`. Das ergibt `sB ≤ pc_Z/(2t)`.

Die Paarzählungen prüft P7 (über 500 000 Einzelfälle bei `p = 11`). Die Vereinigung der Löschmengen über die Achsen `i ∈ J` ist zulässig. (G) hält, auch über Erweiterungskörpern, wie behauptet: Der Beweis benutzt nur Geraden und Richtungen.

**§5, Satz S und Folgerungen.** `t = √p/4` gibt `O((1+r)L + r√p c)`. `t = √(p/r)/4` braucht `2(r+1) ≤ t`, das ist `p ≥ 64r(r+1)²`, für `r ≤ p^{1/3}/10` erfüllt. Damit gilt (S+) mit `r^{3/2}√p`. (S), (S+) und (N) halten. Folgerung 1, Satz S für beliebige drei Blätter: Jede der höchstens drei Differenzen ist zu höchstens einer Spalte parallel, also `r ≤ 3` und Vorfaktor 4. Das Teilverhältnis spielt keine Rolle. Hält. Folgerung 2 hält (`(r+1)√p ≤ p^{1−γ}`). Folgerung 3: die Dreierlisten-Schranke `p^{1/3−o(1)}c` und die Ein-Syndrom-Schranke `Ω_θ(pc)` aus (G) allein halten, auch für feste Achsen.

**Voraussetzungen.** `p` prim: wesentlich nur in §3.2 über R §3 (Phasentrennung). §2 und §4 sind körperunabhängig (Teil 2, Punkt 2). `n = p − r` freie Achsen, Trefferbedingung und Konfliktbegriff wie oben. Die Bedingung „gemeinsames `H` für alle Schnitte“ ist echt; der Bericht nennt sie als Hürde.

### 4. ALLGEMEIN §5 (Strategie über zufällige Schnitte) – Plausibilität

Die Strategie ist schlüssig und inzwischen ausgeführt. REPARATUR §7 (Korollar B) und STRUKTUR (N) liefern genau das in §5.2 geforderte Schnittkriterium, STRUKTUR sogar für feste Achsen. §5.4 (drei Phasen, `ε = 1/(100N²)`) ist durch REPARATUR §3 (allgemeines `k`) überholt. Der in §5.5 benannte Verlust `4p` aus Efron–Stein ist durch REPARATUR §5 behoben (Faktor `√p` bzw. `p^{1/2+o(1)}`).

Was die Strategie nicht liefert: einen Grund, warum eine Schicht mit `M ≥ θpc` die Bedingung (N) verletzen müsste. Alle drei Berichte sind bedingte Sätze. Die Frage, ob (N) bei großem Matching unmöglich ist, ist der ganze Inhalt von (St\*) im Primfall. Ein Ausschluss eines naheliegenden Gegenbeispieltyps liegt nicht vor.

## Teil 2: Was sich ergibt (vermutet, ohne Beweis)

1. **Der Faktor `√p` in Satz 1 ist ein Verlust der Methode.** Satz 1 löscht in jedem Schnitt den ganzen kleineren Blattteil, und die Varianzschranke ist am Schwellenbeispiel (P9) bis auf `√log p` scharf. Dort ist aber `τ ≤ 2c`, weil nur der Rand `τ < S ≤ τ+4` Konflikte trägt. Vermutung: In der Zwei-Blatt-Klasse über Primkörpern gilt `τ = O(c)` im ganzen Fenster, als Fortsetzung von Satz G (`τ ≤ c` für `c < p²`). Ein Weg wäre eine Randlöschung statt einer Blattlöschung, die die in Satz 1 ungenutzten Außen-Außen-Paare `y_ik` mitzählt.

2. **Die Primbedingung sitzt nur in der Phasentrennung.** Die Hoeffding-Eigenschaft der Reserve, die Gram- und Operatornormschranken in R §5 und (G) gelten über jedem endlichen Körper. Nur das Gitterlemma (ALLGEMEIN §1, R §3) hebt modulo `p`. Vermutung: Über `F_{p^h}` gelten Satz A und Satz S für alle Spaltenmengen, für die jeder nichttriviale Kerncharakter auf einer polylogarithmischen Paarliste `k` getrennte Phasen hat. Das scheitert gerade an Spaltenmengen mit Teilkörperstruktur (Baer, Frobenius-Graphen; GROSS §4, wo `M/c ≍ √q` auftritt). Für Lemma Z bei Primpotenzen wäre dann der Teilkörperfall abzutrennen.

3. **Die Vierer-Hürde betrifft nur Charaktere mit vier vergleichbaren Syndromen.** Behandelt man im Dreiecksargument (STRUKTUR §3.1) alle Summanden ab dem vierten als Fehler `E`, so bleibt die Rechnung mit `η` ersetzt durch `η + E/A` gültig. Die Trennung scheitert also nur, wenn `E ≥ c′Δ²A` ist. Vermutung: Diese Charaktere lassen sich mit einer zweiten Zufallsliste in Richtung der dritten Differenz und dem Budget (2) ebenso abrechnen. Dann gälte Satz S für beliebig viele zulässige Syndrome je Schnitt, und (N) würde zu einer Bedingung über Ausnahmen gegenüber jeder zulässigen Liste.

## 5. Prüfskripte

`bash scripts/fernziel/gegenlese_lemma_z_blaetter_opus/run_all.sh` (prüft `SHA256SUMS`, rechnet `checks.py`, vergleicht mit `referenz.txt`). Python 3.13.18, nur Standardbibliothek, feste Seeds, einfädig, 32 s auf 4 vCPU Intel Xeon 2,10 GHz. Durchsatz `moves/sec` entfällt (keine Suche).

| Prüfung | Gegenstand | Ergebnis |
|---|---|---|
| P1 | Newton-Koeffizienten durch `kgV(1..d)` teilbar, alle Folgen `\|B\| ≤ V`, `d ≤ 6` | 0 Fehler in 3 403 431 Folgen |
| P2 | Ein-Faktor-Lemma ALLGEMEIN §2, `p = 5, 7, 11`, alle zulässigen Gesetze bis Größe 4 | min 1,28 (≥ 1), max 2,48 (≤ 64) |
| P3 | Folgerung `Var f ≤ 128√n E(g−f)`, `F_5³` | max 0,61 (≤ 128) |
| P4 | REPARATUR (1), (2) exakt | Zerlegung bis `3·10⁻¹⁷`; (2) ausgeschöpft zu ≤ 0,14 |
| P5 | Dreiecksargument `c₀ = 1/200`, adversariale Suche | Minimum 0,265 |
| P6 | inverse Vandermonde, `k ≤ 6` | max 0,47 der Schranke |
| P7 | Paarzählungen STRUKTUR §4, `p = 11` | alle Einzelfälle ok |
| P8 | effektive Schwelle Satz 1 (Konstanten des Berichts, θ = 5/48) | Gitterlemma ab `m = 5`; (St\*) erst `p > 2^{117}` |
| P9 | Schwellenbeispiel Zwei-Blatt, `c ≈ Q/p`, `p` bis 100003 | `τ/c ≤ 2,05` (bei `p ≥ 1009`); Methode `≈ 0,07√p·c` |

Grenzen der Prüfungen: Die Gitterlemmata (ALLGEMEIN §1, R §3) sind asymptotisch und nur von Hand geprüft. P2–P6 prüfen Einzelungleichungen, nicht die Zusammensetzung. P9 ist ein Beispiel, keine Schranke.

## HANDOVER

```
branch: claude/beautiful-hamilton-4clj74
commit: siehe PR (ein Commit auf main @ e16916b)
target: Gegenlese Lemma Z ALLGEMEIN Satz 1, REPARATUR Satz A, STRUKTUR Satz S (Astra)
live_record: unveraendert (kein Suchlauf auf CA-Zellen)
RUN_LOG (letzte 3, unveraendert): LEMMA-Z-KORANG4 | LEMMA-Z-ALLGEMEIN | LEMMA-Z-REPARATUR
gate_status: verifiers SHA256 3/3 ok, git diff main -- verifiers/ leer
files: 1 Dokument + 4 Dateien unter scripts/fernziel/gegenlese_lemma_z_blaetter_opus/ neu
  / 0 geaendert / geschuetzte Pfade: leer
deviations: RUN_LOG, THEOREMS, STATUS, ANSAETZE nicht angefasst (Auftrag); ALLGEMEIN
  §5 nur Plausibilitaet, Induktion der Hilfsrechnung §5.1 nicht im Detail;
  Budget Rechnung 32 s, keine Repro-Laeufe noetig
unverified: Gitterlemmata (ALLGEMEIN §1, R §3) nur Handpruefung; Teil 2 Punkte 1-3
  Vermutungen; P9 Beispiel, keine untere Schranke fuer M
result: alle geprueften Saetze halten; Korrektur: Folge (St*) gilt fuer jedes c,
  aber nur in der Zwei-Blatt-Klasse, nur fuer p prim, mit Konstanten erst p > 2^117
repro: bash scripts/fernziel/gegenlese_lemma_z_blaetter_opus/run_all.sh
  (referenz.txt sha256 05897cf9b80776660649964db954192aafc49a6863f3a27b1db53cffc0e37efd)
decision_question:
  A) Nr. fuer Satz 1 / Satz A / Satz S als B aufnehmen mit Geltungsbereich
     "p prim, Klasse wie angegeben, asymptotisch"; Vorhersage: kein Einfluss auf
     Lemma Z ohne Strukturbeweis fuer (N)
  B) Teil 2 Punkt 1 (tau = O(c) in der Zwei-Blatt-Klasse) als naechster Auftrag
  C) Teil 2 Punkt 2 (Primpotenzen ohne Teilkoerperstruktur) als naechster Auftrag
```
