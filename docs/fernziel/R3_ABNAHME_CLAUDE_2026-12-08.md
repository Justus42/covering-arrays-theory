# Abnahme R3-KLASSE, RS-RATIONAL, R3-UNENTBEHRLICH (`docs/fernziel/R3_ABNAHME_CLAUDE_2026-12-08.md`)

- **Datum:** 08.12.2026. Abnehmer: Claude (Orchestrator R3/R4). Entwickler: ChatGPT. Gegenstand: [`R3_KLASSENKONSTANTE.md`](R3_KLASSENKONSTANTE.md), [`R3_RS_RATIONAL.md`](R3_RS_RATIONAL.md), [`R3_UNENTBEHRLICH.md`](R3_UNENTBEHRLICH.md) (unverändert abgelegt, dort noch „Status C“). Aufträge: `AUFTRAG_R3_KLASSENKONSTANTE.md`, `AUFTRAG_R3_RS_RATIONAL.md`, `AUFTRAG_R3_UNENTBEHRLICH.md`.
- **Verfahren:** jeden Beweisschritt gelesen und nachvollzogen; dazu Lauf `ABNAHME-R3-1208` ([`r3r4_abnahme_1208.py`](../../scripts/fernziel/ideen/r3r4_abnahme_1208.py), Ausgabe [`ideen/r3r4_abnahme_1208.txt`](ideen/r3r4_abnahme_1208.txt)). Keine Lean-Prüfung; „B“ heißt bewiesen und gegengelesen, nicht formalisiert.

## 0. Urteil

| Lieferung | Urteil | Belegart nach Abnahme |
|---|---|---|
| R3-KLASSE: K1a, K1b, V1, K2–K5 | angenommen | **B** |
| RS-RATIONAL: Satz 1 (Lemmata 2–7), Aussagen 8–10 | angenommen | **B**; Abschnitt 3 (D1–D3) bleibt D |
| R3-UNENTBEHRLICH: Aussagen 1–3 | angenommen | **B** (Aussage 1: Beweis Claude, Gegenlese ChatGPT) |

Kein Fehler gefunden. Drei Einordnungen, die in den Lieferungen fehlen, stehen in §2.2 (Tabellenabgleich und Vorarbeiten), §1.2 (Reichweite) und §4.

## 1. R3-KLASSE: untere Konstante 2 (allgemein `r`)

### 1.1 Geprüft
- **K2–K4.** `Z_τ ⊆ Q²` nichtleer; `τ ∈ π_F(B_j)` gibt eine volle Gerade in Richtung `j` (Abhängigkeit bleibt beim Hinzufügen eines Vektors); zwei volle Geraden verschiedener Richtung haben `2q − 1` Punkte; `B_j` hat Stärke `t − 2`, also `|π_F(B_j)| ≥ q^{t−2}`. Summation über `τ`: `|A_T| − q^t ≥ (q−1)(|π_F(B_j)| + |π_F(B_k)|) ≥ 2(q−1)q^{t−2}`. Richtig, für jedes `T` (auch nicht injektive `T_i`) und jedes `t ≥ 2`.
- **Rechnung (Teil K).** 108 Arrays (`s ∈ {2,3,5}`, `n ≤ 6`, `r ∈ {2,3}`, je zur Hälfte gleichverteilte und entartete `T`), 1.116 geprüfte Spaltenmengen: Schlupf nie negativ, Gleichheit in 10 Fällen (alle `t = 2`); `|π_F(B_j)| ≥ q^{t−2}` immer.
- **K1a, K1b.** Identität `ε_* = (a + s·b − δ)/(1 − δ)` exakt in 11 Fällen (Teil E); `s·b ≤ a` und die Schranke `2 P(X ≥ h)/(1 − s^{−n})` nachvollzogen. K1b ersetzt die gröbere Fehlerschranke aus der Bewertung §2.1 und gilt gleichmäßig ab `t = 2`.
- **V1.** Richtig mit der Präzisierung (nichtleeres `X`; Folgerung nur bei `|A_T| < q^{t+1}`).

