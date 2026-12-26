// pv5_drat.c - Emit DIMACS CNF (additive MDS code encoding with sequential-counter
// AtMost2 constraints) AND a DRAT UNSAT proof directly from the exact backtracking
// tree of pv5_direct for any non-regular (spread class, line orbit) of PG(5,p).
//
// Variables (1-indexed):
//   x[k, c]  : for k in 3..q-1 and c in D0[k] (domain surviving fixed C_0=0,C_1=0,C_2=I)
//   z[r,x,k] : for r in 0..R-1, x in 0..q-1, k in 0..q-1 (only created if needed? No, clean array)
//   s1[r,x,t], s2[r,x,t] : sequential counter vars for AtMost2 on k in 0..q-1
//
// Wait: C_0=0, C_1=0, C_2=I are enforced as unit clauses on z[r, x_hit(r,k,C_k), k] (for k=0,1,2)
// and we just enforce AtMost2 on k=0..q-1 with fixed hits folded into the initial counter!
// Even cleaner: count fixed_hits = #{k in {0,1,2} : x_hit(r,k,C_k) == x}.
//   - If fixed_hits >= 3: trivially UNSAT (empty clause).
//   - If fixed_hits == 2: unit clause ~z[r,x,k] for all k >= 3 (no x[k,c] hitting (r,x) allowed).
//   - If fixed_hits == 1: AtMost1 on {z[r,x,k] : k >= 3}.
//   - If fixed_hits == 0: AtMost2 on {z[r,x,k] : k >= 3}.
//
// Every backtracking return at node (path = l_1, ..., l_d) emits the single RUP clause
//   -l_1  -l_2  ...  -l_d  0
// because every excluded value c of `best` is killed by unit propagation from the path
// through the sequential counter! (At the root d=0, emits the empty clause "0".)
//
// Usage: ./pv5_drat <classes.txt> <cls_id> <orb_idx> <out.cnf> <out.drat>
//
// (c) 2026 Helium / covering-arrays-theory (std C only)
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

#define MAXP 5
#define MAXQ (MAXP*MAXP)
#define MAXC (MAXQ+1)
#define MAXM (MAXQ*MAXQ)
#define MAXW ((MAXM+63)/64)
#define MAXR ((MAXP+1)*MAXQ)

static int p, q, nm, nw, R;
static int inv_tab[MAXP];
static uint16_t mat_add[MAXM][MAXM], mat_sub[MAXM][MAXM], mat_mul[MAXM][MAXM], mat_inv[MAXM];
static uint8_t  mat_det[MAXM];
static uint64_t gl_mask[MAXM][MAXW];
static uint8_t  yvec[MAXP+1][2], tvec[MAXQ][2], yC[MAXP+1][MAXM][2], tSig[MAXQ][MAXQ][2];

static inline int md(int x) { x %= p; if (x < 0) x += p; return x; }
static inline int enc(int a, int b, int c, int d) { return ((a*p + b)*p + c)*p + d; }

