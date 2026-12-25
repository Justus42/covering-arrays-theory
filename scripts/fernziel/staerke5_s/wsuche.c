/* wsuche.c -- Satz W fuer einen kommutativen Praesemikoerper (W, *) ungerader Ordnung, vollstaendig (STAERKE5-S).
 *
 * Q(x) = (x*x)/2, B(x,y) = x*y.  C(Q) = { M additiv : Q + M hoechstens 2-zu-1 }.  Satz W: C(Q) = { B(.,c) : c in W }.
 *
 * Normierung: Q + M + B(.,c) ist eine Verschiebung von Q + M plus Konstante, also ist C(Q) Vereinigung von
 * Nebenklassen von S = {B(.,c)}.  Jede Nebenklasse enthaelt genau ein M mit M(e_0) = 0 (c -> B(e_0,c) bijektiv).
 * Gesucht werden daher alle M mit M(e_0) = 0; Satz W gilt genau dann, wenn nur M = 0 gefunden wird.
 * |C(Q)| = q * (Zahl der Funde).
 *
 * Paare: Q(x+d) = Q(x) + B(x,d) + Q(d), also (Q+M)(x+d) = (Q+M)(x) <=> B(x,d) = -(Q(d) + M(d)), genau ein x je d.
 * Q + M hoechstens 2-zu-1 <=> die Paare {x, x+d} (d bis auf Vorzeichen) sind paarweise disjunkt.
 * Tiefensuche ueber m_i = M(e_i), e_i = i-ter Ziffernvektor; Ebene i prueft die d = u + j e_i, u < p^i, 1 <= j <= (p-1)/2.
 *
 * Elemente: ganze Zahlen 0..q-1 als Ziffern zur Basis p (Addition ziffernweise).
 * Bauarten (Multiplikation):
 *   koerper p n e k     x*y = x^(p^k) y + x y^(p^k) ueber GF(p^n) (k = 0: 2xy, Koerper; sonst Albert-Zwillingskoerper)
 *   dickson p m s       (a,b)*(c,d) = (ac + j (bd)^(p^s), ad + bc) ueber GF(p^m)^2, j erstes Nichtquadrat
 *   ganley  r           (a,b)*(c,d) = (ac - b^9 d - b d^9, ad + bc + b^3 d^3) ueber GF(3^r)^2, r ungerade
 *   cg      r           Cohen-Ganley: (ac + j bd + j^3 (bd)^9, ad + bc + j (bd)^3) ueber GF(3^r)^2, j Nichtquadrat
 *   tafel   p n datei   x*y aus Datei (q*q Zahlen, Zeile x)
 * Aufruf: wsuche BAUART ARGS [threads]; mit IDEAL=1 nur die Ordnungen der Idealisatoren von S (Isotopie-Invarianten).
 * Ausgabe: planar (alle x -> B(x,d) bijektiv), kommutativ, Zahl der Funde, |C(Q)|, Satz W ja/nein, Nachpruefung, Fehler.
 * Nur Standardbibliothek und POSIX-Threads.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <pthread.h>
#include <time.h>

static int p, n, q, PW[24];
static int *ADDT;           /* q*q */
static int *NEGT;
static int *BT;             /* B(x,y) = BT[x*q+y] */
static int *INV;            /* INV[d*q + w] = x mit B(x,d) = w */
static int *QV;             /* Q(x) */
static int fehler = 0;

static inline int add(int a, int b) { return ADDT[a * q + b]; }
static inline int neg(int a) { return NEGT[a]; }
static int smul(int c, int a) { int r = 0; c %= p; if (c < 0) c += p; for (int i = 0; i < c; i++) r = add(r, a); return r; }

