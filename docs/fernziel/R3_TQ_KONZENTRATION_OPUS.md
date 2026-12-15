# Flächenkonzentration: Zeuge = Gegenbeispiel zu Z-T; Symmetrie schließt Quotienten `c ≤ 3` aus; Partnerbilanz mit Faktor 1; Vermutung P in der 4-Flach-Form falsch

**Auftrag:** Die Flächenkonzentration `φ_{εq}(T)` im Fenster `s ≤ C·b/q²` klären (Nachtrag 41, Schritt 2; Nachtrag 42 zum laufenden Auftrag). Bearbeitet in Claude Code am 15.12.2026, Branch `claude/exciting-newton-dqkelo`. Code und unveränderte Rohausgaben: [`scripts/fernziel/konzentration/`](../../scripts/fernziel/konzentration/). Nicht gegengelesen.

## 0. Ergebnis

- **Z-T ist weder bewiesen noch widerlegt.** `φ_{εq} → 0` ist nicht gezeigt, und es gibt keinen Zeugen.
- **Die Konzentrationsfrage ist Z-T selbst (C, §1).**
  - Nach der Umkehrung aus Nachtrag 42 ist jedes `T` im Fenster ein Zeuge.
  - Ein Zeuge ist also dasselbe wie ein Gegenbeispiel zu Z-T.
  - Umgekehrt ist „`φ_{εq} → 0` gleichmäßig im Fenster“ unter Z-T leer erfüllt.
  - Die Frage ist damit keine schwächere Zwischenstufe. Sie sagt aber, wie ein Gegenbeispiel aussehen muss.
- **Bessere Größe: die mittlere Flächengröße `ū(T) = Σ_F u_F(u_F−1) / Σ_F (u_F−1)` (C, §1).**
  - Aus Nr. 120 folgt für jede Überdeckung `ū ≥ 2q/σ − 2/(q(q−1))` mit `σ = s·q²/b`.
  - Aus Satz K′ folgt `ū ≤ h + q·φ_h`. Also ist „`φ_{εq} → 0` für jedes `ε`“ gleichwertig mit `ū = o(q)`.
  - Die Umkehrung verschärft sich auf `φ_h ≥ (ū − h)/(q − h)`. Mit `h = q/(2C)` gibt das `φ_h ≥ 3/(2C − 1) − o(1)` statt `1/C`.
- **Satz S (Symmetrie, C, §2).**
  - Sei `T` invariant unter einer Gruppe der Ordnung `g`, die Flächen typtreu und frei permutiert. Dann gilt `σ·(1 + s/g + 2/(q(q−1))) ≥ 2q`.
  - Im Fenster folgt `g ≤ (C²/2 + o(1))·b/q³`. Ein Gegenbeispiel zu Z-T hat also wenig Translationssymmetrie.
- **Quotientenmodelle (C, §2.2).** Gemeint ist `T = ψ⁻¹(C)` mit `ψ: F_q^{q+1} → F_q^c` in der linearen Hülle.
  - `c = 2`: `σ ≥ q(q−1)`. Das folgt aus der Blockiermengen-Schranke `2q − 1` (Jamison, Brouwer–Schrijver).
  - `c = 3`: `σ(σ + 1) ≥ 2q` (Gegenlese: `m(m+1)` ist gerade; ursprünglich `2q − 1`), also `σ ≥ √(2q) − 1`. Kein Modell mit `c ≤ 3` liegt im Fenster.
  - `c = 4` erlaubt Satz S. Dort lautet die Frage: Gibt es `C ⊆ AG(4, q)` mit `|C| = q³ + O(q)`, das jede Gerade mit Richtung in `D(P)` trifft? Das ist die kleinste algebraische Modellklasse, in der ein Zeuge liegen könnte (§3).
- **Messung (§4).**
  - CP-SAT über Quotientenmodelle `c = 3, 4`, `q ≤ 9`.
  - Die besten `T` konzentrieren ihren Überschuss stark: `q = 4`: `φ_2 = 1`, `σ = 6`; `q = 5`: `φ_2 = 0,64`, `σ = 12`.
  - Für `q = 5` ist das eine Überdeckung der linearen Hülle mit `s = 300`. Die bisher im Repo dokumentierte heuristische war `366` (Stufe 4 §6.2). Nachgezählt in der vollen Hülle; kein Minimum.
  - `σ` wächst mit `q`. Kleine `q` sagen über das Fenster wenig: Bei `q ≤ 9` ist `εq` höchstens wenige Punkte, und jede Fläche mit `u ≥ 3` zählt schon als schwer.
- **Lemma V (Partnerbilanz, C, §5).**
  - Hat eine schwere Fläche vom Typ `t` im gemeinsamen Flach keinen schweren Typ `t′`, so trägt `t′` dort mindestens ebenso viel leichten Überschuss. Daraus folgt `φ_h ≤ 1/(2 − p̄_h)` mit dem mittleren Partneranteil `p̄_h`.
  - Haben die Flächen mit `u_F > εq` nie Partner, so ist `σ ≥ 4/(1 + 2ε) − o(1)`. Das ist die Doppelzählung aus Nr. 183 in genauer Form: Faktor 1, wo Vermutung P `Ω(εq)` verlangt.
- **Vermutung P ist in der Form von Dreieck §5 falsch (C, §5).**
  - Gegenbeispiel: Transversale des 4-Flachs plus `u₀ − 1` Punkte einer Fläche. Leichter Überschuss `5(u₀ − 1)` statt `Ω(εq·u₀)`.
  - Die richtige Form hat zwei Teile (§5, offen). (P1) Der leichte Überschuss eines Typs wird nur von `o(q)` partnerlosen schweren Nachbartypen zugleich „benutzt“. (P2) Der Partneranteil bleibt unter `1 − δ`. Zusammen folgt `φ_{εq} → 0`, also Z-T. Lemma V ist (P1) mit der trivialen Vielfachheit `n − 2`.
- **Gescheitert (§5).**
  - Mehr als Faktor 1 gibt die Doppelzählung über 3-Flachs nicht her (das Kreuz ist scharf).
  - Lokale Schranken auf festem `r` erreichen nicht `ū = o(q)`: Satz-M-Schnitte haben `ū_G ≈ 2q/(r−1)`.

