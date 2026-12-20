Außerhalb der Stufen. Gegenlese, kein Statuswechsel (Register unverändert).

# Gegenlese „Blinde Ecken“: Nr. 277–280 (Opus)

**Datum / Phase:** 20.12.2026, R3/R4 (`t = q`, `k = q + 2`). **Lauf-ID:** `GEGENLESE-BLINDE-ECKEN`. **Ausführung:** Claude Code (Opus), Branch `claude/gegenlese-blinde-ecken`, Basis `main @ 96bf0db`. **Zielzellen:** `CA(N; 4, 6, 4)`, `CA(N; 5, 7, 5)`, `CA(N; 6, 8, 6)` (nur Untergrenzen, kein Array). **Gegenstand:** [Blinde Ecken 464](R3_TQ_BLINDE_ECKEN_464_DOT.md), [Deduplizierung](R3_TQ_BLINDE_ECKEN_DEDUP_DOT.md) (575/686 als Zwischenstufen), [Skripte und Patches](../../../scripts/fernziel/blinde_ecken/), [Abnahme 2](../R3_TQ_ABNAHME_2_CLAUDE.md) Nachtrag 87. Grundlagen: [Kopplung 464](../R3_TQ_KOPPLUNG_464_CHATGPT.md) (I′), (B); [K5](../R3_TQ_KOPPLUNG_575_OPUS.md); [K6](../R3_TQ_KOPPLUNG_686_OPUS.md); `enum686.c` (Blob `0ef6f6b5…`).

**Laufdaten (AGENTS §2).**
- **Modus:** Handprüfung aller Schritte; eigene Neuimplementierung in C (`ge_enum.c`, `std`-only) und Python (`blindzaehlung.py`, `schwellen.py`); Nachlauf von Dots Patches mit und ohne `blind_proves` sowie ein Audit dieser Beschneidung (`mk_audit.py`). Kein Zufall.
- **Hardware:** Intel Xeon @ 2,30 GHz, 4 Kerne, gcc `-O2` (eigener Code) bzw. `-O3 -march=native` (Dots Code), Python 3.
- **Laufzeit:** q = 4 vollständig 5 s, Brute-Force-Abgleich k ≤ 3 rund 3 min; q = 5 zusammen rund 1 h CPU (k = 5, 6 je vier Teile parallel); Dots Läufe q = 6 mit/ohne `blind_proves` und Audit zusammen 6 min; eigene q = 6-Läufe k = 1–5, 9–11 rund 3 h CPU, k = 6, 8 nach 88 bzw. 30 min je Teil abgebrochen (Zeitlimit), k = 7 nicht gestartet. Sitzung gesamt rund 3 h Wand.
- **Durchsatz:** eigene Aufzählung rund 1–3 · 10⁶ ausgewertete Mengen/s (q = 5, k = 4: 15,9 Mio. Mengen in 33 s).
- **Bestwert:** keine Verletzung in irgendeinem Lauf (Positiv-Läufe); Minima der Zielwerte wie bei Dot (Tabellen §3), Gleichheit nur an S₂ (q = 4: k = 2; q = 5: k = 3; q = 6: k = 4).
- **Belegart:** Gegenlese mit unabhängiger Neuimplementierung; Positivkontrolle an zwei echten Arrays; Negativkontrollen greifen.

## 0. Ergebnis

| Nr. | Aussage | Urteil | Fundstelle |
|---|---|---|---|
| 277 | `CAN(4,6,4) ≥ 294` | **trägt** | §1.1, §1.4, §2.1, §3.2; [464](R3_TQ_BLINDE_ECKEN_464_DOT.md) §§1–3 |
| 278 | `CAN(5,7,5) ≥ 3459` | **trägt** (mit Dokumentkorrektur K1) | §1.2–1.4, §2.2, §3.3; [Dedup](R3_TQ_BLINDE_ECKEN_DEDUP_DOT.md) §§1–2 |
| 279 | `CAN(6,8,6) ≥ 50191` | **trägt** (mit Dokumentkorrekturen K2, K3) | §1.2–1.4, §2.3, §3.4, §4; [Dedup](R3_TQ_BLINDE_ECKEN_DEDUP_DOT.md) §3 |
| 280 | Exakte Punktbilanz für alle q, Reichweite O(q²) gegen q³, Sternmodell | **trägt** (Reichweite als Aussage über diese Methode, K4) | §1.2, §5; [Dedup](R3_TQ_BLINDE_ECKEN_DEDUP_DOT.md) §1, [686](R3_TQ_BLINDE_ECKEN_686_DOT.md) §2 |

Kein Rechen- oder Beweisfehler gefunden. Die Korrekturen K1–K4 (§6) betreffen Dokumentation und Formulierung, keine Zahl. **Empfehlung:** Nr. 277–279 auf **B** (zwei Modellfamilien; unabhängige Neuimplementierung der Restprüfung für q = 4, 5 und für q = 6 bei k = 1–5, 9–11; für q = 6, k = 6–8 Dots Kern ohne Beschneidung plus Audit); Nr. 280 auf **B** für die exakten Formeln, die Reichweitenaussage bleibt eine Aussage über die Methode (§5). Der Registereintrag ist nicht Teil dieses Auftrags.

