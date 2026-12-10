# Gegenlese FAST-VOLL (ChatGPT)

**Gesamturteil:** Die Hauptaussagen W2′, K′, W1′, (★°), (I1′), (I3′) und Korollar Z(a′) tragen unter den stehenden Annahmen (V). Abnahme als **B nach kleinen, ausdrücklich angegebenen Reparaturen** empfohlen. Die Blockkonstruktion zeigt die lokale Bruchstelle; ihre wörtliche Fassung ist aber zu weit. Insbesondere sind bei r=q−1 auch die orthogonalen Flächen fast voll, und „alle Zellen Typ 2“ muss durch „alle leeren Gitterzellen haben im Würfel Typ 2“ ersetzt werden. Die Schwelle 1 ist asymptotisch, nicht exakt endlich. In (I1′) muss zwischen allen orthogonalen Paaren und Paaren mit belegtem Schnitt unterschieden werden. Keine dieser Reparaturen ändert die Hauptkonstanten oder das Resultat für δL≤1/4.

## 0. Lesestand

Repo `Justus42/covering-arrays-theory`, Zweig `main`, fest auf Commit [`88f95306fcd40ee0193c73f9e8561b5ba98afda6`](https://github.com/Justus42/covering-arrays-theory/commit/88f95306fcd40ee0193c73f9e8561b5ba98afda6) fixiert. Gelesen: [Auftrag ChatGPT](https://github.com/Justus42/covering-arrays-theory/blob/88f95306fcd40ee0193c73f9e8561b5ba98afda6/docs/fernziel/AUFTRAG_CHATGPT_GEGENLESE_FAST_VOLL.md), [Prüfgegenstand](https://github.com/Justus42/covering-arrays-theory/blob/88f95306fcd40ee0193c73f9e8561b5ba98afda6/docs/fernziel/claude/R3_TQ_FAST_VOLL_FABLE.md), [Auftrag Fable](https://github.com/Justus42/covering-arrays-theory/blob/88f95306fcd40ee0193c73f9e8561b5ba98afda6/docs/fernziel/AUFTRAG_FABLE_FAST_VOLL.md), [K2-INSELN Fable](https://github.com/Justus42/covering-arrays-theory/blob/88f95306fcd40ee0193c73f9e8561b5ba98afda6/docs/fernziel/claude/R3_TQ_K2_INSELN_FABLE.md), [Gegenlese K2-INSELN](https://github.com/Justus42/covering-arrays-theory/blob/88f95306fcd40ee0193c73f9e8561b5ba98afda6/docs/fernziel/R3_TQ_GEGENLESE_K2_INSELN_CHATGPT.md) (Bezeichnungen und Beweiskette), [THEOREMS §4](https://github.com/Justus42/covering-arrays-theory/blob/88f95306fcd40ee0193c73f9e8561b5ba98afda6/docs/THEOREMS.md#4-t--q-k--q--2-r3r4-methode-m3). Keine Repo-Änderung. Fables §3/SAT nicht geprüft, wie verlangt.

Notation wie dort: n=q+2, B=q^q, J=binom(n,2), |S|=B+d; jede 2-Fläche nichtleer. m_F ist Punktzahl, a_F,b_F die Projektionsgrößen, G_F das Produkt dieser Projektionen. v(F)=Σ_{x∈G_F\S}2/t(x), t(x) zählt belegte Richtungsgeraden im gesamten Array. Fast voll bedeutet min(a,b)≥(1−δ)q und m≤(1+δ)q. Leicht bedeutet m≤L. Unter (V): q≥16, 1≤L≤q/16, 0≤δ≤1/16; die Klassen sind disjunkt. R_l+R_f=Jd. κ_F zählt fast lateinische Richtungen, 𝒱_K={F fast voll:κ_F≤K}. „Wertvoll“ betrifft nur Nichtsingleton-Flächen.

## 1. Teilfrage 1 — W2′, K′, W1′

**Urteil: bestätigt unter (V).** Die lokale Bruchstelle aus §1.5 wird in Teilfrage 3 separat mitgeprüft.

### 1.1 W2′

Schichten F′_β seien fast voll für h₂ verschiedene β. Für jedes α zähle c_α die Zahl dieser Schichten mit mindestens einem Punkt bei α. Dann Σ c_α≥h₂(1−δ)q. In F″_α liegen mindestens c_α verschiedene Punkte, denn die β-Koordinaten unterscheiden sich, unabhängig von γ. Ist c_α>L, muss F″_α fast voll sein. Folglich Σ c_α≤h₃h₂+(q−h₃)L und für h₂>L

`h₃ ≥ q[1−δh₂/(h₂−L)]`.

Bei h₂≥2L ist der Quotient ≤2, also h₃≥(1−2δ)q≥2L. Von h₃ aus auf beide anderen Orientierungen angewandt liefert dieselbe Rechnung die drei fast lateinischen Untergrenzen. Andernfalls gilt h≤2L−1 für alle drei Orientierungen. Bei h₂≥L+1 ist der Quotient ≤L+1; unter δ(L+1)≤1/2 folgt h₃≥q/2≥2L, und es läuft dieselbe Propagation. Damit auch die verschärfte Dichotomie mit h≤L. Die separate Grenzskizze in §1.1 ist kein benutzter Beweis.

In einem fast lateinischen Würfel wähle zu einer vorgegebenen Geradenrichtung c eine Orientierung von 2-Flächen, die c enthält. Mindestens (1−2δ)q disjunkte Schichten sind fast voll; jede enthält mindestens (1−δ)q belegte c-Geraden. Daher mindestens (1−2δ)(1−δ)q²≥(1−3δ)q² solche Geraden, ohne Mehrfachzählung.

### 1.2 K′

Sei Z=|G_F\S|, nicht die Zahl aller unbesetzten Positionen der gesamten geometrischen Ebene. Dies ist die gemeinte Gitterzellenzahl. Jede leere Gitterzelle hat bereits zwei belegte Geraden in den freien Richtungen i,j. Für κ=κ_F sei τ(x) die Zahl der fast lateinischen dritten Richtungen, deren Gerade durch x belegt ist. Diese Richtungen sind paarweise verschieden und verschieden von i,j. Somit t(x)≥2+τ(x). Je Richtung sind höchstens 3δq² Geraden unbelegt, und jede hat genau einen Schnittpunkt mit F. Daher Σ_{x∈G_F\S}τ(x)≥κ(Z−3δq²), auch wenn die rechte Seite negativ ist.

Die Sekante der konvexen Funktion 2/(2+t) zwischen 0 und κ liegt oberhalb der Funktion: `2/(2+τ)≤1−τ/(κ+2)`. Bei κ=0 gilt dies direkt mit τ=0. Summation liefert

`v(F)≤Z−Στ/(κ+2)≤[2Z+3δκq²]/(κ+2)≤2q²/(κ+2)+3δq²`.

Keine δL-Bedingung gebraucht. Alle Konstanten stimmen.

### 1.3 W1′: die drei Abzüge

Sei F die γ=0-Schicht. Eine Gerade von F trägt höchstens m_F−(a_F−1) oder m_F−(b_F−1) Punkte, je nach Richtung: jede andere belegte parallele Gerade trägt mindestens einen Punkt. Beides ≤2δq+1. Das gilt auch bei Doppelungen, nicht nur für Teilpermutationen.

Für gekoppelte leichte F′_β (β∈B_F\H₂) gilt m−1≥|F′_β∩(S\F)|, weil mindestens ein Punkt in F liegt. Summation über disjunkte Schichten und analog über F″_α gibt light°≥N₂+N₃. Die eventuell doppelt gezählten Außenpunkte sind legitim: Sie gehören zu zwei verschiedenen Summanden des leichten Überschusses.

Für eine fast volle F′_β gibt es ≥(1−δ)q verschiedene α. Entferne diejenigen, für die kein Punkt außerhalb F vorhanden ist: höchstens 2δq+1, denn sie müssen von der Schnittgeraden F∩F′_β getragen werden. Entferne weiterhin α∉A_F (höchstens δq) und α∈H₃ (höchstens h₃). Überlappungen der Abzüge schaden einer unteren Schranke nicht. Für jedes verbleibende α wähle einen Außenpunkt. Pro β entstehen ≥(1−4δ)q−1−h₃ verschiedene Punkte in N₃, und verschiedene β können wegen verschiedener β-Koordinaten nicht denselben Punkt liefern. Also

`N₃≥h₂[(1−4δ)q−1−h₃]`, `N₂≥h₃[(1−4δ)q−1−h₂]`.

Addition gibt `light°≥s[(1−4δ)q−1]−2h₂h₃`. Mit 2h₂h₃≤s²/2 und s≤4L−2 in nicht fast lateinischen Würfeln folgt `light°≥s[(1−4δ)q−2L]≥sq/2`, sogar ≥5sq/8 unter (V). Das ist der Fall s≥1, unabhängig von δL.

Für s=0 sind alle q−1 anderen parallelen Schichten nichtleer, also mindestens q−1 Außenpunkte. Ungekoppelte Außenpunkte liegen in A_F^c×B_F^c, insbesondere in höchstens δq leichten F″_α außerhalb A_F, die je höchstens L Punkte tragen. Daher light°≥q−1−δqL. Unter δL≤1/4 ist dies ≥3q/4−1≥q/2. Zusammen mit s≥1 und s/2≥(1+s)/4 ergibt sich W1′ in genau der verwendeten Fassung. Keine nicht belegte Schnittgerade wurde als Kopplung gezählt.

## 2. Teilfrage 2 — (★°), Satz I′ und Korollar

**Urteil: bestätigt, mit Präzisierung der Paarzählung in Schritt 2.**

### 2.1 (★°), M und λ

Eine belegte Gerade ℓ wird geometrisch einmal gezählt, nicht einmal je Punkt. Ein Tripel (F,c,G) auf der linken Seite (G leicht, orthogonal, S∩F∩G nichtleer) entspricht eindeutig (ℓ,F,G) mit ℓ=F∩G. Umgekehrt haben zwei verschiedene Koordinaten-2-Flächen durch ℓ genau diese gemeinsame Richtung; F≠G folgt aus Disjunktheit der Klassen, und c ist die andere Richtung von G. Die Gewichte m_G−1 stimmen. Somit H=Σ_ℓ D_ℓλ_ℓ für jede Teilfamilie. Mehrfachbesatz der Schnittgerade spielt keine Rolle. Unbelegte Schnitte kommen auf keiner Seite vor.

Doppelte Inzidenzzählung liefert `M=ΣD=Σ_F(a_F+b_F)`, denn die belegten Geraden jeder der beiden Richtungen werden durch die jeweils andere Projektion parametrisiert. Also `2(1−δ)qV≤M≤2qV`, und X=ΣD²≥M. Ferner gehen durch eine Gerade genau q+1 Koordinaten-2-Flächen; `λ≤(q+1)(L−1)`. Analog `Σλ=Σ_G(m_G−1)(a_G+b_G)≤2LR_l`. Folglich `Σλ²≤2L(L−1)(q+1)R_l`.

### 2.2 (I1′), alle fünf Schritte

Für 𝒱_K, K ganzzahlig 0≤K≤q/2, definiere V,M,X,H wie Fable.

1. W1′ liefert H≥(q/4)(q−K)V≥(q−K)M/8, da M≤2qV.
2. **Präzisierung:** X−M zählt genau geordnete Paare verschiedener ausgewählter fast voller Flächen mit *belegter* gemeinsamer Geraden. Definiere `s_c^{K,°}(F)` als Zahl solcher G in 𝒱_K orthogonal zu F in Q_c(F). Dann `Σ_{F,c}s_c^{K,°}(F)=X−M` und `s_c^{K,°}(F)≤s_c(F)`. Eine Gleichheit mit der Summe aller orthogonalen fast vollen G wäre im Gegensatz zum voll-permutativen Fall falsch. Fables Formulierung, dass jedes Paar einmal in s gezählt wird, ist als Inklusion richtig und genügt. Die Codekontrolle findet am gestörten Paritätszeugen tatsächlich 420 zusätzliche ungekoppelte geordnete Paare. Von den gekoppelten Paaren stammen höchstens 2qKV aus fast lateinischen Richtungen, da pro F höchstens K solche Richtungen existieren und je Richtung höchstens 2q orthogonale Kandidaten. Aus M≥2(1−δ)qV folgt `2qKV≤KM/(1−δ)≤2KM`; die Richtung der Ungleichung stimmt. Daher H≥(q/4)[X−(1+2K)M]. Negative Klammern sind unproblematisch.
3. Setze A=1+2K. Falls X≥2AM, folgt H≥qX/8. Andernfalls M>X/(2A), und Schritt 1 liefert H≥qM/16>qX/(32A). Insgesamt H≥qX/(32A). X=0 trivial.
4. Cauchy–Schwarz und 2.1: H≤√X√(Σλ²)≤√[2XL(L−1)(q+1)R_l].
5. Für X>0 quadrieren und durch X teilen: `X≤2048A²L(L−1)(q+1)R_l/q²`. Ferner `R(𝒱_K)≤(1+δ)qV≤[(1+δ)/(2(1−δ))]X≤(17/30)X`. Somit Koeffizient `2048·17/30=17408/15≈1160,533<1200`. Exakt die gewünschte Schranke (I1′) mit a′=1200L(L−1)(q+1)/q². Bei X=0 ist V=0. Auch R_l=0 und L=1 sind eingeschlossen. Die 1200 sind korrekt.

### 2.3 (I3′)

Unter (V) gilt m_F−1≥(1−δ)q−1≥7q/8. K′ liefert `v(F)/(m_F−1)≤(16/7)q/(κ_F+2)+(24/7)δq≤w_κ+4δq`, w_k=(16/7)q/(k+2). Für r_k=Σ_{κ_F=k}(m_F−1) und C_k=Σ_{j≤k}r_j gilt durch Teleskopieren und Monotonie von w

`Σ r_k w_k ≤ Σ_{k=0}^K C_k(w_k−w_{k+1}) + w_{K+1}R_f`.

Mit C_k≤a′(1+2k)²R_l und `(1+2k)²<4(k+2)(k+3)` ist der erste Term ≤(64/7)qa′(K+1)R_l≤10qa′(K+1)R_l. Der Rest ≤3qR_f/(K+3). Der additive Fehler 4δq wird einmal mit R_f multipliziert. Für leichte F gilt v≤a_Fb_F−m_F≤m_F(m_F−1)≤L(m_F−1). K3′ aus dem Register liefert Σv≥(q−1)B−(q+1)d, da n₀ und P₁ nichtnegativ sind. Also

`(q−1)B ≤ (q+1)d + [L+10qa′(K+1)]R_l + [3q/(K+3)+4δq]R_f`.

R_l,R_f≤Jd beweisen genau (I3′). Insbesondere d>0, sodass η einen positiven Nenner hat. Kein Vorzeichen- oder Randtermfehler.

### 2.4 η_ε und Ordnung

Für 0<ε≤1, δ≤ε/8, L<εq, K=ceil(4/ε)≤q/2 sind leichte Nichtsingleton-Flächen nicht wertvoll. Bei κ_F>K liefert K′ strikt

`v(F)< (ε/2+3ε/8)q² = (7ε/8)q² ≤ εq(m_F−1)`.

Also sind wertvolle Flächen in 𝒱_K. Mit R_l≤Jd und 1+2K≤3+8/ε folgt `η_ε≤a′(3+8/ε)²=O(L²/(ε²q))`, uniform über die Klasse, unabhängig von d. Für ε>1 ist v≤q(m−1) ohnehin ausreichend. Für ε fest und L²=o(q) sind die Voraussetzungen L<εq und K≤q/2 schließlich erfüllt. Für alle festen ε gleichzeitig im asymptotischen Sinn ist δ=o(1) hinreichend; bei festem positivem δ ist die hier bewiesene η-Aussage auf ε≥8δ beschränkt.

Ordnung: Unter L²=o(q) setze h=K+1=ceil(√q/(64L)), dann h→∞, h=(1+o(1))√q/(64L) und K zulässig. Direkt

`10qa′h = 12000 L(L−1)(q+1)h/q ≤ (187,5+o(1))L√q`,

`3q/(h+2) ≤ (192+o(1))L√q`.

Zusammen mit L=o(L√q) und (q+1)/J=o(L√q) ist der Nenner in (I3′) höchstens `J[(380+o(1))L√q+4δq]`. Tatsächlich ist die obere Konstante 379,5 ausreichend; keine Optimierung nötig. Wegen J∼q²/2 und B=q^q folgt

`d ≥ (1−o(1))·q^{q−2}/(190 L/√q+2δ)`.

Die kleine o-Aussage ist entlang L²=o(q) zu verstehen; der positive Nenner enthält mindestens 190L/√q, sodass das Absorbieren der Fehler relativ zulässig ist. Bei δ=o(1) ist d=ω(q^{q−2}) in dieser Klasse. Bei festem δ>0 und δL≤1/4 ist L beschränkt und d≥(1/(2δ)−o(1))q^{q−2}; unter (V) ist der führende Faktor ≥8. Das ist keine ω-Aussage. Das allgemeine Lemma Z (ohne Flächenklassifikation) folgt daraus nicht.

## 3. Teilfrage 3 — freier Block und eigener Code

**Urteil: Konstruktion lokal richtig unter den beabsichtigten Annahmen, aber Satz §1.5 wörtlich falsch an Randparametern und bei „allen Zellen“. Korrigiert; Rechentests durchgeführt.**

### 3.1 Handprüfung und kurze Reparatur der Bruchstelle

In T={(k,k,0):r≤k≤q−1}∪{(γ mod r,γ mod r,γ):1≤γ≤q−1} ist jede γ-Schicht nichtleer. Jede α-/β-Schicht mit Index ≥r hat genau einen Punkt, mit Index <r hat sie zwischen floor((q−1)/r) und ceil((q−1)/r) Punkten. Alle sind nichtleer. F hat a=b=m=q−r, ist also δ-fast voll für δ=r/q. Die äußeren Punkte haben beide ersten Koordinaten <r. Alle gekoppelten orthogonalen Flächen sind Singletons; light°=0. In beiden orthogonalen Orientierungen liegt der gesamte Überschuss q−r−1 auf Schichten mit Index <r.

Drei nötige Präzisierungen:

* **Parameter:** Der wörtliche Bereich 1≤r≤q−1, L≥ceil(q/r) erlaubt r=q−1. Dann ist die Mindestprojektion q−r=1; alle orthogonalen Schichten sind fast voll (s=2q), nicht s=0. Kleinstes Beispiel q=2,r=1,L=2. Für r≤q−2 ist jede orthogonale Schicht wegen einer Projektionsgröße 1 nicht fast voll, also s=0. Um auch die eindeutige Klassifikation sicherzustellen, ergänze L<q−r. Unter (V) sind diese Einschränkungen automatisch erfüllt. Außerhalb (V) wird die Konstruktion nur als lokale Menge geprüft, nicht als Anwendung des Hauptsatzes.
* **Typ:** Für jede *leere Gitterzelle* (x,y,0) mit x,y≥r und x≠y sind die zwei Richtungsgeraden in F belegt, die γ-Gerade dagegen nicht. Damit Würfeltyp genau 2. Besetzte Zellen haben Würfeltyp 3; geometrische Positionen außerhalb des Gitters müssen nicht Typ 2 haben. Die korrigierte Fassung ist die für v relevante. Aus einem lokalen Würfel folgt kein globaler Typ 2 in n Dimensionen.
* **Schwelle:** Es genügt bereits L≥ceil((q−1)/r), weil nur q−1 äußere Punkte verteilt werden. Daher ist „Schwelle δL=1 scharf“ nur asymptotisch korrekt, nicht exakt endlich. Beispiel q=257,r=16,L=16: (V) gilt, δL=256/257<1, aber light°=0 und s=0; jede ungekoppelte Schicht enthält 16 Punkte. In der s=0-Schranke ist der exakte positive Bereich δL<1−1/q. Die Hauptbedingung δL≤1/4 ist davon weit entfernt und unverändert gültig. Für δL≥1 innerhalb (V) etwa q=256,r=16,L=16, oder q ein beliebiges durch 16 teilbares q≥256, r=q/16,L=16. Auch L²=o(q) ist entlang dieser Folge möglich. Dies zeigt, dass die Bruchstelle nicht nur auf den kleinen, außerhalb (V) liegenden Beispielen beruht. Die Aussage ist lokal, keine globale Arrayexistenzbehauptung.

Die Zusatzskizze ohne doppelt belegte Geraden ist nicht nötig: Für γ in 1..q−1 sind die Paare (γ mod r,(γ+floor(γ/r)) mod r) verschieden, falls q−1≤r² und γ<r², bzw. q=r² im angegebenen Bereich; die γ-Koordinate trennt ohnehin die übrigen Linien. Nicht als neue Forschungsrichtung verfolgt.

Rückfall ohne δL-Bedingung: Für s=0 ist der gesamte orthogonale leichte Überschuss 2(|T|−q)≥2(m_F−1), denn alle q−1 anderen parallelen Schichten tragen mindestens einen Punkt; für s≥1 liefert W1′ ≥q/2. Eine leichte G liegt in q Würfeln; im nicht fast lateinischen Würfel können höchstens 4L−2 fast volle F der zwei anderen Orientierungen ihren Überschuss zählen. Somit `(q−K)V q/2≤4LqR_l`, also V≤16LR_l/q für K≤q/2. Mit R(𝒱_K)≤(1+δ)qV folgt ≤17LR_l. Der behauptete Faktorverlust ist korrekt; daraus folgt keine allgemeine Widerlegung eines stärkeren globalen Satzes.

### 3.2 Testdesign

Ein unabhängiges Python-Programm (Standardbibliothek) erzeugt und zählt die Mengen direkt. Die Hauptausführung: `python -u check_fast_voll.py > raw_fast_voll.txt 2>&1`. Alle rationalen Ungleichungen werden ganzzahlig oder mit Fraction geprüft. Code und Originalausgabe stehen im Anhang und liegen zusätzlich separat bei.

* Freier Block: alle ganzen q=2..16, r=1..q−1, L≥ceil(q/r). L bis q² explizit geprüft; größere L ändern keinen Leicht-Prädikatswert, da jede geometrische 2-Fläche höchstens q² Punkte besitzt. Das umfasst auch die überlappenden Klassen außerhalb (V); getrennt ausgewiesen werden L<q−r und der Randfall r=q−1. Der Test zählt alle Schichten, beide Projektionen, tatsächlich belegte Geraden, s und light°. Er prüft für alle leeren Gitterzellen den Typ. **Kein** Paar im verlangten kleinen Bereich erfüllt zugleich (V) und δL≥1: Aus δ≤1/16 folgt L≥16, aus L≤q/16 dann q≥256. Das ist eine Einschränkung der vorgeschlagenen Testgröße, kein Fehlschlag des Satzes.
* Gestörte Parität: q=5,n=7, S={x:Σx_i≡0 mod 5} ohne (0,0,0,0,0,0,0) und (1,1,1,2,0,0,0). Abstand 4, daher verliert jede 2-Fläche höchstens einen Punkt. Alle Flächen haben m=a=b∈{4,5}. Echte Menge in Klasse (a′)(L=1,δ=1/5), δL=1/5≤1/4. **Nicht** unter (V): q=5<16, L>q/16, δ>1/16. Für q=5 oder 7 ist ein nichttrivialer Ein-Punkt-Defekt innerhalb δ≤1/16 unmöglich. Deshalb Tests der numerischen Formeln, keine Behauptung, die Satzvoraussetzungen seien erfüllt.
* Zusatzkontrolle gegen Vakuosität, aus der K2-INSELN-Lesebasis: q=5, L=2, δ=0, gemischte Zwei-Geraden-Menge aus der früheren Gegenlese. Spalten (a,b,1) mit (a,b)=(0,0),(1,0),(2,0),(0,1),(1,1),(2,2),(3,3); S={x:Σx=0 und (Σa_ix_i=0 oder Σb_ix_i=0)} modulo 5. Auch hier (V) nicht erfüllt. Sie liefert aber nichtleere 𝒱_K, positive λ/H und nicht fast lateinische Richtungen. Keine neue Bausuche, nur numerische Positivkontrolle der verlangten Identität.

Globale Prüfung: Rekonstruktion sämtlicher Flächen (je Orientierung B), direkte Schichtprofile sämtlicher 3-Würfel und Anzahl belegter Geraden je Richtung in fast lateinischen Würfeln, globale Typen und v(F), W1′ auf den nicht fast lateinischen Richtungen, K′, K3′. (★°) links durch die orthogonalen Flächen in Würfeln mit belegtem Schnitt, rechts durch unabhängig akkumulierte Gewichte an belegten Geraden. M, X, geordnete gekoppelte Paare, tatsächlicher lateinischer Abzug, beide unteren H-Schranken, Cauchy–Schwarz und (I1′)/(I3′) für alle 0≤K≤floor(q/2). Die Gesamt- und Alternierfamilie sind zusätzliche Identitätskontrollen; der kleine K-Bereich beim Paritätszeugen allein ist leer. Ein Lauf, keine SAT-Rechnung.

### 3.3 Ergebnisse

Block: 16.686 explizite (q,r,L)-Tests, davon 275 mit disjunkten Klassen L<q−r, alle mit s=0. 1.480 Fälle mit r=q−1 haben s=2q, genau die oben bewiesene Ausnahme. Alle Lochfreiheits-, Klassenzugehörigkeits-, Kopplungs-, Überschuss- und Leergittertypkontrollen bestanden. Keine Instanz unter (V).

| Globale Menge | N | d | fast voll | leicht | R_l | κ-Histogramm |
|---|---:|---:|---:|---:|---:|---|
| Parität minus zwei | 15.623 | 12.498 | 65.625 | 0 | 0 | κ=5: 65.625 |
| Zwei Geraden | 5.625 | 2.500 | 4.375 | 61.250 | 35.000 | κ=0: 2.500; κ=1: 1.875 |

Jeweils 21.875 Würfel geprüft. Parität minus zwei: 42 Flächen mit vier, 65.583 mit fünf Punkten. Alle Würfel fast lateinisch. (★°) H=0 für Gesamt- und Alternierfamilie, M=656.166 und X=3.936.996 für Gesamtfamilie. 420 ungekoppelte geordnete orthogonale Paare (nicht in X−M): numerischer Beleg für die notwendige Präzisierung in (I1′), Schritt 2. Alle 𝒱_K leer; (I1′) insoweit vakuos. K′ und K3′ bestanden; Σv=374.944.

Bei der gemischten Kontrolle: 20.000 nicht fast lateinische (F,c), je 10.000 mit s=0 bzw. s=1. K′ und W1′ bestanden; Σv=97.500, (★°) links=rechts=120.000 (Gesamtfamilie) bzw. 60.016 (Alternierfamilie).

| K | V | H | M | X | tatsächlicher lateinischer Paarabzug | R(𝒱_K) |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 2.500 | 75.000 | 25.000 | 27.500 | 0 | 10.000 |
| 1 | 4.375 | 120.000 | 43.750 | 72.500 | 18.750 | 17.500 |
| 2 | 4.375 | 120.000 | 43.750 | 72.500 | 18.750 | 17.500 |

Alle Assertions bestanden, die gezielt erfasste s=0-Ausnahme wird ausdrücklich als solche gemeldet. Die Ergebnisse testen die algebraische und kombinatorische Implementierung, nicht die asymptotische Schärfe und nicht die Hauptsätze unter ihren vollen Voraussetzungen. Der Handbeweis ist der Beleg für (V).

## 4. Abnahmetabelle und Abbruchregel

| Prüfpunkt | Urteil | Grund / Reparatur |
|---|---|---|
| W2′, beide Schwellen | bestätigt | Projektionen, verschiedene β, Propagation |
| K′ | bestätigt | Z zählt leere Gitterzellen; Sekante; κ=0 eingeschlossen |
| W1′ s≥1 | bestätigt | alle drei Abzüge, unterschiedliche β, s≤4L−2 |
| W1′ s=0 | bestätigt | ungekoppelte Kapazität δqL |
| (★°), M und λ | bestätigt | Bijektion über geometrische belegte Geraden |
| I1′ Schritte 1–3 | bestätigt mit Präzisierung | Paarzählung nur belegter Schnitt; 2qKV≤2KM korrekt |
| I1′ Schritte 4–5 | bestätigt | 17408/15<1200, X=0 separat |
| I3′ | bestätigt | Abel, 4δq, K3′ |
| η_ε | bestätigt | endliche Voraussetzungen; bei fester δ nur ε≥8δ bewiesen |
| d | bestätigt | Nennerkonstante 190, δ=o(1) für ω |
| Freier Block: r=q−1 | wörtlich widerlegt, repariert | s=2q; r≤q−2, zur disjunkten Klasse L<q−r; unter (V) automatisch |
| Freier Block: alle Zellen Typ 2 | wörtlich widerlegt, repariert | nur leere Gitterzellen, nur Würfeltyp |
| Schwelle 1 | asymptotisch bestätigt, endlich präzisiert | bereits δL=1−1/q möglich, q=257,r=L=16 |
| Rückfall 17L R_l | bestätigt | Zählung ohne belegten Schnitt |
| Code q≤16, gestörte Parität, Positivkontrolle | ausgeführt | PASS außer expliziter Satzrand-Ausnahme; kleine Tests außerhalb (V) |
| Korollar Z(a′) | **B empfohlen nach Korrekturen** | kein tragender Fehler, nur genannter Geltungsbereich |
| Allgemeines Lemma Z, globaler freier Block, SAT §3 | offen / nicht beauftragt | keine Statusaufwertung |

Ein Durchgang in der verlangten Reihenfolge abgeschlossen. Keine weitere Suche, keine SAT-Ausweitung, keine Änderung des Repos. Die lokalen Reparaturen genügen; das allgemeine Lemma Z bleibt offen.

## Anhang — vollständiger Code und unveränderte Rohausgabe

SHA-256 (Dateien separat beigefügt):

```text
f5e1cc3e4ce8eb1a4018f2819f1ddabbb8f4bb1cfde16cf7a2f1d1def4214fc6  check_fast_voll.py
c1bd0d87a449c7cff7575dcb6eb4de37666b1bb5f0f1654f31acd1c5ba65ef23  raw_fast_voll.txt
```

### check_fast_voll.py

```python
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, lcm
import sys

# Independent local enumeration; fast status by the definition, not by size alone.
def block_tests():
    ncases = nbad = nsep = nV = 0
    bad_profiles = Counter()
    for q in range(2, 17):
        rows = Counter()
        for r in range(1, q):
            S = {(k,k,0) for k in range(r,q)} | {(g%r,g%r,g) for g in range(1,q)}
            fs = {(c,a): [p for p in S if p[c]==a] for c in range(3) for a in range(q)}
            def info(c,a):
                ps=fs[c,a]; i,j=[i for i in range(3) if i!=c]
                return len(ps),len({p[i] for p in ps}),len({p[j] for p in ps})
            data={f:info(*f) for f in fs}
            assert all(m>0 for m,a,b in data.values())
            fast={f for f,(m,a,b) in data.items() if min(a,b)>=q-r and m<=q+r}
            assert (2,0) in fast
            F=set(fs[2,0]); A={p[0] for p in F}; B={p[1] for p in F}
            s=sum(c!=2 for c,a in fast)
            line_sets=[{p[:i]+p[i+1:] for p in S} for i in range(3)]
            for x,y in product(A,B):
                p=(x,y,0)
                if p not in S:
                    assert sum(p[:i]+p[i+1:] in line_sets[i] for i in range(3))==2
            # Every coupled orthogonal plane is a singleton, independently of labels.
            coupled=[f for f in fs if f[0]!=2 and F.intersection(fs[f])]
            assert all(data[f][0]==1 for f in coupled)
            lo=(q+r-1)//r
            # L beyond q^2 cannot change any light predicate, and is covered by the endpoint.
            for L in range(lo,q*q+1):
                ncases+=1; rows['cases']+=1
                light={f for f,(m,a,b) in data.items() if m<=L}
                assert light|fast==set(fs)
                assert sum(data[f][0]-1 for f in coupled if f in light)==0
                for c in range(2):
                    assert sum(data[c,a][0]-1 for a in range(q))==q-r-1
                    assert sum(data[c,a][0]-1 for a in range(r,q))==0
                if s!=0:
                    nbad+=1;rows['s_nonzero']+=1;bad_profiles[q,r,s]+=1
                if L<q-r:
                    nsep+=1;rows['separated']+=1
                    assert s==0 and not (fast&light)
                if q>=16 and 16*L<=q and 16*r<=q:
                    nV+=1
            assert s==(2*q if r==q-1 else 0)
        print('BLOCK',q,dict(rows))
    print('BLOCK TOTAL cases=',ncases,'s_nonzero=',nbad,'separated=',nsep,'under_V=',nV)
    print('BLOCK s_nonzero profiles (q,r,s): number of L=',sorted(bad_profiles.items()))
    print('BLOCK: all covering, coupling, excess and empty-grid-type checks PASS; s=0 fails exactly at r=q-1')


def global_tests(name, mixed=False):
    q=5;n=q+2;B=q**q;J=comb(n,2);W=[q**i for i in range(n)]; A=range(q)
    pairs=list(combinations(range(n),2)); triples=list(combinations(range(n),3))
    digits=[tuple(p//w%q for w in W) for p in range(q**n)]
    cols=[(0,0),(1,0),(2,0),(0,1),(1,1),(2,2),(3,3)]
    removed=[]
    if mixed:
        S={p for p,x in enumerate(digits) if sum(x)%q==0 and (sum(x[i]*cols[i][0] for i in range(n))%q==0 or sum(x[i]*cols[i][1] for i in range(n))%q==0)}
        delta=Q(0); L=2
    else:
        S={p for p,x in enumerate(digits) if sum(x)%q==0}
        removed=[0,sum(a*w for a,w in zip((1,1,1,2,0,0,0),W))]
        assert all(p in S for p in removed)
        assert sum(a!=b for a,b in zip(digits[removed[0]],digits[removed[1]]))>=3
        S.difference_update(removed);delta=Q(1,q);L=1
    faces={ij:defaultdict(list) for ij in pairs}; lines=set()
    for p in S:
        x=digits[p]; bases=[p-x[i]*W[i] for i in range(n)]
        lines.update((i,bases[i]) for i in range(n))
        for i,j in pairs: faces[i,j][bases[i]-x[j]*W[j]].append(p)
    data={};fast=set();light=set(); lam=Counter(); face_lines={}
    for (i,j),fs in faces.items():
        assert len(fs)==B
        for b,ps in fs.items():
            F=(i,j,b);xs={digits[p][i] for p in ps};ys={digits[p][j] for p in ps};m=len(ps)
            data[F]=(m,xs,ys)
            ls={(i,b+y*W[j]) for y in ys}|{(j,b+x*W[i]) for x in xs}
            assert ls<=lines;face_lines[F]=ls
            if min(len(xs),len(ys)) >= (1-delta)*q and m <= (1+delta)*q: fast.add(F)
            if m<=L:
                light.add(F)
                if m>1: lam.update({ell:m-1 for ell in ls})
            if not mixed: assert m in (q-1,q) and len(xs)==len(ys)==m
    assert fast|light==set(data) and not fast&light
    Rl=sum(data[F][0]-1 for F in light); Rf=sum(data[F][0]-1 for F in fast);d=len(S)-B
    assert Rl+Rf==J*d
    print('GLOBAL',name,'q=',q,'delta=',delta,'L=',L,'V_hypotheses=',q>=16 and 16*L<=q and delta<=Q(1,16),'deltaL=',delta*L)
    print(' removed=',[digits[p] for p in removed],'N=',len(S),'d=',d,'fast=',len(fast),'light=',len(light),'sizes=',sorted(Counter(m for m,x,y in data.values()).items()),'Rl=',Rl,'Rf=',Rf)
    cubes={}; profiles=Counter()
    for i,j,k in triples:
        for b in faces[i,j]:
            if digits[b][k]:continue
            groups=[[(u,v,b+a*W[c]) for a in A] for u,v,c in ((i,j,k),(i,k,j),(j,k,i))]
            h=tuple(sum(F in fast for F in group) for group in groups)
            lat=all(z>=(1-2*delta)*q for z in h)
            assert lat or max(h)<=2*L-1
            if delta*(L+1)<=Q(1,2):assert lat or max(h)<=L
            if lat:
                for c,u,v in ((i,j,k),(j,i,k),(k,i,j)):
                    occ=sum((c,b+x*W[u]+y*W[v]) in lines for x,y in product(A,repeat=2))
                    assert occ>=(1-3*delta)*q*q
            cubes[(i,j,k),b]=lat;profiles[tuple(sorted(h))]+=1
    print(' W2 profiles=',sorted(profiles.items()),'cubes=',len(cubes),'PASS')
    scale=lcm(*range(1,n+1)); typ=[sum((i,p-x[i]*W[i]) in lines for i in range(n)) for p,x in enumerate(digits)]
    kap={}; local={}; w1=Counter(); totalv=0
    for F,(m,xs,ys) in data.items():
        i,j,b=F
        v=Q(sum(2*scale//typ[p] for x,y in product(xs,ys) if (p:=b+x*W[i]+y*W[j]) not in S),scale)
        totalv+=v
        if F not in fast:
            assert v<=L*(m-1);continue
        rec=[]
        for c in range(n):
            if c in (i,j):continue
            cb=b-digits[b][c]*W[c];lat=cubes[tuple(sorted((i,j,c))),cb]
            orth=[(min(i,c),max(i,c),cb+a*W[j]) for a in A]+[(min(j,c),max(j,c),cb+a*W[i]) for a in A]
            H=[G for G in orth if G in fast];s=len(H)
            lc=sum(data[G][0]-1 for G in orth if G in light and face_lines[F]&face_lines[G])
            linked=[G for G in H if face_lines[F]&face_lines[G]]
            if not lat:
                w1[s]+=1
                if s: assert 2*lc>=s*q
                else: assert lc>=q-1-delta*q*L
                assert 4*lc>=q*(1+s)
            rec.append((lat,lc,linked,H))
        k=sum(z[0] for z in rec);kap[F]=k;local[F]=rec
        assert v<=Q(2*q*q,k+2)+3*delta*q*q
    print(' Kprime kappa=',sorted(Counter(kap.values()).items()),'W1 nonlatin counts=',sorted(w1.items()),'PASS')
    assert totalv==(q-1)*B-(q+1)*d+typ.count(0)+q*(len(lines)-n*B)
    print(' K3prime sum_v=',totalv,'PASS')
    lamsq=sum(x*x for x in lam.values());assert sum(lam.values())<=2*L*Rl; assert max(lam.values(),default=0)<=(q+1)*(L-1)
    a=Q(1200*L*(L-1)*(q+1),q*q)
    def star(sel):
        D=Counter(ell for F in sel for ell in face_lines[F]); M=sum(D.values());X=sum(x*x for x in D.values())
        H=sum(lc for F in sel for lat,lc,linked,orth in local[F]);right=sum(x*lam[ell] for ell,x in D.items())
        pairs_linked=sum(sum(G in sel for G in linked) for F in sel for lat,lc,linked,orth in local[F])
        pairs_all=sum(sum(G in sel for G in orth) for F in sel for lat,lc,linked,orth in local[F])
        late=sum(sum(G in sel for G in linked) for F in sel for lat,lc,linked,orth in local[F] if lat)
        assert H==right and pairs_linked==X-M and pairs_all>=pairs_linked
        assert M==sum(len(data[F][1])+len(data[F][2]) for F in sel) and 2*(1-delta)*q*len(sel)<=M<=2*q*len(sel) and M<=X
        assert H*H<=X*lamsq
        return H,M,X,late,pairs_all-pairs_linked
    for label,sel in [('all',fast),('alternate',set(sorted(fast)[::2]))]:
        print(' STAR',label,'V=',len(sel),'H,M,X,late,uncoupled=',star(sel))
    for K in range(q//2+1):
        sel={F for F in fast if kap[F]<=K};H,M,X,late,unc=star(sel); V=len(sel)
        assert late<=2*q*K*V<=2*K*M
        assert 4*H>=q*(q-K)*V and 4*H>=q*(X-(1+2*K)*M)
        assert 32*(1+2*K)*H>=q*X
        assert q*q*X<=1024*(1+2*K)**2*lamsq
        R=sum(data[F][0]-1 for F in sel)
        assert R<=a*(1+2*K)**2*Rl
        rhs=d*(q+1+J*(L+10*q*a*(K+1)+Q(3*q,K+3)+4*delta*q))
        assert (q-1)*B<=rhs
        print(' I1prime/I3prime K=',K,'V=',V,'H,M,X,late,uncoupled=',(H,M,X,late,unc),'R=',R,'PASS')
    print(' GLOBAL PASS')

print(sys.version)
block_tests()
global_tests('parity-minus-two')
global_tests('mixed-two-lines',mixed=True)
print('ALL ASSERTIONS PASSED (the deliberately checked s=0 exception is reported above)')
```

### raw_fast_voll.txt

```text
3.13.5 (main, Jul 15 2026, 20:25:40) [GCC 14.2.0]
BLOCK 2 {'cases': 3, 's_nonzero': 3}
BLOCK 3 {'cases': 15, 's_nonzero': 8}
BLOCK 4 {'cases': 43, 's_nonzero': 15}
BLOCK 5 {'cases': 92, 's_nonzero': 24}
BLOCK 6 {'cases': 170, 'separated': 2, 's_nonzero': 35}
BLOCK 7 {'cases': 280, 'separated': 3, 's_nonzero': 48}
BLOCK 8 {'cases': 432, 'separated': 7, 's_nonzero': 63}
BLOCK 9 {'cases': 628, 'separated': 10, 's_nonzero': 80}
BLOCK 10 {'cases': 877, 'separated': 15, 's_nonzero': 99}
BLOCK 11 {'cases': 1183, 'separated': 20, 's_nonzero': 120}
BLOCK 12 {'cases': 1555, 'separated': 28, 's_nonzero': 143}
BLOCK 13 {'cases': 1993, 'separated': 33, 's_nonzero': 168}
BLOCK 14 {'cases': 2511, 'separated': 43, 's_nonzero': 195}
BLOCK 15 {'cases': 3109, 'separated': 52, 's_nonzero': 224}
BLOCK 16 {'cases': 3795, 'separated': 62, 's_nonzero': 255}
BLOCK TOTAL cases= 16686 s_nonzero= 1480 separated= 275 under_V= 0
BLOCK s_nonzero profiles (q,r,s): number of L= [((2, 1, 4), 3), ((3, 2, 6), 8), ((4, 3, 8), 15), ((5, 4, 10), 24), ((6, 5, 12), 35), ((7, 6, 14), 48), ((8, 7, 16), 63), ((9, 8, 18), 80), ((10, 9, 20), 99), ((11, 10, 22), 120), ((12, 11, 24), 143), ((13, 12, 26), 168), ((14, 13, 28), 195), ((15, 14, 30), 224), ((16, 15, 32), 255)]
BLOCK: all covering, coupling, excess and empty-grid-type checks PASS; s=0 fails exactly at r=q-1
GLOBAL parity-minus-two q= 5 delta= 1/5 L= 1 V_hypotheses= False deltaL= 1/5
 removed= [(0, 0, 0, 0, 0, 0, 0), (1, 1, 1, 2, 0, 0, 0)] N= 15623 d= 12498 fast= 65625 light= 0 sizes= [(4, 42), (5, 65583)] Rl= 0 Rf= 262458
 W2 profiles= [((5, 5, 5), 21875)] cubes= 21875 PASS
 Kprime kappa= [(5, 65625)] W1 nonlatin counts= [] PASS
 K3prime sum_v= 374944 PASS
 STAR all V= 65625 H,M,X,late,uncoupled= (0, 656166, 3936996, 3280830, 420)
 STAR alternate V= 32813 H,M,X,late,uncoupled= (0, 328088, 1143644, 815556, 94)
 I1prime/I3prime K= 0 V= 0 H,M,X,late,uncoupled= (0, 0, 0, 0, 0) R= 0 PASS
 I1prime/I3prime K= 1 V= 0 H,M,X,late,uncoupled= (0, 0, 0, 0, 0) R= 0 PASS
 I1prime/I3prime K= 2 V= 0 H,M,X,late,uncoupled= (0, 0, 0, 0, 0) R= 0 PASS
 GLOBAL PASS
GLOBAL mixed-two-lines q= 5 delta= 0 L= 2 V_hypotheses= False deltaL= 0
 removed= [] N= 5625 d= 2500 fast= 4375 light= 61250 sizes= [(1, 26250), (2, 35000), (5, 4375)] Rl= 35000 Rf= 17500
 W2 profiles= [((0, 0, 0), 6750), ((0, 0, 1), 10000), ((0, 1, 1), 5000), ((5, 5, 5), 125)] cubes= 21875 PASS
 Kprime kappa= [(0, 2500), (1, 1875)] W1 nonlatin counts= [(0, 10000), (1, 10000)] PASS
 K3prime sum_v= 97500 PASS
 STAR all V= 4375 H,M,X,late,uncoupled= (120000, 43750, 72500, 18750, 0)
 STAR alternate V= 2188 H,M,X,late,uncoupled= (60016, 21880, 29352, 4620, 0)
 I1prime/I3prime K= 0 V= 2500 H,M,X,late,uncoupled= (75000, 25000, 27500, 0, 0) R= 10000 PASS
 I1prime/I3prime K= 1 V= 4375 H,M,X,late,uncoupled= (120000, 43750, 72500, 18750, 0) R= 17500 PASS
 I1prime/I3prime K= 2 V= 4375 H,M,X,late,uncoupled= (120000, 43750, 72500, 18750, 0) R= 17500 PASS
 GLOBAL PASS
ALL ASSERTIONS PASSED (the deliberately checked s=0 exception is reported above)
```
