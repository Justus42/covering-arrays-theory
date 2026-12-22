Außerhalb der Stufen, ungeprüft, kein Status.

# Lemma Z, Moonshot 2: was jenseits von 4Q fehlt

22.12.2026 · Claude Code (Fable) · Lesestand `main @ 1d70f1c` · Theorieauftrag, keine Gegenlese, kein Lean. Einstieg: [`LEMMA_Z_GLIED_ASTRA.md`](LEMMA_Z_GLIED_ASTRA.md) (Nachtrag 174), [Nr. 315](R3_TQ_ECKE_ASTRA.md), [Nr. 314](R3_TQ_METHODENGRENZE_ASTRA.md). Prüfer: [`scripts/fernziel/lemma_z_moonshot_2/`](../../scripts/fernziel/lemma_z_moonshot_2/).

## Teil 1. Ergebnis und Urteil

**Lemma Z bleibt offen. Keines der drei Zwischenziele ist erreicht.** Ich habe keinen festen Abstand `d/Q ≥ 4 + c` (Ziel a), keinen Gewinn über `4Q` für beliebige Arrays (Ziel b) und kein Gegenmodell (Ziel c). Geliefert werden drei exakte Identitäten, die genaue Gestalt des Grenzprofils bei 4 samt einer endlichen Schranke für diese Klasse, und eine Einordnung, woran Astras Term `q^{-1/2}` hängt und warum weder ein lokales Argument noch die Ungleichung (2) allein darüber hinausführt.

| Aussage | Belegart | Geltungsbereich |
|---|---|---|
| **(F) Flächenbilanz:** `Σ_{w∈F∖S}(t_w−2) = q(2m_F−q−1) + Σ_{C⊃F}(k_C−m_F+1)` für jede Fläche | hergeleitet; exakt nachgerechnet an 5 Arrays, alle Flächen | geradeneinfach |
| **(G) Punktform:** `G = (X−V) + n₀ + C(q,2)·d − C(q+1,2)·d²/B` | hergeleitet; exakt nachgerechnet | geradeneinfach |
| **(K) Kernform:** `Z` ist eine quadratische Form im Abstandsprofil der Überschuss-Restwörter; Folgerung (CS) | hergeleitet; exakt nachgerechnet | alle Mengen |
| **Satz 4:** Ohne überladene Außenpunkte (`t_w ≤ 2`) gilt `m_F ≤ (q+1)/2` und `d ≥ 4((q−1)B + n₀)/(q³+q+6)`; Gleichheitsfall beschrieben | hergeleitet | geradeneinfach, `t_w ≤ 2` |
| `CA(33; 3, 5, 3)` ist ein Gleichheitsfall von Satz 4; alle 42 binären Mengen erfüllen `2V ≤ (q+1)Jd` | Rechnung | `q = 3`; `q = 2`, `n = 4` vollständig |
| Im Gleichheitsfall liegt jede besetzte Gerade in 0 oder 2 Mehrpunktflächen; die Träger sind bis auf zwei Werte komplementär; kein Widerspruch in beschränkter Tiefe gefunden | hergeleitet (erster Teil); Einschätzung (zweiter Teil) | Gleichheitsfall |
| **(R)** `Σ_{h_ℓ≥6} h_ℓ² ≤ 38·T·(X−V)/q` mit `T = max t_w` | hergeleitet, nicht nachgerechnet | geradeneinfach |
| Bilanz `d/Q − 4 ≳ 8η + c/(1+ητ)` und die zwei Nabenmechanismen | Überschlag, Einschätzung | Fenster nahe 4 |
| Würfelungleichung (Q) als Weg zu `2V ≤ (q+1)Jd` | widerlegt bei `q = 3` (324 von 7158 Mengen) | Würfel `[3]³` |

