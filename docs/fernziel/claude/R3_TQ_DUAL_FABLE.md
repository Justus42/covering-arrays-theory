> **Claude-Antwort**
>
> - Modell: claude-fable-5-2
> - Datum: 10.12.2026, 13:16
> - Batch: Auftrag claude:msgbatch_01JKQ6Ki9BUPQx1Szog6ZWvq, abgegeben 10.12.2026, 11:31, fertig 10.12.2026, 11:43
> - Eingelesene Dateien: speichert die Bridge nicht (siehe Abgabe-Meldung)
> - Tokens: Eingabe 218.640 · Ausgabe 115.966 (davon Denken 106.764)
> - Geschätzte Kosten (Batch, 50 % des Standardpreises, Stand 05.12.2026): ~3,19 US-$ (Eingabe 218.640 × 4 $/M, Ausgabe inkl. Denken 115.966 × 20 $/M; Preisstand 05.12.2026); Schätzung der Bridge, Anthropic liefert keine Kosten
> - Denkstufe: high (effort)
> - Datenregel: laut Anthropic kein Training; Batch: Eingabe und Ergebnis bis 29 Tage ab Abgabe gespeichert (markierte Inhalte bis 2 Jahre); kein ZDR
> - stop_reason: end_turn

---

# Analytischer Dual der Drei-Punkt-SDP für `M(Λ)`, FC-Lage

**Ergebnis.** Das Ziel ist nicht erreicht: Ich habe keine explizite duale Lösung für alle `q` und keinen Beweis für `M ≤ (1−c)q²`. Nichts hier ist gerechnet; alles ist Handrechnung, geprüft nur an den Zahlen aus den Berichten und den beiden CSV. Was vorliegt:

- eine löserfreie Normalform des Duals (Lemma D, Beweis);
- das exakte Spektrum des Cayley-Graphen der FC-Lage in geschlossener Form (Lemma F, Beweis);
- eine untere Schranke `SDP ≥ (1/12 − o(1))·q²` (Satz U, Beweis asymptotisch): Die Drei-Punkt-SDP kann nie mehr als einen konstanten Faktor liefern;
- eine notwendige Bedingung an jeden Dual und zwei einfache Ansatzklassen, die nichts oder nicht genug bringen;
- eine Prüfliste für Claude Code (§3).

Notation: Spalten `C_t = (1,t,t²,t³)`, `C_∞ = (0,0,0,1)`, `E = (0,1,0,0)`. `K* = K∖0`, `A' = A∖0`, `n' = #A'`, `N = q⁴`. `Γ` ist der Graph auf `A'` mit `a ~ b ⇔ a−b ∈ K*`.

## 1. Teilfrage 1: Struktur

### 1.1 Lemma D (Normalform des Duals) — **Beweis**

Seien `t ∈ ℝ`, `y ∈ ℝ^{A'}`, `Y'` symmetrisch auf `A'` mit

- (0) `Y = [[t, −yᵀ],[−y, Y']] ⪰ 0`,
- (i) `Y'_aa ≤ 2y_a − 1` für alle `a`,
- (ii) für jedes Dreieck (`a ≠ b`, `a, b, a−b ∈ A'`): `S(a,b) := Σ Y'` über die sechs Paare `(a,b), (b,a), (−a,b−a), (b−a,−a), (−b,a−b), (a−b,−b)` ist `≤ 0`.

Dann gilt `m ≤ 1 + t` für jede Packung.

Beweis. `0 ≤ ⟨Y, M3⟩ = t − 2Σ y_a g(a) + Σ Y'_aa g(a) + Σ_{a≠b} Y'_ab T(a,b)`. `T` lebt auf Dreiecken und ist unter den sechs Bildern invariant, also ist die letzte Summe `(1/6)·Σ T·S ≤ 0`. Mit (i) und `g ≥ 0` folgt `0 ≤ t − Σ g = t − (m−1)`. ∎