| Aussage | Stand | Belegart | Ort |
|---|---|---|---|
| Zeuge (Überdeckung mit `s ≤ Cb/q²` und `φ_{q/(2C)} ≥ 1/C`) ⇔ Gegenbeispiel zu Z-T | bewiesen (aus Nr. 178 und der Umkehrung in Nachtrag 42) | C | §1 |
| Lemma U: `ū(T) ≥ 2q/σ − 2/(q(q−1))`; `(ū−h)/(q−h) ≤ φ_h ≤ ū/(h+1)` | bewiesen | C | §1 |
| `φ_{εq} → 0` für jedes `ε` ⇔ `ū = o(q)` | bewiesen | C | §1 |
| Satz S: `σ(1 + s/g + 2/(q(q−1))) ≥ 2q` für `T`, die unter einer flächenfreien typtreuen Gruppe der Ordnung `g` invariant sind | bewiesen | C | §2 |
| Quotienten `c = 2`: `σ ≥ q(q−1)`; `c = 3`: `σ(σ+1) ≥ 2q` | bewiesen (`c = 2` mit Brouwer–Schrijver bzw. Jamison) | C | §2.2 |
| Quotienten `c = 3, 4`, `q ≤ 9`: kleinste gefundene `σ`, `φ_h`-Profil | CP-SAT, nachgezählt `q ≤ 8` | Messung | §4 |
| `q = 5`, lineare Hülle: Überdeckung mit `s = 300` (`c = 3`, `\|C\| = 37`) | nachgezählt in der vollen Hülle | Messung | §4 |
| Lemma V: `H_t + H_{t′} ≤ s + K_{t,t′}`; `φ_h ≤ 1/(2 − p̄_h)`; ohne Partner bei Schwelle `εq`: `σ ≥ 4/(1+2ε) − o(1)` | bewiesen; zugesichert an `q = 4, 5` | C + Messung | §5 |
| Doppelzählung über die 3-Flachs durch eine schwere Fläche gibt nur Faktor 1 (exakte Dreiecke erfüllen sie mit Gleichheit) | bewiesen (Rechnung) | C | §5 |
| Vermutung P in der Form von Dreieck §5 (4-Flach, partnerlos ⇒ `Ω(εq·δ)` leicht) | **falsch**: Transversale plus Teilfläche | C | §5 |
| Exklusivitätsschranke: `φ_h ≤ Σhv/(Σhv + ½Σa)`; im Fenster `Σa ≤ (4(C−2)/3 + o(1))·Σhv` | bewiesen | C | §5 |
| (P1) Vielfachheit `M = o(q)` und (P2) Partneranteil `p̄^{nb} ≤ 1 − δ` ⇒ `φ_{εq} ≤ M/((n−2)(1−p̄) + M) → 0` | Implikation bewiesen; (P1), (P2) offen | C / Vermutung | §5 |

## 1. Die Frage ist Z-T selbst

Bezeichnungen wie in Schubfach 2 §0 und Dreieck §6:
- `n = q + 1`, `b = q^{q−1}`, `L ⊆ [q]^n` ist eine lateinische Hülle.
- `T ⊆ L` trifft jede 2-Fläche, `|T| = b + s`, `σ = s·q²/b`.
- `E = Σ_F (u_F − 1) = C(n,2)·s` ist der Flächenüberschuss, `Π = Σ_F u_F(u_F − 1)`.
- `φ_h = Σ_{u_F > h}(u_F − 1)/E` und `ū = Π/E`.

**Lemma U (C).** Für jede Überdeckung gilt:
- (a) `(q−1)·Π = (q+1)·h_L + W` mit `h_L = (q−1)b − s` und `W ≥ 0`;
- (b) `ū ≥ 2q/σ − 2/(q(q−1))`;
- (c) `(ū − h)/(q − h) ≤ φ_h ≤ ū/(h+1)` für ganzzahliges `1 ≤ h < q` (für reelles `h` ist im rechten Nenner `⌊h⌋ + 1` zu setzen); vorausgesetzt ist `s > 0`, was aus der Lochbilanz folgt. *(Korrektur nach Gegenlese, Nachtrag 44.)*

*Beweis.*
- (a) Ein geordnetes Paar `(x, y)` verschiedener Punkte von `T` in einer Fläche vom Typ `{j, j′}` und eine Spitze `m ∉ {j, j′}` bestimmen genau ein `p ∈ L` mit `x ∈ F_{mj}(p)`, `y ∈ F_{mj′}(p)`.
  - `p` stimmt außerhalb `{m, j}` mit `x` und außerhalb `{m, j′}` mit `y` überein, und `p_m` ist durch `p ∈ L` festgelegt.
  - Das sind `(q−1)·Π` Versuche. Jeder trifft ein Paar `(p, m)`.
  - Nach Nr. 120 trifft jedes Paar `(p, m)` mit einem Loch `p` mindestens ein Versuch. `W` zählt die übrigen: Versuche auf `p ∈ T` und Mehrfachtreffer.
- (b) Aus (a) folgt `Π ≥ (q+1)((q−1)b − s)/(q−1)`. Teilen durch `E = q(q+1)s/2` gibt `ū ≥ 2b/(qs) − 2/(q(q−1))`, und `2b/(qs) = 2q/σ`.
- (c) Untere Schranke: Für `u_F ≤ h` ist `u_F(u_F−1) ≤ h(u_F−1)`, sonst `≤ q(u_F−1)`. Also `ū ≤ h(1 − φ_h) + qφ_h`. Obere Schranke: `ū ≥ (h+1)·φ_h`. □

**Folgerungen.**
- (a) ist die Bilanz hinter Nr. 121. Mit `Π ≤ q·E` gibt sie genau Nr. 121. Satz K′ (a) ist (c) zusammen mit (b).
- Aus (c): `φ_{εq} → 0` für jedes feste `ε` genau dann, wenn `ū = o(q)`.
  - „⇐“: `φ_{εq} ≤ ū/(εq)`.
  - „⇒“: `ū ≤ εq + qφ_{εq}`.