/* ---- kleiner Koerper GF(p^m) mit Log-Tafeln ---- */
typedef struct { int p, m, k, *add, *neg, *lg, *ex; } Kp;
static Kp *kneu(int pp, int m) {
    Kp *K = calloc(1, sizeof(Kp)); K->p = pp; K->m = m; int kk = 1; for (int i = 0; i < m; i++) kk *= pp; K->k = kk;
    int pw[24]; pw[0] = 1; for (int i = 1; i <= m; i++) pw[i] = pw[i - 1] * pp;
    K->add = malloc(sizeof(int) * kk * kk); K->neg = malloc(sizeof(int) * kk);
    for (int a = 0; a < kk; a++) for (int b = 0; b < kk; b++) { int r = 0, x = a, y = b; for (int i = 0; i < m; i++) { r += ((x % pp + y % pp) % pp) * pw[i]; x /= pp; y /= pp; } K->add[a * kk + b] = r; }
    for (int a = 0; a < kk; a++) { int r = 0, x = a; for (int i = 0; i < m; i++) { r += ((pp - x % pp) % pp) * pw[i]; x /= pp; } K->neg[a] = r; }
    K->lg = malloc(sizeof(int) * kk); K->ex = malloc(sizeof(int) * kk);
    if (m == 1) { /* Primkoerper: primitive Wurzel suchen */
        for (int g = 2; g < pp; g++) { int x = 1, ok = 1; for (int i = 0; i < kk; i++) K->lg[i] = -1;
            for (int e = 0; e < kk - 1; e++) { if (K->lg[x] != -1) { ok = 0; break; } K->lg[x] = e; K->ex[e] = x; x = x * g % pp; }
            if (ok) break; }
    } else {
        for (int c = 1; c < kk; c++) { int x = 1, ok = 1; for (int i = 0; i < kk; i++) K->lg[i] = -1;
            for (int e = 0; e < kk - 1; e++) {
                if (K->lg[x] != -1) { ok = 0; break; } K->lg[x] = e; K->ex[e] = x;
                int top = x / pw[m - 1], rest = x % pw[m - 1]; int t = 0; for (int i = 0; i < top; i++) t = K->add[t * kk + c];
                x = K->add[(rest * pp) * kk + t]; }
            if (ok && x == 1) break;
            if (c == kk - 1) { fprintf(stderr, "kein primitives Polynom\n"); exit(1); } }
    }
    K->ex[kk - 1] = 1; return K;
}
static inline int kadd(Kp *K, int a, int b) { return K->add[a * K->k + b]; }
static inline int kmul(Kp *K, int a, int b) { if (!a || !b) return 0; return K->ex[(K->lg[a] + K->lg[b]) % (K->k - 1)]; }
static inline int kpow(Kp *K, int a, long e) { if (!a) return e == 0; return K->ex[(long)K->lg[a] * e % (K->k - 1)]; }
static inline int ksc(Kp *K, int c, int a) { int r = 0; c %= K->p; if (c < 0) c += K->p; for (int i = 0; i < c; i++) r = kadd(K, r, a); return r; }
static int knichtquadrat(Kp *K) { for (int a = 1; a < K->k; a++) if (K->lg[a] % 2) return a; return -1; }

static void tafeln_add(void) {
    ADDT = malloc(sizeof(int) * q * q); NEGT = malloc(sizeof(int) * q);
    for (int a = 0; a < q; a++) for (int b = 0; b < q; b++) { int r = 0, x = a, y = b; for (int i = 0; i < n; i++) { r += ((x % p + y % p) % p) * PW[i]; x /= p; y /= p; } ADDT[a * q + b] = r; }
    for (int a = 0; a < q; a++) { int r = 0, x = a; for (int i = 0; i < n; i++) { r += ((p - x % p) % p) * PW[i]; x /= p; } NEGT[a] = r; }
}

