# Lean MDS `q = 9`, Stufe 4 Teil 1: K6.1 unter B5 (Voraussetzung HP)

**Stand:** 22.12.2026, Claude (Opus). Auftrag „Claude Code (Opus 5.5, high) – Lean MDS q = 9, Stufe 4 Teil 1 (K6 unter B5, Voraussetzung HP)“.

**Grundlage:**
- [`LEAN_MDS_Q9_STUFE3B_OPUS.md`](LEAN_MDS_Q9_STUFE3B_OPUS.md) (Folgeauftrag, HANDOVER, §5)
- [`LEAN_MDS_Q9_BAUPLAN_OPUS.md`](LEAN_MDS_Q9_BAUPLAN_OPUS.md) (§§2.2, 4.4, 5)
- die Kette [`MDS_Q9_REST_OPUS.md`](MDS_Q9_REST_OPUS.md) §3 (`t = 6`)
- der Datensatz `data/mds_q9`

**Lean-Teil:** `Justus42/combinatorics-lean`, Ordner `mds-q9/`, Branch `claude/quirky-clarke-82qd6c`, Commit `c26f9a4` ([PR #12](https://github.com/Justus42/combinatorics-lean/pull/#12)).

**Exporter:** dieses Repo, `scripts/fernziel/lean_export/`, auf demselben Branch wie dieser Bericht: Schritt `k6a` in Commit `10fe9a4` (Quelle von `certs/k6a.json`), Schritt `k6m` (Messungen) in Commit `8105699`.

## Ergebnis in Kürze

- **K6.1 ist unter B5 bewiesen.** `MdsQ9.equiv_t3_6_of_B5`: Angenommen, jeder `(7, 9², 6)`-Code (also jedes System von 5 MOLS der Ordnung 9) ist zu einem der 56 Vertreter `n07k2-01 … 56` äquivalent (B5). Dann ist jeder `(8, 9³, 6)`-Code zu einem der fünf Codes `n08k3-01 … 05` äquivalent.
- **`MdsQ9.isCode_rep5`** gilt unbedingt: Die 56 Wortlisten sind `(7, 81, 6)`-Codes.
- **Schnitt nach K6.1.** K6.2–K6.4 und `no_code_eleven_t6_of_B5` sind nicht gebaut. Der Auftrag erlaubt diesen Schnitt („K6.1 allein ist ein sinnvoller Schnitt“). Die Gründe stehen in §4:
  - K6.1 allein kostet lokal rund 2,4 h Modulzeit (§5).
  - Mit den heutigen Checkern bräuchte K6.3 mindestens 3 × 52 505 Suchbaumknoten über Masken mit 52 488 Bit. K6.4 bräuchte für `n10k5-03` eine Kandidatensuche mit rund 2,1 Mio. Knoten. Beides passt nicht in die 90 min der CI.
- **Neuer Befund für den Folgeauftrag:** Ein Zählschritt (§4.3) ersetzt K6.3 und K6.4 ganz:
  - Hat jede Verkürzung eines `(n + 1, 9^(t+1))`-MDS-Codes höchstens `9^(t+1) − 9^t` Kandidaten, so ist sein Überdeckungsradius höchstens `n − t − 1`.
  - Die drei Klassen `n09k4-01 … 03` haben je genau 52 488 Kandidaten (gemessen).
  - Damit reicht nach K6.2 eine Kandidatensuche je Klasse. Die Schichten mit 52 488 Ecken, die Isomorphismen nach `n10k5-*` und die Suche über `n10k5-03` entfallen.
- **Neue Bausteine, jeweils mit Korrektheitsbeweis:**
  - `Chain/CandS.lean`: Der Kandidatenchecker hat jetzt als Kandidatenliste genau die Liste der Blätter seiner Tiefensuche, in Suchreihenfolge. Es gibt einen Satz je Wert der ersten Koordinate.
  - `Chain/LayersEquiv.lean`: der Schichtschritt für allgemeine Länge, mit einer Code-Äquivalenz als Ergebnis.
- **Färbung:** Die Propagation aus K4 bleibt in allen 23 Lösungen von K6.1 stehen, und zwar bei allen 1701 Regenbogengruppen (§4.4). In K6.2 und K6.3 bleibt sie bei den geprüften Gruppen ebenfalls schon im ersten Schritt stehen. Das billigere Zertifikat ist also die Schicht-Überdeckung (`layers_iso`).
- **Regeln eingehalten:**
  - Kein neues `sorry`; offen bleibt nur der pending-Satz `mds_q9`. Kein `native_decide`.
  - Alle 19 `#print axioms` in `Checks.lean` zeigen nur `[propext, Classical.choice, Quot.sound]` (§1).
  - Jedes Modul bleibt unter 6 GiB RSS; das größte braucht 4,96 GiB (§5).
  - THEOREMS, RUN_LOG, STATUS und FERNZIEL sind unverändert. Bei Palomar ist nichts eingereicht.
- **CI:** Das Paket endet mit grüner CI: Lauf `51000094072` auf `c26f9a4`. bush-excess und mds-q9 sind grün, ebenso Axiom- und Sorry-Gate und der Schritt „Chain certificates …“. Build-Schritt mds-q9 39 min 38 s (nach K5: 16 min 28 s), ganzer Job 42 min 26 s; `build.txt` SHA-256 `92ec3932f2664309153ece63e08a29a072d1a12b42bc14545bc6fa7e7373b7c9` (Artefakt `build-txt-mds-q9` des Laufs).

## 1. Stand je Satz

Neue Sätze in `Additional.lean`. Ihre Aussagetexte sind in `tools/compare_statements.py` festgeschrieben (Prüfung 8, mit 10 neuen Selbsttest-Änderungen).

| Satz | Aussage | Stand |
|---|---|---|
| `MdsQ9.isCode_rep5` | `∀ p < 56, IsCode (Chain.rep5 p) 81 6` | **bewiesen**, unbedingt |
| `MdsQ9.equiv_t3_6_of_B5` | `B5 → ∀ Y : Finset (Fin 8 → Fin 9), IsCode Y (9 ^ 3) 6 → ∃ q < 5, CodeEquiv Y (Chain.rep3_6 q)` | **bewiesen** (K6.1) |
| `no_code_eleven_t6_of_B5` | `B5 → ∀ C : Finset (Fin 11 → Fin 9), ¬ IsCode C (9 ^ 6) 6` | nicht gebaut (Folgeauftrag) |

Die Hypothese B5 steht im Aussagetext ausgeschrieben:

```lean
(∀ X : Finset (Fin 7 → Fin 9), IsCode X 81 6 → ∃ p < 56, CodeEquiv X (Chain.rep5 p))
```

`Chain.rep5 p = ofList 7 (rep5L.getD p [])` und `Chain.rep3_6 q = ofList 8 (rep3_6L.getD q [])` stehen in `MdsQ9/Chain/Reps5.lean` (erzeugt). `compare_statements` prüft:

- beide Definitionen,
- die Listen `rep5L = [rep5W00, …, rep5W55]` und `rep3_6L = [rep3_6W0, …, rep3_6W4]`,
- dass jede Liste genau die Wörter von `n07k2-01 … 56` bzw. `n08k3-01 … 05` in `certs/k6a.json` enthält.

Die SHA-256 von `k6a.json` prüft die CI gegen `certs/MANIFEST.json`. Den Abgleich mit `sha256_words` des Datensatzes macht der Exporter beim Lesen jeder Klasse.

**Zuordnung der Tabellennamen.** Die Tabellennamen des Datensatzes (`table_name`) sind gegenüber der Tabelle in `MDS_Q9_REST_OPUS.md` vertauscht. Ich verwende nur die IDs:

| `q` | ID | `table_name` | Herkunft in K6.1 | Fortsetzung (K6.2) |
|---|---|---|---|---|
| 0 | `n08k3-01` | `m3:t3c2` | `n07k2-01` | keine (0 Kandidaten) |
| 1 | `n08k3-02` | `m3:t3c1` | `n07k2-02` | `n09k4-01` (`m3:t4c1`) |
| 2 | `n08k3-03` | `m3:t3c4` | `n07k2-02` | `n09k4-02` (`m3:t4c0`) |
| 3 | `n08k3-04` | `m3:t3c3` | `n07k2-05` | `n09k4-03` (`m3:t4c2`) |
| 4 | `n08k3-05` | `m3:t3c0` | `n07k2-14` | keine (0 Kandidaten) |

Die Spalten „Herkunft“ und „Fortsetzung“ sind gerechnet (§4). Sie stimmen mit den Feldern `shortenings` des Datensatzes überein.

`#print axioms` (lokaler Build, `Checks.lean`, alle 19 Zeilen; neu sind die letzten zwei):

```
Checks.lean:22:0: 'MdsQ9.mds_q9_of_length_eleven' depends on axioms: [propext, Classical.choice, Quot.sound]
Checks.lean:24:0: 'MdsQ9.no_code_eleven_t2' depends on axioms: [propext, Classical.choice, Quot.sound]
Checks.lean:25:0: 'MdsQ9.no_code_eleven_t3' depends on axioms: [propext, Classical.choice, Quot.sound]
Checks.lean:26:0: 'MdsQ9.no_code_eleven_t8' depends on axioms: [propext, Classical.choice, Quot.sound]
Checks.lean:27:0: 'MdsQ9.no_code_sphere' depends on axioms: [propext, Classical.choice, Quot.sound]
Checks.lean:28:0: 'MdsQ9.radius_n10k6' depends on axioms: [propext, Classical.choice, Quot.sound]
Checks.lean:29:0: 'MdsQ9.radius_n10k5_01' depends on axioms: [propext, Classical.choice, Quot.sound]
Checks.lean:30:0: 'MdsQ9.radius_n10k5_02' depends on axioms: [propext, Classical.choice, Quot.sound]
Checks.lean:31:0: 'MdsQ9.radius_n10k4' depends on axioms: [propext, Classical.choice, Quot.sound]
Checks.lean:32:0: 'MdsQ9.radius_n10k3' depends on axioms: [propext, Classical.choice, Quot.sound]
Checks.lean:33:0: 'MdsQ9.isCode_rep7' depends on axioms: [propext, Classical.choice, Quot.sound]
Checks.lean:34:0: 'MdsQ9.radius_t3_of_B7' depends on axioms: [propext, Classical.choice, Quot.sound]
Checks.lean:35:0: 'MdsQ9.no_code_eleven_t4_of_B7' depends on axioms: [propext, Classical.choice, Quot.sound]
Checks.lean:36:0: 'MdsQ9.isCode_rep6' depends on axioms: [propext, Classical.choice, Quot.sound]
Checks.lean:37:0: 'MdsQ9.equiv_t3_of_B6' depends on axioms: [propext, Classical.choice, Quot.sound]
Checks.lean:38:0: 'MdsQ9.radius_t4_of_B6' depends on axioms: [propext, Classical.choice, Quot.sound]
Checks.lean:39:0: 'MdsQ9.no_code_eleven_t5_of_B6' depends on axioms: [propext, Classical.choice, Quot.sound]
Checks.lean:40:0: 'MdsQ9.isCode_rep5' depends on axioms: [propext, Classical.choice, Quot.sound]
Checks.lean:41:0: 'MdsQ9.equiv_t3_6_of_B5' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## 2. Beweis von K6.1 in Lean

`MdsQ9/Chain/T6.lean`, `equiv_t3_6_of_B5`. Sei `Y` ein `(8, 9³, 6)`-Code.

1. **Normieren.** Die Verkürzung von `Y` ist ein `(7, 81, 6)`-Code. Nach B5 ist sie zu einem `rep5 p` äquivalent. Mit `σ, π` aus dieser Äquivalenz gilt `shorten (Y.image (extMap σ π)) = rep5 p` (wie in K5).
2. **Je Spezies** (`Cert/K6/All.lean`, `species`, 56 Fälle per `interval_cases`):
   - **Kandidaten** (`Cert/K6/C<pp>`, Checker `CandS`): Die Präfixe der Wörter mit letztem Symbol `≠ 0` sind Kandidaten von `rep5 p`, also Wörter mit Übereinstimmung `≤ 2` mit jedem Wort von `rep5 p`. Es gibt 4 536 bis 10 584 Kandidaten je Spezies.
   - **Vereinigungs-Überdeckung** (`Cert/K6/U<pp>`, `union_sols`): Die 648 Präfixe treffen jedes Muster aus 3 Spalten, das der Vertreter verfehlt, genau einmal. Der Suchbaum listet alle solchen Teilmengen der Kandidaten.
     - 52 Spezies haben keine. Für sie gilt `equiv` leer: Der Code existiert nicht.
     - Die übrigen vier Spezies haben zusammen 23 Lösungen: `n07k2-01` 3, `n07k2-02` 9, `n07k2-05` 9, `n07k2-14` 2.
     - Bäume mit mehr als 1 500 Knoten liegen je Kind der Wurzel in eigenen Modulen (`U<pp>s<i>`), zusammengesetzt mit `ec_split`.
   - **Schichten und Iso** (`Cert/K6/S<pp>_<i>`, `Cert/K6/E<pp>`, `equiv_of_layersN`): Für jede Lösung liefert der Schicht-Suchbaum die 8 Schichten zu je 81 Wörtern. Der Iso-Checker zeigt `Y_g ≅ rep3_6 q`. `codeEquiv_of_iso` mit `|Y| = 729 = |rep3_6 q|` gibt `CodeEquiv Y (rep3_6 q)`.
3. Weil die Äquivalenz unter `extMap` erhalten bleibt, folgt die Aussage für das ursprüngliche `Y`.

## 3. Neue Bausteine

### 3.1 Kandidaten in Suchreihenfolge (`Chain/CandS.lean`)

In K5 lagen die Kandidaten in 81 Eimern. Jedes Blatt der Tiefensuche prüfte die Zugehörigkeit zu seinem Eimer. Das kostete im Kernel rund 12 ms je Kandidat (Mikromessung: `List.contains` je Blatt rund 7,7 ms).

`dfsS` geht deshalb anders vor:
- Die Tiefensuche (Ziffer 0 zuerst, gepackte Zähler wie `CandN`) läuft mit der Restliste `r` der Kandidaten.
- Jedes Blatt muss das erste Element von `r` sein (`Nat.beq`) und entfernt es.
- `branchS` prüft je Wert `v` der ersten Koordinate, dass der Ast mit genau seiner Teilliste `Ls[v]` endet.

Hauptsatz `candS`: Jedes Wort mit Übereinstimmung `≤ s` zu allen Wörtern von `R` liegt in `Ls.flatten`. Die Sortierung nach `skey` (Ziffernfolge, Koordinate 0 zuerst) prüft der Erzeuger, `ascB (skey 7)` der Kernel (für die Eindeutigkeit, `nodup`).

Gewinn gemessen an `C04` (10 584 Kandidaten): 154 s → 104 s. An `C02` (4 536 Kandidaten): 79 s → 86 s, also kein Gewinn. Ein Profil von `C02` zeigt: Die 9 Ast-Sätze kosten je rund 7 s. Die Zeit geht also in die 45 000 Knoten der Suche, nicht mehr in die Blätter.

### 3.2 Schichtschritt für allgemeine Länge (`Chain/LayersEquiv.lean`)

`equiv_of_layersN` ist `layers_iso` mit anschließendem `codeEquiv_of_iso`, für beliebige `n` und `t < n`. Aus dem Schichtbaum, der Zerlegung und dem Iso-Zertifikat folgt `CodeEquiv Y (ofList (n+1) D)`, sobald `|Y| ≤ |ofList (n+1) D|`. Dazu kommen `card_ofList_asc` (Mächtigkeit einer aufsteigenden Liste) und `all_lt`.

### 3.3 Pipeline

Die Pipeline ist dieselbe wie in K5:
1. `export.py k6a` (dieses Repo) schreibt `out/k6a.json`. SHA-256 `6111f012a1f6bfaba56f052e25f7f3c25f153aab82931fb9b5736d00aff492ef`, 4,6 MB, Laufzeit 4 min 36 s.
2. `tools/import_certs.py … k6a` übernimmt die Datei nach `certs/`.
3. `tools/gen_chain.py` schreibt `Chain/Reps5.lean`, `Chain/Reps5Ok.lean` und 170 Module in `Cert/K6/` (19 MB).

Der Exporter prüft jedes Zertifikat ein zweites Mal mit einer eigenen Simulation (`sim_ec_np`: Konflikte aus einer numpy-Übereinstimmungsmatrix statt aus Masken). Die Klasse `q` jeder Lösung bestimmt er über nauty-Zertifikate (`code_cert`). Der Erzeuger simuliert alle Checker vor dem Schreiben (`sim_dfsS` u. a.). Die CI prüft `import_certs.py --check` und `gen_chain.py --check` byte-genau.

## 4. Messungen mit dem Exporter (vor dem Bau)

### 4.1 K6.1 (gebaut)

| Spezies | Kandidaten | Knoten Vereinigung | Lösungen | Klassen `q` | Knoten je Schichtbaum |
|---|---|---|---|---|---|
| `n07k2-01` | 7 776 | 2 490 | 3 | 0, 0, 0 | 777–885 |
| `n07k2-02` | 5 832 | 5 924 | 9 | 1 (3×), 2 (6×) | 718–725 |
| `n07k2-05` | 10 584 | 6 181 | 9 | 3 (9×) | 721–727 |
| `n07k2-14` | 7 200 | 1 297 | 2 | 4, 4 | 717–723 |
| übrige 52 | 4 536–10 584 | 1–498 | 0 | – | – |

- Jede Schichtsuche liefert genau 8 Schichten.
- Bei `n07k2-54` hat schon das erste gewählte Muster keinen Treffer (Baum mit einem Knoten).
- Die Kandidatensuche hat je Spezies 41 347–49 555 Knoten.

### 4.2 K6.2–K6.4 (nicht gebaut)

Alle Zahlen dieses Abschnitts schreibt der Exporter-Schritt `k6m` nach `out/k6m.json` (§8). Kandidatenzahlen (Tiefensuche Ebene für Ebene, numpy):

| Code | `s` | Kandidaten | gebraucht | Knoten der Suche (Summe der Ebenen) |
|---|---|---|---|---|
| `n08k3-01`, `n08k3-05` | 3 | **0** | 5 832 | 82 467 / 81 171 |
| `n08k3-02`, `-03`, `-04` | 3 | 11 664 | 5 832 | 99 963 / 117 459 / 102 555 |
| `n09k4-01`, `-02`, `-03` | 4 | **52 488** | 52 488 | 584 748 / 427 284 / 485 604 |
| `n10k5-01`, `-02`, `-03` | 5 | **0** | 472 392 | 3 373 173 / 1 955 997 / 2 060 973 |

Suchbäume (exakte Überdeckung, gleiche Auswahlregel wie `ec_search`, numpy-Fassung):

| Schritt | Code | Knoten Vereinigung | Lösungen | Knoten je Schichtbaum | Klasse der Fortsetzung |
|---|---|---|---|---|---|
| K6.2 | `n08k3-02` | 11 665 | 2 | 5 849 | `n09k4-01` (beide) |
| K6.2 | `n08k3-03` | 11 665 | 2 | 5 849 | `n09k4-02` (beide) |
| K6.2 | `n08k3-04` | 11 665 | 2 | 5 849 | `n09k4-03` (beide) |
| K6.3 | `n09k4-01 … 03` | – (alle Kandidaten sind Präfixe) | 1 | 52 505 | – |

Die Bäume sind fast reine Ketten:
- Die Vereinigung verzweigt nur an der Wurzel (2 Kinder).
- Die Schichtbäume haben 16 tote Äste an der Wurzel, sonst genau ein Kind je Knoten.

**Kostenschätzung mit den heutigen Checkern** (Kernel, aus den Werten von K5 und K6.1):
- Ein Knoten von `ecRun` kostet rund 45–60 ms bei 5 832–7 200 Bit.
- K6.2:
  - Vereinigung 3 × 11 665 Knoten bei 11 664 Bit: grob 30–40 min CPU.
  - Schichten 6 × 5 849 Knoten: rund 30 min.
  - Isos 6 × rund 2 min.
  - Kandidaten der fünf Klassen 5 × rund 2 min.
- K6.3: 3 × 52 505 Knoten bei 52 488 Bit, also mindestens 2 h CPU je Klasse.
  - Speicher: In K5 brauchte ein Teilbaum mit 733 Knoten bei 5 832 Bit 5,3 GiB. Bei 52 488 Bit wären Module zu je rund 80 Knoten nötig, also rund 650 Module je Klasse.
  - Ketten lassen sich mit `ec_split` (Kinder der Wurzel) nicht teilen. Dazu bräuchte es einen Schnitt mitten in der Kette, mit dem Zustand `(S, A)` als Literal.
- K6.4 über `n10k5-03`: rund 2,1 Mio. Knoten mit Zählern für 59 049 Wörter. Nicht in CI-Reichweite.

### 4.3 Zählschritt: K6.3 und K6.4 entfallen

**Behauptung.** Sei `Y` ein `(n + 1, 9^(t+1), n − t + 1)`-Code. Für ein Symbol `a` sei `Y_a = {w : (w, a) ∈ Y}`, ein `(n, 9^t, n − t + 1)`-Code. Für jedes `a` habe `K(Y_a)` höchstens `8 · 9^t` Wörter. Dabei ist `K(Z)` die Menge der Wörter mit Übereinstimmung `≤ t` zu allen Wörtern von `Z`. Dann hat jedes Wort `x` der Länge `n + 1` ein Codewort im Abstand `≤ n − t − 1`.

**Beweis.** Schreibe `x = (u, a)`.
- Liegt `u` nicht in `K(Y_a)`, so gibt es ein `v ∈ Y_a` mit Übereinstimmung `≥ t + 1`. Dann stimmt `x` mit `(v, a)` in `≥ t + 2` Stellen überein.
- Sonst liegt `u` in `K(Y_a)`. Für `c ≠ a` haben `(w, c)` und `(v, a)` in `Y` Abstand `≥ n − t + 1`, also haben `w` und `v` Abstand `≥ n − t`. Damit ist `⋃_{c≠a} Y_c ⊆ K(Y_a)`.
  - Diese Vereinigung hat `8 · 9^t` Wörter: Die Präfixe sind verschieden, weil der Mindestabstand `≥ 2` ist.
  - Wegen `|K(Y_a)| ≤ 8 · 9^t` gilt Gleichheit, also `u ∈ Y_c` für ein `c`. Dann stimmt `x` mit `(u, c)` in `n` Stellen überein.

Mit `n + 1 = 10`, `t + 1 = 5` heißt das: Jeder `(10, 9⁵, 6)`-Code hat Radius `≤ 4`, also gibt es keinen `(11, 9⁶, 6)`-Code (`no_code_of_radius`). Voraussetzung ist nur, dass jeder `(9, 9⁴, 6)`-Code höchstens 52 488 Kandidaten hat. Das folgt aus K6.2 und der Kandidatensuche über `n09k4-01 … 03` (je 427 000–585 000 Knoten, je genau 52 488 Kandidaten). Die Kandidatenzahl ist unter Äquivalenz invariant.

**Belegart:** Argument, in Lean noch nicht formalisiert. Die Rechnung passt dazu: Alle drei Klassen `n10k5-*` haben 0 Kandidaten (Tabelle §4.2). Dasselbe Argument hätte in K5 die Schichten von K5.2 und den Iso nach `linCode` ersetzt (5 832 Kandidaten von `n09k3-01`, genau `9⁴ − 9³`).

### 4.4 Färbung: Propagation gegen Schicht-Überdeckung

Gemessen wurde die Propagation aus K4: Eine Ecke bekommt eine Farbe, sobald 7 Farben durch Konflikte ausgeschlossen sind (Konflikt: Übereinstimmung `≥ t`). Als Regenbogen dient eine gesuchte Gruppe von 8 Wörtern mit einem gemeinsamen `t`-Muster.

| Schritt | geprüft | Ergebnis |
|---|---|---|
| K6.1 | alle 23 Lösungen × alle 1 701 Gruppen (21 Spaltenpaare × 81) | stehen geblieben, immer ohne einen einzigen Schritt |
| K6.2 | 6 Lösungen × 81 Gruppen (Spalten 0, 1, 2) | stehen geblieben, 0 Schritte |
| K6.3 | 3 Klassen × 3 Gruppen (Messskript vor `k6m`, nicht im Exporter) | stehen geblieben, 0 Schritte |

Anders als in K5 (dort trugen andere Regenbogengruppen) gibt es hier kein Propagationszertifikat. Die Schicht-Überdeckung ist hier also nötig, nicht nur gewählt.

## 5. Kernelzeiten und Speicher

Gemessen lokal mit Lean 4.35.0 (4 Kerne, 15 GB), je Modul mit `lake build`, höchstens 2 parallel. Angegeben sind Wandzeit und maximaler RSS (`os.wait4`). Allein der Import kostet rund 3 GiB RSS.

| Modul | Anzahl | Zeit je Modul | Summe | RSS | Inhalt |
|---|---|---|---|---|---|
| `Cert/K6/C00` … `C55` | 56 | 74–107 s | 82 min | 3,1–4,2 GiB | Kandidaten (41 000–50 000 Knoten, 9 Ast-Sätze) |
| `Cert/K6/U00` … `U55` | 56 | 19–66 s | 33 min | 3,7–**4,96** GiB | Masken, Wurzel bzw. ganzer Vereinigungsbaum; `equiv` für 52 Spezies ohne Lösung |
| `Cert/K6/U00s*`, `U01s*`, `U04s*` | 30 | 11–40 s | 13 min | 2,9–4,9 GiB | Teilbäume unter der Wurzel (12 + 9 + 9) |
| `Cert/K6/S<pp>_<i>` | 23 | 25–31 s | 11 min | 3,1 GiB | Schichtbaum (717–885 Knoten), Zerlegung, Iso |
| `Cert/K6/E00`, `E01`, `E04`, `E13`, `All` | 5 | 11–13 s | 1 min | 2,8 GiB | `equiv` je Spezies mit Lösungen; alle 56 Spezies |
| `Chain/Reps5` | 1 | 22 s | | 3,1 GiB | 56 Vertreter, 5 Codes `n08k3` |
| `Chain/Reps5Ok` | 1 | 152 s | | 3,2 GiB | 56 × Paarprüfung, `card36_q` |
| `Chain/CandS`, `LayersEquiv`, `T6` | 3 | 11–12 s | | 2,9 GiB | Beweise ohne Rechnung |

Summe der Modulzeiten von K6.1: rund 2,4 h, gemessen mit 2 parallelen Builds. Darin stecken rund 8 s Lake-Start je Modul.

- Das größte Modul ist `U04` (Basis des Baums von `n07k2-05`, 6 172 Knoten, 10 584-Bit-Masken) mit 4,96 GiB.
- Teilbäume unter der Wurzel erzeugt der Erzeuger ab 1 500 Knoten (`SPLIT6`); damit blieb jedes Modul unter 5 GiB.
- Der volle Build (`lake build`, Lake mit 4 parallelen Modulen) lief lokal auf 15 GB ohne Speicherabbruch durch, einschließlich K5 (`L3s0 … L3s3` gleichzeitig).

**CI** (GitHub-Läufer, 4 Kerne, 16 GB, Lake mit 4 parallelen Modulen): Lauf `51000094072`. Der Build-Schritt von mds-q9 brauchte 39 min 38 s, gegenüber 16 min 28 s nach K5. K6.1 kostet in der CI also rund 23 min Wandzeit. Bis zur Grenze von 90 min bleiben rund 47 min.

## 6. Abweichungen vom Auftrag

1. **Nur K6.1 gebaut** (vom Auftrag erlaubter Schnitt). K6.2–K6.4 und `no_code_eleven_t6_of_B5` fehlen. Gründe: CI-Budget (§4.2, §5) und der Zählschritt (§4.3), der den Bauplan für K6.3/K6.4 ändert. Er sollte vor dem Bau entschieden werden.
2. **Neuer Kandidatenchecker `CandS`** statt `candN` mit Eimern (§3.1). Ein 4-Bit-Zähler (für `s = 4`) ist noch nicht gebaut. `CandS` verlangt bisher `s ≤ 3`, wie `CandN`.
3. **Teilung der Suchbäume:** Wie in K5 trenne ich an den Kindern der Wurzel (`U<pp>s<i>`, ab 1 500 Knoten), nicht an den Enkeln. Das größte Modul blieb damit unter 6 GiB (§5).
4. **Messungen K6.2–K6.4** liegen als Schritt `k6m` im Exporter (keine Zertifikate, nur Zahlen). Die Propagation in K6.3 (52 488 Ecken) ist dort nicht enthalten: Die Konfliktmatrix wäre zu groß. Gemessen habe ich sie vorher mit einem Skript, das Konflikte einzeln berechnet (3 Gruppen je Klasse).

## 7. KI-Transparenz (RULES §8)

`formalization.yaml` (Abschnitt `tool_setup`) nennt für Stufe 4 Teil 1:
- den Kandidatenchecker in Suchreihenfolge,
- den Schichtschritt für allgemeine Länge,
- den Export `certs/k6a.json` mit Klassenbestimmung über nauty,
- den Erzeuger.

Alle stammen von Claude (Opus-Sitzung). Der Zählschritt in §4.3 ist ebenfalls eine Idee dieser Sitzung (Claude, Opus); er ist noch nicht formalisiert. Die Lean-Dateien schrieb Claude Code; gebaut wurde mit Lean 4.35.0 und Mathlib v4.35.0.

## 8. Offene Punkte und Reproduktion

- Messungen §4.2 neu rechnen: `python3 scripts/fernziel/lean_export/export.py k6m` (numpy, pynauty; rund 22 min) schreibt `out/k6m.json` (SHA-256 `9202cdcee22c66d1e07a6220effc2fea446fd55bf8fe87b156f7065bb92eba99`).
  - Die Kandidaten zählt `cand_levels_np` Ebene für Ebene: Für jede neue Spalte `j` und jede `t`-Menge `T ⊆ {0..j−1}` wird geprüft, ob das durch `T` bestimmte Codewort in Spalte `j` übereinstimmt.
  - Die Überdeckungen rechnet `ec_np`, eine numpy-Fassung von `ec_search` mit Rückgängig-Liste.
  - Die Klasse jeder Fortsetzung bestimmt `code_cert` (nauty).
- Lokal bauen: Lake baut bis zu 4 Module parallel. Die `U`-Basen und Teilbäume brauchen bis 4,96 GiB. Auf 15 GB habe ich höchstens 2 parallel gebaut.

## Folgeauftrag (Stufe 4 Teil 2: K6.2 und Zählschritt unter B5)

> **Claude Code (Opus, high) – Lean MDS q = 9, Stufe 4 Teil 2 (K6 unter B5, Voraussetzung HP)**
>
> **Grundlage:**
> - `docs/fernziel/LEAN_MDS_Q9_STUFE4A_OPUS.md` (§§4.2–4.3, HANDOVER)
> - die Kette `MDS_Q9_REST_OPUS.md` §3
> - der Datensatz `data/mds_q9`
>
> In `mds-q9/` fertig: K6.1 (`equiv_t3_6_of_B5`), die Checker `CandS`, `Cover`, `LayersEquiv`.
>
> **Ziel:** `no_code_eleven_t6_of_B5 : B5 → ∀ C : Finset (Fin 11 → Fin 9), ¬ IsCode C (9 ^ 6) 6`.
>
> **Schritte:**
> 1. **Zählschritt in Lean (allgemein, ohne Rechnung):** Hat jede Verkürzung `Y_a` eines `(n+1, 9^(t+1), n−t+1)`-Codes höchstens `8·9^t` Wörter mit Übereinstimmung `≤ t` zu allen Wörtern von `Y_a`, dann hat `Y` Radius `≤ n − t − 1`. Dazu die Invarianz der Kandidatenzahl unter `CodeEquiv`.
> 2. **K6.2** `(8, 9³, 6) → (9, 9⁴, 6)`, `s = 3`:
>    - `n08k3-01` und `-05` haben 0 Kandidaten.
>    - `n08k3-02 … 04` haben je 11 664 Kandidaten, eine Vereinigung mit 11 665 Knoten und 2 Lösungen, und Schichtbäume mit 5 849 Knoten.
>    - Iso nach `n09k4-01 … 03`.
>    - Die Bäume sind Ketten: Entweder einen Kettenschnitt bauen (`ecRun` ab einem Zustand `(S, A)` als Literal), oder einen Einheitspropagations-Checker (je Knoten nur „genau ein verfügbarer Treffer“, ohne Verzweigungsliste).
> 3. **Kandidatenzahl der drei `(9, 9⁴, 6)`-Klassen:** `CandS` mit 4-Bit-Zählern (Startwert `7 − s`, Überlauf bei 8), je 427 000–585 000 Knoten, je 52 488 Kandidaten. Nach den ersten zwei Ziffern in Module teilen.
> 4. Zusammensetzen: K6.1 → K6.2 → Zählschritt → `no_code_of_radius`.
> 5. Exporter-Schritt `k6b`, Import, Erzeuger, CI.
>
> **CI-Budget:** Der Build-Schritt liegt mit K6.1 bei 39 min 38 s (Job 42 min 26 s). K6.2 mit Zählschritt ist auf 1,5–2 h Kernel-CPU geschätzt, also rund 25–30 min Wandzeit; das passt voraussichtlich noch. Vor dem Bau nachmessen, ob der Job in 90 min bleibt. Sonst muss Justus entscheiden: den Workflow in mehrere Jobs teilen (mit Cache für `.lake/build`) oder die Zeitgrenze anheben.
>
> **Regeln:** wie Stufe 4 Teil 1 (kein `sorry` außer pending, kein `native_decide`, nur `propext`/`Classical.choice`/`Quot.sound`, ≤ 6 GiB RSS je Modul, KI-Transparenz in `formalization.yaml`, nichts einreichen). Jedes Paket endet mit grüner CI.
>
> **Lieferung:** PR in combinatorics-lean; Bericht `docs/fernziel/LEAN_MDS_Q9_STUFE4B_OPUS.md`.

## HANDOVER

```text
branch: claude/quirky-clarke-82qd6c (combinatorics-lean und covering-arrays-theory)
commit: combinatorics-lean c26f9a4 (PR #12); covering-arrays-theory 10fe9a4, 8105699 (Exporter) + Bericht-Commit (PR @CATPR@)
target: mds-q9 Stufe 4 Teil 1: equiv_t3_6_of_B5 (K6.1 unter B5), isCode_rep5
live_record: kein Palomar-Eintrag (nichts eingereicht)
run_log_last3: (unverändert, Auftrag) 2026-12-22 P11-TRIPELZWANG | 2026-12-22 T4-SAT-BUDGET | 2026-12-22 LITWACHE-P11-ELATION
gate_status: CI 51000094072 grün (bush-excess, mds-q9, Axiom-Gate, Sorry-Gate, Chain-Zertifikate); verifiers/ unverändert (sha256sum -c OK)
files: neu combinatorics-lean mds-q9/MdsQ9/Chain/{CandS,LayersEquiv,Reps5,Reps5Ok,T6}.lean, mds-q9/MdsQ9/Cert/K6/ (170), mds-q9/certs/k6a.json; covering-arrays-theory docs/fernziel/LEAN_MDS_Q9_STUFE4A_OPUS.md
files: geändert Additional.lean, Checks.lean, README.md, formalization.yaml, certs/MANIFEST.json, tools/{gen_chain,compare_statements}.py; scripts/fernziel/lean_export/export.py (+out/k6a.json, out/k6m.json, out/MANIFEST.json); geschützte Pfade: leer (verifiers/ unverändert, Workflow unverändert)
deviations: nur K6.1 (erlaubter Schnitt); K6.2-K6.4, no_code_eleven_t6_of_B5 fehlen; CandS statt candN-Eimer; Teilung an Wurzelkindern statt Enkeln; Messskripte §4.2 nicht im Exporter; K6.1 lokal rund 2,4 h Modulzeit
unverified: Zählschritt §4.3 (Argument, nicht formalisiert; passt zu 0 Kandidaten von n10k5-01..03, Rechnung numpy); Kostenschätzung K6.2/K6.3 (Hochrechnung aus K5/K6.1)
repro: covering-arrays-theory: python3 scripts/fernziel/lean_export/export.py k6a -> out/k6a.json sha256 6111f012a1f6bfaba56f052e25f7f3c25f153aab82931fb9b5736d00aff492ef
repro: combinatorics-lean/mds-q9: python3 tools/import_certs.py --check && python3 tools/gen_chain.py --check && lake exe cache get && lake build (build.txt sha256 92ec3932f2664309153ece63e08a29a072d1a12b42bc14545bc6fa7e7373b7c9)
decision_question: K6.3/K6.4 per Zählschritt (Vorhersage: 3 Kandidatensuchen je 0,43-0,58 Mio Knoten, 52 488 Kandidaten je Klasse) oder wie geplant per Schichten + Iso + Radius/Kandidatensuche (3 x 52 505 Knoten bei 52 488 Bit + 2,1 Mio Knoten für n10k5-03)?
decision_question: CI-Budget nach K6.2 (Build jetzt 39:38 min; Hochrechnung K6.2 + Zählschritt +25-30 min, Job rund 70 min): reicht das, oder vorsorglich Workflow in Jobs teilen mit Cache / Zeitgrenze über 90 min?
```
