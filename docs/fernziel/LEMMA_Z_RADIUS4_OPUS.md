Außerhalb der Stufen, ungeprüft, kein Status.

# Lemma Z: Stapelhöhe im Radius 4 bei `q = 5`, `T = 2`

22.12.2026 · Claude Code · Lesestand `main @ 2b35015` · Auftrag „Lemma Z: Stapelhöhe im Radius 4 bei q = 5, T = 2“. Grundlage: [Opus, Stapelhöhe](LEMMA_Z_STAPELHOEHE_OPUS.md) (§§5–7, HANDOVER; [Nachtrag 190](R3_TQ_ABNAHME_2_CLAUDE.md)), [Fable, Kopplung](LEMMA_Z_KOPPLUNG_FABLE.md) (K2, K3, Teil 2 Punkt 2; [Nachtrag 188](R3_TQ_ABNAHME_2_CLAUDE.md)). Code, Zeugen und Zertifikate: [`scripts/fernziel/lemma_z_radius4/`](../../scripts/fernziel/lemma_z_radius4/).

## Teil 1. Ergebnis und Urteil

**Der Abschluss im Radius 4 beschränkt die Stapelhöhe bei `q = 5`, `T = 2` nicht unter 4.** Der offene Fall aus dem Vorgängerbericht ist damit für `k ≤ 4` entschieden. In der Lesart B2 gilt `g = 2 = h − 1`, `t_w ≤ 2` und `m_F ≤ 3`. Jeder Würfel der Radius-4-Kugel ist lateinisch oder trägt das Grenzprofil. Unter diesen Bedingungen gibt es lokale Lösungen mit `s` als Streuner in `k = 0, 1, 2, 3, 4` Würfeln über einer gemeinsamen Fläche. Für jede liegt ein unabhängig geprüfter Zeuge vor. Der volle Stapel `k = 5 = q` ist nach 4 × 40 min und 4 × 20 min offen. Die Lesart A2 (exaktes Grenzprofil `g = 3`) ist für `k ≥ 1` leer, wie schon im Radius 3 (Zentrumslemma). Ohne Stapel (`k = 0`) ist A2 offen. Bei `q = 3` war der Stapel mit Abschluss höchstens 2. Bei `q = 5` ist er mindestens 4; in beiden Fällen ist das `q − 1`. Eine Schranke `τ ≤ K` unabhängig von `q` liefert der Radius 4 also nicht. Zur Kopplung von Stapeln und unbedeckten Punkten (Fable, Teil 2 Punkt 2) gilt: Ohne unbedeckte Punkte bis Abstand 2 sind `k ≤ 3` lösbar. Ohne unbedeckte Punkte bis Abstand 3 ist `k = 0` lösbar, `k = 1` offen.

| Aussage | Belegart | Geltungsbereich |
|---|---|---|
| B2, Abschluss R4, `T = 2`, (M): lösbar für `k = 0, 1, 2, 3, 4` | SAT, 5 Zeugen, Modellprüfung und `pruefe_zeuge.py` (direkt aus den Definitionen) | `q = 5` |
| dieselben Zeugen erfüllen AB2 (`g ∈ {2,3}`) und B3 (`T = 3` ohne (M)) | `pruefe_zeuge.py` | `q = 5`, `k ≤ 4` |
| B2, `k = 5`: offen | Messung, kein Befund (8 Läufe, 4,0 Thread-h) | `q = 5` |
| A2 (`g = 3`), `k ≥ 1`: unlösbar | hergeleitet (Zentrumslemma, Vorgänger §3) und Radius-3-LRAT des Vorgängers (Radius 4 ist stärker); dazu: Fallaufzählung des Stapelwürfels findet 0 Belegungen | `q = 5` |
| A2, `k = 0`: offen | Messung, kein Befund (2 × 15 min) | `q = 5` |
| Stapelwürfel `{0,1,2}` in B2: genau 5 Bahnen von Belegungen (76 032 roh) | Aufzählung, zwei Bahnmethoden stimmen überein | `q = 5`, `T = 2` |
| `k = 0` ohne unbedeckte Punkte bis Abstand 3 (`1 ≤ t_w ≤ 2`): lösbar | SAT, Zeuge geprüft; `t_w` aus dem Zeugen gezählt | `q = 5` |
| `k = 1, 2, 3` ohne unbedeckte Punkte bis Abstand 2: lösbar | SAT, 3 Zeugen geprüft; `t_w` aus den Zeugen gezählt | `q = 5` |
| `k = 1` ohne unbedeckte Punkte bis Abstand 3, `k = 3` ebenso, `k = 4` bis Abstand 2: offen | Messung, kein Befund (6 × 30 min, erzwungene Symmetrie) | `q = 5` |
| alle Stapel-Zeugen haben unbedeckte Punkte im Abstand 3 | aus den Zeugen gezählt (§§5, 7) | 6 Zeugen, keine Minimalität |
| `q = 7`, R4, `T = 2`: 2,42 Mio. Variablen, 13,0 Mio. Klauseln; `k = 0` mit erzwungener Symmetrie nach 30 min offen | Messung | `q = 7` |
| Einordnung: keine neue Klasse mit festem Abstand. In der Klasse `t_w ≤ 2` (K3) bleibt die globale Stapelschranke `σ ≤ τ` die einzige Annahme; fette Würfel spielen dort keine Rolle. Außerhalb (K2) bleibt dazu `Φ₂`/`κ`, über die der Abschluss nichts sagt. | Überlegung (§8), C | wie K2, K3 |

