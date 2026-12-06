# R1-METHODENGRENZE — Entwicklerübergabe

06.12.2026 · ChatGPT · Belegart C für alle neuen Schritte.
Abnahme: Claude. Kein Neuheitsurteil. Repo nicht verändert.

## 1. Quellen und Schrittliste

Nur die beauftragten Quellen auf main; folgende Blob-SHAs (keine
Commit-SHAs). Stilvorlage lag bereits auf main.

- `docs/fernziel/R1_EXPONENT_32_CHATGPT.md`, §§1.1–1.3, 2.1, 5.5:
  `bcf8fbd9b1a376fcb9ada08472861f4ccc712384`.
- `docs/fernziel/R1_GEGENLESE_K_CLAUDE.md`, §§2, 4:
  `300d842a8591b80b9279e52ccdb798d3cef090eb`.
- `docs/fernziel/R1_LOKALE_PARITAET_GRENZE.md`, §§0, 5:
  `690fa4a375c0d0bba8da181f89eeb0594f0fbe21`.
- `docs/manuskript/R1_K4_BEWEIS.tex`:
  `b0b2c9208b38e04d0ddfe8f0aaebea387f4285de`.

1. (C) M ist genau das Profilmodell aus §1.3, mit ganzzahligen
   lokalen Profilen und rational zulässigen Wahrscheinlichkeitsgewichten
   (reelle Gewichte sind erlaubt). Keine globale Marginalkonsistenz
   vorgeschrieben. Der Wortzeuge erfüllt sie sogar zusätzlich.
2. (C) Echte CA induzieren Profile durch gleichverteilte Zeilenindizes;
   (4.1) ist Eingang aus der Paritätskopplung, nicht aus fraktionalen
   Vergleichszeilen abgeleitet. Die lokale Dominanz und die vier Budgets
   ergeben sich wie im K4-Manuskript. Damit ist d_M <= Delta.
3. (C) K4 nach der Kopplung benutzt nur M: (W) und M7 folgen aus
   lokaler Dominanz, affine Mittelung nur aus (4.1) und den vier Budgets
   bei b=2q/3. Die numerische K4-Kontradiktion bleibt identisch.
   d=0 ist wegen A>0 unmöglich. Die Existenz eines zulässigen d folgt
   bereits aus einem CA aus sämtlichen Wörtern. Untergrenze strikt
   d_M > q^(3/2)/3 für ungerades q >= 101.
4. (C) Explizite, nicht optimierte Schwelle q1=1000001. Schreibe
   t=sqrt(q). Für t>=1000 gelten L_i/t und (L_i-j)/t (j=0,1,2)
   in den drei Intervallen [.74,.75], [1.99,2], [11.98,12];
   z.B. L_2-2 >= 12t-14. Die Typen sind paarweise verschieden,
   L_0>=3, L_2<=k-3, und k-L_i<=q-1. Letzteres erlaubt die Injektion
   der Restsymbole. Alle Dezimalzahlen im Beweis sind rational.
5. (C) Positivität: normiere die beiden fallenden Momente durch t^2,t^3.
   Die Boxen aus dem TeX folgen durch Produkte der Intervallgrenzen.
   Die Sollwerte U,V folgen mit m=ceil(4t), 4t<=m<4t+1<=5t;
   die Faktoren 1+2/q, 1+1/q, 1+m/q^2 liegen in [1,1.001].
   Von Punkt 0 aus ist die Steigung nach Punkt 1 <4, nach Punkt 2 >11,
   zum Sollpunkt >4 und <11. Da a_0<U<a_1<a_2, liegt der Sollpunkt
   strikt zwischen den beiden Dreieckskanten 01 und 02. Somit sind
   alle drei baryzentrischen Gewichte positiv; das unnormierte System
   ist rational und nichtsingulär. Keine Extrapolation aus Stichproben.
6. (C) Wortverteilung: Die konstanten Paar- und Tripelzellen haben
   Massen q+m bzw. 1+m, Einzelzellen q^2+m. Bei festem a folgt aus
   Summation über das zweite Symbol n_ij(a,b)=q für b!=a. Bei festem
   Paar (a,a) folgt n_J(a,a,b)=1 für b!=a; bei festem Paar (a,b), a!=b,
   bleiben nach Abzug der beiden gleichen-Symbol-Fälle q-2 Einheiten
   für q-2 gleichwahrscheinliche dritte Symbole. Also n_J=1 auf allen
   nichtkonstanten Tripeln. Die Zellbudgets gelten auch gewichtet,
   weil die Überschüsse ganzzahlig sind (m+1<=2m für m>0).
7. (C) Auf jedem Trägerwort S=km und H=m*binom(L,3). Die kleinste
   Zeilengröße liefert H>=50653*q^2/187500>q^2/4>A; (4.1) folgt
   ohne Vergleichszeilenargument. Damit d_M<=q*ceil(4sqrt(q)).
   Kein CA: bereits der erste Typ enthält mindestens q*binom(k,L_0)
   positive Wortgewichte, mehr als N, da 3<=L_0<=k-3 und
   q*binom(k,3)>q^3+qm für q>=1000001 (m<=5sqrt(q)).
