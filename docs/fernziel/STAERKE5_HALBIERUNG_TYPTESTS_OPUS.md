# Stärke 5, Ordnung 49 – Satz DL für die Halbierungstypen {1,2,3} und {1,2,5}/{1,2,6}

**Ergebnis zuerst:** Beide fehlenden homogenen Dreisterntests aus Dots Dickson-Anfang (Nachtrag 407, §5.3) sind vollständig gerechnet und **negativ**. Für drei Sterne vom Typ {1,2,3} und für drei Sterne vom Typ {1,2,5}/{1,2,6} gibt es keine Auswahl von 46 Tripeln mit vollständigen 48er-Listen, (DD*) und höchstens 11 gleichzeitig A- und B-guten Zeilen. Geprüft wurden sämtliche 850 254 bzw. 3 370 254 ungeordneten Paarorbits. Beim Typ {1,2,3} treten fünf CAPs auf. Alle fünf sind der Fall gemeinsamer Achsen und mit Dots Argument 50 > 48 geometrisch entschieden; zusätzlich enden alle fünf mit Knotendeckel 5·10⁷ rechnerisch ohne Treffer. Beim Typ {1,2,5}/{1,2,6} gibt es keinen CAP.

Damit gilt Satz DL für alle drei Halbierungstypen. Zusammen mit DA12, DD12 (Nr. 456) und D15 (Nachtrag 404) folgt: **Kein System aus 49 halbierten André-Sternen existiert** (§6). Das gilt relativ zu den übernommenen Sätzen; D15 und Dots DL/DA12 sind noch C.

| Ergebnis | Belegart | Geltungsbereich / offene Teile |
|---|---|---|
| Vollständige Listen beider Typen: 516/20 475 (A/B) und 720/77 175 (Q) für {1,2,3}; 1011/40 950 und 1407/154 350 für {1,2,5}/{1,2,6} | N | Dots Erzeugung übernommen; unabhängig nachgerechnet mit eigener Chartformel, allen 6 bzw. 12 Normmengen des Typs, beiden Trägern, allen Marken |
| Exakte ungeordnete Paarorbits 850 254 und 3 370 254 | N | explizite Aufzählung, stimmt mit Dots Burnside-Zahl überein; Dickson: 99 085 ist **exakt** (nicht nur Überdeckung) |
| Hall-Vorfilter H (exakt, drei Projektionen) und W (gewichtet, g = 0) | H/N | notwendig; auf Dickson: 307 920 → 335 zu durchsuchende Tripel; alle 99 085 Paarvertreter bleiben entschieden, Ergebnis unverändert |
| Dots projektiver Hall-Test PH | H/N | gemessen; Relaxierung von H; lässt 41–54 % der F1-Tripel durch |
| **Satz DL für {1,2,3}** | N/H | 0 Treffer; 5 CAPs, alle mit gemeinsamen Achsen (50 > 48) und rechnerisch nachentschieden |
| **Satz DL für {1,2,5}/{1,2,6}** | N | 0 Treffer, 0 CAP |
| **Reine Halbierungssysteme fallen** | H/N/Ü | DA12 je Typ (Zählung N), DD12 (Nr. 456, B), D2, D15 (Nachtrag 404, C) übernommen |
| Positivkontrolle | N | Kegelschnitt mit künstlicher Gutmarkierung: genau 11 gute Zeilen; Filter und Suche akzeptieren bei L = 11, verwerfen bei L = 10 |

H = hergeleitet, N = nachgerechnet, Ü = übernommen, V = vermutet. Die neuen Aussagen sind nicht fremd gegengelesen. Kein Lean-Lauf, kein Katalog. RUN_LOG, THEOREMS, STATUS nicht angefasst.

