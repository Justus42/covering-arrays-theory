# Kleinster offener Fall der nichtlinearen MDS-Vermutung: `(11, 9⁴, 8)_9`

20.12.2026 · Opus · Branch `claude/mds-4-11-9` · Code: [`scripts/fernziel/mds_4_11_9/`](../../scripts/fernziel/mds_4_11_9/) (mit `SHA256SUMS`, `output.txt`)

## Ergebnis in Kürze

| Stufe | Aussage | Belegart |
|---|---|---|
| A | Es gibt genau **11 Spezies** von 7-MOLS(9), also `(9, 9², 8)_9`-Codes: 1 desarguessche, je 3 aus Hall und dual Hall, 4 aus Hughes. Jede ist ein Teil eines 8-MOLS(9). Die GDR-Angabe (Egan–Wanless) stimmt. | B-r (unter LKT 1991, s. u.) |
| B | Es gibt bis auf Äquivalenz **genau einen** `(10, 9³, 8)_9`-Code, also ein `OA(729; 3, 10, 9)` mit Index 1. Er ist der doppelt erweiterte Reed–Solomon-Code `[10, 3, 8]_9` (Kegelschnitt in `PG(2, 9)`), also linear und damit auch additiv. | B-r |
| C | **Es gibt keinen `(11, 9⁴, 8)_9`-Code**, also kein `OA(6561; 4, 11, 9)` mit Index 1, auch nichtlinear nicht. Kein Wort aus `9¹⁰` stimmt mit jedem Wort des RS-Codes in höchstens 3 Koordinaten überein. | B-r |

Folgerungen, jeweils unmittelbar und B:
- `CAN(4, 11, 9) ≥ 6562`.
- Für `q = 9`, `t = 4` gilt: höchstens `k = 10` Spalten. Punktieren schließt jeden `(k, 9⁴, k−3)_9`-Code mit `k ≥ 11` aus.
- Fortgesetztes Verkürzen von `(t+7, 9^t, 8)_9` führt auf `(11, 9⁴, 8)_9`. Daher gibt es für `4 ≤ t ≤ 8` keinen solchen Code. Das ist genau die Bush-Grenze `k = q + t − 2` bei `d = 8`.
- Für `q = 9`, `k = 11` bleiben `t = 5, 6, 7` offen (`d = 7, 6, 5`). Sie werden hier nicht berührt.

Rechenzeit insgesamt: **69 s** für den Gesamtlauf mit allen Kontrollen (`run_all.sh`), statt der geschätzten Stunden. Das Zeitbudget (3 h) wurde bei Weitem nicht gebraucht.

**Vorbehalte.**
- Ob das Ergebnis neu ist, ist **nicht geprüft** (Belegart C). Laut GDR §4 ist der Fall offen. Eine kurze Suche (alphaXiv, 20.12.) fand nichts Gegenteiliges, ersetzt aber keine Literaturwache.
- Keine Meldung nach außen ohne Freigabe von Justus.

## 1. Methode

### 1.1 Schichtschritt

Sei `C` ein Code der Länge `k+1` mit Stärke `t` und Index 1, also `q^t` Wörter mit Mindestabstand `k − t + 2`. Seine Verkürzung an Spalte `k+1`, Symbol 0, heißt `X`. Sie ist ein Code der Länge `k` mit Stärke `t−1`, Index 1 und demselben Abstand. Jedes andere Wort von `C` stimmt auf den ersten `k` Spalten mit jedem Wort von `X` in höchstens `t−1` Koordinaten überein. Daraus folgt der Algorithmus `layer_step` in `pipeline.py`:

1. **Kandidaten** (`cand.c`): alle `w ∈ [q]^k` mit `agree(w, x) ≤ t−1` für alle `x ∈ X`. Das ist Backtracking über die Koordinaten mit einem Zähler je `X`-Wort.
2. **Vereinigung `U`** (`dlx.c`, Knuths DLX): Gesucht sind `q^t − q^{t−1}` Kandidaten, die jedes von `X` nicht getroffene `t`-Muster genau einmal treffen. Zusammen mit `X` ergibt das ein `OA(q^t; t, k, q)`.
3. **Schichten** (`dlx.c`): Zuerst alle Teilmengen von `U \ X`, die jedes `(t−1)`-Muster genau einmal treffen, also die künftigen Schichten. Dann alle Partitionen von `U \ X` in `q−1` solche Schichten.

