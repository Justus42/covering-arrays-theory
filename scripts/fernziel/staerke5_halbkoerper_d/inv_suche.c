/* inv_suche.c -- invariante Boegen der Form an der Lage Typ I einer Albert-Ebene.
 *
 * Zu docs/fernziel/STAERKE5_HALBKOERPER_D_OPUS.md, Teil 2 §5 (Rechnung B).
 *
 * Praesemikoerper x o y = x^(p^k) y + x y^(p^k) ueber GF(p^n) (k = 0: 2xy, desarguessch).
 * Ebene: Punkte (x,y), (m), (oo); Geraden [m,t]: y = x o m + t, [x=c], l_oo.
 * Drei Lagen, alle unter h_mu (unten) fest:
 *   I   V = (oo) (Translationspunkt), a = [x=0],  b = l_oo;  sichtbar [x=u], u != 0;
 *       Bogen: Punkte (u, g(u)),            Invarianz g(mu u)   = mu^e g(u)
 *   III V = (0) (auf der Translationsgeraden, kein Translationspunkt), a = [0,0] (y = 0),
 *       b = l_oo;  sichtbar [0,u] (y = u), u != 0;
 *       Bogen: Punkte (phi(u), u),          Invarianz phi(mu^e u) = mu phi(u)
 *   V   V = (0,0) (affin), a = [x=0], b = [0,0] (y = 0); sichtbar [u,0] (y = x o u), u != 0;
 *       Bogen: Punkte (psi(u), psi(u) o u), psi(u) != 0, Invarianz psi(mu u) = mu psi(u)
 * Bogen der Form: ein Punkt je sichtbarer Gerade, mit V ein q-Bogen, d. h. jede Gerade,
 * die nicht durch V geht, traegt hoechstens zwei Bogenpunkte.
 *
 * Gruppe: h_mu: (x,y) -> (mu x, mu^e y), e = p^k + 1, mu in der Untergruppe C_d von GF(q)*.
 * h_mu ist Kollineation (wird an Geraden geprueft), fest auf (oo), [x=0], l_oo.
 * Gesucht: alle g mit g(mu x) = mu^e g(x) (h-invariante Boegen). Tiefensuche ueber die
 * Werte g(w^j) auf den r = (q-1)/d Nebenklassen, Geradenzaehler je [m,t].
 *
 * Jeder gefundene Bogen wird eingeordnet (Ergaenzungspunkt P: alle Geraden durch P, die
 * nicht durch V gehen, tragen hoechstens einen Bogenpunkt):
 *   ergaenzbar ueber a, ergaenzbar ueber b, vollstaendig;
 *   in Lage I zusaetzlich: ueber a ergaenzt quadratisch? (g - t0 DO auf K)
 * und an allen Geraden nachgeprueft.
 *
 * Aufruf: ./inv_suche lage p n k d [zeitgrenze_s]     (lage = I, III oder V)
 * Nur C-Standardbibliothek.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>

static int p, n, k, q, d, r, e;
static int *addt, *negt, *expt, *logt, *pre, *subt;
static unsigned char *cnt;           /* Bogenpunkte je Gerade: [m,t] -> m*q+t, [x=c] -> q*q+c */
static int *gval;                     /* Lage I: g(x) fuer x in K* (fuer ist_do) */
static int *gval_v;                   /* gewaehlter Wert je Nebenklasse */
static int *fakt;                     /* Faktor je Bogenpunkt: Wert = fakt * v_j */
static long long knoten = 0;
static long long gefunden = 0, erg_a = 0, erg_a_do = 0, erg_b = 0, vollst = 0, fehler = 0;
static double zeitgrenze = 0;
static clock_t start;
static int abgebrochen = 0;

static int fmul(int a, int b) {
    if (a == 0 || b == 0) return 0;
    return expt[logt[a] + logt[b]];
}
static int fpow(int a, long long s) {
    if (a == 0) return s ? 0 : 1;
    return expt[(int)(((long long)logt[a] * s) % (q - 1))];
}
static int ziffer(int a, int i) { for (int j = 0; j < i; j++) a /= p; return a % p; }

