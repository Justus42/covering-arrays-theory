# K7.1: Gibt es kurze Unmöglichkeitszertifikate? (LP/Farkas)

21.12.2026 · Opus · Branch `claude/k71-farkas` · Rechnungen: [`scripts/fernziel/k71_farkas/`](../../scripts/fernziel/k71_farkas/) (`run_all.sh`, `output.txt`, `SHA256SUMS`, `certs/`)

Grundlage: [`LEAN_MDS_Q9_BAUPLAN_OPUS.md`](LEAN_MDS_Q9_BAUPLAN_OPUS.md) §2.4 und §4.4; Kette [`MDS_Q9_T7_OPUS.md`](MDS_Q9_T7_OPUS.md) mit [`scripts/fernziel/mds_q9_t7/`](../../scripts/fernziel/mds_q9_t7/) (unverändert benutzt: `cand2.c`, `species4.py`, `sym.py`, `nautyutil.py`). THEOREMS, RUN_LOG, STATUS, FERNZIEL sind nicht geändert (Auftrag).

## Ergebnis in Kürze

**Die LP-Relaxation ist für alle 96 Spezies zulässig, auch für alle 88 Spezies ohne Lösung.** Einen Farkas-Vektor gibt es also für keine Spezies. Für K7.1 fällt damit der Weg „ein kurzes LP-Zertifikat je Spezies“ weg.

- Das LP je Spezies: `A x = 1`, `0 ≤ x ≤ 1`. Dabei sind die Zeilen die 12 960 offenen 3-Muster und die Spalten die 17 010–23 328 Kandidaten. `x ≤ 1` folgt aus `A x = 1`, weil jede Spalte 20 Einsen hat.
- Die Zulässigkeit ist **exakt** belegt (Belegart A, Rechnung). Je Spezies gibt es einen rationalen Punkt `x ≥ 0` mit `A x = 1` (Datei `certs/<i>.json.gz`).
- `verify.py` prüft diese Punkte unabhängig, in reiner Python-Arithmetik mit `Fraction`, ohne `cand2`, ohne Bahnen und ohne LP-Löser. Für jedes Wort wird geprüft, dass es ein Kandidat ist, also mit jedem Wort von `X` höchstens 2 Übereinstimmungen hat. Jedes offene Muster hat die Summe genau 1, und kein von `X` getroffenes Muster wird getroffen.
- Ergebnis: 96 von 96 bestätigt. Drei Negativkontrollen (Gewicht verdoppelt, Eintrag gestrichen, Nicht-Kandidat) werden abgelehnt.
- Kontrolle (Schritt 4): Die 8 Spezies mit Lösungen sind zulässig, wie verlangt. Bei ihnen ist `|Aut(X)|` 432–31 104, die Nenner haben 1–7 Stellen. Bei den 88 anderen ist `|Aut(X)|` 4–2592, die Nenner haben 2–502 Stellen. Das LP trennt die beiden Gruppen nicht.
- **Rechenzeit:** Mit Reduktion auf Bahnen unter `Aut(X)` braucht HiGHS-Simplex 0,0–219 s je Spezies und zusammen **647 s**. Das exakte Nachrechnen kostet zusammen 92 s, `verify.py` rund 2,5 min für alle 96.
- Ohne Symmetrie war das volle LP für `EWmax4:21` (12 960 × 19 132) mit Simplex und mit IPM nach 27 min noch nicht fertig (abgebrochen). Das passt zum 900-s-Abbruch aus dem Bauplan.
- **Verschärfungen (Schritt 3):**
  - Die Gleichung für die Schichtzerlegung in 8 Schichten bringt beweisbar nichts (§3.1).
  - Natürliche Paritätsschnitte sind leer, weil alle Zählungen gerade sind (§3.2).
  - Gierige Cliquen-Schnitte im Konfliktgraphen finden für `EWmax4:21` in 20 Runden 1–14 verletzte Cliquen je Runde. Das LP bleibt zulässig, danach findet die Separation nichts mehr (§3.3).
  - Fixiert man eine Wurzelzeile (Tiefe 1), schrumpft das LP kaum, denn `Stab(r)` ist fast trivial. Diese LPs waren nach 28 min nicht gelöst (§3.4).
  - **Keine Verschärfung trägt.**
- **Folgen für den Lean-Plan:** K7.1 bleibt beim Suchbaum-Checker (§4.4 des Bauplans). Stufe 5a kann den LP-Zweig streichen. Ein LP-gestützter Baum (Farkas-Blätter in Tiefe ≥ 2) ist nicht ausgeschlossen, aber auch nicht belegt (§4).

## 1. Aufbau

