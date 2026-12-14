# R3R4-RECHNUNG: polychromatische Zahl und Minimum der Rang-Klasse (`docs/fernziel/R3R4_RECHNUNG.md`)

- **Datum/Phase:** 08.12.2026, Fernziel R3/R4, Forschungsrunde P3 (Teil A) und P2-Rechnung (Teil B). Auftrag: [`AUFTRAG_R3R4_RECHNUNG.md`](auftraege/AUFTRAG_R3R4_RECHNUNG.md). Ausführung: Claude Code, eine Sitzung. Abnahme: Claude (Orchestrator-Chat).
- **Lauf-IDs:** `R3R4-POLY-GATE0`, `R3R4-POLY-A1`, `R3R4-POLY-A2` (Teil A); `R3R4-KLASSE-B1`, `R3R4-KLASSE-B2` (Teil B).
- **Belegarten hier:** „DRAT“ = Unlösbarkeit mit DRAT-Zertifikat, von `drat-trim` geprüft (`s VERIFIED`); „Rechnung“ = exakt gerechnet und unabhängig nachgeprüft; „offen“ = Zeitlimit erreicht, kein Befund; **C** = Argument ohne fremde Gegenlese. Nichts hier ändert eine Zeile der Tafel; kein Neuheitsanspruch, keine Meldung nach außen.

## 0. Ergebnis

1. **`q = 3` entschieden: `M_5(3) = M_6(3) = M_7(3) = 5`** (6 Farben unlösbar, DRAT; bei `k = 5` zusätzlich mit Kodierung B, mit `vpl` und mit Kissat, je DRAT). Mit der Summenfaser `Z_5` (Gate 0) gilt im Wortmodell `p(3) = 5`. Die Richtung `p ≤ M_k` beruht auf der Ramsey-Reduktion K3 (Status C, [`IDEEN_R3R4_BEWERTUNG_CLAUDE.md`](IDEEN_R3R4_BEWERTUNG_CLAUDE.md) §2.4). Befund **für `q = 3`**: Über polychromatische Färbungen (alle `n`) ist `γ(3) ≤ 4/5` das Bestmögliche; die erste Rechnung (`M_4(3) = 6`) ließ noch 6 offen.
2. **`q = 7`: Gruppenfärbung mit `M = 24` aus `SL(2,3)`**, über der zyklischen Summenfaser (21). Sie gilt für jedes `t`: `CAN(t, t+2, 7) ≤ ⌊7^{t+2}/24⌋`, also `γ(7) ≤ 25/24` (Summenfaser: `4/3`; Rang mit Labels, `s = 5`: 1,43). Geprüft direkt in der Gruppe, im Wortmodell bis `k = 6`, ohne GAP mit Matrizen über `F_3`, und als Array (kleinste Farbklasse für `t = 3, 4, 5` von beiden Verifiern bestätigt). Kein Tabellenabgleich, kein Neuheitsanspruch.
3. **Gruppensuche vollständig** für alle 312 Gruppen der Ordnung `≤ 60` (GAP `SmallGroups`), `q = 3, …, 7`, mit und ohne Untergruppe `H`: Über der Summenfaser liegt **nur** `q = 7`, `M = 24` (`SL(2,3)` mit `H = 1` sowie `GL(2,3)`, `C_2 × SL(2,3)` und `SmallGroup(48,33)` mit `|H| = 2`, Index 24; §A2.2–A2.3). Für `q = 3, 4, 5, 6` nichts über `5, 9, 13, 19`.
4. **A1 sonst nicht entschieden:** `q = 4`: `M_3 = 13` (triviale Schranke erreicht), `M_4 ≥ 11`, `M_5 ≥ 9`; `q = 5`: `M_2 = M_3 = 21`, `M_4 ≥ 18`. Die Instanzen `(4,4,12)`, `(4,5,10)`, `(5,4,19)` sind offen (je zwei Ansätze à 30 min, §A1.4). Obere Schranken für `p(4)`, `p(5)` bleiben die trivialen 13 und 21.
5. **Teil B (Rang-Klasse, `r = 2`, `s ∈ {2, 3, 4}`, `n = 5…8`):** Block-MDS aus RS über `F_{s²}` gibt in allen sieben ungeraden Zellen `S(C) = S_min` (B1); bei geradem `n` erreicht eine zusätzliche `K`-Koordinate `S_min` in 1–52 von 200 Proben. Die lokale Suche (B2) findet für `s = 3, 4` in jeder Zelle `n ≥ 6` Arrays mit `|A_T| < S_min`, stets bei `S = S_min`; der Gewinn ist genau die Mehrfachüberdeckung `M(T) = s·N_2 + (s² + s)·N_3`. Bei `s = 2` liegen die Bestwerte für `n = 7, 8` bei `S > S_min`. `g(n) = (S_min − |A_T|)/q^{t−1}`: `s = 4`: 0,800 (`n = 5`, RS-RATIONAL, `n ≤ s + 1`), 0,416, 0,224, 0,192; `s = 3`: 0, 0,375, 0,234, 0,243; `s = 2`: 0, 0,222, −0,222 (nicht konvergiert), 0,189. Die Abbruchbedingung B („`g < 0,3` überall und fallend“) ist nicht erfüllt (`g = 0,8`, 0,416, 0,375); für `n ≥ 7` liegt `g` in allen Zellen bei 0,19–0,25. Alle 12 Bestarrays von `ca_verify` und `verify_independent.py` bestätigt, nicht eingereicht.

