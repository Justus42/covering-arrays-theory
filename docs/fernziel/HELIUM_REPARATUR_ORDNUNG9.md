Außerhalb der Stufen, ungeprüft, kein Status.

# Helium: Reparatur des `(S)`-Prüfers und lokale Reinheit in den Ebenen der Ordnung 9

Datum: 25.12.2026  
Branch: `helium/reparatur-ordnung9` (von `main` @ `f89c475`)  
Hardware: 4 vCPU (`Intel(R) Xeon(R) CPU @ 2.00GHz`), Ubuntu 24.04, `gcc 13.3.0`, Python `3.12`.  
Verifiers: `sha256sum -c verifiers/SHA256SUMS` 3/3 OK; `git diff main -- verifiers/` leer.

*(Ausdrückliche Vorgabe: keine sonstigen bestehenden Dateien verändert — insbesondere nicht `STATUS.md`, `docs/RUN_LOG.md`, `docs/ANSAETZE.md` oder `docs/THEOREMS.md`.)*

---

## Teil A – Reparatur von `scripts/fernziel/helium_rechnungen/` (Nachtrag 260)

### 1. Befunde und Änderungen

Bei der Prüfung gegen Nachtrag 260 (`docs/fernziel/R3_TQ_ABNAHME_2_CLAUDE.md`) zeigten sich vier konkrete Mängel, die in [`scripts/fernziel/helium_rechnungen/`](../../scripts/fernziel/helium_rechnungen/) behoben wurden:

1. **Fehlender Fall `lam=<k>` in [`sat_s_sym.py`](../../scripts/fernziel/helium_rechnungen/sat_s_sym.py):**
   - Ergänzt wurde der Zweig `elif fall.startswith('lam='):` mit Prüfung `n == 1`, `p >= 5`, `lam = int(...) % p`, `lam not in (0, 1, p - 1)` und den Unit-Klauseln `[F(1, 1)], [F(lam, 1)]`.
   - **Begründung der Fallzerlegung (exakt für Primzahlen `p = q ≥ 5`):**  
     Nach Translation liegt das eindeutige Singleton (Koelsch–Polujan, Prop. 6.1) bei `0` mit `f(0) = 0`, `f^{-1}(0) = {0}`. Nach Lemma 0 ist „nicht punktsymmetrisch“ äquivalent zu „nicht gerade“, also existiert ein ungeordnetes Paar `{x, y}` mit `f(x) = f(y) ≠ 0`, `x ≠ y`, `y ≠ -x` (`x, y ∈ F_p*`). Schreiben wir `y = λ x` mit `λ ∈ F_p* \ {1, -1}`, so normiert `(A, B) ∈ GL(1, p) × GL(1, p) = F_p* × F_p*` (`f ↦ A ∘ f ∘ B^{-1}`) das Paar durch `B = x^{-1}`, `A = f(x)^{-1}` auf `{1, λ}` mit `f(1) = f(λ) = 1`. Das Vertauschen der Rollen von `x` und `y` identifiziert `λ` mit `λ^{-1}` (während `{1, -λ}` im Allgemeinen **nicht** äquivalent ist). Da `λ^2 ≡ 1 (mod p)` nur `±1` löst, zerfällt `F_p* \ {1, -1}` in genau `(p - 3)/2` Bahnen `{λ, λ^{-1}}`:
     - `p = 5`: `{2, 3}` → **`lam=2`** (1 Fall; durch das Kollinear-Ausschlusslemma ohnehin zusätzlich eliminiert).
     - `p = 7`: `{2, 4}, {3, 5}` → **`lam=2, 3`** (2 Fälle).
     - `p = 11`: `{2, 6}, {3, 4}, {5, 9}, {7, 8}` → **`lam=2, 3, 5, 7`** (4 Fälle).
     - `p = 13`: `{2, 7}, {3, 9}, {4, 10}, {5, 8}, {6, 11}` → **`lam=2, 3, 4, 5, 6`** (5 Fälle).
   - **Abgleich gegen die archivierten DRAT-Zertifikate:** Alle 13 bereits im Repo liegenden Dateien in `drat/q5_q13/*.drat.gz` werden durch die von `sat_s_sym.py` erzeugten CNFs exakt mit `VERIFIED (miss=0)` bestätigt; alle Klausel-, RUP- und Löschzahlen stimmen exakt mit `HELIUM_RECHNUNGEN_W_S_ST.md` §2.2 überein.
