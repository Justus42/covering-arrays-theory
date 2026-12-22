# Satz K (Nr. 357) – historische Nachsuche zu alternativer Terminologie

22.12.2026. Nachtrag zu `docs/fernziel/SATZ_K_PRIORITAET_DOT.md`, Repo `Justus42/covering-arrays-theory`. Nur Literaturprüfung.

## Urteil

| Quelle / Frage | Ergebnis | Zugang |
|---|---|---|
| Heise 1978, Math. Z. 164, 67–68 | **Keine Vorwegnahme.** Der zweite Parameter 3 bedeutet drei Informationssymbole, nicht Distanz 3 und nicht Stärke 4. Sein Korollar betrifft Länge q+3 bei Stärke 4, nicht q+2. | Original vollständig beschafft und gelesen |
| Heise–Karzel 1972 | Laguerre-2-Strukturen sind genau die fraglichen OA der Stärke 4. Die Arbeit enthält jedoch keinen allgemeinen Ausschluss bei ungeradem q. | Originalscan beschafft, besonders §§2–3 geprüft |
| Halder–Heise 1975 / Heise–Seybold 1975 | Ausschluss beim Vorliegen einer ovoidalen Ableitung; unbedingte Einzelfälle q=4,5,7. Keine Vorwegnahme des feldfreien Satzes. | Heise–Seybold: Original; Halder–Heise selbst: bibliographisch und über konkrete Zitation, kein Volltext |
| Silverman 1960; Maneri–Silverman 1966/71; Bruen–Silverman 1983 | Alte Längen- und Kongruenzschranken greifen überwiegend bei q+t−1 statt q+t−2. Maneri–Silverman schließen q=5, t=4 bereits 1966 aus. | Alle vier Originalvolltexte bzw. Scans geprüft |
| Sonnino 1995 | **Volltext gefunden!** Lemma 4.1 gilt ausdrücklich für Laguerre-Ebenen auf quadratischen Kegeln in PG(3,q). Kein feldfreier Ausschluss. | Original vollständig beschafft, §§1–5 geprüft |
| Heise: weitere Aufsätze 1976–1981 | 1976 ausdrücklich linear; 1979 Überblick zu auch nichtlinearen Codes, genaue Schranken der nicht zugänglichen Seiten nicht verifiziert. Italienische Aufsätze bleiben Volltextlücken. | Referat / Vorschau / bibliographischer Nachweis |
| Gesamt | **Keine Vorwegnahme von K oder seinem allgemeinen Stärke-4-Korollar gefunden.** Die historische Gegenprüfung erhärtet den ersten Bericht, schließt aber nicht sämtliche bibliographischen Restlücken. | Quellenbezogener Abgleich |

## 1. Notationsübersetzung (wesentlich)

Bei Heise bedeutet ein optimaler `(l,k)`-Code der Ordnung n eine Menge von genau n^k Wörtern der Länge l über beliebigem Alphabet mit n Symbolen, bei der jede Projektion auf k Koordinaten bijektiv ist. In heutiger Notation:

\[
(l,n^k,l-k+1)_n \text{-MDS-Code}
\quad\Longleftrightarrow\quad OA(n^k;k,l,n)\text{ mit Index 1}.
\]

In der Notation von Silverman und Maneri ist dasselbe ein L(n,l,k)-Raum; V(n,l,k) bezeichnet ausdrücklich den **linearen** Spezialfall.

Für Heise–Karzel entspricht eine Laguerre-m-Struktur der Ordnung n einem optimalen (n+m,m+2)-Code: n+m Erzeuger mit je n Punkten, und jede Wahl von m+2 Punkten aus verschiedenen Erzeugern bestimmt eine eindeutige Kette. Die Ketten sind die Codewörter. Insbesondere:

- m=1: Laguerre-Ebene, OA(n³;3,n+1,n).
- m=2: OA(n⁴;4,n+2,n), **genau** das gesuchte Verbot.
- m≥2: OA(n^(m+2);m+2,n+m,n). Kürzen auf m=2 überträgt das neue Verbot auf alle höheren m, sofern n ungerade ≥7.