## Gate 0 (Positivkontrollen), Lauf `R3R4-POLY-GATE0`

| Kontrolle | Soll | Ist | Beleg |
|---|---|---|---|
| (a) `q = 2`, `k = 2, 4, 6, 8` | `M_k = 3` | 3 lösbar (Belegung vom Prüfskript bestätigt), 4 unlösbar | DRAT (4/4 `s VERIFIED`) |
| (b) `q = 3`, `k = 3` | 6 lösbar, 7 unlösbar | 6 lösbar (Kodierung A und B), 7 unlösbar (A und B mit Wert-Präzedenz, A ohne Symmetriebrechung mit Kissat, A mit `vpl`) | DRAT (4/4) |
| (c) Summenfasern D6 | Modell für jedes gerechnete `k` | `Z_5 {0,1,2}`: `k = 2…7`; `Z_9 {0,1,3,4}`: `k = 2…7`; `Z_13 {0,1,2,6,9}`: `k = 2…6`; `Z_3 {0,1}`: `k = 8`; jeweils 0 verletzte Familien | Prüfskript `polychrom_check.py` (eigener Code, alle `(α, β, γ)`, nicht nur minimale Familien) |
| Negativkontrollen zu (c) | Verstoß | `Z_9 {0,1,2,4}`: 64/64 verletzt; `Z_14 {0,1,2,6,9}`: 109/109 verletzt | wie (c) |

Gate 0 bestanden; die Läufe A1, A2 wurden danach gestartet.

## A1: obere Schranken im abgeschnittenen Modell, Lauf `R3R4-POLY-A1`

### A1.1 Kodierungen

- **Kodierung A** ([`polychrom_sat.py`](../../scripts/fernziel/r3r4/polychrom_sat.py)): `x_{w,c}`, genau eine Farbe je Wort (ALO + paarweise AMO), für jede inklusionsminimale Familie `F` und Farbe `c` die Klausel `⋁_{w∈F} x_{w,c}`.
- **Kodierung B** (unabhängige Gegenprobe): Leiterkodierung `y_{w,c} = [Farbe(w) ≥ c]`, „Farbe `c` in `F`“ über Hilfsvariablen `e_{w,c} → (y_{w,c} ∧ ¬y_{w,c+1})`.
- **Nur minimale Familien:** Enthält eine Familie eine andere, ist die größere automatisch voll gefärbt; die Lösungsmenge ändert sich nicht.
- Prüfung jeder Lösung mit [`polychrom_check.py`](../../scripts/fernziel/r3r4/polychrom_check.py) (eigener Code: alle `(α, β, γ)` mit `|αβγ| ≤ k − 2`); jedes „unlösbar“ mit DRAT (CaDiCaL oder Kissat) und `drat-trim`.

### A1.2 Symmetriebrechung (jede Reduktion begründet)

1. **`sym none`:** nur `Farbe(leer) = 0`. Begründung: Farben umbenennen.
2. **`sym vp` (Wert-Präzedenz, Farbpermutationen):** feste Wortordnung (Länge, dann lexikografisch); Farbe `c > 0` darf an Wort `i` nur stehen, wenn `c − 1` an einem Wort `j < i` steht. Begründung: Jede Färbung wird durch Umbenennen der Farben nach erstem Auftreten in der Ordnung zu einer solchen; die Familienbedingung ist invariant unter Farbpermutationen.
3. **`sym vpl` (zusätzlich Permutationen von `L`):** Der Präfix `(leer, 1, …, q−1)` ist eine kanonische Partition: Block von „leer“ = `{leer, 1, …, j}`, danach zusammenhängende Blöcke mit nicht steigender Größe. Begründung: Permutationen von `L` bilden Familien auf Familien ab. Zu jeder Färbung wähle `π ∈ Sym(L)`, die die Partition der Einzelbuchstaben nach Farben in diese Form bringt (Buchstaben mit der Farbe von „leer“ zuerst, dann die übrigen Klassen der Größe nach absteigend, je zusammenhängend), und benenne danach die Farben nach erstem Auftreten um. Das Ergebnis erfüllt `vp` und die Präfixform, denn das Umbenennen erhält die Partition. Kontrolle: `vpl` gibt in allen bekannt lösbaren Fällen „lösbar“ (`(3,3,3…6)`, `(4,3,13)`, `(4,4,10)`, `(4,4,11)`, `(5,3,15/18/21)`) und in den bekannt unlösbaren „unlösbar“ (`(3,3,7)`, `(3,5,6)`, DRAT).
4. **Wortumkehr:** nicht benutzt (mit 2. und 3. nicht ohne zusätzlichen Lex-Vergleich verträglich; ein unvollständiger Bruch wäre nicht begründet).
5. **Monotonie:** `M` lösbar ⇒ `M − 1` lösbar (zwei Farben verschmelzen); `M_k` fällt in `k` (Einschränkung auf Wörter der Länge `≤ k − 1`). Daraus folgen die Lücken in der Tabelle unten ohne eigene Instanz.

