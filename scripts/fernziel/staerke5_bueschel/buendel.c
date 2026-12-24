/* buendel.c -- Bueschel T(u,z) von Ovalen mit zwei festen Fahnen (STAERKE5-BUESCHEL).
 *
 * Aufruf:
 *   buendel <ebene> T <V> <b> <u> <z> [max]   ein Bueschel: alle Ovale O mit V,u in O, Tangente b in V,
 *                                             Tangente z in u (u nicht auf b, z durch u, nicht durch V)
 *   buendel <ebene> alleuz <V> <b>            alle Paare (u,z) der Fahne (V,b): Verteilung von |T(u,z)|,
 *                                             Minimum, Maximum, Summe (= q * Zahl der Parabeln)
 *   buendel <ebene> allefahnen                alle Fahnen: Signaturen (Parabeln, min |T|, max |T|)
 * <ebene>: Geradenliste ("n q", dann n Zeilen mit q+1 Punktnummern).
 *
 * Ein Oval aus T(u,z) ist O = {V,u} + je ein Punkt auf jeder Senkrechten (Gerade durch V ausser b)
 * ausser Vu, so dass keine Gerade drei Punkte von O traegt und z nur u.  Suche: Tiefensuche mit
 * Vorwaertspruefung (Bitmengen je Senkrechte) und kleinster Domaene zuerst.  Die erste Senkrechte s0
 * (kleinste Nummer ausser Vu) wird aussen durchlaufen: N(w) = Zahl der Ovale durch w in s0.
 * Ausgabe Modus T: |T|, Verteilung von N(w), groesste Zahl gemeinsamer Punkte zweier Ovale ausser V,u,
 * Zahl der Paare mit gemeinsamem drittem Punkt, Zahl der Paare mit gemeinsamer Tangente ausser b,z,
 * Knoten der Suche.  Jedes gefundene Oval wird an der ganzen Geradenliste nachgeprueft ("Fehler").
 * Nur Standardbibliothek.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

typedef unsigned __int128 msk;
static int n, q, k;
static int *L, *PL, *J;
static long fehler = 0;

static void lies(const char *pfad) {
    FILE *f = fopen(pfad, "r");
    if (!f) { perror(pfad); exit(1); }
    if (fscanf(f, "%d %d", &n, &q) != 2) exit(1);
    if (q > 127) { fprintf(stderr, "q zu gross\n"); exit(1); }
    k = q + 1;
    L = malloc(sizeof(int) * n * k);
    PL = malloc(sizeof(int) * n * k);
    J = malloc(sizeof(int) * (size_t)n * n);
    int *cnt = calloc(n, sizeof(int));
    for (int l = 0; l < n; l++)
        for (int j = 0; j < k; j++) {
            if (fscanf(f, "%d", &L[l * k + j]) != 1) exit(1);
            int p = L[l * k + j];
            if (p < 0 || p >= n || cnt[p] >= k) { fprintf(stderr, "Punkt zu oft\n"); exit(1); }
            PL[p * k + cnt[p]++] = l;
        }
    fclose(f);
    for (size_t i = 0; i < (size_t)n * n; i++) J[i] = -1;
    for (int l = 0; l < n; l++)
        for (int a = 0; a < k; a++)
            for (int b = 0; b < k; b++) if (a != b) {
                int x = L[l * k + a], y = L[l * k + b];
                if (J[(size_t)x * n + y] != -1) { fprintf(stderr, "Axiom verletzt\n"); exit(1); }
                J[(size_t)x * n + y] = l;
            }
    for (int x = 0; x < n; x++) for (int y = 0; y < n; y++)
        if (x != y && J[(size_t)x * n + y] < 0) { fprintf(stderr, "Axiom verletzt\n"); exit(1); }
    free(cnt);
}
static int auf(int p, int l) { for (int j = 0; j < k; j++) if (L[l * k + j] == p) return 1; return 0; }

/* Fahne */
static int V, B, U, Z;
static int nv;                 /* Zahl der Variablen = q-1 Senkrechten */
static int *var_of, *pos_of;   /* je Punkt: Senkrechte (Variable) und Position, -1 sonst */
static int *vpt;               /* vpt[v*q + pos] Punkt */
static int *cntL;              /* Belegung je Gerade */
static char *durchV;           /* Gerade durch V */
static int *wahl;              /* gewaehlter Punkt je Variable */
static msk *dom;               /* dom[tiefe*nv + v] */
static long long knoten;
static int *sol; static long nsol, capsol;
static long *Nw;               /* je Position der ersten Variablen */
static int *ptOn;              /* ptOn[l*nv + w]: Punkt der Geraden l (nicht durch V) auf Senkrechte w */
static int paarstufe = 1;      /* 1: Paarpruefung (jeder Kandidat braucht in jeder anderen Senkrechten einen Partner) */

