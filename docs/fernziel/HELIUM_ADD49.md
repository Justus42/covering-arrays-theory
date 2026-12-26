Außerhalb der Stufen, ungeprüft, kein Status.

# Prüfstein Ordnung 49: additive Suche nach Lemma DD (`HELIUM-ADD49`)

26.12.2026 · `HELIUM-ADD49` · Branch `exp/add49-helium` (Basis `main`) · Vorläufer: [`STAERKE5_Z2_OPUS.md`](STAERKE5_Z2_OPUS.md) (`z2add.c`), [`STAERKE5_ADDITIV_FABLE.md`](STAERKE5_ADDITIV_FABLE.md) (Lemma 2), [`HELIUM_Z49.md`](HELIUM_Z49.md) (Spreads [`scripts/fernziel/z49/spreads49.txt`](../../scripts/fernziel/z49/spreads49.txt)). Code und reproduzierbare Ausgabe: [`scripts/fernziel/add49/`](../../scripts/fernziel/add49/).

## 1. Gesamtergebnis (Kurzfassung)

**Frage:** Tritt bei Ordnung 49 dasselbe frühe Aussterben der additiven Suche wie bei Ordnung 25 (spätestens Tiefe 7 von 24 in allen 20 nicht desarguesschen Ebenen) auf, und bei welcher Tiefe?

**Antwort (ehrlich, ohne Hochrechnung):**

1. **Vollständige ungeseedete Suche bei Ordnung 49 bleibt offen (`status=limit`).** Weder die ungeseedete Suche auf `PG(2,49)` noch auf `Hall(49)`, `N(2,7)` oder `Zassenhaus(49)` schließt innerhalb des Zeitbudgets ab. Die reine Knuth-Diagnostik (ausdrücklich kein Befund, 10 000 Proben, Seed 1) liegt für alle 4 Ebenen und beide Paare bei `7,08–7,14 × 10¹²` Knoten; auf 1 Kern erreicht die neue, `20×` schnellere Lemma-DD-Bitmasken-Implementierung `add49.c` rund `38–39k` Knoten/s (`~2,8 × 10⁸` Knoten in 2 h je Ebene).
2. **Positivkontrolle `PG(2,49)` (gesetzt/seeded, nicht ungeseedet):** Beide analytischen Kegelschnitt-Bögen (Parabel `C_par` und Hyperbel `C_hyp`) aus `scripts/fernziel/z49/spreads49.txt` erfüllen Lemma DD und die Kopplungsbedingung `Q_j = C_par[j] · C_hyp[j]^{-1}` (`bad_diff=0`, `bad_q=0`). `add49` findet beide exakten Lösungen mit unabhängiger Verifikation (`verify_sol()` über alle `(x,t) ≠ 0`) ab gesetztem Präfix `nfix=6` (Tiefe 9) in `47 731` / `51 923` Knoten auf `{0,49}` und `57 692` / `55 669` Knoten auf `{0,1}` (`exact_match=True`).
3. **Gemessene Konfliktkante bei Ordnung 49:** In den ungeseedeten Präfix-Läufen (`10M` Knoten auf `{0,49}`, `2M` Knoten auf `{0,1}`) verschiebt sich die Abbruchkante von Tiefe `6 → 7` (Ordnung 25) auf Tiefe **`8 → 9`** (Ordnung 49): bei Tiefe 9 fallen in `10M` Knoten rund `3,83 × 10⁷` Domänenleerungen an, überwiegend durch Rang-1-Kollisionen (`r1_1 ≈ 68,9 %`, `r1_m ≈ 27,1 %`, `r0_1 ≈ 1,8 %`, `r0_m ≈ 2,2 %`), gleichverteilt über alle `8` `t`-Richtungen (`3,30–3,32M` je Richtung).
   - **Auffälligkeit auf `{0,49}` (Präfix `10M`):** `PG(2,49)` erreicht bereits Tiefe 11 (`2` Knoten, `2` `r0_1`-Leerungen bei Tiefe 12; `1 095 / 1 666` Leerungen bei Tiefe 11 sind `r0_1`), während `Hall(49)`, `N(2,7)` und `Zassenhaus(49)` bei `max_depth=10` bleiben (keine Knoten ab Tiefe 10). Auf `{0,1}` (`2M` Knoten) sind alle 4 Ebenen nicht unterscheidbar (`max_depth=10`).
