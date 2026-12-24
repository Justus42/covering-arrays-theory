# SDP3: 3-Punkt-SDP als Untergrenze bei `t = q`, `k = q + 2` (Lemma-Z-Ecke)

- **Datum/Phase:** 23.12.2026, Fernziel R3 / Lemma Z, Werkzeug A5 aus dem Methoden-Screening ([Nachtrag 220](R3_TQ_ABNAHME_2_CLAUDE.md)).
- **Ausführung:** Claude Code (Opus). **Nicht gegengelesen**; alle Aussagen höchstens Status C bis zur Gegenlese aus einer anderen Modellfamilie.
- **Lauf-ID:** `SDP3-TQ`.
- **Zielzellen:** `CA(N; 3, 5, 3)`, `CA(N; 4, 6, 4)`, `CA(N; 5, 7, 5)`; Positivkontrolle `CA(N; t, t+2, 2)`, `t = 2..7`; Trendpunkte `CA(N; 6, 8, 6)`, `CA(N; 7, 9, 7)`.
- **Code und Daten:** [`scripts/fernziel/sdp3/`](../../scripts/fernziel/sdp3/) (`run_all.sh`, [`output.txt`](../../scripts/fernziel/sdp3/output.txt), `laeufe.jsonl`, `zertifikate/`, `SHA256SUMS`).

## 0. Ergebnis

**Die 3-Punkt-SDP schlägt keine bekannte Schranke.** Sie liegt über der 2-Punkt-Schranke, aber an allen drei Zielzellen unter dem bekannten Wert. Ihr Überschuss `d/q^{q−2}` **fällt** mit `q`, während der Überschuss der bekannten kombinatorischen Untergrenzen steigt. Zahlen aus [`output.txt`](../../scripts/fernziel/sdp3/output.txt); „zertifiziert“ heißt: rationales duales Zertifikat, löserfrei und exakt nachgeprüft (§4).

| Zelle | 2-Punkt (sq) | 3-Punkt cube | 3-Punkt festes `N` | bekannt | Abstand |
|---|---|---|---|---|---|
| `(3,5,3)` | 28 | 31 | **32** | 33 (exakt) | 1 |
| `(4,6,4)` | 261 | 278 | **278** | ≥ 294 (Nr. 277) | 16 |
| `(5,7,5)` | 3154 | 3281 | **3284** | ≥ 3459 (Nr. 278) | 175 |
| `(6,8,6)` | 46928 | 48092 | **48113** | ≥ 50191 (Nr. 279) | 2078 |
| `(7,9,7)` | 826756 | 838358 (zert.), 840345 (num.) | nicht zertifiziert | – | – |

Überschuss über `q^q`, gemessen in `q^{q−2}`:

| `q` | 2-Punkt | 3-Punkt cube (num.) | 3-Punkt festes `N` (zert.) | bekannte Untergrenze |
|---|---|---|---|---|
| 3 | 0,333 | 1,300 | 1,667 | 2,000 (exakt) |
| 4 | 0,312 | 1,330 | 1,375 | 2,375 |
| 5 | 0,232 | 1,246 | 1,272 | 2,672 |
| 6 | 0,210 | 1,108 | 1,124 | 2,728 |
| 7 | 0,191 (num.) | 1,000 (num.) | – | – |

**Belegart:** Schranken in der ersten Tabelle (außer `q = 7` „num.“): Rechnung mit exaktem rationalem Zertifikat, löserfrei nachgeprüft (`pruefe_zertifikat.py`; für 2-Punkt und `q = 2` mit derselben exakten Routine in `sdp3_solve.py`). Werte mit Nachkommastellen: numerisch (Clarabel 0.11.1, Gegenprobe SCS 3.4.0). Modell und Blockzerlegung: eigene Herleitung (Argument, §1–2), Blockzerlegung durch Brute-Force-Vergleich geprüft (§3). Trendaussage: drei bzw. vier Messpunkte, kein Beweis.

**Vorlauf:** Die 3-Punkt-SDP für diese Zellen ist **nicht neu**. [`TB_SDP.md`](TB_SDP.md) (04.12.2026, Ansatz `TB-SDP`, geparkt) hat sie bereits gerechnet: `(4,6,4)` 278, `(5,7,5)` 3281 (Würfelziel) bzw. 3284 (festes `N`), nur numerisch. Das Screening (Nachtrag 220) nennt A5 als „neu“; das stimmt nicht. Dieser Lauf ist eine **unabhängige Neuherleitung** (eigener Code, tb_sdp nicht verwendet) und trifft TB-SDP auf allen gemeinsamen Werten bis auf die gerundete Stelle: `(3,5,3)` 30,222 / 30,736 / 30,899; `(4,6,4)` 273,718 / 276,713 / 277,286; `(5,7,5)` 3258,738 / 3275,766 / 3280,804 (lin / sq / cube). **Neu** sind: exakte Zertifikate statt Gleitkomma, festes `N` bei `(3,5,3)` (32) und `(6,8,6)` (48113), der Trend in `q`.

