# Dünn und geteilt – Restfrage Nr. 234

**Ergebnis.** Die Restfrage ist **nicht entschieden**. Es gibt aber drei belastbare Teilergebnisse und eine schärfere Fassung der Frage.

1. **Nr. 232 trennt nicht (C für die Relaxation, Messung).** Das Modell Nr. 233 lässt sich dünn machen, ohne etwas an seiner Abrechnung zu ändern. Hängt die Platzfarbe zusätzlich linear von den übrigen `D`-Werten ab, so liegen in jedem Viererblock höchstens `max(h, q) = q` Plätze statt `h²`. Lasttabelle, Würfel und Rechteckpaare je `K`-Gerade bleiben gleich (§5). Das Argument aus §5 der Astra-Lieferung greift dann nicht mehr. Auf der Ebene der Relaxation ist die Antwort auf Nr. 234 also „ja, beides zugleich“.
2. **Neue Schranke im Bereich `T = o(q)` (C).** Für jede Familie `H` fast voller Flächen mit `h = o(q)` Lücken und `T = o(q)` gilt `Σv ≤ (1/3 + o(1))qR`, also `liminf d/q^{q−2} ≥ 6` (Satz D1, §3). Der Beweis ist kurz: In fast jedem Dreierwürfel durch eine wertvolle Fläche liegen wertvolle Flächen nur in einer Orientierung, die beiden anderen Orientierungen tragen aber denselben Überschuss.
3. **Folge für das Fenster `C < 6` (C).** Für geradeneinfache Arrays mit `d ≤ Cq^{q−2}`, `C < 6`, liegt ein fester Anteil des Überschusses auf Teilpermutationen mit `γq ≤ m ≤ (1−γ)q`, mit `γ = γ(C) > 0`. Dort sind also **linear viele** Lücken erzwungen, nicht nur `c√q` (Korollar D2). Für `C ≥ 6` sagt das nichts.
4. **Neue Fassung der Frage (C, exakt).** In jedem Teilwürfel jeder Dimension `r` trägt jede Orientierung denselben Überschuss (Schnittidentität, §2). Daraus folgt für jede Flächenfamilie `𝓑` die Schranke `R_𝓑/R ≤ μ_r(𝓑)/C(r,2)`. Dabei misst `μ_r`, in wie vielen Orientierungen `𝓑`-Flächen im selben `r`-Würfel zusammen vorkommen. „Starke Teilung der Außengeraden“ ist in dieser Sprache genau `μ_r ≍ r²`. Lemma Z folgt, sobald man für jedes feste `ε` ein `r = r(q)` mit `μ_r(𝓑_ε) = o(r²)` hat.

**Einordnung.** Kein Beweis von Lemma Z, kein Gegenbeispiel. Das dünne Modell ist kein Signal gegen den Weg, weil die Relaxation jede Ausgangsfläche nur in `p` ihrer `q` Außenrichtungen je Karte bedient (§6, Einkartenproblem). Es zeigt aber, dass „dünn im Sinn von Nr. 232“ die falsche Trennlinie ist. Die richtige Größe ist die Orientierungsvielfachheit `μ_r`.

16.12.2026 · R3/R4 · Lauf-ID `TQ-DUENN-GETEILT` · Claude (Fable, Claude Code) · Zielzelle `CA(q^q + d; q, q+2, q)` · Basis `14d41ee`. Art der Arbeit: Handbeweise und eine Rechenkontrolle. Keine CA-Suche, kein Suchbudget. THEOREMS.md nicht geändert.

## 1. Abgleich und Richtungswechsel

Gelesen: [Nachtrag 53–56, 62–65](../R3_TQ_ABNAHME_2_CLAUDE.md), [Große Lücken](../R3_TQ_GROSSE_LUECKEN_ASTRA.md), [Gegenlese](../R3_TQ_GEGENLESE_ASTRA_LINIE_OPUS.md), [Lineare Teilperm.](../R3_TQ_LINEARE_TEILPERM_ASTRA.md), [Über (a)](../R3_TQ_UEBER_KLASSE_A_ASTRA.md), [MF2](../R3_TQ_MITTELFLAECHEN_2_ASTRA.md), Register Nr. 208–217, 219–226, 229, 232, 233, Lemma R, K3′.