4. **Neuer Struktur-Befund aus Ordnung 25 (`q=25`, exakt reproduziert gegen `z2add.c`):** Die `22` von `274` `C_3`-Zweigen von `PG(2,25)` im `F_25`-Unterkörper tragen **alle** Knoten der Tiefen 9–24 (`2 398 249 / 3 118 082 = 76,9 %`); **100 %** aller Domänenleerungen in `PG(2,25)` bei den Tiefen 9–13 sind exakte Rang-0-Koinzidenzen (`r0_1`: `|tmp|=1`, `C_k == M_{ijk}`, **0** Rang-1-Leerungen). Die übrigen `252` Zweige von `PG(2,25)` verhalten sich wie `Hall(25)` (Median `2 864` vs. `2 840` Knoten, Ende bei Tiefe 7).
5. **Aufgabe 3 (`F_7`-Skalar-Seed-Slice und gekoppelte Quotienten nach Fables Lemma 2):**
   - **Skalar-Seed-Slice** (`fix 3=1032 4=1032 5=2064` auf `{0,49}`, **nur Teilschnitt**, kein Ausschluss): repliziert das Ordnung-25-Muster exakt — `PG(2,49)` läuft bis Tiefe 17 ans `1M`-Limit mit `100 %` `r0_1`-Leerungen ab Tiefe 13; `Hall(49)` stirbt vollständig nach `16 124` Knoten (`max_depth=12`), `N(2,7)` nach `8 404` (`max_depth=10`), `Zassenhaus(49)` nach `4 416` (`max_depth=10`, wobei `4=1032` und `5=2064` bereits außerhalb der Domäne liegen).
   - **Gekoppelte Quotienten `(C, D)` (`coupled_test.c`, Fables Lemma 2):** **stirbt nicht früher.** Auf `q=9` (vollständig) liefert `PG(2,9)` exakt die 2 gekoppelten Paare `(par, hyp)` und `(hyp, par)` in `197` statt `33` Knoten (`6,0×`), `Hall(9)` `0` in `103` statt `15` Knoten (`6,9×`) bei gleicher maximaler Tiefe `4`. Auf `q=25` (`limit=1M`) erreichen beide `max_depth=7`, auf `q=49` (`limit=500k`) beide `max_depth=9` innerhalb eines einzigen Zweigs; `wipe_q` verwirft zwar viele `(C_k, D_k)`-Paare, beschneidet `C` allein aber nicht vorzeitig.

## 2. Haupttabelle (Ordnung 49, ungeseedet, `add49.c`)

Spalten gemäß Auftrag. „Sterbetiefe“ = tiefste erreichte `place_step`-Tiefe mit Domänenleerung (`max_depth`; bei `status=limit` ausdrücklich nur Präfix-Maximum, kein endgültiges Sterben). „verletzte Bedingung“ nennt den dominanten Anteil der Domänenleerungen an der tiefsten Hauptkante (`r1_1`: eindeutiger letzter Kandidat mit Rang-1-Differenz `det(C_k - M_{ijk})=0`; `r1_m`: mehrere Kandidaten gleichzeitig, alle Rang 1; `r0_1`: exakte Koinzidenz `C_k == M_{ijk}`, `|tmp|=1`; `r0_m`: mehrere Kandidaten inkl. `M_{ijk}`).