## 1. Modell

`CA(N; q, q+2, q)` ohne doppelte Zeilen ist eine Menge `C ⊆ [q]^n`, `n = q + 2`, die jede kombinatorische 2-Fläche `F = {w : w_c = a_c, c ∉ {i, j}}` trifft. Streicht man doppelte Zeilen, bleibt die Überdeckung erhalten; das Minimum wird also von einer Menge angenommen. Mit `x_u = [u ∈ C]` und `g_F = |C ∩ F| − 1 ≥ 0`. (Argument)

**Variablen.** Für Mengen `T` mit `1 ≤ |T| ≤ 3` ist `y(T) = Pr_σ[T ⊆ σC]`, σ gleichverteilt in `G = S_q ≀ S_n` (Symbolpermutation je Spalte, Spaltenpermutation). `y` hängt nur von der `G`-Bahn ab: ein Wort; zwei Wörter im Abstand `d`; drei Wörter, beschrieben durch die sortierten Anzahlen `a ≤ b ≤ c` der Koordinaten mit genau einem gleichen Paar und die Anzahl `e` mit drei verschiedenen Werten. Für `q = 5` sind das 95 Variablen. Es gilt `y(T) = #{Mengen der Bahn in C}/|Bahn|`. (Argument; geprüft an echten Arrays, §3)

**Gültigkeit.** Jedes `σC` ist wieder eine Überdeckung. Jede Bedingung unten gilt für die 0/1-Momente einer festen Überdeckung und ist linear bzw. PSD in diesen Momenten. Mittelung über `σ` erhält sie. (Argument)

| Nr. | Bedingung | Herkunft |
|---|---|---|
| (M) | `[[1, y(v)], [y(u), y(u,v)]] ⪰ 0` über `[q]^n` | `E (1,x)(1,x)ᵀ` (Delsarte/Krawtchouk) |
| (M1) | `(y(0,u,v))_{u,v} ⪰ 0` | `E x_0 x xᵀ` (Schrijver) |
| (M2) | `[[1 − y₁, y(v) − y(0,v)], [·, y(u,v) − y(0,u,v)]] ⪰ 0` | `E (1 − x_0)(1,x)(1,x)ᵀ` |
| (MF) | `[[q² y₁ − 1, Σ_{w∈F} y(v,w) − y(v)], [·, Σ_{w∈F} y(u,v,w) − y(u,v)]] ⪰ 0`, `F` feste Fläche durch 0 | `E g_F (1,x)(1,x)ᵀ` (Lasserre-Lokalisierung der Überdeckung) |
| (SA) | Produkte von Literalen `x_u`, `1 − x_u` über alle Paar- und Tripelbahnen ≥ 0 | Sherali–Adams |
| (L1) | `E g_F ≥ 0`, `E x_u g_F ≥ 0`, `E (1 − x_u) g_F ≥ 0` | Überdeckung, Grad 1 |
| (L2) | `E x_u x_v g_F`, `E x_u (1 − x_v) g_F`, `E (1 − x_u)(1 − x_v) g_F ≥ 0` | Überdeckung, Grad 2 (Tripel) |

**Die Überdeckung als lineare Bedingungen auf den 3-Punkt-Variablen** sind (L1) und (L2). Ausgeschrieben, mit `F` fest: `E x_u x_v g_F = Σ_{w∈F} y({u,v,w}) − y({u,v})`. Darin kommen nur Mengen mit höchstens drei Wörtern vor, und `y` hängt nur von deren Bahn ab. (L2) wird für Vertreter `(u, v)` aller Bahnen des Stabilisators von `F` angesetzt; für `q = 5` sind das nach Entfernen von Duplikaten 840 Zeilen. Begründung: `g_F ≥ 0` für jede Überdeckung und jedes `F`, Literale sind ≥ 0. (Argument)

