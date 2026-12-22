Außerhalb der Stufen, ungeprüft, kein Status.

# Lemma Z: Stapelhöhe der Streuner als endlicher Test

22.12.2026 · Claude Code · Lesestand `main @ 8bc87b5` · Auftrag „Lemma Z – Stapelhöhe der Streuner als endlicher Test“. Grundlage: [Fable, Moonshot 2](LEMMA_Z_MOONSHOT_2_FABLE.md) (Teil 2 Punkt 1; §§3–5), [Astra, Glied](LEMMA_Z_GLIED_ASTRA.md) (Ungleichung (2), gute Würfel, Ausnahmenzählung), [Nachträge 174 und 186](R3_TQ_ABNAHME_2_CLAUDE.md). Code, Zeugen und Zertifikate: [`scripts/fernziel/lemma_z_stapelhoehe/`](../../scripts/fernziel/lemma_z_stapelhoehe/).

## Teil 1. Ergebnis und Urteil

**Fables Test entscheidet nicht für eine beschränkte Stapelhöhe.** Die Kugel vom Radius 3 um eine Zeile `s` verbietet bei `q = 5` und `q = 7` keinen Stapel. In jeder Lesart, die überhaupt einen Streuner zulässt, ist `s` gleichzeitig Streuner in allen `q` Würfeln über einer gemeinsamen Fläche und sogar in allen `C(n,3)` Würfeln durch `s`. Dafür liegen unabhängig geprüfte Zeugen vor. Die engste Lesart nach Fables Wortlaut (exaktes Grenzprofil, alle `t_w ≤ 2`) ist dagegen schon für einen einzigen Würfel leer. Das liegt an einem Zählargument im Würfel (Zentrumslemma) und nicht an der Stapelung. Der Grund für das Ergebnis ist strukturell: In der Radius-3-Kugel zerfällt das Problem in die Würfel durch `s`. Diese sind nur über eine Projektionsschranke gekoppelt (§5). Eine erste Kopplung über Radius 3 hinaus (Abschluss des Grenzprofils im Radius 4) beschränkt den Stapel bei `q = 3` auf 2, bei `q = 5` ohne `t`-Schranke nicht.

| Aussage | Belegart | Geltungsbereich |
|---|---|---|
| **Zentrumslemma:** In einem geradeneinfachen Würfel mit genau einer Ebene der Größe `g` je Klasse und sonst Ebenen mit genau einer Zeile gilt für die Zahl `σ` der Streuner `σ = q+1−2g` (Mittelpunkt `z ∈ S`) bzw. `σ = q−1−2g+p ≤ q−1−2g+t_z` (`z ∉ S`). Bei `t_w ≤ 2` folgt `σ ≤ q+1−2g`, im exakten Grenzprofil (`g = (q+1)/2`) also `σ = 0`. | hergeleitet (§3); LRAT-Zertifikate der Würfel-CNF für `q = 3, 5, 7` | jedes ungerade `q` |
| Lesart A2 (exaktes Grenzprofil, `T = 2`, `m_F ≤ (q+1)/2`): unlösbar schon für `k = 1` | LRAT, zwei Prüfer: `q = 3, 5` alle `k` und Kugel, `q = 7` `k = 1` (Rest monoton) | Kugel Radius 3 |
| Lesarten A3, A∞, B2, B3, AB2: lösbar für alle `k = 1, …, q` über einer gemeinsamen Fläche und für die ganze Kugel (alle `C(n,3)` Würfel) | SAT, Zeugen unabhängig geprüft (84 Zeugen) | `q = 3` (A3, A∞), `q = 5, 7` |
| **Zerfall:** In der Kugel mit Nabe liegt jede Zeile `≠ s` im Abstand 3, also in genau einem Würfel durch `s`. Die Deckung folgt aus den Würfelbedingungen. Die einzige Kopplung zwischen Würfeln sind die `t_w`-Schranken. | hergeleitet (§5); an allen Zeugen gezählt | Kugel Radius 3 |
| Abschluss im Radius 4 (jeder Würfel der Kugel lateinisch oder Grenzprofil), `q = 3`: Stapel höchstens 2 (`k = 3` und Kugel unlösbar); mit Nabe schon `k = 1` unlösbar | LRAT (zwei Prüfer) und SAT mit Zeugen | `q = 3`, `T = 3` und `T` frei |
| Abschluss im Radius 4, `q = 5`, `T` frei, schwere Ebenen 2 oder 3: lösbar bis `k = 5 = q` | SAT mit Zeugen (Erkundung, `pruefe_zeuge` OK) | `q = 5` |
| Abschluss im Radius 4, `q = 5`, `T = 3`: ohne Stapel lösbar, `k = 5` nach 30 min offen | SAT mit Zeuge (Erkundung) bzw. Messung | `q = 5` |
| Abschluss im Radius 4, `q = 5`, `T = 2`: schon ohne Stapel nicht entschieden (3 × 20 min, 1 × 60 min) | Messung, kein Befund | `q = 5` |
| Bedingte Folgerung: Gilt für die Ausnahme-Stapelhöhe `Στ² ≤ K·Στ` und ist `T` beschränkt, dann `d/Q ≥ 4 + c(K, T) − 100/q` | Überschlag mit Astras Konstanten (§7), nicht gegengelesen | geradeneinfach, `q ≥ 1000` |

