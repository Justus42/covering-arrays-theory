Außerhalb der Stufen, ungeprüft, kein Status.

# Lemma Z: Naben-Dichotomie und eine schwächere Stabilitätsbedingung für typische Schichten

20. Dezember 2026. Claude Code (Fable). Offener Forschungsauftrag zu Lemma Z auf der kritischen Diagonale. Keine Gegenlese, kein Lean. Lesestand `main @ 56ebea5` (Nachtrag 103). Nachrechnung: [`scripts/fernziel/naben_dichotomie/`](../../../scripts/fernziel/naben_dichotomie/).

## 0. Ergebnis

**Lemma Z ist nicht bewiesen, und es gibt kein Gegenarray.** Es gibt ein Teilergebnis der Art (c), das zugleich die Frage (a) einordnet.

| Aussage | Belegart | Geltungsbereich |
|---|---|---|
| Satz 2: Für ein geeignetes Ankerpaar tragen alte Flächen mit mehr als `(q−4)/C` Punkten mindestens `(1−4/q)B/2` Inzidenzen (Zeile, Fläche) | bewiesen | jedes geradeneinfache Array, `q ≥ 5`, `C = d/Q` beliebig |
| Satz 3 (Naben-Dichotomie): Liegt höchstens die Hälfte dieser Inzidenzen an Zeilen mit mehr als `t` schweren Flächen und ist `t ≤ (q−4)/(4C)`, so gibt es `≥ (1−4/q)B/(16t)` zeilendisjunkte Konfliktpaare | bewiesen | wie Satz 2 |
| Korollar 4: Dann haben mindestens `q²/(80t)` Schichten `c_λ ≤ 80Ct·Q/q²` und `M_λ ≥ q²c_λ/(3200Ct²)` | bewiesen | wie Satz 2, `q ≥ 20`, `t ≤ (q−4)/(4C)` |
| Korollar 5 (Reduktion R′): Lemma Z folgt für nabenarme geradeneinfache Arrays schon aus `M < κq²c` bei `c ≤ KQ/q²`. Mit Nr. 299 (4) genügt dafür `B ≤ κ′qc` statt `B = o(c)` | bewiesen (Implikation); beide Voraussetzungen offen | geradeneinfach, festes `t` |
| Gute Schichten sind in nabenarmen Fensterarrays die Regel, nicht die Ausnahme | bewiesen (Folgerung aus Korollar 4) | wie Korollar 4 |
| Kegel im Korang 5 liefern kein Fensterarray: `d ≥ (1−o(1))√(2q)·Q` | Skizze (Zählung wie Satz K4) | periodisch, Korang 5, `W` Kegel |
| Nabenarmut in jedem Fensterarray | Vermutung, offen | — |
| Schichtstabilität `M < κq²c` bei `c ≤ KQ/q²` | Vermutung, offen | — |

Kurz gesagt: Die Reduktion Nr. 285 behält nur etwa `q/2` der `q²` Schichten und verlangt dort einen Gewinn um den Faktor `q` gegenüber der trivialen Schranke. Ohne Naben trägt ein fester Anteil **aller** Schichten Konflikte, und es genügt ein Gewinn um einen **konstanten** Faktor. Der Faktor `q` vor `B` aus Nr. 299 (4), an dem Nr. 301 ansetzt, ist in diesem Bereich kein Hindernis mehr. Dafür kommt die Nabenfrage hinzu.

## 1. Notation und Ausgangslage

`n = q+2`, `B = q^q`, `Q = q^{q−2}`, `J = C(q+2,2)`. `S ⊆ [q]^n` trifft jede Koordinaten-2-Fläche, `|S| = B + d`, `C = d/Q`. `m_F = |S ∩ F|`. `S` heißt geradeneinfach, wenn jede Koordinatengerade höchstens einen Punkt von `S` enthält; dann ist jede Fläche eine Teilpermutation und `m_F ≤ q`. Für ein Ankerpaar `{u,v}` heißen die übrigen `q` Spalten alt, eine Fläche heißt alt, wenn ihre beiden freien Richtungen alt sind. Die Schicht `S_λ` zum Label `λ = (u,v)` hat `Q + c_λ` Zeilen, `Σ_λ c_λ = d`. `M_λ` ist die Matchingzahl des Konfliktgraphen der Schicht (Zeilenpaare im alten Abstand `≤ 2`), wie in Nr. 285.

Nachgelesen und nachvollzogen: Nr. 283, 285, 299, 301 in den Quellnotizen. Zwei Beobachtungen dazu, beide elementar.

