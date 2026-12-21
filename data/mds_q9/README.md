# Datensatz: MDS-Codes über einem Alphabet der Größe 9 mit `d ≥ 5`

[Deutsch](#deutsch) · [English](#english)

## Deutsch

### Inhalt

Alle 215 Äquivalenzklassen der `(n, 9^k, n−k+1)_9`-MDS-Codes mit `k ≥ 2` und `d = n−k+1 ≥ 5` aus der Tabelle [`MDS_Q9_TABELLE_CA_OPUS.md`](../../docs/fernziel/MDS_Q9_TABELLE_CA_OPUS.md) (Nr. 317/324/325/330), je mit einem Vertreter. Äquivalenz heißt: Spaltenpermutationen und Symbolpermutationen je Spalte. Jeder Code ist zugleich ein Orthogonal-Array `OA(9^k; k, n, 9)` vom Index 1 und ein Covering Array `CA(9^k; k, n, 9)`.

Klassen / davon linear / davon additiv (über GF(3)):

| `n` \ `k` | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|
| 6 | 96 / 2 / 5 | | | | |
| 7 | 56 / 1 / 4 | 6 / 3 / 4 | | | |
| 8 | 15 / 1 / 3 | 5 / 2 / 3 | 6 / 5 / 5 | | |
| 9 | 11 / 1 / 2 | 1 / 1 / 1 | 3 / 2 / 2 | 3 / 2 / 2 | |
| 10 | 7 / 1 / 2 | 1 / 1 / 1 | 1 / 1 / 1 | 3 / 2 / 2 | 1 / 1 / 1 |

Länge 11 gibt es für `d ≥ 5` nicht (Nr. 317–330; additiv auch Ball–Gamboa–Lavrauw, Thm. 16).

### Dateien

| Datei | Inhalt |
|---|---|
| `codes/<id>.txt.gz` | Wortliste, gzip. Entpackt: `9^k` Zeilen, je `n` Zahlen `0…8`, durch Leerzeichen getrennt, lexikographisch sortiert (Format `RULES.md` §2). `id = nNNkK-JJ`, z. B. `n07k3-03`; `JJ` nach `|Aut|` absteigend. |
| `classes.json` | je Klasse alle Angaben (Felder unten), maschinenlesbar |
| `classes.csv` | dieselben Angaben als Tabelle (ohne Zertifikate) |
| `check_mds_q9.py` | Prüfer (Python-Standardbibliothek, rund 200 Zeilen, unabhängig von den Suchprogrammen und von nauty) |
| `kontrollen.py` | Positiv- und Negativkontrollen des Prüfers |
| `abgleich_literatur.py` | Abgleich mit bekannten Fällen (BGL-Code, RS, Glynn, BGL Tab. 3/4) |
| `run_all.sh`, `output.txt` | Gesamtlauf und sein Protokoll |
| `SHA256SUMS` | Prüfsummen aller Dateien außer `output.txt` |
| `build/` | Erzeugung (braucht nauty und die Programme aus `scripts/fernziel/q9_tabelle_ca`); nicht Teil der Prüfung |

Felder in `classes.json`: `id`, `n`, `k`, `d`, `N`, `file`, `sha256_words` (SHA-256 der entpackten Liste), `traces_hash` (kanonischer Hash mit Traces, wie in der Tabelle; Präfix = Klassenname dort), `table_name`, `aut_traces` (`|Aut|`, Traces), `status` (`linear` / `additiv` = additiv, nicht linear / `nicht additiv`), `linear`, `additive`, `additive_reason_table`, `origin` (Quelle: Spezies, Kette), `representative` (woher die abgelegte Beschriftung stammt), `shortenings` / `punctures` (Klassen der Verkürzungen/Punktierungen mit Vielfachheit; bei mehr als 6561 Wörtern nur Symbol 0), `literature`, `invariant` (Invariante `G`, s. u.), `cert_nonadditive` bzw. `cert_nonlinear`.

**Beschriftung.** Lineare Klassen sind als GF(9)-linearer Code abgelegt, additive als GF(3)-linearer Code, jeweils in der Kodierung `s = a + 3b ↔ a + b·i` mit `i² = −1`. Der additive `(8, 9³, 6)_9`-Code ist wortgleich der Code von Ball–Gamboa–Lavrauw (arXiv:2012.06183v1, §6), der additive `(7, 9³, 5)_9`-Code dessen Punktierung an Spalte 0.

### Was der Prüfer belegt

Für jede Klasse:
1. Prüfsumme, Format, Parameter: `9^k` verschiedene Wörter der Länge `n`.
2. MDS: jede Projektion auf `k` Spalten ist bijektiv; damit `d = n−k+1`.
3. `linear`: die abgelegten Wörter bilden einen GF(9)-Unterraum der Dimension `k`. `additiv`: einen GF(3)-Unterraum.
4. `nicht additiv`: zwei Wörter mit verschiedener lokaler Invariante `L`. Ein additiver Code hat eine auf den Wörtern transitive Gruppe spaltentreuer Automorphismen (Translationen), also wäre `L` konstant. Daraus folgt auch „nicht linear“.
5. `additiv`, aber nicht linear: eine Verkürzung zu einem Netz (`k = 2`), dessen Invariante bei keinem der desarguesschen Netze vorkommt. Der Prüfer zählt dazu alle `m`-Teilmengen von `PG(1, 9)` auf.
6. Paarweise Nichtäquivalenz innerhalb jeder Zelle: verschiedener Additivitätsstatus (nach 3./4.) oder verschiedene Invariante `G`.

`L(x)` für ein Codewort `x`: Zu jeder `(k−1)`-Spaltenmenge `T` sei `N_T` die Menge der 9 Wörter, die mit `x` auf `T` übereinstimmen. Zwei solche „Geraden“ `N_T`, `N_T'` und zwei Spalten `e ≠ f` außerhalb `T ∪ T'` geben eine Schleife `N_T → N_T' → N_T` (gleiches Symbol in Spalte `e`, dann in Spalte `f`), also eine Permutation von `N_T`. `L(x)` ist die Multimenge über `T` der Multimengen (Zyklentyp, Vielfachheit) dieser Permutationen; `G` ist die Multimenge `{L(x)}` über alle Wörter (bei additiven Codes `L` nur am ersten Wort). Beides ist unter der Äquivalenz invariant. Bei den vier nicht additiven Klassen mit mehr als 729 Wörtern wird `G` nicht berechnet; sie sind in ihrer Zelle die einzige nicht additive Klasse.

### Was der Prüfer nicht belegt

- **Vollständigkeit.** Dass es keine weiteren Klassen gibt, beruht auf den Klassifikationsläufen Nr. 317/324/325/330 und den Eingangsdaten (Egan–Wanless, die vier projektiven Ebenen der Ordnung 9).
- `|Aut|` und die Traces-Hashes (nur bei der Erzeugung mit nauty/Traces berechnet).
- Die Herkunftsangaben (`origin`, `shortenings`, `punctures`).
- Literaturbezüge: Gezählt wird gegen BGL Tab. 3/4; der Abgleich setzt voraus, dass deren PΓL-Äquivalenz bei additiven MDS-Codes mit unserer Äquivalenz übereinstimmt (Begründung in `LITERATURWACHE_324_325_CHATGPT.md` §4.1).
- `G` trennt die vorhandenen Klassen. Gleiches `G` bei einem fremden Code beweist keine Äquivalenz.

### Aufruf

```bash
./run_all.sh > output.txt 2>&1          # ca. 10 min auf 4 Kernen; nur Python 3 (+ gcc für die Gegenprobe mit ca_verify)
python3 check_mds_q9.py                  # nur der Prüfer
zcat codes/n08k3-01.txt.gz | head        # ein Code
```

## English

### Contents

All 215 equivalence classes of `(n, 9^k, n−k+1)_9` MDS codes with `k ≥ 2` and `d = n−k+1 ≥ 5` from the table [`MDS_Q9_TABELLE_CA_OPUS.md`](../../docs/fernziel/MDS_Q9_TABELLE_CA_OPUS.md), one representative each. Equivalence means permuting columns and permuting symbols in each column. Each code is an orthogonal array `OA(9^k; k, n, 9)` of index 1 and a covering array `CA(9^k; k, n, 9)`. Class counts (classes / linear / additive over GF(3)) are in the table above. There is no code of length 11 with `d ≥ 5`.

### Files

- `codes/<id>.txt.gz`: codewords, gzip. Uncompressed: `9^k` lines, `n` integers `0…8` separated by spaces, sorted. Ids `nNNkK-JJ`, ordered by `|Aut|` descending.
- `classes.json` (all fields), `classes.csv` (same without certificates).
- `check_mds_q9.py`: checker, Python standard library only, independent of the search programs and of nauty.
- `kontrollen.py` (positive and negative controls), `abgleich_literatur.py` (comparison with known cases), `run_all.sh`, `output.txt`, `SHA256SUMS`.
- `build/`: generation scripts; they need nauty and `scripts/fernziel/q9_tabelle_ca`. They are not part of the check.

Linear classes are stored as GF(9)-linear codes and additive classes as GF(3)-linear codes. The encoding is `s = a + 3b ↔ a + b·i`, with `i² = −1`. The additive `(8, 9³, 6)_9` code is word for word the code of Ball–Gamboa–Lavrauw (arXiv:2012.06183v1, §6). The additive `(7, 9³, 5)_9` code is its puncturing at column 0.

### What the checker establishes

For each class the checker establishes:
- the checksum, format and parameters;
- the MDS property, i.e. every projection onto `k` columns is bijective;
- linearity or additivity, by checking that the stored words form a GF(9) or GF(3) subspace;
- non-additivity, by two codewords with different local invariant `L`. An additive code has a group of column-preserving automorphisms that is transitive on the words, so `L` would be constant;
- non-linearity of the additive non-linear classes, by a shortening to a net whose invariant matches none of the Desarguesian nets. These nets come from all `m`-subsets of `PG(1, 9)`;
- pairwise inequivalence within each cell, by a different additivity status or a different invariant `G = {L(x)}`.

`L(x)` is built from loop permutations between the "lines" `N_T`, which are the words agreeing with `x` on a `(k−1)`-set `T`. It records their cycle types and multiplicities.

### What it does not establish

It does not establish:
- the completeness of the list. Completeness rests on the classification runs Nr. 317/324/325/330 and on their input data;
- `|Aut|` and the Traces hashes;
- the provenance fields;
- the equivalence of a foreign code that has the same `G`.

The comparison with BGL Tables 3/4 assumes that, for additive MDS codes, their PΓL equivalence coincides with the equivalence used here.

### Usage

`./run_all.sh > output.txt 2>&1` takes about 10 min on 4 cores. It needs Python 3, plus gcc for the optional cross-check with `verifiers/ca_verify.c`.
