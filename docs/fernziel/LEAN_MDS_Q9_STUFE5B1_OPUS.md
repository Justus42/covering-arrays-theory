# Lean MDS `q = 9`, Stufe 5b-1: `t = 7` ohne K7.1 (Zählschritt, K7.2, K7.3, gepackter Checker; Voraussetzung HP)

**Stand:** 23.12.2026, Claude (Opus). Auftrag „Claude Code (Opus 5.5, high) – Lean MDS q = 9, Stufe 5b-1 (t = 7 ohne K7.1: Zählschritt, K7.2, K7.3, gepackter Checker; Voraussetzung HP)“.

**Grundlage:**
- [`LEAN_MDS_Q9_STUFE5A_OPUS.md`](LEAN_MDS_Q9_STUFE5A_OPUS.md) (§§2–7, HANDOVER) mit Nachtrag 195 in `R3_TQ_ABNAHME_2_CLAUDE.md`
- [`LEAN_MDS_Q9_STUFE4B_OPUS.md`](LEAN_MDS_Q9_STUFE4B_OPUS.md) §3
- `scripts/fernziel/lean_mds_q9_stufe5a/`
- Entscheidungen E1 (Zählschritt statt K7.4/K7.5), E2 (Zählschritt per Suche), E4 (`Elab.async false`), E6 (5b-1 vor 5b-2). K7.1 gehört nicht zu diesem Paket.