Folgen:
- Auf Kanten von `Γ` (`a−b ∈ K*`) ist `Y'` frei.
- `λ` wird nicht gebraucht: `λ(T_c ≥ 0) = −S` der Klasse, alle anderen `λ = 0`.
- Jedes solche `Y` ist ein eigenständiges Zertifikat. Ohne (ii)-Mittelung und ohne Vorzeichen wäre das `1 + ϑ(Γ)`; die Stufe hier ist `1 + ϑ'(Γ)` mit Dreieckssymmetrie.

### 1.2 Lesung der CSV

- **`q = 5` (Befund, an den Zahlen nachgerechnet).**
  - `Y_aa + 2Y_0a + 1 = 0` an den vier geprüften Bahnen `g_0, g_1, g_4, g_11` auf 10⁻⁶. Beispiel `g_0`: `1,293686 − 2·1,146846 + 1 = 0`. Die übrigen zehn Bahnen stehen in P2.
  - Klassensumme `= −λ`: `T_0`: `8·(−0,195632) + 4·(−0,294605) = −2,743475`, `λ = 2,743474`.
  - Aktiv sind nur Zeilen `T_c ≥ 0`: rund 40 von 210 Klassen haben `λ > 0,05`. Alle `T ≤ g`, `g ≥ 0` und alle Fourier-Zeilen liegen bei `≤ 10⁻⁵`.
  - Also hat der `q = 5`-Dual genau die Form von Lemma D mit Gleichheit in (i). Für `q = 7` sagt der Bericht dasselbe (`λᵀh ≈ 0`); die CSV habe ich nicht gesehen.
- **`q = 4` ist ein anderer Typ (Befund).**
  - `λᵀh = 1,1952` zerlegt sich als `0,5655` (die eine Hyperebene mit 4 Spalten) `+ 12·0,02590` (12 der 16 Hyperebenen mit 3 Spalten) `+ 12·0,02616` (12 der 15 mit 0 Spalten) `+ 0,0050`.
  - `g_1 ≥ 0` und `g_3 ≥ 0` sind aktiv (`λ ≈ 0,36`), also `g = 0` auf den Bahnen mit `hyp = 2` und `hyp = 4`.
  - Viele `T ≤ g`-Zeilen sind aktiv (`0,35` bis `0,51`).
  - Das ist eine Mischung aus LP und M3 bei kleinem geradem `q` und taugt nicht als Vorlage.
- **`Y` ist keine Funktion der exportierten Invarianten — widerlegt.** `q = 5`, drei Bahnen mit identischen Invarianten (`hyp 4,4,15`; `sp_in_ab = 1`; `3:6;2:1`; `4:13;3:8`; jeweils `a−b ∥ C_0`): Y-Zeilen 176, 177, 462 mit `−0,038`, `+0,104`, `+0,227`. Ein Modell „`Y` = Funktion von (hyp, Rang, Spaltenzahl)" passt nicht; es braucht feinere Invarianten (§1.3).

### 1.3 Geometrie hinter den Bahnen

- **Kegel (Beweis, eine Zeile):** `∪_t U_{E,C_t} ∪ U_{E,C_∞} = K_E := {x : x₂³ = x₀x₃²}`, `#K_E = q³`. Aus `(β, α+βt, βt², βt³)` folgt die Gleichung; die Umkehrung über `t = x₃/x₂`.
- Also `K = K_kub ∪ K_E` mit `K_kub` = Vereinigung der reellen Sehnen der Kubik.
- **Ohne `E` ist `M = q²`** (jede imaginäre Sehne `W` hat `W ∩ K_kub = 0`; klassisch, im Repo schon als `M₁ ≥ q²` benutzt). Der ganze Abstand zu `q²` kommt aus den `q+1` Ebenen durch `E`, einer Kantenmenge der Dichte `1/q`.

**Lemma F (Spektrum von `Cay(V, K*)`) — Beweis.**

Keine drei Spalten sind kollinear (`E` liegt auf keiner Sehne; kurze Rechnung, auch in Charakteristik 2). Vier Spalten sind nur abhängig als `{E, C_a, C_b, C_c}`. Jeder Punkt außerhalb der Spalten liegt auf höchstens zwei Sekanten, weil zwei Sehnen der Kubik sich nicht treffen. Die „Doppelpunkte" sind `p = EC_a ∩ C_bC_c`, je drei pro Hyperebene mit vier Spalten. Abzählen der Tripel mit `ab+bc+ca = 0` (bzw. `{∞, a, −a}`) gibt

