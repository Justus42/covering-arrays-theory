"""Teil B: Netze aus quadratischen Orthomorphismen (Evans 1992, Pott 1993) für p = 7, 11, 13.

theta_{a,b}(x) = a x für x Quadrat, b x für x Nichtquadrat, theta(0) = 0 (a = b: linear).
Netz N(S) zu einer Menge S von Abbildungen mit 0 in S: Punkte F_p^2, Klassen: senkrecht (x = c) und
y = f(x) + c für f in S. Bedingung: f - g bijektiv für f != g, d. h. für theta_{a,b} - theta_{c,d} = theta_{a-c,b-d}:
(a-c)(b-d) ist ein Quadrat ungleich 0. Ohne Einschränkung 0 in S (Verschieben um ein Element von S ist ein
Netzisomorphismus). Gesucht: alle inklusionsmaximalen Cliquen mit mindestens einer nichtlinearen Abbildung,
davon die größten. Für diese Netze:
  - Maximalität als Netz (keine weitere Parallelklasse überhaupt): alle Transversalen, dann exakte Überdeckung.
  - 3-/4-Teilnetze: Prüfweg A (kanonische Formen) und Prüfweg B (pfad_b), wie in Teil A.
  - p-Rang der Inzidenzmatrix (Punkte x Geraden) über F_p für das ganze Netz, alle 3- und alle 4-Teilnetze,
    zweifach: eigene Gauß-Elimination und sympy DomainMatrix über GF(p).
Kontrollen: desarguessche Netze gleicher Klassenzahl (lineares S).
"""
import itertools, json, subprocess, sys, time
from collections import Counter
from species import code_graph
from nautyutil import canon_hash, aut
import pfad_a

def squares(p): return {x * x % p for x in range(1, p)}

def theta(a, b, p, Q):
    return [0] + [(a if x in Q else b) * x % p for x in range(1, p)]

def cliques(p):
    Q = squares(p)
    V = [(a, b) for a in range(1, p) for b in range(1, p) if a * b % p in Q]
    adj = {v: set() for v in V}
    for u, v in itertools.combinations(V, 2):
        d = (u[0] - v[0]) * (u[1] - v[1]) % p
        if d in Q: adj[u].add(v); adj[v].add(u)
    out = []
    def bk(R, P, X):
        if not P and not X: out.append(R); return
        piv = max(P | X, key=lambda u: len(adj[u] & P))
        for v in list(P - adj[piv]):
            bk(R + [v], P & adj[v], X & adj[v]); P = P - {v}; X = X | {v}
    bk([], set(V), set())
    return out, Q

def net_words(S, p, Q):
    maps = [[0] * p] + [theta(a, b, p, Q) for a, b in S]
    words = []
    for x in range(p):
        for y in range(p):
            words.append(tuple([x] + [(y - f[x]) % p for f in maps]))
    return words

def transversals(words, p):
    """Alle Transversalen: je ein Punkt pro senkrechter Gerade, in jeder anderen Klasse paarweise verschiedene Geraden."""
    k = len(words[0])
    col = {}
    for w in words: col.setdefault(w[0], []).append(w)
    res = []
    used = [set() for _ in range(k)]
    def rec(x, cur):
        if x == p: res.append(tuple(cur)); return
        for w in col[x]:
            if any(w[j] in used[j] for j in range(1, k)): continue
            for j in range(1, k): used[j].add(w[j])
            cur.append(w); rec(x + 1, cur); cur.pop()
            for j in range(1, k): used[j].discard(w[j])
    rec(0, [])
    return res

def extendable(words, p):
    T = transversals(words, p)
    sets = [frozenset(t) for t in T]
    pts = set(words)
    # exakte Überdeckung der p^2 Punkte durch p paarweise disjunkte Transversalen
    by_pt = {}
    for i, s in enumerate(sets):
        for w in s: by_pt.setdefault(w, []).append(i)
    found = []
    def rec(rem, chosen):
        if found: return
        if not rem: found.append(list(chosen)); return
        w = min(rem, key=lambda u: len(by_pt.get(u, [])))
        for i in by_pt.get(w, []):
            if sets[i] <= rem:
                chosen.append(i); rec(rem - sets[i], chosen); chosen.pop()
    rec(frozenset(pts), [])
    return len(T), bool(found)

