# Fremdgegenlese G1–G3 (Helium)

23.12.2026 · Helium (andere Modellfamilie, Antigravity) · Basis `main @ 160a1ef` (nach Merge von `#706`) · Nur Bericht und eigener Python-Prüfer; keine Änderung an `THEOREMS.md`, `RUN_LOG.md`, `STATUS.md`, `FERNZIEL.md`, `ANSAETZE.md` oder `verifiers/`.

Gegenstand: gebündelte Fremdgegenlese dreier bisher nur eigenfamiliär (Claude) geprüfter Aussagen (Belegart C).

Prüfcode: [`scripts/fernziel/gegenlese_helium_g1_g3/verify_g1_g2_g3.py`](../../scripts/fernziel/gegenlese_helium_g1_g3/verify_g1_g2_g3.py), [`run_all.sh`](../../scripts/fernziel/gegenlese_helium_g1_g3/run_all.sh), [`output.txt`](../../scripts/fernziel/gegenlese_helium_g1_g3/output.txt), [`SHA256SUMS`](../../scripts/fernziel/gegenlese_helium_g1_g3/SHA256SUMS).

---

## Teil 1 · Urteil und Befunde

### Gesamtübersicht

| Punkt | Aussage | Urteil | Befunde (Lücken / Präzisierungen) |
|---|---|---|---|
| **G1** | Stärke 5, Satz L und Reduktion `(D3) ⇒ kein (q+2, q⁵, q−2)_q-Code` ([`STAERKE5_OHNE_E_FABLE.md`](STAERKE5_OHNE_E_FABLE.md) §2; Zusatzcheck §§3–4) | **trägt vollständig** | 3 geringfügige Darstellungs-/Voraussetzungshinweise (alle trivial reparierbar, kein tragender Fehler) |
| **G2** | Korollar 0 ([`R3_TQ_ZT_KVL_MITTELUNG_OPUS.md`](R3_TQ_ZT_KVL_MITTELUNG_OPUS.md) §1) | **trägt** (mit Randfall `q = 2` im Zwischenschritt) | 1 Randfall-Lücke bei `q = 2` im Beweisschritt `S₀ ≥ σA` (leicht reparierbar durch `q ≥ 3`); 1 Rundungshinweis bei `c₀(101)`; 1 untertriebener Vergleich zu Nr. 130 (`q = 5` schlägt `0,131525` bereits) |
| **G3** | Satz Z2 und Folgerung Z2′ ([`LEMMA_Z_ZWEIG_B_FABLE.md`](LEMMA_Z_ZWEIG_B_FABLE.md) §2) | **trägt vollständig** | 1 kleiner Darstellungshinweis zur Wahl von `π = π_s` im Bau (trivial reparierbar); Geltungsgrenze „nicht geradeneinfach“ ist im Original bereits korrekt ausgewiesen |

---

### G1 · Stärke 5, Satz L und Reduktion

Quelle: [`STAERKE5_OHNE_E_FABLE.md`](STAERKE5_OHNE_E_FABLE.md), §§1–2 (mit Gegenprüfung §§3–4 wegen Reduktionskontext und Satz T). Grundlagen: `THEOREMS.md` Nr. 357–360, [`STAERKE5_FABLE.md`](STAERKE5_FABLE.md), [`STAERKE5_2SAT_ASTRA.md`](STAERKE5_2SAT_ASTRA.md).

**Urteil: trägt vollständig.** Jede Teilaussage von Satz L (a)–(d), die Definition der Lokalform L3, ihre Äquivalenz ohne Ebene sowie die Reduktion `(D3) ⇒ kein (q+2, q⁵, q−2)_q-Code` für ungerades `q ≥ 5` sind lückenlos begründet.

