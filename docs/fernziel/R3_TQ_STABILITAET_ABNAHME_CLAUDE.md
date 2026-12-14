# Abnahme: Auftrag B3 (Stabilität und gewichtete Fortpflanzung), ChatGPT 08.12.2026

- **Lieferung** (unverändert): [`R3_TQ_STABILITAET_CHATGPT.md`](R3_TQ_STABILITAET_CHATGPT.md). Auftrag: [B3](auftraege/AUFTRAG_R3_TQ_STABILITAET.md). Lesestand `main @ d22f0c5`.
- **Prüfer:** Claude (Orchestrator), fremd zur Autorschaft.
- **Eigener Code:** [`r3r4_tq_b3_abnahme.py`](../../scripts/fernziel/ideen/r3r4_tq_b3_abnahme.py), Ausgabe [`ideen/r3r4_tq_b3_abnahme.txt`](ideen/r3r4_tq_b3_abnahme.txt), 17 s, Seed 20261208. Der Code der Lieferung wurde nicht ausgeführt.
- **Grenze der Rechnung:** Die Schwellen von S1 (`u ≤ 10⁻⁶`, also `q ≳ 10³⁰`) sind an Rechnern unerreichbar. Geprüft wurden deshalb die schwellenfreien Zwischenungleichungen, die Konstantenarithmetik und die Struktur bekannter Zeugen, diese qualitativ mit `τ = 1/4`. Der Rest ist Handprüfung.

## Urteil

| Teil | Aussage | Prüfung | Status |
|---|---|---|---|
| S2 | `ρ ≤ 1+ε` ⇒ `(1−2u)q ≤ k ≤ (1+2u)q` | Identität `W = (3−ρ)qk − 6T/n` (Rechnung exakt), dann L1/L2 für `q/2 ≤ k ≤ 4q`, L4 mit `L = ⌈q^{2/3}⌉`. Fallunterscheidung `k ≥ q` und `k < q` von Hand | B |
| S3 | genau zwei starke Ebenen (beide Grade `≥ (1−τ)q`) in verschiedenen Klassen; Restüberschuss je H-Klasse `≤ (τ+3u)q` | `D ≤ 2(q+k) + H(H−1)` und `P ≥ X − 3Lk` an 3.850 Zufallsmengen und `q = 3` vollständig (180.018) für jedes `L`: 0 Verstöße. Defizitsumme `qD/2 − P ≤ 8uq²`, Monotonie von `ab/(a+b)`, Gradsummen gegen 2 bzw. 3 starke Knoten von Hand | B |
| S4 | dritte Klasse: `≥ (1−8τ)q` Flächen mit `(m,a,b) = (2,2,2)`; `3T ≤ uqk` | Vielfachheitsschranke `m − a + 1` an Zufallsmengen geprüft; Zählung über `I` und `Σ(m−1) = k` von Hand. Qualitativ an `S_2`, `S_3(q)` bei `q = 16, 32, 64`: zwei starke Knoten in zwei Klassen, `q−2` bzw. `q−1` (2,2,2)-Flächen | B |
| G1 | zuverlässiger 4-Schnitt: `g_i ≥ 0,99q` in allen Klassen, `0,99q² ≤ K ≤ 1,001q²` | Kantenbilanz: Kanten der Größe 2 zu schlechten Endpunkten `≤ b_j`, weil jede Zweierfläche eine Einheit von `Σ(m−1) = k` verbraucht; zu guten `≤ g_{ij} g_j`. Zahlen exakt geprüft | B |
| G2 | robuste L-Paarung der vier Achsen | Dreiteilung der Endpunkte (schlecht / gut mit H-Richtung, höchstens `δq` Zweierflächen / gut mit L-Richtung) vollständig und disjunkt; Gegenrichtung mit `g_{ji} > q/2` | B |
| G3 | `K_5 > 0` ⇒ `b_5 > 10⁻⁶ K_5` | Budgetgleichheit im 5-Schnitt (F2-Kette); Zerlegung über `R_x × R_y`; `K_5 ≥ 0,95q³`, `|R_x| ≥ 0,93q` exakt nachgerechnet | B |
| G4 | fünf robuste Paarungen sind unvereinbar | Vereinigungsschranke `0,55 < 1`; L-Rolle intrinsisch (S1.4), also in beiden 4-Schnitten dieselbe; Paarungsargument wie F5 | B |
| G5 | schlechter Überschussanteil `≥ κ = 10⁻⁷` | Mehrfachzählung `C(n−3,2)`, `C(n,3) C(n−3,2) = 10 C(n,5)` geprüft | B |
| C1, C2 | `γ ≥ 1/3 + 10⁻¹⁸/3 − e_q/3`; `Δ(q, q+2, q) ≥ (3 + 10⁻¹⁸) q^{q−2}` für `q ≥ 10⁶³` | Mittelwert `ρ̄ ≥ 1 + κε − e_q`, Summation wie A2 §1.4, K4a, Normierung. Alle Konstanten exakt geprüft: 24/24 | **B** |

