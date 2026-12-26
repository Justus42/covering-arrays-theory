// pv5_check2.c - Second, independent direct solver for pseudo-ovals in PG(5,p) (p=3,5)
// framed purely as additive (p^2+1, p^6, p^2-1)_{p^2}-MDS codes (NO gl_mask, NO ratio[]).
//
// Generator matrix over F_p has size 6 x 2(q+1):
//   column block inf: [0; 0; I]           (zero iff y = 0)
//   column block k:   [I; sig_k; C_k]     (zero iff x + t*sig_k + y*C_k = 0)
// MDS condition <=> every nonzero vector (x, t, y) in F_p^6 gives at most 2 zero blocks.
// For y = 0: zero blocks are given by x + t*sig_k = 0 (at most 1, since S is a spread).
// For y != 0 (normalize y in (F_p^2 \ {0})/F_p^* -> p+1 reps, t in F_p^2 -> p^2 reps,
//   total R = (p+1)*p^2 rows):
//   each block k hits exactly one value x = -(y*C_k + t*sig_k) in F_p^2.
//   MDS condition <=> for every row r in 0..R-1 and every x in F_p^2, hit[r][x] <= 2.
//
// Implementation: bitset domains dom[lvl][k][NW] updated purely via precomputed
// allow_mask[yt][w] = { C in M_2(F_p) : y*C != w } (completely distinct from pv5_direct.c's
// gl_mask[F] = { C : det(C-F) != 0 } and ratio[]!).
// Also uses reverse MRV tie-breaking (scans k from q-1 down to 0) and verifies every
// found solution by checking ALL (p^6 - 1)/(p - 1) projective codewords directly!
//
// Usage: ./pv5_check2 <classes.txt> [nonreg|all] [maxsol] [only_cls] [only_orb]
//
// (c) 2026 Helium / covering-arrays-theory (std C only)
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

#define MAXP 5
#define MAXQ (MAXP*MAXP)
#define MAXC (MAXQ+1)
#define MAXM (MAXQ*MAXQ)     // 625 for p=5
#define MAXW ((MAXM+63)/64)  // 10 for p=5
#define MAXR ((MAXP+1)*MAXQ) // 150 for p=5

static int p, q, nm, nw, R;
static int inv_tab[MAXP];
static inline int md(int x) { x %= p; if (x < 0) x += p; return x; }
static inline int enc(int a, int b, int c, int d) { return ((a*p + b)*p + c)*p + d; }

static uint8_t yvec[MAXP + 1][2];
static uint8_t tvec[MAXQ][2];
static uint8_t yC[MAXP + 1][MAXM][2];
static uint8_t tSig[MAXQ][MAXQ][2];
static uint64_t allow_mask[MAXP + 1][MAXQ][MAXW]; // bits set where y*C != w

static int mat_det(int x) {
    int a=x/(p*p*p), b=(x/(p*p))%p, c=(x/p)%p, d=x%p;
    return md(a*d - b*c);
}
static int mat_inv(int x) {
    int a=x/(p*p*p), b=(x/(p*p))%p, c=(x/p)%p, d=x%p;
    int di = inv_tab[mat_det(x)];
    return enc(md(d*di), md(-b*di), md(-c*di), md(a*di));
}
static int mat_sub(int x, int y) {
    int xa=x/(p*p*p), xb=(x/(p*p))%p, xc=(x/p)%p, xd=x%p;
    int ya=y/(p*p*p), yb=(y/(p*p))%p, yc=(y/p)%p, yd=y%p;
    return enc(md(xa-ya), md(xb-yb), md(xc-yc), md(xd-yd));
}
static int mat_mul(int x, int y) {
    int xa=x/(p*p*p), xb=(x/(p*p))%p, xc=(x/p)%p, xd=x%p;
    int ya=y/(p*p*p), yb=(y/(p*p))%p, yc=(y/p)%p, yd=y%p;
    return enc(md(xa*ya+xb*yc), md(xa*yb+xb*yd), md(xc*ya+xd*yc), md(xc*yb+xd*yd));
}

