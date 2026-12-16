# Projektstatus (`STATUS.md`)

Stand 2026-12-15. Max. 4.000 Zeichen. Ansätze: [`docs/ANSAETZE.md`](docs/ANSAETZE.md); Regeln: [`RULES.md`](RULES.md); Dokumente: [`docs/INDEX.md`](docs/INDEX.md).

## Außen

Bei `chrispbsmolen/ca-tools` gemergt: `#101`, `#111`, `#113` (P8), [`#142`](https://github.com/chrispbsmolen/ca-tools/pull/142) (`k = q + 3`, `b735083`), [`#145`](https://github.com/chrispbsmolen/ca-tools/pull/145) `CA(1294336; 5, 18, 16)` (`e90bdbe`, `EXTERNAL.csv`), `#150` LIN-2D (`6746b24`, in Tabelle `@ 35de174`), [`#162`](https://github.com/chrispbsmolen/ca-tools/pull/162) LIN-2D extern (`91e0b66`, in Tabelle `@ cfbb2e7`).

## Ziele

1. Phase 8: [Rest](docs/p8rest/P8_REST_VORPRUEFUNG.md). Externe Arrays (`#145`, `#162`) auf [Zenodo](https://doi.org/10.5281/zenodo.24857967).
2. `M_3(R_3)`, `k = q + 3`: Paket B (`(6, 14, 11)`, `(6, 16, 13)`, über 50 MiB) nach dem Pilot; `P1`–`P11`.
3. Theorie: [THEOREMS](docs/THEOREMS.md) §0, [FELD](docs/FELD.md). Quadrate: `c = 1`, Lücke `O(q)`. `LIN2D-Q9-BRUEN`: `q = 9` bis 104 `UNKNOWN` ([Lauf](docs/p8rest/LIN2D_Q9_EXAKT.md#nachtrag-lin2d-q9-bruen)). `M_3`: keine `c q^3` (`c > 1`); `m(13) >= 2964` (C.1). **`m_3(3)`:** `42 <= m_3(3) <= 43`; `M = 42`: 3 Teilfälle offen ([EXAKT-KLEIN](docs/fernziel/messung/EXAKT_KLEIN.md)). IDEEN ([Bericht](docs/fernziel/IDEEN_FABLE.md)): RL, RG (B), ZP (C). Kopplung (Kq): `CAN(4,6,4) ≥ 293` (B), `CAN(5,7,5) ≥ 3430` (B), `CAN(6,8,6) ≥ 49942` (C, [Bericht](docs/fernziel/R3_TQ_KOPPLUNG_686_OPUS.md)); [Orbits](docs/fernziel/messung/KONSTRUKTIV_464_OPUS.md) ≤ 327: nichts.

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

- R3/R4 `t = q`: Satz O `d ≥ 3,01·B/q²` (`q ≥ 48559`). `ω` ⇔ Lemma Z ⇐ KV-L ⇐ KV-U ⇐ KV-H (Implik. B). Z-T ([`TQ-ZT`](docs/ANSAETZE.md)): per. linear Rg. 4–7, KV-L Rg. ≤ 6, `C₁ < 2` aus (B). `TQ-SCHUBFACH` geparkt (B). [Bruen](docs/fernziel/R3_TQ_BRUEN_ASTRA.md): P1/P2 widerlegt (C). Lochschnitt: K widerlegt; [Naben](docs/fernziel/R3_TQ_KRITERIUM_B_NABEN_OPUS.md) per Spaltenwechsel, B_N ⇒ Z, Hindernis: Flächen `Θ(q)` (Nr. 211, B); K2 offen. MF/MF2 (B). [Über (a)](docs/fernziel/R3_TQ_UEBER_KLASSE_A_ASTRA.md) ([Gegenl.](docs/fernziel/R3_TQ_GEGENLESE_UEBER_A_OPUS.md) hält, Empf. B): M=1 im Fenster Masse bei αq≤m≤q−c√q. (ii) [Teilperm.](docs/ANSAETZE.md#teilpermutationen): Satz L, F; F1/F3/F4-A zweitgeprüft (DRAT, B); offen: Fenster, (R), nicht geradeneinfach.
- Böden ([`BODEN-ABGLEICH`](docs/fernziel/boden/BODEN_ABGLEICH.md)): 18 direkt, 37 abgeleitet, A3/M6 (Nachtrag); Issue später.
- Nach `#162`: 14 `P8_KORREKTUR`-Zellen nur auf Nachfrage; Ablage `(6,27,25)`, Paket B, `v < q` offen.
- `main` nur über PRs (seit 01.12. auch Codex)?
- Gegenlese Kopplung `q = 6` (Identitätsschranke P2)?
- Welcher Vorschlag von Sol (`SOL-3`) nach der Untergrenze?
- Korang-SDP ([Abnahme 2](docs/fernziel/R3_TQ_EXAKT_SDP2_ABNAHME_CLAUDE.md)): exakt `M ≤ 23` (`q = 7`), `M ≤ 32` (`q = 8`); SDP `≤ 0,51 q²` (`q ≤ 9`). SDP ≥ q²/12 (Satz U). `(2,8,4)` offen.

## Verweise

[Literatur](docs/LITERATURE.md), [Listen](data/INDEX.csv), [Läufe](docs/RUN_LOG.md), [Archiv bis 29.11.2026](docs/history/README.md).
