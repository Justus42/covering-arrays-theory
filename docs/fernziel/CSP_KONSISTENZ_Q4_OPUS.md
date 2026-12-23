# CSP-Konsistenz (Notiz 141) auf den Laguerre-Fastebenen der Ordnung 4

22.12.2026 · Opus · Branch `claude/wizardly-bell-9g94e8` · Rechnungen: [`scripts/fernziel/csp_konsistenz/`](../../scripts/fernziel/csp_konsistenz/) (`run_all.sh`, `output.txt`, `SHA256SUMS`)

Grundlage: [`GDR_LITERATURWACHE_ERGAENZBARKEIT_E.pdf`](GDR_LITERATURWACHE_ERGAENZBARKEIT_E.pdf) (Nachtrag 208). Methode: Notiz 000141 aus `anthropics/crypto-notes` („A simple algorithm for all tractable finite-domain constraint satisfaction problems“, Teil I, Abschnitt 1.1, Algorithmus 1; Definition aus `tex/intro.tex`, Gleichungen (1)–(3) unten wörtlich übernommen). THEOREMS, RUN_LOG, STATUS und FERNZIEL sind nicht geändert (Auftrag). `verifiers/` ist unberührt.

## Ergebnis in Kürze

**Ja. Der Test widerlegt alle vier nicht ergänzbaren Klassen (bei k = 3 bzw. 4), die ergänzbare in keinem gerechneten Fall.** Paar-Zählungen sehen das nicht: Alle fünf Klassen haben dieselbe Abstandsverteilung (1, 18, 24, 21).

| Klasse (GDR-Nr.) | \|Aut\| | Ableitungen | ergänzbar | k = 2 | k = 3 (voll, 64 Kreise) | k = 4 | kleinstes k | Primzahl |
|---|---|---|---|---|---|---|---|---|
| 1 | 9216 | 16 V | ja (48 Färbungen) | nicht widerlegt | nicht widerlegt | lokal nicht widerlegt (auch k = 5) | **bis k = 3 voll nicht widerlegt** | – |
| 2 | 384 | 8 V, 8 C | nein | nicht widerlegt | **widerlegt** (2 Runden) | – | **3** | 2 und 3, jede allein (2 Runden) |
| 3 | 512 | 8 V, 8 C | nein | nicht widerlegt | **widerlegt** (2 Runden) | – | **3** | 2 und 3, jede allein (2 Runden) |
| 4 | 3072 | 16 C | nein | nicht widerlegt | nicht widerlegt | **widerlegt**, schon lokal | **4** | 2 (1 Runde) und 3 allein (2 Runden) |
| 5 | 512 | 16 C | nein | nicht widerlegt | **widerlegt** (1 Runde) | – | **3** | 3 (1 Runde) und 2 allein (2 Runden) |

- **Lokal oder nicht.**
  - Bei k = 4 genügt ein einziges C-Netz: Die 16 Kreise durch einen Punkt mit Z4-Ableitung werden widerlegt, die Widerlegung ist dort lokal.
  - Bei k = 3 wird kein einzelnes Netz widerlegt, weder C noch V. Die Widerlegung der Klassen 2, 3 und 5 bei k = 3 ist also **nicht lokal**. Sie braucht mindestens zwei Netze. Bei Klasse 3 genügen sogar zwei parallele V-Netze, die einzeln ergänzbar sind (§5).
- **Klassische k-Konsistenz** (ohne Tabellen mod p) widerlegt bei k ≤ 4 keine Klasse. Das Z4-Netz widerlegt sie erst bei k = 5. Die Streichungen kommen also von den Tabellen mod p.
- **Kontrollen.**
  - Die ergänzbare Klasse 1 wird bis k = 3 voll nie widerlegt, ihre V-Netze bis k = 5 nicht.
  - q = 3 wird voll bis k = 4 nicht widerlegt, lokal bis k = 6.
  - q = 5 wird voll bis k = 3 nicht widerlegt, lokal bis k = 4.
  - Soundness-Probe: Keine Einschränkung einer echten Lösung wird gestrichen.