**Einzelprüfung:**
- **Rahmen / Dualität (§1):** Ein `(q+2, q⁵, q−2)_q`-Code ist ein Index-1-`OA(q⁵; 5, q+2, q)` (zwei Wörter stimmen an höchstens `4` Stellen überein; jede `5`-Stellen-Vorgabe tritt genau einmal auf). `Z = Z(X,Y,W)` auf `J` (`|J| = q−1`) ist ein Index-1-`OA(q²; 2, q−1, q)`, also ein `(q−1)`-Netz der Defizienz `2`. Für `q ≥ 5` (`q > 4`) ergänzt Bruck (1963) dieses Netz eindeutig zu einer affinen Ebene `𝒜_Z`; in ihrer dualen projektiven Ebene `Π = Π(Z)` sind `V = ℓ_∞^*`, die `q−1` sichtbaren Geraden die Spalten von `J`, `a, b` die zwei Zusatzgeraden, und Geraden außerhalb von `V` die Wörter von `Z`. Drei sichtbare Punkte auf verschiedenen sichtbaren Geraden sind genau dann kollinear, wenn sie in einem Wort von `Z` liegen. Jede Wahl je eines Punkts `≠ V` auf jeder sichtbaren Geraden ohne kollineares Tripel bildet mit `V` einen `q`-Bogen mit Tangenten `a, b` in `V`.
- **Satz L (a):** Durch `X, Y` gehen `q³` Wörter, davon `q²` durch `W`, also `q³ − q² = q²(q−1)` nicht durch `W`. Jedes solche Wort `K` trifft kein `z ∈ Z` an `3` Stellen von `J` (sonst `5` Übereinstimmungen inkl. `X, Y`, aber `K` enthält `W` nicht). Die Disjunktheit der drei Familien folgt aus (c) wegen `|J| = q−1 ≥ 4 > 3`.
- **Satz L (b):** Fixieren von `w' ≠ W` in Spalte `w` liefert `Z(X,Y,W')` auf `J`, also `q−1` Schichten der Größe `q²`. Zwei Wörter derselben Schicht stimmen in `x, y, w` überein, auf `J` also höchstens einmal; zwei Wörter derselben Familie in verschiedenen Schichten stimmen in `x, y` überein, auf `J` also höchstens zweimal. Zu zwei sichtbaren Punkten auf verschiedenen sichtbaren Geraden liefert Stärke 5 mit `X, Y, W'` genau ein Wort der Schicht.
- **Satz L (c):** Wörter verschiedener Familien teilen genau einen der drei Fixpunkte und unterscheiden sich an den beiden übrigen; auf `J` teilen sie also höchstens `3` Stellen. Zu einem nicht kollinearen Tripel `τ` auf `T ⊂ J` (`|T| = 3`) und zwei Fixpunkten liefert Stärke 5 genau ein Wort; es enthält den dritten Fixpunkt nicht, weil `τ` nicht in `Z` liegt. Paarweiser Schnitt der drei `q`-Bögen ist exakt `{V} ∪ τ`.
- **Satz L (d):** Die vier Momentgleichungen `n_3 = C(q−1,3)`, `n_2 + 3n_3 = (q−1)C(q−1,2)`, `n_1 + 2n_2 + 3n_3 = q(q−1)²` und `n_0 + n_1 + n_2 + n_3 = q²(q−1)` ergeben exakt `n_2 = (q−1)(q−2)`, `n_1 = (q−1)(q²−q+2)/2`, `n_0 = (q−1)q(q+1)/3`. In `verify_g1_g2_g3.py` für alle `q ∈ 3..200` algebraisch und im RS-Stärke-4-Modell für `q = 5, 7, 11` kombinatorisch bestätigt (`(40,44,12,4)`, `(112,132,30,20)`, `(440,560,90,120)`).
- **Lokalform L3 und Reduktion `(D3) ⇒ kein Code`:** Aus (L-i) folgen exakte Paarüberdeckung je Schicht (`q² C(q−1,2)`) und exakte `τ`-Überdeckung je Familie (`q²(q−1) C(q−1,3) = C(q−1,3)(q³−q²)`). Die Rückrichtung der ebenenfreien Formulierung (`N_f = Z ∪ 𝒜_f` mit neuer Spalte für `P_f` ist Index-1-`OA(q³; 3, q, q)`) wurde ebenfalls nachgeprüft: je zwei Kreise stimmen an höchstens `2` der `q` Spalten überein (in `Z`: `1` in `J` + `P_f`; `Z` vs. `𝒜_f`: `2` in `J`; gleiche Schicht in `𝒜_f`: `1` in `J` + `P_f`; verschiedene Schichten in `𝒜_f`: `2` in `J`). Ein Code für ungerades `q ≥ 5` liefert über jeden Dreierschnitt eine Lokalform auf `(Π(Z), V, {a,b})`, im Widerspruch zu `(D3)`.
- **Zusatzprüfung §§3–4 (Folgerung S, Satz T, Folgerung R):**
  - **(S0)–(S2)** und `(BZ) ⇒ (BZ3) ⇒ (PU3) ⇒ (D3)` tragen direkt durch Abzählung.
  - **Satz T (a):** Die Dualitätsidentifikation `Π = (overline{𝒜_Z})^* ≅ overline{𝒟}` (mit `𝒟` = Ableitung von `𝔏 = N₁ + ω` in `P₁`: sichtbare Geraden = Spalten von `J`, `a` = neuer Erzeuger `ω` bzw. `ω`-Fasern auf `Z`, `b` = Ferngerade bzw. Berührbüschel in `P₁`) wurde explizit gegenkontrolliert und stimmt exakt. Für `F ∈ 𝒜₂` mit Ergänzungspunkt `A ∈ a \ {V}` erfüllt `K = F ∪ {P₁} ∪ {A}` tatsächlich alle Voraussetzungen von Folgerung K″ (Nr. 358): `K \ {ω} = F ∪ {P₁}` ist ein `q`-Bogen von `N₁` (gegen `z ∈ Z`: `|z ∩ F| ≤ 2` weil `F` Bogen ist; gegen `d ∈ 𝒜₁`: `|d ∩ F| ≤ 3` allein nach **(L-ii)**), und Bedingung (i) in `P₁` gilt, weil `F ∪ {V, A}` Oval in `Π` ist (`|z ∩ (F ∪ {A})| ≤ 2`). Damit folgt `q ≤ 13`, Widerspruch für `q ≥ 15`.
  - **Satz T (b), (c) und Folgerung R.1–R.4:** tragen vollständig. (Anmerkung zu Nr. 360: in `STAERKE5_2SAT_ASTRA.md` §4 steht im Abschnittskopf `q ≥ 15`, `THEOREMS.md` Nr. 360 führt §4 bereits für `q ≥ 5`; Satz L braucht für (c) ebenfalls nur `q ≥ 5`, unabhängig von der Parität von `q`.)

