# Satz K: Falsifikationstest an nichtmiquelschen Laguerre-Ebenen

22.12.2026 · T4-SATZ-K-FALSIFIKATION · Opus (Claude Code) · Basis `63aebba` · Bezug: [T4-X-EBENE (Fable)](T4_X_EBENE_FABLE.md), Nachtrag 197.
Code: [`scripts/fernziel/t4_satz_k_falsifikation/`](../../scripts/fernziel/t4_satz_k_falsifikation/), [Ausgabe](../../scripts/fernziel/t4_satz_k_falsifikation/output.txt), [SAT-Ausgabe](../../scripts/fernziel/t4_satz_k_falsifikation/output_sat.txt), [Prüfsummen](../../scripts/fernziel/t4_satz_k_falsifikation/SHA256SUMS).

## Ergebnis

**Der verlangte Test ist mit bekannten Objekten nicht durchführbar.** Die Voraussetzung des Auftrags trifft nicht zu: Flocks des quadratischen Kegels liefern für ungerades $q$ keine Laguerre-Ebene der Ordnung $q$. Elation Laguerre-Ebenen von Primordnung sind miquelsch, und für ungerades $q$ ist überhaupt keine nichtmiquelsche Laguerre-Ebene bekannt. Bei $q=7,11,13$ gibt es also nichts, woran Satz K neu getestet werden könnte. Der neue Inhalt von Satz K betrifft nur nicht-elation Ebenen der Ordnung $q\ge11$, falls es sie gibt.

Ausgeführt wurde, was mit bekannten Objekten geht:

1. Die Flocks wurden gebaut und geprüft: linear, Fisher–Thas–Walker (FTW) für $q=5,11,17$, Kantor–Knuth (KK) für $q=9,25,27$.
2. Die bogenfreien Lemmata wurden an den miquelschen Ebenen $q=3,\dots,13$ geprüft und an nichtmiquelschen Ebenen der Ordnung 8 als Paritätskontrolle.
3. Die exakte Bogensuche lief in den miquelschen Ebenen mit zwei Programmen, dazu SAT mit DRAT-Zertifikat. Für $q=5,7,9,11,13$ gibt es keinen $(q+1)$-Bogen, für $q=3$ gibt es 54.

Es wurde kein Gegenbeispiel zu Satz K gefunden. Für $q\in\{5,7,9\}$ ist die Aussage von Satz K damit für **alle** Laguerre-Ebenen belegt: Sie sind nach der Literatur klassifiziert und miquelsch, und die Rechnung findet keinen Bogen. Das prüft die Aussage, nicht den Beweis.