| Ebene | Paar | Sterbetiefe | Knoten je Tiefe | verletzte Bedingung | vollständig ja/nein |
|---|---|---|---|---|---|
| `PG(2,49)` | `{0,49}` | offen (`max_depth=12` im `10M`-Präfix) | `3:1 4:1 5:8 6:2684 7:324408 8:9604041 9:67188 10:1668 11:2` | Tiefe 9 (`38 285 162`): `r1_1` 68,9 %, `r1_m` 27,1 %, `r0_m` 2,2 %, `r0_1` 1,8 %; Tiefe 11 (`1 666`): `r0_1` 1 095; Tiefe 12 (`2`): `r0_1` 2 | nein (offen, `status=limit`) |
| `Hall(49)` | `{0,49}` | offen (`max_depth=10` im `10M`-Präfix) | `3:1 4:1 5:8 6:2694 7:324993 8:9610896 9:61408` | Tiefe 9 (`38 290 586`): `r1_1` 68,9 %, `r1_m` 27,0 %, `r0_m` 2,2 %, `r0_1` 1,8 %; Tiefe 10 (`61 482`): `r1_1` 52 406, `r1_m` 7 279, `r0_1` 1 400, `r0_m` 397 | nein (offen, `status=limit`) |
| `N(2,7)` | `{0,49}` | offen (`max_depth=10` im `10M`-Präfix) | `3:1 4:1 5:8 6:2688 7:324754 8:9612357 9:60192` | Tiefe 9 (`38 329 013`): `r1_1` 69,0 %, `r1_m` 27,0 %, `r0_m` 2,2 %, `r0_1` 1,8 %; Tiefe 10 (`60 192`): `r1_1` 51 554, `r1_m` 6 989, `r0_1` 1 283, `r0_m` 366 | nein (offen, `status=limit`) |
| `Zassenhaus(49)` | `{0,49}` | offen (`max_depth=10` im `10M`-Präfix) | `3:1 4:1 5:8 6:2685 7:324285 8:9611041 9:61980` | Tiefe 9 (`38 425 631`): `r1_1` 69,0 %, `r1_m` 27,0 %, `r0_m` 2,2 %, `r0_1` 1,8 %; Tiefe 10 (`61 980`): `r1_1` 53 023, `r1_m` 7 266, `r0_1` 1 276, `r0_m` 415 | nein (offen, `status=limit`) |
| `PG(2,49)` | `{0,1}` | offen (`max_depth=10` im `2M`-Präfix) | `3:1 4:1 5:2 6:536 7:64735 8:1922285 9:12441` | Tiefe 9 (`7 685 970`): `r1_1` 69,0 %, `r1_m` 27,0 %, `r0_m` 2,2 %, `r0_1` 1,8 %; Tiefe 10 (`12 441`): `r1_1` 10 598 | nein (offen, `status=limit`) |
| `Hall(49)` | `{0,1}` | offen (`max_depth=10` im `2M`-Präfix) | `3:1 4:1 5:2 6:540 7:65034 8:1922072 9:12351` | Tiefe 9 (`7 676 838`): `r1_1` 69,0 %, `r1_m` 27,0 %, `r0_m` 2,2 %, `r0_1` 1,8 %; Tiefe 10 (`12 351`): `r1_1` 10 514 | nein (offen, `status=limit`) |
| `N(2,7)` | `{0,1}` | offen (`max_depth=10` im `2M`-Präfix) | `3:1 4:1 5:2 6:541 7:65126 8:1922237 9:12093` | Tiefe 9 (`7 657 040`): `r1_1` 69,0 %, `r1_m` 27,0 %, `r0_m` 2,2 %, `r0_1` 1,8 %; Tiefe 10 (`12 093`): `r1_1` 10 335 | nein (offen, `status=limit`) |
| `Zassenhaus(49)` | `{0,1}` | offen (`max_depth=10` im `2M`-Präfix) | `3:1 4:1 5:2 6:535 7:64785 8:1922175 9:12502` | Tiefe 9 (`7 697 101`): `r1_1` 69,0 %, `r1_m` 27,0 %, `r0_m` 2,2 %, `r0_1` 1,8 %; Tiefe 10 (`12 502`): `r1_1` 10 673 | nein (offen, `status=limit`) |

**Paar-Auswahl:** Für `Hall(49)`, `N(2,7)` und `Zassenhaus(49)` liegen `{0,49}` (maximaler Stabilisator; vgl. `scripts/fernziel/z49/pair_sym49.txt`) und `{0,1}` in verschiedenen Paarbahnen; für `PG(2,49)` liegen beide in derselben einzigen Bahn der Größe `1 225`.

