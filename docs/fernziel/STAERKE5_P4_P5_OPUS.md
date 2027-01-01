# Stärke 5 – (P4) bei p = 5 (q = 25)

**Ergebnis zuerst.** (P4) gilt bei p = 5, und zwar in der stärksten Form: **In jedem additiven [26, 4, 23]₂₅-MDS-Code sind alle 325 Zweierquotienten regulär.** Ein Gegenbeispiel gibt es nicht. Die vollständige Aufzählung lief über die 25-Pseudo-Bögen in PG(5, 5), nicht über die Normalformen des [26, 4]-Codes. Sie braucht 6 Minuten auf einem Kern. Bewiesen wird damit: Kein 25-Pseudo-Bogen in PG(5, 5) hat eine nichtdesarguessche Projektion. Daraus folgt mit der Reduktion aus [Körperblock-Kern §4](STAERKE5_KOERPERBLOCK_KERN_OPUS.md): **Es gibt keinen additiven (27, 25⁵, 23)-Code.** Die Abbruchregel greift nicht, weil der Versuch vollständig ist. Die Hürde für p = 7 steht in §7.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| Spreizungen von PG(3, 5): genau **21** Typen unter PGL(4, 5), Massenformel Σ 15600·120/\|Aut\| = 451 480 erfüllt; 1 desarguessch (\|Aut\| = 187 200), 20 nicht | N; Ü (Czerwinski–Oakden 1992: 21 Translationsebenen der Ordnung 25, nicht nachgelesen) | q = 25 |
| **Satz P5:** Jeder 25-Pseudo-Bogen in PG(5, 5) hat an jedem seiner Elemente eine Projektion, deren (eindeutige) Bruck-Ergänzung desarguessch ist | N (vollständig: 236 Paarklassen, 0 Lifts) + H (Vollständigkeit der Normalform, §4) | q = 25 |
| **(P4) bei p = 5:** Jeder additive [26, 4, 23]₂₅-Code hat nur reguläre Zweierquotienten (alle 325) | H aus Satz P5 | q = 25 |
| **Kein additiver (27, 25⁵, 23)-Code** | H aus (P4) + Reduktion Körperblock-Kern §4 (H, nicht gegengelesen) | q = 25 |
| Jeder additive [26, 4, 23]₂₅-Code ist äquivalent zum (doppelt erweiterten) RS-Code; jedes Pseudo-Oval und jeder 25-Pseudo-Bogen in PG(5, 5) liegt in einem Pseudo-Kegelschnitt; es gibt keinen additiven [27, 4, 24]₂₅-Code | H aus Satz P5 + Ü (Ball–Gamboa–Lavrauw Satz 13; Segre; Penttila–Van de Voorde Kor. 20 als zweiter Weg) | q = 25 |
| Kontrolle p = 3: 12 normierte Spreizmengen, 2 Typen (desarguessch, Hall); Hall: 0 Lifts; desarguessch: 2 Lifts, alle Projektionen desarguessch. Stimmt mit Penttila–Van de Voorde §6 und mit den 126 Normalformen aus Nachtrag 429 überein | N; Ü | q = 9 |
| Formelprüfung: Tripel-, E2- und E3-Bedingung des Lifts gegen den 6×6-Rang, 19 054 + 20 000 Zufallsproben, 0 Abweichungen | N | p = 3, 5 |
| Bekannte nichtklassische additive MDS-Codes über F₂₅: nur Dimension 3 ((14, 25³, 12), BGL §8) und Familien der Länge ≤ 12; kein nichtklassisches Beispiel der Länge ≥ 26 in der Literatur gefunden | Ü | q = 25 |
| p = 7 mit derselben Methode | V (nicht gerechnet), §7 | q = 49 |