static void init_tables(void) {
    nm = q * q; nw = (nm + 63) / 64; R = (p + 1) * q;
    for (int i = 1; i < p; i++) for (int j = 1; j < p; j++) if ((i*j)%p == 1) inv_tab[i] = j;
    for (int x = 0; x < nm; x++) {
        int xa=x/(p*p*p), xb=(x/(p*p))%p, xc=(x/p)%p, xd=x%p;
        mat_det[x] = (uint8_t)md(xa*xd - xb*xc);
        if (mat_det[x]) {
            int di = inv_tab[mat_det[x]];
            mat_inv[x] = (uint16_t)enc(md(xd*di), md(-xb*di), md(-xc*di), md(xa*di));
        } else mat_inv[x] = 0xFFFF;
        for (int y = 0; y < nm; y++) {
            int ya=y/(p*p*p), yb=(y/(p*p))%p, yc=(y/p)%p, yd=y%p;
            mat_add[x][y] = (uint16_t)enc(md(xa+ya), md(xb+yb), md(xc+yc), md(xd+yd));
            mat_sub[x][y] = (uint16_t)enc(md(xa-ya), md(xb-yb), md(xc-yc), md(xd-yd));
            mat_mul[x][y] = (uint16_t)enc(md(xa*ya+xb*yc), md(xa*yb+xb*yd),
                                          md(xc*ya+xd*yc), md(xc*yb+xd*yd));
        }
    }
    memset(gl_mask, 0, sizeof gl_mask);
    for (int f = 0; f < nm; f++)
        for (int c = 0; c < nm; c++)
            if (mat_det[mat_sub[c][f]] != 0) gl_mask[f][c >> 6] |= 1ULL << (c & 63);
    for (int yt = 0; yt < p; yt++) { yvec[yt][0] = 1; yvec[yt][1] = (uint8_t)yt; }
    yvec[p][0] = 0; yvec[p][1] = 1;
    for (int ti = 0; ti < q; ti++) { tvec[ti][0] = (uint8_t)(ti / p); tvec[ti][1] = (uint8_t)(ti % p); }
    for (int yt = 0; yt <= p; yt++)
        for (int c = 0; c < nm; c++) {
            int ca=c/(p*p*p), cb=(c/(p*p))%p, cc=(c/p)%p, cd=c%p;
            yC[yt][c][0] = (uint8_t)md(ca*yvec[yt][0] + cb*yvec[yt][1]);
            yC[yt][c][1] = (uint8_t)md(cc*yvec[yt][0] + cd*yvec[yt][1]);
        }
}

static inline int x_hit(int r, int k, int c) {
    int yt = r / q, ti = r % q;
    int x0 = -(yC[yt][c][0] + tSig[ti][k][0]); while (x0 < 0) x0 += p;
    int x1 = -(yC[yt][c][1] + tSig[ti][k][1]); while (x1 < 0) x1 += p;
    return x0 * p + x1;
}

static uint16_t sig_arr[MAXQ], ratio[MAXQ][MAXQ][MAXQ];
static int asg[MAXQ];
static uint64_t dom[MAXQ + 1][MAXQ][MAXW];
static int xvar[MAXQ][MAXM]; // 0 if eliminated at depth 3
static int zvar[MAXR][MAXQ][MAXQ];
static int path_lit[MAXQ];
static FILE *fdrat;
static unsigned long long n_lemmas = 0;
static int bin_drat = 1; // use binary DRAT format for speed & compactness

static void emit_lemma(int d) {
    n_lemmas++;
    if (bin_drat) {
        fputc('a', fdrat);
        for (int i = 0; i < d; i++) {
            // negated literal of path_lit[i] (>0) is -path_lit[i] -> unsigned 2*v + 1
            unsigned int u = (unsigned int)(2 * path_lit[i] + 1);
            while (u >= 128) { fputc((int)((u & 127) | 128), fdrat); u >>= 7; }
            fputc((int)u, fdrat);
        }
        fputc(0, fdrat);
    } else {
        for (int i = 0; i < d; i++) fprintf(fdrat, "-%d ", path_lit[i]);
        fprintf(fdrat, "0\n");
    }
}

static inline int place(int lvl, int j, int cj) {
    int prev[MAXQ], np = 0, unass[MAXQ], nu = 0;
    for (int t = 0; t < q; t++) {
        if (t == j) continue;
        if (asg[t] >= 0) prev[np++] = t;
        else unass[nu++] = t;
    }
    asg[j] = cj;
    for (int ip = 0; ip < np; ip++) {
        int i = prev[ip];
        int diff = mat_sub[asg[i]][cj];
        const uint16_t *rat = ratio[i][j];
        for (int kp = 0; kp < nu; kp++) {
            int k = unass[kp];
            int f = mat_add[cj][mat_mul[rat[k]][diff]];
            uint64_t *dk = dom[lvl][k];
            const uint64_t *gm = gl_mask[f];
            int any = 0;
            for (int w = 0; w < nw; w++) {
                uint64_t v = dk[w] & gm[w];
                dk[w] = v;
                any |= (v != 0);
            }
            if (!any) return 0;
        }
    }
    return 1;
}

