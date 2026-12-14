# SPEKTRAL-MESSUNG: Paaridentität (II) und Periodizität der besten Arrays (`docs/fernziel/messung/SPEKTRAL_MESSUNG.md`)

- **Datum / Phase:** 09.12.2026, R3/R4 (`t = q`, `k = q + 2`), Ideenrunde Korrelationen ([Sichtung](../R3_TQ_IDEEN_KORRELATION_SICHTUNG_CLAUDE.md), [Fable „Vorab“](../claude/R3_TQ_IDEEN_KORRELATION_FABLE.md)). Auftrag: [`AUFTRAG_SPEKTRAL_MESSUNG.md`](../auftraege/AUFTRAG_SPEKTRAL_MESSUNG.md). Ausführung: Claude Code (Cloud), eine Sitzung, Branch `claude/spektral-messung-auftrag-d1649j`, Basis `main @ ed6d5b0`.
- **Lauf-ID:** `SPEKTRAL-MESSUNG`. **Zielzellen:** `CA(340; 4, 6, 4)`, `CA(4250; 5, 7, 5)`, Kontrollfall `CA(33; 3, 5, 3)`.
- **Modus:** Messung und Identitätsprüfung, keine Suche, keine Beweise. Werkzeug: [`spektral_messung.py`](../../../scripts/fernziel/messung/spektral_messung.py) (eigener Code, nur Standardbibliothek; nutzt `read_array`, `ca_missing` aus [`satz_t_messung.py`](../../../scripts/fernziel/messung/satz_t_messung.py)), Lauf über [`run_spektral.sh`](../../../scripts/fernziel/messung/run_spektral.sh). Alle Größen ganzzahlig oder als `Fraction`. Zufall nur in Gate 0 (K2 plus Zufallspunkte, `random.Random(seed)`, Seeds 1, 2, 3).
- **Hardware:** Intel Xeon @ 2,30 GHz, 4 Kerne (genutzt 1); Python 3.13.18.
- **Zeit:** Gesamtlauf 5,7 s (Gate 0 3,8 s, `q = 5` 1,9 s). Zwei Gesamtläufe, alle Ausgaben (CSV und TXT) byte-gleich. `moves/sec` entfällt.
- **Bestwert:** entfällt (Messung, kein Array erzeugt).
- **Belegart:** Rechnung exakt, vollständig gezählt. Gate 0 bestanden. Die Abbruchregel greift nicht: (II) gilt an K2 exakt, Faktor 1 (Lesart von `C(m,2)` siehe unten).

## Arrays

Quelle wie in [`ORDNUNG_MESSUNG.md`](ORDNUNG_MESSUNG.md): `chrispbsmolen/ca-tools` @ `0030f9bd97c2692e8de8254beb92e18f6b20a644`, Sparse-Clone von `table/arrays`, nur gelesen, kein Code aus ca-tools ausgeführt.

| Zelle | Datei | SHA-256 |
|---|---|---|
| `(4, 6, 4)` | `CA_340_4_6_4.txt` | `dd10b6b7…de20b` |
| `(5, 7, 5)` | `CA_4250_5_7_5.txt` | `0fb696c8…505ec` |
| `(3, 5, 3)` | `CA_33_3_6_3.txt` ohne eine Spalte | `cd9d6a68…5f297` |

- Vor der Messung mit eigenem Code (`ca_missing`) als `CA(N; q, q+2, q)` geprüft: 0 fehlende Tupel, keine doppelten Zeilen.
- Zusätzlich beide Verifier, aus dem Repo nur gelesen, `ca_verify` nach außerhalb des Repos kompiliert: Exit 0 / 0; Negativkontrolle (letzte Zeile gestrichen) Exit 1 / 1, für alle drei Arrays.
- `(3, 5, 3)`: alle 6 Varianten (je eine Spalte gestrichen) gerechnet. Alle exakten Werte sind gleich; die CSV-Dateien unterscheiden sich nur in der Zeile `dft_maxabw` (Rundungsfehler des Gleitkomma-Zweitwegs, `1,4·10⁻¹⁴` bzw. `2,8·10⁻¹⁴`).

## Lesarten

