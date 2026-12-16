from fractions import Fraction as Fr
from math import comb, ceil
# Kopplungsbilanz abseits der Diagonale: CA(N; t, n=t+2, v), t >= v.
# Lokal (aus der Diagonale q=v, B): Z_C + a_v T_C - b_v r_C >= v k_C mit a_v=3v/(v+2), b_v=2v/(v+1).
# Benoetigt: Z_C + a T_C - b r_C >= c k_C mit a=3(n-2)/n, b=2v/(n-1); fuer n >= v+2 ist a >= a_v, b <= b_v.
def direct(t,v):
    n=t+2; c=v
    a=Fr(3*(n-2),n); b=Fr(2*v,n-1)
    assert a>=Fr(3*v,v+2) and b<=Fr(2*v,v+1)
    lhs=v*comb(n,2)-((v-1)*n+1)            # Koeffizient von d in der Bilanz
    const=((v-1)*n+1-v*v)*v**t             # Konstante
    loc=Fr(c*comb(n,3),n-2)                # Z+G-vR >= loc*d
    d=ceil(Fr(const)/(lhs-loc))
    return v**t+d
best={}
for v in (4,5,6):
    for t in range(v,9):
        best[(t,v)]=direct(t,v)
# Spaltenfixierung kombinieren
for v in (4,5,6):
    for t in range(v+1,9):
        best[(t,v)]=max(best[(t,v)], v*best[(t-1,v)])
for v in (4,5,6):
    for t in range(v,9):
        print(f"CAN({t},{t+2},{v}) >= {best[(t,v)]}  (direkt {direct(t,v)})")
