# Obere MDS-Kante p = 11 – Rang 7, Restklasse ohne Zentrum

30.12.2026 · Opus · Branch `claude/modest-knuth-9ags1t` (Basis `main @ 8a556f5`) · Theorie außerhalb der Stufen, **Gegenlese aus anderer Modellfamilie ausstehend**.
[Programme, Referenzausgabe](../../scripts/fernziel/mds_p11_rang7_rest/) · Vorgänger: [Rang 7 Astra](MDS_OBERE_KANTE_P11_RANG7_ASTRA.md) (Nr. 438), [Gegenlese Helium](GEGENLESE_RANG7_Z2_HELIUM.md), [Rang 6](MDS_OBERE_KANTE_P11_RANG6_OPUS.md)

Belegarten: **H** = Handbeweis in diesem Bericht, **R** = Rechnung mit eigenem Programm (deterministisch, Referenzausgabe), **S** = Schätzung (Knuth-Stichprobe, kein Beweis), **L** = Eingang aus früherem Bericht, hier nicht neu geprüft.

## Ergebnis zuerst

**Rang 7 ist nicht vollständig geschlossen.** Die Abbruchregel greift: Die Vollrechnung für die kleinen Ankerbahnen kostet nach Schätzung rund 1 400 bis 1 750 CPU-Stunden.

| Aussage | Belegart | Reichweite |
|---|---|---|
| Restklasse: je nichtorthogonaler Ankerbahn k alle Siebenerräume U ⊇ L_k = ⟨a, b_k⟩, ohne U ⊇ O(c_k) bei den 50 Bahnen mit Zentrum; zusammen **47 871 463 882 844 Räume**, unter Stab({a, b}) **43 140 136 324 872 Bahnen** | H (Definition, §1) + R (Burnside, §2) | alle 1 664 nichtorthogonalen Bahnen |
| **1 367 von 1 664 Ankerbahnen fallen in Rang 7 vollständig**: kein Siebenerraum U ⊇ L_k trägt eine aktive Menge mit (a, b_k) als bahnminimalem nichtorthogonalem Paar | H (Lemmata §3) + R (Vollaufzählung §4) | alle k ≥ 347 und 18 Bahnen mit k ≤ 346; das sind 39 327 098 310 633 Räume der Restklasse (82,2 %) |
| davon 728 Bahnen schon in W (jeder Rang): eine Ankerzeile ohne zulässige Fremdspalte | R | rangunabhängig, gilt auch für Rang 8 und 9 |
| **offen: 297 Ankerbahnen, alle mit k ≤ 346**, darunter 26 mit Zentrum; 8 544 365 572 211 Räume, 7 207 711 900 301 Bahnen | R (Größen) | Liste `anker_schwer.txt` |
| Aufwand der offenen Bahnen: 4,18 · 10¹⁰ Suchknoten, 0 geschätzte deckende Räume | S | §5 |
| Kontrollen: Opus-Beispiele, alle 16 226 Räume über O(3), unabhängiges Python-Programm für Bahnen, Pools und Deckung | R | §4.3 |

Die genaue Hürde (§5): Für kleine k ist fast jedes Paar zulässig. Die Ankerzeilen haben dann viele Bildpunkte in PG(6, 11): bei k = 3 mindestens 167 (Median 519), bei k = 300 mindestens 43 (10 %-Quantil 185). Die Deckungsbedingung schneidet erst auf der letzten Stufe. Der Suchbaum besteht fast nur aus Knoten der Dimension 4. Tiefere Rahmen (FR = 3, 4) senken die Knotenzahl nicht messbar.

## 1. Restklasse und Abgrenzung

**Bezeichnungen.** W sind die Formen auf Z_11 mit Summe 0 modulo Konstanten, dim W = 9. A ist der projektive Träger der aktiven Richtungen, U = ⟨A⟩, Rang r = dim U. Paarbahnen sind die Bahnen von Paaren {x, y} projektiver Permutationsrichtungen unter Stellenpermutationen, affinen Wertabbildungen und Vertauschung. Normiert auf x = id bleiben die Operationen i ↦ (g(si+t) − g(t))/(g(s+t) − g(t)) mit g ∈ {y, y⁻¹}. Die Nummerierung folgt dem ersten lexikographischen Auftreten (wie Astra und Helium): 1 836 Bahnen, 172 orthogonal, 1 664 nichtorthogonal, davon 50 mit Zentrum (R, von `gegen.py` unabhängig nachgezählt).

