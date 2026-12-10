> **Claude-Antwort**
>
> - Modell: claude-fable-5-2
> - Datum: 10.12.2026, 19:21
> - Batch: Auftrag claude:msgbatch_01VoUm6dmkHLFKfg49GzhLMH, abgegeben 10.12.2026, 18:29, fertig 10.12.2026, 18:39
> - Eingelesene Dateien: speichert die Bridge nicht (siehe Abgabe-Meldung)
> - Tokens: Eingabe 113.998 · Ausgabe 77.542 (davon Denken 68.112)
> - Geschätzte Kosten (Batch, 50 % des Standardpreises, Stand 05.12.2026): ~2,01 US-$ (Eingabe 113.998 × 4 $/M, Ausgabe inkl. Denken 77.542 × 20 $/M; Preisstand 05.12.2026); Schätzung der Bridge, Anthropic liefert keine Kosten
> - Denkstufe: high (effort)
> - Datenregel: laut Anthropic kein Training; Batch: Eingabe und Ergebnis bis 29 Tage ab Abgabe gespeichert (markierte Inhalte bis 2 Jahre); kein ZDR
> - stop_reason: end_turn

---

# Der starre Bereich (R) ist für `q ≥ 4` leer: der Mechanismus sind Typ-1-Punkte auf geteilten Geraden, nicht Typ-0-Punkte

**Ergebnis.**
- **Beweis (neu, Lemma E):** In der ganzen robusten Klasse gilt eine Ungleichung zwischen den Typ-1-Punkten auf belegten und auf leeren Geraden schwerer Flächen.
- **Beweis (neu, Satz L):** Unter (R) erzwingt Lemma E `Σ_F (3m_F − q)(q − 2m_F + 1) ≤ 0`, also `m_F = (q+1)/2` für jede schwere Fläche. Lemma W lässt das nur für `q ≤ 3` zu. **Die Klasse unter (R) ist für jedes `q ≥ 4` leer**, also auch für `q = 6, 8, 9`.
- **Folge:** Lemma Z gilt in (R) leer. Die gesuchte Schranke `n₀ = ω(q^{q+1})` ist dort gegenstandslos, eine Übertragung der `q = 3`-Struktur innerhalb von (R) unmöglich.
- **Teilfrage 1:** `q = 3` ist der einzige Fall, in dem alle Geraden schwerer Flächen gesättigt sind (`λ = q − 1`) und Lemma W das zulässt.
- **Teilfrage 2:** Die Überdeckungs-Lesart stimmt, ein Lloyd-Argument trägt aber nicht. Der Mechanismus ist die Zählung aus Lemma E.
- **Teilfrage 3:** Entfällt für `q = 6` (durch Beweis leer). Ich schlage eine billige Prüfung bei `q = 4` vor (§5).
- **Offen:** der Bereich unterhalb von (R). Die genaue Stelle steht in §4.

Alles ist Handrechnung in einem Durchgang, ohne Code und nicht gegengelesen. Satz L ist kurz, aber stark; er sollte zuerst gegengelesen werden.

**Lesebasis.** Die mitgeschickten Dateien:
- KERN_BELEGUNG (ganz);
- Gegenlese KERN_BELEGUNG (§1–§4, §6);
- F4A (§0–§4, aus dem Anhang nur die Wortliste des ersten Zeugen);
- KERN_DICHTE mit Prüfung;
- TEILPERM_ROBUST (§0–§2, §4);
- THEOREMS §4.

TEILPERM_GLOBAL, VIERWÜRFEL, K2_INSELN und SPEKTRAL lagen nicht bei.

## 0. Bezeichnungen

Wie in ROBUST §0. Zusätzlich setze ich für jede Gerade `ℓ` den **Spielraum** `s(ℓ) = q − 1 − λ(ℓ) ≥ 0`.

C1^w (Status B) lautet damit:
- `ℓ` belegt: `n₂(ℓ) = λ(ℓ)`, und es gibt keinen Typ-0-Punkt auf `ℓ`. Also `n₁(ℓ) = s(ℓ)`.
- `ℓ` leer: `n₂ − n₀ = 1 + λ` und `n₀ + n₁ + n₂ = q`. Also `n₁(ℓ) + 2n₀(ℓ) = s(ℓ)`.

