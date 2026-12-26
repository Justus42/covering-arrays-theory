// dd_cone.c: Independent determinant-cone matrix-arc solver (Lemma DD) for p=5.
// Uses precomputed 625x625 GL-difference bitsets (10 x uint64_t) and affine matrix
// interpolants P_{ik}(j) = C_i + (C_k - C_i)(sig_k - sig_i)^{-1}(sig_j - sig_i).
// Completely independent of Opus's dd.c (point-incidence counting) and z2add.c.
//
// Input (stdin):
//   p m
//   m lines: id typ m11 m12 m21 m22   (same format as hall.py)
//   optional: k idx_0 idx_1 ... idx_{k-1}  (active subset; first 3 normalized to 0, 0, I)
// Call: ./dd_cone [maxsol] [dump_depth7_path]
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

#define P 5
#define Q 25
#define NC 625
#define W 10
#define MM 30

typedef struct { int a[4]; } M2;
static M2 mats[NC];
static int ptab[NC][NC], mtab[NC][NC], ttab[NC][NC], invt[NC], dett[NC];
static uint64_t gl_diff[NC][W];

static int enc(M2 m) {
    int r = 0;
    for (int i = 0; i < 4; i++) r = r * P + ((m.a[i] % P + P) % P);
    return r;
}
static int mdet(M2 m) { return ((m.a[0]*m.a[3] - m.a[1]*m.a[2]) % P + P) % P; }
static M2 madd(M2 a, M2 b, int s) {
    M2 r;
    for (int i = 0; i < 4; i++) r.a[i] = (a.a[i] + s * b.a[i] + P) % P;
    return r;
}
static M2 mmul(M2 a, M2 b) {
    M2 r = {{0,0,0,0}};
    for (int i = 0; i < 2; i++)
        for (int j = 0; j < 2; j++)
            for (int k = 0; k < 2; k++)
                r.a[2*i+j] = (r.a[2*i+j] + a.a[2*i+k]*b.a[2*k+j]) % P;
    return r;
}
static int modinv(int x) { for (int e = 1; e < P; e++) if (x * e % P == 1) return e; return -1; }

static void init_tables(void) {
    for (int i = 0; i < NC; i++) {
        int b = i;
        for (int j = 3; j >= 0; j--) { mats[i].a[j] = b % P; b /= P; }
        dett[i] = mdet(mats[i]);
    }
    for (int i = 0; i < NC; i++) {
        if (dett[i]) {
            int e = modinv(dett[i]);
            M2 iv = {{ mats[i].a[3]*e%P, (P-mats[i].a[1])*e%P, (P-mats[i].a[2])*e%P, mats[i].a[0]*e%P }};
            invt[i] = enc(iv);
        } else invt[i] = -1;
    }
    for (int i = 0; i < NC; i++) {
        for (int j = 0; j < NC; j++) {
            ptab[i][j] = enc(madd(mats[i], mats[j], 1));
            mtab[i][j] = enc(madd(mats[i], mats[j], -1));
            ttab[i][j] = enc(mmul(mats[i], mats[j]));
        }
    }
    for (int i = 0; i < NC; i++)
        for (int j = 0; j < NC; j++)
            if (dett[mtab[j][i]]) gl_diff[i][j >> 6] |= 1ULL << (j & 63);
}

static int na, m_in, sg[MM], act[MM], rmat[MM][MM][MM];
static int asg[MM];
static uint64_t dom[MM+1][MM][W];
static unsigned long long hist[MM+2], nodes = 0, sols = 0, maxsol = 0;
static int stop = 0;
static FILE *dumpf = NULL;

static inline int popc(const uint64_t *d) {
    int s = 0;
    for (int w = 0; w < W; w++) s += __builtin_popcountll(d[w]);
    return s;
}

static int verify_sol(void) {
    // Independent check: verify det(C_k - P_{ij}(k)) != 0 for all distinct triples (i,j,k)
    for (int i = 0; i < na; i++)
        for (int j = i + 1; j < na; j++)
            for (int k = 0; k < na; k++) if (k != i && k != j) {
                int Pijk = ptab[asg[i]][ttab[mtab[asg[j]][asg[i]]][rmat[i][j][k]]];
                if (!dett[mtab[asg[k]][Pijk]]) return 0;
            }
    return 1;
}

