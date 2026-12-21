/* mu.c -- Programm 1: m-Histogramm ueber alle Nebenklassen eines GRS-Codes, p prim.
 * X = RS-Code der Dimension k = t-1 auf P = PG(1,p) ohne die nmiss groessten affinen Punkte
 * (Positionen 0..p-1-nmiss affin, letzte Position = unendlich; Zeile r: x^r, an unendlich 1 genau fuer r = k-1).
 * nmiss = 0: X = PRS(p+1, t-1), Minimum = mu.  nmiss = j-1, t := k'+1: Nebenklassen mit m = 0 sind
 * genau die tiefen Loecher (Kandidaten Cand(Y) des Satzes B_j fuer Y = X).
 * m(w) = #{t-Mengen S : w|_S liegt in X|_S} = #{S : h_S . w = 0}, h_S Dualwort mit Traeger S
 * (aus dem Kern eines k x t-Systems per Gauss).  m haengt nur von der Nebenklasse ab.
 * Vollstaendige Aufzaehlung ALLER Nebenklassen (Vertreter null auf den Positionen 0..k-1),
 * modulo Skalar (m(lw) = m(w)); Zaehler je Nebenklasse = (p-1) * Treffer.
 * Ausgabe: mu = min m ueber w nicht in X, und die kleinsten Werte mit Nebenklassenzahl.
 * Aufruf: ./mu p t [nmiss]
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <omp.h>

static int P, T, K, N, R, NS;
static int inv[64];
static int md(long a){ a %= P; return a < 0 ? a + P : (int)a; }

int main(int argc, char **argv){
    if(argc < 3){ fprintf(stderr, "usage: mu p t\n"); return 1; }
    P = atoi(argv[1]); T = atoi(argv[2]); K = T - 1; int nmiss = argc > 3 ? atoi(argv[3]) : 0; N = P + 1 - nmiss; R = N - K;
    for(int a = 1; a < P; a++) for(int b = 1; b < P; b++) if(a*b % P == 1) inv[a] = b;
    int G[16][64];
    for(int r = 0; r < K; r++){
        for(int x = 0; x < N-1; x++){ long v = 1; for(int e = 0; e < r; e++) v = v*x % P; G[r][x] = (int)v; }
        G[r][N-1] = (r == K-1);
    }
    /* alle t-Mengen */
    int maxS = 1; { long c = 1; for(int i = 0; i < T; i++) c = c*(N-i)/(i+1); maxS = (int)c; }
    NS = maxS; int NSp = (NS + 63) & ~63;
    uint8_t *col = calloc((size_t)R*NSp, 1);
    int idx[16]; for(int i = 0; i < T; i++) idx[i] = i;
    int s = 0;
    while(1){
        /* Kern von G[:, idx] (K x T) */
        int A[16][17];
        for(int r = 0; r < K; r++) for(int c = 0; c < T; c++) A[r][c] = G[r][idx[c]];
        int piv[16], rk = 0, pc[17]; memset(pc, -1, sizeof pc);
        for(int c = 0; c < T && rk < K; c++){
            int pr = -1; for(int r = rk; r < K; r++) if(A[r][c]){ pr = r; break; }
            if(pr < 0) continue;
            for(int cc = 0; cc < T; cc++){ int tmp = A[rk][cc]; A[rk][cc] = A[pr][cc]; A[pr][cc] = tmp; }
            int iv = inv[A[rk][c]]; for(int cc = 0; cc < T; cc++) A[rk][cc] = A[rk][cc]*iv % P;
            for(int r = 0; r < K; r++) if(r != rk && A[r][c]){ int f = A[r][c]; for(int cc = 0; cc < T; cc++) A[r][cc] = md(A[r][cc] - (long)f*A[rk][cc]); }
            piv[rk] = c; pc[c] = rk; rk++;
        }
        if(rk != K){ fprintf(stderr, "Rang %d != K\n", rk); return 2; }
        int fc = -1; for(int c = 0; c < T; c++) if(pc[c] < 0) fc = c;
        int h[17]; for(int c = 0; c < T; c++) h[c] = 0; h[fc] = 1;
        for(int r = 0; r < K; r++) h[piv[r]] = md(-A[r][fc]);
        for(int c = 0; c < T; c++){ if(!h[c]){ fprintf(stderr, "kein volles Gewicht\n"); return 3; }
            if(idx[c] >= K) col[(size_t)(idx[c]-K)*NSp + s] = (uint8_t)h[c]; }
        s++;
        int i = T-1; while(i >= 0 && idx[i] == N-T+i) i--; if(i < 0) break;
        idx[i]++; for(int j = i+1; j < T; j++) idx[j] = idx[j-1]+1;
    }
    /* Aufgaben: fuehrende Eins an l, dann bis zu zwei Praefixkoordinaten */
    int ntask = 0; int (*task)[4] = malloc(sizeof(int[4]) * (size_t)R*P*P);
    for(int l = 0; l < R; l++){
        int f = R-1-l, np = f >= 2 ? 2 : f;
        int cnt = 1; for(int i = 0; i < np; i++) cnt *= P;
        for(int c = 0; c < cnt; c++){ task[ntask][0] = l; task[ntask][1] = np; task[ntask][2] = c % P; task[ntask][3] = c / P; ntask++; }
    }
    long long *hist = calloc((size_t)NS+1, sizeof(long long));
    #pragma omp parallel
    {
        long long *lh = calloc((size_t)NS+1, sizeof(long long));
        uint8_t *v = aligned_alloc(64, NSp);
        #pragma omp for schedule(dynamic,1)
        for(int ti = 0; ti < ntask; ti++){
            int l = task[ti][0], np = task[ti][1];
            memset(v, 0, NSp);
            int pre[2] = {task[ti][2], task[ti][3]};
            for(int S = 0; S < NS; S++){ int a = col[(size_t)l*NSp+S];
                for(int q = 0; q < np; q++) a += pre[q]*col[(size_t)(l+1+q)*NSp+S];
                v[S] = (uint8_t)(a % P); }
            int g = R-1-l-np, base = l+1+np; int dg[16] = {0};
            while(1){
                int z = 0; for(int S = 0; S < NS; S++) z += (v[S] == 0);
                lh[z]++;
                int i = g-1;
                while(i >= 0){
                    const uint8_t *cc = col + (size_t)(base+i)*NSp;
                    for(int S = 0; S < NSp; S++){ uint8_t a = v[S] + cc[S]; v[S] = a >= P ? a - P : a; }
                    if(++dg[i] == P){ dg[i] = 0; i--; } else break;
                }
                if(i < 0) break;
            }
        }
        #pragma omp critical
        for(int m = 0; m <= NS; m++) hist[m] += lh[m];
        free(lh); free(v);
    }
    long long tot = 0; for(int m = 0; m <= NS; m++) tot += hist[m]*(P-1);
    long long expect = 1; for(int i = 0; i < R; i++) expect *= P; expect -= 1;
    printf("mu.c p=%d t=%d nmiss=%d: X = GRS[%d,%d], C(%d,%d) = %d t-Mengen, Nebenklassen ausser X: %lld (erwartet %lld)\n", P, T, nmiss, N, K, N, T, NS, tot, expect);
    int shown = 0, mu = -1;
    printf("  kleinste Werte m (Nebenklassen):");
    for(int m = 0; m <= NS && shown < 5; m++) if(hist[m]){ if(mu < 0) mu = m; printf(" %d (%lld)", m, hist[m]*(P-1)); shown++; }
    printf("\n  mu = %d\n", mu);
    return 0;
}
