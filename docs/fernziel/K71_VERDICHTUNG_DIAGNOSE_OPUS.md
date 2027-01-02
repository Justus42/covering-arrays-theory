# K7.1 verdichten: Diagnose (messen, nicht umbauen)

02.01.2027 · Opus · Branch `claude/optimistic-knuth-2ghhi7` (von main c4453f2) · Messgerüst: [`scripts/fernziel/k71_verdichtung_diagnose_opus/`](../../scripts/fernziel/k71_verdichtung_diagnose_opus/) (`run_all.sh`, `output.txt`, `referenz.txt`, `SHA256SUMS`)

Grundlage: [`LEAN_MDS_Q9_K71_SCHLANK_OPUS.md`](LEAN_MDS_Q9_K71_SCHLANK_OPUS.md), [`LEAN_MDS_Q9_STUFE5B1_OPUS.md`](LEAN_MDS_Q9_STUFE5B1_OPUS.md) §3.1, [`PALOMAR_PREFLIGHT_MDS_Q9_OPUS.md`](PALOMAR_PREFLIGHT_MDS_Q9_OPUS.md) §§5.1–5.2, [`K71_FARKAS_OPUS.md`](K71_FARKAS_OPUS.md). Das GDR-Screening-PDF liegt nicht in main; benutzt ist die Zusammenfassung aus dem Auftrag. RUN_LOG, THEOREMS, STATUS sind nicht geändert (Auftrag).

## Ergebnis zuerst: **passt nicht**

t = 7 (K7.1 + 5b-1) passt mit den gemessenen Hebeln nicht in `palomar-standard-v1`. Es fehlt ein Faktor **≈ 23**.

| Größe | Wert | Belegart |
|---|---|---|
| con-ron-Kappe: 3600 s Wand bei `--jobs=2` | 7 200 CPU-s; t ≤ 6 braucht 3 211 → **Rest 3 989 CPU-s** | Preflight (Messung) |
| 5b-1 allein (K7.2, K7.3, Zählschritt; Regel 0,29–0,34 × 11,9 h) | 12 424–14 566 CPU-s, also schon **3,1–3,7 × Rest** | C (Hochrechnung) |
| K7.1 heute (Checker-Zählweise, Wurzel-Symmetrie) | 90 366 296 Knoten → 30,9 CPU-h con-ron | Messung 3b + 2 |
| K7.1 mit Orbital-Fixing (je Spezies bestes aus heute/dyn/stable) | 63 985 728 Knoten (**Faktor 1,41**) → 21,9 CPU-h con-ron | Messung 3b + 2 |
| t = 7 gesamt (con-ron, bester Checker) | 91 206–93 348 CPU-s gegen 3 989: **Faktor 22,9–23,4** | C |
| K7.1 dürfte (bei 5b-1 = 0) höchstens haben | 3 239 797 Knoten; gemessen 63,99 Mio. (Faktor 19,7) | C |

- **(1) Zweiter Kernel:** con-ron und NanoDa rechnen `Nat.land`/`Nat.lor` auf großen Zahlen wie der Lean-Kernel (GMP): 15 µs je Operation bei 13 000 Bit, ebenso viel wie bei 64 Bit. Die Abbruchregel greift damit nicht.
- **(2) Checker-Hebel:** Der gepackte Checker nutzt ihn schon: 2,87 × gegen ungepackt (Lean-Kernel). Ein Nat je Zustand bringt 1,14 × (Lean-Kernel), 0,98 × (con-ron).
- **(3) Orbital-Fixing:** Über alle 95 Spezies Faktor 1,41, bei |Aut| ≤ 72 nur 1,09–1,29. Die Stabilisatoren ab Tiefe 1 sind fast trivial; D = 2…5 ändert nichts (außer `n06k2-84`, 5 %).
- **(4)** Auch der Richtwert „D = 0 / |Aut|“ (Argument, volle Isomorphie-Kürzung, Faktor 25,5 auf 6 Spezies) ergäbe ≈ 3,5 Mio. Knoten ≈ 4 360 CPU-s > 3 989, ohne 5b-1.

## 1. Messung 1: Nat-Bitoperationen in vier Kerneln