## 1. Globale Schritte

Bezeichnungen wie in den Quellen: `n = q + 2`, `A` die Zeilenmenge (Duplikate gestrichen), `N = q^q + d`, `t(w)` die Zahl belegter Achsgeraden durch einen Außenpunkt `w`, `H₀ = #{w ∉ A : t(w) = 0}`. Eine Zweierfläche `F_{ij}(w)` durch `w` (freie Achsen `i, j`) ist **gut**, wenn sie 2 bis `q − 1` Zeilen enthält, deren Werte in beiden freien Achsen paarweise verschieden sind. Sie **markiert** `w`, wenn sie gut ist und beide Achsgeraden von `w` in ihr leer sind. Das ist dasselbe wie „`w` liegt in der Kreuzung der unbenutzten Zeilen- und Spaltenwerte“.

### 1.1 Mehrfachzählung ohne Deduplizierung (Nr. 277)

Sei `G_w` der Graph auf den unbelegten Achsen von `w` mit Kante `{i, j}`, wenn `F_{ij}(w)` den Punkt `w` markiert; `e_w` seine Kantenzahl. Eine markierende Fläche liegt in genau `n − 2 = q` Dreischnitten (dritte freie Achse `h`). Gezählt wird sie dort in `B_C`; in `A_C` genau dann, wenn die Achse `h` durch `w` belegt ist. Die belegten Achsen sind von `i, j` verschieden, also gilt **exakt**

    Σ_C B_C = q Σ_w e_w,    Σ_C A_C = Σ_w t(w) e_w,    Σ_C (B_C − q A_C) = q Σ_w (1 − t(w)) e_w.

Für `t ≥ 1` ist der Summand `≤ 0`; für `t = 0` ist `e_w ≤ C(n,2)`. Daraus folgt `Σ_C (B_C − qA_C) ≤ q C(n,2) H₀`, bei q = 4 also `60 H₀`. Das ist Dots Schritt in §1, sogar als Gleichung mit dem Restterm `−q Σ_{t≥2}(t−1)e_w`. **Lokal:** Ein Punkt mit Beitrag zu `A_C` hat in `C` genau eine belegte Achse, die senkrechte. Zwei markierende Flächen durch ihn in `C` würden eine leere senkrechte Achse verlangen. Also `A_C ≤ V₁(C)` und `A_C ≤ B_C`. Geprüft.

### 1.2 Deduplizierung (Nr. 278–280)

`I_C` zählt die Punkte `w ∈ C` mit drei leeren Achsen in `C`, durch die mindestens eine der drei Flächen von `C` markiert. Ein solcher Punkt gehört genau zu den Dreischnitten aus drei unbelegten Achsen, die eine Kante von `G_w` enthalten. Mit `F_w` = Zahl dieser Dreiermengen gilt **exakt** `Σ_C I_C = Σ_w F_w`. Jede Kante liegt in `(n − t) − 2 = q − t` Dreiermengen unbelegter Achsen, also `F_w ≤ (q − t)e_w`; für `t = 0` zusätzlich `F_w ≤ C(n,3)`. Damit

    Σ_C [I_C − (q−1)A_C] = Σ_w [F_w − (q−1) t(w) e_w] ≤ C(n,3)·#{t = 0, e_w > 0} − q Σ_{t ≥ 2} (t−1) e_w ≤ C(n,3) H₀.

Bei `t = 1` ist der Summand `F_w − (q−1)e_w ≤ 0`, bei `t ≥ 2` `≤ −q(t−1)e_w`. Geprüft, auch Dots Nebenbemerkung `(q−t)e_w − F_w ≥ (2/3)Σ_v C(d_v,2)`: Ein Dreieck mit `b ≥ 1` Kanten zählt `b − 1` zu viel, und `Σ_v C(d_v,2) = #(b=2) + 3·#(b=3)`, also Überschuss `#(b=2) + 2·#(b=3) ≥ (2/3)Σ_v C(d_v,2)`. Diese Bemerkung wird nirgends benutzt.

**Positivkontrolle der Identitäten** (`blindzaehlung.py` §5, eigene Python-Zählung über alle Außenpunkte und alle Dreischnitte):

| Array | `d` | `H₀` (davon mit Kanten) | `ΣB_C = qΣe_w` | `ΣA_C = Σt e_w` | `ΣI_C = ΣF_w` | `F_w`-Schranken verletzt | min. lokaler Preis |
|---|---:|---:|---:|---:|---:|---:|---:|
| `CA(328;4,6,4)` (`2a16c13d…`) | 72 | 249 (24) | 3168 = 3168 | 1056 = 1056 | 2112 = 2112 | 0 | 0 |
| dasselbe + 2 Zusatzzeilen | 74 | 247 (38) | 3568 = 3568 | 1166 = 1166 | 2382 = 2382 | 0 | 0 |
| `CA(4250;5,7,5)` (`0fb696c8…`) | 1125 | 0 (0) | 663125 = 663125 | 233250 = 233250 | 332375 = 332375 | 0 | 0 |
| dasselbe + 2 Zusatzzeilen | 1127 | 0 (0) | 663920 = 663920 | 233469 = 233469 | 332872 = 332872 | 0 | 0 |