- **Belegart.** Alle Zahlen sind Rechnung (B-r): zwei Programme für die Grundwahrheit und eine wörtliche Gegenprobe des Tests auf kleinen Instanzen. Die Äquivalenz CSP ↔ Ergänzung (§2) und das Einschränkungslemma (§3.3) sind kurze Handbeweise, hier ausgeschrieben.

## 1. Grundwahrheit q = 4

`klassen.py` zählt alle lateinischen Würfel der Ordnung 4, also alle OA(64; 3, 4, 4) mit fester Spaltenordnung. Es sind **55 296**, davon 64 reduziert. Die Bahnen unter der Paratopiegruppe S4 ≀ S4 (Ordnung 7 962 624) werden mit Union-Find über die Erzeuger bestimmt. Es gibt **5 Klassen**. |Aut| wird zweimal bestimmt: als Gruppenordnung durch Bahnlänge und direkt durch Aufzählung aller Autoparatopien.

| Klasse | Bahnlänge | \|Aut\| | reduzierte Würfel | Ableitungen je Richtung (Werte 0..3) | V/C |
|---|---|---|---|---|---|
| 1 | 864 | 9216 | 1 | VVVV VVVV VVVV VVVV | 16 V |
| 2 | 20 736 | 384 | 24 | CCVV CCVV CCVV VVCC | 8 V, 8 C |
| 3 | 15 552 | 512 | 18 | VVVV VVVV CCCC CCCC | 8 V, 8 C |
| 4 | 2 592 | 3072 | 3 | CCCC CCCC CCCC CCCC | 16 C |
| 5 | 15 552 | 512 | 18 | CCCC CCCC CCCC CCCC | 16 C |

- V bzw. C ist der Typ des abgeleiteten lateinischen Quadrats. Dieses besteht aus den 16 Kreisen mit festem Wert in einer Spalte, gelesen auf den drei übrigen Spalten. Der Typ wird über die Transversalen bestimmt: Z2² hat 8 Transversalen (V), Z4 hat keine (C).
- **Abgleich mit dem GDR-Bericht** (Tabelle in Abschnitt 1): Klassenzahl, |Aut|, Zahl der reduzierten Würfel und Ableitungsprofil stimmen in allen fünf Zeilen überein. Die Nummerierung hier ist die des Berichts.
- **Abstandsverteilung:** In allen fünf Klassen ist sie je Kreis (1, 0, 18, 24, 21) für die Abstände 0..4, wie im Bericht angegeben.
- **Ergänzbarkeit**, zwei unabhängige Verfahren:
  - (a) Exaktüberdeckung (Algorithmus X). Optionen sind (Kreis, Symbol), Elemente sind „Kreis“ und (Spaltenpaar, Wertepaar, Symbol).
  - (b) Zählung aller echten 4-Färbungen des Konfliktgraphen (§2).
  - Ergebnis: Klasse 1 hat 48 Färbungen und 48 Exaktüberdeckungen, also 48 = 2 · 4! Ergänzungen, das sind 2 bis auf Umbenennung der Symbole. Die Klassen 2–5 haben **0**.
  - Jede gefundene Ergänzung wird direkt als OA(64; 3, 5, 4) nachgeprüft.

## 2. Formulierung als CSP und Äquivalenz

**Variablen** sind die 64 Kreise (Zeilen des OA), **Werte** sind Fin 4. **Bedingung:** Zwei Kreise, die in zwei der vier Spalten übereinstimmen, erhalten verschiedene Werte. Das ist eine Ungleich-Bedingung auf den Kanten eines Graphen, der Rest ist 4-Färbung.

**Satz.** Eine Abbildung f: Kreise → Fin 4 löst das CSP genau dann, wenn (A | f) ein OA(64; 3, 5, 4) ist.

