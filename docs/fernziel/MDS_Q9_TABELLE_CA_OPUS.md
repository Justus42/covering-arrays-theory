# MDS-Codes über einem Alphabet der Größe 9: Klassifikationstabelle und `CAN(t, 11, 9)` für `t = 4, …, 7`

21.12.2026 · Opus · Branch `claude/q9-tabelle-ca` · Code: [`scripts/fernziel/q9_tabelle_ca/`](../../scripts/fernziel/q9_tabelle_ca/) (mit `SHA256SUMS`, `output.txt`). Grundlage: [`MDS_4_11_9_OPUS.md`](MDS_4_11_9_OPUS.md) (Nr. 317), [`MDS_Q9_REST_OPUS.md`](MDS_Q9_REST_OPUS.md) (Nr. 324/325), [`MDS_Q9_T7_OPUS.md`](MDS_Q9_T7_OPUS.md) (Nr. 330), [`R4_APLUS_HEBEN_OPUS.md`](R4_APLUS_HEBEN_OPUS.md) (Lemma 1, μ, Satz B), [`LITERATURWACHE_320_321_DOT.md`](LITERATURWACHE_320_321_DOT.md) §3.

## Ergebnis in Kürze

**Teil A.** Alle Klassen der `(n, 9^k, n−k+1)_9`-MDS-Codes mit `k ≥ 2` und `d ≥ 5` stehen jetzt in einer Tabelle. Jede Zelle hat Vertreter, `|Aut|`, Linearität und Additivität über `GF(3)`. Eintrag: Klassen / davon linear / davon additiv.

| `n` \ `k` | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|
| 6 | 96 / 2 / 5 | | | | | |
| 7 | 56 / 1 / 4 | 6 / 3 / **4** | | | | |
| 8 | 15 / 1 / 3 | 5 / 2 / **3** | 6 / 5 / 5 | | | |
| 9 | 11 / 1 / 2 | 1 / 1 / 1 | 3 / 2 / 2 | 3 / 2 / 2 | | |
| 10 | 7 / 1 / 2 | 1 / 1 / 1 | 1 / 1 / 1 | 3 / 2 / 2 | 1 / 1 / 1 | |
| 11 | 0 | 0 | 0 | 0 | 0 | 0 |

- Neu sind die Additivitätsspalte, die k = 2-Zellen `n = 9, 10` mit `|Aut|`, die Linearität bei k = 2 und Glynns Bogen als zweite lineare Klasse in `(10, 9⁵, 6)`.
- Neu ist außerdem ein Befund: Es gibt genau **zwei nichtlineare, aber additive Klassen mit k ≥ 3**, nämlich `(7, 9³, 5)_9` und `(8, 9³, 6)_9`. Die zweite punktiert auf die erste. Beide stammen aus dem maximalen 5-MOLS(9) `EWmax5:6` bzw. aus der Hall-Translationsebene. Ab Länge 9 ist jede additive Klasse linear. Das passt zur Angabe des GDR, nach Ball–Gamboa–Lavrauw hätten additive nichtlineare MDS-Codes über `F_9` höchstens Länge 8 (C, Original nicht gelesen).
- Alle Konsistenzprüfungen sind bestanden (§2.5).

**Teil B.** `CAN(t, 11, 9) ≥ 9^t + c`:

| `t` | bisher | **neu** | Belegart |
|---|---|---|---|
| 4 | 6570 (`+9`); 6597 nur unter der Annahme „exakte Fasern sind desarguessch“ | **6597** (`+36`), ohne Annahme | bewiesen, Handbeweis nicht gegengelesen (C bis Gegenlese); Rechenteile B-r-Kandidat |
| 5 | 59050 (`+1`, Nr. 324) | **59259** (`+210`) | wie oben |
| 6 | 531442 (`+1`, Nr. 325) | **532170** (`+729`) | wie oben |
| 7 | 4782970 (`+1`, Nr. 330) | **4783698** (`+729`) | wie oben |

Zum Weg:
- Ein Satz-B-artiges Argument mit **zwei oder drei Ankerspalten** (Satz B_j, §3.3) liefert weit mehr als 9.
- Ab `t = 5` hängt die Schranke nicht mehr an μ. Lemma 1′ gibt bei einer exakten Schicht ohnehin `d ≥ 3088, 33743, 344719`.
- Begrenzend ist der Fall ohne exakte Faser. Die Methode reicht höchstens bis `+81` (j = 2) bzw. `+729` (j = 3). Bei `t = 6, 7` ist diese Grenze erreicht, bei `t = 5` liegt sie zwischen 210 und 243 (§3.5).

Rechenzeit:
- Gesamtlauf `run_all.sh`: 637 s auf 4 Kernen.
- Mit Erkundung und Fehlversuchen, darunter ein verworfenes ganzzahliges Programm: rund 1 h Wanduhr, etwa 1,5 CPU-Stunden.
- Keine Meldung nach außen.

## 1. Quellen der Klassenvertreter

Die Klassen werden nicht neu klassifiziert. Sie stammen aus den vorhandenen Ketten (`gen_classes.py` ruft die Programme aus `mds_q9_t7/` unverändert auf). Die Vollständigkeit jeder Zelle ist also die der zitierten Läufe.

