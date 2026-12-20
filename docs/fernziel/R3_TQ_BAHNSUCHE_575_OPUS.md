# BAHNSUCHE-575 (Opus): Obergrenzen-Suche für `CAN(5,7,5)` mit Spaltenbahnen

> **Ergebnis.**
> - **Kein Array unter 4250 und keines unter 4375.** Das kleinste gefundene und geprüfte Array ist `CA(4550; 5, 7, 5)`: 181 Bahnen der Größe 25 und 5 Bahnen der Größe 5 unter `Z_5 × Z_5` (zyklische Verschiebung der Spalten 0–4, Symboltranslation auf den Spalten 0–4). Das liegt **300 über der Tabelle (4250)** und 175 über dem Katalogwert von Ji–Li–Yin (4375). Es zählt nur als **Methodenstand**.
> - **Kontrolle `(4,6,4)`:** bestes Array `CA(380; 4, 6, 4)` unter `Z_4` (Spalten 0–3 zyklisch, 4 und 5 fest), 52 über dem Projektwert 328 und 40 über dem Katalogwert 340. Die Kontrolle zeigt, dass der Code korrekte Arrays liefert. Sie zeigt auch, dass diese Suche schon im kleinen Fall deutlich über den bekannten Werten bleibt.
> - Beide Arrays bestehen den eigenen Prüfer `pruef.py`, `ca_verify` aus ca-tools (`9f3b767`) sowie `verifiers/ca_verify` und `verify_independent.py`. Jede Negativkontrolle gibt Exit 1.
> - **Belegart:** Heuristische Suche erfolglos, Zielwert nicht erreicht. Ursache: Das Simulated Annealing stagniert in allen Gruppenvarianten bei 50–80 offenen Tupelklassen (Bahnmaß), sobald `N ≤ 4400`. Das ist keine Nichtexistenzaussage, auch nicht für die Gruppe.
> - Nichts eingereicht, keine Meldung nach außen. `docs/THEOREMS.md`, `docs/RUN_LOG.md` und `STATUS.md` sind nicht geändert (Auftrag); die Kurzzeile für das Laufprotokoll steht in §7.

- **Datum / Phase:** 20.12.2026, Fernziel (Obergrenze `(5,7,5)`). Ausführung: Claude Code (Cloud), eine Sitzung, Basis `main @ cdc9331`.
- **Lauf-ID:** `BAHNSUCHE-575-OPUS`. **Zielzelle:** `CA(N; 5, 7, 5)`, Ziel `N < 4250` (Korrektur des Auftraggebers während des Laufs; ursprünglich `N < 4375`). Kontrolle `CA(N; 4, 6, 4)`, Vergleich 328.
- **Hardware:** Intel Xeon @ 2,30 GHz, 4 Kerne, gcc `-O2`, Python 3 mit numpy 2.5.3.
- **Zeit:** Rechnung 09:05–10:14 UTC, also 69 min Wandzeit auf 4 Kernen (Grenze etwa 2 h). Danach Prüfung und Bericht.
- **Anregung:** Die Idee der Bahnsuche stammt aus ca-tools PR #319 (C. Smolen). Der Code dort wurde nicht gelesen und nicht verwendet; die Implementierung ist eigen.
- **Code und Arrays:** [`scripts/fernziel/bahnsuche/`](../../scripts/fernziel/bahnsuche/), Logs und Arrays in `out/`, Prüfsummen in `SHA256SUMS`.

## 1. Methode

**Gruppe.** Die Spalten 0 bis `m−1` (`m = v`) bilden eine zyklische Bahn: Das Element `i ∈ Z_m` bildet eine Zeile `r` auf `r'` mit `r'_j = r_{(j+i) mod m}` ab. Die übrigen Spalten bleiben fest. Wahlweise kommt eine Symbolwirkung dazu (`x ↦ x + c mod v`):

| Variante | Schalter | Gruppe | generische Bahngröße (5,7,5) |
|---|---|---|---|
| `Z` | – | `Z_m` | 5 |
| `T` | `--trans` | `Z_m × Z_v`, Translation auf **allen** Spalten | 25 |
| `TC` | `--transcyc` | `Z_m × Z_v`, Translation **nur auf den Spalten 0…m−1** | 25 |

