/* pencil.c -- Bueschel-Reinheit fuer 3-dimensionale MDS-Codes mit desarguesscher Ableitung.
 *
 * Aufruf: ./pencil q m [knotenlimit]      (q Primzahl, m = |P| = Zahl der Spalten des Netzes)
 *
 * Modell (R4_MDS_PRIM_FABLE.md, Abschnitt 2.3): Punkte (x, y) mit x in P, P Teilmenge von F_q.
 * Die Woerter der Ableitung N sind die Geraden y = mx + k. Jedes andere Codewort ist der Graph
 * einer Funktion k: P -> F_q, der mit dem Fernpunkt V der Senkrechten einen Bogen bildet.
 * Das Bueschel durch (x1, 0), (x2, 0) besteht aus der Geraden y = 0 und q-1 Boegen, deren
 * Graphen die Punkte (x, y), x in P ohne {x1, x2}, y != 0, disjunkt ueberdecken.
 * Rein heisst ein Bueschel der Form { lambda * k : lambda != 0 }.
 *
 * Das Programm zaehlt je Klasse (Komplement von P in PG(1,q) zusammen mit dem Paar {x1, x2},
 * bis auf PGL(2,q)) alle Boegen durch die beiden Punkte und alle exakten Ueberdeckungen (DLX).
 * Reinheit gilt genau dann, wenn Ueberdeckungen = Boegen / (q-1).
 * Nur Standardbibliothek. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int q, m, r;
static int inv[64];
static int P[64], Z[64];
static long long node_limit = 2000000000LL, nodes;
static int aborted;

/* ---------- PGL(2,q) auf PG(1,q) = {0..q-1, q = unendlich} ---------- */
static int moeb(int a, int b, int c, int d, int x) {
    int num, den;
    if (x == q) { num = a; den = c; }
    else { num = (a * x + b) % q; den = (c * x + d) % q; }
    if (den == 0) return q;
    return num * inv[den] % q;
}

typedef struct { unsigned zc, pr; } key_t2;
static key_t2 *seen; static int nseen, capseen;

static key_t2 canon(unsigned zc, unsigned pr) {
    key_t2 best = { 0xffffffffu, 0xffffffffu };
    for (int a = 0; a < q; a++) for (int b = 0; b < q; b++)
    for (int c = 0; c < 2; c++) for (int d = 0; d < q; d++) {
        /* Vertreter bis auf Skalar: (c, d) = (1, d) oder (0, 1) */
        if (c == 0 && d != 1) continue;
        if ((a * d - b * c) % q == 0) continue;
        unsigned z2 = 0, p2 = 0;
        for (int x = 0; x <= q; x++) {
            if (zc >> x & 1) z2 |= 1u << moeb(a, b, c, d, x);
            if (pr >> x & 1) p2 |= 1u << moeb(a, b, c, d, x);
        }
        if (z2 < best.zc || (z2 == best.zc && p2 < best.pr)) { best.zc = z2; best.pr = p2; }
    }
    return best;
}
static int is_new(key_t2 k) {
    for (int i = 0; i < nseen; i++) if (seen[i].zc == k.zc && seen[i].pr == k.pr) return 0;
    if (nseen == capseen) { capseen = capseen ? 2 * capseen : 1024; seen = realloc(seen, capseen * sizeof *seen); }
    seen[nseen++] = k; return 1;
}

/* ---------- Boegen ---------- */
static int *arcs; static long narcs, caparcs;   /* je Bogen m Werte */
static int cur[64];
static int ord[64];                             /* Reihenfolge der Spalten: x1, x2, Rest */

static void arc_dfs(int j) {
    if (j == m) {
        if (narcs == caparcs) { caparcs = caparcs ? 2 * caparcs : 4096; arcs = realloc(arcs, caparcs * m * sizeof(int)); }
        memcpy(arcs + narcs * m, cur, m * sizeof(int)); narcs++; return;
    }
    int xc = ord[j];
    for (int y = 1; y < q; y++) {
        int ok = 1;
        for (int a = 0; a < j && ok; a++) for (int b = a + 1; b < j; b++) {
            int xa = ord[a], xb = ord[b], ya = cur[a], yb = cur[b];
            /* kollinear: (yb-ya)(xc-xa) == (y-ya)(xb-xa) */
            int l = ((yb - ya + q) % q) * ((xc - xa + q) % q) % q;
            int rr = ((y - ya + q) % q) * ((xb - xa + q) % q) % q;
            if (l == rr) { ok = 0; break; }
        }
        if (ok) { cur[j] = y; arc_dfs(j + 1); }
    }
}

/* ---------- DLX ---------- */
static int *L, *R, *U, *D, *Cc, *S;
static long long nsol;

