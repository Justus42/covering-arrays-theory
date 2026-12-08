/* KATALOG-BILLIG (08.12.2026): Kanonisierung und Merkmale lochfreier S in [q]^3, q <= 5.
 *
 * Gruppe G = S_3 (Achsen) x S_q^3 (Werte je Achse), |G| = 6 (q!)^3.
 * Kanonische Form: Fuer jede Achsenpermutation sigma und jede Wertpermutation (px, py) der
 * ersten beiden (permutierten) Achsen bilde je Wert z der dritten Achse die Maske ueber die
 * Zellen (x, y) (Bit px(x) q + py(y)); die beste z-Permutation sortiert diese q Masken absteigend.
 * Packe die sortierten Masken (erste in die hoechsten Bits) in eine 128-Bit-Zahl. Die kanonische
 * Form ist das Maximum ueber alle (sigma, px, py). Sie ist auf der Bahn konstant (Maximum ueber
 * die ganze Gruppe, da die z-Sortierung das Maximum ueber S_q in z ist) und liegt in der Bahn.
 * |Stab(S)| = Summe ueber die (sigma, px, py) mit Maximalwert von prod(Vielfachheit gleicher
 * z-Masken)!, Bahnlaenge = |G| / |Stab|.
 *
 * Modi:
 *   kanon_kat q classify  < dump    liest Zeilen "S k N D x,y,z ..." (enum_kat dump), gibt je
 *                                   Klasse eine Zeile "K ..." mit Merkmalen und kanonischem Vertreter.
 *   kanon_kat q selftest SEED NSETS  Gate 0: Invarianz unter Zufallsgruppenelementen,
 *                                   Negativkontrolle, Bahnlaenge gegen Bahnaufzaehlung (q = 4, klein).
 *   kanon_kat q feat < sets         Merkmale fuer Zeilen "S k N D pts" ohne Klassenbildung.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

typedef unsigned __int128 u128;
static int q, Q2, Q3, n;
static int perms[120][5], nperm, fact[8];
static const int axp[6][3] = {{0,1,2},{0,2,1},{1,0,2},{1,2,0},{2,0,1},{2,1,0}};

typedef struct { int np; int p[125][3]; } Set;

static u128 canon(const Set *S, long *stab) {
    u128 best = 0; long st = 0;
    for (int s = 0; s < 6; s++) {
        int a0 = axp[s][0], a1 = axp[s][1], a2 = axp[s][2];
        for (int i = 0; i < nperm; i++) for (int j = 0; j < nperm; j++) {
            uint32_t m[5] = {0, 0, 0, 0, 0};
            for (int t = 0; t < S->np; t++) {
                const int *P = S->p[t];
                m[P[a2]] |= 1u << (perms[i][P[a0]] * q + perms[j][P[a1]]);
            }
#ifndef BREAK_SORT   /* Negativkontrolle: ohne z-Sortierung ist die Form nicht bahninvariant */
            for (int u = 1; u < q; u++) { uint32_t v = m[u]; int w = u; while (w > 0 && m[w - 1] < v) { m[w] = m[w - 1]; w--; } m[w] = v; }
#endif
            u128 val = 0;
            for (int u = 0; u < q; u++) val = (val << Q2) | m[u];
            if (val > best) { best = val; st = 0; }
            if (val == best) {
                long f = 1; int run = 1;
                for (int u = 1; u <= q; u++) { if (u < q && m[u] == m[u - 1]) run++; else { f *= fact[run]; run = 1; } }
                st += f;
            }
        }
    }
    if (stab) *stab = st;
    return best;
}

static void decode(u128 c, Set *S) {
    S->np = 0;
    for (int u = q - 1; u >= 0; u--) {
        uint32_t m = (uint32_t)(c & ((((u128)1) << Q2) - 1)); c >>= Q2;
        for (int b = 0; b < Q2; b++) if (m >> b & 1) { S->p[S->np][0] = b / q; S->p[S->np][1] = b % q; S->p[S->np][2] = u; S->np++; }
    }
}

