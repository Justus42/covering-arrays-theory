Außerhalb der Stufen, ungeprüft, kein Status.

# Helium: Rechnungen zu Satz W, Vermutung (S) und Lemma Z (St)

Datum: 25.12.2026  
Branch: `helium/rechnungen-w-s-st` (von `main`, keine bestehenden Dateien verändert)  
Skriptverzeichnis: [`scripts/fernziel/helium_rechnungen/`](../../scripts/fernziel/helium_rechnungen/)  
Hardware: 4 vCPU (`Intel(R) Xeon(R) CPU @ 2.00GHz`), 15 GiB RAM, 85 GiB frei  
Abhängigkeiten: `gcc` 13.3.0 (`-O3 -march=native -lpthread`), Python `3.12.16`, `python-sat` `1.9.dev27` (CaDiCaL 1.9.5, `with_proof=True`), `networkx` `3.7`, `gzip`, `sha256sum`.

---

## Überblick (ehrlicher Stand je Teil)

| Teil | Aufgabe | Ergebnis | Belegart / Grenzen |
| :--- | :--- | :--- | :--- |
| **Teil 1** | Satz W (`C(Q) = S`) für weitere kommutative Halbkörper `q ≤ 6859` | **21 neue Tafeln vollständig geprüft: alle `Satz W: gilt`, `Fehler 0`** (darunter 5 neue der Ordnung `q = 729` und `ZKW` bis `q = 6859`) | Exakte Suche (`wsuche.c` für 16 Tafeln, `wsuche_fast.c` mit 6× Beschleunigung für 5 × `q = 729`). Nicht gerechnet: `CHK(3^8)` (gedruckte Formel in `arXiv:1111.3217v1` ist nicht planar), `zp_3_6_s2` (`sr=2`), `cmdy_3_7_p` (`n=7`), `albert_5_5_2` / `wz15_5_5` (`5^5`, je ~55 min geschätzt), `BB(3,2,4)` / `BHB(3,4,1)` (`3^8`). |
| **Teil 2** | Vermutung (S) per SAT für `q = 25` und `q = 27` (mit zulässiger Symmetriebrechung & DRAT) | **Vollständig gelöst für `q = 5, 7, 9, 11, 13, 25` UND `q = 27` — alle erschöpfenden Fälle UNSAT und DRAT-verifiziert (`miss=0`, 100 % RUP)** | `q ≤ 13` (13 DRATs) und `q = 25` (6 DRATs) komprimiert im Repo (`drat/`, 6,9 MB). `q = 27` (16 DRATs, ~450 MB roh) per `run_all.sh` (`Q27_FULL=1`) reproduzierbar, alle SHA-256 dokumentiert. Unabhängige Gegenkodierungen + Positiv-/Negativkontrollen bestanden. |
| **Teil 3** | Lemma Z (St), `q = 4, c = 2`: Gibt es eine Schicht mit `M ≥ 7`? | **Nein. Das Maximum ist exakt `M = 6`.** | 4 erschöpfende Fälle (`A1, A2, B1, B2`) UNSAT, alle 4 mit Minimal-Symmetriebrechung DRAT-verifiziert (`miss=0`, 100 % RUP), Positivkontrolle `M = 6` (`SAT`), unabhängige `xor_even`-Gegenkodierung `4/4 UNSAT`. |

---

## Teil 1 – Satz W (`C(Q) = S`) für weitere kommutative Halbkörper

### 1.1 Planaritäts- und Nuklei-Prüfung (`check_semifields.py`)

Alle Kandidaten mit `q ≤ 6859` wurden in `GF(p)`-Basisdarstellung konstruiert. Geprüft wurden Kommutativität, Biadditivität, Planarität (voller Rang von `x ↦ B(x, d)` über `GF(p)` für alle projektiven Richtungen `d ≠ 0`) sowie Kern-/Nuklei-Ordnungen über die Idealizer-Dimensionen des Spread-Sets (`|N_l| = |N_r| = |K| = p^{dim I_l}`, `|N_m| = p^{dim I_r}`).

Quellen der Konstruktionen:
- **ZKW** (Zha–Kyureghyan–Wang 2009), **BB** (Bierbrauer 2010), **CHK** (Coulter–Henderson–Kosick 2007), **CM/DY** (Coulter–Matthews / Ding–Yuan): nach Marino–Polverino, *On isotopisms and strong isotopisms of commutative presemifields*, `arXiv:1111.3217v1`, §3.
  - `ZKW(p,s,t)` auf `GF(p^{3s})`: `B(x,y) = y^{p^t} x + y x^{p^t} - u^{p^s-1}(y^{p^{s+t}} x^{p^{2s}} + y^{p^{2s}} x^{p^{s+t}})`. (Hinweis: `t = 2s` ist im Nicht-Isotopie-Korollar bei ZKW ausgenommen; nach Menichetti 1977 sind Halbkörper der Ordnung `p^3` Körper oder Twisted Fields; wir haben sie dennoch explizit gerechnet.)
  - `BB(p,s,t)` auf `GF(p^{4s})`: `B(x,y) = y^{p^t} x + y x^{p^t} - u^{p^s-1}(y^{p^{s+t}} x^{p^{3s}} + y^{p^{3s}} x^{p^{s+t}})`. (Planar für `p^s ≡ 1 mod 4`.)
  - `CM_DY(3^e, ±)` auf `GF(3^e)` (`e ≥ 3` ungerade): `B(x,y) = x^9 y + x y^9 ± 2 x^3 y^3 - 2 x y` (`-2 ≡ +1 mod 3`).