`D = #Doppelpunkte = (q−1)(q−2)/2` (Charakteristik ≠ 3), `D = q(q−1)/2` (Charakteristik 3).

Mit `1_{K*} = Σ 1_{U_ij∖0} − q·Σ 1_{L_i∖0} − Σ_p 1_{⟨p⟩∖0}` folgt für `u ≠ 0`, `r = r(u)` = Spalten in `H_u`, `d(u)` = Doppelpunkte in `H_u`:

`K̂(u) = q²·r(r−3)/2 + (q+2)(q−1)/2 + D − q·d(u)`.

Für Charakteristik ≠ 3 heißt das `K̂(u) = q·[q·r(r−3)/2 + q − 1 − d(u)]`:

| `r` | `K̂(u)` |
|---|---|
| 0, 3 | `q(q−1−d)` |
| 1, 2 | `−q(1+d)` |
| 4 | `q(3q−1−d)` |

Dazu `#K* = q(q−1)(q²+q+4)/2`.

Kontrollen:
- `#K*` stimmt mit den Berichten: 144, 340, 1260, 2128, 7480 für `q = 4, 5, 7, 8, 11`; für `q = 9` mit `D = 36`: 3320.
- Spur `Σ_u K̂(u) = 0` für `q = 5` nachgerechnet.
- Die Zahl der Hyperebenen mit 4 Spalten ist `D/3` = 1, 2 bei `q = 4, 5`, wie in der CSV.

Folgerungen:
- Der Mittelwert von `d(u)` ist `≈ (q−3)/2`. Der Graph ist „konferenzartig": Eigenwerte `≈ ±q²/2`, Streuung `≈ q^{3/2}` durch `d(u)`. Das ist die Quelle der `q^{3/2}`-Fehlmenge der LP.
- Dazu kommen `(q−1)D/3 ≈ q³/6` Ausreißer `≈ 3q²` (`r = 4`).
- `d(u) ≤ 3q/2 + 1` (Doppelpunkte liegen auf den `q+1` Geraden `EC_a`), also `Λ := max_{u≠0} |1 + K̂(u)| ≤ 3q²`.

**Vorschlag für Invarianten (Ansatzmodell).** Für `x ∈ A'`: die eindeutige imaginäre Sehne oder Tangente `W_x` durch `x`, und `k(W_x) = #(W_x ∩ K_E)` projektiv. `k ≥ 1` für imaginäre Sehnen, sonst wäre `W_x` eine Packung der Größe `q²`; `k ≤ 3`, weil `W_x` nicht im Kegel liegt und `K_E` kubisch ist. Für Paare: Typ von `a−b` (Spaltengerade, Doppelpunkt, nur Kegel, nur Sehne) und ob `W_a = W_b`.

## 2. Teilfrage 2: ein Versuch, kein Beweis

### 2.1 Lemma N (jeder Dual muss die Kegelkanten in jeder Sehne nutzen) — **Beweis**

Sei `(t, y, Y')` wie in Lemma D, `W` eine imaginäre Sehne, `k = #(W ∩ K_E)` projektiv, `R' = W ∖ (0 ∪ K_E)`. Dann

`Σ_{a,b ∈ R', a−b ∈ K_E} Y'_ab ≥ (q² − 1 − k(q−1)) − t`.

Beweis. `v = (1, 1_{R'})`, `0 ≤ vᵀYv ≤ t − #R' + Σ_{a≠b∈R'} Y'_ab`. Paare mit `a−b ∉ K_E` bilden Dreiecke in `W ∖ (0 ∪ K_E) ⊂ A'`; ihre Bahnen bleiben in `R' × R'` und summieren nach (ii) zu `≤ 0`. ∎