static char NAME[256];
static void baue(int argc, char **argv) {
    const char *art = argv[1];
    if (!strcmp(art, "koerper")) {
        p = atoi(argv[2]); n = atoi(argv[3]); int k = atoi(argv[4]);
        Kp *K = kneu(p, n); q = K->k; long pk = 1; for (int i = 0; i < k; i++) pk *= p;
        BT = malloc(sizeof(int) * q * q);
        for (int x = 0; x < q; x++) for (int y = 0; y < q; y++) BT[x * q + y] = kadd(K, kmul(K, kpow(K, x, pk), y), kmul(K, x, kpow(K, y, pk)));
        snprintf(NAME, sizeof NAME, "koerper GF(%d^%d), x*y = x^(%d^%d) y + x y^(%d^%d)", p, n, p, k, p, k);
    } else if (!strcmp(art, "dickson") || !strcmp(art, "ganley") || !strcmp(art, "cg")) {
        int m, s = 0;
        if (!strcmp(art, "dickson")) { p = atoi(argv[2]); m = atoi(argv[3]); s = atoi(argv[4]); }
        else { p = 3; m = atoi(argv[2]); }
        Kp *K = kneu(p, m); int k = K->k; q = k * k; n = 2 * m; int j = knichtquadrat(K);
        long ps = 1; for (int i = 0; i < s; i++) ps *= p;
        BT = malloc(sizeof(int) * q * q);
        for (int x = 0; x < q; x++) for (int y = 0; y < q; y++) {
            int a = x % k, b = x / k, c = y % k, d = y / k, r1, r2;
            int bd = kmul(K, b, d);
            if (!strcmp(art, "dickson")) {
                r1 = kadd(K, kmul(K, a, c), kmul(K, j, kpow(K, bd, ps)));
                r2 = kadd(K, kmul(K, a, d), kmul(K, b, c));
            } else if (!strcmp(art, "ganley")) {
                r1 = kadd(K, kmul(K, a, c), K->neg[kadd(K, kmul(K, kpow(K, b, 9), d), kmul(K, b, kpow(K, d, 9)))]);
                r2 = kadd(K, kadd(K, kmul(K, a, d), kmul(K, b, c)), kmul(K, kpow(K, b, 3), kpow(K, d, 3)));
            } else {
                int j3 = kpow(K, j, 3);
                r1 = kadd(K, kadd(K, kmul(K, a, c), kmul(K, j, bd)), kmul(K, j3, kpow(K, bd, 9)));
                r2 = kadd(K, kadd(K, kmul(K, a, d), kmul(K, b, c)), kmul(K, j, kpow(K, bd, 3)));
            }
            BT[x * q + y] = r1 + k * r2;
        }
        if (!strcmp(art, "dickson")) snprintf(NAME, sizeof NAME, "dickson GF(%d^%d)^2, sigma = x^(%d^%d), j = %d", p, m, p, s, j);
        else snprintf(NAME, sizeof NAME, "%s GF(3^%d)^2, j = %d", art, m, j);
    } else if (!strcmp(art, "tafel")) {
        p = atoi(argv[2]); n = atoi(argv[3]); q = 1; for (int i = 0; i < n; i++) q *= p;
        FILE *fp = fopen(argv[4], "r"); if (!fp) { perror(argv[4]); exit(1); }
        BT = malloc(sizeof(int) * q * q); for (long i = 0; i < (long)q * q; i++) if (fscanf(fp, "%d", &BT[i]) != 1) { fprintf(stderr, "Tafel zu kurz\n"); exit(1); }
        fclose(fp); snprintf(NAME, sizeof NAME, "tafel %s", argv[4]);
    } else { fprintf(stderr, "unbekannte Bauart\n"); exit(1); }
    if (p > 61) { fprintf(stderr, "p > 61 nicht unterstuetzt\n"); exit(1); }
    PW[0] = 1; for (int i = 1; i <= n; i++) PW[i] = PW[i - 1] * p;
}

/* ---- Tiefensuche ---- */
/* je Thread eigene Zaehler, mit Polster (kein gemeinsamer Atomzaehler, kein false sharing) */
typedef struct { int tid, nth; long knoten, funde; int *used, *M; long ke[24]; char pad[64]; } Arb;
static int NTH = 4;
static int *ERG; static int nerg = 0; static pthread_mutex_t mx = PTHREAD_MUTEX_INITIALIZER;
static int jmax, TEIL_I = 0, TEIL_K = 1;
static long KNOTEN_EBENE[24];

