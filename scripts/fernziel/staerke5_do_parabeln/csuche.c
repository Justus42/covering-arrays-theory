/* csuche.c -- die Menge C(f) fuer eine planare Funktion f auf GF(p^n), vollstaendig (STAERKE5-DO-PARABELN).
 *
 * C(f) = { M additiv : f + M nimmt jeden Wert hoechstens zweimal an }.
 * f + L ist Parabel (Oval mit Tangente l_inf in P) einer Translationsebene mit Spreizmenge Phi genau dann,
 * wenn L - Phi in C(f) liegt; eine Parabel braucht also |C(f)| >= q.
 *
 * Aufruf:
 *   csuche suche  p n POLY [threads]   Tiefensuche ueber M(e_0), ..., M(e_{n-1}) (e_i = alpha^i)
 *   csuche brute  p n POLY             alle q^n additiven M einzeln (Gegenprobe, nur fuer kleine q)
 *   csuche alle   p n                  alle planaren f mit f(0) = 0 (nur q <= 9): (S) und DO-Form
 *   TEIL=i/K csuche suche ...          Teillauf: nur Aufgaben a mit a % K == i, gibt die Funde als "FUND ..." aus
 *   csuche zusammen p n POLY < Dateien  Abschluss und Nachpruefung der Funde aller Teillaeufe
 * POLY: Terme "c:e" mit Komma getrennt, f(x) = sum c x^e, c ganz (mod p), z. B. "1:14" oder "1:10,1:6,-1:2".
 *
 * Suche: Fuer d != 0 hat f + M genau ein Paar {x, x + d} gleichen Werts (f planar): D_d f(x) = -M(d).
 * f + M ist hoechstens 2-zu-1 genau dann, wenn diese Paare (d bis auf Vorzeichen) paarweise disjunkt sind.
 * Ebene i legt m_i = M(e_i) fest; neu sind die d = u + j e_i (u im Spann von e_0..e_{i-1}, 1 <= j <= (p-1)/2),
 * ihre Paare werden markiert, Kollision => Abbruch.  Symmetrie: Ist f(x^p) = f(x)^p (Koeffizienten in GF(p)),
 * so ist mit M auch x -> M(x^p)^(1/p) in C(f); ist f gerade, so mit M auch -M.  Daher genuegt m_0 aus einem
 * Vertretersystem der Bahnen von m -> +-m^(p^j); C(f) ist der Abschluss der Funde unter dieser Gruppe.
 * Jedes Element des Abschlusses wird einzeln nachgeprueft (Fasern gezaehlt).
 *
 * Ausgabe je f: planar, gerade, |A(f)| (A(f) = {w : x -> f(x+w) - f(x) affin}), |C(f)|, davon punktsymmetrisch
 * (f + M = h mit h(2 x0 - x) = h(x), x0 der Einzelpunkt), ob C(f) eine Spreizmenge ist, Fehlerzahl.
 * Nur Standardbibliothek und POSIX-Threads.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <pthread.h>
#include <time.h>

static int p, n, q;
static int *ADD, *NEG, *MUL, *LOG, *EXP;
static int *F;            /* Funktionstafel */
static int *SOL;          /* SOL[d*q + m] = x mit f(x+d) - f(x) = m */
static int PW[16];
static int SKAL, EXPO, *LE, *ORBMIN;   /* Skalierung x -> lambda x (nur Monome c x^e) */

static int add(int a, int b) { return ADD[a * q + b]; }
static int smul(int c, int a) { int r = 0; c %= p; if (c < 0) c += p; for (int i = 0; i < c; i++) r = add(r, a); return r; }
static int sub(int a, int b) { return add(a, NEG[b]); }
static int pwr(int a, long e) { if (a == 0) return e == 0 ? 1 : 0; return EXP[(long)LOG[a] * e % (q - 1)]; }
static int frob(int a) { return pwr(a, p); }
static int frobinv(int a) { return pwr(a, q / p); }