static void baue_koerper(void) {
    q = 1; for (int i = 0; i < n; i++) q *= p;
    /* primitives Polynom suchen: x hat Ordnung q-1 modulo poly */
    int *poly = malloc(sizeof(int) * n), *dig = malloc(sizeof(int) * (n + 1));
    int found = 0;
    for (int code = 0; code < q && !found; code++) {
        int c = code;
        for (int i = 0; i < n; i++) { poly[i] = c % p; c /= p; }
        if (poly[0] == 0) continue;
        /* Potenzen von x */
        for (int i = 0; i < n; i++) dig[i] = 0;
        dig[0] = 1;
        int ord = 0;
        while (1) {
            int top = dig[n - 1];
            for (int i = n - 1; i > 0; i--) dig[i] = dig[i - 1];
            dig[0] = 0;
            for (int i = 0; i < n; i++) dig[i] = ((dig[i] - top * poly[i]) % p + p) % p;
            ord++;
            int eins = (dig[0] == 1);
            for (int i = 1; i < n; i++) if (dig[i]) eins = 0;
            if (eins || ord > q) break;
        }
        if (ord == q - 1) found = 1;
    }
    if (!found) { fprintf(stderr, "kein primitives Polynom\n"); exit(1); }
    expt = malloc(sizeof(int) * 2 * q);
    logt = malloc(sizeof(int) * q);
    for (int i = 0; i < n; i++) dig[i] = 0;
    dig[0] = 1;
    for (int s = 0; s < q - 1; s++) {
        int a = 0;
        for (int i = n - 1; i >= 0; i--) a = a * p + dig[i];
        expt[s] = a; logt[a] = s;
        int top = dig[n - 1];
        for (int i = n - 1; i > 0; i--) dig[i] = dig[i - 1];
        dig[0] = 0;
        for (int i = 0; i < n; i++) dig[i] = ((dig[i] - top * poly[i]) % p + p) % p;
    }
    for (int s = q - 1; s < 2 * q; s++) expt[s] = expt[s - (q - 1)];
    logt[0] = -1;
    addt = malloc(sizeof(int) * (size_t)q * q);
    negt = malloc(sizeof(int) * q);
    for (int a = 0; a < q; a++) {
        int na = 0, pw = 1;
        for (int i = 0; i < n; i++) { na += ((p - ziffer(a, i)) % p) * pw; pw *= p; }
        negt[a] = na;
        for (int b = 0; b < q; b++) {
            int s = 0; pw = 1;
            for (int i = 0; i < n; i++) { s += ((ziffer(a, i) + ziffer(b, i)) % p) * pw; pw *= p; }
            addt[(size_t)a * q + b] = s;
        }
    }
    subt = malloc(sizeof(int) * (size_t)q * q);
    for (int a = 0; a < q; a++) for (int b = 0; b < q; b++)
        subt[(size_t)a * q + b] = addt[(size_t)a * q + negt[b]];
    free(poly); free(dig);
}

static void baue_praesemikoerper(void) {
    long long s = 1; for (int i = 0; i < k; i++) s *= p;
    e = (int)(s + 1);
    pre = malloc(sizeof(int) * (size_t)q * q);
    int *fr = malloc(sizeof(int) * q);
    for (int a = 0; a < q; a++) fr[a] = fpow(a, s);
    for (int x = 0; x < q; x++) for (int y = 0; y < q; y++)
        pre[(size_t)x * q + y] = addt[(size_t)fmul(fr[x], y) * q + fmul(x, fr[y])];
    free(fr);
    /* nullteilerfrei: x o . bijektiv fuer x != 0; kommutativ */
    char *seen = malloc(q);
    for (int x = 1; x < q; x++) {
        memset(seen, 0, q);
        for (int y = 0; y < q; y++) {
            int v = pre[(size_t)x * q + y];
            if (seen[v]) { fprintf(stderr, "nicht planar\n"); exit(1); }
            seen[v] = 1;
            if (v != pre[(size_t)y * q + x]) { fprintf(stderr, "nicht kommutativ\n"); exit(1); }
        }
    }
    free(seen);
}