- **BHB** (Budaghyan–Helleseth–Bierbrauer), **LMPTB** (Lunardon–Marino–Polverino–Trombetti): nach Marino–Polverino, `arXiv:1105.5940v2`, Gl. (2) und §3.
  - `BHB(p,m,s,β)` auf `GF(p^{2m})` (`β = u^1` Nichtquadrat, `ω^{p^m} = -ω`): `B(x,y) = x y^{p^m} + x^{p^m} y + (β z + (β z)^{p^m}) ω` mit `z = x y^{p^s} + x^{p^s} y`.
  - `LMPTB(q_0, ℓ)` (`ℓ = 2k+1`, `n = 2 e_0 ℓ`): `B(x,y) = ½(xy + x^{q_0^ℓ} y^{q_0^ℓ}) + ¼ G(x y^{q_0^2} + x^{q_0^2} y)`. (Für `q_0 = 3, ℓ = 3` isotop zu `BHB(3,3,2)`, aber wegen `q_0 = 3 ≡ -1 mod 4` nicht stark isotop → andere CCZ-Klasse.)
- **ACW** (`x^{90} + x^2` auf `GF(3^5)`), **WZ14** (`x^{162} + x^{108} - x^{84} + x^2` auf `GF(3^5)`), **WZ15** (`x^{50} + 3 x^6` auf `GF(5^5)`): `arXiv:1103.4555v1` (`B(x,y) = F(x+y)-F(x)-F(y)`).
- **ZP** (Zhou–Pott `P_{k, x^{p^{sr}}}` auf `GF(p^m)^2`, `j` Nichtquadrat in `GF(p^m)`): `arXiv:1006.1529v2`, `B((a,b),(c,d)) = (a^{p^k}c + a c^{p^k} + j (b^{p^k}d + b d^{p^k})^{p^{sr}}, ad + bc)`.

Nicht planare / triviale Kandidaten (vor der Suche aussortiert):
- **`CHK(3^8)` (`q = 6561`)**: Die in `arXiv:1111.3217v1` §3 abgedruckte Formel ist **nicht planar** (`bad_d = [1,0,0,0,0,0,0,0]`, also `y = 1`: `L(...)` verschwindet identisch und `x ↦ x^{243} + x^{81} - x^9 + x^3 + x` ist nicht bijektiv). Einfache Vorzeichen- und `L(x) = x^{3^a} ± x^{3^b}`-Scans fanden keine planare Variante; das Originalpapier (DCC 2007) war hier nicht frei zugänglich. Daher ehrlich als *nicht konstruierbar / Tippfehler in der Sekundärquelle* ausgewiesen.
- **`BB(3,1,2)` (`81`) und `BB(7,1,2)` (`2401`)**: nicht planar (erwartet, da `p^s ≢ 1 mod 4`).
- **`CM_DY(3^3, -)` (`27`)**: Körper (`|N| = |N_m| = 27`), kein echter Halbkörper.

### 1.2 Vollständig gerechnete Tafeln (`Satz W: gilt`, alle `Fehler 0`)

Hinweis zur Beschleunigung für `q = 729`: [`wsuche_fast.c`](../../scripts/fernziel/helium_rechnungen/wsuche_fast.c) (`p = 3, q ≤ 768`) ist eine exakte Beschleunigung von `wsuche.c` (`uint16_t`-Tafeln, `uint64_t[12]`-Bitsets, `alive`-Bitset-Vorfilter gegen `used_list` auf Tiefe `n-2` mit `KFILTER=24`). Gegenkontrolle auf einer `1/729`-Scheibe gegen das unveränderte `wsuche.c`: identische `ke`-Zähler und Funde, `6,3 s → 1,08 s` (~6× schneller); auf `zkw_3_1_2` (`n = 3`) ebenfalls identisches Ergebnis (`1 Fund, gilt`).