Kette `chain K1 K2 n a b`: n Schritte `(a, b) ↦ (b, (a &&& K1) ||| (b &&& K2))`, am Ende `% 1000003`, per `decide +kernel`. Je Satz ein eigener Export (`leanexport`, Palomar-Zielliste). Kosten je Operation = Steigung längste minus kürzeste Kette (3 Operationen je Schritt). Werkzeuge mit SHA-256 = Palomars `tool_digests` (con-ron aus lean-4.37.0-rc2; Lean 4.35.0 für Kernel, NanoDa, `leanchecker`).

| Bits | Lean-Kernel µs/Op | con-ron µs/Op | NanoDa µs/Op | leanchecker µs/Op |
|---|---|---|---|---|
| 64 | 19,1 | 14,0 | 13,9 (bis 10⁴ Schritte) | 17,6 |
| 13 000 | 20,0 | 15,0 | 15,0 (bis 10⁴) | 18,8 |
| 80 000 | 25,3 | 23,1 | 19,3 (bis 10⁴) | 24,4 |
| 1 000 000 | 68,0 | 130,8 | 73,7 | 45,2 |

- Bis 80 000 Bit ist die Kosten je Operation fast unabhängig von der Breite: Sie ist Interpreterkosten (whnf, Entfalten), nicht Bitarbeit. Ein K7.1-Zustand hat 51 840 Bit (12 960 Muster × 4).
- con-ron ist bis 80 000 Bit 1,1–1,4 × schneller als der Lean-Kernel, bei 10⁶ Bit 1,9 × langsamer.
- NanoDa bricht bei 10⁵ Schritten tiefer Rekursion ab (`thread 'main' has overflowed its stack`, exit −6, 3 von 3 Fällen). Das ist ein Risiko für tiefe Checker-Rekursion (Fuel-Struktur), kein Bitproblem.
- **Folge:** Der zweite Kernel beschleunigt große Nats. Bit-Packing hilft dort über weniger Operationen, nicht über breitere.

## 2. Messung 2: Wie viel Checker-Hebel nutzt der gepackte Checker schon?

Dasselbe K7.1-Segment (`n06k2-21`, 4 000 Records, 4 036 Kinder, Records-SHA-256[:16] `26c271eba3ddb34c`, gleiche Suche wie Stufe 5a `mk_segp.py`) in drei Kodierungen. ms je Knoten = (Segmentexport − Basisexport) / 4 000.

| Kodierung | Lean-Kernel | con-ron | NanoDa | leanchecker |
|---|---|---|---|---|
| ungepackt (`mk_seg.py`) | 5,22 | 2,69 | 4,43 | 4,63 |
| gepackt, heute (`union_solsP`, 4-Bit-Zähler) | 1,82 | 1,23 | 2,00 | 2,09 |
| ein Nat je Zustand (`KSlim.ecZ`) | 1,60 | 1,26 | 2,08 | 1,89 |

- `KSlim.ecZ`: Zustand = ein Nat (Bit 4i verfügbar, 4i + 1 gewählt), Kandidatenmaske als Nat (`vbit`: UND von 6 Scheiben über den Wortcode), Konflikte über 4-Bit-Zähler mit Versatz (`confZ`), Zulässigkeit als Bitmaske `ADM`; Scheiben als balancierter `bif`-Baum (`colT`). Die Variante mit `colShift` war langsamer (10,8 s statt 6,4 s Kernel).
- Gepackt gegen ungepackt: 2,87 × (Lean), 2,19 × (con-ron). Schlank gegen gepackt: 1,14 × (Lean), 0,98 × (con-ron), 0,96 × (NanoDa), 1,11 × (leanchecker).
- **Folge:** Der Hebel „ein Nat je Zustand“ ist im gepackten Checker schon genutzt; Rest ≤ 1,14 ×.
- Nebenbefund: Das Datenmodul des schlanken Checkers (940 KB Literal in Scheiben) braucht 6–7 min `lake build`, ohne geklärte Ursache (`lake env lean` der Datei ≈ 10 s). Nicht im Kernel, aber im Palomar-Build relevant.

## 3. Messung 3: Orbital-Fixing