Ein einzelner (n+1)-Bogen in einer Laguerre-Ebene ist außerdem ein externes Wort mit mindestens n−2 Abstand zu sämtlichen Kreisen; die Existenz eines ganzen Stärke-4-Codes ist eine stärkere Forderung. Eine alte Nichtexistenz einer Erweiterung muss deshalb nicht schon eine Vorwegnahme des geometrischen Hauptsatzes sein.

## 2. Heise und die Kettengeometrien

### 2.1 W. Heise 1978: Original entscheidet die Frage

W. Heise, *Es gibt keinen optimalen (n+2,3)-Code einer ungeraden Ordnung n*, Mathematische Zeitschrift **164** (1978), 67–68, [DOI](https://doi.org/10.1007/BF01214790), [EuDML](https://eudml.org/doc/172767).

**Volltext:** beide Originalseiten über das Göttinger Digitalisierungszentrum erhalten: [S. 67](https://gdz.sub.uni-goettingen.de/iiif/image/gdz:PPN266833020_0164:00000071/full/1800,/0/default.jpg), [S. 68](https://gdz.sub.uni-goettingen.de/iiif/image/gdz:PPN266833020_0164:00000072/full/1800,/0/default.jpg).

Direkt auf S. 67 definiert Heise den optimalen (l,k)-Code wie in §1. Sein Satz lautet demnach: Für jedes ungerade n≥3 existiert kein OA(n³;3,n+2,n), d. h. kein (n+2,n³,n)_n-MDS-Code. Das ist der Stärke-3-Fall der Bush-Schranke. Der Beweis benutzt ein Oval in einer abgeleiteten projektiven Ebene und Qvists Paritätssatz. Er konstruiert in der Laguerre-Ebene n+1 Kreise, die einander paarweise in genau zwei Punkten treffen, und widerspricht damit der hypothetischen Code-Erweiterung. Es geht nicht um eine Menge von n+1 unabhängigen Punkten, welche jeder Kreis höchstens dreimal trifft.

**Besonders entscheidend ist der letzte Absatz auf S. 68:** Heise leitet ausdrücklich die Nichtexistenz optimaler (n+3,4)-Codes ungerader Ordnung ab. Also:

| Stärke | Heises ausgeschlossenes Format | Unser Ziel |
|---|---|---|
| 3 | (n+2,n³,n) | bereits alt |
| 4 | (n+3,n⁴,n) | (n+2,n⁴,n−1) |

Die eine Spalte Unterschied ist real. Heises bewiesener Satz und sein eigenes Stärke-4-Korollar nehmen K nicht vorweg. Für das Paper ist Heise 1978 ein guter historischer Vergleich, gerade weil er ebenfalls ohne Körperstruktur mit Qvist arbeitet.

### 2.2 W. Heise und H. Karzel 1972

*Laguerre- und Minkowski-m-Strukturen*, Rendiconti dell'Istituto di Matematica dell'Università di Trieste **4** (1972), 139–147. [Originalscan im institutionellen Repositorium](https://www.openstarts.units.it/server/api/core/bitstreams/4e9a1978-79ea-40d3-a10a-8c981b6ecf2e/content).

**Volltext:** 9-seitiger Originalscan beschafft, einschlägige Seiten gelesen. Satz 2 (S. 142) gibt |P|=n(n+m), |Ketten|=n^(m+2), |Erzeuger|=n. Direkt anschließend (S. 143) stellen die Autoren fest, dass diese Anzahlen anders als im Möbius-Fall keine Nichtexistenz bestimmter Laguerre-m-Strukturen allein aus den Parametern ergeben. Satz 4 ist eine Konstruktion aus einem Laguerre-m-Kegel in einem projektiven Raum. Satz 5, S. 145, liefert für Ordnung 3 die Existenz für alle m>0; der Fall n=2 wird ebenfalls angegeben. Der anschließende Minkowski-Abschnitt betrifft scharf transitive Permutationsmengen.

**Ergebnis:** Die Arbeit erschließt genau die alternative Terminologie und den Zusammenhang mit optimalen Codes. Sie beweist nicht das gesuchte allgemeine Verbot der Laguerre-2-Strukturen.

### 2.3 H.-R. Halder und W. Heise 1975; W. Heise und H. Seybold 1975

H.-R. Halder, W. Heise, *On the existence of finite chain-m-structures and k-arcs in finite projective spaces*, Geometriae Dedicata **3** (1975), 483–486, [DOI](https://doi.org/10.1007/BF00181379). **Originalvolltext nicht zugänglich.** Verlagsmetadaten, Literaturverzeichnis und relevante Zitation durch die Autoren im folgenden Überblick geprüft.

W. Heise und H. Seybold, *Das Existenzproblem der Möbius-, Laguerre- und Minkowski-Erweiterungen endlicher affiner Ebenen*, Sitzungsberichte der Bayerischen Akademie der Wissenschaften, Jahrgang 1975, S. 43–58 (Band erschienen 1976), [Volltext](https://publikationen.badw.de/en/003384241/003384241.pdf#page=11). **Originalvolltext** eingesehen, S. 52–55 besonders geprüft.

Dort steht auf S. 52, mit Verweis [25] auf Halder–Heise: Eine hypothetische Möbius- oder Laguerre-2-Struktur, die in einem Punkt eine ovoidale Benz-Ebene als Ableitung hat, erzwingt n+2 Punkte in PG(3,n), von denen keine vier koplanar sind. Für n≥4 ist das ausgeschlossen. Der daraus gewonnene Satz (11) schließt Laguerre-m-Strukturen mit m>1 für n=4,5,7 aus, weil die betreffenden kleinen Ebenen eindeutig und ovoidal sind. Die Aussage für alle geraden n>2 im gleichen Satz betrifft **Möbius-**, nicht allgemein Laguerre-m-Strukturen.

**Ergebnis:** Ein bedeutsamer älterer, aber bedingter Erweiterungsausschluss (ovoidale Ableitung) und echte alte Einzelfälle. Keine allgemeine Vorwegnahme durch den tatsächlich zugänglichen Primärtext. Weil Halder–Heises eigenes Original nicht vorliegt, ist dessen vollständige Satzliste nicht unabhängig verifiziert.

### 2.4 Weitere Heise-Arbeiten

- *Optimal codes, n-arcs and Laguerre geometry*, Acta Informatica **6** (1976), 403–406, [Verlagsreferat](https://link.springer.com/article/10.1007/BF00268141). **Nur Referat:** Die angekündigten scharfen Längenschranken betreffen lineare optimale (n,k)-Codes über GF(q); genauer Satzbereich im Original nicht geprüft. Keine belastbare Vorwegnahme beliebiger Codes.
- *Über die maximale Blocklänge optimaler Codes*, in Collatz, Meinardus, Wetterling (Hrsg.), ISNM 46 (1979), 128–134, [Verlagsseite](https://link.springer.com/chapter/10.1007/978-3-0348-5997-4_9), [Originalvorschau S.128–129](https://page-one.springer.com/pdf/preview/10.1007/978-3-0348-5997-4_9). **Teilvolltext:** die zugänglichen zwei Seiten definieren die beliebigen optimalen Codes präzise; das Referat erwähnt allgemeine Existenzfragen und geometrische Längenschranken. Die verbleibenden Seiten 130–134 mit den eigentlichen Schranken sind nicht zugänglich. Daher für die Prioritätsfrage **ungeprüft**, nicht etwa negativ bewiesen.
- *Teoremi di non esistenza di codici ottimali e m-strutture di Laguerre*, Atti Semin. Mat. Fis. Univ. Modena **27**, 45–50 (1978 nach zbMATH, 1979 in der Heise-Bibliographie), [zbMATH 0416.51005](https://api.zbmath.org/v1/document/3647661). **Kein Volltext, kein aussagekräftiges Referat.** In Heise 1978 ist dies Referenz [2] für die ältere allgemeine Schranke l≤n+k−1, nicht für seinen neuen ungeraden Stärke-3-Satz. Die vollständigen Sätze bleiben ungeprüft. Aufgrund des Titels gehört diese Quelle zu den wichtigsten verbleibenden Lücken.
- F. Conti, G. Falkner, W. Heise, *Alcuni teoremi di non esistenza di codici ottimali*, Rend. Mat. (7) **1** (1981), 341–346, [zbMATH-Nachweis](https://api.zbmath.org/v1/document/3758243). **Nur bibliographischer Nachweis.** Verschlagwortet mit linearen und zyklischen Codes; exakte Reichweite ohne Original nicht gesichert.

## 3. Silverman / Maneri / Bruen

### 3.1 R. Silverman 1960

*A metrization for power-sets with applications to combinatorial analysis*, Canadian Journal of Mathematics **12**, 158–176, [Originalvolltext](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/DF910A5CD3881F6ED76480853F61CA47/S0008414X00009846a.pdf/metrization_for_powersets_with_applications_to_combinatorial_analysis.pdf), [DOI](https://doi.org/10.4153/CJM-1960-014-0).

**Volltext**, besonders §4 geprüft. Theorem 4.5 / Cor. 1: Ist die Stärke r≥n, dann ist die Länge k≤r+1. Theorem 4.6 für die maximale Länge k=n+r−1 erzwingt die Kongruenzen binom(n+t−3,t−2)≡0 mod(t−1), 2≤t≤r; das Korollar auf S.171 gibt für ungerades n und r≥3 die alte Schranke k≤n+r−2. Theorem 4.8 liefert den zusätzlichen Ausschluss bei Bruck–Ryser-Ordnungen n≡1 oder 2 mod4 mit geeignetem Primteiler des quadratfreien Anteils, auch für k≥n+r−2. Das betrifft also einige ungerade Nichtprimzahlpotenzen, nicht alle ungeraden n.

**Ergebnis:** Die allgemeine ungerade Schranke bei r=4 bleibt n+2. Kein allgemeiner Ausschluss bei genau dieser Länge.

### 3.2 C. Maneri und R. Silverman 1966

*A Vector-Space Packing Problem*, Journal of Algebra **4**, 321–330, [Originalvolltext](https://www.sciencedirect.com/science/article/pii/002186936690024X), [DOI](https://doi.org/10.1016/0021-8693(66)90024-X). **Volltext** einschließlich Theoremen 1–4 und Beweis S.325–326 gelesen.

Definition 1 unterscheidet beliebige L(n,k,r) von linearen V(n,k,r) (Def. 2). Theorem 1(4–5) sammelt die grundlegenden Schranken, (8) die Bruck–Ryser-Folge; Theorem 2 und Corollary 1 ergeben erneut für ungerades n,r≥3 die obere Länge n+r−2. Theorem 3: Aus einem L(n,k,n−1) folgt eine L(n−1,k−n+2,2)-Konfiguration; Stärke n−1 ist nicht Stärke 4 außer bei n=5.

**Neue historische Präzisierung gegenüber dem Ausgangsbericht:** Theorem 4(2) schließt L(5,7,4) bereits 1966 aus; der vollständig kombinatorische Beweis steht auf S.325–326. Kounias–Petros (1975) und KKÖ (2015) sind somit nicht die frühesten mir jetzt bekannten Quellen für q=5. Theorem 4(1) behandelt beim q=7,r=4-Fall dagegen K₇(4), die **lineare** maximale Länge 8; das ist kein allgemeiner nichtlinearer Satz.

### 3.3 C. Maneri und R. Silverman 1971

*A combinatorial problem with applications to geometry*, J. Combin. Theory A **11**, 118–121, [Originalvolltext](https://www.sciencedirect.com/science/article/pii/0097316571900367), [DOI](https://doi.org/10.1016/0097-3165(71)90036-7). **Volltext**, Theorem auf S.120 und Beweis geprüft.

Für r≥4, n>2 und n≡1,2,4,5 mod9 wird L_n(r)≤n+r−2 gezeigt, wobei L_n(r) die maximale Länge eines beliebigen L-Codes bezeichnet. Der Beweis schließt L(n,n+3,4) aus; Stärke 4 mit Länge n+2 bleibt davon unberührt. Die weiteren Aussagen zu K_n(n−1) betreffen lineare Codes bei gerader Feldordnung.

### 3.4 A. A. Bruen und R. Silverman 1983

*On the Non-Existence of Certain M.D.S. Codes and Projective Planes*, Math. Z. **183**, 171–175, [EuDML](https://eudml.org/doc/173313), [Originalscan S.171–175 im GDZ, Start](https://gdz.sub.uni-goettingen.de/iiif/image/gdz:PPN266833020_0183:00000177/full/1600,/0/default.jpg).

**Originalvolltext jetzt beschafft und geprüft**, fünf Seiten (vorheriger Bericht stützte sich nur auf Sekundärangaben).

Theorem 4: L(n,n+2,3) mit n>2 setzt 4|n voraus. Theorem 5: die maximale Länge n+r−1, r≥4, n≥6 setzt n≡0 oder 2 mod9 voraus. Theorem 6 (S.175, via Kürzen): Existenz eines L(n,n+r−1,r) bei r≥4,n>2 setzt 36|n voraus. Bei r=4 lautet all dies n+3, **nicht n+2**. Die Paritätsargumente in Theorem 2/Corollary 3 betreffen Hyperovale einer projektiven Ebene der geraden Ordnung n≡2 mod4. Sie schließen nicht den ungeraden Laguerre-Bogen aus.

**Ergebnis:** starke ältere Kongruenzbedingungen, keine Vorwegnahme von K.

## 4. Sonnino 1995: bisherige wichtigste Volltextlücke geschlossen

A. Sonnino, *k-archi nei piani di Benz*, Note di Matematica **15**(1) (1995), 111–119, [DOI](https://doi.org/10.1285/i15900932v15n1p111), **[neuer funktionierender Original-PDF-Link](https://ese-journals.unisalento.it/index.php/notemat/article/download/i15900932v15n1p111/774)**.

**Volltext:** Originalscan mit allen neun Seiten beschafft. Definition 1.1, Lemma 2.2, Proposition 2.1, der gesamte Laguerre-Teil §§4–5 und die übrigen Abschnitte geprüft.

- Definition 1.1, S.111: paarweise nichtparallele Punkte, höchstens drei auf jedem Kreis; genau unser Bogenbegriff.
- Proposition 2.1, S.112: Ein Laguerre-Bogen hat höchstens q+1 Punkte. Das im Text verneinte *massimale* meint hier nach Definition 2.1 die Größe q+2, **nicht q+1**. Diese leicht missverständliche Stelle nimmt K also nicht vorweg.
- Proposition 2.3 bestimmt die vier Sekantenzahlen eines Bogens durch k,q und den Typ der Benz-Ebene. Bei einer (q+1)-Transversalen genügt diese Zählung allein nicht zum Ausschluss.
- **Lemma 4.1, S.117**, von Bisi–Rinaldi 2000 als Vorläufer benutzt: Für Laguerre-Ebenen **auf quadratischen Kegeln in PG(3,q)** und ungerades q wird k≤q behauptet. Der Beweis beruft sich über Hirschfeld auf die Klassifikation der (q+1)-Bögen als verdrillte Kubiken und darauf, dass der Kegelvertex einer solchen Kubik angehört. Das ist die klassische/miquelsche Situation. Die Beschränkung auf den Kegel steht explizit in der Satzaussage. Das Papier formuliert dort keinen Mindestwert q≥5; bei q=3 ist die wörtliche Behauptung falsch, wie schon der ternäre 4er-Bogen zeigt (Bisi–Rinaldi 2000 behandelt q=3 ausdrücklich als Ausnahme und gibt q≥5 korrekt an). Für den relevanten Bereich q≥7 ist die klassische Aussage durch Bisi–Rinaldi eindeutig bestätigt.
- §3, Proposition 4.1 und Lemma 4.2 betreffen insbesondere Möbius-Ebenen bzw. weitere klassische Projektivgeometrie, nicht den feldfreien ungeraden Laguerre-Ausschluss.

**Ergebnis:** Sonnino ist definitiv ein Prioritätsbeleg für den klassischen geometrischen Spezialfall, aber sein Original enthält keine entsprechende feldfreie Aussage für ungerade Ordnungen. Damit ist die im ersten Bericht offen gebliebene Sonnino-Quelle erledigt.

## 5. Weitere historische Terminologie

Bei der Suchkette zu „transversal 4-design“, „extension of Laguerre planes“, „Kettengeometrie“, „Laguerre-m-Struktur“ und „optimal code“ erschien insbesondere M. L. H. Willems, *Optimal Codes, Laguerre and Special Laguerre i-Structures*, European J. Combinatorics **4** (1983), 87–92, [DOI](https://doi.org/10.1016/S0195-6698(83)80010-9), und M. L. H. Willems / J. A. Thas, *A Note on the Existence of Special Laguerre i-Structures and Optimal Codes*, ebenda, 93–96, [Bibliographie Thas](https://cage.ugent.be/~jat/JATHPUB.html). Die Originale blieben unzugänglich. Der [zeitgenössische Vortragsbericht von Willems](https://oda.mfo.de/bitstream/handle/mfo/1090/full-text.pdf?isAllowed=y&sequence=1#page=19) benennt direkt die Übersetzung: special Laguerre-i-Strukturen ↔ optimale (n+i+1,i+2)-Codes; gewöhnliche Laguerre-i-Strukturen ↔ optimale (n+i,i+2)-Codes, in seiner Untersuchungsrichtung für **gerades** n. Der Vortragsbericht liefert notwendige Bedingungen für diese Bereiche, aber keine genaue Liste aller Schranken. Keine Vorwegnahme des ungeraden Stärke-4-Satzes daraus belegbar; Originale ungeprüft.

Die alternative Terminologie findet somit tatsächlich die historisch einschlägige Literatur. Sie kehrt aber in den zugänglichen Sätzen stets zu einem der vier anderen Bereiche zurück: Stärke 3, maximaler Bush-Länge, kleinen alphabetischen Einzelfällen oder einer klassischen bzw. ovoidalen Ableitung.

## 6. Konsequenz für die Einreichung

Ich würde die Prioritätsformulierung des Ausgangsberichts beibehalten, aber ergänzen:

- Sonnino 1995, Lemma 4.1 (klassischer Kegel), zusammen mit Bisi–Rinaldi 2000, Prop. 2, als geometrische Vorgängerquelle.
- Heise 1978, S.67–68, als historischen feldfreien Stärke-3-/q+3-Ausschluss und Heise–Karzel 1972 als Notationsbrücke.
- Heise–Seybold 1975, S.52, für den ovoidalen Erweiterungsausschluss.
- Maneri–Silverman 1966, Theorem 4(2), als noch älteren Beleg für q=5.

Empfohlener englischer Ergänzungssatz (eigene Formulierung): *In the terminology of Heise and Karzel, the coding-theoretic corollary excludes Laguerre 2-structures of odd order at least seven. The earlier theorem of Heise (1978) excludes optimal (q+2,3)-codes and, by shortening, optimal (q+3,4)-codes; it does not exclude the shorter optimal (q+2,4)-codes.*

Verbleibende Ungewissheit sind insbesondere die nicht im Volltext zugänglichen Arbeiten Heises zur maximalen Blocklänge (1979), die italienische Laguerre-m-Arbeit 1978/79 und Halder–Heise 1975. Diese Lücken sind ausdrücklich dokumentiert, nicht als negative Volltextprüfungen gewertet. Der Befund bleibt: **Kein älterer Beweis des allgemein ungeraden Satzes K oder des allgemeinen Ausschlusses von OA(q⁴;4,q+2,q) gefunden.**