2. **Fehlender `.cnf`-Export in [`sat_s_sym.py`](../../scripts/fernziel/helium_rechnungen/sat_s_sym.py):**
   - `run_all.sh` ruft in Teil 2a `"$WORK/drat_check" "${f%.drat}.cnf" "$f"` auf, `sat_s_sym.py` schrieb die `.cnf`-Datei bisher nicht (anders als `sat_s_q25_3line.py`, `sat_s_q27_img.py` und `schicht_q4_c2_m7.py`). Der `.cnf`-Export (inkl. `os.makedirs`) wurde nachgerüstet.
3. **Umbenennung des Schalters `LANG` → `HELIUM_729` in [`run_all.sh`](../../scripts/fernziel/helium_rechnungen/run_all.sh):**
   - Ersetzt Kollision mit der Locale-Umgebungsvariable `LANG` (Kommentar und Abfrage `${HELIUM_729:-0}`).
4. **Entfernen der `networkx`-Abhängigkeit in Teil 3 ([`schicht_q4_c2_m7.py`](../../scripts/fernziel/helium_rechnungen/schicht_q4_c2_m7.py), [`schicht_q4_c2_m7_indep.py`](../../scripts/fernziel/helium_rechnungen/schicht_q4_c2_m7_indep.py)):**
   - Beide Skripte nutzten `networkx` ausschließlich für `max_weight_matching` auf einem 18-Knoten-Graphen (nach `SAT` in `check_m6` bzw. im SAT-Fall der Gegenkodierung). Damit `./run_all.sh` in einer frischen Umgebung mit ausschließlich `pip install python-sat numpy` durchläuft, wurde dies durch eine exakte reine Python-Bitmasken-DP ersetzt (Kommentar in `run_all.sh` entsprechend angepasst).
5. **`SHA256SUMS` aktualisiert:** Alle 29 Einträge geprüft (`sha256sum -c SHA256SUMS` OK).

### 2. Reproduktionslauf in frischer Umgebung

Umgebung: `python3 -m venv /tmp/helium_venv && /tmp/helium_venv/bin/pip install python-sat numpy` (`python-sat 1.9.dev27`, `numpy 2.5.5`, kein `networkx`).  
Befehl: `PATH="/tmp/helium_venv/bin:$PATH" WORKDIR=/tmp/helium_work_fresh ./run_all.sh`  
Ergebnis: **Exit-Code 0**, **Laufzeit `514.73 s` (8 min 34,73 s)**.
- Teil 1 (schnelle Tafeln): **16/16** `Satz W: gilt`, `Fehler 0` (Schalter `HELIUM_729` nicht gesetzt).
- Teil 2a (`q = 5, 7, 9, 11, 13`): **13/13** `UNSAT`, `drat_check`: **13/13** `VERIFIED (miss=0, RAT=0)`.
  - `q5_lam2`: 535 Klauseln, `added=85`, `deleted=16` (`0.00 s`)
  - `q7_lam2`: 1869 Klauseln, `added=189`, `deleted=36` (`0.00 s`)
  - `q7_lam3`: 1869 Klauseln, `added=284`, `deleted=36` (`0.00 s`)
  - `q9_unabh_indep`: 4716 Klauseln, `added=559`, `deleted=64` (`0.01 s`)
  - `q11_lam2`: 9913 Klauseln, `added=533`, `deleted=114` (`0.01 s`)
  - `q11_lam3`: 9913 Klauseln, `added=845`, `deleted=137` (`0.02 s`)
  - `q11_lam5`: 9913 Klauseln, `added=573`, `deleted=115` (`0.01 s`)
  - `q11_lam7`: 9913 Klauseln, `added=1197`, `deleted=134` (`0.02 s`)
  - `q13_lam2`: 18495 Klauseln, `added=3030`, `deleted=8013` (`0.10 s`)
  - `q13_lam3`: 18495 Klauseln, `added=4456`, `deleted=16297` (`0.12 s`)
  - `q13_lam4`: 18495 Klauseln, `added=3489`, `deleted=7529` (`0.11 s`)
  - `q13_lam5`: 18495 Klauseln, `added=3510`, `deleted=7811` (`0.08 s`)
  - `q13_lam6`: 18495 Klauseln, `added=4358`, `deleted=10348` (`0.10 s`)
- Teil 2b (`q = 25`): Kontrolle + **6/6** `UNSAT`, **6/6** `VERIFIED (miss=0, RAT=0)` (`INDEP_Q25` / `Q27_FULL` nicht gesetzt).
- Teil 3 (`q = 4, c = 2`): `check_m6` `SAT [3.59 s] verify: layer=True M=6`; **4/4** `UNSAT` (`A1, A2, B1, B2`), **4/4** `VERIFIED (miss=0, RAT=0)`; unabhängige `xor_even`-Gegenkodierung **4/4** `UNSAT`.
- Gesamt: **23/23** `VERIFIED (miss=0)`.