| Schritt | Programm | Inhalt |
|---|---|---|
| Eingabe | `../mds_q9_t7/species4.py`, `cand2.c` (unverändert) | 96 Spezies `X` (`species4.json`, SHA-256 `f234b1d5…eebba`, gleiche Zahlen wie in der Kette: 74 + 22, Kandidaten 17 010–23 328, Summe 1 770 378) |
| Matrix | `build.py` | Zeilen: 3-Muster auf den 20 3-Mengen von 6 Spalten, die `X` nicht trifft (je 12 960); Spalten: Kandidaten; je Spalte 20 Einsen |
| Bahnen | `orbit.py` | `G = Aut(X)` (nauty-Erzeuger aus `sym.word_actions`); Bahnen auf Kandidaten und Mustern. Die Zahl der Musterbahnen stimmt mit den „Spaltenbahnen“ der Kette überein (z. B. 1692 bei `EWmax4:21`, 4 bei `desarg:…/-0`) |
| Bahnen-LP | `olp.py` | Variable `z_O` je Kandidatenbahn, Gleichung `Σ_O a_PO z_O = 1` je Musterbahn `P`, `a_PO = #{c ∈ O : c trifft p_P}` |
| exakt | `exact.py` (python-flint) | Träger der HiGHS-Lösung, Gleichungssystem exakt per `rref` gelöst, `z ≥ 0` und alle Gleichungen exakt geprüft |
| Zertifikat | `cert.py` | `x_c = z_{O(c)}` je Kandidat als (Wort, Zähler, Nenner), gzip |
| Prüfung | `verify.py`, `neg.py` | unabhängig, siehe oben |
| Schnitte | `cuts.py`, `branch1.py` | §3 |
| volles LP | `lp.py` | ohne Symmetrie (nur der abgebrochene Vergleichslauf, nicht in `run_all.sh`) |

**Warum Bahnen genügen.** Das LP ist `G`-invariant. Ist `x` zulässig, dann auch der Mittelwert `x̄ = |G|⁻¹ Σ_g g·x`. Dieser ist auf Kandidatenbahnen konstant und erfüllt das Bahnen-LP. Umgekehrt liefert jede Lösung `z` des Bahnen-LP mit `x_c = z_{O(c)}` eine Lösung des vollen LP. Der Koeffizient `a_PO` hängt nicht von der Wahl des Vertreters `p_P` ab. Für die Aussage selbst braucht man das Argument nicht: `verify.py` prüft den gehobenen Punkt auf der vollen Matrix.

## 2. Ergebnis je Spezies

„Lösungen (Kette)“: `U-Vertreter > 0` in `mds_q9_t7/output.txt`. „Träger“: Kandidaten mit `x_c > 0`. „Nenner“: Stellenzahl des größten Nenners im exakten Punkt. „Zertifikat“: Größe von `certs/<i>.json.gz`. Alle 96 Dateien zusammen sind 10,4 MB groß, die größte 0,77 MB.

