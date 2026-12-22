Außerhalb der Stufen, ungeprüft, kein Status.

# Lemma Z, Kopplung: Defektidentität und die zwei verbleibenden Zweige

22.12.2026 · Claude Code (Fable) · Lesestand `main @ 6d3a005` · Theorieauftrag, keine Gegenlese, kein Lean. Einstieg: [`LEMMA_Z_MOONSHOT_2_FABLE.md`](LEMMA_Z_MOONSHOT_2_FABLE.md) (Nachtrag 186), [`LEMMA_Z_GLIED_ASTRA.md`](LEMMA_Z_GLIED_ASTRA.md) (Nachtrag 174), [Nr. 315](R3_TQ_ECKE_ASTRA.md). Prüfer: [`scripts/fernziel/lemma_z_kopplung/`](../../scripts/fernziel/lemma_z_kopplung/).

## Teil 1. Ergebnis und Urteil

**Lemma Z bleibt offen. Ziel (a) ist nur in einer Teilklasse erreicht, (b) und (c) nicht.** Die Vermutung `2V ≤ (q+1)Jd` ist weder bewiesen noch widerlegt, auch nicht bei `q = 3`.

Was neu ist:

1. Eine exakte Identität für den Überschuss `d` (Defektidentität). Sie ersetzt die Ungleichungen der Eckenzählung durch eine Gleichung mit drei Fehlertermen. Die Vermutung und der feste Abstand sind damit je eine Ungleichung zwischen diesen Termen.
2. Eine Ungleichung, die Astras Beweis in zwei getrennte Verlustquellen zerlegt: gestapelte Streuner und fette Würfel. Bleiben beide beschränkt, folgt ein fester Abstand `d/Q ≥ 4 + c`. Das Ergebnis des Stapelhöhen-Tests lässt sich direkt einsetzen (§3).
3. Ein fester Abstand in der Klasse mit `O(B)` überladenen und unbedeckten Punkten, insbesondere für `1 ≤ t_w ≤ 2`. Das schließt die Umgebung des Grenzprofils aus Satz 4 aus, nicht nur den Gleichheitsfall.

| Aussage | Belegart | Geltungsbereich |
|---|---|---|
| **(D) Defektidentität:** `(q³+q+6)·d/4 = (q−1)B + n₀ + (X−V) − Y` | hergeleitet; exakt nachgerechnet (10 Arrays, alle `2¹⁶` binären Mengen, 440 Zufallsmengen) | jede geradeneinfache Menge, auch nicht blockierend |
| **(D′)** dieselbe Identität mit mehrfach besetzten Geraden | hergeleitet; exakt nachgerechnet | jede Menge ohne doppelte Zeilen |
| **(FW)** `Σ_w (t_w−2)·μ_w = 2qY + W₁` und **(MU)** `2μ_w = τ_w + (q+4)t_w − (q+1)(q+2)` | hergeleitet; exakt nachgerechnet | geradeneinfach |
| **(K) Kopplungsungleichung:** `q²B²/9 ≤ 3G·(339qB + 228q·Φ₂ + 3Σσ²)` | hergeleitet aus Nachtrag 174 (dort C); nicht nachgerechnet | geradeneinfach, `q ≥ 1000`, `d/Q ≤ 4 + 10⁻⁴ − 100/q` |
| **K1:** `X − V + n₀ ≤ K·B` ⟹ `d/Q ≥ 4 + 9,9·10⁻⁸/(K+2,5) − 101/q` | Folgerung aus (K) | wie (K) |
| **K2:** Stapelhöhe `≤ τ` und `k_C ≤ κq` ⟹ `d/Q ≥ 4 + min{3,4·10⁻⁸; 7,1·10⁻⁶/√(κ+τ)} − 100/q` | Folgerung aus (K) | wie (K) |
| **K3:** `t_w ≤ 2` und Stapelhöhe `≤ τ` ⟹ `d/Q ≥ 4 + min{10⁻⁴; 7·10⁻⁴/√τ} − 100/q` | Folgerung aus (K) und (D) | wie (K) |
| **(RL)** `Σ_ℓ C(h_ℓ,2) ≤ 6,25·R + 18,75·Φ₂`: reiche Geraden gibt es nur mit fetten Würfeln | hergeleitet; die Zählung je Würfel nachgerechnet | geradeneinfach |
| `Σ_w C(t_w,3)` ist durch keine Identität gebunden (nur eine binomische Tautologie); dreiecksfreie fette Würfel existieren | hergeleitet; Beispiel | geradeneinfach |
| Vermutung `2V ≤ (q+1)Jd` ⟺ `Y ≤ X − V`; Teilungsgrenze 4 | hergeleitet (Äquivalenz); Überschlag (Grenze) | geradeneinfach |
| Vermutung bei `q = 3`: `n₀ ≤ 9(N − 33)` | offen: heuristische Suche ohne Gegenbeispiel, exaktes Programm ohne Befund (§6) | `q = 3` |