/* Koerper: Elemente als Ziffern zur Basis p (Koeffizienten von 1, alpha, ..., alpha^(n-1)); primitives Polynom */
static void koerper(void) {
    ADD = malloc(sizeof(int) * q * q); NEG = malloc(sizeof(int) * q);
    for (int a = 0; a < q; a++) for (int b = 0; b < q; b++) {
        int r = 0, x = a, y = b;
        for (int i = 0; i < n; i++) { r += ((x % p + y % p) % p) * PW[i]; x /= p; y /= p; }
        ADD[a * q + b] = r;
    }
    for (int a = 0; a < q; a++) { int r = 0, x = a; for (int i = 0; i < n; i++) { r += ((p - x % p) % p) * PW[i]; x /= p; } NEG[a] = r; }
    LOG = malloc(sizeof(int) * q); EXP = malloc(sizeof(int) * q);
    /* alpha^n = sum c_i alpha^i, c als Zahl 0..q-1; erstes primitives in aufsteigender Reihenfolge */
    for (int c = 1; c < q; c++) {
        int x = 1, ok = 1;
        for (int i = 0; i < q; i++) LOG[i] = -1;
        for (int k = 0; k < q - 1; k++) {
            if (LOG[x] != -1) { ok = 0; break; }
            LOG[x] = k; EXP[k] = x;
            /* x * alpha: Ziffern verschieben */
            int top = x / PW[n - 1], rest = x % PW[n - 1];
            x = add(rest * p, smul(top, c));
        }
        if (ok && x == 1) break;
        if (c == q - 1) { fprintf(stderr, "kein primitives Polynom\n"); exit(1); }
    }
    EXP[q - 1] = 1;
    MUL = malloc(sizeof(int) * q * q);
    for (int a = 0; a < q; a++) for (int b = 0; b < q; b++)
        MUL[a * q + b] = (a == 0 || b == 0) ? 0 : EXP[(LOG[a] + LOG[b]) % (q - 1)];
}

static void funktion(const char *s) {
    F = calloc(q, sizeof(int));
    char *buf = strdup(s), *tok = strtok(buf, ",");
    while (tok) {
        int c; long e; if (sscanf(tok, "%d:%ld", &c, &e) != 2) { fprintf(stderr, "POLY?\n"); exit(1); }
        for (int x = 0; x < q; x++) F[x] = add(F[x], smul(c, pwr(x, e)));
        tok = strtok(NULL, ",");
    }
    free(buf);
}

static int planar(const int *f) {
    int *cnt = malloc(sizeof(int) * q);
    for (int a = 1; a < q; a++) { memset(cnt, 0, sizeof(int) * q);
        for (int x = 0; x < q; x++) if (cnt[sub(f[add(x, a)], f[x])]++) { free(cnt); return 0; } }
    free(cnt); return 1;
}

/* M aus Basiswerten: M(sum c_i e_i) = sum c_i m_i; Element v hat Ziffern c_i */
static void lin(const int *m, int *M) {
    M[0] = 0;
    for (int i = 0; i < n; i++) for (int v = PW[i]; v < PW[i + 1]; v++) {
        int c = v / PW[i], u = v % PW[i]; M[v] = add(M[u], smul(c, m[i]));
    }
}

/* Fasergroessen von f + M: 1 = hoechstens 2-zu-1 */
static int zwei_zu_eins(const int *M) {
    int *cnt = calloc(q, sizeof(int)), ok = 1;
    for (int x = 0; x < q && ok; x++) if (++cnt[add(F[x], M[x])] > 2) ok = 0;
    free(cnt); return ok;
}

/* ---------- Suche ---------- */
typedef struct { int *m, *Mv, *used; long knoten; } Zustand;
static int nlos; static int **los;   /* Funde (Basiswerte) */
static pthread_mutex_t mx = PTHREAD_MUTEX_INITIALIZER;
static int *aufg; static int naufg, naechste;   /* Aufgaben: Paare (m_0, m_1) */
static long knoten_ges;
static int TEIL_I = 0, TEIL_K = 1;   /* Umgebung TEIL="i/K": nur Aufgaben a mit a % K == i */

static void fund(const int *m) {
    pthread_mutex_lock(&mx);
    los = realloc(los, sizeof(int *) * (nlos + 1)); los[nlos] = malloc(sizeof(int) * n); memcpy(los[nlos], m, sizeof(int) * n); nlos++;
    pthread_mutex_unlock(&mx);
}

