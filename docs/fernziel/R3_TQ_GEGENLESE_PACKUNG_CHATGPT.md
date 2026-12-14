# Gegenlese Packungs-Stabilität (Fable) — Nr. 161, 163, 167

**Datum:** 14.12.2026. **Repo:** Justus42/covering-arrays-theory, `main`, fixierter Lesestand `b769f943e488e51145426c0e5c084cf02349467a`. Nur gelesen; keine Repo-Änderung. Belegarten sind Vorschläge, keine Änderung des Abnahmeprotokolls.

## 0. Ergebnis

| Aussage | Urteil | Vorgeschlagene Belegart |
|---|---|---|
| Nr. 161, Lemma Q (a)–(e): Quotientenmodell, Überdeckung, Überschuss, vc-Schranken, Cliquenheben und N_k | trägt vollständig | B |
| Nr. 163, Satz H: Hyperoval-Stern, Überdeckung, exakte vc- und e-Formeln, N_{≥2}-Schranke | trägt für q₀ = 2^h ≥ 4 | B; unabhängige Messung für q₀=4 |
| Nr. 163: Widerlegung der punktweisen Packungs-Stabilität mit C=o(r) | trägt entlang q=q₀², r=q₀+2 | B |
| Nr. 167, Satz 6: Abschätzung über eine beliebige Flächenfamilie | trägt auch in nichtlinearen lateinischen Hüllen | B |
| Nr. 167, Folgerung K: globale Bilanz, hinreichendes o(r²q)-Kriterium, triviale Schranke | trägt, unter der angegebenen gemittelten Voraussetzung | B |

**Abbruchregel:** Nicht ausgelöst. Satz H ist richtig. Die punktweise vc-Stabilität ist widerlegt; Z-T selbst und die Kugel-Stabilität sind weder bewiesen noch widerlegt. Es wird keine Belegart für Nr. 162, 164–166 oder andere nicht beauftragte Aussagen vergeben; die in H benötigten Teile von Satz S werden unten direkt bewiesen.

