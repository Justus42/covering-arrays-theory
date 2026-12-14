# Abnahme: Aufträge A2 (M3 abschließen) und B2 (flächentreue Kopplung), ChatGPT 08.12.2026

- **Lieferungen** (unverändert): [`R3_TQ_M3_ABSCHLUSS_CHATGPT.md`](R3_TQ_M3_ABSCHLUSS_CHATGPT.md) (A2) und [`R3_TQ_FLAECHENTREU_CHATGPT.md`](R3_TQ_FLAECHENTREU_CHATGPT.md) (B2). Aufträge: [A2](auftraege/AUFTRAG_R3_TQ_M3_ABSCHLUSS.md), [B2](auftraege/AUFTRAG_R3_TQ_FLAECHENTREU.md). Beide lesen `main @ cc565a2`.
- **Prüfer:** Claude (Orchestrator), fremd zur Autorschaft.
- **Eigener Code:** [`r3r4_tq_a2b2_abnahme.py`](../../scripts/fernziel/ideen/r3r4_tq_a2b2_abnahme.py), Ausgabe [`ideen/r3r4_tq_a2b2_abnahme.txt`](ideen/r3r4_tq_a2b2_abnahme.txt), 11 s, Seed 20261208. Der Code der Lieferungen wurde nicht ausgeführt.
- **Eigener Fehler:** Im ersten Lauf meldete mein F1/F2-Test 2.880 Verstöße. Die Ursache war mein Test, der für 3-Schnitte `|S| − q²` statt `|S| − q` rechnete. Nach der Korrektur: 0 Verstöße.

## Urteil A2

| Teil | Aussage | Prüfung | Status |
|---|---|---|---|
| L1, L2 | `X_S ≤ 3k(k+1)`; `W_S ≤ (3/2) q(q+k)` | von Hand (`a_v, b_v ≤ m_v ≤ k+1`; höchstens `3s` verschiedene Kanten) | B |
| L3, L4 | Schwellenzerlegung: niedrige Knoten `≤ L(m_v − 1)`; hohe `a b ≤ h(a+b)/2`; höchstens `2s` verschiedene Hoch-niedrig-Kanten (je Zeilendreieck höchstens zwei), Hoch-hoch-Kanten `≤ C(H,2)` | Beweis Schritt für Schritt nachvollzogen. Rechnung: 5.400 Zufallsmengen (`q = 3…6`) und `q = 3` vollständig bis `k = 3` (180.018 Mengen), jede Schwelle `L`: 0 Verstöße | B |
| L5–L7 | `W_S/(qk) ≤ 2 + (33/2) q^{−1/3} + 6/q`, also `ρ_q ≥ (q/n)(1 − o(1))` und `lim ρ_q = 1` | Bereiche `k ≤ q/2`, `q/2 < k < 3q` und `k ≥ 3q` von Hand nachgerechnet. Rechnung `q = 6…60`, alle `k < 3q`: Reserve mindestens 3,3 | B |
| L10 | `Δ(q, q+2, q) ≥ (3 − o(1)) q^{q−2}` für echte Arrays | aus L7 wie R4/R7 | **B** |
| L8, L9 | endliche Formel; `q = 4…7` gleich M6 | `b'_q` selbst berechnet, gleich `(1 − q^{−2})/2` für `q = 3…7`. **Zusatz:** auch bei `q = 10…1000` (`k < 3q`) bleibt `b'_q` bei rund 1/2. Der Gewinn tritt erst bei sehr großem `q` ein (Fehlerglied `16,5 q^{−1/3}`) | B |
| A1–A4 | allgemeines Scheinkonto, sechs Achsenvertauschungen, `T > 0` über `D = n`, `r_S > 0` über `P_1 = nd − R` | Rechnung, je 9/9: rein `S_2` und rein `S_3(q)` (`T > 0`) für `q = 4…8`; gemischt Rep + `S_2` (`r_S > 0`) für `q = 5…8`. Rein Rep nicht zulässig (`F ≤ 0`), bei `q = 4` gemischt `a_* > M`; beides behauptet die Lieferung auch nicht | B |
| A5, A6 | `γ*_M3 = (1/3) liminf ρ_q`; rein für alle Minimierer, allgemein mit Hilfsprofil | Positivität und Gleichmäßigkeit gelesen. Für das Hauptergebnis genügt L7 zusammen mit dem schon abgenommenen `S_2`-Konto | B |
| `S_3(q)` | `ρ = 1 + (q−4)/(q(q+2))`, verallgemeinert den `q = 3`-Zeugen | Rechnung `q = 3…8` | B |

**Ergebnis A2: Die Methode M3 ist abgeschlossen. Es gilt `c*_M3 = 1` exakt, und die Untergrenze für echte Arrays steigt auf `(3 − o(1)) q^{q−2}`, aber nur asymptotisch.** Die Konstante 3 ist zugleich die Methodengrenze.

## Urteil B2

