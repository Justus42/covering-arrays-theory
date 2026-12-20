Außerhalb der Stufen, ungeprüft, kein Status.

# Lemma Z: Hebelsuche außerhalb der Ankerschicht-Kette

20. Dezember 2026. Claude Code (Fable). Offener Auftrag [`AUFTRAG_FABLE_LEMMA_Z_HEBEL_12-20.md`](../auftraege/AUFTRAG_FABLE_LEMMA_Z_HEBEL_12-20.md). Keine Gegenlese, kein Lean. Lesestand `main @ 2a1f79c` (Nachtrag 115). Rechnung: [`scripts/fernziel/lemma_z_hebel/`](../../../scripts/fernziel/lemma_z_hebel/).

## 0. Kurzergebnis

- **Kein Hebel trägt. Lemma Z ist nicht bewiesen, eine Familie mit `d = O(Q)` gibt es nicht.** Das ist der Abbruchfall des Auftrags.
- Die zwei besten Kandidaten sind die **Faltung** (Parität unter Spaltentausch, §2) und der **Bias im Hüllenmodell** (§3). Beide haben einen kleinen bewiesenen Schritt, beide greifen das Fenster nicht an. Die Hängestellen stehen in §2.4 und §3.4.
- Neu und bewiesen: Ein Fensterarray hat praktisch keine Tauschsymmetrie (Satz A1). Arrays mit einem oder zwei Spaltentauschen als Automorphismus liegen nie im Fenster (Korollar A2, A3). Bei `q = 3` ist die Schranke scharf (gerechnet).
- Vier weitere Wege sind geprüft und verworfen, jeweils mit der genauen Stelle (§4).
- Zur Gegenrichtung gibt es nur ein Indiz gegen eine billige Familie (§5), keinen Beweis.

| Aussage | Belegart | Geltungsbereich |
|---|---|---|
| A1: `\|S ∩ τS\| ≤ B/q + 3d` für jeden Spaltentausch `τ` | bewiesen | jedes Array, das alle 2-Flächen trifft, `n ≥ 4` Spalten |
| A2: `τS = S` ⇒ `d ≥ (q−1)B/(2q)` | bewiesen | wie A1 |
| A3: invariant unter `m` disjunkten Tauschen ⇒ `d ≥ (q−1)B/(2q^m)`; im Fall `n = q+2`, `m = 2` also `d ≥ (q−1)Q/2` | bewiesen | `n ≥ 2m+2` |
| A2 ist scharf bei `q = 3`: Minimum 36 | gerechnet (CP-SAT, optimal) | `CA(·; 3,5,3)` mit einem Tausch |
| Zwei Tausche bei `q = 3`: Minimum 33 `= CAN(3,5,3)` | gerechnet (CP-SAT, optimal) | `n = 5 < 2m+2`, A3 greift dort nicht |
| B1: jede nichttriviale Charaktersumme über `T` ist `≤ s` | bewiesen | Hüllenmodell: `T ⊆ L = {Σx_i = 0} ⊆ A^{q+1}`, `A` abelsch |
| B2: `Σ_κ (\|T∩κ\| − Mittel)² < s²` für jede Untergruppe | bewiesen | wie B1 |
| B3: Abstand `≥ (½ − 2C²/q)\|T\|` zu jeder periodischen Menge vom Index `≤ q³` | bewiesen | wie B1, Fenster `s ≤ Cb/q²` |
| B4: `\|T ∩ τ_{ij}T\| ≤ \|T\|/q + 3s` | bewiesen | wie B1 |
| B5: mittlere Kollisionszahl des Spektrums `≤ (C/2)(1+1/q)` | bewiesen; in linearer Form schon Nr. 78 | wie B1 |
| Entkoppelte Frage (B-T) | Vermutung, offen | — |
| Lemma Z, (St), Nabenarmut | offen, unverändert | — |

## 1. Rahmen und Vorprüfung

**Notation.** `n = q+2`, `B = q^q`, `Q = q^{q−2}`, `J = C(n,2)`. `S ⊆ [q]^n` trifft jede Koordinaten-2-Fläche, `|S| = B + d`, `C = d/Q`. `m_F = |S ∩ F|`. Die Sätze in §2 gelten für jede Spaltenzahl `n ≥ 4` mit `B = q^{n−2}`.