static void emit_del(int d, int extra_lit) {
    if (bin_drat) {
        fputc('d', fdrat);
        for (int i = 0; i < d; i++) {
            unsigned int u = (unsigned int)(2 * path_lit[i] + 1);
            while (u >= 128) { fputc((int)((u & 127) | 128), fdrat); u >>= 7; }
            fputc((int)u, fdrat);
        }
        unsigned int u = (unsigned int)(2 * extra_lit + 1);
        while (u >= 128) { fputc((int)((u & 127) | 128), fdrat); u >>= 7; }
        fputc((int)u, fdrat);
        fputc(0, fdrat);
    } else {
        fprintf(fdrat, "d ");
        for (int i = 0; i < d; i++) fprintf(fdrat, "-%d ", path_lit[i]);
        fprintf(fdrat, "-%d 0\n", extra_lit);
    }
}

static void dfs(int lvl, int depth, int pd) {
    if (depth == q) { fprintf(stderr, "ERROR: case is SAT!\n"); exit(3); }
    int best = -1, bc = 1 << 30;
    for (int k = 0; k < q; k++) {
        if (asg[k] >= 0) continue;
        int c = 0;
        for (int w = 0; w < nw; w++) c += __builtin_popcountll(dom[lvl][k][w]);
        if (c == 0) { emit_lemma(pd); return; }
        if (c < bc) { bc = c; best = k; }
    }
    int child_lits[MAXM], nch = 0;
    uint64_t cand[MAXW];
    memcpy(cand, dom[lvl][best], nw * sizeof(uint64_t));
    for (int w = 0; w < nw; w++) {
        uint64_t bits = cand[w];
        while (bits) {
            int bit = __builtin_ctzll(bits);
            bits &= bits - 1;
            int c = w * 64 + bit;
            path_lit[pd] = xvar[best][c];
            child_lits[nch++] = xvar[best][c];
            memcpy(dom[lvl + 1], dom[lvl], (size_t)q * MAXW * sizeof(uint64_t));
            if (place(lvl + 1, best, c)) {
                dfs(lvl + 1, depth + 1, pd + 1);
            } else {
                emit_lemma(pd + 1);
            }
            asg[best] = -1;
        }
    }
    emit_lemma(pd);
    for (int i = 0; i < nch; i++) emit_del(pd, child_lits[i]);
}