---

## Teil B – Lokale Reinheit in den Ebenen der Ordnung 9

Skripte: [`scripts/fernziel/helium_ordnung9/`](../../scripts/fernziel/helium_ordnung9/) (`ebenen9.py`, `bueschel.c`, `check_indep.py`, `run_all.sh`, `output.txt`, `laufzeit.txt`, `SHA256SUMS` 6/6 OK).  
Laufzeit `./run_all.sh`: **`14.69 s`**, `Fehler=0`.

### 1. Ebenendaten, Kollineationsgruppen und Lagenbahnen

Konstruktion (nur Standardbibliothek, eigene Datei `ebenen9.py`, konsistent mit `staerke5_r_pn/ebenen.py` zu Nr. 374): alle Projektivebenen-Axiome geprüft, Desargues-Stichprobe (1000 Tripel, Seed 42), volle Kollineationsgruppenordnung per deterministischem Schreier–Sims mit vollständiger Abschlussprüfung bestätigt:

| Ebene | `n` | `q` | Desargues-Verletzungen | `\|Aut\|` (Schreier–Sims) | Punktbahnen | Geradenbahnen | Lagenbahnen (Summe) |
| :--- | ---: | ---: | ---: | ---: | :--- | :--- | ---: |
| `pg5` *(Positivkontrolle)* | 31 | 5 | `0/1000` | `PΓL(3,5)` | `[31]` | `[31]` | 1 (465) |
| `pg9` *(Negativkontrolle)* | 91 | 9 | `0/1000` | `PΓL(3,9)` | `[91]` | `[91]` | 1 (4095) |
| `hall9` | 91 | 9 | `595/1000` | **`311.040`** (`2^8·3^5·5`, Pierce 1964) | `[10, 81]` | `[1, 90]` | **4** (4095) |
| `hall9d` | 91 | 9 | `605/1000` | **`311.040`** | `[1, 90]` | `[10, 81]` | **4** (4095) |
| `hughes9` | 91 | 9 | `608/1000` | **`33.696`** (`\|PGL(3,3)\|·\|Aut(N_9)\| = 5616·6`) | `[13, 78]` | `[13, 78]` | **6** (4095) |

*(Gegenüber `staerke5_ohne_e/bahnen.py` wurden in `hall9`/`hall9d` die Pierce-Kollineation `j: (x,y) ↦ (x+y, -x+y)` und alle 6 Automorphismen von `N_9` ergänzt, sodass die minimale Bahnenzerlegung `4+4+6` unter den vollen Gruppen erreicht wird.)*

### 2. Definition und Prüfverfahren

Wie in `STAERKE5_R_PG_NEON.md` §4 und `mixed.py`, jedoch ohne Segre-Annahme (da nicht-desarguessch):
- Jeder Bogen der Form (`q - 1` sichtbare Punkte, je einer auf jeder sichtbaren Geraden, keine drei kollinear) wird direkt an der Inzidenztafel `J` geprüft und über seine Ergänzungspunkte auf `a \ {V}` und `b \ {V}` klassifiziert in `a` (`ext_a > 0, ext_b = 0`), `b` (`ext_a = 0, ext_b > 0`), `ab` (`ext_a > 0, ext_b > 0`) oder `n` (vollständiger `q`-Bogen, `ext_a = ext_b = 0`). In allen untersuchten Ebenen trat überall `max_ext_a ≤ 1`, `max_ext_b ≤ 1` und **`ab = 0`** auf.
- Ein `q`-Büschel durch einen sichtbaren Punkt `u` ist eine `q`-Menge von Bögen der Form durch `u`, die die übrigen `(q - 2)·q` sichtbaren Punkte exakt partitioniert (exakte Überdeckung mit `uint64_t`-Bitmasken und Algorithmus X / MRV in `bueschel.c`, da `7·9 = 63 ≤ 64`; in jedem Vertreter wurden **alle 72** sichtbaren Punkte geprüft).
- **Unabhängige Gegenprüfung (`check_indep.py`):** reine Python-Cliquensuche (ohne Algorithmus X) auf `pg5` `(u=1)` und `hall9 (81, {0, 1})` `(u=90)` sowie exakter Abgleich der Gesamtbogen- und Vollständig-Zahlen gegen Nr. 374 (`hall9`: `1.574.640 / 699.840`, `hall9d`: `1.574.640 / 699.840`, `hughes9`: `707.616 / 454.896`, `pg9`: `5.307.120 / 0`, `pg5`: `93.000 / 0` — alle exakt).
- **Positivkontrolle des Fortsetzungstests:** Ein temporärer Testlauf von `check_extends_to_layer` auf reinen `5`-Büscheln in `pg5` lieferte `2/2` fortsetzbar für `(a:5, b:0)` und `2/2` für `(a:0, b:5)`, sowie `0/2` für `(a:3, b:2)` und `(a:2, b:3)`.

