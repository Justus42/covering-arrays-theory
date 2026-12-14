/* voll.c - Pruefung eines Ursprungsmodells in der vollen Huelle (q prim).
 *
 *   L = {y in F_q^r : sum y_i = 0},  psi(y) = sum y_i u_i in F_q^2,
 *   C = {0} u Delta*P  (Delta = Untergruppe vom Index n in F_q^*),
 *   S = {y in L : psi(y) in C}.
 *
 * Das Programm benutzt das Quotientenlemma NICHT.  Es zaehlt direkt in L:
 *   - u_F fuer jede 2-Flaeche jedes Typs (Histogramm; 0 = nicht getroffen),
 *   - e = |S| - q^(r-2),
 *   - Konfliktgrad jedes Punkts (S-Punkte im Hamming-Abstand 2, direkt
 *     nachgeschlagen, nicht aus u_F abgeleitet) und Kantenzahl,
 *   - k(a) fuer alle a ausserhalb L mit mindestens einem S-Nachbarn
 *     (Histogramm N_k), insbesondere die Zahl der vollen Cliquen B(a).
 * Sind alle u_F in {1,2} und ist die Kantenzahl = C(r,2) * N_r, so ist der
 * Konfliktgraph die disjunkte Vereinigung von N_r Cliquen K_r, also
 * vc = (r-1) N_r exakt (ohne Loeser).
 *
 * Aufruf: voll q r n  a1 b1 ... ar br     (n = Index von Delta; n = 0: C
 *         wird als Liste "x y" von stdin gelesen statt als Ursprungsmodell)
 * Uebersetzen: cc -O2 -o voll voll.c
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

static int q, r, n;
static int ua[16], ub[16];
static unsigned char *inC;          /* q*q */
static uint64_t *bit;               /* Bitmap ueber F_q^(r-1) */
static uint64_t powq[20];

static inline int getb(uint64_t i) { return (bit[i >> 6] >> (i & 63)) & 1; }
static inline void setb(uint64_t i) { bit[i >> 6] |= 1ULL << (i & 63); }

