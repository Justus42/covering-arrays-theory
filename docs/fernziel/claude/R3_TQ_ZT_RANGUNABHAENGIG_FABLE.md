> **Claude-Antwort**
>
> - Modell: claude-fable-5-2
> - Datum: 13.12.2026, 22:48
> - Batch: Auftrag claude:msgbatch_017NrS2wZm9h728rXbsi9Hpt, abgegeben 13.12.2026, 22:16, fertig 13.12.2026, 22:20
> - Eingelesene Dateien: speichert die Bridge nicht (siehe Abgabe-Meldung)
> - Tokens: Eingabe 181.900 · Ausgabe 18.293 (davon Denken 10.990)
> - Geschätzte Kosten (Batch, 50 % des Standardpreises, Stand 05.12.2026): ~1,09 US-$ (Eingabe 181.900 × 4 $/M, Ausgabe inkl. Denken 18.293 × 20 $/M; Preisstand 05.12.2026); Schätzung der Bridge, Anthropic liefert keine Kosten
> - Fortsetzung von: einem Batch-Auftrag (ID in der Abgabe-Meldung); Denkblöcke des Ursprungs unverändert an Anthropic zurückgegeben
> - Eingabe erwartet rund 181.883 Tokens (Ursprung: Eingabe 53.883, Ausgabe 128.000), gemeldet 181.900
> - input_transformations: keine (Anthropic hat keinen Denkblock verworfen oder durchgelassen)
> - Denkstufe: high (effort)
> - Datenregel: laut Anthropic kein Training; Batch: Eingabe und Ergebnis bis 29 Tage ab Abgabe gespeichert (markierte Inhalte bis 2 Jahre); kein ZDR
> - stop_reason: end_turn

---

# Z-T rangunabhängig: Ziel nicht erreicht – Teilergebnisse und genaue Bruchstellen

**Status:** Handrechnung, kein Code, nicht gegengelesen. Ich habe weder einen Beweis für wachsenden Rang noch ein Gegenmodell. Unten steht, was ich beweisen kann, wo es genau hängt und was ich an meinem eigenen §8 korrigieren muss.

**Kernbefunde:**
- **Voller Rang ist eine einzige Lage.** Für `r = q+1` ist `D = {e_i − e_j}` in `L = {Σx_i = 0} ⊆ F_q^{q+1}`, und `m(f)` zählt die Kollisionen von `f` auf den Koordinaten. Alle kleineren Ränge sind periodische Sonderfälle davon.
- **Korrektur zu §8.** „Nur bei `d = 6` sind Klassen gesättigt“ war zu stark. Im vollen Rang gibt es dreidimensionale Formenräume in `v^⊥`, die fast ganz in `J_7` liegen. Gesättigte Flachstücke sind also auch im hohen Rang mit der `J_N`-Bedingung verträglich.
- **Zwei Bruchstellen statt einer.** Neben der Sättigung (Satz F, Schritt 1) bricht auch E4: Lemma S gibt für Unterräume der Kodimension 2 ab `d ≥ 7` nichts mehr.
- **Neues Kriterium in jedem Rang** (Satz T): Hat `D` wenige Formen mit überdurchschnittlich vielen Kollisionen, ist das Fenster leer. Für strukturierte Lagen, auch für den vollen Rang, greift es nicht.