| Zelle | Quelle |
|---|---|
| `k = 2`, `n = 10, 9, 8` | Netze mit Defizienz `m = 0, 1, 2` in den vier Ebenen der Ordnung 9 (`nets.py`, LKT 1991; `m = 1, 2` vervollständigbar bzw. Bruck/EW). `n = 10`: die 7 affinen Ebenen der Ordnung 9. |
| `k = 2`, `n = 7` | 20 Netze aus den Ebenen + 36 maximale 5-MOLS (EW, `maxMOLS9.5.txt`) = 56 |
| `k = 2`, `n = 6` | `species4.all_4mols()`: 74 nicht maximale + 22 maximale (EW) = 96 |
| `(10, 9³, 8)` | Kette `m = 1` (Nr. 317) |
| `(9, 9³, 7)`, `(10, 9⁴, 7)` | Kette `m = 2` (Nr. 324) |
| `(8, 9³, 6)`, `(9, 9⁴, 6)`, `(10, 9⁵, 6)` | Kette `m = 3` (Nr. 325), neu gerechnet (19 s) |
| `(7, 9³, 5)`, `(8, 9⁴, 5)`, `(9, 9⁵, 5)`, `(10, 9⁶, 5)` | Kette `m = 4` (Nr. 330). **Lineare** Klassen hier aus Bögen bzw. Dualcodes (`gf9lin.py`). **Nichtlineare** Klassen durch den Schichtschritt aus den zwei Spezies `EWmax5:6/-2` und `dualhall:81:0-1-2/-0`, aus denen sie laut Nr. 330 §3 entstehen. Die teure desarguessche Stufe 2 → 3 (4083 s) wird nicht wiederholt. |

**Abgleich mit Nr. 330:** Die Hashpräfixe aller 11 Klassen der Zellen `(7,3)`, `(8,4)`, `(9,5)`, `(10,6)` stimmen mit den Namen in Nr. 330 überein (`output.txt`: „Abgleich Nr. 330 … gleich“). Die Zusammenstellung „lineare Klassen aus Bögen, nichtlineare aus zwei Spezies“ reproduziert also genau die Klassenliste von Nr. 330.

Die Zeile `n = 11` ist leer:
- `k = 2`: 9-MOLS(9) gibt es nicht.
- `k = 3`: Bush (`q` ungerade, `t ≥ 3`: `k ≤ q + t − 2`).
- `k = 4, …, 7`: Nr. 317, 324, 325, 330.

## 2. Teil A: Tabelle

### 2.1 Linear, `|Aut|`

- `|Aut|` wird mit Traces (dreadnaut 2.8.8) berechnet. Äquivalenz heißt hier: Spaltenpermutationen und Symbolpermutationen je Spalte.
- **Linear** heißt äquivalent zu einem `F_9`-linearen Code. Das wird über die kanonische Form gegen alle linearen `[n, k, n−k+1]_9`-Klassen geprüft:
  - `k ≤ 4`: n-Bögen in `PG(k−1, 9)` mit Standardrahmen (`linear_arcs.py`);
  - `k = 5, 6`: Dualcodes der Bögen in `PG(n−k−1, 9)`;
  - `(10, 9⁵, 6)`: Normkurve und **Glynns 10-Bogen** in `PG(4, 9)`. Der Bogen ist als `{(1, x, x² + η x⁶, x³, x⁴)} ∪ {(0,0,0,0,1)}` mit `η⁴ = −1` gebaut, die Bogeneigenschaft ist geprüft. Er ist von der Normkurve verschieden. Damit sind die beiden linearen Klassen der Zelle identifiziert; Nr. 325 hatte Glynns Bogen nur vermutet.

### 2.2 Additivität über `GF(3)`: Kriterium

**Satz (bewiesen).** Sei `C ⊆ [9]^n` ein Code mit `9^k` Wörtern, in dem jedes Symbol in jeder Spalte vorkommt. Sei `A₀ ≤ Aut(C)` die Gruppe der spaltentreuen Automorphismen, also der Symbolpermutationen je Spalte, die `C` festlassen. Dann ist `C` genau dann äquivalent zu einem additiven Code (einer Untergruppe von `(GF(3)²)^n`), wenn `A₀` eine elementar abelsche 3-Untergruppe `T` der Ordnung `9^k` enthält, die auf `C` transitiv wirkt.

*Beweis.*
- „⇒“: Ist `C` additiv, so sind die Translationen `x ↦ x + c` (`c ∈ C`) spaltentreue Automorphismen. Sie bilden `T ≅ GF(3)^{2k}`, und `T` wirkt regulär.
- „⇐“: `T` wirkt treu, denn ein Element, das alle Codewörter festlässt, fixiert jedes Symbol jeder Spalte. Wegen `|T| = |C|` und Transitivität ist die Wirkung regulär.
- Auf Spalte `i` wirkt `T` über einen Quotienten `T/K_i`. Er ist transitiv auf 9 Symbolen und abelsch, also regulär, also `≅ GF(3)²`.
- Fixiere `c₀ ∈ C` und benenne in Spalte `i` das Symbol `g(c₀)_i` mit `g K_i` um. Dann wird `C = {g c₀ : g ∈ T}` zum Bild des Homomorphismus `T → ∏ T/K_i`, also zu einer Untergruppe. `□`