**Die drei Prüffragen des Auftrags**, je Kandidat:

| Kandidat | 1. mehr als erste Momente und Paarzahlen? | 2. verträgt Zeilenzusatz? | 3. Zählmodell Nr. 303, Streifen Nr. 301? |
|---|---|---|---|
| Faltung (§2) | ja: Parität der Flächenbesetzung unter einer Involution | ja: A1 ist eine obere Schranke, die mit `d` wächst | nicht anwendbar, die Aussage braucht echte Zeilen und eine echte Symmetrie |
| Bias (§3) | **nein** für B1–B5 (erste Momente und Schubfach); erst der fehlende Schritt bräuchte `f² = f` | ja: `s` wächst, alle Schranken bleiben richtig | nicht anwendbar (Hüllenmodell, keine Ankerschichten) |

Ehrlich gesagt besteht keiner der beiden alle drei Fragen und greift zugleich das Fenster an. Die Faltung besteht die Fragen, gilt aber nur für symmetrische Arrays. Der Bias gilt für alle Hüllenmengen, bleibt aber bei ersten Momenten stehen.

## 2. Kandidat 1: Faltung (Parität unter Spaltentausch)

### 2.1 Idee

Bisher wurde nur gezählt. Hier wird eine Involution benutzt, die jede Fläche einer Richtung auf sich abbildet. Ist `S` unter ihr invariant, so ist die Besetzung jeder solchen Fläche gerade, sobald kein Fixpunkt in ihr liegt. Eine leichte Fläche (ein Punkt) muss ihren Punkt also auf der Fixpunktmenge haben. Die Fixpunktmenge ist aber zu klein, um die übrigen Richtungen zu bedienen.

**Definition.** Für Spalten `i ≠ j` und eine Bijektion `φ: [q] → [q]` sei `τ = τ_{i,j,φ}` der **Spaltentausch**: `(τx)_i = φ^{−1}(x_j)`, `(τx)_j = φ(x_i)`, alle anderen Koordinaten bleiben. Es gilt `τ² = id`. Die Fixpunktmenge ist die Diagonale `Δ = {x : x_j = φ(x_i)}`. Jede `ij`-Fläche wird auf sich abgebildet und enthält genau `q` Fixpunkte.

### 2.2 Sätze

**Satz A1 (Symmetriedefekt).** Sei `n ≥ 4`, `S ⊆ [q]^n` treffe jede 2-Fläche, `|S| = B + d`. Für jeden Spaltentausch `τ` gilt

`|S ∩ τS| ≤ |S ∩ Δ| + Σ_{F ∥ ij, m_F ≥ 2} m_F ≤ B/q + 3d`.

*Beweis.* Sei `I = S ∩ τS`. Die Punkte von `I` auf `Δ` sind genau `S ∩ Δ`. Ist `x ∈ I ∖ Δ`, so sind `x` und `τx ≠ x` zwei Punkte von `S` in derselben `ij`-Fläche `F`, also `m_F ≥ 2`. Das gibt die erste Ungleichung. Für `m ≥ 2` ist `m ≤ 2(m−1)`, und `Σ_{F ∥ ij}(m_F − 1) = d`, also ist die Summe `≤ 2d`.

Bleibt `|S ∩ Δ| ≤ B/q + d`. Die Werte `(x_i, x_j) = (a, b)` zerlegen `S` in `q²` Schichten `S_{ab}`. Wegen `n ≥ 4` gibt es zwei weitere Spalten `k, l`, und jede Schicht trifft alle `q^{n−4}` Flächen der Richtung `kl` mit `(x_i,x_j) = (a,b)`. Also `|S_{ab}| ≥ B/q²`. `S ∩ Δ` ist die Vereinigung der `q` Schichten `S_{a,φ(a)}`, die übrigen `q² − q` Schichten haben zusammen mindestens `(q²−q)B/q²` Punkte. Also `|S ∩ Δ| ≤ B + d − (1 − 1/q)B`. ∎

**Korollar A2.** Ist `τS = S`, so gilt `d ≥ (q−1)B/(2q)`.