static int pc(msk m) { return __builtin_popcountll((uint64_t)m) + __builtin_popcountll((uint64_t)(m >> 64)); }

static void pruefe(const int *pts) {
    /* pts: q+1 Punkte (V, u, Rest) */
    int ok = 1;
    for (int l = 0; l < n; l++) {
        int c = 0;
        for (int i = 0; i <= q; i++) c += auf(pts[i], l);
        if (c > 2) ok = 0;
        if (l == B && c != 1) ok = 0;
        if (l == Z && c != 1) ok = 0;
    }
    if (!ok) { fehler++; fprintf(stderr, "Fehler: kein Oval der Fahnen\n"); }
}

/* Paarpruefung: R in dom(v) bleibt nur, wenn es fuer jede andere offene Senkrechte w einen Punkt S in dom(w)
 * gibt, so dass die Gerade RS noch keinen gewaehlten Punkt (einschliesslich u) traegt.  Eine Runde. */
static int paarpruefung(msk *E) {
    int gew[130], ng = 0;
    gew[ng++] = U;
    for (int v = 0; v < nv; v++) if (wahl[v] >= 0) gew[ng++] = wahl[v];
    msk bad[130];
    for (int v = 0; v < nv; v++) if (wahl[v] < 0) {
        msk m = E[v];
        for (int p = 0; p < q; p++) if ((m >> p) & 1) {
            int R = vpt[v * q + p];
            for (int w = 0; w < nv; w++) bad[w] = 0;
            for (int i = 0; i < ng; i++) {
                int l = J[(size_t)R * n + gew[i]];
                if (durchV[l] || cntL[l] != 1) continue;
                const int *po = ptOn + (size_t)l * nv;
                for (int w = 0; w < nv; w++) if (po[w] >= 0) bad[w] |= ((msk)1) << pos_of[po[w]];
            }
            for (int w = 0; w < nv; w++) if (w != v && wahl[w] < 0 && (E[w] & ~bad[w]) == 0) { E[v] &= ~(((msk)1) << p); break; }
        }
        if (E[v] == 0) return 0;
    }
    return 1;
}

static void suche(int t) {
    knoten++;
    msk *D = dom + (size_t)t * nv;
    int best = -1, bc = 1000;
    for (int v = 0; v < nv; v++) if (wahl[v] < 0) {
        int c = pc(D[v]);
        if (c < bc) { bc = c; best = v; }
    }
    if (best < 0) {
        int pts[130]; pts[0] = V; pts[1] = U;
        for (int v = 0; v < nv; v++) pts[2 + v] = wahl[v];
        pruefe(pts);
        Nw[pos_of[wahl[0]]]++;
        if (nsol < capsol) memcpy(sol + nsol * (q + 1), pts, sizeof(int) * (q + 1));
        nsol++;
        return;
    }
    if (bc == 0) return;
    msk m = D[best];
    for (int p = 0; p < q; p++) if ((m >> p) & 1) {
        int P = vpt[best * q + p];
        msk *E = dom + (size_t)(t + 1) * nv;
        memcpy(E, D, sizeof(msk) * nv);
        wahl[best] = P;
        int ok = 1;
        for (int j = 0; j < k; j++) {
            int l = PL[P * k + j];
            if (durchV[l]) continue;
            cntL[l]++;
            if (cntL[l] == 2) {
                for (int i = 0; i < k; i++) {
                    int R = L[l * k + i];
                    if (var_of[R] >= 0) E[var_of[R]] &= ~(((msk)1) << pos_of[R]);
                }
            }
        }
        for (int v = 0; v < nv; v++) if (wahl[v] < 0 && E[v] == 0) { ok = 0; break; }
        if (ok && paarstufe) ok = paarpruefung(E);
        if (ok) suche(t + 1);
        for (int j = 0; j < k; j++) {
            int l = PL[P * k + j];
            if (durchV[l]) continue;
            cntL[l]--;
        }
        wahl[best] = -1;
    }
}