### 3. Ergebnisse je Ebene und Lage (alle 72 sichtbaren Punkte je Vertreter)

| Ebene | Vertreter `(V, {a, b})` | Bahnlänge | Bögen `(a, b, ab, n)` | Punkte mit Büschel / gemischt | `q`-Büschel ges. | reine Büschel | **gemischte Büschel** | Typverteilung `(a, b)` | fortsetzbar zur Schicht |
| :--- | :--- | ---: | :--- | ---: | ---: | ---: | ---: | :--- | :--- |
| `pg5` *(K.)* | `(30, {25, 30})` | 465 | `200 (100, 100, 0, 0)` | 20 / 20 (von 20) | 960 | 160 (`(5,0):80, (0,5):80`) | **800** | `(3,2):400, (2,3):400` | `0` (100 geprüft) |
| `pg9` *(K.)* | `(90, {81, 90})` | 4095 | `1296 (648, 648, 0, 0)` | 72 / 0 (von 72) | 1152 | 1152 (`(9,0):576, (0,9):576`) | **0** | — | — |
| `hall9` | `(0, {0, 9})` | 3240 | `384 (96, 96, 0, 192)` | 0 / 0 | 0 | 0 | **0** | — | — |
| `hall9` | `(0, {0, 81})` | 405 | `192 (96, 96, 0, 0)` | 0 / 0 | 0 | 0 | **0** | — | — |
| **`hall9`** | **`(81, {0, 1})`** | **360** | **`432 (216, 216, 0, 0)`** | **1 / 1** (nur `u = 90`) | **336** | 48 (`(9,0):24, (0,9):24`) | **288** | **`(6,3):144, (3,6):144`** | **`0` (288/288 geprüft)** |
| `hall9` | `(81, {0, 90})` | 90 | `1080 (0, 216, 0, 864)` | 0 / 0 | 0 | 0 | **0** | — | — |
| `hall9d` | `(0, {0, 1})` | 3240 | `384 (96, 96, 0, 192)` | 0 / 0 | 0 | 0 | **0** | — | — |
| `hall9d` | `(0, {0, 81})` | 810 | `408 (216, 96, 0, 96)` | 0 / 0 | 0 | 0 | **0** | — | — |
| `hall9d` | `(90, {81, 82})` | 40 | `0 (0, 0, 0, 0)` | 0 / 0 | 0 | 0 | **0** | — | — |
| `hall9d` | `(90, {81, 90})` | 5 | `0 (0, 0, 0, 0)` | 0 / 0 | 0 | 0 | **0** | — | — |
| `hughes9` | `(0, {0, 1})` | 78 | `324 (54, 54, 0, 216)` | 0 / 0 | 0 | 0 | **0** | — | — |
| `hughes9` | `(0, {0, 4})` | 312 | `270 (0, 54, 0, 216)` | 0 / 0 | 0 | 0 | **0** | — | — |
| `hughes9` | `(0, {4, 5})` | 78 | `0 (0, 0, 0, 0)` | 0 / 0 | 0 | 0 | **0** | — | — |
| `hughes9` | `(0, {4, 7})` | 117 | `0 (0, 0, 0, 0)` | 0 / 0 | 0 | 0 | **0** | — | — |
| `hughes9` | `(4, {0, 37})` | 702 | `84 (36, 0, 0, 48)` | 0 / 0 | 0 | 0 | **0** | — | — |
| `hughes9` | `(4, {37, 38})` | 2808 | `192 (36, 36, 0, 120)` | 0 / 0 | 0 | 0 | **0** | — | — |

### 4. Fazit und Zeuge in `Hall(9)`

