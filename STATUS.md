# Projektstatus (`STATUS.md`)

Stand 2026-12-18. Max. 4.000 Zeichen. [Ansätze](docs/ANSAETZE.md); [Regeln](RULES.md); [Index](docs/INDEX.md).

## Außen

Bei `chrispbsmolen/ca-tools` gemergt: `#101`, `#111`, `#113` (P8), [`#142`](https://github.com/chrispbsmolen/ca-tools/pull/142) (`k = q + 3`, `b735083`), [`#145`](https://github.com/chrispbsmolen/ca-tools/pull/145) `CA(1294336; 5, 18, 16)` (`e90bdbe`, `EXTERNAL.csv`), `#150` LIN-2D (`6746b24`, in Tabelle `@ 35de174`), [`#162`](https://github.com/chrispbsmolen/ca-tools/pull/162) LIN-2D extern (`91e0b66`, in Tabelle `@ cfbb2e7`).

## Ziele

1. Phase 8: [Rest](docs/p8rest/P8_REST_VORPRUEFUNG.md). Extern `#145`/`#162` auf [Zenodo](https://doi.org/10.5281/zenodo.24857967).
2. `M_3(R_3)`, `k = q + 3`: Paket B (`(6, 14, 11)`, `(6, 16, 13)`, über 50 MiB) nach dem Pilot; `P1`–`P11`.
3. Theorie: [THEOREMS](docs/THEOREMS.md) §0, [FELD](docs/FELD.md). Quadrate: `c = 1`, Lücke `O(q)`. `LIN2D-Q9-BRUEN`: `q=9`–104 `UNKNOWN` ([Lauf](docs/p8rest/LIN2D_Q9_EXAKT.md#nachtrag-lin2d-q9-bruen)). `M_3`: keine `c q^3` (`c > 1`); `m(13) >= 2964` (C.1). **`m_3(3)`:** `42 <= m_3(3) <= 43`; `M = 42`: 3 offen ([EXAKT-KLEIN](docs/fernziel/messung/EXAKT_KLEIN.md)). IDEEN ([Ber.](docs/fernziel/IDEEN_FABLE.md)): RL, RG (B), ZP (C). Kopplung (Kq): `CAN(q,q+2,q)` für q = 4/5/6: ≥ 293/3430/49942 (B), über blinde Ecken ≥ 294/3459/50191 (C, Nr. 277–279); Kopplung ausgereizt (Nr. 226). ca-tools nimmt seit PR 295 Preprint-Untergrenzen (Zenodo) an; Einreichung gebündelt, Termin offen; [Orbits](docs/fernziel/messung/KONSTRUKTIV_464_OPUS.md) ≤ 327: nichts.

## Gates

- `verifiers/` nur lesen: `sha256sum -c verifiers/SHA256SUMS` 3/3, `python3 verifiers/test_verifiers.py` 23/23, `git diff main -- verifiers/` leer.
- Geschützte Pfade ohne Diff: `verifiers/`, `submission/`, `staging/`, `results/phase7*`, `data/phase8_baer/`, `results/phase8_baer/`.
- Array gültig nur mit beiden Verifiern, SHA-256 und Log (`RULES.md` §3); Merge nach `main` erst danach und mit Freigabe (§4).
- Meldung nach außen mit Freigabe je Paket und Tages-Check 2a–2e; weitere Meldung zur Bauart erst nach Prüfbericht (`RULES.md`, „Meldung nach außen“).

## Abbruchkriterien

- Positivkontrolle (Gate 0) nicht bestanden: kein Suchlauf.
- Vorhersage nicht kleiner als der Vergleichswert (Tabelle und Library): kein Auftrag (`RULES.md` §4, Vorab-Prüfregel).
- Zeitlimit erreicht: „nicht gelaufen“, kein Befund.
- Kollision oder Unklarheit beim Tages-Check: nicht einreichen, melden.

## Offene Entscheidungen für Justus

- R3/R4 `t = q` (Lemma Z, geradeneinfach, Pause bis 20.12.): Fenster `d ≤ Cq^{q−2}` unter (V) ⇒ windschiefe Paare (242), Mittelpunkte `≳ q/h` je Punkt, Sternwelt aus (252–254), `h ≳ √q` (215 I), Fensterkonstante `K(c)` (241); alles B. Lokale Zählung ausgereizt (226, 256, 259, 262, 270). Offen: 255/265, im Bereich `h²T = o(q²)` nur der windschiefe Teil (268, C). Nächster Schritt: globales Häufigkeitsargument ([Abnahme 2](docs/fernziel/R3_TQ_ABNAHME_2_CLAUDE.md) Nachtrag 83). Syndromraster-Barriere für die zwei Zusatzspalten (271, C). Reparaturgraph, Hall-Bilanz, feldfreie Barriere (272–276, C). Reduktion auf Schichten (285), Phantome q ≤ 7 geklärt (286–290). Bruen-Stabilität im Nebenklassenmodell (292, 293, B). Gegenlese 266–291 offen. (ii) Teilperm.: offen Fenster, (R), `M > 1`.
- Böden ([`BODEN-ABGLEICH`](docs/fernziel/boden/BODEN_ABGLEICH.md)): 18 direkt, 37 abgeleitet, A3/M6 (Nachtrag); Issue später.
- Nach `#162`: 14 `P8_KORREKTUR`-Zellen nur auf Nachfrage; Ablage `(6,27,25)`, Paket B, `v < q` offen.
- `main` nur über PRs (seit 01.12. auch Codex)?
- Welcher Vorschlag von Sol (`SOL-3`) nach der Untergrenze?
- Korang-SDP ([Abnahme 2](docs/fernziel/R3_TQ_EXAKT_SDP2_ABNAHME_CLAUDE.md)): exakt `M ≤ 23` (`q = 7`), `M ≤ 32` (`q = 8`); SDP `≤ 0,51 q²`, `≥ q²/12`. `(2,8,4)` offen.

## Verweise

[Literatur](docs/LITERATURE.md), [Listen](data/INDEX.csv), [Läufe](docs/RUN_LOG.md), [J4-Paare](docs/fernziel/R3_TQ_J4_ZW_464.md), [Archiv bis 29.11.2026](docs/history/README.md).
