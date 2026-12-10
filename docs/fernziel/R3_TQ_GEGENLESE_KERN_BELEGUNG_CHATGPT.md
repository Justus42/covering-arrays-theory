# Gegenlese KERN-BELEGUNG (Fable)

**Gesamturteil:** Alle fünf tragenden Stellen und Lemma N bestätigt (B). Die globalen Summenidentitäten von W, die Ausschlüsse für q=5,7 unter (R), die verbesserte Bilanz W3 sowie die spektrale Relation Δ sind korrekt. Die verlangten lokalen Kontrollen und zwei echte Arrays für Δ sind unabhängig gerechnet. Das Doppel-Dreibein ist kein Kreuzwürfel im Sinn von W; die richtige lokale Blockbilanz wird getrennt ausgewiesen. Lemma Z bleibt offen. Keine F4-A/F4-B-Rechnung.

## 0. Lesestand, Rahmen und Prüfverfahren

Repo `Justus42/covering-arrays-theory`, Branch `claude/fable-teilperm-global`, fixierter Commit [`6ebac39053f30de5d2f279e87e0c31fab694f70f`](https://github.com/Justus42/covering-arrays-theory/commit/6ebac39053f30de5d2f279e87e0c31fab694f70f). Gelesen an diesem Commit (Pfade relativ zu `docs/fernziel/`):

- `AUFTRAG_CHATGPT_GEGENLESE_KERN_BELEGUNG.md` ganz, Blob `53c4f9a2405f2009b830da8d8ac233a784b3997b`;
- `claude/R3_TQ_KERN_BELEGUNG_FABLE.md` ganz (267 Zeilen), Blob `aae135f5712ccea59d431e511a867cd7707cb3c2` (im Folgenden Prüfling; Zeilenangaben beziehen sich auf diesen);
- `AUFTRAG_FABLE_KERN_BELEGUNG.md` ganz, Blob `b2ff792ebdda13055c12054f100b02582583ec35`;
- `R3_TQ_GEGENLESE_TEILPERM_ROBUST_CHATGPT.md`, §§0–2 (C2^w, Bilanz, D^rob), §5 (Doppel-Dreibein), §6 (Abnahme); Blob `b7ba07f9a7eb76e9de6aba579564dbb95ec8b55e`; Teile von §3 ebenfalls im Abruf;
- zusätzlich die ausdrücklich verlangte Wortliste des Dreibeins aus `claude/R3_TQ_LEMMA_Z_FABLE.md` §4. Die weitere optionale Lektüre des ROBUST-Prüflings war nicht nötig, da die Voraussetzungen in seiner Gegenlese vollständig ausgeschrieben stehen.

Notation wie im Prüfling: n=q+2, B=q^q, J=binom(q+2,2), N=B+d. In der robusten Klasse sind alle 2-Flächen nichtleer, schwere Flächen sind Teilpermutationen, Geraden sind einfach, und jeder leere Punkt hat Typ höchstens 2. Die letzten beiden Eigenschaften folgen aus (i)–(iii) wie in der ROBUST-Gegenlese. Unter (R) gilt für jede schwere Fläche `3(m_F−1)>q−1`; C2^w liefert `2m_F≤q+1`. Nach D^rob hat jeder 3-Würfel entweder keine schwere Fläche oder genau eine jeder der drei Orientierungen, in letzterem Fall alle drei gleich groß. Die drei Ebenen schneiden sich in einem Punkt (geometrisch, nicht notwendig in S). Jede Gerade hat D=0 oder 2, und für jeden Punkt p hat G_p Grade 0 oder 2, d.h. Kreise und isolierte Richtungsvertices.

Ein Durchgang in der verlangten Reihenfolge. Keine Literaturrecherche, keine SAT-Suche, keine Belegung eines vorgegebenen Kerns. Der eigene Code (Python-Standardbibliothek) zählt direkt Punktinzidenzen und Würfelbelegungen; für Δ zusätzlich unabhängig die volle PSD-Kernelsumme. Für die numerischen Kontrollen der Formeln werden Brüche exakt berechnet. Keine aufgerundete Untergrenze.

## 1. Lemma W, Schritte 1, 2, 3 und 6

**Urteil: bestätigt (B), Z. 47–50 und 118–134.** Die drei lokalen Schritte und beide globalen Inzidenzidentitäten sind mathematisch korrekt. Der lokale Würfelbeweis benötigt weniger als (R); die Summierung über alle Würfel benötigt dagegen D^rob und die globale Dimension.

### 1.1 Schritt 1: Einschluss-Ausschluss (Z. 129)

In einem Kreuzwürfel Q bezeichne X,Y,Z die schweren Ebenen mit je m=m_Q Punkten. Sie sind von drei verschiedenen Orientierungen. Ihre drei paarweisen Schnitte sind Koordinatengeraden, deren gemeinsamer Punkt u geometrisch eindeutig ist. Wegen Geradeneinfachheit enthält jeder dieser Schnitte null oder einen S-Punkt. Definiere o_Q als Anzahl der drei belegten Geraden und τ_Q=1_{u∈S}. Somit genau

`|S∩(X∪Y∪Z)| = 3m − o_Q + τ_Q = 3m − ω_Q`.

Insbesondere zählt man bei u∈S denselben Punkt in allen drei paarweisen Schnitten; die einmalige Addition des Dreifachschnitts ist zwingend und richtig. Da die gesamte Würfelbelegung aus der Partition in q parallele Flächen (q−1 Singletons und eine schwere Fläche) genau q+m−1 ist, gilt `3m−ω_Q≤q+m−1`, also `2m≤q−1+ω_Q`. Der Rest außerhalb der drei schweren Ebenen hat exakt `q−1+ω_Q−2m` Punkte. Er muss nicht null sein. Keine zusätzliche Annahme.

### 1.2 Schritt 2: Zellregel (Z. 130)

Normiere die drei schweren Ebenen als x=a, y=b, z=c, mit Zentrum u=(a,b,c). Falls τ_Q=1, enthalten alle drei Schnittgeraden u, also o_Q=3 und ω_Q=2. Falls τ_Q=0 und o_Q=3, sitzen die S-Punkte auf den Schnittgeraden in der Form `(x',b,c)`, `(a,y',c)`, `(a,b,z')` mit x'≠a, y'≠b, z'≠c. Die ersten beiden liegen in z=c und belegen dort die zwei orthogonalen Gittergeraden durch u. Sie sind verschieden und u selbst ist leer. Damit ist u eine leere Gitterzelle der schweren Teilpermutation z=c. Die dritte (z-)Gerade ist ebenfalls belegt; u hätte global mindestens Typ 3, Widerspruch zu (iii). Auch in einer rein lokalen 3D-Fassung ist dieser Fall verboten. Folglich o_Q≤2, falls τ_Q=0, und in jedem Fall ω_Q≤2. Der Schluss gilt unabhängig davon, ob die drei Ebenen sonst noch Punkte gemeinsam haben; Geradeneinfachheit und der Schnittgeometrie zufolge sind alle gemeinsamen Punkte bereits erfasst.

### 1.3 Schritt 3: globale Bijektion und ungewichtete Summe (Z. 49–50, 131)

Eine Zentrumsgerade eines Kreuzwürfels liegt in zwei schweren Flächen. D^rob.2 gibt D=2. Umgekehrt seien auf ℓ mit D=2 die beiden schweren Flächen F,F' gegeben. Sie haben verschiedene zweite freie Richtungen: für dieselbe Orientierung gibt es nur eine 2-Fläche durch ℓ. Sie spannen genau einen 3-Würfel Q auf. Dieser ist ein Kreuzwürfel, weil er schwere Flächen enthält, und nach D^rob.1 sind F,F' zwei seiner drei eindeutigen schweren Flächen. Ihr Schnitt ist ℓ. Deshalb ist `(Q,Zentrumsgerade)↦ℓ` eine Bijektion, nicht nur eine Surjektion. Sie gilt auf leeren und belegten Geraden gleichermaßen. Für die Zahl der Geraden mit D=2 folgt aus `Σ_ℓ D=2qH` der Wert qH, weil jede schwere 2-Fläche genau 2q Koordinatengeraden enthält. Je Kreuzwürfel sind es drei verschiedene Zentrumsgeraden; die Kreuzwürfelzahl ist qH/3.

Beschränke die Bijektion auf belegte Geraden. Jede trägt wegen Geradeneinfachheit genau einen Punkt p∈S. Die durch p gehenden Geraden mit D=2 entsprechen genau den aktiven Richtungsvertices von G_p (Richtung a hat Grad D(p+L_a)). Die Zahl aktiver Vertices eines Graphen mit Graden 0 und 2 ist gleich der Zahl seiner Kanten, denn die Gradsumme ist zweimal jede der beiden Zahlen. Letztere ist k(p), die Zahl schwerer Flächen durch p. Damit

`Σ_Q o_Q = Σ_{p∈S} k(p) = Σ_{F schwer} m_F`.

Die letzte Gleichheit zählt Punkt-Flächen-Inzidenzen. Insbesondere braucht man nicht k(p)=3, keine Dreiecke und keine einheitlichen Flächengrößen.

### 1.4 Schritt 6: gewichtete Summe (Z. 134) und Folgerungen

Bei einer belegten ℓ mit D=2 tragen beide schweren Flächen durch ℓ dasselbe Gewicht w=m_Q−1, weil sie in ihrem eindeutigen Kreuzwürfel liegen. Für p auf ℓ ist `λ(ℓ)=2w`. In der Summe über alle belegten aktiven Geraden durch p zählt daher die Hälfte von Σ_a λ(p+L_a) genau einmal das Gewicht jeder schweren Fläche durch p (diese hat zwei freie Richtungen). Das ist w(p). Äquivalent: Jede Kante im gewichteten G_p wird an beiden Enden mit demselben Gewicht gezählt, und an jedem aktiven Vertex sind die beiden Kantengewichte gleich. Die gewichtete Bijektion liefert exakt

`Σ_Q (m_Q−1)o_Q = Σ_{p∈S} w(p) = Σ_F m_F(m_F−1)`.

Jede schwere F gehört zu genau n−2=q Kreuzwürfeln, einem je äußerer Richtung, und jeder Kreuzwürfel enthält genau drei schwere Flächen gleicher Größe. Für jede Funktion f der Größe gilt deshalb `3Σ_Q f(m_Q)=qΣ_F f(m_F)`; insbesondere für f=1, f(m)=m und f(m)=(m−1)(2m−q+1). Summieren von W ergibt

```
(2q/3) Σ_F m_F − (q−1)qH/3 ≤ Σ_F m_F − Σ_Q τ_Q,
(2q−3) Σ_F m_F + 3Σ_Q τ_Q ≤ q(q−1)H.
```

Multipliziert man W vorher mit m_Q−1, wird die rechte Seite `Σ_Q (m_Q−1)(o_Q−τ_Q)`. Nach dem Weglassen des nichtnegativen gewichteten τ-Terms folgt genau

`(2q−3)Σ_F m_F(m_F−1) ≤ q(q−1)Σ_F(m_F−1)`.

Die in Z. 124 genannte schwächere gewichtete Version ist somit korrekt; man könnte den zusätzlichen Term `3Σ_Q (m_Q−1)τ_Q` links behalten, ist dazu aber für die Abnahme nicht verpflichtet. Division durch H bzw. Σ_F(m_F−1)>0 (d>0 nach Bilanz) gibt

`m̄, m̃ ≤ q(q−1)/(2q−3) = (q+1)/2 − (q−3)/(2(2q−3))`.

Für q>3 ist dies strikt besser als (q+1)/2. Kein Übergang von einer lokalen zu einer globalen Aussage ohne die globale Bijektion und die q-fache Inzidenz. Die beiden globalen Summenformeln sind insbesondere **nicht** für einen isolierten 3-Würfel gültig; §5 demonstriert das explizit.

## 2. Korollar W1: q=5,7 und q=4

**Urteil: bestätigt (B), Z. 136–142.** Aus (R) und C2^w folgt das strikte/geschlossene Fenster `(q+2)/3 < m_F ≤ (q+1)/2`, m_F ganzzahlig ≥2. Es existiert mindestens eine schwere Fläche (d>0 nach Bilanz, alle Orientierungen haben dieselbe Überschusssumme d), so dass Aussagen über Mittelwerte nicht leer laufen.

- q=5: `7/3<m≤3`, einzig m=3. Dann `(2q−3)m̄=7·3=21>20=q(q−1)`. Widerspruch W. Ist ε>2/5, so ist εq>2 und jede schwere Fläche hat m≥3, also gilt (R) automatisch. Damit auch der genannte Ausschluss dieser robusten Klasse mit strengem ε-Deckel. Keine Aussage für ε=2/5.
- q=7: `3<m≤4`, einzig m=4. Dann `11·4=44>42`. Für ε>3/7 erzwingt die Klassendefinition m≥4 und damit (R). Wieder strikte ε-Bedingung.
- q=4: `2<m≤5/2` hat keine ganze Lösung; (R) unerfüllbar. Der F3-Kern allein ist dadurch nicht widerlegt, nur eine Belegung zu einem Array im Bereich (R) ausgeschlossen. Auch q=2 hat ein leeres Größenfenster.
- Allgemein für ungerades q>3: Die Differenz `(q−3)/(2(2q−3))>0` schließt aus, dass sämtliche schweren Flächen die obere Randgröße (q+1)/2 tragen. Das schließt nicht jede einzelne Fläche dieser Größe aus.

Die in Z. 142 genannten Fenster q=3 (m=2), q=6 (m=3), q=8 (m=4) und q=9 (m=4 oder 5, m̄≤24/5) stimmen. „Nicht ausgeschlossen“ bedeutet nur: durch diese notwendigen Bedingungen, nicht Existenz.

**Direkte Folge zur mitgeprüften Randlage q=3 (Z. 144–153):** W liefert `3·2·H+3Στ≤6H`, also Στ=0. Lokal ist 4≤2+ω≤4, somit o=ω=2 und kein Restpunkt. Für die bedingte Annahme N=33 gilt d=6, alle Gewichte sind 1 und H′=d=6. J=10, H=60 und qH/3=60 Kreuzwürfel. Die Bilanz `n₂=Σm_F(m_F−1)=120=(q−1)B+(q²+q−1)d+n₀=54+66+n₀` ergibt n₀=0 und aus `n₀+n₁+n₂=q²B−N=210` folgt n₁=90. Das ist eine notwendige Profilbeschreibung, kein Existenzbeweis für N=33.

## 3. Lemma N und Bilanzschranke W3

### 3.1 Lemma N (Z. 92–109)

**Urteil: bestätigt (B).** Zur vollständigen Herleitung die in ROBUST bestätigte Bilanz: Jede Richtung hat N belegte Geraden mit q−1 leeren Punkten; jeder leere Punkt hat Typ 0,1,2. Daher

```
n₀+n₁+n₂=q²B−N,
n₁+2n₂=(q+2)(q−1)N,
n₂−n₀=(q−1)B+(q²+q−1)d.
```

Ein Typ-2-Punkt ist eine leere Gitterzelle genau einer schweren Fläche, und umgekehrt. Somit `n₂=Σ_F m_F(m_F−1)`. Lochfreiheit gibt je Orientierung `Σ(m_F−1)=d` und damit global `Σ_F(m_F−1)=Jd`. Daraus

`d·(Jm̃−q²−q+1)=(q−1)B+n₀`.

Insbesondere d>0, denn bei d=0 wäre n₂=0, aber die rechte Seite positiv. Die Gewichte m_F−1 sind positiv. Daher überträgt sich das Größenfenster `(q+2)/3<m_F≤(q+1)/2` auf m̃. Die beiden exakten Nennergrenzen sind

```
D_low  = J(q+2)/3 − q² − q + 1 = (q³−q²+2q+10)/6,
D_high = J(q+1)/2 − q² − q + 1 = (q³+q+6)/4.
```

Beide positiv für q≥2. Für A=(q−1)B+n₀ gilt `D_low < A/d ≤ D_high`. Division mit korrekter Ungleichungsrichtung ergibt

`4A/(q³+q+6) ≤ d < 6A/(q³−q²+2q+10)`.

Der obere d-Deckel ist **strikt**, der untere nicht. Für die Zahl H′ der schweren Flächen je Orientierung (G.4, über alle i verbunden) gilt aus den Gewichten derselben Orientierung

`(q−1)H′/3 < d ≤ (q−1)H′/2`.

Beide Nenner im ersten Fenster sind Θ(q³) mit von S unabhängigen Konstanten. A/q³ ist `(1−1/q)q^{q−2}+n₀/q³`. In präziser Notation lässt sich die behauptete Theta-Summe als

`d = Θ(q^{q−2}+n₀/q³)`

schreiben, uniform über alle Arrays in (R); sie schließt den Fall n₀=0 ein. Es handelt sich nicht um zwei asymptotische Gleichheiten mit separat bestimmten Leitkonstanten. Teilen durch q^{q−2} liefert beidseitige positive konstante Vielfache von `1+n₀/q^{q+1}`. Entlang jeder Folge existierender Arrays mit q→∞ folgt daher

`d/q^{q−2}→∞ ⇔ n₀/q^{q+1}→∞ ⇔ H′/q^{q−3}→∞`.

Das gilt auch als uniforme Aussage über die Klasse: Eine Folge mit beschränktem Quotienten auf einer Seite existiert genau dann, wenn eine solche auf der anderen Seite existiert. Für q mit leerer Klasse wird keine künstliche Folge angenommen. Der Begriff n₀ ist korrekt: Ein leerer Punkt vom Typ 0 besitzt keinen S-Nachbarn mit Hamming-Abstand 1 und ist selbst nicht in S, also Mindestabstand ≥2. Umgekehrt hat jeder Punkt mit diesem Mindestabstand keine belegte Gerade.

**Reichweite:** Lemma N ist eine Äquivalenz, keine neue untere Schranke für n₀. Insbesondere folgt ω(q^{q−2}) nicht ohne den noch fehlenden Mechanismus. Der KERN-DICHTE-Bau ist für eine Geradenfamilie ohne Arraybelegung und entscheidet n₀ nicht. Der nun präzise offene Hebel bleibt n₀=ω(q^{q+1}) oder eine äquivalente Aufpreisschranke.

### 3.2 Korollar W3 (Z. 155–159, 253)

**Urteil: bestätigt (B).** Setze `m̃≤q(q−1)/(2q−3)` in die Bilanz ein. Der neue Nennerdeckel lautet

```
J·q(q−1)/(2q−3) − q² − q + 1
= [q⁴−2q³+q²+8q−6]/[2(2q−3)].
```

Er ist positiv, da q⁴−2q³+q²=q²(q−1)² und 8q−6>0. Mit n₀≥0 folgt

`d ≥ 2(q−1)(2q−3)q^q/(q⁴−2q³+q²+8q−6)`.

Es wurde nicht gerundet. Der Vorfaktor relativ zu q^{q−2} ist

`(4−10/q+6/q²)/(1−2/q+1/q²+8/q³−6/q⁴) = 4−2/q−2/q²+O(q^{-3})`.

Die frühere Schranke aus C2^w hat Faktor `4(1−1/q)/(1+1/q²+6/q³)=4−4/q−4/q²+O(q^{-3})`. W3 verbessert also tatsächlich den Korrekturterm der Ordnung 1/q, aber nicht die Leitkonstante. Für q=3 gibt W3 exakt 6. Die Formulierung „Term zweiter Ordnung“ ist als nächster Term nach der Leitkonstante zu lesen, nicht als Verbesserung ausschließlich bei 1/q². Keine Belegart für eine streng höhere asymptotische Konstante.

## 4. Lemma Δ, Schritte 3–5

**Urteil: bestätigt (B), Z. 165–178.** Der Satz gilt für jede lochfreie geradeneinfache Menge, also insbesondere für die robuste Klasse. Die Typbedingung ist für Δ selbst nicht erforderlich; für die anschließende Momentreduktion schon D^rob.

### 4.1 PSD und Ausmultiplizieren

Schreibe J_q für die q×q-Einsmatrix (nicht die Orientierungszahl J). Die Matrix `qI_q−J_q` ist positiv semidefinit: auf konstanten Vektoren hat sie Eigenwert 0, auf deren orthogonalem Komplement q. Das n-fache Tensorprodukt K ist positiv semidefinit und hat Eintrag `K(x,y)=∏_a(q[x_a=y_a]−1)`. Für den Indikator von S ist also die über geordnete Paare summierte Größe E=Σ_{x,y∈S}K(x,y)≥0.

Bei der Entwicklung des Produkts werden n−r Koordinaten auf Gleichheit fixiert (je Faktor q), r Koordinaten bleiben frei (je Faktor −1). Für jede Wahl der r freien Richtungen zählen die Summen der Quadrate der Belegungszahlen die geordneten Paare, die in den anderen Koordinaten übereinstimmen. Genau deshalb gilt mit `C_r=Σ_{f,dim f=r}|S∩f|²`:

`E=Σ_{r=0}^n (−1)^r q^{n−r} C_r`.

### 4.2 Schritt 3 (Z. 172)

Für r=0 sind die Würfel einzelne Punkte; S ist eine Menge, keine Multimenge. Also C₀=N. Für r=1 sind je Richtung N Geraden belegt, jede genau einmal wegen Geradeneinfachheit. Daher C₁=nN. Die beiden Terme sind somit `Nq^n−nNq^{n−1}`. Ohne Geradeneinfachheit wäre C₁ im Allgemeinen größer; der beauftragte Schritt verwendet diese Voraussetzung entscheidend. Es gilt für n=q+2 exakt `Nq^n−nNq^{n−1}=−2Nq^{q+1}`.

### 4.3 Schritt 4 (Z. 173)

Für eine feste Orientierung der r-Würfel gibt es q^{n−r} Würfel; sie partitionieren S. Mit Basis q^{r−2} je Würfel und ε_f=|S∩f|−q^{r−2} gilt `Σ_f ε_f=N−q^{n−r}q^{r−2}=N−B=d` **je Orientierung**. Lochfreiheit garantiert ε_f≥0, da man jeden r-Würfel in q^{r−2} nichtleere 2-Flächen einer festen Orientierung partitionieren kann. Entwickle das Quadrat und summiere über die binom(n,r) Orientierungen:

`C_r=binom(n,r)(q^{n+r−4}+2q^{r−2}d)+M_r`,

wobei M_r alle r-Würfel umfasst, nicht nur eine Orientierung. Der Basisexponent ist `(n−r)+2(r−2)=n+r−4`. Damit keine fehlenden Orientierungsfaktoren im M_r-Term.

### 4.4 Schritt 5 (Z. 174)

Die binomische Identität `(1−1)^n=0` für n≥1 liefert `Σ_{r=2}^n(−1)^r binom(n,r)=n−1` (die r=0,1-Terme ergeben 1−n). Nach Multiplikation mit q^{n−r} ist der Basisanteil aus Schritt 4 stets q^{2n−4}+2q^{n−2}d=q^{2q}+2q^q d. Damit

```
E = −2(B+d)q^{q+1} + (q+1)(q^{2q}+2q^q d)
    + Σ_{r=2}^n (−1)^r q^{n−r} M_r
  = −(q−1)q^{2q} + 2q^q d + Σ_{r=2}^n (−1)^r q^{n−r} M_r ≥ 0.
```

Umstellen gibt genau Lemma Δ. Die Ungleichung hat die richtige Richtung. Bei d=0 ist wegen Lochfreiheit in jeder Orientierung jeder Überschuss null, also M_r=0 und die Ungleichung widersprüchlich (Bush-Fall). Die Rechnung ist rein algebraisch und benutzt keinen Körper.

**Momentreduktion unter (R), Z. 176–178:** Jede schwere Fläche mit Gewicht m_F−1 liegt in q Kreuzwürfeln, jeder Kreuzwürfel enthält drei gleich gewichtete schwere Flächen und hat Überschuss m_Q−1. Also `3M₃=qM₂`. Die r=2,3-Terme werden damit `q^q M₂−q^{q−1}(q/3)M₂=(2/3)q^q M₂`. Bestätigt. Ohne D^rob darf diese Reduktion nicht eingesetzt werden. Dass die verbleibende alternierende Summe allein keine neue bewiesene ω-Schranke liefert, ist richtig als Stand der vorliegenden Argumentation; keine formale Unmöglichkeitsaussage für weitere spektrale Methoden. Ein Abgleich mit SPEKTRAL war nicht Gegenstand der beauftragten Lesebasis.

## 5. Rechenkontrollen

**Urteil: bestanden (B, rechnergestützt für diese endlichen Zeugen).** Der Code `check.py` wurde mit Python 3.13.5 ausgeführt. Er zählt aus expliziten Punktmengen alle relevanten Belegungen, statt die Resultate aus dem Prüfling als Eingabe zu verwenden. Keine SAT-Suche. Für die Bruchformeln zusätzliche arithmetische Kontrolle für q=2,…,11 (kein Existenztest).

### 5.1 Lokales Dreibein (q=4, m=2) und q=3-Kontrollwürfel

Aus LEMMA_Z §4 entnommene fünf Punkte: `(1,1,0),(2,2,0),(0,0,1),(3,0,2),(0,3,3)`. Alle 12 Flächen nichtleer, alle Geraden einfach, leere Punkte vom lokalen Typ 0,1,2 in Anzahl 20,33,6. Der Code rekonstruiert die drei schweren Ebenen x=0,y=0,z=0 selbständig. Zentrum (0,0,0) leer, einziger belegter paarweiser Schnitt x=y=0 mit Punkt (0,0,1). Somit (o,τ,ω)=(1,0,1) und 3m−ω=5=q+m−1. W ist lokal scharf: 4=4, kein Restpunkt. Wichtig: Dies ist ein isolierter 3-Würfel, weder ein globales Array in (R) noch ein Gegenbeispiel zu den globalen Summenformeln. Tatsächlich zählt `o=1`, aber `Σ_F m_F=6`; die gewichteten Größen sind ebenfalls 1 und 6. Die fehlenden globalen Richtungen und die 2-Regulärität sind exakt der Grund, weshalb Z. 131/134 nicht lokal gelten.

Zusatzkontrolle aus Prüfling Z. 211: S={(0,0,1),(0,1,0),(1,0,2),(2,2,0)}. Im q=3-Würfel gelten o=2, τ=0, ω=2, alle vier Punkte in den drei schweren Ebenen. Lokales W wieder scharf: 4=4. Der lokale Typ-0-Bestand 5 ist nicht das globale n₀ aus W2. Die Rechnung ist lediglich eine Kontrolle des explizit vorgegebenen Würfels, keine F4-A-Rechnung.

### 5.2 Doppel-Dreibein q=8: korrekte lokale Fassung

Der Zeuge ist die Vereinigung des q=4-Dreibeins mit seiner Verschiebung um (4,4,4) auf disjunkten Symbolblöcken. Die zehn Punkte und sämtliche Schnittmengen sind im Rohprotokoll aufgeführt. Alle 24 Ebenen nichtleer, je Orientierung sechs Singletons und zwei schwere Ebenen mit m=2. Geradeneinfachheit und lokale Typbedingung direkt bestätigt (304/186/12 leere Punkte mit Typ 0/1/2).

**Präzisierung des Prüfauftrags:** Der ganze q=8-Würfel hat zwei schwere Ebenen je Orientierung; er ist kein Kreuzwürfel in D^rob.1. Die Gleichung |S∩Q|=q+m−1 (hier 9) ist dort falsch, denn tatsächlich |S∩Q|=10. Folglich darf man W nicht einfach auf das ganze Objekt mit einem einzelnen m,o,τ anwenden. Stattdessen:

- Die beiden Blocktripel haben Zentren (0,0,0) und (4,4,4); je Block o=1, τ=0, ω=1, Vereinigung fünf Punkte. Die lokale Einblockform von W gilt mit dem Blockalphabet 4, also 2m=4=4−1+ω.
- Über die ganze Konstruktion sind die S-Punktmengen der beiden Tripel disjunkt; gemischte schwere Ebenen aus verschiedenen Blöcken teilen keinen S-Punkt. Von allen zwölf Paaren verschiedener Orientierung sind exakt zwei Schnitte belegt. Bei den zwei gewählten Blocktripeln ist `Σ m=4`, `Σω=2`, und die beiden Vereinigungen haben zusammen `3Σm−Σω=10` Punkte.
- Jede Orientierung hat genau zwei schwere Flächen, folglich `N=q+Σm−2=10`. Der Vergleich mit der Vereinigung liefert die **richtige aggregierte lokale Restbilanz für diesen blockdisjunkten Zeugen**: `2Σm≤q−2+Σω`, hier `8≤8`. Sie folgt aus denselben Einschluss-Ausschluss-Schritten, ist aber keine allgemeine Version von W für beliebige Würfel mit mehreren schweren Flächen. Bei überlappenden Tripeln müsste man weitere Schnitte berücksichtigen.

Die globalen Identitäten werden auch hier nicht behauptet: Σo der beiden ausgewählten Tripel ist 2, aber Σ_F m_F=12. Alle sechs Ebenen schneiden sich geometrisch in verschiedenen Kombinationen; die globale eindeutige Zuweisung jeder D=2-Geraden zu einer einzigen schweren Dreiergruppe ist hier gerade nicht verfügbar. Das Beispiel prüft lokale Zellregel und Restzählung, nicht das globale Starrheitslemma. (R) gilt für q=4,8 mit m=2 nicht; der lokale Beweis von W.1–2 benutzt (R) nur über die angenommene Ein-Kreuz-Struktur.

| lokaler Zeuge | N | schwere Flächen je Orientierung | (o,τ,ω) | lokale W-Ungleichung | Rest |
|---|---:|---|---|---|---:|
|q=4, Dreibein|5|1|(1,0,1)|4≤4|0|
|q=8, Doppel-Dreibein|10|2|je Block (1,0,1)|8≤8 (Blocksumme)|0|
|q=3, Zusatzkontrolle|4|1|(2,0,2)|4≤4|0|

### 5.3 Lemma Δ an zwei echten Arrays

Erster Test: vorgegebene Menge `CA(5;2,4,2)={0000,0111,1011,1101,1110}`. Zweiter Test: unabhängige explizite Menge `S={p∈[3]^5: Σp_i≡0 mod 3, p≠0}`. Diese zweite ist eine echte CA(80;3,5,3): Jede 2-Fläche im Paritätscode enthält drei Punkte (eine lineare Gleichung in zwei freien Symbolen), die Streichung des Ursprungs nimmt ihr höchstens einen Punkt. Jede Gerade enthält höchstens einen Punkt, weil die Paritätsgleichung den freien Wert eindeutig bestimmt. Somit beide Hypothesen von Δ erfüllt. Die zweite Menge braucht nicht der robusten Klasse anzugehören; Δ ist allgemeiner. Keine Aussage über die Optimalität dieser Arrays.

Der Code prüft die Lochfreiheit und Geradeneinfachheit durch Projektionen, zählt C_r und M_r für jede freie Richtungsmenge und kontrolliert die Gleichheit aus Schritt 4. Dann berechnet er unabhängig E direkt über alle geordneten Paare und über die alternierende Entwicklung. Ganzzahlig, kein Gleitkomma.

| q | N | d | M₂,M₃,… | Δ links | Δ rechts | direkte PSD-Summe = Differenz |
|---:|---:|---:|---|---:|---:|---:|
|2|5|1|6,4,1|17|8|9|
|3|80|53|1050,3130,4685,2809|11426|−1404|12830|

Alle Gleichheiten und Ungleichungen bestanden. Das zweite Array ist eine unabhängige Kontrolle der ursprünglichen allgemeinen Δ-Formel, nicht der unter (R) reduzierten Form. Die redundante direkte Kernsumme kontrolliert insbesondere das Vorzeichen und den r=1-Term. Die vollständige Rohausgabe einschließlich Punktliste folgt im Anhang.

## 6. Abnahmetabelle und Abschluss

| Stelle | Urteil | Belegart-Vorschlag |
|---|---|---|
| W, Schritt 1, Einschluss-Ausschluss | bestätigt | B |
| W, Schritt 2, Gitterzelle/Typ 3 | bestätigt | B |
| W, Vorbemerkung, globale Bijektion | bestätigt | B |
| W, Schritt 3, ungewichtete Summe | bestätigt | B |
| W, Schritt 6, gewichtete Summe | bestätigt | B |
| W, Mittelwertschranken | bestätigt | B |
| W1, q=5,7 leer unter (R) | bestätigt (ε-Deckel strikt) | B |
| W1, q=4 (R) unerfüllbar | bestätigt | B |
| W2, q=3, bedingtes Profil | bestätigt, kein Existenzbeweis | B |
| N, endliche d- und H′-Fenster | bestätigt, obere d-Schranke strikt | B |
| N, Theta und ω-Äquivalenz | bestätigt, uniform entlang existierender Arrays | B |
| W3, Bilanzschranke | bestätigt; keine Verbesserung der Leitkonstante 4 | B |
| Δ, Schritte 3–5 und Momentreduktion unter (R) | bestätigt | B |
| Lokale W-Prüfung | bestanden, Doppel-Dreibein nur als Blocksumme | B (endliche Kontrolle) |
| Δ an zwei echten Arrays | bestanden | B (endliche Kontrolle) |
| Allgemeines Lemma Z in (R) | offen; n₀-Untergrenze fehlt | offen |

**Abbruchregel eingehalten:** ein Durchgang durch alle fünf Teilfragen einschließlich der optionalen zweiten Δ-Kontrolle; keine F4-A/F4-B-Suche, keine neuen Belegungsmodelle, kein Eingriff in das Repo. Keine substanziellen Beweislücken an den beauftragten Stellen; die Präzisierungen betreffen die globale gegenüber der lokalen Reichweite, die uniform formulierte Theta-Aussage, die bedingte q=3-Profilbeschreibung und die strikt formulierten ε-Grenzen. Lemma Bel und weitere nicht beauftragte Aussagen wurden nicht als vollständig gegengelesen ausgegeben. Die Beweise sind Handableitungen; der Code ist ein unabhängiger endlicher Test und ersetzt sie nicht.

## Anhang: vollständiger Code und unveränderte Rohausgabe

Reproduktion im Begleitordner mit Python 3 (nur Standardbibliothek):

```sh
python check.py > raw.txt 2>&1
```

Das Protokoll unten ist die tatsächlich umgeleitete Ausgabe des ausgeführten Codes, nicht aus Tabellen rekonstruiert. Die ZIP-Datei enthält dieselben separaten Dateien.

### `check.py`

```python
#!/usr/bin/env python3
"""Independent checks of local W and global Delta, standard library only."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import comb
import sys


def plane_slices(S, q):
    return {(i, a): {p for p in S if p[i] == a}
            for i in range(3) for a in range(q)}


def verify_local(S, q):
    S = set(S)
    assert all(len(p) == 3 and all(0 <= x < q for x in p) for p in S)
    lines = [{p[:i] + p[i+1:] for p in S} for i in range(3)]
    assert all(len(L) == len(S) for L in lines)
    planes = plane_slices(S, q)
    assert all(planes.values())
    for (i, a), pts in planes.items():
        for j in range(3):
            if i != j:
                assert len({p[j] for p in pts}) == len(pts)
    types = Counter(sum(p[:i] + p[i+1:] in lines[i] for i in range(3))
                    for p in product(range(q), repeat=3) if p not in S)
    assert max(types, default=0) <= 2
    heavy = {key: pts for key, pts in planes.items() if len(pts) > 1}
    print('q', q, 'N', len(S), 'points', sorted(S))
    print('local empty-point types', sorted(types.items()))
    print('heavy planes (fixed coord, value, size):',
          [(i, a, len(pts)) for (i, a), pts in sorted(heavy.items())])
    print('heavy profiles per fixed direction:',
          [sorted(len(pts) for (j, _), pts in heavy.items() if i == j)
           for i in range(3)])
    return S, heavy


def count_triple(S, heavy, u):
    planes = [heavy[i, u[i]] for i in range(3)]
    m = len(planes[0]); assert all(len(A) == m for A in planes)
    pair = [planes[i] & planes[j] for i, j in combinations(range(3), 2)]
    assert all(len(A) <= 1 for A in pair)
    o = sum(bool(A) for A in pair)
    tau = int(u in S); assert set.intersection(*planes) == ({u} if tau else set())
    omega = o - tau; union = set.union(*planes)
    assert len(union) == 3*m - o + tau
    assert omega <= 2
    print('triple centre', u, 'm', m, 'pair intersections',
          [sorted(A) for A in pair], 'o', o, 'tau', tau, 'omega', omega,
          'union', len(union))
    return m, o, tau, omega, union


def check_single(q, S, centre):
    S, heavy = verify_local(S, q)
    assert len(heavy) == 3
    m, o, tau, omega, U = count_triple(S, heavy, centre)
    assert len(S) == q+m-1
    assert 2*m <= q-1+omega
    print('single local W: 2m', 2*m, '<= q-1+omega', q-1+omega,
          'slack', q-1+omega-2*m, 'rest', len(S-U))
    print('local o vs global RHS (not asserted):', o, sum(map(len, heavy.values())))
    print('local weighted o vs global RHS (not asserted):',
          (m-1)*o, sum(len(A)*(len(A)-1) for A in heavy.values()))
    print()


def check_double(S0):
    q = 8; S, heavy = verify_local(set(S0) | {tuple(a+4 for a in p) for p in S0}, q)
    assert len(heavy) == 6
    blocks = [count_triple(S, heavy, (a, a, a)) for a in (0, 4)]
    for m, o, tau, omega, U in blocks:
        assert len(U) == 4+m-1
        assert 2*m <= 4-1+omega
    assert not (blocks[0][-1] & blocks[1][-1])
    ms = sum(b[0] for b in blocks); os = sum(b[1] for b in blocks)
    omegas = sum(b[3] for b in blocks); allU = set.union(*(b[-1] for b in blocks))
    assert len(S) == q+ms-2
    assert len(allU) == 3*ms-omegas
    assert 2*ms <= q-2+omegas
    # count all pair intersections, including mixed-block pairs, not just designated triples
    pairs = [(k, l, sorted(heavy[k] & heavy[l]))
             for k, l in combinations(sorted(heavy), 2) if k[0] != l[0]]
    print('all different-orientation heavy plane pairs:', pairs)
    print('occupied pairs (all):', sum(bool(A) for k,l,A in pairs), 'of', len(pairs))
    print('double local W: 2*sum m', 2*ms, '<= q-2+sum omega', q-2+omegas,
          'slack', q-2+omegas-2*ms, 'rest', len(S-allU))
    print('designated triple sum o vs global RHS (not asserted):', os, sum(map(len, heavy.values())))
    print('No global centre-line bijection claimed for all triples.')
    print()


def check_delta(q, S, name):
    n = q+2; S=set(S); N=len(S); B=q**q; d=N-B
    assert all(len(x)==n and all(0<=a<q for a in x) for x in S)
    M={}; full={}
    for r in range(n+1):
        sq=0; moment=0
        for fixed in combinations(range(n), n-r):
            counts=Counter(tuple(p[i] for i in fixed) for p in S)
            if r==1: assert max(counts.values())==1
            if r>=2:
                assert len(counts)==q**(n-r) # coverage of all 2-faces, hence all r-faces
                base=q**(r-2)
                assert sum(v-base for v in counts.values())==d
                moment+=sum((v-base)**2 for v in counts.values())
            sq+=sum(v*v for v in counts.values())
        full[r]=sq
        if r>=2:
            M[r]=moment
            assert sq==comb(n,r)*(q**(n+r-4)+2*q**(r-2)*d)+moment
    direct=sum(prod_kernel(q,x,y) for x in S for y in S)
    expanded=sum((-1)**r*q**(n-r)*full[r] for r in range(n+1))
    lhs=sum((-1)**r*q**(n-r)*M[r] for r in range(2,n+1))
    rhs=(q-1)*q**(2*q)-2*B*d
    assert full[0]==N and full[1]==n*N
    assert direct==expanded==lhs-rhs>=0
    print(name, 'q', q, 'n', n, 'N', N, 'd', d)
    print('actual points', sorted(S))
    print('coverage and line simplicity verified; sum of squared counts', full)
    print('moments M_r', M)
    print('direct kernel sum', direct, 'expanded sum', expanded,
          'Delta LHS', lhs, 'RHS', rhs, 'slack', lhs-rhs)
    print()


def prod_kernel(q,x,y):
    out=1
    for a,b in zip(x,y): out*=q*int(a==b)-1
    return out


def check_numeric():
    print('exact arithmetic for N, W1, W3')
    for q in range(2, 12):
        J=comb(q+2,2); B=q**q
        allowed=[m for m in range(2,q+1) if 3*(m-1)>q-1 and 2*m<=q+1]
        maxmean=Fraction(q*(q-1),2*q-3)
        low=J*Fraction(q+1,2)-q*q-q+1
        high=J*Fraction(q+2,3)-q*q-q+1
        w3=J*maxmean-q*q-q+1
        assert low==Fraction(q**3+q+6,4)
        assert high==Fraction(q**3-q*q+2*q+10,6)
        assert w3==Fraction(q**4-2*q**3+q*q+8*q-6,2*(2*q-3))
        print('q',q,'R sizes',allowed,'W1 cap',maxmean,'N denom endpoints',high,low,
              'W3 lower d (n0=0)',Fraction((q-1)*B,w3))
    print()


if __name__=='__main__':
    print('Python',sys.version.split()[0])
    # The explicitly listed LEMMA_Z section 4 tripod.
    tripod={(1,1,0),(2,2,0),(0,0,1),(3,0,2),(0,3,3)}
    check_single(4,tripod,(0,0,0))
    check_double(tripod)
    # Extra local control explicitly supplied in the Fable report, not a SAT search.
    check_single(3,{(0,0,1),(0,1,0),(1,0,2),(2,2,0)},(0,0,0))
    check_delta(2,{tuple(map(int,s)) for s in ['0000','0111','1011','1101','1110']},'CA(5;2,4,2)')
    # Independent explicit genuine array: parity-zero code with origin deleted.
    check_delta(3,{p for p in product(range(3),repeat=5) if sum(p)%3==0 and any(p)},'ternary parity minus origin')
    check_numeric()
    print('ALL CHECKS PASSED')
```

### `raw.txt`

```text
Python 3.13.5
q 4 N 5 points [(0, 0, 1), (0, 3, 3), (1, 1, 0), (2, 2, 0), (3, 0, 2)]
local empty-point types [(0, 20), (1, 33), (2, 6)]
heavy planes (fixed coord, value, size): [(0, 0, 2), (1, 0, 2), (2, 0, 2)]
heavy profiles per fixed direction: [[2], [2], [2]]
triple centre (0, 0, 0) m 2 pair intersections [[(0, 0, 1)], [], []] o 1 tau 0 omega 1 union 5
single local W: 2m 4 <= q-1+omega 4 slack 0 rest 0
local o vs global RHS (not asserted): 1 6
local weighted o vs global RHS (not asserted): 1 6

q 8 N 10 points [(0, 0, 1), (0, 3, 3), (1, 1, 0), (2, 2, 0), (3, 0, 2), (4, 4, 5), (4, 7, 7), (5, 5, 4), (6, 6, 4), (7, 4, 6)]
local empty-point types [(0, 304), (1, 186), (2, 12)]
heavy planes (fixed coord, value, size): [(0, 0, 2), (0, 4, 2), (1, 0, 2), (1, 4, 2), (2, 0, 2), (2, 4, 2)]
heavy profiles per fixed direction: [[2, 2], [2, 2], [2, 2]]
triple centre (0, 0, 0) m 2 pair intersections [[(0, 0, 1)], [], []] o 1 tau 0 omega 1 union 5
triple centre (4, 4, 4) m 2 pair intersections [[(4, 4, 5)], [], []] o 1 tau 0 omega 1 union 5
all different-orientation heavy plane pairs: [((0, 0), (1, 0), [(0, 0, 1)]), ((0, 0), (1, 4), []), ((0, 0), (2, 0), []), ((0, 0), (2, 4), []), ((0, 4), (1, 0), []), ((0, 4), (1, 4), [(4, 4, 5)]), ((0, 4), (2, 0), []), ((0, 4), (2, 4), []), ((1, 0), (2, 0), []), ((1, 0), (2, 4), []), ((1, 4), (2, 0), []), ((1, 4), (2, 4), [])]
occupied pairs (all): 2 of 12
double local W: 2*sum m 8 <= q-2+sum omega 8 slack 0 rest 0
designated triple sum o vs global RHS (not asserted): 2 12
No global centre-line bijection claimed for all triples.

q 3 N 4 points [(0, 0, 1), (0, 1, 0), (1, 0, 2), (2, 2, 0)]
local empty-point types [(0, 5), (1, 12), (2, 6)]
heavy planes (fixed coord, value, size): [(0, 0, 2), (1, 0, 2), (2, 0, 2)]
heavy profiles per fixed direction: [[2], [2], [2]]
triple centre (0, 0, 0) m 2 pair intersections [[(0, 0, 1)], [(0, 1, 0)], []] o 2 tau 0 omega 2 union 4
single local W: 2m 4 <= q-1+omega 4 slack 0 rest 0
local o vs global RHS (not asserted): 2 6
local weighted o vs global RHS (not asserted): 2 6

CA(5;2,4,2) q 2 n 4 N 5 d 1
actual points [(0, 0, 0, 0), (0, 1, 1, 1), (1, 0, 1, 1), (1, 1, 0, 1), (1, 1, 1, 0)]
coverage and line simplicity verified; sum of squared counts {0: 5, 1: 20, 2: 42, 3: 52, 4: 25}
moments M_r {2: 6, 3: 4, 4: 1}
direct kernel sum 9 expanded sum 9 Delta LHS 17 RHS 8 slack 9

ternary parity minus origin q 3 n 5 N 80 d 53
actual points [(0, 0, 0, 1, 2), (0, 0, 0, 2, 1), (0, 0, 1, 0, 2), (0, 0, 1, 1, 1), (0, 0, 1, 2, 0), (0, 0, 2, 0, 1), (0, 0, 2, 1, 0), (0, 0, 2, 2, 2), (0, 1, 0, 0, 2), (0, 1, 0, 1, 1), (0, 1, 0, 2, 0), (0, 1, 1, 0, 1), (0, 1, 1, 1, 0), (0, 1, 1, 2, 2), (0, 1, 2, 0, 0), (0, 1, 2, 1, 2), (0, 1, 2, 2, 1), (0, 2, 0, 0, 1), (0, 2, 0, 1, 0), (0, 2, 0, 2, 2), (0, 2, 1, 0, 0), (0, 2, 1, 1, 2), (0, 2, 1, 2, 1), (0, 2, 2, 0, 2), (0, 2, 2, 1, 1), (0, 2, 2, 2, 0), (1, 0, 0, 0, 2), (1, 0, 0, 1, 1), (1, 0, 0, 2, 0), (1, 0, 1, 0, 1), (1, 0, 1, 1, 0), (1, 0, 1, 2, 2), (1, 0, 2, 0, 0), (1, 0, 2, 1, 2), (1, 0, 2, 2, 1), (1, 1, 0, 0, 1), (1, 1, 0, 1, 0), (1, 1, 0, 2, 2), (1, 1, 1, 0, 0), (1, 1, 1, 1, 2), (1, 1, 1, 2, 1), (1, 1, 2, 0, 2), (1, 1, 2, 1, 1), (1, 1, 2, 2, 0), (1, 2, 0, 0, 0), (1, 2, 0, 1, 2), (1, 2, 0, 2, 1), (1, 2, 1, 0, 2), (1, 2, 1, 1, 1), (1, 2, 1, 2, 0), (1, 2, 2, 0, 1), (1, 2, 2, 1, 0), (1, 2, 2, 2, 2), (2, 0, 0, 0, 1), (2, 0, 0, 1, 0), (2, 0, 0, 2, 2), (2, 0, 1, 0, 0), (2, 0, 1, 1, 2), (2, 0, 1, 2, 1), (2, 0, 2, 0, 2), (2, 0, 2, 1, 1), (2, 0, 2, 2, 0), (2, 1, 0, 0, 0), (2, 1, 0, 1, 2), (2, 1, 0, 2, 1), (2, 1, 1, 0, 2), (2, 1, 1, 1, 1), (2, 1, 1, 2, 0), (2, 1, 2, 0, 1), (2, 1, 2, 1, 0), (2, 1, 2, 2, 2), (2, 2, 0, 0, 2), (2, 2, 0, 1, 1), (2, 2, 0, 2, 0), (2, 2, 1, 0, 1), (2, 2, 1, 1, 0), (2, 2, 1, 2, 2), (2, 2, 2, 0, 0), (2, 2, 2, 1, 2), (2, 2, 2, 2, 1)]
coverage and line simplicity verified; sum of squared counts {0: 80, 1: 400, 2: 2380, 3: 7120, 4: 10670, 5: 6400}
moments M_r {2: 1050, 3: 3130, 4: 4685, 5: 2809}
direct kernel sum 12830 expanded sum 12830 Delta LHS 11426 RHS -1404 slack 12830

exact arithmetic for N, W1, W3
q 2 R sizes [] W1 cap 2 N denom endpoints 3 4 W3 lower d (n0=0) 4/7
q 3 R sizes [2] W1 cap 2 N denom endpoints 17/3 9 W3 lower d (n0=0) 6
q 4 R sizes [] W1 cap 12/5 N denom endpoints 11 37/2 W3 lower d (n0=0) 768/17
q 5 R sizes [3] W1 cap 20/7 N denom endpoints 20 34 W3 lower d (n0=0) 12500/31
q 6 R sizes [3] W1 cap 10/3 N denom endpoints 101/3 57 W3 lower d (n0=0) 699840/157
q 7 R sizes [4] W1 cap 42/11 N denom endpoints 53 89 W3 lower d (n0=0) 54353838/907
q 8 R sizes [4] W1 cap 56/13 N denom endpoints 79 263/2 W3 lower d (n0=0) 1526726656/1597
q 9 R sizes [4, 5] W1 cap 24/5 N denom endpoints 338/3 186 W3 lower d (n0=0) 3099363912/175
q 10 R sizes [5] W1 cap 90/17 N denom endpoints 155 254 W3 lower d (n0=0) 1530000000000/4087
q 11 R sizes [5, 6] W1 cap 110/19 N denom endpoints 207 337 W3 lower d (n0=0) 54209217416090/6091

ALL CHECKS PASSED
```
