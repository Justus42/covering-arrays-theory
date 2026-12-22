# Lean MDS `q = 9`, Stufe 3 Teil 2: K5 (Voraussetzung HP)

**Stand:** 21.12.2026, Claude (Opus). Auftrag „Claude Code (Opus, high) – Lean MDS q = 9, Stufe 3 Teil 2 (K5, Voraussetzung HP)“. Grundlage: [`LEAN_MDS_Q9_STUFE3_OPUS.md`](LEAN_MDS_Q9_STUFE3_OPUS.md) (Folgeauftrag), [`LEAN_MDS_Q9_BAUPLAN_OPUS.md`](LEAN_MDS_Q9_BAUPLAN_OPUS.md) (§§2.2, 4.4, 6.2), die Kette [`MDS_Q9_REST_OPUS.md`](MDS_Q9_REST_OPUS.md) (K5) und der Datensatz `data/mds_q9`.

Lean-Teil: `Justus42/combinatorics-lean`, Ordner `mds-q9/`, Branch `claude/dazzling-ptolemy-sst2is`, Commit `52b63fd` ([PR #11](https://github.com/Justus42/combinatorics-lean/pull/11)). Exporter: dieses Repo, `scripts/fernziel/lean_export/` (Commit `2a8591d`, auf demselben Branch wie dieser Bericht).

## Ergebnis in Kürze

- **K5 ist unter B6 bewiesen.** `MdsQ9.no_code_eleven_t5_of_B6`: Wenn jeder `(8, 9², 7)`-Code (also jedes System von 6 MOLS der Ordnung 9) zu einem der 15 Vertreter `n08k2-01 … n08k2-15` äquivalent ist (B6), gibt es keinen `(11, 9⁵, 7)`-Code.
- **Die Zwischenstufen sind eigene Sätze:**
  - `MdsQ9.equiv_t3_of_B6` (K5.1): Unter B6 ist jeder `(9, 9³, 7)`-Code äquivalent zu `n09k3-01` (`Chain.rep3`).
  - `MdsQ9.radius_t4_of_B6` (K5.2 + K5.3): Unter B6 hat jeder `(10, 9⁴, 7)`-Code Überdeckungsradius ≤ 5. Der Beweis zeigt unterwegs, dass jeder solche Code das Bild von `linCode K53.H 6` (`n10k4-01`) ist, und benutzt `radius_n10k4` aus Stufe 2.
  - `MdsQ9.isCode_rep6` (unbedingt): Die 15 Wortlisten sind `(8, 81, 7)`-Codes.
- **Neue Checker, jeweils mit Korrektheitsbeweis:**
  - Kandidaten für Länge `n` und Übereinstimmung `s ≤ 3`, Blätter in 81 Eimern (`Chain/CandN.lean`)
  - Suchbaum für exakte Überdeckungen über Bitmengen (`Chain/Cover.lean`, Bauplan §4.4)
  - Präfixe, OA-Eigenschaft, Zerlegung in gelistete Schichten (`Chain/Step.lean`)
  - Iso für Länge `n + 1`, `linCode` von `[A | I_m]`, Code-Äquivalenz aus einer Einbettung (`Chain/IsoN.lean`)
  - die beiden Schrittsätze `union_sols` und `layers_iso` (`Chain/Layers.lean`)
- **Abweichung:** Statt der Propagationsfärbung aus K4 nutze ich je Schicht eine zweite exakte Überdeckung (§5, Abweichung 1). Mit der Regenbogenwahl aus K4 blieb die Propagation in K5.1 stehen. Nachträglich gemessen: Andere Regenbogengruppen hätten genügt. Die Schicht-Überdeckung ist also eine Wahl, keine Notwendigkeit.
- **Regeln eingehalten:**
  - Kein neues `sorry`, nur der pending-Satz `mds_q9` aus Stufe 1+2. Kein `native_decide`.
  - Alle 17 `#print axioms` in `Checks.lean` zeigen nur `[propext, Classical.choice, Quot.sound]` (§1).
  - Jedes Modul bleibt unter 6 GiB RSS; das größte braucht 5,26 GiB (§4).
  - THEOREMS, RUN_LOG, STATUS und FERNZIEL sind unverändert. Bei Palomar ist nichts eingereicht.
- **CI:** Das Paket endet mit grüner CI: Lauf `50907614271` auf `52b63fd`. bush-excess und mds-q9 sind grün, ebenso Axiom- und Sorry-Gate und der Schritt „Chain certificates …“. Der Lauf `50906956688` auf `0ba1f34` (vor einer Textkorrektur in `formalization.yaml`) war ebenfalls grün.

## 1. Stand je Satz

Neue Sätze in `Additional.lean`. Ihre Aussagetexte sind in `tools/compare_statements.py` festgeschrieben (Prüfung 8, mit 10 neuen Selbsttest-Änderungen).

| Satz | Aussage | Stand |
|---|---|---|
| `MdsQ9.isCode_rep6` | `∀ p < 15, IsCode (Chain.rep6 p) 81 7` | **bewiesen**, unbedingt |
| `MdsQ9.equiv_t3_of_B6` | `B6 → ∀ Y : Finset (Fin 9 → Fin 9), IsCode Y (9 ^ 3) 7 → CodeEquiv Y Chain.rep3` | **bewiesen** (K5.1) |
| `MdsQ9.radius_t4_of_B6` | `B6 → ∀ Y : Finset (Fin 10 → Fin 9), IsCode Y (9 ^ 4) 7 → ∀ u, ∃ y ∈ Y, hammingDist u y ≤ 5` | **bewiesen** (K5.2 + K5.3) |
| `MdsQ9.no_code_eleven_t5_of_B6` | `B6 → ∀ C : Finset (Fin 11 → Fin 9), ¬ IsCode C (9 ^ 5) 7` | **bewiesen** (K5) |

Die Hypothese B6 steht im Aussagetext ausgeschrieben:

```lean
(∀ X : Finset (Fin 8 → Fin 9), IsCode X 81 7 → ∃ p < 15, CodeEquiv X (Chain.rep6 p))
```

Dabei gilt `Chain.rep6 p = ofList 8 (rep6L.getD p [])` und `Chain.rep3 = ofList 9 rep3W`. Beide stehen in `MdsQ9/Chain/Reps6.lean` (erzeugt). `compare_statements` prüft:

- die Definitionen von `rep6` und `rep3`,
- die Liste `rep6L = [rep6W00, …, rep6W14]`,
- dass jede Liste genau die Wörter von `n08k2-01 … 15` bzw. `n09k3-01` in `certs/k5.json` enthält.

Die SHA-256 von `k5.json` prüft die CI gegen `certs/MANIFEST.json`. Den Abgleich mit `sha256_words` des Datensatzes hat der Exporter gemacht; die Werte stehen auch in den Docstrings.

`#print axioms` (lokaler Build, `Checks.lean`, Zeilen 36–39):

```
'MdsQ9.isCode_rep6' depends on axioms: [propext, Classical.choice, Quot.sound]
'MdsQ9.equiv_t3_of_B6' depends on axioms: [propext, Classical.choice, Quot.sound]
'MdsQ9.radius_t4_of_B6' depends on axioms: [propext, Classical.choice, Quot.sound]
'MdsQ9.no_code_eleven_t5_of_B6' depends on axioms: [propext, Classical.choice, Quot.sound]
```

Die 13 Zeilen aus Stufe 1 + 2 und K4 sind unverändert und zeigen dieselbe Liste.

Hilfssätze im Projekt (nicht in `Additional.lean`), Auswahl:

| Satz | Datei | Inhalt |
|---|---|---|
| `candN` | `Chain/CandN.lean` | Jedes Wort der Länge `n`, das mit jedem Wort von `R` in höchstens `s` Koordinaten übereinstimmt, besteht den Blatttest. Zähler starten bei `3 − s`. |
| `ecRun_spec` | `Chain/Cover.lean` | Suchbaum: Jede konfliktfreie Menge `U`, die alle zulässigen Muster trifft, ist eine der gelisteten Lösungen. |
| `confMask_false`, `patMask_mkMasks_testBit` | `Chain/Cover.lean` | Konflikt- und Mustermasken aus den Spaltenmasken `mkMasks n L`. |
| `card_prefN`, `prefN_far` | `Chain/Step.lean` | Die Präfixe der Wörter mit letztem Symbol ≠ 0: `9^(t+1) − 9^t` Stück, alle Kandidaten. |
| `exists_of_OA`, `exists_hit` | `Chain/Step.lean` | OA-Eigenschaft: Ein MDS-Code mit `9^k` Wörtern trifft jedes Muster auf `k` Spalten. |
| `exists_rho`, `exists_tau` | `Chain/Step.lean` | Liegt jede Farbklasse unter den 8 gelisteten Schichten, dann ist die Färbung bis auf eine Permutation `τ` mit `τ 0 = 0` die Zertifikatsfärbung. |
| `dec_psiRN`, `linCode_subM`, `codeEquiv_of_iso` | `Chain/IsoN.lean` | Iso für Länge `n + 1`; `linCode H m ⊆` gelisteter Code für `[A | I_m]`; aus einer Einbettung gleicher Größe folgt `CodeEquiv`. |
| `union_sols` | `Chain/Layers.lean` | Die Präfixe eines Codes bilden eine der gelisteten Lösungen der Vereinigungs-Überdeckung. |
| `layers_iso` | `Chain/Layers.lean` | Kennt man die Präfixe, so liefern Schicht-Überdeckung, Zerlegung und Iso-Zertifikat die Einbettung `Dl → Y`. |
| `maskChk_spec`, `partCol_of_T` | `Chain/Layers.lean` | Speicher- bzw. rekursionsarme Prüfer für die Spaltenmasken und die Klassenzuordnung (§4). |

## 2. Beweis von K5 in Lean

Die Datei ist `MdsQ9/Chain/T5.lean`. Sie folgt der Kette `MDS_Q9_REST_OPUS.md`, Schritt K5: `(8, 9², 7) → (9, 9³, 7) → (10, 9⁴, 7) → (11, 9⁵, 7)`.

1. **Reduktion.** Nach `no_code_of_radius` mit `n = 10`, `t = 4` genügt: Jeder `(10, 9⁴, 7)`-Code hat Radius ≤ 5.
2. **K5.1** (`equiv_t3_of_B6`). Sei `Y` ein `(9, 9³, 7)`-Code.
   - **Normierung.** `shorten Y` ist ein `(8, 81, 7)`-Code. B6 liefert `p`, `σ`, `π`; `Y' := Y.image (extMap σ π)` hat `shorten Y' = rep6 p`.
   - **Zählung.** Die 648 Präfixe `prefN Y'` sind Kandidaten von `rep6 p` (`prefN_sub`). Für 13 Spezies gibt es weniger als 648 Kandidaten: 0, 0, 432, 192, 324, 0, 408, 0, 270, 384, 384, 84, 192. Das ist ein Widerspruch (`no_speciesN`).
   - **`n08k2-04`** (1080 Kandidaten, `p = 3`). Das Muster `[(0,0), (1,0), (2,1)]` auf drei Spalten wird von keinem Wort von `rep6 3` und von keinem Kandidaten getroffen. `Y'` muss es aber treffen (OA der Stärke 3, `exists_hit`). In `union_sols` erscheint das als Wurzel ohne Kinder und als leere Lösungsliste (`Cert/K5/U03`).
   - **`n08k2-02`** (1296 Kandidaten, `p = 1`). `union_sols`: Die Präfixe sind konfliktfrei (je zwei stimmen in höchstens 2 Koordinaten überein) und treffen jedes Muster auf 3 Spalten, das `rep6 1` verfehlt. Der Suchbaum (`Cert/K5/U01`, 1295 Knoten) zeigt: Das sind genau 2 Mengen zu je 648.
   - **Je Lösung** (`Cert/K5/S0`, `S1`). `layers_iso`: Jede Schicht `{w ∈ Y' | w_8 = c}`, `c ≠ 0`, ist ein `(8, 81, 7)`-Code, also eine konfliktfreie Menge, die jedes Muster auf 2 Spalten trifft. Ein zweiter Suchbaum (683 bzw. 682 Knoten) zeigt: Davon gibt es genau 8, und sie zerlegen die 648 Präfixe. Also ist das letzte Symbol bis auf eine Permutation `τ` (mit `τ 0 = 0`) die Zertifikatsfärbung. Das Iso-Zertifikat bildet `n09k3-01` in `Y'` ab.
   - **Abschluss.** Gleich viele Wörter (729) ergeben `CodeEquiv Y rep3` (`codeEquiv_of_iso`).
3. **K5.2 + K5.3** (`radius_t4_of_B6`). Sei `Y` ein `(10, 9⁴, 7)`-Code.
   - `shorten Y` ist ein `(9, 9³, 7)`-Code, nach K5.1 äquivalent zu `rep3`. Nach Normierung gilt `shorten Y' = rep3`.
   - `n09k3-01` hat genau 5832 = 9⁴ − 9³ Kandidaten (`Cert/K5/C3`). Also ist `prefN Y' = C3.L`.
   - `layers_iso` mit dem Suchbaum `Cert/K5/L3` + `L3s0 … L3s7` (5866 Knoten) liefert die 8 Schichten zu je 729 Wörtern und das Iso von `n10k4-01` in `Y'` (`Cert/K5/I3`).
   - `linCode_subM`: `linCode K53.H 6` liegt in der Liste `Dl` von `n10k4-01`. Dafür hat jedes Wort `i` der Liste die ersten 4 Koordinaten `i`, und seine Syndrome sind 0 (`hsyn`, in 7 Blöcken zu höchstens 1024). `radius_image` überträgt `radius_n10k4` (≤ 5) auf `Y'`.

## 3. Die Checker

### 3.1 Kandidaten (`Chain/CandN.lean`)

Das ist `Cand.lean` aus K4, verallgemeinert auf Länge `n` und Schwelle `s ≤ 3`. Die Felder starten bei `3 − s`, sodass ein Feld genau bei Übereinstimmung `s + 1` den Wert 4 erreicht. Für K5.1 heißt das `n = 8`, `s = 2`, 81 Wörter; für K5.2 `n = 9`, `s = 3`, 729 Wörter (2187 Bit je Zustand).

Blatttest `bucketLeaf`: Die Kandidaten stehen in 81 Eimern nach `e % 81`. Ein Blatt sucht nur in seinem Eimer, also in etwa 72 statt 5832 Einträgen. Die Liste selbst ist `L := Lb.flatten`. Die Reihenfolge (`bkey e = (e % 81) · 9¹⁰ + e`, streng steigend) prüft `ascB`; daraus folgt `L.Nodup`.

### 3.2 Suchbaum für exakte Überdeckungen (`Chain/Cover.lean`)

Bauplan §4.4. Ecken sind die Kandidaten `0 … N − 1`. Eine Menge ist eine Bitmenge in `Nat`.

- **Zustand** `(S, A)`: gewählte Ecken `S`, noch verfügbare Ecken `A`.
- **Datensatz je Knoten** `(P, us)`: ein Muster `P` (Liste von `(Spalte, Wert)`) und die Liste `us` seiner verfügbaren Treffer. `ecNode` prüft: `P` ist zulässig (`okP`), `S` trifft `P` nicht, und `A ∩ H(P)` ist genau `us`.
- **Kinder:** je `u ∈ us` der Zustand `(S ∪ {u}, A \ conf u)`. `conf u` sind die Ecken im Konflikt mit `u`, `u` selbst eingeschlossen.
- **Blatt:** `A = 0` und `S` ist eine gelistete Lösung. Ein Zustand mit `A = 0`, der keine Lösung ist, braucht einen Datensatz ohne Kinder. Das kommt in K5.1 einmal vor.
- `ecRun` arbeitet die Knoten als Stapelmaschine ab (endrekursiv).
- **Korrektheit** (`ecRun_spec`) über die Invariante `S ⊆ U ⊆ S ∪ A`: Ist `U` konfliktfrei und trifft jedes zulässige Muster, so ist `U` eine der gelisteten Lösungen.

Masken: Die Spaltenmasken `M[j][v]` (Ecken mit Ziffer `v` in Spalte `j`) stehen als Literale im Zertifikat. `patMask` ist das UND über die Spalten des Musters. `confMask` ist das ODER der Mustermasken des Worts `u` auf allen `k`-Spaltenmengen `Ts`. Die Konfliktmenge folgt also aus den Masken, nicht aus einer Liste.

Die Teilbäume unter der Wurzel sind getrennte Deklarationen. In K5.2 liegen sie in 8 Modulen (`L3s0 … L3s7`). `ec_split` setzt sie zusammen.

### 3.3 Zerlegung in Schichten (`Chain/Step.lean`)

`partBase` prüft: 8 nichtleere, paarweise disjunkte Bitmengen unter `2^N`. `partCol` prüft: Ecke `v` hat die Farbe `g v ∈ 1..8` und liegt in Menge `g v`. `exists_rho` zeigt: Gehört jede Farbklasse von `f` (letztes Symbol) zu den gelisteten Mengen, so ist `f = ρ ∘ g` mit injektivem `ρ : 1..8 → Fin 9 \ {0}`. `exists_tau` setzt `ρ` mit `0 ↦ 0` zu einer Permutation fort.

### 3.4 Iso und lineare Codes (`Chain/IsoN.lean`)

- `isoL`, `psiRN`, `dec_psiRN`: wie `Iso.lean`, aber für Länge `n + 1` und ohne festen Index. Den Index der ersten `10 − m` Koordinaten prüft getrennt `idxChk`.
- `ywN n NR PR PW PG x` ist das Wort `x` von `Y_g`: für `x < NR` ein Wort der Verkürzung mit Symbol 0, sonst Kandidat `x − NR` mit seiner Farbe.
- `sysShapeM`, `eq_of_linCodeM`, `linCode_subM`: `[A | I_m]` für beliebiges `m ≤ 10`.
- `codeEquiv_of_iso`: Bildet `equivMap σI πI` die Liste `R` in `W.image (extMap σ π)` ab und gilt `|W| ≤ |R|`, so folgt `CodeEquiv W R`. Die Verkettung der Permutationen rechnet `extPerm` (über `finSuccEquivLast`).

### 3.5 Export-Pipeline (Bauplan §6.2)

1. **Exporter.** `scripts/fernziel/lean_export/export.py k5` (65 s). Er liest `data/mds_q9` und prüft `sha256_words`. Er rechnet:
   - die Kandidaten (Tiefensuche, in Eimerreihenfolge),
   - die Suchbäume (Präordnung; Musterwahl: wenigste verfügbare Treffer),
   - die Schichten und Farben,
   - die Isos mit nauty (`pynauty` 2.8.8.1).

   Jede Zahl prüft er unabhängig nach (Simulation der Suchbäume, Iso-Bilder). Er schreibt `out/k5.json` (508 592 Byte, SHA-256 `3d18cb20…5c6b`). `k4.json` ist mit dem erweiterten Exporter neu erzeugt und bytegleich (`b7c40e3f…f749`).
2. **Import.** `tools/import_certs.py --repo … --commit 2a8591d k5` schreibt `certs/k5.json` und ergänzt `certs/MANIFEST.json`.
3. **Erzeuger.** `tools/gen_chain.py` erzeugt zusätzlich `MdsQ9/Chain/Reps6.lean` und 31 Module unter `MdsQ9/Cert/K5/`. Vorher simuliert er jeden Checker mit der Lean-Arithmetik: Tiefensuche, `ecRun` mit allen Masken, Zerlegung, Iso. Die K4-Dateien bleiben bytegleich.
4. **CI.** Der Schritt „Chain certificates match MANIFEST and regenerate byte for byte“ deckt K5 ohne Änderung mit ab.

## 4. Kernelzeiten und Speicher

Gemessen lokal mit Lean 4.35.0 (4 Kerne, 15 GB), je Modul einzeln mit `lake build`. Angegeben sind Wandzeit und maximaler RSS. Allein der Import kostet rund 3 GiB RSS.

| Modul | Zeit | RSS | Inhalt |
|---|---|---|---|
| `Cert/K5/C00` … `C14` | 39–53 s je | 3,3 GiB | Kandidaten der 15 Spezies (je 41 000–44 000 Knoten, 9 Äste) |
| `Cert/K5/U03` | 13 s | 3,0 GiB | `n08k2-04`: Muster ohne Treffer |
| `Cert/K5/U01` | 57 s | 5,15 GiB | `n08k2-02`: Vereinigungs-Suchbaum, 1295 Knoten, 2 Teilbäume |
| `Cert/K5/S0`, `S1` | 21 s je | 3,0 GiB | Schicht-Suchbaum (683/682 Knoten), Zerlegung, Iso zu `n09k3-01` |
| `Cert/K5/C3` | 135 s | 4,7 GiB | 5832 Kandidaten von `n09k3-01` (105 796 Knoten) |
| `Cert/K5/L3` | 23 s | 4,2 GiB | Masken, Wurzel, Zerlegung (5832 Ecken) |
| `Cert/K5/L3s0` … `L3s7` | 30–35 s je | 5,26 GiB | je ein Teilbaum (731–735 Knoten) |
| `Cert/K5/I3` | 132 s | 4,9 GiB | Iso von `n10k4-01` (6561 Wörter), Index, Syndrome, `sysShapeM` |
| `Chain/Reps6Ok` | 40 s | 3,0 GiB | 15 × Paarprüfung der Vertreter |
| `Chain/CandN`, `Cover`, `Step`, `IsoN`, `Layers`, `T5` | je 5–10 s | ≤ 3,3 GiB | Beweise ohne Rechnung |

Summe der Kernelarbeit von K5: rund 24 min Wandzeit, seriell gemessen. CI-Build mds-q9 (Lauf `50907614271`): Build-Schritt 16 min 28 s (nach K4: 7 min 33 s), ganzer Job 19 min 10 s. Die Grenze von 90 min ist damit weit entfernt.

Drei Speicher- bzw. Rekursionsfallen habe ich unterwegs behoben:

1. **`M = mkMasks 9 C3.L` per `decide`** baut 81 Masken zu 5832 Bit Bit für Bit auf. Der Kernel behält alle Zwischenzahlen: 46 s und 8,7 GiB für einen Satz. Lösung: `maskChk` prüft die Literale direkt (Zeilen disjunkt, unter `2^N`, Bit `v` in der Maske der Ziffer von Wort `v`). `maskChk_spec` folgert daraus `M = mkMasks n L`. Danach braucht `L3` 23 s und 4,2 GiB.
2. **`partCol` für 5832 Ecken** rekursiert im Kernel 5832 Ebenen tief (`deep recursion`). Lösung: die endrekursive Fassung `partColT` mit Brücke `partCol_of_T`.
3. **Elaborator:** Ein Zertifikat der Form `partBase layers 5832` an einer Stelle, die `partBase layers L.length` erwartet, lässt den Elaborator die Literalliste abzählen (`maximum recursion depth`). Lösung: Die Zertifikate geben alle Aussagen in der Form mit `L.length` an und schreiben sie im Beweis mit `rw [len]` um.

`U01` (5,15 GiB) und `L3s*` (5,26 GiB) liegen am nächsten an der Grenze. Wenn nötig, lassen sie sich weiter teilen: `U01` in seine 2 Teilbäume, `L3s*` in die Enkel der Wurzel.

## 5. Abweichungen vom Bauplan und vom Folgeauftrag

1. **Schicht-Überdeckung statt Propagationsfärbung.** Der Folgeauftrag sah „je Lösung Propagation/Färbung wie K4“ vor. Ich nutze stattdessen: Jede Schicht ist selbst ein MDS-Code, also eine exakte Überdeckung aller Muster auf `t` Spalten. Ein zweiter Suchbaum listet alle solchen Mengen. Es sind genau 8, und sie zerlegen die Kandidaten. Damit ist die Färbung bis auf eine Permutation erzwungen (`exists_rho`). Das gilt für K5.1 (beide Lösungen) und K5.2.

   Anlass war eine Messung zu Beginn: Mit der Regenbogenwahl aus K4 (die ersten 8 Kandidaten, paarweise im Konflikt) färbt die Propagation in K5.1 keine weitere Ecke. Nachträglich, beim Schreiben dieses Berichts, habe ich genauer gemessen:
   - In K5.1 färben 3 von 20 probierten Regenbogengruppen (gierige 8-Cliquen im Konfliktgraphen) alle 648 Ecken, je Lösung.
   - In K5.2 färbt schon die erste Gruppe alle 5832 Ecken, ebenso 5 von 5 weiteren.

   Die Propagation hätte also mit gesuchter Regenbogengruppe ebenfalls getragen. Die Schicht-Überdeckung braucht keine solche Suche und kommt mit dem Suchbaum-Checker aus, den K5.1 ohnehin braucht. Dafür kostet sie in K5.2 neun Module (rund 270 s, bis 5,3 GiB). Ein Färbungszertifikat wäre dort vermutlich billiger (K4: 29 s, 4,9 GiB für 648 Ecken; für 5832 Ecken nicht gemessen).
2. **Vereinigungs-Überdeckung.** Den Suchbaum für `n08k2-02` formuliere ich über die Präfixmenge, nicht über „648 Kandidaten in 8 Klassen“ wie im Folgeauftrag. Die Präfixe sind konfliktfrei und treffen jedes von `rep6 1` verfehlte 3-Muster (`union_sols`). Die Klassen kommen erst im zweiten Schritt (Abweichung 1). Das hält jeden Suchbaum klein (1295 bzw. 683 Knoten).
3. **`n08k2-04`** läuft über denselben Satz `union_sols`, mit Wurzel ohne Kinder und leerer Lösungsliste. Ein eigener Muster-Checker entfällt.
4. **Neue generische Dateien statt Umbau der K4-Checker.** `Cand`, `Color`, `Iso` und `T4` sind unverändert. Die verallgemeinerten Fassungen liegen in `CandN`, `Cover`, `Step`, `IsoN`, `Layers`. So bleiben die K4-Zertifikate bytegleich. Eine spätere Bereinigung könnte K4 auf die neuen Checker umstellen.
5. **Blockgrenzen.** `Dl` und `Xl` stehen in Blöcken zu höchstens 1024 Einträgen, `hsyn` ebenso. Die Suchbäume sind nach Wurzelkindern geteilt, in K5.2 in eigene Module.
6. **B6 statt H4** als Voraussetzung, wie im Auftrag. Die Ableitung B6 ⇐ H4 gehört zu Stufe 4.

## 6. KI-Transparenz (RULES §8)

Von Claude (Opus, diese Sitzung) stammen:

- die Checker und Beweise von K5: `CandN`, `Cover`, `Step`, `IsoN`, `Layers`, `T5`, `Reps6Ok`
- die Idee, die Färbung durch Schicht-Überdeckungen zu ersetzen
- die Vereinigungs-Überdeckung für `n08k2-02`
- die Exporter-Erweiterung `k5`, der Import und die Erzeuger-Erweiterung

`formalization.yaml` (`automation.methods[0].tool_setup`, `project.description`, `status`, `fidelity`, `alignment`) und `README.md` sind entsprechend ergänzt. Die Kette selbst (K5) stammt aus früheren Opus-Sitzungen, die Datensatzklassen aus `data/mds_q9`.

## 7. Offene Punkte

- **B6 und B7 aus H4 ableiten** (Stufe 4, B5–B8). Dann hängen K4 und K5 nur noch an H4 bzw. HP.
- **K6 und K7.2–K7.4** (Stufe 4), dann K7.1 (Stufe 5).
- **Eine zweite Lesung** der neuen Aussagetexte (B6-Form, `rep3`) durch ein anderes Modell, wie für Stufe 6 vorgesehen.
- **Optional:** K4 auf die generischen Checker umstellen. Damit fielen `Cand`, `Color` und `Iso` weg.

## Folgeauftrag (Stufe 4, Teil 1: K6 unter B5)

> **Claude Code (Opus, high) – Lean MDS q = 9, Stufe 4 Teil 1 (K6 unter B5, Voraussetzung HP)**
>
> Repos: `Justus42/combinatorics-lean` (Lean, eigener Branch + PR) und `Justus42/covering-arrays-theory` (Exporter `scripts/fernziel/lean_export/`, Bericht auf eigenem Branch + PR). THEOREMS, RUN_LOG, STATUS, FERNZIEL nicht ändern.
>
> Grundlage: `docs/fernziel/LEAN_MDS_Q9_STUFE3B_OPUS.md` (dieser Bericht), Bauplan §§2.2, 4.4, 5 (Stufe 4), Kette `MDS_Q9_REST_OPUS.md` §3 (`t = 6`), Datensatz `data/mds_q9`. Projekt `combinatorics-lean/mds-q9/`: K4 unter B7 und K5 unter B6 sind fertig, dazu die generischen Checker `Chain/CandN`, `Cover`, `Step`, `IsoN`, `Layers` und die Pipeline `export.py` → `tools/import_certs.py` → `tools/gen_chain.py`.
>
> **Ziel:** `no_code_eleven_t6_of_B5 : B5 → ∀ C : Finset (Fin 11 → Fin 9), ¬ IsCode C (9 ^ 6) 6`. Dabei ist B5 „jeder `(7, 9², 6)`-Code ist äquivalent zu einem der 56 Vertreter von 5-MOLS(9) im Datensatz“. Zusätzlich `isCode_rep5`.
>
> **Schritte (laut Kette; vor dem Bau mit dem Exporter nachmessen):**
> 1. **K6.1** `(7, 9², 6) → (8, 9³, 6)`: 56 Spezies → 5 Klassen `t3c0 … t3c4`. Kandidaten Länge 7, Übereinstimmung ≤ 2 (`candN` mit `n = 7`, `s = 2`). Zählbeleg, wo möglich; sonst `union_sols` und `layers_iso`, mit Iso zur jeweiligen Klasse. Neu: Ziel ist nicht eine Klasse, sondern eine von 5. Also `∃ q < 5, CodeEquiv Y (rep3_6 q)`.
> 2. **K6.2** `(8, 9³, 6) → (9, 9⁴, 6)`: 5 → 3 Klassen. `s = 3`; Muster auf 3 Spalten.
> 3. **K6.3** `(9, 9⁴, 6) → (10, 9⁵, 6)`: 3 → 3 Klassen. Hier ist `s = 4`. **`CandN` braucht 4-Bit-Zähler** (Startwert `7 − s`, Überlauf bei 8); Kandidaten bis 52 488, Muster auf 4 Spalten (`Ts` = 126 Spaltenmengen).
> 4. **K6.4:** die zwei linearen Klassen über `radius_n10k5_01`/`_02` (Stufe 2, `linCode_subM` mit `m = 5`); die nichtlineare Klasse `t5c2` über eine Kandidatensuche mit 0 Treffern (Länge 10, `s = 5`).
> 5. Exporter um `k6` erweitern, Import, Erzeuger, CI wie K5.
>
> **Färbung:** Für erzwungene Schritte ist neben der Schicht-Überdeckung (`layers_iso`) auch die Propagation aus K4 möglich, wenn die Regenbogengruppe gesucht wird (Bericht Stufe 3B, §5.1). Vor dem Bau beides messen und das billigere Zertifikat nehmen.
>
> **Speicher:** Masken mit 52 488 Bit sind 9-mal größer als in K5.2. Suchbäume daher früh in Module teilen (Enkel der Wurzel). Masken nur über `maskChk` prüfen, nie per `decide` auf `mkMasks`. Rekursion im Kernel endrekursiv halten (`partColT`).
>
> **Regeln:** wie Stufe 3, also:
> - kein `sorry` außer den pending-Sätzen, kein `native_decide`
> - Axiome nur `propext`/`Classical.choice`/`Quot.sound` (`#print axioms` im Bericht)
> - KI-Transparenz nach RULES §8 auch in `formalization.yaml`
> - Speicher je Modul unter 6 GiB RSS (CI-Läufer 16 GB, 4 parallele Module)
> - Palomar: nichts einreichen
>
> Arbeite paketweise, jedes Paket endet mit grüner CI. Passt K6 nicht in ein Paket, ist K6.1 allein (mit `t3c*` als Ziel) ein sinnvoller Schnitt.
>
> **Lieferung:** PR in combinatorics-lean; Bericht `docs/fernziel/LEAN_MDS_Q9_STUFE4A_OPUS.md` (Stand je Satz, Kernelzeiten und Speicher, Abweichungen, HANDOVER, Folgeauftrag).

## HANDOVER

- **Lean.** `combinatorics-lean`, Branch `claude/dazzling-ptolemy-sst2is`, Commits `0ba1f34` und `52b63fd`, [PR #11](https://github.com/Justus42/combinatorics-lean/pull/11).
  - Neu: `mds-q9/MdsQ9/Chain/{CandN,Cover,Step,IsoN,Layers,Reps6,Reps6Ok,T5}.lean`, `mds-q9/MdsQ9/Cert/K5/` (31 Module), `mds-q9/certs/k5.json`.
  - Geändert: `Additional.lean`, `Checks.lean`, `tools/compare_statements.py`, `tools/gen_chain.py`, `certs/MANIFEST.json`, `formalization.yaml`, `README.md`. Die Workflow-Datei ist unverändert.
- **Exporter.** `covering-arrays-theory/scripts/fernziel/lean_export/export.py`, Schritte `k4` und `k5`, Ausgabe in `out/`. Er braucht `pynauty` (2.8.8.1). Bei mir ging das nur in einem venv mit `SETUPTOOLS_USE_DISTUTILS=stdlib`.
- **Neu erzeugen:**
  1. `python3 scripts/fernziel/lean_export/export.py k5` in covering-arrays-theory, dann committen.
  2. `python3 tools/import_certs.py --repo <Pfad> --commit <sha> k5` in `mds-q9/`.
  3. `python3 tools/gen_chain.py`.
  4. `lake build`.
- **Lokal bauen.** Lake baut bis zu 4 Module parallel. `L3s0 … L3s7` brauchen je 5,3 GiB; auf 15 GB habe ich sie einzeln gebaut (`lake build MdsQ9.Cert.K5.L3s0` usw.).
- **Stolperstellen:**
  - Zertifikatsaussagen immer in der Form, die der Schrittsatz erwartet (`L.length`, `R.length`), und erst im Beweis auf Literale umschreiben.
  - Große Literallisten von Listen brauchen `set_option maxRecDepth 100000` (Elaborator).
  - Die Teilbaum-Hypothese von `union_sols`/`layers_iso` ist existenziell (`∃ f cs, ecRun … = true`). Je Kind gibt es einen Satz `s<i>`; `hsub` sammelt sie mit `interval_cases` und `exacts [⟨_, _, s0⟩, …]`.
