# Gegenlese Nr. 330 sowie Nr. 326/327 (Lemma 1 und Satz B)

21.12.2026 · Gemini 4 Helium (Reasoning high) · Branch `gemini/gegenlese-330-326` (Basis `main` @ `60316c3`, Merge von PR `#585`).  
Eigener Code, Protokoll und Prüfsummen: [`scripts/fernziel/gegenlese_330_326_gemini/`](../../scripts/fernziel/gegenlese_330_326_gemini/) (`output.txt`, `SHA256SUMS` 12/12 OK). Opus' Code wurde nicht verwendet (nur lesende Prüfung). Nicht geändert: `docs/THEOREMS.md`, `docs/RUN_LOG.md`, `STATUS.md`, `verifiers/`.

---

## Teil 1 – Urteil

### Zusammenfassung je Nummer

| Nr. | Gegenstand | Urteil | Belegart gerechtfertigt? |
|---|---|---|---|
| **326** | Lemma 1 (`μ` statt `1`, `d ≥ 77, 159, 262` bei `r = 0`) | **trägt** | **B** für den Beweis, **B-r** für `μ(5)=2, μ(7)=5, μ(9)=9` (unabhängig bestätigt mit `circle_check=OK`). |
| **327** | Satz B (Zweischicht ohne exakte Schicht, §2.1–2.3: `646`, `2429`, `6597` bedingt) | **trägt mit Korrektur** (nur Formulierungspräzisierung, keine sachliche Änderung) | **B** für Satz B und die Reduktion §2.2, **B-r** für die endliche Gegenspieler-Rechnung §2.3 (für `q = 5, 7` unbedingt; für `q = 9` bedingt unter Desarguesschheit jeder exakten Faser). |
| **330** | Kein `(11, 9⁷, 5)_9`-Code (`CAN(7, 11, 9) ≥ 4 782 970`), Kette `96 → 6 → 6 → 3 → 1 → 0`, einzige `(10, 9⁶, 5)_9`-Klasse = `PRS(10, 6)_9` | **trägt** (mit einem Dokumentationshinweis zu `t4c67d405aab9` und Vorbehalt EW-Vollständigkeit) | **B-r** gerechtfertigt (abhängig von der Vollständigkeit der EW-Listen `maxMOLS9.4.txt` und `maxMOLS9.5.txt`). Ohne Gegenlese der EW-Aufzählung ist kein reines `B` möglich. |

### Befunde (`K1`, `K2`, …)

- **K1 (Nr. 327 – Quantor in §2.3-Tabelle).**  
  *Ort:* [`R4_APLUS_HEBEN_OPUS.md`](R4_APLUS_HEBEN_OPUS.md), Zeile 78.  
  *Art:* Ungenaue Formulierung. Dort steht „falls **die** exakte Faser desarguessch ist“. Im Gegenspieler-Argument (§2.2) wird Satz B auf das vom Beweis gelieferte exakte Paar `(a, b)` mit kleinem `e_a + e'_b` angewandt, das man vorab nicht kennt.  
  *Reparatur:* Ersetzen durch „falls **jede** exakte Faser desarguessch ist“ (wie in Nachtrag 137 Zeile 1706 bereits korrekt formuliert).

- **K2 (Nr. 327 – impliziter Gleichheitsschritt in §2.2).**  
  *Ort:* [`R4_APLUS_HEBEN_OPUS.md`](R4_APLUS_HEBEN_OPUS.md), Zeile 70.  
  *Art:* Ausgelassener Zwischenschritt in der Begründung „notwendig und hinreichend“ für das Transportproblem mit Untergrenzen `1`. Dass sich `E_{ab} ≥ 1` auf den billigen Paaren `H` mit `∑_b E_{ab} = e_a` und `∑_a E_{ab} = e'_b` ohne Obergrenzen genau dann ergänzen lässt, wenn `r_a = e_a − deg_H(a) ≥ 0` und `c_b = e'_b − deg_H(b) ≥ 0` gilt, folgt aus der Summengleichheit `∑_a r_a = d − |H| = ∑_b c_b ≥ 0`.  
  *Reparatur:* Ein Satz in §2.2 ergänzen: `E_{ab} = 1_H(a, b) + F_{ab}` mit `F_{ab} ≥ 0`, `∑_b F_{ab} = r_a`, `∑_a F_{ab} = c_b`, lösbar genau dann, wenn alle `r_a, c_b ≥ 0`, weil `∑_a r_a = d − |H| = ∑_b c_b`.

