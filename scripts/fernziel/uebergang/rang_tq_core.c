/* rang_tq_core.c -- C99-Kern fuer rang_tq.py / ausduennen.py (Auftrag UEBERGANG-TQ).
 * r=2-Rangkonstruktion A_T = { w in Q^n : T_i u_{w_i} linear abhaengig }, q = s+1,
 * Dim = n+1; Statistik beliebiger 2-Flaechen-ueberdeckender Mengen A in Q^n.
 *
 * Modi (T jeweils via stdin: n*(2*Dim) Zahlen, je Spalte i erst P_i, dann R_i):
 *   enum s n [arrayout]          volle Aufzaehlung, Lemma-Pruefung, Statistik
 *   thin s n orderseed [out]     A_T aufbauen, gierig ausduennen (orderseed 0 = lex), Statistik
 *   file q n path                Array-Datei lesen (Duplikate entfernt), Statistik
 *   thinfile q n path orderseed [out]   Array-Datei ausduennen, Statistik
 *   mc s n nsamples wseed nchk   Monte-Carlo (Woerter via splitmix64(wseed), Rueckweisung)
 * Ausgabe: key=value Zeilen.  gcc -O2 -std=c99.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

static int S, Q, NC, DIM;           /* field size, alphabet, columns, ambient dim */
static int ADD[16][16], MUL[16][16], NEG[16], INV[16];
static int *Tvec;                   /* Tvec[(i*Q + a)*DIM + k] = T_i u_a */
static int *Yvec;                   /* Yvec[(i*Q + a)*DIM + k] = y for symbol a in column i */
static int *Pm, *Rm;

static void field_init(int s) {
    S = s;
    int deg = 0, poly = 0;
    if (s == 4) { deg = 2; poly = 0x7; }
    if (s == 8) { deg = 3; poly = 0xB; }
    for (int a = 0; a < s; a++) for (int b = 0; b < s; b++) {
        if (deg == 0) { ADD[a][b] = (a + b) % s; MUL[a][b] = (a * b) % s; }
        else {
            ADD[a][b] = a ^ b;
            int r = 0, x = a, y = b;
            while (y) { if (y & 1) r ^= x; y >>= 1; x <<= 1; if (x & (1 << deg)) x ^= poly; }
            MUL[a][b] = r;
        }
    }
    for (int a = 0; a < s; a++) {
        for (int b = 0; b < s; b++) if (ADD[a][b] == 0) NEG[a] = b;
        INV[a] = 0; for (int b = 0; b < s; b++) if (MUL[a][b] == 1) INV[a] = b;
    }
    if (!(s == 2 || s == 3 || s == 4 || s == 5 || s == 7 || s == 8)) { fprintf(stderr, "s nicht unterstuetzt\n"); exit(2); }
}

static void read_T(void) {
    Pm = malloc(sizeof(int) * NC * DIM); Rm = malloc(sizeof(int) * NC * DIM);
    for (int i = 0; i < NC; i++) {
        for (int k = 0; k < DIM; k++) if (scanf("%d", &Pm[i * DIM + k]) != 1) { fprintf(stderr, "T lesen\n"); exit(2); }
        for (int k = 0; k < DIM; k++) if (scanf("%d", &Rm[i * DIM + k]) != 1) { fprintf(stderr, "T lesen\n"); exit(2); }
    }
    Tvec = malloc(sizeof(int) * NC * Q * DIM); Yvec = malloc(sizeof(int) * NC * Q * DIM);
    for (int i = 0; i < NC; i++) for (int a = 0; a < Q; a++) for (int k = 0; k < DIM; k++) {
        int p = Pm[i * DIM + k], r = Rm[i * DIM + k];
        int v, y;
        if (a < S) { v = ADD[p][MUL[a][r]]; y = r; }      /* u_a=(1,a), u'=(0,1) */
        else { v = r; y = p; }                            /* u_s=(0,1), u'=(1,0) */
        Tvec[(i * Q + a) * DIM + k] = v; Yvec[(i * Q + a) * DIM + k] = y;
    }
}

