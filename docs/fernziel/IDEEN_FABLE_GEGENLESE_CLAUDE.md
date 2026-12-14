# Gegenlese IDEEN (Fable) (`docs/fernziel/IDEEN_FABLE_GEGENLESE_CLAUDE.md`)

**Stand:** 06.12.2026, Claude (Opus), Prüfer; Entwickler Fable. Bezug: [`IDEEN_FABLE.md`](IDEEN_FABLE.md) (PR #180), Auftrag [`AUFTRAG_IDEEN.md`](auftraege/AUFTRAG_IDEEN.md). Kein Neuheitsanspruch.

| Teil | Urteil | Belegart |
|---|---|---|
| Satz RL (§3.1) | trägt. Überdeckung: RA1 liefert `b ∈ A_T` mit `b_i = π(a_i)` auf `F`, Fortsetzung über nichtleere Urbilder. Größe: für festes `a` sind die `T_i u_{π(a_i)}` unabhängig und gleichverteilt in `K^D`, also `P = p`; Labels ändern daran nichts | B |
| Folgerung RL-R2 | trägt: `p ≤ s^{−3} s/(s−1)` (Vereinigungsschranke, RA3), exakte Form `Δ ≤ q^t[(1+y)³ s/(s−1) − 1]`, linearer Term `(3g+4)/s`; Fehler relativ `O((g+1)/s)`: also `(1+o(1))(3g+4) q^{t−1}` für `g = o(q)`, die additive Form `(3g+4+o(1))` nur für `g = o(√q)` (Hinweis Fable, Nachtrag: im Bericht und hier ursprünglich ungenau) | B |
| Satz RG (a), (b) | trägt. (a): `t′ = t−2`, `r′ = r+1` ergibt `n′ = n−1`, `D′ = D`, RA1 gilt für beliebige Abbildungen. (b): `b ∈ B_j` ⇒ ganze Achsengerade in `A`; Geraden disjunkt, liegen bei `j ∉ F` je in einer Zelle; Zelle mit `m ≥ 1` Geraden hat `≥ qm` Wörter | B |
| Satz RG (c) | trägt (Bonferroni; getroffene Zellen ≤ Zahl der Geraden) | B |
| RG „Zur Konstante“, Lesart als Code, Zylindersumme `S_min` | nicht geprüft; `S_min = q^t(1 + (4+o(1))/q)` laut Bericht nur numerisch | C/D |
| Satz ZP (§3.4) | nicht geprüft; laut Bericht nur bedingt (Kreuzgehalt `ω`), unbedingt nichts über R2-K hinaus | C |
| Urteile der Ideen 1–9, 11, 12 | Einschätzungen, nicht einzeln nachgerechnet | D |
| Rechnungen §3.3, §3.5, §6 | fremd; Arrays dual verifiziert laut HANDOVER (`rang_grenze`: nur `ca_verify`) | Rechnung |

## Einordnung

- **R2 oben für viele `q`:** Für ungerades `q` und `s` = größte Primzahlpotenz `≤ q−1`, `g = q−1−s`: `Δ(q−1, q+2, q) ≤ (1+o(1))(3g+4) q^{t−1}` (für `g = o(q)`). Insbesondere `g ≤ 1` für jedes `q = p + 2` mit `p` ungerader Primzahl: dort `Δ ≤ (7+o(1)) q^{t−1}`, eine unendliche Familie weit über `q = 2^h+1` hinaus. Kein Tabellenwert (bei `q = 7` etwa das Fünffache).
- **Allgemein (R3/R4):** RL gibt `CAN(t, t+r, q) ≤ ⌊q^{t+r} p(s, t, r)⌋` für jedes `s ≤ q−1`; die R3-Ordnung `Θ(q^{t−1})` gilt damit für alle `q` mit beschränktem `g`, nicht nur `q = s+1` (Lean deckt nur `q = s+1`).
- **Klassengrenze RG:** Rang-Arrays (beliebige `s`, `T`, Labels) haben in R2 und R3 `Δ ≥ (q−1) q^{t−2}`. Mit RL ist `q^{t−1}` die Ordnung der Klasse; `o(q^{t−1})` braucht einen Bau außerhalb. Gegenstück zu U5 in R1.
- **R1:** keine Idee überlebt; LP-Abstandsverteilung linear, Rang-Bau ohne OA-Kern `2q³ − q²`. Untergrenzen R1 und R2 bleiben geparkt.
- **Mechanismus RL** steht für `r = 2` schon in O6 (qualitativ); neu ist die explizite Größe und die Auswertung in R2.
