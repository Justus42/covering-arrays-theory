# p = 11: Folgen von Nr. 348 für Ebenen der Ordnung 11 und MDS-Codes

21.12.2026 · Opus (Claude Code), Stufe high · Branch `claude/p11-folgen` · Basis `34cb4ab` · Code: [`scripts/fernziel/p11_folgen/`](../../scripts/fernziel/p11_folgen/) (`folgen.py`, `aufstieg.c`, `pruefe_aufstieg.py`, Ausgaben, `SHA256SUMS`). **Nicht gegengelesen.** THEOREMS, RUN_LOG, STATUS und FERNZIEL sind wie beauftragt unverändert.

**Ausgangspunkt.** Nr. 348 ([Volllauf](P11_VOLLLAUF_CLAUDE.md), Nachtrag 171): Jedes Netz der Ordnung 11 mit mindestens 7 Klassen, das ein zu `ℤ₁₁` isotopes 3-Teilnetz enthält, ist desarguessch. Ein solches 3-Teilnetz heißt hier **zyklisches Tripel**. Da 11 prim ist, ist „gruppenisotop“ dasselbe wie „zyklisch“.

Belegarten wie im Repo: **B** = Beweis im Text; **B-r** = Rechnung; **C** = Skizze oder Vermutung; Literaturmarken [V]/[A]/[Z]/[U] wie in [`DOSSIER_NETZE_PRIM_OPUS.md`](DOSSIER_NETZE_PRIM_OPUS.md).

---

# Teil 1: Ergebnis und Urteil

