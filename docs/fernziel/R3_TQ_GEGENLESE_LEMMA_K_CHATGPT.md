# Gegenlese Lemma K und Lemma K′ — Nr. 148 und 154

**Lesestand:** `Justus42/covering-arrays-theory`, `main`, Commit [`b740d678f4febdb140aee96267701318253ab942`](https://github.com/Justus42/covering-arrays-theory/commit/b740d678f4febdb140aee96267701318253ab942), 14.12.2026. Nur gelesen; keine Repo-Änderung und kein eigener Statuswechsel.

**Ergebnis:** Beide Lemmas tragen. Empfehlung **B für die mathematischen Aussagen Nr. 148 und 154** nach dem Auftrag. Auch der nichtabelsche Teil von K trägt, wenn die im Original nur knapp erwähnte Produktumordnung ausdrücklich als zyklische Umordnung mit Absorption eines konstanten Faktors geschrieben wird. Es ist keine Kommutativität nötig. Die Abbruchregel wird nicht ausgelöst. K′ liefert beide behaupteten Schranken, mit der ersten ohne Gruppenannahme. Die Rechnungen in diesem Bericht sind unabhängige Kontrollen der Argumente, keine vollständigen Optimierungen der Kreuzkosten.

## 1. Quellen und Abnahmetabelle

Alle auf dem genannten Commit:

- [Auftrag](https://github.com/Justus42/covering-arrays-theory/blob/b740d678f4febdb140aee96267701318253ab942/docs/fernziel/AUFTRAG_CHATGPT_GEGENLESE_LEMMA_K.md).
- [Schubfach 2, §§0, 5.1–5.2](https://github.com/Justus42/covering-arrays-theory/blob/b740d678f4febdb140aee96267701318253ab942/docs/fernziel/claude/R3_TQ_SCHUBFACH2_FABLE.md).
- [Stufe 4, §§0, 5](https://github.com/Justus42/covering-arrays-theory/blob/b740d678f4febdb140aee96267701318253ab942/docs/fernziel/claude/R3_TQ_STUFE4_FABLE.md).
- [Gegenlese Stern q=6, §2.1](https://github.com/Justus42/covering-arrays-theory/blob/b740d678f4febdb140aee96267701318253ab942/docs/fernziel/R3_TQ_GEGENLESE_STERN_Q6_CHATGPT.md).
- [Abnahme, Nachträge 29–34](https://github.com/Justus42/covering-arrays-theory/blob/b740d678f4febdb140aee96267701318253ab942/docs/fernziel/R3_TQ_ZT_ABNAHME_CLAUDE.md).

| Aussage | Urteil | Vorgeschlagene Belegart |
|---|---|---|
| K, Teil 1: Kreuz ⇒ Stern und lateinisches Quadrat der Ordnung q−1 bei e_K=q−1 | trägt; Anschluss an frühere Gegenlese unten bestätigt | B |
| K, Teil 2: Permutationsmatrizen P_d mit sämtlichen q Farben, für alle drei Raumrichtungen und d≠0 | trägt | B |
| K, Teil 3: gegebene z-Umbenennung und Inversenwiderspruch | trägt ohne Kommutativität | B |
| K, Teil 3: beliebige Position der gemeinsamen Koordinate im nichtabelschen Produkt | trägt; zyklische Umordnung explizit in §3.3 | B |
| Nr. 148, mathematischer Teil: e_K≥q für ein volles Kreuz in jeder Gruppenhülle | trägt | **B** |
| K′: z=|S∩F14(0)|−1, 0≤z≤q−1 | korrekt | B |
| K′ (a): e≥2(q−1)−z in jeder lateinischen Hülle | trägt | B |
| K′ (b): e≥q−1+z in abelschen Gruppenhüllen | trägt | B |
| Nr. 154: Maximum und e≥3(q−1)/2 | trägt; ganzzahlig e≥ceil(3(q−1)/2) | **B** |
| Kleine Rechnungen: Z5, Z7, S3 | eigene exakte Kontrollen bestanden | Kontrolle, nicht Beweisgrundlage |
| Exakte numerische Minima aus Fables CP-SAT-Läufen | nicht Gegenstand dieses Auftrags; keine Wiederholung der Optimalitäts-/UNSAT-Läufe | bisherige Belegart unverändert |

## 2. Lemma K, Teil 2 (und Anschluss an Teil 1)

Sei K ein 4-Flach, S eine Überdeckung aller seiner 2-Flächen, e_K=|S|−q²=q−1. Projiziere die gemeinsame Kreuzkoordinate 1 weg. Die Projektion ist auf der Hülle bijektiv; W ⊆ A³ mit |W|=q²+q−1, Farbe λ: A³→A. W trifft jede Achsengerade; außerdem kommt in jeder Koordinatenebene jede Farbe unter den W-Punkten vor. Letzteres ist genau die Überdeckungsbedingung für die drei Typen von 2-Flächen ohne die Koordinate 1: Die festgehaltenen Koordinaten sind die Farbe und eine Raumkoordinate. Lateinizität garantiert λ eindeutig und bijektiv auf jeder Achsengeraden.

Nach Umbenennung der Raumwerte liege das Kreuz auf den ersten beiden Raumachsen durch 0. Für jede Raumrichtung gibt es q² parallele Geraden, mit Gesamtüberschuss |W|−q²=q−1. Eine volle Achse verbraucht diesen Überschuss vollständig; alle übrigen Geraden derselben Richtung tragen genau einen W-Punkt. Die Ebene d=0 der dritten Raumkoordinate enthält deshalb genau das Kreuz. Jede Ebene d≠0 enthält genau einen W-Punkt je Zeile und Spalte, also genau q Punkte einer Permutationsmatrix P_d. Weil jede Farbe in der Ebene vorkommen muss und nur q Punkte da sind, kommt jede Farbe genau einmal vor. Dies gilt bereits vor dem Schluss auf die dritte volle Achse.

Zur Vollständigkeit des Anschlusses: Sei m die Zahl der Ebenen d≠0, die den Punkt (0,0,d) nicht enthalten. Jede solche Ebene enthält zwei verschiedene Punkte (β,0,d) und (0,γ,d), mit β,γ≠0, auf Geraden der dritten Richtung, die bereits einen Kreuzpunkt enthalten. Jede andere Ebene trägt den zusätzlichen Achsenpunkt (0,0,d). Alle gezählten Punkte sind verschieden. Auch mehrere zusätzliche Punkte auf derselben Geraden kosten jeweils eine weitere Überschusseinheit. Damit e_K≥2m+(q−1−m)=q−1+m und also m=0. Die dritte Achse ist voll.

Nun sind alle drei Richtungen symmetrisch: Jede Nichtachsen-Gerade trägt genau einen Punkt. Die Ebene mit einer Raumkoordinate 0 enthält genau das Kreuz der zwei anderen Achsen. Somit liegt jeder Nichtachsenpunkt in (A∖{0})³; für jedes Paar nichtnuller Koordinaten existiert genau ein solcher Punkt. Das ist gerade der Graph eines lateinischen Quadrats Λ der Ordnung q−1. Für jede der drei Richtungen und d≠0 gilt jetzt dieselbe Permutationsmatrix- und Regenbogenargumentation.

**Urteil:** Teil 2 trägt in jeder lateinischen Hülle. Insbesondere geht die Farbbedingung nicht aus der bloßen Permutationsmatrix hervor, sondern aus der vollständigen Überdeckung der 2-Flächen. Beide benötigten Voraussetzungen liegen vor.

## 3. Lemma K, Teil 3: nichtabelsche Gruppen

### 3.1 Nachrechnung der konkreten Umbenennung

Schreibe multiplikativ, mit Einselement 1. Zunächst sei die gemeinsame Koordinate tatsächlich der erste Faktor in x1 x2 x3 x4=c. Dann λ(x2,x3,x4)=c(x2 x3 x4)⁻¹. Der Sternpunkt habe Raumkoordinaten (a2,a3,a4). Die im Original angegebenen Umbenennungen sind

```
z2 = a2⁻¹ x2,
z3 = x3 a3⁻¹,
z4 = a3 x4 a4⁻¹ a3⁻¹.
```

Sie sind einzeln bijektiv und bilden jeweils a_i auf 1 ab. Ohne Vertauschung von Faktoren:

```
a2 z2 z3 z4 a3 a4
 = a2(a2⁻¹ x2)(x3 a3⁻¹)(a3 x4 a4⁻¹ a3⁻¹)a3 a4
 = x2 x3 x4.
```

Damit ist λ eine bijektive Funktion des Produkts z2 z3 z4, nämlich c(a2 (z2 z3 z4) a3 a4)⁻¹. Die Raumumbenennungen erhalten W, die Achsenstruktur, alle Überdeckungsbedingungen und die Regenbogeneigenschaft, jeweils bis auf die entsprechende Umbenennung der Punkte. Man muss nicht annehmen, dass es sich um Gruppenautomorphismen handelt.

### 3.2 Inversenwiderspruch

Wähle β≠1. Dann β⁻¹≠1. Nach Teil 1 existiert der Nichtachsenpunkt (β,β⁻¹,d), wobei d=Λ(β,β⁻¹)≠1. Der Stern enthält (1,1,d). Beide liegen in P_d und sind verschieden. Ihre Produkte stimmen exakt überein:

```
1·1·d = d = β·β⁻¹·d.
```

Folglich haben sie dieselbe Farbe, im Widerspruch zu Teil 2. Der Schluss gilt auch für Elemente der Ordnung zwei. Für eine Ebene am linken Rand des Produkts funktioniert entsprechend d·1·1=d·β·β⁻¹. Keine Kommutativität, keine Annahme über Primzahlordnung und keine Hall-Paige-Bedingung werden benutzt.

### 3.3 Die gemeinsame Koordinate an beliebiger Stelle

Das Original sagt nur kurz, die Farbe sei nach Umbenennung wieder ein Produkt in irgendeiner Reihenfolge. Die nötige Präzisierung ist folgende. Sei u die gemeinsame Koordinate (der Farbwert) und A bzw. B das geordnete Produkt der übrigen Faktoren vor bzw. nach ihr. Leere Produkte sind 1. Die Gleichung

```
A u B = c
```

ist äquivalent zu

```
u = A⁻¹ c B⁻¹ = (B c⁻¹ A)⁻¹.
```

B c⁻¹ A ist das Produkt der drei Raumkoordinaten in der zyklisch verschobenen Reihenfolge: erst nach u, dann vor u. Der feste Faktor c⁻¹ kann durch eine bijektive Umbenennung absorbiert werden:

- Ist A nicht leer, ersetze dessen ersten Faktor x durch c⁻¹x.
- Ist A leer, ist B nicht leer; ersetze dessen letzten Faktor x durch xc⁻¹.

Das sind unabhängige Bijektionen von Koordinatenwerten. Nach dieser Umbenennung ist u=(y2 y3 y4)⁻¹ in der neuen Reihenfolge. Wähle die y-Werte des Sternpunkts als a2,a3,a4 und wende die Normalisierung aus §3.1 an. Der Produktfaktor vor der Inversion ist wieder a2 z2 z3 z4 a3 a4. Weil Teil 2 für jede Raumrichtung gilt, darf man die Ebenenschar der letzten Koordinate in genau dieser Produktreihenfolge verwenden. §3.2 ergibt den Widerspruch. Das Vertauschen von Projektionskoordinaten hier benennt die geometrischen Richtungen um, es vertauscht keine Faktoren innerhalb einer nichtabelschen Gruppenmultiplikation.

Wenn K aus einer längeren Produktgleichung durch Festhalten weiterer Koordinaten entstanden ist, kann man die festen Faktoren ebenso in benachbarte variable Faktoren absorbieren (oder einen Randfaktor auf die rechte Seite bringen). Damit entsteht eine Gleichung A u B=c mit insgesamt vier variablen Faktoren und demselben lokalen Hüllentyp. Das genügt auch für beliebige 4-Flachschnitte solcher Gruppenhüllen.

**Urteil:** Die Bemerkung des Originals ist richtig; die obige Ausführung schließt die bloß notatorische Verkürzung. Da jede volle Fläche allein schon e_K≥q−1 erzwingt und Gleichheit ausgeschlossen ist, folgt ganzzahlig e_K≥q. Kein Gegenbeispiel, keine Abbruchregel ausgelöst.

## 4. Lemma K′

Bezeichnungen wie in Stufe 4 §0: S überdeckt jede 2-Fläche in einer lateinischen Hülle L⊆A^r, r≥4. Für jeden festen Typ ij zerlegen q^(r−2) Flächen die Hülle, und die nichtnegativen Überschüsse E_F=|S∩F|−1 summieren sich zu e=|S|−q^(r−2). Bei einem lokalen 4-Flach liest man r=4 und e=e_K. Die Notation F_ij(0) bezeichnet die Fläche durch den gemeinsamen Kreuzpunkt; in einer beliebigen Hülle ist 0 hier bloß eine unabhängige Umbenennung der Koordinatenwerte. In der abelschen Summenhülle darf man den Kreuzpunkt durch Translation auf den Nullpunkt setzen, wobei die Summenkonstante auf 0 gesetzt wird (das gilt ebenso bei Fixierung zusätzlicher Koordinaten).

Seien ℓ2=F12(0) und ℓ3=F13(0) voll. Setze z=|S∩F14(0)|−1=E_F14(0). Wegen des gemeinsamen Kreuzpunkts in S und genau q Hüllenpunkten pro Fläche gilt 0≤z≤q−1. z zählt ausschließlich Zusatzpunkte auf der dritten Sternfläche, nicht deren gesamte Belegung.

### 4.1 Teil (a): jede lateinische Hülle

G′ vom Typ {1,2,4} durch 0 enthält die volle ℓ2. Von den q parallelen {1,2}-Flächen in G′ ist eine voll; alle anderen sind getroffen. Daher |S∩G′|≥q+(q−1)=2q−1. Zerlegt man dasselbe G′ in die q Flächen vom Typ {1,4}, so beträgt deren Überschusssumme |S∩G′|−q≥q−1.

G″ vom Typ {1,3,4} durch 0 liefert dasselbe. Die beiden Familien von {1,4}-Flächen teilen genau F14(0): In G′ sind die Koordinaten außerhalb {1,2,4} auf die Kreuzpunktwerte fixiert, in G″ entsprechend außerhalb {1,3,4}. Die gemeinsame Festlegung fixiert alles außerhalb {1,4}. Insbesondere wird keine andere Fläche doppelt gezählt. Ihr gemeinsamer Summand ist z. Da alle übrigen Flächen des Typs nichtnegativen Überschuss tragen,

```
e ≥ Σ_{F⊆G′, Typ 14} E_F + Σ_{F⊆G″, Typ 14} E_F − z
  ≥ 2(q−1) − z.
```

Die Beschreibung der Teilfamilien als Flächen durch die Punkte der vollen Kreuzarme stimmt: Entlang ℓ2 bzw. ℓ3 wird jeder Wert der zweiten bzw. dritten Koordinate genau einmal angenommen. Die Summenidentität selbst benötigt keine Gruppenstruktur. Auch für r>4 bleiben die übrigen Koordinaten fest; die lokale Summe ist Teil der globalen Typbilanz.

### 4.2 Teil (b): abelsche Gruppenhülle

Schreibe additiv L={x: Σx_i=0}. Die beiden Kreuzarme sind (t,−t,0,0,…) und (t,0,−t,0,…). Für jedes t≠0 sind das verschiedene Punkte in S mit x1=t, x4=0 und allen weiteren Koordinaten 0. Sie liegen in derselben {2,3}-Fläche. Die q−1 Flächen sind untereinander verschieden und jede trägt E_F≥1.

Betrachte P={(a,b,−b,−a,0,…): a,b∈A}. Wegen der abelschen Gruppenstruktur liegt P in L. Für festes b durchläuft a eine volle Hüllenfläche vom Typ {1,4}; für festes a durchläuft b eine volle Hüllenfläche vom Typ {2,3}. Es sind jeweils q disjunkte Flächen und sie zerlegen P. Bei b=0 erhält man genau F14(0), mit z+1 S-Punkten. Die anderen q−1 Flächen sind getroffen. Damit |S∩P|≥q+z.

Die Überschusssumme der {2,3}-Flächen in P ist also |S∩P|−q≥z. Jede dieser Flächen hat feste Werte x1=a und x4=−a. Die zuvor gezählten q−1 Doppelflächen haben x1=t≠0 und x4=0; ein Zusammenfallen würde −t=0, also t=0 erzwingen. Folglich sind die Familien disjunkt. Nichtnegativität der Überschüsse der übrigen Flächen liefert

```
e ≥ (q−1) + (|S∩P|−q) ≥ (q−1)+z.
```

Dieser Teil benutzt die Gruppenstruktur bei P. Eine Übertragung auf beliebige lateinische Hüllen wurde weder behauptet noch hier geprüft.

### 4.3 Zusammenführung

Beide Abschätzungen gelten gleichzeitig für dasselbe e und dasselbe z in der abelschen Gruppenhülle. Es wird nicht etwa das Überschussbudget verschiedener Typen addiert; man nimmt das Maximum zweier unterer Schranken für ein und dieselbe Zahl. Also

```
e ≥ max(2(q−1)−z, (q−1)+z)
  ≥ [2(q−1)−z + (q−1)+z]/2
  = 3(q−1)/2.
```

Für ganzzahliges e kann man aufrunden. Die kleinste mögliche rechte Seite des Maximums über ganzzahlige z∈[0,q−1] ist genau ceil(3(q−1)/2). Dies behauptet keine Existenz einer Überdeckung, die den Wert erreicht.

**Urteil:** Nr. 154 trägt vollständig. Der mathematische Zugewinn ist eine Kostenschranke für das volle Kreuz, keine robuste Teilkreuzschranke. Die numerische Aussage e≥2q−3 für beliebiges q und die Z-T-Frage bleiben davon unberührt.

## 5. Unabhängige exakte Kontrollen

Python 3, nur Standardbibliothek, kein Solver. Alle Rechnungen sind ganzzahlig oder Gruppenmultiplikationen. Keine Änderung des Repos.

- Für K: in Z5, Z7 und der nichtabelschen Gruppe S3 (Permutationen von drei Elementen, Komposition als Gruppenoperation) werden sämtliche q⁴ möglichen Kreuzzentren in den jeweiligen Produkthüllen mit c gleich dem Produkt des Zentrums betrachtet. Je Zentrum alle vier möglichen gemeinsamen Koordinaten, die tatsächliche zyklische Produktumordnung inklusive Absorption von c⁻¹ und die expliziten Normalisierungsbijektionen. Für alle β,d≠1 wird an beiden Randpositionen des normalisierten Produkts der erzwungene gleichfarbige Punktpaar-Typ überprüft. Die inverse Umbenennung wird benutzt, um beide Punkte in den ursprünglichen Hüllenkoordinaten zu überprüfen: Produkt gleich c, Farbe gleich, gleiche festgehaltene Raumkoordinate ungleich Sternwert. Das ist eine Kontrolle der algebraischen Identitäten, keine Enumeration von lateinischen Quadraten oder Überdeckungen.
- Für K′: in Z5 und Z7 werden die q affinen Transversalen mit zweiter Gleichung Σ_i i·x_i=level (i=0,1,2,3) mit dem vollen Kreuz und jeder Teilmenge der Nichtnullpunkte der dritten Sternfläche vereinigt. Die Konstruktion liefert q·2^(q−1) Testfälle (Wiederholungen von Mengen möglich). Der Code überprüft tatsächlich alle sechs Typbilanzen, die Schnitt- bzw. Disjunktheit der verwendeten Flächenfamilien, beide lokalen Summenidentitäten, den jeweiligen z-Wert und die zwei Abschätzungen. Die Testfamilie enthält alle z von 0 bis q−1. Die ausgegebenen Minimalwerte 7 bzw. 11 sind nur Minima dieser konstruierten Familie, keine unabhängig nachgewiesenen globalen Optima. Die Minimalschlupfe beziehen sich jeweils auf die zwei unteren Schranken, separat minimiert.

Aufruf:

```sh
python check_lemma_k.py > lemma_k_roh.txt 2>&1
```

Der folgende Code ist der tatsächlich ausgeführte Code; die folgende Ausgabe ist die unveränderte vollständige Standardausgabe (einschließlich etwaiger Standardfehler, hier keine). Alle Assertions sind bestanden. Die Rechnungen sind keine Voraussetzung für die allgemeinen Handbeweise oben.

### Anhang A: Code (`check_lemma_k.py`)

```python
#!/usr/bin/env python3
from itertools import product, permutations, combinations
from collections import Counter

class Group:
    def __init__(self, elems, mul, identity):
        self.E = tuple(elems)
        self.mul = mul
        self.one = identity
        self.inv = {a: next(b for b in self.E if mul(a,b)==identity and mul(b,a)==identity) for a in self.E}
    def p(self, *xs):
        out = self.one
        for x in xs:
            out = self.mul(out,x)
        return out
    def i(self, x):
        return self.inv[x]

def cyclic(q):
    return Group(range(q),lambda a,b:(a+b)%q,0)

def s3():
    return Group(permutations(range(3)),lambda a,b:tuple(a[b[i]] for i in range(3)),(0,1,2))

def check_K(name, G):
    E, one, p, inv = G.E, G.one, G.p, G.i
    nonid = [a for a in E if a!=one]
    centers = configurations = pairs = 0
    for a in product(E, repeat=4):
        c=p(*a); centers+=1
        for j in range(4):
            # Cyclic order in B c^{-1} A (A before j, B after j).
            order=list(range(j+1,4))+list(range(j))
            def to_y(x):
                y=[x[k] for k in order]
                if j: y[3-j]=p(inv(c),y[3-j])
                else: y[-1]=p(y[-1],inv(c))
                return y
            def from_y(y):
                y=list(y)
                if j: y[3-j]=p(c,y[3-j])
                else: y[-1]=p(y[-1],c)
                return y
            b0,b1,b2=to_y(a)
            # z=(b0^-1 y0, y1 b1^-1, b1 y2 b2^-1 b1^-1)
            def decode(z):
                u,v,w=z
                y=(p(b0,u),p(v,b1),p(inv(b1),w,b1,b2))
                x=[one]*4
                for k,vv in zip(order,from_y(y)): x[k]=vv
                x[j]=inv(p(*y))
                assert p(*x)==c
                assert x[j]==inv(p(b0,*z,b1,b2))
                assert all((x[k]==a[k])==(z[t]==one) for t,k in enumerate(order))
                return tuple(x)
            assert decode((one,one,one))==a
            configurations+=1
            for beta,d in product(nonid,repeat=2):
                for z,zprime in [((one,one,d),(beta,inv(beta),d)),((d,one,one),(d,beta,inv(beta)))]:
                    x,y=decode(z),decode(zprime)
                    assert x!=y and x[j]==y[j]
                    edge=2 if z[2]==d and z[0]==one else 0
                    assert x[order[edge]]==y[order[edge]]!=a[order[edge]]
                    pairs+=1
    print(f'K {name}: centers={centers}, shared-coordinate cases={configurations}, forced equal-color pairs={pairs}, OK')

def check_Kprime(q):
    L=[x for x in product(range(q),repeat=4) if sum(x)%q==0]
    types=list(combinations(range(4),2))
    def key(x,ij): return tuple(x[k] for k in range(4) if k not in ij)
    def face(ij): return {x for x in L if key(x,ij)==(0,0)}
    f12,f13,f14=map(face,[(0,1),(0,2),(0,3)])
    cross=f12|f13
    G1={x for x in L if x[2]==0}; G2={x for x in L if x[1]==0}
    P={x for x in L if (x[0]+x[3])%q==0}
    A={key(x,(0,3)) for x in G1}; B={key(x,(0,3)) for x in G2}
    U={key(x,(1,2)) for x in P}; V={(t,0) for t in range(1,q)}
    assert len(A)==len(B)==len(U)==q and A&B=={(0,0)} and not U&V
    assert len({key(x,(0,3)) for x in P})==q
    # Affine transversals, plus the full cross and arbitrary extra axis points.
    zs=sorted(f14-{(0,0,0,0)}); cases=0; observed=set(); minimum=None
    min_slacks=[None,None]
    for level in range(q):
        T={x for x in L if sum(i*v for i,v in enumerate(x))%q==level}
        assert len(T)==q*q
        for mask in range(1<<len(zs)):
            S=T|cross|{x for i,x in enumerate(zs) if (mask>>i)&1}
            e=len(S)-q*q; z=len(S&f14)-1
            E={}
            for ij in types:
                C=Counter(key(x,ij) for x in S)
                assert len(C)==q*q
                E[ij]={k:v-1 for k,v in C.items()}
                assert sum(E[ij].values())==e
            E14=E[(0,3)]; E23=E[(1,2)]
            assert E14[(0,0)]==z
            assert sum(E14[k] for k in A)==len(S&G1)-q>=q-1
            assert sum(E14[k] for k in B)==len(S&G2)-q>=q-1
            assert sum(E23[k] for k in U)==len(S&P)-q>=z
            assert all(E23[k]>=1 for k in V)
            slacks=[e-(2*(q-1)-z),e-(q-1+z)]
            assert min(slacks)>=0 and 2*e>=3*(q-1)
            for i,s in enumerate(slacks): min_slacks[i]=s if min_slacks[i] is None else min(s,min_slacks[i])
            cases+=1; observed.add(z); minimum=e if minimum is None else min(e,minimum)
    print(f"K' Z{q}: constructed covers={cases}, z={sorted(observed)}, min e in tested family={minimum}, min slacks={min_slacks}, OK")

if __name__=='__main__':
    for name,G in [('Z5',cyclic(5)),('Z7',cyclic(7)),('S3',s3())]: check_K(name,G)
    for q in (5,7): check_Kprime(q)

```

### Anhang B: Unveränderte Rohausgabe (`lemma_k_roh.txt`)

```text
K Z5: centers=625, shared-coordinate cases=2500, forced equal-color pairs=80000, OK
K Z7: centers=2401, shared-coordinate cases=9604, forced equal-color pairs=691488, OK
K S3: centers=1296, shared-coordinate cases=5184, forced equal-color pairs=259200, OK
K' Z5: constructed covers=80, z=[0, 1, 2, 3, 4], min e in tested family=7, min slacks=[0, 2], OK
K' Z7: constructed covers=448, z=[0, 1, 2, 3, 4, 5, 6], min e in tested family=11, min slacks=[0, 4], OK
```