int main(int argc, char **argv) {
    if (argc < 6) {
        fprintf(stderr, "usage: %s <classes.txt> <cls_id> <orb_idx> <out.cnf> <out.drat> [text]\n", argv[0]);
        return 1;
    }
    int want_cls = atoi(argv[2]), want_orb = atoi(argv[3]);
    if (argc > 6 && strcmp(argv[6], "text") == 0) bin_drat = 0;

    FILE *f = fopen(argv[1], "r");
    if (!f) { perror(argv[1]); return 1; }
    if (fscanf(f, "%d", &p) != 1) return 1;
    q = p * p;
    init_tables();

    char tag[8];
    int raw_sig[MAXQ], a_inf = -1, found = 0;
    while (fscanf(f, "%7s", tag) == 1 && strcmp(tag, "C") == 0) {
        int cid, reg, sz, norb; long long stab;
        if (fscanf(f, "%d %d %d %lld %d", &cid, &reg, &sz, &stab, &norb) != 5) return 1;
        int orep[MAXC], osz[MAXC];
        if (fscanf(f, "%7s", tag) != 1 || strcmp(tag, "L") != 0) return 1;
        for (int i = 0; i < norb; i++) if (fscanf(f, "%d %d", &orep[i], &osz[i]) != 2) return 1;
        if (fscanf(f, "%7s", tag) != 1 || strcmp(tag, "M") != 0) return 1;
        int rs[MAXQ];
        for (int v = 0; v < q; v++) {
            int a, b, c, d; if (fscanf(f, "%d %d %d %d", &a, &b, &c, &d) != 4) return 1;
            rs[v] = enc(a, b, c, d);
        }
        if (cid == want_cls) {
            if (want_orb < 0 || want_orb >= norb) { fprintf(stderr, "bad orb\n"); return 1; }
            a_inf = orep[want_orb]; memcpy(raw_sig, rs, sizeof rs); found = 1; break;
        }
    }
    fclose(f);
    if (!found) { fprintf(stderr, "cls not found\n"); return 1; }

    // Renormalize
    int b0 = (a_inf == 0) ? 1 : 0;
    int c0 = 0; while (c0 == a_inf || c0 == b0) c0++;
    int S[MAXC], isinf[MAXC];
    for (int v = 0; v < q; v++) { S[v] = raw_sig[v]; isinf[v] = 0; }
    isinf[q] = 1; S[q] = 0;
    if (a_inf != q) {
        int al = S[a_inf];
        for (int c = 0; c <= q; c++) {
            if (c == a_inf) isinf[c] = 1;
            else if (isinf[c]) { isinf[c] = 0; S[c] = 0; }
            else S[c] = mat_inv[mat_sub[S[c]][al]];
        }
    }
    int be = S[b0]; for (int c = 0; c <= q; c++) if (!isinf[c]) S[c] = mat_sub[S[c]][be];
    int gi = mat_inv[S[c0]];
    sig_arr[0] = 0; sig_arr[1] = enc(1, 0, 0, 1);
    int nfin = 2;
    for (int c = 0; c <= q; c++) if (!isinf[c] && c != b0 && c != c0) sig_arr[nfin++] = mat_mul[gi][S[c]];
    for (int i = 0; i < q; i++) for (int j = 0; j < q; j++) if (i != j) {
        int inv_ij = mat_inv[mat_sub[sig_arr[i]][sig_arr[j]]];
        for (int k = 0; k < q; k++) if (k != i && k != j)
            ratio[i][j][k] = mat_mul[mat_sub[sig_arr[k]][sig_arr[j]]][inv_ij];
    }
    for (int ti = 0; ti < q; ti++) for (int k = 0; k < q; k++) {
        int s = sig_arr[k];
        int sa=s/(p*p*p), sb=(s/(p*p))%p, sc=(s/p)%p, sd=s%p;
        tSig[ti][k][0] = (uint8_t)md(sa*tvec[ti][0] + sb*tvec[ti][1]);
        tSig[ti][k][1] = (uint8_t)md(sc*tvec[ti][0] + sd*tvec[ti][1]);
    }

    // Apply initial fixed assignments C_0=0, C_1=0, C_2=I
    for (int k = 0; k < q; k++) {
        asg[k] = -1;
        memset(dom[0][k], 0, nw * sizeof(uint64_t));
        for (int c = 0; c < nm; c++) dom[0][k][c >> 6] |= 1ULL << (c & 63);
    }
    int matI = enc(1, 0, 0, 1);
    memcpy(dom[1], dom[0], (size_t)q * MAXW * sizeof(uint64_t));
    int ok = place(1, 0, 0);
    if (ok) { memcpy(dom[2], dom[1], (size_t)q * MAXW * sizeof(uint64_t)); ok = place(2, 1, 0); }
    if (ok) { memcpy(dom[3], dom[2], (size_t)q * MAXW * sizeof(uint64_t)); ok = place(3, 2, matI); }
    if (!ok) { fprintf(stderr, "unsat already at depth 3!\n"); return 2; }

    // Allocate CNF variables
    int nvars = 0;
    memset(xvar, 0, sizeof xvar);
    for (int k = 3; k < q; k++)
        for (int c = 0; c < nm; c++)
            if ((dom[3][k][c >> 6] >> (c & 63)) & 1ULL) xvar[k][c] = ++nvars;

    // Count fixed hits for each (r, x)
    int fhits[MAXR][MAXQ]; memset(fhits, 0, sizeof fhits);
    int fixedC[3] = {0, 0, matI};
    for (int r = 0; r < R; r++)
        for (int k = 0; k < 3; k++) fhits[r][x_hit(r, k, fixedC[k])]++;

    // Allocate z variables only for (r, x, k) that are actually hit by some surviving x[k,c]
    memset(zvar, 0, sizeof zvar);
    for (int k = 3; k < q; k++)
        for (int c = 0; c < nm; c++) if (xvar[k][c])
            for (int r = 0; r < R; r++) {
                int x = x_hit(r, k, c);
                if (!zvar[r][x][k]) zvar[r][x][k] = ++nvars;
            }

    // Count clauses & allocate sequential counter vars
    // Use temp buffer (write clauses to tmpfile, then prepend header)
    FILE *fc = tmpfile();
    unsigned long long nclauses = 0;
    // 1. AtLeast1(k) for k = 3..q-1
    for (int k = 3; k < q; k++) {
        for (int c = 0; c < nm; c++) if (xvar[k][c]) fprintf(fc, "%d ", xvar[k][c]);
        fprintf(fc, "0\n"); nclauses++;
    }
    // 2. x[k,c] => z[r, x_hit(r,k,c), k]
    for (int k = 3; k < q; k++)
        for (int c = 0; c < nm; c++) if (xvar[k][c])
            for (int r = 0; r < R; r++) {
                int x = x_hit(r, k, c);
                fprintf(fc, "-%d %d 0\n", xvar[k][c], zvar[r][x][k]); nclauses++;
            }
    // 3. AtMost(2 - fhits[r][x]) on active z[r,x,k] (k >= 3)
    for (int r = 0; r < R; r++) {
        for (int x = 0; x < q; x++) {
            int rem = 2 - fhits[r][x];
            int zv[MAXQ], nz = 0;
            for (int k = 3; k < q; k++) if (zvar[r][x][k]) zv[nz++] = zvar[r][x][k];
            if (rem < 0) { fprintf(fc, "0\n"); nclauses++; continue; }
            if (rem == 0) {
                for (int i = 0; i < nz; i++) { fprintf(fc, "-%d 0\n", zv[i]); nclauses++; }
            } else if (rem == 1) {
                if (nz <= 1) continue;
                int prev_s = 0;
                for (int i = 0; i < nz; i++) {
                    if (prev_s) { fprintf(fc, "-%d -%d 0\n", prev_s, zv[i]); nclauses++; }
                    if (i < nz - 1) {
                        int s = ++nvars;
                        fprintf(fc, "-%d %d 0\n", zv[i], s); nclauses++;
                        if (prev_s) { fprintf(fc, "-%d %d 0\n", prev_s, s); nclauses++; }
                        prev_s = s;
                    }
                }
            } else { // rem == 2
                if (nz <= 2) continue;
                int ps1 = 0, ps2 = 0;
                for (int i = 0; i < nz; i++) {
                    if (ps2) { fprintf(fc, "-%d -%d 0\n", ps2, zv[i]); nclauses++; }
                    if (i < nz - 1) {
                        int s1 = ++nvars;
                        fprintf(fc, "-%d %d 0\n", zv[i], s1); nclauses++;
                        if (ps1) { fprintf(fc, "-%d %d 0\n", ps1, s1); nclauses++; }
                        int s2 = 0;
                        if (ps1) {
                            s2 = ++nvars;
                            fprintf(fc, "-%d -%d %d 0\n", ps1, zv[i], s2); nclauses++;
                            if (ps2) { fprintf(fc, "-%d %d 0\n", ps2, s2); nclauses++; }
                        }
                        ps1 = s1; ps2 = s2;
                    }
                }
            }
        }
    }

    FILE *fout = fopen(argv[4], "w");
    if (!fout) { perror(argv[4]); return 1; }
    fprintf(fout, "p cnf %d %llu\n", nvars, nclauses);
    rewind(fc);
    char buf[65536]; size_t nr;
    while ((nr = fread(buf, 1, sizeof buf, fc)) > 0) fwrite(buf, 1, nr, fout);
    fclose(fc); fclose(fout);

    fdrat = fopen(argv[5], bin_drat ? "wb" : "w");
    if (!fdrat) { perror(argv[5]); return 1; }
    dfs(3, 3, 0);
    fclose(fdrat);

    fprintf(stderr, "DRAT cls=%d orb=%d line=%d vars=%d clauses=%llu lemmas=%llu (%s)\n",
            want_cls, want_orb, a_inf, nvars, nclauses, n_lemmas, bin_drat ? "bin" : "text");
    return 0;
}
