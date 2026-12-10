> **Claude-Antwort**
>
> - Modell: claude-fable-5-2
> - Datum: 10.12.2026, 22:57
> - Batch: Auftrag claude:msgbatch_01L8LB8sneTnJzzRCppGZhcZ, abgegeben 10.12.2026, 22:37, fertig 10.12.2026, 22:43
> - Eingelesene Dateien: speichert die Bridge nicht (siehe Abgabe-Meldung)
> - Tokens: Eingabe 61.587 · Ausgabe 59.581 (davon Denken 50.902)
> - Geschätzte Kosten (Batch, 50 % des Standardpreises, Stand 05.12.2026): ~1,44 US-$ (Eingabe 61.587 × 4 $/M, Ausgabe inkl. Denken 59.581 × 20 $/M; Preisstand 05.12.2026); Schätzung der Bridge, Anthropic liefert keine Kosten
> - Denkstufe: high (effort)
> - Datenregel: laut Anthropic kein Training; Batch: Eingabe und Ergebnis bis 29 Tage ab Abgabe gespeichert (markierte Inhalte bis 2 Jahre); kein ZDR
> - stop_reason: end_turn

---

# Gegenlese Hall-Transport H0/H1/Lift und simultane Schranke

**Ergebnis.**
- **Teilfrage 1:** H0, H1 (Schritte 1–5), die Dreibein-Kontrolle und die Lift-Konstruktion sind korrekt. Ich habe keinen Fehler gefunden, nur Präzisierungen.
- **Teilfrage 2:** Eine simultane Schranke `H = o(qE)` ist auf diesem Weg nicht zu haben. Neu bewiesen: `qE − H` ist exakt die Gesamtzahl gleichzeitig löschbarer Zeilen und höchstens die Kirschenzahl `K`. In jedem Array mit wenigen Kirschen ist also `H = (1 − o(1))qE`. Abbruchregel greift.
- **Teilfrage 3:** Die Obstruktion ist die reine Isolation (Zweig (W) der Punktbilanz). Prüfsteine für `q = 3, 4` stehen in §3.

Alles ist Handrechnung in einem Durchgang, kein Code. Die neuen Aussagen in §2 sind nicht gegengelesen.

## 1. Gegenlese

### 1.1 H0

**Status: Beweis (bestätigt).**
- Die Identität „minimale Kantenüberdeckung = Eckenzahl − ν" gilt für Graphen ohne isolierte Ecken (Gallai). Parallelkanten ändern weder ν noch das Minimum. Mit `2q` Ecken folgt `q + h`.
- `h ≥ 0` ist klar. `h ≤ e_Q` gilt, weil alle Kanten zusammen eine Überdeckung sind.

**Zwei Zusätze (Beweis):**
- Schärfer gilt `h ≤ e_Q − (Mehrfachgeraden-Überschuss der Richtung i in Q)`, weil eine minimale Überdeckung nur verschiedene Kanten braucht. Summiert: `H ≤ binom(q+1,2)·P₁ = qE − binom(q+1,2)·E₁`, mit `E₁ = (q+2)d − P₁`.
- Nach König ist `h` das größte `|R| + |C| − q` über leere Rechtecke `R × C` im `q×q`-Feld der `i`-Geraden von `Q`. Hall-Defekt heißt also: ein in Richtung `i` voller leerer Quader mit Seitensumme über `q`.

### 1.2 H1

**Status: Beweis (bestätigt, alle fünf Schritte).**

| Schritt | Urteil | Anmerkung |
|---|---|---|
| 1 (a) | bestätigt | Jeder Gitterpunkt liegt auf genau einer `i`-Geraden von `F`, und die ist belegt. |
| 1 (b) | bestätigt | Genauer: höchstens `a_F − 1 ≤ e_F` leere Gitterpunkte auf `ℓ`, jeder mit `2/t ≤ 1`. |
| 1 (c) | bestätigt | `x ∈ G_F` für `F = ℓ + L_j` genau dann, wenn die `j`-Gerade durch `x` belegt ist. Das sind `t(x) − 1` Flächen. Genauer `≤ 2(q−1)/q`. |
| 2 | bestätigt | Jedes `(F, i)` tritt in genau `q` geordneten Versuchen als Quelle auf, je mit Masse `v(F)/q`. Gesamt `2V`. |
| 3 | bestätigt | Die Überdeckung hat `q + h` Zeilen, jede I-Schicht enthält eine. Jede Zeile trägt im Versuch höchstens eine Marke. Summe `2E + 2H`. |
| 4 | bestätigt | Die Gruppierung `(G, p, i)` ist sauber: `F ≠ G` durch `ℓ_i(p)` legt `Q` und das geordnete Paar fest. Gruppenmasse `≤ 2` nach (c). Es gibt `2·Σ m_G` Gruppen, und `m_G ≤ 2e_G` für `m_G ≥ 2`. |
| 5 | bestätigt | `2V ≤ 2E + 2H + 8E`. |