Jeder Code `C` hat eine Verkürzung, die zu einem Vertreter aus der Klassenliste der Stufe davor äquivalent ist. Die Äquivalenz setzt sich auf `C` fort (Spalte `k+1` fest). Deshalb ist der Schritt vollständig, wenn er über alle Vertreter läuft.

- Stufe B: `X` durchläuft die 11 Spezies (`k = 9`, `t = 3`).
- Stufe C: `X` durchläuft die Klassen aus B (`k = 10`, `t = 4`).
- Äquivalenz bedeutet Spaltenpermutationen und Symbolpermutationen je Spalte. Klassen werden über die kanonische Form eines gefärbten Graphen getrennt (Wörter, Symbole, Spalten; nauty 2.8.8 `dreadnaut`).

### 1.2 Geometrische Deutung von Stufe B

Die Schicht `X` ist ein Netz mit 9 Parallelklassen, das in einer projektiven Ebene `Π` liegt:
- `ℓ∞` ist die Ferngerade;
- `P ∈ ℓ∞` ist die fehlende Richtung.

Ein Kandidat ist ein Tupel aus 9 Geraden, je eine aus den Richtungen `≠ P`, von denen keine drei kopunktal sind. Im Dualen ist das ein Oval durch den Punkt `ℓ∞*` mit Tangente `P*`.

In `PG(2, 9)` sind alle Ovale Kegelschnitte (Segre). Davon gibt es `58968 · 10 / 910 = 648` je Fahne, und das ist genau die benötigte Zahl `9³ − 9²`. In den nicht-desarguesschen Ebenen gibt es je Fahne höchstens 216 solche Ovale. Daher kann nur die desarguessche Spezies als Schicht auftreten.

### 1.3 Spezies (Stufe A)

Ein 7-MOLS(9) ist ein Netz der Ordnung 9 mit Defizienz 1. Solche Netze lassen sich stets eindeutig zur affinen Ebene ergänzen (Shrikhande/Bruck). Spezies entsprechen deshalb den Bahnen von `Aut(Π)` auf Fahnen `(P, ℓ∞)`, über die vier projektiven Ebenen der Ordnung 9 (Lam–Kolesova–Thiel 1991).

Die Ebenen baut `planes.py`, und jede wird auf die Axiome geprüft:
- desarguessch über `GF(9)`;
- Hall als Translationsebene über dem Dickson-Fastkörper der Ordnung 9;
- dual Hall als Transposition von Hall;
- Hughes nach der Konstruktion in Sage `designs.HughesPlane`.

`|Aut|` aus nauty: `84 913 920 = |PΓL(3,9)|`, `311 040` (Hall, dual Hall), `33 696` (Hughes). Diese Werte stimmen mit der Literatur, d. h. die vier Ebenen sind die richtigen und paarweise verschieden.

## 2. Stufe A: Machbarkeit

| Ebene | Fahnenbahnen (Längen) | Stabilisator `|Aut(X)|` | Kandidaten (benötigt 648) |
|---|---|---|---|
| desarguessch | 1 (910) | 93 312 | **648** |
| Hall | 3 (810, 90, 10) | 384, 3 456, 31 104 | 96, 216, 0 |
| dual Hall | 3 (810, 90, 10) | 384, 3 456, 31 104 | 96, 216, 0 |
| Hughes | 4 (52, 78, 78, 702) | 648, 432, 432, 48 | 54, 0, 0, 36 |

- 11 Bahnen und 11 paarweise verschiedene kanonische Formen: Das bestätigt „11 Spezies von 7-MOLS(9)“.
- „Alle zu 8-MOLS(9) erweiterbar“ gilt nach Konstruktion: Die fehlende Parallelklasse ist die Richtung `P`.
- **Machbarkeitsschätzung:** Die Schätzung vor dem Rechnen war unnötig pessimistisch. Die Kandidatenmengen sind winzig (≤ 648), der Suchbaum hat ~45 000 Knoten je Spezies. B und C zusammen kosten Sekunden, nicht CPU-Stunden. Kein Abbruch nach A nötig.
- Der Filter von Alderson–Bruen–Silverman wurde nicht gebraucht. Seine genaue Aussage und sein Geltungsbereich sind hier nicht geprüft (C).