Notation wie in Nachtrag 186: `n = q+2`, `B = q^q`, `Q = B/q²`, `N = B+d`, `J = C(n,2)`, `R = Jd`. `S` geradeneinfach. Für `w ∉ S` ist `t_w` die Zahl besetzter Achsen, `n₀ = #{t_w = 0}`, `V = Σ(t_w−1)₊`, `X = Σ_F m_F(m_F−1)`, `e_F = m_F − 1`, `k_C = |S∩C| − q`, `G` und `Z` wie bei Astra. Neu:

- `Y = Σ_F e_F·(m_F − (q+1)/2)`, zerlegt in `Y = Y₊ − Y₋` nach Flächen über und unter der Hälfte.
- `Δ = n₀ + (X−V) − Y`, der **Defekt**.
- `μ_w = Σ_{F∋w} e_F` und `τ_w = Σ t_{w′}` über die äußeren Nachbarn von `w`.
- `Φ₂ = Σ_{C: k_C>q} (k_C/q)²`. Ein Würfel mit `k_C > q` heißt **fett**.
- `σ(F)`, die **Stapelhöhe** einer Fläche (§3).

### 1. Die Defektidentität

**Satz A.** Für jede geradeneinfache Menge `S ⊆ [q]^{q+2}` mit `B + d` Zeilen gilt

`(q³+q+6)·d/4 = (q−1)B + n₀ + (X−V) − Y`, mit `X − V = Σ_{t_w≥3} C(t_w−1, 2)`.

*Beweis.* Jede Zeile besetzt `n` Geraden mit je `q−1` Außenpunkten, also `Σ_{w∉S}(t_w−1) = (q²+q−1)(B+d) − q²B` und `V = (q−1)B + (q²+q−1)d + n₀`. In einer Fläche liegen die `m_F` Zeilen in verschiedenen Zeilen und Spalten, also `X = Σ_w C(t_w,2)`. Für jede Menge ist `Σ_F e_F = Jd`. Damit `X = Y + (q+1)Jd/2`, und `V = X − (X−V)` gibt die Behauptung, weil `(q+1)²(q+2)/4 − (q²+q−1) = (q³+q+6)/4`. ∎

Eine ungetroffene Fläche zählt in `Y` mit `(q+1)/2`. Die Identität braucht also keine Überdeckung.

**Folgerungen.**

- `d/Q − 4 = 4·(q²·Δ/B − q² − q − 6)/(q³+q+6)`. Ein fester Abstand ist genau `Δ ≥ c·qB`.
- **Die Vermutung `2V ≤ (q+1)Jd` ist gleichwertig zu `Y ≤ X − V`:** Flächen mit mehr als `(q+1)/2` Zeilen müssen durch überladene Ecken bezahlt werden.
- Satz 4 aus Nachtrag 186 ist der Fall `X − V = 0`: Dort erzwingt (F) `Y₊ = 0`.
- `G = (X−V) + n₀ + O(B)` nach Satz 2 aus Nachtrag 186, also `G − Y = (d/Q − 4)·qB/4 + O(B)`. Die Schranke `d/Q ≥ 4 − O(1/q)` aus Nr. 315 ist die Aussage `Y ≤ X − V + n₀ + O(B)`. Astras `G ≤ 1602·δqB` sagt zusätzlich `Y ≤ C·δqB`.

**Satz A′ (beliebige Mengen).** Sei `λ_ℓ` die Belegung einer Geraden, `Λ = Σ_ℓ (λ_ℓ−1)₊`, und seien `r_F`, `c_F` die Zahlen besetzter Geraden je Richtung in `F`. Mit `X̃ = Σ_F (r_F c_F − m_F)` und `Ỹ = X̃ − (q+1)Jd/2` gilt

`(q³+q+6)·d/4 = (q−1)B + n₀ + (X̃−V) − Ỹ − q·Λ`.

*Beweis.* Wie oben, mit `Σ_{w∉S} t_w = (q−1)nN − qΛ` und `X̃ = Σ_w C(t_w,2)`. ∎

Im Geradenprofil aus Nr. 315 §5 (zwei volle Geraden je Fläche) ist `Ỹ = −2(q−1)` je Fläche und `qΛ = q(q−1)` je voller Geraden. Liegt jede volle Gerade in `q+1` solchen Flächen, bleibt je Gerade der Defekt `q−1`. Das ist pro Überschuss noch weniger als beim Teilpermutationsprofil. Für Ziel (b) ist das nur die Buchführung, kein Gewinn.

