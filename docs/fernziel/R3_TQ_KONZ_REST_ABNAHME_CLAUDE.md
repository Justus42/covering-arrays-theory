# Abnahme: Fable KONZENTRATION und ChatGPT RESTMENGE — 09.12.2026

- **Prüfer:** Claude (Opus, Orchestrator R3/R4), Autor keiner der beiden Lieferungen.
- **Lieferungen:** [`claude/R3_TQ_KONZENTRATION_FABLE.md`](claude/R3_TQ_KONZENTRATION_FABLE.md) (Fable 5.2) mit Gegenlese [`R3_TQ_GEGENLESE_KONZENTRATION_CHATGPT.md`](R3_TQ_GEGENLESE_KONZENTRATION_CHATGPT.md) (Code, Rohausgabe); [`R3_TQ_RESTMENGE_CHATGPT.md`](R3_TQ_RESTMENGE_CHATGPT.md) (Code, Rohausgaben, Zertifikate).
- **Eigene Prüfung:** [`abnahme_restmenge_check.py`](../../scripts/fernziel/ideen/abnahme_restmenge_check.py), Ausgabe [`ideen/ABNAHME_RESTMENGE_AUSGABE.txt`](ideen/ABNAHME_RESTMENGE_AUSGABE.txt); Satz R-F (Eigenwerte, Ratio-Schranke) und die Herleitung der projektiven LP von Hand.

## 1. Fable KONZENTRATION

| Aussage | Gegenlese | Status |
|---|---|---|
| FB1 (`q = 3`) als Tangentenquadrik: 20 schwere Ebenen, `R = {p4}` (Punkte in keiner schweren Klasse), Punktsymmetrie, `ρ` Rang 4, kein Zwei-Stern | mit Code vollständig bestätigt | **B** |
| Lemma P (Profil als Formen) | richtig | **B** |
| **Satz Z:** `q ≥ 5` ungerade, (G), höchstens zwei schwere Nebenklassen je Orientierung ⇒ alle schweren Klassen sind `z₁ + U_ij`, `z₂ + U_ij`; Achsenkollisionen auf den Zentrumsachsen | alle Rangfälle richtig; „genau eines“ → „mindestens eines“ (FB1 erfüllt (b) und (c)) | **B** (Bogenausschluss: Segre; `q ≤ 9` gerechnet) |
| „(K) und (Q) sind die einzigen Abweichungen“ | außerhalb (G) nicht bewiesen | auf Rang-Ausschluss unter (G) beschränkt |
| Muster (K) | Geometrie, Profil, Kreuzung richtig; Bauanleitung `Q_C = κ` für gerades `q` falsch (Reparatur: `det X = 0`, `tr X = 1`) | **B** auf Musterebene |
| `q` gerade, `s ≥ 3` | – | Skizze / Vermutung |
| `T`-Sterne-Profil: `B′ = T[Jt² − (q²−2)t] − q²(q−1)`, `#R = q² − T(qt+1)` | richtig unter den Profilannahmen; Ü mit Cap `min(q, 2t+1)`; Komplanar-Bedingung schärfer: `h[(r−2)t + 1] ≤ q` | **B** (als notwendige Zahlenbedingung) |
| `s ≥ δ/(m*−1)` | falsch (Cap), richtig mit ungekapptem Maximum | korrigiert |
| „Entscheidung nur an der Restmenge“ | nur bedingt: zusätzlich S2 je Zentrum, Diagonalen, Kollisionen zwischen Sternen | Reduktion bedingt |

## 2. ChatGPT RESTMENGE

| Aussage | Eigene Prüfung | Status |
|---|---|---|
| **Satz R-F:** `M(Λ) ≤ ⌊q(q²−q+2)/(q+1)⌋ = q² − 2q + 3` für jede Lage mit `L = J` | Eigenwerte `q²(C(r,2) − r) + qn − J ≥ 2q − J`, Gewichte `w ≥ 0` (Achse 1, Diagonalpunkte mit Vielfachheit), Ratio-Schranke von Hand | **B** |
| Projektive Delsarte-LP mit ganzzahligen Zertifikaten | Herleitung von Hand (Mittelung über Skalare, Richtungen außerhalb `K`) | **B** (Methode) |
| `q = 9`, FC: `M = 27` | **eigener Code:** 27er-Zeuge meidet `K`; jede der 405 Richtungen außerhalb `K` liegt in höchstens einer der 13 Hyperebenen, `s = 4`, Schranke 27 | **B** |
| `q = 5`: `M = 9` (drei Lagen) | ChatGPTs erschöpfende Cliquensuche (alle Wurzeln); mein eigenes ILP findet 9 in 10 min, beweist es aber nicht (Dualschranke 14) | **B** (ChatGPT-Rechnung, nicht unabhängig bestätigt) |
| LP-Schranken `q = 7, 8, 9, 11` | Zertifikate in der Lieferung von `verify.py` nachgerechnet; nicht selbst wiederholt | Lieferung |
| Stern-Test `q = 11` | zufällige Lage: fünf Spalten komplanar, kein reiner Stern; FC: gefundenes `R` (16) passt durch keine Verschiebung | **B** für diese Zeugen |

## Einordnung

- **Stand der Frage `μ(q) = o(q)`:** Unter (G) und mit höchstens zwei Haufen je Orientierung ist `W` ein Ein- oder Zweistern (Satz Z). Für beliebig viele Haufen lassen die Bilanzen jedes `T`-Sterne-Profil zu. Entscheidend ist dann die Restmenge: `q² − T(qt+1) ≤ M(Λ)`.
- **Restmengen sind klein:** `M = 9` (`q = 5`), `M = 27` (`q = 9`, FC). Allgemein bewiesen ist nur `M ≤ q² − 2q + 3`. Gälte `M(Λ) ≤ (1−c)q²`, wäre jede Sternbauweise `δ₄ ≥ (2c − o(1))q`. Diese Frage hat Fable (RESTMENGE-SCHRANKE, läuft).
- **Endliche Musterliste (Gegenlese §4.2):** Nach Bilanz, Restmengenschranken und Komplanar-Bedingung bleiben reine Mehrsterne nur bei `q = 7` FC (`T = 2, t = 3, δ = 12`), `q = 9` FC (`T = 2, t = 4, δ = 16`) und `q = 11` FC (`δ = 10, 16, 20`). Das sind notwendige Zahlenmuster, keine Bauten. `q = 7` mit `δ₄ = 12` läge unter dem bisherigen Bestwert 22: ein konkreter, kleiner Suchfall.

## HANDOVER

```
HANDOVER
run: ABNAHME-KONZ-REST (09.12.2026)
branch: claude/abnahme-konz-rest
result: Satz Z (q >= 5 ungerade, (G), <= 2 Haufen => <= 2 Sterne) B; FB1 als Quadrik B; T-Sterne-Profil als Zahlenbedingung B; R-F (M <= q^2-2q+3) B; M = 27 bei q=9 FC B (eigener Code); M = 9 bei q=5 B (ChatGPT-Clique)
evidence: Gegenlese ChatGPT (Code); eigener Code (q=9-Zertifikat, Zeuge); Hand (R-F, LP)
verified: verifiers/ unveraendert
unverified: LP-Schranken q = 7, 8, 11 nicht selbst wiederholt; q=5-Exaktheit nur ChatGPT
deviations: keine
next: Fable RESTMENGE-SCHRANKE abholen; Suchfall q=7 FC Zweistern (T=2, t=3, delta 12) erwägen
```