/* Ebene i: setze M(e_i) = m, markiere Paare der neuen d; gibt Zahl der markierten Punkte zurueck oder -1 */
static int setze(Arb *A, int i, int m, int *stack) {
    int ns = 0, base = PW[i];
    int *M = A->M, *used = A->used;
    int jm[64]; jm[0] = 0; for (int t = 1; t < p; t++) jm[t] = add(jm[t - 1], m);
    /* erst pruefen (M(u + j e_i) = M(u) + j m, ohne Schreiben), dann M fortsetzen */
    for (int jj = 1; jj <= jmax; jj++) for (int u = 0; u < base; u++) {
        int d = u + jj * base;
        int w = neg(add(QV[d], add(M[u], jm[jj])));
        int x = INV[(long)d * q + w], y = add(x, d);
        if (used[x] || used[y]) { for (int s = 0; s < ns; s++) used[stack[s]] = 0; return -1; }
        used[x] = 1; stack[ns++] = x; used[y] = 1; stack[ns++] = y;
    }
    for (int t = 1; t < p; t++) for (int u = 0; u < base; u++) M[u + t * base] = add(M[u], jm[t]);
    return ns;
}
static void tiefe(Arb *A, int i) {
    if (i == n) {
        A->funde++;
        pthread_mutex_lock(&mx); ERG = realloc(ERG, sizeof(int) * (nerg + 1) * n);
        for (int t = 0; t < n; t++) ERG[nerg * n + t] = A->M[PW[t]];
        nerg++; pthread_mutex_unlock(&mx);
        return;
    }
    int *stack = malloc(sizeof(int) * 2 * PW[i] * jmax + 2);
    for (int m = 0; m < q; m++) {
        if (i == 1 && ((m / TEIL_K) % A->nth != A->tid || m % TEIL_K != TEIL_I)) continue;
        A->knoten++;
        A->ke[i]++;
        int ns = setze(A, i, m, stack);
        if (ns < 0) continue;
        tiefe(A, i + 1);
        for (int s = 0; s < ns; s++) A->used[stack[s]] = 0;
    }
    free(stack);
}
static void *lauf(void *arg) {
    Arb *A = arg; A->used = calloc(q, sizeof(int)); A->M = calloc(q, sizeof(int));
    int stack[64];
    /* Ebene 0: M(e_0) = 0 */
    int ns = setze(A, 0, 0, stack);
    if (ns < 0) { fprintf(stderr, "Q nicht 2-zu-1?\n"); return NULL; }
    if (n == 1) { if (A->tid == 0) tiefe(A, 1); return NULL; }
    tiefe(A, 1);
    return NULL;
}

/* Nachpruefung: Fasern von Q + M zaehlen (M aus Bildern der Basis) */
static int fasern_ok(const int *mb, int *einzel) {
    int *Mv = calloc(q, sizeof(int)), *cnt = calloc(q, sizeof(int)), ok = 1, e = 0;
    for (int x = 1; x < q; x++) { int r = 0, y = x; for (int t = 0; t < n; t++) { r = add(r, smul(y % p, mb[t])); y /= p; } Mv[x] = r; }
    for (int x = 0; x < q; x++) cnt[add(QV[x], Mv[x])]++;
    for (int v = 0; v < q; v++) { if (cnt[v] > 2) ok = 0; if (cnt[v] == 1) e++; }
    free(Mv); free(cnt); *einzel = e; return ok && e == 1;
}

