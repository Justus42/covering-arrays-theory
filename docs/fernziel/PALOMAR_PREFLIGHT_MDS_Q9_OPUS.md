# Palomar-Preflight für mds-q9 (Stand `t ≤ 6`): Messung

**Stand:** 22.12.2026, Claude (Opus). Auftrag „Claude Code (Opus 5.5, high) – combinatorics-lean: Palomar-Preflight für mds-q9 (Stand t ≤ 6) messen“.

**Grundlage:**
- Nachtrag 196 (`R3_TQ_ABNAHME_2_CLAUDE.md` auf Branch `claude/abnahme-668`, PR #670, noch nicht in `main`) und `LEAN_MDS_Q9_K71_SCHLANK_OPUS.md` (PR #668, ebenfalls noch nicht in `main`)
- `PalomarRegistry/PalomarSubmission` am Commit `e54accd4d2753bddebc7a485cad6f6ca73ec6df5`: `verification-profile.json`, `README.md`, `scripts/verify_submission.py`, `checker-revisions.json`
- `PalomarRegistry/PalomarPolicy`, `CONTRIBUTING.md` (Stand `c5f30d3`, 22.12.2026)
- `Justus42/combinatorics-lean` `main` = `70f98e0` (Stufen 1–4, K4–K6)

**Lean-Teil:** `Justus42/combinatorics-lean`, Branch `claude/confident-carson-bco9v1`, gemessener Commit `091dcd2`. Keine Lean-Beweise und keine Zertifikate geändert. Neu sind nur Eintragsdateien (Statement-Datei, Solution-Module aus reinen Importen, Comparator-Konfigurationen, `formalization.yaml`) und der Workflow.

**Messgerüst:** [`scripts/fernziel/palomar_preflight_mds_q9/`](../../scripts/fernziel/palomar_preflight_mds_q9/) mit den Mechanik-Berichten der Läufe (`reports/*.json`) und den lokalen Logs (`local/`).

**Bei Palomar ist nichts eingereicht.** Gemessen wurde mit dem wiederverwendbaren Workflow `submission.yml@e54accd`, Profil `palomar-standard-v1`, aufgerufen aus `combinatorics-lean`. Der Workflow hat keinen Palomar-Zustand und keine Credentials. `bush-excess` bleibt der einzige Eintrag.

## Ergebnis in Kürze

- **`t ≤ 6` läuft durch.** Der echte Preflight auf dem ganzen Stand besteht in `palomar-standard-v1` (GitHub-Runner, 4 CPU, 16 GB): Lauf [`51141232477`](https://github.com/Justus42/combinatorics-lean/actions/runs/51141232477), `status: pass`, `stage: complete`.
  - Sieben Sätze verglichen: Stufe 1, `isCode_rep7/6/5`, K4 unter B7, K5 unter B6, K6 unter B5.
  - Lean-Kernel (im Comparator) und **con-ron haben akzeptiert**, im ersten Versuch und ohne Retry: 27 294 Deklarationen in 1 621 s.
  - NanoDa ist an seiner 30-min-Kappe abgebrochen. Das ist nur eine Warnung, keine Ablehnung.
- **Zeiten des Gesamtlaufs** (Mechanik-Bericht, `resource_usage`):

  | Phase | Wandzeit | CPU | Spitze RSS |
  |---|---|---|---|
  | Bau `PalomarT6.Solution` (frisches `.lake`, Mathlib aus Cache) | 3 384 s (56 min) | 11 927 s | 11,8 GiB |
  | Export | 105 s | 88 s | 5,7 GiB |
  | Comparator (Vergleich + Lean-Kernel-Replay, einfädig) | **8 071 s (2 h 15 min)** | 8 017 s | 3,4 GiB |
  | con-ron (`--jobs=2`, Kappe 3 600 s) | **1 621 s (27 min)** | 3 211 s | 3,2 GiB |
  | NanoDa (beratend, Kappe 1 800 s) | 1 800 s, abgebrochen | 6 650 s | 5,5 GiB |
  | Summe aller Phasen | **15 046 s von 19 800 s** | | |

  Der Job lief 4 h 15 min von 350 min. Reserve: 4 754 s (24 %) im Budget, 1 979 s (55 %) in der con-ron-Kappe.
  Auf einem langsameren Runner, wie dem des K6-Laufs, schrumpft die Budgetreserve auf ≈ 13 % (§3.3).
- **Teilmessungen** (eigene Läufe je Schritt, alle `pass`):

  | Teil | Bau | Comparator | con-ron | NanoDa | Spitze RSS |
  |---|---|---|---|---|---|
  | Stufe 1 | 36 s | 6 s | 1 s | 1 s | 2,5 GiB |
  | K4 | 333 s | 636 s | 144 s | 180 s | 5,2 GiB |
  | K5 | 1 006 s | 819 s | 210 s | 380 s | **13,4 GiB** |
  | K6 | 4 466 s | 7 240 s | 1 781 s | 1 800 s, abgebrochen | 12,0 GiB |

- **Der Engpass ist nicht con-ron, sondern der einfädige Lean-Kernel-Replay im Comparator.** Er braucht das Fünffache von con-ron: 54 % des Gesamtlaufs gegenüber 11 %.
- **Faustregel, gemessen** (lokal, gleiche con-ron-Binärdatei wie Palomar):
  - con-ron-CPU ≈ **0,29–0,34 × Lean-Modulzeit** der Zertifikate. Das gilt für K4, K5, K6 und den Gesamtstand gleichermaßen.
  - Der Lean-Replay braucht ≈ **0,6 × Lean-Modulzeit**, einfädig.
  - con-leche ist hier **1,8× langsamer** als con-ron.
  - Je MB Export streut die Zeit stark, von 2,6 bis 14 CPU-s/MB. Das MB ist kein brauchbares Maß (§4).
- **Urteil.**
  - **`t ≤ 6` passt in `palomar-standard-v1`.** Es bleiben 13–24 % Reserve im Budget (je nach Runner) und 50–55 % in der con-ron-Kappe. Knapp ist der Speicher beim Bau: im K5-Lauf 13,4 GiB, das sind 90 % der Schwelle `memory_high` (14,8 GiB).
  - **`t = 7` (Nachtrag 196: 66–84 CPU-h) passt in keine Stufe.** Das gilt auch für die Betreiber-Stufen AWS und BAIF. con-ron (1 h, `--jobs=2`) und con-leche (3 h) haben in `verify_submission.py` **feste Kappen, unabhängig vom Profil**. Hochgerechnet bräuchte con-ron 8–12 h und con-leche 15–22 h. Der einfädige Lean-Replay bräuchte 41–61 h, mehr als die 23 h der AWS-Stufe (§5).

## 1. Der Eintrag (Schritt 1)

### 1.1 Dateien (`combinatorics-lean`, Ordner `mds-q9/`)

| Datei | Inhalt |
|---|---|
| `PalomarT6/Challenge.lean` | Statement-Datei, importiert nur Mathlib; 762 Zeilen, 81 581 Byte. Erzeugt von `tools/gen_palomar_t6.py`; `--check` vergleicht bytegleich |
| `PalomarT6/Solution.lean` | Solution-Modul des Gesamteintrags: nur `public import` von `Solution`, `Chain/Reps7Ok`, `T4`, `Reps6Ok`, `T5`, `Reps5Ok`, `T6`; keine eigene Deklaration |
| `PalomarT6/S1.lean`, `K4.lean`, `K5.lean`, `K6.lean` | Solution-Module der Teilmessungen, ebenso nur Importe |
| `palomar-t6/comparator.json` | sieben Sätze: `MdsQ9.mds_q9_of_length_eleven`, `MdsQ9.Chain.isCode_rep7`, `…no_code_t4_of_B7`, `…isCode_rep6`, `…no_code_t5_of_B6`, `…isCode_rep5`, `…no_code_t6_of_B5`; Axiome nur `propext`, `Quot.sound`, `Classical.choice` |
| `palomar-t6/comparator-{s1,k4,k5,k6}.json` | Teilmengen derselben Sätze, gleiche Statement-Datei |
| `palomar-t6/formalization.yaml` | Metadaten v0.4, als **Preflight-Eintrag, nicht zur Einreichung** gekennzeichnet. KI-Transparenz nach RULES §8: Wer welche zentrale Idee beigetragen hat, ist wörtlich aus `mds-q9/formalization.yaml` übernommen und um den Preflight-Eintrag ergänzt. Gardiners MIT-Code ist als Quelle genannt, weil er über Satz D in Stufe 1 eingeht. Palomars eigener Validator (`submission_contract.load_formalization_metadata` @ `e54accd`) nimmt die Datei an, ebenso die Läufe (`formalization`, `provenance` ohne Fehler) |
| `lakefile.toml` | neue Bibliothek `PalomarT6`, **nicht** in `defaultTargets`; der CI-Workflow `lean.yml` baut sie also nicht mit |
| `scripts/check-lean-sources.py` | prüft jetzt auch Statement-Dateien unter `*/palomar-*/comparator*.json` (Grenzen 1 000 Zeilen, 100 KiB) |

Die Sätze werden unter den Namen ihrer Beweismodule verglichen (`MdsQ9.Chain.no_code_t4_of_B7` usw.), nicht unter den Aliasen in `Additional.lean` (`MdsQ9.no_code_eleven_t4_of_B7`). So brauchen die Teilmessungen keine neuen Deklarationen.

### 1.2 Warum die Statement-Datei Kopien enthält

Der Comparator (`Lake/Check/Compare.lean` in v4.35.0) verlangt, dass jede Konstante, die ein verglichener Satz benutzt, in Challenge und Solution **identisch** ist. Verglichen wird die ganze `ConstantInfo`, einschließlich der Hilfsbeweise in Definitionen wie `dec` (`Nat.mod_lt _ (by norm_num)`).

Deshalb kopiert `gen_palomar_t6.py` die Definitionen wörtlich:
- `IsCode`, `MdsConjectureQ9`, `CodeEquiv` aus `Defs.lean`;
- `dgt9`, `dec`, `ofList` aus `Chain/Words.lean`;
- die Datenlisten `rep7W00 … rep7`, `rep6W00 … rep6`, `rep5W00 … rep5` aus `Chain/Reps7/6/5.lean`.

Geändert sind nur die Zeilenumbrüche in den Zahlenlisten. Alle fünf Läufe haben den Vergleich bestanden.

### 1.3 Offene Frage: Wie formuliert man die bedingten Aussagen? (nicht entschieden)

K4, K5 und K6 sind **Implikationen**: B7 ⇒ kein `(11, 9⁴, 8)`-Code, ebenso für B6 und B5. Die Hypothese nennt die Vertreterlisten als Daten. Für den Preflight habe ich die bestehende Form unverändert übernommen (Variante A), weil sie den gemessenen Export bestimmt. Ob sie für eine Einreichung taugt, entscheidet Justus. Die Varianten:

| Variante | Formulierung | Statement-Datei | Einordnung |
|---|---|---|---|
| **A** (gemessen) | Hypothese als Prämisse, Vertreterdaten (11 + 15 + 56 Codes, 6 642 Zahlen) wörtlich in der Challenge | 81,6 KB / 762 Zeilen: unter der harten Grenze (100 KiB / 1 000 Zeilen), über der Warnschwelle (32 KiB / 300). Palomar warnt: „exceeds the preferred 32 KiB / 300-line review surface“ | Policy §2.1 verlangt, dass „material hypotheses“ sichtbar sind. Hier sind sie es samt Daten. Policy §1: Ob „Kein Code unter einer Klassifikationshypothese“ den Forschungstest besteht, entscheidet die Redaktion |
| B | Vertreter als `definition_names` (Löcher), Daten nur in der Solution | klein | Policy §2.3: Die Redaktion „may reject a definition that makes the result vacuous“. Mit frei wählbaren Vertretern wird die Hypothese durch eine unvollständige Liste trivial falsch, die Aussage also leer. **Nicht empfehlenswert** |
| C | nur Stufe 1 (`mds_q9_of_length_eleven`) einreichen, K4–K6 erst mit dem Hauptsatz | klein | unbedingt, aber ohne die Rechenarbeit von K4–K6 |
| D | erst `mds_q9` (HP ⇒ E) einreichen: dann sind B4–B7 Beweisdaten, die Challenge enthält nur HP (11 Quadrate) | wie heute `Challenge.lean` | Ziel des Bauplans; braucht `t = 7` (§5) |

Hinweis zu A für später: Die 96 Vertreter von H4 bzw. B4 (96 × 81 Wörter der Länge 6) passen nicht zusätzlich in 100 KiB. Eine Variante A mit B4-Daten ist also nicht möglich. Für D ist das egal, dort sind es Beweisdaten.

Nicht gemessen (der Preflight rendert nicht): Die gerenderte Challenge-Seite darf höchstens 8 MiB groß sein (Policy §2.2). Mit 6 642 Zahlliteralen, je mit Typinformation, ist das bei A ungeprüft.

## 2. Workflow (Schritt 2)

`.github/workflows/palomar-preflight.yml` hat jetzt die `workflow_dispatch`-Eingabe `entry`:
- `bush-excess`: Standard. Die Werte sind unverändert: `request_id: bushexcess01`, dieselben `options`.
- `mds-q9-t6`, `mds-q9-s1`, `mds-q9-k4`, `mds-q9-k5`, `mds-q9-k6`.

Der Ablauf:
- Ein Job `select` setzt `request_id` und `options`.
- Der Aufruf `uses: …submission.yml@e54accd` ist unverändert.
- Ein neuer Job `report` lädt das Artefakt `mechanical-report-<id>` desselben Laufs. Er schreibt einen Auszug in die Job-Zusammenfassung und das ganze JSON zwischen Markern ins Log. So lässt sich der Bericht über die Log-API lesen. Der direkte Artefakt-Download ist aus dieser Session gesperrt (Blob-Host nicht freigegeben).

Ausgelöst hat die Session per `POST …/actions/workflows/palomar-preflight.yml/dispatches` auf den Branch. Eine Handaufgabe für Justus entfällt.

`bush-excess` mit der neuen Datei habe ich **nicht** erneut laufen lassen. Die Werte sind textgleich zum alten Aufruf (siehe Diff), ein Kontrolllauf kostet rund 6 min. Siehe Entscheidungsfragen.

## 3. Messung auf GitHub (Schritt 3)

### 3.1 Läufe

Alle am Commit `091dcd2`, Profil `palomar-standard-v1`, Pipeline `e54accd`, Toolchain `leanprover/lean4:v4.35.0` (`eb6cafb`). Runner `ubuntu-24.04`, `effective_cpus: 4.0`, 16,76 GB. con-ron stammt aus v4.37.0-rc2 (`ef724495…`), wie es `checker-revisions.json` vorgibt.

| Lauf | Eintrag | Ergebnis | con-ron | NanoDa |
|---|---|---|---|---|
| [`51141232477`](https://github.com/Justus42/combinatorics-lean/actions/runs/51141232477) | `mds-q9-t6` (`mdsq9t6all01`) | pass | accepted, 27 294 Dekl., 1. Versuch | capacity (Timeout 1 800 s), Warnung |
| [`51141247200`](https://github.com/Justus42/combinatorics-lean/actions/runs/51141247200) | `mds-q9-s1` (`mdsq9s1only1`) | pass | accepted, 8 748 Dekl. | accepted |
| [`51141172975`](https://github.com/Justus42/combinatorics-lean/actions/runs/51141172975) | `mds-q9-k4` (`mdsq9k4only1`) | pass | accepted, 12 249 Dekl. | accepted |
| [`51141264471`](https://github.com/Justus42/combinatorics-lean/actions/runs/51141264471) | `mds-q9-k5` (`mdsq9k5only1`) | pass | accepted, 12 509 Dekl. | accepted |
| [`51141282092`](https://github.com/Justus42/combinatorics-lean/actions/runs/51141282092) | `mds-q9-k6` (`mdsq9k6only1`) | pass (Phasensumme 15 511 s) | accepted, 20 142 Dekl. | capacity (Timeout 1 800 s), Warnung |

Bei keinem Lauf gab es einen Retry über con-leche: `kernel_attempts` enthält jeweils genau einen con-ron-Versuch mit `status: accepted`, `reason: complete`. Fehler gab es keine (`errors: []`).

### 3.2 Auszug aus dem Mechanik-Bericht des Gesamtlaufs (`reports/t6.json`)

```text
status: pass   stage: complete   phase: verification   checked_at: 2026-12-22T23:09:24Z
execution_profile: palomar-standard-v1   pipeline_commit: e54accd4d2753bddebc7a485cad6f6ca73ec6df5
comparator: mds-q9/palomar-t6/comparator.json (solution_module PalomarT6.Solution, 7 theorem_names)
challenge.bytes: 81581   source.bytes: 46982784   mathlib_cache: available
phase              wall_s   user_s   sys_s  max_rss_GiB
trusted-cache        50.3     55.8    32.0     8.23
solution-build     3384.3  11927.2   566.2    11.82
solution-export     105.0     88.3     3.2     5.65
comparator         8070.5   8016.8    54.9     3.38
second-kernel      1621.4   3210.5    30.5     3.24
nanoda             1800.2   6650.0   401.5     5.45   (returncode -15)
kernel_attempts:
  con-ron  accepted complete budget 3600  "con-ron: accepted 27294 declarations (--verified)"
  nanoda   failed   capacity budget 1800  "worker resource ceiling reached while running nanoda_bin (exit 143, result timeout)"
warnings:
  configured Challenge source exceeds the preferred 32 KiB / 300-line review surface
  advisory NanoDa could not check the proof (failed: capacity); this is not a rejection, and retrying
  will not change it. Lean's kernel and con-ron accepted.
comparator_log_tail: "Lean default kernel accepts the solution / Your solution is okay!"
```

Alle vier con-ron-Versuche melden zusätzlich: „2 declarations hoisted ahead of the pinned Nat operations they ground: Nat.mul._f, Nat.mul“. Das ist ein Hinweis von con-ron, kein Fehler; der Status ist jeweils `accepted`.

### 3.3 Streuung zwischen Runnern (K6 gegen Gesamtlauf)

Der Lauf nur für K6 war langsamer als der Gesamtlauf, obwohl der Gesamtlauf K6 enthält:

| Phase | K6 allein | `t ≤ 6` gesamt | Verhältnis |
|---|---|---|---|
| Bau, Wand / CPU | 4 466 s / 15 646 s | 3 384 s / 11 927 s | 1,32 / 1,31 |
| Comparator | 7 240 s | 8 071 s (davon K4 + K5 ≈ 1 455 s) | ≈ 1,09 gegen 6 616 s |
| con-ron, Wand / CPU | 1 781 s / 3 522 s | 1 621 s / 3 211 s | 1,10 |
| Phasensumme | 15 511 s | 15 046 s | |

`observed_host` ist bei beiden gleich: 4 CPU, 16,76 GB, `ubuntu-24.04`. Das CPU-Modell steht nicht im Bericht. Die Abweichung kommt also vom Runner (Hardware oder Nachbarlast), nicht vom Eintrag. Bei 10–30 % Streuung schrumpft die Reserve von `t ≤ 6`:
- **Budget:** Läuft der Gesamtstand auf einem Runner wie dem von K6, schätze ich ≈ 17 200 s, also 13 % Reserve.
- **con-ron:** ≈ 1 790 s, also 50 % Reserve.

Ein Feld `resource_summary` oder `timings` hat der Bericht bei `e54accd` nicht. Die Zeiten stehen je Phase in `resource_usage`: Prozessmessung plus cgroup-Eintrag `…:cgroup` mit `memory_peak_bytes`. `summ.py` fasst sie zusammen.

## 4. Teilmessungen und Zerlegung (Schritt 4)

Der Gesamtstand läuft durch. Die Teilmessungen dienen hier der Zerlegung und der Hochrechnung, nicht als Ersatz.

### 4.1 Lokal nachgemessen

Gemessen in einem Container mit 4 CPU und 15 GiB, ohne Sandbox. con-ron und con-leche sind die Binärdateien aus `lean-4.37.0-rc2-linux.tar.zst`; die SHA-256 sind gleich `checker-revisions.json`. Exporte mit `leanexport` v4.35.0 und denselben Zielnamen wie Palomar (`comparator_export_targets`).

| Teil | Export | Dekl. | con-ron Wand / CPU | con-leche Wand | Lean-Replay (leanchecker) | Lean-Modulzeit der Zertifikate |
|---|---|---|---|---|---|---|
| Stufe 1 | 42,7 MB | 8 748 | 1,3 s / 2,2 s | – | – | – |
| K4 | 135,1 MB | 12 249 | 180 s / 352 s | 316 s | 723 s | 1 202 s |
| K5 | 74,6 MB | 12 509 | 215 s / 420 s | 387 s | – | 1 257 s |
| K6 | 251,3 MB | 20 142 | 1 820 s / 3 558 s | – | > 7 200 s (abgebrochen¹) | 11 326 s |
| `t ≤ 6` | 384,9 MB | 27 294 | 2 368 s / 4 628 s | – | – | 13 961 s (mit Rest) |

- ¹ Der lokale `leanchecker` auf K6 wurde nach 7 200 s ohne Ergebnis beendet (Zeitgrenze der Session für Hintergrundbefehle). Das passt zu GitHub: Comparator K6 7 240 s, lokal ≈ 1,14× langsamer, also ≈ 8 250 s erwartet.
- Die Lean-Modulzeit ist die Summe der `Built …`-Zeiten des lokalen Vollbaus (`part_times.py`). Der Vollbau dauerte 3 588 s Wand und 13 497 CPU-s.
- Lokal ist con-ron 1,0–1,5× langsamer als auf dem Runner: K4 180 gegen 144 s, K5 215 gegen 210 s, `t ≤ 6` 2 368 gegen 1 621 s.
- Der Lean-Replay ist lokal 1,14× langsamer: K4 723 gegen 636 s.

### 4.2 Kennzahlen

- **con-ron-CPU je Lean-Modulsekunde:**
  - K4 0,29, K5 0,33, K6 0,31, `t ≤ 6` 0,33.
  - Das ist das stabile Maß. Es misst dieselbe Kernelarbeit (`decide +kernel` auf `Nat`-Bitmasken, `ecTo`-Ketten) in einer zweiten Implementierung.
- **Lean-Replay je Lean-Modulsekunde** (einfädig):
  - lokal K4 0,59;
  - auf dem Runner `t ≤ 6`: 8 071 / 13 961 = 0,58, K5 0,65, K6 0,64.
- **con-leche / con-ron:** 1,75 (K4) und 1,80 (K5). Das ist anders als im Vierfarben-Eintrag, wo con-leche schneller war (Palomar-Kommentar: 6 057 s gegen 1 120 s).
- **Je Zertifikatssatz** (`decide +kernel`-Sätze im Abschluss, gezählt im Quelltext):
  - K4: 405 Sätze (Cert/K4 136, Radius/K42 258, Reps7Ok 11), 0,87 con-ron-CPU-s je Satz.
  - K5: 318 Sätze (269 + 34 + 15), 1,32 s je Satz.
  - K6: 4 758 Sätze (Cert/K6 1 795, Cert/K62 2 883, Reps5Ok 71, Reps46Ok 9), 0,75 s je Satz.
- **Je Knoten** (für K7.1, Einheit von Nachtrag 195/196): con-ron ≈ 0,31 × Lean-Kernelzeit je Knoten. Für den gepackten Checker (2,0–2,3 ms je Knoten lokal) sind das ≈ 0,6–0,8 ms CPU je Knoten in con-ron.
- **Je MB Export:** K4 2,6, K5 5,6, K6 14,2, `t ≤ 6` 12,0 CPU-s/MB. Das MB ist dominiert vom Mathlib-Anteil (Stufe 1 allein 42,7 MB, 1 s) und von großen Datentabellen (Radius K42). Für Hochrechnungen taugt es nicht.
- **Speicher:**
  - con-ron höchstens 3,2 GiB.
  - Lean-Replay höchstens 3,4 GiB.
  - Spitze ist der **Bau**, weil Lake vier Module parallel baut: K5-Lauf 13,4 GiB, Gesamtlauf 11,8 GiB, je nach Reihenfolge.

## 5. Folgerung (Schritt 5)

### 5.1 Einreichung `t ≤ 6`

**Passt in `palomar-standard-v1`, mit Zahlen:**

| Grenze | Wert | Verbrauch | Reserve |
|---|---|---|---|
| Budget `execution_budget_seconds` | 19 800 s | 15 046 s (Phasen); ≈ 17 200 s auf langsamem Runner (§3.3) | 24 % (13 %) |
| Job `job_timeout_minutes` | 350 min | 255 min | 27 % |
| con-ron-Kappe `min(3 600, (Rest − 60)/2)` | 3 600 s (voll gewährt) | 1 621 s | 55 % |
| Speicher `memory_high` (95 %) | 14,8 GiB | 11,8 GiB (Gesamt), 13,4 GiB (K5-Teil) | 10–20 % |

- Produktiv nimmt Palomar `palomar-namespace-16x32-v1` (16 CPU / 32 GiB). Dort wird der Bau schneller und der Speicher unkritisch. Comparator-Replay und con-ron (`--jobs=2`) bleiben gleich lang, weil sie nicht mit den CPUs skalieren.
- Auf einem schnellen Runner passen etwa **+30 % Kernelarbeit**, auf einem langsamen etwa +15 %. Mehr nicht: Der Comparator-Replay allein ist schon 41 % des Budgets.
- **Risiko Speicher** (nur Standardprofil): Der K5-Lauf lag bei 90 % von `memory_high`. Ein Bau mit ungünstiger Reihenfolge kann gedrosselt werden oder mit OOM enden. Palomar wertet das als Kapazitätsfall; eine 32×64-Wiederholung bekommen nur freigeschaltete Konten.
- NanoDa bricht beim Gesamtstand an seiner Kappe ab. Das ist beratend, eine Ablehnung ist es nicht. Der Eintrag nennt dann nur con-ron als unabhängigen Kernel.

### 5.2 `t = 7`

Grundlage ist Nachtrag 196 (LEAN_MDS_Q9_K71_SCHLANK_OPUS.md): `t = 7` schlank ≈ **66–84 CPU-h** Lean-Kernelzeit (lokal), dort gegenüber ≈ 3,2 h für `t ≤ 6`. Ich habe für `t ≤ 6` 3,9 h Modulzeit gemessen. Die Gesamtarbeit für `t ≤ 7` ist also das **F = 18–27-Fache** von `t ≤ 6`:
- untere Grenze: (3,9 + 66) / 3,9 ≈ 18;
- obere Grenze: (3,2 + 84) / 3,2 ≈ 27.

Linear hochgerechnet aus dem Gesamtlauf auf dem Runner:

| Phase | `t ≤ 6` gemessen | `t ≤ 7` hochgerechnet | Grenze | Urteil |
|---|---|---|---|---|
| Bau (4 CPU) | 3 384 s | 17–25 h Wand (60–90 CPU-h) | Budget 5,5 h (Standard) | passt nicht |
| Lean-Replay im Comparator (einfädig) | 8 071 s | **41–61 h** | 5,5 h; AWS/BAIF 23 h | passt **in keiner Stufe** |
| con-ron (`--jobs=2`) | 1 621 s | **8–12 h** | **1 h fest**, in jeder Stufe | „declined: capacity“ |
| con-leche (×1,8) | – | **15–22 h** | **3 h fest** | „declined“ ⇒ `palomar.second_kernel_inconclusive` |

- **Urteil `t = 7`: passt nicht.** Auch die Betreiber-Stufe reicht nicht.
  - Die Kappen von con-ron (`CON_RON_REPLAY_SECONDS = 3600`, `CON_RON_JOBS = 2`) und con-leche (`CON_LECHE_REPLAY_SECONDS = 3 h`) sind Konstanten in `verify_submission.py` @ `e54accd`. Sie hängen nicht vom Profil ab.
  - Mehr CPUs helfen weder diesen beiden noch dem einfädigen `leanchecker` im Comparator.
  - Nach Policy §2.4, Punkt 7, hält der Lauf bei `second_kernel_inconclusive` an, „for Palomar to examine, and maintainers retry it by hand“. `t = 7` in Lean braucht also eine **Absprache mit den Palomar-Betreibern** (Zulip, #Palomar) über Kernel-Kappen und Laufzeit, nicht nur die AWS-Stufe.
- **Was passen würde** (gleiche Raten):
  - In die feste con-ron-Kappe (2 CPU-h bei 2 Jobs) passt Kernelarbeit von höchstens ≈ **2,2 × `t ≤ 6`**, mit con-leche-Rückfall ≈ 3,7×.
  - Für `t = 7` hieße das ≤ ≈ 5–10 CPU-h statt 66–84, also **Faktor 8–15 weniger**.
  - Dazu muss der Lean-Replay in das Budget der gewählten Stufe passen: Standard ≈ 1,2 ×, AWS/BAIF ≈ 9 × `t ≤ 6`.
- Damit bleiben die Wege aus Nachtrag 196, Punkte 2–3:
  - ein mathematisch anderer Weg mit Faktor ≥ 10 weniger Kernelarbeit;
  - eine Absprache mit den Betreibern;
  - oder `t ≤ 6` in Lean einreichen und `t = 7` rechnergestützt (B-r) außerhalb von Palomar.

## 6. Grenzen der Messung

- Je Teil gibt es **einen** Lauf, keine Wiederholung. Wie stark die Runner streuen, zeigt der K6-Teil (§3.3): Er allein lief langsamer als der Gesamtstand, der K6 enthält. Rechnet man den Gesamtlauf mit den Faktoren des K6-Runners hoch, kommt man auf ≈ 17 200 s, also 13 % Reserve statt 24 %.
- Die Hochrechnung für `t = 7` ist linear in der Kernelarbeit und übernimmt die 66–84 CPU-h aus Nachtrag 196, also ungeprüft. Die Kernelarbeit von K7.1 hat eine andere Form (lange `ecTo`-Ketten mit gepackten Zählern). Dafür habe ich keine eigene con-ron-Messung gemacht. Die Faktoren 0,29–0,34 sind für alle drei Kettenschritte gleich, das spricht für Übertragbarkeit.
- Die Lean-Modulzeit ist eine Wandzeit je Modul bei 4 parallelen Jobs. Sie entspricht der „lokalen“ Zeit aus Nachtrag 195/196, nicht der reinen Kernelzeit.
- Der Preflight rendert die Challenge nicht (8-MiB-Grenze, §1.3) und prüft keine redaktionellen Fragen.
- Die fünf Läufe liefen gleichzeitig auf getrennten Runnern (Start 18:54–18:55 UTC) und beeinflussen sich nicht.

## Entscheidungsfragen

1. **Formulierung der bedingten Sätze** (§1.3):
   - A: Daten in der Challenge, so gemessen. 81,6 KB, Warnung „review surface“; Redaktion offen.
   - B: Löcher. Nicht empfohlen, Risiko „vacuous“.
   - C: nur Stufe 1.
   - D: warten auf `mds_q9`.

   Vorhersage: Mechanisch bestehen A, C und D. Vorhersage zu B: Der Comparator nimmt B an, die Redaktion sehr wahrscheinlich nicht.
2. **`t = 7`** (§5.2):
   - a) Betreiber anfragen (Zulip) mit den Zahlen aus §5.2;
   - b) anderen Weg suchen mit Ziel ≤ 5–10 CPU-h Lean-Kernel für `t = 7`;
   - c) `t ≤ 6` in Lean, `t = 7` rechnergestützt außerhalb.

   Tabellenwerte für `t ≤ 7`: con-ron 8–12 h gegen 1 h, Replay 41–61 h gegen 5,5 h bzw. 23 h.
3. **Kontrolllauf `bush-excess`** mit dem neuen Workflow (6 min): vor dem Merge ja oder nein?
4. **CI:** `tools/gen_palomar_t6.py --check` in `lean.yml` aufnehmen? Ich habe `lean.yml` nicht angefasst, weil parallel der Auftrag „CI aufteilen“ läuft (Branch `claude/brave-albattani-28jduz`).

## HANDOVER

```text
branch: claude/confident-carson-bco9v1 (covering-arrays-theory); claude/confident-carson-bco9v1 (combinatorics-lean, PR #18)
commit: combinatorics-lean 091dcd2 (gemessen), d73e1a1 (README); covering-arrays-theory siehe PR
target: Palomar-Preflight mds-q9, Stand t <= 6 (Stufe 1, isCode_rep7/6/5, K4/K5/K6 unter B7/B6/B5)
ergebnis: t <= 6 pass in palomar-standard-v1 (Lauf 51141232477): Phasen 15 046 / 19 800 s, Bau 3 384 s 11,8 GiB,
  Comparator 8 071 s, con-ron accepted 27 294 Dekl. 1 621 / 3 600 s ohne Retry, NanoDa capacity (beratend);
  t = 7 (66-84 CPU-h): con-ron 8-12 h gegen 1 h fest, con-leche 15-22 h gegen 3 h fest, Replay 41-61 h -> keine Stufe
live_record: keiner
run_log (letzte 3, unverändert): T4-ZWEI-SCHICHTEN, GEGENLESE-T4-BUENDEL, LEAN-MDS-Q9-STUFE5A
gate_status: verifiers SHA 3/3 OK, git diff origin/main -- verifiers/ leer; kein Array
files: neu docs/fernziel/PALOMAR_PREFLIGHT_MDS_Q9_OPUS.md, scripts/fernziel/palomar_preflight_mds_q9/ (18 Dateien) /
  geaendert keine / geschuetzte Pfade: leer (THEOREMS, RUN_LOG, STATUS, FERNZIEL unverändert);
  combinatorics-lean: neu mds-q9/palomar-t6/ (6), mds-q9/PalomarT6/ (6), tools/gen_palomar_t6.py;
  geaendert palomar-preflight.yml, check-lean-sources.py, mds-q9/lakefile.toml, README.md, mds-q9/README.md
deviations: bei Palomar nichts eingereicht (Auftrag); bush-excess mit neuem Workflow nicht nachgelaufen;
  Formulierung der bedingten Sätze nicht entschieden (Variante A nur gemessen); je Eintrag ein Lauf;
  con-leche nur lokal (K4, K5); leanchecker K6 lokal nach 7 200 s abgebrochen; lean.yml nicht geändert;
  Budget: 5 GitHub-Läufe parallel ca. 4,4 h Wanduhr, lokal ca. 6 h Rechnung, gesamt ca. 7 h Wanduhr
unverified: t = 7-Hochrechnung linear, 66-84 CPU-h aus Nachtrag 196 übernommen (C); Übertragbarkeit der con-ron-Rate
  auf gepackte K7.1-Ketten (C); Runner-Reserve 13 % aus einem K6-Lauf geschätzt (C); 8-MiB-Renderlimit (ungeprüft)
repro: gh api -X POST repos/Justus42/combinatorics-lean/actions/workflows/palomar-preflight.yml/dispatches
  -f ref=claude/confident-carson-bco9v1 -f 'inputs[entry]=mds-q9-t6'; reports/t6.json
  SHA-256 6da76464514c523e6b45f919e339c17aaca8ab2e1323ff0ab7f23fd4f6d66d77
decision_question: (1) Formulierung A/B/C/D (Vorhersage mechanisch: A, C, D pass; B pass, Redaktion vermutlich nein;
  A 81,6 KB Warnung); (2) t = 7: a) Betreiber anfragen (con-ron 8-12 h gegen 1 h), b) anderer Weg <= 5-10 CPU-h,
  c) t <= 6 Lean + t = 7 B-r; (3) bush-excess-Kontrolllauf (6 min) vor Merge; (4) gen --check in lean.yml
```