/* ---------- Merkmale ---------- */
typedef struct {
    int k; long Z, T, N, D;        /* rho = N/D (gekuerzt) */
    int holefree;
    int nsing, nzw, npin, nheavy;  /* Flaechen je Typ (alle 3q Ebenen) */
    int exs_zw, exs_pin, exs_heavy;/* Summe (m-1) je Typ; Anteil = exs/(3k) */
    int pinwall;                   /* Pins mit vollstaendiger Singleton-Wand */
    int muster, muster_reg;        /* Muster in einer Ebenenklasse */
    int lines[26];                 /* Histogramm der Geradenlaengen (belegte Geraden) */
    char prof[3][400];             /* Flaechenprofil je Klasse (Nicht-Singletons, (m,a,b), a >= b) */
    char profkey[1300];            /* Profil-Familie: Klassenprofile sortiert */
} Feat;

static long gcdl(long a, long b) { while (b) { long t = a % b; a = b; b = t; } return a < 0 ? -a : a; }
static int cmpstr(const void *a, const void *b) { return strcmp((const char *)a, (const char *)b); }

static void features(const Set *S, Feat *F) {
    static int in[5][5][5];
    memset(in, 0, sizeof in); memset(F, 0, sizeof *F);
    for (int t = 0; t < S->np; t++) in[S->p[t][0]][S->p[t][1]][S->p[t][2]] = 1;
    F->k = S->np - q; F->holefree = 1;
    /* Ebenen: Klasse c, Wert g; freie Achsen u < v */
    int pm[3][5], pa[3][5], pb[3][5]; int pinv[3][5][2]; /* Pin: (gepinnte Achse, Wert) oder -1 */
    for (int c = 0; c < 3; c++) {
        int u = c == 0 ? 1 : 0, v = c == 2 ? 1 : 2;
        for (int g = 0; g < q; g++) {
            int m = 0, am = 0, bm = 0;
            for (int x = 0; x < q; x++) for (int y = 0; y < q; y++) {
                int idx[3]; idx[c] = g; idx[u] = x; idx[v] = y;
                if (in[idx[0]][idx[1]][idx[2]]) { m++; am |= 1 << x; bm |= 1 << y; }
            }
            int a = __builtin_popcount(am), b = __builtin_popcount(bm);
            pm[c][g] = m; pa[c][g] = a; pb[c][g] = b; pinv[c][g][0] = -1;
            if (m == 0) { F->holefree = 0; continue; }
            F->Z += (long)q * (m - 1) - ((long)a * b - m);
            if (m == 1) F->nsing++;
            else if (m == 2 && a == 2 && b == 2) { F->nzw++; F->exs_zw += 1; }
            else if (m == 2) { F->npin++; F->exs_pin += 1;
                if (a == 1) { pinv[c][g][0] = u; pinv[c][g][1] = __builtin_ctz(am); }
                else { pinv[c][g][0] = v; pinv[c][g][1] = __builtin_ctz(bm); } }
            else { F->nheavy++; F->exs_heavy += m - 1; }
        }
    }
    /* T: Aussenpunkte mit allen drei Achsgeraden belegt */
    for (int x = 0; x < q; x++) for (int y = 0; y < q; y++) for (int z = 0; z < q; z++) {
        if (in[x][y][z]) continue;
        int l0 = 0, l1 = 0, l2 = 0;
        for (int t = 0; t < q; t++) { l0 |= in[t][y][z]; l1 |= in[x][t][z]; l2 |= in[x][y][t]; }
        if (l0 && l1 && l2) F->T++;
    }
    /* Geradenlaengen */
    for (int d = 0; d < 3; d++) for (int s = 0; s < q; s++) for (int r = 0; r < q; r++) {
        int len = 0;
        for (int t = 0; t < q; t++) { int idx[3]; idx[d] = t; idx[(d + 1) % 3] = s; idx[(d + 2) % 3] = r; len += in[idx[0]][idx[1]][idx[2]]; }
        if (len) F->lines[len]++;
    }
    /* Pins mit Wand, Muster */
    for (int c = 0; c < 3; c++) {
        int u = c == 0 ? 1 : 0, v = c == 2 ? 1 : 2;
        int hasZw = 0, hasPW = 0, hasReg = 0;
        for (int g = 0; g < q; g++) if (pinv[c][g][0] >= 0) {
            int ax = pinv[c][g][0], val = pinv[c][g][1], wall = 1;
            for (int b = 0; b < q; b++) if (b != val && pm[ax][b] != 1) wall = 0;
            if (!wall) continue;
            F->pinwall++; hasPW = 1;
            int other = ax == u ? v : u;   /* andere freie Achse der Klasse c */
            /* Zweierflaeche dieser Klasse mit regulaerer Zeile in Richtung other */
            for (int h = 0; h < q; h++) if (pm[c][h] == 2 && pa[c][h] == 2 && pb[c][h] == 2) {
                for (int x = 0; x < q; x++) for (int y = 0; y < q; y++) {
                    int idx[3]; idx[c] = h; idx[u] = x; idx[v] = y;
                    if (!in[idx[0]][idx[1]][idx[2]]) continue;
                    if (pm[other][idx[other]] == 1) hasReg = 1;
                }
            }
        }
        for (int g = 0; g < q; g++) if (pm[c][g] == 2 && pa[c][g] == 2 && pb[c][g] == 2) hasZw = 1;
        if (hasZw && hasPW) F->muster = 1;
        if (hasReg) F->muster_reg = 1;
        /* Profil der Klasse: Nicht-Singletons, (m,a,b) mit a >= b, absteigend */
        int tr[5][3], nt = 0;
        for (int g = 0; g < q; g++) if (pm[c][g] >= 2) {
            int a = pa[c][g], b = pb[c][g]; if (a < b) { int t = a; a = b; b = t; }
            tr[nt][0] = pm[c][g]; tr[nt][1] = a; tr[nt][2] = b; nt++;
        }
        for (int i = 1; i < nt; i++) for (int j = i; j > 0; j--) {
            if (tr[j][0] > tr[j-1][0] || (tr[j][0] == tr[j-1][0] && (tr[j][1] > tr[j-1][1] || (tr[j][1] == tr[j-1][1] && tr[j][2] > tr[j-1][2])))) {
                int t0 = tr[j][0], t1 = tr[j][1], t2 = tr[j][2];
                tr[j][0] = tr[j-1][0]; tr[j][1] = tr[j-1][1]; tr[j][2] = tr[j-1][2];
                tr[j-1][0] = t0; tr[j-1][1] = t1; tr[j-1][2] = t2;
            }
        }
        char *o = F->prof[c]; o[0] = '['; o[1] = 0;
        for (int i = 0; i < nt; i++) sprintf(o + strlen(o), "%s%d/%d/%d", i ? "," : "", tr[i][0], tr[i][1], tr[i][2]);
        strcat(o, "]");
    }
    char tmp[3][400]; memcpy(tmp, F->prof, sizeof tmp);
    qsort(tmp, 3, 400, cmpstr);
    sprintf(F->profkey, "%s%s%s", tmp[0], tmp[1], tmp[2]);
    long N = (long)n * F->Z + 3L * q * F->T, D = (long)n * q * F->k, g = gcdl(N, D);
    F->N = N / g; F->D = D / g;
}