*Beweis.* `B + d = |S ∩ τS| ≤ B/q + 3d`. ∎

Für `n = q+2` heißt das `d ≥ (q−1)q·Q/2`. Zahlen: `N ≥ 36` (`q = 3`), `352` (`q = 4`), `4375` (`q = 5`), `66096` (`q = 6`). Die besten bekannten Arrays mit 328 und 4250 Zeilen können also keinen Spaltentausch als Automorphismus haben, und eine Bahnsuche mit einem Spaltentausch in der Gruppe kann sie nicht unterbieten.

**Korollar A3 (mehrere Tausche).** Sei `g = τ_1 ⋯ τ_m` ein Produkt von `m` Spaltentauschen auf paarweise disjunkten Spaltenpaaren, `n ≥ 2m + 2`. Ist `gS = S`, so gilt `d ≥ (q−1)B/(2q^m)`.

*Beweis.* `Δ_g` sei die Fixpunktmenge, also alle `m` Diagonalbedingungen zugleich.

1. `|S ∩ Δ_g| ≤ B/q^m + d`. Die Werte auf den `2m` Tauschspalten zerlegen `S` in `q^{2m}` Zellen. Wegen `n − 2m ≥ 2` trifft jede Zelle alle `q^{n−2m−2}` Flächen einer festen Richtung außerhalb der Tauschspalten, hat also mindestens `B/q^{2m}` Punkte. `S ∩ Δ_g` besteht aus `q^m` Zellen. Wie in A1 folgt die Schranke.
2. Betrachte die Flächen der Richtung des ersten Tauschpaars, deren feste Koordinaten die übrigen `m−1` Diagonalbedingungen erfüllen. Das sind `B/q^{m−1}` Flächen. Jede ist `g`-invariant, und `g` wirkt auf ihr als `τ_1` mit Fixpunktmenge `F ∩ Δ_g`. Weil `S ∩ F` invariant ist, enthält `F` einen Punkt von `S ∩ Δ_g`, oder `|S ∩ F|` ist gerade, also `≥ 2`. Der zweite Fall tritt höchstens `d`-mal ein.
3. Also `B/q^{m−1} − d ≤ |S ∩ Δ_g| ≤ B/q^m + d`. ∎

Für `n = q+2`: `m = 1` gibt A2, `m = 2` gibt `d ≥ (q−1)Q/2` (ab `q ≥ 4`). Ab `m = 3` bleibt nur `d ≥ (q−1)Q/(2q)`, das sagt nichts.

**Folgerung fürs Fenster.** Ein Array mit `d ≤ CQ` hat für `q > 2C + 1` keinen Automorphismus, der ein Produkt von einem oder zwei disjunkten Spaltentauschen ist. Schärfer nach A1: Jeder Spaltentausch wirft alle Zeilen bis auf höchstens `(1/q + 3C/q²)·B` aus `S` hinaus.

### 2.3 Rechnung

[`check.py`](../../../scripts/fernziel/lemma_z_hebel/check.py), Ausgabe [`out.txt`](../../../scripts/fernziel/lemma_z_hebel/out.txt), 64 s auf 8 Threads.

- **Schärfe (entscheidet eine Frage).** Das exakte Minimum eines tauschinvarianten Arrays ist 5 bei `(q,n) = (2,4)` und **36 bei `(3,5)`**, CP-SAT meldet in beiden Fällen `OPTIMAL`. Das ist genau die Schranke aus A2. A2 ist also bei `q = 3` scharf, und kein `CA(33; 3,5,3)` hat einen Spaltentausch als Automorphismus.
- **Zwei Tausche bei `(3,5)`:** Minimum **33**, optimal. Das Optimum `CAN(3,5,3) = 33` wird also mit einer Doppeltausch-Symmetrie erreicht. Hier ist `n = 5 < 2m + 2`, A3 gilt nicht. Die Voraussetzung `n ≥ 2m+2` ist demnach nötig.
- **A1 an echten Arrays**, über alle Spaltenpaare und alle `q!` Bijektionen:

| Array | `d` | `max \|S ∩ τS\|` | davon auf `Δ` | Schranke `B/q + 3d` |
|---|---|---|---|---|
| `CA(33; 3,5,3)` | 6 | 15 | 11 | 27 |
| `CA(328; 4,6,4)` | 72 | 150 | 100 | 280 |
| `CA(340; 4,6,4)` | 84 | 188 | 92 | 316 |
| `CA(4250; 5,7,5)` | 1125 | 2250 | 1250 | 4000 |

Alle Ungleichungen des Beweises halten einzeln. Die Arrays liegen weit außerhalb des Fensters (`d ≈ 0,3·B`), die Schranke ist dort nicht scharf. Bemerkenswert ist nur, dass bei jedem dieser Arrays ein Tausch rund die Hälfte der Zeilen in `S` hält.

### 2.4 Wo es hängt

- A1 ist für ein allgemeines Array fast trivial: Eine leichte Fläche hat einen Punkt, und der liegt nur mit Anteil `1/q` auf einer vorgegebenen Diagonale. Die Parität arbeitet erst, wenn `S` wirklich invariant ist. Ein allgemeines Fensterarray hat nach A1 gerade keine solche Invarianz.
- Der Grund ist lokal sichtbar. In einem exakten 3-Würfel `K` über den Spalten `i, j, k` ist `S ∩ K = {(α(c), β(c), c)}`, und `S ∩ K` ist punktweise fix unter dem Tausch mit `φ_K = β∘α^{−1}`. Lokal ist also jedes Array faltungssymmetrisch. In einem exakten 4-Würfel bilden die `q` Bijektionen `φ_K` entlang der vierten Richtung aber eine scharf transitive Menge, weil jedes Paar `(x_i, x_j)` genau einmal vorkommt. Ein globales `φ` passt deshalb nur zu einem Anteil `1/q` der Würfel. Das ist dieselbe Zahl wie `|S ∩ Δ| ≈ B/q`.
- Eine Verdrehung hilft nicht. Lässt man `φ` von einer dritten Spalte abhängen (`φ = φ_{x_l}`), so bleibt der Beweis von A1 wörtlich gleich, sobald `n ≥ 5` ist: Die Fixpunktmenge besteht aus `q²` der `q³` Schichten zu `(x_i, x_j, x_l)`, also wieder `|S ∩ Fix| ≤ B/q + d`. Soll die Identifikation von allen übrigen Spalten abhängen, ist sie das Array selbst.

**Genaue Hängestelle.** Es fehlt eine Involution, die für ein beliebiges Fensterarray einen festen Anteil der Flächen einer Richtung mitsamt ihrer Besetzung erhält. A1 zeigt, dass Spaltentausche das nicht leisten.

**Kleinste prüfbare Teilfrage (A-T).** Gibt es bei `q = 4` ein Array mit höchstens 328 Zeilen, das unter drei disjunkten Tauschen `(12)(34)(56)` invariant ist? Hier ist `n = 6 < 2m + 2`, A3 gilt nicht, und bei `q = 3` erreicht der Doppeltausch das Optimum. Ein Ja gäbe eine neue Obergrenze oder einen Symmetrietyp für die Bahnsuche. Ein Nein mit Beweis wäre die erste Faltungsaussage ohne freie Spalten. Die Frage ist ein endliches Suchproblem mit 2080 Bahnvariablen. Ich habe sie nicht gerechnet, weil ein Suchlauf einen Eintrag in `RUN_LOG.md` verlangt und der Auftrag das ausschließt.

## 3. Kandidat 2: Bias im Hüllenmodell

### 3.1 Modell

`A` sei eine abelsche Gruppe der Ordnung `q`, `L = {x ∈ A^{q+1} : Σ x_i = 0}`, `b = q^{q−1}`, also `|L| = qb`. Die Geraden sind `ℓ_{ij}(x) = {x + t(e_i − e_j) : t ∈ A}`, das sind `b` Geraden je Richtung und `J′ = C(q+1,2)` Richtungen. `T ⊆ L` treffe jede Gerade, `|T| = b + s`, `m_ℓ = |T ∩ ℓ|`. Das ist Z-T für die Gruppen-Hyperwürfel, also die „eine Lage `A_q`" aus Nr. 99. Das Fenster ist `s ≤ Cb/q²`. Der Fall ist nach `TQ-ZT` rangunabhängig offen.

