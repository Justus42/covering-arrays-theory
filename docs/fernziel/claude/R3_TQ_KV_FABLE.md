> **Claude-Antwort**
>
> - Modell: claude-fable-5-2
> - Datum: 11.12.2026, 08:04
> - Batch: Auftrag claude:msgbatch_01ERquLmwNFK6MgwJgpEnhMc, abgegeben 11.12.2026, 07:11, fertig 11.12.2026, 07:22
> - Eingelesene Dateien: speichert die Bridge nicht (siehe Abgabe-Meldung)
> - Tokens: Eingabe 57.518 · Ausgabe 73.703 (davon Denken 63.045)
> - Geschätzte Kosten (Batch, 50 % des Standardpreises, Stand 05.12.2026): ~1,70 US-$ (Eingabe 57.518 × 4 $/M, Ausgabe inkl. Denken 73.703 × 20 $/M; Preisstand 05.12.2026); Schätzung der Bridge, Anthropic liefert keine Kosten
> - Denkstufe: high (effort)
> - Datenregel: laut Anthropic kein Training; Batch: Eingabe und Ergebnis bis 29 Tage ab Abgabe gespeichert (markierte Inhalte bis 2 Jahre); kein ZDR
> - stop_reason: end_turn

---

# Gegenlese KV1/KV-A und Angriff auf KV-H

**Ergebnis.**
- **Teilfrage 1:** KV1, die Bilanz `h = V_T + q(s − P₁^T)`, KV-H ⇒ Lemma Z und die notwendige Bedingung in KV-A sind korrekt. Ich habe keinen Fehler gefunden, nur Präzisierungen.
- **Teilfrage 2:** KV-H ist nicht bewiesen. Alle vier geprüften Routen enden in derselben Größe `Q(T) = Σ_F (m_F−1)²`. Ohne Zusatzannahme über die Flächengrößen folgt nur `h ≤ (½+o(1))·q³s`. Die Abbruchregel greift.
- **Beifang (neu, Beweis):** Der Rang-4-Pilot ist entschieden: bei `δ = O(1)` bleiben höchstens `O(q²)` Quotientenpunkte unbedeckt. Ein periodisches Gegenmodell braucht Rang mindestens 5.
- **Teilfrage 3:** Kein Gegenmodell. Ich gebe das notwendige Profil und zwei schwächere Mehrfarbziele (KV-P, KV-2) an, die für Lemma Z reichen.

Alles ist Handrechnung in einem Durchgang, kein Code. Die neuen Aussagen in §2 und §3 sind nicht gegengelesen.

Bezeichnungen: `n = k = q+1`, `J′ = binom(q+1,2)`, `N(x) = |B₁(x) ∩ T|`, `m_F = |T ∩ F|`, `H(T) = [q]^k ∖ N₁(T)`.

## 1. Gegenlese