/* setzt m_i, markiert neue Paare; Rueckgabe: Zahl markierter Punkte (>= 0) oder -1 bei Kollision (dann schon rueckgaengig) */
static int setze(Zustand *z, int i, int mi) {
    int *Mv = z->Mv, *used = z->used, cnt = 0;
    int stack[4096]; /* markierte Punkte dieser Ebene */
    z->m[i] = mi;
    /* zuerst die Paare (bricht meist frueh ab), M(d) nur fuer die Vertreter d = u + j e_i, j <= (p-1)/2 */
    for (int j = 1; j <= (p - 1) / 2; j++) {
        int jm = smul(j, mi);
        for (int u = 0; u < PW[i]; u++) {
            int d = u + j * PW[i];
            int md = add(Mv[u], jm); Mv[d] = md;
            int x = SOL[d * q + NEG[md]], y = add(x, d);
            if (used[x] || used[y]) { for (int k = 0; k < cnt; k++) used[stack[k]] = 0; return -1; }
            used[x] = 1; used[y] = 1; stack[cnt++] = x; stack[cnt++] = y;
        }
    }
    for (int j = (p + 1) / 2; j < p; j++) {
        int jm = smul(j, mi);
        for (int u = 0; u < PW[i]; u++) Mv[u + j * PW[i]] = add(Mv[u], jm);
    }
    if (SKAL) {   /* kanonisch: M(1) minimal unter allen +-(lambda^(-e) M(lambda))^(p^j) */
        int m0 = z->m[0];
        for (int v = PW[i]; v < PW[i + 1]; v++) if (ORBMIN[MUL[LE[v] * q + Mv[v]]] < m0) {
            for (int k = 0; k < cnt; k++) used[stack[k]] = 0;
            return -1;
        }
    }
    /* Punkte merken: in used als Ebene i+1 kodiert, zum Loeschen */
    for (int k = 0; k < cnt; k++) used[stack[k]] = i + 1;
    return cnt;
}
static void loesche(Zustand *z, int i) {
    for (int x = 0; x < q; x++) if (z->used[x] == i + 1) z->used[x] = 0;
}
static void rek(Zustand *z, int i) {
    if (i == n) { fund(z->m); return; }
    for (int mi = 0; mi < q; mi++) {
        z->knoten++;
        if (setze(z, i, mi) < 0) continue;
        rek(z, i + 1);
        loesche(z, i);
    }
}
static void *arbeiter(void *arg) {
    (void)arg;
    Zustand z; z.m = calloc(n, sizeof(int)); z.Mv = calloc(q, sizeof(int)); z.used = calloc(q, sizeof(int)); z.knoten = 0;
    while (1) {
        pthread_mutex_lock(&mx); int a = naechste < naufg ? naechste++ : -1;
        if (a >= 0 && naufg >= 1000 && a % (naufg / 10) == 0) fprintf(stderr, "  [Aufgabe %d von %d]\n", a, naufg);
        pthread_mutex_unlock(&mx);
        if (a < 0) break;
        if (a % TEIL_K != TEIL_I) continue;
        int m0 = aufg[2 * a], m1 = aufg[2 * a + 1];
        memset(z.used, 0, sizeof(int) * q);
        if (setze(&z, 0, m0) < 0) continue;
        if (n == 1) { fund(z.m); continue; }
        z.knoten++;
        if (setze(&z, 1, m1) < 0) continue;
        rek(&z, 2);
    }
    pthread_mutex_lock(&mx); knoten_ges += z.knoten; pthread_mutex_unlock(&mx);
    free(z.m); free(z.Mv); free(z.used);
    return NULL;
}

static int cmp_tupel(const void *a, const void *b) {
    const int *x = *(int * const *)a, *y = *(int * const *)b;
    for (int i = 0; i < n; i++) if (x[i] != y[i]) return x[i] - y[i];
    return 0;
}

/* Abbildungen der Gruppe auf Basistupel */
static void basis_von(const int *M, int *m) { for (int i = 0; i < n; i++) m[i] = M[PW[i]]; }
static void g_frob(const int *m, int *r) {   /* M'(x) = M(x^p)^(1/p) */
    int *M = malloc(sizeof(int) * q), *R = malloc(sizeof(int) * q); lin(m, M);
    for (int x = 0; x < q; x++) R[x] = frobinv(M[frob(x)]);
    basis_von(R, r); free(M); free(R);
}
static void g_neg(const int *m, int *r) { for (int i = 0; i < n; i++) r[i] = NEG[m[i]]; }
static void g_skal(const int *m, int *r) {   /* M'(x) = alpha^(-e) M(alpha x) */
    int *M = malloc(sizeof(int) * q), *R = malloc(sizeof(int) * q); lin(m, M);
    int a = EXP[1];
    for (int x = 0; x < q; x++) R[x] = MUL[LE[a] * q + M[MUL[a * q + x]]];
    basis_von(R, r); free(M); free(R);
}