**Lesestand.** main @ `5b26f4e` (nach #941). Gelesen: STATUS, AGENTS, RULES §5, FELD; [Körperblock-Kern](STAERKE5_KOERPERBLOCK_KERN_OPUS.md) ganz; `scripts/fernziel/staerke5_koerperblock_kern_opus/` (Aufbau von `run_all.sh`). Extern im Original gelesen: Penttila–Van de Voorde, Ball–Gamboa–Lavrauw, Adriaensen–Ball, Pavese–Santonastaso, Bhagat–Yadav, Li–Wang–Wu (Stellen in §1). Ball–Lavrauw–Popatia nur über die Zitate im Körperblock-Kern.

H = hergeleitet, N = nachgerechnet, Ü = übernommen, V = vermutet/offen. Keine Fremdgegenlese, keine unabhängige Zweitimplementierung. RUN_LOG, THEOREMS und STATUS sind nicht angefasst.

## 1. Literatur (Ü)

Sprechweise: Ein additiver [n, k]-MDS-Code über F_{q^h}, F_q-linear, ist ein Bogen aus n (h−1)-Räumen in PG(kh−1, q), je k davon spannen auf (Pseudo-Bogen). Hier h = 2, q = p = 5: Geraden in PG(7, 5) (k = 4) bzw. PG(5, 5) (k = 3).

1. **Penttila–Van de Voorde**, *Extending pseudo-arcs in odd characteristic*, Finite Fields Appl. 22 (2013) 101–113, [arXiv:1512.04826](https://arxiv.org/abs/1512.04826).
   - Hauptsatz bzw. Korollar 20: Ein Pseudo-Bogen in PG(3n−1, q), q ungerade, mit mehr als m′₂(qⁿ) Elementen, von dem **eine** Projektion sich zu einer desarguesschen Spreizung ergänzt, liegt in einem Pseudo-Kegelschnitt. Hier n = 2: m′₂(25) ≤ 24, weil nach Segre jeder 25-Bogen in PG(2, 25) in einem Kegelschnitt liegt.
   - §6 (Rechnung): Jeder 9-Pseudo-Bogen in PG(5, 3) liegt in einem Pseudo-Oval; die Hall-Projektion kommt nicht vor.
   - Satz 7 dort = Casse–Thas–Wild, Simon Stevin 59 (1985): Pseudo-Ovale mit einer regulären Projektion in ungerader Charakteristik.
   - Eine Aussage über **nichtdesarguessche** Projektionen bei q = 25 steht dort nicht. Genau diese Lücke schließt Satz P5.
2. **Ball–Gamboa–Lavrauw**, *On additive MDS codes over small fields*, Adv. Math. Commun. 17(4) (2023) 828–844, [arXiv:2012.06183](https://arxiv.org/abs/2012.06183).
   - Satz 13: Ein Bogen aus mindestens q + k Geraden in PG(2k−1, q), der eine (k+1)-Teilmenge S enthält, für die alle Projektionen aus (k−2)-Teilmengen von S desarguessch sind, ist desarguessch (der Code ist F_{q²}-linear bis auf Äquivalenz). Satz 14: Folgerungen für kleine q.
   - Klassifikation über F₄, F₈, F₉ (Tabelle 3: Geradenbögen in PG(5, 3)); längster nichtlinearer Code über F₉: (8, 9³, 6).
   - §8: ein additiver (14, 25³, 12)-Code, nicht PΓL-äquivalent zu einem linearen (Masterarbeit Gamboa 2020). Die Autoren schreiben dort, dass sie die Teilspreizungen von PG(3, 5) und die längsten Geradenbögen in PG(5, 5) **nicht** klassifizieren konnten.
3. **Adriaensen–Ball**, *On additive MDS codes with linear projections*, Finite Fields Appl. 91 (2023) 102255, [arXiv:2209.09767](https://arxiv.org/abs/2209.09767). Satz 1.2/5.7: k > 3, disjunkte A, B mit |A| + |B| ≤ k − 2, lineare Projektionen, n > q + k ⇒ linear. Ergebnis 4.2 für k = 3.
4. **Ball–Lavrauw–Popatia**, [arXiv:2406.08916](https://arxiv.org/abs/2406.08916): Griesmer-artige Schranken, fraktionale MDS-Codes (Sätze 9, 14, 15, 23 nach Körperblock-Kern). Keine Klassifikation bei q = 25.
5. **Pavese–Santonastaso**, [arXiv:2602.23130](https://arxiv.org/abs/2602.23130): Familie nichtdesarguesscher Pseudo-Bögen P_{h,k,q} der Größe |Λ| + q + 1, nur für q ≥ hk + 1. Bei h = 2, k = 4 heißt das q ≥ 9, also nicht q = 5. Vorher waren nichtdesarguessche Pseudo-Bögen nur für (q, h) ∈ {(2,2), (2,3), (3,2), (4,2)} bekannt (ihre Einleitung).
6. Twisted-RS-artige additive Codes: Bhagat–Yadav [arXiv:2612.45363](https://arxiv.org/abs/2612.45363), Bhagat–Yadav–Sarma [arXiv:2608.18904](https://arxiv.org/abs/2608.18904), Li–Wang–Wu [arXiv:2610.35105](https://arxiv.org/abs/2610.35105). Die Längen über F₂₅/F₅ liegen bei ≤ |B_{p,2}| + 2 = 12, weit unter 26.
7. Klassisch: Segre ((q+1)-Bögen in PG(2, q) und PG(3, q), q ungerade, sind Kegelschnitte bzw. Normkurven); Ball (2012) bzw. Ball–De Beule: lineare MDS-Vermutung für k ≤ p bzw. k ≤ 2p − 2. Czerwinski–Oakden, J. Combin. Theory Ser. A 59 (1992): 21 Translationsebenen der Ordnung 25 (nicht nachgelesen; unsere Zählung ergibt dieselbe Zahl).

**Antwort auf die Frage nach q = 25.** Nichtklassische additive MDS-Codes über F₂₅ sind nur in Dimension 3 bekannt (Länge 14) und in Familien bis Länge 12. Für [26, 4] oder 25-Pseudo-Bögen in PG(5, 5) habe ich kein nichtklassisches Beispiel und keine Klassifikation gefunden. Satz P5 zeigt, dass es keines gibt.

## 2. Suchraum der Normalform (N)

Normalform wie bei p = 3: vier Achsen von F₅⁸, die fünfte Komponente als Diagonale, die übrigen 21 als Graphen (I, A, B, C) mit A, B, C ∈ GL₂(5) (`suchraum.c`).

- Kandidatenmatrizen (M und M − I invertierbar): 365. Mit den fünf Ankern verträgliche Graphen: **20 523 480** (exakt).
- Paardichte (2·10⁶ Stichproben, fester Startwert): 0,04983, also rund **1,05·10¹³** verträgliche Paare. Gesucht wären 21-Cliquen darin, dazu Vierer- und höhere Bedingungen.
- Kontrollgröße: Der RS-Code allein hat 7 893 600 · 480 / 748 800 = **5060** Normalformen (p = 3: 126, reproduziert).

Direkte Aufzählung: Schon der Paargraph hat 10¹³ Kanten. Das liegt um Größenordnungen über 4 CPU-Stunden. Ich bin deshalb eine Stufe tiefer gegangen: auf die Quotienten (§3). Dort ist der Raum klein genug für eine vollständige Rechnung.

## 3. Reduktion auf Pseudo-Bögen in PG(5, 5) (H)

Sei C ein additiver [26, 4, 23]₂₅-Code, also 26 Geraden L_i in PG(7, 5), je vier spannen auf.

- Der Quotient an L_u ist K_u: 25 Geraden in F₅⁸/L_u ≅ F₅⁶, je drei spannen auf (25-Pseudo-Bogen in PG(5, 5)).
- Der Zweierquotient an {u, v} ist die Projektion von K_u am Bild von L_v: 24 paarweise komplementäre Geraden in F₅⁴, also eine Teilspreizung mit Defekt 2. Nach Bruck ergänzt sie sich eindeutig zu einer Spreizung (Defekt δ < √q + 1). „Regulär“ heißt: Diese Ergänzung ist desarguessch.

Also: **Satz P5 ⇒ (P4) bei p = 5, für alle 325 Paare.** Umgekehrt sind die 25-Pseudo-Bögen in PG(5, 5) der natürliche Ort, an dem ein Gegenbeispiel zu (P4) leben müsste.

## 4. Normalform des Gegenbeispiels und Vollständigkeit (H)

Angenommen, K ist ein 25-Pseudo-Bogen in F₅⁶ = V ⊕ V ⊕ V (V = F₅²), und die Projektion an E₃ ∈ K ergänzt sich zu einer nichtdesarguesschen Spreizung S.

1. Wähle drei weitere Elemente E₁, E₂, Δ. Je drei Elemente von K sind direkt. Also gibt es Koordinaten mit E₁ = (x, 0, 0), E₂ = (0, x, 0), E₃ = (0, 0, x) und Δ = (x, x, x). Jedes andere Element X ist komplementär zu E₂ ⊕ E₃, also X = {(x, A x, B x)}.
2. Die Projektion an E₃ ist dann {∞ = E₂, 0 = E₁, I = Δ} ∪ {A_t}: eine normierte Teilspreizungsmenge P = S ohne zwei Geraden.
3. Unter PGL(4, 5) lässt sich S auf einen der 20 Vertreter abbilden und das Paar fehlender Geraden auf einen Bahnvertreter unter Aut(S). Die drei Geraden, die E₁, E₂, Δ werden, darf man frei wählen (wir nehmen die ersten drei des Vertreters). Die Koordinatenwechsel, die ∞, 0, I festhalten, sind diag(g, g). Sie lassen sich zu diag(g, g, g) auf F₅⁶ fortsetzen und erhalten die Form aus 1.
4. Also ist jedes solche K äquivalent zu einer Lösung des folgenden Lift-Problems für einen der 236 Paarvertreter: Gegeben sind A_t (21 Graphen). Gesucht sind B_t ∈ M₂(F₅) so, dass je drei Elemente von {E₁, E₂, E₃, Δ, (x, A_t x, B_t x)} F₅⁶ aufspannen. Tripel mit E₃ sind durch P schon erfüllt. Alle anderen Bedingungen haben die Form B_t ∉ M + S₀ (S₀ = singuläre 2×2-Matrizen):
   - mit E₂: M = B_s;
   - Tripel (r, s, t), E₁ und Δ eingeschlossen (A = B = 0 bzw. A = B = I): M = B_r + (B_s − B_r)(A_s − A_r)⁻¹(A_t − A_r);
   - einstellig: B_t ∉ S₀, B_t ∉ I + S₀, B_t ∉ A_t + S₀.

   Die Formeln prüft `pruefe_formeln.py` gegen den 6×6-Rang (0 Abweichungen in 39 054 Proben).
5. Ergebnis: **0 Lifts in allen 236 Paarklassen** ⇒ kein K mit nichtdesarguesscher Projektion ⇒ Satz P5.

Die Symmetrie ist nur über das Paar fehlender Geraden ausgenutzt, nicht über die Wahl von E₁, E₂, Δ. Das ist eine Vereinfachung auf Kosten der Laufzeit, keine Lücke.

## 5. Rechnung (N)

`spreads.c` (C, nur Standardbibliothek):

- **Spreizmengen.** Die ersten Spalten einer normierten Spreizmenge bilden eine Permutation von F₅² \ {0}. Spaltenweise exakte Suche: 451 480 normierte Spreizmengen (mit ∞, 0, I).
- **Klassifikation.** Bahnen unter allen geordneten Tripeln × PGL(2, 5)-Konjugation. Das ergibt 21 Typen, und die Massenformel #normiert = (q+1)q(q−1)·|PGL(2,5)|/|Aut| stimmt für jeden Typ. Desargues-Test: Alle Matrizen liegen in einem Körper F₅[N].
- **Aut-Ordnungen in PGL(4, 5):** 48, 144, 72, 1152, 1440, 576, 144, 600, 24, 288, 120, 288, **187 200** (desarguessch), 32, 52, 52, 36, 48, 96, 720, 1920.
- **Paarbahnen je Typ:** 12, 12, 15, 6, 8, 8, 15, 6, 26, 9, 8, 11, **1**, 21, 10, 10, 18, 16, 15, 5, 5. Nichtdesarguessch zusammen 236.
- **Lift-Suche.** MRV mit Bitmengen über die 625 Matrizen. Insgesamt 237 Klassen, 186 512 486 Knoten, 6 min 14 s (ein Kern, Xeon 2,3 GHz).

| Klassen | Lifts | größter Teillift |
|---|---|---|
| 236 nichtdesarguessch | **0** | 5 von 21 Graphen (Teilbogen aus 9 Elementen) |
| 1 desarguessch (Kontrolle) | 2 | 21 von 21; beide Lösungen mit 25/25 desarguesschen Projektionen, Bogeneigenschaft per Rang geprüft |

Die Suche bricht also schon sehr früh ab. Kein nichtdesarguessch projizierender Teilbogen hat mehr als 9 Elemente. Es gibt keine knappen Fälle.

**Kontrolle p = 3** (gleicher Code): 27 Kandidaten, 12 normierte Mengen, 2 Typen (|Aut| 5760 bzw. 1920, Hall), Hall mit 2 Paarklassen und 0 Lifts, desarguessch mit 2 Lifts. Das deckt sich mit Penttila–Van de Voorde §6 und mit (P4) bei p = 3 aus Nachtrag 429.

## 6. Folgerungen (H, mit Ü-Abhängigkeiten)

1. **(P4) bei p = 5** (§3), sogar für alle 325 Paare.
2. **Kein additiver (27, 25⁵, 23)-Code.** Das folgt aus (P4) über die Reduktion in Körperblock-Kern §4: Die Paarbasis D_c ist ein [26, 4]-Code, ein regulärer Dreierschnitt widerspricht Nr. 360/364. Das Ergebnis erbt den Prüfstand dieser Reduktion: H, nicht gegengelesen. Unabhängiger zweiter Weg über Ü: Ein solcher Code sind 27 Geraden in PG(9, 5), je fünf spannen auf. Die Projektion aus drei Elementen a, b, c ist ein Zweierquotient des [26, 4]-Quotienten an a, nach Folgerung 1 also desarguessch. Nach BGL Satz 13 mit k = 5 (27 ≥ q + k = 10) wäre der Code linear. Einen linearen [27, 5]₂₅-MDS-Code gibt es nicht (Ball 2012, k = 5 ≤ p).
3. **Jeder additive [26, 4, 23]₂₅-Code ist linear**, also RS. BGL Satz 13 mit k = 4 (26 ≥ q + k = 9): Alle Zweierquotienten sind desarguessch ⇒ F₂₅-linear bis auf Äquivalenz. Dann folgt RS mit Segre (26-Bögen in PG(3, 25) sind Normkurven).
4. **Pseudo-Bögen in PG(5, 5):** Jeder 25-Pseudo-Bogen und jedes Pseudo-Oval liegt in einem Pseudo-Kegelschnitt. Zwei Wege: (a) BGL Satz 13 mit k = 3 plus Segre; (b) Penttila–Van de Voorde Kor. 20, weil eine Projektion desarguessch ist und 25 > m′₂(25). In der Sprache von Körperblock-Kern §4 gelten damit (PE) und (PO) bei p = 5.
5. **Kein additiver [27, 4, 24]₂₅-Code.** Jeder Zweierquotient wäre eine Teilspreizung aus 25 Geraden, die eine Projektion eines 25-Pseudo-Bogens enthält. Nach Satz P5 und der Eindeutigkeit der Ergänzung wäre er also desarguessch. BGL Satz 13 ergibt dann Linearität, und das widerspricht Ball 2012 (k = 4 ≤ p).

Keine Prioritätsbehauptung: Ob Folgerung 4 (Pseudo-Ovale in PG(5, 5) sind elementar) schon in der Literatur steht, habe ich nicht geprüft. BGL §8 sagt nur, dass die Autoren die Klassifikation nicht durchgeführt haben.

## 7. Grenzen und Hürde für p = 7 (V)

- **Beleg.** Satz P5 ruht auf einer einzigen Implementierung. Zwei Dinge sind eingebaut geprüft: (i) die Massenformel je Typ und (ii) die Lift-Formeln gegen den Rang. Die Gesamtzahl 21 deckt sich mit der Literatur. Eine unabhängige Zweitimplementierung der Lift-Suche fehlt. Das ist die offene Prüfung.
- **p = 7 (das eigentliche Ziel q = 49):** Die Methode skaliert schlecht. PG(3, 7) hat nach Literatur 1347 Spreizungstypen (Mathon–Royle 1995, nicht nachgelesen). Die Paarbahnen wachsen mit C(50, 2)/|Aut|. Der Lift hat 45 Variablen über 7⁴ = 2401 Matrizen. Eine Machbarkeitsschätzung habe ich nicht gerechnet. Außerdem zeigt p = 5 nur, dass (P4) bei kleinem p gilt. Für p = 7 bleibt (P4) offen (V).

## 8. Reproduktion

```bash
sh scripts/fernziel/staerke5_p4_p5_opus/run_all.sh
```

```bash
sh scripts/fernziel/staerke5_p4_p5_opus/run_all.sh --teil
```

Voll: ca. 6–8 min, Vergleich mit `referenz.txt`. `--teil` (ca. 2 min): vollständig p = 3, Suchraum und Klassifikation bei p = 5, je Spreizungstyp nur die erste Paarklasse; Vergleich mit `referenz_teil.txt`. Voraussetzungen: gcc, python3 (nur Standardbibliothek). Die Ausgaben sind deterministisch und enthalten keine Zeiten. `SHA256SUMS` deckt alle Skripte und beide Referenzen ab.

Dateien: `spreads.c` (Spreizungen, Klassifikation, Lift-Suche), `suchraum.c` (§2), `pruefe_formeln.py` (Formelprüfung), `run_all.sh`, `referenz.txt`, `referenz_teil.txt`, `SHA256SUMS`.