| Tafel (Slug) | `q` | `|N| = |K|` | `|N_m|` | Programm | `ke` / Knoten | CPU / Wand | Satz W |
| :--- | ---: | ---: | ---: | :--- | :--- | ---: | :--- |
| `zkw_3_1_2` | 27 | 3 | 3 | `wsuche` (+ `wsuche_fast`) | 540 Knoten | 0,0 s | gilt |
| `zkw_5_1_2` | 125 | 5 | 5 | `wsuche` | 6.250 Knoten | 0,0 s | gilt |
| `zkw_7_1_2` | 343 | 7 | 7 | `wsuche` | 23.324 Knoten | 0,0 s | gilt |
| `zkw_11_1_2` | 1331 | 11 | 11 | `wsuche` | 82.522 Knoten | 0,1 s | gilt |
| `zkw_13_1_2` | 2197 | 13 | 13 | `wsuche` | 109.850 Knoten | 0,7 s / 1 s | gilt |
| `zkw_17_1_2` | 4913 | 17 | 17 | `wsuche` | 245.650 Knoten | 4,9 s / 5 s | gilt |
| `zkw_19_1_2` | 6859 | 19 | 19 | `wsuche` | 137.180 Knoten | 11,7 s / 11 s | gilt |
| `bb_5_1_2` | 625 | 5 | 25 | `wsuche` | 2.611.875 Knoten | 0,2 s | gilt |
| `bhb_3_2_1` | 81 | 3 | 9 | `wsuche` (+ `wsuche_fast`) | 108.459 Knoten | 0,0 s | gilt |
| `bhb_5_2_1` | 625 | 5 | 25 | `wsuche` | 2.646.875 Knoten | 0,3 s | gilt |
| `bhb_7_2_1` | 2401 | 7 | 49 | `wsuche` | 6.561.933 Knoten | 5,5 s / 3 s | gilt |
| `cmdy_3_3_p` | 27 | 3 | 3 | `wsuche` | 540 Knoten | 0,0 s | gilt |
| `cmdy_3_5_p` | 243 | 3 | 3 | `wsuche` (+ `wsuche_fast`) | 21.712.536 Knoten | 1,2 s / 1 s | gilt |
| `cmdy_3_5_m` | 243 | 3 | 3 | `wsuche` | 21.826.746 Knoten | 1,2 s | gilt |
| `acw_3_5` | 243 | 3 | 3 | `wsuche` (+ `wsuche_fast`) | 21.723.714 Knoten | 1,2 s / 1 s | gilt |
| `wz14_3_5` | 243 | 3 | 3 | `wsuche` | 21.786.894 Knoten | 1,2 s | gilt |
| `bhb_3_3_2` | 729 | 3 | 9 | `wsuche_fast` (4 T, `KFILTER=24`) | `729 525609 334725453 59930019099 1` | 830,23 s / 239 s | gilt |
| `lmptb_3_1_3` | 729 | 3 | 9 | `wsuche_fast` (4 T, `KFILTER=24`) | `729 525609 334715247 59913314793 1` | 813,70 s / 312 s | gilt |
| `zkw_3_2_4` | 729 | 9 | 9 | `wsuche_fast` (4 T, `KFILTER=24`) | `729 525609 334709415 59882117967 1` | 820,04 s / 524 s | gilt |
| `zp_3_6_s0` (`sr=0`) | 729 | 3 | 9 | `wsuche_fast` (2 T, `KFILTER=24`) | `729 525609 333666945 59739037137 1` | 820,67 s / 476 s | gilt |
| `zp_3_6_s1` (`sr=1`) | 729 | 3 | 3 | `wsuche_fast` (3 T, `KFILTER=24`) | `729 525609 333666945 59746729545 1` | 819,93 s / 315 s | gilt |

Bei allen 21 Tafeln ergab die interne Nachprüfung: `Funde mit M(e_0) = 0: 1, davon M = 0: ja; |C(Q)| = q; Funde einzeln 2-zu-1, Q 2-zu-1, 20 Stichproben B(.,c) 2-zu-1: ok; Fehler 0`.

### 1.3 Noch offen in Teil 1 (`n ≥ 5` bei `p = 5` bzw. `n ≥ 7` bei `p = 3`)

- `zp_3_6_s2` (`ZP(3,3,k=1,sr=2)`, `q = 729`, `|N| = 3`, `|N_m| = 3`): planar bestätigt, Lauf (~4 min Wandzeit auf 4 Kernen) nicht mehr gestartet.
- `albert_5_5_2` (`q = 3125`, `|N| = |N_m| = 5`): `1/3125`-Scheibe `4,5 s` CPU auf 1 Kern (~58 min geschätzt auf 4 Kernen), nicht vollständig gerechnet.
- `wz15_5_5` (`q = 3125`, `|N| = |N_m| = 5`): `1/3125`-Scheibe `4,2 s` CPU auf 1 Kern (~54 min geschätzt auf 4 Kernen), nicht vollständig gerechnet.
- `cmdy_3_7_p` (`q = 2187`, `n = 7`), `BB(3,2,4)` (`q = 6561`, `|N|=9, |N_m|=81`), `BHB(3,4,1)` (`q = 6561`, `|N|=3, |N_m|=9`): planar bestätigt, wegen `n = 7, 8` ohne weitere Algorithmenverbesserung nicht gerechnet.

---

## Teil 2 – Vermutung (S) per SAT für `q ≤ 13`, `q = 25` und `q = 27`

### 2.1 Zulässige Symmetriebrechung (und warum volle EA-Äquivalenz nicht zulässig ist)

Ziel: Prüfen, ob es eine planare, höchstens 2-zu-1-Funktion `f: W → W` (`W = GF(p)^n`, `q = p^n` ungerade) gibt, die nicht punktsymmetrisch ist.