Notation wie im [Vorgängerbericht](LEMMA_Z_STAPELHOEHE_OPUS.md): `n = q+2`, `s = 0`, `h = (q+1)/2`, Fläche = 2 freie Richtungen, Würfel = 3, `m_F = |S ∩ F|`, `t_w` = Zahl besetzter Achsen eines Punkts `w ∉ S`, `k` = Zahl der Würfel `{0,1,l}` durch `s`, in denen `s` Streuner ist (Stapel über der Fläche `{0,1}`).

### 1. Modell

Das Modell ist das aus §§1, 2, 6 des Vorgängers, jetzt im Radius 4. Variablen `x_p` stehen für alle 11 565 Punkte `p ∈ [5]^7` mit `dist(p, s) ≤ 4`.

| Bed. | Inhalt im Radius 4 |
|---|---|
| (E) | Jede Gerade ganz in der Kugel (Basiswort im Abstand `≤ 3`) trägt höchstens eine Zeile. |
| (D) | Jede Fläche ganz in der Kugel (Restwort im Abstand `≤ 2`) trägt mindestens eine Zeile. |
| (T) | `t_w ≤ T` für `w ∉ S`. Bis Abstand 3 zählen alle `n` Achsen, im Abstand 4 nur die vier Achsen in Träger-Richtungen (untere Schranke). |
| (M) | `m_F ≤ h` für Flächen ganz in der Kugel; mit `T = 2`. |
| (W) | Die gelisteten Würfel `{0,1,l}`, `l = 2, …, k+1`, tragen das Grenzprofil mit `g` aus der Lesart, und `s` liegt auf keiner schweren Ebene. |
| (A) | Abschluss: Jeder andere Würfel ganz in der Kugel (Restwort im Abstand `≤ 1`) ist lateinisch (alle `3q` Ebenen einfach) oder trägt das Grenzprofil. |

Lesarten wie beim Vorgänger: A2 heißt `g = h = 3`, `T = 2`, (M). B2 heißt `g = h − 1 = 2`, `T = 2`, (M). AB2 lässt je Würfel `g ∈ {2, 3}` zu. B3 heißt `g = 2`, `T = 3`, ohne (M). Lösbar heißt lokal verträglich. Unlösbar heißt, dass kein Array der Klasse um eine Zeile so aussieht (alle Bedingungen sind notwendig). Lösbarkeit ist monoton: Ein Zeuge für `k` ist ein Zeuge für jedes kleinere `k`.

### 2. Kodierung und Symmetriebrechung

[`r4_cnf.py`](../../scripts/fernziel/lemma_z_radius4/r4_cnf.py) kodiert dasselbe Modell wie `ball_cnf.py` des Vorgängers, aber über Geraden. Je Gerade `L` gibt es eine Variable `y_L ⇔ L trägt eine Zeile`. Wegen (E) ist `m_F` genau die Summe der `q` parallelen `y_L` einer Fläche. (T) lautet `x_w ∨ Σ_{L ∋ w} y_L ≤ T`: Ist `x_w` falsch, so ist `y_L` genau „Achse von `w` in Richtung `L` besetzt“. Die CNF für `q = 5` schrumpft dadurch von 1,4 Mio. Variablen und 6,9 Mio. Klauseln auf 176 086 Variablen und 0,82–0,85 Mio. Klauseln. Gate 0 (§4) vergleicht beide Kodierungen.

**Symmetrien des Problems.** Für `k = 0` wirken `S_7` auf den Spalten und je Spalte die Wertpermutationen mit festem 0. Für `k = 1` bleiben `S_2` auf `{0,1}`, die Spalte 2, `S_4` auf `{3,…,6}` und alle Wertpermutationen. Für größere `k` bleibt der Stabilisator der Liste.

**Zulässige Brechung (für UNSAT verwendbar).**