`TC` ist zulässig, weil Verschiebung und Translation auf den zyklischen Spalten vertauschen. Der Vorteil von `TC`: Das Bush-OA `OA(3125; 5, 6, 5)` (Polynome vom Grad < 5 über GF(5), ausgewertet in 0…4, dazu der Leitkoeffizient) ist unter `TC` invariant. Es zerfällt in 124 Bahnen der Größe 25 und 5 Bahnen der Größe 5 (die linearen Polynome).

**Quotient.** Gesucht wird eine Liste von `B` Bahnvertretern. Das Array ist die Vereinigung der Bahnen, doppelte Zeilen entfernt, und `N` ist die Zahl der verschiedenen Zeilen. Weil das Array unter der Gruppe invariant ist, reicht es, je Bahn von `t`-Spaltenmengen einen Vertreter zu prüfen. Für (5,7,5) sind das 5 von 21 Mengen, nämlich `{0,1,2,3,4}`, `{0,1,2,3,5}`, `{0,1,2,3,6}`, `{0,1,2,5,6}` und `{0,1,3,5,6}`. Mit Translation werden außerdem nur Tupel mit erstem Eintrag 0 gezählt; bei `TC` wird nur auf den zyklischen Spalten normiert. Das Bahnmaß hat für (5,7,5) bei `T`/`TC` 5 · 625 = 3125 Einträge, bei `Z` 5 · 3125 = 15 625. Kosten = Zahl der Einträge mit Zähler 0. Das Array ist genau dann ein CA, wenn die Kosten 0 sind.

**Suche** ([`bahnsa.c`](../../scripts/fernziel/bahnsuche/bahnsa.c), nur Standardbibliothek). Simulated Annealing auf den Bahnvertretern mit festem `B`:

1. Ein offener Eintrag (Menge `S`, Tupel `τ`) wird zufällig gezogen.
2. Es werden `K` Kandidaten gebildet (`--cand`, Bahn `o`, Gruppenelement `g` und Offset zufällig). Jeder Kandidat setzt die `t` Zellen des Vertreters von `o` so, dass `g(o)` auf `S` das Tupel `τ` zeigt.
3. Der beste Kandidat wird nach Metropolis bei Temperatur `T` angenommen. `T` fällt geometrisch von `T0` auf `T1` über eine Stufe von `--stage` Zügen und beginnt dann neu. Die Bewertung rechnet die ganze Bahn aus und ein (`|G| · 5` Zähleraktualisierungen je Richtung).
4. Bei Kosten 0 schreibt das Programm Array und Vertreter. Danach wird die Bahn gestrichen, deren Wegnahme am wenigsten offene Einträge erzeugt, und die Suche läuft mit `B − 1` weiter.

Checkpoint: Vertreter bei jedem Treffer und am Ende (`*_stand.reps`), Wiederaufnahme mit `--resume`. Start entweder zufällig oder mit `--bush`, nur bei `TC`: zuerst die 129 Bush-Bahnen, eine zufällige 7. Spalte, dann zufällige Zusatzbahnen.

**Nachbearbeitung** ([`reduziere.py`](../../scripts/fernziel/bahnsuche/reduziere.py)): Zeilen, deren `t`-Tupel alle mehrfach gedeckt sind, werden gierig gestrichen. Bei beiden Bestwerten war keine Zeile entbehrlich (380 → 380, 4550 → 4550).

## 2. Kontrolle `(4,6,4)`: Z₄ auf 4 Spalten, 2 feste Spalten

Die Läufe stehen in [`laeufe.sh`](../../scripts/fernziel/bahnsuche/laeufe.sh), Abschnitt 1. Die Logs der Aufwärmläufe wurden nicht aufbewahrt; die Werte stammen aus der Sitzungsausgabe.

| Lauf | Gruppe | B (nominal N) | K | Zeit | Ergebnis (offene Einträge, Bestwert) |
|---|---|---|---|---|---|
| w464_z4 s1, s2 | Z₄ | 92 (368) | 1 | je 240 s | 23 / 25, ungelöst |
| w464_z4t s1, s2 | Z₄ × Z₄ (T) | 23 (368) | 1 | je 240 s | 8 / 8, ungelöst |
| t1–t3 | Z₄ | 92 | 8 / 32 / 1 | je 90 s | 24 / 25 / 29, ungelöst |
| t4 | T | 23 | 16 | 90 s | 10, ungelöst |
| chk | Z₄ | 110 → 100 | 8 | 60 s | Treffer bis B = 101: **N = 380** |

