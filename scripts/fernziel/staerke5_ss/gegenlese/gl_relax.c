/* Gegenlese STAERKE5-SS, Aufgabe 2 (a),(b): PG(2,q), V=(oo), Zusatzgeraden l_oo und x=z (z in Zs).
   Zaehlt alle Boegen der Form (Funktionen auf den sichtbaren x, keine drei Punkte kollinear)
   durch das Punktpaar (X[0],0),(X[1],0). Aufruf: gl_relax q j [graph]
   j=2: Zs={0}; j=3: Zs={0,1}; j=4: Zs={0,1,1+1}. Eigenbau, unabhaengig von relax.c. */
#include "gl_gf.h"

static int nX, X[GFMAX], nZ, Zs[4];
static int fv[GFMAX], asg[GFMAX];
static unsigned char *bows; /* nb * nX Werte, in der Reihenfolge von X */
static int nb = 0, cap = 0;
static long long nodes = 0;

static void store(void)
{
    int i;
    if (nb == cap) { cap = cap ? 2 * cap : 256; bows = realloc(bows, (size_t)cap * nX); }
    for (i = 0; i < nX; i++) bows[(size_t)nb * nX + i] = (unsigned char)fv[X[i]];
    nb++;
}

static void place(int x, int y, const unsigned *forb, unsigned *nf)
{
    int i, k;
    memcpy(nf, forb, sizeof(unsigned) * GFMAX);
    for (i = 0; i < nX; i++) {
        int xi = X[i];
        if (!asg[xi]) continue;
        {
            int s = MUL[SUB[y][fv[xi]]][INV[SUB[x][xi]]];
            for (k = 0; k < nX; k++) {
                int xk = X[k];
                if (asg[xk] || xk == x) continue;
                nf[xk] |= 1u << ADD[fv[xi]][MUL[s][SUB[xk][xi]]];
            }
        }
    }
}

static void dfs(int depth, const unsigned *forb)
{
    int i, best = -1, bc = 99, y;
    unsigned full = (Q == 32) ? 0xffffffffu : ((1u << Q) - 1u);
    nodes++;
    if (depth == nX) { store(); return; }
    for (i = 0; i < nX; i++) {
        int x = X[i], c;
        if (asg[x]) continue;
        c = __builtin_popcount(~forb[x] & full);
        if (c < bc) { bc = c; best = x; }
    }
    if (bc == 0) return;
    for (y = 0; y < Q; y++) {
        unsigned nf[GFMAX];
        if (forb[best] >> y & 1u) continue;
        place(best, y, forb, nf);
        fv[best] = y; asg[best] = 1;
        dfs(depth + 1, nf);
        asg[best] = 0;
    }
}

/* unabhaengige Bogenpruefung: keine drei Punkte kollinear (alle Tripel) */
static int is_arc(const unsigned char *w)
{
    int i, j, k;
    for (i = 0; i < nX; i++) for (j = i + 1; j < nX; j++) for (k = j + 1; k < nX; k++) {
        int l = MUL[SUB[w[j]][w[i]]][SUB[X[k]][X[i]]], r = MUL[SUB[w[k]][w[i]]][SUB[X[j]][X[i]]];
        if (l == r) return 0;
    }
    return 1;
}

/* Kegelschnitttyp: 0 = keiner; 1 = y=cx^2+mx+t (Tangente l_oo in V); 2+i = y=c/(x-Zs[i])+mx+t (Tangente x=Zs[i]) */
static int conic_type(const unsigned char *w, int *ntypes)
{
    int c, ty, i, res = 0;
    *ntypes = 0;
    for (ty = 1; ty <= 1 + nZ; ty++) for (c = 1; c < Q; c++) {
        int h[GFMAX], s, ok = 1;
        for (i = 0; i < nX; i++) {
            int x = X[i], g = (ty == 1) ? MUL[x][x] : INV[SUB[x][Zs[ty - 2]]];
            h[i] = SUB[w[i]][MUL[c][g]];
        }
        s = MUL[SUB[h[1]][h[0]]][INV[SUB[X[1]][X[0]]]];
        for (i = 2; i < nX && ok; i++) if (h[i] != ADD[h[0]][MUL[s][SUB[X[i]][X[0]]]]) ok = 0;
        if (ok) { res = ty; (*ntypes)++; }
    }
    return res;
}