### A1.3 Befund

| `q` | `k` | Wörter | min. Familien | Befund | Instanzen (Ergebnis, Zeit) | Beleg |
|---:|---:|---:|---:|---|---|---|
| 3 | 5 | 63 | 111 | **`M_5 = 5`** | 6: unlösbar (A/vp CaDiCaL 0,6 s; A/vp Kissat 0,6 s; B/vp CaDiCaL 0,8 s; A/vpl CaDiCaL 0,5 s) | DRAT 4/4 |
| 3 | 6 | 127 | 351 | **`M_6 = 5`** | 6: unlösbar (A/vp, 0,7 s); folgt auch aus `k = 5` | DRAT |
| 3 | 7 | 255 | 1023 | **`M_7 = 5`** | 6: unlösbar (A/vp, 0,7 s) | DRAT |
| 4 | 3 | 40 | 10 | **`M_3 = 13`** (`= q² − q + 1`) | 13: lösbar (0,2 s) | Lösung geprüft |
| 4 | 4 | 121 | 64 | `11 ≤ M_4 ≤ 13` | 11: lösbar (3,1 s); 12: offen (A/vp CaDiCaL 1800 s; A/vpl Kissat §A1.4) | Lösung geprüft; offen |
| 4 | 5 | 364 | 334 | `9 ≤ M_5 ≤ 13` | 10: offen (A/vp CaDiCaL 1800 s; A/vpl Kissat §A1.4) | Summenfaser; offen |
| 5 | 2 | 21 | 1 | **`M_2 = 21`** | 21: lösbar (eine Familie = alle Wörter) | trivial, geprüft |
| 5 | 3 | 85 | 13 | **`M_3 = 21`** | 14…21: lösbar (je `≤ 0,6 s`) | Lösungen geprüft |
| 5 | 4 | 341 | 109 | `18 ≤ M_4 ≤ 21` | 14…18: lösbar (bis 14,4 s); 19: offen (A/vp CaDiCaL 1800 s; A/vpl Kissat §A1.4) | Lösungen geprüft; offen |

Lesart: `q = 3` ist entschieden. Bei `q = 4, 5` ist im Budget keine Schranke unter `q² − q + 1` entstanden; die abgeschnittenen Modelle lassen bei `k = 4` deutlich mehr Farben zu als jede bekannte Färbung aller Längen (`q = 4`: 11 gegen 9; `q = 5`: 18 gegen 13). Das ist ein Befund über die abgeschnittenen Modelle, keine Aussage über `p(4)`, `p(5)`.

### A1.4 Zweiter Versuch mit stärkerer Symmetriebrechung

Die drei offenen Instanzen wurden ein zweites Mal gerechnet, mit `vpl` (§A1.2, 3.) und Kissat statt CaDiCaL, ohne DRAT-Datei (die CaDiCaL-Beweise wuchsen in 30 min auf 9–12 GB; ein „unlösbar“ wäre mit Kodierung B nachzuweisen gewesen). Je 1800 s:

| Instanz | Ergebnis |
|---|---|
| `q = 4`, `k = 5`, `M = 10` | offen |
| `q = 4`, `k = 4`, `M = 12` | offen |
| `q = 5`, `k = 4`, `M = 19` | offen |

Keine weiteren Versuche (Budget je Instanz).

## A2: strukturierte Färbungen für alle Wortlängen, Lauf `R3R4-POLY-A2`

### A2.1 Gruppenfärbungen: Bedingung (Vorüberlegung Claude, hier mitgeprüft, C)

Sei `G` endlich, `H ≤ G`, `g_1, …, g_{q−1} ∈ G`, `S = {1, g_1, …, g_{q−1}}`, `χ(w) = H g_{w_1} ⋯ g_{w_k}` (Rechtsnebenklasse; `χ(leer) = H`).

**Lemma.** `χ` erfüllt das Wortmodell für alle Längen genau dann, wenn `H a S b S = G` für alle `a, b ∈ ⟨S⟩`. Dann `p(q) ≥ [⟨S⟩ : H ∩ ⟨S⟩]`; bei `⟨S⟩ = G` also `p(q) ≥ [G : H]`.

