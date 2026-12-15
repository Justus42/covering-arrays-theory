# KONSTRUKTIV-464 (Opus): Orbit- und Quotientenfamilien für `CA(N; 4, 6, 4)` mit `N ≤ 327`

> **Ergebnis.**
> - **Kein Treffer.** Keine der geprüften Familien lieferte ein Array mit höchstens 327 Zeilen. Die Lücke bleibt `293 ≤ CAN(4,6,4) ≤ 328` (Untergrenze Nr. 219).
> - **Familie 1** (GF(4)-linear, Orbitgröße 16, Ziel ≤ 20 Orbits): Es gibt genau **10 Fälle** bis auf Äquivalenz, alle zehn wurden gerechnet. CP-SAT: **0 SAT, 0 UNSAT, 10 UNKNOWN** (150 s je Fall, Fall 2 zusätzlich 600 s). Bestwert 22 Orbits = 352 Zeilen (9 Fälle), Fall 7: 24 Orbits = 384. Mit 20 Orbits bleiben in der Tabu-Suche stets mindestens 4 Klassen ungedeckt, mit 21 Orbits mindestens 1.
> - **Familie 2** (additive GF(2)-Unterräume, Dimension 2, 3, 4): 30 + 181 exakte Klassen (d = 2, 3) und 765 Profilklassen (d = 4) wurden vollständig mit Tabu-Suche abgedeckt, 12 ausgewählte Klassen zusätzlich mit CP-SAT: **0 SAT, 0 UNSAT, 12 UNKNOWN**. Bestwerte: d = 2 mit 85 Orbits = **340 Zeilen** (Diagonalgruppe), d = 3 mit 43 Orbits = 344, d = 4 wie Familie 1. Zusatz d = 1 (4 Klassen): Tabu bleibt weit über Budget.
> - **Familie 3** (Hybrid: ganze Orbits + Einzelzeilen): 9 Unterräume, bester Wert **344** (zerlegt, d = 3), mit 16er-Orbits 352, mit 4er-Orbits 348. Volles gewichtetes Set-Cover mit CP-SAT: Ziel ≤ 327 UNKNOWN, auch Ziel ≤ 351 UNKNOWN (je 240 s, mit Hint 352).
> - **Belegart:** Heuristische Suche erfolglos (Tabu im Quotienten), dazu CP-SAT-Machbarkeit mit Status UNKNOWN. Kein UNSAT, also **keine Nichtexistenzaussage**, auch nicht für die geprüften Familien.
> - Gate 0 (Positivkontrolle) bestanden. Alle Bestwert-Arrays bestehen beide Verifier. Nichts eingereicht, keine Meldung nach außen.

- **Datum / Phase:** 15.12.2026, Fernziel (Obergrenze `(4,6,4)`), Folgeauftrag zu [`KONSTRUKTIV_464_CHATGPT.md`](KONSTRUKTIV_464_CHATGPT.md) §5. Ausführung: Claude Code (Cloud), eine Sitzung, Branch `claude/upbeat-feynman-3crb7u`, Basis `main @ 42c18da`.
- **Lauf-ID:** `KONSTRUKTIV-464-OPUS`. **Zielzelle:** `CA(N; 4, 6, 4)`, `N ≤ 327`.
- **Hardware:** Intel Xeon @ 2,30 GHz, 4 Kerne. OR-Tools 9.15.6755 (CP-SAT), Python 3.13, gcc 13.3 (`-O2`).
- **Zeit:** Beginn 21:05 UTC, letzte Rechnung 22:21 UTC, gesamt 1 h 16 min Wandzeit auf 4 Kernen (Grenze 2 h); Bericht bis etwa 22:35 UTC. Aufteilung siehe Abschnitt 6.
- **Skripte:** [`scripts/fernziel/konstruktiv464/`](../../../scripts/fernziel/konstruktiv464/), Logs und Belegarrays in `out/`.

## 1. Modell

