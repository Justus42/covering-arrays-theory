# Auftrag L — Unabhängige Gegenlese von Fables Q1–Q4

**Urteil: korrekt, unter den Voraussetzungen von D3/D4 und für echte Covering Arrays.** Beide von Fable behaupteten Konstanten sind bestätigt. Insbesondere gibt es keinen Fehler in der Verwendung der D4-Zwischenaussagen oder in der Integration der schlechten Überschussquote. Die aufgerundete Zahl `3,0029` in der später gelesenen Abnahme ist hingegen nicht durch Fables numerisches Zertifikat gedeckt; Fables eigene Abrundung auf `3,0028` ist korrekt.

## 0. Rahmen und Lesebasis

`Justus42/covering-arrays-theory`, Zweig `main`, fixierter Commit [`6449356918b6b1d037d2dad3cc680664f7c2cb4a`](https://github.com/Justus42/covering-arrays-theory/commit/6449356918b6b1d037d2dad3cc680664f7c2cb4a).

| Datei unter `docs/fernziel/` | Lesebereich | Blob-SHA |
|---|---|---|
| `AUFTRAG_R3_TQ_GEGENLESE_Q.md` | vollständig | `2cc4ec82febbfd45d5f2eb3319df2f13b3332f3d` |
| `claude/R3_TQ_DICHOTOMIE_FABLE.md` | vollständig | `5356487aabd6a1a697bec50e3badfb3e58f85f84` |
| `R3_TQ_KONSTANTE_OPT_CHATGPT.md` | D3, D4 | `f483c65c6ca64625ffbbda818818f4756600187c` |
| `R3_TQ_DICHOTOMIE_ABNAHME_CLAUDE.md` | erst nach unabhängiger Prüfung und ausgeführter Rechnung gelesen | `a0e8f5e81342bab08dc8faa97a91009594868fb5` |

Keine anderen Quelldateien, keine Literaturrecherche, keine Repo-Änderung. Ein Durchgang in der verlangten Reihenfolge. D3/D4 werden als Eingang benutzt; dies ist keine erneute unabhängige Herleitung aller Vorläuferlemmata von D. Die beiden benötigten Zwischenaussagen werden ausdrücklich aus den Ungleichungen im Rollenabsatz rekonstruiert. Keine Optimierung der Konstanten.

Notation wie bei Fable. Insbesondere `n=q+2`, `B=q^q`, `d=|S|−B`, `J=binom(n,2)`, `K=qJd/3`, `q≥3`. Es genügt, Arrays ohne doppelte Zeilen zu behandeln: Das Streichen von Duplikaten erhält die Überdeckung. Alle Kirschen werden als ungeordnete Flächenpaare an einem bezeichneten Arraypunkt gezählt. Der Name `H` steht für `min(a,b)≥3q/4`, `Z` als Flächentyp für `m=2`; die globale Defizitsumme `Z` wird wie in Q4 bezeichnet. Beide Flächentypen sind für `q≥3` disjunkt.

## 1. Q1 — korrekt

Zwei verschiedene Koordinaten-2-Flächen durch `p∈S`, die eine Gerade teilen, haben freie Achsenpaare `{a,b}` und `{a,c}` mit `a,b,c` verschieden. Die gemeinsame Gerade ist eindeutig `L_a(p)`; ihr gemeinsamer 3-Schnitt ist eindeutig durch die freien Achsen `{a,b,c}` und die übrigen festen Werte von `p` bestimmt. Umgekehrt erzeugen zwei verschiedene Flächen durch `L_a(p)` genau eine solche Kirsche. Verschiedene Punkte auf der gleichen Geraden zählen absichtlich separat.

Fixiere `(p,a)` und schreibe `z,h,D` wie Fable. Die Zahl gemischter Kirschen ist `zh`; die Zahl ungemischter ist `binom(D,2)−zh`, mindestens

`binom(z,2)+binom(h,2) = zh − (z+h)/2 + (z−h)^2/2`.

Die Zusatztypen außerhalb `Z∪H` können diese untere Schranke nicht vermindern. Für jedes `p∈F∩S` wird eine Fläche `F∈Z∪H` an genau zwei Paaren `(p,a)` gezählt, einmal pro freier Achse. Daher exakt

`Σ_(p,a) (z+h)/2 = Σ_(F∈Z∪H) m_F`.

Summieren gibt Q1 mit der richtigen Vielfachheit und dem richtigen Vorzeichen. Weder eine einfache Geradenbelegung noch ein Verbot von HH-Kirschen ist vorausgesetzt. Für M3P ohne globale Punktkopplung folgt Q1 nicht, da gerade die gemeinsame Punktmenge benutzt wird.

## 2. D4-Zwischenaussagen — beide korrekt

Setze `x=k/q`, `f=1−x+ux`, `D_*` gleich der Summe der vier Graddefizite der zwei starken Ebenen. Aus D4 vor dem Rollenabsatz:

`1−u≤x≤1+2u`, `D_*≤(8/3)fq`, `0<u≤1/100`, `1/q≤u/300`.

### (ii) Restüberschuss einer H-Klasse

Sei `F*` ihre starke Ebene. Da `m_*≥a_*,b_*`, gilt `m_*≥q−D_*`. Die Summe des Überschusses aller anderen Ebenen dieser Klasse ist *exakt* `k−(m_*−1)`, also höchstens `k−q+D_*+1`. Nach Division durch `q`:

`x−1+D_*/q+1/q ≤ (5/3)(1−x)+(8/3)ux+1/q`

`≤ [(5/3)+(8/3)·1,02+1/300]u < 5u`.

Das begrenzt den **gesamten** Restüberschuss, nicht bloß die Zahl der Zweierflächen. Fable benutzt eine tatsächlich bewiesene Zwischenabschätzung; dass D4 im hervorgehobenen Resultat nur die Anzahl von Zweierflächen nennt, ist kein Einwand.

### (iii) Strukturierte Zweier in der dritten Klasse

Schreibe die starken Ebenen als `X*={x_coord=x_*}`, `Y*={y_coord=y_*}`. (Die normierte Größe `x=k/q` ist nicht die Koordinate.) Sei `d_xz`, `d_yz` das Defizit der jeweiligen z-Projektion und `d_xy` das Defizit der y-Projektion von `X*`.

Mindestens `q−d_xz−d_yz` z-Werte werden von beiden starken Ebenen getroffen. Entferne **sämtliche** z-Werte, für die ein Arraypunkt auf `X*∩Y*` existiert. Die Zahl der entfernten Werte ist höchstens die Zahl der Arraypunkte auf dieser gemeinsamen Geraden. In `X*` ist die maximale Multiplizität eines y-Werts höchstens `m_X−a_X+1`, wobei `a_X=q−d_xy`; ferner `m_X≤k+1`. Die Zahl der entfernten Werte ist daher höchstens `k+2−q+d_xy`. Dies ist auch dann richtig, wenn die gemeinsame Gerade mehrere Punkte trägt: Sie werden nicht als zwei verschiedene strukturierte Punkte verwendet.

Für die verbleibende Wertemenge `I` gilt folglich

`|I|≥q−D_*−(k−q)−2`.

Jede Ebene in `I` enthält mindestens einen Punkt aus `X*\Y*` und einen aus `Y*\X*`. Die beiden Punkte unterscheiden sich in beiden freien Koordinaten. Es ist an dieser Stelle noch **nicht** behauptet, dass die Ebene genau zwei Punkte hat.

Sei `r` die Anzahl der Ebenen in `I` mit mehr als zwei Punkten. Die dritte Klasse trägt insgesamt `k` Überschuss; jede Ebene in `I` verbraucht mindestens eine Einheit, jede der `r` Ebenen eine zusätzliche. Also `k≥|I|+r`, mithin bleiben mindestens `2|I|−k` Ebenen mit genau zwei Punkten. Nur diese werden als strukturierte Zweier gezählt. Für ihre Anzahl `str` ergibt sich

`q−str≤2D_*+3(k−q)+4`,

`(q−str)/q ≤ (7/3)(1−x)+(16/3)ux+4/q`

`≤ [(7/3)+(16/3)·1,02+4/300]u < 8u`.

Damit ist gerade Fables stärkere Beschreibung der Zweierflächen nachgewiesen. Die Formulierung in D über die Werte, bei denen beide Punkte identisch sind, darf als Entfernung aller Werte mit einem gemeinsamen Arraypunkt gelesen werden; die dortige Multiplizitätsschranke begründet exakt diese sichere Wahl. Keine Annahme `T=0`. Keine Doppelzählung der Punkte in mehreren strukturierten Zweiern, denn sie liegen in derselben Ebenenklasse.

## 3. Q2 — korrekt (beide Fälle)

### Fall a: guter Schnitt

Sei `j_p` die Zahl seiner Nichtsingleton-Ebenen durch `p`, `ν` ihre Anzahl insgesamt. An jedem Punkt gibt es genau `binom(j_p,2)` Kirschen, höchstens `j_p` für `j_p≤3`.

Die `str` strukturierten Zweier liefern `2str` **verschiedene** Arraypunkte mit je einer gemischten Kirsche, also `zh≥2str`. Für einen solchen Punkt gilt:

| `j_p` | höchstens ungemischte Kirschen | Reduktion gegenüber `j_p` |
|---|---|---|
| 2 | 0 | 2 |
| 3 | 2 | 1 |

Die letzte Schranke braucht keine Festlegung des Typs der dritten Ebene. Definiere `t₃` als die Anzahl der strukturierten Punkte mit `j_p=3` (nicht die Zahl aller Punkte des Schnittes mit drei Nichtsingleton-Ebenen). Ein solcher Punkt liegt in genau einer starken H-Ebene und einer anderen Nichtsingleton-Ebene der jeweils anderen H-Klasse. Letztere ist keine starke Ebene. In beiden H-Klassen zusammen beträgt der Restüberschuss nach (ii) höchstens `10uq`. Da `m_F≤2(m_F−1)` für `m_F≥2`, ist die Summe der Punktzahlen aller Rest-Nichtsingletons höchstens `20uq`. Jeder der `t₃` Punkte wird mindestens einmal in dieser Summe erfasst. Also `t₃≤20uq`.

Punkte in `X*∩Y*` zählen **nicht** als strukturierte Punkte; für sie und alle übrigen Punkte genügt unverändert die Abschätzung durch `j_p`. Fables Argument verlangt keine zusätzliche Korrektur für solche Punkte.

Somit exakt die verlangte obere Schranke

`nzh ≤ Σ_p j_p − 2(2str−t₃) − t₃ = Σ_p j_p − 4str + t₃`.

In der dritten Klasse sind höchstens `q` Nichtsingletons, in den beiden H-Klassen zusammen höchstens `2+10uq` (zwei starke und die Restüberschüsse). Daher `ν≤q+2+10uq`. Da `Σ_p j_p=3k+ν`, folgt

`nzh≤3(1+2u)q+q+2+10uq−4(1−8u)q+20uq=68uq+2`.

Zusammen mit `zh≥2(1−8u)q` ergibt das Q2a: `zh−nzh≥(2−84u)q−2`.

### Fall b: jeder Schnitt

`nzh≤Σ_p binom(j_p,2)≤Σ_p j_p=Σ_(F∈𝒩(C))m_F≤2Σ_(F∈𝒩(C))(m_F−1)=6k`.

Für `k=0` sind alle Ebenen Singletons. Es gibt keine Kirsche. Auch die Verwendung in schlechten Schnitten ist deshalb ohne zusätzlichen Neutralterm korrekt.

## 4. Q3 — korrekt

Sei `g` die Anzahl guter aktiver Schnitte; `K=K_g+K_b>0`. Der Fall `d=0` ist für echte Arrays ausgeschlossen: Bei `d=0` wären alle 2-Flächen Singletons, jede Richtung hätte genau B belegte Geraden, und kein Außenpunkt könnte zwei belegte Richtungen haben. Damit wäre `Σ_p t(p)≤nB+(q^n−B)=(q²+q+1)B`, im Widerspruch zu `Σ_p t(p)=q n B=(q²+2q)B` für `q≥2`.

Für gute Schnitte gelten beide Anzahlschranken

`K_g/((1+2u)q) ≤ g ≤ K_g/((1−u)q)`.

Q1 und Q2 ergeben durch Verschieben der guten Beiträge auf die rechte Seite und durch `zh(C)≥0` in den schlechten Schnitten:

`6K_b≥(2−84u)qg−2g−Σ_(F∈𝒩)m_F`.

`Σ_(F∈𝒩)m_F≤2Jd=6K/q`. Da `2−84u>0`, wird für den **positiven** Term `qg` die untere Schranke von `g` verwendet (äquivalent zu Fables punktweiser Abschätzung `q≥k_C/(1+2u)`); für den **negativen** Term `−2g` dagegen die obere. Setze `θ=(2−84u)/(1+2u)`. Es folgt

`6K_b≥θK_g−2K_g/((1−u)q)−6(K_g+K_b)/q`,

`6(1+1/q)K_b≥[θ−(6+2/(1−u))/q]K_g≥(θ−8,03/q)K_g`,

weil `6+2/0,99=8,020202…<8,03`.

Schreibe `r=K_b/K`. Auflösen gibt zunächst

`r≥(θ−8,03/q)/(6+θ−2,03/q)`.

Der Nenner ist positiv. Im Geltungsbereich von D4 ist auch der Zähler positiv (`q>4·10^6`, `θ≥58/51`). Deshalb darf der Nenner zur Abschwächung auf `6+θ` vergrößert werden. Somit

`r≥θ/(6+θ)−8,03/[q(6+θ)]`.

`θ/(6+θ)=(1−42u)/(4−36u)`. Ferner `8,03/(6+θ)≤(803/100)/(6+58/51)<1,13`. Das ist exakt Q3. Die in Fable nur knapp dargestellte Nennerabschwächung ist zulässig; sie kostet keine weitere Konstante. Bei `u=1/100` ist der Hauptterm `29/182`.

## 5. Q4 — korrekt

### (a) Überschussgewichtete Schichtformel

Auf der endlichen Menge aktiver Schnitte definiere die Wahrscheinlichkeit `P(C)=k_C/K`. Setze `Y=ρ_C−1`, `δ_q=20/√q+300/q`, `ê=10/floor(√q)+250/q`. D3 liefert `Y≥−ê`. Mit der elementaren Schichtformel `E(Y_+)=∫_0^∞ P(Y>s) ds` und `E(Y_−)≤ê` gilt

`ρ̄−1=E(Y)≥∫_0^(0,01−δ_q) P(Y>s) ds−ê`.

Für jedes `s>0` im Integrationsintervall ist `u=s+δ_q≤0,01` und Q3 begrenzt genau `P(Y>s)=K_b(s)/K` nach unten. Ein Schnitt mit `Y=s` ist gut; ob man den Grenzpunkt einschließt, ändert das Integral nicht. Die Schwelle `s=0` braucht nicht eigens vom Stabilitätslemma abgedeckt zu sein. Nach Variablenwechsel:

`ρ̄−1≥∫_(δ_q)^0,01 κ_q(u)du−ê`.

Für die behaupteten Schwellen ist `δ_q<0,01`. Der rationale Hauptterm `f(u)=(1−42u)/(4−36u)` ist monoton fallend und `f(0)=1/4`. Somit `∫_0^δ f(u)du≤δ/4` und die integrierte Korrektur `1,13(0,01−δ)/q≤0,0113/q<0,012/q`.

Direkte Integration mit `f(u)=7/6−(11/3)/(4−36u)` ergibt

`I=∫_0^0,01 f(u)du=7/600−(11/108)ln(100/91)`.

Also `ρ̄≥1+a(q)`, `a(q)=I−δ_q/4−0,012/q−ê(q)` wie behauptet. Keine Gleichsetzung der ungewichteten und gewichteten Schnittverteilung.

### (b) Globale Bilanz und Anschlusszählung

Sei `t(p)` die Zahl der belegten Geraden durch den Punkt `p`, `L` die Gesamtzahl belegter Geraden. Für eine 2-Fläche mit freien Richtungen `i,j` ist ihr Gitter genau die Menge der Punkte, an denen beide Geraden belegt sind. Daher durch Doppelzählung der Gitterpunkte außerhalb von S:

`X=Σ_F(a_F b_F−m_F)=Σ_(p∉S) binom(t(p),2)`.

`G=Σ_(p∉S,t(p)≥1) binom(t(p)−1,2)`.

Für `t≥1` gilt `binom(t,2)−binom(t−1,2)=t−1`, bei `t=0` liefern beide Zählsummen null. Alle Arraypunkte haben `t=n`. Mit `n₀=#{p:t(p)=0}` folgt

`X−G=Σ_p(t(p)−1)−(n−1)|S|+n₀`

`=qL−q^n−(q+1)(B+d)+n₀`

`=(q−1)B−(q+1)d+qP₁+n₀`,

wo `P₁=L−nB≥0` aus Lochfreiheit folgt (jede Richtung hat mindestens B belegte Geraden, indem man eine zweite freie Achse fest wählt). Mit `Z=qJd−X` ist das genau

`(qJ+q+1)d=(q−1)B+n₀+Z+G+qP₁`.

Jede Fläche liegt in genau `q` 3-Schnitten, daher `Σ_C Z_C=qZ`. Ein Außenpunkt ist ein Dreifachanschluss in genau den 3-Schnitten, deren drei freie Achsen aus seinen `t(p)` belegten Geradenrichtungen gewählt werden. Folglich

`Σ_C T_C=Σ_(p∉S) binom(t(p),3) ≤ (n/3)G`,

weil `binom(t,3)=(t/3)binom(t−1,2)` für `t≥1` (für `t=0` beide Beiträge null). Das benutzt keine Annahme `A=S` über die aus belegten Geraden definierte Volltypmenge; auch Außenpunkte mit `t=n` sind mitgezählt. Nach Definition der Quote, einschließlich neutraler Schnitte mit `Z_C=T_C=0`,

`qKρ̄=Σ_C Z_C+(3q/n)Σ_C T_C≤qZ+qG`.

Division durch `q` und `K=qJd/3` liefert genau `Z+G≥ρ̄ qJd/3`. Also `d≥(q−1)B/[qJ(1−ρ̄/3)+q+1]` (Positivität des Nenners folgt schon aus der Ungleichung mit positiver rechter Seite vor der Division).

### (c) Schwellen und exakte Rechnung

`a(q)` ist monoton nicht fallend, auch wegen der ganzzahligen Wurzel in `ê`. Für `q≥Q` setze `a=a(Q)>0`. Normierung des Nenners durch `q³` ergibt

`d/q^(q−2) ≥ (1−1/q)/[(1+3/q+2/q²)(1/3−a/6)+(q+1)/q³]`.

Für die beiden geprüften Schwellen liegt `0<a<1`; der Nenner ist höchstens `1/3−a/6+3/q≤1/3−a/6+3/Q` (ausmultiplizieren; die zusätzlichen positiven Terme sind höchstens `1/q+2/(3q²)+1/q²+1/q³≤3/q` für `q≥2`). Der Zähler ist mindestens `1−1/Q`. Das beweist Fables verwendete konservative Formel für alle ganzzahligen `q≥Q`, nicht nur für die Schwellenwerte oder Primzahlpotenzen.

Eigene rationale Einschließung von `ln(100/91)` mit `x=9/191`: `ln(100/91)=2Σ_(j≥0) x^(2j+1)/(2j+1)`. Bei Abschneiden nach 20 Summanden ist der positive Rest höchstens `2x^41/[41(1−x²)]`. Die dadurch gewonnene untere rationale Schranke für `I` geht in die gesamte Rechnung ein. Alle Vergleichsentscheidungen sind exakt (Python `Fraction`); Dezimalzahlen in der Ausgabe sind bloße Anzeige.

| Q | a(Q), numerisch | konservativer Koeffizient, numerisch | Fables Ziel | exakte Prüfung |
|---:|---:|---:|---:|---|
| 10^8 | 0,000557699193114 | 3,000836481967047 | 3,0008 | erfüllt |
| 10^10 | 0,001910916811914 | 3,002869113533933 | 3,0028 | erfüllt |

Die jeweilige strikt positive rationale Differenz `1−1/Q−c(1/3−a_lower/6+3/Q)` ist durch den Code geprüft; numerisch etwa `1,2157·10^−5` und `2,3016·10^−5`. Diese Reserven sind nicht Rundungseffekte.

## 6. Prüfpflicht — eigener Code und Rohoutput

Der folgende Code wurde tatsächlich ausgeführt. Er berechnet die Konstanten rational, zählt an K2 und einer reproduzierbaren zufälligen lochfreien Menge sämtliche 2-Flächen, 3-Schnitte und Geradentypen, prüft die Bilanz und die lokale/globale Q1/Q2b-Zählung über zwei verschiedene Enumerationswege. Die zufällige Menge besteht aus 163 von 243 Punkten; Lochfreiheit ist nicht vorausgesetzt, sondern wird im Code für jede Orientierung geprüft. Die kleinen q testen **nicht** die Hoch-q-Stabilität oder die Schwellen direkt; deren Prüfung ist algebraisch erfolgt. Die Q1-Kontrolle hat in der Zufallsmenge tatsächlich gemischte Kirschen, nicht bloß `zh=0`.

```python
from fractions import Fraction as F
from itertools import product,combinations
from collections import defaultdict,Counter
from math import comb,isqrt
from random import Random
# log(100/91) = 2 atanh(9/191), positive geometric tail bound
x=F(9,191); M=20
lo=2*sum((x**(2*j+1)/ (2*j+1) for j in range(M)), F(0))
hi=lo+2*x**(2*M+1)/((2*M+1)*(1-x*x))
Ilo=F(7,600)-F(11,108)*hi; Ihi=F(7,600)-F(11,108)*lo
print('I enclosure',format(float(Ilo),'.15f'), 'width < 1e-53:',Ihi-Ilo<F(1,10**53))
for Q,c in [(10**8,F(30008,10000)),(10**10,F(30028,10000))]:
    root=isqrt(Q); assert root*root==Q
    delta=F(20,root)+F(300,Q); e=F(10,root)+F(250,Q)
    a=Ilo-delta/4-F(12,1000*Q)-e
    den=F(1,3)-a/6+F(3,Q); C=(1-F(1,Q))/den
    margin=1-F(1,Q)-c*den
    assert margin>0
    print('Q',Q,'delta',delta,'ehat',e,'a_lower',format(float(a),'.15f'),'c_lower',format(float(C),'.15f'),'target',str(c),'margin_lower',format(float(margin),'.15g'))
# independent exhaustive full cube / faces / 3-slices

def audit(q,S,name):
    n=q+2; B=q**q; J=comb(n,2); d=len(S)-B
    P=list(product(range(q),repeat=n)); A=list(combinations(range(n),2)); C=list(combinations(range(n),3))
    def key(p,axes):return tuple(p[i] for i in range(n) if i not in axes)
    lines=[{key(p,(i,)) for p in S} for i in range(n)]; L=sum(map(len,lines)); P1=L-n*B
    t={p:sum(key(p,(i,)) in lines[i] for i in range(n)) for p in P}
    X=Z=0; face={}; mz=mh=0; unionmass=0
    for a in A:
        m=defaultdict(list)
        for p in S:m[key(p,a)].append(p)
        assert len(m)==B
        for f,pts in m.items():
            v,w=[len({p[i] for p in pts}) for i in a]; h=len(pts)
            X+=v*w-h; Z+=q*(h-1)-(v*w-h)
            typ='Z' if h==2 else 'H' if 4*min(v,w)>=3*q else 'O' if h>1 else 'S'
            face[a,f]=typ
            if typ in ('Z','H'):unionmass+=h
    assert X==sum(comb(t[p],2) for p in P if p not in S)
    G=sum(comb(t[p]-1,2) for p in P if p not in S and t[p]>=1)
    n0=sum(v==0 for v in t.values()); lhs=(q*J+q+1)*d; rhs=(q-1)*B+n0+Z+G+q*P1
    assert lhs==rhs
    # independently enumerate 3-slices, local grid products and exterior triangles
    K=Zc=Tc=zh=nzh=0
    for a in C:
        m=defaultdict(set)
        for p in S:m[key(p,a)].add(tuple(p[i] for i in a))
        for pts in m.values():
            k=len(pts)-q; K+=k; zc=0; maps=[]
            for i in range(3):
                f=defaultdict(list)
                for p in pts:f[p[i]].append(p)
                assert len(f)==q
                js=[j for j in range(3) if j!=i]; types={}
                for v,rows in f.items():
                    aa,bb=[len({p[j] for p in rows}) for j in js]; h=len(rows)
                    zc+=q*(h-1)-(aa*bb-h)
                    types[v]='Z' if h==2 else 'H' if 4*min(aa,bb)>=3*q else 'O' if h>1 else 'S'
                maps.append(types)
            Zc+=zc
            projs=[{tuple(p[j] for j in a0) for p in pts} for a0 in combinations(range(3),2)]
            tc=sum(all(tuple(p[j] for j in a0) in v for a0,v in zip(combinations(range(3),2),projs)) for p in product(range(q),repeat=3) if p not in pts); Tc+=tc
            zhc=nzhc=0
            for p in pts:
                ty=[maps[i][p[i]] for i in range(3)]
                for i,j in combinations(range(3),2):
                    if 'S' in (ty[i],ty[j]):continue
                    if {ty[i],ty[j]}=={'Z','H'}:zhc+=1
                    else:nzhc+=1
            assert nzhc<=6*k; zh+=zhc;nzh+=nzhc
    assert K==q*J*d//3 and Zc==q*Z and Tc==sum(comb(t[p],3) for p in P if p not in S)
    rho=F(Zc, q*K)+F(3*Tc,n*K)
    assert Z+G>=rho*q*J*d/3
    assert nzh>=zh-unionmass
    # count cherries a second way via (p, shared direction)
    zz=nn=loss=0
    for p in S:
        for i in range(n):
            ty=[face[tuple(sorted((i,j))),key(p,(i,j))] for j in range(n) if j!=i]
            z,h=ty.count('Z'),ty.count('H'); D=n-1-ty.count('S')
            zz+=z*h; nn+=comb(D,2)-z*h;loss+=z+h
    assert (zz,nn,loss)==(zh,nzh,2*unionmass)
    print(name,'q',q,'N',len(S),'d',d,'X,Z,G,P1,n0',X,Z,G,P1,n0,'balance',lhs,rhs,'K,Zc,Tc',K,Zc,Tc,'rho',rho,'Z+G',Z+G,'rhs',rho*q*J*d/3,'cherries',zh,nzh,'loss',unionmass)
for q in (3,4):
    P=list(product(range(q),repeat=q+2));audit(q,{p for p in P if sum(p)%q==0},'K2')
q=3;P=list(product(range(q),repeat=q+2));rng=Random(20261208); S={p for p in P if rng.random()<.65};audit(q,S,'random seed=20261208')

```

Tatsächlicher Rohoutput:

```text
I enclosure 0.002060949313114 width < 1e-53: True
Q 100000000 delta 2003/1000000 ehat 401/400000 a_lower 0.000557699193114 c_lower 3.000836481967047 target 3751/1250 margin_lower 1.21572657829032e-05
Q 10000000000 delta 20003/100000000 ehat 4001/40000000 a_lower 0.001910916811914 c_lower 3.002869113533933 target 7507/2500 margin_lower 2.30158329627147e-05
K2 q 3 N 81 d 54 X,Z,G,P1,n0 1620 0 972 270 0 balance 1836 1836 K,Zc,Tc 540 0 1620 rho 9/5 Z+G 972 rhs 972 cherries 0 2430 loss 810
K2 q 4 N 1024 d 768 X,Z,G,P1,n0 46080 0 30720 4608 0 balance 49920 49920 K,Zc,Tc 15360 0 61440 rho 2 Z+G 30720 rhs 30720 cherries 0 61440 loss 15360
random seed=20261208 q 3 N 163 d 136 X,Z,G,P1,n0 708 3372 412 262 0 balance 4624 4624 K,Zc,Tc 1360 10116 668 rho 1179/425 Z+G 3784 rhs 18864/5 cherries 12 4878 loss 1512
```

## 7. Vergleich mit der Abnahme (erst jetzt gelesen)

Die unabhängige Prüfung stimmt im mathematischen Urteil mit `R3_TQ_DICHOTOMIE_ABNAHME_CLAUDE.md` überein. Besonders wichtig: (ii) ist tatsächlich eine Restüberschussschranke, und (iii) ist durch Entfernung aller gemeinsamen z-Werte und danach der Ebenen mit mehr als zwei Punkten gerechtfertigt. Meine Prüfung von Q2 braucht bei Punkten auf `X*∩Y*` keine besondere Abschätzung über die allgemeine Schranke `binom(j_p,2)≤j_p` hinaus.

**Abweichung im numerischen Vergleich, nicht im Beweis von Fable:** Die Abnahme nennt `3,0024` ab `10^9` und `3,0029` ab `10^10` und in ihrem Handover nochmals `3,0029`. Diese Zahlen sind auf die nächstgelegene vierte Dezimalstelle aufgerundet; die dort selbst angegebenen Werte `3,002381` und `3,002869` liegen darunter. Das ist bei einer garantierten Untergrenze keine zulässige Rundung. Auch der dort genannte Grenzwert `3,0031` ist als gerundete Anzeige, nicht als zertifizierte Untergrenze zu lesen. Für die Ablage ist Fables ursprüngliche Abrundung maßgeblich. Das beanstandete Aufrunden ist nicht Teil von Fables behauptetem Satz und zerstört weder seine Konstante noch seine Schwelle. Keine neue Konstantenoptimierung durchgeführt.

## 8. Abschluss

| Prüfpunkt | Urteil |
|---|---|
| 1 — Q1 | korrekt |
| 2 — D4 (ii) und (iii) | korrekt |
| 3 — Q2 Fall a, t₃ | korrekt |
| 4 — Q3 | korrekt |
| 5 — Q4, Integration, Bilanz, beide Zahlenwerte | korrekt |

Der Beweis gilt für echte Arrays, nicht als allgemeines Resultat für M3P. Die geprüften Eingangsaussagen sind D3/D4; keine erneute Vollprüfung der A2/B3-Beweiskette und keine Aussage über einen Gewinn bei kleinen q. Ein Durchgang abgeschlossen, keine Repo-Statusänderung.

**Konstante bestätigt: Δ(q,q+2,q) ≥ 3,0008·q^(q−2) für alle ganzzahligen q ≥ 10^8 und ≥ 3,0028·q^(q−2) für q ≥ 10^10, für echte Covering Arrays auf Grundlage von D3/D4.**