*Beweis.* Assoziativität gibt `χ(α x β y γ) = H a s b s' c` mit `a = χ̄(α)`, `b = χ̄(β)`, `c = χ̄(γ)` (Produkte in `G`) und `s, s' ∈ S` (leerer Buchstabe ↔ `1`). Die Familie trägt alle Nebenklassen genau dann, wenn `H a S b S c = G`, gleichwertig `H a S b S = G`. Für endliches `G` ist die von `S ∖ {1}` erzeugte Halbgruppe die Gruppe `⟨S⟩`; also durchlaufen `a, b` genau `⟨S⟩` (für `β` leer ist `b = 1`). Liegt `aSbS` in `K = ⟨S⟩`, so heißt `H a S b S = G` dasselbe wie `(H ∩ K) a S b S = K` mit `HK = G`, und die Farben `Hg`, `g ∈ K`, entsprechen bijektiv den Nebenklassen `(H ∩ K) g`. ∎

- `H = 1`: die Bedingung `S b S = G` für alle `b` aus dem Auftrag; abelsch ist das `S + S = G` (Summenfaser), also `|G| ≤ q(q+1)/2`; allgemein `|G| = |SS| ≤ q² − q + 1`.
- `H a S b S = G` ist gleichwertig zu `(a⁻¹ H a) S b S = G`: Geprüft wird für jede Konjugierte von `H` und jedes `b`.
- Doppelte oder triviale `g_i`: Ist die Bedingung mit einer Teilmenge `S' ⊆ S` erfüllt, dann auch mit `S`. Es genügt also, `q` verschiedene Elemente mit `1 ∈ S` zu durchsuchen.
- **Von der Färbung zum Array:** `c(b) = χ(Symbole ≠ 0 von b)` färbt `[q]^n`; jede Koordinaten-2-Fläche ist eine Familie, also ist jede Farbklasse ein `CA(n − 2, n, q)` und die kleinste hat höchstens `q^n/M` Zeilen.

### A2.2 Suche

- Gruppen: alle 312 Gruppen der Ordnung `1…60` aus GAP 4.12.1 `SmallGroups` 1.5.3 ([`export_groups.g`](../../scripts/fernziel/r3r4/export_groups.g); Ausgabe 1.429.463 Bytes, sha256 `f30f45651e151c62ffff59b27d874dd2e56b85ec8c14e0414363fcba2c16795a`, nicht im Repo, in 10 s neu erzeugbar), mit allen Untergruppen vom Index 6…43, je Klasse alle Konjugierten.
- Suchprogramm [`groupsearch.c`](../../scripts/fernziel/r3r4/groupsearch.c): für `q = 3…7`, jedes `G`, `H = 1` (falls `6 ≤ |G| ≤ 43`) und jede Untergruppenklasse mit Index `M` in `(T_q, q² − q + 1]`, `T_q` = zyklische Summenfaser (5, 9, 13, 19, 21; `q = 6`: eigene Rechnung, `Z_19`, `{0,1,3,12,14,15}`), alle `S = {1} ∪ (q−1)-Teilmenge`; Vorfilter `|H|·|SS| ≥ |G|` beim Aufbau, dann volle Prüfung. Vollständig im Sinn des Lemmas: Jede Gruppenfärbung mit `|⟨S⟩| ≤ 60` und `M > T_q` wird (als `(⟨S⟩, H ∩ ⟨S⟩)`) gefunden.
- Positivkontrolle: mit Schwelle `T_q − 1` findet das Programm die Summenfasern (`q = 4`: `Z_9`, `C_3 × C_3`; `q = 5`: `Z_13`) und weitere Färbungen mit genau `M = T_q`, z. B. `D_26` mit `|H| = 2` und `C_13 ⋊ C_4` mit `|H| = 4` bei `q = 5` (fünf davon mit `polychrom_check.py` bis `k = 5` bestätigt; Negativkontrolle mit verändertem `S`: 2176 Paare `(a, b)` und 647 Familien verletzt).

| `q` | `T_q` | geprüfte Mengen `(G, H, S)` | Laufzeit | gefunden mit `M > T_q` | bestes `M` | vollständig? |
|---:|---:|---:|---:|---|---:|---|
| 3 | 5 | 500.183 | 0,1 s | keine | 5 (`Z_5`) | ja, `|G| ≤ 60` |
| 4 | 9 | 7.465.213 | 0,3 s | keine | 9 (`Z_9`, `C_3²`) | ja |
| 5 | 13 | 68.357.428 | 2,7 s | keine | 13 (`Z_13`) | ja |
| 6 | 19 | 466.196.950 | ≈ 1 min | keine | 19 (`Z_19`) | ja |
| 7 | 21 | 4.996.894.951 | ≈ 5 min | **3.668**, alle `M = 24` | **24** | ja |

Die Fundstellen bei `q = 7`: `SL(2,3)` (`SmallGroup(24,3)`, `H = 1`): 28 Mengen `S`; `GL(2,3)` (48,29), `C_2 × SL(2,3)` (48,32) und (48,33) mit `|H| = 2`: 28, 3.584 und 28 Mengen. Ausgabe aller Läufe: [`r3r4/a2_gruppen/groupsearch_q3-7.txt.gz`](r3r4/a2_gruppen/groupsearch_q3-7.txt.gz).