**Anker (H, Reduktion).** Rang ≤ 6 ist ausgeschlossen (L: Nr. 415, 420, 424). In Rang 7 enthält A ein nichtorthogonales Paar, denn ein total isotropes U hat Dimension ≤ 4. Man wählt das nichtorthogonale aktive Paar mit kleinster Bahnnummer k. Eine Symmetrie des Problems bringt es auf (a, b) = (id, b_k) mit dem Bahnvertreter b_k. Dann gilt die **Bahnminimalität**: Jedes Paar aktiver Richtungen ist gleich, orthogonal oder von Bahn ≥ k. Eine weitere Symmetrie wird nicht benutzt. Die Aufzählung läuft über **alle** U ⊇ L_k = ⟨a, b_k⟩.

**Restklasse.** Für die Bahn k ist

  R_k = { U : dim U = 7, L_k ⊆ U ⊆ W } ∖ { U : U ⊇ O(c_k) },

wobei der zweite Teil nur bei den 50 Bahnen mit Zentrum c_k auftritt. Über O(c_k) fallen alle Anker mit Zentrum (L: Nr. 438 (a), in a, b ∈ O(c_k)). Die Siebenerräume durch L_k entsprechen den Geraden von PG(L^⊥) = PG(6, 11), das sind [7 über 2]_11 = 28 768 909 071 je Bahn. Über O(c) liegen [4 über 2]_11 = 16 226.

**Abgrenzung zum ungeraden Fall (H).** Zu a = id ist eine Spiegelung mit ungeradem a affin, also i ↦ 2c − i. Hätte b zwei Zentren c ≠ c′, so wäre b(x + 2(c′ − c)) − b(x) konstant und b affin, also b ~ a. Daher hat jedes Ankerpaar höchstens ein Zentrum. Räume U ⊇ O(c) mit b ∉ O(c) (bei Bahnen ohne Zentrum) bleiben in der Restklasse, weil Nr. 438 (a) dort nichts sagt. Das ist genau die Überlappung, die Helium an Astras Formulierung „ohne O“ präzisiert. Die Vollaufzählung in §4 läuft ohnehin über alle U ⊇ L_k, auch über die 16 226 Räume U ⊇ O(c_k). Die abgeschlossenen Bahnen sind also ohne Rückgriff auf Nr. 438 (a) erledigt.

## 2. Größe je Ankerbahn (R)

`burnside.cpp` bestimmt den Stabilisator von {a, b} (σ affin oder σ = affin ∘ b; geprüft, dass kein Element eine durch 11 teilbare Ordnung hat). Die Fixpunkte auf den Zweierräumen von L^⊥ (dim 7) zählt die Formel für halbeinfache Abbildungen. Diese Formel ist für alle 174 Gruppenelemente der 50 Bahnen mit Zentrum gegen die direkte Zählung aller 16 226 Zweierräume von O(c)^⊥ geprüft.

| | Räume | Bahnen |
|---|---|---|
| alle U ⊇ L_k, 1 664 Bahnen | 47 871 464 694 144 | 43 140 136 921 484 |
| davon durch Nr. 438 (a) erledigt (50 × 16 226) | 811 300 | 596 612 |
| **Restklasse** | **47 871 463 882 844** | **43 140 136 324 872** |
| in §4 geschlossen (1 367 Bahnen) | 39 327 098 310 633 | – |
| **offen (297 Bahnen)** | **8 544 365 572 211** | **7 207 711 900 301** |

|Stab| ist 1 (1 351 Bahnen), 2 (282), 4 (28), 10 (2), 20 (1). Symmetrie bringt also höchstens Faktor 4 bei den offenen Bahnen. Die Zeilen je Bahn stehen in Abschnitt 1 der [Referenzausgabe](../../scripts/fernziel/mds_p11_rang7_rest/ausgabe.txt), etwa Bahn 3 mit |Stab| = 4, 8 246 Bahnen über O(3) (wie Opus) und 28 768 892 845 Resträumen.

## 3. Notwendige Bedingungen

**Zeilen (L: Nr. 429).** Für nicht isotropes w = a + tb, t = 1, …, 10, sind die Spalten die Zerlegungen w = x + y in Permutationsvektoren (x₀ = y₀ = 0, x < y). Die Zeilen sind die Paare (D, d) mit D = {i, j} und d = |(x − y)(D)|, also 55 · 6 = 330. Mz = 0 mit z_{x,y} = c_x c_y. Die Ankerspalte (a, b) belegt je t genau 55 Zeilen.

