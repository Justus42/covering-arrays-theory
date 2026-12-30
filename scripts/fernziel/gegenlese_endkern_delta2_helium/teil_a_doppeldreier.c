#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

/*
 * Unabhaengige C99-Rueckverfolgung fuer Doppeldreier in Z(K), K = {(1, x, f(x))}.
 * Eigene Implementierung (keine Nutzung von scripts/fernziel/).
 *
 * Aufruf:
 *   ./teil_a_doppeldreier <p> <mode: TT|TI> [b2_lo b2_hi] [b3_filter] [list_flag]
 *     mode = TT: f(0)=f(1)=0, (0,1),(0,b2) und (1,b3),(1,b4) sind Nuklei
 *                (b2 in [2..p-1], b3,b4 in [1..p-1], b3 < b4).
 *     mode = TI: f(0)=0, Fernpunkte Steigung 0 und 1 (f, f-x injektiv),
 *                (0,1),(0,b2) sind Nuklei (b2 in [2..p-1]).
 *     b2_lo b2_hi: inklusiver Teilbereich fuer b2 (Standard: 2..p-1).
 *     b3_filter:   bei TT optional festes b3 (>=1), sonst -1 fuer alle.
 *     list_flag:   1 gibt alle gefundenen Loesungen als "f0 f1 ... f_{p-1}" aus.
 *
 * Ausgabe:
 *   SUMMARY p=<p> mode=<mode> b2=<lo>..<hi> b3=<f> nodes=<N> sols=<S>
 *   optional: SOL <f0> <f1> ... <f_{p-1}>
 */

#define MAXP 32

static int P;
static int inv_tab[MAXP];
static int f_val[MAXP];
static int assigned[MAXP];
static int B2, B3, B4;
static int MODE_TT;
static int LIST_SOLS;

static uint64_t nodes = 0;
static uint64_t sols = 0;

/* Steigungs-Belegungsmasken (bit s gesetzt => Steigung s schon vergeben) */
static uint32_t m_s0a, m_s0b; /* x=0: (f(x)-1)/x und (f(x)-b2)/x */
static uint32_t m_s1a, m_s1b; /* x=1: (f(x)-b3)/(x-1) und (f(x)-b4)/(x-1) */
static uint32_t m_f, m_fx;    /* TI:  f(x) und f(x)-x */

static int modp(int x) {
    int r = x % P;
    return r < 0 ? r + P : r;
}

static void init_inv(void) {
    inv_tab[0] = 0;
    for (int a = 1; a < P; a++) {
        for (int b = 1; b < P; b++) {
            if ((a * b) % P == 1) {
                inv_tab[a] = b;
                break;
            }
        }
    }
}

static inline uint32_t allowed_mask(int x) {
    uint32_t full = (P == 32) ? ~0u : ((1u << P) - 1u);
    uint32_t bad = 0;
    if (MODE_TT) {
        int ix = inv_tab[x];
        int ix1 = inv_tab[modp(x - 1)];
        /* y = 1 + s*x mod p  <=> s = (y - 1) * ix */
        /* Forbid y where s is in m_s0a */
        for (int y = 0; y < P; y++) {
            int s0a = (modp(y - 1) * ix) % P;
            if (m_s0a & (1u << s0a)) { bad |= (1u << y); continue; }
            int s0b = (modp(y - B2) * ix) % P;
            if (m_s0b & (1u << s0b)) { bad |= (1u << y); continue; }
            int s1a = (modp(y - B3) * ix1) % P;
            if (m_s1a & (1u << s1a)) { bad |= (1u << y); continue; }
            int s1b = (modp(y - B4) * ix1) % P;
            if (m_s1b & (1u << s1b)) { bad |= (1u << y); continue; }
        }
    } else {
        int ix = inv_tab[x];
        for (int y = 0; y < P; y++) {
            if (m_f & (1u << y)) { bad |= (1u << y); continue; }
            int fx = modp(y - x);
            if (m_fx & (1u << fx)) { bad |= (1u << y); continue; }
            int s0a = (modp(y - 1) * ix) % P;
            if (m_s0a & (1u << s0a)) { bad |= (1u << y); continue; }
            int s0b = (modp(y - B2) * ix) % P;
            if (m_s0b & (1u << s0b)) { bad |= (1u << y); continue; }
        }
    }
    return full & ~bad;
}

