#!/usr/bin/env python3
"""Zelle R1: CA(N;3,q+2,q) aus K-linearen Codes C <= L^n, K=F_s, L=F_{s^2}, q=s+1.

Nur Standardbibliothek. Aufruf:
  python3 scripts/fernziel/ideen/rang_mds_r1.py --out docs/fernziel/ideen/rang_mds_r1.txt \
      [--scratch DIR]
Konventionen (deterministisch):
  * F_{s^2} = F_{p^d}, d = 2m, s = p^m. Modulpolynom: erstes (lexikographisch nach
    Koeffizientenvektor (c_0..c_{d-1}) als Zahl zur Basis p aufsteigend) normiertes
    x^d + sum c_i x^i, fuer das x primitiv ist. Element = Integer-Code sum a_i p^i,
    g = x (primitiv), g^e hat Symbol e mod (s+1).
  * K = {0} u {g^(k(s+1))}.
  * Elementreihenfolge in L: 0, g^0, g^1, ...; xi_i = die ersten n-1 davon.
  * RANDOM: 4 Vektoren in L^n via random.Random(1000*s+seed).randrange(s^2), seed=1,2,3;
    Resampling bis K-unabhaengig (alle 4-Tupel-Kombinationen != 0).
"""
import argparse, hashlib, itertools, os, random, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SS = [2, 3, 4, 5, 7, 8, 9, 11, 13, 16]


def prime_power(s):
    for p in (2, 3, 5, 7, 11, 13):
        m, x = 0, s
        while x % p == 0:
            x //= p; m += 1
        if x == 1 and m > 0:
            return p, m
    raise ValueError(s)