### 2. Gewichtete Flächenbilanz

**Lemma (unbesetzte Gerade).** Für eine unbesetzte Gerade `ℓ` gilt `Σ_{F⊃ℓ} m_F = Σ_{w∈ℓ} t_w`.

*Beweis.* Eine Zeile in `F ⊃ ℓ` liegt auf genau einer Quergeraden durch einen Punkt von `ℓ` und besetzt dort eine Achse. ∎

Zusammen mit Astras Identität für besetzte Geraden, `Σ_{F⊃ℓ} e_F = Σ_{w∈ℓ∖S}(t_w−1)`, folgt durch Summation über die `n` Geraden durch einen Außenpunkt `w`:

**(MU)** `2μ_w = τ_w + (q+4)·t_w − (q+1)(q+2)`.

**Satz B.** Multipliziert man (F) aus Nachtrag 186 mit `e_F` und summiert, so entsteht

**(FW)** `Σ_{w∉S} (t_w−2)·μ_w = 2q·Y + W₁`, `W₁ = Σ_C Σ_{F⊂C} e_F(k_C − e_F)`.

`W₁` ist die Größe aus Satz 3 in Nachtrag 186 (parallele Flächenpaare im selben Würfel). Mit (MU) sind `Y` und `W₁` zusammen durch die Werte `t_w` und ihre Korrelation über Nachbarn bestimmt:

`4q·Y + 2W₁ = Σ_{w∼w′} (t_w−2)·t_{w′} + Σ_w (t_w−2)·((q+4)t_w − (q+1)(q+2))`.

Das ist die Kopplung der Würfel über (F), nach der Teil 2 von Nachtrag 186 fragt. Sie beweist die Vermutung nicht. Sie zeigt, woran ein Beweis hängt:

- Die Vermutung lautet `Σ_w (t_w−2)·μ_w ≤ q·Σ_{t_w≥3}(t_w−1)(t_w−2) + W₁`. Punktweise hinreichend wäre `μ_w ≤ q(t_w−1)` an überladenen Punkten. Das ist falsch: Im Code `{Σx = 0} ⊂ [3]⁵` ist `μ_w = 20`, `q(t_w−1) = 12`. Dort trägt `W₁` den Rest. Eine punktweise oder würfelweise Fassung genügt also nicht, erst die Summe.
- **Teilungsgrenze 4 (Überschlag).** Haben alle Mehrpunktflächen `e_F = (q−1)/2 + s` und ist `W₁ = 0`, so braucht jede nach (F) die Überladung `2qs`. Die Vermutung gilt in diesem Profil genau dann, wenn ein überladener Punkt im Mittel in höchstens `2q/e_F ≈ 4` Mehrpunktflächen liegt.
- Im Gleichheitsfall von Satz 4 liegt jeder Punkt mit `t_w = 2` im Mittel in genau `4 − 2/(q+1)` Mehrpunktflächen: in einer als Ecke, in genau zwei über eine besetzte Achse (Punkt 2 von Satz 4), im Mittel in `(q−1)/(q+1)` ohne Achse. Am `CA(33; 3, 5, 3)` nachgerechnet: `420/120 = 3,5`. Das Grenzprofil sitzt also knapp unter der Teilungsgrenze. Eine Zählung allein schließt eine Teilung über 4 nicht aus.
- Würfel mit drei Flächen über der Hälfte und `k_C = e_F` haben `s ≤ 1/2`, weil sich die drei Flächen in höchstens drei Zeilen überlappen. Für `s = 1/2` (gerades `q`, Mittelpunkt unbesetzt, drei Achsenpunkte) rechnet man `V = (q+1)R/2 − R/6`. Die Vermutung hält dort mit Abstand.

### 3. Die Kopplungsungleichung und die Schnittstelle zur Stapelhöhe

Voraussetzungen und Begriffe wie in [Nachtrag 174, §§2–4](LEMMA_Z_GLIED_ASTRA.md): `q ≥ 1000`, `d ≤ 5Q`, `δ = d/Q − 4 + 100/q ≤ 10⁻⁴`, gute Würfel, Marken `(I, C)` für alle drei Richtungspaare jedes guten Würfels, schwere Flächen (`e_F > 0,4q`), `h_ℓ` die Zahl schwerer Flächen durch eine besetzte Gerade. `D(F)` ist die Zahl guter Würfel durch die Fläche `F` und `U = Σ_F D(F)²`. Benutzt werden von dort (2), (4), (5), `B ≤ M ≤ 7B`, `Σ_schlecht k_C ≤ 1000·δqB` und die Zählung der Streuner. Alles dort hat Belegart C.