### A2.3 Die Färbung `q = 7`, `M = 24`

`G = SL(2, 3)` (Matrizen `(a b; c d)` über `F_3`, Determinante 1), `S` = {`(1 0; 0 1)`, `(0 1; 2 0)`, `(0 1; 2 2)`, `(0 2; 1 1)`, `(1 0; 1 1)`, `(1 1; 1 2)`, `(2 0; 2 2)`}, Symbol `i ↦` `i`-tes Element. Für jedes `b ∈ SL(2,3)` ist `S b S = SL(2,3)`.

Prüfungen (alle bestanden):
1. [`polychrom_check.py group`](../../scripts/fernziel/r3r4/polychrom_check.py) auf je einer Färbung der vier Gruppen ([`a2_gruppen/*.json`](r3r4/a2_gruppen/), Multiplikationstafel, `S`, `H`): Gruppenaxiome der Tafel, Bedingung `H a S b S = G` für alle `a, b`, Wortmodell bis `k = 6` (21.835 Tripel): 0 Verstöße.
2. [`sl23_check.py`](../../scripts/fernziel/r3r4/sl23_check.py) ohne GAP: baut `SL(2,3)` aus Matrizen, findet von den 100.947 Mengen genau **28** (wie die GAP-Suche), prüft eine im Wortmodell bis `k = 6`: 0 Verstöße.
3. Ende-zu-Ende ([`a2_array.py`](../../scripts/fernziel/r3r4/a2_array.py)): kleinste Farbklasse auf `[7]^n` für `n = 5, 6, 7`: 670, 4.811, 34.041 Zeilen; `ca_verify` und `verify_independent.py` je Exit 0 als `CA(·; n−2, n, 7)`. Negativkontrolle (Zeilen mit Präfix `0 0 0` gestrichen): Exit 1/1. Die Arrays sind nur Kontrolle (bei `t ≤ 5` gibt es für `q = 7` OAs), nicht abgelegt; sha256 in [`r3r4/a2_checks.txt`](r3r4/a2_checks.txt).

Kleinste Klasse (exakte Faltung über `G`) für `t = 7, 8, 9, 10`: 1.678.940; 11.762.421; 82.366.471; 576.653.870, gegen `7^{t+2}/24` = 1.681.400; 11.769.802; 82.388.614; 576.720.300 und die zyklische Summenfaser D6 bei `t = 7`: 1.913.256. **Kein Tabellenabgleich** (Abnahme); D6 fand für `q = 7`, `t ≥ 7` keine Tabellenzelle.

### A2.4 Endliche Automaten (optional)

Nicht gerechnet. Begründung: Für `q = 3` ist `M_5(3) = 5` (A1); keine Färbung irgendeiner Art erreicht im Wortmodell 6 Farben. Automaten können bei `q = 3` nichts über der Summenfaser liefern.

### A2.5 Ergebnisform A

| `q` | beste strukturierte Färbung `M` (alle `t`) | `γ(q) ≤ q²/M − 1` | Summenfaser D6 (`γ ≤`) | Rang-Schranke (`γ ≤`) | beste obere Schranke `M_k(q)` | Belegart |
|---:|---|---:|---|---:|---|---|
| 3 | 5 (`Z_5`) | 4/5 = 0,800 | 5 (0,800) | 2,802 (`s = 2`) | **5** (`k = 5, 6, 7`) | DRAT; `p(3) = 5` unter K3 (C) |
| 4 | 9 (`Z_9`) | 7/9 = 0,778 | 9 (0,778) | 1,557 (`s = 3`) | 13 (`k = 3`; `k = 4, 5` offen) | Rechnung; offen |
| 5 | 13 (`Z_13`) | 12/13 = 0,923 | 13 (0,923) | 1,049 (`s = 4`) | 21 (`k = 3`; `k = 4` offen) | Rechnung; offen |
| 6 | 19 (`Z_19`) | 17/19 = 0,895 | – (eigene Rechnung 19) | 0,785 (`s = 5`) | nicht gerechnet | Rechnung |
| 7 | **24 (`SL(2,3)`)** | **25/24 = 1,042** | 21 (1,333) | 1,430 (`s = 5`, Labels) | nicht gerechnet | Rechnung, drei Prüfwege |

Rang-Schranke: `γ(q) ≤ q²(1 − ∏_{h≥2}(1 − s^{−h})) − 1` aus dem Erwartungswert der Rang-Bauart (`q = s + 1`: R3_OBEN O4; `s < q − 1`: Labels, IDEEN_FABLE §3), kleinster Wert über die Primzahlpotenzen `s ≤ q − 1`, numerisch. Bei `q = 6` ist die Rang-Schranke besser als jede gefundene Färbung, bei `q = 3, 4, 5, 7` die Färbung.

