/* stufen.c -- Stufenpruefung der Lokalform L3 an einer Bogenliste (STAERKE5-LOKALFORM, eigenes Programm).
 *
 * Aufruf: stufen EBENE V A B WOERTER [GRENZE]
 *   EBENE   Geradenliste wie in lagenboegen.c; V, A, B die Lage.
 *   WOERTER Datei mit Zeilen "W w0 ... w_{q-2}" (Position je sichtbarer Geraden, wie lagenboegen.c);
 *           andere Zeilen werden uebergangen.  Jedes Wort wird an der Geradenliste als Bogen der Form
 *           geprueft (keine drei Punkte kollinear); doppelte Woerter werden einmal gezaehlt.
 *   GRENZE  hoechstens so viele Suchknoten bei der Schichtensuche (Standard 2e9); wird sie erreicht,
 *           heisst die Schichtenzahl "unvollstaendig" und das Urteil "offen".
 *
 * Begriffe (Nr. 364, STAERKE5_OHNE_E_FABLE.md §2): Schicht = q^2 Boegen der Liste, paarweise hoechstens
 * ein gemeinsamer sichtbarer Punkt.  Verträglich = Boegen verschiedener Schichten hoechstens zwei
 * gemeinsame Punkte.  Familie = q-1 paarweise verträgliche Schichten.  Familienpaar verträglich =
 * Boegen ueber Kreuz hoechstens drei gemeinsame Punkte.  Lokalform = drei paarweise verträgliche
 * Familien (Dreieck im Graphen der Familien).
 *
 * Stufen der Ausgabe:
 *   S0  N_Form (Liste) gegen 3 q^2 (q-1)
 *   S1  Schichten (alle, exakte Suche) gegen 3 (q-1)
 *   S2  groesste Teilfamilie (Clique im Verträglichkeitsgraphen) gegen q-1; Zahl der Familien
 *   S3  verträgliche Familienpaare
 *   S4  Lokalformen (Dreiecke)
 * Ausgabe "ERSTE_FEHLENDE_STUFE" nennt die erste Stufe, an der die Lokalform aus dieser Liste scheitert.
 *
 * Schichtensuche: Variablen sind die q^2 Punktpaare auf den sichtbaren Geraden 0 und 1; jede wird
 * von genau einem Bogen der Schicht ueberdeckt.  Ein Bogen ist waehlbar, solange keines seiner
 * Punktpaare schon belegt ist; ein unbelegtes Punktpaar ohne waehlbaren Bogen beendet den Zweig.
 * Gezaehlt wird jede Schicht einmal (Wahl in fester Variablenreihenfolge nach kleinster Auswahl).
 * Nur C-Standardbibliothek, deterministisch.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

#define QM 128
static int n, k, q, ng;
static int32_t *lin;
static int **pkt;
static int V, A, B;
static int sg[QM], gp[QM][QM];

static void halt(const char *m) { fprintf(stderr, "FEHLER: %s\n", m); exit(2); }
static void *mm(size_t s) { void *p = calloc(s, 1); if (!p && s) halt("Speicher"); return p; }

static void lies(const char *datei) {
    FILE *f = fopen(datei, "r");
    if (!f) halt("Datei");
    if (fscanf(f, "%d %d", &n, &k) != 2) halt("Kopf");
    q = k - 1;
    if (n != q * q + q + 1 || q > QM) halt("Groesse");
    pkt = mm(sizeof(int *) * n);
    lin = mm(sizeof(int32_t) * (size_t)n * n);
    for (size_t i = 0; i < (size_t)n * n; i++) lin[i] = -1;
    for (int L = 0; L < n; L++) {
        pkt[L] = mm(sizeof(int) * k);
        for (int i = 0; i < k; i++) if (fscanf(f, "%d", &pkt[L][i]) != 1 || pkt[L][i] < 0 || pkt[L][i] >= n) halt("Gerade");
        for (int i = 0; i < k; i++) for (int j = 0; j < k; j++) if (i != j) {
            size_t z = (size_t)pkt[L][i] * n + pkt[L][j];
            if (lin[z] >= 0) halt("Punktpaar doppelt");
            lin[z] = L;
        }
    }
    fclose(f);
}
static int auf(int L, int p) { for (int i = 0; i < k; i++) if (pkt[L][i] == p) return 1; return 0; }
static void lage(void) {
    if (!auf(A, V) || !auf(B, V) || A == B) halt("Lage");
    ng = 0;
    for (int L = 0; L < n; L++) if (L != A && L != B && auf(L, V)) {
        int c = 0, t[QM + 1];
        for (int i = 0; i < k; i++) if (pkt[L][i] != V) t[c++] = pkt[L][i];
        for (int i = 1; i < c; i++) for (int j = i; j > 0 && t[j - 1] > t[j]; j--) { int s = t[j]; t[j] = t[j - 1]; t[j - 1] = s; }
        memcpy(gp[ng], t, sizeof(int) * c);
        sg[ng++] = L;
    }
    if (ng != q - 1) halt("sichtbare Geraden");
}

/* ------------------------------------------------------------ Woerter */
static int N;                 /* Zahl der Boegen */
static uint8_t *W;            /* W[a*ng+g] */
static int cmpw(const void *x, const void *y) { return memcmp(x, y, ng); }