- **Nr. 283 ist die Kugelpackungsschranke.** Ein konfliktfreier Teilkern ist ein Code mit Mindestabstand 3 in `S`. Die Ungleichung `(q²−1)h + 2q²d ≥ (q−1)B` ist die Fassung für alte Richtungen. Bush für `t = q`, `k = q+2` ist genau die verletzte Kugelpackungsschranke `B(q²+q−1) > q^{q+2}`.
- **Das Fenster von Nr. 285 ist verlustbehaftet.** Der mittlere Schichtüberschuss ist `d/q² = CQ/q²`. Nr. 285 lässt `c_λ` bis `4CQ/q` zu und behält `(1/2−o(1))q` Schichten. Das ist nötig, solange man nur `Σ_λ M_λ ≥ (1/2−o(1))qQ` kennt: Diese Matchingmasse passt in `q` Schichten mit je `Q/2` Paaren.

## 2. Paarbilanz und schwere Flächen

Für `x ∈ [q]^n` sei `cov(x)` die Zahl der Punkte von `S` im Hamming-Abstand `≤ 1`. `n₁`, `n₂` zählen ungeordnete Paare von `S` im Abstand 1 bzw. 2.

**Satz 1 (Paarbilanz; bekannt, vgl. K3′ und Identität (II) vom 09.12.).** Für jede Menge `S` gilt `Σ_x (cov(x) − 1) = (q−1)B + (q²+q−1)d` und `Σ_x C(cov(x),2) = q·n₁ + 2n₂`. Also `q·n₁ + 2n₂ ≥ (q−1)B + (q²+q−1)d`. Für geradeneinfache `S`: `n₂ ≥ (q−1)B/2`.

*Beweis.* Die Kugel vom Radius 1 hat `q²+q−1` Punkte. Zwei Kugeln schneiden sich in `q` Punkten (Abstand 1), in 2 Punkten (Abstand 2), sonst gar nicht. `C(k,2) ≥ k−1` für jede ganze Zahl `k ≥ 0`. ∎

Für jede Gerade `L` gilt außerdem exakt `Σ_{x∈L} (cov(x) − 1) = 1 − m_L + Σ_{F⊃L} (m_F − 1)` (Summe über die `q+1` Flächen durch `L`). Der Prüfer rechnet beide Identitäten nach.

**Satz 2 (Schweranteil in alten Richtungen).** `S` geradeneinfach, `q ≥ 5`. Dann gibt es ein Ankerpaar `{u,v}`, für das die alten Flächen mit `m_F > m₀ := (q−4)/C` zusammen mindestens `(1−4/q)B/2` Inzidenzen (Zeile, Fläche) tragen:

`I_h := Σ_{F alt, m_F > m₀} m_F ≥ (1 − 4/q)·B/2`.

*Beweis.* Jedes Paar im Abstand 2 liegt in genau einer Fläche, und `C(q,2)` der `J` Spaltenpaare meiden seine beiden Unterschiedsstellen. Mittelung über die Ankerpaare gibt ein Paar mit `n₂^alt ≥ (C(q,2)/J)·n₂ ≥ (1−4/q)(q−1)B/2`. Der Überschuss der alten Richtungen ist exakt `Σ_{F alt}(m_F − 1) = C(q,2)·d`. Für die leichten Flächen (`2 ≤ m_F ≤ m₀`) folgt

`Σ_leicht C(m_F,2) ≤ (m₀/2)·C(q,2)·d = (1−4/q)(q−1)B/4`.

Die schweren Flächen tragen also mindestens `(1−4/q)(q−1)B/4` Paare. Wegen `m_F ≤ q` ist `C(m_F,2) ≤ m_F(q−1)/2`. ∎

Im Fenster ist `m₀` linear in `q`. Das ist die bekannte Aussage „der Überschuss sitzt paargewichtet auf Flächen linearer Größe“ (Nr. 216, 229, 238), hier mit expliziter Schwelle und ohne Fensterannahme. Neu ist erst der nächste Schritt.

## 3. Naben-Dichotomie

Fixiere das Ankerpaar aus Satz 2. `𝓕_h` sei die Menge der schweren alten Flächen. Für eine Zeile `p` sei `t(p)` die Zahl der Flächen aus `𝓕_h` durch `p`. Für `t ≥ 1` heißt `p` eine **`t`-Nabe**, wenn `t(p) > t`. `S` heißt **`t`-nabenarm** (für dieses Ankerpaar), wenn höchstens die Hälfte der Inzidenzen `I_h` an `t`-Naben liegt.

**Satz 3.** `S` geradeneinfach, `q ≥ 5`, `t ≤ (q−4)/(4C)`. Ist `S` `t`-nabenarm, so gibt es mindestens