| Stelle | Urteil | Anmerkung |
|---|---|---|
| `A` trifft jede Gerade, `Σ_ℓ(|A∩ℓ|−1) = δ` | bestätigt (Beweis) | Das Urbild einer Geraden ist eine 2-Fläche von `S`. Je Orientierung gibt es `q^q = B` Geraden. |
| `|P| ≥ B − d − 2qδ ≥ B − (2q+1)d` | bestätigt (Beweis) | Höchstens `2δ` Punkte je Orientierung auf Nichtsingleton-Geraden, höchstens `d−δ` mehrfache Fasern. `B+δ−2(q+1)δ−(d−δ) = B−d−2qδ`. |
| `T_a` lochfrei, `Σ s_a = d`, Ball `= q²` | bestätigt (Beweis) | Eine 2-Fläche von `[q]^k` zusammen mit `x_i = a` ist eine 2-Fläche von `[q]^{q+2}`. |
| `z ∈ P` liegt in `H_a` für fremde Farben; Schnittformel | bestätigt (Beweis) | Schärfer gilt `P ∩ N₁(T_a) = P ∩ T_a` für jede Farbe. |
| `h_a ≥ (q−1)b − (2q+1)d − s_a`; Kern für `αq` Farben | bestätigt (Beweis) | – |
| Bilanz `h = V_T + q(s − P₁^T)`, `0 ≤ P₁^T ≤ ks` | bestätigt (Beweis) | `Σ_{x∉T} t = qL − k|T|` und `k(q−1) = q²−1`. |
| `V_T ≤ q·J′·s` | bestätigt (Beweis) | `ab − m ≤ q(m−1)` gilt auch für `m > q`. |
| KV-H ⇒ Lemma Z; Formel `d ≥ (q−1)b/(qM+2q+1+1/q)` | bestätigt (Beweis) | Minimale Farbe hat `s_a ≤ d/q`. Die drei Skalierungsfälle stimmen. |
| KV-A: `|P| ≤ I + k(b−I)`, `|C∩P| ≤ (b+(2q+1)d)/q` | bestätigt (Beweis) | Eine Gerade mit einem `P`-Punkt enthält keinen weiteren `A`-Punkt, also höchstens `k` `P`-Punkte im Ball um `z ∉ P`. |
| `Σ r_a ≤ (2q+2)d`, Markov | bestätigt (Beweis) | Mehr als `q/3` Farben sind in beiden Größen gut. |
| `h ≤ q²|C∖T|`; Kontrolle `δ = 0 ⇒ h = 0` | bestätigt (Beweis) | – |

**Präzisierungen.**
- **`P₁^T ≥ 0` ist dort verlustreich, wo es zählt (Beweis).** Bei schweren Flächen in Permutationslage ist `P₁^T` nahe `ks`, der Term `q(s − P₁^T)` also etwa `−q²s`. Die scharfe Form steht in Lemma N.
- **Gate an den Arrays (Beweis, Arithmetik).** An `CA(340;4,6,4)` ist `(q−1)b = 192` und `(2q+1)d = 756`. An `CA(4250;5,7,5)` sind es `2500` und `12 375`. Die Größenschranken aus KV1 sind dort leer. Messbar sind nur die Inklusionen `P∖T_a ⊆ H_a` und `P ∩ N₁(T_a) = P ∩ T_a`.
- **KV-A bei `q = 6` (Beweis mit Literatur).** Für `q = 6` gibt es keinen 1-perfekten Code in `[6]^7`. Ein solcher Code wäre ein MDS-Code mit Abstand 3; `q−3`-faches Verkürzen gäbe einen `(4, q², 3)`-Code, also zwei orthogonale lateinische Quadrate der Ordnung 6 (Tarry). KV-A ist dort leer, KV-H nicht.
- **Vergleichsmaßstab für KV-A (Beweis).** Über alle Translate eines festen perfekten Codes gemittelt ist `|T ∩ (C+v)| = |T|/q² ≈ b/q²`. Das offene Ziel `ω(b/q)` verlangt also den Faktor `ω(q)` über dem Mittel.

## 2. Stabilität

### 2.1 Lemma N: exakte Überdeckungsbilanz

**Status: Beweis (neu, nicht gegengelesen).** Für jedes `T ⊆ [q]^{q+1}` mit `|T| = b+s` gilt

`h(T) = Σ_x (N(x)−1)_+ − q²s`.

Ist `T` lochfrei, so gilt mit `Q(T) = Σ_F (m_F−1)²` (Summe über alle 2-Flächen)

`h(T) ≤ Q(T) − q(q−1)s/2`.

Gleichheit gilt genau dann, wenn `T` keine Paare im Abstand 1 hat und `N ≤ 2` überall gilt.

**Beweis.**
1. `Σ_x N(x) = q²(b+s) = q^{q+1} + q²s`. Die Zahl überdeckter Punkte ist `q^{q+1} − h`. Die Differenz ist `Σ(N−1)_+`.
2. `(N−1)_+ ≤ binom(N,2)`, und `Σ_x binom(N,2) = Σ_{Paare} |B(p) ∩ B(p′)|`. Bei Abstand 2 ist der Schnitt 2 Punkte groß, bei Abstand 1 genau `q` Punkte (die gemeinsame Gerade), sonst leer.
3. `Σ_F m_F(m_F−1)` zählt ein Paar im Abstand 2 mit Gewicht 2 und ein Paar im Abstand 1 mit Gewicht `2q`. Also `Σ_x binom(N,2) ≤ Σ_F m_F(m_F−1) = Q + J′s`.
4. `J′s − q²s = −q(q−1)s/2`. ∎