Notation wie bei [Fable](LEMMA_Z_MOONSHOT_2_FABLE.md) und [Astra §1](LEMMA_Z_GLIED_ASTRA.md): `n = q+2`, `S` Zeilenmenge in `[q]^n`, Fläche = 2 freie Richtungen, Würfel = 3 freie Richtungen, `m_F = |S ∩ F|`, `k_C = |S ∩ C| − q`, `t_w` = Zahl besetzter Achsen eines Außenpunkts `w`, `h = (q+1)/2`.

### 1. Das endliche Problem

Die Zeile ist `s = 0` (Wertpermutation je Spalte). Variablen sind `x_p` für alle Punkte `p` mit `dist(p, s) ≤ 3` (bei Radius 4 entsprechend), `x_s = 1`. Die Kugel vom Radius 3 hat bei `q = 3, 5, 7` 131, 2 605 und 19 495 Punkte. Jede Bedingung ist eine notwendige Bedingung für die Einschränkung eines Arrays der jeweiligen Klasse auf die Kugel. Unlösbar heißt deshalb, dass es kein solches Array gibt; lösbar heißt nur, dass es lokal verträglich ist.

| Bed. | Inhalt | Stelle |
|---|---|---|
| (D) | Jede Fläche, deren Restwort Abstand `≤ 1` von `s` hat (ganz in der Kugel), trägt mindestens eine Zeile. | `t = q`: `a_I = m_I − 1 ≥ 0`, [Astra §1](LEMMA_Z_GLIED_ASTRA.md) |
| (E) | Jede Gerade mit mindestens zwei Punkten in der Kugel trägt höchstens eine Zeile. | „geradeneinfach“, Fable Teil 1 Notation; Voraussetzung von Astra §§2–4 und Satz 4 |
| (T) | `t_w ≤ T` für Außenpunkte. Ab Abstand `≤ 2` liegen alle `n` Achsen in der Kugel, bei Abstand 3 nur die drei Achsen in die Träger-Richtungen (untere Schranke für `t_w`). | Satz 4 (`T = 2`), (R) und Teil 2 Punkt 1 („sofern `T` beschränkt bleibt“) |
| (M) | `m_F ≤ h` für Flächen ganz in der Kugel; nur bei `T = 2`. | Satz 4 (folgt dort aus `t_w ≤ 2`) |
| (W) | Für jeden Würfel `C` der Liste: In jeder der drei Parallelklassen hat genau eine Ebene `g` Zeilen, alle anderen genau eine, `k_C = g − 1`. `s` liegt auf keiner der drei schweren Ebenen. | Satz 4 Punkt 1 (Gleichheitsfall: jeder Würfel durch eine Mehrpunktfläche hat `k_C = (q−1)/2`, jede Mehrpunktfläche `m = h`, also genau eine schwere Ebene je Klasse); Streuner: §5 „decken `2ηq` einzelne Zeilen die übrigen Ebenen“ |
| (N) | Nabe: `s` ist die einzige Zeile auf allen `C(n,2)` Flächen durch `s` (keine Zeile im Abstand `≤ 2`). | §5 „Streuner-Naben. Eine Zeile, deren Flächen alle einfach belegt sind“ |

**Würfellisten.** *Stapel `k`*: die Würfel `{0,1,l}`, `l = 2, …, k+1`, also `k` der `q` Würfel über der gemeinsamen Fläche `F₀ = {0,1}` durch `s`, mit (N). Das ist Fables „`τ` gute Würfel mit gemeinsamer Fläche“ (§5). Wegen der Spaltensymmetrie ist die Wahl der `k` Richtungen gleichgültig. *Kugel*: alle `C(n,3)` Würfel durch `s` (Teil 2 Punkt 1). (N) folgt dort aus (W).

Die Lösbarkeit ist monoton: Ein Zeuge für die Kugel ist auch ein Zeuge für jeden Stapel, und Unlösbarkeit bei `k` gilt für alle größeren `k`.

### 2. Lesarten

Fables Formulierung „deren `C(n,3)` Würfel alle das Grenzprofil ohne diese Zeile tragen“ lässt zwei Stellen offen.