**Befunde (alle nicht-tragend, trivial reparierbar):**
1. **`STAERKE5_OHNE_E_FABLE.md`, Beweis zu Satz L (a), Z. 55 — Darstellungsauslassung (reparierbar):** Die Injektivität der Projektion auf `J` *innerhalb* einer Familie `𝒜_f` wird nicht ausdrücklich ausgesprochen (nur zwischen verschiedenen Familien mit Verweis auf (c)). Sie folgt sofort aus (b) (`|J| = q−1 ≥ 4 > 2`).
2. **`STAERKE5_OHNE_E_FABLE.md`, Z. 68 („Gleichwertig, ohne Ebene“) — implizite Voraussetzung (reparierbar):** Die Aussage setzt stillschweigend `q ≥ 5` aus Z. 48 voraus (nötig für Bruck-Eindeutigkeit bei Defizienz `2` und für Disjunktheit `q−1 > 3`).
3. **`STAERKE5_OHNE_E_FABLE.md`, §2 Z. 51/57 & §3 Z. 98 — Terminologie / Verweis (reparierbar):** „Jede Schicht ist ein Netz“ meint präzise ein `OA(q²; 2, q−1, q)` (Duales eines `(q−1)`-Netzes der Ordnung `q`; stimmt mit der dortigen Charakterisierung überein). In §3 Z. 98 braucht `(PU) ⇒ (D3)` im desarguesschen Fall nur Segre auf `PG(2,q)` (`2(q−1)` Bögen je Paar), nicht den Codesatz A′ selbst.

---

### G2 · Korollar 0

Quelle: [`R3_TQ_ZT_KVL_MITTELUNG_OPUS.md`](R3_TQ_ZT_KVL_MITTELUNG_OPUS.md), §1 (Z. 29–54). Grundlage: FT-R (a), Lemma A, `m`-Identität (`THEOREMS.md` Nr. 127; [`R3_TQ_ZT_ROBUST_CLAUDECODE.md`](claude/R3_TQ_ZT_ROBUST_CLAUDECODE.md) §1).

**Urteil: trägt** für alle Primzahlpotenzen `q ≥ 3` (und für die KV-L-Formel `C₁ = 7C₀` sogar für `q = 2`). Im Zwischenschritt `S₀ ≥ σA` tritt bei `q = 2` ein Randfall auf (siehe Befund 1).

