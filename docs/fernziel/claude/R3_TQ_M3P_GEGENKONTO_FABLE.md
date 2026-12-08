> **Claude-Antwort**
>
> - Modell: claude-fable-5-2
> - Datum: 08.12.2026, 21:54
> - Batch: Auftrag claude:msgbatch_015tu37uPvnVDJVh52eKY3qr, abgegeben 08.12.2026, 21:33, fertig 08.12.2026, 21:34
> - Eingelesene Dateien: speichert die Bridge nicht (siehe Abgabe-Meldung)
> - Tokens: Eingabe 204.041 · Ausgabe 9.456 (davon Denken 2.527)
> - Geschätzte Kosten (Batch, 50 % des Standardpreises, Stand 05.12.2026): ~1,01 US-$ (Eingabe 204.041 × 4 $/M, Ausgabe inkl. Denken 9.456 × 20 $/M; Preisstand 05.12.2026); Schätzung der Bridge, Anthropic liefert keine Kosten
> - Fortsetzung von: einem Batch-Auftrag (ID in der Abgabe-Meldung); Denkblöcke des Ursprungs unverändert an Anthropic zurückgegeben
> - Eingabe erwartet rund 204.024 Tokens (Ursprung: Eingabe 76.024, Ausgabe 128.000), gemeldet 204.041
> - input_transformations: keine (Anthropic hat keinen Denkblock verworfen oder durchgelassen)
> - Denkstufe: high (effort)
> - Datenregel: laut Anthropic kein Training; Batch: Eingabe und Ergebnis bis 29 Tage ab Abgabe gespeichert (markierte Inhalte bis 2 Jahre); kein ZDR
> - stop_reason: end_turn

---

# M3P-Konto mit `d = O(q^{q−2})`: kein Gegenkonto, ein neues Zählhindernis, Rest offen

**Ergebnis.** Ich habe kein vollständiges M3P-Konto gebaut. Beide offenen Wege scheitern in ihrer naheliegenden Form an einem neuen Hindernis (Satz T). Unter M3P ist das Richtungsmengenkonto keine freie Verteilung mehr, sondern die tatsächliche Typverteilung der Würfelpunkte. Das schließt für großes `q` jede Sonderachsenbox und jede Schichtarchitektur aus, bei beliebiger Projektionsregel. Ebenso fallen alle Regeln weg, die je Orientierung von höchstens zwei balancierten Formen abhängen. Die allgemeine Existenzfrage bleibt offen. Bei `q = 9` entscheidet Satz T die Box noch nicht.

**Vorbehalt (Rahmen).** Ich benutze nur die Definition aus dem Auftrag: Flächenvorschrift, lochfreie lokale Zeugen, Kopplung der Projektionsmengen. Die M3-Zählbedingungen aus A2 liegen nicht in der Lesebasis. Die Hindernisse brauchen sie nicht und gelten daher auch für jede strengere Fassung. Es wurde kein Code ausgeführt; alles ist Handrechnung.

Notation: `n = q+2`, `B = q^q`, `J = C(n,2)`. Für eine Fläche `F` mit freien Achsen `i,j` ist `G_F = π_i(F) × π_j(F)` ihr Gitter, also `|G_F| = a_F b_F`.

## 1. Welche lokale Struktur erzwungen ist

**Status: Beweis für (a)–(c) über Abschnitt 2; (d) ist Einordnung.**

- **(a) Schwere Flächen.** Ein Konto mit `d ≤ C q^{q−2}` braucht Flächen mit `min(m_F, q) ≥ 2q/C − O(1)`. Sie haben je Orientierung Dichte `O(q^{−3})`.
- **(b) Dünn belegte Gitter.** Der Hauptteil der Paarinzidenzen muss auf Gitterpunkten mit höchstens `4C` belegten Richtungen liegen. Ein solcher Gitterpunkt ist nur in `O(1)` der `q` Schnitte durch `F` ein Dreieck.
- **(c) Unechtes braucht Haufen von Nichtsingletons.** Ein Zeugenpunkt, der kein echter Punkt ist, liegt in drei paarweise senkrechten Nichtsingleton-Ebenen. Eine belegte Gerade ohne echten Punkt liegt in `q+1` Nichtsingleton-Flächen.
- **(d) Folge für N5 und H2.** Hat eine schwere Fläche Singleton-Ebenen durch ihre Zeugenpunkte, so sind die Zeugen echt und in allen Schnitten gleich. Dann greift die Komplementbedingung von N5. H2 verbietet zusätzlich den billigsten Kitt: Zweierfläche mit Pin neben Singleton-Wänden.

Ein Konto müsste also schwere Flächen mit fast rein zweitypigem Gitter haben, deren senkrechte Ebenen durch die Zeugen pinfreie Nichtsingletons sind. Diese müssten in fast allen ihrer `q` Schnitte wieder an schwere Flächen anschließen, sonst kippt die Effizienz.