**Trend (nur für `q = 3…7`):** Das beste strukturierte `M/q²` liegt bei 0,556; 0,563; 0,520; 0,528; 0,490, also `γ(q) ≤ q²/M − 1` zwischen 0,78 und 1,04; `q·γ`-Schranken wachsen. Keine gefundene Färbung kommt dem Fernziel `p(q) ≥ q² − Cq` näher als die Summenfasern; für `q = 3` ist es im Wortmodell ausgeschlossen. Für größere `q` ist damit nichts gesagt (Regel für negative Befunde).

**Abbruch A:** Die Bedingung des Auftrags ist für `q = 3` erfüllt (A2 nichts über 5, `M_k(3) = 5`): Befund für `q = 3` festgehalten. Für `q = 4, 5` ist A1 nicht auf den Summenfaserwert gesunken (offen); für `q = 7` liegt A2 über der Summenfaser.

## B: Rang-Klasse, `r = 2` (`n = t + 2`, `D = n + 1`, `q = s + 1`)

Programm [`rang2.py`](../../scripts/fernziel/r3r4/rang2.py) mit C-Kern [`rang2_core.c`](../../scripts/fernziel/r3r4/rang2_core.c) (nach `rang_grenze_core.c`, gleiche Körper- und Symbolkonvention; zählt `|A_T|` per Tiefensuche mit Gauß-Reduktion, im Vollmodus die Kerndimension `d(b)` je Wort, `N_d`, `S = Σ_b (s^{d(b)} − 1)/(s − 1)` und die unbedeckten `(t`-Menge, Tupel`)`). Selbsttest des Kerns gegen direkte Rangrechnung in Python (`s = 2`, `n = 5`, drei zufällige `T`): ok. `S_min = Σ_j C(n, j) s^j (s^{n−1−2j} − 1)/(s − 1)` (IDEEN_FABLE §3.2, `dim C = t + 1`).

### B1: Block-MDS explizit, Lauf `R3R4-KLASSE-B1`

`K² ≅ F_{s²} = F_s[θ]/(θ² − αθ − β)` (erstes irreduzibles Paar `(α, β)`), Basis `1, θ`. Ungerades `n`, `d = (n+1)/2`: Prüfmatrix des doppelt erweiterten RS-Codes über `F_{s²}` mit Spalten `(1, a, …, a^{d−1})` (`a` durchläuft die Elemente von `F_{s²}`) und `(0, …, 0, 1)`; `T_i(x, y) = h_i·(x + yθ) ∈ F_{s²}^d ≅ K^{2d} = K^D`. Gerades `n`: `d = n/2` und eine zusätzliche Zeile `(φ_{i,1}, φ_{i,2})` je `T_i`, 200 Zufallsproben (`random.Random(500 + 10s + n)`). Ausgabe: [`r3r4/b1_blockmds.txt`](r3r4/b1_blockmds.txt).

| `s` | `n` | `t` | `q^t` | `|A_T|` | `S` | `S_min` | `N_1`, `N_2`, `N_3` | unbedeckt | `S = S_min` |
|---:|---:|---:|---:|---:|---:|---:|---|---:|---|
| 2 | 3 | 1 | 3 | 3 | 3 | 3 | 3 | 0 | ja |
| 2 | 5 | 3 | 27 | 45 | 45 | 45 | 45 | 0 | ja |
| 3 | 5 | 3 | 64 | 100 | 100 | 100 | 100 | 0 | ja |
| 3 | 7 | 5 | 1024 | 1924 | 1960 | 1960 | 1912, 12 | 0 | ja |
| 3 | 9 | 7 | 16384 | 34336 | 35140 | 35140 | 34080, 252, 4 | 0 | ja |
| 4 | 5 | 3 | 125 | 185 | 185 | 185 | 185 | 0 | ja |
| 4 | 7 | 5 | 3125 | 5405 | 5425 | 5425 | 5400, 5 | 0 | ja |

Erwartung `S(C) = S_min` in allen sieben Zellen bestätigt (Rechnung). Ab `n = 7` hat schon der Block-MDS-Bau Wörter mit Kerndimension 2 und 3, also `|A_T| < S_min`.

Gerades `n` (eine `K`-Koordinate ergänzt): `S = S_min` ist erreichbar, in 40 (`s=2, n=4`), 8 (`s=3, n=6`), 52 (`s=4, n=6`), 2 (`s=3, n=8`), 1 (`s=4, n=8`) von 200 Proben; bestes `|A_T|` dabei 15, 481, 1073, 8584, 28849. Für `s = 2`, `n ≥ 6` gibt es keinen RS-Code über `F_4` der Länge `n` (`n > s² + 1`); dort kein Block-MDS.

### B2: kleinstes `|A_T|`, Lauf `R3R4-KLASSE-B2`

