# R3-TQ: Restgegenlese von Lemma R und Naben-Alternative

**Status:** C, unabhängige Gegenlese, keine Statusänderung im Repo.

**Lesestand:** `Justus42/covering-arrays-theory`, `main @ 2a4d5872cff18851df598329799efaa43028afc7` ([Commit](https://github.com/Justus42/covering-arrays-theory/commit/2a4d5872cff18851df598329799efaa43028afc7)). Alle Zugriffe auf denselben festen Commit.

**Lesebasis** (unter `docs/fernziel/`): Auftrag `AUFTRAG_R3_TQ_GEGENLESE_LEMMA_R.md`; `claude/R3_TQ_SATZ_E_FABLE.md` (§§1–2, 4–5); `R3_TQ_GEGENLESE_T_STRICH_R_CHATGPT.md` (bestätigte Grundlagen); `R3_TQ_KOMPLEMENT_GLOBAL_CHATGPT.md` (insbesondere K4); `R3_TQ_SATZ_E_ABNAHME_CLAUDE.md` erst nach der eigenen mathematischen Prüfung und Codeprüfung. Keine weitere Lesebasis, keine Literaturrecherche.

**Ergebnis:** Die vier Schritte von R, die Äquivalenz und die Naben-Alternative sind im vorgesehenen Rahmen richtig. Zwei Präzisierungen: Wertvollheit ist auf Nichtsingletons zu beschränken; der asymptotische Ausdruck in R setzt festes ε>0 voraus. Die Einordnung gegenüber Lemma L ist als Übergang zu einer kontrollierten Ausnahmemenge richtig; der Originalwortlaut von L gehört nicht zur erlaubten Lesebasis. Keine Widerlegung, kein neuer Satz zur Ordnungsfrage.

## Rahmen

Sei q≥3, n=q+2, B=q^q, J=binom(q+2,2), S eine echte Menge (jede 2-Fläche trifft S), |S|=B+d. Alle Flächenorientierungen werden gemeinsam gezählt. Sei 𝒩 die Familie der Nichtsingletons, m_F=|S∩F|, a_F,b_F die Projektionsgrößen, G_F das Produkt der Projektionen in F, h_F=|G_F∖S|. Für x∉S sei t(x) die Zahl belegter Geraden durch x. Wir verwenden die in der ersten Gegenlese bestätigten Identitäten

```
Σ_F (m_F−1) = Jd,
v(F) = Σ_{x∈G_F∖S} 2/t(x),
Σ_F v(F) = (q−1)B−(q+1)d+n₀+qP₁,
v̄ = Σ_F v(F)/(Jd),
d(q+1+Jv̄) = (q−1)B+n₀+qP₁.
```

Dabei n₀,P₁≥0, d>0 (siehe erste Gegenlese). K4 liefert h_F≤min(a_F,b_F)(m_F−1). Auf jedem Außengitterpunkt gilt t≥2.

## 1. Lemma R, Schritt 1 — korrekt (für Nichtsingletons)

**Status: Beweis.** Sei F∈𝒩 und ε>0. Aus der Wertvollheit und K4 folgt die Kette

```
εq(m_F−1) ≤ v(F) ≤ h_F ≤ min(a_F,b_F)(m_F−1) ≤ q(m_F−1).
```

Da m_F−1>0, ergibt sich min(a_F,b_F)≥εq. Die letzte Ungleichung zeigt insbesondere q(m_F−1)≥h_F, also

```
v(F) ≥ εq(m_F−1) ≥ εh_F.
```

Die explizit nachgefragte Ungleichung stimmt; sie folgt aus der oberen, nicht einer unteren Schranke für h_F. Zudem ist v(F)>0 und daher h_F>0. Für die harmonische Mitte über die **leeren Gitterzellen** gilt exakt

```
H_F = h_F / Σ_{x∈G_F∖S} (1/t(x)) = 2h_F/v(F) ≤ 2/ε.
```

Keine Aussage über das arithmetische Mittel von t oder über die Zellen in S. Die Einschränkung auf 𝒩 ist im Kontext des überschussgewichteten Begriffs implizit, sollte aber ausdrücklich in die Definition: Würde man Singletons wortwörtlich durch v≥εq(m−1) zulassen, wären sie stets wertvoll (0≥0), hätten min(a,b)=1 und keinen definierten harmonischen Außengittertyp. Für εq>1 wäre die erste Folgerung auf ihnen falsch. Für die Überschussanteile ändert die Präzisierung nichts. Bei ε>1 ist die wertvolle Klasse in 𝒩 leer.

## 2. Lemma R, Schritte 2–4 — korrekt (festes ε>0)

**Status: Beweis.** Schreibe H_ε={F∈𝒩:v(F)≥εq(m_F−1)} und η_ε=Σ_{F∈H_ε}(m_F−1)/(Jd). Durch Aufteilen der Summe in H_ε und ihr Komplement erhält man sogar die Zwischenabschätzung

```
v̄ ≤ qη_ε + εq(1−η_ε) ≤ q(η_ε+ε).
```

Die erste Summe benutzt v(F)≤q(m_F−1), die zweite die Definition. Die Ungleichung gilt auch bei leerer oder voller wertvoller Klasse. K3′ und die Nichtnegativität von n₀,qP₁ ergeben mit c=d/q^(q−2)

```
c ≥ q²(q−1)/(q+1+Jq(η_ε+ε)).                  (R3-exakt)
```

Der q-Potenzfaktor stimmt, denn B/q^(q−2)=q². Für z=η_ε+ε>0 lässt sich die rechte Seite exakt schreiben als

```
(1/z) · [2q(q−1)/((q+1)(q+2))] · [1+2/(q(q+2)z)]^(-1).
```

Der erste Klammerfaktor ist 2−(8q+4)/((q+1)(q+2)). Bei festem ε>0 gilt z≥ε, der zweite Klammerfaktor ist daher 1−O(1/(εq²)); beide Faktoren sind höchstens 2 bzw. 1. Insgesamt ist der Zähler nach Ausklammern von 1/z gleich 2−O(1/q+1/(εq²))=2−o(1), gleichmäßig über S bei festem ε. Der Ausdruck im Auftrag ist somit richtig. Für mit q variierendes ε ist diese Uniformität nicht automatisch gegeben; die exakte Formel bleibt gültig.

Für die Umkehrung sei C>0 fest und c≤C. Aus (R3-exakt) folgt ohne Grenzübergang

```
η_ε ≥ q(q−1)/(JC) − ε − (q+1)/(Jq)
    = 2q(q−1)/(C(q+1)(q+2)) − ε − 2/(q(q+2))
    = 2/C − ε − [(8q+4)/(C(q+1)(q+2)) + 2/(q(q+2))].
```

Dies ist genau Schritt 4 mit einem expliziten nichtnegativen Fehler O(1/(Cq)+1/q²). Die Aussage verlangt weder eine Untergrenze für η_ε im Voraus noch eine Vertauschung der Grenzwerte ε→0 und q→∞. Die Konstanten 2 und 2/C stimmen. Es handelt sich nicht um eine Umkehrung der Wertvollheitsdefinition, sondern um eine notwendige Bedingung für beschränktes c.

## 3. Äquivalenz ω ⇔ Lemma Z — korrekt

**Status: Beweis.** Die Ordnungsbehauptung ω sei Δ(q)/q^(q−2)→∞, wobei Δ das minimale d unter echten Mengen ist. Lemma Z quantifiziert für jedes feste ε>0, C>0 über Folgen echter Mengen mit q→∞ und d≤Cq^(q−2); auf jeder solchen Folge soll η_ε→0 gelten.

- **Z ⇒ ω:** Angenommen, ω gilt nicht. Dann gibt es C>0 und eine unbeschränkte Folge q, auf der Minimierer (oder andere echte Mengen) c≤C erfüllen. Fixiere ε=min(1/2,1/C)>0; insbesondere ε<2/C. Schritt 4 liefert liminf η_ε≥2/C−ε>0, während Z den Grenzwert 0 verlangt. Widerspruch. Die Auswahl von ε erfolgt nach Fixierung von C, vor dem Grenzübergang.
- **ω ⇒ Z:** Unter ω gibt es für jedes feste C nur endlich viele q mit irgendeiner echten Menge c≤C. Damit ist die asymptotische Aussage von Z über solche Mengen leer (vakuos wahr). Sie enthält in dieser Richtung keinerlei zusätzliche Strukturinformation über existierende Arrays.

Die Äquivalenz trägt in beiden Richtungen. **Ja, die Notwendigkeit von Z folgt gerade aus der Leerheit seines asymptotischen Anwendungsbereichs unter ω.** Die nichttriviale Richtung ist die Hinreichendheit: Eine hypothetische Gegenfolge zu ω muss einen positiven Anteil ihres Überschusses auf wertvollen Flächen haben. Der Gewinn ist eine konkrete notwendige Eigenschaft einer Gegenfolge, die man gezielt widerlegen könnte. Z ist aber kein logisch schwächeres Zwischenziel und R kein Beweis von Z oder ω. Insbesondere wird durch Z keine Aussage über die Wertvollheit bei unbeschränktem c erzwungen. Der K2-Hinweis zur echt kleineren Flächenklasse ist bei festem ε asymptotisch richtig: v(F)/(m_F−1)=2q/(q+2), mithin relative Wertvollheit 2/(q+2), obwohl die Projektionen voll sind.

## 4. §5 Naben — korrekt

**Status: Beweis.** Für p∈S ist jede Orientierung {i,j} genau einer Fläche durch p zugeordnet. Kanten von Γ_p entsprechen bijektiv den Nichtsingleton-Flächen durch p. Mit j(p)=|E(Γ_p)| und M=Σ_{F∈𝒩}m_F folgt durch Doppeltzählung

```
Σ_{p∈S} j(p) = M = Jd+|𝒩|,
Jd ≤ M ≤ 2Jd.
```

Der obere Faktor 2 folgt aus m≥2 ⇒ m≤2(m−1). Für d=cq^(q−2) gilt

```
M/|S| ≤ 2Jd/(B+d) = c(1+3/q+2/q²)/(1+c/q²).
```

Dies ist höchstens c(1+O(1/q)), insbesondere die angegebene Schranke c(1+o(1)).

Fixiere eine Kante {i,j}. Es gibt genau q übrige Achsen. Ausgeschlossen vom Typ W sind die Elemente der Vereinigung (Nachbarn von i ohne j) ∪ (Nachbarn von j ohne i). Deren Zahl ist höchstens deg(i)+deg(j)−2. Somit

```
#W ≥ q+2−deg(i)−deg(j).
```

Gemeinsame Nachbarn würden bei dieser Abschätzung doppelt ausgeschlossen, was die Ungleichung in der richtigen Richtung schwächt. „W“ heißt hier genau, dass die beiden Querflächen durch p Singletons sind. Es geht nicht um alle parallelen Wände des gesamten Schnittes.

Für festes σ>0 sei N_σ={p:j(p)≥σq}. Markov auf der vorstehenden Doppeltzählung liefert

```
σq|N_σ| ≤ Σ_{p∈N_σ}j(p) ≤ M ≤ 2Jd,
|N_σ|/|S| ≤ [c/(σq)]·(1+3/q+2/q²)/(1+c/q²).
```

Die Textangabe c/(σq) ist als asymptotische **obere Schranke** mit Faktor 1+O(1/q) zu lesen, nicht als exakte Größe oder Gleichheit. Für beschränktes c und festes σ ist der Anteil O(1/q).

Ist p keine Nabe, gilt deg(i),deg(j)≤j(p)<σq. Die W-Schranke ist dann sogar >q+2−2σq, also insbesondere >(1−2σ)q wie in Aussage 4. Falls σq≤1, kann an einer Nicht-Nabe keine Kante liegen; die Behauptung ist dort leer. Die Aussage ist für σ≥1/2 weniger informativ, aber gültig.

Für eine beliebige Teilfamilie 𝓗⊆𝒩 setze M_H=Σ_{F∈𝓗}m_F=ηM. η ist hier der **Punktinzidenzanteil**, nicht η_ε aus R. Sei M_N die Zahl ihrer Inzidenzen an Naben. Falls M_H−M_N≥M_H/2, gilt (W) mit der gerade bewiesenen lokalen W-Schranke für jede dieser Inzidenzen. Andernfalls gilt M_N>M_H/2; bei η>0 ist N_σ dann nicht leer. Aus der Markov-Schranke und M≥Jd folgt

```
M_N/|N_σ| ≥ (ηM/2)/(2Jd/(σq))
           = ησq M/(4Jd) ≥ ησq/4.
```

Die erste Ungleichung ist im zweiten Zweig sogar strikt. Dies zählt alle Inzidenzen (p,F) genau einmal, und der Quotient ist die mittlere Anzahl von 𝓗-Flächen pro Nabe (auch Naben ohne Inzidenz dürfen im Nenner stehen). Beschränkt man den Nenner auf tatsächlich beteiligte Naben, wird die Schranke nur stärker. Bei M_H=0 gilt (W) trivial; kein Quotient durch eine leere Nabenmenge ist erforderlich. Beide Konstanten 1/2 und ησq/4 stimmen. Die Alternative ist als Dichotomie mit mindestens einem zutreffenden Zweig, nicht zwingend als exklusive Entweder-oder-Aussage zu verstehen. Sie allein erzwingt ω nicht.

## 5. Abgrenzung zu Lemma L — korrekt in der angegebenen Reichweite

Die Einordnung als Übergang von einer Maximumform zur Ausnahmemenge ist im aus §5 ersichtlichen Sinn richtig: Statt einer globalen Forderung, dass jeder Punkt nur wenige Nichtsingleton-Flächen sieht, liefert die Punktbilanz für beschränktes c eine explizit kleine Ausnahmemenge und behält die lokale W-Aussage an sämtlichen übrigen Inzidenzen; eine Maximumvoraussetzung j(p)<σq für alle p ist als Spezialfall mit leerer Nabenmenge enthalten. Neu in dieser Form ist die quantitative Alternative für beliebige Flächenfamilien, nicht eine verbesserte globale Maximumschranke oder die Aussage, dass die Ausnahmemenge keinen großen Inzidenzanteil tragen kann. Die Originalfassung von Lemma L ist nicht in der vorgeschriebenen Lesebasis enthalten; deshalb ist dieses Urteil eine Prüfung der beschriebenen Einordnung, kein wortgetreuer Vergleich oder Nachweis strikter logischer Stärke gegenüber allen Aussagen des ursprünglichen Lemmas L.

## Prüfpflicht: eigener Code

**Status:** Exakte endliche Prüfungen, kein asymptotischer Beweis. Python-Standardbibliothek, Seed 20261209, keine Wiederverwendung oder Ausführung von Repo-Code. Je q=3,4 wurden K2 und drei zufällig ergänzte echte Mengen geprüft, insgesamt sechs Zufallsmengen. Alle Flächen werden aus den Punkten aufgebaut und die Covering-Eigenschaft wird durch exakt JB nichtleere Flächen verifiziert. Die Prüfungen verwenden rationale Zahlen, keine Fließkommatoleranz. Die Zufallsmengen haben große Überschüsse; ihre Aussagekraft für hypothetisch beschränktes c ist daher begrenzt.

K2 und seine Obermengen belegen alle Geraden und haben Γ_p vollständig an jedem Punkt. Bei ε=1/2 ist keine ihrer Flächen wertvoll; bei kleinen ε können es dennoch viele sein. Um beide nichttrivialen Aspekte zu prüfen, wurden zusätzlich je q zwei echte Mengen konstruiert:

1. `valuable`: S enthält genau die Punkte mit x₀=x₁ oder mindestens zwei Nichtnullkoordinaten unter x₂,…,x_{n−1}. Jede 2-Fläche trifft S: Ist eine der ersten beiden Achsen frei, kann man Gleichheit herstellen; andernfalls kann man die beiden freien transversalen Koordinaten ungleich null setzen. Die zentrale Fläche mit freien Achsen 0,1 und allen übrigen Koordinaten null enthält genau die Diagonale. Ihre q(q−1) leeren Gitterpunkte haben t=2 (nur die beiden freien Richtungen sind belegt). Folglich m=q, a=b=q, v=q(q−1), harmonischer Typ 2. Die Fläche ist selbst bei ε=1 wertvoll.
2. `isolation`: S besteht aus allen Punkten mit mindestens drei Nichtnullkoordinaten, dem Nullpunkt und (1,1,0,…,0). Jede 2-Fläche durch null trifft S bei null; jede andere hat mindestens eine feste Nichtnullkoordinate und kann beide freien Koordinaten ungleich null setzen. Am Nullpunkt ist Γ genau die eine Kante {0,1}, alle q dritten Achsen sind W. Damit lässt sich der W-Zweig auch bei σ=2/5 und positiver W-Schranke tatsächlich prüfen; die zentrale Nichtsingleton-Fläche besitzt genau zwei Inzidenzen, davon mindestens eine an einer Nicht-Nabe.

Geprüft werden R1 und die exakten endlichen Fassungen von R2–R4 bei vier ε-Werten, die Punktbilanz, der W-Gradfilter für jede Kante, Markov bei vier σ-Werten, die Aussage 4 und beide Zweige der Alternative für mehrere Flächenfamilien. Als inverse Schranke wird C=c gewählt, was für jede konkrete Testmenge die stärkste Fassung mit C≥c ist. σ=5 dient nur einem Randfall mit leerer Nabenmenge, nicht als informativer W-Schwellenwert. Familien: alle Nichtsingletons, eine Orientierung, die 1/2-wertvollen Flächen, eine zufällige Drittelauswahl und beim Isolationsbeispiel die zentrale Fläche. Leere Familien erfüllen (W) trivial und gehen nicht in die Zweigstatistik ein.

### Ausgeführter Code

```python
from itertools import product, combinations
from collections import defaultdict, Counter
from fractions import Fraction as Q
from random import Random
from math import comb

rng = Random(20261209)
epsilons = (Q(1,10), Q(1,3), Q(1,2), Q(1))
sigmas = (Q(2,5), Q(1,2), Q(1), Q(5))

def check(q, S, label):
    n=q+2; B=q**q; axes=range(n); pairs=list(combinations(axes,2)); J=len(pairs)
    U=set(product(range(q),repeat=n)); d=len(S)-B
    def key(x,I): return I,tuple(x[k] for k in axes if k not in I)
    F=defaultdict(list); L=set()
    for p in sorted(S):
        for I in pairs: F[key(p,I)].append(p)
        for i in axes: L.add(key(p,(i,)))
    assert len(F)==J*B and sum(len(P)-1 for P in F.values())==J*d and d>0
    t={x:sum(key(x,(i,)) in L for i in axes) for x in U-S}
    N={f:P for f,P in F.items() if len(P)>1}; v={}; gaps={}; s={}
    for f,P in N.items():
        i,j=f[0]; A={p[i] for p in P}; C={p[j] for p in P}; m=len(P)
        s[f]=min(len(A),len(C)); g=set(); x=list(P[0])
        for a,b in product(A,C):
            x[i]=a; x[j]=b
            if tuple(x) not in S: g.add(tuple(x))
        gaps[f]=len(g); v[f]=sum((Q(2,t[x]) for x in g),Q(0))
        assert len(g)==len(A)*len(C)-m and all(t[x]>=2 for x in g)
        assert v[f]<=len(g)<=s[f]*(m-1)<=q*(m-1)
    A=sum(v.values()); vb=A/(J*d); c=Q(d,q**(q-2)); n0=sum(z==0 for z in t.values()); P1=len(L)-n*B
    assert A==sum(max(z-1,0) for z in t.values())
    assert d*(q+1+J*vb)==(q-1)*B+n0+q*P1 and P1>=0
    # R1 and R2: exact finite bounds, including the inverse with C=c.
    valuable={}; report=[]
    for e in epsilons:
        H=[f for f,P in N.items() if v[f]>=e*q*(len(P)-1)]; valuable[e]=H
        for f in H:
            assert s[f]>=e*q and v[f]>=e*gaps[f]>0
            assert 2*gaps[f]/v[f]<=2/e
        eta=Q(sum(len(N[f])-1 for f in H),J*d)
        assert vb<=q*(eta+e*(1-eta))<=q*(eta+e)
        rhs=Q(q*q*(q-1))/(q+1+J*q*(eta+e))
        assert c>=rhs
        assert eta>=Q(q*(q-1),J)/c-e-Q(q+1,J*q)
        report.append((str(e),len(H),str(eta),str(rhs)))
    # Point graphs counted independently from orientation keys.
    graph={p:{I for I in pairs if len(F[key(p,I)])>=2} for p in S}
    js={p:len(E) for p,E in graph.items()}; mass=sum(len(P) for P in N.values())
    assert sum(js.values())==mass and J*d<=mass<=2*J*d
    families=[list(N),[f for f in N if f[0]==pairs[0]],valuable[Q(1,2)]]
    if N: families.append(rng.sample(sorted(N),max(1,len(N)//3)))
    if label=='isolation': families.append([key((0,)*n,(0,1))])
    wmin={}; Wcounts={}; low={}; branches=Counter()
    for p,E in graph.items():
        deg=Counter(i for I in E for i in I)
        for i,j in E:
            W=sum(tuple(sorted((i,k))) not in E and tuple(sorted((j,k))) not in E for k in axes if k not in (i,j))
            assert W>=q+2-deg[i]-deg[j]
            for sig in sigmas:
                if js[p]<sig*q:
                    assert W>(1-2*sig)*q
                    wmin[sig]=min(wmin.get(sig,q),W); Wcounts[sig]=Wcounts.get(sig,0)+1
    for sig in sigmas:
        hubs={p for p in S if js[p]>=sig*q}; low[sig]=len(S)-len(hubs)
        assert len(hubs)*sig*q<=2*J*d
        for H in families:
            M=sum(len(N[f]) for f in H)
            if not M: continue
            eta=Q(M,mass); hit=Counter(p for f in H for p in N[f] if p in hubs); h=sum(hit.values())
            if 2*(M-h)>=M: branches['W']+=1
            else:
                branches['N']+=1
                assert h>Q(M,2) and len(hubs)>0
                assert Q(h,len(hubs))>=eta*sig*q/4
                assert Q(h,len(hit))>=eta*sig*q/4
    print(f'q={q} {label}: N={len(S)} d={d} c={c} vbar={vb} mass={mass}/{2*J*d} P1={P1} n0={n0}')
    print('  (eps, #valuable, eta, R-bound):',report)
    print('  (sigma, #nonhubs, W-incidences, min-W):',[(str(z),low[z],Wcounts.get(z,0),wmin.get(z,'-')) for z in sigmas], 'branches',dict(branches))
    if label=='valuable':
        f=key((0,)*n,(0,1)); assert len(N[f])==q and v[f]==q*(q-1) and gaps[f]==q*(q-1)
        print(f'  central face m={len(N[f])} minproj={s[f]} gaps={gaps[f]} v={v[f]} harmonic={2*gaps[f]/v[f]}')
    if label=='isolation': assert js[(0,)*n]==1 and wmin[Q(2,5)]>=1; print('  zero: j=1, W=q')

for q in (3,4):
    n=q+2; U=set(product(range(q),repeat=n)); K={x for x in U if sum(x)%q==0}; pool=sorted(U-K)
    check(q,K,'K2')
    for k in (q,len(pool)//10,len(pool)//2): check(q,K|set(rng.sample(pool,k)),f'K2+{k}')
    # Central plane: diagonal, all off-diagonal holes have t=2.
    S={x for x in U if x[0]==x[1] or sum(a!=0 for a in x[2:])>=2}
    check(q,S,'valuable')
    # At zero only one non-singleton face, with free axes (0,1).
    S={x for x in U if sum(a!=0 for a in x)>=3}|{(0,)*n,(1,1)+(0,)*(n-2)}
    check(q,S,'isolation')
print('ALL ASSERTIONS PASSED')

```

### Rohoutput

```text
q=3 K2: N=81 d=54 c=18 vbar=6/5 mass=810/1080 P1=270 n0=0
  (eps, #valuable, eta, R-bound): [('1/10', 270, '1', '18/37'), ('1/3', 270, '1', '9/22'), ('1/2', 0, '0', '18/19'), ('1', 0, '0', '9/17')]
  (sigma, #nonhubs, W-incidences, min-W): [('2/5', 0, 0, '-'), ('1/2', 0, 0, '-'), ('1', 0, 0, '-'), ('5', 81, 810, 0)] branches {'N': 9, 'W': 3}
q=3 K2+3: N=84 d=57 c=19 vbar=106/95 mass=840/1140 P1=270 n0=0
  (eps, #valuable, eta, R-bound): [('1/10', 270, '1', '18/37'), ('1/3', 241, '241/285', '171/374'), ('1/2', 0, '0', '18/19'), ('1', 0, '0', '9/17')]
  (sigma, #nonhubs, W-incidences, min-W): [('2/5', 0, 0, '-'), ('1/2', 0, 0, '-'), ('1', 0, 0, '-'), ('5', 84, 840, 0)] branches {'N': 9, 'W': 3}
q=3 K2+16: N=97 d=70 c=70/3 vbar=146/175 mass=970/1400 P1=270 n0=0
  (eps, #valuable, eta, R-bound): [('1/10', 267, '137/140', '252/509'), ('1/3', 136, '68/175', '315/449'), ('1/2', 0, '0', '18/19'), ('1', 0, '0', '9/17')]
  (sigma, #nonhubs, W-incidences, min-W): [('2/5', 0, 0, '-'), ('1/2', 0, 0, '-'), ('1', 0, 0, '-'), ('5', 97, 970, 0)] branches {'N': 9, 'W': 3}
q=3 K2+81: N=162 d=135 c=45 vbar=6/25 mass=1620/2700 P1=270 n0=0
  (eps, #valuable, eta, R-bound): [('1/10', 90, '109/450', '135/107'), ('1/3', 5, '1/135', '81/64'), ('1/2', 0, '0', '18/19'), ('1', 0, '0', '9/17')]
  (sigma, #nonhubs, W-incidences, min-W): [('2/5', 0, 0, '-'), ('1/2', 0, 0, '-'), ('1', 0, 0, '-'), ('5', 162, 1620, 0)] branches {'N': 9, 'W': 3}
q=3 valuable: N=201 d=174 c=58 vbar=19/290 mass=2010/3480 P1=252 n0=0
  (eps, #valuable, eta, R-bound): [('1/10', 7, '7/870', '87/35'), ('1/3', 7, '7/870', '522/413'), ('1/2', 7, '7/870', '29/31'), ('1', 1, '1/870', '174/329')]
  (sigma, #nonhubs, W-incidences, min-W): [('2/5', 0, 0, '-'), ('1/2', 0, 0, '-'), ('1', 0, 0, '-'), ('5', 201, 2010, 0)] branches {'N': 12, 'W': 4}
  central face m=3 minproj=3 gaps=6 v=6 harmonic=2
q=3 isolation: N=194 d=167 c=167/3 vbar=41/835 mass=1931/3340 P1=232 n0=0
  (eps, #valuable, eta, R-bound): [('1/10', 1, '1/1670', '1503/586'), ('1/3', 1, '1/1670', '3006/2341'), ('1/2', 1, '1/1670', '1503/1588'), ('1', 0, '0', '9/17')]
  (sigma, #nonhubs, W-incidences, min-W): [('2/5', 1, 1, 3), ('1/2', 1, 1, 3), ('1', 1, 1, 3), ('5', 194, 1931, 0)] branches {'N': 9, 'W': 11}
  zero: j=1, W=q
q=4 K2: N=1024 d=768 c=48 vbar=4/3 mass=15360/23040 P1=4608 n0=0
  (eps, #valuable, eta, R-bound): [('1/10', 3840, '1', '48/71'), ('1/3', 3840, '1', '48/85'), ('1/2', 0, '0', '48/35'), ('1', 0, '0', '48/65')]
  (sigma, #nonhubs, W-incidences, min-W): [('2/5', 0, 0, '-'), ('1/2', 0, 0, '-'), ('1', 0, 0, '-'), ('5', 1024, 15360, 0)] branches {'N': 9, 'W': 3}
q=4 K2+4: N=1028 d=772 c=193/4 vbar=767/579 mass=15420/23160 P1=4608 n0=0
  (eps, #valuable, eta, R-bound): [('1/10', 3840, '1', '48/71'), ('1/3', 3780, '189/193', '9264/16165'), ('1/2', 0, '0', '48/35'), ('1', 0, '0', '48/65')]
  (sigma, #nonhubs, W-incidences, min-W): [('2/5', 0, 0, '-'), ('1/2', 0, 0, '-'), ('1', 0, 0, '-'), ('5', 1028, 15420, 0)] branches {'N': 9, 'W': 3}
q=4 K2+307: N=1331 d=1075 c=1075/16 vbar=553/645 mass=19965/32250 P1=4608 n0=0
  (eps, #valuable, eta, R-bound): [('1/10', 3746, '5151/5375', '51600/73637'), ('1/3', 1048, '1048/5375', '51600/39451'), ('1/2', 0, '0', '48/35'), ('1', 0, '0', '48/65')]
  (sigma, #nonhubs, W-incidences, min-W): [('2/5', 0, 0, '-'), ('1/2', 0, 0, '-'), ('1', 0, 0, '-'), ('5', 1331, 19965, 0)] branches {'N': 9, 'W': 3}
q=4 K2+1536: N=2560 d=2304 c=144 vbar=2/9 mass=38400/69120 P1=4608 n0=0
  (eps, #valuable, eta, R-bound): [('1/10', 259, '743/17280', '13824/3911'), ('1/3', 0, '0', '48/25'), ('1/2', 0, '0', '48/35'), ('1', 0, '0', '48/65')]
  (sigma, #nonhubs, W-incidences, min-W): [('2/5', 0, 0, '-'), ('1/2', 0, 0, '-'), ('1', 0, 0, '-'), ('5', 2560, 38400, 0)] branches {'N': 9, 'W': 3}
q=4 valuable: N=3940 d=3684 c=921/4 vbar=49/4605 mass=59100/110520 P1=4560 n0=0
  (eps, #valuable, eta, R-bound): [('1/10', 13, '13/18420', '2456/565'), ('1/3', 13, '13/18420', '1842/961'), ('1/2', 1, '1/18420', '2456/1791'), ('1', 1, '1/18420', '1228/1663')]
  (sigma, #nonhubs, W-incidences, min-W): [('2/5', 0, 0, '-'), ('1/2', 0, 0, '-'), ('1', 0, 0, '-'), ('5', 3940, 59100, 0)] branches {'N': 12, 'W': 4}
  central face m=4 minproj=4 gaps=12 v=12 harmonic=2
q=4 isolation: N=3944 d=3688 c=461/2 vbar=17/2305 mass=59146/110640 P1=4520 n0=0
  (eps, #valuable, eta, R-bound): [('1/10', 1, '1/55320', '14752/3381'), ('1/3', 1, '1/55320', '44256/23051'), ('1/2', 1, '1/55320', '14752/10757'), ('1', 0, '0', '48/65')]
  (sigma, #nonhubs, W-incidences, min-W): [('2/5', 1, 1, 4), ('1/2', 1, 1, 4), ('1', 1, 1, 4), ('5', 3944, 59146, 0)] branches {'N': 9, 'W': 11}
  zero: j=1, W=q
ALL ASSERTIONS PASSED
```

**Auswertung:** Alle Assertions bestanden (12 echte Mengen). Die K2-Werte v̄=6/5 und 4/3 stimmen mit Fable und der ersten Gegenlese überein. `mass` vergleicht M mit 2Jd; `R-bound` ist die exakte rechte Seite von R3; `W-incidences` zählt Nichtsingleton-Inzidenzen an Nicht-Naben, für die die lokale Aussage 4 geprüft wurde. Die beiden zentralen wertvollen Flächen erreichen v=6 bzw. 12 bei m=3 bzw. 4 und harmonischem Typ 2. In den Isolationsbeispielen hat der Nullpunkt j=1 und exakt q W-Achsen, auch bei σ=2/5. Damit sind die beiden sonst in K2 und seinen Obermengen fehlenden nichttrivialen Tests abgedeckt. Keine Folgerung über q→∞ aus diesen kleinen q.

## Nachträglicher Vergleich mit Claude und Abbruch

Erst nach Abschluss der eigenen Beweisprüfung und der Codeprüfung wurde `R3_TQ_SATZ_E_ABNAHME_CLAUDE.md` gelesen. Ihre positive Einstufung von R und §5 stimmt mit dem unabhängigen Urteil überein. Die bereits aus der ersten Gegenlese bekannte Zusatzbedingung für die Schicht-/Boxfolgerung von E′ wird dort inzwischen anerkannt; sie wird hier weder erneut geprüft noch auf R übertragen. Die Abnahme stellt keinen Ersatz für die eigene Prüfung dar. Eine direkte Gegenprüfung des Wortlauts von Lemma L bleibt wegen der vorgegebenen Lesebasis ausgeschlossen.

Alle fünf Prüfpunkte einzeln abgeschlossen, keine weitere Forschung an Lemma Z, keine Literaturrecherche, keine Repo-Änderung. Die Präzisierungen betreffen Definition, Quantifizierung und Reichweite; es wurde kein inhaltlicher Fehler in den beiden geprüften Sätzen im vorgesehenen Rahmen gefunden.

**Schlusssatz:** Lemma R und die Naben-Alternative sind im vorgesehenen Rahmen bestätigt (mit ausdrücklicher Nichtsingleton-Bedingung und festem ε für die asymptotische Fassung von R); Lemma Z bleibt offen.
