> **Claude-Antwort**
>
> - Modell: claude-fable-5-2
> - Datum: 11.12.2026, 23:23
> - Batch: Auftrag claude:msgbatch_01D3EMATDBh72TJV1prqVjWh, abgegeben 11.12.2026, 23:08, fertig 11.12.2026, 23:11
> - Eingelesene Dateien: speichert die Bridge nicht (siehe Abgabe-Meldung)
> - Tokens: Eingabe 223.053 · Ausgabe 11.613 (davon Denken 1.929)
> - Geschätzte Kosten (Batch, 50 % des Standardpreises, Stand 05.12.2026): ~1,12 US-$ (Eingabe 223.053 × 4 $/M, Ausgabe inkl. Denken 11.613 × 20 $/M; Preisstand 05.12.2026); Schätzung der Bridge, Anthropic liefert keine Kosten
> - Fortsetzung von: einem Batch-Auftrag (ID in der Abgabe-Meldung); Denkblöcke des Ursprungs unverändert an Anthropic zurückgegeben
> - Eingabe erwartet rund 223.036 Tokens (Ursprung: Eingabe 95.036, Ausgabe 128.000), gemeldet 223.053
> - input_transformations: keine (Anthropic hat keinen Denkblock verworfen oder durchgelassen)
> - Denkstufe: high (effort)
> - Datenregel: laut Anthropic kein Training; Batch: Eingabe und Ergebnis bis 29 Tage ab Abgabe gespeichert (markierte Inhalte bis 2 Jahre); kein ZDR
> - stop_reason: end_turn

---

# Rang 7, Nr. 85: nicht entschieden; vier neue notwendige Bedingungen und ein Modellausschluss

**Status:** Beweisvorschläge, von Hand gerechnet, kein Code ausgeführt, nicht gegengelesen. Nur Rang 7 (`H = F_q^6`), nur `F_q`-lineare Hülle.

**Kernbefund:** Z-T in Rang 7 ist nicht bewiesen, und ich habe kein Gegenmodell. Nr. 85 ist aber enger gefasst:
- Die fast injektiven Formen, die die Energie tragen, müssen je Richtung eine Menge mit fast maximaler additiver Energie bilden (Satz A).
- Zugleich muss Energie auf Formen mit überdurchschnittlich vielen annullierten Richtungen liegen (Satz O).
- Im naheliegenden Extremalmodell (Überschuss je Richtung auf einem affinen Dreiraum) ist das widersprüchlich (Modellsatz).
- Es fehlt der Schritt von „hohe additive Energie“ zu „Dreiraum“, robust und in allen Charakteristiken.

| Aussage | Ergebnis | vorgeschlagene Belegart | Stelle |
|---|---|---|---|
| Schattenungleichung: `Σ_{f∈U^⊥} X ≥ q^{−(u−1)} Σ_{f∈v^⊥} X` für jeden Unterraum `U ∋ v` | bewiesen, jeder Rang | C | §1 |
| Satz O: im Fenster ist `Σ_{f≠0, m>(1+1/(8C₀))μ′} m(m−μ′) ≥ q⁶/(5C₀³)` | bewiesen für `q ≥ 8C₀²`; neue notwendige Bedingung an den oberen Tail | C | §2 |
| Satz A: mindestens `q²/(8C₀)` Richtungen `v` tragen `Λ_v ⊆ J_N ∩ v^⊥` mit `q³/(4C₀²) ≤ \|Λ_v\| ≤ 144C₀⁴q³` und additiver Energie `≥ q⁹/(256C₀⁷)` | bewiesen für große `q`; schärft Nr. 83 | C | §3 |
| Höchstens `32C₀³q^{3/2}` gute Richtungen in einem Vierraum | bewiesen (aus Lemma S) | C | §3 |
| σ-Regel: Formen mit genau einer Kollision `{c,c′}` erfüllen `f(c) = f(c′) = f(σ)` und `Σ_c (f(c)−f(σ))^j = 0` für `j ≤ q−2` | bewiesen; an den Messdaten prüfbar (Momentkurve: `J₂` trifft genau `q` Richtungen bei `q = 7, 8, 9, 11`) | C | §4 |
| Lemma J2: `S ≤ E[X·1_{J₂}] + (q²−1)δ/4` | bewiesen | C | §4 |
| Satz Q: `q` ungerade, Rangbedingung an die Momentform ⇒ `δ ≥ (4−o(1))q³` | bewiesen unter der Rangbedingung; nur Konstante, kein Z-T | C | §4 |
| Hankel-Ansatz aus §5.3 der letzten Lieferung | Nichtverschwinden ist im Allgemeinen falsch (Momentkurve) | C | §5 |
| Modellsatz: exaktes Flachmodell ist unmöglich | bewiesen im Modell | C für das Modell; Übertragung Skizze | §6 |
| Nr. 85 | offen; Stelle in §7 | offen | §7 |

