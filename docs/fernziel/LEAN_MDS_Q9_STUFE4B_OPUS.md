# Lean MDS `q = 9`, Stufe 4 Teil 2: K6 unter B5 (Voraussetzung HP)

**Stand:** 22.12.2026, Claude (Opus). Auftrag „Claude Code (Opus 5.5, high) – Lean MDS q = 9, Stufe 4 Teil 2 (K6 unter B5, Voraussetzung HP)“.

**Grundlage:**
- [`LEAN_MDS_Q9_STUFE4A_OPUS.md`](LEAN_MDS_Q9_STUFE4A_OPUS.md) (§§4.2–4.3, Folgeauftrag, HANDOVER)
- die Kette [`MDS_Q9_REST_OPUS.md`](MDS_Q9_REST_OPUS.md) §3 (`t = 6`)
- der Datensatz `data/mds_q9`

**Lean-Teil:** `Justus42/combinatorics-lean`, Ordner `mds-q9/`, Branch `claude/loving-cannon-hemzdz`, Commit `6a42ab2` ([PR #13](https://github.com/Justus42/combinatorics-lean/pull/13)).

**Exporter:** dieses Repo, `scripts/fernziel/lean_export/`, auf demselben Branch wie dieser Bericht: Schritt `k6b` und der nachgezogene MANIFEST-Eintrag von `k6a` in Commit `187e471` (Quelle von `certs/k6a.json` und `certs/k6b.json`).

## Ergebnis in Kürze

- **K6 ist unter B5 bewiesen.** `MdsQ9.no_code_eleven_t6_of_B5`: Ist jeder `(7, 9², 6)`-Code (jedes System von 5 MOLS der Ordnung 9) zu einem der 56 Vertreter `n07k2-01 … 56` äquivalent (B5), so gibt es keinen `(11, 9⁶, 6)`-Code.
- Auf dem Weg, ebenfalls unter B5:
  - `MdsQ9.equiv_t4_6_of_B5` (K6.2): Jeder `(9, 9⁴, 6)`-Code ist zu einem der drei Codes `n09k4-01 … 03` äquivalent.
  - `MdsQ9.radius_t5_6_of_B5` (Zählschritt): Jeder `(10, 9⁵, 6)`-Code hat Überdeckungsradius `≤ 4`.
- **Zählschritt in Lean, allgemein und ohne Rechnung** (`Chain/Count.lean`): `radius_of_count` und die Invarianz der Kandidatenzahl unter `CodeEquiv` (`card_candSet_equiv`). Er ersetzt K6.3 und K6.4 ganz (Entscheidung aus dem Auftrag).
- **Kettenschnitt** statt Einheitspropagation (`Chain/Closed.lean`): Der Suchbaum wird in Segmente zwischen gelisteten Suchzuständen `(S, A)` geteilt; jedes Segment ist ein eigener `decide +kernel`-Satz. Das trägt auch die Schichtbäume, die nicht nur aus Ketten bestehen (§3.2).
- **4-Bit-Kandidatenchecker** (`Chain/Cand16.lean`), geteilt nach den ersten **drei** Ziffern statt zwei (Speicher, §6). Je Klasse 52 488 Kandidaten, also genau `9⁵ − 9⁴`.
- **Regeln eingehalten:**
  - Kein neues `sorry`; offen bleibt nur der pending-Satz `mds_q9`. Kein `native_decide`.
  - Alle 22 `#print axioms` in `Checks.lean` zeigen nur `[propext, Classical.choice, Quot.sound]` (§1).
  - Jedes Modul bleibt unter 6 GiB RSS; das größte braucht 5,24 GiB (`C2b0`) (§5).
  - THEOREMS, RUN_LOG, STATUS und FERNZIEL sind unverändert. Der Workflow ist unverändert. Bei Palomar ist nichts eingereicht.
- **CI-Budget:** **knapp, Entscheidung nötig.** Der Job brauchte 87 min 25 s; bis zur Grenze von 90 min bleiben 2,5 min. Meine Hochrechnung vor dem Bau (§5) lag bei rund +15 min, tatsächlich kostet K6.2 mit Zählschritt in der CI +44 min. Den Workflow habe ich nicht geändert. Justus entscheidet: Workflow in mehrere Jobs teilen (mit Cache für `.lake/build`) oder Zeitgrenze anheben. Ohne eine der beiden kann schon ein erneuter Lauf an der Grenze scheitern.
- **CI:** Das Paket endet mit grüner CI: Lauf `51052746247` auf `6a42ab2`. bush-excess und mds-q9 sind grün, ebenso Axiom- und Sorry-Gate und der Schritt „Chain certificates …“. Build-Schritt mds-q9 83 min 34 s (nach K6.1: 39 min 38 s), ganzer Job 87 min 25 s; `build.txt` SHA-256 `d303ac02a64caf7709804c19146acdcdc8fdc9afd6ddcf92d3cdefb16a07b0c7` (Artefakt `build-txt-mds-q9` des Laufs).

## 1. Stand je Satz

Neue Sätze in `Additional.lean`. Ihre Aussagetexte sind in `tools/compare_statements.py` festgeschrieben (Prüfung 8, mit 8 neuen Selbsttest-Änderungen).

| Satz | Aussage | Stand |
|---|---|---|
| `MdsQ9.equiv_t4_6_of_B5` | `B5 → ∀ Z : Finset (Fin 9 → Fin 9), IsCode Z (9 ^ 4) 6 → ∃ r < 3, CodeEquiv Z (Chain.rep4_6 r)` | **bewiesen** (K6.2) |
| `MdsQ9.radius_t5_6_of_B5` | `B5 → ∀ Y : Finset (Fin 10 → Fin 9), IsCode Y (9 ^ 5) 6 → ∀ u, ∃ y ∈ Y, hammingDist u y ≤ 4` | **bewiesen** (Zählschritt) |
| `MdsQ9.no_code_eleven_t6_of_B5` | `B5 → ∀ C : Finset (Fin 11 → Fin 9), ¬ IsCode C (9 ^ 6) 6` | **bewiesen** (K6) |

B5 steht in jedem Aussagetext ausgeschrieben, wörtlich wie in `equiv_t3_6_of_B5`:

```lean
(∀ X : Finset (Fin 7 → Fin 9), IsCode X 81 6 → ∃ p < 56, CodeEquiv X (Chain.rep5 p))
```

`Chain.rep4_6 r = ofList 9 (rep4_6L.getD r [])` steht in `MdsQ9/Chain/Reps46.lean` (erzeugt). `compare_statements` prüft:

- die Definition,
- die Liste `rep4_6L = [rep4_6W0, rep4_6W1, rep4_6W2]` und die Blöcke `rep4_6W<r><b>`,
- dass jede Liste genau die Wörter von `n09k4-01 … 03` in `certs/k6b.json` enthält,
- dass die Codes `n08k3-01 … 05` in `k6b.json` dieselben sind wie in `k6a.json`.

Zuordnung (gerechnet vom Exporter, nauty-Zertifikate; stimmt mit den `shortenings` des Datensatzes):

| `q` | Code | Kandidaten (`s = 3`) | Lösungen der Vereinigung | Klasse der Fortsetzung |
|---|---|---|---|---|
| 0 | `n08k3-01` | 0 | – | – |
| 1 | `n08k3-02` | 11 664 | 2 | `n09k4-01` (`r = 0`, beide) |
| 2 | `n08k3-03` | 11 664 | 2 | `n09k4-02` (`r = 1`, beide) |
| 3 | `n08k3-04` | 11 664 | 2 | `n09k4-03` (`r = 2`, beide) |
| 4 | `n08k3-05` | 0 | – | – |

`#print axioms` (lokaler Build, `Checks.lean`; neu sind die letzten drei):

```
Checks.lean: 'MdsQ9.mds_q9_of_length_eleven' depends on axioms: [propext, Classical.choice, Quot.sound]
Checks.lean: 'MdsQ9.no_code_eleven_t2' depends on axioms: [propext, Classical.choice, Quot.sound]
Checks.lean: 'MdsQ9.no_code_eleven_t3' depends on axioms: [propext, Classical.choice, Quot.sound]
Checks.lean: 'MdsQ9.no_code_eleven_t8' depends on axioms: [propext, Classical.choice, Quot.sound]
Checks.lean: 'MdsQ9.no_code_sphere' depends on axioms: [propext, Classical.choice, Quot.sound]
Checks.lean: 'MdsQ9.radius_n10k6' depends on axioms: [propext, Classical.choice, Quot.sound]
Checks.lean: 'MdsQ9.radius_n10k5_01' depends on axioms: [propext, Classical.choice, Quot.sound]
Checks.lean: 'MdsQ9.radius_n10k5_02' depends on axioms: [propext, Classical.choice, Quot.sound]
Checks.lean: 'MdsQ9.radius_n10k4' depends on axioms: [propext, Classical.choice, Quot.sound]
Checks.lean: 'MdsQ9.radius_n10k3' depends on axioms: [propext, Classical.choice, Quot.sound]
Checks.lean: 'MdsQ9.isCode_rep7' depends on axioms: [propext, Classical.choice, Quot.sound]
Checks.lean: 'MdsQ9.radius_t3_of_B7' depends on axioms: [propext, Classical.choice, Quot.sound]
Checks.lean: 'MdsQ9.no_code_eleven_t4_of_B7' depends on axioms: [propext, Classical.choice, Quot.sound]
Checks.lean: 'MdsQ9.isCode_rep6' depends on axioms: [propext, Classical.choice, Quot.sound]
Checks.lean: 'MdsQ9.equiv_t3_of_B6' depends on axioms: [propext, Classical.choice, Quot.sound]
Checks.lean: 'MdsQ9.radius_t4_of_B6' depends on axioms: [propext, Classical.choice, Quot.sound]
Checks.lean: 'MdsQ9.no_code_eleven_t5_of_B6' depends on axioms: [propext, Classical.choice, Quot.sound]
Checks.lean: 'MdsQ9.isCode_rep5' depends on axioms: [propext, Classical.choice, Quot.sound]
Checks.lean: 'MdsQ9.equiv_t3_6_of_B5' depends on axioms: [propext, Classical.choice, Quot.sound]
Checks.lean: 'MdsQ9.equiv_t4_6_of_B5' depends on axioms: [propext, Classical.choice, Quot.sound]
Checks.lean: 'MdsQ9.radius_t5_6_of_B5' depends on axioms: [propext, Classical.choice, Quot.sound]
Checks.lean: 'MdsQ9.no_code_eleven_t6_of_B5' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## 2. Beweis in Lean

`MdsQ9/Chain/T6.lean`.

**K6.2, `equiv_t4_6_of_B5`.** Sei `Z` ein `(9, 9⁴, 6)`-Code. Seine Verkürzung ist ein `(8, 9³, 6)`-Code, nach K6.1 äquivalent zu einem `rep3_6 q`. Mit `σ, π` dieser Äquivalenz ist die Verkürzung von `Z.image (extMap σ π)` gleich `rep3_6 q`. Dann je `q` (`Cert/K62/All.lean`, `species`):
- **Kandidaten** (`Cert/K62/C<q>`, Ast-Sätze in `C<q>b0 … b2`, Checker `CandS`, `s = 3`): Präfixe der Codewörter mit letzter Ziffer `≠ 0` haben Übereinstimmung `≤ 3` mit jedem Wort von `rep3_6 q`.
- `q = 0, 4`: keine Kandidaten, aber 5 832 werden gebraucht (`no_speciesN`): Der Code existiert nicht.
- `q = 1, 2, 3`: **Vereinigung** (`Cert/K62/U<q>`, Segmente in `U<q>s0 … s4`, `union_solsC`): Die 5 832 Präfixe treffen jedes 4-Spalten-Muster, das `rep3_6 q` verfehlt, genau einmal; der Suchbaum listet beide Lösungen. Zulässig sind nur Muster, die `rep3_6 q` nicht trifft (`noHitM`: die Muster-Maske über den 729 Wörtern ist 0).
- **Schichten und Iso** (`Cert/K62/S<q>_<i>`, Segmente in `S<q>_<i>s0, s1`, `E<q>`, `equiv_of_layersC`): Je Lösung liefert der Schichtbaum 8 Schichten zu je 729 Wörtern; der Iso-Checker zeigt das Bild von `rep4_6 r`, mit `|Z| = 6 561 = |rep4_6 r|` folgt `CodeEquiv`.

**Zählschritt, `radius_t5_6_of_B5`.** Sei `Y` ein `(10, 9⁵, 6)`-Code. `radius_of_count` mit `n = 9`, `t = 4` verlangt für jede Schicht `Y_a` höchstens `9⁵ − 9⁴` Kandidaten (Wörter mit Übereinstimmung `≤ 4` zu allen Wörtern von `Y_a`). `Y_a` ist ein `(9, 9⁴, 6)`-Code (`isCode_layer`), nach K6.2 äquivalent zu `rep4_6 r`. Die Kandidatenzahl ist invariant (`card_candSet_equiv`), und für `rep4_6 r` ist sie `≤ 52 488` (`Cert/K62/N<r>`, `count`, über `card_candSet_le` und `cand16_3`).

**K6, `no_code_t6_of_B5`.** `no_code_of_radius` mit `n = 10`, `t = 5` (wie in K4 und K5).

## 3. Neue Bausteine

### 3.1 Zählschritt (`Chain/Count.lean`)

- `candSet t Z`: die Wörter mit Abstand `≥ n − t` zu allen Wörtern von `Z`.
- `radius_of_count`: Ist `Y` ein `(n + 1, 9^(t+1), n − t + 1)`-Code mit `t + 2 ≤ n` und hat jede Schicht höchstens `9^(t+1) − 9^t` Kandidaten, so hat jedes Wort ein Codewort im Abstand `≤ n − t − 1`. Beweis wie in STUFE4A §4.3: Die Präfixe der Wörter mit anderer letzter Ziffer (`otherPref`) sind `9^(t+1) − 9^t` verschiedene Kandidaten (`card_otherPref`, `otherPref_sub`), also alle.
- `card_candSet_equiv`: Unter `CodeEquiv` geht `candSet` per `equivMap` bijektiv über (`candSet_image`, `equivMap_injective`).
- `card_candSet_le`: Liegt jeder Kandidat (als Zahl `enc u`) in einer Liste `L`, so ist `|candSet| ≤ |L|`.

### 3.2 Kettenschnitt (`Chain/Closed.lean`)

- `ECClosed … x`: Jede zulässige Eckenmenge mit der Invariante am Zustand `x = (S, A)` ist gelistet.
- `ecTo fin cs st`: die Stapelmaschine von `ecRun` auf einem Abschnitt `cs` der Knotenliste, ab dem Stapel `st`; sie muss genau mit dem Stapel `fin` enden.
- `ecClosed_of_ecTo`: Sind alle Zustände in `fin` abgeschlossen, so auch der Startzustand. `ecClosed_leaf`: ein gelistetes Blatt `(S, 0)`.
- Der Erzeuger schneidet den Baum (Tiefensuche) in Segmente: Ein Segment folgt einzigen Kindern, endet nach 300 (Vereinigung) bzw. 400 (Schichten) Knoten, an einer Verzweigung, an einem toten Ast oder vor einem Blatt. Die Kinder am Ende stehen als Literale `X<k> : ℕ × ℕ` in der Basis (`U<q>`, `S<q>_<i>`). Der Beweis von `hsub` ist ein verschachtelter Term aus `ecClosed_of_ecTo g<j>` und `ecClosed_leaf`.
- Die Schichtbäume sind keine reinen Ketten: Die Wurzel hat 8 Kinder, 8 Knoten haben je 3 Kinder (zwei tote). Ein Blatt kann daher mit Geschwistern auf dem Stapel erscheinen. Deshalb trägt `fin` den ganzen Endstapel und nicht nur einen Zustand.

| Baum | Knoten | Segmente | Module | Zustände |
|---|---|---|---|---|
| Vereinigung `n08k3-02 … 04` | je 11 663 | je 40 | je 5 (`U<q>s*`) | je 40 |
| Schichten (6 Lösungen) | je 5 841 | je 40 | je 2 (`S<q>_<i>s*`) | je 48 |

### 3.3 Schichtschritt mit abstraktem Konflikt (`Chain/LayersC.lean`)

- `union_solsC`, `layers_isoC`, `equiv_of_layersC`: wie `union_sols` und `equiv_of_layersN`, aber mit `ECClosed`-Kindern, beliebiger Konfliktabbildung `conf` (Voraussetzung `hconf`) und beliebigem Zulässigkeitstest `okP` (Voraussetzung `hok`).
- `hconf_confMask`: Die Konfliktmasken aus Spaltenmasken (`confMask`) erfüllen `hconf`.
- `noHitM`, `noHit_of_noHitM`: der Test „trifft `R` nicht“ über Spaltenmasken (ein `&&&` je Muster statt einer Schleife über 729 Wörter).
- `maskChk_of_rows`: die Spaltenmasken mit einem Kernelsatz je Spalte (ein Satz für alle 8 Spalten brauchte bei 11 664 Wörtern 5,96 GiB, je Spalte 3,6 GiB).
- `isoL_append_of`: der Iso-Check Block für Block (7 Blöcke zu 1 024 Wörtern; am Stück +1,7 GiB).

### 3.4 Kandidaten mit 4-Bit-Zählern (`Chain/Cand16.lean`)

- `tab16`, `top16`, `root16`: wie in `CandS`, aber Felder zu 4 Bit, Startwert `7 − s`, Abbruch bei Bit 3 (Überlauf bei 8). `s ≤ 7`.
- `branch3`, `cand16_3`: ein Satz je Präfix `(v, w, x)` der ersten drei Ziffern (729 Sätze je Klasse, 81 je Modul `N<r>_<v>`), die Kandidaten in `Ls[v][9w + x]` in Suchreihenfolge.
- `tab16_append`: Tabellen einer verketteten Liste; damit prüft `N<r>R` jede Tabellenzeile blockweise.
- (`branch2`, `cand16`: dieselbe Prüfung nach zwei Ziffern; im Bau nicht verwendet, §6.)

### 3.5 Pipeline

1. `export.py k6b` (dieses Repo) schreibt `out/k6b.json`: SHA-256 `8cfa9e0e7b726513204a81a7f6080bc1b5ade5fa4bec77f3db07cdf926eea59c`, 4,7 MB, Laufzeit rund 42 min (davon rund 40 s nauty je 6 561-Wort-Code).
   - Kandidaten der fünf `(8, 9³, 6)`-Codes (`cand_levels_np`), Vereinigungs- und Schichtbäume (`ec_np_rec`, iterative numpy-Suche mit derselben Auswahlregel), zweite Prüfung jedes Baums mit `sim_ec_np`, Klassen per `code_cert`, die Kandidaten von `n09k4-01 … 03`.
2. `export.py k6a` neu gerechnet: byte-identisch (SHA-256 `6111f012…`); `exporter_sha256` im MANIFEST nachgezogen (Nachtrag 184, K1).
3. `tools/import_certs.py --commit 187e471 k6a k6b` übernimmt beide Dateien nach `certs/`.
4. `tools/gen_chain.py` schreibt `Chain/Reps46.lean`, `Chain/Reps46Ok.lean` und 95 Module in `Cert/K62/` (12 MB). Er simuliert alle Checker vor dem Schreiben (`sim_dfsS`, `sim_dfs16`, Segmente, Iso). Die CI prüft `import_certs.py --check` und `gen_chain.py --check` byte-genau.

## 4. Messungen (Exporter)

| Code | `s` | Kandidaten | Knoten der Suche | Vereinigung | Lösungen | Schichtbaum |
|---|---|---|---|---|---|---|
| `n08k3-01`, `-05` | 3 | 0 | 82 468 / 81 172 | – | – | – |
| `n08k3-02`, `-03`, `-04` | 3 | 11 664 | 99 964 / 117 460 / 102 556 | 11 663 Knoten | 2 | 5 841 Knoten |
| `n09k4-01`, `-02`, `-03` | 4 | **52 488** | 584 658 / 427 194 / 485 514 | – | – | – |

(Knotenzahlen der Tiefensuche, wie sie der Erzeuger simuliert. STUFE4A §4.2 zählte Ebenen und Bäume mit leicht anderer Zählweise.)

## 5. Kernelzeiten und Speicher

Gemessen lokal mit Lean 4.35.0 (4 Kerne, 15 GB), je Modul mit `lake env lean … -o`, meist einzeln, zuletzt zwei Stränge parallel. Angegeben sind Wandzeit und maximaler RSS (`VmHWM`). Allein der Import kostet rund 3,2 GiB RSS; der größte Teil davon sind gemappte `.olean`-Dateien, die sich parallele Prozesse teilen.

| Modul | Anzahl | Zeit je Modul | Summe | RSS | Inhalt |
|---|---|---|---|---|---|
| `Cert/K62/C<q>` | 5 | 8–35 s | 2,0 min | 3,7–4,8 GiB | Kandidaten (`s = 3`), Tabellen, Sortierung |
| `Cert/K62/C<q>b0 … b2` | 15 | 35–48 s | 10,1 min | 4,8–**5,24** GiB | je drei Ast-Sätze der Kandidatensuche (81 000–117 000 Knoten je Code) |
| `Cert/K62/U<q>` | 5 | 4–37 s | 1,9 min | 3,2–3,9 GiB | Masken je Spalte, Wurzel, `hok`, `hconf`, Zustände; `equiv` für `q = 0, 4` |
| `Cert/K62/U<q>s0 … s4` | 15 | 67–98 s | 19,2 min | 5,0–5,16 GiB | je 8 Segmente zu 300 Knoten (11 664-Bit-Masken) |
| `Cert/K62/S<q>_<i>` | 6 | 49–67 s | 5,7 min | 3,9 GiB | Schichtwörter, Masken, Zerlegung, Iso in 7 Blöcken, Zustände |
| `Cert/K62/S<q>_<i>s0, s1` | 12 | 64–86 s | 15,0 min | 4,7–4,8 GiB | Segmente zu 400 Knoten (5 832 Bit) |
| `Cert/K62/E<q>` | 3 | 5–54 s | 1,1 min | 3,2–3,3 GiB | `hsub` aus den Segmenten, `equiv` je Code |
| `Cert/K62/N<r>R` | 3 | 61–74 s | 3,5 min | 4,4 GiB | 4-Bit-Tabellen, blockweise geprüft |
| `Cert/K62/N<r>_<v>` | 27 | 66–111 s | 35,5 min | 4,4–4,8 GiB | je 81 Ast-Sätze `(v, w, x)` (zusammen 427 000–585 000 Knoten je Klasse) |
| `Cert/K62/N<r>`, `All` | 4 | 4–11 s | 0,6 min | 3,3–4,1 GiB | `count` (52 488 Kandidaten), alle Fälle |
| `Chain/Reps46`, `Reps46Ok` | 2 | 18–23 s | 0,7 min | 3,5–3,7 GiB | drei Codes `n09k4`, `card46_r = 6 561` |
| `Chain/Count`, `Closed`, `LayersC`, `Cand16`, `T6` | 5 | 5–6 s | 0,5 min | 3,3 GiB | Beweise ohne Rechnung |

Summe der Modulzeiten von K6.2 und Zählschritt: rund **96 min** (101 Module). K6.1 brauchte lokal rund 2,4 h.

- Das größte Modul ist `C2b0` (drei Ast-Sätze der Kandidatensuche über `n08k3-03`) mit 5,24 GiB; die Segment-Module der Vereinigung folgen mit bis 5,16 GiB.
- Gemessene Speichertreiber und ihre Teilung: Maskenprüfung aller 8 Spalten auf einmal +2,4 GiB (→ `maskChk_of_rows`), Iso über 6 561 Wörter +1,7 GiB (→ `isoL_append_of`), Kandidaten am Stück 5,80 GiB (→ `C<q>b<k>`), Tabellenprüfung der 4-Bit-Suche am Stück 7,61 GiB (→ `tab16_append`).
**CI** (GitHub-Läufer, 4 Kerne, 16 GB, Lake mit 4 parallelen Modulen): Lauf `51052746247`. Der Build-Schritt von mds-q9 brauchte 83 min 34 s, gegenüber 39 min 38 s nach K6.1; K6.2 mit Zählschritt kostet in der CI also rund 44 min Wandzeit. Ganzer Job 87 min 25 s, Grenze 90 min.

**Warum die Hochrechnung danebenlag.** Ich habe aus K6.1 hochgerechnet: 2,4 h lokale Modulzeit wurden in der CI 23 min, Faktor rund 6. Damit ergaben 96 min lokal rund 15 min. Tatsächlich war der Faktor rund 2,2. Vermutete Gründe (nicht gemessen):
- Fast alle neuen Module sind reine Kernelrechnung mit 4,4–5,2 GiB RSS. Vier davon gleichzeitig teilen sich Speicherbandbreite und Cache; bei K6.1 lagen die meisten Module bei 2,9–4,2 GiB.
- Die lokale K6.1-Messung enthielt rund 8 s Lake-Start je Modul und lief mit 2 parallelen Builds; die heutige Messung lief mit `lake env lean` direkt.

Für künftige Pakete ist deshalb die heutige Zahl der bessere Maßstab: rund 2,2 min lokale Modulzeit (einzeln) je CI-Minute.

- Grob (Modulzeit ohne rund 11 s Import, geteilt durch die Knoten): ein `ecTo`-Knoten rund 27 ms (Vereinigung, 11 664 Bit) bzw. 22 ms (Schichten, 5 832 Bit), ein Knoten der 4-Bit-Suche rund 1,3 ms.

## 6. Abweichungen vom Auftrag

1. **Kettenschnitt statt Einheitspropagation** (Auftrag: eines von beiden). Der Schnitt trägt auch die nicht ganz kettenförmigen Schichtbäume (§3.2) und braucht keinen neuen Suchchecker.
2. **Teilung nach drei Ziffern** statt zwei (Auftrag: „nach den ersten zwei Ziffern“). Ein Modul mit den 81 Sätzen einer ersten Ziffer bei zwei Ziffern brauchte über 6 GiB; mit drei Ziffern (81 Sätze je Modul `N<r>_<v>`, 729 je Klasse) 4,76 GiB. Der Satz für zwei Ziffern (`cand16`) ist bewiesen, aber unbenutzt.
3. **Weitere Teilungen aus Speichergründen:** Kandidaten von K6.2 in `C<q>` plus drei Ast-Module (am Stück 5,80 GiB), Spaltenmasken je Spalte (`maskChk_of_rows`), Iso in Blöcken (`isoL_append_of`), Tabellen der 4-Bit-Suche blockweise (`tab16_append`; am Stück 7,61 GiB).
4. **CI-Budget falsch geschätzt:** Vor dem Bau habe ich lokal gemessen und rund +15 min hochgerechnet; das lag unter der Grenze, also habe ich gebaut. Tatsächlich +44 min, Job 87 min 25 s (§5). Die CI ist grün, aber ohne Reserve. Den Workflow habe ich nicht angefasst; die Entscheidung (Jobs teilen mit Cache oder Grenze anheben) liegt bei Justus.
5. **Exporter `k6b` mit eigener Suche** `ec_np_rec` (gibt Knotenlisten aus); `k6m` bleibt unverändert.

## 7. KI-Transparenz (RULES §8)

`formalization.yaml` (`tool_setup`) nennt für Stufe 4 Teil 2: den Zählschritt mit der Invarianz der Kandidatenzahl, den Kettenschnitt der Suchbäume, den Schichtschritt mit abstraktem Konflikt- und Zulässigkeitstest, den 4-Bit-Kandidatenchecker nach drei Ziffern, den Export `certs/k6b.json` und den Erzeuger. Alle stammen von Claude (Opus-Sitzung); der Zählschritt war schon in STUFE4A §4.3 als Idee dieser Sitzungsreihe genannt. Die Lean-Dateien schrieb Claude Code; gebaut wurde mit Lean 4.35.0 und Mathlib v4.35.0. Dazu `status`, `description`, `fidelity` (`rep4_6` als Wortlisten, K6.2 bewiesen statt angenommen) und ein `alignment`-Eintrag für `no_code_eleven_t6_of_B5`.

## 8. Offene Punkte und Reproduktion

- Exporter: `python3 scripts/fernziel/lean_export/export.py k6b` (numpy, pynauty; rund 42 min) → `out/k6b.json`, SHA-256 `8cfa9e0e…`; `export.py k6a` → byte-identisch `6111f012…`.
- Lean: `python3 tools/import_certs.py --check && python3 -I tools/gen_chain.py --check && lake exe cache get && lake build`.
- Offen für `mds_q9`: der Schritt `t = 7` (Stufe 5), die Basen B5–B8 aus H4 und B4 (HP ⇒ H4).

## Folgeauftrag (Stufe 5: `t = 7`)

> **Claude Code (Opus, high) – Lean MDS q = 9, Stufe 5a (`t = 7`: Messpunkt K7.1 und Plan K7.2–K7.5, Voraussetzung HP)**
>
> **Grundlage:**
> - `docs/fernziel/LEAN_MDS_Q9_STUFE4B_OPUS.md` (§§3, 5, HANDOVER)
> - `LEAN_MDS_Q9_BAUPLAN_OPUS.md` (§§1.3, 2.4, 4, 5: Stufe 5a)
> - die Kette `MDS_Q9_T7_OPUS.md`, der Datensatz `data/mds_q9`
>
> In `mds-q9/` fertig: K4, K5, K6 (unter B7, B6, B5), die Checker `CandS`, `Cand16`, `Cover`, `Closed` (Kettenschnitt), `LayersC`, und der Zählschritt `radius_of_count`.
>
> **Ziel:** entscheiden, wie der Schritt `t = 7` (kein `(11, 9⁷, 5)`-Code unter H4) gebaut wird, mit Messungen statt Schätzungen.
>
> **Schritte:**
> 1. **Zählschritt für `t = 7` prüfen:** `radius_of_count` mit `n = 9`, `t = 5` braucht für jede `(9, 9⁵, 5)`-Klasse höchstens `9⁶ − 9⁵ = 472 392` Kandidaten (Bauplan §1.3: „472 392 Kandidaten = benötigt“). Dann entfallen K7.4 und K7.5. Kandidatensuche mit `Cand16` (`s = 5`) je Klasse: Knotenzahl messen, Modulzahl und CI-Zeit hochrechnen (hier: rund 1,3 ms je Knoten, 81 Ast-Sätze je Modul).
> 2. **Messpunkt K7.1:** ein echter Suchbaum-Knoten im Kernel (Spezies mit Lösungen, 12 960 Muster, rund 20 000 Kandidaten), `ecTo`-Segmente wie in K6.2; Zeit und RSS je Knoten. Hochrechnung auf 1,32·10⁸ Knoten.
> 3. **K7.2/K7.3** (erzwungen): ob die Vereinigung wie in K6.2 Ketten bildet (Exporter, Knoten- und Segmentzahlen).
> 4. **Workflow-Vorschlag** für die Teile, die nicht in einen 90-min-Job passen (Sharding nach Spezies mit Cache für `.lake/build`, oder Selbst-Runner) – nur vorschlagen, nicht ändern; das entscheidet Justus.
>
> **Regeln:** wie Stufe 4 (kein `sorry` außer pending, kein `native_decide`, nur `propext`/`Classical.choice`/`Quot.sound`, ≤ 6 GiB RSS je Modul, KI-Transparenz in `formalization.yaml`, nichts einreichen). Jedes Paket endet mit grüner CI.
>
> **Lieferung:** Bericht `docs/fernziel/LEAN_MDS_Q9_STUFE5A_OPUS.md` (Messungen, Entscheidungsvorlage); Lean-Teile, falls gebaut, als PR in combinatorics-lean.

## HANDOVER

```text
branch: claude/loving-cannon-hemzdz (combinatorics-lean und covering-arrays-theory)
commit: combinatorics-lean 6a42ab2 (PR #13); covering-arrays-theory 187e471 (Exporter k6b, MANIFEST k6a) + Bericht-Commit (PR #662)
target: mds-q9 Stufe 4 Teil 2: no_code_eleven_t6_of_B5 (K6 unter B5), equiv_t4_6_of_B5 (K6.2), radius_t5_6_of_B5 (Zählschritt)
live_record: kein Palomar-Eintrag (nichts eingereicht)
run_log_last3: (unverändert, Auftrag) 2026-12-22 P11-RANGROUTE | 2026-12-22 LEAN-MDS-Q9-K6.1 | 2026-12-22 P11-NEUER-HEBEL
gate_status: CI 51052746247 grün (bush-excess, mds-q9, Axiom-Gate, Sorry-Gate, Chain-Zertifikate); Job 87:25 min von 90; verifiers/ unverändert (sha256sum -c OK, git diff origin/main -- verifiers/ leer)
files: neu combinatorics-lean mds-q9/MdsQ9/Chain/{Count,Closed,LayersC,Cand16,Reps46,Reps46Ok}.lean, mds-q9/MdsQ9/Cert/K62/ (95), mds-q9/certs/k6b.json; covering-arrays-theory scripts/fernziel/lean_export/out/k6b.json, docs/fernziel/LEAN_MDS_Q9_STUFE4B_OPUS.md
files: geändert Additional.lean, Checks.lean, MdsQ9/Chain/T6.lean, README.md, formalization.yaml, certs/MANIFEST.json, tools/{gen_chain,compare_statements}.py; scripts/fernziel/lean_export/export.py, out/MANIFEST.json; geschützte Pfade: leer (verifiers/ unverändert, Workflow unverändert)
deviations: Kettenschnitt statt Einheitspropagation; 4-Bit-Suche nach drei statt zwei Ziffern (Speicher); weitere Teilungen (Masken je Spalte, Iso in Blöcken, Tabellen blockweise, Kandidaten in 3 Ast-Module); CI-Hochrechnung +15 min, tatsächlich +44 min
unverified: Gründe für den CI-Faktor 2,2 statt 6 (Speicherbandbreite bei 4 parallelen Kernel-Modulen, vermutet)
repro: covering-arrays-theory: python3 scripts/fernziel/lean_export/export.py k6b -> out/k6b.json sha256 8cfa9e0e7b726513204a81a7f6080bc1b5ade5fa4bec77f3db07cdf926eea59c; export.py k6a -> 6111f012... (byte-identisch)
repro: combinatorics-lean/mds-q9: python3 tools/import_certs.py --check && python3 -I tools/gen_chain.py --check && lake exe cache get && lake build (build.txt sha256 d303ac02a64caf7709804c19146acdcdc8fdc9afd6ddcf92d3cdefb16a07b0c7)
decision_question: CI-Budget: Job 87:25 von 90 min. Workflow in mehrere Jobs teilen (Cache für .lake/build) oder timeout-minutes anheben? Vor dem nächsten Lean-Paket nötig.
decision_question: Stufe 5a wie im Folgeauftrag (Zählschritt für t = 7 prüfen, Messpunkt K7.1) oder direkt B5-B8 aus H4?
```