Die Bedingung ist quantitativ schwach (Mittel `≳ 1/(6q)` je Kegelkante in der Sehne), aber sie zeigt: Ein Dual, der die Sehnen-Netze ignoriert, bleibt bei `q²`. In `W` ist `Γ` ein Netzgraph mit `k ≤ 3` Richtungen. Im `q = 5`-Dual sind Kanten nur über `E` deutlich positiv, z. B. `a−b = −E`: `Y = 0,446`.

### 2.2 Zwei einfache Klassen ohne (ausreichenden) Gewinn

- **Klasse B: `Y'` = nichtnegative Summe von `1_c 1_cᵀ`, `c = (x+U_ij) ∩ A'` (Cliquen-Überdeckung) — Beweis (Konstante grob).**
  - Aus (0), (i) und Test mit `v = 1`: `t ≥ (Σy)² / (n_max·(2Σy − n')) ≥ n'/n_max`.
  - Jede Nebenklasse trifft jede zu `U_ij` komplementäre Ebene `U_kl` in genau einem Punkt von `K*`. Fasern haben Größe `≤ 2`, außer über höchstens zwei Spaltengeraden. Also `#(c ∩ K) ≥ q²/4 − O(q)`, `n_max ≤ 3q²/4 + O(q)`, `t_B ≥ (2/3)q² − O(q)`.
  - Mit „`O(q)` Doppelpunkte je Nebenklasse" (**Vermutung**, nicht gezählt) sogar `t_B ≥ q² − O(q)`.
  - Da die gemessene SDP bei `0,46` bis `0,51·q²` liegt, ist der optimale Dual nicht von dieser Form.
- **Klasse C: ungewichteter lokaler Hoffman, `Y' = I + β·A_Γ` — Vermutung: bringt asymptotisch nichts (`≈ q²`).**
  - Begründung (Skizze): Die nichttrivialen Eigenwerte von `A_Γ` haben quadratisches Mittel `≈ q⁴/8` (aus `tr A_Γ² = n'·d'`, `d' ≈ N/4`).
  - Das ist genau die Varianz der Arkussinus-Verteilung auf `[−q²/2, q²/2]`, wie bei freier Kompression einer Konferenzmatrix auf die halbe Dimension.
  - Dann ist `λ_min(Γ) ≈ −q²/2` und Hoffman gibt `n'·|τ|/(d'+|τ|) ≈ q²`. Prüfbar (P4).

Einen Dual mit `Y'(a,b) = ψ(a)ψ(b)F(a−b)` (Charakterzerlegung mit Diagonalgewicht) habe ich nicht zu einer Schranke unter der LP gebracht. Entschieden ist diese Klasse nicht.

### 2.3 Satz U (die SDP ist von unten `Ω(q²)`) — **Beweis (asymptotisch, von Hand, nicht gegengerechnet)**

`SDP_{LP+M3}(q) ≥ (1/12 − o(1))·q²` für die FC-Lage. Mit M4 gilt dasselbe (**Skizze**).

Beweis. Uniformer Punkt: `g = γ` auf `A'`; `T(a,b) = τ` auf Dreiecken, `T(a,a) = γ`, sonst 0. Symmetrien, `0 ≤ T ≤ g` und die Nullstellen sind klar. Sei `Ā` die Nichtkanten-Matrix von `Γ`, `T = γI + τĀ`.

1. `Ā` ist Hauptuntermatrix von `Cay(V, A')` mit Eigenwerten `−1 − K̂(u)` (`u ≠ 0`), also `λ_min(Ā) ≥ −Λ`. Wähle `τ = γ/((1+ε)Λ)`; dann `T ⪰ γ·ε/(1+ε)·I`.
2. `M3 ⪰ 0 ⇔ γ²·1ᵀT⁻¹1 ≤ 1`.
   - Mit `d̄` = mittlerer `Ā`-Grad, `w = 1/(γ+τd̄)`, `e = 1 − w·T1` ist `1ᵀe = 0` und `1ᵀT⁻¹1 = w·n' + eᵀT⁻¹e`.
   - Die Grade sind `(1_{A'} * 1_{A'})(a)`. Parseval gibt `Σ_a (deg − d̄)² ≤ (1/N)·Σ_{u≠0} (1+K̂)⁴ ≤ Λ²·n'`.
   - Also `eᵀT⁻¹e ≤ κ·w·n'` mit `κ = 1/(ε(1+ε)(1+ρ))`, `ρ = d̄/((1+ε)Λ)`.
   - Zulässig ist damit `γ·n' = (1+ρ)/(1+κ)`.
