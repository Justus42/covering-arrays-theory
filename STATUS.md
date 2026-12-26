# Projektstatus (`STATUS.md`)

Stand 2026-12-26. Max. 4.000 Zeichen. [Ansätze](docs/ANSAETZE.md); [Regeln](RULES.md); [Index](docs/INDEX.md); [Abnahme 2](docs/fernziel/R3_TQ_ABNAHME_2_CLAUDE.md) bis Nachtrag 227.

## Außen

ca-tools gemergt: `#101`, `#111`, `#113` (P8), [`#142`](https://github.com/chrispbsmolen/ca-tools/pull/142), [`#145`](https://github.com/chrispbsmolen/ca-tools/pull/145), `#150`, [`#162`](https://github.com/chrispbsmolen/ca-tools/pull/162); Zenodo [24857967](https://doi.org/10.5281/zenodo.24857967). Palomar: R1 PALOMAR-2026-12-08-000038 (Zenodo 24971487); **Satz K** [PALOMAR-2026-12-23-000114](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-23-000114&version=1) (combinatorics-lean `laguerre-arcs`). Beschluss 23.12.: erst forschen, dann wieder einreichen.

## Ziele

1. **R4 / MDS, Stärke 4:** Satz K (Nr. 357, Lean, registriert): Laguerre-Ebene ungerader Ordnung mit (q+1)-Bogen ⇒ q ≤ 5; kein OA(q⁴;4,q+2,q), q ≥ 7 ungerade.
2. **Stärke 5:** Code-Ausschluss unter (E) (Nr. 358, 359), Sternkriterium (360), Lokalform + Reduktion (D3) (364, B). Ohne (E) offen. Ausgeschlossen als Ebene über einem Dreierschnitt: PG(2,q), Hall(25) (362), alle Ebenen der Ordnung 9 (363). Geschlossen: Zählschranke (367: PG(2,8) erfüllt alle Zählstufen ohne Lokalform), „Schicht ⇒ desarguesch“ (368: Halbkörper, Coulter–Matthews 81). Offen: volle Lokalform (drei Familien je q−1 Schichten); (Z₂) q=49 ([HELIUM_Z49](docs/fernziel/HELIUM_Z49.md): Hauptsuche offen, symm. d≥3: 0/9 nicht-desarg., 7/9 voll).
3. **R3 / Lemma Z** (t = q, q + 2 Spalten): offen. Geschlossen u. a. Delsarte, Hall, Radius 4, Nelson, Stabilität zu Netzrückzügen, Zweig (b) (366: so stark wie Lemma Z), Mittelung V1 (Kappungsdecke C₁ = 2). Z-T Rang 7/8 mit Potenzgewinn (361, nur asymptotisch); KV-L leer für C₀ < 1/4 (365). Strang pausiert.
4. **mds-q9 (Lean):** t = 7 unter H7 (combinatorics-lean `#22`, CI grün); `#18`, `#22` geparkt bis zur Neuplanung.
5. Phase 8 / `M_3(R_3)`: unverändert ([P8-Rest](docs/p8rest/P8_REST_VORPRUEFUNG.md); Paket B, `P1`–`P11`). `42 <= m_3(3) <= 43` ([EXAKT-KLEIN](docs/fernziel/messung/EXAKT_KLEIN.md)); `LIN2D-Q9-BRUEN` `UNKNOWN`; Korang-SDP `(2,8,4)` offen; [Böden](docs/fernziel/boden/BODEN_ABGLEICH.md).

**MDS, obere Kante p = 11.** [Lokaler Test](docs/fernziel/MDS_LOKALTEST_P11_ASTRA.md) schließt Gruppenmatrizen mit induzierter Fünferrotation aus. Allgemeiner Fall offen, Gegenlese ausstehend.

## Gates

- `verifiers/` nur lesen: `sha256sum -c verifiers/SHA256SUMS` 3/3, `python3 verifiers/test_verifiers.py` 23/23, `git diff main -- verifiers/` leer.
- Geschützte Pfade ohne Diff: `verifiers/`, `submission/`, `staging/`, `results/phase7*`, `data/phase8_baer/`, `results/phase8_baer/`.
- Array gültig nur mit beiden Verifiern, SHA-256 und Log (`RULES.md` §3); Merge nach `main` erst danach und mit Freigabe (§4).
- Meldung nach außen mit Freigabe je Paket und Tages-Check 2a–2e (`RULES.md`, „Meldung nach außen“).
- Gegenlese aus anderer Modellfamilie als der Autor; B erst danach.

## Abbruchkriterien

- Positivkontrolle (Gate 0) nicht bestanden: kein Suchlauf.
- Vorhersage nicht kleiner als der Vergleichswert: kein Auftrag (`RULES.md` §4).
- Zeitlimit erreicht: „nicht gelaufen“, kein Befund.
- Kollision oder Unklarheit beim Tages-Check: nicht einreichen, melden.

## Offene Entscheidungen für Justus

- Stärke 5: Lokalform-Test an Halbkörper-Ebene 27 und Coulter–Matthews 81 (läuft), danach nächster Fable-Einsatz.
- Lemma Z: pausiert lassen oder Heliums Umbuchungstest (Nachtrag 225, Punkt 3)?
- mds-q9: Neuplanung (Stufe 5b-2, K7.2) und spätere Einreichung.
- R3/R4: getrennte Einträge; gemeinsamer nur, falls Lemma Z fällt.
- Phase 8: 14 `P8_KORREKTUR`-Zellen nur auf Nachfrage; Ablage `(6,27,25)`, Paket B offen.

## Verweise

[THEOREMS](docs/THEOREMS.md), [Literatur](docs/LITERATURE.md), [Läufe](docs/RUN_LOG.md), [Archiv bis 29.11.2026](docs/history/README.md).