### 1.2 Reichweite (Zusätze der Abnahme, C)
- **Allgemeines `r`.** Dieselbe Rechnung gibt `|A_T| − q^t ≥ r(q−1)q^{t−2}`: `B_j` hat für jedes `r` Stärke `t − 2` (`2(t+r−1−m) > t+2r−1−m` genau für `m ≤ t−2`), und eine nichtleere Zelle in `Q^r` mit vollen Geraden in `a` Richtungen hat mindestens `1 + a(q−1)` Punkte (Randbemerkung der Lieferung, Induktion geprüft). Rechnung für `r = 3` in Teil K.
- **Labels.** Das Argument benutzt nur Überdeckung und volle Geraden; es gilt wörtlich für Label-Arrays (`s ≤ q − 1`, surjektive Labels), mit `q` als Alphabetgröße.
- **Was es nicht sagt:** nichts über `CAN`. Es ist eine Grenze der Bauart: Kein Rang-Array kommt unter die Konstante `r`, in keinem der drei Grenzbereiche. Die allgemeine Untergrenze für beliebige Arrays bleibt `121/120`.

## 2. RS-RATIONAL: explizites Rang-Array mit Konstante 2

### 2.1 Geprüft
- **Lemma 2** (Erzeugende Funktionen, `N_d = s^{2d+1} − s^{2d−1}`, Teleskopsumme `s^{2D+1} + 1`), **Lemma 3** (Kreuzdeterminante, Abstand `≥ n − d − d'`), **Lemma 4** (beide Inklusionen), **Korollar 5**, **Lemma 6** (`2k − 1` Gleichungen, `2k` Unbekannte), **Lemma 7** (`C(n, e+2) ≥ C(n, e)`, also `F ≤ q^n/s²` und Überschuss `≤ (2 + 3/s + 1/s²) q^{t−1}`; `c = 4` reicht, Randfall `s = 4` richtig), **§1.1** (Rangdefinition), **§1.8** (`S = S_min`, Kerndimension `k − d − j`): nachvollzogen, richtig.
- **Rechnung (Teil R), zusätzlich zu den sechs Zellen vom Vormittag:** sieben Zellen mit `F_4`, `F_8`, `F_9` und mit dem Punkt Unendlich, darunter die vorhergesagten `(3,5,10)`: 1180 und `(5,7,10)`: 122050. `|A|` = Formel und Stärke `t` in allen sieben.
- **Zusammen mit K4:** Bei `k = 2` (`t = 3`) gilt Gleichheit `|A| − q³ = 2(q−1)q`. Für jede Primzahlpotenz `s ≥ 4` ist damit das Minimum der Rang-Klasse bei `t = 3`, `n = 5` **exakt** `q³ + 2q² − 2q`. Für ungerade `t ≤ q − 2` liegt es zwischen `2(q−1)q^{t−2}` und `(2 + 4/q) q^{t−1}` über `q^t`.