/* h_mu als Kollineation pruefen: [m,t] -> [mu m, mu^e t] (Stichprobe von Geraden bei grossem q) */
static int pruefe_kollineation(int mu) {
    int me = fpow(mu, e), err = 0;
    int schritt = (q <= 343) ? 1 : 17;
    for (int m = 0; m < q; m += schritt) for (int t = 0; t < q; t += schritt) {
        int m2 = fmul(mu, m), t2 = fmul(me, t);
        for (int x = 0; x < q; x++) {
            int y = addt[(size_t)pre[(size_t)x * q + m] * q + t];
            int X = fmul(mu, x), Y = fmul(me, y);
            if (Y != addt[(size_t)pre[(size_t)X * q + m2] * q + t2]) err++;
        }
    }
    return err;
}

/* Punkt (x,y) setzen: alle Geraden [m, y - x o m] hochzaehlen; Rueckgabe 0 bei Verstoss */
/* ---------- Lagen ---------- */
static int lage;                       /* 1 = I, 3 = III, 5 = V */
#define VERT(c) ((size_t)q * q + (c))  /* Index der Senkrechten [x=c] */
#define LOO ((size_t)q * q + q)        /* Index von l_oo */
/* Punkte: (x,y) mit y >= 0 affin; y == -1: Fernpunkt (x); y == -2: (oo) */

/* Geraden durch den Punkt, die nicht durch V gehen */
static int linien(int x, int y, size_t *out) {
    int z = 0;
    if (y >= 0) {
        const int *row = pre + (size_t)x * q;
        const int *sy = subt + (size_t)y * q;
        if (lage != 1 && !(lage == 5 && x == 0)) out[z++] = VERT(x);
        for (int m = 0; m < q; m++) {
            int t = sy[row[m]];
            if (lage == 3 && m == 0) continue;       /* [0,t] geht durch V = (0) */
            if (lage == 5 && t == 0) continue;       /* [m,0] geht durch V = (0,0) */
            out[z++] = (size_t)m * q + t;
        }
    } else if (y == -1) {                             /* (m), m = x */
        for (int t = 0; t < q; t++) {
            if (lage == 3 && x == 0) continue;
            if (lage == 5 && t == 0) continue;
            out[z++] = (size_t)x * q + t;
        }
        if (lage == 5) out[z++] = LOO;                /* in I, III liegt V auf l_oo */
    } else {                                          /* (oo) */
        for (int c = 0; c < q; c++) {
            if (lage == 1) continue;
            if (lage == 5 && c == 0) continue;
            out[z++] = VERT(c);
        }
        if (lage == 5) out[z++] = LOO;
    }
    return z;
}

/* Punkt der sichtbaren Gerade mit Parameter u bei Wert val */
static void punkt(int u, int val, int *x, int *y) {
    if (lage == 1) { *x = u; *y = val; return; }
    if (lage == 3) { *x = val; *y = u; return; }
    if (val == 0) { *x = u; *y = -1; return; }        /* Lage V: Fernpunkt (u) der Gerade [u,0] */
    *x = val; *y = pre[(size_t)val * q + u];
}

static size_t *lbuf;
static int setze(int x, int y) {
    int z = linien(x, y, lbuf), ok = 1;
    for (int i = 0; i < z; i++) if (++cnt[lbuf[i]] > 2) ok = 0;
    return ok;
}
static void loese(int x, int y) {
    int z = linien(x, y, lbuf);
    for (int i = 0; i < z; i++) cnt[lbuf[i]]--;
}

/* Ergaenzungskandidaten: alle Punkte auf a bzw. b ausser V */
typedef struct { int x, y; } Kand;
static Kand *kand_a, *kand_b;
static int nka = 0, nkb = 0;
static void kandidaten(void) {
    kand_a = malloc(sizeof(Kand) * (q + 2));
    kand_b = malloc(sizeof(Kand) * (q + 2));
    for (int c = 0; c < q; c++) {
        if (lage == 1) {          /* a = [x=0]: (0,c);  b = l_oo: (c) */
            kand_a[nka++] = (Kand){0, c};
            kand_b[nkb++] = (Kand){c, -1};
        } else if (lage == 3) {   /* a = [0,0] (y = 0): (c,0);  b = l_oo: (c), c != 0 */
            kand_a[nka++] = (Kand){c, 0};
            if (c) kand_b[nkb++] = (Kand){c, -1};
        } else {                  /* a = [x=0]: (0,c), c != 0;  b = [0,0]: (c,0), c != 0 */
            if (c) { kand_a[nka++] = (Kand){0, c}; kand_b[nkb++] = (Kand){c, 0}; }
        }
    }
    if (lage == 3) kand_b[nkb++] = (Kand){0, -2};      /* (oo) auf l_oo */
    if (lage == 5) { kand_a[nka++] = (Kand){0, -2};    /* (oo) auf [x=0] */
                     kand_b[nkb++] = (Kand){0, -1}; }  /* (0) auf [0,0] */
}
static int ergaenzt(const unsigned char *c2, Kand P) {
    int z = linien(P.x, P.y, lbuf);
    for (int i = 0; i < z; i++) if (c2[lbuf[i]] >= 2) return 0;
    return 1;
}

