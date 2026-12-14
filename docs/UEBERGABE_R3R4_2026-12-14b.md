# Übergabe R3/R4 (`docs/UEBERGABE_R3R4_2026-12-14b.md`)

Stand: 14.12.2026, abends. Übertragen von Claude Code nach [`fernziel/auftraege/AUFTRAG_CLAUDECODE_AUFRAEUMEN_12-14.md`](fernziel/auftraege/AUFTRAG_CLAUDECODE_AUFRAEUMEN_12-14.md). Reine Übertragung aus den Quellen, keine eigenen mathematischen Urteile.

- Nachfolger von [`UEBERGABE_R3R4_2026-12-14.md`](UEBERGABE_R3R4_2026-12-14.md). Dessen §0 gilt weiter (hier wiederholt), ebenso die dort genannten §0 der älteren Übergaben. §1–§3 vom 14.12. (morgens) sind durch diese Fassung ersetzt.
- Alle Urteile Nr. 58, 60–170: [`fernziel/R3_TQ_ZT_ABNAHME_CLAUDE.md`](fernziel/R3_TQ_ZT_ABNAHME_CLAUDE.md) mit Nachtrag 1–38 (bei Widerspruch gilt der spätere Nachtrag). Neue Nachträge ab Nr. 39: [`fernziel/R3_TQ_ABNAHME_2_CLAUDE.md`](fernziel/R3_TQ_ABNAHME_2_CLAUDE.md), dort auch die Zuordnung Nr. 1–170 → Nachtrag → Datei. Register: [`THEOREMS.md`](THEOREMS.md) §4, [`ANSAETZE.md`](ANSAETZE.md) `TQ-ZT`, `TQ-LOCHSCHNITT`, `TQ-STARRHEIT`, `TQ-SCHUBFACH`, `TQ-PACKUNG-PUNKTWEISE`.
- Ablage: Aufträge liegen seit 14.12. in [`fernziel/auftraege/`](fernziel/auftraege/README.md); Läufe bis 12.12. in [`RUN_LOG_ARCHIV_BIS_2026-12-12.md`](RUN_LOG_ARCHIV_BIS_2026-12-12.md).

## 0. Arbeitsregeln

Aus 11b, 13.12. und 14.12. übernommen:
- **Aufträge über Abstands- oder Momentgrößen nur nach Minimalitätsprüfung.** Vor jedem Auftrag fragen: Ist das Ziel für nichtminimale Mengen schon falsch?
- **Fable:** `ask_claude` mit `prompt_file` + `files` + `ref` = Commit-SHA, Batch, effort high, `max_output_tokens` 128000; Abholen mit `batch_job` und `save_to` nach `docs/fernziel/claude/`.
- **ChatGPT-Aufträge** liegen als `AUFTRAG_CHATGPT_*.md` auf dem Arbeitsbranch; Justus gibt einen Ein-Satz-Prompt weiter (Branch + Datei + „Code und unveränderte Rohausgabe“).
- **Fable-Aufträge offen stellen:** Ziel und Stand nennen, den Weg Fable überlassen.
- **Gegenlese über Kreuz:** ChatGPT liest Fable gegen und umgekehrt.
- **Fable-Fortsetzung bei Tokengrenze nur nach Freigabe** durch Justus.
- **Aufträge als kopierbare Blöcke** abgeben.
- **Nach dem Nennen eines PR nichts mehr auf dessen Branch pushen.** Jede Lieferung auf einem frischen Branch von `main`.
- **Fable-Aufträge künftig eher über die Claude-App**, weil das Bridge-Guthaben fast aufgebraucht ist.
- **Zertifizierte Rechnungen speichern ihre ganzzahligen Dualfaktoren** (z. B. `L, λ, μ`, Nachtrag 22).

## 1. Kurzstand

Fernziel: Stabilitätssatz für lateinische Hyperwürfel. Jede Teilmenge `T` eines lateinischen Hyperwürfels `L ⊆ [q]^{q+1}`, die alle 2-Flächen trifft, hat `s = |T| − b = ω(b/q²)` (Z-T); robust gegen Störung (KV-L) folgt Lemma Z.

