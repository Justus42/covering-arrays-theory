# Gegenlese R1-PAARMINIMAL-ZEUGE (`docs/fernziel/R1_PAARMINIMAL_ZEUGE_GEGENLESE_CLAUDE.md`)

**Stand:** 06.12.2026, Claude (Opus), Prüfer; Entwickler ChatGPT. Bezug: [`R1_PAARMINIMAL_ZEUGE.md`](R1_PAARMINIMAL_ZEUGE.md). Kein Neuheitsanspruch.

| Teil | Urteil | Belegart |
|---|---|---|
| PZ1 Einzelzeilenersetzung stets zusammenlegbar (unmittelbarer Bestand) | trägt: jede Zelle außer `(J, r|_J)` hat einen alten Zeugen, `r` deckt den Rest. | B |
| PZ2 Grundbestand, Schnitte, fehlende Paare | trägt: ohne `D` OA Index 1; im Schnitt `w = u+α`; `(B,E_x)`, `(C,E_x)` bijektiv; Determinante `(x−y)(xy−1)`; fehlend genau `(B,C)` außerhalb `B−C = α` und die `ℓ = (q−3)/2` inversen Paare (je `s²` mit `X ≠ 0`, `s` mit `X = 0`). | B |
| §2.2/2.3 Gruppen, Überdeckung, `d = q(R+H) = (7/6+o(1))q³` | trägt: Reparaturbijektionen, zyklische Verteilung (≥ 3 private `X_j` je H-Wort), `(B,C)`-Zuordnung braucht `q−1 ≤ H ≤ R`. Alle `q+2` Spalten belegt. | B |
| PZ4a/b Zufallswahl | trägt: Fall „Nullstelle auf X“ deterministisch; sonst `p_s ≥ e^{−4}` (für `s ≥ 4`), bedingte Unabhängigkeit über `l`, Vereinigung `q³ℓ(1−e^{−4})^{ℓ−1} + q⁴R s^{−ℓ} → 0`; Nullpolynom über `(D, B, X_j)`. Gilt erst für sehr große `q`. | B |
| §2.5 PM1 für alle neun Paartypen | trägt, einzeln nachgeprüft. | B |
| PZ5 `Σm² ≥ C(ℓ,3)(qH−1)²`, Quotient `≥ 1/392 − o(1)` | trägt (`ℓ/k → 1/2`, `H/(R+H) → 1/7`). | B |
| §4 Rechnung `q = 5…13`, Fusion `q = 7` | nicht neu ausgeführt. | Rechnung (fremd) |

## Einordnung

- **Globales (G) und `Z'_θ` sind auch für paarminimale Arrays unbedingt falsch** (B). Die Zeugen haben aber `d ≍ q³`, also rund `2,17·q³` Zeilen, weit weg von allen vernünftigen Arrays.
- **Präzisierung der Probe (Claude, methodisch):** „Global“ ist zu stark, „Kleinregime“ ist tautologisch. Der sinnvolle Prüfbereich ist der, in dem es **echte** Arrays gibt: `d ≤ C₁ q²` (Fusion `≈ 3q²`, Tabellenarrays `q ≤ 13`: `d/q² ≈ 1,6…5,3`). Eine Streuungsschranke (G) für paarminimale Arrays mit `d ≤ C₁ q²` wäre nicht tautologisch (die Klasse ist nicht leer), würde die R1-Untergrenze liefern (das Kleinregime liegt darin) und wird vom PZ-Bau nicht berührt.
- **Daten (fremd):** Alle Tabellenarrays `q = 5…13` sind schon paarminimal; `μ ≤ 23875/6279 ≈ 3,8`, `μ/(d/q) ≤ 3/14`. Kein Hinweis gegen (G) im Bereich `d = O(q²)`.
- **Offen (D):** (G) für paarminimale Arrays mit `d = O(q²)`; ein konzentrierter paarminimaler Zeuge in diesem Bereich; kardinalitätsoptimale Arrays; G6.