1. **Größe der schweren Ebenen.** Die *engste Lesart* nimmt das exakte Grenzprofil aus Satz 4 mit `g = h`: Die Würfel sind Gleichheitsfälle, und `s` gehört nicht zum Profil. Diese Lesart ist im Fall `T = 2` leer (§3). Die *Alternative* ist Fables Szenario `η > 0` aus §5: Schwere Flächen mit `(1/2 − η)q` Zeilen, Streuner decken den Rest. Ganzzahlig am nächsten liegt `g = h − 1 = (q−1)/2` (Lesart B), bei `q = 5` also 2 statt 3 und bei `q = 7` 3 statt 4. AB lässt je Würfel `g ∈ {h−1, h}` zu.
2. **Klasse der Umgebung.** „Grenzprofil“ als Klasse von Satz 4 heißt `t_w ≤ 2` (dazu (M)). Fable braucht für die Folgerung aber nur `T` beschränkt; deshalb auch `T = 3` und `T` frei.

| Lesart | (W) mit `g` | (T) | (M) | Anmerkung |
|---|---|---|---|---|
| A2 | `h` | 2 | ja | Wortlaut, engste |
| A3 | `h` | 3 | nein | Grenzprofil im Würfel, eine Kreuzung mehr erlaubt |
| A∞ | `h` | frei | nein | nur (D), (E), (W) |
| B2 | `h − 1` | 2 | ja | `η = 1/(2q)` |
| B3 | `h − 1` | 3 | nein | |
| AB2 | `h − 1` oder `h` | 2 | ja | gemischt |

Nicht gerechnet: weitere Mehrpunktebenen neben der schweren (Astras `r > 0` in (4)) und mehrere schwere Ebenen je Klasse. Diese Lockerungen enthalten A und B, ihre Lösbarkeit folgt also aus den Zeugen. Ebenfalls nicht gerechnet ist `g ≤ h − 2`; das ist eine eigene Lesart (größeres `η`).

### 3. Zentrumslemma

**Lemma.** Sei `C` ein Würfel mit geradeneinfacher Belegung. In jeder Klasse habe genau eine Ebene `g ≥ 2` Zeilen, alle anderen genau eine. `z` sei der gemeinsame Punkt der drei schweren Ebenen, `p` die Zahl der Zeilen auf den drei paarweisen Schnittgeraden außer `z`, `σ` die Zahl der Zeilen auf keiner schweren Ebene. Dann

- `σ = q + 1 − 2g`, falls `z ∈ S`;
- `σ = q − 1 − 2g + p`, falls `z ∉ S`, und `z` hat mindestens `p` besetzte Würfelachsen.

*Beweis.* `C` hat `q + g − 1` Zeilen. Zwei schwere Ebenen schneiden sich in einer Geraden mit höchstens einer Zeile. Mit Ein- und Ausschluss hat die Vereinigung der drei schweren Ebenen `3g − 2` Zeilen, falls `z ∈ S`; dann liegen alle drei paarweisen Schnittzeilen in `z`. Sonst hat sie `3g − p` Zeilen. Jede der `p` Schnittzeilen liegt auf einer anderen Achse durch `z`. ∎

**Folgerungen.** Bei `t_w ≤ 2` ist `p ≤ 2`, also `σ ≤ q + 1 − 2g`. Im exakten Grenzprofil (`g = h`) gibt es dann keinen Streuner. Im exakten Grenzprofil ist bei `T ≥ 3` höchstens ein Streuner möglich (`σ = p − 2`), und zwar genau im „Dreieckstyp“ mit `p = 3` und `t_z ≥ 3`. Das ist Fables Bilanz aus §5 in exakter Form: Bei `t_w ≤ 2` kostet jeder Streuner im Würfel eine halbe Zeile an den schweren Flächen, `g ≤ h − σ/2`.

**Rechnung.** [`zentrum_cnf.py`](../../scripts/fernziel/lemma_z_stapelhoehe/zentrum_cnf.py) kodiert nur den Würfel `[q]³`: (E) im Würfel, (W) mit `g = h`, `t ≤ 2` über die drei Würfelachsen. Jede Belegung eines A2-Laufs ergibt eingeschränkt eine Belegung dieser CNF. Unlösbar für `q = 3, 5, 7` (LRAT 20 KB / 4,0 MB / 26 MB, beide Prüfer); `q = 9` ebenfalls unlösbar (754 MB LRAT, nur `lrat-check` VERIFIED, nicht abgelegt, nicht in `run_all.sh`). Bekannte Arrays bestätigen das Bild. Im `CA(33; 3, 5, 3)` (Klasse `t_w ≤ 2`) ist keine Zeile Streuner eines Grenzprofil-Würfels. Die Streuner im 35er und in den 45ern (4 bzw. 5 Paare aus Zeile und Würfel) haben Kugeln mit `T ≥ 3`.

### 4. Kalibrierung (Gate 0)

[`kalibrierung.py`](../../scripts/fernziel/lemma_z_stapelhoehe/kalibrierung.py), Ausgabe in [`output.txt`](../../scripts/fernziel/lemma_z_stapelhoehe/output.txt):