Die Fensterfolgerung `H ≥ (1 − o(1))qB` und `H/(qE) ≥ 2/C − o(1)` stimmt.

**Kontrolle an K2 (Beweis, Handrechnung).** Für `S = {Σx = 0}`:
- Jede Würfelprojektion ist eine Diagonale, also `H = 0`.
- `V = (q−1)(q+1)qB` und `E = J(q−1)B`, also `V/E = 2q/(q+2) < 5`. H1 gilt.
- Die Konstante 5 lässt sich in keiner Ungleichung der Form `V ≤ H + κE` unter `2 − o(1)` drücken.

**Einordnung (Beweis).** Der Beweis benutzt zwei Dinge: (c) für gelöschte Marken und die triviale Schranke „Marke ≤ 1" für die `h` zusätzlichen behaltenen Zeilen. Der Inhalt von H1 ist also (c) plus Buchführung. Eine Kopplung über Würfelgrenzen enthält der Beweis nicht. Das wird in §2 scharf.

### 1.3 Dreibein-Kontrolle §4.1

**Status: Beweis (bestätigt).** Ich habe die drei Projektionsgraphen der Konstruktion aus LEMMA_Z §2.2 einzeln gerechnet:
- **Gemeinsame Richtung x** (Graph y gegen z): Die Spalten `y = 1..m` haben nur den Nachbarn `z = 0`. Also `h = m − 1`.
- **Gemeinsame Richtung y** (Graph x gegen z): Die Zeilen `x = 1..m` haben nur den Nachbarn `z = 0`. Also `h = m − 1`.
- **Gemeinsame Richtung z** (Graph x gegen y): Ein Doppelstern mit Zentren `x = a_1` und `y = 0`, die `2m` Ecken tragen ein größtes Matching der Größe 2. Also `h = m − 2`.

Summe `3e_Q − 1`. Der eine eingesparte Defekt gehört zum gemeinsamen Punkt von `F′` und `F″`.

### 1.4 Lift §4.3

**Status: Beweis (bestätigt).**
- **Basis T:** `|T| = q² + 2`. Nur die drei Geraden durch den Ursprung verlieren ihren Punkt, jede bekommt Ersatz. In der Schicht `c = 0` haben `a = 0` und `a = −1` beide nur den Nachbarn `b = 1`. Das braucht `q ≥ 3`. Der Defekt ist genau 1, weil der Schichtüberschuss 1 ist. Die Schicht `c = 1` enthält die ganze Diagonale `a + b = −1`.
- **Linienüberdeckung des Lifts:** Eine Koordinate der Gruppe `r` durchläuft alle Werte von `σ_r`. Das ist eine Achsengerade von `T`.
- **Größe:** `|A| = (q²+2)q^{k−3} = B + 2B/q²`.
- **Verschiedene Gruppen:** Die Fläche ist eine verschobene Kopie der Schicht von `T` zur dritten Summe `γ`. Defekt 1 genau für `γ = 0`, das sind `q^{k−3}` Flächen je Achsenpaar. Dafür muss die dritte Gruppe nichtleer sein.
- **Gleiche Gruppe:** Eine nichtleere Vereinigung von Summendiagonalen, Defekt 0.
- **Formel:** `H(A) = (s₁s₂ + s₁s₃ + s₂s₃)q^{k−3}`, Quotient gegen `binom(k,2)δ` geht gegen `1/3`.

Auch §4.2 stimmt: `H = Σ_i H(A_i)`, und `Σ_i δ_i = P₁`.

## 2. Simultane Schranke

### 2.1 Lemma H2: der Hall-Defekt misst fehlende Kirschen

**Definition.** Eine **Kirsche** ist ein Tripel `(p, F, G)`: `p ∈ S`, `F ≠ G` Nichtsingleton-Flächen durch `p` mit genau einer gemeinsamen Richtung. Mit `Γ_p` aus SATZ_E §5 ist

`K = Σ_{p∈S} Σ_i binom(deg_p(i), 2)`.

Für ein Würfel-Paar `(Q; {I,K})` sei `τ = e_Q − h` die Höchstzahl gleichzeitig löschbarer Zeilen (H0), und `T = Σ τ` über alle Würfel und ungeordneten Paare.

