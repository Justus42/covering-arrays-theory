# Abnahme: KATALOG-BILLIG (Claude Code, PR #285), 08.12.2026

- **Prüfer:** Claude (Orchestrator), fremd zur Autorschaft.
- **Prüfung:**
  - R4, R5 und die Kanonisierung von Hand.
  - Unabhängige Zweitaufzählung bei `q = 5` mit dem eigenen Aufzähler `rho_unabh.c` aus der Abnahme A3. Er nutzt weder R3b noch R4/R5 und verwendet eine andere Bahnnormalform. Lauf bei Schwelle `13/10`, `k ≤ 6` abgeschlossen, `k = 7` abgebrochen. Ausgabe: [`rho_unabh_q5_schwelle1310.txt`](../ideen/rho_unabh_q5_schwelle1310.txt).
  - Bei `q = 4` Abgleich mit den eigenen Läufen aus der Abnahme A3 bei Schwelle `3/2`.

## Urteil

| Teil | Aussage | Prüfung | Status |
|---|---|---|---|
| R4 | `r_S ≥ Σ_v (2m_v − a_v − b_v) + (|S| − |U|)` als notwendige Bedingung aus (I) | von Hand. Es gilt sogar Gleichheit: `L_x = |U|`, `L_y = Σ b_v`, `L_z = Σ a_v`. Beide Summanden sind `≥ 0` und monoton beim Hinzufügen von Ebenen. Die Schranke aus (I) ist mit `V_1, V_3 ≥ 0` richtig | **B** |
| R5 | Abbruch, wenn die restlichen Singletons leere `y`/`z`-Ebenen nicht mehr treffen können | von Hand: Jede Singleton-Ebene liefert genau einen `y`- und einen `z`-Wert | B |
| Kanonisierung | Maximum über `(σ, π_x, π_y)` der absteigend sortierten Masken der dritten Achse | von Hand: Das Sortieren ersetzt die Permutation der dritten Achse. Die Form ist klasseninvariant und liegt in der Bahn | B |
| `q = 4`, `ρ < 3/2`: 110 Klassen | Minima je `k`: `1, 1, 5/4, 6/5, 17/12` (`k = 2…6`), keine Mengen ab `k = 7` | Rohzählung ohne Reduktion (`k ≤ 6`, Lieferung). Eigene Abnahme-A3-Läufe: dieselben Minima, keine Funde für `k = 7…10` (Ausgabe `k = 11` damals verloren) | **B** (`k ≤ 10` zweifach) |
| `q = 5`, `ρ < 13/10`: 28 Klassen | Minima je `k`: `6/5` (2), `1` (3), `36/35` (4), `223/175` (5), keine bei 6, `9/7` (7) | eigener Lauf `k ≤ 7`: siehe Tabelle unten | B (`k ≤ 6` unabhängig), `k ≥ 7` B− (nur Reduktionen) |
| Kernfrage | billige Klassen ohne Zweier/Pin: `q = 4`: `ρ = 1` (`S₂'`), `17/12`; `q = 5`: `6/5` (2×), `43/35`, `134/105` | an der CSV nachgesehen: Das Profil ist jeweils eine schwere Ebene je Richtung (`[3/3/3]` bzw. `[4/4/3]`, bei `43/35` zwei Ebenen in zwei Richtungen), sonst Singletons. Das ist der lokale Kern des Dreibeins | B (Lesart) |
| Nebenbefund | `S₂(5)` ist bei `q = 5` der einzige Minimierer bis auf Symmetrie | folgt aus dem Katalog; für die Zählung ist R3b nötig | B− |

### Unabhängige Zweitaufzählung `q = 5`, `ρ < 13/10` (`rho_unabh`, ohne R3b/R4/R5)

| `k` | Minimum je `k` (Lieferung) | Minimum je `k` (eigen) |
|---|---|---|
| 2 | `6/5` | `84/70 = 6/5` |
| 3 | `1` | `105/105 = 1` |
| 4 | `36/35` | `144/140 = 36/35` |
| 5 | `223/175` | `223/175` |
| 6 | keine | keine |
| 7 | `9/7` | nicht abgeschlossen (nach rund 25 min abgebrochen) |

`k = 7…11` stützt sich weiter nur auf die Reduktionen der Lieferung, darunter R3b (C+, empirisch gestützt).

## Bewertung

Der Katalog ist sauber gerechnet und ehrlich eingeordnet. Der wichtigste Befund für die Theorie: **Billige Schnitte kommen ohne Zweierflächen und Pins aus.** Ihre Bausteine sind schwere Flächen kleiner Größe, eine je Richtung, mit Singletons drumherum. Das ist genau der Rest, den Satz T (Fable) noch offen lässt. Ein Stabilitätsbeweis über das Muster H2 allein reicht deshalb nicht. Nötig ist ein Argument für isolierte schwere Flächen, also eine Verallgemeinerung von N5 (Auftrag J2).

```
HANDOVER
run: ABNAHME-KATALOG-BILLIG (08.12.2026)
branch: claude/katalog-abnahme-1208 (auf PR #285)
result: Katalog abgenommen; R4/R5/Kanonisierung von Hand B; q = 4 Minima je k zweifach (k <= 10); q = 5 Minima je k unabhaengig bestaetigt bis k = 6; Kernbefund: billige Klassen ohne Zweier/Pin = isolierte schwere Flaechen (Dreibein-Kern)
evidence: docs/fernziel/ideen/rho_unabh_q5_schwelle1310.txt (k <= 6); Handpruefung
verified: verifiers/ unveraendert (sha256sum -c 3/3, git diff main leer)
unverified: q = 5 k = 7..11 nur ueber Reduktionen (R3b C+); Klassenzahlen q = 5 nicht unabhaengig (rho_unabh ohne Kanonisierung)
deviations: keine
next: Auftraege J1 (Satz T + K4a, Konstante) und J2 (isolierte schwere Flaechen) an ChatGPT
```