Der lokale Preis ist dabei `B − 4A + 2S − k` (q = 4) bzw. `15(I − 4A) + 9S − 95k` (q = 5) an allen 1280 bzw. 21 875 Dreischnitten. Die 24 markierten isolierten Punkte am 328er-Array stimmen mit Nachtrag 87 (Nr. 281) überein.

### 1.3 Anschluss an die globalen Bilanzen

Mit `S_C` wie in den Quellen (q = 4: `5Z+10T−8r−20k`; q = 5: `21Z+45T−35r−105k`; q = 6: `28Z+63T−48r−168k`) und den Vielfachheiten `ΣZ_C = (n−2)Z`, `Σr_C = C(n−1,2)R`, `Σk_C = C(n,3)d`, `ΣT_C = Σ_w C(t,3) ≤ (n/3)G` folgt aus (B), (B₅), (B₆) jeweils

    21d − 768 = H₀ + ΣS/20 + (G − ΣT_C/2),
    41d − 12500 ≥ H₀ + ΣS/105,
    71d − 233280 ≥ H₀ + ΣS/168,

mit nichtnegativer Klammer. Für q = 4 habe ich die Gleichung aus (B) Term für Term nachgerechnet (`ΣS/20 = Z + ΣT/2 − 4R − 20d`), für q = 5, 6 analog (`ΣS/105 = Z + (3/7)ΣT − 5R − 35d`, `ΣS/168 = Z + (3/8)ΣT − 6R − 56d`).

### 1.4 Die drei Endrechnungen

Summe des lokalen Preises über alle Dreischnitte, dann die globale Schranke aus §1.1/§1.2, dann §1.3. Mit `μ = max(Kapazität je isoliertem Punkt, λ·K)` (λ der Multiplikator vor `S`, `K` der Nenner in §1.3) gilt `c·C(n,3)·d ≤ μ(Dd − E)`:

| q | Preis | Kapazität | `λK` | `μ` | Ungleichung | `d ≥` | `N ≥` |
|---|---|---:|---:|---:|---|---:|---:|
| 4 | `B−4A+2S ≥ k` | `4·15 = 60` | 40 | 60 | `20d ≤ 60(21d − 768)` | 38 | **294** |
| 5 | `I−4A+(3/5)S ≥ (19/3)k` | `C(7,3) = 35` | 63 | 63 | `(665/3)d ≤ 63(41d − 12500)` | 334 | **3459** |
| 6 | `I−5A+(9/10)S ≥ (27/2)k` | `C(8,3) = 56` | 151,2 | 151,2 | `756d ≤ 151,2(71d − 233280)` | 3535 | **50191** |

Bei q = 4 braucht der Schritt `2ΣS ≤ 3ΣS` die Nichtnegativität `S_C ≥ 0`, also (J4) aus Nr. 219. Sie ist bewiesen. Bei q = 5, 6 ist `λK ≥ C(n,3)`; der Isolationsterm bindet also nicht, und das Vorzeichen von `ΣS` spielt keine Rolle. In allen drei Fällen widerspricht `d − 1` exakt (`schwellen.py`, Brüche). Die Zwischenstufen ohne Deduplizierung (Kapazität 105 bzw. 168, Multiplikator 1) geben wie berichtet 3447 und 50164, die (Kq)-Werte 293, 3430, 49942.

## 2. Lokale Fallgrenzen

Alle Grenzen sind in `schwellen.py` mit exakten Brüchen nachgerechnet (`logs/schwellen.log`).

### 2.1 q = 4 (Nr. 277)

`k = 0`: jede Ebene hat genau einen Punkt, keine gute Fläche, `B = A = S = 0`. `k ≥ 6`: aus (I′) `2S = 35k − 180 + 4r + 5V₁ + 5T ≥ 35k − 180 + 5A`, also `B − 4A + 2S ≥ B + A + 35k − 180 ≥ k`, sobald `34k ≥ 180`. Geprüft. `k = 1…5`: vollständige Aufzählung, §3.1.

### 2.2 q = 5 (Nr. 278)

(a) Partitionsschranke: In einer guten Ebene der Größe `s` gibt es `(q − s)²` markierte Punkte. Bedient werden kann jeder nur über eine eigene senkrechte Gerade mit einem Punkt außerhalb der Ebene, also höchstens `q + k − s`. Die Ebenen einer Richtung partitionieren die Menge, daher `A ≤ M(k) = 3 max_P Σ_{s ∈ P, 2 ≤ s ≤ q−1} min((q−s)², q+k−s)` über positive q-Teilungen von `q + k`. Geprüft. (b) Aus `S = 84k − 630 + (35/2)r + (21/2)V₁ + (27/2)T` folgt `A ≤ V₁ ≤ (2/21)(S − 84k + 630)`, also `I − 4A + (3/5)S ≥ (23/105)S + 32k − 240`. Geprüft. `k ≥ 9`: `(3/5)(21/2) ≥ 4`, also `I − 4A + (3/5)S ≥ (3/5)(84k − 630) ≥ (19/3)k`. Geprüft.

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `M(k)` | 12 | 30 | 54 | 84 | 120 | 120 | 111 | 108 |
| offen bis S (eigene Rechnung) | 90 | 221 | 391 | 602 | 509 | 392 | 275 | 158 |
| Dot | 90 | 221 | 391 | 602 | 509 | 392 | 275 | 158 |