static void dfs(int depth) {
    nodes++;
    int start = MODE_TT ? 2 : 1;
    if (depth == P) {
        sols++;
        if (LIST_SOLS) {
            printf("SOL");
            for (int x = 0; x < P; x++) printf(" %d", f_val[x]);
            printf("\n");
        }
        return;
    }

    /* MRV: waehle ungesetztes x mit minimaler Anzahl erlaubter Werte */
    int best_x = -1;
    int best_cnt = P + 1;
    uint32_t best_mask = 0;
    for (int x = start; x < P; x++) {
        if (assigned[x]) continue;
        uint32_t mk = allowed_mask(x);
        int cnt = __builtin_popcount(mk);
        if (cnt == 0) return;
        if (cnt < best_cnt) {
            best_cnt = cnt;
            best_x = x;
            best_mask = mk;
            if (cnt == 1) break;
        }
    }

    int x = best_x;
    assigned[x] = 1;
    if (MODE_TT) {
        int ix = inv_tab[x];
        int ix1 = inv_tab[modp(x - 1)];
        uint32_t old0a = m_s0a, old0b = m_s0b, old1a = m_s1a, old1b = m_s1b;
        while (best_mask) {
            int y = __builtin_ctz(best_mask);
            best_mask &= best_mask - 1;
            int s0a = (modp(y - 1) * ix) % P;
            int s0b = (modp(y - B2) * ix) % P;
            int s1a = (modp(y - B3) * ix1) % P;
            int s1b = (modp(y - B4) * ix1) % P;
            f_val[x] = y;
            m_s0a = old0a | (1u << s0a);
            m_s0b = old0b | (1u << s0b);
            m_s1a = old1a | (1u << s1a);
            m_s1b = old1b | (1u << s1b);
            dfs(depth + 1);
        }
        m_s0a = old0a; m_s0b = old0b; m_s1a = old1a; m_s1b = old1b;
    } else {
        int ix = inv_tab[x];
        uint32_t oldf = m_f, oldfx = m_fx, old0a = m_s0a, old0b = m_s0b;
        while (best_mask) {
            int y = __builtin_ctz(best_mask);
            best_mask &= best_mask - 1;
            int fx = modp(y - x);
            int s0a = (modp(y - 1) * ix) % P;
            int s0b = (modp(y - B2) * ix) % P;
            f_val[x] = y;
            m_f = oldf | (1u << y);
            m_fx = oldfx | (1u << fx);
            m_s0a = old0a | (1u << s0a);
            m_s0b = old0b | (1u << s0b);
            dfs(depth + 1);
        }
        m_f = oldf; m_fx = oldfx; m_s0a = old0a; m_s0b = old0b;
    }
    assigned[x] = 0;
}

int main(int argc, char **argv) {
    if (argc < 3) {
        fprintf(stderr, "Usage: %s <p> <TT|TI> [b2_lo b2_hi] [b3_filter] [list]\n", argv[0]);
        return 2;
    }
    P = atoi(argv[1]);
    if (P < 5 || P >= MAXP) {
        fprintf(stderr, "p out of range\n");
        return 2;
    }
    if (strcmp(argv[2], "TT") == 0) MODE_TT = 1;
    else if (strcmp(argv[2], "TI") == 0) MODE_TT = 0;
    else { fprintf(stderr, "bad mode\n"); return 2; }

    int b2_lo = 2, b2_hi = P - 1;
    if (argc >= 5) {
        b2_lo = atoi(argv[3]);
        b2_hi = atoi(argv[4]);
    }
    int b3_filter = -1;
    if (argc >= 6) b3_filter = atoi(argv[5]);
    LIST_SOLS = (argc >= 7) ? atoi(argv[6]) : 0;

    init_inv();
    nodes = 0;
    sols = 0;

    if (MODE_TT) {
        for (int b2 = b2_lo; b2 <= b2_hi; b2++) {
            B2 = b2;
            int s0a_1 = 1; /* x=1, f(1)=0: (0-1)/1 = -1 */
            int s0b_1 = modp(-b2);
            int b3_lo = (b3_filter >= 1) ? b3_filter : 1;
            int b3_hi = (b3_filter >= 1) ? b3_filter : P - 1;
            for (int b3 = b3_lo; b3 <= b3_hi; b3++) {
                B3 = b3;
                int s1a_0 = b3; /* x=0, f(0)=0: (0-b3)/(0-1) = b3 */
                for (int b4 = b3 + 1; b4 <= P - 1; b4++) {
                    B4 = b4;
                    int s1b_0 = b4;
                    memset(assigned, 0, sizeof(assigned));
                    f_val[0] = 0; assigned[0] = 1;
                    f_val[1] = 0; assigned[1] = 1;
                    m_s0a = 1u << modp(-s0a_1);
                    m_s0b = 1u << s0b_1;
                    m_s1a = 1u << s1a_0;
                    m_s1b = 1u << s1b_0;
                    dfs(2);
                }
            }
        }
    } else {
        for (int b2 = b2_lo; b2 <= b2_hi; b2++) {
            B2 = b2;
            memset(assigned, 0, sizeof(assigned));
            f_val[0] = 0; assigned[0] = 1;
            m_f = 1u << 0;
            m_fx = 1u << 0;
            m_s0a = 0;
            m_s0b = 0;
            dfs(1);
        }
    }

    printf("SUMMARY p=%d mode=%s b2=%d..%d b3=%d nodes=%llu sols=%llu\n",
           P, MODE_TT ? "TT" : "TI", b2_lo, b2_hi, b3_filter,
           (unsigned long long)nodes, (unsigned long long)sols);
    return 0;
}