Notation wie bei Astra: `n = q+2`, `B = q^q`, `Q = B/q²`, `N = B+d`, `J = C(n,2)`, `R = Jd`. `S` ist geradeneinfach, wenn keine Gerade zwei Zeilen trägt. Für `w ∉ S` ist `t_w` die Zahl besetzter Achsen, `V = Σ(t_w−1)₊`, `n₀ = #{w ∉ S : t_w = 0}`, `X = Σ_F m_F(m_F−1)`. `k_C = |S∩C| − q` für einen Dreierschnitt `C`. `a_I(x) = m_I(x) − 1`. `G`, `Z`, `P_I`, `E_l`, `p_r` wie in [Astra §1](LEMMA_Z_GLIED_ASTRA.md).

### 1. Flächenbilanz (F)

**Satz 1.** Sei `S` geradeneinfach und `F` eine Fläche mit `m` Zeilen. Dann

`Σ_{w∈F∖S} (t_w − 2) = q(2m − q − 1) + Σ_{C⊃F} (k_C − (m−1))`.

*Beweis.* Achsen in `F`: Jede der `m` Zeilen besetzt zwei Geraden in `F` mit je `q−1` Außenpunkten, zusammen `2m(q−1)`. Achsen quer zu `F` in Richtung `l`: Die `q + k_C − m` Zeilen des Würfels `C = C_l(F)` außerhalb von `F` projizieren injektiv auf `F∖S`, weil zwei Zeilen über demselben Punkt oder über einer Zeile von `F` eine Gerade doppelt belegen. Jede besetzte `l`-Achse eines Punktes von `F` ist genau eine solche Zeile. Die Summe aller `t_w` ist `2m(q−1) + q(q−m) + Σ_l k_C`. Abziehen von `2(q²−m)` gibt die Behauptung. ∎

Folgerungen, alle mit `k_C ≥ m−1`:

- Eine Fläche mit `m > (q+1)/2` trägt Überladung `Σ_{w∈F∖S}(t_w−2)₊ ≥ q(2m−q−1)`.
- Für `m = (q+1)/2` und Würfel ohne fremden Überschuss ist die Summe null. Gibt es dann keinen Punkt mit `t_w ≥ 3`, so hat **jeder** Außenpunkt von `F` genau `t_w = 2`.
- Die Summe über alle Flächen ist die bekannte erste Bilanz. Neu ist nur die Auflösung je Fläche.

### 2. Punktform von G

**Satz 2.** Für geradeneinfaches `S` gilt

`V = (q−1)B + (q²+q−1)d + n₀` und `G = (X − V) + n₀ + C(q,2)·d − C(q+1,2)·d²/B`.

*Beweis.* `Σ_{w∉S} t_w = n(q−1)N`, und es gibt `q²B − N` Außenpunkte; das gibt die erste Gleichung. `X = Σ_w C(t_w,2)` und `X − V = Σ_{t_w≥2} C(t_w−1,2)`. Einsetzen in `G = X − (q−1)N − C(q+1,2)Nd/B`. ∎

Der spektrale Defekt `G` besteht also genau aus den beiden Verlusten der Eckenzählung von Nr. 315, den überladenen Ecken `X − V` und den unbedeckten Punkten `n₀`, plus einem Term der Ordnung `B`. Astras `Z ≤ 3G` lautet damit `Z ≤ 3(X − V + n₀) + O(B)`.

### 3. Kernform von Z und Abstandskriterium

**Satz 3.** Für jede Menge `S` und jedes Richtungspaar `I` gilt

`‖(1−P_I) g_I‖² = Σ_{x,y} a_I(x) a_I(y) κ(dist(x,y)) − d²/B`, mit `κ(0) = 1 − (1−1/q)^q`, `κ(i) = −(−1/q)^i (1−1/q)^{q−i}`.

Gleichwertig: `q² p₂ = Σ_I ‖P_I a_I‖²`.