### 2.3 q = 6 (Nr. 279)

Dieselben zwei Schranken mit `S = 126k − 1260 + 36r + 14V₁ + 21T`: (b) `I − 5A + (9/10)S ≥ (19/35)S + 45k − 450`. `k ≥ 12` direkt (`0,9·14 ≥ 5`, `0,9(126k − 1260) ≥ 13,5k` ab `k ≥ 11,4`). Geprüft.

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `M(k)` | 15 | 36 | 63 | 96 | 135 | 180 | 192 | 198 | 198 | 210 | 225 |
| offen bis S (Preis 9/10) | 98 | 229 | 394 | 593 | 538 | 480 | 422 | 364 | 306 | 248 | 190 |
| Dot geprüft bis | (S ≥ 168) | 344 (3/5) | 592 (3/5) | 596 | 538 | 480 | 422 | 364 | (S ≥ 327) | 248 | 190 |

Dots Grenzen decken die offenen Bereiche überall ab: bei k = 2, 3 mit dem kleineren Multiplikator 3/5 (der die Aussage mit 9/10 einschließt, weil `S ≥ 0`), bei k = 4 mit 596 statt 593 (überzählig, unschädlich, K3). k = 1 und k = 9 stützen sich auf die K6-Reserven `S ≥ 168` und `S ≥ 327` (Nr. 225). Beide habe ich unabhängig bestätigt: keine lochfreie Menge mit `k = 1, S ≤ 167` (eigene Aufzählung) und keine mit `k = 9, S ≤ 306` (Dots Kern ohne `blind_proves`; eigene Aufzählung §3.4). Mit `A ≤ 15` und `S ≥ 168` ist `I − 5A + 0,9S ≥ 76,2 ≥ 13,5` bei k = 1; bei k = 9 beweist (b) den Preis ab `S ≥ 307`.

## 3. Eigene Rechnung

### 3.1 Implementierung

`ge_enum.c` ist ohne Blick auf die Patches geschrieben und teilt mit ihnen keinen Code. Unterschiede zu `ca464.js`/`enum686.c`:
- **Reduktion:** (R1) Eine Ebene maximaler Größe unter allen `3q` Ebenen ist eine x-Ebene (statt „x ist die Klasse mit kleinstem `W`“). (R2) x-Ebenen nach Größe nicht steigend. (R3) Ebene 0 kanonisch unter `S_q × S_q` (Zeilen sortiert, Minimum über alle Spaltenpermutationen; kein y↔z-Tausch). (R4) gleich große Ebenen ab Index 1 mit nicht fallender Maske. Jede lochfreie Menge hat so mindestens einen Vertreter: Achsen so permutieren, dass eine größte Ebene in x liegt; x-Werte sortieren; y-, z-Werte auf Ebene 0 kanonisch machen; die übrigen gleich großen x-Ebenen nach Maske sortieren. Jeder Schritt erhält die vorigen.
- **Beschneidung:** nur über die Identität `2S = 2c₀(k) + c_r r + c_V V₁ + c_T T` (alle Koeffizienten `≥ 0`): `r` wächst monoton; für leere Punkte gelegter x-Ebenen ist die Zahl belegter Ebenengeraden endgültig; nur die x-Gerade (Zelle `(y,z)`) kann noch belegt werden, und höchstens `j` (Restpunkte) Zellen kommen hinzu. Zwei Stufen: Zellminimum (`lb = 1`) und mit Restpunkt-Verfeinerung (`lb = 2`). Dazu zwei monotone Zulässigkeitsprüfungen (fehlende y/z-Werte ≤ Restpunkte; keine y/z-Ebene größer als Ebene 0). **Keine** `W`-Schranke und keine Blindschranke.
- **Blatt:** alles neu aus der Punktliste: `Z`, `r`, `T`, `V₁`, `S` aus den Definitionen, Identität als Abbruchprüfung, `A ≤ V₁`, `A ≤ B`, `S ≥ 0` ebenso. **Blindzählung punktzentriert:** für jeden leeren Punkt `w` und jede der drei Ebenen durch `w` „gut und beide Ebenengeraden durch `w` leer“ ⇒ `B += 1`; senkrechte Gerade belegt ⇒ `A += 1`; alle drei Geraden leer und mindestens eine markierende Ebene ⇒ `w` zählt einmal in `I`. Dots `blindScore` zählt ebenenzentriert; `blindzaehlung.py` zählt ebenenzentriert in Python, unabhängig von beiden.