static void woerter(const char *datei) {
    FILE *f = fopen(datei, "r");
    if (!f) halt("Woerterdatei");
    size_t kap = 1024, m = 0;
    uint8_t *buf = mm(kap * ng);
    char *zeile = mm(1 << 16);
    while (fgets(zeile, 1 << 16, f)) {
        if (zeile[0] != 'W' || zeile[1] != ' ') continue;
        if (m == kap) { kap *= 2; buf = realloc(buf, kap * ng); if (!buf) halt("Speicher"); }
        char *s = zeile + 1;
        for (int g = 0; g < ng; g++) {
            long v = strtol(s, &s, 10);
            if (v < 0 || v >= q) halt("Wortposition");
            buf[m * ng + g] = (uint8_t)v;
        }
        m++;
    }
    fclose(f);
    qsort(buf, m, ng, cmpw);
    size_t u = 0;
    for (size_t i = 0; i < m; i++) if (!u || memcmp(buf + (u - 1) * ng, buf + i * ng, ng)) memmove(buf + u++ * ng, buf + i * ng, ng);
    N = (int)u;
    W = buf;
    printf("  Woerter gelesen %zu, verschieden %d\n", m, N);
    /* Bogenpruefung an der Geradenliste: alle Verbindungsgeraden verschieden */
    char *ges = mm(n);
    int schlecht = 0;
    for (int a = 0; a < N; a++) {
        memset(ges, 0, n);
        int ok = 1;
        for (int g = 0; g < ng && ok; g++) for (int h = g + 1; h < ng; h++) {
            int L = lin[(size_t)gp[g][W[a * ng + g]] * n + gp[h][W[a * ng + h]]];
            if (ges[L]) { ok = 0; break; }
            ges[L] = 1;
        }
        if (!ok) schlecht++;
    }
    free(ges);
    printf("  Bogenpruefung an der Geradenliste: %d von %d keine Boegen der Form\n", schlecht, N);
    if (schlecht) halt("Wort ist kein Bogen der Form");
}

/* ------------------------------------------------------------ Punktpaare */
static int tri[QM][QM], NP;   /* Paar (g<h, i, j) -> tri[g][h]*q*q + i*q + j */
static int *pa_start, *pa_bog; /* Boegen je Punktpaar (CSR) */
static inline int paar(int g, int h, int i, int j) { return tri[g][h] * q * q + i * q + j; }

static void paare(void) {
    int t = 0;
    for (int g = 0; g < ng; g++) for (int h = g + 1; h < ng; h++) tri[g][h] = t++;
    NP = t * q * q;
    pa_start = mm(sizeof(int) * (NP + 1));
    for (int a = 0; a < N; a++) for (int g = 0; g < ng; g++) for (int h = g + 1; h < ng; h++) pa_start[paar(g, h, W[a * ng + g], W[a * ng + h]) + 1]++;
    for (int p = 0; p < NP; p++) pa_start[p + 1] += pa_start[p];
    pa_bog = mm(sizeof(int) * (size_t)pa_start[NP]);
    int *pos = mm(sizeof(int) * NP);
    for (int a = 0; a < N; a++) for (int g = 0; g < ng; g++) for (int h = g + 1; h < ng; h++) {
        int p = paar(g, h, W[a * ng + g], W[a * ng + h]);
        pa_bog[pa_start[p] + pos[p]++] = a;
    }
    free(pos);
}