**Warum das 2-h-Budget je Ebene nicht ausgeschöpft wurde:** Bei `~38,5k` Knoten/s je Kern durchsucht ein 2-h-Lauf rund `2,8 × 10⁸` Knoten (`~0,004 %` der reinen Knuth-Diagnostik `~7,1 × 10¹²`) und überquert auf einem Kern noch nicht einmal einen einzigen `C_3`-Zweig (`~5 × 10⁹` Knoten im Mittel). `D1` (`10M` Knoten je Ebene, 4 Kerne parallel) dauerte `261 s` Wanduhr; `D2` (`2M` Knoten je Ebene) `52 s`.

## 3. Positivkontrolle `PG(2,49)` (gesetzt, nicht ungeseedet)

Aus [`scripts/fernziel/add49/output.txt`](../../scripts/fernziel/add49/output.txt) Abschnitt B (`check_pg49_control.py`, Eingabe aus `scripts/fernziel/z49/spreads49.txt`):

| Paar | Bogen | analytisch Lemma DD | Kopplung `bad_diff / bad_q` | Seed (`k=3..8`) | Ergebnis (`add49`) | vollständig |
|---|---|---|---|---|---|---|
| `{0,49}` | Parabel | OK | `0 / 0` | `nfix=6` | `sols=1`, `47 731` Knoten, `max_depth=48`, `exact_match=True` | ja (Teilsuchbaum) |
| `{0,49}` | Hyperbel | OK | `0 / 0` | `nfix=6` | `sols=1`, `51 923` Knoten, `max_depth=48`, `exact_match=True` | ja (Teilsuchbaum) |
| `{0,1}` | Parabel | OK | `0 / 0` | `nfix=6` | `sols=1`, `57 692` Knoten, `max_depth=48`, `exact_match=True` | ja (Teilsuchbaum) |
| `{0,1}` | Hyperbel | OK | `0 / 0` | `nfix=6` | `sols=1`, `55 669` Knoten, `max_depth=48`, `exact_match=True` | ja (Teilsuchbaum) |

Jede gefundene Lösung wird in `add49.c` unabhängig über alle `(x,t) ≠ 0` (`verify_sol()`) und in `check_pg49_control.py` bytegenau gegen die analytische Lösung geprüft.

## 4. Validierung auf Ordnung 25 und Vergleich mit dem `F_7`-Skalar-Seed (Ordnung 49)

### 4.1 Ordnung 25 (exakte Übereinstimmung mit `z2add.c`, Paar `{25,0}`)

| Ebene (Klasse) | `sols` | Sterbetiefe | Knoten je Tiefe | verletzte Bedingung | Laufzeit | vollständig |
|---|---:|---|---|---|---|---|
| `PG(2,25)` (`83`) | 2 | `24` (Lösungen) | `3:1 4:274 5:29146 6:747377 7:66773 8:414513 9:1307279 10:549772 11:2919 12:4 13..24:2` | Tiefe 7 (`2 017 422`): `r1_1` 1 295 838, `r1_m` 492 270, `r0_1` 121 896, `r0_m` 107 418; **Tiefen 9–13: 100 % `r0_1`** (`|tmp|=1`) | `18,471 s` (vs. `201,3 s` in `z2add.c`) | ja |
| `Hall(25)` (`7`) | 0 | `8` (Knoten bis 7) | `3:1 4:274 5:29156 6:746293 7:1102` | Tiefe 7 (`2 032 172`): `r1_1` 1 312 314, `r1_m` 496 057, `r0_1` 117 431, `r0_m` 106 370 | `4,315 s` (vs. `76,7 s` in `z2add.c`) | ja |
| `N(2,5)` (`11`) | 0 | `8` (Knoten bis 7) | `3:1 4:274 5:29160 6:747354 7:327` | Tiefe 7 (`2 039 064`): `r1_1` 1 318 924, `r1_m` 497 633, `r0_1` 116 631, `r0_m` 105 876 | `4,200 s` | ja |
| `Zassenhaus(25)` (`41`) | 0 | `8` (Knoten bis 7) | `3:1 4:274 5:29220 6:749447 7:368` | Tiefe 7 (`2 042 886`): `r1_1` 1 321 684, `r1_m` 496 694, `r0_1` 117 347, `r0_m` 107 161 | `4,238 s` | ja |