*Beweis.* `P_I = Π_l (1 − E_l)` hat zwischen Restwörtern im Abstand `i` den Eintrag `(1−1/q)^{q−i}(−1/q)^i`. Konstanten liegen im Kern von `P_I`. ∎

Sei `W_i = Σ_I Σ_{dist(x,y)=i} a_I(x) a_I(y)`, also `W₀ = Σ_F (m_F−1)²`. Dann

`Z = W₀ − (1−1/q)^q · Σ_i (−1)^i W_i/(q−1)^i − J d²/B`.

- **Abstandskriterium.** `Z = o(W₀)` gilt genau dann, wenn `Σ_i (−1)^i W_i/(q−1)^i = (e + o(1))·W₀`. Die Paarebene enthält über `Z` nicht mehr als dieses Profil.
- **(CS).** Cauchy–Schwarz mit `φ_I = Σ_l E_l a_I` gibt
  `Z ≥ (W₀ + W₁/q − Jq·d²/B)² / ((2−1/q)·W₀ + (3q−2)·W₁/q² + 2·W₂/q²)`.
  Das ist Astras (2) mit allen Würfeln markiert, in Abstandsform. Für `Z = o(W₀)` muss `W₂/(q²W₀)` oder `W₁/(qW₀)` unbeschränkt wachsen: Ein schweres Restwort braucht im gewichteten Mittel weit mehr als `q²` schwere Restwörter im Abstand 2.
- Satz 3 und (CS) gelten ohne Geradeneinfachheit. Mit Astras Zusatz ist dann `Z ≤ 3(G − qD₁)`. Einen Gewinn für beliebige Arrays habe ich daraus nicht erhalten.

### 4. Das Grenzprofil bei 4 und eine endliche Schranke

**Satz 4.** Sei `S` geradeneinfach mit `t_w ≤ 2` für alle Außenpunkte. Dann hat jede Fläche `m_F ≤ (q+1)/2`, und

`d ≥ 4((q−1)B + n₀)/(q³ + q + 6)`.

Gleichheit gilt genau dann, wenn jede Mehrpunktfläche `m_F = (q+1)/2` hat. Im Gleichheitsfall mit `n₀ = 0` gilt zusätzlich:

1. Jeder Außenpunkt einer Mehrpunktfläche hat `t_w = 2`, und jeder Würfel durch sie hat `k_C = (q−1)/2`.
2. Jede besetzte Gerade liegt in genau 0 oder 2 Mehrpunktflächen. Die Mehrpunktflächen durch eine Zeile bilden also einen 2-regulären Graphen auf den Spalten.
3. Zwei Mehrpunktflächen eines Würfels mit gemeinsamer Richtung `i` haben Wertemengen in Spalte `i`, die sich in höchstens zwei Werten schneiden.

*Beweis.* Bei `t_w ≤ 2` ist jeder Punkt mit `t_w = 2` Ecke genau einer Fläche und jede Ecke hat `t_w = 2`, also `V = Σ_F m_F(m_F−1)`. Nach (F) ist `q(2m_F−q−1) ≤ 0`. Damit `V ≤ (q+1)R/2`, und Satz 2 gibt die Schranke. Zu 1: Im Gleichheitsfall ist die rechte Seite von (F) nichtnegativ, die linke nichtpositiv. Zu 2: Nach [Astra §3](LEMMA_Z_GLIED_ASTRA.md) gilt für eine besetzte Gerade `Σ_{F⊃ℓ}(m_F−1) = Σ_{w∈ℓ∖S}(t_w−1) ≤ q−1`, mit Gleichheit, sobald `ℓ` in einer Mehrpunktfläche liegt (Punkt 1). Jede Mehrpunktfläche trägt `(q−1)/2` bei. Zu 3: Die `q` Ebenen des Würfels quer zu `i` werden von den beiden Flächen und der einen Ebene der dritten Fläche getroffen, also `2·(q+1)/2 + 1 − q` Überschneidungen. ∎

**Einordnung.**