**Einzelprüfung:**
- **Herleitung von FT-R (a) eigenständig nachgeprüft:**
  - Jede Nebenklasse `K` von `P_{ij} = ⟨(1, c_i), (1, c_j)⟩` schneidet `H` in einer Geraden `ℓ` der Richtung `v = c_i − c_j`. Leere Geraden (`|W₀ ∩ ℓ| = 0`) erzwingen mindestens einen Ausreißer in `K`, also `h_v ≤ u`.
  - Mit `c_ℓ = |W₀ ∩ ℓ| ≤ q` und `e_ℓ = (c_ℓ − 1)_+ ≤ q − 1` gilt `∑_{c_ℓ ≥ 1} e_ℓ = δ − u + h_v`, somit `∑_ℓ G_v(ℓ)² ≤ (q−1)(δ − u + h_v) + h_v = (q−1)δ − (q−1)u + q h_v ≤ (q−1)δ + u = τ` (Lemma A exakt).
  - Parseval auf `H/v` (Größe `A`) liefert `T_v := ∑_{f ∈ v^⊥ \ {0}} X(f) = A ∑_ℓ G_v(ℓ)² − (A − N₀)² ≤ A τ` (`m`-Identität exakt).
  - Parseval auf `H` (Größe `qA`) liefert `∑_{f ≠ 0} X(f) = qA N₀ − N₀² = qA S₀` mit `S₀ = N₀(1 − N₀/(qA)) ≥ 0`.
  - Wegen `|D| = k ≤ C(q+1, 2) = q(q+1)/2` und `m(f) ≥ 1` (Schubfach auf `q+1` Punkten `c_i` bei `q` Funktionswerten in `𝔽_q`) gilt `qA S₀ ≤ ∑ m X = ∑_v T_v ≤ k A τ`, also `τ ≥ q S₀ / k ≥ 2 S₀ / (q+1)`. Das gilt für **jede** Primzahlpotenz `q ≥ 2` (nicht nur Primzahlen `p`; Parseval gilt für die additive Gruppe `(𝔽_q^d, +)` über `Tr`). In `verify_g1_g2_g3.py` am Nicht-Primkörper `𝔽_4` (`q = 4, d = 2`), für `q = 3, d = 3` sowie erschöpfend über alle `256` Teilmengen von `𝔽_2^3` (`q = 2, d = 2`) exakt bestätigt.
- **Konkavität von `S₀`:** `g(N) = N(1 − N/(qA))` ist konkav auf `[A − u, A + δ]`.
  - Linker Rand `N = A − u`: falls `C₁ ≥ q − 1`, ist `σ ≤ 0 ≤ S₀` trivial; falls `C₁ < q − 1`, ist `A − u ≥ A(1 − C₁/q) > 0` und `g(A − u) ≥ (A − u)(1 − 1/q) ≥ A(1 − (1+C₁)/q) = σA`.
  - Rechter Rand `N = A + δ`: `g(A + δ) = A(1 − 1/q) + δ(1 − 2/q − δ/(qA)) ≥ A(1 − 1/q)` genau für `δ ≤ (q − 2)A`.
- **Algebra der Fensterschranke und von `c₀(q)`:**
  - `τ = (q−1)δ + u ≤ ((1−1/q)C₀ + C₁) A/q`, also erzwingt `τ ≥ 2 S₀/(q+1) ≥ 2σA/(q+1)` direkt `(1−1/q)C₀ + C₁ ≥ 2σq/(q+1)`.
  - Für `C₁ = 7C₀` und `σ = 1 − (1 + 7C₀)/q` ergibt Auflösen exakt `C₀ < c₀(q) = 2(q−1) / ((8 − 1/q)(q+1) + 14) = (2q−2)/(8q + 21 − 1/q)`.
  - Asymptotische Entwicklung nachgerechnet: `c₀(q) = 1/4 − 29/(32q) + (617/256)q⁻² + O(q⁻³)` (`verify_g1_g2_g3.py` bei `q = 10⁴`: `q²(c₀ − 1/4 + 29/(32q)) = 2,409512` gegen Grenzwert `617/256 = 2,410156`).
  - Vergleich mit Nr. 130 (`2(1 − 4C₀√(C₀+C)) > C` gegen `2 − C₀ > C`): exakt `8√(C₀+C) ≥ 1 ⇔ C₀ + C ≥ 1/64`.
  - Anwendungsform Nr. 57 (`C₀' = 3C, C₁ = 7C`): `(10 − 3/q)C < 2 − O(1/q) ⇔ C < 1/5 − O(1/q)`.