Folgerungen und Algorithmus (`additive.py`):
1. Notwendig ist, dass `3^{2k}` die Ordnung `|A₀|` teilt, also auch `|Aut(C)|`.
2. Jedes solche `T` liegt in einer 3-Sylowgruppe von `A₀`, und alle sind konjugiert. Es genügt also eine feste Sylowgruppe `P`.
   - Wirkt `P` nicht transitiv auf `C`: nicht additiv.
   - Ist `|P| = 9^k`: additiv genau dann, wenn `P` elementar abelsch ist.
   - Der Fall `|P| > 9^k` (Suche) trat nicht auf.
3. Verkürzungen und Punktierungen additiver Codes sind additiv. Hat also eine Verkürzung oder Punktierung eine nicht additive Klasse, ist `C` nicht additiv.
4. **Zertifikat** für jeden positiven Befund, unabhängig von sympy:
   - Aus einer Basis von `P` bekommt jedes Codewort einen Vektor `v ∈ GF(3)^{2k}`.
   - Geprüft wird: `v` ist bijektiv. Je Spalte ist `K_i = {v : c_i = (c₀)_i}` eine Untergruppe der Ordnung `9^{k−1}`. Jede Symbolfaser ist eine Nebenklasse von `K_i`.
   - Das macht `C` explizit zu einem `GF(3)`-linearen Bild.

Positivkontrolle: RS `[10,2]`, `[10,3]` und ein punktierter RS-Code werden als additiv erkannt, mit Zertifikat. Negativbefunde gibt es auf drei Wegen: 3-Anteil zu klein, Sylowgruppe nicht transitiv (6 Spezies bei `k = 2`), oder eine Verkürzung/Punktierung ist nicht additiv.

### 2.3 Zellen mit `k ≥ 3`: alle Klassen

`|Aut|` absteigend. Herkunft (Vorgänger der Kette) und alle Verkürzungen/Punktierungen mit Vielfachheit stehen in `output.txt`.

| Zelle | Klasse (Hash) | `|Aut|` | linear | additiv | Bemerkung |
|---|---|---|---|---|---|
| `(7, 9³, 5)` | `4c2c6cb2c2` | 244 944 | ja | ja | |
| | `236078658c` | 69 984 | ja | ja | |
| | `0f6fbdb114` | 34 992 | **nein** | **ja** (`|A₀| = 1458`, Zertifikat) | Verkürzungen: `EWmax5:6/-2`, `hall:90:81-82-84/-1` |
| | `06a1b1c960` | 11 664 | ja | ja | |
| | `3ff6542536` | 2 592 | nein | nein (`3⁶ ∤ |Aut|`) | dual Hall |
| | `b24fb89843` | 1 944 | nein | nein (`3⁶ ∤ |Aut|`) | dual Hall |
| `(8, 9³, 6)` | `368be9f710` | 279 936 | **nein** | **ja** (`|A₀| = 1458`, Zertifikat) | alle 72 Verkürzungen `EWmax5:6`; nicht verlängerbar |
| | `133976d459` | 186 624 | ja | ja | |
| | `74482a0da8` | 93 312 | ja | ja | |
| | `40ad0649db` | 20 736 | nein | nein (`3⁶ ∤ |Aut|`) | dual Hall `81:0-1-2` |
| | `11f69bd2b7` | 15 552 | nein | nein (`3⁶ ∤ |Aut|`) | dual Hall `81:0-1-3`; nicht verlängerbar |
| `(8, 9⁴, 5)` | `e68ea12511` | 17 635 968 | ja | ja | |
| | `f1c48b3667` | 1 679 616 | ja | ja | |
| | `0cc8a0c61c` | 419 904 | ja | ja | |
| | `c28013f45b` | 419 904 | ja | ja | |
| | `67d405aab9` | 314 928 | ja | ja | |
| | `ee4ce6bf15` | 93 312 | nein | nein (`3⁸ ∤ |Aut|`) | |
| `(9, 9³, 7)` | `f634b2839f` | 839 808 | ja | ja | Kegelschnitt ohne Punkt |
| `(9, 9⁴, 6)` | `c93444394b` | 7 558 272 | ja | ja | |
| | `522053a9c6` | 3 779 136 | ja | ja | |
| | `d846aec1a6` | 839 808 | nein | nein (Verkürzung `40ad…` nicht additiv) | |
| `(9, 9⁵, 5)` | `ce80e9a6f3` | 68 024 448 | ja | ja | |
| | `78bca9ec02` | 34 012 224 | ja | ja | |
| | `94850ae1a9` | 7 558 272 | nein | nein (Verkürzung `ee4c…` nicht additiv) | |
| `(10, 9³, 8)` | `c9b447437f` | 8 398 080 | ja | ja | RS `[10,3,8]` (Kegelschnitt) |
| `(10, 9⁴, 7)` | `4df30762af` | 75 582 720 | ja | ja | RS `[10,4,7]` (Normkurve in `PG(3,9)`) |
| `(10, 9⁵, 6)` | `ddd1f2abcd` | 680 244 480 | ja | ja | Normkurve in `PG(4,9)` |
| | `1e4747493c` | 340 122 240 | ja | ja | **Glynns 10-Bogen** |
| | `4b8418d2a1` | 75 582 720 | nein | nein (Verkürzung `d846…` nicht additiv) | 2 Bahnen auf den Codewörtern |
| `(10, 9⁶, 5)` | `1d2b903cac` | 6 122 200 320 | ja | ja | Dualcode der Normkurve in `PG(3,9)` |