## 0. Bezeichnungen

Wie in FT, Satz G und Satz R. Zusätzlich:
- `T_v = Σ_{f∈v^⊥} X(f) = q⁵ Σ_ℓ E_v(ℓ)² ≤ q⁵(q−1)δ`.
- `μ′ = 1 + (k−1)/q`. Das ist das Mittel von `m` über `v^⊥`.
- Fenster: `δ ≤ C₀q³`, also `k ≥ q²/C₀` und `μ′ > q/C₀`.
- `E₊(Λ)` ist die Zahl der Quadrupel in `Λ⁴` mit `g₁ − g₂ = g₃ − g₄`.

## 1. Schattenungleichung

**Lemma P.** Sei `v ∈ D` und `U ∋ v` ein Unterraum der Dimension `u`. Dann gilt `Σ_{f∈U^⊥} X(f) ≥ q^{−(u−1)}·T_v`.

*Beweis.*
1. Auf `v^⊥` ist `F̂` die Transformierte von `E_v` auf `H/v`.
2. Auf `U^⊥` ist `F̂` die Transformierte des Bildmaßes `Ē(z) = Σ_{ℓ↦z} E_v(ℓ)` auf `H/U`.
3. Parseval gibt `Σ_{U^⊥} X = q^{6−u} Σ_z Ē(z)²`.
4. Wegen `E_v ≥ 0` ist `Σ_z Ē(z)² ≥ Σ_ℓ E_v(ℓ)² = q^{−5}T_v`. □

**Folgerung P2.** Für jedes `v ∈ D` gilt `Σ_{f∈v^⊥} (m(f) − μ′)·X(f) ≥ 0`.

*Beweis.* `Σ_{f∈v^⊥}(m−1)X = Σ_{w≠v} Σ_{(v,w)^⊥} X ≥ (k−1)T_v/q` nach Lemma P mit `u = 2`. □

Die Energie auf `v^⊥` kann also nicht nur auf Formen mit kleinem `m` liegen. Geprüft habe ich das an der Zwei-Hyperebenen-Menge: Dort gilt in Lemma P Gleichheit.

## 2. Satz O: oberer Tail

**Satz O.** Sei `δ ≤ C₀q³` und `q ≥ 8C₀²`. Dann gilt

`Σ_{f≠0, m(f) > (1+1/(8C₀))μ′} m(f)·(m(f) − μ′) ≥ q⁶/(5C₀³)`.

*Beweis.*
1. Setze `h = 2C₀` und `ε = 1/(8C₀)`. Teile `v^⊥` in tief (`m < h`), mittel (`h ≤ m ≤ (1+ε)μ′`) und fern (`m > (1+ε)μ′`).
2. Aus P2 folgt je Richtung: `Σ_{fern}(m−μ′)X ≥ (μ′−h)·a_v − εμ′·T_v`. Dabei ist `a_v` die Energie der tiefen Formen in `v^⊥`.
3. Summe über `v`: `Σ_v a_v ≥ q⁶·E[X·1_{m<h}]` und `Σ_v T_v = q⁶·E[mX]`. Also
   `E[m(m−μ′)X·1_{fern}] ≥ (μ′−h)·E[X·1_{m<h}] − εμ′·E[mX]`.
4. Mit `κ = k(1−1/q)δ ≤ C₀S` gilt `E[mX] ≤ κ` und `E[X·1_{m<h}] ≥ S − κ/h ≥ S/2`. Die rechte Seite ist mindestens `S(3μ′/8 − C₀) ≥ μ′S/4`, weil `μ′ ≥ 8C₀`.
5. Mit `X ≤ δ²`, `S ≥ (q−1)q⁴` und `μ′ > q/C₀` folgt `Σ_{fern} m(m−μ′) ≥ (q−1)q⁵/(4C₀³)`.
6. Die Nullform trägt höchstens `k² ≤ q⁴` bei. Für `q ≥ 8C₀²` bleibt `q⁶/(5C₀³)`. □

