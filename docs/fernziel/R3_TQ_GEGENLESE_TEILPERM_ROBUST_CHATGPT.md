# Gegenlese TEILPERM-ROBUST (Fable)

**Gesamturteil:** Alle fünf beauftragten tragenden Stellen tragen. C2^w und Bilanz, der globale Starrheitsschluss D^rob unter (R), G.5/G.6 und Satz Aff sind beweisbar wie behauptet; für G.6 und Aff werden die im Text komprimierten Zwischenschritte ausdrücklich ausgeschrieben. Das Doppel-Dreibein ist allgemein konstruktiv bestätigt und in drei kleinen Fällen unabhängig geprüft. Zwei Formulierungen sind zu präzisieren: G_u kann isolierte Richtungsvertices besitzen, und Frage (Q) muss eine nichtleere Geradenfamilie verlangen. **Lemma Z bleibt offen.** Keine SAT-Suche, kein globaler Bau.

## 0. Lesestand, Rahmen, Vorgehen

Repo `Justus42/covering-arrays-theory`, Branch `claude/fable-teilperm-global`, fixierter Commit [`cc86958a1da35141082a11a782974c80fb3c7044`](https://github.com/Justus42/covering-arrays-theory/commit/cc86958a1da35141082a11a782974c80fb3c7044). Gelesen an genau diesem Commit (Pfade relativ zu `docs/fernziel/`):

- `AUFTRAG_CHATGPT_GEGENLESE_TEILPERM_ROBUST.md` ganz, Blob `cc115cf7013cdf5a8c4629449cb44881eaa8dea3`;
- `claude/R3_TQ_TEILPERM_ROBUST_FABLE.md` ganz, 265 Zeilen, Blob `9bfbcb09029327175a31ec43e1fc150b72499aee` (im Folgenden Prüfling; alle Zeilennummern beziehen sich hierauf);
- `AUFTRAG_FABLE_TEILPERM_ROBUST.md` ganz, Blob `c0625bee9342b8b9ce6a332d2a67841bb0bfb17a`;
- `R3_TQ_GEGENLESE_TEILPERM_CHATGPT.md` §§0–6 (C1/C2, Moment und Satz D im exakten Fall, insbesondere §§1–3 und lokale Dimensionskorrektur §5). Keine erneute F1-Rechnung nötig. Die optionale weitere Lektüre des GLOBAL-Prüflings war nicht erforderlich.

Ein Durchgang in der verlangten Reihenfolge. Der eigene Code zählt ausschließlich die lokale Konstruktion aus Teilfrage 5 und benötigt nur die Python-Standardbibliothek. Zusätzlich zum verlangten q=8-Zeugen wurden ein gemischter Größenfall mit einem Restpunkt und ein weiterer Randfall gewählt; keine Suche nach anderen Konstruktionen. Die Rechnungen sind ganzzahlig, keine aufgerundeten Untergrenzen. Alle Rechnungen mit Alphabeten, kein Körper vorausgesetzt außer in Satz Aff.

Notation: n=q+2, B=q^q, J=binom(q+2,2), N=B+d, q≥2. Klasse 𝔓^rob(ε): jede Koordinaten-2-Fläche nichtleer; die Flächen sind Singletons oder schwere Teilpermutationen mit m_F≥2 und εq≤m_F≤(q+1)/2; jede leere Gitterzelle einer schweren Fläche hat Typ höchstens 2 (global). k(p) nicht festgelegt. Eine belegte Gerade trägt genau einen Punkt: andernfalls wäre jede 2-Fläche durch diese Gerade schwer, aber keine Teilpermutation. Ein leerer Punkt mit zwei belegten Geraden gehört als Gitterzelle zu ihrer gemeinsamen schweren Fläche, also hat er keine dritte belegte Gerade. Umgekehrt gehört jede leere Gitterzelle zu genau zwei belegten Geraden. Das ergibt sowohl t(x)≤2 als auch die Eindeutigkeit der schweren Fläche zu jedem Typ-2-Punkt. Die obere Größenschranke wird unten ohne Zirkelschluss aus C2 hergeleitet.

## 1. C2^w und Bilanz

**Urteil: bestätigt (B).** Prüfling Z. 92–104 und 60–73.

### 1.1 Flächenidentität und Injektivität

Sei P eine Koordinaten-2-Fläche mit freien Richtungen i,j und m_P Punkten. Zähle die Inzidenzen (x,a), wobei x∈P\S und die a-Gerade durch x belegt ist. Ihre Zahl ist Σ_{x∈P\S} t(x)=n₁(P)+2n₂(P).

Innere Richtungen: Jeder S-Punkt von P belegt genau eine i- und eine j-Gerade in P. Für jede feste Richtung sind die m_P Geraden verschieden (Geradeneinfachheit). Jede enthält q−1 leere Punkte. Treffen sich zwei solcher Geraden verschiedener Richtung in einem leeren x, zählt x zweimal, aber mit verschiedenen Richtungen – gerade die gewünschte Inzidenzzählung. Damit **exakt** 2m_P(q−1), nicht etwa die Zahl verschiedener leerer Punkte. Z. 97 trägt auch für m_P=1.

Äußere Richtungen: Für jedes c∉{i,j} projiziere jeden y∈S∩(Q_c(P)\P) in Richtung c auf P, mit Bild x. Das Bild x ist leer, sonst wären x,y zwei S-Punkte auf derselben Geraden. Für festes c sind zwei verschiedene y mit demselben x wegen Geradeneinfachheit unmöglich. Zwischen verschiedenen c sind die Paare (x,c) automatisch verschieden; die Würfel schneiden sich außerhalb P nicht. Umgekehrt stammt jede äußere belegte Gerade durch einen leeren Punkt von P von genau einem solchen y. Die Zahl ist also exakt

`Σ_c [|S∩Q_c(P)| − m_P] = Σ_c(q + ε_{Q_c(P)} − m_P)`.

Es gibt q äußere Richtungen. Aus t≤2 und n₀(P)+n₁(P)+n₂(P)=q²−m_P folgt durch Subtraktion:

```
n₁(P)+2n₀(P)
 = 2(q²−m_P) − 2m_P(q−1) − Σ_c(q+ε_{Q_c(P)}−m_P)
 = q(q−m_P) − Σ_c ε_{Q_c(P)}.
```

Das ist C2^w ohne zusätzliche Annahme. Der Faktor q in der letzten Zeile verwendet n=q+2; nicht unverändert in einem lokalen 3- oder 4-Würfel verwenden.

Für schwere F partitionieren die q parallelen 2-Flächen in jedem Q_c(F) den Würfel; jede ist nichtleer. Also ε_Q≥m_F−1. Nichtnegativität der linken Seite gibt `q(m_F−1)≤q(q−m_F)` und damit `2m_F≤q+1`. Die stärkere Überschussform folgt durch Subtraktion von q(m_F−1):

`Σ_c(ε_Q−(m_F−1))≤q(q−2m_F+1)`.

Die Größenschranke folgt also tatsächlich aus Lochfreiheit, Teilpermutationslage und Typbedingung, nicht aus Einheitlichkeit von m_F.

### 1.2 Bilanz und Untergrenze

Jede Richtung hat N belegte Geraden, alle mit genau q−1 leeren Punkten. Die Gesamtzahl der leeren Punkte ist q²B−N. Somit

```
n₀+n₁+n₂=q²B−N,
n₁+2n₂=(q+2)(q−1)N,
n₂−n₀=(q²+q−1)N−q²B.
```

Eine schwere Teilpermutation der Größe m hat m belegte Werte in jeder freien Richtung, also m²−m leere Gitterzellen. Jeder Typ-2-Punkt liegt in genau einer solchen Fläche (die beiden belegten Richtungen bestimmen sie), und jede solche Zelle hat genau Typ 2. Daher

`n₂=Σ_F m_F(m_F−1)=(q−1)B+(q²+q−1)d+n₀`.

Durch Punkt-Flächen-Inzidenzen ist dieselbe Summe Σ_{p∈S}w(p). Division durch N ergibt `w̄=q−1+(q²d+n₀)/N`. Lochfreiheit gibt d≥0; wäre d=0, dann wäre jede Fläche singleton, n₂=0 und die Bilanz ergäbe 0≥(q−1)B>0. Daher d>0 und w̄>q−1.

Je Orientierung partitionieren B nichtleere Flächen den ganzen Raum; ihre Gesamtüberschüsse sind d. Über alle J Orientierungen also `Σ_F(m_F−1)=Jd`. Die gewichtete mittlere Größe m̃ liegt höchstens bei (q+1)/2. Folglich

```
d [Jm̃−q²−q+1]=(q−1)B+n₀,
d ≥ (q−1)q^q / [(q+1)²(q+2)/4−q²−q+1]
  = 4(q−1)q^q/(q³+q+6).
```

Der Nenner der Schranke ist positiv für q≥2, und der exakte Vorfaktor relativ zu q^{q−2} ist `4(q−1)q²/(q³+q+6)`, der gegen 4 von unten konvergiert. Damit die behauptete asymptotische Untergrenze (4−o(1))q^{q−2}, nicht die aufgerundete endliche Schranke 4q^{q−2}. Z. 72 ist korrekt. Die Bilanz alleine liefert nicht ω(q^{q−2}).

## 2. Satz D^rob unter (R), Schritte 1–4

**Urteil: bestätigt (B).** Prüfling Z. 121–138. Die Gleichheit der drei Flächengrößen und die Aussage über *alle* Geraden sind echte globale Folgerungen, nicht lokale Annahmen.

Unmittelbare Voraussetzung C1^w: Für belegte ℓ mit Punkt p sind Σ_{x∈ℓ\{p}}(t(x)−1)=λ(ℓ)≤q−1, da die Punkte außerhalb ℓ in den q+1 Flächen durch ℓ bijektiv die belegten äußeren Geraden über diesen x zählen. Für leere ℓ werden q+1 Grundpunkte und zusätzlich λ(ℓ) gezählt, also `q+1+λ(ℓ)=Σ_{x∈ℓ}t(x)≤2q`. Damit λ≤q−1 in beiden Fällen. Unter (R) hat jede schwere Fläche Gewicht m_F−1>(q−1)/3; drei solche Flächen auf einer Geraden wären zu schwer. Also D(ℓ)≤2 global.

**Schritt 1 (Z. 133).** In jedem Q ist der Überschuss ε_Q gleich der Summe der schweren Gewichte in jeder der drei Orientierungen, weil jede Orientierung Q in q nichtleere 2-Flächen partitioniert. Wenn ε_Q=0, sind alle h_o=0. Wenn irgendein h_o=1, dann `ε_Q≤(q−1)/2`. Jede Orientierung mit h_o≥2 hätte dagegen `ε_Q>2(q−1)/3`, Widerspruch. Da ε_Q>0, kann keine h_o=0 sein. Also alle h_o=1. Andernfalls sind alle h_o≥2. Die drei Möglichkeiten sind erschöpfend, und die strikte untere Gewichtsgrenze ist wesentlich.

**Schritt 2 (Z. 134).** Bezeichne H die Gesamtzahl schwerer Flächen. Geordnete Paare verschiedener schwerer Flächen auf einer Geraden spannen genau einen 3-Würfel auf; umgekehrt schneiden sich in einem 3-Würfel Flächen verschiedener Orientierung stets in einer Geraden. Daher

`Σ_ℓ D(ℓ)(D(ℓ)−1)=2Σ_Q(h₁h₂+h₁h₃+h₂h₃)`.

Jede schwere Fläche enthält 2q Geraden und liegt in q 3-Würfeln. Folglich

`Σ_ℓ D(ℓ)=2qH=2Σ_Q(h₁+h₂+h₃)`.

D≤2 impliziert D(D−1)≤D. Somit exakt die behauptete Summenungleichung. Wie in der früheren Gegenlese ist die Identität zwischen 2qH und der Würfelsumme an die globale Dimension q+2 gebunden.

**Schritt 3 (Z. 135).** Der Summand `h₁h₂+h₁h₃+h₂h₃−h₁−h₂−h₃` ist 0 in den Fällen alle 0 und alle 1. Sind alle h_a≥2, so gilt h_a h_b≥h_a+h_b (denn (h_a−1)(h_b−1)≥1). Die Summe ist dann mindestens h₁+h₂+h₃>0. Kein negativer Summand kann das ausgleichen. Also gibt es keine Würfel des dritten Falls. In einem nichttrivialen Würfel sind die drei Einzelgewichte alle gleich ε_Q, damit auch die drei Größen m_F. Kein Schluss aus bloß gemittelten Überschüssen ohne Trichotomie.

**Schritt 4 (Z. 136).** Nach Schritt 3 ist die Summenungleichung Gleichheit. Für jede einzelne Gerade ist `D−D(D−1)=D(2−D)≥0`; bei D=1 ist sie 1, bei D=0 oder 2 ist sie 0. Summe null erzwingt D∈{0,2} auf jeder Geraden, auch leeren.

**Unmittelbare Konsequenzen.** G_u hat Grade 0 oder 2; nach Entfernen isolierter Richtungsvertices besteht er aus disjunkten Kreisen. Wörtlich sollte Z. 127/137 daher „Kreise und isolierte Ecken“ sagen, nicht nur „Kreise“ (kein mathematischer Schaden für die Folgerungen). Für eine feste schwere Fläche F∥{i,j} gibt es in jedem der q zugehörigen Würfel genau eine schwere Fläche in jeder der beiden anderen Orientierungen. Zwei verschiedene äußere Richtungen können nicht dieselbe Schnitt-i-Gerade von F benutzen, sonst D≥3. q mögliche Werte gegen q Richtungen ergibt Bijektivität, ebenso für die andere Koordinate. Damit Zentrumspermutation, auch wenn das Zentrum leer ist. Aufeinanderfolgende Kreiskanten haben durch die gemeinsame Gerade einen 3-Würfel und daher dasselbe Gewicht. Eine Dreiecksstruktur aller aktiven Punkte folgt ohne k(p)=3 nicht. Diese Einschränkung wird zu Recht in Z. 142 genannt.

## 3. Lemma G.5 und G.6

**Urteil: bestätigt (B), mit expliziter Auszählung in G.6.** Prüfling Z. 163–184. Für festes i ist Λ=[q]^{q+1}; seine Punkte entsprechen i-Geraden im Originalraum, eine schwere Fläche {i,b} entspricht einer b-Geraden. Es gibt mindestens eine schwere Fläche in jeder Orientierung, da d>0 und die Überschusssumme je Orientierung gleich d ist. Lemma G arbeitet daher mit einer nichtleeren Familie.

### 3.1 Abhängigkeiten G.1–G.4

D∈{0,2} gibt G.1. Zwei parallele b-Geraden, deren festgehaltene Koordinaten sich nur in c unterscheiden, entsprächen zwei parallelen schweren Flächen {i,b} im selben 3-Würfel {i,b,c}. Das ist nach D^rob ausgeschlossen (G.2). Auf einer b-Geraden haben alle q Punkte genau eine zweite Richtung; zwei gleiche zweite Richtungen c gäben zwei verschiedene parallele c-Geraden, die sich nur in b unterscheiden. Also kommen die q anderen Richtungen je einmal vor (G.3). Der Schnittgraph der Geraden ist einfach (verschiedene Geraden schneiden sich in höchstens einem Punkt), q-regulär und besitzt von jedem Vertex genau einen Nachbarn je anderer Richtungsfarbe. Zwischen zwei Farben besteht damit ein perfektes Matching; alle Farbklassen haben dieselbe Größe H′. Jeder Schnittpunkt entspricht genau einer Kante. Das rechtfertigt den Überlagerungsgraphen und |T|=q(q+1)H′/2.

### 3.2 G.5: insbesondere Vierkreis

In einem einfachen Kreis v₁,…,v_r sind auf jeder Geraden die zwei aufeinanderfolgenden Schnittpunkte verschieden, da sonst drei verschiedene Geraden durch einen Punkt gingen. Beim Umlauf ändert sich pro Schritt genau die Koordinate der jeweiligen Geraden und sie ändert sich nichttrivial. Weil der Umlauf schließt, kann keine Richtung genau einmal vorkommen. Benachbarte Richtungen sind verschieden, auch über die zyklische Naht. Das ist reine Alphabetarithmetik (man kann die Symbole etwa als ganze Zahlen darstellen), keine Körperannahme.

Ein Dreieck ist damit unmöglich; ein Fünfkreis müsste höchstens zwei Richtungen verwenden, aber zwei wechselnde Richtungen können keinen ungeraden Kreis bilden. Bei vier Geraden ist einzig das Muster a,b,a,b möglich. Die beiden parallelen a-Geraden v₁,v₃ schneiden beide dieselbe b-Gerade v₂. Alle ihre festen Koordinaten außer b stimmen daher überein; ihre b-Werte sind verschieden, da es verschiedene Geraden sind. Abstand genau 1 in den festen Koordinaten, Widerspruch G.2. Z. 183 trägt. Damit Taillenweite≥6 (keine Behauptung, dass ein Sechskreis existieren muss).

### 3.3 G.6: Endgeradeninjektion und genaue Anzahl

Fixiere v₀ mit Richtung b. Es gibt q andere Richtungen. Für jede Folge d₁,…,d_r paarweise verschiedener Richtungen aus diesen q gibt es nach G.3 einen eindeutigen Weg v₀,v₁,…,v_r mit den vorgegebenen Richtungen. Alle Vertices sind verschieden (unterschiedliche Farben). Für 1≤s≤r seien P_s=v_{s−1}∩v_s. P_s und P_{s+1} unterscheiden sich genau in d_s und dort nichttrivial, da sonst eine Dreifachinzidenz vorläge.

Vergleiche die festen Koordinaten der Endgeraden v_r mit denen von v₀, soweit beide festgehalten werden (also außerhalb b,d_r). Bei P₁ sind diese Koordinaten die von v₀; jede Richtung d_s (1≤s<r) wird genau einmal und nichttrivial geändert, alle anderen bleiben gleich. Daher ist die Menge der geänderten gemeinsamen festen Koordinaten exakt `{d₁,…,d_{r−1}}`. Zusätzlich bleibt die b-Koordinate nach P₁ unverändert (b kommt nicht in der Folge vor); ihr Wert bestimmt über die bijektive Zuordnung der q Punkte auf v₀ zu Zweitrichtungen eindeutig d₁. Die Richtung der Endgeraden bestimmt d_r. Somit liest man aus der Endgeraden das Tripel `(d₁, {d₂,…,d_{r−1}}, d_r)` eindeutig ab. Die Reihenfolge der inneren Richtungen muss und darf nicht als rekonstruierbar behauptet werden.

Setze s=r−2=floor((q−1)/2). Dann 0≤s≤q−2 (q≥2), und jedes Tripel ist realisierbar, z.B. durch eine feste Sortierung der inneren Richtungen. Die Anzahl unterschiedlicher Tripel ist exakt

`q(q−1) binom(q−2,s) = q(q−1−s) binom(q−1,s) ≥ q binom(q−1,s)`.

Dies ist eine Untergrenze für die Zahl aller Geraden im Graphen, `(q+1)H′`. Alternativ genügt es, nach Wahl von d₁ und einer s-elementigen inneren Menge eine einzige noch freie Endrichtung festzulegen. Der zentrale Binomialkoeffizient ist der größte unter den q Koeffizienten von (1+1)^{q−1}, also `q binom(q−1,s)≥2^{q−1}`. Damit exakt die Behauptung G.6; Z. 184 ist korrekt, der explizite Zwischenschritt empfiehlt sich zur Abnahme. Keine Aufrundung und keine Behauptung einer Injektion aller geordneten Richtungsfolgen.

**Reichweite und Präzisierung von (Q), Z. 214.** Für eine isolierte Formulierung der Geradenfrage muss `𝓛≠∅` ausdrücklich verlangt werden, sonst ist die leere Familie für jedes q ein triviales Ja. Im aus S gewonnenen Kern gilt dies ohnehin durch d>0. Die untere Schranke H′≥2^{q−1}/(q+1) ist asymptotisch weit unter dem benötigten Maßstab q^{q−3}; die Stelle bleibt offen. Ein Ja für eine nichtleere Familie realisiert noch kein Array. Keine F3/F4-Rechnung.

## 4. Satz Aff: gemeinsamer Richtungsraum, Quotient und Parität

**Urteil: bestätigt (B).** Prüfling Z. 193–202, insbesondere 198, 200. Der entscheidende Affinitätszwang und die Paritätsfolgerung lassen sich ohne externe Quelle vollständig nachvollziehen.

Voraussetzung: q Primzahlpotenz, Λ=F_q^{q+1}, jedes T_b=∪𝓛_b ist ein nichtleerer affiner Unterraum mit Richtungsraum V_b. Alle T_b haben dieselbe Größe qH′ durch G.4. Nach G.3 trifft jede b-Gerade genau eine c-Gerade, daher `|T_b∩T_c|=H′=|T_b|/q`; für festes b partitionieren die q Schnitte mit c≠b den Raum T_b (keine Dreifachinzidenz).

**Schritt 3 (Z. 198).** Ein nichtleerer Schnitt affiner Unterräume ist ein affiner Unterraum mit Richtungsraum V_b∩V_c. Sein Kardinalitätsverhältnis 1/q bedeutet Kodimension 1 in T_b. Zwei affine Hyperebenen in einem affinen Raum mit verschiedenen Richtungsräumen müssen sich schneiden: Ihre unabhängigen linearen Gleichungen sind simultan lösbar. In Dimension 1 sind alle Punkt-Hyperebenen ohnehin parallel. Weil die q Schnitt-Hyperebenen disjunkt sind, besitzen sie für jedes feste b denselben Richtungsraum W_b. Für jedes b≠c gilt W_b=V_b∩V_c=W_c; also ein gemeinsamer W für alle Farben. Die b-Gerade liegt in T_b, also e_b∈V_b. Auf ihr liegen genau ein Punkt aus jedem T_b∩T_c; wäre e_b∈W, dann läge sie, sobald sie eine solche Hyperebene trifft, ganz in ihr. q≥2 macht das unmöglich. Daher e_b∉W. Kein unzulässiger Übergang von parallel zu identisch bei den affinen Schnitten: identisch sind nur die Richtungsräume.

**Schritt 4.** In Y=Λ/W ist g_b, das Bild von T_b, eine affine Gerade, und T_b ist das volle Urbild (W⊂V_b). Jeder Schnitt T_b∩T_c ist eine Nebenklasse von W, gibt also genau einen gemeinsamen Punkt der Quotientengeraden. Keine drei g_b haben einen gemeinsamen Punkt, denn dessen volle Urbildklasse läge dann in drei T_b. Die Geraden sind verschieden, paarweise nichtparallel und paarweise schneidend.

**Schritt 5 (Z. 200).** Wähle zwei verschiedene g_b,g_c; sie spannen eine affine Ebene E auf. Jede weitere g_d trifft beide in zwei verschiedenen Punkten (sonst Dreifachinzidenz) und liegt damit in E. Da q+1≥3, gilt dies für die gesamte Familie. Die Richtungsvektoren der g_b sind nichtverschwindende Bilder von e_b: V_b/W ist eindimensional und enthält e_b+W. Die Bilder aller Standardbasisvektoren erzeugen Y, liegen aber alle im zweidimensionalen Richtungsraum von E. Somit dim Y≤2. Zwei schneidende verschiedene Richtungen geben dim Y≥2. Also dim Y=2 und dim W=(q+1)−2=q−1. Jede V_b hat Dimension q, T_b ist eine Hyperebene, |T_b|=q^q und H′=q^{q−1}. Der Dimensionsschluss ist vollständig und nicht nur ein Schluss auf eine Ebene in einem womöglich größeren Quotienten.

**Schritt 6, direkte Paritätsprüfung.** Auf jeder der q+1 Geraden g_b liegen die q paarweisen Schnittpunkte mit den anderen Geraden, alle verschieden, also ist jeder Punkt von g_b Schnittpunkt mit genau einer weiteren Geraden. Wähle in Y=AG(2,q) eine von g_b verschiedene Parallele h zu g_b (q≥2). Sie schneidet jede der q anderen Geraden in genau einem Punkt und g_b gar nicht. Jeder dieser Schnittpunkte liegt auf genau zwei Geraden der Familie, beide verschieden von g_b. Damit werden die q anderen Geraden paarweise zusammengefasst. q ist gerade. Das beweist die behauptete Parität direkt und ersetzt, falls gewünscht, den Verweis auf duale Hyperovale. Keine externe Klassifikation nötig.

**Schritt 7.** Die Überschusssumme in der festen Orientierung {i,b} ist d, und jede ihrer H′ schweren Flächen hat nach (R) das Gewicht strikt größer (q−1)/3. Also

`d > H′(q−1)/3 = q^{q−1}(q−1)/3`.

Strikt, ohne Aufrundung. Der affine Kern liegt damit asymptotisch im Maßstab Ω(q^q), nicht O(q^{q−2}). Die Aussage setzt voraus, dass *alle* T_b für das gewählte i affine Unterräume sind; sie liefert keine solche Affinität aus D^rob. Für nichtaffine Kerne bleibt G.6 der hier geprüfte schwächere Hebel.

## 5. Doppel-Dreibein (ε≤1/4)

**Urteil: bestätigt (B als lokale Konstruktion; Codekontrolle positiv).** Prüfling Z. 148–155, 234. Hier geht es ausschließlich um einen 3-Würfel, nicht um das globale Array oder die globale Momentungleichung.

### 5.1 Explizite allgemeine Version

Für m≥2 verwende den Block A_m={0,…,2m−1} in allen drei Koordinaten. Setze a₁=0, a_s=m+s−1 für 2≤s≤m. Die drei schweren Teile sind

```
F = {(s,s,0) : 1≤s≤m},
G = {(a_s,0,s) : 1≤s≤m},
H = {(0,0,1)} ∪ {(0,m+r,m+r) : 1≤r≤m−1}.
```

F ist disjunkt von G,H; G∩H={(0,0,1)}. Die Vereinigung hat 3m−1 Punkte. Jede Koordinate verwendet alle 2m Blockwerte; für jede der drei fixierten Koordinaten hat genau die 0-Schicht m Punkte, alle anderen genau einen. Die drei schweren Schichten sind Teilpermutationen. Keine Gerade hat zwei Punkte (sonst wäre in einer fixierten Schicht die Teilpermutationslage verletzt).

Leere Gitterzellen von F sind (s,t,0) mit s,t∈{1,…,m}, s≠t. Die dritte Gerade (z-Richtung) ist leer, weil außerhalb F nie beide Werte in {1,…,m} liegen. Für G sind die leeren Gitterzellen (a_s,0,t), s≠t. Die dritte Gerade (y-Richtung) ist leer: F hat z=0; H hat entweder z=1 mit x=0=a₁, oder z>m, also keinen Punkt mit (x,z)=(a_s,t) für s≠t. Für H haben die leeren Zellen x=0, y∈{0,m+1,…,2m−1}, z∈{1,m+1,…,2m−1}, und sind nicht die m zugehörigen Paare. F hat z=0 und G kann einen solchen (y,z)-Wert nur bei (0,1) treffen, der bereits belegt ist. Daher ist die dritte (x-)Gerade leer. Jede leere Gitterzelle hat genau Typ 2. Damit ein direkt ausgeschriebenes Dreibein, ohne einen früheren Code vorauszusetzen.

Nehme zwei solche Blöcke von Größen 2m₁ und 2m₂ auf paarweise disjunkten Symbolmengen in jeder Koordinate. Verschiebe den zweiten Block um 2m₁ und ergänze die q−2m₁−2m₂ übrigen Symbole a durch (a,a,a). Jedes Wort liegt vollständig in seinem eigenen Block oder ist ein Restdiagonalwort. Jede fixierte 2-Fläche trifft genau den Block ihres fixierten Wertes bzw. den Restpunkt. Somit in jeder Orientierung genau zwei schwere Flächen der Größen m₁,m₂, alle übrigen Singletons; insgesamt N=q+m₁+m₂−2. Die Teilpermutationslage bleibt erhalten. Jede für eine Gitterzelle geprüfte Gerade hält zwei Werte des eigenen Blocks fest: weder der andere Block noch ein Restpunkt kann diese Gerade belegen. Dies beweist Z. 153. Der Nachweis erfasst auch die Geradeneinfachheit zwischen Blöcken.

Zur ε-Bedingung: Wähle m₁=m₂=m, q=4m, m≥2. Dann m=q/4, also εq≤m für jedes feste ε≤1/4, und m≤(q+1)/2. Das ergibt beliebig große zulässige Alphabetgrößen (sogar Primzahlpotenzen q=2^a, a≥3, falls verlangt). Für beliebiges festes q ist die ganzzahlige Nebenbedingung 2m₁+2m₂≤q zu beachten, insbesondere bei ε=1/4; keine Behauptung für jedes q. Die lokale Realisierbarkeit zeigt, dass h≤1 in diesem Bereich keine Folgerung allein aus den lokalen 3D-Bedingungen sein kann. Sie widerlegt weder eine globale Starrheit aus zusätzlichen Kopplungen noch Lemma Z.

### 5.2 Direkte Codeprüfung

Verlangter Hauptzeuge q=8,m₁=m₂=2:

```
(0,0,1) (0,3,3) (1,1,0) (2,2,0) (3,0,2)
(4,4,5) (4,7,7) (5,5,4) (6,6,4) (7,4,6)
```

Die Prüfung zählt alle q³ Positionen, alle 3q Ebenen und die belegten unter den 3q² Geraden aus der Wortmenge, ohne vorausgesetzte schwere Flächen. Für jede festgehaltene Koordinate prüft sie Nichtleere und Injektivität beider Projektionen, rekonstruiert die Gitterzellen, zählt jede belegte Gerade durch sie und kontrolliert die beiden fixierten Werte jeder solchen Geraden sowie sämtliche auf ihr vorhandenen S-Punkte gegen den Block. Zusätzlich wird überprüft, dass alle Typ-2-Punkte genau den Gitterzellen entsprechen. Die Unter- und Obergrenzen der schweren Größen werden mit ε=min(m₁,m₂)/q ganzzahlig geprüft. Zwei zusätzliche kleine Fälle kontrollieren verschiedene m und eine Restdiagonale, bzw. nochmals ε=1/4. q=12 ist dabei eine reine Alphabetgröße, keine Körperordnung; die Konstruktion benötigt keinen Körper.

| q | m₁,m₂ | N | Flächengrößen je Orientierung | Leere Typ-2-Punkte | Geprüfte Zell-Geraden-Inzidenzen | Urteil |
|---:|---|---:|---|---:|---:|---|
|8|2,2|10|6×1, 2×2|12|36|OK|
|11|2,3|14|9×1, 1×2, 1×3|24|72|OK|
|12|3,3|16|10×1, 2×3|36|108|OK|

Alle leeren Punkte haben Typ≤2, jede Gerade höchstens einen Punkt. Der Code bestätigt die lokale Klasse (i)–(iii) in sämtlichen drei Fällen. Keine Verallgemeinerung allein aus diesen endlichen Rechnungen: die allgemeine Konstruktion wurde darüber separat begründet.

## 6. Abnahmetabelle und Abschluss

| Stelle | Urteil | Belegart-Vorschlag |
|---|---|---|
| C2^w, innere 2m_P(q−1) und äußere Injektivität | bestätigt | B |
| Bilanz und d≥(4−o(1))q^{q−2} | bestätigt; exakte endliche Schranke siehe §1.2 | B |
| D^rob. Schritte 1–4, Trichotomie, Moment, Gleichheit, gleiche Größen | bestätigt | B |
| D^rob. G_u Kreise | bestätigt nach Präzisierung „und isolierte Ecken“ | B |
| G.5, insbesondere Vierkreis | bestätigt | B |
| G.6, Endgeraden und Binomialschranke | bestätigt; ausgezählte Tripel, keine Injektion geordneter Folgen behauptet | B |
| Satz Aff, gemeinsamer W und Quotientsebene | bestätigt | B |
| Satz Aff, q gerade und strikte d-Schranke | bestätigt; direkter Paritätsbeweis | B |
| Doppel-Dreibein, allgemeiner Bau und Blockprüfung | bestätigt, lokal | B |
| Doppel-Dreibein, q=8 und Zusatzkontrollen | bestätigt, rechnergestützt | B |
| (Q), isolierte Formulierung | nichtleere Familie ergänzen, sonst triviales Ja | Skizze/offen nach Präzisierung |
| Lemma Z in 𝔓^rob(ε) | offen; weder Ausschluss noch globaler Bau | offen |

**Abbruchregel eingehalten:** ein Durchgang, die fünf beauftragten Stellen plus ihre unmittelbar notwendigen Voraussetzungen; keine SAT-Aufgaben F3/F4, keine weitere Forschung an (Q), keine Änderung des Repos. Die lokale Konstruktion und die affine Kostenschranke sind voneinander zu trennen: letztere betrifft den globalen starren Bereich (R) mit affinen T_b. Weder der lokale Zeuge noch der Ausschluss affiner Kerne entscheidet den nichtaffinen Fall. Die Formulierungspräzisierungen sind keine Gegenbeispiele zu den tragenden Sätzen. Andere nicht beauftragte Aussagen des Prüflings wurden nicht als vollständig abgenommen ausgegeben.

## Anhang: vollständiger Code und unveränderte Rohausgabe

Reproduktion im Begleitordner mit Python 3 (Standardbibliothek):

```sh
python check_double.py > check_double_raw.txt 2>&1
```

Die folgende Rohausgabe ist direkt aus der Umleitung des finalen Codes übernommen, nicht aus einer nachträglich formatierten Tabelle rekonstruiert. Die separate ZIP enthält dieselben Dateien.

### `check_double.py`

```python
#!/usr/bin/env python3
"""Independent direct checks for the local double-tripod construction."""
from collections import Counter, defaultdict
from itertools import product


def tripod(m, offset):
    assert m >= 2
    a = [0] + list(range(m+1, 2*m))
    F = {(s,s,0) for s in range(1,m+1)}
    G = {(a[s-1],0,s) for s in range(1,m+1)}
    H = {(0,0,1)} | {(0,m+r,m+r) for r in range(1,m)}
    T = {tuple(x+offset for x in p) for p in F | G | H}
    assert len(T) == 3*m-1
    assert all({p[i] for p in T} == set(range(offset,offset+2*m)) for i in range(3))
    return T


def check(q,m1,m2):
    assert 2*m1+2*m2 <= q
    blocks = [set(range(2*m1)), set(range(2*m1,2*m1+2*m2))]
    T1,T2 = tripod(m1,0),tripod(m2,2*m1)
    tail = {(a,a,a) for a in range(2*m1+2*m2,q)}
    S = T1 | T2 | tail
    assert len(S) == q+m1+m2-2
    assert all(all(0 <= a < q for a in p) for p in S)
    print(f'q={q} m1={m1} m2={m2} N={len(S)} tail={len(tail)}')
    print('points:', ' '.join('('+','.join(map(str,p))+')' for p in sorted(S)))
    lines = defaultdict(set)
    for p in S:
        for a in range(3):
            lines[a,tuple(p[j] for j in range(3) if j!=a)].add(p)
    assert max(map(len,lines.values())) == 1
    def linekey(x,a): return (a,tuple(x[j] for j in range(3) if j!=a))
    def typ(x): return sum(bool(lines.get(linekey(x,a))) for a in range(3))
    empty_types = Counter(typ(x) for x in product(range(q),repeat=3) if x not in S)
    assert all(t<=2 for t in empty_types)
    print(f'lines: {3*q*q} total, {len(lines)} occupied, max occupancy=1')
    print('empty types:', dict(sorted(empty_types.items())))
    grid = set()
    line_checks = 0
    for c in range(3):
        i,j = [a for a in range(3) if a!=c]
        hist=Counter()
        heavy=[]
        for v in range(q):
            P={p for p in S if p[c]==v}
            assert P and len({p[i] for p in P})==len(P)==len({p[j] for p in P})
            hist[len(P)] += 1
            if len(P)==1: continue
            heavy.append((v,len(P)))
            own=[b for b in blocks if v in b]
            assert len(own)==1
            b=own[0]
            assert all(all(a in b for a in p) for p in P)
            # epsilon = min(m1,m2)/q; no floating-point comparison.
            assert min(m1,m2) <= len(P) and 2*len(P) <= q+1
            cells=0
            for u,w in product({p[i] for p in P},{p[j] for p in P}):
                x=[None]*3; x[c]=v; x[i]=u; x[j]=w; x=tuple(x)
                if x in S: continue
                assert x not in grid
                grid.add(x); cells+=1
                assert typ(x)==2
                assert bool(lines.get(linekey(x,i))) and bool(lines.get(linekey(x,j)))
                assert not lines.get(linekey(x,c))
                for a in range(3):
                    key=linekey(x,a)
                    assert all(z in b for z in key[1])
                    assert all(all(z in b for z in p) for p in lines.get(key,()))
                    line_checks+=1
            assert cells==len(P)*(len(P)-1)
        assert len(heavy)==2 and sorted(s for v,s in heavy)==sorted([m1,m2])
        assert hist[1]==q-2
        print(f'fixed axis {c}: sizes={dict(sorted(hist.items()))}, heavy={heavy}')
    assert len(grid)==empty_types.get(2,0)==3*(m1*(m1-1)+m2*(m2-1))
    print(f'grid cells={len(grid)}, own-block line checks={line_checks}; OK (i)-(iii) locally')
    print()

if __name__=='__main__':
    check(8,2,2)
    check(11,2,3)  # mixed sizes, one diagonal filler
    check(12,3,3)  # second epsilon=1/4 example
```

### `check_double_raw.txt` (unverändert)

```text
q=8 m1=2 m2=2 N=10 tail=0
points: (0,0,1) (0,3,3) (1,1,0) (2,2,0) (3,0,2) (4,4,5) (4,7,7) (5,5,4) (6,6,4) (7,4,6)
lines: 192 total, 30 occupied, max occupancy=1
empty types: {0: 304, 1: 186, 2: 12}
fixed axis 0: sizes={1: 6, 2: 2}, heavy=[(0, 2), (4, 2)]
fixed axis 1: sizes={1: 6, 2: 2}, heavy=[(0, 2), (4, 2)]
fixed axis 2: sizes={1: 6, 2: 2}, heavy=[(0, 2), (4, 2)]
grid cells=12, own-block line checks=36; OK (i)-(iii) locally

q=11 m1=2 m2=3 N=14 tail=1
points: (0,0,1) (0,3,3) (1,1,0) (2,2,0) (3,0,2) (4,4,5) (4,8,8) (4,9,9) (5,5,4) (6,6,4) (7,7,4) (8,4,6) (9,4,7) (10,10,10)
lines: 363 total, 42 occupied, max occupancy=1
empty types: {0: 921, 1: 372, 2: 24}
fixed axis 0: sizes={1: 9, 2: 1, 3: 1}, heavy=[(0, 2), (4, 3)]
fixed axis 1: sizes={1: 9, 2: 1, 3: 1}, heavy=[(0, 2), (4, 3)]
fixed axis 2: sizes={1: 9, 2: 1, 3: 1}, heavy=[(0, 2), (4, 3)]
grid cells=24, own-block line checks=72; OK (i)-(iii) locally

q=12 m1=3 m2=3 N=16 tail=0
points: (0,0,1) (0,4,4) (0,5,5) (1,1,0) (2,2,0) (3,3,0) (4,0,2) (5,0,3) (6,6,7) (6,10,10) (6,11,11) (7,7,6) (8,8,6) (9,9,6) (10,6,8) (11,6,9)
lines: 432 total, 48 occupied, max occupancy=1
empty types: {0: 1220, 1: 456, 2: 36}
fixed axis 0: sizes={1: 10, 3: 2}, heavy=[(0, 3), (6, 3)]
fixed axis 1: sizes={1: 10, 3: 2}, heavy=[(0, 3), (6, 3)]
fixed axis 2: sizes={1: 10, 3: 2}, heavy=[(0, 3), (6, 3)]
grid cells=36, own-block line checks=108; OK (i)-(iii) locally

```
