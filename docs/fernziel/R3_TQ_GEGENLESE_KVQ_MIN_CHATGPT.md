# Gegenlese Weg 2: Sternersetzung — Satz A und Satz B bestätigt

**Urteil:** B für Satz A und für den mathematischen Gehalt von Satz B (mit einer bereits in §6 angedeuteten Randfallkorrektur bei q=4). Alle sechs tragenden Stellen aus Fable §8 bestätigt. Alle numerischen Prüfwerte aus §6 exakt reproduziert. KV-Q ist auch für inklusionsminimale Arrays im billigen Fenster falsch; KV-H bleibt offen. Zwei reparierbare Präzisierungen betreffen die Flächenzahl bei q=4 und die Verlustidentität in §7. Kein neuer Angriff auf KV-H.

## 0. Lesestand

Repository `Justus42/covering-arrays-theory`, Zweig `claude/kv-wege`, fixierter Commit [`901d2e73e577b9a34e2b43c35c66abfeb0df2a59`](https://github.com/Justus42/covering-arrays-theory/commit/901d2e73e577b9a34e2b43c35c66abfeb0df2a59).

Gelesen:
- [Auftrag](https://github.com/Justus42/covering-arrays-theory/blob/901d2e73e577b9a34e2b43c35c66abfeb0df2a59/docs/fernziel/AUFTRAG_CHATGPT_GEGENLESE_KVQ_MIN.md) vollständig (Blob `9bd85484a875f6df7aee88f9041846991a8b2102`).
- [Fable-Bericht](https://github.com/Justus42/covering-arrays-theory/blob/901d2e73e577b9a34e2b43c35c66abfeb0df2a59/docs/fernziel/claude/R3_TQ_KVQ_MIN_FABLE.md) vollständig (Blob `78b1c9f24a3dcb7c0ccb4751e870013e3de679ba`).
- [Synthese §10](https://github.com/Justus42/covering-arrays-theory/blob/901d2e73e577b9a34e2b43c35c66abfeb0df2a59/docs/fernziel/R3_TQ_SYNTHESE_2026-12-11_CLAUDE.md) (Blob `a5eeebf7fe4f93af42993e959ac1e25fd9183ebe`).

Kein Repo-Eingriff. Notation wie bei Fable: n=q+1, b=q^(q−1), J=binom(n,2), h Zahl der Punkte außerhalb aller Radius-1-Bälle, Q=Σ_F(m_F−1)², p_d ungeordnete Paare im Abstand d. M(x) bezeichnet hier die Ballvielfachheit (zur Unterscheidung von der Zeilenzahl N).

## 1. Teilfrage 1: unabhängiger Code

Die Konstruktion erfolgt mit den Spalten (1,t) und (0,1), j=0, k=1, ∞=q. Für q=4 wird F₂[a]/(a²+a+1) mit Bitdarstellung benutzt, nicht Z/4Z. Die Prüfgleichungen werden durch zwei unabhängige Spalten aufgelöst und danach erneut überprüft. Der Code kontrolliert für den ursprünglichen Hamming-Code jede 2-Fläche auf genau einen Punkt. Danach werden der Schnitt entfernt und die q Nachbarn jedes entfernten Punktes eingesetzt.

Die Flächensummen werden direkt im ganzen Würfel ermittelt; ein Punkt gilt als privat, wenn mindestens eine seiner Flächen Besetzung eins hat. Ballvielfachheiten werden separat durch Summen über Koordinatengeraden bestimmt. p₁ und p₂ werden unabhängig von Q und den Flächensummen durch direktes Abfragen sämtlicher Hamming-Nachbarn der gewählten Wörter berechnet (alle nichtnulligen Feldinkremente; Division durch 2 wegen geordneter Zählung). Alle Rechnungen sind ganzzahlig; keine Solver-Toleranz, keine Zufallsstichproben. Die Orientierungshistogramme und die nichtnegative Ballverlustsumme werden zusätzlich geprüft.

| q | 4 | 5 | 7 |
|---|---:|---:|---:|
| b | 64 | 625 | 117649 |
| ρ | 1 | 5 | 343 |
| N | 67 | 645 | 119707 |
| s | 3 | 20 | 2058 |
| h | 3 | 20 | 2058 |
| Q | 30 | 330 | 98784 |
| p₁ | 0 | 0 | 0 |
| p₂ | 30 | 315 | 78204 |
| max m_F | 2 | 3 | 5 |
| Anzahl max m_F | 30 | 15 | 3430 |
| Anzahl m_F=2 | 30 | 270 | 43904 |
| E | 51 | 520 | 102900 |
| Q−q(q−1)s/2−h | 9 | 110 | 53508 |
| 2-flächenlochfrei | ja | ja | ja |
| alle Punkte privat | ja | ja | ja |

**Exakter Vergleich mit Fable §6:** sämtliche angegebenen Werte stimmen. Die dort nicht bezifferte Zahl maximal besetzter Flächen bei q=4 ist 30. Das ist keine neue Einschränkung: Fable erläutert dort ausdrücklich, dass bei q=4 beide Flächentypen zusammenfallen. E=h+q²s stimmt in allen drei Fällen. Die Orientierungshistogramme sind ebenfalls konsistent mit §3.2.

## 2. Teilfrage 2: sechs tragende Beweisstellen in der Reihenfolge von §8

### 1 — B: Schlüsselrechnung und Privatheit (Satz A)

Seien c∈C⁰, t endlich, F=c+span(e_t,e_∞). Ein Ersatzpunkt y=c′+e_t′ in F hat y_∞=c′_∞=0=c_∞, denn c′∈R⊆C⁰. Außerhalb t stimmt y also mit c überein. Somit d(c′,c)≤d(c′,y)+d(y,c)≤2. Aus d_min(C)=3 folgt c′=c. Damit y=c+e_t′∈F nur für t′=t (t′ ist endlich). Die ursprüngliche Fläche enthält genau einen C-Punkt c. Folglich bleibt in F genau c, falls c nicht entfernt wurde, andernfalls genau c+e_t. Das liefert die privaten Flächen für alle Ersatzpunkte und alle nicht entfernten Punkte von C⁰. Für c∈C mit c_∞≠0 ist jede Fläche mit zwei endlichen freien Richtungen privat, weil alle Ersatzpunkte ∞-Koordinate null haben. Die Größe ist korrekt, da die ursprünglichen Radius-1-Bälle disjunkt sind und die q Ersatzpunkte eines Zentrums verschieden sind. Die Überdeckung ist korrekt, weil jede 2-Fläche mindestens eine endliche freie Richtung hat. Satz A bis auf die Lochzahl damit vollständig bestätigt.

### 2 — B: Lochzahl (Satz A)

Jeder Punkt außerhalb der Bälle entfernter Zentren bleibt überdeckt. Im Ball von c∈R sind das Zentrum und sämtliche Punkte c+a e_t mit t endlich vom Ersatzpunkt c+e_t überdeckt. Sei dagegen x=c+u e_∞ mit u≠0. Der einzige ursprüngliche Codepunkt im Abstand ≤1 ist c, der entfernt wurde. Jeder Ersatzpunkt y hat y_∞=0. Wäre d(x,y)≤1, müssten x und y außerhalb ∞ übereinstimmen, also y=c. Das ist unmöglich, weil Ersatzpunkte nicht im Code liegen. Daher genau q−1 Löcher je entferntem Zentrum, disjunkt zwischen Zentren. h=(q−1)|R|=s. Keine Linearität für diesen Schluss nötig, nur der perfekte Code und die verwendeten Alphabetverschiebungen.

### 3 — B: Flächenformel und Koeffizienten (§3.1)

Sei c der eindeutige ursprüngliche Codepunkt einer Fläche F mit freien Richtungen f,g. Ein Ersatzpunkt c′+e_t trifft F genau dann, wenn c′−c+e_t in span(e_f,e_g) liegt. Für t∈{f,g} endlich gilt c′−c∈span(e_f,e_g), daher c′=c. Für t außerhalb {f,g} ist c′−c=α_t e_f+β_t e_g−e_t, wobei α_t v_f+β_t v_g=v_t. Je zwei verschiedene Spalten sind unabhängig, daher gibt es genau eine Lösung. Für f,g endlich ergibt die erste Gleichung α+β=1 und die zweite fα+gβ=t, also α=(g−t)/(g−f), β=(t−f)/(g−f). Für g=∞, f endlich: α=1 und β=t−f. Beide Koeffizienten sind von null verschieden und t↦β_t ist injektiv auf der betrachteten Menge. Dies gilt auch in Charakteristik 2. Verschiedene Ersetzungspunkte werden nicht doppelt gezählt (Satz A). Damit stimmt die Formel für m_F exakt.

### 4 — B: schwere Flächen in W (§3.2 erste Zeile)

Fixiere B={j,k,∞}, L=F_q\{j,k}, W={x:x_B=0}. Weil nach Fixierung der drei Koordinaten mindestens zwei unabhängige freie Spalten verbleiben, ist σ auf W surjektiv und jeder Syndromfaser hat Größe ρ=q^(q−4). Für t∈L ist R₀+e_t genau die volle Faser σ=v_t in W. Die ursprüngliche Nullfaser ist entfernt, die Ersatzpunkte der Richtungen j,k liegen nicht in W. Eine 2-Fläche in W mit Orientierung {f,g}⊆L trifft jede der q−2 verbliebenen Syndromfasern genau einmal. Für jede Orientierung gibt es genau ρ solcher Flächen, da sie durch ihre eindeutigen ursprünglichen Codepunkte in R₀ bijektiv parametrisiert werden. Daher binom(q−2,2)ρ Flächen dieses Typs mit m_F=q−2. Das ist für q=4 auch ein Typ mit m_F=2; es ist dann nicht die Gesamtzahl aller Flächen der Besetzung q−2 (siehe §3 dieses Berichts). Die tragende Aussage über die Flächen in W ist uneingeschränkt korrekt.

### 5 — B: Typ {f,j} (§3.2)

Für f∈L ist β_t=(t−f)/(j−f). Die affine Abbildung auf F_q ist bijektiv. Die Werte für t=f,j,k sind 0,1,β_k, und diese drei Werte sind verschieden. Auf L\{f} bleiben daher genau q−3 Werte außerhalb dieser drei. Bei t∈L\{f} ist die einzige möglicherweise nichtnullige feste Koordinate von w_t die j-Koordinate β_t. Also lautet die Bedingung für c+w_t∈R₀ genau π(c)=(-β_t,0,0). Der Fall t=k hat π(c)=(-β_k,1,0) und ist disjunkt zu diesen sowie zu π(c)=0. Bei π(c)=0 sind genau die beiden Ersetzungen in den freien Richtungen vorhanden. Für alle anderen Muster mit Treffer verbleibt der alte Codepunkt plus ein Ersatzpunkt. Jedes Muster hat ρ Urbilder. Damit exakt (q−1)ρ Flächen der Besetzung 2 und sonst Singletons für diese Orientierung. Gilt unverändert in F₄.

### 6 — B: Paarzählung (§3.3), einschließlich der 12 geordneten Fälle

Setze d=c′−c für zwei Ersatzpunkte c+e_i, c′+e_j mit verschiedenen entfernten Zentren. d ist ein nichtnulliges Codewort mit Träger in L, daher Gewicht ≥3. Der Abstand der Ersatzpunkte ist wt(d+e_j−e_i).

- Abstand 1 verlangt Gewicht 3 und zwei verschiedene endliche Richtungen i,j im Träger mit d_i=1 und d_j=−1. Die dritte Koordinate hätte dann wegen der ersten Prüfgleichung (alle Trägerspalten endlich) den Wert null. Widerspruch. Bei i=j oder nur einer möglichen Auslöschung kann Gewicht 1 nicht entstehen. Gemischte Paare können Abstand 1 nur bei identischem Zentrum haben, das gerade entfernt ist. Alte Codepunkte haben Abstand ≥3. Somit p₁=0.
- Gleiches Zentrum: binom(q,2) ungeordnete Abstand-2-Paare pro Zentrum.
- Verschiedene Zentren, Gewicht 3: für einen festen Dreierträger S⊆L müssen i,j verschiedene Elemente von S sein. Genau eine der beiden Koordinaten muss ausgelöscht werden. Es gibt 3·2 Richtungswahlen und 2 Wahlen der ausgelöschten Koordinate. Für einen festen Dreierträger ist der Codewort-Raum eindimensional, mit allen drei Koeffizienten von null verschieden bei jedem nichtnulligen Codewort. Die vorgeschriebene Auslöschung bestimmt daher eindeutig d. Die zweite Auslöschung ist unmöglich (Argument für Abstand 1). Also genau 12 geordnete Fälle je S und je erstem Zentrum c.
- Verschiedene Zentren, Gewicht 4: beide Richtungen müssen verschieden und im Träger liegen; beide müssen ausgelöscht werden. Es gibt 4·3=12 geordnete Richtungswahlen. Die beiden übrigen Koeffizienten sind durch die zwei Prüfgleichungen eindeutig und von null verschieden: die zu repräsentierende Differenz v_j−v_i ist ein nichtnulliger vertikaler Vektor, kein Vielfaches einer endlichen Spalte. Beide verbleibenden Trägerrichtungen sind endlich. Also genau 12 geordnete Fälle. Größere Gewichte können durch zwei Änderungen nicht auf 2 sinken. Bei i oder j außerhalb des Trägers kann ebenfalls nicht der erforderliche Gewichtsverlust eintreten. Da R₀ linear ist und d in R₀ liegt, gehört c′=c+d zu R₀. Division durch 2 ergibt 6ρ[binom(q−2,3)+binom(q−2,4)]=6ρ binom(q−1,4) ungeordnete Paare verschiedener Zentren.
- Gemischte Paare: für c∈R₀ und Ersatzrichtung i muss d=c″−c Gewicht 3 und d_i=1 haben. Jeder der binom(q,2) übrigen Zweierträger bestimmt genau ein solches Codewort, weil seine beiden Spalten unabhängig sind; beide Koeffizienten sind nichtnullig, weil v_i zu keiner dieser Spalten parallel ist. Über q Richtungen sind es q binom(q,2) pro Zentrum, einschließlich der unerlaubten c″∈R₀. Letztere sind genau die mit i∈L und beiden übrigen Richtungen in L\{i}; also (q−2)binom(q−3,2) pro Zentrum. Die Subtraktion stimmt. Gemischte Paare werden bereits ungeordnet gezählt, da genau eine Seite Ersatzpunkt ist.

Damit exakt Fables Formel für p₂. Jede Abstand-2-Paarung erscheint in genau einer 2-Fläche und Abstand-1-Paarungen in n−1=q Flächen; daher Q+Js=2p₂+2q p₁=2p₂. Die unabhängige Paarzählung bestätigt die Flächenrechnung für alle q≥4, nicht nur für die drei geprüften Werte.

## 3. Satz B als Ganzes, Randfälle und weitere Präzisierungen

**Flächentabelle:** Die Typen {f,g}⊆L, {f,∞}, {f,j}/{f,k}, {j,k}, {j,∞}/{k,∞} sind vollständig. Für {f,g}⊆L kann t=j bzw. k nur in den Mustern (1,0,0) bzw. (0,1,0) einen zusätzlichen Treffer erzeugen. Für {f,∞} liefert t∈L\{f} die Muster (0,0,f−t); t=j,k liefert die beiden gesonderten Muster. Für {j,k} liefert jedes t∈L das eindeutige Muster (−α_t,−β_t,0), verschieden von Null und untereinander verschieden. Für {j,∞} sind die Muster (−1,0,j−t) für t∈L und (−1,1,j−k) für t=k verschieden, und der Nullfall hat nur einen Ersatzpunkt. Symmetrische Typen analog durch Vertauschung j,k. Pro Orientierung ist die Summe der Überschüsse s=(q−1)ρ. Somit neben den binom(q−2,2)ρ Flächen des schweren Typs genau ρ[(q−2)(q−3)+3(q−1)²] weitere Flächen mit Besetzung zwei. Q ist folglich die angegebene Summe, einschließlich des Sonderfalls q=4; der Polynom-Ausdruck und der Grenzwert 1/2 stimmen.

**F (repariert), nur Wortlaut von Satz B bei q=4:** Die beiden Aussagen über die *Gesamtzahl* der Flächen mit m_F=q−2 bzw. m_F=2 sind für q=4 wörtlich falsch, weil sich die beiden Besetzungswerte dort decken. Richtig ist die disjunkte Klassifizierung nach Flächentyp: ρ binom(q−2,2) schwere Flächen mit m_F=q−2, zusätzlich ρ[(q−2)(q−3)+3(q−1)²] Flächen mit m_F=2. Für q=4 sind das 1+29=30 Flächen mit m_F=2, für q≥5 sind die Besetzungen verschieden. Fable §6 enthält diese Klarstellung bereits sinngemäß. Keine Änderung an Q, p₂ oder dem asymptotischen Satz.

**F (repariert), Verlustidentität in Fable §7:** Dort steht die Summe Σ_x (M(x)−1)(M(x)−2)/2 ohne Einschränkung. Bei M=0 ist der Summand 1, während die Verlustsumme dort null beitragen muss. Korrekt ist

`Q − q(q−1)s/2 − h = Σ_{x:M(x)≥1} (M(x)−1)(M(x)−2)/2`.

Äquivalent ist Σ_x (M(x)−1)_+(M(x)−2)_+/2. Begründung: Ballüberschneidungen sind q bei Abstand 1, 2 bei Abstand 2 und 0 sonst; daher Σ_x binom(M(x),2)=q p₁+2p₂. Die Flächenidentität ist Q+Js=2q p₁+2p₂; hier p₁=0. Also ist die linke Seite gleich Σ_x binom(M(x),2)−E. Diese Differenz liefert genau die korrigierte Summe. Die Korrektur betrifft die Darstellung des Verlustes, nicht die berechneten Prüfwerte und nicht dessen asymptotische Ordnung. Der Code prüft die korrigierte Identität direkt auf allen drei Würfeln. (Die uneingeschränkte Summe wäre jeweils um h zu groß.)

**Korollar §4:** bestätigt. Für 0<C₀<1, asymptotisch q≥5, erzeugt Fixieren einer weiteren Koordinate g∈L genau |G|q^(q−5) entfernte Zentren. Jede der betrachteten Flächen mit x_g∈G und zwei freien Richtungen in L\{g} trifft alle q−3 verschobenen Syndromklassen (die Verschiebungsrichtungen ändern g nicht). Die Zahl solcher Flächen ist binom(q−3,2)|G|q^(q−5). Damit ergibt die angegebene untere Schranke nach Division durch qb den Grenzunterwert C₀/2. Für C₀≥1 und q groß genug für |K|=floor(C₀) gilt der gleiche Schnittfaser-Mechanismus auf den disjunkten k-Schichten. Daraus folgt der Grenzunterwert floor(C₀)/2. Satz A liefert jeweils Minimalität und h=s, und die Fenstergrenzen stimmen. Diese sind asymptotische Aussagen für festes C₀, nicht für jedes kleine q.

**Kostenargument §5:** bestätigt. Für q→∞ trägt der schwere Typ den Anteil (q−2)(q−3)²/[(q−1)q(q+1)] = 1−8/q+O(q^−2) von Js. Die außerhalb liegende Überschusssumme ist ρ(8q²−22q+18)/2. Das geforderte Budget Σ_{F schwer}m_F²/q ist asymptotisch q³ρ/2, also gegenüber der tatsächlichen Außenkostensumme um Faktor q/8 größer. Das widerlegt eine solche global addierbare Kostenschranke mit konstanter positiver Untergrenze.

## 4. Abnahme und Abschluss

| Tragende Stelle | Urteil |
|---|---|
| 1 Schlüsselrechnung/Privatheit | B |
| 2 Löcher | B |
| 3 Flächenformel | B |
| 4 schwere Flächen in W | B |
| 5 Typ {f,j} | B |
| 6 Paarzählung | B |

Empfehlung für Synthese Nr. 52–54: **B**, mit den beiden oben angegebenen redaktionellen Korrekturen. Kein unreparierbarer Fehler, keine Lücke an den tragenden Stellen; damit kein vorzeitiger Abbruch erforderlich. Die Sternersetzung schließt Weg 2: für jedes feste C₀>0 ist Q=o(qb) selbst unter Inklusionsminimalität und hier zusätzlich p₁=0 falsch. Für C₀=1 gilt Q/(qb)→1/2, zugleich h/(qb)=(q−1)/q⁴→0. Das widerlegt nicht KV-H und nicht Lemma Z. Insbesondere widerlegt es die Strategie einer direkten oberen Schranke Q=o(qb), nicht logisch jede denkbare Verwendung zweiter Momente in einer späteren kombinierten Argumentation. Kein neuer Beweisversuch. Schluss nach den zwei verlangten Teilfragen.

## 5. Vollständiger ausgeführter Code

Aufruf: `python /mnt/data/kvq_min_check.py > /mnt/data/kvq_min_raw.txt 2>&1` (Exitcode 0). NumPy für exakte ganzzahlige Arrayoperationen. Die Wahl der unabhängigen direkten Hamming-Nachbarzählung, der Darstellung von F₄ und der zusätzlichen Verlustprüfung erfolgte durch ChatGPT. Keine externe Bibliothek außer NumPy und der Python-Standardbibliothek; kein externer Neuheitscheck, nicht Teil des Auftrags.

```python
import numpy as np
from itertools import combinations
from collections import Counter


def tables(q):
    if q == 4:  # polynomial basis GF(2)[a]/(a^2+a+1)
        def mul(x, y):
            z = 0
            while y:
                if y & 1:
                    z ^= x
                y >>= 1
                x <<= 1
                if x & 4:
                    x ^= 7
            return z
        A = np.array([[x ^ y for y in range(q)] for x in range(q)])
        M = np.array([[mul(x,y) for y in range(q)] for x in range(q)])
    else:
        A = np.array([[(x+y)%q for y in range(q)] for x in range(q)])
        M = np.array([[(x*y)%q for y in range(q)] for x in range(q)])
    neg = np.array([np.where(A[x] == 0)[0][0] for x in range(q)])
    return A,M,neg

expected = {4:(67,3,3,30,0,30,2,30,30,51,9),
            5:(645,20,20,330,0,315,3,15,270,520,110),
            7:(119707,2058,2058,98784,0,78204,5,3430,43904,102900,53508)}

for q in (4,5,7):
    n=q+1; b=q**(q-1); J=n*(n-1)//2
    A,M,neg=tables(q)
    u=np.indices((q,)*(q-1),dtype=np.int16).reshape(q-1,-1)
    C=np.zeros((n,b),dtype=np.int16); C[:q-1]=u
    sm=np.zeros(b,dtype=np.int16)
    for t in range(q-1): sm=A[sm,C[t]]
    C[q-1]=neg[sm]
    sm=np.zeros(b,dtype=np.int16)
    for t in range(q): sm=A[sm,M[t,C[t]]]
    C[q]=neg[sm]
    # Independently check both equations on constructed code.
    a=np.zeros(b,dtype=np.int16); z=C[q].copy()
    for t in range(q):
        a=A[a,C[t]]; z=A[z,M[t,C[t]]]
    assert not a.any() and not z.any()
    shape=(q,)*n; arr=np.zeros(shape,dtype=np.uint8)
    arr[tuple(C)]=1; assert int(arr.sum())==b
    for f,g in combinations(range(n),2):
        assert np.all(arr.sum(axis=(f,g))==1)
    remove=(C[0]==0)&(C[1]==0)&(C[q]==0)
    R=C[:,remove]; rho=R.shape[1]; assert rho==q**(q-4)
    arr[tuple(R)]=0
    for t in range(q):
        S=R.copy(); S[t]=A[S[t],1]
        assert not arr[tuple(S)].any(); arr[tuple(S)]=1
    N=int(arr.sum()); s=N-b
    # Direct face sums, including orientation-specific histograms.
    hist=Counter(); private=np.zeros(shape,dtype=bool); orient={}
    for f,g in combinations(range(n),2):
        face=arr.sum(axis=(f,g),keepdims=True)
        hh=Counter({i:int((face==i).sum()) for i in np.unique(face)})
        assert 0 not in hh and sum(hh.values())==b
        assert sum((i-1)*k for i,k in hh.items())==s
        hist.update(hh); private|=face==1
        typ='LL' if {f,g}.isdisjoint({0,1,q}) else ('Linf' if g==q and f not in (0,1) else ('Lj' if len({f,g}&{0,1})==1 and g!=q else 'BB'))
        orient.setdefault(typ,[]).append(dict(sorted(hh.items())))
    assert np.all(private[arr==1])
    Q=sum((i-1)**2*k for i,k in hist.items()); mx=max(hist)
    # Direct radius-one multiplicity, independent of face sums.
    ball=arr.astype(np.int16)
    for t in range(n): ball+=arr.sum(axis=t,keepdims=True).astype(np.int16)-arr
    h=int((ball==0).sum()); E=int(np.maximum(ball-1,0).sum())
    assert E==h+q*q*s
    # Direct distance-one and distance-two neighbor tests, no face identity used.
    words=np.array(np.nonzero(arr),dtype=np.int32)
    stride=q**np.arange(n-1,-1,-1,dtype=np.int64)
    ids=stride@words; flat=arr.ravel()
    shifts=[[(A[words[t],a]-words[t])*stride[t] for a in range(1,q)] for t in range(n)]
    p1ord=sum(int(flat[ids+d].sum()) for group in shifts for d in group)
    p2ord=sum(int(flat[ids+d+e].sum()) for f,g in combinations(range(n),2) for d in shifts[f] for e in shifts[g])
    assert p1ord%2==p2ord%2==0
    p1,p2=p1ord//2,p2ord//2
    assert 2*p2+2*(n-1)*p1==Q+J*s
    loss=Q-q*(q-1)*s//2-h
    loss_direct=int(((np.maximum(ball-1,0).astype(np.int64)*np.maximum(ball-2,0))//2).sum())
    assert loss==loss_direct
    got=(N,s,h,Q,p1,p2,mx,hist[mx],hist[2],E,loss)
    assert got==expected[q], (q,got,expected[q])
    print('q=',q,'b=',b,'rho=',rho,'N,s,h,Q,p1,p2,max,count_max,count_2,E,loss=',got)
    print('  all private:',bool(np.all(private[arr==1])),'face histogram:',dict(sorted(hist.items())))
    for typ,hs in orient.items():
        assert all(x==hs[0] for x in hs)
        print('  orientation',typ,'count',len(hs),'histogram',hs[0])
    print('  E identity:',E==h+q*q*s,'loss direct:',loss_direct,'table: PASS',flush=True)
print('PASS')
```

## 6. Unveränderte Rohausgabe (stdout + stderr)

```text
q= 4 b= 64 rho= 1 N,s,h,Q,p1,p2,max,count_max,count_2,E,loss= (67, 3, 3, np.uint64(30), 0, 30, np.uint64(2), 30, 30, 51, np.uint64(9))
  all private: True face histogram: {np.uint64(1): 610, np.uint64(2): 30}
  orientation BB count 3 histogram {np.uint64(1): 61, np.uint64(2): 3}
  orientation Lj count 4 histogram {np.uint64(1): 61, np.uint64(2): 3}
  orientation LL count 1 histogram {np.uint64(1): 61, np.uint64(2): 3}
  orientation Linf count 2 histogram {np.uint64(1): 61, np.uint64(2): 3}
  E identity: True loss direct: 9 table: PASS
q= 5 b= 625 rho= 5 N,s,h,Q,p1,p2,max,count_max,count_2,E,loss= (645, 20, 20, np.uint64(330), 0, 315, np.uint64(3), 15, 270, 520, np.uint64(110))
  all private: True face histogram: {np.uint64(1): 9090, np.uint64(2): 270, np.uint64(3): 15}
  orientation BB count 3 histogram {np.uint64(1): 605, np.uint64(2): 20}
  orientation Lj count 6 histogram {np.uint64(1): 605, np.uint64(2): 20}
  orientation LL count 3 histogram {np.uint64(1): 610, np.uint64(2): 10, np.uint64(3): 5}
  orientation Linf count 3 histogram {np.uint64(1): 605, np.uint64(2): 20}
  E identity: True loss direct: 110 table: PASS
q= 7 b= 117649 rho= 343 N,s,h,Q,p1,p2,max,count_max,count_2,E,loss= (119707, 2058, 2058, np.uint64(98784), 0, 78204, np.uint64(5), 3430, 43904, 102900, np.uint64(53508))
  all private: True face histogram: {np.uint64(1): 3246838, np.uint64(2): 43904, np.uint64(5): 3430}
  orientation BB count 3 histogram {np.uint64(1): 115591, np.uint64(2): 2058}
  orientation Lj count 10 histogram {np.uint64(1): 115591, np.uint64(2): 2058}
  orientation LL count 10 histogram {np.uint64(1): 116620, np.uint64(2): 686, np.uint64(5): 343}
  orientation Linf count 5 histogram {np.uint64(1): 115591, np.uint64(2): 2058}
  E identity: True loss direct: 53508 table: PASS
PASS
```