**Selbstkontrollen.**
- `GE_BRUTE=1`: alle `m`-Teilmengen von `[4]^3` ohne jede Reduktion, k = 0…3 (bis 102 Mio. lochfreie Mengen). Mit `GE_SIG=1` werden die Mengen der Invariantentupel `(S, Z, r, T, V₁, B, A, I)` verglichen: reduziert und brute force identisch (k = 1: 5, k = 2: 82 Tupel, gleiche Prüfsumme), Minima identisch (`logs/q4_brute.log`). k = 0 gibt die erwarteten `4!² = 576` Transversalen.
- Achsenreduktion (R1) gegen (R1′, Klasse mit kleinstem `W`) bei q = 5, k = 1–4: gleiche Invariantenmengen (`logs/q5_ax1.log`).
- Schrankenstufen `lb = 0/1/2` bei q = 5, k = 1–3: identische `under`-Zahlen und Invariantenmengen (`logs/q5_lbmodi.log`).
- `blindzaehlung.py` (ebenenzentriert) reproduziert die Zeugen aus `ge_enum` und Dots Zeugen (I, A, B, S je identisch).

### 3.2 q = 4, vollständig (Nr. 277)

| k | Vertreter (eigene Reduktion) | min `B − 4A + 2S − k` | Dot | min `S` |
|---:|---:|---:|---:|---:|
| 1 | 92 | 3 | 3 | 10 |
| 2 | 3 543 | **0** | 0 | 0 |
| 3 | 31 278 | 9 | 9 | 0 |
| 4 | 341 379 | 22 | 22 | 11 |
| 5 | 2 579 338 | 19 | 19 | 12 |

Keine Verletzung. Die Minima von `S` sind die (J4)-Reserven aus Nr. 219 (30/40/60/91/112 minus `20k`). Der Gleichheitsfall bei k = 2 hat `S = 0`, `B = 10`, `A = 2` (`B − 4A = 2 = k`).

### 3.3 q = 5 unter den Schwellen (Nr. 278)

| k | S ≤ | Vertreter (eigen) | Verletzungen | min `15(I−4A)+9S−95k` eigen | Dot | min `S` eigen | K5-Reserve |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 90 | 261 | 0 | 136 | 136 | 84 | 84 |
| 2 | 221 | 43 656 | 0 | 68 | 68 | 42 | 42 |
| 3 | 391 | 950 543 | 0 | **0** | 0 | 0 | 0 |
| 4 | 602 | 15 922 615 | 0 | 268 | 268 | 12 | 12 |
| 5 | 509 | 166 536 662 | 0 | 80 | 80 | 93 | 93 |
| 6 | 392 | 12 160 268 | 0 | 312 | 312 | 132 | 132 |
| 7 | 275 | 68 | 0 | 220 | 220 | 129 | 129 |
| 8 | 158 | 0 | – | – | – | – | – |

Die Vertreterzahlen sind wegen der anderen Reduktion nicht mit Dots `under` vergleichbar; die Minima sind es, und sie stimmen alle. Bei k = 3 gibt es 8 Vertreter mit `S = 0`, alle mit `I = 27`, `A = 2`, `B = 29` (Dots Kern: 7, enum575: 8; das sind Reduktionsartefakte, keine Bahnenzahlen). Nebenbei bestätigt die Spalte „min S“ die K5-Reserven 84/42/0/12/93/132/129 aus Nr. 222 unabhängig.

### 3.4 q = 6 (Nr. 279)

**Eigene Aufzählung.** k = 1: keine Menge mit `S ≤ 167`. k = 2 (S ≤ 344): 296 910 Vertreter, keine Verletzung, min `10(I−5A)+9S−135k` = 852, mit Multiplikator 3/5 min 348. k = 3 (S ≤ 592): 24 733 537 Vertreter, keine Verletzung, min 282 (mit 3/5: 93), beides wie in Dots Kern. k = 4 (S ≤ 596, zwei Teile, je rund 6 min): 58 797 395 Vertreter, keine Verletzung, min **0** an 10 Vertretern mit `S = 0`, alle `I = 64`, `A = 2`, `B = 66` (S₂(6)). k = 5 (S ≤ 538, vier Teile, je 17–23 min): 10 430 111 Vertreter, keine Verletzung, min 440 (wie Dot), min `S` = 35 (= K6-Reserve). k = 10 (S ≤ 248) und k = 11 (S ≤ 190): keine Menge (je unter 70 s). k = 9 (S ≤ 306, zwei Teile, je 25–28 min): keine Menge; das bestätigt die K6-Reserve `S ≥ 327 > 306` unabhängig. **Nicht gelaufen (Zeitlimit):** k = 6 (nach 88 min je Teil abgebrochen), k = 8 (nach 30 min abgebrochen), k = 7 (nicht gestartet). Meine Beschneidung kennt nur die Identitätsschranke, keine `W`-Schranke; für q = 6 und große Ebenenzahlen ist sie zu schwach. Diese drei k sind durch Dots Kern **ohne** `blind_proves` (Suchkern aus Nr. 225, dessen Vollständigkeit dort mit zwei Programmen geprüft ist) und den Audit belegt, nicht durch eigene Aufzählung.