**Lesestand:** [Merge #921](https://github.com/Justus42/covering-arrays-theory/pull/921), [1494e581be27ac8f81149eb63b09018335b6b57f](https://github.com/Justus42/covering-arrays-theory/commit/1494e581be27ac8f81149eb63b09018335b6b57f), 31.12.2026 11:35:45 UTC, vor Beginn kontrolliert. Gelesen: [STAERKE5_DICKSON_ANFANG_DOT.md](STAERKE5_DICKSON_ANFANG_DOT.md) (Nachtrag 407, C) vollständig, Dots Prüfer unter `scripts/fernziel/staerke5_dickson_anfang_dot/`, [STAERKE5_DICKSON15_DOT.md](STAERKE5_DICKSON15_DOT.md) (Korollar D15). Dots Referenzlauf `run.sh` vor Beginn reproduziert (16/16 identisch).

## 1. Aufgabe und Normalform

Unverändert aus Dot §1: drei Sterne a, b, i desselben Halbierungstyps, a, b gegenseitig gut in gewählten Trägern, i und j₀ gemeinsame gute Nachbarn. Karte L_a ⊕ L_b ⊕ L_i, j₀ auf (I, I, I) normiert. A = 48er-Liste von Stern b (Marken i: 0, a: ∞, j₀: I), B = Liste von Stern a, Q = B A⁻¹ = Liste von Stern i. Gesucht: 46 Tripel, in jeder Koordinate injektiv, je zwei beliebige Auslassungen, (DD*) für alle Dreier, höchstens 11 Zeilen mit A gut und B gut (I-Zeile mitgezählt), also C ≤ 12. Nur die Spreizung der drei Sterne ändert sich gegenüber Dickson. j₀ und die übrigen Sterne bleiben beliebig.

## 2. Vollständige Listen [N]

**Erzeugung (übernommen, Dot §5.3):** `lists.cpp` benutzt Dots `geom.hpp` (byteidentisch, in `run_all.sh` per `cmp` geprüft) und Dots Markenreduktion aus `typecounts.cpp`: Erstmarke je Normklasse plus die beiden gemeinsamen Achsen, Normalisierung der dritten Marke auf I. Neu sind die Ausgabe aller PGL₂-Konjugierten, die Achsflags der beiden Chartmarken und die Inversionsprüfung der Q-Menge.

- A/B: alle drei Marken im gewählten guten Träger. {1,2,3}: lineare Hälfte von sel = {1,2,3}. Der antilineare Träger ist nach Trägertausch und Normrotation wieder {1,2,3}, denn {4,5,6} = 6·{1,2,3}. {1,2,5}/{1,2,6}: lineare Hälften beider Normmengen, denn das Komplement von {1,2,5} ist 3·{1,2,6}.
- Q: beliebige Marken, eine Normmenge genügt.

| Typ | A/B-Bahnen | alle A/B-Listen | Q-Bahnen | alle Q-Listen | Q invers-abgeschlossen | Flag-Mehrdeutigkeit |
|---|---:|---:|---:|---:|---|---|
| {1,2,3} | 516 | 20 475 | 720 | 77 175 | ja | keine |
| {1,2,5}/{1,2,6} | 1011 | 40 950 | 1407 | 154 350 | ja | keine |
| Dickson {1,2,4} (Kontrolle) | 187 | 6825 | 265 | 25 725 | ja | keine |

Alle Zahlen stimmen mit Dot §5.3 und §2.2 überein (Stabilisatorverteilungen ebenso).

**Unabhängige Kontrolle (`listcheck.cpp`):** eigene Matrixarithmetik und Dots Chartformel aus `control.py` (ohne 4×4-Gauss). Sie verwendet **alle** Normmengen der Typklasse (6 für {1,2,3}, 12 für {1,2,5}/{1,2,6}), **beide** Träger und **alle** geordneten Markentripel ohne Erstmarkenreduktion (187 200 bzw. 374 400 A/B-Charts, 705 600 bzw. 1 411 200 Q-Charts). Geprüft wird:

- Jede Rohliste liegt in der Gesamtliste; jede PGL₂-Bahn wird getroffen.
- Die Gesamtliste ist genau die Vereinigung der Bahnen der Vertreter.
- Für jede A/B-Rohliste liegen die 24 Bilder der Trägerkomponenten in genau einem der 21 F₄₉-Teilkörper. Dieser trifft die Liste in genau 24 Elementen, kein anderer Körper tut das.

Damit sind auch die beiden Reduktionsargumente (Tausch/Rotation des guten Trägers, Erstmarkenvertreter) rechnerisch bestätigt. Die Gutmarkierung ist aus der Liste eindeutig ablesbar, also unter dem Stabilisator invariant (wie Dot §2.3).

**Typklassen:** Die 20 Normdreiermengen zerfallen unter Rotation und Komplement in {1,2,3}: 6, {1,2,4}: 2, {1,2,5}: 12 (`counting.py`, `listcheck.cpp`). Es sind also genau drei Halbierungstypen.

## 3. Exakte Paarorbits [N]

`pairs.cpp` zählt die Bahnen explizit. Für jeden A-Vertreter werden die Bahnen des Stabilisators Stab(A) ⊂ PGL₂(7) auf allen B-Listen gebildet (kanonisch: kleinster Index). Dann wird jede gerichtete Bahn unter dem Ankertausch (A,B) ↦ (B,A) abgebildet: B wird auf seinen Vertreter konjugiert, A mitgenommen und kanonisiert. Behalten wird die lexikographisch kleinere Bahn; tauschfeste zählen einmal. Q wird dabei invertiert, die Q-Mengen sind invers-abgeschlossen (§2).

| Typ | gerichtet | tauschfest | ungeordnet (explizit) | Dot (Burnside) |
|---|---:|---:|---:|---:|
| {1,2,3} | 1 697 067 | 3441 | **850 254** | 850 254 |
| {1,2,5}/{1,2,6} | 6 733 647 | 6861 | **3 370 254** | 3 370 254 |
| Dickson | 197 008 | 1162 | **99 085** | 99 085 (als Überdeckung) |

Nebenbefund: Dots 99 085 Dickson-Paarvertreter sind genau die ungeordneten Orbits. Die in Dot §2.3 vorsorglich zugelassene Überzählung tritt nicht auf.

## 4. Hall-Vorfilter [H/N]

### 4.1 Stufen

Für jedes Paar (A,B) und jede Q-Liste werden nacheinander nur notwendige Bedingungen geprüft. Zeilen sind die Tripel (a,b,c) mit Q_c = B_b A_a⁻¹ und der I-Regel von Dot. g = 1, wenn A_a und B_b gut sind.

1. **K (Abdeckung, Dot):** Mindestens 46 der 48 Q-Werte sind Produkte. Gerechnet wird mit Bitscheibenzählern (0, 1, 2 fehlende Werte) über alle Q-Listen. Das ist dieselbe Bedingung wie Dots Bitmaskenfilter, nur vektorisiert.
2. **F1 (Dot):** Mindestens 46 verschiedene A- und B-Indizes kommen in den Zeilen vor.
3. **PH (Dots Vorschlag, gemessen):** gewichteter projektiver Hall-Test. Jeder A-Index wird der PGL₂-Klasse seines Produkts zugeordnet, Kapazität = Zahl der Q-Werte in dieser Klasse (≤ p − 1 = 6). Gefordert ist ein Fluss ≥ 46.
4. **H (exakter Hall-Test):** In jeder der drei Projektionen A–B, A–Q, B–Q hat der Zeilengraph eine Paarung der Größe ≥ 46.
5. **W (gewichteter Hall-Test):** In jeder Projektion hat der Teilgraph der Zeilen mit g = 0 eine Paarung der Größe ≥ 35.
6. **S (Suche):** vollständige Verzweigung wie Dot §3.1 (eigene Implementierung `search.hpp`): kleinste Option zuerst, je Liste genau zwei Auslassungen, (DD*) bei jeder Erweiterung gegen alle gewählten Zeilen, Gutpreis-Schranke, Knotendeckel 200 000 mit ausdrücklicher CAP-Meldung.

### 4.2 Notwendigkeit [H]

Eine zulässige Auswahl besteht aus 46 Zeilen, paarweise verschieden in allen drei Koordinaten.

- **H:** Die Auswahl ist in jeder Projektion selbst eine Paarung der Größe 46.
- **W:** Die ausgewählten Zeilen mit g = 0 bilden in jeder Projektion eine Paarung im g = 0-Teilgraphen. Ist deren Maximum m₀, so hat die Auswahl mindestens 46 − m₀ Zeilen mit g = 1. Aus 46 − m₀ ≤ 11 folgt m₀ ≥ 35. Die I-Zeile hat g = 1 und liegt nicht im Teilgraphen.
- **PH:** PH ist eine Relaxierung der A–Q-Bedingung in H. Eine exakte A–Q-Paarung legt höchstens so viele A-Indizes in eine projektive Klasse, wie Q dort Werte hat. Daher ist H ⇒ PH, und PH wird nur gemessen.

Keine Stufe benutzt eine Zeit- oder Stichprobengrenze.

### 4.3 Wirkung auf die Dickson-Rechnung [N]

Gerechnet auf **Dots eigenen Dateien** (`abfull.txt`, `qfull.txt`, `full-pairs.txt`, erzeugt mit Dots `fullcharts.cpp` und `fold.cpp`):

| Stufe | Dot (Nachtrag 407) | hier, mit Hall-Vorfilter | hier, ohne H/W |
|---|---:|---:|---:|
| Paarvertreter | 99 085 | 99 085 | 99 085 |
| Paare mit Q nach K | 94 418 | 94 418 | 94 418 |
| Tripel nach K | 3 098 426 | 3 098 426 | 3 098 426 |
| nach F1 | 307 920 | 307 920 | 307 920 |
| PH bestanden (Messung) | – | 167 207 | – |
| nach H | – | 92 039 | – |
| nach W = durchsucht | 307 920 | **335** | 307 920 |
| Suchknoten | 615 049 | 259 342 | 615 049 |
| Treffer | 0 | 0 | 0 |
| CAP | 1 (120, 4822, 17022) | derselbe | derselbe |

Mein Prüfer reproduziert ohne Filter Dots Stufenzahlen und sogar die Knotenzahl 615 049 exakt. Der Hall-Vorfilter entscheidet alle 99 085 Paarvertreter weiterhin. Er verkleinert die Suche um den Faktor ≈ 900 (307 920 → 335 Instanzen) und ändert das Ergebnis nicht. Der einzige Dickson-CAP übersteht W. Er bleibt auch mit Knotendeckel 5·10⁷ gedeckelt (11 min) und ist, wie bei Dot, nur geometrisch entschieden (gemeinsame Achsen, 50 > 48). Mit eigenen Dickson-Listen und eigenen Paarvertretern (`dickson_own`) ergeben sich dieselben Stufenzahlen (Knoten 260 304, abhängig von der Indexreihenfolge). Der eine CAP (120, 2652, 8945) hat dort in A und B die Flagmaske 8 und wird von `capcheck.py` mit 50 > 48 entschieden.

Der projektive Test PH allein lässt 54 % der F1-Tripel durch, die exakte Form H 30 %, W 0,11 %. Den Hauptanteil leistet also die gewichtete Form W, nicht die Projektion.

### 4.4 Positivkontrolle [N]

`posctl.cpp` nimmt den regulären Bogen (t, t², 1) aus Dots `control.py`. Er liefert 46 echte Zeilen mit A = B = Q = F₄₉* (2163 Zeilen im vollen Tripel). Alle 15 180 (DD*)-Dreier gelten. Als künstliche Gutmarkierung dient „Determinante Quadrat“ (Index-2-Untergruppe); der Bogen hat damit genau **11** gute Zeilen.

- H gilt.
- W gilt genau ab L = 11.
- Die Suche auf Bogenzeilen plus 300 pseudozufälligen Störzeilen findet bei L = 47 und L = 11 eine geprüfte Lösung (46 Zeilen, injektiv, alle (DD*), 11 gute). Bei L = 10 findet sie keine.

Damit sind K, H, W und die Suche an der Schranke positiv geprüft.

## 5. Vollrechnung beider Typen [N]

Rechenzeitschätzung vorab per Stichprobe (1/200 bzw. 1/1000 der Paare): {1,2,3} ≈ 13 CPU-min, {1,2,5}/{1,2,6} ≈ 2,0 CPU-h, jeweils mit PH-Messung. Die erste Fassung mit wortweisem Frühabbruch lag bei ≈ 6 CPU-h. Sie wurde vor dem Lauf durch die Bitscheibenzählung ersetzt; der Engpass war die Q-Abdeckung, nicht die Suche. Tatsächlich: 237 s und 2178 s Wand mit 4 Prozessen, also ≈ 16 CPU-min und ≈ 2,4 CPU-h.

| Stufe | {1,2,3} | {1,2,5}/{1,2,6} |
|---|---:|---:|
| ungeordnete Paarorbits | 850 254 | 3 370 254 |
| Paare mit Q nach K | 826 192 | 3 301 378 |
| Tripel nach K | 56 742 196 | 425 414 825 |
| nach F1 | 6 882 714 | 53 805 880 |
| PH bestanden (Messung) | 3 078 732 (44,7 %) | 22 713 872 (42,2 %) |
| nach H | 1 113 169 (16,2 %) | 7 398 563 (13,8 %) |
| nach W = durchsucht | 694 | 1012 |
| Suchknoten | 1 197 303 | 3 694 885 |
| **Treffer** | **0** | **0** |
| CAP (Deckel 2·10⁵) | 5 | 0 |

Anteil entschiedener Paarorbits: 100 % in beiden Typen.

**CAPs bei {1,2,3} [H/N]:** (82, 3694, 12483), (82, 3703, 49983), (84, 3703, 12483), (84, 14443, 49983), (415, 10684, 36851) (A-Vertreter, B-Index, Q-Index in den Listen von `lists 0`).

- In allen fünf haben A und B die Flagmaske 8. Die Liste entsteht also nur aus Marken, bei denen beide Chartachsen gemeinsame Achsen beider Träger sind (`lists.cpp` sammelt alle Flagkombinationen; keine Mehrdeutigkeit).
- Dann ist a bei b und b bei a gemeinsame Achse, ebenso i bei beiden. Alle vier Trägerwahlen am Paar sind zulässig.
- i zählt in allen vier C_rs, jeder der 46 übrigen Punkte in mindestens einer. Also ist Σ C_rs ≥ 50 > 48 = 4·12, und eine Wahl hat C ≥ 13 (Dot §3.3, `capcheck.py`).
- Zusätzlich rechnerisch: Mit Knotendeckel 5·10⁷ endet jede der fünf Instanzen nach 2,68–3,61 Mio. Knoten ohne Treffer (`capdeep_typ123`).

**Satz DL ({1,2,3}) und Satz DL ({1,2,5}/{1,2,6}) [H/N]:** Sind a, b, i drei Sterne desselben dieser Typen, a, b gegenseitig gut mit zwei weiteren gemeinsamen guten Nachbarn i, j₀, so gibt es eine Wahl der beiden Ankerträger mit mindestens 13 gemeinsamen guten Nachbarn. Lochlagen und Markierung von i sind beliebig. j₀ und alle übrigen Sterne sind beliebig.

## 6. Schluss für reine Halbierungssysteme [H/N/Ü]

**DA12 je Typ [H, Zählung N]:** Dots Eckenzählung benutzt vom Typ nur, dass jeder Stern zwei Träger mit je 26 Komponenten hat, die alle 48 sichtbaren Punkte überdecken. Sie gilt daher wörtlich für jeden Typ T:

- In 12 Sternen vom Typ T sind je Stern mindestens min_x [C(x,2) + C(11−x,2)] = 25 Eckenpaare gut, insgesamt ≥ 300.
- Es gibt C(12,3) = 220 Dreiecke, also ≥ 80 Paarbeiträge auf C(12,2) = 66 Paare.
- Ein Paar a, b erhält zwei verschiedene gemeinsame gute Nachbarn i, j₀ in festen Ankerträgern.
- a, b, i sind vom Typ T, also liefert DL(T) eine Trägerwahl mit C ≥ 13.

12 ist dabei die kleinste Sternzahl, für die die Eckenzählung den Doppelbeitrag erzwingt (`counting.py`).

**Satz HA (keine reine Halbierung) [H/N/Ü]:** Es gibt kein System aus 49 Sternen, die sämtlich halbierte André-Sterne sind. Beweis:

1. Hat ein Typ ≥ 12 Sterne, liefern DA12 und DL dieses Typs ein gegenseitig gutes Paar mit ≥ 13 gemeinsamen guten Nachbarn.
2. DD12 (Nr. 456, B) macht es kompatibel, D2 gibt einen Körperblock b ≥ 15.
3. D15 (Nachtrag 404, C) liefert für Systeme lauter halbierter André-Sterne volle K-Starrheit und damit den Ausschluss (wie Dot §4).
4. Also hat jeder der drei Typen höchstens 11 Sterne, zusammen höchstens 33 < 49. Widerspruch.

Gemischte Typtripel werden nicht gebraucht.

**Prüfung der Zählung aus Dot §5.2 [N]:** ⌈49/3⌉ = 17, also hat ein Typ mindestens 17 Sterne. Bei höchstens 11 Dickson-Sternen haben die beiden anderen Typen zusammen ≥ 38, einer also ≥ 19. Beides ist korrekt (`counting.py`, auch per Durchmusterung aller Verteilungen). Mit den jetzt vorliegenden drei DL-Sätzen genügt die einfachere Form „ein Typ ≥ 17 ≥ 12“.

**Nicht beansprucht:** Systeme mit nicht halbierten (niedrig gewechselten) André-Sternen oder anderen Fastebenen-Sternen. Für sie gilt weiterhin nur Dots Paar-/Blockerzwingung ab zwölf Sternen eines Halbierungstyps (DA12 je Typ + DD12). Der Abschluss gilt dort nur, wo Nachtrag 404 ihn trägt (z. B. höchstens zehn niedrige Sterne). Kein allgemeiner Anfang für Translationsebenen der Ordnung 49.

## 7. Reproduktion

`scripts/fernziel/staerke5_halbierung_typtests/run_all.sh` (POSIX sh, C++17, Python 3, nur Standardbibliothek; `SHARDS` Prozesse, Standard 4; `CXXFLAGS` überschreibbar). Der Lauf prüft beide SHA256SUMS (eigene und Dots), dass `geom.hpp` byteidentisch mit Dots ist, und vergleicht 14 Referenzdateien in `ref/` (ohne Zeiten, unabhängig von der Shardzahl, weil `merge.py` sortiert und summiert). Dots `fullcharts.cpp` und `fold.cpp` werden für den Dickson-Vergleich nur gelesen. Kontrolllauf mit 4 Kernen (ohne `-march=native`): 40 min 50 s Wand, 2,45 CPU-h, 14/14 Referenzen identisch, Rückgabecode 0.

| Datei | Inhalt |
|---|---|
| `lists.cpp` | Listen je Typ (Dots Erzeugung), Flags, Inversionsabschluss |
| `listcheck.cpp` | unabhängige Listenkontrolle |
| `pairs.cpp` | exakte Paarorbits |
| `search.hpp`, `typtest.cpp` | K, F1, PH, H, W, Suche; `only:i:j:k` für Einzelfälle |
| `posctl.cpp` | Positivkontrolle |
| `merge.py`, `capcheck.py`, `counting.py` | Zusammenführung, CAP-Entscheidung, Zählungen |
| `geom.hpp` | Kopie von Dots Datei (byteidentisch) |

**Hauptergebnis:** `ref/typ123.txt` und `ref/typ125.txt` (SHA-256 in `SHA256SUMS`).

## 8. Urteil

Die drei homogenen Dreisterntests sind gerechnet (Dickson bei Dot, die beiden anderen hier), alle negativ, alle CAPs entschieden. Der Anfang ist damit für jede Verteilung mit mindestens zwölf Sternen eines Halbierungstyps erzwungen. Reine Halbierungssysteme fallen relativ zu DD12 und D15. Für die Gegenlese wichtig: (i) die Notwendigkeit von W (§4.2, kurz), (ii) die Reduktion des guten Trägers auf lineare Hälften (§2, rechnerisch bestätigt), (iii) der Status von D15 (C).