/* ------------------------------------------------------------ Schichten */
static uint8_t *bel;          /* Punktpaar belegt */
static int *gesperrt;         /* Zahl belegter Paare je Bogen */
static int *frei;             /* waehlbare Boegen je Punktpaar */
static int tot;               /* unbelegte Paare ohne waehlbaren Bogen */
static int *gewaehlt, ngew;
static int **schichten, nschicht, kapschicht;
static unsigned long long sknoten, grenze = 2000000000ULL;
static int abbruch;

static void sperre(int b, int d) {      /* d = +1 / -1: Bogen b wird gesperrt / entsperrt */
    if (d > 0) {
        if (gesperrt[b]++ == 0)
            for (int g = 0; g < ng; g++) for (int h = g + 1; h < ng; h++) {
                int p = paar(g, h, W[b * ng + g], W[b * ng + h]);
                if (--frei[p] == 0 && !bel[p]) tot++;
            }
    } else {
        if (--gesperrt[b] == 0)
            for (int g = 0; g < ng; g++) for (int h = g + 1; h < ng; h++) {
                int p = paar(g, h, W[b * ng + g], W[b * ng + h]);
                if (frei[p]++ == 0 && !bel[p]) tot--;
            }
    }
}
static void waehle(int a, int d) {      /* d = +1: Bogen a waehlen, -1: zuruecknehmen */
    int pp[QM * QM / 2], m = 0;
    for (int g = 0; g < ng; g++) for (int h = g + 1; h < ng; h++) pp[m++] = paar(g, h, W[a * ng + g], W[a * ng + h]);
    if (d > 0) {
        for (int i = 0; i < m; i++) { if (bel[pp[i]]) halt("Paar doppelt belegt"); bel[pp[i]] = 1; if (frei[pp[i]] == 0) tot--; }
        for (int i = 0; i < m; i++) for (int s = pa_start[pp[i]]; s < pa_start[pp[i] + 1]; s++) sperre(pa_bog[s], +1);
    } else {
        for (int i = 0; i < m; i++) for (int s = pa_start[pp[i]]; s < pa_start[pp[i] + 1]; s++) sperre(pa_bog[s], -1);
        for (int i = 0; i < m; i++) { bel[pp[i]] = 0; if (frei[pp[i]] == 0) tot++; }
    }
}
static void schichtsuche(void) {
    if (abbruch) return;
    if (++sknoten > grenze) { abbruch = 1; return; }
    if (tot) return;
    if (ngew == q * q) {
        if (nschicht == kapschicht) { kapschicht = kapschicht ? 2 * kapschicht : 64; schichten = realloc(schichten, sizeof(int *) * kapschicht); }
        int *s = mm(sizeof(int) * q * q);
        memcpy(s, gewaehlt, sizeof(int) * q * q);
        /* aufsteigend */
        for (int i = 1; i < q * q; i++) for (int j = i; j > 0 && s[j - 1] > s[j]; j--) { int t = s[j]; s[j] = s[j - 1]; s[j - 1] = t; }
        schichten[nschicht++] = s;
        return;
    }
    int best = -1, bc = 1 << 30;
    for (int i = 0; i < q; i++) for (int j = 0; j < q; j++) {
        int p = paar(0, 1, i, j);
        if (!bel[p] && frei[p] < bc) { bc = frei[p]; best = p; }
    }
    if (best < 0 || bc == 0) return;
    for (int s = pa_start[best]; s < pa_start[best + 1]; s++) {
        int a = pa_bog[s];
        if (gesperrt[a]) continue;
        waehle(a, +1);
        gewaehlt[ngew++] = a;
        schichtsuche();
        ngew--;
        waehle(a, -1);
        if (abbruch) return;
    }
}