3. `d̄ ≥ n'²/N − Λ` (dritte Momente, gleiche Abschätzung). `n' = (q⁴ − 3q² + 4q − 2)/2`, `Λ ≤ 3q²`, also `ρ ≥ q²/(12(1+ε)) − O(1)` und `κ → 0`.
4. LP-Zeilen: `ĝ(u) = 1 − γ(1+K̂(u)) ≥ 1 − γΛ ≈ 1/2 > 0`.
5. M4 (Skizze): `M4 ⪰ 1 − γ − γΛ − τn' ≈ 1 − 1/2 − 1/36 > 0`. ∎

Folgen:
- Die Drei-Punkt-SDP beweist bestenfalls `M ≤ c*·q²` mit `c* ≥ 1/12`, nie `o(q²)`.
- Das ist mit dem Ziel `(1−c)q²` verträglich, entscheidet es aber nicht.
- Die Konstante ist grob, weil die `r = 4`-Ausreißer `Λ` bestimmen. Ohne sie gäbe dieselbe Rechnung `q²/2` (**Vermutung**).

### 2.4 Abbruch

Eine obere Schranke `SDP ≤ (1−c)q²` für alle `q` habe ich nicht. Dem Bau nach ist die Lage analog zum lokalen ϑ-Problem des Paley-Graphen; ob es dort einen analytischen Dual gibt, weiß ich nicht aus dem Kopf. Die Messwerte bei primem `q` (`0,459`; `0,471`) vertragen sich mit `c* ≈ 1/2`. `(q²−3)/2` trifft 11 und 23, aber zwei Punkte können Zufall sein.

**Vermutung (schwach):** `SDP/q² → c* ∈ [1/12, 1)` für Charakteristik ≠ 3, mit `c*` nahe `1/2`.

## 3. Teilfrage 3: Prüfliste für Claude Code

Zahlenvorhersagen für einen Dual-Ansatz kann ich von Hand nicht liefern. Stattdessen exakte Aussagen (P1 bis P3), grobe Erwartungen (P4, P5), ein skalierbarer Ansatz (P6) und ein Stufenvergleich (P7).

