# Dossier: Wann ist ein Netz der Primzahlordnung desarguessch?

21.12.2026 · Opus, Stufe medium · Branch `claude/dossier-netze-prim` · **Literatur- und Ordnungsarbeit, keine neue Mathematik (Belegart C).** Die einzige eigene Beobachtung ist §(d) L1a; sie ist gekennzeichnet und ungeprüft.

**Frage.** Ein hypothetisches `OA(p^t; t, p+2, p)` mit Index 1 (`p` prim, `4 ≤ t ≤ p−2`) hat Zweierschnitte. Das sind Netze der Ordnung `p` mit `p+4−t` Klassen. Unsere Primzahlkette (Nr. 331–339) schließt aus, sobald **ein** Zweierschnitt Teilnetz von `AG(2, p)` ist. Wann ist er das?

## Lesestand und Kennzeichnung

Jede externe Aussage trägt eine Marke:

| Marke | Bedeutung |
|---|---|
| **[V]** | Volltext gelesen, in diesem Lauf oder in einer genannten internen Wache |
| **[A]** | nur Abstract oder bibliografischer Datensatz |
| **[Z]** | zweite Hand; die zitierende Quelle ist genannt und wurde gelesen |
| **[U]** | unverifiziert (Gedächtnis oder Suchauszug ohne geprüften Inhalt) |

Herkunft:
- Diesen Lauf trugen vier Rechercheagenten, je einer für Ebenen, Netze, Kreisgeometrien und Bögen sowie MOLS, dazu zwei eigene Websuchen. Lesbar waren arXiv und `users.monash.edu.au`. Gesperrt waren `msp.org`, `link.springer.com`, ScienceDirect, `cambridge.org` und zbMATH. Klassische Originale (Bruck, Metsch, Lovász–Schrijver, Ho, Hiramine, Steinke) sind deshalb hier nicht im Volltext gelesen.
- Wo eine interne Wache sie gelesen hat, steht das dabei: Bruck 1963 in [LW 324/325](LITERATURWACHE_324_325_CHATGPT.md) §6, Metsch-Abstract in [LW 335](LITERATURWACHE_335_DOT.md) §2.

Abkürzungen:
- KKÖ: Kokkala–Krotov–Östergård.
- ABS: Alderson–Bruen–Silverman.
- PV: Penttila–Van de Voorde.
- LS: Lovász–Schrijver.
- EW: Egan–Wanless.
- BGL: Ball–Gamboa–Lavrauw.
- LKT: Lam–Kolesova–Thiel.
- `N(p, k)`, `R(p, m)`, `K3(p, m)`: wie in [Fable §2.1](R4_MDS_PRIM_FABLE.md).

---

## (a) Landkarte der Reduktionen

```
 OA(p^t; t, p+2, p)  =  Code (p+2, p^t, d),  d = p+3−t
   │  1 Spalte fest
   ▼
 Schicht  (p+1, p^{t−1}, d)
   │  t−3 Spalten fest
   ▼
 Dreierschnitt  (m, p³, m−2),  m = d+2 = p+5−t
   │   t = 4: m = p+1  ⇔  Laguerre-Ebene der Ordnung p
   │   t = 5: m = p    ⇔  Laguerre-Fastebene
   │   t ≥ 6: „Laguerre-artig“ mit m Erzeugenden (OA Stärke 3, Index 1)
   │  1 weitere Spalte fest = Ableitung in einem Punkt
   ▼
 Zweierschnitt  (m−1, p², m−2)  =  Netz der Ordnung p mit k = p+4−t Klassen,
   │                                Defizienz δ = t−3
   │  Vervollständigung (nur für kleines δ)
   ▼
 projektive Ebene der Ordnung p   ──?──►   PG(2, p)
```

Der Rückweg nach oben (Linearität aufsteigen lassen) ist der eigentliche Beweis. Die Kanten im Einzelnen, je mit internem und externem Stand:

| Kante | Richtung | intern | extern |
|---|---|---|---|
| **K1** Code ⇔ OA ⇔ Schichten | – | Begriffe [Fable §2.1](R4_MDS_PRIM_FABLE.md) | Standard; Bruck-Netz ⇔ `(n, 2, q)`-MDS-Code: ABS 2007 §1 [V: Agent, arXiv:math/0507604] |
| **K2** Dreierschnitt ⇔ Laguerre-Geometrie | – | Nr. 317 (Übersetzung), [LW 317](LITERATURWACHE_317_DOT.md) §1 | PV, arXiv:1512.04826, §5: Laguerre-Ebene der Ordnung `n` ⇔ `OA(n³; 3, n+1, n)`, Fastebene ⇔ `OA(n³; 3, n, n)` [V] |
| **K3** Zweierschnitt → Ebene (Einbettung) | abwärts | Nr. 335 (C) nutzt Bruck/Metsch | Bruck 1963 Thm 4.3 + Kor.: Existenz bei `p > p_B(δ−1)`, `p_B(x) = ½x⁴ + x³ + x² + 3x/2` [V: LW 324/325 §6, LW 335 §2]; Eindeutigkeit einer vorhandenen Ergänzung schon bei `p > (δ−1)²` [V: LW 335 §2]; Metsch 1991: Existenz bei `3p > 8δ³ − 18δ² + 8δ + 4` [A: LW 335, Originalabstract]; Koolen–Lv–Markowsky–Park arXiv:2506.04964 Kor. A.1: `p > (8δ³ − 16δ² + 6δ + 2)/3`, etwas schwächer als Metsch, über stark reguläre Graphen [V] |
| **K4** Ebene der Ordnung `p` → `PG(2, p)` | – | – (Annahme in Nr. 335) | **offen** für `p ≥ 11`; siehe §(b) Block E |
| **K5** Netz → desarguessch ohne Ebene | – | Lemma LS (Fable §2.7), Nr. 339 (Zentralisatortest) | Rédei 1970 / LS 1981 / Gács 2003 (Richtungen); Translationsnetze; planare Funktionen; siehe §(b) Block N |
| **K6** desarguessche Ableitung → Dreierschnitt linear (`R(p, m)`) | aufwärts | Nr. 333 (Satz 3/4, Gram-Reinheit), Fable §2.6 (`R(11, ≥ 9)`, `R(13, ≥ 11)` gerechnet) | `m = p+1`: Chen–Kaerlein 1973 [Z: PV Thm 5]; `m = p`, `p ≥ 7`: Steinke 2000 [Z: PV Thm 10]; allgemein Tangentenargument PV Lemma 11 + ABS Kor. 6.6 [V: LW 335 §3]; Bögen auf Kegelschnitten: Segre 1955, Ball–Lavrauw Thm 3 [V] |
| **K7** Dreierschnitte linear → Code linear | aufwärts | Nr. 331 (Hebung aus Schichten in drei Spalten, B) | KKÖ, arXiv:1411.5822, Lemma III.5, Thm III.6 [V]: alle Dreierschnitte linear ⇒ linear, über Primkörpern |
| **K8** Code linear → `n ≤ p+1` | – | in Nr. 333, 337 benutzt | Ball 2012, JEMS 14, Thm 1.1 (`k ≤ p`) [A; V: LW 335] |
| **K9** Abkürzungen ohne Netz | – | Nr. 337: eine lineare Schicht ⇒ Widerspruch; Nr. 338: `p`-Anteil von `Aut` ≤ `p^{t−1}` | ABS 2007 Thm 5.6–7.12 (Linearität von Erweiterungen **linearer** Codes) [V] |
| **Ränder** | – | R2 (Nr. 316), Nr. 322 | `t = 3`: Bush 1952; `t = p−1`: Bespalov, arXiv:2008.13260, Kor. 1 [V]; `t ≥ p`: Bush |

**Wo die Kette reißt.**
- An **K3**, wenn `δ` zu groß für Bruck/Metsch ist: schon `t = 6` braucht `p > 23` bzw. `p ≥ 29`.
- An **K4** immer: Die Ebenenfrage ist offen.
- An **K5** für Netze mit höchstens `(p+1)/2` Klassen grundsätzlich, denn dort gibt es nichtdesarguessche Netze (siehe §(b) N4).
- K6 bis K8 sind im relevanten Bereich weitgehend erledigt, intern und extern.
- **Engpass ist allein die Kante Netz → desarguessch.** Das bestätigen [LW 335](LITERATURWACHE_335_DOT.md) §4 und [Nachtrag 145/146](R3_TQ_ABNAHME_2_CLAUDE.md).

---

## (b) Tabelle: bewiesen / bedingt / offen

### Block N: Netze der Ordnung `p`

