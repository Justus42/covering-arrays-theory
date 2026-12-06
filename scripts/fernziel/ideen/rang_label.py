#!/usr/bin/env python3
"""Rank construction with repeated labels (cell R2: t=q-1, r=3, n=q+2, D=q+4).

Usage:
  python3 scripts/fernziel/ideen/rang_label.py --part formel --out PATH
  python3 scripts/fernziel/ideen/rang_label.py --part bau    --out PATH

Python 3.13 stdlib only; the 'bau' part compiles a small C helper with gcc
into the scratch directory (see SCRATCH).  Output is deterministic.
"""
import argparse
import hashlib
import os
import random
import re
import subprocess
import sys

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
SCRATCH = "/tmp/claude-0/s/276591524752/scratchpad/rang_label"
VER_DIR = os.path.join(REPO, "verifiers")


# ---------------------------------------------------------------- formel ----
def prime_power(n):
    """Return (p, e) if n = p^e (n >= 2), else None."""
    if n < 2:
        return None
    for p in range(2, n + 1):
        if n % p == 0:
            m = n
            e = 0
            while m % p == 0:
                m //= p
                e += 1
            return (p, e) if m == 1 else None
    return None


def prod_ratio(s, h_lo, h_hi):
    """prod_{h=h_lo}^{h_hi} (1 - s^-h) as exact (num, den)."""
    num = 1
    expo = 0
    for h in range(h_lo, h_hi + 1):
        num *= s ** h - 1
        expo += h
    return num, s ** expo


def B_value(q, s, t, r):
    """floor(q^n * (1 - prod_{h=r}^{t+2r-1}(1 - s^-h)))."""
    n = t + r
    num, den = prod_ratio(s, r, t + 2 * r - 1)
    return (q ** n * (den - num)) // den