static uint8_t hit[MAXR][MAXQ];
static uint64_t dom[MAXQ + 1][MAXQ][MAXW];
static int asg[MAXQ];
static int sig_arr[MAXQ];
static unsigned long long nodes, sols, maxsol, max_depth;
static int stop_flag;

static inline int x_hit(int r, int k, int c) {
    int yt = r / q, ti = r % q;
    int x0 = -(yC[yt][c][0] + tSig[ti][k][0]);
    while (x0 < 0) x0 += p;
    int x1 = -(yC[yt][c][1] + tSig[ti][k][1]);
    while (x1 < 0) x1 += p;
    return x0 * p + x1;
}

static int verify_mds_full(const int C[MAXQ]) {
    int vec[6];
    for (int first = 0; first < 6; first++) {
        for (int a = 0; a < first; a++) vec[a] = 0;
        vec[first] = 1;
        int nrest = 5 - first;
        int total = 1;
        for (int i = 0; i < nrest; i++) total *= p;
        for (int code = 0; code < total; code++) {
            int tmp = code;
            for (int i = first + 1; i < 6; i++) { vec[i] = tmp % p; tmp /= p; }
            int x0 = vec[0], x1 = vec[1], t0 = vec[2], t1 = vec[3], y0 = vec[4], y1 = vec[5];
            int zeros = (y0 == 0 && y1 == 0) ? 1 : 0;
            for (int k = 0; k < q; k++) {
                int s = sig_arr[k], ck = C[k];
                int sa=s/(p*p*p), sb=(s/(p*p))%p, sc=(s/p)%p, sd=s%p;
                int ca=ck/(p*p*p), cb=(ck/(p*p))%p, cc=(ck/p)%p, cd=ck%p;
                int z0 = (x0 + t0*sa + t1*sc + y0*ca + y1*cc) % p;
                int z1 = (x1 + t0*sb + t1*sd + y0*cb + y1*cd) % p;
                if (z0 == 0 && z1 == 0) {
                    zeros++;
                    if (zeros >= 3) return 0;
                }
            }
        }
    }
    return 1;
}

static inline int place(int lvl, int k, int c) {
    asg[k] = c;
    int ok = 1, r_done = 0;
    for (int r = 0; r < R; r++) {
        int x = x_hit(r, k, c);
        int h = ++hit[r][x];
        r_done = r + 1;
        if (h >= 3) { ok = 0; break; }
        if (h == 2) {
            int yt = r / q, ti = r % q;
            int x0 = x / p, x1 = x % p;
            for (int j = 0; j < q; j++) {
                if (asg[j] >= 0) continue;
                int w0 = md(-(x0 + tSig[ti][j][0]));
                int w1 = md(-(x1 + tSig[ti][j][1]));
                const uint64_t *am = allow_mask[yt][w0 * p + w1];
                uint64_t *dj = dom[lvl][j];
                int any = 0;
                for (int w = 0; w < nw; w++) {
                    uint64_t v = dj[w] & am[w];
                    dj[w] = v;
                    any |= (v != 0);
                }
                if (!any) { ok = 0; break; }
            }
            if (!ok) break;
        }
    }
    if (!ok) {
        for (int r = 0; r < r_done; r++) hit[r][x_hit(r, k, c)]--;
        asg[k] = -1;
        return 0;
    }
    return 1;
}

static inline void unplace(int k, int c) {
    for (int r = 0; r < R; r++) hit[r][x_hit(r, k, c)]--;
    asg[k] = -1;
}