| Aussage | Ergebnis | vorgeschlagene Belegart | Stelle |
|---|---|---|---|
| Z-T für Rang `r(q) → ∞` oder vollen Rang | nicht erreicht, kein Gegenmodell | offen | §6 |
| Voller Rang = Lage `A_q`; `T` ist Covering Array der Stärke `q−1` mit `q+1` Spalten in einem MDS-Code | bewiesen (Umformulierung) | C | §1 |
| Alle Schritte von Z7 (E1–E4, KL, F, AX, KR) benutzen von `1_W` nur `0 ≤ E_v ≤ q−1`, Masse `δ` und `‖F‖² ≥ (1−1/q)A` | geprüft an den mitgeschickten Texten; Satz R und Lemma S nur über die Gegenlese | C | §2 |
| Satz T: im Fenster `δ ≤ C₀q^{d−3}`, `q ≥ 8C₀²`, jeder Rang: `E[m²; m ≥ (1+1/(4C₀))θ] ≥ q^{6−d}/(16C₀³)` | bewiesen | C | §3 |
| Folgerung: weniger als `q²/(9C₀³) − 1` Formen `f ≠ 0` mit `m(f) ≥ (1+1/(4C₀))θ` ⇒ kein `W` im Fenster | bewiesen | C | §3 |
| Flächenmodell im vollen Rang: Sättigung mit `J_7` verträglich; das Modell scheitert erst an der Kreuzung | Modellrechnung | C (Modell) | §4 |
| Z7-Kette in Rang `d+1` unter Sättigungshypothese: KL, KR, AX (mit Achse der Dimension `d−5`) tragen; E4 trägt nicht | Skizze | Skizze | §5 |
| Schnittreduktion: Z-T im vollen Rang folgt aus Stabilität des Problems mit `q` Koordinaten, aber nur auf derselben Skala | Skizze, kein Gewinn | Skizze | §6 |

## 1. Voller Rang als eine Lage

Für `r = q+1` ist `Λ` bijektiv. Nach Umskalieren der Koordinaten ist `ℓ = (1,…,1)`, und die 2-Flächen schneiden `L` in den Geraden `x + F_q(e_i − e_j)`. Damit gilt:

- `k = q(q+1)/2`.
- `H^* = F_q^{q+1}/⟨1⟩`.
- `m(f) = Σ_c C(n_c, 2)` mit `n_c = #{i : f_i = c}`.
- `m(f) = 1` genau für Anordnungen von `F_q` mit einem doppelten Wert.

Periodische `T` kleineren Rangs sind genau die Zylinder in dieser Lage. Ein Beweis für `A_q` wäre also Z-T für jede `F_q`-lineare Hülle.

**Operatorform von Nr. 78.** Sei `P_v` die Mittelung längs `v`. Dann hat `Σ_v P_v` bei `f` den Eigenwert `m(f) ≥ 1`. Nr. 78 ist damit eine Schranke vom Hoffman-Typ für den Cayley-Graphen mit Verbindungsmenge `∪D` (kleinster Eigenwert `≥ q − k`). Z-T verlangt, diese Schranke um einen divergierenden Faktor zu schlagen.

## 2. Was die bisherigen Werkzeuge von `W` benutzen

Ich nenne `F: H → R` eine **Pseudolösung**, wenn drei Dinge gelten:

- alle `D`-Geradensummen `E_v` liegen in `[0, q−1]`,
- `ΣF = δ`,
- `‖F‖² ≥ (1−1/q)A`.

E1–E4, KL, F, AX, KR und der Abschluss von Z7 benutzen nur diese drei Eigenschaften, dazu `m ≥ 1` und paarweise Unabhängigkeit. Die Gesamtenergie geht in E3 nur als untere Schranke ein. Geprüft habe ich das an den Fassungen in der Gegenlese; die Originaltexte von Satz R und Lemma S lagen mir nicht vor.

**Folge.** Z7 ist ein Satz über Pseudolösungen. Die Zweiwertigkeit von `1_W` geht nur über das zweite Moment ein. Zwei Beobachtungen dazu:

- Ganzzahlige `G = F + 1/q ≥ 0` (Mehrfachmengen) sind Pseudolösungen, aber nie besser als ihr Träger.
- Echte Kandidaten müssen Vorzeichen haben und sich längs jeder `D`-Geraden aufheben. Ich habe keine im Fenster konstruieren können: Untergruppen-Spektren scheitern am Schubfach `|Θ_v| ≤ q`, Kombinationen von Hyperebenen führen auf Zylinder.

Ob es Pseudolösungen im Fenster ab Rang 8 gibt, ist offen. Die Antwort würde entscheiden, ob die Fourier-Werkzeuge prinzipiell reichen.