**Folgen (Beweis).**
- Im Fenster `s ≤ C₀b/q²` ist `q²s ≤ C₀b`. KV-H ist dort gleichwertig zu `Σ_x (N(x)−1)_+ = o(qb)`, also zu „fast keine Mehrfachüberdeckung“.
- Hinreichend für KV-H ist `Q(T) = o(qb)`. Ich nenne das **KV-Q**.
- Mit `m_F ≤ q` ist `Q ≤ (q−1)J′s`, also `h ≤ (q/2)(q²−q)s`. Das ist wieder `Θ(q³s)`.
- **Scheibenkorollar.** Für jede Koordinate `i` und jede Farbe `a` eines echten Arrays gilt
 `Q(T_a) ≥ (q−1)b − (2q+1)d − s_a + q(q−1)s_a/2`.
 Im billigen Fenster trägt also jede einzelne Scheibe `{x_i = a}` Flächenquadratmasse `(1 − O(C₀/q))·qb`.

### 2.2 Was `s ≤ C₀b/q²` lokal erzwingt und was nicht

**Status: Beweis.**
- Je Orientierung sind höchstens `s ≤ C₀b/q²` der `b` Flächen Nichtsingletons. Das ist ein Anteil `C₀/q²`.
- Die Zahl der Punkt-Flächen-Inzidenzen mit Nichtsingletons ist `Σ m_F ≤ 2J′s ≈ C₀b`. Ein Punkt liegt im Mittel in höchstens `(1+1/q)C₀` Nichtsingleton-Flächen.
- **„Minimaldistanz fast überall 3“ folgt daraus nicht.** Bei `C₀ ≥ 1` kann jeder Punkt einen Nachbarn im Abstand 2 haben. Fast überall Abstand 3 gilt erst bei `s = o(b/q²)`.
- Auch dann gibt das Packungsargument nur `h = o(q²b)`: Ein Abstand-3-Teilcode der Größe `b − o(b)` lässt `q²·o(b)` Punkte frei. Für `o(qb)` bräuchte man `s = o(b/q³)`, und dort ist die erste Momentenbilanz ohnehin ausreichend.
- Eine Edit-Stabilität `|C∖T| = o(b/q)` ist also nicht aus der Voraussetzung allein zu haben.

**Notwendiges Profil eines Gegenmodells (Beweis).** Ist `h ≥ c·qb` bei `s ≤ C₀b/q²`, so ist `Q ≥ c·qb`. Mit `ε = c/C₀` folgt

`Σ_{m_F−1 ≥ εq} (m_F−1)² ≥ Q − εq·J′s ≥ (c/2 − O(c/q))·qb`.

Ein konstanter Anteil der Quadratmasse liegt auf Flächen mit mindestens `(c/C₀)q` Punkten. Das ist die Klasse der wertvollen Flächen aus Lemma R, eine Dimension tiefer.

### 2.3 Lloyd- und Delsarte-Route

**Status: Beweis (Identitäten), neu, nicht gegengelesen.** Sei `μ_w = q^{−n}·Σ_{wt χ = w} |T̂(χ)|²` und `A₁` die mittlere Zahl von Nachbarn im Abstand 1.

1. Der Ball hat den Eigenwert `q(q−w)` auf Gewicht `w`. Er verschwindet bei `w = q` (Lloyd) und ist nur bei `w = q+1` negativ.
2. Aus `Σ_w K₁(w)μ_w = |T|A₁` mit `K₁(w) = q²−1−qw` folgt exakt

 `μ_{q+1} = Σ_{w=1}^{q−1} (q−w)μ_w + |T|(s/b − A₁)/q`.