Die nichtlinearen Klassen bilden zwei Familien:
- **Dual-Hall-Familie** (nicht additiv): `(8,9³,6)` `40ad…` → `(9,9⁴,6)` `d846…` → `(10,9⁵,6)` `4b84…` durch Verlängern. Durch Punktieren gehen sie auf `3ff6…`, `ee4c…`, `9485…`. Dazu kommt `11f6…` mit Punktierung `b24f…`.
- **Additive Familie:** `(8, 9³, 6)` `368b…`, punktiert `(7, 9³, 5)` `0f6f…`. Ihre Verkürzungen sind das maximale 5-MOLS(9) `EWmax5:6` bzw. Netze der Hall-Translationsebene. Sie ist nicht verlängerbar.

### 2.4 Zellen mit `k = 2` (Spezies von MOLS)

| `n` (MOLS) | Spezies | linear | additiv (Spezies) | `|Aut|` (absteigend; vollständig in `output.txt`) |
|---|---|---|---|---|
| 10 (8-MOLS = affine Ebenen) | 7 | 1 | 2: desarguessch, Hall mit Translationsgerade | 933 120, 311 040, 31 104, 3 840, 3 456, 2 592, 432 |
| 9 (7-MOLS) | 11 | 1 | 2: `desarg:0:81`, `hall:90:81` | 93 312, 31 104 (2×), 3 456 (2×), 648, 432 (2×), 384 (2×), 48 |
| 8 (6-MOLS) | 15 | 1 | 3: `desarg:0:81-82`, `hall:90:81-82`, `hall:90:81-90` | 62 208, 20 736, 7 776, …, 12 (wie Nr. 324) |
| 7 (5-MOLS) | 56 | 1 | 4: desarg, `hall:90:81-82-83`, `hall:90:81-82-84`, **`EWmax5:6` (maximal)** | 11 664, 7 776 (2×), 3 888, …, 6 |
| 6 (4-MOLS) | 96 | 2 | 5: `desarg/-0`, `desarg/-6`, `hall:90:81-82-83/-0`, `hall:90:81-82-84/-1`, `EWmax5:6/-2` | 31 104, 5 832, 5 184, …, 4 |

- Linear heißt bei `k = 2`: desarguessches Netz. Die Zahl ist die der Klassen von `n`-Punktmengen auf `PG(1, 9)` (`linear_arcs.py` mit `k = 2`): 1, 1, 1, 1 und 2 für `n = 10, …, 6`.
- Additiv heißt bei `k = 2`: Translationsnetz, also eine partielle Spreizung von `PG(3, 3)` mit `n` Geraden.
- `n = 10` ergibt genau die zwei Translationsebenen der Ordnung 9 (desarguessch und Hall). Das ist eine Plausibilitätsprobe.
- Die additive maximale Spezies `EWmax5:6` entspricht einer maximalen partiellen Spreizung aus 7 Geraden in `PG(3, 3)`. Das ist nicht weiter geprüft (C).

### 2.5 Konsistenzprüfungen (alle bestanden, `output.txt`)

1. **Abschluss unter Verkürzen und Punktieren.**
   - Für jede Klasse mit `n ≥ 7` liegen alle Verkürzungen (`k ≥ 3`; jede Spalte, jedes Symbol, bei Codes mit über 6561 Wörtern nur Symbol 0) und alle Punktierungen (wenn `d − 1 ≥ 5`) in der Tabelle.
   - Umgekehrt ist jede Klasse der Länge `n ≤ 9` Verkürzung oder Punktierung einer Klasse der Länge `n + 1`, mit genau diesen Ausnahmen:
     - bei `(6,2)` die 22 maximalen 4-MOLS;
     - bei `(7,2)` die 35 maximalen 5-MOLS außer `EWmax5:6` (dieses ist Verkürzung von `368b…`);
     - die beiden nicht verlängerbaren `(8, 9³, 6)`-Klassen `368b…` und `11f6…`;
     - drei lineare `(8, 9⁴, 5)`-Klassen. Sie sind weder Punktierung einer `(9, 9⁴, 6)`- noch Verkürzung einer `(9, 9⁵, 5)`-Klasse; als 8-Bögen in `PG(3, 9)` liegen sie also in keinem 9-Bogen.
2. **Lineare Vollständigkeit:** Jede lineare Klasse, ob aus Bögen, Dualcodes oder Glynn, kommt in der Tabelle vor („nicht in der Tabelle: 0“ in allen 15 Zellen).
3. **Dualität:** `[n, k]` und `[n, n−k]` haben gleich viele lineare Klassen, soweit beide in der Tabelle stehen: `(10,4)` ↔ `(10,6)`: 1 = 1; `(9,4)` ↔ `(9,5)`: 2 = 2; `(10,5)` selbstdual: 2.
4. **Bögen.** Aus der Rechnung folgen bekannte Aussagen, die mit der Literatur übereinstimmen (Literatur aus der Erinnerung, C):
   - Segre: `(q+1)`-Bögen in `PG(2,q)` und `PG(3,q)` (`q` ungerade) sind Kegelschnitt bzw. Normkurve; je 1 ✓.
   - In `PG(2, 9)` gibt es nur eine Klasse von 9-Bögen (`(9,3)`: 1), also keinen vollständigen 9-Bogen. Die zweite Klasse von 8-Bögen (`(8,3)`: 2) liegt damit in keinem 9-Bogen und ist vollständig: genau eine Klasse vollständiger 8-Bögen ✓.
   - `PG(4, 9)`: genau zwei 10-Bögen, Normkurve und Glynn ✓.
   - Ein Abgleich mit den Tabellen von Hirschfeld–Storme im Original steht aus.