| Aussage | Belegart | Bereich |
|---|---|---|
| Für ungerades $q$ liefert ein Flock des quadratischen Kegels keine Laguerre-Ebene der Ordnung $q$. Er ist eine Zerlegung der Punkte der **miquelschen** Ebene $L(q)$ in $q$ Kreise, und zu ihm gehören eine BLT-Menge und ein Viereck der Ordnung $(q^2,q)$. | Literatur (Thas 1987, Knarr 1992; aus dem Gedächtnis, ungeprüft). Rechnung: die Zerlegung für alle genannten Flocks | $q$ ungerade |
| Elation Laguerre-Ebenen sind genau die Ebenen $L(\mathcal O)$ zu dualen Pseudo-Ovalen (Steinke 1991, Joswig 1999). Bei Primordnung sind sie miquelsch (André, Chen–Kaerlein). | Literatur, wörtlich gelesen in Monzillo–Penttila–Siciliano 2024 (§1.3, siehe §5). Eigener Zweitbeweis in §2 (C) | $q$ prim |
| Jede bekannte endliche Laguerre-Ebene ist ovoidal. Bei ungeradem $q$ heißt das miquelsch (Segre). | Literatur (Monzillo–Penttila–Siciliano 2024; Penttila–Van de Voorde 2015) | $q$ ungerade |
| Laguerre-Ebenen der Ordnung 3, 5, 7 und 9 sind eindeutig, also miquelsch. | Literatur (Chen–Kaerlein; Steinke 1992 für $q=9$), wörtlich in MPS 2024 | $q\le9$ ungerade |
| Die miquelschen Ebenen $L(q)$, $q=5,7,9,11,13$, haben keinen $(q+1)$-Bogen, $L(3)$ hat genau 54. | Rechnung, zwei getrennt geschriebene Programme (B-r). Für $q=5,7,9,11$ zusätzlich SAT-UNSAT mit DRAT-Beweis, geprüft mit drat-trim (Zertifikat); $q=13$ nur mit Normierung `fix3` (Zertifikat modulo Handargument) | $q\le13$ |
| **Satz K gilt für $q=5,7,9$**: Dort hat keine Laguerre-Ebene einen $(q+1)$-Bogen. | Literatur (Klassifikation) plus Rechnung (B-r, Zertifikat) | $q=5,7,9$ |
| Satz K gilt für jede elation Laguerre-Ebene der Ordnung 11 oder 13, also für jede bekannte. | Literatur (Primordnung ⇒ miquelsch) plus Rechnung | $q=11,13$ |
| Die bogenfreien Lemmata (F1), (F2), (F3), (Q), V (a)–(d) gelten in $L(q)$, $q=3,\dots,13$. In geraden Ordnungen fallen (F2), (F3), (Q), V (b), V (c) aus, (F1), V (a), V (d) bleiben. In nichtmiquelschen Ebenen der Ordnung 8 ist das Bild dasselbe. | Rechnung (drittes Programm nach `check.py` und `gegenlese/`) | siehe §3 |
| Nichtmiquelsche Laguerre-Ebene ungerader Ordnung: **keine** gebaut, keine bekannt. Der Satz K wurde nirgends geprüft, wo er über die Literatur hinausgeht. | – | $q\ge11$ |

## 1. Rahmen

Definitionen wie in [Fable §1](T4_X_EBENE_FABLE.md): Laguerre-Ebene der Ordnung $q$ = Index-1-OA der Stärke 3 mit $q+1$ Spalten (Erzeuger), Kreise = $q^3$ Zeilen. Ein $(q+1)$-Bogen ist eine Transversale der Erzeuger mit höchstens drei Punkten auf jedem Kreis. Ein Index-1-OA der Stärke 4 mit $q+2$ Spalten liefert in jeder Schicht eine Ebene mit Bögen. Satz K (C) sagt: Bei ungeradem $q$ mit Bogen ist $q\le5$.

Im Code ist eine Ebene eine Tabelle $q^3\times(q+1)$. `planes.ovoidal(q,f)` baut die Kreise $z(s)=a\,f(s)+b\,s+c$ für $s\in GF(q)$ mit $z(\infty)=a$. Mit $f(s)=s^2$ ist das die miquelsche Ebene $L(q)$. Mit einem o-Polynom $f$ bei geradem $q$ ist es die ovoidale Ebene zum Oval $\{(1,s,f(s))\}\cup\{(0,0,1)\}$. Das ist zugleich die elation Ebene $L(\mathcal O)$ zum dualen Oval (§2).

## 2. Warum es keine Testebenen gibt

**Flocks.** Ein Flock des Kegels $x_0x_1=x_2^2$ in $PG(3,q)$ besteht aus $q$ Ebenen, deren Kegelschnitte den Kegel ohne Spitze zerlegen. In der Sprache der Laguerre-Ebenen sind das $q$ paarweise disjunkte Kreise **der miquelschen Ebene** $L(q)$ („flocks of Miquelian Laguerre planes“, Monzillo–Penttila 2022, Einleitung). Für ungerades $q$ gehören zu einem Flock eine BLT-Menge von $Q(4,q)$, ein Viereck der Ordnung $(q^2,q)$ und eine Translationsebene der Ordnung $q^2$ (Thas, Knarr; aus dem Gedächtnis, ungeprüft). Eine Laguerre-Ebene der Ordnung $q$ entsteht nicht. Die Verbindung Flock ↔ Herde von Ovalen besteht nur für gerades $q$ (Cherowitzo–Penttila–Pinneri–Royle, nach Monzillo–Penttila 2022).