*Beweis.*
- Zwei verschiedene Zeilen eines OA der Stärke 3 mit Index 1 stimmen in höchstens 2 Spalten überein, sonst käme ein Tripel doppelt vor.
- Für Spalten a < b und Werte (x, y) sei B_ab(x, y) die Menge der Zeilen mit r_a = x und r_b = y. Wegen Stärke 2 mit Index 4 hat sie genau 4 Elemente, und je zwei davon stimmen genau in a und b überein.
- Umgekehrt liegen zwei Zeilen, die genau in {a, b} übereinstimmen, im selben B_ab(x, y). Die Kanten des CSP sind also genau die Paare innerhalb der 96 Bündel B_ab(x, y): 6 Spaltenpaare mal 16 Wertepaare. Jedes Bündel ist eine 4-Clique, und der Graph ist 18-regulär mit 576 Kanten.
- (A | f) hat Stärke 3 genau dann, wenn für jedes Spaltenpaar {a, b} jedes Tripel (x, y, s) genau einmal vorkommt. Tripel aus drei alten Spalten sind schon richtig. Das heißt: f ist auf jedem Bündel B_ab(x, y) injektiv. Bei 4 Zeilen und 4 Werten ist das dasselbe wie bijektiv.
- Injektivität auf allen Bündeln ist genau die Bedingung des CSP. ∎

**Lokale Fassung.**
- Die 16 Kreise durch einen Punkt (Spalte c, Wert x) stimmen paarweise in c überein, in den übrigen drei Spalten höchstens einmal.
- Kanten zwischen ihnen gibt es genau bei Übereinstimmung in einer weiteren Spalte. Der induzierte Graph ist also der Latin-Quadrat-Graph der Ableitung.
- Eine 4-Färbung ist eine Zerlegung in 4 Transversalen, also ein orthogonaler Partner. Für Z4 gibt es keinen, für Z2² gibt es 48 Färbungen.
- Der Latin-Quadrat-Graph hängt nur von der Hauptklasse ab. Paratopie permutiert die Rollen von Zeile, Spalte und Symbol und erhält „teilen eine Koordinate“. Deshalb genügen für die lokalen Rechnungen zwei Vertreter: Netz C mit |Aut(Graph)| = 192 und Netz V mit |Aut(Graph)| = 1152. Zur Probe läuft zusätzlich je Klasse 2–5 ein tatsächliches C-Netz ohne Symmetrie.

## 3. Der Test

### 3.1 Definition (aus dem PDF)

Stufe k, Primzahlen p ≤ d (hier d = 4, also p ∈ {2, 3}; bei q = 5 p ∈ {2, 3, 5}). Für jede Menge T mit |T| ≤ k ist Z_T anfangs die Menge der Teillösungen auf T. Ein z ∈ Z_T wird gestrichen, wenn für ein p das System über F_p unlösbar ist:

- (1) Σ_a μ_{U∪{v}}(y ∪ {v↦a}) = μ_U(y) für |U| < k, y ∈ D^U und v ∉ U;
- (2) μ_U(y) = 0 für |U| ≤ k und y ∉ Z_U;
- (3) μ_T(z) = 1 und μ_T(y) = 0 für y ≠ z.

Je Schritt werden alle solchen (T, z) gleichzeitig gestrichen. Das wird wiederholt, bis nichts mehr fällt. „Widerlegt“ heißt: Alles ist leer, gleichbedeutend damit, dass die leere Belegung gestrichen ist.

### 3.2 Rechenweg

`konsistenz.cpp` (C++17, nur Standardbibliothek) rechnet den Test so:

- **Lemma „global“ der Notiz** (`lem:global` in `tex/stable.tex`): Jede Lösung von (1) ist die Randverteilung eines ν ∈ F_p[D^V], also einer Tabelle.
- **Fredholm-Alternative:** Damit ist (1)–(3) genau dann unlösbar, wenn die Indikatorfunktion f_{T,z}(x) = [x|_T = z] auf D^V im Raum M + span{f_{T,y} : y ≠ z} liegt. Dabei ist M = span{f_{U,y} : (U, y) Fehler, |U| ≤ k}.
- **Basis:** Alle diese Funktionen hängen von höchstens k Variablen ab. Sie werden in der Monombasis Π_{i∈S} [x_i = a_i] mit |S| ≤ k und a_i ∈ {1, …, d−1} dargestellt.
- **Je Runde und Primzahl** wird eine Stufenform von M berechnet (Leitterm = Monom höchsten Grades). Für jedes T werden die Normalformen r_y der f_{T,y} gebildet. z ist genau dann streichbar, wenn z im Träger einer linearen Abhängigkeit der r_y liegt. So erledigt eine Elimination je Runde alle (T, z) zugleich.
- **Verletzungen auf |U| < k** werden als Erzeuger weggelassen. Sie sind Summen von Verletzungen auf einer k-Obermenge, der Spann ändert sich also nicht. Gestrichene Belegungen gehen auf jeder Stufe als Erzeuger ein.
- **Symmetrie** (optional): Automorphismen der Instanz vertauschen mit dem Streichschritt. Getestet wird je Bahn von Mengen T ein Vertreter, Streichungen gehen auf die ganze Bahn. Die Erzeuger sind die Autoparatopien des OA, als Permutation der Kreise. `konsistenz` prüft, dass jeder Erzeuger die Kantenmenge erhält.

