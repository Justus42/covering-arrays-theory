# p = 11: Zyklisches Tripel im 7-Netz

21.12.2026 · Opus (Claude Code) · Branch `claude/p11-zyklisch-7netz` · Code: [`scripts/fernziel/p11_zyklisch/`](../../scripts/fernziel/p11_zyklisch/) (`run_all.sh`, `teillauf.sh`, `output.txt`, `SHA256SUMS`).

Grundlage:
- Nr. 343 ([`R4_MOORHOUSE_ASTRA.md`](R4_MOORHOUSE_ASTRA.md), Nachträge 150/151): Zwei zyklische Tripel mit gemeinsamem Klassenpaar erzwingen bei `p = 11` ab 7 Klassen ein desarguessches Netz.
- Evans/Pott-Netze (Nr. 347, [`DREITEILNETZE_DATEN_OPUS.md`](DREITEILNETZE_DATEN_OPUS.md) §4).
- Vorschlag Dot (ChatGPT), hier ausgeführt.

**Frage.** Kann ein Netz der Ordnung 11 mit 7 Klassen, das ein zyklisches 3-Teilnetz hat, ohne ein zweites zyklisches Tripel auskommen, das zwei Klassen mit dem ersten teilt?
- Nach Nr. 343 ist das gleichwertig zu: Gibt es ein nicht desarguessches 7-Netz der Ordnung 11 mit zyklischem Tripel?
- Der Fall ohne zyklisches Tripel bleibt außen vor.

## Ergebnis in Kürze

- **`p = 11`: nicht entschieden.** Die vollständige Aufzählung ist nicht gelaufen.
  - Hochrechnung vor dem Volllauf: rund `1,9·10¹⁰` Suchknoten.
  - Das sind etwa 15 h Wanduhr auf den 4 Kernen hier, mehr als die Grenze von 6 h. Nach der Abbruchregel deshalb gemeldet statt durchgezogen (§4).
  - Es fehlen genau die Netze, die eine Linie aus den beiden H-Bahnen `𝒯_0` oder `𝒯_2` enthalten (je 3 630 Transversalen, §4.3). Dafür reichen etwa 51 CPU-Stunden mit dem vorhandenen Programm.
- **Zwei Teilergebnisse für `p = 11`**, jedes vollständig in seiner Klasse. Keines ist eine Aussage über alle 7-Netze.
  - **T (translationsinvariante Klassen):** Hat jede der vier weiteren Klassen eine nichttriviale Translationssymmetrie, so ist das 7-Netz desarguessch. Das sind 126 normierte Netze in 2 Isomorphieklassen.
    - Bei 6 Klassen gibt es in dieser Klasse genau die 4 Evans/Pott-Netze als nicht desarguessche Netze, dazu 84 normierte desarguessche.
  - **O (minimaler Linientyp `≥ 3`):** Unter allen 7-Netzen, deren 44 neue Linien sämtlich außerhalb von `𝒯_0 ∪ 𝒯_2` liegen, ist jedes desarguessch.
    - Vollständige Suche, `2,65·10⁹` Knoten, 2,1 h auf 4 Threads.
    - Gefunden wurden nur 56 normierte Netze in 2 Isomorphieklassen, beide desarguessch.
  - In beiden Teilklassen gilt also: kein 7-Netz mit zyklischem Tripel kommt ohne zweites zyklisches Tripel mit gemeinsamem Paar aus.
- **Pilot `p = 7`, vollständig** (zwei unabhängige Programme, Abgleich je Isomorphieklasse):
  - Es gibt 635 Partner des zyklischen Quadrats, aber nur 10 orthogonale Paare.
  - **Jedes 5-Netz mit zyklischem Tripel ist desarguessch.** Das ist eine Isomorphieklasse, konsistent mit Nr. 343.
  - Das Evans-4-Netz (`|Aut| = 126`) erscheint als maximales Netz.
  - **Zusätzlich** gibt es zwei maximale 4-Netze mit **genau einem** zyklischen Tripel (`|Aut| = 6`, Rang `4p − 4 = 24`).
  - Bei `p = 7` lautet die Antwort auf die Frage also: ja bei 4 Klassen, nein ab 5 Klassen.
- **Stufenzahlen `p = 11`:**
  - 37 851 Transversalen, davon 3 441 durch den Ursprung.
  - 2 079 705 Paare von Ursprungsgraphen, die sich nur im Ursprung treffen.
  - Etwa `7,4·10¹²` Partner (Schätzung), also etwa `2,1·10⁹` je Ursprungsgraph. Deshalb ist der Weg „erst alle Partner, dann 4-Cliquen“ unmöglich. Stattdessen wurden Stufe 2 und 3 in eine gemeinsame Suche über alle vier Klassen zusammengelegt (§2).
- Rechenzeit: siehe Laufprotokoll (§8). Keine Meldung nach außen; THEOREMS, RUN_LOG, STATUS und FERNZIEL unverändert, wie beauftragt.

## 1. Normierung und Symmetrie

**Anker.**
- Jedes zyklische 3-Netz der Ordnung `p` ist isomorph zum Netz mit den Klassen `x = c`, `y = c`, `x + y = c` auf `F_p²`; das ist die Definition von „zyklisch“.
- Ein Netz mit zyklischem Tripel ist also isomorph zu einem Netz, das diese drei **Ankerklassen** enthält. Es genügt, solche Netze aufzuzählen.