- **Kodierung.** Der Totalisator liefert für alle 1 016 Belegungen mit bis zu 7 Eingängen und `K = 1, …, 4` durch Einheitenpropagation genau `r_j = [Σ ≥ j]`.
- **Positivkontrollen.** Für jede Zeile der vier `q = 3`-Arrays aus Nachtrag 174 und für 25 Zeilen des `CA(4250; 5, 7, 5)` wird die Kugel nach Verschiebung `s = 0` fest eingesetzt. `T` ist dabei das tatsächliche Maximum der Kugel; (M) wird gesetzt, wenn die Kugel sie erfüllt. Die Grundbedingungen sind in 33/33, 35/35, 45/45, 45/45 und 25/25 Fällen erfüllbar.
- **Streuner-Würfel.** Jedes Paar aus Zeile und Würfel, in dem die Zeile tatsächlich Streuner eines Grenzprofil-Würfels ist, wird nach Spaltenpermutation zu `{0,1,2}`. Alle 4 (35er) und 5 + 5 (45er) solcher Paare sind erfüllbar. Der 33er und die 25 Zeilen des 4250ers haben keine.
- **Negativkontrollen.** Je Zeile ist ein Würfel, in dem sie nicht Streuner ist, mit fester Belegung unerfüllbar: 33/33, 35/35, 45/45, 45/45, 25/25.
- **Abschluss.** Die Radius-4-Kugel ist für jede Zeile genau dann erfüllbar, wenn alle ihre Würfel direkt gezählt lateinisch oder Grenzprofil sind: 33er 33/33, 35er 1/35, 45er 0/45 und 0/45, ohne Abweichung.
- **Prüfer.** Beide LRAT-Prüfer weisen einen Beweis mit umgedrehtem Literal ab. Fehlt in der Leerklausel ein Hinweis, weist `lrat-trim -S` den Beweis ab, `lrat-check` (drat-trim) dagegen nicht: Es ergänzt fehlende Hinweise. Ein Lauf gilt deshalb erst, wenn beide Prüfer ihn annehmen.

Bei `q = 4` gibt es kein Grenzprofil, weil `(q+1)/2` nicht ganz ist; dort lief nichts. Die Kalibrierung trägt.

### 5. Ergebnisse `q = 3, 5, 7`, Kugel vom Radius 3

`k_max` ist der größte Stapel über einer gemeinsamen Fläche (höchstens `q`); „Kugel“ heißt alle `C(n,3)` Würfel.

| `q` | A2 | A3 | A∞ | B2 | B3 | AB2 |
|---:|---|---|---|---|---|---|
| 3 | 0 (UNSAT `k=1`) | 3, Kugel SAT | 3, Kugel SAT | — | — | — |
| 5 | 0 (UNSAT `k=1`) | 5, Kugel SAT | 5, Kugel SAT | 5, Kugel SAT | 5, Kugel SAT | 5, Kugel SAT |
| 7 | 0 (UNSAT `k=1`) | 7, Kugel SAT | 7, Kugel SAT | 7, Kugel SAT | 7, Kugel SAT | 7, Kugel SAT |

- **Laufzeiten.** Alle Läufe dauern unter 3 min (CaDiCaL bei `q = 7` höchstens 131 s); die Abbruchregel (4 h für `k = 2` bei `q = 5`) greift nicht. Die Instanzen haben bis zu 1,45 Mio. Variablen und 7,0 Mio. Klauseln (`q = 7`).
- **Zeugen.** Die Kugel-Zeugen haben bei `q = 5` 176 (B2) bzw. 211 Zeilen (A3), bei `q = 7` 673 bzw. 757. `pruefe_zeuge.py` meldet `max t_w = 2` (B2, AB2), 3 (A3, B3), bis 7 (A∞).

**Zerfall (hergeleitet; an allen 12 Kugel-Zeugen gezählt).**

- Mit (N) und (E) liegt jede Zeile `≠ s` im Abstand genau 3. Ihr Träger `{i,j,l}` bestimmt genau einen Würfel durch `s`. Die Würfel teilen außer `s` keine Zeile, und die Kugel hat genau `1 + C(n,3)(q+g−2)` Zeilen. Die Zeugen haben 31, 176, 211, 673 und 757 Zeilen, wie vorhergesagt.
- Jede Fläche ganz in der Kugel ist eine Ebene eines Würfels durch `s`: Ein Restwort mit Eintrag `≠ 0` in Spalte `l` gibt eine Ebene des Würfels `{i,j,l}`. (D) folgt also aus (W).
- Für Außenpunkte im Abstand 3 liegen alle drei gezählten Achsen im eigenen Würfel. Im Abstand 1 ist `t_w = 1` (Achse durch `s`).
- Kopplung zwischen Würfeln gibt es nur im Abstand 2. Für `w` mit Träger `{i,j}` ist `t_w` die Zahl der Würfel `{i,j,l}`, die eine Zeile längs `l` auf `w` projizieren. Jeder Würfel projiziert seine `q+g−2` Zeilen `≠ s` injektiv auf die `(q−1)²` Punkte der Fläche `{i,j}` durch `s` mit vollem Träger.