`ν ≥ I_h/(8t) ≥ (1 − 4/q)·B/(16t)`

paarweise zeilendisjunkte Paare von Zeilen mit gleichem Ankerpaar und altem Abstand genau 2. Insbesondere `Σ_λ M_λ ≥ (1−4/q)B/(16t)`.

*Beweis.* `W′` sei die Menge der Zeilen in `𝓕_h`, die keine `t`-Naben sind. Dann `|W′| ≥ (I_h − I_h/2)/t = I_h/(2t)`. Der Graph `G` auf `W′` verbinde zwei Zeilen, wenn sie in einer gemeinsamen Fläche aus `𝓕_h` liegen. Jede Kante ist ein Konfliktpaar derselben Schicht mit altem Abstand 2. Eine unabhängige Menge enthält aus jeder Fläche höchstens eine Zeile, und jede Zeile von `W′` liegt in mindestens einer Fläche. Also `α(G) ≤ |𝓕_h| < I_h/m₀`. Die Endpunkte eines maximalen Matchings bilden eine Knotenüberdeckung, daher

`ν ≥ (|W′| − α(G))/2 ≥ (I_h/2)·(1/(2t) − 1/m₀) ≥ I_h/(8t)`,

weil `m₀ ≥ 4t`. ∎

**Die andere Seite.** Ist `S` nicht `t`-nabenarm, so tragen die `t`-Naben mehr als `(1−4/q)B/4` Inzidenzen. Eine Nabe hat mehr als `t(m₀−1)` Nachbarn im Abstand 2. Wegen `2n₂^alt ≤ q·C(q,2)·d` gibt es höchstens `(1+o(1))·C²B/(2t)` Naben. Für `t ≥ εq` sind das `O(B/q)` Zeilen, die mindestens ein Viertel aller schweren Inzidenzen tragen.

**Vergleich mit Nr. 283.** Nr. 283 gibt unbedingt `Σ_λ M_λ ≥ (1/2−o(1))B/q`. Satz 3 ist stärker, sobald `t < q/8` ist, und liefert für festes `t` einen festen Anteil aller Zeilen.

## 4. Typische Schichten und die Reduktion R′

**Korollar 4.** Voraussetzungen wie in Satz 3, dazu `q ≥ 20`. Setze `μ = (1−4/q)/(16t) ≥ 1/(20t)`. Dann erfüllen mindestens `μq²/4 ≥ q²/(80t)` Schichten

`μQ/q² ≤ c_λ ≤ (4C/μ)·Q/q² ≤ 80Ct·Q/q²` und `M_λ ≥ μQ/2 ≥ (μ²/(8C))·q²c_λ ≥ q²c_λ/(3200Ct²)`.

*Beweis.* `Σ_λ M_λ ≥ μq²Q` und `M_λ ≤ (Q + c_λ)/2`. `𝓖` sei die Menge der Schichten mit `M_λ ≥ μQ/2`. Die übrigen tragen weniger als `μq²Q/2`, also `Σ_𝓖 M_λ > μq²Q/2` und damit `|𝓖|·Q + d > μq²Q`, das heißt `|𝓖| > μq² − C`. Weniger als `(μq² − C)/2` Schichten haben `c_λ > 2d/(μq² − C)`. Wegen `t ≤ (q−4)/(4C)` ist `μq² ≥ 2C`, also bleiben mindestens `μq²/4` Schichten in `𝓖` mit `c_λ ≤ 4CQ/(μq²)`. Die untere Schranke für `c_λ` folgt aus `M_λ ≤ C(q,2)·c_λ` (Nr. 285). ∎

Die triviale Obergrenze ist `M_λ ≤ C(q,2)·c_λ < q²c_λ/2`. Die Schichten aus Korollar 4 liegen also nur um den **konstanten** Faktor `1600Ct²` darunter. Ihr Überschuss liegt in der Größenordnung des Mittelwerts `CQ/q²`, und für `t ≤ q/20` liegen sie im K2-Fenster `[Q/(8q³), 4CQ/q]`.

**Korollar 5 (Reduktion R′).** Seien `C₀ > 0` und `t ≥ 1` fest. Angenommen, für `K = 80C₀t`, `κ = 1/(3200C₀t²)` und alle großen `q` gilt

> **(St)** Jede Schicht (Stärke `q−2` auf `q` Spalten, `Q + c` Zeilen) mit `c ≤ KQ/q²` hat `M < κq²c`.