## 3. Satz T: Kriterium über den oberen Tail von `m`

**Bezeichnungen.** `θ = 1 + (k−1)/q`. `𝔈 = Σ_f X ≥ q^d(1−1/q)A`. `𝔅 = Σ_f mX ≤ kq^{d−1}(q−1)δ`. `κ = 𝔅/𝔈`, also `1 ≤ κ ≤ kδ/A`.

**Satz T.** Sei `θ ≥ 8κ`. Dann gilt in jedem Rang

`Σ_{f: m(f) ≥ (1+1/(4κ))θ} m(f)²·X(f) ≥ θ𝔈/8`.

*Beweis.*
1. Nach der Schattenungleichung (Nr. 86, `u = 2`) ist `Σ_{f⊥v,w} X ≥ T_v/q` für `w ≠ v`. Summe über geordnete Paare: `Σ m(m−1)X ≥ ((k−1)/q)·𝔅`, also `Σ m²X ≥ θ𝔅`.
2. Sei `L = 2κ` und `𝔅_L = Σ_{m≤L} mX`. Wegen `Σ_{m>L} X ≤ 𝔅/L` ist `𝔅_L ≥ 𝔈/2 = 𝔅/(2κ)`.
3. Sei `η = 1/(4κ)`. Formen mit `m ≤ L` tragen zu `Σm²X` höchstens `L·𝔅_L` bei, Formen mit `L < m < (1+η)θ` höchstens `(1+η)θ(𝔅 − 𝔅_L)`.
4. Der Rest ist mindestens `θ𝔅 − (1+η)θ𝔅 + (θ − 2κ)·𝔅/(2κ) = 𝔅(θ/(4κ) − 1) ≥ 𝔅θ/(8κ) = θ𝔈/8`. □

**Im Fenster** `δ ≤ C₀q^{d−3}`, `q ≥ 8C₀²`:
- Es gilt `κ ≤ C₀` und `θ ≥ k/q ≥ q/C₀`, also `θ ≥ 8κ`.
- Mit `X ≤ δ²` folgt `E[m²; m ≥ (1+1/(4C₀))θ] ≥ q^{6−d}/(16C₀³)`. Dabei ist `E` das Mittel über alle `q^d` Formen.
- Die Nullform trägt nur `k²q^{−d} ≤ (9/16)q^{4−d}` bei.
- Wegen `m ≤ k` folgt: Gibt es weniger als `q²/(9C₀³) − 1` Formen `f ≠ 0` mit `m(f) ≥ (1+1/(4C₀))θ`, so existiert kein `W` im Fenster. Das gilt auch für Pseudolösungen.

**Einordnung.**
- Satz T ist eine quantitative Fassung von Satz O (Nr. 87) mit derselben Schwelle `q ≥ 8C₀²`. Den Originaltext von Satz O hatte ich nicht.
- Für Lagen mit dünnem oberen Tail schließt er das Fenster in jedem Rang. Skizze: Bei zufälligem `C` und `d ≤ c(C₀)·√q` erwarte ich keine einzige schwere Form `≠ 0`. Das ist nicht nachgerechnet.
- Für strukturierte Lagen greift er nicht. Im vollen Rang ist jede Form schwer, die auf etwa `√((1+η)q)` Koordinaten konstant ist; davon gibt es weit mehr als `q²`. Dort ist `X ≤ δ²` die falsche Schranke. Nötig wäre eine Kontrolle der Flächenüberschüsse `E_U`.

## 4. Flächenmodell im vollen Rang: Sättigung ist nicht ausgeschlossen

**Konstruktion** (voller Rang, `v = e_i − e_j`). Wähle Koordinaten `l₁, l₂ ∉ {i, j}` und eine Form `f_v` mit `f_v(i) = f_v(j)`, sonst injektiv auf den übrigen `q−1` Koordinaten. Setze `Θ_v = ⟨e_{l₁}^*, e_{l₂}^*, f_v⟩ ⊆ v^⊥`.