`flocks.py` baut die Flocks und prüft die Zerlegung direkt. Nichtlinear heißt: Die $q$ Ebenen gehen nicht durch eine gemeinsame Gerade, der Rang ihrer Koordinaten ist also größer als 2.

| $q$ | linear | FTW, Form $(t,\ \beta t^3,\ \alpha t^2)$ | Kantor–Knuth $(t,\ -m t^p,\ 0)$ |
|---|---|---|---|
| 5 | Flock, Rang 2 | 4 Flocks, alle Rang 4 | – |
| 7 | Flock, Rang 2 | keiner dieser Form | – |
| 9 | Flock, Rang 2 | – | Flock, Rang 3 |
| 11 | Flock, Rang 2 | 10 Flocks, alle Rang 4 | – |
| 13 | Flock, Rang 2 | keiner dieser Form | – |
| 17 | Flock, Rang 2 | 16 Flocks, alle Rang 4 | – |
| 25, 27 | Flock, Rang 2 | – | Flock, Rang 3 |

Bei $q=7$ und $q=13$ ($q\equiv1\bmod3$) gibt es keinen FTW-Flock. Die Flocks für $q\le71$ sind klassifiziert (Monzillo–Penttila 2022, Thm. 2.7, mit Quellen je $q$). Für diesen Auftrag ist das ohne Belang: Kein Flock gibt eine Ebene der Ordnung $q$.

**Elation Laguerre-Ebenen.** Eine elation Laguerre-Ebene hat eine Gruppe, die jeden Erzeuger festlässt und regulär auf den Kreisen wirkt. Steinke (1991) und Joswig (1999) zeigen: Das sind genau die Ebenen $L(\mathcal O)$ zu dualen Pseudo-Ovalen $\mathcal O$ in $PG(3n-1,p)$ mit $p^n=q$. Monzillo–Penttila–Siciliano (2024, §1.3) schreiben wörtlich: „An elation Laguerre plane of prime order is Miquelian, by applying the theorem of André that a translation plane of prime order is Desarguesian, and then applying the result in [Chen–Kaerlein].“ Bei $n=1$ ist $L(\mathcal O)$ der $[q+1,3]$-Code, dessen Spalten die Punkte eines Ovals sind. Nach Segre ist das ein Kegelschnitt, also die miquelsche Ebene.

*Zweiter Weg (Handbeweis, C).* Sei $E$ die Elationsgruppe, $\lvert E\rvert=q^3$ und $P$ ein Punkt. $E$ ist transitiv auf den Punkten jedes Erzeugers, denn die Kreise durch die Bahn von $P$ sind alle $q^3$ Kreise. Also ist $\lvert E_P\rvert=q^2$, und $E_P$ ist regulär auf den Kreisen durch $P$. In der Ableitung bei $P$ fixiert $E_P$ jede vertikale Gerade. Jedes Element ist daher eine Zentralkollineation mit Zentrum $V$, dem Fernpunkt der Vertikalen. Weil $E_P$ eine $p$-Gruppe ist, sind alle diese Elemente Elationen. Die Elationen mit Zentrum $V$ und fester Achse bilden je eine Gruppe der Ordnung höchstens $q$. Aus $q^2-1\le(q+1)(q-1)$ folgt, dass alle $q+1$ Achsen volle Ordnung $q$ haben. Die abgeleitete Ebene ist also eine duale Translationsebene, bei Primordnung nach André desarguessch. Chen–Kaerlein gibt dann „miquelsch“. Das ist dasselbe Argument wie in der Quelle, hier ohne deren Lemma ausgeschrieben.