## 2. Werkzeuge

### L0. Typen

**Status: Beweis.** Nach G §1 gibt es unter M3P einen globalen Belegtheitsindikator `e(L)`. Setze `τ(p)` = Menge der Richtungen mit belegter Geraden durch `p`, `t(p) = |τ(p)|`, und `A = {p : t(p) = n}`.

1. `{p ∈ F : i,j ∈ τ(p)} = G_F`. Das ist die Definition der Projektionsmengen.
2. Ist `m_F = 1`, so ist `G_F = {p_F}`, und `p_F` liegt im Zeugen jedes der `q` Schnitte durch `F`. Also `p_F ∈ A`, und `A ∩ F = {p_F}`.
3. Ist `p ∉ A` und `i,j ∈ τ(p)`, so ist `F_ij(p)` kein Singleton. Solche `p` liegen also in genau `C(t(p),2)` Gittern von Nichtsingleton-Flächen.
4. Für jede Orientierung gilt `|A| − B = Σ_{F Nichtsingleton} (|A∩F| − 1)`, und das ist höchstens `(q+1)d`.

### L1. Echtheitslemmata

**Status: Beweis.**

- **Zeugen.** Liegt `p ∈ S_C` in einer Singleton-Ebene von `C`, so ist `p ∈ A` (L0.2).
- **Geraden.** Enthält eine belegte Gerade `L` keinen Punkt von `A`, so sind alle `q+1` Flächen durch `L` Nichtsingletons. Sonst läge der Singleton-Punkt auf der einzigen belegten Geraden dieser Richtung in der Fläche, also auf `L`. Je Richtung gibt es höchstens `2d` solche Geraden.
- **Paarüberdeckung.** Für jede belegte Gerade `L` der Richtung `i` und jedes Paar `{k,l}` anderer Richtungen hat der Schnitt `ikl` einen Zeugen auf `L`. Also `Σ_{p∈L} C(t(p)−1, 2) ≥ C(n−1, 2)`.

### Satz T (Trägersatz)

**Status: Beweis.** Sei `𝒩` die Menge der Nichtsingleton-Flächen, beliebig zerlegt in `𝒩^d ⊔ 𝒩^l`, und `U = ⋃_{F∈𝒩^d} G_F`. Dann gilt in jedem M3P-Konto

`(q−1) q^q ≤ (q+1)·|U| + Σ_{F∈𝒩^l} a_F b_F`.

**Beweis.**

1. Jede Fläche enthält in jeder ihrer Richtungen mindestens eine belegte Gerade. Also gibt es je Richtung mindestens `B` belegte Geraden, und `Σ_p t(p) ≥ q·n·B`.
2. Mit `q^n = q²B` folgt `Σ_p (t(p) − 1) ≥ 2qB`.
3. Sei `W = {p ∉ A : t(p) ≥ 2}`. Punkte in `A` tragen je `q+1` bei, Punkte mit `t ≤ 1` nichts Positives. Also `Σ_{p∈W} (t(p)−1) ≥ 2qB − (q+1)|A|`.
4. Mittelt man L0.4 über alle Orientierungen, so ist `(q+1)(|A|−B) = (2/(q+2)) Σ_{F∈𝒩} (|A∩F|−1)`. Damit:
   `Σ_{p∈W} (t(p)−1) + (2/(q+2)) Σ_{F∈𝒩} (|A∩F|−1) ≥ (q−1)B`.
5. Abschätzung der linken Seite:
   - Für `p ∈ W∩U` ist `t(p)−1 ≤ q`.
   - Für `p ∈ W∖U` ist `t(p)−1 ≤ C(t(p),2)`, und das ist nach L0.3 die Zahl der Gitter aus `𝒩^l`, die `p` enthalten.
   - Der `A`-Term über `𝒩^d` ist höchstens `(q+1)|A∩U|`, über `𝒩^l` höchstens `Σ |A∩G_F|`.
6. Summe: `(q−1)B ≤ (q+1)|U| + Σ_{𝒩^l} a_F b_F`. ∎

**Einordnung (Beweis).** Das ist K4a mit echten Richtungsmengen. In C §4.2 durfte das Konto die Paarmomente frei auf Zweiermengen legen (`v_{ij} = (2q/9)d` je OO-Paar, zusammen etwa `2,2 q^{q+1}` Punkte). Unter M3P müssen diese Punkte in den Gittern der aktiven OO-Flächen liegen, also in 20 Schichten mit zusammen `20 q^{q−1}` Punkten.

### Korollare

**Status: Beweis.**