Zeilen sind Elemente von `GF(4)^6 = GF(2)^12`; Symbol `i` von `x` ist `(x >> 2i) & 3`, Addition XOR, GF(4) mit `w² = w + 1` ([`orbit.py`](../../../scripts/fernziel/konstruktiv464/orbit.py)). Für einen additiven Unterraum `U` ist ein Orbit eine Nebenklasse `x + U`. Er deckt in der Vierermenge `I` genau die Klasse `π_I(x) + π_I(U)`. Ein Array aus ganzen Orbits ist genau dann ein CA, wenn jede der `15 · 256/|π_I(U)|` Klassen von mindestens einem gewählten Orbit getroffen wird. Variablen: die `4096/|U|` Nebenklassen. Der Nullorbit wird fixiert (Translation, zulässig, weil mindestens ein Orbit gewählt wird).

Gemessen wurde je Unterraum:

1. **CP-SAT-Machbarkeit** „höchstens Budget Orbits“ (`orbit.solve`), Status SAT / UNSAT (INFEASIBLE) / UNKNOWN.
2. **Tabu-Suche im Quotienten** ([`quot_tabu3.c`](../../../scripts/fernziel/konstruktiv464/quot_tabu3.c), `std`-only): genau `B` Orbits, Kosten = ungedeckte Klassen, Zug = Tausch eines gewählten gegen einen Orbit aus einer ungedeckten Klasse. Das ist ein SAT-Finder, kein Beweis. Es ist keine Nachoptimierung des 328er-Arrays; gesucht wird nur innerhalb der Orbitfamilie.

Jeder Treffer wäre expandiert, auf Duplikate geprüft, über alle 15 Viererprojektionen auf 256 Tupel gezählt (`orbit.check_rows`) und dann mit beiden Verifiern geprüft worden. Ein Treffer kam nicht vor.

## 2. Gate 0 (Positivkontrolle)

[`gate0.py`](../../../scripts/fernziel/konstruktiv464/gate0.py): Fall 5 aus Familie 1 (Richtungen `(0,1,2,3,4,0)`), CP-SAT-Minimierung 30 s, Seed 0. Ergebnis: 22 Orbits, 352 Zeilen, Eigenprüfung 0 fehlende Tupel. Negativkontrolle: letzte Zeile gestrichen, 351 Zeilen, 6 fehlende Tupel. Log [`gate0.log`](../../../scripts/fernziel/konstruktiv464/out/gate0.log):

| Datei | SHA-256 | `ca_verify` | `verify_independent.py` |
|---|---|---|---|
| `gate0_pos_352.txt` | `33af9804…c6ac` | Exit 0 | Exit 0 |
| `gate0_neg_351.txt` | `9b509a18…21fe9` | Exit 1 | Exit 1 |

Verifier unverändert: `sha256sum -c verifiers/SHA256SUMS` 3/3 OK, `git diff main -- verifiers/` leer.

## 3. Familie 1: GF(4)-lineare 2-dim. Unterräume (Orbitgröße 16, Ziel ≤ 20)

**Vollständige Fallliste.** `U` wird von einer `2 × 6`-Matrix über GF(4) erzeugt; Spalte `i` ist ein Vektor in `GF(4)^2`, also ein Punkt von PG(1,4) oder null. Äquivalenzen: Spaltenpermutation (S₆), Skalierung einer Spalte (Symbolpermutation), Basiswechsel von `U` (PGL(2,4) auf den Punkten) und Frobenius auf allen Spalten zugleich. PΓL(2,4) ≅ S₅ wirkt als volle symmetrische Gruppe auf den 5 Punkten. Ein Fall ist daher durch die Zahl `z` der Nullspalten und die Partition der Punktvielfachheiten festgelegt. Eine Viererprojektion hat Rang ≤ 1 genau dann, wenn vier Spalten in einer Richtung oder null liegen. Dann gibt es mindestens 64 Klassen, also mehr als 20 Orbits. Zulässig ist daher nur `z + (größte Vielfachheit) ≤ 3`. Das ergibt genau 10 Fälle ([`fam1_gf4.py`](../../../scripts/fernziel/konstruktiv464/fam1_gf4.py)). Jeder hat 256 Variablen und 240 Klassen, und jede Viererprojektion hat Rang 2 (geprüft).