| # | Aussage | Status | Fundstelle | Marke |
|---|---|---|---|---|
| N1 | Ein Netz der Ordnung `p` mit einem Teilnetz von `AG(2, p)` aus `≥ (p+1)/2` Klassen ist Teilnetz desselben `AG(2, p)`. | **bewiesen** | Folgt aus Rédei 1970: Eine `p`-Menge, die keine Gerade ist, bestimmt `≥ (p+3)/2` Richtungen. Intern Lemma LS (Fable §2.7). Für Bögen/Codes ABS 2007 Thm „T3“ | [Z: De Beule arXiv:1409.6960 Thm 2.1; V: ABS] |
| N2 | Bis auf Affinität ist der Graph von `x ↦ x^{(p+1)/2}` die einzige `p`-Menge mit genau `(p+3)/2` Richtungen. | bewiesen | Lovász–Schrijver, Studia Sci. Math. Hungar. 16 (1981, ersch. 1983) 449–454 | [Z: De Beule Thm 2.2; ABS] |
| N3 | Außer Geraden und dem LS-Beispiel bestimmt jede `p`-Menge `≥ ⌊2(p−1)/3⌋ + 1` Richtungen; fast scharf (Megyesi). | bewiesen | Gács, Combinatorica 23 (2003) 585–598, Thm 1.3 | [Z: De Beule Thm 2.4] |
| N4 | Für `p ≥ 7` gibt es nichtdesarguessche Netze mit `(p+1)/2` Klassen; N1 ist scharf. | **bewiesen** | Intern Nr. 334 (Fable Satz 5, C). Extern: `p = 7`: 4-Netze in 7 Spezies, davon 5 maximal (EW Tab. 5/6) [V]. `p = 11`: maximale 4-MOLS(11), alle Quadrate `Z_11`-isotop, nicht erweiterbar (Maenhaut–Wanless, JCD 12 (2004) 12–34, Tab. III) [V]; Evans, EJC 13 (1992) 345–350 [Z] | s. links |
| N5 | `p = 7`: Jedes Netz mit `≥ 5` Klassen ist desarguessch (keine `k`-maxMOLS(7) für `k = 3, 4, 5`). | bewiesen (Rechnung) | EW, arXiv:1406.3681, Tab. 5, 6. Zeitschrift Math. Comp. 85 (2016) nicht verifiziert | [V] |
| N6 | Translationsnetze der Ordnung `p` (`≥ 2` Klassen) sind Teilnetze von `AG(2, p)`. | bewiesen, elementar | Gruppe der Ordnung `p²` mit `≥ 2` trivial schneidenden Untergruppen der Ordnung `p` ist `Z_p²`. Allgemein: Translationsnetz ⇔ partielle Kongruenzzerlegung (Jungnickel 1981) | [Z: Keita–Shapiro arXiv:2601.22205 §1]; der Schluss ist hier hergeleitet |
| N7 | Netz mit spaltentreuem Automorphismus der Ordnung `p` und `k ≥ 3, 5, 7, 9` Klassen (`p = 5, 7, 11, 13`) ist desarguessch; bei `p = 13` scharf (8 Klassen). | bewiesen mit Rechnung, **C** | intern Nr. 339 (Astra §3) | intern |
| N8 | Netz ist desarguessch ⇔ beide Zentralisatortests ⇔ `p`-Anteil von `Aut` = `p²`. | bewiesen, **C** | intern Nr. 339 (Astra Satz 2) | intern |
| N9 | Einbettung (Defizienz `δ`): Bruck `p > p_B(δ−1)`, Metsch `3p > 8δ³ − 18δ² + 8δ + 4`; erster Primzahlgewinn von Metsch bei `p = 199`, `δ = 5`. | bewiesen | Bruck, Pacific J. Math. 13 (1963) 421–457, Thm 4.3; Metsch, DCC 1 (1991) 99–116 | [V: LW 324/325, LW 335; A: Metsch] |
| N10 | Vermutung (Bruck): Vervollständigung schon bei `k > p − O(√p)` Klassen. | **offen** | KLMP Bem. A.2 | [V] |
| N11 | Grace–Metsch–Van de Voorde, arXiv:2505.23995: Partielle affine Ebene der Ordnung `n ≥ 19` mit `> n² − √n` Geraden vervollständigt. Hilft bei Netzen nicht, denn schon `δ = 2` fehlen `p` Geraden. | bewiesen, nicht anwendbar | – | [V: Einleitung; LW 335] |
| N12 | Nichteinbettbare Netze kleiner Defizienz gibt es bei Ordnung `p²` (Bruen, Pacific J. Math. 43 (1972) 51–54). Für Primzahlordnung **kein** Beispiel und kein Ausschluss gefunden. | offen | – | [A] |
| N13 | `N(p, k)` für `p ≥ 11` und `(p+3)/2 ≤ k ≤ p` ohne Zusatzannahme. | **offen** | Zwischen N1 und N9 liegt nichts | – |

### Block E: Ebenen der Ordnung `p`

