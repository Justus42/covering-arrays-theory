# Abnahme: Aufträge C (Iteration, Ordnung) und D (Konstante optimieren), ChatGPT 08.12.2026

- **Lieferungen** (unverändert): [`R3_TQ_ITERATION_CHATGPT.md`](R3_TQ_ITERATION_CHATGPT.md) (C) und [`R3_TQ_KONSTANTE_OPT_CHATGPT.md`](R3_TQ_KONSTANTE_OPT_CHATGPT.md) (D). Aufträge: [C](auftraege/AUFTRAG_R3_TQ_ITERATION.md), [D](auftraege/AUFTRAG_R3_TQ_KONSTANTE_OPT.md). Beide lesen `main @ 3d620c1`.
- **Prüfer:** Claude (Orchestrator), fremd zur Autorschaft.
- **Eigener Code:** [`r3r4_tq_cd_abnahme.py`](../../scripts/fernziel/ideen/r3r4_tq_cd_abnahme.py), Ausgabe [`ideen/r3r4_tq_cd_abnahme.txt`](ideen/r3r4_tq_cd_abnahme.txt), 8 s, Seed 20261208. Die Profile und das Konto aus C sind nach dem Text neu implementiert; der beigelegte Code wurde nicht ausgeführt.
- **Parallel:** Fable bearbeitet Auftrag C unabhängig (Batch `claude:msgbatch_01Tk8wHyXdP4u8Q85HKmniWc`). Die Antwort wird gesondert abgenommen.

## Urteil C

| Teil | Aussage | Prüfung | Status |
|---|---|---|---|
| §1 | grobe Regime-Einteilung für `ρ ≤ 5/2`; Fortpflanzung reiner `S_1`/(6)-Familien | gelesen; nur notwendige Bedingungen, keine Klassifikation | C+ |
| §2 | Profil `P` (`q = 3r`, `r` ungerade): `k = q²`, jede Ebene `(q+1, 2r, 2r)` mit gleicher Gradfolge (`r+1`/`r−1`/`r`), `T_P = 2q³/9 − q² − q`, `ρ(P) → 7/3` | Rechnung `q = 9, 15, 21, 27`, exakt | B |
| §2.1–§2.3 | `P_1(s)` (`k = q`, `T = r−1`), Profil 2.2 (`k = 1`, `T = 0`), `P_3` (`k = 1`, `T = 1`); lochfrei, Geraden höchstens 2 | Rechnung für alle `s`, `q = 9…27` | B |
| §3 | konkrete Flächenkopplung: Jede 2-Fläche (Typen OO, OA, AA, inaktiv) hat in allen `q` Schnitten durch sie dieselben `(m, a, b)`, mit Achsenzuordnung | von Hand je Flächentyp alle erweiternden Schnitttypen durchgegangen (OO: `P` und Anker von `P_1`; OA: gewöhnliche Ebenen von `P_1(s+u)` und Sonderebenen von 2.2; AA: Ebene `x = t` in 2.2 und Anker von `P_3`). Rechnung: Kennzahlen jedes Profils gegen die Flächentabelle | B |
| §3.1 | F1/F2 in jedem 4- und 5-Schnitt | folgt aus der Partition der Hilfsmenge `M`; von Hand | B |
| §4 | M3-Marginalen und gerichtetes Richtungsmengenkonto | Rechnung `q = 21, 27, 33`, je 16/16: Geradenüberschüsse `L_O`, `L_A` gleich über alle Typen, Paar- und Tripelmomente typübergreifend gleich und gleich (C1), Einzelmomente, `v` ganz und `≥ 0`, alle 8 gerichteten Masken je Typ, K4a, `Z ≥ (q+1)²R/2`, `Σ_S Z_S = qZ` | B |
| §5 | `ρ̄ → 7/3`, `d = 20 q^{q−2}`; Antwort Nein | Rechnung: `ρ̄` = 2,382 / 2,370 / 2,362 bei `q = 21 / 27 / 33`; globale Quote 0,869 / 0,851 / 0,839, fallend gegen 7/9 | **B** |

**Ergebnis C: Nein. Die Flächen-Kopplung M3+ beweist die Ordnung nicht.**
- Es gibt ein M3+-Konto mit `d = 20 q^{q−2}`, entlang `q = 3r` mit ungeradem `r ≥ 7`.
- In diesem Konto haben die Flächenkennzahlen konkret übereinstimmende Werte, nicht nur in der Verteilung.
- Das Konto ist keine echte Menge. Die lokalen Belegungen sind verschieden, nur ihre Kennzahlen stimmen überein.

## Urteil D