/* rank of m rows (each DIM long) in M (destroyed) */
static int rank_rows(int *M, int m) {
    int r = 0;
    for (int c = 0; c < DIM && r < m; c++) {
        int p = -1;
        for (int i = r; i < m; i++) if (M[i * DIM + c]) { p = i; break; }
        if (p < 0) continue;
        if (p != r) for (int k = 0; k < DIM; k++) { int t = M[p * DIM + k]; M[p * DIM + k] = M[r * DIM + k]; M[r * DIM + k] = t; }
        int iv = INV[M[r * DIM + c]];
        for (int k = c; k < DIM; k++) M[r * DIM + k] = MUL[iv][M[r * DIM + k]];
        for (int i = r + 1; i < m; i++) {
            int f = M[i * DIM + c];
            if (!f) continue;
            int nf = NEG[f];
            for (int k = c; k < DIM; k++) M[i * DIM + k] = ADD[M[i * DIM + k]][MUL[nf][M[r * DIM + k]]];
        }
        r++;
    }
    return r;
}

/* reduced row echelon; returns rank, pivcol[] */
static int rref(int *M, int m, int *pivcol) {
    int r = 0;
    for (int c = 0; c < DIM && r < m; c++) {
        int p = -1;
        for (int i = r; i < m; i++) if (M[i * DIM + c]) { p = i; break; }
        if (p < 0) continue;
        if (p != r) for (int k = 0; k < DIM; k++) { int t = M[p * DIM + k]; M[p * DIM + k] = M[r * DIM + k]; M[r * DIM + k] = t; }
        int iv = INV[M[r * DIM + c]];
        for (int k = 0; k < DIM; k++) M[r * DIM + k] = MUL[iv][M[r * DIM + k]];
        for (int i = 0; i < m; i++) {
            if (i == r) continue;
            int f = M[i * DIM + c];
            if (!f) continue;
            int nf = NEG[f];
            for (int k = 0; k < DIM; k++) M[i * DIM + k] = ADD[M[i * DIM + k]][MUL[nf][M[r * DIM + k]]];
        }
        pivcol[r] = c; r++;
    }
    return r;
}

/* normal vector h of hyperplane spanned by n independent rows (rank n = DIM-1). */
static void normal_vec(const int *rows, int *h) {
    int M[16 * 16], piv[16];
    memcpy(M, rows, sizeof(int) * NC * DIM);
    int r = rref(M, NC, piv);
    if (r != NC) { fprintf(stderr, "normal_vec: rank %d\n", r); exit(3); }
    int isp[16] = {0}; for (int i = 0; i < r; i++) isp[piv[i]] = 1;
    int f = -1; for (int c = 0; c < DIM; c++) if (!isp[c]) { f = c; break; }
    for (int c = 0; c < DIM; c++) h[c] = 0;
    h[f] = 1;
    for (int i = 0; i < r; i++) h[piv[i]] = NEG[M[i * DIM + f]];
}

static int dot(const int *a, const int *b) {
    int r = 0; for (int k = 0; k < DIM; k++) r = ADD[r][MUL[a[k]][b[k]]]; return r;
}

static int pc(unsigned x) { int r = 0; while (x) { r += x & 1; x >>= 1; } return r; }
static long long ipow(long long b, int e) { long long r = 1; while (e--) r *= b; return r; }

static uint64_t sm_state;
static uint64_t splitmix(void) {
    uint64_t z = (sm_state += 0x9E3779B97F4A7C15ULL);
    z = (z ^ (z >> 30)) * 0xBF58476D1CE4E5B9ULL;
    z = (z ^ (z >> 27)) * 0x94D049BB133111EBULL;
    return z ^ (z >> 31);
}
static uint64_t rand_below(uint64_t m) {   /* exakt gleichverteilt (Rueckweisung) */
    uint64_t lim = UINT64_MAX - (UINT64_MAX % m);
    uint64_t x; do x = splitmix(); while (x >= lim); return x % m;
}


/* Dmax_struct: max |S| (S Teilmenge der Spalten) mit dim(sum_{b in S} T_b(K^2)) <= n = DIM-1.
 * Fuer w nicht in A gilt deterministisch D(w) <= Dmax_struct (Y_b in X fuer b mit Treffer). */
static int dmax_struct(void) {
    int best = 0;
    int M[32 * 16];
    for (long mask = 1; mask < (1L << NC); mask++) {
        int m = 0, k = 0;
        for (int b = 0; b < NC; b++) if (mask >> b & 1) {
            memcpy(M + m * DIM, Pm + b * DIM, sizeof(int) * DIM); m++;
            memcpy(M + m * DIM, Rm + b * DIM, sizeof(int) * DIM); m++;
            k++;
        }
        if (k > best && rank_rows(M, m) <= NC) best = k;
    }
    return best;
}

