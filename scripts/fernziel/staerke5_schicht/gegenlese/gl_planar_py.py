# Gegenlese STAERKE5-SCHICHT: zweites, unabhaengiges Programm (Python) zum Gegenbeispiel gegen Vermutung (T).
# Lemma (Gegenleser): f planar auf F_q (q ungerade) und gerade (f(-x) = f(x)). Dann hat
#   f(x-a) + f(x-a') = d   fuer alle a, a', d hoechstens zwei Loesungen,
# d.h. die Woerter x -> -f(x-a)+b treffen jede Gerade y = f(x-a')+b' der Ebene von f in hoechstens 2 Punkten;
# untereinander stimmen sie (Planaritaet) an hoechstens einer Stelle ueberein.
# Beweis: u = x-(a+a')/2, e = (a'-a)/2. Aus f(u+e)+f(u-e) = f(v+e)+f(v-e), d = u-v != 0, D_d(t) = f(t+d)-f(t):
#   D_d(v+e) = -D_d(v-e) = D_d(e-v-d)  (Geradheit: -D_d(t) = D_d(-t-d)), also v+e = e-v-d, d.h. u = -v.
import sys
from gl_gf import GF

fehler = 0
def pruefe(name, ok, info=""):
    global fehler
    if not ok:
        fehler += 1
    print(("ok   " if ok else "FEHLER ") + name + ((" | " + str(info)) if info != "" else ""))

for (p, h, n) in ((3, 4, 14), (3, 4, 42), (3, 4, 2), (3, 3, 4), (3, 5, 14), (5, 3, 6)):
    F = GF(p, h)
    q, A, NEG = F.q, F.add, F.neg
    f = [F.pw(x, n) for x in range(q)]
    name = "x^%d ueber F_%d: " % (n, q)
    planar = all(len({A[f[A[x][a]]][NEG[f[x]]] for x in range(q)}) == q for a in range(1, q))
    gerade = all(f[NEG[x]] == f[x] for x in range(q))
    do = all(A[A[f[A[A[x][y]][a]]][NEG[f[A[x][y]]]]][NEG[f[a]]] ==
             A[A[A[f[A[x][a]]][NEG[f[x]]]][NEG[f[a]]]][A[A[f[A[y][a]]][NEG[f[y]]]][NEG[f[a]]]]
             for x in range(q) for y in (1, p, 2) for a in range(q))
    pruefe(name + "planar und gerade", planar and gerade, "Dembowski-Ostrom (Halbkoerperfall): %s" % ("ja" if do else "nein"))
    if (p, h, n) == (3, 4, 14) and planar and not do:
        print("ABWEICHUNG §8 ('Coulter-Matthews, Ordnung 3^h, h>=5'): x^14 ist schon ueber F_81 (h=4) planar und nicht Dembowski-Ostrom")
    # (1) Kreuzbedingung: f(x-a) + f(x) = d hoechstens 2 Loesungen (a' = 0 o.B.d.A. nach Verschiebung x -> x + a')
    mx = 0
    for a in range(q):
        cnt = {}
        for x in range(q):
            v = A[f[A[x][NEG[a]]]][f[x]]
            cnt[v] = cnt.get(v, 0) + 1
        mx = max(mx, max(cnt.values()))
    pruefe(name + "f(x-a) + f(x-a') = d hat hoechstens 2 Loesungen (alle a, a', d)", mx == 2, "max %d" % mx)
    # (2) innerhalb S: f(x-a) - f(x-a') = d genau eine Loesung fuer a != a' (Planaritaet)
print("planar_py: Fehler %d" % fehler)
sys.exit(1 if fehler else 0)