## 1. Lemma E: Abgleich der Typ-1-Punkte

**Lemma E. Status: Beweis.** In `𝔓^rob(ε)`, für jedes `ε`, gilt

`Σ_{κ belegt} D(κ)·s(κ) + 2·Σ_{ℓ leer, D(ℓ)≥1} n₀(ℓ) ≤ Σ_{ℓ leer, D(ℓ)≥1} s(ℓ)`.

**Beweis.**
1. Sei `𝒫` die Menge der Paare `(x, F)`: `x` ist leer vom Typ 1, `κ_x` seine einzige belegte Gerade, `F ⊃ κ_x` eine schwere Fläche. Nach C1^w ist `|𝒫| = Σ_{κ belegt} D(κ)·n₁(κ) = Σ D(κ)s(κ)`.
2. Ordne `(x, F)` das Paar `(x, ℓ)` zu, wobei `ℓ` die zweite Gerade von `F` durch `x` ist. Dann gilt:
   - `ℓ` ist leer, denn `x ∉ S` und `x` hat Typ 1.
   - `D(ℓ) ≥ 1`, denn `ℓ ⊂ F`.
   - `x` ist ein Typ-1-Punkt von `ℓ`.
3. Die Zuordnung ist injektiv: `x` bestimmt `κ_x`, und `F` ist die von `κ_x` und `ℓ` aufgespannte Fläche.
4. Also `|𝒫| ≤ Σ_{ℓ leer, D≥1} n₁(ℓ) = Σ_{ℓ leer, D≥1} (s(ℓ) − 2n₀(ℓ))`. ∎

**Lesart.** Aus Sicht einer schweren Fläche `F` sitzen die Typ-1-Punkte ihrer belegten Geraden an den Stellen (Punktspalte, freie Zeile). Jeder liegt auf einer leeren Geraden von `F`. Liegt diese leere Gerade in mehreren schweren Flächen, so müssen sich diese ihren Vorrat `s(ℓ)` teilen. Jeder Typ-1-Punkt gehört nur zu der Fläche, die seine belegte Gerade enthält.

**Einordnung. Status: Beweis.** Lemma E ist keine Summe der Typidentität. C1^w und C2^w zählen Typen je Gerade und je Fläche. Lemma E benutzt zusätzlich, welche Richtung die belegte Gerade eines Typ-1-Punktes hat.

## 2. Satz L: (R) ist für `q ≥ 4` leer

**Satz L. Status: Beweis** (auf D^rob, C1^w, C2^w und Lemma W, alle B).
In `𝔓^rob` mit (R) gilt

**(L1)** `Σ_{F schwer} (3m_F − q)(q − 2m_F + 1) + 2·Σ_{ℓ leer, D=2} n₀(ℓ) ≤ 0`.

Daraus folgt `m_F = (q+1)/2` für jede schwere Fläche und `q ≤ 3`.

**Beweis.**
1. *Struktur.* Nach D^rob.2 liegt jede Gerade einer schweren Fläche in genau zwei schweren Flächen. Diese haben verschiedene zweite Richtungen und spannen einen Kreuzwürfel auf. Nach D^rob.1 sind sie gleich groß, mit Größe `m_ℓ`. Also `λ(ℓ) = 2(m_ℓ − 1)` und `s(ℓ) = q − 2m_ℓ + 1`.
2. *Geraden je Fläche.* Eine schwere Fläche `F` ist eine Teilpermutation mit `m_F` Punkten. Sie hat `2m_F` belegte und `2(q − m_F)` leere Geraden. Jede davon liegt in genau zwei schweren Flächen der Größe `m_F`. Für jede Funktion `φ` gilt daher:
   - `Σ_{κ belegt, D=2} φ(m_κ) = Σ_F m_F·φ(m_F)`;
   - `Σ_{ℓ leer, D=2} φ(m_ℓ) = Σ_F (q − m_F)·φ(m_F)`.