/* ---------- generic statistics on bitmap A over Q^n ---------- */
static long long QN;                  /* q^n */
static long long STR[16];             /* stride of column i: q^(n-1-i) (column 0 most significant) */
static unsigned char *Abits;

static inline int digit(long long idx, int i) { return (int)((idx / STR[i]) % Q); }

static void word_vecs(long long idx, int *rows) {
    for (int i = 0; i < NC; i++) {
        int a = digit(idx, i);
        memcpy(rows + i * DIM, Tvec + (i * Q + a) * DIM, sizeof(int) * DIM);
    }
}

static void build_rank_A(void) {
    int M[16 * 16];
    for (long long idx = 0; idx < QN; idx++) {
        word_vecs(idx, M);
        Abits[idx] = (rank_rows(M, NC) < NC) ? 1 : 0;
    }
}

/* remove digits i<j from idx -> index in Q^(n-2) */
static long long rem2(long long idx, int i, int j) {
    long long r = 0;
    for (int c = 0; c < NC; c++) { if (c == i || c == j) continue; r = r * Q + digit(idx, c); }
    return r;
}
static long long rem1(long long idx, int c) {
    long long hi = idx / (STR[c] * Q), lo = idx % STR[c];
    return hi * STR[c] + lo;
}

static void print_row(FILE *f, long long idx) {
    for (int i = 0; i < NC; i++) fprintf(f, i ? " %d" : "%d", digit(idx, i));
    fputc('\n', f);
}

static void write_array(const char *path) {
    FILE *f = fopen(path, "w"); if (!f) { perror(path); exit(2); }
    for (long long idx = 0; idx < QN; idx++) if (Abits[idx]) print_row(f, idx);
    fclose(f);
}