| Linie | Aussage | Nr. | Belegart |
|---|---|---|---|
| Z-T | periodisch, `F_q`-lineare Hülle, Rang 4–7 (Satz H, FT, Z7); Z-T robust: KV-L periodisch-linear Rang ≤ 6 mit `C₁ < 2` ausgeschlossen, Rang 7 für `C₀ ≤ 0,131525`; Satz FL, Lemma U | 61, 71, 96, 127–133 | B (FL in reparierter Fassung, Lemma U mit Reichweite) |
| Z-T | Satz T (jeder Rang); Grad-2-LP und Grad 4 in `A_q` (`F₄`-Hülle `19 ≤ s_min ≤ 24`); Kreuzung im exakten Modell | 101, 113–116, 118, 102a | B; Nr. 102a B (Modell); Obergrenze 24 Messung |
| Z-T | rangunabhängig, Rang ≥ 8, nichtlineare Hüllen, KV-L allgemein | 103 | offen |
| Lochschnitt | notwendige Bedingung (1); (4) ⇒ Lemma Z; Satz 1, Satz 2 (`q/10` disjunkte Zweifarbkerne) | 104–106, 108–110 | B |
| Lochschnitt | Satz 4 (Kern und Naben): Kriterium B in der Form über `Λ` trägt nicht, die erzwungene Masse kann ganz auf den Naben liegen; an `CA(328)`, `CA(4250)` jeder Zweifarbkern exakt bipartit | 137, 140 | B in der Fassung von Nachtrag 28; Messung |
| Lochschnitt | Satz 5, Lemma 5a (Kerne als Code, `A_q(q+2,3) ≤ q^{q+1}/(q+1)`); Vermutung K widerlegt (Folge `q = Q − 1`) | 138, 139, 141 | B |
| Lochschnitt | Zwischenlemma (4); Kriterium A, Kriterium B | 107, 112 | offen |
| Starrheit | Schubfachbilanz; `s ≥ 2(q−1)b/(q³−q²+2)`; universeller K2-Ausschluss ⇒ Lemma Z | 120, 121, 123 | B; Nr. 123 B (Implikation) |
| Schubfach-Hierarchie | Lokalisierung; Satz 1, 2: jede lateinische Hülle `s ≥ (3 − O(q^{−1/2}))·b/q²` (Stufe 3: Konstante 3); `ρ₃(3), ρ₃(4), ρ₃(5)` exakt | 142–145 | B; Nr. 145 B + Code |
| Schubfach-Hierarchie | Satz 3: Z-T (uniform) ⇔ `ρ_{q+1}(q) = o(q⁴)`; hinreichend `ρ_r(q) = o(r³q)` | 146 | B |
| Schubfach-Hierarchie | jede feste Stufe gibt nur eine Konstante | 147 | C + Messung |
| Schubfach-Hierarchie | Lemma K (volles Kreuz im 4-Flach einer Gruppenhülle `e_K ≥ q`); Stern `q = 6` (`e_K ≥ 6`); Lemma K′ | 148, 149, 154 | B; Nr. 149 B + DRAT |
| Packung/Kugel | Kugelbild, Satz 5, Folgerungen 5.1, 5.2 (Z-T ⇐ `Σvc_G = o(r)·Σe_G` uniform) | 150–153 | B (Nr. 152 mit Reichweite) |
| Packung/Kugel | Lemma C (`e = 1`: `vc ∈ {1, C(r,2)}`); zweiter Typ für kleine `(q, r)` ausgeschlossen | 157; 168–170 | B; Rechnung mit DRAT bzw. C |
| Packung/Kugel | Lemma Q; Satz H (Hyperoval-Stern): punktweise Packungs-Stabilität `vc ≤ C·e` mit `C = o(r)` widerlegt | 161, 163 | B (+ unabhängige Messung `q₀ = 4`) |
| Packung/Kugel | Satz 6, Folgerung K: `Σ_G N_{≥2} ≤ νΣ_G e_G` ⇒ `s ≥ (q−1)b/(1+νq(q−1)/(r(r−1)))`; Z-T ⇐ `ν = o(r²q)` uniform | 167 | B |
| Packung/Kugel | Kugel-Stabilität `N_{≥2}(S) ≤ C·r·q·e(S)` (`r ≥ 4`); kein Gegenmodell, Gleichheit `r(q+r−2)/2` in Satz H | — | offen |

## 2. Laufende Aufträge

Keine.

## 3. Offene Punkte

1. **Kugel-Stabilität** `N_{≥2}(S) ≤ C·r·q·e(S)` für `r ≥ 4` (Nachtrag 36, 38; Z-T folgt über Folgerung K, Nr. 167, bei `ν = o(r²q)` uniform): offen.
2. **Kriterium B in neuer Form**, die die Naben erfasst; in der Form über `Λ(R)` trägt es nicht (Nr. 137, 140), Vermutung K trägt nicht (Nr. 141) (Nachtrag 26–28): offen.
3. **Lemma K robust**: robuste Fassung von Lemma K bei `r = 4` (Nachtrag 29); Lemma K für lateinische Würfel der Ordnung `q ≥ 7` (Nachtrag 31): offen.