**Lemma H2. Status: Beweis (neu, nicht gegengelesen).** Für jede echte Menge gilt

1. `H = qE − T` exakt.
2. `T ≤ K`, also **`H ≥ qE − K`**.
3. `T ≥ K/m*` mit `m* = max_F m_F`; insbesondere `T = 0` genau dann, wenn `K = 0`.

**Beweis.**
1. Das ist H0, summiert, mit `3·Σ_Q e_Q = qE`.
2. Sei `D` eine löschbare Zeilenmenge in `(Q; I, K)`. Jedes `p ∈ D` liegt in einer I-Schicht und einer K-Schicht, die je eine weitere Zeile behalten. Beide sind Nichtsingletons, also ist `(p, F, G)` eine Kirsche. Eine Kirsche bestimmt `Q` und `{I,K}` eindeutig. Also ist `τ` höchstens die Zahl der Kirschen dieses Versuchs.
3. Die Kirschen eines Versuchs sind Kanten des bipartiten Multigraphen, deren beide Enden Grad `≥ 2` haben. Ein Matching aus solchen Kanten ist löschbar, weil jedes Ende eine weitere Kante behält. Nach Königs Kantenfärbungssatz gibt es ein Matching der Größe (Kirschenzahl)/(Maximalgrad), und der Maximalgrad ist höchstens `m*`. ∎

**Kontrollen (Beweis, Handrechnung).**
- **Dreibein:** eine Kirsche (der gemeinsame Punkt von `F′`, `F″`), `Σh = 3e_Q − 1`. Gleichheit in 2.
- **Dreibein-Variante mit `a_0 ∉ {a_s}` statt des gemeinsamen Punkts:** keine Kirsche, `Σh = 3e_Q`. Diese Variante habe ich nur überschlagen. **Status: Skizze.**
- **K2:** `H = 0`, `T = qE`, `K = qE·q/(q−1)`.
- **`S = [q]^n`:** `H = 0`, `K/(qE) = q²/(q²−1)`.

### 2.2 Folgen

**Status: Beweis.**

**(F1) H1 ist eine Kirschenungleichung.** H1 ist gleichwertig zu `V + T ≤ (q+5)E`. Trivial gilt schon `V ≤ X ≤ Σ_F min(a_F,b_F)(m_F−1) ≤ qE`. H1 sagt also nur dort etwas Neues, wo `T > 5E` ist, das heißt an Punkten mit vielen Nichtsingleton-Flächen durch dieselbe Gerade.

**(F2) Der „erzwungene Hall-Defekt" ist der Normalzustand.** `H ≥ qE − K` gilt für alle Arrays, unabhängig vom Wert `V`. Die Fensterfolgerung `H/(qE) ≥ 2/C − o(1)` ist in jedem kirscharmen Array von selbst erfüllt, mit `H/(qE) = 1 − o(1)`. `H` misst Punktteilung zwischen Nichtsingleton-Flächen, nicht die Reinheit der Gitter.

**(F3) Nabenform.** Mit `Δ_p = max_i deg_p(i)` und `Σ_p j(p) = Σ_{m_F≥2} m_F ≤ 2E` gilt

`qE − H ≤ K ≤ Σ_p (Δ_p − 1)·j(p)`.

Für jedes `σ` und die Naben `N_σ` aus SATZ_E §5 folgt `H ≥ (1 − 2σ)qE − q·Σ_{p∈N_σ} j(p)`. Eine Schranke `H = o(qE)` verlangt also, dass das `j`-gewichtete Mittel von `Δ_p − 1` mindestens `(½ − o(1))q` ist. Fast alle Inzidenzen müssten an Punkten liegen, durch die eine Gerade mit mindestens etwa `q/2` Nichtsingleton-Flächen geht (Bündel wie in LEMMA_Z §1.5). Solche Paare `(p, i)` gibt es höchstens `8E/q`.

**(F4) Fenster.** Bei `d = cB/q²` gibt H1 mit K3′: `T ≤ (1 − 2/c + o(1))qE`. Ein Widerspruch bräuchte `T ≥ (1 − o(1))qE`. H1 beschränkt die Löschbarkeit von oben, und nichts in der Lesebasis erzwingt sie von unten.

**(F5) Profile.** Im Kandidaten `𝔓_k` (jeder Punkt in `k` schweren Flächen) ist `K ≤ binom(k,2)|S|`, also `H ≥ qE − O(B)` und `H/(qE) = 1 − O(1/q)`, sobald `E = Ω(B)`. Bei reiner Isolation (`Γ_p` ein Matching für alle `p`) ist `K = 0`, `E₁ = 0` und `H = qE` exakt; H1 lautet dort `V ≤ (q+5)E` und ist schwächer als die triviale Schranke.

