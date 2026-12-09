# Abnahme: SPEKTRAL-MESSUNG (Claude Code, PR #312) und KORANG-S4 (ChatGPT) — 09.12.2026

- **Prüfer:** Claude (Orchestrator), nicht Autor.
- **Prüfung:**
  - Beweis KORANG-S4 von Hand.
  - Eigener Code: [`abnahme_spektral_korang_check.py`](../../scripts/fernziel/ideen/abnahme_spektral_korang_check.py), Ausgabe [`ideen/ABNAHME_SPEKTRAL_KORANG_AUSGABE.txt`](ideen/ABNAHME_SPEKTRAL_KORANG_AUSGABE.txt).
  - Liefercode nicht ausgeführt.

## 1. SPEKTRAL-MESSUNG ([Bericht](messung/SPEKTRAL_MESSUNG.md))

| Messgröße | Lieferung | Eigene Rechnung | Status |
|---|---|---|---|
| (II) an `CA(340;4,6,4)`, `CA(4250;5,7,5)` | exakt; `Q̂/(qB²)` = 0,457 / 1,235; `D₁` = 30 / 0 | gleich (Krawtchouk, ganzzahlig) | **B** |
| Periodizität `q = 5` | `|K| = 125`, Korang `s = 4`, `|W| = 34`, `δ₄ = 9` | gleich (Stabilisator direkt bestimmt) | **B** |
| Periodizität `q = 4` | `K` trivial | nicht nachgerechnet | Lieferung |

**Abweichung:** Gewicht `C(−1,2) = 1` bei `τ = 0` statt `0`. Das ist richtig, denn `C(m,2)` ist als Polynom gemeint. Mein Auftrag war hier falsch; mit seiner Festlegung verfehlt (II) genau um `a_{q+2}`. **(II)** bleibt eine Identität, die an zehn Mengen exakt nachgerechnet ist; als Beweis ist sie noch eine Skizze (MacWilliams).

## 2. KORANG-S4 ([Lieferung](R3_TQ_KORANG_S4_CHATGPT.md), SHA-256 `4893c64f3fd8d58b…`)

| Teil | Aussage | Prüfung | Status |
|---|---|---|---|
| Reduktion | `S = Λ^{-1}(W)` ist genau dann echt, wenn `W + ⟨λ_i, λ_j⟩ = V` für alle `i < j`; `d = q^{q+2−s}·δ_s` | von Hand | **B** |
| `s = 3` | `δ₃ ≥ 1` (Bush), für Bögen `δ₃ ≥ q − 1` (Jamison); für allgemeine `Λ` ist `δ₃ ≥ q − 1` **falsch** | Gegenbeispiele `q = 3` (`|W| = 4`), `q = 4` (`|W| = 6`) mit eigenem Code bestätigt | **B** |
| `s = 4` | `q²(q−1) ≤ (q+1)δ₄ + J·δ₄(δ₄+1)`, also `δ₄ ≥ (√2 − o(1))√q` und `d ≥ q^{q−3/2}/3` | von Hand: `|D_i| ≥ q³`, Summe `Σ(h−1) ≥ 2q³`, `h − 1 ≤ C(h,2)` außerhalb `W`, je Nebenklasse `a_F b_F − m_F ≤ m_F(m_F−1)`, `Σ m_F(m_F−1) ≤ δ(δ+1)` | **B** |
| `s ≤ 2` | trivial teuer | von Hand | **B** |
| B2 | Folgerung `ω` richtig, die Umdeutung zu `δ₄ ≥ cq` nicht belegt | von Hand | übernommen |
| Abgrenzung RG | andere Klasse | gleich | **B** |

**Urteil:** Der Beweis ist richtig, kurz und sauber. **Satz K4: Periodische echte Mengen mit Korang `s ≤ 4` haben `d ≥ (√2 − o(1))·q^{q−3/2}`.** Er steht als B in THEOREMS; geprüft hat eine andere Modellfamilie (Claude).

## 3. Zusammen gelesen

- **Das beste bekannte Array für `q = 5` liegt genau in dieser Klasse:** periodisch, Korang 4, `δ₄ = 9`. Satz K4 verlangt dort nur `δ₄ ≥ 2`.
- Zwischen der unteren Schranke `√(2q)` und dem bekannten Wert `9 ≈ 1,8q` liegt eine Lücke.
- Für die Untergrenze heißt das: Diese Bauklasse kann `O(q^{q−2})` nicht erreichen.
- Für die Obergrenze heißt das umgekehrt: **Wäre das wahre Minimum von `δ₄` nur `O(√q)`, gäbe es Arrays mit `d = O(q^{q−3/2})`.** Das wäre weit unter unseren `O(q^{q−1})`.
- Schon bei `q = 5` hieße `δ₄ ≤ 8`, dass `N = 3125 + 125·δ₄ ≤ 4125 < 4250`. Das wäre ein neuer Tabellenwert.
- Das Minimum ist ein kleines ganzzahliges Programm über `W ⊆ F_q^4`: `q⁴` Variablen, `J·q²` Nebenklassen-Bedingungen, bei `q = 5` 625 Variablen und 525 Bedingungen.

## HANDOVER

```
HANDOVER
run: ABNAHME-SPEKTRAL-KORANG (09.12.2026)
branch: claude/abnahme-spektral-korang-1209 (auf PR #312)
result: SPEKTRAL B ((II) exakt, 4250 periodisch Korang 4, |W| 34, delta4 9); KORANG-S4 B: Satz K4 delta4 >= (sqrt2 - o(1)) sqrt q, d >= q^{q-3/2}/3; Jamison fuer allgemeine Lambda falsch
evidence: Handpruefung; eigener Code (Stabilisator, (II), Gegenbeispiele, Schranke)
verified: verifiers/ unveraendert
unverified: (II) nur gerechnet; q = 4 Periodizitaet nicht nachgerechnet
deviations: keine
next: Rechenauftrag KORANG4-SUCHE (min delta4 per ILP, q = 4, 5, 7, 8, 9; bei q = 5 Rekordchance unter 4250)
```