**Weitere Klassen.**
- Eine Linie einer weiteren Klasse trifft jede Ankerlinie genau einmal. Also ist sie Graph `y = h(x)` einer Permutation `h`, für die `x + h(x)` ebenfalls Permutation ist: eine Transversale des Cayleyquadrats von `Z_p`.
- Eine weitere Klasse ist eine Zerlegung der `p²` Punkte in `p` disjunkte Transversalen; sie heißt hier **Partner**.
- Zwei Partner sind orthogonal, wenn sich je zwei ihrer Linien genau einmal treffen.
- Jeder Partner hat genau eine Linie durch den Ursprung, seinen **Ursprungsgraphen** (`h(0) = 0`).
- Ein `(3+K)`-Netz mit Ankern ist dasselbe wie eine Menge von `K` paarweise orthogonalen Partnern.

**Symmetriegruppe `H`.**
- `H` besteht aus den affinen Abbildungen `v ↦ Av + t` mit `t ∈ F_p²` und `A ∈ H_0 = ⟨sI, (x,y)↦(y,x), (x,y)↦(x,−x−y)⟩`, wobei `s` eine Primitivwurzel ist.
- `H_0` permutiert die drei Ankerrichtungen. Es hat die Ordnung `6(p − 1)`: Skalare mal `S_3`, denn `PGL(2, p)` ist scharf 3-transitiv auf den Richtungen.
- Jedes `h ∈ H` bildet Ankerklassen auf Ankerklassen ab, Transversalen auf Transversalen, Partner auf Partner, und erhält Orthogonalität. Also bildet `H` Lösungen auf Lösungen ab.
- Für die Vollständigkeit wird nur das gebraucht.
- Tatsächlich ist `H` die volle Automorphismengruppe des Ankernetzes (Handargument):
  - Die Autotopien von `(Z_p, +)` sind `(x ↦ ax + b, y ↦ ay + c, z ↦ az + b + c)`, also Elemente von `H`.
  - Jede Vertauschung der drei Klassen wird von `⟨σ_1, σ_2⟩` realisiert.
  - Für Teilergebnis O wird das benutzt (§5.2).
- Gerechnet (`netz info`): `|H_0| = 36` bzw. `60`. Die Ursprungsgraphen zerfallen in 4 bzw. 63 Bahnen unter `H_0`. Die Transversalen zerfallen in **11 Bahnen unter `H`** (`p = 11`).

**Typ und minimaler Typ (Translationen ausgenutzt).**
- Für eine Linie `L` und einen Punkt `q ∈ L` ist `L − q` ein Ursprungsgraph. Sein **Typ** `τ(L, q)` ist die Nummer seiner `H_0`-Bahn. Die Bahnen sind nach absteigender Länge nummeriert, bei gleicher Länge nach dem kleinsten Index.
- Für `h = (A, t)` gilt `h(L) − h(q) = A(L − q)`, also `τ(h(L), h(q)) = τ(L, q)`.
- `minTyp(L) = min_{q∈L} τ(L, q)` ist auf `H`-Bahnen konstant. Bei `p = 11` nimmt er genau die 11 Werte `0, 2, 3, 5, 6, 14, 17, 24, 25, 60, 62` an, einen je `H`-Bahn. Ihre Größen sind 3630, 3630, 7260, 7260, 7260, 726, 3630, 726, 3630, 66, 33.
- Die Bahnen 60 und 62 sind die linearen Transversalen `y = mx + c`.

**Satz (Reduktion; Handbeweis, Begründung vollständig hier).** Sei `N` ein Netz mit Ankern, und sei `m` das Minimum von `τ` über alle Inzidenzen (Linie einer weiteren Klasse, Punkt darauf). Dann liegt in der `H`-Bahn von `N` ein Netz `N'` mit:
1. der Vertreter `rep(m)` der `H_0`-Bahn `m` ist Linie von `N'` durch den Ursprung;
2. jede Linie `L'` von `N'` hat `minTyp(L') ≥ m`.

*Beweis.*
- Wähle eine Inzidenz `(L, q)` mit `τ = m`.
- Verschiebe um `−q` und wende das `A ∈ H_0` mit `A(L − q) = rep(m)` an.
- Teil 2 folgt aus der Invarianz von `τ`. `□`

**Suchschema je `o`.**
- Klasse 1 enthält `rep(o)`. Die übrigen `K − 1` Klassen werden nach dem Index ihres Ursprungsgraphen geordnet. So entsteht jede ungeordnete Klassenmenge genau einmal je Rahmen.
- Alle Linien haben `minTyp ≥ o`.
- Ist `minTyp(rep(o)) < o`, gibt es nichts zu suchen. Das betrifft bei `p = 11` alle `o` außer den 11 genannten.
- Mehrfachfunde derselben Isomorphieklasse werden erst am Ende über die kanonische Form zusammengefasst.

## 2. Methode (Stufen 1–4)

**Stufe 1: Transversalen.**
- Alle Permutationen `h` mit `x + h(x)` bijektiv, per Rücksetzsuche.
- Kontrolle: 133 bzw. 37 851, durch den Ursprung 19 bzw. 3 441 (`netz info`, `analyse.py pilot7`).
- Lineare Ursprungsgraphen: `y = mx` mit `m ∉ {0, −1}`, also 5 bzw. 9.