## 3. Stufe B: Klassifikation der `(10, 9³, 8)_9`-Codes

- Nur die desarguessche Spezies hat genug Kandidaten. Dort ist `U` erzwungen: alle 648 Kandidaten, genau 1 exakte Überdeckung.
- `U \ X` enthält genau 8 Teilnetze und genau 1 Partition. Also gibt es **genau einen markierten Code und genau eine Klasse**.
- Der Code ist äquivalent zum doppelt erweiterten RS-Code `[10, 3, 8]_9`. Den hat das Zweitprogramm mit eigener `GF(9)`-Arithmetik neu gebaut; die kanonische Form ist gleich. Der Code ist damit **linear**, also auch **additiv**.
- `|Aut(C)| = 8 398 080 = |PΓL(2,9)| · 8 · 729`.
- Alle 90 Verkürzungen sind desarguessch.

## 4. Stufe C: Erweiterung zu `(11, 9⁴, 8)_9`

Die einzige Klasse aus B ist als Schicht `X` eingesetzt (`k = 10`, `T = 3`). `cand.c` findet **0 Kandidaten** (Suchbaum 129 124 Knoten), benötigt wären 5832. Damit kann keine zweite Schicht existieren, und es gibt keinen Code.

Gleichwertig: Der Überdeckungsradius des RS-Codes `[10, 3, 8]_9` ist 6. Es gibt also kein Wort im Abstand 7 („deep hole“).
- Das passt zu Dürs Satz über den Überdeckungsradius doppelt erweiterter RS-Codes (`n − k − 1`; hier nur aus der Erinnerung zitiert, C).
- Das Zweitprogramm prüft es direkt mit einer anderen Methode (Paritätsrelationen auf allen 210 Viererspalten, alle `9⁷` Wörter `(0,0,0,*)`): 0 Treffer.

## 5. Kontrollen

| Kontrolle | Ergebnis |
|---|---|
| Positivkontrolle `q = 7`, gleiche Pipeline | 1 Klasse `(8, 7³, 6)_7` (linear, Kegelschnitt). `(9, 7⁴, 6)_7`: 0. Beides wie bei KKÖ 2015. |
| Positivkontrolle `q = 8`, gleiche Pipeline | **2 Klassen `(9, 8³, 7)_8`** (eine davon RS). `(10, 8⁴, 7)_8`: 0. Beides wie bei KKÖ 2015 / KÖ 2016, Tab. 4. |
| Positivkontrolle Schichtschritt `t = 4` | Aus den punktierten Klassen findet die Pipeline `(8, 7⁴, 5)_7`, `(9, 8⁴, 6)_8` und `(10, 9⁴, 7)_9`. Die Maschine findet also existierende Codes. |
| Bahnformel `L_X = Σ_C m_C(X) · |Aut(X)| / |Aut(C)|` | Bestanden für `q = 7, 8, 9` und jede Spezies. Die linke Seite stammt aus dlx (markierte Erweiterungen), die rechte aus nauty. Bei `q = 8`: 10 = 72·75264/602112 + 72·75264/5419008. |
| Zweitprogramm `indep.py` | Andere Algorithmen, eigene Körperarithmetik, ohne `cand.c`/`dlx.c`: (a) geometrische Zählung der dualen Bögen, alle 11 Zahlen gleich; (b) RS-Code neu gebaut, gleich der Klasse aus B; (c) 0 deep holes unter 4 782 969 Wörtern; (d) Zerlegung per DSATUR-Backtracking, genau 1. |
| Brückentest Verifier | Kontrollcode `CA(6561; 4, 10, 9)` (SHA-256 `88b45613…f21a6`): `ca_verify` Exit 0, `verify_independent.py` Exit 0. Mit gestrichener letzter Zeile: beide Exit 1. |
| Gates | `sha256sum -c verifiers/SHA256SUMS` 3/3, `test_verifiers.py` 23/23, `git diff main -- verifiers/` leer. |