static void print_feat(const Feat *F) {
    printf("k=%d rho=%ld/%ld Z=%ld T=%ld sing=%d zw=%d pin=%d heavy=%d exs=%d/%d/%d pinwand=%d muster=%d muster_reg=%d lines=",
           F->k, F->N, F->D, F->Z, F->T, F->nsing, F->nzw, F->npin, F->nheavy, F->exs_zw, F->exs_pin, F->exs_heavy,
           F->pinwall, F->muster, F->muster_reg);
    int first = 1;
    for (int l = 1; l <= q; l++) if (F->lines[l]) { printf("%s%d:%d", first ? "" : ";", l, F->lines[l]); first = 0; }
    printf(" profil=%s", F->profkey);
}

static void print_set(const Set *S) {
    for (int t = 0; t < S->np; t++) printf("%s%d%d%d", t ? "." : "", S->p[t][0], S->p[t][1], S->p[t][2]);
}

static int read_set(Set *S, int *k, long *N, long *D) {
    static char line[8192];
    while (fgets(line, sizeof line, stdin)) {
        if (line[0] != 'S' || line[1] != ' ') continue;
        char *s = line + 2; int off;
        if (sscanf(s, "%d %ld %ld%n", k, N, D, &off) != 3) continue;
        s += off; S->np = 0;
        int x, y, z;
        while (sscanf(s, " %d,%d,%d%n", &x, &y, &z, &off) == 3) { S->p[S->np][0] = x; S->p[S->np][1] = y; S->p[S->np][2] = z; S->np++; s += off; }
        return 1;
    }
    return 0;
}

