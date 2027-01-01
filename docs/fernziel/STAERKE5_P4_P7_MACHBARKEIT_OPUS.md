# Stärke 5 – (P4) bei p = 7: Machbarkeit der Methode aus Satz P5

**Ergebnis zuerst.** Die Methode aus Satz P5 (Nachtrag 433) lässt sich auf p = 7 nicht übertragen, auch nicht nach allen Reduktionen, die das Repo hergibt. Der Aufwand liegt bei rund **1,5·10¹⁰ CPU-Stunden**. Die Richtgröße von 20 CPU-Stunden wird damit um den Faktor 7·10⁸ überschritten. Schon eine einzelne Paarklasse kostet etwa **1,7·10⁴ CPU-Stunden**. Eine vollständige Teilrechnung an einer Klasse ist deshalb in dieser Sitzung unmöglich. Stattdessen habe ich die Suchbäume an 36 Paarklassen aus 18 Typen vermessen (Knuth-Schätzer, am p = 5-Lauf geeicht). Das Hindernis ist strukturell und hängt nicht am Programm: Je Paarklasse gibt es rund **1,4·10¹²** verträgliche Teilbögen aus 9 Elementen. Der Widerspruch tritt frühestens bei 11 Elementen auf. Die Zahl ist vom Spreizungstyp praktisch unabhängig (1,45–1,48·10¹² in allen 36 Klassen). Keine der vorhandenen Reduktionen (D34, Korollar 26, Satz AA, Hall- und André-Vorfilter) greift vor dieser Tiefe. Kleinste vielversprechende Alternative: ein Tangenten- bzw. Segre-Argument für Pseudo-Bögen mit Bruck-Ergänzung (§6). Rechnerisch bleibt nur ein Teilfall mit Symmetrie. (P4) bei p = 7 bleibt offen (V).

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| Datenquelle: Royle-Katalog `catalogue49.txt` (1347 Spreizungen, im Repo, SHA geprüft); Automorphismengruppen selbst berechnet, **alle 1347 \|G\| und Geradenbahnen stimmen mit den Originalangaben überein** | N (eigene Rechnung, Abgleich mit `metadata.jsonl`) | PG(3, 7) |
| Paarklassen (Bahnen von Aut(S) auf Paaren fehlender Geraden): **853 048** gesamt, davon 1 desarguessch, 11 Hall, 195 übrige André, 469 175 aus den 383 Typen mit trivialer Gruppe | N | q = 49 |
| Lift-Suche je Paarklasse: **1,46·10¹²** Knoten (Spanne 1,45–1,48·10¹² über 36 Klassen, 18 Typen; stabil gegen Startwert und Achsenwahl); Durchsatz 2,3·10⁴ Knoten/s ⇒ **≈ 1,7·10⁴ CPU-h je Klasse** | N (Knuth-Schätzer, je 1000 Proben) | q = 49 |
| Gesamtaufwand des Volllaufs **≈ 1,5·10¹⁰ CPU-h**; nur André-Typen (195 Klassen) ≈ 3,4·10⁶ CPU-h | H aus den beiden Zeilen davor | q = 49 |
| Eichung: Knuth-Schätzer trifft bei p = 5 die exakten Knotenzahlen aus P5 auf ±1 % (20 nichtdesarguessche Klassen); eigene Suche reproduziert die P5-Knotenzahlen **exakt** (21 Klassen) | N | q = 25 |
| Positivkontrolle p = 7: Pseudo-Kegelschnitt (49 Elemente) wird von den Lift-Bedingungen nicht verworfen (Pfad bis Tiefe 45); 20/20 gestörte Werte verworfen | N | q = 49 |
| D34-Filter (≥ 35 gemeinsame Komponenten mit einer regulären Spreizung): trifft **nur** die reguläre (50) und die Hall-Spreizung (42); alle anderen 1345 Typen ≤ 34 | N (alle 1347, alle 21 Teilkörper) | q = 49 |
| Korollar 26, Satz AA, W0/K1/K2, Hall-Vorfilter senken den Aufwand nicht merklich (§4) | H | q = 49 |
| Die Hürde ist intrinsisch: jede vollständige Rückverfolgungssuche muss die ~10¹² verträglichen 9-Teilbögen je Klasse einzeln widerlegen | H (Heuristik, gestützt durch N: Tiefenprofil) | q = 49 |
| (P4) bei p = 7; „jeder 49-Pseudo-Bogen in PG(5, 7) hat eine desarguessche Projektion“ | V (offen) | q = 49 |

