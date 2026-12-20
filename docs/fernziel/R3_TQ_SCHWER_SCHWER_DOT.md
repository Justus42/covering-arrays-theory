Außerhalb der Stufen, ungeprüft, kein Status.

# Lemma Z: Schwer–schwer-Schnitte über die beiden Anker

OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Nur gelesen; kein Lean. Lesestand: `1c9caaa490979ea8169b5f6fbe7f2ed6926692e5`.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| Das unbedingte Schnittbudget \(W=O_C(B)\) bleibt offen. Kein Gegenarray. | offen | Fensterarrays, Ankerpaar aus Nr. 302 |
| Ein Schnitt zweier schwerer Flächen lässt sich mit \(b^2\) Einheiten aus **zwei gemischten Ankerprojektionen** verrechnen. Nur ein bestimmter Anteil der möglichen Paarungen kommt an einem tatsächlich belegten Schnittpunkt an. Dieser Anteil lässt sich ohne Auswahl schwerer Flächen messen. | bewiesen | volle Stärke \(q\), Geradeneinfachheit |
| Bei \(O_C(B)\) normierter Nahpaarmasse der alten Doppelbelegungen liefert ein mittlerer Ankertrefferanteil \(O_C(q^{-2})\) das gesuchte Budget. \(O_C(q^{-1})\) gibt \(W=O_C(Bq)\), \(o_C(q^{-1})\) schließt Nabenreichtum bei jeder festen linearen Schwelle \(t=aq\) aus. | bewiesen, bedingt | Fenster und jeweils genannte Zusatzannahme |
| Ein gleichmäßiger \(O_C(q)\)-Überschuss in alten 4-Koordinaten-Schnitten **je Ankerlabel** reicht schon für \(W=O_C(Bq)\), ohne Annahme an Ankertreffer. Für angrenzende Richtungen reichen entsprechend 3-Koordinaten-Schnitte für \(O_C(B)\). | bewiesen, bedingt | lokale Überschusskappen; keine Gleichverteilung der Schichten vorausgesetzt |
| Beide Zählwege auf vollständigen geradeneinfachen Kleinarrays geprüft; darunter ein Test mit getrennten alten Richtungen. | gerechnet | \(q=3,4\), frei gewählte Testschwellen, kein Fenstertest |

Setze \(C_S=d/Q\le C\), \(B=q^q\), \(Q=q^{q-2}\), \(b=\lfloor(q-4)/C_S\rfloor\). Es genügt, \(q\) so groß zu nehmen, dass \(b\ge1\); nach Nr. 302 ist \(C_S>0\). Eine schwere alte Fläche mit fester Ankerbelegung enthält \(m_F\ge b+1\) Zeilen, also mindestens \(b\) Überschuss. Schreibe \(W=\sum_{y\in S}\binom{k(y)}2\), wo \(k(y)\) die Anzahl schwerer alter Flächen durch \(y\) ist.

## 1. Was die Kopplung der beiden Anker tatsächlich liefert

Zu einem alten Wort \(x\in[q]^q\) sei \(A(x)=\{(u,v):(x,u,v)\in S\}\) und \(w(x)=|A(x)|-1\). Die Projektion auf alle alten Spalten liefert \(w(x)\ge0\), \(\sum_x w(x)=d\). **Geradeneinfachheit** besagt, dass \(A(x)\) ein Matching zwischen den beiden Symbolmengen ist: Zwei Labels mit gleichem erstem oder gleichem zweitem Wert würden nur in einer Spalte abweichen. Insbesondere \(w(x)\le q-1\).