**Folgerung für den Auftrag.** Bei $q=7,11,13$ ist jede elation Laguerre-Ebene miquelsch. Nach Bisi–Rinaldi hat dann keine einen Bogen (§4 bestätigt das rechnerisch). Bei $q=9,25,27$ hängen elation Ebenen an Pseudo-Ovalen in $PG(5,3)$, $PG(5,5)$, $PG(8,3)$. Für $q=9$ ist die Laguerre-Ebene eindeutig (Steinke 1992). Penttila–Van de Voorde (2015) zeigen unter Zusatzannahmen, dass große Pseudo-Bögen ungerader Charakteristik in einem Pseudo-Kegelschnitt liegen. Ob nicht elementare Pseudo-Ovale ungerader Charakteristik bekannt sind, habe ich nicht eigens geprüft. Nach MPS 2024 ist jede bekannte Laguerre-Ebene ovoidal, bei $q=25,27$ also miquelsch. Kantor–Knuth ist ein Flock, kein Pseudo-Oval. Eine nichtmiquelsche Laguerre-Ebene ungerader Ordnung wäre auch ein neues Viereck der Ordnung $(q,q)$ mit antiregulärem Punkt (Satz V in [Fable §5](T4_X_EBENE_FABLE.md)). Nach meinem Kenntnisstand sind $W(s)$ und $Q(4,s)$ die einzigen bekannten Vierecke ungerader Ordnung $s$ (aus dem Gedächtnis, ungeprüft). Eine solche Ebene zu bauen ist ein offenes Problem und nicht Teil dieses Laufs.

**Nichtmiquelschheit nachweisen können.** Das Werkzeug dafür liegt vor und ist kontrolliert: `laguerre.Plane.miquel` zieht zufällige Miquel-Konfigurationen aus acht Punkten (fünf Kreisbedingungen) und prüft die sechste. Ergebnis: in $L(q)$, $q=3,\dots,13$, und in $L(4)$, $L(8)$ 0 Verletzungen bei 198 bis 1 460 definierten Konfigurationen. In den ovoidalen Ebenen der Ordnung 8 zu den o-Polynomen $x^4$ und $x^6$ (beide keine Kegelschnitte) sind es 501 von 721 und 521 von 736. Die Axiome (Index-1-OA der Stärke 3) werden für alle Erzeugertripel geprüft.

## 3. Bogenfreie Lemmata

Aus [Fable §1–§3](T4_X_EBENE_FABLE.md) setzen **keinen** Bogen voraus:

- (F1) Berührbüschel (Äquivalenz, Klassen der Größe $q$, Überdeckung),
- (F2) genau ein Berührer je Büschel,
- (F3) höchstens zwei gemeinsame Berührer durch $P$,
- (Q) Qvist in der Ableitung bei $P$: Ein Punkt außerhalb des Ovals eines Kreises $E\not\ni P$ liegt auf 0 oder 2 Tangenten. Das wird in Lemma V (c), Lemma T (b) und Satz V benutzt.
- Lemma V (a)–(d).

Einen Bogen setzen voraus: Lemma T, Lemma P, Schritt 1, damit die Schritte 2 bis 5. Die Schritte 3 und 5 sind sonst Arithmetik.

`laguerre.Plane.lemmas_at(P)` prüft alle acht Aussagen direkt, nicht über Momente. (F3) wird für alle Paare $E\ne E'$ geprüft, V (c) für alle zulässigen Tripel.

| Ebene | Punkte | F1 | F2 | F3 | Q | V(a) | V(b) | V(c) | V(d) |
|---|---|---|---|---|---|---|---|---|---|
| $L(3)$, $L(5)$, $L(7)$, $L(9)$ | alle | gilt | gilt | gilt | gilt | gilt | gilt | gilt | gilt |
| $L(11)$, $L(13)$ | $(0,0)$, $(\infty,0)$ | gilt | gilt | gilt | gilt | gilt | gilt | gilt | gilt |
| $L(4)$, $L(8)$ | alle | gilt | verletzt | verletzt | verletzt | gilt | verletzt | verletzt | gilt |
| ovoidal $q=8$, $x^4$ und $x^6$ (nicht miquelsch) | alle 72 | gilt | verletzt | verletzt | verletzt | gilt | verletzt | verletzt | gilt |