static void stats(int lemma) {
    int n = NC, q = Q;
    long long B = ipow(q, n - 2), N = 0;
    for (long long idx = 0; idx < QN; idx++) N += Abits[idx];
    long long d = N - B, J = (long long)n * (n - 1) / 2;
    printf("N=%lld\nB=%lld\nd=%lld\nV=%lld\n", N, B, d, QN - N);
    /* faces */
    long long nf = ipow(q, n - 2);
    long long *mh = calloc(q * q + 1, sizeof(long long));
    long long Cface = 0, uncovered = 0, uniq_row = -1;
    int *m = malloc(sizeof(int) * nf), *am = malloc(sizeof(int) * nf), *bm = malloc(sizeof(int) * nf);
    for (int i = 0; i < n; i++) for (int j = i + 1; j < n; j++) {
        memset(m, 0, sizeof(int) * nf); memset(am, 0, sizeof(int) * nf); memset(bm, 0, sizeof(int) * nf);
        for (long long idx = 0; idx < QN; idx++) if (Abits[idx]) {
            long long f = rem2(idx, i, j);
            m[f]++; am[f] |= 1 << digit(idx, i); bm[f] |= 1 << digit(idx, j);
        }
        for (long long f = 0; f < nf; f++) {
            mh[m[f]]++;
            if (m[f] == 0) uncovered++;
            Cface += (long long)pc(am[f]) * pc(bm[f]) - m[f];
        }
        if (uniq_row < 0) {
            for (long long idx = 0; idx < QN && uniq_row < 0; idx++) if (Abits[idx] && m[rem2(idx, i, j)] == 1) uniq_row = idx;
        }
    }
    printf("faces=%lld\nuncovered_faces=%lld\nCface=%lld\n", J * nf, uncovered, Cface);
    printf("mF_hist="); for (int k = 0; k <= q * q; k++) printf(k ? ",%lld" : "%lld", mh[k]); printf("\n");
    printf("uniq_row="); if (uniq_row >= 0) { for (int i = 0; i < n; i++) printf(i ? " %d" : "%d", digit(uniq_row, i)); } printf("\n");
    free(m); free(am); free(bm); free(mh);
    /* line counts: lc[b][idx with digit b = 0] */
    unsigned char *lc = calloc((size_t)n * QN, 1);
    for (long long idx = 0; idx < QN; idx++) if (Abits[idx])
        for (int b = 0; b < n; b++) lc[(size_t)b * QN + idx - digit(idx, b) * STR[b]]++;
    long long full = 0;
    for (int b = 0; b < n; b++) for (long long idx = 0; idx < QN; idx++)
        if (digit(idx, b) == 0 && lc[(size_t)b * QN + idx] == q) full++;
    long long *Dh = calloc(n + 1, sizeof(long long));
    long long Ttot = 0, C = 0, open = 0, viol = 0, lemma_checked = 0, multi = 0;
    int rows[16 * 16], h[16];
    for (long long idx = 0; idx < QN; idx++) if (!Abits[idx]) {
        int D = 0;
        int cnt[16];
        for (int b = 0; b < n; b++) { cnt[b] = lc[(size_t)b * QN + idx - digit(idx, b) * STR[b]]; if (cnt[b] > 0) D++; if (cnt[b] > 1) multi++; }
        Dh[D]++; Ttot += D; C += (long long)D * (D - 1) / 2; open += (long long)D * (D - 1) / 2 * (n - D);
        if (lemma) {
            word_vecs(idx, rows);
            normal_vec(rows, h);
            for (int b = 0; b < n; b++) {
                int yin = dot(h, Yvec + (b * Q + digit(idx, b)) * DIM) == 0;
                if (cnt[b] != yin) viol++;
                lemma_checked++;
            }
        }
    }
    printf("full_lines=%lld\nTtot=%lld\nC=%lld\nopen=%lld\n", full, Ttot, C, open);
    printf("lines_outside_with_ge2_Apoints=%lld\n", multi);
    long long L = q * J * d - C;
    printf("L=%lld\n", L);
    printf("D_hist="); for (int k = 0; k <= n; k++) printf(k ? ",%lld" : "%lld", Dh[k]); printf("\n");
    if (lemma) printf("lemma_checked=%lld\nlemma_violations=%lld\n", lemma_checked, viol);
    free(Dh); free(lc);
    /* slices */
    long long QM = QN / q;
    unsigned char *Sb = malloc(QM), *near = malloc(QM);
    long long STRm[16];
    for (int i = 0; i < n - 1; i++) STRm[i] = ipow(q, n - 2 - i);
    for (int c = 0; c < n; c++) for (int al = 0; al < q; al++) {
        memset(Sb, 0, QM); memset(near, 0, QM);
        long long sz = 0;
        for (long long idx = 0; idx < QN; idx++) if (Abits[idx] && digit(idx, c) == al) { Sb[rem1(idx, c)] = 1; sz++; }
        for (long long v = 0; v < QM; v++) if (Sb[v]) {
            near[v] = 1;
            for (int i = 0; i < n - 1; i++) {
                int dv = (int)((v / STRm[i]) % q);
                long long base = v - dv * STRm[i];
                for (int a = 0; a < q; a++) near[base + a * STRm[i]] = 1;
            }
        }
        long long nn = 0; for (long long v = 0; v < QM; v++) nn += near[v];
        long long H = QM - nn, hr = 0, noniso = 0;
        for (long long idx = 0; idx < QN; idx++) if (Abits[idx] && digit(idx, c) != al) {
            if (near[rem1(idx, c)]) noniso++; else hr++;
        }
        int zero = -1;
        if (lemma) { zero = 1; for (int k = 0; k < DIM; k++) if (Tvec[(c * Q + al) * DIM + k]) zero = 0; }
        printf("slice=%d,%d,%lld,%lld,%lld,%lld,%d\n", c, al, sz, H, hr, noniso, zero);
    }
    free(Sb); free(near);
}

/* greedy thinning: rows of A in given order; delete if every 2-face through it keeps another point */
static void thin(long long orderseed) {
    int n = NC, q = Q;
    long long nf = ipow(q, n - 2);
    int J = n * (n - 1) / 2;
    unsigned char *fc = calloc((size_t)J * nf, 1);
    long long cntA = 0;
    for (long long idx = 0; idx < QN; idx++) if (Abits[idx]) {
        cntA++;
        int p = 0;
        for (int i = 0; i < n; i++) for (int j = i + 1; j < n; j++, p++) fc[(size_t)p * nf + rem2(idx, i, j)]++;
    }
    long long *ord = malloc(sizeof(long long) * cntA), k = 0;
    for (long long idx = 0; idx < QN; idx++) if (Abits[idx]) ord[k++] = idx;
    if (orderseed) {
        sm_state = (uint64_t)orderseed;
        for (long long i = cntA - 1; i > 0; i--) { long long j = (long long)rand_below((uint64_t)i + 1); long long t = ord[i]; ord[i] = ord[j]; ord[j] = t; }
    }
    long long del = 0;
    long long fidx[64];
    for (long long r = 0; r < cntA; r++) {
        long long idx = ord[r];
        int ok = 1, p = 0;
        for (int i = 0; i < n; i++) for (int j = i + 1; j < n; j++, p++) {
            fidx[p] = rem2(idx, i, j);
            if (fc[(size_t)p * nf + fidx[p]] < 2) ok = 0;
        }
        if (ok) {
            Abits[idx] = 0; del++;
            for (p = 0; p < J; p++) fc[(size_t)p * nf + fidx[p]]--;
        }
    }
    printf("N_before=%lld\nthin_deleted=%lld\n", cntA, del);
    free(fc); free(ord);
}