CP-SAT `≤ 20` Orbits: 150 s, 2 Worker, Seed 1 ([`fam1_cpsat.jsonl`](../../../scripts/fernziel/konstruktiv464/out/fam1_cpsat.jsonl)). Tabu: 10⁶ Iterationen, Seeds 1–3 bei `B = 20, 21`; `B = 22` (6·10⁵, Seed 7) ([`fam1_tabu.txt`](../../../scripts/fernziel/konstruktiv464/out/fam1_tabu.txt), [`fam1_tabu_b22.txt`](../../../scripts/fernziel/konstruktiv464/out/fam1_tabu_b22.txt)). Eintrag = kleinste Zahl ungedeckter Klassen (je 16 Tupel).

| Fall | `z` | Partition | CP-SAT ≤ 20 | Tabu `B = 20` | `B = 21` | `B = 22` | Bestwert |
|---|---|---|---|---|---|---|---|
| 0 | 0 | (3, 3) | UNKNOWN | 4 | 2 | 0 | 22 = 352 |
| 1 | 0 | (3, 2, 1) | UNKNOWN | 6 | 3 | 0 | 22 = 352 |
| 2 | 0 | (3, 1, 1, 1) | UNKNOWN | 4 | 1 | 0 | 22 = 352 |
| 3 | 0 | (2, 2, 2) | UNKNOWN | 7 | 5 | 0 | 22 = 352 |
| 4 | 0 | (2, 2, 1, 1) | UNKNOWN | 6 | 3 | 0 | 22 = 352 |
| 5 | 0 | (2, 1, 1, 1, 1) | UNKNOWN | 6 | 4 | 0 | 22 = 352 |
| 6 | 1 | (2, 2, 1) | UNKNOWN | 4 | 2 | 0 | 22 = 352 |
| 7 | 1 | (2, 1, 1, 1) | UNKNOWN | 6 | 5 | 3 | 24 = 384 (`B = 23`: 2) |
| 8 | 1 | (1, 1, 1, 1, 1) | UNKNOWN | 7 | 5 | 0 | 22 = 352 |
| 9 | 2 | (1, 1, 1, 1) | UNKNOWN | 4 | 2 | 0 | 22 = 352 |

**Zusätzlich gerechnet, ebenfalls ohne Entscheidung:** eine erste Runde mit 120 s und 4 Workern (Fall 0 UNKNOWN, danach abgebrochen, [`fam1_r1.jsonl`](../../../scripts/fernziel/konstruktiv464/out/fam1_r1.jsonl)). Fall 0 mit Symmetriebrechung, 3 × 60 s UNKNOWN. Dabei wurde neben dem Nullorbit ein Punkt `≠ 0` aus der Paar-Ebene `W_{01}` fixiert, und zwar je einer von 5 projektiven Vertretern. Das ist zulässig, weil bei 20 > 16 Punkten jede Paar-Ebene eine doppelt belegte Nebenklasse hat. Fall 5 mit CaDiCaL 1.5.3 (PySAT, Sequenzzähler `≤ 20`): 120 s ohne Entscheidung. Fall 2 lang (600 s, 2 Worker, Seed 2): UNKNOWN ([`fam1_cpsat_lang.jsonl`](../../../scripts/fernziel/konstruktiv464/out/fam1_cpsat_lang.jsonl)). CP-SAT-Minimierung: Fall 5 mit 30 s, 4 Worker gibt Incumbent 22 und Schranke 18. Fall 7 mit 60 s, 1 Worker gibt Incumbent 26 und keine brauchbare Schranke.

**Zusammenfassung Familie 1:** 10 Fälle, SAT 0, UNSAT 0, UNKNOWN 10. Bester Wert 22 Orbits (352 Zeilen). Der Bestwert-Array `best_fam1_fall2_B22_352.txt` (SHA-256 `07a232dc…6b76b`) besteht beide Verifier ([`bestwert_verify.log`](../../../scripts/fernziel/konstruktiv464/out/bestwert_verify.log)).