**Stufen.** `2pt`: nur Variablen `y₁, y_d`; (M), (SA) für Paare, (L1). Das ist die Delsarte-LP mit den Flächenbedingungen ersten Grades. `3pt`: alles. Jede `2pt`-Bedingung ist in `3pt` enthalten, also gilt 3-Punkt ≥ 2-Punkt (Argument). Zusätzlich ist (M) = (M1) + (M2) nach Rändern, also schon impliziert.

**Ziele.** `|C| = qⁿ y₁`, `|C|² = qⁿ Σ_u y(0,u)`, `|C|³ = qⁿ Σ_{u,v} y(0,u,v)` (an echten Arrays geprüft, §3). Gerechnet: Minimum je Ziel (`lin`, `sq`, `cube`; Schranke = `p`-te Wurzel), und festes `N`: alle drei Gleichungen zugleich.

## 2. Symmetriereduktion (eigene Herleitung)

(M), (M1), (M2) sind invariant unter dem Stabilisator von 0, `S_{q−1} ≀ S_n`; (MF) unter dem Stabilisator von `F`, `(S_q ≀ S_2) × (S_{q−1} ≀ S_{n−2})`.

- Feste Koordinate (`S_{q−1}` fixiert Symbol 0): `C^q = U ⊕ W`, `U = ⟨e₀, f⟩`, `f = Σ_{s≠0} e_s`, `W = U^⊥` (Standarddarstellung von `S_{q−1}`, Vertreter `w₀ = e₁ − e₂`).
- Freie Koordinate (volle `S_q`): `C^q = ⟨𝟙⟩ ⊕ std` (Vertreter `w₁ = e₀ − e₁`).
- Isotypische Komponente `(B, A)`: `W` auf den festen Koordinaten in `A`, `std` auf den freien in `B`. Die invariante Matrix wirkt dort als `X_{B,A} ⊗ I` mit `X_{B,A}` auf `U^{⊗m}`, `m` = Zahl der festen Koordinaten außerhalb `A`. `X_{B,A}` ist `S_m`-invariant und hängt wegen der Spaltensymmetrie nur von `|A|`, `|B|` ab (`B = {1}` ≅ `B = {2}`).
- `U ≅ C²` mit `S_m`: Schur–Weyl. Je `k = 0..⌊m/2⌋` liegt `b_{k,i} = h^{⊗k} ⊗ s_i` (`h = e₀⊗f − f⊗e₀`, `s_i` = Summe über `i`-Teilmengen mit `f`, sonst `e₀`) im Isotyp `(m−k, k)` und im Gewichtsraum `k + i`. Dieser Schnitt ist eine einzige Kopie des Isotyps. Der nilpotente Hebeoperator `e₀ ↦ f` vertauscht mit `S_m`, tötet `h` und bildet `b_{k,i}` auf ein Vielfaches von `b_{k,i+1}` ab. Also stehen die `b_{k,i}` in allen Kopien an derselben Stelle, und `G_{k}[i,j] = b_{k,i}ᵀ X b_{k,j}` (Größe `m − 2k + 1`) ist kongruent zum Multiplizitätsblock. Damit gilt `X ⪰ 0 ⇔ alle G ⪰ 0`. Der Rand gehört zur trivialen Komponente (`A = B = ∅`, `k = 0`).
- Die Einträge werden exakt als ganzzahlige Linearformen in `y` berechnet: Erzeugendenpolynom über die fünf Typen geordneter Tripel je Koordinate, Singulett-Paare als Zwei-Koordinaten-Faktor, `s_i` über Marker `xⁱ yʲ`. Differenzen wie `y(u,v) − y(0,u,v)` werden erst nach dem Koordinatenprodukt gebildet.

Größe bei `q = 5`: 96 PSD-Blöcke, größter 9×9; 1420 lineare Bedingungen. Aufbau 0,4 s, Lösen unter 1 s. Literatur (Schrijver 2005; Gijswijt–Schrijver–Tanaka 2006; Gijswijt–Polak, arXiv 2504.01932) habe ich in diesem Lauf **nicht** nachgelesen. Die Herleitung oben ist eigenständig und wird nur durch §3 gestützt.

## 3. Prüfungen (alle bestanden, in `output.txt`)