- **Strenge lokale Reinheit gilt** in **allen 4095 Lagen** von `Hall(9)^d` und `Hughes(9)` sowie in **3735 von 4095 Lagen** von `Hall(9)` (dort existieren überhaupt keine 9-Büschel, weder reine noch gemischte).
- **Strenge lokale Reinheit gilt *nicht*** in den **360 Lagen** der Bahn `(81, {0, 1})` von **`Hall(9)`** (`V ∈ ℓ_∞`, weder `a` noch `b` ist `ℓ_∞`):
  - Die `Aut(Hall(9))`-Gruppe wirkt imprimitiv auf `ℓ_∞` mit dem Blocksystem aus 5 Paaren `{(81,90), (82,83), (84,87), (85,89), (86,88)}`.
  - **Alle 432 Bögen der Form** dieser Lage gehen durch den eindeutigen Partnerpunkt **`u = 90 ∈ ℓ_∞`** (`432/432`; die übrigen 8 Punkte `82..89` auf `ℓ_∞` tragen `0` Bögen).
  - Am Punkt `u = 90` existieren exakt **336** `9`-Büschel: `24` rein-`a` `(9,0)`, `144` gemischt `(6,3)`, `144` gemischt `(3,6)` und `24` rein-`b` `(0,9)` — also **288 gemischte 9-Büschel** je Lage dieser Bahn (allesamt streng `(a,b)`-gemischt, ohne vollständige Bögen).
  - **Keines** der 288 gemischten Büschel setzt sich zu einer Schicht fort (`0/288` direkt geprüft; bereits kein einziger der übrigen 423 Bögen ist mit dem untenstehenden Zeugen verträglich, und wegen `0` Bögen auf `ℓ_∞ \ {81, 90}` kann in dieser Lage überhaupt keine Schicht existieren — konsistent mit Nr. 374).

**Zeuge (`hall9`, Lage `V = 81, a = 0, b = 1`, Punkt `u = 90`, Typ `(a:6, b:3)`):**
```text
[b ext_b=1(12)] 18 28 38 52 59 71 76 90
[a ext_a=1( 4)] 19 27 44 48 56 69 77 90
[a ext_a=1( 3)] 22 29 36 51 55 70 80 90
[a ext_a=1( 1)] 20 33 43 49 62 68 75 90
[a ext_a=1( 6)] 21 32 37 53 58 65 79 90
[b ext_b=1(17)] 23 30 40 45 61 64 78 90
[b ext_b=1(10)] 25 35 42 50 54 66 74 90
[a ext_a=1( 8)] 24 31 41 47 57 63 73 90
[a ext_a=1( 2)] 26 34 39 46 60 67 72 90
```

*(Belegart: vollständige Rechnung mit zwei unabhängigen Implementierungen — `bueschel.c` / Algorithmus X und `check_indep.py` / Cliquensuche — plus exakter Abgleich der Gesamtbogenzahlen gegen Nr. 374 und `pg5`/`pg9` gegen `mixed.py`. Keine Fremdgegenlese.)*

---

## Reproduktion

```bash
# Teil A (frische Umgebung ohne networkx)
python3 -m venv /tmp/hv && /tmp/hv/bin/pip install python-sat numpy
PATH="/tmp/hv/bin:$PATH" WORKDIR=/tmp/hw ./scripts/fernziel/helium_rechnungen/run_all.sh
(cd scripts/fernziel/helium_rechnungen && sha256sum -c SHA256SUMS)

# Teil B (nur gcc + python3 stdlib, ~15 s)
./scripts/fernziel/helium_ordnung9/run_all.sh
(cd scripts/fernziel/helium_ordnung9 && sha256sum -c SHA256SUMS)
```

---

## HANDOVER

```text
branch: helium/reparatur-ordnung9
base: main @ f89c475
target: Teil A Reparatur sat_s_sym.py/run_all.sh; Teil B lokale Reinheit Ordnung 9
files: 8 neu (helium_ordnung9/* [7], HELIUM_REPARATUR_ORDNUNG9.md [1]) / 5 geaendert (helium_rechnungen/{sat_s_sym.py,run_all.sh,schicht_q4_c2_m7.py,schicht_q4_c2_m7_indep.py,SHA256SUMS}) / geschuetzte Pfade: leer
gate_status: verifiers SHA256 3/3 OK; git diff main -- verifiers/ leer; Teil A 23/23 DRAT VERIFIED; Teil B 0 Fehler, SHA256 6/6 OK
deviations: keine (Teil A ohne HELIUM_729/Q27_FULL/INDEP_Q25; Laufzeit Teil A 514.73s, Teil B 14.69s; STATUS/RUN_LOG/THEOREMS absichtlich unveraendert)
unverified: Fremdgegenlese offen; globale Nicht-Fortsetzbarkeit in hall9/hall9d/hughes9 via Nr. 374 + direkter 0/288-Test am Zeugenorbit
repro: ./scripts/fernziel/helium_rechnungen/run_all.sh (514.73s); ./scripts/fernziel/helium_ordnung9/run_all.sh (14.69s)
decision_question: Fremdgegenlese beider Teile; ggf. Aufnahme von Hall(9) (81,{0,1}) als Gegenbeispiel zu streng lokaler Reinheit bei q=9
```