Für `a = (a_1, …, a_{q+1})` mit `a_i ∈ Â` sei `χ_a(x) = Π a_i(x_i)` und `F(a) = Σ_{x∈T} χ_a(x)`. Jeder Charakter von `L` ist ein `χ_a`. Er ist trivial auf `L` genau für `a_1 = … = a_{q+1}`. `c(a)` sei die Zahl der Paare `i < j` mit `a_i = a_j` (Sekantenmultiplizität, wie in `TQ-ZT-ZAEHLWEG`).

### 3.2 Sätze

**Lemma B1 (Bias).** Für jeden auf `L` nichttrivialen Charakter gilt `|F(a)| ≤ s`.

*Beweis.* Nach dem Schubfachprinzip gibt es `i ≠ j` mit `a_i = a_j`, denn `Â` hat nur `q` Elemente. Dann ist `χ_a` auf jeder `ij`-Geraden konstant, und

`F(a) = Σ_{ℓ ∥ ij} m_ℓ χ_a(ℓ) = Σ_ℓ (m_ℓ − 1) χ_a(ℓ) + Σ_ℓ χ_a(ℓ)`.

Die zweite Summe ist `(1/q)·Σ_{x∈L} χ_a(x) = 0`. Die erste ist dem Betrag nach `≤ Σ_ℓ (m_ℓ − 1) = s`. ∎

**Korollar B2 (Gleichverteilung).** Für jede Untergruppe `Γ ≤ L` vom Index `N` und ihre Nebenklassen `κ` gilt `Σ_κ (|T ∩ κ| − |T|/N)² ≤ (N−1)s²/N < s²`.

*Beweis.* Parseval auf `L/Γ`: Die linke Seite ist `(1/N)·Σ |F(a)|²` über die `N − 1` nichttrivialen Charaktere, die auf `Γ` trivial sind. ∎

**Korollar B3 (Abstand zu periodischen Mengen).** Sei `s ≤ Cb/q²`, `s ≤ b/2`, `q ≥ 3`, und `P` eine Vereinigung von Nebenklassen einer Untergruppe vom Index `N`. Dann gilt `|T △ P| ≥ (|T|/2)·(1 − 4s²N/|T|²)`. Für `N ≤ q³` ist das `≥ (½ − 2C²/q)·|T|`.

*Beweis.* Sei `N̄ = |T|/N`. Nach B2 weichen weniger als `4s²/N̄²` Nebenklassen um mehr als `N̄/2` ab. Jede andere trägt zu `|T △ P|` mindestens `min(|T∩κ|, |κ| − |T∩κ|) ≥ N̄/2` bei, weil `|κ| = qb/N ≥ 2N̄`. ∎

**Korollar B4 (Faltung im Hüllenmodell).** Für die Transposition `τ_{ij}` der Koordinaten gilt `|T ∩ τ_{ij}T| ≤ |T|/q + 3s`. Ist `T` unter einer Transposition invariant, so folgt `s ≥ (q−1)b/(2q+1)`.

*Beweis.* Die Fixpunkte von `τ_{ij}` in `L` bilden die Untergruppe `D_{ij} = {x_i = x_j}` vom Index `q`. Nach B2 ist `|T ∩ D_{ij}| < |T|/q + s`. Jeder Punkt von `T ∩ τT` außerhalb `D_{ij}` liegt mit seinem Bild auf einer gemeinsamen `ij`-Geraden mit `m_ℓ ≥ 2`, das sind höchstens `2s` Punkte. ∎

**Satz B5 (Spektrum auf fast injektiven Frequenzen).** Es gilt

`Σ_{a ≁ 0} c(a)·|F(a)|² = b·Σ_ℓ (m_ℓ − m̄)² ≤ b(q−1)·J′s` und `Σ_{a ≁ 0} |F(a)|² = |T|·(|L| − |T|)`,

summiert über die nichttrivialen Charaktere. Die mittlere Kollisionszahl des Spektralmaßes ist also `c̄ ≤ J′s/b = (C/2)(1 + 1/q)` im Fenster. Wegen `c(a) ≥ 1` folgt `s ≥ 2b/(q²+q)`.