Für eine alte \(i\)-Gerade \(L\) und einen festgehaltenen ersten Ankerwert \(u\) sei
\[
 b_i^u(L)=\#\{(x,u,v)\in S:x\in L\}-1.
\]
Diese Zahl ist nichtnegativ: Streiche \(i\) und den zweiten Anker. Analog sei \(\tilde b_i^v(L)\) die Zahl für den zweiten Anker. Für \(w(L)=\sum_{x\in L}w(x)\) gilt exakt
\[
 \sum_u b_i^u(L)=\sum_v\tilde b_i^v(L)=w(L).
\]
Wenn \(w(L)>0\), setze \(\rho_i^u(L)=b_i^u(L)/w(L)\) und \(\tilde\rho_i^v(L)=\tilde b_i^v(L)/w(L)\); sonst setze die Gewichte null. Damit verteilt jede Ankerprojektion dieselbe alte Doppelbelegungsmasse auf Ankerwerte, aber im Allgemeinen verschieden.

Sei \(P_e(x)\) die alte Ebene durch \(x\) mit freier Richtung \(e=\{i,j\}\). Die zugehörige Fläche mit festem \((u,v)\) habe \(m_e(x,u,v)\) Zeilen. Zerlege \(P_e(x)\) in \(i\)-Geraden, wobei \(i\) **irgendeine** der beiden freien Spalten sein darf. Da auch die Projektion unter Beibehaltung beider Anker voll ist, gilt
\[
 \sum_{z\in P_e(x)}w(z)\rho_i^u(L_i(z))
 =\sum_{v'}(m_e(x,u,v')-1)
 \ \ge\ m_e(x,u,v)-1. \tag{1}
\]
Die analoge Gleichung gilt mit \(\tilde\rho^v\). Der Ausdruck links benutzt nur die alte und die jeweilige gemischte Ankerprojektion, noch nicht die Liste schwerer Flächen.