3. *Einsetzen in Lemma E.* Links steht `Σ_F m_F·2(q − 2m_F + 1)`, rechts `Σ_F (q − m_F)(q − 2m_F + 1)`. Die Differenz ist (L1).
4. *Vorzeichen.* (R) heißt `3m_F > q + 2`, also `3m_F − q ≥ 3`. Aus C2^w folgt `q − 2m_F + 1 ≥ 0`. Jeder Summand in (L1) ist `≥ 0`, also sind alle null: `m_F = (q+1)/2` für jede schwere Fläche.
5. *Lemma W.* Schwere Flächen gibt es (`d > 0` nach Lemma B). Lemma W verlangt `m̄ ≤ q(q−1)/(2q−3)`. Mit `m̄ = (q+1)/2` heißt das `(q+1)(2q−3) ≤ 2q(q−1)`, also `q ≤ 3`. ∎

**Schritt 5 ohne die Mittelwertform.** Bei `m = (q+1)/2` verlangt Lemma W in jedem Kreuzwürfel `ω_Q = 2`. Es ist `Σ_Q ω_Q ≤ Σ_Q o_Q = Σ_F m_F = H(q+1)/2` bei `qH/3` Kreuzwürfeln. Also `2q/3 ≤ (q+1)/2`, das heißt `q ≤ 3`.

**Der durchsichtigste Fall (`q` gerade, alle `m_F = q/2`; das ist bei `q = 6, 8, 10` erzwungen). Status: Beweis.**
- Jede Gerade einer schweren Fläche hat `s = 1`.
- Eine leere solche Gerade `ℓ ⊂ F ∩ F₂` trägt also genau einen Punkt vom Typ `≤ 1`, und er hat Typ 1.
- Nach C2^w ist `n₁(F) + 2n₀(F) = q(q − 2m + 1) = q`. Die Stellen (Punktzeile, freie Spalte) und (freie Zeile, Punktspalte) liefern schon `2m(q − 2m + 1) = q` Typ-1-Punkte. Also hat jede Stelle im freien Block von `F` Typ 2.
- Der Typ-1-Punkt von `ℓ` liegt deshalb in einer Punktspalte von `F`; seine belegte Gerade hat die zweite Richtung von `F`.
- Dasselbe gilt für `F₂`, mit dessen zweiter Richtung. Ein Typ-1-Punkt hat aber nur eine belegte Gerade. Widerspruch.

**Korollare.**
- **L.a. Status: Beweis.** Die Klasse unter (R) ist genau für `q = 3` nichtleer (F4-A). Für `q = 6, 8, 9` und alle weiteren ist sie leer. W1 (`q = 5, 7`) ist ein Spezialfall.
- **L.b. Status: Beweis.** `𝔓^rob(ε)` ist leer für `ε > 1/3 + 2/(3q)` und `q ≥ 4`. Lemma Z gilt dort leer.
- **L.c. Status: Beweis.** Jedes Mitglied von `𝔓^rob` mit `q ≥ 4` hat eine schwere Fläche mit `3(m_F − 1) ≤ q − 1`.
- **L.d. Status: Beweis.** Lemma N bleibt richtig, hat aber für `q ≥ 4` keinen Anwendungsfall. Das Ziel `n₀ = ω(q^{q+1})` in (R) entfällt.
- **L.e. Status: Skizze, zu prüfen.** ROBUST §4 sagt „Exaktes `𝔓₃`: (R) gilt“. Stimmt das, so ist `𝔓₃` für `q ≥ 4` leer. Die Definition steht in TEILPERM_GLOBAL; die Datei lag nicht bei.
- **L.f. Status: Beweis (der Abhängigkeit).** (L1) braucht von (R) nur die Kernstruktur: `D ∈ {0, 2}` und gleich große Partner. Wo sie gilt, ist im mit `q − 2m + 1` gewichteten Mittel `m ≤ q/3`, oder alle Flächen sind gesättigt. D^rob beweist die Kernstruktur aber nur für `m > (q+2)/3`. Der starre Kern schließt sich selbst aus.

**Bemerkung (einheitliches `D`). Status: Beweis unter der genannten Annahme.** Liegt jede Gerade schwerer Flächen in genau `D` schweren Flächen gleicher Größe `m`, so gibt Lemma E `(q − 1 − D(m−1))·((D+1)m − q) ≤ 0`. Also ist `m ≤ q/(D+1)` oder `D(m−1) = q − 1`.