- **K3 (Nr. 327 – implizite Voraussetzung für `q = 5, 7`).**  
  *Ort:* [`R4_APLUS_HEBEN_OPUS.md`](R4_APLUS_HEBEN_OPUS.md), Zeilen 56 und 62.  
  *Art:* Knappheit. Die Desarguesschheit jeder affinen Ebene der Ordnung `5` und `7` (Eindeutigkeit von `AG(2, 5)` und `AG(2, 7)`) sowie die Anwendung von Segre (1955) auf `(q+1)`-Bögen in `PG(2, q)` für ungerades `q ≥ 5` werden ohne explizites Zitat benutzt.  
  *Reparatur:* Kurzen Verweis auf die Eindeutigkeit der projektiven Ebenen der Ordnung `5` und `7` sowie Segre (1955) in §2.1 aufnehmen. *(Hinweis zur Tabelle Zeile 19: `659 = 625 + 34` nutzt Dots Nenner `C(q+1, 4)`, während Zeile 31 `d ≥ 36` den verschärften Nenner `C(q+1, 4) − 1` nutzt; beides ist in sich konsistent.)*

- **K4 (Nr. 330 – Vorgängerangabe bei `t4c67d405aab9`).**  
  *Ort:* [`MDS_Q9_T7_OPUS.md`](MDS_Q9_T7_OPUS.md), Zeile 107.  
  *Art:* Dokumentationsunschärfe (kein Fehler). Die Tabelle nennt für `t4c67d405aab9` (`|Aut| = 314 928`, bei uns `t4c1`, `cands = 0`) nur den Vorgänger `t3c236078658c` (`t3c2`). Gemäß unserer Auszählung der 72 Verkürzungen gilt jedoch `m_3 = [54, 9, 9, 0, 0, 0]`: die Klasse entsteht aus **allen drei** linearen `(7, 9³, 5)_9`-Klassen (`t3c0`: `54·11664/314928 = 2`, `t3c1`: `9·244944/314928 = 7`, `t3c2`: `9·69984/314928 = 2`; beobachtete Summe `2 + 7 + 2 = 11`). Da Opus in §3 Zeile 71 ausdrücklich definiert, ab Stufe 4 nur *eine* Vorgängerklasse anzugeben, ist die Zeile formal zulässig.  
  *Reparatur:* Optional in der Tabelle alle drei Vorgänger (`t3c06a1b1c960`, `t3c4c2c6cb2c2`, `t3c236078658c`) nennen.

- **K5 (Nr. 330 – Additivität der Nebenbefunde geklärt, in Nachtrag 139 als „ungeprüft“ markiert).**  
  *Ort:* [`MDS_Q9_T7_OPUS.md`](MDS_Q9_T7_OPUS.md), Zeilen 29, 95–97, 108, 116, 159; Nachtrag 139 Zeilen 1747–1752.  
  *Art:* Fehlende Teilinformation (kein Fehler). Unsere eigene Prüfung zeigt:
  - `(7, 9³, 5)_9`, `t3c3` (`|Aut| = 34 992`, aus `hall:l90:M81-82-84/-1` und `EWmax5:6/-2`, bei Opus `t3c0f6fbdb114`) ist **exakt `GF(3)`-additiv**, aber **nicht `GF(9)`-linear**.
  - `(7, 9³, 5)_9`, `t3c4` (`|Aut| = 1 944`) und `t3c5` (`|Aut| = 2 592`) sowie `(8, 9⁴, 5)_9`, `t4c5` (`|Aut| = 93 312`) und `(9, 9⁵, 5)_9`, `t5c2` (`|Aut| = 7 558 272`) sind **nicht `GF(3)`-additiv** (und damit auch nicht `GF(9)`-linear).  
  *Reparatur:* Bei Übernahme in `THEOREMS.md` den Status von „Additivität ungeprüft“ präzisieren (passt exakt zur in Nachtrag 139 zitierten BGL-Grenze: nur bei `(7, 9³, 5)_9` tritt eine additive, nichtlineare Klasse auf).

- **K6 (Nr. 330 – Hinweis zu externer Datenbasis und Abhängigkeiten).**  
  *Ort:* [`MDS_Q9_T7_OPUS.md`](MDS_Q9_T7_OPUS.md), §5 Zeilen 141–143; Nachtrag 139 Zeile 1746.  
  *Art:* Korrekte Kennzeichnung als `B-r`. Ohne eine unabhängige Neuaufzählung aller 4- und 5-MOLS(9) hängt Stufe 2 an `maxMOLS9.4.txt` und `maxMOLS9.5.txt` (Egan–Wanless 2016) sowie der Vollständigkeit der vier projektiven Ebenen der Ordnung 9 (LKT 1991). Latinität, Orthogonalität, Maximalität und paarweise Verschiedenheit aller 22 maximalen 4-MOLS(9) sowie die Zahl `96 = 74 + 22` sind von uns unabhängig bestätigt.  
  *Reparatur:* Keine; `B-r` beibehalten.