## 4. Familie 2: additive GF(2)-Unterräume (d = 2, 3, 4; Ziele ≤ 81, ≤ 40, ≤ 20)

**Beschreibung und Verwerfen.** Jede Symbolpermutation einer Spalte ist affin über GF(2)² (|AGL(2,2)| = 24 = |S₄|). Ein `d`-dim. `U` ist daher bis auf Äquivalenz durch die 6 Zeilenräume `R_i ⊆ GF(2)^d` (dim ≤ 2) der Koordinatenabbildungen gegeben, modulo GL(d,2) × S₆. Das Projektionsrangprofil ist `f(T) = dim Σ_{i∈T} R_i` für alle `T ⊆ {0..5}`, und `|π_T(U)| = 2^{f(T)}`. Ist eine Viererprojektion nicht injektiv, so hat sie mindestens `2 · 256/2^d` Klassen. Das sind 128, 64 bzw. 32, also mehr als das Budget 81, 40 bzw. 20. Solche Gruppen werden verworfen. Übrig bleiben genau die `R`-Tupel, bei denen je vier Räume `GF(2)^d` aufspannen.

**Aufzählung** ([`profil_enum.c`](../../../scripts/fernziel/konstruktiv464/profil_enum.c), `std`-only; [`profil_klassen.py`](../../../scripts/fernziel/konstruktiv464/profil_klassen.py); [`fam2_klassen_exakt.py`](../../../scripts/fernziel/konstruktiv464/fam2_klassen_exakt.py)):

| d | Budget (Zeilen) | gültige 6-Multimengen | Rohprofile | Profilklassen (S₆) | exakte Klassen (GL × S₆) | gerechnet |
|---|---|---|---|---|---|---|
| 2 | 81 (324) | 89 | 49 | 30 | 30 | alle 30 |
| 3 | 40 (320) | 15 218 | 1 173 | 153 | 181 | alle 181 |
| 4 | 20 (320) | 10 847 837 | 59 868 | 765 | nicht bestimmt | 765 Profilklassen, je 1 Vertreter |

Die beiden Programme zählen unabhängig dieselben Multimengen (89 und 15 218). Für d = 4 ist die Liste nach Profil vollständig, nach Äquivalenz nicht: Klassen mit gleichem Profil, aber verschiedenem `U`, wurden nur durch den ersten Vertreter vertreten. Kreuzprobe: Die 10 GF(4)-Fälle liegen in den d = 4-Profilklassen 553, 555, 560, 634, 636, 646, 13, 17, 35, 0. Die Tabu-Werte dort stimmen mit Familie 1 überein (4, 6, 4, 7, 6, 6, 4, 6, 7, 4).

**Tabu, alle Klassen** (Runde 1: 1,5·10⁵ Iterationen, Seed 1, [`fam2_tabu_r1.txt`](../../../scripts/fernziel/konstruktiv464/out/fam2_tabu_r1.txt)). Runde 2 nahm nur die Klassen mit dem Minimum aus Runde 1, mit 6·10⁵ Iterationen und den Seeds 2 und 3 ([`fam2_tabu_r2.txt`](../../../scripts/fernziel/konstruktiv464/out/fam2_tabu_r2.txt)). Eintrag = ungedeckte Klassen beim Budget:

| d | Klassen | Verteilung Runde 1 (Wert: Anzahl Klassen) | Minimum R1 | Minimum R2 |
|---|---|---|---|---|
| 2 | 30 | 14: 4, 15: 6, 18: 5, 19: 11, 20: 4 | 14 | 12 |
| 3 | 181 | 8: 31, 9: 3, 10: 26, 11: 84, 12: 33, 14: 1, 16: 3 | 8 | 8 |
| 4 | 765 | 4: 67, 5: 31, 6: 474, 7: 8, 8: 177, 10: 3, 11: 2, 12: 3 | 4 | 4 |