Lesebasis (alle Links auf denselben Commit fixiert): [Auftrag](https://github.com/Justus42/covering-arrays-theory/blob/b769f943e488e51145426c0e5c084cf02349467a/docs/fernziel/AUFTRAG_CHATGPT_GEGENLESE_PACKUNG.md), [Packung §§0,1,3,6](https://github.com/Justus42/covering-arrays-theory/blob/b769f943e488e51145426c0e5c084cf02349467a/docs/fernziel/claude/R3_TQ_PACKUNG_FABLE.md), [Abnahme, Nachtrag 36](https://github.com/Justus42/covering-arrays-theory/blob/b769f943e488e51145426c0e5c084cf02349467a/docs/fernziel/R3_TQ_ZT_ABNAHME_CLAUDE.md), [Stufe 4 §§0–3](https://github.com/Justus42/covering-arrays-theory/blob/b769f943e488e51145426c0e5c084cf02349467a/docs/fernziel/claude/R3_TQ_STUFE4_FABLE.md), [Schubfach 2 §§0,3 (Satz 3, Nr. 146)](https://github.com/Justus42/covering-arrays-theory/blob/b769f943e488e51145426c0e5c084cf02349467a/docs/fernziel/claude/R3_TQ_SCHUBFACH2_FABLE.md).

## 1. Lemma Q (Nr. 161)

Sei L = {y ∈ F_q^r : Σ_i y_i=0}, r≥3, P={u_1,…,u_r} ⊂ F_q² mit verschiedenen, nicht sämtlich kollinearen Punkten. ψ(y)=Σ_i y_i u_i, S(C)=L∩ψ⁻¹(C), D(P) die projektiven Richtungen u_i−u_j. Der Graph Γ_C verbindet verschiedene Punkte mit Differenzrichtung in D(P). Setze f=q^(r−3).

**(a) Rang und Überschuss.** Die Vektoren e_i−e_r für i<r bilden eine Basis von L (auch in Charakteristik 2). Ihre Bilder u_i−u_r spannen F_q², da P nicht kollinear ist. Also ist ψ|_L surjektiv und sein Kern hat Dimension r−3. Jede Faser hat genau f Elemente. Folglich |S|=f|C| und e=|S|−q^(r−2)=f(|C|−q).

**(b) Überdeckungsäquivalenz.** Eine 2-Fläche F_{ij}(x) in L ist x+F_q(e_i−e_j). ψ schickt sie bijektiv auf ψ(x)+F_q(u_i−u_j), weil u_i≠u_j. Das Urbild einer solchen Bildgeraden besitzt qf Punkte; es wird von 2-Flächen desselben Typs partitioniert, also von genau f Flächen. Jede trägt dieselbe Belegung wie die Bildgerade. Beide Richtungen der Äquivalenz folgen. Werden mehrere Koordinatenpaare auf dieselbe Richtung abgebildet, bleibt die Zählung pro Typ gültig; man darf die Typen bei der Flächenzählung nicht durch die Menge der Richtungen ersetzen.

**(c) Obere vc-Schranke.** Jeder Konflikt in L hat Differenz t(e_i−e_j) mit t≠0; die beiden Bilder sind deshalb verschieden und in Γ_C benachbart. Das Urbild einer minimalen Knotenüberdeckung in Γ_C überdeckt somit jede Konfliktkante in S. Die Fasergröße liefert vc(S)≤f vc(Γ_C).

**(d) Untere vc-Schranke.** Für eine Teilmenge Q auf einer Konfliktgeraden bildet jede der f Flächen über der Geraden eine Clique aus genau |Q| Punkten über Q; diese f Cliquen partitionieren ψ⁻¹(Q)∩L. Für Q=z−δP, δ≠0, betrachte die lineare Abbildung a↦(ψ(a),Σ a_i). Ihre Spalten (u_i,1) spannen F_q³ (affine Nichtkollinearität). Die Faser über (z,δ) enthält daher f Punkte. Zu jedem solchen a gehört die r-Clique B(a)={a−δ e_i}. Ihr Bild ist Q und die Bildpunkte sind verschieden. Sind a−δ e_i=a′−δ e_j für a,a′ derselben Faser, dann folgt durch ψ zunächst δ(u_i−u_j)=0, daher i=j und a=a′. Die f Kugeln sind also paarweise disjunkt; nach Größenvergleich partitionieren auch sie das gesamte Urbild von Q. Für paarweise disjunkte Q_s sind alle so gewonnenen Cliquen disjunkt. Jede Knotenüberdeckung muss mindestens |Q_s|−1 Ecken pro Clique enthalten. Somit vc(S)≥f Σ_s(|Q_s|−1). Bei leeren Q_s kann man diese weglassen; sie machen die angegebene untere Schranke nur schwächer.

**(e) Kugelzählung.** Jeder äußere Punkt a besitzt δ=Σ a_i≠0. Genau seine r Nachbarn in L sind a−δe_i, deren Bilder ψ(a)−δu_i paarweise verschieden sind. Also ist k(a)=|(ψ(a)−δP)∩C|. Für jedes (z,δ) mit δ≠0 gibt es genau f Urbilder a, wie in (d). Dies beweist die N_k-Formel einschließlich k=0. Es wird über Paare (z,δ) gezählt, nicht über geometrisch verschiedene Bildmengen; eventuelle Mehrfachdarstellungen eines z−δP sind damit korrekt berücksichtigt.

**Urteil:** keine Lücke.

## 2. Satz H (Nr. 163)

Sei q₀=2^h≥4, q=q₀², r=q₀+2, E=F_{q₀}⊂F_q und U={x∈F_q^*: x^(q₀+1)=1}. Die Multiplizität der beiden zyklischen Untergruppen E^*, U ist q₀−1 bzw. q₀+1. Weil q₀ gerade ist, sind diese Ordnungen teilerfremd. Ihr Produkt ist F_q^*, und jede Nebenklasse modulo E^* hat genau einen Vertreter in U. Der Homomorphismus x↦x^(q₀−1) hat Kern E^* und Bild U; er identifiziert die Nebenklassen.

P={(1,0)}∪{(0,y):y∈U} hat r verschiedene und nicht kollineare Punkte. Seine Konfliktrichtungen sind genau (0,1) und (1,y) für y∈U (Minus gleich Plus). C={(ax,a):a∈E, x∈U∪{0}} ist die disjunkte Vereinigung des Nullpunkts und der r Segmente E^*w_x, w_x=(x,1), x∈U∪{0}. Jedes Segment hat m=q₀−1 Punkte. Ihre Richtungen sind verschieden, liegen sämtlich in D(P), und erschöpfen D(P), weil U unter Inversion abgeschlossen ist.

### 2.1 Überdeckung und exakte Geradenbelegung

Für einen Richtungsvektor d sind die Geraden mit dieser Richtung die Fasern von λ_d(v)=det(v,d).

- d=(0,1): Die zu d parallele Segmentgerade trägt 0 und ihre m Segmentpunkte. Die Werte auf den übrigen Segmenten sind die Nebenklassen x E^* für x∈U, die F_q^* partitionieren.
- d=(1,y), y∈U: Das parallele Segment ist x=y⁻¹; es liegt in λ_d⁻¹(0). Auf w_0 ergibt sich λ_d=1, auf w_x mit x∈U\{y⁻¹} der Wert 1+xy. Für z=xy∈U\{1} gilt z^q₀=z⁻¹. Daher (1+z)^q₀=1+z⁻¹=(1+z)/z und (1+z)^(q₀−1)=z⁻¹. Diese Klassenwerte laufen über U\{1}; w_0 ergänzt genau die fehlende Klasse. Auf einem nichtparallelen Segment ist λ_d injektiv und nimmt gerade die zugehörige nichtnull Nebenklasse an.

Also trägt für jede Richtung die Nullgerade genau q₀ Punkte, jede andere Gerade genau einen Punkt aus C. Das beweist sowohl die Überdeckung in der Ebene als auch die für den exakten vc-Wert benötigte stärkere Aussage aus Satz S(iii), ohne deren unbewiesene Verwendung. Lemma Q(b) hebt diese Überdeckung auf L. Die Zahl q₀≥4 ist ausreichend und r≤q.

### 2.2 Überschuss und Packungsabstand

|C|=1+(q₀+2)(q₀−1)=q₀²+q₀−1=q+m. Also e=f(q₀−1).

Der Graph Γ_C besteht aus r Cliquen auf je einem Segment plus gemeinsamem Nullpunkt; es gibt keine weiteren Kanten, denn jede Nichtnullgerade in D(P) enthält nur einen Punkt. Eine unabhängige Menge enthält höchstens einen Punkt je Segment (oder nur den Nullpunkt), und die Wahl je eines nichtnull Punktes pro Segment ist unabhängig. Somit α(Γ_C)=r und vc(Γ_C)=|C|−r=q₀²−3. Lemma Q(c) gibt vc(S)≤f(q₀²−3).

Für die Gegenschranke partitioniere C in Q_0={0}∪E^*w_0 und Q_x=E^*w_x (x∈U). Lemma Q(d) gibt vc(S)≥f[(q₀−1)+(q₀+1)(q₀−2)]=f(q₀²−3). Gleichheit ist also exakt, nicht nur eine Schranke über den Quotientengraphen.

Daraus vc/e=(q₀²−3)/(q₀−1)=q₀+1−2/(q₀−1)=r−1−2/(r−3). Insbesondere vc/(re)→1 entlang q₀=2^h→∞. Eine uniforme punktweise Abschätzung vc≤C e mit C=o(r) über alle r≤q ist damit unmöglich. Dies sagt nichts gegen eine rein gemittelte Stabilität über Schnitte eines globalen T oder gegen einen Ansatz speziell bei r=q.

### 2.3 Kugelzahl

Zwei Konfliktpunkte in derselben 2-Fläche haben genau zwei gemeinsame äußere Nachbarn (die beiden gemischten Koordinatenpunkte); für Punkte ohne Konflikt gibt es keinen gemeinsamen äußeren Nachbarn. Darum gilt N_{≥2}≤Σ_F u_F(u_F−1). Für jeden Koordinatenpaartyp sind genau f Flächen mit Belegung q₀ vorhanden, alle anderen tragen einen Punkt. Folglich

    N_{≥2} ≤ binom(r,2) f q₀(q₀−1)
             = e binom(r,2) q₀
             = e r(q+r−2)/2,

weil (r−1)q₀=(q₀+1)q₀=q+r−2. Somit trägt auch die letzte Ungleichung von Satz H. Die allgemeine Gleichheit ist hier nicht als Teil der Satzaussage benötigt.

### 2.4 Unabhängige Rechnung q₀=4, q=16, r=6

Die eigene Implementierung verwendet GF(16)=GF(2)[X]/(X⁴+X+1), Bitpolynome und NumPy. Es werden sämtliche 16⁵ Hüllenpunkte enumeriert, alle 15 Koordinatenpaartypen separat durch Projektionen auf die vier verbleibenden Koordinaten geprüft und die äußeren Nachbarn durch direkte Koordinatenänderungen gezählt. Der Quotientengraph wird auf allen 2^19 Teilmengen auf die exakte Unabhängigkeitszahl geprüft (kleinere als schon gefundene Mengen werden übersprungen). Für die volle Hülle wird die Unabhängigkeitszahl unabhängig von einem Optimierungslöser durch zwei explizit geprüfte Zertifikate bestimmt: eine unabhängige Menge der Größe 24 576 und eine disjunkte Cliquezerlegung der gesamten Menge in genau 24 576 Cliquen. Keine Übernahme von Fables Code oder Rohdaten.

| Größe | Ergebnis |
|---|---:|
| Ebenenbelegungen (6 verschiedene Richtungen) | 90×1, 6×4 |
| \|C\|, α(Γ_C), vc(Γ_C) | 19, 6, 13 |
| \|L\|, \|S\| | 1 048 576, 77 824 |
| Flächenbelegungen (15 Koordinatentypen) | 921 600×1, 61 440×4 |
| e | 12 288 |
| α(S), vc(S) | 24 576, 53 248 |
| N_{≥2} | 737 280 |
| N_{≥2}/e | 60 |

Alle Sollwerte stimmen mit §3 überein. Sämtliche mehrfach bedienten äußeren Punkte haben hier k=2, daher ist die Paarschranke exakt. vc/e=13/3. Code und unveränderte Rohausgabe sind im Anhang enthalten; zusätzlich als separate Dateien `gegenlese_packung.py`, `gegenlese_packung.roh.txt`. Die Rechnung prüft nur q₀=4, keine asymptotische Aussage; die allgemeine Aussage beruht auf dem Handbeweis. Eine separate Messung von σ_r war nicht verlangt und wurde nicht durchgeführt.

## 3. Satz 6 (Nr. 167)

Sei S⊆L beliebig, auch ohne Überdeckung. 𝓕 sei eine Familie von 2-Flächen. H sei der Konfliktgraph nach Entfernung sämtlicher Kanten, deren beide Endpunkte auf einer Fläche aus 𝓕 liegen. Sei Z eine minimale Knotenüberdeckung von H.

Partitioniere die äußeren Punkte a mit k(a)≥2 in zwei Fälle:

1. Mindestens ein Nachbarpaar in B(a)∩S liegt auf einer Fläche F∈𝓕. Für jedes ungeordnete Paar auf F existieren genau zwei gemeinsame äußere Nachbarn. Die Anzahl dieser a ist daher höchstens Σ_{F∈𝓕} 2 binom(u_F,2)=Σ_{F∈𝓕} u_F(u_F−1). Mehrfachzählung ist zulässig, da eine obere Schranke gesucht ist.
2. Kein Nachbarpaar liegt auf einer Fläche aus 𝓕. Dann ist B(a)∩S eine Clique von H mit mindestens zwei Ecken und muss Z treffen. Jeder z∈Z besitzt genau r(q−1) äußere Nachbarn; folglich zählt dieser Fall höchstens r(q−1)|Z| Punkte.

Addition gibt die verlangte Ungleichung. Hier werden ausschließlich die Eigenschaften der lateinischen Hülle benutzt (Hamming-Abstand mindestens 2, eine Hüllenstelle pro Achsengerade), keine Linearität. Der Beweis trägt auch bei k(a)>2 und bei leeren Flächenfamilien.

Randbemerkung: Die Spezialwahl 𝓕=∅ liefert die gröbere vc-Schranke mit r(q−1); für r≤q ist sie nicht stärker als Satz 5 der Stufe 4. Die Schwellenformel mit U und Σ_F(u_F−1)=binom(r,2)e gilt für Überdeckungen, nicht für beliebige S; im Modellkontext ist diese Voraussetzung vorhanden. Beide Bemerkungen ändern die Gültigkeit von Satz 6 nicht.

## 4. Folgerung K und Einsetzung in Satz 3 (Nr. 146)

Sei L⊆[q]^(q+1) eine lateinische Hülle und T⊆L eine Überdeckung aller 2-Flächen, |T|=b+s, b=q^(q−1). Es gibt h_L=(q−1)b−s Löcher. In jedem Loch p und jeder Spitzenkoordinate m existiert eine Kollision: In den q Flächen vom Typ {m,j}, j≠m, wähle je einen T-Punkt. Er ist nicht p und hat einen anderen m-Wert als p (sonst läge er auf einer Achsengeraden in L mit p). Damit verteilen sich q Werte auf q−1 Möglichkeiten; zwei stimmen überein. Diese zwei Punkte sind verschieden und bilden eine Kollision. Dies liefert die Voraussetzung der Hierarchiezählung direkt.

Für 3≤r≤q+1 liegt die so gewählte Kollision in genau binom(q−2,r−3) r-Flachs durch p, deren freie Koordinaten die Spitze und die beiden Basiskoordinaten enthalten. Pro Typ zerlegen die r-Flachs T; daher Σ_G e_G=s je Typ (q^(q+1−r) Flachs, je Sollgröße q^(r−2), Produkt b). Summiert über alle Typen: Σ_G e_G=binom(q+1,r)s. Also

    (q+1) h_L binom(q−2,r−3) ≤ Σ_G σ_r(G).

Das Kugelbild liefert σ_r(G)≤(r−2)N_{≥2}(T∩G): Für jedes äußere a mit mindestens zwei Nachbarn in T sind höchstens r−k(a)≤r−2 der Nachbarn y_i(a) Löcher, deren Spitzenpaare von a bedient werden. Jedes bediente Paar entsteht durch ein solches a. Somit ergibt die angenommene gemittelte Ungleichung Σ_G N_{≥2}(G)≤ν Σ_G e_G:

    (q+1) h_L binom(q−2,r−3)
      ≤ (r−2) ν binom(q+1,r) s.

Die Quotientenidentität

    binom(q+1,r)/binom(q−2,r−3)
      = (q+1)q(q−1)/(r(r−1)(r−2))

ist unmittelbar durch Fakultäten nachprüfbar. Division und h_L=(q−1)b−s ergeben

    (q−1)b−s ≤ ν q(q−1)s/[r(r−1)],
    s ≥ (q−1)b/[1+ν q(q−1)/(r(r−1))].

Das stimmt genau mit Satz 3 der Schubfach-Hierarchie überein: In dessen globaler Zählung übernimmt (r−2)ν die Rolle des globalen Quotienten. Achtung: Aus einer gemittelten Voraussetzung folgt nicht die punktweise Abschätzung ρ_r≤(r−2)ν für das Supremum über alle lokalen Überdeckungen. Die Rechnung verwendet diese stärkere Aussage auch nicht.

**Asymptotik.** Setze D=1+ν q(q−1)/(r(r−1)). Für ν=o(r²q) ist D/q³=1/q³+[ν/(r²q)]·[r/(r−1)]·[(q−1)/q]=o(1), gleichmäßig für r≥3. Deshalb

    s/(b/q²) ≥ q²(q−1)/D → ∞.

Dies ist Z-T. Für die uniforme Version muss die gemittelte Annahme mit einer uniformen o-Schranke über die betreffenden T und Hüllen vorliegen; die bloße Existenz eines günstigen T reicht nicht. Für ν=c r q mit festem c>0 und r≤q+1 ergibt sich wie behauptet s ≳ (r−1)b/(c q²), bei r→∞ also Z-T.

**Triviale Wahl von ν.** Auf jedem überdeckten Flach gilt Σ_F(u_F−1)=binom(r,2)e_G. Da 1≤u_F≤q, folgt aus der Paarschranke N_{≥2}≤q binom(r,2)e_G. Also ist ν=q binom(r,2) stets zulässig. Die globale Formel gibt dann exakt

    s ≥ (q−1)b/[1+q²(q−1)/2] = (2−o(1))b/q².

Die triviale Wahl liefert somit kein ω. Diese Aussage über ν meint einen zulässigen oberen Koeffizienten (oder den kleinsten solchen), nicht dass ein beliebig größer gewählter Koeffizient unzulässig wäre.

**Urteil:** Satz 6 und Folgerung K tragen. Die neue Bruchstelle ist wirklich die gemittelte Kontrolle von N_{≥2}, nicht eine bereits bewiesene Verbesserung der Untergrenze.

## 5. Reichweite und Reproduzierbarkeit

Alle drei Nummern können nach dieser Gegenlese auf Belegart B vorgeschlagen werden. Die Gegenlese ist ein unabhängiger Handbeweis plus exakte endliche Rechnung; keine Lean-Formalisierung, keine Abnahme anderer Sätze, keine zusätzliche Suche nach Gegenmodellen. Die direkte Rechnung verwendete Python 3 mit NumPy; keine Zufallszahlen und keinen Solver. Ausführung: `python gegenlese_packung.py > gegenlese_packung.roh.txt 2>&1`. Die folgenden Anhänge sind vollständiger Code und unveränderte Programmausgabe.

### Anhang A – Code

```python
#!/usr/bin/env python3
# Independent check, GF(16) = GF(2)[X]/(X^4+X+1).
from itertools import combinations
from collections import Counter
from math import comb
import numpy as np

q, q0, r = 16, 4, 6

def mul(a,b):
    z=0
    while b:
        if b&1: z ^= a
        b >>= 1
        a <<= 1
        if a&16: a ^= 0b10011
    return z

def power(a,n):
    z=1
    for _ in range(n): z=mul(z,a)
    return z

M=np.array([[mul(a,b) for b in range(q)] for a in range(q)],dtype=np.uint8)
assert all(len(set(M[a]))==q for a in range(1,q))
E=[a for a in range(q) if power(a,q0)==a]
U=[a for a in range(1,q) if power(a,q0+1)==1]
P=[(1,0)]+[(0,y) for y in U]
C={(mul(a,x),a) for a in E for x in [0]+U}
print('E =',E,'U =',U,'P =',P,'C =',sorted(C))

def det(p,d): return mul(p[0],d[1]) ^ mul(p[1],d[0])
D={}
for i,j in combinations(range(r),2):
    d=tuple(a^b for a,b in zip(P[i],P[j]))
    norm=min((mul(t,d[0]),mul(t,d[1])) for t in range(1,q))
    D.setdefault(norm,[]).append((i,j))
linehist=Counter()
for d in D:
    c=Counter(det(p,d) for p in C)
    assert len(c)==q
    linehist.update(c.values())
print('directions:',len(D),'plane line occupancy:',dict(sorted(linehist.items())))
# Exhaustive independence number in the plane (19 vertices, no solver).
points=sorted(C)
adj=[sum(1<<j for j,y in enumerate(points) if i!=j and any(det((x[0]^y[0],x[1]^y[1]),d)==0 for d in D)) for i,x in enumerate(points)]
best=0; bestmask=0
for mask in range(1<<len(points)):
    if mask.bit_count()<=best: continue
    if all(not (mask & adj[i]) for i in range(len(points)) if mask>>i&1):
        best=mask.bit_count(); bestmask=mask
I={x for i,x in enumerate(points) if bestmask>>i&1}
print('plane alpha:',best,'plane vc:',len(C)-best,'independent set:',sorted(I))
# Enumerate all points of L, not just quotient fibres.
ids=np.arange(q**(r-1),dtype=np.uint32)
y=np.array([(ids>>(4*i))&15 for i in range(r-1)],dtype=np.uint8)
y=np.vstack((y,np.bitwise_xor.reduce(y,axis=0)))
image=np.zeros((2,len(ids)),dtype=np.uint8)
for i,p in enumerate(P):
    for t in range(2): image[t]^=M[p[t],y[i]]
lookup=np.zeros((q,q),dtype=bool)
for p in C: lookup[p]=True
S=y[:,lookup[tuple(image)]]
imageS=image[:,lookup[tuple(image)]]
print('full L:',len(ids),'S:',S.shape[1],'e:',S.shape[1]-q**(r-2))

def project(Y,keep):
    z=np.zeros(Y.shape[1],dtype=np.uint32)
    for k,i in enumerate(keep): z |= Y[i].astype(np.uint32)<<(4*k)
    return z

hist=Counter()
for i,j in combinations(range(r),2):
    cnt=np.bincount(project(S,[k for k in range(r) if k not in (i,j)]),minlength=q**(r-2))
    assert cnt.min()>=1
    hist.update(map(int,cnt))
print('full line occupancy (all coordinate types):',dict(sorted(hist.items())))
# Lower certificate for alpha: explicit independent subset, checked by projections.
ilookup=np.zeros((q,q),dtype=bool)
for p in I: ilookup[p]=True
A=S[:,ilookup[tuple(imageS)]]
for i,j in combinations(range(r),2):
    assert len(np.unique(project(A,[k for k in range(r) if k not in (i,j)])))==A.shape[1]
# Upper certificate for alpha: partition S into disjoint cliques by
# assigning 0 to the first ray, then grouping by fixed outside coordinates.
rays=[{(mul(a,x),a) for a in E if a!=0} for x in [0]+U]
rays[0].add((0,0))
used=np.zeros(S.shape[1],dtype=bool); ncliques=0; cliquehist=Counter()
for R in rays:
    assert len(R)>=2
    p=next(p for p in R if p!=(0,0))
    d=next(d for d in D if det(p,d)==0)
    i,j=D[d][0]
    mask=np.array([tuple(v) in R for v in imageS.T])
    assert not np.any(mask&used)
    used|=mask
    counts=np.unique(project(S[:,mask],[k for k in range(r) if k not in (i,j)]),return_counts=True)[1]
    assert np.all(counts==len(R))
    ncliques+=len(counts); cliquehist.update(map(int,counts))
assert used.all() and ncliques==A.shape[1]
print('full clique partition:',dict(sorted(cliquehist.items())))
print('full alpha (matching lower/upper certificates):',ncliques,'vc:',S.shape[1]-ncliques)
# Count external neighbours directly. Every nonzero coordinate change
# exits L; uint8 is sufficient since each a has at most r neighbours.
k=np.zeros(q**r,dtype=np.uint8)
sids=project(S,range(r))
for i in range(r):
    for delta in range(1,q): k[sids ^ (delta<<(4*i))]+=1
allhist=np.bincount(k,minlength=r+1)
allhist[0]-=q**(r-1) # Remove L, whose points all have k=0.
print('external N_k:',dict(enumerate(map(int,allhist))))
N=int(sum(allhist[2:])); e=S.shape[1]-q**(r-2)
print('N_ge_2:',N,'N_ge_2/e:',N//e,'bound:',r*(q+r-2)//2)
assert sum(allhist)==q**r-q**(r-1)
assert sum(i*int(n) for i,n in enumerate(allhist))==r*(q-1)*S.shape[1]
assert sum(comb(i,2)*int(n) for i,n in enumerate(allhist))==sum(u*(u-1)*v for u,v in hist.items())
assert N<=e*r*(q+r-2)//2
assert e==(q0-1)*q**(r-3) and S.shape[1]-ncliques==(q0*q0-3)*q**(r-3)
print('ALL ASSERTIONS PASSED')

```

### Anhang B – unveränderte Rohausgabe

```text
E = [0, 1, 6, 7] U = [1, 8, 10, 12, 15] P = [(1, 0), (0, 1), (0, 8), (0, 10), (0, 12), (0, 15)] C = [(0, 0), (0, 1), (0, 6), (0, 7), (1, 1), (2, 7), (3, 7), (4, 6), (5, 6), (6, 6), (7, 7), (8, 1), (9, 6), (10, 1), (11, 7), (12, 1), (13, 7), (14, 6), (15, 1)]
directions: 6 plane line occupancy: {1: 90, 4: 6}
plane alpha: 6 plane vc: 13 independent set: [(0, 1), (1, 1), (2, 7), (3, 7), (4, 6), (5, 6)]
full L: 1048576 S: 77824 e: 12288
full line occupancy (all coordinate types): {1: 921600, 4: 61440}
full clique partition: {3: 20480, 4: 4096}
full alpha (matching lower/upper certificates): 24576 vc: 53248
external N_k: {0: 9461760, 1: 5529600, 2: 737280, 3: 0, 4: 0, 5: 0, 6: 0}
N_ge_2: 737280 N_ge_2/e: 60 bound: 60
ALL ASSERTIONS PASSED
```