- **K7 (Nr. 330 – Verifier-Status / fehlendes Ergebnisobjekt).**  
  *Ort:* Gesamte Lieferung Nr. 330.  
  *Art:* Positiv bestätigt. Es existiert kein `(11, 9⁷, 5)_9`-Code; `sha256sum -c verifiers/SHA256SUMS` ergibt `3/3 OK`, `git diff main -- verifiers/` ist leer.

---

### Dokumentation Teil A: Eigene Nachrechnung von Nr. 330

#### A.1 Prüfung der 96 Spezies der 4-MOLS(9) (`nets4_gemini.py`, `nets4_check.c`)

Verwendete Daten (SHA-256 geprüft):
- `planes_q9.txt`: `586b1b447f467d9c50c45c9686d077bc3014b90222a04eb4e27a39f8ee0c227c`
- `maxMOLS9.5.txt`: `8ed69084222b6efa8783bdf4ced4d878a18fc4a42ee20ae8defbc3fe90a0d599`
- `maxMOLS9.4.txt`: `0128ba744c2b6a9f48429baeba41d3b0ac1f03ee76cef0bbab7d4c83e197532e`

Ergebnis (ohne nauty/Traces, eigene Isomorphie- und Automorphismus-Engine in C):
- **4 projektive Ebenen der Ordnung 9:** Axiome OK (91 Punkte, 91 Geraden). Orbits auf 4-Mengen von Parallelenklassen (`m = 4`): `desarguesian` 2 (`[2730, 16380]`), `hall` 7 (`[10, 80, 120, 1080, 4860, 6480, 6480]`), `dual_hall` 7 (`[120, 540, 720, 720, 810, 6480, 9720]`), `hughes` 13 (`[13, 78, 104, 117, 234, 312, 468, 468, 936, 936, 4212, 5616, 5616]`).
- **EW `maxMOLS9.5.txt`:** `36` Mengen, `180/180` lateinisch, `360/360` orthogonal → mit 20 einbettbaren 5-MOLS-Spezies `56 × 7 = 392` nicht-maximale 4-MOLS(9)-Kandidaten.
- **EW `maxMOLS9.4.txt`:** `22` Mengen, `88/88` lateinisch, `132/132` orthogonal.
- **Klassifikation (`nets4_check.c`, `60,06 s`):** **`96 = 74` nicht-maximal + `22` EW-maximal**, `0` EW-Duplikate. Paarweiser Test über alle `C(96, 2) = 4 560` Paare: `0` Duplikate. Einbettbar aus den 4 Ebenen: `27` (`0` fehlend, `0` in EW-maximal).
- **Maximalität:** Alle `22` EW-4-MOLS(9) sind nicht erweiterbar (`21` mit `trans = 0`, `EWmax4:19` mit `trans = 6 < 9`). Positivkontrolle: alle `74` nicht-maximalen Spezies sind erweiterbar (`0` nicht erweiterbar).

#### A.2 Begründung der Wurzel-Symmetriereduktion unter `Aut(X)` (`stage23_sym_gemini.c`)

Sei `X` ein fester Vertreter einer 4-MOLS(9)-Spezies (`OA(81; 2, 6, 9)`), `G = Aut(X)` seine exakt berechnete Automorphismengruppe (Spalten- und je Spalte Symbolpermutationen, die `X` stabilisieren). `G` wirkt treu und verlustfrei auf der Menge der Kandidatenwörter `w ∈ [9]^6` (mit höchstens `2` Übereinstimmungen zu `X`) und auf der Menge der DLX-Spalten `(S, τ)` (ungetroffene Tripel `τ` auf `S ∈ C([6], 3)`).

