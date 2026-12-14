# Abnahme: Aufträge A (M3-Konstante) und B (Geradenwiederholung), ChatGPT 08.12.2026

- **Lieferungen** (unverändert): [`R3_TQ_M3_KONSTANTE_CHATGPT.md`](R3_TQ_M3_KONSTANTE_CHATGPT.md) (A) und [`R3_TQ_GERADEN_CHATGPT.md`](R3_TQ_GERADEN_CHATGPT.md) (B). Aufträge: [A](auftraege/AUFTRAG_R3_TQ_M3_KONSTANTE.md), [B](auftraege/AUFTRAG_R3_TQ_GERADEN.md). Beide lesen `main @ fd5f4d2`.
- **Prüfer:** Claude (Orchestrator), fremd zur Autorschaft.
- **Eigener Code:** [`r3r4_tq_m3_abnahme.py`](../../scripts/fernziel/ideen/r3r4_tq_m3_abnahme.py), Ausgabe [`ideen/r3r4_tq_m3_abnahme.txt`](ideen/r3r4_tq_m3_abnahme.txt), 60 s, Seed 20261208. Der Code von ChatGPT wurde nicht ausgeführt.

## Urteil A

| Teil | Aussage | Prüfung | Status |
|---|---|---|---|
| M1 | `W_S ≤ h|S| + C_q Z_S` mit `h = min(Q, k + max e_i)` | Beweis nachvollzogen. Grad ≤ `m_F ≤ k + e_i + 1`, also im Mischfall `|B| − 1 ≤ h`. Bei `k < (q−1)/2` gibt es gar keine hohen Knoten. Rechnung: 7.500 Zufallsmengen (`q = 3, 4, 5`), 0 Verstöße | B |
| M2a, M2b, M2 | `ρ_q ≥ b_q = (1 − q^{−2})/2` | Fallunterscheidung `k ≤ Q` (`h = k`) und `k ≥ Q` nachgerechnet; beide Äste treffen sich bei `r = s` mit Wert `s(2−s)/2`. Rechnung: Zufallsmengen mit `e = 0` (5.130) und `q = 3` vollständig bis `k = 4`, 0 Verstöße | B |
| M3a, M3b | Zeuge `S_2`: `k = q−2`, `e = 0`, `X = 2qk`, `Z = qk`, `T = 0`, `D_S ≤ 2`, Projektionen injektiv | Ebenenzählung von Hand; Rechnung `q = 3…8` exakt | B |
| M4–M6 | `Z + G ≥ ((q²−1)/(6q²)) qJd`; endliche Formel (M6); asymptotisch `Δ ≥ (12/5 − o(1)) q^{q−2}` | Summation wie R4, Einsetzen wie R7. Werte `q = 3…7` selbst berechnet, gleich der Tabelle | **B** |
| M25–M29 | Scheinkonto mit `S_2`: Quote `1/3 + 2/(q+1)`, `d ~ 3q^{q−2}`, also `γ*_M3 ≤ 1/3`, `c*_M3 ≤ 1` | Rechnung `q = 3…8`, je 11/11: Ganzzahligkeit, `V_j ≥ 0`, Momente, K4a, alle 8 gerichteten Achsmengen je Dreierorientierung, Häufigkeit je globaler Richtungsmenge ganzzahlig | **B** (für M3 wie §4.1) |

## Urteil B

| Teil | Aussage | Prüfung | Status |
|---|---|---|---|
| G1, G2 | Notiz `R/(nd) ≤ 1 − 2/c + o(1)`, sogar mit `H_0, G` | Umformung von K4a und (18) nachgerechnet; die Notiz ist korrekt | B |
| G3 | lokal `Z_S ≥ (q+1) r_S` | aus (17); Rechnung: 0 Verstöße an allen Zufallsmengen | B |
| G4, G5 | Muster (6): `r_S = 0`, `X = (q+4)Q`, `Z = (2q−4)Q`, `T = Q` | Rechnung `q = 3…8` exakt | B |
| G6–G14 | Scheinkonto in M3(0) mit Dreifachanschlüssen auf `d` Außenpunkten mit `D = n`; Quote → 2/3 | Rechnung `q = 3…8`, je 11/11 (wie oben, mit `V_n = d`, `U_3 = C(n,3) d`) | B (für M3) |
| Antwort | Teilfrage 1: **Nein**; Seltenheit wiederholter Geraden reicht in M3 nicht | bestätigt, und schärfer durch A: `S_2` hat ebenfalls `r_S = 0`, also `γ*_{M3(0)} ≤ 1/3` | B |