### 2.2 Einordnung (fehlt in der Lieferung)
- **Tabellenabgleich** (`ca-tools @ ef9c21c`, Teil T): In 8 von 10 vergleichbaren Zellen mit ungeradem `t` liegt RS-RATIONAL **über** der Tabelle (z. B. `(3,5,6)`: 276 gegen 240; `(5,7,10)`: 122.050 gegen 120.000). Darunter liegt es in `(5,7,20)`: 3.540.100 gegen 3.542.088 (−1.988) und `(5,7,24)`: 8.662.008 gegen 8.665.676 (−3.668); beide Tabellenwerte stammen aus der Familie „Augment OA“. Das sind 0,06 % und 0,04 %.
- **Die Konstante 2 ist in diesem Bereich nicht neu als `CAN`-Schranke:** Die Tabelle enthält für `t = 5`, `k = 7` mehrere Zellen mit Überschuss genau `2q^{t−1}` (Ji–Li–Yin; Syndrom-Konstruktionen) und für `t = 3`, `k = 5` Überschuss `q²/2` (Li–Ji–Yin). „Augment OA“ liefert `2 + O(1/q)` wie RS-RATIONAL. Der Wert von Satz 1 liegt in der Kugelstruktur und in der Schärfe der Klassengrenze, nicht in einer besseren Ordnung. Vor jeder Formulierung nach außen: Abgleich mit Augment OA, Ji–Li–Yin und Colbourn–Kéri–Rivas Soriano–Schlage-Puchta.
- **Gerades `t` (D1).** Die Kandidatenformel `F_even` und Stärke `t` sind in sechs Zellen bestätigt (`s = 3, 4, 5, 7, 8, 9`; Teil R); bei `t = 2` wieder Gleichheit mit K4. Ein Beweis fehlt. Unter dem Kandidaten lägen drei weitere Zellen unter der Tabelle: `(6,8,18)` −2.039, `(6,8,20)` −3.815, `(6,8,24)` −8.375.
- **D2, D3** (elliptische Kurven vermutlich Konstante 3; festes `q` braucht andere Objekte): Einschätzungen, plausibel, nicht geprüft.

### 2.2a Nachtrag: Literaturabgleich Gemini (Deep Research, 08.12.) – abgeglichen

Bericht: [`GEMINI_RS_VORARBEITEN_2026-12-08.pdf`](GEMINI_RS_VORARBEITEN_2026-12-08.pdf), unverändert. Prüfrechnung: [`r3r4_gemini_rs_abgleich.py`](../../scripts/fernziel/ideen/r3r4_gemini_rs_abgleich.py), Ausgabe [`ideen/r3r4_gemini_rs_abgleich.txt`](ideen/r3r4_gemini_rs_abgleich.txt) (1 s).

- **Nicht gefunden** (Lesestand je Quelle markiert, mehrere Volltexte hinter Paywall): die Wortmenge über `P¹(F_s)` aus Polynompaaren, ihre Kugelzerlegung, die Summenformel `F` (S1) und die Klassen-Untergrenze K4 (S2).
- **Wichtigster Fund, von mir nachgerechnet:** Schon das gierige Augmentieren nach CKRS 2010, Gl. (5), angewandt auf Bush-OA(`s^t`; `t`, `t+2`, `s`), gibt die Konstante 2. Gebaut und auf Stärke geprüft für `s = 3, 5, 7`, alle `2 ≤ t ≤ s − 1` (9 Zellen): `N_greedy = ⌊q^n/s²⌋`. Der Überschuss ist `q(2q−1)/(q−1)² · q^{t−1}`, also `2 + 3/q + O(1/q²)`. RS liegt in allen 9 Zellen darunter, und nach Lemma 7 (`F ≤ q^n/s²`) gilt das immer. Bei `s = 7`: 2,23 bis 2,38 gegen 2,45 (Einheit `q^{t−1}`). **Folge:** Als `CAN`-Schranke ist die Konstante 2 in Bereich (I) trivial bekannt. RS verbessert nur das Glied zweiter Ordnung. Neu bleiben Bauart, Kugelstruktur und die scharfe Klassengrenze (mit K4).
- **Allgemeine Arrays sind in (I) besser als die Klasse.** Li–Ji–Yin 2009 erreichen `V³ + V²/2` (`t = 3`, `V ≡ 2 mod 4`) und `V⁴ + (5/8)V³` (`t = 4`, `V = 2p`). Ji–Li–Yin 2012 erreichen bei `(5,7,18)` den Überschuss `(5/8)·18⁴`. Die Tabelle hat bei `(4,6,14)` den Überschuss `14³` (Konstante 1). Für zusammengesetzte `q` mit großen Primzahlpotenzfaktoren gibt es OA mit Überschuss 0. Alle Umformungen sind nachgerechnet. K4 ist also eine reine Klassenaussage: Eine allgemeine Untergrenze `Ω(q^{t−1})` gibt es für `t < q` nicht. Für R3 (`t ≥ q`) folgt nichts, denn diese Bauten haben feste kleine `t`.
- **Tabellenzahlen** stimmen mit Teil T überein: `(5,7,20)` −1.988, `(6,8,18)` −2.039. Die Syndrom-Arrays (Özbudak–Potapov) haben exakt `v^t + 2v^{t−1}` und liegen bei `(4,6,20)` und `(5,7,14)` unter RS.
- **Pflicht vor jeder Formulierung nach außen** (zusätzlich zur Liste in §2.2):
  - Zitieren: CKRS Gl. (5) mit Bush als Vergleichsbau. Den Eindeutigkeitsschritt (Kreuzdeterminante, Lemma 3) als Berlekamp–Welch für rationale Funktionen mit Polen einordnen (Kaltofen–Yang 2015; Guerrini–Lairedj–Lebreton–Zappatore 2022).
  - Im Volltext lesen: Dür 1991a (Cauchy-Codes, Apolarität auf `P¹`, nächstverwandt), Colbourn 2014a, Thm. 2.2 (Quelle von „Augment OA“), Cohen–Honkala–Litsyn–Lobstein Kap. 19.