**Stapelhöhe.** Wähle je Fläche `F` mit `D(F) > 0` eine Zeile `p(F) ∈ F`. Für einen guten Würfel `C = F × l` tritt genau einer von drei Fällen ein:

- (b) `p(F)` liegt auf einer der beiden größten Querflächen von `C`. Diese ist schwer und enthält eine der beiden Geraden von `p(F)` in `F`.
- (a) Sonst, und `F` ist die größte Fläche ihrer Klasse in `C`.
- (c) Sonst. Dann liegt `p(F)` außerhalb der drei größten Flächen von `C`, ist dort also ein **Streuner**.

`σ(F)` ist die Zahl der Würfel im Fall (c). Das ist die Stapelhöhe aus Nachtrag 186, Teil 2, Punkt 1: die Zahl guter Würfel mit gemeinsamer Fläche, in denen dieselbe Zeile Streuner ist.

**Satz C (Kopplungsungleichung).**

**(K)** `q²B²/9 ≤ 3G·U` und `U ≤ 339·qB + 228·q·Φ₂ + 3·Σ_F σ(F)²`.

*Beweis.* Die erste Ungleichung ist Astras (2) mit `M ≥ B` und `k_C − qd/B ≥ q/3`. Schreibe `D = a + b + c` nach den drei Fällen, also `D² ≤ 3(a² + b² + c²)`.

- Fall (a) tritt je Marke höchstens einmal auf, also `Σ a ≤ M` und `Σ a² ≤ qM ≤ 7qB`.
- Fall (b): Verschiedene `l` geben verschiedene schwere Flächen durch die Gerade, also `b(F) ≤ h_ℓ + h_ℓ′` für die beiden Geraden von `p(F)` in `F`. Jede besetzte Gerade liegt in `q+1` Flächen, also `Σ_F b² ≤ 2(q+1)·Σ_ℓ h_ℓ²`. Es ist `Σ_ℓ h_ℓ ≤ 5R`, und nach (RL) unten `Σ_ℓ C(h_ℓ,2) ≤ 6,25R + 18,75Φ₂`. Mit `h² = h + 2C(h,2)` und `R ≤ 3B` folgt `Σ_F b² ≤ 106·qB + 76·q·Φ₂`.
- Fall (c): `c = σ`. ∎

**(RL) Reiche Geraden brauchen fette Würfel.** `Σ_ℓ C(h_ℓ,2) ≤ 6,25·R + 18,75·Φ₂`.

*Beweis.* Zwei schwere Flächen durch dieselbe besetzte Gerade spannen einen Würfel auf, in dem sie zu verschiedenen Klassen gehören. Das Flächenpaar bestimmt die Gerade. Ein Würfel hat je Klasse weniger als `k_C/(0,4q)` schwere Flächen, also höchstens `18,75·(k_C/q)²` solche Paare. Für `k_C ≤ q` ist das höchstens `18,75·k_C/q`, und `Σ_C k_C = qR/3`. ∎

(RL) ersetzt (R) aus Nachtrag 186. Dort stand `T = max t_w` auf der rechten Seite. Hier steht eine Größe, die nur Würfel mit mehr als `2q` Zeilen zählt.

**Folgerungen.** Es gelten `G ≤ 1602·δqB`, `Σ_F σ(F) ≤ 48 009·δqB` (Streunerzählung, drei Marken je Würfel) und `Φ₂ ≤ (max_C k_C/q)·1000·δB`.

- **K1 (wenige überladene und unbedeckte Punkte).** Aus `X − V + n₀ ≤ K·B` folgt `G ≤ (K + 2,5)B`. Mit den trivialen Schranken `σ ≤ q` und `k_C ≤ q²` gibt (K)
  `d/Q ≥ 4 + 9,9·10⁻⁸/(K + 2,5) − 101/q`.
  Insbesondere hat jedes geradeneinfache Array mit `1 ≤ t_w ≤ 2` für alle Außenpunkte `d/Q ≥ 4 + 3,9·10⁻⁸ − 101/q`. Der Gleichheitsfall von Satz 4 mit `n₀ = 0` und jede Störung davon mit `O(B)` überladenen oder unbedeckten Punkten sind für große `q` ausgeschlossen. Die Konstanten sind grob; über 4 liegt die Schranke erst ab `q ≈ 2,6·10⁹`.
- **K2 (beschränkte Stapel, keine fetten Würfel).** Aus `σ(F) ≤ τ` für alle Flächen und `k_C ≤ κq` für alle Würfel folgt
  `1 ≤ 43 254·δ·(339 + 228 000·κδ + 144 027·τδ)`, also `δ ≥ min{3,4·10⁻⁸; 7,1·10⁻⁶/√(κ+τ)}`.
  Mit `κ, τ ≤ q` ist das Astras `q^{−1/2}`. Mit `κ, τ = O(1)` ist es ein fester Abstand.
