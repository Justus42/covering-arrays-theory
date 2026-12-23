# t = 4: schärfere Kodierung und Randzerlegung, q = 9 (Opus, 22.12.2026)

Grundlage: [T4_SAT_OPUS.md](T4_SAT_OPUS.md) (Modelle `two`, `skel`, Fälle, Zertifikatskette),
Nachtrag 179 in [Abnahme 2](R3_TQ_ABNAHME_2_CLAUDE.md), [Zwei Erzeuger (Astra)](T4_ZWEI_ERZEUGER_ASTRA.md),
[Moonshot (Astra)](T4_MOONSHOT_ASTRA.md).
Code: [`scripts/fernziel/t4_cubes/`](../../scripts/fernziel/t4_cubes/) mit
[`run_all.sh`](../../scripts/fernziel/t4_cubes/run_all.sh),
[`output.txt`](../../scripts/fernziel/t4_cubes/output.txt),
[`SHA256SUMS`](../../scripts/fernziel/t4_cubes/SHA256SUMS),
Zertifikatsliste [`results/q9/certificates.txt`](../../scripts/fernziel/t4_cubes/results/q9/certificates.txt),
je Fall der entscheidende Lauf in [`results/q9/summary.txt`](../../scripts/fernziel/t4_cubes/results/q9/summary.txt).

## Teil 1 · Ergebnis

* **q = 9 nicht entschieden: 212 von 232 Randfällen UNSAT mit geprüftem
  Zertifikat, 20 nicht gerechnet (Budget erschöpft).** Kein Fall SAT. Offen
  sind die Bahnen 188–207 (n4 = 1, 2, 3, 4: 3, 7, 5, 5 Fälle). Sie liegen in
  der Klasse, die alle mit kissat fielen (Teil 5); geschätzt ≈ 9 Thread-h für
  alle 20 (Mittel der 54 entschiedenen Fälle mit n4 ≤ 4: 0,43 h je Fall).
  Befehl in Teil 5. Belegart: Rechnung, je Fall LRAT geprüft von `cake_lsr`
  (verifizierter Prüfer); bei 64 Fällen über kissat → DRAT → `drat-trim` →
  LRAT → `cake_lsr`.
* **Was die 232 Fälle zeigen würden.** Sind alle UNSAT, so ist das nackte
  Skelett `encode.py skel 9 --sym 0` unerfüllbar (Satz R3, Vollständigkeit
  in 3.3; Belegart: Handbeweis + Rechnung `check_rims.py`, `subset.py`), und
  damit auch die alten Fälle `skel` 9 c0, c1 aus #644 (enthalten dessen
  Klauseln wörtlich). Das ist die Kalibrierung „q = 9 kein Objekt“.
* **Neue Kodierung.** Entscheidend ist die Randzerlegung (3.3): Satz R1
  (Rand = echte Kantenfärbung von K₈), R2 (232 Bahnen normierter Ränder,
  zwei unabhängige Programme), R3 (Ankerpaar mit minimalem n4 plus
  Zählschranken). Mit R3 fällt der typische Fall in 1–5 min (Median
  0,27 Mio. Konflikte), statt > 4 h für die alten Fälle. Die Bedingungen
  D1–D4 (abgeleitete Ebene) und L1 (Restgraphen) sind bewiesen, gegengeprüft
  (q = 3 SAT bleibt SAT, q = 5, 7 UNSAT bleibt UNSAT; q = 4, 8 entfallen,
  die Sätze gelten für ungerades q) und wirkungslos.
  Lex-Leader über die Ankerwahl hinaus und Bisi–Rinaldi nicht verwendet.
* **Würfeln (`march_cu`)**: eingebaut (`cnc.sh`, Würfel einzeln zertifiziert,
  Vollständigkeit über „Fall ∧ ¬Würfel₁ ∧ … ∧ ¬Würfelₙ“ UNSAT geprüft), an
  den Fällen 47, 85, 95 gemessen: teurer als monolithisch, für das Ergebnis
  nicht verwendet.
* **Modell `two` (Fälle 0, 3, 6) und q = 11: nicht gerechnet** (Teil 6).
  q = 11 hätte ≥ 2·10⁷ Randfälle (Knuth-Schätzung), ein Probefall blieb nach
  30 min offen.
