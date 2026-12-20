# Projektstatus (`STATUS.md`)

Stand 2026-12-20. Max. 4.000 Zeichen. [Ansätze](docs/ANSAETZE.md); [Regeln](RULES.md); [Index](docs/INDEX.md).

## Außen

Bei `chrispbsmolen/ca-tools` gemergt: `#101`, `#111`, `#113` (P8), [`#142`](https://github.com/chrispbsmolen/ca-tools/pull/142) (`k = q + 3`, `b735083`), [`#145`](https://github.com/chrispbsmolen/ca-tools/pull/145) `CA(1294336; 5, 18, 16)` (`e90bdbe`, `EXTERNAL.csv`), `#150` LIN-2D (`6746b24`, in Tabelle `@ 35de174`), [`#162`](https://github.com/chrispbsmolen/ca-tools/pull/162) LIN-2D extern (`91e0b66`, in Tabelle `@ cfbb2e7`).

## Ziele

1. Phase 8: [Rest](docs/p8rest/P8_REST_VORPRUEFUNG.md). Extern `#145`/`#162` auf [Zenodo](https://doi.org/10.5281/zenodo.24857967).
2. `M_3(R_3)`, `k = q + 3`: Paket B (`(6, 14, 11)`, `(6, 16, 13)`, über 50 MiB) nach dem Pilot; `P1`–`P11`.
3. Theorie: [THEOREMS](docs/THEOREMS.md) §0, [FELD](docs/FELD.md). Quadrate: `c = 1`, Lücke `O(q)`. `LIN2D-Q9-BRUEN`: `q=9`–104 `UNKNOWN` ([Lauf](docs/p8rest/LIN2D_Q9_EXAKT.md#nachtrag-lin2d-q9-bruen)). `M_3`: keine `c q^3` (`c > 1`); `m(13) >= 2964` (C.1). **`m_3(3)`:** `42 <= m_3(3) <= 43`; `M = 42`: 3 offen ([EXAKT-KLEIN](docs/fernziel/messung/EXAKT_KLEIN.md)). IDEEN ([Ber.](docs/fernziel/IDEEN_FABLE.md)): RL, RG (B), ZP (C). Blinde Ecken (277–279, B) geben `CAN(q,q+2,q)` ≥ 294/3459/50191 für q=4/5/6. Kq ausgereizt (226). ca-tools nimmt seit PR 295 Preprint-Untergrenzen (Zenodo) an; Einreichung gebündelt, Termin offen; [Orbits](docs/fernziel/messung/KONSTRUKTIV_464_OPUS.md) ≤ 327: nichts.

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

- R3/R4 `t = q` (Lemma Z, geradeneinfach): Unter (V) siehe 215, 241–242, 252–254. Offen 255/265. Teilkern-Ungleichung (283) und Reduktion auf Schichten (285): Lemma Z folgt aus `M_λ = o(qc_λ)` je Ankerschicht. Barrieren (271, 275), Reparaturgraph und Hall-Bilanz (272–276), Phantome q ≤ 7 (286–291), lineare Zeugenmodelle ausgeschlossen (292–294, 296, 297), Schichtstabilität unter `B = o(c)` (299, 300); alles B. Naben-Dichotomie (302, B): für nabenarme Arrays genügt konstanter Bruchteil (St); (St) für festes `c` belegt (307), im Fenster offen; Nabenarmut offen. 301–316 B (L_4-Grenze 4Q, Diagonale ab (1+ε)q, Ecke Faktor 4, R2 Faktor 2). R4: CAN(4,11,9) ≥ 6562 reproduziert (317; bekannt: Steinke 1992, Dür 1994). (ii) Teilperm.: offen Fenster, (R), `M > 1`.
- [Z-T](docs/fernziel/STAND_CODEX_12-20.md) (C) Potenzgewinn in Rang 7 und teils 8,. Lemma Z offen.
- Böden ([`BODEN-ABGLEICH`](docs/fernziel/boden/BODEN_ABGLEICH.md)): 18 direkt, 37 abgeleitet, A3/M6 (Nachtrag); Issue später.
- Nach `#162`: 14 `P8_KORREKTUR`-Zellen nur auf Nachfrage; Ablage `(6,27,25)`, Paket B, `v < q` offen.
- `main` nur über PRs (seit 01.12. auch Codex)?
- Welcher Vorschlag von Sol (`SOL-3`) nach der Untergrenze?
- Korang-SDP ([Abnahme 2](docs/fernziel/R3_TQ_EXAKT_SDP2_ABNAHME_CLAUDE.md)): exakt `M ≤ 23` (`q = 7`), `M ≤ 32` (`q = 8`); SDP `≤ 0,51 q²`, `≥ q²/12`. `(2,8,4)` offen.

## Verweise

[Literatur](docs/LITERATURE.md), [Listen](data/INDEX.csv), [Läufe](docs/RUN_LOG.md), [J4-Paare](docs/fernziel/R3_TQ_J4_ZW_464.md), [Archiv bis 29.11.2026](docs/history/README.md).