| Teil | Aussage | Prüfung | Status |
|---|---|---|---|
| §1 | Exakte Punktkopplung entspricht einer echten Menge; M3+ liegt dazwischen | Kettenargument von Hand | B |
| F1, F2 | 4-Schnitt-Graph: aktive Knoten haben Kanten in alle Klassen; gleiches Überschussbudget in allen vier Zerlegungen | von Hand. Rechnung an zufälligen lochfreien echten Mengen (`q = 3, n = 5`: 6 Mengen; `q = 4, n = 6`: 1 Menge), alle 4-Schnitte: 0 Verstöße | B |
| F2 speziell | reine `S_0/S_2`-Familien: `r`-reguläre L-Kanten, H-Kanten als Bijektion, gleiche Klassengrößen; ab `q ≥ 5` perfekte L-Paarung | von Hand (`2r > q`) | B |
| F3 | Produktlemma `|U| ≥ r^s` | Induktion nachvollzogen; `s = 2` vollständig für `(q,r) = (3,2), (4,2), (4,3)` | B |
| F4 | `S_2`-Konto M25–M29 für jedes `q ≥ 4` nicht flächentreu realisierbar | Rollenzahl gegen `(q−2)^{q−1}` selbst gerechnet (`q = 4…8`: 7/34/274/2916/38607 gegen 8/81/1024/15625/279936) | B |
| F5 | für `q ≥ 40` keine nichtleere reine `S_0/S_2`-Familie (Fünf-Schnitt-Paarung) | von Hand; die Schranke greift schon ab `q = 39` | B |
| §4 | R9 (`S_1`) ab `q ≥ 4` ausgeschlossen; Konto mit Muster (6) asymptotisch | Rollenzahlen selbst gerechnet. **Zusatz:** Auch das Muster-(6)-Konto scheitert schon bei `q = 4…8` (16/112/996/11208/153220 gegen `(q−1)^{q−1}`) | B |
| Teilfrage 1 allgemein | offen, ob gemischte Profile in M3+ die Quote `1/3 + O(1/q)` tragen | — | offen |

**Ergebnis B2:** Alle drei bekannten M3-Gegenbeispiele scheitern an der Fortpflanzung: Eine Rolle braucht mindestens `r^{q−1}` Schnitte. Allgemein ist M3+ offen; es gibt keine neue Schranke für echte Arrays.

## Einordnung

- **Asymptotisch** gilt jetzt `3 q^{q−2}(1 − o(1)) ≤ Δ(q, q+2, q) ≤ ≈ 3 q^{q−1}`. Mit additiven 3-Schnitten ist nichts Besseres als 3 möglich.
- **Endlich** bleibt es bei 196 / 2192 / 29973 für `q = 5, 6, 7`. Die Asymptotik von A2 kommt dort nicht an.
- **Hebel für endliche Werte (Rechnung Claude):** Wäre `ρ_q` für kleine `q` exakt bekannt, ergäbe die Formel M6 mit `γ = ρ_q/3` diese Werte:

  | `ρ_q` | `q = 4` | `q = 5` | `q = 6` | `q = 7` |
  |---|---|---|---|---|
  | 1 | `CAN ≥ 285` | `≥ 3372` | `≥ 49410` | `≥ 861155` |
  | 9/10 | 283 | 3360 | 49279 | 859366 |

  Zum Vergleich jetzt: 279 / 3321 / 48848 / 853516. Bekannt ist `ρ_3 ≤ 14/15`; bei `q = 4` hat die Suche nichts unter 1 gefunden.
- **M3+:** Die Struktur aus B2 (Fortpflanzung) und der Beweis aus A2 passen zusammen. L4 ist nur bei `S_2`-ähnlichen Schnitten scharf. Ein Stabilitätslemma der Form „`ρ(S) ≤ 1 + ε` zwingt zu zwei fast vollen partiellen Permutationen und etwa `q` Zweierflächen“ würde zusammen mit F3/F4 eine Konstante über 3 für echte Arrays liefern. Die Ordnung wäre damit noch nicht erreicht.
- **M4 (Idee C7-POLY):** Die Bedingung „B2 realisiert das `S_2`-Konto“ ist nicht eingetreten. M4 bleibt vorgemerkt.

## HANDOVER

```
HANDOVER
run: ABNAHME-TQ-A2B2 (08.12.2026)
branch: claude/tq-a2b2-abnahme-1208
result: A2: c*_M3 = 1 exakt, Δ(q,q+2,q) ≥ (3−o(1)) q^{q−2} (B, nur asymptotisch; endlich unverändert). B2: S_2-, S_1- und Muster-(6)-Konto in M3+ ausgeschlossen (B); M3+ allgemein offen
evidence: scripts/fernziel/ideen/r3r4_tq_a2b2_abnahme.py; L1–L4 an 5.400 Zufallsmengen und 180.018 Mengen (q = 3), Konten 9/9, F1/F2 an echten Mengen, Rollenzahlen q = 4…8
verified: verifiers/ unverändert (sha256sum -c 3/3, git diff main leer)
unverified: Positivität von A5 nur asymptotisch gelesen; F5 nur von Hand
deviations: eigener Testfehler im ersten Lauf (|S| − q² statt |S| − q), korrigiert und neu gerechnet
next: Vorschlag A3 (exaktes ρ_q für q = 4, 5, 6 per ILP → Böden) und B3 (Stabilität + Fortpflanzung in M3+)
```
