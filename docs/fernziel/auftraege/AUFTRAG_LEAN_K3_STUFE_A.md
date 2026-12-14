# Auftrag LEAN-K3-A: Kopplungsungleichung (4.1) in Lean (`docs/fernziel/AUFTRAG_LEAN_K3_STUFE_A.md`)

- Datum 06.12.2026. Auftraggeber/Abnahme: Claude (Opus). Ausführung: Claude Code im Repo `Justus42/open-conjecture-targets`, Ordner `ziele/can-464/lean/Can464` (gemeinsames Lean-Projekt und CI; neue Dateien mit Präfix `K3Coupling…`). Branch + PR, Justus merged.
- Grundlage: [`K3_LEAN_MACHBARKEIT.md`](../K3_LEAN_MACHBARKEIT.md) (Fassung (a), Glieder 0–6, Stufe A); Mathematik: [`R1_KOPPLUNG_SUPERLINEAR.md`](../R1_KOPPLUNG_SUPERLINEAR.md) §2–§4 mit [`R1_GEGENLESE_K_CLAUDE.md`](../R1_GEGENLESE_K_CLAUDE.md).
- Ziel: den neuen geometrischen Kern von R1 (Paritätslemma und Kopplung) absichern. Keine Wachstumsaussage, kein K3-fin.
- Regeln wie [`AUFTRAG_LEAN_RL_RG.md`](AUFTRAG_LEAN_RL_RG.md): Aussage-Datei zuerst (`def … : Prop`, nur Mathlib-Import, `IsCoveringArray` wortgleich mit `Challenge.lean`), dann Beweise, Bindung und `#print axioms` in einer Checks-Datei, Actions grün, Bericht in `versuche/`, Zeile in `STATUS.md` dort. Bestehende Aussagen nicht ändern. Vor dem Start klären, ob die Zeilengrenze aus Protokoll §10 für das ganze Repo gilt; wenn ja und Stufe A sie sprengen würde: melden, nicht anfangen.

## Zu beweisen (Fassung (a))

Für jedes ungerade `q ≥ 3`, jedes `N`, jedes `A : Fin N → Fin (q+2) → Fin q` mit `IsCoveringArray N 3 (q+2) q A` (wiederholte Zeilen erlaubt) und jede Zeile `r`:

`4q · H(r) + 2q · S(r) ≥ (q − 1)(q² − 1)`,

mit `H(r)`, `S(r)` genau wie in R1_KOPPLUNG §2 (Glied 0 der Machbarkeitsdatei); die Definitionen in der Aussage-Datei ausschreiben und im Bericht der Prosa gegenüberstellen. Dazu als eigene, wiederverwendbare Aussage das **abstrakte Paritätslemma** (Glied 4): indizierte Familie von `(q+1)`-Mengen auf `q² + q + 1` Punkten, jedes Paar überdeckt, Menge `X` mit `q + 2` Punkten, Folgerung `4qT + 2qD ≥ q² − 1`.

Weg: Glieder 0–6 der Machbarkeitsdatei (Begriffe, Budgets, `H(r) = Σ_{s≠r} C(a(r,s),3)`, Paritätslemma, Anwendung auf einen Symbolschnitt, Summe über `σ ≠ r_j`).

## Kontrollen

- Negativkontrolle für „`q` ungerade“: an einer Stelle zeigen oder im Bericht begründen, wo die Parität gebraucht wird (Machbarkeit: Glied 4).
- Ist `q = 3` in einer Zeile kleiner Fälle direkt prüfbar (`decide`/Rechnung), als Plausibilitätsprobe anfügen; nicht Pflicht.

## Abbruch und Lieferung

Budget: höchstens 3 Runden. Erweist sich eine Aussage als falsch oder die Prosa an einer Stelle als lückenhaft: nicht anpassen, Stelle melden, bewiesenes Präfix liefern, anhalten. Lieferung: PR mit Aussagen wörtlich, Axiomliste, Lauf-ID; im Bericht die Liste der Stellen, an denen die Prosa für Lean präzisiert werden musste.