- Für `t ≠ 0` hat `a·e_{l₁}^* + b·e_{l₂}^* + t·f_v` höchstens 6 Kollisionen. Also liegen `q²(q−1)` der `q³` Formen in `J_7`.
- Die `q²` Formen mit `t = 0` haben `m ≥ C(q−1, 2)`. Sie tragen den Mittelwert `≈ k/q`, den die Schattenungleichung verlangt, kosten im Budget `𝔅` aber nur `O(C₀²q^{2d−2})`.
- Das zugehörige `E_v = (q−1)·1_{B_v}` ist eine Hyperebene `{f_v = b}` in einer Koordinatenfläche `Φ_v = {x_{l₁} = a₁, x_{l₂} = a₂}`. Es ist gesättigt, und `(1 − 1/q)` seiner Energie liegt auf `J_7`.

**Folge.** Das Bild „ab Rang 8 verschmiert das Spektrum zwangsläufig“ aus §8 ist falsch. Die Tschebyschow-Zählung schließt gesättigte Dreiraumklassen im hohen Rang nicht aus. Sie erzwingt sie nur nicht mehr.

**Das Modell scheitert an der Kreuzung.**
1. Eine Fläche `Φ` beherbergt höchstens `2(1 + C₀)` Richtungen, weil `|W ∩ Φ| ≤ (1 + C₀)q^{d−3}` ist.
2. Für festes `w` gibt es also `n ≥ cq²` verschiedene Flächen mit `E_w(Φ/w) ≥ q^{d−3}/2` (Massenübertrag).
3. Cauchy–Schwarz wie in KR verlangt `Σ_{Φ,Φ′} E_w(Φ ∩ Φ′) ≥ n²q^{d−3}/(4C₀)`.
4. Verfügbar sind höchstens `n²q^{d−4} + 2nq^{d−2} + nC₀q^{d−3}`: Flächen mit disjunkten Koordinatenpaaren schneiden sich in Kodimension 4, höchstens `2nq` Paare teilen eine Koordinate.
5. Für große `q` ist das ein Widerspruch.

Das ist eine Modellaussage, kein Satz über beliebige `W`.

## 5. Die Z7-Kette in Rang `d+1`: was trägt, was bricht

**Hypothese (Sat):** Zu jedem guten `v` gibt es ein affines Flachstück `B_v = x_v + U_v` der Kodimension 3 mit Überschuss `≥ βq^{d−3}` und `≥ c_Ψq²` gesättigten `J_N`-Klassen in `U_v^⊥`.

Unter (Sat) habe ich die Kette durchgegangen (Skizze, Konstanten nicht geführt):

- **KL:** wörtlich.
- **KR:**
  - Der Massenübertrag gilt wörtlich.
  - Schwere Schnitte sind Flachstücke der Dimension `d−4` in `H/w`. Zwei verschiedene tragen gemeinsam höchstens `(q−1)q^{d−5}`, also gibt es wieder höchstens `2C₀/β₂` davon.
  - Ergebnis: `A_w` mit `dim(A_w ∩ U_v) ≥ d−4`.
- **AX:** Die Achse wird ein Unterraum `Q` der Dimension `d−5`, also `Q^⊥ ≅ F_q^5`.
  - Überdeckung: `Σ_{Q^⊥} X ≤ (z+1)·q^{d−1}(q−1)δ`.
  - Tschebyschow: `|J_N ∩ Q^⊥| ≤ 4q⁶/z`.
  - Zusammen `≤ 2,01·C₀^{3/2}·q^{2d−3/2}` gegen `c·q^{2d−3}` je Richtung. Es bleiben wieder höchstens `C·q^{3/2}` gute `v` mit `U_v ⊇ Q`.
- **Abschluss:** Die drei Schnittfälle verschieben sich um `d−6` Dimensionen.

**Bruchstelle 1 (bekannt):** (Sat) selbst. Nach §4 ist sie im hohen Rang möglich, aber nicht erzwungen. Der ungesättigte Fall ist das eigentlich neue Problem: Energie auf bis zu `q^{d−4}` Klassen je Richtung mit je kleinem `Y`.

