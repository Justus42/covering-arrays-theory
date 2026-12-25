/* gen_tables.c -- Fast C generator of multiplication tables for Part 1 commutative presemifields.
 * Outputs GF(p)-base-encoded q*q multiplication tables compatible with wsuche.c (`tafel p n file`).
 *
 * Usage: gen_tables <kind> <args...> <out_file>
 *   zkw   p s t out      (Zha-Kyureghyan-Wang 2009, arXiv:1111.3217v1 sec 3)
 *   bb    p s t out      (Bierbrauer 2010, arXiv:1111.3217v1 sec 3)
 *   bhb   p m s b out    (Budaghyan-Helleseth-Bierbrauer, arXiv:1105.5940v2 eq. (2), beta = u^b)
 *   lmptb p0 e0 ell out  (LMPTB P(q0, ell), arXiv:1105.5940v2 sec 3)
 *   cmdy  e sgn out      (Coulter-Matthews / Ding-Yuan over GF(3^e), sgn = +1 or -1)
 *   acw   out            (Sporadic x^90 + x^2 over GF(3^5))
 *   wz14  out            (Sporadic x^162 + x^108 - x^84 + x^2 over GF(3^5))
 *   wz15  out            (Sporadic x^50 + 3 x^6 over GF(5^5))
 *   albert p n k out     (Albert twisted field x^(p^k) y + x y^(p^k) over GF(p^n))
 *   zp    p m k sr out   (Zhou-Pott P_{k, x^(p^sr)} over GF(p^m)^2)
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef struct {
    int p, n, q;
    int pw[24];
    int *lg, *ex;
    int prim_poly;
} Kp;

static int raw_add(int p, int n, const int *pw, int a, int b) {
    int r = 0;
    for (int i = 0; i < n; i++) {
        r += ((a % p + b % p) % p) * pw[i];
        a /= p; b /= p;
    }
    return r;
}

static int raw_neg(int p, int n, const int *pw, int a) {
    int r = 0;
    for (int i = 0; i < n; i++) {
        r += ((p - a % p) % p) * pw[i];
        a /= p;
    }
    return r;
}

static int raw_smul(int p, int n, const int *pw, int c, int a) {
    c %= p; if (c < 0) c += p;
    if (!c || !a) return 0;
    int r = 0;
    for (int i = 0; i < n; i++) {
        r += ((c * (a % p)) % p) * pw[i];
        a /= p;
    }
    return r;
}

static Kp *kneu(int p, int n) {
    Kp *K = calloc(1, sizeof(Kp));
    K->p = p; K->n = n;
    K->pw[0] = 1;
    for (int i = 1; i <= n; i++) K->pw[i] = K->pw[i - 1] * p;
    int q = K->pw[n]; K->q = q;
    K->lg = malloc(sizeof(int) * q);
    K->ex = malloc(sizeof(int) * (q + 1));
    if (n == 1) {
        for (int g = 2; g < p; g++) {
            for (int i = 0; i < q; i++) K->lg[i] = -1;
            int x = 1, ok = 1;
            for (int e = 0; e < q - 1; e++) {
                if (K->lg[x] != -1) { ok = 0; break; }
                K->lg[x] = e; K->ex[e] = x; x = (x * g) % p;
            }
            if (ok) { K->prim_poly = g; break; }
        }
    } else {
        for (int c = 1; c < q; c++) {
            for (int i = 0; i < q; i++) K->lg[i] = -1;
            int x = 1, ok = 1;
            for (int e = 0; e < q - 1; e++) {
                if (K->lg[x] != -1) { ok = 0; break; }
                K->lg[x] = e; K->ex[e] = x;
                int top = x / K->pw[n - 1], rest = x % K->pw[n - 1];
                int t = raw_smul(p, n, K->pw, top, c);
                x = raw_add(p, n, K->pw, rest * p, t);
            }
            if (ok && x == 1) { K->prim_poly = c; break; }
        }
    }
    K->ex[q - 1] = 1;
    return K;
}

static inline int kadd(Kp *K, int a, int b) { return raw_add(K->p, K->n, K->pw, a, b); }
static inline int ksub(Kp *K, int a, int b) { return raw_add(K->p, K->n, K->pw, a, raw_neg(K->p, K->n, K->pw, b)); }
static inline int ksmul(Kp *K, int c, int a) { return raw_smul(K->p, K->n, K->pw, c, a); }
static inline int kmul(Kp *K, int a, int b) {
    if (!a || !b) return 0;
    return K->ex[(K->lg[a] + K->lg[b]) % (K->q - 1)];
}
static inline int kpow(Kp *K, int a, long long e) {
    if (!a) return e == 0 ? 1 : 0;
    long long m = K->q - 1;
    long long r = ((long long)K->lg[a] * (e % m)) % m;
    if (r < 0) r += m;
    return K->ex[r];
}

static long long ipow(int b, int e) { long long r = 1; for (int i = 0; i < e; i++) r *= b; return r; }

static void write_from_basis(int p, int n, int q, const int *pw, int mb[24][24], const char *out) {
    int *Bxe = calloc((size_t)q * n, sizeof(int));
    for (int x = 1; x < q; x++) {
        int i = 0, t = x;
        while (t % p == 0) { t /= p; i++; }
        int prev = x - pw[i];
        for (int j = 0; j < n; j++)
            Bxe[(size_t)x * n + j] = raw_add(p, n, pw, Bxe[(size_t)prev * n + j], mb[i][j]);
    }
    FILE *fp = fopen(out, "w");
    if (!fp) { perror(out); exit(1); }
    int *row = malloc(sizeof(int) * q);
    char *buf = malloc((size_t)q * 12 + 16);
    for (int x = 0; x < q; x++) {
        int *bx = &Bxe[(size_t)x * n];
        row[0] = 0;
        int span = 1;
        for (int j = 0; j < n; j++) {
            int v = bx[j], vc = 0;
            for (int c = 1; c < p; c++) {
                vc = raw_add(p, n, pw, vc, v);
                int base = c * span;
                for (int u = 0; u < span; u++)
                    row[u + base] = raw_add(p, n, pw, row[u], vc);
            }
            span *= p;
        }
        char *ptr = buf;
        for (int y = 0; y < q; y++) {
            if (y) *ptr++ = ' ';
            int val = row[y];
            if (val < 10) *ptr++ = '0' + val;
            else {
                char tmp[16]; int l = 0;
                while (val) { tmp[l++] = '0' + (val % 10); val /= 10; }
                while (l--) *ptr++ = tmp[l];
            }
        }
        *ptr++ = '\n';
        fwrite(buf, 1, ptr - buf, fp);
    }
    fclose(fp); free(buf); free(row); free(Bxe);
}

int main(int argc, char **argv) {
    if (argc < 3) { fprintf(stderr, "usage: gen_tables kind args... out\n"); return 2; }
    const char *kind = argv[1];
    int mb[24][24] = {{0}};
    Kp *K = NULL;
    const char *out = argv[argc - 1];

    if (!strcmp(kind, "zkw")) {
        int p = atoi(argv[2]), s = atoi(argv[3]), t = atoi(argv[4]);
        K = kneu(p, 3 * s);
        int ups = kpow(K, K->ex[1], ipow(p, s) - 1);
        long long pt = ipow(p, t), pst = ipow(p, s + t), p2s = ipow(p, 2 * s);
        for (int i = 0; i < K->n; i++) for (int j = 0; j < K->n; j++) {
            int x = K->pw[i], y = K->pw[j];
            int t1 = kadd(K, kmul(K, kpow(K, y, pt), x), kmul(K, y, kpow(K, x, pt)));
            int t2 = kadd(K, kmul(K, kpow(K, y, pst), kpow(K, x, p2s)), kmul(K, kpow(K, y, p2s), kpow(K, x, pst)));
            mb[i][j] = ksub(K, t1, kmul(K, ups, t2));
        }
    } else if (!strcmp(kind, "bb")) {
        int p = atoi(argv[2]), s = atoi(argv[3]), t = atoi(argv[4]);
        K = kneu(p, 4 * s);
        int ups = kpow(K, K->ex[1], ipow(p, s) - 1);
        long long pt = ipow(p, t), pst = ipow(p, s + t), p3s = ipow(p, 3 * s);
        for (int i = 0; i < K->n; i++) for (int j = 0; j < K->n; j++) {
            int x = K->pw[i], y = K->pw[j];
            int t1 = kadd(K, kmul(K, kpow(K, y, pt), x), kmul(K, y, kpow(K, x, pt)));
            int t2 = kadd(K, kmul(K, kpow(K, y, pst), kpow(K, x, p3s)), kmul(K, kpow(K, y, p3s), kpow(K, x, pst)));
            mb[i][j] = ksub(K, t1, kmul(K, ups, t2));
        }
    } else if (!strcmp(kind, "bhb")) {
        int p = atoi(argv[2]), m = atoi(argv[3]), s = atoi(argv[4]), be = atoi(argv[5]);
        K = kneu(p, 2 * m);
        long long pm = ipow(p, m), ps = ipow(p, s);
        int beta = K->ex[be % (K->q - 1)];
        int omega = K->ex[(pm + 1) / 2];
        for (int i = 0; i < K->n; i++) for (int j = 0; j < K->n; j++) {
            int x = K->pw[i], y = K->pw[j];
            int t1 = kadd(K, kmul(K, x, kpow(K, y, pm)), kmul(K, kpow(K, x, pm), y));
            int z = kadd(K, kmul(K, x, kpow(K, y, ps)), kmul(K, kpow(K, x, ps), y));
            int bz = kmul(K, beta, z);
            int wc = kadd(K, bz, kpow(K, bz, pm));
            mb[i][j] = kadd(K, t1, kmul(K, wc, omega));
        }
    } else if (!strcmp(kind, "lmptb")) {
        int p0 = atoi(argv[2]), e0 = atoi(argv[3]), ell = atoi(argv[4]);
        int k = (ell - 1) / 2;
        long long q0 = ipow(p0, e0), q0l = ipow(q0, ell), q02 = q0 * q0;
        int inv2 = (p0 + 1) / 2, inv4 = (inv2 * inv2) % p0;
        K = kneu(p0, 2 * e0 * ell);
        for (int i = 0; i < K->n; i++) for (int j = 0; j < K->n; j++) {
            int x = K->pw[i], y = K->pw[j];
            int t1 = ksmul(K, inv2, kadd(K, kmul(K, x, y), kmul(K, kpow(K, x, q0l), kpow(K, y, q0l))));
            int u = kadd(K, kmul(K, x, kpow(K, y, q02)), kmul(K, kpow(K, x, q02), y));
            int d = ksub(K, u, kpow(K, u, q0l)), acc = 0;
            for (int r = 1; r <= k; r++) {
                int tm = kpow(K, d, ipow(q0, 2 * r));
                acc = (r % 2) ? ksub(K, acc, tm) : kadd(K, acc, tm);
            }
            for (int r = 1; r < k; r++) {
                int tm = kpow(K, d, ipow(q0, 2 * r + 1));
                acc = ((k + r) % 2) ? ksub(K, acc, tm) : kadd(K, acc, tm);
            }
            mb[i][j] = kadd(K, t1, ksmul(K, inv4, acc));
        }
    } else if (!strcmp(kind, "cmdy")) {
        int e = atoi(argv[2]), sgn = atoi(argv[3]);
        K = kneu(3, e);
        int s = (sgn > 0) ? 2 : 1;
        for (int i = 0; i < K->n; i++) for (int j = 0; j < K->n; j++) {
            int x = K->pw[i], y = K->pw[j];
            int r = kadd(K, kmul(K, kpow(K, x, 9), y), kmul(K, x, kpow(K, y, 9)));
            r = kadd(K, r, ksmul(K, s, kmul(K, kpow(K, x, 3), kpow(K, y, 3))));
            r = kadd(K, r, kmul(K, x, y));
            mb[i][j] = r;
        }
    } else if (!strcmp(kind, "acw")) {
        K = kneu(3, 5);
        for (int i = 0; i < K->n; i++) for (int j = 0; j < K->n; j++) {
            int x = K->pw[i], y = K->pw[j], xy = kadd(K, x, y);
            int fx = kadd(K, kpow(K, x, 90), kpow(K, x, 2));
            int fy = kadd(K, kpow(K, y, 90), kpow(K, y, 2));
            int fxy = kadd(K, kpow(K, xy, 90), kpow(K, xy, 2));
            mb[i][j] = ksub(K, ksub(K, fxy, fx), fy);
        }
    } else if (!strcmp(kind, "wz14")) {
        K = kneu(3, 5);
        for (int i = 0; i < K->n; i++) for (int j = 0; j < K->n; j++) {
            int x = K->pw[i], y = K->pw[j], xy = kadd(K, x, y);
            int fx = kadd(K, kadd(K, kpow(K, x, 162), kpow(K, x, 108)), ksub(K, kpow(K, x, 2), kpow(K, x, 84)));
            int fy = kadd(K, kadd(K, kpow(K, y, 162), kpow(K, y, 108)), ksub(K, kpow(K, y, 2), kpow(K, y, 84)));
            int fxy = kadd(K, kadd(K, kpow(K, xy, 162), kpow(K, xy, 108)), ksub(K, kpow(K, xy, 2), kpow(K, xy, 84)));
            mb[i][j] = ksub(K, ksub(K, fxy, fx), fy);
        }
    } else if (!strcmp(kind, "wz15")) {
        K = kneu(5, 5);
        for (int i = 0; i < K->n; i++) for (int j = 0; j < K->n; j++) {
            int x = K->pw[i], y = K->pw[j], xy = kadd(K, x, y);
            int fx = kadd(K, kpow(K, x, 50), ksmul(K, 3, kpow(K, x, 6)));
            int fy = kadd(K, kpow(K, y, 50), ksmul(K, 3, kpow(K, y, 6)));
            int fxy = kadd(K, kpow(K, xy, 50), ksmul(K, 3, kpow(K, xy, 6)));
            mb[i][j] = ksub(K, ksub(K, fxy, fx), fy);
        }
    } else if (!strcmp(kind, "albert")) {
        int p = atoi(argv[2]), n = atoi(argv[3]), k = atoi(argv[4]);
        K = kneu(p, n);
        long long pk = ipow(p, k);
        for (int i = 0; i < K->n; i++) for (int j = 0; j < K->n; j++) {
            int x = K->pw[i], y = K->pw[j];
            mb[i][j] = kadd(K, kmul(K, kpow(K, x, pk), y), kmul(K, x, kpow(K, y, pk)));
        }
    } else if (!strcmp(kind, "zp")) {
        int p = atoi(argv[2]), m = atoi(argv[3]), k = atoi(argv[4]), sr = atoi(argv[5]);
        Kp *Km = kneu(p, m);
        K = kneu(p, 2 * m);
        int jj = 1; for (int a = 1; a < Km->q; a++) if (Km->lg[a] % 2) { jj = a; break; }
        long long pk = ipow(p, k), psr = ipow(p, sr);
        for (int i = 0; i < K->n; i++) for (int j = 0; j < K->n; j++) {
            int x = K->pw[i], y = K->pw[j];
            int a = x % Km->q, b = x / Km->q, c = y % Km->q, d = y / Km->q;
            int ac = kadd(Km, kmul(Km, kpow(Km, a, pk), c), kmul(Km, a, kpow(Km, c, pk)));
            int bd = kadd(Km, kmul(Km, kpow(Km, b, pk), d), kmul(Km, b, kpow(Km, d, pk)));
            int r1 = kadd(Km, ac, kmul(Km, jj, kpow(Km, bd, psr)));
            int r2 = kadd(Km, kmul(Km, a, d), kmul(Km, b, c));
            mb[i][j] = r1 + Km->q * r2;
        }
    } else {
        fprintf(stderr, "unknown kind %s\n", kind); return 2;
    }

    write_from_basis(K->p, K->n, K->q, K->pw, mb, out);
    fprintf(stderr, "wrote %s (p=%d n=%d q=%d prim=%d)\n", out, K->p, K->n, K->q, K->prim_poly);
    return 0;
}
