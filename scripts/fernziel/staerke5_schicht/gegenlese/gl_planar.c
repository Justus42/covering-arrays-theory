/* Gegenlese STAERKE5-SCHICHT: Ebene einer planaren Funktion f(x) = x^n ueber F_{p^h}.
 * Punkte (x,y), (a), (oo); Geraden L(a,b): y = f(x-a)+b (Fernpunkt (a)), [x=c] (durch (oo)), Ferngerade.
 * Prueft: Koerper, Planaritaet, Ebenenaxiome (vollstaendig), Zentralkollineationen mit Zentrum V=(oo)
 * (direkt aus join/meet konstruiert, an allen Geraden geprueft), und ob S = { x -> -f(x-a)+b } eine Schicht
 * der Lage ((oo), {Ferngerade, [x=0]}) ist.
 * Aufruf: gl_planar p h n [alle]    ("alle": auch Homologien, d.h. alle Achsen; sonst nur Achsen durch V)
 * Eigenes Programm; benutzt keine Datei des Autors. Nur Standardbibliothek. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

static int p, h, q, N;
static int *add_, *mul_, *neg_;
#define ADD(a,b) add_[(a)*q+(b)]
#define MUL(a,b) mul_[(a)*q+(b)]
static int modpoly[16];

static int polymul(int a, int b) {
    int da[16], db[16], r[32], i, j, k;
    for (i = 0; i < h; i++) { da[i] = a % p; a /= p; db[i] = b % p; b /= p; }
    for (i = 0; i < 2 * h; i++) r[i] = 0;
    for (i = 0; i < h; i++) for (j = 0; j < h; j++) r[i + j] = (r[i + j] + da[i] * db[j]) % p;
    for (k = 2 * h - 2; k >= h; k--) {
        int c = r[k];
        if (c) { r[k] = 0; for (j = 0; j < h; j++) r[k - h + j] = ((r[k - h + j] - c * modpoly[j]) % p + p) % p; }
    }
    int v = 0;
    for (i = h - 1; i >= 0; i--) v = v * p + r[i];
    return v;
}

static int build_field(void) {
    int a, b, i, cand, total = 1;
    for (i = 0; i < h; i++) total *= p;
    for (a = 0; a < q; a++) for (b = 0; b < q; b++) {
        int x = a, y = b, v = 0, m = 1;
        for (i = 0; i < h; i++) { v += ((x % p + y % p) % p) * m; m *= p; x /= p; y /= p; }
        ADD(a, b) = v;
    }
    for (a = 0; a < q; a++) for (b = 0; b < q; b++) if (ADD(a, b) == 0) neg_[a] = b;
    for (cand = 1; cand < total; cand++) {          /* normiertes Polynom, niedrige Koeffizienten = Ziffern von cand */
        int c = cand, ok = 1;
        for (i = 0; i < h; i++) { modpoly[i] = c % p; c /= p; }
        if (h == 1) { modpoly[0] = 0; }             /* F_p: t = 0 */
        for (a = 0; a < q; a++) for (b = 0; b < q; b++) MUL(a, b) = polymul(a, b);
        for (a = 1; a < q && ok; a++) for (b = 1; b < q; b++) if (MUL(a, b) == 0) { ok = 0; break; }
        if (ok) return 1;                            /* nullteilerfreier endlicher kommutativer Ring = Koerper */
        if (h == 1) break;
    }
    return 0;
}

static int pw(int x, int n) { int r = 1; while (n) { if (n & 1) r = MUL(r, x); x = MUL(x, x); n >>= 1; } return r; }

static uint16_t *lpt;      /* lpt[l*(q+1)+i] */
static uint16_t *thr;      /* thr[pt*(q+1)+i] */
static uint16_t *join_, *meet_;
#define JOIN(a,b) join_[(size_t)(a)*N+(b)]
#define MEET(a,b) meet_[(size_t)(a)*N+(b)]
static uint8_t *onl;       /* onl[l*N+pt] */
#define ON(l,pt) onl[(size_t)(l)*N+(pt)]

