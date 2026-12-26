r"""Probe zu Lemma SK (Segre-Kegelschnitt aus dem Tangentenlemma).
Behauptung: P1,P2,P3 Grunddreieck, Tangenten e1: x1+x2=0, e2: x2+x0=0, e3: x0+x1=0 (Produkt -1).
Ist P=(y0,y1,y2) (alle y_i != 0) mit einer Geraden e durch P (nicht durch P1,P2,P3) so, dass das
Tangentenlemma (Produkt -1) fuer die drei Dreiecke (P1,P2,P), (P1,P,P3), (P,P2,P3) gilt, dann liegt P auf
C0: x0x1+x1x2+x2x0=0 und e ist die Tangente von C0 in P.  Geprueft fuer q = 5,7,9,11,13,25 vollstaendig.
Aufruf: python3 segre_check.py q"""
import sys
from hall import F2

def field(q):
    for p in range(2, q+1):
        if q % p == 0: break
    if p == q:
        els = list(range(q)); add = lambda a, b: (a+b) % q; mul = lambda a, b: (a*b) % q
        neg = lambda a: (-a) % q; inv = lambda a: pow(a, q-2, q); return els, add, mul, neg, inv, 0, 1
    K = F2(p); els = K.els
    return els, K.add, K.mul, (lambda a: K.sub((0, 0), a)), K.inv, (0, 0), (1, 0)

q = int(sys.argv[1]); E, add, mul, neg, inv, Z, O = field(q)
def det3(a, b, c):
    t1 = mul(a[0], add(mul(b[1], c[2]), neg(mul(b[2], c[1]))))
    t2 = mul(a[1], add(mul(b[0], c[2]), neg(mul(b[2], c[0]))))
    t3 = mul(a[2], add(mul(b[0], c[1]), neg(mul(b[1], c[0]))))
    return add(add(t1, neg(t2)), t3)
def coords(X, A, B, C):  # X = x0 A + x1 B + x2 C (Cramer)
    D = det3(A, B, C); Di = inv(D)
    return [mul(det3(X, B, C), Di), mul(det3(A, X, C), Di), mul(det3(A, B, X), Di)]
def slope_val(A, B, C, Q, i):
    """Wert der Geraden durch Ecke i (0=A,1=B,2=C) und Q im Dreieck (A,B,C): A:y1/y2, B:y2/y0, C:y0/y1."""
    y = coords(Q, A, B, C); j, k = [(1, 2), (2, 0), (0, 1)][i]
    if y[k] == Z or y[j] == Z: return None
    return mul(y[j], inv(y[k]))
def lemma(A, B, C, qa, qb, qc):
    """qa: weiterer Punkt auf der Tangente in A usw.; Produkt der drei Werte."""
    a = slope_val(A, B, C, qa, 0); b = slope_val(A, B, C, qb, 1); c = slope_val(A, B, C, qc, 2)
    if None in (a, b, c): return None
    return mul(mul(a, b), c)
P1, P2, P3 = (O, Z, Z), (Z, O, Z), (Z, Z, O)
m1 = neg(O)
t1, t2, t3 = (Z, O, m1), (m1, Z, O), (O, m1, Z)    # zweite Punkte auf e1,e2,e3
def onC0(y): return add(add(mul(y[0], y[1]), mul(y[1], y[2])), mul(y[2], y[0])) == Z
assert lemma(P1, P2, P3, t1, t2, t3) == m1
bad = 0; hits = 0; tested = 0
for y0 in E:
    for y1 in E:
        if y0 == Z or y1 == Z: continue
        y2 = O; P = (y0, y1, y2)
        # Geraden durch P: zweiter Punkt R auf der Geraden x? -> alle Richtungen R (Punkte der Geraden x2=0 bzw. (1,0,0)... )
        dirs = [(O, s, Z) for s in E] + [(Z, O, Z)]
        for R in dirs:
            Q = tuple(add(P[i], R[i]) for i in range(3))  # zweiter Punkt der Geraden PR
            if det3(P, Q, P1) == Z or det3(P, Q, P2) == Z or det3(P, Q, P3) == Z: continue
            tested += 1
            l1 = lemma(P1, P2, P, t1, t2, Q); l2 = lemma(P1, P, P3, t1, Q, t3); l3 = lemma(P, P2, P3, Q, t2, t3)
            if l1 == m1 and l2 == m1 and l3 == m1:
                hits += 1
                # Tangente von C0 in P: Gradient (y1+y2, y0+y2, y0+y1); Q muss darauf liegen
                g = (add(P[1], P[2]), add(P[0], P[2]), add(P[0], P[1]))
                tang = add(add(mul(g[0], Q[0]), mul(g[1], Q[1])), mul(g[2], Q[2])) == Z
                if not (onC0(P) and tang): bad += 1
c0 = sum(1 for y0 in E for y1 in E if y0 != Z and y1 != Z and onC0((y0, y1, O)) and add(y0, y1) != Z)
print('q=%d getestet=%d treffer=%d fehler=%d  Punkte von C0 mit allen Koord.!=0: %d' % (q, tested, hits, bad, c0))
