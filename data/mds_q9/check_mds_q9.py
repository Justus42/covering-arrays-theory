#!/usr/bin/env python3
"""Schlanker, unabhängiger Prüfer für den Datensatz data/mds_q9 (MDS-Codes über einem 9-Alphabet, d >= 5).

Nur Python-Standardbibliothek; keine Verbindung zu den Suchprogrammen (scripts/fernziel/...), kein nauty.
Aufruf:  python3 check_mds_q9.py [Datenverzeichnis]      (Standard: Verzeichnis dieser Datei)

Was geprüft wird (je Klasse aus classes.json):
 P1 Datei: SHA-256 der entpackten Wortliste wie angegeben; Format (n Zahlen 0..8 je Zeile).
 P2 Parameter: genau 9^k paarweise verschiedene Wörter der Länge n.
 P3 MDS: jede Projektion auf k Spalten ist bijektiv (äquivalent: d = n-k+1, OA(9^k; k, n, 9) vom Index 1).
 P4 Linear (Status "linear"): die Wörter bilden selbst einen GF(9)-Unterraum der Dimension k
    (Kodierung s = a + 3b <-> a + b*i, i^2 = -1). Additiv (Status "linear" oder "additiv"): GF(3)-Unterraum.
 P5 Nicht additiv (Status "nicht additiv"): Zertifikat = Folge von Verkürzungen/Punktierungen und zwei Wörter des
    abgeleiteten Codes mit verschiedener lokaler Invariante L. Ein additiver Code hat eine auf den Wörtern transitive
    Gruppe spaltentreuer Automorphismen (Translationen); Verkürzungen und Punktierungen additiver Codes sind
    (nach Translation) additiv; L ist unter Äquivalenz invariant. Also widerlegt ein solches Paar die Additivität.
    Nicht additiv => nicht linear.
 P6 Nicht linear bei additiven Klassen: Zertifikat = Verkürzungen bis zu einem Netz (k = 2), das eine Nebenklasse
    eines GF(3)-Unterraums ist und dessen Invariante G bei keinem der desarguesschen Netze vorkommt. Der Prüfer
    zählt dazu alle m-Teilmengen von PG(1,9) auf (jeder lineare [m,2,m-1]_9-Code ist bis auf Monomialäquivalenz
    durch m Punkte von PG(1,9) gegeben; Verkürzungen linearer Codes sind nach Translation linear).
 P7 Paarweise Nichtäquivalenz innerhalb jeder Zelle (n, k): je Paar verschiedener Additivitätsstatus (P4/P5)
    oder verschiedene Invariante G. G = Multimenge {L(x) : x in C}; bei additiven Codes (P4) ist L konstant
    (Transitivität), dort wird L nur am ersten Wort berechnet. Bei nicht additiven Codes mit mehr als 729 Wörtern
    wird G nicht berechnet; sie sind in ihrer Zelle die einzige nicht additive Klasse (wird geprüft).
 P8 Die gespeicherten Werte (Invariante, Status, Zellenzahlen) stimmen mit der Neuberechnung überein.

Was NICHT geprüft wird: Vollständigkeit der Liste (dass es keine weiteren Klassen gibt), |Aut|, die Herkunftsangaben
(Verkürzungs-/Punktierungsbeziehungen), die Gleichheit mit den Traces-Hashes der Tabelle, und dass zwei
gleichbenannte Objekte der Literatur äquivalent sind.

Lokale Invariante L(x) (x Codewort): Für eine (k-1)-Spaltenmenge T sei N_T die Menge der 9 Wörter, die mit x auf T
übereinstimmen (x eingeschlossen). Für T != T' und e != f außerhalb von T u T' ist u -> (Wort in N_T' mit gleichem
Symbol in Spalte e) -> (Wort in N_T mit gleichem Symbol in Spalte f) eine Permutation von N_T mit Fixpunkt x
(Schleife über zwei "Geraden"; im linearen Fall eine Streckung, deren Ordnung vom Doppelverhältnis abhängt).
L(x) = Multimenge über T der Multimenge {(Zyklentyp(p), Vielfachheit(p))} der verschiedenen Schleifenpermutationen p.
Alles ist unter Spaltenpermutationen und Symbolpermutationen je Spalte invariant."""
import sys, os, json, gzip, hashlib, itertools
from collections import Counter

Q = 9