1. **Translationen** `(x, y) ↦ (x + a, y + b)`: Nach Koelsch–Polujan (Prop. 6.1) gibt es ein eindeutiges Singleton `x_0`. Translation verschiebt es auf `0` mit `f(0) = 0, f^{-1}(0) = {0}`. Nach Lemma 0 (`STAERKE5_DO_PARABELN_OPUS.md`) ist „nicht punktsymmetrisch“ äquivalent zu „`f` ist nicht gerade“, d. h. es existiert ein Paar `{x, y}` mit `f(x) = f(y) ≠ 0`, `x ≠ y`, `y ≠ -x`.
2. **Lineare Äquivalenz** `f ↦ A ∘ f ∘ B^{-1}` mit `(A, B) ∈ GL(W) × GL(W)`: Erhält Planarität, höchstens 2-zu-1, Singleton `0` und Nicht-Geradheit.
   - **Wichtig — volle EA-Äquivalenz ist NICHT zulässig:** Das Addieren einer beliebigen linearen Abbildung `L(x)` (`f ↦ f + L`) erhält zwar Planarität, aber im Allgemeinen **nicht** die Eigenschaft „höchstens 2-zu-1“! Deshalb nutzen wir ausschließlich die lineare Untergruppe `(A, B) ∈ GL(W) × GL(W)`.
3. **Kollinear-Ausschlusslemma für `p ∈ {3, 5}`:** Falls jedes Faserpaar `{x, y}` (`f(x) = f(y) ≠ 0`) kollinear ist (d. h. in einer 1D-Geraden `L = ⟨x⟩ \ {0}` liegt), dann zerfällt `L \ {0}` in `(p-1)/2` Paare:
   - `p = 3`: einzige Paarung ist `{x, -x}` ⇒ `f` ist gerade.
   - `p = 5`: Von den 3 Paarungen auf `{1, 2, 3, 4}` verletzt `((1,2),(3,4))` die Planarität auf `d = 1` (Differenz `0` doppelt) und `((1,3),(2,4))` auf `d = 2` (Differenz `0` doppelt); es überlebt allein `((1,4),(2,3))` ⇒ `f` ist gerade.
   Folgerung: Für `p ∈ {3, 5}` (insb. `q = 25` und `q = 27`) besitzt jedes Gegenbeispiel ein **linear unabhängiges** Paar `{x, y}` mit `f(x) = f(y) ≠ 0`. Alle `lam`-Fälle entfallen exakt.

### 2.2 Ergebnisse `q = 5, 7, 9, 11, 13` (`sat_s_sym.py`, alle 13 DRAT-verifiziert)

Alle 13 `.drat.gz`-Zertifikate liegen komprimiert unter [`scripts/fernziel/helium_rechnungen/drat/q5_q13/`](../../scripts/fernziel/helium_rechnungen/drat/q5_q13/) und wurden mit dem selbstgeschriebenen C-Verifizierer [`drat_check.c`](../../scripts/fernziel/helium_rechnungen/drat_check.c) (2-Watched-Literals, RUP+RAT) geprüft. Negativkontrollen für `drat_check.c` auf dem nicht-trivialen Beweis `q13_lam2`: leere Datei (Exit 1), abgeschnittener Beweis (Exit 1), geflipptes Literal (Exit 1) wurden alle korrekt abgelehnt; Originalbeweis `VERIFIED`.

| Fall | CNF-Klauseln | Hinzugefügt (RUP / RAT) | Gelöscht (`miss`) | SHA-256 (`.drat` roh) |
| :--- | ---: | ---: | ---: | :--- |
| `q5_lam2` | 535 | 85 (85 / 0) | 16 (0) | `3f761ac86b5122b4176373de03ce3b7d474fca0407814dca732a678c61953ee3` |
| `q7_lam2` | 1.869 | 189 (189 / 0) | 36 (0) | `21b767c555bdf6554871e6349c494c31fb3f65fb447d8df5ef7fc705158b1349` |
| `q7_lam3` | 1.869 | 284 (284 / 0) | 36 (0) | `2434b21996a9152528b6f5e081e68822abeffd921bfd3f088e8d40b3625470ef` |
| `q9_unabh_indep` | 4.716 | 559 (559 / 0) | 64 (0) | `f5cb05463620e3a081c3569c7f77c5b5cf889d1d45644f732a115ccfe73c16b6` |
| `q11_lam2` | 9.913 | 533 (533 / 0) | 114 (0) | `f46249daafbc9cc7284319a274bfe6114f17cbb2bf287fa1d38f505e8546ac9a` |
| `q11_lam3` | 9.913 | 845 (845 / 0) | 137 (0) | `909643e0bccfc6dcaa75002f6f4bef6356eded508df91936e1fde7d026598cc2` |
| `q11_lam5` | 9.913 | 573 (573 / 0) | 115 (0) | `21e457751b236dce0a8b17ebea13abe74872f7d5ec1a84f80ac69a9f5c9dfd6b` |
| `q11_lam7` | 9.913 | 1.197 (1.197 / 0) | 134 (0) | `7ca33a30aff56a97452af0b16997ec8a6791e17553fc569be41dfd429da03bc0` |
| `q13_lam2` | 18.495 | 3.030 (3.030 / 0) | 8.013 (0) | `ca6a1411cc06894cb35f86b881c68d741ea12d96deaac664a96e1d0894ff3a8f` |
| `q13_lam3` | 18.495 | 4.456 (4.456 / 0) | 16.297 (0) | `4909e4efcce88e2b6f22038051820de8478776a79e2b29308e1ae751ba7f16fc` |
| `q13_lam4` | 18.495 | 3.489 (3.489 / 0) | 7.529 (0) | `aa166446eea975dd19864a9a971b89b5627e74f356461e2e5345702040b3c73b` |
| `q13_lam5` | 18.495 | 3.510 (3.510 / 0) | 7.811 (0) | `73dabc716a9914f6b39188a211ea45e65a28b47a1a310977873087c7d23bfd9b` |
| `q13_lam6` | 18.495 | 4.358 (4.358 / 0) | 10.348 (0) | `567f0a3ef908f6126382867ccdf4426602f1fde30dbe6b79e9b085b2bfab44d0` |