**Gegenprobe** (`gegenprobe.py`):
- Das System (1)–(3) wird wörtlich im Primalraum aufgestellt, mit Unbekannten μ_U(y). Der Lösungsraum von (1)+(2) wird mod p mit numpy bestimmt, Fixierbarkeit per Rangvergleich der Projektion auf T. Das kommt ohne Polynomraum, ohne Lemma „global“ und ohne Symmetrie aus.
- Verglichen werden die vollständigen überlebenden Mengen nach dem Fixpunkt, mit `konsistenz` mit und ohne Symmetrie.
- Fälle: 20 Instanzen (C5, C7 mit d = 2; K4, K5, Rad W5, Oktaeder; 4 Zufallsgraphen mit d = 4; 8 Zufallsgraphen mit d = 2, 3), je k = 2 und 3, bei k = 3 auch je Primzahl allein. Ergebnis: **alle gleich**, auch die Fälle mit Teilstreichung ohne Widerlegung.

**Soundness** (`sound.py`): Nach dem Fixpunkt lebt jede Einschränkung einer echten Lösung noch.
- Geprüft für Klasse 1 bei k = 3 (1 194 881 Einschränkungen, überlebend 1 489 793).
- Für Netz V bei k = 4 und für q = 3 voll bei k = 4: Dort überleben **genau** die Einschränkungen der echten Lösungen, der Quotient hat Dimension 48 bzw. 24. Der Test ist auf diesen Instanzen exakt. Bei Netz V mit k = 5 gilt dasselbe (Quotient 48, 297 153 überlebend). Die Probe mit `sound.py` lief dafür nur in der Erkundung, nicht in `run_all.sh`.

### 3.3 Einschränkungslemma

**Lemma.** Wird die von V′ ⊆ V induzierte Teilinstanz auf Stufe k mit Primzahlmenge P widerlegt, dann auch die volle Instanz.

*Beweis.* Induktion über die Runden: Z_T^voll ⊆ Z_T^teil für T ⊆ V′. Am Anfang gilt das mit Gleichheit, denn die Bedingungen innerhalb von T sind dieselben. Löst μ das volle System für (T, z), dann löst die Einschränkung von μ auf Mengen U ⊆ V′ das Teilsystem:
- (1) ist eine Teilmenge der Gleichungen;
- (2) gilt, weil y ∉ Z_U^teil auch y ∉ Z_U^voll bedeutet;
- (3) ist unverändert.

Was die Teilinstanz streicht, streicht also spätestens in derselben Runde auch die volle Instanz. ∎

## 4. Ergebnisse je Klasse (volle Instanz)

- **k = 2:** In keiner Klasse wird etwas gestrichen (30 209 Teillösungen bleiben). Das ist zu erwarten (Argument): Bei k = 2 ist jedes Paar von Zeilen- und Spaltensummen mit gleicher Gesamtsumme für eine 4×4-Paarmatrix mit Nulldiagonale über F_p erreichbar, denn K_{4,4} minus ein perfektes Matching ist zusammenhängend. Fixiert man ein Paar, setzt man jede andere Variable auf einen beliebigen Wert und ergänzt die Paarmatrizen.
- **k = 3:** Monome 1 143 265, je Lauf 2–5 s. Die Zahl der Teillösungen ist in allen Klassen gleich (2 159 873).
  - Klasse 1: drei Runden, Fixpunkt, 1 489 793 überleben.
  - Klasse 4: drei Runden, Fixpunkt, 1 766 273 überleben.
  - **Klassen 2 und 3:** In Runde 1 streicht vor allem p = 2. In Runde 2 streichen beide Primzahlen die leere Belegung. Mit nur p = 2 oder nur p = 3 fallen sie ebenfalls, jeweils in 2 Runden.
  - **Klasse 5:** p = 3 streicht schon in Runde 1 die leere Belegung, p = 2 allein braucht 2 Runden.
  - Klasse 4 bleibt mit jeder Primzahl allein stehen.