/* Zahl der Punkte auf Zusatzgeraden, die K u {V} zu einem groesseren Bogen erweitern */
static int ext_points(const unsigned char *w)
{
    int cnt = 0, zi, v, m, i;
    for (zi = 0; zi < nZ; zi++) for (v = 0; v < Q; v++) {
        unsigned seen = 0; int ok = 1;
        for (i = 0; i < nX && ok; i++) {
            int s = MUL[SUB[w[i]][v]][INV[SUB[X[i]][Zs[zi]]]];
            if (seen >> s & 1u) ok = 0;
            seen |= 1u << s;
        }
        cnt += ok;
    }
    for (m = 0; m < Q; m++) {
        unsigned seen = 0; int ok = 1;
        for (i = 0; i < nX && ok; i++) {
            int d = SUB[w[i]][MUL[m][X[i]]];
            if (seen >> d & 1u) ok = 0;
            seen |= 1u << d;
        }
        cnt += ok;
    }
    return cnt;
}

static int cmpw(const void *a, const void *b) { return memcmp(a, b, (size_t)nX); }

/* groesste Clique, einfache Verzweigung */
static int NV; static unsigned char *adj; static int bestcl;
static void clique(int *cand, int nc, int size)
{
    int i, j;
    if (size > bestcl) bestcl = size;
    for (i = 0; i < nc; i++) {
        int v = cand[i], nn = 0, *nxt;
        if (size + (nc - i) <= bestcl) return;
        nxt = malloc(sizeof(int) * (size_t)(nc + 1));
        for (j = i + 1; j < nc; j++) if (adj[v * NV + cand[j]]) nxt[nn++] = cand[j];
        clique(nxt, nn, size + 1);
        free(nxt);
    }
}