### 2.3 Ergebnisse `q = 25` (`p = 5, n = 2`, [`sat_s_q25_3line.py`](../../scripts/fernziel/helium_rechnungen/sat_s_q25_3line.py))

**Exaktes 3-Geraden-Bildmengentheorem (ohne DO-Annahme):** Für `I = im(f) \ {0}` (`|I| = 12`) und jedes `b ≠ 0` erfüllt der Fourier-Koeffizient `S_b = (1 + 2 n_0) + ∑_{k=1}^4 (2 n_k) ζ_5^k` in `ℤ[ζ_5]` die Gleichung `|S_b|^2 = 25` (da `f` planar). Vollständige Aufzählung über alle `(n_0,…,n_4) ∈ ℤ_{≥0}^5` mit Summe `12` liefert ausschließlich `(0,3,3,3,3)` und `(4,2,2,2,2)`. Also enthält jede 1D-Gerade durch `0` entweder `0` oder alle `4` Punkte von `I`, d. h. `I` ist **exakt** die Vereinigung dreier punktierter 1D-Geraden `I = (L_1 ∪ L_2 ∪ L_3) \ {0}`.

Mit `GL(2,5) × GL(2,5)` und dem Kollinear-Ausschlusslemma reduziert sich `q = 25` auf **exakt 6 Fälle** (`indep:1..4` und `dep:3,4`, da `Stab_A(e_1)` 2-transitiv auf `PG(1,5) \ {⟨e_1⟩}` wirkt). Alle 6 `.drat.gz`-Zertifikate liegen im Repo unter [`scripts/fernziel/helium_rechnungen/drat/q25/`](../../scripts/fernziel/helium_rechnungen/drat/q25/) (`6,4 MB`).

- Positivkontrolle `kontrolle`: `SAT [69,30 s]`, `planar=True, max_fib=2, even=True`; transformiertes `GF(25) x^2` erfüllt alle Klauseln (`PASS`).
- Negativkontrolle ohne Planarität: `6/6 SAT` (`PASS`).

| Fall | Zeit (Primär) | Hinzugefügt (RUP / RAT) | Gelöscht (`miss`) | Unabhängige Gegenkodierung | SHA-256 (`.drat` roh) |
| :--- | ---: | ---: | ---: | ---: | :--- |
| `indep:1` | 2,66 s | 49.367 (49.367 / 0) | 89.451 (0) | `False [63,21 s]` | `64641d2c558e9af904e1015db89c440d59c80f1727259b97dc808722f4da0d51` |
| `indep:2` | 8,66 s | 95.092 (95.092 / 0) | 147.079 (0) | `False [96,44 s]` | `0355749b3f5fdfc156d9830cb2ce157e5a6ea57c9123ffdc4d78f7b0b17ffa5d` |
| `indep:3` | 2,31 s | 50.235 (50.235 / 0) | 90.539 (0) | `False [65,45 s]` | `cb6b0e4d9a9fb037a43258c725e5965e7be7861fa448da14c82c0d376121cb01` |
| `indep:4` | 2,38 s | 48.384 (48.384 / 0) | 87.230 (0) | `False [166,43 s]` | `d4011b519f0dd739a13aec1ea164bcbba63d65943c3cfff635e5e2c0fb13dfde` |
| `dep:3` | 2,13 s | 49.494 (49.494 / 0) | 87.981 (0) | `False [149,34 s]` | `06e263233704493aa5473638910f6725dcb9358176cc5c9b3ac22a9e84324801` |
| `dep:4` | 1,98 s | 46.856 (46.856 / 0) | 70.017 (0) | `False [41,94 s]` | `ec0c942e3ec19b3cee45e4bf41ced6ab88024fad3ff988c35b8039043b316ad8` |

(Jede `q = 25`-CNF hat exakt `92.509` Klauseln.)

### 2.4 Ergebnisse `q = 27` (`p = 3, n = 3`, [`sat_s_q27_img.py`](../../scripts/fernziel/helium_rechnungen/sat_s_q27_img.py))