Dann gibt es für große `q` kein geradeneinfaches, `t`-nabenarmes Array mit `d ≤ C₀Q`. Gilt (St) für jedes Paar `(K, κ)` und sind Fensterarrays stets `t(C₀)`-nabenarm, so folgt Lemma Z für geradeneinfache Arrays.

*Beweis.* Korollar 4 mit `C ≤ C₀`. ∎

**Anschluss an Nr. 299.** Nr. 299 (4) lautet `M ≤ τ ≤ c + h_ab + ((q−1)/2)·B + Σp_ij`. Mit `h_ab ≤ c` folgt (St), sobald es eine Wahl von `E, a, b` gibt mit

`B ≤ κ′qc` und `Σp_ij ≤ κ′q²c/2`, `κ′ < κ − 2/q²`.

Trivial sind `B ≤ 2(q−2)c` und `Σp_ij ≤ C(q−2,2)c`. Verlangt wird also nur noch ein konstanter Bruchteil der trivialen Schranken, nicht mehr `B = o(c)`. Die Beispiele aus Nr. 301 haben `B ~ c`, also `B/(qc) → 0`, und erfüllen die neue Bedingung. Der Verlust durch den Faktor `(q−1)/2` ist in R′ unschädlich.

**Vergleich mit Nr. 285.**

| | Nr. 285 | R′ |
|---|---|---|
| Zahl der Schichten | `≥ (1/2−o(1))q` | `≥ q²/(80t)` |
| Überschuss | `Q/(8q³) ≤ c ≤ 4CQ/q` | `c ≈ Q/q²` bis auf Faktoren `Ct` |
| verlangte Stabilität | `M = o(qc)` | `M < κq²c`, `κ` fest |
| Zusatzannahme | keine | geradeneinfach, `t`-nabenarm |

Für `t ≳ √q` ist die Aussage von Korollar 4 schwächer als Nr. 285. Der Gewinn liegt bei `t = o(√q)`.

## 5. Einordnung der drei Wege

**Zu (a).** Ein Beweis, dass gute Schichten in einem vollständigen Array nicht vorkommen, ist in dieser Form nicht zu erwarten. Nach Korollar 4 enthält jedes nabenarme Fensterarray einen festen Anteil guter Schichten, und zwar mit `M_λ/(qc_λ)` von der Ordnung `q/(Ct²)`. Gute Schichten ausschließen heißt dort Lemma Z beweisen. Sinnvoll ist die Zerlegung in zwei getrennte Aussagen: Nabenarmut (global, benutzt die Kopplung) und (St) (eine Schicht, konstanter Faktor).

**Zu (b).** Eine einzelne Schicht, die (St) verletzt, müsste einen festen Anteil `2κ` ihres gesamten Richtungsbudgets `C(q,2)·c` durch zeilendisjunkte Paare ausschöpfen, bei `c = O(Q/q²)`. Zwei Versuche dazu, beide negativ:

- *Schichten aus Nebenklassen-Schnitten (Skizze).* Jeder Schnitt `x₁ = s` sei eine Nebenklasse `K₀ + w_s` desselben Codes der Kodimension 2 in `F_q^{q−1}`, `W = {w_s} ⊂ F_q²`. Dann ist der Konfliktgraph die Aufblähung des Graphen der Paare von `W` auf Geraden mit zulässiger Steigung, und die Reparaturmenge durchsticht alle Geraden, die `W` verfehlen. Kleine Reparatur erzwingt, dass fast alle Paare von `W` in den zwei unzulässigen Richtungen liegen. `W` ist dann eine Gerade bis auf `O(1)` Punkte, und der Graph besteht aus Sternen. Das passt zu Nr. 292–297.
- *Kegel im Korang 5 (Skizze).* `S = Λ^{-1}(W)`, `W ⊂ F_q⁵` Kegel über `W′ ⊂ PG(4,q)` mit `|W′| = q²+q+1+e`. Dann ist `d = (q−1)e·q^{q−3}`, und jede Ebene durch eine Sekante `⟨λ_i,λ_j⟩` enthält einen Punkt von `W′`. Je Richtung gibt es nur `q²+q+1` projektive Flächen mit Überschuss `≤ e`, also höchstens `C(e+1,2)` Paare. Die Paarbilanz verlangt `(q−1)q³` Überlappung, also `J·e(e+1) ≥ (1−o(1))q³` und `e ≥ (1−o(1))√(2q)`. Schwere Flächen sind hier wie im Korang 4 nicht möglich.

**Zu (c).** Reduktion R′ aus §4.

## 6. Abgleich: was schon im Register steht

Folgende Wege habe ich unabhängig durchgerechnet und danach im Register wiedergefunden. Sie sind hier nur genannt, damit niemand sie ein drittes Mal geht.