class Field:
    def __init__(self, s):
        p, m = prime_power(s)
        self.s, self.p, self.d = s, p, 2 * m
        d = self.d
        self.size = p ** d
        self.N = self.size - 1
        for cnum in range(self.size):
            c = [(cnum // p ** i) % p for i in range(d)]
            if c[0] == 0:
                continue
            exp = self._try(c)
            if exp is not None:
                self.modpoly = c
                break
        else:
            raise RuntimeError("no primitive poly")
        self.exp = exp                      # exp[e] = Integer-Code von g^e
        self.log = {c: e for e, c in enumerate(exp)}
        self.add_t = [[self._add(a, b) for b in range(self.size)] for a in range(self.size)]
        self.neg_t = [next(b for b in range(self.size) if self.add_t[a][b] == 0) for a in range(self.size)]

    def _try(self, c):
        p, d = self.p, self.d
        v = [1] + [0] * (d - 1)
        seen, out = set(), []
        for _ in range(self.N):
            code = sum(v[i] * p ** i for i in range(d))
            if code in seen:
                return None
            seen.add(code); out.append(code)
            top = v[-1]
            v = [0] + v[:-1]
            # x^d = -sum c_i x^i
            v = [(v[i] - top * c[i]) % p for i in range(d)]
        code = sum(v[i] * p ** i for i in range(d))
        return out if code == 1 else None

    def _add(self, a, b):
        p, r = self.p, 0
        for i in range(self.d):
            r += (((a // p ** i) % p + (b // p ** i) % p) % p) * p ** i
        return r

    def add(self, a, b):
        return self.add_t[a][b]

    def mul(self, a, b):
        if a == 0 or b == 0:
            return 0
        return self.exp[(self.log[a] + self.log[b]) % self.N]

    def symbol(self, a):
        return self.log[a] % (self.s + 1)

    def kel(self):
        return [0] + [self.exp[k * (self.s + 1)] for k in range(self.s - 1)]

    def selftest(self):
        s, N = self.s, self.N
        assert len(set(self.exp)) == N and self.log[self.exp[0]] == 0 and self.exp[0] == 1
        sz = self.size
        for a in range(sz):
            assert self.add_t[a][0] == a and self.add_t[0][a] == a
            assert self.add_t[a][self.neg_t[a]] == 0
            if a:
                inv = self.exp[(-self.log[a]) % N]
                assert self.mul(a, inv) == 1
            for b in range(sz):
                assert self.add_t[a][b] == self.add_t[b][a]
                assert self.mul(a, b) == self.mul(b, a)
        cs = sorted(set([0, 1, sz - 1, sz // 2, 2 % sz, (7 * sz) // 11]))
        for a in range(sz):
            for b in range(sz):
                for c in cs:
                    assert self.add(self.add(a, b), c) == self.add(a, self.add(b, c))
                    assert self.mul(self.mul(a, b), c) == self.mul(a, self.mul(b, c))
                    assert self.mul(a, self.add(b, c)) == self.add(self.mul(a, b), self.mul(a, c))
        K = self.kel()
        assert len(set(K)) == s
        ks = set(K)
        for a in K:
            for b in K:
                assert self.add(a, b) in ks and self.mul(a, b) in ks
        return True


def build_array(F, basis, n, q):
    """Liefert (Menge der Woerter als Tupel, Zaehler projektive Codewoerter nach Nullstellen)."""
    s = F.s
    K = F.kel()
    Kl = [c for c in K if c]
    words = set()
    zc = {}
    nonzero_ok = True
    k = len(basis)
    # projektive Koeffizientenvektoren: erster nichtverschwindender Koeff = 1
    for lead in range(k):
        for rest in itertools.product(K, repeat=k - lead - 1):
            coef = (0,) * lead + (1,) + rest
            word = []
            for i in range(n):
                x = 0
                for cj, bv in zip(coef, basis):
                    if cj:
                        x = F.add(x, F.mul(cj, bv[i]))
                word.append(x)
            if not any(word):
                nonzero_ok = False
            syms = [None if x == 0 else F.symbol(x) for x in word]
            j = syms.count(None)
            zc[j] = zc.get(j, 0) + 1
            choices = [range(q) if t is None else (t,) for t in syms]
            for w in itertools.product(*choices):
                words.add(w)
    return words, zc, nonzero_ok


def mds_basis(F, n):
    g = F.exp[1]
    els = [0] + [F.exp[e] for e in range(n - 2)]   # xi_1..xi_{n-1}
    assert len(els) == n - 1 and len(set(els)) == n - 1
    one = 1
    return [
        [one] * (n - 1) + [0],
        [g] * (n - 1) + [0],
        els + [one],
        [F.mul(g, x) for x in els] + [g],
    ]


def random_basis(F, n, s, seed):
    rng = random.Random(1000 * s + seed)
    while True:
        b = [[rng.randrange(F.size) for _ in range(n)] for _ in range(4)]
        # Unabhaengigkeit pruefen
        if indep(F, b, n):
            return b


def indep(F, basis, n):
    K = F.kel()
    for coef in itertools.product(K, repeat=len(basis)):
        if not any(coef):
            continue
        ok = False
        for i in range(n):
            x = 0
            for cj, bv in zip(coef, basis):
                if cj:
                    x = F.add(x, F.mul(cj, bv[i]))
            if x:
                ok = True; break
        if not ok:
            return False
    return True


def write_array(path, words):
    rows = sorted(words)
    with open(path, "w") as f:
        for r in rows:
            f.write(" ".join(map(str, r)) + "\n")
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def run_verifiers(path, q):
    r1 = subprocess.run([str(ROOT / "verifiers/ca_verify"), str(path), "3", str(q), "2"],
                        capture_output=True, text=True).returncode
    r2 = subprocess.run([sys.executable, str(ROOT / "verifiers/verify_independent.py"), str(path), "3", str(q)],
                        capture_output=True, text=True).returncode
    return r1, r2


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--scratch", default="/tmp/claude-0/s/276591524752/scratchpad/rang_mds_r1")
    a = ap.parse_args()
    scratch = Path(a.scratch)
    scratch.mkdir(parents=True, exist_ok=True)
    L = []
    P = L.append
    P("R1: t=3, n=q+2, q=s+1; A(C) fuer K-lineare Codes C <= L^n, K=F_s, L=F_{s^2}, dim_K C = 4")
    P("Spalten Tabelle: s | q | n | Variante/Seed | N | q^3 | 2q^3-q^2 | N==2q^3-q^2 | (N-q^3)/q^2 | proj. Codewoerter nach #Nullkoordinaten {j:Anzahl}")
    P("")
    ver = []
    arrays = {}
    for s in SS:
        F = Field(s)
        F.selftest()
        q, n = s + 1, s + 3
        P(f"# s={s}: F_{{{s*s}}} = F_{F.p}^{F.d}, Modulpolynom Koeff c_0..c_{F.d-1} = {F.modpoly} (x primitiv)")
        variants = [("MDS", mds_basis(F, n))] + [(f"RANDOM{sd}", random_basis(F, n, s, sd)) for sd in (1, 2, 3)]
        for name, basis in variants:
            assert indep(F, basis, n) if name != "MDS" else True
            words, zc, ok = build_array(F, basis, n, q)
            assert ok
            N = len(words)
            tot = sum(zc.values())
            assert tot == (s ** 4 - 1) // (s - 1)
            pred = 2 * q ** 3 - q * q
            diff = N - q ** 3
            num = diff * 1000
            sgn = "-" if num < 0 else ""
            num = abs(num)
            frac = (2 * num + q * q) // (2 * q * q)   # gerundet auf 3 Stellen
            dec = f"{sgn}{frac // 1000}.{frac % 1000:03d}"
            zs = "{" + ", ".join(f"{j}:{zc[j]}" for j in sorted(zc)) + "}"
            P(f"{s} | {q} | {n} | {name} | {N} | {q**3} | {pred} | {'ja' if N == pred else 'nein'} | {dec} | {zs}")
            if name == "MDS" or (name == "RANDOM1" and s <= 9):
                fp = scratch / f"s{s}_{name}.txt"
                sha = write_array(fp, words)
                r1, r2 = run_verifiers(fp, q)
                ver.append((s, q, name, N, sha, r1, r2))
                if s == 4 and name == "MDS":
                    arrays["neg"] = (words, q)
    P("")
    P("# Verifikation t=3 (ca_verify FILE 3 q 2 | verify_independent.py FILE 3 q); Exit 0 = Abdeckung vollstaendig")
    P("s | q | Variante | N | sha256(Arraydatei, Zeilen lex. sortiert, Symbole mit Leerzeichen) | exit ca_verify | exit verify_independent")
    for s, q, name, N, sha, r1, r2 in ver:
        P(f"{s} | {q} | {name} | {N} | {sha} | {r1} | {r2}")
    words, q = arrays["neg"]
    first = min(words)
    neg = {w for w in words if w[:3] != first[:3]}
    fp = scratch / "neg_s4_MDS.txt"
    sha = write_array(fp, neg)
    r1, r2 = run_verifiers(fp, q)
    P("")
    P("# Negativkontrolle s=4 MDS: alle Zeilen mit gleichen ersten 3 Symbolen wie die lexikographisch erste Zeile geloescht")
    P(f"N={len(neg)} (entfernt: {len(words) - len(neg)}) | sha256={sha} | exit ca_verify={r1} | exit verify_independent={r2} (erwartet 1 und 1)")
    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    Path(a.out).write_text("\n".join(L) + "\n")


if __name__ == "__main__":
    main()
