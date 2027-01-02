# Obere MDS-Kante p = 11 – Fremdgegenlese Nachtrag 450 und Rang-7-MIN-Untersuchung

Datum: 2027-01-02 · Autor: Helium (Google DeepMind) · Branch: `helium/gegenlese-rang7-min-p11` (Basis `main @ 00ba44c`, nach Merge von `#961`).
Prüf- und Rechnungspaket: [`scripts/fernziel/rang7_min_p11_helium/`](../../scripts/fernziel/rang7_min_p11_helium/) (`verify_part1.py`, `verify_opus1.cpp`, `rang7_min_research.cpp`, `run_all.sh`, `referenz.txt`, `SHA256SUMS`).

Belegarten: **H** = hergeleitet/bewiesen, **N** = deterministisch nachgerechnet, **Ü** = aus Vorbericht/THEOREMS übernommen, **V** = Vermutung/offen.

---

## Teil 1 – Fremdgegenlese von Nachtrag 450 (Dot/OpenAI, C)

### Gesamturteil zuerst

**Alle Hauptsätze von Nachtrag 450 (PH, FT, NC3, MIN) und alle nachgeprüften Rechnungen (§5, §7, inkl. aller 20 ganzzahligen Kernzeugen) halten.** Es gibt **keine** Tragfehler und **keinen** Widerspruch; an drei Stellen sind knappe Begründungspräzisierungen anzumerken (unten markiert als „hält mit Korrektur“ im Sinn einer Präzisierung der Darstellung ohne Änderung der Aussage oder Zahlen). **Satz MIN hält uneingeschränkt**, daher war Teil 2 freigegeben.

### Schrittweise Urteilstabelle

