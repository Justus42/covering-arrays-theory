> **Claude-Antwort**
>
> - Modell: claude-fable-5-2
> - Datum: 12.12.2026, 09:26
> - Batch: Auftrag claude:msgbatch_01TojiNihVZKVWHKTEZWJ7o1, abgegeben 12.12.2026, 08:33, fertig 12.12.2026, 08:47
> - Eingelesene Dateien: speichert die Bridge nicht (siehe Abgabe-Meldung)
> - Tokens: Eingabe 52.259 · Ausgabe 115.705 (davon Denken 105.692)
> - Geschätzte Kosten (Batch, 50 % des Standardpreises, Stand 05.12.2026): ~2,52 US-$ (Eingabe 52.259 × 4 $/M, Ausgabe inkl. Denken 115.705 × 20 $/M; Preisstand 05.12.2026); Schätzung der Bridge, Anthropic liefert keine Kosten
> - Denkstufe: high (effort)
> - Datenregel: laut Anthropic kein Training; Batch: Eingabe und Ergebnis bis 29 Tage ab Abgabe gespeichert (markierte Inhalte bis 2 Jahre); kein ZDR
> - stop_reason: end_turn

---

# Rang 7: Beweisvorschlag für Z-T – die Brücke läuft über Skalarklassen, nicht über inverse Sätze

**Status:** Beweisvorschlag, von Hand gerechnet, kein Code ausgeführt, nicht gegengelesen. Nur Rang 7 (`H = F_q^6`), nur `F_q`-lineare Hülle.

**Kernbefund:** Ich komme auf einen vollständigen Widerspruch im Fenster: Für jedes `C₀` gibt es `q₀(C₀)`, sodass für `q ≥ q₀` kein zulässiges `W` mit `δ ≤ C₀q³` existiert. Das wäre Z-T für periodische `T` vom Quotientenrang 7. Weil die Stelle bisher als offen galt und der Beweis kurz ist, hat die Gegenlese Vorrang vor allem Weiteren.

- **Inverse Sätze** (Balog–Szemerédi–Gowers, Freiman, PFR) benutze ich nicht. Die Brücke „additive Energie von `Λ_v` ⇒ Dreiraum“ ist in der gestellten Form sogar falsch (zwei Gegenmodelle in §6).
- **Ersatz:** `J_N` ist unter `F_q^*` abgeschlossen, und `|J_N ∩ v^⊥| ≤ 144C₀⁴q³`. Daraus folgt, dass ganze Skalarklassen gesättigt sind, und das übersetzt sich direkt in schwere Hyperebenen im Urraum. Der Unterschied zwischen `F_p`-additiv und `F_q`-linear tritt nicht auf.
- **Kreuzung:** Die robuste Fassung ist einseitig. Sie braucht keine vollen Geraden und verträgt mehrere Flachstücke je Richtung.
- **Nicht benutzt:** additive Energie aus Satz A, Satz O, σ-Regel, Satz Q.

| Aussage | Ergebnis | vorgeschlagene Belegart | Stelle |
|---|---|---|---|
| Lemma KL: `Σ_{t≠0} X(tf) = q·Σ_a h_a² − δ²` mit Hyperebenenüberschüssen `h_a ≥ 0` | bewiesen, jeder Rang | C | §1 |
| Satz F (robustes M1 und M3): jedes `v ∈ 𝒢` hat einen affinen Dreiraum `B_v`, Richtung `U_v ∋ v`, mit `\|W ∩ B_v\| ≥ q² + βq³` und `≥ c_Ψq²` gesättigten `J_N`-Klassen in `U_v^⊥` | bewiesen für `q ≥ q₀(C₀)` | C | §2 |
| Lemma AX: für jeden projektiven Punkt `a` ist `Σ_{J_N ∩ a^⊥} X ≤ 3C₀^{3/2}q^{21/2}`; höchstens `C_A q^{3/2}` gute `v` mit `a ∈ U_v` | bewiesen für `q ≥ 121C₀³` | C | §3 |
| Satz KR (einseitige Kreuzung): zu jedem `w ∈ D` ein Dreiraum `A_w ∋ w` mit `dim(A_w ∩ U_v) ≥ 2` für `≥ c_K·\|𝒢\|` gute `v` | bewiesen für `q ≥ q₀(C₀)` | C | §4 |
| Satz Z7: kein `W` mit `δ ≤ C₀q³` für `q ≥ q₀(C₀)`; Z-T periodisch in Rang 7 | bewiesen aus §1–4 und den Eingängen in §0 | C, Gegenlese vordringlich | §5 |
| Brücke „`E₊(Λ_v)` groß ⇒ Dreiraum“ über inverse Sätze | in dieser Form falsch (Bohr-Kasten; `F_p`-Unterraum) | C | §6 |
| Quantitativ `δ ≥ q^{3+ε₀}` mit absolutem `ε₀ > 0` | Skizze; Buchhaltung grob, nicht geprüft | Skizze | §7 |
| Rang ≥ 8, voller Rang, KV-L | offen; Bruchstelle benannt | offen | §8 |