Ordne die alten Richtungen fest, etwa lexikographisch, und wähle in jeder Richtung ihre kleinere Spalte. Für \(e<f\) wähle so \(i\in e,\ j\in f\). Sind beide Flächen durch \((x,u,v)\) schwer, liefert das Produkt der beiden Summen aus (1), **erste** Fläche mit erstem Anker, **zweite** mit zweitem Anker, mindestens \(b^2\). Bei einem möglichen Quellenpaar \(z\in P_e(x), z'\in P_f(x)\) ergibt sich nach Summation über die Labels am Schnittpunkt der Trefferfaktor
\[
 \theta(x;e,f;z,z')
 =\sum_{(u,v)\in A(x)} \rho_i^u(L_i(z))\,\tilde\rho_j^v(L_j(z'))
 \ \le\ \min\{\|\rho_i(L_i(z))\|_\infty,\|\tilde\rho_j(L_j(z'))\|_\infty\}
 \ \le 1. \tag{2}
\]
Hier wird die Matching-Eigenschaft **genau am Schnittpunkt** benutzt. Das Argument zählt auch mehrfach belegte alte Wörter richtig: Für ein festes volles Ankerlabel schneiden sich belegte Flächen in höchstens einer Zeile, weil sie sich geometrisch höchstens auf einer Geraden schneiden.

Definiere \(T_r\) als Summe von \(w(z)w(z')\theta(x;e,f;z,z')\) über alle solchen geometrisch möglichen \(x,e<f,z,z'\) mit altem Hammingabstand \(r=d_H(z,z')\), ohne jede Schwerheitsauswahl. Dann
\[
 b^2 W\le\sum_{r=0}^4 T_r. \tag{3}
\]
Der Preis pro Schnitt ist also quadratisch in der Schwere. Die Frage ist, wie viele Quellenpaare dieselben Ankerwerte am tatsächlichen Schnittpunkt treffen.

## 2. Exakter Abstandszähler und die beiden Schwellen

Setze \(D_r=\sum_{d_H(z,z')=r}w(z)w(z')\) (**geordnet**, mit Diagonale bei \(r=0\)); Binomialkoeffizienten außerhalb ihres Bereichs seien null. Für ein festes Quellenpaar in Abstand \(r\) ist die Anzahl geometrisch möglicher \((x,e<f)\) exakt
\[
 L_r=3q\binom{q-r}{3-r}+3\binom{q-r}{4-r}.
\]
**Angrenzend:** Die Vereinigung der Richtungen hat drei Spalten und muss den Unterschiedsträger enthalten. Es gibt drei Richtungswechsel auf dieser Menge. Der Schnittpunkt ist auf allen alten Koordinaten außer der gemeinsamen freien Spalte bestimmt; dort gibt es \(q\) Werte. **Getrennt:** Die Vereinigung hat vier Spalten, drei Paarpartitionen sind möglich. Auf jeder Seite schreibt die jeweils andere Quelle den Schnittpunkt eindeutig vor. Das gilt auch für \(r=0\); die Ankerprüfung findet erst in (2) statt.

Schreibe \(P=\sum_r L_rD_r\), \(\eta=\sum_rT_r/P\) bei \(P>0\) (sonst \(\eta=0\)), und \(D_*=\sum_{r=0}^4 q^{-r}D_r\). Dann \(P\le6q^4D_*\), und es folgt
\[
 W\le \frac{P}{b^2}\eta=O_C(q^2 D_*\eta). \tag{4}
\]
Die Abstände 0 und 1 sind für **diese Normierung** bereits kontrolliert:
\[
 D_0\le(q-1)d,\qquad
 D_1\le q(q-1)^2d,\qquad D_0+D_1/q=O_C(B).
\]
Die erste Schranke benutzt die maximale Multiplizität, die zweite die \(q(q-1)\) Nachbarn jedes alten Wortes. Für \(D_2/q^2+D_3/q^3+D_4/q^4\) habe ich aus voller Stärke keine \(O_C(B)\)-Schranke. Die Normierung verlangt nicht, dass die Doppelbelegungen wie unabhängige Zufallspunkte verteilt sind.

**Konkrete Folgerungen.** Bei \(D_*=O_C(B)\) genügt \(\eta=O_C(q^{-2})\) für das Ziel aus Nr. 303. \(\eta=o_C(q^{-1})\) liefert \(W=o_C(qB)\) und damit für jedes feste \(a>0\) \(t\)-Nabenarmut bei \(t=aq\): Im nabenreichen Fall wäre \(W>\lfloor t\rfloor I_h/4\) und \(I_h\ge(1-4/q)B/2\) aus Nr. 302. Bei lediglich \(\eta=O_C(q^{-1})\) folgt Nabenarmut für ein hinreichend großes konstantes Vielfaches von \(q\), nicht notwendig im zulässigen Bereich von Satz 3. Umgekehrt muss ein bei \(t=aq\) nabenreiches Array mit \(D_*=O_C(B)\) im Transport einen Anteil \(\eta=\Omega_{C,a}(q^{-1})\) aufweisen. Konstanten hängen auch von der Konstante in der Annahme an \(D_*\) ab. Die schwächere, abstandsweise Variante \(\sum_r T_r=O_C(Bq^2)\) reicht ebenfalls; schlechte Trefferanteile bei wenig Masse sind unschädlich.

Im Fall (eta=o_C(q^{-1})) gilt sogar (|H_{aq}|le W/inom{lfloor aq
floor+1}{2}=o_C(B/q)) für jedes feste (a>0). Damit darf man nach Nr. 303 (P0) alle diese Zeilen löschen und behält noch ein Matching der Größe ((1/2-o(1))qQ). Das ist eine bedingte Verbesserungsstelle gegenüber dem dort unbedingten Abziehen erst bei (t/q	oinfty).

Der Test ist nicht noch einmal \(W\) in anderer Schreibweise: \(D_r\) hängt nur von den **alten Doppelbelegungen** ab, und \(T_r\) prüft deren mit gemischten Projektionen gemarkte Paarungen an **allen** möglichen Schnittpunkten, auch wenn keine der beiden beteiligten Flächen schwer ist. Zum Beispiel liefern Ankerverteilungen mit beiden Maximalgewichten \(O(1/q)\) und im Quellenpaarmittel \(O(1)\) Ankerlabels am möglichen Schnittpunkt den nötigen Trefferanteil \(O(q^{-2})\) unmittelbar aus (2). Das ist eine hinreichende Annahme, keine Behauptung über Fensterarrays. Insbesondere kann eine gemischte Gerade mit nur einer Zusatzzeile ihr ganzes Gewicht einem einzigen Ankerwert geben.

## 3. Ein unabhängiger lokaler Satz und die Abbruchstelle

Fixiere drei oder vier alte freie Spalten \(J\), alle übrigen alten Werte und ein volles Ankerlabel \(\lambda\). Der Schnitt hat \(q^{|J|-2}+E\) Zeilen; weil jede Folierung in alten Flächen aus genau \(q^{|J|-2}\) belegten Fasern besteht, ist \(E\ge0\) und für **jede** solche Folierung die Summe ihrer Flächenüberschüsse. Für zwei konkrete Richtungen \(e,f\) mit Vereinigung \(J\) ist daher die Zahl ihrer schweren Flächen in dem Schnitt jeweils höchstens \(E/b\). Ein Paar kann höchstens einen belegten Schnitt liefern. Gibt es nach Voraussetzung in jedem solchen Schnitt \(E\le Kb\), kostet das Paar höchstens \(KE/b\) Schnittpunkte. Für jedes \(J\) summiert sich \(E\) über feste Werte und Labels exakt zu \(d\); es gibt jeweils drei Richtungspaare mit Vereinigung \(J\). Folglich
\[
 W_{\text{angrenzend}}\le \frac{3K}{b}\binom q3 d=O_{C,K}(B),\qquad
 W_{\text{getrennt}}\le \frac{3K}{b}\binom q4 d=O_{C,K}(Bq)
\]
unter der jeweiligen Kappe. Für beide Typen kann man ohne Kappe die tatsächlichen Produkte der beiden Anzahlen schwerer Flächen summieren. **Nur** die 4-Schnitt-Kappe impliziert die 3-Schnitt-Kappe: Ein 4-Schnitt zerfällt in \(q\) parallele 3-Schnitte und ihre Überschüsse summieren sich.

**Genaue offene Stelle.** Die Ankerprojektionen liefern die beiden getrennten Transporte und deren gemeinsame Gesamtmasse auf jeder alten Geraden. Sie liefern in dieser Rechnung **keine** obere Schranke der nötigen Größenordnung dafür, wie oft sich zwei solche Transporte am *passenden Paar* von Ankerwerten treffen. Insbesondere ist für getrennte Richtungen der Mittelpunkt eine Rekombination aus vier freien alten Spalten. Die zwei gemischten Projektionen bestimmen ihre jeweiligen Randzählungen, aber der Treffertest (2) fragt zugleich nach dem ganzen alten Wort und beiden Ankerwerten. Ihn durch ein Produkt unbedingter Ankerhäufigkeiten zu ersetzen wäre eine zusätzliche Mischungsannahme. Auch die 4-Schnitt-Kappe ist nicht aus \(d\le CQ\) hergeleitet. Damit ist weder \(W=O_C(B)\) im Allgemeinen bewiesen, noch \(\omega(B)\) in einem echten Fensterarray belegt. (St) wurde nicht untersucht.

**Quellen.** [Nr. 302 §§2–4](https://github.com/Justus42/covering-arrays-theory/blob/1c9caaa490979ea8169b5f6fbe7f2ed6926692e5/docs/fernziel/claude/R3_TQ_NABEN_DICHOTOMIE_FABLE.md); [Gegenlese K2/K3](https://github.com/Justus42/covering-arrays-theory/blob/1c9caaa490979ea8169b5f6fbe7f2ed6926692e5/docs/fernziel/R3_TQ_GEGENLESE_302_GEMINI.md); [Nr. 303 §§2–3](https://github.com/Justus42/covering-arrays-theory/blob/1c9caaa490979ea8169b5f6fbe7f2ed6926692e5/docs/fernziel/R3_TQ_NABENARMUT_DOT.md); [Nachträge 106–108](https://github.com/Justus42/covering-arrays-theory/blob/1c9caaa490979ea8169b5f6fbe7f2ed6926692e5/docs/fernziel/R3_TQ_ABNAHME_2_CLAUDE.md). Aus Nr. 302/303 übernommen: \(I_h\)-Untergrenze und Übersetzung der Nabenbedingung in \(W\). Die Transportformel, der Abstandszähler und die Schnittkappen sind hier hergeleitet.

## Anhang: kleiner Python-Prüfer

Python 3, Standardbibliothek. Erzeugt echte Kleinarrays mit einem per Backtracking gefundenen lateinischen Quadrat und anschließender Löschung entbehrlicher Zeilen. Die Arrays sind **nur Prüfdaten**: Überschüsse und Testschwellen liegen nicht im asymptotischen Fensterargument. Der Prüfer testet alle \(q\)-Projektionen, Geradeneinfachheit, die alten und gemischten Linienbudgets, die beiden lokalen Schnittobergrenzen, (3) und die exakten geometrischen Vielfachheiten bei \(q=4\).

| \(q\) | Zeilen | \(d\) | Test-\(b\) | \(W_{\rm angr.}\) | \(W_{\rm getrennt}\) |
|---:|---:|---:|---:|---:|---:|
| 3 | 47 | 20 | 2 | 8 | 0 |
| 4 | 522 | 266 | 2 | 1289 | 372 |



```python
from collections import Counter
from itertools import combinations, product
from fractions import Fraction as F
from random import Random
from math import comb

def choose(n,k): return comb(n,k) if 0<=k<=n else 0
def geo(q,r):
    return 3*q*choose(q-r,3-r)+3*choose(q-r,4-r)

def subsets(q, k): return list(combinations(range(q), k))
def rest(x, J): return tuple(v for i,v in enumerate(x) if i not in J)
def check(q, S, b):
    old = range(q)
    P = subsets(q, 2)
    B = q**q
    mult = Counter(row[:q] for row in S)
    assert len(S) == len(set(S)) and len(mult) == B
    assert all(len({rest(r,J) for r in S}) == B
               for J in combinations(range(q+2),2))
    assert all(len({rest(r,(i,)) for r in S}) == len(S)
               for i in range(q+2))
    excess = {x:m-1 for x,m in mult.items() if m>1}
    d = sum(excess.values())
    lines = [{i:Counter((rest(x,(i,)), row[q+a])
                       for row in S for x in [row[:q]]) for i in old}
             for a in range(2)]
    planes = {J:Counter((rest(row[:q],J),row[q],row[q+1])
                         for row in S) for J in P}
    masses = {i:Counter() for i in old}
    for x,w in excess.items():
        for i in old: masses[i][rest(x,(i,))] += w
    for a in range(2):
        for i in old:
            for L in product(range(q),repeat=q-1):
                assert min(lines[a][i][L,u] for u in range(q))>=1
                assert sum(lines[a][i][L,u]-1 for u in range(q)) == masses[i][L]
    src = {J:{} for J in P}
    for J in P:
        for x,w in excess.items(): src[J].setdefault(rest(x,J),[]).append((x,w))
    def rho(a,i,z,u):
        L=rest(z,(i,))
        return F(lines[a][i][L,u]-1,masses[i][L])
    def distance(x,z): return sum(a!=b for a,b in zip(x,z))
    T=[F(0)]*5; W=[0,0]; mixed = F(0)
    # Anchor-row form of the exact transport. Geometric bound tested separately.
    for row in S:
        x,u,v=row[:q],row[q],row[q+1]
        H={J for J in P if planes[J][rest(x,J),u,v]-1>=b}
        for J,K in combinations(P,2):
            idx=int(not set(J)&set(K))
            W[idx]+=int(J in H and K in H)
            z0=src[J].get(rest(x,J),[])
            z1=src[K].get(rest(x,K),[])
            U=[(z,w*rho(0,J[0],z,u)) for z,w in z0]
            V=[(z,w*rho(1,K[0],z,v)) for z,w in z1]
            A=sum(w for _,w in U); C=sum(w for _,w in V)
            if J in H and K in H: assert A>=b and C>=b
            U=[(z,w) for z,w in U if w]
            V=[(z,w) for z,w in V if w]
            for z,w in U:
                for zz,ww in V: T[distance(z,zz)]+=w*ww
            mixed+=A*C
    assert sum(T)==mixed>=b*b*sum(W)
    D=[0]*5
    for z,w in excess.items():
        for zz,ww in excess.items():
            r=distance(z,zz)
            if r<=4: D[r]+=w*ww
    assert all(0<=a<=geo(q,r)*D[r] for r,a in enumerate(T))
    # Independent pair-of-orientations budget from 3- and 4-cubes.
    limits=[0,0]
    for J,K in combinations(P,2):
        U=tuple(sorted(set(J)|set(K)))
        idx=len(U)-3
        L=Counter()
        R=Counter()
        for P0,H0 in ((J,L),(K,R)):
            for (p,u,v),val in planes[P0].items():
                if val-1>=b:
                    other=[i for i in old if i not in P0]
                    key=(tuple(a for i,a in zip(other,p) if i not in U),u,v)
                    H0[key]+=1
        limits[idx]+=sum(n*R[t] for t,n in L.items())
    assert all(a<=c for a,c in zip(W,limits))
    print(q,len(S),d,b,W,limits, str(mixed/b**2))
    if b==2:
        print("D_r",D,"T_r",[str(x) for x in T])
    return W

def toy(q):
    # Generate a Latin square by exact backtracking with randomized order.
    # This is only test data for the identities, not an asymptotic construction.
    rnd=Random(302+q)
    square=[[None]*q for _ in range(q)]
    def fill(t):
        if t==q*q: return True
        i,j=divmod(t,q)
        opts=list(range(q));rnd.shuffle(opts)
        for a in opts:
            if a in square[i] or any(square[k][j]==a for k in range(i)): continue
            square[i][j]=a
            if fill(t+1): return True
            square[i][j]=None
        return False
    assert fill(0)
    S=[]
    for x in product(range(q),repeat=q+1):
        a=x[0]
        for z in x[1:]: a=square[a][z]
        S.append(x+(a,))
    masks=list(combinations(range(q+2),2))
    cnt=[Counter(rest(r,J) for r in S) for J in masks]
    rnd.shuffle(S)
    keep=[]
    for r in S:
        keys=[rest(r,J) for J in masks]
        if all(c[z]>1 for c,z in zip(cnt,keys)):
            for c,z in zip(cnt,keys): c[z]-=1
        else: keep.append(r)
    return keep

def geometric_check(q=4):
    # Exact multiplicities, using symbol symmetry: test one ordered pair
    # (z,z') per distance. The enumeration counts all possible centers.
    for r in range(q+1):
        z=(0,)*q; zz=(1,)*r+(0,)*(q-r)
        n=sum(rest(z,J)==rest(x,J) and rest(zz,K)==rest(x,K)
              for J,K in combinations(subsets(q,2),2)
              for x in product(range(q),repeat=q))
        assert n==geo(q,r)
        print("Geometrie",q,r,n)

if __name__=="__main__":
    print("q,N,d,b,W[angrenzend,getrennt],lokale Obergrenzen,Transport/b²")
    for q in (3,4):
        S=toy(q)
        for b in (1,2): check(q,S,b)
    geometric_check()
```
