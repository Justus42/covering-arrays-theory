# Gegenlese K4L (ChatGPT)

**Urteil:** K4′, Hyperebenen-Lemma, FA und FA⁺ sind richtig. Die exakte quadratische Reformulierung in §2.1 ist ebenfalls richtig; die anschließende Mittelwertbehauptung ist falsch (bereits W34 widerlegt sie). Auch das unqualifizierte Verbot von Belegungen m_F ≤ 2 ist falsch; ein eigenes, direkt geprüftes FB1-Beispiel bei q=3 widerlegt es. Beide Fehler lassen sich lokal korrigieren, ohne die Hauptsätze oder ihre asymptotischen Ordnungen zu ändern. Keine allgemeine Verbesserung der Wachstumsordnung von μ(q) wird behauptet.

## Lesestand und Verfahren

Repo `Justus42/covering-arrays-theory`, `main @ cfb76ac703b99c819c6ea795b0738202b3b3f92c` ([Commit](https://github.com/Justus42/covering-arrays-theory/commit/cfb76ac703b99c819c6ea795b0738202b3b3f92c)). Gelesen: `docs/fernziel/AUFTRAG_CHATGPT_GEGENLESE_K4L.md` und die dort genannten sechs Dateien (bei KORANG-S4 die verlangten §§1, 3.2). Alle Repo-Abrufe an diesem Commit. Nur lesend, ein Durchgang, vier Teilfragen in Reihenfolge; Literaturprüfung nur für die zwei verlangten Zitate. Der Code prüft die Belege direkt über Nebenklassen, keine neue allgemeine Forschung. Die W34-Koordinaten stehen nicht in der vorgegebenen Lesebasis; daher ist hierfür nur die Aggregatkontrolle unabhängig nachgerechnet, während W35 aus KORANG4_SUCHE.md punktweise geprüft wird. Die q=4-Suchwerte sind keine Optimalitätszertifikate. Eigene MILP-Läufe dienen zur Gewinnung von Zeugen, deren Zulässigkeit anschließend durch Mengenoperationen überprüft wird; keine neue globale Suche.

Notation wie bei Fable: V=F_q^4, n=q+2, J=binom(n,2), M=q²+δ, δ=δ₄, L_i=F_q λ_i, U_ij=L_i+L_j, D_i=W+L_i, h(x)=#{i:x∈D_i}; W trifft jede Nebenklasse jedes U_ij. Für unabhängige Paare gilt m_F≥1, Σ_F(m_F−1)=δ.

## 1. K4′ (§1.1)

**Richtig.**

1. Für jede nichtverschwindende Spalte sind die L_i-Nebenklassen disjunkt und haben q Punkte. Ihre Anzahl, sofern belegt, ist M−e_i. Somit |D_i|=q(M−e_i) exakt. Doppelzählung liefert Σ_x h(x)=qnM−qE₁. Für x∈W gilt h(x)=n, also

   Σ_{x∉W}(h(x)−1) = qnM−qE₁−q⁴−(n−1)M = (q²+q−1)M−q⁴−qE₁ = q²(q−1)+(q²+q−1)δ−qE₁.

   Alle Koeffizienten stimmen.

2. Die Identität binom(h,2)−(h−1)=(h−1)(h−2)/2 gilt für jedes ganzzahlige h≥0. Insbesondere ergibt h=0 rechts 1, h=1,2 rechts 0. Bei unabhängigen Paaren schneiden sich die belegten L_i- und L_j-Geraden in einer U_ij-Nebenklasse F in genau a_F b_F verschiedenen Punkten, einschließlich aller m_F Punkte von W∩F. Daher ist Σ_{x∉W} binom(h(x),2)=Σ_{i<j,F}(a_F b_F−m_F) exakt. Kein Punkt wird für dasselbe Paar doppelt gezählt.

3. Setze lokal u=m_F−a_F, v=m_F−b_F. Aus m_F≥1 und a_F,b_F≥1 folgt 0≤u,v≤m_F−1. Also uv≤(m_F−1)u≤(m_F−1)(u+v). Damit ab≤m_F²−u−v. Für ein festes i,j partitionieren die F auch sämtliche belegten L_i-Geraden: Σ_F u=M−#{belegte L_i-Geraden}=e_i, unabhängig von j. Ebenso Σ_F v=e_j. In Σ_{i<j}(e_i+e_j) erscheint jedes e_i genau n−1=q+1 Mal. Somit Σ(a_F b_F−m_F)≤X₂−(q+1)E₁. Die Benennung lokaler und globaler e sollte in einer Publikationsfassung auseinandergehalten werden; inhaltlich keine Lücke.

4. Schreibe A=q²(q−1)+(q²+q−1)δ und B=Σ_{x∉W}binom(h(x)−1,2)≥0. Schritte 1–3 geben A−qE₁+B≤X₂−(q+1)E₁, also X₂≥A+E₁+B. Pro Paar gilt X_ij=Σ_F[(m_F−1)²+(m_F−1)]≤δ²+δ. Gruppierung gleicher U_ij liefert genau das Gewicht binom(r_σ,2) und Σ_σ binom(r_σ,2)=J (die Spaltenpunkte sind hier paarweise verschieden). Somit A≤Jδ(δ+1). Die positive Wurzel der quadratischen Ungleichung hat die Entwicklung √(2q)+1/2+O(q^(−1/2)); die angegebene asymptotische Untergrenze folgt. Alle sechs tabellierten Ganzzahlschranken stimmen mit dem eigenen Code überein.

**Abhängige Paare:** Die gewichtete Bilanz mit den zweidimensionalen Sekanten wird nur im unabhängigen Fall beansprucht. Die Schlussungleichung A≤Jδ(δ+1) gilt auch sonst: Rang ≤1 erzwingt M≥q³ und damit δ≥q²(q−1). Folglich A≤(q²+q)δ, und J(δ+1)≥q²+q für q≥3. Bei zwei Nullspalten folgt sogar W=V. Damit ist der allgemeine Schluss korrekt; die stärkere Bilanz selbst darf nicht ohne Anpassung auf abhängige Paare ausgedehnt werden.

**Kontrollen:** Für W34 ergibt das bereitgestellte Aggregat A+E₁+B=100+261+0+113=474=X₂. Das ist keine neue Rekonstruktion des W34. Der eigene Code prüft W35 direkt: X₂=518, E₁=1, B=121, rechte Seite 512. Die unabhängigen q=3-Zeugen prüfen alle lokalen Gleichungen und Ungleichungen; bei FB1 mit M=11 wird die Schlussungleichung mit Gleichheit erreicht. Also ist K4′ bei q=3 scharf, und q=5 liefert allgemein M≥28.

**Randbemerkung zu §1.2:** Die L-Vermutung bleibt offen; das bloße Entfernen der Paargewichte ist nicht gerechtfertigt. Der dortige Satz über zwei Punkte und r Richtungen muss allerdings „bis zu r(r−1)“ heißen, mit Gleichheit wenn die Differenz der zwei Punkte keiner der r Richtungen angehört. Beispiel für das falsch unqualifizierte „genau“: zwei Punkte in derselben L_i-Geraden bei r=2; a=1,b=2,m=2, daher ab−m=0 statt 2. Das berührt die gewichtete Bilanz nicht. Für FA folgt die ursprünglich vermutete L-Ungleichung aus δ≥q, indem man L=2q+2 einsetzt.

## 2. Hyperebenen-Lemma und FA (§§1.3–1.4)

### Hyperebenen-Lemma

**Richtig.** H ist dreidimensional und enthält mindestens zwei verschiedene Spaltenpunkte. Jedes H+x zerfällt in q Nebenklassen eines von diesen Punkten erzeugten U_ij. Jede wird getroffen, also |W∩(H+x)|≥q. Bei Gleichheit ist W∩(H+x) transversal zu *jedem* zweidimensionalen U_ij⊂H: q Punkte, q getroffene Nebenklassen. Die Differenz zweier verschiedener Punkte darf dann in keinem dieser U_ij liegen. Überdecken deren projektive Geraden P(H), ist jeder Nichtnullvektor von H in einem dieser U_ij, Widerspruch. Somit besitzt jede der q H-Nebenklassen mindestens q+1 Punkte; M≥q(q+1). Die Voraussetzung voller Sekantenüberdeckung ist wesentlich für dieses Argument. Sie ist bei FA gerade nicht automatisch erfüllt: für H=U₀+⟨e₃⟩ fehlt die Verbindungsgerade von e₃ und d₀ ohne ihre Endpunkte. Der Code bestätigt die Nichtüberdeckung in q=3,4,5. Der FA-Beweis ist daher eigenständig nötig.

### FA: Geltungsbereich und O0–O3

**Richtig im Rahmen der surjektiven Λ vom Korang 4.** Die q verschiedenen Punkte auf der projektiven Geraden spannen den zweidimensionalen Raum U₀. Da alle q+2 Spalten V aufspannen, müssen die Bilder der zwei anderen Spalten im Quotienten V/U₀ eine Basis bilden. Ihre Verbindungsgerade ist also zur ersten windschief. Dies ist keine zusätzliche Annahme gegenüber dem Auftrag, aber sollte im Satz explizit genannt werden. Ohne Surjektivität wäre die Koordinatenzerlegung nicht begründet. Falls die beiden anderen Spalten zusammen mit U₀ nur Rang ≤3 haben, ist das keine Konfiguration der hier betrachteten Korang-4-Klasse.

Damit ist V=U₀⊕⟨e₃,e₄⟩ nach Basiswahl. O0 entspricht den Nebenklassen von U₀; O1 entspricht den Nebenklassen von ⟨λ_i,e₃⟩ mit festem b und einer affinen Geraden in U₀; O2 symmetrisch; O3 den Nebenklassen von ⟨e₃,e₄⟩ mit festem u. Diese sind sämtliche Paarorientierungen. Also sind O0–O3 äquivalent zur Zulässigkeit. Σ_ab(|C_ab|−1)=δ.

**Lemma 1 richtig.** In jeder der q Richtungen gibt es q parallele, disjunkte Geraden. Deshalb muss |T|≥q, und bei |T|≤q wird jede dieser Geraden genau einmal getroffen. Zwei verschiedene Punkte von T dürfen keine der q Richtungen als Differenzrichtung haben. Die einzige verbleibende Richtung ist d₀. Für einen festen Punkt von T liegen also alle übrigen auf seiner d₀-Geraden; diese hat q Punkte und ist damit vollständig enthalten. Eigene vollständige Enumeration aller q-elementigen T bei q=3,4,5 findet genau q solche Mengen.

### Schritte 1–5

1. Jede mehrfach besetzte Zelle kostet mindestens eine Einheit δ; bei δ≤q−1 bleiben sowohl eine gute Zeile als auch eine gute Spalte. Richtig.
2. Die Vereinigung in einer guten Zeile hat höchstens q Punkte und erfüllt O1, also nach Lemma 1 genau q Punkte einer d₀-Geraden. Die q Zellwerte sind daher verschieden. Analog für gute Spalten. Am Schnitt einer guten Zeile und guten Spalte haben ihre parallelen Geraden einen gemeinsamen Punkt und sind folglich identisch. Da beide Arten vorkommen, stimmen alle guten Geraden überein: ℓ*. Richtig.
3. O3 verlangt q²−q verschiedene Punkte außerhalb ℓ*. Alle liegen in Zellen mit schlechter Zeile und schlechter Spalte. Daher q²−q≤Σ_b o_b (Summe über schlechte Zeilen). Wiederholte Punkte in verschiedenen Zeilen sind zulässig; die Ungleichung ist in der richtigen Richtung. Richtig.
4. Typ (i): z∈ℓ* fehlt in A_b. Die q D-Geraden durch z schneiden sich nur in z und treffen ℓ* jeweils nur in z. Somit sind q verschiedene Punkte außerhalb ℓ* nötig. Gute Spalten liefern keine Außenpunkte; in c schlechten Zellen liegen zusammen höchstens c+ε_b Punkte (jede gute Spaltenzelle ist singleton). Also o_b≤c+ε_b und ε_b≥q−c. Typ (ii): A_b enthält alle q Punkte von ℓ* und o_b Außenpunkte, also q+o_b≤|A_b|≤q+ε_b; ε_b≥o_b. Richtig. Die Bemerkung über q−c gute Spalten ist bei Typ (ii) nicht nötig.
5. Summation liefert q²−q≤δ+r₁c und δ≥r₁(q−c). Da r₁,c≤q−1, folgt δ≥q²−q−(q−1)²=q−1. Zusammen mit der Widerspruchsannahme erzwingt dies Gleichheit. Richtig.

### Schritt 6 (entscheidender Gleichheitsfall)

**Richtig.** Aus q²−q≤δ+r₁c≤q−1+(q−1)² folgt r₁=c=q−1, folglich r=q−1. Alle schlechten Zeilen sind Typ (i), haben ε_b≥q−c=1, und ihre Überschüsse summieren sich zu δ=q−1. Jede hat also ε_b=1 und aus q≤o_b≤c+ε_b=q folgt o_b=q. Die Außenmengen O_b haben zusammen exakt q²−q verschiedene Punkte, weil O3 alle fordert; sie sind disjunkt. Jede schlechte Zeile enthält einen Punkt der guten Spalte auf ℓ* und insgesamt q+1 Zellpunkte. Die q Außenpunkte sind verschieden, daher ist genau ein Innenpunkt vorhanden; A_b=O_b∪{z_b}. Insbesondere liegen sämtliche Punkte in ihren schlechten Spalten außerhalb ℓ*. Hier sollte der letzte Satz explizit ergänzt werden, bevor am Ende C_ab⊂m_b∩m′_a verwendet wird.

Für jeden z∈ℓ*\{z_b} müssen die q D-Geraden durch z jeweils einen der q Punkte von O_b treffen, also genau einen. Ist die Verbindungsgerade zweier O_b-Punkte nicht parallel zu d₀, muss ihr Schnitt mit ℓ* daher z_b sein. Liegen zwei O_b-Punkte auf einer solchen Geraden g durch z_b, kann ein dritter Punkt außerhalb g mit keinem der beiden eine andere Gerade durch z_b bilden; er müsste mit beiden d₀-parallel verbunden sein, unmöglich. Somit müssten alle q Außenpunkte auf g\{z_b} liegen, die nur q−1 Punkte hat. Also sind alle Differenzen d₀-parallel und O_b eine volle d₀-Gerade m_b. Das Argument gilt symmetrisch für schlechte Spalten.

Jede schlechte/schlechte Zelle ist nach O0 nichtleer, und wegen des zuvor bewiesenen einzigen Innenpunkts in der guten Spalte bzw. Zeile liegt sie in m_b∩m′_a. Parallele Geraden mit nichtleerem Schnitt sind gleich. Das erzwingt m_b=m′_a für alle schlechten a,b und damit gleiche Außenmengen für mindestens zwei schlechte Zeilen (q≥3), entgegen der Disjunktheit. Der Gleichheitsfall ist ausgeschlossen; δ≥q ist bewiesen.

**Gegenprobe:** Bei q=3 liefert der Code ein zulässiges FA-W mit 12 Punkten, daher zusammen mit dem Beweis exakt δ=3. Das FB1-W mit 11 Punkten ist kein Widerspruch: es hat nur q−1 Punkte auf der ausgezeichneten Geraden, nicht q. Bei q=4 verlangt FA M≥20 und ist mit dem gemeldeten zulässigen Wert 22 und der älteren Dualschranke 19 vereinbar. Bei q=5 verlangt FA M≥30 und ist mit W34 und W35 vereinbar. Kein neuer Optimalitätsanspruch bei q=4 oder 5. Der Code überprüft zusätzlich die lokale geometrische Aussage des Gleichheitsfalls vollständig für q=3,4,5: 6, 12, 20 Kandidaten (jeweils q(q−1)) und ausschließlich die erlaubten d₀-Geraden.

## 3. FA⁺ (§1.5)

**Richtig.** Die Literaturanwendung und alle fünf Zählschritte sind stichhaltig.

### Blockiermengen und Zitate

Ein zulässiges T trifft jede affine Gerade mit Richtung in D; die einzige fehlende Richtung ist d₀. Im projektiven Abschluss B=T∪{d₀} trifft jede projektive Gerade: die Ferngerade in d₀, die Geraden mit Richtung d₀ ebenfalls in d₀, alle anderen bereits in T. B enthält keine ganze projektive Gerade: die Ferngerade enthält nur einen B-Punkt, eine andere Gerade mit Richtung ungleich d₀ hat ihren Fernpunkt nicht in B, und eine Gerade mit Richtung d₀ wäre nur dann ganz in B, wenn T eine volle d₀-Affingerade enthielte, was die Definition von β ausschließt. Es ist also tatsächlich eine nichttriviale Blockiermenge (keine volle Gerade; Minimalität nach Inklusion ist nicht erforderlich).

- A. Bruen, *Blocking Sets in Finite Projective Planes*, SIAM Journal on Applied Mathematics 21(3), 380–392 (1971), DOI [10.1137/0121041](https://doi.org/10.1137/0121041). Die Verlagsseite bestätigt bibliografische Daten; der Volltext ist zugangsbeschränkt. Die mathematische Aussage ist unabhängig in den ISI-Vorlesungsnotizen [Theorem 9.14 (Bruen 1970)](https://www.isibang.ac.in/~d.yogesh/Course_Notes/DM1/Ch9.S5.html) nachprüfbar: nichttriviale Blockiermengen haben ≥q+√q+1 Punkte. Bruens frühere Mitteilung *Baer subplanes and blocking sets*, Bull. Amer. Math. Soc. 76 (1970), 342–344, ist in der Verlagsbibliografie aufgeführt. Keine unüberprüfte Satznummer des Artikels von 1971 behauptet.
- A. Blokhuis, *On the size of a blocking set in PG(2,p)*, Combinatorica 14(1), 111–114 (1994), DOI [10.1007/BF01305953](https://doi.org/10.1007/BF01305953). [Autoreninstitution TU Eindhoven, Abstract](https://research.tue.nl/en/publications/on-the-size-of-a-blocking-set-in-pg2p/) bestätigt ausdrücklich die Schranke 3(p+1)/2 für p prim. Keine Ausdehnung auf beliebige Primzahlpotenzen.

Da |B|=|T|+1, ergibt Bruen β≥q+√q+1−1=q+√q, also κ≥ceil(√q). Blokhuis ergibt β≥3(q+1)/2−1, somit κ≥(q+1)/2 für ungerade Primzahlen. Beides richtig.

### Schritte 1–5

1. Eine Zeile ohne volle d₀-Gerade besitzt nach Definition mindestens β verschiedene u-Werte, und ihre Zellpunkte zählen mindestens so viele. Ihr Überschuss ist deshalb ≥κ. Höchstens δ/κ Zeilen können diesen Typ haben. Also ρ≥q−δ/κ; analog γ≥q−δ/κ. Auch wenn die rechte Seite negativ wird, bleibt die Ungleichung korrekt.
2. Für jede Geradenzeile wähle für jedes der q verschiedenen u ihrer ausgewählten Geraden genau einen Punkt von W mit diesem u und diesem b. Wiederholungen in Zellen sind möglich, stören aber nicht. Verschiedene Zeilen liefern disjunkte Teilmengen; |S_R|=ρq. Analog |S_C|=γq. Die Mengen liegen in W, daher |S_R∩S_C|≥(ρ+γ)q−M. Richtig.
3. Wähle eine Koordinate x auf U₀, die auf jeder d₀-Geraden konstant ist. Ein Punkt in S_R∩S_C erzwingt übereinstimmende Geradenkoordinaten ξ_b=ξ′_a. Genau Σ_ξ R(ξ)N(ξ) Zellen sind solche übereinstimmenden Paare. Jede Teilmenge Z von Zellen trägt insgesamt |Z|+Σ_{(a,b)∈Z}(|C_ab|−1)≤|Z|+δ Punkte. Also |S_R∩S_C|≤Σ RN+δ. Mit Schritt 2 folgt Σ RN≥(ρ+γ)q−q²−2δ. Beide δ-Beiträge sind berechtigt: einmal M=q²+δ, einmal Mehrfachbelegungen der Zellen. Richtig.
4. Σ RN≤R_max Σ N=R_max γ≤R_max q. Zusammen mit Schritt 3 sowie ρ+γ≥2q−2δ/κ ergibt das R_max≥q−2δ/κ−2δ/q. Falls ρ=0, setzt man R_max=0 (Maximum der q nichtnegativen Häufigkeiten, also wohldefiniert). Keine Positivitätsannahme über die rechte Seite nötig.
5. R_max ausgewählte Zeilen mit derselben ξ* liefern qR_max verschiedene Punkte mit x=ξ*. Andererseits erfordert O3 sämtliche q²−q u-Werte mit x≠ξ*, also mindestens q²−q weitere Punkte. Daraus M≥qR_max+q²−q, äquivalent δ≥qR_max−q. Einsetzen liefert δ≥q²−q−2qδ/κ−2δ, folglich (3+2q/κ)δ≥q(q−1). Nach Division durch einen positiven Faktor genau die behauptete Schranke.

Die Funktion κ/(3κ+2q) wächst mit κ>0. Mit κ≥√q folgt die asymptotische Untergrenze (1/2−o(1))q^(3/2), für Primzahlen mit κ≥(q+1)/2 die Untergrenze (1/7−o(1))q². Für q=5,7,11 ergeben sich aus der Primzahlschranke 60/19, 84/13, 33/2; ganzzahlig also 4,7,17. Der Wert „3,2“ bzw. „6,5“ in der Lieferung ist eine Rundung der reellen Schranke, keine ganzzahlige Schranke. Alle Prüfwerte sind vereinbar. Die Übersetzung d=q^(q−2)δ aus der Reduktion stimmt ebenfalls. FA ist asymptotisch in dieser Klasse schlechter als eine bekannte Obergrenze d=O(q^(q−1)); eine solche obere Schranke für FA selbst wird damit nicht bewiesen. Die FB1-Skizze ist keine bewiesene Schranke und wird nicht aufgewertet.

## 4. Reformulierung und Stern (§2.1)

### Exakte Reformulierung: richtig

Für jedes unabhängige Paar gilt μ_ij(F)=m_F−1, Σ_F μ_ij(F)=δ und X_ij=Σ_F(μ_ij²+μ_ij)=||μ_ij||₂²+δ. Also

Σ_{i<j}||μ_ij||₂² = X₂−Jδ ≥ q²(q−1)+(q²+q−1−J)δ = q²(q−1)+(q²−q−4)δ/2.

Das ist genau die angegebene Reformulierung; die nichtnegativen Terme E₁+B wurden lediglich weggelassen. Sie betrifft den unabhängigen Fall, nicht Paare von Rang ≤1.

### Mittelwert: falsch, lokal reparierbar

Durch Division durch J=(q²+3q+2)/2 folgt tatsächlich

(1/J)Σ||μ_ij||₂² ≥ [2q²(q−1)+(q²−q−4)δ]/(q²+3q+2)

= 2q+δ − [8q²+4q+(4q+6)δ]/(q²+3q+2).

Die Subtraktion darf nicht unterschlagen werden. Das behauptete „im Mittel ≥2q+δ“ ist nicht nur aus dem Beweis unbegründet, sondern falsch für zulässige W. Aus W34 folgt X₂=474, J=21 und δ=9, also Mittelwert=(474−189)/21=95/7≈13,57 < 19. Eigenständiges Gegenbeispiel ohne Rückgriff auf W34: q=3, FB1-Spalten (1000,1020,0010,0001,1111) und W={0000,0101,0120,0202,0210,1012,1122,1221,2021,2112,2211}. Der Code prüft sämtliche 90 Paar-Nebenklassen; 70 haben Belegung 1 und 20 Belegung 2. X₂=40, δ=2, J=10. Mittelwert=2 statt behaupteter 8.

### Verteilte Überschüsse: falsch ohne Größenbedingung

Dass bei m_F≤2 überall ||μ_ij||₂²=δ gilt, ist richtig. Dass dies schlechthin unmöglich sei, ist durch den gerade genannten FB1-Zeugen widerlegt; sogar K4′ ist dort scharf. Reparatur: Einsetzen in die korrekte Reformulierung ergibt lediglich (2q+3)δ≥q²(q−1). Im interessierenden asymptotischen Regime δ=o(q) ist das tatsächlich unmöglich (sogar δ=o(q²) ist damit ausgeschlossen). Keine Widerlegung des asymptotischen Haufen-Arguments.

Für δ>0 ist ||μ_ij||₂²≤δ·max_F μ_ij(F). Es gibt deshalb mindestens ein Paar mit max_F m_F≥1 + [2q²(q−1)+(q²−q−4)δ]/[δ(q²+3q+2)]. Für δ=o(q) ergibt das eine Haufengröße mindestens (2−o(1))q/δ→∞. Das ist die sauber quantifizierte Folgerung; „in der mittleren Orientierung“ meint nicht jede oder die Mehrheit der Orientierungen. Die falsche endliche Mittelwertformel wird hierfür nicht benötigt.

### Stern-Skizze: plausibel, kein abgeschlossener Bau

Unter der Annahme δ>0 und je genau einer schweren Nebenklasse F_ij mit gesamtem Überschuss ist die erste Verträglichkeitsaussage nachvollziehbar: Für ein unabhängiges Tripel i,j,k zerfällt jede Nebenklasse von H=⟨λ_i,λ_j,λ_k⟩ in q U_ij-Nebenklassen; ihr W-Besatz ist q oder q+δ. Der einzige H-Koset mit q+δ Punkten muss für alle drei Paare derselbe sein. Unter allgemeiner Lage (jede Vierergruppe unabhängig) ist auch die angegebene Konkurrenzaussage geometrisch nachvollziehbar: Für festes i sind die Bilder von F_ij im Quotienten V/L_i Geraden, die sich paarweise schneiden; je drei Richtungsvektoren sind unabhängig, daher sind die Schnittpunkte gleich (sonst lägen drei paarweise schneidende, nichtkonkurrente Geraden in einer Ebene). Ihre Urbilder haben somit eine gemeinsame affine L_i-Gerade. Diese Geraden für verschiedene i schneiden sich in F_ij; bei unabhängigen Dreiergruppen sind sie aus demselben Grund konkurrent. Dies erläutert nur die vorliegende Skizze, ohne Existenz einer solchen Spaltenkonfiguration zu behaupten.

Die anschließende Sternbesetzung ist keine Konstruktion eines zulässigen W. Beispielsweise würden bei gemeinsam enthaltenem Zentrum und je m Punkten auf jeder Achse bereits 2m−1 Punkte in jedem F_ij liegen, also δ≥2m−2; damit passt die behauptete Größenordnung formal. Ob die übrigen Punkte gleichzeitig transversal für alle Orientierungen gewählt werden können, ist genau die offene Frage. „Mit allen Zählungen verträglich“ sollte als heuristische, nicht verifizierte Aussage gelesen werden; die Skizze enthält keinen vollständigen Konsistenznachweis. Aus den hier geprüften Punkten folgt keine neue allgemeine Schranke für μ(q).

## Abschluss: Abnahmetabelle

| Aussage | Urteil | Begründung in einem Satz | Reparatur, falls nötig |
|---|---|---|---|
| K4′, Schritte 1–4 | richtig | Exakte Inzidenzzählung und lokale Defekte summieren sich mit Faktor q+1. | Lokale Defekte getrennt benennen. |
| K4′, Schluss bei abhängigen Paaren | richtig | Rang ≤1 erzwingt δ≥q²(q−1), was die Schlussungleichung impliziert. | Fall explizit ergänzen; gewichtete Bilanz nur für unabhängige Paare. |
| K4′, Prüfwerte und Asymptotik | richtig | Alle sechs Ganzzahlschranken und die Wurzelentwicklung stimmen. | — |
| §1.2, „genau r(r−1)“ für zwei Punkte | falsch | Bei zwei Punkten auf derselben gewählten Richtungsgeraden können Schnittpunkte entfallen. | „Bis zu“, Gleichheitsbedingung ergänzen. |
| L-Vermutung | offen (kein Beweis beansprucht) | Die Gewichtung bleibt erforderlich; FA allein erledigt nicht alle Lagen. | Keine. |
| Hyperebenen-Lemma | richtig | Volle Sekantenüberdeckung verbietet eine q-elementige Transversale in jedem H-Koset. | Zwei verschiedene Spaltenpunkte voraussetzen. |
| FA, Lage der Zusatzpunkte und O0–O3 | richtig | Surjektivität erzwingt die windschiefe Lage und die direkte Summenzerlegung. | Rang-4-Annahme ausdrücklich nennen. |
| FA, Lemma 1 und Schritte 1–5 | richtig | Gute Zeilen/Spalten und Außenpunktzählung erzwingen δ≥q−1 unter der Widerspruchsannahme. | — |
| FA, Schritt 6 | richtig | Im Gleichheitsfall sind alle Außenmengen parallele volle Geraden, die Zellinzidenzen zur Gleichheit zwingen. | Einzigen Innenpunkt je schlechter Zeile/Spalte vor der letzten Inklusion explizit nennen. |
| FA, Prüfwerte | richtig | Eigener FA-Zeuge zeigt q=3 scharf; q=4,5 widersprechen nicht. | Zeitgrenzen weiter kennzeichnen. |
| FA⁺, Blockiermenge / Literatur | richtig | T plus d₀ trifft alle projektiven Geraden und enthält keine volle Gerade; beide Schranken passen. | Bruen 1970 als frühere Quelle optional ergänzen; Primzahlvoraussetzung beibehalten. |
| FA⁺, Schritte 1–5 | richtig | Zellüberschüsse und doppelt ausgewählte Punkte ergeben korrekt die zwei δ-Terme. | R_max als Maximum über alle q Häufigkeiten definieren. |
| FA⁺, Asymptotik | richtig | Einsetzen der Blockiermengenschranken ergibt die behaupteten Ordnungen und Konstanten. | Reelle von ganzzahligen Prüfwerten trennen. |
| §2.1, quadratische Summenformel | richtig | X_ij=||μ_ij||²+δ. | Unabhängige Paare explizit voraussetzen. |
| §2.1, Mittelwert ≥2q+δ | falsch | W34 hat 95/7 statt mindestens 19; eigener FB1-Zeuge hat 2 statt mindestens 8. | Durch exakten Quotienten ersetzen. |
| §2.1, m_F≤2 überall unmöglich | falsch | Eigener zulässiger FB1-Zeuge mit δ=2 besitzt ausschließlich Belegungen 1 und 2. | Auf kleines δ beschränken, wie im asymptotischen Argument beabsichtigt. |
| §2.1, asymptotischer Haufen | richtig nach lokaler Reparatur | Die korrekte Mittelwertschranke erzwingt mindestens eine große Nebenklasse bei δ=o(q). | Existenzquantor und asymptotischen Faktor sauber angeben. |
| Stern-Skizze | Lücke, reparierbar als Skizze | Die geometrische Verträglichkeit im Extremfall ist nachvollziehbar, die simultane Transversale bleibt unbewiesen. | Nicht als Bau oder vollständige Konsistenzbehauptung lesen. |

**Abbruchregel:** Alle vier Teilfragen bearbeitet. Fehler wurden lokal korrigiert bzw. mit Gegenbeispielen versehen; keine anschließende Suche nach einem neuen Satz und keine Weiterverfolgung der Sternkonstruktion. Die Hauptbeweise sind zur Abnahme geeignet; §2.1 muss vor einer Übernahme korrigiert werden. Die generelle Ordnung von μ(q) bleibt offen.

## Anhang A: vollständiger ausgeführter Code

Reproduktion: `python -u gegenlese_k4l.py > gegenlese_k4l_rohausgabe.txt 2>&1`. Python 3, NumPy, SciPy (Version im Output). GF(4) über x²+x+1. Die vier MILP-Aufrufe haben jeweils 4 Sekunden Limit, fanden in diesem Lauf jeweils zulässige Zeugen mit Status 0. Bei anderen Löserversionen können die Zeugen variieren. Alle danach ausgeführten Assertions waren erfolgreich. Code und Rohausgabe stehen zusätzlich separat zur Verfügung.

```python
from itertools import product,combinations
from collections import Counter
from fractions import Fraction
from math import comb,isqrt
import numpy as np
import scipy
from scipy.optimize import milp,Bounds,LinearConstraint
from scipy.sparse import csr_matrix

def add(q,a,b): return a^b if q==4 else (a+b)%q
def mul(q,a,b):
    if q!=4:return a*b%q
    z=(a if b&1 else 0)^((a<<1) if b&2 else 0)
    return z^7 if z&4 else z
def plus(q,u,v):return tuple(add(q,a,b) for a,b in zip(u,v))
def span(q,vs):
    S={(0,)*len(vs[0])}
    for v in vs:S={plus(q,x,tuple(mul(q,a,b) for b in v)) for x in S for a in range(q)}
    return frozenset(S)
def cosets(q,V,U):
    seen=set();out=[]
    for x in V:
        if x not in seen:
            C=frozenset(plus(q,x,u) for u in U);seen.update(C);out.append(C)
    return out

def fa(q):return [(1,t,0,0) for t in range(q)]+[(0,0,1,0),(0,0,0,1)]
def fb(q):return [(1,t,0,0) for t in range(q) if t!=1]+[(0,0,1,0),(0,0,0,1),(1,1,1,1)]
def setup(q,cols):
    V=list(product(range(q),repeat=4));P=list(combinations(range(len(cols)),2))
    U=[span(q,[cols[i],cols[j]]) for i,j in P];C={u:cosets(q,V,u) for u in dict.fromkeys(U)}
    return V,P,U,C

def check(q,cols,W,name):
    V,P,U,C=setup(q,cols);W=set(W);M=len(W);d=M-q*q;J=len(P)
    assert len(span(q,cols))==q**4
    counts=[len(W&F) for u in U for F in C[u]];assert min(counts)>=1
    print(name,'q',q,'M',M,'delta',d,'L',len(C),'pair sizes',sorted(set(map(len,U))),'m histogram',dict(sorted(Counter(counts).items())))
    A=q*q*(q-1)+(q*q+q-1)*d;assert A<=J*d*(d+1)
    if any(len(u)!=q*q for u in U):return
    D=[{plus(q,w,l) for w in W for l in span(q,[c])} for c in cols]
    e=[M-len(Di)//q for Di in D];E=sum(e);h={v:sum(v in Di for Di in D) for v in V}
    B=sum((h[v]-1)*(h[v]-2)//2 for v in V if v not in W)
    H=sum(h[v]-1 for v in V if v not in W);assert H==A-q*E
    X=Y=0
    for (i,j),u in zip(P,U):
        ei=ej=0
        for F in C[u]:
            m=len(W&F);a=len(D[i]&F)//q;b=len(D[j]&F)//q
            assert len(F&D[i]&D[j])==a*b
            assert (m-a)*(m-b)<=(m-1)*(2*m-a-b)
            assert a*b<=m*m-(2*m-a-b)
            ei+=m-a;ej+=m-b;X+=m*(m-1);Y+=a*b-m
        assert (ei,ej)==(e[i],e[j])
    assert Y==sum(comb(h[v],2) for v in V if v not in W)==H+B
    assert Y<=X-(q+1)*E and X>=A+E+B
    mu2=X-J*d;assert mu2>=q*q*(q-1)+d*(q*q-q-4)//2
    print('  X2',X,'E1',E,'B',B,'K4prime RHS',A+E+B,'mu2/J',str(Fraction(mu2,J)),'claimed mean',2*q+d)

def feasible(q,cols,M=None,cap=None):
    V,P,U,C=setup(q,cols);rows=[F for cs in C.values() for F in cs]
    mat=np.array([[int(v in F) for v in V] for F in rows],dtype=float)
    lo=np.ones(len(rows));hi=np.full(len(rows),np.inf if cap is None else cap,dtype=float)
    if M is not None:mat=np.vstack([mat,np.ones(len(V))]);lo=np.append(lo,M);hi=np.append(hi,M)
    lb=np.zeros(len(V));lb[0]=1
    r=milp(np.ones(len(V)),integrality=np.ones(len(V)),bounds=Bounds(lb,np.ones(len(V))),constraints=LinearConstraint(csr_matrix(mat),lo,hi),options={'time_limit':4,'mip_rel_gap':0.0})
    print('MILP',q,'M=',M,'cap=',cap,'status',r.status,'message',r.message)
    if r.x is None:return None
    W=[v for v,x in zip(V,r.x) if x>.5]
    assert (M is None or len(W)==M) and all(1<=len(set(W)&F)<=(len(V) if cap is None else cap) for F in rows)
    print('  W',' '.join(''.join(map(str,v)) for v in W));return W

def plane(q):
    V=list(product(range(q),repeat=2));D=[(1,t) for t in range(q)]
    lines=[cosets(q,V,span(q,[v])) for v in D];missing=cosets(q,V,span(q,[(0,1)]));ell=missing[0]
    good=[frozenset(T) for T in combinations(V,q) if all(set(T)&l for ls in lines for l in ls)];assert set(good)==set(missing)
    tested=0
    for z in sorted(ell):
        constraints=[l for ls in lines for l in ls if l&ell and z not in l]
        for T in combinations([v for v in V if v not in ell],q):
            O=frozenset(T)
            if all(O&l for l in constraints):assert O in missing;tested+=1
    print('AG',q,'size-q blockers',len(good),'equality-case candidates across z',tested)
    H=span(q,fa(q)[:q+1]);covered=set().union(*(span(q,[a,b]) for a,b in combinations(fa(q)[:q+1],2)))
    print('  H FA: vectors covered',len(covered),'of',len(H))

print('SciPy',scipy.__version__)
for q in (3,4,5):plane(q)
for q in (3,4,5,7,8,9):
    J=comb(q+2,2);a=q*q*(q-1);b=q*q+q-1
    print('bounds',q,next(d for d in range(q*q+1) if a<=(q+1)*d+J*d*(d+1)),next(d for d in range(q*q+1) if a+b*d<=J*d*(d+1)))
for cols,M,cap,name in [(fa(3),12,None,'FA witness'),(fb(3),11,None,'FB1 witness'),(fa(3),None,2,'FA all m<=2'),(fb(3),None,2,'FB1 all m<=2')]:
    W=feasible(3,cols,M,cap)
    if W is not None:check(3,cols,W,name)
W35='0000 4100 3200 2110 1020 4220 4430 4340 3440 3101 0411 4021 3321 2231 1341 2102 4412 0122 3032 1232 0332 1142 2303 1403 4113 0023 3233 0243 4404 3014 1214 0314 2424 2134 2044'
cols=[(1,t,0,0) for t in range(5) if t!=4]+[(0,1,0,0),(0,0,1,0),(0,0,0,1)]
check(5,cols,[tuple(map(int,s)) for s in W35.split()],'F0 W35 from reading basis')
print('W34 aggregate: X2=474 E1=0 B=113 delta=9; RHS=',100+29*9+113,'mu2/J=',Fraction(474-21*9,21),'claimed mean=',19)
for q in (3,4,5,7,8,9,11,13,16):
    k=isqrt(q-1)+1
    if q in (3,5,7,11,13):k=max(k,(q+1)//2)
    print('FA+',q,'kappa lower',k,'bound',str(Fraction(q*(q-1)*k,3*k+2*q)))
cols=fa(3);cols[2]=cols[0]
check(3,cols,list(product(range(3),repeat=4)),'dependent pair control')

```

## Anhang B: unveränderte Rohausgabe (stdout und stderr)

```text
SciPy 1.17.0
AG 3 size-q blockers 3 equality-case candidates across z 6
  H FA: vectors covered 23 of 27
AG 4 size-q blockers 4 equality-case candidates across z 12
  H FA: vectors covered 55 of 64
AG 5 size-q blockers 5 equality-case candidates across z 20
  H FA: vectors covered 109 of 125
bounds 3 1 2
bounds 4 2 2
bounds 5 2 3
bounds 7 3 4
bounds 8 3 4
bounds 9 3 4
MILP 3 M= 12 cap= None status 0 message Optimization terminated successfully. (HiGHS Status 7: Optimal)
  W 0000 0100 0202 1011 1020 1101 1120 1221 2012 2112 2210 2222
FA witness q 3 M 12 delta 3 L 8 pair sizes [9] m histogram {1: 62, 2: 26, 3: 2}
  X2 64 E1 0 B 13 K4prime RHS 64 mu2/J 17/5 claimed mean 9
MILP 3 M= 11 cap= None status 0 message Optimization terminated successfully. (HiGHS Status 7: Optimal)
  W 0000 0101 0120 0202 0210 1012 1122 1221 2021 2112 2211
FB1 witness q 3 M 11 delta 2 L 10 pair sizes [9] m histogram {1: 70, 2: 20}
  X2 40 E1 0 B 0 K4prime RHS 40 mu2/J 2 claimed mean 8
MILP 3 M= None cap= 2 status 0 message Optimization terminated successfully. (HiGHS Status 7: Optimal)
  W 0000 0012 0102 0110 0202 0210 1011 1101 1221 2020 2122 2220
FA all m<=2 q 3 M 12 delta 3 L 8 pair sizes [9] m histogram {1: 60, 2: 30}
  X2 60 E1 0 B 9 K4prime RHS 60 mu2/J 3 claimed mean 9
MILP 3 M= None cap= 2 status 0 message Optimization terminated successfully. (HiGHS Status 7: Optimal)
  W 0000 0102 0121 0201 0212 1011 1120 1221 2022 2112 2210
FB1 all m<=2 q 3 M 11 delta 2 L 10 pair sizes [9] m histogram {1: 70, 2: 20}
  X2 40 E1 0 B 0 K4prime RHS 40 mu2/J 2 claimed mean 8
F0 W35 from reading basis q 5 M 35 delta 10 L 12 pair sizes [25] m histogram {1: 361, 2: 121, 3: 40, 4: 3}
  X2 518 E1 1 B 121 K4prime RHS 512 mu2/J 44/3 claimed mean 20
W34 aggregate: X2=474 E1=0 B=113 delta=9; RHS= 474 mu2/J= 95/7 claimed mean= 19
FA+ 3 kappa lower 2 bound 1
FA+ 4 kappa lower 2 bound 12/7
FA+ 5 kappa lower 3 bound 60/19
FA+ 7 kappa lower 4 bound 84/13
FA+ 8 kappa lower 3 bound 168/25
FA+ 9 kappa lower 3 bound 8
FA+ 11 kappa lower 6 bound 33/2
FA+ 13 kappa lower 7 bound 1092/47
FA+ 16 kappa lower 4 bound 240/11
dependent pair control q 3 M 81 delta 72 L 7 pair sizes [3, 9] m histogram {3: 27, 9: 81}
```