/* Idealisatoren der Spreizmenge S = {L_c}, L_c(x) = B(x,c): I_l = {A : A L_c in S fuer alle c}, I_r = {A : L_c A in S}.
 * Ihre Ordnungen sind Isotopie-Invarianten (S -> U S V).  Loesung eines linearen Systems ueber GF(p) in A und den
 * Koeffizienten lambda_ij mit A L_i = sum_j lambda_ij L_j (bzw. L_i A = ...); Rueckgabe: Dimension ueber GF(p). */
static int ideal_dim(int rechts) {
    int N = 2 * n * n, R = n * n * n, L[24][24][24], rang = 0;
    for (int i = 0; i < n; i++) for (int t = 0; t < n; t++) { int v = BT[PW[t] * q + PW[i]];
        for (int s = 0; s < n; s++) { L[i][s][t] = v % p; v /= p; } }
    int *E = calloc((size_t)R * N, sizeof(int));
    for (int i = 0; i < n; i++) for (int s = 0; s < n; s++) for (int t = 0; t < n; t++) {
        int *z = &E[(size_t)((i * n + s) * n + t) * N];
        for (int u = 0; u < n; u++) {
            if (!rechts) z[s * n + u] = (z[s * n + u] + L[i][u][t]) % p;   /* (A L_i)[s][t] */
            else z[u * n + t] = (z[u * n + t] + L[i][s][u]) % p;           /* (L_i A)[s][t] */
        }
        for (int j = 0; j < n; j++) z[n * n + i * n + j] = (p - L[j][s][t]) % p;
    }
    for (int c = 0; c < N && rang < R; c++) {
        int piv = -1; for (int r = rang; r < R; r++) if (E[(size_t)r * N + c]) { piv = r; break; }
        if (piv < 0) continue;
        for (int k = 0; k < N; k++) { int h = E[(size_t)piv * N + k]; E[(size_t)piv * N + k] = E[(size_t)rang * N + k]; E[(size_t)rang * N + k] = h; }
        int a = E[(size_t)rang * N + c], ai = 1; while (a * ai % p != 1) ai++;
        for (int k = 0; k < N; k++) E[(size_t)rang * N + k] = E[(size_t)rang * N + k] * ai % p;
        for (int r = 0; r < R; r++) if (r != rang && E[(size_t)r * N + c]) { int f = E[(size_t)r * N + c];
            for (int k = 0; k < N; k++) E[(size_t)r * N + k] = ((E[(size_t)r * N + k] - f * E[(size_t)rang * N + k]) % p + p) % p; }
        rang++;
    }
    free(E); return N - rang;
}