def incidence(words, cols, p, proj=False):
    """Punkte x Geraden. proj=True: projektive Vervollständigung (je Klasse ein Richtungspunkt auf allen ihren
    Geraden, dazu die Gerade im Unendlichen durch alle Richtungspunkte)."""
    r_ = len(cols); ncol = r_ * p + (1 if proj else 0)
    rows = []
    for w in words:
        r = [0] * ncol
        for j, c in enumerate(cols): r[j * p + w[c]] = 1
        rows.append(r)
    if proj:
        for j in range(r_):
            r = [0] * ncol
            for x in range(p): r[j * p + x] = 1
            r[-1] = 1
            rows.append(r)
    return rows

def rank_gauss(M, p):
    M = [r[:] for r in M]; rk = 0; ncol = len(M[0])
    for c in range(ncol):
        piv = next((i for i in range(rk, len(M)) if M[i][c] % p), None)
        if piv is None: continue
        M[rk], M[piv] = M[piv], M[rk]
        inv = pow(M[rk][c], p - 2, p)
        M[rk] = [x * inv % p for x in M[rk]]
        for i in range(len(M)):
            if i != rk and M[i][c] % p:
                f = M[i][c]; M[i] = [(x - f * y) % p for x, y in zip(M[i], M[rk])]
        rk += 1
    return rk

def rank_sympy(M, p):
    from sympy.polys.matrices import DomainMatrix
    from sympy import GF
    return DomainMatrix([[GF(p)(x) for x in r] for r in M], (len(M), len(M[0])), GF(p)).rank()

def ranks(words, p, proj=False):
    k = len(words[0]); res = {}
    for r in (3, 4, k):
        if r > k: continue
        cnt = Counter()
        for cols in itertools.combinations(range(k), r):
            M = incidence(words, cols, p, proj)
            a, b = rank_gauss(M, p), rank_sympy(M, p)
            assert a == b, ("Rangabweichung", cols, a, b)
            cnt[a] += 1
            if r == k: break
        res[r] = dict(sorted(cnt.items()))
    return res

def pfad_b(words, p):
    k = len(words[0])
    inp = f"{p} {k} 2 {len(words)}\n" + "\n".join(" ".join(map(str, w)) for w in words) + "\n"
    return subprocess.run(["./pfad_b"], input=inp, capture_output=True, text=True, check=True).stdout.strip()

def analyse(name, words, p, ghash, aghash, out):
    k = len(words[0])
    h, A = pfad_a.analyse_species((name, words, p, ghash, aghash))
    tri = Counter(A["tri"].values()); quad = Counter(A["quad"].values())
    ea = Counter()
    for Q, v in A["quad"].items():
        a = list(map(int, Q.split(",")))
        ea[sum(A["tri"][",".join(map(str, T))] == f"Z{p}" for T in itertools.combinations(a, 3))] += 1
    B = pfad_b(words, p)
    bt = dict(zip(B.split()[::2], B.split()[1::2]))
    okB = (int(bt.get("Zp", 0)) == tri.get(f"Z{p}", 0) and int(bt.get("keine", 0)) == sum(v for t, v in tri.items() if t.startswith("L:"))
           and int(bt["desarg"]) == quad.get(True, 0))
    nT, ext = extendable(words, p)
    R = ranks(words, p); RP = ranks(words, p, proj=True)
    _, grp = aut(*code_graph(words, k, p))
    line = (f"  {name}: {k} Klassen, |Aut| = {grp}; Transversalen {nT}, erweiterbar: {'ja' if ext else 'nein'}\n"
            f"    3-Teilnetze: {dict(tri)}; 4-Teilnetze desarguessch: {quad.get(True, 0)}/{sum(quad.values())}; "
            f"zyklische 3-Teilnetze je 4-Teilnetz: {dict(sorted(ea.items()))}\n"
            f"    Pfad B: {B}  -> gleich: {'ja' if okB else 'NEIN'}\n"
            f"    p-Rang affin (Gauß = sympy): 3-Teilnetze {R[3]}, 4-Teilnetze {R[4]}, ganzes Netz {R[k]}\n"
            f"    p-Rang projektiv vervollständigt: 3-Teilnetze {RP[3]}, 4-Teilnetze {RP[4]}, ganzes Netz {RP[k]}")
    print(line, flush=True)
    assert okB
    out.append({"name": name, "p": p, "k": k, "aut": grp, "transversalen": nT, "erweiterbar": ext,
                "tri": dict(tri), "desarg4": quad.get(True, 0), "vier": sum(quad.values()),
                "ea_vert": dict(ea), "rang": {str(r): v for r, v in R.items()},
                "rang_proj": {str(r): v for r, v in RP.items()}, "pfad_b": B})
    # Moorhouse-Kontrolle (p prim): 4-Netz mit zyklischem 3-Teilnetz hat affinen p-Rang >= 4p-6, Gleichheit genau
    # desarguessch (4p-6 = Rang des desarguesschen 4-Netzes in dieser Normierung); Zahl zyklischer 3-Teilnetze in {0,1,3,4}.
    viol = Counter()
    for Q, v in A["quad"].items():
        a = list(map(int, Q.split(",")))
        ncyc = sum(A["tri"][",".join(map(str, T))] == f"Z{p}" for T in itertools.combinations(a, 3))
        rk = rank_gauss(incidence(words, a, p), p); 
        if ncyc >= 1:
            if not (rk >= 4 * p - 6 and ((rk == 4 * p - 6) == v)): viol["affin 4p-6"] += 1
        if ncyc not in (0, 1, 3, 4): viol["{0,1,3,4}"] += 1
    print(f"    Moorhouse-Kontrolle (alle 4-Teilnetze): Verstöße {dict(viol) or 'keine'}", flush=True)
    out[-1]["moorhouse_verstoesse"] = dict(viol)