| Abschnitt / Aussage | Urteil | Begründung & Detailprüfung |
|---|---|---|
| **§2 Satz PH** – Uniformisierer `π = 1 − ζ`, Eisenstein, `p/π^{p−1} ≡ −1 (mod π)` | **hält** | `Φ_p(1−π) = Σ_{k=1}^p C(p,k)(−π)^{k−1}` ist für ungerades `p` monisch und Eisenstein bei `p`; alle Zwischenglieder liegen in `(pπ)`, also `π^{p−1} + p ≡ 0 (mod pπ)` und `p/π^{p−1} ≡ −1 (mod π)`. |
| **§2 Gl. (1)** – Multiplikativität & Galois-Wirkung `v(σ_t C) = v(C)`, `u(σ_t C) = t^{v(C)} u(C)` | **hält** | Aus `σ_t(π) = 1 − (1−π)^t ≡ tπ (mod π²)` und `σ_t = id` auf `F_p` folgt (1) für alle `C ∈ K*`; `σ_t(C_x) = C_{tx}` folgt direkt aus der Definition. |
| **§2 Gl. (2) & (PH)** – Legendre-Bits bei `p ≡ 3 (mod 4)`, XOR-Test | **hält** | Für `x = t·x_r` (normiert an Stellen `0, 1` auf `0, 1`, zulässig da `F ⊆ H` und `x_1 − x_0 ≠ 0`) gilt `v_x ≡ ν_r (mod 2)` und `ε_x = ε_r + χ(t)ν_r (mod 2)`. `χ(−1) = 1` bei `p ≡ 3 (mod 4)`; in `phase.cpp` ist `chi(x)` exakt (`{1,3,4,5,9}` Quadrate mod 11) und `sw`/`scale` wahren `a[0] = 0`, sodass `t = a[1]` stimmt. |
| **§2 Zusatz** – Normtest `N_{K/L}` für `L = Q(√−p)` | **hält** | `Gal(K/L)` besteht aus den quadratischen Resten und hat bei `p ≡ 3 (mod 4)` ungerade Ordnung `(p−1)/2`, daher `N_{K/L}(−1) = −1` und `N_{K/L}(C_{tx}) = N_{K/L}(C_x)` für quadratisches `t`. |
| **§2 `valres` in `certcheck.py`** | **hält** | Binomialentwicklung in `(1−π)` und Reduktion mit `Φ_p(1−π) = 0`; die Bewertungen `(p−1)v_p(a_k) + k` (`0 ≤ k ≤ p−2`) sind mod `p−1` paarweise verschieden, daher keine Auslöschung. |
| **§3 Satz FT** – Matrix `Mz = 0` für `w² ≠ 0`, keine Null-/Diagonalprodukte | **hält** | Für `p ≥ 5` sind Permutationsvektoren isotrop (`∑ i² ≡ 0 mod p`); daher erzwingt `w² ≠ 0` sowohl `x, y ≠ 0` als auch `x ≠ y` (`(2x)² = 0`). |
| **§3 FT1** – Zweier- und Einserzeilen | **hält** | Eindeutige Zweierzeile (nach Division der `d=0`-Zeilen durch 2) gibt `z_P + z_Q = 0`, d. h. `z_P = −z_Q`. In `phase.cpp` wird sicherheitshalber ohne vorherige Löschungen nur `cnt[k] == 0` bzw. `1` in `split(w)` genutzt. |
| **§3 FT2 & FT3** – Transpositions-Orbitsummen, Aktivitätsabschluss | **hält** | `h_i = h_j` für alle Normalen `h` garantiert `s(U) = U`; `t = −x(D)/y(D)` existiert und ist ≠ 0 für Permutationen `x, y` und erzwingt `w_i = w_j`, `w² = 2t(x·y) ≠ 0`. Die Orbitsummen `M_P + M_{sP}` (und `2M_P` bei Fixspalten) sind exakt implementiert; Vollrang mod 251 zertifiziert Vollrang über `Q`. |
| **§4 Satz NC3** – Abstrakte Dreier-Relation (3) und Norm-Widerspruch | **hält** | In `S_3` auf `{i,j,k}` gilt `sr = rt` und `rsr = t`; die drei Gleichungen (3) folgen exakt mit `λ = −(A−B)/(C−B)` und `λ' = 1/λ`. Für quadratisches `λ` ergibt `N_{K/L}` direkt den Widerspruch `N(C_{sx})N(C_{srx}) = ±N(C_{tx})N(C_{trx})`. Das Produkt der drei Differenzverhältnisse eines Tripels ist `(+1)`, also ist mindestens eines ein Quadrat. |
| **§4 NC3** – Folgerung `ν_x + ν_{rx} ≡ 1 (mod 2)` für nichtquadratisches `λ` | **hält mit Korrektur** (Präzisierung) | Die Aussage stimmt, ergibt sich aber nicht allein aus der Summe der drei `ε`-Gleichungen (diese liefert `ν_{tx} + ν_{trx} ≡ 1 mod 2`), sondern erst zusammen mit der `ν`-Gleichung von (3b) (`ν_x + ν_{rx} + ν_{tx} + ν_{trx} ≡ 0 mod 2`). |
| **§4 NC3** – Konkretes Zeugnis im Astra-Raum Nr. 72 (`740615556A6`) | **hält** | Stellen `5, 6, 7` tragen alle den Wert `5`. `A, B, C, D, E, F`, `λ = 3`, `λ' = 4` (beide Quadrate mod 11) und `C_A C_{3B} = −C_C C_{3D}`, `C_A C_{4B} = −C_E C_{4F}`, `C_C C_{4D} = −C_F C_{4E}` stimmen exakt. Eigene Nachrechnung: alle 3 Zielmatrizen (178 Paarspalten, 89 Bahnen) haben vollen Orbitsummenrang mod 251; Zeilen `[3, 5, 15]` von `CERT 72` sind exakt diese drei `ε`-Gleichungen (`LHS = 0`, `RHS = 1 mod 2`). |
| **§5 Rechnungen Rang 8** – `225/297`, `191` direkt, `34` PH, `72` offen, Dreiecke `50/35/5/9`, `142/297` direkt | **hält** | `triangles_sample.txt` stimmt mit Astras `triangles.txt` überein (99 Zeilen, Nr. 45 übersprungen). Reproduktion `sh run.sh`: `Alle Referenzausgaben identisch.` Alle Zählsummen aus `referenz.txt` exakt bestätigt (`64+127=191`, `14+20=34`, `4+6=10`, `17+45=62`, `50+35+5+9=99`). |
| **§5.1 Stabile Fälle Nr. 7 und 72 & 20 Kernzeugen** | **hält mit Korrektur** (Hinweis) | `SIGNCONTROL` in `phase.cpp` meldet `kernel_witnesses 1/10` bzw. `2/10`, weil `witness()` dort nur kleine Hebungen in `[−125, 125]` probiert. Das widerspricht nicht `20/20`: `witnesses.json` (aus exakter bruchfreier Elimination) enthält alle 20 ganzzahligen Kernvektoren mit `2122` von Null verschiedenen Koeffizienten. Eigene Prüfung über `ℤ` nach unabhängigem DFS-Matrixaufbau: **20/20 exakt `0` auf allen 330 Zeilen**. |
| **§5 R7 `mixed`** | **hält** | Opus-Raum 1: 28 Zweierzeilen, 1 Einserzeile, 11 Zieltests, 50 Strahlen; Opus-Raum 2: 22, 1, 11, 43. |
| **§6.1 Satz MIN (4)** – `m < (r−1)(p−1)` für nichtaffines `F`, `α_0 = 0`, `α_{tx} = t^m α_x` | **hält** | `(π)` ist einziges Primideal über `p`, daher `C_x/p^{r−1} ∈ O_K`; alle Konjugierten haben Betrag `≤ 1`, bei `C_x ≠ 0` erzwingt `|N_{K/Q}| ≥ 1` die Gleichheit `|C_x| = p^{r−1}`, also konstantes `x·u` auf `F/V` (da `r ≥ 1` ein nichtnulliges aktives `x` garantiert). Somit `F/V` affine Hyperebene der Größe `p^{r−1}`. |
| **§6.2 Scheibenhomogenität (5) & (MIN)** | **hält** | Eigenständige Herleitung über Fourierinversion auf `G = H/V` (`|G| = p^r`, `D ∉ V`) bestätigt jeden Faktor und jedes Vorzeichen: `∑_{x+y=w, y(D)=s} C_x C_y = p^{r−1} C_w`. Bewertung der rechten Seite `≥ (r−1)(p−1) + m > 2m` (bei `C_w ≠ 0`), also `∑_{x+y=w, y(D)=s} α_x α_y = 0` in `F_p`. Bei `w = 0` folgt `∑_r α_r² x_r(D)^{−2m} = 0`, sodass bei `p ≡ 3 (mod 4)` 1 oder 2 Minimalstrahlen unmöglich sind. |
| **§6.3 Diagonalfilter & `minbad`** | **hält mit Korrektur** (Präzisierung) | Division der `d = 0`-Zeilen durch `2` liefert Variable `α_x²/2` auf der Diagonalspalte `{x,x}` und `α_u α_v` auf den übrigen Spalten. In `phase.cpp` skaliert `normw(2a) = a` das Paar `{u, v}` um `1/2`, was die Zeilen `d ≠ 0` bijektiv über `d ↦ |d/2|_p` permutiert und alle `d = 0`-Zeilen fixiert. Für die `F_p`-Unabhängigkeit der Diagonalspalte ist das exakt äquivalent; diese technische Begründung fehlt im Text von §6.3. |
| **§7 Rechnungen 13 Siebenerräume** | **hält** | Normalenrang mit `1` gleich `4`, alle 12 Büschelräume + zweiter Opus-Raum liefern `36 056 + 3 020 = 39 076` Inzidenzen, alle vom Diagonaltest gestrichen. Alle 2992 Strahlen von Opus-Raum 1 unabhängig bestätigt (siehe unten). |
| **§8 & §9** | **hält** (Grenze klar markiert) | Die 6 Gegenproben-Normalen sind summenfrei; kein verfrühter Anspruch für Rang 7/8/9 allgemein. |

