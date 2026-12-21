# B4: alle 4-MOLS(9) mit planarem Quadrat

21.12.2026 · Claude Code (Opus) · Branch `claude/b4-planar` · Code: [`scripts/fernziel/b4_planar/`](../../scripts/fernziel/b4_planar/) (mit `run_all.sh`, `output.txt`, `SHA256SUMS`, Zertifikaten unter `certs/`)

Grundlage: [`H4_MOONSHOT_FABLE.md`](H4_MOONSHOT_FABLE.md) §1.4 und Teil 2 Punkt 1, [Nachtrag 158](R3_TQ_ABNAHME_2_CLAUDE.md#nachtrag-158--h4-moonshot-fable-pr-614-21122026), [`LEAN_MDS_Q9_BAUPLAN_OPUS.md`](LEAN_MDS_Q9_BAUPLAN_OPUS.md). THEOREMS, RUN_LOG, STATUS, FERNZIEL sind nicht geändert (Auftrag); das Laufprotokoll steht unten in diesem Dokument.

Belegarten: **R** = Rechnung (exakt), **H** = Handbeweis, **V** = Schätzung. Nichts hier ist gegengelesen.

## Ergebnis in Kürze

- **B4 trägt (R).** Für jedes der 11 planaren Quadrate `P` sind alle Tripel paarweise orthogonaler Partner bestimmt. Jedes entstehende 4-MOLS(9) ist äquivalent zu einem der 96 Vertreter `n06k2-*` aus `data/mds_q9`, mit explizitem Zertifikat (Spaltenpermutation und Symbolpermutation je Spalte). Die Zertifikate prüft ein eigenes Python-Programm ohne nauty.
- **Vereinigung über die 11 `P`: genau die 96 Spezies**, davon 22 maximal und 74 nicht maximal. Die Zahl war vorhergesagt, nicht vorausgesetzt: Ein Netz außerhalb der 96 hätte den Lauf mit „NEUE SPEZIES“ abgebrochen.
- **Damit gilt `HP + B4 ⇒ H4`** (Zerlegung H, Rechnung R). Im Lean-Satz kann HP an die Stelle von H4 treten.
- **Kontrollen (alle R):**
  - Das elementar-abelsche Quadrat `Z3²` hat **12 445 836** Partner, wie EW §3.
  - Für alle 11 `P` gibt die Zählung ohne Symmetrie dieselbe Tripelzahl wie die Hochrechnung mit Symmetrie.
  - Eine Massenformel, die nur die 96 Vertreter und ihre Automorphismengruppen benutzt, gibt für alle 11 `P` dieselbe Tripelzahl wie die Suche.
  - Je Spezies sind die planaren Typen unter ihren 20 Quadraten genau die `P`, aus denen die Suche sie gefunden hat (96/96).
  - Die Maximalität (Existenz einer 7. Klasse) ergibt 22/74, übereinstimmend mit der Herkunft (`maxMOLS9.4` von EW gegenüber Streichungen aus 5-MOLS).
- **Aufwand:** Mit der Symmetrie von `P` braucht die ganze Suche **2,9·10⁷ Knoten** über alle 11 `P`, nativ 1,5 CPU-Minuten (Modus `sym2`). Ohne Symmetrie sind es 4,4·10⁸ Knoten und 6 CPU-Minuten. Zum Vergleich: K7.1 hat 1,32·10⁸ Knoten, und zwar über Bitmengen mit 20 000 statt 81 Bit. Die Abbruchregel (24 h CPU für ein einzelnes `P`) greift nirgends; das teuerste `P` (`Z3²`) braucht 5 CPU-Minuten ohne Symmetrie.

## 1. Aufgabe und Begriffe

- Ein 4-MOLS(9) ist hier ein `(6, 9², 5)_9`-Code, gleichwertig ein Netz mit 6 Parallelklassen auf 81 Punkten. Äquivalenz heißt Spaltenpermutation und Symbolpermutation je Spalte, wie in `data/mds_q9`.
- **Planar** heißt ein lateinisches Quadrat, wenn sein 3-Netz in einer affinen Ebene der Ordnung 9 liegt. Davon gibt es 11 Spezies (Owens–Preece a–k). Erzeugt werden sie mit `nets.net_species(9, 7)` aus `scripts/fernziel/mds_q9_t7`, wie in `h4_moonshot/planar.py`. Die Zuordnung `P0`–`P10` zu den Buchstaben a–k habe ich nicht hergestellt. `P0` ist das Quadrat von `Z3²` (per kanonischer Form erkannt).
- **HP:** Jedes 4-MOLS(9) enthält drei Spalten, deren 3-Netz zu einem der 11 planaren Quadrate äquivalent ist („paratop“).
- **Partner** von `P`: eine Zerlegung der 81 Zellen in 9 disjunkte Transversalen von `P`, also ein orthogonaler Partner bis auf Umbenennung der Symbole. Normiert wird so, dass die Klasse durch Zelle `(0, c)` das Symbol `c` trägt.
- **Tripel** zu `P`: eine ungeordnete Menge `{A, B, C}` von Partnern, die paarweise orthogonal sind. Das sind genau die 6-Netze, deren erste drei Klassen die Klassen von `P` sind (Zeile, Spalte, Symbol, Zellen fest).
- Zwei Partner `A`, `B` sind genau dann orthogonal, wenn jede Transversale von `B` auch eine Transversale des Quadrats `A` ist (H, direkt aus der Definition).

## 2. Verfahren

**Reduktion auf Tripel (Lemma 1, H).** Ein 4-MOLS `X` mit drei Spalten `S`, deren 3-Netz zu dem von `P` äquivalent ist, ist äquivalent zu einem Netz `P | A | B | C` mit einem Tripel `{A, B, C}` zu `P`.

*Beweis.* Man setzt die Äquivalenz `X|S → N(P)` (Spaltenpermutation und Symbolpermutationen auf `S`) zu einer Äquivalenz von `X` fort, mit `S` auf den Spalten 0, 1, 2 und beliebigen Symbolpermutationen auf den anderen drei Spalten. Danach sind die ersten drei Spalten genau die Wörter `(r, c, P[r][c])`. Jede weitere Spalte ist dann ein lateinisches Quadrat, das zu `P` und zu den anderen beiden orthogonal ist. Die Symbole normiert man über Zeile 0. ∎

**Suche (R, `b4.c`, nur `std` und nauty/Traces).**
1. Alle Transversalen von `P` per Rückverfolgung über die Zeilen bestimmen.
2. Alle Partner als exakte Überdeckung bestimmen. Tiefe `d` wählt die Transversale durch Zelle `(0, d)`. Das ist zulässig, weil jede Transversale Zeile 0 genau einmal trifft; nach `d` Schritten sind also genau `(0, 0)…(0, d−1)` bedeckt. Die Ausgabe ist von selbst normiert und lexikographisch sortiert (geprüft).
3. Zu jedem `A`: die Liste `T_A` der Transversalen von `P`, die auch Transversalen von `A` sind. Dann alle `B` als exakte Überdeckung aus `T_A`. Zu jedem `B` die Liste `T_A ∩ T_B` und daraus alle `C`.
4. Gezählt werden die geordneten Paare `(B, C)`; jedes Tripel tritt so genau 6-mal auf (3 Wahlen für `A`, 2 Reihenfolgen).
5. Jedes Tripel mit `B < C` (Transversalennummern lexikographisch) geht mit Traces in kanonische Form, auf einem Graphen mit Wort-, Symbol- und Spaltenknoten (141 Knoten). Die Form wird mit den kanonischen Formen der 96 Vertreter verglichen. Das Zertifikat ergibt sich aus den beiden kanonischen Beschriftungen und wird in `b4.c` sofort nachgeprüft (Bildmenge gleich Vertreter). Passt kein Vertreter, bricht das Programm ab.
6. Die 96 Vertreter haben paarweise verschiedene kanonische Formen; auch das prüft `b4.c`.

**Symmetrie (Lemma 2, H).** Sei `G(P)` die Gruppe der Permutationen der 81 Zellen, die die Menge der drei Klassen von `P` auf sich abbilden (Klassen dürfen vertauscht werden). Das ist die Autoparatopiegruppe. Sie wird mit dreadnaut auf dem Code-Graphen von `P` bestimmt (`prep.py`). Dort wird auch geprüft, dass jeder Erzeuger Klassen auf Klassen abbildet; in `b4.c`, dass er Transversalen auf Transversalen abbildet.
- `g ∈ G(P)` bildet Transversalen auf Transversalen ab, Partner auf Partner, und erhält Orthogonalität.
- Das Netz `P | A | B | C` ist über die Punktbijektion `g` äquivalent zu `P | gA | gB | gC`, denn die Klassen von `P` gehen in sich über.
- Also genügt es, für `A` einen Vertreter jeder `G(P)`-Bahn zu nehmen. Weil das Tripel ungeordnet ist, darf jedes seiner drei Elemente die Rolle von `A` spielen.

Zwei Ausprägungen:
- **`sym`:** Alle Partner werden aufgezählt; die Bahnen bildet Union-Find mit den Erzeugern. `A` läuft nur über die Bahnvertreter. Weil die Zahl der `(B, C)`-Paare zu `A` unter `G(P)` invariant ist, gilt `#Tripel = Σ_Vertreter |Bahn| · #Paare(A) / 6`. Dieser Modus schreibt die Zertifikate.
- **`sym2`:** Ohne vollständige Partnerliste. Sei `St = Stab_{G(P)}(Zelle 0)`, als ganze Gruppe durch Abschluss der Erzeuger gewonnen. Auf Tiefe 0 sind nur Vertreter der `St`-Bahnen auf den Transversalen durch Zelle 0 zugelassen.
  - Begründung: Jeder Partner `A` hat genau eine Transversale `t` durch Zelle 0. Ein `h ∈ St` bildet `t` auf ihren Vertreter ab. `hA` ist ein Partner, dessen Transversale durch Zelle 0 der Vertreter ist, und `P | hA | hB | hC` ist äquivalent.
  - Erzeugt wird so jede `G(P)`-Bahn von Partnern (meist mehrfach). Dieser Modus ist die Eingangsgröße für ein Kernel-Zertifikat, weil er nur einen Suchbaum braucht.
- **`nosym`:** `A` läuft über alle Partner. Das dient als Kontrolle der Tripelzahl und gibt die Knotenzahl ohne Symmetrie.

**Knoten** = Aufrufe der Rekursion bei der Partnersuche (Schritt 2), dazu die Aufrufe auf den Stufen B und C (Schritt 3).

**Massenformel (R, `mass.py`, unabhängig von der Suche).** Ein Tripel zu `P` liefert ein Netz `X` aus den 96 Vertretern. Paare `(X, φ)`, wobei `φ` drei Klassen `S` von `X` auf die Klassen von `P` abbildet, zählt man auf zwei Arten. Es ergibt sich
`#Tripel(P) = Σ_X Σ_{Aut(X)-Bahnen O von Spaltentripeln S mit X|S ≅ N(P)} |O| · |G(P)| / |Aut(X)|`.
Die Formel setzt die Vollständigkeit der 96 voraus, nicht die Suche. Die Gleichheit mit der Suche für alle 11 `P` prüft also, dass beide zusammenpassen.

## 3. Ergebnisse je planarem Quadrat

Lauf vom 21.12.2026, ein Thread. Zeiten in CPU-Sekunden (zweiter Gesamtlauf; der erste wich um bis zu 15 % ab, die Zahlen nicht).

| `P` | Herkunft (Ebene : Bahn) | `\|G(P)\|` | Transv. | Partner | Bahnen | **Tripel** | **Spezies** | Knoten ohne Sym. | Knoten `sym` | Knoten `sym2` | Zeit nosym / sym / sym2 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| P0 (`Z3²`) | desarg:0 | 23 328 | 2241 | **12 445 836** | 998 | 105 956 | 76 | 357 696 806 | 326 478 080 | 16 916 607 | 315 / 208 / 62 |
| P1 | hall:0:…45-54 | 96 | 417 | 11 448 | 271 | 70 | 5 | 108 200 | 87 808 | 54 050 | 0,1 / 0,1 / 0,1 |
| P2 | hall:0:…54-81 | 48 | 489 | 197 | 15 | 71 | 5 | 114 273 | 108 758 | 30 420 | 0,1 / 0,2 / 0,2 |
| P3 | dualhall:0 | 96 | 553 | 3120 | 94 | 70 | 3 | 267 427 | 257 116 | 94 580 | 0,1 / 0,2 / 0,2 |
| P4 | dualhall:81 | 432 | 801 | 4171 | 42 | 1097 | 18 | 1 013 048 | 890 764 | 95 919 | 0,3 / 1,1 / 1,2 |
| P5 | hughes:0:…51-59 | 972 | 1620 | 1 241 361 | 1904 | 14 133 | 66 | 68 627 998 | 65 485 725 | 9 980 029 | 40 / 34 / 25 |
| P6 | hughes:0:…59-67 | 72 | 861 | 242 832 | 4283 | 73 | 10 | 3 360 662 | 3 039 102 | 1 219 298 | 1,8 / 1,0 / 0,8 |
| P7 | hughes:0:2-10-35… | 72 | 405 | 8928 | 251 | 503 | 44 | 150 769 | 100 974 | 86 439 | 0,1 / 0,7 / 1,0 |
| P8 | hughes:13:…47-62 | 6 | 369 | 59 | 17 | 47 | 6 | 27 080 | 24 217 | 19 337 | 0,1 / 0,2 / 0,3 |
| P9 | hughes:13:…47-87 | 216 | 855 | 403 056 | 2341 | 294 | 7 | 4 305 682 | 3 649 248 | 754 729 | 2,7 / 1,3 / 0,9 |
| P10 | hughes:13:…62-68 | 12 | 351 | 2886 | 429 | 44 | 3 | 49 103 | 43 143 | 28 928 | 0,1 / 0,2 / 0,2 |
| **Summe** | | | | | | | **96** (Vereinigung) | **4,36·10⁸** | 4,00·10⁸ | **2,93·10⁷** | 361 / 247 / 92 |

Spalten:
- **Partner:** normierte Partner. **Bahnen:** Bahnen der Partner unter `G(P)`.
- **Tripel:** Tripel ohne Symmetrie gezählt; gleich der Hochrechnung aus `sym` und gleich der Massenformel.
- **Spezies:** verschiedene Vertreter, die bei diesem `P` vorkommen.
- **Knoten `sym`:** volle Partnersuche, danach B/C nur über die Bahnvertreter. Die Partnersuche dominiert, bei P0 mit 3,25·10⁸ Knoten; die B/C-Stufe allein hat 1,6·10⁶ Knoten gegenüber 3,3·10⁷ ohne Symmetrie.
- **Knoten `sym2`:** eingeschränkte Partnersuche plus B/C.

Ausgewählte Teilzahlen (`logs/`):

| `P` | `\|St\|` | Transv. durch Zelle 0 / Vertreter | Partner in `sym2` | Partnersuche `sym2` | B/C `sym2` | Zertifikate (`sym`) | Traces-Aufrufe `sym2` |
|---|---|---|---|---|---|---|---|
| P0 | 288 | 249 / 10 | 607 701 | 11 972 309 | 4 944 298 | 15 209 | 44 112 |
| P5 | 12 | 180 / 30 | 210 600 | 8 999 878 | 980 151 | 3 457 | 12 630 |
| übrige 9 | | | 218 300 | 1 974 332 | 409 368 | 1 681 | 2 394 |

**Spezies je `P`** (Nummern `n06k2-NN`; Liste: `output.txt`, Abschnitt verify_certs):
- Jede Spezies entsteht aus 1 bis 5 der 11 Typen; Verteilung `{1: 10, 2: 34, 3: 45, 4: 5, 5: 2}`.
- Nur aus einem `P` entstehen:
  - aus P0: `01`, `02`, `03`, `04`, `06`;
  - aus P4: `40`;
  - aus P9: `59`;
  - aus P5: `86`, `87`, `96`.
- Die kleinsten Teilmengen der 11 Typen, die schon alle 96 liefern, haben 6 Elemente: `{P0, P4, P5, P9}` zusammen mit P1 oder P3 und mit P8 oder P10 (4 Mengen).
- `Z3²` allein liefert 76 Spezies.

**Zertifikate.**
- Ort: `certs/P<i>.txt.xz`, zusammen 460 KB (größte Datei 309 KB).
- Format: je Tripel mit `A` = Bahnvertreter eine Zeile `A B C id π σ`. `A`, `B`, `C` stehen als je 81 Ziffern (Zelle `r·9+c`), `π` als Spaltenpermutation (6 Ziffern), `σ` als 6 × 9 Symbolziffern. Die Bildmenge `{w' : w'[π(j)] = σ_j(w[j])}` ist die Wortliste von `id`.
- Summe über alle `P`: 20 347 Zertifikate.
- Prüfung mit `verify_certs.py` (Python-Standardbibliothek, ohne nauty, ohne `b4.c`):
  - Die Vertreter liest es aus `data/mds_q9/codes`, mit SHA-256 gegen `classes.json`.
  - Für jede Zeile prüft es: lateinisch und paarweise orthogonal mit `P` (6-Netz), Normierung, Bijektivität von `π` und `σ`, Bildmenge gleich Vertreter.
  - Ergebnis: 20 347/20 347 bestanden, Vereinigung 96, davon 22 maximal.
- Zwei Gesamtläufe ergeben bytegleiche Zertifikate.

## 4. Folgen für H4 gegen HP im Lean-Plan

**Logik (H, mit B4 als R).** Angenommen HP, und `X` ist ein 4-MOLS(9). Dann gibt es drei Spalten, deren 3-Netz zu einem `P_i` äquivalent ist. Nach Lemma 1 ist `X` äquivalent zu `P_i | A | B | C` für ein Tripel zu `P_i`. Nach Lemma 2 ist das äquivalent zu einem Tripel, das die Suche erzeugt. Nach B4 ist dieses zu einem der 96 Vertreter äquivalent. Also gilt H4. Umgekehrt folgt HP aus H4 (Fable, `planar.py`). **HP und H4 sind also gleichwertig, gegeben B4.**

**Kosten im Kernel (V).**
- B4 als Suchbaum-Checker hat in der Form `sym2` 2,93·10⁷ Knoten über alle 11 `P`, davon 58 % bei P0 und 34 % bei P5. Je Knoten fallen Bitmengen-Operationen auf 81 Bit an; bei K7.1 sind es 20 000 Bit.
- Mit dem K7.1-Modell des Bauplans (0,3–1 ms je Knoten, eher zu hoch für 81 Bit) ergeben sich **2,4–8 CPU-Stunden**; mit 0,05–0,3 ms je Knoten wären es 0,4–2,4 h.
- Dazu kommen:
  - die Transversalenlisten (≤ 2241 je `P`, Prüfung: lateinisch, vollständig);
  - die Gruppe `St` als geprüfte Permutationen, mit einem Zeugen `h` je Transversale durch Zelle 0 (≤ 249 je `P`);
  - die Isomorphiezertifikate. Bei `sym2` sind das 59 136 Traces-Aufrufe, je etwa 500 Tabellenzugriffe, also Minuten.
- B4 kostet damit etwa ein Fünftel der Knoten von K7.1 (1,32·10⁸) und deutlich weniger Bitarbeit. Die Hochrechnungen sind nicht im Kernel gemessen.
- **Mögliche weitere Kürzung (V):** ein Stabilisator auch auf Tiefe 1 (Stabilisator von Zelle 0 und `t₀`), und eine Kanonizitätsprüfung von `A` vor der B/C-Stufe. Bei P0 kann die Partnersuche (1,2·10⁷) dadurch vermutlich noch um einen Faktor 2–10 schrumpfen. Nicht gerechnet.

**Formulierung im Lean-Satz.**
- Heute: `hH4 : ∀ C, IsMDS C 5 → ∃ i : Fin 96, Equiv C (rep96 i)`. Die Liste `rep96` (96 × 81 Wörter der Länge 6) ist Teil der Aussage.
- Mit HP: `hHP : ∀ C, IsMDS C 5 → ∃ S : Spaltentripel, ∃ p : Fin 11, Equiv (C|S) (planar11 p)`.
  - In der Aussage stehen dann nur 11 Quadrate (11 × 81 Einträge).
  - `rep96` wird zu Beweisdaten (Ziel der Zertifikate) und verschwindet aus der Aussage.
  - Die 11 planaren Quadrate lassen sich zudem aus den vier Ebenen erzeugen (LKT).
- **Absicherung:** HP ist nicht besser abgesichert als H4 (Fable §1.4). Beide beruhen auf der EW-Durchmusterung. HP ist aber eine Aussage ohne Liste und schwächer in der Form. B4 kostet im Kernel voraussichtlich Stunden (V).
- **Schwächste Fassung von HP:** Alle 11 Typen müssen zugelassen bleiben. Eine Fassung mit nur 6 Typen (kleinste Überdeckung oben) wäre eine *stärkere* Voraussetzung, also kein Gewinn. B4 muss deshalb alle 11 `P` rechnen; P0 ist ohnehin unverzichtbar, weil 5 Spezies nur dort entstehen.
- **Nebenertrag (R):** eine zweite Herleitung der 96 Vertreter, die nicht von der EW-Liste der 4-MOLS abhängt, sondern nur von HP und den vier Ebenen. Die Namen der Vertreter stammen aus `data/mds_q9`.

**Empfehlung für die Entscheidung:** HP + B4 statt H4 ist bezahlbar. Ein Teil von B4 sollte als erster Kernel-Messpunkt dienen; P8 mit 2·10⁴ Knoten passt in wenige Deklarationen. Danach misst man ein mittleres `P` (P6 oder P9, ≈ 10⁶ Knoten) und rechnet auf P0 hoch.

## 5. Grenzen

- **Vollständigkeit der Suche (R, kein Zertifikat).**
  - Dass alle Tripel gefunden sind, belegen die Programmlogik und drei Gegenproben: Zählung ohne Symmetrie gleich Hochrechnung, Massenformel, `Z3²` gleich 12 445 836.
  - Ein prüfbares Vollständigkeitszertifikat (Suchbaum) erzeugt `b4.c` nicht. Das wäre die Aufgabe des Kernel-Checkers.
- Die Massenformel setzt die 96 Vertreter als vollständig voraus. Sie prüft die Zusammenpassung von Suche und Liste, nicht H4.
- Die Kanonformen (Traces) dienen nur zum Finden der Zuordnung. Das Ergebnis „jedes gefundene Tripel liegt in einer der 96 Klassen“ beruht allein auf den geprüften Zertifikaten.
- Dass die 96 paarweise verschieden sind, zeigen die Traces-Formen (in `b4.c`) und die Invariante `G` des Prüfers in `data/mds_q9`.
- Die Erzeuger von `G(P)` stammen von dreadnaut. Sie werden als Klassen erhaltende Zellpermutationen geprüft; dass sie die ganze Gruppe erzeugen, ist für die Korrektheit nicht nötig. Eine kleinere Gruppe gäbe nur mehr Bahnen. `|G(P)|` aus dem Abschluss stimmt für alle 11 `P` mit dreadnaut überein.
- Die Zuordnung `P0`–`P10` zu Owens–Preece a–k ist nicht hergestellt.

## Kontrollen und Reproduktion

- `sha256sum -c verifiers/SHA256SUMS`: 3/3 OK; `git diff origin/main -- verifiers/` leer. Kein Array, kein Verifier-Lauf nötig.
- `cd scripts/fernziel/b4_planar && sha256sum -c SHA256SUMS && ./run_all.sh | diff - output.txt`: Abweichungen nur in Zeitangaben (Tabellenspalten `t …`, Zeilen „Partner … s“); die Zertifikate `certs/*.xz` sind bytegleich (zwei Läufe).
- Laufzeit `run_all.sh`: 12 min auf einem Thread. Braucht gcc, nauty/Traces 2.8.8 (`libnauty-dev`, `dreadnaut`) und Python 3.13 (Standardbibliothek; `prep.py` und `mass.py` nutzen `../mds_q9_t7` und dreadnaut).
- Hardware: Cloud-Container, Intel Xeon 2,30 GHz, 4 Threads (genutzt: 1), 15 GiB; Speicher bei P0 geschätzt 0,4 GiB (Partnerliste 12,4 Mio. × 18 Byte plus Bahnen), nicht gemessen.

## Laufprotokoll

| Feld | Wert |
|---|---|
| Datum / Phase | 21.12.2026 / Fernziel, Lean-Plan MDS q = 9, Voraussetzung H4/HP |
| Lauf-ID | `B4-PLANAR` |
| Zielzelle | 4-MOLS(9) = `(6, 9², 5)_9` = `OA(81; 2, 6, 9)` = `CA(81; 2, 6, 9)`, die ein planares Quadrat enthalten |
| Modus / Algorithmus | exakte Aufzählung: Transversalen, exakte Überdeckung (Tiefe = Zelle `(0, d)`), Tripel über `T_A ∩ T_B`; Symmetrie `sym` (Bahnen der Partner), `sym2` (Stabilisator von Zelle 0); Traces-Kanonform, Zertifikate |
| Parameter, Seed | deterministisch, kein Seed |
| Hardware | Intel Xeon 2,30 GHz, 1 von 4 Threads, 15 GiB |
| Zeit | `run_all.sh` 12 min (alle 11 `P`, drei Modi, Prüfung); B4 allein in `sym2` 92 CPU-s |
| Durchsatz | ≈ 1,1·10⁶ Knoten/s (P0 ohne Symmetrie: 3,58·10⁸ Knoten in 315 s) |
| Bestwert | alle 11 `P` vollständig; Vereinigung 96 Spezies (22 maximal / 74 nicht maximal); 20 347 Zertifikate |
| Belegart | exakte Rechnung (R), Zertifikate unabhängig geprüft (`verify_certs.py`); Positivkontrolle `Z3²` = 12 445 836 (EW §3) bestanden; Vollständigkeit der Suche durch Gegenproben, nicht zertifiziert |

## HANDOVER

```
branch: claude/b4-planar
commit: siehe PR
target: B4 (H4_MOONSHOT_FABLE §1.4, Teil 2 Punkt 1): alle 4-MOLS(9) mit planarem Quadrat, Zuordnung zu den 96
ergebnis: B4 traegt. Alle 11 planaren P gerechnet; Vereinigung genau 96 Spezies (22 max / 74 nicht max);
  Tripel je P 105956/70/71/70/1097/14133/73/503/47/294/44; Z3^2: 12 445 836 Partner (EW §3);
  Knoten mit Symmetrie (sym2) 2,93e7 gesamt, ohne 4,36e8; HP + B4 => H4
live_record: keiner
run_log (letzte 3, unveraendert): nicht geaendert (Auftrag); Laufprotokoll im Dokument
gate_status: verifiers SHA 3/3 OK, git diff origin/main -- verifiers/ leer; kein Array
files: neu docs/fernziel/B4_PLANAR_OPUS.md, scripts/fernziel/b4_planar/ (Code, input/, certs/, logs/,
  output.txt, SHA256SUMS) / geaendert keine / geschuetzte Pfade: leer
deviations: Owens-Preece-Buchstaben a-k nicht zugeordnet (P0..P10 nach Ebene); nauty per apt nachinstalliert
  (2.8.8); kein Vollstaendigkeitszertifikat (nur Gegenproben); ANSAETZE/INDEX nicht geaendert;
  Massenformel im ersten Entwurf falsch hergeleitet (|O|^2), korrigiert vor dem Gesamtlauf;
  Budget ca. 2 h Wanduhr, Rechnung 2 x 12 min
unverified: Kernel-Kosten B4 2,4-8 CPU-h bzw. 0,4-2,4 h (V); weitere Kuerzung Faktor 2-10 (V);
  Lemma 1/2 und Massenformel Handbeweis (H, nicht gegengelesen); Vollstaendigkeit der Suche R ohne Zertifikat
repro: cd scripts/fernziel/b4_planar && sha256sum -c SHA256SUMS && ./run_all.sh | diff - output.txt (nur Zeitzeilen)
decision_question: (1) Lean-Satz mit HP (11 Quadrate, listenfrei) + B4 statt H4 (96 Datensaetze)?
  Vorhersage: B4 im Kernel 2,4-8 CPU-h bei 2,93e7 Knoten, gegen K7.1 1,32e8 Knoten. (2) Erster Kernel-Messpunkt
  B4 an P8 (2e4 Knoten), dann P6/P9 (1e6)? (3) Stabilisator auf Tiefe 1 nachruesten (P0 1,2e7 -> geschaetzt 1e6-6e6)?
```