- `--sb` (Werte): Für `c ≥ 1` und `e = e(c) ∈ {1, 2}` sei `key_c(v)` das kleinste `x_0` einer Zeile im Würfel `{0, c, e}` durch `s` mit `x_c = v`, sonst `∞`. Verlangt wird `key_c(1) ≤ … ≤ key_c(q−1)`. `key_c` hängt nur von den Werten in den Spalten 0 und `c` ab, denn über Spalte `e` wird summiert. Eine Wertpermutation in Spalte `c` ordnet die Schlüssel von `c` um und lässt die Schlüssel aller anderen Spalten fest. Jede Lösung lässt sich also Spalte für Spalte sortieren.
- `--sb3`: dasselbe nur für `c = 3, …, 6`. Das ist mit einer festen Belegung des Würfels `{0,1,2}` verträglich, weil dessen Punkte in den Spalten 3–6 den Wert 0 haben.
- `--sbcol` (Spalten 3–6, nur `k ≤ 1`): Schlüssel `K_c` ist der Bitvektor „es gibt eine Zeile `p` mit `p|{0,1,2} = u`, `p_c ≠ 0`, Träger in `{0,1,2,c}`“ über alle `u` vom Gewicht 1 oder 2. Verlangt wird `K_3 ≥_lex K_4 ≥_lex K_5 ≥_lex K_6`. `K_c` hängt nicht von den Werten in Spalte `c` ab. Erst sortiert eine Spaltenpermutation die `K_c`, danach sortieren Wertpermutationen in den Spalten 3–6 die `key_c`, ohne die `K_c` zu ändern. Beides zusammen ist also zulässig.

Gate 0 prüft das an einem Zeugen (§4): Normiert ist er unter der Brechung lösbar, roh nicht.

**Erzwungene Symmetrie (`--sym`, nur Zeugensuche).** `x_p = x_{γ(p)}` für einen Erzeuger `γ`, etwa zyklische Spaltenvertauschung (`cyc`), Skalierung `v ↦ 2v` (`scal`) oder ein Automorphismus der Würfelbelegung (`gen=…`). SAT unter erzwungener Symmetrie ergibt einen Zeugen, der ohne Symmetrie geprüft wird. UNSAT unter erzwungener Symmetrie sagt nichts über das volle Problem und ist in [`erkundung.txt`](../../scripts/fernziel/lemma_z_radius4/erkundung.txt) als „UNSAT (Sym.)“ geführt. Mehrere dieser Fälle sind trivial. Eine schwere Ebene `x_c = a ≠ 0` ist nicht invariant unter `v ↦ −v` oder `v ↦ 2v`. Ein 3-Zyklus der Spalten hält die Punkte des Stapelwürfels fest und vertauscht ihre vier Außenachsen zyklisch; diese sind dann leer.

### 3. Fallzerlegung des Stapelwürfels

[`wuerfel_faelle.py`](../../scripts/fernziel/lemma_z_radius4/wuerfel_faelle.py) zählt alle Belegungen des Würfels `C₀ = {0,1,2}` durch `s`, soweit die Bedingungen nur `C₀` betreffen. Dazu gehören (E) und das Grenzprofil mit `s` auf keiner schweren Ebene. (T) wird über die drei Würfelachsen geprüft; das ist eine untere Schranke für `t_w`. Die Bahnen unter `G₀` (Tausch der Spalten 0, 1 und Wertpermutationen in den Spalten 0, 1, 2) werden auf zwei Wegen bestimmt. Methode A normiert die schweren Ebenen auf den Wert 1 und nimmt das Minimum über die Restgruppe. Methode B nimmt Union-Find mit Erzeugern über allen Rohbelegungen.

| `g` | Rohbelegungen | Bahnen (A = B) | Bahngrößen |
|---:|---:|---:|---|
| 2 | 76 032 | 5 | 6 912, 13 824, 13 824, 13 824, 27 648 |
| 3 | 0 | 0 | — |

Vertreter, Zeilen in `[5]³`; die schweren Ebenen sind `x_c = 1`, `z = 111`:

| Fall | Zeilen | Zentrumslemma | Automorphismen |
|---|---|---|---:|
| g2-00 | 000 111 122 213 331 444 | `z ∈ S`, `σ = 2` | 6 (mit Spalten-3-Zyklus) |
| g2-01 | 000 112 121 213 331 444 | `z ∉ S`, `p = 2`, `σ = 2` | 2 |
| g2-02 | 000 112 123 214 331 441 | `z ∉ S`, `p = 1`, `σ = 1` | 4 |
| g2-03 | 000 121 132 211 313 444 | `z ∉ S`, `p = 2`, `σ = 2` | 2 |
| g2-04 | 000 121 132 213 314 441 | `z ∉ S`, `p = 1`, `σ = 1` | 4 |

`σ` entspricht dem Zentrumslemma: `σ = q + 1 − 2g = 2` für `z ∈ S`, `σ = q − 1 − 2g + p = p` sonst. Für `g = 3` gibt es keine Belegung; das ist A2 für `k ≥ 1` direkt im Würfel. Die Fix-Dateien `faelle/g2-0*.fix` dienen als Fallzerlegung für `k = 1`. Jede Lösung mit `k = 1` ist unter `G₀` zu genau einer davon äquivalent.

### 4. Kalibrierung (Gate 0)

Alle Läufe stehen in [`laeufe.txt`](../../scripts/fernziel/lemma_z_radius4/laeufe.txt), die Ausgabe in [`output.txt`](../../scripts/fernziel/lemma_z_radius4/output.txt). UNSAT ist durch LRAT belegt und von `lrat-check` (drat-trim) und `lrat-trim -S` angenommen. SAT ist durch einen Zeugen belegt, der die CNF erfüllt und von `pruefe_zeuge.py` direkt aus den Definitionen geprüft wird.