- **Ebene 1:** Wähle eine Wurzelspalte `c₀` und sei `H = Stab_G(c₀)`. Jede exakte Überdeckung `U` enthält genau eine Zeile `r₁ ∈ R(c₀)` durch `c₀`. Für jedes `h ∈ H` ist `h(U)` wieder eine gültige exakte Überdeckung durch `h(r₁) ∈ R(c₀)`. Zerlegt man `R(c₀)` in `H`-Bahnen `O₁, …, O_m` mit Vertretern `r₁^(i)`, so tragen alle Zeilen einer Bahn dieselbe Lösungszahl; die gewichtete Summe `∑_i |O_i| · sols(r₁^(i))` ist exakt gleich der unreduzierten Gesamtzahl `L_X`, und jede Isomorphieklasse oberhalb von `X` wird durch mindestens eine Lösung eines Vertreters erreicht.
- **Ebene 2:** Für festen Vertreter `r₁` einer Bahn `O_i` sei `G₁ = Stab_H(r₁)` der Punktstabilisator von `c₀` und `r₁`. Wähle nach Auswahl von `r₁` eine ungedeckte Spalte `c₁` und setze `G₂ = Stab_{G₁}(c₁)`. Jede Fortsetzung von `{r₁}` deckt `c₁` durch genau eine aktive Zeile `r₂ ∈ R(c₁)`. Da jedes `g ∈ G₂` sowohl `c₀`, `r₁` als auch `c₁` festlässt, bildet `g` gültige Fortsetzungen von `{r₁, r₂}` bijektiv auf gültige Fortsetzungen von `{r₁, g(r₂)}` ab. Mit den `G₂`-Bahnen `O₂^(j)` auf `R(c₁)` ist das exakte Gesamtgewicht eines Arbeitspakets `(r₁, r₂)` gleich `w = |O₁| · |O₂|`.
- **Gegenprobe (`--sym 0` vs `--sym 1` vs `--sym 2`) auf `sp = 8` (`dual_hall:l81:M0-1-2/-0`, `|Aut| = 432`):**
  - `--sym 0`: `1 513 921` Knoten, `raw = 15`, `L_X = 15` (`288,65 s` CPU)
  - `--sym 1`: `288 383` Knoten, `raw = 3`, `L_X = 15` (`56,60 s` CPU)
  - `--sym 2`: `288 383` Knoten, `raw = 3`, `L_X = 15` (`59,08 s` CPU)

#### A.3 Stufe 2 → 3 über alle 96 Spezies (`stage23_sym_gemini.c`)

Hardware: Intel Xeon @ 2,00 GHz, 4 Kerne, 15 GiB RAM (eigener bucket-freier Knuth-DLX-Kern, `8`-Byte-Knoten).

- Abgedeckt: **`96 / 96`** Spezies (`missing = []`, `merge_unions.py` über alle 13 Chunk-Dateien).
- Kandidatensumme: **`1 770 378`** (exakt gleich wie bei Opus), `zc = 0` überall.
- Gesamtaufwand: **`105 050 382` DLX-Knoten**, **`11 661,66 s` CPU (`3,24 h`)**, Rate **`9 008` Knoten/s CPU**.
- **`88` Spezies** mit `L_X = 0` (darunter **alle `22` maximalen 4-MOLS(9)**, `idx 74..95`).
- **`8` Spezies** mit `L_X > 0`, Summe **`L_X = 107`** (`33` Roh-Vereinigungen):

| `idx` | Unser Label | Opus-Label | `\|Aut(X)\|` | Kandidaten | DLX-Knoten | `raw` | `L_X` | Bahnformel RHS |
|---:|---|---|---:|---:|---:|---:|---:|---:|
| 0 | `desarg:l0:M1-10-19/-0` | `desarg:0:81-82-83/-6` | 31 104 | 23 328 | 26 883 858 | 8 | **36** | `36,000000` OK |
| 1 | `desarg:l0:M1-10-19/-1` | `desarg:0:81-82-83/-0` | 5 184 | 18 144 | 546 302 | 14 | **28** | `28,000000` OK |
| 3 | `hall:l90:M81-82-84/-1` | `hall:90:81-82-84/-1` | 3 888 | 19 440 | 1 219 490 | 1 | **3** | `3,000000` OK |
| 8 | `dual_hall:l81:M0-1-2/-0` | `dualhall:81:0-1-2/-0` | 432 | 17 928 | 301 021 | 3 | **15** | `15,000000` OK |
| 9 | `dual_hall:l81:M0-1-2/-6` | `dualhall:81:0-1-2/-6` | 2 592 | 20 736 | 2 252 156 | 2 | **9** | `9,000000` OK |
| 10 | `dual_hall:l81:M0-1-90/-1` | `dualhall:81:0-1-3/-6` | 432 | 18 504 | 318 873 | 1 | **2** | `2,000000` OK |
| 11 | `dual_hall:l81:M0-1-3/-1` | `dualhall:81:0-1-3/-1` | 576 | 20 160 | 1 399 247 | 2 | **8** | `8,000000` OK |
| 37 | `EWmax5:6/-2` | `EWmax5:6/-2` | 5 832 | 17 010 | 131 269 | 2 | **6** | `6,000000` OK |
| | **Summe** | | | **1 770 378** *(alle 96)* | **105 050 382** *(alle 96)* | **33** | **107** | **8/8 OK** |

