# Auftrag M — Satz Q, Fall b: Faktor 4 mit explizitem Rest

**Status: Beweis zur unabhängigen Gegenlese, keine Repo-Statusänderung.**

**Ergebnis.** Für jeden lochfreien echten 3-Schnitt gilt

$$\boxed{\operatorname{nzh}(C)\le 4k_C+R_C,\qquad R_C=\max\left(0,\frac{Z_C-(q-4)k_C}{q-1}\right).}$$

Der reine Faktor 4 ist falsch, und sogar jeder reine Faktor kleiner als 6 ist falsch. Der Rest lässt sich jedoch ohne doppelte Buchung in der Q3/Q4-Kette absorbieren. Bei unveränderten D3/D4 ergeben sich für echte Arrays auf der Diagonale folgende zertifizierte Untergrenzen (sechs Nachkommastellen, abgerundet):

| für alle $q\ge Q$ | $\Delta(q,q+2,q)/q^{q-2}$ mindestens |
|---:|---:|
| 34 500 000 | 3,000010 |
| $10^8$ | 3,001718 |
| $10^9$ | 3,003407 |
| $10^{10}$ | 3,003946 |
| asymptotischer unterer Grenzkoeffizient (liminf) | 3,004196 |

Die Schwelle 34 500 000 ist hinreichend, nicht als minimal behauptet. Die Werte liegen nahe am in der Auftragsdatei vorgerechneten hypothetischen restfreien Faktor 4, sind aber **mit** dem Rest bewiesen.

## 0. Lesebasis und Rahmen