**Lemma Z (H).** In jeder dieser 550 Zeilen hat neben der Ankerspalte eine **zulässige** Spalte (x, y) einen Wert z ≠ 0. Dann sind x und y aktiv und liegen in U. Zulässig heißt: Die fünf Paare (a, x), (a, y), (b, x), (b, y), (x, y) sind gleich, orthogonal oder von Bahn ≥ k.
*Beweis.* Die Zeilensumme ist 0 und z_{a,b} = c_a c_b ≠ 0. Also gibt es eine weitere Spalte mit z ≠ 0, d. h. c_x c_y ≠ 0. Alle fünf Paare bestehen aus aktiven Richtungen. Die Bahnminimalität gibt die Zulässigkeit. □

**Lemma R (Rahmen, H).** Ist (x, y) eine solche Spalte, so ist (x, y) ein nichtorthogonales aktives Paar, denn 2 x·y = w·w ≠ 0. Seine eigenen 550 Zeilen (Ziele x + s y, s = 1, …, 10) erfüllen ebenfalls Lemma Z. Die Zulässigkeit wird dabei gegen a, b, x, y geprüft. □

**Rangtest (L: Nr. 429).** Liegt die Ankerspalte nicht im Spann der übrigen Spalten mit beiden Teilen in U, so folgt z_{a,b} = 0, ein Widerspruch. `cert.h` rechnet modulo 2³¹ − 1. Jede abhängige Vorgängerspalte wird durch eine rational rekonstruierte, ganzzahlig nachgeprüfte Relation belegt. Nur ein so belegter Ausschluss zählt.

**Quotient.** In W/L_k ≅ F₁₁⁷ hat eine Spalte (x, y) den Bildpunkt [φ(x)], und es gilt φ(y) = −φ(x). Ein Siebenerraum U ⊇ L_k ist eine projektive 4-Ebene Π ⊂ PG(6, 11). Eine Zeile ist gedeckt, wenn Π einen Punkt ihres **Pools** enthält. Der Pool ist die Menge der Bildpunkte zulässiger Spalten der Zeile. Spalten mit φ(x) = 0 decken die Zeile in jedem U.

**Breitenbedingung (H) aus Nr. 438.** Sie verlangt für r = 7 mindestens 9 aktive Richtungen außerhalb jeder Hyperebene von U. Sie wurde nicht als Filter eingebaut. In der Vollaufzählung (§4) erreicht kein Raum auch nur die Deckungsbedingung, ein früherer Filter hätte dort nichts gespart. Für die offenen Bahnen setzt (H) erst an vollständigen Räumen an, also nach der teuren Stufe (§5).

## 4. Vollaufzählung (R)

### 4.1 Verfahren (`rang7.cpp`, Modus `lauf k 2`)

1. **Rahmenstufe (Tiefe 0 und 1).** Man nimmt die Zeile mit den wenigsten Bildern und verzweigt über ihre zulässigen Spalten (Lemma Z). Der Punkt der Spalte kommt zu R. Die 550 Zeilen des Paares (Lemma R) kommen zur Zeilenliste. Das ist eine Überdeckung, keine Partition. Ein Raum kann mehrfach erreicht werden, für den Ausschluss ist das gleichgültig.
2. **Exakte Partition.** Ab Tiefe 2 verzweigt die Suche über die verschiedenen Bilder der seltensten Zeile modulo R. Bereits gewählte Bilder werden im weiteren Zweig verboten. Bei dim R = 4 schneidet man die Zeilenbilder in PG(2, 11) als Bitmengen. Jeder verbleibende Punkt ergibt einen Raum U.
3. **Blatt.** Für jeden gefundenen Raum folgt der Einzelzeilentest und dann der Rangtest mit Zertifikat für t = 1, …, 10.
4. Sind bei dim R < 5 schon alle Zeilen gedeckt, so ist die Aufzählung unvollständig. Sie meldet das als `unbehandelt`. Das kam in keinem Lauf vor.

### 4.2 Ergebnis

Alle 1 367 Bahnen aus `anker_leicht.txt` (alle 1 664 Bahnen, deren geschätzte Knotenzahl ≤ 10⁶ ist):

| Größe | Wert |
|---|---|
| Bahnen mit leerem Pool in W (Ankerzeile ohne zulässige Fremdspalte) | 728 (alle k ≥ 649), davon 12 mit Zentrum |
| Bahnen mit Suche | 639, davon 18 mit k ≤ 346 und 12 mit Zentrum |
| Suchknoten zusammen | 37 137 285 (größter Einzelwert 1 050 241 bei k = 331) |
| Rahmen | 112 500 |
| **deckende Räume (Blätter)** | **0** |
| unbehandelt / ohne Zertifikat | 0 / 0 |