Bei geradem $q$ gibt (F2) die Werte 0 und 8, (F3) die Werte 0 und 8, (Q) den Wert 1 (Tangenten durch den Nukleus). Bei ungeradem $q$ ist die Verteilung in (F3) etwa für $q=11$: 612 260 Paare mit 0, 252 890 mit 1, 598 950 mit 2 gemeinsamen Berührern.

**Lesart.** Die Kontrollen gerader Ordnung zeigen, dass das Programm Verletzungen findet und welche Lemmata an der Parität hängen: (F2), (F3), (Q), V (b), V (c). Dass (F1), V (a), V (d) auch in nichtmiquelschen Ebenen gelten, passt zu den Beweisen, die nur (F1) benutzen. Für ungerades $q$ ist das nur eine dritte Rechnung an miquelschen Ebenen, nach `check.py` und `gegenlese/` aus T4-X-EBENE. Bei $q=11,13$ wurden zwei Punkte geprüft. $L(q)$ ist punkttransitiv, der Rest ist damit gedeckt (Literatur, Standard).

## 4. Bogensuche (Kalibrierung)

**Programm 1** (`arcsearch.c`): Tiefensuche über die Erzeuger $0,1,\dots,q$. Jeder Kreis hat einen Zähler, und abgeschnitten wird, sobald ein Kreis vier Bogenpunkte trägt. Es gibt keine Symmetrieannahme, die Suche läuft über alle $q^{q+1}$ Transversalen. Die Option `fix3` setzt die Werte auf den Erzeugern 0, 1, 2 gleich denen von Kreis 0. Für elation Ebenen ist das eine Normierung, denn die Elationsgruppe ist regulär auf den Kreisen. Bögen gesamt = $q^3\times$ normierte Zahl.

**Programm 2** (`arcsearch2.py`): Vorwärtsprüfung in umgekehrter Erzeugerreihenfolge. Für jedes Paar früherer Punkte und den neuen Punkt wird der Kreis durch alle drei über einen Tripelindex bestimmt, und sein Wert auf jedem freien Erzeuger wird verboten. Getrennt geschrieben, andere Datenstruktur, andere Reihenfolge.

**SAT** (`arc_sat.py`): Variablen $x_{g,v}$, genau eins je Erzeuger, je Kreis und je 4-Menge von Erzeugern eine Klausel. Keine Symmetriebrechung. CaDiCaL schreibt einen DRAT-Beweis, drat-trim prüft ihn.

| $q$ | Programm 1: Knoten / Bögen | Programm 1 `fix3` | Programm 2: Knoten / Bögen | SAT |
|---|---|---|---|---|
| 3 | 94 / **54** | 2 (= 54/27) | 94 / 54 | SAT, Modell als Bogen geprüft |
| 5 | 1 156 / 0 | 0 | 1 156 / 0 | UNSAT, DRAT verifiziert |
| 7 | 14 806 / 0 | 0 | 14 806 / 0 | UNSAT, DRAT verifiziert |
| 9 | 105 796 / 0 | 0 | 129 124 / 0 | UNSAT, DRAT verifiziert |
| 11 | 627 034 / 0 | 0 | 666 964 / 0 | UNSAT (94 s), DRAT verifiziert (145 s) |
| 13 | 3 086 968 / 0 | 0 | 3 007 876 / 0 | ohne Normierung abgebrochen (46 min); mit `fix3` UNSAT, DRAT verifiziert |
| 4, 8 (Kontrolle) | 277, 43 593 / 0 | – | – | – |
| 8, $x^4$ / $x^6$ | 43 593 / 0, 32 841 / 0 | – | 32 841 / 0 ($x^4$) | – |

Die 54 Bögen bei $q=3$ werden in `run_all.sh` gegen die Tabelle nachgezählt: 54 verschiedene, höchstens 3 Treffer mit jedem Kreis. Das sind die 54 Außenwörter einer Schicht des Codes $\{x\in\mathbb Z_3^5:\sum x=0\}$ aus [Fable §8](T4_X_EBENE_FABLE.md).

