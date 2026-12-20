# R3: die Diagonale zwischen q und 2q−2

OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Lesestand: [09f8bd8](https://github.com/Justus42/covering-arrays-theory/tree/09f8bd808992e241481bc7bfe1eb62db1229a887/docs/fernziel). Repo nur gelesen, kein Lean und kein Neuheitsanspruch.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| **Δ(t) ≥ ½·q^(t−1) bereits für t ≥ ⌈11q/6⌉ und q ≥ 1129.** Alternativ schon für q ≥ 283 bei t ≥ ⌈15q/8⌉. | bewiesen; endliche Schwellen nachgerechnet | Alle Arrays und alle ganzzahligen Alphabete im Bereich |
| Neue endliche Schranke: Δ(t)/q^t ≥ 105(q−1)(t+1−q) / [104q·binom(t+2,2)+105(t+1)]. | bewiesen aus K3D | q≥4, t≥q; bei q≥210 im gesamten Zwischenbereich stärker als exaktes B2 |
| Schon B2 allein liefert die wachsende Zwischenschranke Δ(t)/q^t ≥ (t−q+1)/(3q²). | bewiesen als Folgerung aus vorhandener Formel | q≥3, q≤t≤2q−2 |
| 2q−2 ist das Maximum der linearen B2-Fortsetzung, keine Mindeststärke der Zählung. | übernommen und direkt überprüft | Lineares B2; keine entsprechende Optimalitätsbehauptung für das gerundete exakte B2 |

## 1. Was die alte Schwelle bedeutet

[D1–D3 in der gelesenen Fassung](https://github.com/Justus42/covering-arrays-theory/blob/09f8bd808992e241481bc7bfe1eb62db1229a887/docs/fernziel/R3_DIAGONALE.md): Mit u=t+1 gilt für alle t≥q
[
 f_q(t)=\frac{(q-1)(u-q)}{q\binom u2+u-q}\le\frac{\Delta(t)}{q^t}.
]
Die Differenz nach Kreuzmultiplikation gegen den Wert bei t=2q−2 ist proportional zu (u−(2q−1))(u−2q). Also sind 2q−2 und 2q−1 die beiden ungerundeten Maximierer. Für q≤t≤2q−2 ist der Nenner ≤2q³; q−1≥2q/3 für q≥3. Das gibt die Zwischenschranke der Tabelle, gleichmäßig in q. Insbesondere gibt B2 schon bei t∼αq, 1<α<2, die Ordnung q^(t−1), mit Konstante 2(α−1)/α². Bei t=q+o(q) geht **diese** Konstante gegen null. Symbolschnitt konserviert eine einmal erreichte normierte Schranke nach oben in t; er verschiebt keine Schranke rückwärts.

## 2. Die offene Kreuzung direkt mitwiegen

Schreibe n=t+2, B=q^t, d=N−B, δ=d/B, J=binom(n,2), V=q^n−N. Für einen Außenpunkt w sei D(w) die Anzahl seiner besetzten Koordinatengeraden. Setze C=Σ_w binom(D(w),2) und T=Σ_w D(w); beide Summen laufen über Außenpunkte. Entdoppeln ist zulässig, weil es die Überdeckung erhält.

D9 gibt T≥n[(q−1)B−d]: In jeder Richtung sind mindestens B Geraden besetzt, jede liefert q Einstrahlungen, davon fallen genau N auf ausgewählte Punkte. Aus [K3D §§3.3, 4.1](https://github.com/Justus42/covering-arrays-theory/blob/09f8bd808992e241481bc7bfe1eb62db1229a887/docs/fernziel/K3D_KOPPLUNG.md) folgt für q≥4
[
 \sum_w\binom{D(w)}2(n-D(w))\le104(n-2)(qJd-C).
]
Hier verwende ich 104 statt der später einheitlich notierten 120: Die fünf Fälle in §3.3 geben 1, 97, 104, 17 und 61; diese Konstanten sind in der [Gegenlese](https://github.com/Justus42/covering-arrays-theory/blob/09f8bd808992e241481bc7bfe1eb62db1229a887/docs/fernziel/K3D_GEGENLESE_CLAUDE.md) ausdrücklich nachverfolgt. Die Summation zählt je Außenpunkt zwei besetzte und eine unbesetzte Richtung. Bei q=2 ist diese Zusatzungleichung nicht zulässig.

**Neuer Schritt.** Statt Kreuzungen und offene Kreuzungen getrennt nach unten abzuschätzen, gewichte dieselbe Richtungszahl k direkt:
[
 W(k)=\binom k2\left(1+\frac{n-k}{104(n-2)}\right)\ge\frac{105}{104}(k-1).
]
Bei k=1 und 2 gilt Gleichheit, bei k=0 ist die rechte Seite negativ. Für 3≤k≤n genügt binom(k,2)≥3(k−1)/2. Also
[
 qJd\ge\sum_w W(D(w))\ge (105/104)(T-V).
]
Einsetzen von V=(q²−1)B−d und der T-Untergrenze ergibt
[
 \boxed{\delta\ge g(q,t):=\frac{105(q-1)(n-q-1)}{104qJ+105(n-1)}}.
]
Das benutzt weder eine Flachheitsannahme noch ein unabhängiges Mischen lokaler 3D-Muster. Die Flachheitsschranke bei t=q betrifft nur Arrays mit begrenzter 2-Flächenbelegung. Symbolschnitt erhält diese Eigenschaft, erzwingt sie aber nicht. Für die neue Untergrenze braucht man sie nicht; eine unbedingte Schranke der Ordnung q^(t−1) bei t=q oder t=q+o(q) folgt hier nicht.

## 3. Endliche Schwellen und Vergleich

Für g≥1/(2q) genügt
[
 P(q,n)=210q(q-1)(n-q-1)-52qn(n-1)-105(n-1)\ge0.
]
Für t=⌈a q⌉ liegt n zwischen aq+2 und aq+3. P ist konkav in n; daher reichen die beiden Endpunkte. Für a=11/6 haben die beiden Polynome in q−1200 durchweg positive Koeffizienten; für a=15/8 gilt dasselbe in q−512. Der Anhang gibt die Koeffizienten aus und prüft die verbleibenden ganzzahligen q von 1129 bis 1199 bzw. 283 bis 511 exakt. D1 trägt das Ergebnis auf spätere Stärken. Asymptotisch liefert g bei t∼αq den Vorfaktor (105/104)·2(α−1)/α²; die kleinere Lösung für Vorfaktor 1/2 liegt bei 2(105−√105)/104≈1,822.

Für den Vergleich mit B2-linear sind die Zähler proportional. Die Nennerdifferenz nach Kreuzmultiplikation ist exakt q n(n−211)/2. Also gewinnt g strikt, sobald n>211 und t≥q. Auch die Rundung und der Restterm im exakten B2 ändern den Vergleich im angegebenen Bereich nicht: Der kleinste zulässige B2-Überschuss liegt höchstens q+(q−1)²/4+1 über B f_q(t). Denn das Ersetzen von y durch ⌊d/q⌋ kostet in Einheiten des linearen Anstiegs höchstens q; der Restterm kostet höchstens (q−1)²/4, da der lineare Anstieg mindestens binom(u,2) ist. Ein zusätzliches Produkt reicht für das Aufrunden. Dagegen ist g−f_q(t)≥1/(1680q³) für q≥210 und q≤t≤2q−2: die beiden Nenner sind ≤2q³ und ≤210q³, der Differenzzähler ist ≥q³/4. Das überwiegt den normierten B2-Zuschlag.

| q | t | q·B2 exakt (gerundet angezeigt) | q·g |
|---:|---:|---:|---:|
| 283 | 531 | 0,497129565 | **0,500022740** |
| 500 | 938 | 0,497422888 | **0,501136124** |
| 1129 | 2070 | 0,495723360 | **0,500006595** |
| 1200 | 2200 | 0,495724500 | **0,500036293** |

## Anhang: kleiner Python-Prüfer

Die Schranke ist eine Zählung; das Programm prüft nur die endliche Arithmetik. Die Koeffizientenlisten stehen in aufsteigender Potenzordnung.

```python
from fractions import Fraction as F
from math import comb
K=104
def b2lin(q,t):
 u=t+1
 return F((q-1)*(u-q),q*comb(u,2)+u-q)
def b2exact(q,t):
 n=t+1;j=comb(n,2);s=q-1;B=q**t
 def ok(d):
  y=d//q;r=y%s
  return q*(t*d+(q*j-n*s)*y-j*r*(s-r))>=B*s*(n-q)
 x=B*b2lin(q,t);lo=x.numerator//x.denominator;hi=lo+q+q*q+2
 assert ok(hi)
 while lo<hi:
  m=(lo+hi)//2
  if ok(m):hi=m
  else:lo=m+1
 assert ok(lo) and not ok(lo-1)
 return F(lo,B)
def g(q,t):
 n=t+2
 return F((K+1)*(q-1)*(n-q-1),K*q*comb(n,2)+(K+1)*(n-1))
def ceilratio(a,b):return (a+b-1)//b
def coeff(a,b,h):
 # 2 q N - denominator, at n=a q+b and q=h+x.
 z=[-105*(b-1),210*(1-b)-52*b*(b-1)-105*a,
    210*(b-a)-52*a*(2*b-1),210*(a-1)-52*a*a]
 return [sum(c*comb(j,i)*h**(j-i) for j,c in enumerate(z) if j>=i) for i in range(4)]
for a,h,q0 in [(F(11,6),1200,1129),(F(15,8),512,283)]:
 assert all(c>0 for b in [2,3] for c in coeff(a,b,h))
 assert all(q*g(q,ceilratio(a.numerator*q,a.denominator))>=F(1,2) for q in range(q0,h))
 assert (q0-1)*g(q0-1,ceilratio(a.numerator*(q0-1),a.denominator))<F(1,2)
 print('threshold',a,q0,'polynomial shifts',*(coeff(a,b,h) for b in [2,3]))
for n in range(3,110):
 for k in range(n+1):
  assert F(comb(k,2))*(1+F(n-k,K*(n-2)))>=F(K+1,K)*(k-1)
for q in range(210,251):
 for t in range(q,2*q-1):
  n=t+2;J=comb(n,2);X=q*comb(n-1,2)+n-q-1;Y=K*q*J+(K+1)*(n-1)
  assert (K+1)*X-Y==q*n*(n-211)//2
  assert g(q,t)>(b2lin(q,t)+F(q+1,q**t)+F((q-1)**2,4*q**t))
for q in [100,283,500,1129,1200,5000]:
 for t in sorted({q,ceilratio(11*q,6),ceilratio(15*q,8),2*q-2}):
  print(q,t,*(f'{float(q*z):.9f}' for z in [b2lin(q,t),b2exact(q,t),g(q,t)]))
```
