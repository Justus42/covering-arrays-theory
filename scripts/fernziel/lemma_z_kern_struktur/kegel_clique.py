"""Polare Uebersetzung: Z(K) enthaelt einen ganzen Kegelschnitt C (p ungerade)
genau dann, wenn die Pole der p dualen K-Geraden paarweise durch Passanten von C
verbunden sind (Lemma P im Bericht). Groesste solche Menge S ohne Einschraenkung
und groesste NICHT kollineare (kollineares S <=> K kollinear). Exakte
Cliquensuche (Verzweigen und Beschraenken). Zusaetzlich direkte Gegenprobe:
das nicht kollineare S fuer p = 5, 7 wird in K zurueckuebersetzt und Z(K)
projektiv berechnet."""
import kern


def conic(P, p):
    return (P[1] * P[1] - P[0] * P[2]) % p == 0


def graph(p):
    pts = kern.points(p)
    C = [P for P in pts if conic(P, p)]
    V = [P for P in pts if not conic(P, p)]
    pas = {}
    n = len(V)
    adj = [set() for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            L = kern.cross(V[i], V[j], p)
            if L not in pas:
                pas[L] = not any(kern.on(P, L, p) for P in C)
            if pas[L]:
                adj[i].add(j)
                adj[j].add(i)
    return V, adj, C


def maxclique(adj, start_sets):
    best = []

    def ex(R, P):
        nonlocal best
        if len(R) > len(best):
            best = list(R)
        for v in sorted(P):
            if len(R) + len(P) <= len(best):
                return
            ex(R + [v], P & adj[v])
            P = P - {v}

    for R, P in start_sets:
        ex(R, P)
    return best


def main():
    for p in (5, 7, 11, 13):
        V, adj, C = graph(p)
        n = len(V)
        allc = maxclique(adj, [([], set(range(n)))])
        starts = []
        for i in range(n):
            for j in adj[i]:
                if j <= i:
                    continue
                L = kern.cross(V[i], V[j], p)
                for k in adj[i] & adj[j]:
                    if k > j and not kern.on(V[k], L, p):
                        starts.append(([i, j, k], {v for v in adj[i] & adj[j] & adj[k] if v > i}))
        nc = maxclique(adj, starts)
        msg = f"p={p}: max |S| = {len(allc)} (kollinear: {kern.max_line([V[x] for x in allc], p)[0] == len(allc)}); " \
              f"max nicht kollinear = {len(nc)}"
        if len(nc) >= p:
            S = [V[x] for x in nc[:p]]
            # Pol s -> Polare Gerade s^perp bzgl. x0 x2 = x1^2: Form (s2, -2 s1, s0)/..; K = Pole der dualen Geraden
            # duale K-Gerade = Polare von s; K-Punkt = Koordinatenvektor dieser Geraden
            def polar(s):
                return kern.norm((s[2] % p, (-2 * s[1]) % p, s[0] % p), p)
            K = [polar(s) for s in S]
            Z = set(kern.zset_proj(K, p))
            # dualer Kegelschnitt: Tangenten an C als Punkte
            T = {polar(c) for c in C}
            msg += f"; Rueckuebersetzung: |Z(K)| = {len(Z)}, enthaelt dualen Kegelschnitt: {T <= Z}"
        print(msg)


if __name__ == "__main__":
    main()