| k | S ≤ | Vertreter (eigen) | Verletzungen | min `10(I−5A)+9S−135k` eigen | Dot (mit/ohne `blind_proves`) |
|---:|---:|---:|---:|---:|---:|
| 1 | 167 | 0 | – | – | – (K6: `S ≥ 168`) |
| 2 | 344 | 296 910 | 0 | 852 (3/5: 348) | 852 (3/5: 348) |
| 3 | 592 | 24 733 537 | 0 | 282 (3/5: 93) | 282 (3/5: 93) |
| 4 | 596 | 58 797 395 | 0 | **0** | 0 / 0 |
| 5 | 538 | 10 430 111 | 0 | 440 | 440 / 440 |
| 6 | 480 | nicht gelaufen | – | – | 1398 / 1398 |
| 7 | 422 | nicht gelaufen | – | – | – / 1962 |
| 8 | 364 | nicht gelaufen | – | – | – / 1971 |
| 9 | 306 | 0 | – | – | – / – (ohne: 0 Mengen) |
| 10 | 248 | 0 | – | – | – / – |
| 11 | 190 | 0 | – | – | – / – |

**Dots Kern mit und ohne `blind_proves`** (`ca-dedup-nine`, `NOBLIND=1`) und Audit (§4):

| k | S ≤ | `under` mit | `under` ohne | `bad` mit/ohne | min mit | min ohne | Audit `unsound` |
|---:|---:|---:|---:|---|---:|---:|---:|
| 4 | 596 | 415 735 | 1 250 551 | 0 / 0 | 0 | 0 | 0 (2 003 190 Blätter) |
| 5 | 538 | 123 782 | 504 837 | 0 / 0 | 440 | 440 | 0 (802 035) |
| 6 | 480 | 603 | 24 650 | 0 / 0 | 1398 | 1398 | 0 (33 383) |
| 7 | 422 | 0 | 69 | – / 0 | – | 1962 | 0 (86) |
| 8 | 364 | 0 | 3 | – / 0 | – | 1971 | 0 (3) |
| 9 | 306 | – | 0 | – | – | – | 0 (0) |
| 10 | 248 | 0 | 0 | – | – | – | 0 |
| 11 | 190 | 0 | 0 | – | – | – | 0 |

Für k = 2, 3 (`ca-dedup`, Multiplikator 3/5) habe ich Dots Zahlen ebenfalls reproduziert (7 909 bzw. 456 053, `bad = 0`); der Audit dort meldet ebenfalls `unsound = 0`. Ohne `blind_proves` bleiben überall `bad = 0` und dieselben Minima. Die Beschneidung entfernt also keine Verletzung; bei k = 4 macht sie den Lauf sogar langsamer (20 s gegen 13 s).

## 4. Die Beschneidung `blind_proves` (ca-dedup-nine.patch)

**Behauptung.** An jedem Knoten (x-Ebenen `0…i` gelegt, `j` Restpunkte) ist

    LB = 9(126k − 1260) + 324(r_in + Σ_{c belegt}(cnt_c − 1)) + Σ_{c belegt}(76 l₀ + 189 l₂) + Σ_{c offen}(76 l₁ + 10 b) − (Summe der j größten positiven Differenzen (76 l₁ + 10 b) − (76 l₀ + 189 l₂) über offene Zellen)

eine untere Schranke für `10(I − 5A) + 9S` jeder lochfreien Fortsetzung; geschnitten wird bei `LB ≥ 135k`.

**Beweis (eigene Fassung).**
1. `9S = 9(126k − 1260) + 324r + 126V₁ + 189T` (I′₆) und `A ≤ V₁` geben `10(I−5A) + 9S ≥ 9(126k−1260) + 324r + 76V₁ + 189T + 10I`. Alle Koeffizienten sind nichtnegativ, und `V₁`, `T`, `I` zählen disjunkte Punktmengen (`D = 1`, `D = 3`, `D = 0`).
2. `r` ist monoton: `r_in` (Wiederholungen der y-, z-Geraden in gelegten x-Ebenen) ist endgültig; jede x-Gerade hat am Ende mindestens `cnt_c` Punkte.
3. Ein leerer Punkt einer gelegten x-Ebene hat endgültig `l ∈ {0,1,2}` belegte Ebenengeraden; `D = l + [Zelle (y,z) am Ende belegt]`. Belegt: `l = 0 → V₁` (76), `l = 2 → T` (189). Offen: `l = 1 → V₁` (76), `l = 0` in einer guten x-Ebene `→ D = 0` und `w` ist Ecke dieser Ebene, also `w ∈ I` (10). Jeder Punkt wird genau einmal gebucht. Punkte ungelegter Ebenen und alle anderen Fälle tragen `≥ 0` bei.
4. Jeder weitere Punkt belegt höchstens eine neue Zelle; also wechseln höchstens `j` offene Zellen. Der Verlust beim Wechsel ist höchstens die positive Differenz; die `j` größten abzuziehen ist eine sichere Schranke. Die Auswahl im Code (`for i<j && i<nn` mit Teil-Selection-Sort) wählt genau die `j` größten.
5. Code-Abgleich: `blind0` zählt `l = 0`-Punkte nur in Ebenen mit `2 ≤ n < q`, `a = b = n` (gut); `St` wird im Startknoten mit `memset` genullt und je Kind kopiert; `rem_after[i]` ist die Zahl der Punkte in den Ebenen `i+1…q−1`.