**Bestes Kontrollarray** `out/CA_380_4_6_4_z4.txt` hat Bahnen 91 × 4, 6 × 2 und 4 × 1. Die Gruppeninvarianz ist nachgeprüft. Vergleich: Katalog 340 (CKRS), Projekt 328. Die Kontrolle bestätigt die Korrektheit des Codes (Kosten 0 ⇔ alle vier Prüfer grün). Die Güte erreicht sie nicht: Die Bahnsuche liegt hier 52 Zeilen über dem Projektwert. Der Bush-Start ist für `q = 4` nicht übertragbar, weil die Translationsgruppe von GF(4) `Z_2²` ist und nicht `Z_4`.

## 3. Hauptlauf `(5,7,5)`

Durchsatz: `K = 1` ergab 2·10⁵ (`T`/`TC`) bzw. 1,2·10⁶ (`Z`) Züge je Sekunde, `K = 8` ergab 2,5·10⁴ bzw. 1,2·10⁵ Züge je Sekunde. Alle Läufe dauerten 20–25 min auf je einem Kern, vier parallel. „Bestwert“ ist die kleinste Zahl offener Einträge im Bahnmaß.

| Runde | Lauf | Gruppe | Start | B (nominal N) | K | Bestwert | Treffer |
|---|---|---|---|---|---|---|---|
| A | h575_t_s11 | T | zufällig | 174 (4350) | 8 | 79 | – |
| A | h575_t_s12 | T | zufällig | 174 (4350) | 1 | 85 | – |
| A | h575_z_s13 | Z | zufällig | 870 (4350) | 8 | 375 | – |
| A | h575_z_s14 | Z | zufällig | 870 (4350) | 1 | 380 | – |
| B | c575_bush_B173_s31 | TC | Bush | 173 (≈ 4225) | 8 | 67 | – |
| B | c575_bush_B173_s32 | TC | Bush | 173 (≈ 4225) | 1 | 72 | – |
| B | c575_bush_B176_s33 | TC | Bush | 176 (≈ 4300) | 8 | 51 | – |
| B | c575_rand_B173_s34 | TC | zufällig | 173 (≈ 4225) | 8 | 55 | – |
| C | d575_tc_rand_s41 | TC | zufällig | 190 → 185 | 8 | 2 (bei B = 185) | B = 190…186, **N = 4650…4550** |
| C | d575_tc_bush_s42 | TC | Bush | 190 | 8 | 3 | – |
| C | d575_t_s43 | T | zufällig | 190 | 8 | 17 | – |
| C | d575_z_s44 | Z | zufällig | 950 (4750) | 8 | 72 | – |

Die Runde A wurde nach etwa 17 min abgebrochen, weil sie sich nicht mehr bewegte. Die Logs zeigen den letzten Stand.

**Beste N je Format:**

| Format (Gruppe) | bestes N | Bahnen |
|---|---|---|
| `TC` (Z₅ × Translation auf Spalten 0–4) | **4550** | 181 × 25 + 5 × 5 |
| `T` (Z₅ × Translation auf allen Spalten) | kein Treffer (≤ 4750 gesucht) | – |
| `Z` (nur Z₅) | kein Treffer (≤ 4750 gesucht) | – |
| Kontrolle `(4,6,4)`, Z₄ | 380 | 91 × 4 + 6 × 2 + 4 × 1 |

Beobachtungen:

- `TC` ist klar die beste Variante, `Z` die schlechteste. Die Vermutung „größere Gruppe, kleinerer Suchraum, bessere Suche“ trifft hier zu.
- Der Bush-Start beginnt niedriger (453 statt 816 offene Einträge bei B = 173). Am Ende ist er aber nicht besser als ein zufälliger Start (67 bzw. 72 gegen 55).
- Bei N ≈ 4225–4350 stagnieren alle Läufe bei 50–80 offenen Einträgen. Das ist weit von einem Treffer entfernt. Für N < 4250 bräuchte man eine deutlich stärkere Suche oder eine algebraisch vorgegebene Teilstruktur.

## 4. Prüfung

