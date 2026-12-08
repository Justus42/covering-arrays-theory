# Abnahme: Auftrag F (ChatGPT), Fable F-1 (Auftrag C unabhängig) und Fable F-2 (Gegenlese B3/D), 08.12.2026

- **Lieferungen** (unverändert):
  - [`R3_TQ_M3PLUS_KONSTANTE_CHATGPT.md`](R3_TQ_M3PLUS_KONSTANTE_CHATGPT.md) (F, Lesestand `f340a8e`).
  - [`claude/R3_TQ_ITERATION_FABLE.md`](claude/R3_TQ_ITERATION_FABLE.md): F-1, Batch `msgbatch_01Tk8wHy…` ohne Text an der Tokengrenze, Fortsetzung `msgbatch_01NTMKv9…`, Lesestand `3d620c1`.
  - [`claude/R3_TQ_KOPPLUNG_GEGENLESE_FABLE.md`](claude/R3_TQ_KOPPLUNG_GEGENLESE_FABLE.md): F-2, Batch `msgbatch_01RuYpsw…`, Lesestand `02df446`.
  - Die Fable-Texte hat die Bridge unverändert ins Repo geschrieben.
- **Kosten (Schätzung der Bridge):** F-1 etwa 1,50 + 0,80 $, F-2 etwa 1,38 $.
- **Prüfer:** Claude (Orchestrator), fremd zur Autorschaft. Fable ist dieselbe Modellfamilie wie der Prüfer. F-2 ist deshalb eine zweite, aber keine modellfremde Gegenlese.
- **Eigener Code:** [`r3r4_tq_f_fable_abnahme.py`](../../scripts/fernziel/ideen/r3r4_tq_f_fable_abnahme.py), Ausgabe [`ideen/r3r4_tq_f_fable_abnahme.txt`](ideen/r3r4_tq_f_fable_abnahme.txt), 2 s. Er nutzt `mixed_account` aus der A2/B2-Prüfung.

## Urteil F-1 (Fable): das Dreibein-Konto

| Teil | Aussage | Prüfung | Status |
|---|---|---|---|
| St1–St3 | Klasseneffizienzen `e_i ≤ 1`; Hüllkurve aus L1/L2/L4; Stufenlemma bei `2 − ε` | gelesen, Hüllkurve gegen die Zeugen plausibel | C+ |
| St4 | Dreibein `D_q` (`q = 2h+1`): `k = h−1`, drei schwere partielle Permutationen `(h,h,h)` durch einen Punkt, `T = 0`, keine Geradenwiederholung, `ρ = 3(q+1)/(2q) → 3/2` | Rechnung `q = 5…31` ungerade, exakt | B |
| N1/N2 | Konto: aktive Schnitte genau die Schnitte durch ein Zentrum eines Codes mit Hamming-Abstand ≥ 4; konkrete Flächentreue | Argument von Hand nachvollzogen. Rechnung im **vollen Würfel `[5]^7`** mit allen 125 Wörtern des erweiterten RS-Codes `[6,3,4]` plus Nullkoordinate: kein Schnitt mit zwei Zentren, alle 65.625 Flächen einheitlich | B |
| N4 | F1/F2 in 4- und 5-Schnitten | `[5]^7`: alle 4-Schnitte ohne F2-Verstoß; 5-Schnitte von Hand | B |
| N3 | Konten nach A1–A4; `F = (q³ − 2q² − 5q + 2)/4`; `d = (4 + o(1)) q^{q−2}`; Zentren passen in den Code ab `q = 13` | Rechnung `q = 13, 17, 19`, je 9/9 (acht gerichtete Masken, K4a, `V_j ≥ 0`); `d q²/B` = 4,52 / 4,35 / 4,30; `a_*`/Codegröße = 0,90 / 0,62 / 0,54; bei `q = 11` zu groß, wie angegeben | **B** |
| N5 | Kopplung der **Projektionsmengen** statt ihrer Größen schließt das Dreibein schon in einem 4-Schnitt aus | Partitionsargument (`D_{1j} ⊔ D_{1l} = [q]∖{0}` für drei Paare) von Hand | B |
| N7 | M3+ (Größenkopplung) kann höchstens `(4 + o(1)) q^{q−2}` beweisen, längs ungerader Primzahlpotenzen `q ≥ 13` | folgt aus N1–N4 | **B** |
| §2 | echte Menge mit `ρ̄ → 3 − 4/9` bei `d ~ q^{n−1}` | gelesen, nicht nachgerechnet | C |

**Vorbehalt von Fable (M3-Definition):** Die Verteilungsmarginalen sind erfüllt.
- Jedes Zentrum liegt in genau einem Schnitt je Orientierung. Alle sechs Achsenvertauschungen werden gleich oft benutzt.
- Gleichzeitige Wertpermutationen bilden den Code auf einen Code mit gleichem Abstand ab.
- Die gerichteten Masken sind in T2 exakt geprüft. Der Vorbehalt entfällt.

## Urteil F (ChatGPT)