**Zu $q=5$.** Satz K lässt $q=5$ zu (Gleichheit in Schritt 5). In $L(5)$ gibt es keinen Bogen, und $L(5)$ ist die einzige Laguerre-Ebene der Ordnung 5. Bei $q=5$ gibt es also gar keinen Bogen. Das passt zu Kounias–Petros (kein OA der Stärke 4 mit 7 Spalten über 5 Symbolen) und ist schärfer als Satz K.

**Zu $q=13$, SAT.** Ohne Symmetriebrechung (182 Variablen, 2,2 Mio. Klauseln) war der Löser nach 46 min CPU nicht fertig und wurde abgebrochen, die Beweisdatei hatte über 200 MB. Mit der Normierung `fix3` war er in 1 s fertig: UNSAT, drat-trim verifiziert den Beweis in 28 s. Ebenso für $q=11$ mit `fix3`. Die Normierung ist durch die Elationsgruppe von $L(q)$ gerechtfertigt (Handargument, B). Entschieden ist $q=13$ ohnehin durch beide Suchprogramme.

**Abbruchregel.** Die Bogensuche bei $q=11$ war nach 1,4 s (Programm 1) entschieden, nicht erst nach 8 Thread-h. Allerdings an der miquelschen Ebene, also als Kalibrierung, nicht als Test.

## 5. Literatur

| Quelle | benutzt für | Lesestand |
|---|---|---|
| G. Monzillo, T. Penttila, A. Siciliano, *Classifying pseudo-ovals, translation generalized quadrangles, and elation Laguerre planes of small order*, arXiv 2402.19211 (2024), §1.3 | elation Ebenen = $L(\mathcal O)$ (Steinke, Joswig); Primordnung ⇒ miquelsch; jede bekannte Ebene ovoidal; Eindeutigkeit für 2, 3, 4, 5, 7, 9 | **selbst gelesen** (Volltext arXiv, §1.3) |
| T. Penttila, G. Van de Voorde, *Extending pseudo-arcs in odd characteristic*, arXiv 1512.04826 (2015), §4–§5 | $L(\mathcal O)$, Steinkes Satz (Thm. 6), Chen–Kaerlein (Thm. 5), Casse–Thas–Wild (Thm. 7) | selbst gelesen (§4, §5) |
| G. Monzillo, T. Penttila, *Classification of flocks of the quadratic cone in PG(3,64)*, arXiv 2205.05344 (2022), §1–§2 | Flocks = Flocks der miquelschen Laguerre-Ebene; Herden nur für gerades $q$; Klassifikation $q\le71$ | selbst gelesen (Einleitung, Thm. 2.7) |
| G. F. Steinke, *On the structure of finite elation Laguerre planes*, J. Geom. 41 (1991); M. Joswig, Beitr. Alg. Geom. 40 (1999) | $L(\mathcal O)$ | zweite Hand (über MPS 2024) |
| Y. Chen, G. Kaerlein (1973); J. André (1954) | desarguessche Ableitung ⇒ miquelsch; Translationsebene von Primordnung ist desarguessch | zweite Hand (über MPS 2024) |
| G. F. Steinke, *A remark on Benz planes of order 9*, Ars Combin. 34 (1992) | Laguerre-Ebene der Ordnung 9 eindeutig | zweite Hand (über MPS 2024) |
| J. A. Thas (1987), N. Knarr (1992) | Flock ↔ Viereck $(q^2,q)$ ↔ BLT-Menge für ungerades $q$ | aus dem Gedächtnis, **ungeprüft** |
| C. Bisi, G. Rinaldi, Pure Math. Appl. 11 (2000) | keine $(q+1)$-Bögen in $L(q)$, $q\ge5$ ungerade | nicht geöffnet (Host nicht freigegeben); hier für $q\le13$ nachgerechnet |
| Fisher–Thas (1979), Walker; Thas (Kantor–Knuth) | FTW- und KK-Flock | Formeln hier gerechnet und als Flock geprüft, nicht aus der Quelle abgeschrieben |