## 0. Bezeichnungen und Eingänge

Wie in FT und der letzten Lieferung. Zusätzlich:
- `[f]` ist die Skalarklasse `F_q^*·f`, und `Y(f) = Σ_{t∈F_q^*} X(tf)` ihre Klassenenergie.
- `h_a(f) = |W ∩ f^{-1}(a)| − q⁴`.

**Eingänge (alle als B abgenommen):**
- (E1) `0 ≤ E_v ≤ q−1`, `ΣE_v = δ`, `m(f) ≥ 1`, `X ≤ δ²`, `T_v = Σ_{v^⊥} X ≤ q⁵(q−1)δ` (Nr. 71).
- (E2) Paarweise Unabhängigkeit der Richtungsindikatoren, auch im Quotienten nach einem Punkt.
- (E3) `N = 16C₀²`. Es gibt `𝒢 ⊆ D` mit `g = |𝒢| ≥ q²/(8C₀)`, und für `v ∈ 𝒢` gilt `Σ_{J_N∩v^⊥} X ≥ q⁹/2` und `|J_N ∩ v^⊥| ≤ 144C₀⁴q³` (Nr. 88, Schritte 1–3).
- (E4) Jeder Vierraum enthält höchstens `32C₀³q^{3/2}` Richtungen aus `𝒢` (Nr. 88, Zusatz).

`J_N` ist skalarabgeschlossen, und `0 ∉ J_N` für große `q`. (N1) und Lemma S habe ich aus den Angaben der Gegenlese noch einmal nachgerechnet; den Originaltext von Satz R hatte ich nicht.

## 1. Lemma KL: Klassenenergie

**Lemma KL.** Für `f ≠ 0` gilt `h_a ≥ 0`, `Σ_a h_a = δ` und

`Y(f) = q·Σ_a h_a² − δ²`, also `max_a h_a ≥ (Y(f) + δ²)/(qδ)`.

*Beweis.*
1. `F̂(tf) = Σ_a h_a χ(ta)`.
2. Summe über alle `t ∈ F_q` und Orthogonalität geben `q·Σ h_a²`. Der Term `t = 0` ist `δ²`.
3. `f` annulliert ein `v ∈ D`. Die Hyperebene `f = a` ist Vereinigung von `q⁴` `v`-Geraden, also `h_a = Σ E_v ≥ 0`.
4. `Σ h_a² ≤ δ·max h_a`. □

Eine Klasse mit `Y(f)` nahe am Maximum `(q−1)δ²` hat also fast den ganzen Überschuss in einer Hyperebene.

## 2. Satz F: schwerer Dreiraum je guter Richtung

**Konstanten.**
- `τ = q⁷/(600C₀⁴)`, `η = 1/(600C₀⁵)`
- `c_P = η⁴/(20C₀⁵)`, `β = c_P/(290C₀⁴)`, `c_Ψ = c_Pβ/(4C₀)`

**Satz F.** Sei `q ≥ q₀(C₀)`. Zu jedem `v ∈ 𝒢` gibt es einen affinen Dreiraum `B_v = x_v + U_v` mit `v ∈ U_v` und

- (F1) `|W ∩ B_v| − q² = E_v(B_v/v) ≥ βq³`,
- (F2) mindestens `c_Ψq²` Klassen `[f] ⊆ J_N ∩ U_v^⊥` mit `Y(f) ≥ τ`.

Insbesondere ist `|D ∩ U_v| < N`.

*Beweis.* Sei `E = E_v` auf `H/v ≅ F_q^5`.