*Beweis.* Parseval je Richtung auf `L/⟨e_i − e_j⟩` und Summe über die Richtungen. `Σ_ℓ (m_ℓ − m̄)² ≤ Σ_ℓ (m_ℓ−1)² ≤ (q−1)s` je Richtung. Der Quotient ist `≤ J′s/b`, weil `(1+σ)(1 − σ/(q−1)) ≥ 1` für `σ = s/b ≤ q − 2`. ∎

**Einordnung, ehrlich.**
- B5 ist die Rechnung hinter Nr. 78 (dort für `F_q`-lineare Hüllen, mit demselben Ergebnis `2b/(q²+q)`), hier für jede abelsche Gruppe. Neu ist daran nichts Wesentliches.
- B1 steht meines Wissens nicht in der Kette. B1 mit Parseval gibt ohne Körper und ohne Rangbegriff: Mindestens `|T|(|L|−|T|)/s² ≈ q⁵/C²` Frequenzen sind aktiv. Für periodische Mengen vom Index `q^r` heißt das `C ≳ q^{(5−r)/2}`, bei `r = 4` also dieselbe Ordnung `√q` wie in Satz K4 (dort für Arrays vom Korang 4). Ich habe nicht geprüft, ob B1 in den Quellnotizen zu K4 oder Z-T robust schon steht.
- B3 ist eine robuste Form für Index `≤ q³`: Eine Fenstermenge ist nicht nur nicht periodisch, sie ist von jeder solchen periodischen Menge die halbe Menge entfernt. Bei Index `q⁴` gibt B3 nur für `C < ½` etwas, also nichts.

### 3.3 Rechnung

Teil 3 von `check.py`. Bei `q = 3` hat das Hüllenmodell genau 81 kleinste blockierende Mengen, alle mit 13 Punkten, also `s_min = 4` wie in Nr. 59. Eine zweite Aufzählung (Tiefensuche) gibt dieselbe Zahl. Für alle 81 Mengen gilt B1, und der größte Wert von `|F(a)|/s` ist genau 1. B1 ist dort also scharf. Bei `q = 5` halten B1 und B2 an vier gierig erzeugten blockierenden Mengen (`s ≈ 580`, fern vom Fenster). Das prüft nur die Ungleichungen.

### 3.4 Wo es hängt

Eine Fenstermenge im Hüllenmodell hat zwei Gesichter:

1. **Sie ist global pseudozufällig.** Alle Charaktersummen sind `≤ (C/q²)·|T|` (B1), sie ist auf den Nebenklassen jeder Untergruppe bis Index `q³` gleichverteilt (B2, B3), und ihre additive Energie liegt bis auf den Faktor `1 + O(C²/q³)` am Minimum.
2. **Sie ist entlang der Wurzelgeraden extrem unzufällig.** Eine Zufallsmenge der Dichte `1/q` hätte rund `J′b/2` kollineare Paare, die Fenstermenge hat höchstens `(C/4)(q+1)·b`, also einen Anteil `C/q` davon. Im Spektrum heißt das nach B5: Die Masse liegt auf Frequenzen mit `c(a) = O(C)`. Unter allen Frequenzen ist das bis auf Polynomfaktoren ein Anteil `e^{−q}`.

Ein Widerspruch zwischen (1) und (2) wäre Z-T für lineare Hüllen. Er ist nicht da:

- B1–B5 benutzen von `T` nur `Σ_ℓ (m_ℓ − 1) = s` je Richtung und `|T|`. Die Zweiwertigkeit `f² = f` geht nur über Parseval ein. Die gebrochene Lösung `f ≡ 1/q` erfüllt B1–B5 mit `s = 0`.
- Die naheliegende Stufe darüber ist die Faltungsidentität `(|L| − 2|T|)·F(a) = Σ_{b ≁ 0, b ≁ a} F(b)F(a−b)`. Mit B1 verlangt sie für jede Frequenz mit `|F(a)| ≥ s/2` mindestens etwa `q³/(2C)` Zerlegungen `a = b + (a−b)` im Träger. Die fast injektiven Frequenzen sind dafür zahlreich genug. Mit Cauchy–Schwarz kommt man nicht weiter.
- Die schweren Geraden sind für globale Charaktere unsichtbar. Auf Nebenklassen von Untergruppen, die eine Wurzelrichtung enthalten, sagt B2 nur, was die ersten Momente ohnehin sagen.