static void dfs(int depth, int lvl) {
    if (stop_flag) return;
    nodes++;
    if ((unsigned long long)depth > max_depth) max_depth = (unsigned long long)depth;
    if (depth == q) {
        if (!verify_mds_full(asg)) { fprintf(stderr, "FATAL: FULL MDS VERIFY FAIL\n"); exit(4); }
        sols++;
        if (maxsol && sols >= maxsol) stop_flag = 1;
        return;
    }
    int best = -1, bc = 1 << 30;
    for (int k = q - 1; k >= 0; k--) {
        if (asg[k] >= 0) continue;
        int c = 0;
        for (int w = 0; w < nw; w++) c += __builtin_popcountll(dom[lvl][k][w]);
        if (c == 0) return;
        if (c < bc) { bc = c; best = k; }
    }
    uint64_t cand[MAXW];
    memcpy(cand, dom[lvl][best], nw * sizeof(uint64_t));
    for (int w = 0; w < nw; w++) {
        uint64_t bits = cand[w];
        while (bits) {
            int bit = __builtin_ctzll(bits);
            bits &= bits - 1;
            int c = w * 64 + bit;
            memcpy(dom[lvl + 1], dom[lvl], (size_t)q * MAXW * sizeof(uint64_t));
            if (place(lvl + 1, best, c)) {
                dfs(depth + 1, lvl + 1);
                unplace(best, c);
                if (stop_flag) return;
            }
        }
    }
}

static void init_tables(void) {
    nm = q * q;
    nw = (nm + 63) / 64;
    R = (p + 1) * q;
    for (int i = 1; i < p; i++) for (int j = 1; j < p; j++) if ((i*j)%p == 1) inv_tab[i] = j;
    for (int yt = 0; yt < p; yt++) { yvec[yt][0] = 1; yvec[yt][1] = (uint8_t)yt; }
    yvec[p][0] = 0; yvec[p][1] = 1;
    for (int ti = 0; ti < q; ti++) { tvec[ti][0] = (uint8_t)(ti / p); tvec[ti][1] = (uint8_t)(ti % p); }
    for (int yt = 0; yt <= p; yt++) {
        for (int wi = 0; wi < q; wi++) {
            memset(allow_mask[yt][wi], 0, nw * sizeof(uint64_t));
            for (int c = 0; c < nm; c++) allow_mask[yt][wi][c >> 6] |= 1ULL << (c & 63);
        }
        for (int c = 0; c < nm; c++) {
            int ca=c/(p*p*p), cb=(c/(p*p))%p, cc=(c/p)%p, cd=c%p;
            int w0 = md(yvec[yt][0]*ca + yvec[yt][1]*cc);
            int w1 = md(yvec[yt][0]*cb + yvec[yt][1]*cd);
            yC[yt][c][0] = (uint8_t)w0;
            yC[yt][c][1] = (uint8_t)w1;
            int wi = w0 * p + w1;
            allow_mask[yt][wi][c >> 6] &= ~(1ULL << (c & 63));
        }
    }
}