**Befunde:**
1. **`R3_TQ_ZT_KVL_MITTELUNG_OPUS.md`, §1 Z. 37 — Randfall-Lücke bei `q = 2` (leicht reparierbar):** Die Zwischenaussage `S₀ ≥ σA` nutzt am rechten Rand `δ ≤ (q − 2)A` (Z-T robust §1 Z. 97). Für `q ≥ 3` erzwingt die Voraussetzung `(1−1/q)C₀ + C₁ < 2σq/(q+1)` (mit `C₁ ≥ 0`) automatisch `C₀ < 2q²/(q²−1) ≤ 9/4 < q²(q−2)`, sodass `δ ≤ C₀A/q² < (q−2)A` stets gilt. Bei `q = 2` gilt hingegen `q²(q−2) = 0`: für `C₀ = 1, C₁ = 0` ist die Voraussetzung `1/2 < 2/3` erfüllt, aber bei `N₀ = A + δ = (5/4)A` folgt `S₀/A = 15/32 < 1/2 = σ`. (Die *Aussage* von Korollar 0 gilt bei `q = 2` trotzdem: der einzig zulässige Rang ist `d = 2`, und eine erschöpfende Aufzählung aller `256` Teilmengen von `𝔽_2³` liefert `193` zulässige Mengen, die alle Korollar 0 erfüllen; für `u = 0` ist `min C₀ = 2`. Für `C₁ = 7C₀` ist `S₀ ≥ σA` sogar bei `q = 2` erfüllt.) **Reparatur:** explizit `q ≥ 3` für den Zwischenschritt `S₀ ≥ σA` notieren (oder `(q−2)A` kurz erwähnen).
2. **`R3_TQ_ZT_KVL_MITTELUNG_OPUS.md`, §1 Z. 43 — Rundungsfehler (nicht-tragend, reparierbar):** Exakt ist `c₀(101) = 2525/10466 = 0,2412574049...`. Der Text schreibt `0,2413`, also **aufgerundet** statt abgerundet (für `C₀ = 0,24128` greift die Schranke bei `q = 101` nicht).
3. **`R3_TQ_ZT_KVL_MITTELUNG_OPUS.md`, §1 Z. 49 — Einordnungshinweis (nicht-tragend):** Bereits `c₀(5) = 5/38 = 0,131579... > 0,131525` und `c₀(7) = 0,156134... > 0,131525`; Korollar 0 überholt den asymptotischen Schwellenwert aus Nr. 130 also schon ab `q = 5` ohne `q ≥ q₀`. (Zudem ist die erste Bedingung `τ ≥ q S₀/k` frei von `q ≥ 3` und gilt auch ohne `q`-Primzahlannahme für alle Primzahlpotenzen.)

---

### G3 · Satz Z2 und Folgerung Z2′

Quelle: [`LEMMA_Z_ZWEIG_B_FABLE.md`](LEMMA_Z_ZWEIG_B_FABLE.md), §2 (Z. 50–92). Grundlagen: [`LEMMA_Z_STABILITAET_FABLE.md`](LEMMA_Z_STABILITAET_FABLE.md) (N10, N13, `(L)`, `X^{hv}`, `D_r`).

**Urteil: trägt vollständig.** Konstruktion, alle vier Teile (1)–(4) von Satz Z2 und die Folgerung Z2′ sind rechnerisch und logisch lückenlos.