**Zweigaufspaltung in `q=25` (`q25_branch_split.py`):** In `PG(2,25)` liegen genau `22` von `274` `C_3`-Zweigen über `10 000` Knoten (`106 911–110 570`, Summe `2 398 249`), die übrigen `252` liegen bei `2 776–2 977` (Median `2 864`, Summe `719 833`). In `Hall(25)` liegen alle `274` Zweige bei `2 598–2 971` (Median `2 840`, Summe `776 826`). Das erklärt unmittelbar, warum `PG(2,25)` bei den Tiefen 9–13 ausschließlich Rang-0-Koinzidenzen (`C_k == M_{ijk}`) hat: innerhalb des `F_25`-Unterkörpers existieren keine Rang-1-Matrizen.

### 4.2 Ordnung 49, fester `F_7`-Skalar-Seed (`3=1032 4=1032 5=2064`, Paar `{0,49}`)

Ausdrücklich **nur** ein einzelner fester Teilschnitt (`k=3,4,5` auf die Parabelwerte von `PG(2,49)` gesetzt), kein allgemeiner Ausschluss:

| Ebene | Paar | Sterbetiefe | Knoten je Tiefe | verletzte Bedingung | vollständig ja/nein |
|---|---|---|---|---|---|
| `PG(2,49)` | `{0,49}` + Seed | offen (`max_depth=17` im `1M`-Präfix) | `6:1 7:3 8:67 9:81 10:412 11:4747 12:38196 13:191458 14:491460 15:269117 16:4459` | **Tiefen 13–17: 100 % `r0_1`** (`352`, `45 147`, `424 187`, `265 677`, `4 459`; `avg_sz=1.00`) | nein (offen, `status=limit`) |
| `Hall(49)` | `{0,49}` + Seed | `12` (Knoten bis 11) | `6:1 7:138 8:4791 9:10021 10:1166 11:7` | Tiefe 9: `r1_1` 13 133, `r1_m` 6 484; Tiefe 10: `r1_1` 4 998, `r0_1` 3 861; Tiefe 12: `r0_1` 6, `r1_1` 1 | ja (nur Seed-Teilbaum, `16 124` Knoten) |
| `N(2,7)` | `{0,49}` + Seed | `10` (Knoten bis 9) | `6:1 7:154 8:5710 9:2539` | Tiefe 9: `r1_1` 20 592, `r1_m` 10 052; Tiefe 10: `r1_1` 2 074, `r1_m` 366, `r0_1` 100 | ja (nur Seed-Teilbaum, `8 404` Knoten) |
| `Zassenhaus(49)` | `{0,49}` + Seed | `10` (Knoten bis 9) | `6:1 7:132 8:4220 9:63` | `4=1032`, `5=2064` außerhalb der Domäne; Tiefe 9: `r1_1` 12 578, `r1_m` 5 120 | ja (nur Seed-Teilbaum, `4 416` Knoten) |

## 5. Aufgabe 3: Kopplung zweier Quotienten (`coupled_test.c`, Fables Lemma 2)

Im Teilcode `C_{X} = Z_T ⊕ F_p^2(t) ⊕ F_p^2(s)` (Dimension `8`, Länge `q+1`, Mindestabstand `q-2`) tragen `N_{XY}` (`C_j`) und `N_{XW}` (`D_j`) beide Lemma DD mit Normierung `C_0=C_1=D_0=D_1=0`, `C_2=D_2=I`, sowie zusätzlich die `x=y=0`-Kopplung: `Q_j = C_j D_j^{-1}` (`j ≥ 2`, `Q_2=I`) muss paarweise invertierbare Differenzen `det(Q_i - Q_j) ≠ 0` besitzen (für `i=2` genau `det(C_j - D_j) ≠ 0`). Auf jeder Lösung für `p ≤ 5` prüft `verify_coupled()` zusätzlich alle von Null verschiedenen `(x,y,t,s)` auf höchstens `3` Nullstellen in `{Y,W} ∪ J`.