- **Im Fenster.** Aus `σ ≤ C` folgt `ū ≥ 2q/C − o(1)`. Mit `h = ⌊q/(2C)⌋` gibt (c) `φ_h ≥ (2/C − 1/(2C))/(1 − 1/(2C)) − o(1) = 3/(2C−1) − o(1)`. Das verschärft die Umkehrung aus Nachtrag 42 (`1/C`) leicht.
- **Zeuge = Gegenbeispiel.**
  - Ein Zeuge im Sinn des Auftrags liegt im Fenster, ist also ein Gegenbeispiel zu Z-T.
  - Umgekehrt ist jedes Gegenbeispiel `T` (eine Folge mit `σ(T) ≤ C`) nach dieser Folgerung ein Zeuge.
  - Gilt Z-T, so ist das Fenster für große `q` leer und die Aussage „`φ_{εq} → 0` gleichmäßig im Fenster“ leer erfüllt. Beide Formulierungen sind also gleich schwer.
- **Was die Konzentrationsform dennoch leistet.** Sie sagt, wie ein Gegenbeispiel aussehen muss:
  - (K1) Die mittlere Flächengröße ist `≥ 2q/C`.
  - (K2) Mindestens der Anteil `3/(2C−1)` des Flächenüberschusses liegt auf Flächen mit `u_F > q/(2C)`.
  - (K3) `W ≤ (σ/2 − 1 + o(1))·(q+1)(q−1)b`, gemessen an der Zahl `(q+1)h_L ≈ (q+1)(q−1)b` der Paare (Loch, Spitze). Bei `σ = 3` ist höchstens ein Drittel der Versuche verschwendet.
  - (K4) Wenig Symmetrie (Satz S).
- **Ein Beweis von Z-T über diese Linie** muss eine Ungleichung zeigen, die für **alle** Überdeckungen gilt und `ū` gegen `σ` drückt, zum Beispiel `ū ≤ o(q) + O(q/σ²)`. Eine Aussage nur über das Fenster ist dasselbe wie Z-T.

## 2. Satz S: Symmetrie verbietet schwere Flächen

**Satz S (C).** Sei `Γ` eine Gruppe von Permutationen von `L` mit drei Eigenschaften:
- `Γ` bildet jede 2-Fläche auf eine 2-Fläche desselben Typs ab;
- `ΓT = T`;
- kein `γ ≠ 1` fixiert eine 2-Fläche.

Mit `g = |Γ|` gilt dann `u_F ≤ 1 + s/g` für jede Fläche, `ū ≤ 1 + s/g` und

`σ·(1 + s/g + 2/(q(q−1))) ≥ 2q`.

*Beweis.*
- Die Bahn `ΓF` besteht aus `g` verschiedenen Flächen desselben Typs, alle mit `u = u_F`, denn `|T ∩ γF| = |γ(T ∩ F)|`. Also gilt `s = Σ_{Typ}(u − 1) ≥ g·(u_F − 1)`.
- Daraus `Π ≤ (1 + s/g)·E`, also `ū ≤ 1 + s/g`.
- Lemma U (b) gibt `1 + s/g ≥ 2q/σ − 2/(q(q−1))`; multipliziert mit `σ` folgt die Ungleichung. □

**Folgerung S1 (Fenster).**
- Aus `σ ≤ C` folgt `s/g ≥ 2q/C − 1 − o(1)`.
- Mit `s = σb/q²` gilt dann `g ≤ σ²·b/(q²(2q − σ − o(1))) ≤ (C²/2 + o(1))·b/q³`. *(Korrektur nach Gegenlese, Nachtrag 44.)*
- Ein Gegenbeispiel zu Z-T ist also unter keiner flächenfreien Gruppe von mehr als etwa `C²b/(2q³)` Elementen invariant.

### 2.1 Translationen der linearen Hülle

- In `L = {y ∈ F_q^n : Σy = 0}` ist jede Translation `y ↦ y + γ` mit `γ ∈ L` typtreu.
- Sie fixiert eine Fläche vom Typ `{i, j}` genau dann, wenn `γ ∈ F_q(e_i − e_j)`.
- Eine Untergruppe `Γ ≤ L`, die kein `t(e_i − e_j)` mit `t ≠ 0` enthält, wirkt also frei auf den Flächen.

### 2.2 Quotientenmodelle

Seien `v_1, …, v_n ∈ F_q^c` paarweise verschieden und affin aufspannend, `ψ(y) = Σ y_i v_i`, `C ⊆ F_q^c` und `T = {y ∈ L : ψ(y) ∈ C}`. Nach Lemma Q (Fable §1 für `c = 2`; Kugel §1, Nr. 171, für `c ≥ 2`) gilt:
- `T` ist genau dann eine Überdeckung, wenn `C` jede Gerade trifft, deren Richtung in `D(P) = {⟨v_i − v_j⟩}` liegt.
- `s = q^{n−1−c}·m` mit `m = |C| − q^{c−1}`, also `σ = m·q^{3−c}`.
- `Γ = L ∩ ker ψ` hat `g = q^{n−1−c}` Elemente und enthält kein `t(e_i − e_j)` mit `t ≠ 0`, denn `ψ(t(e_i − e_j)) = t(v_i − v_j) ≠ 0`. Also ist `s/g = m`.

**Folgerung S2 (C).**
- **`c = 3`.**
  - Satz S gibt `m(1 + m + 2/(q(q−1))) ≥ 2q`, also `σ(σ + 1) ≥ 2q − 1` für `q ≥ 3`, `σ = m`; da `m(m+1)` gerade ist, sogar `σ(σ + 1) ≥ 2q`. *(Korrektur nach Gegenlese, Nachtrag 44.)*
  - Kein Quotientenmodell mit `c = 3` liegt im Fenster.
  - Die Rechnung zeigt den Mechanismus: Jede Fläche hat `u ≤ m + 1 = σ + 1`, also ist `ū = O(σ)`. Lemma U verlangt aber `ū ≥ 2q/σ`.
- **`c = 2`.**
  - Für jede Richtung `δ ⊆ F_q²` nimmt die Linearform mit Kern `δ` auf den `q + 1` Punkten `v_i` höchstens `q` Werte an. Zwei Punkte haben dann eine Differenz in `δ`.
  - Also ist `D(P)` die Menge aller `q + 1` Richtungen, und `C` muss jede Gerade von `AG(2, q)` treffen.
  - Nach Jamison (1977) und Brouwer–Schrijver (1978) hat eine solche Menge mindestens `2q − 1` Punkte. Also `m ≥ q − 1`, `s ≥ (q−1)b/q`, `σ ≥ q(q−1)`.
  - Das ist das große Regime, nicht das Fenster.