**Stufe 2: lokaler Filter.**
- Ursprungsgraphen, die sich paarweise nur im Ursprung treffen: bei `p = 7` sind es 47 von 171 Paaren, bei `p = 11` 2 079 705 von 5 918 520 Paaren (`netz pairs`).

**Stufe 3: Partner und Orthogonalität.**
- *Messung zuerst, wie verlangt* (`partner_schaetzer`, exakte Überdeckung mit Wahl des engsten Punkts):
  - `p = 7`: exakt 635 Partner, je Bahn 15/39/39/22.
  - `p = 11`: Knuth-Schätzer mit 2000 Pfaden je Bahn gibt `7,37·10¹²` Partner (Standardfehler `2,1·10¹¹`), im Mittel `2,1·10⁹` je Ursprungsgraph, bei allen 63 Bahnen zwischen etwa `2·10⁹` und `3·10⁹`.
  - Ein erster direkter Versuch, die Partner eines einzigen Ursprungsgraphen aufzuzählen, war nach 5 min nicht fertig.
- Die Liste aller Partner und danach 4-Cliquen ist daher ausgeschlossen.
- *Umsetzung statt dessen (`netz.c`):* gemeinsame Tiefensuche über alle `K` Klassen.
  - **Büschelphase:** `g_1 = rep(o)`, dann `g_2 < g_3 < g_4` aus den Ursprungsgraphen mit `minTyp ≥ o`, paarweise nur im Ursprung schneidend. Das ist Stufe 2.
  - **Ergänzungsphase:** offene Zellen (Punkt, Klasse) in der Reihenfolge der wenigsten Kandidaten. Kandidaten der Klasse `c` sind Transversalen mit `minTyp ≥ o`, disjunkt zu den Linien von `c` und mit genau einem Schnittpunkt mit jeder gewählten Linie jeder anderen Klasse. Das ist Stufe 3: jeder Graph ergänzt sich zum vollen Partner, und die Partner sind paarweise orthogonal.
  - Nach jeder Wahl Vorwärtsprüfung: Hat irgendeine offene Zelle keinen Kandidaten mehr, wird verworfen.
  - Bitmengen `D[u]` (disjunkt) und `E[u]` (genau ein Schnittpunkt) über alle 37 851 Transversalen, zusammen 358 MB.
  - Ein vollständiger Zustand ist genau ein Netz mit Ankern. Verworfen wird nur, was nicht ergänzbar ist, also ist die Suche vollständig.
- *Kostenschätzung:* Knuth-Schätzer auf demselben Suchbaum (`netz est`), geprüft gegen die exakt durchgerechneten Teilbäume (§5.2, Tabelle).

**Stufe 4: Auswertung je Netz** (`analyse.py`, `canon.c`):

| Größe | Prüfweg 1 | Prüfweg 2 | Prüfweg 3 |
|---|---|---|---|
| Tripel zyklisch | **W**: explizite Isotopie zu `(Z_p,+)` aus der Hauptloop (Erzeugerpotenzen), dann Prüfung von `γ(L(i,j)) = γ(u_i) + γ(v_j)` an allen `p²` Zellen (Python) | **A**: Hauptloop am Punkt 0 assoziativ (Albert; Gruppe der Primordnung ist `Z_p`), unabhängig in `canon.c` und in Python | **R** (nur Vertreter): `p`-Rang des 3-Teilnetzes `= 3p − 3` (Moorhouse Thm. 3.3) |
| desarguessch | **D1**: nach Normierung an einem zyklischen Tripel sind alle Linien affine Geraden (Einbettung bis auf Skalare eindeutig, Lemma §4.4 in DREITEILNETZE) | **D2**: alle Tripel zyklisch (Moorhouse Satz 3.8 mit Lemma §4.4) | — |
| Paarzwang | zwei zyklische Tripel mit gemeinsamem Klassenpaar (aus W) | dasselbe aus A (`canon.c`) | — |
| Isomorphie | kanonische Form `canon.c`: Minimum über alle Rahmen (geordnetes zyklisches Tripel, Ursprung, Erzeuger); `|Aut|` = Zahl der minimalen Rahmen (Automorphismen operieren frei auf Rahmen) | `p = 7`: unabhängige Python-Implementierung (`canon_py`, Rahmen über Skalare); gleiche Zeichenkette und gleiches `|Aut|` für alle Vertreter | — |

Außerdem wird für jedes Netz geprüft, dass jede Klasse eine Zerlegung ist und sich Linien verschiedener Klassen genau einmal treffen (`check_net`). Diese Prüfung ist unabhängig vom Suchprogramm.

## 3. Pilot `p = 7` (vollständig)

**Zahlen.**
- 133 Transversalen, 19 Ursprungsgraphen in 4 `H_0`-Bahnen.
- 635 Partner, 10 orthogonale Paare.
- Normierte Netze mit Ankern (ohne Symmetrie, Python): `K = 1, …, 5`: 635, 10, 10, 5, 1.
- Die C-Suche bis auf `H` gibt 41, 5, 6, 4, 1 Lösungen. Die Isomorphieklassen beider Wege stimmen für alle `K` überein (`output.txt`, „Abgleich“).