**Einzelprüfung:**
- **Voraussetzungen & (1) (Zeilen, Blockieren, `(L)`):** `C ≥ 1`, `q ≥ 64(C+1)² ≥ 256`, `S` blockierend mit `d ≤ CQ`, `(L)` am Ankerpaar. Es kommen nur Zeilen hinzu (`S⁺ ⊇ S`, also blockierend), höchstens `|Λ| = Q` Stück (`d⁺ ≤ (C+1)Q`). Falls `(x, a(x), π(a(x)))` schon in `S` liegt, wächst `|S⁺|` nicht und es entsteht kein Konflikt (`y ~ x` verlangt `y ≠ x`). Da der Bau vor jedem Hinzufügen auf Abwesenheit eines Nachbarn derselben Schicht prüft, bleibt `(L)` exakt erhalten.
- **Ausgelassene Wörter (`|G| ≥ Q − u_Λ`):** Wird `x ∈ Λ` ausgelassen, existiert `y ~ x` mit bereits vorhandener Zeile `(y, a(x), π(a(x)))`. Liegt diese in `S`, ist `x` unmittelbar `u`-unsauber. Wurde sie vorher hinzugefügt, ist `y ∈ Λ` mit `a(y) = a(x)`, und `(y, a(y), b(y)) ∈ S` bezeugt mit `b' = b(y)` erneut, dass `x` `u`-unsauber ist.
- **Wahl der Scheibe (`u_Λ ≤ 6CQ/q`, `d_Λ ≤ 3CQ/q²`):** Ein `u`-unsauberes `x` teilt mit einem Nachbarn `y ~ x` (Unterschied in einer alten Richtung `i`) den Anker `a(x)`; die zwei Zeilen `(x, a(x), b(x))` und `(y, a(x), b')` liegen in derselben gemischten `(i, v)`-Fläche mit `m ≥ 2`. Je Richtung `i` gilt `∑_{m ≥ 2} m ≤ 2 ∑ (m−1) = 2d`; Union Bound über die `q` alten Richtungen liefert höchstens `2qd ≤ 2qCQ` `u`-unsaubere Wörter. Über die `q²` Scheiben zu festem `(i₀, j₀)` liefert Markov jeweils **strikt** weniger als `q²/3` schlechte Scheiben (`u_Λ > 6CQ/q` bzw. `d_Λ > 3CQ/q²`). Es bleibt mindestens eine gute Scheibe (sogar `> q²/3`).
- **(2) (`X^{hv}(S⁺) ≥ 0,4 qB`):** Jedes `x ∈ G` liegt in `C(q−2, 2)` Flächen `F ⊆ Λ` und in einer Stapelschicht `σ_{a(x)}`. Bei `M = C(q−2, 2) Q/q` Summanden `(F, k)` ist `t ↦ t(t/M − 1)` wachsend für `t/M ≥ 1/2`; hier gilt `t₀/M = q(1 − u_Λ/Q) ≥ q − 6C ≫ 1/2`, sodass Cauchy–Schwarz `X_Λ ≥ C(q−2,2)(Q − u_Λ)(q(1 − u_Λ/Q) − 1) ≥ C(q−2,2)Q(q − 1 − 12C)` liefert (da `(1−6C/q)(q−6C−1) = q − 1 − 12C + (36C² + 6C)/q ≥ q − 1 − 12C`). Leichte Flächen `F ⊆ Λ` mit `k⁺_F ≤ k* = q²/(32(C+1)²)` tragen unter `(L)` höchstens `q k⁺_F ≤ q k*` Ecken, zusammen über die `C(q−2,2)Q/q²` Flächen höchstens `C(q−2,2)Q · k*/q ≤ C(q−2,2)Q · q/128` (wegen `C ≥ 1`). Mit `C(q−2,2) ≥ (q²/2)(1 − 5/q)` und `q²Q = B` ergibt sich
  $$f_2(C, q) = \tfrac{1}{2}\bigl(1 - \tfrac{5}{q}\bigr)\bigl(1 - \tfrac{1}{q} - \tfrac{12C}{q} - \tfrac{1}{128}\bigr).$$
  Da `C/(C+1)²` für `C ≥ 1` streng fällt (Maximum `1/4` bei `C = 1`) und beide Faktoren in `q` streng steigen, liegt das globale Infimum für alle reellen `C ≥ 1`, `q ≥ 64(C+1)²` exakt bei `(C, q) = (1, 256)` mit Wert **`60491/131072 ≈ 0,4615097 ≥ 0,46 ≥ 0,4`** (rational in `verify_g1_g2_g3.py` bestätigt).
- **(3) (`D₂(S⁺)/q² ≥ 0,45 B`):** Mit `ℤ/qℤ`-Addition trifft genau eine der `q` Verschiebungen `π_s(a) = a + s` die Farbe `b(x)`, also existiert ein `s` mit höchstens `Q/q` Treffern auf `Λ`. Höchstens `(6C+1)Q/q` Wörter in `Λ` sind ausgelassen oder getroffen; alle übrigen haben `δ⁺(x) ≥ 1`. Von den `Q·C(q−2,2)(q−1)²` **geordneten** Abstand-2-Paaren in `Λ` (Definition `D_r` wie Nr. 306 / N13 abgeglichen) enthalten höchstens der Anteil `2(6C+1)/q` ein schlechtes Wort. Mit
  $$f_3(C, q) = \tfrac{1}{2}\bigl(1 - \tfrac{5}{q}\bigr)\bigl(1 - \tfrac{1}{q}\bigr)^2\bigl(1 - \tfrac{12C+2}{q}\bigr)$$
  fällt `(6C+1)/(C+1)²` für `C ≥ 1` streng (Ableitung `(4 − 6C)/(C+1)³ < 0`, Maximum `7/4` bei `C = 1`), sodass das globale Infimum erneut bei `(C, q) = (1, 256)` liegt mit exakt **`1974874275/4294967296 ≈ 0,45981125 ≥ 0,45`**.
