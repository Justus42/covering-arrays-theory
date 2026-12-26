// pv5_direct.c - Direct classification of pseudo-ovals in PG(5,p) (p=3,5)
// given a spread S of PG(3,p) and a distinguished line a_inf in S.
//
// In coordinates (x, t, y) in (F_p^2)^3:
//   A_0 = {(0, 0, y) : y in F_p^2}
//   tangent space tau_0 = {(0, t, y)}, projecting mod A_0 to a_inf = {x=0}
//   other 25 (or 9) lines: A_k = {(x, x*sigma_k, x*C_k) : x in F_p^2},
//   where {sigma_k} is the matrix spread set of S \ {a_inf} after mapping
//   a_inf -> {x=0}, b_0 -> {t=0}, c_0 -> {t=x} (so sigma_0=0, sigma_1=I).
//
// Gauge normalization by GL(6,p) fixing A_0 and acting trivially on F_p^6 / A_0:
//   C_k -> C_k + M_1 + sigma_k * M_2  => fix C_0 = 0, C_1 = 0
//   C_k -> C_k * g  (g in GL(2,p))    => fix C_2 = I (forced invertible by (A_0,A_1,A_2) wait:
//                                        (A_0',A_1',A_2') = (0,1,2) gives E(0,1)=0 => det(C_2)!=0).
//
// Spanning condition for any distinct triple (i,j,k) in {0..q-1}:
//   det([[I, sig_i, C_i], [I, sig_j, C_j], [I, sig_k, C_k]]) != 0
//   <=> det(C_k - (C_j + (sig_k - sig_j)*(sig_i - sig_j)^-1*(C_i - C_j))) != 0.
// Precomputing gl_mask[F] (the bitset of all C in M_2(F_p) with det(C - F) != 0)
// turns every triple check into a single bitmask AND of length W (2 for p=3, 10 for p=5).
//
// Every found solution is independently verified by computing all C(q+1, 3) full 6x6
// determinants mod p from scratch!
//
// Usage: ./pv5_direct <classes.txt> [mode: nonreg|all] [maxsol_per_case] [only_cls] [only_orb]
//
// (c) 2026 Helium / covering-arrays-theory (std C only)
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

#define MAXP 5
#define MAXQ (MAXP*MAXP)
#define MAXC (MAXQ+1)
#define MAXM (MAXQ*MAXQ)     // 81 for p=3, 625 for p=5
#define MAXW ((MAXM+63)/64)  // 2 for p=3, 10 for p=5

typedef struct { uint8_t a, b, c, d; } Mat;

static int p, q, nm, nw;
static int inv_tab[MAXP];
static uint8_t m_add[MAXM][MAXM];
static uint8_t m_sub[MAXM][MAXM]; // not used directly if we index
static uint16_t mat_add[MAXM][MAXM];
static uint16_t mat_sub[MAXM][MAXM];
static uint16_t mat_mul[MAXM][MAXM];
static uint16_t mat_inv[MAXM];
static uint8_t  mat_det[MAXM];
static uint64_t gl_mask[MAXM][MAXW];

static inline int md(int x) { x %= p; if (x < 0) x += p; return x; }
static inline int enc(int a, int b, int c, int d) { return ((a*p + b)*p + c)*p + d; }