Die Kugel vom Radius 3 ist also genau eine **Packungsaufgabe**: `C(n,3)` Würfel vom Grenzprofiltyp (mit ihren würfelinternen Bedingungen), deren Projektionen jeden Punkt einer Fläche durch `s` höchstens `T`-mal bedecken. Mit der Stapelhöhe wächst nur die Last `q(q+g−2)` auf `T(q−1)²` Plätzen. Bei `T = 2` und `g ≤ q−2` bleibt sie unter der Kapazität. Die Rechnung zeigt, dass die Packung bei `q = 5, 7` in allen Lesarten außer A2 auch gelingt. Die Zählung ist nur notwendig. Ob die Packung für alle ungeraden `q` gelingt, ist nicht gezeigt. Gerechnet ist nur `q ≤ 7`.

### 6. Nächster Schritt: Abschluss im Radius 4

Nahe `4Q` ist fast jeder Würfel lateinisch (`k_C = 0`) oder gut. Eine schwere Fläche zwingt alle `q` Würfel durch sie, gut zu sein (`k_C ≥ m_F − 1`). Die parallelen schweren Flächen `H_l` eines Stapels liegen in Würfeln, die `s` nicht enthalten. Die erste Kopplung über §5 hinaus ist daher:

**(A) Abschluss.** In der Kugel vom Radius 4 ist jeder Würfel mit Restwort-Abstand `≤ 1` (ganz in der Kugel), der nicht in der Liste steht, lateinisch oder trägt das Grenzprofil (`g` aus der Lesart, `s` darf dort auf einer schweren Ebene liegen). (D), (E), (T) und (M) gelten entsprechend für Radius 4.

Die Bedingung (A) ist stärker als Fables Test: Sie verbietet jeden anderen Würfeltyp nahe `s`. Eine Unlösbarkeit sagt deshalb nur, dass ein Stapel einen Defektwürfel in der Nähe erzwingt.

| `q` | Lesart | leer | `k = 1` | `k = 2` | `k = 3` | `k = q` | Kugel | Nabe |
|---:|---|---|---|---|---|---|---|---|
| 3 | A2 (`T = 2`) | SAT | UNSAT | UNSAT | UNSAT | UNSAT | UNSAT | UNSAT ab `k = 1` |
| 3 | A3 (`T = 3`) | SAT | SAT | SAT | **UNSAT** | **UNSAT** | UNSAT | UNSAT ab `k = 1` |
| 3 | A∞ | SAT | SAT | SAT | **UNSAT** | **UNSAT** | UNSAT | UNSAT ab `k = 1` |
| 5 | `g ∈ {2,3}`, `T` frei | SAT | SAT | SAT | SAT | SAT (`k = 5`) | offen (30 min) | `k = 5` SAT |
| 5 | `g ∈ {2,3}`, `T = 3` | SAT | | | | offen (30 min) | | |
| 5 | `g = 2`, `g = 3`, `g ∈ {2,3}`; `T = 2` | offen (je 20 min; `g ∈ {2,3}` zusätzlich 60 min) | | | | | | |

Belegart: `q = 3` mit LRAT (zwei Prüfer) bzw. geprüftem Zeugen (Hauptläufe `q3-R4*`). `q = 5` ist Erkundung ohne Beweis ([`erkundung.txt`](../../scripts/fernziel/lemma_z_stapelhoehe/erkundung.txt)): Die SAT-Zeugen liegen unter `zeugen/erkundung/` und sind mit `pruefe_zeuge.py` geprüft; „offen“ heißt Zeitlimit ohne Entscheidung, kein Befund.

- **`q = 3`:** Mit Abschluss ist der Stapel höchstens 2. Eine Nabe (alle Flächen durch `s` einfach belegt) ist nicht einmal in einem Würfel Streuner. Bei `q = 3` liegt der Abschluss nahe am Gleichheitsfall des 33ers, und der 33er hat keine Streuner (§3).
- **`q = 5`, `T` frei:** Leer und `k = 1, 2, 3, 5` sind lösbar, `k = 5` auch als Nabe. Der volle Stapel verträgt sich also mit dem Abschluss. Die Zeugen haben `max t_w = 4` (ohne Nabe) bzw. 5 (Nabe) und 536–564 Zeilen. Die Bindung, die bei `q = 3` greift, fehlt hier.
- **`q = 5`, `T = 3`:** Das lokale Grenzprofil vom Radius 4 ohne Stapel existiert (Zeuge mit 547 Zeilen, `max t_w = 3`, alle 595 Würfel der Kugel vom Grenzprofiltyp, keiner lateinisch). Der volle Stapel `k = 5` ist nach 30 min nicht entschieden.
- **`q = 5`, `T = 2`:** Schon die leere Kugel (Abschluss ohne Stapel) ist nicht entschieden (1,37–1,44 Mio. Variablen, 6,4–6,9 Mio. Klauseln). Ob es das lokale Grenzprofil vom Radius 4 mit `t_w ≤ 2` bei `q = 5` überhaupt gibt, ist damit offen.