| # | Aussage | Status | Fundstelle | Marke |
|---|---|---|---|---|
| E1 | „Jede Ebene von Primzahlordnung ist desarguessch.“ Folklore, offen für `p ≥ 11`, kein Gegenbeispiel bekannt. | **offen** | Bagchi, arXiv:1801.07038, Conj. 1.2 | [V] |
| E2 | Ordnungen 2, 3, 5 klassisch; 7 eindeutig. | bewiesen | M. Hall, Proc. AMS 4 (1953) 912–916, Korr. 5 (1954) 994–997 | [A] |
| E3 | Ordnungen 11, 13: keine erschöpfende oder SAT-Suche publiziert. Eine Machbarkeitsschätzung wurde nicht gefunden. | offen | Suchbefund beider Agenten. Vergleich Ordnung 10: Cray ≈ 2000–3000 h (Lam 1991); SAT-Neulösung ≈ 15 000 + 33 000 Kernstunden (Bright u. a., arXiv:2012.04715) | [V/Z] |
| E4 | 2-transitiv auf Punkten ⇒ desarguessch. | bewiesen | Ostrom–Wagner, Math. Z. 71 (1959) 186–199 | [Z: Gill arXiv:0903.3302 Einl.] |
| E5 | Punktprimitiv ⇒ desarguessch, oder `x² + x + 1` prim und die Gruppe klein (regulär oder Frobenius). Für `p = 11` (133 = 7·19) und `p = 13` (183 = 3·61) folgt daraus: punktprimitiv ⇒ desarguessch. | bewiesen (CFSG) | Kantor, J. Algebra 106 (1987) 15–45; die Arithmetik ist eine Folgerung des Agenten, nicht Kantors Wortlaut | [Z: Gill] |
| E6 | Punkttransitiv, nichtdesarguessch: Sylow-2 zyklisch oder verallgemeinert quaternionisch. Bei Primzahlordnung hat die Gruppe nach Wagner ungerade Ordnung. | bewiesen | Gill, Trans. AMS 368 (2016) 3017–3057, Thm A; Wagner 1959 | [V]; Primzahlfolgerung [Z: Agent] |
| E7 | Kollineationsgruppe der Ordnung `p²` ⇒ `PG(2, p)`. Planare Funktionen über `F_p` sind quadratisch. | bewiesen | Gluck, Discrete Math. 80 (1990) 97–100; Rónyai–Szőnyi, Combinatorica 9 (1989) 315–320; Hiramine, JCTA 52 (1989) 44–50; Vorarbeit Johnson, J. Geom. 30 (1987) 49–68 | [A]; Aussage [Z: Feng arXiv:1312.3620] |
| E8 | Affine Ebene der Ordnung `p` mit punkttransitiver Gruppe ist desarguessch („Kallahers Vermutung“). | bewiesen, **genaue Voraussetzung ungeprüft** | Hiramine 1989 (wie E7) | [U] |
| E9 | Translationsebenen der Ordnung `p` sind desarguessch (Kern `F_p`). | bewiesen, Standard | André, Math. Z. 60 (1954) 156–186; Dembowski 1968 (Abschnitt ungeprüft) | [Z: Monzillo–Penttila–Siciliano arXiv:2402.19211] |
| E10 | Abelsche Kollineationsgruppe der Ordnung `p(p−1)` ⇒ desarguessch. Für allgemeines `n`: Low–Schmidt 2026. | bewiesen | Pott, Geom. Dedicata 52 (1994) 181–193; Low–Schmidt arXiv:2611.20974 | [Z/V] |
| E11 | Stark irreduzible Gruppe, `n = 11, 13`: desarguessch bis auf explizite Restfälle (4.7, 5.4). | bedingt, Restfälle ungelesen | Ho, Canad. J. Math. 37 (1985) 579–611 | [A] |
| E12 | `p` teilt (oder teilt nicht?) `|G|` ⇒ desarguessch oder nichttrivialer maximaler Normalteiler. **Bedingung im Suchauszug verstümmelt.** | unklar | Gonçalves–Ho, Geom. Dedicata 20 (1986) 357–366 | [A] |
| E13 | Gewichtsverteilung des `p`-ären Codes wie bei `PG(2, p)` und `p > 512` ⇒ `PG(2, p)`. | bedingt | Bagchi, arXiv:1801.07038, Thm 4.5 | [V] |

### Block L: Kreisgeometrien, Bögen

| # | Aussage | Status | Fundstelle | Marke |
|---|---|---|---|---|
| L1 | Laguerre-Ebene ungerader Ordnung mit **einer** desarguesschen Ableitung ist miquelsch. | bewiesen | Chen–Kaerlein, Geom. Dedicata 2 (1973) 193–194 | [Z: PV Thm 5; Monzillo u. a. S. 6] |
| L2 | Laguerre-Fastebene ungerader Ordnung `≥ 7` mit einem Punkt, dessen Ableitung sich desarguessch ergänzen lässt, setzt sich eindeutig zur miquelschen Ebene fort. | bewiesen | Steinke, EJC 21 (2000) 543–554 | [Z: PV Thm 10]; Original ungelesen |
| L3 | Laguerre-Ebenen klassifiziert nur für die Ordnungen 2–5, 7 (eindeutig), 8 (zwei), 9 (eindeutig, Steinke, Ars Combin. 34 (1992)). Nach Monzillo u. a. gibt es „für kein anderes `n`“ eine vollständige Klassifikation, also sind **11 und 13 offen**. Elations-Laguerre-Ebenen von Primzahlordnung sind miquelsch. | bewiesen bzw. offen | Monzillo–Penttila–Siciliano, arXiv:2402.19211, S. 6–7 | [V] |
| L4 | Möbiusebenen: Gerade Ordnung ist eiförmig (Dembowski 1964); ungerade Ordnung mit desarguesscher Ableitung ist miquelsch (Thas, Invent. Math. 118 (1994) 133–140). Ungerade Ordnung allgemein offen. | bewiesen / offen | – | [Z: Agent] |
| L5 | Minkowski-Ebenen ungerader Ordnung: kein verifizierter allgemeiner Satz gefunden. | unklar | – | [U] |
| L6 | Segre 1955: `(q+1)`-Bögen (`q` ungerade) sind Kegelschnitte, `q`-Bögen liegen auf einem. | bewiesen | Canad. J. Math. 7 (1955) 414–416 | [Z: Ball–Lavrauw] |
| L7 | Bögen der Größe `≥ p − √p + 7/2` liegen auf einem Kegelschnitt (`p` prim). | bewiesen | Ball–Lavrauw, arXiv:1705.10940, Thm 3 | [V] |
| L8 | Vollständige `(q−1)`-Bögen nur für `q = 7, 9, 11, 13` (je 2, 1, 1, 1); vollständige `(q−2)`-Bögen nur für `q = 8, 9, 11`. | bewiesen | Ball–Lavrauw Kor. 8, 9 | [V] |
| L9 | Zweitgrößter vollständiger Bogen `≤ (44/45)p + 8/9`. | bewiesen | Voloch, J. Geom. 38 (1990) 198–200 | [Z: Ball–Lavrauw] |
| L10 | PV Lemma 11 / Thm 12: gemeinsame Tangente großer Bogenfamilien. Thm 12 setzt ein aus einem Pseudobogen gewonnenes OA voraus, ist also im Kern linear. | bewiesen | arXiv:1512.04826, §7 | [V]; Zeitschriftenangabe ungeprüft |

