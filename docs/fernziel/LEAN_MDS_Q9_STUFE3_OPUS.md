# Lean MDS `q = 9`, Stufe 3: Schichtschritt-Infrastruktur und K4 (Voraussetzung HP)

**Stand:** 21.12.2026, Claude (Opus). Auftrag „Claude Code (Opus, high) – Lean MDS q = 9, Stufe 3 (Schichtschritt-Infrastruktur, Voraussetzung HP)“. Grundlage: [`LEAN_MDS_Q9_BAUPLAN_OPUS.md`](LEAN_MDS_Q9_BAUPLAN_OPUS.md) (§§1.3, 2, 5 Stufe 3, 6.2), [`LEAN_MDS_Q9_STUFE12_OPUS.md`](LEAN_MDS_Q9_STUFE12_OPUS.md), die Kette [`MDS_Q9_T7_OPUS.md`](MDS_Q9_T7_OPUS.md), [`MDS_Q9_REST_OPUS.md`](MDS_Q9_REST_OPUS.md), [`MDS_4_11_9_OPUS.md`](MDS_4_11_9_OPUS.md) und der Datensatz `data/mds_q9`.

Lean-Teil: `Justus42/combinatorics-lean`, Ordner `mds-q9/`, Branch `claude/wizardly-lovelace-pzy77g`, Commit `e3290fa` ([PR #10](https://github.com/Justus42/combinatorics-lean/pull/10)). Exporter: dieses Repo, `scripts/fernziel/lean_export/` (Commit `bbfa2b4`, auf demselben Branch wie dieser Bericht).

## Ergebnis in Kürze

- **K4 ist unter B7 bewiesen.** `MdsQ9.no_code_eleven_t4_of_B7`: Wenn jeder `(9, 9², 8)`-Code (also jedes System von 7 MOLS der Ordnung 9) zu einem der 11 Vertreter `n09k2-01 … n09k2-11` äquivalent ist (B7), gibt es keinen `(11, 9⁴, 8)`-Code. Dazu gehört `MdsQ9.radius_t3_of_B7`: Unter B7 hat jeder `(10, 9³, 8)`-Code Überdeckungsradius ≤ 6. Das ist K4.1 zusammen mit K4.2, angeschlossen an `radius_n10k3` aus Stufe 2.
- **Lean prüft auch die Vertreter selbst.** `MdsQ9.isCode_rep7` (unbedingt): Die 11 Wortlisten sind `(9, 81, 8)`-Codes. B7 nennt also 11 Codes der richtigen Art. Dass die Liste vollständig ist, ist der Inhalt von B7.
- **Die Lean-Verbindung „`linCode H m` ist die Klasse des Datensatzes“ ist für `n10k3-01` bewiesen.** `MdsQ9.Chain.linCode_K42_eq : linCode K42.H 7 = ofList 10 Iso.Dl`, wobei `Iso.Dl` die exportierte Wortliste von `n10k3-01` ist. Damit ist Bauplan-Abweichung 5 des Berichts zu Stufe 1+2 für K4 erledigt.
- **Infrastruktur, jeweils mit Korrektheitsbeweis:**
  - Schichtlemma: Verkürzung, Schichten eines MDS-Codes, Radius ⇒ keine Erweiterung
  - Invarianz unter `CodeEquiv`
  - Kandidaten-Checker: Tiefensuche mit gepackten 3-Bit-Zählern, ein `Nat.add` und ein `Nat.land` je Knoten
  - Färbungs-Checker: Propagation von einer Regenbogengruppe aus
  - Iso-Checker
  - `linCode` einer Matrix `[A | I₇]` liegt in einem gelisteten Code
  - Export-Pipeline: Exporter → `certs/` mit MANIFEST → Erzeuger `tools/gen_chain.py` mit `--check` in der CI
- **K5 ist nicht gemacht.** Die Paketgrenze liegt nach K4. Der Suchbaum-Checker (Bitmengen), den K5.1 für `n08k2-02` braucht, fehlt noch. Der Folgeauftrag unten ist fertig formuliert und mit Messwerten belegt.
- **Regeln eingehalten:**
  - Kein neues `sorry`, nur der pending-Satz `mds_q9` aus Stufe 1+2. Kein `native_decide`.
  - Alle 13 `#print axioms` in `Checks.lean` zeigen nur `[propext, Classical.choice, Quot.sound]`.
  - THEOREMS, RUN_LOG, STATUS und FERNZIEL sind unverändert. Bei Palomar ist nichts eingereicht.
- **CI:** Das Paket endet mit grüner CI: Lauf `50875450093` auf `e3290fa`. bush-excess und mds-q9 sind grün, ebenso Axiom- und Sorry-Gate sowie der neue Schritt „Chain certificates …“.

## 1. Stand je Satz

Neue Sätze in `Additional.lean`. Ihre Aussagetexte sind in `tools/compare_statements.py` festgeschrieben, Prüfung 8 mit Selbsttest.

| Satz | Aussage | Stand |
|---|---|---|
| `MdsQ9.isCode_rep7` | `∀ p < 11, IsCode (Chain.rep7 p) 81 8` | **bewiesen**, unbedingt |
| `MdsQ9.radius_t3_of_B7` | `B7 → ∀ Y : Finset (Fin 10 → Fin 9), IsCode Y (9 ^ 3) 8 → ∀ u, ∃ y ∈ Y, hammingDist u y ≤ 6` | **bewiesen** (K4.1 + K4.2) |
| `MdsQ9.no_code_eleven_t4_of_B7` | `B7 → ∀ C : Finset (Fin 11 → Fin 9), ¬ IsCode C (9 ^ 4) 8` | **bewiesen** (K4) |

Die Hypothese B7 steht im Aussagetext ausgeschrieben:

```lean
(∀ X : Finset (Fin 9 → Fin 9), IsCode X 81 8 → ∃ p < 11, CodeEquiv X (Chain.rep7 p))
```

Dabei gilt `Chain.rep7 p = ofList 9 (rep7L.getD p [])`. `rep7L` sind die 11 Wortlisten in `MdsQ9/Chain/Reps7.lean`, je ein Wort als Zahl `∑ j 9^j w_j`, sortiert. `compare_statements` prüft drei Dinge:

- die Definition von `rep7`,
- die Liste `rep7L = [rep7W00, …, rep7W10]`,
- dass jede Liste genau die Wörter des Vertreters in `certs/k4.json` enthält.

Die SHA-256 von `k4.json` prüft die CI gegen `certs/MANIFEST.json`. Den Abgleich mit `sha256_words` des Datensatzes hat der Exporter gemacht. Er steht auch in den Docstrings.

Aus Stufe 1 + 2 unverändert:

- `mds_q9` (pending)
- `mds_q9_of_length_eleven`
- T2, T3, T8, Kugelpackung
- die fünf Radiussätze

Hilfssätze im Projekt (nicht in `Additional.lean`), Auswahl:

| Satz | Datei | Inhalt |
|---|---|---|
| `card_layer` | `Chain/Layer.lean` | Jedes Symbol kommt in der letzten Spalte eines MDS-Codes `9^t`-mal vor. |
| `isCode_shorten`, `far_of_layer` | `Chain/Layer.lean` | Die Verkürzung ist MDS. Andere Schichten haben auf den ersten `n` Spalten Abstand ≥ `n − t`. |
| `no_code_of_radius` | `Chain/Layer.lean` | Radius ≤ `n − t − 1` für alle Codes der Länge `n` ⇒ keine Erweiterung auf Länge `n + 1`. |
| `shorten_image_ext`, `radius_of_extMap`, `radius_image` | `Chain/Layer.lean`, `Iso.lean` | Invarianz unter `CodeEquiv` (Spaltenpermutation, Symbolpermutationen). |
| `cand_of_dfs` | `Chain/Cand.lean` | Kandidaten-Checker: Jedes Wort der Länge 9, das mit jedem Wort von `R` in höchstens 2 Koordinaten übereinstimmt, liegt in `L`. |
| `color_spec` | `Chain/Color.lean` | Färbungs-Checker, siehe §3.2. |
| `isoChk_spec`, `dec_psiR` | `Chain/Iso.lean` | Iso-Checker. |
| `eq_of_linCode`, `linCode_sub`, `mem_linCode_of_syn` | `Chain/Iso.lean` | Systematische Form `[A | I₇]`: Ein Codewort ist durch die ersten drei Koordinaten bestimmt. Die Syndromprüfung läuft in `Nat`. |
| `linCode_K42_eq` | `Chain/T4.lean` | `linCode K42.H 7 = ofList 10 Iso.Dl` (Klasse `n10k3-01`) |

## 2. Beweis von K4 in Lean

Die Datei ist `MdsQ9/Chain/T4.lean`. Der Beweis folgt der Kette Nr. 317 (Schritt K4).

1. **Reduktion.** Nach `no_code_of_radius` mit `n = 10`, `t = 3` genügt: Jeder `(10, 9³, 8)`-Code `Y` hat Radius ≤ 6.
2. **Normierung.** `X := shorten Y` ist ein `(9, 81, 8)`-Code (`isCode_shorten`). B7 liefert `p < 11`, `σ` und `π` mit `rep7 p = X.image (equivMap σ π)`. `Y' := Y.image (extMap σ π)` ist wieder ein Code mit `shorten Y' = rep7 p` (`shorten_image_ext`). Es genügt der Radius von `Y'` (`radius_of_extMap`).
3. **K4.1.** `pref Y'` sind die Präfixe der Wörter mit letztem Symbol ≠ 0. Es sind genau 648 (`card_pref`, über `card_layer`). Nach `far_of_layer` liegen sie alle in der Kandidatenmenge von `rep7 p` (`pref_sub`). Für die 10 Spezies `p ≠ 0` hat die Kandidatenmenge 0, 0, 216, 216, 54, 0, 0, 96, 96 bzw. 36 Wörter, also weniger als 648. Das ist ein Widerspruch (`no_species`).
4. **`p = 0` (`n09k2-01`):**
   - Es gibt genau 648 Kandidaten, also `pref Y' = ofList 9 C00.L`. Zu jedem Kandidaten `v` wählt `choose!` das Wort `W v ∈ Y'`. Sei `f v` sein letztes Symbol.
   - Zwei Kandidaten mit 2 bis 8 gemeinsamen Koordinaten haben verschiedene `f`. Gleiche Präfixe sind ausgeschlossen, und `Y'` hat Mindestabstand 8.
   - `color_spec` liefert `f v = ρ (g v)`. Dabei ist `g` die Zertifikatsfärbung, und `ρ k = f (rb (k − 1))` ist injektiv auf `1..8` und trifft 0 nicht.
   - Daraus entsteht die Permutation `τ` mit `0 ↦ 0` und `k ↦ ρ k`.
5. **K4.2.** Das Iso-Zertifikat (`σ_I`, `π_I`) bildet jedes Wort `c ∈ linCode K42.H 7` auf ein Wort von `Y_g = (rep7 0 × {0}) ∪ {(c_v, g v)}` ab. Danach wendet man `τ` auf die letzte Spalte an. Das Bild liegt dann in `Y'`:
   - Wörter `(x, 0)` liegen in `Y'` über `shorten Y' = rep7 0` und `τ 0 = 0`.
   - Wörter `(c_v, g v)` werden zu `(c_v, f v) = W v`.

   `radius_image` überträgt den Radius ≤ 6 von `linCode K42.H 7` (`Radius.radius_n10k3`) auf `Y'`.

Das Iso-Zertifikat braucht `linCode K42.H 7 ⊆ ofList 10 Dl`. `linCode_sub` liefert diese Inklusion so: Jedes Codewort ist durch seine ersten drei Koordinaten bestimmt (`eq_of_linCode`, wegen der Form `[A | I₇]`). Wort `i` der Liste `Dl` hat die ersten drei Koordinaten `i` und liegt im Code. Das zeigt die Syndromprüfung `hsyn` in `Nat`. Die umgekehrte Inklusion ergibt `linCode_K42_eq`.

## 3. Die Checker

### 3.1 Kandidaten (`Chain/Cand.lean`)

Der Zustand ist `S = ∑_i 8^i (1 + c_i)`. Dabei ist `c_i` die Zahl der bisherigen Übereinstimmungen mit Wort `i` von `R` (81 Felder zu 3 Bit, 243 Bit). Eine weitere Koordinate addiert den Tabelleneintrag `tabOf R j v = ∑_i 8^i [Ziffer j von Wort i = v]`. Ein Ast wird abgeschnitten, sobald ein Feld 4 erreicht, das heißt bei Übereinstimmung 3. Das zeigt `S &&& TOP ≠ 0` mit `TOP = ∑_i 8^i · 4`. An den Blättern prüft der Kernel `L.contains e`.

Der Korrektheitsbeweis (`dfs_spec`) läuft per Induktion über die Tabellenzeilen. Er braucht nur eine Richtung: Liegen alle Felder unter 4, dann ist `S &&& TOP = 0` (`packS_land`, über `Nat.testBit_two_pow_mul_add`). Die Tabellen `rows`, `TOP` und `S0` stehen als Literale im Zertifikat. Der Kernel vergleicht sie je einmal mit `tabOf`, `topOf` und `rootOf`.

Je Spezies gibt es 9 Deklarationen `b0 … b8`, eine je Wert der ersten Koordinate (`branch`, `dfs_of_branch`). Der Suchbaum hat rund 44 000 Knoten je Spezies.

### 3.2 Färbung (`Chain/Color.lean`)

Der Verträglichkeitsgraph „Übereinstimmung ≤ 1“ auf den 648 Kandidaten von `n09k2-01` ist **keine** Vereinigung von Cliquen: Grad 395, zusammenhängend. Die Zerlegung folgt deshalb nicht aus den Cliquen. Sie folgt aus einer Propagation:

- **Regenbogen `rb`.** Die 8 Kandidaten mit den kleinsten ersten beiden Koordinaten stimmen paarweise in ≥ 2 Koordinaten überein. Sie bekommen die Farben 1..8.
- **Schritte `steps`.** Jede weitere Ecke `v` hat zu jeder der 7 anderen Farben einen schon gefärbten Konfliktnachbarn. Konflikt heißt hier: 2 bis 8 gemeinsame Koordinaten. Damit ist `f v` erzwungen (`pigeon`: 8 verschiedene Symbole ≠ 0 erschöpfen `Fin 9 \ {0}`).

Der Kernel führt die gefärbten Ecken als Bitmenge `D` (`Nat.testBit`, `|||`). Am Ende muss `D = 2^648 − 1` sein. Wörter und Farben stehen gepackt in `PW` (32 Bit je Wort) und `PG` (4 Bit je Farbe). Eine Färbung mit 640 Propagationsschritten genügt.

### 3.3 Isomorphie (`Chain/Iso.lean`)

- Spaltenpermutation `sig` und Symbolpermutationen `pi` stehen als Listen. `isPermL` prüft, dass sie Permutationen sind. `permOf` baut daraus mit `Equiv.ofBijective` die `Equiv.Perm`.
- Für jedes Wort `d` von `Dl` vergleicht `isoChk` die Zahl des Bildes `psiR sig pi d 10` mit dem Wort `Y x` des Zertifikatsindex `x`.
- `dec_psiR` identifiziert `psiR` mit `equivMap`.

### 3.4 Export-Pipeline (Bauplan §6.2)

1. **Exporter.** `covering-arrays-theory/scripts/fernziel/lean_export/export.py k4` liest `data/mds_q9` und prüft `sha256_words`. Er rechnet:
   - die Kandidaten durch Tiefensuche,
   - die Propagation,
   - das Iso mit nauty (`pynauty` 2.8.8.1).

   Jede Zahl prüft er unabhängig nach. Er schreibt `out/k4.json` (59 642 Byte, SHA-256 `b7c40e3f…f749`) und `out/MANIFEST.json` (SHA, Befehl, SHA des Exporters `c065fe06…cb3d`).
2. **Import.** `combinatorics-lean/mds-q9/tools/import_certs.py --repo … --commit bbfa2b4 k4` liest die Dateien mit `git show` am Commit. Es prüft die SHA gegen das MANIFEST des Exporters und schreibt `certs/k4.json` und `certs/MANIFEST.json` (Quell-Repo und Commit, SHA, Befehl, Exporter-SHA).
3. **Erzeuger.** `tools/gen_chain.py` (nur Standardbibliothek) erzeugt `MdsQ9/Chain/Reps7.lean` und `MdsQ9/Cert/K4/*.lean`:
   - 11 Kandidatenmodule,
   - `Color.lean`,
   - `Iso.lean`.

   Vorher simuliert er jeden Checker auf den Daten.
4. **CI.** Der neue Schritt „Chain certificates match MANIFEST and regenerate byte for byte“ ruft `import_certs.py --check` und `gen_chain.py --check` auf.

Blockgrenzen: höchstens 729 Listeneinträge je Deklaration (`Dl`, `Xl`), 640 Schritte in `steps`, höchstens 16 Deklarationen je Datei.

## 4. Kernelzeiten und Speicher

Gemessen lokal mit Lean 4.35.0 (4 Kerne, 15 GB), je Modul einzeln. Angegeben sind Wandzeit und maximaler RSS. Allein der Import von Mathlib kostet 4,7 s und 3,3 GiB RSS. Der RSS besteht großenteils aus gemappten `.olean`-Dateien.

| Modul | Zeit | RSS | Inhalt |
|---|---|---|---|
| `Cert/K4/C00` | 60 s | 3,6 GiB | `n09k2-01`, 648 Kandidaten, 9 Äste |
| `Cert/K4/C01` … `C10` | 37–41 s je | 3,4 GiB | übrige Spezies |
| `Cert/K4/Color` | 29 s | 4,9 GiB | Regenbogen + 640 Schritte |
| `Cert/K4/Iso` | 35 s | 5,4 GiB | Iso, Syndrome, `sysShape` |
| `Chain/Reps7Ok` | 29 s | 3,2 GiB | 11 × Paarprüfung der Vertreter |
| `Chain/Layer`, `Words`, `Cand`, `Color`, `Iso`, `T4` | je ≈ 5 s | 3,7 GiB | Beweise ohne Rechnung |

Summe der Kernelarbeit von Stufe 3: rund 9 min CPU. CI-Build mds-q9 (Lauf `50875450093`): Build-Schritt 7 min 33 s (Stufe 1+2: 4 min 14 s), ganzer Job 10 min 29 s.

Zwei Speicherfallen bin ich unterwegs begegnet, beide sind behoben:

1. `decide` auf `c ∈ linCode H 7` zählt `Finset.univ` durch, also 9¹⁰ Wörter. Das führte zu OOM. Lösung: über `mem_filter` auf das Prädikat gehen.
2. Die Syndrome als `Finset.sum` über `GF(9)` kosteten im Kernel 11 GiB. Lösung: die Syndrome in `Nat` (`addN`, `mulN`, `synAux`) und die Brücke `decN_synAux`. Danach 35 s und 5,4 GiB für das ganze Modul.

## 5. Abweichungen vom Bauplan

1. **Zerlegung durch Propagation statt Cliquenzerlegung** (§3.2). Der Verträglichkeitsgraph ist keine Vereinigung von Cliquen. Die Färbung ist trotzdem bis auf eine Permutation der Farben erzwungen, und genau das prüft der Checker.
2. **Kein Suchbaum-Checker über Bitmengen in diesem Paket.** K4 braucht ihn nicht, weil alles erzwungen ist. Er ist der Kern des Folgeauftrags (K5.1, `n08k2-02`).
3. **Vertreter in einem Datenmodul**, nicht in `Challenge.lean`. `Reps7.lean` wird erzeugt. `compare_statements` prüft es gegen `certs/k4.json`, und die CI prüft `k4.json` gegen MANIFEST.
4. **B7 statt H4** als Voraussetzung von K4, wie im Auftrag („bedingt auf die Basen“). Die Ableitung B7 ⇐ H4 gehört zu Stufe 4 (B5–B8).
5. **`linCode` = Datensatzklasse nur für `n10k3-01`.** Das ist die einzige Klasse, die K4 braucht. `eq_of_linCode`, `linCode_sub` und `isoChk` sind auf 7 Prüfzeilen und 729 Wörter zugeschnitten. Für `n10k4-01` (K5) sind sie auf `m = 6` und 6561 Wörter zu verallgemeinern.
6. **Ein Kandidatenmodul je Spezies mit 9 Ast-Deklarationen** statt Blöcken nach Einträgen. Die Speicherlast je Datei bestimmt der Mathlib-Import, nicht der Suchbaum.

## 6. KI-Transparenz (RULES §8)

Von Claude (Opus, diese Sitzung) stammen:

- Checker und Beweise von Stufe 3: Schichtlemma, Invarianz, Kandidaten-, Färbungs- und Iso-Checker, `linCode`-Brücke
- Exporter, Import und Erzeuger
- die Propagationsidee anstelle der Cliquenzerlegung

`formalization.yaml` (`automation.methods[0].tool_setup`, `status`, `fidelity`, `alignment`) und `README.md` sind entsprechend ergänzt. Die Kette selbst (K4, Nr. 317) stammt aus früheren Opus-Sitzungen. Die Datensatzklassen stammen aus `data/mds_q9`.

## 7. Offene Punkte

- **K5** (Folgeauftrag unten), danach K6 und K7 (Stufen 4–5).
- **B7 und B6 aus H4 ableiten** (Stufe 4, B5–B8): Dann wird K4 bedingt nur noch auf H4 bzw. HP.
- **Eine zweite Lesung** der neuen Aussagetexte (B7-Form, `CodeEquiv`-Richtung) durch ein anderes Modell, wie für Stufe 6 vorgesehen.

## Folgeauftrag (Stufe 3, Teil 2: K5)

> **Claude Code (Opus, high) – Lean MDS q = 9, Stufe 3 Teil 2 (K5, Voraussetzung HP)**
>
> Repos: `Justus42/combinatorics-lean` (Lean, eigener Branch + PR) und `Justus42/covering-arrays-theory` (Exporter `scripts/fernziel/lean_export/`, Bericht auf eigenem Branch + PR). THEOREMS, RUN_LOG, STATUS, FERNZIEL nicht ändern.
>
> Grundlage: `docs/fernziel/LEAN_MDS_Q9_STUFE3_OPUS.md` (dieser Bericht), Bauplan §§2.2, 4.4, 6.2, Kette `MDS_Q9_REST_OPUS.md` (K5), Datensatz `data/mds_q9`. Projekt `combinatorics-lean/mds-q9/`: K4 unter B7 ist fertig (`no_code_eleven_t4_of_B7`), dazu die Checker `Chain/Cand`, `Color`, `Iso`, die Pipeline `export.py` → `tools/import_certs.py` → `tools/gen_chain.py`.
>
> **Ziel:** `no_code_eleven_t5_of_B6 : B6 → ∀ C : Finset (Fin 11 → Fin 9), ¬ IsCode C (9 ^ 5) 7`. Dabei ist B6 „jeder `(8, 9², 7)`-Code ist äquivalent zu einem der 15 Vertreter `n08k2-01 … n08k2-15`“. Zusätzlich `isCode_rep6`.
>
> **Schritte (gemessen in Python, `export.py`-Hilfen):**
> 1. **K5.1** (jeder `(9, 9³, 7)`-Code ≅ `n09k3-01`). Je Spezies `X` (8, 81, 7) die Kandidaten der Länge 8 mit Übereinstimmung ≤ 2 (Tiefensuche, je 40 915–43 883 Knoten). Kandidatenzahlen `n08k2-01 … 15`: 0, 1296, 0, 1080, 432, 192, 324, 0, 408, 0, 270, 384, 384, 84, 192.
>    - **Zählbeleg (< 648) für 13 Spezies.**
>    - **`n08k2-04` (dual Hall, 1080 Kandidaten):** Ausschluss über Tripelmuster. Nach dem Bericht der Kette gibt es 4608 Muster `(Spaltentripel, Werte)`, die weder von `X` noch von einem Kandidaten getroffen werden, aber in einem `(9, 9³, 7)`-Code (OA der Stärke 3, Index 1) getroffen sein müssen. Ein einziges solches Muster genügt als Zertifikat. Ein kleiner Checker prüft dann „kein Kandidat trifft das Muster“; die Zählung liefert der Kandidaten-Checker.
>    - **`n08k2-02` (desarg, 1296 Kandidaten, 2 Zerlegungen):** Hier braucht es den **Suchbaum-Checker** (Bauplan §4.4). Exakte Überdeckung der von `X` nicht getroffenen Muster durch 648 Kandidaten in 8 Klassen zu je 81, jede Klasse mit paarweiser Übereinstimmung ≤ 1. Zertifikat: gewählte Spalte je Knoten, Bitmengen als `Nat`. Korrektheit mit Beweis, Blätter = die 2 Lösungen. Danach je Lösung Propagation/Färbung wie K4 und Iso zu `n09k3-01`.
> 2. **K5.2** (jeder `(10, 9⁴, 7)`-Code ≅ `n10k4-01`). Kandidaten von `n09k3-01` der Länge 9 mit Übereinstimmung ≤ 3: 5832 = 8 · 729, erzwungen (Tiefensuche 105 796 Knoten, Zähler 729 × 3 Bit; `cand_of_dfs` auf Länge `n` und Schwelle `s` verallgemeinern, Startwert der Felder `3 − s`). Färbung durch Propagation, Iso zu `n10k4-01`.
> 3. **K5.3** über `radius_n10k4` und `linCode K53.H 6 = n10k4-01`. `eq_of_linCode`, `linCode_sub` und `isoChk` auf `m = 6`, 4 Informationsstellen und 6561 Wörter verallgemeinern; `Dl` in Blöcken ≤ 1024.
> 4. Exporter um `k5` erweitern (Kandidaten, Muster, Suchbaum, Färbungen, Isos), Import, Erzeuger, CI wie bei K4.
>
> **Regeln:** wie Stufe 3, also:
> - kein `sorry` außer den pending-Sätzen, kein `native_decide`
> - Axiome nur `propext`/`Classical.choice`/`Quot.sound` (`#print axioms` im Bericht)
> - KI-Transparenz nach RULES §8 auch in `formalization.yaml`
> - Speicher je Modul unter 6 GiB RSS halten (CI-Läufer 16 GB, 4 parallele Module)
> - Palomar: nichts einreichen
>
> Arbeite paketweise, jedes Paket endet mit grüner CI.
>
> **Lieferung:** PR in combinatorics-lean; Bericht `docs/fernziel/LEAN_MDS_Q9_STUFE3B_OPUS.md` (Stand je Satz, Kernelzeiten und Speicher, Abweichungen, HANDOVER, Folgeauftrag).

## HANDOVER

- **Lean.** `combinatorics-lean`, Branch `claude/wizardly-lovelace-pzy77g`, Commit `e3290fa`, [PR #10](https://github.com/Justus42/combinatorics-lean/pull/10).
  - Neue Ordner: `mds-q9/MdsQ9/Chain/`, `mds-q9/MdsQ9/Cert/K4/`, `mds-q9/certs/`.
  - Neue Werkzeuge: `tools/import_certs.py`, `tools/gen_chain.py`.
  - Geändert: `Additional.lean`, `Checks.lean`, `tools/compare_statements.py`, `formalization.yaml`, `README.md`, `.github/workflows/lean.yml` (ein neuer Schritt).
- **Exporter.** `covering-arrays-theory/scripts/fernziel/lean_export/export.py`, Ausgabe in `out/`. Er braucht `pynauty` (pip, 2.8.8.1), sonst nur die Standardbibliothek.
- **Neu erzeugen:**
  1. `python3 scripts/fernziel/lean_export/export.py k4` in covering-arrays-theory, dann committen.
  2. `python3 tools/import_certs.py --repo <Pfad> --commit <sha> k4` in `mds-q9/`.
  3. `python3 tools/gen_chain.py`.
  4. `lake build`.
- **Lokal bauen.** Lake baut bis zu 4 Module parallel. Mit 15 GB ging das knapp nicht, als `Iso` noch 11 GiB brauchte; jetzt liegt jedes Modul unter 5,5 GiB. Bei Speichermangel einzeln bauen, etwa `lake build MdsQ9.Cert.K4.C00`.
- **Stolperstellen:**
  - `decide` nie auf `Finset`-Mitgliedschaft in `univ.filter` anwenden.
  - `GF(9)`-Rechnung in großen Kernelprüfungen in `Nat` führen.
  - `choose!` erzeugt die Auswahlfunktion für die Kandidatenwörter.
  - `interval_cases` mit `exacts [b0, …]`; mit `assumption` geht es nicht, weil die Äste globale Sätze sind.
