# Gegenlese TEILPERM-GLOBAL (Fable)

**Gesamturteil:** Alle vier ausdrücklich verlangten tragenden Beweisstellen bestätigt. Satz P (Teilbarkeit und Primzahlausschluss) bestätigt. F1 ergibt **kein einziges Paar für k=3 und 2≤q≤100000**. Für k=4,…,8 bleiben insgesamt zehn arithmetische Kandidaten, keine Existenzbelege. Der frühere offene Schritt zur allgemeinen Flächengröße wird durch (C2) bis auf die ungerade Randlage m=(q+1)/2 geschlossen; für k=3 entfällt auch diese Randlage. Der allgemeine asymptotische Ausschluss bleibt offen.

## 0. Lesestand und Rahmen

Repo `Justus42/covering-arrays-theory`, Branch `claude/fable-teilperm-global`, fixierter Commit [`2496e96e257e21eba08c704260495627b353f211`](https://github.com/Justus42/covering-arrays-theory/commit/2496e96e257e21eba08c704260495627b353f211). Alle folgenden Quellen wurden an diesem Commit gelesen (relative Pfade unter `docs/fernziel/`):

- `AUFTRAG_CHATGPT_GEGENLESE_TEILPERM.md` (ganz; Blob `a027fe5ed4ac5d86c85f6da77a31928aa48c995e`);
- `claude/R3_TQ_TEILPERM_GLOBAL_FABLE.md` (ganz, 214 Zeilen; Blob `2d040899381b9965d4d031c97f62eb4d9ea95639`); im Folgenden **Prüfling**, Zeilennummern beziehen sich hierauf;
- `AUFTRAG_FABLE_TEILPERM_GLOBAL.md` (ganz);
- `claude/R3_TQ_LEMMA_Z_FABLE.md` §0, §3.3 sowie §2.1–2.2 für Zentrum und Dreibein;
- `R3_TQ_GEGENLESE_LEMMA_Z_CHATGPT.md` §4;
- `R3_TQ_VIERWUERFEL_CHATGPT.md` Vorprüfung, §2.5–2.7 einschließlich der acht dort tabellierten Zeugen.

Ein Durchgang, nur die beauftragten Stellen und notwendige unmittelbare Abhängigkeiten geprüft. Keine Repoänderung, kein SAT F2, kein neuer globaler Bau. Alle Rechnungen sind ganzzahlig; q wird wie in F1 über alle ganzen Alphabetgrößen 2 bis 100000 geführt, auch Nichtprimzahlpotenzen. Das ist stärker als eine Einschränkung auf Körperordnungen. Keine Aufrundung von Untergrenzen. Code und Rohausgaben stehen im Anhang.

Notation wie im Prüfling: n=q+2, B=q^q, J=binom(q+2,2), N=B+d. In 𝔓_k ist jede 2-Fläche nichtleer, trägt entweder einen Punkt oder m≥2 Punkte in Teilpermutationslage. Keine Gerade trägt zwei Punkte; jeder S-Punkt liegt in genau k schweren Flächen. Jede leere Gitterzelle einer schweren Fläche hat global genau zwei belegte Geraden. Daraus folgt (Vorprüfung VIERWÜRFEL): Jeder leere Punkt hat höchstens zwei belegte Geraden. Denn zwei belegte Geraden eines leeren Punktes liefern verschiedene S-Punkte in ihrer gemeinsamen Fläche; der leere Punkt ist eine Gitterzelle dieser schweren Fläche, und eine dritte belegte Gerade ist verboten. Diese Voraussetzung ist entscheidend für C1–C2.

## 1. (C1) für leere Geraden

**Urteil: bestätigt (B), Prüfling Z. 63, 67–70.**

Sei ℓ eine leere Gerade der Richtung a. Durch ℓ gehen n−1=q+1 verschiedene 2-Flächen F_b=ℓ+L_b, b≠a. Jede ist nichtleer. Für jeden Punkt y∈S∩F_b gibt es genau einen x∈ℓ, so dass die b-Gerade durch x den Punkt y enthält. Wegen Geradeneinfachheit sind die Zuordnungen zu Paaren (x,b) injektiv, auch zwischen verschiedenen b. Da ℓ leer ist, liegt kein solcher y auf ℓ. Die Anzahl dieser belegten Geraden beträgt daher exakt

`Σ_{b≠a} |S∩F_b| = q+1+(m−1)|D(ℓ)|`.

Jeder der q Punkte x∈ℓ ist leer und verfügt über höchstens zwei belegte Geraden. Also `q+1+(m−1)|D(ℓ)|≤2q`, wie behauptet. Kein Doppelverbrauch derselben Geraden ist möglich. Für eine belegte ℓ mit Punkt p benutzt man dagegen die q−1 übrigen Positionen; die a-Gerade ist dort bereits belegt. Pro schwerer F_b bleiben m−1 weitere Punkte, somit dieselbe Schranke `(m−1)|D(ℓ)|≤q−1` (das frühere Gradlemma).

Aus der Bilanz (unten §4) `k(m−1)>q−1` folgt nach Division durch m−1>0 `K=floor((q−1)/(m−1))≤k−1`. Beide Geradentypen sind erfasst; keine zusätzliche Annahme.

## 2. (C2), insbesondere Schritt 3, und k=2

**Urteil: bestätigt (B), Prüfling Z. 64, 72–78, 82–84. Präzisierung der Reichweite.**

F sei eine schwere Fläche mit freien Richtungen i,j und m belegten i-Werten A sowie m belegten j-Werten B' (B' bezeichnet hier die Projektion, nicht q^q). Eine Position x in der Ebene von F hat:

- in A×B' zwei belegte innere Geraden; ist x selbst belegt, schließt Geradeneinfachheit jeden weiteren Punkt auf einer äußeren Geraden aus. Ist x leer, verbietet Typ 2 weitere belegte Geraden;
- in A×(B')^c oder A^c×B' genau eine belegte innere Gerade. Die andere bleibt vollständig in F und ist leer, da sie einen in der entsprechenden Projektion fehlenden Wert festhält. **Hier ist Z. 75 korrekt**: keine außerhalb der Ebene liegende Zelle kann diese Gerade belegen;
- in A^c×(B')^c keine belegte innere Gerade, daher höchstens zwei belegte äußere Geraden.

In der zweiten und dritten Gruppe sind alle Positionen leer. Jeder Punkt y außerhalb F, aber in Q_c(F), belegt die äußere c-Gerade durch seine Projektion x auf F. Verschiedene y liefern verschiedene (x,c), da eine Gerade höchstens einen Punkt trägt; die q Würfel Q_c(F) sind außerhalb F paarweise disjunkt. Somit ist die gesamte Kapazität

`2m(q−m)+2(q−m)^2=2q(q−m)`.

Für jeden Würfel Q_c gilt W0.1: Die Anzahl h_c schwerer Flächen je Orientierung ist gleich, weil jede der drei Orientierungen den Würfel in q nichtleere Flächen der Größe 1 oder m partitioniert. Insbesondere h_c≥1 wegen F. Bedarf außerhalb F:

`Σ_c [q+h_c(m−1)−m] = q(q−1)+(m−1)Σ_c(h_c−1)`.

Bedarf ≤ Kapazität ergibt genau C2:

`(m−1)Σ_c(h_c−1) ≤ q(q−2m+1)`.

Links ≥0, daher `2m≤q+1`. Die früher in GEGENLESE_LEMMA_Z §4.2 fehlende Annahme `m(k−1)<q` ist nicht mehr notwendig. **Nicht vollständig die alte Behauptung m≤q/2:** Bei geradem q sind die ganzzahligen Schranken identisch, bei ungeradem q bleibt m=(q+1)/2 durch C2 allein möglich; Fable präzisiert dies selbst in Z. 84. Bei Gleichheit erzwingt C2 h_c=1 für jede Richtung c und die Ausschöpfung der Kapazität, aber C2 allein verbietet die Gleichheit nicht. Für die strengere allgemeine Behauptung keine Belegart B.

Der Ausschluss k=2 ist hingegen vollständig: `k(m−1)>q−1` aus der Bilanz, während für k≤2 aus C2 `k(m−1)≤2(m−1)≤q−1` folgt. Damit k≥3 ohne Fallunterscheidung. Das bestätigt und verkürzt die alte Reparatur aus §4.3.

## 3. Satz D.2 und D.3

### 3.0 Unmittelbare Voraussetzung D.1: Würfelmoment

**Bestätigt (B), Z. 88–90, 118.** Die doppelte Zählung ist korrekt und für D.2 erforderlich. Für jede Gerade zählt D(D−1) geordnete Paare verschiedener schwerer Flächen, die diese Gerade enthalten. Ein solches Paar liegt in genau einem 3-Würfel. Umgekehrt schneiden sich in einem 3-Würfel zwei Flächen verschiedener Orientierung stets in genau einer Geraden, unabhängig davon, ob die Gerade S trifft. Je Würfel gibt es 6h_Q² geordnete Paare. Somit `Σ_ℓ D(D−1)=6Σ_Q h_Q²`. Jede schwere Fläche enthält 2q Geraden, liegt zugleich in q 3-Würfeln, und jeder 3-Würfel enthält 3h_Q schwere Flächen. Mit H als Gesamtzahl schwerer Flächen gilt deshalb `Σ_ℓ D=2qH=6Σ_Q h_Q`.

C1 liefert D≤K und somit `Σ_Q h_Q²≤(K−1)Σ_Q h_Q`. Für k=3 gilt K≤2; damit `Σ_Q h_Q(h_Q−1)≤0`. Jeder Summand ist eine nichtnegative ganze Zahl, folglich h_Q∈{0,1} in jedem Würfel, nicht nur im Mittel. Die Ableitung gilt global, nicht unverändert in einem lokalen Vierwürfel.

### 3.1 D.2: q Richtungen gegen q Geraden

**Urteil: bestätigt (B), Z. 112 und 119.** Sei F schwer, frei i,j. Für jede der q äußeren Richtungen c enthält Q_c(F) wegen D.1 genau eine schwere Fläche jeder der drei Orientierungen. Die schwere {i,c}-Fläche schneidet F in genau einer i-Geraden ℓ_c, eindeutig durch den j-Wert β_c gekennzeichnet. Wären ℓ_c=ℓ_{c'} bei c≠c', lägen auf derselben Geraden F und zwei weitere schwere Flächen verschiedener Orientierung: D≥3, entgegen C1. Also c↦β_c injektiv auf einer q-elementigen Menge mit q-elementigem Ziel, daher bijektiv. Dasselbe für c↦α_c (Schnitt mit {j,c}). Die drei Ebenen schneiden sich im Punkt u_c mit den beiden Koordinaten α_c,β_c und der festen c-Koordinate von F; sie brauchen keinen gemeinsamen **S**-Punkt zu haben. Die q Zentren bilden genau eine volle Permutation auf F. Der Schluss gilt für leere wie belegte Schnittgeraden; genau hierfür ist C1 in voller Stärke erforderlich.

### 3.2 D.3: vom Weg zum Dreieck

**Urteil: bestätigt (B), Z. 113, 120.** Sei p∈S. Wegen k=3 gibt es eine schwere F durch p; wähle deren Orientierung {i,j}. Durch D.2 liegt auf jeder i-Geraden und jeder j-Geraden der Ebene F genau eine weitere schwere Fläche. Somit hat i Grad 2 in G_p und j ebenfalls Grad 2. Schreibe ihre weiteren Nachbarn als c bzw. c̃. Falls c≠c̃, sind die drei Kanten {i,j},{i,c},{j,c̃} verschieden und erschöpfen sämtliche k=3 Kanten. Insbesondere deg(c)=1. Aber auf der schweren Fläche {i,c} durch p lässt sich D.2 erneut anwenden, dieses Mal mit c als innerer Richtung. Das erzwingt deg(c)=2, Widerspruch. Daher c=c̃ und genau die drei Kanten des Dreiecks sind vorhanden. Insbesondere p=u_c.

In jeder schweren F ist jeder ihrer m Punkte ein Zentrum. Alle anderen q−m Zentren sind leer, da F∩S genau m Punkte enthält. Das beweist auch den zweiten Teil von D.3. Kein unzulässiger Übergang von einer lokalen zu einer globalen Aussage: G_p wird global definiert, k=3 gilt exakt global, und D.2 wurde für jede schwere Fläche bewiesen.

### 3.3 Für F1 benötigte Folgerung D.4

**Bestätigt (B), Z. 114, 121.** Die m belegten Zentren besetzen alle A- und B'-Werte. Alle übrigen Zentren liegen daher in A^c×(B')^c; es gibt mindestens eines, da C2 m≤(q+1)/2<q für q≥2 liefert (bei q=2 ist m≥2 bereits unmöglich). Sei u_c ein solches Zentrum. Die beiden Schnittgeraden F∩F' und F∩F'' sind leer. Hätten F' und F'' einen gemeinsamen S-Punkt p', so enthielte sein Dreiecksgraph die beiden Kanten {i,c},{j,c} und nach D.3 auch {i,j}. Die zugehörige schwere {i,j}-Fläche liegt in Q_c(F); wegen h_Q=1 muss sie F selbst sein. Das widerspricht der Leere der Schnittgeraden. Damit sind die drei S-Teilmengen paarweise disjunkt. Es gilt `3m≤q+m−1`, also `m≤(q−1)/2`. Der stärkere F1-Deckel für k=3 ist vollständig hergeleitet.

## 4. Teilbarkeit und F1

### 4.1 Herleitung der Bedingungen

**Urteil: bestätigt (B), Z. 45–52 und 165–168.** Je Orientierung gibt es B Flächen, insgesamt N Punkte, daher ist die Zahl schwerer Flächen H₁=d/(m−1) eine nichtnegative ganze Zahl. Die Punkt-Flächen-Inzidenzen liefern `kN=JmH₁`, also `k(m−1)(B+d)=Jmd`. Ausmultiplizieren liefert

`d[Jm−k(m−1)]=k(m−1)B`.

Sei `D₀=Jm−k(m−1)`. Dann `H₁ D₀=kB=kq^q`. Wegen d>0 (Bilanz) und k>0 ist D₀>0. Also D₀ teilt kq^q.

Die bereits in GEGENLESE_LEMMA_Z §4.1 bestätigte Bilanz ist

`k(m−1)(B+d)=(q−1)B+(q²+q−1)d+n₀`.

Subtrahiere `(q−1)(B+d)`: `k(m−1)=q−1+(q²d+n₀)/N>q−1`. Wegen `d/N=k(m−1)/(Jm)` folgt

`n₀/N=k(m−1)(1−q²/(Jm))−(q−1)≥0`.

Daraus exakt und ohne Gleitkomma:

`k(m−1)(Jm−q²)≥(q−1)Jm`.

Alle vier in F1 benutzten notwendigen Bedingungen (strikte Untergrenze, oberer Deckel C2 bzw. D.4, n₀≥0, Teilbarkeit) sind damit bewiesen. Sie sind nicht hinreichend; keine weiteren Filter in F1 eingefügt.

### 4.2 (a) Primzahlausschluss für alle q≥2k²

**Bestätigt (B), nicht nur rechnerisch.** Für Primzahl q muss D₀=q^e r mit r|k und e≥0 gelten, da D₀|kq^q und q≥2k²>k. Mit m≤q gilt `D₀<Jm≤Jq<q³` für q≥4. Also e≤2 und `D₀≤kq²`.

Andererseits ist J−k>0 und m−1>(q−1)/k, also `D₀=m(J−k)+k>(q−1)(J−k)/k`. Es gilt

`(q−1)(J−k)=q³/2+q²−q/2−1−kq+k`.

Für q≥2k² und k≥3 ist q³/2≥k²q² sowie q²−q/2−1−kq+k>0 (schon q≥2k²>k+1). Damit `D₀>kq²`, Widerspruch. Der Beweis gilt für alle k≥3, nicht nur bis 8. Er benutzt die exakte Regelmäßigkeit der Kandidatenstruktur; für schwankende m und k folgt kein entsprechender Satz.

### 4.3 Vollständige F1-Rechnung

Für jedes k=3,…,8 und q=2,…,100000 wurden alle m gesucht, die die vier Bedingungen aus §4.1 erfüllen. Verfahren: Primfaktorzerlegung von q und k per Sieb kleinster Primfaktoren. Enumeriere die positiven Teiler D von kq^q bis `D_max=(J−k)m_max+k`, mit den exakten Exponentengrenzen `q v_p(q)+v_p(k)`. Über die Kongruenz `D≡k mod (J−k)` rekonstruiere m eindeutig; filtere das exakte Fenster und die n₀-Ungleichung. Untere Grenze `m_min=max(2,floor((q−1)/k)+2)`, oberer ganzzahliger Deckel `floor((q+1)/2)` bzw. `floor((q−1)/2)` bei k=3. Leere Fenster werden übersprungen; für nichtleere Fenster gilt J−k>0 im Suchbereich. Der Teilersuchbaum ist erschöpfend, da er jede zulässige Exponentenkombination genau einmal durchläuft und nur Zweige oberhalb D_max kappt. D_max<10^15, Multiplikation der Faktoren nur nach Prüfung `d≤hi/p`; die n₀-Ungleichung benutzt 128-Bit-Ganzzahlen (Produkte <10^21). Keine Potenz q^q wird ausgeschrieben. Unabhängige direkte m-Schleife für alle q≤1000 und alle k bestätigt exakt dieselben Listen; zusätzlich Python-Modularpotenzen für sämtliche gefundenen Paare und alle kleinen k=3-Fensterwerte.

| k | Anzahl Paare | vollständige Liste (q,m) |
|---:|---:|---|
| 3 | 0 | – |
| 4 | 1 | (30,13) |
| 5 | 2 | (3,2), (114,35) |
| 6 | 2 | (6,3), (2280,822) |
| 7 | 2 | (140,42), (7196,2100) |
| 8 | 3 | (3,2), (9,5), (15,5) |

**(a)** Kein Treffer mit q prim und q≥2k², im Einklang mit dem Handbeweis. **(b)** 𝔓₃ ist für q≤25 ausgeschlossen. Die unabhängige Python-Ausgabe enthält alle zehn Kandidaten vor Teilbarkeit für q≤25 und ihre sämtlich von null verschiedenen Reste. Die Primfälle q=19 und 23 (bei q=23 zwei m-Werte) sind damit ebenfalls ausdrücklich gerechnet. **(c)** Für k=3 bleiben überhaupt keine Paare bis 100000; jede der sechs ausgegebenen Größenordnungsgruppen hat Anzahl 0. Tatsächlich gilt damit als endliches, rechnergestütztes Resultat: keine 𝔓₃ für 2≤q≤100000. Keine Behauptung über größere zusammengesetzte q.

**Wichtige Korrektur der Interpretation in Z. 170:** Eine leere oder endliche Liste aus einer endlichen Suche beweist niemals allein, dass es keine weiteren Treffer oberhalb der Suchgrenze gibt. Ein globaler Ausschluss erfordert eine unabhängige universelle Schranke oder eine vollständige arithmetische Klassifikation. Z. 170 ist daher, falls als unbeschränkte Schlussfolgerung gemeint, nicht gerechtfertigt. F1 selbst ist bestätigt. Die verbleibenden zehn Paare sind nur Kandidaten der vier F1-Filter; sie sind keine Arrays und müssen nicht einmal alle anderen notwendigen Bedingungen erfüllen. Das allgemeine Lemma Z und der Fall schwankender Flächengrößen bleiben offen.

## 5. Freiwilliger lokaler Rechentest: VIERWÜRFEL-Zeugen

Alle acht Wortlisten aus §2.7 wurden erneut direkt geprüft: L1–L4 (alle Flächen nichtleer, Geradeneinfachheit, Größen 1 oder m, jeder leere Punkt höchstens zwei belegte Geraden), alle Geraden, alle schweren Flächen und alle 3-Würfel, ohne SAT. Die lokale Dimension r=4 ist nicht q+2. Es gelten daher die folgenden präzisen lokalen Fassungen.

- C1 für belegte Geraden bleibt unverändert. Für leere Geraden ist der Mindestverbrauch r−1 statt q+1, also `(m−1)D≤2q−(r−1)`. Eine einheitliche lokale Obergrenze ist `K_loc=min(r−1,floor((2q−r+1)/(m−1)))` bei r≤q+2; sie kann über dem globalen K liegen.
- C2: Es gibt r−2 äußere Richtungen, somit ` (r−2)(q−1)+(m−1)Σ_c(h_c−1)≤2q(q−m)`. Die Kapazität selbst bleibt unverändert. Der Code prüft zusätzlich jede einzelne Projektionsposition gegen 0,1 oder 2 freie Richtungen.
- Moment: Die erste Identität `Σ_ℓ D(D−1)=6Σ_Q h_Q²` bleibt unverändert. Dagegen gilt `Σ_ℓ D=2qH` und `(r−2)H=3Σ_Q h_Q`, also `Σ_ℓ D=6q/(r−2) Σ_Q h_Q`. Daraus lokal `Σ_Q h_Q²≤(K_loc−1)q/(r−2) Σ_Q h_Q`; für r=4 prüft der Code exakt `2Σh_Q²≤(K_loc−1)qΣh_Q`. Der Faktor q/(r−2) ist unabdingbar. Das unmodifizierte globale Moment gilt erst bei r=q+2.

| q | m | N | max D leer / belegt | Σh | Σh² | C1/C2/lokales Moment |
|---:|---:|---:|---:|---:|---:|---|
|4|2|16|0 / 0|0|0|OK (C2 leer)|
|4|2|32|3 / 3|64|256|OK|
|5|2|25|0 / 0|0|0|OK (C2 leer)|
|5|2|50|3 / 3|100|500|OK|
|6|2|37|3 / 3|4|4|OK|
|6|2|72|3 / 3|144|864|OK|
|6|3|40|2 / 2|8|8|OK|
|6|3|48|3 / 2|24|30|OK|

Der 32er-Zeuge bestätigt insbesondere Fables Bedarf 12 bei Kapazität 16 (Z. 185). Der 48er-Zeuge q=6,m=3 zeigt max D=3 auf leeren Geraden, aber max D=2 auf belegten. Das ist **kein** Gegenbeispiel zur globalen C1, sondern demonstriert den zusätzlichen Verbrauch der q+1 statt drei Flächen bei globaler Dimension. Der q=4,m=2,N=32-Zeuge widerlegt die unveränderte globale Momentformel im lokalen Kontext (256>2·64), nicht ihre globale Version. Die richtig lokalisierte Formel ist dort scharf (2·256=2·4·64). Die lokalen Zeugen dürfen nicht als 𝔓_k-Arrays interpretiert werden.

## 6. Abnahmetabelle und Abschluss

| Stelle | Urteil | Belegart-Vorschlag |
|---|---|---|
| C1 leere und belegte Geraden, K≤k−1 | bestätigt | B |
| C2 Schritt 3, Flächenfassung, m≤(q+1)/2 | bestätigt | B |
| Altes allgemeines m≤q/2 bei ungeradem q | durch C2 allein nicht bewiesen; Randlage bleibt | Skizze/offen für k≥4 |
| Ausschluss k=2 | bestätigt | B |
| Globales Würfelmoment, D.1 | bestätigt | B |
| D.2 Zentrumspermutation | bestätigt | B |
| D.3 Dreieck und m belegte Zentren | bestätigt | B |
| D.4, m≤(q−1)/2 für k=3 (F1-Voraussetzung) | bestätigt | B |
| Teilbarkeitsbilanz und alle F1-Filter | bestätigt | B |
| Primzahlen q≥2k² | bestätigt | B |
| 𝔓₃ für q≤25 bzw. q≤100000 | ausgeschlossen; vollständige exakte Rechnung | B (rechnergestützt, Code/Rohdaten) |
| F1: Kandidatenlisten k=3,…,8 | bestätigt | B (rechnergestützt, nur notwendige Bedingungen) |
| Z. 170, unbeschränkter Ausschluss aus endlicher Suche | Schluss unzulässig ohne zusätzliche Schranke | offen (Schluss falsch, Behauptung nicht widerlegt) |
| Lokale C1/C2/Moment-Fassung und acht Zeugen | bestätigt mit Dimensionsfaktor | B |

Abbruchregel eingehalten: vier verlangte tragende Stellen, ihre unmittelbar notwendigen Abhängigkeiten und F1, optionaler lokaler Rechentest. Kein Versuch, F2 zu lösen oder die arithmetische Suche oberhalb q=100000 fortzusetzen. Keine Aussage zu den nicht beauftragten übrigen Teilsätzen als vollständig gegengelesen. Insbesondere kein globaler Ausschluss für beliebige zusammengesetzte q und keine Robustheitsbehauptung.

## Anhang: Code und unveränderte Rohausgaben

Reproduktion im Begleitordner:

```sh
g++ -O3 -std=c++17 f1.cpp -o f1
./f1 > f1_raw.txt
python f1_small.py > f1_small_raw.txt
python local.py > local_raw.txt 2>&1
```

C++17 mit GNU-128-Bit-Ganzzahlen, Python-Standardbibliothek. Die initiale Kompilierung scheiterte am Namen `divides` (Kollision mit `std::divides`); vor der erfolgreichen Rechnung wurde dieser umbenannt und die n₀-Ungleichung mit 128 Bit abgesichert. Kein Rechenergebnis aus dem fehlgeschlagenen Kompilierschritt. Die erste lokale Probe scheiterte an einem Abschreibfehler (`2313` statt `2310` im q=4,N=32-Zeugen). Der Quelltext wurde am fixierten Commit nochmals gezielt gelesen und das Wort korrigiert; die ursprüngliche Fehlermeldung wurde unverändert aufgehoben und liegt ebenfalls bei. Die fehlerhafte lokale Codeversion unterscheidet sich genau durch dieses Wort und ist separat beigefügt. Die abschließenden Rohdateien wurden direkt aus den Programmen umgeleitet und nicht redigiert. Die erste erfolgreiche F1-Probe gab nur die Liste für k=3 aus; die abschließende Ausgabe ergänzt die vollständigen Listen für die übrigen k, ohne den Suchalgorithmus zu ändern.

### `f1.cpp`

```cpp
#include <iostream>
#include <vector>
#include <map>
#include <cassert>
#include <algorithm>
using namespace std;
using I=long long;
using P=pair<int,int>;
const int Q=100000;
vector<int> spf(Q+1);
vector<P> factor(int x){vector<P> f;while(x>1){int p=spf[x],e=0;do{x/=p;++e;}while(x%p==0);f.push_back({p,e});}return f;}
I J(int q){return I(q+1)*(q+2)/2;}
bool window(int q,int k,I m){I j=J(q);return m>=2 && m<=(q+(k==3?-1:1))/2 && k*(m-1)>q-1 && (__int128)k*(m-1)*(j*m-I(q)*q)>=(__int128)(q-1)*j*m;}
bool divides_kq(I d,int q,int k){for(auto [p,e]:factor(q)){int a=e*q;while(d%p==0 && a){d/=p;--a;}}return k%d==0;}
void enumerate(const vector<P>& f,int at,I d,I hi,I lo,I step,int k,int q,vector<int>& ms){if(at==(int)f.size()){if(d>=lo && (d-k)%step==0){I m=(d-k)/step;if(window(q,k,m)){assert(divides_kq(d,q,k));ms.push_back(int(m));}}return;}auto [p,e]=f[at];for(int i=0;;++i){enumerate(f,at+1,d,hi,lo,step,k,q,ms);if(i==e||d>hi/p)break;d*=p;}}
int main(){for(int i=2;i<=Q;++i)if(!spf[i])for(int j=i;j<=Q;j+=i)if(!spf[j])spf[j]=i;
cout<<"F1 exact: q=2..100000, k=3..8; independent direct m-loop through q=1000\n";
for(int k=3;k<=8;++k){I total=0, nq=0, primebad=0, small=0;map<int,I> bins;vector<P> candidates;int qmax=0;for(int q=2;q<=Q;++q){I j=J(q),step=j-k;int upper=(q+(k==3?-1:1))/2,lower=max(2,(q-1)/k+2);vector<int> ms;if(step>0 && lower<=upper){map<int,int> f;for(auto [p,e]:factor(q))f[p]+=q*e;for(auto [p,e]:factor(k))f[p]+=e;vector<P> ff(f.begin(),f.end());enumerate(ff,0,1,step*upper+k,step*lower+k,step,k,q,ms);sort(ms.begin(),ms.end());assert(adjacent_find(ms.begin(),ms.end())==ms.end());}
if(q<=1000){vector<int> brute;for(int m=2;m<=upper;++m)if(window(q,k,m)&&divides_kq(j*m-k*(m-1),q,k))brute.push_back(m);assert(brute==ms);}
if(!ms.empty()){++nq;qmax=q;}for(int m:ms){++total;int b=1;while(b<=q/10)b*=10;++bins[b];if(spf[q]==q&&q>=2*k*k)++primebad;if(q<=25)++small;candidates.push_back({q,m});}}
cout<<"k="<<k<<" pairs="<<total<<" distinct_q="<<nq<<" largest_q="<<qmax<<" prime_q_ge_2k2_pairs="<<primebad<<" q_le_25_pairs="<<small<<" bins:";for(int b=1;b<=Q;b*=10)cout<<" "<<b<<":"<<bins[b];cout<<"\n";
{cout<<"k="<<k<<" all pairs:";for(auto [q,m]:candidates)cout<<" ("<<q<<","<<m<<")";cout<<"\n";}}
cout<<"Direct cross-check q<=1000 passed for all k.\n";
}
```

### `f1_raw.txt`

```text
F1 exact: q=2..100000, k=3..8; independent direct m-loop through q=1000
k=3 pairs=0 distinct_q=0 largest_q=0 prime_q_ge_2k2_pairs=0 q_le_25_pairs=0 bins: 1:0 10:0 100:0 1000:0 10000:0 100000:0
k=3 all pairs:
k=4 pairs=1 distinct_q=1 largest_q=30 prime_q_ge_2k2_pairs=0 q_le_25_pairs=0 bins: 1:0 10:1 100:0 1000:0 10000:0 100000:0
k=4 all pairs: (30,13)
k=5 pairs=2 distinct_q=2 largest_q=114 prime_q_ge_2k2_pairs=0 q_le_25_pairs=1 bins: 1:1 10:0 100:1 1000:0 10000:0 100000:0
k=5 all pairs: (3,2) (114,35)
k=6 pairs=2 distinct_q=2 largest_q=2280 prime_q_ge_2k2_pairs=0 q_le_25_pairs=1 bins: 1:1 10:0 100:0 1000:1 10000:0 100000:0
k=6 all pairs: (6,3) (2280,822)
k=7 pairs=2 distinct_q=2 largest_q=7196 prime_q_ge_2k2_pairs=0 q_le_25_pairs=0 bins: 1:0 10:0 100:1 1000:1 10000:0 100000:0
k=7 all pairs: (140,42) (7196,2100)
k=8 pairs=3 distinct_q=3 largest_q=15 prime_q_ge_2k2_pairs=0 q_le_25_pairs=3 bins: 1:2 10:1 100:0 1000:0 10000:0 100000:0
k=8 all pairs: (3,2) (9,5) (15,5)
Direct cross-check q<=1000 passed for all k.
```

### `f1_small.py`

```python
# Independent Python integer check of the short k=3 window and all surviving pairs.
import re
from pathlib import Path
print('k=3, q=2..25, window before divisibility:')
for q in range(2,26):
    J=(q+1)*(q+2)//2
    for m in range(2,(q-1)//2+1):
        if 3*(m-1)>q-1 and 3*(m-1)*(J*m-q*q)>=(q-1)*J*m:
            D=J*m-3*(m-1)
            print(q,m,D,(3*pow(q,q,D))%D)
print('Independent modular exponentiation for every reported survivor:')
for line in Path(__file__).with_name('f1_raw.txt').read_text().splitlines():
    if 'all pairs:' not in line: continue
    k=int(line.split()[0].split('=')[1])
    for q,m in map(lambda p:map(int,p),re.findall(r'\((\d+),(\d+)\)',line)):
        J=(q+1)*(q+2)//2; D=J*m-k*(m-1)
        residue=k*pow(q,q,D)%D
        assert k*(m-1)>q-1 and m<=(q+(-1 if k==3 else 1))//2
        assert k*(m-1)*(J*m-q*q)>=(q-1)*J*m and residue==0
        print(k,q,m,D,residue)
```

### `f1_small_raw.txt`

```text
k=3, q=2..25, window before divisibility:
17 8 1347 1221
19 9 1866 447
20 9 2055 1710
21 10 2503 1147
22 10 2733 213
23 10 2973 660
23 11 3270 321
24 11 3545 3248
25 11 3831 3630
25 12 4179 369
Independent modular exponentiation for every reported survivor:
4 30 13 6400 0
5 3 2 15 0
5 114 35 233280 0
6 6 3 72 0
6 2280 822 2139349536 0
7 140 42 420175 0
7 7196 2100 54394191607 0
8 3 2 12 0
8 9 5 243 0
8 15 5 648 0
```

### `local.py`

```python
from itertools import combinations, product
from collections import Counter
from math import comb

# Transcribed from VIERWUERFEL §2.7 at the fixed commit.
W = [
(4,2,16,'0000 0112 0223 0331 1011 1103 1232 1320 2022 2130 2201 2313 3033 3121 3210 3302'),
(4,2,32,'0000 0031 0110 0121 0212 0223 0302 0333 1011 1020 1101 1130 1203 1232 1313 1322 2012 2023 2102 2133 2200 2231 2310 2321 3003 3032 3113 3122 3211 3220 3301 3330'),
(5,2,25,'0000 0112 0224 0331 0443 1011 1123 1230 1342 1404 2022 2134 2241 2303 2410 3033 3140 3202 3314 3421 4044 4101 4213 4320 4432'),
(5,2,50,'0000 0013 0112 0120 0224 0232 0331 0344 0401 0443 1011 1024 1123 1131 1230 1243 1300 1342 1404 1412 2022 2030 2134 2142 2204 2241 2303 2311 2410 2423 3033 3041 3103 3140 3202 3210 3314 3322 3421 3434 4002 4044 4101 4114 4213 4221 4320 4333 4432 4440'),
(6,2,37,'0012 0051 0143 0204 0320 0405 0530 1000 1111 1222 1333 1444 1555 2025 2100 2213 2354 2432 2541 3003 3135 3250 3342 3421 3514 4034 4152 4245 4301 4410 4523 5040 5124 5231 5315 5453 5502'),
(6,2,72,'0003 0010 0145 0152 0224 0251 0333 0340 0415 0422 0501 0534 1021 1044 1103 1120 1215 1242 1311 1354 1430 1453 1505 1532 2002 2035 2114 2141 2213 2250 2325 2352 2404 2431 2523 2540 3030 3043 3112 3125 3204 3231 3300 3313 3442 3455 3521 3554 4014 4051 4133 4150 4202 4235 4324 4341 4400 4423 4512 4545 5022 5055 5101 5134 5220 5243 5305 5332 5411 5444 5510 5553'),
(6,3,40,'0012 0030 0054 0120 0205 0343 0401 0500 1021 1103 1131 1145 1211 1310 1452 1514 2001 2110 2222 2355 2444 2533 3013 3102 3240 3324 3435 3551 4041 4104 4253 4332 4410 4525 5015 5150 5234 5301 5423 5542'),
(6,3,48,'0000 0011 0022 0103 0255 0334 0404 0544 1024 1110 1133 1155 1200 1321 1420 1542 2052 2141 2213 2221 2234 2300 2451 2555 3054 3132 3202 3315 3412 3513 3521 3540 4013 4025 4050 4134 4205 4342 4435 4531 5014 5030 5042 5123 5245 5353 5443 5501')]

def check(q,m,n,words):
    S = {tuple(map(int,w)) for w in words.split()}
    assert len(S)==n and all(len(p)==4 and max(p)<q for p in S)
    R = set(range(4)); pairs=list(combinations(range(4),2)); triples=list(combinations(range(4),3))
    def key(p,free): return tuple(p[i] for i in sorted(R-set(free)))
    def counts(free): return Counter(key(p,free) for p in S)
    lines={a:counts((a,)) for a in R}
    planes={a:counts(a) for a in pairs}
    assert all(max(c.values())<=1 for c in lines.values())
    assert all(len(c)==q*q and set(c.values())<={1,m} for c in planes.values())
    assert all(sum(key(p,(a,)) in lines[a] for a in R)<=2 for p in product(range(q),repeat=4) if p not in S)
    allD=[]; maxD=[0,0]; slack=[None,None]
    for a in sorted(R):
        for vals in product(range(q),repeat=3):
            x=list(vals); x.insert(a,0); x=tuple(x)
            occupied=int(vals in lines[a]); D=sum(planes[tuple(sorted((a,b)))][key(x,(a,b))]==m for b in R-{a})
            allD.append(D); maxD[occupied]=max(maxD[occupied],D)
            s=(q-1 if occupied else 2*q-3)-(m-1)*D
            assert s>=0; slack[occupied]=s if slack[occupied] is None else min(slack[occupied],s)
    H=sum(sum(v==m for v in c.values()) for c in planes.values())
    hs=[]; hmap={}
    for T in triples:
        for z,N in sorted(counts(T).items()):
            h,rem=divmod(N-q,m-1); assert h>=0 and rem==0
            # Independently count heavy planes of each of the three orientations.
            a=next(iter(R-set(T))); x=[0]*4;x[a]=z[0]
            for P in combinations(T,2):
                b=next(iter(set(T)-set(P)))
                hh=0
                for v in range(q):
                    x[b]=v; hh+=planes[P][key(x,P)]==m
                assert hh==h
            hs.append(h); hmap[(T,z)]=h
    c2slack=[]; maxneed=0
    for P in pairs:
        for z,N in sorted(planes[P].items()):
            if N!=m: continue
            F=[p for p in S if key(p,P)==z]; i,j=P
            A={p[i] for p in F}; B={p[j] for p in F}; assert len(A)==len(B)==m
            need=0; positions=Counter(); hsum=0
            for c in sorted(R-set(P)):
                T=tuple(sorted((*P,c))); h=hmap[T,key(F[0],T)]; hsum+=h-1
                for y in S:
                    if key(y,T)==key(F[0],T) and key(y,P)!=z:
                        need+=1; positions[y[i],y[j]]+=1
            for (u,v),cnt in positions.items(): assert cnt<=2-int(u in A)-int(v in B)
            assert need==2*(q-1)+(m-1)*hsum
            capacity=2*q*(q-m); assert need<=capacity
            c2slack.append(capacity-need);maxneed=max(maxneed,need)
    Kloc=min(3,(2*q-3)//(m-1)); L=sum(h*h for h in hs); U=sum(hs)
    assert sum(allD)==2*q*H==3*q*U
    assert sum(d*(d-1) for d in allD)==6*L
    assert 2*L<=(Kloc-1)*q*U
    print(f'q={q} m={m} N={n}: L1-L4 OK; H={H}; maxD(empty,occupied)={maxD}; minC1slack={slack}; Kloc={Kloc}')
    print(f'  C2 heavy={len(c2slack)} maxneed={maxneed} cap={2*q*(q-m)} minslack={min(c2slack) if c2slack else "n/a"}; h histogram={dict(sorted(Counter(hs).items()))}')
    print(f'  moment: sumD={sum(allD)} sumD(D-1)={sum(d*(d-1) for d in allD)} sumh={U} sumh2={L}; 2sumh2={2*L} <= {(Kloc-1)*q*U}')

for w in W: check(*w)
```

### `local_raw.txt`

```text
q=4 m=2 N=16: L1-L4 OK; H=0; maxD(empty,occupied)=[0, 0]; minC1slack=[5, 3]; Kloc=3
  C2 heavy=0 maxneed=0 cap=16 minslack=n/a; h histogram={0: 16}
  moment: sumD=0 sumD(D-1)=0 sumh=0 sumh2=0; 2sumh2=0 <= 0
q=4 m=2 N=32: L1-L4 OK; H=96; maxD(empty,occupied)=[3, 3]; minC1slack=[2, 0]; Kloc=3
  C2 heavy=96 maxneed=12 cap=16 minslack=4; h histogram={4: 16}
  moment: sumD=768 sumD(D-1)=1536 sumh=64 sumh2=256; 2sumh2=512 <= 512
q=5 m=2 N=25: L1-L4 OK; H=0; maxD(empty,occupied)=[0, 0]; minC1slack=[7, 4]; Kloc=3
  C2 heavy=0 maxneed=0 cap=30 minslack=n/a; h histogram={0: 20}
  moment: sumD=0 sumD(D-1)=0 sumh=0 sumh2=0; 2sumh2=0 <= 0
q=5 m=2 N=50: L1-L4 OK; H=150; maxD(empty,occupied)=[3, 3]; minC1slack=[4, 1]; Kloc=3
  C2 heavy=150 maxneed=16 cap=30 minslack=14; h histogram={5: 20}
  moment: sumD=1500 sumD(D-1)=3000 sumh=100 sumh2=500; 2sumh2=1000 <= 1000
q=6 m=2 N=37: L1-L4 OK; H=6; maxD(empty,occupied)=[3, 3]; minC1slack=[6, 2]; Kloc=3
  C2 heavy=6 maxneed=10 cap=48 minslack=38; h histogram={0: 20, 1: 4}
  moment: sumD=72 sumD(D-1)=24 sumh=4 sumh2=4; 2sumh2=8 <= 48
q=6 m=2 N=72: L1-L4 OK; H=216; maxD(empty,occupied)=[3, 3]; minC1slack=[6, 2]; Kloc=3
  C2 heavy=216 maxneed=20 cap=48 minslack=28; h histogram={6: 24}
  moment: sumD=2592 sumD(D-1)=5184 sumh=144 sumh2=864; 2sumh2=1728 <= 1728
q=6 m=3 N=40: L1-L4 OK; H=12; maxD(empty,occupied)=[2, 2]; minC1slack=[5, 1]; Kloc=3
  C2 heavy=12 maxneed=10 cap=36 minslack=26; h histogram={0: 16, 1: 8}
  moment: sumD=144 sumD(D-1)=48 sumh=8 sumh2=8; 2sumh2=16 <= 96
q=6 m=3 N=48: L1-L4 OK; H=36; maxD(empty,occupied)=[3, 2]; minC1slack=[3, 1]; Kloc=3
  C2 heavy=36 maxneed=14 cap=36 minslack=22; h histogram={0: 2, 1: 21, 3: 1}
  moment: sumD=432 sumD(D-1)=180 sumh=24 sumh2=30; 2sumh2=60 <= 288
```

### `local_transcription_error_raw.txt`

```text
q=4 m=2 N=16: L1-L4 OK; H=0; maxD(empty,occupied)=[0, 0]; minC1slack=[5, 3]; Kloc=3
  C2 heavy=0 maxneed=0 cap=16 minslack=n/a; h histogram={0: 16}
  moment: sumD=0 sumD(D-1)=0 sumh=0 sumh2=0; 2sumh2=0 <= 0
Traceback (most recent call last):
  File "/mnt/data/teilperm/local.py", line 73, in <module>
    for w in W: check(*w)
                ~~~~~^^^^
  File "/mnt/data/teilperm/local.py", line 24, in check
    assert all(max(c.values())<=1 for c in lines.values())
           ~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
AssertionError
```