- **`test_blocks.py`** baut alle vier Matrixtypen voll über `[q]^n` auf, mit zufälligen Bahnwerten. Geprüfte Fälle: `(q,n) ∈ {(2,3),(2,4),(2,5),(3,3),(3,4),(3,5),(4,3),(4,4),(5,3)}`. (1) Jeder Blockeintrag gleicht `b_iᵀ X b_j` mit explizit aufgebauten Vektoren. (2) Die Dimensionen mit Vielfachheit addieren sich zur vollen Größe. Die Spuren von `X`, `X²` und `X³` stimmen überein. Das Spektrum ist die Vereinigung der Blockspektren. Ein erster Entwurf scheiterte hier an (M2) und (MF), weil Differenzen vor dem Koordinatenprodukt gebildet wurden; behoben.
- **`test_valid.py`**: Getestet an gierig ausgedünnten echten Überdeckungen mit `(q,n) = (2,4)`, `(2,5)`, `(3,4)`, `(3,5)` und `(4,4)`. Aus jeder werden die exakten `y` gebildet. Alle Bedingungen halten exakt, PSD per rationalem LDLᵀ. Die drei Ziele ergeben genau `|C|`, `|C|²` und `|C|³`. Negativkontrolle: Mengen mit `q^{n−2} − 1` Zeilen verletzen in allen Fällen. Nur zur Information: Eine einzelne geleerte Fläche wird nicht immer gesehen, etwa bei `(3,5)`. Das ist erwartet, denn die Bedingungen sind Mittel.
- **Positivkontrolle `q = 2`:** `CAN(t, t+2, 2) = 5, 10, 21, 42, 85, 170` für `t = 2..7` wird von der 3-Punkt-SDP genau getroffen, zertifiziert. Die 2-Punkt-Stufe gibt 5, 9, 18, 35, 70, 140, liegt also ab `t = 3` darunter. Bei `q = 3` liegt sie mit 32 eine Zeile unter dem exakten Wert 33.
- **Gegenprobe SCS** (Würfelziel, numerisch): 30,8991 / 277,2773 / 3280,5930 bei `q = 3 / 4 / 5`. Clarabel liefert 30,8991 / 277,2861 / 3280,8037.

## 4. Zertifikate

**Würfelziel.** Aus der Dualen werden rationale Größen gebildet: `λ ≥ 0` und `Z_j = c·(S L)(S L)ᵀ`, mit `L` rational aus der Eigenzerlegung und `S` den Zweierpotenz-Skalierungen. Damit ist `Z_j` nach Bau PSD. Das Residuum `r = c − Aᵀλ − Σ adj Z_j` wird exakt berechnet. Für jedes echte Array mit höchstens `N_max` Zeilen gilt `0 ≤ y_T ≤ min(C(N_max, |T|)/|Bahn T|, N_max/qⁿ)`. Daraus folgt `N³ ≥ D + r₁ N/qⁿ − pen(N_max)`. `CAN ≥ B` folgt, wenn die rechte Seite für alle `N ∈ [q^{n−2}, B−1]` größer als `N³` ist. Unter `q^{n−2}` gibt es kein Array, weil die Projektion auf `n − 2` Spalten surjektiv sein muss. (Argument + exakte Rechnung)

**Festes `N`** (Farkas): An einem `N` wird `min t` gelöst, unter `F_j(y) + tI ⪰ 0`, `Ay − b + t ≥ 0` und den drei Gleichungen. Die Duale gibt `(λ, Z, μ)`. Für jedes echte Array mit `N' ≤ N` Zeilen gilt `0 ≥ D + μ·(N', N'², N'³) + r₁N'/qⁿ − pen(N)`. Ist die rechte Seite für alle `N'` eines Intervalls positiv, sind diese `N'` unmöglich. Je ein Zertifikat bei `N = 31`, `3283` und `48112` schließt schon das ganze Intervall ab `q^{n−2}` aus.

**Löserfreie Nachprüfung:** `pruefe_zertifikat.py` importiert nur `sdp3_core`. Es prüft jede benutzte lineare Zeile gegen die neu erzeugte Liste gültiger Bedingungen, ebenso Gewicht ≥ 0. Jeden PSD-Block erzeugt es neu und rechnet die Identität in `Fraction` nach. Ergebnis: 7 Zertifikate in `zertifikate/`, alle OK. Daraus folgt `N ≥ 32 / 278 / 3284 / 48113` bei `q = 3 / 4 / 5 / 6`. Manipulationstest (nicht abgelegt): eine um 1 erhöhte Behauptung, ein negatives Gewicht und eine veränderte Zeile werden jeweils abgelehnt.

**Grenze bei `q = 7`:** Clarabel endet `AlmostSolved` (relative Lücke ≈ 2·10⁻⁷), `sq` mit `solver_error`. Das Würfelzertifikat trägt nur `N ≥ 838358`, numerisch sind es 840345. Ein Farkas-Zertifikat bei 840344 schließt nichts aus. Werte bei `q = 7` gelten daher als **numerisch**.

