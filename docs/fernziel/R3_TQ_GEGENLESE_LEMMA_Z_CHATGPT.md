# Gegenlese LEMMA-Z (ChatGPT)

**Gesamturteil:** W0, W1, die Kopplungsidentität (★), Satz A, Satz A′ und das Korollar A′ sind richtig. Die beiden Ordnungsfolgen benötigen die angegebenen bzw. unten präzisierten asymptotischen Schwellen. Der wörtliche Stern und seine Trägerschranken tragen. Das Dreibein ist für alle 16 verlangten Parameterpaare vollständig bestätigt. Bei der Kandidatenstruktur `𝔓_k` ist die behauptete notwendige Bedingung `m ≤ q/2` **nicht bewiesen**: Der Beweis setzt `m(k−1)<q` voraus, was weder angenommen noch hergeleitet ist. `k≥3` lässt sich gleichwohl durch eine kurze Reparatur des vorhandenen Arguments beweisen. Die Bilanzgleichung und `c≈2k` im Regime `d=O(B/q²)` tragen. **Lemma Z im Allgemeinen bleibt offen.** Kein neuer Bauversuch.

## 0. Lesestand, Rahmen und Verfahren

Repo `Justus42/covering-arrays-theory`, Zweig `main`, fester Commit [`f1604b0f644d97ed1eeec0a9d51334083ce4f8e1`](https://github.com/Justus42/covering-arrays-theory/commit/f1604b0f644d97ed1eeec0a9d51334083ce4f8e1). Alle GitHub-Abrufe an diesem Commit. Keine Repo-Änderung. Gelesen:

- [`docs/fernziel/AUFTRAG_CHATGPT_GEGENLESE_LEMMA_Z.md`](https://github.com/Justus42/covering-arrays-theory/blob/f1604b0f644d97ed1eeec0a9d51334083ce4f8e1/docs/fernziel/AUFTRAG_CHATGPT_GEGENLESE_LEMMA_Z.md).
- [`docs/fernziel/claude/R3_TQ_LEMMA_Z_FABLE.md`](https://github.com/Justus42/covering-arrays-theory/blob/f1604b0f644d97ed1eeec0a9d51334083ce4f8e1/docs/fernziel/claude/R3_TQ_LEMMA_Z_FABLE.md), Prüfgegenstand, und `docs/fernziel/AUFTRAG_FABLE_LEMMA_Z.md`.
- `docs/THEOREMS.md` §4 (R, T′/K3′, flache Arrays); `docs/fernziel/R3_TQ_KOPPLUNG_CHATGPT.md` (K1–K3, (6), Paritätszeuge); `docs/fernziel/R3_TQ_GEGENLESE_MU_OQ_CHATGPT.md` §4; `docs/fernziel/claude/R3_TQ_SATZ_E_FABLE.md` (insbesondere §§1–4, (I)).

Ein Durchgang durch die vier Teilfragen, nur Prüfung und lokale Reparaturen. Keine Literaturrecherche. Der eigene Code benutzt ausschließlich Alphabetarithmetik und die Python-Standardbibliothek, weil die Aussagen nicht auf einem Körper beruhen. Er zählt Belegungen, Linien und Typen direkt, prüft zusätzlich W0/W1 an Kontrollwürfeln und (★) an echten kleinen Arrays sowie am lokalen Bündel. Keine Enumeration möglicher `𝔓_k`-Arrays, keine SAT-Suche, keine 4-Würfel-Fortsetzung. Die früheren Tabellen-Arrays wurden nicht erneut eingelesen; die Kontrolle ihrer publizierten Aggregate ist eine Zahlenkontrolle, keine unabhängige Rekonstruktion.

Notation wie bei Fable: `n=q+2`, `B=q^q`, `J=binom(n,2)`, `N=B+d`, `S⊆[q]^n` echte Menge, `G_F` das Gitter der belegten Zeilen und Spalten in einer 2-Fläche, `m_F=|S∩F|`, `a_F,b_F` Projektionsgrößen, `v(F)=Σ_{x∈G_F\S}2/t(x)` mit globalem Typ `t(x)` = Zahl belegter Koordinatengeraden durch x. Im lokalen Würfel ist der Typ ausdrücklich auf dessen drei Richtungen beschränkt. `R_l,R_v` zählen Überschuss (`m−1`) und nicht die Zahl der Flächen. In Klasse (a) ist `1≤L<q` eine ganzzahlige Schwelle. Wir arbeiten im relevanten Bereich `q≥3`.

## 1. Würfel und Kopplung (§§1.1–1.3)

**Urteil: bestätigt mit Präzisierungen.**

### 1.1 W0

**Beide Ungleichungen richtig.** Fixiere einen 3-Würfel Q. Für jede seiner drei Paarorientierungen partitionieren q Flächen den Würfel; echte Überdeckung heißt, dass jede mindestens einen Punkt trägt. Daher ist `Σ_F(m_F−1)=|S∩Q|−q=ε_Q`. Jede einzelne Fläche hat damit `m_F−1≤ε_Q`.

Für die zweite Aussage projiziere Q längs c auf die Schicht F, die freien Koordinaten seien i,j. Schreibe A,B′ für die beiden belegten Koordinatenmengen in F (B′ hier nicht die globale Größe B). Die Zahl belegter c-Geraden ist `|S∩Q|−e_c(Q)`, wobei `e_c(Q)=Σ_ℓ(|S∩ℓ|−1)_+` und über die c-Geraden des Würfels summiert wird. Die Positionen ihrer Projektion zerfallen disjunkt in die `m_F` Punkte von F, leere Gitterzellen von `A×B′`, halb belegte Positionen (genau ein Koordinatenwert aus A bzw. B′) und `A^c×(B′)^c`. Alle m_F Punkte der ersten Klasse haben eine belegte c-Gerade, in den beiden mittleren Klassen ist die Anzahl per Definition y_c bzw. z_c, die letzte Klasse hat höchstens `(q−a_F)(q−b_F)` Positionen. Damit

`q+ε_Q−e_c(Q) ≤ m_F+y_c+z_c+(q−a_F)(q−b_F)`.

Umstellen und `ε_Q≥m_F−1` ergeben beide gedruckten Ungleichungen. Keine Annahme über Einfachbesatz der Linien nötig.

**Präzisierung der Lesart:** Die Bedingung `(q−a)(q−b)<q−1` ist nicht äquivalent zu `a,b≥q−O(√q)`; nur bei etwa gleich großen Defiziten folgt eine solche Aussage über beide Größen. Beispiel `q=5`, `a=5,b=1`: das Produkt ist null. Der Code prüft dazu den lochfreien Würfel `{(x,0,0):x∈[5]} ∪ {(0,y,y):1≤y≤4}`. Allgemein kann schon ein Defizit null sein, während das andere linear in q ist. Außerdem garantiert der vereinfachte untere Ausdruck eine positive Verunreinigung erst, wenn `(q−a)(q−b)+e_c(Q)<q−1`; der stärkere erste Ausdruck kann auch sonst positiv sein. Das Wort „nur“ ist deshalb nicht als notwendige Bedingung an tatsächliche Verunreinigung zu lesen. W0 selbst ist unberührt. Für a=b=λq mit festem λ<1 ist der vereinfachte Ausdruck asymptotisch in der Tat nicht positiv.

### 1.2 W1 und die drei Kontrollwürfel

**Richtig.** In den beiden zur Orientierung von F verschiedenen Orientierungen ist die gesamte Überschusssumme je ε_Q; je voller Fläche sind q−1 abzuziehen. Also `light=2ε_Q−(q−1)s`.

Für s=0 besitzt F q Punkte und die übrigen q−1 parallelen Schichten mindestens je einen: `|S∩Q|≥2q−1`, `ε_Q≥q−1`, `light≥2(q−1)`.

Für s≥1 sind F und die s vollen orthogonalen Flächen zu betrachten. Zwei verschiedene parallele Flächen sind disjunkt. Zwei nichtparallele Flächen schneiden sich in genau einer Koordinatengeraden, auf der beide aufgrund der Permutationslage exakt denselben einen Arraypunkt haben. Es gibt s schneidende Paare mit F und h₂h₃ Paare zwischen den orthogonalen Familien. Die zweigliedrige Bonferroni-Ungleichung (Inklusions-Exklusions-Untergrenze) ist auch bei Dreifachschnitten gültig: `|S∩Q|≥q(1+s)−s−h₂h₃`. Folglich

`light≥(q−1)s−2h₂h₃≥s(q−1−s/2)`.

Für `1≤s≤q−1` gilt `q−1−s/2≥(q−1)/2`, und `s/2≥(1+s)/4`. Zusammen mit s=0 tragen alle drei Abschätzungen. Für jedes nichtdichte Paar ist insbesondere `light≥(q−1)/2` (für s=0 viel stärker).

Kontrollen im ausgeführten Code, jeweils q=4 bis 10:

- K2: `x+y+z=0 mod q`, q² Punkte, alle 3q Flächen voll, `s=2q`, `ε=q²−q`, `light=0`.
- Minimales Kreuz `T={(x,x,0)}∪{(x,0,x)}` mit x über dem Alphabet: `2q−1` Punkte, genau zwei volle Flächen, für beide `s=1`, `ε=q−1`, `light=q−1`. Die Aussage „Kreuz“ meint dieses minimale Modell, nicht einen beliebig um zusätzliche Punkte erweiterten Würfel.
- Ein volle Fläche plus die z-Gerade durch ihren Nullpunkt (ohne doppeltes Zählen): ebenfalls `2q−1` Punkte, `s=0`, `light=2(q−1)`. Hier sind Geradenwiederholungen erlaubt. Das zeigt, dass der Fall s=0 im Lemma tatsächlich vorkommt und die eigene Abschätzung erreicht.

Alle 21 Würfel durch direkte Prüfung aller Flächen bestätigt; alle W0- und zutreffenden W1-Ungleichungen im Code zusätzlich verifiziert.

### 1.3 Kopplungsidentität (★)

**Richtig einschließlich der im Auftrag genannten Mehrfachbesatzfrage.** Ein Tripel `(F,c,G)` der linken Seite ist durch eine ausgewählte volle F, eine Richtung c außerhalb ihrer Orientierung und eine nicht volle G im Würfel mit genau einer gemeinsamen Achse i bestimmt. Die Schnittgerade `F∩G` liegt ganz in F; **weil F eine volle Permutation ist, enthält jede ihrer Koordinatengeraden genau einen Punkt von S**. Dieser Punkt p ist eindeutig. G kann sehr wohl an anderen Geraden mehrfach belegt sein, aber nicht an `F∩G`: Ein zweiter S-Punkt dort läge in F und widerspräche der Vollheit. Also erhält man genau das Quadrupel `(p,i,F,G)`.

Umgekehrt: Ein Term im Produkt `D'_{p,i}λ_{p,i}` wählt F aus der ausgewählten vollen Familie und eine nicht volle G, beide durch `ℓ_i(p)`. Ihre zweite Richtung kann nicht übereinstimmen, denn dann wären es dieselbe Fläche, die nicht zugleich voll und nicht voll sein kann. Die zweite Richtung von G ist das eindeutige c außerhalb der F-Orientierung. Da F und G sich in p treffen, liegt G in `Q_c(F)`, und ihr Schnitt ist exakt `ℓ_i(p)`. Die Konstruktionen sind invers. Das Gewicht `m_G−1` ist auf beiden Seiten gleich; G hat an der Schnittgeraden mindestens den einen Punkt p und kann nicht leer sein. Damit gilt die Gleichheit für **jede** Teilfamilie `𝒱′`, ohne Bedingung an den übrigen Linienbesatz.

Codekontrolle: Für q=3,4 werden der volle Paritätszeuge, der Paritätszeuge ohne Ursprung und die letztere Menge mit einem neuen Punkt `(1,0,…,0)` geprüft. Alle sind echte Arrays (alle `JB` Flächen nichtleer). Die letzte Menge enthält tatsächlich Mehrfachgeraden außerhalb voller Flächen, etwa die Gerade in der zweiten Richtung durch den neuen Punkt und `(1,q−1,0,…,0)`. Jeweils stimmen beide Summen für alle vollen Flächen und für die deterministisch gewählte Hälfte exakt. Beim Paritätszeugen sind beide null, beim modifizierten q=3-Zeugen jeweils 360 bzw. 180; die weiteren Zahlen stehen unverändert in der Ausgabe. Dies ist eine direkte unabhängige Summenkontrolle und nicht der Ersatz des obigen Bijektionsbeweises.

## 2. Satz A, Satz A′, Korollar A′ (§§1.4–1.5)

**Urteil: bestätigt mit Präzisierungen der asymptotischen Voraussetzungen.**

### 2.1 Satz A — alle vier Schritte

1. Fixiere F voll, Orientierung `{i,j}`. Jede gezählte orthogonale volle G in einem `Q_c(F)` besitzt genau eine gemeinsame Richtung mit F und schneidet F in genau einem S-Punkt. Umgekehrt wird jede von F verschiedene volle Fläche durch einen Punkt von F, deren Orientierung i oder j enthält, genau einmal in genau diesem c gezählt. Insbesondere kann sie nicht für mehrere Punkte von F gezählt werden. Deshalb ist `Σ_c s_c(F)≤q(D−1)`, da F q Punkte hat, jeder mit höchstens D vollen Flächen einschließlich F. Weil jede dichte Richtung wenigstens q zu dieser Summe beiträgt, sind es höchstens D−1. Bei D=0 gibt es keine volle F; die Aussage ist dann vakuos.
2. Von den q möglichen c sind somit mindestens `q−D+1` nichtdicht, falls F existiert. W1 liefert für jedes `light≥(q−1)/2`. Der Beitrag sämtlicher vollen F zur linken Seite von (★) ist mindestens `N_v(q−D+1)(q−1)/2 = (q−D+1)R_v/2`.
3. Gruppiere die rechte Seite nach `(G,p)` für nicht volle G und `p∈S∩G`. Eine volle F durch p kann höchstens **eine** der beiden Richtungen von G teilen, weil sonst F=G. Deshalb beträgt die Zahl zulässiger F (mit der gemeinsamen Richtung mitgezählt) höchstens `j^v(p)≤D`, nicht 2D. Der Beitrag ist höchstens `D Σ_G m_G(m_G−1)≤LD R_l`. So folgt `R_v≤2LD R_l/(q−D+1)` für `D≤q`.
4. **Bilanz stimmt mit der abgenommenen Fassung überein.** In §4 der MU-OQ-Gegenlese wurde für `E₁=Σ_i e_i≥0`, `H′=Σ_{x∉S}(t(x)−1)(t(x)−2)/2≥0` bewiesen:

   `(q−1)B+(q²+q−1)d+E₁+H′ ≤ Σ_F min(q,m_F)(m_F−1)`.

   Weglassen der beiden nichtnegativen Zusatzterme und Aufteilung in volle bzw. nicht volle Flächen liefert genau Fables Ungleichung mit RHS `L R_l+qR_v`. K1 liefert `R_v+R_l=Jd`. Für `D≤q/2` ist `qR_v ≤ [2qLD/(q−D+1)]R_l ≤4LD R_l≤4LD Jd`. Deshalb

   `(q−1)B≤[LJ(1+4D)−q²−q+1]d`.

   Der Nenner muss bei Existenz einer solchen echten Menge positiv sein (die linke Seite ist positiv); ist er nichtpositiv, sind die Voraussetzungen unerfüllbar. Bei positivem Nenner ist die gedruckte Schranke richtig, ganzzahlig ggf. aufzurunden.

**Asymptotik:** Für D≥1 ist der Nenner `O(LD q²)`, daher `d=Ω(B/(qLD))`. Bei D=0 ist der Ausdruck `1/(LD)` nicht definiert; einheitlich schreibt man `Ω(B/[qL(1+D)])`. Bei D=0 greift unmittelbar die flache Schranke. q=5, L=4, D=0 ergibt `12500/55=2500/11`, also d≥228, verträglich mit dem gegebenen Wert 1125. Keine Aussage über die vollen Flächen des 328er-Arrays ohne deren Daten.

**Lemma-Z-Folge:** Für eine Nichtsingleton-Fläche gilt `v(F)≤min(q,m_F)(m_F−1)` (Lemma R). Bei festem ε>0 und `L/q<ε` ist daher jede ε-wertvolle Nichtsingleton-Fläche voll. Dann

`η_ε≤R_v/(Jd)≤2LD/(q−D+1)≤4LD/q`.

Für `LD=o(q)` und D≥1 (damit L=o(q)) geht dieser Anteil gegen null; auch D=0 mit L=o(q) ist eingeschlossen, dann ist er null. Präziser einheitlicher hinreichender Parameterbereich: `L(1+D)=o(q)` und `D≤q/2`. Für D=0, L/q nicht klein, folgt die Eta-Behauptung nicht durch die Aussage „wertvoll ⇒ voll“. Bei `L(1+D)=o(q)` liefert auch die untere Schranke für d direkt den Ausschluss einer Folge mit d≤C B/q². **Die beabsichtigte Teilklassenfolgerung ist bewiesen; nicht Lemma Z für beliebig wachsende L,D ohne diese Beschränkung.**

### 2.2 Satz A′ — insbesondere Cauchy–Schwarz

Setze `D⁰=D⁰_{p,i}`. Jedes geordnete Paar verschiedener voller Flächen aus `𝒱₀` mit einer gemeinsamen Geraden durch p wird genau einmal als `(F,c,G)` gezählt, wie in (★). Folglich `Σ_{F,c}s⁰_c=Σ_{p,i}D⁰(D⁰−1)`. Jede F aus `𝒱₀` trägt 2q Punkt-Richtungs-Inzidenzen, also `ΣD⁰=2q|𝒱₀|`. Mithin

`Σ_{F,c}(1+s⁰_c)=Σ(D⁰)²−½ΣD⁰≥½Σ(D⁰)²`

wegen der Ganzzahligkeit und Nichtnegativität `D⁰²≥D⁰`. Aus W1 für alle diese nichtdichten Paare und `s_c≥s⁰_c` ist die linke Seite von (★) mindestens `(q−1)/8 · Σ(D⁰)²`.

Rechts gilt unmittelbar Cauchy–Schwarz `ΣD⁰λ≤(Σ(D⁰)²)^(1/2)(Σλ²)^(1/2)`; alle Summen laufen über dieselben endlichen `(p,i)`. Für jede dieser Inzidenzen gibt es höchstens q+1 2-Flächen mit i als Richtung, jede nicht volle mit Überschuss ≤L−1. Daher `λ≤(q+1)(L−1)`. Jede nicht volle G zählt `m_G−1` genau für ihre m_G Punkte und beide Richtungen. Damit

`Σλ=Σ_G 2m_G(m_G−1)≤2L R_l`,

`Σλ²≤2L(L−1)(q+1)R_l`.

Setze `X=Σ(D⁰)²`. Wenn X=0, ist `𝒱₀=∅`, die Behauptung trivial. Sonst quadrieren nach Division durch √X:

`X≤64/(q−1)²·Σλ²≤128L(L−1)(q+1)R_l/(q−1)²`.

Da `(q−1)|𝒱₀|=(q−1)/(2q)·ΣD⁰≤(q−1)/(2q)·X`, folgt exakt

`R(𝒱₀)≤64L(L−1)(q+1)/(q(q−1))·R_l`.

Alle Faktoren 2, 4, 8, 64, 128 stimmen. Insbesondere wurde Cauchy–Schwarz nicht in der falschen Richtung eingesetzt. L=1 führt korrekt zu `𝒱₀=∅`.

**Bündel:** Das lokale Muster aus q+1 vollen Flächen mit gemeinsamer i-Gerade und demselben Punkt auf ihr wird als Menge aus dem Ursprung und den Punkten mit `x_i=x_j≠0` und sonst null (j≠i) realisiert. Es ist **kein echtes globales Array**, wird hier nur als lokaler Identitätstest verwendet. Für q=3,4 liefert die direkte Kontrolle `R_l/R_v=q/2`, beide Seiten von (★) `(q+1)q(q−1)` (24 bzw. 60). Die Teilfamilienkontrolle funktioniert ebenfalls. Dieses Muster bestätigt die Rechnung, nicht die Erreichbarkeit von Satz A′ als Schranke.

### 2.3 Korollar A′ — Dichteschwelle und Folgerung für Z

**Richtig.** Dichte heißt `h₂+h₃≥q`, somit mindestens eine dieser beiden Familien hat wenigstens `ceil(q/2)` volle Flächen. In dieser Orientierung des Würfels beträgt nach W0.1 der Überschuss wenigstens `ceil(q/2)(q−1)` (alle anderen Flächen nichtleer). Insbesondere `ε_Q≥q(q−1)/2`, also `|S∩Q|≥q(q+1)/2`. Auch für ungerades q ist die gedruckte schwächere, nicht gerundete Ungleichung richtig. Voraussetzung `|S∩Q|<q(q+1)/2` für alle Q schließt jedes dichte Paar aus; also `𝒱₀=𝒱`.

Mit Satz A′ und der Bilanz aus 2.1 ergibt sich

`(q−1)B+(q²+q−1)d ≤ L R_l + q R_v ≤ LJ[1+64(L−1)(q+1)/(q−1)]d`.

Die gedruckte Schranke entsteht durch Weglassen des positiven Terms `(q²+q−1)d`; kein Vorzeichenfehler. Sie ist also etwas schwächer als die direkte Umstellung, aber gültig. Der Nenner ist `O(q²L²)`, also `d=Ω(B/(qL²))`.

Für festes L oder allgemeiner `L²=o(q)` folgt Lemma Z in dieser Teilklasse (keine Folge mit `d≤CB/q²` möglich). Alternativ direkt `η_ε≤R_v/(Jd)=O(L²/q)` für festes ε und L=o(q). Ohne `L²=o(q)` liefert diese Abschätzung nicht zwingend η→0. Die Formulierung in der Zusammenfassung ist daher mit einer Schwellenbedingung zu lesen; die exakte endliche Aussage bleibt gültig.

### 2.4 Ergänzend zu den als Beweis bezeichneten Aussagen in §1.6 (kein zusätzlicher Forschungsauftrag)

**Lemma D richtig:** Bei dichter voller F besitzen alle Gitterzellen in einer vollen orthogonalen Zeile oder Spalte eine belegte c-Gerade. Es bleiben höchstens `(q−h₂)(q−h₃)≤q²/4` Positionen außerhalb (arithmetisches Mittel, h₂+h₃≥q). Nach Abzug von höchstens q S-Punkten sind mindestens `3q²/4−q` leere Gitterzellen vom globalen Typ ≥3. Gegenüber Typ 2 verlieren diese mindestens 1/3 pro Zelle. `v(F)≤q²−q−(3q²/4−q)/3=(3/4)q²−(2/3)q` stimmt.

**Folge nur in präzisiertem Schwellenregime:** Bei `L²=o(q)` trägt der nichtdichte volle Anteil nach A′ nur `o(Jd)` Überschuss. Nichtvolle Flächen haben Wert pro Überschusseinheit ≤L=o(q), die übrigen vollen ≤`[(3/4)q²−(2/3)q]/(q−1)=(3/4)q+O(1)`. Daher tatsächlich `v̄≤(3/4+o(1))q` und über K3′ `c=d/(B/q²)≥8/3−o(1)`. Ohne eine kleine Schwelle L bzw. Kontrolle des nichtdichten Anteils ist diese globale Folgerung nicht aus dem lokalen Lemma D bewiesen. Für festes L trägt sie ohne Nabenschranke und ohne Ausschluss dichter Würfel, wie beabsichtigt, ist aber schwächer als Satz O. Dichte Würfel: je Tripelorientierung `Σ_Q ε_Q=d`; mit der Dichteschwelle und `binom(n,3)=O(q³)` ergibt sich `O(qd)` über alle Orientierungen, korrekt. Die Ausbreitung der K2-Inseln bleibt Vermutung.

## 3. Stern und Dreibein (§§2.1–2.2, 3.2)

**Urteil: bestätigt mit Präzisierungen.**

### 3.1 Lemma S und Trägerschranken

Sei jede Orientierung mit genau einer Nichtsingleton-Fläche `F_ij` versehen. Dann ist `d>0` und deren Überschuss ist genau d (K1). Für jede dritte Koordinate c enthält der Würfel `Q_c(F_ij)` in der Orientierung ij nur diese eine Nichtsingleton-Fläche, also ist sein Überschuss d. Nach W0.1 enthält er auch die eindeutigen Nichtsingleton-Flächen `F_ic,F_jc` der anderen beiden Orientierungen. Somit stimmen ihre Fixwerte außerhalb i,j,c überein.

Fixiere eine Koordinate b. Betrachte alle Paare ohne b. Der Graph dieser Paare, benachbart wenn sie eine Koordinate teilen, ist zusammenhängend (für disjunkte Paare wähle ein Paar aus je einer ihrer Koordinaten). Für benachbarte Paare liegt ihre Vereinigung außerhalb b; nach dem Würfelargument haben ihre Flächen denselben Fixwert an b. Damit ist dieser Wert über alle Paare ohne b konstant, und die Zusammenfassung über alle b definiert ein Wort z, das in jeder `F_ij` liegt. In der Schreibweise mit Koordinatenrichtungen ist `F_ij=z+L_i+L_j`. **Es ist nicht bewiesen oder nötig, dass z zu S gehört.** Das Argument benötigt keine Periodizität oder Körperstruktur.

Für die Schranke setze `U=⋃G_F` über alle Nichtsingleton-Flächen. Jeder Punkt x außerhalb S vom Typ mindestens 2 gehört zu einem solchen Gitter: zwei belegte Geraden durch x in verschiedenen Richtungen haben zwei verschiedene S-Punkte (da x nicht in S) in der gemeinsamen 2-Fläche. Also liegen alle positiven Summanden von (I) in U. Da `t(x)−1≤n−1=q+1`, erhält man bei höchstens h Nichtsingleton-Flächen je Orientierung

`(q−1)B−(q+1)d ≤ Σ_{x∉S}(t(x)−1)_+ ≤ (q+1)|U\S| ≤ (q+1)hJq²`.

Das beweist `d≥(q−1)B/(q+1)−hJq²`; für h=1 ist es exakt die behauptete Sternschranke. Die Schranke benutzt die gemeinsame Lage z nicht, wie Fable richtig bemerkt. Negative rechte Seiten sind lediglich trivial. Die Aussage über den Maßstab `q^{q−3}` ist im Regime `d=Θ(B/q²)` und Überschuss pro schwerer Fläche `Θ(q)` als Größenordnung zu verstehen (z.B. wenn ein konstanter Anteil des Überschusses auf solchen Flächen liegt); sie gilt nicht als allgemeine exakte Anzahl aller Nichtsingleton-Flächen.

**§3.2:** Ist h stattdessen eine obere Grenze für die Zahl *schwerer* Flächen mit `m_F>L` je Orientierung, sei U die Gittervereinigung dieser Flächen. Außerhalb U gilt wie im Beweis von T′ die obere Schranke `Σ(t−1)_+≤X_l`, wobei hier nur außerhalb U summiert wird und `X_l=Σ_{m_F≤L}(a_F b_F−m_F)`. Lokal ist `a_F b_F−m_F≤L(m_F−1)`, also `X_l≤LJd`. Innerhalb U gilt `Σ(t−1)_+≤(q+1)hJq²`. Zusammen mit (I):

`(q−1)B−(q+1)d≤LJd+(q+1)hJq²`.

Umstellen beweist genau die gedruckte Formel. Falls h bereits alle Nichtsingleton-Flächen begrenzt, gilt sie ebenfalls, dann ist die erste Trägerschranke stärker (soweit ihre rechte Seite positiv ist). Bei `h=o(B/q⁴)` wird der Subtraktionsterm im Zähler `o(qB)`, daher `d=Ω(B/(qL))` für L≥1. Für den angeführten größeren Maßstab liefert diese Rechnung keine positive Schranke. Dies ist eine Prüfung der vorhandenen Formel, kein neuer Satz.

### 3.2 Dreibein — Konstruktion und vollständige Prüfung

Verwende das Alphabet `0,…,q−1`. Die Konstruktion aus der Lieferung ist korrekt. Die Ergänzungspunkte sind so zu wählen, dass ihre x-Koordinaten die `q−2m` noch unbenutzten Elemente aus `A^c\{a_1,…,a_m}` sind; ihre y-Koordinaten analog die unbenutzten Elemente aus `B^c\{0,b_1,…,b_{m−1}}`. Die z-Koordinaten sind `2m,…,q−1`. Beliebige Bijektionen zwischen diesen drei Listen sind zulässig; der Code verwendet die aufsteigende Reihenfolge. Alle drei Listen haben Länge q−2m, die Wahl der a- und b-Werte ist wegen `m≤q/2` möglich.

Die Mengen F, F′, F″ besitzen je m Punkte, F ist zu beiden anderen disjunkt, F′ und F″ schneiden sich genau in `(a_1,0,1)`. Zusammen mit q−2m Ergänzungspunkten ergibt dies `3m−1+q−2m=q+m−1`. Die x-Werte A und a₂,…,a_m kommen je einmal vor, a₁ kommt m-mal vor (einmal in F′ und m−1-mal zusätzlich in F″); die verbleibenden Werte kommen je einmal in der Ergänzung vor. Entsprechend kommt y=0 m-mal vor, alle anderen y einmal. Die Schicht z=0 enthält m Punkte, jede andere genau einen. Also ist der Würfel lochfrei, und jede Orientierung besitzt genau eine schwere Fläche (Größe m), die übrigen sind Singletons.

Die drei schweren Flächen sind Teilpermutationen: F hat verschiedene x,y, F′ verschiedene x,z und F″ verschiedene y,z. Da jede Gerade in einer 2-Fläche liegt und diese entweder ein Singleton oder eine Teilpermutation ist, kann keine Gerade mehrfach besetzt sein.

Gitterzellen von F sind `(x,y,0)` mit x,y∈A und x≠y. Kein anderer Punkt hat Projektion in A×B, folglich ist ihre z-Gerade leer. Die beiden in F liegenden Geraden sind belegt. Gitterzellen von F′ sind `(a_s,0,s′)` mit s,s′∈{1,…,m} und s≠s′. In jeder Schicht s′ liegt genau der Punkt `(a_{s′},0,s′)`, folglich ist die y-Gerade der Zelle leer. Gitterzellen von F″ sind `(a_1,y,z)` mit `y∈{0,b_1,…,b_{m−1}}` und `z∈{1,m+1,…,2m−1}` und ohne die m belegten Positionen. Jede dieser Schichten hat nur den einen F″-Punkt, dessen y-Wert von dem der leeren Zelle verschieden ist; also ist deren x-Gerade leer. Jede Gitterzelle hat somit **im Würfel** genau Typ 2. Die Singletons erzeugen keine Gitterzellen. Dies sagt nicht, dass die Typen im umgebenden n-dimensionalen Array ebenfalls 2 wären.

**Codeprüfung (verlangt):** Alle 16 Parameterpaare, ohne Ausnahme, einschließlich der nicht primzahlpotenten q=6,10. Der Code konstruiert T, bestimmt unabhängig alle `3q` Flächen, zählt alle drei Arten von Geraden über die entsprechenden zweikoordinatigen Projektionen, rekonstruiert jedes Gitter und prüft den Typ jeder seiner leeren Zellen über die drei Geraden durch diese Zelle. Er überprüft zusätzlich die Übereinstimmung der drei tatsächlich schweren Flächen mit F, F′ und F″. Die vollständigen Zeugen stehen in der unveränderten Rohausgabe.

| q | geprüfte m | Fälle | Ergebnis |
|---:|---|---:|---|
| 4 | 2 | 1 | alle Bedingungen erfüllt |
| 5 | 2 | 1 | alle Bedingungen erfüllt |
| 6 | 2,3 | 2 | alle Bedingungen erfüllt |
| 7 | 2,3 | 2 | alle Bedingungen erfüllt |
| 8 | 2,3,4 | 3 | alle Bedingungen erfüllt |
| 9 | 2,3,4 | 3 | alle Bedingungen erfüllt |
| 10 | 2,3,4,5 | 4 | alle Bedingungen erfüllt |
| Gesamt | | 16 | PASS |

Die Zahl der Typ-2-Zellen beträgt in jedem Test exakt `3m(m−1)` und alle drei Geradenüberschüsse sind null. F∩F′ und F∩F″ sind unbesetzte Schnittgeraden; F′∩F″ enthält einen S-Punkt. Die drei schweren Flächen haben zwar einen geometrischen gemeinsamen Punkt `(a_1,0,0)` (außerhalb S), also einen gemeinsamen **Fixwertstern** im Sinn von Lemma S, aber nicht einen gemeinsamen besetzten Schnittpunkt. Daher ist Fables „Kette, kein Stern“ nur richtig, wenn damit die besetzte Inzidenzstruktur gemeint ist. Als Aussage über die geometrischen Flächen selbst wäre es falsch: Alle drei gehen durch `(a_1,0,0)`. Ebenso darf „keine würfellokale Starrheit“ nicht als Widerlegung des geometrischen Sternlemmas gelesen werden. Das Dreibein widerlegt den erhofften **lokalen Zwang zu Gitterverunreinigung** bzw. zu einem gemeinsamen besetzten Schnittpunkt, nicht Lemma Z selbst.

**§2.3 bleibt Skizze:** Die Formulierung, dass die `F″_α` durch Punkte von F Singletons sind, genügt allein nicht, um alle übrigen Punkte in A^c×B^c zu zwingen; dafür sind auch die entsprechenden `F′_β` als Singletons nötig. Unter Teilpermutationsannahmen und fehlenden Geradenwiederholungen ergibt sich in einer so guten Richtung die angegebene Beschränkung der Belegung der Nachbarflächen auf q−m. Der globale Absorptionsschritt wird nicht bewiesen; keine Weiterverfolgung gemäß Abbruchregel.

## 4. Kandidat 𝔓_k (§3.3)

**Urteil: Bilanz und k≥3 bestätigt (letzteres nach kurzer Reparatur); m≤q/2 falsch als unbedingte Beweisbehauptung formuliert, nicht als mathematische Aussage widerlegt.**

### 4.1 Gleichung aus (I)

Unter den genau genannten Reinheitsbedingungen (alle Nichtsingleton-Flächen Teilpermutationen gleicher Größe m≥2, keine mehrfachen Geraden, jede Gitterzelle *global* Typ 2, jeder S-Punkt in genau k Nichtsingleton-Flächen) ist `P₁=nN−nB=nd`: Alle n Geraden durch jeden S-Punkt werden je Orientierung ohne Wiederholung gezählt. Sei H die Zahl der Nichtsingleton-Flächen. Zwei exakte Zählungen liefern `mH=kN` (Punkt-Flächen-Inzidenzen) und `(m−1)H=Jd` (K1). Jede schwere Fläche besitzt `m(m−1)` leere Gitterzellen mit Gewicht 1. Somit

`Σ_F v(F)=Hm(m−1)=k(m−1)(B+d)=Jmd`.

Einsetzen in (I) mit P₁=nd ergibt

`k(m−1)(B+d)=(q−1)B+(q²+q−1)d+n₀`,

und äquivalent `d(Jm−q²−q+1)=(q−1)B+n₀`. Richtig einschließlich Gleichheit in der flachen Schranke genau bei n₀=0. Die Inzidenzgleichung liefert außerdem (nur algebraische Umformung)

`d/B = k(m−1)/(Jm−k(m−1))`,

wobei der Nenner positiv ist, da B>0 und d>0. Die flache Bilanz zeigt d>0 für q≥3. Insbesondere

`k(m−1)=q−1+(q²d+n₀)/(B+d)>q−1`,

also auch Fables schwächere Ungleichung `k(m−1)>q−2`.

### 4.2 Bedingung m≤q/2 — exakte Lücke

Der gedruckte Beweis zählt für eine feste schwere F die höchstens `m(k−1)` weiteren Nichtsingleton-Flächen durch ihre m Punkte. Jede solche Fläche, sofern sie eine Richtung mit F teilt, kann höchstens eine dritte Richtung c „sperren“; Flächen ohne gemeinsame Richtung sperren keine. Nur wenn `m(k−1)<q` folgt aus dieser Zählung, dass wenigstens eine der q dritten Richtungen nicht gesperrt ist. Diese strikte Ungleichung steht **nicht** in der Definition von 𝔓_k und folgt nicht aus 4.1.

Unter genau dieser Zusatzbedingung ist das weitere Argument richtig: In einer nichtgesperrten Richtung sind alle `F′_β` mit β in der y-Projektion von F und alle `F″_α` mit α in der x-Projektion von F Singletons. Die anderen Punkte des Würfels liegen somit im Komplement beider Projektionen. Es gibt mindestens q−1 andere Punkte, weil jede der q−1 parallelen Schichten außerhalb F nichtleer ist. Sie verteilen sich auf q−m Flächen der ersten orthogonalen Orientierung. Wegen m≥2 ist q−1>q−m; mindestens eine davon ist schwer, hat also m Punkte in verschiedenen x-Zeilen. Die verfügbare x-Projektion ist auf q−m Zeilen beschränkt; daher `m≤q−m`. Somit ist bewiesen:

**Wenn `m(k−1)<q` (oder wenn eine solche gute Richtung unabhängig davon existiert), dann `m≤q/2`.**

Die allgemeine Folgerung `m≤q/2` ist so nicht bewiesen. Eine konkrete Gegenprobe zur *arithmetischen Implikation*, nicht zur Existenz echter Arrays: q=3, m=2, k=5, B=27, J=10, d=9, n₀=27. Beide Gleichungen aus 4.1 sowie die Inzidenzzählung und `0≤n₀≤q²B−N` sind erfüllt; jedoch ist `m(k−1)=8≥3` und `m>q/2`. Der Code prüft diese Zahlen exakt mit rationaler Arithmetik. **Das ist ausdrücklich kein 𝔓_k-Zeuge**. Es zeigt nur, weshalb die benötigte Ungleichung nicht ohne weitere Struktur aus den gedruckten Gleichungen entnommen werden kann. Gemäß Abbruchregel keine Suche nach einem globalen Gegenbeispiel oder einer neuen Beweisstrategie für die fehlende allgemeine Aussage.

### 4.3 k≥3 — kurze Reparatur ohne unbedingtes m≤q/2

Aus 4.1 gilt `k(m−1)>q−1` und aus der Teilpermutation `m≤q`. Damit ist k=0 oder 1 ausgeschlossen. Für k=2 gibt es zwei Fälle:

- Ist `m<q`, so gilt die in 4.2 fehlende Bedingung nun automatisch: `m(k−1)=m<q`. Folglich `m≤q/2`, aber dann `k(m−1)≤q−2`, Widerspruch.
- Ist `m=q`, so ist F eine volle Permutationsfläche. In jedem der q zugehörigen Würfel muss wenigstens ein Punkt außerhalb F liegen. Seine Projektion längs der dritten Achse liegt entweder auf einem der q F-Punkte (dann Mehrfachgerade, verboten) oder auf einer leeren Gitterzelle von F (dann globaler Typ mindestens 3, verboten). Diese beiden Fälle erschöpfen das volle q×q-Gitter. Widerspruch.

Also ist k≥3 trotz der Lücke bei der allgemeinen m-Schranke richtig. Diese Reparatur verwendet nur die schon vorhandenen Reinheitsannahmen und das vorhandene gute-Richtung-Argument im Sonderfall k=2.

### 4.4 Konstanten c≥4, c≈2k und die Angabe für m

Mit `c=q²d/B` ergibt die exakte Inzidenzformel aus 4.1

`c = q² k(1−1/m)/(J−k(1−1/m))`.

Für eine Folge im Zielregime `c=O(1)` gilt aus `kN=mH≤2Jd` zunächst k=O(1). Aus `k(m−1)>q−1` folgt dann `m=Ω(q)`, also m→∞. Wegen `J∼q²/2` liefert die Formel tatsächlich `c=(2+o(1))k`. Insbesondere `c≥6−o(1)`, und damit auch das schwächere `c≥4−o(1)`. Für unbeschränkt wachsendes c ist eine konstante asymptotische Untergrenze ohnehin leer; die Äquivalenz c≈2k wird hier ausdrücklich nur im betrachteten beschränkten-c-Regime bestätigt. Der Beweis der Konstanten ist nach der lokalen k≥3-Reparatur nicht mehr von der unbewiesenen allgemeinen m-Schranke abhängig.

Dagegen ist die zusätzliche Angabe `m≈(q+2k+2)/k` ohne Kontrolle von n₀ nicht aus den Gleichungen bewiesen. Es gilt vielmehr exakt

`m=1+[q−1+(q²d+n₀)/(B+d)]/k`.

Im Zielregime gilt `m∼q/k`, wenn zusätzlich `n₀=o(qB)`, nicht allein aus dem bisher Gezeigten. Selbst unter `n₀=0` ergibt die genauere Entwicklung für beschränktes k aus `c=2k+o(1)` den Ausdruck `m=(q+3k−1+o(1))/k` (die führende Größenordnung ist gleich, der behauptete additive Term nicht). Die Aussage zu m sollte auf die exakte Identität bzw. bedingte führende Asymptotik zurückgeführt werden. Die Zahl der Haufen pro Würfel ist für 𝔓_k nicht festgelegt. Die lokale Dreibein-Realisierung beweist daher nicht, dass alle Würfel eines hypothetischen 𝔓_k-Arrays Dreibeine sind oder dass diese lokale Bauweise zu einem solchen Array fortgesetzt werden kann. K1 und (6) sind für ein tatsächlich existierendes 𝔓_k im kleinen-d-Regime verträglich (alle Orientierungen haben d>0 Überschuss, und m=Ω(q)); T′ folgt ohnehin für jedes echte Array. Die Modellrealisierung bleibt offen.

## 5. Abschluss / Abbruchregel

Alle vier Teilfragen in Reihenfolge geprüft. W0/W1, (★), A/A′, das Korollar, die Sternschranken und die Dreibein-Konstruktion tragen. Die universelle m-Schranke für den Kandidaten ist mit dem vorgelegten Argument nicht bewiesen; k≥3 und die Zielregime-Konstante werden durch eine lokale Reparatur gerettet. Die allgemeinen Aussagen zur Ausbreitung der dichten Inseln, zur Vierwürfel-Verträglichkeit und zu Lemma Z werden nicht als bewiesen ausgegeben. Kein neuer Bauversuch und keine Suche über das Dreibein hinaus. Alle geforderten Rechenfälle bestanden im Hauptlauf. Eine kurze vorläufige arithmetische Suche nach einem Zahlenbeispiel (kein Array) wird unten dokumentiert; ein zweiter Versuch derselben Shell-Zeile scheiterte an der Anführungszeichenübergabe und führte keine mathematische Rechnung aus. Die Vorprobe ist nicht für die Beweise notwendig; das feste Beispiel wird im Hauptlauf nochmals geprüft. Der Hauptlauf selbst endete fehlerfrei.

## Abnahmetabelle

| Aussage | Urteil | Begründung | Reparatur / Grenze |
|---|---|---|---|
| W0.1 | bestätigt | Je Orientierung q nichtleere Flächen partitionieren Q. | — |
| W0.2 | bestätigt | Disjunkte Aufteilung der belegten c-Projektionspositionen. | — |
| W0 Lesart | falsch wie formuliert | Kleines Produkt der Defizite erzwingt nicht beide Defizite O(√q). | Produktbedingung samt e_c; stärkeren Term berücksichtigen. |
| W1, s=0 | bestätigt | Volle Schicht und q−1 weitere nichtleere Schichten. | — |
| W1, Bonferroni | bestätigt | Nichtparallele volle Flächen schneiden in genau einem S-Punkt; h₂h₃≤s²/4. | — |
| W1 K2/Kreuz | bestätigt | Direkte Rechenkontrolle aller q=4,…,10. | Kreuz ist Minimalmodell. |
| (★) | bestätigt | Volle F garantiert genau einen Punkt auf F∩G, auch bei sonstigen Mehrfachgeraden in G. | — |
| A, dichte Richtungen ≤D−1 | bestätigt | Jedes orthogonale volle Paar zählt an genau einem Punkt und einer dritten Richtung. | D=0: keine volle F. |
| A, RHS und R_v-Schranke | bestätigt | Ein F≠G teilt höchstens eine Richtung mit G. | — |
| A, flache Bilanz | bestätigt | Abgenommene stärkere Bilanz mit E₁+H′≥0. | Positiver Nenner bei Existenz. |
| A, asymptotische Z-Folge | bestätigt mit Präzisierung | Wertvolle Flächen sind voll bei L/q<ε, ihr Anteil ist ≤4LD/q. | Einheitlich L(1+D)=o(q), D≤q/2. |
| A′, Zählung und Cauchy–Schwarz | bestätigt | D⁰²≥D⁰ und korrekte Inzidenzen liefern exakt Faktor 64. | Leere Familie separat. |
| Korollar A′ | bestätigt | Dichte gibt mindestens q/2 volle Flächen einer Orientierung. | Z-Folge für L²=o(q); endliche Schranke allgemein. |
| Bündel | bestätigt mit Präzisierung | Beide Seiten und R_l/R_v direkt geprüft. | Lokales Muster, kein globales echtes Array. |
| D und globale v̄-Folge | bestätigt mit Präzisierung | Dichte kostet ≥1/3 je kontaminierter Zelle. | Globale Folgerung bei L²=o(q); sonst nicht gezeigt. |
| Lemma S, geometrischer Stern | bestätigt | Graph aller Paare ohne feste Koordinate ist zusammenhängend. | z muss nicht in S liegen. |
| S, h-Schranke und §3.2 | bestätigt | (I), Trägergröße und leichte Gitterkosten. | Schwellenbedeutung von h klarstellen. |
| Dreibein | bestätigt | Alle 16 Fälle und Handbeweis stimmen. | Typ 2 nur im Würfel. |
| Dreibein „kein Stern“ | falsch wie formuliert (geometrisch) | Alle drei Flächen gehen durch (a₁,0,0); Punkt unbesetzt. | Nur besetzte Inzidenz bzw. lokale Gitterverunreinigung gemeint. |
| §2.3 gute Richtung | bestätigt mit Präzisierung (lokal) | Beide orthogonalen Familien müssen Singletons sein. | Globaler Schritt bleibt Skizze. |
| 𝔓_k Gleichungen | bestätigt | K1, Punkt-Flächen-Zählung und (I) sind exakt. | — |
| 𝔓_k, m≤q/2 | falsch wie formuliert (Beweis lückenhaft) | Die benötigte Zusatzannahme m(k−1)<q ist nicht hergeleitet. | Bedingte Aussage; allgemeine offen. |
| 𝔓_k, k≥3 | bestätigt mit Präzisierung | Für k=2,m<q ist Zusatzannahme automatisch, m=q widerspricht Typ 2. | Kurze Reparatur in §4.3. |
| 𝔓_k, c≈2k≥6 und ≥4 | bestätigt mit Präzisierung | Exakte Inzidenzformel, kleines d gibt k=O(1), m=Ω(q). | Im Zielregime c=O(1). |
| 𝔓_k, m≈(q+2k+2)/k | falsch wie formuliert | n₀ ist unbekannt, additiver Term nicht abgeleitet. | Exakte Identität; führende Asymptotik bei n₀=o(qB). |
| Allgemeines Lemma Z | offen | Dichte Inseln und globale Kompatibilität bleiben unbehandelt. | Keine Statusaufwertung. |

## Anhänge — vollständiger Code und unveränderte Rohausgabe

Reproduktion: `python -u preliminary.py > preliminary_raw.txt 2>&1` und `python -u check.py > raw.txt 2>&1`. Beide Dateien benutzen ausschließlich die Standardbibliothek. Die Vorprobe wurde zur Ablage identisch erneut ausgeführt; die gedruckte Zeile stimmt mit der ursprünglichen Konsolenausgabe überein. `raw.txt` ist die Originalausgabe des erfolgreichen Hauptlaufs (stdout und stderr), nicht nachbearbeitet.

SHA-256:

```text
8acd55f85ba2dd857ca5474105e5b271f5af244daa847f6993f390ccf7ff9873  preliminary.py
c7456afbbc2acc1fb34ec360c6b7416a94c622d0574eff58db3475ee0fc69ad4  preliminary_raw.txt
b69e7e4d135592bccaff8278e04ed8eb08588b7df75f7fbca95ec27fac9114ee  check.py
697c46f5fe59eb967334a8bf59009b658b9ea11b90eb290c3c6ff12a8cafcc35  raw.txt
```

### Vorprobe `preliminary.py`

```python
from fractions import Fraction
from math import comb
for q in range(3,101):
 B=q**q; J=comb(q+2,2)
 for m in range(q//2+1,q+1):
  for k in range(2,min(J,10)+1):
   d=Fraction(B*k*(m-1),J*m-k*(m-1)); N=B+d
   n0=k*(m-1)*N-(q-1)*B-(q*q+q-1)*d
   if d.denominator==1 and n0>=0 and n0<=q*q*B-N and (J*d/(m-1)).denominator==1 and m*(k-1)>=q:
    print(q,m,k,d,n0,'c',float(d*q*q/B));break
  else:continue
  break
 else:continue
 break
```

### `preliminary_raw.txt` (unverändert, erneute identische Ausführung)

```text
3 2 5 9 27 c 3.0
```

### Hauptprüfung `check.py`

```python
#!/usr/bin/env python3
"""Independent checks of Fable LEMMA-Z; Python standard library only."""
from itertools import product, combinations
from collections import Counter, defaultdict
from fractions import Fraction
from math import comb
import sys


def faces(S, q, n):
    out = defaultdict(list)
    for p in sorted(S):
        for ij in combinations(range(n), 2):
            out[ij, tuple(p[k] for k in range(n) if k not in ij)].append(p)
    return out


def full(G, ij, q):
    return len(G) == q and all(len({p[i] for p in G}) == q for i in ij)


def cube_check(S, q):
    assert len(S) == len(set(S))
    S = set(S)
    counts = [Counter(p[i] for p in S) for i in range(3)]
    assert all(len(C) == q for C in counts)
    eps = len(S) - q
    lines = [{tuple(p[j] for j in range(3) if j != i) for p in S}
             for i in range(3)]
    def typ(p):
        return sum(tuple(p[j] for j in range(3) if j != i) in lines[i]
                   for i in range(3))
    Gs = faces(S, q, 3)
    h = [sum(full(G, ij, q) for (ij, fixed), G in Gs.items() if c not in ij)
         for c in range(3)]
    w0 = w1 = 0
    lights = []
    celltypes = Counter()
    for (ij, fixed), G in Gs.items():
        i, j = ij
        c = next(k for k in range(3) if k not in ij)
        z = fixed[0]
        a, b = [{p[k] for p in G} for k in ij]
        occupied = {(p[i], p[j]) for p in S}
        cell = set(product(a, b)) - {(p[i], p[j]) for p in G}
        y = len(occupied & cell)
        zc = sum((x in a) != (y0 in b) for x, y0 in occupied)
        ec = len(S) - len(occupied)
        assert y + zc >= eps + q - len(G) - (q-len(a))*(q-len(b)) - ec
        assert eps + q - len(G) >= q-1
        w0 += 1
        for x, y0 in cell:
            p = [0]*3
            p[i], p[j], p[c] = x, y0, z
            assert tuple(p) not in S
            celltypes[typ(tuple(p))] += 1
        if full(G, ij, q):
            s = h[i] + h[j]
            light = sum(len(H)-1 for (kl, f), H in Gs.items()
                        if kl != ij and not full(H, kl, q))
            assert light == 2*eps - (q-1)*s
            assert len(S) >= q*(1+s)-s-h[i]*h[j]
            if s == 0:
                assert light >= 2*(q-1)
            if 1 <= s <= q-1:
                assert 2*light >= 2*s*(q-1)-s*s >= s*(q-1)
            if s <= q-1:
                assert 4*light >= (q-1)*(1+s)
                w1 += 1
            lights.append((s, light))
    for C in counts:
        assert sum(v-1 for v in C.values()) == eps
    return counts, lines, celltypes, lights, w0, w1


def dreibein(q, m):
    A = set(range(1, m+1))
    a = sorted(set(range(q))-A)[:m]
    b = sorted(set(range(q))-A-{0})[:m-1]
    F = {(k,k,0) for k in A}
    Fp = {(x,0,s) for s,x in enumerate(a,1)}
    Fpp = {(a[0],0,1)} | {(a[0],y,m+r) for r,y in enumerate(b,1)}
    xx = sorted(set(range(q))-A-set(a))
    yy = sorted(set(range(q))-A-{0}-set(b))
    zz = list(range(2*m,q))
    assert len(xx)==len(yy)==len(zz)==q-2*m
    return F|Fp|Fpp|set(zip(xx,yy,zz)), (F,Fp,Fpp)


def local_controls():
    print('PART 1 W0/W1: K2, cross, s=0 and asymmetric free block')
    for q in range(4,11):
        K2 = {p for p in product(range(q),repeat=3) if sum(p)%q==0}
        cross = {(x,x,0) for x in range(q)} | {(x,0,x) for x in range(q)}
        single = {(x,x,0) for x in range(q)} | {(0,0,z) for z in range(1,q)}
        for name,T,expected in [('K2',K2,(2*q,0)),('cross',cross,(1,q-1)),
                                  ('one-full',single,(0,2*(q-1)))]:
            C,lines,types,lights,w0,w1 = cube_check(T,q)
            assert lights and set(lights)=={expected}, (q,name,lights)
            print('cube',q,name,'N',len(T),'full',len(lights),'s/light',expected,
                  'types',dict(sorted(types.items())),'W0',w0,'W1',w1)
    q=5
    T={(x,0,0) for x in range(q)} | {(0,y,y) for y in range(1,q)}
    C,lines,types,lights,w0,w1=cube_check(T,q)
    print('asymmetric q=5 F at z=0: a,b=5,1, free block=0, no c-line repeats;',
          'T=',sorted(T))
    assert len(lines[2])==len(T)


def star_coupling(S,q,n,name):
    Gs=faces(S,q,n)
    V={key for key,G in Gs.items() if full(G,key[0],q)}
    pairs=list(combinations(range(n),2))
    for mode,Vp in [('all',V),('alternate',set(sorted(V)[::2]))]:
        left=0
        for ij,fixed in Vp:
            i,j=ij
            p=Gs[ij,fixed][0]
            for c in range(n):
                if c in ij: continue
                for a,b in [(i,j),(j,i)]:
                    kl=tuple(sorted((a,c)))
                    for y in range(q):
                        key=kl,tuple(y if k==b else p[k] for k in range(n) if k not in kl)
                        assert key in Gs  # F full forces one point in each such G
                        if key not in V:
                            left += len(Gs[key])-1
        right=0
        for p in S:
            D=[0]*n
            lam=[0]*n
            for ij in pairs:
                key=ij,tuple(p[k] for k in range(n) if k not in ij)
                if key in Vp:
                    for i in ij: D[i]+=1
                if key not in V:
                    for i in ij: lam[i]+=len(Gs[key])-1
            right+=sum(d*l for d,l in zip(D,lam))
        assert left==right
        print('star identity',name,'q',q,'n',n,'S',len(S),'V',len(V),'mode',mode,
              'Vprime',len(Vp),'left/right',left,right)
        if name=='bundle' and mode=='all':
            assert left==(q+1)*q*(q-1)
            Rv=(q-1)*len(V)
            Rl=sum(len(G)-1 for key,G in Gs.items() if key not in V)
            assert 2*Rl==q*Rv
            print('bundle Rv,Rl',Rv,Rl)


def global_controls():
    for q in (3,4):
        n=q+2
        P={p for p in product(range(q),repeat=n) if sum(p)%q==0}
        T=P-{(0,)*n}
        U=T|{(1,0)+(0,)*(n-2)}
        for name,S in [('parity',P),('parity-minus-origin',T),('parity-minus-plus',U)]:
            Gs=faces(S,q,n)
            assert len(Gs)==comb(n,2)*q**q
            star_coupling(S,q,n,name)
        bundle={(0,)*n}
        for i in range(1,n):
            for x in range(1,q):
                p=[0]*n; p[0]=p[i]=x; bundle.add(tuple(p))
        star_coupling(bundle,q,n,'bundle')


def numeric_checks():
    print('PART 2 A/A-prime constants: exact finite arithmetic, not proof by enumeration')
    for q in range(3,101):
        J=comb(q+2,2)
        for s in range(q):
            lb=2*(q-1) if s==0 else Fraction(s*(2*(q-1)-s),2)
            assert lb>=Fraction(q-1,2)
            assert lb>=Fraction((q-1)*(1+s),4)
        for D in range(q//2+1):
            for L in range(1,q):
                assert Fraction(2*q*L*D,q-D+1)<=4*L*D
        for L in range(1,q):
            coeff=Fraction(64*L*(L-1)*(q+1),q*(q-1))
            assert L+q*coeff==L*(1+Fraction(64*(L-1)*(q+1),q-1))
    q=5; J=comb(q+2,2); B=q**q
    bound=Fraction((q-1)*B,4*J-q*q-q+1)
    print('q5 L=4 D=0: bound',bound,'ceil',-(-bound.numerator//bound.denominator),'actual d=1125')
    print('constants: PASS q=3..100')


def dreibein_checks():
    print('PART 3 all requested Dreibeine')
    cases=0
    for q in range(4,11):
        for m in range(2,q//2+1):
            S,Fs=dreibein(q,m)
            assert len(S)==q+m-1
            C,lines,types,lights,w0,w1=cube_check(S,q)
            assert all(sorted(c.values())==[1]*(q-1)+[m] for c in C)
            assert all(len(l)==len(S) for l in lines)
            assert types=={2:3*m*(m-1)}
            assert not lights
            for i,G in enumerate(Fs):
                assert len(G)==m
                fixed=(2,1,0)[i]
                assert len({p[fixed] for p in G})==1
                assert all(len({p[j] for p in G})==m for j in range(3) if j!=fixed)
                assert {p for p in S if p[fixed]==next(iter(G))[fixed]}==G
            print('DREIBEIN q,m',q,m,'N',len(S),'epsilon',m-1,
                  'line defects',[len(S)-len(l) for l in lines],
                  'cell types',dict(types),'heavy fixed z,y,x',0,0,min(p[0] for p in Fs[2]),
                  'points',sorted(S))
            cases+=1
    print('DREIBEIN cases',cases,'PASS')


def candidate_checks():
    print('PART 4 arithmetic countermodel to missing implication, NOT an array')
    q,m,k=3,2,5
    B=q**q; J=comb(q+2,2)
    d=Fraction(B*k*(m-1),J*m-k*(m-1))
    N=B+d
    n0=k*(m-1)*N-(q-1)*B-(q*q+q-1)*d
    assert d==9 and n0==27 and J*d==k*N*(m-1)/m
    assert d*(J*m-q*q-q+1)==(q-1)*B+n0
    assert 0<=n0<=q*q*B-N and m*(k-1)>=q and 2*m>q
    print('q,m,k,d,n0',q,m,k,d,n0,'m(k-1)',m*(k-1),'c',d*q*q/B)
    print('candidate numerical identities do not imply m(k-1)<q or m<=q/2')


if __name__=='__main__':
    print(sys.version)
    local_controls();global_controls();numeric_checks();dreibein_checks();candidate_checks()
    print('ALL CHECKS PASSED')
```

### `raw.txt` (unveränderte Originalausgabe)

```text
3.13.5 (main, Jul 15 2026, 20:25:40) [GCC 14.2.0]
PART 1 W0/W1: K2, cross, s=0 and asymmetric free block
cube 4 K2 N 16 full 12 s/light (8, 0) types {3: 144} W0 12 W1 0
cube 4 cross N 7 full 2 s/light (1, 3) types {2: 21, 3: 9} W0 12 W1 2
cube 4 one-full N 7 full 1 s/light (0, 6) types {2: 12} W0 12 W1 1
cube 5 K2 N 25 full 15 s/light (10, 0) types {3: 300} W0 15 W1 0
cube 5 cross N 9 full 2 s/light (1, 4) types {2: 36, 3: 12} W0 15 W1 2
cube 5 one-full N 9 full 1 s/light (0, 8) types {2: 20} W0 15 W1 1
cube 6 K2 N 36 full 18 s/light (12, 0) types {3: 540} W0 18 W1 0
cube 6 cross N 11 full 2 s/light (1, 5) types {2: 55, 3: 15} W0 18 W1 2
cube 6 one-full N 11 full 1 s/light (0, 10) types {2: 30} W0 18 W1 1
cube 7 K2 N 49 full 21 s/light (14, 0) types {3: 882} W0 21 W1 0
cube 7 cross N 13 full 2 s/light (1, 6) types {2: 78, 3: 18} W0 21 W1 2
cube 7 one-full N 13 full 1 s/light (0, 12) types {2: 42} W0 21 W1 1
cube 8 K2 N 64 full 24 s/light (16, 0) types {3: 1344} W0 24 W1 0
cube 8 cross N 15 full 2 s/light (1, 7) types {2: 105, 3: 21} W0 24 W1 2
cube 8 one-full N 15 full 1 s/light (0, 14) types {2: 56} W0 24 W1 1
cube 9 K2 N 81 full 27 s/light (18, 0) types {3: 1944} W0 27 W1 0
cube 9 cross N 17 full 2 s/light (1, 8) types {2: 136, 3: 24} W0 27 W1 2
cube 9 one-full N 17 full 1 s/light (0, 16) types {2: 72} W0 27 W1 1
cube 10 K2 N 100 full 30 s/light (20, 0) types {3: 2700} W0 30 W1 0
cube 10 cross N 19 full 2 s/light (1, 9) types {2: 171, 3: 27} W0 30 W1 2
cube 10 one-full N 19 full 1 s/light (0, 18) types {2: 90} W0 30 W1 1
asymmetric q=5 F at z=0: a,b=5,1, free block=0, no c-line repeats; T= [(0, 0, 0), (0, 1, 1), (0, 2, 2), (0, 3, 3), (0, 4, 4), (1, 0, 0), (2, 0, 0), (3, 0, 0), (4, 0, 0)]
star identity parity q 3 n 5 S 81 V 270 mode all Vprime 270 left/right 0 0
star identity parity q 3 n 5 S 81 V 270 mode alternate Vprime 135 left/right 0 0
star identity parity-minus-origin q 3 n 5 S 80 V 260 mode all Vprime 260 left/right 120 120
star identity parity-minus-origin q 3 n 5 S 80 V 260 mode alternate Vprime 130 left/right 60 60
star identity parity-minus-plus q 3 n 5 S 81 V 254 mode all Vprime 254 left/right 360 360
star identity parity-minus-plus q 3 n 5 S 81 V 254 mode alternate Vprime 127 left/right 180 180
star identity bundle q 3 n 5 S 9 V 4 mode all Vprime 4 left/right 24 24
bundle Rv,Rl 8 12
star identity bundle q 3 n 5 S 9 V 4 mode alternate Vprime 2 left/right 12 12
star identity parity q 4 n 6 S 1024 V 3840 mode all Vprime 3840 left/right 0 0
star identity parity q 4 n 6 S 1024 V 3840 mode alternate Vprime 1920 left/right 0 0
star identity parity-minus-origin q 4 n 6 S 1023 V 3825 mode all Vprime 3825 left/right 720 720
star identity parity-minus-origin q 4 n 6 S 1023 V 3825 mode alternate Vprime 1913 left/right 344 344
star identity parity-minus-plus q 4 n 6 S 1024 V 3815 mode all Vprime 3815 left/right 1740 1740
star identity parity-minus-plus q 4 n 6 S 1024 V 3815 mode alternate Vprime 1908 left/right 674 674
star identity bundle q 4 n 6 S 16 V 5 mode all Vprime 5 left/right 60 60
bundle Rv,Rl 15 30
star identity bundle q 4 n 6 S 16 V 5 mode alternate Vprime 3 left/right 36 36
PART 2 A/A-prime constants: exact finite arithmetic, not proof by enumeration
q5 L=4 D=0: bound 2500/11 ceil 228 actual d=1125
constants: PASS q=3..100
PART 3 all requested Dreibeine
DREIBEIN q,m 4 2 N 5 epsilon 1 line defects [0, 0, 0] cell types {2: 6} heavy fixed z,y,x 0 0 0 points [(0, 0, 1), (0, 3, 3), (1, 1, 0), (2, 2, 0), (3, 0, 2)]
DREIBEIN q,m 5 2 N 6 epsilon 1 line defects [0, 0, 0] cell types {2: 6} heavy fixed z,y,x 0 0 0 points [(0, 0, 1), (0, 3, 3), (1, 1, 0), (2, 2, 0), (3, 0, 2), (4, 4, 4)]
DREIBEIN q,m 6 2 N 7 epsilon 1 line defects [0, 0, 0] cell types {2: 6} heavy fixed z,y,x 0 0 0 points [(0, 0, 1), (0, 3, 3), (1, 1, 0), (2, 2, 0), (3, 0, 2), (4, 4, 4), (5, 5, 5)]
DREIBEIN q,m 6 3 N 8 epsilon 2 line defects [0, 0, 0] cell types {2: 18} heavy fixed z,y,x 0 0 0 points [(0, 0, 1), (0, 4, 4), (0, 5, 5), (1, 1, 0), (2, 2, 0), (3, 3, 0), (4, 0, 2), (5, 0, 3)]
DREIBEIN q,m 7 2 N 8 epsilon 1 line defects [0, 0, 0] cell types {2: 6} heavy fixed z,y,x 0 0 0 points [(0, 0, 1), (0, 3, 3), (1, 1, 0), (2, 2, 0), (3, 0, 2), (4, 4, 4), (5, 5, 5), (6, 6, 6)]
DREIBEIN q,m 7 3 N 9 epsilon 2 line defects [0, 0, 0] cell types {2: 18} heavy fixed z,y,x 0 0 0 points [(0, 0, 1), (0, 4, 4), (0, 5, 5), (1, 1, 0), (2, 2, 0), (3, 3, 0), (4, 0, 2), (5, 0, 3), (6, 6, 6)]
DREIBEIN q,m 8 2 N 9 epsilon 1 line defects [0, 0, 0] cell types {2: 6} heavy fixed z,y,x 0 0 0 points [(0, 0, 1), (0, 3, 3), (1, 1, 0), (2, 2, 0), (3, 0, 2), (4, 4, 4), (5, 5, 5), (6, 6, 6), (7, 7, 7)]
DREIBEIN q,m 8 3 N 10 epsilon 2 line defects [0, 0, 0] cell types {2: 18} heavy fixed z,y,x 0 0 0 points [(0, 0, 1), (0, 4, 4), (0, 5, 5), (1, 1, 0), (2, 2, 0), (3, 3, 0), (4, 0, 2), (5, 0, 3), (6, 6, 6), (7, 7, 7)]
DREIBEIN q,m 8 4 N 11 epsilon 3 line defects [0, 0, 0] cell types {2: 36} heavy fixed z,y,x 0 0 0 points [(0, 0, 1), (0, 5, 5), (0, 6, 6), (0, 7, 7), (1, 1, 0), (2, 2, 0), (3, 3, 0), (4, 4, 0), (5, 0, 2), (6, 0, 3), (7, 0, 4)]
DREIBEIN q,m 9 2 N 10 epsilon 1 line defects [0, 0, 0] cell types {2: 6} heavy fixed z,y,x 0 0 0 points [(0, 0, 1), (0, 3, 3), (1, 1, 0), (2, 2, 0), (3, 0, 2), (4, 4, 4), (5, 5, 5), (6, 6, 6), (7, 7, 7), (8, 8, 8)]
DREIBEIN q,m 9 3 N 11 epsilon 2 line defects [0, 0, 0] cell types {2: 18} heavy fixed z,y,x 0 0 0 points [(0, 0, 1), (0, 4, 4), (0, 5, 5), (1, 1, 0), (2, 2, 0), (3, 3, 0), (4, 0, 2), (5, 0, 3), (6, 6, 6), (7, 7, 7), (8, 8, 8)]
DREIBEIN q,m 9 4 N 12 epsilon 3 line defects [0, 0, 0] cell types {2: 36} heavy fixed z,y,x 0 0 0 points [(0, 0, 1), (0, 5, 5), (0, 6, 6), (0, 7, 7), (1, 1, 0), (2, 2, 0), (3, 3, 0), (4, 4, 0), (5, 0, 2), (6, 0, 3), (7, 0, 4), (8, 8, 8)]
DREIBEIN q,m 10 2 N 11 epsilon 1 line defects [0, 0, 0] cell types {2: 6} heavy fixed z,y,x 0 0 0 points [(0, 0, 1), (0, 3, 3), (1, 1, 0), (2, 2, 0), (3, 0, 2), (4, 4, 4), (5, 5, 5), (6, 6, 6), (7, 7, 7), (8, 8, 8), (9, 9, 9)]
DREIBEIN q,m 10 3 N 12 epsilon 2 line defects [0, 0, 0] cell types {2: 18} heavy fixed z,y,x 0 0 0 points [(0, 0, 1), (0, 4, 4), (0, 5, 5), (1, 1, 0), (2, 2, 0), (3, 3, 0), (4, 0, 2), (5, 0, 3), (6, 6, 6), (7, 7, 7), (8, 8, 8), (9, 9, 9)]
DREIBEIN q,m 10 4 N 13 epsilon 3 line defects [0, 0, 0] cell types {2: 36} heavy fixed z,y,x 0 0 0 points [(0, 0, 1), (0, 5, 5), (0, 6, 6), (0, 7, 7), (1, 1, 0), (2, 2, 0), (3, 3, 0), (4, 4, 0), (5, 0, 2), (6, 0, 3), (7, 0, 4), (8, 8, 8), (9, 9, 9)]
DREIBEIN q,m 10 5 N 14 epsilon 4 line defects [0, 0, 0] cell types {2: 60} heavy fixed z,y,x 0 0 0 points [(0, 0, 1), (0, 6, 6), (0, 7, 7), (0, 8, 8), (0, 9, 9), (1, 1, 0), (2, 2, 0), (3, 3, 0), (4, 4, 0), (5, 5, 0), (6, 0, 2), (7, 0, 3), (8, 0, 4), (9, 0, 5)]
DREIBEIN cases 16 PASS
PART 4 arithmetic countermodel to missing implication, NOT an array
q,m,k,d,n0 3 2 5 9 27 m(k-1) 8 c 3
candidate numerical identities do not imply m(k-1)<q or m<=q/2
ALL CHECKS PASSED
```
