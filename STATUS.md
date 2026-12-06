# Projektstatus (`STATUS.md`)

Stand 2026-12-06. Höchstens 4.000 Zeichen: wer etwas einträgt, streicht Erledigtes. Ansätze mit Status und Grund: [`docs/ANSAETZE.md`](docs/ANSAETZE.md). Regeln: [`RULES.md`](RULES.md), Ablauf: [`AGENTS.md`](AGENTS.md), Dokumente: [`docs/INDEX.md`](docs/INDEX.md).

## Außen

Bei `chrispbsmolen/ca-tools` gemergt: [`#101`](https://github.com/chrispbsmolen/ca-tools/pull/101), [`#111`](https://github.com/chrispbsmolen/ca-tools/pull/111), [`#113`](https://github.com/chrispbsmolen/ca-tools/pull/113) (P8), [`#142`](https://github.com/chrispbsmolen/ca-tools/pull/142) (`k = q + 3`, `b735083`), [`#145`](https://github.com/chrispbsmolen/ca-tools/pull/145) `CA(1294336; 5, 18, 16)` (`e90bdbe`, `EXTERNAL.csv`), `#150` LIN-2D (`6746b24`, in Tabelle `@ 35de174`), [`#162`](https://github.com/chrispbsmolen/ca-tools/pull/162) LIN-2D extern (`91e0b66`, 05.12., in Tabelle `@ cfbb2e7`).

## Ziele

1. Phase 8: 30 Zellen gemergt. Rest: [`P8_REST_VORPRUEFUNG`](docs/p8rest/P8_REST_VORPRUEFUNG.md). Externe Arrays (`#145`, `#162`) auf Zenodo, [doi:10.5281/zenodo.24857967](https://doi.org/10.5281/zenodo.24857967).
2. `M_3(R_3)`, `k = q + 3`: Paket A gemergt (#142, 13/13). Offen: Paket B (`(6, 14, 11)`, `(6, 16, 13)`, über 50 MiB) nach dem Pilot; `P1`–`P11`.
3. Theorie: [THEOREMS](docs/THEOREMS.md) §0, [FELD](docs/FELD.md). Quadrate: `c = 1`, Lücke `O(q)` (C.2). `LIN2D-Q9-BRUEN`: `q = 4` Min 22, `q = 9` bis 104 `UNKNOWN` ([Lauf](docs/p8rest/LIN2D_Q9_EXAKT.md#nachtrag-lin2d-q9-bruen)). `M_3`: keine `c q^3` (`c > 1`); `m(13) >= 2964` (C.1). **`M3-Q3-M42-REST` (`full-bg3`):** `42 <= m_3(3) <= 43` (`M <= 41` DRAT; `M = 42`: 7 Teilfälle offen; [Bericht](docs/phase9/M3_EXAKT_KLEIN.md)). Gegenlesen, Lean-Lift, Lit. offen. `R1-D`: `q = 5` unmöglich (DRAT, [Bericht](docs/fernziel/R1_D_Q5_EXAKT.md), [Tafel](docs/fernziel/FERNZIEL.md)). R2-LOCH: `H̄ ≤ Cq^{3−δ}x` falsch (B). IDEEN ([Bericht](docs/fernziel/IDEEN_FABLE.md)): RL, RG (B, Tafel #183), ZP bedingt (C). UEBERGANG-TQ ([Bericht](docs/fernziel/UEBERGANG_TQ.md)): geschlossen.

## Gates

- `verifiers/` nur lesen: `sha256sum -c verifiers/SHA256SUMS` 3/3, `python3 verifiers/test_verifiers.py` 23/23, `git diff main -- verifiers/` leer.
- Geschützte Pfade ohne Diff: `verifiers/`, `submission/`, `staging/`, `results/phase7*`, `data/phase8_baer/`, `results/phase8_baer/`.
- Array gültig nur mit beiden Verifiern, SHA-256 und Log (`RULES.md` §3); Merge nach `main` erst danach und mit Freigabe (§4).
- Meldung nach außen nur mit Freigabe von Justus je Paket und Checkliste 2a–2e am Tag der Meldung; danach bis zum Prüfbericht keine weitere Meldung zur selben Bauart (`RULES.md`, „Meldung nach außen“).

## Abbruchkriterien

- Positivkontrolle (Gate 0) nicht bestanden: kein Suchlauf.
- Vorhersage nicht kleiner als der Vergleichswert (Tabelle und Library): kein Auftrag (`RULES.md` §4, Vorab-Prüfregel).
- Zeitlimit erreicht: „nicht gelaufen“, kein Befund.
- Kollision oder Unklarheit beim Tages-Check: nicht einreichen, melden.

## Offene Entscheidungen für Justus

- Lean R1: K3, K4-fin A (oct #66–#69); Axiom-Gate oct #70 gemergt (`2322e30`); Wegwerf-Zweig `claude/lean-axiom-gate-negkontrolle-iq124a` löschen. R3/R4-Manuskript F3 angenommen ([Abnahme](docs/fernziel/F3_UND_GATE_ABNAHME_CLAUDE.md)); offen T01 Bush, T03 grüner Lauf auf `main`. Fokus R1: [Übergabe](docs/UEBERGABE_R1_2026-12-06.md); Runde: fünf Aufträge `docs/fernziel/AUFTRAG_R1_*.md`, Start freigeben?
- Nach `#162`: 14 `P8_KORREKTUR`-Zellen (2 durch `#150` entfallen) nur auf Nachfrage; `(6,27,25)`, Paket B, `v < q`: Ablage offen (ca-tools nutzt seit `#155` Zenodo).
- `main` nur über Pull Requests (seit 01.12. auch Codex)?
- Welcher Vorschlag von Sol (`SOL-3`) nach der Untergrenze?

## Verweise

Sätze: [`docs/THEOREMS.md`](docs/THEOREMS.md). Literatur: [`docs/LITERATURE.md`](docs/LITERATURE.md). Listen: [`data/INDEX.csv`](data/INDEX.csv). Läufe: [`docs/RUN_LOG.md`](docs/RUN_LOG.md). Archiv bis 29.11.2026: [`docs/history/`](docs/history/README.md).