Alle `33` Roh-Vereinigungen wurden vollständig in je genau `1` Schichtpartition (`parts = 1`) zerlegt und als gültige `OA(729; 3, 7, 9)` verifiziert (`u = 1..22` in `run_s3_s7_fast.c` mittels `s3_conic_6subsets` in `0,00–0,01 s` je Union; `u = 23..33` mittels Cliquen-Färbung und `OA`/`ic_bad`-Prüfung in Python). Gewichtete Zuordnung zu `t3c0..5`: `t3c0: 48`, `t3c1: 8`, `t3c2: 8`, `t3c3: 9`, `t3c4: 16`, `t3c5: 18` (`Summe = 107`).

#### A.4 Stufen 3 → 7 (`run_s3_s7_fast.c`, `indep_final7_gemini.c`, `check_t7_gemini.py`)

Die Kette **`96 → 6 → 6 → 3 → 1 → 0`** stimmt in allen Klassenzahlen, Kandidatenzahlen und `|Aut|`-Werten exakt mit Opus überein:

- **Stufe 3, `(7, 9³, 5)_9` (6 Klassen):**
  - `t3c0` (`|Aut| = 11 664`, `m_sp = {0:9, 1:54}`, `1/7` Kegelschnitt-6-Mengen): **`GF(9)`-linear**, `34 992` Kandidaten (`6` Vereinigungen → `t4c0`×2, `t4c1`×2, `t4c2`×2).
  - `t3c1` (`|Aut| = 244 944`, `m_sp = {0:63}`, `0/7` Kegelschnitt-6-Mengen): **`GF(9)`-linear**, `46 656` Kandidaten (`8` Vereinigungen → `t4c1`×7, `t4c3`×1).
  - `t3c2` (`|Aut| = 69 984`, `m_sp = {0:9, 1:54}`, `7/7` Kegelschnitt-6-Mengen): **`GF(9)`-linear**, `29 160` Kandidaten (`5` Vereinigungen → `t4c1`×2, `t4c4`×3).
  - `t3c3` (`|Aut| = 34 992`, `m_sp = {3:27, 37:36}`): **exakt `GF(3)`-additiv, nicht `GF(9)`-linear** (s. A.5), `0` Kandidaten.
  - `t3c4` (`|Aut| = 1 944`, `m_sp = {8:27, 10:9, 11:27}`): **nicht `GF(3)`-additiv** (s. A.5), `6 480` Kandidaten (`zc = 87 480` → `0` Vereinigungen).
  - `t3c5` (`|Aut| = 2 592`, `m_sp = {8:54, 9:9}`): **nicht `GF(3)`-additiv** (s. A.5), `13 608` Kandidaten (`2` Vereinigungen → `t4c5`×2).

- **Stufe 4, `(8, 9⁴, 5)_9` (6 Klassen; Beobachtungen `t4c0..5 = 2, 11, 2, 1, 3, 2`):**
  - `t4c0` (`m_3 = [72,0,0,0,0,0]`, bei Opus `t4cc28013f45b`, `|Aut|=419 904`): `GF(9)`-linear, `0` Kandidaten.
  - `t4c1` (`m_3 = [54,9,9,0,0,0]`, bei Opus `t4c67d405aab9`, `|Aut|=314 928`): `GF(9)`-linear, `0` Kandidaten *(s. K4)*.
  - `t4c2` (`m_3 = [72,0,0,0,0,0]`, bei Opus `t4c0cc8a0c61c`, `|Aut|=419 904`): `GF(9)`-linear, `52 488` Kandidaten (`dlx=1`, `parts=1` → `t5c0`).
  - `t4c3` (`m_3 = [0,72,0,0,0,0]`, bei Opus `t4ce68ea12511`, `|Aut|=17 635 968`): `GF(9)`-linear, `0` Kandidaten.
  - `t4c4` (`m_3 = [0,0,72,0,0,0]`, bei Opus `t4cf1c48b3667`, `|Aut|=1 679 616`): `GF(9)`-linear, `104 976` Kandidaten (`dlx=104 977`, `unions=2`, beide `parts=1` → `t5c1`).
  - `t4c5` (`m_3 = [0,0,0,0,0,72]`, bei Opus `t4cee4ce6bf15`, `|Aut|=93 312`): **nicht `GF(3)`-additiv**, `52 488` Kandidaten (`dlx=1`, `parts=1` → `t5c2`).

- **Stufe 5, `(9, 9⁵, 5)_9` (3 Klassen):**
  - `t5c0` (`m_4 = [0,0,81,0,0,0]`, `GF(9)`-linear): **`0` Kandidaten**.
  - `t5c1` (`m_4 = [0,0,0,0,81,0]`, `GF(9)`-linear): **`472 392` Kandidaten** (`dlx=1, 1,34 s`; `edges=208 324 872`, `color_nodes=15`, `parts=1, 74,51 s` → `t6c0`).
  - `t5c2` (aus `t4c5`, **nicht `GF(3)`-additiv**): **`0` Kandidaten**.