- Kein Fehler im Bericht gefunden. Der Hinweis „nur ungerade `t`“ geht auf den Auftrag zurück; RS-GERADE (§2.3) war Gemini nicht bekannt.

### 2.3 Nachtrag: gerade Stärke ([`R3_RS_GERADE.md`](R3_RS_GERADE.md), Lieferung ChatGPT 08.12.) – angenommen, B

Geprüft: Rangmatrix mit `n + 1` Zeilen und Kerncodedimension `t + 1`; Vertreterwechsel als Symbolpermutation; Zählung der reduzierten Paare (`N_0 = 1`, `N_1 = s²`, `N_m = s^{2m} − s^{2m−2}`, erzeugende Funktion `(1 − s²z²)/(1 − s²z)`; `N_1` zusätzlich direkt nachgezählt); Kreuzdeterminante vom Grad `m + m' − 1`, auch gegen das Zentrum `[0:1]`; beide Inklusionen; Größenformel mit dem Sonderterm `C(n,k) s^k`; Stärke; `F ≤ q^n/s²` durch dieselbe Binomialpaarung, mittlerer Index nur einmal; Randfälle `s = 3, 4` (nur `k = 1`). Kein Fehler. Die Formel war bereits in sechs Zellen exakt bestätigt (§2.2).

Damit gilt für jede Primzahlpotenz `s = q − 1` und **jede** Stärke `2 ≤ t ≤ q − 2`: `2(q−1) q^{t−2} ≤ min_T |A_T| − q^t ≤ (2 + 4/q) q^{t−1}`, mit Gleichheit links bei `t = 2` und `t = 3`. Die Bemerkung der Lieferung zu `t = 1` (K4 gilt dort nicht; Wiederholungscode) ist richtig; K4 ist für `t ≥ 2` formuliert. Die drei Tabellenzellen mit `t = 6` aus §2.2 beruhen jetzt auf einem bewiesenen Satz; die Entscheidung dazu bleibt zurückgestellt.

## 3. R3-UNENTBEHRLICH: Ausdünnung zufälliger Rang-Arrays

