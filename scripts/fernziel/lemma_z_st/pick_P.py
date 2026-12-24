"""Waehlt delta Zentren in F_q^4 mit paarweisen Differenzen ausserhalb aller U_st (deterministisch)."""
import sys, random, wlift
def pick(q, d, seed):
    G = wlift.setup(q); rnd = random.Random(seed); N = len(G['pts'])
    P = [0]
    while len(P) < d:
        w = rnd.randrange(N)
        if all(all(cs[w] != cs[p] for cs in G['coset']) for p in P): P.append(w)
    return P
if __name__ == "__main__":
    print(','.join(map(str, pick(int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])))))
