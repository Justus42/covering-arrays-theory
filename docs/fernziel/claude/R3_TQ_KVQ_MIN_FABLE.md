> **Claude-Antwort**
>
> - Modell: claude-fable-5-2
> - Datum: 11.12.2026, 10:00
> - Batch: Auftrag claude:msgbatch_01REwWj3crWLGZ1MmU3oYadA, abgegeben 11.12.2026, 09:43, fertig 11.12.2026, 09:50
> - Eingelesene Dateien: speichert die Bridge nicht (siehe Abgabe-Meldung)
> - Tokens: Eingabe 77.142 · Ausgabe 63.818 (davon Denken 54.735)
> - Geschätzte Kosten (Batch, 50 % des Standardpreises, Stand 05.12.2026): ~1,58 US-$ (Eingabe 77.142 × 4 $/M, Ausgabe inkl. Denken 63.818 × 20 $/M; Preisstand 05.12.2026); Schätzung der Bridge, Anthropic liefert keine Kosten
> - Denkstufe: high (effort)
> - Datenregel: laut Anthropic kein Training; Batch: Eingabe und Ergebnis bis 29 Tage ab Abgabe gespeichert (markierte Inhalte bis 2 Jahre); kein ZDR
> - stop_reason: end_turn

---

# KV-Q für inklusionsminimale Arrays (Weg 2): widerlegt

Datei: `claude/R3_TQ_KVQ_MIN_FABLE.md`

**Ergebnis.** Die Aussage „`Q = o(qb)` für inklusionsminimale `T` im Fenster“ ist falsch, für jedes feste `C₀ > 0` und entlang aller Primzahlpotenzen `q`.

- **Gegenfamilie (Beweis):** Für jede Primzahlpotenz `q ≥ 4` gibt es ein inklusionsminimales, 2-flächenlochfreies `T ⊆ [q]^{q+1}` mit `s = (1 − 1/q)·b/q²`, `Q = (½ − O(1/q))·qb` und `h = s`. Es hat Minimalabstand 2 (`P₁ = 0`) und Flächen mit `q − 2` Punkten.
- **Teilfrage 1 ist widerlegt:** Ein Anteil `1 − O(1/q)` des gesamten Flächenüberschusses `Js` sitzt in Flächen mit `q − 2` Punkten. Minimalität koppelt schwere Flächen nicht an Kosten anderswo.
- **Teilfrage 2:** Die Familie widerlegt nur Weg 2. Für KV-H ist sie harmlos: `h/(qb) = (q−1)/q⁴ → 0`.

Alles ist Handrechnung in einem Durchgang, ohne Code und nicht gegengelesen. `Q` ist auf zwei unabhängigen Wegen ausgezählt (Flächen und Paare); beide Formeln stimmen für `q = 4, 5, 7, 8, 9, 11` überein. Prüfwerte für eine Coderechnung stehen in §6.

## 1. Notation

- `q` Primzahlpotenz, Koordinaten `I = F_q ∪ {∞}`, `n = q+1`, `b = q^{q−1}`, `J = binom(q+1, 2)`.
- Spalten `v_t = (1, t)` für `t ∈ F_q` und `v_∞ = (0, 1)`. Syndrom `σ(x) = Σ_i x_i v_i`.
- `C = {x : Σ_{t∈F_q} x_t = 0, x_∞ + Σ_t t·x_t = 0}`. Das ist der Hamming-Code aus `hamming(q)` der Gegenlese-Skripte.
- Benutzt wird nur: Jede 2-Fläche enthält genau einen Punkt jedes Syndroms. Also trifft `C` jede 2-Fläche genau einmal, hat Abstand 3 und ist perfekt.
- `C⁰ = {c ∈ C : c_∞ = 0}`.

## 2. Satz A: Sternersetzung

**Status: Beweis (neu, nicht gegengelesen).** Sei `R ⊆ C⁰` beliebig und

`T_R = (C ∖ R) ∪ {c + e_t : c ∈ R, t ∈ F_q}`.