**Lean-Teil:** `Justus42/combinatorics-lean`, Ordner `mds-q9/`, Branch `claude/wonderful-fermat-307wvy`: Teil A in Commit `73bc0ad` (Schritte 1 und 2), Teil B in Commit `f2ce219` (Schritte 3–5), CI-Shards `0c4f7c5`, `--check` `b27443a`, Zählsatz geteilt `b450e0d`; PR [Justus42/combinatorics-lean#22](https://github.com/Justus42/combinatorics-lean/pull/22).

**Exporter:** dieses Repo, `scripts/fernziel/lean_export/`, Branch `claude/wonderful-fermat-307wvy`, Commit `090e363` (Schritte `k7a`, `k7b`, `k7n`; Quelle von `certs/k7a.json`, `k7b.json`, `k7n.json`).

## Ergebnis in Kürze

- **Alle fünf Sätze bewiesen**, die vier Kettensätze unter der ausgeschriebenen Hypothese H7 (Klassifikation der `(7, 9³, 5)`-Codes, Ergebnis von K7.1): K7.2, K7.3, Zählschritt (Radius ≤ 3, Kandidaten 472 392 / 0 / 0) und „kein `(11, 9⁷, 5)`-Code“. Axiome nur `propext`, `Classical.choice`, `Quot.sound`; kein `sorry`, kein `native_decide`.
- **CI grün auf dem letzten Commit `b450e0d`:** Lauf 51275631254 (alle Shards neu gebaut, 89 min). Davor Lauf 51245159600 auf `b27443a` (Shards aus dem Cache des Laufs 51220916469, in dem alle 16 Shards frisch grün gebaut wurden; Abschlussjob dort am 30-min-Limit gescheitert, siehe §6.2). **Frischer Lauf** 51250055088 (`fresh: true`, alles neu gebaut) ebenfalls grün: 95 min Wanduhr, kritischer Pfad Basis 12,0 + `k73-b` 64,1 + Abschluss 11,7 min.
- **CI-Aufteilung:** Der parallele CI-Auftrag (PR #14, Shards mit Cache) war beim Start dieses Pakets noch offen und ist inzwischen gemergt. Der Workflow ist **nicht** geändert; K7 steht in neun neuen Einträgen von `.github/lean-shards.json` (Verfahren aus `mds-q9/README.md`, Abschnitt CI). Frisch braucht der größte Shard (`k73-b`) 63,5–64,1 min.
- **Speicher:** jedes Modul ≤ 5,72 GiB (`K73/S1_0`, lokal gemessen, §5.3). Zwei Befunde waren dafür nötig: (1) `2 ^ C.L.length - 1` in jedem Segmentsatz ließ den Kernel die ganze gepackte Kandidatenliste je Satz entpacken (bei 104 976 Kandidaten +2,0 GiB und rund 13 s je Satz); als Literal `2 ^ 104976 - 1` fallen beide weg. (2) Die Spaltenmasken über 104 976 Kandidaten und die 4-Bit-Tabellen über 59 049 Wörter werden in Scheiben geprüft (`Slice16.lean`).
- **Schritte 1 und 2 (Teil A):** `Elab.async false` überall; K6 im damaligen Ein-Job-Workflow 83:34 → 64:57 min Build. Gepackter Checker `union_solsP` bewiesen, an K6.2 6,6-mal schneller im Kernel; in K7 nicht eingesetzt (§6.4).

## 1. Stand je Satz

Neue Sätze in `Additional.lean`. Ihre Aussagetexte sind in `tools/compare_statements.py` festgeschrieben (Prüfung 8; 10 neue Selbsttest-Änderungen).

| Satz | Aussage | Stand |
|---|---|---|
| `MdsQ9.isCode_rep3_5` | `∀ p < 6, IsCode (Chain.rep3_5 p) 729 5` | **bewiesen** (ohne Hypothese) |
| `MdsQ9.equiv_t4_5_of_H7` | `H7 → ∀ Y : Finset (Fin 8 → Fin 9), IsCode Y (9 ^ 4) 5 → ∃ q < 6, CodeEquiv Y (Chain.rep4_5 q)` | **bewiesen** unter H7 (K7.2) |
| `MdsQ9.equiv_t5_5_of_H7` | `H7 → ∀ Z : Finset (Fin 9 → Fin 9), IsCode Z (9 ^ 5) 5 → ∃ r < 3, CodeEquiv Z (Chain.rep5_5 r)` | **bewiesen** unter H7 (K7.3) |
| `MdsQ9.radius_t6_5_of_H7` | `H7 → ∀ Y : Finset (Fin 10 → Fin 9), IsCode Y (9 ^ 6) 5 → ∀ u, ∃ y ∈ Y, hammingDist u y ≤ 3` | **bewiesen** unter H7 (Zählschritt) |
| `MdsQ9.no_code_eleven_t7_of_H7` | `H7 → ∀ C : Finset (Fin 11 → Fin 9), ¬ IsCode C (9 ^ 7) 5` | **bewiesen** unter H7 (K7 ohne K7.1) |

H7 steht in jedem Aussagetext ausgeschrieben, wie B5 bei K6:

```lean
(∀ X : Finset (Fin 7 → Fin 9), IsCode X (9 ^ 3) 5 → ∃ p < 6, CodeEquiv X (Chain.rep3_5 p))
```

H7 ist das Ergebnis von K7.1 (Klassifikation der `(7, 9³, 5)`-Codes, 6 Vertreter `n07k3-01 … 06`) und wird in Stufe 5b-2 bewiesen. `Chain.rep3_5 r = ofList 7 (rep3_5L.getD r [])` steht in `MdsQ9/Chain/Reps35.lean` (Wortlisten als Literale), `rep4_5` und `rep5_5` in `Reps45.lean` und `Reps55.lean` als gepackte Zahlen (`unpackL 32 1024 (jn [0x…])`, §3.1). `compare_statements` prüft:

- die Definitionen von `rep3_5`, `rep4_5`, `rep5_5` und die Listen `rep*_5L`;
- dass jede Liste genau die Wörter des Codes im Export enthält: `n07k3-*` in `certs/k7a.json`, `n08k4-*` in `k7a.json` und `k7b.json` (identisch), `n09k5-*` in `k7b.json` und `k7n.json` (identisch). Für die gepackten Listen dekodiert es die Hex-Literale und prüft die Reihenfolge der Blöcke im balancierten Verbund.

Zuordnung (Exporter, BLISS-Zertifikate; stimmt mit den `shortenings` des Datensatzes):

| Schritt | `q` | Code | Kandidaten | Vereinigung (Knoten) | Lösungen | Klassen der Fortsetzungen |
|---|---|---|---|---|---|---|
| K7.2 | 0 | `n07k3-01` | 46 656 | 46 758 | 8 | `n08k4-05` (7×), `n08k4-01` |
| K7.2 | 1 | `n07k3-02` | 29 160 | 29 158 | 5 | `n08k4-02` (3×), `n08k4-05` (2×) |
| K7.2 | 2 | `n07k3-03` | 0 | – | – | – |
| K7.2 | 3 | `n07k3-04` | 34 992 | 34 987 | 6 | `n08k4-03`, `-05`, `-04` (je 2×) |
| K7.2 | 4 | `n07k3-05` | 13 608 | 11 663 | 2 | `n08k4-06` (2×) |
| K7.2 | 5 | `n07k3-06` | 6 480 | 1 (tote Wurzel) | 0 | – |
| K7.3 | 0, 3, 4 | `n08k4-01`, `-04`, `-05` | 0 | – | – | – |
| K7.3 | 1 | `n08k4-02` | 104 976 | 104 975 | 2 | `n09k5-01` (2×) |
| K7.3 | 2 | `n08k4-03` | 52 488 = benötigt | erzwungen | 1 | `n09k5-02` |
| K7.3 | 5 | `n08k4-06` | 52 488 = benötigt | erzwungen | 1 | `n09k5-03` |
| Zählschritt | 0, 1, 2 | `n09k5-01`, `-02`, `-03` | 472 392 / 0 / 0 (`s = 5`) | – | – | Schranke `9⁶ − 9⁵ = 472 392` |

Jede Schicht-Zerlegung der K7.2-Lösungen hat 5 866–5 903 Knoten, die von K7.3 52 522–52 529.

`#print axioms` (lokaler Build und CI-Axiom-Gate, `Checks.lean`; die 24 älteren Sätze unverändert mit denselben drei Axiomen; die einzigen `sorry` sind die zwei Aussagen in `Challenge.lean`, pending wie bisher):

```
'MdsQ9.isCode_rep3_5' depends on axioms: [propext, Classical.choice, Quot.sound]
'MdsQ9.equiv_t4_5_of_H7' depends on axioms: [propext, Classical.choice, Quot.sound]
'MdsQ9.equiv_t5_5_of_H7' depends on axioms: [propext, Classical.choice, Quot.sound]
'MdsQ9.radius_t6_5_of_H7' depends on axioms: [propext, Classical.choice, Quot.sound]
'MdsQ9.no_code_eleven_t7_of_H7' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## 2. Beweis in Lean

`MdsQ9/Chain/T7.lean`, wie K6 in `T6.lean`:

**K7.2, `equiv_t4_5_of_H7`.** Sei `Y` ein `(8, 9⁴, 5)`-Code. Seine Verkürzung ist ein `(7, 9³, 5)`-Code, nach H7 äquivalent zu einem `rep3_5 p`; mit `σ, π` dieser Äquivalenz ist die Verkürzung von `Y.image (extMap σ π)` gleich `rep3_5 p`. Dann je `p` (`Cert/K72/All.lean`, `species`):
- **Kandidaten** (`Cert/K72/C<p>`, Ast-Sätze in `C<p>b0 … b2`, Checker `CandS`, `s = 3`).
- `p = 2`: keine Kandidaten (`no_speciesN`).
- `p = 5`: Die Wurzel der Vereinigung hat keine Kinder und ist keine Lösung (`U5`, `E5`): Es gibt keinen solchen Code.
- sonst **Vereinigung** (`U<p>`, Segmente in `U<p>s*`, `union_solsC`) und je Lösung **Schichten und Iso** (`S<p>_<i>`, Segmente `S<p>_<i>s0`, `E<p>`, `equiv_of_layersC`).

**K7.3, `equiv_t5_5_of_H7`.** Dasselbe eine Stufe höher (`Cert/K73/`), mit dem 4-Bit-Kandidatenchecker nach zwei Ziffern (`cand16`, 81 Ast-Sätze je Klasse). Für `n08k4-03` und `n08k4-06` ist die Kandidatenzahl gleich der benötigten Zahl `9⁵ − 9⁴`: `prefN_forced` zeigt, dass jede Fortsetzung alle Kandidaten benutzt, ohne Suchbaum (`E2`, `E5`). Für `n08k4-02` sucht `U1` über 104 976 Kandidaten: 1 314 Segmente zu höchstens 80 Knoten in 27 Modulen `U1s*` (26 gemeinsame Zustände in `U1`, 28 Sätze `cl<j>`). Suchzustände, die nur ein Segment-Modul braucht, stehen in diesem Modul; jedes Modul schließt seine Einstiegssegmente in Sätzen `cl<j>` ab (unter der Annahme, dass die Zustände der Nachbarmodule abgeschlossen sind), `E1` verkettet die 27 Sätze (`local_tree`, §5.2). Schichtsegmente ≤ 200 Knoten.

**Zählschritt, `radius_t6_5_of_H7`.** `radius_of_count` mit `n = 9`, `t = 5`: Jede Schicht eines `(10, 9⁶, 5)`-Codes ist ein `(9, 9⁵, 5)`-Code, nach K7.3 äquivalent zu `rep5_5 r`; die Kandidatenzahl ist invariant (`card_candSet_equiv`) und für `rep5_5 r` höchstens `472 392` (`Cert/K7N/N<r>`, `count`, über `card_candSet_le` und `cand16_4`).

**K7, `no_code_t7_of_H7`.** `no_code_of_radius` mit `n = 10`, `t = 6`.

**`isCode_rep3_5`** (`Chain/Reps35Ok.lean`): ohne paarweisen Vergleich (der brauchte über 11 GiB, §6): Für jedes der 35 Spaltentripel ist die Konfliktmaske jedes Worts genau das Wort selbst (`confSelf`, `pairwise_of_confSelf`), also stimmen zwei Wörter in höchstens 2 Koordinaten überein.

## 3. Neue Bausteine

### 3.1 Teil A: `Elab.async false` und gepackter Cover-Checker

- **`Elab.async false`** (E4): `tools/gen_chain.py` setzt `set_option Elab.async false` in jedes erzeugte Zertifikatsmodul (K4–K7 und die Vertreterlisten). Jede Deklaration wird zu Ende geprüft, bevor die nächste beginnt; der Kernelspeicher eines `decide +kernel` wird am Ende der Deklaration frei.
- **Gepackter Cover-Checker** (`Chain/Packed.lean`): Ecke von Kandidat `v` an Bit `4v + 3`, Konfliktmaske über 4-Bit-Zähler (`confP`), Satz `union_solsP` (Variante von `union_solsC`, Beweis über die Spezifikation der Zähler). An K6.2 gemessen (§5.2), in den Zertifikaten von K7.2/K7.3 noch nicht verwendet (§6).

### 3.2 Teil B

- **`cand16_4`** (`Chain/Cand16.lean`): Kandidaten der 4-Bit-Suche geteilt nach den ersten **vier** Ziffern (6 561 Ast-Sätze je Klasse, 243 je Modul `N<r>_<v>_<k>`; Liste der Kandidaten `Ls[v][w]` je Präfix).
- **Gepackte Listen** (`Chain/Forced.lean`): `unpackL B k P` (Wörter zu `B` Bit), `recsOf` (Suchbaum-Records als Zahlen), `jn` (lange Literale in Stücken zu `2¹⁴` Bit, balanciert verbunden: Der Elaborator liest lange Literale in quadratischer Zeit). Prüfungen langer Listen blockweise: `packChk_append`, `filterBits_append_of`, `ascChk_append` (Sortierung, für `nd`), `all_append_of`.
- **Erzwungene Vereinigung** (`prefN_forced`): Hat ein Code genau so viele Kandidaten, wie eine Fortsetzung braucht, liegen die Präfixe jeder Fortsetzung unter den Kandidaten und sind ebenso viele, also alle.
- **Tabellen in Scheiben** (`Chain/Slice16.lean`): `slice16` setzt zwei benachbarte Ausschnitte `X / 16^o % 16^n` einer Tabelle zusammen, für jedes `f` mit `f (A ++ B) = f A + 16^|A| · f B` (`tab16`, `top16`, `root16`). Die Tabellen des Zählschritts (59 049 Wörter) werden so je Block (1 024 Wörter) und Zeile geprüft und entlang des balancierten Blockbaums von `rep5_5 r` zusammengesetzt (Auftrag Schritt 3: „Tabellenprüfung als balancierter Baum“). `bitChkRow_append_of`: dieselbe Teilung für die Spaltenmasken von `U1` (104 976 Kandidaten).
- **Codeprüfung über Konfliktmasken** (`confSelf`, `pairwise_of_confSelf`, für `isCode_rep3_5`).
- **Erzeuger** (`tools/gen_chain.py`, `generate7`): schreibt `Chain/Reps35*.lean`, `Reps45*.lean`, `Reps55*.lean` und 308 Module in `Cert/K72/` (99, 29 MB), `K73/` (121, 86 MB), `K7N/` (88, 20 MB). Beim Erzeugen simuliert er jeden Checker (Kandidatensuche, Knotenprüfungen der Segmente, Schichten, Iso, Sortierung der Blöcke; 14 min). `--check` (CI) vergleicht byteweise und lässt die Simulationen aus, deren einziges Ergebnis eine Zusicherung ist (3 min statt 16 min, §6.2).

### 3.3 Pipeline

1. `export.py k7a`, `k7b`, `k7n` (dieses Repo, Commit `090e363`) schreiben `out/k7a.json` (11,0 MB, SHA-256 `5bd666d5…`), `out/k7b.json` (18,3 MB, `5e9377b7…`) und `out/k7n.json` (6,3 MB, `cd21f186…`). Klassen und Iso über BLISS (igraph); nauty scheiterte an den dünnen Graphen der `(9, 9⁵, 5)`-Codes. `k7n` lief nach der letzten Exporter-Änderung erneut und ist byte-identisch.
2. `tools/import_certs.py --commit 090e363 k7a k7b k7n`.
3. `tools/gen_chain.py` (14 min) und `--check` in der CI (3 min).

## 4. Messungen (Exporter)

| Schritt | Code | Kandidaten | Knoten der Kandidatensuche |
|---|---|---|---|
| K7.2 | `n07k3-01 … 06` | 46 656 / 29 160 / 0 / 34 992 / 13 608 / 6 480 | 123 292 / 88 300 / 73 720 / 105 796 / 83 116 / 79 876 |
| K7.3 | `n08k4-01 … 06` | 0 / 104 976 / 52 488 / 0 / 0 / 52 488 | 269 811 / 532 251 / 374 787 / 322 299 / 322 299 / 433 107 |
| Zählschritt | `n09k5-01 … 03` | 472 392 / 0 / 0 | 3 372 354 / 1 955 178 / 2 060 154 |

Die Knotenzahlen des Zählschritts stimmen bis auf die Zählweise der Blätter mit STUFE5A §2.2 (3 373 083 / 1 955 907 / 2 060 883).

## 5. Kernelzeiten und Speicher

Lokal: Cloud-Container, 4 Threads, 15 GiB, Lean 4.35.0 + Mathlib v4.35.0. Modulzeit = Wanduhr eines Moduls in `lake build` (Elaboration und Kernel; 2–4 Module parallel). RSS = Spitzenwert (`VmHWM`) des Lean-Prozesses, alle 0,5 s gelesen.

### 5.1 Teil A (Schritte 1 und 2)

**`Elab.async false`, K6** (Commit `73bc0ad`):

| | vorher | nachher |
|---|---|---|
| CI (damals ein Job, 90 min), Build-Schritt mds-q9 | 83:34 min (Lauf 51052746247) | 64:57 min (Lauf 51141255288) |
| CI, ganzer Job | 87:25 min | 68:19 min |
| RSS `K62/U1s0` | 5,06 GiB | 4,59 GiB |
| RSS `K62/N0_0` | 4,76 GiB | 3,54 GiB |
| RSS `K6/S01_0` | 3,51 GiB | 3,48 GiB |
| RSS `K6/C00` | 4,22 GiB | 4,15 GiB |

Im heutigen Shard-Workflow bauten die K4–K6-Shards frisch (Lauf 51220916469): `k5` 11,6, `k6-a` 10,7, `k6-b` 14,6, `k6-c` 13,6, `k62-a` 15,2, `k62-b` 10,0, `k62-n` 16,2 min.

**Gepackter Checker an K6.2** (`U1`, Segmente 0–7, 2 400 Records, je Segment ein Satz):

| | heutiger Checker (`ecTo`) | gepackt (`ecToP`) |
|---|---|---|
| Kernel | 60,56 s (25,2 ms/Knoten) | 9,24 s (3,85 ms/Knoten), Faktor 6,6 |
| Elaboration | 8,7 s | 8,1 s |
| CPU gesamt | 81,5 s | 31,1 s |

### 5.2 Teil B: Modulzeiten je CI-Shard

| Shard | Module | lokale Modulzeit (Summe) | größtes Modul | CI frisch (Läufe 51220916469 / 51250055088) |
|---|---|---|---|---|
| `k72-a` (Spezies `n07k3-01`) | 30 | 85,5 min | `U0s2` 461 s | 22,8 / 21,1 min |
| `k72-b` (`-02`, `-03`) | 26 | 42,2 min | `U1s1` 261 s | 16,5 / 12,4 min |
| `k72-c` (`-04 … -06`) | 42 | 68,2 min | `U3s1` 279 s | 22,9 / 23,9 min |
| `k73-a` (`n08k4-01`, `-04`, `-05`) | 15 | 23,8 min | `C4b0` 198 s | 11,4 / 11,2 min |
| `k73-b` (`n08k4-02`) | 63 | rund 150 min | `S1_0` 745 s | 63,5 / 64,1 min (Limit 120) |
| `k73-c` (`-03`, `-06`, erzwungen) | 42 | 87,8 min | `S2_0` 483 s | 28,0 / 25,3 min |
| `k7n-0` (`n09k5-01`) | 29 | 111,0 min | `N0R` 443 s | 36,0 / 48,3 min |
| `k7n-1` (`n09k5-02`) | 29 | 73,3 min | `N1R` 433 s | 23,1 / 23,2 min |
| `k7n-2` (`n09k5-03`) | 29 | 69,5 min | `N2R` 443 s | 25,8 / 28,0 min |

Zusammen rund 710 Modul-Minuten (11,9 h) lokal. Basis (alle `Chain`-Module, immer frisch) 10,8–12,0 min, Abschluss 11,5–11,7 min (davon Text-Gates 6,2 min). Wanduhr: mit Cache 28,8 min (Lauf 51245159600), frisch 95 min (Lauf 51250055088, mit Wartezeit auf Läufer).

Je Knoten (Modulzeit / Knoten, mit Elaboration): K7.2-Vereinigung rund 25 ms (46 656 Kandidaten), K7.3-Vereinigung `U1s*` rund 30 ms (104 976 Kandidaten, 4 000 Knoten in rund 2 min), K7.3-Schichten rund 20 ms (52 522 Ecken). Zählschritt: 243 Ast-Sätze je Modul `N<r>_<v>_<k>` in 130–250 s.

**Befund Länge als Literal.** Ein Segmentsatz mit `patMask M (2 ^ C1.L.length - 1)` lässt den Kernel `C1.L` (104 976 gepackte Wörter, `unpackL` über `jn`) in jedem Satz neu auswerten. Gemessen an einem Segment-Modul von `U1`:

| Variante | 1 Segment (80 Knoten) | 10 Segmente |
|---|---|---|
| `2 ^ C1.L.length - 1` | 22,2 s, 5,82 GiB | 159,8 s, 5,82 GiB |
| `2 ^ 104976 - 1` | 9,2 s, 3,83 GiB | 29,6 s, 3,83 GiB |
| nur Importe | 7,7 s, 3,27 GiB | |

In K7.3 stehen deshalb in allen Segmentsätzen (Vereinigung und Schichten) die Literale; `E<q>` schreibt einmal mit `C.len` bzw. `S.len` um. K7.2 benutzt noch `C.L.length` (Module bis 461 s, RSS bis 5,51 GiB; Umstellung spart dort rund die Hälfte der Zeit, §8). Ob die Messgerüste aus STUFE5A (13,5 / 21,8 ms je Knoten) diesen Anteil enthielten, habe ich nicht geprüft.

### 5.3 Speicher (RSS) je Modul

Spitzen-RSS je Modulgruppe, 317 Module (alle K7-Module und die neuen `Chain`-Module). „Neu“: einzeln mit `lake env lean` gemessen (je 2 parallel) am Stand des PR; sonst Höchstwert aus den lokalen Gesamtbauten. Neu gemessen habe ich jedes Modul, das in einem früheren Bau über 4,5 GiB lag oder das sich danach geändert hat.

| Gruppe | Module | größte RSS (GiB) | Modul | davon neu gemessen |
|---|---|---|---|---|
| K7.2 Kandidaten `C<q>`, `C<q>b<i>` | 24 | 4,75 | `C0b2` | 24 |
| K7.2 Vereinigung `U<q>` | 6 | 5,51 | `U0` | 1 |
| K7.2 Segmente `U<q>s<i>` | 21 | 5,19 | `U0s7` | 6 |
| K7.2 Schichten `S<q>_<i>`, Segmente | 21 + 21 | 3,39 / 3,77 | `S0_7` / `S4_1s0` | – |
| K7.2 `E<q>`, `All` | 6 | 2,82 | `E0` | – |
| K7.3 Kandidaten | 24 | 3,80 | `C1b1` | – |
| K7.3 Vereinigung `U1` | 6 | 4,50 | `U1` | 1 |
| K7.3 Segmente `U1s<i>` | 27 | 3,84 | `U1s7` | 27 |
| K7.3 Schichten `S<q>_<i>` | 4 | **5,72** | `S1_0` | 4 |
| K7.3 Schichtsegmente | 56 | 4,32 | `S5_0s7` | 28 |
| K7.3 `E<q>`, `All` | 4 | 2,87 | `E1` | – |
| Zählschritt Ast-Sätze `N<r>_<v>_<k>` | 81 | 3,46 | `N0_7_1` | – |
| Zählschritt Tabellen `N<r>R` | 3 | 3,49 | `N2R` | 3 |
| Zählschritt `N<r>`, `All` | 4 | 3,43 | `N0` | 3 |
| `Chain/Reps55Ok` | 1 | 5,12 | | 1 |
| übrige `Chain` (`Reps35Ok`, `Slice16`, `Reps35`, `T7`, …) | 8 | 3,81 | `Reps35Ok` | 1 |

**Alle Module ≤ 5,72 GiB.** Nicht-K7-Module: unverändert gegenüber Teil A (größtes `K62/U1s0` 4,59 GiB).

**Bei der Schlussmessung gefunden und behoben:** `K7N/N0` brauchte 7,15 GiB. Ursache war der Satz `len` (472 392 Kandidaten in einem `decide +kernel`). Jetzt zählt je Teilliste ein Satz `cnt_<v>_<w>`, `len` setzt die 81 Zahlen mit `norm_num` zusammen: 3,43 GiB bei gleicher Zeit (30 s). In den CI-Läufen war das Modul grün (Läufer mit 16 GiB); die Läufe in §5.2 sind vor dieser Änderung. Der Lauf 51275631254 auf `b450e0d` (PR, alle Shards neu gebaut, weil sich `gen_chain.py` änderte) ist grün: 89 min Wanduhr, `k73-b` 62,1, `k7n-0` 45,3, `k7n-1` 26,3, `k7n-2` 27,9 min, Abschluss 8,2 min.

## 6. Abweichungen vom Auftrag

### 6.1 CI: Shards statt Workflow-Änderung

Beim Start dieses Pakets war der parallele CI-Auftrag (`claude/brave-albattani-28jduz`) nicht gemergt; `t = 7` passte nicht in den damaligen Ein-Job-Workflow (90 min). Ich hätte das gemeldet. Während der Arbeit wurde PR #14 gemergt (22.12., 19:00 UTC): Shards mit Cache über `.github/lean-shards.json`. Ich habe `main` in den Branch gemergt und nach dem Verfahren aus `mds-q9/README.md` (Abschnitt CI, „Adding a shard … nothing else changes“) neun Einträge ergänzt; `scripts/lean-ci-plan.py summary` prüft Überschneidungen und Querimporte. `.github/workflows/lean.yml` und die Actions sind unverändert. `k73-b` hat ein Zeitlimit von 120 min (frisch 63,5 min; Höchstwert laut README 240).

### 6.2 `gen_chain.py --check` ohne reine Zusicherungen

Der Abschlussjob hat 30 min Limit (Workflow, nicht geändert); seine Text-Gates rufen `gen_chain.py --check` auf. Mit `t = 7` dauerte das 16 min lokal und überschritt in der CI das Limit (Lauf 51220916469, Abschluss nach 35 min abgebrochen; der frühe Gate-Job desselben Laufs wurde vom Runner beendet, „shutdown signal“, bei 3,2 GiB Spitzenspeicher des Erzeugers kein Speicherproblem). Jetzt überspringt `--check` die Simulationen, deren einziges Ergebnis eine Zusicherung ist: die Knotenprüfungen (`ec.node`) beim Zerlegen der Suchbäume und die Suche des Zählschritts (`sim_dfs16_4`; die Teilung der Kandidaten nach vier Ziffern wird direkt aus `L` gebildet). Die Ausgabe hängt davon nicht ab; der Lean-Kernel prüft dasselbe. Beim Erzeugen (ohne `--check`) laufen alle Simulationen weiter (14 min; zuletzt am Stand `b27443a`: 628 Dateien unverändert, keine Zusicherung verletzt). Die Musterprüfung der K7-Vereinigungen nutzt jetzt Spaltenmasken wie `noHitM` statt eines Laufs über alle Wörter.

### 6.3 Segmentgröße und Zustände bei K7.3

Auftrag: Segmente ≤ 200 Knoten bei K7.3. Die Vereinigung von `n08k4-02` hat 80 Knoten je Segment, die Schichten 200. Mit 80 Knoten hätte `U1` rund 1 300 Zustände zu je 2 × 104 976 Bit (rund 45 MB Quelle); deshalb stehen die Zustände, die nur ein Segment-Modul braucht, in diesem Modul (`local_tree`, `local_cl_text`, `local_closed` in `gen_chain.py`). `U1` schrumpfte von 17,6 auf 3,6 MB.

### 6.4 Gepackter Checker nicht in K7

`union_solsP` ist bewiesen und an K6.2 gemessen (Faktor 6,6 im Kernel). Die Zertifikate von K7.2/K7.3 nutzen weiter `ecTo`/`union_solsC`: Nach den Befunden aus §5.2 passt `t = 7` ohne K7.1 mit dem heutigen Checker in die CI (größter Shard 63,5 min). Für K7.1 (5b-2) ist der gepackte Checker nötig (E3).

### 6.5 Weitere

- **Exporter:** Klassen und Isomorphismen über BLISS (python-igraph) statt nauty: `pynauty` scheiterte an den Graphen der `(9, 9⁵, 5)`-Codes. Der Docstring von `export.py` nennt noch nur numpy und pynauty (nicht geändert, sonst ändert sich der Exporter-Hash im Manifest).
- **Gepackte Daten:** `rep4_5`, `rep5_5`, Kandidatenlisten und Records stehen als gepackte Zahlen im Quelltext (`unpackL`, `recsOf`, `jn`), sonst wären die Module für Elaborator und Git zu groß. `compare_statements` dekodiert die Vertreter.
- **`nd`/`lt` blockweise:** Die Sortierung von 35 000 Kandidaten in einem Satz brauchte rund 3 GiB zusätzlich (`K72/C3` 7,0 GiB); jetzt je Block (`ascChk_append`).
- **`isCode_rep3_5`** über Konfliktmasken; der direkte paarweise Vergleich der 729 Wörter brauchte über 11 GiB.
- **Lokaler Gesamtbau:** Der Container wurde zweimal während `lake build` mit 4 parallelen Modulen neu gestartet; die letzten Bauten liefen mit `LEAN_NUM_THREADS=2`.
- **Teil B ohne Zwischen-PR:** Teil A (Schritte 1 und 2) und Teil B liegen im selben Branch und PR.

## 7. KI-Transparenz (RULES §8)

`formalization.yaml` (`tool_setup`) nennt für Stufe 5 Teil 1: den Zählschritt statt K7.4/K7.5 mit `cand16_4`, die erzwungene Vereinigung (`prefN_forced`), die gepackten Listen und Records mit den blockweisen Prüfungen, die Codeprüfung über Konfliktmasken, die Prüfung der Tabellen und Masken in Scheiben (`Slice16.lean`), den gepackten Cover-Checker (`union_solsP`, gemessen, noch nicht verwendet), den Export `certs/k7a.json`, `k7b.json`, `k7n.json` (Klassen über BLISS) und den Erzeuger. Alle stammen von Claude (Opus-Sitzung); die Lean-Dateien schrieb Claude Code, gebaut mit Lean 4.35.0 und Mathlib v4.35.0. Dazu `description`, `status`, `fidelity` (H7 als Hypothese, `rep4_5`/`rep5_5` als gepackte Wortlisten, von `compare_statements` dekodiert) und ein `alignment`-Eintrag für `no_code_eleven_t7_of_H7`.

## 8. Offene Punkte und Reproduktion

**Offen:**

1. **K7.1** (Stufe 5b-2): H7 ist Hypothese.
2. **K7.2 auf Literal-Längen umstellen** (`local_u`-Weg aus `chain7` auch für K7.2): spart rund die Hälfte der K7.2-Modulzeit und senkt die RSS; erzwingt einen Neubau von K7.2.
3. **Gepackter Checker** in den Zertifikaten (für K7.1 nötig).
4. Der Generator wird groß (`gen_chain.py` rund 3 300 Zeilen, Ausgabe 135 MB für K7). Ein eigener Erzeuger für K7.1 (STUFE5A: C-Erzeuger) ist sinnvoll.
5. Docstring von `export.py` (igraph) beim nächsten Exporter-Paket nachziehen.

**Reproduktion:**

```text
# Exporter (covering-arrays-theory, Commit 090e363)
cd scripts/fernziel/lean_export && python3 export.py k7a && python3 export.py k7b && python3 export.py k7n
# Lean (combinatorics-lean, mds-q9)
python3 tools/import_certs.py --repo <covering-arrays-theory> --commit 090e363 k7a k7b k7n
python3 tools/gen_chain.py          # erzeugen, alle Simulationen (14 min)
python3 tools/gen_chain.py --check  # CI (3 min)
python3 tools/compare_statements.py && python3 tools/compare_statements.py --self-test
lake build                          # lokal rund 12 h Modulzeit für K7; CI mit Shards
```

## Folgeauftrag (Stufe 5b-2)

> **Claude Code (Opus, high) – Lean MDS q = 9, Stufe 5b-2 (K7.1: Klassifikation der `(7, 9³, 5)`-Codes, gepackter Checker mit Wurzel-Symmetrie; Voraussetzung HP)**
>
> **Grundlage:** `docs/fernziel/LEAN_MDS_Q9_STUFE5B1_OPUS.md` (§§5–8, HANDOVER), `LEAN_MDS_Q9_STUFE5A_OPUS.md` §3 und §6 (W2), `mds-q9/README.md` (Abschnitt CI).
>
> **Schritte:**
> 1. Messpunkt neu: K7.1-Segmente mit Literal-Längen (§5.2) und gepacktem Checker (`union_solsP`) im Kernel mit Mathlib messen; E3 bestätigen oder korrigieren.
> 2. Wurzel-Symmetrie: Lemma „jede Lösung ist Bild einer Lösung mit Wurzelzeile aus der Vertreterliste“; Aussage von K7.1 als „äquivalent zu einem der 6 Vertreter“.
> 3. Erzeuger für K7.1 (getrennt von `gen_chain.py` oder als eigener Teil), Pilot `EWmax5:6/-2`, dann K7.1 in Shards (rund 30, `lean-shards.json`).
> 4. H7 beweisen und `no_code_eleven_t7` ohne H7 (nur noch unter HP) festschreiben; K7.2 auf Literal-Längen umstellen, wenn die Shards ohnehin neu bauen.
>
> **Regeln:** wie 5b-1 (kein `sorry` außer pending, kein `native_decide`, nur `propext`/`Classical.choice`/`Quot.sound`, ≤ 6 GiB RSS je Modul, KI-Transparenz in `formalization.yaml`, nichts einreichen). Workflow nicht ändern; neue Shards über `lean-shards.json`. Jedes Paket endet mit grüner CI.
>
> **Lieferung:** PR in combinatorics-lean, Bericht `docs/fernziel/LEAN_MDS_Q9_STUFE5B2_OPUS.md`.

## HANDOVER

```text
branch: claude/wonderful-fermat-307wvy (combinatorics-lean und covering-arrays-theory)
commit: combinatorics-lean b450e0d (Teil A 73bc0ad, Teil B f2ce219, CI-Shards 0c4f7c5, --check b27443a); covering-arrays-theory 090e363 (Exporter) + Bericht
pr: https://github.com/Justus42/combinatorics-lean/pull/22
target: mds-q9 Stufe 5b-1: t = 7 ohne K7.1 (Zählschritt, K7.2, K7.3, gepackter Checker), Voraussetzung HP
ergebnis: bewiesen isCode_rep3_5; unter H7: equiv_t4_5_of_H7 (K7.2), equiv_t5_5_of_H7 (K7.3), radius_t6_5_of_H7 (Zählschritt, 472 392 / 0 / 0), no_code_eleven_t7_of_H7
ergebnis: Axiome nur propext, Classical.choice, Quot.sound; kein neues sorry, kein native_decide
ergebnis: Elab.async false überall (K6 Build 83:34 -> 64:57 min); union_solsP bewiesen, an K6.2 Kernel x6,6, in K7 nicht eingesetzt
ergebnis: CI grün auf b450e0d: 51275631254 (alle Shards neu, 89 min; k73-b 62,1 min); davor b27443a: 51245159600 (Cache), 51250055088 (frisch); RSS <= 5,72 GiB je Modul (K73/S1_0)
live_record: kein Palomar-Eintrag (nichts eingereicht)
run_log_last3: (unverändert, Auftrag) 2026-12-22 LIT-SATZ-K-DOT | 2026-12-22 LIT-SATZ-K-DOT-2 | 2026-12-22 LIT-E-GDR
gate_status: CI grün (plan, gates, base, 16 Shards, final); compare_statements + --self-test, import_certs --check, gen_chain --check, check-lean-sources grün
files: combinatorics-lean mds-q9: Chain/{Packed,Forced,Slice16,Reps35*,Reps45*,Reps55*,T7}.lean, Cand16 (cand16_4), Cert/{K72,K73,K7N}/ (308 Module, 135 MB), certs/k7{a,b,n}.json, tools/{gen_chain,compare_statements,import_certs}.py, Additional.lean, Checks.lean, formalization.yaml, README.md; .github/lean-shards.json (9 Einträge)
files: covering-arrays-theory: scripts/fernziel/lean_export/ (k7a, k7b, k7n), docs/fernziel/LEAN_MDS_Q9_STUFE5B1_OPUS.md; THEOREMS/RUN_LOG/STATUS/FERNZIEL unverändert; Workflow unverändert
deviations: CI über lean-shards.json statt Workflow (PR #14 inzwischen gemergt); gen_chain --check ohne reine Zusicherungen; K7.3-Vereinigung mit 80er-Segmenten und lokalen Zuständen; gepackter Checker nicht in K7; BLISS statt nauty; K7N/N0 len geteilt (7,15 -> 3,43 GiB)
unverified: RSS auf CI-Läufern (nur lokal gemessen); Kernelzeiten nur als Modulzeiten (Elaboration + Kernel); K7.2 mit Literal-Längen nicht gebaut
repro: export.py k7a/k7b/k7n (090e363); import_certs.py --commit 090e363 k7a k7b k7n; gen_chain.py; lake build (CI: Shards)
decision_question: K7.2 jetzt auf Literal-Längen umstellen (spart ~45 Modul-Minuten, erzwingt Neubau von k72-*) oder mit 5b-2?
decision_question: Freigabe Stufe 5b-2 (K7.1 mit gepacktem Checker und Wurzel-Symmetrie, ~30 Shards)?
```
