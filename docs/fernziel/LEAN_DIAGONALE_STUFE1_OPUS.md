# Lean-Bau Eintrag D (Diagonale `k = t + 2`), Stufe 1 (D1–D5)

02.01.2027 · Opus (Claude Code, Cloud-Sitzung) · Basis `main` @ `00ba44c` (nach Merge von #961).
Auftrag: [Bauplan](EINREICHUNG_CA_SCHRANKEN_BAUPLAN_OPUS.md) §§1.2, 3.1, Stufe 1.
Arbeitsrepo: `Justus42/combinatorics-lean`, [PR #23](https://github.com/Justus42/combinatorics-lean/pull/23), Branch `claude/diagonal-excess-stufe1`, Commit `650c70a`.
Kein Palomar-Submit. `docs/RUN_LOG.md`, `docs/THEOREMS.md`, `STATUS.md` nicht angefasst (Auftrag).

## Stand in einem Satz

Alle fünf Bausteine D1–D5 sind in Lean bewiesen: neun Sätze im Claim-Set, nur die Axiome `propext`, `Classical.choice`, `Quot.sound`. Die CI ist grün, der Palomar-Preflight ist `pass`.

## 1. Projekt `diagonal-excess`

Der Aufbau folgt `laguerre-arcs` und `bush-excess`: eigene Lake-Bibliothek, Toolchain `leanprover/lean4:v4.35.0`, Mathlib `v4.35.0`.

| Datei | Inhalt |
|---|---|
| `Challenge.lean` | Aussagen, nur Mathlib-Import; 154 Zeilen, 8 095 Bytes (Ziel ≤ 300 Zeilen / 32 KiB eingehalten); SHA-256 `bfe08afe…f9177c45` |
| `Solution.lean` | bindet die neun Sätze an `DiagonalExcess/Main.lean` |
| `DiagonalExcess/Defs.lean` | Definitionen der Challenge, wortgleich |
| `DiagonalExcess/Closed.lean` | **neu:** D2 und die Arithmetik von D4 |
| `DiagonalExcess/Main.lean` | Beweise `*_proof`; Brücken `Iff.rfl`/`rfl` zu `Can464.IsCoveringArray`, `Can464.R3Order.IsCoveringArray`, `Can464.lhsB2`, `Can464.dB2` |
| `DiagonalExcess/Cells.lean`, `Additional.lean` | Vergleichszellen aus der exakten B2-Form, nicht im Claim-Set |
| `Checks.lean` | 24 `#print axioms`: 9 Claim-Sätze, 4 Zellen, 6 portierte, 5 neue Hilfssätze |
| `Can464/` | Portierung aus `open-conjecture-targets` @ `0a3bfa5` (§2) |
| `tools/compare_statements.py` | Aussagen festgeschrieben. Prüft Challenge ↔ Defs ↔ Solution ↔ `comparator.json`, `Additional.lean` und die drei Definitionen gegen die kopierte `Can464/Challenge.lean`. Selbsttest: 28 Veränderungen, alle erkannt |
| `tools/can464-source.sha256` | fünf unverändert kopierte Dateien; die CI prüft sie (Schritt der Text-Gates, wie bei `bush-excess`) |
| `comparator.json`, `formalization.yaml`, `tools/pending-theorems.json` (leer), `README.md` | wie `laguerre-arcs` |

CI-Einbindung: `.github/lean-shards.json` erhält den Eintrag `diagonal-excess` ohne Shards. Der Workflow `lean.yml` bleibt unverändert; Plan, Gates und Schlussjob greifen automatisch. Das Stamm-README hat eine neue Tabellenzeile und einen überarbeiteten Preflight-Absatz.

## 2. Portierung (D1, D3, D5)

Quelle ist `Justus42/open-conjecture-targets`, `ziele/can-464/lean/Can464/` @ `0a3bfa5f1ec0f34bf03d36ab25c2ce988b2038c8`. Toolchain und Mathlib sind dort dieselben wie in combinatorics-lean (Manifest-Revision `56a0058` beider Projekte). **Es gab keine Versionshürde**: Die Abbruchregel kam nicht zum Tragen. `Can464` baute lokal im ersten Versuch (33 s).

- **Byte-gleich** (SHA-256 geprüft): `B2Chain.lean` (1410 Zeilen), `R3OrderChallenge.lean`, `R3OrderChain.lean`, `RangAllgemein.lean`, `RangBruecke.lean`.
- **Gekürzt, Modulname behalten**, damit die unveränderten Dateien bauen:
  - `Can464/Challenge.lean`: Nur die Definitionen `IsCoveringArray`, `lhsB2`, `dB2` bleiben. Die sechs Sätze mit `sorry` sind entfernt, weil das Sorry-Gate `sorry` nur im Statement-Modul des Projekts zulässt.
  - `Can464/Solution.lean`: Die sechs `example`-Vergleiche mit diesen entfernten Sätzen sind gestrichen.
  - Beide Dateiköpfe sagen das. Die Quell-SHA-256 stehen im Projekt-README.
- **Wortlaut der Sätze unverändert.** Nur die Binder stehen jetzt hinter dem Doppelpunkt (`theorem b2_bound : ∀ (t q N : ℕ), …`). Bei `lower_bound`, `upper_bound` und `upper_bound_explicit` ist der Rumpf der Propositionen `LowerBound`, `UpperBound`, `UpperBoundExplicit` wörtlich übernommen. Die Gleichheit prüft Lean über die Bindungen in `Main.lean`.
- `RankLabelChain` (#65) wird nicht gebraucht: (L2) läuft über `RangBruecke.exists_coveringArray`.

## 3. Bewiesene Sätze (Claim-Set, `comparator.json`)

Alle im Namensraum `DiagonalExcess`, Datei `Solution.lean`:

| Teil | Lean-Name | Aussage | Beweis |
|---|---|---|---|
| D1 | `b2_bound` | `t ≥ q ≥ 2`, jedes `CA(N; t, t+2, q)`: `q^t ≤ N` und `dB2 t q ≤ q · lhsB2 t q (N − q^t)` | `Can464.Solution.b2_bound` |
| D1 | `lhsB2_strictMonoOn` | `lhsB2 t q` streng wachsend auf `x ≥ 0` | `Can464.Solution.lhsB2_strictMonoOn` |
| D2 | `excess_ge_fB2` | `fB2 q t ≤ (N − q^t)/q^t`, `fB2 q t = (q−1)(t+1−q)/(q·C(t+1,2) + t+1−q)` | neu: `Closed.linear_b2`, `Closed.excess_ge_fB2` |
| D2 | `fB2_le_max` | `t ≥ q ≥ 2`: `fB2 q t ≤ (q−1)/(2q²−q+1)` | neu: `Closed.fB2_le_max` |
| D2 | `fB2_at_max` | Gleichheit bei `t = 2q−2` und `t = 2q−1` | neu: `Closed.fB2_at_max` |
| D3 | `lower_bound` | (L1): `q ≥ 2`, `r ≥ 2`, `t ≥ 2q−2`, `CA(N; t, t+r, q)`: `q^t(q−1) ≤ (2q²−q+1)(N − q^t)` | `Can464.R3Order.lowerBound` |
| D4 | `excess_ge_middle` | Nr. 313, erster Teil: `q ≥ 3`, `q ≤ t ≤ 2q−2`: `(t−q+1)/(3q²) ≤ (N − q^t)/q^t` | neu: `Closed.middle_le_fB2` + D2 |
| D5 | `upper_bound` | (L2), `q = s+1`, `|K| = s`, `r ≥ 1` | `Can464.R3Order.upperBound` |
| D5 | `upper_bound_explicit` | (L3): `N − q^t ≤ q^t((1+1/s)^r · s/(s−1) − 1)` | `Can464.R3Order.upperBoundExplicit` |

Neue Beweise (D2, D4), kurz:
- `linear_b2`: Aus B2 folgt mit `q·y ≤ x`, `q J − u s = (t+1)(q t − 2s)/2 ≥ 0` und `J r (s − r) ≥ 0` die Ungleichung `q^t (q−1)(t+1−q) ≤ (q J + t+1−q) x`. Benutzt wird `q t − u s = u − q`, wie in R3_DIAGONALE (D2).
- `fB2_le_max`: Die Differenz ist `(q−1)(q/2)(t − (2q−2))(t − (2q−1))`. Für ganze `t` ist sie `≥ 0`, Fallunterscheidung `t ≤ 2q−2` oder `t ≥ 2q−1`.
- `middle_le_fB2`: Aus `2J = t(t+1) ≤ (2q−2)(2q−1)` folgt für den Nenner `≤ (q−1)(2q²−q+1) ≤ 3q²(q−1)`.
  - Der Weg ist ein anderer als Dots „Nenner ≤ 2q³, q − 1 ≥ 2q/3“.
  - Er braucht `q ≥ 3` nicht.
  - Die Challenge behält `3 ≤ q` trotzdem, um Nr. 313 wörtlich abzubilden (in `fidelity` vermerkt).

`Additional.lean` (nicht im Claim-Set; exakte B2-Form mit `Can464.Solution.x0_bound`, Daten per `decide +kernel`):

| Satz | Zelle | Vergleich (Bauplan §2.3) |
|---|---|---|
| `ca_4_6_4_ge_278` | `CAN(4,6,4) ≥ 278` | = can-464 Glied 12 |
| `ca_5_7_4_ge_1128` | `CAN(5,7,4) ≥ 1024 + 104` | Tabelle laut GDR +4 |
| `ca_5_7_5_ge_3295` | `CAN(5,7,5) ≥ 3125 + 170` | = can-464 Glied 13 |
| `ca_6_8_6_ge_48501` | `CAN(6,8,6) ≥ 46656 + 1845` | CKRS §8: 47 952; Nr. 225 (nicht in Lean): 49 942 |

## 4. CI-Lauf

[Lauf 53216661556](https://github.com/Justus42/combinatorics-lean/actions/runs/53216661556), `pull_request` auf `650c70a`, 23:31–23:50 UTC, **success**. Alle Jobs sind grün: plan, gates ×4, base, 7 mds-q9-Shards und final ×4.

Job `final (diagonal-excess)`:
- `Build completed successfully (9061 jobs)`, `lake build --no-build` ohne Neubau.
- Axiom-Gate: `OK, 24 lines checked, axioms only propext, Classical.choice, Quot.sound`.
- Sorry-Gate: `Challenge.lean: 9 sorry, expected 9`, sonst keines.
- `compare_statements` und der Selbsttest sind OK, `sha256sum -c tools/can464-source.sha256` 5/5, kein `native_decide`.
- `check-lean-sources` ist OK (454 Dateien).

Das Projekt hat keine Shards. Es wurde im Lauf also vollständig aus den Quellen gebaut (nur der Mathlib-Cache kam von außen). Damit ist der Lauf für `diagonal-excess` einem `fresh`-Lauf gleichwertig.

Volles Build-Log (RULES §7):

| Datei | SHA-256 (gz) | SHA-256 (Klartext, wie im CI-Log) |
|---|---|---|
| [`versuche/lean-diagonale-stufe1-lauf1-build.txt.gz`](../../versuche/lean-diagonale-stufe1-lauf1-build.txt.gz) | `42ad751085e9be585257b431d2abeb9fe76f6600dff34dd71a6b68ca6f50700d` | `117ff517f6706641f14630f6d8416076d4295a5987a68c3ea8649addc5f4565d` |
| [`versuche/lean-diagonale-stufe1-lauf1-closing.txt.gz`](../../versuche/lean-diagonale-stufe1-lauf1-closing.txt.gz) | `4f1901dddd8e5b5e8799408b1d636504a72bd1f942e7c33257f23e894ea65d85` | `49c96e08b9f0271210db49750af0c493c5eabfa26035a8fa943707fde075b155` |

Lokal (Cloud-Container) ebenfalls grün: `lake build` mit 9067 Jobs, inklusive `Checks` mit 24 Axiomlisten.

## 5. Palomar-Preflight

Workflow `.github/workflows/palomar-preflight.yml` mit der neuen Eingabe `entry`:
- `bush-excess` ist Standard. `request_id` und `options` sind textgleich zum bisherigen Aufruf.
- `diagonal-excess` ist neu: `diagexcess01`, `diagonal-excess/comparator.json`, `project_path: diagonal-excess`, `diagonal-excess/formalization.yaml`.
- Der Job `report` schreibt den Mechanik-Bericht ins Log. Das Muster stammt aus dem offenen PR #18 (mds-q9).
- Ausgelöst wurde **erst nach grüner CI**, per `workflow_dispatch` auf dem Branch.

[Lauf 53218966682](https://github.com/Justus42/combinatorics-lean/actions/runs/53218966682), Commit `650c70a`, Pipeline `e54accd`, Profil `palomar-standard-v1`: **`status: pass`**, `stage: complete`, `errors: []`, `warnings: []`.

| Phase | Zeit | RSS |
|---|---|---|
| trusted-cache | 52 s | 8,2 GiB |
| solution-build | 42 s | 2,5 GiB |
| solution-export | 12 s | 1,2 GiB |
| comparator | 34 s | 0,5 GiB |
| con-ron (`--verified`) | 6 s; `accepted 28973 declarations`, 1. Versuch | 0,2 GiB |
| NanoDa | 7 s; `accepted` | 0,2 GiB |

- Job `verify` insgesamt: 6 min 3 s. Reserve zum Budget von 19 800 s: über 98 %.
- Challenge laut Bericht: 154 Zeilen, 8 095 Bytes, nur `Mathlib`, `trust_level: high`.
- Lizenz: Apache-2.0 erkannt. ORCID geprüft.

Bericht im Repo: [`versuche/lean-diagonale-stufe1-preflight1-report.json`](../../versuche/lean-diagonale-stufe1-preflight1-report.json), SHA-256 `6496911bf4d49349e7591357e5a973523ec3e014192bbb1ef1aebbf3a5d7b54a`.

## 6. Offene Punkte für Stufe 2 und vor einer Einreichung

1. **D6 Eckenschranke (6)** aus Nr. 315 ([R3_TQ_ECKE_ASTRA](R3_TQ_ECKE_ASTRA.md)), Schätzung 1 500–3 000 Zeilen:
   - Richtungszählung;
   - Kopie in Dreierschnitte mit Verlust `≤ 8(q−1)R`;
   - Klassen `g, r, s, z`, Identität (4), Schranke (5).
   Dazu kommt ein eigener Satz in `Challenge.lean` und `compare_statements.py`.
2. **Zusammenführen mit PR #18.** Beide PRs ändern `palomar-preflight.yml` nach demselben Muster. Wer zuerst gemergt wird, bestimmt die Basis. Danach werden die `entry`-Optionen vereinigt (Konflikt nur in `options` und im `case`-Block).
3. **Claim-Set.** Sollen die Zellen aus `Additional.lean` in den Eintrag? Der Bauplan §2.3 sagt, D1/D2 sollen die Tabellenwerte tragen; `b2_bound` mit Monotonie trägt sie formal schon.
4. **Metadaten vor einer Einreichung:**
   - Johnson–Entringer 1989 und Chateauneuf–Kreher 2002 sind nur als Hintergrund genannt und nicht im Original geprüft (in `formalization.yaml` so vermerkt).
   - Kokkala et al. (Fall `q = 6`) fehlt noch in `sources`.
   - Der Credit für B2 folgt der Herkunftszeile der Prosakette: Entwurf von einem OpenAI-GPT-Modell über OpenRouter (Sitzung „Astra“), Lean von Claude. Der Bauplan nennt dagegen „Claude/ChatGPT“; vor der Einreichung abgleichen (RULES §8).
   - Schlusslesung der Beschreibung durch ein zweites Modell.
5. **Gegenlese der neuen Aussagen D2/D4.** Die Beweise prüft der Kernel. Offen ist die Treue der Aussagen zur Prosa, insbesondere: `fB2` als `ℚ`-Bruch, Nenner positiv für `t ≥ q`.
6. Vor einer Einreichung einen `fresh`-Lauf der CI auf dem Einreichungs-Commit machen (README der Wurzel). Für dieses Projekt ohne Shards ist der Unterschied nur formal.

## HANDOVER

```text
branch: combinatorics-lean claude/diagonal-excess-stufe1 (PR #23); covering-arrays-theory claude/hopeful-sagan-xctyn9
commit: combinatorics-lean 650c70a; covering-arrays-theory siehe PR (Bericht + versuche/)
target: Lean Eintrag D (Diagonale k = t + 2), Stufe 1 D1–D5
ergebnis: bewiesen DiagonalExcess.{b2_bound, lhsB2_strictMonoOn, excess_ge_fB2, fB2_le_max, fB2_at_max,
  lower_bound, excess_ge_middle, upper_bound, upper_bound_explicit}; Additional: 278 / 1128 / 3295 / 48501
ergebnis: Axiome nur propext, Classical.choice, Quot.sound (24 Listen); kein sorry außer Challenge (9/9); kein native_decide
ergebnis: CI 53216661556 success; Preflight 53218966682 pass (verify 6 min 3 s, con-ron accepted 28973, NanoDa accepted)
live_record: nichts eingereicht (Auftrag: kein Palomar-Submit)
run_log_last3: (unverändert, Auftrag) EINREICHUNG-CA-BAUPLAN | STAERKE5-FLOCK-TRANSPORT | MDS-P11-KREISTEILUNGSPHASEN
gate_status: sha256sum -c verifiers/SHA256SUMS 3/3 OK; git diff origin/main -- verifiers/ leer
files: combinatorics-lean: 24 neu (diagonal-excess/), 3 geaendert (.github/lean-shards.json, .github/workflows/palomar-preflight.yml, README.md)
files: covering-arrays-theory: 4 neu (dieser Bericht, versuche/lean-diagonale-stufe1-lauf1-{build,closing}.txt.gz, -preflight1-report.json); geschuetzte Pfade: leer
deviations: Can464/Challenge.lean und Can464/Solution.lean gekürzt (sorry-Sätze bzw. deren example-Vergleiche entfernt);
  D4 behält q ≥ 3, Beweis braucht es nicht; Preflight-Workflow nach Muster PR #18 (Merge-Konflikt mit #18 zu lösen)
deviations: Budget: keine Suche; lokale Builds ~2 min, CI 20 min, Preflight 6 min
unverified: Literaturangaben Johnson–Entringer, Chateauneuf–Kreher (nicht im Original, Belegart: Sekundärzitat)
repro: cd diagonal-excess && lake exe cache get && lake build; python3 -I tools/compare_statements.py --self-test;
  Challenge.lean SHA-256 bfe08afe2eb504269a98a3d41dcd1a8b62da8dd9895cd0534d596518f9177c45
decision_question: Stufe 2 (D6, Eckenschranke (6), Schätzung 1 500–3 000 Zeilen) beauftragen: ja/nein?
decision_question: Zellen 278/1128/3295/48501 ins Claim-Set (Tabellenwerte im Eintrag) oder in Additional lassen?
decision_question: Reihenfolge PR #18 / PR #23 (beide ändern palomar-preflight.yml)?
```