| # | Spezies | Lösungen (Kette) | Kandidaten | \|Aut(X)\| | Bahnen-LP (Muster × Kandidaten) | LP | Simplex s | Träger | Nenner (Stellen) | Zertifikat (Bytes, gz) |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | `desarg:0:81-82-83/-0` | ja | 18144 | 5184 | 4 × 4 | zulässig | 0.0 | 5184 | 1 | 15712 |
| 1 | `desarg:0:81-82-83/-6` | ja | 23328 | 31104 | 2 × 3 | zulässig | 0.0 | 15552 | 2 | 42959 |
| 2 | `hall:0:0-9-18/-0` | nein | 18480 | 48 | 291 × 395 | zulässig | 0.06 | 10008 | 46 | 59431 |
| 3 | `hall:0:0-9-18/-6` | nein | 19728 | 288 | 55 × 86 | zulässig | 0.0 | 10872 | 9 | 43851 |
| 4 | `hall:0:0-9-27/-1` | nein | 19360 | 64 | 234 × 306 | zulässig | 0.03 | 10464 | 34 | 52312 |
| 5 | `hall:0:0-9-27/-6` | nein | 18736 | 48 | 290 × 401 | zulässig | 0.06 | 9856 | 45 | 59337 |
| 6 | `hall:90:81-82-83/-0` | nein | 18144 | 2592 | 8 × 8 | zulässig | 0.0 | 7776 | 2 | 28709 |
| 7 | `hall:90:81-82-84/-1` | ja | 19440 | 3888 | 7 × 6 | zulässig | 0.0 | 5832 | 1 | 20184 |
| 8 | `dualhall:0:0-9-18/-0` | nein | 18704 | 32 | 432 × 592 | zulässig | 0.19 | 10016 | 65 | 70426 |
| 9 | `dualhall:0:0-9-18/-6` | nein | 19680 | 384 | 45 × 63 | zulässig | 0.0 | 10848 | 7 | 41283 |
| 10 | `dualhall:0:0-9-27/-1` | nein | 19008 | 48 | 291 × 405 | zulässig | 0.06 | 10128 | 46 | 60821 |
| 11 | `dualhall:81:0-1-2/-0` | ja | 17928 | 432 | 38 × 45 | zulässig | 0.0 | 10152 | 5 | 39423 |
| 12 | `dualhall:81:0-1-2/-6` | ja | 20736 | 2592 | 9 × 16 | zulässig | 0.0 | 9072 | 2 | 32570 |
| 13 | `dualhall:81:0-1-3/-1` | ja | 20160 | 576 | 34 × 36 | zulässig | 0.0 | 11808 | 4 | 41428 |
| 14 | `dualhall:81:0-1-3/-6` | ja | 18504 | 432 | 38 × 48 | zulässig | 0.0 | 9288 | 7 | 37701 |
| 15 | `hughes:0:2-10-18/-0` | nein | 18360 | 108 | 134 × 176 | zulässig | 0.01 | 10098 | 20 | 46945 |
| 16 | `hughes:0:2-10-35/-1` | nein | 19476 | 72 | 198 × 273 | zulässig | 0.02 | 10152 | 28 | 51605 |
| 17 | `hughes:0:2-10-35/-3` | nein | 18432 | 72 | 190 × 261 | zulässig | 0.02 | 9972 | 29 | 52356 |
| 18 | `hughes:0:2-10-35/-4` | nein | 19872 | 144 | 104 × 160 | zulässig | 0.01 | 9540 | 13 | 43539 |
| 19 | `hughes:0:2-35-43/-2` | nein | 18630 | 324 | 55 × 66 | zulässig | 0.0 | 12366 | 9 | 51246 |
| 20 | `hughes:0:2-35-43/-3` | nein | 18630 | 36 | 372 × 522 | zulässig | 0.12 | 9990 | 58 | 66895 |
| 21 | `hughes:0:35-43-51/-3` | nein | 17928 | 432 | 38 × 45 | zulässig | 0.0 | 11016 | 6 | 44057 |
| 22 | `hughes:0:35-43-59/-4` | nein | 20160 | 288 | 62 × 70 | zulässig | 0.0 | 12096 | 8 | 47094 |
| 23 | `hughes:13:3-15-18/-0` | nein | 18798 | 6 | 2200 × 3154 | zulässig | 60.66 | 9773 | 334 | 477994 |
| 24 | `hughes:13:3-15-18/-6` | nein | 19332 | 36 | 380 × 582 | zulässig | 0.12 | 9666 | 59 | 63772 |
| 25 | `hughes:13:3-15-34/-1` | nein | 19272 | 8 | 1692 × 2418 | zulässig | 16.79 | 9964 | 251 | 286725 |
| 26 | `hughes:13:3-15-34/-3` | nein | 18570 | 6 | 2202 × 3113 | zulässig | 48.22 | 9816 | 342 | 463605 |
| 27 | `EWmax5:0/-0` | nein | 18594 | 36 | 380 × 526 | zulässig | 0.13 | 10098 | 57 | 60398 |
| 28 | `EWmax5:0/-1` | nein | 18468 | 18 | 720 × 1026 | zulässig | 1.01 | 9702 | 112 | 93037 |
| 29 | `EWmax5:1/-0` | nein | 18306 | 108 | 134 × 176 | zulässig | 0.01 | 10368 | 19 | 48368 |
| 30 | `EWmax5:2/-0` | nein | 18144 | 108 | 128 × 172 | zulässig | 0.01 | 10098 | 16 | 48954 |
| 31 | `EWmax5:3/-0` | nein | 18144 | 108 | 128 × 172 | zulässig | 0.01 | 10098 | 17 | 49457 |
| 32 | `EWmax5:4/-0` | nein | 19440 | 162 | 84 × 120 | zulässig | 0.01 | 9720 | 12 | 44018 |
| 33 | `EWmax5:4/-2` | nein | 18630 | 324 | 50 × 62 | zulässig | 0.0 | 10692 | 7 | 43616 |
| 34 | `EWmax5:4/-3` | nein | 17766 | 108 | 128 × 169 | zulässig | 0.01 | 10044 | 17 | 46802 |
| 35 | `EWmax5:5/-2` | nein | 17820 | 324 | 50 × 59 | zulässig | 0.0 | 10368 | 8 | 41990 |
| 36 | `EWmax5:5/-3` | nein | 17388 | 108 | 128 × 166 | zulässig | 0.01 | 9990 | 17 | 46666 |
| 37 | `EWmax5:6/-2` | ja | 17010 | 5832 | 5 × 5 | zulässig | 0.0 | 11664 | 2 | 35227 |
| 38 | `EWmax5:8/-0` | nein | 18216 | 72 | 192 × 260 | zulässig | 0.02 | 10224 | 29 | 52279 |
| 39 | `EWmax5:8/-2` | nein | 18360 | 108 | 135 × 177 | zulässig | 0.01 | 10260 | 20 | 47751 |
| 40 | `EWmax5:9/-0` | nein | 17802 | 36 | 372 × 501 | zulässig | 0.12 | 10008 | 56 | 63436 |
| 41 | `EWmax5:9/-2` | nein | 18900 | 54 | 246 × 350 | zulässig | 0.04 | 9828 | 38 | 53165 |
| 42 | `EWmax5:10/-0` | nein | 17784 | 72 | 192 × 253 | zulässig | 0.02 | 10224 | 29 | 52059 |
| 43 | `EWmax5:10/-2` | nein | 19170 | 108 | 135 × 184 | zulässig | 0.01 | 10206 | 21 | 48046 |
| 44 | `EWmax5:11/-0` | nein | 17514 | 36 | 372 × 494 | zulässig | 0.12 | 9972 | 59 | 64052 |
| 45 | `EWmax5:12/-0` | nein | 17640 | 36 | 360 × 490 | zulässig | 0.12 | 9756 | 55 | 63582 |
| 46 | `EWmax5:13/-0` | nein | 18900 | 54 | 258 × 356 | zulässig | 0.04 | 10476 | 39 | 57214 |
| 47 | `EWmax5:13/-3` | nein | 17739 | 54 | 256 × 335 | zulässig | 0.04 | 10314 | 41 | 57472 |
| 48 | `EWmax5:14/-3` | nein | 17550 | 108 | 134 × 169 | zulässig | 0.01 | 10368 | 20 | 47763 |
| 49 | `EWmax5:15/-3` | nein | 18036 | 108 | 134 × 174 | zulässig | 0.01 | 10260 | 20 | 47400 |
| 50 | `EWmax5:16/-0` | nein | 18630 | 162 | 95 × 121 | zulässig | 0.0 | 11097 | 14 | 48210 |
| 51 | `EWmax5:16/-3` | nein | 17847 | 54 | 256 × 338 | zulässig | 0.04 | 10314 | 41 | 58010 |
| 52 | `EWmax5:17/-0` | nein | 18900 | 108 | 135 × 182 | zulässig | 0.01 | 10314 | 20 | 48207 |
| 53 | `EWmax5:17/-3` | nein | 17658 | 108 | 134 × 170 | zulässig | 0.01 | 10314 | 20 | 47677 |
| 54 | `EWmax5:18/-0` | nein | 19092 | 12 | 1104 × 1604 | zulässig | 3.45 | 9816 | 171 | 184671 |
| 55 | `EWmax5:18/-3` | nein | 17982 | 12 | 1104 × 1509 | zulässig | 3.02 | 9816 | 172 | 143688 |
| 56 | `EWmax5:19/-0` | nein | 19284 | 12 | 1104 × 1619 | zulässig | 3.48 | 9774 | 172 | 180174 |
| 57 | `EWmax5:19/-3` | nein | 18306 | 12 | 1104 × 1537 | zulässig | 3.53 | 9792 | 171 | 172265 |
| 58 | `EWmax5:20/-0` | nein | 18117 | 54 | 256 × 342 | zulässig | 0.05 | 10206 | 40 | 58052 |
| 59 | `EWmax5:21/-0` | nein | 17982 | 108 | 134 × 173 | zulässig | 0.01 | 10368 | 21 | 50263 |
| 60 | `EWmax5:22/-0` | nein | 18171 | 54 | 256 × 343 | zulässig | 0.04 | 10071 | 39 | 58046 |
| 61 | `EWmax5:23/-0` | nein | 18408 | 12 | 1104 × 1545 | zulässig | 2.84 | 9840 | 169 | 154341 |
| 62 | `EWmax5:24/-0` | nein | 18456 | 12 | 1104 × 1549 | zulässig | 2.64 | 9792 | 170 | 151407 |
| 63 | `EWmax5:25/-0` | nein | 18474 | 12 | 1119 × 1559 | zulässig | 3.11 | 9858 | 168 | 157376 |
| 64 | `EWmax5:26/-3` | nein | 17955 | 54 | 255 × 339 | zulässig | 0.05 | 10341 | 42 | 57944 |
| 65 | `EWmax5:27/-3` | nein | 17739 | 18 | 732 × 992 | zulässig | 0.98 | 10089 | 119 | 99526 |
| 66 | `EWmax5:28/-3` | nein | 17631 | 54 | 255 × 334 | zulässig | 0.05 | 10233 | 41 | 57231 |
| 67 | `EWmax5:29/-1` | nein | 17694 | 36 | 372 × 498 | zulässig | 0.14 | 10008 | 57 | 68631 |
| 68 | `EWmax5:30/-1` | nein | 17775 | 18 | 732 × 994 | zulässig | 1.01 | 10089 | 118 | 103952 |
| 69 | `EWmax5:31/-1` | nein | 17667 | 18 | 732 × 988 | zulässig | 1.03 | 10089 | 120 | 108112 |
| 70 | `EWmax5:32/-1` | nein | 17748 | 36 | 372 × 500 | zulässig | 0.11 | 10008 | 57 | 65905 |
| 71 | `EWmax5:33/-0` | nein | 17703 | 18 | 732 × 990 | zulässig | 0.95 | 10089 | 122 | 105700 |
| 72 | `EWmax5:34/-0` | nein | 17784 | 144 | 96 × 127 | zulässig | 0.01 | 10080 | 15 | 46737 |
| 73 | `EWmax5:35/-0` | nein | 18594 | 6 | 2202 × 3117 | zulässig | 46.52 | 9813 | 341 | 492420 |
| 74 | `EWmax4:0` | nein | 19224 | 54 | 255 × 361 | zulässig | 0.05 | 10287 | 40 | 59663 |
| 75 | `EWmax4:1` | nein | 19752 | 24 | 612 × 823 | zulässig | 0.39 | 10608 | 83 | 82562 |
| 76 | `EWmax4:2` | nein | 17892 | 18 | 720 × 994 | zulässig | 0.79 | 9666 | 109 | 96366 |
| 77 | `EWmax4:3` | nein | 18018 | 18 | 720 × 1001 | zulässig | 0.84 | 9666 | 112 | 97665 |
| 78 | `EWmax4:4` | nein | 17892 | 18 | 720 × 994 | zulässig | 0.81 | 9666 | 110 | 93566 |
| 79 | `EWmax4:5` | nein | 17640 | 18 | 720 × 980 | zulässig | 0.77 | 9666 | 110 | 94157 |
| 80 | `EWmax4:6` | nein | 17640 | 72 | 190 × 251 | zulässig | 0.02 | 10008 | 29 | 51074 |
| 81 | `EWmax4:7` | nein | 17514 | 72 | 190 × 251 | zulässig | 0.02 | 10188 | 30 | 51409 |
| 82 | `EWmax4:8` | nein | 18144 | 72 | 198 × 255 | zulässig | 0.02 | 10368 | 29 | 52404 |
| 83 | `EWmax4:9` | nein | 18144 | 72 | 190 × 257 | zulässig | 0.02 | 10080 | 27 | 51777 |
| 84 | `EWmax4:10` | nein | 18144 | 72 | 198 × 255 | zulässig | 0.02 | 10584 | 32 | 52837 |
| 85 | `EWmax4:11` | nein | 18144 | 72 | 190 × 257 | zulässig | 0.02 | 9972 | 28 | 51115 |
| 86 | `EWmax4:12` | nein | 17934 | 6 | 2160 × 2989 | zulässig | 35.37 | 9648 | 338 | 376419 |
| 87 | `EWmax4:13` | nein | 17976 | 6 | 2160 × 2996 | zulässig | 47.37 | 9648 | 337 | 390105 |
| 88 | `EWmax4:14` | nein | 17724 | 6 | 2160 × 2954 | zulässig | 49.43 | 9648 | 336 | 397921 |
| 89 | `EWmax4:15` | nein | 17808 | 6 | 2160 × 2968 | zulässig | 37.62 | 9648 | 339 | 402910 |
| 90 | `EWmax4:16` | nein | 17864 | 4 | 3240 × 4466 | zulässig | 257.98 | 9604 | 502 | 770239 |
| 91 | `EWmax4:17` | nein | 17920 | 8 | 1656 × 2240 | zulässig | 12.69 | 9848 | 260 | 267400 |
| 92 | `EWmax4:18` | nein | 17794 | 8 | 1638 × 2237 | zulässig | 12.07 | 9716 | 256 | 262065 |
| 93 | `EWmax4:19` | nein | 18900 | 36 | 380 × 537 | zulässig | 0.13 | 10053 | 60 | 67277 |
| 94 | `EWmax4:20` | nein | 18720 | 72 | 190 × 264 | zulässig | 0.02 | 9972 | 29 | 53167 |
| 95 | `EWmax4:21` | nein | 19132 | 8 | 1692 × 2400 | zulässig | 12.22 | 9948 | 251 | 289581 |