**Ergebnis je Isomorphieklasse** (Rechnung, zwei Prüfwege; B-r-Kandidat):

| Klassen | Typ | `|Aut|` | zyklisch | Paarzwang | Rang | maximal | Treffer (normiert) |
|---|---|---|---|---|---|---|---|
| 4 | desarguessch | 2352 | 4/4 | ja | 22 | nein | 3 |
| 4 | desarguessch | 3528 | 4/4 | ja | 22 | nein | 2 |
| 4 | **Evans** (`a6ede93ba2` in DREITEILNETZE) | 126 | 3/4 | ja | 23 | **ja** | 42 |
| 4 | **ein zyklisches Tripel** (`89df710f18`) | 6 | 1/4 | **nein** | 24 | **ja** | 294 |
| 4 | **ein zyklisches Tripel** (`ce3fd92c3a`) | 6 | 1/4 | **nein** | 24 | **ja** | 294 |
| 5 | desarguessch | 1764 | 10/10 | ja | 25 | nein | 10 |
| 6 | desarguessch | 3528 | 20/20 | ja | 27 | nein | 10 |
| 7 | desarguessch | 12348 | 35/35 | ja | 28 | nein | 5 |
| 8 | `AG(2,7)` | 98784 | 56/56 | ja | 28 | ja | 1 |

**Abgleich mit der Erwartung.**
- Das Evans-4-Netz taucht als maximales Netz auf.
- Jedes 5-Netz mit zyklischem Tripel ist desarguessch.
- Beides ist konsistent mit Nr. 343: Schwelle 5, Gegenbeispiel bei 4.

**Zusätzlicher Befund.**
- Bei 4 Klassen gibt es zwei weitere maximale Netze, in denen das Ankertripel das **einzige** zyklische Tripel ist.
- Ihr Rang ist `4p − 4`, eins über dem Evans-Netz. Das passt zu Moorhouse: Bei genau einem zyklischen Tripel ist `dim V_0 = 1`, also Rang `4(p−1) + 1 − 1`.
- Die beiden Klassen haben verschiedene kanonische Formen, aber dieselben Invarianten.

## 4. `p = 11`: Stufen, Hochrechnung, Abbruch

### 4.1 Zahlen der Stufen 1–3

| Größe | Wert | Belegart |
|---|---|---|
| Transversalen / durch den Ursprung / linear | 37 851 / 3 441 / 9 | Rechnung (`netz info`), Python-Gegenstück nur für `p = 7` |
| `H_0`-Bahnen auf Ursprungsgraphen | 63 (Längen `3¹ 6³ 30⁴ 60⁵⁵`) | Rechnung |
| `H`-Bahnen auf Transversalen | 11 | Rechnung |
| Paare von Ursprungsgraphen mit Schnitt nur im Ursprung | 2 079 705 | Rechnung |
| Partner insgesamt | `7,37·10¹²` (SE `2,1·10¹¹`) | Schätzung (Knuth, 63 × 2000 Pfade); Kontrolle `p = 7`: 634,8 ± 5,7 gegen exakt 635 |
| Partner je Ursprungsgraph | `≈ 2,1·10⁹` | Schätzung |
| Büschel nach Vorwärtsprüfung (4 Ursprungslinien), Summe über `o` | `≈ 1,9·10⁷` | Schätzung |
| Suchknoten gesamt (`K = 4`) | `≈ 1,9·10¹⁰` | Schätzung, siehe §4.2 |

### 4.2 Hochrechnung und wo es klemmt

Schätzung je `o` (`netz est 11 4 1000`, zwei Saaten, Werte in `output.txt`) und Vergleich mit den exakt durchgerechneten Teilen:

| `o` | `H`-Bahngröße | geschätzte Knoten | exakt (Teillauf) |
|---|---|---|---|
| 0 | 3630 | `≈ 1,2·10¹⁰` | — (nicht gelaufen) |
| 2 | 3630 | `≈ 4,6·10⁹` | — (nicht gelaufen) |
| 3 | 7260 | `≈ 2,2·10⁹` | `2,29·10⁹` |
| 5 | 7260 | `3,1·10⁸` | `3,23·10⁸` |
| 6 | 7260 | `2,8·10⁷` | `3,00·10⁷` |
| 14 | 726 | `9,5·10⁵` | `1,02·10⁶` |
| 17 | 3630 | `6,9·10⁵` | `5,68·10⁵` |
| 24 / 25 | 726 / 3630 | `4,2·10⁴` / `1,8·10⁴` | `4,34·10⁴` / `1,85·10⁴` |
| 60 / 62 | 66 / 33 | 2 344 / 4 | 2 404 / 7 |

- Gemessener Durchsatz im Volllaufmodus: `≈ 3,2–4,0·10⁵` Knoten/s auf 4 Threads, also etwa 10–12 µs je Knoten und Thread.
- Daraus: `o = 0` und `o = 2` zusammen `≈ 1,6·10¹⁰` Knoten, also **etwa 13 h Wanduhr auf 4 Threads (etwa 51 CPU-h)**. Das liegt über der Grenze von 6 h, daher nicht durchgezogen.
- Der Volllauf hätte insgesamt etwa `1,9·10¹⁰` Knoten gebraucht, also etwa 15 h.
- **Wo es klemmt:**
  - Die Kosten sitzen fast ganz bei den beiden Bahnen `o = 0, 2`. Dort schränkt die Typschranke nichts bzw. kaum etwas ein.
  - Die Pools nach dem Büschel sind dort groß, im Mittel etwa 1 000 Kandidaten über die vier Klassen.
  - Die Bäume je Büschel sterben erst in Tiefe 7–8, mit etwa 1 400 Knoten je Büschel bei rund `8·10⁶` Büscheln für `o = 0`.
  - Je Knoten kostet die Kandidatenzählung (Klasse × Punkt) das meiste.