static int einrichten(void) {
    /* Variablen: Senkrechten ausser Vu, aufsteigend nach Geradennummer */
    int su = J[(size_t)V * n + U];
    nv = 0;
    for (int p = 0; p < n; p++) { var_of[p] = -1; pos_of[p] = -1; }
    for (int j = 0; j < k; j++) {
        int l = PL[V * k + j];
        if (l == B || l == su) continue;
        int pos = 0;
        for (int i = 0; i < k; i++) {
            int R = L[l * k + i];
            if (R == V) continue;
            var_of[R] = nv; pos_of[R] = pos; vpt[nv * q + pos] = R; pos++;
        }
        nv++;
    }
    /* sortiere Variablen nach Geradennummer: PL ist schon in Lesereihenfolge; fuer Determinismus genuegt das */
    if (nv != q - 1) return 0;
    for (int l = 0; l < n; l++) {
        for (int w = 0; w < nv; w++) ptOn[(size_t)l * nv + w] = -1;
        if (auf(V, l)) continue;
        for (int i = 0; i < k; i++) { int R = L[l * k + i]; if (var_of[R] >= 0) ptOn[(size_t)l * nv + var_of[R]] = R; }
    }
    for (int l = 0; l < n; l++) { cntL[l] = 0; durchV[l] = auf(V, l); }
    for (int v = 0; v < nv; v++) { wahl[v] = -1; dom[v] = (q == 128) ? ~(msk)0 : ((((msk)1) << q) - 1); }
    for (int j = 0; j < k; j++) { int l = PL[U * k + j]; if (!auf(V, l)) cntL[l] = 1; }
    cntL[Z] = 2;
    for (int i = 0; i < k; i++) { int R = L[Z * k + i]; if (var_of[R] >= 0) dom[var_of[R]] &= ~(((msk)1) << pos_of[R]); }
    return 1;
}

static long T_zaehlen(void) {
    nsol = 0; knoten = 0;
    for (int p = 0; p < q; p++) Nw[p] = 0;
    if (!einrichten()) { fehler++; return -1; }
    /* aeussere Schleife ueber Variable 0 */
    msk m0 = dom[0];
    for (int p = 0; p < q; p++) if ((m0 >> p) & 1) {
        einrichten();
        dom[0] = ((msk)1) << p;
        suche(0);
    }
    return nsol;
}