Zusammen: 8 Spezies mit Lösungen, LP zulässig (exakt) 96 von 96. Simplex zusammen 647 s im ersten Lauf und 670 s im Reproduktionslauf (dort parallel zu drei Tiefe-1-LPs).

## 3. Verschärfungen (Schritt 3)

### 3.1 Schichtzerlegung in 8 Schichten: kein Gewinn (Argument, B)

Man nimmt die Schicht `s ∈ {1, …, 8}` als zweite Koordinate dazu: Variablen `x_{c,s}`. Dazu kommen die Gleichungen der Stärke 3 mit der neuen Spalte. Für jedes 2-Muster `Q` auf den alten Spalten und jede Schicht `s` gilt `Σ_{c ∋ Q} x_{c,s} = 1`.

Sei `x` zulässig für das einfache LP. Setze `x_{c,s} = x_c / 8`. Dann gelten die alten Gleichungen. Für die neuen summiert man die 3-Muster-Gleichungen über die dritte Spalte: Von den 9 Fortsetzungen eines 2-Musters ist genau eine von `X` getroffen, weil `X` Stärke 2 und Index 1 hat. Also gilt `Σ_{c ∋ Q} x_c = 8`, und damit `Σ_{c ∋ Q} x_{c,s} = 1`.

Das Schicht-LP ist also genau dann zulässig, wenn das einfache LP zulässig ist. Das Mitteln über `S_8` auf den Schichten genügt.