5. **Gegen frühere Läufe:**
   - Klassenzahlen, `|Aut|` und Linearität gleich Nr. 317/324/325/330.
   - Spezieszahlen gleich EW (96, 56, 15) bzw. Nr. 317 (11). Die Zahl 7 affiner Ebenen ist klassisch.
   - Die Namen der `t = 7`-Kette sind gleich (§1).
6. **Format KÖ 2016:** Die Tabelle oben entspricht Kokkala–Östergård 2016, Tab. 1–4 (Klassen je `(n, k)`, getrennt nach linear). Die Spalte „additiv“ ist hinzugefügt; `|Aut|` steht je Klasse in §2.3/2.4.

## 3. Teil B: `CAN(t, 11, 9)`

### 3.1 Bezeichnungen

- `A` ist ein `CA(N; t, 11, 9)` mit `N = 9^t + d` Zeilen.
- Für eine Spaltenmenge `J` und ein Tupel `α ∈ [9]^J` ist die **Faser** `W_α` die Menge der Zeilen mit `α` auf `J`.
  - Es gilt `|W_α| = 9^{t−|J|} + E_α` mit Überschuss `E_α ≥ 0`.
  - `Σ_α E_α = d`.
  - Für `j ∈ J` gilt `E_{α∖j} = Σ_x E_{α(j→x)}` (Randsummen).
- Die Faser heißt **exakt**, wenn `E_α = 0`. Für `|J| = 1` ist die Faser eine Schicht.

### 3.2 Lemma 1′ (exakte Schicht; verallgemeinert Lemma 1 aus `R4_APLUS_HEBEN_OPUS.md`)

Sei `X` die Schicht eines Symbols in einer Spalte, auf den übrigen 10 Spalten, und sei sie exakt. Dann ist `X` ein `(10, 9^{t−1}, 12−t)_9`-Code. Sei `μ(X) = min_{w ∉ X} m(w)`, wobei `m(w)` die Zahl der `t`-Mengen `S` ist, auf denen `w|_S` mit einem Codewort übereinstimmt.

**Lemma 1′ (bewiesen, wörtlich wie dort Lemma 1 mit `r = 0`, `q + 1` durch 10 und 4 durch `t` ersetzt).** Es gilt `(C(10,t) − μ)·d ≥ μ·(9^t − 9^{t−1})`.

Begründung:
- Auf einer `t`-Menge stimmt höchstens ein Codewort mit `w` überein, denn zwei Codewörter teilen höchstens `t − 2` Stellen.
- Die Zeilen außerhalb von `X` tragen höchstens `d` Vorkommen je `t`-Menge, deren Tupel in `X_S` liegt.
- Es gilt `m(w) ≥ μ` für jedes `w ∉ X`. Für `w ∈ X` gilt `m(w) = C(10,t) ≥ μ`.
- Dass `μ ≥ 1` gilt, heißt „keine Verlängerung zur Länge 11“ (0 Kandidaten, erneut geprüft mit `cand2`).

**μ je Klasse, zwei Programme:**
- **Programm 1** (`mu.c`): Projektionstabellen. Aufgezählt werden alle `w`, die mit einem Bahnvertreter von `Aut(X)` an mindestens `t` Stellen übereinstimmen. Das deckt jedes `w` mit `m(w) ≥ 1` ab; die Vertreter der Codewortbahnen stammen aus den Traces-Erzeugern. Gerechnet auf den Kettenvertretern.
- **Programm 2** (`mu2.py`):
  - lineare `X`: eigene Konstruktion (RS, Glynn). Es gilt `m(w) = #{S : h_S·w = 0}`, mit `h_S` dem Dualwort vom Träger `S`. Aufgezählt werden alle `9^{11−t}` Nebenklassen.
  - nichtlineares `X`: Anker-Aufzählung mit sortierten Tupellisten.

| `t` | Klasse `X` | `C(10,t)` | μ (P1) | μ (P2) | kleinste Werte (P2) | Lemma 1′: `d ≥` |
|---|---|---|---|---|---|---|
| 4 | RS `[10,3,8]` | 210 | 9 | 9 | 9, 12, 14, 15 | 262 |
| 5 | RS `[10,4,7]` | 252 | 14 | 14 | 14, 18, 20, 22 | 3088 |
| 6 | Normkurve `[10,5,6]` | 210 | 14 | 14 | 14, 17, 19, 20 | |
| 6 | Glynn `[10,5,6]` | 210 | 18 | 18 | 18, 19, 21, 22 | |
| 6 | nichtlinear `4b84…` | 210 | 14 | 14 | 14, 16, 17, 18 (gleiches Histogramm) | 33743 (Minimum über die drei) |
| 7 | `[10,6,5]` | 120 | 9 | 9 | 9, 12, 15, 36 | 344719 |

`t = 4` reproduziert μ(9) = 9 aus `R4_APLUS_HEBEN_OPUS.md`.

### 3.3 Satz B_j (exakte Faser über `j` Ankerspalten)