Notation wie dort. `S ⊆ [q]^{q+2}` trifft jede Koordinaten-2-Fläche, `B = q^q`, `|S| = B + d`, `J = C(q+2,2)`, `R = Jd = Σ_F (m_F − 1)`. `v(F)`, `a`, `b`, `t(x)` wie in K3′. `M` ist die größte Geradenbesetzung.

**Was schon im Register steht.**
- Der Überschuss `k_C` eines Dreischnitts und `Σ k_C = C(q+2,3)·d` (das ist `qJd/3`) werden in der Kopplungsbilanz benutzt (Nr. 219, 222, 225). Die Schnittidentität in §2 ist dieselbe Zählung für alle Dimensionen `r`. Ich beanspruche sie nicht als neu, nur ihre Verwendung als Orientierungsschranke.
- Nr. 226 sagt: addierte lokale lineare Ungleichungen an Dreischnitten geben nur Konstanten. Satz D1 widerspricht dem nicht. Er ist eine Konstante (6) und gilt nur unter `T = o(q)`.
- Freie Richtungen, `k = O_ε(1)` dichte Richtungen und `E_F < A` stammen aus Nr. 215 §2 (B). Satz D1 benutzt nur diesen Teil.

**Richtungswechsel.** Der Auftrag fragt nach Außengeraden (Teilung) gegen Viererblöcke (Dichte). Ich habe beide Seiten in eine Zählung über Teilwürfel übersetzt.
- Grund 1: Nr. 232 zählt parallele Flächen in einem Viererblock. Teilung erzwingt aber Flächen **anderer** Orientierung im selben Viererwürfel (§4). Die beiden Größen messen Verschiedenes, deshalb kann Nr. 232 die Teilung nicht ausschließen.
- Grund 2: Die Schnittidentität gilt exakt, ohne Rechteck-Konzentration, ohne `M`, ohne Fenster. Sie ersetzt die Buchführung über Zusatzpunkte durch eine über Orientierungen.

## 2. Schnittidentität und Orientierungsschranke (C, exakt)

Ein `r`-Würfel `W` entsteht durch Festhalten von `q + 2 − r` Koordinaten, `2 ≤ r ≤ q+2`. Setze `e_r(W) = |W ∩ S| − q^{r−2}`.

**Lemma S (Schnittidentität).** Für jeden `r`-Würfel `W` und jedes Paar `o` freier Richtungen von `W` gilt

`Σ_{F ⊆ W, F ∥ o} (m_F − 1) = e_r(W).`

*Beweis.* `W` zerfällt in `q^{r−2}` Flächen parallel zu `o`. Jede ist getroffen, also `Σ m_F = |W ∩ S|`. ∎

Die rechte Seite hängt nicht von `o` ab. In jedem Teilwürfel tragen also alle `C(r,2)` Orientierungen denselben Überschuss. Für `r = q+2` ist das `Σ_{F ∥ o}(m_F − 1) = d` je Orientierung. Für `r = 3` ist es `k_C`.

**Folgerung S1 (Querlast, ohne Voraussetzung).** Für jede Fläche `F` mit freien Richtungen `i, j` und jede Außenrichtung `k` tragen die `ik`-Flächen und die `jk`-Flächen des Würfels `F + L_k` je mindestens `m_F − 1` Überschuss. Gleichheit gilt genau dann, wenn `F` die einzige Nichtsingleton-`ij`-Fläche des Würfels ist.

Das braucht weder Rechteck-Konzentration noch eine Lückenschranke. Die Lieferungen 215–229 zählen diese Querlast nicht als Kosten. Dort gehen Querflächen nur über `P(F)` und über die Schranke `s` ein.

**Lemma O (Orientierungsschranke).** Sei `𝓑` eine beliebige Familie von Flächen, `R_𝓑 = Σ_{F ∈ 𝓑}(m_F − 1)`. Für einen `r`-Würfel `W` sei `b_o(W)` der Überschuss der `𝓑`-Flächen in `W` parallel zu `o`. Dann gilt für jedes `3 ≤ r ≤ q+2`

`C(q, r−2)·R ≥ C(r,2)·Σ_W max_o b_o(W)`,   `C(q, r−2)·R_𝓑 = Σ_W Σ_o b_o(W)`.

Mit `μ_r(𝓑) = Σ_W Σ_o b_o(W) / Σ_W max_o b_o(W) ∈ [1, C(r,2)]` also