**Verfahren** (`ofix.c`, untrusted, außerhalb von Lean): Suche wie `export.ec_np` (Muster mit den wenigsten verfügbaren Treffern, bei Gleichstand kleinste Muster-ID; Kinder aufsteigend). In Tiefe d < D mit `G_d` = punktweiser Stabilisator der gewählten Wörter in `Aut(X)` (volle Elementliste aus nauty-Erzeugern, jedes Element gegen `X` geprüft): Nach dem Widerlegen von Kind c wird die Bahn `G_d · c` für spätere Geschwister und ihre Teilbäume genullt (van Doornmalen & Hojny 2024, Thm 2 und 4). Je Nullung wird ein Zeuge `(Pfad | c v g)` mit `g(c) = v` protokolliert.

Musterwahl: `dyn` (Zähler nach Nullung), `stable` (Zähler ohne Nullung, Muster mit Zähler 0 zuerst; Teilbaum des D = 0-Baums), `skip` (nur Geschwister überspringen, ohne Weitergabe), `today` (Wurzelmuster und Repräsentanten aus `mds_q9_t7/sym.py` `root_reduction`, sonst ohne Symmetrie = der geplante Lean-Baum in Records-Zählung; `n06k2-06`: 856 279 = Records).

**Sechs Spezies, Knoten:**

| Spezies | \|Aut\| | D = 0 | heute (dlx3) | heute (Records) | skip D=1 | dyn D=1 | stable D=1 | bestes (D, Wahl) | Faktor heute/bestes | Richtwert D0/\|Aut\| |
|---|---|---|---|---|---|---|---|---|---|---|
| n06k2-06 | 2 592 | 1 847 887 | 1 000 245 | 856 279 | 428 891 | 75 080 | 74 992 | 74 992 (1, stable) | 11,4 | 712 |
| n06k2-16 | 288 | 8 715 374 | 2 306 414 | 2 380 528 | 7 429 466 | 1 501 923 | 1 916 746 | 1 501 923 (1, dyn) | 1,58 | 30 261 |
| n06k2-18 | 162 | 8 385 517 | 2 958 989 | 2 645 802 | 8 385 517 | 3 590 554 | 2 312 773 | 2 312 773 (1, stable) | 1,14 | 51 762 |
| n06k2-21 | 108 | 924 264 | 557 693 | 552 857 | 891 452 | 587 140 | 332 046 | 332 046 (1, stable) | 1,67 | 8 558 |
| n06k2-34 | 72 | 4 862 032 | 2 765 343 | 2 836 319 | 2 442 973 | 5 455 193 | 1 472 911 | 1 472 911 (1, stable) | 1,93 | 67 528 |
| n06k2-84 | 12 | 3 305 671 | 1 982 791 | 1 791 158 | 1 783 105 | 10 755 784 | 1 557 345 | 1 480 994 (3, stable) | 1,21 | 275 472 |
| Summe | | | 11 571 475 | 11 062 943 | | | | 7 175 639 | **1,54** | 434 293 (25,5) |

- D = 2…5 gibt dieselben Knoten wie D = 1, außer `n06k2-84` (stable: D=2 1 496 971, D=3–5 1 480 994). Ab Tiefe 1 ist `G_d` trivial (Zeile „nodes with |G_d|>1“ in `output.txt`).
- `dyn` kann den Baum vergrößern (`n06k2-84`: 3,3 Mio. → 10,8 Mio.; `n06k2-34`): Die Nullung verschiebt die Musterwahl. `stable` ist Teilbaum des D = 0-Baums und nie größer.
- Zeugen: 66 Protokolle, jedes Zeugnis von `verify_witness.py` unabhängig geprüft (`g ∈ Aut(X)`, `g` fixiert den Pfad, `g(c) = v`): **0 fehlerhaft**. Lösungen: 0 in allen Läufen der 6 Spezies (alle sind Ausschlüsse).
- Die Lean-Seite müsste je Nullung eine Permutation über 17 000–23 000 Kandidaten prüfen. Diese Kosten sind nicht gemessen und in (4) nicht eingerechnet (günstig für OF).

**Alle 95 Spezies (ohne `n06k2-01`), D = 1** (`m3_sweep.sh`, Tabelle `output.txt` Abschnitt 3b; `dyn` gekappt bei der heutigen dlx3-Knotenzahl):