static void setup(int q, int n) {
    Q = q; NC = n; DIM = n + 1;
    QN = ipow(q, n);
    for (int i = 0; i < n; i++) STR[i] = ipow(q, n - 1 - i);
    Abits = calloc(QN, 1);
}

static void read_file(const char *path) {
    FILE *f = fopen(path, "r"); if (!f) { perror(path); exit(2); }
    long long rows = 0, dup = 0;
    int v[16];
    while (1) {
        int ok = 1;
        for (int i = 0; i < NC; i++) if (fscanf(f, "%d", &v[i]) != 1) { ok = 0; break; }
        if (!ok) break;
        long long idx = 0;
        for (int i = 0; i < NC; i++) { if (v[i] < 0 || v[i] >= Q) { fprintf(stderr, "Symbol ausserhalb\n"); exit(2); } idx = idx * Q + v[i]; }
        rows++;
        if (Abits[idx]) dup++; else Abits[idx] = 1;
    }
    fclose(f);
    printf("rows_read=%lld\nduplicates=%lld\n", rows, dup);
}

/* Monte Carlo */
static void mc(long long ns, long long wseed, long long nchk) {
    int n = NC, q = Q;
    sm_state = (uint64_t)wseed;
    long long inA = 0, out = 0, viol = 0, multi = 0, chk_pts = 0, chk_mis = 0;
    long double sc2 = 0, sc2sq = 0, sop = 0, sopsq = 0, sopc2 = 0, sD = 0, sDsq = 0;
    long long *Dh = calloc(n + 1, sizeof(long long));
    int w[16], rows[16 * 16], M[16 * 16], G[16 * 16], piv[16], Inv[16 * 16];
    for (long long t = 0; t < ns; t++) {
        for (int i = 0; i < n; i++) w[i] = (int)rand_below(q);
        for (int i = 0; i < n; i++) memcpy(rows + i * DIM, Tvec + (i * Q + w[i]) * DIM, sizeof(int) * DIM);
        memcpy(M, rows, sizeof(int) * n * DIM);
        if (rank_rows(M, n) < n) { inA++; continue; }
        out++;
        /* complete basis: rows x_1..x_n, z=e_f */
        memcpy(M, rows, sizeof(int) * n * DIM);
        rref(M, n, piv);
        int isp[16] = {0}; for (int i = 0; i < n; i++) isp[piv[i]] = 1;
        int f = -1; for (int c = 0; c < DIM; c++) if (!isp[c]) { f = c; break; }
        /* G rows: x_1..x_n, e_f ; invert G (DIM x DIM), augmented */
        int aug[16 * 32];
        for (int i = 0; i < DIM; i++) for (int k = 0; k < 2 * DIM; k++) {
            int val;
            if (k < DIM) val = (i < n) ? rows[i * DIM + k] : (k == f);
            else val = (k - DIM == i);
            aug[i * 2 * DIM + k] = val;
        }
        for (int c = 0; c < DIM; c++) {
            int p = -1; for (int i = c; i < DIM; i++) if (aug[i * 2 * DIM + c]) { p = i; break; }
            if (p < 0) { fprintf(stderr, "singulaer\n"); exit(3); }
            if (p != c) for (int k = 0; k < 2 * DIM; k++) { int tt = aug[p * 2 * DIM + k]; aug[p * 2 * DIM + k] = aug[c * 2 * DIM + k]; aug[c * 2 * DIM + k] = tt; }
            int iv = INV[aug[c * 2 * DIM + c]];
            for (int k = 0; k < 2 * DIM; k++) aug[c * 2 * DIM + k] = MUL[iv][aug[c * 2 * DIM + k]];
            for (int i = 0; i < DIM; i++) if (i != c && aug[i * 2 * DIM + c]) {
                int nf2 = NEG[aug[i * 2 * DIM + c]];
                for (int k = 0; k < 2 * DIM; k++) aug[i * 2 * DIM + k] = ADD[aug[i * 2 * DIM + k]][MUL[nf2][aug[c * 2 * DIM + k]]];
            }
        }
        for (int i = 0; i < DIM; i++) for (int k = 0; k < DIM; k++) Inv[i * DIM + k] = aug[i * 2 * DIM + DIM + k];
        /* coordinates of row vector v: c_j = sum_k v_k Inv[k][j]  (v = c * G) */
        int D = 0, cnt[16];
        for (int b = 0; b < n; b++) {
            cnt[b] = 0;
            for (int a = 0; a < q; a++) if (a != w[b]) {
                const int *v = Tvec + (b * Q + a) * DIM;
                int cb = 0, cz = 0;
                for (int k = 0; k < DIM; k++) { cb = ADD[cb][MUL[v[k]][Inv[k * DIM + b]]]; cz = ADD[cz][MUL[v[k]][Inv[k * DIM + n]]]; }
                if (cb == 0 && cz == 0) cnt[b]++;
            }
            if (cnt[b]) D++;
            if (cnt[b] > 1) multi++;
            /* lemma: y_b in X <=> z-coordinate 0 */
            const int *y = Yvec + (b * Q + w[b]) * DIM;
            int cz = 0; for (int k = 0; k < DIM; k++) cz = ADD[cz][MUL[y[k]][Inv[k * DIM + n]]];
            if (cnt[b] != (cz == 0)) viol++;
        }
        if (chk_pts < nchk) {   /* direct rank cross-check of all n(q-1) line points */
            chk_pts++;
            for (int b = 0; b < n; b++) {
                int c2 = 0;
                for (int a = 0; a < q; a++) if (a != w[b]) {
                    memcpy(G, rows, sizeof(int) * n * DIM);
                    memcpy(G + b * DIM, Tvec + (b * Q + a) * DIM, sizeof(int) * DIM);
                    if (rank_rows(G, n) < n) c2++;
                }
                if (c2 != cnt[b]) chk_mis++;
            }
        }
        Dh[D]++;
        long double c2v = (long double)D * (D - 1) / 2, opv = c2v * (n - D);
        sc2 += c2v; sc2sq += c2v * c2v; sop += opv; sopsq += opv * opv; sopc2 += opv * c2v; sD += D; sDsq += (long double)D * D;
    }
    printf("samples=%lld\ninA=%lld\nout=%lld\n", ns, inA, out);
    printf("sum_D=%.0Lf\nsum_D2=%.0Lf\nsum_c2=%.0Lf\nsum_c2sq=%.0Lf\nsum_op=%.0Lf\nsum_opsq=%.0Lf\nsum_opc2=%.0Lf\n", sD, sDsq, sc2, sc2sq, sop, sopsq, sopc2);
    printf("D_hist="); for (int k = 0; k <= n; k++) printf(k ? ",%lld" : "%lld", Dh[k]); printf("\n");
    printf("lemma_checked=%lld\nlemma_violations=%lld\nlines_outside_with_ge2_Apoints=%lld\n", out * n, viol, multi);
    printf("direct_check_points=%lld\ndirect_check_mismatch=%lld\n", chk_pts, chk_mis);
}