static int place(int L, int j, int v) {
    for (int i = 0; i < na; i++) if (i != j && asg[i] >= 0) {
        for (int k = 0; k < na; k++) if (k != j && asg[k] < 0) {
            int Pijk = ptab[asg[i]][ttab[mtab[v][asg[i]]][rmat[i][j][k]]];
            uint64_t *dd = dom[L][k];
            const uint64_t *B = gl_diff[Pijk];
            uint64_t any = 0;
            for (int w = 0; w < W; w++) { dd[w] &= B[w]; any |= dd[w]; }
            if (!any) return 0;
        }
    }
    return 1;
}

static void dfs(int L, int depth) {
    if (stop) return;
    nodes++;
    hist[depth]++;
    if (depth == 7 && dumpf) {
        for (int k = 0; k < na; k++) {
            fprintf(dumpf, "%d ", asg[k]);
            if (asg[k] < 0) {
                for (int w = 0; w < W; w++) fprintf(dumpf, "%llx ", (unsigned long long)dom[L][k][w]);
            }
        }
        fprintf(dumpf, "\n");
    }
    if (depth == na) {
        if (!verify_sol()) { fprintf(stderr, "VERIFY FAIL\n"); exit(2); }
        sols++;
        if (maxsol && sols >= maxsol) stop = 1;
        return;
    }
    int best = -1, bc = 1 << 30;
    for (int k = 0; k < na; k++) if (asg[k] < 0) {
        int c = popc(dom[L][k]);
        if (c < bc) { bc = c; best = k; }
    }
    if (bc == 0) return;
    for (int w = 0; w < W; w++) {
        uint64_t bits = dom[L][best][w];
        while (bits) {
            int b = __builtin_ctzll(bits);
            bits &= bits - 1;
            int v = (w << 6) + b;
            memcpy(dom[L+1], dom[L], sizeof(dom[0]));
            if (place(L+1, best, v)) {
                asg[best] = v;
                dfs(L+1, depth + 1);
                asg[best] = -1;
            }
            if (stop) return;
        }
    }
}

int main(int argc, char **argv) {
    int p;
    maxsol = argc > 1 ? strtoull(argv[1], 0, 10) : 0;
    if (argc > 2) dumpf = fopen(argv[2], "w");
    init_tables();
    if (scanf("%d %d", &p, &m_in) != 2 || p != P) return 1;
    int all_sg[MM];
    for (int j = 0; j < m_in; j++) {
        int id; char ty[4]; M2 m;
        if (scanf("%d %3s %d %d %d %d", &id, ty, &m.a[0], &m.a[1], &m.a[2], &m.a[3]) != 6) return 1;
        all_sg[j] = enc(m);
    }
    int k;
    if (scanf("%d", &k) == 1) {
        na = k;
        for (int i = 0; i < k; i++) if (scanf("%d", &act[i]) != 1) return 1;
    } else {
        na = m_in;
        for (int i = 0; i < m_in; i++) act[i] = i;
    }
    for (int i = 0; i < na; i++) sg[i] = all_sg[act[i]];
    for (int i = 0; i < na; i++)
        for (int j = 0; j < na; j++) if (i != j) {
            int d = mtab[sg[j]][sg[i]];
            if (invt[d] < 0) { fprintf(stderr, "non-spread input\n"); return 2; }
            for (int r = 0; r < na; r++)
                rmat[i][j][r] = ttab[invt[d]][mtab[sg[r]][sg[i]]];
        }
    for (int i = 0; i < na; i++) {
        asg[i] = -1;
        memset(dom[0][i], 0, sizeof(dom[0][i]));
        for (int c = 0; c < NC; c++) dom[0][i][c >> 6] |= 1ULL << (c & 63);
    }
    int I = P*P*P + 1;
    int ok = 1;
    for (int j = 0; j < 3; j++) {
        int v = (j == 2 ? I : 0);
        if (!place(0, j, v)) { ok = 0; break; }
        asg[j] = v;
    }
    if (ok) dfs(0, 3);
    if (dumpf) fclose(dumpf);
    printf("depths");
    for (int i = 0; i <= na; i++) if (hist[i]) printf(" %d:%llu", i, hist[i]);
    printf("\n");
    printf("sols=%llu nodes=%llu status=%s\n", sols, nodes, stop ? "stopped" : "done");
    return 0;
}
