# Gegenlese Schubfach zweiter Ordnung (ChatGPT)

**Datum:** 14.12.2026. **Lesestand:** `main` @ `45716b3ef0aa38cec6941b4f67b2d8daa8b559c8` (Justus42/covering-arrays-theory). Nur gelesen; keine Repo-Änderung. Ablagevorschlag: `docs/fernziel/R3_TQ_GEGENLESE_SCHUBFACH2_CHATGPT.md`.

**Grundlagen:** [Auftrag](https://github.com/Justus42/covering-arrays-theory/blob/45716b3ef0aa38cec6941b4f67b2d8daa8b559c8/docs/fernziel/AUFTRAG_CHATGPT_GEGENLESE_SCHUBFACH2.md), [Fable, Schubfach 2, §§0–3](https://github.com/Justus42/covering-arrays-theory/blob/45716b3ef0aa38cec6941b4f67b2d8daa8b559c8/docs/fernziel/claude/R3_TQ_SCHUBFACH2_FABLE.md), [Starrheit, §1 (Nr. 120)](https://github.com/Justus42/covering-arrays-theory/blob/45716b3ef0aa38cec6941b4f67b2d8daa8b559c8/docs/fernziel/claude/R3_TQ_STARRHEIT_FABLE.md), [Abnahme, Nachträge 23, 24, 29 und Definition Z-T am Anfang](https://github.com/Justus42/covering-arrays-theory/blob/45716b3ef0aa38cec6941b4f67b2d8daa8b559c8/docs/fernziel/R3_TQ_ZT_ABNAHME_CLAUDE.md).

## 0. Urteil

Alle vier beauftragten Hauptaussagen tragen. Die Lokalisierung ist korrekt; kein Abbruch. Die asymptotische Konstante 3 gilt wirklich für **jede** lateinische Hülle und alle ganzzahligen q ≥ 3. Z-T selbst ist nicht bewiesen. Die optionalen Werte wurden unabhängig von CP-SAT vollständig bestimmt, mit exakter Enumeration aller Isotopieklassen und einer elementaren Restschranke für q=5. Eine Nebenbehauptung in §2.3 ist falsch, aber kein Schritt von Satz 1, 2 oder 3 hängt davon ab.

| Nr. | Aussage | Urteil | Vorgeschlagene Belegart |
|---|---|---|---|
| 142 | Lokalisierung, Kollisionsfreiheit bei e=0, Budget je Typ | trägt | **B** |
| 143 | Satz 1: alle vier Schranken für σ₃; beide oberen Schranken und Kreuz-Untergrenze für ρ₃ | trägt (Randfall des Integrals unten präzisiert) | **B** |
| 144 | Satz 2; Konstante 3 asymptotisch, 2,3 für q≥4; ohne Linearität | trägt | **B** |
| 145 | ρ₃(3)=6, ρ₃(4)=15/2, ρ₃(5)=9; daraus s≥3,12,81 | unabhängig exakt bestätigt; keine Löserselbstauskunft nötig | **B + Code** (endliche Enumeration, keine Lean-Formalisation) |
| 146 | Satz 3, Monotonie, triviale Schranke, Exaktheit der letzten Stufe und Z-T-Kriterium | trägt, mit explizitem Uniformitätsquantor | **B** |
| — | §2.3: „Höchstens zwei Drittel des Budgets können auf vollen Flächen liegen“ | **falsch als allgemeine Aussage**, Gegenbeispiel §2.5 hier | streichen oder auf das Kreuz beschränken |
| 147,148 | Satz 4, Lemma P, Lemma K | nicht Gegenstand der beauftragten Gegenlese | unverändert |

## 1. Nr. 142: Lokalisierung und Budget

Notation wie bei Fable: n=q+1, b=q^(q−1), L trifft jede Achsengerade genau einmal, T⊆L trifft jede 2-Fläche, |T|=b+s. Zwei verschiedene Punkte von L können nicht Hamming-Abstand 1 haben. Jedes r-Flach G vom Typ R (|R|=r) enthält q^(r−1) Punkte von L: partitioniere G nach einer der freien Achsen. Außerdem trifft S_G=T∩G jede 2-Fläche in G und hat mindestens q^(r−2) Punkte (partitioniere nach einer freien Orientierung).

**Existenz der Kollision (Nr. 120, unabhängig nachvollzogen).** Für ein Loch p∈L\T und eine Spitze m wähle für jedes j≠m ein x_j∈T∩F_mj(p). Da x_j≠p und Abstand 1 in L unmöglich ist, weicht x_j in genau m,j von p ab. Die q gewählten Punkte sind verschieden, und ihre m-Werte liegen unter den q−1 vom Wert p_m verschiedenen Möglichkeiten. Zwei stimmen im m-Wert überein. Das ist genau die benötigte Kollision; die stärkere Mehrfachzählung von Nr. 120 wird nicht verwendet.

**Lemma 1.** Für eine Kollision mit Basis {j,j′} liegen p,x,y im eindeutig bestimmten 3-Flach vom Typ {m,j,j′} durch p: außerhalb dieser drei Koordinaten stimmen alle überein. Mit m als Symbol, j,j′ als Zeile und Spalte ist dies ein lateinisches Quadrat, da jede seiner Achsengeraden einen eindeutigen L-Punkt trägt. x und y haben dasselbe Symbol, sind verschieden und liegen in den beiden sich in p schneidenden Linien. Auch umgekehrt bedeutet eine solche Bedienung im Quadrat genau eine Kollision in G.

**Lemma 2.** Bei e_G=0 in einem 3-Flach trifft S_G mit q Punkten alle q Linien jeder Art genau einmal. Eine Kollision braucht zwei ausgewählte Punkte in derselben Linie (der Spitzenart). Also σ₃(G)=0. Allgemein gilt für jedes r: Bei e_G=0 trifft S_G jede 2-Fläche genau einmal, und die beiden Kollisionspunkte liegen in derselben Basisfläche der Orientierung {j,j′}. Folglich σ_r(G)=0 auch für beliebiges r. Diese Verallgemeinerung wird in §3 benötigt.

**Lemma 3.** Für einen festen Typ R partitionieren q^(n−r) Flachs T. Daher

    Σ_(G vom Typ R) e_G = |T| − q^(n−r) q^(r−2) = s.

Für r=3 ist n−r=q−2. Für jede Orientierung o⊂R mit zwei freien Koordinaten partitionieren q^(r−2) parallele 2-Flächen das Flach G, also Σ_(F⊂G,F∥o) (u_F−1) = e_G. Das Budget s darf nicht über alle Typen ohne deren Anzahl summiert werden; Fable rechnet korrekt je Typ.

**Urteil Nr. 142: B.** Kein Körper und keine Linearität benötigt.

## 2. Nr. 143: Satz 1

Sei S eine Überdeckung eines lateinischen Quadrats der Ordnung q mit |S|=q+e, e≥1. Für jede der drei Linienarten gilt Σ E_l=e, 0≤E_l≤q−1, E_l=|S∩l|−1. Setze Q=Σ_l E_l². σ₃ zählt Paare (Loch, Spitze) nur einmal, auch wenn mehrere Kollisionen existieren.

### 2.1 Vier Schranken

1. **Paare:** Zwei ausgewählte Zellen mit gleichem Symbol geben höchstens zwei Kreuzungszellen (Zeile der einen, Spalte der anderen, oder umgekehrt). Jede Bedienung für die Symbolspitze entsteht so; dieselbe Zählung für die anderen Spitzen. Damit σ₃ ≤ Σ_l u_l(u_l−1)=Q+3e. Nicht jede Kreuzung muss ein Loch sein, und Mehrfachzählungen sind als obere Schranke erlaubt.
2. **Trivial:** Q≤3(q−1)e, also σ₃≤3qe.
3. **Drei schwerste Linien:** Wähle je Art eine Linie maximalen Überschusses α,β,γ. Linien verschiedener Arten schneiden sich in höchstens einem ausgewählten Punkt (im Quadrat in genau einem Punkt, der nicht ausgewählt sein muss). Die Bonferroni-Ungleichung auf den drei ausgewählten Teilmengen ergibt (α+1)+(β+1)+(γ+1)≤|S|+3. Somit α+β+γ≤q+e. Je Art gilt Σ E_l²≤max(E_l)·e. Also Q≤(q+e)e und σ₃≤(q+e+3)e.
4. **Lochschranke:** σ₃≤3(q²−q−e).

### 2.2 Schichtung

Für t>0 sei M(t)=Σ_(E_l≥t) E_l. Dann Q=∫₀^(q−1) M(t) dt. Je Art gibt es höchstens e/t schwere Linien, und der Schnitt zweier solcher ausgewählter Linien verschiedener Art hat Größe ≤1. Die Vereinigung aller ausgewählten schweren Linien hat Größe ≤q+e, während Bonferroni eine untere Schranke Σ_(E_l≥t) (E_l+1)−3(e/t)² gibt. Daher

    M(t) ≤ min(3e, q+e+3e²/t²).

Ist √e≤q−1, splitte das Integral bei √e und verlängere den positiven t⁻²-Anteil bis ∞:

    Q ≤ 3e√e + (q−1)(q+e) + 3e²/√e.

Ist √e>q−1, gilt ohnehin Q≤3e(q−1)<3e√e. Die behauptete Schranke gilt damit für alle e, auch in diesem im Original nicht getrennt erwähnten Randfall. Mit σ₃≤Q+3e folgt die vierte Schranke (q−1)(q+e)+3e+6e^(3/2).

### 2.3 Beide obere Schranken für ρ₃

Aus 2.1 folgt σ₃/e ≤ min(q+e+3, 3q(q−1)/e−3). Die erste Funktion steigt, die zweite fällt, für e>0 ist das Maximum des Minimums am Schnittpunkt. Die Gleichung ist e²+(q+6)e−3q(q−1)=0. Die positive Wurzel ist (−q−6+√(13q²+36))/2; Einsetzen gibt

    ρ₃(q) ≤ (q+√(13q²+36))/2.

Für die zweite obere Schranke:

- e≤q−1: (q+e+3)≤2q+2.
- q−1≤e≤3q/2: (q−1)(q+e)≤qe+(q−1)e=(2q−1)e. Also σ₃/e≤2q+2+6√e≤2q+2+√(54q).
- e≥3q/2: σ₃/e≤3q(q−1)/e−3≤2(q−1)−3≤2q.

Das sind alle Fälle. Beide obere Schranken gelten gleichzeitig, also darf ihr Minimum verwendet werden.

### 2.4 Untergrenze durch das Kreuz

Wähle die volle Zeile a₀ und die volle Symbolklasse c₀. Sie haben genau eine gemeinsame Zelle, deshalb |S|=2q−1, e=q−1. Jede Spalte enthält einen Punkt der vollen Zeile und einen der vollen Klasse; die Schnittspalte enthält nur einen, die übrigen genau zwei. Alle Linien sind getroffen.

Jedes der (q−1)² Löcher ist für die Symbolspitze (über c₀) und die Zeilenspitze (über a₀) bedient. Für die Spaltenspitze fixiere eine Zeile a≠a₀; genau eine Spalte d enthält in dieser Zeile c₀. Das ausgewählte Paar in d besteht aus dieser Zelle und der Zelle der Zeile a₀. Seine beiden Kreuzungen in den Koordinaten Zeile/Symbol liefern genau ein Loch in Zeile a (die andere Kreuzung liegt in a₀). Andere Spalten können keine Spaltenbedienung eines Lochs in Zeile a erzeugen, da die einzige ausgewählte Zelle dieser Zeile in d liegt. Es gibt also genau q−1 weitere bediente Paare.

    σ₃ = 2(q−1)²+(q−1) = (q−1)(2q−1),
    σ₃/e = 2q−1.

Die Konstruktion funktioniert in jedem lateinischen Quadrat. Nr. 143 trägt vollständig. Insbesondere ρ₃(q)=(2+O(q^(-1/2)))q, wobei die Untergrenze tatsächlich 2q−1 lautet.

### 2.5 Nebenbefund zu §2.3 (nicht Teil von Satz 1)

Die Aussage „Höchstens zwei Drittel des Budgets können auf vollen Flächen liegen (Kreuz), nicht alles“ ist als universelle Schranke falsch. Wähle in einem beliebigen lateinischen Quadrat S = alle Zellen bis auf eine. Dann e=q²−q−1. In jeder Linienart sind q−1 Linien voll, die eine durch das Loch enthält q−1 ausgewählte Punkte. Das Gesamtbudget über die drei Arten ist 3e, davon liegen 3(q−1)² auf vollen Linien. Der Anteil ist (q−1)²/(q²−q−1)>2/3, denn 3(q−1)²−2(q²−q−1)=(q−2)²+1>0. Für q=3 beispielsweise 4/5. Dieser Anteil strebt sogar gegen 1. Bei S=L ist er 1.

Die exakte Aussage, dass ein nichtvolles nichttransversales Quadrat nicht in allen drei Arten ausschließlich Linien der Besetzung 1 oder q haben kann, trägt hingegen: Sind je Art t Linien voll, dann e=t(q−1). Die Vereinigung der vollen Zeilen und Spalten enthält 2tq−t² Punkte. Die Ungleichung 2tq−t²≤q+t(q−1) ist äquivalent zu (t−1)(q−t)≤0, also t=0,1,q. Bei t=1 bilden die vollen Zeile/Spalte bereits ein Kreuz mit 2q−1 Punkten; eine volle Symbolklasse enthält darin höchstens zwei Punkte, also ist q≥3 unmöglich. t=0 und t=q sind die trivialen Fälle.

**Reparatur:** Den 2/3-Satz auf das konkrete Kreuz aus §2.1 Schritt 7 beschränken (dort ist der Anteil genau 2/3). Das Argument für die Konstante 3 benutzt die Bedienungszahl und die Schichtung, nicht diesen falschen allgemeinen Sättigungsanteil. Auch die Bemerkung nach Satz 1 „Jede Spalte enthält zwei S-Zellen“ muss „bis auf die Schnittspalte, die eine enthält“ heißen (wie der nachfolgende Budgetwert q−1 bereits impliziert).

## 3. Nr. 144: Satz 2 und Nichtlinearität

Sei h_L=(q−1)b−s. Jedes der (q+1)h_L Paare (p,m) ist durch den Schubfachbeweis in §1 in mindestens einem 3-Flach bedient. Dessen r=3-Überschuss ist positiv, da e=0 kollisionsfrei ist. Die Definition von ρ₃ umfasst **alle** lateinischen Quadrate mit einer Überdeckung durch Zeilen, Spalten und Symbole, e≥1. Also gilt σ₃(G)≤ρ₃ e_G auch für e_G=0. Kein globaler Fortsetzbarkeitszwang ist in der Definition nötig; der lokale Supremumsbereich ist größer als oder gleich dem der tatsächlich auftretenden Flachs und folglich sicher für eine obere Schranke.

Summieren über alle Typen und Flachs gibt

    (q+1)((q−1)b−s) ≤ Σ_G σ₃(G) ≤ ρ₃ binom(q+1,3) s.

Auflösen nach s ergibt exakt

    s ≥ 6(q−1)b / (ρ₃ q(q−1)+6).

ρ₃≤3q reproduziert Nr. 121 exakt. Die zweite obere Schranke von Satz 1 liefert

    s q²/b ≥ 6q/(2q+2+√(54q)+6/[q(q−1)])
           = 3 − O(q^(-1/2)).

Für q≥4 erhält man mit der ersten oberen Schranke sogar unmittelbar die behauptete explizite Konstante 2,3: Der Nenner des Ausdrucks 6/(ρ₃/q+6/[q²(q−1)]) ist höchstens

    (1+√(13+36/16))/2 + 1/8 = (5+2√61)/8.

Es gilt 48/(5+2√61)>23/10 (äquivalent zu 365>46√61; beide Seiten positiv und 365²>46²·61). Damit ist die Konstante 2,3 sicher ohne numerischen Rundungscheck.

**Urteil Nr. 144: B.** Gültig für jedes ganze q≥3, nichtlineare Hüllen ausdrücklich eingeschlossen. Kein Schluss auf beliebige T außerhalb einer lateinischen Hülle, auf gestörte Hüllen oder auf Lemma Z.

## 4. Nr. 146: Hierarchie und exaktes Z-T-Kriterium

Für 3≤r≤n=q+1 wähle zu jedem (p,m) eine einzige Kollision mit Basis {j,j′}. Sie liegt in genau binom(n−3,r−3) r-Flachs durch p (Typ muss die drei Koordinaten enthalten). Damit wird jedes Paar mindestens so oft bedient. Aus dem Budget je Typ und der Kollisionsfreiheit bei e_G=0 folgt

    n h_L binom(n−3,r−3) ≤ Σ_G σ_r(G) ≤ ρ_r binom(n,r) s.

Da binom(n,r)/binom(n−3,r−3)=n(n−1)(n−2)/[r(r−1)(r−2)], erhält man

    s ≥ (q−1)b/[1+ρ_r q(q−1)/(r(r−1)(r−2))].

**Triviale Schranke:** Fixiere ein Paar x,y in einer 2-Fläche mit freien Koordinaten j,j′. Für eine Spitze m außerhalb {j,j′} gibt es höchstens zwei mögliche Löcher: Ihre j,j′-Werte müssen die gekreuzten Werte der beiden Punkte sein, und alle übrigen außer m sind fest. Die Achsengerade in m bestimmt p eindeutig. Es gibt r−2 Spitzen. Daher σ_r≤2(r−2)Σ_F binom(u_F,2)≤q(r−2)binom(r,2)e_G, weil u_F(u_F−1)≤q E_F und das Budget je Orientierung e_G ist. Eingesetzt folgt exakt Nr. 121.

**Monotonie:** Für 3≤r′≤r betrachte eine lokale Hülle der Dimension r mit Überschuss e>0. Jedes dort bediente Paar liegt (über eine fest gewählte Kollision) in mindestens binom(r−3,r′−3) Teilflachs. Summe der Überschüsse ist binom(r,r′)e. Daher

    ρ_r ≤ ρ_r′ binom(r,r′)/binom(r−3,r′−3),
    ρ_r/[r(r−1)(r−2)] ≤ ρ_r′/[r′(r′−1)(r′−2)].

Die Nenner der garantierten Untergrenzen fallen also monoton mit r. Das ist eine Monotonie der normierten Extremalgröße, nicht notwendig von ρ_r selbst. Für die allgemeine, alle Hüllen umfassende Definition gilt dies ohne Fortsetzungsannahme.

**Exaktheit:** Definiere s_min(q) als Minimum über sämtliche lateinischen Hüllen L⊆[q]^(q+1) und zulässige T. Die Familie ist nichtleer (z.B. Summenhülle modulo q mit T=L), endlich, und s>0 folgt bereits aus der Kollisionsexistenz und Kollisionsfreiheit bei e=0. Für r=n bedient die einzige ganze Hülle jedes (Loch,Spitze), also

    σ_n/e = n((q−1)b/s − 1).

Dies fällt streng mit s. Das Supremum ist ein Maximum und exakt

    ρ_n(q)=n((q−1)b/s_min(q) − 1).

Satz 3 gibt bei r=n deshalb genau s_min(q) zurück, nicht notwendigerweise die Größe eines beliebigen T.

**Äquivalenz:** Setze a(q)=s_min(q)q²/b. Dann ist identisch

    ρ_n(q)/q⁴ = (1−q^(-2))/a(q) − (q+1)/q⁴.

Folglich ρ_n(q)=o(q⁴) genau dann, wenn a(q)→∞, d.h. Z-T in der uniformen Form über alle lateinischen Hüllen und zulässigen T. Dieser Quantor ist wichtig: Bei einer auf additive Hüllen beschränkten Z-T-Variante wäre entsprechend das nur über diese Hüllen laufende ρ_n zu nehmen. Aus der allgemeinen Definition wird hier keine Äquivalenz mit der eingeschränkten Variante behauptet.

**Hinreichendes Kriterium:** Schreibe Satz 3 normiert als

    s q²/b ≥ 1/[1/((q−1)q²) + ρ_r/(q r(r−1)(r−2))].

Für r≥3 ist r(r−1)(r−2)≥(2/9)r³. Gilt für eine Wahl r(q)∈[3,q+1] die Bedingung ρ_r(q)=o(r³q), so tendiert der Nenner gegen null; der Quotient divergiert. Insbesondere trägt die in Nachtrag 29 angegebene Variante mit r(q)→∞. Die Bedingung ist kein bewiesener asymptotischer Wert für ρ_r. Da bei r=q+1 die letzte Stufe exakt ist, ist Z-T auch äquivalent zur Existenz einer solchen Wahl r(q), wenn die letzte Stufe erlaubt ist.

**Urteil Nr. 146: B.** Die Hierarchie ist ein korrekter Reduktionsrahmen, kein Beweis von Z-T.

## 5. Optional Nr. 145: unabhängige exakte Enumeration

Statt die CP-SAT-Läufe erneut auszuführen, habe ich ein eigenständiges C++17-Programm ohne externe Bibliotheken geschrieben und ausgeführt. Es erzeugt alle reduzierten lateinischen Quadrate (erste Zeile und erste Spalte 0,...,q−1), partitioniert sie in vollständige Isotopieklassen und zählt für jede Klasse die Bedienungen exakt. Jede Isotopie besteht aus drei unabhängigen Permutationen von Zeilen, Spalten und Symbolen; sie erhält Überdeckung, Überschuss und σ₃. Jeder Quadrattyp lässt sich in reduzierte Form bringen. Um alle reduzierten Vertreter einer Klasse zu erhalten, genügen Wahl der ursprünglichen ersten Zeile und der Spaltenpermutation; danach sind Symbolnormierung (erste Zeile in natürlicher Ordnung) und Zeilenreihenfolge (erste Spalte in natürlicher Ordnung) eindeutig bestimmt. Der Code prüft die disjunkte und vollständige Abdeckung der selbst erzeugten reduzierten Quadrate durch die Bahnen.

Die Enumeration benutzt Zellmengen als Bitmasken. Für jedes p und jede Spitze werden die q−1 möglichen kollidierenden Zellpaare direkt aus den drei Koordinaten der Zellen generiert, ohne Optimierer. Ein Loch-Spitze-Paar wird genau einmal gezählt, falls wenigstens eines dieser Zellpaare vollständig in S liegt. Es werden sämtliche Teilmengen der jeweiligen Größe besucht, die Überdeckung jeder Linie geprüft und die vier Schranken aus Satz 1 für jede zulässige Menge mit ganzzahligen Vergleichen kontrolliert (die Wurzel in Schranke 4 wird nach Vorzeichenprüfung quadriert). Für q=3,4 laufen alle e von 0 bis q²−q; für q=5 alle e=0,...,4. Ausgabe enthält Anzahl Teilmengen, Anzahl Überdeckungen und einen maximierenden Zeugen je Fall; Phi=-1 markiert leeren zulässigen Bereich.

| q | reduzierte Quadrate | Isotopieklassen (reduzierte Bahngrößen) | Φ(1),Φ(2),Φ(3),Φ(4), je Klasse gleich | ρ₃(q) |
|---|---:|---|---|---:|
| 3 | 1 | 1 (1) | 6,10,9,6 | 6 |
| 4 | 4 | 2 (1,3) | 6,15,21,24 | 15/2 |
| 5 | 56 | 2 (50,6) | 6,18,26,36 | 9 |

Für q=5 und e≥5 folgt aus der Lochschranke Φ(e)/e≤3(20−e)/e≤9, sodass keine weitere Enumeration nötig ist. Die vollständig enumerierten kleinen e erreichen 9 bei e=2 und 4. Für q=3,4 sind auch sämtliche größeren e in der Rohausgabe enthalten. Alle Aussagen der zu prüfenden CP-SAT-Tabelle für diese e stimmen mit der unabhängigen Enumeration überein. Die Restwerte für q=5 und sämtliche q≥6 sowie die 4-Flach-Solverläufe sind hier nicht nachgerechnet; sie sind für Nr. 145 entbehrlich.

Satz 2 liefert nach Aufrunden für q=3: s≥18/7 ⇒ s≥3; für q=4: s≥12; für q=5: s≥2500/31 ⇒ s≥81. Das sind Untergrenzen für jede lateinische Hülle, keine globalen Optima.

## 6. Empfehlung für Nachtrag 29

Nr. 142,143,144,146 auf B; Nr. 145 auf B + Code (unabhängige vollständige lokale Enumeration mit Restargument, statt ausschließlich CP-SAT-Messung). §2.3 wie oben korrigieren, insbesondere keinen allgemeinen 2/3-Sättigungssatz im Register führen. Die Aussagen zu 4-Flachs und Matching-Vermutung bleiben unverändert. Kein Z-T-Statusgewinn über die neue universelle Konstantenschranke hinaus.

## Anhang A – Prüfcode (vollständig)

Ausführung: `g++ -std=c++17 -O3 -Wall -Wextra schubfach2_check.cpp -o schubfach2_check && ./schubfach2_check > schubfach2_check.log`. Assertions waren aktiviert; Programm endete erfolgreich. Kein Zufall, kein Solver, kein Zeitlimitabbruch. Die Berechnung verwendet für q≤5 höchstens 25 Bits pro Maske; sämtliche arithmetischen Vergleiche liegen im verwendeten Ganzzahlbereich.

```cpp
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <set>
#include <string>
#include <vector>
using namespace std;
using U=uint32_t;
using Square=vector<int>;
int q;
Square a;
vector<int> rows,cols;
set<Square> reduced;
void gen(int k){
    if(k==q*q){reduced.insert(a);return;}
    int i=k/q,j=k%q;
    if(i==0||j==0){gen(k+1);return;}
    for(int v=0;v<q;++v){int b=1<<v;
        if((rows[i]|cols[j])&b)continue;
        a[k]=v;rows[i]|=b;cols[j]|=b;gen(k+1);
        rows[i]^=b;cols[j]^=b;
    }
}
// All reduced squares isotopic to A: choose old first row and column
// permutation; symbol normalization and row sorting are then forced.
set<Square> orbit(const Square&A){
    set<Square> out;vector<int> cp(q),sym(q),rp(q);
    for(int j=0;j<q;++j)cp[j]=j;
    do{for(int r=0;r<q;++r){
        for(int j=0;j<q;++j)sym[A[r*q+cp[j]]]=j;
        for(int i=0;i<q;++i)rp[sym[A[i*q+cp[0]]]]=i;
        Square B(q*q);
        for(int i=0;i<q;++i)for(int j=0;j<q;++j)B[i*q+j]=sym[A[rp[i]*q+cp[j]]];
        out.insert(B);
    }}while(next_permutation(cp.begin(),cp.end()));
    return out;
}
void check(const Square&A,int maxe){
    int N=q*q; U full=(U(1)<<N)-1;
    vector<array<int,3>> x(N);vector<U> lines(3*q,0);
    for(int p=0;p<N;++p){x[p]={p/q,p%q,A[p]};for(int m=0;m<3;++m)lines[m*q+x[p][m]]|=U(1)<<p;}
    // For each hole p and apex m, record all pairs with matching apex
    // and one shared non-apex coordinate on each side.
    vector<array<vector<U>,3>> pairs(N);
    for(int p=0;p<N;++p)for(int m=0;m<3;++m){int j=(m+1)%3,k=(m+2)%3;
        for(int u=0;u<N;++u)for(int v=0;v<N;++v)
            if(x[u][m]==x[v][m]&&x[u][m]!=x[p][m]&&x[u][j]==x[p][j]&&x[v][k]==x[p][k])
                pairs[p][m].push_back((U(1)<<u)|(U(1)<<v));
        assert(int(pairs[p][m].size())==q-1);
    }
    for(int e=0;e<=maxe;++e){
        int size=q+e, best=-1;uint64_t total=0,cover=0;U witness=0;
        U s=(U(1)<<size)-1;
        while(s<=full){
            ++total;bool ok=true;for(U l:lines)if(!(l&s)){ok=false;break;}
            if(ok){++cover;int sig=0;
                for(U h=full^s;h;h&=h-1){int p=__builtin_ctz(h);
                    for(int m=0;m<3;++m)for(U v:pairs[p][m])if((v&s)==v){++sig;break;}
                }
                assert(sig<=(q+e+3)*e && sig<=3*q*e && sig<=3*(N-q-e));
                int d=sig-((q-1)*(q+e)+3*e);
                assert(d<=0 || d*d<=36*e*e*e);
                if(sig>best){best=sig;witness=s;}
            }
            // Gosper's hack: next integer with exactly size set bits.
            U low=s&(-s), next=s+low;
            s=next|(((next^s)/low)>>2);
        }
        cout<<"e="<<e<<" subsets="<<total<<" covers="<<cover<<" Phi="<<best<<" witness=";
        if(best>=0)for(int p=0;p<N;++p)if(witness&(U(1)<<p))cout<<"("<<x[p][0]<<","<<x[p][1]<<","<<x[p][2]<<")";
        cout<<"\n";
    }
}
int main(){
    for(q=3;q<=5;++q){
        reduced.clear();a.assign(q*q,-1);rows.assign(q,0);cols.assign(q,0);
        for(int i=0;i<q;++i){a[i]=i;a[i*q]=i;rows[0]|=1<<i;cols[0]|=1<<i;rows[i]|=1<<i;cols[i]|=1<<i;}
        gen(0);set<Square> todo=reduced;int cls=0;
        cout<<"q="<<q<<" reduced="<<reduced.size()<<"\n";
        while(!todo.empty()){
            Square A=*todo.begin();auto O=orbit(A);++cls;
            for(const auto&B:O){assert(reduced.count(B));assert(todo.erase(B)==1);}
            cout<<"class="<<cls<<" orbit_reduced="<<O.size()<<" representative=";
            for(int i=0;i<q;++i){if(i)cout<<"/";for(int j=0;j<q;++j)cout<<A[i*q+j];}cout<<"\n";
            check(A,q==5?4:q*q-q);
        }
        cout<<"classes="<<cls<<"\n";
    }
}
```

## Anhang B – unveränderte Rohausgabe (stdout)

```text
q=3 reduced=1
class=1 orbit_reduced=1 representative=012/120/201
e=0 subsets=84 covers=3 Phi=0 witness=(0,1,1)(1,2,0)(2,0,2)
e=1 subsets=126 covers=18 Phi=6 witness=(0,0,0)(0,1,1)(1,2,0)(2,0,2)
e=2 subsets=126 covers=72 Phi=10 witness=(0,0,0)(0,1,1)(0,2,2)(1,0,1)(2,0,2)
e=3 subsets=84 covers=75 Phi=9 witness=(0,0,0)(0,1,1)(0,2,2)(1,0,1)(1,1,2)(2,0,2)
e=4 subsets=36 covers=36 Phi=6 witness=(0,0,0)(0,1,1)(0,2,2)(1,0,1)(1,1,2)(1,2,0)(2,0,2)
e=5 subsets=9 covers=9 Phi=3 witness=(0,0,0)(0,1,1)(0,2,2)(1,0,1)(1,1,2)(1,2,0)(2,0,2)(2,1,0)
e=6 subsets=1 covers=1 Phi=0 witness=(0,0,0)(0,1,1)(0,2,2)(1,0,1)(1,1,2)(1,2,0)(2,0,2)(2,1,0)(2,2,1)
classes=1
q=4 reduced=4
class=1 orbit_reduced=1 representative=0123/1032/2301/3210
e=0 subsets=1820 covers=8 Phi=0 witness=(0,1,1)(1,3,2)(2,2,0)(3,0,3)
e=1 subsets=4368 covers=96 Phi=6 witness=(0,0,0)(0,1,1)(1,3,2)(2,2,0)(3,0,3)
e=2 subsets=8008 covers=960 Phi=15 witness=(0,0,0)(0,1,1)(0,3,3)(1,2,3)(2,0,2)(3,0,3)
e=3 subsets=11440 covers=3760 Phi=21 witness=(0,0,0)(0,1,1)(0,2,2)(0,3,3)(1,0,1)(2,0,2)(3,0,3)
e=4 subsets=12870 covers=7380 Phi=24 witness=(0,2,2)(0,3,3)(1,0,1)(1,1,0)(2,2,0)(2,3,1)(3,0,3)(3,1,2)
e=5 subsets=11440 covers=8848 Phi=21 witness=(0,0,0)(0,1,1)(0,2,2)(0,3,3)(1,0,1)(1,2,3)(2,0,2)(2,1,3)(3,0,3)
e=6 subsets=8008 covers=7216 Phi=18 witness=(0,0,0)(0,1,1)(0,2,2)(0,3,3)(1,0,1)(1,1,0)(1,2,3)(2,0,2)(2,1,3)(3,0,3)
e=7 subsets=4368 covers=4224 Phi=15 witness=(0,0,0)(0,1,1)(0,2,2)(0,3,3)(1,0,1)(1,1,0)(1,2,3)(1,3,2)(2,0,2)(2,1,3)(3,0,3)
e=8 subsets=1820 covers=1808 Phi=12 witness=(0,0,0)(0,1,1)(0,2,2)(0,3,3)(1,0,1)(1,1,0)(1,2,3)(1,3,2)(2,0,2)(2,1,3)(2,2,0)(3,0,3)
e=9 subsets=560 covers=560 Phi=9 witness=(0,0,0)(0,1,1)(0,2,2)(0,3,3)(1,0,1)(1,1,0)(1,2,3)(1,3,2)(2,0,2)(2,1,3)(2,2,0)(2,3,1)(3,0,3)
e=10 subsets=120 covers=120 Phi=6 witness=(0,0,0)(0,1,1)(0,2,2)(0,3,3)(1,0,1)(1,1,0)(1,2,3)(1,3,2)(2,0,2)(2,1,3)(2,2,0)(2,3,1)(3,0,3)(3,1,2)
e=11 subsets=16 covers=16 Phi=3 witness=(0,0,0)(0,1,1)(0,2,2)(0,3,3)(1,0,1)(1,1,0)(1,2,3)(1,3,2)(2,0,2)(2,1,3)(2,2,0)(2,3,1)(3,0,3)(3,1,2)(3,2,1)
e=12 subsets=1 covers=1 Phi=0 witness=(0,0,0)(0,1,1)(0,2,2)(0,3,3)(1,0,1)(1,1,0)(1,2,3)(1,3,2)(2,0,2)(2,1,3)(2,2,0)(2,3,1)(3,0,3)(3,1,2)(3,2,1)(3,3,0)
class=2 orbit_reduced=3 representative=0123/1032/2310/3201
e=0 subsets=1820 covers=0 Phi=-1 witness=
e=1 subsets=4368 covers=96 Phi=6 witness=(0,2,2)(0,3,3)(1,1,0)(2,2,1)(3,0,3)
e=2 subsets=8008 covers=960 Phi=15 witness=(0,0,0)(0,1,1)(0,3,3)(1,2,3)(2,0,2)(3,0,3)
e=3 subsets=11440 covers=3760 Phi=21 witness=(0,0,0)(0,1,1)(0,2,2)(0,3,3)(1,0,1)(2,0,2)(3,0,3)
e=4 subsets=12870 covers=7380 Phi=24 witness=(0,2,2)(0,3,3)(1,0,1)(1,1,0)(2,2,1)(2,3,0)(3,0,3)(3,1,2)
e=5 subsets=11440 covers=8848 Phi=21 witness=(0,0,0)(0,1,1)(0,2,2)(0,3,3)(1,0,1)(1,2,3)(2,0,2)(2,1,3)(3,0,3)
e=6 subsets=8008 covers=7216 Phi=18 witness=(0,0,0)(0,1,1)(0,2,2)(0,3,3)(1,0,1)(1,1,0)(1,2,3)(2,0,2)(2,1,3)(3,0,3)
e=7 subsets=4368 covers=4224 Phi=15 witness=(0,0,0)(0,1,1)(0,2,2)(0,3,3)(1,0,1)(1,1,0)(1,2,3)(1,3,2)(2,0,2)(2,1,3)(3,0,3)
e=8 subsets=1820 covers=1808 Phi=12 witness=(0,0,0)(0,1,1)(0,2,2)(0,3,3)(1,0,1)(1,1,0)(1,2,3)(1,3,2)(2,0,2)(2,1,3)(2,2,1)(3,0,3)
e=9 subsets=560 covers=560 Phi=9 witness=(0,0,0)(0,1,1)(0,2,2)(0,3,3)(1,0,1)(1,1,0)(1,2,3)(1,3,2)(2,0,2)(2,1,3)(2,2,1)(2,3,0)(3,0,3)
e=10 subsets=120 covers=120 Phi=6 witness=(0,0,0)(0,1,1)(0,2,2)(0,3,3)(1,0,1)(1,1,0)(1,2,3)(1,3,2)(2,0,2)(2,1,3)(2,2,1)(2,3,0)(3,0,3)(3,1,2)
e=11 subsets=16 covers=16 Phi=3 witness=(0,0,0)(0,1,1)(0,2,2)(0,3,3)(1,0,1)(1,1,0)(1,2,3)(1,3,2)(2,0,2)(2,1,3)(2,2,1)(2,3,0)(3,0,3)(3,1,2)(3,2,0)
e=12 subsets=1 covers=1 Phi=0 witness=(0,0,0)(0,1,1)(0,2,2)(0,3,3)(1,0,1)(1,1,0)(1,2,3)(1,3,2)(2,0,2)(2,1,3)(2,2,1)(2,3,0)(3,0,3)(3,1,2)(3,2,0)(3,3,1)
classes=2
q=5 reduced=56
class=1 orbit_reduced=50 representative=01234/10342/23401/34120/42013
e=0 subsets=53130 covers=3 Phi=0 witness=(0,3,3)(1,0,1)(2,2,4)(3,4,0)(4,1,2)
e=1 subsets=177100 covers=400 Phi=6 witness=(0,1,1)(0,2,2)(1,4,2)(2,3,0)(3,0,3)(4,0,4)
e=2 subsets=480700 covers=9604 Phi=18 witness=(0,2,2)(1,2,3)(2,2,4)(2,3,0)(2,4,1)(3,1,4)(4,0,4)
e=3 subsets=1081575 covers=84900 Phi=26 witness=(0,0,0)(0,1,1)(0,3,3)(0,4,4)(1,2,3)(2,0,2)(3,0,3)(4,0,4)
e=4 subsets=2042975 covers=393525 Phi=36 witness=(0,0,0)(0,1,1)(0,2,2)(0,3,3)(0,4,4)(1,0,1)(2,0,2)(3,0,3)(4,0,4)
class=2 orbit_reduced=6 representative=01234/12340/23401/34012/40123
e=0 subsets=53130 covers=15 Phi=0 witness=(0,3,3)(1,1,2)(2,4,1)(3,2,0)(4,0,4)
e=1 subsets=177100 covers=400 Phi=6 witness=(0,1,1)(0,2,2)(1,4,0)(2,3,0)(3,0,3)(4,0,4)
e=2 subsets=480700 covers=9600 Phi=18 witness=(0,0,0)(0,1,1)(0,2,2)(1,4,0)(2,3,0)(3,0,3)(4,0,4)
e=3 subsets=1081575 covers=84900 Phi=26 witness=(0,0,0)(0,1,1)(0,3,3)(0,4,4)(1,2,3)(2,0,2)(3,0,3)(4,0,4)
e=4 subsets=2042975 covers=393525 Phi=36 witness=(0,0,0)(0,1,1)(0,2,2)(0,3,3)(0,4,4)(1,0,1)(2,0,2)(3,0,3)(4,0,4)
classes=2
```