/* ---------- Hash der Klassen ---------- */
typedef struct { u128 key; long cnt; long stab; long N, D; int used; } Ent;
static Ent *tab; static long tcap = 1L << 22, nclass = 0;
static Ent *lookup(u128 key) {
    uint64_t h = (uint64_t)(key ^ (key >> 64)) * 0x9E3779B97F4A7C15ULL;
    long i = (long)(h >> 40) & (tcap - 1);
    while (tab[i].used && tab[i].key != key) i = (i + 1) & (tcap - 1);
    return &tab[i];
}

/* ---------- Zufall ---------- */
static uint64_t rs = 88172645463325252ULL;
static uint64_t rnd(void) { rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return rs; }
static void rand_perm(int *p, int len) { for (int i = 0; i < len; i++) p[i] = i; for (int i = len - 1; i > 0; i--) { int j = rnd() % (i + 1), t = p[i]; p[i] = p[j]; p[j] = t; } }
static void rand_g(const Set *S, Set *R) {
    int ax[3], pv[3][5]; rand_perm(ax, 3); for (int d = 0; d < 3; d++) rand_perm(pv[d], q);
    R->np = S->np;
    for (int t = 0; t < S->np; t++) for (int d = 0; d < 3; d++) R->p[t][d] = pv[d][S->p[t][ax[d]]];
}
static void rand_set(Set *S) { /* zufaellige lochfreie Menge: Dichte zufaellig */
    for (;;) {
        int dens = 1 + rnd() % 30; S->np = 0;
        for (int c = 0; c < Q3; c++) if ((int)(rnd() % 100) < dens) { S->p[S->np][0] = c / Q2; S->p[S->np][1] = c / q % q; S->p[S->np][2] = c % q; S->np++; }
        Feat F; if (S->np > q) { features(S, &F); if (F.holefree) return; }
    }
}