- **K3 (Klasse `t_w ≤ 2`).** Dort ist `X − V = 0`, nach Astras (6) also `h_ℓ ≤ 2` und `b ≤ 4`. Fette Würfel spielen keine Rolle. Nach (D) und Satz 4 ist `G ≤ n₀ + 2,5B ≤ δqB/4`. Aus `σ ≤ τ` folgt `4/27 ≤ δ·(105 + 144 027·τδ)`, also `δ ≥ min{10⁻⁴; 7·10⁻⁴/√τ}`.
- **Umkehrung.** Für `δ ≤ 3,4·10⁻⁸` gilt `228·q·Φ₂ + 3·Σσ² ≥ qB/(86 508·δ)`. Nahe 4 gibt es also Stapel mit `Σσ² ≥ c·qB/δ` oder fette Würfel mit `Φ₂ ≥ c·B/δ`. Gemessen an `Σσ ≤ 48 009·δqB` und `Σ_fett k_C/q ≤ 1000·δB` heißt das: Die typische Höhe eines Stapels oder die typische Größe `k_C/q` eines fetten Würfels ist mindestens `c/δ²`.
- **Produktform.** Mit den trivialen Schranken gibt (K) `(d/Q − 4 + 101/q)·(X − V + n₀ + 2,5B) ≥ 9,9·10⁻⁸·B`. Mit (D): Nahe 4 liegt `X − V + n₀` zwischen `c·B/δ` und `C·δqB`, und `Y₊` gleicht davon alles bis auf `δqB/4` aus.

**Einsetzen des Stapelhöhen-Tests.** Der Test fragt, in wie vielen Würfeln mit gemeinsamer Fläche eine Zeile Streuner sein kann, wenn diese Würfel das Grenzprofil tragen. Das ist `σ(F)` im exakten Profil.

- *Beschränkt (`σ ≤ k₀` für jedes `q`).* Dann ist in K3 `τ = k₀`, und die Klasse `t_w ≤ 2` hat `d/Q ≥ 4 + min{10⁻⁴; 7·10⁻⁴/√k₀} − 100/q`. Außerhalb dieser Klasse bleibt allein der Zweig der fetten Würfel (K2 mit `τ = k₀`). Offen bliebe dabei die Übertragung vom exakten Profil auf gute Würfel im Sinn von Nachtrag 174 (`W_C ≥ 1,499·qk_C`). Ein endlicher Test bei `q = 5, 7` belegt sie nicht.
- *Unbeschränkt.* Dann ist der Streunerzweig der Umkehrung lokal verträglich. Für ein Gegenmodell müssten die Stapel zusätzlich `n₀ ≥ c·B/δ` unbedeckte Punkte erzeugen (Produktform in der Klasse `t_w ≤ 2`). Ohne unbedeckte Punkte greift K1.

### 4. Fette Würfel und dritte Momente

Teil 2, Punkt 3 von Nachtrag 186 fragte nach einer exakten Identität für `Σ_w C(t_w,3)`. Es gibt keine, die mehr bindet als die Paarebene.

- `Σ_w C(t_w,3) = Σ_C T_C`, wobei `T_C` die Außenpunkte von `C` mit drei besetzten Würfelachsen zählt. Das sind die Dreiecke im dreiteiligen Graphen der drei Projektionen von `S∩C`, die nicht von einer Zeile kommen.
- Sei `n₀^C` die Zahl der Würfelpunkte ohne besetzte Würfelachse. Dann `T_C = X_C + q³ − (3q−2)(q+k_C) − n₀^C`. Summiert ist das die binomische Identität `C(t,3) + C(n−t,3) = C(n,3) − (n−2)·t(n−t)/2` und enthält nur `N`, `X` und die Zahl der unbesetzten Achsentripel. Das dritte Moment ist ein freier Parameter.
- `X − V ≤ Σ_C T_C`, mit Gleichheit genau für `t_w ≤ 3`. Eine Schranke `Σ_C T_C + n₀ = O(B)` gäbe mit K1 einen festen Abstand.
- Dreiecksfreie fette Würfel existieren: `{(a, a+s, a+2s) : a ∈ Z_q, s ∈ A}` mit `A` ohne dreigliedrige arithmetische Folge hat `k_C = (|A|−1)·q` und `T_C = 0` (ungerades `q`). Das ist die Ruzsa–Szemerédi-Grenze. Dreiecke sehen fette Würfel erst ab `k_C ≥ c·q²`.
- Fette Würfel sind ineffizient, aber nicht nachweisbar teuer. Zwei schwere Flächen verschiedener Klassen teilen höchstens eine Zeile. Für `3q ≤ k_C ≤ q²/100` liegen deshalb mindestens `0,9·k_C` des Würfelüberschusses `3k_C` in Flächen mit `e_F ≤ 0,4q`. Jede solche Fläche liegt aber in `q` Würfeln, und die Summe über die Würfel gibt nur wieder `Σ_fett k_C ≤ 1000·δqB`. Mit (F) erhält man `q²·Σ_fett (k_C/q)² ≤ 1,12·[q²·R_leicht + Σ_{F leicht} e_F·O_F]` für diese Würfel, `O_F` die Überladung in `F`. Der zweite Term ist klein, solange überladene Punkte nicht gehäuft liegen. Gehäufte überladene Punkte sind die Blöcke aus Nachtrag 186, §5.