**Genaue Hängestelle.** Es fehlt eine Ungleichung dritter oder vierter Ordnung für 0/1-Funktionen, deren Spektralmasse auf den Frequenzen mit `c(a) ≤ K` liegt. Die Sup-Schranke B1 und die Massenverteilung B5 legen zusammen keine solche fest.

**Kleinste prüfbare Teilfrage (B-T, ohne Arrays, ohne Geraden).** Gibt es für festes `C` und große `q` eine Menge `T ⊆ L` mit `|T| = (1 + o(1))·b`, deren nichttriviale Charaktersummen alle `≤ C|T|/q²` sind und deren Spektralmaß mittlere Kollisionszahl `≤ C` hat? Die Blockierbedingung ist hier gestrichen, es bleiben nur ihre beiden globalen Folgen.
- Ein **Nein** mit Beweis gäbe Z-T für lineare Hüllen, und der Beweis müsste `f² = f` wirklich benutzen.
- Ein **Ja** zeigt, dass die Blockierbedingung punktweise gebraucht wird und B1, B5 als Hebel ausscheiden.
- Ich kenne die Antwort nicht. Die einzelne Hyperebene erfüllt die zweite Bedingung mit `c̄ = 1` und verletzt die erste maximal.

## 4. Geprüft und verworfen

Alle vier Punkte sind eigene Rechnungen, nicht gegengelesen.

1. **Hyperkontraktivität und Stufenungleichungen** (die Hoffnung aus [`R3_TQ_IDEEN_KORRELATION_FABLE.md`](R3_TQ_IDEEN_KORRELATION_FABLE.md), Ansatz 1). Für geradeneinfaches `S` und `f = 1_S` mit Dichte `α = |S|/q^n ≈ q^{−2}` gilt für die Stufengewichte `W_w` die Identität `Σ_{j≥0} (j+1)·W_{q−j} = 2α/q − (q+1)α² + W_n` (aus `Σ_w W_w = α` und `Σ_w λ_w W_w = 0` mit `λ_w = n(q−1) − qw`). Die rechte Seite ist `(1 − 1/q − O(C/q²))·α/q + W_n`. Mit `W_n ≥ 0` wird also Masse `≳ α/q` auf den Stufen `q, q−1, …` gebraucht, das ist Ko-Stufe 2 und höher. Stufenungleichungen für dünne Mengen sind nur für Stufen `k ≲ ln(1/α) = 2 ln q` nichttrivial. Der Rauschoperator, der Stufe `q` noch sieht, hat `ρ = 1 − O(1/q)`. Dort liegt die hyperkontraktive Schranke nur um einen Faktor `1 − O(ln q / q)` unter der trivialen Norm, während die Masse auf den Stufen `≥ q` ohnehin um einen konstanten Faktor fällt. Sie schließt also nichts aus (Größenordnung, nicht im Einzelnen ausgerechnet). **Stelle:** falscher Bereich. Für `q > 2` gibt es auch keine Spiegelung hoher auf niedrige Stufen.
2. **Kantenisoperimetrie auf der Nabenmenge.** In der effizienten Welt erzeugen Wörter mit linear vielen `S`-Nachbarn wieder solche Wörter: Die Paare an einer Nabe müssen in schweren Flächen liegen, sonst reicht das Budget nicht. Das gibt eine Menge von höchstens `O(B/q)` Wörtern, in der jedes Wort einen festen Anteil seiner `q²` Nachbarn wieder in der Menge hat. Lindsey erlaubt bei Größe `q^{q−1}` aber Innengrad bis `(q−1)²`. **Stelle:** Die Menge ist zu groß, wie schon in Einkarte E3. Die Konstanten verschlechtern sich zudem in jedem Schritt.
3. **Entropie.** Für `X` gleichverteilt auf einem geradeneinfachen `S` gilt `Σ_{i<j} H(X_i, X_j | X_{Rest}) ≥ (1 − o(1))·ln q`, weil `m ln m ≥ m(m−1)·ln q/(q−1)` für `1 ≤ m ≤ q`. Die Summe der Entropiedefizite aller `q`-Projektionen ist also `≥ ln q − C/2 − o(1)`. Das ist die Paarbilanz mit konkaver Gewichtung und gibt nichts darüber hinaus. Der direkte Entropiebeweis der Kugelpackung über `H(W) ≤ n ln q` verliert sogar den Faktor `2 ln 2`. **Stelle:** Die Entropiefunktion des uniformen Matroids `U_{q,q+2}` ist über größeren Alphabeten realisierbar, Shannon-Ungleichungen sehen das Alphabet nicht.
4. **Monotonie in `t`.** `C_t := (CAN(t, t+2, q) − q^t)/q^{t−2}` wächst monoton in `t`, weil jede Schicht eines `(t+1)`-Arrays ein `t`-Array ist. Für geradeneinfache Arrays gibt die Paarbilanz bei `t = q + j` die Schranke `2q(q−1)(j+1)/((q+j+2)(q+j+1))`, also etwa `2(j+1)` für `j ≪ q` und etwa `q/2` bei `t = 2q`. **Stelle:** falsche Richtung. Große `C_{q+j}` sagen nichts über `C_q`. Eine Liftungleichung `C_{t+1} ≤ C_t + A` mit `A < 2` ist schon beim Schritt `q−1 → q` falsch.