- **`c = 4`.** Satz S gibt nur `σ(1 + σq) ≥ 2q − o(1)`, also `σ ≥ √2 − o(1)`. Kein Ausschluss.
- **`c ≥ 4` allgemein.**
  - Im Fenster ist `m = σ·q^{c−3}`.
  - Schwere Flächen sind Geraden mit `≥ εq` Punkten von `C` in Richtungen aus `D(P)`.
  - Lemma U verlangt im Mittel über die `C(n,2)` Paare `Σ_{ℓ ∥ v_i − v_j} u_ℓ(u_ℓ−1) ≥ (2q/σ − o(1))·m`.

**Prüfung.** [`hebe.py`](../../scripts/fernziel/konzentration/hebe.py) zählt jedes gefundene Modell in der vollen Hülle nach. Dabei sichert es zu: jede Fläche getroffen, Überschuss je Typ gleich `s`, Satz K′ (a) für jedes `h`, Lemma U (b) und `u_max − 1 ≤ s/g`.

## 3. Was ein Zeuge braucht, und wo er zu suchen wäre

Zusammengefasst (alles C, aus §1 und §2): Ein `T` mit `σ ≤ C` hat
- `ū ≥ 2q/C − o(1)`;
- mindestens `3/(2C−1) − o(1)` seines Flächenüberschusses auf Flächen mit `u_F > q/(2C)`;
- `Σ_{u_F > q/(2C)} u_F ≥ (3/(2C−1))·(q+1)q·s/2 ≥ (9/(2(2C−1)))·b·(1 + o(1))` Inzidenzen (Punkt, schwere Fläche), wegen `σ ≥ 3 − o(1)` (Schubfach 2, Satz 2). Ein fester Anteil der Punkte von `T` liegt also auf schweren Flächen.
- keine flächenfreie Symmetriegruppe mit mehr als `(C²/2 + o(1))·b/q³` Elementen;
- nach Dreieck §6: schwere Flächen in Bündeln, und in jedem der `q − 1` 3-Flachs durch eine schwere Fläche mit `u` Punkten mindestens `u − 1` Überschuss je Typ.

**Kleinste offene algebraische Klasse: Quotienten mit `c = 4`.**
- `g = q^{q−4} = b/q³` liegt genau an der Grenze aus Folgerung S1, bis auf den Faktor `C²/2`.
- Gesucht ist `C ⊆ AG(4, q)` mit `|C| = q³ + σq` (`σ` beschränkt), das jede Gerade mit Richtung in `D(P)` trifft.
- In jeder Richtung `d ∈ D(P)` haben dann fast alle Geraden genau einen Punkt von `C`. Der Überschuss `σq` muss auf `O(σ)` Geraden mit `Θ(q/σ)` Punkten liegen.
- `D(P)` trifft jede Ebene von `PG(3, q)` (Schubfach wie bei `c = 2`) und spannt `PG(3, q)` auf.
- Ein naheliegender Versuch scheitert: `C` = Graph einer quadratischen Form `w = Q(x)`, `x ∈ F_q³`, Richtung `(a′, δ)`.
  - In nicht isotropen Richtungen (`Q(a′) ≠ 0`) ist die Schnittgleichung quadratisch in `t`; für ungerades `q` verfehlen etwa die Hälfte der Geraden `C`.
  - In isotropen Richtungen (`Q(a′) = 0`) ist sie linear. Die Geraden mit `B(x, a′) = δ` sind voll oder leer, `q` volle und `q² − q` leere je Richtung. Also `m ≥ q² − q`.
  - Ein Punkt trifft je Richtung nur eine Gerade, deshalb lässt sich das nicht billiger reparieren.
- Allgemein gilt in jeder Richtung `#(leere Geraden von C₀) = Σ_{u≥2}(u−1)` für `|C₀| = q³`: Schwere Geraden einer Grundmenge kosten genauso viele Reparaturpunkte.
- Ob es `C` mit `m = O(q)` gibt, weiß ich nicht. Die Messung (§4) findet für `q = 4, 5` keines mit kleinem `σ`; bei `q = 4` ist `c = 4` schon das volle Problem.

## 4. Messungen

[`quot.py`](../../scripts/fernziel/konzentration/quot.py) minimiert `|C|` mit CP-SAT. Eingaben: `q`, `c`, die Punktwahl `P` (`kubik`: `v_t = (t, t², …, t^c)` und `v_∞ = e_c`; `zufall:S`: Saat `S`), 300 s, 4 Threads, Saat 1. Lauf `KONZ-LAUF1` ([`lauf1.sh`](../../scripts/fernziel/konzentration/lauf1.sh)): die ersten 14 Zeilen. Lauf `KONZ-LAUF2` ([`lauf2.sh`](../../scripts/fernziel/konzentration/lauf2.sh)): `q = 7`, `c = 4`, `zufall:1` (300 s), und das volle Problem `q = 5` ([`voll.py`](../../scripts/fernziel/konzentration/voll.py), `c = n − 1`, `P` = Einheit, 900 s, Startlösung `s = 300`).