1. **Gesättigte Klassen.**
   - `J_N ∩ v^⊥` hat höchstens `145C₀⁴q²` Klassen.
   - Klassen mit `Y < τ` tragen zusammen weniger als `q⁹/4`.
   - Die Menge `Φ_v` der übrigen Klassen trägt mindestens `q⁹/4`. Wegen `Y ≤ (q−1)δ² ≤ C₀²q⁷` ist `|Φ_v| ≥ q²/(4C₀²)`.
2. **Schwere Hyperebenen.** Nach Lemma KL hat jedes `f ∈ Φ_v` eine Hyperebene `M_f ⊆ H/v` mit `E(M_f) ≥ τ/(qδ) ≥ ηq³`. Verschiedene Klassen geben nichtparallele Hyperebenen.
3. **Quadrupelzählung.** `Σ_f E(M_f)⁴` zählt gewichtete Quadrupel `(y₁,…,y₄)` mit der Zahl der `M_f`, die sie enthalten. Nach der Dimension des affinen Erzeugnisses:
   - Dimension 3: höchstens `q+1` Klassen. Beitrag höchstens `(q+1)δ⁴`.
   - Dimension ≤ 1: Die Quadrupelmasse ist höchstens `7q⁴δ²`. Beitrag höchstens `145C₀⁴q²·7q⁴δ²`.
   - Dimension 2: Drei der Punkte sind nicht kollinear und spannen eine Ebene in `M_f` auf. Beitrag je `f` höchstens `4E(M_f)³·P_f` mit `P_f = max{E(Π) : Π ⊆ M_f Ebene}`.
4. Links steht mindestens `|Φ_v|·η⁴q^{12} ≥ η⁴q^{14}/(4C₀²)`. Die ersten beiden Beiträge sind `O(q^{13})`. Für große `q` folgt `Σ_f P_f ≥ c_P·q⁵`.
5. Wegen `P_f < q³` haben mehr als `c_Pq²/2` Klassen `P_f ≥ βq³`.
6. **Wenige schwere Ebenen.** Zwei Ebenen schneiden sich in höchstens `q` Punkten, also in Masse höchstens `q(q−1)`. Mit Masse `δ ≤ C₀q³` gibt es höchstens `2C₀/β` Ebenen mit `E(Π) ≥ βq³`.
7. **Schubfach.** Eine schwere Ebene `Π_v` liegt in `M_f` für mindestens `c_Ψq²` Klassen. `B_v` sei ihr Urbild. Aus `M_f ⊇ B_v` folgt `f ∈ U_v^⊥`. □

Gegenüber M1: Dichte `β` statt voller Geraden, und `B_v` ist eines von höchstens `2C₀/β` schweren Flachstücken. Mehr wird unten nicht gebraucht.

## 3. Lemma AX: kein Punkt ist Achse vieler Flachstücke

**Lemma AX.** Sei `q ≥ 121C₀³` und `a` ein projektiver Punkt von `H`. Dann gilt `Σ_{f∈J_N∩a^⊥} X(f) ≤ 3C₀^{3/2}·q^{21/2}`.

*Beweis.* Sei `Z` die Menge der Bilder von `D∖{a}` in `P(H/a)` und `z = |Z|`.

1. **Energie.** Jedes `f ∈ a^⊥` annulliert ein `w ∈ D`. Ist `w ≠ a`, so liegt `f` in `⟨a,w⟩^⊥ ⊆ w^⊥`, und dieser Raum hängt nur vom Bild von `w` ab. Also `Σ_{a^⊥} X ≤ (z+1)·q⁵(q−1)δ`.
2. **Anzahl.** Für gleichverteiltes `f ∈ a^⊥` sind die Indikatoren „`f` annulliert `p`“, `p ∈ Z`, paarweise unabhängig mit Wahrscheinlichkeit `1/q`. Für `z > 2Nq` gibt Tschebyschow `|J_N ∩ a^⊥| ≤ 4q⁶/z`.
3. Für `z ≤ 2Nq` gibt Schritt 1 höchstens `33C₀³q^{10}`. Sonst ist die Energie höchstens `min{(z+1)q⁶δ, 4q⁶δ²/z} ≤ 2,01·q⁶δ^{3/2}`. □

**Folgerung.** Sei `𝒢_a = {v ∈ 𝒢 : a ∈ U_v}`. Dann gilt `|𝒢_a| ≤ C_A·q^{3/2}` mit `C_A = 28800·C₀^{15/2}/c_Ψ`.