int main(int argc, char **argv) {
    if (argc < 3) { fprintf(stderr, "Aufruf: wsuche BAUART ARGS [threads]\n"); return 2; }
    baue(argc, argv);
    int nargs = !strcmp(argv[1], "ganley") || !strcmp(argv[1], "cg") ? 3 : 5;
    if (argc > nargs) NTH = atoi(argv[nargs]);
    jmax = (p - 1) / 2;
    { const char *t = getenv("TEIL"); if (t && sscanf(t, "%d/%d", &TEIL_I, &TEIL_K) == 2) printf("Teillauf %d/%d (Ebene-1-Werte m mit m %% %d == %d)\n", TEIL_I, TEIL_K, TEIL_K, TEIL_I); }
    tafeln_add();
    clock_t t0 = clock(); time_t w0 = time(NULL);
    /* Pruefungen: biadditiv (Stichprobe ueber Basis), kommutativ, planar */
    int komm = 1, biadd = 1, planar = 1;
    for (int x = 0; x < q; x++) for (int y = 0; y < q; y++) if (BT[x * q + y] != BT[y * q + x]) komm = 0;
    for (int x = 0; x < q && biadd; x++) for (int t = 0; t < n; t++) for (int y = 0; y < q; y++)
        if (BT[x * q + add(y, PW[t])] != add(BT[x * q + y], BT[x * q + PW[t]])) { biadd = 0; break; }
    INV = malloc(sizeof(int) * (long)q * q);
    for (int d = 1; d < q; d++) { for (int w = 0; w < q; w++) INV[(long)d * q + w] = -1;
        for (int x = 0; x < q; x++) { int w = BT[x * q + d]; if (INV[(long)d * q + w] != -1) planar = 0; INV[(long)d * q + w] = x; } }
    /* Q(x) = B(x,x)/2: halbieren = mit (p+1)/2 multiplizieren */
    QV = malloc(sizeof(int) * q); for (int x = 0; x < q; x++) QV[x] = smul((p + 1) / 2, BT[x * q + x]);
    printf("%s: q = %d, kommutativ %d, biadditiv %d, planar %d\n", NAME, q, komm, biadd, planar);
    if (!komm || !biadd || !planar) { printf("  Fehler 1\n"); return 1; }
    if (getenv("IDEAL")) {   /* nur Invarianten, keine Suche */
        int dl = ideal_dim(0), dr = ideal_dim(1);
        printf("  Idealisatoren der Spreizmenge: |I_l| = %d^%d, |I_r| = %d^%d\n", p, dl, p, dr);
        return 0;
    }
    pthread_t th[64]; Arb A[64]; memset(A, 0, sizeof A);
    for (int t = 0; t < NTH; t++) { A[t].tid = t; A[t].nth = NTH; pthread_create(&th[t], NULL, lauf, &A[t]); }
    long kn = 0; for (int t = 0; t < NTH; t++) { pthread_join(th[t], NULL); kn += A[t].knoten; for (int i = 0; i < 24; i++) KNOTEN_EBENE[i] += A[t].ke[i]; }
    /* Funde nachpruefen */
    int nur0 = 1, schlecht = 0;
    for (int f = 0; f < nerg; f++) { int e, z = 1; for (int t = 0; t < n; t++) if (ERG[f * n + t]) z = 0; if (!z) nur0 = 0;
        if (!fasern_ok(&ERG[f * n], &e)) schlecht++; }
    int null[24] = {0}, e0; int q2zu1 = fasern_ok(null, &e0);
    if (!q2zu1) schlecht++;
    /* Gegenprobe: zufaellige Elemente B(.,c) sind 2-zu-1 */
    srand(12345); int sok = 1;
    for (int r = 0; r < 20; r++) { int c = rand() % q, mb[24]; for (int t = 0; t < n; t++) mb[t] = BT[PW[t] * q + c]; if (!fasern_ok(mb, &e0)) sok = 0; }
    if (!sok) schlecht++;
    fehler += schlecht + (nerg != 1) * 0;
    if (TEIL_K > 1) {
        printf("  TEILFUNDE %d (davon M = 0: %d)\n", nerg, nerg == 1 && nur0 ? 1 : 0);
        for (int f = 0; f < nerg; f++) { printf("  FUND"); for (int t = 0; t < n; t++) printf(" %d", ERG[f * n + t]); printf("\n"); }
    } else
    printf("  Funde mit M(e_0) = 0: %d, davon M = 0: %s; |C(Q)| = %ld; Satz W: %s\n", nerg, nerg >= 1 && nur0 ? "ja" : "nein",
           (long)nerg * q, (nerg == 1 && nur0) ? "gilt" : "verletzt");
    printf("  Nachpruefung: Funde einzeln 2-zu-1, Q 2-zu-1, 20 Stichproben B(.,c) 2-zu-1: %s\n", schlecht ? "FEHLER" : "ok");
    printf("  Fehler %d\n", fehler + ((nerg == 1 && nur0) ? 0 : 0));
    fprintf(stderr, "  Knoten je Ebene:"); for (int i = 1; i < n; i++) fprintf(stderr, " %ld", KNOTEN_EBENE[i]); fprintf(stderr, "\n");
    fprintf(stderr, "  [%s] Knoten %ld, CPU %.1f s, Wand %ld s\n", NAME, kn, (double)(clock() - t0) / CLOCKS_PER_SEC, (long)(time(NULL) - w0));
    return 0;
}