- **(4) (`∑_{x ∈ Λ} ω⁺(x) ≤ 2B + 4CQ`):** Unter `(L)` ist `ω⁺(x) ≤ ∑_σ g⁺_σ(x) = ∑_{y ~ x} c⁺(y)`. Jedes `y ∈ Λ` hat `(q−2)(q−1)` Nachbarn in `Λ` (`∑_{y ∈ Λ} c⁺(y) ≤ 2Q + d_Λ`); jedes `y ∈ ∂Λ` (`|∂Λ| = 2(q−1)Q`) hat genau einen Nachbarn in `Λ` und keine neue Zeile (`∑_{y ∈ ∂Λ} c⁺(y) ≤ 2(q−1)Q + d`). Zusammen: `(q−2)(q−1)(2Q + d_Λ) + 2(q−1)Q + d = 2(q−1)²Q + (q−2)(q−1)d_Λ + d ≤ 2q²Q + q²d_Λ + d ≤ 2B + 3CQ + CQ = 2B + 4CQ`.
- **Folgerung Z2′:** `S⁺` ist blockierend, erfüllt `(L)` und `d⁺ ≤ (C+1)Q`. Unter `(L)` gilt `X^{hv}(S⁺) ≤ q ∑_{k⁺_F > k*} k⁺_F`; Bedingung (i) liefert `X^{hv}(S⁺) < qB/16`, im Widerspruch zu `0,4 qB`. Bedingung (ii) liefert wegen `D₁ ≥ 0` sofort `D₂(S⁺)/q² ≤ B/(600(C+1)²) ≤ B/2400`, im Widerspruch zu `0,45 B`. (Geradeneinfachheit wird für `Z2′` nicht benötigt; die Grenze, dass `S⁺` selbst nicht geradeneinfach ist, wird in [`LEMMA_Z_ZWEIG_B_FABLE.md`](LEMMA_Z_ZWEIG_B_FABLE.md) Z. 20 und Z. 92 ausdrücklich festgehalten und im eigenen `q=3`-Test bestätigt: `6` von `81` Überlagerungen sind nicht geradeneinfach.)

**Befunde:**
1. **`LEMMA_Z_ZWEIG_B_FABLE.md`, Z. 59 vs. Z. 77 — kleiner Darstellungshinweis (trivial reparierbar):** Im *Bau* (Z. 59) wird `π` als beliebige Permutation von `[q]` eingeführt und erst im Beweis von (3) (Z. 77) auf eine Verschiebung `π_s(a) = a + s` spezialisiert. Weil weder die Wahl von `Λ` (hängt nur an `a(x)` und `S`) noch die Beweise von (1), (2), (4) die Wahl von `π` nutzen, gelten (1)–(4) simultan für `π = π_s`. Eine kurze Notiz im *Bau* („für (3): `π = π_s`“) macht die Simultaneität sofort sichtbar.

---

### Eigene Python-Prüfung (Reproduktion)

```sh
cd scripts/fernziel/gegenlese_helium_g1_g3
sha256sum -c SHA256SUMS
./run_all.sh | diff -u output.txt -
```

Lauf `GEGENLESE-HELIUM-G1-G3`, 23.12.2026. Python 3 (`std`-only, deterministisch, kein Seed), ein Thread. Laufzeit ~5 s, Zweitlauf bytegleich (`output.txt` SHA-256 `74a9b1b8a374e7dac31c18bc055b9aa8500ab55b2e4be8483d309129830e8e4e`). Geprüft:
- **G1:** Momentidentitäten von Satz L (d) für `q = 3..200`; RS-Stärke-4-Modell (`q = 5, 7, 11`): `(L-i)`, `(L-ii)`, Disjunktheit, exakte Verteilung Satz L (d), `OA(q³; 3, q, q)`-Äquivalenz; `PG(2,5)`-Paaranzahl `2(q−1)`.
- **G2:** exakte Bruchrechnung für `c₀(q)`, `c₀(101)`, `c₀(5)`, `c₀(7)`, Asymptotik `617/256`; expliziter `q=2`-Randfall (`C₀=1, C₁=0`); Schranke `q ≥ 3`; erschöpfender Test aller `256` Teilmengen für `q = 2, d = 2` (`193` zulässig); exakter Fourier-/Lemma-A-/Korollar-0-Test über dem Nicht-Primkörper `𝔽₄` (`q = 4, d = 2`, 3 Fälle) und über `𝔽₃³` (`q = 3, d = 3`, 2 Fälle).
- **G3:** exakte Rationalwerte an `(C, q) = (1, 256)` (`60491/131072` und `1974874275/4294967296`), Gitterprüfung inkl. nichtganzzahliger `C`; `Z2′`-Schwellen; expliziter `(L)`-Test bei `q = 3` (`N = 57, d = 30`, `81` Überlagerungen, `6` nicht geradeneinfach, davon Beispiel `added=1, line_simple=False`).