Sei `|J| = j`, `P'` die übrigen `11 − j` Spalten, `t − j ≥ 2` und `t ≤ 11 − j`. Sei `W = W_α` exakt.
- Dann ist `Y = W|_{P'}` ein `OA(9^{t−j}; t−j, 11−j, 9)` mit Index 1, also ein `(11−j, 9^{t−j}, 12−t)_9`-Code. Er steht in der Tabelle: Zelle `(11−j, t−j)`.
- `Cand(Y)` ist die Menge der Wörter auf `P'` mit höchstens `t − j` Übereinstimmungen mit jedem Wort von `Y`. Das ist genau die Kandidatenmenge des Kettenschritts.
- `U = Y ∪ Cand(Y)` und `u_j = max_Y min_S |U_S|`, mit `S` über die `t`-Mengen von `P'`.

**Satz B_j (bewiesen; für j = 2 die Verallgemeinerung von Satz B aus `R4_APLUS_HEBEN_OPUS.md`).** Es gilt

`d ≥ G_j − B_j · Σ_{i∈J} E_{α∖i}`, mit `G_j = 9^{t−j} + j(9^{t−j+1} − 9^{t−j}) − u_j` und `B_j = C(11−j, t−j+1) − 1`.

*Beweis.*
1. *Familien.* Für `i ∈ J` sei `F_i` die Menge der Zeilen mit `α` auf `J ∖ i` und einem anderen Wert als `α_i` in Spalte `i`.
   - Die `F_i` sind paarweise disjunkt und disjunkt zu `W`.
   - Es gilt `|F_i| = |W_{α∖i}| − |W| = 9^{t−j+1} + E_{α∖i} − 9^{t−j}`. Dabei ist `|W_{α∖i}| ≥ 9^{t−j+1}`, weil die Faser über `j − 1` Spalten Stärke `t − j + 1` hat.
2. *Gut und schlecht.* `c ∈ F_i` heißt gut, wenn `c|_{P'} ∈ Cand(Y)`. Sonst gibt es `y ∈ W` und eine `(t−j+1)`-Menge `T ⊆ P'` mit `c_T = y_T`.
   - Ordne `c` dem Paar `(T, y_T)` zu.
   - `c` und `y` liegen beide in `W_{α∖i}`. Das ist auf seinen `12 − j` freien Spalten ein CA der Stärke `t − j + 1` mit Überschuss `E_{α∖i}` auf jeder `(t−j+1)`-Menge.
   - Einem Tupel `τ` auf `T` werden höchstens `mult(τ) − 1` Zeilen zugeordnet.
   - Also gilt `|Bad_i| ≤ C(11−j, t−j+1)·E_{α∖i}`.
3. *Zählen auf einer `t`-Menge `S ⊆ P'`.* Die Zeilen von `W` und alle guten Zeilen haben auf `P'` Wörter aus `U`, also Tupel aus `U_S`. `A` deckt alle `9^t` Tupel. Die `9^t − |U_S|` übrigen brauchen andere Zeilen. Also gilt `N ≥ |W| + Σ_i |Good_i| + 9^t − |U_S|`.
4. Mit `|Good_i| ≥ |F_i| − |Bad_i|` und `S` so gewählt, dass `|U_S|` minimal ist, folgt die Behauptung. `□`

Bei `j = 2`, `t = 4` und `Y` desarguessch ist `Cand(Y)` die Menge der 648 Parabeln (Segre). Dann ist `G_2 = 648 = (q−1)q²` und `B_2 = 83`, also genau der dortige Satz B. **Neu:** Die Desargues-Annahme entfällt. Für jede der 11 Spezies von 7-MOLS(9) gilt `|Cand(Y)| ≤ 648` (Nr. 317: 648, 216, 216, 96, 96, 54, 36, 0, 0, 0, 0), also `u_2 = 729`.

Rechnung (`satzb.py`; `cand2` aus `mds_q9_t7`, dessen Kandidatenzahlen in Nr. 317/324/325/330 zweitgeprüft sind):

| `t` | j | `Y`-Zelle | Klassen | `|Cand(Y)|` (Werte) | `u_j` | `G_j` | `B_j` |
|---|---|---|---|---|---|---|---|
| 4 | 2 | `(9, 9², 8)` | 11 | 0, 36, 54, 96, 216, 648 | 729 | 648 | 83 |
| 5 | 2 | `(9, 9³, 7)` | 1 | 5832 | 6561 | 5832 | 125 |
| 5 | 3 | `(8, 9², 7)` | 15 | 0 … 1080, 1296 | 1377 | 648 | 55 |
| 6 | 2 | `(9, 9⁴, 6)` | 3 | 52488 | 59049 | 52488 | 125 |
| 6 | 3 | `(8, 9³, 6)` | 5 | 0, 11664 | 12393 | 5832 | 69 |
| 7 | 2 | `(9, 9⁵, 5)` | 3 | 0, 472392 | 531441 | 472392 | 83 |
| 7 | 3 | `(8, 9⁴, 5)` | 6 | 0, 52488, 104976 | 111537 | 52488 | 55 |

In allen Fällen gilt `min_S |U_S| = |U|`. Für `j = 4` wird `G_4` negativ, zum Beispiel bei `t = 7` mit `|Cand| = 46656` für `(7, 9³, 5)`. Für `j = 4` liefert die Methode also nichts.

### 3.4 Gegenspieler