Jeder entfernte Codepunkt wird durch seine `q` Nachbarn `c + e_t` in den Richtungen `t ≠ ∞` ersetzt. Dann gilt:

1. `T_R` trifft jede 2-Fläche.
2. `T_R` ist inklusionsminimal.
3. `|T_R| = b + (q−1)|R|`, also `s = (q−1)|R|`.
4. `h(T_R) = (q−1)|R| = s`.

**Beweis.**

*Größe.* Aus `c + e_t = c′ + e_{t′}` folgt `d(c, c′) ≤ 2`, also `c = c′` und `t = t′`. Kein `c + e_t` liegt in `C`.

*Überdeckung.* Sei `F` eine Fläche mit Codepunkt `c`. Ist `c ∉ R`, so bleibt `c`. Ist `c ∈ R`, so hat `F` eine freie Koordinate `f ≠ ∞`, und `c + e_f ∈ F`.

*Schlüsselrechnung.* Sei `c ∈ C⁰` und `F = c + ⟨e_t, e_∞⟩` mit `t ∈ F_q`.
- Ein Ersatzpunkt `c′ + e_{t′}` in `F` stimmt mit `c` außerhalb `{t, ∞}` überein.
- Seine `∞`-Koordinate ist `c′_∞ = 0 = c_∞`. Er stimmt also mit `c` außerhalb `{t}` überein.
- Damit ist `d(c′, c) ≤ 2`, also `c′ = c` und `t′ = t`.
- Folge: `T_R ∩ F = {c + e_t}`, falls `c ∈ R`, und `T_R ∩ F = {c}`, falls `c ∈ C⁰ ∖ R`.

*Private Flächen.*
- `c + e_t` mit `c ∈ R`: die Fläche `c + ⟨e_t, e_∞⟩`.
- `c ∈ C⁰ ∖ R`: jede Fläche `c + ⟨e_t, e_∞⟩`.
- `c ∈ C` mit `c_∞ ≠ 0`: jede Fläche `c + ⟨e_t, e_{t′}⟩` mit `t ≠ t′` in `F_q`. Auf ihr ist `x_∞ = c_∞ ≠ 0`, alle Ersatzpunkte haben `x_∞ = 0`.

*Löcher.* Löcher liegen nur in den disjunkten Bällen der `c ∈ R`.
- `c` und `c + a·e_t` (`t ≠ ∞`) liegen auf der Geraden durch `c + e_t`, sind also überdeckt.
- `c + u·e_∞` mit `u ≠ 0` ist ein Loch. Sein einziger Codepunkt im Abstand ≤ 1 ist `c`. Ein Ersatzpunkt `c′ + e_t` unterscheidet sich in `∞`; bei Abstand ≤ 1 wäre `c′ + e_t = c`, also `d(c, c′) = 1`.
- Das sind `q − 1` Löcher je `c ∈ R`. ∎

**Bemerkungen.**
- Linearität wird nicht gebraucht. Satz A gilt für jeden 1-perfekten Code mit Gruppenalphabet.
- Alle privaten Flächen der Ersatzpunkte liegen in den `q` Orientierungen `{t, ∞}`. Über alle anderen Orientierungen sagt Minimalität nichts. Das ist der Grund, warum Teilfrage 1 scheitert.

## 3. Satz B: Schnittfamilie mit `Q ≈ qb/2`

Seien `j ≠ k` in `F_q`, `B = {j, k, ∞}`, `L = F_q ∖ {j, k}`, `W = {x : x_B = 0}`.

`R₀ = C ∩ W`, `ρ = |R₀| = q^{q−4} = b/q³`, `T = T_{R₀}`.

Je drei Koordinaten von `C` sind frei, also hat jedes `B`-Muster genau `ρ` Codewörter.

**Satz B. Status: Beweis (neu, nicht gegengelesen).** Für `q ≥ 4` gilt:

- `T` ist 2-flächenlochfrei und inklusionsminimal (Satz A).
- `s = h = (q−1)·q^{q−4} = (1 − 1/q)·b/q²`. Das ist das Fenster mit `C₀ = 1`.
- `P₁ = 0`.
- Genau `binom(q−2, 2)·ρ` Flächen haben `m_F = q − 2`. Genau `ρ·((q−2)(q−3) + 3(q−1)²)` Flächen haben `m_F = 2`. Alle übrigen sind Singletons.
- `Q = ρ·[binom(q−2,2)·((q−3)² + 2) + 3(q−1)²] = q^{q−4}·(q⁴ − 11q³ + 53q² − 103q + 72)/2`.
- `Q/(qb) = (q⁴ − 11q³ + 53q² − 103q + 72)/(2q⁴) → 1/2`, und `Q/(Js) = (1 − o(1))·q`.

**Herkunft der schweren Flächen.** Für `t ∈ L` ist `R₀ + e_t = {x ∈ W : σ(x) = v_t}` eine volle Syndromklasse in `W`. Eine Fläche `F ⊆ W` mit Orientierung in `L` enthält je einen Punkt jeder dieser `q − 2` Klassen und sonst keinen Punkt von `T`:
- `C ∩ W = R₀` ist entfernt.
- `R₀ + e_j` und `R₀ + e_k` liegen außerhalb `W`.

`T ∩ W` ist ein Teilwürfel der Dimension `q − 2` mit Dichte `(q−2)/q²`. Anders als der volle Teilwürfel aus Nr. 35 ist er nicht redundant.

### 3.1 Flächenformel

**Lemma. Status: Beweis.** Sei `F` die Fläche mit Codepunkt `c` und Orientierung `{f, g}`. Für `t ∈ F_q ∖ {f, g}` sei `w_t = α_t e_f + β_t e_g − e_t` das Codewort mit `α_t v_f + β_t v_g = v_t`. Dann ist für `R ⊆ C⁰`

`m_F = [c ∉ R] + [c ∈ R]·|{f,g} ∖ {∞}| + #{t ∈ F_q ∖ {f,g} : c + w_t ∈ R}`.

*Beweis.* `c′ + e_t ∈ F` heißt `c′ − c + e_t ∈ ⟨e_f, e_g⟩`. Für `t ∈ {f, g}` folgt `c′ = c`. Sonst ist `c′ − c` das eindeutige Codewort mit Träger in `{f, g, t}` und Eintrag `−1` bei `t`. ∎

Koeffizienten:
- `f, g ∈ F_q`: `α_t = (g−t)/(g−f)`, `β_t = (t−f)/(g−f)`.
- `g = ∞`: `α_t = 1`, `β_t = t − f`.

In beiden Fällen sind `α_t, β_t ≠ 0`, und `t ↦ β_t` ist injektiv.

### 3.2 Auszählung

Flächen entsprechen bijektiv den Paaren `(c, {f,g})`. Sei `π(c) = (c_j, c_k, c_∞)`. Die Bedingung `c + w_t ∈ R₀` heißt `π(c + w_t) = 0`. Im Folgenden ist `f ∈ L`.

| Orientierung | Bedingung an `c` | `m_F` | Anzahl je Orientierung |
|---|---|---|---|
| `{f,g} ⊆ L` | `π(c) = 0` | `q−2` | `ρ` |
| | `π(c) = (1,0,0)` oder `(0,1,0)` | 2 | `2ρ` |
| `{f, ∞}` | `π(c) = (0,0,u)`, `u ∉ {0, f−j, f−k}` | 2 | `(q−3)ρ` |
| | `π(c) = (1,0,f−j)` oder `(0,1,f−k)` | 2 | `2ρ` |
| `{f, j}` | `π(c) = 0` (Punkte `c+e_f`, `c+e_j`) | 2 | `ρ` |
| | `π(c) = (a,0,0)`, `−a ∈ {β_t : t ∈ L∖f}` | 2 | `(q−3)ρ` |
| | `π(c) = (−β_k, 1, 0)` | 2 | `ρ` |
| `{j, k}` | `π(c) = 0` (Punkte `c+e_j`, `c+e_k`) | 2 | `ρ` |
| | `π(c) = (−α_t, −β_t, 0)`, `t ∈ L` | 2 | `(q−2)ρ` |
| `{j, ∞}` | `π(c) = (−1, 0, j−t)`, `t ∈ L` | 2 | `(q−2)ρ` |
| | `π(c) = (−1, 1, j−k)` | 2 | `ρ` |

