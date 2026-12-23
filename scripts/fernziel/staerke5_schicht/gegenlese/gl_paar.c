/* Gegenlese STAERKE5-SCHICHT, Befund 27: alle Boegen der Form durch EIN Punktpaar in tw27
 * (Geraden y = x*m + b, x*m = xm + x^3 m^9 ueber F_27 = F_3[t]/(t^3-t-1)), Zentrum V = (oo).
 * Aufruf: gl_paar 0      Lage {Ferngerade, [x=0]}   (Bericht: genau 2 Boegen je Paar, +-x^4 + x*m + b)
 *         gl_paar 1      Lage {[x=0], [x=1]}        (Bericht: kein Bogen)
 * Nach Satz E (c) (V Translationspunkt) ist N_Form = 729 * (Zahl durch ein Paar).
 * Eigenes Programm (Rueckverfolgung mit Erlaubnismasken, kleinster Bereich zuerst); benutzt keine Datei des Autors. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#define Q 27
#define NP (Q*Q+Q+1)
static int add_[Q][Q], mul_[Q][Q], neg_[Q];
static int pmul(int a, int b) {           /* t^3 = t + 1 */
    int da[3], db[3], r[5] = {0,0,0,0,0}, i, j;
    for (i = 0; i < 3; i++) { da[i] = a % 3; a /= 3; db[i] = b % 3; b /= 3; }
    for (i = 0; i < 3; i++) for (j = 0; j < 3; j++) r[i+j] = (r[i+j] + da[i]*db[j]) % 3;
    for (i = 4; i >= 3; i--) { int c = r[i]; r[i] = 0; r[i-2] = (r[i-2] + c) % 3; r[i-3] = (r[i-3] + c) % 3; }
    return r[0] + 3*r[1] + 9*r[2];
}
static int pw(int x, int n) { int r = 1; while (n--) r = mul_[r][x]; return r; }
static uint16_t lpt[NP][Q+1];
static uint16_t jn[NP][NP];
static uint8_t on[NP][NP];
/* Lage */
static int nvis, visline[Q+1];            /* sichtbare Geraden */
static int vpt[Q+1][Q];                    /* vpt[i][k]: k-ter sichtbarer Punkt auf sichtbarer Gerade i */
static int posof[NP];                      /* Punkt -> k */
static int lineof[NP];                     /* Punkt -> i (sichtbare Gerade) oder -1 */
static uint8_t lpos[NP][Q+1];              /* lpos[l][i]: Position k des Punkts von Gerade l auf sichtbarer Gerade i */
static long long knoten, gefunden;
static int chosen[Q+1], nch;
static int sol[8][Q+1], nsol;

static void rec(uint32_t *allowed, uint32_t unassigned) {
    knoten++;
    if (!unassigned) {
        if (nsol < 8) { for (int i = 0; i < nvis; i++) sol[nsol][i] = -1; for (int i = 0; i < nch; i++) sol[nsol][lineof[chosen[i]]] = chosen[i]; nsol++; }
        gefunden++; return;
    }
    int best = -1, bc = 99;
    for (int i = 0; i < nvis; i++) if (unassigned >> i & 1) { int c = __builtin_popcount(allowed[i]); if (c < bc) { bc = c; best = i; } }
    if (bc == 0) return;
    uint32_t cand = allowed[best], un2 = unassigned & ~(1u << best);
    uint32_t na[Q+1];
    while (cand) {
        int k = __builtin_ctz(cand); cand &= cand - 1;
        int P = vpt[best][k], ok = 1;
        memcpy(na, allowed, sizeof(uint32_t) * nvis);
        for (int c = 0; c < nch && ok; c++) {
            const uint8_t *lp = lpos[jn[P][chosen[c]]];
            for (int i = 0; i < nvis; i++) if (un2 >> i & 1) { na[i] &= ~(1u << lp[i]); if (!na[i]) { ok = 0; break; } }
        }
        if (!ok) continue;
        chosen[nch++] = P;
        rec(na, un2);
        nch--;
    }
}