# ---------------- GF(9) = GF(3)[i], i^2 = -1; Symbol s = a + 3b <-> a + b i
def gadd(s, t): return (s % 3 + t % 3) % 3 + 3 * ((s // 3 + t // 3) % 3)
def gmul(s, t):
    a, b, c, d = s % 3, s // 3, t % 3, t // 3
    return (a * c - b * d) % 3 + 3 * ((a * d + b * c) % 3)
def gpow(s, e):
    r = 1
    for _ in range(e): r = gmul(r, s)
    return r
def vadd(u, v): return tuple(gadd(a, b) for a, b in zip(u, v))
def vmul(c, u): return tuple(gmul(c, a) for a in u)

# ---------------- Laden
def load(path):
    with gzip.open(path, "rb") as f: raw = f.read()
    W = [tuple(map(int, l.split())) for l in raw.decode().splitlines()]
    return raw, W

# ---------------- P3: MDS
def is_mds(W, n, k):
    cols = list(zip(*W))
    return all(len(set(zip(*[cols[i] for i in S]))) == len(W) for S in itertools.combinations(range(n), k))

# ---------------- P4: Unterraum über GF(9) (Skalare 0..8) bzw. GF(3) (Skalare 0, 1, 2)
def is_subspace(W, scalars, dim, base):
    Wset = set(W); zero = (0,) * len(W[0])
    if zero not in Wset: return False
    span, basis = {zero}, 0
    for w in W:
        if w in span: continue
        basis += 1
        span = {vadd(s, vmul(c, w)) for s in span for c in scalars}
        if not span <= Wset: return False
    return basis == dim and span == Wset
def is_linear(W, k): return is_subspace(W, range(9), k, 9)
def is_additive(W, k): return is_subspace(W, (0, 1, 2), 2 * k, 3)
def translate(W):
    """Verschiebt einen Code so, dass sein erstes Wort (lexikographisch kleinstes) das Nullwort wird."""
    x0 = min(W); m = tuple(gmul(2, a) for a in x0)
    return sorted(vadd(w, m) for w in W)

# ---------------- Ableitungen: "S c s" Verkürzen (Spalte c, Symbol s), "P c" Punktieren
def derive(W, ops):
    for op in ops:
        f = op.split()
        c = int(f[1])
        if f[0] == "S": W = [w[:c] + w[c + 1:] for w in W if w[c] == int(f[2])]
        elif f[0] == "P": W = [w[:c] + w[c + 1:] for w in W]
        else: raise ValueError(op)
    return sorted(W)

# ---------------- Invariante
def cycle_type(p):
    seen, t = [False] * len(p), []
    for i in range(len(p)):
        if not seen[i]:
            l, j = 0, i
            while not seen[j]: seen[j] = True; j = p[j]; l += 1
            t.append(l)
    return tuple(sorted(t))

def local_inv(W, n, k, x):
    N = {}
    for w in W:
        A = tuple(i for i in range(n) if w[i] == x[i])
        if len(A) == k - 1: N.setdefault(A, []).append(w)
    for T in N: N[T] = sorted(N[T] + [x])
    idx = {T: {(e, u[e]): u for u in N[T] for e in range(n) if e not in T} for T in N}
    out = []
    for T in sorted(N):
        L = N[T]; pos = {u: i for i, u in enumerate(L)}; perms = Counter()
        for T2 in N:
            if T2 == T: continue
            free = [e for e in range(n) if e not in T and e not in T2]
            for e in free:
                img = [idx[T2][(e, u[e])] for u in L]
                for f in free:
                    if f != e: perms[tuple(pos[idx[T][(f, v[f])]] for v in img)] += 1
        out.append(tuple(sorted(Counter((cycle_type(p), m) for p, m in perms.items()).items())))
    return tuple(sorted(Counter(out).items()))

def global_inv(W, n, k, transitive):
    if transitive: cnt = Counter({local_inv(W, n, k, W[0]): len(W)})
    else: cnt = Counter(local_inv(W, n, k, x) for x in W)
    return hashlib.sha256(repr(sorted(cnt.items())).encode()).hexdigest()[:24]

# ---------------- desarguessche Netze: m Punkte von PG(1,9) als Spalten einer 2 x m-Erzeugermatrix
PG1 = [(1, t) for t in range(9)] + [(0, 1)]
_desarg = {}
def desarg_invariants(m):
    if m not in _desarg:
        S = set()
        for pts in itertools.combinations(PG1, m):
            W = sorted(tuple(gadd(gmul(u, p[0]), gmul(v, p[1])) for p in pts) for u in range(9) for v in range(9))
            S.add(global_inv(W, m, 2, True))
        _desarg[m] = S
    return _desarg[m]

# ---------------- Hauptprogramm
def main(d):
    meta = json.load(open(os.path.join(d, "classes.json")))
    fails = []
    def check(ok, cid, what):
        if not ok: fails.append(f"{cid}: {what}")
        return ok
    res = {}
    for e in meta:
        cid, n, k = e["id"], e["n"], e["k"]
        raw, W = load(os.path.join(d, e["file"]))
        check(hashlib.sha256(raw).hexdigest() == e["sha256_words"], cid, "SHA-256")
        ok2 = (e["N"] == Q ** k and e["d"] == n - k + 1 and len(W) == Q ** k and len(set(W)) == len(W)
               and all(len(w) == n and all(0 <= s < Q for s in w) for w in W))
        check(ok2, cid, "Parameter/Format")
        mds = check(ok2 and is_mds(W, n, k), cid, "MDS")
        lin = is_linear(W, k); add = lin or is_additive(W, k)
        if e["status"] == "linear": check(lin, cid, "nicht als GF(9)-Unterraum gegeben")
        if e["status"] == "additiv": check(add and not lin, cid, "nicht als GF(3)-Unterraum gegeben")
        nonadd = False
        if e["status"] == "nicht additiv":
            c = e["cert_nonadditive"]; V = derive(W, c["ops"])
            nn = n - len(c["ops"]); kk = k - sum(op.startswith("S") for op in c["ops"])
            i, j = c["words"]
            nonadd = check(local_inv(V, nn, kk, V[i]) != local_inv(V, nn, kk, V[j]), cid, "Zertifikat nicht additiv")
        nonlin_ok = None
        if e["status"] == "additiv":
            c = e["cert_nonlinear"]; V = derive(W, c["ops"]); m = n - len(c["ops"])
            V = translate(V)
            nonlin_ok = check(len(c["ops"]) == k - 2 and all(o.startswith("S") for o in c["ops"])
                              and is_additive(V, 2) and global_inv(V, m, 2, True) not in desarg_invariants(m),
                              cid, "Zertifikat nicht linear")
        G = global_inv(W, n, k, True) if add else (global_inv(W, n, k, False) if len(W) <= 729 else None)
        check(G == e["invariant"], cid, f"Invariante {G} != {e['invariant']}")
        certified = mds and ((e["status"] == "linear" and lin) or (e["status"] == "additiv" and add and nonlin_ok)
                             or (e["status"] == "nicht additiv" and nonadd))
        res[cid] = (n, k, e["status"], G, certified)
        print(f"  {cid}  ({n:>2}, 9^{k}, {n-k+1})  {e['status']:<14} MDS {'ok' if mds else 'FEHLER'}  "
              f"Status {'belegt' if certified else 'NICHT belegt'}  G={G or '-'}", flush=True)
    # P7: Nichtäquivalenz in jeder Zelle
    cells = {}
    for cid, (n, k, st, G, cert) in res.items(): cells.setdefault((n, k), []).append((cid, st != "nicht additiv", G, cert))
    print("\nZellen (Klassen / linear / additiv), Nichtäquivalenz:")
    for (n, k), L in sorted(cells.items()):
        sep = all(a[3] and b[3] and (a[1] != b[1] or (a[2] is not None and b[2] is not None and a[2] != b[2]))
                  for a, b in itertools.combinations(L, 2))
        check(sep, f"Zelle ({n},{k})", "nicht paarweise getrennt")
        nl = sum(res[c][2] == "linear" for c, *_ in L); na = sum(a for _, a, _, _ in L)
        print(f"  ({n:>2}, 9^{k}, {n-k+1}): {len(L):>3} / {nl} / {na}  paarweise nicht äquivalent: {'ja' if sep else 'NEIN'}")
    print(f"\nKlassen: {len(res)}; Fehler: {len(fails)}")
    for f in fails: print("  FEHLER", f)
    print("ERGEBNIS:", "BESTANDEN" if not fails else "NICHT BESTANDEN")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))))