### Block M: MDS-Brücken

| # | Aussage | Status | Fundstelle | Marke |
|---|---|---|---|---|
| M1 | Lineare MDS-Vermutung über `F_p` (`k ≤ p`). | bewiesen | Ball, JEMS 14 (2012) 733–748 | [A; V: LW 335] |
| M2 | Nichtlinear: `q = 5, 7` alle Codes mit `k, d ≥ 3` linear; Hebungslemma III.5/III.6 über Primkörpern. | bewiesen | KKÖ, arXiv:1411.5822 (IEEE IT 61 (2015)) | [V] |
| M3 | `q = 7, 8` vollständig klassifiziert. | bewiesen | Kokkala–Östergård, arXiv:1504.06982 (AMC 10 (2016)) | [V: LW 317] |
| M4 | `q = 9` nichtlinear entschieden. | bewiesen, **B-r intern** | Nr. 317 (bekannt), 324, 325, 330 | intern |
| M5 | Erweiterungen linearer MDS-Codes sind linear, wenn die Länge groß ist (Primzahl: Kor. 6.6 `β = (q−3)/2 + k`; Thm 7.12 bei `n > (2/3)(q−1) + k`). | bewiesen | ABS, arXiv:math/0507604 (JCTA 2007) | [V]; Indexierung Kor. 5.8 gegen 6.6 uneinheitlich (Agent), vor Zitat prüfen |
| M6 | Aldersons Erweiterungskriterium: Erweiterbar ⇔ Zerlegung in `q` Codes der Dimension `k−1`. | bewiesen | Alderson, Ann. Comb. 9 (2005) 125–135 | [A] |
| M7 | Beliebige Codes, Singleton-Defekt `s`: Längenschranke `n ≤ (s+1)(q+1) + k − 2`. | bewiesen | Alderson, arXiv:2604.03784 v3 | [A] |
| M8 | Additiv: BGL (arXiv:2012.06183); Adriaensen–Ball (FFA 2023, arXiv:2209.09767) nennen den nichtlinearen Stand „bis Alphabet 8“. | bewiesen | – | [A/V: LW 330] |
| M9 | Nichtlineare MDS-Vermutung für `p ≥ 11`. | **offen**; bedingt auf E1 im Bruck–Metsch-Bereich: Nr. 335 (C), aus älteren Methoden rekonstruierbar (LW 335) | – | intern |

---

## (c) Unsere eigenen Ergebnisse und wo sie stehen

