/* Prüfweg B (unabhängig von nauty): direkte Auszählung über alle Zweierschnitte eines MDS-Codes.
 *
 * Eingabe (stdin): Kopf "q n k N", danach N Zeilen mit je n Symbolen 0..q-1 (OA(q^k; k, n, q) mit Index 1).
 * Für jede (k-2)-Menge S von Spalten und jeden Wert v in [q]^(k-2) ist der Schnitt {w : w_S = v} ein Netz mit
 * m = n-k+2 Klassen (q^2 Punkte). Für jedes Spaltentripel (a,b,c) daraus: Lateinisches Quadrat L[w_a][w_b] = w_c.
 *  - Gruppentest: Hauptloop am Punkt O (erstes Wort des Schnitts): f(r) = L[r][O_b], g(s) = L[O_a][s],
 *    u*v = L[f^-1(u)][g^-1(v)]. L ist genau dann isotop zu einer Gruppe, wenn diese Loop assoziativ ist
 *    (Albert: jede Hauptloop eines gruppenisotopen Quadrats ist eine dazu isomorphe Gruppe).
 *  - Gruppentyp über Kommutativität und Elementordnungen: q prim: Z_q; q = 8: Z8, Z4xZ2, Z2^3, D4 (5 Involutionen),
 *    Q8 (1 Involution); q = 9: Z9, Z3^2.
 *  - Sonst: Zahl der Interkalate (2x2-Unterquadrate) als Invariante.
 * Für jedes Spaltenquadrupel (a,b,c,d): desarguessch (isomorph zu einem 4-Teilnetz von AG(2,q)) genau dann, wenn
 *    (i) (a,b,c) isotop zu (F_q,+) (elementar abelsch der Ordnung q) ist,
 *   (ii) in den Koordinaten X = f(w_a), Y = g(w_b) (Klasse c: X*Y = const) jede Gerade der Klasse d die Form
 *        Y = phi(X)*t hat, mit einem Endomorphismus phi von G, und
 *  (iii) der von phi erzeugte Teilring F_p[phi] von End(G) ein Körper ist (Minimalpolynom irreduzibel).
 *   Begründung: PGL(2,q) ist scharf 3-transitiv auf den Richtungen; nach Normierung (Klassen a, b, c auf
 *   Richtungen inf, 0, -1 und O auf den Ursprung) ist eine Einbettung bis auf Aut(G) (gleichzeitig auf X, Y)
 *   eindeutig, und phi ist genau dann zu einer Multiplikation mit m in F_q konjugiert, wenn F_p[phi] ein Körper ist.
 *   Zusätzlich: Zahl der zu (F_q,+) isotopen 3-Teilnetze je 4-Netz (Verteilung 0..4), Zahl der gruppenisotopen
 *   3-Teilnetze je 4-Netz (Verteilung 0..4) und Zahl der Translations-4-Netze (Bedingungen (i), (ii) ohne (iii)).
 * Ausgabe: eine Zeile mit allen Zählern (siehe printf am Ende).
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int q, n, k, N;
static unsigned char *W;            /* N x n */
enum { T_NONE = 0, T_ZP, T_Z8, T_Z4Z2, T_Z2_3, T_D4, T_Q8, T_Z9, T_Z3_2, NT };
static const char *TN[NT] = {"keine", "Zp", "Z8", "Z4xZ2", "Z2^3", "D4", "Q8", "Z9", "Z3^2"};

static int isprime(int x) { for (int d = 2; d * d <= x; d++) if (x % d == 0) return 0; return x > 1; }

/* Quadrat aus den Wörtern idx[0..q*q-1], Spalten a,b,c. Liefert Typ; op (q x q) = Gruppenoperation auf Symbolen von c,
 * fi, gi = Koordinatenabbildungen Zeile->X, Spalte->Y (Werte in Symbolen von c). ninter: Interkalate. */