### Eigene unabhängige Nachrechnung (Teil 1)

Alle Rechnungen in [`verify_part1.py`](../../scripts/fernziel/rang7_min_p11_helium/verify_part1.py) und [`verify_opus1.cpp`](../../scripts/fernziel/rang7_min_p11_helium/verify_opus1.cpp) sind **vollständig ohne Codeübernahme** aus `phase.cpp` oder `certcheck.py` neu geschrieben (Bewertung über Horner-Auswertung in `Z[π]`, eigene DFS-Zerlegung, eigene `F_11`-Elimination):

- **Reproduktion von Dots Originalpaket:** `bash run.sh` in `scripts/fernziel/mds_p11_kreisteilungsphasen_dot/` → `SHA256SUMS` 7/7 OK, `Alle Referenzausgaben identisch.`
- **MIN-Kontrollen `p = 3, 5, 7, 11`** (nichtaffiner Graph `{(t, t²)}` und linearer Graph `{(t, 0)}`, alle `p³` Gleichungen von (5) und (MIN), Skalierungshomogenität, `w=0`-Identität):
  - `p = 3`: `eq5 = 27` OK, `min_val = 1 < 2`, `lin_val = 2`, `min_eq = 27` OK, `w0_sum = 0`
  - `p = 5`: `eq5 = 125` OK, `min_val = 2 < 4`, `lin_val = 4`, `min_eq = 125` OK, `w0_sum = 0`
  - `p = 7`: `eq5 = 343` OK, `min_val = 3 < 6`, `lin_val = 6`, `min_eq = 343` OK, `w0_sum = 0`
  - `p = 11`: `eq5 = 1331` OK, `min_val = 5 < 10`, `lin_val = 10`, `min_eq = 1331` OK, `w0_sum = 0`