**CP-SAT** (60 s, 2 Worker, Seed 1; Auswahl: aus den Minimum-Klassen je ein Vertreter pro `dim R_i`-Typ, d = 4 ohne GF(4)-Fälle; [`fam2_cpsat.jsonl`](../../../scripts/fernziel/konstruktiv464/out/fam2_cpsat.jsonl)): d = 4 Klassen 1, 3, 36, 41, 286, 556; d = 3 Klassen 0, 2, 3, 5; d = 2 Klassen 0, 2. **12 UNKNOWN**, kein SAT, kein UNSAT.

**Bestwerte** (Tabu mit steigendem `B`, [`fam2_bestwert.txt`](../../../scripts/fernziel/konstruktiv464/out/fam2_bestwert.txt)):

- d = 2, Klasse 0 = Diagonalgruppe `U = {(0,0,0,a,a,a) : a ∈ GF(2)²}`: 85 Orbits = **340 Zeilen**. Das ist der Wert von CKRS. Bei 84 Orbits bleiben 1–2 Klassen offen, bei den Klassen 2, 4, 5 mindestens 3. Array `best_fam2_d2n0_B85_340.txt`, SHA-256 `d27fa222…d9555`.
- d = 3, Klasse 0 (`dim R = 0,0,1,2,2,2`): 43 Orbits = 344 Zeilen (bei 42 bleiben 2 offen). Array `best_fam2_d3n0_B43_344.txt`, SHA-256 `fac78425…f458f`.
- d = 4: nicht über Familie 1 hinaus bestimmt.

Alle drei Bestwert-Arrays: `ca_verify` Exit 0, `verify_independent.py` Exit 0 ([`bestwert_verify.log`](../../../scripts/fernziel/konstruktiv464/out/bestwert_verify.log)).

**Zusatz d = 1** (nicht beauftragt, billig): `U = {0, u}` mit injektiven Viererprojektionen heißt `|supp u| ≥ 3`. Bis auf Äquivalenz gibt es 4 Klassen ([`fam2_d1.py`](../../../scripts/fernziel/konstruktiv464/fam2_d1.py)). Tabu mit 2·10⁵ Iterationen beim Budget 163 (326 Zeilen): 30, 32, 32, 34 Klassen offen. Bei 170 Orbits sind es noch 6–18 ([`fam2_d1_tabu.txt`](../../../scripts/fernziel/konstruktiv464/out/fam2_d1_tabu.txt)). Je kleiner die Orbits, desto mehr nähert sich das Modell dem vollen Problem, und die Tabu-Suche trifft dort dieselbe Wand wie NACHOPT-464.

**Zusammenfassung Familie 2:** 976 Klassen (30 + 181 + 765) per Tabu, davon 12 per CP-SAT: SAT 0, UNSAT 0, UNKNOWN 12. Kein Tabu-Lauf erreichte das Budget. Bester Wert 340 (d = 2).

## 5. Familie 3: Hybrid (ganze Orbits Kosten `|U|`, Einzelzeilen Kosten 1, Ziel ≤ 327)

**Notwendige Bedingung (Argument, elementar).** Nimmt man `B` ganze Orbits und bleiben in Quadrupel `I` dann `u_I` Klassen ungedeckt, so fehlen dort `|U| · u_I` Tupel. Jede Zeile deckt höchstens eines davon, also braucht die Reparatur mindestens `|U| · max_I u_I` Zeilen. Für `≤ 327` muss daher `B + max_I u_I ≤ ⌊327/|U|⌋` gelten. Dazu kommt: Eine Zeile aus Orbit `c` deckt in `I` nur Tupel der Klasse von `c`. Jede fehlende Klasse muss also aus Orbits *innerhalb* dieser Klasse aufgefüllt werden. Bei 16er-Orbits kostet das in der Praxis 16 Zeilen je fehlende Klasse, außer mehrere fehlende Klassen teilen sich Orbits.