/* ------------------------------------------------------------ gemeinsame Punkte */
static int *pt_start, *pt_bog;  /* Boegen je sichtbarem Punkt (g, i) -> g*q+i */
static void punkte(void) {
    int np = ng * q;
    pt_start = mm(sizeof(int) * (np + 1));
    for (int a = 0; a < N; a++) for (int g = 0; g < ng; g++) pt_start[g * q + W[a * ng + g] + 1]++;
    for (int p = 0; p < np; p++) pt_start[p + 1] += pt_start[p];
    pt_bog = mm(sizeof(int) * (size_t)pt_start[np]);
    int *pos = mm(sizeof(int) * np);
    for (int a = 0; a < N; a++) for (int g = 0; g < ng; g++) { int p = g * q + W[a * ng + g]; pt_bog[pt_start[p] + pos[p]++] = a; }
    free(pos);
}
/* zaehlt fuer Bogen a die gemeinsamen Punkte mit allen Boegen (cnt, mit Liste der beruehrten) */
static int *cnt, *ber, nber;
static void gemeinsam(int a) {
    for (int i = 0; i < nber; i++) cnt[ber[i]] = 0;
    nber = 0;
    for (int g = 0; g < ng; g++) {
        int p = g * q + W[a * ng + g];
        for (int s = pt_start[p]; s < pt_start[p + 1]; s++) { int b = pt_bog[s]; if (cnt[b]++ == 0) ber[nber++] = b; }
    }
}

/* ------------------------------------------------------------ Bitmengen */
typedef uint64_t *bm;
static int wz(int m) { return (m + 63) / 64; }
static bm bneu(int m) { return mm(sizeof(uint64_t) * wz(m)); }
static void bset(bm x, int i) { x[i >> 6] |= 1ULL << (i & 63); }
static int bget(const uint64_t *x, int i) { return x[i >> 6] >> (i & 63) & 1; }
static int bschnitt(const uint64_t *x, const uint64_t *y, int m) { for (int i = 0; i < wz(m); i++) if (x[i] & y[i]) return 1; return 0; }
static int bzahl(const uint64_t *x, int m) { int c = 0; for (int i = 0; i < wz(m); i++) c += __builtin_popcountll(x[i]); return c; }

/* Cliquen der Groesse ziel (alle) und groesste Clique im Graphen adj[0..m-1] */
static bm *cadj;
static int cm, cziel, cmax, *cl;
static int **cliquen, ncliquen, kapcl;
static void clique(int tiefe, bm kand) {
    if (tiefe > cmax) cmax = tiefe;
    if (tiefe == cziel) {
        if (ncliquen == kapcl) { kapcl = kapcl ? 2 * kapcl : 64; cliquen = realloc(cliquen, sizeof(int *) * kapcl); }
        cliquen[ncliquen] = mm(sizeof(int) * cziel);
        memcpy(cliquen[ncliquen++], cl, sizeof(int) * cziel);
        return;
    }
    int rest = bzahl(kand, cm);
    if (tiefe + rest <= cmax && tiefe + rest < cziel) return;
    for (int v = 0; v < cm; v++) if (bget(kand, v)) {
        kand[v >> 6] &= ~(1ULL << (v & 63));
        bm neu = bneu(cm);
        for (int i = 0; i < wz(cm); i++) neu[i] = kand[i] & cadj[v][i];
        cl[tiefe] = v;
        clique(tiefe + 1, neu);
        free(neu);
        if (tiefe + bzahl(kand, cm) <= cmax && tiefe + bzahl(kand, cm) < cziel) break;
    }
}