- **`C(m,2)` in `Q̂`:** Der Auftrag setzt `C(m,2) = 0` für `m < 2`. Fable setzt das Gewicht bei `τ = 0` (`m = −1`) auf 1, also `C(m,2) = m(m−1)/2` als Polynom; nur `m = −1` unterscheidet sich. Die Gate-0-Kontrolle `Q̂ = a_{q+2} = M` geht nur mit Fables Lesart auf. Gerechnet ist mit Fables Lesart (`Q̂`). Die wörtliche Lesart (`Q̂_lit = Q̂ − a_{q+2}`) steht als Kontrolle daneben. Mit ihr ist (II) an K2 und an allen Arrays verletzt, und zwar um den Summanden `a_{q+2}`, nicht um einen Faktor.
- **`n₀`, `P₁`, `G`** wie in [`R3_TQ_DICHOTOMIE_FABLE.md`](../claude/R3_TQ_DICHOTOMIE_FABLE.md) Q4 und in `korrelation_messung.py`: `L` ist die Zahl der belegten Geraden, `P₁ = L − nB`, `t(x)` die Zahl der belegten Geraden durch `x ∉ S`, `n₀ = #{x ∉ S : t = 0}`, `G = Σ_{x∉S, t≥1} C(t−1, 2)`.
- **`X`** `= Σ_F (a_F b_F − m_F)` über alle 2-Flächen, mit `a_F`, `b_F` den Projektionsgrößen von `S ∩ F`.
- **(III) allgemein:** Für `D₁ ≠ 0` ist zusätzlich die Form `n₀ + qP₁ + G + D₁ + Rep = rechte Seite von (III)` geprüft. Sie folgt aus (II) und der Q4-Bilanz; das ist meine Umformung, nicht Teil des Auftrags.
- **Massenanteile:** `a_{q+2}/M` ist der Anteil bei `τ = 0`, `a_{n−1}/M` der bei `τ = 1`, der Rest (`τ ≥ 2`) als Ergänzung.
- **P4, XOR-Kodierung:** Symbol `s ∈ {0, 1, 2, 3}` als 2-Bit-Wort, Addition `s ⊕ s′` je Koordinate, also `(Z_2²)^6 ≅ F_2^{12}`.

## Gate 0

Ausgabe: [`out/spektral_gate0.txt`](../../../scripts/fernziel/messung/out/spektral_gate0.txt), Rohzahlen [`spektral_gate0.csv`](spektral_gate0.csv). **Ergebnis: GATE0 PASSED** (26 Prüfungen, 0 Fehler).

| Prüfung | Vorhersage | Messung |
|---|---|---|
| K2 `q = 3` (`N = 81`) | `Q̂ = a_5 = M`, nur `a_0, a_5 > 0`; (II) exakt; `|K| = 3⁴`, `s = 1` | `Q̂ = a_5 = M = 13 122`; (II) `43 740 = 43 740`; `|K| = 81`, `s = 1` |
| K2 `q = 4` (`N = 1 024`) | dasselbe, `|K| = 4⁵` | `Q̂ = a_6 = M = 3 145 728`; (II) `11 796 480 = 11 796 480`; `|K| = 1 024`, `s = 1` |
| K2 `q = 5` (`N = 15 625`) | dasselbe, `|K| = 5⁶` | `Q̂ = a_7 = M = 976 562 500`; (II) `4 101 562 500 = 4 101 562 500`; `|K| = 15 625`, `s = 1` |
| K2 `q = 3, 4, 5`: (III) (`D₁ = 0`) | Gleichheit | `1 782`, `49 152`, `1 375 000`, je beide Seiten |
| K2 `q = 3, 4, 5`: wörtliche Lesart `C(m,2) = 0` für `m < 2` | (II) verletzt | `Q̂_lit = 0`, (II) verletzt |
| Würfel `[3]^5` | `Q̂ = 0`; (II) exakt | `Q̂ = 0`; (II) `328 050 = 328 050` |
| K2 `q = 3` + 7 Zufallspunkte (Seed 1) | (II) exakt | `N = 88`, `D₁ = 74`, `Q̂ = 12 666`; (II) `49 626 = 49 626` |
| K2 `q = 3` + 40 Zufallspunkte (Seed 2) | (II) exakt | `N = 121`, `D₁ = 460`, `Q̂ = 10 110`; (II) `84 888 = 84 888` |
| K2 `q = 4` + 60 Zufallspunkte (Seed 3) | (II) exakt | `N = 1 084`, `D₁ = 724`, `Q̂ = 3 124 576`; (II) `12 932 608 = 12 932 608` |
| Negativkontrolle: (II) mit `d + 1` an K2 `q = 3` | verletzt | `43 740 ≠ 44 226` |
| Beschädigte Arrays (letzte Zeile gestrichen) | nicht abdeckend | fehlend 10 / 10 / 7 Tupel (`q = 3` / `4` / `5`) |

