Außerhalb der Stufen, ungeprüft, kein Status.

# Hall-Ausschluss bei Ordnung 81 – reduzierte Baer-Kappen, Hüllraum und Ferngeradenpreis

Dot (OpenAI ChatGPT), 29.12.2026. Nur lesend, `Justus42/covering-arrays-theory`, main `2a6bc45733f9f37cbb9c476b048b1245836772d5` (Merge #853). Eingänge: THEOREMS Nr. 432, `STAERKE5_HALL_BAER_KOPPLUNG_DOT.md` §§2–9, `GEGENLESE_HALL_BAER_KOPPLUNG_OPUS.md`, insbesondere K1–K4, P1 und Teil 2 Punkt 1. Keine Änderung am Repo, kein Lean, keine anderen Ebenen bearbeitet.

## Ergebnis zuerst

**dh und hh bei s=9 sind ausgeschlossen, relativ zu den gegengelesenen geometrischen Eingängen.** Die vollständige Rechnung beginnt mit 192.972 Siebenerkappen, nicht mit den 9-/10-Kappen. Nach den Achter- und Neunertests bleibt genau eine gelockerte Neunermarkierung; sie fällt bei Grad 32 durch Rang 526 ≥ 524 (auch unabhängig nachgerechnet). Damit ist die Lücke in Nr. 432 geschlossen. Kein vollständiger Zehnerlift ist nötig.

| Aussage | Belegart | Geltungsbereich |
|---|---|---|
| Ein ebener Block von **sechs** Baer-Kosetten auf einem Kegelschnitt genügt bei s=9 bereits zum Widerspruch. | hergeleitet und nachgerechnet | h=0,1,2; auch wenn es noch weitere nichtebene Kosetten gibt. Für h=2 erstmals durch Schnittmultiplizität am Fernpunkt. |
| Kappenregister auf festen sieben Richtungen: 9 ebene, 385.317 nichtebene normierte Kappen vor Richtungsstabilisator, danach genau 192.972 Vertreter insgesamt. | nachgerechnet, unabhängig kontrolliert | s=9, nicht die volle RREF-Liste der 9/10 sichtbaren Richtungen. |
| Rangtest mit b ausgewählten Kosetten und Löschbudget b(r−b+2); exakter Rangschnitt zur billigen Erweiterungsprüfung. | hergeleitet bzw. nachgerechnet | allgemein notwendige Bedingung, s=9 für b=7,8,9 eingesetzt. Keine Wahl der Löcher, kein Katalog der Spreizungen. |
| **Alle ungeraden Primzahlpotenzen s≥7: keine Bogenform in Hall(s²), alle drei Typen.** Insbesondere kein s²-Bogen und kein Oval durch T in der dualen Hall-Ebene. | übernommen (Nr. 432) und neue Rechnung | ohne Additivität, beliebige Hall-Bogenform, nur der neue s=9-Teil nicht fremd gegengelesen. |

Die Rechnungen sind über F₈₁ exakt; alle Abbruchschwellen sind Ranguntergrenzen. Die zweitstufige Prüfung ist absichtlich eine notwendige Lockerung. Kein positiver Rangtest wird als Existenz einer Bogenform bezeichnet.

## 1. Geometrischer Eingang, K1–K4

[Ü] Setze s=9, q=s²=81. Eine Bogenform im Hall-Netz ist eine Menge von q−1 affinen Geraden, aus paarweise verschiedenen Richtungen, ohne Dreierschnitt. Es gibt zwei verdeckte Klassen. Sei h die Anzahl der verdeckten **geerbten** Richtungen (dd: 0, dh: 1, hh: 2), n=q−s−h die Anzahl sichtbarer geerbter und r=s−1+h die Anzahl sichtbarer abgeleiteter Baer-Klassen. Jede Gerade hat genau q−2 verschiedene Schnittpunkte mit den anderen sichtbaren Geraden und deshalb genau zwei Löcher.

**K1 (keine Additivität):** In der Codeanwendung stammen die sichtbaren Geraden aus einem Dreierschnitt und einem Wort c außerhalb dieses Schnitts. Ein Dreierschnittpunkt z würde mit c an den zwei festen und den drei sichtbaren Stellen übereinstimmen, also an fünf Stellen. Wegen Mindestabstand q−2 bei Länge q+2 müssen c und z gleich sein, Widerspruch am dritten fixierten Symbol. Keine Subtraktion zweier Wörter, keine Voraussetzung von Additivität. Die vervollständigte affine Ebene ist für allgemeine Codes nicht notwendig eine Translationsebene; hier lautet gerade die Zusatzannahme, dass sie isomorph zur Hall-Ebene ist. Der folgende Satz betrifft die Bogenform an sich.

[Ü] Die geerbten Geraden y=mx+c_m sind gewöhnliche F_q-Geraden, mit verschiedenen Steigungen m∉F_s. Der gewöhnliche Dualbogen K besteht aus (m,c_m,1) sowie V∞=(0,1,0); |K|=n+1=q−s+1−h, t=q+2−|K|=s+1+h. Die Ball–Lavrauw-Hülle Φ existiert nach [Arcs in finite projective spaces, arXiv:1908.10772v2, Satz 39](https://arxiv.org/abs/1908.10772v2): |K|≥2t+2, Grad 2t, Einschränkung auf jede Dualgerade eines Bogenpunkts ist bis auf Nichtnullfaktor das Quadrat des Tangentenprodukts. Bei dh gilt 72≥24, bei hh 71≥26. Ein affiner Punkt (x,y) in der ursprünglichen Ebene ist ein Nullpunkt von Φ, wenn genau eine sichtbare geerbte Gerade durch ihn geht (P1 der Gegenlese). Die Fernform Φ(X,Y,0) enthält als Faktoren sämtliche s+1 reellen Richtungen, jede genau doppelt, sowie die h verschiedenen verdeckten nichtreellen Steigungen, ebenfalls jede genau doppelt. Insbesondere

    B(X,Y) = (X^9Y−XY^9)^2  |  Φ(X,Y,0),    deg B=20.

[Ü] **K2:** Für die Nichtkonizität und den gemeinsamen Erweiterungsschluss früherer Teilfälle wird die in der Gegenlese geprüfte korrigierte Fassung [Ball–Lavrauw, Planar arcs, arXiv:1705.10940v4, Satz 2](https://arxiv.org/abs/1705.10940v4) zitiert. Die Schranke eines nichtkonischen Bogens ist q−s+2+s/ℓ bei s=ℓ^a, also f≤1+h+s/ℓ freie Punkte, hier f≤4+h. Die neue Rangrechnung für dh/hh braucht diese freie-Punkte-Schrankenzahl nicht. Sie benötigt allein Satz 39 und die Hüllen-Fernform sowie die Geometrie eines Kegelschnittblocks. Der ältere Satz-40-Wortlaut wird nicht benutzt; die gemeinsame Erweiterbarkeit ist in §2.2 des alten Berichts separat hergeleitet und gegengelesen.

[Ü] Wie im alten §3: Identifiziere F_q=S⊕θS, S=F_s, V=S². Die Baer-Richtungen sind durch die Elemente u∈S∪{∞} bezeichnet, ℓ_u=(−u,1) für u endlich, ℓ_∞=(1,0). Eine affine Baer-Kosette wird durch a_u∈V beschrieben; ihre Punkte erfüllen ℓ_u(z)=a_u. Die Punkte [ℓ_u:a_u]∈PG(3,s) bilden eine Kappe. Denn zwei verschiedene ℓ bilden eine Basis; der Schnitt der beiden Kosetten ist auf einer dritten genau dann, wenn die eindeutige Relation der drei ℓ auch ihre drei Offsets annulliert. Das ist äquivalent zur Kollinearität der drei Kappenpunkte. Nach Korrektur K1 gilt dieser Schluss rein inzidenzgeometrisch.

## 2. Neuer Handhebel: sechs konische Baer-Kosetten genügen bei s=9

[H/Ü] Bei einem planaren Block von b Kosetten gilt nach Translation zweier Offsets durch null, dass alle Offsets des Blocks in einer gemeinsamen S-Richtung liegen. Schreibe a_u=f_u v. Dann bilden die b kleinen Punkte [ℓ_u:f_u] zusammen mit E=[0:0:1] einen (b+1)-Bogen in PG(2,s). Wenn b≥s−1=8, liegt der s- oder (s+1)-Bogen nach dem alten §6/D1 in einem Kegelschnitt; b=s+1 ist schon nach der Ovalschranke ausgeschlossen. Für b=6,7 wird Konizität **nicht** behauptet; sie wird hier als notwendiger Ausschlussfilter individuell geprüft.

Liegt dieser kleine Bogen auf einem Kegelschnitt, ist er nichtentartet (hier ≥7 Punkte, keine drei kollinear). Seine E-Tangentenrichtung fehlt im Block, muss aber nicht im Gesamt-Netz fehlen. Wie im gegengelesenen §8.1 kann man nur mit zulässigen gewöhnlichen F_q-Kollineationen (gemeinsamer F_q-Skalar, GL₂(S) in den x,y-Koordinaten, Translation und reelle Skalierung) auf

    Im x = u Re x,
    Im y − u Re y = u²

normieren. Grund: Tangentenrichtung an E wird auf ∞ gelegt, und f_u=α+βu+γu² mit γ≠0; Translation und Skalierung entfernen α,β und γ. Auf jedem sichtbaren planaren Block liegt dann für x≠0 die Kurve aus dem alten §8.2:

    C: θ(1+x^{s−1})(x^{s−1}y−y^s)−(1−x^{s−1})² = 0.

[Ü] Absolut irreduzibel, Grad 2s−1: setze y=xz. Die Gleichung z^s−z=−(1−x^{s−1})²/[θ x^s(1+x^{s−1})] hat einen einfachen Pol bei jeder Nullstelle von 1+x^{s−1} (s−1 in Charakteristik ℓ nichtnull, Zähler dort 4≠0). Mit w=1/z ergibt sich Eisenstein am Pol; Gauss, weil die Koeffizientengruppen teilerfremd sind. Das Argument wurde in der Gegenlese D3/D4 geprüft. Es gilt für beliebige ungerade Primzahlpotenzen, hier insbesondere Charakteristik 3.

[Ü] Endliche gemeinsame Nullpunkte mit Φ: Jede der b Kosetten hat genau n geerbte Schnittpunkte. Sie sind über die b Kosetten paarweise verschieden. Auf x=0 liegen die b−1 Schnittpunkte mit den übrigen Blockkosetten auf dem s-Punkte-Stück jeder Kosette, also höchstens s−b+1 geerbte Schnittpunkte. Das ergibt mindestens

    T_fin = b(n−s+b−1)

verschiedene endliche Schnittpunkte von C und Φ außerhalb x=0.

**[H] Neuer Fernpreis.** Die Homogenisierung von C ist

    θ(x^{2s−2}y + x^{s−1}y z^{s−1} − x^{s−1}y^s − y^s z^{s−1})
    − z( z^{s−1} − x^{s−1})².

Am Fernpunkt P₀=[0:1:0] ist ihre lokale Gleichung in der Karte y=1 von Ordnung exakt s−1: der niedrigste homogene Teil ist −θ(x^{s−1}+z^{s−1}). Die Fernform von Φ hat dort genau den doppelten Richtungsfaktor x², insbesondere Φ(P₀)=0. Falls C kein Faktor von Φ ist, gilt für die lokale Schnittmultiplizität I(P₀;C,Φ) ≥ mult(P₀;C) mult(P₀;Φ) ≥ s−1. Zusätzlich liegen alle s anderen reellen Fernpunkte auf beiden Kurven: C-Fernform θ x^{s−2}(x^s y−x y^s), Φ-Fernform B mal weitere Faktoren. Jeder zählt mindestens eins. Also I_∞≥2s−1. Dieses Zählen benutzt **nicht** eine höhere Multiplizität von Φ als die sichere untere Schranke eins am Fernpunkt.

Damit lautet das verschärfte Kriterium

    b(n−s+b−1) + (2s−1) > (2s−1)·2(s+1+h).              (CB)

Bei s=9, b=6:

| h | n | T_fin | I_∞ mindestens | Summe | Bézout-Schranke |
|---:|---:|---:|---:|---:|---:|
| 1 | 71 | 402 | 17 | 419 | 374 |
| 2 | 70 | 396 | 17 | **413** | **408** |

(h=0 erst recht.) Also erzwänge Bézout C|Φ. Dann müsste x^{s−1} die Fernform Φ(X,Y,0) teilen. Dort kommt x genau zweimal vor, s−1=8, Widerspruch. **Ein sechs-koplanarer konischer Teilblock ist deshalb in beiden Restzweigen ausgeschlossen.** Der neue Punkt ist, dass ohne die Fernschnittpunkte für hh nur 396≤408 vorlag. Die Multiplizität des Fernpunkts liefert die fehlenden 12 mit Reserve fünf.

[N] `audit.py`: Kurvenidentität für alle 648 Punkte x≠0 aus den neun Normalform-Kosetten über F₈₁; exakte Kontrolle der niedrigsten lokalen Ordnung und der Bilanz. `conic6` prüft alle Sechserblöcke der vorliegenden Kappe. Erst planare Lage nach Translation, dann lineare Rangprüfung der fünf Koeffizienten von Q(ℓ)+f L(ℓ)=0 (E bereits enthalten). Rang <5 ist hinreichend für Existenz einer nichtnulligen Konik; aus dem Bogen folgt Nichtentartung. Python prüft dieselbe Eigenschaft unabhängig in PG(3,9) mit allen zehn Quadriken und dem Ebenenpunkt E.

## 3. Warum sieben feste Richtungen genügen und wie die Enumeration vollständig bleibt

[H] Im Fall hh sind alle zehn Baer-Richtungen sichtbar. Im Fall dh fehlt genau eine; durch Multiplikation in F₈₁* (eine Hall-Kollineation) kann sie zunächst auf ∞ gelegt werden. In beiden Fällen wählen wir daher denselben festen Siebenerblock u=0,1,2,3,4,5,6 in der F₉-Zahlenschreibweise unten. **Wir setzen nicht voraus, dass dieser Siebenerblock nichteben ist.** Auch ebene Siebener werden einbezogen. In dh existieren nach einer späteren zulässigen Symmetrie des Siebenerblocks wieder genau zwei sichtbare Richtungen unter den drei Komplementrichtungen. In hh existieren alle drei. Es genügt, für hh den Achterblock mit zusätzlicher Richtung 7 zu testen; für dh darf man nicht pauschal dieselbe zusätzliche sichtbare Richtung ansetzen, sondern muss mindestens zwei verschiedene Ergänzungsrichtungen aus {7,8,∞} ermöglichen.

Normiere zuerst durch affine Translation beide Offsets bei 0,1 auf null. Weil die ℓ unabhängig sind, ist diese Translation eindeutig. Die fünf restlichen Offsets ergeben eine 2×5-Matrix über S. GL₂(S) auf V ändert nur den Zeilenspann der Offsetmatrix, und jeder Zeilenspann besitzt eine eindeutige reduzierte Zeilenstufenform. Rang 0 ist wegen einer Dreierkopunktalität verboten. Rang 1 bedeutet planare Kappe, Rang 2 nichtebene Kappe. Auch Rang 1 wird vollständig erzeugt. Die Zahlen vor dem Kappentest sind die gaußschen Binomialkoeffizienten [5 zu 1]_9=7381, [5 zu 2]_9=605242.

[H] Das zusätzliche Symmetrieglied ist die Gruppe der Multiplikationen mit g∈F₈₁* und der Frobeniusabbildung x↦x⁹. Modulo gemeinsamem S*-Skalar auf beiden Feldkoordinaten (bereits durch GL₂(S) absorbiert) wirkt sie auf den zehn Projektivrichtungen als Diedergruppe der Ordnung 20. `initgroup` konstruiert sie explizit: ℓ wird mit der inversen Feldabbildung komponiert, auf die feste Darstellung der entsprechenden Richtung normiert, Offset um genau diesen Skalar multipliziert; danach werden die ersten beiden Offsets wieder durch Translation auf null und die Zeilen in RREF gesetzt. Der Stabilisator der Maske 127 (=0,…,6) hat Ordnung 2. Wir benutzen nur diesen Stabilisator, kein allgemeines PGL₂(S) auf dem ersten Faktor W, das die gewöhnliche F₈₁-Geometrie verändern könnte. Die kleinste RREF-Normalform der Stabilisatorbahn wird gewählt. Nur die Erreichungsbedingung der sichtbaren Richtungen wird bei dh in der nächsten Stufe beachtet. GL₂(S), diese Diedergruppe und Translation erhalten (B) bis auf einen Nichtnullskalar, gegebenenfalls semilinear; die Rangtests können deshalb auf den normierten Kappen laufen.

[N] Vollständige kleine Zählung:

| Rang der 2×5-Matrix | RREF vor Kappentest | Kappen vor Richtungsstabilisator | Vertreter | Summe der Stabilisatorbahnen |
|---:|---:|---:|---:|---:|
| 1 | 7.381 | 9 | 6 | 9 |
| 2 | 605.242 | 385.317 | 192.966 | 385.317 |
| insgesamt | 612.623 | 385.326 | **192.972** | 385.326 |

Eine Ergänzung um weitere Offsets muss die Kappeneigenschaft weiter erfüllen. Bei Rang 2 hat die Zeilenbasis keine nichttriviale GL₂-Freiheit mehr; alle 81 Offsetwerte werden durchlaufen. Bei Rang 1 würde jeder weitere kollineare Offset einen ebenen Achterblock liefern, der nach dem alten §8 ausgeschlossen ist. Alle unabhängigen Offsets sind unter dem Stabilisator des bestehenden Rang-1-Offets (fixiert den ersten Basisvektor) äquivalent; es genügt (0,1). Das ist auch dann korrekt, wenn in dh die Richtung der Ergänzung noch nicht festgelegt ist: diese Normalisierung wird getrennt für jede mögliche Richtung vorgenommen, und zum Ausschluss reicht, dass weniger als zwei Richtungen eine Ergänzung zulassen. Ein weiteres ganzes Rang-2-Register der 9/10-Kappen wird nicht berechnet. Zum Vergleich: Schon bei einer einzigen fixierten Menge von neun bzw. zehn Richtungen wären vor dem Kappentest [7 zu 2]_9 = 3.971.657.053 bzw. [8 zu 2]_9 = 321.704.819.164 Rang-2-Offseträume vorhanden.

## 4. Der reduzierte Hüllraumtest

[H] Wähle b≤r sichtbare Baer-Kosetten. Sei U_b die Menge der Punkte, die auf genau einer der ausgewählten Kosetten liegen, also |U_b|=b(q−b+1). Auf jedem ausgewählten Block liegen die eigenen b−1 Schnittpunkte mit den anderen ausgewählten schon außerhalb U_b. Es bleiben höchstens r−b Schnittpunkte mit ausgelassenen sichtbaren Kosetten und zwei Löcher pro Kosette, an denen Φ nicht verschwinden muss. Daher gilt auf U_b:

    # {z : Φ(z) ≠ 0} ≤ b(r−b+2).                       (L)

Das ist die entscheidende Korrektur gegenüber einer unzulässigen direkten Übertragung des Tests auf sämtliche sichtbaren Kosetten: bei einem echten Teilblock darf das Löschbudget nicht auf 2b gesetzt werden.

Sei d=2(s+1+h), D=d+k. Definiere Q_D als den Raum aller Polynome vom Totalgrad ≤D, deren höchste homogene Form im Grad D durch B=(X^sY−XY^s)^2 teilbar ist (Nullform zulässig). Eine Basis bilden alle Monome Grad <D, zusammen mit B mal den D−2(s+1)-homogenen Monomen. Dimension C_D=binom(D+2,2)−2(s+1). Für jede Hülle liegen die binom(k+2,2) unabhängigen Produkte Φg mit deg g≤k in Q_D. Ihr Auswertungsbild auf U_b hat wegen (L) Rang ≤b(r−b+2). Also muss die Auswertungsmatrix M_b (Zeilen Punkte, Spalten Q_D-Basis) erfüllen

    dim ker M_b ≥ a = binom(k+2,2)−b(r−b+2),
    rank M_b ≤ C_D−a.                                  (R)

Der Ausschluss beginnt folglich bei Rang C_D−a+1, solange a>0. Es wird nicht angenommen, dass irgendeines der zulässigen Polynome tatsächlich eine Hülle mit allen Tangentenbedingungen ist. Wir nutzen auch nicht die h zusätzlichen, unbekannten Fernfaktoren: die Rechnung ist insoweit eine Lockerung von §9.3. Kein Test zu den möglichen Positionen der Löcher oder der fehlenden nichtreellen Steigungsmengen notwendig, wenn schon (R) verletzt ist.

Die benutzten Schwellen:

| Typ | b | D | k | C_D | b(r−b+2) | a | Ausschluss ab Rang |
|---|---:|---:|---:|---:|---:|---:|---:|
| dh | 7 | 31 | 9 | 508 | 28 | 27 | 482 |
| dh | 8 | 31 | 9 | 508 | 24 | 31 | 478 |
| hh | 8 | 31 | 7 | 508 | 32 | 4 | 505 |
| hh | 8 | 32 | 8 | 541 | 32 | 13 | 529 |
| hh | 9 | 31 | 7 | 508 | 27 | 9 | 500 |
| hh | 9 | 32 | 8 | 541 | 27 | 18 | 524 |

Der Rang der sieben Kosetten bei D=31 dient für beide Typen gemeinsam als Ausgangsmatrix; für hh wird er nicht alleine als Negativtest verwendet. Weitere D-Werte, die `stage3.cpp` vorsorglich bereitstellt, werden nur auf den verbleibenden Teilblöcken benutzt (genaue Zählung in §6).

### 4.1 Rangschnitt statt einer großen erneuten Gaußrechnung bei jeder Ergänzung

[H] Diese neue Rechnung macht den Angriff auf sieben bis acht Kosetten bezahlbar. Schreibe M=M_b, Rang ρ, U_b mit N Zeilen. Hat die neue Kosette die Richtung t, gehen genau b der bisherigen Zeilen weg (die b paarweise verschiedenen neuen Baer–Baer-Schnittpunkte). Nenne ihre Indexmenge I. Die übrigen Punkte der neuen Kosette kommen als neue Zeilen J hinzu. Kappentest stellt sicher, dass kein Dreierpunkt entsteht. Sei W=ker(Mᵀ), K=ker M. Die Restriktion von W auf I besitzt Rang δ. Eine Relation der nicht entfernten Zeilen ist genau eine Relation in W mit nullen I-Koordinaten. Daher ist der Rang nach Löschen exakt

    ρ_- = ρ−|I|+δ.                                     (5)

Die neuen Zeilen haben auf K einen Auswertungsrang γ. Er ist der Rang ihrer Klassen modulo dem ganzen alten Zeilenraum. Modulo dem kleineren Zeilenraum der nicht gelöschten Zeilen ist ihr Beitrag mindestens so groß. Folglich

    rank M_(b+1) ≥ ρ−|I|+δ+γ.                          (6)

Schon bei Erreichen der Schwelle mit (6) darf ausgeschlossen werden. Reicht die Untergrenze nicht, wird der Rang aus sämtlichen U_(b+1)-Zeilen direkt berechnet. Die rechte Nullraumbasis K kann durch Rückwärtseinsetzen aus der Gauß-Zeilenstufenform gewonnen werden; W liest man aus dem transformierten Identitätsteil der Nullzeilen. Die neue Kosette lässt sich punktweise linear auf K auswerten. Ihre b Schnittpunkte mit U_b haben dort alle Auswertung null; sie müssen nicht hinzugefügt werden. Das Programm benutzt nur diese Rangschnitt-Untergrenze oder exakte neue Rangrechnung, keine Zufallsbasiswahl. Auch ein großer Kern, bei dem der beschleunigte Pfad nicht anwendbar ist, geht in die vollständige Rechnung.

[N] Acht unabhängige Stichproben in `audit_cpp.txt` und `audit_py.txt` prüfen die konkreten Ränge aus sieben und acht Kosetten, den exakten Rang nach Löschen der sieben Zeilen, die Ungleichung (6), die linken Nullraumrelationen durch direkte Multiplikation, die Polynomwerte des rechten Kerns und die Konikprüfung. Die SIMD-Operation a−bc wird außerdem auf sämtlichen 81³=531441 skalaren Tripeln mit der direkten Feldtafel verglichen. Kein Einsatz von approximativen Rängen oder Wahrscheinlichkeitszertifikaten.

## 5. Unabhängige Vollständigkeitsgegenprobe

[N] `independent.cpp` kennt keinen Polynomrang und benutzt eine andere Kappendarstellung. Für alle 6561 Punkte der affinen F₉-Viererebene wird je Richtung der Offset berechnet. Für jedes Richtungspaar wird aus der Punktmenge eine eindeutige Tabelle seiner 81² Kosettenschnittpunkte erstellt. Beim Hinzufügen einer Kosette wird dann nur getestet, ob einer dieser bereits vorhandenen Schnittpunkte zu ihr gehört. Dies benutzt ausschließlich Punktinzidenzen, keine Determinanten der drei ℓ aus dem Hauptprogramm.

Die unabhängige DFS läuft über Offset**spalten**: erste Nichtnullspalte auf (1,0), erste unabhängige Spalte auf (0,1); davor skalare Vielfache des ersten Basisvektors, danach alle 81 Spalten. Keine Stabilisatorwahl, keine RREF-Zeilen-Erzeugung. Alle Kappen der festen 7-Richtungsmenge werden gezählt. Vergleich mit dem Hauptprogramm:

| Anzahl gewählter Richtungen | Rang 1 | Rang 2 |
|---:|---:|---:|
| 3 | 1 | 0 |
| 4 | 6 | 1 |
| 5 | 21 | 81 |
| 6 | 36 | 5.787 |
| 7 | 9 | 385.317 |

Zusätzlich zwei rohe Kontrollen ohne GL₂-Normalform:

- Alle 9⁶=531441 Offsetmatrizen auf fünf festen Richtungen mit den beiden Translationsankern null. Es gibt 1680 Rang-1- und 466560 Rang-2-Kappen. Division durch die Orbitgrößen 80 bzw. |GL₂(F₉)|=(81−1)(81−9)=5760 ergibt genau 21 resp. 81.
- Siebener-Faser mit festen ersten fünf Offsets `0,0,1,9,37` (hier Punktcode a+9b für Offset (a,b)). Letzte zwei Offsets werden beide frei unter allen 81 Möglichkeiten variiert. Der direkte Punktinzidenztest findet 4846 Kappen; der getrennte Hauptprogrammtest mit Determinantenrelationen findet auf derselben rohen Faser exakt 4846. Wegen der bereits fixierten unabhängigen Spalten ist dies auch ein kontrollierbarer Ausschnitt des tatsächlichen Siebenerregisters.

Der Vergleich der gesamten Vor-Stabilisator-Zahlen, die geometrisch begründete Normalisierung, die expliziten 20 Transformationen und die Übereinstimmung der Bahnsummen in §3 sichern die Vollständigkeit des Eingangs. Kein Zufallsbeispiel dient als Vollständigkeitsargument. Der unabhängige Prüfer der Hüllenränge rekonstruiert anschließend ausgewählte Matrixränge mit einfacher F₈₁-Tafelelimination statt der AVX2-Elimination. Beide Prüfprogramme enthalten dieselbe mathematische F₉/F₈₁-Felddefinition, aber getrennte Implementierungen der Kappengeometrie und der Hüllraumauswertung.

Die Zahlenschreibweise in allen Normalformen: F₉ = F₃[i]/(i²−2), a+bi wird als a+3b (0≤a,b≤2) codiert. F₈₁=F₉[θ]/(θ²−(1+i)), da 1+i Ordnung acht in F₉* hat und damit nicht quadratisch ist. F₈₁-Codierung u+θv ↔ u+9v. In den Zeilen der Offsetmatrix stehen **F₉-Symbole** 0…8, nicht Ziffern einer Ganzzahl modulo 9. Die Richtung 9 steht für ∞. In den Ausgaben bedeutet ein Paar wie `63` den Offset (6,3), keine Zahl 63 im kleinen Körper.

## 6. Die eigentliche Restrechnung bei Ordnung 81

[N] Der vollständige Lauf teilt den Vektor der 192.972 Vertreter in 20 disjunkte aufeinanderfolgende Indexblöcke (19×10.000 und 2.972), überprüfte Endpunkte 0…192971. Alle Zwischenlisten stehen als Referenzen bei. Kein Suchlimit, keine Abkürzung wegen Laufzeit. Insgesamt:

| Stufe | dh | hh |
|---|---:|---:|
| gemeinsamer Siebener-Eingang | 192.972 | 192.972 |
| D=31: Rang ≥482, daher dh ausgeschlossen | 192.937 | – |
| Rest Siebener (dh) / getestete markierte Achter-Ergänzungen (hh) | 35 | 11.827.373 |
| Achter nach Rang<505 bei D=31 | – | 28.707 (von 13.888 Siebenern) |
| davon Sechser-Konikprüfung (CB) | 17 der 35 | 3.754 |
| danach weiterer Achterrang bei D=32 ≥529 | – | 19.840 |
| Rest vor weiterer Erweiterung | 18 Siebener | 5.113 Achter |
| getestete nächste kappeverträgliche Offsetwahlen | 2.794 Achter in möglichen Richtungen | 306.116 Neuner |
| von (6) negativ entschieden | 2.794 | 306.115 |
| direkte volle erneute Rangrechnung erforderlich | 0 | 1 |
| übrig | **0** | **1 Neuner** |

Die 11.827.373 sind markierte (Siebener, ergänzter Offset in Richtung 7)-Wahlen nach Kappentest und der Rang-1-Normierung, keine Behauptung über die Anzahl nichtisomorpher Achterkappen. Alle 28.707 sind tatsächlich nach der direkten Achterrangrechnung unter der Schwelle 505 geblieben. Die zusätzlichen D=32- und Koniktests werden erst darauf angewandt. Die dd-Lagen werden hier nicht erneut gerechnet. `dhcheck.txt` führt den getrennten Teil der 35 fraglichen Siebener nochmals vollständig aus; der Gesamtbericht der Stufe 2 summiert beide Typen zusammen. Der Planaritätsfilter bei den neuen Ergänzungen war in dieser Auswahl zwar nicht ausschlaggebend (Zählwert 0), er bleibt als mathematisch zulässige Vorprüfung im Code.

**dh.** Von 192.972 Siebenern haben 35 Rang<482 (zwei Rang 412, einer 463, vier 469, 28 Rang 475). 17 davon fallen mit CB. Die übrigen 18 wurden für jede mögliche sichtbare Richtung aus dem Komplement geprüft. Es gibt keine einzige zulässige Achter-Ergänzung nach dem Rangtest 478. Also insbesondere nicht zwei nötige Richtungen. Damit ist dh leer. Die anfänglich scheinbar großzügige Löschbudgetrechnung in §4 genügt hier.

**hh.** Von den 28.707 Achtern fallen 3.754 mit CB und 19.840 weitere durch Rang≥529 bei D=32. Aus 5.113 gelockerten Achtern bleiben nach der Ergänzung um Richtung 8 und Rangtest 500 in D=31 genau eine Markierung:

* ID 52871; erste sieben Richtungen 0,…,6, Translationsanker (0,0) bei 0 und 1; RREF-Zeilen `10615`, `01462` bei 2,…,6. Offset in Richtung 7: `(6,3)`, Offset in Richtung 8: `(6,8)`. Sichtbarer Block also Maske 511 (Richtungen 0,…,8, nicht ∞). Alle Offsets in der obigen F₉-Codierung.
* Bei D=31 hat ihre Neuner-Auswertungsmatrix 657 Punkte (=9·73), 508 Spalten und Rang 498 <500. Die lockerere Prüfung lässt sie tatsächlich bestehen, kein bloßer Suchabbruch.
* Bei D=32 hat derselbe Neunerblock 541 Spalten, Löschbudget 9·3=27, Multiplikatorgrad k=8, erforderlicher Kernrang ≥45−27=18, also Rang höchstens 523. Der volle Gauß-Test erreicht Rangschwelle 524, die erneute unabhängige Python-Auswertung liefert den **exakten Rang 526**, Kernrang 15. Widerspruch. Das bleibt wahr für jede Wahl des Zehner-Offsets und der zwei verdeckten geerbten Steigungen. Deshalb wird überhaupt kein vollständiger Zehnerblock erzeugt.

Die restlose Entscheidung ist damit schon im reduzierten Hüllenmodell erreicht. Anders als bei s=7 ist keine Aufzählung verborgener geerbter Steigungspaare und keine Außertangenten-Bilanz auf der Gesamtmenge nötig. Die neue Rechnung benutzt den gemeinsamen Gradpreis und einen Achter-/Neuner-Teilblock; sie ersetzt nicht die geometrische Herleitung von Φ.

## 7. Endfassung unter Einbezug der bisherigen Nr. 432

**Satz (Hall-Ausschluss, Nr. 432 vervollständigt).** Sei s≥7 eine beliebige ungerade Primzahlpotenz, q=s². In der Hall-Ebene Hall(q) gibt es keine Menge von q−1 affinen Geraden aus verschiedenen Parallelklassen ohne drei kopunktale Geraden; genau zwei der q+1 Richtungen wären nicht vertreten. Der Satz gilt für jede Verteilung dd, dh, hh der zwei nicht vertretenen Klassen und benötigt weder Additivität noch Linearität eines zugrunde liegenden Codes.

**Dual:** In der dualen projektiven Hall-Ebene der Ordnung s² gibt es **keinen s²-Bogen durch den Translationspunkt T** (den zur Translationsgeraden der ursprünglichen Hall-Ebene dualen Punkt), insbesondere **kein Oval durch T**.

Belegart: allgemeiner struktureller und algebraisch-geometrischer Beweis mit den bereits fremd gegengelesenen endlichen Rechnungen für die kleinen Größen sowie der vorliegenden exakten Ergänzungsrechnung für s=9 (neuer Teil noch fremd gegenzulesen).

Eingangsüberblick zu den anderen zulässigen Größen: Für s≥17 erzwingt die in §4 des alten Berichts gegengelesene Planaritätszählung, bereits mit f≤t, dass die Baer-Kappe eben ist. Für s=11,13 leert das dortige Ebenenprofil samt Lochbudget die nichtebenen Lagen, wie in der Gegenlese F1/F2 beurteilt. Para §8 liefert in all diesen Fällen die Kurve gegen die Fernform, ohne Additivität. Für s=7 trägt die bereits fremd gegengelesene 159.408-Kappenrechnung einschließlich des planaren Siebenerblocks im letzten hh-Rest (Gegenlese E1–E4). Bei s=9 dd gilt der alte Profiltest; dh/hh sind der Gegenstand dieses Berichts. Zwischen 13 und 17 gibt es keine weitere ungerade Primzahlpotenz. Für s<7 wird hier kein neuer Satz beansprucht.

**K3 (Geltungsbereich):** Die Formulierung ist für ungerade Primzahlpotenzen, nicht nur für ungerade Primzahlen. Die Erweiterung auf Primzahlpotenzen wurde in §7 des alten Berichts und Gegenlese F3 überprüft. Bei s=9 ist der hier benutzte kleine Körper tatsächlich F₉, nicht Z/9Z. Alle Ableitungen, Projektivkoordinaten, Skalierungen und Rangtests arbeiten in diesen Körpern.

**K4 (duale Übersetzung):** Vervollständige die affine Hall-Ebene zur projektiven Ebene und füge zu den q−1 sichtbaren Geraden die Translationsgerade hinzu. Wegen der paarweise verschiedenen affinen Richtungen gibt es auch an dieser Geraden keine dreifache Kopunktalität. Dualisiert entsteht ein q-Bogen durch den Punkt T, der zur Translationsgeraden dual ist. Umgekehrt liefert jeder solche q-Bogen durch T genau eine Bogenform. Ein Oval von q+1 Punkten durch T enthält durch Entfernen eines anderen Punkts einen q-Bogen durch T. Deshalb folgt die Ovalaussage. Nicht gemeint ist die Nichtexistenz sämtlicher Bögen oder Ovale der dualen Hall-Ebene: Ovale, die T meiden, werden durch den Satz nicht ausgeschlossen.

Die Codefolge betrifft ausschließlich die Hall-Dreierschnitte, für die das Bogenformargument aus Nr. 401 (Lemma 2a, mit der K1-Korrektur) gilt. Kein Ausschluss anderer Translationsebenen oder aller nichtlinearen MDS-Codes wird daraus beansprucht. Neuheitsfrage ist getrennt von diesem Beweisauftrag; auf die vorläufige Literaturwache zu Nr. 432 wird verwiesen.

## 8. Reproduktion

[N] Der erste komplette Rechenlauf der 20 Blöcke beider Stufen wurde vollständig ausgeführt (8 Threads in Stufe 1, 2 in der daneben laufenden Stufe 2); die summierten Wandzeiten der Blöcke betragen 742,1 s bzw. 409,9 s, großenteils überlappend. Danach Stufe 3, unabhängiger Schlussrang und die getrennte dh-Nachrechnung erfolgreich. `PYTHONSAFEPATH=1 sh run.sh --audit-only` wurde aus der finalen Quellkopie mit Rückgabecode 0 und identischen Referenzen ausgeführt. Zusätzlich `PYTHONSAFEPATH=1 NPROC=8 sh run.sh --block 50000`: vollständige Wiederholung des 10.000-Kappenblocks mit der letzten Neunermarkierung; beide Stufen byteidentisch, Rückgabecode 0. Kein zweiter kompletter Volllauf durchgeführt. Die vollständige Referenzprüfung ist `PYTHONSAFEPATH=1 NPROC=8 sh run.sh`. Die vollständige Erstberechnung und der separate Auditlauf sind hier unterschieden; die archivierten Referenzen sind die vollständigen Erst-Rechenausgaben.

Programme: `s9.cpp` (gemeinsame Feldtafeln, sieben Richtungen und erste Erweiterung, Rangschnitt); `conic.hpp`, `stage2.cpp` (Sechserblock nach CB, zweiter Rangtest und Erweiterung); `stage3.cpp` (letzte gelockerte Liste), `independent.cpp` (eigenständige Inzidenzzählung und rohe Gegenproben), `audit.cpp`, `pilot.py`, `audit.py`, `finalcheck.py` (unabhängige Stufen, Punktwerte, Ränge und finaler Schnitt), `summary.py` (Gesamtabgleich). `run.sh` verwendet POSIX sh, Python 3 mit NumPy, C++17 mit OpenMP; standardmäßig AVX2, bei Bedarf scalar via `CXXFLAGS=-O3` (deutlich langsamer). Keine Downloads, keine Daten aus fremden Klassifikationen, keine SAT-Solver. Eingänge der Rechnung sind explizite Körpertafeln und die Zahl der sichtbaren Richtungen. Die Referenzen enthalten weder Zeitstempel noch Zeiten; Laufzeitmessungen gehen ausschließlich nach stderr. `SHA256SUMS` umfasst alle Paketdateien außer sich selbst.

**Was sich ergibt.** Der neue technische Gewinn gegenüber dem alten §9 ist sowohl die Rangbedingung auf einem echten Teilblock mit dem korrekten Löschbudget als auch die genaue Aktualisierung der Auswertungsränge beim Hinzufügen einer weiteren Kosette. Der kleine Fernschnittpreis (CB) spart auch in einem Teilbereich ganze Rangtests. Die Methode bezieht nur wenige sichtbare Kosetten ein und setzt die vollständige Hülle voraus. Sie ist kein Beweis von Vermutung B für eine beliebige gelockerte DD-Auswahl.