static void init_tables(void) {
    nm = q * q;
    nw = (nm + 63) / 64;
    for (int i = 1; i < p; i++) for (int j = 1; j < p; j++) if ((i*j)%p == 1) inv_tab[i] = j;
    for (int x = 0; x < nm; x++) {
        int xa = x/(p*p*p), xb = (x/(p*p))%p, xc = (x/p)%p, xd = x%p;
        mat_det[x] = (uint8_t)md(xa*xd - xb*xc);
        if (mat_det[x]) {
            int di = inv_tab[mat_det[x]];
            mat_inv[x] = (uint16_t)enc(md(xd*di), md(-xb*di), md(-xc*di), md(xa*di));
        } else mat_inv[x] = 0xFFFF;
        for (int y = 0; y < nm; y++) {
            int ya = y/(p*p*p), yb = (y/(p*p))%p, yc = (y/p)%p, yd = y%p;
            mat_add[x][y] = (uint16_t)enc(md(xa+ya), md(xb+yb), md(xc+yc), md(xd+yd));
            mat_sub[x][y] = (uint16_t)enc(md(xa-ya), md(xb-yb), md(xc-yc), md(xd-yd));
            mat_mul[x][y] = (uint16_t)enc(md(xa*ya+xb*yc), md(xa*yb+xb*yd),
                                          md(xc*ya+xd*yc), md(xc*yb+xd*yd));
        }
    }
    memset(gl_mask, 0, sizeof gl_mask);
    for (int f = 0; f < nm; f++) {
        for (int c = 0; c < nm; c++) {
            if (mat_det[mat_sub[c][f]] != 0) {
                gl_mask[f][c >> 6] |= 1ULL << (c & 63);
            }
        }
    }
}

// Compute 6x6 determinant mod p via Gaussian elimination
static int det6_nonzero(int M[6][6]) {
    for (int col = 0; col < 6; col++) {
        int piv = -1;
        for (int r = col; r < 6; r++) if (M[r][col]) { piv = r; break; }
        if (piv < 0) return 0;
        if (piv != col) for (int c = col; c < 6; c++) { int t = M[col][c]; M[col][c] = M[piv][c]; M[piv][c] = t; }
        int inv = inv_tab[M[col][col]];
        for (int r = col + 1; r < 6; r++) if (M[r][col]) {
            int f = md(M[r][col] * inv);
            for (int c = col; c < 6; c++) M[r][c] = md(M[r][c] - f * M[col][c]);
        }
    }
    return 1;
}

static void fill_line_rows(int M[6][6], int row0, int sig, int C) {
    if (sig < 0) { // A_0 = {(0,0,y)}
        memset(M[row0], 0, 6*sizeof(int)); memset(M[row0+1], 0, 6*sizeof(int));
        M[row0][4] = 1; M[row0+1][5] = 1;
        return;
    }
    int sa = sig/(p*p*p), sb = (sig/(p*p))%p, sc = (sig/p)%p, sd = sig%p;
    int ca = C/(p*p*p), cb = (C/(p*p))%p, cc = (C/p)%p, cd = C%p;
    int r0[6] = {1, 0, sa, sb, ca, cb};
    int r1[6] = {0, 1, sc, sd, cc, cd};
    memcpy(M[row0], r0, 6*sizeof(int));
    memcpy(M[row0+1], r1, 6*sizeof(int));
}

static int verify_pseudo_oval_6x6(const uint16_t sig[MAXQ], const int C[MAXQ]) {
    int M[6][6];
    // Triples containing A_0
    for (int i = 0; i < q; i++) for (int j = i + 1; j < q; j++) {
        fill_line_rows(M, 0, -1, 0);
        fill_line_rows(M, 2, sig[i], C[i]);
        fill_line_rows(M, 4, sig[j], C[j]);
        if (!det6_nonzero(M)) return 0;
    }
    // Triples (i,j,k)
    for (int i = 0; i < q; i++) for (int j = i + 1; j < q; j++) for (int k = j + 1; k < q; k++) {
        fill_line_rows(M, 0, sig[i], C[i]);
        fill_line_rows(M, 2, sig[j], C[j]);
        fill_line_rows(M, 4, sig[k], C[k]);
        if (!det6_nonzero(M)) return 0;
    }
    return 1;
}

// Per-case precomputed transition matrix:
//   ratio[i][j][k] = (sig_k - sig_j) * (sig_i - sig_j)^-1
static uint16_t sig_arr[MAXQ];
static uint16_t ratio[MAXQ][MAXQ][MAXQ];
static int asg[MAXQ];
static uint64_t dom[MAXQ + 1][MAXQ][MAXW];
static unsigned long long nodes, sols, max_depth, maxsol;
static unsigned long long depth_hist[MAXQ + 1];
static int stop_flag;
static int first_sol[MAXQ];
static int have_first;