- **K1 (schwere Flächen).** Mit `a_F b_F ≤ (μ_F+2)(m_F−1)`, `μ_F = min(m_F,q)`, und `U = ∅` folgt `max μ_F + 2 ≥ (q−1)q^q/(J·d)`. Für `d = C q^{q−2}` ist das etwa `2q/C`.
- **K2 (beschränkte Typen).** Es ist `Σ_W C(t,2) ≤ (q+2)·J·d` und `Σ_W (t−1) ≥ (q−1)B − (q+1)²d`. Für `d ≤ C q^{q−2}` und großes `q` tragen Punkte mit `2 ≤ t(p) ≤ 4C` mindestens `q^{q+1}/2` zur zweiten Summe bei. Es gibt also mindestens `q^{q+1}/(8C)` solche Punkte.
- **K3 (Schichten).** Liegen die Gitter aller Flächen mit `m_F > μ` in einer Menge `U`, so ist `|U| ≥ (1−o(1)) q^q` bei festem `μ` und `C`. Schichten der Kodimension 3 braucht man dann `Ω(q)` viele, also `d = Ω(q^{q−1})`.

## 3. Bauplan A: Sonderachsenbox mit sonderwertabhängigen OO-Projektionen

**Status: Bauplan Skizze; Ausschluss Beweis.** Größentabelle wie in JA §1.1 mit `K ⊂ [q]`, `|K| = b`. Die Projektionsregel bleibt völlig frei: Sie darf von Sonderwerten, mehreren Summen oder einzelnen Koordinaten abhängen.

| Fläche | aktiv, wenn | `m_F` | Zahl aktiver Flächen je Orientierung | Gittergröße |
|---|---|---:|---:|---|
| OO | alle drei Sonderwerte in `K` | `q+1` | `b³ q^{q−3}` | liegt in `U = {z ∈ K³}`, `|U| = b³ q^{q−1}` |
| OA | beide anderen Sonderwerte in `K` | `b+1` | `b² q^{q−2}` (bei `3(q−1)` Orientierungen) | `≤ (b+1)²` |
| AA | dritter Sonderwert in `K`, Summe 0 | `b²+1` | `b q^{q−2}` (bei 3 Orientierungen) | `≤ (b²+1)²` |
| sonst | – | 1 | – | 1 |

**Hindernis.** Satz T mit `𝒩^d` = OO, geteilt durch `q^{q−2}`:

`q²(q−1) ≤ q(q+1)·b³ + 3(q−1)·b²(b+1)² + 3b(b²+1)²`.

- Für `b = 2` lautet die rechte Seite `8q² + 116q + 42`. Die Ungleichung ist für alle `q ≥ 17` verletzt (`q = 17`: 4624 gegen 4326).
- Für festes `b` ist sie verletzt, sobald `q` etwas größer als `b³` ist.
- Lokale Zeugen gebe ich nicht an: Das Hindernis liegt vor jeder Zeugenwahl.

**Dasselbe für die C-Tabelle** mit `c` Ankern: `q²(q−1) ≤ c(q² + 13q)`. Für `c = 20` ist das ab `q ≥ 33` verletzt. Das ist ein zweiter, von G3 unabhängiger Ausschluss; er braucht keine Pins.

**Reichweite.** Der Ausschluss ist nicht G3 oder H2 (keine Zweierfläche mit Pin nötig), nicht N5 (keine Komplementmengen) und nicht die Kapazitätsbilanz aus JA (die setzte eine gemeinsame Regel `Q(s)` voraus).

## 4. Bauplan B: Regeln aus mehreren Summen oder Linearformen

### B1. Höchstens zwei Formen

**Status: Beweis.** Die Flächendaten jeder Orientierung mögen nur von einem Parameter abhängen, dessen Klassen je mindestens `q^{q−2}` Flächen enthalten. Das trifft auf bis zu zwei balancierte Linearformen der fixierten Werte zu.

1. Aus `d ≤ C q^{q−2}` folgt `m_F ≤ C+1` für alle Flächen.
2. Also `a_F b_F ≤ (C+3)(m_F−1)` und `Σ_𝒩 a_F b_F ≤ (C+3)·J·d`.
3. Satz T mit `U = ∅` verlangt `q²(q−1) ≤ C(C+3)(q+2)(q+1)/2`.
4. Das ist falsch, sobald `q > C(C+3)/2 + 4`.

Das verallgemeinert den Ein-Summen-Ausschluss aus JA §2. Linearität wird nicht gebraucht, nur die Klassengröße.

### B2. Drei oder mehr Formen

**Status: Skizze.** Sei das Konto invariant unter dem Kern einer linearen Abbildung `Λ: Z_q^n → Z_q^s`, mit unabhängigen Bildern je dreier Achsen.