- Streifen als fast perfekte Codes in `[q]^{q+1}`, Kriterium „wenige unbedeckte Wörter“: das ist KV-H (Nr. 32, 57; `TQ-KV`, geparkt). Die Teilmengen eines linearen lateinischen Hyperwürfels sind Z-T (voller Rang offen, Nr. 78).
- Jede Hyperebene trägt mindestens den Mittelwert, daraus `‖V̂‖_∞ ≤ δ` und Parseval: das ist Satz H (Nr. 61). Er trägt bis Rang 5; die Verfeinerung über Sekantenvielfachheiten ist Satz FT (Nr. 71).
- Spektrale Konzentration auf Charaktere mit genau einer Nullkoordinate: Identität (II) vom 09.12. (`TQ-DELSARTE`, verworfen). Sie ist zur Paarbilanz gleichwertig.
- Zweites Moment des Überschusses in Viererschnitten: Aus Satz 1 folgt durch Mittelung `E[e₄(e₄+1)] ≥ 2q − O(1)` bei `E[e₄] = C` (geradeneinfach). Das ist mit Nr. 232 und Lemma S (Nr. 236) verwandt und kein neuer Hebel; im Einzelnen nicht abgeglichen.

## 7. Nachrechnung

```sh
dir=scripts/fernziel/naben_dichotomie
sha256sum -c "$dir/SHA256SUMS"
python3 "$dir/check.py" | diff -u "$dir/out.txt" -
```

Der Prüfer (nur Standardbibliothek, unter 1 s) rechnet an vier vorhandenen Arrays die Deckung, die Paarbilanz (Satz 1), die Geradenidentität an allen Geraden zweier Richtungen, die Einschichtigkeit der Cliquen und je Ankerpaar die Größen aus Satz 3. Alle Prüfungen sind bestanden. Die Arrays liegen weit außerhalb des Fensters (`m₀ < 2`, alle Mehrpunktflächen zählen als schwer); die Tabelle ist eine Kontrolle der Identitäten und kein Test der Asymptotik.

| Array | `C = d/Q` | `n₁` | `2n₂/N` | `t_h` | gieriges Matching / `N` (Mittel über Ankerpaare) | `c_λ` min–max |
|---|---|---|---|---|---|---|
| `CA(33; 3,5,3)` | 2 | 0 | 3,64 | 2 | 0,31 | 0–1 |
| `CA(328; 4,6,4)` | 4,5 | 108 | 10,74 | 4 | 0,27 | 0–9 |
| `CA(340; 4,6,4)` | 5,25 | 4 | 8,82 | 5–6 | 0,35 | 0–12 |
| `CA(4250; 5,7,5)` | 9 | 0 | 13,94 | 7–10 | 0,39 | 0–250 |

`t_h` ist die größte Zahl schwerer alter Flächen durch eine Zeile. Das Matching ist gierig bestimmt und damit nur eine untere Schranke. In allen vier Arrays liegt ein großer Teil der Zeilen in zeilendisjunkten Konfliktpaaren. Das `CA(328)` ist nicht geradeneinfach; dort gelten Satz 2 und 3 nicht, die Identitäten aus Satz 1 schon.

## 8. Offene Punkte

1. **Nabenfrage.** Ist jedes geradeneinfache Fensterarray `t(C)`-nabenarm? Die Gegenwelt hat `O(B/q)` Naben mit je `Ω(q)` schweren Flächen und `Ω(q²)` Nachbarn im Abstand 2. Die reinen Paarzählungen lassen sie zu (alle Flächen fast voll). Nr. 216 schließt den Fall aus, dass der ganze Überschuss auf fast vollen Flächen sitzt, Nr. 253 schließt eine Sternwelt als Tripelstruktur aus. Ob daraus Nabenarmut im Sinn von §3 folgt, habe ich nicht abgeglichen.
2. **(St) im typischen Bereich.** Gesucht ist eine Wahl von `E, a, b` mit `B ≤ κ′qc`. Das ist eine Aussage über den mittleren Anteil der Lücken in den Sternprojektionen, nicht mehr über ihre absolute Zahl.
3. **Ohne Geradeneinfachheit.** Satz 2 benutzt `m_F ≤ q`. Für Geradenbesetzung `≤ M` sollte derselbe Beweis mit `m_F ≤ Mq` und zusätzlichen Kanten im Abstand 1 durchgehen; nicht ausgeführt.
4. **Gegenlese.** Die Beweise in §§2–4 sind kurz und elementar, aber nur von mir gelesen. Die Konstanten sind nicht optimiert.