| Teil | Aussage | Prüfung | Status |
|---|---|---|---|
| §1 | Leerwertkoeffizient `F_3 = (q³−7q²+13q+9)/9 + 2/q`; Schwelle `c_3 = 9 + 54/q + …`; `C_min = 10` | `F_3` aus den in der C-Abnahme exakt geprüften Momenten für `q = 21, 27, 33, 75, 81` bestätigt; `C_min = 10` bei `q = 75, 81` | B |
| §1 | auch mit bestem Anschlusskonto rettet die C-Architektur keine 9 Vollcluster | Algebra gelesen | C+ |
| §2–§3 | Mischkonto mit 9 Voll- und 60 kleinen Clustern: `d = (9 + 60/q) q^{q−2}` | gelesen. Eindeutigkeit des Ankers von Hand plausibel; das Konto ist nicht selbst nachgerechnet (Code der Lieferung für `q = 75, 81`). **Durch F-1 überholt** | C+ |
| §4 | L-F1: `ρ ≥ 3/2 − 3q/(2k) − 6/n`; L-F2: kritisch nur `k/q ∈ [0,9, 10/9]` für `ρ ≤ 1,1`; abgeschnittener `S_2`-Typ mit `ρ → 1,05` außerhalb der Gut-Schwelle | L-F1 aus L2 von Hand. Abgeschnittenes `S_2` gerechnet (`q = 40, 80`: `ρ = 21/20`) | B |

## Urteil F-2 (Fable, Gegenlese der Kette B3/D)

- **Ergebnis:** kein Fehler, keine Lücke, vier Unschärfen:
  - S1: Die L-Rolle wird über (2,2,2)-Flächen definiert, benutzt wird aber nur `m_F = 2`. Fable schlägt vor, sie als die eine Klasse mit mehr als `q/2` Flächen der Größe 2 zu definieren.
  - G3 und C1 nennen ihre Schwelle `q ≥ 10³⁹` nicht im Kasten.
  - D4 belegt `x` doppelt.
- **Eigener Beweis von Fable:** Das Minimum von vier Unverträglichkeiten in D7 beweist Fable ohne Code; die Rechnung der C/D-Abnahme stimmt damit überein.
- **Was Fable selbst als nicht ausgeführt nennt:** exakte Brüche, Rastermaximum D10, M2.
- **Folge:** Die Untergrenze `3 + η` für echte Arrays ist doppelt geprüft, von Hand und mit Code in den Abnahmen B3 und C/D. Die Unschärfen arbeite ich bei einer Reinschrift ein.

## Einordnung

| Kopplung | Untergrenze, die die Methode beweisen kann | Grenze der Methode (Gegenkonto) |
|---|---|---|
| M3 (keine) | genau 3 | 3 |
| M3+ (Größen `m, a, b` je Fläche) | `3 + 10⁻⁷` | **4** (Dreibein, F-1); vorher 9 (F) bzw. 20 (C) |
| Projektionsmengen je Fläche | offen | Dreibein ausgeschlossen (N5); C-/F-Konten ungeprüft |
| echte Arrays | – | Ordnung offen; Messwerte 5,25 (`q = 4`), 9 (`q = 5`) |

- Die M3+-Konstante liegt asymptotisch in `[3 + 10⁻⁷, 4]`. Diese Leiter ist fast ausgeschöpft.
- **Nächste Stufe:** die Kopplung der Projektionsmengen.
  - Echte Arrays erfüllen sie.
  - Sie verbietet das Dreibein.
  - Offen ist, ob die dichten C-Profile (`P`, `P_1`, …) sie überstehen.
- **Auftrag E** (M4, läuft) prüft das C-Konto. Das schärfere Gegenkonto ist jetzt das Dreibein; ein Folgeauftrag sollte M4 und die Projektionsmengen-Kopplung an beiden Konten prüfen.

## HANDOVER

```
HANDOVER
run: ABNAHME-TQ-F-FABLE (08.12.2026)
branch: claude/tq-f-fable-abnahme-1208
result: F-1: Dreibein-Konto, M3+-Grenze ≤ 4 q^{q−2} (B, ungerade Primzahlpotenzen ≥ 13); Projektionsmengen-Kopplung schließt es aus (B). F: C_min = 10, Mischkonto 9 (C+, überholt). F-2: Kette B3/D ohne Fehler/Lücke (4 Unschärfen)
evidence: scripts/fernziel/ideen/r3r4_tq_f_fable_abnahme.py; D_q q = 5…31; Konto q = 13/17/19 je 9/9; voller Würfel [5]^7 mit RS-Zentren: 65.625 Flächen einheitlich, F2 in allen 4-Schnitten
verified: verifiers/ unverändert (sha256sum -c 3/3, git diff main leer)
unverified: F §2–§3 (Mischkonto 9) nicht selbst nachgerechnet; F-1 §2 (echte Menge, großes d) nur gelesen
deviations: Fable-Texte direkt per Bridge ins Repo geschrieben (Ordner docs/fernziel/claude/)
next: Auftrag E (M4) abwarten; Vorschlag: Projektionsmengen-Kopplung als nächste Stufe (an C-, F- und Dreibein-Konten)
```
