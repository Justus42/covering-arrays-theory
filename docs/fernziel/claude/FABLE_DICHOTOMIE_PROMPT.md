Du arbeitest an einer offenen Frage über Covering Arrays auf der Diagonale `t = q`. Die beigefügten Dateien sind die vollständige Lesebasis. Eine davon ist deine eigene frühere Arbeit (`R3_TQ_M3P_GEGENKONTO_FABLE.md`, Satz T). Erfinde keine Ergebnisse. Jede Aussage trägt einen Status: Beweis, Skizze oder Vermutung.

**Gegenstand.** Für ein echtes Array `S ⊆ [q]^n`, `n = q+2`, das jede achsenparallele 2-Fläche trifft, sei `Δ = |S| − q^q`. Echte Arrays erfüllen M3P: Größen und Projektionsmengen jeder 2-Fläche stimmen in allen Schnitten überein. Ein unter M3P bewiesenes Resultat gilt also für sie.

**Stand (in den Dateien belegt):**
- Bewiesen für echte Arrays: `Δ ≥ (3 + 10⁻⁷) q^{q−2}` für `q ≥ 2,5·10¹⁹` (D). Für mittleres `q` gibt es nur endliche Formeln nahe 3.
- J1 (`R3_TQ_J_MESSUNG_ABNAHME_CLAUDE.md`): Die Kombination aus K4a, L4 und Satz T endet bei 3. Mehr braucht die geometrische Lage der Gitter.
- J2 (`R3_TQ_ISOLIERT_CHATGPT.md`): Exakt isolierte schwere Flächen haben disjunkte Nachbarprojektionen (I2) und eine Geradenkapazität (I3). Unter reiner Isolation folgt `Δ ≥ (8 − o(1)) q^{q−2}`. Für gemischte Konten fehlt eine robuste Fassung.
- Messung (`SATZ_T_MESSUNG.md`): Die besten bekannten Arrays (`q = 4, 5`) haben keine isolierten schweren Flächen, sondern Blöcke und Schichten. Satz T lässt dort den Faktor 6 bis 8 Luft. Dein K3 sagt: Schichten kosten `Ω(q^{q−1})`.

**Aufgabe (eine).** Beweise für echte Arrays `Δ ≥ c·q^{q−2}` mit `c > 3` und expliziter, möglichst kleiner Schwelle `q₀`. Schon `c = 3,01` bei realistischem `q₀` wäre ein Fortschritt gegenüber D. Vorgeschlagener Weg ist eine Dichotomie mit Kostenverteilung:
- **Fall a:** Fast isolierte schwere Flächen bzw. billige Schnitte zahlen über eine robuste Fassung von I2/I3.
- **Fall b:** Nicht isolierte Flächen zahlen über ihre nicht-trivialen Nachbarebenen, verrechnet in K4a, in Satz T oder über die Schichtkosten aus K3.

Ein anderer Weg ist erlaubt, wenn er die Konstante liefert.

**Lieferung.**
1. Ein präzise formuliertes Lemma mit Parameter (etwa dem Isolationsanteil) und Beweis für beide Fälle.
2. Die Zusammenführung zu `c` und `q₀`, explizit, mit Vergleich zu D.
3. Gelingt das nicht: die stärkste bewiesene Teilaussage und die Lücke in einem Satz.
4. Abschluss in einem Satz: `c = …` ab `q₀ = …`, oder Lücke.

Kein Code nötig. Prüfe deine Ungleichungen aber von Hand an K2 (`Σ x_i ≡ 0` in `[q]^n`) und an den Zahlen der Messung: `q = 4`: `d = 84`; `q = 5`: `d = 1125`.
