/* partner_schaetzer.c -- Zahl der Partner (Zerlegungen der p^2 Punkte in p disjunkte Transversalen des
 * Cayleyquadrats von Z_p) je Ursprungsgraph g: exakt (kleine p) oder per Knuth-Schaetzer auf dem
 * Suchbaum der exakten Ueberdeckung (Wahl des offenen Punkts mit den wenigsten Kandidaten).
 * Ursprungsgraphen werden in Bahnen unter H_0 (Skalare, Vertauschungen der Ankerklassen) gruppiert;
 * die Partnerzahl ist auf Bahnen konstant (H_0 bildet Partner mit g bijektiv auf Partner mit h(g) ab).
 *
 * Aufruf: partner_schaetzer p exakt
 *         partner_schaetzer p schaetz S seed
 * std-only C.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdint.h>
#include <time.h>
typedef unsigned __int128 u128;
static int P, NP, nT; static u128 *Tm; static int hb[16]; static u128 FULL;
static inline u128 bit(int i) { return ((u128)1) << i; }
static inline int ctz128(u128 m) { uint64_t lo = (uint64_t)m; return lo ? __builtin_ctzll(lo) : 64 + __builtin_ctzll((uint64_t)(m >> 64)); }
static void tenum(int x, int uy, int us) {
    if (x == P) { u128 m = 0; for (int i = 0; i < P; i++) m |= bit(i * P + hb[i]); Tm[nT++] = m; return; }
    for (int y = 0; y < P; y++) { int s = (x + y) % P; if ((uy >> y & 1) || (us >> s & 1)) continue; hb[x] = y; tenum(x + 1, uy | 1 << y, us | 1 << s); }
}
/* lineare Abbildungen, die die Ankerrichtungen permutieren */
static int nG, G[512][4];
static void mm(const int *A, const int *B, int *C) { C[0] = (A[0]*B[0] + A[1]*B[2]) % P; C[1] = (A[0]*B[1] + A[1]*B[3]) % P; C[2] = (A[2]*B[0] + A[3]*B[2]) % P; C[3] = (A[2]*B[1] + A[3]*B[3]) % P; }
static void group(void) {
    int pr = 2; for (int g = 2; g < P; g++) { int x = 1, o = 0; do { x = x * g % P; o++; } while (x != 1); if (o == P - 1) { pr = g; break; } }
    int gen[3][4] = {{pr, 0, 0, pr}, {0, 1, 1, 0}, {1, 0, P - 1, P - 1}}; int id[4] = {1, 0, 0, 1};
    nG = 0; memcpy(G[nG++], id, sizeof id);
    for (int i = 0; i < nG; i++) for (int j = 0; j < 3; j++) { int C[4]; mm(gen[j], G[i], C); int f = 0; for (int k = 0; k < nG; k++) if (!memcmp(G[k], C, sizeof C)) f = 1; if (!f) memcpy(G[nG++], C, sizeof C); }
}
static u128 apply(const int *A, u128 m) { u128 r = 0; while (m) { int b = ctz128(m); m &= m - 1; int x = b / P, y = b % P; r |= bit(((A[0]*x + A[1]*y) % P) * P + (A[2]*x + A[3]*y) % P); } return r; }

static uint64_t rng = 88172645463325252ULL;
static uint64_t xr(void) { rng ^= rng << 13; rng ^= rng >> 7; rng ^= rng << 17; return rng; }
static long long exactCount;
static void cover(u128 cov, const int *L, int n, int est, double w, double *acc) {
    if (cov == FULL) { if (est) *acc += w; else exactCount++; return; }
    int cnt[128]; memset(cnt, 0, sizeof cnt);
    for (int i = 0; i < n; i++) { u128 m = Tm[L[i]]; while (m) { cnt[ctz128(m)]++; m &= m - 1; } }
    int best = -1, bc = 1 << 30; for (int q = 0; q < NP; q++) if (!((cov >> q) & 1) && cnt[q] < bc) { bc = cnt[q]; best = q; }
    if (bc == 0) return;
    int *NL = malloc(sizeof(int) * (n + 1));
    int pick = est ? (int)(xr() % bc) : -1, seen = 0;
    for (int i = 0; i < n; i++) { int t = L[i]; if (!((Tm[t] >> best) & 1)) continue; if (est && seen++ != pick) continue;
        int k = 0; for (int j = 0; j < n; j++) if (!(Tm[L[j]] & Tm[t])) NL[k++] = L[j];
        cover(cov | Tm[t], NL, k, est, w * (est ? bc : 1), acc); if (est) break; }
    free(NL);
}
int main(int argc, char **argv) {
    P = atoi(argv[1]); NP = P * P; FULL = 0; for (int i = 0; i < NP; i++) FULL |= bit(i);
    Tm = malloc(sizeof(u128) * 200000); nT = 0; tenum(0, 0, 0); group();
    int est = !strcmp(argv[2], "schaetz"); int S = est ? atoi(argv[3]) : 0; if (est) rng ^= (uint64_t)atoll(argv[4]) * 0x9E3779B97F4A7C15ULL;
    int *orb = malloc(sizeof(int) * nT); for (int t = 0; t < nT; t++) orb[t] = -1;
    int *L = malloc(sizeof(int) * nT); double tot = 0, var = 0; int nOrb = 0; clock_t c0 = clock();
    for (int t = 0; t < nT; t++) {
        if (!(Tm[t] & 1) || orb[t] >= 0) continue;
        int size = 0;
        for (int g = 0; g < nG; g++) { u128 im = apply(G[g], Tm[t]); for (int u = 0; u < nT; u++) if (Tm[u] == im) { if (orb[u] < 0) { orb[u] = nOrb; size++; } break; } }
        int k = 0; for (int u = 0; u < nT; u++) if (!(Tm[u] & Tm[t])) L[k++] = u;
        double m = 0, m2 = 0;
        if (!est) { exactCount = 0; cover(Tm[t], L, k, 0, 1, NULL); m = (double)exactCount; }
        else { for (int r = 0; r < S; r++) { double acc = 0; cover(Tm[t], L, k, 1, 1, &acc); m += acc; m2 += acc * acc; } m /= S; m2 = m2 / S - m * m; if (m2 < 0) m2 = 0; }
        printf("Bahn %2d (Laenge %2d): Partner je Ursprungsgraph %s %.4g", nOrb, size, est ? "~" : "=", m);
        if (est) printf(" (SE %.2g)", sqrt(m2 / S));
        printf("\n");
        tot += size * m; var += (double)size * size * m2 / (S ? S : 1); nOrb++;
    }
    printf("p=%d: Partner insgesamt %s %.4g", P, est ? "~" : "=", tot); if (est) printf(" (SE %.2g)", sqrt(var));
    printf(", Mittel je Ursprungsgraph %.4g; Bahnen %d; CPU %.1f s\n", tot / (double)(nT / P), nOrb, (double)(clock() - c0) / CLOCKS_PER_SEC);
    return 0;
}