## 3. Teilfrage 1: was `q = 3` möglich macht

**Status: Beweis.**
- Bei `q = 3` ist `m = 2 = (q+1)/2`. Jede Gerade einer schweren Fläche hat `s = q − 2m + 1 = 0`; sie ist **gesättigt**.
- Folgen für jedes Mitglied bei `q = 3`:
  - Auf einer belegten Geraden einer schweren Fläche sind beide leeren Punkte Typ 2.
  - Auf einer leeren sind alle drei Punkte Typ 2.
  - Nach C2^w sind alle sieben leeren Stellen einer schweren Fläche Typ 2.
  - Punkte vom Typ 0 oder 1 liegen in keiner schweren Fläche.
- Lemma E lautet dann `0 ≤ 0`.
- Sättigung mit `D = 2` verlangt `m = (q+1)/2`. Lemma W verlangt dann `ω_Q = 2` in jedem Kreuzwürfel. Die mittlere Belegung der Zentrumsgeraden ist `3m/q = 3(q+1)/(2q)`, und das erreicht 2 nur bei `q = 3`.

**Antwort.**
- An `q = 3` hängt die Gleichheit `3(q+1)/(2q) = 2`. An `m = 2` hängt die Sättigung.
- Auf `q = 6, 8, 9` überträgt sich innerhalb von (R) nichts (Satz L).
- Übertragbar ist nur das Muster „belegte Geraden schwerer Flächen gesättigt“. Dann ist `D = (q−1)/(m−1) ≥ 3` und `m ≤ (q+2)/3`. Das liegt genau im Komplement von (R) (**Vermutung**, dass dort etwas existiert; nicht untersucht).

## 4. Teilfrage 2: Mechanismus und neue Stelle

**Überdeckungs-Lesart. Status: Beweis.** `n₀ = 0` heißt: `S` hat Überdeckungsradius 1, und jeder leere Punkt liegt auf höchstens zwei belegten Geraden. Deine Lesart ist richtig.

**Lloyd trägt nicht. Status: Beweis.**
- Mit `f = 1_S` und der Abstand-1-Matrix `A` gilt `(I + A)f = 1 + 1_{Z₂} − 1_{Z₀}`.
- Die Eigenwerte von `I + A` auf Charakteren vom Gewicht `j` sind `θ_j = q² + q − 1 − jq`. Keiner ist null. Der kleinste Betrag ist 1, bei `j = q + 1`.
- Parseval gibt nur `n₂ + n₀ ≥ N(1 − N/q^{q+2})`, weit schwächer als die Bilanz `n₂ ≥ (q−1)B`.
- Das zweite Moment `fᵀ(I+A)²f` gibt genau `n₂ = Σ m_F(m_F − 1)`, nichts Neues.
- Tietäväinen–van Lint habe ich nicht benutzt. Ich sehe keine Anwendung (**Vermutung**).

**Der Mechanismus. Status: Beweis.** Er liegt bei den Typ-1-Punkten (Lemma E), nicht bei den Typ-0-Punkten. Im starren Bereich werden keine Typ-0-Punkte erzwungen; der Bereich ist leer.

**Die neue Stelle. Status: offen.** Es bleibt der Bereich unterhalb von (R): Nach L.c hat jedes Mitglied Flächen mit `m_F ≤ (q+2)/3`. Dazu zwei Feststellungen.

1. **Anheftung. Status: Beweis.** Für jede schwere Fläche `F ∥ {i,j}` in `𝔓^rob` gilt `Σ_{ℓ ⊂ F, ℓ ∥ i} (D(ℓ) − 1) ≥ q`, ebenso für `j`.
   - Für jedes der `q` äußeren `c` hat `Q_c(F)` Überschuss `≥ m_F − 1 ≥ 1` in jeder Orientierung (W0.1).
   - Der Würfel enthält also eine schwere `{i,c}`-Fläche. Sie trifft `F` in einer `i`-Geraden.
   - Verschiedene `c` geben verschiedene Flächen.

   Die Geraden einer schweren Fläche haben also im Mittel `D ≥ 2`, in der ganzen Klasse.
