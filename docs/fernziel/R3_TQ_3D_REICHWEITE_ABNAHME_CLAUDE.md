# Abnahme: Reichweite der 3-Schnitt-Methode (ChatGPT, 08.12.2026)

- **Lieferung:** [`R3_TQ_3D_REICHWEITE_CHATGPT.md`](R3_TQ_3D_REICHWEITE_CHATGPT.md), unverändert. Auftrag: [`AUFTRAG_R3_TQ_3D_REICHWEITE.md`](auftraege/AUFTRAG_R3_TQ_3D_REICHWEITE.md).
- **Prüfer:** Claude (Orchestrator), fremd zur Autorschaft.
- **Prüfrechnung, eigener Code:** [`r3r4_tq_3d.py`](../../scripts/fernziel/ideen/r3r4_tq_3d.py), Ausgabe [`ideen/r3r4_tq_3d.txt`](ideen/r3r4_tq_3d.txt) (2 s).

## Urteil

| Teil | Aussage | Prüfung | Status |
|---|---|---|---|
| R1 | `W_S = Σ a_v b_v − 3(|S| + T_S) = X_S − 3T_S = q(3k+e) − Z_S − 3T_S`; `W_S = ½ Σ |N Δ N|` | Beweis nachvollzogen; Rechnung an 9.500 Zufallsmengen (`q = 3, 4, 5`): 0 Verstöße | B |
| R2 | `W_S ≤ (q−1)|S| + ((q+1)/(q−1)) Z_S` (binäre Ebenenmarkierung) | alle drei Kantenschranken, Zählung je Zeile (höchstens zwei ungleiche Paare), beide Markierungsfälle von (7) nachgerechnet; Rechnung: 0 Verstöße | B |
| R3 | `Z_S + T̃_S + Qe ≥ β_q q k`, `β_q = 3(s − r_q)` | (10) über die Lipschitz-Schranke von `f`, (11) aus R1/R2, `L_q ≥ n/q`, Schnittpunkt der beiden Schranken (quadratische Gleichung) nachgerechnet; (10) an 9.500 Zufallsmengen geprüft | B |
| R4 | `Z + G + QE ≥ γ_q qJd` mit exakter Gewichtung `Σ_S T̃_S = qG` | `C(D,3)·3q/D = q·C(D−1,2)`; Rechnung: (14) und (13) an 9 Mengen exakt | B |
| R5 | asymptotisch `c = 2√10 − 6 ≈ 0,3246` | `γ_∞ = (4 − √10)/6`, `2/(1−γ_∞) = 2√10 − 4` | B |
| R6 | `δ_F = ((q+1)/2)((m−a)+(m−b)) + ((a−1)(q−b)+(b−1)(q−a))/2`; `Z ≥ ((q+1)²/2)(nd − P_1)` | ausmultipliziert; Wiederholungssumme `(n−1)(nd − P_1)` hergeleitet. Rechnung: (17) je Fläche und Summe an 9 Mengen exakt, (18) an 7 Mengen | B |
| R7 | endliche Schranke (20) für alle `q ≥ 3` | Einsetzen in K4a nachgerechnet; Werte für `q = 3…9` selbst berechnet | **B** |
| R8 | lokales Muster `S_1` mit `k = q−1`, `X = qk`, `Z = 2qk`, `T = 0` | Rechnung `q = 3, 4, 5` bestätigt | B |
| R9, (29) | Methodengrenze `γ*_M3 ≤ 2/3`, `c_M3 ≤ 4` für die rein additive 3-Schnitt-Methode | gelesen. Die Aussage hängt an der Definition von M3. **Nachtrag 08.12.:** Konsistenz (25)–(28) mit eigenem Code nachgerechnet, 22/22 für `q = 3…8`, auch gerichtet ([Prüfung](R3_TQ_SCHEINKONTO_PRUEFUNG_CLAUDE.md)). Offen bleibt die flächentreue Kopplung (M3+). | **B** (für M3) |

## Neue Werte (aus (20), `H_0 = 0`)

| `q` | Schranke `Δ(q, q+2, q) ≥` | bisher (B2) | `CAN ≥` | ca-tools-Boden |
|---|---|---|---|---|
| 4 | 22 | 22 | 278 | 257 |
| 5 | **190** | 170 | **3315** | 3126 |
| 6 | **2124** | 1845 | **48780** | 47952 |
| 7 | **29037** | 25095 | – | (außerhalb `t ≤ 6`) |

Die Werte bei `q = 5` und `q = 6` verbessern den Boden-Abgleich (PR #265: 3295 bzw. 48501). Sie gehören beim Neurechnen vor dem Issue in die Tabelle (als B, nicht A).

## Einordnung

- **Konstante:** von `2/29999` auf `2√10 − 6 ≈ 0,32`, gültig ab `q = 3`, ohne Zusatzannahme. Bei `q = 5, 6, 7` ist das auch endlich besser als B2.
- **Methodengrenze:** Rein additive 3-Schnitt-Argumente kommen höchstens bis `c = 4`. Die Ordnung `ω(q^{q−2})` verlangt eine Kopplung über mehrere überlappende 3-Schnitte, also gemeinsame Realisierbarkeit. Das ist eine Barriere wie Satz H, nur eine Stufe höher.
- Offen bleibt das Intervall `0,32 ≤ c* ≤ 4` für die Methode und die Ordnung für echte Arrays.

## HANDOVER

```
HANDOVER
run: ABNAHME-TQ-3D (08.12.2026)
branch: claude/tq-3d-abnahme-uebergabe-1208
result: c = 2√10 − 6 ab q = 3 (B); endlich q = 5: Δ ≥ 190, q = 6: Δ ≥ 2124 (über B2); Methodengrenze M3: c ≤ 4 (C+)
evidence: R1–R7 Zeile für Zeile; lokale Lemmata an 9.500 Zufallsmengen; globale Identitäten an 9 Mengen exakt
verified: verifiers/ unverändert (sha256sum -c 3/3, git diff main leer)
unverified: Konsistenz des Scheinkontos R9 (28) nicht nachgerechnet
deviations: keine
next: Übergabe an neuen Chat (docs/UEBERGABE_R3R4_2026-12-08.md)
```