| Gruppe | heute (Records) | min(heute, dyn, stable) | Faktor |
|---|---|---|---|
| 88 Ausschlüsse | 81 313 724 | 60 867 790 | 1,34 |
| 7 Überlebende (-02…-09 ohne -06) | 9 052 572 | 3 117 938 | 2,90 |
| \|Aut\| 1–12 (19 Spezies) | 18 192 144 | 16 650 028 | 1,09 |
| \|Aut\| 13–72 (44) | 39 412 291 | 30 465 080 | 1,29 |
| \|Aut\| 73–300 (19) | 19 317 373 | 12 484 199 | 1,55 |
| \|Aut\| > 300 (6) | 4 391 916 | 1 268 483 | 3,46 |
| **alle 95** | **90 366 296** (dlx3: 91 839 363) | **63 985 728** | **1,41** |

- Der Faktor folgt |Aut|. 63 von 95 Spezies haben |Aut| ≤ 72 und tragen 64 % der Knoten; dort bringt Orbital-Fixing 1,09–1,29.
- Die Sweep-Läufe haben kein Zeugenprotokoll (nur die 6 Spezies oben). Lösungszähler der Überlebenden: 1–4 je Spezies, wie erwartet ≥ 1.
- Zählweise: dlx3 (K71_SCHLANK) bricht bei der ersten Spalte mit Größe ≤ 1 ab und zählt anders als die Records des Checkers. Alle Faktoren hier sind in Records-Zählung (Checker).

## 4. Hochrechnung

Knoten × ms/Knoten aus Messung 2 (Segment `n06k2-21` als Maß für alle Spezies). Lean-Kernel mit Mathlib-Faktor 1,2–1,35 wie K71_SCHLANK.

| Variante | Knoten | Lean-Kernel h (ohne / mit Mathlib-Faktor) | con-ron CPU-h | leanchecker h |
|---|---|---|---|---|
| heute (dlx3-Zählung, wie K71_SCHLANK), gepackt | 91 839 363 | 46,5 / 55,8–62,8 | 31,4 | 53,4 |
| heute (Records), gepackt | 90 366 296 | 45,7 / 54,9–61,8 | 30,9 | 52,6 |
| gepackt + Orbital-Fixing | 63 985 728 | 32,4 / 38,9–43,7 | 21,9 | 37,2 |
| ein Nat je Zustand + Orbital-Fixing | 63 985 728 | 28,4 / 34,1–38,3 | 22,4 | 33,6 |

- Palomar (con-ron, `--jobs=2`, 3 600 s): Rest für t = 7 3 989 CPU-s; Bedarf 91 206–93 348 CPU-s; **Faktor 22,9–23,4 zu viel**.
- Comparator (einfädiger Lean-Replay): K7.1 mit OF +133 986 s gegen Gesamtbudget 19 800 s (t ≤ 6 alle Phasen 15 046 s).
- Auftragsziel „≤ 5–10 CPU-h Kernelarbeit“: bestes Ergebnis 21,9 CPU-h con-ron bzw. 28,4 h Lean-Kernel, ohne 5b-1. Nicht erreicht.
- Abbruchregel: (1) beschleunigt, also nicht ausgelöst; (3) liegt mit 1,41 unter 5.

## 5. Einordnung

- Der Engpass ist die Knotenzahl, nicht Kodierung oder Kernel. Kodierung (2,87 ×) und zweiter Kernel (1,5 × con-ron gegen Lean-Kernel) sind im Plan von K71_SCHLANK schon eingerechnet.
- Was fehlt, wäre Symmetrie über den vollen Baum (Isomorphie-Kürzung mit kanonischen Formen, Richtwert 25,5 × auf 6 Spezies) plus ein 5b-1 unter 3 989 CPU-s. Der Richtwert ist ein Argument, kein Messwert; dynamisches Orbital-Fixing erreicht ihn nicht, weil `G_d` ab Tiefe 1 trivial ist.
- 5b-1 allein überschreitet den Rest schon um Faktor 3,1–3,7. Jede Variante von t = 7 braucht also auch dort einen Hebel.

## 6. Belegart und Grenzen

