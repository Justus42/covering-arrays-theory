# Lean: Satz K (Nr. 357) – keine (q+1)-Bögen in Laguerre-Ebenen ungerader Ordnung q ≥ 7

**Stand:** 22.12.2026, Claude (Opus). Auftrag „Claude Code (Opus 5.5, high) – Lean: Satz K“, mit Zusatz zu den Auslösern in `lean.yml`.

**Grundlage:**
- [`T4_X_EBENE_FABLE.md`](T4_X_EBENE_FABLE.md) §§1–4
- [`T4_GEGENLESE_SATZ_K_DOT.md`](T4_GEGENLESE_SATZ_K_DOT.md) mit den Präzisierungen K1–K3

**Lean-Teil:** [combinatorics-lean PR #15](https://github.com/Justus42/combinatorics-lean/pull/15), Branch `claude/sharp-shannon-9nlkic`, neuer Projektordner `laguerre-arcs/`. Der PR enthält PR #14 (geteilter CI-Workflow) und baut darauf auf.

## Ergebnis in Kürze

- **Satz K ist in Lean bewiesen, ebenso beide Folgerungen.** Alle drei Sätze aus `Challenge.lean` (nur Mathlib) sind in `Solution.lean` mit wortgleichen Aussagen bewiesen:

  | Satz | Inhalt |
  |---|---|
  | `LaguerreArcs.no_arc` | `q` ungerade, `IsOA 3 L` für `L : Finset (Fin (q+1) → Fin q)`, `IsArc L K` ⇒ `q ≤ 5` |
  | `LaguerreArcs.no_oa_four` | ungerades `q ≥ 7`: kein `IsOA 4 C` für `C : Finset (Fin (q+2) → Fin q)` |
  | `LaguerreArcs.oa_length_le` | ungerades `q ≥ 7`, `IsOA t C`, `t ≥ 4` ⇒ `n ≤ q + t − 3` |

- **Axiome:** bei allen drei nur `propext`, `Classical.choice`, `Quot.sound` (§4). Kein `sorry` außerhalb der Aussage-Datei, kein `native_decide`, kein `maxHeartbeats`.
- **Sanity-Check q = 3** (bewiesen, `Additional.lean`):
  - Der Code `Σ wᵢ = 0` über `Fin 3` der Länge 4 ist eine Laguerre-Ebene der Ordnung 3 mit dem 4-Bogen `(1,0,0,0)`. Die Voraussetzungen von `no_arc` sind also erfüllbar, der Schluss `3 ≤ 5` gilt.
  - Länge 5 ist ein OA der Stärke 4 mit 5 Spalten. `no_oa_four` wäre für `q = 3` falsch.
- **Umfang:** 1 945 Zeilen in `LaguerreArcs/`, dazu Aussage-, Lösungs-, Check- und Zusatzdatei (rund 210 Zeilen) und `tools/compare_statements.py` (171 Zeilen). Geschätzt hatte ich im Plan rund 1 900 Zeilen.
- **Abweichung vom Papierbeweis, kürzer:**
  - Die Schritte 3 und 5 brauchen nur **Ungleichungen** zwischen den Momenten. Die Gleichheit folgt dann aus der Kette (§3).
  - Statt V(c) („genau ein“ gemeinsamer Berührer dreier Tangenten) genügt „höchstens einer“, und das folgt direkt aus F3.
  - **Qvist und die zweite Hälfte von T(b) werden nicht gebraucht.**
- **CI:** vier Pakete, je ein Commit, je ein Lauf, **alle vier grün** (§4).
- **Zusatz erledigt:** `lean.yml` hat die Auslöser `pull_request` und `push` (auf main). `workflow_dispatch` mit `negative_control` und `fresh` ist unverändert, Gates und Shard-Logik ebenso (§5).
- **Regeln:**
  - THEOREMS, RUN_LOG, STATUS und FERNZIEL sind unverändert.
  - Nichts bei Palomar eingereicht. `laguerre-arcs` ist ausdrücklich kein Registry-Eintrag.

## 1. Aussagen

Eine Laguerre-Ebene der Ordnung `q` ist in Index-1-Form ein OA `L : Finset (Fin (q+1) → Fin q)` der Stärke 3 (`IsOA 3 L`):

- Erzeuger sind die Spalten.
- Punkte sind die Paare `(j, a)`.
- Kreise sind die Wörter.

Ein Bogen ist ein Wort `K`, das mit jedem Wort von `L` in höchstens drei Koordinaten übereinstimmt (`IsArc L K`). `IsOA t C` heißt: Zu jeder Menge `S` von genau `t` Spalten und jedem Wort `a` gibt es genau ein `w ∈ C` mit `w = a` auf `S`.

- `Challenge.lean` importiert nur Mathlib und enthält die beiden Definitionen und die drei Aussagen, jeweils mit `sorry`.
- `LaguerreArcs/Defs.lean` enthält die Definitionen Wort für Wort.
- `tools/compare_statements.py` prüft:
  - Wortgleichheit der Definitionen;
  - gleiche Aussagen in `Solution.lean` und `Challenge.lean`;
  - feste Aussagetexte, damit eine Änderung auffällt;
  - `comparator.json`;
  - Importe;
  - kein `sorry` in `Solution.lean`.

  Der Selbsttest (`--self-test`) verändert 16 Stellen. Jede wird erkannt.

**Form der Folgerungen.** Die Reduktion auf Satz K steht in `Corollary.lean`:

- `IsOA.layer`: Die Schicht `w (last) = 0` eines OA der Stärke `t + 1` ist ein OA der Stärke `t`.
- `isArc_of_isOA_four`: Ein Wort mit `w (last) = 1` ist ein Bogen der Schicht.
- `IsOA.restrict`: Spalten löschen erhält die Stärke.
- `oa_length_le_of_no_arc`: Induktion über `t`.

Nach K3 gilt Folgerung 2 auch für `q = 5`, dann aber mit dem bekannten Literaturergebnis. Die Aussagen sind deshalb für ungerades `q ≥ 7` formuliert.

## 2. Lemmata

Bezeichnungen wie im README des Projekts:

| Bezeichnung | Bedeutung |
|---|---|
| `agr u v` | Menge der Spalten, in denen `u` und `v` übereinstimmen |
| Berühren | `|agr u v| = 1` |
| `P` | der Punkt `(g, K g)` |
| `𝓔` | Kreise, die nicht durch `P` gehen (`offP`) |
| `T` | die Tangenten des Bogens in `P` (`tangents L g (K g) K`) |
| `k(E)` | gemeinsame Punkte von `E` und `K` (`kk`) |
| `t(E)` | Kreise aus `T`, die `E` berühren (`tt`) |

| Paket | Datei, Zeilen | Lean-Namen | Inhalt | Dot | Stand |
|---|---|---|---|---|---|
| 1 | `Defs` 32, `Sanity` 94, `Corollary` 143 | `isOA_sumZero`, `sumZero_three_isOA_isArc`, `sumZero_five_isOA`, `IsOA.restrict`, `IsOA.layer`, `isArc_of_isOA_four`, `no_oa_four_of_no_arc`, `oa_length_le_of_no_arc` | Aussagen, q = 3, Folgerungen | §4, K3 | bewiesen |
| 2 | `Basic` 179 | `card_pattern`, `card_filter_one/two/three`, `card_agr_le_two`, `card_fan` | Index-1-Zählungen (`q^(3−|S|)` Kreise durch `|S| ≤ 3` Punkte); zwei Kreise haben höchstens 2 gemeinsame Punkte; Fächerlemma | 1.1 | bewiesen |
| 2 | `Tangent` 174 | `card_touch_at_through`, `card_touch_at`, `card_touch_through` | F1-Kern: genau ein Kreis durch einen Punkt, der einen Kreis in einem gegebenen Punkt berührt; `q − 1` Berührer je Punkt; `q` Berührer durch einen Punkt | 1.1 | bewiesen |
| 2 | `Rules` 364 | `mixed_sum`, `zset_card_mod_two`, `rule3`, `not_touch_both`, `rule4`, `F3` | gemischte Summe, Parität (*), Regel (3), Regel (4), F3 | 1.3 | bewiesen |
| 3 | `Oval` 241 | `pencil`, `card_pencil`, `card_pencil_filter`, `IsOvalAt`, `IsOvalAt.card_tangents`, `IsOvalAt.card_pencil_tangents`, `IsOvalAt.tangent_pair` | Berührbüschel (F1); Oval an einem Punkt; `q` Tangenten; F2: genau eine Tangente je Büschel (K1: Parität gibt mindestens eine, Doppelzählung genau eine); zwei Tangenten berühren sich nicht in `P` (K2) | 1.1, 1.2, 2.3 | bewiesen |
| 3 | `Local` 166 | `isOvalAt_of_ne`, `card_touch_off_le`, `le_card_common_touch`, `card_triple_touch_le`, `card_touch_through_off_le` | Ein Kreis, der nicht durch einen Punkt geht, ist dort ein Oval; V(a) `≤ q(q−1)`; V(b) `≥ q−1`; Tripelschranke `≤ 1` aus F3 (statt V(c)); V(d) `≤ q−1` | 2.1, 2.2 | bewiesen |
| 3 | `ArcT` 129 | `isOvalAt_arc`, `agr_eq_filter_erase`, `parity` | T(a): Der Bogen ist in jedem seiner Punkte ein Oval (Fächerlemma); Lemma P | 2.3, 2.4 | bewiesen |
| 4 | `Moments` 240 | `sum_choose_card_filter`, `card_off_pattern`, `sum_kk`, `sum_choose_two_kk`, `sum_choose_three_kk`, `sum_tt_le`, `le_sum_choose_two_tt`, `sum_choose_three_tt_le`, `sum_tt_mul_kk_le` | Binomial-Momentidentität; Schritt 1 (exakt); Schritt 2 (Ungleichungen); Schritt 4 (`≤`) | §3 | bewiesen |
| 4 | `Arith` 118 | `f_le`, `le_three_of_f_eq`, `pointwise`, `arith_core`, `le_five_of_choose` | Schritte 3 und 5 für eine abstrakte endliche Familie | §3 | bewiesen |
| 4 | `SatzK` 65, `Solution` 43 | `satz_k`, `no_oa_four_proof`, `oa_length_le_proof`; `no_arc`, `no_oa_four`, `oa_length_le` | Zusammenbau | | bewiesen |

**Plan und Ist.**

| Paket | Plan (Zeilen) | Ist (Zeilen) |
|---|---|---|
| 2 | 650 | 717 |
| 3 | 700 (mit eigener `Pencil`-Datei und Qvist) | 536 |
| 4 | 430 | 466 |

## 3. Abweichungen vom Beweis in T4_X_EBENE_FABLE / Dot

**(A) Ungleichungen statt Gleichungen der Momente (`arith_core`).** Für `k ≤ 3`, gleiche Parität von `t` und `k` und

`Σ t ≤ Σ k`, `Σ C(k,2) ≤ Σ C(t,2)`, `Σ C(t,3) ≤ Σ C(k,3)`, `Σ t k ≤ Σ k`

folgt `4 Σ C(k,3) ≤ Σ C(k,2)`. Beweis:

- Für `f(n) = [n ungerade] + 2C(n,2) − n − 4C(n,3)` gilt `f ≤ 0` überall und `f = 0` genau für `n ≤ 3`.
- Mit Lemma P und den drei Ungleichungen gilt `Σ f(t) ≥ Σ f(k) = 0`. Also ist jedes `f(t) = 0` und damit `t ≤ 3`, und alle drei Ungleichungen sind Gleichungen.
- Schritt 5 punktweise ohne Subtraktion, für `t, k ≤ 3` gleicher Parität:

  `t + k + 8C(k,3) + 8C(t,3) ≤ 2C(k,2) + 2C(t,2) + 2tk`.

  Das ist `(t−k)² ≤ 4([k≥2] + [t≥2])`, ausgeschrieben mit `n² = n + 2C(n,2)` und `[n≥2] = C(n,2) − 2C(n,3)`.
- Summiert mit `Σ t k ≤ Σ k` ergibt das `16 Σ C(k,3) ≤ 4 Σ C(k,2)`.

Die Werte aus Schritt 1 machen daraus `4 C(q,3) ≤ C(q,2)(q−1)`, also `q ≤ 5`.

**(B) Folgen für die Lemmata:**

| Lemma | Verwendet als | Grund |
|---|---|---|
| V(a) | obere Schranke | Rand `Σ t` |
| V(d) | obere Schranke | gemischtes Moment |
| V(b) | untere Schranke | Paare |
| V(c) | **durch „höchstens ein“ ersetzt** | Haben zwei verschiedene Kreise aus `𝓔` dieselben drei Tangenten als Berührer, so haben sie drei gemeinsame Berührer durch `P`. Das verbietet F3. Die Injektion in `𝔟 \ {D_w}` und Qvist entfallen. |
| T(b), zweite Hälfte | nicht gebraucht | „keine drei mit gemeinsamem zweiten Punkt“ war nur Voraussetzung von V(c) |
| T(b), erste Hälfte | gebraucht, als `IsOvalAt.tangent_pair` | Voraussetzung von V(b). Sie folgt direkt aus F2: Zwei Tangenten, die sich in `P` berühren, lägen im selben Büschel, das genau eine Tangente enthält. |

**(C) F2 allgemein für Ovale an einem Punkt.**

- `IsOvalAt L g a X` verlangt zwei Dinge:
  - Jeder Kreis durch `(g, a)` trifft `X` außerhalb von `g` höchstens zweimal.
  - Zu jedem `l ≠ g` gibt es genau einen Kreis durch `(g, a)`, der `X` außerhalb von `g` nur in `(l, X l)` trifft.
- Beide Anwendungen gehen durch dasselbe Lemma `card_pencil_tangents`:
  - ein Kreis, der nicht durch den Punkt geht (`isOvalAt_of_ne`; gebraucht für V(b));
  - der Bogen (`isOvalAt_arc`; gebraucht für T).
- Der Beweis folgt K1: Die Parität gibt in jedem Büschel mindestens eine Tangente. Doppelzählung über alle `q²` Büschelpaare gibt Gleichheit (`q` Tangenten × `q` Büschelkreise).

**(D) Regeln (3), (4) und F3** wie bei Dot 1.3: gemischte Summe, Parität, Summe `q(q−1)` für Regel (3), erstes und zweites Moment für Regel (4).

**(E) Schritt 1** gilt für die ersten beiden Momente für **jedes** Wort `K` (`sum_kk`, `sum_choose_two_kk` ohne Bogen-Voraussetzung). Erst `Σ C(k,3) = C(q,3)` braucht den Bogen: Ein Kreis durch `P` und drei weitere Bogenpunkte hätte vier Bogenpunkte.

**(F) Formale Kleinigkeiten:**

- `P = (0, K 0)` fest gewählt.
- Für `q ≤ 5` ist nichts zu zeigen, sonst ist `q ≥ 7 ≥ 2`. Alle Hilfslemmata haben die Voraussetzung `2 ≤ q`.
- Ein Bogen `K ∈ L` ist nicht ausgeschlossen. Er verletzt die Bogen-Bedingung für `q ≥ 3` von selbst, die Lemmata brauchen keinen Sonderfall.

## 4. CI, Axiome, Build-Log

**Läufe** (Workflow `lean.yml`, Auslöser `pull_request`, je Paket ein Push):

| Paket | Commit | Lauf | Ergebnis (Wanduhr mit Warteschlange) |
|---|---|---|---|
| 1 | `e34b936` | 51146459415 | grün (40 min, `final (laguerre-arcs)` 2 min) |
| 2 | `2496cdd` | 51149036219 | grün (35 min) |
| 3 | `fc02036` | 51151931190 | grün (27 min) |
| 4 | `950a2bd` | 51152265499 | grün (28 min); maßgeblich |

**Axiome** (`Checks.lean`, maßgeblicher Lauf, identisch im lokalen Lauf):

```text
'LaguerreArcs.no_arc' depends on axioms: [propext, Classical.choice, Quot.sound]
'LaguerreArcs.no_oa_four' depends on axioms: [propext, Classical.choice, Quot.sound]
'LaguerreArcs.oa_length_le' depends on axioms: [propext, Classical.choice, Quot.sound]
'LaguerreArcs.sanity_three' depends on axioms: [propext, Classical.choice, Quot.sound]
'LaguerreArcs.sanity_oa_four_three' depends on axioms: [propext, Classical.choice, Quot.sound]
'LaguerreArcs.no_oa_four_of_no_arc' depends on axioms: [propext, Classical.choice, Quot.sound]
'LaguerreArcs.oa_length_le_of_no_arc' depends on axioms: [propext, Classical.choice, Quot.sound]
```

**Build-Logs (RULES §7):**

- Lauf 1 (lokal, sauberer Neubau des Projekts, Mathlib aus `cache.mathlib.org`, Commit `950a2bd`): `versuche/lean-satz-k-lauf1-build.txt.gz`, SHA-256 `832646744c6f6c1a7ff661e9e62a0aafb4ee0b3420840df359cd03ce86410c17`. Enthält `lake build -v`, die Axiomlisten, `compare_statements.py` mit Selbsttest und die Suche nach `sorry`/`native_decide` außerhalb von `Challenge.lean` (keine Treffer).
- Lauf 2 (CI, maßgeblich, Lauf 51152265499 auf `950a2bd`, Job `final (laguerre-arcs)`):
  - `versuche/lean-satz-k-lauf2-build.txt.gz`: das `build.txt` des Jobs (`lake build --no-build` nach dem Bauen, 13 Zeilen mit Axiomlisten), SHA-256 der Datei `6312fa00743d7ff1af095fcead115d1de24d5cb01c768b990b38750d8830ef7c`; ausgepackt SHA-256 `00760ca67d5118f58a7a9ab3f06aa1a95d7bc077edaa1fa71a370c822ac8b5e6`, wie im Joblog ausgegeben.
  - `versuche/lean-satz-k-lauf2-job.txt.gz`: das ganze Joblog (Quellregeln, `compare_statements.py` mit Selbsttest, Bau mit allen Meldungen, Axiom- und sorry-Gate, `check-replay`), SHA-256 `36350058e37d3cf444af77f6bbd06c98d9e61115601e7e2883c5ec0c008fe0ef`.
  - Das Artefakt `build-txt-laguerre-arcs` (ID 17589323110) war aus dieser Umgebung nicht ladbar (Blob-Host gesperrt); `build.txt` stammt aus der base64-Kopie im Joblog.

## 5. Workflow-Zusatz

- `.github/workflows/lean.yml` hat zusätzlich die Auslöser `push: branches: [main]` und `pull_request: branches: [main]`.
- Begründung im PR-Text: Die Prüfungen sollen direkt am PR sichtbar sein, ohne manuellen Start. Geprüft werden Quellregeln, Statement-Vergleich, Build, Axiom- und sorry-Gate. Außerdem soll `main` nach jedem Merge einen eigenen Lauf haben.
- `workflow_dispatch` mit den Eingaben `negative_control` und `fresh` ist unverändert. Bei den neuen Auslösern sind beide aus.
- An Gates und Shard-Logik ist nichts geändert. `laguerre-arcs` steht in `.github/lean-shards.json` ohne Shards; der Abschlussjob baut das ganze Projekt.
- **Nebenwirkung:** Jeder Push auf den PR-Branch startet einen vollen Lauf mit allen mds-q9-Shards. Läufe hintereinander warten in der Schlange; die vier Paketläufe haben sich gegenseitig verzögert. Ein `concurrency`-Block mit `cancel-in-progress` für PR-Läufe würde das beheben. Das ist bewusst nicht gemacht, weil es die Regel „jedes Paket mit grüner CI“ unterlaufen würde und der Auftrag Änderungen an der Workflow-Logik ausschließt.

## 6. Einordnung

- Satz K (Nr. 357, Belegart B nach Dots Gegenlese) ist mit diesem PR maschinell geprüft, und zwar mit Aussagen in OA-Sprache.
- Ob die Aussagen dem Satz entsprechen, beruht auf dem Vergleich von §1 mit T4_X_EBENE_FABLE §§1, 3, 4. Eine unabhängige Abnahme steht aus.
- THEOREMS ist laut Auftrag unverändert. Die Änderung der Belegart ist Teil der Abnahme.
- Der Lean-Beweis bestätigt auch den Kern der Gegenlese: Er nutzt nur die Inzidenzstruktur eines Index-1-OA der Stärke 3. Weder ein Körper noch Miquel oder Desargues kommen vor.
- Folgerung 3 lautet als Satz: Für ungerades `q ≥ 7` und `t ≥ 4` hat ein Index-1-OA der Stärke `t` höchstens `q + t − 3` Spalten. Das ist Bush minus eins, ohne Linearität.

## 7. Folgeauftrag (Vorschlag)

> **Abnahme Lean Satz K** (Claude oder Dot, ohne Lean-Arbeit)
>
> **Grundlage:** combinatorics-lean PR #15 (`laguerre-arcs/`), dieser Bericht.
>
> **Schritte:**
> 1. `Challenge.lean` gegen T4_X_EBENE_FABLE §§1, 3, 4 lesen: Laguerre-Ebene als `IsOA 3`, Bogen als `IsArc`, Folgerungen 2 und 3 für ungerades `q ≥ 7`. Entspricht die Form dem Satz? Fehlt eine Voraussetzung, oder ist eine zu stark?
> 2. CI-Läufe und Build-Log prüfen (Axiomlisten, sorry-Gate, Statement-Vergleich, Selbsttest).
> 3. Die Abweichung (A)/(B) aus §3 nachvollziehen: `arith_core` und `card_triple_touch_le`.
> 4. Empfehlung zu THEOREMS Nr. 357 (Belegart B → Lean) und zu einem späteren Palomar-Eintrag für Satz K (Entscheidung Justus).
>
> **Regeln:** nichts einreichen; THEOREMS nur nach Entscheidung.
>
> **Lieferung:** `docs/fernziel/LEAN_SATZ_K_ABNAHME_<NAME>.md`.

## Credit

| Beitrag | Wer | Session-Label |
|---|---|---|
| Satz K, Lemma P, Kreuzregel, Fünf-Schritte-Zählung | Claude | Fable |
| Zweiertreffer-Ebene, Regeln (3) und (4) | Codex/ChatGPT (OpenAI) | Astra |
| Gegenlese mit K1–K3; Rückgewinnung von F1–F3 aus Index 1 | ChatGPT (OpenAI) | Dot |
| Lean-Formalisierung, einschließlich der Abkürzung (A)/(B) | Claude Code (Opus) | Opus |

`formalization.yaml` im Projekt nennt dasselbe (RULES §8).

## HANDOVER

```text
branch: claude/sharp-shannon-9nlkic (beide Repos)
commit: combinatorics-lean 950a2bd (PR #15, enthält #14); covering-arrays-theory: dieser Bericht + versuche/
target: Satz K (Nr. 357) und Folgerungen 2, 3 in Lean, OA-Form
ergebnis: no_arc, no_oa_four, oa_length_le bewiesen; Axiome propext, Classical.choice, Quot.sound
ergebnis: Sanity q = 3 bewiesen (Voraussetzungen erfüllbar, no_oa_four für q = 3 falsch)
ergebnis: Schritte 3/5 nur mit Momentungleichungen; V(c) -> "höchstens einer" aus F3; Qvist entfällt
live_record: kein Palomar-Eintrag (nichts eingereicht; laguerre-arcs kein Registry-Eintrag)
run_log_last3: (unverändert, Auftrag) 2026-12-22 T4-X-EBENE | 2026-12-22 GEGENLESE-SATZ-K | 2026-12-22 LEAN-CI-AUFTEILUNG
gate_status: CI grün in allen vier Paketläufen (51146459415, 51149036219, 51151931190, 51152265499); Axiom- und sorry-Gate grün
files: combinatorics-lean neu laguerre-arcs/ (12 Lean-Module, Challenge/Solution/Additional/Checks, tools/, README, formalization.yaml)
files: combinatorics-lean geändert README.md, .github/workflows/lean.yml (Auslöser), .github/lean-shards.json (Eintrag)
files: covering-arrays-theory neu docs/fernziel/LEAN_SATZ_K_OPUS.md, versuche/lean-satz-k-lauf1-build.txt.gz, -lauf2-build.txt.gz, -lauf2-job.txt.gz; geschützte Pfade: leer
deviations: V(a)/V(d) nur <=, V(b) nur >=, V(c) ersetzt, Qvist und T(b) Teil 2 nicht formalisiert (nicht nötig); Pencil in Oval.lean
deviations: Folgerungen für q >= 7 (q = 5 nach K3 aus der Literatur, nicht Teil); Budget: eine Sitzung
unverified: Entsprechung Challenge.lean <-> Satz K (Lesevergleich, keine Abnahme)
repro: cd combinatorics-lean/laguerre-arcs && lake exe cache get && lake build && python3 tools/compare_statements.py --self-test (CI build.txt sha256 00760ca67d5118f58a7a9ab3f06aa1a95d7bc077edaa1fa71a370c822ac8b5e6)
decision_question: THEOREMS Nr. 357 Belegart B -> Lean nach Abnahme und Merge von #14/#15?
decision_question: Palomar-Eintrag für Satz K (laguerre-arcs) später: ja/nein, nach bush-excess?
```