**Urteil zu den Blöcken.** (RL) zeigt, dass der zweite Mechanismus aus Nachtrag 186 genau die fetten Würfel sind. Ein Block der Dimension `T` mit `m = (q+1)/2` kostet nach (D) pro Überschuss den Defekt `m(T−2)/T ≥ q/6`. Ein Anteil `φ` des Überschusses in Blöcken kostet also etwa `δ ≥ φ` (Überschlag, ohne Ausgleich durch `Y₊` an anderer Stelle). Das verbietet Blöcke nicht, es begrenzt nur ihren Anteil. Entschärft sind sie damit nicht.

### 5. Stand der Vermutung `2V ≤ (q+1)Jd`

- Gleichwertig nach (D): `Y ≤ X − V`, oder `d ≥ 4((q−1)B + n₀)/(q³+q+6)`.
- Bewiesen bleibt sie nur unter `t_w ≤ 2`. Die Kopplung über (FW) gibt die Teilungsgrenze 4 (§2), aber keinen Beweis.
- **`q = 3`.** Dort ist `Y = 2·F₃`, `F₃` die Zahl der Flächen mit drei Zeilen. Die Vermutung lautet `n₀ ≤ 9(N − 33)`, gleichwertig `Σ_w [C(t_w−1,2) − f_w/3] ≥ 0`, mit `f_w` der Zahl voller Flächen durch `w`. Negativ sind nur Punkte mit `t_w = 2` in einer vollen Fläche. Eine volle Fläche erzwingt nach (F) die Überladung 6 auf ihren sechs Außenpunkten. Der Ausgleich misslingt punktweise, sobald ein Punkt mit `t_w = 4` in mehr als vier oder einer mit `t_w = 5` in mehr als sechs vollen Flächen liegt. In den Fällen, die ich von Hand verfolgt habe (alle Flächen durch einen Punkt voll), erzwingt die Struktur einen lateinischen Block, in dem die Ungleichung wieder gilt. Ein Beweis für `q = 3` ist das nicht.
- **Rechnung `q = 3`.** Heuristische Suche: kein Gegenbeispiel. Exaktes Programm: in 20 Minuten nicht entschieden (§6). Der Fall `q = 3` ist damit offen.
- Der Gleichheitsfall mit `n₀ = 0` verlangt `(q³+q+6) | 4(q−1)q^q`. Für `2 ≤ q ≤ 200 000` gilt das nur bei `q = 2, 3` (Rechnung, einzeilig, nicht im Prüfer).

### 6. Rechnungen

[`check.py`](../../scripts/fernziel/lemma_z_kopplung/check.py) prüft mit ganzen Zahlen (D′) für jede Eingabe, für geradeneinfache Eingaben zusätzlich (D), (FW), (MU), `X − V ≤ Σ C(t_w,3)`, die Zählung zu (RL) je Würfel und in der Summe, und zählt die Mehrpunktflächen je Punkt mit `t_w = 2`. Eingaben: zehn vorhandene Arrays (`q = 3, 4, 5`), alle `2¹⁶ − 1` nichtleeren Teilmengen von `[2]⁴`, 440 Zufallsmengen in `[3]⁵` und `[4]⁶` (Seed 186), je zur Hälfte geradeneinfach und beliebig. Doppelte Zeilen werden entfernt; `CA_420_4_6_4_s1.txt` hat danach 417 Zeilen.

