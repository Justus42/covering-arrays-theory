# R3-TQ: Unabhängige Gegenlese von Satz T′ und Lemma R

**Status:** C, Gegenlese mit Abbruch in Prüfpunkt 4. Keine Statusänderung im Repo.

**Lesestand:** `Justus42/covering-arrays-theory`, `main @ 8b8a940001a1d73dca7fe135c010469d5b8ab938` ([Commit](https://github.com/Justus42/covering-arrays-theory/commit/8b8a940001a1d73dca7fe135c010469d5b8ab938)). Alle Dateien am selben festen Commit gelesen.

**Lesebasis:** `docs/fernziel/AUFTRAG_R3_TQ_GEGENLESE_T_STRICH_R.md` (Auftrag), `claude/R3_TQ_SATZ_E_FABLE.md` (§§1–5, 7 als Prüfgegenstand), `claude/R3_TQ_M3P_GEGENKONTO_FABLE.md` (Satz T), `R3_TQ_KOMPLEMENT_GLOBAL_CHATGPT.md` (K3/K4), `claude/R3_TQ_DICHOTOMIE_FABLE.md` (Q4). Die Vergleichsdatei `R3_TQ_SATZ_E_ABNAHME_CLAUDE.md` wurde erst nach Abschluss der eigenen Prüfung bis zur Abbruchstelle einschließlich der vorgeschriebenen Codekontrolle gelesen. Keine weiteren Repo-Dateien oder Literatur benutzt.

**Befund:** (I), K3′, Flächenwert und Satz T′ stimmen. Die beiden im Auftrag zitierten Hauptungleichungen von Korollar E′ stimmen (asymptotisch bei festem ε). Die unmittelbar anschließende quantitative Schichtfolgerung in Fables §3 lässt jedoch eine notwendige Voraussetzung weg: Der Beitrag der leichten Flächen darf nicht die rechte Seite bereits allein tragen. Das berührt die quantitative Zusatzfolgerung von E′, nicht den Satz T′ und nicht die qualitative Trägerbedingung. Entsprechend der Abbruchregel keine anschließende theoretische Gegenlese von Lemma R oder §5/§7. Die vorgeschriebenen numerischen Werte für R sind dennoch beigefügt; sie ersetzen diese Gegenlese nicht.

## 1. (I) und K3′ — korrekt

Setze n=q+2, B=q^q, J=binom(n,2), N=B+d. Jede 2-Fläche trifft S, also gibt es mindestens B belegte Geraden jeder Richtung (fixiere eine zweite freie Achse). Somit P₁=L−nB≥0. Die Zahl der Außenpunkte ist q²B−N. Jeder belegten Geraden gehören genau q Punkte an; jeder Punkt von S liegt auf genau n belegten Geraden. Daher

```
Σ_{x∉S} t(x) = qL−nN,
A := Σ_{x∉S}(t(x)−1)_+
   = qL−nN−(q²B−N)+n₀
   = (q−1)B−(q+1)d+n₀+qP₁.
```

Das ist (I), inklusive Vorzeichen und Koeffizienten. Aus der Flächenbilanz Σ_F(m_F−1)=Jd folgt d≥0. Tatsächlich d>0 für q≥3: andernfalls wären alle Flächen Singletons und alle Außengitter leer. Die Inzidenzidentität von Prüfpunkt 2 ergäbe A=0, im Widerspruch zu (I).

Mit der in Prüfpunkt 2 nachgewiesenen Identität Σ_F v(F)=A und v̄=A/(Jd) folgt exakt

```
d(q+1+Jv̄) = (q−1)B+n₀+qP₁,
d/q^(q−2) ≥ q²(q−1)/(q+1+Jv̄).
```

Da jede leere Gitterzelle t≥2 hat, ist ihr Gewicht 2/t≤1. Also v̄≤ē=X/(Jd); Gleichheit genau dann, wenn jede leere Gitterzelle Typ 2 hat. Dies betrifft nur G_F∖S, nicht die Punkte des Gitters, die in S liegen. Die Gleichung folgt auch durch X−G=A aus Q4; kein neuer Zählansatz erforderlich.

## 2. Wert v(F) — korrekt

Fixiere x∉S und zwei freie Achsen i,j. Die zugehörige 2-Fläche F durch x ist eindeutig. Der Wert x_i liegt in der i-Projektion von S∩F genau dann, wenn die Gerade durch x in Richtung j belegt ist. Analog für x_j und Richtung i. Also gilt

```
x ∈ G_F  ⇔  beide Geradenrichtungen i,j sind bei x belegt.
```

Ein Singleton hat G_F=S∩F, kann also keinen Außenpunkt enthalten. Damit liegt x in genau binom(t(x),2) Gittern, sämtlich von Nichtsingletons; für t≤1 in keinem. Im Summenaustausch trägt x mit t≥2 genau binom(t,2)·2/t=t−1 bei. Folglich

```
Σ_F |G_F∖S| = Σ_{x∉S} binom(t(x),2) = X,
Σ_F v(F) = Σ_{x∉S}(t(x)−1)_+ = A = X−G.
```

Kein Mehrfachzählungsfehler: Die Vielfachheit wird gerade durch die Zahl der Richtungs-Paare und den Faktor 2/t kompensiert.

## 3. Satz T′ — korrekt

Sei 𝒟 eine beliebige Teilfamilie der Nichtsingletons 𝒩; U ihre Gittervereinigung, X_l die Zahl leerer Gitterzellen der Komplementfamilie mit Vielfachheit. W={x∉S:t(x)≥2}.

1. Aus (I): Σ_W(t−1)=A≥(q−1)B−(q+1)d. Es wird nur der nichtnegative Anteil n₀+qP₁ fallengelassen.
2. Für x∈W∖U kann keine Fläche aus 𝒟 x in ihrem Gitter enthalten, sonst wäre x∈U. Alle binom(t,2) Gitter aus Prüfpunkt 2 gehören daher zu 𝒩∖𝒟. Da t−1≤binom(t,2), gilt Σ_{W∖U}(t−1)≤X_l. Die rechte Seite kann auch Gitterzellen in U zählen; dies ist eine zulässige obere Abschätzung, keine behauptete Gleichheit.
3. Cauchy–Schwarz auf W∩U ergibt das Quadrat der Summe höchstens |W∩U|·Σ_{W∩U}(t−1)². Wegen |W∩U|≤|U∖S| und (t−1)²≤t(t−1)=2 binom(t,2) ist dies höchstens 2|U∖S|X. Der leere Träger ist mit abgedeckt.

Addition liefert genau

```
(q−1)B−(q+1)d ≤ A ≤ X_l + sqrt(2|U∖S|X).
```

Die stärkere mittlere Ungleichung mit A gilt ebenfalls. T′ ist für echte Mengen bewiesen; keine Übertragung auf allgemeine M3P-Konten beansprucht. Die Codekontrolle prüft beide Fassungen.

## 4. Korollar E′ — korrigierbar (quantitative Schichtfolgerung)

### Hauptungleichung und angegebene Minimumschranke: korrekt

Aus K4: Für s=min(a_F,b_F) gilt ab−m≤s(m−1). Daher X_l≤εqJd und X≤qJd. Schreibe c=d/q^(q−2), θ=|U∖S|/(qB), und r=2J/q²=(q+2)(q+1)/q²=1+3/q+2/q². Division von T′ durch qB liefert ohne O-Terme

```
1−1/q−c(q+1)/q³ ≤ r εc/2 + sqrt(r θc).            (4.1)
```

Da r≥sqrt(r)≥1, folgt insbesondere

```
sqrt(θc)+εc/2 ≥ (1−1/q−c(q+1)/q³)/r.              (4.2)
```

Dies rechtfertigt die behauptete asymptotische Ungleichung mit 1−O((1+c)/q), sogar mit Fehler O(1/q+c/q²). Für festes ε>0 ist die Minimumschranke korrekt: Setze M=min{1/ε,1/(4θ)}, mit 1/0=∞. Gälte c≤(1−δ)M für festes δ∈(0,1), dann wäre c beschränkt und die linke Seite von (4.2) höchstens (1−δ)/2+sqrt(1−δ)/2<1. Die rechte Seite strebt gegen 1. Daher c≥(1−o(1))M. Bei zugleich variierendem ε→0 und unbeschränktem c muss man die Fehlerterme von (4.1) beachten; diese zusätzliche Uniformität wird hier nicht bestätigt.

Die qualitative Aussage über den Träger o(qB) stimmt: Auf einer hypothetischen Folge mit c≤C wähle ein festes ε mit εC/2<1. Ist θ=o(1), widerspricht dies (4.1). Für diese Argumentation genügt bereits die Trägerbedingung bei einem entsprechend kleinen festen ε; die im Text verlangte Bedingung für jedes feste ε ist hinreichend.

### Erste Abbruchstelle: Schichtenfolgerung in §3

Fable schreibt unmittelbar nach dem Korollar:

> Liegen diese Gitter in λ Schichten der Kodimension 3, so ist θ ≤ λ/q² und c ≳ q²/(4λ).

Der erste Teil stimmt: Jede solche Schicht hat q^(n−3)=B/q Punkte, also |U∖S|≤λB/q. Die anschließende Abschätzung für c folgt **nicht ohne weitere Voraussetzung** aus Korollar E′. Die Minimumschranke darf nicht durch ihren zweiten Eintrag ersetzt werden, wenn der erste kleiner ist. Insbesondere kann für festes ε und λ=o(q²) die linke Seite von (4.2) ihren nötigen Wert allein durch εc/2 erreichen. Als rein algebraische Probe genügen ε=1/2, c=4, θ=1/q²: (4.1) ist erfüllt, aber die behauptete Schichtschranke für λ=1 wäre asymptotisch von Ordnung q². Das ist ein Gegenbeispiel zur *Folgerung aus der Ungleichung*, kein konstruiertes echtes Array mit diesen Parametern.

**Präzise Korrektur:** Für λ>0 folgt aus (4.2) lediglich

```
c ≥ (q²/λ) · [ (1−1/q−c(q+1)/q³)/r − εc/2 ]_+². (4.3)
```

Insbesondere erhält man c≥(1−o(1))q²/(4λ), wenn zusätzlich c=O(1) und εc≤1 gelten. Bei festem ε lautet die direkt aus der Minimumfassung verfügbare Schranke c≥(1−o(1)) min{1/ε,q²/(4λ)}. Für λ=0 arbeitet man unmittelbar mit (4.1). Die qualitative Ω(q²)-Schichtfolgerung bei c≤C bleibt richtig, wenn die Schichtannahme für einen hinreichend kleinen festen Schwellenwert ε (etwa ε≤1/C) gilt. Die stärkere unqualifizierte quantitative Aussage ist nicht belegt; ebenso darf die daran anschließende Boxschwelle nicht ohne die entsprechende Kontrolle des leichten Terms übernommen werden.

**Reichweite des Fehlers:** Korollar E′, quantitative Zusatzfolgerung; keine Widerlegung von T′, der Hauptungleichung von E′ oder der qualitativen Konzentrationsaussage. Nicht bloß ein geänderter numerischer Faktor: ohne die Zusatzbedingung kann der aus der Trägergröße abzuleitende Gewinn ganz wegfallen. Es wird kein Gegenarray zur eigentlichen Schichtbehauptung beansprucht. Die erforderliche Korrektur ist eine explizite Einschränkung bzw. (4.3), kein neuer Forschungsansatz.

Hier endet die theoretische Gegenlese nach der vorgegebenen Abbruchregel.

## 5. Lemma R — nicht abschließend geprüft (Abbruch)

Keine Einstufung als korrekt, korrigierbar oder falsch: Die vier Beweisschritte und die Äquivalenz wurden nach der Abbruchstelle nicht mehr theoretisch begutachtet. Die vorgeschriebene numerische Prüfung des Quotienten v(F)/(m_F−1) ist unten enthalten. Sie ist keine Prüfung der Äquivalenz und keine Bestätigung von R.

## 6. Naben und Handwerte — nicht abschließend geprüft (Abbruch)

Keine theoretische Gegenlese von (W)/(N) oder der gesamten Tabelle in §7. Die K2-Werte von v̄ und ē werden im Rahmen der obligatorischen Codeprüfung von (I)/K3′ reproduziert (6/5 und 3 bei q=3; 4/3 und 4 bei q=4). Die zwei im Text genannten realen Messarrays wurden nicht neu ausgewertet, weil deren Rohdaten nicht zur Lesebasis gehören. Keine Einstufung des gesamten Prüfpunkts nach dem Abbruch.

## Prüfpflicht: eigener Code und Rohoutput

Python-Standardbibliothek, Seed 20261209. Je q=3,4: K2 und drei zufällig ergänzte echte Mengen. Covering-Eigenschaft wird exakt durch die vollständige Anzahl JB nichtleerer 2-Flächen geprüft. Geraden, Projektionen und Gitter werden separat aus S aufgebaut; die Inzidenzvielfachheit wird für jeden Außenpunkt kontrolliert. T′ wird für sechs Teilfamilien je Menge geprüft (leer, voll, eine Orientierung, zufällige Viertel-, Halb- und Dreiviertel-Auswahl), insgesamt 48 Prüfungen; auch die stärkere Fassung mit A und die Einzelabschätzungen. Quadratprüfung mit Positivteil vermeidet Rundungsfehler. Brüche sind exakt. Für eine zufällige Menge werden sämtliche Werte von v(F)/(m_F−1) als exaktes Histogramm ausgegeben.

**Grenze des Tests:** K2 hat bereits alle Geraden belegt; seine Obermengen deshalb ebenfalls. Die Außentypen sind immer n, und n₀=0. Die Mengen haben großen d, daher ist die Satzform von T′ hier leer; die stärkere Fassung mit A prüft die wirkliche Gitterzählung. Das sind die ausdrücklich verlangten Tests, kein empirischer Nachweis für kleine d oder für die asymptotische Schichtaussage. Kein Repo-Code benutzt.

### Ausgeführter Code

```python
from itertools import product, combinations
from collections import defaultdict, Counter
from fractions import Fraction
from random import Random
from math import comb

def check(q, S, label, rng, ratios=False):
    n=q+2; B=q**q; I=list(range(n)); pairs=list(combinations(I,2)); J=len(pairs)
    cube=list(product(range(q),repeat=n)); d=len(S)-B
    def key(x,free): return (free,tuple(x[i] for i in I if i not in free))
    faces=defaultdict(list); lines=set()
    for x in sorted(S):
        for p in pairs: faces[key(x,p)].append(x)
        for i in I: lines.add(key(x,(i,)))
    assert len(faces)==J*B and sum(len(f)-1 for f in faces.values())==J*d
    outside=set(cube)-S
    t={x:sum(key(x,(i,)) in lines for i in I) for x in outside}
    L=len(lines); P1=L-n*B; n0=sum(v==0 for v in t.values())
    A=sum(max(v-1,0) for v in t.values()); X=sum(comb(v,2) for v in t.values())
    assert sum(t.values())==q*L-n*len(S)
    assert P1>=0 and A==(q-1)*B-(q+1)*d+n0+q*P1
    grids={}; values={}; counts=Counter()
    for f,pts in faces.items():
        if len(pts)==1: continue
        p,z=f; i,j=p; u=list(pts[0]); grid=set()
        for a,b in product(sorted({x[i] for x in pts}),sorted({x[j] for x in pts})):
            u[i]=a; u[j]=b; grid.add(tuple(u))
        H=grid-S; grids[f]=H
        counts.update(H)
        assert all(t[x]>=2 for x in H)
        values[f]=sum((Fraction(2,t[x]) for x in H),Fraction(0))
        assert values[f]<=len(H)<=q*(len(pts)-1)
    assert all(counts[x]==comb(t[x],2) for x in outside)
    assert sum(map(len,grids.values()))==X and sum(values.values())==A
    vb=Fraction(A,J*d); eb=Fraction(X,J*d)
    assert vb<=eb and Fraction((q-1)*B+n0+q*P1,q+1+J*vb)==d
    # T': empty, full, a single orientation, and independent random selections.
    fs=sorted(grids); Ds=[[],fs,[f for f in fs if f[0]==pairs[0]]]
    Ds += [rng.sample(fs,len(fs)*k//4) for k in (1,2,3)]
    checks=[]
    for D in Ds:
        D=set(D); U=set().union(*(grids[f] for f in D)); Xl=sum(len(H) for f,H in grids.items() if f not in D)
        Wout={x for x in outside-U if t[x]>=2}; Win={x for x in U if t[x]>=2}
        aout=sum(t[x]-1 for x in Wout); ain=sum(t[x]-1 for x in Win)
        assert aout<=Xl and ain*ain<=2*len(U)*X
        # Squared form, with positive part, avoids rounding.
        assert max(0,(q-1)*B-(q+1)*d-Xl)**2<=2*len(U)*X
        assert max(0,A-Xl)**2<=2*len(U)*X
        checks.append((len(D),len(U),Xl))
    print(f'q={q} {label}: N={len(S)} d={d} L={L} P1={P1} n0={n0} A={A} X={X} vbar={vb} ebar={eb}; I/K3/Tprime OK')
    print('  (|D|, |U-S|, X_l):',checks)
    if ratios:
        hist=Counter(values[f]/(len(faces[f])-1) for f in fs)
        print('  v(F)/(m_F-1) histogram:',', '.join(f'{r}: {k}' for r,k in sorted(hist.items())))
        assert sum(hist.values())==len(fs)

rng=Random(20261209)
for q in (3,4):
    cube=list(product(range(q),repeat=q+2)); K={x for x in cube if sum(x)%q==0}; pool=sorted(set(cube)-K)
    check(q,K,'K2',rng)
    for k in (q,len(pool)//10,len(pool)//2):
        S=K|set(rng.sample(pool,k)); check(q,S,f'K2+{k}',rng,ratios=(q==3 and k==q))
print('ALL ASSERTIONS PASSED')

```

### Rohoutput

```text
q=3 K2: N=81 d=54 L=405 P1=270 n0=0 A=648 X=1620 vbar=6/5 ebar=3; I/K3/Tprime OK
  (|D|, |U-S|, X_l): [(0, 0, 1620), (270, 162, 0), (27, 162, 1458), (67, 145, 1218), (135, 162, 810), (202, 162, 408)]
q=3 K2+3: N=84 d=57 L=405 P1=270 n0=0 A=636 X=1590 vbar=106/95 ebar=53/19; I/K3/Tprime OK
  (|D|, |U-S|, X_l): [(0, 0, 1590), (270, 159, 0), (27, 159, 1431), (67, 148, 1194), (135, 159, 798), (202, 159, 398)]
  v(F)/(m_F-1) histogram: 2/3: 30, 6/5: 240
q=3 K2+16: N=97 d=70 L=405 P1=270 n0=0 A=584 X=1460 vbar=146/175 ebar=73/35; I/K3/Tprime OK
  (|D|, |U-S|, X_l): [(0, 0, 1460), (270, 146, 0), (27, 146, 1314), (67, 136, 1098), (135, 146, 729), (202, 146, 372)]
q=3 K2+81: N=162 d=135 L=405 P1=270 n0=0 A=324 X=810 vbar=6/25 ebar=3/5; I/K3/Tprime OK
  (|D|, |U-S|, X_l): [(0, 0, 810), (270, 81, 0), (27, 81, 729), (67, 76, 607), (135, 81, 415), (202, 81, 215)]
q=4 K2: N=1024 d=768 L=6144 P1=4608 n0=0 A=15360 X=46080 vbar=4/3 ebar=4; I/K3/Tprime OK
  (|D|, |U-S|, X_l): [(0, 0, 46080), (3840, 3072, 0), (256, 3072, 43008), (960, 3033, 34560), (1920, 3072, 23040), (2880, 3072, 11520)]
q=4 K2+4: N=1028 d=772 L=6144 P1=4608 n0=0 A=15340 X=46020 vbar=767/579 ebar=767/193; I/K3/Tprime OK
  (|D|, |U-S|, X_l): [(0, 0, 46020), (3840, 3068, 0), (256, 3068, 42952), (960, 3021, 34514), (1920, 3068, 23008), (2880, 3068, 11506)]
q=4 K2+307: N=1331 d=1075 L=6144 P1=4608 n0=0 A=13825 X=41475 vbar=553/645 ebar=553/215; I/K3/Tprime OK
  (|D|, |U-S|, X_l): [(0, 0, 41475), (3840, 2765, 0), (256, 2765, 38710), (960, 2736, 31111), (1920, 2765, 20719), (2880, 2765, 10385)]
q=4 K2+1536: N=2560 d=2304 L=6144 P1=4608 n0=0 A=7680 X=23040 vbar=2/9 ebar=2/3; I/K3/Tprime OK
  (|D|, |U-S|, X_l): [(0, 0, 23040), (3840, 1536, 0), (256, 1536, 21504), (960, 1518, 17340), (1920, 1536, 11424), (2880, 1536, 5696)]
ALL ASSERTIONS PASSED
```

Alle Assertions bestanden. Insbesondere ist für q=3, K2+3 die Verteilung 30 Flächen mit Quotient 2/3 und 240 Flächen mit Quotient 6/5. Sie zählt genau 270 Nichtsingleton-Flächen.

## Vergleich mit der Claude-Abnahme und Abschluss

Die nach Abschluss der eigenen Prüfung gelesene Claude-Abnahme bestätigt ebenfalls (I), K3′, T′ und die Hauptungleichung von E′. Die hier isolierte quantitative Schichtfolgerung ist in ihrer Prüftabelle nicht gesondert abgehandelt. Ihre positive Bewertung von Lemma R und §5 ist kein Ersatz für die abgebrochene unabhängige Prüfung und wird hier nicht als eigenes Urteil übernommen.

Ein Durchgang, Abbruch beim ersten festgestellten Begründungsmangel. Keine Arbeit an Lemma Z, keine Literaturrecherche, keine Repo-Änderung. Die numerische Prüfpflicht ist erfüllt; die theoretischen Punkte 5 und 6 bleiben offen.

**Schlusssatz:** Satz T′ bestätigt; Korollar E′ in seiner Hauptfassung bestätigt, die quantitative Schichtfolgerung korrigierbar; Lemma R aufgrund der Abbruchregel weder unabhängig bestätigt noch widerlegt.