static int square_type(const int *idx, int a, int b, int c, int *op, int *fx, int *gy, long *ninter) {
    int L[16][16], r0 = W[idx[0] * n + a], c0 = W[idx[0] * n + b];
    int fin[16], gin[16];
    for (int i = 0; i < q * q; i++) { const unsigned char *w = W + idx[i] * n; L[w[a]][w[b]] = w[c]; }
    for (int r = 0; r < q; r++) { fx[r] = L[r][c0]; fin[fx[r]] = r; }
    for (int s = 0; s < q; s++) { gy[s] = L[r0][s]; gin[gy[s]] = s; }
    for (int u = 0; u < q; u++) for (int v = 0; v < q; v++) op[u * q + v] = L[fin[u]][gin[v]];
    int assoc = 1;
    for (int x = 0; x < q && assoc; x++) for (int y = 0; y < q && assoc; y++) {
        int xy = op[x * q + y];
        for (int z = 0; z < q; z++) if (op[xy * q + z] != op[x * q + op[y * q + z]]) { assoc = 0; break; }
    }
    if (!assoc) {
        long ni = 0;
        for (int r1 = 0; r1 < q; r1++) for (int r2 = r1 + 1; r2 < q; r2++)
            for (int c1 = 0; c1 < q; c1++) for (int c2 = c1 + 1; c2 < q; c2++)
                if (L[r1][c1] == L[r2][c2] && L[r1][c2] == L[r2][c1]) ni++;
        *ninter = ni;
        return T_NONE;
    }
    int e = L[r0][c0];
    int comm = 1, maxo = 1, inv = 0;
    for (int x = 0; x < q; x++) for (int y = 0; y < q; y++) if (op[x * q + y] != op[y * q + x]) comm = 0;
    for (int x = 0; x < q; x++) {
        int o = 1, y = x; while (y != e) { y = op[y * q + x]; o++; }
        if (o > maxo) maxo = o;
        if (o == 2) inv++;
    }
    if (isprime(q)) return T_ZP;
    if (q == 8) {
        if (!comm) return inv == 5 ? T_D4 : (inv == 1 ? T_Q8 : -1);
        return maxo == 8 ? T_Z8 : (maxo == 4 ? T_Z4Z2 : T_Z2_3);
    }
    if (q == 9) return maxo == 9 ? T_Z9 : T_Z3_2;
    return -1;
}
static int elem_abelian(int t) { return t == T_ZP || t == T_Z2_3 || t == T_Z3_2; }

/* (iii): Teilring F_p[phi] in End(G) ist Körper. Abbildungen als Tabellen der Länge q. */
static int ring_is_field(const int *phi, const int *op, int e) {
    static int R[64][16]; int nr = 0;
    int zero[16], id[16];
    for (int x = 0; x < q; x++) { zero[x] = e; id[x] = x; }
    memcpy(R[nr++], zero, sizeof zero); memcpy(R[nr++], id, sizeof id);
    int changed = 1;
    while (changed) {
        changed = 0;
        for (int i = 0; i < nr; i++) {
            int cand[2][16];
            for (int x = 0; x < q; x++) cand[0][x] = phi[R[i][x]];              /* phi o r */
            for (int j = 0; j < nr; j++) {
                for (int x = 0; x < q; x++) cand[1][x] = op[R[i][x] * q + R[j][x]];   /* r + s */
                for (int t = 0; t < 2; t++) {
                    int found = 0;
                    for (int l = 0; l < nr; l++) if (!memcmp(R[l], cand[t], sizeof(int) * q)) { found = 1; break; }
                    if (!found) { if (nr >= 64) return 0; memcpy(R[nr++], cand[t], sizeof(int) * q); changed = 1; }
                }
            }
        }
    }
    for (int i = 1; i < nr; i++) {                       /* alle Elemente außer 0 bijektiv? */
        if (!memcmp(R[i], zero, sizeof(int) * q)) continue;
        int seen[16] = {0};
        for (int x = 0; x < q; x++) { if (seen[R[i][x]]) return 0; seen[R[i][x]] = 1; }
    }
    return 1;
}

static int last_transl;   /* 1, wenn (i)+(ii) gelten (Translationsnetz), unabhängig von (iii) */
static int desarg4(const int *idx, int a, int b, int c, int d) {
    last_transl = 0;
    int op[256], fx[16], gy[16]; long ni;
    int t = square_type(idx, a, b, c, op, fx, gy, &ni);
    if (!elem_abelian(t)) return 0;
    const unsigned char *O = W + idx[0] * n;
    int e = op[0 * q + 0]; /* Einselement bestimmen */
    for (int x = 0; x < q; x++) { int ok = 1; for (int y = 0; y < q; y++) if (op[x * q + y] != y) { ok = 0; break; } if (ok) { e = x; break; } }
    int phi[16]; for (int x = 0; x < q; x++) phi[x] = -1;
    /* Gerade der Klasse d durch O: Y = phi(X) */
    for (int i = 0; i < q * q; i++) {
        const unsigned char *w = W + idx[i] * n;
        if (w[d] != O[d]) continue;
        int X = fx[w[a]], Y = gy[w[b]];
        if (phi[X] != -1) return 0;
        phi[X] = Y;
    }
    for (int x = 0; x < q; x++) if (phi[x] < 0) return 0;
    for (int x = 0; x < q; x++) for (int y = 0; y < q; y++) if (phi[op[x * q + y]] != op[phi[x] * q + phi[y]]) return 0;
    /* jede Gerade: Y = phi(X) * t, t konstant je Symbol von d. Inverse in G: */
    int inv[16]; for (int x = 0; x < q; x++) for (int y = 0; y < q; y++) if (op[x * q + y] == e) inv[x] = y;
    int tt[16]; for (int s = 0; s < q; s++) tt[s] = -1;
    for (int i = 0; i < q * q; i++) {
        const unsigned char *w = W + idx[i] * n;
        int X = fx[w[a]], Y = gy[w[b]];
        int tv = op[inv[phi[X]] * q + Y];              /* t = phi(X)^-1 * Y */
        if (tt[w[d]] == -1) tt[w[d]] = tv; else if (tt[w[d]] != tv) return 0;
    }
    last_transl = 1;
    return ring_is_field(phi, op, e);
}