Zwei Wege habe ich nur angesehen: Tijdemans Ersetzung für Faktorisierungen (endet bei Fast-Kachelungen an einer Identität modulo `p`) und die Turán-Sicht auf das Komplement (feste Muster geben Konstanten, das steht schon in `TQ-LOCHSCHNITT`).

## 5. Gegenrichtung

Eine Familie mit `d = O(Q)` habe ich nicht gefunden, und ich habe keinen belastbaren Grund für ihre Existenz. Es gibt nur ein Indiz dagegen. Es ist eine Einschätzung, kein Beweis.

- Fast perfekte Packungen dieser Güte entstehen nicht zufällig. Die gierige Zufallspackung mit Abstand 3 erreicht nur eine Dichte der Ordnung `ln q / q²` der Sollgröße. Eine billige Familie bräuchte Struktur.
- Die zwei üblichen Quellen von Struktur sind beweisbar zu teuer: Translationssymmetrie kleinen Korangs (Z-T bis Rang 7, im Hüllenmodell; dazu B3 als robuste Form bis Index `q³`) und Spaltensymmetrie (A2, A3, B4).
- Eine billige Familie müsste also zugleich hoch strukturiert, bis Rang 7 nicht periodisch und gegen jeden Spaltentausch fast vollständig asymmetrisch sein (A1). Ein solches Bauprinzip kenne ich nicht.

## 6. Was offen bleibt

- Lemma Z, (St) im Fenster und die Nabenarmut stehen unverändert.
- (A-T): Drei disjunkte Tausche bei `q = 4`, endliches Suchproblem.
- (B-T): die entkoppelte Frage im Hüllenmodell.
- Ob B1 in den Quellnotizen zu K4 oder Z-T robust schon vorkommt, habe ich nicht nachgesehen.
- Nichts in diesem Dokument ist gegengelesen. `THEOREMS.md`, `RUN_LOG.md` und `STATUS.md` habe ich auftragsgemäß nicht geändert.

## 7. Reproduktion

```
sha256sum -c scripts/fernziel/lemma_z_hebel/SHA256SUMS
python3 scripts/fernziel/lemma_z_hebel/check.py | diff - scripts/fernziel/lemma_z_hebel/out.txt
```

Beide Befehle ab Repo-Wurzel; der zweite gibt nichts aus, wenn die Ausgabe stimmt. Braucht `numpy` und `ortools` (gelaufen mit 2.5.3 und 9.15.6755). Die Ausgabe war bei drei Läufen byte-identisch. Eingaben sind vier Arrays aus dem Repo, die Pfade stehen im Skript.