### 4.3 Was fehlt, genau

Die Vereinigung über alle `o` ist vollständig (Satz §1). Gelaufen sind `o ≥ 3` (Teillauf) bzw. `o ≥ 14` (`run_all.sh`). Es fehlen die 7-Netze mit mindestens einer neuen Linie aus:
- `𝒯_0`: `H`-Bahn der Transversale `h = (0,1,2,3,5,7,4,9,6,10,8)`, 3 630 Transversalen;
- `𝒯_2`: `H`-Bahn von `h = (0,1,2,4,5,7,10,3,6,8,9)`, 3 630 Transversalen.

Die Einheiten `(o, g_2)` sind unabhängig. `netz run 11 4 <Threads> <Datei> 0 2` schließt die Lücke, auf einer Maschine mit 16 Kernen in etwa 3–4 h.

### 4.4 Wie man es billiger macht (Vorschläge, nicht umgesetzt)

1. **Mehr Kerne.** Das ist der direkte Weg, ohne Programmänderung, rund 51 CPU-h. Für mehrere Maschinen müsste `netz run` noch um eine Aufteilung der `g_2`-Einheiten ergänzt werden; das ist eine kleine Änderung.
2. **Kanonische Erweiterung über den ganzen Büschelschlüssel.**
   - Statt nur des minimalen Linientyps den sortierten Typvektor der vier Linien am Ursprung minimieren, mit Abbruch, sobald ein Punkt mit vollständigem Büschel einen kleineren Schlüssel hat.
   - Die Redundanz der Suche schätze ich bei `o = 0` auf etwa Faktor 8: ein Netz hat im Mittel etwa 8 Inzidenzen vom Typ 0.
   - Gewinn unsicher, weil die meisten Äste früh sterben, bevor andere Punkte volle Büschel haben.
3. **Bitweise Zählung (bit-sliced) der Kandidaten je Punkt** statt Einzelzählung: geschätzt Faktor 2–3 je Knoten.
4. **Nicht** hilfreich ist die naheliegende Einschränkung auf „Paarfreiheit am Anker“.
   - Gemeint ist: jede neue Klasse `C` bildet mit keinem Ankerpaar ein zyklisches Tripel.
   - Das ist eine Eigenschaft der ganzen Klasse und erst am Ende prüfbar.
   - Sie wäre auch nur dann zulässig, wenn man Nr. 343 voraussetzt; die Aufzählung soll aber unabhängig davon sein.

## 5. Teilergebnisse `p = 11` (klar abgegrenzt)

### 5.1 T: nur Partner mit nichttrivialer Translationssymmetrie

**Definition.**
- Ein Partner heißt translationsinvariant, wenn eine Translation `v ≠ 0` ihn auf sich abbildet.
- Dann ist er `{g + tv : t ∈ F_p}` mit seinem Ursprungsgraphen `g`, und `g` trifft jede Gerade der Richtung `v` genau einmal.
- Ausnahme: `g` ist selbst die Gerade durch 0 in Richtung `v`. Dann ist der Partner linear und wird über die Richtung `(0,1)` gefunden.
- Alle 12 Richtungen werden durchlaufen (`netz trans`). Die drei Ankerrichtungen sind die „Translate eines Orthomorphismus“ im engeren Sinn (`y = h(x) + b` und die zwei Bilder unter `S_3`).

**Zahlen** (Rechnung, ein Suchprogramm; Netze unabhängig geprüft):
- 11 229 translationsinvariante Partner.
  - Je Richtung bei erster Fundstelle: `(1,0)`: 3441, `(1,−1)`: 3432, `(0,1)`: 3432.
  - `(1,m)` mit `m ∈ {2,3,4,6,7,8}`: je 154.
  - `m ∈ {1,5,9}`: keine neuen; das ist die harmonische Bahn.
- 7 428 orthogonale Paare, 2 724 Tripel, 126 Viererfamilien.

**Ergebnis.**

| Klassen | normierte Netze | davon desarguessch | nicht desarguessch: Isomorphieklassen |
|---|---|---|---|
| 5 | 7 428 | 36 | 8 (`|Aut|` 22, 22, 55, 55, 110, 110, 110, 110; zyklisch 7, 7, 7, 7, 6, 4, 2, 2 von 10; Rang 47–49). Die zwei Klassen mit 2 zyklischen Tripeln (Rang 49) haben **keinen** Paarzwang |
| 6 | 2 724 | 84 | 4: genau die Evans/Pott-Netze (`|Aut|` 550, 110, 110, 110; zyklisch 10, 12, 12, 14 von 20; Rang 55, 55, 55, 54), alle mit Paarzwang |
| 7 | 126 | **126** (2 Isomorphieklassen, `|Aut|` 12100 und 2420) | **0** |