- **Aussage 1** (Kriterium): Die Gegenlese von ChatGPT bestätigt die Schritte 1–4 aus der Bewertung §2.2 mit einer Präzisierung zu Schritt 1 (Existenzbeschreibung, keine Bijektion). Damit B.
- **Aussage 2** (`E[E(T)] = A + B` exakt, `= (1 + o_r(1)) q^{t−r−2}` für `t ≥ q`): (2.1), (2.2) und die Abschätzungen (2.5)–(2.8) nachvollzogen. **Rechnung (Teil U1):** Formel gegen Mittel der direkten Zählung (Definition, nicht Kriterium) über 3.120 zufällige `T` in den fünf verlangten Zellen; alle zehn Vergleiche innerhalb von 1,5 Standardfehlern (z. B. `(2,5,2)`: `A` 8,358 gegen 7,98 ± 0,26; `B` 46,565 gegen 46,77 ± 1,07). Keine Zeile mit Kerndimension `≥ 2` war unentbehrlich.
- **Aussage 3** (`E[M(T)] = (1 + o(1)) q^{t−r−2}` für `q ≤ t = o(q³)`): Lemma 3.1 (Rado für Unterräume), Lemma 3.2, die drei Fälle für `δ`, der Zwischenwertschluss im Hamming-Graphen und (3.7)–(3.9) nachvollzogen. **Rechnung (Teil U2):** Die Rangbedingungen für leere Fasern stimmen in 24.210 Fasern aus 28 Arrays (auch entartete `T`) mit der direkten Zählung überein, 0 Abweichungen. Die Asymptotik selbst ist an kleinen Fällen nicht prüfbar.
- **Grenzen, die in jede Formulierung gehören:** Zufallsmodell (gleichverteilte `T`), Erwartungswerte (keine Aussage mit hoher Wahrscheinlichkeit), nur Streichen von Zeilen, `q = s + 1` ohne Labels. Für RS-RATIONAL gilt der Satz nicht; dort sind bei `k = 2` genau `q` Zeilen entbehrlich.

## 4. Stand der Rang-Klasse nach dieser Abnahme (`r = 2`, `q = s + 1`)

Überschuss `|A_T| − q^t` in Einheiten `q^{t−1}`, führende Ordnung:

| Bereich | untere Grenze (jedes `T`) | beste obere Grenze | Lücke |
|---|---|---|---|
| (I) `t ≤ q − 2`, `t` ungerade | 2 (K4, B) | 2 (RS-RATIONAL, B) | geschlossen; `t = 3` exakt |
| (I) `t ≤ q − 2`, `t` gerade | 2 | 2 (RS-GERADE, B, §2.3) | geschlossen; `t = 2` exakt |
| (II) `t ≥ q`, `q → ∞` | 2 | 3 (Mittelung, A) | offen |
| (III) `q` fest, `t → ∞` | `2 − 2/q` | `3 + O(1/q)` | offen |
| zufälliges `T`, nur Streichen | – | 3 bleibt (Ausdünnung `q^{t−4}`, B) | – |

Für beliebige Covering Arrays in R3 unverändert: zwischen `121/120` und 3. Die Bauart kann die untere Schranke also nicht erreichen; unter 2 führt nur ein Bau außerhalb der Klasse (z. B. P3, polychromatische Färbungen).

## 5. Offene Entscheidungen (Justus)