*Beweis.* Die Klassen aus (F2) liegen in `J_N ∩ a^⊥`. Jede annulliert ihr `v`, liegt also bei weniger als `N` Richtungen. Zusammen tragen sie mindestens `|𝒢_a|·c_Ψq²·τ/N`. □

Das ist das Gegenstück zur Vierraumschranke (E4): Dort liegen wenige gute Richtungen in einem Vierraum, hier gehen wenige Flachstücke durch einen Punkt.

## 4. Satz KR: einseitige Kreuzung

**Konstanten.** `β₂ = β²/(2C₀)`, `c_K = β²/(4C₀²)`.

**Satz KR.** Sei `q ≥ q₀(C₀)` und `w ∈ D`. Dann gibt es einen dreidimensionalen Unterraum `A_w ∋ w` und `V_w ⊆ 𝒢` mit `|V_w| ≥ c_K·g`, sodass `dim(A_w ∩ U_v) ≥ 2` für alle `v ∈ V_w`.

*Beweis.*
1. **Massenübertrag.** Für `v ∈ 𝒢∖{w}` sei `F_v = (B_v + ⟨w⟩)/w ⊆ H/w`. In jeder `⟨v,w⟩`-Ebene `π` ist `Σ_{v-Geraden} E_v = |W∩π| − q = Σ_{w-Geraden} E_w`. `B_v + ⟨w⟩` ist Vereinigung solcher Ebenen. Also `E_w(F_v) ≥ E_v(B_v/v) ≥ βq³`.
2. **Cauchy–Schwarz.** `Σ_{v,v′} E_w(F_v ∩ F_{v′}) ≥ ((g−1)βq³)²/δ`. Mindestens `(g−1)²β²/(2C₀²)` geordnete Paare haben `E_w(F_v ∩ F_{v′}) ≥ β₂q³`.
3. Für ein solches Paar mit `v ≠ v′` hat der Schnitt Dimension ≥ 2, weil eine Gerade höchstens `q(q−1)` trägt.
   - (α) `F_v = F_{v′}`, beide dreidimensional. Dann liegen `v, v′` im Vierraum `U_v + ⟨w⟩`. Nach (E4) gibt es höchstens `32C₀³q^{3/2}·g` solche Paare.
   - (β) Der Schnitt ist eine Ebene `P` mit `E_w(P) ≥ β₂q³`. Solche Ebenen gibt es höchstens `2C₀/β₂` (wie in §2, Schritt 6).
4. Für große `q` ist `Σ_P n_P² ≥ g²β²/(4C₀²)` mit `n_P = #{v : F_v ⊇ P}`. Also hat eine Ebene `P_w` mindestens `c_K·g` Richtungen.
5. `A_w` sei der Richtungsraum des Urbilds von `P_w`. Für `v ∈ V_w` gilt `A_w ⊆ U_v + ⟨w⟩`, also `dim(A_w ∩ U_v) ≥ 2`. □

Benutzt werden nur `0 ≤ E_w ≤ q−1` und die Masse `δ`. Volle `w`-Geraden sind nicht nötig. Die Lücke aus §7.2 der letzten Lieferung entfällt damit.

## 5. Satz Z7: Abschluss

**Satz Z7.** Zu jedem `C₀` gibt es `q₀(C₀)`, sodass für `q ≥ q₀` jedes zulässige `W ⊆ F_q^6` `δ > C₀q³` erfüllt. Also `δ/q³ → ∞` und `s/(b/q²) → ∞` für periodische `T` vom Rang 7 in `F_q`-linearer Hülle (Rückübersetzung wie FT §1.5).

*Beweis.* Angenommen `δ ≤ C₀q³`.

1. Nach Satz KR für `w ∈ 𝒢` ist `Σ_{w₁,w₂} |V_{w₁} ∩ V_{w₂}| ≥ c_K²g³`. Mindestens `c_K²g²/2` Paare haben `|V_{w₁} ∩ V_{w₂}| ≥ c_K²g/2`.
2. Sei `(w₁,w₂)` ein solches Paar, `A_i = A_{w_i}` und `v ∈ V_{w₁} ∩ V_{w₂}`. Dann sind `P_i = U_v ∩ A_i` mindestens zweidimensional in `U_v`, also `P₁ ∩ P₂ ≠ 0`.
   - `A₁ ∩ A₂ = 0`: unmöglich.
   - `A₁ ∩ A₂ = ⟨a⟩`: Dann ist `a ∈ U_v`, also `v ∈ 𝒢_a`.
   - `A₁ ∩ A₂ = L` zweidimensional, `T = A₁ + A₂`: Entweder `U_v ⊆ T`, also `v ∈ T`. Oder `P₁ = P₂ = L ⊆ U_v`, also `v ∈ 𝒢_a` für ein `a ∈ L`.