**Einordnung.**
- Ein Gegenmodell braucht also zwei schwere Tails: `|J_N| = Ω(q⁵)` (Nr. 83) und den schweren oberen Tail aus Satz O.
- Das binomiale Vergleichsmodell hat einen exponentiell kleinen oberen Tail. Lagen mit einem positiven Anteil von `C` in einem affinen Vierraum erfüllen die Bedingung dagegen (`q+1` Hyperebenenklassen mit `m = Ω(q²)`).
- Als Momentkriterium ist Satz O schwächer als der untere Tail: Er verlangt das sechste zentrale Moment ohne Nullform als `o(q⁴)`. Der Wert liegt darin, dass die Bedingung logisch unabhängig ist.
- Korrektur zu Nr. 80: Der Einwand „ab dem sechsten Moment trägt die Nullform zu viel“ entfällt, wenn man die Nullform herausnimmt. Sie liegt in keinem der beiden Tails.

## 3. Satz A: additive Struktur

**Lemma PSD.** Sei `E ≥ 0` auf einer endlichen abelschen Gruppe mit Masse `δ`, und `Λ` eine Menge von Charakteren. Dann gilt `Σ_{g,g′∈Λ} |Ê(g−g′)| ≥ (Σ_{g∈Λ}|Ê(g)|)²/δ`.

*Beweis.* Für Koeffizienten `c_g` ist `Σ c_g c̄_{g′} Ê(g−g′) = Σ_x E(x)|Σ_g c_g χ_g(x)|² ≥ |Σ_g c_g Ê(g)|²/δ` (Cauchy–Schwarz). Wähle `c_g` als konjugierte Phase von `Ê(g)`. □

**Folgerung.** Für `Λ ⊆ v^⊥` mit `s = Σ_Λ X` gilt `E₊(Λ) ≥ s⁴/(δ⁶·T_v) ≥ s⁴/(q⁶δ⁷)`.

*Beweis.* `Σ_Λ|F̂| ≥ s/δ`. Mit `r(d) = #{g−g′ = d}` ist `Σ_d r(d)|F̂(d)| ≤ (E₊(Λ)·T_v)^{1/2}`. □

**Satz A.** Im Fenster, für `q ≥ q₀(C₀)`, mit `N = 16C₀²`: Es gibt mindestens `q²/(8C₀)` Richtungen `v` und Mengen `Λ_v ⊆ J_N ∩ v^⊥` mit

- `q³/(4C₀²) ≤ |Λ_v| ≤ 144C₀⁴·q³`,
- `E₊(Λ_v) ≥ q⁹/(256C₀⁷)`, also `E₊(Λ_v) ≥ c(C₀)·|Λ_v|³`.

*Beweis.*
1. (N1) gibt `q²/(4C₀)` Richtungen mit `Σ_{J_N∩v^⊥} X ≥ q⁹/2`.
2. Tschebyschow: `|J_N| ≤ (1+o(1))C₀q⁵`. Also `Σ_v |J_N ∩ v^⊥| ≤ N|J_N| ≤ (1+o(1))·16C₀³q⁵`.
3. Höchstens `q²/(8C₀)` Richtungen haben `|J_N ∩ v^⊥| > 144C₀⁴q³`. Für die übrigen guten Richtungen setze `Λ_v = {f ∈ J_N ∩ v^⊥ : |F̂(f)| ≥ q³/(24C₀²)}`.
4. Die weggelassenen Formen tragen höchstens `q⁹/4`. Also `s ≥ q⁹/4`, und wegen `X ≤ δ²` ist `|Λ_v| ≥ q³/(4C₀²)`.
5. Die Folgerung gibt `E₊ ≥ (q⁹/4)⁴/(q⁶·C₀⁷q²¹) = q⁹/(256C₀⁷)`. □

**Zusatz (Vierraum).** In jedem vierdimensionalen Unterraum liegen höchstens `32C₀³q^{3/2}` Richtungen mit `e_v ≥ q³/2`.

*Beweis.* Jede Form aus `J_N` liegt in weniger als `N` der `v^⊥`. Also ist `Σ_{v∈U} e_v ≤ N·E[X·1_{Φ(D_U)}] ≤ N·q^{3/2}·δ` nach Lemma S. □