| Frage | Urteil | Belegart |
|---|---|---|
| 1. Gibt ein desarguesscher Zweierschnitt bei `p = 11` schon den Widerspruch? | **Ja**, für `t = 4, 5` und darüber hinaus für `t = 6, 7`. Damit hat jeder Zweierschnitt eines hypothetischen `(13, 11^t, 14−t)`-Codes, `4 ≤ t ≤ 7`, **kein** zyklisches Tripel (Satz F1). | `t = 4, 5`: B + Nr. 348 (B-r); `t = 6`: zusätzlich `R(11,10)` B-r; `t = 7`: `R(11,9)` B-r mit einem Programm |
| 2. „Kein zyklisches Tripel“ für eine Ebene der Ordnung 11 | Gleichwertig zu „nichtdesarguessch“. Eine nichtdesarguessche Ebene der Ordnung 11 hat **keine Elation**; jede Kollineation der Ordnung 11 fixiert genau eine Fahne (Satz F2). Ein Satz, der in jeder Ebene von Primzahlordnung ein zyklisches Tripel erzwingt, ist nicht bekannt. Bei `p = 11` wäre er mit Nr. 348 **gleichwertig** zur Eindeutigkeit der Ebene der Ordnung 11. | F2: B + Nr. 348; Elationsteil zweifach (Nr. 339 und Nr. 348) |
| 3. Kopplung im Code | **Nicht gefunden.** In `t+1` Spalten erzwingt die Kopplung nichts, für alle `p` (Satz K1). In `t+2` Spalten erzwingt sie bei `p = 7` Linearität (KKÖ). Hier eigens nachgerechnet: Fables nichtdesarguessches 4-Netz der Ordnung 7 mit zyklischem Tripel steigt zu keinem `(5, 7³, 3)`-Code auf, das desarguessche nur zu linearen. Bei `p = 11` ist diese Stufe offen. | K1: B, B-r; Aufstieg `p = 7`: B-r (ein Suchprogramm, Lösungen unabhängig geprüft) |
| 4. Literatur | Die allgemeine Form von Nr. 348 wurde **nicht gefunden**, weder als Satz noch als Vermutung. Der Teilfall „alle Quadrate auf `ℤ₁₁` basierend“ (Cliquen im Orthomorphismengraphen) ist wohl in Computersuchen enthalten, nicht verifiziert. | Literatur, begrenzt (Evans' Buch und Evans 2013 nicht im Volltext erreichbar) |

## 1. Frage 1: Ein desarguesscher Zweierschnitt genügt bei `p = 11`

### 1.1 Die Kette

Sei `C` ein Code `(13, 11^t, d)` mit `d = 14 − t`, also ein `OA(11^t; t, 13, 11)` mit Index 1, über einem beliebigen Alphabet. Ein Zweierschnitt hält `t−2` Spalten fest. Er ist ein Netz der Ordnung 11 mit `15 − t` Klassen.

Fable, Satz 3 (Nr. 333, B nach Gegenlese Dot K2–K5) verlangt:
- `p ≥ 7` prim, `t ≥ 3`, `d ≥ 4`,
- `p + 1 − d < (p+3)/2`, hier `t − 3 < 7`,
- `R(p, d+2)`.

Dann gilt: Ein Code mit einem desarguesschen Zweierschnitt ist linear. Nach Ball 2012 hat er Länge `≤ p + 1 = 12`, solange `t ≤ p` ist. Das widerspricht der Länge 13.

`folgen.py`, Teil A, wertet die Bedingungen für alle `t` aus:

| `t` | Klassen | `d` | `R(11, d+2)` | Belegstand von `R` | desarguesscher Zweierschnitt ⇒ Widerspruch |
|---|---|---|---|---|---|
| 4 | 11 | 10 | `R(11, 12)` | Segre bzw. Chen–Kaerlein; auch direkt Nr. 320 | **ja**, B |
| 5 | 10 | 9 | `R(11, 11)` | Segre (jeder 11-Bogen liegt auf einem Kegelschnitt); extern Steinke 2000 | **ja**, B |
| 6 | 9 | 8 | `R(11, 10)` | Fable §2.6, zwei Programme | **ja**, B mit B-r |
| 7 | 8 | 7 | `R(11, 9)` | Fable §2.6, **ein** Programm (`global.c`) | **ja**, B-r (ein Programm) |
| 8 | 7 | 6 | `R(11, 8)` | nicht gelaufen | offen |
| 9 | 6 | 5 | – | Lemma D greift nicht (`6 ≥ 7` falsch) | nein |

Für `t = 4, 5` ist die Antwort auf Frage 1 also ja. Das war im Kern schon bekannt (LW 335 §1: Chen–Kaerlein + Dür für `t = 4`, Steinke + KKÖ + Ball für `t = 5`). Neu ist nur die Verbindung mit Nr. 348.

### 1.2 Satz F1

**Satz F1.** Sei `4 ≤ t ≤ 7` und `C` ein `(13, 11^t, 14−t)`-Code über einem beliebigen Alphabet mit 11 Symbolen. Dann gilt für jeden Zweierschnitt `N` von `C`:

- **(a)** `N` ist kein Teilnetz von `AG(2, 11)`.
- **(b)** `N` hat kein zyklisches Tripel. In Codesprache heißt das: Für jede Menge `I` von `t−2` Spalten, jede Wertebelegung `a` auf `I` und je drei weitere Spalten `u, v, w` ist das lateinische Quadrat `(c_u, c_v) ↦ c_w` auf `{c ∈ C : c_I = a}` zu keiner Gruppentafel isotop.
- **(c)** Für `t = 4, 5` vervollständigt sich `N` zu einer affinen Ebene. Bei `t = 4` ist das die Defizienz 1, bei `t = 5` Bruck mit Defizienz 2 und `11 > 4`. Diese Ebene und ihre projektive Hülle sind nichtdesarguessch. Kein Tripel von Parallelklassen einer affinen Einschränkung dieser Hülle ist zyklisch (Satz F2).
- **(d)** Kein Dreierschnitt von `C` hat eine Ableitung mit zyklischem Tripel. Ein Dreierschnitt hat `16 − t` Spalten; bei `t = 4` ist er eine Laguerre-Ebene der Ordnung 11.

*Beweis.*
- (a) folgt aus §1.1.
- (b): Angenommen, `N` hat ein zyklisches Tripel. Wegen `15 − t ≥ 8` lässt es sich durch vier weitere Klassen zu einem 7-Teilnetz ergänzen. Dieses ist nach Nr. 348 desarguessch. Da `7 ≥ (11+1)/2`, ist nach Lemma LS (Rédei/Lovász–Schrijver, Dossier N1) auch `N` desarguessch, im Widerspruch zu (a). Statt Lemma LS geht auch Nr. 343.
- (c): Wäre die Hülle desarguessch, so auch `N`. Der Rest folgt aus Satz F2.
- (d): Eine Ableitung eines Dreierschnitts ist ein Zweierschnitt von `C`. □

Belegart:
- (a): für `t = 4, 5` B, für `t = 6` B mit B-r, für `t = 7` B-r (ein Programm).
- (b)–(d): zusätzlich Nr. 348, also B-r mit einem Suchprogramm. Die gefundenen Netze wurden unabhängig geprüft.

**Einordnung.**
- **Was F1 gewinnt.** Für `k ≥ 7` Klassen sind „hat ein zyklisches Tripel“ und „ist desarguessch“ nach Nr. 348 gleichwertig. Die Bedingung `N(11, 9)` aus [Fable §3](R4_MDS_PRIM_FABLE.md) wird also nicht schwächer, aber **lokal**: Statt einer globalen Einbettung genügt ein einziges gruppenisotopes Quadrat unter den `C(15−t, 3)` Tripeln eines einzigen Zweierschnitts. Das gilt für `t = 6` und `N(11, 9)`, ebenso für `t = 7` und `N(11, 8)`.
- **Grenzen.** Ab `t = 8` fehlt `R(11, 8)`. Bei `t = 9` (6 Klassen) helfen zyklische Tripel nicht: Die Evans/Pott-Netze (Nr. 347) sind nichtdesarguessch und haben zyklische Tripel.
- **Nebenbei für `p = 13`** (nur mit Nr. 343, ohne Analogon zu Nr. 348): Für `4 ≤ t ≤ 7` hat kein Zweierschnitt eines `(15, 13^t, 16−t)`-Codes zwei zyklische Tripel mit gemeinsamem Klassenpaar. Die Zweierschnitte haben dann `≥ 10 ≥ 9` Klassen. Belegart wie oben; `R(13, 11)` beruht auf einem Programm.

## 2. Frage 2: Was „kein zyklisches Tripel“ für eine Ebene der Ordnung 11 heißt

### 2.1 Zwei Lemmata, gültig für jede Primzahl `p`

**Lemma E (Elation ⇒ zyklische Tripel).** Sei `π` eine projektive Ebene der Ordnung `p` (prim) mit einer nichttrivialen Elation `σ`, Zentrum `V`, Achse `ℓ`. Dann ist für je zwei Punkte `B ≠ C` auf `ℓ ∖ {V}` das 3-Netz `{V, B, C}` der affinen Ebene `π^ℓ` zu `ℤ_p` isotop.

*Beweis.*
1. Die Gruppe `E` der `(V, ℓ)`-Elationen wirkt semiregulär auf den `p` affinen Punkten jeder Geraden durch `V`. Also teilt `|E|` die Zahl `p`, und mit `σ ≠ 1` folgt `E = ⟨σ⟩ ≅ ℤ_p`.
2. `E` fixiert jede Gerade durch `V` und jeden Punkt von `ℓ`. Eine Gerade durch `B` außer `ℓ` geht nicht durch `V` und wird daher von keiner nichttrivialen Elation festgehalten. Also wirkt `E` regulär auf den `p` affinen Geraden durch `B`, ebenso durch `C`.
3. Benenne die `B`-Geraden durch `g ↦ g(b₀)` und die `C`-Geraden durch `h ↦ h(c₀)`, mit `g, h ∈ E`.
4. Auf einer festen `V`-Geraden `v` ist die Zuordnung „`B`-Gerade ↦ `C`-Gerade durch denselben Punkt von `v`“ `E`-äquivariant. Daher ist das Quadrat `L(v, g) = g · φ(v)` mit einer Bijektion `φ`.
5. `E` ist abelsch. Also ist das 3-Netz zu `(ℤ_p, +)` isotop. □

Das ist die netztheoretische Form des klassischen Satzes, dass eine `(V, ℓ)`-transitive Ebene über einer kartesischen Gruppe koordinatisiert wird. Kontrolle: `folgen.py`, Teil C. Dort sind in `AG(2, 7)` und `AG(2, 11)` alle 56 bzw. 220 Richtungstripel zu `ℤ_p` isotop. Der Gruppentest erkennt umgekehrt 20 von 20 Zufallsquadraten als nicht gruppenisotop.

**Lemma Fix (Kollineationen der Ordnung `p`).** In einer Ebene der Ordnung `p` (prim) ist jede Kollineation `σ` der Ordnung `p` entweder eine Elation oder fixiert genau einen Punkt und genau eine Gerade, und diese liegen ineinander.

*Beweis.*
1. Die Bahnen von `⟨σ⟩` haben Länge 1 oder `p`.
2. Eine Fixgerade hat `p + 1 ≡ 1 (mod p)` Punkte, also 1 oder `p + 1` Fixpunkte. Dual hat ein Fixpunkt 1 oder `p + 1` Fixgeraden.
3. Hat eine Fixgerade `p + 1` Fixpunkte, so ist `σ` axial, also zentral. Eine Homologie hat Ordnung, die `p − 1` teilt; also ist `σ` eine Elation. Dual ebenso.
4. Sonst trägt jede Fixgerade genau einen Fixpunkt. Zwei Fixpunkte spannten eine Fixgerade mit zwei Fixpunkten auf. Also gibt es höchstens einen Fixpunkt.
5. Die Zahl der Fixpunkte ist `≡ p² + p + 1 ≡ 1 (mod p)`, also genau 1. Dual gibt es genau eine Fixgerade. Sie geht durch den Fixpunkt, denn der Fixpunkt hat eine Fixgerade. □

Kontrolle: `folgen.py`, Teil B. In einer `p`-Sylowgruppe von `PGL(3, p)` haben alle Elemente der Ordnung `p` genau einen der beiden Typen:

| `p` | Elemente | Elationen | Fahnentyp |
|---|---|---|---|
| 5 | 124 | 44 | 80 |
| 7 | 342 | 90 | 252 |
| 11 | 1330 | 230 | 1100 |

Beide Typen kommen also schon in `PG(2, p)` vor.

### 2.2 Satz F2 (`p = 11`)

**Satz F2.** Für eine projektive Ebene `π` der Ordnung 11 sind gleichwertig:
1. `π` ist desarguessch.
2. Es gibt eine Gerade `ℓ` und drei Punkte auf `ℓ`, deren 3-Netz in `π^ℓ` zyklisch ist.
3. Für jede Gerade `ℓ` sind alle 220 Tripel von Punkten auf `ℓ` zyklisch.
4. `π` hat eine nichttriviale Elation. Gleichwertig: Eine affine Einschränkung hat eine nichttriviale Translation.
5. `π` hat eine `(V, ℓ)`-Transitivität mit `V ∈ ℓ`. In Lenz–Barlotti-Sprache: Die Klasse ist nicht I.

*Beweis.*
- 1 ⇒ 3 ⇒ 2 und 1 ⇒ 5 ⇒ 4 sind klar.
- 4 ⇒ 2 ist Lemma E.
- 2 ⇒ 1: Die affine Ebene `π^ℓ` hat 12 Klassen. Nach Nr. 348 und Lemma LS ist sie desarguessch, also auch `π`. □

Unabhängig von Nr. 348 folgt 4 ⇒ 1 schon aus Nr. 339, Folgerung 3. Eine Translation von `π^ℓ` ist ein spaltentreuer Automorphismus der Ordnung 11 eines 12-Netzes. Nr. 339 schließt den nichtdesarguesschen Fall durch zwei vollständige Aufzählungen der Orthomorphismenfamilien von `ℤ₁₁` aus (keine nichtlineare Familie ab `K = 7`). Der Elationsteil hat damit zwei unabhängige Rechenstützen.

**Folgerung F2′ (B + Nr. 348/339).** Eine nichtdesarguessche Ebene `π` der Ordnung 11 hat:
- keine Elation, also keine Translation einer affinen Einschränkung;
- keine `(V, ℓ)`-Transitivität mit `V ∈ ℓ`;
- nur Kollineationen der Ordnung 11 vom Fahnentyp (Lemma Fix). Jede fixiert genau eine Fahne `(P, ℓ)`, wirkt auf `ℓ ∖ {P}` und den Geraden durch `P` als 11-Zyklus und frei auf den übrigen 121 Punkten;
- in keiner affinen Einschränkung ein zyklisches Tripel. Jedes ihrer `133 · 220` Richtungstripel ist ein nicht gruppenisotopes Quadrat in einem vollständigen MOLS-System der Ordnung 11.

Involutionen sind bei ungerader Nichtquadratordnung Homologien. Homologien haben Ordnung, die 10 teilt, und erzeugen keine 3-Netze der Ordnung 11 mit Gruppenstruktur. Von ihnen kommt also nichts.

Ein Fahnentyp-Element `σ` hilft nicht unmittelbar:
- Auf `π^ℓ` permutiert es die 11 Richtungen außer `P` zyklisch.
- Kein Tripel ist `σ`-invariant.
- Für jede andere Gerade `m` ist `σ(m) ≠ m`. Also entsteht kein spaltentreuer Automorphismus, und Nr. 339 greift nicht.

Das ist die genaue Lücke zwischen Nr. 339 und der Aussage „11 teilt `|Aut π|` nicht“ (Teil 2, Punkt 1).

### 2.3 Gibt es einen Satz, der in jeder Ebene von Primzahlordnung ein zyklisches Tripel erzwingt?

**Urteil: nein, nicht bekannt. Bei `p = 11` wäre er nach Satz F2 gleichwertig zur Eindeutigkeit der Ebene der Ordnung 11.** Das Problem ist offen (Dossier E1; Bagchi, arXiv:1801.07038, Conj. 1.2 [V im Dossier]). Gegenargument im Sinne der Frage: Jeder Beweis eines solchen Satzes würde ein bekanntes offenes Problem lösen, mindestens für `p = 11`. Zusammen mit Nr. 343 gälte das für zwei Tripel mit gemeinsamem Paar auch bei `p = 13`.

Bekannte Teilresultate für Ebenen der Ordnung 11 oder Primzahlordnung (Belege im [Dossier](DOSSIER_NETZE_PRIM_OPUS.md), Block E):
- Alle setzen Symmetrie voraus: E4 (Ostrom–Wagner), E5 (Kantor; bei `p = 11` folgt punktprimitiv ⇒ desarguessch), E6 (Gill), E7 (Gruppe der Ordnung `p²`; Gluck, Rónyai–Szőnyi, Hiramine), E10 (Pott), E11 (Ho 1985, stark irreduzibel, `n = 11` mit Restfällen).
- Satz F2 fügt bei `p = 11` hinzu: **eine einzige Elation genügt.** Das ist gleichwertig zu „jede vollständige Orthomorphismenmenge von `ℤ₁₁` ist linear“. Evans 2013 fragt genau dies für allgemeines `p` (§4) und nennt Computersuchen. Für `p = 11` ist es daher vermutlich bekannt; nicht verifiziert.
- Kein Teilresultat erzwingt ein zyklisches Tripel ohne Symmetrie.
- **Warnung zur Suchlage [U].** Ein Suchauszug schrieb Whitesides (1976/79), Anstee–Hall–Thompson und Janko–van Trung Aussagen über Kollineationsgruppen „der Ordnung 11“ zu. Nach meinem Kenntnisstand betreffen diese Arbeiten Ebenen der **Ordnung 10** (Kollineationen der Ordnungen 5 und 3). Nicht im Volltext geprüft; nicht für Ordnung 11 zitieren.

## 3. Frage 3: Kann die Kopplung im Code ein zyklisches Tripel erzwingen?

Der Unterschied zu Frage 2 ist wesentlich. Ein Kopplungsargument im Code löst **nicht** die Ebenenfrage. Es nutzt die Länge `p + 2` und schlösse nur den Code aus. Bei `t = 4, …, 7` wäre das mit Satz F1 die nichtlineare MDS-Vermutung für diese Zellen bei `q = 11`. Die Frage ist also nicht von vornherein so schwer wie die Ebenenfrage.

### 3.1 Kopplung in `t + 1` Spalten erzwingt nichts (Satz K1)

**Satz K1 (B, elementar).** Seien `p ≥ 5`, `t ≥ 3` und `L₁, …, L_{t−1}` lateinische Quadrate der Ordnung `p`, keines gruppenisotop. Der Code `(t+1, p^t, 2)` mit `x_{t+1} = L_{t−1}(… L₂(L₁(x₁, x₂), x₃) …, x_t)` erfüllt dann: Jedes Tripel jedes Zweierschnitts ist nicht gruppenisotop.

*Beweis.*
1. Setze `y₁ = x₁` und `y_j = L_{j−1}(y_{j−1}, x_j)`. Die freien Spalten seien `a < b < c`.
2. Mit festen übrigen Spalten ist `y_{b−1}` eine Bijektion von `x_a`.
3. Ist `c ≤ t`, so ist `y_c` durch die feste Ausgabe festgelegt. Das 3-Netz ist dann `x_c = λ(g(L_{b−1}(f(x_a), x_b)))` mit Bijektionen `λ, g, f`.
4. Ist `c = t + 1`, so ist es `x_{t+1} = h(L_{b−1}(f(x_a), x_b))`.
5. In beiden Fällen ist es ein Isotop von `L_{b−1}`, und Gruppenisotopie ist eine Eigenschaft des 3-Netzes. □

`folgen.py`, Teil D, prüft das mit Zufallsquadraten (Jacobson–Matthews), jeweils 0 zyklische Tripel:

| `p` | `t` | Code | Tripel |
|---|---|---|---|
| 7 | 4 | `(5, 7⁴, 2)` | 490 |
| 7 | 5 | `(6, 7⁵, 2)` | 6 860 |
| 11 | 4 | `(5, 11⁴, 2)` | 1 210 |
| 11 | 5 | `(6, 11⁵, 2)` | 26 620 |

Das verallgemeinert das Würfelbeispiel Nr. 345 (`p = 5`) auf alle `p` und `t`.

**Folge.** Jedes erzwingende Argument muss mindestens `t + 2` Spalten gleichzeitig benutzen, also orthogonale Paare lateinischer Hyperwürfel. Projektionen auf `t + 1` Spalten zusammen mit den Tripeln, die sie enthalten, reichen nicht.

### 3.2 Kopplung in `t + 2` Spalten: Kalibrierung bei `p = 7`

**Literatur.** KKÖ (arXiv:1411.5822, Dossier M2 [V]): Für `q = 5, 7` ist jeder `(k+d−1, q^k, d)`-Code mit `k ≥ 3, d ≥ 3` linear. Jede `(t+2)`-Spaltenprojektion eines Codes mit `t ≥ 3` ist ein solcher Code mit `d = 3`. Bei `p = 7` erzwingt die Kopplung in `t + 2` Spalten also Linearität und damit lauter zyklische Tripel. Dabei gibt es nichtdesarguessche 4-Netze der Ordnung 7, sogar mit genau einem zyklischen Tripel (Pilot `p = 7` in [`P11_ZYKLISCH_7NETZ_OPUS.md`](P11_ZYKLISCH_7NETZ_OPUS.md)). Bei `q = 9` scheitert die Kopplung: Es gibt nichtlineare Codes mit `k = 3, d ≥ 3` (Nr. 325: `(8, 9³, 6)`).

**Eigene Rechnung (B-r).** `aufstieg.c` sucht als exakte Überdeckung (DLX) alle `(5, 7³, 3)`-Codes, deren Schicht `c₀ = 0` ein gegebenes 4-Netz `N` ist. Die Spalte-0-Symbole werden normiert. Ergebnis (`aufstieg_output.txt`):

| `N` | Codes | Knoten | Zeit |
|---|---|---|---|
| desarguessch (`x, y, y−x, y−2x`), Kontrolle | 4 | 7,6·10⁷ | 517 s |
| Fable Satz 5, `[A, B] = [3, 5]` (nichtdesarguessch, Tripel `{x, y, y−x}` zyklisch) | **0** | 5,4·10⁷ | 391 s |

`pruefe_aufstieg.py` prüft die 4 Kontrollcodes unabhängig vom Suchprogramm:
- OA der Stärke 3;
- linear: Die Schichten sind Translate von `N` entlang einer Geraden des Quotienten;
- alle 140 Zweierschnitt-Tripel zu `ℤ₇` isotop.

Die Zahl 4 passt zur Linearität (Handrechnung, B): Bei normiertem `N` legt die Wahl einer Richtung im zweidimensionalen Quotienten `F₇⁴/D` den Code fest, `D = {(x, y, y−x, y−2x)}`. Mit den Quotientenkoordinaten `(c₃ − c₂ + c₁, c₄ − c₂ + 2c₁)` haben die Einheitsvektoren die Bilder `(1, 2), (−1, −1), (1, 0), (0, 1)`. Das sind vier verschiedene Richtungen, und genau sie erzeugen Wörter, die mit `N` in drei Spalten übereinstimmen. Von den 8 Richtungen bleiben 4.

**Lesart.**
- Bei `p = 7` verhindert die Kopplung über **einen** Dreierschnitt mit `d = 3` den Aufstieg eines nichtdesarguesschen Netzes, das ein zyklisches Tripel hat.
- Das ist die Stufe, auf der Fables Aufstiegsfrage `K3(p, m)` ([Fable §2.7](R4_MDS_PRIM_FABLE.md)) entschieden wird. Für dieses eine Netz stimmt die Rechnung mit KKÖ überein.
- Die Rechnung erzwingt kein zyklisches Tripel aus nichts. Sie zeigt nur, dass bei `p = 7` nichtlineare Zweierschnitte nicht aufsteigen.

### 3.3 Was bei `p = 11` übrig bleibt

- **Strukturelle Kopplung bei `t = 4`.** Jeder Dreierschnitt `D` ist eine Laguerre-Ebene der Ordnung 11 ohne desarguessche Ableitung (Chen–Kaerlein).
  - Nach Nr. 339 (oder Lemma E mit Nr. 348) gilt: Ein Kernelement der Ordnung 11 von `D` fixiert keinen Punkt. Kernelemente fixieren jede Erzeugende. Ein Fixpunkt `P` gäbe in der Ableitung bei `P` eine Elation mit Zentrum im vertikalen Fernpunkt.
  - In Codesprache: Eine spaltentreue Symbolpermutation der Ordnung 11, die `D` erhält, ist in jeder Spalte ein 11-Zyklus.
  - Das ist eine Einschränkung, aber kein Widerspruch: Ein hypothetischer Code braucht keine Symmetrie (Nr. 338).
- **Kopplung in `t + 2` Spalten bei `p = 11`.** Bekannt ist hier nichts. Die direkte Übertragung von §3.2 wäre Fables Auftrag 3: Steigt das 6-Klassen-Netz aus Satz 5 oder ein Evans/Pott-Netz (Nr. 347) zu `(7, 11³, 5)` auf?
  - Für den Code reichen schon die Netze mit `≥ 8` Klassen. Diese sind nach Satz F1 nichtdesarguessch und frei von zyklischen Tripeln.
  - Kein solches Netz ist bekannt. Es gibt nichts, woran man rechnen könnte.
- **Urteil.** Es wurde kein Mechanismus gefunden, der im hypothetischen Code ein zyklisches Tripel erzwingt.
  - Was sicher ist: Ein solcher Mechanismus braucht `≥ t + 2` Spalten (K1).
  - Er muss ohne Symmetrie auskommen (Nr. 338).
  - Bei `p = 7` existiert er nur in Form einer Vollklassifikation (KKÖ).
  - Eine begriffliche Fassung, etwa als Paritäts- oder Zählargument im Stil von Nr. 316/322, ist nicht in Sicht. Status C.

## 4. Frage 4: Literaturstand

| Quelle | Inhalt, soweit für Nr. 348 relevant | Marke |
|---|---|---|
| Evans, *Orthogonal Latin Squares Based on Groups*, Springer 2018 | MOLS-Systeme, deren Quadrate alle die Form `θ(x)·y` haben (Orthomorphismengraphen). Volltext nicht erreichbar. | [U] |
| Evans, *A class of orthogonal latin square graphs*, Australas. J. Combin. 57 (2013) 189–216 | Laut Suchauszug: Frage, ob `Orth(ℤ_p)` eine zweite vollständige Orthomorphismenmenge enthält; Bezug zu nichtdesarguesschen Ebenen; Computersuchen erwähnt, Reichweite unbekannt. PDF-Host aus dieser Umgebung gesperrt. | [A] (Suchauszug) |
| Johnson–Dulmage–Mendelsohn, Canad. J. Math. 13 (1961) | Orthomorphismen und MOLS, Grundlagen | [A] |
| Maenhaut–Wanless, JCD 12 (2004) | Maximale 4-MOLS(11), alle Quadrate `ℤ₁₁`-isotop. Verträglich mit Nr. 347/348: 6 Klassen. | [V im Dossier N4] |
| Bailey–Cameron–Kinyon–Praeger, arXiv:2010.16338 (2021) | Begriff MOGS: alle `C(r+2, 3)` Quadrate gruppenisotop. Für Netze (`m = 2`): „we have nothing to add in general“. Prop. 1: `T(2, G) = q − 1` für elementar abelsches `G`. Die Bogenentsprechung für `ℤ_p` setzt Cartesian-Lattice-Joins voraus, ist also stärker als OA und hier nicht anwendbar. | [V, dieser Lauf] |
| Nr. 339 (intern) | Cliquenzählung in `Orth(ℤ₁₁)` unter Normierung: nichtlineare Familien für `K = 4, …, 7`: 3432, 1980, 704, 0. Eine publizierte Klassifikation wurde nicht gefunden (Dossier L4). | intern |

**Urteil zu Frage 4.**
- Die **allgemeine** Aussage von Nr. 348 wurde weder als Satz noch als Vermutung gefunden. Sie lautet: Ein System von `≥ 5` MOLS(11), das eine zu `ℤ₁₁` isotope Tafel enthält, ist desarguessch, auch wenn die übrigen Quadrate nicht auf `ℤ₁₁` basieren. Sie besagt insbesondere, dass ein solches System automatisch aus lauter `ℤ₁₁`-Tafeln besteht, also ein MOGS-System ist.
- Der Teilfall „auf `ℤ₁₁` basierend“ ist Nr. 339. Er ist gleichwertig zu einer Cliquenaussage in `Orth(ℤ₁₁)` und dürfte in den von Evans 2013 erwähnten Computersuchen enthalten sein, zumindest für vollständige Mengen; nicht verifiziert.
- Neuheit von Nr. 348: **offen**, kein Anspruch. Vor einer Meldung den Volltext von Evans 2013 und Evans 2018, Kapitel zu `ℤ_p`, lesen.

---

# Teil 2: Drei weiterführende Punkte

| Nr. | Punkt | Art | Abbruchkriterium |
|---|---|---|---|
| 1 | **Fahnentyp-Suche.** Ebenen der Ordnung 11 mit einer Kollineation `σ` der Ordnung 11 vom Fahnentyp. Nach F2′ ist das die einzige 11-Symmetrie einer nichtdesarguesschen Ebene. Die affine Ebene `π^ℓ` ist bestimmt durch die `σ`-invariante Klasse `P` und **eine** weitere Klasse `Q₀`; die übrigen sind `σ^i Q₀`. Kein Treffer außer `PG(2, 11)` hieße: `11 ∤ |Aut π|` für jede nichtdesarguessche Ebene der Ordnung 11. Kalibrierung: `p = 7` (nur `PG(2, 7)` erwartet). | Rechnung, Machbarkeit zuerst schätzen | Schätzung > 6 h: als Plan melden |
| 2 | **Aufstieg bei `p = 11`, Fables Auftrag 3 mit besserem Werkzeug.** Steigen die nichtdesarguesschen 6-Netze (Satz 5, Evans/Pott Nr. 347) zu `(7, 11³, 5)` auf? Das naive DLX aus §3.2 braucht bei `p = 7` schon 400–500 s. Nötig ist eine schichtweise Suche mit Symmetrie wie in den `q = 9`-Ketten. Ein Treffer wäre ein nichtlinearer MDS-Code über einem Primkörper mit `k = 3, d = 5`. | Rechnung | Zeitlimit: „nicht gelaufen“ |
| 3 | **Analogon zu Nr. 348 bei `p = 13`.** Schwelle für **ein** zyklisches Tripel: Nr. 343 gibt 9 Klassen für zwei Tripel mit Paar, scharf. Liegt die Schwelle für ein Tripel ebenfalls bei 9, so gilt Satz F1 bei `p = 13` für `t = 4, …, 7`. Aufwand gegenüber `p = 11` (`1,7·10¹⁰` Knoten, 12,6 CPU-h) vorab hochrechnen. | Rechnung | Hochrechnung > 100 CPU-h: nur Teilklassen |

# Reproduktion

```
cd scripts/fernziel/p11_folgen && sha256sum -c SHA256SUMS
python3 folgen.py | diff - output.txt                       # 8 s
gcc -O2 -o aufstieg aufstieg.c
./aufstieg des 900 loesungen_des.txt; ./aufstieg fable 900  # je 7–9 min, vgl. aufstieg_output.txt
python3 pruefe_aufstieg.py loesungen_des.txt                # vgl. pruefe_output.txt
```

Hardware: Container, ein Kern (gcc -O2, Python 3), Seed `20261221` für die Zufallsquadrate in `folgen.py`.

# HANDOVER

```
branch: claude/p11-folgen
commit: siehe PR
target: Folgen von Nr. 348 fuer (13, 11^t, 14-t)-Codes und Ebenen der Ordnung 11
ergebnis: F1: kein Zweierschnitt eines (13,11^t,14-t)-Codes, 4<=t<=7, hat ein zyklisches Tripel
  (t=4,5: B + Nr. 348; t=6,7 mit R(11,10)/R(11,9) B-r). F2: Ebene Ordnung 11 desarguessch
  <=> ein zyklisches Tripel <=> eine Elation; nichtdesarg.: nur Fahnentyp-Kollineationen der Ordnung 11.
  K1: Kopplung in t+1 Spalten leer (alle p). p=7: Fable-4-Netz steigt nicht zu (5,7^3,3) auf (B-r).
  Literatur: allgemeine Form von 348 nicht gefunden; Elationsteil vermutlich bekannt (Evans 2013, [A])
live_record: keiner
run_log: auf Auftrag nicht geaendert; Laeufe nur in diesem Dokument und scripts/fernziel/p11_folgen/
gate_status: sha256sum -c verifiers/SHA256SUMS 3/3 OK; test_verifiers.py 23/23; git diff main -- verifiers/ leer; kein Array
files: 9 neu (dieses Dokument; scripts/fernziel/p11_folgen/: folgen.py, output.txt, aufstieg.c,
  aufstieg_output.txt, pruefe_aufstieg.py, pruefe_output.txt, loesungen_des.txt, SHA256SUMS)
  / 0 geaendert / geschuetzte Pfade: leer
deviations: THEOREMS/RUN_LOG/STATUS/FERNZIEL/ANSAETZE nicht geaendert (Auftrag, entgegen AGENTS.md §2);
  Evans 2013/2018 nicht im Volltext (Host gesperrt); Aufstieg nur p=7 und nur ein nichtdesarg. Netz;
  Budget: Erstlauf ca. 16 min (folgen.py 8 s, aufstieg 2 x 7-9 min), Wiederholung des-Lauf mit Ausgabe ca. 9 min
unverified: F1 t=7 (R(11,9) ein Programm); Nr. 348 selbst (ein Suchprogramm); aufstieg.c ohne Zweitprogramm fuer den Nullbefund;
  Zuordnung Whitesides/AHT/Janko-van Trung zu Ordnung 10 (U); Evans-2013-Inhalt nur Suchauszug (A);
  Lemma E, Lemma Fix, K1: Handbeweise, nicht gegengelesen (B ausstehend)
repro: cd scripts/fernziel/p11_folgen && sha256sum -c SHA256SUMS && python3 folgen.py | diff - output.txt
decision_question: Punkt 1 (Fahnentyp-Suche, Ordnung 11) vor Punkt 2 (Aufstieg 6-Netze)? Vorhersage
  jeweils: kein nichtdesarg. Treffer; Tabellenwert: entfaellt (keine CA-Zelle)
```