3. Aus Parseval auf jeder Menge `U` von `q−1` Koordinaten folgt exakt

 `Σ_{w=1}^{q−1} binom(q+1−w, 2)·q^n μ_w = b·Q − J′s²`.

4. Wegen `q−w ≤ binom(q+1−w,2)` für `w ≤ q−1` ist `μ_{q+1} ≤ Q/q² + |T|s/(qb)`.

**Lesart.** Ein perfekter Code hat seine ganze Spektralmasse auf Gewicht `q`. Die Masse auf vollem Gewicht `q+1` und die Masse auf niedrigen Gewichten werden beide durch `Q` kontrolliert. Eingesetzt in `Σ(N−1)²` ergibt sich `h ≤ 3Q + O(qs)`. Das ist schlechter als Lemma N und enthält dieselbe Größe.

**Status der Route: als Hebel widerlegt.** Lloyd und Delsarte geben keine Schranke für `Q` selbst. Sie rechnen `Q` nur in Spektralmasse um.

### 2.4 Flache und periodische Klassen: der Rang-4-Pilot

**Satz Fl. Status: Beweis (neu, nicht gegengelesen).** Hat jede 2-Fläche von `T` höchstens `L` Punkte, so ist `Q ≤ (L−1)J′s` und

`h ≤ (q/2)·((L−1)(q+1) − (q−1))·s`, also `M(q) ≤ ((L−1)(q+1) − q + 1)/(2q) ≈ (L−2)/2`.

Für `L = 2` ist das `h ≤ qs`. Mit `L = o(q)` ist `M = o(q)`. Das ist keine Stabilität, sondern Lemma N mit einer Annahme. Ich werte es nicht als Erfolg im Sinn der Abbruchregel.

**Korollar Rang 4. Status: Beweis.** Sei `T = Λ^{−1}(W)` mit `W ⊆ F_q⁴`, `|W| = q²+δ`. Je Orientierung summieren sich die Überschüsse der `q²` Nebenklassen zu `δ`, also ist ihre Quadratsumme höchstens `δ²`. Daraus:

`|F_q⁴ ∖ (W + ∪_j F_q λ_j)| ≤ J′δ² − q(q−1)δ/2 = qδ·((q+1)δ − q + 1)/2`.

- Für `δ = O(1)` sind das `O(q²)` Punkte, nicht `Ω(q³)`. **Der Rang-4-Pilot kann kein Gegenmodell liefern.** `Ω(q³)` Löcher brauchen `δ = Ω(√q)`.
- Prüfwerte: `q = 5`, `δ = 1`: höchstens 5. `q = 5`, `δ = 2`: höchstens 40 (von 625 Punkten).
- Die Schranke braucht keine Lagebedingung an die Spalten.

**Kontrolle gegen Satz K4 (Skizze).** Für ein echtes periodisches `S` vom Korang 4 haben alle Scheiben denselben Überschuss `δ₄`. KV1 und das Korollar geben `q²(q−1) ≤ J′δ₄² + δ₄(3q²+3q+2)/2`, also `δ₄ ≥ (√2 − o(1))√q`. Das ist die Ordnung von K4 und K4′. Nicht geprüft habe ich, ob die Scheibenabbildung immer Rang 4 behält. Die Schranke braucht das nicht, weil Lemma N für jedes `T` gilt.

**Allgemeiner Rang (Beweis).** Bei Rang `r` ist `m_F − 1 ≤ δ_r`, und das Fenster erlaubt `δ_r ≤ C₀q^{r−4}`. Erst bei `r = 5` sind Flächen mit `Θ(q)` Punkten zulässig (`δ₅ ≤ C₀q`).

### 2.5 Mehrere Farben

Die volle gleichzeitige Struktur aller `q` Farben ist das Ausgangsproblem selbst: `S` ist der Graph der Färbung von `A`. Dazwischen liegen zwei Ziele, die schwächer sind als KV-H oder davon unabhängig.

