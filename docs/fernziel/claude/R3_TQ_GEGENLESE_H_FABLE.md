> **Claude-Antwort**
>
> - Modell: claude-fable-5-2
> - Datum: 11.12.2026, 14:16
> - Batch: Auftrag claude:msgbatch_01RyJVpaWV91XtLk78BLieE7, abgegeben 11.12.2026, 13:58, fertig 11.12.2026, 14:03
> - Eingelesene Dateien: speichert die Bridge nicht (siehe Abgabe-Meldung)
> - Tokens: Eingabe 103.004 · Ausgabe 33.648 (davon Denken 28.663)
> - Geschätzte Kosten (Batch, 50 % des Standardpreises, Stand 05.12.2026): ~1,08 US-$ (Eingabe 103.004 × 4 $/M, Ausgabe inkl. Denken 33.648 × 20 $/M; Preisstand 05.12.2026); Schätzung der Bridge, Anthropic liefert keine Kosten
> - Denkstufe: high (effort)
> - Datenregel: laut Anthropic kein Training; Batch: Eingabe und Ergebnis bis 29 Tage ab Abgabe gespeichert (markierte Inhalte bis 2 Jahre); kein ZDR
> - stop_reason: end_turn

---

# Gegenlese Satz H (Randfälle), §1.5, H-R, §3.1

**Gesamturteil:** Kein Schritt ist falsch, die Abbruchregel greift nicht. Alles ist Handrechnung in einem Durchgang, ohne Code; nicht voll Nachgerechnetes ist als „Skizze“ markiert.

| Teilfrage | Urteil | vorgeschlagene Belegart | Stelle |
|---|---|---|---|
| 1 Randfälle Satz H | richtig, keine Voraussetzung fehlt; „mindestens `q+1` Spalten außerhalb `H`“ ist notwendig (Gegenbeispiel mit `q` Spalten unten) | B (bleibt) | §1.1–1.4 |
| 2 lange Arrays | richtig; neu für Nicht-Kegel und für Rang ≥ 5. Der Schubfachschritt steht für Rang 4 schon im Bau Korang 4, §1.6 (7). Auf Kegeln ist (7) stärker. Nicht in FA/K4′, kein Widerspruch. | B | §1.5 |
| 3 H-R (a)–(d) | richtig; (d) gilt asymptotisch, ab `q ≥ q₀(C, C₀)`. Die Kurzform in Nr. 63 braucht den Zusatz `u = O(A/q)`. | B | §2 |
| 4 Zufallskonstruktion | richtig, Vereinigungsschranke trägt ab `q ≥ 11`. Belegt eine Grenze der Methode (reine Belegungszahlen), nur für `d = q`. | B (Existenzaussage) | §3.1 |

## 1. Randfälle Satz H

- **Abhängige Paare.** Ist `dim span(λ_i,λ_j) ≤ 1`, so braucht `W + span = V` mindestens `q^{r−1} = qA` Punkte. Wegen `W ⊆ H` ist dann `W = H` und `δ = (q−1)A`, oder der Fall ist leer. Die Ungleichung gilt, weil `qδ² − (q−2)δ` für `δ ≥ 1` wächst.
- **Verschiedenheit der `c_i`.** `c_i = c_j` genau bei proportionalen Spalten, also stimmt die Behauptung. Sie wird für die Belegungsschranke nicht einmal gebraucht: Das Schubfach läuft über `q+1` Indizes. Bei `c_i = c_j` ist die Niveaumenge eine Vereinigung von noch mehr Nebenklassen, die alle getroffen werden.
- **Affin statt linear.** Liegt `W ⊆ h₀ + H`, so erfüllt `W − h₀ ⊆ H` dieselbe Paarebenenbedingung. „Außerhalb `H`“ meint dabei den Richtungsraum; das sollte im Registertext stehen.
- **`q+1` Spalten außerhalb.** Die Bedingung ist notwendig. Gegenbeispiel mit `q` Spalten außerhalb, Rang 3: `λ_t = v + t·w` (`t ∈ F_q`) und `λ₀ ∈ H ∖ F_q w`, dazu `W = F_q(w + λ₀)`. `W` trifft in `H` jede `w`-Gerade und jede `λ₀`-Gerade genau einmal. Also `δ = 0`, und H wäre verletzt.
- **Übrige Voraussetzungen.** `r ≥ 3`, Surjektivität und `T ≠ ∅` sind genannt und werden benutzt. `ℓ` muss `F_q`-linear sein; in §1.4 steht das, in der Kurzform Nr. 61 („`L` additiv“) fehlt es. Die Z/4-Hülle ist nicht erfasst.
- **Zwei Falsifikationstests am Bestand, beide bestanden.**
  - Für Rang 3 gibt H in der Hyperebenenklasse `δ₃ ≥ 2`: bei `q = 3` `|W| ≥ 5`, bei `q = 4` `|W| ≥ 6` (dort gibt Jamison sogar 7).
  - Die globalen Minima aus KORANG-S4 sind 4 und 6. Beide Zeugen enthalten `0, e₁, e₂, e₃` und spannen den ganzen Raum auf, liegen also in keiner affinen Ebene.
