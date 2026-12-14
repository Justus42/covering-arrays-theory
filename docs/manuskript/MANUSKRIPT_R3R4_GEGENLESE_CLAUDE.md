# Gegenlese Manuskript R3/R4 (`docs/manuskript/MANUSKRIPT_R3R4_GEGENLESE_CLAUDE.md`)

**Stand:** 06.12.2026, Claude (Opus). Entwurf: ChatGPT ([`r3r4_manuskript.tex`](r3r4_manuskript.tex), [Notizen](MANUSKRIPT_R3R4_NOTIZEN.md)), Auftrag [`AUFTRAG_MANUSKRIPT_R3R4.md`](../fernziel/auftraege/AUFTRAG_MANUSKRIPT_R3R4.md). Interner Entwurf, keine Einreichung.

## Mathematik (Schritt für Schritt nachgerechnet)

| Stelle | Urteil |
|---|---|
| Thm. A, Überdeckung (Fälle `dim W < t`, nicht injektives `T̄_i`, Kern von `L`) | stimmt; die Relation ist nichttrivial, weil ein freier Koeffizient ≠ 0 ist |
| Thm. A, Größe: `∏_{j<n}(1 − s^{j−D}) = ∏_{h=r}^{D}(1 − s^{−h})` | stimmt (`D − n + 1 = r`) |
| Thm. A′ (RL) | stimmt, wie Fable-Gegenlese |
| Kor. explizit, Entwicklung `1 + (r+1)/s + O_r(s^{−2})` | stimmt, gleichmäßig in `t` |
| B2: Monotonie `G(z+1) − G(z) ≥ 2J − uσ = u(u − q)` | stimmt |
| Lochlemma: `1_{d>0} ≥ d − C(d,2)`, Kreuzungszählung `Σ(a_F b_F − m_F)`, Linienüberschuss `(u−1)L`, Konvexität `σe − P(e)`, Übertragung auf Wiederholungen über Monotonie in `e` | stimmt |
| B2-Abschluss: Schnitt mit seltenstem Symbol (`e ≤ ⌊x/q⌋`), Aufladung auf `F_j = R∖{j}` (je höchstens `x` Nicht-Erstvorkommen), Löcher höchstens `H` unbelastet, Umformung zu `q^{t−1}σ(u−q) ≤ tx + G(e)` | stimmt |
| Thm. B: lineares B2, `u = 2q−1` ergibt Nenner `(q−1)(2q² − q + 1)`; Symbolschnitt; Spaltenstreichung | stimmt |
| Bem. γ, Thm. C, Kor. R2 (`g ≤ 1` für `q = p+2`, relative Fehlerform) | stimmt |

Keine mathematische Korrektur nötig. Die Belegart-Kommentare entsprechen der Tafel.

## Hinweise für die nächste Fassung

1. **Bem. γ:** Der elementare Teil (Grenzwert, `γ ≤ q−1` über Nullsummen-Array) steht laut Neuheitsabnahme A5 schon bei CKRS (Gl. (8)); dort zitieren, nicht als eigenes Argument führen.
2. **T01 (Bush):** Kandidat K. A. Bush, *Orthogonal arrays of index unity*, Ann. Math. Statist. 23 (1952), 426–434; genaue Parameterbereiche aus dem Original übernehmen (nicht von hier).
3. **T02–T04** bleiben offen (Beschaffung, Lean-Neubau mit gepinnten Commits, Bibliografie). Vor jeder externen Verwendung erledigen.
4. Umfang: §4.1 (B2 in voller Prosa) ist der längste Teil; für eine externe Fassung erwägen, B2 als Lemma mit Beweis im Anhang zu führen.

## Urteil

Als interner Prüfentwurf **abgenommen**. Er bestätigt, dass Rang-Konstruktion, Labels, Untergrenze und Klassengrenze als ein Paper zusammenhängen. Nicht einreichungsfertig: offen sind Primärliteratur (Tang–Chen 1984b zuerst), Bush-Einordnung, gepinnter Lean-Neubau und eine menschliche Durchsicht.

## Nachtrag Fassung 2 (06.12.2026)

[Änderungsnachweis](MANUSKRIPT_R3R4_F2_AENDERUNGEN.md). Geprüft: neue Sätze-Übersicht (§2.1) gegen Fassung 1 (Aussagen unverändert), Belegkommentare A′ und C → A (entspricht [`RL_RG_LEAN_ABNAHME_CLAUDE.md`](../fernziel/RL_RG_LEAN_ABNAHME_CLAUDE.md)), Geltungsbereich `t ≥ 2q−2` und Lücke bei `t = q` (`(2−o(1))q^{t−2}` aus `f_q(q)` gegen `(3+O(1/q))q^{t−1}`; nachgerechnet), Turán-Bemerkung (Trefferdichte `(1+γ(q))/q²`; stimmt), CKRS-Zuordnung (Gl. (7) der Autorenfassung; unsere Angabe (8) war falsch und ist korrigiert). Beweistexte laut Nachweis unverändert, B2 im Anhang. Eine Stelle selbst geändert: der interne Vermerk zur Gleichungsnummer aus dem Text der Bemerkung in einen Kommentar verschoben. **Fassung 2 abgenommen.** Offen: T01 (Bush im Original), T02 (reduziert), T03 (Axiom-Gate), T04 (reduziert), T05 (Gemini Turán).