- Die Schranke ist `4(1 − 1/q − O(q^{-2}))·Q`. Auch ein exaktes Grenzprofil liegt unter `4Q`; die Klasse `t_w ≤ 2` ist die Klasse, in der die Eckenzählung nichts verliert.
- **`q = 3`: `CA(33; 3, 5, 3)` ist ein Gleichheitsfall** (Rechnung): `d = 6`, `X − V = 0`, `n₀ = 0`, 60 Zweierflächen, alle ihre Außenpunkte mit `t = 2`, jede besetzte Gerade in 0 oder 2 Zweierflächen, 30 Zeilen mit vier Zweierflächen, 3 Zeilen ohne. `q = 2`: `d = 1`, ebenfalls scharf.
- Für `q > 10^{14}` gibt es keinen Gleichheitsfall, weil Astras Schranke dort über `4Q` liegt (Belegart wie dort: C). Für gerade `q` und für `q = 5, 7, 9` scheitert er schon an der Ganzzahligkeit.
- **Lokal ist das Grenzprofil verträglich (Einschätzung).** Streicht man eine Spalte, werden die Mehrpunktflächen mit dieser Spalte zu Geraden in `[q]^{q+1}`. Nach Punkt 2 trägt jeder Punkt einer solchen Geraden genau zwei davon, nach Punkt 3 muss der Schnittgraph 2-färbbar sein (Wertemenge oder Komplement). Dreiecke verbietet Punkt 2, Fünfecke gibt es bei achsenparallelen Geraden nicht. Ein Halbierungsmodell (jedes Alphabet in zwei Hälften, jede schwere Fläche eine Bijektion zwischen zwei Hälften) erfüllt alle abgeleiteten Regeln. Einen Widerspruch in beschränkter Tiefe habe ich nicht gefunden. Der Ausschluss für große `q` ist bisher nur spektral, über (CS): Im Grenzprofil ist `W₁ = 0` und `W₂ = O(q²W₀)`, also `Z ≥ c·W₀`, während `Z ≤ 3G = O(B)`.

### 5. Woher `q^{-1/2}` kommt und was einen festen Abstand verhindert

Das Folgende ist ein Überschlag zu Astras Beweis und keine neue Schranke.

**Bilanz.** Haben die schweren Flächen eines typischen guten Würfels `(1/2 − η)q` Zeilen, so decken `2ηq` einzelne Zeilen („Streuner“) die übrigen Ebenen. Die Eckenzählung gibt dann `d/Q − 4 ≥ 8η − o(1)`. Liegt ein Streuner oder eine Zeile auf einer reichen Geraden in `τ` guten Würfeln mit gemeinsamer Fläche, so wächst Astras `H_e` auf etwa `5 + 2ητ`, und (2) mit Satz 2 gibt

`d/Q − 4 ≳ 8η + c/(1 + ητ)`.

Bei `τ = O(1)` wäre das ein fester Abstand. Mit `τ ≤ q` bleibt `η ≈ q^{-1/2}`, das ist Astras Term. **Ein fester Abstand folgt genau dann aus (2), wenn `ητ` für einen festen Anteil der Marken beschränkt bleibt.** Zwei Mechanismen können `τ` groß machen:

- **Streuner-Naben.** Eine Zeile, deren Flächen alle einfach belegt sind und um die herum in `τ` Richtungen parallele schwere Flächen liegen. Sie kostet in der Eckenzählung nur das Defizit `q − 2k_C` der betroffenen Würfel. Schon ein Anteil `O(η/q²)` aller Zeilen genügt, um jedem guten Würfel `2ηq` solche Streuner zu geben. (F) für die einfach belegte Fläche gibt mittleres `t` von 3/2 und keinen Widerspruch. Eine obere Schranke für `τ` kenne ich nicht.
- **Reiche Geraden.** Geraden mit `h_ℓ` schweren Flächen (schwer wie bei Astra: `m_F − 1 > 0,4q`). Hier gilt

  **(R)** `Σ_{h_ℓ≥6} h_ℓ² ≤ 38·T·(X−V)/q`, `T = max_w t_w`.

  *Beweis.* Für `h_ℓ ≥ 6` ist `Σ_{w∈ℓ∖S}(t_w−2) ≥ 0,4·q·h_ℓ − q ≥ 0,23·q·h_ℓ`, also `Σ_{w∈ℓ}((t_w−2)₊)² ≥ 0,0529·q·h_ℓ²`. Jeder Punkt liegt auf `t_w ≤ T` besetzten Geraden, und `(t−2)² ≤ 2·C(t−1,2)`. ∎

  Ohne Teilung der Kosten zwischen mehreren reichen Geraden durch denselben Punkt wäre die rechte Seite `O(δB)` und unschädlich. Gefährlich sind nur Punkte, deren sämtliche besetzten Geraden reich sind. Das Muster dazu ist ein Block: ein Lateinischer Hyperwürfel über halbierten Alphabeten in `T` freien Spalten. Mit `T ≈ q` und Dichte `δ ≈ q^{-1/2}` sind Kosten und Überlappungen im Gleichgewicht.

**Urteil zu (a).** Die lokale Struktur nahe 4 ist bis auf einen Anteil `o(1)` das Grenzprofil aus §4, und das ist lokal verträglich. Die Ausnahmen sind lokal unsichtbar, dominieren aber jede quadratische Größe. Ein lokales Argument sieht die Naben nicht, das spektrale Argument sieht fast nur sie. Für einen festen Abstand fehlt eine Schranke für die Stapelhöhe `τ`, und die folgt aus keiner der Bilanzen in Nr. 315 oder Nachtrag 174.

**Urteil zu (b).** Nichts Neues. Das Geradenprofil aus Nr. 315 §5 habe ich nicht angefasst.

**Urteil zu (c).** Kein Gegenmodell. Die Naben sind ein Szenario, kein Modell: Ich habe weder ihre Verträglichkeit mit allen Deckungen gezeigt noch nachgerechnet, dass `Z` dort wirklich klein ist. (CS) ist nur eine untere Schranke. Nach dem Abstandskriterium müssten auch `W₃, W₄, …` passend wachsen, also die Naben selbst gehäuft liegen.

### 6. Rechnungen

[`check.py`](../../scripts/fernziel/lemma_z_moonshot_2/check.py) prüft mit ganzen Zahlen (F) für jede Fläche, (G), `V`, die Kernform gegen die direkte Projektion, `0 ≤ Z ≤ 3G`, (CS) und `2V ≤ (q+1)Jd`. Eingaben sind die fünf geradeneinfachen Arrays aus Nachtrag 174. Dazu alle 42 geradeneinfachen blockierenden Mengen im binären Viererwürfel.

| Array | `d/Q` | `X−V` | `n₀` | `Z/(3G)` | `2V/((q+1)Jd)` | alternierende Summe / `W₀` |
|---|---:|---:|---:|---:|---:|---:|
| `CA(33; 3, 5, 3)` | 2 | 0 | 0 | 0,667 | 1,000 | 1,500 |
| `CA(35; 3, 5, 3)` | 2,667 | 20 | 0 | 0,306 | 0,888 | 1,274 |
| `CA(45; 3, 5, 3)` plus, minus | 6 | 153 | 3 | 0,126 | 0,708 | 0,829 |
| `CA(4250; 5, 7, 5)` | 9 | 14 125 | 0 | 0,286 | 0,637 | 0,905 |