- Bei 5 Klassen gibt es also schon in Klasse T Netze mit zyklischem Tripel ohne zweites zyklisches Tripel mit gemeinsamem Paar (`7c60a77db8`, `68fe3cfe1c`). Die Frage wird erst bei 7 Klassen interessant.
- Die Suche ab den vier Evans-Büscheln (§6) liefert 10 Lösungen. Alle sind Evans-Netze, je Büschel 1–3 normierte Kopien.
- **Aussage T** (Rechnung, B-r-Kandidat): Jedes 7-Netz der Ordnung 11 mit Ankern, dessen vier weitere Klassen je eine nichttriviale Translationssymmetrie haben, ist desarguessch.
- Bei 6 Klassen sind die Evans/Pott-Netze die einzigen nicht desarguesschen in dieser Klasse.
- Kontrolle: Die Zahl 2 der Isomorphieklassen stimmt mit den 2 Bahnen von `PGL(2,11)` auf 7-Teilmengen von `PG(1,11)` überein. Die Bahnlängen `1320/10 + 1320/2 = 792 = C(12,7)` passen zu `|Aut| = 121 · 10 · |Stab|`.

### 5.2 O: vollständige Suche für minimalen Linientyp `o ≥ 3`

**Definition.**
- Die Klasse O umfasst alle 7-Netze mit Ankern, in denen keine der 44 neuen Linien in `𝒯_0 ∪ 𝒯_2` liegt (§4.3).
- Gleichwertig: Der minimale Linientyp ist `≥ 3`.
- Nach dem Satz in §1 deckt der Teillauf `o = 3, 5, 6, 14, 17, 24, 25, 60, 62` diese Klasse vollständig ab, bis auf `H`.

**Lauf** (`teillauf.sh`, Protokoll `teillauf/run.err`, `run.out`):

| `o` | Knoten | Lösungen |
|---|---|---|
| 62 | 7 | 0 |
| 60 | 2 404 | 56 |
| 25 | 18 523 | 0 |
| 24 | 43 442 | 0 |
| 17 | 568 109 | 0 |
| 14 | 1 021 676 | 0 |
| 6 | 30 011 565 | 0 |
| 5 | 322 605 146 | 0 |
| 3 | 2 292 002 769 | 0 |
| **Summe** | **2 646 273 641** | **56** |

- 3 029 Einheiten `(o, g_2)`.
- Büschel nach Vorwärtsprüfung: 300 777 mit drei, 6 532 362 mit vier Ursprungslinien.
- Wanduhr 7 551 s auf 4 Threads, Durchsatz `3,5·10⁵` Knoten/s.

**Ergebnis** (Auswertung in `output.txt`):
- Die 56 Lösungen sind gültige Netze und fallen in 2 Isomorphieklassen.
- Beide sind desarguessch (D1 und D2), mit `|Aut|` 2420 bzw. 12100, alle 35 Tripel zyklisch.
- Es sind dieselben 2 Klassen wie in T und wie die 2 `PGL(2,11)`-Bahnen.
- `run_all.sh` rechnet den Teil `o ≥ 14` nach und erhält dieselben 56 Lösungen.

**Aussage O** (Rechnung, ein Suchprogramm, Netze unabhängig geprüft): Jedes 7-Netz der Ordnung 11 mit zyklischem Tripel, das bei Normierung an diesem Tripel keine Linie aus `𝒯_0 ∪ 𝒯_2` enthält, ist desarguessch.
- Die Eigenschaft ist je Paar (Netz, zyklisches Tripel) wohldefiniert. Denn `H` ist die volle Automorphismengruppe des Ankernetzes (§1), also ist die Normierung an einem Tripel bis auf `H` eindeutig, und Typen sind `H`-invariant.
- Bei mehreren zyklischen Tripeln genügt ein Tripel, an dem die Bedingung gilt.

**Konsequenz für die Gesamtfrage.** Offen ist nur noch der Fall, dass das Netz bei jeder Normierung eine Linie aus `𝒯_0` oder `𝒯_2` enthält. Zu rechnen sind dafür `o = 0` (`≈ 1,1·10¹⁰` Knoten) und `o = 2` (`≈ 5,1·10⁹` Knoten), zusammen etwa 13 h auf diesen 4 Threads.

## 6. Kontrollen

- **`AG(2,p)`:** `p = 7`: 8 Klassen, 56/56 zyklisch, desarguessch, `|Aut| = 98784 = |AGL(2,7)|`. `p = 11`: 12 Klassen, 220/220 zyklisch, `|Aut| = 1 597 200 = |AGL(2,11)|`, Rang 66.
- **Evans/Pott als Negativkontrolle der Auswertung:**
  - Neu konstruiert aus den quadratischen Orthomorphismen, wie in `evans.py`, ohne nauty.
  - `p = 7`: 1 Klasse (`|Aut| = 126`, 3/4 zyklisch, Rang 23).
  - `p = 11`: 4 Klassen (`|Aut|` 110/550/110/110, zyklisch 14/10/12/12 von 20, Rang 54/55/55/55).
  - Das stimmt Zahl für Zahl mit DREITEILNETZE §4.2 überein, das mit nauty und einem anderen Programm gerechnet wurde. Alle sind nicht desarguessch, und alle haben Paarzwang. Das ist konsistent mit Nr. 343, wo die Schwelle 7 ist.
  - Achtung: Das ersetzt nicht die Aufzählung.