**Ergebnis: Die Abschätzung ist eine untere Schranke für jede Fortsetzung.** Empirisch: Der Audit (`mk_audit.py` erzeugt aus Dots Datei `audit-nine.c`) schneidet nicht, berechnet die Schranke an jedem Knoten und vergleicht sie an jedem lochfreien Blatt mit dem echten Zielwert aus einer **eigenen** punktzentrierten Zählung. Über alle k = 2–11 gibt es 3,85 Mio. auditierte Blätter, `unsound = 0`, kleinster Abstand Zielwert − Schranke 750 (k = 8). **Negativkontrolle:** Vergisst man den Abzug über `A ≤ V₁` (126 statt 76), meldet derselbe Audit bei k = 3 und k = 4 knapp eine Million bzw. zwei Millionen `unsound`-Blätter (min. Abstand −2100 bzw. −1830). Der Audit erkennt also eine zu starke Schranke.

## 5. Nr. 280: Reichweite und Sternmodell

- **Exakte Formeln:** §1.2, für alle q hergeleitet, an zwei Arrays bestätigt.
- **S₂-Familie** (`blindzaehlung.py` §3, q = 4…9): `S = 0`, `A = 2`, `B = (q−2)³ + 2`, `I = (q−2)³`; normierter Preis `(I − (q−1)A)/k = (B − qA)/k = (q−2)² − 2 − 2/(q−2)` (1; 6,33; 13,5; 22,6; 33,67; 46,71). Da `S = 0`, begrenzt das jeden Preis der Form `I − (q−1)A + λS ≥ ck` auf `c ≤ (q−2)² − 2 − 2/(q−2)`, unabhängig von `λ`. Der Bilanzkoeffizient ist `D_q = qC(q+2,2) − (q²+q−1) ~ q³/2`. Aus §1.4 folgt `d ≥ E/(D_q − c·C(n,3)/μ) ≤ E/(D_q − c)`; der relative Gewinn gegenüber (Kq) ist also höchstens `c/(D_q − c) = O(1/q)` (gerechnet: `c/D_q` = 0,024; 0,083; 0,106; 0,115; 0,117; 0,115 für q = 4…9). Die Aussage „verbessert endliche Zellen, kein wachsender Zuschlag“ trägt. Sie ist eine Aussage über diese Methode (lokaler Preis dieser Form plus diese Bilanz), nicht über Lemma Z (K4).
- **Sternmodell** (q = 4, 5, 6 gerechnet): Zeilen `(s,s)` auf jedem Achsenpaar (`s = 1, 2`) und `(s,s,s)` auf jedem Tripel (`s = 3…q−1`), sonst 0. Der Ursprung hat leere Achsen, alle `C(q+2,2)` Flächen durch ihn markieren ihn, und alle Dreischnitte durch ihn sind lochfrei mit genau `q + 3` Zeilen. Wie angegeben.

## 6. Korrekturen

- **K1 (Dokumentation, Skriptordner).** `scripts/fernziel/blinde_ecken/SHA256SUMS` führt `run_q5_k2_8.log`, die Datei liegt nicht im Repo; `sha256sum -c` meldet `FAILED open or read`. Ursache ist sehr wahrscheinlich die Regel `*.log` in `.gitignore` (Zeile 60): Logs außerhalb von `results/` werden ohne `git add -f` nicht übernommen. Abhilfe: Log mit `git add -f` nachreichen oder Zeile streichen. Die Logs dieser Gegenlese sind mit `-f` übernommen. Inhaltlich ersetzt durch `scripts/fernziel/blinde_ecken_gegenlese/logs/dot_q5.log` (q = 5, k = 1–8, Dots Kern).
- **K2 (Formulierung, Dedup §3).** „den strengeren Multiplikator 3/5“: 3/5 ist der kleinere Multiplikator; die Aussage mit 3/5 ist die stärkere und schließt 9/10 ein (`S ≥ 0`). Ebenso stützen sich k = 1 und k = 9 auf die K6-Reserven `S ≥ 168` und `S ≥ 327` (Nr. 225); das sollte als Eingang genannt sein. Beide Reserven sind hier unabhängig bestätigt (§2.3).
- **K3 (Schwelle q = 6, k = 4).** Dots Tabelle prüft bis `S = 596`; nötig ist nur `S ≤ 593` (Partitionsschranke `M(4) = 96`). Überzählig, ohne Einfluss.
- **K4 (Reichweite, Nr. 280).** Die O(q²)-Schranke für den Preis folgt aus der S₂-Familie mit `S = 0` und gilt für jeden Multiplikator `λ`; sie begrenzt nur Preise der Form `I − (q−1)A + λS ≥ ck` (bzw. `B − qA + λS`). Ein anderer lokaler Ausdruck oder eine andere globale Kapazität ist davon nicht berührt. So sollte Nr. 280 formuliert sein.