int main(int argc, char **argv) {
    if (argc < 4) { fprintf(stderr, "usage, see header\n"); return 2; }
    const char *mode = argv[1];
    if (!strcmp(mode, "enum") || !strcmp(mode, "thin") || !strcmp(mode, "mc")) {
        int s = atoi(argv[2]), n = atoi(argv[3]);
        field_init(s); setup(s + 1, n); read_T();
        printf("Dmax_struct=%d\n", dmax_struct());
        if (!strcmp(mode, "mc")) { mc(atoll(argv[4]), atoll(argv[5]), atoll(argv[6])); return 0; }
        build_rank_A();
        if (!strcmp(mode, "enum")) { stats(1); if (argc > 4) write_array(argv[4]); }
        else { thin(atoll(argv[4])); stats(0); if (argc > 5) write_array(argv[5]); }
    } else if (!strcmp(mode, "file") || !strcmp(mode, "thinfile")) {
        int q = atoi(argv[2]), n = atoi(argv[3]);
        Q = q; setup(q, n); read_file(argv[4]);
        if (!strcmp(mode, "thinfile")) { thin(atoll(argv[5])); stats(0); if (argc > 6) write_array(argv[6]); }
        else stats(0);
    } else { fprintf(stderr, "mode?\n"); return 2; }
    return 0;
}