**Strukturlemma. Status: Beweis.** Im billigen Fenster gilt für jede Koordinate `i`:
1. `P` hat höchstens einen Punkt je Gerade und `|P| ≥ qb − (2q+1)d`. `P` ist also bis auf einen Anteil `O(C₀/q)` ein lateinischer Hyperwürfel (MDS-Code mit Abstand 2).
2. Für jede Farbe ist `N₁(T_a) ∖ T_a` disjunkt zu `P`.
3. `P ∖ T_a ⊆ H(T_a)` hat Minimaldistanz 2 und Größe mindestens `(q−1)b − (2q+1)d − s_a`.

**KV-P (Packung in den Löchern). Status: Vermutung.** Für feste `C₀`, `K` und große `q` gibt es kein lochfreies `T` mit `s ≤ C₀b/q²`, dessen Lochmenge eine Teilmenge mit Minimaldistanz 2 und Größe mindestens `(q−1−K)b` enthält.
- **KV-P ⇒ Lemma Z. Status: Beweis.** Minimale Farbe wählen und Punkt 3 mit `K = 3C₀` anwenden.
- KV-H ⇒ KV-P ist trivial. KV-P kann gelten, wenn KV-H falsch ist.

**KV-2 (zwei fast perfekte Mengen). Status: Vermutung.** Es gibt `c > 0`, sodass für lochfreie `T, T′` mit Überschuss höchstens `C₀b/q²` und große `q` gilt: `|T′ ∩ H(T)| ≤ (1−c)b`.
- **KV-2 ⇒ Lemma Z. Status: Beweis.** Nach der Markov-Wahl aus KV-A gibt es für `q ≥ 6` zwei Farben `a ≠ a′` mit `s ≤ 3C₀b/q²` und `r_{a′} ≤ 6(q+1)C₀b/q²`. Dann ist `|T_{a′} ∩ H(T_a)| ≥ |T_{a′} ∩ P| ≥ b(1 − O(C₀/q))`.
- KV-2 folgt nicht aus KV-H, weil `b ≪ qb`. Es ist auch nicht stärker.
- Der exakte Fall ist die bekannte Tatsache: Jeder Punkt eines perfekten Codes `C′ ≠ C` liegt im Abstand genau 1 von `C`.

**Grenze. Status: Beweis für KV-P, Skizze für KV-2.**
- KV-P setzt `h ≥ (q−1−K)b` voraus, also nach Lemma N `Q ≥ (1 − o(1))·qb`.
- Für KV-2 gibt mein Paartest über `⟨N_T, 1_{T′}⟩` die Ordnung `√(Q·Q′) ≳ qb/2`. Ich habe ihn nicht sauber abgeschlossen, weil die Punkte von `T′` außerhalb `P` hohes `N_T` haben können.

In beiden Fällen fehlt wieder eine obere Schranke für `Q`. Die Mehrfarbziele sind logisch schwächer, aber ich habe aus ihnen keinen Faktor gewonnen.

### 2.6 Abbruch und genaue Stelle

**Status von KV-H:** weder bewiesen noch widerlegt. **Status der vier Routen als Hebel:** widerlegt. Die Routen sind Distanz-2-Paare (Lemma N), Lloyd/Delsarte (§2.3), Packung/Edit-Abstand (§2.2) und gemeinsame Löcher (§2.5).

**Die Stelle.** Lemma N macht `h` bis auf Verunreinigung gleich `Q − q(q−1)s/2`. Die Voraussetzung legt nur `Σ_F (m_F−1) = J′s` fest. Zwischen erstem und zweitem Moment der Flächengrößen steht nichts außer `m_F ≤ q`. KV-H ist damit im Fenster gleichwertig zu:

> Flächen mit `Θ(q)` Punkten in Permutationslage und reinem Gitter tragen in lochfreien `T ⊆ [q]^{q+1}` mit `s ≤ C₀b/q²` nur einen Anteil `o(1)` des Überschusses.