| Nr. | Inhalt | intern | Stand gegenüber der Literatur |
|---|---|---|---|
| 317 | `(10, 9³, 8)_9` eindeutig ⇒ kein `(11, 9⁴, 8)_9` | bekannt, reproduziert | Steinke 1992 + Dür 1994 ([N 128](R3_TQ_ABNAHME_2_CLAUDE.md)) |
| 320 | Satz A: desarguesscher Zweierschnitt bei `t = 4` ⇒ kein Code (Segre-Zählung) | B | Aussage bekannt (Chen–Kaerlein + Dür), Beweis alternativ |
| 321, 326, 327, 336 | CA-Exzess `CAN(4, q+2, q) ≥ q⁴ + q` und Hebungen | B (336: C) | nicht gefunden (LW 320/321) |
| 322 | Tangentenlemma für Abstand 4 | B | Nähe zu Bespalov; nicht gefunden |
| 324, 325, 330 | `q = 9`, `t = 5, 6, 7` unbeschränkt | B-r | linear/additiv bekannt, unbeschränkt nicht gefunden (LW 324/325, 330); Steinke 2000 bedingt, deckt es nicht |
| 331 | Hebung aus Schichten in **drei** Spalten | B | Folgerung 1 steht in KKÖ III.6; die Dreispaltenfassung nicht gefunden (LW 335 §1) |
| 332 | Reduktion auf `K3(p, m)` | C | in KKÖ III.6 + Ball enthalten |
| 333 | Ein desarguesscher Zweierschnitt genügt (`R(p, d+2)`); Gram-Reinheit | B | Ergebnis über PV Lemma 11 + ABS 6.6 + KKÖ rekonstruierbar (LW 335 §3), der Gram-Beweis ist eigen; `R(11, ≥ 9)`, `R(13, ≥ 11)` außerhalb von Segre gerechnet (eine Programmzeile ohne Zweitprogramm) |
| 334 | Sperre: nichtdesarguessche Netze mit `(p+1)/2` Klassen | C | **im Kern bekannt**: Rédei/LS-Schärfe (N2), Beispiele bei EW (`p = 7`) und Maenhaut–Wanless/Evans (`p = 11`); siehe §(d) L1a |
| 335 | Bedingter Primzahlsatz (Ebenenannahme) | C | kein Erstbeweis (LW 335); Reichweite durch Bruck/Metsch begrenzt |
| 337 | Eine affine `(t−1)`-Teilmenge ⇒ Widerspruch (keine lineare Schicht) | C | nahe an ABS (Erweiterung linearer Codes); nicht gesondert gefunden |
| 338 | `p`-Anteil von `Aut` ≤ `p^{t−2}` bzw. `p^{t−1}` | C | Netz-Gegenstück zu E7 (Ordnung `p²`); für OA nicht gefunden |
| 339 | Zentralisatortest; ein Automorphismus der Ordnung `p` genügt in kleinen `p` | C | verwandt mit planaren Funktionen (E7) und Translationsnetzen (N6). Die Rechnung zählt Familien paarweise orthogonaler Orthomorphismen von `Z_11`, `Z_13` mit Normierung. Eine publizierte Klassifikation dieser Cliquen wurde **nicht** gefunden (MOLS-Agent), das ist möglicher Eigenwert |

Fazit zu (c): Alles, was wir an Kante K6/K7 haben, ist bekannt oder rekonstruierbar. Eigenständig sind die `q = 9`-Klassifikation (Nr. 324–330), die CA-Exzess-Schranken (Nr. 321 ff.) und möglicherweise die Symmetrierechnungen von Nr. 338/339. **An der Engpasskante K5 trägt kein eigenes Ergebnis über das Bekannte hinaus.** Nr. 334 ist dort eine Wiederentdeckung der Rédei/LS-Schärfe.

---

## (d) Die konkreten Lücken

**L1. Netze mit wenigen desarguesschen Klassen.** Unterhalb der LS-Schwelle `(p+1)/2` gibt die Literatur für Netze von Primzahlordnung nur Gruppenaussagen.
- Es gibt keinen Satz der Form „Netz mit `k` Klassen und Eigenschaft X ⇒ desarguessch“, wobei X keine Gruppe und kein großes desarguessches Teilnetz ist.
- Die Zweierschnitte eines Gegenbeispiels liegen für `t ≥ (p+7)/2` genau in diesem Bereich.
- **L1a (Beobachtung, C, elementar, ungeprüft).** Fables Sperrnetz aus Nr. 334 hat `θ(x) = Ax` auf Quadraten und `Bx` sonst. Das ist `θ(x) = ((A+B)/2)x + ((A−B)/2)·x^{(p+1)/2}`, also affin äquivalent zum LS-Graphen aus N2. Die Sperre ist damit genau die Schärfe von Rédei/LS, kein neues Phänomen.
- Gács (N3) sagt zusätzlich: Hat das Netz ein desarguessches Teilnetz mit `r` Klassen und gilt `p + 1 − r ≤ ⌊2(p−1)/3⌋`, so ist jede Linie einer weiteren Klasse eine Gerade oder eine LS-Menge. LS-Mengen sind nur für `r ≤ (p−1)/2` möglich.
- Im Fenster `p + 1 − ⌊2(p−1)/3⌋ ≤ r ≤ (p−1)/2` ist die Netzstruktur also stark eingeschränkt. Eine Klassifikation dieser Netze fand sich nicht.

**L2. Aufstieg ohne desarguessche Ableitung.**
- Chen–Kaerlein (L1), Steinke 2000 (L2), PV Thm 12 (L10), ABS (M5) und unser Nr. 333 setzen alle eine desarguessche (bzw. lineare) Ableitung voraus.
- Für Laguerre-Ebenen der Ordnung 11 und 13 ist **nichts** bekannt (L3).
- Die Frage „steigt ein nichtdesarguessches Netz zu einem Code `(m, p³, m−2)_p` auf?“ (Fable V2, `K3(p, m)`) ist in der Literatur unbehandelt.
- Bei `q = 9` steigen nichtdesarguessche Netze auf (Nr. 325, 330: Hall, dual Hall). Das zeigt nur, dass die Frage bei Primzahlpotenzen negativ ausgeht.