int main(int argc, char **argv) {
    if (argc < 4) { fprintf(stderr, "voll q r n a1 b1 ...\n"); return 2; }
    q = atoi(argv[1]); r = atoi(argv[2]); n = atoi(argv[3]);
    for (int i = 0; i < r; i++) { ua[i] = atoi(argv[4 + 2 * i]); ub[i] = atoi(argv[5 + 2 * i]); }
    powq[0] = 1; for (int i = 1; i < 20; i++) powq[i] = powq[i - 1] * q;
    inC = calloc((size_t)q * q, 1);
    long nC = 0;
    if (n > 0) {
        int g;
        for (g = 2; g < q; g++) { long long x = 1; int o = 0; do { x = x * g % q; o++; } while (x != 1); if (o == q - 1) break; }
        long long gn = 1; for (int i = 0; i < n; i++) gn = gn * g % q;
        inC[0] = 1;
        long long d = 1;
        for (int t = 0; t < (q - 1) / n; t++) {
            for (int i = 0; i < r; i++) inC[(d * ua[i] % q) * q + (d * ub[i] % q)] = 1;
            d = d * gn % q;
        }
    } else {
        int x, y; while (scanf("%d %d", &x, &y) == 2) inC[x * q + y] = 1;
    }
    for (long i = 0; i < (long)q * q; i++) nC += inC[i];
    uint64_t NL = powq[r - 1];
    bit = calloc((NL >> 6) + 1, 8);
    /* Aufzaehlung von L ueber die ersten r-1 Koordinaten */
    int *y = calloc(r, sizeof(int));
    uint64_t nS = 0;
    for (uint64_t idx = 0; idx < NL; idx++) {
        uint64_t t = idx; int sum = 0; long long pa = 0, pb = 0;
        for (int i = 0; i < r - 1; i++) { y[i] = t % q; t /= q; sum += y[i]; pa += (long long)y[i] * ua[i]; pb += (long long)y[i] * ub[i]; }
        y[r - 1] = (q - sum % q) % q;
        pa += (long long)y[r - 1] * ua[r - 1]; pb += (long long)y[r - 1] * ub[r - 1];
        if (inC[(pa % q) * q + (pb % q)]) { setb(idx); nS++; }
    }
    printf("q=%d r=%d n=%d |C|=%ld |L|=%llu |S|=%llu e=%lld\n", q, r, n, nC,
           (unsigned long long)NL, (unsigned long long)nS, (long long)nS - (long long)powq[r - 2]);
    /* Flaechenzaehlung je Typ: Schluessel = Koordinaten ausserhalb {i,j}.
       Punkt als Index der ersten r-1 Koordinaten; fuer Typen mit j = r-1
       ist die Flaeche durch die r-2 Koordinaten != i, != r-1 bestimmt. */
    uint64_t hist[8] = {0}; int ok = 1; uint64_t maxu = 0;
    unsigned short *cnt = malloc(powq[r - 2] * sizeof(unsigned short));
    for (int i = 0; i < r; i++) for (int j = i + 1; j < r; j++) {
        memset(cnt, 0, powq[r - 2] * sizeof(unsigned short));
        for (uint64_t idx = 0; idx < NL; idx++) {
            if (!getb(idx)) continue;
            uint64_t t = idx; int sum = 0;
            for (int c = 0; c < r - 1; c++) { y[c] = t % q; t /= q; sum += y[c]; }
            y[r - 1] = (q - sum % q) % q;
            uint64_t key = 0;
            for (int c = r - 1; c >= 0; c--) if (c != i && c != j) key = key * q + y[c];
            cnt[key]++;
        }
        for (uint64_t k = 0; k < powq[r - 2]; k++) {
            unsigned u = cnt[k]; if (u == 0) ok = 0; if (u > maxu) maxu = u; hist[u < 7 ? u : 7]++;
        }
    }
    printf("u_F-Histogramm (alle Typen):");
    for (int u = 0; u < 8; u++) if (hist[u]) printf(" %d%s:%llu", u, u == 7 ? "+" : "", (unsigned long long)hist[u]);
    printf("  max u_F=%llu  Ueberdeckung=%s\n", (unsigned long long)maxu, ok ? "ja" : "NEIN");
    /* Konfliktgrade und k(a), direkt nachgeschlagen */
    uint64_t kanten2 = 0, deghist[64] = {0}, kc[32] = {0};
    for (uint64_t idx = 0; idx < NL; idx++) {
        if (!getb(idx)) continue;
        int deg = 0;
        /* Nachbar y + d(e_i - e_j): Index aendert sich nur in Koord. < r-1 */
        uint64_t t = idx; for (int c = 0; c < r - 1; c++) { y[c] = t % q; t /= q; }
        for (int i = 0; i < r; i++) for (int j = 0; j < r; j++) {
            if (i == j) continue;
            for (int d = 1; d < q; d++) {
                /* z = y + d e_i - d e_j */
                int64_t z = (int64_t)idx;
                if (i < r - 1) { int nv = (y[i] + d) % q; z += (int64_t)(nv - y[i]) * (int64_t)powq[i]; }
                if (j < r - 1) { int nv = (y[j] - d + q) % q; z += (int64_t)(nv - y[j]) * (int64_t)powq[j]; }
                if (i < j) { if (getb((uint64_t)z)) deg++; }
            }
        }
        kanten2 += deg; deghist[deg < 63 ? deg : 63]++;
        /* aeussere Nachbarn a = y + d e_i (d != 0); k(a) = 1 + #{j != i :
           y + d e_i - d e_j in S} */
        for (int i = 0; i < r; i++) for (int d = 1; d < q; d++) {
            int k = 1;
            for (int j = 0; j < r; j++) {
                if (j == i) continue;
                int64_t z = (int64_t)idx;
                if (i < r - 1) { int nv = (y[i] + d) % q; z += (int64_t)(nv - y[i]) * (int64_t)powq[i]; }
                if (j < r - 1) { int nv = (y[j] - d + q) % q; z += (int64_t)(nv - y[j]) * (int64_t)powq[j]; }
                if (getb((uint64_t)z)) k++;
            }
            kc[k]++;
        }
    }
    printf("Konfliktkanten=%llu  Gradhistogramm:", (unsigned long long)(kanten2 / 2));
    for (int d = 0; d < 64; d++) if (deghist[d]) printf(" %d:%llu", d, (unsigned long long)deghist[d]);
    printf("\nN_k:");
    uint64_t n2 = 0, schr = 0;
    for (int k = 1; k <= r; k++) if (kc[k]) { printf(" %d:%llu", k, (unsigned long long)(kc[k] / k)); if (k >= 2) { n2 += kc[k] / k; schr += (uint64_t)(r - k) * (kc[k] / k); } }
    int64_t e = (int64_t)nS - (int64_t)powq[r - 2];
    uint64_t Nr = kc[r] / r;
    printf("\nN_ge2=%llu  sum(r-k)N_k=%llu  volle Cliquen N_r=%llu\n", (unsigned long long)n2, (unsigned long long)schr, (unsigned long long)Nr);
    int perfekt = ok && maxu <= 2 && kanten2 / 2 == (uint64_t)(r * (r - 1) / 2) * Nr && deghist[0] + deghist[r - 1] == nS;
    if (perfekt)
        printf("Konfliktgraph = %llu disjunkte K_%d + %llu isolierte Punkte => vc=%llu, e=%lld, vc/e=%.6f, N_ge2/e=%.4f, sigma/e<=%.4f, g_r=%.1f\n",
               (unsigned long long)Nr, r, (unsigned long long)deghist[0], (unsigned long long)((r - 1) * Nr), (long long)e,
               (double)((r - 1) * Nr) / e, (double)n2 / e, (double)schr / e, r * (r - 2) * (q + r - 2) / 2.0);
    else
        printf("kein reines Cliquenmodell (ok=%d maxu=%llu): vc >= %llu (Cliquen), e=%lld, N_ge2/e=%.4f\n", ok, (unsigned long long)maxu,
               (unsigned long long)((r - 1) * Nr), (long long)e, (double)n2 / e);
    return 0;
}