Satz B_j gibt nur etwas, wenn eine exakte Faser mit kleinen Randüberschüssen existiert. Der Gegenspieler wählt `E ≥ 0` auf `[9]^J` mit `Σ E = d`. Er gewinnt bei `d`, wenn jede exakte Zelle `α` die Bedingung `L(α) := Σ_{i∈J} E_{α∖i} ≥ s(d) := ⌈(G_j − d)/B_j⌉` erfüllt.

**j = 2, exakt (bewiesen).** Seien `e_a` die Zeilensummen und `f_b` die Spaltensummen von `E`.
- Billige Zellen (`e_a + f_b < s`) müssen nicht exakt sein. Das ist genau dann erfüllbar, wenn jede Zeile `a` mindestens so viel Masse wie billige Zellen hat und ebenso jede Spalte. Eine Lösung baut man aus Einsen auf den billigen Zellen und einem Rest ohne Schranken.
- Die Zeilenbedingungen folgen aus der für die Zeile mit kleinstem `e_a = x`: Es braucht mindestens `9 − x` Spalten mit `f_b ≥ s − x`. Entsprechend für die Spalten mit `y = min f_b`.
- Daraus ergibt sich eine geschlossene Mindestsumme für `(x, y)` (`adv2_feasible`).
- `x = 0` oder `y = 0` heißt exakte Schicht und ist nur mit `d ≥` Lemma-1′-Wert erlaubt.
- Für `t = 4` ergibt das **36**, wie die vollständige Partitionsaufzählung in `aplus_heben/satz_b_bound.py`. Für `t = 5, 6, 7` ergibt es **81**. Mehr geht mit `j = 2` nicht: Mit `E ≡ 1` ist keine Faser exakt, und es gilt `d = 81`.

**j = 3, verfeinerte Mittelung (bewiesen).** Sei `N` die Menge der nicht exakten Zellen, `m = |N| ≤ d`, und `Z` das Komplement.
- Es gilt `Σ_{α∈Z} L(α) = Σ_β E_β · |nb(β) ∩ Z|`. Dabei ist `nb(β)` die Menge der 24 Zellen, die mit `β` eine Gerade teilen.
- Wegen `E_β ≥ 1` auf `N` folgt `Σ_{α∈Z} L(α) ≤ 24d − Σ_{β∈N} |nb(β) ∩ N| = 24d − 2e(N)`.
- `e(N)` ist die Kantenzahl von `N` im Turmgraphen. Nach Konvexität gilt `e(N) ≥ e_min(m) = 3 Σ_ℓ C(c_ℓ, 2)` bei gleichmäßiger Verteilung von `m` auf die 81 Geraden je Richtung.
- Also braucht der Gegenspieler ein `m ≤ d` mit `(729 − m)·s(d) ≤ 24d − 2e_min(m)`.
- Ohne den Kantenterm und mit `m = d` ergibt sich die einfache Mittelung: 199 / 556 / 711.

### 3.5 Ergebnis und Grenzen der Methode

| `t` | Lemma 1′ (exakte Schicht) | B_2 | B_3 | **c** | `CAN(t, 11, 9) ≥` | Grenze der Methode |
|---|---|---|---|---|---|---|
| 4 | 262 | **36** | – | 36 | **6597** | B_2 exakt ausgeschöpft |
| 5 | 3088 | 81 | **210** | 210 | **59259** | B_3 ≤ 243 |
| 6 | 33743 | 81 | **729** | 729 | **532170** | B_3 = 729 erreicht |
| 7 | 344719 | 81 | **729** | 729 | **4783698** | B_3 = 729 erreicht |

- Jede Spalte gilt für sich. `c` ist das Maximum aus B_2 und B_3; B_2 berücksichtigt den Fall einer exakten Schicht über Lemma 1′.
- **Grenze** (`adv3_upper.py`): Zwei Konfigurationen erfüllen alle von Satz B_3 benutzten Ungleichungen.
  - `E ≡ 1` mit `d = 729`.
  - Für `t = 5` zusätzlich drei disjunkte lateinische Quadrate: `E_abc = 1` genau für `c ≡ a + b (mod 3)`. Dann hat jede Gerade die Summe 3, und es gilt `d = 243`.
- Bei `t = 6, 7` ist B_3 damit ausgeschöpft. Bei `t = 5` liegt das wahre Gegenspieler-Optimum zwischen 210 und 243. **Vermutung:** 243, dann `CAN(5, 11, 9) ≥ 59292`.
- Ein ganzzahliges Programm (HiGHS) fand im Zeitlimit von 120 s nicht einmal die bekannte Lösung bei `d = 243` und wurde verworfen.
- Zur Frage im Auftrag: **Ja.** Das Satz-B-artige Argument liefert bei `t ≥ 5` weit mehr als 9. Mit `j = 2` sind es 81. Mit drei Ankerspalten sind es 210 bzw. 729, weil die exakten Fasern `Y` dort fast immer eindeutig oder höchstens doppelt fortsetzbar sind.

## 4. Kontrollen (Zusammenfassung)