## 7. Empfehlung zur Belegart

- **Nr. 277–279: B.** Handbeweis (Dot, GPT-Familie) von mir Schritt für Schritt nachvollzogen; lokale Restprüfung für q = 4 vollständig und für q = 5 unter allen Schwellen mit eigenem, unabhängig geschriebenem Programm bestätigt (gleiche Minima, keine Verletzung); für q = 6 Restprüfung ohne die heikle Beschneidung nachgefahren, Beschneidung bewiesen und auditiert, eigene Aufzählung für q = 6 bei k = 1–5 und 9–11; k = 6–8 nur über Dots Kern ohne Beschneidung (Zeitlimit, §3.4). Vor externer Verwendung (gebündelte ca-tools-Einreichung): Literaturabgleich wie bei Nr. 219/222/225.
- **Nr. 280: B** für die exakten Formeln (§1.2) und das Sternmodell; die Reichweitenaussage mit K4 als Aussage über die Methode.

## 8. Reproduktion und Dateien

`scripts/fernziel/blinde_ecken_gegenlese/`:
- `ge_enum.c` – eigene Aufzählung und Blindzählung (C, `std`-only); `run.sh` baut und rechnet alles (`logs/`).
- `blindzaehlung.py` – zweite Blindzählung, S₂-Familie, Sternmodell, globale Identitäten an `CA(328)` und `CA(4250)` (`MIT_4250=1`).
- `schwellen.py` – Fallgrenzen, `M(k)`, Endrechnungen.
- `mk_audit.py` – erzeugt `audit-nine.c` aus Dots `ca-dedup-nine.c` (Audit von `blind_proves`, `--kaputt` = Negativkontrolle); `audit-nine.c` liegt bei.
- `dot_runs.sh` – Dots Kern mit/ohne `blind_proves`, Audit, q = 5.
- `logs/` – alle Ausgaben; `SHA256SUMS` über Quellen und Logs.

```sh
cd scripts/fernziel/blinde_ecken_gegenlese && ./run.sh && ./dot_runs.sh && sha256sum -c SHA256SUMS
```

Gates: `sha256sum -c verifiers/SHA256SUMS` 3/3 OK, `git diff main -- verifiers/` leer. `verifiers/test_verifiers.py` nicht gelaufen (verlangt ein kompiliertes `ca_verify` im schreibgeschützten Ordner; ohne Array-Ergebnis nicht nötig). Nicht geändert: `docs/THEOREMS.md`, `docs/RUN_LOG.md`, `STATUS.md` (Auftrag).

## HANDOVER

```
HANDOVER
run: GEGENLESE-BLINDE-ECKEN (20.12.2026)
branch: claude/gegenlese-blinde-ecken (Basis main @ 96bf0db)
commit: siehe PR (letzter Commit des Branches)
target: Gegenlese Nr. 277-280 (CAN(4,6,4) >= 294, CAN(5,7,5) >= 3459, CAN(6,8,6) >= 50191, Punktbilanz)
live_record: intern 293 / 3430 / 49942 (Nr. 219/222/225, B); Kandidaten 294 / 3459 / 50191 (Nr. 277-279, C)
result: 277-280 tragen; keine Rechen-/Beweisluecke; K1-K4 nur Dokumentation/Formulierung
run_log (letzte 3): TQ-PALETTENNETZE | TQ-FALSIFIKATION-H | TQ-FALSIFIKATION-AFFIN (RUN_LOG laut Auftrag nicht geaendert)
gate_status: verifiers sha256sum -c 3/3 OK; git diff main -- verifiers/ leer; test_verifiers nicht gelaufen (kein Array)
files: 51 neu (Bericht; scripts/fernziel/blinde_ecken_gegenlese/: 11 Dateien + 39 Logs) / 0 geaendert / geschuetzte Pfade: leer
deviations: THEOREMS/RUN_LOG/STATUS nicht geaendert (Auftrag); q=6 eigene Aufzaehlung k=6,7,8 nicht gelaufen (Zeitlimit; dort nur Dots Kern ohne blind_proves + Audit); test_verifiers nicht gelaufen; Budget ca. 3 h Wand, ca. 6 h CPU
unverified: Reichweite Nr. 280 nur fuer Preise der Form I-(q-1)A+lam*S (K4), S2-Werte gerechnet q<=9; Literaturabgleich 294/3459/50191 nicht gemacht
repro: cd scripts/fernziel/blinde_ecken_gegenlese && ./run.sh && ./dot_runs.sh  (ge_enum.c sha256 674d45a7d3252eb292194b10b48328ace3b527225d37ef8f3908b21899b441d0; Logs in SHA256SUMS)
decision_question: Registerzeilen 277-279 auf B? Formeln 20d <= 60(21d-768) -> 294; (665/3)d <= 63(41d-12500) -> 3459; 756d <= 151,2(71d-233280) -> 50191; bisher 293/3430/49942, extern 257(alt)/3126/47952
```