- **Kleinigkeit.** In der Schrankenliste des Codes sind `(q,r) = (3,6)` und im kurzen Fall `(3,5)`, `(4,6)` leere Fälle, weil `r ≤ q+1` bzw. `q+2` gelten muss.

## 2. §1.5, lange Arrays

**Übertragung.** Zwei unabhängige Spalten in `H` gäben `W + U_ij ⊆ H ≠ V`. Also liegt höchstens eine Spalte in `H`, und mindestens `q+1` liegen außerhalb. Abhängige Paare und Nullspalten laufen wie in Teilfrage 1. Mit `A = q^{s−2}` und `d = δ·q^{q+2−s}` ist `d/(B/q²) = δ·q^{4−s}`, dasselbe Verhältnis wie im kurzen Fall.

**Abgleich mit dem Bestand.**

- **Bau Korang 4 (Rédei):** verträglich. `W(T_f)` liegt in `H`, alle Spalten liegen außerhalb, und `(q−1)√q ≥ q` für `q ≥ 4`.
  - Probe am Baer-Kegel, `q = r²`: Ebenen durch 0 tragen `1 + (q−1) = q` oder `1 + (q−1)(r+1)` Punkte. Ebenen nicht durch 0 tragen `q` oder `q + r`.
  - Das Minimum ist genau `A/q = q`. Die Belegungsbedingung ist dort also scharf, obwohl `δ₄ ≫ q`.
- **Kegelschranke (7):** Ihr Beweis benutzt dasselbe Schubfach („Quotient der Schicht modulo `D` hat nur `q` Klassen“). Dieser Kernschritt ist für Rang 4 also nicht neu, was die Lieferung selbst einräumt. Neu sind die Varianzidentität, der Verzicht auf Skalarinvarianz und beliebiger Rang. Auf Kegeln ist (7) mit `(q−1)⌈√q⌉` stärker als H mit `q`; H ist dort weder Spezialfall noch Verschärfung.
- **FA/FA⁺:** andere Voraussetzung (Lage der Spalten, nicht Lage von `W`). `δ₄ ≥ q` stimmt nur zufällig überein; keine der Aussagen folgt aus der anderen.
- **K4/K4′:** allgemein `√(2q)`, in der Hyperebenenklasse jetzt `q`. Die Aussage „von √q auf q“ stimmt.
- **Satz Ü:** In der Hyperebenenklasse ist `δ₄ = o(q)` ausgeschlossen. Das schließt die im Bau §1.6 offen gelassene Möglichkeit „nichtskalarinvariante Menge in einer Hyperebene“.
- **Satz U:** Beide Sätze dieses Namens im Register handeln von anderen Objekten; kein Berührungspunkt.

**Prüfbare Vorhersage, nicht geprüft (Skizze):** Bei `q = 3` verbietet H in der Hyperebenenklasse `|W| = 11`. Gegenrechnung: Die Summe der Abweichungsquadrate ist höchstens `13·8/3 = 104/3`, exakt aber `176/3`. Der Zeuge FB1 (`δ₄ = 2`) muss also `F_3⁴` affin aufspannen. FB1 liegt nicht in der Lesebasis; die Prüfung ist ein Einzeiler.

## 3. H-R