Es gibt keinen gefundenen Code, also nichts unter `results/`.

## 6. Abhängigkeiten und Grenzen

- **Externe Sätze:**
  - Klassifikation der projektiven Ebenen der Ordnung 9 (Lam–Kolesova–Thiel 1991, rechnergestützt);
  - Ergänzbarkeit von Netzen mit Defizienz 1 (klassisch).
- Ohne LKT gilt das Ergebnis für alle `(11, 9⁴, 8)_9`-Codes, deren 7-MOLS-Verkürzungen in einer der vier bekannten Ebenen liegen.
- **Vertrauen in Werkzeuge:** nauty (kanonische Formen, Gruppenordnungen) wird gegen bekannte Gruppenordnungen und die Bahnformel gegengeprüft. dlx und cand werden durch das Zweitprogramm und die Kontrollen bei `q = 7, 8` gestützt.
- Die zweite Klasse bei `q = 8` ist nicht identifiziert (vermutlich der „punktierte Kegelschnitt“; für die Kontrolle unerheblich).

## 7. Laufzeiten und Hardware

Intel Xeon @ 2,30 GHz, 4 Threads (genutzt praktisch 1), 15 GiB RAM, nauty 2.8.8 (Ubuntu-Paket), gcc -O2, Python 3.

| Schritt | Dauer |
|---|---|
| Spezies `q = 7, 8, 9` | 0,6 s |
| Stufe B `q = 9` | 0,8 s |
| Stufe C `q = 9` | 0,1 s |
| Bahnformel `q = 9` | 1,8 s |
| Zweitprogramm `q = 9` | 30 s |
| Positivkontrolle `t = 4`, `q = 9` | 14 s |
| Gesamtlauf | 69 s |

Durchsatz: Der Kandidatensuchbaum hat ~45 000 (B) bzw. ~130 000 (C) Knoten, jeweils unter 0,1 s.

## 8. Nächste sinnvolle Schritte

1. **Gegenlese und Zweitprüfung** durch ein anderes Modell, mit eigenem Programm. Besonders zu prüfen: die Vollständigkeit des Schichtschritts (§1.1) und die Hughes-Konstruktion.
2. **Literaturwache:** Ist die Eindeutigkeit des `(q+1, q³, q−1)_q`-Codes für `q = 9`, oder direkt die Nichtexistenz von `(11, 9⁴, 8)_9`, schon bekannt? Zu sichten sind Alderson, Alderson–Bruen–Silverman 2007, Alderson–Gács 2009 und Dür 1994 im Original.
3. **Nächste Zelle `(5, 11, 9)`:** Dazu müssen alle `(10, 9⁴, 7)_9`-Codes klassifiziert werden. Ihre Verkürzungen sind `(9, 9³, 7)_9`-Codes, die wiederum durch den Schichtschritt aus den 11 Spezies kommen. Die Positivkontrolle zeigt, dass die Kandidatenmengen dort ebenfalls klein sind (5832 erzwungen bei der RS-Punktierung). Die Methode sieht für diese Zelle günstig aus; ob sie bis `t = 5` trägt, ist offen.
4. Meldung nach außen (z. B. `CAN(4, 11, 9) ≥ 6562` an ca-tools) nur nach Gegenlese und Freigabe durch Justus.

## HANDOVER

- **Ergebnis:**
  - genau 1 Klasse von `(10, 9³, 8)_9`-Codes (RS, linear);
  - kein `(11, 9⁴, 8)_9`-Code, also `CAN(4, 11, 9) ≥ 6562`;
  - jeweils B-r mit Positivkontrollen `q = 7, 8`, Bahnformel und Zweitprogramm.
- **Neuheit:** C (ungeprüft).
- **Geändert:** nur `docs/fernziel/MDS_4_11_9_OPUS.md` und `scripts/fernziel/mds_4_11_9/`. `THEOREMS.md`, `RUN_LOG.md` und `STATUS.md` sind unverändert (Auftrag).
- **Offen:** Gegenlese, Literaturwache, Eintrag in die Register nach Abnahme.