### 3.2 Paritäts- und Zählschnitte: leer (Argument, B)

Ein {0, ½}-Schnitt aus einer Mustermenge `R` hat die Form `Σ_{c : |c ∩ R| ungerade} x_c ≥ 1` und braucht `|R|` ungerade. Die natürlichen Musterfamilien haben aber gerade Größe:
- alle offenen Muster einer 3-Menge: 648;
- dieselben mit einem festen Wert in einer Spalte: 72;
- mit festen Werten in zwei Spalten: 8.

Die Zählgleichungen selbst sind schon Folgen von `A x = 1`:
- Summe aller Gleichungen geteilt durch 20 ergibt `Σ x = 648`;
- die 2-Muster-Zählung aus §3.1 ergibt 8.

Eine systematische {0, ½}-Separation über beliebige `R` habe ich nicht gerechnet.

### 3.3 Cliquen-Schnitte: tragen nicht (Rechnung, A für das Gerechnete)

Zwei Kandidaten stehen in Konflikt, wenn sie ein 3-Muster teilen. Für jede Clique `K` gilt dann `Σ_{c ∈ K} x_c ≤ 1`. Separiert wird gierig, von jedem der 3000 schwersten Trägerknoten aus, nur im Träger. Cliquen, deren Elemente ein gemeinsames Muster haben, sind schon Gleichungen und zählen nicht. Die Schnitte werden über `G` gemittelt und ins Bahnen-LP aufgenommen.