3. Für `A₁ ≠ A₂` folgt aus Lemma AX und (E4): `|V_{w₁} ∩ V_{w₂}| ≤ (C_A + 32C₀³)q^{3/2} < c_K²g/2` für große `q`. Also `A₁ = A₂`.
4. Dann liegen `w₁, w₂` im selben Dreiraum. Nach (E4) gibt es höchstens `32C₀³q^{3/2}·g < c_K²g²/2` solche Paare. Widerspruch zu Schritt 1. □

## 6. Einordnung: warum die Brücke nicht über inverse Sätze läuft

**Zu den vier Punkten aus §6.4 der Gegenlese.**
- Frequenzen zu Defekten: Lemma KL.
- Robustes M1: Satz F.
- Mehrere Flachstücke: höchstens `2C₀/β` schwere Ebenen, dann Schubfach.
- `F_p` gegen `F_q`: Skalarklassen.

**Gegenmodelle zur Brücke in der gestellten Form.** Beide sind nichtnegative `E ≤ q−1` auf `F_q^5` mit Masse `Θ(q³)`. Ihr großes Spektrum hat Größe `Θ(q³)` und additive Energie `≥ c|Λ|³`. Keine Ebene trägt aber einen positiven Anteil der Masse. Dass sie von einem `W` stammen, behaupte ich nicht.
- **Bohr-Kasten** (`q` prim): `E = (q−1)·1_B` mit `B = {ia + jb + lc : 0 ≤ i,j,l < q^{2/3}}`. Das Spektrum ist ein Bohr-Kasten mal `F_q²`. Jede Ebene trifft `B` in höchstens `q^{4/3}` Punkten.
- **`F_p`-Unterraum** (`q = p²`): `B = F_p⁴ ⊆ F_q⁴`. Das Spektrum ist der `F_p`-Annullator. Jede `F_q`-Ebene trifft `B` in höchstens `q` Punkten.

Beide scheitern erst an der Skalarabgeschlossenheit: Der Skalarabschluss ihres Spektrums hat `Θ(q⁴)` Elemente, mehr als `144C₀⁴q³`. Das ist die Information, die Satz A liegen ließ.

**Literatursätze (nicht benutzt, aus dem Gedächtnis zitiert, Nummern und Konstanten ohne Gewähr).**
- **Balog–Szemerédi–Gowers** (Balog–Szemerédi 1994; Gowers, GAFA 1998; Tao–Vu, *Additive Combinatorics*, Abschnitt 2.5). Aus `E₊(A) ≥ |A|³/K` folgt `A′ ⊆ A` mit `|A′| ≥ K^{−C}|A|` und `|A′+A′| ≤ K^C|A′|`. Das passt, mit Verlust nur in `C₀`.
- **Green–Ruzsa**, *Freiman's theorem in an arbitrary abelian group*, J. London Math. Soc. 2007. Aus `|A+A| ≤ K|A|` folgt: `A` liegt in einer Nebenklassen-Progression `G + P` mit Dimension `d(K)` und Größe `≤ f(K)|A|`. Für primes `q → ∞` sind echte Progressionen zugelassen; der Bohr-Kasten zeigt, dass sie auftreten.
- **Ruzsa**, *An analog of Freiman's theorem in groups*, Astérisque 258 (1999), und **Gowers–Green–Manners–Tao**, *On a conjecture of Marton* (2023) mit dem Nachfolger für beschränkte Torsion (2024). Sie liefern Untergruppen, aber mit Konstanten in der Torsion `p`. Für `q = p` wachsend sind sie unbrauchbar; für festes `p` geben sie `F_p`-Unterräume, nicht `F_q`-Unterräume.

## 7. Bewiesen, Skizze, offen

**Bewiesen (als Vorschlag):** §1–5, gestützt auf (E1)–(E4). Jeder Schritt ist zweimal von Hand gerechnet. Die Potenzen von `q` habe ich an jeder Stelle gegen die trivialen Maxima geprüft.