- **Stufe 6, `(10, 9⁶, 5)_9` (1 Klasse `t6c0` = `PRS(10, 6)_9`):**
  - `OA(531 441; 6, 10, 9)` in C verifiziert.
  - Direkter Äquivalenznachweis in `check_t7_gemini.py`: auf allen `531 441` Wörtern exakt `F_3`-additiv; erzeugte `End_{F_3}`-Unteralgebra der Prüfabbildungen `M_{i,j} = f_{0,j}⁻¹ ∘ f_{i,j}` kommutativ, Größe `9`, alle `8` von `0` verschiedenen Elemente invertierbar → exakt `GF(9)`-linear `[10, 6, 5]_9`. Mit der Eindeutigkeit der `10`-Bögen in `PG(3, 9)` (`arcs_gemini`) folgt **`t6c0 ≅ PRS(10, 6)_9 = Dual(NRC [10, 4, 7]_9)`**.
  - Unabhängiger `GF(9)`-Syndromtest: alle `210` `4×4`-Minoren von `H` haben Rang `4`; **`6 561 / 6 561`** Syndrome mit Gewicht `≤ 3` erreichbar (`0` unerreichbar). Positivkontrolle `PRS(9, 5)_9`: `8` unerreichbare Syndrome (`8 × 9⁵ = 472 392`).

- **Stufe 7, `(11, 9⁷, 5)_9` (`0` Klassen):**
  - `run_s3_s7_fast`: `t6c0` hat **`0` Kandidaten** (`4 849 399` Knoten, `8,58 s`).
  - **Unabhängiges Zweitprogramm `indep_final7_gemini.c`** (Meet-in-the-Middle `[9]^5 × [9]^5`, ohne `forb_sym`-Tabellen):
    - Positivkontrolle `t5c1.txt`: **`472 392`** (erwartet `472 392`, `3,20 s`) → **BESTANDEN**.
    - Endschritt `t6c0.txt`: **`0`** (erwartet `0`, `44,53 s`) → **BESTANDEN**.

#### A.5 Nichtlinearität und Nicht-`GF(3)`-Additivität der Nebenbefunde

In jedem `GF(3)`-additiven MDS-Code liefert jede `(t−2)`-fache Verkürzung auf `6` Koordinaten ein Translationsnetz über `F_3⁴`; jedes enthaltene `9×9`-lateinische Quadrat ist isotop zur Additionstabelle von `ℤ_3²` und besitzt daher exakt **`0` `2×2`-Interkalate** und **`36` `3×3`-Unterquadrate**.

| Klasse | Parameter | `2×2`-Interkalate (Histogramm) | `3×3`-Unterquadrate | `GF(3)`-additiv? | `GF(9)`-linear? |
|---|---|---|---|---|---|
| `t3c0, t3c1, t3c2` | `(7, 9³, 5)_9` | `[(0, 1260)]` | `[(36, 1260)]` | ja | **ja** (`|subalg|=9`, kommutativ) |
| **`t3c3`** (`\|Aut\|=34 992`) | `(7, 9³, 5)_9` | `[(0, 1260)]` | `[(36, 1260)]` | **ja** (alle 729 Wörter) | **nein** (`|subalg|=81`, `28/36` Paare `S(i,j)` nicht kommutativ) |
| **`t3c4`** (`\|Aut\|=1 944`) | `(7, 9³, 5)_9` | `[(0, 648), (72, 612)]` | `[(0, 612), (36, 648)]` | **nein** (`612/1260` keine `ℤ_3²`-Loops) | **nein** |
| **`t3c5`** (`\|Aut\|=2 592`) | `(7, 9³, 5)_9` | `[(0, 612), (72, 648)]` | `[(0, 648), (36, 612)]` | **nein** (`648/1260` keine `ℤ_3²`-Loops) | **nein** |
| `t4c0..t4c4` | `(8, 9⁴, 5)_9` | `[(0, 280)]` | `[(36, 280)]` | ja | **ja** (`|subalg|=9`, kommutativ) |
| **`t4c5`** (`\|Aut\|=93 312`) | `(8, 9⁴, 5)_9` | `[(0, 129), (72, 151)]` | `[(0, 151), (36, 129)]` | **nein** (`non-Z3^2`) | **nein** |
| `t5c0, t5c1` | `(9, 9⁵, 5)_9` | `[(0, 840)]` | `[(36, 840)]` | ja | **ja** (`|subalg|=9`, kommutativ) |
| **`t5c2`** (`\|Aut\|=7 558 272`) | `(9, 9⁵, 5)_9` | `[(0, 816), (72, 864)]` | `[(0, 864), (36, 816)]` | **nein** (`non-Z3^2`) | **nein** |