`{f, k}` und `{k, ∞}` sind symmetrisch zu `{f, j}` und `{j, ∞}`. Alle nicht genannten Flächen haben `m_F = 1`. Dazu gehören die privaten Flächen `c + ⟨e_t, e_∞⟩` mit `c ∈ R₀`.

**Kontrolle 1 (Beweis).** In jeder Orientierung ist `Σ_F (m_F − 1) = (q−1)ρ = s`:
- `{f,g} ⊆ L`: `(q−3) + 2`.
- `{f, ∞}`: `(q−3) + 2`.
- `{f, j}`: `1 + (q−3) + 1`.
- `{j, k}`: `1 + (q−2)`.
- `{j, ∞}`: `(q−2) + 1`.

**Summe.** Es gibt `binom(q−2, 2)` Orientierungen in `L`, `q−2` vom Typ `{f, ∞}`, `2(q−2)` vom Typ `{f, j}` oder `{f, k}` und 3 in `B`. Das ergibt die Flächenzahlen und `Q` aus Satz B.

### 3.3 Kontrolle 2: Paarzählung

**Status: Beweis.** Unabhängig von §3.2 zähle ich Paare.

- **`P₁ = 0`.**
  - Paare in `C ∖ R₀` haben Abstand ≥ 3.
  - `c″ ∈ C` und `c + e_i` haben Abstand `wt(c″ − c − e_i) ≥ 2`.
  - `c + e_i` und `c′ + e_{i′}` hätten Abstand 1 nur, wenn `d = c′ − c` Gewicht 3 hat mit `d_i = 1`, `d_{i′} = −1`. Dann wäre `v_i − v_{i′} = (0, i − i′)` ein Vielfaches eines `v_g` mit `g ∈ L`. Das ist unmöglich.
- **Ungeordnete Abstand-2-Paare `p₂`:**
  - Gleiches `c`: `ρ·binom(q, 2)`.
  - Zwei Ersatzpunkte mit `c ≠ c′`: Träger der Größe 3 oder 4 in `L`, je Träger 12 geordnete Fälle. Zusammen `6·binom(q−1, 4)·ρ` ungeordnete Paare.
  - `C ∖ R₀` gegen Ersatzpunkte: Gewicht-3-Codewörter `d` mit `d_i = 1`, die nicht in `R₀` liegen. Das sind `ρ·[q·binom(q,2) − (q−2)·binom(q−3,2)]`.
- **Ergebnis:** `p₂ = ρ·[binom(q,2) + 6·binom(q−1,4) + q·binom(q,2) − (q−2)·binom(q−3,2)]`.
- **Abgleich:** `Q = 2p₂ − Js` ergibt je `ρ` die Werte 30, 66, 288, 552, 990, 2676 für `q = 4, 5, 7, 8, 9, 11`. Das sind dieselben Werte wie in §3.2. Beide Ausdrücke sind Polynome vom Grad 4 in `q`, also identisch.

## 4. Alle `C₀`

**Korollar. Status: Beweis (untere Schranken, nicht exakt ausgezählt).** Für jedes feste `C₀ > 0` gibt es entlang der Primzahlpotenzen inklusionsminimale `T` im Fenster mit `h = s` und `Q ≥ (c(C₀) − o(1))·qb`. Dabei ist `c(C₀) = C₀/2` für `C₀ ≤ 1` und `c(C₀) = ⌊C₀⌋/2` für `C₀ ≥ 1`.