1. **Lean für K4** (`Δ ≥ r(q−1)q^{t−2}`, Erweiterung von open-conjecture-targets #65): kleiner Formalisierungsauftrag. Empfehlung: ja; das Ergebnis ersetzt Theorem C im Manuskript.
2. **D1 beweisen** (gerades `t`): kleiner Auftrag an ChatGPT. Empfehlung: ja; die Formel ist gerechnet, der Beweis sollte dem ungeraden Fall folgen.
3. **Tabellenzellen** `(5,7,20)` und `(5,7,24)` bauen und dual verifizieren (3,5 und 8,7 Mio. Zeilen); die drei Zellen mit `t = 6` (38 bis 208 Mio. Zeilen) erst nach D1. Pro: unabhängige Vollprüfung des Satzes, Tabelleneintrag. Kontra: Gewinn 0,05 %, Aufwand für Lauf und Meldung. Empfehlung: zurückstellen, bis P3 und D1 vorliegen; Meldung nach außen in jedem Fall erst nach Freigabe.
4. **Vorarbeiten** zu RS-RATIONAL und K4 (Augment OA, Ji–Li–Yin, CKRS; rationale Funktionen und Kugelzerlegungen in der Codierungstheorie): eigener Literaturauftrag vor F5. Empfehlung: zusammen mit der Auswertung von P4.
5. **Bereiche (II), (III):** kein neuer Theorieauftrag, bis Teil B des Rechenauftrags und P3 vorliegen.

**Entscheidung Justus (08.12.2026):** Nr. 1 zurückgestellt (Lean erst mit dem Zuschnitt von F5; die Aussage ist scharf und veraltet nicht, aber ihre Fassung (allgemeines `r`, Labels, starke Form) steht noch nicht fest, und für die laufende Forschung bringt die Formalisierung nichts). Nr. 2 ja: [`AUFTRAG_R3_RS_GERADE.md`](auftraege/AUFTRAG_R3_RS_GERADE.md). Nr. 3 zurückgestellt. Nr. 4 ja: [`AUFTRAG_GEMINI_RS_VORARBEITEN.md`](auftraege/AUFTRAG_GEMINI_RS_VORARBEITEN.md); Gemini-Bericht P4 abgeglichen in [`GEMINI_R3R4_LITERATUR_ABGLEICH_CLAUDE.md`](GEMINI_R3R4_LITERATUR_ABGLEICH_CLAUDE.md). Nr. 5 abwarten.

## 6. Reproduktion und Laufprotokoll

| Feld | `ABNAHME-R3-1208` |
|---|---|
| Datum / Phase | 08.12.2026, Fernziel R3/R4, Abnahme |
| Ziel | Prüfrechnung zu drei Lieferungen; keine Zielzelle (Rang-Arrays `q ≤ 10`, `n ≤ 7`) |
| Modus | vollständige Aufzählung, exakte Arithmetik über `F_s` (`s ∈ {2,3,4,5,7,8,9}`); Teil U1 Monte Carlo, feste Seeds |
| Hardware, Laufzeit | Cloud-Container, 1 Thread, 27 s |
| Durchsatz | entfällt |
| Belegart | Rechnung exakt (K, E, R, U2); Stichprobe (U1); Tabellenabgleich gegen `ca_frame.csv @ ef9c21c` (T) |

```
python3 scripts/fernziel/ideen/r3r4_abnahme_1208.py <ca-tools>/table/ca_frame.csv > docs/fernziel/ideen/r3r4_abnahme_1208.txt
```

```
HANDOVER
branch: claude/abnahme-r3-1208   commit: siehe PR
target: Abnahme R3-KLASSE, RS-RATIONAL, R3-UNENTBEHRLICH; keine Zielzelle
live_record: entfällt
run_log (letzte 3): IDEEN-R3R4-POLYCHROM | IDEEN-R3R4-RS-RATIONAL | ABNAHME-R3-1208
gate_status: sha256sum -c verifiers/SHA256SUMS 3/3; git diff main -- verifiers/ leer
files: 6 neu / 4 geaendert (FERNZIEL.md, ANSAETZE.md, STATUS.md, RUN_LOG.md) / geschuetzte Pfade: leer
deviations: Lieferungen tragen weiter die Kopfzeile "Status C" (unveraendert abgelegt, Status steht hier); Staerke der grossen
  RS-Zellen (s >= 11, k = 3) nicht gezaehlt; U1 ist eine Stichprobe, keine vollstaendige Aufzaehlung ueber T
unverified: Zusaetze §1.2 (allgemeines r, Labels: C, Beweis Claude); D1 (Formel gerechnet, kein Beweis); D2, D3 (D);
  Vorarbeiten zu RS-RATIONAL (§2.2, aus der Tabelle erschlossen, Literatur nicht gelesen)
repro: Befehl oben; Ausgabe r3r4_abnahme_1208.txt
decision_question: §5 Nr. 1–5. Tabellenzellen: Formel F(s,k); Vorhersage (5,7,20) 3.540.100, (5,7,24) 8.662.008; Tabelle 3.542.088, 8.665.676.
```