- Je Dreierorientierung gibt es `q^{s−3}` Schnittklassen, jede `q^{n−s}`-fach. Also `d = q^{q+2−s} · Σ_Klassen k`.
- Nach K1 hat eine Klasse `k ≥ 2q/C − O(1)`.
- Für `s ≤ 4` folgt `d ≥ q^{q−2}(2q/C − O(1))`, zu teuer. Nötig ist `s ≥ 5`.
- Ein periodisches Konto ist dann ein endliches Objekt auf `Z_q^5` mit `q+2` Richtungen, etwa `q³` echten Punkten und `O(q)` Überschuss.

Einen Zeugen dafür habe ich nicht. Die naheliegende Wahl, isolierte Zentren wie beim Dreibein, fällt unter L1 und N5: Dort sind alle Geraden außerhalb der Zentrumsgeraden echt, und N5 greift. Einen dritten Bauplan beginne ich nicht.

## 5. Konto

**Status: entfällt.** Es gibt keine Überschussbilanz und keine Konstante `d/q^{q−2}`. Als Nebenergebnis von Satz T (Beweis): Jedes Konto im Sinn des Auftrags hat `d ≥ (2−o(1)) q^{q−2}`, ohne die Zählbedingungen aus A2.

## 6. Handprüfung bei `q = 9`

**Status: Beweis (Handrechnung).**

| Prüfung | Rechnung | Befund |
|---|---|---|
| Satz T an K2 (`n = 11`) | Alle Geraden sind belegt, `A` ist der ganze Würfel, `W = ∅`. Schritt 3: `(q−1)B + q·n(q−1)B − (q+1)(q²−1)B = (q−1)B·[1 + qn − (q+1)²] = 0`. | Gleichheit; K2 wird nicht verboten |
| L0 an `P_3` (C §2.3), Schnitt AAA | Ebene `x = 2` hat nur `(2,2,2)`, beide Projektionen `{2}`. Ebene `x = 0` hat `(0,0,1), (0,1,0)`, Gitter `{0,1}²`. Der Gitterpunkt `(0,0,0)` hat alle drei Geraden belegt und liegt in drei Zweierflächen. | passt zu L0.3 und L1 (`T = 1`) |
| L0 am OAA-Profil (C §2.2, `f(s) = 2`), `t = 0, b = 1` | Punkte `(0,0,0), (0,0,1), (1,1,0), (i,i,x_i)`. Ebene `z_1 = 0` hat Gitter `{0} × {0,1}` (Pin). `(1,1,0)` liegt in der Singleton-Ebene `z_1 = 1`, ist also echt. | passt zu L1 |
| Box `b = 2` | links `648`, rechts `648 + 1044 + 42 = 1734` | Satz T entscheidet bei `q = 9` nicht |
| Box `b = 2`, Kontrolle `q = 21` | links `8820`, rechts `3528 + 2436 + 42 = 6006` | verletzt |
| C-Tabelle, ein Anker | links `648`, rechts `81 + 117 = 198` | verletzt |
| B1 | `648 ≤ 55·C(C+3)`: bei `C = 2` steht rechts `550` | verletzt für `C ≤ 2`, nicht für `C = 3` |

Zusätzlich, bei `q = 15`: Box `b = 2` hat links `3150`, rechts `3582`. Auch dort entscheidet Satz T nicht.

## 7. Grenzen

- **Kleine `q`.** Satz T ist asymptotisch scharf, bei `q = 9` und `q = 15` für die Box mit `b = 2` aber wirkungslos. Dort ist die Box mit sonderwertabhängigen Projektionen weder gebaut noch ausgeschlossen.
- **Effiziente Architekturen.** Satz T verbietet keine Architektur mit isolierten schweren Gittern aus Punkten vom Typ genau 2. Für das Dreibein liefert er gerade die Zentrenzahl `≈ 8q^{q−3}` aus N3. Ob solche Architekturen an lokaler Geometrie scheitern, ist die Kernfrage und hier nicht entschieden.
- **Nächster Schritt (Vermutung).** Aus L1 folgt: `A` trifft jede Singleton-Fläche genau einmal und verfehlt je Orientierung höchstens `d` Flächen. Zu prüfen wäre, ob sich `A` mit `O(d)` Punkten zu einer echten Menge ergänzen lässt. Dann wäre M3P bis auf Konstanten so stark wie echte Arrays.

## 8. Abschluss

**Neues Hindernis, kein Gegenkonto:** Satz T schließt für `q ≥ 17` (Box, `b = 2`) bzw. `q ≥ 33` (C-Tabelle, 20 Anker) jede Schicht- und Boxarchitektur bei beliebiger Projektionsregel aus, außerdem alle Regeln mit höchstens zwei balancierten Formen; ob es ein M3P-Konto mit `d = O(q^{q−2})` aus isolierten, dünn belegten schweren Gittern (periodisch erst ab Korang 5) gibt, bleibt offen.