---

## Teil 2 · Was sich ergibt (vermutet, keine ausgeführten Beweise)

1. **(G1 / Stärke 5) Einzelschicht-Hindernis statt `(BZ3)`:** Die Lokalform `L3` verlangt nicht nur `3q²(q−1)` Bögen und `3` je Tripel, sondern drei Zerlegungen in je `q−1` Schichten (`(q−1)`-Netze aus Bögen der Form). In Ordnung 9 existiert nach `Befund 9a` überhaupt keine einzelne Schicht. Vermutet wird, dass die Existenz bereits *einer* Schicht aus Bögen der Form außerhalb von `PG(2,q)` eine schärfere (und möglicherweise lokal leichter falsifizierbare) Zwischenstufe zwischen `(PU)` und `(D3)` bildet als `(BZ3)/(PU3)`.
2. **(G2 / Z-T) Gewicht `m(f) = 1` statt Kappungsdecke:** Da Korollar 0 schon ab `q = 5` über `0,131525` (Nr. 130) liegt, aber prinzipiell bei `C₀ = 1/4` endet, weil `∑ X ≤ ∑ m X ≤ k A τ` alle Formen mit `m(f) = 1` wie den Mittelwert behandelt, wäre die eigentliche Frage jenseits von `C₀ = 1/4`, ob sich `∑_{m=1} X` im Fenster vom `m ≥ 2`-Anteil spektral abtrennen lässt (analog zur Lokalisierung `m ≤ h`, jedoch ohne den vollen `κ C₁ < 2`-Verlust der Lochenergie).
3. **(G3 / Lemma Z) Übertrag auf `Ξ` durch gezielte Umbuchung:** Satz Z2 schließt `X^{hv} < B/16` als Zwischenziel in der Klasse `(L)` aus, während `Ξ ≥ qB/16` (N10′) durch *eine* Scheibe nicht erreichbar ist. Vermutet wird, dass ein gezielter Test an *mehreren* fast-schweren Flächen (`k* − O(q) < k_F ≤ k*`) entscheidet, ob sich vorhandene Überlast mit `O(Q)` Zeilen nach `Ξ` umbuchen lässt oder ob `(b′)` im Gegensatz zu `(b)` tatsächlich robust bleibt.

---

## HANDOVER

```text
branch: helium/gegenlese-g1-g3
commit: siehe PR
target: Gegenlese G1 (Satz L/Reduktion), G2 (Korollar 0), G3 (Satz Z2/Z2')
live_record: n/a (Theorie-Gegenlese)
run_log (letzte 3, unveraendert): STAERKE5-HALL25 | LEMMA-Z-ZWEIG-B | STAERKE5-OHNE-E
gate_status: verifiers SHA 3/3, git diff main -- verifiers/ leer, test_verifiers 23/23;
  eigenstaendige Pruefung verify_g1_g2_g3.py PASS, Zweitlauf bytegleich, SHA256SUMS OK
files: 5 neu (1 Bericht, 4 unter scripts/fernziel/gegenlese_helium_g1_g3/) / 0 geaendert / geschuetzte Pfade leer
deviations: THEOREMS, RUN_LOG, STATUS, FERNZIEL, ANSAETZE laut Auftrag nicht geaendert;
  Budget: Erstlauf ~5 s, Repro ~5 s, gesamt ~10 s; keine offenen Abbruchpunkte in G1-G3
unverified: Bruck 1963 (Literatur, Nr. 359); Segre 1955 (Literatur); Lemma V / F1-F3 (Nr. 357, B);
  Vollstaendigkeit von N10/N13 jenseits der fuer Z2/Z2' genutzten Definitionen; Teil 2 (3 Vermutungen)
repro: cd scripts/fernziel/gegenlese_helium_g1_g3 && sha256sum -c SHA256SUMS && ./run_all.sh | diff -u output.txt -
sha256 (output.txt): 74a9b1b8a374e7dac31c18bc055b9aa8500ab55b2e4be8483d309129830e8e4e
decision_question: n/a (Pruefbericht, keine Such- oder Tabellenvorhersage)
```