**Nr. 85 lautet damit schärfer:** Kann es `Ω(q²)` Richtungen geben, die jeweils eine Familie von `Θ(q³)` fast injektiven Formen mit additiver Energie `Ω(q⁹)` tragen, ohne dass ein positiver Anteil dieser Richtungen in einem Vierraum liegt? Das ist eine Frage an `C` allein.

## 4. Einzelkollisionen: σ-Regel, Lemma J2, Satz Q

Sei `σ = Σ_{c∈C} c` und `c̃ = c − σ`. Dann ist `Σ c̃ = 0`, weil `q+1 ≡ 1`.

**σ-Regel** (`q > 2`). Hat `f` genau ein kollidierendes Paar `{c, c′}`, so gilt:
- `f(c) = f(c′) = f(σ)`, also `f(c̃) = f(c̃′) = 0`.
- `Σ_c f(c̃)^j = 0` für `1 ≤ j ≤ q−2`.

*Beweis.* `f(C)` ist ganz `F_q`, der Wert `a₀ = f(c)` doppelt. `Σ_c f(c) = a₀ + Σ_a a = a₀`. Die Werte `f(c) − a₀` sind `F_q` plus eine weitere Null. □

**Kontrolle an den Messdaten.** Für die Momentkurve ist `σ = e₆` (`q = 8, 9, 11`) bzw. `σ = 0` (`q = 7`, wegen `Σ t⁶ = −1`), also ein Punkt von `C`. Jede Einzelkollision muss dann diesen Punkt enthalten. `J₂` trifft höchstens `q` Richtungen. Das Log zeigt genau 7, 8, 9, 11, und bei `q = 13` eine Richtung.

**Lemma J2.** `S ≤ E[X·1_{J₂}] + (q²−1)δ/4`.

*Beweis.*
1. Sei `D₂ = {μ(v) ≥ 2}`. Dann ist `|D₂| ≤ q(q+1)/2 − k`.
2. Formen in `Φ(D₂)` tragen höchstens `|D₂|(1−1/q)δ`.
3. Formen außerhalb mit `m ≥ 2` tragen höchstens `(k−|D₂|)(1−1/q)δ/2`.
4. Der Rest hat `m = 1` und `μ = 1`, liegt also in `J₂`. Die Summe der Schranken ist höchstens `(1−1/q)δ·q(q+1)/4`. □

Für `δ ≤ 4(1−η)q³` liegt also mindestens der Anteil `η − 1/q` der Energie auf Formen mit genau einer Kollision.

**Satz Q** (`q` ungerade). Sei `Q(f) = Σ_c f(c̃)²` und `Γ_v = ⟨c̃, c̃′⟩^⊥` für `v = c − c′`. Sei `ξ` die Zahl der Richtungen mit `μ(v) = 1`, für die `c̃, c̃′` linear abhängig sind oder `Q|_{Γ_v}` Rang höchstens 2 hat. Ist `ξ ≤ ηq²/16` und `q ≥ q₀(η)`, so gilt `δ > 4(1−η)q³`.

*Beweis.*
1. Nach der σ-Regel liegt `Λ = J₂ ∩ v^⊥` in `Z_v = {f ∈ Γ_v : Q(f) = 0}`. `Γ_v` ist vierdimensional, also `|Z_v| ≤ 2q³`.
2. Für `a, a−t ∈ Z_v` gilt `B(a,t) = Q(t)` mit der Polarform `B`. Liegt `t` nicht im Radikal, so ist das eine affine Hyperebene von `Γ_v`. Bei Rang ≥ 3 verschwindet `Q` auf ihr nicht identisch. Also `r(t) ≤ 2q²`.
3. Das Radikal hat höchstens `q` Elemente. Zusammen: `E₊(Λ) ≤ (2q² + q)|Λ|² ≤ 12q⁸`.
4. Mit der Folgerung aus §3: `s_v⁴ ≤ 12q⁸·q⁶δ⁷`, also `s_v ≤ 22·q^{35/4}` für `δ ≤ 4q³`.
5. Summe: `q⁶·E[X·1_{J₂}] ≤ 11(q+1)q^{39/4} + 4ξq⁹`. Lemma J2 verlangt mindestens `(q−1)q^{10}(η − 1/q)`. Für große `q` ist das ein Widerspruch. □