**Skizze:**
- **Quantitativ.** Alle Schwellen sind polynomial in `C₀`. Daraus folgt `δ ≥ c·q^{3+ε₀}` mit absolutem `ε₀ > 0`. Meine grobe Buchhaltung gibt `q₀ ≈ C₀^{367}`, also `ε₀ ≈ 1/370`. Das ist nicht geprüft und nicht optimiert.
- **Lange Arrays** mit `W` in einer Hyperebene: vermutlich wie Nr. 71c, nicht nachgerechnet.

**Offen:**
- Jede Aussage für konkrete kleine `q`. `q₀(C₀)` ist schon für `C₀ = 2` astronomisch, die endlichen Schranken (Nr. 78a) verbessern sich nicht.
- Rang ≥ 8, voller Rang, nichtlineare Hüllen, KV-L (siehe §8).

## 8. Über Rang 7 hinaus

**Was trägt (`d = r−1` beliebig).**
- Lemma KL wörtlich, mit `q^{d−2}` statt `q⁴`.
- Lemma AX, Schritt 1: `Σ_{a^⊥} X ≤ (z + 1)·q^{d−1}(q−1)δ`.
- Massenübertrag der Kreuzung: Für jedes Flachstück `B` der Dimension `j` mit Richtung `v ∈ D` und jedes `w ∈ D` gilt `E_w((B+w)/w) ≥ |W∩B| − q^{j−1}`.

**Wo es bricht.** Die Bruchstelle ist Satz F, Schritt 1.
- Im Fenster `δ ≤ C₀q^{d−3}` hat `J_N ∩ v^⊥` nach Tschebyschow bis zu `Θ(q^{d−4})` Klassen.
- Das Verhältnis von mittlerer zu maximaler Klassenenergie ist `q^{6−d}`.
- Nur bei `d = 6` sind Klassen gesättigt. Rang 7 ist der Fall, in dem die Tschebyschow-Schranke genau auf der Sättigungsskala liegt.
- Ab Rang 8 fehlt ein Ersatz: eine skalarabgeschlossene Frequenzmenge mit `O(q²)` Klassen je Richtung, die die Energie trägt.
- Wäre Sättigung gegeben, so wären die schweren Flachstücke von Kodimension 3 in `H`. Die Quadrupelzählung müsste dann auf `(d−2)`-Tupel verallgemeinert werden. Das habe ich nicht durchgeführt.

**KV-L.** Alles benutzt `E_v ≥ 0` und `m(f) ≥ 1`. Direkt trägt nichts.

**Was ich als Nächstes versuchen würde.** Erst die Gegenlese. Dann Rang 8 mit der Frage, ob Satz O (oberer Tail) oder P2 die fehlende Sättigung erzwingt.

## Zur Gegenlese

Die Punkte sind nach Risiko geordnet.

1. **Satz F, Schritt 1–2.**
   - die Klassenzahl `≤ 145C₀⁴q²`,
   - die Schwelle `τ`,
   - `h ≥ τ/(qδ)`.

   Hier entsteht die ganze Struktur.
2. **Satz F, Schritt 3.**
   - die Schranken `q+1` und `q²+q+1` für Klassen durch einen Dreiraum bzw. eine Ebene in `F_q^5`,
   - die Masse kollinearer Quadrupel,
   - der Faktor 4.
3. **Lemma AX.**
   - die Überdeckung von `a^⊥` durch die `⟨a,w⟩^⊥`,
   - Tschebyschow im Quotienten,
   - der Fall `a ∈ D`.
4. **Satz KR.**
   - der Massenübertrag in Schritt 1,
   - die Fallunterscheidung (α)/(β), auch wenn `w ∈ U_v`.
5. **Satz Z7, Schritt 2.** Die drei Schnittfälle.
6. **Eingänge.** (E3) und (E4) im Wortlaut gegen Nr. 88; ich habe sie nur aus der Gegenlese rekonstruiert.

**Prüfsteine für exakten Code.** Die folgenden Aussagen gelten für jedes zulässige `W` in jedem Rang und lassen sich an den vorhandenen Zeugen (`q = 3`, `q = 4`, zwei Hyperebenen) prüfen:
- die Identität aus Lemma KL für alle `f`,
- `Σ_{a^⊥} X ≤ (z+1)·q^{d−1}(q−1)δ` für alle Punkte `a`,
- der Massenübertrag aus §8 für alle Flachstücke kleiner Dimension.

Ein Test im Fenster selbst ist nicht möglich: Nach Satz Z7 gibt es dort kein `W`.