Ergebnis für `EWmax4:21` (`cuts.py 30 95`, höchstens 30 Runden, 100 s):

| Runde | Träger | verletzte Cliquen | größtes Gewicht |
|---|---|---|---|
| 0 | 9948 | 12 | 1.1252 |
| 1 | 10052 | 11 | 1.0662 |
| 2 | 10096 | 14 | 1.0968 |
| 3 | 10128 | 10 | 1.2390 |
| 4 | 10164 | 8 | 1.0262 |
| 5 | 10176 | 6 | 1.0443 |
| 6 | 10172 | 5 | 1.0140 |
| 7 | 10184 | 5 | 1.0042 |
| 8 | 10200 | 5 | 1.0448 |
| 9 | 10220 | 2 | 1.0017 |
| 10 | 10220 | 1 | 1.0006 |
| 11 | 10236 | 1 | 1.0005 |
| 12 | 10220 | 1 | 1.0006 |
| 13 | 10228 | 1 | 1.0003 |
| 14 | 10228 | 1 | 1.0004 |
| 15 | 10236 | 1 | 1.0002 |
| 16 | 10228 | 1 | 1.0005 |
| 17 | 10236 | 1 | 1.0003 |
| 18 | 10236 | 1 | 1.0003 |
| 19 | 10244 | 1 | 1.0002 |
| 20 | 10220 | 0 | 0.0000 |

Nach Runde 20 ist das LP weiter zulässig, und die gierige Separation findet keinen verletzten Schnitt mehr. Für `EWmax5:6/-2` (mit Lösungen) gibt es schon in Runde 0 keinen. Eine exakte Separation, also größte gewichtete Clique im Konfliktgraphen, habe ich nicht gerechnet.

### 3.4 Tiefe 1: Wurzelzeile fixieren (Rechnung, unvollständig)