Damit gilt für jede dieser 1 367 Bahnen: Kein Siebenerraum U ⊇ L_k erfüllt Lemma Z für alle Zeilen des Ankers und der Rahmenpaare. Der Rangtest war gar nicht nötig. Die 728 Bahnen mit leerem Pool fallen in **jedem** Rang, unabhängige Bestätigung der Zahl 728 aus Rang 6 (Opus).

`run_all.sh` insgesamt (mit allen Kontrollen und Schätzungen): 45 Minuten Wandzeit, 2,0 CPU-Stunden auf 4 Kernen; die Vollaufzählung allein etwa 0,12 bis 0,17 ms je Knoten. Die Ausgabe des Referenzlaufs stimmt zeilengenau mit den getrennten Erstläufen überein.

### 4.3 Kontrollen

| Kontrolle | Ergebnis |
|---|---|
| `gegen.py` (eigener Python-Code, andere Bahnenkonstruktion per Tiefensuche, eigene Zerlegung, eigene Quotientenabbildung) | 1 836 / 172 / 1 664 / 50 / 5 Bahnen; Vertreter 1, 3, 1810 mit Zentren 4, 3, 1 wie Astra; kleinster Pool 167, 6, 2, 0 für k = 3, 700, 1040, 1810, gleich `rang7` |
| Familie U ⊇ O(3), Anker 3, `gegen.py` (numpy, direkte Deckung) | 16 226 von 16 226 Räumen direkt deckend |
| dieselbe Familie, `rang7 kontrolle 3 0` (Suche gezielt auf jeden Raum) | 16 226 deckend, **16 226 gefunden**, 0 fälschlich gefunden, alle 16 226 durch Einzelzeile oder Rangtest mit Zertifikat ausgeschlossen (mit Bahnminimalität; Helium ohne Minimalität: 16 209 direkt, 17 bedingt) |
| `rang7 kontrolle 3 2 10` (mit Rahmenstufe) | 10 von 10 gefunden und ausgeschlossen (≈ 22 s je Raum) |
| Opus-Beispiele h = 06AAA784092, g = 904893A3A37 und h = 028336016A5, g = A1336360968 (Anker 3) | ohne Rahmen 0 ungedeckte Zeilen, genau einmal gefunden, durch den Rangtest ausgeschlossen; mit Rahmen schon durch Rahmenzeilen ausgeschlossen |
| Burnside | Fixpunktformel = direkte Zählung für 174 Gruppenelemente |

Die Positivkontrollen zeigen: Die Suche findet deckende Räume, wenn es sie gibt (16 226 von 16 226), und sie meldet keinen nicht deckenden Raum.

## 5. Offene Bahnen und die Hürde

Die 297 Bahnen in `anker_schwer.txt` haben alle k ≤ 346. Knuth-Schätzung mit `rang7 schaetz k 2 30`, Abschnitt 6 der Referenzausgabe (S):

| k | Bahnen | Knoten zusammen | größter Einzelwert |
|---|---|---|---|
| 1–50 | 46 | 2,6 · 10¹⁰ | 1,0 · 10⁹ (k = 4) |
| 51–100 | 44 | 9,8 · 10⁹ | 3,6 · 10⁸ |
| 101–150 | 45 | 3,8 · 10⁹ | 1,5 · 10⁸ |
| 151–200 | 44 | 1,4 · 10⁹ | 5,6 · 10⁷ |
| 201–250 | 46 | 6,5 · 10⁸ | 2,9 · 10⁷ |
| 251–300 | 45 | 2,0 · 10⁸ | 9,2 · 10⁶ |
| 301–346 | 27 | 4,5 · 10⁷ | 2,7 · 10⁶ |
| **zusammen** | **297** | **4,18 · 10¹⁰** | |

Bei 0,12 bis 0,15 ms je Knoten sind das **1 400 bis 1 750 CPU-Stunden**. Bis 10⁷ Knoten je Bahn wären 88 weitere Bahnen für rund 12 CPU-Stunden zu schließen, bis 10⁸ insgesamt 197 Bahnen für rund 160 CPU-Stunden. Keine Probe hat einen deckenden Raum erreicht (geschätzte Blattzahl 0), das ist ein Hinweis und kein Beleg.

**Hürde.** Lemma Z liefert für kleine k kaum Auswahl, weil fast alle Paare zulässig sind. Der kleinste Pool ist 167 bei k = 3 und 40 bis 70 bei k zwischen 331 und 349, gegenüber 6 bei k = 700. Ein Raum muss 550 Zeilen treffen. Bei so großen Pools treffen viele Teilräume der Dimension 4 noch alle Zeilen bis auf die letzte Stufe. Bei k = 300 sind von 1,8 · 10⁶ Knoten 1,76 · 10⁶ in Dimension 4, bei k = 100 9,8 · 10⁷ von 9,9 · 10⁷.