2. **Wo Lemma E nicht greift. Status: Beweis (der Abhängigkeit).** Die linke Seite verschwindet, wenn die belegten Geraden schwerer Flächen gesättigt sind (`λ = q − 1`). Das verlangt `D ≥ 3` oder Partner verschiedener Größe. Genau dort enden Lemma E und Satz L.

Was jetzt zu zeigen oder zu bauen wäre: Mitglieder von `𝔓^rob` mit gesättigten oder gemischten Geraden unterhalb von (R). Der kleinste Fall ist `q = 4`. Dort ist `m = 2` erzwungen, `D ≤ 3`, und Sättigung heißt `D = 3`. Für `1/4 < ε ≤ 1/3` fehlt weiter die Würfelstruktur. Für `ε ≤ 1/4` gibt es das Doppel-Dreibein.

## 5. Teilfrage 3: entfällt für `q = 6`; Vorschlag für `q = 4`

`q = 6` ist durch Satz L entschieden; F4-B wird nicht gebraucht.

**Vorschlag F5 (nicht gerechnet).**
- *Klasse bei `q = 4`.* Wegen `m_F ≤ 5/2` sind alle schweren Flächen Paare. Die Bilanz lautet `11d = 768 + n₀` (**Beweis**: `J = 15`, `15·2 − 19 = 11`, `(q−1)B = 768`). Also `d ≥ 70` und `N ≥ 326`.
- *Schritt 1, ohne Löser.* Prüfe, ob das ca-tools-`CA(340; 4, 6, 4)` in der Klasse liegt: Geradeneinfachheit, alle Flächen mit 1 oder 2 Punkten, Zellregel. Falls ja, muss `n₀ = 11·84 − 768 = 156` sein. Dann wäre zu messen: die Verteilung von `D` auf belegten und leeren Geraden und beide Seiten von Lemma E.
- *Schritt 2, optional.* Das F4-A-Modell in `[4]⁶` für `326 ≤ N < 340`: 4.096 Variablen, etwa 2,2 Millionen Dreierklauseln. Ein Zeuge unterböte den Tabellenwert 340. Ich erwarte UNSAT oder Zeitüberschreitung (**Vermutung**).
- *Gate.*
  - `N ≤ 325` muss über die Bilanz scheitern.
  - Der Prüfer rechnet an jedem Zeugen C1^w je Gerade und Lemma E nach.
  - Negativkontrolle: eine Fläche mit drei Punkten.

## 6. Kontrollen

**Status: Beweis (Handrechnung).**
- **(L1) im Fenster (R):**

  | `q` | `m` | `(3m − q)(q − 2m + 1)` |
  |---|---|---|
  | 6 | 3 | 3 |
  | 8 | 4 | 4 |
  | 9 | 4 | 6 |
  | 9 | 5 | 0 |
  | 10 | 5 | 5 |

  Bei `q = 9` bleibt nur `m = 5`, und Lemma W gibt `m̄ ≤ 24/5 < 5`.
- **`q = 3` am ersten F4-A-Zeugen**, Fläche `012**` mit den Punkten `01212` und `01220`. Alle sieben leeren Stellen haben Typ 2:

  | Stelle | belegte Nachbarn |
  |---|---|
  | `01200` | `11200`, `01220` |
  | `01201` | `21201`, `02201` |
  | `01202` | `01102`, `01212` |
  | `01211` | `00211`, `01212` |
  | `01221` | `01021`, `01220` |
  | `01210` (Zelle) | `01212`, `01220` |
  | `01222` (Zelle) | `01212`, `01220` |

  Die zwei leeren Geraden der Fläche tragen also nur Typ-2-Punkte, wie `s = 0` verlangt.
- **Zählung in Satz L bei `q = 3`, `N = 33`:** 60 schwere Flächen mit je 2 leeren Geraden, jede in zwei Flächen, also 60 leere Geraden mit `D = 2` und je drei Typ-2-Punkten. Die 180 leeren Geraden mit `D = 0` tragen je einen. Zusammen 360, das sind `120·3` Inzidenzen (Typ-2-Punkt, leere Gerade). Passt.
- **Formel für leere Geraden:** `n₁ + 2n₂ = q + 1 + λ` und `n₀ + n₁ + n₂ = q` geben `n₁ + 2n₀ = q − 1 − λ`. Die Zahl `q + 1` ist die Zahl der Flächen durch eine Gerade bei `n = q + 2`.