- **k = 4:** Die volle Instanz habe ich nicht gerechnet. Sie hätte 52 608 721 Monome und schätzungsweise über 5 · 10⁷ Pivotzeilen, das sprengt den Speicher von 15 GB. Stattdessen lokal (§5):
  - Das Z4-Netz wird bei k = 4 widerlegt: mit p = 2 in Runde 1, mit p = 3 allein in 2 Runden.
  - Nach §3.3 ist damit jede Klasse mit einem C-Netz bei k = 4 widerlegt, insbesondere Klasse 4.
  - Je Klasse 2–5 ist ein tatsächliches C-Netz ohne Symmetrie nachgerechnet: alle widerlegt, je etwa 40 s.
- **Klasse 1 bei k ≥ 4:** Alle 16 Ableitungen sind vom Typ V. Das V-Netz wird bei k = 4 und k = 5 nicht widerlegt. Die volle Klasse 1 ist bei k = 4 nicht gerechnet (Speicher, siehe oben). Dass sie nie widerlegt wird, folgt aus der Notiz selbst: Eine echte Lösung ist eine Tabelle mit einer Zeile. Gerechnet ist das bis k = 3 voll.

## 5. Lokalität

| Teilinstanz | Klasse 2 | Klasse 3 | Klasse 4 | Klasse 5 |
|---|---|---|---|---|
| 1 Netz (16 Kreise), k = 3 | 0 von 16 widerlegt | 0 von 16 | 0 von 16 | 0 von 16 |
| 1 C-Netz, k = 4 | widerlegt | widerlegt | widerlegt | widerlegt |
| 2 Netze, gleiche Richtung (32 Kreise), k = 3 | CV: 16 von 16; CC 0 von 4; VV 0 von 4 | CC: 8 von 12; **VV: 8 von 12** | (k = 3 voll nicht widerlegt) | CC: 24 von 24 |
| 2 Netze, verschiedene Richtungen (28 Kreise), k = 3 | CV: 48 von 48; CC 0 von 24; VV 0 von 24 | CV: 64 von 64; CC 0 von 16; VV 0 von 16 | – | CC: 64 von 96 |

- Gezählt sind alle Punktpaare. Gerechnet ist je Bahn unter Aut der Klasse ein Vertreter (`lokalitaet.py`). Für Klasse 5 ist die Bahnzählung in der Erkundung gegen die volle Aufzählung aller 120 Paare geprüft: gleiche Zahlen.
- `lokalitaet.py` prüft zusätzlich, ob jede Teilinstanz echt 4-färbbar ist (Rückverfolgung).
  - Jede widerlegte Teilinstanz ist nicht färbbar (Soundness).
  - Bei den VV-Paaren ist der Test exakt. In Klasse 3 sind die 8 widerlegten parallelen Paare genau die nicht färbbaren, die übrigen 4 + 16 sind färbbar. In Klasse 2 sind alle 4 + 24 VV-Paare färbbar, und keines wird widerlegt.
  - Paare mit einem C-Netz sind nie färbbar. Die CV-Paare (Klassen 2, 3) werden bei k = 3 alle widerlegt. Von den CC-Paaren fallen bei k = 3 in Klasse 2 keines (0 von 28), in Klasse 3 8 von 28 und in Klasse 5 88 von 120.
  - Zwei einzeln ergänzbare Ableitungen können also zusammen unergänzbar sein, und der Test sieht das bei k = 3.
- **Urteil:**
  - Bei k = 4 ist die Widerlegung lokal: ein Netz, das bekannte Hindernis „Z4 hat keinen orthogonalen Partner“.
  - Bei k = 3 ist sie nicht lokal. Kein einzelnes Netz fällt, wohl aber Paare von Netzen. Bei Klasse 3 gilt das auch für Paare von V-Netzen.
  - Klasse 4, der iterierte Z4-Würfel, hat kein Paar-Hindernis, das k = 3 sieht. Bei ihr greift erst das lokale Hindernis bei k = 4. Dasselbe Ableitungsprofil (16 C) hat auch Klasse 5, die bei k = 3 fällt. Der Test trennt also Klassen, die das Profil nicht trennt.