static int finde(int **liste, int k, const int *m) {
    for (int i = 0; i < k; i++) if (!memcmp(liste[i], m, sizeof(int) * n)) return 1;
    return 0;
}

static void auswertung(int frob_ok, int gerade, int dauer_merken) {
    (void)dauer_merken;
    /* Abschluss */
    int cap = nlos + 16, k = nlos; int **C = malloc(sizeof(int *) * cap);
    for (int i = 0; i < nlos; i++) { C[i] = malloc(sizeof(int) * n); memcpy(C[i], los[i], sizeof(int) * n); }
    for (int i = 0; i < k; i++) {
        int r[16];
        for (int g = 0; g < 3; g++) {
            if (g == 0 && !frob_ok) continue;
            if (g == 1 && !gerade) continue;
            if (g == 2 && !SKAL) continue;
            if (g == 0) g_frob(C[i], r); else if (g == 1) g_neg(C[i], r); else g_skal(C[i], r);
            if (!finde(C, k, r)) { if (k == cap) { cap *= 2; C = realloc(C, sizeof(int *) * cap); }
                C[k] = malloc(sizeof(int) * n); memcpy(C[k], r, sizeof(int) * n); k++; }
        }
    }
    qsort(C, k, sizeof(int *), cmp_tupel);
    /* Nachpruefung, Punktsymmetrie */
    int fehler = 0, sym = 0; int *M = malloc(sizeof(int) * q), *h = malloc(sizeof(int) * q), *cnt = malloc(sizeof(int) * q);
    int **tafel = malloc(sizeof(int *) * k);
    for (int i = 0; i < k; i++) {
        lin(C[i], M);
        if (!zwei_zu_eins(M)) fehler++;
        for (int x = 0; x < q; x++) h[x] = add(F[x], M[x]);
        memset(cnt, 0, sizeof(int) * q); for (int x = 0; x < q; x++) cnt[h[x]]++;
        int x0 = -1, einz = 0; for (int x = 0; x < q; x++) if (cnt[h[x]] == 1) { x0 = x; einz++; }
        if (einz != 1) fehler++;
        int s = 1, w = add(x0, x0);
        for (int x = 0; x < q && s; x++) if (h[sub(w, x)] != h[x]) s = 0;
        sym += s;
        tafel[i] = malloc(sizeof(int) * q); memcpy(tafel[i], M, sizeof(int) * q);
    }
    /* Spreizmenge? (paarweise bijektive Differenzen), nur wenn |C| <= 800 */
    int spreiz = -1;
    if (k <= 800) {
        spreiz = 1;
        for (int i = 0; i < k && spreiz; i++) for (int j = i + 1; j < k && spreiz; j++) {
            memset(cnt, 0, sizeof(int) * q);
            for (int x = 0; x < q; x++) if (cnt[sub(tafel[i][x], tafel[j][x])]++) { spreiz = 0; break; }
        }
    }
    printf("  |C(f)| = %d (Funde vor Abschluss %d), davon punktsymmetrisch %d", k, nlos, sym);
    if (spreiz >= 0) printf(", C(f) Spreizmenge: %s", spreiz ? "ja" : "nein");
    printf("\n  Fehler %d\n", fehler);
    if (k <= 4) for (int i = 0; i < k; i++) { printf("  M(e_i):"); for (int j = 0; j < n; j++) printf(" %d", C[i][j]); printf("\n"); }
    for (int i = 0; i < k; i++) { free(C[i]); free(tafel[i]); }
    free(C); free(tafel); free(M); free(h); free(cnt);
}

/* |A(f)|: w mit D_w f affin */
static int a_menge(const int *f) {
    int na = 0, *g = malloc(sizeof(int) * q);
    for (int w = 0; w < q; w++) {
        for (int x = 0; x < q; x++) g[x] = sub(sub(f[add(x, w)], f[x]), sub(f[w], f[0]));
        int ok = 1;
        for (int i = 0; i < n && ok; i++) for (int x = 0; x < q && ok; x++) if (g[add(x, PW[i])] != add(g[x], g[PW[i]])) ok = 0;
        na += ok;
    }
    free(g); return na;
}