| Ordnung | Ebene | Modus | `sols` | `max_depth` | Knoten | `wipe_c` / `wipe_d` / `wipe_q` | vollständig |
|---|---|---|---|---:|---:|---|---|
| `9` | `PG(2,9)` | `single` | 2 | 8 | 33 | `c: 5:14 6:12` | ja |
| `9` | `PG(2,9)` | `coupled` | 2 (`(par,hyp)`, `(hyp,par)`) | 8 | 197 | `c: 5:110 6:88`; `d: 5:71 6:7`; `q: 4:94 5:121 6:6` | ja |
| `9` | `Hall(9)` | `single` | 0 | 4 | 15 | `c: 5:28` | ja |
| `9` | `Hall(9)` | `coupled` | 0 | 4 | 103 | `c: 5:196`; `q: 4:94` | ja |
| `25` | `PG(2,25)` | `coupled` (`1M`) | 0 | 7 | 1 000 001 | `c: 6:904 7:2719013 8:2`; `q: 6:1449841 7:8402` | nein (`limit`) |
| `25` | `Hall(25)` | `coupled` (`1M`) | 0 | 7 | 1 000 001 | `c: 6:808 7:2691471 8:1`; `q: 6:1438206 7:11717` | nein (`limit`) |
| `49` | `PG(2,49)` | `coupled` (`500k`) | 0 | 9 | 500 001 | `c: 8:59 9:1913731 10:9`; `q: 8:777888 9:26437` | nein (`limit`) |
| `49` | `Hall(49)` | `coupled` (`500k`) | 0 | 9 | 500 001 | `c: 9:1875880 10:4`; `q: 8:775960 9:17791` | nein (`limit`) |

**Befund:** Die gemeinsame Suche nach `(C, D)` mit der `Q`-Kopplung **stirbt nicht früher** als `z2add` auf `C` allein, sondern vergrößert den Verzweigungsfaktor deutlich (`6,0–6,9×` schon bei `q=9`; bei `q=25` und `q=49` bleibt die Suche innerhalb eines einzigen `C_3`- bzw. `(C_3,C_4,C_5)`-Zweigs).

## 6. Methode, Performance und Reproduktion

`add49.c` nutzt die Lemma-DD-Umformulierung statt des `(x,t)`-Punktrasters aus `z2add.c`: Beim Platzieren von `C_j` wird für jedes bereits gesetzte `i` und jedes freie `k` genau einmal `M_{ijk} = C_i + (C_j - C_i)(σ_i - σ_j)^{-1}(σ_i - σ_k)` berechnet und die Domäne `dom[k]` wortweise (64-Bit-Bitmaske, 40 `uint64_t` ausgerichtet für AVX2-Autovektorisierung) mit der vorberechneten Maske `non_sing[M_{ijk}] = {C : det(C - M_{ijk}) ≠ 0}` geschnitten. Auf `q=25` bringt das **`10–20×`** Beschleunigung gegenüber `z2add.c` (`185k` vs. `10k` Knoten/s auf `Hall(25)`), auf `q=49` **`~19×`** (`38–39k` vs. `~2k` Knoten/s laut `STAERKE5_Z2_OPUS.md`).

Hardware: Intel Xeon @ 2.30 GHz, 4 Kerne, 15 GiB RAM, Ubuntu 24.04, `gcc -O3 -march=native`, Python 3 (nur Standardbibliothek). Gesamtlaufzeit `run_all.sh`: `449,770 s` Wanduhr (Einzelheiten in [`scripts/fernziel/add49/laufzeit.txt`](../../scripts/fernziel/add49/laufzeit.txt)).

```bash
cd scripts/fernziel/add49
sha256sum -c SHA256SUMS
./run_all.sh
sha256sum -c SHA256SUMS
```

- `output.txt` enthält keine Wanduhrzeiten und ist deterministisch (`SHA-256: 562005187bc41fcfbbf3c862eb6bc942e47dc504b201e6595f07258c2f254128`).
- `RUN_LOG.md`, `THEOREMS.md`, `STATUS.md` und `verifiers/` wurden gemäß Auftrag nicht berührt (`sha256sum -c verifiers/SHA256SUMS`: 3/3 OK; `git diff main -- verifiers/` leer). Kein Covering Array erzeugt.