`R_𝓑 / R ≤ μ_r(𝓑) / C(r,2).`                                         (O)

*Beweis.* Jede Fläche liegt in `C(q, r−2)` `r`-Würfeln. Nach Lemma S ist `b_o(W) ≤ e_r(W)` für jedes `o`, und `Σ_W C(r,2)e_r(W) = C(q,r−2)R`. ∎

**Folgerung O1 (hinreichend für Lemma Z).** Sei `𝓑_ε` die Familie der `ε`-wertvollen Flächen aus Lemma R. Dann ist `η_ε ≤ μ_r(𝓑_ε)/C(r,2)` für jedes `r`. Gibt es zu jedem festen `ε` ein `r = r(q)` mit `μ_r(𝓑_ε) = o(r²)` auf Fensterfolgen, so gilt Lemma Z. Umgekehrt muss im Fenster `μ_r(𝓑_ε) ≥ (2/C − ε − o(1))·C(r,2)` für **jedes** `r` gelten. Der zweite Satz folgt aus K3′ wie in Nr. 232, K3.

**Lesart.** `μ_r` zählt, in wie vielen Orientierungen wertvolle Flächen im selben `r`-Würfel liegen, gewichtet mit ihrem Überschuss. Ein Fensterarray braucht für jedes `r` einen festen Anteil aller `C(r,2)` Orientierungen. Für `r = 3` heißt das Dreibeine (`m ≤ (q+1)/2`). Für fast volle Flächen ist `r = 3` versperrt (§3). Sie müssen die Orientierungen in höheren Würfeln mischen, windschief zueinander.

## 3. Satz D1: Faktor 6 im Bereich `T = o(q)` (C)

Voraussetzungen wie in Nr. 215. `H` ist eine Familie von Flächen mit `min(a,b) ≥ q − h`, `h = o(q)`, Geradenbesetzung innerhalb `H` von `o(q)`. Restflächen sind alle übrigen. `T = max(1, Σ_Rest (a+b)(m−1)/(2R))`.

**Satz D1 (C).** Auf jeder Folge mit `T = o(q)` gilt `Σ_F v(F) ≤ (1/3 + o(1))·qR`. Also `d ≥ (6 − o(1))·q^{q−2}`. Eine Fensterannahme wird nicht gebraucht.

*Beweis.* Fixiere `ε > 0`, wähle `T ≪ A ≪ q`.
1. Aus Nr. 215 §2 (B): Restflächen tragen `Σv ≤ TR`. Nicht `ε`-wertvolle Flächen tragen `≤ εqR`. Die `ε`-wertvollen `F ∈ H` mit `E_F ≥ A` sind `o(R/q)` Stück zu je `v ≤ q²`. Für die übrigen wertvollen `F ∈ H`, Familie `V`, gilt: höchstens `k_F + E_F = o(q)` Außenrichtungen sind nicht frei, gleichmäßig in `F`. In einer freien Richtung `k` enthält der Würfel `F + L_k` keine `H`-Fläche der Orientierungen `ik`, `jk`.
2. Wende Lemma O mit `r = 3`, `𝓑 = V` an. Sei `Q` ein Dreierwürfel mit `V`-Flächen in mindestens zwei Orientierungen, `o*` eine Orientierung mit größtem `b_o(Q)`. Jede `V`-Fläche `F ⊆ Q` einer anderen Orientierung schneidet eine `V`-Fläche der Orientierung `o*` in einer Geraden. Die dritte Richtung von `Q` ist also für `F` nicht frei. Daher
   `Σ_Q (Σ_o b_o(Q) − max_o b_o(Q)) ≤ Σ_{F ∈ V} (k_F + E_F)(m_F − 1) = o(q)·R_V`.
3. Mit `Σ_Q Σ_o b_o(Q) = qR_V` folgt `Σ_Q max_o b_o(Q) ≥ (q − o(q))R_V`, und aus Lemma O `R ≥ (3 − o(1))R_V`.
4. `Σ_V v ≤ Σ_V min(a,b)(m−1) ≤ qR_V ≤ (1/3 + o(1))qR`. Zusammen `Σv ≤ (1/3 + ε + o(1))qR`. Mit K3′, `Σv ≥ (q−1)B − (q+1)d`, und `ε → 0` folgt die Behauptung. ∎