Lokale Suche wie `rang_grenze.py`: Zug = ein Eintrag eines `T_i` (Wahrscheinlichkeit 0,8) oder eine Spalte eines `T_i` neu; annehmen, wenn `|A_T|` nicht steigt. 20 Neustarts je Zelle mit `random.Random(10000 s + 100 n + Lauf)`: Läufe 0–7 Zufall, 8–13 Block-MDS (B1; für `s = 2`, `n ≥ 6` Zufall), 14–19 RS-RATIONAL (ungerades `n`; gerades `n`: Zufall). RS-RATIONAL: `T_i(x, y) = (x h_i, y h_i)`, `h_i` Spalten der Prüfmatrix eines `[n, n − k − 1]`-Codes über `F_s` (`k = (n−1)/2`): doppelt erweiterter RS für `n ≤ s + 1`, sonst bester von 3000 Zufallscodes nach Minimaldistanz (gefunden: `[5,2,3]` bei `s = 2, 3`; `[7,3,4]` bei `s = 2, 3, 4`). Für `n > s + 1` liegen die RS-RATIONAL-Starts selbst über `S_min` (`S − S_min` = 24, 168, 36, 540, 1600 bei `(s, n)` = (2,5), (2,7), (3,5), (3,7), (4,7)); die Suche verbessert sie in zwei Zellen auf den Zellbestwert. Festes Budget 3000 Züge je Neustart; für die billigen Zellen (`s = 2`; `s = 3`, `n ≤ 7`) zusätzlich 30.000 Züge: in allen sieben Zellen dasselbe Bestergebnis wie mit 3000 ([`r3r4/b2/b2_30000.txt`](r3r4/b2/b2_30000.txt)). Positivkontrolle: Der RS-RATIONAL-Start bei `s = 4`, `n = 5` hat `|A_T| = 165` = Formel aus [`AUFTRAG_R3_RS_RATIONAL.md`](auftraege/AUFTRAG_R3_RS_RATIONAL.md).

`c = (|A_T| − q^t)/q^{t−1}` (Klassenkonstante der Zelle), `g = (S_min − |A_T|)/q^{t−1}`.

| Bereich | `s` | `n` | `t` | bestes `|A_T|` (Start) | `S` | `S_min` | `N_2`, `N_3` | `c` | `g` |
|---|---:|---:|---:|---|---:|---:|---|---:|---:|
| `n ≤ s + 1` | 4 | 5 | 3 | 165 (Zufall; RS-RATIONAL gleich) | 185 | 185 | 5 | 1,600 | **0,800** |
| `n > s + 1` | 2 | 5 | 3 | 45 (Zufall) | 45 | 45 | – | 2,000 | 0 |
| | 2 | 6 | 4 | 169 (Zufall) | 175 | 175 | 3 | 3,259 | 0,222 |
| | 2 | 7 | 5 | 543 (Zufall) | 597 | 525 | 27 | 3,704 | −0,222 |
| | 2 | 8 | 6 | 1809 (Zufall) | 2079 | 1855 | 129, 2 | 4,444 | 0,189 |
| | 3 | 5 | 3 | 100 (Zufall) | 100 | 100 | – | 2,250 | 0 |
| | 3 | 6 | 4 | 466 (Zufall) | 490 | 490 | 8 | 3,281 | 0,375 |
| | 3 | 7 | 5 | 1900 (RS-RATIONAL) | 1960 | 1960 | 20 | 3,422 | 0,234 |
| | 3 | 8 | 6 | 8536 (Block-MDS) | 8785 | 8785 | 83 | 4,336 | 0,243 |
| | 4 | 6 | 4 | 1033 (Zufall) | 1085 | 1085 | 13 | 3,264 | 0,416 |
| | 4 | 7 | 5 | 5285 (RS-RATIONAL) | 5425 | 5425 | 35 | 3,456 | 0,224 |
| | 4 | 8 | 6 | 28765 (Zufall) | 29365 | 29365 | 140, 2 | 4,205 | 0,192 |

Alle Bestarrays: unbedeckt 0 im Kern; `ca_verify` und `verify_independent.py` je Exit 0; Negativkontrolle (Zeilen mit Präfix `0 0 0` gestrichen) je Exit 1/1 ([`r3r4/b2/verify.txt`](r3r4/b2/verify.txt); Arrays und `T` in [`r3r4/b2/`](r3r4/b2/)). Zum Vergleich der frühere Lauf `IDEEN-R3R4-ZEUGEN` (ein Lauf je Zelle): 45, 169, 100, 478; hier 45, 169, 100, 466.

**Trend `g(n)` bei festem `s` (nur diese Zellen):** Für `s = 4` fällt `g` in `n` (0,80; 0,42; 0,22; 0,19), für `s = 3` ab `n = 6` (0,375; 0,234; 0,243), bei `s = 2` ist die Suche für `n = 7` nicht konvergiert. Für `n ≥ 7` liegt `g` in allen Zellen bei 0,19–0,25 und der Gewinn kommt ausschließlich aus Mehrfachüberdeckung bei `S = S_min`; die Klassenkonstante `c` der besten Arrays liegt dort zwischen 3,4 und 4,4 und wächst mit `n` wie `(S_min − q^t)/q^{t−1}`. Das ist weder ein Beweis für noch gegen die Klassenkonstante 3; die Zellen sind klein (`q ≤ 5`) und die Suche ist nicht erschöpfend.