static void cover(int c) {
    L[R[c]] = L[c]; R[L[c]] = R[c];
    for (int i = D[c]; i != c; i = D[i]) for (int j = R[i]; j != i; j = R[j]) { U[D[j]] = U[j]; D[U[j]] = D[j]; S[Cc[j]]--; }
}
static void uncover(int c) {
    for (int i = U[c]; i != c; i = U[i]) for (int j = L[i]; j != i; j = L[j]) { S[Cc[j]]++; U[D[j]] = j; D[U[j]] = j; }
    L[R[c]] = c; R[L[c]] = c;
}
static void search(void) {
    if (aborted) return;
    if (++nodes > node_limit) { aborted = 1; return; }
    if (R[0] == 0) { nsol++; return; }
    int c = R[0], best = S[c];
    for (int j = R[c]; j != 0; j = R[j]) if (S[j] < best) { best = S[j]; c = j; }
    if (best == 0) return;
    cover(c);
    for (int i = D[c]; i != c; i = D[i]) {
        for (int j = R[i]; j != i; j = R[j]) cover(Cc[j]);
        search();
        for (int j = L[i]; j != i; j = L[j]) uncover(Cc[j]);
    }
    uncover(c);
}

static long long count_tilings(void) {
    int ncol = (m - 2) * (q - 1);
    long nn = 1 + ncol + narcs * (long)(m - 2);
    L = realloc(L, nn * sizeof(int)); R = realloc(R, nn * sizeof(int)); U = realloc(U, nn * sizeof(int));
    D = realloc(D, nn * sizeof(int)); Cc = realloc(Cc, nn * sizeof(int)); S = realloc(S, (ncol + 1) * sizeof(int));
    for (int c = 0; c <= ncol; c++) { L[c] = c ? c - 1 : ncol; R[c] = c == ncol ? 0 : c + 1; U[c] = D[c] = c; Cc[c] = c; S[c] = 0; }
    int p = ncol + 1;
    for (long a = 0; a < narcs; a++) {
        int first = p;
        for (int j = 2; j < m; j++) {
            int c = 1 + (j - 2) * (q - 1) + (arcs[a * m + j] - 1);
            Cc[p] = c; U[p] = U[c]; D[p] = c; D[U[c]] = p; U[c] = p; S[c]++;
            L[p] = (j == 2) ? p : p - 1; R[p] = first;
            if (j > 2) { R[p - 1] = p; } L[first] = p;
            p++;
        }
    }
    nsol = 0; nodes = 0; aborted = 0;
    search();
    return nsol;
}

int main(int argc, char **argv) {
    if (argc < 3) { fprintf(stderr, "Aufruf: %s q m [knotenlimit]\n", argv[0]); return 2; }
    q = atoi(argv[1]); m = atoi(argv[2]); if (argc > 3) node_limit = atoll(argv[3]);
    r = q + 1 - m;                                  /* Zahl der Geraden durch V ohne Graphpunkt */
    if (q > 31 || m < 5 || m > q) { fprintf(stderr, "Parameter ausserhalb des Bereichs\n"); return 2; }
    for (int a = 1; a < q; a++) for (int b = 1; b < q; b++) if (a * b % q == 1) inv[a] = b;
    printf("q = %d, |P| = %d, Codelaenge n = %d, freie Geraden durch V: r = %d\n", q, m, m + 1, r);
    int classes = 0, pure_classes = 0, undecided = 0;
    /* alle (r-1)-Teilmengen Z von F_q; Komplement in PG(1,q) ist Z zusammen mit unendlich */
    for (unsigned zm = 0; zm < (1u << q); zm++) {
        if (__builtin_popcount(zm) != r - 1) continue;
        int np = 0, nz = 0;
        for (int x = 0; x < q; x++) { if (zm >> x & 1) Z[nz++] = x; else P[np++] = x; }
        unsigned zc = zm | (1u << q);
        for (int i = 0; i < m; i++) for (int j = i + 1; j < m; j++) {
            key_t2 k = canon(zc, (1u << P[i]) | (1u << P[j]));
            if (!is_new(k)) continue;
            classes++;
            ord[0] = P[i]; ord[1] = P[j];
            int t = 2; for (int s = 0; s < m; s++) if (s != i && s != j) ord[t++] = P[s];
            cur[0] = cur[1] = 0; narcs = 0; arc_dfs(2);
            long long pure = narcs / (q - 1);
            long long til = count_tilings();
            printf("  Klasse %d: Z = {", classes);
            for (int s = 0; s < nz; s++) printf("%s%d", s ? "," : "", Z[s]);
            printf("}, Paar (%d,%d): Boegen %ld, reine Bueschel %lld, Ueberdeckungen %lld%s, Knoten %lld -> %s\n",
                   P[i], P[j], narcs, pure, til, aborted ? "+ (abgebrochen)" : "", nodes,
                   aborted ? (til > pure ? "UNREIN" : "offen") : (til == pure ? "rein" : "UNREIN"));
            if (aborted && til <= pure) undecided++;
            else if (til == pure) pure_classes++;
        }
    }
    printf("Summe q = %d, |P| = %d: %d Klassen, davon rein %d, unrein %d, offen %d\n",
           q, m, classes, pure_classes, classes - pure_classes - undecided, undecided);
    return 0;
}