int main(int argc, char **argv) {
    if (argc < 3) { fprintf(stderr, "usage: kanon_kat q classify|selftest|feat ...\n"); return 1; }
    q = atoi(argv[1]); Q2 = q * q; Q3 = Q2 * q; n = q + 2;
    if (q < 2 || q > 5) { fprintf(stderr, "q in 2..5\n"); return 1; }
    fact[0] = 1; for (int i = 1; i < 8; i++) fact[i] = fact[i - 1] * i;
    { int p[5]; for (int i = 0; i < q; i++) p[i] = i; nperm = 0;
      for (;;) { memcpy(perms[nperm++], p, sizeof p);
        int i = q - 2; while (i >= 0 && p[i] > p[i + 1]) i--; if (i < 0) break;
        int j = q - 1; while (p[j] < p[i]) j--; int t = p[i]; p[i] = p[j]; p[j] = t;
        for (int l = i + 1, r = q - 1; l < r; l++, r--) { t = p[l]; p[l] = p[r]; p[r] = t; } } }
    long G = 6L * fact[q] * fact[q] * fact[q];

    if (argv[2][0] == 'c') {
        tab = calloc(tcap, sizeof(Ent));
        Set S; int k; long N, D, nin = 0, bad = 0;
        u128 *keys = malloc(sizeof(u128) * 4000000);
        while (read_set(&S, &k, &N, &D)) {
            nin++;
            Feat F; features(&S, &F);
            long g = gcdl(N, D);
            if (!F.holefree || F.k != k || F.N != N / g || F.D != D / g) { bad++; if (bad < 5) fprintf(stderr, "MISMATCH input line %ld\n", nin); }
            long st; u128 c = canon(&S, &st);
            Ent *e = lookup(c);
            if (!e->used) { e->used = 1; e->key = c; e->stab = st; e->N = F.N; e->D = F.D; keys[nclass++] = c; }
            e->cnt++;
        }
        long total = 0;
        printf("# q=%d |G|=%ld Eingabemengen %ld Abweichungen(rho,k,lochfrei) %ld Klassen %ld\n", q, G, nin, bad, nclass);
        for (long i = 0; i < nclass; i++) {
            Ent *e = lookup(keys[i]); Set R; decode(e->key, &R);
            Feat F; features(&R, &F);
            long st2; u128 c2 = canon(&R, &st2);
            if (c2 != e->key || st2 != e->stab || F.N != e->N || F.D != e->D) printf("# FEHLER Vertreter %ld\n", i);
            total += G / e->stab;
            printf("K "); print_feat(&F);
            printf(" bahn=%ld treffer=%ld vertreter=", G / e->stab, e->cnt); print_set(&R); printf("\n");
        }
        printf("# Summe der Bahnlaengen (markierte Mengen) %ld\n", total);
        return 0;
    }
    if (argv[2][0] == 'f') {
        Set S; int k; long N, D;
        while (read_set(&S, &k, &N, &D)) { Feat F; features(&S, &F); printf("F "); print_feat(&F); printf(" stab=%ld\n", (canon(&S, &N), N)); }
        return 0;
    }
    if (argv[2][0] == 's') {
        rs ^= (uint64_t)atol(argv[3]) * 0x2545F4914F6CDD1DULL; if (!rs) rs = 1;
        int NS = atoi(argv[4]); long fail = 0, negpairs = 0, negfail = 0, orbitchk = 0, orbitfail = 0;
        Set S, R, P;
        Feat F1, F2; u128 c1prev = 0; Set Sprev; int have = 0;
        for (int it = 0; it < NS; it++) {
            rand_set(&S); long st; u128 c = canon(&S, &st);
            for (int r = 0; r < 3; r++) { rand_g(&S, &R); long st2; u128 c2 = canon(&R, &st2); if (c2 != c || st2 != st) fail++; }
            /* Negativkontrolle: Paar (S, vorige Menge) mit verschiedener Invariante (|S|, Profil, Geraden) */
            if (have) {
                features(&S, &F1); features(&Sprev, &F2);
                int diff = S.np != Sprev.np || strcmp(F1.profkey, F2.profkey) || memcmp(F1.lines, F2.lines, sizeof F1.lines) || F1.T != F2.T;
                if (diff) { negpairs++; if (c == c1prev) negfail++; }
            }
            /* Negativkontrolle 2: einen Punkt verschieben -> andere Bahn, wenn sich |Stab| oder Invariante aendert */
            Sprev = S; c1prev = c; have = 1;
            /* Bahnlaenge gegen direkte Aufzaehlung (nur q <= 3 voll, q = 4 fuer wenige Mengen) */
            if ((q <= 3 && it < 200) || (q == 4 && it < 3)) {
                /* zaehle verschiedene Bilder ueber die ganze Gruppe */
                long cap = 1L << 18; u128 *seen = calloc(cap, sizeof(u128)); long ns = 0; char *occ = calloc(cap, 1);
                for (int s = 0; s < 6; s++) for (int i = 0; i < nperm; i++) for (int j = 0; j < nperm; j++) for (int l = 0; l < nperm; l++) {
                    u128 v = 0; P.np = S.np;
                    for (int t = 0; t < S.np; t++) {
                        int x = perms[i][S.p[t][axp[s][0]]], y = perms[j][S.p[t][axp[s][1]]], z = perms[l][S.p[t][axp[s][2]]];
                        v |= ((u128)1) << (x * Q2 + y * q + z);
                    }
                    uint64_t h = (uint64_t)(v ^ (v >> 64)) * 0x9E3779B97F4A7C15ULL; long b = (long)(h >> 40) & (cap - 1);
                    while (occ[b] && seen[b] != v) b = (b + 1) & (cap - 1);
                    if (!occ[b]) { occ[b] = 1; seen[b] = v; ns++; }
                }
                orbitchk++; if (ns != G / st) orbitfail++;
                free(seen); free(occ);
            }
        }
        printf("selftest q=%d seed=%s mengen=%d: invarianz-fehler %ld (3 Zufallselemente je Menge); "
               "negativ-paare %ld, gleiche kanon. Form trotz verschiedener Invariante %ld; bahnlaenge geprueft %ld, fehler %ld\n",
               q, argv[3], NS, fail, negpairs, negfail, orbitchk, orbitfail);
        return (fail || negfail || orbitfail) ? 2 : 0;
    }
    return 1;
}