## 5. Einordnung (Auftrag Punkt 4)

1. **Schlägt nicht.** An `(4,6,4)` fehlen 16 Zeilen zu Nr. 277 (294), an `(5,7,5)` 175 zu Nr. 278 (3459), an `(6,8,6)` 2078 zu Nr. 279 (50191). Bei `q = 3` fehlt eine Zeile zum exakten Wert. (exakt zertifiziert für die SDP-Seite; die Vergleichswerte stammen aus dem Repo, Nr. 277–279 Belegart B laut Abnahme 2)
2. **Trend.** Der SDP-Überschuss `d/q^{q−2}` (festes `N`, zertifiziert) fällt: 1,67, 1,38, 1,27, 1,12 für `q = 3..6`. Das Würfelziel gibt numerisch 1,30, 1,33, 1,25, 1,11, 1,00 für `q = 3..7`. Die 2-Punkt-Stufe fällt ebenso, von 0,33 auf 0,19. Die bekannten Untergrenzen steigen dagegen: 2,00, 2,38, 2,67, 2,73. (Rechnung; Extrapolation ist Vermutung, Status D)
3. **Lesart.** In der Fensterform `q^q + C·q^{q−2}` liefert die 3-Punkt-SDP in den gerechneten Fällen `C ≈ 1,0–1,4`, mit fallender Tendenz. Sie zeigt kein Anzeichen von `C → ∞` (Lemma Z) und bleibt unter den kombinatorischen Kopplungsschranken. Das bestätigt die Einschätzung aus TB-SDP §5: Tripelmittel sehen die Ganzzahligkeits- und Symbolschnitt-Argumente von Nr. 277–279 nicht. Der Großteil des Gewinns über die 2-Punkt-Stufe kommt dort aus der Flächenlokalisierung (MF), laut TB-SDP-Ablation; hier nicht neu gerechnet. (Rechnung + Einschätzung, Status D)
4. **Folgerung.** A5 trägt für Lemma Z nicht. Eine Wiederaufnahme lohnt nur mit einer Stufe über Tripel hinaus, etwa 4-Mengen für `x_0 · g_F`, oder mit den Schnitten aus Nr. 277–279 als zusätzlichen Ungleichungen. Dafür bräuchte es eine Vorhersage, warum `C` dann wächst. (Einschätzung)

## 6. Laufdaten

- **Hardware:** Intel Xeon @ 2,10 GHz, 4 Threads, 15 GB, Cloud-Container.
- **Software:** Python 3.13.18, numpy 2.5.3, scipy 1.18.1, cvxpy 1.10.0, Clarabel 0.11.1, SCS 3.4.0 (`pip install cvxpy clarabel scs`, nicht gepinnt).
- **Laufzeit:** `run_all.sh` insgesamt 1 min 45 s. Tests darin ≈ 9 s, Zertifikatsprüfung ≈ 2 s. Längste Einzelrechnung: festes `N` bei `q = 6` mit 26 s. Bei `q = 5` braucht die ganze Zelle 17 s, also deutlich unter der 1-h-Grenze.
- **Seeds:** Löser deterministisch. Die Tests nutzen feste Seeds (1, 2, 7). **Durchsatz** (`moves/sec`): entfällt, keine Suche.
- **Bestwert:** zertifiziert `CAN(3,5,3) ≥ 32`, `CAN(4,6,4) ≥ 278`, `CAN(5,7,5) ≥ 3284`, `CAN(6,8,6) ≥ 48113`. Alle liegen unter den bekannten Werten.
- **Belegart:** Heuristik/Relaxation erfolglos gegen die bekannten Schranken. Ursache: Die Relaxation sieht nur Mittel über Tripel, ihr Überschuss fällt in `q`. Die Zahlen selbst sind exakt zertifiziert.

## 7. Reproduktion

```bash
pip install cvxpy clarabel scs
scripts/fernziel/sdp3/run_all.sh            # Tests, Gesamtlauf, Zertifikate, Pruefung -> output.txt, SHA256SUMS
cd scripts/fernziel/sdp3 && python3 pruefe_zertifikat.py zertifikate   # nur Pruefung, ohne Loeser
python3 sdp3_solve.py --q 5 --n 7 --obj farkas --N 3283                 # Einzelrechnung
```

Nicht geändert: THEOREMS, RUN_LOG, STATUS, FERNZIEL, ANSAETZE (Auftrag); `verifiers/` unberührt.