| Rohausgabe | `q` | `c` | `P` | `\|D(P)\|` | Status / CP-SAT-Schranke `\|C\|` | `m` | `σ` | `ū` | `2q/σ` | `φ_2` | `φ_{⌈q/3⌉}` |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `quot_q3_c3_kubik.txt` | 3 | 3 | kubik | 6 | OPTIMAL / Schranke 13 | 4 | 4,00 | 2,67 | 1,50 | 0,67 | 1,00 |
| `quot_q4_c3_kubik.txt` | 4 | 3 | kubik | 7 | OPTIMAL / Schranke 22 | 6 | 6,00 | 3,00 | 1,33 | 1,00 | 1,00 |
| `quot_q4_c3_zufall1.txt` | 4 | 3 | zufall:1 | 8 | OPTIMAL / Schranke 22 | 6 | 6,00 | 3,00 | 1,33 | 1,00 | 1,00 |
| `quot_q5_c3_kubik.txt` | 5 | 3 | kubik | 14 | FEASIBLE / Schranke 27 | 12 | 12,00 | 2,98 | 0,83 | 0,64 | 0,64 |
| `quot_q5_c3_zufall1.txt` | 5 | 3 | zufall:1 | 11 | FEASIBLE / Schranke 28 | 12 | 12,00 | 2,84 | 0,83 | 0,64 | 0,64 |
| `quot_q7_c3_kubik.txt` | 7 | 3 | kubik | 25 | FEASIBLE / Schranke 37 | 37 | 37,00 | 2,83 | 0,38 | 0,50 | 0,20 |
| `quot_q7_c3_zufall1.txt` | 7 | 3 | zufall:1 | 20 | FEASIBLE / Schranke 38 | 24 | 24,00 | 3,12 | 0,58 | 0,70 | 0,21 |
| `quot_q8_c3_zufall1.txt` | 8 | 3 | zufall:1 | 26 | FEASIBLE / Schranke 44 | 28 | 28,00 | 3,50 | 0,57 | 1,00 | 0,25 |
| `quot_q9_c3_zufall1.txt` | 9 | 3 | zufall:1 | 37 | FEASIBLE / Schranke 52 | 70 | 70,00 | 3,03 | 0,26 | 0,59 | 0,19 |
| `quot_q4_c4_kubik.txt` | 4 | 4 | kubik | 10 | FEASIBLE / Schranke 64 | 24 | 6,00 | 3,00 | 1,33 | 1,00 | 1,00 |
| `quot_q4_c4_zufall1.txt` | 4 | 4 | zufall:1 | 10 | FEASIBLE / Schranke 65 | 24 | 6,00 | 3,00 | 1,33 | 1,00 | 1,00 |
| `quot_q5_c4_kubik.txt` | 5 | 4 | kubik | 15 | FEASIBLE / Schranke 103 | 60 | 12,00 | 2,98 | 0,83 | 0,64 | 0,64 |
| `quot_q5_c4_zufall1.txt` | 5 | 4 | zufall:1 | 15 | FEASIBLE / Schranke 107 | 60 | 12,00 | 2,80 | 0,83 | 0,53 | 0,53 |
| `quot_q7_c4_kubik.txt` | 7 | 4 | kubik | 28 | FEASIBLE / Schranke 227 | 274 | 39,14 | 2,83 | 0,36 | 0,53 | 0,17 |
| `quot_q7_c4_zufall1.txt` | 7 | 4 | zufall:1 | 27 | FEASIBLE / Schranke 234 | 276 | 39,43 | 2,98 | 0,36 | 0,56 | 0,21 |
| `voll_q5.txt` | 5 | 5 | einheit | 15 | FEASIBLE / Schranke 503 | 300 | 12,00 | 2,98 | 0,83 | 0,64 | 0,64 |

- `m = |C| − q^{c−1}`, `σ = q^{3−c}·m = s·q²/b`. „Schranke“ ist die untere Schranke von CP-SAT für `|C|`. Bei `FEASIBLE` ist sie für `q ≥ 5` trivial (`< q^{c−1}` oder knapp darüber), die Werte sind dann nur obere Schranken für das Minimum der Klasse.
- `ū` und `φ_h` sind gewichtet wie in der vollen Hülle. Jede Gerade steht für `q^{n−1−c}` Flächen, jedes Paar `{i, j}` für einen Typ.
- [`hebe.py`](../../scripts/fernziel/konzentration/hebe.py) hat alle Zeilen mit `q ≤ 8` in der vollen Hülle nachgezählt (`roh/hebe_*.txt`): jede Fläche getroffen, `s` wie angegeben, Lemma U, Satz S und Satz K′ zugesichert. [`bilanz.py`](../../scripts/fernziel/konzentration/bilanz.py) hat Lemma V für alle Schwellen und alle geordneten Typenpaare an `q = 4, 5` zugesichert (`roh/bilanz_*.txt`).
- `q = 4`: `c = 3` und `c = 4` (bei `q = 4` das volle Problem) geben beide `s = 24`, den Wert aus Stufe 4 §6.2. Alle Flächen mit Überschuss haben `u = 3`.
- `q = 5`: `c = 3`, `c = 4` und das volle Problem (900 s mit Startlösung) geben alle `s = 300`. Die CP-SAT-Schranke `|T| ≥ 503` ist wertlos (`b = 625`).
- `c = 3` (Klasse nach Folgerung S2 nicht im Fenster): `σ` wächst etwa linear in `q` (`6, 12, 24, 28` für `q = 4, 5, 7, 8`), weit über `√(2q)`. Die Werte für `q = 7` (kubik) und `q = 9` sind schwache Suchergebnisse.
- In allen Modellen ist `ū ≈ 3` und weit über `2q/σ`. Der Abstand ist die Verschwendung `W` aus Lemma U (a).
- `φ_{⌈q/3⌉}` fällt von 1 (`q = 4`) auf etwa 0,2 (`q = 7, 8, 9`). Das passt zu `φ_{εq} → 0`, belegt aber nichts: Die Modelle liegen nicht im Fenster, und `CP-SAT` sucht nicht nach Konzentration.


**Was kleine `q` aussagen.**
- Die Profile zeigen starke Konzentration: Bei `q = 4` liegt der ganze Überschuss auf Flächen mit `u = 3`.
- Das ist kein Hinweis auf ein Gegenbeispiel. Bei `q ≤ 9` ist jede Fläche mit `u ≥ 3` schon „schwer“ im Sinn von `u > εq` für `ε ≥ 1/3`.
- Satz K′ ist bei so kleinem `q` schwächer als Satz 2 (Stufe 3), siehe die Spalte „K′“ in `hebe.py`.
- Für `c = 3` wächst `σ` mit `q`, wie Folgerung S2 verlangt. Die Werte liegen deutlich über der Schranke `√(2q) − 1`.
- Für die Konzentrationsfrage zählt das Verhalten bei `q → ∞` mit festem `ε`. Dazu sagen Rechnungen bei `q ≤ 9` nichts.

## 5. Versuchte Beweiswege und woran sie scheitern