Log: [`out/pruef.log`](../../scripts/fernziel/bahnsuche/out/pruef.log), erzeugt mit [`pruefe_alle.sh`](../../scripts/fernziel/bahnsuche/pruefe_alle.sh). Fremdprüfer: `ca_verify.c` aus `chrispbsmolen/ca-tools` @ `9f3b76756780c5a4b08306a9e20809c6e59ae225`, SHA-256 der Quelle `689441c9…ab54d1`. Eigener Prüfer: [`pruef.py`](../../scripts/fernziel/bahnsuche/pruef.py) zählt mit numpy alle `C(k,t)` Projektionen und nutzt keinen Code aus `bahnsa.c`.

| Datei | SHA-256 | `pruef.py` | ca-tools `ca_verify` | `verifiers/ca_verify` | `verify_independent.py` | Negativkontrolle (alle vier) |
|---|---|---|---|---|---|---|
| `CA_380_4_6_4_z4.txt` | `93ab5829…a9957d` | 0 | 0 | 0 | 0 | Exit 1 |
| `CA_4550_5_7_5_z5tc.txt` | `fec5054b…43d67b6` | 0 | 0 | 0 | 0 | Exit 1 |

Weitere Belege: Die Gruppeninvarianz beider Arrays ist mit einem getrennten Python-Ausschnitt nachgeprüft (Bahnzählung wie oben). Verifier unverändert: `sha256sum -c verifiers/SHA256SUMS` 3/3 OK, `git diff main -- verifiers/` leer. Die Arrays liegen nicht unter `results/`, weil keines die Tabelle unterbietet.

## 5. Vergleich mit Katalog und Tabelle

| Zelle | Untergrenze (Projekt) | Katalog (Colbourn) | ca-tools-Tabelle | diese Bahnsuche |
|---|---|---|---|---|
| `(5,7,5)` | 3430 (B), 3459 (C) | 4375 (Ji–Li–Yin) | **4250** (Coset-Lift, eigene Einreichung) | 4550 |
| `(4,6,4)` | 293 (B), 294 (C) | 340 (CKRS) | **328** (abgeleitet) | 380 |

## 6. Bewertung und mögliche nächste Schritte (nicht gerechnet)

Mit Spaltenbahnen und SA im Bahnquotienten lassen sich gültige, gruppeninvariante Arrays leicht finden. Sie liegen aber in beiden Zellen 15–20 % über dem besten bekannten Wert. Wenn man weitermachen will, bieten sich zwei Wege an. Erstens eine stärkere Suche im selben Quotienten: Tabu mit voller Nachbarschaft je offenem Eintrag oder ein exaktes Set-Cover der Restklassen mit CP-SAT. Zweitens eine `TC`-Suche, die die Bush-Bahnen festhält und nur die 7. Spalte und die Zusatzbahnen variiert. Diese Variante liegt nahe an der Coset-Lift-Bauart (4250 = 34 · 125), und erst sie hätte eine realistische Chance unter 4250. Ohne Auftrag wurde nichts davon gerechnet.

## 7. Kurzzeile für das Laufprotokoll (nicht eingetragen, Auftrag)

`2026-12-20 | BAHNSUCHE-575-OPUS | CA(N;5,7,5) N<4250, Spaltenbahnen Z5(+Translation) + 2 feste Spalten, SA im Quotienten | bestes N=4550 (TC), Kontrolle (4,6,4) 380; kein Treffer unter 4250/4375 | Heuristische Suche erfolglos | [Bericht](fernziel/R3_TQ_BAHNSUCHE_575_OPUS.md)`

## HANDOVER

- **Stand:** Lauf abgeschlossen. Bestes `CA(4550; 5,7,5)` und Kontrolle `CA(380; 4,6,4)`, beide viermal geprüft. Kein Wert unter der Tabelle.
- **Belegart:** Heuristische Suche erfolglos. Ursache: SA-Stagnation bei 50–80 offenen Einträgen für N ≤ 4400.
- **Geändert:** nur `docs/fernziel/R3_TQ_BAHNSUCHE_575_OPUS.md` und `scripts/fernziel/bahnsuche/`. Nicht berührt: `docs/THEOREMS.md`, `docs/RUN_LOG.md`, `STATUS.md`, `verifiers/` und die Dateien der Gegenlese der blinden Ecken.
- **Offen für Justus:** ob die Kurzzeile (§7) ins Laufprotokoll soll und ob die Variante „Bush-Bahnen fest“ (§6) beauftragt wird.