static void kopf(const char *poly) {
    funktion(poly);
    int pl = planar(F);
    int ger = 1; for (int x = 0; x < q; x++) if (F[NEG[x]] != F[x]) ger = 0;
    int fr = 1; for (int x = 0; x < q; x++) if (F[frob(x)] != frob(F[x])) fr = 0;
    printf("GF(%d^%d) f = %s: planar %d, gerade %d, Frobenius-vertraeglich %d, |A(f)| = %d\n", p, n, poly, pl, ger, fr, a_menge(F));
    if (!pl) { printf("  nicht planar, keine Suche\n"); exit(0); }
    SOL = malloc(sizeof(int) * q * q);
    for (int d = 0; d < q; d++) for (int x = 0; x < q; x++) SOL[d * q + sub(F[add(x, d)], F[x])] = x;
}


/* ---------- alle planaren f (q <= 9) ---------- */
static int Af[9], AD[9][9];
static long A_anz, A_do, A_zz, A_dozz, A_sym;
static void alle_blatt(void) {
    int *f = Af; A_anz++;
    int isdo = 1;
    for (int a = 1; a < q && isdo; a++) for (int b = 1; b < q && isdo; b++) {
        int c0 = sub(sub(f[add(a, b)], f[a]), sub(f[b], f[0]));
        for (int y = 0; y < q && isdo; y++)
            if (sub(sub(f[add(add(y, a), b)], f[add(y, a)]), sub(f[add(y, b)], f[y])) != c0) isdo = 0;
    }
    A_do += isdo;
    int cnt[9] = {0}, z = 1; for (int y = 0; y < q; y++) if (++cnt[f[y]] > 2) z = 0;
    if (!z) return;
    A_zz++; A_dozz += isdo;
    int x0 = -1; for (int y = 0; y < q; y++) if (cnt[f[y]] == 1) x0 = y;
    int s = 1, w = add(x0, x0); for (int y = 0; y < q; y++) if (f[sub(w, y)] != f[y]) s = 0;
    A_sym += s;
}
static void alle_rek(int x) {
    if (x == q) { alle_blatt(); return; }
    for (int v = 0; v < q; v++) {
        Af[x] = v;
        int ok = 1, k, ma[18], mv[18], nm = 0;
        for (int y = 0; y < x && ok; y++) {
            int a = sub(x, y), b = sub(y, x), da = sub(v, Af[y]), db = sub(Af[y], v);
            if (AD[a][da]) { ok = 0; break; } AD[a][da] = 1; ma[nm] = a; mv[nm++] = da;
            if (AD[b][db]) { ok = 0; break; } AD[b][db] = 1; ma[nm] = b; mv[nm++] = db;
        }
        if (ok) alle_rek(x + 1);
        for (k = 0; k < nm; k++) AD[ma[k]][mv[k]] = 0;
    }
}