int main(int argc, char **argv) {
    if (argc < 3) { fprintf(stderr, "Aufruf siehe Kopf\n"); return 1; }
    lies(argv[1]);
    var_of = malloc(sizeof(int) * n); pos_of = malloc(sizeof(int) * n);
    vpt = malloc(sizeof(int) * q * q); cntL = malloc(sizeof(int) * n); durchV = malloc(n);
    ptOn = malloc(sizeof(int) * (size_t)n * q);
    if (getenv("PAAR")) paarstufe = atoi(getenv("PAAR"));
    wahl = malloc(sizeof(int) * q);
    dom = malloc(sizeof(msk) * (size_t)(q + 2) * q); Nw = malloc(sizeof(long) * q);
    if (!strcmp(argv[2], "T")) {
        V = atoi(argv[3]); B = atoi(argv[4]); U = atoi(argv[5]); Z = atoi(argv[6]);
        capsol = argc > 7 ? atol(argv[7]) : 20000;
        if (!auf(V, B) || auf(U, B) || !auf(U, Z) || auf(V, Z)) { fprintf(stderr, "Fahnen unzulaessig\n"); return 1; }
        sol = malloc(sizeof(int) * (q + 1) * capsol);
        long t = T_zaehlen();
        printf("q %d  V %d b %d u %d z %d  |T| %ld  Knoten %lld\n", q, V, B, U, Z, t, knoten);
        long hist[200] = {0}; long mx = 0;
        for (int p = 0; p < q; p++) { hist[Nw[p]]++; if (Nw[p] > mx) mx = Nw[p]; }
        printf("  N(w) ueber die %d Punkte von s0 (ohne V):", q);
        for (long i = 0; i <= mx; i++) if (hist[i]) printf(" %ld:%ld", i, hist[i]);
        printf("\n");
        long ns = nsol < capsol ? nsol : capsol;
        if (ns == nsol && ns > 1) {
            /* Paare: gemeinsame Punkte ausser V,u und gemeinsame Tangenten ausser b,z */
            int maxm = 0; long paar3 = 0, paarT = 0, maxct = 0;
            long mh[130] = {0};
            int *tang = malloc(sizeof(int) * ns * (q + 1));
            char *inO = calloc(n, 1);
            for (long a = 0; a < ns; a++) {
                int *O = sol + a * (q + 1);
                for (int i = 0; i <= q; i++) inO[O[i]] = 1;
                for (int i = 0; i <= q; i++) {
                    int P = O[i], tl = -1;
                    for (int j = 0; j < k; j++) {
                        int l = PL[P * k + j], c = 0;
                        for (int s = 0; s < k; s++) c += inO[L[l * k + s]];
                        if (c == 1) { if (tl >= 0) { fehler++; } tl = l; }
                    }
                    tang[a * (q + 1) + i] = tl;
                }
                for (int i = 0; i <= q; i++) inO[O[i]] = 0;
            }
            for (long a = 0; a < ns; a++) for (long c = a + 1; c < ns; c++) {
                int *O1 = sol + a * (q + 1), *O2 = sol + c * (q + 1);
                int m = 0, ct = 0;
                for (int i = 2; i <= q; i++) for (int j = 2; j <= q; j++) if (O1[i] == O2[j]) m++;
                for (int i = 0; i <= q; i++) {
                    int t1 = tang[a * (q + 1) + i]; if (t1 == B || t1 == Z) continue;
                    for (int j = 0; j <= q; j++) if (tang[c * (q + 1) + j] == t1) ct++;
                }
                mh[m]++;
                if (m > maxm) maxm = m;
                if (m > 0) paar3++;
                if (ct > 0) paarT++;
                if (ct > maxct) maxct = ct;
            }
            printf("  Paare: %ld; gemeinsame Punkte ausser V,u:", ns * (ns - 1) / 2);
            for (int i = 0; i <= maxm; i++) if (mh[i]) printf(" %d:%ld", i, mh[i]);
            printf("; mit drittem Punkt %ld; mit gemeinsamer Tangente ausser b,z %ld (hoechstens %ld)\n", paar3, paarT, maxct);
            free(tang); free(inO);
        }
    } else if (!strcmp(argv[2], "allefahnen")) {
        /* alle Fahnen (V,b): Signatur (Parabeln, min |T|, max |T|) ueber alle (u,z) */
        capsol = 0; sol = NULL;
        long sig[4096][4]; int nsig = 0;
        for (int v = 0; v < n; v++) for (int j = 0; j < k; j++) {
            V = v; B = PL[v * k + j];
            long mn = 1L << 60, mx = -1, sum = 0;
            for (int u = 0; u < n; u++) {
                if (auf(u, B)) continue;
                for (int i = 0; i < k; i++) {
                    int z = PL[u * k + i];
                    if (auf(V, z)) continue;
                    U = u; Z = z;
                    long t = T_zaehlen();
                    if (t < mn) mn = t;
                    if (t > mx) mx = t;
                    sum += t;
                }
            }
            int f = -1;
            for (int s = 0; s < nsig; s++) if (sig[s][0] == sum / q && sig[s][1] == mn && sig[s][2] == mx) f = s;
            if (f < 0) { f = nsig++; sig[f][0] = sum / q; sig[f][1] = mn; sig[f][2] = mx; sig[f][3] = 0; }
            sig[f][3]++;
        }
        printf("q %d  alle %d Fahnen; Signatur (Parabeln, min |T(u,z)|, max |T(u,z)|): Zahl der Fahnen\n", q, n * k);
        for (int s = 0; s < nsig; s++) printf("  (%ld, %ld, %ld): %ld\n", sig[s][0], sig[s][1], sig[s][2], sig[s][3]);
    } else if (!strcmp(argv[2], "alleuz")) {
        V = atoi(argv[3]); B = atoi(argv[4]);
        capsol = 0; sol = NULL;
        long hist[100000]; memset(hist, 0, sizeof(hist));
        long mn = 1L << 60, mx = -1, sum = 0, paare = 0; long long kn = 0;
        for (int u = 0; u < n; u++) {
            if (auf(u, B)) continue;
            for (int j = 0; j < k; j++) {
                int z = PL[u * k + j];
                if (auf(V, z)) continue;
                U = u; Z = z;
                long t = T_zaehlen(); kn += knoten;
                if (t < 0) continue;
                if (t < 100000) hist[t]++;
                if (t < mn) mn = t;
                if (t > mx) mx = t;
                sum += t; paare++;
            }
        }
        printf("q %d  V %d b %d  Paare (u,z) %ld  min %ld max %ld Summe %ld (Parabeln %ld)  Knoten %lld\n",
               q, V, B, paare, mn, mx, sum, sum / q, kn);
        printf("  Verteilung |T|:");
        for (long i = 0; i <= mx && i < 100000; i++) if (hist[i]) printf(" %ld:%ld", i, hist[i]);
        printf("\n");
    } else { fprintf(stderr, "Modus?\n"); return 1; }
    printf("  Fehler %ld\n", fehler);
    return 0;
}