- **Vorgängertabelle `q = 3` (§6 dort), neue Kodierung:** A2 leer SAT, `k = 1` UNSAT; A3 `k = 2` SAT, `k = 3` UNSAT; A∞ `k = 2` SAT, `k = 3` UNSAT; Nabe `k = 1` UNSAT. Alles wie beim Vorgänger, 4 LRAT.
- **Positivkontrollen `q = 5`:** Die vier Erkundungszeugen des Vorgängers (`T` frei, `g ∈ {2,3}`, `k = 0, 3, 5` und Nabe `k = 5`) werden fest eingesetzt. Die neue CNF ist erfüllbar (4 × SAT).
- **Negativkontrollen `q = 5`:** Dieselben Zeugen mit `k = 5` und `T = 3` ergeben UNSAT (2 LRAT, 4,9 und 5,4 MB). Ihr `max t_w` ist 4 bzw. 5, (T) greift also.
- **Symmetriebrechung:** Der Zeuge `k = 0` wird mit `sb_test.py` normiert. Normiert ist er unter `--sb` und unter `--sb3 --sbcol` lösbar, roh unter beiden unlösbar (2 LRAT). Die Brechung schneidet also, und die Normalform ist erreichbar.
- **Prüfer:** `pruefe_zeuge.py` ist vom Vorgänger übernommen (PR #659) und unabhängig von der CNF-Erzeugung. Neu ist nur die Option `--cubes`.

Die Kalibrierung trägt.

### 5. Ergebnisse `q = 5`, Radius 4, Abschluss, `T = 2`

| `k` | B2 (`g = 2`) | AB2 (`g ∈ {2,3}`) | B3 (`T = 3`) | A2 (`g = 3`) |
|---:|---|---|---|---|
| 0 | SAT `r4q5-B2-s0` | SAT (derselbe Zeuge) | SAT (derselbe) | offen (2 × 15 min) |
| 1 | SAT `r4q5-B2-s1` | SAT | SAT | UNSAT (Zentrumslemma) |
| 2 | SAT `r4q5-B2-s2` | SAT | SAT | UNSAT |
| 3 | SAT (`r4q5-B2-s4`, monoton) | SAT | SAT | UNSAT |
| 4 | SAT `r4q5-B2-s4` | SAT | SAT | UNSAT |
| 5 | offen (§6) | offen | offen | UNSAT |

Belegart: SAT mit Zeugen (Modellprüfung, `pruefe_zeuge.py` für jede Lesart der Zeile, `output.txt`). A2 `k ≥ 1` ist hergeleitet. Eine Lösung im Radius 4 ergibt eingeschränkt eine Lösung im Radius 3: (T) zählt im Abstand 3 dort weniger Achsen, alle anderen Bedingungen sind dieselben. Der Radius-3-Lauf A2 `k = 1` des Vorgängers ist für `q = 5` per LRAT unlösbar. Dazu kommen die 0 Belegungen aus §3.

**Wie die Zeugen entstanden.**

- `k = 0`: unter erzwungener Symmetrie `cyc, scal` (6 s). Ohne Symmetrie war Kissat nach 2 × 1 h offen.
- `k = 1`: Fall g2-00 fest, dazu erzwungen ein Automorphismus von g2-00 (je ein 3-Zyklus auf den Spalten `{0,1,2}` und `{3,4,5}`, Werte `2↔3` in zwei Spalten; genau: `gen=` in `laeufe.txt`). CaDiCaL brauchte 678 s. Ohne Symmetrie und mit zulässiger Brechung blieben alle Fälle 20–25 min offen.
- `k = 2`: durch Umbenennung der Spalten des Zeugen `k = 1` (neue Spalte `j` = alte Spalte `0,6,4,5,1,2,3`). Im Zeugen `k = 1` ist `s` Streuner in 7 Würfeln, und über den Flächen `{l, 6}` stehen Stapel der Höhe 2. Die Umbenennung macht daraus den Stapel `{0,1,2}`, `{0,1,3}`.
- `k = 3, 4`: Suche mit den Würfeln `{0,1,2}`, `{0,1,6}`, `{0,4,6}`, `{0,5,6}` in der Liste, g2-00 fest, dieselbe Symmetrie (530 s). Ein Stapel der Höhe 4 über `{0,6}` war damit erzwungen. Nach Umbenennung (`0,6,1,4,5,2,3`) ist es der Stapel über `{0,1}`.

**Kennzahlen der Zeugen** (`kennzahlen.py`, aus den Zeugen gezählt):

| Zeuge | Zeilen | Würfel durch `s` | `s` Streuner in | max. Stapel | `t_w = 0` im Abstand 2 / 3 |
|---|---:|---|---|---:|---|
| `s0` (`k = 0`) | 561 | 35 lateinisch | — | 0 | 28 / 56 |
| `s1` (`k = 1`) | 540 | 28 lat., 7 Grenzprofil | 012 046 056 136 156 236 246 | 2 | 18 / 99 |
| `s2` (`k = 2`) | 540 | 28 lat., 7 Grenzprofil | 012 013 045 125 134 146 156 | 2 | 18 / 99 |
| `s4` (`k = 4`) | 531 | 25 lat., 10 Grenzprofil | 012 013 014 015 025 124 125 126 135 156 | 4 | 12 / 78 |

Alle Zeugen haben `max t_w = 2` und `max m_F = 2`. Im Abstand 1 ist `t_w = 1` (Achse durch `s`). Jeder dieser vier Zeugen hat unbedeckte Punkte (`t_w = 0`) im Abstand 2 und 3. Die Zahlen sind nicht minimiert.

### 6. Ohne Entscheidung

Die Einträge stehen in [`erkundung.txt`](../../scripts/fernziel/lemma_z_radius4/erkundung.txt) (e01–e66, mit Aufruf, Solver und Zeit). „Offen“ heißt Zeitlimit ohne Entscheidung, kein Befund.

- **`k = 5` (B2).** Es gab vier Läufe zu je 40 min mit erzwungener Symmetrie: der Stapel über `{0,6}` mit `--heavy 2` und `2,3`, mit und ohne g2-00, und der Stapel `012…016`. Dazu kamen vier Läufe zu je 20 min, in denen Teile des Zeugen `k = 4` fest waren. Alle blieben offen. Symmetrische Teilräume, die die fünf Stapelrichtungen zyklisch vertauschen, sind unlösbar, aber nur unter erzwungener Symmetrie (keine Aussage).
- **A2, `k = 0`.** Unter `scal` und unter `--sb` je 15 min offen. Unter `cyc, scal`, `cyc, neg` und dem Automorphismus von g2-00 ist A2 schnell unlösbar (Sym.).
- **`k = 1` ohne Symmetrie.** Mit `--sb`, mit `--sb3 --sbcol` und je Fall g2-00 … g2-04 blieben alle Läufe 20–25 min offen. Relaxierungen auf Teilräume (`--sub`, `--slab`, `--outer`) waren lösbar oder offen. Eine UNSAT-Entscheidung über Teilräume gab es nicht.
- **Abbruchregel.** `k = 2` war nach 4 h nicht durch Suche entschieden, wohl aber durch Umbenennung (§5). Die Regel greift deshalb nicht. Kein Einzellauf dauerte über 1 h.

### 7. Nebenfragen

**`T = 3` bei `q = 5`.** Die Zeugen `k ≤ 4` erfüllen B3 (`pruefe_zeuge.py`, `output.txt`). Gerechnet ist sonst nichts. A3 (`g = 3`, `T = 3`) im Radius 4 ist nicht gerechnet. Dort lässt das Zentrumslemma höchstens einen Streuner je Würfel zu (Dreieckstyp, `t_z ≥ 3`).

**Unbedeckte Punkte und Stapel (Fable, Teil 2 Punkt 2).** Mit `--tmin 3` wird `t_w ≥ 1` für alle Punkte bis Abstand 3 verlangt; dort zählen alle `n` Achsen, `t_w` ist also exakt. Die lokale Klasse ist dann `1 ≤ t_w ≤ 2`, die von K1.

- `k = 0`: lösbar in 4 s unter `cyc, scal`. Der Zeuge hat 561 Zeilen, alle 35 Würfel durch `s` lateinisch, `t_w`-Histogramm im Abstand 2 und 3: `[0, 252, 84]` und `[0, 1260, 840]`. Er besteht `pruefe_zeuge.py`. Lauf `r4q5-N3-s0`.
- `k = 1`: In allen vier symmetrisch gesuchten Fällen (g2-00, 01, 02, 04, Automorphismus erzwungen) blieb der Lauf bis Abstand 3 nach 30 min offen. Bis Abstand 2 ist `k = 1` lösbar: Fall g2-00, 424 s, Lauf `r4q5-N2-s1`. Dieser Zeuge enthält einen Stapel der Höhe 2 über `{0,1}` (Würfel 012, 014). Nach Tausch der Spalten 3 und 4 ist er ein Zeuge für `k = 2` (`r4q5-N2-s2`).
- `k = 3`: Bis Abstand 2 lösbar. Erzwungen war ein Stapel der Höhe 3 über `{0,6}` (209 s); umbenannt ist es Lauf `r4q5-N2-s3`. Bis Abstand 3 blieb `k = 3` nach 30 min offen, ebenso `k = 4` bis Abstand 2.

| `k` | `t_w ≥ 1` bis Abstand 2 | bis Abstand 3 | `t_w = 0` im Abstand 3 (Zeuge) |
|---:|---|---|---|
| 0 | SAT | SAT `r4q5-N3-s0` | 0 |
| 1 | SAT `r4q5-N2-s1` | offen (4 × 30 min) | 75 |
| 2 | SAT `r4q5-N2-s2` | nicht eigens gerechnet | 75 |
| 3 | SAT `r4q5-N2-s3` | offen (30 min) | 60 |
| 4 | offen (30 min) | nicht gerechnet | — |

Belegart: SAT mit Zeugen (Modellprüfung, `pruefe_zeuge.py`). Die Bedingung `t_w ≥ 1` prüft `pruefe_zeuge.py` nicht; sie ist mit `kennzahlen.py` aus den Zeugen gezählt (`output.txt`, Abschnitt Kennzahlen). „Offen“ heißt: unter erzwungener Symmetrie nichts gefunden, kein Befund.

**`q = 7`.** Radius 4, `T = 2`, (M), `g = 3 = h − 1`, Abschluss, `cyc, scal`: 2 423 356 Variablen, 13 013 836 Klauseln, 22 s Erzeugung, 1,6 GB Speicher. Nach 30 min offen. Bei `q = 5` brauchte derselbe Lauf 6 s. Mit dieser Kodierung ist `q = 7` im Radius 4 nicht billig; nötig wären stärkere Symmetrie oder Würfelzerlegung.

### 8. Einordnung

**Zu den Schranken.**

- K3 (Fable): `t_w ≤ 2` und `σ(F) ≤ τ` für alle Flächen ⟹ `d/Q ≥ 4 + min{10⁻⁴; 7·10⁻⁴/√τ} − 100/q`.
- K2: Stapelhöhe `≤ τ` und `k_C ≤ κq` ⟹ fester Abstand.
- §7 des Vorgängers: `Στ² ≤ K·Στ` und `T` beschränkt ⟹ `d/Q ≥ 4 + c(K, T) − 100/q`.

Alle drei brauchen eine Stapelschranke, die nicht mit `q` wächst.

**Was der Radius 4 dazu sagt.**

1. In der Klasse von K3 (`t_w ≤ 2`) ist der Stapel bei `q = 5` lokal mindestens 4, selbst unter dem Abschluss. Der Abschluss verbietet jeden Defektwürfel im Radius 4. Ein Array nahe `4Q` muss ihn nicht erfüllen; lösbar ist der Stapel also erst recht ohne ihn. Eine lokale Schranke `τ ≤ 3` gibt es bei `q = 5` also nicht.
2. Muster aus zwei Werten: Bei `q = 3` ist der lokale Stapel höchstens `2 = q − 1`, bei `q = 5` mindestens `4 = q − 1`. Ob der lokale Stapel immer mindestens `q − 1` ist, ist nicht gezeigt. Gerechnet ist nur `q ≤ 5`. Trifft es zu, so liefert die Lokalität im Radius 4 keine Schranke `τ = O(1)`.
3. Fette Würfel: In der Klasse `t_w ≤ 2` gilt `X − V = 0`, also `h_ℓ ≤ 2`; fette Würfel spielen dort keine Rolle (Fable, K3). Der Abschluss schließt sie zudem per Konstruktion aus (`k_C ≤ g − 1`). Über `Φ₂` sagt diese Rechnung deshalb nichts, auch nicht bei `T = 3`.

**Feste Lücke in einer benannten Klasse?** Nein, keine neue. Der Stand ist:

- Fester Abstand gilt für `1 ≤ t_w ≤ 2` (K1, keine unbedeckten Punkte, C).
- Fester Abstand gilt für `t_w ≤ 2` mit globaler Stapelschranke (K3, C).
- In der Klasse `t_w ≤ 2` bleibt als einzige Annahme eine globale Stapelschranke `σ ≤ τ` oder Fables Ersatz, die Kopplung von Stapeln und unbedeckten Punkten (`n₀·Σσ² < q²B²/162`). Lokal im Radius 4 ist sie bei `q = 5` nicht zu haben.
- Außerhalb (`T ≥ 3`, K2 und §7) bleiben die Stapelschranke und `Φ₂`/`κ`. Bei `T = 3` sind die B3-Zeugen dieselben; auch dort gibt der Radius 4 keine Stapelschranke unter 4.

**Unbedeckte Punkte.** Ein Gegenmodell in der Klasse `t_w ≤ 2` braucht nach K1 und K3 Stapel und zugleich `n₀ ≥ c·B/δ`. Bis Abstand 2 erzwingt ein Stapel `k ≤ 3` keine unbedeckten Punkte (§7). Bis Abstand 3 ist die Lage ungleich: Ohne Stapel findet der Solver eine Lösung ohne unbedeckte Punkte in 4 s. Mit Stapel `k = 1` bleiben vier Fälle 30 min offen, und alle sechs Stapel-Zeugen haben 60–99 unbedeckte Punkte im Abstand 3. Das ist ein Hinweis, kein Befund: Ein UNSAT für `k = 1` mit `t_w ≥ 1` bis Abstand 3 wäre die erste lokale Kopplung von Stapeln und unbedeckten Punkten. Es läge in Richtung von Fables Produktform `n₀·Σσ²`, gäbe allein aber noch keine globale Schranke.

**Grenzen der Übertragung.**

- `q = 5` statt `q ≥ 1000`.
- Exaktes Grenzprofil statt guter Würfel im Sinn von Nachtrag 174.
- Der Abschluss ist eine Idealisierung. Das stärkt die SAT-Aussagen: Lokal verträglich ist der Stapel sogar ohne Defektwürfel. UNSAT-Aussagen hätten diese Einschränkung, es gibt aber nur die für A2.

### 9. Rechnungen

Skripte (nur Standardbibliothek) unter [`scripts/fernziel/lemma_z_radius4/`](../../scripts/fernziel/lemma_z_radius4/):

| Datei | Inhalt |
|---|---|
| `r4_cnf.py` | CNF-Erzeugung, Geradenkodierung, (E) (D) (T) (M) (W) (A) (N), Brechung, Teilräume, `--tmin`, `--sym` |
| `solve.py` | ein Lauf: CaDiCaL mit LRAT, `lrat-check` und `lrat-trim -S`, bzw. Modellprüfung und `pruefe_zeuge.py` |
| `pruefe_zeuge.py` | unabhängige Prüfung eines Zeugen aus den Definitionen (aus PR #659, dazu `--cubes`) |
| `wuerfel_faelle.py` | Fallzerlegung des Stapelwürfels (§3), zwei Bahnmethoden |
| `zeuge_fix.py`, `sb_test.py` | Zeuge → Fix-Datei (mit Spaltenumbenennung); Normierung für Gate 0 |
| `kennzahlen.py` | Würfeltypen durch `s`, Streunerwürfel, Stapel, `t_w`-Histogramm |
| `laeufe.txt`, `run_all.sh` | Hauptläufe und Gate 0; vollständige Reproduktion |
| `output.txt`, `ZERTIFIKATE.md` | Ausgabe; Zertifikatsliste (UNSAT mit SHA-256 von CNF und LRAT, SAT mit SHA-256 der Zeugen) |
| `erkundung.txt` | Messläufe ohne Beweis (e01–e66) |
| `zeugen/`, `zertifikate/` | Zeugen; LRAT-Beweise bis 3 MB (gzip), hier alle |

**Werkzeuge.** CaDiCaL 3.1.1 (`601d873`), drat-trim/`lrat-check` (`2e3b2dc`), lrat-trim (`4231949`); `run_all.sh` holt und baut sie. CaDiCaL läuft mit einem Thread und ist deterministisch. In der Erkundung lief zusätzlich Kissat 4.0.5 (`33c079a`), ohne Beweis.

**Hardware und Zeit.** 4 Kerne (Intel Xeon 2,10 GHz), 16 GB, Linux.

- Hauptläufe und Gate 0 (27 Läufe nach `laeufe.txt` und `run_all.sh`): `run_all.sh` mit dem endgültigen Laufsatz zweimal vollständig, `JOBS=4`, je etwa 11 min Wanduhr und rund 0,6 Thread-h. Der zweite Lauf meldet `output.txt bytegleich`. Der längste Lauf ist `r4q5-B2-s1` (CaDiCaL 666 s).
- Zwei frühere Reproduktionen mit kleinerem Laufsatz stimmen auf allen gemeinsamen Zeilen überein, mit einer Ausnahme. Die erste zeigte, dass `solve.py` die Optionen `--sb3 --sbcol` an `pruefe_zeuge.py` weiterreichte; die Prüfung des Zeugen `gsb-norm-sb3col` lief dadurch nicht. Das ist behoben, jetzt steht dort `ZEUGE OK`.
- Erkundung: rund 18,8 Thread-h Solverzeit (`erkundung.txt`), davon `k = 5` 4,0 Thread-h. Der längste Einzellauf dauerte 1 h.
- Insgesamt rund 21 Thread-h von 30. Erkundung 18,8, darin die ersten Läufe aller Hauptläufe (etwa 0,6); Reproduktion (4 Läufe) 1,7; Kalibrierung und Entwicklung 0,5.

```bash
cd scripts/fernziel/lemma_z_radius4
./run_all.sh          # holt Werkzeuge, prueft SHA256SUMS, rechnet alles, vergleicht output.txt
```

Laufprotokoll-Kurzzeile für die Abnahme (`RUN_LOG` laut Auftrag nicht geändert):
`2026-12-22 | LEMMA-Z-RADIUS4 | τ im Abschluss R4, q=5, T=2 | B2: k=0..4 SAT, k=5 offen; A2 k≥1 leer; ohne t_w=0 bis Abst. 2 k≤3 SAT, bis Abst. 3 k=0 SAT, k=1 offen | SAT-Zeugen geprüft / LRAT 2 Prüfer (Gate) | LEMMA_Z_RADIUS4_OPUS.md`

## Teil 2. Weiterführende Punkte

1. **Stapel und unbedeckte Punkte (entscheidend für K3).** Gesucht ist die minimale Zahl unbedeckter Punkte bis Abstand 3 als Funktion von `k`, bei `q = 5`, `T = 2`, mit Abschluss: Zählung per MaxSAT oder Kardinalitätsschranke über die Fälle g2-00 … g2-04. Wächst sie mit `k`, so stützt das Fables Produktform `n₀·Σσ²` als Weg zum festen Abstand in der Klasse `t_w ≤ 2`. Bleibt sie 0, so ist auch die Kopplung lokal nicht zu haben. Erster Schritt: `k = 1` mit `t_w ≥ 1` bis Abstand 3 in allen fünf Fällen, mit zulässiger Brechung statt erzwungener Symmetrie und mit LRAT.
2. **`k = 5` entscheiden.** Würfelzerlegung über die fünf Stapelwürfel: je Würfel 5 Bahnen (§3), reduziert unter dem Stabilisator des Stapels. Dazu zulässige Brechung auf den Restspalten und Cube-and-Conquer mit LRAT je Würfel. Erst `k = 5` UNSAT gäbe eine lokale Schranke `τ ≤ 4 = q − 1` bei `q = 5`.
3. **A2 ohne Stapel.** Existiert das exakte Grenzprofil vom Radius 4 mit `t_w ≤ 2` bei `q = 5` überhaupt? Falls nicht, braucht jedes Array der Klasse `t_w ≤ 2` nahe `4Q` Würfel mit `g < h`.
4. **`q = 7`.** Nur mit Würfelzerlegung oder stärkerer Symmetrie; Erzeugung und Speicher (13 Mio. Klauseln, 1,6 GB) sind tragbar, die Suche nicht.

## Credit

Grenzprofil, Satz 4, Streuner und Stapelhöhe: Fable (Nachtrag 186). K1–K3, Kopplung von Stapeln und unbedeckten Punkten: Fable (Nachtrag 188). Lesarten, Zentrumslemma, Abschluss im Radius 4, `pruefe_zeuge.py`: Opus (Nachtrag 190). Geradenkodierung, Symmetriebrechung, Fallzerlegung des Stapelwürfels, Zeugen `k ≤ 4`, Rechnungen: Claude Code, dieser Auftrag.

## HANDOVER

```
branch:      claude/lemma-z-radius4 (Basis main @ 2b35015)
commit:      Kopf des Branches (PR „Lemma Z: Stapelhöhe im Radius 4 bei q = 5, T = 2“)
target:      Stapelhöhe τ im Abschluss der Kugel vom Radius 4, q = 5, T = 2 (Lesarten B2, AB2, A2)
live_record: keiner (Theorietest, kein CA-Rekord)
run_log_last3 (main, unverändert): LEMMA-Z-KOPPLUNG | T4-STRUKTUR | LEMMA-Z-STAPELHOEHE
gate_status: verifiers SHA256SUMS 3/3 OK; git diff main -- verifiers/ leer; test_verifiers 23/23 PASS;
             Gate 0 (§4): q = 3 wie Vorgänger, 4 Positiv-, 2 Negativkontrollen q = 5, Brechung normiert SAT / roh UNSAT
files:       neu 43: docs/fernziel/LEMMA_Z_RADIUS4_OPUS.md, scripts/fernziel/lemma_z_radius4/ (15 Dateien,
             zeugen/ 19, zertifikate/ 8 LRAT); geändert 0; geschützte Pfade, THEOREMS, RUN_LOG, STATUS, FERNZIEL leer
deviations:  RUN_LOG/STATUS nicht geändert (Auftrag), Kurzzeile in §9; k = 5 offen (Abbruch nach 4 × 40 + 4 × 20 min);
             A2 k = 0 offen; q = 7 nur Machbarkeit (k = 0, 30 min offen); A3 bei T = 3 nicht gerechnet;
             Zusatz §7 (t_w ≥ 1, Fable Teil 2 Punkt 2) über den Auftrag hinaus;
             Budget Erstlauf ≈ 0,6 Thread-h (in Erkundung), Erkundung 18,8, Repro 4 Läufe 1,7, Rest 0,5, gesamt ≈ 21 von 30
unverified:  §8 Einordnung (C, Überlegung, nicht gegengelesen); Muster τ_lokal ≥ q − 1 (nur q = 3, 5);
             alle „offen“ (Messung, kein Befund); t_w ≥ 1 nur mit kennzahlen.py gezählt, nicht in pruefe_zeuge.py
repro:       cd scripts/fernziel/lemma_z_radius4 && ./run_all.sh
             output.txt sha256 31c565d6a0dc76e3066e70bdd2d936680bc51aa8cd087590b1ec196857ccc44c
decision_question: Welcher nächste Test?
  (a) k = 1 mit t_w ≥ 1 bis Abstand 3 entscheiden (5 Fälle §3, zulässige Brechung, LRAT);
      Vorhersage UNSAT ⇒ Stapel erzwingt unbedeckte Punkte (lokale Kopplung n₀·Σσ²); Tabellenwert §7: k = 0 SAT 4 s, k = 1 offen 4 × 30 min
  (b) k = 5 per Würfelzerlegung über die 5 Stapelwürfel (je 5 Bahnen), LRAT je Würfel;
      Vorhersage UNSAT ⇒ lokal τ ≤ q − 1 = 4; Tabellenwert §5: k = 4 SAT, k = 5 offen 4 × 40 + 4 × 20 min
  (c) A2 k = 0 entscheiden (exaktes Grenzprofil R4, t_w ≤ 2);
      Vorhersage UNSAT ⇒ Klasse t_w ≤ 2 nahe 4Q braucht Würfel mit g < h; Tabellenwert §6: offen 2 × 15 min
```