| Kontrolle | Ergebnis |
|---|---|
| Spezies- und Klassenzahlen gegen EW/Nr. 317–330 | gleich, alle 15 Zellen |
| Hashpräfixe gegen Nr. 330 | gleich |
| lineare Vollständigkeit, Dualität, Glynn | bestanden |
| Abschluss unter Verkürzen/Punktieren | bestanden |
| Additivität: Positivkontrolle (RS), Zertifikat für jeden positiven Befund | bestanden |
| μ: zwei Programme (andere Vertreter, andere Methode) | gleich für alle 6 Klassen, bei der nichtlinearen gleiches Histogramm |
| μ ≥ 1: 0 Kandidaten (`cand2`) für alle Klassen `(10, 9^{t−1})` | bestanden |
| Satz B_2 bei `t = 4` gegen `aplus_heben/satz_b_bound.py` (Partitionsaufzählung, `output.txt` dort) | 36 = 36 |
| Grenze B_3 (explizite Konfigurationen) | erfüllt (729; 243 bei `t = 5`) |
| Gates | `sha256sum -c verifiers/SHA256SUMS` 3/3 OK; `git diff origin/main -- verifiers/` leer. Kein Array erzeugt, also kein Verifierlauf. |

## 5. Belegarten und Vorbehalte

- **Tabelle (Teil A):** B-r-Kandidat für Linearität, Additivität und `|Aut|`. Die Vollständigkeit ist die der Ketten: Nr. 317/324/325/330, gestützt auf LKT 1991 und die EW-Listen; dort B-r bzw. B-r beantragt, Gegenlese teils offen.
- **Additivitätskriterium:** bewiesen (§2.2). Positive Befunde sind zertifiziert. Negative Befunde beruhen auf Teilbarkeit von `|Aut|` (Traces), Transitivität (nauty + sympy) oder der Vererbung auf Verkürzungen.
- **Lemma 1′, Satz B_j, Gegenspieler-Reduktionen:** Handbeweise hier, **nicht gegengelesen (C bis zur Gegenlese)**. Ihre Rechengrößen sind B-r-Kandidaten: μ mit zwei Programmen; `|Cand(Y)|` aus `cand2`, in den Vorläufen zweitgeprüft; `u_j` mit einem Programm (einfache Mengenzählung).
- **`t = 4`:** Die Schranke 6597 ist jetzt **unbedingt** (relativ zu LKT und den Kandidatenzahlen der 11 Spezies). Die Annahme „exakte Fasern desarguessch“ aus `R4_APLUS_HEBEN_OPUS.md` entfällt.
- **Vermutung (C):** B_3 bei `t = 5` liefert genau 243.
- **Literatur:**
  - Hirschfeld–Storme, Ball–Gamboa–Lavrauw, Glynn 1986 und KÖ 2016 nur aus der Erinnerung bzw. dem GDR (C).
  - Dots Einzelschicht-Abzählung (Literaturwache §3) ist der Fall `μ = 1` von Lemma 1′.
  - Neuheit nicht geprüft.

## 6. Laufzeiten und Hardware

- Hardware: Intel Xeon @ 2,3 GHz, 4 Threads, 15 GiB; nauty/Traces 2.8.8; Python 3 mit numpy, sympy 1.14, scipy (nur für den verworfenen ILP-Versuch).
- Laufzeiten im Gesamtlauf: Klassen 149 s, Tabelle 228 s, Positivkontrolle 30 s, μ (P1) 121 s, μ (P2) 85 s, Satz B 25 s.
- Gesamtdauer: 637 s (Ende von `output.txt`).

## HANDOVER

```
branch: claude/q9-tabelle-ca
commit: siehe PR
target: A) Tabelle (n, 9^k, n-k+1)_9, k>=2, d>=5; B) CAN(t, 11, 9), t = 4..7
ergebnis A: 15 Zellen + Zeile n=11 (0); additiv nichtlinear genau (7,9^3,5) 0f6f… und (8,9^3,6) 368b…; Glynn = zweite lineare (10,9^5,6)
ergebnis B: CAN(4,11,9) >= 6597 (unbedingt), CAN(5,11,9) >= 59259, CAN(6,11,9) >= 532170, CAN(7,11,9) >= 4783698
live_record: keiner
run_log (letzte 3, unverändert): siehe docs/RUN_LOG.md (nicht geändert, Auftrag)
gate_status: verifiers SHA 3/3 OK, diff leer; kein Array
files: neu docs/fernziel/MDS_Q9_TABELLE_CA_OPUS.md, scripts/fernziel/q9_tabelle_ca/ / geaendert keine / geschuetzte Pfade: leer
deviations: t=7-Kette nicht neu klassifiziert (lineare Klassen aus Bögen, nichtlineare aus 2 Spezies; Namen gleich Nr. 330);
  ILP-Versuch zum B_3-Gegenspieler verworfen (Zeitlimit); Budget ca. 1 h Wanduhr / 1,5 CPU-h;
  THEOREMS/RUN_LOG/STATUS/ANSAETZE nicht geändert (Auftrag)
unverified: Lemma 1', Satz B_j, Gegenspieler-Reduktion j=2 und Mittelung j=3 (Handbeweise, C bis Gegenlese);
  Vollständigkeit der Ketten (EW-Listen, LKT); Literaturabgleich Bögen/BGL (C); B_3 bei t=5 genau 243 (Vermutung)
repro: cd scripts/fernziel/q9_tabelle_ca && ./run_all.sh > output.txt 2>&1; sha256sum -c SHA256SUMS
decision_question: Gegenlese von Satz B_j und der j=3-Mittelung (Vorhersage: t=6,7 je +729, t=5 +210);
  danach Einträge in THEOREMS/RUN_LOG; Option: t=5 exakter Gegenspieler (Vorhersage 243, CAN(5,11,9) >= 59292)
```