static int ist_do(int t0) {
    /* h(x) = g(x) - t0 auf K mit h(0) = 0; B(x,y) = h(x+y) - h(x) - h(y) additiv in x? */
    int *h = malloc(sizeof(int) * q);
    h[0] = 0;
    for (int x = 1; x < q; x++) h[x] = subt[(size_t)gval[x] * q + t0];
    int ok = 1;
    int *B = malloc(sizeof(int) * (size_t)q * q);
    for (int x = 0; x < q; x++) for (int y = 0; y < q; y++)
        B[(size_t)x * q + y] = subt[(size_t)subt[(size_t)h[addt[(size_t)x * q + y]] * q + h[x]] * q + h[y]];
    for (int x = 0; x < q && ok; x++) for (int x2 = x; x2 < q && ok; x2++) for (int y = 0; y < q; y++) {
        int l = B[(size_t)addt[(size_t)x * q + x2] * q + y];
        int rr = addt[(size_t)B[(size_t)x * q + y] * q + B[(size_t)x2 * q + y]];
        if (l != rr) { ok = 0; break; }
    }
    free(B); free(h);
    return ok;
}


static int *slot_u, *slot_x, *slot_y;   /* je Bogenpunkt: Parameter u und gesetzter Punkt */

static void einordnen(void) {
    gefunden++;
    /* Nachpruefung an allen Geraden */
    unsigned char *c2 = calloc((size_t)q * q + q + 1, 1);
    for (int s = 0; s < q - 1; s++) {
        int z = linien(slot_x[s], slot_y[s], lbuf);
        for (int i = 0; i < z; i++) if (++c2[lbuf[i]] > 2) fehler++;
    }
    int na = 0, nb = 0; Kand Pa = {0, 0}, Pb = {0, 0};
    for (int i = 0; i < nka; i++) if (ergaenzt(c2, kand_a[i])) { na++; Pa = kand_a[i]; }
    for (int i = 0; i < nkb; i++) if (ergaenzt(c2, kand_b[i])) { nb++; Pb = kand_b[i]; }
    free(c2);
    if (na + nb > 1) fehler++;  /* Ergaenzung ist eindeutig (Qvist) */
    const char *art;
    if (na) {
        erg_a++;
        if (lage == 1) {
            for (int s = 0; s < q - 1; s++) gval[slot_x[s]] = slot_y[s];
            if (ist_do(Pa.y)) { erg_a_do++; art = "ueber a ergaenzbar, quadratisch"; }
            else art = "ueber a ergaenzbar, NICHT quadratisch";
        } else art = "ueber a ergaenzbar";
    } else if (nb) { erg_b++; art = "ueber b ergaenzbar"; }
    else { vollst++; art = "VOLLSTAENDIG"; }
    printf("  Bogen %lld: Werte auf den Nebenklassen =", gefunden);
    for (int j = 0; j < r && j < 12; j++) printf(" %d", gval_v[j]);
    if (r > 12) printf(" ...");
    printf("  -> %s", art);
    if (na) printf(" (P = %d,%d)", Pa.x, Pa.y);
    if (nb) printf(" (P = %d,%d)", Pb.x, Pb.y);
    printf("\n");
}

static void suche(int j) {
    if (abgebrochen) return;
    if (zeitgrenze > 0 && (knoten & 1023) == 0 &&
        (double)(clock() - start) / CLOCKS_PER_SEC > zeitgrenze) { abgebrochen = 1; return; }
    if (j == r) { einordnen(); return; }
    for (int v = 0; v < q; v++) {
        knoten++;
        int i, ok = 1;
        gval_v[j] = v;
        for (i = 0; i < d; i++) {
            int s = j * d + i, x, y;
            punkt(slot_u[s], fmul(fakt[s], v), &x, &y);
            slot_x[s] = x; slot_y[s] = y;
            if (!setze(x, y)) { ok = 0; i++; break; }
        }
        if (ok) suche(j + 1);
        for (int i2 = 0; i2 < i; i2++) loese(slot_x[j * d + i2], slot_y[j * d + i2]);
        if (abgebrochen) return;
    }
}