static void solve_case(int cls_id, int reg, int orb_idx, int a_inf, int orb_sz, const int raw_sig[MAXQ]) {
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
            else S[c] = mat_inv(mat_sub(S[c], al));
        }
    }
    int be = S[b0];
    for (int c = 0; c <= q; c++) if (!isinf[c]) S[c] = mat_sub(S[c], be);
    int ginv = mat_inv(S[c0]);
    sig_arr[0] = 0;
    sig_arr[1] = enc(1, 0, 0, 1);
    int nfin = 2;
    for (int c = 0; c <= q; c++) {
        if (isinf[c] || c == b0 || c == c0) continue;
        sig_arr[nfin++] = mat_mul(ginv, S[c]);
    }
    for (int ti = 0; ti < q; ti++) {
        for (int k = 0; k < q; k++) {
            int s = sig_arr[k];
            int sa=s/(p*p*p), sb=(s/(p*p))%p, sc=(s/p)%p, sd=s%p;
            tSig[ti][k][0] = (uint8_t)md(tvec[ti][0]*sa + tvec[ti][1]*sc);
            tSig[ti][k][1] = (uint8_t)md(tvec[ti][0]*sb + tvec[ti][1]*sd);
        }
    }
    memset(hit, 0, sizeof hit);
    for (int k = 0; k < q; k++) {
        asg[k] = -1;
        memset(dom[0][k], 0, nw * sizeof(uint64_t));
        for (int c = 0; c < nm; c++) dom[0][k][c >> 6] |= 1ULL << (c & 63);
    }
    nodes = sols = max_depth = 0; stop_flag = 0;

    int matI = enc(1, 0, 0, 1);
    memcpy(dom[1], dom[0], (size_t)q * MAXW * sizeof(uint64_t));
    if (place(1, 0, 0)) {
        memcpy(dom[2], dom[1], (size_t)q * MAXW * sizeof(uint64_t));
        if (place(2, 1, 0)) {
            memcpy(dom[3], dom[2], (size_t)q * MAXW * sizeof(uint64_t));
            if (place(3, 2, matI)) {
                dfs(3, 3);
                unplace(2, matI);
            }
            unplace(1, 0);
        }
        unplace(0, 0);
    }
    printf("CHK2 cls=%2d reg=%d orb=%2d line=%2d orbesz=%2d sols=%llu max_depth=%llu nodes=%llu\n",
           cls_id, reg, orb_idx, a_inf, orb_sz, sols, max_depth, nodes);
    fflush(stdout);
}

int main(int argc, char **argv) {
    if (argc < 2) { fprintf(stderr, "usage: %s <classes.txt> [nonreg|all] [maxsol] [only_cls] [only_orb]\n", argv[0]); return 1; }
    const char *mode = (argc > 2) ? argv[2] : "nonreg";
    maxsol = (argc > 3) ? strtoull(argv[3], 0, 10) : 0;
    int only_cls = (argc > 4) ? atoi(argv[4]) : -1;
    int only_orb = (argc > 5) ? atoi(argv[5]) : -1;
    int do_all = (strcmp(mode, "all") == 0);

    FILE *f = fopen(argv[1], "r");
    if (!f) { fprintf(stderr, "cannot open %s\n", argv[1]); return 1; }
    if (fscanf(f, "%d", &p) != 1) return 1;
    q = p * p;
    init_tables();

    char tag[8];
    unsigned long long tot_cases = 0, tot_nodes = 0, reg_sols = 0, nonreg_sols = 0;
    while (fscanf(f, "%7s", tag) == 1 && strcmp(tag, "C") == 0) {
        int cls_id, reg, sz, norb; long long stab;
        if (fscanf(f, "%d %d %d %lld %d", &cls_id, &reg, &sz, &stab, &norb) != 5) return 1;
        int orep[MAXC], osz[MAXC];
        if (fscanf(f, "%7s", tag) != 1 || strcmp(tag, "L") != 0) return 1;
        for (int i = 0; i < norb; i++) if (fscanf(f, "%d %d", &orep[i], &osz[i]) != 2) return 1;
        int raw_sig[MAXQ];
        if (fscanf(f, "%7s", tag) != 1 || strcmp(tag, "M") != 0) return 1;
        for (int v = 0; v < q; v++) {
            int a, b, c, d;
            if (fscanf(f, "%d %d %d %d", &a, &b, &c, &d) != 4) return 1;
            raw_sig[v] = enc(a, b, c, d);
        }
        if (only_cls >= 0 && cls_id != only_cls) continue;
        if (!do_all && reg) continue;
        for (int o = 0; o < norb; o++) {
            if (only_orb >= 0 && o != only_orb) continue;
            solve_case(cls_id, reg, o, orep[o], osz[o], raw_sig);
            tot_cases++; tot_nodes += nodes;
            if (reg) reg_sols += sols; else nonreg_sols += sols;
        }
    }
    fclose(f);
    printf("CHK2_SUMMARY p=%d mode=%s cases=%llu total_nodes=%llu reg_sols=%llu nonreg_sols=%llu\n",
           p, mode, tot_cases, tot_nodes, reg_sols, nonreg_sols);
    return 0;
}
