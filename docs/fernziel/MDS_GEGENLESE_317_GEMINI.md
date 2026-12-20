# Unabhängige Gegenlese und Nachrechnung: Nr. 317 (`MDS_GEGENLESE_317_GEMINI.md`)

- **Datum:** 20.12.2026
- **Prüfer:** Gemini 4 Helium (Reasoning: high)
- **Modellwechsel gegeben:** Ja. Nr. 317 stammt von Claude Opus (`claude/mds-4-11-9`, PR #564); Abnahme und erste Nachrechnung stammen von Claude (`R3_TQ_ABNAHME_2_CLAUDE.md`, Nachtrag 126, PR #565).
- **Branch:** `gemini/gegenlese-317` (Basis `main` @ `b5d0524`, Stand nach Merge von PR #565)
- **Geprüfte Dokumente und Skripte:**
  - [`docs/fernziel/MDS_4_11_9_OPUS.md`](MDS_4_11_9_OPUS.md)
  - [`docs/fernziel/R3_TQ_ABNAHME_2_CLAUDE.md`](R3_TQ_ABNAHME_2_CLAUDE.md) (Nachtrag 126, Z. 1446–1480)
  - Audit (nach Fertigstellung der eigenen Rechnung): [`scripts/fernziel/mds_4_11_9/`](../../scripts/fernziel/mds_4_11_9/) (`pipeline.py`, `cand.c`, `dlx.c`, `planes.py`, `indep.py`), [`scripts/fernziel/mds_4_11_9_claude/output.txt`](../../scripts/fernziel/mds_4_11_9_claude/output.txt)
- **Eigene, unabhängig entwickelte Nachrechnung:** [`scripts/fernziel/mds_4_11_9_gemini/`](../../scripts/fernziel/mds_4_11_9_gemini/) (`planes_and_aut.py`, `verify_all.c`, `run.sh`, `planes_q9.txt`, `output.txt`, `SHA256SUMS`)
- **Nicht geändert:** `docs/THEOREMS.md`, `docs/RUN_LOG.md`, `STATUS.md`, `verifiers/`.

---

## Teil 1 – Urteil

### Gesamturteil

| Punkt | Urteil | Begründung |
|---|---|---|
| **Nr. 317 (Hauptaussage):** Kein `(11, 9⁴, 8)_9`-Code, also `CAN(4, 11, 9) ≥ 6562` | **trägt** (mit kleinen redaktionellen/Zitations-Präzisierungen K1–K9, keine Lücke im Beweisgang) | Alle Schritte sind logisch vollständig und durch eine zweite, von Grund auf neu geschriebene Rechnung ohne `nauty` und ohne Übernahme fremder Inzidenzen reproduziert. |
| **Stufen A und B:** 11 Spezies von 7-MOLS(9); genau ein `(10, 9³, 8)_9`-Code (`RS[10, 3, 8]_9`) | **trägt** | Alle 4 Ebenen neu gebaut, Axiome, paarweise Nicht-Isomorphie, exakte `|Aut|`, alle `4 × 910` Fahnen, eindeutige 8-Schichten-Zerlegung und `nauty`-freie Gleichheit mit `RS[10, 3, 8]_9` bestätigt. |
| **Empfehlung Belegart** | **B-r gerechtfertigt** (unter Lam–Kolesova–Thiel 1991) | Sämtliche rechnerischen Schritte sind durch zwei unabhängige Modellfamilien und Implementierungen belegt. Die klassische Voraussetzung LKT 1991 ist explizit ausgewiesen; die Neuheit bleibt **C** bis zur Literaturwache. |

---

### (a) Logikprüfung

1. **Vollständigkeit des Schichtschritts (§1.1):**
   - Ein `(k+1, q^t, k−t+2)_q`-Code ist genau ein `OA(q^t; t, k+1, q)` mit Index `1`: Je zwei verschiedene Wörter stimmen in höchstens `t − 1` Koordinaten überein (Singleton-Schranke `d ≤ (k+1) − t + 1 = k − t + 2`).
   - Verkürzen an Spalte `k+1`, Symbol `0`, liefert ein `X = OA(q^{t-1}; t−1, k, q)` mit Index `1` (jedes `(t−1)`-Muster in den ersten `k` Spalten kommt zusammen mit Symbol `0` in Spalte `k+1` genau einmal vor) und Mindestabstand `≥ k − (t−2) = k − t + 2`.
   - Jedes weitere Wort `(w, s)` (`s ≠ 0`) unterscheidet sich von jedem `(x, 0)` in Spalte `k+1`, stimmt also auf den ersten `k` Spalten mit jedem `x ∈ X` in höchstens `t − 1` Koordinaten überein (`cand.c` prüft genau diese notwendige Bedingung).
   - Für `k ≥ t` sind die `q` Schichten `C_s = {w ∈ [q]^k : (w, s) ∈ C}` paarweise disjunkt (sonst Abstand `1 < k − t + 2`). Die Vereinigung `U = ⋃_{s=1}^{q-1} C_s` hat Größe `q^t − q^{t-1}`, ist disjunkt zu `X` und trifft jedes von `X` nicht getroffene `t`-Muster genau einmal (`dlx.c`, Schritt 2).
   - Die Zerlegung von `U` in `q − 1` Teilmengen, die jeweils jedes `(t−1)`-Muster genau einmal treffen (`dlx.c`, Schritt 3), ist notwendig und hinreichend dafür, dass `(X × {0}) ∪ ⋃_{s=1}^{q-1} (C_s × {s})` ein `OA(q^t; t, k+1, q)` ist. *(Kleine Notationsunschärfe `U \ X` vs. `U`: siehe **K1**; implizites `k ≥ t`: siehe **K2**.)*

2. **Fortsetzung der Äquivalenz (§1.1, Z. 35):**
   - Zu jedem Code `C'` existiert eine Verkürzung `X'` an Spalte `k+1`, Symbol `0` (nie leer, da jedes 1-Muster `q^{t-1}`-mal auftritt).
   - Ist `φ ∈ S_q ≀ S_k` (Spaltenpermutation + spaltenweise Symbolpermutationen) eine Äquivalenz mit `φ(X') = X` für einen Klassenvertreter `X`, so liefert die triviale Fortsetzung `φ̂ = φ × id` (Spalte `k+1` und Symbol `0` fest) einen äquivalenten Code `φ̂(C')`, dessen Verkürzung an `(k+1, 0)` exakt `X` ist.
   - Die Äquivalenz setzt sich damit **vollständig** fort: Läuft `layer_step` über ein vollständiges Vertretersystem der `(k, q^{t-1}, k−t+2)_q`-Codes, so wird jede Äquivalenzklasse von `(k+1, q^t, k−t+2)_q`-Codes erfasst. *(Präzisierung: siehe **K2**.)*

3. **Ergänzung von Netzen mit Defizienz 1 (§1.3, Z. 53) und Spezies von 7-MOLS(9):**
   - Ein `(9, 9², 8)_9`-Code (`OA(81; 2, 9, 9)`) ist ein 9-Netz der Ordnung 9 (81 Punkte = Wörter; 9 Parallelklassen = Spalten; 9 Geraden je Klasse = Symbole), also ein Netz mit Defizienz `δ = (9 + 1) − 9 = 1` (äquivalent zu 7-MOLS(9)).
   - Die **eindeutige Ergänzbarkeit** zur affinen Ebene gilt tatsächlich für **jede** Ordnung `n ≥ 1` elementar: Ist ein Punkt `p` nicht mit `q` durch eine Netzgerade verbunden, so treffen die `n − 1` Netzgeraden durch `q`, die nicht parallel zu einer gegebenen Netzgeraden `L` durch `p` sind, alle `n − 1` Punkte von `L \ {p}` (keine trifft `p`). Daher ist „`p = q` oder nicht durch eine Netzgerade verbunden“ eine Äquivalenzrelation; ihre Klassen haben Größe `n` und schneiden jede Netzgerade genau einmal — sie erzwingen eindeutig die fehlende Parallelklasse.
   - **Zitation:** Die Angabe „Shrikhande/Bruck“ in `MDS_4_11_9_OPUS.md` Z. 53 ist historisch ungenau (Defizienz `1` ist klassisch / Bruck 1951; Shrikhande 1961 behandelte Defizienz `2`, `n ≠ 4`; siehe **K3**). Die Aussage selbst ist vollständig korrekt und anwendbar.
   - **Spezies ↔ Fahnenbahnen:** Die Code-Äquivalenz `S_9 ≀ S_9` auf `OA(81; 2, 9, 9)` erlaubt genau Permutationen der 9 Parallelklassen und der 9 Geraden je Parallelklasse — das sind exakt die Netzisomorphismen (Parastrophie/Isotopie von 7-MOLS(9)), die wegen der eindeutigen Ergänzung bijektiv zu Isomorphismen projektiver Ebenen `(Π, (P, ℓ∞))` unter Erhalt der Fahne `(P, ℓ∞)` korrespondieren. (Dualisierung `Π ↔ Π*` ist kein Netzisomorphismus, daher liefern Hall und dual Hall getrennte Spezies; siehe **K4**.)

4. **Geometrische Deutung von Stufe B (§1.2):**
   - Eine Wahl von 9 Geraden, je eine aus den 9 Richtungen `Q_i ∈ ℓ∞ \ {P}`, kann an `ℓ∞` nicht dreifach kopunktal sein (`Q_i` paarweise verschieden). Also bedeutet `agree(w, x) ≤ 2` für alle `x ∈ X` exakt, dass keine drei dieser Geraden durch einen affinen Punkt gehen — im Dualen ein 10-Arc (Oval) `{ℓ∞*, L_1*, …, L_9*}` durch `ℓ∞*` mit Tangente `P*`.
   - In `PG(2, 9)` gibt es `q^5 − q^2 = 59 049 − 81 = 58 968` irreduzible Kegelschnitte, je `10` Fahnen `(Punkt, Tangente)`, über `910` Fahnen gleichmäßig verteilt: `58 968 · 10 / 910 = 648 = 9³ − 9²`. Segres Satz gilt für ungerades `q`, hier `q = 9`. Vollständig korrekt.
   - Bahnzahlprüfung: `|Aut(X)| = 84 913 920 / 910 = 93 312`, `|Aut(C)| = |PΓL(2, 9)| · 8 · 729 = 1440 · 8 · 729 = 8 398 080`, `m_C(X) = 90`, und `90 · 93 312 / 8 398 080 = 1`. Vollständig korrekt.

5. **Reduktion „Abstand ≥ 7 vom RS-Code“ und Verschiebung auf `(0, 0, 0, *)` (§4):**
   - Da Stufe B bis auf Äquivalenz eindeutig den linearen Code `C_10 = RS[10, 3, 8]_9` liefert, hätte jeder `(11, 9⁴, 8)_9`-Code nach geeigneter Äquivalenz (Spalte 11 fest) `C_10` als `(11, 0)`-Verkürzung.
   - Jedes weitere Codewort `(w, s)` (`s ≠ 0`) muss `agree(w, c) ≤ 3`, also `d_H(w, c) ≥ 10 − 3 = 7` für alle `c ∈ C_10` erfüllen.
   - Weil `C_10` ein `[10, 3, 8]_9`-MDS-Code ist, bilden je 3 Koordinaten (insbesondere `{0, 1, 2}`) eine Informationsmenge: Zu jedem `w ∈ GF(9)^{10}` existiert ein eindeutiges `c_0 ∈ C_10` mit `(c_0)_j = w_j` für `j ∈ {0, 1, 2}`. Wegen Linearität gilt `C_10 − c_0 = C_10`, also `d_H(w − c_0, C_10) = d_H(w, C_10)`, und `w' = w − c_0` hat die Form `(0, 0, 0, x_3, …, x_9)`.
   - *Äquivalenz zu den 210 Paritätsrelationen:* Der Dualcode `C_10^⊥` ist ein `[10, 7, 4]_9`-MDS-Code; zu jeder der `C(10, 4) = 210` Viertel-Spaltenmengen `S` gibt es bis auf Skalar genau ein `h_S ∈ C_10^⊥` mit `supp(h_S) = S`. Gilt `d_H(w, C_10) ≤ 6`, so stimmt `w` mit einem `c ∈ C_10` auf mindestens `4` Spalten überein, also auf einer 4-Menge `S`, und es folgt `⟨h_S, w⟩ = ⟨h_S, w − c⟩ = 0`. Umgekehrt: gilt `⟨h_S, w⟩ = 0`, so wähle `c ∈ C_10` mit Übereinstimmung auf 3 Spalten von `S`; da der 4. Koeffizient von `h_S` ungleich `0` ist, erzwingt `⟨h_S, w − c⟩ = 0` auch die 4. Übereinstimmung, also `d_H(w, c) ≤ 6`.
   - Die Reduktion ist **vollständig korrekt**. *(Zu `ρ = 6` vs. `ρ ≤ 6` und dem Dür-Zitat siehe **K5**.)*

6. **Audit der Folgerungen (`MDS_4_11_9_OPUS.md`, Z. 13–17):**
   - `CAN(4, 11, 9) ≥ 6562`: unmittelbar aus Nichtexistenz von `OA(6561; 4, 11, 9)`.
   - `k ≤ 10` für `q = 9, t = 4`: Punktieren eines `(k, 9⁴, k−3)_9`-Codes (`k ≥ 11`) auf `11` Spalten liefert `(11, 9⁴, 8)_9`, Widerspruch.
   - Kein `(t+7, 9^t, 8)_9`-Code für `4 ≤ t ≤ 8`: `(t − 4)`-maliges Verkürzen führt auf `(11, 9⁴, 8)_9`, Widerspruch. (Die Bush-Grenze für `d = 8`, `q = 9` ist `k = q + t − 2 = t + 7`.) Korrekt.

---

### (b) Eigene, unabhängige Nachrechnung (ohne fremden Code)

Alle Programme unter [`scripts/fernziel/mds_4_11_9_gemini/`](../../scripts/fernziel/mds_4_11_9_gemini/) wurden vollständig neu aus den mathematischen Definitionen erstellt (`planes_and_aut.py`, `verify_all.c`, `run.sh`), ohne Code aus `mds_4_11_9/` oder `mds_4_11_9_claude/` zu verwenden und ohne `nauty`:

- **Konstruktion und Axiomprüfung der vier Ebenen der Ordnung 9:**
  1. *Desarguessch `PG(2, 9)`:* normierte 1D-/2D-Unterräume über `GF(9) = F_3[i]/(i² + 1)`.
  2. *Hall:* Translationsebene `y = x ⋆ m + c` über dem Dickson-Rechtsfastkörper `N_9` (`a ⋆ b = ab` für `b = 0` oder Quadrat in `GF(9)^×`, sonst `a³b`; Rechtsdistributivität, Assoziativität und `288` Verletzungen der Linksdistributivität geprüft).
  3. *Dual Hall:* Transposition der Inzidenzmatrix von Hall.
  4. *Hughes:* Punkte `N_9³ \ {0}` mod Rechtsmultiplikation mit `N_9^×`, Singer-Matrix `A = M²` der Ordnung `13` in `GL(3, 3)` (`M` Begleitmatrix von `x³ + 2x + 1`), 7 Basisgeraden `x + t ⋆ y + z = 0` für `t ∈ {1} ∪ (N_9 \ F_3)` unter `⟨A⟩`.
  - Alle vier Ebenen erfüllen sämtliche Axiome einer projektiven Ebene der Ordnung 9 (je 91 Punkte, 91 Geraden, Grad 10, eindeutige Verbindungsgerade und eindeutiger Schnittpunkt; sowohl in Python als auch unabhängig in C geprüft).

- **Paarweise Nicht-Isomorphie und exakte Kollineationsgruppenordnungen (ohne `nauty`):**

  | Ebene | `|Aut(Π)|` (exakt) | Translationsgeraden / -punkte | Fano-Vierecke | `diag_cnt`-Verteilung |
  |---|---:|---|---|---|
  | desarguessch | **84 913 920** (`42 456 960 · 2`) | `91` / `91` | `0` | `0×91` |
  | Hall | **311 040** (`81 · 3 840`) | `1` / `0` | `362 880` | `11 520×81, 15 552×10` |
  | dual Hall | **311 040** (`81 · 3 840`) | `0` / `1` | `362 880` | `12 096×90, 0×1` |
  | Hughes | **33 696** (`5 616 · 6`) | `0` / `0` | `235 872` | `7 776×91` |

  - Die Gruppenordnungen stimmen exakt mit den Literaturwerten überein (`|PΓL(3,9)| = 84 913 920`, `311 040`, `311 040`, `33 696`).
  - **Hall vs. dual Hall:** eindeutig getrennt sowohl durch zentrale Kollineationen (`1` Translationsgerade, `0` Translationspunkte vs. umgekehrt) als auch durch die Fano-Signatur (`diag_cnt`: `11 520×81, 15 552×10` vs. `12 096×90, 0×1`) und die Punkt-Fahnenprofile (s. u.).
  - **Hughes-Invarianz:** `PGL(3, 3) ≅ SL(3, 3)` (Ordnung `5 616`, Erzeuger `S, T` direkt auf der Ebene als Kollineationen bestätigt) wirkt treu auf der Baer-Unterebene `PG(2, 3)`. Dass die 13 Baer-Punkte unter *allen* Automorphismen von Hughes invariant sind, ist rein kombinatorisch durch das Punkt-Fahnenprofil bewiesen (die 13 Baer-Punkte haben `{0⁶, 54⁴}`, die übrigen 78 Punkte `{0, 36⁹}`). Der punktweise Stabilisator eines Baer-Vierecks hat per erschöpfendem Backtracking exakt Ordnung `6`, also `|Aut(Hughes)| = 5 616 · 6 = 33 696`.

- **Kandidatenzahl für alle 910 Fahnen `(P, ℓ∞)` je Ebene (Bitmasken-Backtracking in C):**

  | Ebene | Verteilung über alle 910 Fahnen | Min / Max | Punkt-Fahnenprofile |
  |---|---|---:|---|
  | desarguessch | **`648×910`** | `648 / 648` | `91×{648¹⁰}` |
  | Hall | `0×10, 96×810, 216×90` | `0 / 216` | `81×{96¹⁰}, 10×{0, 216⁹}` |
  | dual Hall | `0×10, 96×810, 216×90` | `0 / 216` | `90×{96⁹, 216}, 1×{0¹⁰}` |
  | Hughes | `0×156, 36×702, 54×52` | `0 / 54` | `13×{0⁶, 54⁴}, 78×{0, 36⁹}` |

  - Exakte Übereinstimmung mit Opus (`MDS_4_11_9_OPUS.md` §2) und Claude (Nachtrag 126).

- **Schichtzerlegung im desarguesschen Fall und `nauty`-freier RS-Nachweis:**
  - Für eine Fahne von `PG(2, 9)` ist `X` ein `OA(81; 2, 9, 9)`, und `X ∪ U` (`81 + 648 = 729` Wörter) ist ein `OA(729; 3, 9, 9)` (alle `84 × 729` Tripel exakt einmal).
  - Paarübereinstimmungen in `U`: `ag=0: 84 240`, `ag=1: 43 740`, `ag=2: 81 648` (Summe `209 628 = C(648, 2)`).
  - Vollständige MRV-Suche über alle `2 916` Paarbedingungen liefert **genau `8`** `OA(81; 2, 9, 9)`-Schichten in `U`. Diese `8` Schichten sind bereits paarweise disjunkt und überdecken alle `648` Kandidaten exakt — also gibt es **genau `1` Zerlegung** in `8` Schichten.
  - Der zusammengesetzte Code ist ein `OA(729; 3, 10, 9)` mit `min_dist = 8` (alle `120` Spaltentripel und alle `C(729, 2)` Wortpaare direkt geprüft).
  - **Ohne `nauty` und ohne Segre:** Für den doppelt erweiterten RS-Code `RS[10, 3, 8]_9 = {(a + bm + cm²)_{m∈GF(9)} ∥ c}` liefert `c = 0` eine affine Ebene `X` von `PG(2, 9)`; die `648` Codewörter mit `c ≠ 0` erscheinen alle in der (genau `648`-elementigen) Menge dualer Bögen dieser Fahne, und die `8` Scheiben `c = 1, …, 8` sind `8` disjunkte `OA(81; 2, 9, 9)`-Schichten. Wegen der Eindeutigkeit der 8-Schichten-Zerlegung ist der eindeutige `(10, 9³, 8)_9`-Code aus `PG(2, 9)` **identisch** zu `RS[10, 3, 8]_9`.

- **Überdeckungsradius von `RS[10, 3, 8]_9` (mit eigenem Körper `GF(9) = F_3[w]/(w² + w + 2)`):**
  - Direkt geprüft: `min_d([10, 3]) = 8`, `min_d([9, 3]) = 7`; alle `210` bzw. `126` Paritätsrelationen haben volle Trägermenge `4` und sind zu sämtlichen `729` Codewörtern orthogonal.
  - Äquivalenz-Stichprobe `d_H(w, C_10) ≤ 6 ⇔ ∃S: ⟨h_S, w⟩ = 0` auf `49 309` Wörtern gegen alle `729` Codewörter: `49 309 / 49 309 OK`.
  - **Ergebnis `[10, 3, 8]_9`:** Unter allen `9⁷ = 4 782 969` Wörtern `(0, 0, 0, *)` gibt es **`0`** Wörter im Abstand `≥ 7` — bestätigt sowohl per DFS (`145` Knoten) als auch per ungepruntem Brute-Force-Lauf über alle `4 782 969` Wörter.
  - **Zeuge für `ρ = 6`:** `0001121234` hat direkten Mindestabstand `6` zu allen `729` Codewörtern.
  - **Gegenkontrolle `[9, 3, 7]_9` (ohne Unendlich-Spalte):** Genau **`8`** Wörter `(0, 0, 0, *)` im Abstand `≥ 6` (`DFS-Knoten: 145`), nämlich die `8` von `0` verschiedenen Skalarmultipla von `(0, 0, 0, 1, 1, 1, 2, 2, 2)` (im Code: `000111222`, `000222111`, `000333666`, `000444888`, `000555777`, `000666333`, `000777555`, `000888444`). Für alle 8 wurde direkt gegen sämtliche `729` Codewörter `min_dist = 6` bestätigt. Alle `8 × 9 = 72` Erweiterungen um `x_9 ∈ GF(9)` haben in `RS[10, 3, 8]_9` höchstens Abstand `6` (`0` mit `d ≥ 7`).

- **Hardware, Laufzeit, Reproduktion und Gates:**
  - Intel Xeon @ 2,00 GHz (4 vCPU, praktisch 1 Thread), 15 GiB RAM, `gcc -O3`, Python 3.12.
  - Gesamtlauf `./run.sh`: `verify_all` `5,47 s`, Python-Teil ca. `19 s` (zusammen ca. `24 s`).
  - `output.txt` SHA-256: `6476468fcaff39b94cdc20fec8b3c2be78e52a9df0e72414bce771e469a5b020` (alle 5 Hashes in `scripts/fernziel/mds_4_11_9_gemini/SHA256SUMS`).
  - `sha256sum -c verifiers/SHA256SUMS`: `3/3 OK`; `python3 verifiers/test_verifiers.py`: `23/23 PASS`; `git diff main -- verifiers/`: leer.

---

### Befunde (`K1`–`K9`)

| ID | Ort | Art | Befund und Reparatur |
|---|---|---|---|
| **K1** | [`MDS_4_11_9_OPUS.md`](MDS_4_11_9_OPUS.md) §1.1 (Z. 32–33); `pipeline.py` Z. 6; `indep.py` Z. 9, 156 | Redaktionelle Unschärfe (folgenlos) | In Schritt 2 ist `U` die Menge der `q^t − q^{t-1}` Kandidaten (bereits disjunkt zu `X`), in Schritt 3 wird dennoch `U \ X` geschrieben. Der Code implementiert korrekt `U`. **Reparatur:** In Schritt 3 `U` schreiben (oder in Schritt 2 `U` als ganzes `OA(q^t; t, k, q)` definieren). |
| **K2** | [`MDS_4_11_9_OPUS.md`](MDS_4_11_9_OPUS.md) §1.1 (Z. 29–35) | Implizite Voraussetzung (in B und C erfüllt) | Die Disjunktheit der Schichten `C_s` (und von `X` und `U`) benötigt `k ≥ t` (für B: `9 ≥ 3`, für C: `10 ≥ 4`). Die Fortsetzung der Äquivalenz nutzt die Untergruppe `(S_q ≀ S_k) × {id}` (Symbol `0` in Spalte `k+1` fest). **Reparatur:** Beide Halbsätze in §1.1 ergänzen. |
| **K3** | [`MDS_4_11_9_OPUS.md`](MDS_4_11_9_OPUS.md) §1.3 (Z. 53); `Nachtrag 126` Z. 1454 | Ungenaue Zitation (Aussage wahr) | Die eindeutige Ergänzbarkeit von Netzen mit Defizienz `1` gilt elementar für alle `n ≥ 1` (klassisch / Bruck 1951); Shrikhande (1961) behandelte Defizienz `2` (`n ≠ 4`). **Reparatur:** Quelle präzisieren oder die 3-Zeilen-Begründung ergänzen. |
| **K4** | [`MDS_4_11_9_OPUS.md`](MDS_4_11_9_OPUS.md) §1.3 (Z. 53) | Kurzer impliziter Zwischenschritt (Aussage wahr) | Gleichsetzung „Spezies von 7-MOLS(9)“ = „Code-Äquivalenzklassen von `OA(81; 2, 9, 9)`“ = „Fahnenbahnen `Aut(Π) ↷ (P, ℓ∞)`“ wird nicht kurz begründet. **Reparatur:** Hinweis, dass `S_9 ≀ S_9` auf `OA(81; 2, 9, 9)` exakt die Netzisomorphismen sind, die sich eindeutig auf Fahnen der projektiven Ergänzung fortsetzen. |
| **K5** | [`MDS_4_11_9_OPUS.md`](MDS_4_11_9_OPUS.md) §4 (Z. 89–90) | Kleine Lücke im Nebenbefund & unpräzises Erinnerungszitat (für Nr. 317 folgenlos) | `0` Wörter im Abstand `≥ 7` beweist `ρ ≤ 6`, nicht `ρ = 6` (ein Zeuge für Abstand `6`, etwa `0001121234`, fehlt im Text). Die aus der Erinnerung zitierte Formel „Dür (`n − k − 1`)“ (korrekt mit `C` markiert) gilt nicht uneingeschränkt: für `[10, 2, 9]_9` ist `ρ = 8 = n − k` (Kegelschnitt/`(q+1)`-Arc), nicht `7`. **Reparatur:** Zeugen für Abstand `6` ergänzen; Dür 1994 vor Zitation im Original prüfen. |
| **K6** | [`scripts/fernziel/mds_4_11_9/indep.py`](../../scripts/fernziel/mds_4_11_9/indep.py) Z. 87, 119 | Prüfumfang im Zweitprogramm (folgenlos) | `min_dist` von `RS` wird nur auf `RS[:200]` geprüft statt auf allen `729` Wörtern (durch `relation()` Z. 108 implizit mitabgedeckt). Eine Gegenkontrolle `[9, 3]` fehlt in `indep.py`. In Z. 119 steht „Abstand 7“ statt „≥ 7“ (geprüft wird korrekt `≥ 7`). **Reparatur:** Linearität (`w ≠ 0` für alle `729` Wörter) prüfen und Gegenkontrolle `[9, 3]` übernehmen. |
| **K7** | [`R3_TQ_ABNAHME_2_CLAUDE.md`](R3_TQ_ABNAHME_2_CLAUDE.md) Nachtrag 126 (Z. 1457, 1470) | Geschlossene Prüflücke | Claudes Nachrechnung übernahm `planes.py` und prüfte weder `|Aut|` noch die Eindeutigkeit der Schichtzerlegung. Durch die hier vorgelegte komplett unabhängige Konstruktion, `|Aut|`-Bestimmung und Schichtzerlegung ist dieser Vorbehalt geschlossen. |
| **K8** | [`MDS_4_11_9_OPUS.md`](MDS_4_11_9_OPUS.md) Z. 81; `indep.py` Z. 88–90 | Werkzeugabhängigkeit geschlossen | Die Gleichheit der einzigen Klasse aus B mit `RS[10, 3, 8]_9` hing bei Opus an `nauty`. Unsere Prüfung weist sie direkt ohne `nauty` (und ohne Segre-Satz) nach. |
| **K9** | [`MDS_4_11_9_OPUS.md`](MDS_4_11_9_OPUS.md) Z. 80; `Nachtrag 126` Z. 1455 | Redaktionelle Präzisierung | Statt „`U \ X` enthält 8 Teilnetze und genau 1 Partition“ klarer: Die `648` Kandidaten in `U` enthalten genau `8` `OA(81; 2, 9, 9)`-Teilnetze, die bereits paarweise disjunkt sind und `U` exakt überdecken; daher gibt es genau `1` Partition. (Code-Audit von `cand.c` und `dlx.c` ergab keine Logikfehler; `cand.c` prüft lediglich kein `k > 32`.) |

---

## Teil 2 – Was sich ergibt (Vermutungen, keine Beweise)

1. **Reichweite für `(5, 11, 9)` (D, Vermutung):** Anders als in Opus' optimistischer Einschätzung (§8 Punkt 3) dürfte derselbe Schichtschritt für `(5, 11, 9)` **deutlich schwieriger** sein: Verkürzen führt auf `(10, 9⁴, 7)_9` und weiter auf `(9, 9³, 7)_9`, wo die Übereinstimmungsschranke von `2` auf `3` steigt (geometrisch: 9 Geraden, keine **vier** kopunktal). Dadurch könnten sowohl die Kandidatenmengen als auch die Zahl der exakten Überdeckungen und der (möglicherweise nichtlinearen) Klassen von `(9, 9³, 7)_9` und `(10, 9⁴, 7)_9` stark anwachsen. Eine kleine Pilotrechnung (`agree ≤ 3`) auf je einer Fahne pro Ebene würde schnell zeigen, ob der Weg überhaupt trägt.
2. **Rechnerfreier Beweis des Überdeckungsradius (D, Vermutung):** In unserer `[9, 3, 7]_9`-Gegenkontrolle sind die einzigen `8` Wörter `(0, 0, 0, *)` im Abstand `≥ 6` die `8` von `0` verschiedenen Skalarmultipla von `(0, 0, 0, 1, 1, 1, −1, −1, −1)` — also Funktionen, die auf den drei Nebenklassen von `F_3` in `GF(9)` konstant sind und die Werte `{0, c, −c}` annehmen. Diese markante Struktur spricht dafür, dass ein kurzer algebraischer Beweis (etwa über quadratische Interpolation auf den drei `F_3`-Nebenklassen oder Dür 1994) sowohl die Charakterisierung der `8` Löcher in `[9, 3, 7]_9` als auch ihr vollständiges Verschwinden bei Hinzunahme der `∞`-Spalte in `[10, 3, 8]_9` rechnerfrei liefern könnte.
3. **Einbruch der dualen Bögen in nicht-desarguesschen Ebenen (D, Vermutung):** Die drastische Lücke zwischen `PG(2, 9)` (`648` überall) und den drei nicht-desarguesschen Ebenen (maximal `216` in Hall/dual Hall, `54` in Hughes) deutet darauf hin, dass ein analoger Fahnenfilter prinzipiell auch bei größeren Ordnungen `q` mit klassifizierten Ebenen (sofern eine Ebenenklassifikation existiert) den Schritt `(q+1, q³, q−1)_q` stark auf den desarguesschen Fall einschränkt. Für `q ≥ 11` fehlt allerdings die vollständige Ebenenklassifikation, sodass der direkte Engpass dort nicht im Fahnenfilter, sondern in der Klassifikation der `(q, q², q−1)_q`-Netze liegt.
