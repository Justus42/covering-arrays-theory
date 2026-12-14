# Übergabe R3/R4 (`docs/UEBERGABE_R3R4_2026-12-14.md`)

Stand: 14.12.2026. Übertragen von Claude Code nach [`fernziel/AUFTRAG_CLAUDECODE_REGISTER_12-14.md`](fernziel/auftraege/AUFTRAG_CLAUDECODE_REGISTER_12-14.md). Reine Übertragung aus den Quellen, keine eigenen mathematischen Urteile.

- Nachfolger von [`UEBERGABE_R3R4_2026-12-13.md`](UEBERGABE_R3R4_2026-12-13.md). Dessen §0 gilt weiter (hier in §0 wiederholt und ergänzt), ebenso die dort genannten §0 der älteren Übergaben. §1 und §2 vom 13.12. sind überholt: Beide dort laufenden Aufträge sind geliefert und gegengelesen (Nachtrag 13, 15–17). §3 vom 13.12. gilt weiter außer Punkt 1 (Gegenlese über Kreuz erledigt).
- Alle Urteile Nr. 58, 60–126: [`fernziel/R3_TQ_ZT_ABNAHME_CLAUDE.md`](fernziel/R3_TQ_ZT_ABNAHME_CLAUDE.md) mit Nachtrag 1–24 (bei Widerspruch gilt der spätere Nachtrag). Register: [`THEOREMS.md`](THEOREMS.md) §4, [`ANSAETZE.md`](ANSAETZE.md) `TQ-ZT`, `TQ-LOCHSCHNITT`, `TQ-STARRHEIT`, [`fernziel/FERNZIEL.md`](fernziel/FERNZIEL.md) „Stabilitätssatz“.

## 0. Arbeitsregeln

Aus 11b und 13.12. übernommen:
- **Aufträge über Abstands- oder Momentgrößen nur nach Minimalitätsprüfung.** Vor jedem Auftrag fragen: Ist das Ziel für nichtminimale Mengen schon falsch?
- **Fable:** `ask_claude` mit `prompt_file` + `files` + `ref` = Commit-SHA, Batch, effort high, `max_output_tokens` 128000; Abholen mit `batch_job` und `save_to` nach `docs/fernziel/claude/`.
- **ChatGPT-Aufträge** liegen als `AUFTRAG_CHATGPT_*.md` auf dem Arbeitsbranch; Justus gibt einen Ein-Satz-Prompt weiter (Branch + Datei + „Code und unveränderte Rohausgabe“).
- **Fable-Aufträge offen stellen:** Ziel und Stand nennen, den Weg Fable überlassen.
- **Gegenlese über Kreuz:** ChatGPT liest Fable gegen und umgekehrt.
- **Fable-Fortsetzung bei Tokengrenze nur nach Freigabe** durch Justus.
- **Aufträge als kopierbare Blöcke** abgeben.

Neu ab 14.12.:
- **Nach dem Nennen eines PR nichts mehr auf dessen Branch pushen.** Jede Lieferung auf einem frischen Branch von `main`.
- **Fable-Aufträge künftig eher über die Claude-App**, weil das Bridge-Guthaben fast aufgebraucht ist.
- **Zertifizierte Rechnungen speichern ihre ganzzahligen Dualfaktoren** (z. B. `L, λ, μ`, Nachtrag 22).

## 1. Kurzstand

Fernziel: Stabilitätssatz für lateinische Hyperwürfel. Jede Teilmenge `T` eines lateinischen Hyperwürfels `L ⊆ [q]^{q+1}`, die alle 2-Flächen trifft, hat `s = |T| − b = ω(b/q²)` (Z-T); robust gegen Störung (KV-L) folgt Lemma Z.

| Linie | Aussage | Nr. | Belegart |
|---|---|---|---|
| Z-T | periodisch, `F_q`-lineare Hülle, Rang 4–7 (Satz H, FT, Z7) | 61, 71, 96 | B |
| Z-T | Z-T robust (#378): Lemma T, Satz P, Satz R, R5, Schichtform; KV-L periodisch-linear Rang ≤ 6 mit `C₁ < 2` ausgeschlossen; Rang 7 für `C₀ ≤ 0,131525` | ohne Nr. (`ZT-R-1` bis `ZT-R-5`) | B |
| Z-T | Satz FL; Lemma U | ohne Nr. (`ZT-R-6`, `ZT-R-7`) | B in reparierter Fassung; B mit Reichweite |
| Z-T | Satz T (jeder Rang, Fensterfolgen, auch für Pseudolösungen) | 101 | B |
| Z-T | voller Rang ist eine Lage `A_q` | 99 | C (Umformulierung) |
| Z-T | lokales Flächenmodell; Kreuzung im exakten Modell | 102, 102a | B (Modell) |
| Z-T | Grad-2-LP in `A_q`: `δ > 2,7649 / 13,1966 / 90,3048 / 8329,457` (`q = 3, 4, 5, 7`); echte `W`: `δ ≥ 4, 15, 99, 8768`; gemischte Paare redundant; dünne Pseudolösungen; Satz H1 | 113–116 | B |
| Z-T | Grad 4 mit Zweiwertigkeit: `F₄`-Hülle `19 ≤ s_min ≤ 24` | 118 | B (Replay nur `δ = 18`); Obergrenze Messung (Nr. 66) |
| Z-T | ohne Zweiwertigkeit kaum Gewinn; „Grad 2 kein `ω`“; „Zweiwertigkeit ist die wirksame Zutat“ | 119; — | Messung; Vermutung; Arbeitshypothese |
| Z-T | rangunabhängig, Rang ≥ 8, nichtlineare Hüllen, KV-L allgemein | 103 | offen (Nr. 103 Skizze) |
| Lochschnitt | notwendige Bedingung (1); (4) ⇒ Lemma Z; Gegenprobe isometrische Schichten | 104–106 | B |
| Lochschnitt | Satz 1, Satz 2 (`q/10` disjunkte Zweifarbkerne), Würfel- und Wortfolgerungen; Würfel- und Achtermodell | 108–111 | B; Nr. 111 B (Modell) |
| Lochschnitt | Zwischenlemma (4); Kriterium A, Kriterium B | 107, 112 | offen |
| Starrheit | Schubfachbilanz; `s ≥ 2(q−1)b/(q³−q²+2)` jede lateinische Hülle | 120, 121 | B |
| Starrheit | Multiplizitätskalkül; universeller K2-Ausschluss ⇒ Lemma Z; Lochgeraden-Lemma | 122, 123, 123a | B mit Reichweite; B (Implikation); B |
| Starrheit | Projektionsidentität; lokales Zählen schwerer Flächen trägt nicht; Unterraumspektren `δ ≥ A/q` | 124–126 | C; Nr. 125 C (Modell) |
| Starrheit | „Unmöglichkeit erst in `Θ(q)` Schichten gemeinsam“ | — | Einschätzung |

## 2. Laufende Aufträge

Keine.

## 3. Offene Punkte

1. **Kriterium B** (Lemma Z über `q/10` disjunkte Zweifarbkerne, Nr. 112): offen.
2. **K2** (Zwei-Schichten-Kern, universeller Ausschluss ⇒ Lemma Z, Nr. 123): offen.
3. **Schubfach zweiter Ordnung**, das den Schlupf `C/2` aus Nr. 120 schließt (Nachtrag 23): offen.
4. **Grad 4 für `q = 5`** (Nachtrag 21): nicht lösbar, Wachstum mit `q` offen.
