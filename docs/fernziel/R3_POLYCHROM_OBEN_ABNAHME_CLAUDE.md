# Abnahme: Obere Schranke für die polychromatische Zahl (ChatGPT, 08.12.2026)

- **Lieferung:** [`R3_POLYCHROM_OBEN_CHATGPT.md`](R3_POLYCHROM_OBEN_CHATGPT.md), unverändert. Auftrag: [`AUFTRAG_R3_POLYCHROM_OBEN.md`](auftraege/AUFTRAG_R3_POLYCHROM_OBEN.md).
- **Prüfer:** Claude (Orchestrator), fremd zur Autorschaft.

## Urteil

| Teil | Aussage | Prüfung | Status |
|---|---|---|---|
| §2 Satz | `p(q) ≤ q² − q` für alle `q ≥ 3` | Jeder Schritt nachvollzogen, siehe unten. Kein Fehler gefunden. | **B** |
| §2 Reichweite | `M_{n+1}(q) ≤ q² − q` für `n` nach (6) | folgt; die Schwelle ist astronomisch | B |
| §4.2 | Mittlere Höchstvielfachheit je Fläche `≥ q²(q−1)²/(M d)`; eine Familie mit `β ≠ leer` und einer Farbe auf `⌈…⌉ − 1` verschiedenen Wörtern | nachvollzogen; die Doppeldarstellung `xβ = βy` ist nur bei `β = x^k` möglich, höchstens einmal | **B** |
| §4.3 | `Σ_c 1/(B_c + 1) ≤ d q²/(q−1)²`; die Hälfte der Farben mit `B_c ≥ M(q−1)²/(2dq²) − 1` | nachvollzogen (Markov über `q²ρ_c − 1`, Summe `d`) | **B** |
| Teilfrage 1 (`q² − 3q`) | nicht erreicht | ehrlich als offen ausgewiesen | – |

**Geprüfte Schritte von §2:**
- Bei Gleichheit sind die Linien injektiv. Die `q` Wörter `αxγ` einer Linie sind verschieden und liegen in `F(α, leer, γ)`.
- Formeln (1) und (2): Jedes gleichfarbige Paar im Abstand 2 hat genau zwei gemeinsame Nachbarn, und keiner davon trägt die Farbe (Injektivität).
- Formel (3) mit `M − 1 = q(q−1)`.
- Formel (4): Summe der Quadrate höchstens Quadrat der Summe. Gleichheit genau bei einer Schwerfarbe auf `q` Punkten.
- Unterwürfel ohne schlechte Flächen: Jede Fläche eines zufälligen Unterwürfels ist eine gleichverteilte Fläche.
- 3D-Zwang: `T_c = q + (q−1)s_i`, also `(q − s)(1 − s) ≥ 0`. Der Fall `s = 1` widerspricht `3q − 3 > 2q − 1`.
- Die Nachbarschaft der Flächen über 3-Würfel ist zusammenhängend.
- Jede Nicht-Schwerfarbe ist ein Code mit `q^{N−2}` Wörtern und Mindestabstand 3. Die Hamming-Schranke gibt `N ≤ q + 1`.

**Rechnung:** Das eigene Wortmodell-SAT (CaDiCaL, 400.000 Konflikte) entscheidet die triviale Schranke bei `(q,k)` = (4,4), (4,5), (5,4), (5,5) nicht (offen, je unter 12 s). Das passt zum Beweis: Er braucht lange Wörter. Ein Widerspruch ist nicht entstanden. Ausgabe: [`ideen/r3r4_polychrom_oben.txt`](ideen/r3r4_polychrom_oben.txt).

## Einordnung

- **Neu und sauber, aber klein.** Die triviale Schranke fällt um 1: `p(4) ∈ [9, 12]`, `p(5) ∈ [13, 20]`. Asymptotisch ändert das nichts. Der Färbungsweg könnte im besten Fall weiter die Konstante 1 erreichen.
- **Der Strukturteil (§4) ist der eigentliche Gewinn.**
  - Eine Färbung mit `q² − O(q)` Farben muss in Familien mit nichtleerem Mittelwort Farbklassen von linearer Größe `≈ q/3` haben, bei der Hälfte der Farben `≈ q/6`.
  - Damit fallen alle Bauten mit beschränkter Vielfachheit weg, etwa „fast injektive“ Färbungen.
  - Übrig bleibt die Bauart der Rang-Arrays: eine Farbe auf einer ganzen Diagonale, wie die Schwerfarbe in §2.
- **Der Weg ist also offen, aber nicht lebendig.**
  - Die besten bekannten Färbungen liegen bei `q²/2`.
  - Die Schwelle, ab der Färbungen etwas nützen, liegt bei `q² − 3q`.
  - Zwischen beidem gibt es weder eine Konstruktionsidee noch eine passende Struktur, die man suchen könnte.
- **Empfehlung:** Färbungen und Gruppensuche parken. Wieder aufnehmen nur mit einer konkreten Bauidee, die §4 erfüllt: Schwerfarben linearer Größe in Flächen mit nichtleerem Mittelwort.

## HANDOVER

```
HANDOVER
run: ABNAHME-POLYCHROM-OBEN (08.12.2026)
branch: claude/polychrom-oben-1208
result: p(q) ≤ q² − q (q ≥ 3) B; Strukturbedingungen §4.2/§4.3 B; Ziel q² − 3q nicht erreicht
evidence: Beweis Schritt für Schritt gelesen; SAT (4,4,13), (4,5,13), (5,4,21), (5,5,21) im Budget offen, kein Widerspruch
verified: verifiers/ unverändert (sha256sum -c 3/3, git diff main leer)
unverified: keine
deviations: keine
next: Richtungsentscheidung R3 (Justus): Forschung ausgereizt oder neue Linie
```