- **P1 (exakt, Lemma F).** Per FFT für `q = 4, 5, 7, 8, 9, 11`: `K̂(u)` gleich der Formel mit `r(u)`, `d(u)`; `D` und `#K*` wie angegeben; `max d(u) ≤ 3q/2 + 1`.
- **P2 (exakt, Lemma D).** `q = 5, 7`: `Y_aa + 2Y_0a + 1 = 0` je Bahn und Klassensumme `= −λ(T_c ≥ 0)`. Dann ist `(t, y, Y')` aus den Zertifikatsdaten ein Lemma-D-Zertifikat ohne `λ`.
- **P3 (exakt, Lemma N).** `q = 5, 7`: für jede imaginäre Sehne `W` die Ungleichung aus §2.1 mit `t = Y_00`. Dazu `k(W)` tabellieren.
- **P4 (Vermutung C).** Spektrum von `A_Γ` für `q = 5…13`: zweites Moment `≈ q⁴/8`, Ränder `≈ ±q²/2`, Ausreißer bei `≈ (n'/N)·K̂(u)` der `r = 4`-Hyperebenen. Ungewichteter Hoffman nahe der LP oder darüber.
- **P5 (uniformer Punkt, Satz U bei endlichem `q`).** `L_uni(q) = 1 + max{γn' : γ²·1ᵀ(γI+τĀ)⁻¹1 ≤ 1, γI+τĀ ≻ 0, γΛ ≤ 1}`, eindimensional. Erwartung (Heuristik, Ausreißer dominieren, eher obere Schätzung): etwa 6–7, 10–11, 12–14 für `q = 5, 7, 8`, also klar unter der SDP. Liegt `L_uni` deutlich darüber, ist meine Ausreißer-Heuristik falsch.
- **P6 (skalierbarer Dual-Ansatz „W", fünf Parameter, gültig nach Lemma D).**
  - `y ≡ 1`, `Y' = I + Σ_k β_k A_k` auf `A'`.
  - `A_1`: `a−b` auf einer Spaltengeraden. `A_2`: `a−b` proportional zu einem Doppelpunkt. `A_3`: `a−b ∈ K_E` sonst. `A_4`: `a−b` in genau einer Sehnenebene.
  - `A_5`: Nichtkanten mit `W_a = W_b`, `β_5 ≤ 0` (Bahnen unter (ii) abgeschlossen).
  - `f_W(q) = 1 + min_β 1ᵀY'⁻¹1` unter `Y' ≻ 0`; konvex in `β`.
  - Dicht bis `q ≈ 13`; darüber konjugierte Gradienten und Lanczos mit Faltung per FFT (bis `q ≈ 31`). Damit ist `q = 11, 13, …` erreichbar, wo die SDP nicht läuft.
  - Keine Vorhersage. Regel: Ist `f_W(5) ≤ 13` und `f_W(q)/q²` für `q = 5, 7, 11, 13` nicht steigend, lohnt die analytische Bestimmung von `β(q)`. Liegt `f_W` bei der LP, ist die Klasse erledigt und der Dual braucht Gewichte je Sehne (`k(W)`) oder je Bahn.
- **P7 (Stufenvergleich, `q = 5, 7`).** `1 + ϑ(Γ)`, `1 + ϑ'(Γ)`, und mit Dreieckssymmetrie (= SDP). Das zeigt, ob (ii) als Summe nötig ist. Die gemischten Vorzeichen von `Y` auf `T`-Bahnen sprechen dafür.

## 4. Tabelle

| Teilfrage | Ergebnis | Status | was fehlt |
|---|---|---|---|
| 1 Struktur | Lemma D: Dual = `(t, y, Y')` mit (0), (i), (ii), ohne `λ` | Beweis | – |
| 1 | `q = 5`: nur `T ≥ 0` aktiv (≈ 40/210), `Y_aa = −1 − 2Y_0a`, Klassensumme `= −λ`; `q = 4` anderer Typ (LP-Zeilen, `g_1 = g_3 = 0`) | Befund aus CSV | `q = 7` nachzählen (P2) |
| 1 | `Y` = Funktion der exportierten Invarianten | widerlegt (176/177/462) | Export mit `W_x`, `k(W)`, Differenztyp |
| 1 | `K = K_kub ∪ {x₂³ = x₀x₃²}`; ohne `E` ist `M = q²` | Beweis (Kegel), klassisch (Sehnen) | – |
| 1 | Lemma F: `K̂(u)`, `D`, `#K*` geschlossen | Beweis; `#K*` an 6 Werten geprüft | FFT-Kontrolle (P1) |
| 2 | Lemma N: Kegelkanten je Sehne nötig | Beweis | P3 |
| 2 | Cliquen-Überdeckungs-Dual `≥ (2/3)q² − O(q)` | Beweis (grob) | Doppelpunkte je Nebenklasse für `q² − O(q)` |
| 2 | Ungewichteter lokaler Hoffman `≈ q²` | Vermutung | P4 |
| 2 | Satz U: `SDP ≥ (1/12 − o(1))q²` | Beweis (asymptotisch, nicht gegengerechnet); M4: Skizze | Gegenlese; P5 |
| 2 | Expliziter Dual mit `f(q) ≤ (1−c)q²` | nicht gefunden | offen |
| 3 | Prüfliste P1–P7, Ansatz „W" bis `q ≈ 31` | Ansatz, ohne Zahlenvorhersage außer P5 (Heuristik) | Rechnung |
| Ziel | `SDP/q² → c* ∈ [1/12, 1)`, vermutlich nahe `1/2` | Vermutung (schwach) | obere Schranke für alle `q` |