**Schritt A, zerlegt** ([`run_hybrid.py`](../../../scripts/fernziel/konstruktiv464/run_hybrid.py), [`hybrid.py`](../../../scripts/fernziel/konstruktiv464/hybrid.py)): Die Tabu-Suche wählt `B` Orbits, entweder mit Kosten „ungedeckte Klassen“ (Kappe 0) oder mit Quadrupel-Kappe `⌊327/w⌋ − B`. Danach deckt CP-SAT die fehlenden Tupel mit minimal vielen Zeilen aus `GF(4)^6` (20 s). Die Eigenprüfung lief über alle 15 Projektionen. Unterräume: Familie 1, Fälle 2, 0, 6, 9 (`B = 19, 18`), d = 3, Klassen 0, 2, 3 (`B = 39, 38, 36`), d = 2, Klassen 0, 2 (`B = 80, 78, 76`); je Seeds 1, 2 ([`hybrid_r1.jsonl`](../../../scripts/fernziel/konstruktiv464/out/hybrid_r1.jsonl)).

Bester Gesamtwert je Unterraum und `B` (Zeilen nach Duplikatentfernung, Eigenprüfung je 0 fehlende Tupel; die Reparatur endete teils am 20-s-Limit mit FEASIBLE statt OPTIMAL, siehe Log):

| Unterraum | Orbitgröße | `B` | Kappe 0 | Quadrupel-Kappe | bester Gesamtwert |
|---|---|---|---|---|---|
| F1 Fall 2 | 16 | 19 | 432 | 352 | 352 |
| F1 Fall 2 | 16 | 18 | 416 | 380 | 380 |
| F1 Fall 0 | 16 | 19 | 352 | 368 | 352 |
| F1 Fall 0 | 16 | 18 | 432 | 372 | 372 |
| F1 Fall 6 | 16 | 19 | 432 | 376 | 376 |
| F1 Fall 6 | 16 | 18 | 432 | 368 | 368 |
| F1 Fall 9 | 16 | 19 | 400 | 367 | 367 |
| F1 Fall 9 | 16 | 18 | 448 | 368 | 368 |
| d=3 Kl. 0 | 8 | 39 | 400 | 364 | 364 |
| d=3 Kl. 0 | 8 | 38 | 400 | 364 | 364 |
| d=3 Kl. 0 | 8 | 36 | 432 | 382 | 382 |
| d=3 Kl. 2 | 8 | 39 | 400 | 344 | 344 |
| d=3 Kl. 2 | 8 | 38 | 400 | 360 | 360 |
| d=3 Kl. 2 | 8 | 36 | 432 | 394 | 394 |
| d=3 Kl. 3 | 8 | 39 | 400 | 356 | 356 |
| d=3 Kl. 3 | 8 | 38 | 408 | 368 | 368 |
| d=3 Kl. 3 | 8 | 36 | 432 | 392 | 392 |
| d=2 Kl. 0 | 4 | 80 | 368 | 348 | 348 |
| d=2 Kl. 0 | 4 | 78 | 392 | 364 | 364 |
| d=2 Kl. 0 | 4 | 76 | 416 | 381 | 381 |
| d=2 Kl. 2 | 4 | 80 | 384 | 364 | 364 |
| d=2 Kl. 2 | 4 | 78 | 392 | 368 | 368 |
| d=2 Kl. 2 | 4 | 76 | 416 | 389 | 389 |

**Schritt B, voll** ([`fam3_voll.py`](../../../scripts/fernziel/konstruktiv464/fam3_voll.py)): Das ist das gewichtete Set-Cover über alle 256 Orbits (Kosten 16) und alle 4096 Zeilen (Kosten 1) mit 3840 Tupelbedingungen, Familie 1, Fall 2. Der Hint kommt aus Schritt A: 19 Orbits + 48 Zeilen = 352. Ziel ≤ 327 ergab nach 240 s UNKNOWN (Schranke 16), Ziel ≤ 351 nach 240 s ebenfalls UNKNOWN ([`fam3_voll.jsonl`](../../../scripts/fernziel/konstruktiv464/out/fam3_voll.jsonl)). Ohne Hint (Test, 120 s, 2 Worker) fand CP-SAT 384 Zeilen. Dieses Modell enthält jedes CA, ist also das volle Problem. Die Orbitstruktur hilft CP-SAT hier nicht.