int main(void) {
    if (scanf("%d %d %d %d", &q, &n, &k, &N) != 4) return 1;
    W = malloc((size_t)N * n);
    for (long i = 0; i < (long)N * n; i++) { int x; if (scanf("%d", &x) != 1) return 1; W[i] = x; }
    int s = k - 2, m = n - s;
    long cnt[NT] = {0}, nsq = 0, inter_sum = 0, n4 = 0, nd4 = 0, ea_dist[5] = {0}, nslices = 0;
    long ea_dist_des[5] = {0}, grp_dist[5] = {0}, ntr = 0;
    int S[16], rest[16];
    int *bucket = malloc(sizeof(int) * N), *start = calloc(1, sizeof(int) * (N / (q * q) + 2));
    for (int i = 0; i < s; i++) S[i] = i;
    for (;;) {
        /* Rest-Spalten */
        int r = 0, j = 0;
        for (int c = 0; c < n; c++) { if (j < s && S[j] == c) { j++; continue; } rest[r++] = c; }
        /* Wörter nach Projektion auf S gruppieren (Zählsortierung) */
        int nb = N / (q * q);   /* = q^s */
        int *key = malloc(sizeof(int) * N), *cntb = calloc(nb + 1, sizeof(int));
        for (int i = 0; i < N; i++) { int x = 0; for (int t = 0; t < s; t++) x = x * q + W[i * n + S[t]]; key[i] = x; cntb[x + 1]++; }
        for (int b = 0; b < nb; b++) { if (cntb[b + 1] != q * q) { fprintf(stderr, "kein OA mit Index 1\n"); return 2; } cntb[b + 1] += cntb[b]; }
        for (int b = 0; b <= nb; b++) start[b] = cntb[b];
        for (int i = 0; i < N; i++) bucket[cntb[key[i]]++] = i;
        free(key); free(cntb);
        for (int b = 0; b < nb; b++) {
            const int *idx = bucket + start[b];
            nslices++;
            int op[256], fx[16], gy[16];
            static int typ[16][16][16];
            for (int x = 0; x < m; x++) for (int y = x + 1; y < m; y++) for (int z = y + 1; z < m; z++) {
                long ni = 0;
                int t = square_type(idx, rest[x], rest[y], rest[z], op, fx, gy, &ni);
                if (t < 0) { fprintf(stderr, "unbekannter Gruppentyp\n"); return 3; }
                typ[x][y][z] = t; cnt[t]++; nsq++; inter_sum += ni;
            }
            for (int x = 0; x < m; x++) for (int y = x + 1; y < m; y++) for (int z = y + 1; z < m; z++) for (int u = z + 1; u < m; u++) {
                int ea = elem_abelian(typ[x][y][z]) + elem_abelian(typ[x][y][u]) + elem_abelian(typ[x][z][u]) + elem_abelian(typ[y][z][u]);
                int gr = (typ[x][y][z] != T_NONE) + (typ[x][y][u] != T_NONE) + (typ[x][z][u] != T_NONE) + (typ[y][z][u] != T_NONE);
                int D = desarg4(idx, rest[x], rest[y], rest[z], rest[u]);
                n4++; nd4 += D; ea_dist[ea]++; if (D) ea_dist_des[ea]++; grp_dist[gr]++; ntr += last_transl;
            }
        }
        /* nächste s-Menge */
        int i = s - 1;
        while (i >= 0 && S[i] == n - s + i) i--;
        if (i < 0) break;
        S[i]++; for (int t = i + 1; t < s; t++) S[t] = S[t - 1] + 1;
        if (s == 0) break;
    }
    printf("schnitte %ld quadrate %ld", nslices, nsq);
    for (int t = 0; t < NT; t++) if (cnt[t]) printf(" %s %ld", TN[t], cnt[t]);
    printf(" interkalate_nichtgruppe %ld vier %ld desarg %ld ea_vert %ld,%ld,%ld,%ld,%ld desarg_nach_ea %ld,%ld,%ld,%ld,%ld grp_vert %ld,%ld,%ld,%ld,%ld transl %ld\n",
           inter_sum, n4, nd4, ea_dist[0], ea_dist[1], ea_dist[2], ea_dist[3], ea_dist[4],
           ea_dist_des[0], ea_dist_des[1], ea_dist_des[2], ea_dist_des[3], ea_dist_des[4],
           grp_dist[0], grp_dist[1], grp_dist[2], grp_dist[3], grp_dist[4], ntr);
    return 0;
}