int main(int argc, char **argv) {
    if (argc < 6) halt("Aufruf: stufen EBENE V A B WOERTER [GRENZE]");
    lies(argv[1]);
    V = atoi(argv[2]); A = atoi(argv[3]); B = atoi(argv[4]);
    if (argc > 6) grenze = strtoull(argv[6], NULL, 10);
    lage();
    woerter(argv[5]);
    long soll = 3L * q * q * (q - 1);
    const char *erste = NULL;
    printf("  S0 N_Form der Liste %d, Lokalform braucht %ld: %s\n", N, soll, N >= soll ? "erfuellt" : "NICHT erfuellt");
    if (N < soll) erste = "S0 (Bogenzahl)";
    paare();
    int leer = 0;
    for (int p = 0; p < NP; p++) if (pa_start[p + 1] == pa_start[p]) leer++;
    int mn = 1 << 30, mx = 0;
    for (int p = 0; p < NP; p++) { int c = pa_start[p + 1] - pa_start[p]; if (c < mn) mn = c; if (c > mx) mx = c; }
    printf("  Punktpaare %d, ohne Bogen %d, Boegen je Paar min %d max %d (Lokalform: mindestens %d)\n", NP, leer, mn, mx, 3 * (q - 1));
    /* S1 Schichten */
    bel = mm(NP); gesperrt = mm(sizeof(int) * N); frei = mm(sizeof(int) * NP); gewaehlt = mm(sizeof(int) * q * q);
    tot = 0;
    for (int p = 0; p < NP; p++) { frei[p] = pa_start[p + 1] - pa_start[p]; if (!frei[p]) tot++; }
    schichtsuche();
    printf("  S1 Schichten %d%s (Suchknoten %llu), Lokalform braucht %d: %s\n", nschicht, abbruch ? " UNVOLLSTAENDIG" : "",
           sknoten, 3 * (q - 1), abbruch ? "offen" : (nschicht >= 3 * (q - 1) ? "erfuellt" : "NICHT erfuellt"));
    if (abbruch) { printf("  ERSTE_FEHLENDE_STUFE offen (Schichtensuche abgebrochen)\n"); return 0; }
    if (!erste && nschicht < 3 * (q - 1)) erste = "S1 (Schichtzahl)";
    /* Pruefung jeder Schicht direkt: q^2 Boegen, jedes Punktpaar genau einmal */
    {
        int fehler = 0;
        uint8_t *z = mm(NP);
        for (int s = 0; s < nschicht; s++) {
            memset(z, 0, NP);
            for (int i = 0; i < q * q; i++) { int a = schichten[s][i];
                for (int g = 0; g < ng; g++) for (int h = g + 1; h < ng; h++) z[paar(g, h, W[a * ng + g], W[a * ng + h])]++; }
            for (int p = 0; p < NP; p++) if (z[p] != 1) { fehler++; break; }
        }
        free(z);
        printf("  Schichten direkt geprueft (jedes Punktpaar genau einmal): Fehler %d\n", fehler);
        if (fehler) halt("Schicht falsch");
    }
    /* Mitgliedschaft der Boegen in Schichten */
    int *in_n = mm(sizeof(int) * N);
    for (int s = 0; s < nschicht; s++) for (int i = 0; i < q * q; i++) in_n[schichten[s][i]]++;
    int inschicht = 0;
    for (int a = 0; a < N; a++) inschicht += in_n[a] > 0;
    int maxin = 0;
    for (int a = 0; a < N; a++) if (in_n[a] > maxin) maxin = in_n[a];
    printf("  Boegen in mindestens einer Schicht: %d von %d; hoechstens %d Schichten durch einen Bogen (Schichten paarweise "
           "bogenfremd: %s)\n", inschicht, N, maxin, maxin <= 1 ? "ja" : "nein");
    /* Bitmengen: Schichten als Bogenmengen; schlecht3/4[a] = Boegen mit >= 3 / >= 4 gemeinsamen Punkten */
    punkte();
    cnt = mm(sizeof(int) * N); ber = mm(sizeof(int) * N); nber = 0;
    bm *smaske = mm(sizeof(bm) * (nschicht + 1)), *sschlecht = mm(sizeof(bm) * (nschicht + 1));
    for (int s = 0; s < nschicht; s++) { smaske[s] = bneu(N); sschlecht[s] = bneu(N); for (int i = 0; i < q * q; i++) bset(smaske[s], schichten[s][i]); }
    /* Liste der Schichten je Bogen */
    int **sj = mm(sizeof(int *) * N), *nsj = mm(sizeof(int) * N);
    for (int a = 0; a < N; a++) sj[a] = mm(sizeof(int) * (in_n[a] + 1));
    for (int s = 0; s < nschicht; s++) for (int i = 0; i < q * q; i++) { int a = schichten[s][i]; sj[a][nsj[a]++] = s; }
    for (int a = 0; a < N; a++) if (nsj[a]) {
        gemeinsam(a);
        for (int i = 0; i < nber; i++) { int b = ber[i]; if (cnt[b] >= 3) for (int t = 0; t < nsj[a]; t++) bset(sschlecht[sj[a][t]], b); }
    }
    /* S2 Verträglichkeit der Schichten, Teilfamilien, Familien */
    cm = nschicht;
    cadj = mm(sizeof(bm) * (cm + 1));
    long kanten = 0;
    for (int s = 0; s < cm; s++) cadj[s] = bneu(cm);
    for (int s = 0; s < cm; s++) for (int t = s + 1; t < cm; t++)
        if (!bschnitt(sschlecht[s], smaske[t], N)) { bset(cadj[s], t); bset(cadj[t], s); kanten++; }
    int grad[QM * QM + 1] = {0}, gmax = 0;
    for (int s = 0; s < cm; s++) { int d = bzahl(cadj[s], cm); if (d <= QM * QM) grad[d]++; if (d > gmax) gmax = d; }
    printf("  Vertraegliche Schichtpaare %ld; Grade (Grad:Anzahl)", kanten);
    for (int d = 0; d <= gmax && d <= QM * QM; d++) if (grad[d]) printf(" %d:%d", d, grad[d]);
    printf("\n");
    cziel = q - 1; cmax = 0; cl = mm(sizeof(int) * (q + 1));
    if (cm) { bm alle = bneu(cm); for (int s = 0; s < cm; s++) bset(alle, s); clique(0, alle); free(alle); }
    int NF = ncliquen;
    printf("  S2 groesste Teilfamilie %d (Familie braucht %d); Familien %d, Lokalform braucht 3: %s\n", cmax, q - 1, NF,
           NF >= 3 ? "erfuellt" : "NICHT erfuellt");
    if (NF) {   /* Schichten, die in einer Familie liegen: Zahl und ueberdeckte Boegen */
        char *inf = mm(cm), *bog = mm(N);
        int ns = 0, nb = 0;
        for (int f = 0; f < NF; f++) for (int t = 0; t < q - 1; t++) inf[cliquen[f][t]] = 1;
        for (int s2 = 0; s2 < cm; s2++) if (inf[s2]) { ns++; for (int i = 0; i < q * q; i++) bog[schichten[s2][i]] = 1; }
        for (int a = 0; a < N; a++) nb += bog[a];
        printf("  Schichten in Familien %d, davon ueberdeckte Boegen %d (paarweise bogenfremd: %s)\n", ns, nb,
               nb == ns * q * q ? "ja" : "nein");
        free(inf); free(bog);
    }
    if (!erste && cmax < q - 1) erste = "S2a (keine Familie: groesste Teilfamilie zu klein)";
    if (!erste && NF < 3) erste = "S2b (weniger als drei Familien)";
    /* S3 Familienpaare: ueber Kreuz hoechstens drei gemeinsame Punkte */
    bm *fm = mm(sizeof(bm) * (NF + 1)), *fs = mm(sizeof(bm) * (NF + 1));
    for (int f = 0; f < NF; f++) {
        fm[f] = bneu(N); fs[f] = bneu(N);
        for (int t = 0; t < q - 1; t++) for (int i = 0; i < wz(N); i++) fm[f][i] |= smaske[cliquen[f][t]][i];
        for (int a = 0; a < N; a++) if (bget(fm[f], a)) {
            gemeinsam(a);
            for (int i = 0; i < nber; i++) if (cnt[ber[i]] >= 4) bset(fs[f], ber[i]);
        }
    }
    int fp = 0, lokal = 0;
    char *fadj = mm((size_t)NF * NF + 1);
    for (int f = 0; f < NF; f++) for (int g = f + 1; g < NF; g++)
        if (!bschnitt(fs[f], fm[g], N)) { fadj[f * NF + g] = fadj[g * NF + f] = 1; fp++; }
    for (int f = 0; f < NF; f++) for (int g = f + 1; g < NF; g++) if (fadj[f * NF + g]) for (int h = g + 1; h < NF; h++)
        if (fadj[f * NF + h] && fadj[g * NF + h]) lokal++;
    printf("  S3 vertraegliche Familienpaare %d\n", fp);
    printf("  S4 Lokalformen %d\n", lokal);
    if (!erste && fp == 0) erste = "S3 (kein vertraegliches Familienpaar)";
    if (!erste && lokal == 0) erste = "S4 (keine dritte Familie zu einem vertraeglichen Paar)";
    if (lokal && erste) halt("Widerspruch: Lokalform trotz fehlender Stufe");
    printf("  ERSTE_FEHLENDE_STUFE %s\n", erste ? erste : "keine (Lokalform vorhanden)");
    return 0;
}