int main(int argc, char **argv) {
    if (argc < 6) { fprintf(stderr, "Aufruf: %s lage p n k d [zeitgrenze_s]\n", argv[0]); return 1; }
    if (!strcmp(argv[1], "I")) lage = 1;
    else if (!strcmp(argv[1], "III")) lage = 3;
    else if (!strcmp(argv[1], "V")) lage = 5;
    else { fprintf(stderr, "Lage I, III oder V\n"); return 1; }
    p = atoi(argv[2]); n = atoi(argv[3]); k = atoi(argv[4]); d = atoi(argv[5]);
    if (argc > 6) zeitgrenze = atof(argv[6]);
    baue_koerper();
    if ((q - 1) % d) { fprintf(stderr, "d teilt q-1 nicht\n"); return 1; }
    r = (q - 1) / d;
    baue_praesemikoerper();
    int mu = expt[r];  /* Erzeuger von C_d */
    int me = fpow(mu, e);
    if (lage == 3) {   /* mu -> mu^e muss auf C_d bijektiv sein */
        int a = e % d, b = d; while (b) { int t = a % b; a = b; b = t; }
        if (a != 1) {      /* dann phi = 0 erzwungen: alle Punkte auf [x=0], kein Bogen */
            printf("Lage III, p=%d n=%d k=%d d=%d: ggT(e,d) = %d, invariante Boegen: 0 (phi = 0 erzwungen)\n",
                   p, n, k, d, a);
            return 0;
        }
    }
    int kerr = pruefe_kollineation(mu);
    printf("Lage %s, Albert-Ebene p=%d n=%d k=%d (q=%d, e=%d), Gruppe C_%d, %d Nebenklassen; "
           "Kollineationspruefung h_mu: %d Abweichungen\n", argv[1], p, n, k, q, e, d, r, kerr);
    fehler += kerr;
    cnt = calloc((size_t)q * q + q + 1, 1);
    lbuf = malloc(sizeof(size_t) * (q + 2));
    gval = malloc(sizeof(int) * q);
    gval_v = malloc(sizeof(int) * (r + 1));
    slot_u = malloc(sizeof(int) * (q - 1));
    slot_x = malloc(sizeof(int) * (q - 1));
    slot_y = malloc(sizeof(int) * (q - 1));
    fakt = malloc(sizeof(int) * (q - 1));
    for (int j = 0; j < r; j++) for (int i = 0; i < d; i++) {
        int s = j * d + i;
        int wj = expt[j], mui = fpow(mu, i);
        if (lage == 1) {        /* u = w^j mu^i, g(u) = mu^(i e) v_j */
            slot_u[s] = fmul(wj, mui); fakt[s] = fpow(mu, (long long)i * e);
        } else if (lage == 3) { /* u = w^j (mu^e)^i, phi(u) = mu^i v_j */
            slot_u[s] = fmul(wj, fpow(me, i)); fakt[s] = mui;
        } else {                /* u = w^j mu^i, psi(u) = mu^i v_j */
            slot_u[s] = fmul(wj, mui); fakt[s] = mui;
        }
    }
    kandidaten();
    start = clock();
    suche(0);
    double dt = (double)(clock() - start) / CLOCKS_PER_SEC;
    printf("Ergebnis: %lld invariante Boegen der Form; ueber a ergaenzbar %lld", gefunden, erg_a);
    if (lage == 1) printf(" (davon quadratisch %lld)", erg_a_do);
    printf(", ueber b ergaenzbar %lld, vollstaendig %lld; Knoten %lld; %s; Fehler %lld\n",
           erg_b, vollst, knoten, abgebrochen ? "ABGEBROCHEN (Zeitgrenze)" : "vollstaendig durchsucht",
           fehler);
    fprintf(stderr, "Lage %s p=%d n=%d k=%d d=%d: %.1f s, %lld Knoten\n", argv[1], p, n, k, d, dt, knoten);
    return 0;
}