- **`C₀ < 1`:** Wähle `g ∈ L` und `G ⊆ F_q` mit `|G| = ⌊C₀q⌋`. Setze `R = {c ∈ R₀ : c_g ∈ G}`.
  - `s = (q−1)·|G|·q^{q−5} ≤ C₀b/q²`.
  - Flächen in `W` mit Orientierung in `L ∖ {g}` und `x_g ∈ G` haben `m_F ≥ q − 3`.
  - Also `Q ≥ binom(q−3, 2)·(q−4)²·|G|·q^{q−5}`.
- **`C₀ ≥ 1`:** Setze `R = {c ∈ C : c_j = c_∞ = 0, c_k ∈ K}` mit `|K| = ⌊C₀⌋`.
  - `s = (q−1)·|K|·q^{q−4}`.
  - Jede Schicht `x_k = a ∈ K` trägt `binom(q−2, 2)·ρ` Flächen mit `m_F ≥ q − 2`.

Minimalität und `h = s` folgen in beiden Fällen aus Satz A.

## 5. Teilfrage 1: Kosten einer schweren Fläche

**Status: widerlegt (Beweis über Satz B).**

- Die schweren Flächen tragen den Überschuss `binom(q−2, 2)·ρ·(q−3)`. Das ist der Anteil `(q−2)(q−3)²/((q−1)q(q+1)) = 1 − 8/q + O(1/q²)` von `Js`.
- Außerhalb der schweren Flächen liegt nur der Überschuss `ρ·(8q² − 22q + 18)/2 ≈ 4q²ρ`.
- Dagegen ist `Σ_{F schwer} m_F²/q ≈ q³ρ/2`.
- Eine Kostenschranke „schwere Fläche mit `m` Punkten erzwingt Überschuss `≳ m²/q` außerhalb, ohne Doppelzählung“ ist also um den Faktor `≈ q/8` verletzt.

**Mechanismus.** Jeder Punkt `c + e_f` mit `f ∈ L` liegt in `q − 3` schweren Flächen. Seine private Fläche `c + ⟨e_f, e_∞⟩` kostet nichts. Die schweren Flächen bezahlen sich gegenseitig: Derselbe Überschuss wird in `binom(q−2, 2)` Orientierungen gezählt.

## 6. Prüfwerte für eine Coderechnung

Mit `hamming(q)` aus den Gegenlese-Skripten und zum Beispiel `j = 0`, `k = 1`. Entferne die Codewörter mit `x_0 = x_1 = x_q = 0` und füge für jedes davon `c + e_t` mit `t = 0, …, q−1` hinzu. Für `q = 4` in `F_4` rechnen.

| `q` | `N` | `s = h` | `Q` | `p₂` (ungeordnet) | max `m_F` | Flächen mit max `m_F` | Flächen mit `m_F = 2` | `Q − q(q−1)s/2 − h` |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 4 | 67 | 3 | 30 | 30 | 2 | – | 30 | 9 |
| 5 | 645 | 20 | 330 | 315 | 3 | 15 | 270 | 110 |
| 7 | 119 707 | 2058 | 98 784 | 78 204 | 5 | 3430 | 43 904 | 53 508 |

Außerdem: `p₁ = 0`, alle Punkte privat, `E = h + q²s`. Bei `q = 4` ist `q − 2 = 2`; die 30 Flächen mit `m_F = 2` enthalten dort den schweren Typ.

## 7. Einordnung