| Array | geradeneinfach | `d/Q` | `n₀` | `X−V` | `Y₊` | `Y₋` | `Δ/(qB)` | `Σ C(t,3)` | `Λ` |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `CA(33; 3, 5, 3)` | ja | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| `CA(35; 3, 5, 3)` | ja | 2,667 | 0 | 20 | 2 | 0 | 0,222 | 22 | 0 |
| `CA(45; 3, 5, 3)` plus, minus | ja | 6 | 3 | 153 | 48 | 0 | 1,333 | 221 | 0 |
| `CA(4250; 5, 7, 5)` | ja | 9 | 0 | 14 125 | 750 | 12 375 | 1,648 | 16 500 | 0 |
| `CA(34; 3, 5, 3)` | nein | 2,333 | 0 | 2 | | | | | 2 |
| `CA(36; 3, 5, 3)` | nein | 3 | 0 | 42 | | | | | 1 |
| `CA(40; 3, 5, 3)` | nein | 4,333 | 4 | 49 | | | | | 4 |
| `CA(380; 4, 6, 4)` | nein | 7,75 | 83 | 812 | | | | | 26 |
| `CA(417; 4, 6, 4)` | nein | 10,06 | 110 | 1213 | | | | | 83 |

- Die Vermutung `Y ≤ X − V` gilt an allen fünf geradeneinfachen Arrays und allen 42 blockierenden binären Mengen.
- Im 4250er trägt `Y₋` den Defekt zur Hälfte: 12 375 Flächen haben `m = 2`, 5250 haben `m = 3 = (q+1)/2`, 250 haben `m = 4`. Der Wert `Σ_{k_C>q} k_C² = 75 000` zeigt fette Würfel. Das Array liegt bei `d/Q = 9`.
- **Grenze der Rechnung:** Kein Array liegt nahe `4Q`, und bei `q ≤ 5` gibt es keine guten Würfel im Sinn von Nachtrag 174. (K) und K1 bis K3 sind nicht nachgerechnet, nur die Identitäten und die Zählung (RL).

**Suche nach einem Gegenbeispiel bei `q = 3`** ([`q3_suche.py`](../../scripts/fernziel/lemma_z_kopplung/q3_suche.py)). Lauf-ID `LEMMA-Z-KOPPLUNG-Q3`, 22.12.2026. Ziel: eine geradeneinfache blockierende Menge in `[3]⁵` mit `9N − n₀ < 297`; kein Tabellenarray. Simulierte Abkühlung auf `K·(ungetroffene Flächen) + 9N − g·n₀`, Züge: Zeile löschen, Zeile setzen (mit Löschen eines Nachbarn). Seed 186, 16 Läufe je 1,5 Millionen Schritte, ein Prozess. Laufzeit 111 s, rund 216 000 Züge je Sekunde. Bestwert: kleinster gefundener Schlupf `9N − n₀ − 297` je Zeilenzahl:

| `N` | 35 | 36 | 37 | 38 | 39 | 40 | 41 | 42 | 43 | 44 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Schlupf | 16 | 25 | 29 | 35 | 41 | 49 | 30 | 40 | 50 | 60 |
| `n₀` dabei | 2 | 2 | 7 | 10 | 13 | 14 | 42 | 41 | 40 | 39 |

Belegart: heuristische Suche erfolglos. Sie hat `N = 33, 34` nicht erreicht und ist kein Beleg für die Vermutung. Auffällig ist `N = 41` mit `n₀ = 42`: Viele unbedeckte Punkte sind bei `q = 3` billig, der Schlupf bleibt trotzdem bei 30.

**Exaktes Programm** ([`q3_exakt.py`](../../scripts/fernziel/lemma_z_kopplung/q3_exakt.py), CP-SAT, 4 Worker). Maximiert `n₀ − 9N` mit unbedecktem Ursprung und `33 ≤ N ≤ 53`. Der Fall `n₀ = 0` ist `CAN(3,5,3) = 33` und wurde hier nicht nachgerechnet. Nach 1200 s: bester Wert `−318` (`N = 36`, `n₀ = 6`), obere Schranke `−168`, verlangt wäre `≤ −297`. Mit fester Zeilenzahl: `N = 44` unerfüllbar in 1,1 s, `N = 42` und `N = 40` nach je 30 s unentschieden. **Zeitlimit erreicht, kein Befund.** Der Lauf ist nicht bytegleich wiederholbar; das Protokoll liegt als [`q3_exakt_lauf.txt`](../../scripts/fernziel/lemma_z_kopplung/q3_exakt_lauf.txt) bei. Der 1200-s-Lauf lief mit der Fassung vor Einbau des dritten Arguments; das Modell ohne drittes Argument ist unverändert.

Python 3.13.18, NumPy 2.5.3, OR-Tools 9.15.6755, Intel Xeon 2,10 GHz, 4 Threads. `check.py` 5,7 s. `check.py` und `q3_suche.py` sind bytegleich wiederholt.