- **Positivkontrolle der Suche an nicht desarguesschen Netzen:**
  - Jedes Evans-Netz `p = 11` wird an einem zyklischen Tripel auf die Anker normiert.
  - `netz fix 11 3` sucht dann ohne Symmetrie und ohne Typschranke ab seinem Büschel.
  - In allen vier Fällen ist das Evans-Netz unter den Lösungen (1–3 Lösungen je Büschel).
- **Schätzer gegen exakte Zählung:** siehe Tabelle §4.2, Abweichungen im Rahmen des Standardfehlers. `p = 7`: Partner 634,8 ± 5,7 gegen 635.
- **Zyklizität dreifach:** W (Zeuge) und A (Albert, zweimal implementiert) stimmen bei allen ausgewerteten Netzen überein, sonst stünde eine WARNUNG in `output.txt`. R (Rang) stimmt bei allen Vertretern.
- **Gates:**
  - `sha256sum -c verifiers/SHA256SUMS`: 3/3 OK.
  - `python3 verifiers/test_verifiers.py`: 23/23.
  - `git diff main -- verifiers/`: leer.

## 7. Belegart je Aussage

| Aussage | Belegart |
|---|---|
| `p = 7`: Liste der Isomorphieklassen (§3), insbesondere „jedes 5-Netz mit zyklischem Tripel ist desarguessch“ und die zwei 4-Netze mit genau einem zyklischen Tripel | Rechnung, zwei unabhängige Programme (C-Suche bis auf `H`; Python-Vollaufzählung), Abgleich je Isomorphieklasse; B-r-Kandidat |
| Reduktion auf Anker und minimalen Typ (§1) | Handbeweis, hier vollständig; nicht gegengelesen |
| `p = 11`: Stufenzahlen 37 851 / 3 441 / 2 079 705 | Rechnung (ein Programm; dieselben Routinen sind bei `p = 7` gegen Python geprüft) |
| `p = 11`: `≈ 7,4·10¹²` Partner, Kosten `≈ 1,9·10¹⁰` Knoten | Schätzung (Knuth), an exakten Teilbäumen kontrolliert |
| Teilergebnis T | Rechnung, ein Suchprogramm, Netze unabhängig geprüft (Gültigkeit, Zyklizität W/A, D1/D2); B-r-Kandidat nur für die Klasse T |
| Teilergebnis O | Rechnung, ein Suchprogramm (Teillauf; Teil `o ≥ 14` in `run_all.sh` wiederholt, gleiche Lösungsmenge), Netze unabhängig geprüft; Vollständigkeit beruht auf dem Satz §1 (Handbeweis) |
| „`p = 11`: jedes 7-Netz mit zyklischem Tripel hat ein zweites zyklisches Tripel mit gemeinsamem Paar“ | **nicht belegt** (offen; fehlt `o = 0, 2`) |

## 8. Laufprotokoll

Hardware für alle Läufe: Intel Xeon @ 2,10 GHz, 4 Threads, 15 GB RAM. gcc 13.3, Python 3.13 (nur Standardbibliothek). Keine Zielzelle `CA(N; t, k, v)`, keine CA-Suche; „Bestwert“ entfällt und wird durch die Lösungszahl ersetzt.

| Datum/Phase | Lauf-ID | Ziel | Modus/Algorithmus | Parameter, Saat | Zeit (Wanduhr) | Durchsatz | Ergebnis | Belegart |
|---|---|---|---|---|---|---|---|---|
| 21.12., Erkundung | `P11Z-ERKUNDUNG` | Partnerzahl, Kosten | Probeläufe (Partner eines Ursprungsgraphen; erste Schätzer) | — | etwa 15 min | — | Partner `p=11` nicht aufzählbar (`≈ 7·10¹²`) | Messung |
| 21.12., Pilot | `P11Z-PILOT7` | Netze Ordnung 7 mit Ankern, 4–8 Klassen | C-Suche bis auf `H` (`netz run 7 K`) + Python-Vollaufzählung | `K = 1..5`, keine Saat | < 10 s | — | Tabelle §3; 5-Netze nur desarguessch | Rechnung, zwei Programme |
| 21.12., Messung | `P11Z-SCHAETZ` | Kosten `p=11`, `K=4`; Partner je Ursprungsgraph | Knuth-Schätzer (`netz est`, `partner_schaetzer`) | 1000 Pfade je `o`, Saaten 1, 2; 2000 Pfade je Bahn, Saat 1 | etwa 3 min | — | `≈ 1,9·10¹⁰` Knoten; `≈ 7,4·10¹²` Partner | Schätzung, an exakten Teilbäumen kontrolliert |
| 21.12., Teilergebnis | `P11Z-T` | translationsinvariante Partner, `K = 2, 3, 4` | Partnerliste je Richtung, Orthogonalitätsgraph, Cliquen (`netz trans`) | — | je etwa 11 s | — | §5.1; `K=4`: nur desarguessch | Rechnung, ein Programm, Netze unabhängig geprüft |
| 21.12., Teilergebnis | `P11Z-O3` | alle 7-Netze mit minimalem Linientyp `≥ 3` | Büschel + MRV-Ergänzung mit Vorwärtsprüfung (`teillauf.sh`) | `o = 3..62`, 3 029 Einheiten, deterministisch bis auf die Reihenfolge der Ausgabe | 7 551 s (12:56–15:02 UTC) | `3,5·10⁵` Knoten/s (4 Threads) | 56 Lösungen, 2 Klassen, beide desarguessch | Rechnung, ein Programm, Netze unabhängig geprüft |
| 21.12., Abnahmelauf | `P11Z-RUNALL` | alles außer `P11Z-O3` reproduzieren, `O3` auswerten | `run_all.sh` | wie oben | etwa 520 s | — | `output.txt`, 0 Warnungen | — |