- **Weg 2 ist geschlossen.** `Q = o(qb)` gilt für minimale `T` nicht, auch nicht mit der Zusatzannahme Minimalabstand 2. Die Abbruchregel (alte Ordnung, Annahme `m_F ≤ L`) ist nicht berührt; das Ergebnis ist eine Widerlegung.
- **KV-H ist nicht berührt.** Für jedes `T_R` ist `h = s`. Das passt zu Nr. 43: `|R| = s/(q−1)`, ein Gegenmodell bräuchte `|R| ≥ c·q·s`.
- **Kein Widerspruch zu KV1.** Schichten eines billigen Arrays haben etwa `qb` Löcher. Die Familie ist keine solche Schicht.
- **Wo Lemma N verliert.** Der Verlust `Q − q(q−1)s/2 − h = Σ_x (N−1)(N−2)/2` ist hier `Θ(qb)`. Er sitzt auf den `b/q` Punkten von `W`, die etwa `q`-fach überdeckt sind, weit weg von den Löchern. Zweite Momente (`Q`, `P₂`, `Φ`) sehen das quadratisch, `h` nur linear.
- **Das Profil aus KV_FABLE §2.2 ist kein Hindernis.** „`Q ≥ c·qb` mit schweren Flächen in einem konstanten Anteil der Orientierungen“ ist mit Minimalität und `h = s` vereinbar. Für KV-P und KV-2 fehlt damit ebenfalls jede Aussicht auf eine obere Schranke für `Q`.
- **Weg 3 ist verträglich.** `|C ∖ T| = s/(q−1)` ist winzig, obwohl `|T Δ C| = s·(q+1)/(q−1)`.
- **Vergleich mit Nr. 42.** Die Schnitt-Reparatur (Kodimension 2, drei Verschiebungen) hat `m_F ≤ 2` und `h = (q−2)s`. Die Sternersetzung (Kodimension 3, `q` Verschiebungen) hat `m_F = q − 2` und `h = s`. Schwere Flächen und viele Löcher treten in den bekannten minimalen Familien getrennt auf.
- **Reichweite.** Die Widerlegung gilt entlang der Primzahlpotenzen. Für andere `q` ist nichts gezeigt; dort ist schon offen, ob das Fenster nicht leer ist.

## 8. Tabelle

| Aussage | Ergebnis | Status | was fehlt |
|---|---|---|---|
| Satz A: `T_R` lochfrei, minimal, `s = h = (q−1)|R|` | bewiesen für jedes `R ⊆ C⁰` | Beweis (neu) | Gegenlese |
| Flächenformel §3.1 | `m_F` aus `c` und `w_t` | Beweis (neu) | Gegenlese |
| Satz B: Flächenverteilung, `Q`, `P₁ = 0` | `Q/(qb) → 1/2` bei `C₀ = 1` | Beweis (neu), zwei Zählwege | Gegenlese, Code (§6) |
| Korollar §4: alle `C₀` | `Q ≥ (c(C₀) − o(1))·qb` | Beweis (untere Schranke) | exakte Auszählung nicht gemacht |
| Teilfrage 1: Kostenschranke `m²/q` | falsch, Faktor `≈ q/8` | widerlegt | – |
| „`Q = o(qb)` für minimale `T` im Fenster“ | falsch | widerlegt | – |
| KV-H | unberührt, Familie hat `h = s` | offen | – |

**Tragende Stellen für die Gegenlese.**
1. Satz A, Schlüsselrechnung: Ein Ersatzpunkt in `c + ⟨e_t, e_∞⟩` hat die `∞`-Koordinate `0 = c_∞`, daraus `d(c′, c) ≤ 2`.
2. Satz A, Löcher: `c + u·e_∞` ist von keinem Ersatzpunkt überdeckt.
3. §3.1: Eindeutigkeit von `w_t` und die Werte von `α_t`, `β_t`.
4. §3.2, erste Zeile: `m_F = q − 2` auf den `binom(q−2, 2)·ρ` Flächen in `W`.
5. §3.2, Zeile `{f, j}`: `β_t` durchläuft für `t ∈ L ∖ f` genau `q − 3` Werte ungleich `0, 1, β_k`.
6. §3.3: je Träger 12 geordnete Fälle, und die Zahl `q·binom(q,2) − (q−2)·binom(q−3,2)`.

**Empfehlung.**
- Weg 2 schließen und Nr. 35 in der Synthese ergänzen: KV-Q ist auch für inklusionsminimale `T` falsch.
- Satz A als zweite minimale Familie neben Nr. 42 ablegen.
- Die Prüfwerte aus §6 einmal rechnen lassen.
- Für KV-H bleiben `E = Σ(N−1)_+` und Weg 3 (`|C ∖ T|`). Größen zweiter Ordnung sind als Hebel erledigt.