**Ergebnis: Für echte Arrays gilt `liminf Δ(q, q+2, q)/q^{q−2} > 3`.** Die Flächen-Kopplung (M3+) bricht damit die Grenze der 3-Schnitt-Methode, und das ohne Annahme über `d`. Der Gewinn ist rein qualitativ: `η = 10⁻¹⁸`, Schwelle `q ≥ 10⁶³`. Endliche Tabellenwerte ändern sich nicht.

## Einordnung

- **Stand der Diagonale:** `(3 + η − o(1)) q^{q−2} ≤ Δ(q, q+2, q) ≤ ≈ 3 q^{q−1}`. Die Lücke ist weiter ein Faktor der Ordnung `q`.
- **Methodisch:** Die Kette lautet: lokales Minimum 1 (A2), Stabilität (S1) und gewichtete Fünf-Schnitt-Obstruktion (G1–G5). Jeder 5-Schnitt muss einen festen Anteil seines Überschusses aus Schnitten tragen, die nicht fast minimal sind.
- **Für ein Manuskript:** Der qualitative Satz „Kopplung schlägt die additive Methodengrenze“ ist der Kern. Konstante und Schwelle sind absichtlich grob. Eine Optimierung wäre nötig, bevor man sie nennt.
- **Grenze des Arguments:** G5 liefert einen festen Anteil schlechter Schnitte, aber nur `ρ > 1 + ε` für sie. Für die Ordnung bräuchte man `ρ̄ → 3`. Dazu müsste die Obstruktion iterieren: Nicht nur fast-minimale, sondern alle Schnitte mit `ρ ≤ 3 − ε` müssten verboten sein. Das zeigt B3 nicht.

## HANDOVER

```
HANDOVER
run: ABNAHME-TQ-B3 (08.12.2026)
branch: claude/tq-b3-abnahme-1208
result: Stabilitätslemma (B); gewichtete Fünf-Schnitt-Obstruktion (B); Δ(q,q+2,q) ≥ (3 + 10^-18) q^{q−2} für q ≥ 10^63, also liminf Δ/q^{q−2} > 3 für echte Arrays (B)
evidence: scripts/fernziel/ideen/r3r4_tq_b3_abnahme.py; schwellenfreie Zwischenungleichungen an 3.850 Zufallsmengen + 180.018 Mengen (q = 3); Konstanten 24/24; Struktur S_2/S_3(q) qualitativ
verified: verifiers/ unverändert (sha256sum -c 3/3, git diff main leer)
unverified: Schwellenbereich (q ≥ 10^39) nur von Hand; Struktur bei kleinem q nur qualitativ (τ = 1/4)
deviations: erster Strukturtest mit Schwellen-τ war bei q ≤ 64 sinnlos (τ > 1), ersetzt
next: A3 (ρ_q exakt, Claude Code) abwarten; Entscheidung Justus: Konstante optimieren, Ordnung über iterierte Obstruktion, oder Bestandsaufnahme fürs Manuskript
```
