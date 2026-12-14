# Übergabe R3/R4 (`docs/UEBERGABE_R3R4_2026-12-13.md`)

Stand: 13.12.2026. Übertragen von Claude Code nach [`fernziel/AUFTRAG_CLAUDECODE_REGISTER_12-13.md`](fernziel/auftraege/AUFTRAG_CLAUDECODE_REGISTER_12-13.md). Reine Übertragung aus den Quellen, keine eigenen mathematischen Urteile.

- Nachfolger von [`UEBERGABE_R3R4_2026-12-11b.md`](UEBERGABE_R3R4_2026-12-11b.md). Dessen §0 gilt weiter (hier in §0 wiederholt und ergänzt), ebenso die dort genannten §0 der Übergaben vom 08.12., 09.12., 10.12. und 11.12. §1 Spiegelstrich „Offene Skizze Nr. 58“ und §2 vom 11.12. sind überholt (Nr. 58 leer, Nr. 60; Einpflegen Nr. 23–98 erledigt).
- Alle Urteile Nr. 58, 60–98: [`fernziel/R3_TQ_ZT_ABNAHME_CLAUDE.md`](fernziel/R3_TQ_ZT_ABNAHME_CLAUDE.md) mit Nachtrag 1–12. Register: [`THEOREMS.md`](THEOREMS.md) §4, [`ANSAETZE.md`](ANSAETZE.md) `TQ-ZT`, [`fernziel/FERNZIEL.md`](fernziel/FERNZIEL.md) „Stabilitätssatz“.

## 0. Arbeitsregeln

Aus 11b übernommen:
- **Aufträge über Abstands- oder Momentgrößen nur nach Minimalitätsprüfung.** Vor jedem Auftrag fragen: Ist das Ziel für nichtminimale Mengen schon falsch?
- **Fable:** `ask_claude` mit `prompt_file` + `files` + `ref` = Commit-SHA, Batch, effort high, `max_output_tokens` 128000; Abholen mit `batch_job` und `save_to` nach `docs/fernziel/claude/`.
- **ChatGPT-Aufträge** liegen als `AUFTRAG_CHATGPT_*.md` auf dem Arbeitsbranch; Justus gibt einen Ein-Satz-Prompt weiter (Branch + Datei + „Code und unveränderte Rohausgabe“).

Neu ab 13.12.:
- **Fable-Aufträge offen stellen:** Ziel und Stand nennen, den Weg Fable überlassen (so gestellt seit Nachtrag 9).
- **Gegenlese über Kreuz:** ChatGPT liest Fable gegen und umgekehrt.
- **Fable-Fortsetzung bei Tokengrenze nur nach Freigabe** durch Justus (Erstläufe ohne Text bei Tokengrenze: Nachtrag 7 und 9).
- **Aufträge als kopierbare Blöcke** abgeben.

## 1. Kurzstand Z-T

Fernziel: Stabilitätssatz für lateinische Hyperwürfel. Jede Teilmenge `T` eines lateinischen Hyperwürfels `L ⊆ [q]^{q+1}`, die alle 2-Flächen trifft, hat `s = |T| − b = ω(b/q²)` (Z-T); robust gegen Störung (KV-L) folgt Lemma Z.

| Bereich | Aussage | Nr. | Belegart |
|---|---|---|---|
| periodisch Rang 3 | `s ≥ (1 − 1/q)·b`, scharf (Kreuz) | 60 | B |
| periodisch Rang 4/5 | Satz H; Z-T in beiden Rangklassen | 61, 61a | B |
| periodisch Rang 5/6 | Satz FT; Z-T in beiden Rangklassen | 71, 71a | B |
| periodisch Rang 7 | Satz Z7 (über Lemma KL, Satz F, Lemma AX, Satz KR), korrigierte Konstante `c_K = β⁴/(16C₀⁴)`; qualitativ, `q ≥ q₀(C₀)` | 92–96 | B (Nr. 95 nach Korrektur) |
| robust Rang 5/6 | FT-R: Ausreißer zahlreich und additiv stark strukturiert | 75 | B |
| jede `F_q`-lineare Hülle | `s ≥ 2b/(q² + q)` (nur Konstante 2, nicht `ω`) | 78 | B |
| jede lateinische Hülle | `s > 0` | Nachtrag 6 | B (elementar) |
| `F₄`-Hülle | `10 ≤ s_min ≤ 24` | 71b, 66 | B; Obergrenze Messung |
| `F₅`-Hülle | `s_min ≥ 44` | 78a | B |
| Werkzeuge Rang 7 | Lemma S, Satz G, Satz M, Satz R, Schattenungleichung, Satz O, Satz A, Satz Q | 77, 81, 82, 86–89 | B |
| verworfen | Zählweg (`P(m < h) = o(1/q)` uniform), viertes Moment, Dichotomie als Schema, Hankel-Ansatz | 72/73, 74, 80, 90 | B (Nr. 80 eingeschränkt) |
| offen | Rang ≥ 8, voller Rang, nichtlineare Hüllen, KV-L; Exponent `q^{3+ε₀}` | 98 | Skizze |

## 2. Laufende Aufträge

```text
Fable: docs/fernziel/AUFTRAG_FABLE_ZT_RANGUNABHAENGIG.md
Ziel: Z-T für periodische T mit wachsendem Rang r(q), im besten Fall voller Rang,
oder ein begründetes Hindernis. Gegenlese danach: ChatGPT.
```

```text
Claude Code (Opus 5.5, high): docs/fernziel/AUFTRAG_CLAUDECODE_ZT_ROBUST.md
Branch claude/zt-robust von main; Ziel: Schritt von exakter zu gestörter Hülle (KV-L)
in Rang ≤ 7. Lieferung docs/fernziel/claude/R3_TQ_ZT_ROBUST_CLAUDECODE.md, Code unter
scripts/fernziel/zt_robust/.
```

## 3. Offene Punkte

1. Gegenlese der Lieferungen aus §2 über Kreuz (§0).
2. Eigene Nachprüfung des `F₄`-Zeugen `s = 24` (Abnahme Z-T, „Offen“ Nr. 3).
3. Exponent `δ ≥ q^{3+ε₀}` (Nr. 98): Skizze, nicht abgenommen.
4. Nr. 85 (wandernde Kollisionen): in der Abnahme zuletzt als „offen“ geführt (Nachtrag 9); ein Vermerk zum Stand nach Satz Z7 fehlt in den Quellen.
5. Literatur: Vor einem Manuskript alle Zitate mit einer Zitatprüfung nachziehen; Jamison nicht im Volltext; Priorität FT und S/G nur „in den geprüften Quellen nicht gefunden“ (Nachtrag 6).
6. Manuskriptabschnitt „Ordnungsfrage“ und Zweitprüfungen F1, F3, F4-A, Lift-Enumeration (aus 11b §2.5) weiter offen.
7. Neue Literatur: arXiv:2612.15106 (Shokri, Moura, Stevens, CPHF aus verallgemeinertem Bush, `k = q^n + 1`) im [Literaturregister](LITERATURE.md) als `SMS2026`; keine Überschneidung mit R3/R4.