Expliziter Nicht-Kommutativitätszeuge für `t3c3`: Die unter beliebigen `F_3`-linearen Symbol-Bijektionen bis auf gemeinsame Konjugation durch `g₃` invarianten Abbildungen `S(i, j) = f_{0,3} ∘ f_{0,j}⁻¹ ∘ f_{i,j} ∘ f_{i,3}⁻¹ ∈ GL(2, 3)` liefern `S(1, 4) = ((2, 2), (2, 0))` und `S(1, 5) = ((2, 1), (1, 0))` mit `S(1, 4)·S(1, 5) ≠ S(1, 5)·S(1, 4)`. Insgesamt kommutieren `28 / 36` Paare nicht.

---

### Dokumentation Teil B: Gegenlese von Nr. 326 und Nr. 327

#### B.1 Lemma 1 (Nr. 326)

- **Beweisprüfung (`R4_APLUS_HEBEN_OPUS.md` §1, Zeilen 44–48):** Dicht. Da zwei Kreise einer Laguerre-Ebene an höchstens zwei Stellen übereinstimmen, trifft jedes 4-Tupel `τ` auf einer festen 4-Menge `S` höchstens einen Kreis von `O'`. Die Zerlegung `O' = O'' ⊔ R` (`|O''| = q³ − r`, `|R| = r`) liefert für `τ ∈ O''_S` höchstens `A_S(τ) − 1` äußere Zeilen und für `τ ∈ R_S` höchstens `A_S(τ) = (A_S(τ) − 1) + 1` äußere Zeilen. Summiert über alle `τ` ergibt das `∑_{w ∉ O''} [w_S ∈ O'_S] ≤ d + r`, summiert über alle `C(q+1, 4)` Vierermengen `∑_{w ∉ O''} m(w) ≤ C(q+1, 4)(d + r)`. Mit `m(w) ≥ μ` für `w ∉ O'` und `m(w) = C(q+1, 4) ≥ μ` für `w ∈ O'` folgt `μ(q⁴ − q³ + d + r) ≤ C(q+1, 4)(d + r)`. `□`
- **Eigene Rechnung (`check_mu_gemini.c`):** `GF(9) = F_3[w]/(w² + w + 2)`, Informationsmengen `{0,1,3}` (`q=3`) bzw. `{1,4,q}` (`q=5,7,9`), Dualformel plus direkter Kreis-Kreuzcheck `m(w) = ∑_c C(a_c(w), 4)` (`circle_check=OK` für alle `q`):

| `q` | `C(q+1,4)` | Nebenklassen | `μ(q)` | Kleinste Histogramm-Werte `m (Anzahl)` | `d_lb (r = 0)` |
|---:|---:|---:|---:|---|---:|
| 3 | 1 | 3 | `0` | `0 (2), 1 (1)` | `0` (`N ≥ 81`) |
| 5 | 15 | 125 | **`2`** | `2 (60), 3 (40), 5 (24), 15 (1)` | **`77`** (`N ≥ 702`) |
| 7 | 70 | 16 807 | **`5`** | `5 (504), 7 (2016), 8 (2184), 9 (1932), 10 (5418), 70 (1)` | **`159`** (`N ≥ 2560`) |
| 9 | 210 | 4 782 969 | **`9`** | `9 (640), 12 (80), 14 (11520), 15 (30720), 16 (51840), 210 (1)` | **`262`** (`N ≥ 6823`) |

Alle Werte stimmen mit Opus exakt überein.

#### B.2 Satz B und Gegenspieler-Rechnung (Nr. 327)