static void self_test_formula(void) {
    // Verify F_ij(k) rule matches full 6x6 determinant on all combinations of a few triples
    int test_s[3] = {0, 1, 2};
    for (int i = 0; i < 3; i++) for (int j = 0; j < 3; j++) if (j != i)
        for (int k = 0; k < 3; k++) if (k != i && k != j) {
            for (int t = 0; t < 200; t++) {
                int ci = (t * 37 + 1) % nm;
                int cj = (t * 113 + 7) % nm;
                int ck = (t * 251 + 19) % nm;
                int M[6][6];
                fill_line_rows(M, 0, sig_arr[test_s[i]], ci);
                fill_line_rows(M, 2, sig_arr[test_s[j]], cj);
                fill_line_rows(M, 4, sig_arr[test_s[k]], ck);
                int d6 = det6_nonzero(M);
                int f = mat_add[cj][mat_mul[ratio[test_s[i]][test_s[j]][test_s[k]]][mat_sub[ci][cj]]];
                int gm = (gl_mask[f][ck >> 6] >> (ck & 63)) & 1ULL;
                if (d6 != (int)gm) {
                    fprintf(stderr, "SELF-TEST FAIL: d6=%d gm=%d\n", d6, (int)gm);
                    exit(3);
                }
            }
        }
}

static inline int place(int lvl, int j, int cj) {
    // Assumes dom[lvl] already holds copy of dom[lvl-1], and j is assigned cj.
    // For every previously assigned i != j, and every unassigned k:
    //   exclude C_k with det(C_k - (cj + ratio[i][j][k]*(ci - cj))) == 0
    // AND ALSO symmetrically (same triple, same condition? Yes, because (i,j,k) is symmetric!):
    //   Wait: check symmetry of det([[I,si,Ci],[I,sj,Cj],[I,sk,Ck]]) != 0!
    //   Swapping rows preserves nonzeroness of det, so applying F_{ij}(k) once per unordered pair {i,j}
    //   with the newly placed j covers ALL new triples {i, j, k}!
    int prev[MAXQ], np = 0;
    int unass[MAXQ], nu = 0;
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

static void dfs(int lvl, int depth) {
    if (stop_flag) return;
    nodes++;
    depth_hist[depth]++;
    if ((unsigned long long)depth > max_depth) max_depth = (unsigned long long)depth;
    if (depth == q) {
        if (!verify_pseudo_oval_6x6(sig_arr, asg)) {
            fprintf(stderr, "FATAL: 6x6 VERIFICATION FAILED!\n");
            exit(4);
        }
        sols++;
        if (!have_first) { memcpy(first_sol, asg, q * sizeof(int)); have_first = 1; }
        if (maxsol && sols >= maxsol) stop_flag = 1;
        return;
    }
    int best = -1, bc = 1 << 30;
    for (int k = 0; k < q; k++) {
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
            if (place(lvl + 1, best, c)) dfs(lvl + 1, depth + 1);
            asg[best] = -1;
            if (stop_flag) return;
        }
    }
}

// Check if a found solution is elementary (F_p^2-linear up to PGL(6,p)), by checking whether
// any quotient is regular — actually for our positive control on the regular spread,
// check if C_k is F_p^2-linear (a quadratic polynomial in sigma_k when S is identified with F_p^2)!
static int is_quadratic_over_regular(const uint16_t sig[MAXQ], const int C[MAXQ]) {
    // Over F_p^2 with sig_0=0, sig_1=I, sig_2=alpha, C_0=0, C_1=0, C_2=I:
    // unique conic through (0,0),(I,0),(alpha,I) is C(s) = (s^2 - s) * (alpha^2 - alpha)^-1.
    int a = sig[2];
    int denom = mat_sub[mat_mul[a][a]][a];
    if (mat_det[denom] == 0) return 0;
    int dinv = mat_inv[denom];
    for (int k = 0; k < q; k++) {
        int s = sig[k];
        int expect = mat_mul[mat_sub[mat_mul[s][s]][s]][dinv];
        if (C[k] != expect) return 0;
    }
    return 1;
}