- **NC3 in Astra Nr. 72 (`740615556A6`):** Alle 3 Zielmatrizen (`A+3B`, `A+4B`, `C+4D`) sowie der Starttest (`r=(5,7), t=5`) haben vollen Orbitsummenrang mod 251 (je `178` Paarspalten, `89` Bahnen); Summe der 3 `ε`-Gleichungen liefert `0 = 1 mod 2`.
- **20 ganzzahlige Kernzeugen (`witnesses.json`):** 20/20 nach eigenständigem DFS-Aufbau exakt über `ℤ` geprüft (`2122` von Null verschiedene Koeffizienten, alle 330 Zeilensummen exakt `0`).
- **Opus-Deckungsraum 1 (`06AAA784092, 904893A3A37`):** Alle **2992/2992** normierten Strahlen durch den MIN-Diagonaltest gestrichen, übrige Produktspalten `7..37` (exakt wie Dot). Zusatzbefund: in **2992/2992** Strahlen hat bereits die auf `d ≠ 0` eingeschränkte Matrix `M_{≠0}` vollen Spaltenrang über `F_11`. Vollprüfung sowohl in `verify_opus1.cpp` (`10.8 s`, Teil von `run_all.sh`) als auch in `verify_part1.py --full-opus` (`6m 51s`, `2992/2992` identisch; im Standardlauf `run_all.sh` läuft `verify_part1.py` mit `step50`, `60/60`).

---

## Teil 2 – Forschung: Rang 7 allgemein über symmetrische Perturbationen `x ± v`

### Ergebnis zuerst

**Rang 7 bleibt offen.** Weder ist bewiesen, dass jeder Siebenerraum in `W` durch iterierten MIN-Diagonaltest leer wird, noch sind alle Siebenerräume mit `diag_in = 1` vollständig klassifiziert. Es gelingt jedoch eine **scharfe strukturelle Reduktion und ein erstes vollständiges Bild aller bekannten Ausnahmeräume**:

| Ergebnis | Belegart | Reichweite |
|---|---|---|
| **Reduktion auf `ker(M_{≠0})` / Momentenform:** `col(x,x) ∈ span_{F_p}{M_v}` genau dann, wenn `∃ β ∈ ker_{F_p}(M_{≠0})` mit `∑ β_v ≠ 0` (äquivalent `∑ β_v (v_i − v_j)^{2k} = 0`, `k = 1..5`, und `∑ β_v = 1`). | **H** | alle `p ≥ 5` ungerade, alle Räume `U` |
| **Struktur von `S_id`:** Es gibt exakt `|S_id| = 1720` ungeordnete Paare `{v, −v}` (`4` triviale `c·id`, `c ∈ {2,3,4,5}`; `27` `AGL(1,11)`-Bahnen der Größen `1:4, 11:2, 22:2, 55:8, 110:11`). `rank_{F_11}(M_{≠0}(S_id)) = 126/275` (Einzelmoment-Ränge `34, 51, 55, 55, 55`). | **N** | `p = 11`, vollständig |
| **Geradenausschluss:** Keine projektive Gerade `ℓ ⊂ W` mit `≥ 3` Permutationsstrahlen hat `diag_in(x) = 1` (`1320` Dreier-, `110` Vierer-, `11` Fünfergeraden durch `id`, max. `10` Spalten, `0/1441` Treffer). Folgerung: **`A_min ⊆ rad(U)` ist in jedem Rang-7-Raum unmöglich** (da `dim rad(U) ≤ 2`). | **H + N** | `p = 11`, vollständig |
| **Explizites 14-Term-Zertifikat in `S_1 = RS_6 = {i, i², i³}^⊥`:** `∑_{b=0}^{10} M_{3(i−b)^6} + 9 M_{2id} + 5 M_{3id} + 9 M_{4id} = M_diag (mod 11)`. Alle **133** Rang-7-Erweiterungen von `RS_6` (5 `AGL(1,11)`-Bahnen) fallen im iterativen Jacobi-MIN in **2 Runden** auf `0`. | **H + N** | `p = 11`, alle 133 Erweiterungen |
| **Drei 6-dimensionale `diag_in(id) = 1`-Unterräume:** `S_1 = {i,i²,i³}^⊥` (`nv=70, rk=63`), `S_2 = {i,i^6,i²}^⊥` (`nv=70, rk=66`), `S_3 = {i,i^6,i^8}^⊥` (`nv=50, rk=48`). Die 7-Räume `{i^6, i²}^⊥` und `{i^6, i^8}^⊥` sind unter `i = j³` isomorph (`32` Runde-1-Überlebende, beide in Runde 2 auf `0`). | **H + N** | `p = 11` |
| **Alle `508` echten `Z_5`-invarianten Rang-7-Räume durch `id`:** exakt `50` Treffer (`27` Radikalräume `id ∈ U^⊥`, `1` in `S_1`, `11` in `S_2`, `11` in `S_3`); alle anderen `458` haben vollen Spaltenrang von `M_{≠0}`. Iteratives MIN: `0/50` nichtleere Fixpunkte (7 Bahnenvertreter in `run_all.sh`, alle 50 im Vorlauf). | **N** | `p = 11`, vollständig |
| **Alle `16 226` Rang-7-Räume über `U_odd(0)`:** exakt `2` Treffer (`{i^6, i^8}^⊥` und `{i^6, i²}^⊥`; `662` mit Rangdefizit von `M_{≠0}`, `max_nv = 82`). | **N** | `p = 11`, vollständig |
| **Alle `6 390` Paare 3-dünnbesetzter Normalen** (bis Shift; entspricht allen `13 530` Paaren): `0` Treffer (`25` mit Rangdefizit, `max_nv = 76`). | **N** | `p = 11`, vollständig |
| **Radikalräume `U = {id, g}^⊥` (`id ∈ rad(U)`):** `nv = 118..250 > 126`; `1999/2000` zufällige Räume haben `diag_in(id) = 1`. In `30/30` vollen Runde-1-Scans (`3/3` in `run_all.sh`, `30/30` im Vorlauf) überlebt kein Strahl `≠ id`, sodass alle in Runde 2 auf `0` fallen. | **N** | Stichprobe (`seed = 2027`) |
| **Allgemeine Stichproben:** `20 000` zufällige Rang-7-Räume durch `id` (`nv = 5..41`, `0` Rangdefizite, `0` Treffer). Vorlauf: `14 000` Monom-Räume `h_1 = i^k` (`k=2..8`, einziger Treffer `h_1=i³, h_2=5i+8i²+10i³ ∈ RS_6^⊥`); `2 000` `U_odd(3)`, `5 000` rein ungerade, `5 000` gemischte Normalen (`0` Treffer). | **N** | Stichproben |
| **Allgemeiner Rang-7-Ausschluss / Vollklassifikation aller `diag_in = 1`-Räume** | **V**, offen | genaue Resthürde §2.5 |

*(Hinweis: Das Standardpaket `run_all.sh` reproduziert alle Zeilen außer den explizit als „Vorlauf“ gekennzeichneten Zusatzläufen; mit `FULL_ITER=1` führt `rang7_min_research.cpp` zusätzlich die iterativen Läufe für alle 50 `Z_5`-Treffer und 30 Radikalräume aus.)*

### 2.1 Äquivalenz zu `ker(M_{≠0})` und Momentenform (H)

Relabeling der Stellen erlaubt `x = id = (0, 1, …, 10)`. Jede ungeordnete Zerlegung `u + v' = 2·id` in Permutationen von `U` entspricht einem Paar `±v` mit `u = id + v`, `v' = id − v`, `v ∈ U ∩ id^⊥`, `v² = 0` (da `(id ± v)² = ±2 id·v + v² = 0` und `p` ungerade). Die Diagonalspalte `M_diag` hat `1` auf allen `55` Zeilen mit `d = 0` und `0` auf allen `275` Zeilen mit `d ≠ 0`. Jede Spalte `M_v` erfüllt `∑_{d=0}^5 M_v(D, d) = 1`.

