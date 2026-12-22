# Lean-CI in mehrere Jobs teilen (combinatorics-lean)

**Stand:** 22.12.2026, Claude (Opus). Auftrag „Claude Code (Opus 5.5, high) – combinatorics-lean: Lean-CI in mehrere Jobs teilen“, mit Nachtrag nach Stufe 5a ([`LEAN_MDS_Q9_STUFE5A_OPUS.md`](LEAN_MDS_Q9_STUFE5A_OPUS.md) §6, Nachtrag 195: Cache je Shard erlaubt, `lake build --no-build` als harte Prüfung, Volllauf `fresh`, Pilot an K6).

**Lean-Teil:** `Justus42/combinatorics-lean`, Branch `claude/brave-albattani-28jduz`, Commits `a5a3be8`, `75d2dc7`, `0140704` ([PR #14](https://github.com/Justus42/combinatorics-lean/pull/14)). Geändert sind nur `.github/` (Workflow, drei Composite-Actions, Shard-Liste), das Hilfsskript `scripts/lean-ci-plan.py` und zwei README-Abschnitte. Keine Lean-Datei, kein Zertifikat, keine Aussage.

**Grundlage der Zeiten:** Lauf `51052746247` des alten Workflows (Commit `6a42ab2`, inhaltsgleich mit `main` = `70f98e0`: 0 Dateien Unterschied), Modulzeiten aus seinem `build.txt` (SHA-256 `d303ac02…b0c7`).

## Ergebnis in Kürze

- **Geteilt:** Der Workflow baut jetzt in 13 Jobs (Graph §1). Auf `main` lief bisher ein Job mit 87 min 25 s. Der längste Job dauert jetzt 13 min (Shard `k62-n`). Ein Volllauf hat einen kritischen Pfad von rund 31 min, ein Lauf mit Cache von rund 16 min. Dazu kommt die Wartezeit auf GitHub-Läufer, heute 1–14 min je Job.
- **Alle Gates gleich streng:** Die bisherigen Gates sind wortgleich übernommen und laufen im Abschluss-Job auf dem Gesamtstand (§3). Dazu kommen drei neue Prüfungen:
  - kein Neubau außerhalb der eigenen Gruppe;
  - `lake build --no-build` muss über das ganze Projekt ohne Neubau durchgehen;
  - jede Meldung der Teilbauten muss im Gate-Log stehen.
- **Nachweise** (§4, §5):
  - Frisch-Lauf `51115962885` (`fresh: true`): grün.
  - Cache-Lauf `51127363866`: grün.
  - Negativkontrolle `51127384507`: rot, in beiden Projekten Axiom- und Sorry-Gate.
  - `#print axioms`, `sorry`-Meldungen, alle 30 bzw. 25 Meldungen und die Statement-Prüfung stimmen mit dem alten Lauf `51052746247` überein.
- **Pilot W2 an K6 trägt (§6):** Im Cache-Lauf hatte jeder der 7 Shards einen exakten Cache-Treffer und baute 0 Module (Build-Schritt 5–9 s), obwohl die Basis im selben Lauf frisch gebaut wurde. `lake build --no-build` meldet „All targets up-to-date“. W1 (240 min) ist nicht nötig. Die Zeitgrenze ist je Shard einstellbar.
- **Abweichung:** K4 und die Radiusmodule sind kein eigener Shard. Die Importe erzwingen, dass sie vor K5/K6/K6.2 fertig sind (§2). Drei Alternativen stehen in §2 zur Entscheidung.

## 1. Job-Graph

```
plan ─┬─ gates  (je Projekt: Quellregeln + Text-Gates, frühes Rot)
      ├─ base   (je Projekt mit Shards: alles, was Shards importieren; immer frisch)
      │    └─ shard (Matrix aus .github/lean-shards.json; Start: base-Artefakt + eigener Cache)
      └──────────── final (je Projekt: base + alle Shards entpacken, Abschlussgruppe bauen,
                           `lake build --no-build` über das ganze Projekt, dann alle Gates)
```

- **Weitergabe im Lauf:** Jeder bauende Job packt genau die Dateien seiner Module (`.olean`, `.olean.server`, `.olean.private`, `.ilean`, `.ir`, `.trace`, `.hash`, `ir/*.c`) als `tar.zst` und lädt sie als Artefakt `lean-part.<projekt>.<teil>` hoch (Aufbewahrung 1 Tag). Der Abschluss lädt per Muster und prüft, dass genau die geplanten Teile da sind und keine Datei in zwei Teilen liegt.
- **Cache zwischen Läufen (Nachtrag):** nur je Shard, `actions/cache`. Schlüssel `lean-<projekt>-<shard>-v1-<D>-<S>`: `S` = SHA-256 über Namen und Quellen der Shard-Module, `D` = SHA-256 über `lean-toolchain`, `lake-manifest.json`, `lakefile.toml`, `scripts/lean-ci-plan.py` und die Quellen aller (transitiv) importierten Projektmodule. Rückfall auf einen älteren Eintrag desselben Shards; Lake baut dann jedes Modul neu, dessen Eingaben sich geändert haben. Der Basisjob hat keinen Cache.
- **`fresh: true`:** liest keinen Shard-Cache (füllt ihn aber). Der Mathlib-Cache (`lake exe cache get`) bleibt wie bisher in jedem bauenden Job. Im README (Abschnitt „CI“) steht: Vor jeder Palomar-Einreichung muss ein Volllauf mit `fresh: true` auf dem eingereichten Commit grün sein.
- **Ein Fehler in irgendeinem Job macht den Lauf rot.** Scheitert `base` oder ein Shard, wird `final` von mds-q9 rot (Schritt „Partial builds … each must have succeeded“); `final` von bush-excess läuft unabhängig weiter.

## 2. Gruppen und warum K4 und Radius in `base` liegen

`scripts/lean-ci-plan.py` liest die Importe aller Module und bildet aus der Shard-Liste drei Gruppen: Shards (Muster), `base` (alles, was Shard-Module importieren und in keinem Shard liegt), `final` (der Rest). Jeder Aufruf prüft vorher und bricht ab bei: Muster ohne Treffer, Modul in zwei Shards, Shard-Modul importiert Modul eines anderen Shards, `base`-Modul importiert ein Shard-Modul.

**Abweichung von Anforderung 3 (K4 als Matrix-Job): nicht sauber möglich, im PR begründet.** Die Importe sind geschichtet: `MdsQ9.Chain.Step` (importiert von den Zertifikaten von K5, K6 und K6.2) importiert `MdsQ9.Chain.T4`; `T4` importiert alle K4-Zertifikate und `MdsQ9.Radius.Main`, und `Radius.Main` alle Radiusmodule. Das Skript meldet das selbst (`base module MdsQ9.Chain.T4 imports MdsQ9.Cert.K4.Iso`, `base module MdsQ9.Radius.Main imports MdsQ9.Radius.K75.All`). K4 und die Radiusmodule liegen deshalb in `base` (zusammen rund 25 Modulminuten, `base` gesamt 35,2). Alternativen für Justus:
- (a) so lassen; `base` braucht 10,5 min.
- (b) zweite Shard-Welle im Workflow (Welle 1: K4, Radius; Zwischenjob `T4`, `Step`; Welle 2: K5–K6.2). Spart rund 5 min Rechnung, kostet einen Job-Takt mehr (Setup rund 1,5 min, Warteschlange); lohnt erst, wenn `base` deutlich wächst.
- (c) in Lean: die allgemeinen Teile von `Step.lean` ohne `T4` (eigenes Modul). Das ist eine Lean-Änderung und nicht Teil dieses Auftrags.

**Aufteilung mds-q9** (Modulzeiten aus Lauf `51052746247`, 4 Kerne je Job):

| Gruppe | Muster | Module | Modulzeit |
|---|---|---|---|
| `base` | (aus den Importen) | 73 | 35,2 min |
| `k5` | `MdsQ9.Cert.K5.*` | 30 | 25,8 min |
| `k6-a` | `MdsQ9.Cert.K6.[CUSE]0[0-9]*` (Spezies 00–09) | 74 | 41,1 min |
| `k6-b` | `MdsQ9.Cert.K6.[CUSE][12][0-9]*` (10–29) | 43 | 42,2 min |
| `k6-c` | `MdsQ9.Cert.K6.[CUSE][345][0-9]*` (30–55) | 52 | 49,0 min |
| `k62-a` | `MdsQ9.Cert.K62.[CUSE][012]*` | 39 | 54,9 min |
| `k62-b` | `MdsQ9.Cert.K62.[CUSE][34]*` | 22 | 27,7 min |
| `k62-n` | `MdsQ9.Cert.K62.N*` (Zählschritt) | 33 | 49,4 min |
| `final` | Rest: `Challenge`, `Solution`, `Additional`, `Checks`, `K6.All`, `K62.All`, `T5`, `T6`, `Reps6Ok`, `Reduction.*`, 11 × `Can464.*` | 22 | 2,9 min |

bush-excess hat keine Shards: alle 30 Module bauen im Abschluss-Job, wie bisher in einem Job.

**Neuer Shard** (README `mds-q9`, Abschnitt „CI“): ein Eintrag `{"name": "k7-a", "modules": ["MdsQ9.Cert.K7.[CUSE]0[0-9]*"]}` in `.github/lean-shards.json`, optional `"timeout"` (Minuten, Vorgabe 90, höchstens 240 = W1). `python3 scripts/lean-ci-plan.py summary [altes build.txt]` prüft die Liste und zeigt die Modulzeit je Gruppe. Der Workflow bleibt unverändert.

## 3. Strenge: was gleich blieb, was dazukam

**Wortgleich übernommen** (maschinell verglichen mit `main:.github/workflows/lean.yml`): Negativkontrolle, Axiom-Gate, Sorry-Gate, die sechs Text-Gates (can-464- und bush-excess-Kopien, Statements + `--self-test`, Radius byte-gleich, Ketten-Zertifikate MANIFEST + byte-gleich, `native_decide`-Verbot) und das Setup (elan, Versionen, `lake exe cache get`). Die Text-Gates liegen in `.github/actions/lean-text-gates` und laufen zweimal: früh im Job `gates` und im Abschluss-Job auf dem Gesamtstand. Quellregeln (`check-lean-sources.py`) ebenso zweimal.

**Neu dazugekommen:**
1. **Nur eigene Module gebaut** (`check-built`): Jeder Teiljob scheitert, wenn Lake ein Modul außerhalb seiner Gruppe baut (also das `base`-Artefakt oder den Cache nicht annimmt). Im Abschluss gilt das für die Abschlussgruppe.
2. **`lake build --no-build`** über das ganze Projekt (Nachtrag): Exit 3, sobald irgendein Modul neu gebaut werden müsste. Lokal mit Lean 4.35.0 an einem Testprojekt geprüft (positiv: „All targets up-to-date“, Exit 0; negativ: „target is out-of-date and needs to be rebuilt“, Exit 3). Sein Log ist das `build.txt`, auf dem Axiom- und Sorry-Gate laufen: Lake gibt dabei die gespeicherten Meldungen jedes Moduls wieder („Replayed“).
3. **Wiedergabe vollständig** (`check-replay`): Jede Meldung (info/warning/error mit `.lean`-Position) eines Moduls, das in einem Teiljob oder in der Abschlussgruppe gebaut wurde, muss in `build.txt` mindestens so oft stehen. Damit kann kein `sorry` eines Shards verloren gehen, auch wenn Lake nicht wiedergäbe.
4. Disjunktheit und Vollständigkeit der Artefakte (siehe §1).

## 4. Läufe und Zeiten

Alle Läufe sind manuell gestartet (`workflow_dispatch`) auf dem Branch `claude/brave-albattani-28jduz`.
- **Gesamt:** Start bis Ende, mit Wartezeit auf Läufer.
- **Pfad:** Summe der Jobzeiten auf dem längsten Weg (plan → base → längster Shard → final).
- **Summe:** alle Jobzeiten zusammen.

| Nr. | Lauf | Commit | Art | Ergebnis | Gesamt | Pfad | Summe |
|---|---|---|---|---|---|---|---|
| 1 | `51094099315` | `a5a3be8` | erster Entwurf: ohne Cache, `final` mit vollem `lake build` | grün | 87:54 | 30:49 | 108 min |
| 2 | `51108224631` | `75d2dc7` | `fresh` | abgebrochen (danach `final` auf 30 min gesetzt) | – | – | – |
| 3 | `51115962885` | `0140704` | `fresh: true` (maßgeblich) | **grün** | 62:47 | 31:19 | 101:34 |
| 4 | `51127363866` | `0140704` | normal, Cache aus Lauf 3 | **grün** | 46:33 | 15:40 | 33:19 |
| 5 | `51127384507` | `0140704` | `negative_control: true` | **rot** | 54:04 | – | – |
| alt | `51052746247` | `6a42ab2` | ein Job | grün | 87:25 (Job) | 87:25 | 87:25 |

**Einzel-Jobzeiten, Lauf 3:** min:s; Build-Schritt in Klammern; „n/n“ heißt: n Module gebaut, n geplant.

| Job | Zeit | Job | Zeit |
|---|---|---|---|
| `plan` | 0:12 | `shard k6-a` | 11:20 (9:02, 74/74) |
| `gates` mds-q9 / bush-excess | 2:31 / 0:08 | `shard k6-b` | 10:17 (8:27, 43/43) |
| `base` mds-q9 | 12:23 (10:41, 73/73) | `shard k6-c` | 11:09 (9:14, 52/52) |
| `shard k5` | 8:41 (6:44, 30/30) | `shard k62-a` | 12:49 (10:28, 39/39) |
| `shard k62-b` | 10:04 (8:07, 22/22) | `shard k62-n` | 13:00 (10:54, 33/33) |
| `final` bush-excess | 3:16 (30/30) | `final` mds-q9 | 5:44 (Abschlussgruppe 1:22, 22/22; `--no-build` 0:10) |

- **Je Job fest:** rund 1,5 min für elan und `lake exe cache get`, im Abschluss-Job zusätzlich 2 min für die Text-Gates.
- **Lauf 4 (Cache):**
  - `base` 8:36 (73/73);
  - jeder Shard 1:47–2:19, Build-Schritt 5,4–9,0 s, 0 Module gebaut;
  - `final` mds-q9 4:35, bush-excess 3:20.
- **Warteschlange:** Gleichzeitig liefen meist nur 2–5 Jobs, einzelne Jobs warteten bis 14 min. In den beiden sichtbaren Repos lief sonst nichts. Ursache nicht geprüft (Läuferzuteilung bei GitHub oder Läufe in anderen Repos des Kontos).

**Volle Build-Logs** (RULES §7) liegen in diesem Repo: je Teiljob `build.txt`, im Abschluss `closing.txt` und `build.txt`, mit SHA-256 je Teil im Kopf.
- `versuche/lean-ci-aufteilung-lauf3-build.txt.gz`, SHA-256 `2e5b9f089fb758f19dc27551e6c0a41e6f2a25363e705d5083ef13de883c5df6`. Darin `build.txt` von `final (mds-q9)`: SHA-256 `94a5078de21f73d4251886b601d8c305a0eb1bd5161604199553bd10ff31a406`.
- `versuche/lean-ci-aufteilung-lauf4-build.txt.gz`, SHA-256 `af7767bdd7cb2b1d1af9e39ae8c81d7b96720415b3331f4a8ad168cd432fe1b3`.

## 5. Vergleich mit dem alten Workflow (gleicher Lean-Stand)

Lauf `51052746247` des alten Workflows lief auf `6a42ab2`. Dessen Baum ist identisch mit `main` = `70f98e0` (GitHub-Vergleich: 0 Dateien). PR #14 ändert keine Lean-Datei; der Lean-Stand ist also derselbe. Verglichen wurde mit `scripts/lean-ci-plan.py` (Funktion `messages`) und `cmp`:

| | alt | Lauf 3 (`fresh`) | Lauf 4 (Cache) | Lauf 1 |
|---|---|---|---|---|
| mds-q9: `#print axioms`-Zeilen | 22 | 22, gleich | 22, gleich | 22, gleich |
| mds-q9: `declaration uses sorry` | 2 (`Challenge.lean`) | gleich | gleich | gleich |
| mds-q9: alle Meldungen (Multimenge) | 30 | gleich | gleich | gleich |
| mds-q9: Ausgabe `compare_statements.py` + `--self-test` | 49 Zeilen | zeilengleich | – | zeilengleich |
| bush-excess: Axiomzeilen / sorry / Meldungen | 9 / 6 / 25 | gleich | gleich | gleich |
| bush-excess: Statement-Prüfung | 127 Zeilen | zeilengleich | – | – |
| Axiom-Gate / Sorry-Gate | OK / OK | OK / OK | OK / OK | OK / OK |

- Es unterscheiden sich nur die Lake-Jobnummern (`[9054/9440]` statt `[9056/9440]`) und das Schlusswort: `All targets up-to-date` statt `Build completed successfully`.
- In Lauf 1 enthielten die Schrittlogs zwei Markierungszeilen des Läufers (`##[end-action …]`) aus der Composite-Action. Ohne diese Zeilen ist die Ausgabe gleich.

## 6. Pilot W2 an K6: nimmt Lake Shard-Oleans ohne Neubau an?

**Ja, ohne Neubau.** Dafür gibt es drei Belege:
1. **Im Lauf** (Läufe 1, 3 und 4): Der Abschluss-Job entpackt Basis und 7 Shards, insgesamt 366 Module. Er baut nur die 22 Module der Abschlussgruppe (`check-built`). Danach geht `lake build --no-build` über alle 9440 Lake-Jobs durch (Läufe 3 und 4). In jedem Shard-Job wurde die Basis aus dem Artefakt angenommen: gebaut wurden nur die eigenen Module, z. B. „43/43“.
2. **Über Läufe hinweg** (Lauf 4): Jeder Shard hatte einen exakten Cache-Treffer und baute **0** Module. Die Basis wurde in Lauf 4 frisch gebaut, war also nicht dieselbe Datei wie in Lauf 3. Die Basis-Oleans sind demnach über Läufe deterministisch genug: Lake vergleicht Hashes, nicht Zeitstempel.
3. **Lokal, Lean 4.35.0, Testprojekt:**
   - Oleans in einer frischen Kopie mit neueren Quellzeitstempeln und geänderter `lakefile.toml` (Negativkontrolle): kein Neubau, Meldungen wiedergegeben.
   - Eine Kommentaränderung in einem Modul baut nur dieses Modul neu (frühes Abschneiden über den Olean-Hash).
   - `--no-build` gibt Exit 3, wenn ein Modul fehlt.

Grenzen des Piloten:
- Gemessen ist nur der Fall „unveränderte Quellen“. Den Rückfall auf einen älteren Cache-Eintrag (Shard teilweise geändert) habe ich nicht in der CI gemessen. Lake baut dann die Module mit geänderten Eingaben neu; das ist der lokal geprüfte Mechanismus.
- K7.1-Oleans werden laut Stufe 5a vermutlich mehrere GB groß (nicht gemessen). Die K6-Caches belegen 517 MB von 10 GB.

## 7. Grenzen und Speicher

- Zeitgrenze: `base` 90 min, jeder Shard `matrix.timeout` (Vorgabe 90), `final` 30 min (gemessen 5 min 18 s), `gates` 30 min, `plan` 10 min. W1 (240 min) ist nicht nötig, solange W2 trägt; je Shard per `"timeout"` möglich.
- RSS ≤ 6 GiB je Modul: unverändert. Jeder Job läuft auf demselben Läufertyp (4 Kerne, 16 GB) mit Lakes Parallelität wie vorher; die Module selbst sind unverändert. Der Workflow misst RSS weiterhin nicht.
- Größen (`tar.zst`): Artefakte `base` 54 MB, Shards 30–99 MB, zusammen 572 MB je Lauf. Die 7 Shard-Caches belegen 517 MB (Grenze 10 GB je Repo).

## 8. Abweichungen und offene Punkte

1. **K4 und Radius in `base` statt als Shard** (§2), mit Alternativen (a)–(c). Nicht still abgeschwächt: Das Skript weist jede solche Lage ab.
2. **Anforderung 2** (kein Cache zwischen Läufen) ist durch den Nachtrag gelockert. Umgesetzt ist der Cache nur je Shard. Die Basis wird immer frisch gebaut; ein Basis-Cache würde rund 7 min sparen, ist aber nicht verlangt.
3. **W1.1** aus Stufe 5a (`set_option Elab.async false` in `gen_chain.py`) ist nicht umgesetzt: Das wäre eine Änderung am Erzeuger, also außerhalb von `.github/` und den Hilfsskripten.
4. **RSS** misst der Workflow weiterhin nicht, wie bisher. Die Grenze von 6 GiB je Modul ist unverändert eine Bauregel.
5. **Nicht in der CI gezeigt:**
   - `--no-build` rot bei veraltetem Artefakt (nur lokal);
   - Rückfall auf einen älteren Cache-Eintrag.
6. **Lauf 2** abgebrochen, um den Frisch-Lauf auf dem Endstand (`0140704`) zu haben.
7. **`RUN_LOG.md`, `STATUS.md`, `THEOREMS.md`, `ANSAETZE.md`** sind unverändert. Das ist kein Suchlauf, und bei früheren Lean-Aufträgen hat die Abnahme den Eintrag geschrieben. `STATUS.md` liegt auf `main` schon bei 4 061 Zeichen.

## 9. KI-Transparenz (RULES §8)

Entwurf, Skript, Workflow, Messung und Bericht: Claude (Opus, Claude Code). Die Idee des Shard-Caches mit `--no-build`-Prüfung stammt aus W2 des Stufe-5a-Berichts (Claude, Opus) und dem Nachtrag von Justus.

## HANDOVER

```
branch: claude/brave-albattani-28jduz (beide Repos); combinatorics-lean PR #14, Commits a5a3be8, 75d2dc7, 0140704
commit: covering-arrays-theory: dieser Bericht + versuche/lean-ci-aufteilung-lauf{3,4}-build.txt.gz
target: Lean-CI in Jobs teilen; Nachtrag: Cache je Shard, --no-build, fresh, Pilot K6
live_record: keiner (CI-Auftrag)
last_run_log: unverändert (RUN_LOG letzte drei: LEAN-MDS-Q9-STUFE5A, GEGENLESE-T4-BUENDEL, T4-ZWEI-SCHICHTEN)
gate_status: verifiers 3/3 OK, test_verifiers 23/23, git diff main -- verifiers/ leer; Lauf 51115962885 (fresh) grün; 51127363866 (Cache, 0/7 Shards neu gebaut) grün; 51127384507 (negative_control) rot (Axiom- und Sorry-Gate beider Projekte)
files: 3 neu (Bericht, 2 Log-Bündel) / 0 geaendert / geschuetzte Pfade: leer
files_lean: 5 neu (.github/lean-shards.json, .github/actions/{lean-setup,lean-text-gates,lean-part}/action.yml, scripts/lean-ci-plan.py) / 3 geaendert (.github/workflows/lean.yml, README.md, mds-q9/README.md)
deviations: K4 und Radius in base statt Shard (Importe Step -> T4 -> K4, Radius.Main); W1.1 (Elab.async) nicht umgesetzt (ausserhalb Auftrag); RSS weiter nicht gemessen; Lauf 2 abgebrochen; Budget: 5 Laeufe, Summe Jobzeiten rund 5 h Laeufer
unverified: Rueckfall auf aelteren Cache-Eintrag (nur lokal, Mechanismus Lake-Hash); --no-build rot nur lokal; Ursache der Laeufer-Warteschlange nicht geprueft
repro: Actions "Lean build" auf claude/brave-albattani-28jduz @ 0140704, fresh=true; final(mds-q9) build.txt sha256 94a5078de21f73d4251886b601d8c305a0eb1bd5161604199553bd10ff31a406
decision_question: K4/Radius: (a) in base lassen (base 10,5 min) | (b) zweite Shard-Welle (spart ~5 min, ein Job-Takt mehr) | (c) Step.lean ohne T4 (Lean-Aenderung); Merge von PR #14
```