int main(int argc, char **argv) {
    int modus = argc > 1 ? atoi(argv[1]) : 0;
    int a, b, x, y, i, j, m;
    for (a = 0; a < Q; a++) for (b = 0; b < Q; b++) {
        int s = 0, mm = 1, u = a, v = b;
        for (i = 0; i < 3; i++) { s += ((u % 3 + v % 3) % 3) * mm; mm *= 3; u /= 3; v /= 3; }
        add_[a][b] = s; mul_[a][b] = pmul(a, b); }
    for (a = 0; a < Q; a++) for (b = 0; b < Q; b++) if (add_[a][b] == 0) neg_[a] = b;
    int V = Q*Q+Q, LOO = Q*Q+Q;
    for (m = 0; m < Q; m++) for (b = 0; b < Q; b++) {
        for (x = 0; x < Q; x++) { int st = add_[mul_[x][m]][mul_[pw(x,3)][pw(m,9)]]; lpt[m*Q+b][x] = x*Q + add_[st][b]; }
        lpt[m*Q+b][Q] = Q*Q + m; }
    for (a = 0; a < Q; a++) { for (y = 0; y < Q; y++) lpt[Q*Q+a][y] = a*Q+y; lpt[Q*Q+a][Q] = V; }
    for (a = 0; a < Q; a++) lpt[LOO][a] = Q*Q+a; lpt[LOO][Q] = V;
    memset(jn, 0xFF, sizeof(jn));
    int okax = 1;
    for (i = 0; i < NP; i++) for (a = 0; a <= Q; a++) { on[i][lpt[i][a]] = 1; for (b = 0; b <= Q; b++) if (a != b) { if (jn[lpt[i][a]][lpt[i][b]] != 0xFFFF) okax = 0; jn[lpt[i][a]][lpt[i][b]] = i; } }
    for (i = 0; i < NP; i++) for (j = 0; j < NP; j++) if (i != j && jn[i][j] == 0xFFFF) okax = 0;
    printf("%s tw27: je zwei Punkte genau eine Gerade (757 Punkte, 757 Geraden zu je 28 Punkten)\n", okax ? "ok  " : "FEHLER");
    /* Lage */
    int za = (modus == 0) ? LOO : Q*Q+0, zb = (modus == 0) ? Q*Q+0 : Q*Q+1;
    nvis = 0;
    for (i = 0; i < NP; i++) lineof[i] = -1;
    for (i = 0; i < NP; i++) if (on[i][V] && i != za && i != zb) {
        int k = 0;
        for (a = 0; a <= Q; a++) if (lpt[i][a] != V) { vpt[nvis][k] = lpt[i][a]; posof[lpt[i][a]] = k; lineof[lpt[i][a]] = nvis; k++; }
        visline[nvis++] = i; }
    for (i = 0; i < NP; i++) if (!on[i][V]) for (a = 0; a <= Q; a++) { int pt = lpt[i][a]; if (lineof[pt] >= 0) lpos[i][lineof[pt]] = posof[pt]; }
    /* Paar: erste zwei sichtbare Geraden, Punkte Nr. 0 und Nr. 0 (bzw. argv) */
    int k0 = argc > 2 ? atoi(argv[2]) : 0, k1 = argc > 3 ? atoi(argv[3]) : 0;
    int P0 = vpt[0][k0], P1 = vpt[1][k1];
    uint32_t allowed[Q+1];
    for (i = 0; i < nvis; i++) allowed[i] = (1u << Q) - 1;
    const uint8_t *lp = lpos[jn[P0][P1]];
    for (i = 2; i < nvis; i++) allowed[i] &= ~(1u << lp[i]);
    chosen[0] = P0; chosen[1] = P1; nch = 2;
    uint32_t un = ((1u << nvis) - 1) & ~3u;
    rec(allowed, un);
    printf("     Lage V=(oo), Zusatzgeraden %s; %d sichtbare Geraden; Paar (Punkt %d, Punkt %d)\n", modus == 0 ? "Ferngerade und [x=0]" : "[x=0] und [x=1]", nvis, P0, P1);
    printf("     Boegen der Form durch das Paar: %lld  (Suchknoten %lld)  =>  N_Form = 729 * %lld = %lld\n", gefunden, knoten, gefunden, 729 * gefunden);
    int fehler = !okax;
    if (modus == 0) {
        /* Abgleich mit der Formel: y(x) = s*x^4 + x*m + b, s = +-1 */
        int nform = 0;
        for (int sidx = 0; sidx < nsol && sidx < 8; sidx++) {
            int yv[Q]; yv[0] = -1;
            for (i = 0; i < nvis; i++) { int pt = sol[sidx][i]; yv[pt / Q] = pt % Q; }
            int treffer = 0;
            for (int s = 1; s <= 2 && !treffer; s++) for (m = 0; m < Q && !treffer; m++) for (b = 0; b < Q; b++) {
                int ok = 1;
                for (x = 1; x < Q; x++) { int st = add_[mul_[x][m]][mul_[pw(x,3)][pw(m,9)]]; if (yv[x] != add_[add_[mul_[s][pw(x,4)]][st]][b]) { ok = 0; break; } }
                if (ok) { treffer = 1; printf("     Bogen %d = Graph von %sx^4 + x*%d + %d\n", sidx + 1, s == 1 ? "+" : "-", m, b); break; } }
            nform += treffer;
        }
        int ok = (gefunden == 2 && nform == 2);
        printf("%s Bericht (Befund 27): genau 2 Boegen je Paar, beide von der Form +-x^4 + x*m + b; N_Form = 1458\n", ok ? "ok  " : "FEHLER"); if (!ok) fehler++;
    } else {
        int ok = (gefunden == 0);
        printf("%s Bericht (Befund 27): in der Lage {[x=c],[x=c']} kein Bogen der Form\n", ok ? "ok  " : "FEHLER"); if (!ok) fehler++;
    }
    return fehler;
}