- Messungen 1, 2: je ein Lauf auf einer Maschine (4 Threads, Lean ohne Mathlib); Zeiten schwanken erfahrungsgemäß um 10–20 %.
- Messung 3: Knotenzahlen = Rechnung mit einem Programm (`ofix.c`, mit ASan geprüft); Zeugen unabhängig geprüft (`verify_witness.py`, nur 6 Spezies). Die Korrektheit des Orbital-Fixing selbst ist Argument (vDH 2024 Thm 2/4; Skizze: `G_d` stabilisiert die Nullmenge, weil sie Vereinigung von `G_{d'}`-Bahnen mit `G_d ≤ G_{d'}` ist), kein Lean-Beweis.
- Messung 4: Hochrechnung (C). Annahme: ms/Knoten von `n06k2-21` gilt für alle Spezies; Prüfkosten der Zeugen in Lean nicht enthalten; 5b-1 aus der Regel von Stufe 5b-1.
- In combinatorics-lean ist kein Branch angelegt: alle Lean-Messungen liefen in einem Lake-Projekt im Arbeitsverzeichnis (Quellen im Messgerüst).

## 7. KI-Transparenz (RULES §8)

Messgerüst, Checker-Variante `KSlim`, Orbital-Fixing-Suche, Zeugenprüfung, Hochrechnung und Bericht: Claude Code (Opus). Idee Orbital-Fixing mit Zeugen-Permutation und Bit-Packing-Hygiene: GDR-Screening (laut Auftrag). Idee „Richtwert D0/|Aut|“: Opus. Methode: van Doornmalen & Hojny 2024.

## HANDOVER

```
branch: claude/optimistic-knuth-2ghhi7 (von main c4453f2); commit: siehe PR
target: K7.1 (MDS q = 9, t = 7) in palomar-standard-v1 (con-ron 3600 s, --jobs=2)
live_record: unverändert (kein Suchlauf nach CA-Zellen)
run_log (letzte 3, unverändert): STAERKE5-FLOCK-TRANSPORT; MDS-P11-KREISTEILUNGSPHASEN; LEAN-DIAGONALE-STUFE1
gate_status: sha256sum -c verifiers/SHA256SUMS OK; git diff main -- verifiers/ leer; test_verifiers 23/23
files: 21 neu (Bericht; scripts/fernziel/k71_verdichtung_diagnose_opus/, 20 Dateien) / 0 geändert / geschützte Pfade leer
deviations: RUN_LOG, STATUS, THEOREMS nicht geändert (Auftrag); kein combinatorics-lean-Branch (Lean-Messung lokal);
  GDR-PDF nicht gelesen (nicht in main); Lean ohne Mathlib; Budget ≈ 25 Thread-h Rechnung (geschätzt, nicht gemessen)
results:
  (1) µs/Op 13 000 Bit: Lean 20,0, con-ron 15,0, NanoDa 15,0, leanchecker 18,8 (Messung); NanoDa Stack-Überlauf bei 10⁵ Tiefe
  (2) ms/Knoten gepackt 1,82 (Lean) / 1,23 (con-ron); ein Nat je Zustand 1,60 / 1,26 (Messung)
  (3) 95 Spezies: 90 366 296 → 63 985 728 Knoten, Faktor 1,41 (Rechnung, 1 Programm); 6 Spezies 1,54; 0 fehlerhafte Zeugen
  (4) t = 7: 91 206–93 348 CPU-s gegen 3 989 CPU-s Rest: Faktor 22,9–23,4 (C); Urteil: passt nicht
unverified: Orbital-Fixing-Korrektheit (Argument, vDH Thm 2/4); Richtwert D0/|Aut| (Argument);
  Zeugenprüfkosten in Lean (nicht gemessen); ms/Knoten aus einer Spezies übertragen (C); 5b-1-Regel (C)
repro: cd scripts/fernziel/k71_verdichtung_diagnose_opus && WORK=… TC=… TC437=… ./run_all.sh > output.txt 2>&1;
  python3 ref_filter.py output.txt | diff - referenz.txt; sha256sum -c SHA256SUMS (referenz.txt ad76e92b…136f0f)
decision_question: Wie weiter mit t = 7 bei Palomar?
  A) t ≤ 6 einreichen, t = 7 außerhalb (CI/lokal): 3 211 CPU-s; Vorhersage passt; Tabelle §4 Zeile 3: 21,9 CPU-h con-ron
  B) Betreiber-Absprache für höhere Kappe: Bedarf ≈ 91 000–93 000 CPU-s ≈ 26 CPU-h; Vorhersage offen
  C) Isomorphie-Kürzung über den vollen Baum erforschen: Knoten ≈ 90,4 Mio./25,5 ≈ 3,5 Mio. → ≈ 4 360 CPU-s > 3 989 (ohne 5b-1); Vorhersage passt nicht ohne Hebel für 5b-1
```