- Sollwert der alternierenden Summe bei `Z = 0` ist `(q/(q−1))^q`, also 3,375 bzw. 3,052. Alle Arrays liegen weit darunter.
- Im 4250er haben 5250 Flächen `m = 3` und 250 Flächen `m = 4`; es gibt 5625 besetzte Geraden mit mindestens vier Flächen ab `m ≥ 3` und 1125 Zeilen mit 10 bis 12 solchen Flächen. Das ist nabenreich, bei `d/Q = 9`.
- [`cube_q.py`](../../scripts/fernziel/lemma_z_moonshot_2/cube_q.py): Die Würfelungleichung `(q+2)·X_C − 3q·T_C ≤ (3/2)(q+1)(q+2)·k_C` (`T_C` = Außenpunkte mit drei besetzten Würfelachsen) würde über `q(t−1)₊ ≤ q·C(t,2) − (3q/(q+2))·C(t,3)` sofort `2V ≤ (q+1)Jd` geben. Sie gilt für alle 14 Mengen bei `q = 2` und ist bei `q = 3` für 324 von 7158 Mengen verletzt, zuerst durch Ursprung plus zwei volle Flächen (`k = 2`, `X = 16`, `T = 2`).
- **Grenze der Rechnung:** Kein Array liegt nahe `4Q`. Geprüft sind Identitäten, nicht das Szenario aus §5.

Python 3 mit NumPy, ein Prozess, keine Stichprobe, kein Seed. `check.py` 0,7 s, `cube_q.py` unter 0,1 s. Ausgaben bytegleich wiederholt. Kein Suchlauf nach einem Tabellenarray.

```bash
cd scripts/fernziel/lemma_z_moonshot_2
sha256sum -c SHA256SUMS
python3 check.py | diff -u output.txt -
python3 cube_q.py | diff -u cube_q.txt -
```

## Teil 2. Drei weiterführende Punkte

1. **Stapelhöhe der Streuner (offen, entscheidend für a).** Zu zeigen oder zu widerlegen: Eine Zeile ist nur in `O(1)` guten Würfeln mit gemeinsamer Fläche Streuner. Der kleinste Test ist endlich: die Kugel vom Radius 3 um eine Zeile, deren `C(n,3)` Würfel alle das Grenzprofil ohne diese Zeile tragen, für `q = 5, 7` als SAT- oder ganzzahliges Problem. Unlösbarkeit schon für beschränkt viele Würfel gäbe mit (2) und (R) einen festen Abstand, sofern `T` beschränkt bleibt. Lösbarkeit wäre der erste Baustein eines Gegenmodells.
2. **Vermutung `2V ≤ (q+1)Jd` für geradeneinfache Arrays.** Sie gäbe `d ≥ 4(q−1)q^q/(q³+q+6)`, also `N ≥ 298` bei `q = 4` und `N ≥ 3493` bei `q = 5` in dieser Klasse, scharf bei `q = 2, 3`. Bewiesen ist sie nur unter `t_w ≤ 2` (Satz 4). Gestützt wird sie von fünf Arrays und allen 42 binären Mengen. Die würfelweise Fassung ist falsch (§6). Ein Beweis muss Würfel koppeln, etwa über (F).
3. **Dritte Momente statt Paare.** (R) zeigt, dass reiche Geraden durch `Σ_w t_w·C(t_w−1,2)` begrenzt werden, eine Dreipunktgröße. Die Paarebene ist mit dem Abstandskriterium ausgeschöpft. Gesucht ist eine exakte Identität für `Σ_w C(t_w,3)` in der Art von Satz 2, die `f² = f` benutzt. In guten Würfeln ohne Streuner ist `T_C ≤ 1`; eine Schranke `Σ_w C(t_w,3) = O(B)` nähme den Blöcken aus §5 den Hebel.

## Credit

Projektionsungleichung (2), `Z ≤ 3G`, gute Würfel, Geradenidentität, Ausnahmenzählung: Astra (Nachtrag 174). Eckenzählung und Grenzprofile: Astra (Nr. 315). Paaridentität (II): Fable (09.12.). Sätze 1 bis 4, (R), Abstandskriterium, Einordnung: Claude Code (Fable), dieser Auftrag.