- **(a) stimmt.** `g_f(v + c_i) = f(c_i) − β_f = 0`, also `U_ij ⊆ ker g_f`. Jedes Niveau hat `q^d` Punkte und zerfällt in `q^{d−2} = A/q` Nebenklassen von `U_ij`, die alle getroffen werden. `m_{f,a} = Σ_z |U_z ∩ {f = a + β_f z}|` stimmt.
- **(b) stimmt.** Für jede der `M` Klassen `[f]` gilt `m_{f,a} ≥ A/q` und `Σ_a m_{f,a} = N`. Daraus folgt `Σ_a (m − N/q)² ≤ (1−1/q)δ²` und in Summe `(A − 1/q)δ²`. (1) wird nur auf diese `M` Richtungen von `V` angewandt, und das genügt. Auch hier braucht man keine Unabhängigkeit der Paare.
- **(c) stimmt.**
  - Die zentrierten Vektoren addieren sich zum Gesamtvektor, weil `Σ u_z = N`.
  - Die Verschiebung permutiert `a` je `[f]`. Also ist `‖x_z‖² = A·u_z − u_z²/q` nach (2), gültig für jede Teilmenge von `H`, auch die leere.
  - Dreiecksungleichung und Cauchy–Schwarz (`Σ √u_z ≤ √(ℓu)`) sind korrekt. Für `u = 0` ergibt Quadrieren genau H.
  - Im Fenster: `N₀(1 − N₀/(qA)) ≥ A(1 − C/q)(1 − 1/q − δ/(qA))`, und `δ/√A` ist `O(1/q)` bei `r = 4` bzw. `O(q^{−1/2})` bei `r = 5`. Daraus folgt `ℓu ≥ (1−o(1))A`.
  - Die Folgerungen `u ≥ (1−o(1))A/q` und `ℓ ≥ (1−o(1))q/C` stimmen. Der Fall `W ⊆ v + H` (`N₀ = 0`, `ℓ = 1`) ist verträglich.
- **(d) stimmt asymptotisch.** `ℓu ≤ (q−1)CA/q < CA`, und für festes `C < 1` liegt das ab `q₀(C, C₀)` unter `(1−o(1))A`.
  - Lesart: In Rang 4/5 hat jedes periodische `T` im Fenster mindestens `(1−o(1))·b/q` Punkte außerhalb jeder zulässigen linearen Hülle.
  - KV-L, Bedingung 3, erlaubt `C₁·b/q` mit `C₁ = 7C₀`. H-R erledigt also nur `C₁ < 1` oder `o(q)` Schichten, wie die Lieferung selbst sagt.

**Präzisierungen (keine Fehler):**
1. Nr. 63 in der Abnahme („müssen über Ω(q) Schichten verteilt sein“) gilt nur bei `u = O(A/q)`. Allgemein gilt `ℓu ≥ (1−o(1))A`.
2. Die Geltungsgrenze braucht `L = Λ⁻¹(H)`, also `ker Λ ⊆ ker ℓ`. Das folgt aus KV-L, Bedingung 3: Andernfalls läge nur der Anteil `1/q` von `T` in `L`, also `|T∖L| ≥ (1−1/q)·b > C₁b/q` für `q > C₁ + 1`.
3. Die Ausreißerläufe im Code betreffen nur `q = 4` (Charakteristik 2), `δ ≥ 31`, und sind weit von bindend. Das Vorzeichen von `β_f z` in ungerader Charakteristik ist damit nicht getestet. Der Beweis hängt nicht daran.

## 4. §3.1, Zufallskonstruktion

- **Erwartungswerte stimmen:** `qA·p = A + A/q³` und `A·p = A/q + A/q⁴`.
- **Chernoff stimmt.** Mit `μ = (A/q)(1 + q⁻³)` und `ε = q⁻³/(1 + q⁻³)` ist die Unterschreitung höchstens `exp(−ε²μ/2) = exp(−A/(2q⁷(1 + q⁻³)))`.
- **Vereinigung stimmt.** Es gibt höchstens `2q^q` affine Hyperebenen. Bei `q = 11` steht `ln ≈ 26,5` gegen `≈ 665`; bei `q = 9` reicht es nicht. „Für große `q`“ heißt also `q ≥ 11`.
- **Oberer Schwanz stimmt:** höchstens `exp(−A/(3q⁶(1 + q⁻³)))`.
- **Verträglich mit H:** `δ ≤ 2A/q³` liegt weit über `√A`.

**Was belegt ist:** Die Implikation „alle affinen Hyperebenen von `H` tragen `≥ A/q` Punkte ⇒ `δ = ω(A/q²)`“ ist bei `d = q` falsch. Jeder Beweis, der wie H nur diese Belegungszahlen benutzt, kann im vollen Rang Z-T nicht liefern.

**Was nicht belegt ist:**
- Die Zufallsmenge blockiert die Richtungsgeraden nicht und ist kein Gegenmodell zu Z-T. Die Lieferung sagt das selbst.
- Die feinere Information aus dem Schubfach bleibt unberührt: `W ∩ {f = a}` trifft jede der `A/q` `D`-Geraden.
- Zwischenränge sind in der Lieferung nicht behandelt. Skizze, nicht ausgeführt: Dieselbe Rechnung scheint bei festem Rang ab `r ≥ 8` zu greifen; `r = 6, 7` entscheidet das Zufallsmodell nicht.
