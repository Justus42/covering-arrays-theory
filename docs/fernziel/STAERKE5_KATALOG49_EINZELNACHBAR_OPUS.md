Außerhalb der Stufen, ungeprüft, kein Status.

# Stärke 5: Einzelnachbartest Ziel 41 auf dem Katalog der Ordnung 49

27.12.2026 · Opus · Branch `claude/happy-wozniak-037k02` (Basis `00cd508`, Merge #820). Eingang: Dots Katalog [`KATALOG_SPREIZUNGEN_49_DOT.md`](KATALOG_SPREIZUNGEN_49_DOT.md) (Nachtrag 313), Werkzeuge aus [`STAERKE5_DD_MAXIMUM_P7_OPUS.md`](STAERKE5_DD_MAXIMUM_P7_OPUS.md) (Nr. 421), Gegenlese [`GEGENLESE_RANG5_DDMAX_DOT.md`](GEGENLESE_RANG5_DDMAX_DOT.md) Teil 2. Skripte: [`scripts/fernziel/staerke5_katalog49/`](../../scripts/fernziel/staerke5_katalog49/). `RUN_LOG`, `THEOREMS`, `STATUS` sind auftragsgemäß unverändert.

Belegarten: **H** = von Hand hergeleitet, **R** = mit eigenem Programm vollständig gerechnet, **Z** = Zeuge (explizite Auswahl, doppelt geprüft: C-Rangtest und unabhängiges Python-Programm), **S** = Stichprobe/Heuristik ohne Vollständigkeit, **M** = Messung (Zeit, Knoten), **V** = Vermutung/Hochrechnung.

Maßgeblich ist wie in Nr. 416/421: Ein Spreizungstyp fällt als einzelner Nachbar genau dann, wenn **keine Markierungsklasse** eine DD-Auswahl der Größe 41 zulässt.

---

## Ergebnis zuerst

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| **184 der 1338 offenen Typen fallen als einzelner Nachbar bei jeder Markierung.** Für sie hat keine der zusammen 21 899 Markierungsklassen eine DD-Auswahl der Größe 41 (7,56·10¹⁰ Knoten). Liste §3.2. Mit den neun Typen aus Nr. 421 sind damit 193 von 1347 Typen erledigt. | R (vollständige Suche, Ziel 41, alle Klassen) + H (Klassenreduktion Nr. 421 §1, Vorzeichennormierung §2.1) | 184 Typen, alle 2450 geordneten Markierungen |
| **Kein positiver Fund.** In keiner gerechneten Klasse gibt es eine Auswahl der Größe 41. | R | 21 899 Klassen + 296 Klassen der neun Typen (Wiederholung mit SYM=1) + 48 Stichprobenklassen |
| **Rest: 1154 Typen mit 1 660 238 Markierungsklassen**, darunter alle 383 Typen mit trivialem Stabilisator (je 2450 Klassen). Liste §3.3. | R (Klassenzahlen) | – |
| **Kosten:** 1 682 137 Markierungsklassen über alle 1338 Typen; ≈ 1,0 s je Klasse im Hauptlauf (z41f, SYM=1, zwei Prozesse). **Hochrechnung Rest: ≈ 460 CPU-Stunden** (≈ 230 h auf zwei Kernen). Das Original `ziel41` bräuchte ≈ 5 800 CPU-Stunden. | M, V | p = 7 |
| **Vorfilter:** Kein billiger, notwendiger und markierungsunabhängiger Filter gefunden. Sieben Ideen geprüft (Hall-Paarung, Vorausschau, Clique-/LP-Schranke, Ein-/Zweibasis-Steigungen, gekoppelte Steigungen aller Basen, universelle Relaxation, Blockzerlegung) und eine Symmetriesuche über 16 Abbildungen: keine spart netto Zeit oder ist exakt (§2.2). Eingesetzt wird stattdessen eine exakte Reduktion: die Vorzeichensymmetrie (d,a) ↦ (−d,a), gültig für t ≥ 41, Faktor ≈ 2 (§2.1). Dazu ein baumgleicher, schnellerer Entscheider (Faktor ≈ 7). | H (Beweise), M (Messungen), S (Symmetriesuche) | Ziel 41 |
| Klassenzahlen der neun bekannten Typen mit der neuen kanonischen Form (`marken2`) gleich der Referenz; Knotenzahlen von z41f (SYM=0) zeilengleich mit `ziel41` für alle 296 Klassen. | R | Kontrolle |

**Kern:** Der Einzelnachbartest ist auf dem Katalog machbar, aber nicht im Budget. 184 Typen (vor allem die mit großem Stabilisator) sind vollständig entschieden, alle negativ. Für die übrigen 1154 Typen braucht dieselbe Rechnung ≈ 460 CPU-Stunden. Sie ist gleichförmig (≈ 3,4–4,5 Mio. Knoten je Klasse) und lässt sich beliebig auf Prozesse verteilen. Einen billigen Vorfilter, der die Rechnung abkürzt, gibt es nach den Versuchen hier nicht. Die Begründung steht in §2.2.

---

## 1. Kosten (Auftrag Punkt 1)

### 1.1 Markierungsklassen

Die Klassen sind die Bahnen der 2450 geordneten Markierungen (X, Y) unter der Wirkung A ↦ PAQ (Stabilisator G der Spreizung, Nr. 421 §1). `marken2.c` berechnet sie für alle 1338 Typen (Phase 1, 1383 s Wandzeit, 2762 s CPU auf zwei Kernen).

| Größe | Wert | Belegart |
|---|---|---|
| Markierungsklassen über alle 1338 Typen | **1 682 137** | R |
| Untergrenze Σ 2450/|G| (Bahnformel ohne Fixpunkte) | 1 658 886 | R |
| Typen mit trivialem Stabilisator (|G| = 1) | 383, mit zusammen 938 350 Klassen (je 2450) | R |
| Kontrolle: Klassenzahlen der neun bekannten Typen | 1/12/14/10/69/63/33/34/60, gleich der Referenz aus Nr. 421 (Vertreter und Bahnlängen zeilengleich) | R |

**Kanonische Form schneller (marken2), Begründung (H).** `marken.c` minimiert über alle Paare (a₁, a₂) die Bilder unter allen Normierungen. `marken2.c` lässt für a₁ nur die Menge K der Graphmatrizen zu, für die die sortierte Liste der Paare (Spur, Determinante) von A_j·a₁⁻¹ (j über alle 48 Graphmatrizen) lexikographisch minimal ist. Diese Liste ist invariant: Unter A ↦ PAQ wird A_j·a₁⁻¹ zu P(A_j a₁⁻¹)P⁻¹, Spur und Determinante bleiben. K ist also äquivariant, und das Minimum über K ist eine kanonische Form derselben Bahnzerlegung. Kosten: ≈ 2 s je Typ statt 86 s (regulärer Typ ≈ 50 s, Typ 964 6,6 s).

### 1.2 Ziel-41-Entscheidung je Klasse

| Programm | Knoten je Klasse (Hall, Klasse 0) | Zeit je Klasse | Belegart |
|---|---|---|---|
| `ziel41` (Nr. 421, unverändert) | 7 120 000 (Mittel über 345 Referenzzeilen 7,09 Mio.) | 12,4 s | M |
| `z41f`, SYM=0 (gleicher Baum, schnellere Datenstrukturen) | identisch, zeilengleich zu ziel41 für alle 296 Klassen der neun Typen | 1,7 s | R, M |
| `z41f`, SYM=1 (Vorzeichennormierung, §2.1) | 3 823 317 | ≈ 0,9 s | R, M |

`z41f` (Datei `z41f.h`) speichert Matrizen als Zeilenpaar (Zeile r = 7a + b ∈ F₇²), Produkte und Summen über Tabellen ADD/SUB[49][49] und vorab berechnete Zeilenbilder unter D⁻¹ und (D_j − D_e)⁻¹. Logik und Verzweigungsreihenfolge sind wie in `decide.h`. Bei SYM=0 stimmen die Knotenzahlen für alle 296 Klassen der neun Typen mit den Referenzzeilen von `ziel41` überein (R; `run_all.sh` Teil 2 prüft drei Typen, `VOLL=1` alle neun).

Der Baum ist über alle Typen und Klassen gleichförmig: ziel41 6,7–13,1 Mio. Knoten, z41f SYM=1 3,4–4,5 Mio. Knoten je Klasse (Stichprobe aus 48 Klassen von 8 Typen, darunter drei mit trivialem Stabilisator: 7, 154a, 851). Der Baum endet spätestens in Tiefe 5. Die meisten Knoten sterben nach einem Löschen oder Auslassen (Profil Hall Klasse 0: 3 / 240 / 13 104 / 390 432 / 4 819 600 / 1 891 704 Knoten in den Tiefen 0–5).

**Hochrechnung (V):** 1 682 137 Klassen × 0,9 s ≈ **420 CPU-Stunden** mit z41f SYM=1, also ≈ 210 h auf zwei Kernen. Mit ziel41 im Original wären es ≈ 5 800 CPU-Stunden. Das Budget von 8 CPU-Stunden reicht für etwa 2 % der Klassen.

---

## 2. Vorfilter (Auftrag Punkt 2)

### 2.1 Der eingesetzte Filter: Vorzeichensymmetrie (H, R)

**Lemma.** σ: (d, a) ↦ (−d, a) bildet DD-Auswahlen auf DD-Auswahlen ab, für jede Markierung.
*Beweis.* −D liegt wieder in 𝒟 (Spur 0, det(−D) = det D). B = a·d wird zu −B. Die Bedingungen hängen nur von Differenzen ab: det(−B_j + B_i) = det(B_j − B_i) für 2×2-Matrizen, ebenso für D. Das 6×6-System eines Dreiers geht durch (x, u) ↦ (−x, −u) in sich über, der Rang bleibt gleich. ∎

**Normierung für t ≥ 41.** Es gibt |𝒟| = 42 Werte für d und höchstens einen pro Kante. Eine Auswahl der Größe 41 lässt also höchstens ein D aus. Sei d₀ = DC[0] die erste Matrix der Verzweigungsordnung. Fehlt d₀, so ist −d₀ benutzt; nach σ (σ vertauscht d₀ und −d₀) ist d₀ benutzt. Ist d₀ benutzt, dann ist entweder −d₀ unbenutzt, oder beide sind mit Bildern a(d₀) ≠ a(−d₀) benutzt. Im zweiten Fall darf man nach σ a(−d₀) > a(d₀) annehmen. Also gilt ohne Einschränkung: d₀ ist benutzt (an der Wurzel gibt es keinen Auslass-Zweig), und der Partner −d₀ fehlt oder hat ein größeres a. Das schneidet den Wurzelbereich etwa auf die Hälfte (Knoten ≈ 0,5×).
**Gilt nur für t ≥ 41** (t = nD − 1). Für t ≤ 40 können zwei D fehlen, und das Argument „d₀ oder −d₀ benutzt“ bricht. Die Positivkontrollen mit t = 10, 11, 12 zeigen daher nur, dass gefundene Zeugen echt sind, nicht dass SYM=1 bei kleinem t vollständig wäre. Für das Ziel 41 ist SYM=1 vollständig.

Kontrolle (R): SYM=1 auf allen 296 Klassen der neun Typen ergibt überall „keine“, wie die Referenz. Positivkontrollen: Hall Klasse 8, Marke (4,5) bei t = 10/11/12 liefert in SYM 0 und 1 jeweils AUSWAHL; die Zeugen bestehen den C-Rangtest und das unabhängige `pruefe_zeugen.py`. Ebenso Typ 964 Klasse 0 bei t = 11.

### 2.2 Geprüfte und verworfene Filterideen

Ein Filter, der von der Markierung unabhängig ist oder je Markierung nur Sekunden kostet, müsste deutlich billiger sein als ≈ 0,9 s je Klasse. Kein Kandidat erreicht das.

| Idee | Ergebnis | Begründung | Belegart |
|---|---|---|---|
| **Kardinalitätsschranke aus D-Domänen (Hall-Paarung).** Knoten schneiden, wenn die maximale Paarung offene D ↔ freie A kleiner als t − Tiefe ist. | Knoten −10 % (7,12 → 6,41 Mio.), Zeit +50 % (18,5 s statt 12,4 s) | Die Domänen sind nach dem ersten Schritt klein (≈ 3); die Vereinigungsschranke von decide.h deckt fast alles schon ab. | M |
| **Vorausschau** (vor dem Verzweigen alle Zweige 2–8 Schritte tief probieren) | Knoten −15/−23/−25 % bei LK = 2/4/8, Zeit 2–5× | Teurer je Knoten, als an Knoten gespart wird. | M |
| **Clique-/LP-Schranke** aus den (u,w)-Cliquen des Kantengraphen | schneidet nie | 384 Cliquen der Größe 42, jede Kante in 8 Cliquen: Σx ≤ 384·1/8 = 48 > 40. | H |
| **Ein- und Zweibasis-Steigungsrelaxation** (DD nur für Dreier durch eine oder zwei feste Kanten) | ungeeignet | Bekannte Relaxationszeugen 16–21 (Nr. 421 §3); Relaxation nur auf Paaren: 38–40 < 41 knapp, schneidet nicht, wo es zählt. | Z (Nr. 421), M |
| **Gekoppelte Steigungsspreizsätze aller Basen** (Gegenlese Teil 2 Punkt 2) | äquivalent zur vollen Aufgabe | Nach dem Steigungslemma ist „Steigungen von jeder Basis aus bilden partielle Spreizsätze“ genau DD für alle Dreier. Ein Filter daraus ist die volle Suche. | H |
| **Universelle Relaxation** (a ∈ GL₂ beliebig statt Graphmatrizen, markierungsunabhängig) | zu schwach | Domänen ≈ 60 statt ≈ 3; Baum explodiert. | M |
| **Blockzerlegung** (Teilauswahlen auf D-Bahnen, dann zusammensetzen) | nicht billiger | Die Teilprobleme sind fast so groß wie das ganze; die Zusammensetzung braucht die volle Prüfung. | M |
| **Weitere Symmetrien** (X ↔ Y, Transposition, Inversion, Polarität): 16 Kandidatenabbildungen auf (D, A), je 3000 Zufallsdreier | keine exakt | Bester Kandidat A ↦ A^{−T}, D ↦ ±D^T: 2506–2524 von 3000 Dreiern erhalten. Keine Halbierung über X ↔ Y. | S |

**Folgerung:** Der wirksame Hebel war die Laufzeit je Knoten (Faktor 7) und die Vorzeichensymmetrie (Faktor 2), zusammen ≈ 14×. Ein billiger, markierungsunabhängiger notwendiger Filter wurde nicht gefunden. Gründe: (i) Der Baum ist flach (Tiefe ≤ 5) und gleichförmig; fast jeder Knoten stirbt nach einem Schritt. Eine Schranke muss also billiger als ein Schritt sein. (ii) Alle Relaxationen, die die Kopplung über die Markierung aufgeben, lassen ≥ 41 zu oder sind die volle Aufgabe.

---

## 3. Katalogdurchlauf (Auftrag Punkt 3)

### 3.1 Lauf

| Feld | Wert |
|---|---|
| Lauf-ID | `katalog49-z41-sym1` |
| Ziel | je Typ und Markierungsklasse: DD-Auswahl der Größe 41 existiert? |
| Programm | `z41f` mit SYM=1, `-O3 -march=native`; Klassen aus `marken2` |
| Reihenfolge | aufsteigende Klassenzahl (kleine Stabilisatoren zuletzt) |
| Hardware | 2 Kerne (Container), 2 parallele Prozesse |
| Zeitbudget | Phase 1 (Klassen, alle 1338): 1383 s Wand, 2762 s CPU. Phase 2 (Ziel 41): Frist 10 800 s Wand, letzte Jobs nach der Frist zu Ende gerechnet, 20:50–23:54 UTC |
| Durchsatz | 21 899 Klassen in 21 930 CPU-s = **1,00 s je Klasse**, ≈ 3,45 Mio. Knoten/s je Kern |
| Ergebnis | 184 Typen vollständig, alle Klassen „keine“; 0 positiv |
| Belegart | R (vollständig) für die 184 Typen; für den Rest nur Hochrechnung |

Budget insgesamt (CPU): Erkundung und Filterversuche ≈ 0,3 h, Phase 1 0,77 h, Kontrollen der neun Typen 0,33 h, Phase 2 ≈ 6,1 h, `run_all.sh` ≈ 0,25 h, zusammen ≈ 7,8 CPU-Stunden.

### 3.2 Erledigte Typen (184, Royle-ID:Klassen)

Alle Klassen ohne Auswahl der Größe 41 (R). Maschinenlesbar: `referenz/erledigt.txt` (Rechenreihenfolge), Zeilen je Klasse in `referenz/katalog_z41.txt.gz`.

```
1:124 2a:25 2b:25 3:41 4:25 5a:75 5b:75 6:81 20:213 40a:35 40b:35 134a:68
134b:68 215:97 220:244 232a:229 232b:229 234:246 235:213 296:109 457:56 515:177 543:107 555:162
573:184 581:66 583:181 607a:185 607b:185 613:206 623a:182 623b:182 630:252 632a:181 632b:181 639a:117
639b:117 640:246 643:223 644a:74 644b:74 645:56 646:141 662:233 663:235 665:114 666:31 668a:120
668b:120 671:101 675:193 676:233 677:117 684:175 688:60 689:129 693:185 697:255 699:107 702:203
703:64 705a:136 705b:136 707:89 711:183 714:115 717:229 720:243 721:178 722:57 729:179 730:117
731:38 734:174 736:31 737:92 738:164 739:215 740:49 741:139 742:220 743:181 746:14 747:232
748:74 749:64 750:39 753:246 754:191 755:133 756:20 757:13 758:133 759:135 761:114 762:152
763:26 764:111 765:59 766:33 767:19 768:12 769:58 770:24 771:29 772:30 773:27 814:78
819:132 841:57 852:206 853:101 858:185 860:100 863:87 864:185 868:136 869:165 870:105 871:110
873:49 874:87 875:228 876:83 878:133 879:122 881:193 882:126 883:111 884:96 886:57 894:239
897:143 898:16 899:63 901:116 902:228 909:186 910:106 911:228 915:251 917:126 918:49 919:176
922:31 924:130 926:126 929:68 930:81 931:104 932:35 933:67 934:47 935:242 936:160 937:100
938:39 939:222 940a:169 940b:169 941:162 942:106 943:171 944:171 945:53 946:30 947:109 948:89
949:59 951:175 952:141 953:96 955:26 956:43 957:59 958:22 959:38 960:36 961:45 962:56
963:65 964:13 966:21 968:44
```

Stabilisatorordnungen: Die erledigten Typen sind die mit großem Stabilisator (wenig Klassen, 12–255 je Typ).

### 3.3 Rest (1154, Royle-ID:Klassen)

Nicht entschieden (kein Ergebnis, nur Klassenzahl R). Verteilung nach |G|: 1:383, 2:442, 3:7, 4:185, 6:31, 8:97, 10:1, 12:3, 16:5. Die vollständige Liste steht in [`referenz/auswertung.txt`](../../scripts/fernziel/staerke5_katalog49/referenz/auswertung.txt) (Block REST); kumulierte Kosten bei 1,0 s je Klasse:

| Klassen je Typ ≤ | Typen | Klassen | CPU-Stunden |
|---|---|---|---|
| 300 | 9 | 2 484 | 0,7 |
| 400 | 102 | 33 934 | 9,4 |
| 620 | 160 | 63 222 | 17,6 |
| 830 | 329 | 173 337 | 48,1 |
| 1250 | 646 | 564 369 | 156,8 |
| 2450 (alle) | 1154 | 1 660 238 | 461,2 |

---

## 4. Vorschlag zur weiteren Verkleinerung

1. **Rechnen, verteilt.** Die Aufgabe ist peinlich parallel (Typ × Klasse) und gleichförmig. Mit `lauf.sh` je ID auf z. B. 64 Kernen: ≈ 7–8 h Wandzeit für den ganzen Rest. Stufenweise nach der Tabelle §3.3: die nächsten 145 Typen (bis 400 Klassen) kosten 9,4 CPU-h, bis 830 Klassen 48 CPU-h. Die Markierungsklassen aller 1338 Typen liegen schon vor (Phase 1 in ≈ 0,8 CPU-h wiederholbar).
2. **Schnellerer Knoten (Faktor 2–4, geschätzt V).** Der Baum ist flach. Die Zeit geht in die DD-Prüfung neuer Dreier (Badmask-Tabelle je Kante). Möglich: Bitparallele Domänenpflege über alle 42 D auf einmal (64-Bit-Masken je D statt Schleife), SIMD für den Steigungstest. Nicht versucht.
3. **Halbierung über die Klassenreduktion hinaus.** σ: (d,a) ↦ (−d,a) ist die einzige gefundene exakte Symmetrie unabhängig von der Spreizung. Für |G| = 1 gibt es nichts weiter. Ein X ↔ Y-Tausch (Transposition, Polarität) ist nach der Stichprobe keine Symmetrie (§2.2).
4. **Theorie statt Rechnung (V).** Eine Auswahl der Größe 41 lässt höchstens ein D aus. Sie ist also fast eine Bijektion 𝒟 → Graphmatrizen mit Bedingungen für alle Dreier. Das legt eine geometrische Deutung nahe: 41 paarweise disjunkte Geraden-Bilder in PG(5,7), disjunkt zu einem festen 3-Raum, mit Dreierbedingung (Pseudo-Bogen-artig). Eine Schranke der Art „höchstens c·p Geraden“ würde alle Typen auf einmal erledigen. Die bisherigen Zeugen (≤ 15, Nr. 421) und die gleichförmigen, flachen Bäume (Tod meist nach Tiefe 4–5) sprechen dafür, dass das Maximum weit unter 41 liegt. Ein Beweis fehlt; Ansatzpunkt wäre eine Zählung über die ±-Paare (21 Unterkörper × 2) und die 48 Graphmatrizen.
5. **Nicht empfohlen:** weitere Relaxationsfilter vom Typ §2.2. Sie sind entweder zu schwach (≥ 41 zulässig) oder die volle Aufgabe.

---

## 5. Reproduktion

`bash scripts/fernziel/staerke5_katalog49/run_all.sh` (Standardlauf, etwa 3 Minuten Wandzeit auf zwei Kernen) prüft:
1. marken2 gegen marken (Klassen der neun Typen, Vertreter und Bahnlängen);
2. Baumgleichheit z41f SYM=0 gegen ziel41 (andre:1, andre:11, nearfield; mit `VOLL=1` alle neun);
3. SYM=1 auf denselben Typen: alle „keine“;
4. Positivkontrollen t = 10, 11 (Hall, Typ 964), Zeugen unabhängig in Python geprüft;
5. die ersten drei erledigten Katalogeinträge vollständig;
und vergleicht mit `referenz/ausgabe.txt` (ohne Zeiten).
`VOLL=1` wiederholt zusätzlich alle erledigten Einträge (`referenz/erledigt.txt`) und vergleicht die Zeilen mit `referenz/katalog_z41.txt.gz` (≈ 6,5 CPU-Stunden). `referenz/auswertung.txt` ist die Ausgabe von `auswertung.py` über das Arbeitsverzeichnis des Hauptlaufs (ohne Hochrechnung).

Hauptlauf (Frist, nicht in run_all.sh): `lauf.sh <bin> <dir> <id> nur_marken` für alle 1338 IDs, dann `phase2.sh <bin> <dir> 10800 2` (Reihenfolge: aufsteigende Klassenzahl), dann `auswertung.py <dir>`. Kompiliert im Hauptlauf mit `-O3 -march=native`; `run_all.sh` ohne `-march=native` (gleiche Ausgaben, nur langsamer).

## 6. Gates

| Prüfung | Ergebnis |
|---|---|
| `sha256sum -c verifiers/SHA256SUMS` | alle OK |
| `git diff main -- verifiers/` | leer |
| `python3 verifiers/test_verifiers.py` | 23/23 bestanden (ca_verify lokal aus ca_verify.c gebaut, nicht versioniert) |
| geschützte Pfade (verifiers/, submission/, staging/, results/phase7*, data/phase8_baer/, results/phase8_baer/) | kein Diff |
| `bash scripts/fernziel/staerke5_katalog49/run_all.sh` | Referenzvergleich OK (190 s Wand) |
| `sha256sum -c SHA256SUMS` in `staerke5_katalog49/` sowie in den Eingangsverzeichnissen `staerke5_dd_maximum_p7/`, `katalog_spreizungen_49_dot/` | OK |

Nicht gelaufen: `VOLL=1` (≈ 6,5 CPU-Stunden: neun Typen in SYM=0/1 und alle 184 erledigten Typen). Deshalb gibt es kein `referenz/ausgabe_voll.txt`; der Katalogvergleich gegen `referenz/katalog_z41.txt.gz` läuft auch ohne diese Datei. Die erledigten Zeilen stammen aus dem Hauptlauf selbst; `run_all.sh` wiederholt im Standardlauf drei davon (768, 757, 964) zeilengleich.