```bash
cd scripts/fernziel/lemma_z_kopplung
sha256sum -c SHA256SUMS
python3 check.py | diff -u output.txt -
python3 q3_suche.py 186 1500000 16 | diff -u q3_suche.txt -
```

### 7. Urteil

**Zu (a).** Ein fester Abstand ist bewiesen für geradeneinfache Arrays mit `X − V + n₀ = O(B)` (K1), mit Belegart C wie Nachtrag 174. Allgemein bleibt Astras `q^{−1/2}`. (K) und (RL) zerlegen die Lücke in genau zwei Zweige: gestapelte Streuner (`Σσ²`) und fette Würfel (`Φ₂`). Nahe 4 muss einer davon mit typischer Größe `c/δ²` auftreten, und zugleich muss `X − V + n₀ ≥ c·B/δ` sein. Keinen der beiden Zweige kann ich schließen. In der Klasse `t_w ≤ 2` gibt es nur den ersten; dort entscheidet die Stapelhöhe allein (K3).

**Zu (b).** Nur die Buchführung (D′). Das Geradenprofil hat pro Überschuss einen kleineren Defekt als das Teilpermutationsprofil. Eine Fassung von (K) mit mehrfach besetzten Geraden habe ich nicht.

**Zu (c).** Kein Gegenmodell. Die Ungleichungen (D), (K), Astras (5) und die Zählungen dahinter sind als Zahlensystem mit `δ ≍ q^{−1/2}` verträglich, in beiden Zweigen: `G ≍ √q·B`, dazu `Σσ² ≍ q^{3/2}·B` oder `Φ₂ ≍ √q·B`. Das ist keine Menge und keine Relaxation mit geprüften Nebenbedingungen, nur die Feststellung, dass diese Werkzeuge allein nicht weiter tragen.

**Was sich gegenüber Nachtrag 186 geändert hat.** Der Überschlag aus §5 dort ist jetzt eine Ungleichung mit Konstanten. Die Größe `T = max t_w` ist durch die fetten Würfel ersetzt. Die Frage nach einer Identität für `Σ C(t_w,3)` ist mit Nein beantwortet. Die Vermutung ist in eine Form gebracht, an der man die Kopplung sieht, aber nicht bewiesen.

## Teil 2. Drei weiterführende Punkte

1. **Die zwei Zweige einzeln (offen, entscheidend für a).** Zu zeigen oder zu widerlegen: nahe 4 gilt `Σ_F σ(F)² ≤ C·qB` (Stapel) und `Φ₂ ≤ C·B` (fette Würfel). Für den ersten läuft der Stapelhöhen-Test. Für den zweiten ist der kleinste Test: ein Würfel mit `k_C ≥ 3q`, dessen schwere Flächen in allen übrigen Würfeln das Grenzprofil tragen. Nach §4 liegen dann mindestens `0,9·k_C` seines Überschusses in leichten Flächen; die Frage ist, ob diese in vielen fetten Würfeln zugleich liegen können, ohne nach (F) gehäufte Überladung zu erzwingen.
2. **Unbedeckte Punkte in der Klasse `t_w ≤ 2` (offen).** Dort ist `G = n₀ + O(B)`. Nach K1 und K3 braucht ein Array nahe 4 zugleich Stapel der Höhe `c/δ²` und `n₀ ≥ c·B/δ`. Gesucht ist eine Kopplung der beiden: Erzwingt ein Streunerstapel unbedeckte Punkte in seiner Nähe, oder verhindert er sie? Eine Schranke `n₀ ≤ C·B + C′·Σσ` gäbe nichts Neues. Eine Schranke `n₀·Σσ² < q²B²/162` gäbe in dieser Klasse den festen Abstand.
3. **Vermutung `Y ≤ X − V` (offen, auch bei `q = 3`).** Der nächste Schritt ist ein Beweis der Teilungsgrenze: Ein überladener Punkt liegt, gewichtet mit `e_F`, in Flächen über der Hälfte mit Gesamtgewicht höchstens `q(t_w−1)` plus seinem Anteil an `W₁`. Für `q = 3` genügt eine vollständige Rechnung; das Programm aus §6 braucht dafür Symmetriebrechung über die volle Gruppe oder eine Zerlegung nach der Umgebung eines Punktes mit `t_w ≥ 4`.

## Credit

Projektionsungleichung (2), gute Würfel, (4)–(7), Streunerzählung: Astra (Nachtrag 174). Eckenzählung und Grenzprofile: Astra (Nr. 315). (F), Satz 2, Satz 4, Überschlag zu Stapeln und Blöcken: Fable (Nachtrag 186). Defektidentität, (FW), (MU), Kopplungsungleichung mit K1–K3, (RL), Einordnung der dritten Momente: Claude Code (Fable), dieser Auftrag.
