# Prüfung: Scheinkonto R9 (Methodengrenze M3) — Claude, 08.12.2026

- **Gegenstand:** [`R3_TQ_3D_REICHWEITE_CHATGPT.md`](R3_TQ_3D_REICHWEITE_CHATGPT.md) §4.3, (25)–(28), und die Folgerung (29). In der [Abnahme](R3_TQ_3D_REICHWEITE_ABNAHME_CLAUDE.md) stand R9 auf C+, weil die Konsistenz nicht nachgerechnet war.
- **Prüfer:** Claude (Orchestrator), fremd zur Autorschaft.
- **Eigener Code:** [`r3r4_tq_scheinkonto.py`](../../scripts/fernziel/ideen/r3r4_tq_scheinkonto.py), Ausgabe [`ideen/r3r4_tq_scheinkonto.txt`](ideen/r3r4_tq_scheinkonto.txt), unter 1 s, exakt (Brüche).

## Vorgehen

Das Skript baut `S_0` und `S_1` explizit in `[q]^3` (für `S_1` je Permutationsachse) und zählt alle lokalen Größen: `k`, `e`, `X_S`, `Z_S`, `T_S`, Flächentypen je Klasse, Projektionen, Doppelgeraden je Richtung, `D_S`-Histogramm und gerichtete Achsmengen der Außenpunkte. Diese Größen werden wie in (25) aggregiert: je Dreierorientierung `a_*/3` aktive Schnitte je Permutationsachse, der Rest `S_0`. Danach werden 22 Aussagen exakt geprüft, für `q = 3…8`.

## Urteil

| Prüfung | Ergebnis |
|---|---|
| `F_q = (q³−q²+6)/6`; `a_* ∈ 3ℤ`, `h_* ∈ ℤ_{≥0}`, `a_* ≤ M` | bestanden, `q = 3…8` |
| (23) für `S_1`; `S_0` neutral; `D_S ≤ 2` in beiden Profilen; R3 (9) an `S_1` | bestanden |
| je Orientierung: `Σ k = d`; Flächentypen `d/(3k_*)` Permutationen, je `d/3` Zweierflächen pro Geradenrichtung, Rest Singletons | bestanden, also identisch aus allen `q` Dreierorientierungen um eine Flächenorientierung |
| `|π_i| = B + 2d/3`, `d/3` Doppelgeraden je Richtung, gerichtetes Achspaar `qd/3 = X/J` je Orientierung | bestanden |
| (26), K4a mit `H_0 = h_*`, `G = 0`; `Σ D = qΣ|π_i| − nN`; `V_1 ≥ 0`, und zwar je Richtung gleich verteilt | bestanden |
| lokal sichtbares `D_S = 1` je Richtung = Einschränkung von (27); (28) Zeilen 1–3; (18); (24) | bestanden |

**Ergebnis: 22/22 für jedes `q = 3…8`.** Das Scheinkonto ist als additives Konto widerspruchsfrei, und zwar auch gerichtet: Die Paare und Einzelrichtungen der Außenpunkte stimmen je Orientierung überein, nicht nur die Momente. Der Quotient `(Z + G + qP_1)/(qJd)` beträgt 0,933 bei `q = 4` und 0,815 bei `q = 8` (→ 2/3). Das Verhältnis `dq²/B` beträgt 5,63 bei `q = 4` und 5,92 bei `q = 8` (→ 6).

**R9 und (29) steigen von C+ auf B, für M3 wie in §4.1 definiert.** Diese Definition verlangt Marginalkonsistenz nur in der Verteilung, nicht Fläche für Fläche.

## Was die Prüfung nicht zeigt

- **Flächentreue Kopplung (M3+)** ist offen. Gemeint ist: Jede einzelne 2-Fläche hat in allen `q` Schnitten, die sie enthalten, dasselbe Profil. Die Zählung passt; die Inzidenzen der Zweierflächen mit aktiven Schnitten sind beidseitig `2qJd/3`. Ein Zwang lässt sich aber ablesen: Eine Zweierfläche mit Geradenrichtung `x` liegt nur in aktiven Schnitten mit der Permutation auf Achse `x`. Also müssen **alle** `q` Schnitte durch sie aktiv sein. Ob das global aufgeht, ist die erste Kopplungsfrage jenseits von M3 (Auftrag B).
- Eine Aussage über echte Arrays liefert die Prüfung nicht. Das Konto ist kein Array.

## Notiz für Auftrag B (Claude, eigene Herleitung, nicht gegengelesen)

Sei `R = nd − P_1 = Σ_i (N − |π_i(A)|)` die Geradenwiederholung. K4a mit `E = G = H_0 = 0` und (18) geben `(A_q − q) R ≤ (qJ + q + 1 − qn) d − (q−1)B`. Bei `d = c q^{q−2}` folgt asymptotisch `R/(nd) ≤ (c − 2)/c`. Das Scheinkonto hat `R = nd/3` (`c = 6`, Schranke 2/3). Die echten Arrays haben nach den Anteilen `qP_1/(qJd)` der [Abnahme Konstante/Ordnung](R3_TQ_KONSTANTE_ORDNUNG_ABNAHME_CLAUDE.md) `P_1/(nd) ≈ 0,97` bei `(4,6,4)` und `≈ 1,00` bei `(5,7,5)`, also fast keine Wiederholung. Das ist ein Grund, `R` als Hebel zu prüfen.

## HANDOVER

```
HANDOVER
run: PRUEFUNG-TQ-SCHEINKONTO (08.12.2026)
branch: claude/tq-scheinkonto-auftraege-1208
result: Scheinkonto R9 additiv widerspruchsfrei (22/22, q = 3…8); M3-Grenze γ* ≤ 2/3, c ≤ 4 jetzt B
evidence: scripts/fernziel/ideen/r3r4_tq_scheinkonto.py, docs/fernziel/ideen/r3r4_tq_scheinkonto.txt
verified: verifiers/ unverändert (sha256sum -c 3/3, git diff main leer)
unverified: flächentreue Kopplung (M3+); Notiz R ≤ (c−2)/c·nd nicht gegengelesen
deviations: keine
next: Aufträge A (AUFTRAG_R3_TQ_M3_KONSTANTE.md) und B (AUFTRAG_R3_TQ_GERADEN.md) an ChatGPT
```