**Bruchstelle 2 (neu):** E4.
- Die Fälle „`v′ ∈ U_v + ⟨w⟩`“ und „`U_v ⊆ A₁ + A₂`“ brauchen eine Schranke für gute Richtungen in einem Unterraum der Dimension `d−2`.
- Lemma S gibt dort `q^{(d−3)/2}` effektive Richtungen. Ab `d ≥ 7` ist das mindestens `q²` und damit wertlos.
- Der Grund ist geometrisch: `C` kann mit fast allen Punkten in wenigen parallelen Flachstücken der Kodimension 2 liegen.
- Nötig wäre eine Induktion über solche konzentrierten Lagen. Im Extremfall `C` in einer Hyperebene zerfällt das Problem in `q` Kopien vom Rang `r−1` auf derselben Skala.

## 6. Offen, und was ich als Nächstes versuchen würde

**Offen:**
- Z-T für jedes `r ≥ 8`.
- Existenz von Pseudolösungen im Fenster.
- Ob im vollen Rang überhaupt `δ = o(A)` möglich ist. Eine Konstruktion unter `(1−1/q)A` habe ich nicht gefunden.

**Schnittreduktion (Skizze).**
- Jeder Schnitt `T ∩ {x_l = c}` blockiert die Lage `A_{q−1}` auf `q` Koordinaten. Dort gibt es exakte Lösungen (Hyperebenen zu bijektiven Formen).
- Wären alle Schnitte exakt solche Hyperebenen, so verklebten sich die Formen zu einer auf `q+1` Koordinaten injektiven Form. Das ist unmöglich.
- Eine robuste Fassung bräuchte Stabilität des `q`-Koordinaten-Problems bei relativem Überschuss `C₀/q²`. Dort ist die Energie außerhalb der bijektiven Formen nur durch den Anteil `≈ C₀/2` beschränkt. Das ist dieselbe Skala und kein Gewinn.

**Nächste Schritte, nach erwartetem Ertrag:**
1. **Pseudolösungen für kleine `q` entscheiden.** Das ist ein semidefinites Programm mit `S_{q+1}`-Symmetrie in der Lage `A_q` (`q = 4, 5`). Liegt sein Wert deutlich über Nr. 78, lohnt der Fourier-Weg weiter. Liegt er bei Nr. 78, braucht es eine Zutat jenseits des zweiten Moments.
2. **Ungesättigter Fall direkt in `A_q`.**
   - Die Energie von `E_v` auf bijektiven Formen ist eine quadratische Form mit Kern `κ(z)`, einer normierten Permanente von Charakterwerten.
   - Ich finde `κ = −1/(q−1)` für einen `D`-Schritt und `(2 − q·1[t₁ = −t₂])/((q−1)(q−2))` für zwei gestörte Koordinaten. Das ist nur überschlagen.
   - Wenn sich das bestätigt, heißt große Energie: `B_v` ist im Cayley-Graphen geklumpt. Das wäre mit der Kreuzung zu koppeln.
3. **Ersatz für E4** durch Induktion über Lagen, die in Kodimension 2 konzentriert sind.
4. **Gegenlese** von §3 (kurz) und §4 (Kollisionszählung, Flächenschnitte).

## Literatur (aus dem Gedächtnis, in keinem Beweis benutzt)

- **Hoffman-Schranke** (Verhältnisschranke über den kleinsten Eigenwert eines regulären Graphen; Darstellung etwa in Brouwer–Haemers, *Spectra of Graphs*). Nur zur Einordnung von Nr. 78.
- **Rédei**, *Lückenhafte Polynome über endlichen Körpern* (1970): `q` Punkte in `AG(2, q)`, `q` prim, nicht kollinear, bestimmen mindestens `(q+3)/2` Richtungen. Hinter der Bemerkung, dass ich keine Konstruktion unter `(1−1/q)A` fand: Ansätze `g = ψ(x₁) + Σα_l x_l` sind nach meiner Überschlagsrechnung nicht besser als linear. Das ist nicht ausgearbeitet.
