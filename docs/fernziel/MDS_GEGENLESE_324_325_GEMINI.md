# Gegenlese Nr. 324/325: `(11, 9⁵, 7)_9` und `(11, 9⁶, 6)_9` (Gemini)

21.12.2026 · Gemini 4 Helium (Reasoning high) · Branch `gemini/gegenlese-324-325` (Basis `main` @ `c556932`).
Prüfobjekte: [`MDS_Q9_REST_OPUS.md`](MDS_Q9_REST_OPUS.md) (Code [`scripts/fernziel/mds_q9_rest/`](../../scripts/fernziel/mds_q9_rest/)), Abnahme Nachtrag 134 in [`R3_TQ_ABNAHME_2_CLAUDE.md`](R3_TQ_ABNAHME_2_CLAUDE.md) sowie Literaturwache Nachtrag 135 (bei Arbeitsbeginn als PR `#579` noch `OPEN`, per `gh pr diff 579` gelesen).
Eigener Code & reproduzierbares Log: [`scripts/fernziel/mds_q9_rest_gemini/`](../../scripts/fernziel/mds_q9_rest_gemini/) (`run_all.sh`, `output.txt`, `SHA256SUMS`; **ohne** Opus' Code, **ohne** nauty/Traces, **ohne** externe Crates/numpy). Die vier eigenen Ebenen der Ordnung 9 stammen aus [`scripts/fernziel/mds_4_11_9_gemini/planes_q9.txt`](../../scripts/fernziel/mds_4_11_9_gemini/planes_q9.txt) (SHA-256 `586b1b44…0c227c`).

---

## Teil 1 – Urteil

| Nr. | Aussage | Urteil | `B-r` gerechtfertigt? |
|---|---|---|---|
| **324** | `(11, 9⁵, 7)_9` existiert nicht (`CAN(5, 11, 9) ≥ 59.050`) | **trägt** | **ja** (LKT 1991; unabhängig bestätigt durch EW 2016; vollständige eigene Kette ohne nauty/Traces reproduziert) |
| **325** | `(11, 9⁶, 6)_9` existiert nicht (`CAN(6, 11, 9) ≥ 531.442`) | **trägt mit Korrektur** | **ja** (mit ausdrücklicher Angabe der externen Abhängigkeiten: LKT 1991 und Vollständigkeit von EW 2016 `maxMOLS9.5.txt`; K1/K2 schließen die bei Opus offenen Punkte zu Glynn und Nicht-Additivität) |

Keine rechnerische oder logische Lücke gefunden. Alle Klassenzahlen, Spezieszahlen, Kandidatenzahlen, Überdeckungs-/Zerlegungszahlen, Automorphismenordnungen und die 0 Kandidaten in beiden Endschritten wurden unabhängig und exakt reproduziert.

---

### 1(a) `t = 5` vollständig selbst (`(8, 9², 7)_9 → … → (11, 9⁵, 7)_9`, `m = 2`)

1. **Startbasis (6-MOLS(9)) aus den vier eigenen Ebenen (`nets_gemini.py`, `chain_gemini test_nets`):**
   - Exakte Automorphismenordnungen per BSGS (`schreier_sims_order`) gegen [`planes_and_aut.py`](../../scripts/fernziel/mds_4_11_9_gemini/planes_and_aut.py) bestätigt: `desarguesian` 84.913.920 (`PΓL(2,9)` scharf 3-transitiv auf `ℓ∞`), `hall` 311.040 (`BSGS=[81, 80, 6, 8]`), `dual_hall` 311.040 (`BSGS=[90, 8, 72, 6]`), `hughes` 33.696 (`BSGS=[78, 9, 4, 3, 2, 2]`).
   - Bahnen auf Paaren `(ℓ∞, M)` mit `|M| = 2`: `desarguesian` 1 (`[4095]`), `hall` 4 (`[5, 40, 810, 3240]`), `dual_hall` 4 (`[90, 360, 405, 3240]`), `hughes` 6 (`[78, 78, 117, 312, 702, 2808]`) → **15 Bahnen**.
   - Alle `C(15, 2) = 105` Paare explizit auf Netz-Isomorphie geprüft (Invariante + Rückverfolgung über Punkte-/Geraden-Closure, **ohne nauty/Traces**): **0 Duplikate → 15 paarweise verschiedene Spezies**, exakt gegen Egan–Wanless (15, keine maximal).
   - `|Aut(net)|` sortiert (15/15 exakt wie Opus): `[62208, 20736, 7776, 3456, 864, 768, 432, 432, 384, 288, 108, 96, 96, 48, 12]`. Für jede Bahn gilt exakt `|Aut(net)| = |Aut(Π)| / |Bahn|`.

2. **Schichtkette (`chain_gemini chain nets_m2.txt 2`, Laufzeit 2,56 s inkl. DLX-Gegenprobe):**
   - **Stufe 2 → 3:** Alle 15 Kandidatenzahlen exakt wie Opus: `desarg` 1.296 (2 Vereinigungen, je 1 Färbungspartition; `dlx_nodes = 1.297`), `dual_hall:l81:M0-90` 1.080 (`zero_cols = 4.608 / 36.288`, keine Überdeckung), übrige 13 Spezies `0–432` (< 648).
   - **Stufe 3 (`(9, 9³, 7)_9`):** **1 Klasse** (`t3c0`), `|Aut| = 839.808` (`orb = 81, stab = 10.368`), 81/81 Verkürzungen in `desarg`. Bahnformel `t = 2 → 3`: `L_X(dlx) = 2`, Formel `2,000000` (OK).
   - **Stufe 3 → 4:** 5.832 Kandidaten, erzwungene Vereinigung (1), 1 Färbungspartition (`edges_mult = 1.714.608`, `color_nodes = 5.851`). **DLX-Gegenprobe** stimmt auf jeder Vereinigung der Stufen 2 → 3 und 3 → 4 überein (`single_layers = 8`, `partitions_dlx = 1 == color`).
   - **Stufe 4 (`(10, 9⁴, 7)_9`):** **1 Klasse** (`t4c0`), 90/90 Verkürzungen in `t3c0`, `ext_stab = 10.368 / 10.368`, `|Aut| = 75.582.720`. Nach `arcs_gemini` (`PG(3,9)`, `k = 10`: 42 Bögen, 1 `PΓL`-Klasse ≅ Normkurve) eindeutig die Normkurve `PRS(10,4)_9`.
   - **Stufe 4 → 5 (Endschritt):** **0 Kandidaten** in allen drei unabhängigen Prüfungen:
     1. `chain_gemini` (`cw_tab` + MRV): `0`, `59.869` Knoten, **0,03 s**.
     2. `indep_final_gemini` (invertierter `ag`-Zähler ohne `cw_tab`): `0`, `59.869` Knoten, **0,71 s** (Positivkontrolle `m2_t3c0`: `5.832`, 0,06 s).
     3. `check_codes_gemini.py` (Paritätskontrolle über `GF(9)`): `NRC [10,4,7]_9` hat `0` von `531.441` Syndromen unerreichbar (Positivkontrolle `NRC [9,3,7]_9`: `8` Nebenklassen = `5.832` Wörter).
   - Unabhängige Python-OA-Prüfung (`check_codes_gemini.py`): `m2_t3c0` (84/84 Tripel) und `m2_t4c0` (210/210 Quadrupel) OK.

---

### 1(b) `t = 6`: EW-Daten, vollständige Kette, Endschritt und Nichtlinearität (`m = 3`)

1. **Prüfung der EW-Daten (`data/maxMOLS9.5.txt`, SHA-256 `8ed69084…a0d599`):**
   - `nets_gemini.py`: **36** Mengen, **180/180** lateinische Quadrate (alle Zeilen und Spalten Permutationen von `0..8`), **360/360** orthogonale Paare (jeweils alle 81 Paare vorhanden).
   - Bahnen aus den vier eigenen Ebenen (`m = 3`): `desarguesian` 1 (`[10920]`), `hall` 5 (`[40, 80, 1080, 3240, 6480]`), `dual_hall` 5 (`[120, 360, 720, 3240, 6480]`), `hughes` 9 (`[26, 52, 234, 312, 468, 468, 936, 2808, 5616]`) → **20 Bahnen**.
   - Zusammen mit den 36 EW-Mengen: **56 Netze**. `chain_gemini test_nets` (2,28 s): alle `C(56, 2) = 1.540` Paare paarweise nicht-isomorph (**0 Duplikate → 56 paarweise verschiedene Spezies**). `|Aut(net)|` sortiert (56/56 exakt wie Opus): `[11664, 7776, 7776, 3888, 2592, 1296, 972, 864, 648×5, 432×2, 324×7, 288, 216×2, 162×4, 144, 108×6, 96×2, 72×6, 54×4, 48×2, 36×4, 12, 6]`.
   - **Zusätzlicher Maximalitätstest:** Für alle 36 EW-Spezies alle Transversalen gesucht und per DLX auf 9 disjunkte Transversalen getestet: **36 geprüft, 0 erweiterbar** (keines besitzt ein sechstes orthogonales Quadrat).

2. **Vollständige eigene `t = 6`-Kette (`chain_gemini chain nets_m3.txt 3`, 75,79 s):**
   - **Stufe 2 → 3:** Alle 56 Kandidatenzahlen exakt wie Opus (inkl. `zero_cols = 12` bei `hughes:l13:M7-27-33` und `zero_cols = 3` bei `hughes:l13:M7-27-37`). Überdeckungen genau bei denselben vier Spezies: `desarg` (9 Vereinigungen, 9 Partitionen), `dual_hall:l81:M0-1-2` (9, 9), `dual_hall:l81:M0-1-3` (2, 2), `EWmax5:6` (3, 3).
   - **Stufe 3 (`(8, 9³, 6)_9`): 5 Klassen** (Bahnformel `9 = 9`, `9 = 9`, `2 = 2`, `3 = 3` OK):

     | Klasse (Gemini) | Entspr. Opus | `|Aut|` | `orb · stab` | Vorgängernetz (72/72) | `2×2`-Interkalate | `3×3`-UQ |
     |---|---|---:|---:|---|---:|---:|
     | `t3c0` | `t3c1` | 186.624 | `72 · 2.592` | `desarg:l0:M1-10-19` | 0 | 1.260 |
     | `t3c1` | `t3c0` | 93.312 | `72 · 1.296` | `desarg:l0:M1-10-19` | 0 | 1.260 |
     | `t3c2` | `t3c2` | 20.736 | `72 · 288` | `dual_hall:l81:M0-1-2` | **1.296** | 612 |
     | `t3c3` | `t3c3` | 15.552 | `72 · 216` | `dual_hall:l81:M0-1-3` | **1.224** | 648 |
     | `t3c4` | `t3c4` | 279.936 | `72 · 3.888` | `EWmax5:6` | 0 | 1.260 |

   - **Stufe 3 → 4:** `t3c0, t3c1, t3c2` je 11.664 Kandidaten, 2 Vereinigungen, 1 Färbungspartition (`edges_mult = 1.143.072`). `t3c3, t3c4`: **0 Kandidaten**.
   - **Stufe 4 (`(9, 9⁴, 6)_9`): 3 Klassen** (`t4c0, t4c1, t4c2`; je 81/81 Verkürzungen im Elternknoten; `ext_stab = 1.296/2.592`, `648/1.296`, `144/288`; `|Aut| = 7.558.272`, `3.779.136`, `839.808`).
   - **Stufe 4 → 5:** je 52.488 Kandidaten, erzwungene Vereinigung (1), 1 Färbungspartition (`edges_mult = 23.147.208`, 1,52–1,70 s je Klasse).
   - **Stufe 5 (`(10, 9⁵, 6)_9`): 3 Klassen** (`t5c0`: `|Aut| = 680.244.480` = NRC, `t5c1`: `|Aut| = 340.122.240` = Glynn, `t5c2`: `|Aut| = 75.582.720` = nichtlinear). Alle 13 erzeugten Repräsentanten (`m2_t3c0`, `m2_t4c0`, `m3_t3c0..4`, `m3_t4c0..2`, `m3_t5c0..2`) bestehen die unabhängige Python-OA/MDS-Prüfung (`check_codes_gemini.py`, alle 56/126/252 `t`-Teilmengen).
   - **Stufe 5 → 6 (Endschritt):** **0 Kandidaten** für alle drei Klassen:
     - `chain_gemini`: je `538.822` Knoten in **0,34 / 0,28 / 0,31 s**.
     - `indep_final_gemini` (ohne `cw_tab`/Forbid-Bitmasken): je `538.822` Knoten in **31,15 / 31,11 / 31,29 s** (Positivkontrolle `m3_t4c2`: `52.488`, 1,10 s).
     - `check_codes_gemini.py` (Paritätskontrolle über `GF(9)`): `NRC [10,5,6]_9` und `Glynn(η=w) [10,5,6]_9` je `0` von `59.049` Syndromen unerreichbar.

3. **Lineare Klassen (`arcs_gemini.c`, 49,66 s) und Nichtlinearität/Nicht-Additivität von `t5c2`:**
   - Aufzählung aller `k`-Bögen mit Standardrahmen in `PG(s−1, 9)`:
     - `PG(2,9), k=8`: **315** Bögen, **2** `PΓL`-Klassen (210, 105);
     - `PG(2,9), k=9`: **42** Bögen, **1** Klasse (42);
     - `PG(3,9), k=9`: **630** Bögen, **2** Klassen (420, 210);
     - `PG(3,9), k=10`: **42** Bögen, **1** Klasse (42) ≅ **NRC**;
     - `PG(4,9), k=10`: **630** Bögen, **2** Klassen (210 ≅ **NRC**, 420 ≅ **Glynn**; im Einklang mit Hirschfeld–Storme Thm. 3.2 / Tab. 3.7). Die Glynn-Formel `{(1, t, t² + η t⁶, t³, t⁴)} ∪ {(0,0,0,0,1)}` liefert exakt für `η = 0` die Normkurve und für die **4 Nichtquadrate `η ∈ {3, 4, 6, 8}`** (`GF(9) = 𝔽₃[w]/(w² + w + 2)`, Kodierung `a₀ + a₁w ↦ 3a₁ + a₀`) einen zur Normkurve inäquivalenten 10-Bogen.
   - Die Bahnzahlen entsprechen exakt `P(k, s+1) · 2 / |Aut(Bogen)|`: z. B. `NRC(PG(4,9))` `151.200 · 2 / 1.440 = 210` (`|Aut(Code)| = 1.440 · 8 · 9⁵ = 680.244.480`), `Glynn(PG(4,9))` `151.200 · 2 / 720 = 420` (`|Aut(Code)| = 720 · 8 · 9⁵ = 340.122.240`).
   - **Doppelter Beweis, dass `t5c2` zu keinem `GF(9)`-linearen `[10,5,6]_9`-Code — und nicht einmal zu einem `GF(3)`-additiven Code — äquivalent ist** (selbst unter beliebigen nichtlinearen Symbolpermutationen!):
     1. **Interkalat-Obstruktion (Charakteristik 3):** In jedem `GF(3)`-additiven MDS-Code ist nach Verschiebung eines Codeworts auf `0` jede 3-fach-Verkürzung ein `𝔽₃`-linearer Raum der Dimension 4 (`81` Wörter), in dem für je 3 Koordinaten `x₂ = A x₀ + B x₁` mit `A, B ∈ GL(2,3)` gilt. Ein `2×2`-Interkalat impliziert `2 B (v − v′) = 0` über `𝔽₃`, also `v = v′` (unmöglich, invariant unter beliebigen Bijektionen `σ_j ∈ S₉`!). Sowohl `NRC [10,5,6]_9` als auch `Glynn [10,5,6]_9` (und `t5c0`, `t5c1`) haben **0** `2×2`-Interkalate (`[(0, 35)]`) und **1.260** `3×3`-Unterquadrate (`[(36, 35)]`). **`t5c2` hat dagegen in allen 120 `(a,b,c=0)`-3-Verkürzungen exakt `1.296` `2×2`-Interkalate (`[(0, 17), (72, 18)]`) und `612` `3×3`-Unterquadrate (`[(0, 18), (36, 17)]`)!** (Zudem sind 120/120 `(0,0,0)`-3-Verkürzungen von `t5c2` nicht-desarguessch, gegenüber 0/120 bei `t5c0` und `t5c1`.)
     2. **Automorphismenordnung (`3⁶ = 729`):** Jeder `GF(3)`-additive `(10, 9⁵, 6)_9`-Code hat in jeder 2-fach-Verkürzung (nach Verschiebung) eine reguläre elementar-abelsche Translationsgruppe der Ordnung `9³ = 3⁶ = 729`, also muss `729 | |Aut(C_{i₁,i₂})|` gelten. `t5c2` verkürzt sich auf `t3c2` mit `|Aut(t3c2)| = 20.736 = 2⁸ · 3⁴` — **`729` teilt `20.736` nicht!** (Analog `t3c3`: `|Aut| = 15.552 = 2⁶ · 3⁵`, ebenfalls nicht durch `729` teilbar.) Die Teilbarkeit `9⁵ | |Aut(t5c2)| = 75.582.720 = 90 · 81 · 72 · 288` stammt nur aus den Bahn-Faktoren `90, 81, 72` und nicht aus einer Translationsgruppe auf `t3c2`.

---

### 1(c) Logik der Kette, Färbungszerlegung und Startbasis

1. **Vollständigkeit der Verkürzungskette:** Jeder `(11, 9^t, 12−t)_9`-Code (`OA(9^t; t, 11, 9)`) liefert durch `(t−2)`-maliges Verkürzen eine Kette `C₂ → C₃ → … → C_t` mit `C_s = (11−t+s, 9^s, 12−t)_9`. Auf jedem Schritt bilden die `8` übrigen Schichten `L₁, …, L₈` von `C_s` bezüglich `X = C_{s−1}` eine disjunkte Überdeckung aller in `X` fehlenden `s`-Tupel aus Kandidaten mit `ag(w, x) ≤ s − 2` (für die Ausweitung von Stärke `s − 1` auf `s`: `d_H ≥ k − s + 2 ⇒ ag ≤ s − 2`). Die Klassenreduktion ist verlustfrei, weil nur bei explizit bestätigter Isomorphie zusammengelegt wird (bei uns in `chain_gemini` für `s = 3` und `s = 4` ausschließlich per verifiziertem `try_extend_iso`, für `s = 5` ohne Zusammenlegung).
2. **Färbungszerlegung:** Eine Menge `L ⊆ U` der Größe `9^{s−1}` ist genau dann ein `OA(9^{s−1}; s−1, k, 9)`, wenn keine zwei Wörter aus `L` in `≥ s − 1` Koordinaten übereinstimmen — also genau dann, wenn `L` eine unabhängige Menge im Konfliktgraph `G(U)` ist. Da jedes `(s−1)`-Tupel in `X ∪ U` genau `9`-mal vorkommt (1× in `X`, 8× in `U`), zerfällt `U` je `(s−1)`-Teilmenge in `9^{s−1}` disjunkte `K₈`-Cliquen; jede zulässige 8-Färbung ist daher automatisch äquitierbar (`|L_i| = 9^{s−1}`). Die Symmetriebrechung `c ≤ max_used + 1` zählt jede ungeordnete Partition genau einmal; alle `8!` Symbolzuordnungen auf der neuen Koordinate liefern äquivalente Codes. Zudem durch DLX-Einzelschicht-Exact-Cover auf jeder Vereinigung von `t = 5` exakt gegengeprüft.
3. **Bruck 1963 / Egan–Wanless 2016 als Startbasis:**
   - Für `m = 2` (`t = 5`, `d = 2`): `p(d−1) = p(1) = ½ + 1 + 1 + 3/2 = 4 < 9` → jedes 6-MOLS(9)-Netz ist eindeutig in eine affine Ebene der Ordnung 9 einbettbar. Zusammen mit LKT 1991 (vier Ebenen) ist die Vollständigkeit bewiesen; **zusätzlich und unabhängig** bestätigt Egan–Wanless 2016 (15 Spezies, 0 maximal).
   - Für `m = 3` (`t = 6`, `d = 3`): `p(2) = 8 + 8 + 4 + 3 = 23 > 9` → **Bruck greift hier nicht.** Die Vollständigkeit der Startbasis beruht zwingend auf **LKT 1991** (20 einbettbare Spezies) **und Egan–Wanless 2016** (36 maximale 5-MOLS(9)-Spezies, in EW §7 doppelt gerechnet). Unsere Prüfung von `maxMOLS9.5.txt` bestätigt Format, Latinität, Orthogonalität, paarweise Verschiedenheit aller 56 Spezies und Maximalität aller 36 EW-Netze.

---

### Befunde K1–K7

- **K1 (Nr. 325, Präzisierung):** In `MDS_Q9_REST_OPUS.md` §3 war die zweite lineare Klasse als „dürfte Glynns 10-Bogen sein (nicht geprüft)“ vermerkt. **Bestätigt:** Es ist exakt Glynns 10-Bogen (`η ∈ {3, 4, 6, 8}`, 420 Bögen mit Standardrahmen, `|Aut(Code)| = 340.122.240`).
- **K2 (Nr. 325, Nebenbefund verschärft):** In `MDS_Q9_REST_OPUS.md` (Zeile 20, §8) war die Additivität von `t5c2` offen. **Widerlegt (doppelt bewiesen):** `t3c2`, `t3c3`, `t4c2` und `t5c2` sind zu keinem `GF(3)`-additiven Code äquivalent (`1.296` bzw. `1.224` `2×2`-Interkalate sowie `3⁶ = 729 ∤ |Aut(t3c2)| = 20.736`, `729 ∤ |Aut(t3c3)| = 15.552`).
- **K3 (Nr. 324/325, Quellenstand Bruck):** Opus zitierte Bruck 1963 nur aus der Erinnerung; Nachtrag 135 hat Bruck im Original bestätigt (`Thm. 4.3`, `p(1) = 4`). Für `t = 5` ist Bruck zudem durch EW 2016 entbehrlich, für `t = 6` unanwendbar (`p(2) = 23 > 9`).
- **K4 (Nr. 324/325, Reduktion auf `t = 7`):** Die Reduktion der nichtlinearen MDS-Vermutung für `q = 9` auf `(11, 9⁷, 5)_9` ist korrekt (`t = 2` MOLS, `t = 3` Bush, `t = 4` Nr. 317, `t = 5` Nr. 324, `t = 6` Nr. 325, `t = 8` Bespalov 2022, `t ≥ 9` Bush; Punktierung reduziert `k ≥ 11` auf `k = 11`).
- **K5 (Nr. 324/325, Darstellung):** In Opus' `output.txt` (Zeilen 4–11) steht eine harmlose GCC-Warnung `[-Walloc-size-larger-than=]` in `color.c:81`. Die Klassenlabels `t3c0/1`, `t4c0/1`, `t5c0/1` sind bei uns gegenüber Opus vertauscht (`t5c0` = NRC, `t5c1` = Glynn; identische Gruppenordnungen und Codes).
- **K6 (Nr. 325, Knotenzahl im Endschritt):** Opus meldet `1,96 / 3,37 / 2,06` Mio. Knoten (240 s), unsere beiden unabhängigen Programme (`chain_gemini` und `indep_final_gemini`) melden jeweils exakt **`538.822` Knoten** (`= 1 + 9 + 81 + 729 + 6561 + 59049 + 8·59049`). Direkte Python-Gegenprobe an `(0,0,0,0,0,1,v6)` bestätigt, dass bereits in Tiefe 7 alle 3 zulässigen Werte (`v6 ∈ {2, 6, 7}`) mindestens eine Restkoordinate vollständig sperren (`[9,8,8]` bei `t5c0`, `[9,9,9]` / `[9,8,9]` bei `t5c2`).
- **K7 (PR-Stand):** Bei Arbeitsbeginn war PR `#579` (Nachtrag 135) noch `OPEN` statt auf `main` gemergt; der Diff wurde über `gh pr diff 579` gelesen. Die Bemerkung in Nachtrag 135, dass jeder lineare `[10,5,6]_9`-Code `ρ ≤ 4` hat (und die nichtlineare Endklasse eigene Rechnung erfordert), ist korrekt und hier unabhängig bestätigt.

---

## Teil 2 – Was sich ergibt (vermutete Punkte, höchstens drei)

1. **Explizite geometrische Beschreibung der nichtlinearen, nicht-additiven `(10, 9⁵, 6)_9`-Klasse (`t5c2`):**
   Alle 90 1-Verkürzungen und alle 120 `(0,0,0)`-3-Verkürzungen führen auf die eindeutige 5-MOLS(9)-Spezies `dual_hall:l81:M0-1-2` (Bahn der Länge `120` in `Aut(dual_hall)`, `|Aut(net)| = 2.592`, `|fix_all_cls| = 72`, `pure_trans = 8`). Die Ferngerade `ℓ∞ = 81` enthält den einzigen Elationspunkt `ep = 90` von `dual_hall`. Die 9 übrigen Punkte von `ℓ∞ \ {ep}` tragen unter der Bahn von `M = (0,1,2)` exakt die 12 Tripel einer **`AG(2,3)`** (`STS(9)`, 4 Parallelklassen zu je 3 Tripeln; im Dualen = Hall-Ebene: die 3 parallelen Geraden `hall[0], hall[1], hall[2]` werden von einer **Ordnung-27-Untergruppe der 81 Hall-Translationen** aufeinander abgebildet, Gegenprobe `M = (0,1,3)`: `False`, nicht-kollineares Dreieck in `AG(2,3)`). *Vermutung:* Analoge „`𝔽₃`-affine Geraden auf `ℓ∞ \ {ep}`“ in dualen Hall-Ebenen höherer ungerader Quadratordnung `q = p²` könnten eine Familie nichtlinearer, nicht-additiver MDS-Codes liefern (ungeprüft).

2. **Einordnung von `t3c4` (`EWmax5:6`, `(8, 9³, 6)_9`) als Kandidat für den BGL-Code:**
   Von den drei nichtlinearen `(8, 9³, 6)_9`-Klassen sind `t3c2` und `t3c3` nachweislich nicht `GF(3)`-additiv (`1.296` bzw. `1.224` Interkalate; `729 ∤ |Aut|`). Die dritte Klasse `t3c4` (aus der einzigen überlebenden maximalen EW-Spezies `EWmax5:6`) hat dagegen **`|Aut| = 279.936 = 2⁷ · 3⁷`**, **`0` `2×2`-Interkalate** und **`1.260` `3×3`-Unterquadrate**; `EWmax5:6` ist selbst ein **Translationsnetz** (`|fix_all_cls| = 162`, `hits = 81`, `pure_trans = 80`). *Vermutung:* `t3c4` ist bis auf Äquivalenz genau der von Ball–Gamboa–Lavrauw (Tab. 3 / `6×16`-Matrix) angegebene eindeutige additive nichtlineare `(8, 9³, 6)_9`-Code (expliziter Isomorphieabgleich gegen BGLs Matrix offen).

3. **Beschleunigungspotenzial für den offenen Fall `t = 7` (`(11, 9⁷, 5)_9`):**
   Mit `t`-Tupel-Nachschlagetabellen und `forbid`-Bitmasken über alle Restkoordinaten schrumpft der Endschritt von `t = 6` von `240 s` auf **`0,93 s`** (gesamte `t = 6`-Kette `75,79 s` ohne nauty/Traces). *Vermutung:* Für den offenen Fall `t = 7` reduziert das die Nachstufen deutlich; der Hauptengpass bleibt aber wie bei Opus geschätzt die DLX-Aufzählung auf Stufe 2 → 3 über die 96 `4`-MOLS(9)-Spezies (ungetestet).

---

## Reproduktion & Prüfsummen

Laufzeit `run_all.sh` (Intel Xeon @ 2,00 GHz, 4 Threads, 15 GiB RAM, `gcc 13.3.0 -O3`, Python 3.12.16): ca. 6 min gesamt (`nets_gemini.py` 12,48 s, `test_nets` 2,34 s + 2,28 s, `t = 5` 2,56 s, `t = 6` 75,79 s, `arcs_gemini` 49,66 s, `indep_final_gemini` 95,42 s, `check_codes_gemini.py` 126,62 s, `extra_struct_gemini.py` ~5 s).

```bash
bash scripts/fernziel/mds_q9_rest_gemini/run_all.sh /tmp/mds_q9_rest_gemini_codes
```

SHA-256-Dateiprüfsummen: [`scripts/fernziel/mds_q9_rest_gemini/SHA256SUMS`](../../scripts/fernziel/mds_q9_rest_gemini/SHA256SUMS).
Unverändert belassen: `docs/THEOREMS.md`, `docs/RUN_LOG.md`, `STATUS.md`, `verifiers/` und alle geschützten Pfade.