**L3. Einbettung jenseits von Bruck/Metsch.**
- Die Grenze liegt kubisch: `δ ≲ (3p/8)^{1/3}`.
- Brucks `√p`-Vermutung (N10) ist unbewiesen.
- Für `δ = 3` und `p ≤ 23` (also `t = 6`, `p = 11, …, 23`) greift weder Bruck noch Metsch.
- Selbst eine Einbettung hülfe nur zusammen mit E1, das ebenfalls offen ist.

**L4. Rechnerisches.**
- Es gibt keine Klassifikation von MOLS oder Netzen der Ordnung 11 oder 13 für irgendein `k ≥ 2`.
- Lateinische Quadrate der Ordnung 11 sind nur nichtkonstruktiv gezählt: Hulpke–Kaski–Östergård, Math. Comp. 80 (2011), arXiv:0909.3402 [V].
- Standardlöser scheitern schon daran, ein Paar MOLS(11) ohne Symmetriebrechung zu finden (60 000 s; Rubin–Bright–Cheung–Stevens, arXiv:2103.11018 [V]).
- Atomare Quadrate der Ordnung 13 waren Maenhaut–Wanless zu groß.
- Die maximalen Cliquen der Orthomorphismengraphen von `Z_11`, `Z_13` sind nicht publiziert klassifiziert. Hier berührt Nr. 339 eine echte Literaturlücke.
- Eine Machbarkeitsschätzung für die Ebenen der Ordnung 11 wurde nicht gefunden. Mendelsohn–Wolk („A search for a non-Desarguesian plane of prime order“, 1985?) ist nicht auffindbar [U].

**L5. Gruppenaussagen betreffen Ebenen, nicht Netze oder Codes.**
- E4 bis E12 brauchen eine Gruppe auf der ganzen Ebene.
- Für Codes liefert Nr. 338/339: `p`-Elemente sind fast ausgeschlossen, und jeder Zweierschnitt hat (für `p = 11, 13`, `t = 5`) eine zu `p` teilerfremde spaltentreue Gruppe.
- Die `p`-Element-Literatur (planare Funktionen, Johnson) ist damit aufgebraucht.
- Offen ist, ob Aussagen für Gruppen teilerfremder Ordnung (Ho 1985, Gonçalves–Ho 1986) auf Netze übertragbar sind. Beide Originale sind ungelesen.

**L6. Quellenlücken, vor jedem Zitat zu schließen.**

| Quelle | Problem |
|---|---|
| Gonçalves–Ho 1986 | „`p` teilt `|G|`“ oder „teilt nicht“? |
| Ho 1985 §4–5 | Restfälle für 11 und 13 |
| Hiramine 1989 | genaue Voraussetzung |
| Metsch 1991 | Volltext; Kor. 2.6 nur über KLMP |
| Steinke 2000 | Original |
| Lovász–Schrijver | Interne Texte (Fable, Dot) schreiben LS die Schranke `(p+3)/2` zu. Laut De Beule ist sie von Rédei (nach Megyesi), LS liefern die Eindeutigkeit des Extremfalls. **Zuschreibung in Fable §2.7/2.9 korrigieren.** |
| Alderson, „Bruck nets and 2-dimensional codes“ | Von LW 335 mit Autoren-PDF zitiert, vom Netz-Agenten nicht auffindbar (Host gesperrt): Existenz und Inhalt hier nicht bestätigt. |
| PV arXiv:1512.04826 | Die Zeitschriftenangabe auf arXiv („FFA 22 (2013)“) passt nicht zum Einreichungsjahr 2015 und ist unklar. |
| EW | Zeitschrift Math. Comp. 85 (2016) 799–824 nicht verifiziert. |
| Moorhouse 1991 (A2 unten) | Inhalt nur aus Abstractauszügen. |

---

## (e) Ansatzpunkte, die die Literatur nahelegt (alle **Vermutung**)

1. **Gács-Fenster (zu L1).** *Vermutung:* Netze der Ordnung `p` mit einem desarguesschen Teilnetz von `r ≥ p + 1 − ⌊2(p−1)/3⌋` Klassen lassen sich explizit klassifizieren.
   - Nach N3 und L1a bestehen die übrigen Klassen nur aus Geraden und affinen LS-Graphen.
   - Danach ließe sich für diese endliche, strukturierte Familie die Aufstiegsfrage `K3(p, m)` stellen.
   - Das wäre die erste Netzaussage unterhalb von `(p+1)/2`.
   - Literatur: Gács 2003, Ball–Gács 2009, LS 1981.
2. **`p`-Rang (zu L1, L5).** *Vermutung:* Desarguessche Teilnetze sind unter den Zweierschnitten eines OA über den `p`-Rang der Inzidenzmatrix erkennbar.
   - Moorhouse, „Bruck nets, codes, and characters of loops“, DCC 1 (1991) 7–29 [A], vermutet `rank_p ≥ n − k + 1` für `k`-Netze und beweist für 3-Netze eine Formel `3n − 2 − e` mit Gleichheitsfall über Loops.
   - Bagchi (E13) charakterisiert `PG(2, p)` über den Code.
   - Ein OA mit Index 1 legt die Codes seiner Schnitte stark fest. Ob das den Rang erzwingt, ist ungeprüft.