8. (C) Exponent 3/2 exakt für M; Konstantenlücke 1/3 bis 4 bleibt.
   Keine obere Schranke für echte CA, keine Aussage gegen Methoden,
   die Ganzzahligkeit oder gemeinsame Vergleichszeilen auf >=4
   Spalten nutzen. LP+ wird hier nicht erneut hergeleitet.

## 2. Vollständiger ausgeführter Python-Code (C)

Nur Standardbibliothek; sämtliche Entscheidungen exakt rational oder
ganzzahlig. Die endlichen q-Kontrollen sind nicht der Beweis.

```python
from fractions import Fraction as F
from math import isqrt, comb


def ceil_sqrt(n):
    s = isqrt(n)
    return s + (s*s < n)


def fall(n, j):
    p = 1
    for i in range(j):
        p *= n-i
    return p


def cross(a, b, c):
    return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])


# Rational certificates for the uniform boxes and slopes.
lo = [F(74,100), F(199,100), F(1198,100)]
hi = [F(3,4), F(2), F(12)]
boxes = [(F(1,2), F(3,5), F(0), F(1,2)),
         (F(3), F(4), F(0), F(8)),
         (F(140), F(144), F(1700), F(1728))]
for l, h, (a, b, c, e) in zip(lo, hi, boxes):
    assert a <= l*l <= h*h <= b
    assert c <= l**3 <= h**3 <= e
f = F(1001,1000)
assert F(99,100) < 1/f and f*f*F(1005,1000) < F(101,100)
assert F(398,100) < 4/f and f*f*F(4002,1000) < F(402,100)
assert 8/(F(3)-F(3,5)) < 4
assert (1700-F(1,2))/144 > 11
assert (F(398,100)-F(1,2))/(F(101,100)-F(1,2)) > 4
assert F(402,100)/(F(99,100)-F(3,5)) < 11
H0 = F(2,3)*lo[0]**3
assert H0 > F(1,4)
print('uniform rational inequalities: PASS; H/q^2 >=', H0)

for q in (1000001, 1002001, 10000001, 100000001):
    k = q+2
    m = ceil_sqrt(16*q)
    d, N = q*m, q**3+q*m
    L = [isqrt(9*q)//4, 2*isqrt(q), 12*isqrt(q)]
    assert 3 <= L[0] < L[1] < L[2] <= k-3
    A = F((q-1)*(q*q-1),4*q)
    X = [(F(fall(l,2)), F(fall(l,3))) for l in L]
    T = (F(fall(k,2)*(q+m),q*q+m),
         F(fall(k,3)*(1+m),q*q+m))
    D = cross(*X)
    p = [cross(X[(i+1)%3],X[(i+2)%3],T)/D for i in range(3)]
    assert all(w>0 for w in p) and sum(p)==1
    assert all(sum(p[i]*X[i][j] for i in range(3))==T[j] for j in range(2))
    assert F(N,q)==q*q+m
    assert F(N,q)*T[0]/fall(k,2)==q+m
    assert F(N,q)*T[1]/fall(k,3)==1+m
    assert all(m*comb(l,3)+F(k*m,2)>=A for l in L)
    R = sum(w*comb(l,3) for w,l in zip(p,L))
    C = sum(w*comb(l,2) for w,l in zip(p,L))
    K, J = comb(k,2), comb(k,3)
    assert k*m <= F(k*d*(q*q+d),N)
    assert R <= F(2*J*d,N)
    # Only threshold m is needed: P_b=min(b,m)*C,
    # h_b=C for b<m and 0 otherwise.
    assert m*C <= F((q+m)*K*d,N)
    assert C <= (1+F(q,m))*F(K*d,N)
    assert q*comb(k,3)>N
    print(q, 'L =', L, 'm =', m, 'all checks PASS')
```

## 3. Unveränderte Rohausgabe

```text
uniform rational inequalities: PASS; H/q^2 >= 50653/187500
1000001 L = [750, 2000, 12000] m = 4001 all checks PASS
1002001 L = [750, 2002, 12012] m = 4004 all checks PASS
10000001 L = [2371, 6324, 37944] m = 12650 all checks PASS
100000001 L = [7500, 20000, 120000] m = 40001 all checks PASS
```

## 4. Prüfliste für Claude

- M exakt wie §1.3? Keine stillschweigende Verschärfung durch M6/LP+?
- K4-Transfer erst nach der Kopplung, keine Selbstabnahme der Parität?
- Alle vier Budgets, insbesondere R mit Faktor 2 und h mit strikt >b?
- Schwelle, Rundungen, Typgrößen und alle sechs Intervallgrenzen korrekt?
- Steigungsargument im Inneren des Dreiecks; rationale Gewichte?
- Symmetrie plus Randsummen wirklich ausreichend für alle Tripelzellen?
- H-Schranke auf jedem Typ, kein bloßes Mittelwertargument?
- Exponenten- und Konstantenlücke korrekt, keine CA-Konstruktion behauptet?
- Code erneut ausführen und Rohausgabe vergleichen; TeX in Manuskript
  einfügen und Satznummern/Umbruch prüfen.

TeX isoliert mit amsart, amsmath, amssymb und pdflatex kompiliert:
2 Seiten. Kein Lean-Lauf, keine Prüfung des zusammengesetzten Manuskripts.
Keine Abnahme durch den Entwickler. Optimale Schwelle und Konstanten offen.