static int *perm, *stamp, curstamp;
static int cV, cEll, cX, cX2, cY0, cY02, cG;
static int bild(int Y) {
    if (stamp[Y] == curstamp) return perm[Y];
    int r;
    if (Y == cV || ON(cEll, Y)) r = Y;
    else if (!ON(cG, Y)) r = MEET(JOIN(MEET(JOIN(cX, Y), cEll), cX2), JOIN(cV, Y));
    else r = MEET(JOIN(MEET(JOIN(cY0, Y), cEll), cY02), cG);
    stamp[Y] = curstamp; perm[Y] = r;
    return r;
}

int main(int argc, char **argv) {
    if (argc < 4) { fprintf(stderr, "Aufruf: gl_planar p h n [alle]\n"); return 2; }
    p = atoi(argv[1]); h = atoi(argv[2]); int n = atoi(argv[3]);
    int alle = argc > 4;
    int i, j, a, b, x, y, fehler = 0;
    q = 1; for (i = 0; i < h; i++) q *= p;
    N = q * q + q + 1;
    add_ = malloc(sizeof(int) * q * q); mul_ = malloc(sizeof(int) * q * q); neg_ = malloc(sizeof(int) * q);
    if (!build_field()) { printf("FEHLER kein Koerper\n"); return 1; }
    /* Koerperpruefung: Assoziativitaet und Distributivitaet vollstaendig */
    { int ok = 1; for (a = 0; a < q; a++) for (b = 0; b < q; b++) for (x = 0; x < q; x++) {
        if (MUL(MUL(a, b), x) != MUL(a, MUL(b, x))) ok = 0;
        if (MUL(a, ADD(b, x)) != ADD(MUL(a, b), MUL(a, x))) ok = 0; }
      printf("%s F_%d: Koerperaxiome vollstaendig (Polynomziffern %d", ok ? "ok  " : "FEHLER", q, modpoly[0]);
      for (i = 1; i < h; i++) printf(",%d", modpoly[i]); printf(",1)\n"); if (!ok) fehler++; }
    int *f = malloc(sizeof(int) * q);
    for (x = 0; x < q; x++) f[x] = pw(x, n);
    { int ok = 1, even = 1; char *seen = malloc(q);
      for (a = 1; a < q; a++) { memset(seen, 0, q);
        for (x = 0; x < q; x++) { int v = ADD(f[ADD(x, a)], neg_[f[x]]); if (seen[v]) ok = 0; seen[v] = 1; } }
      for (x = 0; x < q; x++) if (f[neg_[x]] != f[x]) even = 0;
      printf("%s f(x) = x^%d ist planar ueber F_%d; gerade Funktion: %s\n", ok ? "ok  " : "FEHLER", n, q, even ? "ja" : "nein"); if (!ok) fehler++;
      /* DO-Test: ist f(x+y)-f(x)-f(y) additiv in x ? */
      int dobad = 0;
      for (x = 0; x < q && !dobad; x++) for (y = 0; y < q && !dobad; y++) for (a = 0; a < q; a++) {
          int l = ADD(ADD(f[ADD(ADD(x, y), a)], neg_[f[ADD(x, y)]]), neg_[f[a]]);
          int r1 = ADD(ADD(f[ADD(x, a)], neg_[f[x]]), neg_[f[a]]);
          int r2 = ADD(ADD(f[ADD(y, a)], neg_[f[y]]), neg_[f[a]]);
          if (l != ADD(r1, r2)) { dobad = 1; break; } }
      printf("     f(x+y)-f(x)-f(y) biadditiv (Dembowski-Ostrom, Halbkoerperfall): %s\n", dobad ? "nein" : "ja"); }

    /* Ebene */
    int q1 = q + 1, V = q * q + q, LOO = q * q + q;
    lpt = malloc(sizeof(uint16_t) * (size_t)N * q1);
    for (a = 0; a < q; a++) for (b = 0; b < q; b++) {
        uint16_t *l = lpt + (size_t)(a * q + b) * q1;
        for (x = 0; x < q; x++) l[x] = x * q + ADD(f[ADD(x, neg_[a])], b);
        l[q] = q * q + a; }
    for (a = 0; a < q; a++) { uint16_t *l = lpt + (size_t)(q * q + a) * q1; for (y = 0; y < q; y++) l[y] = a * q + y; l[q] = V; }
    { uint16_t *l = lpt + (size_t)LOO * q1; for (a = 0; a < q; a++) l[a] = q * q + a; l[q] = V; }
    onl = calloc((size_t)N * N, 1);
    int *cnt = calloc(N, sizeof(int));
    thr = malloc(sizeof(uint16_t) * (size_t)N * q1);
    int okax = 1;
    for (i = 0; i < N; i++) for (j = 0; j < q1; j++) { int pt = lpt[(size_t)i * q1 + j]; if (ON(i, pt)) okax = 0; ON(i, pt) = 1;
        if (cnt[pt] < q1) thr[(size_t)pt * q1 + cnt[pt]] = i; cnt[pt]++; }
    for (i = 0; i < N; i++) if (cnt[i] != q1) okax = 0;
    join_ = malloc(sizeof(uint16_t) * (size_t)N * N); meet_ = malloc(sizeof(uint16_t) * (size_t)N * N);
    memset(join_, 0xFF, sizeof(uint16_t) * (size_t)N * N); memset(meet_, 0xFF, sizeof(uint16_t) * (size_t)N * N);
    for (i = 0; i < N; i++) { uint16_t *l = lpt + (size_t)i * q1;
        for (a = 0; a < q1; a++) for (b = 0; b < q1; b++) if (a != b) { if (JOIN(l[a], l[b]) != 0xFFFF) okax = 0; JOIN(l[a], l[b]) = i; } }
    for (i = 0; i < N; i++) { uint16_t *t = thr + (size_t)i * q1;
        for (a = 0; a < q1; a++) for (b = 0; b < q1; b++) if (a != b) { if (MEET(t[a], t[b]) != 0xFFFF) okax = 0; MEET(t[a], t[b]) = i; } }
    for (i = 0; i < N; i++) for (j = 0; j < N; j++) if (i != j && (JOIN(i, j) == 0xFFFF || MEET(i, j) == 0xFFFF)) okax = 0;
    printf("%s Ebenenaxiome vollstaendig: %d Punkte, %d Geraden, je %d; je zwei Punkte genau eine Gerade, je zwei Geraden genau ein Punkt\n",
           okax ? "ok  " : "FEHLER", N, N, q1); if (!okax) fehler++;

    /* Zentralkollineationen mit Zentrum V = (oo) */
    perm = malloc(sizeof(int) * N); stamp = calloc(N, sizeof(int)); curstamp = 0;
    char *used = malloc(N);
    long nel = 0, nhom = 0, nel_fern = 0, kandidaten = 0;
    cV = V;
    for (int ell = 0; ell < N; ell++) {
        int durchV = ON(ell, V);
        if (!durchV && !alle) continue;
        cEll = ell;
        for (cX = 0; cX < N; cX++) if (cX != V && !ON(ell, cX)) break;
        cG = JOIN(V, cX);
        for (cY0 = 0; cY0 < N; cY0++) if (cY0 != V && !ON(ell, cY0) && !ON(cG, cY0)) break;
        for (i = 0; i < q1; i++) {
            cX2 = lpt[(size_t)cG * q1 + i];
            if (cX2 == V || cX2 == cX || ON(ell, cX2)) continue;
            kandidaten++;
            curstamp++;
            cY02 = MEET(JOIN(MEET(JOIN(cX, cY0), ell), cX2), JOIN(V, cY0));
            int ok = 1;
            for (int l = 0; l < N && ok; l++) {
                uint16_t *lp = lpt + (size_t)l * q1;
                int p0 = bild(lp[0]), p1 = bild(lp[1]);
                if (p0 == p1) { ok = 0; break; }
                int l2 = JOIN(p0, p1);
                for (j = 2; j < q1; j++) if (!ON(l2, bild(lp[j]))) { ok = 0; break; }
            }
            if (ok) { memset(used, 0, N); for (j = 0; j < N; j++) { int r = bild(j); if (used[r]) ok = 0; used[r] = 1; } }
            if (ok) { if (durchV) { nel++; if (ell == LOO) nel_fern++; } else nhom++; }
        }
    }
    printf("     Zentrum V=(oo): %ld Kandidaten geprueft (%s); Elationen != 1: %ld (davon Achse Ferngerade: %ld)",
           kandidaten, alle ? "alle Achsen" : "nur Achsen durch V", nel, nel_fern);
    if (alle) printf("; Homologien != 1: %ld", nhom);
    printf("\n     |E_V| = %ld%s; q = %d, q^2 = %d; V Translationspunkt: %s\n", nel + 1, alle ? "" : "", q, q * q, (nel + 1 == (long)q * q) ? "JA" : "NEIN");
    if (alle) printf("     |G_V| = %ld\n", nel + nhom + 1);

    /* S = { x -> -f(x-a)+b }, Lage ((oo), {Ferngerade, [x=0]}): sichtbare Geraden [x=c], c != 0 */
    int nw = q * q;
    uint8_t *S = malloc((size_t)nw * q), *Zw = malloc((size_t)nw * q);   /* Werte je x (x=0 wird ignoriert) */
    for (a = 0; a < q; a++) for (b = 0; b < q; b++) for (x = 0; x < q; x++) {
        S[(size_t)(a * q + b) * q + x] = ADD(neg_[f[ADD(x, neg_[a])]], b);
        Zw[(size_t)(a * q + b) * q + x] = lpt[(size_t)(a * q + b) * q1 + x] % q;      /* aus der Geradenliste */
        if (lpt[(size_t)(a * q + b) * q1 + x] / q != x) { printf("FEHLER Geradenliste\n"); fehler++; } }
    long hist[4] = {0, 0, 0, 0}; int mxS = 0, mxSall = 0;
    for (i = 0; i < nw; i++) { const uint8_t *s = S + (size_t)i * q;
        for (j = 0; j < nw; j++) { const uint8_t *z = Zw + (size_t)j * q; int c = 0;
            for (x = 1; x < q; x++) c += (s[x] == z[x]);
            hist[c > 3 ? 3 : c]++;
            if (c + (s[0] == z[0]) > mxSall) mxSall = c + (s[0] == z[0]); } }
    int okarc = (hist[3] == 0);
    printf("%s jedes der %d Woerter -f(x-a)+b (x != 0) trifft jede der %d Geraden ausserhalb von V in hoechstens 2 Punkten: Verteilung 0/1/2/>=3 = %ld/%ld/%ld/%ld (mit x=0: max %d)\n",
           okarc ? "ok  " : "NEIN", nw, nw, hist[0], hist[1], hist[2], hist[3], mxSall);
    long dup = 0, ident = 0;
    for (i = 0; i < nw; i++) { const uint8_t *s = S + (size_t)i * q;
        for (j = i + 1; j < nw; j++) { const uint8_t *t = S + (size_t)j * q; int c = 0;
            for (x = 1; x < q; x++) c += (s[x] == t[x]);
            if (c > mxS) mxS = c; if (c == q - 1) ident++; } }
    /* Paarueberdeckung */
    size_t nv = (size_t)q * q;       /* Punkte x*q+y, x != 0 */
    uint8_t *cov = calloc(nv * nv / 8 + 1, 1);
    long npairs = 0;
    for (i = 0; i < nw; i++) { const uint8_t *s = S + (size_t)i * q;
        for (x = 1; x < q; x++) for (y = x + 1; y < q; y++) {
            size_t k = (size_t)(x * q + s[x]) * nv + (y * q + s[y]);
            if (cov[k >> 3] & (1 << (k & 7))) dup++; else { cov[k >> 3] |= (1 << (k & 7)); npairs++; } } }
    long soll = (long)q * q * (q - 1) * (q - 2) / 2;
    int oksch = okarc && mxS <= 1 && dup == 0 && npairs == soll && ident == 0;
    printf("%s S ist eine Schicht der Lage ((oo),{Ferngerade,[x=0]}): %d Boegen der Form, paarweise max %d gemeinsame sichtbare Punkte, %ld Paare ueberdeckt (soll %ld), doppelt %ld\n",
           oksch ? "JA  " : "NEIN", nw, mxS, npairs, soll, dup);
    if (oksch && nel + 1 != (long)q * q)
        printf("ABWEICHUNG Vermutung (T) und (T+) (Bericht Teil 1 Punkt 4, §5, §6): Ebene der planaren Funktion x^%d ueber F_%d traegt in der Lage ((oo),{Ferngerade,[x=0]}) eine Schicht, aber |E_V| = %ld < q^2: V ist kein Translationspunkt\n", n, q, nel + 1);
    printf("ERGEBNIS p=%d h=%d n=%d: E_V=%ld Translationspunkt=%s Schicht=%s Fehler=%d\n", p, h, n, nel + 1,
           (nel + 1 == (long)q * q) ? "ja" : "nein", oksch ? "ja" : "nein", fehler);
    return fehler ? 1 : 0;
}