### 2.3 Farbformulierung, T′, K3′

- **Farbformulierung. Status: Beweis (Übersetzung).** In einer 2-Fläche `P` von `A_i` ist `τ` die Zahl der Punkte, die man samt Farben streichen kann, ohne eine Zeile oder Spalte von `P` zu leeren. Das ist nur an Punkten möglich, deren Zeile und Spalte je einen weiteren `S`-Punkt tragen. Die Farbbedingung 2 kommt in `h` nicht vor. Die Kopplung zwischen den `A_i` ist genau die Kirschenzählung an gemeinsamen Punkten.
- **T′. Status: Skizze (Einordnung).** T′ verlangt im Fenster einen Träger `≳ qB/C`, also verstreute Gitter. Das drückt in dieselbe Richtung wie wenige Kirschen und liefert keine untere Schranke für `K` oder `T`.
- **K3′. Status: Beweis.** K3′ ist eine Identität. Sie geht nur über `V` in (F4) ein.

### 2.4 Abbruch

**Status der Zielaussage „`H = o(qE)` im billigen Fenster":**
- Als Aussage ist sie weder bewiesen noch widerlegt. Wegen H1 ist sie gleichwertig damit, dass das Fenster asymptotisch leer ist.
- Als eigenständiger Hebel ist sie **widerlegt** (Lemma H2): Jeder Beweis müsste `K ≥ (1 − o(1))qE` aus Billigkeit herleiten. Das ist in allen isolationsartigen Profilen falsch, und diese Profile schließt die Lesebasis nur bis zu einer Konstante aus (SATZ_E §5 nennt für reine Isolation die Konstante 8).

Die Schranke für `H` ist damit `Θ(qE)`, in kirscharmen Arrays sogar `(1 − o(1))qE`. Das ist der Abbruchfall der Auftragsregel und das „frühe Scheitern" aus der Bestandsaufnahme §3 (Bedarf und Kapazität beide `Θ(qB)`). Ich stoppe hier.

**Nicht geprüft:** Ob H1 oder H2 schon in der Kirschenungleichung Q1 von Satz Q stecken. Die Datei liegt nicht in der Lesebasis. Die Form „Wert + Kirschenterm ≤ Überschuss" legt Verwandtschaft nahe. **Status: Vermutung.**

### 2.5 Der Lift gegen die Farbbedingung

Nach (F2) ist der hohe Hall-Defekt des Lifts kein Indiz für oder gegen Realisierbarkeit. Zwei Folgerungen aus abgenommenen Sätzen:

- **Einfarbig. Status: Beweis (aus Satz O).** Eine Färbung mit `|C(a)| = 1` gäbe `d = δ = 2q^{q−2}`. Für `q ≥ 48559` widerspricht das Satz O. Jede Menge `S` über dem Lift hat dort mindestens `1,01·q^{q−2}` Mehrfachgeraden-Überschuss in Richtung `i`.
- **Affin, `q` prim. Status: Beweis (aus Satz K4′).** Ist `C(a) = μ(a) + D(σ(a))` mit linearem `μ`, so ist `S` periodisch vom Korang 4, also `d ≥ (√(2q) − o(1))q^{q−2}`. Das liegt außerhalb des Fensters.
- **Allgemeine Färbungen: offen.** Die meisten 2-Flächen von `A` sind einzelne Diagonalen und müssen alle `q` Farben tragen. Das ist das Ausgangsproblem in der Unterklasse `S ⊆ A × [q]`. Ich habe keine Schranke.

## 3. Obstruktion und Prüfsteine

**Obstruktion (Beweis: H2 mit F5).** Jede Schranke `H = o(qE)` bricht an Arrays mit `K = o(qE)`. Der Extremfall ist reine Isolation: geradeneinfach, die Nichtsingleton-Flächen durch jeden Punkt paarweise ohne gemeinsame Richtung. Dort ist `H = qE` exakt und H1 leer. Das ist Zweig (W) aus SATZ_E §5. Der Hall-Transport kann höchstens Zweig (N) belasten, dort über (c).

**Prüfsteine für `q = 3, 4`** (Vorschläge; nichts davon gerechnet):

1. **Identitätsprüfung.** An `CA(33;3,5,3)`, den `CA(·;4,6,4)`-Arrays, K2 und am Dreibein-Würfel `H, T, K, E₁, V, E` ausgeben und prüfen:
   - `H = qE − T`
   - `K/m* ≤ T ≤ K`
   - `H ≤ qE − binom(q+1,2)E₁`
   - `V ≤ H + 5E`

   Eine Verletzung von `T ≤ K` widerlegt H2.