int main(int argc, char **argv)
{
    int q, j, graph, i, k, x, two;
    unsigned forb0[GFMAX], f1[GFMAX], f2[GFMAX];
    int *typ, *ext, ncon = 0, ncomplete = 0, nother = 0, exthist[8] = {0,0,0,0,0,0,0,0}, bytype[8] = {0,0,0,0,0,0,0,0}, multi = 0, notarc = 0;
    if (argc < 3) { fprintf(stderr, "Aufruf: gl_relax q j [graph]\n"); return 1; }
    q = atoi(argv[1]); j = atoi(argv[2]); graph = argc > 3;
    gf_init(q);
    two = ADD[1][1];
    nZ = j - 1; Zs[0] = 0; Zs[1] = 1; Zs[2] = two;
    nX = 0;
    for (x = 0; x < q; x++) { int z = 0; for (i = 0; i < nZ; i++) if (Zs[i] == x) z = 1; if (!z) X[nX++] = x; }
    memset(forb0, 0, sizeof forb0); memset(asg, 0, sizeof asg);
    /* festes Punktpaar (X[0],0), (X[1],0) */
    place(X[0], 0, forb0, f1); fv[X[0]] = 0; asg[X[0]] = 1;
    place(X[1], 0, f1, f2); fv[X[1]] = 0; asg[X[1]] = 1;
    dfs(2, f2);
    typ = malloc(sizeof(int) * (size_t)(nb + 1)); ext = malloc(sizeof(int) * (size_t)(nb + 1));
    for (i = 0; i < nb; i++) {
        const unsigned char *w = bows + (size_t)i * nX; int nt, e;
        if (!is_arc(w)) notarc++;
        typ[i] = conic_type(w, &nt); if (nt > 1) multi++;
        e = ext_points(w); ext[i] = e; exthist[e > 7 ? 7 : e]++;
        if (typ[i]) { ncon++; bytype[typ[i]]++; } else if (e == 0) ncomplete++; else nother++;
    }
    printf("q=%d j=%d sichtbare Geraden %d, Punktpaar (%d,0),(%d,0): Boegen der Form %d, j(q-1)=%d, Knoten %lld\n", q, j, nX, X[0], X[1], nb, j * (q - 1), nodes);
    printf("  Tripelkontrolle: %d keine Boegen; in Kegelschnitt %d (Tangente l_oo: %d", notarc, ncon, bytype[1]);
    for (i = 0; i < nZ; i++) printf(", x=%d: %d", Zs[i], bytype[2 + i]);
    printf("; in mehr als einem: %d)\n", multi);
    printf("  nicht in Kegelschnitt: %d, davon um keinen Punkt der Zusatzgeraden erweiterbar (mit V vollstaendig): %d, erweiterbar: %d\n", nb - ncon, ncomplete, nother);
    printf("  Zahl der Erweiterungspunkte je Bogen (0,1,2,...,>=7):");
    for (i = 0; i < 8; i++) printf(" %d", exthist[i]);
    printf("\n");
    if (graph) {
        /* Bahnen unter (x,y)->(x,y+nx+s) */
        int qq = q * q, npos = nX * q, bad_sch = 0, a, b, dup = 0, edges = 0, *comp, ncomp = 0, *cand, allclique = 1, maxagree_all = 0;
        unsigned char *orb = malloc((size_t)nb * qq * nX), *all;
        int *cover = malloc(sizeof(int) * (size_t)npos * npos);
        int agreehist[GFMAX]; memset(agreehist, 0, sizeof agreehist);
        for (i = 0; i < nb; i++) {
            const unsigned char *w = bows + (size_t)i * nX; int n, s, bad = 0;
            for (n = 0; n < q; n++) for (s = 0; s < q; s++) {
                unsigned char *o = orb + ((size_t)i * qq + n * q + s) * nX;
                for (k = 0; k < nX; k++) o[k] = (unsigned char)ADD[w[k]][ADD[MUL[n][X[k]]][s]];
            }
            /* Schicht: jedes Paar sichtbarer Punkte auf verschiedenen Geraden genau einmal; jeder Bahnbogen ein Bogen */
            memset(cover, 0, sizeof(int) * (size_t)npos * npos);
            for (n = 0; n < qq; n++) {
                const unsigned char *o = orb + ((size_t)i * qq + n) * nX;
                if (!is_arc(o)) bad = 1;
                for (a = 0; a < nX; a++) for (b = a + 1; b < nX; b++) cover[(a * q + o[a]) * npos + b * q + o[b]]++;
            }
            for (a = 0; a < nX; a++) for (b = a + 1; b < nX; b++) for (k = 0; k < qq; k++)
                if (cover[(a * q + k / q) * npos + b * q + k % q] != 1) bad = 1;
            bad_sch += bad;
        }
        all = malloc((size_t)nb * qq * nX); memcpy(all, orb, (size_t)nb * qq * nX);
        qsort(all, (size_t)nb * qq, (size_t)nX, cmpw);
        for (i = 1; i < nb * qq; i++) if (!memcmp(all + (size_t)i * nX, all + (size_t)(i - 1) * nX, (size_t)nX)) dup++;
        printf("  Bahnen: %d mit je %d Boegen; keine Schicht: %d; doppelte Boegen ueber alle Bahnen (0 = paarweise bogenfremd): %d\n", nb, qq, bad_sch, dup);
        NV = nb; adj = calloc((size_t)nb * nb, 1);
        for (a = 0; a < nb; a++) for (b = a + 1; b < nb; b++) {
            int mx = 0, u, v;
            for (u = 0; u < qq; u++) {
                const unsigned char *o1 = orb + ((size_t)a * qq + u) * nX;
                for (v = 0; v < qq; v++) {
                    const unsigned char *o2 = orb + ((size_t)b * qq + v) * nX; int c = 0;
                    for (k = 0; k < nX; k++) c += (o1[k] == o2[k]);
                    if (c > mx) mx = c;
                }
            }
            agreehist[mx]++; if (mx > maxagree_all) maxagree_all = mx;
            if (mx <= 2) { adj[a * nb + b] = adj[b * nb + a] = 1; edges++; }
        }
        printf("  Paare von Bahnen %d, vertraeglich (groesste Uebereinstimmung <=2): %d; Verteilung der groessten Uebereinstimmung:", nb * (nb - 1) / 2, edges);
        for (i = 0; i <= maxagree_all; i++) if (agreehist[i]) printf(" %d:%d", i, agreehist[i]);
        printf("\n");
        comp = malloc(sizeof(int) * (size_t)nb); for (i = 0; i < nb; i++) comp[i] = -1;
        printf("  Komponenten (Groesse/Kanten/Clique?/Bahnen in Kegelschnitt/vollstaendig):");
        for (i = 0; i < nb; i++) if (comp[i] < 0) {
            int *st = malloc(sizeof(int) * (size_t)nb), sp = 0, sz = 0, ed = 0, nc = 0, nv = 0, u, v;
            comp[i] = ncomp; st[sp++] = i;
            while (sp) { u = st[--sp]; sz++; if (typ[u]) nc++; else if (ext[u] == 0) nv++;
                for (v = 0; v < nb; v++) if (adj[u * nb + v]) { ed++; if (comp[v] < 0) { comp[v] = ncomp; st[sp++] = v; } } }
            ed /= 2; if (ed != sz * (sz - 1) / 2) allclique = 0;
            printf(" [%d/%d/%s/%d/%d]", sz, ed, ed == sz * (sz - 1) / 2 ? "ja" : "nein", nc, nv);
            ncomp++; free(st);
        }
        printf("\n");
        cand = malloc(sizeof(int) * (size_t)nb); for (i = 0; i < nb; i++) cand[i] = i;
        bestcl = 0; clique(cand, nb, 0);
        printf("  Zusammenhangskomponenten: %d, alle Cliquen: %s, groesste Clique: %d\n", ncomp, allclique ? "ja" : "nein", bestcl);
    }
    return 0;
}