**Bemerkungen.**
- Der Satz gilt für alle `h = o(q)`, nicht nur `h = O(√(q/M))`. Er braucht `N₁ + N₂ = o(qR)` und die Streichungen aus Nr. 229 nicht.
- Für `h²M ≤ (1−γ)q` ist Nr. 215 I stärker (`ω`). Neu ist der Bereich darüber.
- Scharf für dieses Argument: Astras freier Block (Nr. 217, `q = s² + 1`) hat je Würfel genau Querlast `2(q − 1 − h)` bei Eigenlast `q − h − 1`.
- **Skizze, nicht geprüft:** Für `h = ⌊c√(q/M)⌋` lassen sich die Querflächen (`m ≤ s`) von den großen Flächen in Nr. 229 (4) (`m > s`) trennen. Dann wird aus `w(1 + f(1/c²)) ≤ 1` die Bedingung `w(3 + f(1/c²)) ≤ 1`, also `C ≥ 6 + 2c²/(c²−1)²`.

**Korollar D2 (lineare Lücken für `C < 6`, C).** Sei `C < 6` und `M ≥ 1` fest. Dann gibt es `γ > 0` und `q₀`, so dass jedes Array mit Geradenbesetzung `≤ M`, `q ≥ q₀` und `d ≤ Cq^{q−2}` mindestens `γJd` Überschuss auf Flächen mit `m ≥ γq` und `min(a,b) ≤ (1−γ)q` trägt. Bei `M = 1` sind das Teilpermutationen mit `γq ≤ m ≤ (1−γ)q`.

*Beweis.* Sonst gäbe es zu `γ_j = 1/j` Arrays `S_j` mit `q_j → ∞`, im Fenster, mit weniger als `γ_j R` Überschuss auf diesen Flächen. Setze `h_j = ⌈γ_j q_j⌉ = o(q_j)` und `H_j = {min(a,b) ≥ q_j − h_j}`. Wegen `(a+b)/2 ≤ min(q, m)` ist `T ≤ 1 + 2γ_j q_j = o(q_j)`. Satz D1 gibt `d ≥ (6 − o(1))q^{q−2}`, Widerspruch. ∎

`γ` ist nicht explizit (wie `α, β` in Nr. 216). Nr. 229 gibt für `C < 6` nur Lücken `> c√q` mit `c < c(C)`.

## 4. Was Teilung in dieser Sprache ist (Skizze)

Dieser Abschnitt ist eine Skizze unter Idealannahmen: `M = 1`, `h = o(q)`, alle Zusatzpunkte über dem Rechteck, je Würfel höchstens eine große Fläche je Orientierung. Er erklärt, warum Nr. 232 nicht greift.

**Teilung heißt `μ_4 > 1`.** Sei `F` groß (`ij`), `k` außen. Die `q − 1` Zusatzpunkte liegen in `h` Reihen des Rechtecks. Eine Reihe heißt schwer, wenn sie mindestens zwei Punkte trägt. Die Querfläche `G_β` der Reihe `β` ist die `ik`-Fläche durch die leere Gerade `{x_j = β}` von `F`.
- Nach S1 tragen die schweren Reihen `≥ q − 1 − h` Überschuss. Eine Reihe hat höchstens `h` Punkte. Also gibt es mindestens `(q−1−h)/(h−1)` schwere Reihen.
- Eine Querfläche `G` bezahlt sich nur, wenn sie in vielen ihrer `q` Würfel `G + L_l` einer großen Fläche dient. Nach D1 Schritt 2 höchstens einer je Würfel. Bei Bedienquote `σ` ist `R_Rest ≥ (2/σ − o(1))R_V`. Beschränktes `C` verlangt `σ ≥ σ₀(C) > 0`.
- Dient `G_β` in Richtung `l`, so liegt im Dreierwürfel `G_β + L_l = {x_j = β}` eine große Fläche durch eine leere Gerade von `G_β`. Sie hat Orientierung `il` (Typ I, über einer verschobenen Reihe) oder `kl` (Typ II, durch eine Position der Reihe).
- Für verschiedene `β` liegen diese Flächen in verschiedenen Schichten. Der Viererwürfel `W = F + L_k + L_l` enthält also mindestens `σ′(q−1−h)/(h−1)` große Flächen der Orientierungen `il`, `kl`.