Die Kette verzweigt an einer Wurzelspalte `c0` über die Vertreter `r` der Zeilen durch `c0`, insgesamt 4–23 je Spezies (`sym.root_reduction`). Sind alle LPs mit `x_r = 1` unzulässig, dann reichen etwa 550 Farkas-Vektoren statt 1,32·10⁸ Knoten.

Messung (`branch1.py`):
- Gemittelt wird über `H ≤ Stab_G(r)`, erzeugt von 60 zufälligen Schreier-Erzeugern.
- `Stab_G(r)` ist praktisch trivial: Die Kandidatenbahnen von `G` sind fast regulär, bei `desarg:…/-0` sind es 4 Bahnen auf 18 144 Kandidaten bei `|G| = 5184`.
- Damit hat das LP volle Größe, 12 960 × 18 144 bzw. 12 960 × 19 132.
- Mit Zeitgrenze 600 s war keines fertig, auch ohne Zeitgrenze nach 28 min nicht (Tabelle).

| Spezies | Vertreter `r` | LP unter `H` (Muster × Kandidaten) | Löser | Ergebnis |
|---|---|---|---|---|
| `desarg:0:81-82-83/-0` (Gruppenordnung 5184, mit Lösungen) | 0 | 12 960 × 18 144 | HiGHS-Standard | 600 s Zeitgrenze, nicht fertig |
| `hall:90:81-82-83/-0` (Gruppenordnung 2592) | 0 | 12 960 × 18 144 | HiGHS-Standard | 640 s Zeitgrenze, nicht fertig |
| `EWmax4:21` (Gruppenordnung 8) | 709 | 12 960 × 19 132 | HiGHS-Standard | 618 s Zeitgrenze, nicht fertig |
| `EWmax4:21` | 709 | 12 960 × 19 132 | IPM bzw. Simplex | nach 28 min ohne Ergebnis abgebrochen (zwei Läufe) |
| `hall:90:81-82-83/-0` | 0 | 12 960 × 18 144 | IPM | nach 28 min ohne Ergebnis abgebrochen |

Die drei Läufe ohne Zeitgrenze liefen parallel auf 4 Threads. Protokoll: [`branch1_output.txt`](../../scripts/fernziel/k71_farkas/branch1_output.txt). Die Bahnenzahl unter `H` ist gleich der Zahl der Muster bzw. Kandidaten, die Reduktion bringt also nichts. Ob diese LPs zulässig sind, ist offen.

Ein Tiefe-1-Test kostet also je Vertreter Stunden (Schätzung, C). Für alle Spezies wären das etwa 550 LPs ohne nutzbare Symmetrie. Das passt nicht in „kurz prüfen“ und ist nicht gerechnet.

## 4. Folgen für den Lean-Plan

1. **Bauplan §2.4 ist entschieden:** Die LP-Relaxation ist für keine Spezies unzulässig, also gibt es kein Farkas-Zertifikat aus ≈ 13 000 Zahlen. Die offene Frage „ob die Relaxation überhaupt unzulässig ist“ ist mit **nein** beantwortet, exakt und unabhängig geprüft.
2. **Stufe 5a** braucht den LP/Farkas-Zweig nicht mehr. Es bleibt der Kernel-Messpunkt für den Suchbaum-Checker (§4.4), mit der Hochrechnung 11–37 CPU-Stunden mit Wurzel-Symmetrie bzw. 2–9 CPU-Tage ohne (C, unverändert).
3. **Einfache Verschärfungen tragen nicht** (§3.1–3.3). Der Rückfall auf LRAT (`cake_lpr`) bleibt, wie im Bauplan, die einzige Alternative zum Suchbaum-Checker.
4. **Offen (nicht belegt):** Ein Hybrid wäre ein DLX-Baum, dessen Blätter ab Tiefe 2–3 Farkas-Zertifikate sind statt vollständiger Teilbäume. Dagegen spricht die gemessene Größe der Tiefe-1-LPs: kaum Symmetrie, kein Ergebnis nach 28 min. Für den Kernel wäre zudem je Blatt ein Vektor aus 12 960 Zahlen gegen ≈ 20 000 Spalten zu prüfen, also ≈ 4·10⁵ Operationen. Ein Blatt lohnt also erst, wenn es grob mehr als 10³ DLX-Knoten ersetzt (Schätzung, C). Ob die Relaxation in Tiefe 2–3 unzulässig wird, ist nicht gemessen.
5. Die Zulässigkeitspunkte (`certs/`) sind für Lean nicht gedacht. Sie belegen nur das negative Ergebnis.

## 5. Laufprotokoll (Pflichtfelder)