static void solve_case(int cls_id, int reg, int orb_idx, int a_inf, int orb_sz, const int raw_sig[MAXQ]) {
    // Renormalize spread S so that a_inf -> INF (x=0), b_0 -> 0 (t=0), c_0 -> I (t=x).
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
    int be = S[b0];
    for (int c = 0; c <= q; c++) if (!isinf[c]) S[c] = mat_sub[S[c]][be];
    int gi = mat_inv[S[c0]];
    // Collect finite components with sig_0 = 0, sig_1 = I
    sig_arr[0] = 0;
    sig_arr[1] = enc(1, 0, 0, 1);
    int nfin = 2;
    for (int c = 0; c <= q; c++) {
        if (isinf[c] || c == b0 || c == c0) continue;
        sig_arr[nfin++] = mat_mul[gi][S[c]];
    }
    if (nfin != q) { fprintf(stderr, "renorm count error\n"); exit(2); }
    // Verify spread set property
    for (int i = 0; i < q; i++) for (int j = i + 1; j < q; j++) {
        if (mat_det[mat_sub[sig_arr[i]][sig_arr[j]]] == 0) {
            fprintf(stderr, "renorm spread error\n"); exit(2);
        }
    }
    // Precompute ratio[i][j][k] = (sig_k - sig_j) * (sig_i - sig_j)^-1
    for (int i = 0; i < q; i++) for (int j = 0; j < q; j++) if (i != j) {
        int inv_ij = mat_inv[mat_sub[sig_arr[i]][sig_arr[j]]];
        for (int k = 0; k < q; k++) if (k != i && k != j) {
            ratio[i][j][k] = mat_mul[mat_sub[sig_arr[k]][sig_arr[j]]][inv_ij];
        }
    }
    self_test_formula();

    // Initialize domains: all M_2(F_p)
    for (int k = 0; k < q; k++) {
        asg[k] = -1;
        memset(dom[0][k], 0, nw * sizeof(uint64_t));
        for (int c = 0; c < nm; c++) dom[0][k][c >> 6] |= 1ULL << (c & 63);
    }
    nodes = sols = max_depth = 0;
    memset(depth_hist, 0, sizeof depth_hist);
    stop_flag = 0; have_first = 0;

    int matI = enc(1, 0, 0, 1);
    memcpy(dom[1], dom[0], (size_t)q * MAXW * sizeof(uint64_t));
    int ok = place(1, 0, 0);
    if (ok) { memcpy(dom[2], dom[1], (size_t)q * MAXW * sizeof(uint64_t)); ok = place(2, 1, matI ? 0 : 0); } // C_1 = 0
    if (ok) { memcpy(dom[3], dom[2], (size_t)q * MAXW * sizeof(uint64_t)); ok = place(3, 2, matI); }
    if (ok) dfs(3, 3);

    int quad = (have_first && reg) ? is_quadratic_over_regular(sig_arr, first_sol) : -1;
    printf("CASE cls=%2d reg=%d orb=%2d line=%2d orbesz=%2d sols=%llu max_depth=%llu nodes=%llu quad=%d\n",
           cls_id, reg, orb_idx, a_inf, orb_sz, sols, max_depth, nodes, quad);
    fflush(stdout);
}

int main(int argc, char **argv) {
    if (argc < 2) {
        fprintf(stderr, "usage: %s <classes.txt> [nonreg|all] [maxsol] [only_cls] [only_orb]\n", argv[0]);
        return 1;
    }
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
    unsigned long long tot_cases = 0, tot_nodes = 0, nonreg_sols = 0, reg_sols = 0;
    unsigned long long global_max_depth_nonreg = 0;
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
            tot_cases++;
            tot_nodes += nodes;
            if (reg) reg_sols += sols;
            else {
                nonreg_sols += sols;
                if (max_depth > global_max_depth_nonreg) global_max_depth_nonreg = max_depth;
            }
        }
    }
    fclose(f);
    printf("SUMMARY p=%d mode=%s cases=%llu total_nodes=%llu reg_sols=%llu nonreg_sols=%llu max_depth_nonreg=%llu\n",
           p, mode, tot_cases, tot_nodes, reg_sols, nonreg_sols, global_max_depth_nonreg);
    return 0;
}