**Abbruch B:** Die Bedingung „`g < 0,3` in allen Zellen und fallend“ ist nicht erfüllt (`g = 0,800` bei `s = 4, n = 5` = RS-RATIONAL im Bereich `n ≤ s + 1`; 0,416 und 0,375 bei `n = 6`). Die Regel sieht für diesen Fall nichts vor; nicht nachgesetzt.

## A3/B3: Laufprotokoll (Pflichtfelder nach `AGENTS.md` §2)

| Feld | `R3R4-POLY-GATE0` + `R3R4-POLY-A1` | `R3R4-POLY-A2` | `R3R4-KLASSE-B1` | `R3R4-KLASSE-B2` |
|---|---|---|---|---|
| Datum / Phase | 08.12.2026, Fernziel R3/R4 (P3) | wie links | 08.12.2026, Fernziel R3/R4 (P2) | wie links |
| Ziel | `M_k(q)` im Wortmodell; keine Zielzelle `CA(N; t, k, v)` | Gruppenfärbungen, `q = 3…7`, `|G| ≤ 60` | Block-MDS, `s = 2,3,4` | kleinstes `|A_T|`, `s = 2,3,4`, `n = 5…8` |
| Modus | SAT: CaDiCaL 3.1.0 (`e4d9bd9`), Kissat (`8af8e56`), DRAT mit drat-trim (`2e3b2dc`) | vollständige Aufzählung (C), GAP 4.12.1 / SmallGroups 1.5.3 | exakte Konstruktion | lokale Suche |
| Parameter, Seed | Kodierungen A/B, Symmetriebrechung `none`/`vp`/`vpl`; deterministisch | Schwelle `T_q` = 5, 9, 13, 19, 21 | `random.Random(500 + 10s + n)`, 200 Proben | 20 Neustarts, Seeds `10000 s + 100 n + Lauf`, 3000 Züge (billige Zellen zusätzlich 30.000) |
| Hardware | Intel Xeon @ 2,30 GHz, 4 Threads; je Instanz 1 Thread | 1 Thread | 1 Thread | 1 Thread je Zellgruppe, 3 parallel |
| Budget / Laufzeit | 30 min je Instanz; entschiedene Instanzen `≤ 15 s`; 3 Instanzen × 2 Versuche × 1800 s offen | 3,2 s (`q ≤ 5`), ≈ 1 min (`q = 6`), ≈ 5 min (`q = 7`) | 7 s | ≈ 21 min (größte Zelle); erweitert (30.000 Züge, 7 Zellen) ≈ 26 min |
| Durchsatz | entfällt (kein Zugzähler) | ≈ 1,5·10⁷ geprüfte `(G, H, S)`/s | entfällt | ≈ 50 Züge/s (`s = 4, n = 8`) bis ≈ 1000 Züge/s (`s = 2`) |
| Bestwert | `M_5(3) = M_6(3) = M_7(3) = 5`; `M_3(4) = 13`; `M_4(4) ≥ 11`; `M_3(5) = 21`; `M_4(5) ≥ 18` | `M = 24` bei `q = 7` | `S = S_min` 7/7 | Tabelle B2 |
| Belegart | DRAT (unlösbar), Lösungen mit eigenem Prüfskript; „offen“ = Zeitlimit, kein Befund | Rechnung, vollständig für `|G| ≤ 60`; Fund dreifach geprüft (Gruppe, Wortmodell, Matrizen ohne GAP) + Array-Kontrolle mit beiden Verifiern | Rechnung exakt | heuristische Suche; Bestarrays dual verifiziert, nicht eingereicht |

### Reproduktion

```bash
bash scripts/fernziel/r3r4/lauf_gate0_a.sh /tmp/r3r4_lauf          # Gate 0, A1 (q = 3), A2 vollständig, Prüfungen
python3 scripts/fernziel/r3r4/run_sat.py 4 4 12                    # offene Instanzen (je 1800 s), ebenso 4 5 10 und 5 4 19
python3 scripts/fernziel/r3r4/run_sat.py 4 5 10 --sym vpl --solver kissat --noproof
python3 scripts/fernziel/r3r4/rang2.py b1 --nphi 200 > docs/fernziel/r3r4/b1_blockmds.txt
python3 scripts/fernziel/r3r4/rang2.py b2 --cells 4:8 --moves 3000  # je Zellgruppe, siehe §B2
```

Ausgaben und Prüfsummen: [`r3r4/`](r3r4/) (`a1_sat.txt`, `gate0_a_repro.txt`, `a2_gruppen/`, `a2_checks.txt`, `b1_blockmds.txt`, `b2/`). DRAT-Beweise der entschiedenen Instanzen sind 3–5 MB groß und nicht abgelegt (aus CNF und Löser in unter 1 s neu erzeugbar; sha256 in `a1_sat.txt`).