**Doppelzählung über die 3-Flachs durch eine schwere Fläche (Nr. 183).**
- Ausgangslage: Eine Fläche `F` vom Typ `{i, j}` mit `u` Punkten liegt in den `q − 1` 3-Flachs `G_l(F)`. Jedes hat `e_{G_l} ≥ u − 1`, je Typ `{i, l}` und `{j, l}`.
- Das erzwingt `2(q−1)(u−1)` Überschuss in Nachbartypen, auf disjunkten Punktmengen.
- Summiert man naiv über alle schweren Flächen, so lautet die Bilanz `Σ_G Σ_{F⊆G schwer}(u_F−1) = (q−1)·φ·E ≤ Σ_G 3e_G = (q−1)·E`, also nur `φ ≤ 1`.
- Ordnet man den erzwungenen Überschuss den Typen zu, wird daraus Lemma V (unten): Partnerlose schwere Flächen erzwingen leichten Überschuss mit Faktor 1.
- Ein exaktes Dreieck (Satz D3) erfüllt die Bilanz mit Gleichheit und `p̄^{nb} = 1`. Der in `G_l` erzwungene Überschuss ist dort der Überschuss der beiden Partnerflächen, also wieder schwer.
- Auf drei Koordinaten ist Faktor 1 scharf: Im Kreuz (volle Zeile und volle Symbolklasse, Schubfach 2, Satz 1, Schritt 7) trägt die Spaltenrichtung genau `e_G = q − 1` leichten Überschuss, so viel wie die volle Zeile, ohne eigenen Partner. Ein Faktor, der mit `q` wächst, braucht mindestens vier Koordinaten (Vermutung P im 4-Flach, offen) oder ein globales Argument.

**Was die Doppelzählung genau gibt: Lemma V (Partnerbilanz, C).**

Seien `t ≠ t′` zwei Typen und `U = t ∪ t′` (`|U| = 3` oder `4`). Mit Schwelle `h` sei:
- `H_t = Σ_{F vom Typ t, u_F > h}(u_F − 1)` und `Λ_t = s − H_t`;
- `K_{t,t′}` die Summe der `u_F − 1` über die schweren Flächen `F` vom Typ `t`, deren Flach vom Typ `U` eine schwere Fläche vom Typ `t′` enthält.

Dann gilt:
- (a) `Λ_{t′} ≥ H_t − K_{t,t′}`, also `H_t + H_{t′} ≤ s + K_{t,t′}`.
- (b) `φ_h ≤ 1/(2 − p̄_h)`. Dabei ist `p̄_h = Σ_{(t,t′)} K_{t,t′} / ((C(n,2) − 1)·Σ_t H_t)` der mittlere Partneranteil; das ist der mit `u_F − 1` gewichtete Anteil der anderen Typen, die im gemeinsamen Flach durch `F` schwer sind. Dieselbe Schranke gilt mit `p̄_h^{nb}`, wenn man nur die `2(n−2)` Nachbartypen (gemeinsame Koordinate, 3-Flachs) zählt.
- (c) Für jedes `ε > 0` gilt `σ ≥ 2(2 − p̄_{εq})/(1 + ε(2 − p̄_{εq})) − o(1)`.

*Beweis.*
- (a) Die Flachs vom Typ `U` zerlegen die Flächen vom Typ `t` und die vom Typ `t′`. In jedem solchen Flach `G` ist der Überschuss beider Typen derselbe, nämlich `e_G`.
  - Hat `t′` in `G` keine schwere Fläche, so ist der ganze `t′`-Überschuss in `G` leicht. Dann gilt `Λ_{t′}(G) = e_G ≥ H_t(G)`.
  - Sonst ist `H_t(G)` in `K_{t,t′}` gezählt.
  - Summe über `G`.
- (b) Summiere (a) über alle geordneten Paare verschiedener Typen. Mit `N = C(n,2)` gilt `2(N−1)·Σ_t H_t ≤ N(N−1)s + Σ K`. Teilen durch `2(N−1)·N·s` gibt `φ ≤ 1/2 + p̄φ/2`. Für die Nachbarversion summiert man nur über Paare mit gemeinsamer Koordinate; das Argument ist dasselbe, weil der Liniengraph von `K_n` regulär ist.
- (c) Lemma U (b), (c) mit `h = εq`. □

**Einordnung.**
- Lemma V ist die genaue Form der Doppelzählung über 3- und 4-Flachs. Eine schwere Fläche ohne Partner im gemeinsamen Flach kostet dort genauso viel leichten Überschuss, wie sie selbst trägt: Faktor 1.
- Vermutung P verlangt an derselben Stelle den Faktor `Ω(εq)`. Mit Faktor 1 erhält man nur `φ_h ≤ 1/2` ohne Partner und `σ ≥ 4/(1 + 2ε) − o(1)` für Überdeckungen, deren Flächen mit `u_F > εq` nie Partner haben.
- Im Fenster mit `σ < 4` braucht `T` daher `p̄_{εq} ≥ 2 − σ/2 − O(ε)`.
- Partner sind selten, solange schwere Flächen nicht gebündelt liegen. Ein 3-Flach-Typ hat `b/q` Flachs, ein Typ höchstens `s/h = σb/(εq³)` schwere Flächen, also im Mittel `σ/(εq²)` je Flach. `p̄ > 0` verlangt also, dass schwere Flächen verschiedener Typen gezielt in gemeinsame Flachs gelegt werden. Genau das tun die exakten Designs D3, D4 (`p̄^{nb} = 1` im 3-Flach).
- Für `σ ≥ 4` sagt Lemma V nichts.
- Geprüft an den gemessenen `T` mit `q = 4, 5` für alle Schwellen und alle geordneten Typenpaare ([`bilanz.py`](../../scripts/fernziel/konzentration/bilanz.py)).

**Verschwendung im 3-Flach (Beobachtung, C).**
- Die `u(u−1)` Versuche einer Fläche `F` mit Spitze `l` treffen im lateinischen Quadrat `G_l(F)` die Zellen `R × K`, ohne die Zellen von `F`. Dabei sind `R` und `K` die Zeilen und Spalten der Punkte von `F ∩ T`.
- Liegt eine schwere Partnerzeile durch einen Punkt von `F` mit weiteren Punkten in Spalten aus `K`, so sind das verschwendete Versuche (`W` in Lemma U).
- Ohne Verschwendung muss sie ihre `u − 1` weiteren Punkte in den `q − u` Spalten außerhalb `K` unterbringen. Das gibt `u ≤ (q+1)/2`, genau die Schranke `w ≤ (q−1)/2` aus Lemma D2.
- D2 ist also die Verschwendungsfreiheit im 3-Flach. Eine robuste Form der Partnerbedingung (Vermutung P) wäre die entsprechende Aussage für 4- und 5-Flachs: Ein fehlender Partner kostet leichten Überschuss oder Verschwendung. Ich habe sie nicht bewiesen.