**Einordnung.**
- Satz Q verdoppelt die Konstante aus Nr. 78 für Lagen mit „generischer“ Momentform. Er ist kein Z-T.
- Er zeigt, dass Potenzsummen zusammen mit Satz A greifen: Eine Quadrik vom Rang ≥ 3 trägt keine Menge der Größe `q³` mit additiver Energie `Ω(q⁹)`.
- Die Rangbedingung fällt in Charakteristik 2 weg (`Q` ist dort das Quadrat einer Linearform) und für kurvenartige `C`. Bei nichtausgearteter Momentmatrix `M` ist der Rang `2 + rk G_v`, wobei `G_v` die Gram-Matrix von `c̃, c̃′` bezüglich `M^{−1}` ist.
- Für Formen mit zwei oder mehr Kollisionen liefert dieselbe Rechnung zu wenig. Je Richtungspaar gibt sie `q^{35/4}`, gebraucht wird im Mittel `o(q⁷)`.

## 5. Hankel-Ansatz: Nichtverschwinden ist falsch

Für die Momentkurve plus `e₆` ist `P_j(f) = Σ_t p_f(t)^j + f(e₆)^j` mit `deg p_f ≤ 6`. Für `6j < q−1` verschwindet die erste Summe. Also ist `P_j(f) = f(e₆)^j` für `j ≤ (q−2)/6`, und jede Hankel-Determinante der Größe ≥ 2 in diesen Indizes ist identisch null.

- Der Ansatz „`J_N` liegt auf einer Hyperfläche beschränkten Grades“ aus §5.3 trägt in dieser Form nicht. Er versagt genau bei den Lagen, deren fast injektive Formen Permutationspolynome sind.
- Brauchbar bleibt die Musterfassung. Bei festem Kollisionsmuster sind die doppelten Werte Linearformen in `f`, und die fehlenden Werte lassen sich mit den Newton-Identitäten eliminieren. Bei einem fehlenden Wert entsteht eine Quadrik, bei zweien eine Kubik. Das ist Skizze; der Fall einer Kollision ist Satz Q.

## 6. Modellsatz: exaktes Flachmodell

**Modell.** Für eine Menge `D_g` von mindestens `cq²` Richtungen gelte:
- (M1) `E_v = (q−1)·1_{B_v/v}` mit einem affinen Dreiraum `B_v ⊆ W`, Richtungsraum `U_v ∋ v`.
- (M2) Kein Vierraum enthält einen positiven Anteil von `D_g`.
- (M3) Jedes `U_v^⊥` enthält mindestens `cq³` Formen aus `J_N`.

(M2) gilt im Fenster nach dem Zusatz in §3. (M1) ist die Extremalgestalt, die Satz A nahelegt: `X = δ²` genau auf `U_v^⊥`.

**Modellsatz.** (M1)–(M3) sind für große `q` unvereinbar.

*Beweis.*
1. **Kreuzung.** Seien `v, w ∈ D_g` mit `w ∉ U_v`, und `x ∈ B_v`. Die Ebene `π = x + ⟨v,w⟩` enthält eine volle `v`-Gerade. Ihr Überschuss `e_π` ist zugleich die `E_v`-Masse und die `E_w`-Masse in `π`. Also enthält `π` eine `w`-Gerade aus `B_w`.
2. Daher `B_v ⊆ B_w + ⟨v⟩`, also `U_v ⊆ U_w + ⟨v⟩` und `dim(U_v ∩ U_w) ≥ 2`.
3. Dreidimensionale Unterräume, die sich paarweise in Dimension ≥ 2 schneiden, enthalten alle eine feste Ebene `L` oder liegen alle in einem festen Vierraum `T`. (Zu `U₁ ≠ U₂` setze `L = U₁ ∩ U₂`, `T = U₁ + U₂`. Jedes weitere Mitglied enthält `L` oder liegt in `T`, und beide Sorten vertragen sich nicht.)
4. Vierraum: Alle `v ∈ D_g` liegen in `T`. Das widerspricht (M2).
5. Feste Ebene: Alle `U_v^⊥` liegen in `L^⊥` mit `q⁴` Formen. (M3) verlangt aber mindestens `cq²·cq³/N` verschiedene Formen. □

