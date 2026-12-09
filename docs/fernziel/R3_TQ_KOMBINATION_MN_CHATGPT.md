# Auftrag O — Satz Q mit M und N: Konstante 3,01 erreicht

**Status: Beweis auf Grundlage der abgenommenen Bausteine M und N, zur unabhängigen Gegenlese; keine Repo-Statusänderung.**

Für echte Covering Arrays auf der Diagonale folgt

$$\boxed{\Delta(q,q+2,q)\ge 3.01\,q^{q-2}\quad(q\ge48559).}$$

Mit dem exakten Q4-Nenner liefert die Kombination ab $10^5$ sogar $3.010405015599$; der asymptotische untere Grenzkoeffizient beträgt mindestens $3.010787639079$. Die Zahlen sind rational zertifiziert und nach unten gerundet. Die Schwelle 48559 ist minimal **für die hier verlangte M4/M5-Formel mit den uniformen Parametern**, nicht notwendig minimal für Satz Q oder für CAN selbst.

## 0. Lesebasis

**Status: dokumentierte Lesung.** Repo `Justus42/covering-arrays-theory`, Zweig `main`, fixierter Commit [`0717bcec8e23a93c2a7bf1e2d89efd729d75eff5`](https://github.com/Justus42/covering-arrays-theory/commit/0717bcec8e23a93c2a7bf1e2d89efd729d75eff5), 09.12.2026.

Unter `docs/fernziel/`: `AUFTRAG_R3_TQ_KOMBINATION_MN.md` (vollständig), `R3_TQ_FALL_B_CHATGPT.md` (M1–M6), `R3_TQ_STABILITAET_D4_CHATGPT.md` (N2, N3, §2, N4c, N5, N6 und Beweiskontext), `claude/R3_TQ_DICHOTOMIE_FABLE.md` (Q1–Q4), `R3_TQ_STABILITAET_CHATGPT.md` (Definitionen und Muster), `R3_TQ_M_N_ABNAHME_CLAUDE.md` und `ideen/ABNAHME_M_N_AUSGABE.txt`. Der fremde Vorschaucode wurde nicht benutzt; die Vorschauwerte dienen nur als Vergleich. Alle Quellen über den fixierten Commit gelesen. M und N werden gemäß Auftrag als abgenommen eingesetzt, nicht neu bewiesen; kein Vorgriff auf Auftrag P. Keine Literaturrecherche und keine Repo-Änderung.

## 1. Teilfrage 1 — Zusammensetzen

**Status: Beweis auf Grundlage von Q1/Q4, M2 und D3′/D4′/N4c.**

Sei $S\subseteq[q]^{q+2}$ echt, d. h. jede achsenparallele 2-Fläche ist getroffen. Setze $B=q^q$, $d=|S|-B$, $J=\binom{q+2}{2}$, $K=\sum_C k_C=qJd/3$ mit $k_C=|C|-q$. In einem 3-Schnitt bezeichnen $m_F,a_F,b_F$ die Größe und die beiden Projektionsgrößen einer Ebene. Es gelten

$$X_C=\sum_F(a_Fb_F-m_F),\quad Z_C=3qk_C-X_C,\qquad \rho_C=\frac{Z_C}{qk_C}+\frac{3T_C}{(q+2)k_C}$$

für aktive Schnitte; $T_C$ zählt Außenpunkte, deren drei Koordinatengeraden den Schnitt treffen. Neutrale Schnitte haben $X_C=Z_C=T_C=zh=nzh=0$. Keine Division durch $k_C=0$. $K>0$ folgt aus Q4s positiver rechter Seite, da bei $d=0$ die globale Bilanz unmöglich wäre (alle Zusatzkonten nichtnegativ). Die Typen Z ($m_F=2$) und H ($\min(a_F,b_F)\ge3q/4$) sind disjunkt.

### O1. Q1 und Fall b mit Rest

Q1 liefert

$$\sum_C(zh-nzh)\le \sum_{F\in Z\cup H}m_F\le2Jd=6K/q.$$

Die zweite Ungleichung benutzt $m_F\le2(m_F-1)$ für Nichtsingletons und die Überschusssumme $d$ je Orientierung. Für jeden Schnitt gilt M2:

$$nzh(C)\le4k_C+R_C,\qquad R_C=\frac{[Z_C-(q-4)k_C]_+}{q-1}.$$

Fixiere eine ganzzahlige Schwelle $Q\ge4592$ und ein beliebiges $q\ge Q$. Wir unterscheiden die tatsächlichen lokalen Fehler und ihre uniformen Majoranten. Setze

$$\delta=16/Q,\quad e=12/Q,\quad U=1/27,\quad \alpha=Q/(Q-1),\quad H=4/(Q-1)+(6+2/(1-U))/Q.$$

Für $0<s\le U-\delta$ sei ein aktiver Schnitt gut, falls $\rho_C\le1+s$, andernfalls schlecht. Schreibe $b(s)=K_b/K$, $K_g=K-K_b$ und $N_g$ für die Anzahl aktiver guter Schnitte. Mit $\bar\rho=K^{-1}\sum_Ck_C\rho_C$ setze

$$y_C=\rho_C-1+e,\qquad y=\bar\rho-1+e.$$

D3′ gilt ab 4592 und gibt $y_C\ge e-12/q\ge0$ für **jeden aktiven Schnitt**, nicht nur gute. Weil $T_C\ge0$ ist $Z_C\le qk_C\rho_C$. Folglich

$$R_C\le\frac q{q-1}k_C[\rho_C-1+4/q]_+\le\alpha k_Cy_C+\frac{4k_C}{Q-1}.$$

Die zweite Ungleichung folgt aus $[y_C-e+4/q]_+\le y_C+4/q$, einschließlich des negativen Klammerfalls. Summieren über schlechte Schnitte und Erweitern der nichtnegativen $k_Cy_C$-Summe auf alle aktiven Schnitte ergibt exakt M4a:

$$\boxed{\sum_{\rm schlecht}R_C\le\alpha Ky+4K_b/(Q-1).}\tag{O1}$$

Insbesondere bleibt die Restkontrolle unverändert mit $e=12/q$ am tatsächlichen Alphabet bzw. $e=12/Q$ für die uniforme Schwelle. Kein Rückgriff auf den alten Wurzelfehler.

### O2. N4c und der neue H-Term

Für gute Schnitte ist die tatsächliche Toleranz $u_q=s+16/q\le u=s+\delta\le U$. D4′ ist damit anwendbar, auch am rechten Rand. N4c liefert mit

$$\theta(u)=\tfrac{27}2-\tfrac{81}2u-\frac{23}{2(1-u)}$$

die Ungleichung $zh-nzh\ge\theta(u)k_C-2$. Denn $\theta'(u)=-81/2-23/[2(1-u)^2]<0$. Ebenso liefert D4′ $k_C\ge(1-u)q$. Insbesondere ist $\theta(U)=3/52>0$ und $N_g\le K_g/((1-u)q)$. Die neue Normierung ist bereits nach $k_C$ erfolgt; der alte zusätzliche Faktor $1/(1+2u)$ aus M4 darf **nicht** noch einmal eingesetzt werden.

Für schlechte Schnitte ist $zh-nzh\ge-4k_C-R_C$. Q1 und O1 ergeben daher

$$\begin{aligned}
4K_b+\sum_b R_C &\ge\theta(u)K_g-2N_g-6K/q,\\
4b+\alpha y+4b/(Q-1)&\ge\theta(u)(1-b)-2(1-b)/((1-u)q)-6/q.
\end{aligned}$$

Umstellen und $0\le b\le1$, $u\le U$, $q\ge Q$ benutzen:

$$\boxed{(4+\theta(u))b(s)\ge\theta(u)-\alpha y-H.}\tag{O2}$$

Jeder Term von $H$ ist damit einzeln nachgewiesen:

| Term | Herkunft |
|---|---|
| $4/(Q-1)$ | der endliche Restterm aus O1, mit $b\le1$ |
| $6/Q$ | Q1s Flächeninzidenzbudget $6K/q$ |
| $2/((1-U)Q)$ | der additive Verlust 2 je aktivem gutem Schnitt, bezahlt über $N_g$ |

Die Änderung von $U=1/100$ auf $1/27$ betrifft nur den dritten Term; er ist nun $27/(13Q)$. Somit $H=4/(Q-1)+(105/13)/Q$. Der Faktor vor $k_C$ ist direkt $\theta_N$. Es fehlt kein weiterer Fehlerterm.

### O3. M5 und Integrationsgrenzen

Für die überschussgewichtete Verteilung gilt $b(s)=K^{-1}\sum_C k_C\mathbf1_{\rho_C-1>s}$. Für jeden aktiven Schnitt ist

$$\int_0^{U-\delta}\mathbf1_{\rho_C-1>s}\,ds\le \max(0,\rho_C-1)\le y_C.$$

Der letzte Schritt benutzt wieder D3′. Folglich $y\ge\int_0^{U-\delta}b(s)\,ds$. Der untere Rand $s=0$ ist unerheblich als Einzelpunkt, sodass D4′ nur mit strikt positiver Toleranz gebraucht wird. $16/Q<U$ gilt für alle betrachteten Schwellen. Die Substitution $u=s+\delta$ gibt exakt $[\delta,U]$, und für alle $q\ge Q$ bleibt die tatsächliche Toleranz höchstens $U$.

Weil $4+\theta>0$, ergibt Integration von O2

$$y\ge I-(\alpha y+H)A,\quad I=\int_\delta^U\frac{\theta(u)}{4+\theta(u)}du,\quad A=\int_\delta^U\frac{du}{4+\theta(u)}.$$

Daraus folgt ohne zusätzliche Annahme

$$\boxed{\bar\rho\ge1+a(Q),\qquad a(Q)=\frac{I-HA}{1+\alpha A}-e.}\tag{O3}$$

**Keine Doppelbuchung:** O1 ersetzt den schlechten $Z_C$-Rest durch eine obere Schranke in derselben tatsächlichen Variablen $y$, die die Mittelwertbilanz benutzt. O2 ist eine gekoppelte notwendige Ungleichung, keine unabhängige restfreie Mindestquote. Die Integration löst die Abhängigkeit durch den Faktor $1+\alpha A$ auf. In Q4 wird anschließend genau einmal der eine untere Wert für $\bar\rho$ eingesetzt. Es gibt keinen zweiten positiven Beitrag aus $R_C$, $Z_C$ oder $T_C$ und keine Änderung der Identitäten von Q4. Dass dieselbe globale Ungleichung O1 für jede Schwelle gilt, rechtfertigt Integration der Ungleichungen, nicht die Interpretation als mehrfache Auszahlung eines Defizitkontos.

### O4. Abschluss mit Q4

Die unveränderte Bilanz lautet

$$(qJ+q+1)d=(q-1)B+n_0+Z+G+qP_1,\qquad Z+G\ge K\bar\rho,$$

wobei $Z$ das globale Defizitkonto ist, $\sum_C Z_C=qZ$, $\sum_C T_C\le(q+2)G/3$, und $n_0,P_1\ge0$. Aus O3 folgt

$$[qJ(2/3-a(Q)/3)+q+1]d\ge(q-1)B.$$

Es ist $a(Q)\le U/3<2$ (aus $I\le U/3$, $H,A,e\ge0$). Damit ist der Nenner positiv. Division und Normierung auf $q^{q-2}$ ergeben

$$\frac{d}{q^{q-2}}\ge\frac{1-1/q}{(1/3-a(Q)/6)(1+3/q+2/q^2)+(q+1)/q^3}.$$

Mit festem $a(Q)$ ist diese rechte Seite monoton wachsend in $q$, weil der Zähler wächst und der positive Nenner fällt. Also gilt für alle $q\ge Q$ die exakte uniforme Konstante

$$\boxed{c_{\rm ex}(Q)=\frac{1-1/Q}{(1/3-a(Q)/6)(1+3/Q+2/Q^2)+(Q+1)/Q^3}.}\tag{O4a}$$

Der grobe Q4-Nenner ergibt

$$\boxed{c_{\rm grob}(Q)=\frac{1-1/Q}{1/3-a(Q)/6+3/Q}.}\tag{O4b}$$

Zur Kontrolle der Vergröberung: für $Q\ge4592$ ist $a(Q)>0$ (siehe Monotonie und Zertifikat unten), somit $1/3-a/6\le1/3$. Die Differenz zum konstanten Anteil im exakten Nenner ist dann höchstens $1/Q+(5/3)/Q^2+1/Q^3<3/Q$. Das Argument gilt für alle echten Arrays; durch Entfernen von Wiederholungen in einem Covering Array kann man auf Mengen reduzieren. Kein Satz für bloße M3P-Konten. Teilfrage 1 geschlossen.

## 2. Teilfrage 2 — rationale Zertifizierung und Schwellen

**Status: Beweis.** Der eigene Code unten verwendet weder Simpson noch Fließkommaentscheidungen. Die Integrale werden über eine rationale Potenzreihe eingeschlossen.

Es gilt

$$g(u)=\frac1{4+\theta(u)}=\frac{2(1-u)}{12-116u+81u^2},\qquad I=U-\delta-4A.$$

Setze $r=29/3$, $t=27/4$. Die Taylor-Koeffizienten von $g$ sind $p_0=1/6$, $p_1=(r-1)/6$ und $p_j=rp_{j-1}-tp_{j-2}$. Es gilt induktiv $p_j\ge8p_{j-1}>0$: am Anfang $r-1\ge8$, anschließend $r-t/8\ge8$. Außerdem $p_j\le r^j/6$. Wegen $rU<1$ konvergiert die Reihe absolut und gleichmäßig auf $[0,U]$ und stellt dort die rationale Funktion dar (Multiplikation mit dem Nenner). Für $L=U-\delta$, $N=40$ gilt daher exakt

$$A_-:=\sum_{j=0}^{N-1}\frac{p_j}{j+1}(U^{j+1}-\delta^{j+1})\le A\le A_-+\frac{L(rU)^N}{6(1-rU)}=:A_+.$$

In der Formel $a=(L-(4+H)A)/(1+\alpha A)-e$ ist die Ableitung nach $A$ gleich $-[(4+H)+\alpha L]/(1+\alpha A)^2<0$. Deshalb liefert $A_+$ die untere und $A_-$ die obere Einschließung von $a$. Die beiden Q4-Formeln sind in $a$ steigend, solange ihre Nenner positiv sind. Das ist bei beiden Endpunkten geprüft; auch unmittelbar $a\le L\le U<2$.

**Uniformität und Minimalität der Schwellen.** Zusätzlich zur bereits gezeigten Uniformität in $q$ benötigen wir die Monotonie der *Schwellenformel* in $Q$. Schreibe $y_*(Q)=a(Q)+e$ als eindeutige Lösung von

$$Y=F_Q(Y):=\int_{16/Q}^U\frac{\theta(u)-H(Q)-\alpha(Q)Y}{4+\theta(u)}du.$$

$F_Q$ ist fallend in $Y$. Da $\theta(U)>H(4592)$, gilt $0<y_*\le I\le U/3$. Für alle $Q\ge4592$ gilt sogar

$$H(Q)+\alpha(Q)U/3\le H(4592)+\alpha(4592)U/3<2/105<3/52=\theta(U).$$

Die strikte rationale Prüfung steht im Code. Bei wachsendem $Q$ sinken $H$ und $\alpha$, und das Integrationsintervall wird links erweitert. Für $Y=y_*(Q)$ bleibt der Integrand positiv und wächst auf dem alten Intervall. Somit wächst die Lösung $y_*$, und wegen des fallenden $e$ wächst auch $a(Q)$. Ab $Q=4592$ ist $a>0$ zertifiziert. Beide Q4-Konstanten wachsen streng mit $Q$ (positive Nenner, wachsender Zähler, fallende Nennerfaktoren). Damit genügt der exakte Vergleich an benachbarten ganzen Schwellen; es ist keine numerische Annahme über Monotonie nötig.

### Zertifizierte Werte

Die Tabelle nennt jeweils die nach unten abgeschnittene Untergrenze und in Klammern die nach oben gerundete obere Grenze **der Formel**, nicht von CAN. Für $Q=\infty$ werden $\delta=e=H=0$, $\alpha=1$ eingesetzt; dies ist der Grenzwert der bewiesenen unteren Schranken, keine Behauptung über einen exakten CAN-Grenzwert.

| $Q$ | grober Q4-Nenner | exakter Q4-Nenner |
|---:|---:|---:|
| 4592 | 2.998598830167 (2.998598830168) | 3.002523653161 (3.002523653162) |
| $10^4$ | 3.005165141393 (3.005165141394) | 3.006974919795 (3.006974919796) |
| $10^5$ | 3.010223458629 (3.010223458630) | 3.010405015599 (3.010405015600) |
| $10^6$ | 3.010731201773 (3.010731201774) | 3.010749363290 (3.010749363291) |
| $\infty$ | 3.010787639079 (3.010787639080) | 3.010787639079 (3.010787639080) |

| Kriterium | kleinste ganze Schwelle, grob | kleinste ganze Schwelle, exakt |
|---|---:|---:|
| $c>3$ | 5194 | 4592 (unterer Gültigkeitsrand D3′/D4′) |
| $c\ge3.01$ | 71619 | **48559** |

Am exakten Übergang zur Marke 3,01 liegt der obere Einschluss bei 48558 unter 3,01 (3.009999993179438); bei 48559 liegt bereits der untere Einschluss darüber (3.010000009386762). Am groben Übergang gilt dasselbe bei 71618/71619. Für die exakte Schwelle über 3 wird nichts unterhalb 4592 behauptet. Die eigene Rechnung bestätigt die Vorschau, schließt aber zusätzlich alle vier Schwellen und die verlangten Nenner rational ein. Teilfrage 2 geschlossen.

## 3. Teilfrage 3 — zusätzliches Minimum mit Faktor 6

**Status: Beweis für die vorliegende M4/M5-Absorption; keine neue lokale Beweisarbeit.** Nein, bei direkter Einsetzung des zusätzlichen Faktors 6 in dieselbe aggregierte Rechnung beträgt der Gewinn exakt **0**.

Das Minimum liefert nach der Summation sowohl die M4-Ungleichung als auch die Faktor-6-Ungleichung

$$6b\ge\theta(u)(1-b)-2(1-b)/((1-u)q)-6/q.$$

Insbesondere genügt für letztere schon $b\ge\theta/(6+\theta)$. Bei der Lösung $Y=y_*(Q)$ ist die M4-Untergrenze

$$b_M(u)=\frac{\theta(u)-\alpha Y-H}{4+\theta(u)}.$$

Sie ist auf dem gesamten Intervall mindestens $\theta(u)/(6+\theta(u))$: nach Umstellen genügt $\alpha Y+H\le2\theta/(6+\theta)$. Die rechte Seite ist mindestens $2\theta(U)/(6+\theta(U))=2/105$, während links $\alpha(4592)U/3+H(4592)<2/105$ gilt (rationaler Codecheck; ungefähr 0.01497855 gegen 0.01904762). Somit schneidet die zusätzliche aggregierte Faktor-6-Bedingung an der bisherigen Lösung keinen Wert ab; das Maximum der beiden integrierten unteren Quotenschranken bleibt genau $b_M$ (dessen Integral gleich $y_*$ ist). Die direkte Minimum-Ergänzung nach derselben Restabsorption verändert die Formel also nicht. Keine Aussage über eine neuartige Nutzung von Korrelationen der lokalen Restkonten oder über eine anders optimierte Absorption; das wäre neue Beweisarbeit und liegt außerhalb der Nebenfrage.

## 4. Prüfpflicht — eigener Code und Rohausgabe

**Status: ausgeführte exakte Teilprüfungen, keine Ersetzung des allgemeinen Beweises durch Tests.** Die Punktmengen $S_2$, $S_3(q)$ und $C_*$ werden direkt konstruiert. Zusatzmengen sind zufällige lochfreie Mengen (Basis aus zwei Permutationen, ergänzt um verschiedene Punkte) und zufällig gestörte $S_2/S_3$. Seed 9130717. Die lokalen Ebenengrößen, Projektionen und Kirschen werden aus den Punktmengen bestimmt. $T_C$ wird unabhängig durch die Dreieckszahl im Projektionsgraphen minus Punktzahl gezählt: je vorhandener $xy$-Kante die Schnittmenge ihrer $z$-Nachbarschaften. Jede Dreiecksbelegung wird damit genau einmal gezählt. M2 samt Minimum gilt in allen 36 Testinstanzen; D3′, O1 und Layer-Cake werden in allen 18 großen Testinstanzen geprüft. An zwölf guten großen Schnitten (je vier bei 4592, 5003 und 10000) wird N4c an drei zulässigen Toleranzen inklusive Rand $u=U$ und die lokale Abschätzung für $2N_g$ geprüft. Insgesamt 36 gute Schnitt-/Toleranzprüfungen. $C_*$ realisiert in jedem Test exakt $nzh=6k$, $R=2k$.

Q1 und die globale Q4-Bilanz werden ergänzend an zwei kleinen tatsächlichen Covering-Mengen (Kongruenzmenge mit zufällig hinzugefügten Punkten) geprüft, einschließlich $\sum Z_C=qZ$, $\sum T_C\le(q+2)G/3$, $Z+G\ge K\bar\rho$ und Flächenbudget. Keine vollständigen Arrays bei $q\ge4592$ enumeriert; die großen Tests sind lokale echte lochfreie Schnitte und keine empirische Prüfung von O2/O3 an einem vollständigen großen Array. Globale Gültigkeit folgt aus dem symbolischen Beweis. Der Code ist vollständig eigenständig (Python-Standardbibliothek).

```python
from fractions import Fraction as F
from itertools import combinations, product
from random import Random
from collections import defaultdict
U=F(1,27)
def theta(u): return F(27,2)-F(81,2)*u-F(23,2)/(1-u)
# g=1/(4+theta), power series at zero
r=F(29,3); t=F(27,4); N=40
p=[F(1,6),(r-1)/6]
for j in range(2,N): p.append(r*p[-1]-t*p[-2])
assert r-1>=8 and r-t/8>=8 and r*U<1
assert all(0<=v<=r**j/6 for j,v in enumerate(p))
assert all(p[j]>=8*p[j-1] for j in range(1,N))
def bounds(Q):
    z=F(0) if Q is None else F(1,Q)
    delta=16*z; e=12*z; alpha=1/(1-z); H=4*z/(1-z)+(6+2/(1-U))*z
    L=U-delta; assert L>0
    al=sum(v*(U**(j+1)-delta**(j+1))/(j+1) for j,v in enumerate(p))
    ah=al+L/6*(r*U)**N/(1-r*U)
    def calc(A):
        a=(L-(4+H)*A)/(1+alpha*A)-e
        d=F(1,3)-a/6
        assert d>0
        return a,(1-z)/(d+3*z),(1-z)/(d*(1+3*z+2*z*z)+z*z+z**3)
    return calc(ah),calc(al)
def fmt(x,n=12,up=False):
    v=x*10**n; j=v.numerator//v.denominator
    if up and v!=j:j+=1
    return f'{j//10**n}.{j%10**n:0{n}d}'
for Q in [4592,10000,100000,1000000,None]:
    lo,hi=bounds(Q)
    print('Q',Q,'a,grob,exakt:',*[f'[{fmt(l)},{fmt(h,up=True)}]' for l,h in zip(lo,hi)])
for i in [1,2]:
    for target in [F(3),F(301,100)]:
        def passes(Q):
            lo,hi=bounds(Q); l,h=lo[i],hi[i]
            if target==3:
                if l>target:return True
                if h<=target:return False
            else:
                if l>=target:return True
                if h<target:return False
            raise RuntimeError(('uncertain',Q,i,target))
        l=4592; h=1000000; assert passes(h)
        while l<h:
            mid=(l+h)//2
            if passes(mid):h=mid
            else:l=mid+1
        print('threshold',i,target,l)
        for Q in sorted({max(4592,l-1),l}):
            lo,hi=bounds(Q);print(Q,fmt(lo[i],15),fmt(hi[i],15,True),passes(Q))
# optional comparison at root: y <= U/3, and H decreases
Q=4592; alpha=F(Q,Q-1); H=F(4,Q-1)+(6+2/(1-U))/Q
assert alpha*U/3+H<2*theta(U)/(6+theta(U))
print('cap check',float(alpha*U/3+H),float(2*theta(U)/(6+theta(U))))
# Local checks from actual sets, count triangles by xy edges and z adjacency.
rng=Random(9130717)
def stats(q,S):
    P=[[[] for _ in range(q)] for _ in range(3)]
    for p in S:
        for i in range(3): P[i][p[i]].append(p)
    counts=[]; X=0
    for i in range(3):
        j,h=[x for x in range(3) if x!=i]; cl=[]
        for rows in P[i]:
            m=len(rows); assert m>=1
            a=len({p[j] for p in rows}); b=len({p[h] for p in rows})
            X+=a*b-m; cl.append((m,a,b))
        counts.append(cl)
    xz=defaultdict(set); yz=defaultdict(set); xy=set()
    for x,y,z in S: xz[x].add(z); yz[y].add(z); xy.add((x,y))
    T=sum(len(xz[x]&yz[y]) for x,y in xy)-len(S)
    assert T>=0
    k=len(S)-q; Z=3*q*k-X; zh=nzh=0
    for p in S:
        types=[]
        for i,v in enumerate(p):
            m,a,b=counts[i][v]
            if m>1:types.append('Z' if m==2 else 'H' if 4*min(a,b)>=3*q else 'O')
        for a,b in combinations(types,2):
            if {a,b}=={'Z','H'}:zh+=1
            else:nzh+=1
    R=max(F(0),F(Z-(q-4)*k,q-1)); assert nzh<=min(6*k,4*k+R)
    if not k:return k,zh,nzh,Z,T,R,None,0
    rho=F(Z,q*k)+F(3*T,(q+2)*k); good=0
    if q>=4592:
        e=F(12,q); y=rho-1+e; assert y>=0
        assert R<=F(q,q-1)*k*y+F(4*k,q-1)
        d=F(16,q); smax=U-d
        if rho<=1+smax:
            smin=max(F(1,q*q),rho-1); assert smin<=smax
            for s in [smin,(smin+smax)/2,smax]:
                u=s+d; assert (1-u)*q<=k<=q/(1-u)
                assert zh-nzh>=theta(u)*k-2
                # local contribution to lower bound of signed cherry difference
                assert zh-nzh>=theta(u)*k-2*k/((1-u)*q)
                good+=1
        # Local layer-cake inequality.
        assert min(smax,max(F(0),rho-1))<=y
    return k,zh,nzh,Z,T,R,rho,good
for q in [3,4,8,4592,5003,10000]:
    S2={(0,b,b) for b in range(1,q)}|{(a,0,(a+1)%q) for a in range(1,q)}
    S3={(0,b,b) for b in range(q)}|{(a,0,a) for a in range(1,q)}
    C={(a,a,a) for a in range(q)}|{(a,(a+1)%q,(a+2)%q) for a in range(q)}
    def augment(S,n):
        A=set(S)
        while len(A)<len(S)+n:A.add(tuple(rng.randrange(q) for _ in range(3)))
        return A
    b=list(range(q));c=b.copy();rng.shuffle(b);rng.shuffle(c)
    base={(a,b[a],c[a]) for a in range(q)}
    for name,S in [('S2',S2),('S3',S3),('C*',C),('S2+random',augment(S2,max(1,q//100))),('S3+random',augment(S3,max(1,q//200))),('random',augment(base,max(1,q//2)))]:
        k,zh,nzh,Z,T,R,rho,good=stats(q,S)
        if name=='C*':assert nzh==6*k and R==2*k
        print(q,name,k,zh,nzh,Z,T,str(R),str(rho),good)
# Actual small covering sets: global Q1/Q4, not large-q D4'.
for q in (3,4):
    n=q+2; J=n*(n-1)//2; B=q**q
    allp=set(product(range(q),repeat=n))
    S={p for p in allp if sum(p)%q==0}
    S|=set(rng.sample(sorted(allp-S),q+1))
    d=len(S)-B; K=Zsum=Tsum=cherry=0; weighted=F(0); X=Z=mass=0
    for free in combinations(range(n),2):
        fixed=[i for i in range(n) if i not in free]; groups=defaultdict(set)
        for p in S:groups[tuple(p[i] for i in fixed)].add(tuple(p[i] for i in free))
        assert len(groups)==B
        for A in groups.values():
            m=len(A); a=len({p[0] for p in A}); b=len({p[1] for p in A})
            X+=a*b-m
            if m==2 or 4*min(a,b)>=3*q:mass+=m
    Z=q*J*d-X
    for free in combinations(range(n),3):
        fixed=[i for i in range(n) if i not in free]; groups=defaultdict(set)
        for p in S:groups[tuple(p[i] for i in fixed)].add(tuple(p[i] for i in free))
        assert len(groups)==q**(q-1)
        for A in groups.values():
            k,zh,nzh,zc,tc,R,rho,good=stats(q,A)
            K+=k; Zsum+=zc; Tsum+=tc; cherry+=zh-nzh
            if k:weighted+=k*rho
    assert K==q*J*d//3 and Zsum==q*Z and cherry<=mass<=2*J*d
    projections=[{p[:i]+p[i+1:] for p in S} for i in range(n)]
    L=sum(map(len,projections)); P1=L-n*B; G=n0=0
    for p in allp-S:
        t=sum(p[:i]+p[i+1:] in projections[i] for i in range(n))
        if t==0:n0+=1
        else:G+=(t-1)*(t-2)//2
    assert (q*J+q+1)*d==(q-1)*B+n0+Z+G+q*P1
    assert 3*Tsum<=n*G and Z+G>=weighted
    print('global',q,'d,K,Z,G,zh-nzh,mass',d,K,Z,G,cherry,mass,'OK')
```

Tatsächliche vollständige Rohausgabe. Bei lokalen Zeilen: `q Name k zh nzh Z T R rho Anzahl_geprüfter_guter_Toleranzen`; bei den Schwellen bezeichnet Index 1 die grobe, Index 2 die exakte Formel. `cap check` ist nur die Dezimaldiagnose der vorherigen exakten Assertion.

```text
Q 4592 a,grob,exakt: [0.003421054504,0.003421054505] [2.998598830167,2.998598830168] [3.002523653161,3.002523653162]
Q 10000 a,grob,exakt: [0.005437165437,0.005437165438] [3.005165141393,3.005165141394] [3.006974919795,3.006974919796]
Q 100000 a,grob,exakt: [0.006992423576,0.006992423577] [3.010223458629,3.010223458630] [3.010405015599,3.010405015600]
Q 1000000 a,grob,exakt: [0.007148627780,0.007148627781] [3.010731201773,3.010731201774] [3.010749363290,3.010749363291]
Q None a,grob,exakt: [0.007165991343,0.007165991344] [3.010787639079,3.010787639080] [3.010787639079,3.010787639080]
threshold 1 3 5194
5193 2.999998983029194 2.999998983029195 False
5194 3.000001044747811 3.000001044747812 True
threshold 1 301/100 71619
71618 3.009999994055089 3.009999994055090 False
71619 3.010000005046972 3.010000005046973 True
threshold 2 3 4592
4592 3.002523653161461 3.002523653161462 True
threshold 2 301/100 48559
48558 3.009999993179437 3.009999993179438 False
48559 3.010000009386762 3.010000009386763 True
cap check 0.014978549812632226 0.01904761904761905
3 S2 1 0 2 3 0 2 1 0
3 S3 2 4 1 2 2 2 14/15 0
3 C* 3 0 18 9 0 6 1 0
3 S2+random 2 0 6 12 0 7 2 0
3 S3+random 3 4 6 11 2 7 73/45 0
3 random 1 0 4 7 0 4 7/3 0
4 S2 2 4 0 8 0 8/3 1 0
4 S3 3 6 1 6 3 2 1 0
4 C* 4 0 24 24 0 8 3/2 0
4 S2+random 3 8 2 16 0 16/3 4/3 0
4 S3+random 4 6 8 19 3 19/3 25/16 0
4 random 2 4 3 14 0 14/3 7/4 0
8 S2 6 12 0 48 0 24/7 1 0
8 S3 7 14 1 42 7 2 21/20 0
8 C* 8 0 48 144 0 16 9/4 0
8 S2+random 7 12 6 64 2 36/7 43/35 0
8 S3+random 8 19 3 67 7 5 419/320 0
8 random 4 0 17 78 0 62/7 39/16 0
4592 S2 4590 9180 0 21077280 0 18360/4591 1 3
4592 S3 4591 9182 1 21072690 4591 2 5275059/5273912 3
4592 C* 4592 0 27552 63231840 0 9184 6885/2296 0
4592 S2+random 4635 9180 315 21696840 90 431460/4591 138439615/135803234 3
4592 S3+random 4613 9182 155 21375586 4635 211142/4591 24565823461/24328556056 3
4592 random 2296 0 9037 31612428 1 21078380/4591 18153438501/6054450976 0
5003 S2 5001 10002 0 25020003 0 10002/2501 1 3
5003 S3 5002 10004 1 25015002 5002 2 25045014/25040015 3
5003 C* 5003 0 30018 75060009 0 10006 15003/5003 0
5003 S2+random 5051 10000 350 25770051 100 260051/2501 25796121231/25295423153 3
5003 S3+random 5027 10004 176 25390027 5052 130027/2501 127152910603/125876155405 3
5003 random 2501 0 9828 37518799 0 12508150/2501 37518799/12512503 0
10000 S2 9998 19996 0 99980000 0 39992/9999 1 3
10000 S3 9999 19998 1 99970002 9999 2 8335833/8335000 3
10000 C* 10000 0 60000 299940000 0 20000 14997/5000 0
10000 S2+random 10098 19998 698 102979198 200 2039590/9999 28611220511/28055610000 3
10000 S3+random 10049 19998 351 101469602 10099 1019798/9999 84600160767/83758415000 3
10000 random 5000 0 19720 149962592 0 99982592/9999 4686331/1562500 0
global 3 d,K,Z,G,zh-nzh,mass 58 580 160 948 -2550 850 OK
global 4 d,K,Z,G,zh-nzh,mass 773 15460 375 30670 -61740 15435 OK
```

## 5. Abbruch und Übergabe

**Status: Beweis zur Gegenlese.** Ein Durchgang, drei Teilfragen in Reihenfolge abgeschlossen. Kein Engpass bei der Kombination, keine Neuherleitung von D4′ oder Fall b. Die unabhängige Gegenlese von N (Auftrag P) ist nicht Teil dieses Beweises und bleibt als externe Voraussetzung/Abnahmeschritt offen; die Kombination stützt sich ausdrücklich auf die im Auftrag vorgegebenen abgenommenen Bausteine. Besonders gegenzulesen: O1s Nichtnegativität auch bei schlechten Schnitten, $2N_g$ in O2, Normierung ohne zusätzlichen $1/(1+2u)$-Faktor, Integration bei uniformem $Q$, Monotonie der Schwellenformel und die rationale Reihenrestabschätzung. Keine Aussage über die Optimalität der Methode oder eine tatsächliche CAN-Asymptotik, keine Repo-Änderung.

**Bewiesen ist für echte Arrays die Konstante 3,01 ab der Schwelle $q\ge48559$ (exakter Q4-Nenner, grob ab 71619), insbesondere 3,010405015599 ab $10^5$, auf Grundlage von M und N und zur unabhängigen Gegenlese.**