**Lokale Schranken auf festem `r`.**
- `ū(T)` ist das mit `e_G` gewichtete Mittel der `ū_G` über die `r`-Flach-Schnitte, denn jede Fläche liegt in gleich vielen `r`-Flachs.
- Eine Schranke `ū_G ≤ κ_r·q` für alle Schnitte gäbe `σ ≥ 2/κ_r − o(1)`.
- Für große `e_G` gibt es keine solche Schranke unter `q` (der volle Schnitt hat `ū_G = q`); dort muss man wie in Satz 1 der Schubfach-Arbeit (Schritt 4) mit der Verschwendung `W` rechnen.
- Auch für kleine `e_G` ist `κ_r ≥ 2/(r−1) − o(1)`. Ein Satz-M-Schnitt hat `r` volle Typen und sonst `u = 2`, also `ū_G = 2q/(r−1) + 2(r−3)/(r−1)`.
- Für `r = 3` und `e_G ≤ q` gibt Satz 1 (Schritt 3) der Schubfach-Arbeit `ū_G ≤ (q + e_G + 3)/3`; das Kreuz hat `ū_G = (2q+2)/3`. Mit Schritt 4 zusammen ist das Satz 2 (`σ ≥ 3`).
- Feste `r` geben daher höchstens eine Konstante, wie Satz 4 der Schubfach-Arbeit für `ρ_r`. Ein Beweis von `ū = o(q)` braucht `r → ∞` oder ein globales Argument wie Satz S.

**Vermutung P im 4-Flach ist in der Form von Dreieck §5 falsch (C).**
- Die Form lautet: Hat eine Fläche `F` vom Typ `ij` mit `u_F ≥ εq` an `δ` Punkten keine schwere Komplementfläche, so trägt das 4-Flach mindestens `c·εq·δ` leichten Überschuss.
- **Gegenbeispiel.**
  - Sei `S₀` eine Transversale des 4-Flachs der linearen Hülle (MDS-Code, `4 ≤ q`), `F` eine Fläche vom Typ `12` und `S = S₀ ∪ F′` mit `F′ ⊆ F`, `|F′ ∪ (S₀ ∩ F)| = u₀`.
  - Zwei Punkte von `F` unterscheiden sich in den Koordinaten 1 und 2. Sie liegen also in keiner gemeinsamen Fläche eines anderen Typs.
  - Jeder hinzugefügte Punkt liegt in jedem der fünf anderen Typen auf einer Fläche mit genau einem Punkt von `S₀`, also mit `u = 2`.
  - Damit gilt `e = u₀ − 1`, die Typen `13, 14, 23, 24, 34` sind leicht mit je `u₀ − 1` Überschuss, und keine Komplementfläche (Typ `34`) ist schwer. Also `δ = u₀`.
  - Der leichte Überschuss ist `5(u₀ − 1) < c·εq·u₀` für `q > 5/(cε)`.
- **Was richtig bleibt.** Eine isolierte schwere Fläche kostet im `r`-Flach leichten Überschuss mit Faktor `C(r,2) − 1`, an der obersten Stufe also `≈ q²/2`. Billig sind schwere Flächen nur, wenn ihre Punkte in den anderen Typen auf Flächen mit `u = 1` liegen.
- **Exklusivitätsschranke (C).** Für `x ∈ T` sei:
  - `hv(x)` die Zahl der Typen, in denen die Fläche durch `x` schwer ist (`u > h`);
  - `a(x)` die Zahl der Typen, in denen sie leicht ist und `u ≥ 2` hat.
  - Wegen `E = Σ_x Σ_t (1 − 1/u_{F_t(x)})` gilt `H ≤ Σ_x hv(x)` und `Λ ≥ ½·Σ_x a(x)`. Also `φ_h ≤ Σ hv / (Σ hv + ½ Σ a)`.
  - Im Fenster (`φ_{q/(2C)} ≥ 3/(2C−1) − o(1)`) folgt `Σ_x a(x) ≤ (4(C−2)/3 + o(1))·Σ_x hv(x)`.
  - Das ist im Fenster ohnehin der Normalfall. Ein mittlerer Punkt von `T` liegt nur auf `≈ 2E/|T| ≈ σ` Flächen mit `u ≥ 2` und auf `C(n,2) ≈ q²/2` Flächen insgesamt. Exklusivität an schweren Punkten kostet also nichts Zusätzliches; das Gegenbeispiel oben ist teuer, weil es auf einer Transversale aufsetzt.

**Was genau fehlt (Formulierung, Vermutung).** Lemma V (a) wird für einen festen leichten Typ `t′ = il` mit jedem der `2(n−2)` benachbarten schweren Typen `t = ij` (bzw. `lj`) einzeln angewandt: `Λ_{il} ≥ H_{ij} − K_{ij,il}` für jedes `j`. Derselbe leichte Überschuss von `il` darf dabei für alle `j` zugleich herhalten. Das ist die Vielfachheit `M = n − 2`.
- **(P1) Vielfachheit.** Es gibt `M = M(q, ε) = o(q)` mit `Σ_{t ∼ t′}(H_t − K_{t,t′}) ≤ 2M·Λ_{t′}` für jeden Typ `t′` und jede Überdeckung, Schwelle `h = εq`. Die Summe läuft über die benachbarten Typen.
- **(P2) Partneranteil.** Es gibt `δ > 0` mit `p̄^{nb}_{εq} ≤ 1 − δ` für alle Überdeckungen und große `q`.
- Aus (P1) und (P2) folgt durch Summation über `t′`, wie im Beweis von Lemma V: `2(n−2)(1 − p̄^{nb})·ΣH ≤ 2M·(E − ΣH)`, also

  `φ_{εq} ≤ M / ((n−2)(1 − p̄^{nb}) + M) → 0`,

  und mit Satz K′ Z-T.
- Lemma V ist der Fall `M = n − 2`: Er gibt `φ ≤ 1/(2 − p̄^{nb})`.
- (P1) verlangt: Leichte Flächen eines Typs `il` stehen nicht in den 3-Flachs vieler verschiedener Typen `{i, j, l}` jeweils neben partnerlosen schweren Flächen. Das Gegenbeispiel zur alten Form von Vermutung P hat Vielfachheit 1.
- (P2) ist die robuste Form von „exakte Designs brechen bei fünf Koordinaten“ (Dreieck §3): Fast überall Partner im 3-Flach heißt fast überall Dreiecke oder Kreuze.
- Beide sind offen. Ich habe für keine eine Beweisidee, die über die Rechnungen in Dreieck §3 hinausgeht.