**Status: dokumentierte Lesung.** `Justus42/covering-arrays-theory`, `main`, fixierter Commit [`51b4a145aa009ce759ebc1f64ec3974385b83793`](https://github.com/Justus42/covering-arrays-theory/commit/51b4a145aa009ce759ebc1f64ec3974385b83793). Lesung am 09.12.2026.

Unter `docs/fernziel/` gelesen: `AUFTRAG_R3_TQ_FALL_B.md` vollständig; `claude/R3_TQ_DICHOTOMIE_FABLE.md` (Q1–Q4, §7 und Prüfungen); `R3_TQ_KONSTANTE_OPT_CHATGPT.md` (D3/D4 einschließlich Rollen); `R3_TQ_STABILITAET_CHATGPT.md` (Definitionen und lokale Voraussetzungen); `R3_TQ_DICHOTOMIE_ABNAHME_CLAUDE.md` und `R3_TQ_GEGENLESE_Q_ABNAHME_CLAUDE.md`; `ideen/TQ_Q_KONSTANTE_SZENARIEN_AUSGABE.txt`. Die Szenarien dienen nur als Vergleich, der zugehörige fremde Rechencode wurde nicht verwendet. D3 und D4 werden exakt wie in der abgenommenen Fassung von Q benutzt, nicht neu bewiesen oder verändert. Keine Literaturrecherche, keine Repo-Änderung, keine Arbeit am Parallelauftrag N.

Notation wie Q: $q\ge3$, $n=q+2$, $B=q^q$, $J=\binom n2$, $d=|S|-B$, $K=\sum_C k_C= qJd/3$. Lochfreiheit eines 3-Schnitts bedeutet, dass jede seiner $3q$ Koordinatenebenen mindestens einen Punkt besitzt. $k_C=|C|-q\ge0$, und je Ebenenklasse gilt $\sum_F(m_F-1)=k_C$. Die beiden Typen Z (Zweierfläche, $m_F=2$) und H (beide Projektionsgrößen mindestens $3q/4$) sind für $q\ge3$ disjunkt. $Z_C$ bezeichnet das Defizitkonto, nicht die Zahl der Z-Flächen. Mit $X_C=\sum_F(a_Fb_F-m_F)$ gilt $Z_C=3qk_C-X_C$. $T_C$ zählt Außenpunkte, deren drei Koordinatengeraden den Schnitt treffen. Für aktive Schnitte gilt

$$\rho_C=\frac{Z_C}{qk_C}+\frac{3T_C}{(q+2)k_C}.$$

Neutrale Schnitte haben keine Kirschen und $X_C=Z_C=T_C=0$; es wird nicht durch $k_C=0$ geteilt.

## 1. Teilfrage 1 — lokale Ungleichung und Extremfälle

### M1. Exakte Verlustzerlegung (Beweis)

Im Folgenden steht $k=k_C$. Sei $\nu$ die Zahl der Nichtsingleton-Ebenen, und definiere

$$D_C=\sum_{F:m_F\ge2}(m_F-2)=3k-\nu,\qquad L_C=\#\{p\in C:j_p\in\{1,2\}\},$$

wobei $j_p$ wie bei Q2 die Zahl der Nichtsingleton-Ebenen durch den Punkt ist. Weil $j_p\in\{0,1,2,3\}$, gilt $j_p-\binom{j_p}{2}=1$ genau für $j_p=1,2$, sonst null. Außerdem $\sum_p j_p=3k+\nu=6k-D_C$. Die Kirschenzahl ist exakt $\sum_p\binom{j_p}{2}=\operatorname{zh}(C)+\operatorname{nzh}(C)$. Zusammen:

$$\boxed{6k-\operatorname{nzh}(C)=D_C+L_C+\operatorname{zh}(C).}\tag{M1}$$

Die beiden Verluste aus dem ursprünglichen Fall b sind damit einzeln identifiziert:

- $\binom{j}{2}\le j$: Gleichheit bei $j=0,3$, Verlust genau eins bei $j=1,2$; Gesamtverlust $L_C$.
- $m\le2(m-1)$ für $m\ge2$: Gleichheit bei $m=2$, Verlust $m-2$; Gesamtverlust $D_C$.
- Der weitere Verlust bei der Abschätzung nur der ungemischten durch alle Kirschen ist $\operatorname{zh}(C)$.

### M2. Projektionsertrag bezahlt die großen Flächen (Beweis)

Für jede Nichtsingleton-Ebene gilt

$$a_Fb_F-m_F\le(q+1)(m_F-2)+2.\tag{M2a}$$

Für $2\le m=m_F\le q$ ist $a_F,b_F\le m$ und damit $a_Fb_F-m\le m(m-1)$. Die Differenz zwischen rechter Seite und $m(m-1)$ ist $(m-2)(q-m)\ge0$. Für $m\ge q$ gilt $a_Fb_F-m\le q^2-m\le q^2-q$, während die rechte Seite monoton in $m$ steigt und bei $m=q$ den Wert $q^2-q$ besitzt. Singleton-Ebenen liefern null.

Summieren von M2a und $\nu=3k-D_C$ ergibt

$$X_C\le(q+1)D_C+2\nu=(q-1)D_C+6k.$$

Mit M1 folgt unmittelbar

$$\begin{aligned}
(q-1)\operatorname{nzh}(C)&\le6(q-1)k-X_C+6k\\
&=6qk-X_C=3qk+Z_C,\\
\operatorname{nzh}(C)&\le4k+\frac{Z_C-(q-4)k}{q-1}.
\end{aligned}\tag{M2b}$$

Die letzte Abschätzung ist sogar mit signiertem Rest richtig. Für den verlangten nichtnegativen Rest wähle ich

$$R_C=\frac{[Z_C-(q-4)k_C]_+}{q-1}.\tag{M2}$$

Zusätzlich bleibt das Minimum mit $6k_C$ aus M1 gültig. Ich verwende zur einfacheren expliziten Auflösung von Q3 nur M2. Der Rest verschwindet genau dann, wenn $Z_C\le(q-4)k_C$. Der Weg benutzt keine Stabilitätsannahme und gilt auch für kleine $q$. M2a ist bei $m=2$ und $m=q$ mit beiden vollen jeweils möglichen Projektionen scharf.

### M3. Schärfe und Hindernis (Beweis)

**Faktor 6, für jedes $q\ge3$.** Setze mit zyklischen Koordinaten

$$C_* = \{(a,a,a):a\in\mathbb Z/q\mathbb Z\}\cup\{(a,a+1,a+2):a\in\mathbb Z/q\mathbb Z\}.$$

Es sind zwei disjunkte Diagonalen. Jede Ebene hat genau zwei Punkte und beide Projektionen haben Größe zwei. Also $k=q$, $j_p=3$ an allen $2q$ Punkten, alle Ebenen sind Z, keine ist H, und alle Kirschen sind ungemischt. Folglich $D_C=L_C=\operatorname{zh}=0$, $\operatorname{nzh}=6k$, $X_C=6q$, $Z_C=3qk-6k$ und $R_C=2k$. Hier sind sowohl M1 als auch M2b exakt scharf. Insbesondere gibt es **keinen** universellen reinen Faktor $c_b\in[4,6)$, auch nicht asymptotisch in $q$.

Dieser lokale Zeuge lässt sich tatsächlich zu einem echten Array der verlangten Dimension erweitern: fixiere in $[q]^{q+2}$ die $q-1$ äußeren Koordinaten eines 3-Schnitts, belege ihn mit $C_*$ und belege alle Punkte außerhalb dieses Schnitts. Jede 2-Fläche, die nicht ganz im Schnitt liegt, enthält einen belegten Außenpunkt; jede ganz darin liegende ist durch Lochfreiheit von $C_*$ getroffen. Damit ist der Einwand, es könne sich nur um ein unzulässiges lokales Profil handeln, ausgeschlossen. Die Erweiterung beansprucht keinen kleinen globalen Überschuss.

**Faktor 4 ohne Rest ist in seiner Gültigkeitsklasse als universelle Konstante scharf:** K2 bei $q=4$, also $C=\{(x,y,z):x+y+z=0\pmod4\}$. Jede Ebene hat vier Punkte und beide Projektionen sind voll, alle Ebenen H. $k=12$, $\operatorname{nzh}=48=4k$, $Z_C=0$, $R_C=0$, M2b ist Gleichheit. Für K2 bei $q=3$ ist dagegen $\operatorname{nzh}=27=4\cdot6+3$, also wiederum M2b scharf, diesmal mit Rest 3. Für $q>4$ ist die restfreie Schranke an K2 nicht mehr Gleichheit; eine asymptotische Schärfeaussage über die Klasse $R_C=0$ wird nicht beansprucht.

Damit ist Teilfrage 1 in der ausdrücklich zugelassenen Restform geschlossen; die restfreie Variante ist widerlegt. Die Abbruchalternative eines reinen Faktors zwischen 4 und 6 ist unmöglich. Weiter mit der verlangten Restbilanz, nicht mit einer weiteren lokalen Suchrunde.

## 2. Teilfrage 2 — Q3/Q4 mit gekoppeltem Rest

### M4. Gekoppelte Ungleichung (Beweis auf Grundlage von Q1, Q2a und D3/D4)

Fixiere eine ganzzahlige Schwelle $Q$ (in der Rechnung mindestens $30\cdot10^6$) und betrachte alle $q\ge Q$. Die folgenden Größen sind rational und einheitlich für diese $q$:

$$U=1/100,\quad \delta=20/\lfloor\sqrt Q\rfloor+300/Q,\quad e=10/\lfloor\sqrt Q\rfloor+250/Q,$$
$$\alpha=Q/(Q-1),\qquad H=4/(Q-1)+(6+200/99)/Q.$$

Für jede Schwelle $0<s\le U-\delta$ setze $u=s+\delta$, gut wenn $\rho_C\le1+s$, schlecht sonst. Die wirkliche D4-Toleranz ist höchstens $u$, sodass die bereits abgenommenen Q2a-Bilanzen mit diesem gegebenenfalls größeren $u$ gelten. Insbesondere

$$\operatorname{zh}(C)-\operatorname{nzh}(C)\ge (2-84u)q-2,\quad (1-u)q\le k_C\le(1+2u)q$$

für gute aktive Schnitte. Setze $b(s)=K_b(s)/K$, $\theta(u)=(2-84u)/(1+2u)$ und

$$y_C=\rho_C-1+e,\qquad y=\bar\rho-1+e=\frac{1}{K}\sum_C k_C y_C.$$

D3 liefert $y_C\ge0$. $K>0$ für echte Arrays folgt aus der abgenommenen Bilanz Q4 (bei $d=0$ widerspricht deren positive rechte Seite der Null links).

**Restkontrolle.** Aus $T_C\ge0$ und $Z_C/(qk_C)\le\rho_C$ ergibt sich

$$R_C\le\frac q{q-1} k_C[\rho_C-1+4/q]_+\le \alpha k_Cy_C+\frac{4k_C}{Q-1}.$$

Die zweite Ungleichung gilt auch, wenn der Inhalt der positiven Klammer negativ ist, da $y_C\ge0$ und $e\ge0$. Daher

$$\sum_{C\,\mathrm{schlecht}}R_C\le \alpha K y +4K_b/(Q-1).\tag{M4a}$$

Q1 lautet $\sum_C(\operatorname{zh}-\operatorname{nzh})\le\sum_{F\in Z\cup H}m_F\le2Jd=6K/q$. Genau wie in Q3 kann man auf der schlechten Seite $\operatorname{zh}\ge0$ verwerfen, aber nun M2 statt des Faktors 6 benutzen:

$$4K_b+\sum_{C\,\mathrm{schlecht}}R_C\ge\sum_{C\,\mathrm{gut}}[(2-84u)q-2]-6K/q.$$

Die Summe rechts ist über aktive gute Schnitte zu nehmen. Aus deren Größenintervall folgt

$$4b(s)+\alpha y+4b(s)/(Q-1)\ge\theta(u)(1-b(s))-\frac{2(1-b(s))}{(1-u)q}-\frac6q.$$

Da $b(s)\le1$, $u\le U$, $q\ge Q$, ergibt sich die einheitliche gekoppelte Abschätzung

$$\boxed{(4+\theta(u))b(s)\ge\theta(u)-\alpha y-H.}\tag{M4}$$

Insbesondere ist nicht behauptet, dass die alte restfreie $\kappa_4$-Quote gilt. Der Abzug hängt von derselben globalen Quote ab, die in Q4 benutzt wird.

### M5. Explizite Auflösung durch Integration (Beweis)

Setze

$$f(u)=\frac{\theta(u)}{4+\theta(u)}=\frac{1-42u}{3-38u},\qquad g(u)=\frac1{4+\theta(u)}=\frac{1+2u}{6-76u}.$$

Mit der überschussgewichteten Verteilung von $\rho_C$ ist $b(s)$ die Wahrscheinlichkeit von $\rho_C-1>s$. Wegen $y_C\ge0$ gilt punktweise $\int_0^{U-\delta}\mathbf1_{\{\rho_C-1>s\}}\,ds\le y_C$. Damit

$$y\ge \int_0^{U-\delta} b(s)\,ds.$$

M4 dividiert durch $4+\theta>0$ und integriert mit $u=s+\delta$:

$$y\ge I-(\alpha y+H)A,\qquad I=\int_\delta^U f(u)\,du,\quad A=\int_\delta^U g(u)\,du.$$

Somit ist die Kopplung explizit aufgelöst:

$$\boxed{\bar\rho\ge1+a(Q),\qquad a(Q)=\frac{I-HA}{1+\alpha A}-e.}\tag{M5}$$

Dies ist die neue Version der Q3/Q4-Mittelwertrechnung. $b(s)$ selbst besitzt aus M4 nur eine von $\bar\rho$ abhängige Schranke. Es wird keine unabhängige restfreie schlechte Quote zusätzlich postuliert.

**Keine Doppelbuchung:** M4a setzt den tatsächlich vorhandenen $Z_C$-Rest ausschließlich durch eine obere Schranke in der Variablen $y$ an. Die Summe wird durch den vorhandenen Wert $y$ begrenzt, nicht durch einen separat angenommenen neuen Defizittopf. M5 löst genau diese Abhängigkeit auf, indem der Term $\alpha A y$ auf die linke Seite gebracht wird. Erst der dadurch erhaltene *eine* untere Wert für $\bar\rho$ wird in Q4 eingesetzt. Weder $Z$ noch $G$ noch $T_C$ wird zu diesem Wert nochmals addiert; auch kein Rest wird von einem bereits festgelegten unteren $\bar\rho$ abgezogen. Insbesondere bleibt die ursprüngliche Identität $\sum_C Z_C=qZ$ unangetastet, und $\sum_C T_C\le(n/3)G$ wird nur wie in Q4 gebraucht. Der gesamte Rest kostet den Nenner $1+\alpha A$ sowie den endlichen Term $HA$ (und die gewählte D3-Fehlerreserve $e$), statt als zusätzliche unabhängige Erhöhung von $Z+G$ zu erscheinen.

### M6. Q4-Abschluss (Beweis auf Grundlage der abgenommenen globalen Bilanz)

Q4 liefert unverändert $Z+G\ge \bar\rho qJd/3$ und

$$(qJ+q+1)d=(q-1)B+n_0+Z+G+qP_1,$$

mit $n_0,P_1\ge0$. Verwende einmal M5, daraus

$$d\ge\frac{(q-1)B}{qJ(2/3-a(Q)/3)+q+1}.$$

Für die unten zertifizierten Schwellen gilt $0<a(Q)<2$, also ist der Nenner positiv. Nach Normierung mit $B/q^2=q^{q-2}$ ist der Nenner $(1+3/q+2/q^2)(1/3-a(Q)/6)+(q+1)/q^3$. Dieser ist höchstens $1/3-a(Q)/6+3/Q$, und der Zähler mindestens $1-1/Q$. Damit erhalten wir für alle $q\ge Q$

$$\boxed{\frac{\Delta(q,q+2,q)}{q^{q-2}}\ge c(Q)=\frac{1-1/Q}{1/3-a(Q)/6+3/Q}.}\tag{M6}$$

Kein Eingriff in D3/D4. Es wird dieselbe globale Q4-Bilanz wie in Fable benutzt; lediglich die Herleitung der unteren mittleren Quote ist ersetzt.

## 3. Teilfrage 3 — explizite Konstanten

**Status: Beweis (rationale Zertifizierung).** Setze $\ell=\ln((3-38\delta)/(3-38U))\ge0$. Direktes Integrieren ergibt

$$I=\frac{21}{19}(U-\delta)-\frac{22}{361}\ell,\qquad A=-\frac{U-\delta}{38}+\frac{11}{722}\ell.$$

Für die Rechnung verwende ich bei $r=(3-38\delta)/(3-38U)$ und $z=(r-1)/(r+1)$ die exakte rationale Einschließung

$$L_{20}=2\sum_{i=0}^{19}\frac{z^{2i+1}}{2i+1}\le\ln r\le L_{20}+\frac{2z^{41}}{41(1-z^2)}.$$

Die obere Einschließung gibt gleichzeitig $I_\mathrm{lo}\le I$ und $A_\mathrm{hi}\ge A$. Da $I_\mathrm{lo}-H A_\mathrm{hi}>0$ in allen ausgewerteten Fällen, ist

$$a_\mathrm{lo}=\frac{I_\mathrm{lo}-H A_\mathrm{hi}}{1+\alpha A_\mathrm{hi}}-e\le a(Q).$$

M6 ist monoton in $a$ im hier positiven Nennerbereich. Der Code rechnet mit `Fraction` und rundet erst die untere Schranke für $c$ durch ganzzahlige Division nach unten. Die nicht gerundeten float-Diagnostika im Rohoutput werden nicht zur Entscheidung verwendet. Für den Grenzwert wird $\delta=e=H=0$, $\alpha=1$ eingesetzt. Das zertifiziert den Grenzwert der unteren Schranken, nicht eine exakte asymptotische CAN-Konstante.

| $Q$ | zertifiziertes $c(Q)$ (abgerundet) | Vergleich mit dem hypothetischen reinen Faktor 4 (Auftragsdatei, ungeprüft als restfreies Szenario) |
|---:|---:|---:|
| $10^8$ | 3,001718 | ca. 3,001724 |
| $10^9$ | 3,003407 | ca. 3,003414 |
| $10^{10}$ | 3,003946 | ca. 3,003954 |
| $\infty$ | 3,004196 | ca. 3,004204 |

Die leichte Differenz ist insbesondere die Restabsorption in M5 sowie die hier gewählte konservative endliche Rechnung. Für $Q=34\,500\,000$ ist $c\ge3,000010>3$ exakt zertifiziert. Für $Q=34\,000\,000$ gibt die gewählte Formel noch keinen Gewinn über 3. Das ist keine untere Schranke an die mögliche Schwelle anderer Abschätzungen.

## 4. Prüfpflicht — eigener Code und Rohausgabe

**Status: ausgeführte exakte Teilprüfungen, keine Ersetzung des allgemeinen Beweises durch Tests.** Die Punktmengen $S_2$ und $S_3(q)$ werden aus ihren Koordinaten konstruiert (wie B3); K2 aus der Kongruenz, der Extremzeuge aus M3. Alle Ebenen und ihre beiden Projektionen, alle Kirschen an tatsächlichen Punkten, $Z_C,T_C$ und $R_C$ werden unabhängig ausgezählt. Bei $q=3,4$ wurde zusätzlich für **jede** mögliche Punktzahl $m=q,\ldots,q^3$ je eine zufällige lochfreie echte Menge erzeugt, bei $q=5,8,16$ je eine weitere pro getesteter Alphabetgröße. Die zufällige lochfreie Grundmenge besteht aus zwei zufälligen Permutationen relativ zur ersten Achse; zusätzliche Punkte werden ohne Zurücklegen gewählt. Fixierter Seed 20261209. Geprüft werden M1, M2 und der alte Faktor 6. Die großen globalen Schwellen werden durch den Beweis und rationale Arithmetik, nicht durch vollständige große Arrays getestet.

Bei $S_2$ ist $q=3$ typologisch ein Sonderfall (die beiden großen Ebenen sind selbst Zweierflächen); die gemischten Kirschen sind dort null. Das berührt Q2a nicht, das nur im D4-Bereich für sehr großes $q$ angewandt wird. Die kleinen Fälle dienen allein der lokalen Prüfpflicht.

Die lokalen Ausgabe-Spalten sind `q Name |C| k zh nzh Z T R rho`; `None` bedeutet neutraler Schnitt. Alle lokalen Werte einschließlich R sind exakt.

```python
from fractions import Fraction as F
from itertools import product, combinations
from collections import Counter
from random import Random
from math import isqrt, comb

rng=Random(20261209)
def stats(q,S):
    k=len(S)-q
    planes={}; pairs={}
    for i in range(3):
        js=[j for j in range(3) if j!=i]
        pairs[i]={tuple(p[j] for j in js) for p in S}
        for v in range(q):
            A=[p for p in S if p[i]==v]
            m=len(A); a,b=(len({p[j] for p in A}) for j in js)
            assert m>=1
            planes[i,v]=(m,a,b)
        assert sum(planes[i,v][0]-1 for v in range(q))==k
    nu=sum(m>1 for m,a,b in planes.values())
    D=sum(m-2 for m,a,b in planes.values() if m>1)
    X=sum(a*b-m for m,a,b in planes.values())
    Z=3*q*k-X
    T=sum(p not in S and all(tuple(p[j] for j in range(3) if j!=i) in pairs[i] for i in range(3)) for p in product(range(q),repeat=3))
    zh=nzh=loss=0
    for p in S:
        active=[planes[i,p[i]] for i in range(3) if planes[i,p[i]][0]>1]
        j=len(active); loss+=j-comb(j,2)
        for A,B in combinations(active,2):
            z=lambda P:P[0]==2
            h=lambda P:4*min(P[1:])>=3*q
            if (z(A) and h(B)) or (z(B) and h(A)): zh+=1
            else: nzh+=1
    R=max(F(0),F(Z-(q-4)*k,q-1))
    assert D==3*k-nu
    assert 6*k-nzh==D+loss+zh
    assert X<=(q-1)*D+6*k
    assert nzh<=4*k+R and nzh<=6*k
    rho=F(Z,q*k)+F(3*T,(q+2)*k) if k else None
    if k and q>=24:
        e=F(10,isqrt(q))+F(250,q)
        assert rho>=1-e and R<=F(q,q-1)*k*(rho-1+e)+F(4*k,q-1)
    return k,zh,nzh,Z,T,R,rho

def show(q,name,S):
    print(q,name,len(S),*stats(q,S))

for q in (3,4,5,8,16):
    A=set(range(q))
    S2={(0,b,b) for b in A if b}|{(a,0,(a+1)%q) for a in A if a}
    S3={(0,b,b) for b in A}|{(a,0,a) for a in A if a}
    K2={(a,b,(-a-b)%q) for a,b in product(A,repeat=2)}
    D2={(a,a,a) for a in A}|{(a,(a+1)%q,(a+2)%q) for a in A}
    for name,S in [('S2',S2),('S3',S3),('K2',K2),('2diag',D2)]:show(q,name,S)
    assert stats(q,D2)[2]==6*q
    # Independent random permutations guarantee hole freedom; add random distinct rows.
    b=list(range(q));c=b.copy();rng.shuffle(b);rng.shuffle(c)
    base={(a,b[a],c[a]) for a in A}; rest=sorted(set(product(A,repeat=3))-base)
    sizes=range(q,q**3+1) if q in (3,4) else (q+q//2,)
    for m in sizes:show(q,'random',base|set(rng.sample(rest,m-q)))

# Rational ln enclosure via 2*atanh(z), no floating point decisions.
def ln_bounds(r):
    z=(r-1)/(r+1); assert 0<=z<1
    N=20
    lo=2*sum((z**(2*i+1)/ (2*i+1) for i in range(N)),F(0))
    hi=lo+2*z**(2*N+1)/((2*N+1)*(1-z*z))
    return lo,hi

def constants(Q):
    U=F(1,100)
    if Q is None: delta=e=L=F(0); alpha=F(1); inv=F(0)
    else:
        inv=F(1,Q);delta=F(20,isqrt(Q))+300*inv;e=F(10,isqrt(Q))+250*inv
        L=F(4,Q-1)+(6+F(200,99))*inv;alpha=F(Q,Q-1)
    assert delta<U
    lo,hi=ln_bounds((3-38*delta)/(3-38*U))
    I=F(21,19)*(U-delta)-F(22,361)*hi
    J=-(U-delta)/38+F(11,722)*hi
    assert I>L*J>=0
    a=(I-L*J)/(1+alpha*J)-e
    c=(1-inv)/(F(1,3)-a/6+3*inv)
    return I,J,a,c

def down(x,n=6):
    k=x.numerator*10**n//x.denominator
    return f'{k//10**n}.{k%10**n:0{n}d}'
for Q in (30_000_000, 32_000_000, 34_000_000, 34_500_000, 35_000_000,10**8,10**9,10**10,None):
    I,J,a,c=constants(Q)
    print('Q',Q,'I',down(I,9),'J_upper~',float(J),'a',float(a),'c_down',down(c),'c>3',c>3)

```

Tatsächliche vollständige Rohausgabe:

```text
3 S2 4 1 0 2 3 0 2 1
3 S3 5 2 4 1 2 2 2 14/15
3 K2 9 6 0 27 0 18 3 9/5
3 2diag 6 3 0 18 9 0 6 1
3 random 3 0 0 0 0 0 0 None
3 random 4 1 0 4 7 0 4 7/3
3 random 5 2 0 7 14 0 8 7/3
3 random 6 3 0 16 16 0 19/2 16/9
3 random 7 4 3 12 26 1 15 139/60
3 random 8 5 2 22 32 2 37/2 178/75
3 random 9 6 3 22 42 1 24 73/30
3 random 10 7 1 29 48 2 55/2 86/35
3 random 11 8 0 31 50 5 29 59/24
3 random 12 9 4 32 61 4 35 341/135
3 random 13 10 0 39 54 11 32 123/50
3 random 14 11 0 42 72 7 83/2 141/55
3 random 15 12 0 45 93 3 105/2 41/15
3 random 16 13 0 48 90 8 103/2 174/65
3 random 17 14 0 51 108 4 61 96/35
3 random 18 15 0 54 114 6 129/2 208/75
3 random 19 16 0 57 120 8 68 14/5
3 random 20 17 0 60 138 4 155/2 242/85
3 random 21 18 0 63 144 6 81 43/15
3 random 22 19 0 66 156 5 175/2 55/19
3 random 23 20 0 69 174 1 97 293/100
3 random 24 21 0 72 180 3 201/2 103/35
3 random 25 22 0 75 192 2 107 163/55
3 random 26 23 0 78 204 1 227/2 343/115
3 random 27 24 0 81 216 0 120 3
4 S2 6 2 4 0 8 0 8/3 1
4 S3 7 3 6 1 6 3 2 1
4 K2 16 12 0 48 0 48 0 2
4 2diag 8 4 0 24 24 0 8 3/2
4 random 4 0 0 0 0 0 0 None
4 random 5 1 0 3 6 0 2 3/2
4 random 6 2 0 8 19 0 19/3 19/8
4 random 7 3 0 13 28 0 28/3 7/3
4 random 8 4 2 14 31 1 31/3 33/16
4 random 9 5 2 18 41 1 41/3 43/20
4 random 10 6 1 26 49 2 49/3 53/24
4 random 11 7 3 30 59 1 59/3 61/28
4 random 12 8 6 26 74 2 74/3 39/16
4 random 13 9 6 29 74 5 74/3 7/3
4 random 14 10 10 32 80 5 80/3 9/4
4 random 15 11 7 38 89 6 89/3 101/44
4 random 16 12 1 47 105 4 35 113/48
4 random 17 13 0 51 107 9 107/3 125/52
4 random 18 14 6 48 121 9 121/3 139/56
4 random 19 15 0 57 111 15 37 47/20
4 random 20 16 0 60 130 13 130/3 39/16
4 random 21 17 0 63 132 18 44 42/17
4 random 22 18 0 66 152 15 152/3 91/36
4 random 23 19 0 69 177 9 59 195/76
4 random 24 20 0 72 177 15 59 207/80
4 random 25 21 0 75 178 19 178/3 18/7
4 random 26 22 0 78 179 25 179/3 229/88
4 random 27 23 4 77 213 17 71 247/92
4 random 28 24 0 84 204 24 68 21/8
4 random 29 25 0 87 211 27 211/3 53/20
4 random 30 26 0 90 233 23 233/3 279/104
4 random 31 27 0 93 248 22 248/3 73/27
4 random 32 28 0 96 256 24 256/3 19/7
4 random 33 29 0 99 271 23 271/3 317/116
4 random 34 30 0 102 270 30 90 11/4
4 random 35 31 0 105 293 25 293/3 343/124
4 random 36 32 0 108 323 17 323/3 357/128
4 random 37 33 0 111 315 27 105 123/44
4 random 38 34 0 114 338 22 338/3 191/68
4 random 39 35 0 117 353 21 353/3 79/28
4 random 40 36 0 120 376 16 376/3 17/6
4 random 41 37 0 123 375 23 125 421/148
4 random 42 38 0 126 390 22 130 217/76
4 random 43 39 0 129 405 21 135 149/52
4 random 44 40 0 132 420 20 140 23/8
4 random 45 41 0 135 435 19 145 473/164
4 random 46 42 0 138 450 18 150 81/28
4 random 47 43 0 141 465 17 155 499/172
4 random 48 44 0 144 480 16 160 32/11
4 random 49 45 0 147 503 11 503/3 35/12
4 random 50 46 0 150 510 14 170 269/92
4 random 51 47 0 153 525 13 175 551/188
4 random 52 48 0 156 540 12 180 47/16
4 random 53 49 0 159 555 11 185 577/196
4 random 54 50 0 162 570 10 190 59/20
4 random 55 51 0 165 585 9 195 201/68
4 random 56 52 0 168 600 8 200 77/26
4 random 57 53 0 171 615 7 205 629/212
4 random 58 54 0 174 630 6 210 107/36
4 random 59 55 0 177 645 5 215 131/44
4 random 60 56 0 180 660 4 220 167/56
4 random 61 57 0 183 675 3 225 227/76
4 random 62 58 0 186 690 2 230 347/116
4 random 63 59 0 189 705 1 235 707/236
4 random 64 60 0 192 720 0 240 3
5 S2 8 3 6 0 15 0 3 1
5 S3 9 4 8 1 12 4 2 36/35
5 K2 25 20 0 75 0 100 0 15/7
5 2diag 10 5 0 30 45 0 10 9/5
5 random 7 2 0 8 21 1 19/4 81/35
8 S2 14 6 12 0 48 0 24/7 1
8 S3 15 7 14 1 42 7 2 21/20
8 K2 64 56 0 192 0 448 0 12/5
8 2diag 16 8 0 48 144 0 16 9/4
8 random 12 4 0 19 84 0 68/7 21/8
16 S2 30 14 28 0 224 0 56/15 1
16 S3 31 15 30 1 210 15 2 25/24
16 K2 256 240 0 768 0 3840 0 8/3
16 2diag 32 16 0 96 672 0 32 21/8
16 random 24 8 0 27 337 0 241/15 337/128
Q 30000000 I 0.001645897 J_upper~ 0.001173117121188668 a -0.00019018201502617855 c_down 2.999713 c>3 False
Q 32000000 I 0.001680338 J_upper~ 0.0011935547671197558 a -9.751203966527871e-05 c_down 2.999852 c>3 False
Q 34000000 I 0.001711910 J_upper~ 0.0012121836283437778 a -1.278164781383182e-05 c_down 2.999979 c>3 False
Q 34500000 I 0.001719440 J_upper~ 0.0012166121872643433 a 7.397533753481003e-06 c_down 3.000010 c>3 True
Q 35000000 I 0.001726868 J_upper~ 0.0012209743892799842 a 2.728793262852709e-05 c_down 3.000040 c>3 True
Q 100000000 I 0.002151079 J_upper~ 0.001461480044778771 a 0.0011454404730419463 c_down 3.001718 c>3 True
Q 1000000000 I 0.002589838 J_upper~ 0.0016943476439756574 a 0.002268972142932885 c_down 3.003407 c>3 True
Q 10000000000 I 0.002732313 J_upper~ 0.0017669141759794383 a 0.00262746904606301 c_down 3.003946 c>3 True
Q None I 0.002798794 J_upper~ 0.0018003014956317815 a 0.0027937643992464677 c_down 3.004196 c>3 True
```

## 5. Abbruch und Übergabe

**Status: Beweis zur Gegenlese.** Der eine Durchgang ist beendet: Teilfrage 1 mit explizitem Rest geschlossen, die reine lokale 4 (und jeder Faktor unter 6) durch einen echten erweiterbaren Schnitt widerlegt; Teilfrage 2 durch M4–M6 gekoppelt und ohne separate Restbuchung geschlossen; Teilfrage 3 rational zertifiziert. Keine weitere lokale Optimierung, kein neuer Stabilitätsversuch, keine Repo-Änderung. Gegenleseschwerpunkte sind die Verlustzerlegung M1/M2a, die Verwendung des gewichteten Gesamtkontos in M4a und die Absorption M5. Die Resultate gelten nur für echte Arrays, wie Q1; die lokale Ungleichung allein ersetzt nicht die globale Punktkopplung.

**Neuer Faktor 4 mit explizitem, scharf notwendigem Rest (rein bleibt 6 scharf), Konstante 3,001718 ab $10^8$, 3,003946 ab $10^{10}$, asymptotisch mindestens 3,004196 und nachweislich über 3 ab $q=34\,500\,000$.**