Zusatzinformation K2 `q = 4` in XOR-Kodierung: `|K| = 64` (Rang 6 über `F_2`).

**Eingebaute Kontrollen** (bei jeder Menge, alle ohne Abweichung):
- `Σ_k a_k = q^n·N`, alle `a_k ≥ 0`, `M = N(q^n − N)`.
- `a_k` zusätzlich über eine Gleitkomma-DFT von `1_S` (zweiter Weg, gerundet; größte Abweichung `3·10⁻⁸` bei `q = 5`).
- `D_i` aus Übereinstimmungsmomenten, bei `N ≤ 1 100` zusätzlich direkt über alle Paare.
- `D₁` zusätzlich über Geraden, `D₂` über Flächen, `X` zusätzlich als `Σ_{x∉S} C(t(x), 2)`.
- P4: `K` zusätzlich durch Einzelprüfung jedes Kandidaten (außer K2 `q = 5`). Bei `q = 5` zusätzlich `a_k(S) = |K|²·Σ_{τ(v) = n−k} |Ŵ(v)|²` für alle `k`.

## P1 — Abstandsverteilung und Spektrum

Gemessen wurden die Abstandsverteilung `D_i` (geordnete Paare, `D_0 = N`) und daraus `a_k = Σ_i D_i K_k(i)`. CSV: [`spektral_33_3_5_3.csv`](spektral_33_3_5_3.csv), [`spektral_340_4_6_4.csv`](spektral_340_4_6_4.csv), [`spektral_4250_5_7_5.csv`](spektral_4250_5_7_5.csv).

| `i` bzw. `k` | `q = 3`: `D_i` | `a_k` | `q = 4`: `D_i` | `a_k` | `q = 5`: `D_i` | `a_k` |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 33 | 1 089 | 340 | 115 600 | 4 250 | 18 062 500 |
| 1 | 0 | 0 | 30 | 160 | 0 | 593 750 |
| 2 | 120 | 180 | 2 574 | 3 408 | 59 250 | 4 000 000 |
| 3 | 540 | 720 | 19 372 | 25 920 | 651 000 | 0 |
| 4 | 210 | 5 940 | 29 678 | 169 136 | 1 943 500 | 937 500 |
| 5 | 186 | 90 | 43 482 | 995 616 | 5 056 750 | 33 031 250 |
| 6 | | | 20 124 | 82 800 | 6 532 250 | 245 968 750 |
| 7 | | | | | 3 815 500 | 29 437 500 |
| `M = Σ_{k≥1} a_k` | | 6 930 | | 1 277 040 | | 313 968 750 |
| `Q̂` | | 270 | | 119 904 | | 60 312 500 |
| `Q̂_lit` | | 180 | | 37 104 | | 30 875 000 |

## P2 — Identitäten

Gemessen wurden beide Seiten von (II), (III) und `Rep = D₂ − X`.

| | `q = 3` | `q = 4` | `q = 5` |
|---|---:|---:|---:|
| `N`, `d` | 33, 6 | 340, 84 | 4 250, 1 125 |
| (II) links `B(D₁+D₂)` | 3 240 | 666 624 | 185 156 250 |
| (II) rechts `N[(q−1)B + C(q+1,2)d] + Q̂` | 3 240 | 666 624 | 185 156 250 |
| **(II)** | **gilt, Faktor 1** | **gilt, Faktor 1** | **gilt, Faktor 1** |
| (II) mit `Q̂_lit` | verletzt (−90) | verletzt (−82 800) | verletzt (−29 437 500) |
| `L`, `P₁`, `n₀`, `G` | 165, 30, 0, 0 | 2 025, 489, 6, 213 | 29 750, 7 875, 0, 14 125 |
| **(III)** (`D₁ = 0`) links `n₀ + qP₁ + G` | 90 | 2 175 (nicht anwendbar, `D₁ = 30`) | 53 500 |
| (III) rechts | 90 | 2 256 | 53 500 |
| **(III)** | **gilt** | – | **gilt** |
| (III) allgemein, links `+ D₁ + Rep` | 90 | 2 256 | 53 500 |
| `D₂`, `X`, **`Rep`** | 120, 120, **0** | 2 574, 2 523, **51** | 59 250, 59 250, **0** |