Das ist Lemma Z in der kritischen Dimension, ohne die Bedarfsseite. Zur Einordnung der Verkürzung:
- Der Bedarf steckt in KV1, und es gibt ein exaktes Vergleichsobjekt mit `h = 0`.
- Die Kapazitätsseite ist dadurch nicht kleiner geworden. Sie ist dieselbe Aussage über schwere Flächen wie in SATZ_E §6.
- Lokal gibt es kein Hindernis. Eine schwere Fläche mit `m` Punkten erzwingt in den `q−1` Nachbarwürfeln Überschuss `m−1`. Das ist derselbe Überschuss, in anderer Orientierung gezählt.

**Was fehlt, in einem Satz:** eine Ungleichung `Q(T) ≤ o(q)·J′s` für lochfreie `T` im Fenster, also ein Gesetz, das die Dichte `Θ(q^{−3})` schwerer Flächen unter allen Flächen verbietet.

**Literatur.** Die beiden arXiv-Nummern aus dem Prüfling kenne ich nicht: zu prüfen. Nach §2.3 müsste ein brauchbarer Tiling-Stabilitätssatz `Q` oder `Σ(N−1)_+` aus dem ersten Moment des Flächenüberschusses beschränken. Eine Diskrepanzschranke, die `Q` voraussetzt, hilft nicht.

## 3. Gegenmodell

Ich habe kein kurzes Array mit `s = O(b/q²)` und `h = Ω(qb)` gefunden.

**Geprüfte Bauversuche. Status: Skizze.**
- **Zwei perfekte Codes entlang einer Koordinate gemischt** (`C₁` auf `x₁ ∈ A`, `C₂` sonst). Unkorreliert entstehen `Θ(qb)` leere Flächen der Orientierungen `{1,j}`; die Reparatur kostet `Θ(b)` Punkte. Korreliert (`C₂` aus `C₁` durch Symbolpermutation) ist das Ergebnis wieder perfekt.
- **Unabhängig gewählte Schichtcodes** `D_u ⊆ [q]^q`. Die Löcher sind durch die Kollisionen auf Geraden beschränkt, und diese sind durch die Zahl leerer Geraden beschränkt. Es bleibt `h = O(q²s)`.
- **Vereinigungen von Nebenklassen des Hamming-Codes.** Je zwei Nebenklassen haben Abstand 1, also keine Löcher.

Alle drei scheitern am Profil aus §2.2: Schwere Flächen müssten in einem konstanten Anteil aller `J′` Orientierungen liegen, nicht nur in denen durch eine ausgezeichnete Koordinate.

**Umgelenkter Pilot (Vorschlag).** Rang 5 statt Rang 4:
- `W ⊆ F_q⁵`, `|W| = q³ + δ` mit `δ ≤ C₀q`, und `q+1` paarweise unabhängige Spalten.
- `W` trifft jede Nebenklasse jedes `U_ij`.
- Ziel: mindestens `c·q⁴` unbedeckte Punkte.

Notwendig nach Lemma N: In einem konstanten Anteil der Orientierungen gibt es eine Nebenklasse mit mindestens `(2c/C₀)q` Punkten von `W` („ein Haufen je Orientierung“). Das ist die Sternfrage aus Satz Ü und den Stern-Hindernissen, mit `q+1` statt `q+2` Spalten und einer Dimension mehr. Ob die dortigen Hindernisse übertragen, habe ich nicht geprüft.

**Vorhersagen für ChatGPT (endliche Prüfungen, keine Asymptotik).**
1. Lemma N als Gleichung an beliebigen `T`: `h = Σ(N−1)_+ − q²s`.
2. `[4]⁵`, `|T| = 65` lochfrei: `h ≤ 4` (aus `Q ≤ J′ = 10`).
3. Rang 4, `q = 5`: unbedeckt höchstens 5 bei `δ = 1`, höchstens 40 bei `δ = 2`.
4. An den Scheiben der beiden Arrays: `P ∩ N₁(T_a) = P ∩ T_a`, und `h_a ≤ Q(T_a) − q(q−1)s_a/2`.

## 4. Tabelle