2. **Isolation.** SAT/ILP: das kleinste `d` unter `K = 0`, dann unter `K ≤ κE` für kleine `κ`, gegen das freie Minimum. Die Zahlen `2419/340` und `41 500/4250` aus SATZ_E §7 geben nur das mittlere `j(p)`, nicht `K`. `K` ist dort zu messen.
3. **Lift-Färbung.**
   - Bei `q = 3` (Gruppen 2,1,1) ist `|A| = 33`. Diese Zahl führt die Abnahmeliste Nr. 14 als Größe eines echten Arrays. Frage: Gibt es eine einfarbige Färbung, also ein `CA(33;3,5,3)` mit `π_{−i}(S) = A`?
   - Bei `q = 4` (Gruppen 2,2,1, über `Z₄` und über `Z₂²`) ist `|A| = 288`: das Minimum von `Σ|C(a)|` bestimmen. Der Wert liegt unter den Arraygrößen 328 und 340 der Abnahmeliste, eine einfarbige Lösung wäre also überraschend.

   Beides sind endliche Befunde ohne Aussage über `q → ∞`.

## 4. Tabelle

| Teilfrage | Ergebnis | Status | was fehlt |
|---|---|---|---|
| 1, H0 | bestätigt; Zusätze `h ≤ e_Q − e_i(Q)` und Rechteckform | Beweis | – |
| 1, H1 Schritte 1–5 | bestätigt; (b) mit `a_F − 1`, (c) mit `2(q−1)/q`; K2 zeigt `κ ≥ 2 − o(1)` | Beweis | Code-Gegenprobe (Prüfstein 1) |
| 1, Gehalt von H1 | (c) plus Buchführung, keine Kopplung über Würfel | Beweis | – |
| 1, Dreibein §4.1 | `h = m−1, m−1, m−2` | Beweis | – |
| 1, Lift §4.3 | Linienüberdeckung, `|A|`, `H(A)`, Grenzwert `1/3` korrekt; braucht `q ≥ 3` | Beweis | – |
| 2, Lemma H2 | `H = qE − T`, `K/m* ≤ T ≤ K`, also `H ≥ qE − K` | Beweis (neu) | Gegenlese ChatGPT mit Code |
| 2, H1 umgeschrieben | `V + T ≤ (q+5)E`; im Fenster `T ≤ (1 − 2/c + o(1))qE` | Beweis | – |
| 2, Nabenform | `H = o(qE)` erzwingt Bündel an fast allen Inzidenzen | Beweis | – |
| 2, Ziel `H = o(qE)` | als Hebel widerlegt; als Aussage gleichwertig zur Fensterleere | Hebel: widerlegt; Aussage: Vermutung | ein Argument gegen Zweig (W) |
| 2, Lift-Färbung | einfarbig ausgeschlossen ab `q ≥ 48559`; affin (`q` prim) kostet `≥ √(2q)·q^{q−2}` | Beweis (aus O, K4′) | allgemeine Färbung |
| 2, Verhältnis zu Q1 | vermutlich verwandt | Vermutung | Abgleich mit DICHOTOMIE_FABLE |
| 3, Obstruktion | reine Isolation: `K = 0`, `H = qE`, H1 leer | Beweis | – |
| 3, Prüfsteine | Identitäten; `min d` unter `K = 0`; Lift-Färbung `q = 3, 4` | Vorschlag | Rechnung |

**Tragende Stellen für die Gegenlese:**
1. **H2, Schritt 2:** Jede gelöschte Zeile ist eine Kirsche, und die Zuordnung Kirsche → `(Q, {I,K})` ist injektiv.
2. **H2, Schritt 3:** Ein Matching aus Kirschenkanten ist löschbar; König auf den Multigraphen mit Maximalgrad `≤ m*`.
3. **Summenidentität** `3·Σ_Q e_Q = qE` und die Zählung `K = Σ_p Σ_i binom(deg_p(i), 2)`.
4. **K2-Kontrolle:** `H = 0`, `V/E = 2q/(q+2)`.
5. **F5:** `K ≤ binom(k,2)|S|` in `𝔓_k`.

**Empfehlung.** M1 in der Hall-Fassung schließen: H1 als korrekte Kirschenungleichung ablegen, H2 als Grund, warum `H` den Wert nicht sieht. Ein Transportgesetz, das Zweig (W) trifft, muss Gitterzellen verfolgen (Typ der Zellen fremder Flächen), nicht Zeilen; das leistet H1 nicht.