## 6. Vergleich mit klassischer k-Konsistenz

`konsistenz --klassisch` streicht z, wenn eine Einschränkung gestrichen ist oder z eine Variable nicht fortsetzen kann (Notiz, Abschnitt 1.1).

- Volle Instanzen bei k = 3 und k = 4: In keiner Klasse wird etwas gestrichen.
- Z4-Netz: nicht widerlegt bei k = 4, widerlegt bei k = 5.
- Die Widerlegungen bei k = 3 (Klassen 2, 3, 5) und k = 4 (Z4-Netz) kommen also aus den Tabellen mod p, nicht aus lokaler Deduktion.
- Nebenbefund: Die Zahl der Teillösungen auf 4 Kreisen unterscheidet sich zwischen den Klassen (105 403 841 / …201 / …073 / …329 / …433). Auf 3 Kreisen ist sie gleich. Das ist nur eine Zählung, kein Test.

## 7. Kontrollen ungerader Ordnung

| Instanz | Stufen | Ergebnis |
|---|---|---|
| q = 3, OA(27; 3, 3, 3) = F_3³ (einzige Klasse), 27 Kreise, Fin 3, p ∈ {2, 3} | k = 2, 3, 4 | nie widerlegt; bei k = 4 überleben genau die Einschränkungen der 24 echten Färbungen (exakt) |
| q = 3 lokal (9 Kreise) | k = 2 … 6 | nie widerlegt |
| q = 5, Reed–Solomon vom Grad ≤ 2 (einzige Klasse nach Kokkala–Krotov–Östergård 2015, Thm III.7, laut GDR-Bericht), 125 Kreise, Fin 5, p ∈ {2, 3, 5} | k = 2, 3 | nie widerlegt; bei k = 3 wird nichts gestrichen |
| q = 5 lokal (25 Kreise, 4-Netz der Ordnung 5) | k = 2, 3, 4 | nie widerlegt |

Das ist erwartungsgemäß: Jede dieser Instanzen hat eine Lösung (mitgezählt: q = 3 voll 24, lokal 12; q = 5 voll 120, lokal 240 echte Färbungen). Die Kontrolle prüft also die Implementierung, nicht die Mathematik.

## 8. Einordnung

- **Sieht der Test, was Paar-Zählungen nicht sehen? Ja.**
  - Alle fünf Klassen haben dieselbe Abstandsverteilung. Trotzdem trennt der Test bei k = 4 die ergänzbare Klasse von allen vier anderen.
  - Bei k = 3 trennt er sogar die Klassen 4 und 5, die dasselbe Ableitungsprofil haben.
  - Die klassische Konsistenz trennt bei k ≤ 4 nichts. Das Werkzeug sind die Tabellen mod 2 bzw. mod 3.
  - Bei k = 4 findet der Test das bekannte lokale Hindernis wieder: Z4 hat keine Transversale, das klassische Argument ist ein Paritätsargument. Hier fällt das Z4-Netz zusätzlich auch mit p = 3 allein.
  - Bei k = 3 findet er für drei Klassen Hindernisse in Paaren von Netzen, also eine Kopplung über Ableitungen. Das passt zu Nachtrag 208, der über Paar-Abstände hinausgehende Kopplungen verlangt.
- **Lohnt sich das für Nr. 358 (ergänzbares Dreieck im hypothetischen Code)? Nach diesen Rechnungen kaum.**
  - Der Test liefert nur Nicht-Ergänzbarkeit. Ergänzbarkeit, wie (E) oder das Dreieck sie verlangen, kann er nicht belegen. Die Sprache „4-Färbung“ ist nicht zahm (keine Taylor-Polymorphie), und der Hauptsatz der Notiz (`thm:main`) gilt nur für zahme Sprachen. „Nicht widerlegt“ heißt dort also nichts.
  - Die Kosten wachsen wie n^k. Für q = 11 hätte schon das lokale Netz (121 Kreise, Fin 11) bei k = 3 etwa 3 · 10⁸ Monome.
  - Ein Nutzen wäre höchstens indirekt: als Filter bei einer Suche nach Gegenbeispielen zu (E) für kleines q, oder als Hinweis, dass Paar-Kopplungen zwischen Ableitungen das richtige Objekt sind. Beides ist hier nicht geprüft.