### 7. Einordnung

**Bei beschränktem `k` (Überschlag mit Astras Konstanten, C, nicht gegengelesen).** Ich folge [Astra §§3–4](LEMMA_Z_GLIED_ASTRA.md) und markiere alle drei Paare jedes guten Würfels. Für eine Stelle `(I,x)` mit gewählter Zeile `r` gilt dann

`D_I(x) ≤ 4 + ρ(x) + τ(x)`.

Dabei zählt `ρ(x)` die Buchungen auf Geraden mit `h_ℓ ≥ 3`; es ist `ρ ≤ h_{ℓ_i} + h_{ℓ_j}`, weil verschiedene dritte Richtungen verschiedene schwere Querflächen durch `ℓ` liefern. `τ(x)` zählt die guten Würfel durch die Fläche, in denen `r` auf keiner der beiden größten Querflächen liegt, ausgenommen Stellen, deren Fläche selbst die größte `I`-Fläche ist. Ist die Fläche einfach belegt, so ist `τ(x)` genau die Zahl der Würfel, in denen `r = s` Streuner ist: das `k` dieses Tests. Die Stellen mit schwerer eigener Fläche (`m_F − 1 > 0,4q`) sind höchstens `R/(0,4q) ≤ 7,5B/q` viele und kosten in `U` zusammen höchstens `7,5qB`. Für die übrigen gilt `D² ≤ 3(16 + ρ² + τ²)`, und es gibt höchstens `qM ≤ 7qB` von ihnen.

- Jede Gerade liegt in `q+1` Flächen und trägt höchstens eine Zeile. Daher ist `Σρ² ≤ 4(q+1)·Σ_{h_ℓ≥3} h_ℓ²`.
- Der Teil mit `3 ≤ h_ℓ ≤ 5` wird mit (6) von Astra abgeschätzt (`Σ_{h≥3} h_ℓ ≤ 45(X−V)/q`), der Teil mit `h_ℓ ≥ 6` mit Fables **(R)** (`Σ h_ℓ² ≤ 38T(X−V)/q`). Mit `X − V ≤ 1602δqB` aus (5) folgt `Σρ² ≤ c₁(1+T)·δqB`.
- Jede Streunerbuchung an einer Stelle ohne schwere eigene Fläche braucht eine Zeile außerhalb der drei größten Flächen des Würfels. Nach Astras Ausnahmenzählung ist daher `Στ ≤ 3·Σ_gut((q−2k)₊ + r) ≤ 3·(3 + 16 000)·δqB < 6·10⁴·δqB`.

Zusammen gilt mit `Στ² ≤ K·Στ`: `U ≤ qB·(c₀ + c₁(1+T)δ + c₂Kδ)`, `c₀ ≈ 344`. Mit (2), `M ≥ B` und einem Beitrag `≥ q/3` je Marke wird daraus

`1 ≤ 43 254·δ·(c₀ + c₁(1+T)δ + c₂Kδ)`, also `δ ≥ c·min(1, (1 + T + K)^{−1/2})`.

**Folgerung:** Gilt `Στ² ≤ K·Στ` (etwa `τ ≤ K` überall; eine Schranke im gewichteten Mittel genügt) und ist `T` beschränkt, so gilt `d/Q ≥ 4 + c(K,T) − 100/q`, also ein fester Abstand für große `q`. Mit `K, T ≤ q` ergibt sich Astras `q^{−1/2}` zurück. Annahmen bleiben: `T = max t_w` beschränkt (sonst trägt (R) nicht), Geradeneinfachheit und Astras Schwellen aus (4). Auch Stellen mit Mehrpunktfläche unterhalb der Schwelle gehören zu `τ`; dieser Test deckt nur einfach belegte Flächen ab.

**Was die Rechnung dazu sagt.** Eine Schranke `τ ≤ K` folgt nicht aus der Umgebung vom Radius 3. Das gilt für jede Lesart mit Streunern, auch bei `T = 2` (B2, AB2) und bei `T = 3` im exakten Grenzprofil (A3). Nach §5 ist das strukturell: Der Radius 3 sieht nur Projektionen auf die Flächen durch `s`. Eine Schranke für `τ` braucht die parallelen schweren Flächen `H_l` und deren Würfel, also mindestens Radius 4, oder eine globale Zählung. Bei `q = 3` reicht der Abschluss im Radius 4 dafür (`τ ≤ 2`). Bei `q = 5` reicht er ohne `t`-Schranke nicht (`τ = 5` lösbar).

**Bei unbeschränktem `k`: nächster Gegenmodell-Schritt.**