def main():
    T0 = time.time(); out = []
    for p in (7, 11, 13):
        G = {f"Z{p}": [[(a + b) % p for b in range(p)] for a in range(p)]}
        ghash = {canon_hash(*code_graph([(a, b, T[a][b]) for a in range(p) for b in range(p)], 3, p)): nm for nm, T in G.items()}
        aghash, _ = pfad_a.ag_4subnet_hashes(p)
        C, Q = cliques(p)
        nonlin = [c for c in C if any(a != b for a, b in c)]
        sizes = Counter(len(c) + 2 for c in nonlin)
        lin = [c for c in C if all(a == b for a, b in c)]
        print(f"p = {p}: {len(C)} maximale Cliquen, davon {len(nonlin)} mit nichtlinearer Abbildung; "
              f"Klassenzahlen (nichtlinear): {dict(sorted(sizes.items()))}; lineare maximale Clique: {[len(c) + 2 for c in lin]} Klassen  "
              f"[{time.time()-T0:.0f} s]", flush=True)
        kmax = max(sizes)
        # alle nichtlinearen inklusionsmaximalen Cliquen, je Klassenzahl bis auf Netzisomorphie
        # (die Größe p+1 ist AG(2,p) in anderer Koordinatisierung: S = {a*theta_{1,c}}; Kontrolle)
        for kk in sorted(sizes, reverse=True):
            reps = {}
            for c in nonlin:
                if len(c) + 2 != kk: continue
                w = net_words(sorted(c), p, Q)
                h = canon_hash(*code_graph(w, kk, p))
                reps.setdefault(h, (sorted(c), w))
            print(f" p = {p}, {kk} Klassen (inklusionsmaximale Cliquen): {len(reps)} Isomorphieklassen", flush=True)
            for h, (c, w) in sorted(reps.items()):
                analyse(f"p{p}/{kk}/{h[:10]} S={c}", w, p, ghash, aghash, out)
        # Kontrolle: desarguessches Netz mit kmax Klassen (S = lineare Abbildungen 1..kmax-2) und AG(2,p) bis 6 Klassen
        k2 = sorted(sizes)[0]
        Slin = [(a, a) for a in range(1, k2 - 1)]
        analyse(f"p{p}/desarg{k2} (Kontrolle)", net_words(Slin, p, Q), p, ghash, aghash, out)
    json.dump(out, open("evans.json", "w"), indent=0)
    print(f"[evans {time.time()-T0:.0f} s]")

if __name__ == "__main__":
    main()