Die Übertragung auf wirkliche `W` ist nicht bewiesen. Mehrere Dreiräume je Richtung und nur teilweise volle Geraden sind nicht behandelt.

## 7. Die offene Stelle

Zwischen Satz A und dem Modellsatz fehlen drei Schritte.

1. **Von additiver Energie zur Gestalt.** Balog–Szemerédi–Gowers und Freiman liefern in `Λ_v` eine große Teilmenge in einer Nebenklassen-Progression. Offen ist, was daraus folgt:
   - Für Primkörper: Dicht in einer Nebenklasse eines `F_q`-Unterraums der Dimension 3 führt auf das Flachmodell. Echte Progressionen (Bohr-Mengen von Formen) habe ich nicht ausgeschlossen.
   - Für `q = p^e`: `F_p`-Unterräume sind zugelassen. Dort leben Nr. 73 und die `F₂`-verdrehte Lage. In beiden hängen die Kollisionen an festen Punkten, aber einen allgemeinen Grund dafür habe ich nicht.
2. **Robuste Kreuzung.** Schritt 1 des Modellsatzes braucht volle Geraden. Bei einer nur teilweise vollen `v`-Geraden kann die `E_w`-Masse der Ebene auf dünnen `w`-Geraden liegen (ein Beispiel mit halbvoller Gerade habe ich nachgerechnet). Für großes `C₀` ist das nicht ausgeschlossen.
3. **Mehrere Dreiräume je Richtung.** Die Schnittklassifikation in Schritt 3 braucht alle Paare.

**Was ich als Nächstes versuchen würde.**
- **Konstante `2 + ε₀` ohne Lagebedingung.** Nahe `δ = 2q³` sind fast alle Geraden mit Überschuss voll. Für eine volle `v`-Gerade `ℓ₀` und jedes `w ≠ v` gilt `Σ_{x∈ℓ₀} (|W ∩ ℓ_w(x)| − 1) ≥ q−1` (bewiesen: Jede andere `v`-Gerade der Ebene trägt einen Punkt, dessen `w`-Gerade `ℓ₀` in `W` trifft). Punkte auf vollen Geraden hätten damit etwa `k` kollineare Nachbarn, das Mittel über `W` ist aber höchstens `C₀k/q`. Die Abzählung, wie viele verschiedene Punkte auf vollen Geraden liegen, habe ich nicht zu Ende geführt.
- **Primkörper zuerst.** Schritt 1 für prime `q`, mit Satz O als zweiter Zange: Auf `v^⊥` muss neben `Λ_v` auch Energie auf fernen Formen liegen.
- **Prüfstein für ChatGPT.** Für die 25 Lagen `E₊(J_N ∩ v^⊥)/|J_N ∩ v^⊥|³` je Richtung messen, und die σ-Regel als Assert (`f(σ) = f(c)` auf `J₂`).

## 8. Über Rang 7 hinaus

- Lemma P, P2 und Lemma PSD gelten in jedem Rang und auch im vollen Rang. P2 ist dort eine neue Nebenbedingung an die Energieverteilung der Simplexlage.
- Die σ-Regel und Lemma J2 sind rangunabhängig. In jedem Rang liegt für `δ < (4−η)A/q²` ein positiver Anteil der Energie auf Formen mit genau einer Kollision.
- Satz Q überträgt sich nicht unmittelbar. In `d` Dimensionen hat `Z_v` bis zu `2q^{d−3}` Punkte, und die Energieschranke muss neu gerechnet werden. Nicht durchgeführt.
- Für KV-L trägt nichts davon direkt. Alle Schritte benutzen `E_v ≥ 0`.

## Zur Gegenlese

1. Lemma P: der Parseval-Faktor `q^{6−u}`.
2. Satz O: Schritt 2 (Vorzeichen im mittleren Bereich) und die Konstanten in Schritt 4.
3. Satz A: Schritt 2 und 3 (Schwelle `144C₀⁴`), die Folgerung aus Lemma PSD.
4. Satz Q: Schritt 2 (kein identisches Verschwinden auf der Hyperebene bei Rang ≥ 3) und der Fall abhängiger `c̃, c̃′`.
5. σ-Regel gegen `raw.log`, insbesondere `q = 13` Momentkurve (eine Richtung).
6. Modellsatz: Schritt 1 und das Lemma in Schritt 3.