Das ist `μ_4 > 1`: große Flächen anderer Orientierung im selben Viererwürfel, windschief zu `F` oder komplementär. In einer Orientierung liegen dann `≳ q/(2h)` parallele große Flächen, und `e_4(W) ≳ q²/(2h)`.

**Vergleich mit Nr. 232.** Nr. 232 erlaubt `(1+δ)(q−1)/η` parallele große Flächen je Block. Erzwungen sind hier `≳ q/h`. Für `h → ∞` ist das weit unter der Kappe. „Dünn“ im Sinn von Nr. 232 und „geteilt“ widersprechen sich also nicht. Unmöglich ist nur „`O(1)` je Block bei `h = o(q)` **und** `q/h → ∞`“. Das ist die einzige Kopplung der beiden Größen, die ich gefunden habe.

**Warum `h ≫ √q` entkommt.** Sei `ℓ` eine Reihe von `F`, schwer in den Richtungen `Hv(ℓ)`. Sind `k, j′ ∈ Hv(ℓ)` und werden `ℓ + L_k` in Richtung `j′` und `ℓ + L_{j′}` in Richtung `k` beide bedient, so liegen im Würfel `ℓ + L_k + L_{j′}` zwei große Flächen. Sie kreuzen sich (nach Nr. 215 selten) oder sind dieselbe `kj′`-Fläche durch eine Position von `ℓ` (Typ II, höchstens `h` Partner je Richtung). Der Ausfall an Bedienung ist also mindestens `(|Hv| − 1 − h)/(2q)`. Die Schwerezählung gibt im Mittel `|Hv| ≥ q²/h²`. Für `h = c√q` ist der Ausfall `≈ 1/(2c²)`. Das ist die Schwelle aus Nr. 229 auf anderem Weg. Für `h ≫ √q` geht er gegen null. Die Typbilanz an Rechteckpositionen (`t ≈ q²/h²`) ist dort zu schwach.

## 5. Dünne Variante des Modells (Nr. 233′; C für die Relaxation, Messung)

Astra nennt den Ausweg in §5 selbst: eine Farbe, die von den übrigen `D`-Werten abhängt. Er funktioniert.

**Definition.** Wie Nr. 233 (`q = p³`, `h = p²`, `L`, `U = L × F_p`, Vorrat `Y` aus (2), Steigungen `a_i`). Wähle Gewichte `γ_l ∈ L∖{0}` für `l ∈ D`. Für ein Paar `ij` verschiedener Steigung und übrige `D`-Werte `r ∈ L^{n−2}` sei

`b_ij(r) = b_ij + (Σ_{l ∈ D∖{i,j}} γ_l r_l, 0) ∈ U.`

Ein Platz ist eine `ij`-Fläche mit übrigen `D`-Werten `r` in `L` und `K`-Summe `b_ij(r)`. Diagonale wie bisher, ohne zyklische Verschiebung.

**Was gleich bleibt (C).**
- `Y` ist unverändert, damit die Lasttabelle §3 und die Tabelle §7 der Lieferung.
- Je Paar gibt es `P` Plätze: zu jedem `r` und jeder Wahl von `p − 1` der `K`-Werte genau einen. Jeder Platz hat genau einen `Y`-Punkt. Die Lösbarkeit in `L²` hängt nur davon ab, dass die `K`-Summe in `U` liegt.
- Die Würfel `Platz + L_k`, `k ∈ K`, hängen nicht von der Farbe ab.
- Geradeneinfachheit der Diagonalen: Zwei Plätze desselben Paars, die sich in einer `D`-Koordinate `l` unterscheiden, haben wegen `γ_l ≠ 0` verschiedene Farbe und bei gleichen `K`-Werten nicht beide die richtige Summe. Eine `K`-Änderung ändert die Summe, nicht die Farbe. Verschiedene Paare haben Abstand `≥ 2`, zu `Y` ebenso.
- Die Relaxation §4 benutzt nur `P` Plätze je Paar und Vorrat. Kosten `O(qN) = O(B)`, Wert `~ qB/2`.