| Teil | Aussage | Prüfung | Status |
|---|---|---|---|
| D1, D2 | Kantenlemma mit Defizitverrechnung schwacher Hoch-hoch-Kanten | Beweis nachvollzogen (Grenze `2k/L < (k/L²)(a+b)`, Defizit schwacher Knoten `≥ c h (a+b)`). Rechnung: 1.650 Zufallsmengen (`q = 3…6`) und Zeugen bei `q = 16…48`, beide Parameterwahlen: 0 Verstöße | B |
| D3 | `ρ(S) ≥ 1 − 10/√q − 250/q` für `q ≥ 24` | Fallrechnung `k ≥ q` (`r ≤ 14`, `≤ 202/q`) und `k < q` (`r ≤ 5`, `≤ 82/q`) von Hand; Zeugen gerechnet | B |
| D4 | lineare Stabilität (`δ = O(u)` statt `O(√u)`) | Schritt für Schritt von Hand (D4a, Gradsummen, `(3q/8)(d_a + d_b)`, Rollenverluste `5u`/`8u`) | B |
| D5, D6 | parametrisierte Paarung; Mittelung über die fünf Viererorientierungen (Faktor 2, `Σ z_i z_j ≤ 10 z̄²`) | von Hand; Konstanten bei der gewählten Parameterwahl exakt gerechnet (`A = 0,964`, `B = 1,010`, `p = 0,939`) | B |
| D7 | mindestens vier Unverträglichkeiten in jedem Tupel aus fünf Paarungen | vollständige Aufzählung aller 243 Tupel (Verteilung 4/5/7/8/10 wie angegeben); Zuordnung Unverträglichkeit → fehlgeschlagene gerichtete Bedingung von Hand | B |
| D8–D10 | `Δ ≥ (3 + 10⁻⁷) q^{q−2}` für `q ≥ 2,5·10¹⁹` (oder `8·10⁻⁸` ab `6,4·10¹⁷`); endliche Formel schlägt M6 ab `q = 1215` | Margen exakt; `q = 1215` als erstes `q` und strikte Verbesserung der ganzzahligen Schranke dort selbst gerechnet | **B** |
| §4 | diese Kette kann `η` nicht über etwa `1,4·10⁻⁵` bringen | Arithmetik geprüft; gilt nur für diese Kette | C+ |

**Ergebnis D:** `η` wächst um elf Größenordnungen, die Schwelle sinkt von `10⁶³` auf `2,5·10¹⁹`. Der lokale Fehler fällt von `q^{−1/3}` auf `q^{−1/2}`, und die Stabilität wird linear. Ab `q = 1215` gibt es eine echte endliche Verbesserung. Tabellenzellen (`q ≤ 6`) bleiben davon unberührt.

## Einordnung

- **Methodenleiter auf der Diagonale:**

  | Methode | Kopplung | erreichbar |
  |---|---|---|
  | M3 | keine | Konstante genau 3 |
  | M3+ | Kennzahlen je 2-Fläche | über 3 (B3/D); nicht die Ordnung, kein M3+-Beweis über `20 q^{q−2}` (C) |
  | echte Mengen | exakte Punktmengen | Ordnung offen |

- **Was die Ordnung braucht:** Kopplung über die Kennzahlen hinaus. In Frage kommen konkrete Geraden oder Punkte in mehreren Schnitten, oder lokale Realisierbarkeit in höheren Schnitten.
- **Auslöser für M4 eingetreten:** Laut ANSAETZE (C7-POLY) war M4 vorgemerkt für den Fall, dass M3+ nicht trägt. Die naheliegende Prüffrage lautet: Lassen sich die Profile `P`, `P_1`, 2.2 und `P_3` des Gegenkontos in 4-Schnitten gemeinsam als echte lochfreie Mengen realisieren?
- **Messdaten zum Vergleich:** Das Gegenkonto hat `d/q^{q−2} = 20`; die Tabellen-Arrays haben 5,25 (`q = 4`) und 9 (`q = 5`). Mit kleinerem `C` (Positivität verlangt grob `C > 9`) ließe sich die M3+-Grenze vermutlich auf etwa `9 q^{q−2}` senken. Das ist eine Skizze, nicht geprüft.

## HANDOVER

```
HANDOVER
run: ABNAHME-TQ-CD (08.12.2026)
branch: claude/tq-cd-abnahme-1208
result: C: M3+-Gegenkonto mit d = 20 q^{q−2}, ρ̄ → 7/3 (B) — Flächen-Kopplung trägt die Ordnung nicht. D: Δ ≥ (3 + 10^-7) q^{q−2} für q ≥ 2,5·10^19 (B); lokale Schranke ρ ≥ 1 − 10/√q − 250/q (q ≥ 24); M6 geschlagen ab q = 1215
evidence: scripts/fernziel/ideen/r3r4_tq_cd_abnahme.py; C-Profile q = 9…27 und Konto q = 21/27/33 je 16/16 (eigene Implementierung); D1 an 1.650 Mengen + Zeugen; 243 Paarungstupel; Konstanten exakt
verified: verifiers/ unverändert (sha256sum -c 3/3, git diff main leer)
unverified: C §1 (Regime) nur gelesen; D-Kettengrenze gilt nur für diese Kette
deviations: keine
next: Fable F-1 (Auftrag C unabhängig) abnehmen; F-2 (Gegenlese) Umfang mit Justus klären; M4-Prüffrage formulieren
```