static struct timespec t0, t1;
int main(int argc, char **argv) {
    if (argc < 4) { fprintf(stderr, "Aufruf: csuche suche|brute|alle|zusammen p n [POLY] [threads] [ohneskal]\n"); return 1; }
    p = atoi(argv[2]); n = atoi(argv[3]); PW[0] = 1; for (int i = 1; i <= n; i++) PW[i] = PW[i - 1] * p; q = PW[n];
    koerper();
    clock_gettime(CLOCK_MONOTONIC, &t0);
    if (!strcmp(argv[1], "suche") || !strcmp(argv[1], "zusammen")) {
        kopf(argv[4]);
        int threads = argc > 5 ? atoi(argv[5]) : 1;
        int ger = 1; for (int x = 0; x < q; x++) if (F[NEG[x]] != F[x]) ger = 0;
        int fr = 1; for (int x = 0; x < q; x++) if (F[frob(x)] != frob(F[x])) fr = 0;
        /* Vertreter fuer m_0: minimal in seiner Bahn unter m -> +-m^(p^j) (soweit die Symmetrie gilt) */
        int nv = 0; int *vert = malloc(sizeof(int) * q);
        for (int m = 0; m < q; m++) {
            int minimal = 1, y = m;
            for (int j = 0; j < n; j++) {
                if (fr && y < m) minimal = 0;
                if (fr && ger && NEG[y] < m) minimal = 0;
                if (!fr && ger && NEG[m] < m) minimal = 0;
                y = frob(y);
            }
            if (minimal) vert[nv++] = m;
        }
        ORBMIN = malloc(sizeof(int) * q);
        for (int m = 0; m < q; m++) { int y = m, mn = m; for (int j = 0; j < n; j++) { if (fr && y < mn) mn = y; if (ger && NEG[y] < mn) mn = NEG[y]; y = frob(y); } ORBMIN[m] = mn; }
        /* Skalierung: nur fuer ein Monom, geprueft an allen lambda, x */
        { int c, k = 0; long e = 0; const char *t = argv[4]; for (const char *s2 = t; *s2; s2++) if (*s2 == ',') k++;
          SKAL = (k == 0 && sscanf(t, "%d:%ld", &c, &e) == 2) && fr && (argc <= 6 || strcmp(argv[6], "ohneskal"));
          if (SKAL) { EXPO = (int)(e % (q - 1));
            LE = malloc(sizeof(int) * q); LE[0] = 0; for (int l = 1; l < q; l++) LE[l] = pwr(pwr(l, q - 2), EXPO);
            for (int l = 1; l < q && SKAL; l++) for (int x = 0; x < q; x++) if (F[MUL[l * q + x]] != MUL[pwr(l, EXPO) * q + F[x]]) { SKAL = 0; break; } } }
        printf("  Skalierungssymmetrie benutzt: %d\n", SKAL);
        naufg = nv * (n > 1 ? q : 1); aufg = malloc(sizeof(int) * 2 * naufg);
        for (int a = 0; a < nv; a++) for (int b = 0; b < (n > 1 ? q : 1); b++) { aufg[2 * (a * (n > 1 ? q : 1) + b)] = vert[a]; aufg[2 * (a * (n > 1 ? q : 1) + b) + 1] = b; }
        if (!strcmp(argv[1], "zusammen")) {   /* Funde der Teillaeufe von stdin ("FUND m_0 ... m_{n-1}") */
            char w[16]; int m[16];
            while (scanf("%15s", w) == 1) {
                if (strcmp(w, "FUND")) continue;
                for (int i = 0; i < n; i++) if (scanf("%d", &m[i]) != 1) return 1;
                fund(m);
            }
        } else {
            const char *te = getenv("TEIL");
            if (te && sscanf(te, "%d/%d", &TEIL_I, &TEIL_K) != 2) { fprintf(stderr, "TEIL?\n"); return 1; }
            pthread_t th[64]; if (threads > 64) threads = 64;
            for (int t = 0; t < threads; t++) pthread_create(&th[t], NULL, arbeiter, NULL);
            for (int t = 0; t < threads; t++) pthread_join(th[t], NULL);
            if (te) {   /* Teillauf: nur Funde ausgeben, sortiert */
                qsort(los, nlos, sizeof(int *), cmp_tupel);
                printf("  Teil %d/%d: Funde %d\n", TEIL_I, TEIL_K, nlos);
                for (int i = 0; i < nlos; i++) { printf("FUND"); for (int j = 0; j < n; j++) printf(" %d", los[i][j]); printf("\n"); }
                fprintf(stderr, "  [Knoten %ld]\n", knoten_ges);
                clock_gettime(CLOCK_MONOTONIC, &t1);
                fprintf(stderr, "  [Laufzeit %.1f s]\n", (t1.tv_sec - t0.tv_sec) + 1e-9 * (t1.tv_nsec - t0.tv_nsec));
                return 0;
            }
        }
        printf("  Vertreter fuer M(1): %d von %d\n", nv, q);
        auswertung(fr, ger, 0);
        fprintf(stderr, "  [Knoten %ld]\n", knoten_ges);
    } else if (!strcmp(argv[1], "brute")) {
        kopf(argv[4]);
        int *m = calloc(n, sizeof(int)), *M = malloc(sizeof(int) * q);
        long tot = 1; for (int i = 0; i < n; i++) tot *= q;
        for (long c = 0; c < tot; c++) {
            long r = c; for (int i = 0; i < n; i++) { m[i] = r % q; r /= q; }
            lin(m, M);
            if (zwei_zu_eins(M)) fund(m);
        }
        auswertung(0, 0, 0);
    } else if (!strcmp(argv[1], "alle")) {
        if (q > 9) { fprintf(stderr, "nur q <= 9\n"); return 1; }
        alle_rek(1);
        printf("GF(%d^%d): planare f mit f(0) = 0: %ld, davon DO + affin %ld; 2-zu-1: %ld (davon DO + affin %ld), punktsymmetrisch %ld, nicht punktsymmetrisch %ld\n",
               p, n, A_anz, A_do, A_zz, A_dozz, A_sym, A_zz - A_sym);
    }
    clock_gettime(CLOCK_MONOTONIC, &t1);
    fprintf(stderr, "  [Laufzeit %.1f s]\n", (t1.tv_sec - t0.tv_sec) + 1e-9 * (t1.tv_nsec - t0.tv_nsec));
    return 0;
}