**Was sich ändert (C).** In einem Viererblock `(ij; kl)` mit `k, l ∈ D` sind die Plätze die Lösungen von `γ_k x_k + γ_l x_l = const` in `L²`, also `h` oder keine. Bisher `h²` oder keine. Für `k ∈ K`, `l ∈ D` höchstens `h`, für `k, l ∈ K` genau `q` (beides wie bisher). Ein Block enthält also höchstens `q` Plätze eines Vorrats. Astras Schritt „niedrige Blöcke“ (höchstens `2q/η` große Plätze von `h²`) gibt nichts mehr, und K8 der Gegenlese ist erfüllt.

**Messung.** Rechteckpaare je belegter `K`-Gerade mit der neuen Farbe. Die Zahl der Paare, an denen der `Y`-Punkt selbst Platzpunkt ist, ist nicht mehr durch ein Matching beschränkt. Gemessen ist sie von derselben Größe (`≈ n/2`).

| `p` | `q` | `h` | Plätze je `DD`-Block, alt / neu | `D`-Nachbarn gleicher Farbe | Rechteckpaare (kleinster Anteil je Gerade) | Platzpunkt je Gerade | ausgezeichnete Reihen je Gerade |
|---:|---:|---:|---|---:|---|---:|---:|
| 3 | 27 | 9 | 81 / 9 | 0 | 4757 / 5900 (76,6 %) | 11,7 | 45,5 |
| 7 | 343 | 49 | 2401 / 49 | 0 | 161297 / 167793 (96,1 %) | 170,7 | 1994,7 |

Zum Vergleich die Gegenlese am alten Modell: mindestens 79,8 % und 96,2 %. Negativkontrolle `NEG=1` (Farbe ohne Abhängigkeit): `h²` Plätze je Block, Exit 1.

## 6. Antwort auf Nr. 234 und was offen bleibt

**Antwort auf die gestellte Frage.**
- In der Relaxation: ja, starke Teilung und dünne Verteilung lassen sich verbinden (§5).
- In echten Arrays: Ich habe kein Argument gefunden, das beides gemeinsam ausschließt, und keine Konstruktion. Teilung erzwingt Häufung nur von der Ordnung `q/h` je Viererwürfel und in **anderen** Orientierungen (§4). Nr. 232 misst parallele Flächen und bleibt unberührt.

**Warum §5 kein Signal gegen den Weg ist (Einkartenproblem).** In einem Vorrat hat ein Platz `F` (`ij`, beide in `D`) nur seine `p` Richtungen aus `K` bedient. In einer `D`-Richtung `l` liefert der Vorrat im Würfel `F + L_l` nur die `h − 1` Schichten `x_l ∈ L`, je einen `Y`-Punkt über `L²`. Die `q − h` Schichten mit äußerem Symbol bleiben leer. Die Relaxation bedient sie aus anderen Vorräten, in denen `l` zu `K` gehört, und identifiziert nur die Ausgangsfläche. Ein echtes Array hat eine Karte. Dort ist jede Richtung zugleich Außenrichtung (Speicher) und Flächenrichtung. Das dünne Modell sagt darüber nichts.

**Was ein Beweis braucht.** Nach Folgerung O1 genügt eine Schranke `μ_r(𝓑_ε) = o(r²)` für ein `r = r(q)`. Für `r = 3` leistet das die Freiheit aus Nr. 215 (`μ_3 → 1` unter `T = o(q)`). Für `r ≥ 4` fehlt ein Ersatz: Zwei wertvolle Flächen der Orientierungen `ij`, `il` im selben Viererwürfel können windschief liegen und stören sich in keinem Dreierwürfel. Lokale Zählung in festem `r` gibt nach Nr. 226 wieder nur Konstanten (hier `C(r,2)·2/μ_r`). Ein Beweis muss `r` mit `q` wachsen lassen oder Struktur benutzen, die keine Zählung ist.

**Was ein Gegenmodell braucht.** Eine einzige Karte mit `μ_r ≍ r²` für alle `r`: wertvolle Flächen in einem festen Anteil aller Orientierungen jedes aktiven Würfels, jede mit allen `q` Außenrichtungen bedient. Im Kleinfall `CA(328;4,6,4)` ist das so (Flächen mit `m ≥ 3`: `μ_3 = 2,79` von 3, `μ_4 = 5,44` von 6, `μ_5 = 9,19` von 10). Bei `q = 4` lassen sich fast volle Flächen und Dreibeine nicht trennen (`m ≥ 3` heißt dort nur `m ≥ q − 1`). Der Kleinfall ist deshalb kein Hinweis für großes `q`.