## 9. Reproduktion, Budget, Hardware

- `scripts/fernziel/csp_konsistenz/run_all.sh` erzeugt alle Instanzen neu (`klassen.py`, `kontrollen.py`) und rechnet alles Obige. Mit `LANGE=1` kommen q = 5 lokal bei k = 4 (10 min) und Netz V bei k = 5 (11 min) hinzu. `output.txt` ist der Lauf mit `LANGE=1`.
- Gesamtlauf mit `LANGE=1`: 30 min auf 1 Thread, ohne etwa 9 min. Der längste Einzellauf dauert 11 min (Netz V, k = 5), kein Lauf über 1 h.
- Hardware: Intel Xeon @ 2,10 GHz, 4 Threads, 15 GB, alle Läufe einfädig. Spitzenspeicher unter 2 GB.
- **Budget:**
  - Erkundung etwa 2 Thread-h. Darin sind zwei abgebrochene Läufe: q = 3 voll bei k = 5 nach 20 min abgebrochen, weil k = 4 dort schon exakt ist; die Lokalitätsaufzählung ohne Bahnen nach 9 min durch die Bahnfassung ersetzt.
  - Zwei Gesamtläufe zusammen etwa 1,1 Thread-h. Der erste wurde kurz vor Ende abgebrochen, weil `lokalitaet.py` noch die Färbbarkeitsprobe bekam.
  - Summe etwa 3 Thread-h von 10.
- Abhängigkeiten: g++ (C++17), Python 3. numpy braucht nur `gegenprobe.py`.

```
HANDOVER
branch: claude/wizardly-bell-9g94e8
commit: HEAD von claude/wizardly-bell-9g94e8 (siehe PR)
target: Notiz-141-Test (Algorithmus 1) auf OA(64;3,4,4), 5 Klassen; Kontrollen q=3, q=5
live_record: unveraendert (kein Array, keine Tabellenzelle)
run_log_last3: nicht geaendert (Auftrag); letzte Eintraege LIT-SATZ-K-DOT, LIT-SATZ-K-DOT-2, LIT-E-GDR
gate_status: verifiers/ unberuehrt (sha256sum -c 3/3, git diff main -- verifiers/ leer); geschuetzte Pfade ohne Diff
files: 11 neu (Bericht, 6 Skripte, run_all.sh, output.txt, SHA256SUMS, .gitignore; inst/ wird erzeugt) / 0 geaendert / geschuetzte Pfade: leer
deviations: volle Instanz k=4 nicht gerechnet (Speicher), ersetzt durch lokales Netz + Einschraenkungslemma;
  RUN_LOG/STATUS/THEOREMS/FERNZIEL/ANSAETZE nicht geaendert (Auftrag); Budget ca. 3 Thread-h (Erkundung 2, Gesamtlaeufe 1,1)
unverified: Aequivalenz CSP<->Ergaenzung, Einschraenkungslemma, Latin-Quadrat-Graph haengt nur an der Hauptklasse (Handbeweise, nicht gegengelesen);
  Rechenweg ueber Lemma "global" (in der Notiz bewiesen) + Fredholm-Alternative; Implementierung per Gegenprobe auf 20 kleinen Instanzen (B-r);
  "nie widerlegt" fuer Klasse 1 bei k>=4 voll nur aus der Notiz (echte Loesung = Tabelle), gerechnet bis k=3
repro: cd scripts/fernziel/csp_konsistenz && LANGE=1 ./run_all.sh > output.txt ; sha256sum -c SHA256SUMS (output.txt 0dd4acc5…bfe47f)
decision_question: Lokalitaet bei k=3 weiter verfolgen (Paar-Hindernis zweier Ableitungen als Lemma fuer q=4 formulieren)?
  Formel: keine; Vorhersage: keine; Tabellenwert: entfaellt (kein CA). Fuer Nr. 358 keine Empfehlung (siehe §8).
```