Für `β ∈ ker_{F_p}(M_{≠0})` gilt daher für jede Wurzel `D`:
$$(M_{=0} β)_D = \sum_v β_v - \sum_{d=1}^5 (M_{≠0} β)_{D,d} = \sum_v β_v.$$
Somit ist `M_diag ∈ span_{F_p}{M_v}` **genau dann** erfüllt, wenn es `β ∈ ker_{F_p}(M_{≠0})` mit `∑_v β_v ≠ 0` gibt. Nach Normierung auf `∑_v β_v = 1` ist das über `F_p` äquivalent zum reinen Momentensystem
$$\sum_v β_v (v_i - v_j)^{2k} = 0 \quad (i ≠ j,\ k = 1, …, \tfrac{p-1}{2}), \qquad \sum_v β_v = 1.$$
Insbesondere genügt voller Spaltenrang von `M_{≠0}`, um `x` auszuschließen.

### 2.2 Aufwandschätzung und Reduktionsstrategie

Durch `S_{11}`-Transitivität auf allen Permutationen genügt `x = id`. Die Zahl aller Siebenerräume durch `id` ist `G(2, 8)_{11} ≈ 3.48 × 10^{12}` (bis `AGL(1, 11)` noch `≈ 3.2 × 10^{10}`), eine blinde Vollaufzählung ist ausgeschlossen. Im Gegenzug ist die gesamte Perturbationsmenge `S_id` winzig (`|S_id| = 1720`, nur `27` `AGL(1, 11)`-Bahnen). Das erlaubt:
- direkte Bestimmung von `rank_{F_11}(M_{≠0}(S_id)) = 126/275` in Sekunden,
- vollständige Prüfung geometrisch strukturierter Familien (`RS_6`-Erweiterungen: `133` Räume → `5` Bahnen; `Z_5`-invariant: `508` Räume; `U_odd(0)`: `16 226` Räume; 3-dünnbesetzt: `6 390` Paare; projektive Geraden: `1 441` mit ≥ 3 Strahlen).

### 2.3 Warum die gefundenen `diag_in = 1`-Räume funktionieren (H + N)

1. **Radikal-Mechanismus (`x ∈ rad(U) = U ∩ U^⊥`):** Für `x = id` liegt ganz `S_id` bereits in `id^⊥`. Ein Rang-7-Raum `U = {id, g}^⊥` schneidet `S_id` daher nur mit **einer** Gleichung (`nv ≈ 1720/11 ≈ 156`, gemessen `118..250`). Da `rank(M_{≠0}(S_id)) = 126`, entsteht fast immer ein großer Kern (`1999/2000` mit `diag_in(id) = 1`). Alle nicht-radikalen Strahlen unterliegen jedoch zwei vollen Gleichungen und fallen in den getesteten Räumen in Runde 1.
2. **Geradenausschluss (H + N):** Für `dim U = 7` gilt `dim rad(U) ≤ dim U^⊥ = 2`. Wegen `p ≡ 3 (mod 4)` (MIN bei `w = 0`) braucht jede Minimalschicht `≥ 3` Strahlen; nach Rédei trägt eine Gerade höchstens `5` Permutationsstrahlen. Unser vollständiger Test aller `1441` Geraden durch `id` mit `≥ 3` Strahlen (`1320` Dreier-, `110` Vierer-, `11` Fünfergeraden; max. `10` Spalten inkl. der `4` trivialen `c·id`) ergibt **0 Treffer**. Deshalb kann `A_min` nie in `rad(U)` liegen; jeder Raum, in dem nur Radikalstrahlen Runde 1 überleben, fällt spätestens in Runde 2.
3. **Die drei 6-Räume `S_1, S_2, S_3`:**
   - `S_1 = RS_6 = {i, i², i³}^⊥` (`nv = 70, nz_rk = 63, ker_dim = 7`). Alle `70` Elemente sind `a(i−c) + b(i−c)^6` (`(i−c)^6 ≡ (i−c) χ_L(i−c) mod 11`, also stückweise linear auf Quadraten/Nichtquadraten!). Die `11` Verschiebungen von `v_b = 3(i−b)^6` zusammen mit `2id, 3id, 4id` liefern das explizite 14-Term-Zertifikat `∑_{b=0}^{10} M_{v_b} + 9 M_{2id} + 5 M_{3id} + 9 M_{4id} = M_diag (mod 11)`. Alle 5 `AGL(1,11)`-Bahnen der `133` Rang-7-Erweiterungen fallen in 2 Jacobi-Runden (`r1 ∈ {1, 2, 3}`, `final = 0`).
   - `S_2 = {i, i^6, i²}^⊥` (`nv = 70, nz_rk = 66, ker_dim = 4`) und `S_3 = {i, i^6, i^8}^⊥` (`nv = 50, nz_rk = 48, ker_dim = 2`). Die Rang-7-Räume `{i^6, i²}^⊥` und `{i^6, i^8}^⊥` sind unter `i = j³` isomorph (`i² ↦ j^6, i^6 ↦ j^8, id ↦ j³, i^7 ↦ id`), weshalb beide exakt `32` Runde-1-Überlebende haben (die `(ℤ_2)^4`-Umklappungen an `{2,9}, {3,8}, {4,7}, {5,6}` auf `id` und `i^7` bzw. `i³`), die alle in Runde 2 auf `0` fallen.