## Eigener Zusatzbefund (Rechnung, nicht aus den Lieferungen)

| `q` | Methode | kleinster lokaler Quotient `(Z_S + (3q/n) T_S)/(qk)`, `e = 0` |
|---|---|---|
| 3 | vollständig, `k ≤ 4` | `k = 1`: 1; **`k = 2`: 14/15** (`T = 2`); `k = 3`: 1; `k = 4`: 7/5 |
| 4 | Zufallsabstieg 30 × 2.500 | 1 (`k = 2`, `T = 1`) |
| 5 | Zufallsabstieg 12 × 2.500 | 6/5, über `S_2`; die Suche ist dort also schwach |

Also `ρ_3 ≤ 14/15 < 1`. Der Zeuge hat `T > 0`. Nach dem Mechanismus aus B (Dreifachanschlüsse auf Außenpunkte mit `D = n` legen) trägt auch er vermutlich ein Scheinkonto. Ob `ρ_q` asymptotisch unter 1 fällt, ist offen.

## Einordnung

- **Neue Werte (B):** `Δ(q, q+2, q) ≥ (12/5 − o(1)) q^{q−2}`, endlich `q = 4, 5, 6, 7`: 23 / 196 / 2192 / 29973. Daraus `CAN(4,6,4) ≥ 279`, `CAN(5,7,5) ≥ 3321`, `CAN(6,8,6) ≥ 48848`. Das ersetzt R7 (190 / 2124) im Boden-Abgleich vor dem Issue.
- **Methodenintervall (B):** `1/6 ≤ γ*_M3 ≤ 1/3`, also `2/5 ≤ c*_M3 ≤ 1`. Was M3 beweisen kann, liegt zwischen `2,4` und `3 q^{q−2}`. Die frühere Obergrenze 4 ist überholt.
- **Struktur (Skizze Claude, C):** M3 ist asymptotisch genau das lokale Problem: `γ*_M3 = ρ_∞/3`. Die untere Seite folgt aus der Definition, weil die Summe über `k` linear ist. Die obere Seite gilt, weil jeder lokale Zeuge mit `e = 0` ein Scheinkonto trägt. Das ist für `S_1`, `S_2` und Muster (6) bewiesen, allgemein nicht. Mit `ρ_∞ ∈ [1/2, 1]` bleibt nur dieses lokale Optimierungsproblem.
- **Ordnung:** Die Ordnung `ω(q^{q−2})` ist mit M3 ausgeschlossen, auch mit wiederholungsfreien Schnitten. Sie verlangt Kopplung über Schnitte hinweg. Der nächste Prüfstein ist, ob das Scheinkonto mit `S_2` flächentreu realisierbar ist (M3+).

## HANDOVER

```
HANDOVER
run: ABNAHME-TQ-M3-GERADEN (08.12.2026)
branch: claude/tq-m3-geraden-abnahme-1208
result: A: Δ(q,q+2,q) ≥ (12/5−o(1))q^{q−2}, q = 5/6/7: 196/2192/29973 (B); 2/5 ≤ c*_M3 ≤ 1 (B). B: Nein, Geradenseltenheit reicht in M3 nicht (B). Zusatz: ρ_3 ≤ 14/15
evidence: scripts/fernziel/ideen/r3r4_tq_m3_abnahme.py; 7.500 Zufallsmengen, q = 3 vollständig k ≤ 4, Scheinkonten q = 3…8 je 11/11
verified: verifiers/ unverändert (sha256sum -c 3/3, git diff main leer)
unverified: γ*_M3 = ρ_∞/3 allgemein (Skizze); Suche bei q = 4, 5 nicht vollständig
deviations: Code der Lieferungen nicht ausgeführt, eigener Code statt dessen
next: Vorschlag an Justus: A2 (ρ_∞ bestimmen, M3 schließen) und/oder B2 (M3+ gegen S_2-Konto)
```