**Lesestand.** main @ `10515b7` (nach #947). Gelesen: STATUS, AGENTS, RULES, ANSAETZE (STAERKE5-Zeilen), [P4 bei p = 5](STAERKE5_P4_P5_OPUS.md) ganz, [Katalog](KATALOG_SPREIZUNGEN_49_DOT.md) ganz, THEOREMS Nr. 432, 456–468. Skripte: `scripts/fernziel/staerke5_p4_p5_opus/` (Lift-Code wiederverwendet), `scripts/fernziel/katalog_spreizungen_49_dot/` (Daten).

H = hergeleitet, N = nachgerechnet, Ü = übernommen, V = vermutet/offen. Keine Fremdgegenlese. RUN_LOG, THEOREMS und STATUS sind nicht angefasst.

## 1. Aufgabe und Methode (Ü aus P5)

Das Lift-Problem aus [P5 §4](STAERKE5_P4_P5_OPUS.md): Gegeben ist eine Spreizung S von PG(3, 7) ohne zwei Geraden {i, j}. Drei weitere Geraden werden ∞ = E₂, 0 = E₁ und I = Δ. Die übrigen 45 Geraden sind Graphen A_t. Gesucht sind B_t ∈ M₂(F₇) (2401 Werte), so dass {E₁, E₂, E₃, Δ, (x, A_t x, B_t x)} ein 49-Pseudo-Bogen in PG(5, 7) ist. Jede Bedingung hat die Form B_t ∉ M + S₀, wobei S₀ die 385 singulären Matrizen sind. Satz P7 wäre: Keine nichtdesarguessche Paarklasse hat einen Lift. Daraus folgt (P4) bei p = 7 wie in P5 §3, und mit Nr. 468 folgt, dass es keinen additiven (51, 49⁵, 47)-Code gibt.

## 2. Datenquelle und Paarklassen (N)

- **Spreizungen.** `scripts/fernziel/katalog_spreizungen_49_dot/catalogue49.txt` (Royle, Mathon–Royle 1995; Ü für die Vollständigkeit). Die Zeilenform y = xA wird als A^T in die Spaltenkonvention von `spreads.c` übernommen.
- **Automorphismengruppen.** `lift7 gruppen` bildet das Basistripel (∞, 0, erste Matrix) auf alle geordneten Tripel ab. Vorfilter ist eine Paarinvariante (Histogramm der Skalarklassen, d. h. der Reguli durch das Paar). Danach werden alle 336 PGL(2, 7)-Konjugationen getestet. \|G\| ist die Zahl der Treffer. Ergebnis: **1347/1347 Gruppenordnungen und Bahnlängen auf den 50 Geraden gleich den Feldern `group` und `orbits` in `metadata.jsonl`**. Laufzeit 42 s für alle Typen.
- **Paarklassen.** Bahnen von G auf den C(50, 2) = 1225 Paaren. Gesamt 853 048. Einzelwerte: regulär 1, Hall (972) 11, Dickson (965) 13, Zassenhaus (967) 9, André 971/969/950/970/954: 48/44/25/27/38, Typ 1: 68, Typ 2a/2b: 19. Die 383 Typen mit \|G\| = 1 haben je 1225 Klassen, zusammen 469 175. Typen mit \|G\| ≤ 2 stellen 748 353 Klassen, also 88 %.
- **Vergleich p = 5:** 21 Typen, 236 nichtdesarguessche Klassen. Bei p = 7 ist die Zahl der Klassen 3600-mal größer.

## 3. Aufwand der Lift-Suche (N)

**Programm.** `lift7.c`: dieselbe MRV-Suche mit Vorwärtsprüfung wie `spreads.c`, auf 2401-Bit-Mengen. Dazu der Knuth-Schätzer: Zufallspfade durch den MRV-Baum, geschätzt wird die Summe der Verzweigungsprodukte.

**Eichung an p = 5.** Die 21 P5-Normalformen (erste Paarklasse je Typ) werden aus `spreads.c` neu erzeugt.
- Exakte Suche: Die Knotenzahlen sind **identisch** mit `staerke5_p4_p5_opus/referenz_teil.txt` (21/21; z. B. 778 246).
- Knuth-Schätzer mit 2000 Proben: 7,75–7,84·10⁵ bei exakt 7,76–7,83·10⁵ (±1 %). Ausnahme ist die desarguessche Klasse: 4,3·10⁶ geschätzt gegen 3,1·10⁶ exakt. Dort gibt es Lösungen, und die Verteilung hat einen schweren Rand.

**p = 7, Tiefenprofil** (Typ 1, Paar (0, 1), 1000 Proben; geschätzte Zahl der Knoten je Tiefe d = Zahl der gesetzten B_t):

| d | 1 | 2 | 3 | 4 | 5 | 6 | ≥ 7 |
|---|---|---|---|---|---|---|---|
| Knoten | 1,41·10³ | 1,11·10⁶ | 3,92·10⁸ | 4,74·10¹⁰ | **1,41·10¹²** | ~10¹⁰ | nicht beobachtet |
| mittlere Verzweigung | 1410 | 787 | 353 | 121 | 29,7 | ≈ 0,006 | – |

- Fast alle Proben enden bei d = 5. Bei d = 6 enden 0,1–1,3 % der Proben, in keiner von über 36 000 Proben wurde d = 7 erreicht. Die Tiefensuche mit 2·10⁶ Knoten kommt ebenfalls nur bis d = 6.
- Teilbögen aus 10 Elementen mit nichtdesarguesscher Projektion gibt es also. Bei p = 5 endete die Suche bei 9 Elementen.
- Die Verzweigungen folgen grob der Unabhängigkeitsheuristik 2401·ρ^(3+3d+C(d,2)) mit ρ = 2016/2401: 1421, 847, 420, 176, 62.

**Stichprobe über Typen** (erste und letzte Paarbahn, je 1000 Proben, Startwert 1): regulär 973, Hall 972, Dickson 965, Zassenhaus 967, André 971, 969, 950, 970, 954, dazu 1, 2a, 7, 129a, 268a, 397, 851 (\|G\| = 1) sowie 8 und 317a (\|G\| = 2). Das sind 36 Klassen. **Alle Schätzungen liegen zwischen 1,45·10¹² und 1,48·10¹².** Stabilität (Typ 1, Paar (0, 1)): Drei Startwerte ergeben 1,46/1,46/1,46·10¹². Die Achsenwahlen (2, 3, 4), (10, 20, 30) und (47, 48, 49) ergeben ebenfalls je 1,46·10¹². Die oberen Ebenen des Baums sehen den Typ nicht. Auch die reguläre Klasse, die Lifts hat, ist dort nicht zu unterscheiden.

**Durchsatz.** 2,33·10⁴ Knoten/s (Tiefensuche, 2·10⁶ Knoten in 86 s, ein Kern Xeon 2,3 GHz). Bei p = 5 sind es rund 5·10⁵ Knoten/s: Die Bitmengen sind 3,8-mal so lang, die Tiefe ist größer.

**Aufwand (H aus N):**

| Umfang | Klassen | Knoten | CPU-h |
|---|---|---|---|
| eine Paarklasse | 1 | 1,46·10¹² | 1,7·10⁴ |
| André ohne Hall und regulär | 195 | 2,8·10¹⁴ | 3,4·10⁶ |
| alle nichtdesarguesschen ohne Hall | 853 036 | 1,25·10¹⁸ | **1,5·10¹⁰** |
| zum Vergleich p = 5 (P5) | 236 | 1,9·10⁸ | 0,1 |

Selbst eine 10³-fache Beschleunigung ändert das Urteil nicht. Sie ist ohnehin nicht belegt (§5). Für den Volllauf blieben 1,5·10⁷ CPU-h, für André allein 3400 CPU-h.

## 4. Reduktionen (H, N wo angegeben)

1. **D34 (Nr. 459) als Typfilter.** Im Code-Kontext teilt jeder Zweierquotient höchstens 34 Komponenten mit jeder regulären Spreizung. `lift7 regulaer` berechnet max \|S ∩ R\| über alle regulären R. Jede solche R mit \|S ∩ R\| ≥ 3 enthält ein Tripel von S. Nach Normierung ist R = {∞} ∪ F mit einem der **21** Teilkörper F von M₂(F₇).
   - Ergebnis (N, alle 1347): Verteilung 8:5, 9:46, 10:386, 11:302, 12:247, 13:90, 14:98, 15:38, 16:35, 17:6, 18:60, 19:2, 20:3, 21:1, 22:9, 24:2, 26:10, 30:2, 34:3, 42:1, 50:1.
   - Über 34 liegen nur Hall (42) und regulär (50). Hall ist durch Nr. 432 ohnehin erledigt. **Gewinn: 11 von 853 047 Klassen.**
   - Nebenbefund: Genau drei Typen erreichen 34. Das passt zu „\|S ∩ R\| ∈ [31, 34] ⇒ zwei disjunkte Reguluswechsel“ (Nr. 459).
2. **Korollar 26 (Nr. 461).** Es beschränkt die Zahl der K-linearen Komponenten: alle oder ≤ 25. Im Lift wird das erst wirksam, wenn ≥ 26 Komponenten gesetzt sind. Die Suche endet aber bei d ≤ 6. **Kein Gewinn.**
3. **Satz AA (Nr. 467).** Er ist eine Aussage über alle 49 Sterne einer Fastebene des Codes, nicht über einen einzelnen Pseudo-Bogen mit fester Projektion. Kein Filter auf (S, Paar) und keiner im Lift.
4. **W0/K1/K2 und der Hall-Vorfilter (Nr. 463, 467).** Sie sind notwendige Bedingungen der DL-Paarsuche, also über Sternmarkierungen, in einem anderen Suchraum. Auf das Lift-Problem übertragen wären es bestenfalls Filter auf (S, Paar). Ein solcher Filter streicht Klassen, senkt aber nicht die Kosten je Klasse. Um 20 CPU-h zu erreichen, dürften höchstens 10⁻³ Klassen übrig bleiben, also weniger als eine.
5. **Teilstrategie André bzw. subregulär zuerst.** 195 André-Klassen (ohne Hall) kosten 3,4·10⁶ CPU-h. Die höchstens 20 subregulären Typen (Nr. 459) haben dieselbe Größenordnung. Die Teilstrategie scheitert also schon an einer einzigen Klasse.
6. **Symmetrie.** Aut(S) ist über die Paare schon ausgenutzt. Die Wahl von E₁, E₂, Δ ist frei, ändert aber nichts (gemessen: drei Achsenwahlen, gleiche Baumgröße). Nach der Normierung in P5 §4 bleibt keine Restgruppe. Eine geordnete Wahl von E₃ als „kleinste“ Projektion des Bogens streicht keine Klasse.
7. **Zweiseitige Variante.** Die Projektion an E₂ ist {B_t} ∪ {0, ∞, I}, ebenfalls eine Teilspreizung mit Defekt 2. Man könnte die B-Menge deshalb aus dem Katalog nehmen statt aus 2401 Werten je Variable. Die Zahl der normierten B-Mengen je A-Klasse ist aber Σ_T′ 1225 · 48·47·46 · 336/\|G_T′\| ≈ 2,9·10¹³, also größer als der Baum selbst. **Kein Gewinn.**

## 5. Warum die Hürde intrinsisch ist (H, heuristisch; V)

Jede vollständige Rückverfolgungssuche muss jede verträgliche Teilbelegung an ihrem Rand einzeln verwerfen. Eine Teilbelegung von d Graphen ist ein Teilbogen aus d + 4 Elementen, dessen Projektion an E₃ in S liegt.

- **Zählung.** Nach der Unabhängigkeitsheuristik gibt es bei d = 5 für jede Wahl der fünf Graphen 2401⁵ · ρ^55 ≈ 5·10¹² solcher Teilbögen. Gemessen wurden 1,4·10¹² auf dem MRV-Pfad.
- **Was die Technik ändert.** Ein schnellerer Knoten oder stärkere Konsistenz entlang der Kanten kann höchstens die letzte Ebene (d = 5 → 6) einsparen. Das ist ein Faktor ≤ 30, denn die 4,7·10¹⁰ Knoten bei d = 4 bleiben.
- **Bogenkonsistenz.** Eine Abschätzung für d = 4 (Bereiche ≈ 60, Paardichte ρ⁷ ≈ 0,3) ergibt: Kaum ein Wert verliert alle Partner.
- **Folgerung.** Nötig wäre ein Argument, das die Projektion als Ganzes benutzt statt Teilbögen aufzuzählen. Bei p = 5 reichte die Aufzählung, weil der Baum nur 7,8·10⁵ Knoten hatte.

**Kontext (Ü, nicht nachgelesen).** Nach der Literaturübersicht in [P5 §1](STAERKE5_P4_P5_OPUS.md) (Pavese–Santonastaso, arXiv:2602.23130) gibt es für q ≥ hk + 1 nichtdesarguessche Pseudo-Bögen P_{h,k,q}. Bei h = 2, k = 3 schließt das q = 7 ein. Kleine nichtklassische Teilbögen sind in PG(5, 7) also zu erwarten. Das passt zu den gefundenen 10-Element-Teillifts. Ein Hindernis bei wenigen Elementen, das allein aus Teilbögen kommt, ist deshalb unwahrscheinlich. Die Frage ist eng verwandt mit der offenen Klassifikation der Pseudo-Ovale in PG(5, q), q ungerade (vgl. ANSAETZE `STAERKE5-Z2-Q49`, Satz Ä).

## 6. Kleinste vielversprechende Alternative (V)

1. **Theorie: Tangentenlemma für Pseudo-Bögen mit Bruck-Ergänzung.** An jedem Element E des 49-Pseudo-Bogens liefern die zwei fehlenden Geraden der Bruck-Ergänzung zwei „Tangenten“-3-Räume. Im desarguesschen Fall sind das die Tangenten des q-Bogens in PG(2, 49). Segres Lemma macht daraus den Kegelschnitt.
   - Zu suchen ist eine Produkt- oder Zählidentität über F₇ (6×6-Determinanten an Dreiecken des Bogens), die nur von (S, Paar) und den Tangenten abhängt.
   - Wenn es sie gibt, kostet der Filter je Klasse O(1). Der Test über 853 048 Klassen dauert dann Minuten.
   - Prüfstein vor jeder Rechnung: Die Identität muss bei p = 3 und p = 5 mit P5 übereinstimmen. Das heißt: Sie gilt an der desarguesschen Klasse und verbietet alle 236 nichtdesarguesschen (P5 liefert diese Kontrolle).
   - Das ist die kleinste Stelle, an der ein Fortschritt das Fernziel direkt trägt.
2. **Rechnung, Teilfall mit Symmetrie.** Pseudo-Bögen, die eine Kollineation der Ordnung m > 1 mit Fixelement E₃ zulassen, haben nur 45/m freie B-Variablen, und jede Zuweisung erzeugt m Komponenten auf einmal. Die Heuristik aus §5 gibt für m = 2 schon bei drei Bahnvariablen ≈ 10⁴ Knoten.
   - Machbar, aber nur ein Teilbefund: Der hypothetische Code muss keine Symmetrie haben.
   - Nutzen: Eine Datenreihe, ob es symmetrische nichtklassische 49-Pseudo-Bögen gibt. Gäbe es einen, wäre (P4) bei p = 7 widerlegt.
3. **Nicht empfohlen:** SAT/ILP auf einer Klasse. Die 10¹² Randbelegungen sind eine untere Schranke nur für Rückverfolgung; Klausellernen könnte kürzere Widerlegungen finden. Das Repo hat aber schlechte Erfahrung bei kleineren Instanzen (ANSAETZE `STAERKE5-Z2-SAT`: Ordnung 25, 6 min ohne Ergebnis).

**Vorschlag:** Punkt 1 als nächster Theorieauftrag, Punkt 2 nur als Datenlieferung nebenbei. Einen Volllauf der Lift-Suche (Shards) habe ich nicht vorbereitet, weil er nicht machbar ist. Die Shard-Fähigkeit wäre trivial (Paarklassenliste aus `lift7 gruppen`/`paare`), hilft aber bei 1,5·10¹⁰ CPU-h nicht.

## 7. Grenzen

- Alle Aufwandszahlen sind Schätzungen. Belastbar sind sie, weil der Schätzer bei p = 5 auf ±1 % geeicht ist und bei p = 7 über Startwerte, Achsen und Typen stabil bleibt. Eine exakte Knotenzahl bei p = 7 gibt es nicht.
- Der Durchsatz ist einmal gemessen, ohne Optimierung. Das Urteil hängt daran erst bei einem Faktor über 10⁸.
- Eine unabhängige Zweitimplementierung der Lift-Bedingungen fehlt. Geprüft ist die Implementierung durch (i) identische Knotenzahlen mit P5 bei p = 5, (ii) die Positivkontrolle am Pseudo-Kegelschnitt (unabhängige Rangprüfung aller 18 424 Tripel) und (iii) die Negativkontrolle.
- §5 und §6 sind Heuristik bzw. Vorschlag, kein Beweis.

## 8. Reproduktion

```bash
sh scripts/fernziel/staerke5_p4_p7_opus/run_all.sh --teil
```

```bash
sh scripts/fernziel/staerke5_p4_p7_opus/run_all.sh
```

`--teil` braucht ca. 1 min und vergleicht mit `referenz_teil.txt`. Es rechnet die Gruppen und D34 für 12 Typen, die Kegelschnitt-Kontrolle, die p = 5-Eichung (3 exakt, 21 Knuth) und den Knuth-Schätzer an 4 Klassen mit je 200 Proben. Der volle Lauf braucht ca. 24 min und vergleicht mit `referenz.txt`. Er rechnet alle 1347 Gruppen und D34-Werte, erzeugt die p = 5-Normalformen neu aus `spreads.c`, bestimmt die Knotenzahlen aller 21 Klassen exakt und gleicht sie mit P5 ab. Dazu kommen die Stabilitätsläufe und die 36 Klassen mit je 1000 Proben.

Voraussetzungen: gcc, python3 (nur Standardbibliothek). Die Ausgaben sind deterministisch und enthalten keine Zeiten. `SHA256SUMS` deckt alle Dateien des Ordners ab. Der Katalog wird über die `SHA256SUMS` seines eigenen Ordners geprüft.

Dateien: `lift7.c` (Gruppen, Paarbahnen, D34-Nähe, Lift-Suche, Knuth-Schätzer, Kontrollen), `vergleich_meta.py`, `p5_gm.txt` (P5-Normalformen zur Eichung), `run_all.sh`, `referenz.txt`, `referenz_teil.txt`, `SHA256SUMS`. Insgesamt hat diese Sitzung rund 1 CPU-Stunde gerechnet, die Abbruchgrenze lag bei 4 CPU-Stunden.