**Exaktes 4-Orbit-Transversaltheorem (ohne DO-Annahme):** Für `I = im(f) \ {0}` (`|I| = 13`) und jedes `b ≠ 0` erfüllt `S_b = (1 + 2 n_0) + 2 n_1 ω + 2 n_2 ω^2` in `ℤ[ω]` die Gleichung `|S_b|^2 = 27`. Vollständige Aufzählung gibt ausschließlich `(n_0, n_1, n_2) ∈ {(4,3,6), (4,6,3)}`, also `(n_1 - n_2)^2 = 9` für alle 13 Hyperebenen `b ∈ PG(2,3)`. Summation über `b ∈ PG(2,3)` mit dem quadratischen Charakter `η(0)=0, η(1)=1, η(2)=-1` (`η(-t)=-η(t)`) ergibt `13·9 = ∑_b (∑_{v∈I} η(⟨b,v⟩))^2 = 9|I| - 18 s`, wobei `s = #{{v,-v} ⊆ I}`. Also `s = 0`: `I` ist eine **Transversale von `PG(2,3)`**.

Von allen `2^{13} = 8.192` Transversalen erfüllen exakt `288` die Bedingung `|n_1 - n_2| = 3` für alle 13 Hyperebenen; exakt `72` enthalten `{e_1, e_2}`; unter `Stab_{GL(3,3)}(e_1, e_2)` (Ordnung `18`) zerfallen diese in **exakt 4 Orbits** der Größe `18`:
- `orb 0`: `[1, 3, 5, 8, 9, 11, 12, 20, 21, 22, 23, 25, 26]`
- `orb 1`: `[1, 3, 4, 7, 10, 11, 12, 18, 21, 22, 23, 25, 26]`
- `orb 2`: `[1, 3, 7, 8, 9, 12, 13, 19, 20, 21, 22, 23, 25]`
- `orb 3`: `[1, 3, 4, 5, 10, 12, 15, 18, 19, 22, 23, 25, 26]`

Symmetriebrechung für `q = 27`:
1. Kollinear-Ausschluss (`p = 3`) liefert unabhängiges Paar `{x, y}` mit `f(x)=f(y)≠0` → normiere `f(e_1) = f(e_2) = e_1`.
2. `f(e_1 + e_2) ∉ {0, e_1}` (2-zu-1) und `≠ 2 e_1` (Planarität auf `d = e_1`: `f(e_1+e_2)-f(e_2) = e_1 = f(e_1)-f(0)`) → `f(e_1 + e_2) ∉ ⟨e_1⟩` **ohne jeden `dep`-Fall** → normiere `f(e_1 + e_2) = e_2`.
3. `Stab_A(e_1, e_2)` normiert `I` auf einen der 4 Orbits.
4. Fallunterscheidung auf dem eindeutigen Partner `y' ∈ W \ {0, e_1, e_2, e_1+e_2}` (`23` Vektoren) mit `f(y') = e_2`:
   - `y3`: `y' = e_3` (repräsentiert alle `18` Vektoren außerhalb `⟨e_1, e_2⟩` via `Stab_B(e_1, e_2)`).
   - `yin=2,0`: `y' = (2,0,0)` (deckt via Domänentausch `e_1 ↔ e_2` auch `(0,2,0)` ab; `2` Vektoren).
   - `yin=1,2`: `y' = (1,2,0)` (deckt via Domänentausch `e_1 ↔ e_2` auch `(2,1,0)` ab; `2` Vektoren).
   - `yin=2,2`: `y' = (2,2,0)` (`1` Vektor; war in einem Zwischenstand versehentlich ausgelassen und wurde beim Audit ergänzt!).
   Gesamt: `18 + 2 + 2 + 1 = 23 = 27 - 4` — **100 % erschöpfend**.

Kontrollen:
- Positivkontrolle: Normalisiertes `GF(27) x^2` landet in Orbit 0 und wird von `build_cnf(orb=0, 'kontrolle')` akzeptiert (`True`); `CM-DY(3^3, +)` (`x·x`) landet in Orbit 3.
- Negativkontrolle ohne Planarität: alle **16/16** Fälle `SAT` (`PASS`).
- Unabhängige Gegenkodierung (ohne Starter-Partition und ohne `w = 0`-Rückwärtslinks) für `yin=2,0`: `orb=0..3` alle `False` (`0,13 s`, `0,09 s`, `0,07 s`, `0,11 s`).

Alle 16 CNFs haben `29.160` Variablen und `121.642` Klauseln; wegen ~450 MB Rohgröße sind die DRAT-Dateien **nicht** ins Repo committet, sondern über `Q27_FULL=1 ./run_all.sh` reproduzierbar. Alle 16 wurden von `drat_check.c` mit **`miss=0`, 100 % RUP** verifiziert:

| Fall | Zeit (SAT) | DRAT-Größe | Hinzugefügt (RUP / RAT) | Gelöscht (`miss`) | SHA-256 (`.drat` roh) |
| :--- | ---: | ---: | ---: | ---: | :--- |
| `orb0_y3` | 46,61 s | 40M | 297.287 (297.287 / 0) | 326.247 (0) | `8fbaefb34faae408d6897715f7ecbb24e492d7ff3cc89e08f3480f9d3c963407` |
| `orb0_yin2_0` | 0,22 s | 17K | 1.228 (1.228 / 0) | 374 (0) | `92f74764bccab85191c8abd8e7c8ab588f5504ab893e8e91825aa25d9c3ee01c` |
| `orb0_yin1_2` | 51,89 s | 36M | 274.163 (274.163 / 0) | 324.446 (0) | `57ce33debc6738ead439c3ce97efa84cad44409791583ceae0f333f3a7c542d9` |
| `orb0_yin2_2` | 133,79 s | 53M | 373.123 (373.123 / 0) | 436.414 (0) | `b18410712620ef80d52b025fe367d0d45cd061522502193047f7e482cb5fdf73` |
| `orb1_y3` | 47,02 s | 46M | 318.351 (318.351 / 0) | 374.836 (0) | `a551ec3f364a41adf9cf8d5782b1ce7d8ec6726f015de3e9b583e4de9c0c7c16` |
| `orb1_yin2_0` | 0,43 s | 17K | 1.237 (1.237 / 0) | 374 (0) | `6b857965b2b216b7f7f59d900e9ca451675495cbe26b8425bc149d3dec99f06d` |
| `orb1_yin1_2` | 64,98 s | 26M | 217.017 (217.017 / 0) | 270.260 (0) | `c894918f44b9cbf3c5547e5d642e2cc99cd07f0d5dcd92706d74a905c653ab2b` |
| `orb1_yin2_2` | 82,52 s | 27M | 223.114 (223.114 / 0) | 282.717 (0) | `dea944ee0d626822129289cee0449e88625493b8739ecb212449eba918c25dd6` |
| `orb2_y3` | 47,55 s | 38M | 282.926 (282.926 / 0) | 331.880 (0) | `7aefaf7d38827dd36ff0d35f88140641c559b7c1084db5e8f18369a80c0e05d2` |
| `orb2_yin2_0` | 0,43 s | 17K | 1.237 (1.237 / 0) | 374 (0) | `7ff60c8781aa08b221dff92afb5c22968e56b828b1a211681303ab1d4811d48b` |
| `orb2_yin1_2` | 110,17 s | 51M | 362.778 (362.778 / 0) | 418.451 (0) | `72323a77191b9d9fc530f5226ae201c994e840745bd1d63196713f9d4956edfc` |
| `orb2_yin2_2` | 44,62 s | 48M | 333.657 (333.657 / 0) | 384.875 (0) | `968885b425cfc338b2b4ecc43aeb9afd8c838e42f42c44b2f4e14fb461c1dc81` |
| `orb3_y3` | 50,26 s | 44M | 309.583 (309.583 / 0) | 361.855 (0) | `ed12ef3212d5666aa94d32a648caa16b9acf1afbe8117427ed0bdae46d5934d8` |
| `orb3_yin2_0` | 0,14 s | 17K | 1.228 (1.228 / 0) | 374 (0) | `959f4d47dbb3a7d6f12fd29a9ed92f118de7026e3615ef793d9923f036f4dafa` |
| `orb3_yin1_2` | 22,80 s | 25M | 213.173 (213.173 / 0) | 267.404 (0) | `cc23121198c50e02f43dfeef39811e6b098abb4a3e67daee0d6028552e98a021` |
| `orb3_yin2_2` | 31,70 s | 31M | 247.357 (247.357 / 0) | 301.049 (0) | `95b0bbcc0d254cf758e9d725add65bd01952b2af18bdf65676f90199357984a7` |

*(Hinweis: Determinismus-abhängige CaDiCaL-Beweise können auf anderen Plattformen andere Hashes haben, müssen aber ebenfalls `VERIFIED` liefern.)*

---

## Teil 3 – Lemma Z (St): `q = 4, c = 2`, existiert eine Schicht mit `M ≥ 7`?

**Antwort: NEIN.** Das Maximum von `M(S)` für `S ⊆ [4]^4` mit `|S| = 18` ist exakt `M = 6` (scharf wegen des bekannten Zeugen `witness/S_q4_c2_M6.txt`).

### 3.1 Symmetriebrechung ([`schicht_q4_c2_m7.py`](../../scripts/fernziel/helium_rechnungen/schicht_q4_c2_m7.py))

1. Jede Richtung `I ∈ C(4,2)` (6 Richtungen) hat Fasergrößen `1 + e_F` mit `∑_F e_F = 2`, also `M_I ≤ 2` (bei einer 3er-Faser sogar `M_I ≤ 1`).
2. `M = ∑_I M_I ≥ 7` erzwingt nach dem Schubfachprinzip mindestens eine Richtung mit `M_{I_0} = 2`.
3. Unter `S_4 ≀ S_4` setzen wir `I_0 = {2, 3}`, die erste 2er-Faser auf `F_1 = (0, 0)` mit `{w_{1a}, w_{1b}}`, die zweite 2er-Faser auf `F_2 = (0, 1)` (**A**) oder `(1, 1)` (**B**), und `w_{1a} = (0,0,0,0)`, `w_{1b} = (0,0,0,1)` (**1**, Distanz 1) oder `(0,0,1,1)` (**2**, Distanz 2).
4. Das ergibt exakt **4 erschöpfende Fälle: `A1, A2, B1, B2`**.