**Rechenkontrolle für die Gegenlese (Vorschlag, klein).**
- An allen sieben F4-A-Zeugen: jede Gerade schwerer Flächen hat `n₀ = n₁ = 0`, und beide Seiten von Lemma E sind 0.
- An zufälligen geradeneinfachen Mengen mit Typ `≤ 2` in `[4]⁴` oder `[4]⁵`: `n₂(κ) = λ(κ)` auf belegten Geraden, `Σ_{x∈ℓ} t(x) = Σ_{F⊃ℓ} m_F` auf leeren, und die Injektion aus Lemma E. Diese Schritte brauchen keine Lochfreiheit.

## 7. Tabelle

| Teilfrage | Ergebnis | Status | was fehlt |
|---|---|---|---|
| 1, `q = 3` | Sättigung `s = 0` aller Geraden schwerer Flächen; mit Lemma W nur bei `q = 3` verträglich | Beweis | – |
| 1, Übertragung auf `q = 6, 8, 9` | innerhalb von (R) unmöglich; nur das Muster „gesättigt mit `D ≥ 3`“ unterhalb von (R) denkbar | Beweis / Vermutung | Existenz unterhalb von (R) |
| 2, Überdeckungs-Lesart | richtig; Lloyd und Parseval geben nichts über die Bilanz hinaus | Beweis | – |
| 2, Lemma E | `Σ_{κ belegt} D·s + 2Σ n₀ ≤ Σ_{ℓ leer, D≥1} s` in ganz `𝔓^rob` | Beweis | Gegenlese |
| 2, Satz L | unter (R): `Σ_F (3m_F − q)(q − 2m_F + 1) ≤ 0`, also `m_F = (q+1)/2` und `q ≤ 3`; (R) leer für `q ≥ 4` | Beweis | Gegenlese (vorrangig) |
| 2, Ziel `n₀ = ω(q^{q+1})` in (R) | gegenstandslos; Lemma Z gilt in (R) leer | Beweis | – |
| 2, `𝔓₃` | leer für `q ≥ 4`, falls `𝔓₃ ⊂ 𝔓^rob ∩ (R)` | Skizze | Abgleich mit TEILPERM_GLOBAL |
| 2, unterhalb von (R) | Anheftung: mittleres `D ≥ 2` je schwerer Fläche; Lemma E leer bei gesättigten Geraden | Beweis / offen | Struktur für `m ≤ (q+2)/3`; Lemma Z dort |
| 3 | `q = 6` durch Beweis erledigt; Vorschlag F5 (`q = 4`: Zugehörigkeit des `CA(340)`, dann `326 ≤ N < 340`) | Vorschlag, nicht gerechnet | Rechnung |

**Für die Gegenlese.** Tragend sind fünf Stellen:
1. C1^w in der Spielraumform: `n₁(κ) = q − 1 − λ(κ)` auf belegten Geraden und `n₁ + 2n₀ = q − 1 − λ` auf leeren, mit `q + 1` Flächen je Gerade.
2. Lemma E, Schritte 2 und 3: Die zweite Gerade von `F` durch einen Typ-1-Punkt ist leer und hat `D ≥ 1`; die Zuordnung `(x, F) ↦ (x, ℓ)` ist injektiv.
3. Satz L, Schritt 2: `2m_F` belegte und `2(q − m_F)` leere Geraden je schwerer Fläche, jede in genau zwei gleich großen schweren Flächen (D^rob.1 und .2).
4. Satz L, Schritt 4: `3m_F − q ≥ 3` aus (R) und `q − 2m_F + 1 ≥ 0` aus C2^w.
5. Satz L, Schritt 5: `(q+1)/2 ≤ q(q−1)/(2q−3)` genau für `q ≤ 3`; dazu die direkte Fassung über `ω_Q = 2`.
