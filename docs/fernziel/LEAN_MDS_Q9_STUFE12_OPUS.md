# Lean MDS `q = 9`, Stufe 1 + 2 (Voraussetzung HP)

**Stand:** 21.12.2026, Claude (Opus). Auftrag „Claude Code (Opus, high) – Lean MDS q = 9, Stufe 1 + 2 (Voraussetzung HP)“. Grundlage: [`LEAN_MDS_Q9_BAUPLAN_OPUS.md`](LEAN_MDS_Q9_BAUPLAN_OPUS.md) (§§1–2, 4, 5, 6), der Pilot `combinatorics-lean/mds-q9-pilot/`, [`B4_PLANAR_OPUS.md`](B4_PLANAR_OPUS.md), [`H4_MOONSHOT_FABLE.md`](H4_MOONSHOT_FABLE.md) §1.4 und die Abnahmen Nachtrag 155, 158 und 163 in [`R3_TQ_ABNAHME_2_CLAUDE.md`](R3_TQ_ABNAHME_2_CLAUDE.md).

Lean-Teil: `Justus42/combinatorics-lean`, Ordner `mds-q9/`, Branch `claude/wizardly-lovelace-pzy77g`, [PR #9](https://github.com/Justus42/combinatorics-lean/pull/9). Commits: `1b3cce4` (Stufe 1), `3ac77c9` (Stufe 2), `bd06d1a` (Pilot entfernt), `1cea613` (README).

## Ergebnis in Kürze

- **Stufe 1 ist bewiesen.** `MdsQ9.mds_q9_of_length_eleven`: Die Endaussage E (nichtlineare MDS-Vermutung für `q = 9`) folgt daraus, dass es für `t = 4, 5, 6, 7` keinen `(11, 9^t, 12 − t)`-Code gibt. Unterwegs bewiesen: T2 (MOLS-Schranke), T3 (Bush über Theorem D aus `bush-excess`), T8 (Paritätsargument), `t ≥ 9` (Kugelpackung) und R0 (Punktieren, Alphabetwechsel, MDS ⇒ OA).
- **Der Hauptsatz `MdsQ9.mds_q9 : HP → MdsConjectureQ9` steht in `Challenge.lean`, ist aber noch nicht bewiesen.** Er ist in `tools/pending-theorems.json` eingetragen; dafür hat das Axiom-Gate der CI eine kleine Erweiterung bekommen (§5). Seine Voraussetzung **HP** ist die einzige benannte Voraussetzung. Die 11 planaren Quadrate stehen als Datenliste in der Aussagedatei, festgeschrieben mit SHA-256 `a3e486f5…61f6`.
- **Stufe 2 ist bewiesen.** Es gibt einen schnellen Radius-Checker auf `Nat`-Primitiven, mit Korrektheitsbeweis (`MdsQ9.covers`). Damit sind **fünf** Radiussätze bewiesen, für jede lineare Klasse der Länge 10 aus dem Datensatz einer:
  - K7.5: `n10k6-01`, Radius ≤ 3
  - K6.4: `n10k5-01` und `n10k5-02`, Radius ≤ 4
  - K5.3: `n10k4-01`, Radius ≤ 5
  - K4.2: `n10k3-01`, Radius ≤ 6
- **Kein `sorry` außer dem einen im Hauptsatz von `Challenge.lean`, kein `native_decide`.** Alle 10 `#print axioms` zeigen nur `[propext, Classical.choice, Quot.sound]`.
- **Rechenaufwand.** Ich zertifiziere nur die normierten Syndrome ohne Nullkoordinate. Das sind `8^(m−1)` Einträge statt `9^m`. Für K4.2 fallen damit 262 144 Einträge an statt 4,78 · 10⁶. Die Kernelzeit liegt bei rund 5,7 min CPU für alle fünf Codes (Bauplan-Hochrechnung: 80–100 min für K4.2 allein). Der CI-Build des ganzen Projekts dauert 4 min 14 s.
- **CI.** Paket 1 und Paket 2 endeten jeweils mit grüner CI, Paket 2 in Lauf `50855396387`. Danach ist `mds-q9-pilot/` entfernt und Lauf `50857356318` wieder grün. Die Negativkontrolle (Lauf `50859049000`, eigenes Axiom plus `sorry`) lässt in beiden Projekten Axiom- und Sorry-Gate wie erwartet fehlschlagen. Bei Palomar ist nichts eingereicht.

## 1. Stand je Satz

Aussagen von `Challenge.lean` (nur Mathlib importiert, 217 Zeilen):

| Satz | Aussage | Stand |
|---|---|---|
| `MdsQ9.mds_q9` | `HP → MdsConjectureQ9` | **offen** (pending; Stufen 3–5 und B4) |
| `MdsQ9.mds_q9_of_length_eleven` | `(∀ t, 4 ≤ t → t ≤ 7 → ∀ C : Finset (Fin 11 → Fin 9), ¬ IsCode C (9^t) (12 − t)) → MdsConjectureQ9` | **bewiesen** (`Solution.lean`) |

Dazu die Definitionen:

- `MdsConjectureQ9` gilt für ein beliebiges Alphabet `α` mit 9 Elementen, und zwar für `n`, `k` mit `2 ≤ k` und `3 ≤ n − k + 1`. Ist `C` ein Code mit `IsCode C (9^k) (n − k + 1)`, so folgt `n ≤ 10`.
- `IsCode C M d` heißt: `C.card = M`, und je zwei verschiedene Wörter haben Hamming-Abstand mindestens `d`.
- `HP`: Jeder Code `C : Finset (Fin 6 → Fin 9)` mit `IsCode C 81 5` hat eine Einbettung `e : Fin 3 ↪ Fin 6` und ein `p < 11` mit `CodeEquiv (C.image (· ∘ e)) (planarCode p)`.
- `CodeEquiv` heißt: gleich bis auf eine Spaltenpermutation und je eine Symbolpermutation pro Spalte. Das ist Paratopie, für drei Spalten eines Quadrats gelesen.
- `planarCode p` ist das Quadrat `p` aus `planarSquares` als Code `(Zeile, Spalte, Eintrag)`.

`MdsQ9/Defs.lean` enthält den Definitionsblock Wort für Wort; `tools/compare_statements.py` prüft das.

Zusätze in `Additional.lean` (bewiesen, nicht in `comparator.json`):

| Satz | Aussage | Kettenschritt | Beweis |
|---|---|---|---|
| `no_code_eleven_t2` | kein `(11, 9², 10)`-Code | T2 | disjunkte Mengen `A_i` mit `|A_i| ≥ 8` in 80 Paaren (`88 ≤ 80` ist falsch) |
| `no_code_eleven_t3` | kein `(11, 9³, 9)`-Code | T3 | Code ⇒ OA Index 1 ⇒ CA(729; 3, 11, 9); `Can464.DSmall.satzDUnconditional`: `N ≥ 9³ + dBound 9 = 746` |
| `no_code_eleven_t8` | kein `(11, 9⁸, 4)`-Code | T8 | Parität nach Nr. 316 / Bespalov: weites Wort, punktierte perfekte Codes, disjunkte 2-Träger, `11 = 2·|S|` |
| `no_code_sphere` | kein `(k + 2, 9^k, 3)`-Code für `k ≥ 9` | `t ≥ 9` | Kugelpackung `9^k (1 + 8(k + 2)) > 9^(k+2)` |
| `radius_n10k6` | `∀ x : Fin 10 → Fin 9, ∃ c ∈ linCode H 4, hammingDist x c ≤ 3` | K7.5 | Zertifikat, 512 Einträge |
| `radius_n10k5_01` | dasselbe für `n10k5-01`, `m = 5`, `≤ 4` | K6.4 | 4 096 Einträge |
| `radius_n10k5_02` | dasselbe für `n10k5-02`, `m = 5`, `≤ 4` | K6.4 | 4 096 Einträge |
| `radius_n10k4` | dasselbe für `n10k4-01`, `m = 6`, `≤ 5` | K5.3 | 32 768 Einträge |
| `radius_n10k3` | dasselbe für `n10k3-01`, `m = 7`, `≤ 6` | K4.2 | 262 144 Einträge |

Die Prüfmatrizen `H = [A | I_m]` stehen ausgeschrieben in der Aussage. `compare_statements.py` prüft, dass sie dieselben sind wie die Matrizen, aus denen der Erzeuger Tabellen und Zertifikate macht. `linCode H m` ist die Menge der Wörter `c : Fin 10 → Fin 9` mit `∑_j H_{rj} · c_j = 0` in `GF(9)` für alle `r < m`.

`#print axioms` (Build-Log, CI-Lauf `50855396387`, ebenso lokal):

```
'MdsQ9.mds_q9_of_length_eleven' depends on axioms: [propext, Classical.choice, Quot.sound]
'MdsQ9.no_code_eleven_t2' depends on axioms: [propext, Classical.choice, Quot.sound]
'MdsQ9.no_code_eleven_t3' depends on axioms: [propext, Classical.choice, Quot.sound]
'MdsQ9.no_code_eleven_t8' depends on axioms: [propext, Classical.choice, Quot.sound]
'MdsQ9.no_code_sphere' depends on axioms: [propext, Classical.choice, Quot.sound]
'MdsQ9.radius_n10k6' depends on axioms: [propext, Classical.choice, Quot.sound]
'MdsQ9.radius_n10k5_01' depends on axioms: [propext, Classical.choice, Quot.sound]
'MdsQ9.radius_n10k5_02' depends on axioms: [propext, Classical.choice, Quot.sound]
'MdsQ9.radius_n10k4' depends on axioms: [propext, Classical.choice, Quot.sound]
'MdsQ9.radius_n10k3' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## 2. Stufe 1: Aufbau

| Datei | Inhalt |
|---|---|
| `MdsQ9/Reduction/Basic.lean` | R0. Punktieren (`isCode_puncture`, `exists_puncture`), Alphabetwechsel (`isCode_transport`), Kugeln vom Radius 1, Kugelpackung (`card_mul_le`), perfekte Codes überdecken (`exists_near`) |
| `MdsQ9/Reduction/Small.lean` | T2, T8, `t ≥ 9` |
| `MdsQ9/Reduction/Main.lean` | T3 mit der Brücke Code → OA → `IsCoveringArray` → Theorem D; dazu der Stufe-1-Satz. Transport auf `Fin 9`, `k ≥ 9` durch Punktieren auf `k + 2`, sonst Punktieren auf Länge 11 und Fallunterscheidung `t = 2, …, 8` |
| `Can464/` | 11 Dateien unverändert aus `bush-excess/Can464` (Theorem D samt Abhängigkeiten). SHA-256 in `tools/bush-excess-source.sha256`, CI-Schritt `sha256sum -c` |

## 3. Stufe 2: Radius-Checker

**Reduktion** (`MdsQ9/Radius/Checker.lean`, bewiesen):

- Ein Wort liegt genau dann im Abstand `w = m − 1` vom Code, wenn sein Syndrom das Syndrom eines Fehlers vom Gewicht `≤ w` ist.
- Hat das Syndrom eine Nullkoordinate, reichen die Einheitsspalten von `H` (Gewicht `≤ m − 1`).
- Sonst ist das Syndrom ein Vielfaches eines normierten Syndroms: letzte Koordinate `1`, alle Koordinaten ungleich `0`.
- Zertifiziert werden also nur die `8^(m−1)` normierten Syndrome. Ihre Nummer ist `i = ∑_{r<w} 8^r (s_r − 1)`.

**Zertifikat:**

- Zu jedem `i` gibt es in aufsteigender Reihenfolge eine Zahl `e = ∑ 128^t d_t`.
- Jede 7-Bit-Ziffer `d = 9p + v` steht für den Wert `v` an der Stelle `p`; `d ≥ 90` steht für nichts.

**Gepackte Tabelle `T`:**

- `T` hat 90 Slots zu `8m` Bit. Slot `d` enthält den Spaltenbeitrag `v · H_{·,p}`, je Zeile als `a + 16b` in 8 Bit, wobei `(a, b)` die `Z₃`-Koordinaten sind.
- Die Summe von `w ≤ 7` Slots läuft in keinem 4-Bit-Feld über. Das Syndrom lässt sich deshalb zeilenweise ablesen: `(A mod 3) + 3 (B mod 3)`.

**Checker und Beweis:**

- Der Checker `chk` benutzt nur `+`, `/`, `%`, `>>>` und `Nat.beq`. Diese Operationen rechnet der Kernel mit GMP.
- `covers` verlangt drei endliche Fakten, alle per `decide +kernel`:
  - `hT`: die 128 Slots gegen die Definition `slotVal`,
  - `hId`: die Einheitsspalten,
  - `Cov … 0 (8^w)`: die Zertifikatsblöcke.
- Daraus folgt der Radiussatz.

**Erzeugung:** `tools/gen_radius.py` erzeugt deterministisch 31 Dateien unter `MdsQ9/Radius/K75|K64a|K64b|K53|K42/`. Je Code sind das:

- `Tab.lean` mit `H`, `T`, `hT` und `hId`,
- Blöcke zu 1 024 Einträgen, 16 Blöcke je Datei `C<nn>.lean`,
- `All.lean` für die Verkettung über `cov_trans`.

Das sind 3,9 MB. Die SHA-256 aller erzeugten Dateien, in sortierter Reihenfolge verkettet, ist `484b2dd0…e0ca`.

Der Erzeuger wählt je Syndrom einen Fehler kleinsten Gewichts. Er prüft jeden Eintrag unabhängig, also das Syndrom per direkter `GF(9)`-Rechnung und das Gewicht `≤ w`, und simuliert den Lean-Checker. Die CI erzeugt alle Dateien neu und vergleicht sie Byte für Byte (`--check`, numpy in einer venv, 56 s).

Gewichtsverteilung der Zertifikate (Fehler kleinsten Gewichts). Alle fünf Radien werden erreicht, das heißt, es gibt jeweils normierte Syndrome mit Mindestgewicht genau `w`:

| Code | `m` | `w` | Einträge | Gewichte |
|---|---|---|---|---|
| K75 `n10k6-01` | 4 | 3 | 512 | 1: 6, 2: 228, 3: 278 |
| K64a `n10k5-01` | 5 | 4 | 4 096 | 1: 5, 2: 205, 3: 3 126, 4: 760 |
| K64b `n10k5-02` | 5 | 4 | 4 096 | 1: 5, 2: 205, 3: 3 146, 4: 740 |
| K53 `n10k4-01` | 6 | 5 | 32 768 | 1: 4, 2: 180, 3: 3 880, 4: 27 564, 5: 1 140 |
| K42 `n10k3-01` | 7 | 6 | 262 144 | 1: 3, 2: 150, 3: 3 438, 4: 47 252, 5: 199 023, 6: 12 278 |

Damit ist nur `≤` bewiesen; dass die Radien auch `≥` erreicht werden, folgt aus der Rechnung und ist nicht in Lean bewiesen.

## 4. Kernelzeiten und Speicher

Gemessen lokal mit Lean 4.35.0 und Mathlib v4.35.0 in einem Container mit 4 Kernen und 15 GiB. Jede Datei wurde einzeln mit `lake env lean -Dprofiler=true` gebaut. „Kernel“ ist die Summe der Zeilen `type checking`, „Elab.“ die Summe der Zeilen `elaboration`. Die Mathlib-Importe allein kosten rund 2,8 s je Datei.

| Code | Dateien | Einträge | Kernel | Elab. | Wanduhr (Summe Dateien) | Spitzen-RSS je Datei |
|---|---|---|---|---|---|---|
| K75 | 3 | 512 | 0,6 s | 0,1 s | 13,0 s | 3,64 GiB |
| K64a | 3 | 4 096 | 3,7 s | 1,3 s | 16,8 s | 3,76 GiB |
| K64b | 3 | 4 096 | 3,5 s | 1,2 s | 16,5 s | 3,76 GiB |
| K53 | 4 | 32 768 | 32,9 s | 11,5 s | 53,7 s | 4,07 GiB |
| K42 | 18 | 262 144 | 304,4 s | 87,3 s | 405,1 s | 4,11 GiB |
| `Checker.lean` (Beweis) | 1 | – | 0,4 s | – | 11,6 s | 3,62 GiB |
| **Summe** | 32 | 303 616 | **345 s** | 101 s | 517 s | |

Kenngrößen:

- **Kernelzeit je Eintrag:** rund 1,15 ms bei K42 (`m = 7`, `w = 6`) und rund 1,0 ms bei K53.
- **Speicher, gemessen mit Profiler:** höchstens 4,11 GiB je Datei.
- **Speicher, Build ohne Profiler:** 3,3–3,4 GiB je Zertifikatsdatei; 2,9 GiB davon belegt allein der Mathlib-Import (gemeinsam genutzte, gemappte Seiten).
- **Paralleler lokaler Build von `MdsQ9.Radius.Main`:** 190 s Wanduhr, 669 s CPU, Spitzen-RSS 3,38 GiB je Prozess.
- **CI auf ubuntu-latest, Lauf `50855396387`:** Schritt „Build“ des ganzen Projekts 4 min 14 s. Darin steckt auch das Neuprüfen von `Can464`; Mathlib kommt aus dem Cache.

Vergleich mit dem Bauplan (§4.3):

- K4.2 war mit 4,78 · 10⁶ Einträgen und 80–100 min CPU hochgerechnet; jetzt sind es 262 144 Einträge und rund 5 min Kernel.
- K5.3 war im Pilot mit 531 441 Einträgen und 438–514 s gemessen; jetzt sind es 32 768 Einträge und 33 s Kernel.
- Den größten Gewinn bringen die Reduktion auf normierte Syndrome ohne Nullkoordinate (Faktor ≈ 18 bei `m = 7`) und Blöcke zu 1 024 Einträgen. Damit bleibt jede Deklaration deutlich unter der Grenze von 10⁴ Einträgen aus §4.2.

## 5. Abweichungen vom Bauplan

1. **HP statt H4.** Das ist die Entscheidung von Justus. Die 11 planaren Quadrate stammen aus `scripts/fernziel/b4_planar/input/P0.txt … P10.txt`, jeweils die erste Zeile, Quell-Commit `bc925e25`. Der kanonische Text besteht aus 11 Zeilen mit je 81 Ziffern und `\n`; SHA-256 `a3e486f53793dc64b211919fcbfab81aee9a81d9288523142ffe499ef35161f6`. Die Zuordnung zu den Buchstaben a–k von Owens–Preece ist **nicht** hergestellt; der Docstring von `planarSquares` sagt das. B4 (HP ⇒ H4) kann später als eigener Satz dazwischengeschaltet werden: `mds_q9` braucht nur `HP`, und ein Satz `HP → H4` mit den 96 Vertretern als Beweisdaten ändert die Aussage nicht.
2. **Pending-Mechanismus, CI geändert.** `mds_q9` ist als Aussage in `Challenge.lean` und `comparator.json` eingetragen und in `tools/pending-theorems.json` als offen gelistet. Das Axiom-Gate in `.github/workflows/lean.yml` nimmt pending-Sätze von der Pflicht aus, gedruckt zu werden. Es schlägt dagegen fehl, wenn ein pending-Satz in den Axiom-Ausgaben auftaucht oder nicht in `comparator.json` steht. Das Sorry-Gate ist unverändert: genau ein `sorry` je Satz, und nur in der Aussagedatei. Damit ist `mds_q9_of_length_eleven` auf dem PR-Stand bewiesen; `sorry` steht nur in `Challenge.lean`. **Für bush-excess ändert sich nichts**, die CI-Matrix ist jetzt `[bush-excess, mds-q9]`.
3. **Neue Checkerform statt „Pilot verallgemeinern“.** Neu ist die Reduktion auf normierte Syndrome ohne Nullkoordinate (Einheitsspalten, Skalarnormierung). Die gepackten Slots bestehen aus 4-Bit-Feldern, die beim Summieren nicht überlaufen, und die Abdeckung wird blockweise über `Cov lo hi` verkettet. Der Pilot-Checker (`Prs106`, generisch, 39 s für 6 561 Einträge) wird nicht weiterverwendet.
4. **Kodierung `s = a + 3b ↔ a + b·i`** wie im Datensatz `data/mds_q9`. Der Pilot hatte `3a + b`.
5. **Die Radiussätze gelten für Prüfmatrizen, die aus dem Datensatz abgeleitet sind.** Grundlage sind die Wortlisten von `n10k6-01` … `n10k3-01`, in systematischer Form `[A | I_m]`. Außerhalb von Lean ist geprüft, dass der Kern jeder Matrix genau die Wortliste ist. In Lean ist das **nicht** gezeigt, ebenso wenig die Gleichheit mit `PRS(10,k)_9` aus dem Bauplan. Das gehört in Stufe 3: Die Klassifikationszertifikate müssen ohnehin auf diese Codes zeigen.
6. **Fünf Radiussätze statt „vier“.** K6.4 hat zwei lineare Klassen, das ist im Bauplan schon so angelegt.
7. **`K3CouplingChain.lean` ist mitkopiert.** Theorem D hängt davon ab. In `bush-excess` ist diese Datei die geänderte Can-464-Datei; deshalb steht ihre SHA in `tools/bush-excess-source.sha256` (gegen bush-excess), nicht in `can464-source.sha256`.
8. **Die Radiussätze stehen in `Additional.lean`, nicht in `Challenge.lean`.** Sie sind Zwischenschritte und keine Behauptung des Projekts.
9. **Werkzeuge.** Lokal kam die Toolchain über die GitHub-Releases, weil `release.lean-lang.org` gesperrt ist; die CI nutzt unverändert elan. Der CI-Schritt für den Erzeuger installiert numpy in einer venv.
10. **Pilotordner entfernt** in `bd06d1a`, nachdem Stufe 2 grün war (Lauf `50855396387`). Der Pilot bleibt im Verlauf, letzter Stand `3ac77c9`. `LAUFPROTOKOLL.md` des Pilots, auf das der Bauplan verweist, ist dort abrufbar.

## 6. KI-Transparenz (RULES §8)

`mds-q9/formalization.yaml` (Abschnitt `automation`) nennt je Idee das Modell:

| Idee | Modell |
|---|---|
| Kette und Bauplan mit Pilot | Claude (Opus-Sitzungen) |
| HP und der Vorschlag, H4 durch HP zu ersetzen | Claude (Fable-Sitzung) |
| B4 | Claude (Opus) |
| T8-Parität, Nr. 316 | Codex/ChatGPT (OpenAI, Sitzungslabel Astra) |
| Radius-Checker der Stufe 2 und Ableitung der Prüfmatrizen | Claude (Opus, diese Sitzung) |
| Gegenlesen | Gemini und ChatGPT |

Alle Lean-Dateien stammen aus Claude-Code-Sitzungen. Ein Review hat es noch nicht gegeben (`review: none`).

## 7. Offene Punkte

- `mds_q9` selbst: Stufen 3–5 und B4.
- Lean-Verbindung zwischen `linCode H m` und den Klassen des Datensatzes (§5.5).
- Die Untergrenzen der Radien sind nicht in Lean bewiesen und werden für die Kette auch nicht gebraucht.
- Zuordnung der 11 Quadrate zu a–k (nur Benennung, ohne Folgen für die Aussage).
- `RULES.md` §7 (Lean-Ort) ist weiterhin nicht angepasst, wie schon im Bauplan.

## Folgeauftrag (Stufe 3)

```
Claude Code (Opus, high) – Lean MDS q = 9, Stufe 3 (Schichtschritt-Infrastruktur, Voraussetzung HP)

Repos: github.com/Justus42/combinatorics-lean (Lean, eigener Branch + PR) und
github.com/Justus42/covering-arrays-theory (lesen; Bericht auf eigenem Branch + PR).
THEOREMS, RUN_LOG, STATUS, FERNZIEL in covering-arrays-theory nicht ändern.

Grundlage: docs/fernziel/LEAN_MDS_Q9_BAUPLAN_OPUS.md (§§1.3, 2, 5 Stufe 3, 6.2),
docs/fernziel/LEAN_MDS_Q9_STUFE12_OPUS.md (Stand, Checkerform, Messwerte), die Kette
MDS_Q9_T7_OPUS.md, MDS_Q9_REST_OPUS.md, MDS_4_11_9_OPUS.md und der Datensatz data/mds_q9.
Projekt: combinatorics-lean/mds-q9/ (Stufe 1 + 2 fertig: mds_q9_of_length_eleven,
fünf Radiussätze radius_n10k* in Additional.lean, Checker MdsQ9/Radius/Checker.lean).

Ziel Stufe 3: Schichtlemma, Invarianz unter CodeEquiv, Kandidaten-Checker,
Suchbaum-Checker (Bitmengen) mit Korrektheitsbeweis, Färbungs-Checker,
Isomorphiezertifikate, Export-Pipeline (Bauplan §6.2); Anwendung auf K4 und K5:
"kein (11, 9^4, 8)" und "kein (11, 9^5, 7)", bedingt auf die Basen (7-/6-MOLS) wie im
Bauplan; dabei die Radiussätze K4.2 und K5.3 anschließen. Dazu die Lean-Verbindung
"linCode H m ist die Klasse n10k*-* des Datensatzes" (Bauplan-Abweichung 5 im Bericht
Stufe 1+2), soweit K4/K5 sie brauchen.
Muster für schnelle Checker: Nat-Primitive, gepackte Tabellen, Blöcke ≤ 1 024 Einträge
je Deklaration, ≤ 16 Blöcke je Datei, Erzeuger in tools/ mit --check in der CI.

Regeln: kein sorry auf dem PR-Stand außer den pending-Sätzen von Challenge.lean
(tools/pending-theorems.json), kein native_decide, Axiome nur
propext/Classical.choice/Quot.sound (#print axioms im Bericht); KI-Transparenz nach
RULES §8 auch in formalization.yaml. Palomar: nichts einreichen.
Arbeite paketweise: Jedes Paket endet mit grüner CI. Reicht die Sitzung nicht, hör an
einer sauberen Paketgrenze auf und liefere einen fertigen Folgeauftrag.
Lieferung: PR in combinatorics-lean; Bericht docs/fernziel/LEAN_MDS_Q9_STUFE3_OPUS.md in
covering-arrays-theory (Stand je Satz, Kernelzeiten und Speicher, Abweichungen, HANDOVER,
Folgeauftrag).
```

Parallel möglich, laut Bauplan §5 Stufe 5a: die K7.1-Erkundung, also einen DLX-Teilbaum im Kernel messen. Sie entscheidet früh über den kritischen Pfad.

## HANDOVER

```
branch: claude/wizardly-lovelace-pzy77g (combinatorics-lean und covering-arrays-theory)
commit: combinatorics-lean 1b3cce4 (Stufe 1), 3ac77c9 (Stufe 2), bd06d1a (Pilot entfernt), 1cea613 (README)
target: Lean MDS q = 9, Stufe 1 + 2, Voraussetzung HP
ergebnis: Stufe 1 bewiesen (mds_q9_of_length_eleven: E <= kein (11, 9^t, 12-t), t = 4..7; T2, T3, T8, t >= 9, R0);
  Hauptsatz mds_q9 : HP -> MdsConjectureQ9 gestellt, pending; Stufe 2 bewiesen (fünf Radiussätze
  n10k6 <= 3, n10k5-01/02 <= 4, n10k4 <= 5, n10k3 <= 6); Axiome überall propext/choice/Quot.sound;
  Kernel Radien 345 s gesamt, <= 4,1 GiB je Datei; CI-Build 4 min 14 s
live_record: keiner
run_log (letzte 3, unverändert): nicht geändert (Auftrag)
gate_status: CI 50850289708 (Stufe 1) grün, 50855396387 (Stufe 2) grün, 50857356318 (Pilot entfernt) grün;
  Negativkontrolle 50859049000: Axiom- und Sorry-Gate rot in beiden Projekten (erwartet);
  Gates: Quellregeln, bush-excess-SHA 11/11, compare_statements + Selbsttest (15/15 erkannt),
  gen_radius --check, native_decide-Verbot, Axiom-Gate (10 Zeilen), Sorry-Gate (Challenge 2/2)
files: combinatorics-lean: neu mds-q9/ (Projekt), geändert .github/workflows/lean.yml (Matrix, SHA-Schritt,
  Erzeuger-Schritt, pending im Axiom-Gate), README.md; entfernt mds-q9-pilot/; bush-excess unberührt.
  covering-arrays-theory: neu docs/fernziel/LEAN_MDS_Q9_STUFE12_OPUS.md; geschützte Pfade unberührt
deviations: HP statt H4; pending-Mechanismus (CI-Änderung); neue Checkerform (normierte Syndrome ohne
  Nullkoordinate, 8^(m-1) Einträge); Kodierung a + 3b; Radien über aus dem Datensatz abgeleitete H
  (Gleichheit mit den Klassen nicht in Lean); K3CouplingChain mitkopiert; Zuordnung a-k offen
unverified: Kern(H) = Wortliste des Datensatzes nur außerhalb Lean geprüft (B); Untergrenzen der Radien nur
  gerechnet (B); Aufwandsschätzung Stufe 3 aus dem Bauplan übernommen (C)
repro: cd combinatorics-lean/mds-q9 && lake exe cache get && lake build;
  python3 -I tools/gen_radius.py --check (numpy); python3 -I tools/compare_statements.py --self-test
decision_question: (1) Stufe 3 nach dem Folgeauftrag oben beauftragen? (2) Stufe 5a (K7.1-Messung)
  parallel vorziehen? (3) Pending-Mechanismus im Axiom-Gate so akzeptieren?
```