### 3.2 Ergebnisse

- Positivkontrolle `check_m6`: `SAT [3,54 s]`, durch `networkx.max_weight_matching` als gültige Schicht mit `M = 6` bestätigt.
- Mit `--no-extra-sym` (nur die obige minimale 4-Fall-Brechung) und DRAT-Prüfung (`drat_check.c`, alle `miss=0`, 100 % RUP; ~135 MB roh / 34,6 MB gz, reproduzierbar über `run_all.sh`):

| Fall | Zeit (`--no-extra-sym`) | Zeit (`--extra-sym`) | DRAT (roh / gz) | RUP / gelöscht (`miss`) | Unabhängig (`xor_even`) | SHA-256 (`.drat` roh) |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| `A1` | 6,23 s | 3,86 s | 17 MB / 4,47 MB | 101.202 / 109.349 (0) | UNSAT `[32,68 s]` | `6f5e5af45a839c0eddedd065166755cf346f7b9b56b0d651bc2720ccb1950cd5` |
| `A2` | 14,90 s | 10,77 s | 33 MB / 8,72 MB | 199.142 / 211.453 (0) | UNSAT `[35,65 s]` | `04f178c5b911efb9da6796bb736e4e20739123a7c1547f25d0030d28eb325769` |
| `B1` | 10,39 s | 4,61 s | 22 MB / 5,78 MB | 130.851 / 138.225 (0) | UNSAT `[28,83 s]` | `f8baab2150a3206b268bfc9c743128144b4fcd4e6c5a9faddff06fdeb1d1b9dc` |
| `B2` | 21,75 s | 18,64 s | 59 MB / 15,64 MB | 268.959 / 269.563 (0) | UNSAT `[41,94 s]` | `cffedcb0bfe73f657b1b4d1ba683b4053dd26208a987bec7c46c693f113b1a86` |

*(Unabhängige Gegenkodierung [`schicht_q4_c2_m7_indep.py`](../../scripts/fernziel/helium_rechnungen/schicht_q4_c2_m7_indep.py) nutzt die unveränderte `xor_even`-Kodierung aus `schicht_sat.py` mit minimaler 4-Fall-Brechung.)*

---

## Reproduktion

```bash
# Standardlauf (Teil 1 schnelle Tafeln, Teil 2 q<=13 + q=25, Teil 3 komplett; ~5 min)
./scripts/fernziel/helium_rechnungen/run_all.sh

# Vollständiger Lauf inkl. 5 x q=729, 16 x q=27 DRAT und unabhängigem q=25-Gegenlauf
LANG=1 Q27_FULL=1 INDEP_Q25=1 ./scripts/fernziel/helium_rechnungen/run_all.sh

# Integrität der abgelegten Skripte & komprimierten DRAT-Dateien prüfen
(cd scripts/fernziel/helium_rechnungen && sha256sum -c SHA256SUMS)
```

---

## HANDOVER

- **Branch:** `helium/rechnungen-w-s-st` (von `main`)
- **Verifiers-Prüfung:** `sha256sum -c verifiers/SHA256SUMS` 3/3 OK; `git diff main -- verifiers/` leer.
- **Bestehende Dateien verändert:** **Keine** (ausdrückliche Vorgabe des Auftrags überschreibt die allgemeine Regel aus `AGENTS.md` §2, `STATUS.md` und `docs/RUN_LOG.md` zu aktualisieren).
- **Neue Artefakte:**
  - `scripts/fernziel/helium_rechnungen/` (`check_semifields.py`, `gen_tables.c`, `wsuche_fast.c`, `drat_check.c`, `sat_s_sym.py`, `sat_s_q25_3line.py`, `sat_s_q27_img.py`, `schicht_q4_c2_m7.py`, `schicht_q4_c2_m7_indep.py`, `run_all.sh`, `SHA256SUMS`, `drat/q5_q13/*.drat.gz`, `drat/q25/*.drat.gz`)
  - `docs/fernziel/HELIUM_RECHNUNGEN_W_S_ST.md`
- **Offene Punkte / ehrlich benannte Grenzen:**
  - `CHK(3^8)` nicht konstruierbar aus `arXiv:1111.3217v1` §3 (nicht planar).
  - `zp_3_6_s2` (`729`), `cmdy_3_7_p` (`2187`), `albert_5_5_2` (`3125`), `wz15_5_5` (`3125`), `BB(3,2,4)` / `BHB(3,4,1)` (`6561`) nicht vollständig gerechnet.
  - Für `q = 27` und Teil 3 sind die großen DRAT-Zertifikate wegen Repo-Größe nicht eingecheckt, sondern mit SHA-256 dokumentiert und via `run_all.sh` reproduzierbar.
  - Unabhängiger Gegenlauf für `q = 27` lief bisher für `yin=2,0` (alle 4 Orbits `False`); die übrigen `q = 27`-Unterfälle sind durch `drat_check.c` vollständig RUP-verifiziert.