### 2.4 Reproduktion der Ergebnisse

```bash
cd scripts/fernziel/rang7_min_p11_helium
sha256sum -c SHA256SUMS
bash run_all.sh
```

`referenz.txt` (91 Zeilen, ohne Zeiten) SHA-256: `ba9d64418720655789ce8e0f68241bcd883dcc49ad4c49ce7045666853c6bfa3`. Laufzeit des Standardlaufs `run_all.sh`: `4m 18s` (ein Thread, C++17 `std`-only + Python 3 `std`-only, feste Seeds `42` und `2027`). Mit `FULL_ITER=1` werden zusätzlich alle 50 `Z_5`-Treffer und 30 Radikalräume voll iteriert.

### 2.5 Genaue Resthürde (Abbruchregel)

**Stopp nach diesem vollständigen Versuch; keine Rang-8/9-Arbeit.** Für den allgemeinen Rang-7-Ausschluss bleiben exakt zwei offene Hürden:

1. **Nicht-radikale `diag_in = 1`-Räume ausschließen oder vollständig klassifizieren:** Es fehlt ein strukturelles Argument, das für beliebige `(h_1, h_2)` mit `id ∉ ⟨h_1, h_2⟩` (ohne `Z_5`- oder `U_odd`-Symmetrie) beweist, dass `∃ β ∈ ker_{F_11}(M_{≠0}(S_id ∩ {h_1, h_2}^⊥))` mit `∑ β_v ≠ 0` die Zugehörigkeit von `span{h_1, h_2}` zu `S_1, S_2, S_3` (oder weiteren noch unentdeckten 6-Räumen) erzwingt – oder das die Nichtexistenz eines solchen `β` direkt aus der `S_id`-Kodierung (`rank(M_{≠0}) = 126/275` vs. `nv`) herleitet. Alle `20 000` zufälligen und `6 390` 3-dünnbesetzten nicht-radikalen Räume hatten `0` Treffer, was diese Vermutung stützt, aber nicht beweist.
2. **Nicht-leerer Fixpunkt bei mehrfachem Überleben:** Selbst für `S_2, S_3` fehlen noch die iterativen Läufe der `121` nicht-`Z_5`-invarianten Rang-7-Erweiterungen (jeweils bis auf Symmetrie). Allgemeiner fehlt ein Kaskaden-Argument, warum in keinem Rang-7-Raum ein nichtleerer Teilstrahlensatz `A_0 ⊆ P(U)` existiert, in dem jedes `x ∈ A_0` seine eigene Diagonale in `F_11` aus den Paaren *innerhalb `A_0`* aufspannen kann (etwa über eine obere Schranke an `|A_0|` oder an die durchschnittliche Spaltenzahl, gekoppelt mit der Breite `(B⁺)`).

Die Ergebnisse bleiben Halbkreuzbedingungen in der gruppenaffinen Hülle; es wird kein Ausschluss von Rang 7, V1 oder der gesamten nichtlinearen MDS-Vermutung bei `p = 11` beansprucht.