**Zusammenfassung Familie 3:** 9 Unterräume, 92 zerlegte Läufe, kein Wert ≤ 327. Bester Wert 344 (d = 3, Klasse 2, `B = 39` + Reparatur; nur Eigenprüfung, Array nicht abgelegt). Mit 16er-Orbits 352, mit 4er-Orbits 348. Volles Modell: 2 × UNKNOWN.

## 6. Budget

| Teil | Wandzeit | Kerne |
|---|---|---|
| Gate 0, Aufbau, Tests (CP-SAT-Runde 1 abgebrochen, Symmetriebrechung, CaDiCaL) | etwa 12 min | 4 |
| Familie 1: CP-SAT 10 × 150 s, Tabu (60 Läufe à 10⁶ + 26 à 6·10⁵) | etwa 30 min | 2 + 1 |
| Familie 1: CP-SAT lang Fall 2 (600 s) | 10 min | 2 |
| Familie 2: Aufzählung (5 s), Tabu R1 (976) + R2 (204), CP-SAT 12 × 60 s, Bestwerte, d = 1 | etwa 35 min | 2 |
| Familie 3: Hybrid zerlegt (9 Unterräume), voll 2 × 240 s + Test 120 s | etwa 30 min | 2 |

Die Teile liefen überlappend auf 4 Kernen. Gesamt 1 h 16 min Wandzeit, innerhalb der Grenze von 2 h; je Familie unter 1 h. Durchsatz der Tabu-Suche (`quot_tabu3`, ein Kern): etwa 8·10⁴ Züge/s bei d = 4 (`B = 20`, 1,2 s je 10⁵ Iterationen) und etwa 6·10⁴ Züge/s bei d = 3. Reproduktion: entfällt (kein Treffer).

## 7. Deutung (ohne Status)

- Bei 16er-Orbits liegt die Wand der Tabu-Suche bei genau 4 ungedeckten Klassen und 20 Orbits, in 67 von 765 Profilklassen. Der beste gefundene Wert ist überall 22 Orbits = 352. Selbst wenn ≤ 20 lösbar wäre, ergäbe das höchstens 320 Zeilen.
- Kleinere Orbits kommen näher an 328, aber nur bis zur bekannten Wand der lokalen Suche: d = 2 gibt 340, wie CKRS. Die Diagonalgruppe `{(0,0,0,a,a,a)}` ist dabei die beste d = 2-Klasse.
- Der Hybrid mit Orbits *eines* Unterraums ist teuer, weil eine Reparaturzeile nur in Klassen ihres eigenen Orbits wirkt.
- Nächster struktureller Schritt, falls gewünscht: Vereinigungen von Orbits *verschiedener* Unterräume. Mögliche Bausteine sind alle zulässigen GF(4)-linearen `U` zugleich (Kosten 16 je Nebenklasse) oder Gruppen, die zusätzlich Spalten permutieren (nicht nur Translationen). Für ≤ 20 in Familie 1 bräuchte ein UNSAT-Beweis eine eigene Isomorphieverwerfung, etwa kanonische Erweiterung unter der Stabilisatorgruppe. CP-SAT und CaDiCaL entschieden in diesem Budget nichts.

## 8. Dateien

Skripte und Logs unter [`scripts/fernziel/konstruktiv464/`](../../../scripts/fernziel/konstruktiv464/). Nicht abgelegt wird `out/profiles_raw_d4.txt` (8,8 MB). Es entsteht neu mit `gcc -O2 -o profil_enum profil_enum.c && ./profil_enum 4 > out/profiles_raw_d4.txt` (4 s, deterministisch, SHA-256 `f7fdecf6b8a2e74f2a746d282646949ede010dc0dcf915aa14c83a8be32dfa05`). Die Tabu-Instanzen entstehen neu mit `fam2_build.py` bzw. `export_inst.py`. Der Pfad des Tabu-Binärs ist in `hybrid.py` fest auf das Sitzungs-Scratchpad gesetzt (`TABU`, `TABU3`); zum Nachrechnen anpassen. Unter `results/` liegt nichts, weil es keinen Kandidaten gibt.