## 7. Offene Punkte

| Frage | Belegart | Fehlender Schritt |
|---|---|---|
| Lemma S, Lemma O, Folgerung S1, O1 | C (exakt, zwei Zeilen); Messung an `CA(328;4,6,4)` für `r = 3, 4, 5` | Gegenlese; Abgleich mit der Kopplungsbilanz (dort `r = 3`) |
| Satz D1 (`T = o(q)`, `h = o(q)` ⇒ `d ≥ (6 − o(1))q^{q−2}`) | C | Gegenlese von Schritt 1 (nur der Teil von Nr. 215 §2 vor §3) und Schritt 2 (kreuzende `V`-Flächen ⇒ nicht frei) |
| Korollar D2 (`C < 6` ⇒ lineare Lücken) | C | Gegenlese des Diagonalarguments; `γ` nicht explizit |
| `C ≥ 6 + 2c²/(c²−1)²` bei `h = c√(q/M)` | Skizze | Trennung der Querflächen von Nr. 229 (4) ausschreiben |
| Teilung ⇒ `μ_4 > 1`, Häufung `≳ q/h`, Ausfall `(|Hv| − 1 − h)/(2q)` (§4) | Skizze | Idealannahmen durch `o(·)`-Terme ersetzen; Bedienquote `σ` sauber definieren |
| Dünne Modellvariante Nr. 233′ | C für die Relaxation; Messung für die Rechteckpaare | Schranke für die Zahl der Paare mit `s(y) = b_ij(r)` beweisen (bisher gemessen) |
| Nr. 234 in echten Arrays | offen | Schranke für `μ_r` bei `r → ∞` oder Einkarten-Konstruktion |
| Fenster `C ≥ 6` | offen | D1 gibt nur die Konstante |
| `M` unbeschränkt, `T` von Ordnung `q` mit linearen Lücken | offen | wie Nr. 230 |

## 8. Rechenkontrolle

[`check.py`](../../../scripts/fernziel/duenn_geteilt/check.py), eigener Code, nur Standardbibliothek, Seed 20261216.

- **Teil A.** `CA(328;4,6,4)` aus `scripts/fernziel/nachopt464/out/CA_328_4_6_4_start_c0.txt`. Lemma S in allen 1280 / 240 / 24 Teilwürfeln der Dimension 3 / 4 / 5 und allen Orientierungen: 0 Verletzungen. `Σ_W C(r,2)e_r = C(q,r−2)R` und `Σ_W Σ_o b_o = C(q,r−2)R_𝓑` exakt (`𝓑`: `m ≥ 3`, `R_𝓑/R = 882/1080`). Orientierungsschranke `R ≥ 948 / 972 / 960` bei `R = 1080`.
- **Teil B.** Modell bei `p = 3` (400 Stichproben) und `p = 7` (60 Stichproben): Blockzählung alt und neu, `D`-Nachbarn, Platzpunkt je Paar nachgerechnet, Rechteckpaare an 20 bzw. 3 zufälligen `Y`-Punkten über alle Paare verschiedener Steigung.
- **Negativkontrolle** `NEG=1`: eine Zeile gestrichen (Teil A scheitert) und Farbe ohne Abhängigkeit (Teil B scheitert), Exit 1.

Grenzen: Teil A prüft Identitäten, keine Asymptotik. Satz D1 ist bei `q = 4` nicht prüfbar (keine fast vollen Flächen mit freien Richtungen). Teil B prüft Karten des Modells, nicht den vollen Vorrat.

Reproduktion: `python3 -I scripts/fernziel/duenn_geteilt/check.py` (Exit 0, `ALL CHECKS PASSED`). Ausgabe [`raw.txt`](../../../scripts/fernziel/duenn_geteilt/raw.txt), Negativkontrolle [`neg.txt`](../../../scripts/fernziel/duenn_geteilt/neg.txt), SHA-256 in `SHA256SUMS` im Skriptordner. Python 3.13.18, Intel Xeon 2,3 GHz, 4 Threads, davon 1 genutzt. Erstlauf 48,8 s, Wiederholung bytegleich 48,7 s, Negativkontrolle etwa 49 s. Durchsatz und Bestwert entfallen.