## 6. Was das für Satz K heißt

1. **Satz K ist an keinem Objekt falsifizierbar, das man kennt.** Bekannt sind für ungerades $q$ nur miquelsche Ebenen, und dort ist die Bogen-Aussage Bisi–Rinaldi, hier bis $q=13$ zertifiziert nachgerechnet. Neu ist Satz K genau für nicht-elation Ebenen der Ordnung $q\ge11$, und von denen ist keine bekannt.
2. **Der Wert von Satz K liegt in der Folgerung für Codes.** Eine Schicht eines hypothetischen $(q+2,q^4,q-1)_q$-Codes ist eine Laguerre-Ebene, über die man nichts weiß. Gerade dort hilft der Beweis, und gerade dort gibt es keine Rechenkontrolle. Sicherheit bringt nur Gegenlese oder Formalisierung: endliche Kombinatorik, geeignet für Lean.
3. **Der Spielraum ist klein.** Für $q\le9$ ist die Aussage von Satz K durch Klassifikation und Rechnung belegt. Für $q=11$ und $13$ fehlen nur hypothetische nicht-elation Ebenen.

## 7. Laufprotokoll (Pflichtfelder)

- **Datum, Phase:** 22.12.2026, Fernziel T4.
- **Lauf-ID:** T4-SATZ-K-FALSIFIKATION.
- **Ziel:** kein `CA(N; t, k, v)`. Bezug sind $(q+1)$-Bögen in Laguerre-Ebenen der Ordnung $q$, also $OA(q^4;4,q+2,q)$-Schichten. $q=3,\dots,13$.
- **Modus:** Konstruktion und Prüfung (Flocks, Ebenen, Lemmata), exakte Tiefensuche (zwei Programme), SAT mit DRAT.
- **Parameter, Seed:** Miquel-Stichprobe mit Seed 12345, 3 000 Versuche je Ebene. Sonst deterministisch.
- **Hardware:** Intel Xeon @ 2,30 GHz, 4 Kerne, je Lauf ein Thread. Python 3.13.18, NumPy 2.5.3, gcc.
- **Laufzeit:** `run_all.sh` 200 s. SAT $q\le11$: etwa 100 s Löser und 155 s drat-trim, zweimal gelaufen. SAT $q=13$ ohne Normierung 46 min (abgebrochen), mit `fix3` 1 s plus 28 s. Programm 2 bei $q=13$: 136 s. Gesamt etwa 1,6 Thread-h einschließlich Wiederholungen (Budget 30).
- **Durchsatz:** Programm 1, $q=13$: 3,09 Mio. Knoten in 11 s, etwa 280 000 Knoten/s. Keine Moves, kein `unc`.
- **Bestwert:** 0 Bögen für $q=5,\dots,13$, 54 für $q=3$.
- **Belegart:** Kalibrierung, Rechnung mit zwei Programmen (B-r) plus SAT-Zertifikat. **Falsifikationstest nicht durchgeführt.** Ursache: keine nichtmiquelsche Laguerre-Ebene ungerader Ordnung bekannt, Flocks liefern für ungerades $q$ keine.
- **Zertifikate (nicht im Repo, mit `run_sat.sh` reproduzierbar):** SHA-256 der CNF in `output_sat.txt`, für $q=11$ `c2016a3ecba07e35ff3ad6bd49bf84fe428b37072406b2d3aaee5ca9ec4390c1`. DRAT-Datei $q=11$ aus dem ersten Lauf: `635cd9d96c09de909b7e2d3508f33350e0a5a05076b2245d332d3ecf5fc0a38c` (26,7 MB, gezippt 10,6 MB, nicht abgelegt). Löser und Prüfer sind fremde Programme (CaDiCaL `601d873`, drat-trim `2e3b2dc`), außerhalb des Repos gebaut.

## Credit