1. **Abschluss mit `T = 2` bei `q = 5` entscheiden**, zuerst ohne Stapel. Ist schon das leer, so gibt es das lokale Grenzprofil vom Radius 4 bei `q = 5` mit `t_w ≤ 2` nicht. Dann ist `T ≥ 3` für jedes Gegenmodell nötig, und (R) muss mit `T = 3` arbeiten. Ist es lösbar, folgt derselbe Stapeltest.
2. **Kostenfassung statt Verbot.** Statt (A) zu fordern, die Zahl der Defektwürfel im Radius 4 minimieren (MaxSAT), als Funktion von `k`. Wächst das Minimum mit `k` linear, so ergibt die Ausnahmenzählung aus §7 eine Schranke im Mittel. Bleibt es beschränkt, sind Naben billig. Das ist der quantitative Test, den Fables Bilanz eigentlich braucht.
3. **Strukturierte Naben.** Die Kugel-Zeugen mit einer Untergruppe von `S_q`, die die `q` Stapelrichtungen zyklisch vertauscht und `s` festhält, als Symmetrie neu suchen und periodisch fortsetzen. Das wäre der erste globale Baustein. Bisher sind die Zeugen ohne Symmetrie.

### 8. Rechnungen

Skripte (nur Standardbibliothek) liegen unter [`scripts/fernziel/lemma_z_stapelhoehe/`](../../scripts/fernziel/lemma_z_stapelhoehe/):

| Datei | Inhalt |
|---|---|
| `ball_cnf.py` | CNF-Erzeugung, (D) (E) (T) (M) (W) (N) (A) |
| `pruefe_zeuge.py` | unabhängige Prüfung eines Zeugen direkt aus den Definitionen, ohne die CNF |
| `solve.py` | Lauf: CaDiCaL mit LRAT, `lrat-check` und `lrat-trim -S`, bzw. Modellprüfung und `pruefe_zeuge.py` |
| `zentrum_cnf.py`, `zentrum.py` | Zentrumslemma und Negativkontrolle der Prüfer |
| `kalibrierung.py` | Gate 0 |
| `laeufe.txt` | 113 Läufe |
| `erkundung.txt` | Erkundung Abschluss `q = 5` (ohne Beweis) |
| `zertifikate_liste.py` | erzeugt `ZERTIFIKATE.md` aus `output.txt` |
| `ZERTIFIKATE.md` | Liste aller UNSAT-Läufe mit SHA-256 von CNF und LRAT und Ablageort |
| `zeugen/`, `zertifikate/` | Zeugen und LRAT-Beweise bis 3 MB (gzip) |

**Werkzeuge.**

- CaDiCaL 3.1.1 (`601d873`), drat-trim/`lrat-check` (`2e3b2dc`), lrat-trim (`4231949`). `run_all.sh` holt und baut sie.
- CaDiCaL läuft mit einem Thread und ist deterministisch. Die SHA-256 der Beweise sind deshalb wiederholbar.
- Größere Beweise (A2 bei `q = 5, 7`, bis 500 MB) werden nicht abgelegt. Sie entstehen bytegleich neu, `ZERTIFIKATE.md` nennt ihre SHA-256.

**Hardware und Zeit.** 4 Kerne, 16 GB, Linux.

- Hauptläufe (113 Läufe, `JOBS=2`): Summe der Einzelläufe 35 min, davon CaDiCaL 20 min; der längste Lauf (`q7-AB2-ball`) brauchte 137 s.
- `run_all.sh` zweimal vollständig wiederholt (je etwa 22 min Wanduhr); die zweite Wiederholung meldet `output.txt bytegleich`. Die erste stimmt mit dem Erstlauf auf allen Feldern überein; nur die SHA-256 sind dort ungekürzt.
- Erkundung `q = 5` mit Abschluss: etwa 4,5 Thread-h, davon `T = 2` mit 3 × 20 min + 60 min ohne Entscheidung.
- Insgesamt etwa 8 Thread-h bei einem Budget von 30. Kein Einzellauf über 1 h.

```bash
cd scripts/fernziel/lemma_z_stapelhoehe
./run_all.sh          # holt Werkzeuge, prueft SHA256SUMS, rechnet alles, vergleicht output.txt
```

Laufprotokoll-Kurzzeile für die Abnahme (`RUN_LOG` nicht geändert, laut Auftrag):
`2026-12-22 | LEMMA-Z-STAPEL | τ-Test Kugel Radius 3, q=3,5,7 | lokal unbeschränkt (k=q, ganze Kugel SAT); exakte Lesart leer (Zentrumslemma); Abschluss R4: q=3 τ≤2 | SAT-Zeugen geprüft / LRAT 2 Prüfer | LEMMA_Z_STAPELHOEHE_OPUS.md`

## Teil 2. Weiterführende Punkte