3. **Gruppen teilerfremder Ordnung (zu L5).** *Vermutung:* Die Methoden von Ho 1985 bzw. Gonçalves–Ho 1986 für Ordnung 11 und 13 lassen sich auf die spaltentreue Gruppe eines Zweierschnitts übertragen. Nr. 339 zwingt diese Gruppe schon auf `p ∤ |G|`. Erst nach Lesen der Originale (L6) entscheidbar.
4. **Rechnung an den Sperrnetzen (zu L2, L4).** *Vermutung (Fable V2):* Die maximalen nichtdesarguesschen Netze mit `(p+1)/2` Klassen steigen bei `p = 11` nicht zu `(7, 11³, 5)_11`-Codes auf.
   - Kandidaten: LS-Netz aus Nr. 334 und die maximalen 4-MOLS(11) von Evans bzw. Maenhaut–Wanless.
   - Die Literatur liefert damit konkrete, endlich viele Testobjekte.
   - Kosten: Stufe 2 → 3 der `q = 9`-Kette je Spezies. Die Größenordnung ist laut Fable §4 Auftrag 3 und der Abbruchserfahrung (`r = 5`, 40 min) ungeklärt.
5. **Tangentenzählung in beliebigen Ebenen (zu L2).** *Vermutung:* Die Zählung aus PV Lemma 11 und Fables Satz A überträgt sich auf eine eingebettete, aber nicht desarguessche Ableitung.
   - Eine Laguerre-Fastebene mit Ableitung in einer Ebene `Π` der Ordnung `p` verlangt sehr viele Ovale durch eine Fahne von `Π` (bei `q = 9`: Schwelle 1296, Maximum 648 in allen vier Ebenen; Nachtrag 131).
   - Die Möbius-Analogie ist Thas 1994: `AG(2, q)`, `q` ungerade, hat genau eine Einpunkterweiterung.
   - Ob es Sätze „Ebene der Ordnung `p` mit so vielen Ovalen ist desarguessch“ gibt, wurde nicht gefunden. Die Suche danach wäre der nächste Literaturschritt.

---

## Quellen dieses Laufs (arXiv, Volltext gelesen [V])

- Low–Schmidt, arXiv:2611.20974
- Bagchi, arXiv:1801.07038
- Gill, arXiv:0903.3302, arXiv:0711.4459
- Feng, arXiv:1312.3620
- De Beule, arXiv:1409.6960
- ABS, arXiv:math/0507604
- KLMP, arXiv:2506.04964
- Grace–Metsch–Van de Voorde, arXiv:2505.23995
- Keita–Shapiro, arXiv:2601.22205
- PV, arXiv:1512.04826
- Monzillo–Penttila–Siciliano, arXiv:2402.19211
- Ball–Lavrauw, arXiv:1705.10940
- KKÖ, arXiv:1411.5822
- Bespalov, arXiv:2008.13260
- EW, arXiv:1406.3681
- McKay–Wanless, arXiv:0909.2101
- Hulpke–Kaski–Östergård, arXiv:0909.3402
- Rubin–Bright–Cheung–Stevens, arXiv:2103.11018
- Bright u. a., arXiv:2012.04715
- Maenhaut–Wanless (Monash-PDF)

Eigene Websuchen:
- [Moorhouse, DCC 1 (1991)](https://link.springer.com/article/10.1007/BF01397667)
- [Hiramine 1989, DOI-Datensatz](https://api.openalex.org/works/doi:10.1016%2F0097-3165%2889%2990060-5)

Alles Übrige: siehe Marken.

## HANDOVER

```
branch: claude/dossier-netze-prim
commit: siehe PR
target: Literaturdossier Netz/Ebene Primzahlordnung fuer OA(p^t; t, p+2, p)
ergebnis: Engpass Kante Netz -> desarguessch bestaetigt; nichts unterhalb LS-Schwelle (p+1)/2 ausser Gruppen;
  Nr. 334 = Schaerfe Redei/LS (L1a, C); Ebenen/Laguerre-Ebenen 11, 13 unklassifiziert
live_record: keiner
run_log: kein Suchlauf, kein Eintrag (Auftrag: RUN_LOG/STATUS nicht aendern)
gate_status: verifiers SHA 3/3 OK, git diff main -- verifiers/ leer; kein Array
files: neu docs/fernziel/DOSSIER_NETZE_PRIM_OPUS.md / geaendert keine / geschuetzte Pfade: leer
deviations: THEOREMS/RUN_LOG/STATUS/FERNZIEL/ANSAETZE/INDEX nicht geaendert (Auftrag)
unverified: Originale Bruck/Metsch/LS/Ho/Hiramine/Steinke/Goncalves-Ho in diesem Lauf nicht gelesen (Hosts gesperrt); L6
repro: –
decision_question: Ansatz 1 (Gacs-Fenster) oder 4 (Rechnung p = 11) zuerst? LS-Zuschreibung in Fable korrigieren?
```