* **Hashes aus #644.** `skel` 9 Fall 2 (Erstlauf): gleicher Build, gleiche
  Konfliktzahl 18 923 624 wie die Wiederholung, CaDiCaL deterministisch,
  also LRAT-SHA-256 `bd127f6448ab69a908be5ea84e53c1ab7c3750d764400240a50f653ac2c88182`
  (Belegart: Argument über Determinismus, Wiederholung gerechnet in #644).
  `two` 9 Fälle 0, 3, 6: Läufe mit Zeitabbruch, ihr Strom hängt von der
  Wandzeit ab und ist nicht reproduzierbar; die Hashes bleiben `n/a`.
* **Budget:** 58,1 Thread-h (CPU-Zeit aller Prozesse seit Containerstart,
  `/proc/stat`), Grenze 60. Aufteilung in Teil 5.

## Teil 2 · Warum die offenen Fälle hart sind (Messung)

Alle Zahlen: CaDiCaL 2.1.3, ein Thread, ohne Beweis, sofern nicht anders gesagt
(Rechnung; Protokolle der Messläufe nicht im Repo, Befehle in Teil 7).

| Messung (q = 9) | Konflikte | Deutung |
|---|---:|---|
| `two` Fall 6, 6 von 4 096 `march_cu`-Würfeln (Tiefe 12) | 0,4–1,6 Mio. je Würfel, 2 nach 300 s offen | Lookahead-Würfel verkleinern kaum: hochgerechnet > 2·10⁹ Konflikte |
| `two --sym 1`, Seite P ganz fest (Zufallsfärbung) | ≈ 1 200 | eine Seite fest ⇒ sofort UNSAT (wie in #644) |
| … nur die 20 Objekte auf 5 Punkten von U fest | 4 200 / 6 900 | |
| … nur 10 Objekte auf 4 Punkten fest | > 0,9 Mio. (120 s) | scharfer Übergang |
| … Stern eines Punktes von U (36 Objekte) fest | 0,80 Mio. | lokal, wirkt kaum |
| … Stern des anderen Ankers ∗ (= „Rand“, 36 Objekte) fest | 2 400–7 900 (5 Proben) | global, wirkt stark |
| `two`, nur der Rand fest (Bahnvertreter, Seite P ohne S1) | > 1,15 Mio. (120 s) | die Proben oben hatten zusätzlich die Objekte über {0,1} fest |
| `skel`, Rand an (P,Q) fest, sonst S1 | 1,14 / 1,40 Mio. (Fälle 0, 1), > 1,3 Mio. (Fälle 100, 231) | |
| dasselbe + (P,Q) minimiert n4 (Satz R3) | 0,26 / 0,21 / 0,33 Mio. (Fälle 0, 1, 100) | Faktor 4–7 |
| D1–D4 bzw. Restgraph mod 3 zugefügt | q = 7: 36 k → 38 k (`two`), 63 k → 146 k (`skel`); Randfall 0: 1,14 → 1,14 Mio. | keine Wirkung |
| schwere Randfälle mit R3 (n4 klein), CaDiCaL | 47: > 12,1 Mio. (4 h); 73: > 11,1 Mio.; 79: > 10,7 Mio.; 85: > 2,45 Mio. (20 min), mit `--unsat` > 2,31 Mio. (15 min) | schwerer Rand der Verteilung, Median 0,27 Mio. |
| dieselben, kissat 4.0.5 | 85: 0,63 Mio. (195 s); 73: 0,53 Mio. (184 s); weitere in Teil 5 | Löserwechsel löst den schweren Rand |
| Fall 47, `march_cu -d 7` (128 Würfel) | Würfel 0–54: 0,8 k–225 k; Würfel 55 > 5,4 Mio. (50 min) | Würfeln verlagert die Härte nur |
| Fall 85, `march_cu -d 7` | Würfel 0–4: je 160 k–273 k | hochgerechnet ≈ 25 Mio. für alle 128, teurer als monolithisch |
| Fall 85, Teilfälle n4(Q,P) = t mit Gleichstandsregel (`--rev t`) | t = 4: 0,45 Mio.; t = 6: 0,53 Mio.; t = 9: > 0,98 Mio. | 21 Teilfälle, teurer als monolithisch |

**Diagnose.** Bei q = 9 muss der Löser im Kern alle Färbungen einer Seite
durchgehen; jede einzelne scheitert schnell, aber es sind sehr viele, und die
alte Fallzerlegung (S4–S6) fixiert nur die Lage an *einem* Punkt. Die
Symmetrie, die übrig bleibt, ist die Wahl des Ankerpaars: Jede Lösung des
Skeletts käme in rund 90 Lagen vor (geordnete Paare von Erzeugern). Der Rand
ist die kleinste globale Größe, die die Seite stark genug festlegt, und er
hat bei q = 9 nur 232 Isomorphieklassen. Die Wahl des Paars mit minimalem n4
nimmt den größten Teil der 90-fachen Mehrdeutigkeit weg. Danach ist der
typische Fall in 1–5 min erledigt. Schwer für CaDiCaL bleiben die Fälle mit
kleinem n4 (≤ 6, vor allem ≤ 4), weil dort die Schranken aus R3 wenig
festlegen; kissat löst sie in 2–10 min (0,4–2,6 Mio. Konflikte), die
Prüfung über `drat-trim` kostet danach 6–35 min je Fall und ist der größte
Posten im Budget. Würfeln mit `march_cu`
(Auftrag Punkt 3) habe ich eingebaut (`cnc.sh`) und an zwei schweren Fällen
gemessen; es war hier teurer als der Löserwechsel und wird für das Ergebnis
nicht gebraucht.

## Teil 3 · Neue Bedingungen (Sätze mit Beweis)

Bezeichnungen wie in T4_SAT_OPUS: Bogen K mit q+1 Punkten (= Spalten),
Wort w_S für |S| ∈ {2,3} mit Nullstellen genau S, Werte 1 … q−1 sonst; je
zwei Wörter stimmen in höchstens zwei Stellen überein (Nullen mitgezählt).
Ungerades q. Belegart aller Beweise: Handbeweis (C), gegengeprüft wie in
Teil 4 angegeben.

### 3.1 Abgeleitete Ebene (D1–D4): gültig, ohne Wirkung

Leitet man die Laguerre-Ebene in einem Bogenpunkt A ab, entsteht eine affine
Ebene der Ordnung q: Punkte (j, s) mit Spalte j ≠ A, Geraden = Kreise durch
(A, 0) und die Senkrechten. Im projektiven Abschluss ist
O = {(j,0) : j ≠ A} ∪ {V} ein Oval (V = Fernpunkt der Senkrechten), die
Ferngerade ist Tangente in V. Tangente in (D,0) ist x_{AD}, Sekanten sind die
x_{ABC}, Passanten die Kreise mit Nullstelle nur A. Benutzt wird nur, was in
jeder projektiven Ebene ungerader Ordnung mit Oval gilt (Qvist: jeder Punkt
außerhalb von O liegt auf 0 oder 2 Tangenten); **keine Klassifikation, kein
Satz von Segre, kein Bisi–Rinaldi** (diese gelten nur in miquelschen
Ebenen und würden die Kalibrierung bei 9 sinnlos machen).

* **D1.** Zwei Tangenten x_{AD}, x_{AE} schneiden sich in genau einem
  affinen Punkt (das ist „genau einmal“ aus T4_SAT_OPUS 3.1).
* **D2.** Jede Sekante x_{ABC} ist zu genau einer Tangente x_{AD} parallel
  (keine Übereinstimmung außer in A), D ∉ {B,C}; für festes D bilden die
  Paare {B,C} der zu x_{AD} parallelen Sekanten ein perfektes Matching von
  K ∖ {A, D}. *Beweis.* Die q nichtsenkrechten Parallelklassen enthalten je
  genau eine Tangente, da die q Tangenten paarweise nicht parallel sind (D1).
  Eine Klasse zerlegt die affinen Punkte; den Ovalpunkt (D,0) deckt ihre
  Tangente, jeden anderen affinen Ovalpunkt genau eine Sekante der Klasse
  (Passanten treffen O nicht). □
* **D3.** Zwei Sekanten durch A mit disjunkten Nullstellenpaaren stimmen
  außerhalb von A genau einmal überein, wenn sie in verschiedenen Klassen
  liegen, sonst nie. *Beweis.* Nicht parallele affine Geraden schneiden sich
  in genau einem affinen Punkt; er ist kein Ovalpunkt, da die Nullstellen
  disjunkt sind. □
* **D4 (Modell `two`).** Für A ∈ U und die Senkrechten P, Q ist jede
  nichtsenkrechte Gerade durch ihre Werte (X, Y) auf P und Q bestimmt; die
  Klasse L_A(X, Y) ist ein lateinisches Quadrat der Ordnung q, Tangente
  x_{AD} liegt in Klasse D, Sekanten wie in D2. *Beweis.* Zwei Geraden einer
  Klasse sind disjunkt, haben also verschiedene X und Y; jede Klasse hat q
  Geraden. □

Kodierung: `encode2.py --dp 1` (Variablen π(A,BC) = Klasse, volle
Gleichheitsbits). **Messung:** keine Beschleunigung (Teil 2); D1–D4 bleiben
im Code, werden in den Hauptläufen nicht benutzt.

### 3.2 Restgraphgrößen (L1): gültig, ohne Wirkung

**L1.** Für jede Seite und Farbe X gilt |D_X| ∈ {0} ∪ {3, …, q} und
|D_X| ≡ C(q,2) (mod 3); bei q = 9 also {0, 3, 6, 9}. *Beweis.* Die Tripel der
Farbe X zerlegen die Kanten außerhalb von D_X kantendisjunkt in Dreiecke,
und D_X ist 2-regulär auf seinem Träger (Grade 0 oder 2). □ Kodierung
`--leave 1` (Zähler mit Äquivalenzen). Messung: keine Wirkung.

### 3.3 Rand und Randzerlegung (R1–R3): entscheidend

**Satz R1 (Rand).** Für Spalten P ≠ Q setze U = K ∖ {P,Q} (q−1 Punkte),
r(A,B) = w_{QAB}(P) und m(A) = w_{QA}(P) für A ≠ B in U. Dann ist r eine
eigentliche Kantenfärbung von K_U mit q−1 Farben, m(A) ist die einzige an A
fehlende Farbe, und jede Farbe fehlt an genau 0 oder 2 Punkten; jede
Farbklasse hat also (q−1)/2 oder (q−3)/2 Kanten.
*Beweis.* Die q−1 Wörter über {Q,A}, die P nicht enthalten (w_{QA} und
w_{QAz}, z ∈ U ∖ {A}), stimmen schon in Q und A überein, haben bei P also
paarweise verschiedene Werte, d. h. jeden Wert genau einmal. Das sind die
Farben der Kanten AB und m(A). Die Zahl der A mit m(A) = X ist der Restgrad
d_X(Q) an Spalte P, also 0 oder 2 (T4_SAT_OPUS 3.1). □

Im Modell `two` ist der Rand von Seite P genau die Färbung c_P auf den
Objekten durch den anderen Anker ∗.

**Satz R2 (Klassifikation, Rechnung).** Normiert man die Farben durch
r(0,B) = B−1, gibt es bei q = 9 genau 6 793 920 normierte Ränder; sie
zerfallen unter S_8 (Punkte) × S_8 (Farben) in **232 Bahnen**
(q = 7: 360 bzw. 4; q = 5: 3 bzw. 1; q = 3: 1 bzw. 1).
`rim.c` zählt kantenweise und bildet die Bahnen über alle 8! Umbenennungen;
`check_rims.py` zählt unabhängig farbweise (Matchings) und rechnet jede Bahn
in Python nach: Bahnen paarweise disjunkt, Größen wie von `rim.c`
angegeben, Vereinigung = alle normierten Ränder.

**Satz R3 (Wahl des Ankerpaars).** Sei n4(P,Q) die Zahl der zweifarbigen
4-Kreise A–B–C–D–A des Randes an (P,Q) (r(AB) = r(CD), r(BC) = r(DA)).
Jede Lösung des Skeletts hat ein Bild unter der Symmetriegruppe
(Spaltenpermutationen × Symbolpermutationen je Spalte), für das gilt:
(a) (P,Q) = (q, q−1) hat unter allen 90 geordneten Paaren minimales n4,
(b) der Rand an (q, q−1) ist einer der 232 Vertreter (mit derselben
Normierung), (c) S1 gilt an jeder Spalte x ≠ q.
*Beweis.* n4(P,Q) hängt nur von Gleichheiten der Werte in Spalte P ab, ist
also invariant unter Symbolpermutationen und wandert unter Spalten-
permutationen mit. Wähle (P,Q) mit minimalem n4 und bilde P ↦ q, Q ↦ q−1
ab. Die Bahn des Randes enthält einen Vertreter; die nötige Punkt-
permutation von U ist eine Spaltenpermutation, die q und q−1 festhält, die
Farbpermutation eine Symbolpermutation der Spalte q. Danach benennt man in
jeder Spalte x ≠ q die Symbole nach S1 um; das ändert weder Spalte q noch
irgendein n4. □
Kodierung (`rimcases.py skel 9 … --n4 min`): Randwerte als Einheiten, S1 an
x ≠ q, und für jedes andere geordnete Paar „mindestens n4(Vertreter)“
4-Kreis-Indikatoren (Indikator ⇒ beide Gleichheiten ⇒ gleiche Werte; Zähler
nur in der nötigen Richtung).

**Bemerkung (n4 = 0).** Für die 5 Bahnen mit n4 = 0 (Bahnen 227–231) sind
die Schranken aus R3 leer; diese Fälle bestehen nur aus Rand und S1. Sie
laufen trotzdem durch (Teil 5). Zwei Verfeinerungen habe ich gemessen und
nicht verwendet (Code bleibt als Option): (i) lexikographischer Schlüssel
(n4(P,Q), n4(Q,P)), Teilfall t = n4(Q,P) (`rimcases.py --rev t`): Bahn 231
mit t = 2 bzw. 5 UNSAT nach 0,94 bzw. 1,02 Mio. Konflikten, t = 0, 1, 10
nach 2,8 / 1,5 / 1,4 Mio. offen, also teurer als der ungeteilte Fall;
(ii) Anker = Paar mit *maximalem* n4 plus „ein Paar hat n4 = 0“: billig
für kleine Schranken (b = 0, 1, 3, 6: 10 k, 123 k, 202 k, 438 k Konflikte),
teuer für große (b = 11, 24: > 1,3 Mio. nach 400 s).

**Vollständigkeit der Zerlegung.** Aus R3 und R2: Jede Lösung des
Skeletts bei q = 9 hat ein Bild, das (nach Ergänzung der Hilfsvariablen)
mindestens eine der 232 Fall-CNF erfüllt. Sind alle UNSAT, hat das nackte
Skelett (`encode.py skel 9 --sym 0`, Standardoptionen) keine Lösung. Die
alten Fall-CNF `skel9_s4_c0, c1, c2` enthalten dessen Klauseln wörtlich
(gleiche Variablennummern) plus Symmetrie- und Fallklauseln; also sind auch
sie unerfüllbar. Die Teilmengenbeziehung prüft `subset.py` (Rechnung, Teil 4).

## Teil 4 · Kontrollen (Rechnung)

Alle Ausgaben in [`output.txt`](../../scripts/fernziel/t4_cubes/output.txt)
(`run_all.sh rims`, `controls`, `neg`). Belegart: Rechnung.

* **Randklassifikation (R2).** `rim.c` für N = 2, 4, 6, 8: 1, 3, 360,
  6 793 920 normierte Ränder in 1, 1, 4, 232 Bahnen. `check_rims.py` zählt
  unabhängig (farbweise mit Matchings statt kantenweise) dieselben Zahlen,
  erzeugt jede Bahn neu aus ihrem Vertreter (alle N! Umbenennungen) und
  prüft: Größen wie angegeben, paarweise disjunkt, Vereinigung = alle
  normierten Ränder („COVER OK“ für alle vier N). SHA-256 von
  `rims8.txt`: `dd68c0e5…c673` (voll in `output.txt`; die Datei liegt in
  `results/q9/`).
* **D1–D4 (Satz 3.1)** auf der abgeleiteten Ebene der Kegelschnitt-Laguerre-
  Ebene über GF(q), q = 3, 5, 7, 9, 11: PASS. Echtes Objekt q = 3 als Einheiten
  in `skel`/`two` mit `--dp 1`: SAT; freie Läufe q = 3 mit `--dp 1`,
  Symmetriestufen 0–4: SAT, Lösung jeweils dekodiert und geprüft.
* **R1** am echten Objekt q = 3 an allen 12 geordneten Paaren: PASS.
* **R3, positive Kontrolle q = 3:** freier Randfall mit `--n4 min`: SAT,
  Lösung geprüft. Bei q = 5, 7 gibt es keine Lösung; dort zeigen die
  Kontrollen nur, dass UNSAT erhalten bleibt (q = 5: 1 Bahn, q = 7: 4
  Bahnen, `skel` mit und ohne R3, `two`).
* **n4-Zähler (`n4ctl.py`, q = 9):** Rand an einem Paar fest auf Vertreter
  i, Schranke b an allen Paaren, sonst nur „genau ein Wert“: SAT für
  b = n4(i), UNSAT für b = n4(i)+1, für die Bahnen 0, 8, 47, 85, 162, 231
  (n4 = 11, 24, 5, 4, 1, 0): alle PASS. Damit zählt die Kodierung genau.
* **Teilmengen (`subset.py`):** die Klauseln von `encode.py skel 9 --sym 0`
  stehen wörtlich in `skel9_s4_c0, c1, c2` und im Randfall 0: OK.
* **Negativkontrollen (zertifiziert, `neg`):** `encode2.py` mit `--dp 1`
  bzw. `--leave 1` bei q = 5, 7, alle alten Fälle beider Modelle: UNSAT,
  `cake_lsr` VERIFIED; Randfälle q = 5, 7 (`skel` mit R3, `two`): UNSAT,
  VERIFIED; kissat-Kette (kissat → drat-trim → cake_lsr) an den 4
  Randfällen q = 7: drat-trim VERIFIED, cake_lsr VERIFIED UNSAT.
* **Vollständigkeitsläufe der Würfel (`cnc.sh`):** bei q = 7 (1 Würfel) und
  Fall 47 bei q = 9 (128 Würfel): „Fall ∧ ¬Würfel₁ ∧ … ∧ ¬Würfel₁₂₈“ UNSAT,
  VERIFIED (25 s). Die Würfel selbst wurden bei Fall 47 nicht fertig
  gerechnet (Teil 2); der Fall ist mit kissat entschieden.
* **Nicht gemacht:** die Positivkontrolle über HL(q) aus Nachtrag 189 (kam
  während dieses Auftrags auf `main`). Die einzige Positivkontrolle bleibt
  q = 3.

## Teil 5 · Läufe q = 9

Je Fall der entscheidende Lauf: [`results/q9/summary.txt`](../../scripts/fernziel/t4_cubes/results/q9/summary.txt);
alle Läufe mit CNF- und Beweis-Hash: [`results/q9/certificates.txt`](../../scripts/fernziel/t4_cubes/results/q9/certificates.txt);
Statuszeilen, Prüferausgaben und Löserprotokolle (gzip) im selben Ordner.
Fall-CNF: `rimcases.py skel 9 rims8.txt i … --n4 min` (deterministisch, SHA-256 in `*.cnfsha`).

| Gruppe | Fälle | Konflikte | CPU | Belegart |
|---|---:|---|---:|---|
| CaDiCaL + LRAT live in `cake_lsr` | 148 | Median 0,27 Mio., max. 8,95 Mio. (Bahn 228) | 7,9 h | Rechnung, LRAT geprüft |
| davon n4 = 0 (Bahnen 227–231) | 5 | 1,2–8,9 Mio. | 2,6 h | dto. |
| kissat → DRAT → `drat-trim` → LRAT → `cake_lsr` | 64 | Median 0,90 Mio., max. 2,63 Mio. (Bahn 168) | kissat 4,7 h, drat-trim 20,3 h | Rechnung, DRAT und LRAT geprüft |
| nicht gerechnet | 20 (Bahnen 188–207) | — | — | Budget erschöpft |

Die 64 kissat-Fälle: 47, 73, 79, 85, 95, 96, 104, 111, 113, 117, 120–122,
127, 139, 143, 145, 147, 148, 150, 152–166, 168–175, 179–187, 208–211,
215, 220–226. Davor ist CaDiCaL auf 27 von ihnen mit Frist gelaufen und
offen geblieben (25 in den Statuszeilen, 8,3 h; 73 und 79 unter `aborted/`);
die übrigen 37 (alle n4 ≤ 4) gingen gleich an kissat. Nach n4: kissat-Fälle haben n4 ≤ 6
(n4 = 1, 2, 3, 4, 5, 6: 8, 10, 16, 20, 7, 3); alle Fälle mit n4 ≥ 7
entschied CaDiCaL. Kleines n4 heißt schwache Schranken aus R3 (Teil 2).

**Abgebrochen oder verworfen** ([`results/q9/aborted/`](../../scripts/fernziel/t4_cubes/results/q9/aborted/)):
CaDiCaL 4 h ohne Ergebnis auf 47 (12,1 Mio.), 73 (11,1 Mio.), 79
(10,7 Mio.) (später kissat); 82 nach 0,30 Mio. abgebrochen (Neustart, dann
UNSAT); Würfelläufe 47, 85, 95 (Teil 2); ein kissat-Lauf auf 152 verworfen:
zwei Läufe schrieben dieselbe Beweisdatei (Bedienfehler beim Umstellen der
Läufer), Prüfung `none`, Fall neu gerechnet.

**Budget (Thread-h).** Gesamt 58,1 h = CPU-Zeit aller Prozesse im Container
seit Start (`/proc/stat`, user + nice + system + irq + softirq), also
einschließlich der mitlaufenden Prüfer, der Kontrollen, der Klassifikation
(`check_rims.py` N = 8: 2,1 h in der ersten Fassung ohne Schnitt) und der
Messungen aus Teil 2. Davon aus den Statuszeilen: CaDiCaL entschieden 7,9 h,
CaDiCaL ohne Ergebnis (später kissat) 8,3 h, abgebrochene Läufe 6,1 h,
Würfel 0,3 h, kissat 4,7 h, `drat-trim` 20,3 h (Wandzeit, Last ≤ 4). Die
Abbruchregel (20 Thread-h ohne Fortschritt bei den harten Fällen) griff
nicht: der erste Randfall mit R3 (Bahn 0) war 1 h 8 min nach Containerstart
geprüft UNSAT (≤ 4,5 Thread-h). Einzelläufe ≤ 4 h.

**Fortsetzung (20 Fälle, geschätzt ≈ 9 Thread-h):**

```sh
cd scripts/fernziel/t4_cubes
PAR=3 HEAP=3072 OUT=out RIMS=results ./run_all.sh kis 9 14400 $(seq 188 207)
./collect.sh out results/q9 && python3 summary.py results/q9 232   # Ziel: ALL 232 RIM CASES VERIFIED UNSAT
```

## Teil 6 · Modell `two` und q = 11

**Modell `two` bei q = 9 (Fälle 0, 3, 6): nicht entschieden.** Im Modell
`two` ist der Rand von Seite P die Färbung c_P der Blöcke durch ∗ (Satz R1).
Die Randzerlegung lässt sich übertragen (`rimcases.py two`), aber die
Symmetrie, die R3 ausnutzt, fehlt: `two` kennt nur die zwei Spalten P, Q,
als Anker kommen nur (P,∗) und (Q,∗) in Frage statt 90 geordneter Paare, die
Schranken „n4 ≥ b an allen anderen Paaren“ entfallen. Messung (ein Thread):
Randfall 0 von `two` 9 nach 1,15 Mio. Konflikten (120 s) offen, mit
D1–D4 und L1 nach 1,70 Mio. (400 s) offen; Randfall 0 von `skel` 9 mit R3:
0,26 Mio. Hochgerechnet liegen 232 `two`-Randfälle bei mehreren hundert
Millionen Konflikten, außerhalb des Budgets. Für die Existenzfrage bei q = 9
sind sie nicht nötig, sobald alle 232 Skelett-Randfälle UNSAT sind (Teil 1). Die drei
alten `two`-Fall-CNF bleiben als CNF offen; ihre `lrat_sha256` aus #644
bleiben `n/a`, weil sie zu abgebrochenen Läufen gehören (ein Hash des
abgebrochenen Stroms belegt nichts, T4_SAT_OPUS Teil 5).

**q = 11: nicht gerechnet, Abschätzung (Rechnung).** Die Randzerlegung
skaliert nicht. Normierte Ränder für N = 10 (Knuth-Schätzer `knuth.c`,
5·10⁶ Proben, fester Startwert): 7,26·10¹³ ± 0,04·10¹³ (Kontrolle bei
N = 8: Schätzung 6,798·10⁶, exakt 6 793 920). Die Punktgruppe S_10 hat
10! = 3,6·10⁶ Elemente, also gibt es mindestens 2,0·10⁷ Bahnen und ebenso
viele Fall-CNF. Ein Probefall bei q = 11 (zufälliger normierter Rand mit n4 = 7, R3,
1,2 Mio. Variablen, 7,0 Mio. Klauseln) blieb mit CaDiCaL nach 2,78 Mio.
Konflikten (30 min) offen. Selbst bei 100 s je Fall wären das über 60
CPU-Jahre. Die neuen Bedingungen D1–D4 und L1 wirken
schon bei q = 9 nicht (Teil 2). Deshalb habe ich die nicht gestarteten
`q = 11`-Fälle (`two` 2, 5, 8; `skel` 0–3) und die beiden mit erschöpftem
Budget (`two` 0, 11; `skel` 4) nicht neu gestartet: Mit der alten Kodierung blieb
schon q = 9 nach 4 h je Fall offen, ein Ergebnis bei q = 11 war nicht zu
erwarten. Abweichung vom Auftrag, Punkt 4.

## Teil 7 · Reproduktion

```sh
cd scripts/fernziel/t4_cubes
sha256sum -c SHA256SUMS
./run_all.sh tools                    # Werkzeuge wie t4_sat (gepinnte Commits)
./run_all.sh rims                     # rim.c, check_rims.py (N = 2, 4, 6, 8), knuth.c; ~10 min
./run_all.sh controls                 # controls2.py, rimctl.py, subset.py, n4ctl.py; ~5 min
./run_all.sh neg                      # q = 5, 7 zertifiziert, auch kissat-Kette; ~5 min
KISSAT=1 PAR=3 HEAP=2560 LIMIT=1048576 ./run_all.sh skel 9 0 231 600   # 232 Randfälle
./collect.sh out results/q9           # Status, Hashes, certificates.txt
python3 summary.py results/q9 232     # je Fall der entscheidende Lauf
```

`KISSAT=1`: Ein Fall, den CaDiCaL in der Frist (hier 600 s) nicht schafft,
geht an `solve_kissat.sh` (Frist 4 h). Im Feldzug wechselte die
CaDiCaL-Frist (4 h für 0–81 und 227–231, danach 20, 10 und 5 min); ab
Bahn 152 gingen die Fälle mit n4 ≤ 4 gleich an kissat (`run_all.sh kis`).
Das ändert nur, welcher Löser einen Fall entscheidet; welcher Lauf es je
Fall war, steht in `results/q9/summary.txt`.

`LIMIT=1048576`: komprimierte Beweise über 1 MiB werden nicht behalten
(sonst Gigabytes); die SHA-256 des LRAT-Stroms steht in jeder Statuszeile,
CaDiCaL ist deterministisch, ein Beweis lässt sich mit demselben Befehl neu
erzeugen und gegen den Hash prüfen. Live-Prüfung durch `cake_lsr` bei jedem
Lauf. CaDiCaL-Läufe: LRAT live in `cake_lsr`. kissat-Läufe
(`solve_kissat.sh`): DRAT → `drat-trim` (rückwärts, schreibt den Kern als
LRAT) → `cake_lsr`; beide Beweisdateien werden danach gelöscht, ihre
SHA-256 stehen in der Statuszeile (`drat_sha256`, `lrat_sha256`), kissat
ist deterministisch.

Hardware: Intel Xeon @ 2,10 GHz, 4 Kerne, 16 GB (Cloud-Container), je Lauf
ein Thread. Python 3, GCC.