**Geprüfte Reduktionen (ohne Erfolg).**

- Tiefere Rahmen: FR = 2, 3, 4 ergeben bei k = 300 1,81 / 1,48 / 1,49 · 10⁶ und bei k = 100 9,9 / 9,4 / 9,7 · 10⁷ Knoten (S). Die zusätzlichen 550 Zeilen eines Rahmenpaares schneiden in Dimension ≤ 3 kaum.
- Andere Bahnordnungen (z. B. umgekehrt gierig): Auf W-Ebene fallen dann 623 bis 855 Bahnen, aber die Bahnen am Anfang der jeweiligen Ordnung bleiben stehen; die Hürde verschiebt sich nur. Fixpunkt der Paarverbote in W: 0 Bahnen (Vorrechnung, Programm nicht im Paket).
- Rangtest auf W-Ebene modulo p: Bei 203 weiteren Bahnen liegt die Ankerspalte schon in W außerhalb des Spanns, das würde sie in jedem Rang erledigen. Diese Bahnen haben überwiegend große k, und es gibt **kein Zertifikat** (Vorrechnung, Programm nicht im Paket, nicht verwendet).
- Symmetrie: |Stab| ≤ 4 bei den offenen Bahnen, also höchstens Faktor 4.

**Was eine Schließung bräuchte.** Gebraucht wird ein Kriterium, das schon an Teilräumen der Dimension ≤ 3 in W/L schneidet, etwa eine Bedingung an die Zerlegungen der aktiven Punkte selbst oder eine zweite Ankerwahl (minimale Bahn über Rahmenpaare) mit schärferer Zulässigkeit. Alternativ: 10- bis 100-mal schnellere Knoten (Schnitt in PG(3, 11) über Geradenmengen) zusammen mit etwa 15 bis 150 CPU-Stunden.

## 6. Übertragung auf Rang 8

- **Direkt übertragbar.** Die 728 Bahnen mit leerem Pool fallen in jedem Rang, weil die Bedingung in W gilt. Lemma Z, Lemma R und der zertifizierte Rangtest gelten unverändert. Hätten die 203 W-unabhängigen Bahnen ein Zertifikat, fielen sie ebenfalls in Rang 8 und 9.
- **Geometrie.** Ein Achterraum U ⊇ L_k ist eine Hyperebene von W/L_k, das sind nur (11⁷ − 1)/10 = 1 948 717 Räume je Bahn. Die Aufzählung selbst ist billig. Nach Opus (Rang 6, L) sind dort aber fast alle Räume deckend (≈ 99 %). Die Last liegt also beim Rangtest je Raum, nicht bei der Deckung, und Lemma Z allein schneidet kaum.
- **Satz (H)** (mindestens 10 aktive Richtungen außerhalb jeder Hyperebene von U) steht in Rang 8 als zusätzlicher Filter an vollständigen Räumen bereit. Wie stark er schneidet, ist nicht gemessen.
- Die Breitenhürde aus Nachtrag 331 bleibt: Für Rang 8 und 9 reicht die G-Regel allein nicht. Bei Rang 9 (U = W) bleiben 1 664 − 728 = 936 Bahnen ohne zertifizierten W-Ausschluss.

## 7. Eingänge und Grenzen

- **L:** Nr. 415, 420, 424 (Rang ≤ 6), Nr. 429 (Mz = 0), Nr. 438 (a) (nur für die Definition der Restklasse, nicht für die geschlossenen Bahnen), Symmetriegruppe und Bahnnummerierung wie Astra/Helium.
- Die Vollaufzählung schließt nur die Bahnen aus `anker_leicht.txt`. Die Einteilung leicht/schwer stammt aus einer Vorabschätzung mit einem Vorläuferprogramm (nicht im Paket). Das ändert nichts an der Gültigkeit, denn jede leichte Bahn wurde vollständig gerechnet, und jede schwere Bahn hat in Abschnitt 6 der Referenzausgabe eine Schätzung über 10⁶ Knoten.
- `raeume` zählt in der Rahmenstufe mit Vielfachheit. Alle Werte sind 0.
- THEOREMS, RUN_LOG und STATUS sind auf Anweisung nicht geändert.

## Reproduktion

```
cd scripts/fernziel/mds_p11_rang7_rest
sha256sum -c SHA256SUMS
JOBS=4 bash run_all.sh      # 45 min Wandzeit, 2,0 CPU-h; vergleicht mit ausgabe.txt
```