`Q̂/B` bei `q = 5` ist `19 300`, gleich Fables Rückrechnung.

## P3 — Kennzahlen

Gemessen wurden die Kennzahlen des Auftrags als exakte Brüche.

| | `q = 3` | `q = 4` | `q = 5` |
|---|---|---|---|
| `Q̂/(qB²)` | `10/81` ≈ 0,1235 | `3747/8192` ≈ 0,4574 | `772/625` = 1,2352 |
| `a_{q+2}/M` (`τ = 0`) | `1/77` ≈ 0,0130 | `345/5321` ≈ 0,0648 | `314/3349` ≈ 0,0938 |
| `a_{n−1}/M` (`τ = 1`) | `6/7` ≈ 0,8571 | `20742/26605` ≈ 0,7796 | `463/591` ≈ 0,7834 |
| Rest `τ ≥ 2` | `10/77` ≈ 0,1299 | `4138/26605` ≈ 0,1555 | `1234/10047` ≈ 0,1228 |
| `Rep` | 0 | 51 | 0 |
| `D₁` | 0 | 30 | 0 |

## P4 — Periodizität

Gemessen wurde die Stabilisatorgruppe `K = {v : S + v = S}` (Kandidaten `v = y − x₀`, `x₀` die kleinste Zeile) und, falls `K ≠ 0`, der Quotient `W = Λ(S)`. CSV: [`spektral_p4_340_4_6_4.csv`](spektral_p4_340_4_6_4.csv), [`spektral_p4_4250_5_7_5.csv`](spektral_p4_4250_5_7_5.csv), [`spektral_tau_4250_5_7_5.csv`](spektral_tau_4250_5_7_5.csv).

| Fall | `|K|` | Basis von `K` | Korang `s` | `|W|` | `δ = |W| − q^{s−2}` |
|---|---:|---|---:|---:|---:|
| `q = 5`, `Z_5^7` | **125** | `(1,0,0,1,3,0,0)`, `(0,1,0,2,2,0,0)`, `(0,0,1,3,1,0,0)` | **4** | **34** | **9** |
| `q = 4`, `Z_4^6` | 1 | – | 6 | 340 | 84 |
| `q = 4`, `(Z_2²)^6` (XOR) | 1 | – | 6 | 340 | 84 |

**Quotient bei `q = 5`.**
- `Λ: F_5^7 → F_5^4`, `x ↦ Hx`, mit den Zeilen von `H` als Basis von `K^⊥`: `(4,3,2,1,0,0,0)`, `(2,3,4,0,1,0,0)`, `(0,0,0,0,0,1,0)`, `(0,0,0,0,0,0,1)`.
- Spalten `λ_0, …, λ_6`: `(4,2,0,0)`, `(3,3,0,0)`, `(2,4,0,0)`, `(1,0,0,0)`, `(0,1,0,0)`, `(0,0,1,0)`, `(0,0,0,1)`. Sie sind paarweise linear unabhängig. `λ_0, …, λ_4` liegen im Unterraum `⟨e_1, e_2⟩`.
- `|W|·|K| = 34·125 = 4 250 = N`, also `S = Λ^{−1}(W)`, und `d = δ·q^{n−s} = 9·125 = 1 125`.
- `W` (34 Punkte, Koordinaten hintereinander): `0000 0023 0042 0113 0201 0344 0430 1010 1043 1111 1204 1334 1420 1442 2041 2104 2231 2322 2340 2413 3014 3133 3202 3221 3240 3313 3401 4032 4120 4142 4203 4212 4301 4424`.

**`Ŵ` nach `τ(v) = #{i : ⟨v, λ_i⟩ = 0}`**, `v ∈ F_5^4`. `Σ|Ŵ|²` ist je Klasse `{cv : c ∈ F_5^*}` ganzzahlig und so exakt gerechnet. Der Anteil ist auf `Σ_{v≠0} |Ŵ(v)|² = 20 094` bezogen.