| Feld | Wert |
|---|---|
| Datum/Phase | 21.12.2026, Fernziel MDS `q = 9`, Lean-Stufe 5a (Erkundung K7.1) |
| Lauf-ID | `K71-FARKAS` |
| Zielzelle | kein CA; LP-Relaxation der Überdeckung `(6, 9², 5) → (7, 9³, 5)`, 96 Spezies |
| Modus | Bahnen-LP (HiGHS 1.16.1, dualer Simplex), exakt mit python-flint, Prüfung mit `Fraction` |
| Parameter/Seed | keine Zeitgrenze im Hauptlauf; `cuts.py` höchstens 30 Runden (Ende nach Runde 20); `branch1.py` Seed 1, 60 Schreier-Erzeuger, 600 s je LP |
| Hardware | Intel Xeon @ 2,10 GHz, 4 Threads, 16 GB; HiGHS 1.16.1, python-flint 0.9.0, scipy 1.18.1, numpy 2.5.3, nauty 2.8 |
| Laufzeit | Simplex 647 s, exakt 92 s, Prüfung ≈ 150 s; `run_all.sh` gesamt 1130 s (Wanduhr, Reproduktionslauf; Zertifikate byte-gleich zum Erstlauf) |
| Bestwert | 96/96 LP zulässig, 0 Farkas-Zertifikate |
| Belegart | Rechnung, exakt und unabhängig geprüft (A): „LP-Relaxation zulässig“ für alle 96 Spezies; Verschärfungen §3.1/3.2 Argument (B), §3.3 Rechnung für eine Spezies, §3.4 nicht fertig |

Vorschlag für die Kurzzeile in `docs/RUN_LOG.md` (nicht eingetragen, Auftrag):
`2026-12-21 | K71-FARKAS | LP-Relaxation K7.1, 96 Spezies 4-MOLS(9) | alle 96 zulässig (exakt, verify.py), 0 Farkas-Zertifikate; Schicht-/Paritäts-/Cliquen-Schnitte tragen nicht | A (Rechnung) / B (§3.1–3.2) | K71_FARKAS_OPUS.md`

## HANDOVER

```
branch: claude/k71-farkas
commit: siehe PR
target: K7.1 (4-MOLS(9) -> (7,9^3,5)): LP-Relaxation A x = 1, 0 <= x <= 1 je Spezies; Farkas-Zertifikat?
ergebnis: LP zulässig für 96/96 Spezies (88 ohne Lösung eingeschlossen) -> kein Farkas-Zertifikat; Kontrolle 8 mit
  Lösungen zulässig; Bahnen-LP (Aut(X)) Simplex 647 s gesamt, max 219 s; exakt (flint) + unabhängig (Fraction) geprüft
live_record: keiner (kein CA)
run_log (letzte 3, unverändert): KORREKTUR-V1-V3 | LEMMA-Z-KUGELBLOCK | LEAN-MDS-Q9-BAUPLAN (RUN_LOG nicht geändert, Auftrag)
gate_status: verifiers SHA 3/3 OK, test_verifiers 23/23, git diff origin/main -- verifiers/ leer; kein Array
files: neu docs/fernziel/K71_FARKAS_OPUS.md, scripts/fernziel/k71_farkas/ (16 Dateien + certs/ 96 Dateien,
  10,4 MB, größte 0,77 MB) / geaendert keine / geschuetzte Pfade: leer; mds_q9_t7 unverändert
deviations: keine Farkas-Vektoren (es gibt keine); Tiefe-1-LPs (branch1.py) nach 600 s bzw. 28 min ohne Ergebnis
  abgebrochen; volles LP ohne Symmetrie nach 27 min abgebrochen; {0,1/2}- und exakte Cliquen-Separation nicht
  gerechnet; Budget: Erstlauf ca. 25 min Rechnung, Repro run_all.sh 1130 s, gesamt ca. 3 h Wanduhr
unverified: §3.1 Schicht-LP = einfaches LP (Argument, B); §3.2 Paritätsschnitte leer (Argument, nur natürliche
  Familien, B); Kosten Tiefe-1-Test "Stunden je Vertreter" (C); Hybrid-Baum mit Farkas-Blättern ab Tiefe 2-3 (C, offen)
repro: cd scripts/fernziel/k71_farkas && ./run_all.sh > output.txt 2>&1
  (certs byte-gleich; sha256sum certs/*.json.gz | sha256sum = 5afa3130e7ac58484c5d9fd0463ba5f02d2feaefd1bab99b60bd6aadb5b7f6d0)
decision_question: (1) LP/Farkas-Zweig in Stufe 5a streichen und direkt den Suchbaum-Checker messen (Bauplan §4.4,
  Vorhersage 11-37 CPU-h mit Wurzel-Symmetrie)? (2) oder einen Tiefe-2/3-Test mit Farkas-Blättern beauftragen
  (Vorhersage: Stunden je LP ohne Symmetrie, Ausgang offen); Tabellenwert: entfällt (kein CA)
```