- **Beweisprüfung (`R4_APLUS_HEBEN_OPUS.md` §2.1, Zeilen 56–66):**
  1. `|W| = q²` ⇒ `W|_{P'}` ist ein `OA(q²; 2, q, q)` ⇒ `𝔄_W` affine Ebene der Ordnung `q`. Bei Desarguesschheit (immer für `q = 5, 7`, s. K3) sind die Graphen genau alle `y = mx + k`.
  2. Gute Zeilen der Familien `1` und `2` (Zeilen mit `a` in Spalte 1 und `≠ b` in Spalte 2 bzw. umgekehrt) treffen jede Gerade von `W` an höchstens `2` Punkten, bilden also mit `V` einen `(q+1)`-Bogen in `PG(2, q)`; nach Segre (1955, ungerades `q ≥ 5`) ist das ein Kegelschnitt durch `V` mit Tangente `ℓ_∞`, also eine Parabel `ux² + vx + w` (`u ≠ 0`).
  3. Auf jeder festen 4-Menge `S ⊆ P'` (existiert wegen `q ≥ 5`) erzeugen `W ∪ Good₁ ∪ Good₂` ausschließlich quadratische 4-Tupel (höchstens `q³`). Die drei Mengen `W`, `Good₁`, `Good₂` sind paarweise disjunkt (unterscheiden sich auf Spalten 1 und 2). Die übrigen `q⁴ − q³` Tupel auf `S` brauchen weitere Zeilen, also `N ≥ q² + |Good₁| + |Good₂| + q⁴ − q³`, und mit `|Good_i| = |Fam_i| − |Bad_i|` und `|Fam₁| = q³ + e_a − q²`, `|Fam₂| = q³ + e'_b − q²` folgt `d ≥ (q−1)q² + e_a + e'_b − |Bad₁| − |Bad₂|`.
  4. **Bad-Mengen:** Jede Zeile `c ∈ Bad₁` stimmt mit einem `w ∈ W` auf einer 3-Menge `T ⊆ P'` überein. Da `W` auf `T` paarweise verschiedene Tripel besitzt, trägt jedes Paar `(T, w_T)` in `G_a` (ein `CA(q³ + e_a; 3, q+1, q)`) bereits eine Zeile aus `W`; die zugeordneten Zeilen aus `Bad₁` liefern daher auf `T` Überschuss über `q³`, insgesamt höchstens `e_a` je `T`. Summiert über `C(q, 3)` Tripel folgt `|Bad₁| ≤ C(q, 3)·e_a`, analog `|Bad₂| ≤ C(q, 3)·e'_b`. Einsetzen ergibt `d ≥ (q−1)q² − (C(q, 3) − 1)(e_a + e'_b)`. `□`
- **Gegenspieler-Reduktion (§2.2):** Dicht (mit Präzisierung K2: `∑ r_a = ∑ c_b = d − |H|`).
- **Eigene Rechnung (`check_satz_b_gemini.py`, `2,31 s`):** Verlustfreie exakte Charakterisierung, inkl. Kreuzcheck gegen naive `O(|P|²)`-Aufzählung für `q = 5, d = 0..22` (BESTANDEN):

| `q` | `(q−1)q²` | `C(q,3)−1` | `d = 0..d_min−1` | `d_min` | Schranke | Zeuge `(e, f, E)` |
|---:|---:|---:|---|---:|---|---|
| 5 | 100 | 9 | `0..20`: alle `False` | **`21`** | **`CAN(4, 7, 5) ≥ 646`** | `e = f = (6,6,3,3,3)`, `E = diag(6,6) ⊕ J_{3×3}` |
| 7 | 294 | 34 | `0..27`: alle `False` | **`28`** | **`CAN(4, 9, 7) ≥ 2429`** | `e = f = (4,…,4)`, `E = 4·I_7` |
| 9 | 648 | 83 | `0..35`: alle `False` | **`36`** | **`CAN(4, 11, 9) ≥ 6597`** *(bedingt, K1)* | `e = f = (4,…,4)`, `E = 4·I_9` |

---

## Teil 2 – Was sich ergibt

1. **Nichtlineare MDS-Vermutung für `q = 9`:** Nach unserer Bestätigung von Nr. 330 hängt der Gesamtsatz für `q = 9` (`2 ≤ t ≤ 8`, Länge `11`) nur noch an der externen Vollständigkeit der EW-Listen (`maxMOLS9.4.txt`, `maxMOLS9.5.txt`), der Literaturwache für `t = 7` sowie den Vorbehalten zu `t = 4, 5, 6` (Nachträge 134/135).
2. **Einordnung der nichtlinearen Nebenbefunde:** `t3c3` liefert einen expliziten `GF(3)`-additiven, nicht `GF(9)`-linearen `(7, 9³, 5)_9`-Code (`|Aut| = 34 992`), während `t3c4`, `t3c5`, `t4c5` und `t5c2` nicht `GF(3)`-additiv sind; es wäre naheliegend, in der Literaturwache gezielt nach diesen fünf Klassen zu suchen.
3. **Unbedingtes `q = 9` in Satz B:** Die `q = 9`-Schranke `6597` ließe sich ohne `c₀(9)` unbedingt machen, falls eine Oval- bzw. 4-Tupel-Zählung in den drei nicht-desarguesschen Ebenen der Ordnung 9 (Hall, dual Hall, Hughes) die Parabel-Bilanz aus §2.1 ersetzt oder verschärft.