def dec6(num, den):
    """Truncate num/den to 6 decimals (toward zero), integer arithmetic."""
    sign = "-" if (num < 0) != (den < 0) and num != 0 else ""
    a, b = abs(num), abs(den)
    v = a * 10 ** 6 // b
    return "%s%d.%06d" % (sign, v // 10 ** 6, v % 10 ** 6)


def isqrt_exact(n):
    m = int(n ** 0.5)
    while m * m > n:
        m -= 1
    while (m + 1) * (m + 1) <= n:
        m += 1
    return m


def part_formel():
    out = []
    P = out.append
    P("# rang_label_formel: exakte Auswertung B(q,s,t,r) = floor(q^n * (1 - prod_{h=r}^{t+2r-1}(1 - s^-h)))")
    P("# Zelle R2: t = q-1, r = 3, n = q+2, D = q+4; s = groesste Primzahlpotenz <= q-1, g = q-1-s")
    P("# Spalten: q | s | g | 3g+4 | x_B/q^(q-2) (6 Stellen, abgeschnitten) | m bei q=m^2 (sonst -) | x_PG2/q^(q-2) bei q=s2^2+s2+1 (sonst -)")
    P("# x_B = B - q^(q-1); x_PG2 = floor(q^(q+2) * (1 - prod_{h=6}^{q+7}(1 - s2^-h))) - q^(q-1)")
    P("# Alle Werte exakte Ganzzahlarithmetik; Dezimalwerte nur als abgeschnittene Darstellung exakter Brueche.")
    P("")
    pps = [n for n in range(2, 200) if prime_power(n)]
    pg2 = {}
    for s2 in pps:
        qq = s2 * s2 + s2 + 1
        if qq <= 200:
            pg2[qq] = s2
    rows = []
    violations = 0
    viol_list = []
    for q in range(3, 201):
        cand = [x for x in pps if x <= q - 1]
        s = cand[-1]
        g = q - 1 - s
        t = q - 1
        B = B_value(q, s, t, 3)
        xB = B - q ** (q - 1)
        scale = q ** (q - 2)
        c5 = dec6(xB, scale)
        # min check
        bmin = min(B_value(q, sp, t, 3) for sp in cand)
        if B != bmin:
            violations += 1
            viol_list.append(q)
        m = isqrt_exact(q)
        msq = str(m) if m * m == q else "-"
        if q in pg2:
            s2 = pg2[q]
            num, den = prod_ratio(s2, 6, q + 7)
            xp = (q ** (q + 2) * (den - num)) // den - q ** (q - 1)
            c7 = dec6(xp, scale)
        else:
            c7 = "-"
        P("%d | %d | %d | %d | %s | %s | %s" % (q, s, g, 3 * g + 4, c5, msq, c7))
        rows.append((q, s, g, xB, scale, m if m * m == q else None))
    P("")
    P("# Pruefung: groesstes s <= q-1 liefert kleinstes B unter allen Primzahlpotenzen s' <= q-1 "
      "(q = 3..200): Verletzungen = %d%s" % (violations, "" if not viol_list else " bei q = " + ",".join(map(str, viol_list))))
    P("")
    P("# Zusammenfassung")
    g0 = [r[0] for r in rows if r[2] == 0]
    g1 = [r[0] for r in rows if r[2] == 1]
    gmax = max(r[2] for r in rows)
    gm_at = [r[0] for r in rows if r[2] == gmax]
    P("# g = 0 (%d Werte): q = %s" % (len(g0), ",".join(map(str, g0))))
    P("# g = 1 (%d Werte): q = %s" % (len(g1), ",".join(map(str, g1))))
    P("# max g = %d bei q = %s" % (gmax, ",".join(map(str, gm_at))))
    lt, ge = [], []
    for q, s, g, xB, scale, m in rows:
        if m is not None:
            # x_B/q^(q-2) < m  <=>  xB < m*scale
            (lt if xB < m * scale else ge).append(q)
    P("# Quadrate q = m^2: x_B/q^(q-2) < sqrt(q) = m bei q = %s" % (",".join(map(str, lt)) or "-"))
    P("# Quadrate q = m^2: x_B/q^(q-2) >= sqrt(q) = m bei q = %s" % (",".join(map(str, ge)) or "-"))
    return "\n".join(out) + "\n"


# ------------------------------------------------------------------- bau ----
def field_tables(s):
    if s in (2, 3, 5):
        add = [[(a + b) % s for b in range(s)] for a in range(s)]
        mul = [[(a * b) % s for b in range(s)] for a in range(s)]
        neg = [(-a) % s for a in range(s)]
    elif s == 4:
        # element a = a0 + 2*a1  <->  a0 + a1*z, z^2 = z + 1
        add = [[a ^ b for b in range(4)] for a in range(4)]

        def m4(a, b):
            a0, a1, b0, b1 = a & 1, a >> 1, b & 1, b >> 1
            c0 = a0 * b0
            c1 = a0 * b1 + a1 * b0
            c2 = a1 * b1  # z^2 = z + 1
            c0 += c2
            c1 += c2
            return (c0 & 1) | ((c1 & 1) << 1)
        mul = [[m4(a, b) for b in range(4)] for a in range(4)]
        neg = list(range(4))
    else:
        raise ValueError(s)
    inv = [0] * s
    for a in range(1, s):
        for b in range(1, s):
            if mul[a][b] == 1:
                inv[a] = b
    return add, mul, neg, inv


C_SRC = r"""
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned char u8;
static int s, q, t, n, D;
static u8 ADD[8][8], MUL[8][8], NEG[8], INV[8];
static u8 VEC[16][8][16];
typedef struct { u8 b[16][16]; int piv[16]; int r; } Basis;
static Basis BS[18];
static int row[16];
static long long N;
static FILE *fo;
static void emit(int d) {
    if (d == n) {
        char buf[64]; int p = 0;
        for (int i = 0; i < n; i++) { if (i) buf[p++] = ' '; buf[p++] = '0' + row[i]; }
        buf[p++] = '\n';
        fwrite(buf, 1, p, fo); N++; return;
    }
    for (int x = 0; x < q; x++) { row[d] = x; emit(d + 1); }
}
static void rec(int d) {
    Basis *b = &BS[d];
    u8 red[8][16]; int dep[8];
    for (int p = 0; p <= s; p++) {
        memcpy(red[p], VEC[d][p], D);
        for (int l = 0; l < b->r; l++) {
            u8 c = red[p][b->piv[l]];
            if (c) { u8 m = NEG[c]; for (int j = 0; j < D; j++) red[p][j] = ADD[red[p][j]][MUL[m][b->b[l][j]]]; }
        }
        int pv = -1; for (int j = 0; j < D; j++) if (red[p][j]) { pv = j; break; }
        if (pv < 0) dep[p] = 1;
        else { dep[p] = 0; u8 iv = INV[red[p][pv]]; for (int j = 0; j < D; j++) red[p][j] = MUL[iv][red[p][j]]; red[p][15] = 0; }
        if (!dep[p]) { /* store pivot in spare slot */ }
    }
    int pivs[8];
    for (int p = 0; p <= s; p++) { pivs[p] = -1; if (!dep[p]) for (int j = 0; j < D; j++) if (red[p][j]) { pivs[p] = j; break; } }
    for (int j = 0; j < q; j++) {
        int p = j % (s + 1);
        row[d] = j;
        if (dep[p]) emit(d + 1);
        else if (d + 1 < n) {
            Basis *nb = &BS[d + 1];
            memcpy(nb, b, sizeof(Basis));
            memcpy(nb->b[nb->r], red[p], 16);
            nb->piv[nb->r] = pivs[p]; nb->r++;
            rec(d + 1);
        }
    }
}
int main(int argc, char **argv) {
    FILE *fi = fopen(argv[1], "r");
    int x;
    if (fscanf(fi, "%d %d %d %d %d", &s, &q, &t, &n, &D) != 5) return 2;
    for (int a = 0; a < s; a++) for (int c = 0; c < s; c++) { fscanf(fi, "%d", &x); ADD[a][c] = x; }
    for (int a = 0; a < s; a++) for (int c = 0; c < s; c++) { fscanf(fi, "%d", &x); MUL[a][c] = x; }
    for (int a = 0; a < s; a++) { fscanf(fi, "%d", &x); NEG[a] = x; }
    for (int a = 0; a < s; a++) { fscanf(fi, "%d", &x); INV[a] = x; }
    for (int i = 0; i < n; i++) for (int p = 0; p <= s; p++) for (int j = 0; j < D; j++) { fscanf(fi, "%d", &x); VEC[i][p][j] = x; }
    fclose(fi);
    fo = fopen(argv[2], "w");
    memset(&BS[0], 0, sizeof(Basis));
    rec(0);
    fclose(fo);
    printf("%lld\n", N);
    return 0;
}
"""


def build_helper():
    os.makedirs(SCRATCH, exist_ok=True)
    src = os.path.join(SCRATCH, "enum.c")
    exe = os.path.join(SCRATCH, "enum_helper")
    with open(src, "w") as f:
        f.write(C_SRC)
    subprocess.run(["gcc", "-O2", "-w", "-o", exe, src], check=True)
    return exe


def make_T(q, s, seed):
    """Draw order: for column i=0..n-1, for row d=0..D-1, for col c=0..1:
    rng.randrange(s) -> entry T_i[d][c]."""
    n, D = q + 2, q + 4
    rng = random.Random(seed)
    T = []
    for i in range(n):
        M = [[rng.randrange(s) for c in range(2)] for d in range(D)]
        T.append(M)
    return T


def point_vectors(T, s, mul, add):
    """vec[i][p]: T_i u_P; point p<s is (1,p), point s is (0,1)."""
    vecs = []
    for M in T:
        per = []
        for p in range(s + 1):
            if p < s:
                v = [add[M[d][0]][mul[M[d][1]][p]] for d in range(len(M))]
            else:
                v = [M[d][1] for d in range(len(M))]
            per.append(v)
        vecs.append(per)
    return vecs


def build_array(exe, q, s, seed, path):
    t, n, D = q - 1, q + 2, q + 4
    add, mul, neg, inv = field_tables(s)
    T = make_T(q, s, seed)
    vecs = point_vectors(T, s, mul, add)
    inp = os.path.join(SCRATCH, "in_%d_%d_%d.txt" % (q, s, seed))
    with open(inp, "w") as f:
        f.write("%d %d %d %d %d\n" % (s, q, t, n, D))
        for tab in (add, mul):
            for r in tab:
                f.write(" ".join(map(str, r)) + "\n")
        f.write(" ".join(map(str, neg)) + "\n")
        f.write(" ".join(map(str, inv)) + "\n")
        for i in range(n):
            for p in range(s + 1):
                f.write(" ".join(map(str, vecs[i][p])) + "\n")
    r = subprocess.run([exe, inp, path], check=True, capture_output=True, text=True)
    return int(r.stdout.strip())


def sha_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def strip_elapsed(txt):
    return re.sub(r"\s*\[elapsed: [^\]]*\]", "", txt.strip().splitlines()[0] if txt.strip() else "")


def run_ca_verify(path, t, q):
    r = subprocess.run([os.path.join(VER_DIR, "ca_verify"), path, str(t), str(q), "2"],
                       capture_output=True, text=True)
    line = r.stdout.strip().splitlines()[0] if r.stdout.strip() else "(no stdout)"
    return r.returncode, line


def run_indep(path, t, q):
    r = subprocess.run([sys.executable, "-I", os.path.join(VER_DIR, "verify_independent.py"), path, str(t), str(q)],
                       capture_output=True, text=True)
    txt = r.stdout if r.stdout.strip() else r.stderr
    return r.returncode, strip_elapsed(txt)


def dec3(num, den):
    v = num * 1000 // den
    return "%d.%03d" % (v // 1000, v % 1000)


def part_bau():
    exe = build_helper()
    cells = [(4, 2), (4, 3), (5, 2), (5, 3), (5, 4), (6, 4), (6, 5), (7, 4), (7, 5)]
    seeds_small = [1, 2, 3]
    seeds_big = [1]
    out = []
    P = out.append
    P("# rang_label_bau: konkrete Arrays A = {a in Q^n : T_i u_{pi(a_i)} linear abhaengig in K^D}, Zelle R2")
    P("# t = q-1, r = 3, n = q+2, D = q+4; pi(j) = Punkt Nr. (j mod (s+1)); Punkt a<s = (1,a), Punkt s = (0,1)")
    P("# F_s: s in {2,3,5} Restklassen mod s; F_4 = F_2[z]/(z^2+z+1), Element a = a0 + 2*a1 <-> a0 + a1*z")
    P("# T aus random.Random(seed): fuer i = 0..n-1, fuer Zeile d = 0..D-1, fuer Spalte c = 0..1: T_i[d][c] = rng.randrange(s)")
    P("# Punktvektor T_i u_(1,a) = Spalte0 + a*Spalte1 (in F_s), T_i u_(0,1) = Spalte1")
    P("# Seeds: q <= 6: 1,2,3; (7,4),(7,5): 1.  Zeilen lexikographisch, Symbole 0..q-1.")
    P("# E = q^n * p(s) (3 Stellen, abgeschnitten), p(s) = 1 - prod_{h=3}^{q+4}(1 - s^-h); B = floor(E); x = N - q^t")
    P("# Verifier: ./verifiers/ca_verify FILE t q 2 ; verifiers/verify_independent.py FILE t q  (Exit 0 = verifiziert)")
    P("# Negativkontrolle (erster Seed je Zelle): alle Zeilen entfernt, die in den ersten t Spalten mit Zeile 1 uebereinstimmen")
    P("# Spalten: q|s|g|seed|N|q^t|x|E|A| dezimal|B|N<=B?|sha256(Array)|ca_verify exit|verify_independent exit|Negativkontrolle exits (ca_verify,indep)")
    P("")
    table = []
    details = []
    for q, s in cells:
        t, n = q - 1, q + 2
        num, den = prod_ratio(s, 3, q + 4)
        Bnum = q ** n * (den - num)
        E = dec3(Bnum, den)
        B = Bnum // den
        g = q - 1 - s
        seeds = seeds_small if q <= 6 else seeds_big
        for seed in seeds:
            path = os.path.join(SCRATCH, "A_q%d_s%d_seed%d.txt" % (q, s, seed))
            N = build_array(exe, q, s, seed, path)
            sha = sha_file(path)
            rc1, l1 = run_ca_verify(path, t, q)
            rc2, l2 = run_indep(path, t, q)
            neg = "-"
            if seed == seeds[0]:
                with open(path) as f:
                    lines = f.read().split("\n")[:-1]
                first = lines[0].split()[:t]
                keep = [ln for ln in lines if ln.split()[:t] != first]
                npath = os.path.join(SCRATCH, "Aneg_q%d_s%d.txt" % (q, s))
                with open(npath, "w") as f:
                    f.write("".join(ln + "\n" for ln in keep))
                nrc1, nl1 = run_ca_verify(npath, t, q)
                nrc2, nl2 = run_indep(npath, t, q)
                neg = "%d,%d" % (nrc1, nrc2)
                details.append("# neg q=%d s=%d: rows %d -> %d; ca_verify: %s | indep: %s" % (q, s, len(lines), len(keep), nl1, nl2))
            table.append("%d|%d|%d|%d|%d|%d|%d|%s|%d|%s|%s|%d|%d|%s" % (
                q, s, g, seed, N, q ** t, N - q ** t, E, B, "ja" if N <= B else "nein", sha, rc1, rc2, neg))
            details.append("# ver q=%d s=%d seed=%d: ca_verify: %s | indep: %s" % (q, s, seed, l1, l2))
    for ln in table:
        P(ln)
    P("")
    for ln in details:
        P(ln)
    return "\n".join(out) + "\n"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--part", choices=["formel", "bau"], required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    txt = part_formel() if a.part == "formel" else part_bau()
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    with open(a.out, "w") as f:
        f.write(txt)


if __name__ == "__main__":
    main()