- Rechenzeit gesamt: etwa 2,1 h Teillauf, etwa 0,5 h Kontrollen, Testläufe und Messungen, etwa 0,3 h Erkundung, alles Wanduhr.
- Nicht gelaufen: `o = 0, 2` (Hochrechnung etwa 13 h).

**Vorschlag Kurzzeile für `docs/RUN_LOG.md`** (nicht eingetragen, Auftrag):
`2026-12-21 | P11-ZYKLISCH-7NETZ | Opus; p=11, 7-Netz mit zykl. Tripel | offen: Volllauf ≈15 h > 6 h; Teilerg. T (translationsinv.) und O (minTyp ≥ 3): nur desarguessch; p=7: 5-Netze nur desarg. | Rechnung + Schätzung | [Bericht](fernziel/P11_ZYKLISCH_7NETZ_OPUS.md)`

## Reproduktion

```sh
cd scripts/fernziel/p11_zyklisch
sha256sum -c SHA256SUMS
./run_all.sh > /tmp/p11-check.txt 2>&1          # etwa 10 min
diff <(grep -v -E '^\[|Dauer|^# |Wanduhr|Zeit je Knoten|Vorberechnung|CPU' output.txt) \
     <(grep -v -E '^\[|Dauer|^# |Wanduhr|Zeit je Knoten|Vorberechnung|CPU' /tmp/p11-check.txt)
./teillauf.sh                                      # optional, etwa 1,5–2 h auf 4 Threads
```

## HANDOVER

```
branch: claude/p11-zyklisch-7netz (von main e9ae53a)
commit: siehe PR (Kopf des Branches)
target: p=11, 7 Klassen, >=1 zyklisches 3-TN: gibt es ein Netz ohne zweites zyklisches Tripel mit gemeinsamem Paar?
ergebnis: offen. Pilot p=7 vollständig (5-Netze mit zykl. Tripel nur desarguessch; Evans 4-Netz maximal; 2 weitere
  maximale 4-Netze mit genau 1 zykl. Tripel). p=11: Stufen 1-2 vollständig (37851/3441; 2079705 Paare), Stufe 3 Teil:
  T (translationsinv. Partner) K=4: 126 Netze, 2 Klassen, desarg.; O (minTyp >= 3): 56 Lsg, 2 Klassen, desarg.
live_record: keiner
run_log (letzte 3, unverändert): DREITEILNETZE-DATEN, LEMMA-Z-KUGELBLOCK, KORREKTUR-V1-V3 (RUN_LOG nicht geändert, Auftrag)
gate_status: verifiers SHA 3/3 OK, test_verifiers 23/23, diff leer; kein Array
files: neu docs/fernziel/P11_ZYKLISCH_7NETZ_OPUS.md, scripts/fernziel/p11_zyklisch/ (13 Dateien) / geaendert keine /
  geschuetzte Pfade: leer
deviations: Volllauf p=11 nicht durchgezogen (Hochrechnung 1,9e10 Knoten = 15 h > 6 h); fehlt o=0,2 (1,6e10 Knoten);
  Budget: Teillauf 7551 s + run_all 2 x 522 s + ca. 0,8 h Erkundung/Messung, 4 Threads;
  THEOREMS/RUN_LOG/STATUS/FERNZIEL/ANSAETZE nicht geändert (Auftrag); RUN_LOG-Zeile als Vorschlag in §8
unverified: Reduktionssatz §1 (Anker + minimaler Typ) und Aut(Anker-3-Netz) = H: Handbeweis, nicht gegengelesen;
  Partnerzahl 7,4e12 und Kosten: Knuth-Schätzung; T und O: ein Suchprogramm (Netze unabhängig geprüft)
repro: cd scripts/fernziel/p11_zyklisch && sha256sum -c SHA256SUMS && ./run_all.sh  (ca. 9 min); ./teillauf.sh (ca. 2 h)
  sha256(sort teillauf/loes_o3.txt) = cd1ee326d0ed39e6a15f29bc510bded8c159d0d5390fa88291ed4413be5b7e4f
decision_question: (A) o=0,2 rechnen: netz run 11 4 T out 0 2; Vorhersage 1,6e10 Knoten, ca. 51 CPU-h (13 h auf 4,
  ca. 3,5 h auf 16 Threads); Erwartung nach p=7, T, O: nur desarguessche Netze; (B) zuerst billiger machen
  (kanonische Augmentierung des Büschels, bitparallele Zählung), Ziel Faktor >= 6, dann A in < 6 h auf 4 Threads;
  (C) parken mit Teilergebnissen T, O
```
