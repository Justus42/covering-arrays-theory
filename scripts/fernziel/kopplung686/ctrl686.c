/* ctrl686.c -- positive/negative control of the coupling balance on an explicit array.
 * Usage: ./ctrl686 FILE q      (t = q, n = q + 2 columns, symbols 0..q-1)
 * Checks (exact integers):  strength q (all C(n,q) projections complete), and with
 *   Z = sum over 2-faces of delta_F, R = line repeats, X = sum C(t(w),2), G = sum_{t>=1} C(t-1,2),
 *   H0 = #{w not in A : t(w) = 0}, d = |A| - q^q (A = distinct rows):
 *  C1 sum_C k_C = C(n,3) d          C2 sum_C Z_C = q Z            C3 sum_C r_C = C(q+1,2) R
 *  C4 sum_C T_C = sum_w C(t,3)      C5 3 sum_C T_C <= n G         C6 X = q C(n,2) d - Z
 *  C7 [q C(n,2) - (q^2+q-1)] d = (q-1) q^q + Z + G - q R + H0
 *  C8 Z + G - q R >= C(n,3) d       C9 identity (I_q) on every section
 *  C10 (Kq) with c = q on every section:  H Z_C + AL T_C - BE r_C >= H q k_C
 * Exit 0 iff all checks pass; exit 3 if the array is not a CA of strength q. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
typedef long long ll;
static int q, n; static ll Qn;
static int *rows; static ll N;
static int cmpll(const void *a, const void *b) { ll x = *(const ll *)a, y = *(const ll *)b; return x < y ? -1 : x > y; }
static ll ipow(int b, int e) { ll r = 1; while (e--) r *= b; return r; }
static ll binom(ll a, int b) { if (a < b || a < 0) return 0; ll r = 1; for (int i = 0; i < b; i++) r = r * (a - i) / (i + 1); return r; }
static int fails = 0;
static void check(const char *name, int ok, const char *detail) { printf("%-4s %s  %s\n", ok ? "OK" : "FAIL", name, detail); if (!ok) fails++; }
int main(int argc, char **argv) {
    if (argc < 3) { fprintf(stderr, "usage: ctrl686 FILE q\n"); return 2; }
    q = atoi(argv[2]); n = q + 2; Qn = ipow(q, n);
    FILE *f = fopen(argv[1], "r"); if (!f) { perror("open"); return 2; }
    ll cap = 1 << 20, cnt = 0; ll *codes = malloc(cap * sizeof(ll)); int v[16];
    for (;;) { int i; for (i = 0; i < n; i++) if (fscanf(f, "%d", &v[i]) != 1) break; if (i == 0) break; if (i < n) { fprintf(stderr, "bad row\n"); return 2; }
        ll c = 0; for (i = 0; i < n; i++) { if (v[i] < 0 || v[i] >= q) { fprintf(stderr, "bad symbol\n"); return 2; } c = c * q + v[i]; }
        if (cnt == cap) { cap *= 2; codes = realloc(codes, cap * sizeof(ll)); } codes[cnt++] = c; }
    fclose(f);
    qsort(codes, cnt, sizeof(ll), cmpll); ll u = 0; for (ll i = 0; i < cnt; i++) if (!i || codes[i] != codes[i - 1]) codes[u++] = codes[i];
    N = u; printf("rows read %lld, distinct %lld\n", cnt, N);
    rows = malloc(N * n * sizeof(int));
    for (ll i = 0; i < N; i++) { ll c = codes[i]; for (int j = n - 1; j >= 0; j--) { rows[i * n + j] = c % q; c /= q; } }
    unsigned char *occ = calloc(Qn, 1); for (ll i = 0; i < N; i++) occ[codes[i]] = 1;
    /* strength */
    ll Qt = ipow(q, q); unsigned char *seen = malloc(Qt); int sub[16];
    for (int mask = 0; mask < (1 << n); mask++) { if (__builtin_popcount(mask) != q) continue; memset(seen, 0, Qt);
        for (ll i = 0; i < N; i++) { ll c = 0; for (int j = 0; j < n; j++) if (mask >> j & 1) c = c * q + rows[i * n + j]; seen[c] = 1; }
        for (ll c = 0; c < Qt; c++) if (!seen[c]) { printf("not a CA of strength %d (columns mask %x, tuple %lld missing)\n", q, mask, c); return 3; } }
    printf("strength %d: all %lld projections complete\n", q, binom(n, q));
    (void)sub;
    ll d = N - Qt;
    /* lines: direction i, key = code with coordinate i removed */
    ll Qn1 = ipow(q, n - 1); int *lc = calloc((size_t)n * Qn1, sizeof(int));
    ll pw[16]; pw[n - 1] = 1; for (int j = n - 2; j >= 0; j--) pw[j] = pw[j + 1] * q;
    #define DROP1(code, i) ( ((code) / (pw[i] * q)) * pw[i] + ((code) % pw[i]) )
    ll R = 0;
    for (ll i = 0; i < N; i++) for (int j = 0; j < n; j++) lc[j * Qn1 + DROP1(codes[i], j)]++;
    for (ll x = 0; x < (ll)n * Qn1; x++) if (lc[x] > 1) R += lc[x] - 1;
    ll X = 0, G = 0, H0 = 0, S3 = 0;
    for (ll w = 0; w < Qn; w++) { if (occ[w]) continue; int t = 0; for (int j = 0; j < n; j++) if (lc[j * Qn1 + DROP1(w, j)]) t++;
        X += binom(t, 2); if (t >= 1) G += binom(t - 1, 2); if (t == 0) H0++; S3 += binom(t, 3); }
    /* 2-faces */
    ll Z = 0; ll Qn2 = ipow(q, n - 2); int *fm = malloc(Qn2 * sizeof(int)); int *fa = malloc(Qn2 * sizeof(int)), *fb = malloc(Qn2 * sizeof(int));
    for (int i = 0; i < n; i++) for (int j = i + 1; j < n; j++) { memset(fm, 0, Qn2 * sizeof(int)); memset(fa, 0, Qn2 * sizeof(int)); memset(fb, 0, Qn2 * sizeof(int));
        for (ll r = 0; r < N; r++) { ll key = 0; for (int c = 0; c < n; c++) if (c != i && c != j) key = key * q + rows[r * n + c];
            fm[key]++; fa[key] |= 1 << rows[r * n + i]; fb[key] |= 1 << rows[r * n + j]; }
        for (ll key = 0; key < Qn2; key++) { if (!fm[key]) { printf("empty 2-face\n"); return 3; } ll a = __builtin_popcount(fa[key]), b = __builtin_popcount(fb[key]);
            ll del = (ll)(q + 1) * fm[key] - q - a * b; if (del < 0) { printf("negative delta\n"); fails++; } Z += del; } }
    /* sections */
    ll H = (ll)(q + 1) * (q + 2) / 2, AL = 3LL * q * (q + 1) / 2, BE = (ll)q * (q + 2);
    ll Qs = ipow(q, n - 3); int q3 = q * q * q; unsigned char *cube = malloc(Qs * q3);
    ll Sk = 0, SZ = 0, Sr = 0, ST = 0, ident_bad = 0, kq_bad = 0, minslack = 1LL << 60, minslack_pos = 1LL << 60, nsec = 0;
    for (int i = 0; i < n; i++) for (int j = i + 1; j < n; j++) for (int l = j + 1; l < n; l++) {
        memset(cube, 0, Qs * q3);
        for (ll r = 0; r < N; r++) { ll key = 0; for (int c = 0; c < n; c++) if (c != i && c != j && c != l) key = key * q + rows[r * n + c];
            cube[key * q3 + (rows[r * n + i] * q + rows[r * n + j]) * q + rows[r * n + l]] = 1; }
        for (ll key = 0; key < Qs; key++) { unsigned char *C = cube + key * q3; nsec++;
            #define P(x, y, z) C[((x) * q + (y)) * q + (z)]
            ll m = 0, Zc = 0, rc = 0, Tc = 0, V1 = 0; int lx[8][8] = {{0}}, ly[8][8] = {{0}}, lz[8][8] = {{0}};
            for (int x = 0; x < q; x++) for (int y = 0; y < q; y++) for (int z = 0; z < q; z++) if (P(x, y, z)) { m++; lx[y][z]++; ly[x][z]++; lz[x][y]++; }
            for (int a = 0; a < q; a++) for (int b = 0; b < q; b++) { if (lx[a][b] > 1) rc += lx[a][b] - 1; if (ly[a][b] > 1) rc += ly[a][b] - 1; if (lz[a][b] > 1) rc += lz[a][b] - 1; }
            for (int cls = 0; cls < 3; cls++) for (int val = 0; val < q; val++) { int mF = 0, ua = 0, ub = 0;
                for (int s = 0; s < q; s++) for (int t = 0; t < q; t++) { int on = cls == 0 ? P(val, s, t) : cls == 1 ? P(s, val, t) : P(s, t, val); if (on) { mF++; ua |= 1 << s; ub |= 1 << t; } }
                if (!mF) { printf("hole in section\n"); return 3; }
                Zc += (ll)(q + 1) * mF - q - (ll)__builtin_popcount(ua) * __builtin_popcount(ub); }
            for (int x = 0; x < q; x++) for (int y = 0; y < q; y++) for (int z = 0; z < q; z++) if (!P(x, y, z)) { int t = (lx[y][z] > 0) + (ly[x][z] > 0) + (lz[x][y] > 0); if (t == 3) Tc++; if (t == 1) V1++; }
            ll k = m - q; Sk += k; SZ += Zc; Sr += rc; ST += Tc;
            if (2 * Zc != 3LL * (q + 1) * k - 3LL * q * (q - 1) + q * rc + V1 - 3 * Tc) ident_bad++;
            ll slack = H * Zc + AL * Tc - BE * rc - H * q * k; if (slack < 0) kq_bad++;
            if (slack < minslack) minslack = slack; if (k > 0 && slack < minslack_pos) minslack_pos = slack; }
    }
    printf("N=%lld d=%lld sections=%lld Z=%lld R=%lld X=%lld G=%lld H0=%lld sumC(t,3)=%lld\n", N, d, nsec, Z, R, X, G, H0, S3);
    printf("sum k_C=%lld sum Z_C=%lld sum r_C=%lld sum T_C=%lld  min slack (Kq) all=%lld k>0=%lld (units of L)\n", Sk, SZ, Sr, ST, minslack, minslack_pos);
    char b[256]; ll n3 = binom(n, 3), n2 = binom(n, 2);
    sprintf(b, "%lld = %lld*%lld", Sk, n3, d); check("C1 sum k_C = C(n,3) d", Sk == n3 * d, b);
    sprintf(b, "%lld = %d*%lld", SZ, q, Z); check("C2 sum Z_C = q Z", SZ == q * Z, b);
    sprintf(b, "%lld = %lld*%lld", Sr, binom(q + 1, 2), R); check("C3 sum r_C = C(q+1,2) R", Sr == binom(q + 1, 2) * R, b);
    sprintf(b, "%lld = %lld", ST, S3); check("C4 sum T_C = sum C(t,3)", ST == S3, b);
    sprintf(b, "3*%lld <= %d*%lld", ST, n, G); check("C5 3 sum T_C <= n G", 3 * ST <= n * G, b);
    sprintf(b, "%lld = %lld - %lld", X, q * n2 * d, Z); check("C6 X = q C(n,2) d - Z", X == q * n2 * d - Z, b);
    ll lhs = (q * n2 - (q * q + q - 1)) * d, rhs = (q - 1) * Qt + Z + G - q * R + H0;
    sprintf(b, "%lld = %lld", lhs, rhs); check("C7 balance", lhs == rhs, b);
    sprintf(b, "%lld >= %lld", Z + G - q * R, n3 * d); check("C8 Z+G-qR >= C(n,3) d", Z + G - q * R >= n3 * d, b);
    sprintf(b, "%lld sections violate", ident_bad); check("C9 identity (I_q) on all sections", ident_bad == 0, b);
    sprintf(b, "%lld sections violate", kq_bad); check("C10 (Kq), c = q, on all sections", kq_bad == 0, b);
    printf(fails ? "RESULT: FAIL (%d)\n" : "RESULT: all checks OK\n", fails);
    return fails ? 1 : 0;
}