- Die exakten Designs D4 (`q = 2^h`) zeigen weiter: Im 4-Flach kann ein Schnitt eines `T` ganz aus schweren Flächen mit Partnern bestehen. Ein lokales Argument im 4-Flach kann nur Partnerlosigkeit und Exklusivität zusammen ausnutzen.

**Was ich als Nächstes versuchen würde.**
1. Quotienten `c = 4` theoretisch: Gibt es `C ⊆ AG(4, q)`, `|C| = q³ + O(q)`, das alle `D(P)`-Geraden trifft? Für `P` auf einer Normkurve hat `D(P)` eine algebraische Parametrisierung (`(1, e₁, e₁² − e₂, e₁³ − 2e₁e₂)`), und die Frage wird eine Frage über Polynome.
2. Satz S auf fast-invariante `T` verallgemeinern, etwa über Mittelung der Flächenbelegungen über eine Gruppe. Das gäbe eine Ungleichung für alle `T`.
3. Die Verschwendungsbilanz (Lemma U (a)) im 4-Flach ausschreiben: Kosten eines partnerlosen schweren Punkts als `W` oder leichter Überschuss.

## 6. Rechnungen

| Feld | `KONZ-LAUF1` | `KONZ-LAUF2` |
|---|---|---|
| Datum / Phase | 15.12.2026, 10:41–11:37 UTC; Fernziel R3/R4 `t = q`, Schubfach-Linie | 15.12.2026, 11:38–11:58 UTC |
| Zielzelle | keine CA-Zelle; Strukturfrage zu Überdeckungen `T` der obersten linearen Hülle `L ⊂ F_q^{q+1}`, Quotientenmodelle `c = 3, 4`, `q = 3…9` | volles Problem `q = 5` (`c = 5`, `P` = Einheit); `q = 7`, `c = 4`, `P = zufall:1` |
| Modus / Algorithmus | CP-SAT (OR-Tools 9.15.6755), `min \|C\|` unter „jede `D(P)`-Gerade getroffen“ | wie Lauf 1; volles Problem mit Startlösung `s = 300` aus Lauf 1 (`AddHint`) |
| Parameter, Saat | je Instanz 300 s, 4 Threads, `random_seed = 1`; `P ∈ {kubik, zufall:1}`; 14 Instanzen (Tabelle §4) | 900 s bzw. 300 s, 4 Threads, Saat 1 |
| Hardware | 4 Kerne Intel Xeon 2,1 GHz (Cloud-Container) | wie Lauf 1 |
| Zeitbudget / Laufzeit | 14 × 300 s, tatsächlich 56 min (drei Instanzen `OPTIMAL` vorzeitig) | 900 s + 300 s, tatsächlich 20 min |
| Durchsatz | nicht anwendbar (CP-SAT, keine Züge) | nicht anwendbar |
| Bestwert | `σ = 6` (`q = 4`, `s = 24`), `σ = 12` (`q = 5`, `s = 300`), `σ = 24` (`q = 7`), `σ = 28` (`q = 8`) | volles Problem `q = 5`: `s = 300` (keine Verbesserung); `q = 7`, `c = 4`: `σ = 39,43` |
| Belegart | Messung; `OPTIMAL` nur innerhalb der Klasse `c = 3` für `q = 3, 4`; sonst heuristisch, kein Minimum; nachgezählt für `q ≤ 8` | Messung, heuristisch; nachgezählt |

**Abweichungen.**
- Vor dem Start von Lauf 1 lief ein Probelauf (`quot.py` für `q = 4, 5`, `c = 3`, je 60 s, 4 Threads). Sein letzter Teil überlappte etwa eine Minute mit dem Anfang von Lauf 1 (`q = 3, 4`). Zwischen 10:44 und 10:50 liefen außerdem zwei kurze Proben der lokalen Suche (`ls_quot.py`, zusammen etwa 20 s CPU) und `hebe.py` neben Lauf 1. Betroffen sind höchstens die zeitbegrenzten Werte von `q = 4` und `q = 5` (`c = 3`, kubik). `q = 4` ist `OPTIMAL`, `q = 5` wurde mit `zufall:1` ohne Überlappung bestätigt (gleiches `m = 12`).
- Die lokale Suche [`ls_quot.py`](../../scripts/fernziel/konzentration/ls_quot.py) war schwächer als CP-SAT (`q = 5`, `c = 3`: `m = 16` gegen `12`). Sie wird nicht verwendet und ist nur zur Nachvollziehbarkeit abgelegt.
- `hebe.py` zählt bis `q = 8` nach (Aufzählung von `q^q` Punkten in Python); `q = 9` ist nicht nachgezählt.
- Budget: Erstlauf 56 min (Lauf 1) + 20 min (Lauf 2); Nachzählung etwa 3 min; keine Wiederholung; gesamt etwa 1 h 50 min Wandzeit mit Theorie (10:29–12:20).


## 7. Reproduktion

Umgebung: Python 3.13, OR-Tools 9.15 (CP-SAT). Alle Befehle aus `scripts/fernziel/konzentration/`.

```bash
bash lauf1.sh
```

```bash
bash lauf2.sh
```

CP-SAT mit 4 Threads und Zeitgrenze ist nicht bitgenau wiederholbar; die Läufe geben gleiche oder andere Lösungen ähnlicher Größe. Bitgenau wiederholbar sind die Prüfungen an den abgelegten Rohausgaben:

```bash
python3 hebe.py roh/quot_q5_c3_kubik.txt
```

```bash
python3 bilanz.py roh/quot_q5_c3_kubik.txt
```

```bash
python3 tabelle.py roh/quot_*.txt
```

```bash
python3 p_gegen.py 7 4
```

`hebe.py` gibt `unbedeckt=0` und `s = 300` aus und bricht mit `AssertionError` ab, wenn Überdeckung, Typüberschuss, K′ (a), Lemma U (b) oder `u_max − 1 ≤ s/g` verletzt sind. SHA-256 von `roh/quot_q5_c3_kubik.txt`: `42a6437b48cc35c4d6147e5866ff3f4bedd5e5292d1c634fcec713057b9b0383`. Alle Rohausgaben: [`roh/SHA256SUMS`](../../scripts/fernziel/konzentration/roh/SHA256SUMS) (`sha256sum -c SHA256SUMS` in `roh/`).