| Teilfrage | Ergebnis | Status | was fehlt |
|---|---|---|---|
| 1, KV1 (Kern, Zählung, Lochschnitte, Farbwahl) | bestätigt | Beweis | – |
| 1, Bilanz `h = V_T + q(s−P₁^T)`, `h ≤ Θ(q³s)` | bestätigt; `P₁^T ≥ 0` verlustreich | Beweis | – |
| 1, KV-H ⇒ Lemma Z, Formel mit `M(q)` | bestätigt | Beweis | – |
| 1, KV-A notwendige Bedingung, Markov | bestätigt; bei `q = 6` leer | Beweis | – |
| 2, Lemma N | `h = Σ(N−1)_+ − q²s ≤ Q − q(q−1)s/2` | Beweis (neu) | Gegenlese |
| 2, Scheibenkorollar | `Q(T_a) ≥ (q−1)b − (2q+1)d − s_a + q(q−1)s_a/2` | Beweis (neu) | Gegenlese |
| 2, lokale Struktur | fast alle Flächen Singletons; Abstand 3 fast überall folgt nicht | Beweis | – |
| 2, Lloyd/Delsarte | `μ_{q+1} ≤ Q/q² + |T|s/(qb)`; `h ≤ 3Q + O(qs)` | Beweis (neu); Hebel widerlegt | Gegenlese |
| 2, Satz Fl, Rang 4 | `m_F ≤ L` ⇒ `M ≈ (L−2)/2`; Rang 4: unbedeckt `≤ qδ((q+1)δ−q+1)/2` | Beweis (neu) | Gegenlese, Rechnung |
| 2, KV-P, KV-2 | beide ⇒ Lemma Z | Implikation: Beweis; Aussagen: Vermutung | Schranke für `Q` |
| 2, KV-H | nicht erreicht; nur `h ≤ (½+o(1))q³s` | offen | `Q(T) ≤ o(q)·J′s` im Fenster |
| 2, KV-A Stabilität | nicht angegriffen | Vermutung | – |
| 3, Gegenmodell | keines; Rang 4 ausgeschlossen; Profil und Rang-5-Ziel | Bauversuche: Skizze | Rang-5-Pilot |

**Tragende Stellen für die Gegenlese:**
1. **Lemma N, Schritt 2–3:** `|B(p) ∩ B(p′)|` ist `q` bei Abstand 1 und 2 bei Abstand 2; die Gewichte in `Σ_F m_F(m_F−1)` sind `2q` und 2.
2. **Lemma N, Schritt 4:** `J′ − q² = −q(q−1)/2`.
3. **§2.3, Punkt 2:** `Σ_w (q−w)μ_w = |T|(1+A₁)/q` und `qμ₀ = |T|(1+s/b)/q`.
4. **§2.3, Punkt 3:** `Σ_{χ≠0, supp ⊆ U} |T̂(χ)|² = b·Q_U − s²`; ein Träger der Größe `w` liegt in `binom(q+1−w,2)` Mengen `U`.
5. **Korollar Rang 4:** Quadratsumme der Nebenklassenüberschüsse höchstens `δ²` je Orientierung, und `Q(T) = q^{q−3}·Q(W)`.
6. **KV-2 ⇒ Z:** `T_{a′} ∩ P ⊆ H(T_a)` für `a ≠ a′`, mit `|T_{a′} ∩ P| = |T_{a′}| − r_{a′}`.
7. **`q = 6`:** Verkürzen eines `(q+1, q^{q−1}, 3)`-Codes auf Länge 4.

**Empfehlung.**
- KV1 und die notwendige Bedingung in KV-A als korrekt ablegen.
- Den Rang-4-Pilot schließen und nur Rang 5 rechnen.
- KV-H im Manuskript als präzise Vermutung in der Form KV-Q führen (`Q(T) = o(qb)` im Fenster), mit Lemma N als Brücke.
- Ein weiterer Angriff muss an einer oberen Schranke für `Q` ansetzen. Ohne sie bleiben auch KV-P und KV-2 offen.