| `τ(v)` | Anzahl `v` | `Σ |Ŵ(v)|²` | Anteil |
|---:|---:|---:|---:|
| 0 | 64 | 1 884 | 0,0938 |
| 1 | 352 | 15 742 | 0,7834 |
| 2 | 164 | 2 114 | 0,1052 |
| 3 | 20 | 60 | 0,0030 |
| 4 | 0 | 0 | 0 |
| 5 | 16 | 256 | 0,0127 |
| 6 | 8 | 38 | 0,0019 |
| 7 (`v = 0`) | 1 | 1 156 = `34²` | – |

Mit `|K|² = 15 625` ergibt die Tabelle genau `a_k(S)` aus P1 (`k = n − τ`).

**Rang-Konstruktion:** Im Repo liegt kein Code der Rang-Konstruktion aus [`R3_RANG_ALLGEMEIN.md`](../R3_RANG_ALLGEMEIN.md). [`r3_rang_konstruktion_pruefung.py`](../../../scripts/pruefer/r3_rang_konstruktion_pruefung.py) prüft O4 nur über Primkörpern `F_s`. Für `q = 5` ist `s = 4` nötig. Kein Rang-Array erzeugt, Punkt entfällt.

## Reproduktion

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/chrispbsmolen/ca-tools && git -C ca-tools sparse-checkout set table/arrays
git -C ca-tools fetch --depth 1 origin 0030f9bd97c2692e8de8254beb92e18f6b20a644 && git -C ca-tools checkout 0030f9bd97c2692e8de8254beb92e18f6b20a644
CA_TOOLS=$PWD/ca-tools scripts/fernziel/messung/run_spektral.sh
```

Prüfsummen aller Ausgaben: [`out/SPEKTRAL_SHA256SUMS`](../../../scripts/fernziel/messung/out/SPEKTRAL_SHA256SUMS). CSV in diesem Ordner (Kopien aus `out/`, `spektral_33_3_5_3.csv` ist die Variante ohne Spalte 0):
- [`spektral_gate0.csv`](spektral_gate0.csv) `84c6b580…`;
- [`spektral_33_3_5_3.csv`](spektral_33_3_5_3.csv) `cac69b75…`;
- [`spektral_340_4_6_4.csv`](spektral_340_4_6_4.csv) `5239e139…`;
- [`spektral_4250_5_7_5.csv`](spektral_4250_5_7_5.csv) `dadcbe60…`;
- [`spektral_p4_340_4_6_4.csv`](spektral_p4_340_4_6_4.csv) `317f6cd5…`, [`spektral_p4_4250_5_7_5.csv`](spektral_p4_4250_5_7_5.csv) `101cedae…`;
- [`spektral_tau_4250_5_7_5.csv`](spektral_tau_4250_5_7_5.csv) `62b06ffa…`.

Skripte: `spektral_messung.py` `cfd82553…`, `run_spektral.sh` `4e3ef93c…`.

## Abweichungen

- **`C(m,2)` bei `m = −1`:** Gerechnet ist mit Fables Gewicht 1 statt mit der Festlegung des Auftrags (0). Begründung und beide Werte: siehe Lesarten.
- **(III) bei `q = 4`:** nicht anwendbar (`D₁ = 30`). Zusätzlich ist die allgemeine Form mit `D₁ + Rep` geprüft; sie ist meine Umformung.
- **Rang-Array:** entfällt, kein Code im Repo (siehe P4).
- **Zusätzlich zum Auftrag:** Gleitkomma-DFT als zweiter Weg für `a_k`; Zweitwege für `D_i`, `D₁`, `D₂`, `X` und `K`; Rückrechnung der `a_k` aus `Ŵ`; `q = 3` in P1–P3; beide Verifier außerhalb von `verifiers/`.
- **Nicht gemacht:** die Typform aus Fables „Vorab“ (nicht im Auftrag); P4 bei `q = 3` (nicht im Auftrag).
- **`verifiers/`:** `sha256sum -c verifiers/SHA256SUMS` 3/3 OK, `git diff main -- verifiers/` leer, `test_verifiers.py` 23/23 (Binary lokal in `verifiers/` kompiliert, von `.gitignore` erfasst, danach gelöscht).
- Es wird kein Array erzeugt oder gemeldet.