1. **Kostenfassung des Abschlusses (entscheidend für a).** Minimale Zahl von Defektwürfeln im Radius 4 als Funktion der Stapelhöhe `k` bei `q = 5`, mit `T = 2` und `T = 3`. Lineares Wachstum gäbe mit §7 einen festen Abstand bei beschränktem `T`; beschränkte Kosten machen Naben zu einem Baustein eines Gegenmodells.
2. **Zentrumslemma global.** Bei `t_w ≤ 2` hat jeder Würfel vom Grenzprofiltyp `σ ≤ q + 1 − 2g` Streuner. Zusammen mit Fables (F) könnte das die Klasse `t_w ≤ 2` nahe `4Q` stärker festlegen als Satz 4. Zu prüfen ist, ob daraus `2V ≤ (q+1)Jd` (Teil 2 Punkt 2 bei Fable) für Würfel vom Grenzprofiltyp folgt.
3. **`τ` für Mehrpunktflächen.** §7 braucht `τ` auch an Stellen, deren Fläche zwei oder mehr Zeilen hat, aber unter der Schwelle liegt. Dafür gibt es keinen Test; er wäre derselbe Ansatz mit `m_{F₀} = 2`.

## Credit

Grenzprofil, Satz 4, (F), (R), Streuner und Stapelhöhe, der Testvorschlag: Fable (Nachtrag 186). Ungleichung (2), gute Würfel, Ausnahmenzählung, (6): Astra (Nachtrag 174). Formulierung als SAT-Problem, Lesarten, Zentrumslemma, Zerfall, Abschluss im Radius 4, Überschlag §7, Rechnungen: Claude Code, dieser Auftrag.

## HANDOVER

```
branch:      claude/lemma-z-stapelhoehe (Basis main @ 8bc87b5)
commit:      Kopf des Branches (PR „Lemma Z: Stapelhöhe der Streuner als endlicher Test“)
target:      Stapelhöhe τ der Streuner in der Kugel vom Radius 3 um eine Zeile, q = 3, 5, 7
live_record: keiner (Theorietest, kein CA-Rekord)
run_log_last3 (main, unverändert): P11-NEUER-HEBEL | LEMMA-Z-MOONSHOT-2 | GEGENLESE-P11-BUENDEL
gate_status: verifiers SHA256SUMS 3/3 OK; git diff main -- verifiers/ leer; test_verifiers 23/23 PASS;
             Kalibrierung q = 3 (Positiv-/Negativkontrollen an 5 Arrays aus Nachtrag 174) bestanden
files:       neu docs/fernziel/LEMMA_Z_STAPELHOEHE_OPUS.md, scripts/fernziel/lemma_z_stapelhoehe/;
             geändert keine; THEOREMS, RUN_LOG, STATUS, FERNZIEL, verifiers/ unberührt
deviations:  RUN_LOG/STATUS nicht geändert (Auftrag), Kurzzeile in §8; q = 4 nicht gerechnet (kein
             Grenzprofil bei geradem q); q = 7 A2 nur k = 1 (Rest monoton, Beweise ~500 MB);
             Beweise > 3 MB nicht abgelegt (SHA in ZERTIFIKATE.md, bytegleich reproduzierbar);
             Budget Erstlauf ≈ 1,5 Thread-h, Repro 2 × 0,8 Thread-h, Erkundung ≈ 4,5, gesamt ≈ 8 von 30
unverified:  §7 Überschlag (C, nicht gegengelesen); Zentrumslemma allgemein (hergeleitet, LRAT nur
             q = 3, 5, 7); Erkundung q = 5 Radius 4 (SAT-Zeugen geprüft, UNSAT nicht belegt);
             q = 5 Abschluss offen: T = 2 ohne Stapel, T = 3 bei k = 5 (Messung, kein Befund)
repro:       cd scripts/fernziel/lemma_z_stapelhoehe && ./run_all.sh
             output.txt sha256 bf845bbb93c27e83971e8cb168f0565f55ed3ae507c11591da2c4332043289d2
decision_question: Welcher nächste Test?
  (a) MaxSAT-Kosten des Abschlusses R4 bei q = 5 als Funktion von k: min #Defektwürfel(k);
      Vorhersage linear in k ⇒ mit §7 d/Q ≥ 4 + c(K,T) − 100/q; Tabellenwert §6: T frei k = 5 SAT bei 0 Defekten
  (b) Abschluss R4 bei q = 5, T = 2 ohne Stapel entscheiden (Symmetriebruch, längeres Budget);
      Vorhersage UNSAT ⇒ jedes Gegenmodell braucht T ≥ 3; Tabellenwert §6: offen nach 3 × 20 + 60 min
  (c) symmetrische Nabe (S_q-Untergruppe auf den Stapelrichtungen) als Gegenmodell-Baustein;
      Vorhersage SAT bei q = 5; Tabellenwert §5: Kugel A3/B2 SAT ohne Symmetrie
```