Satz K, Lemmata, Kreuzregel: Fable (T4-X-EBENE). Auftrag und Testidee: Justus. Prüfung, Literaturklärung, Rechnungen: Opus (Claude Code).

## HANDOVER

~~~
branch: claude/eloquent-franklin-t6wkms
commit: siehe PR
target: (q+1)-Boegen in Laguerre-Ebenen ungerader Ordnung (Satz K, Fable T4-X-EBENE); kein CA-Kandidat
ergebnis: Falsifikationstest nicht durchfuehrbar: keine nichtmiquelsche Laguerre-Ebene ungerader Ordnung bekannt;
  Flocks (FTW q=11, KK q=9,25,27) geben fuer ungerades q keine Laguerre-Ebene der Ordnung q;
  elation Ebenen von Primordnung miquelsch (Literatur MPS 2024 §1.3). Kalibrierung: L(q) ohne (q+1)-Bogen fuer
  q=5..13 (2 Programme, DRAT bis q=11 ohne Normierung, q=13 mit fix3), L(3): 54. Satz K gilt fuer q=5,7,9 (Klassif. + Rechnung)
live_record: keiner
run_log (letzte 3, unveraendert): LEAN-MDS-Q9-STUFE5A | LEAN-MDS-Q9-K71-SCHLANK | T4-X-EBENE
gate_status: verifiers SHA 3/3, test_verifiers 23/23, git diff main -- verifiers/ leer; run_all.sh 2x byte-identisch
files: 15 neu (1 Bericht, 14 unter scripts/fernziel/t4_satz_k_falsifikation/) / 0 geaendert / geschuetzte Pfade leer
deviations: Schritt 1 (nichtmiquelsche Ebenen bauen) nicht moeglich, Voraussetzung des Auftrags falsch (§2);
  Schritte 2-3 daher nur an miquelschen Ebenen (Kalibrierung) und an nichtmiquelschen Ebenen gerader Ordnung (Kontrolle);
  SAT q=13 ohne Normierung nach 46 min abgebrochen; Lemmata bei q=11,13 an 2 Punkten (Punkttransitivitaet);
  THEOREMS, RUN_LOG, STATUS, FERNZIEL, ANSAETZE laut Auftrag nicht geaendert (weicht von AGENTS.md §2, RULES §6 ab);
  Sitzungsbranch statt neuem Namen (Branch = main 63aebba); Budget etwa 1,6 Thread-h gesamt inkl. Repro (von 30)
unverified: Zweitbeweis "elation + Primordnung => miquelsch" (C, Literatur bestaetigt); Flock <-> BLT/GQ(q^2,q)
  (Gedaechtnis); W(s), Q(4,s) einzige bekannte GQ ungerader Ordnung (Gedaechtnis); Bisi-Rinaldi nicht geoeffnet;
  Steinke/Joswig/Chen-Kaerlein/Andre nur zweite Hand ueber MPS 2024; fix3-Normierung (Handargument B)
repro: cd scripts/fernziel/t4_satz_k_falsifikation && sha256sum -c SHA256SUMS && ./run_all.sh | diff -u output.txt -
  SAT: CADICAL=... DRAT_TRIM=... ./run_sat.sh | diff -u output_sat.txt -
sha256 (output.txt): 4cd9df506d45e9254112cfb312be4a4b7e518cfee16fac25fdb03040da51a99e
decision_question: Wie Satz K weiter absichern, da kein Testobjekt existiert?
  Option A: fremde Gegenlese (Dot/Astra/Gemini) der Lemmata V(c), P und Schritt 4; Vorhersage bei Bestand: kein
    (q+2,q^4,q-1)_q-Code fuer ungerades q >= 5, CAN(4,13,11) >= 14642 (Tabellenwert nicht abgerufen).
  Option B: Lean-Formalisierung von Satz K (endliche Kombinatorik, nur OA-Axiome); gleiche Vorhersage, Beleg A statt C.
  Option C: nichts weiter; Satz K bleibt C, Nr. 355 bleibt Stand.
~~~
