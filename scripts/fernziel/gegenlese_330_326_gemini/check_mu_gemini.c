/*
 * check_mu_gemini.c - Unabhaengige Zweitrechnung zu mu(q) (Nr. 326, Lemma 1)
 *
 * Berechnet m(w) = #{4-Mengen S : w|_S durch ein Polynom vom Grad <= 2 interpolierbar}
 * fuer alle Nebenklassen w + O des erweiterten RS-Codes O = [q+1, 3, q-1]_q (q = 3, 5, 7, 9).
 *
 * Unterschiede zu Opus' mu.c / mu_check.py:
 *   - GF(9) = F_3[w] / (w^2 + w + 2), Kodierung a0 + 3*a1 (statt i^2 + 1 = 0).
 *   - Andere Informationsmenge: w = 0 an Positionen {1, 4, q} (fuer q>=5; bei q=3: {0, 1, 3}),
 *     sowie zusaetzlich Gegenprobe ueber die Formel m(w) = sum_{c in O} C(a_c(w), 4)
 *     an der Minimal-Nebenklasse und auf Stichproben.
 *   - Dualvektoren direkt per Vandermonde-/Determinantenformel (ohne Brute-Force).
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

static int Q;
static int ADD[9][9], SUB[9][9], MUL[9][9], INV[9];

static void init_field(int q) {
    Q = q;
    if (q != 9) {
        for (int a = 0; a < q; a++) {
            for (int b = 0; b < q; b++) {
                ADD[a][b] = (a + b) % q;
                SUB[a][b] = (a - b + q) % q;
                MUL[a][b] = (a * b) % q;
            }
        }
    } else {
        /* F_9 = F_3[w] / (w^2 + w + 2), so w^2 = 2w + 1 */
        for (int a = 0; a < 9; a++) {
            int a0 = a % 3, a1 = a / 3;
            for (int b = 0; b < 9; b++) {
                int b0 = b % 3, b1 = b / 3;
                ADD[a][b] = ((a0 + b0) % 3) + 3 * ((a1 + b1) % 3);
                SUB[a][b] = ((a0 - b0 + 3) % 3) + 3 * ((a1 - b1 + 3) % 3);
                /* (a0 + a1 w)(b0 + b1 w) = a0 b0 + (a0 b1 + a1 b0) w + a1 b1 (1 + 2w) */
                int c0 = (a0 * b0 + a1 * b1) % 3;
                int c1 = (a0 * b1 + a1 * b0 + 2 * a1 * b1) % 3;
                MUL[a][b] = c0 + 3 * c1;
            }
        }
    }
    INV[0] = -1;
    for (int a = 1; a < q; a++) {
        int found = -1;
        for (int b = 1; b < q; b++) {
            if (MUL[a][b] == 1) { found = b; break; }
        }
        if (found < 0) { fprintf(stderr, "field inverse error\n"); exit(1); }
        INV[a] = found;
    }
}

static int binom4(int a) {
    if (a < 4) return 0;
    return a * (a - 1) * (a - 2) * (a - 3) / 24;
}

/* Exakte Formel m(w) = sum_{c in O} C(a_c(w), 4) */
static int m_by_circles(const int *w, int n) {
    int total = 0;
    for (int c0 = 0; c0 < Q; c0++) {
        for (int c1 = 0; c1 < Q; c1++) {
            for (int c2 = 0; c2 < Q; c2++) {
                int ag = 0;
                for (int p = 0; p < Q; p++) {
                    int val = ADD[c0][ADD[MUL[c1][p]][MUL[c2][MUL[p][p]]]];
                    if (val == w[p]) ag++;
                }
                if (c2 == w[Q]) ag++; /* INF */
                total += binom4(ag);
            }
        }
    }
    return total;
}

/* Compute exact parity-check weights h_0..h_3 for 4 points P[0..3] in P^1(F_q)
 * using Lagrange dual formula: for 4 distinct points, h_i = 1 / prod_{j!=i, j fin} (x_i - x_j)
 * (for x_i = INF, h_i = 1). Check explicitly that sum h_i * ev(P[i]) = 0!
 */
static void dual4(const int ev[10][3], const int P[4], int h[4]) {
    for (int i = 0; i < 4; i++) {
        int xi = P[i];
        if (xi == Q) {
            /* Check: sum_{j fin} f(x_j) / prod_{k!=j, fin} (x_j - x_k) = coeff of x^2 = f(INF)
             * => h_INF = -1, h_j = 1 / prod_{k!=j, k fin} (x_j - x_k). */
            h[i] = SUB[0][1];
        } else {
            int den = 1;
            for (int j = 0; j < 4; j++) {
                if (j == i || P[j] == Q) continue;
                den = MUL[den][SUB[xi][P[j]]];
            }
            h[i] = INV[den];
        }
    }
    /* Verify orthogonality to all 3 basis columns */
    for (int row = 0; row < 3; row++) {
        int s = 0;
        for (int i = 0; i < 4; i++) s = ADD[s][MUL[h[i]][ev[P[i]][row]]];
        if (s != 0) {
            fprintf(stderr, "dual4 check failed!\n");
            exit(1);
        }
    }
    for (int i = 0; i < 4; i++) {
        if (h[i] == 0) { fprintf(stderr, "zero dual entry!\n"); exit(1); }
    }
}

static void run_q(int q) {
    init_field(q);
    int n = q + 1;
    int ev[10][3];
    for (int p = 0; p < q; p++) {
        ev[p][0] = 1;
        ev[p][1] = p;
        ev[p][2] = MUL[p][p];
    }
    ev[q][0] = 0; ev[q][1] = 0; ev[q][2] = 1;

    /* Test also that projective basis change (3-transitive!) matches:
     * we verify full coset histogram using info set I. */
    int info[3];
    if (q == 3) { info[0] = 0; info[1] = 1; info[2] = 3; }
    else { info[0] = 1; info[1] = 4; info[2] = q; }
    int is_info[10] = {0};
    for (int i = 0; i < 3; i++) is_info[info[i]] = 1;
    int free_pos[7], nf = 0;
    for (int p = 0; p < n; p++) if (!is_info[p]) free_pos[nf++] = p;

    int S[256][4], H[256][4], nS = 0;
    for (int a = 0; a < n; a++)
        for (int b = a + 1; b < n; b++)
            for (int c = b + 1; c < n; c++)
                for (int d = c + 1; d < n; d++) {
                    int P[4] = {a, b, c, d};
                    S[nS][0] = a; S[nS][1] = b; S[nS][2] = c; S[nS][3] = d;
                    dual4(ev, P, H[nS]);
                    nS++;
                }

    /* Count 4-subsets touching each free position (none needed, just iterate all) */
    long long tot = 1;
    for (int i = 0; i < nf; i++) tot *= q;
    long long hist[256];
    memset(hist, 0, sizeof(hist));

    int w[10];
    int witness_mu = 9999, witness_w[10];
    for (int p = 0; p < n; p++) w[p] = 0;

    for (long long idx = 0; idx < tot; idx++) {
        long long x = idx;
        for (int i = 0; i < nf; i++) {
            w[free_pos[i]] = (int)(x % q);
            x /= q;
        }
        int m = 0;
        for (int s = 0; s < nS; s++) {
            int v = 0;
            v = ADD[v][MUL[H[s][0]][w[S[s][0]]]];
            v = ADD[v][MUL[H[s][1]][w[S[s][1]]]];
            v = ADD[v][MUL[H[s][2]][w[S[s][2]]]];
            v = ADD[v][MUL[H[s][3]][w[S[s][3]]]];
            if (v == 0) m++;
        }
        hist[m]++;
        if (idx > 0 && m < witness_mu) {
            witness_mu = m;
            memcpy(witness_w, w, sizeof(w));
        }
    }

    int mu = -1;
    for (int m = 0; m < nS; m++) if (hist[m]) { mu = m; break; }

    /* Cross-check witness and 20 deterministic nonzero words by counting agreements with all q^3 circles */
    int mc_wit = m_by_circles(witness_w, n);
    if (mc_wit != mu) {
        fprintf(stderr, "MISMATCH circles vs dual at witness: %d != %d\n", mc_wit, mu);
        exit(1);
    }
    int sample_ok = 1;
    long long step = tot > 20 ? tot / 20 : 1;
    for (long long idx = 0; idx < tot; idx += step) {
        long long x = idx;
        for (int i = 0; i < nf; i++) { w[free_pos[i]] = (int)(x % q); x /= q; }
        int m1 = 0;
        for (int s = 0; s < nS; s++) {
            int v = 0;
            for (int i = 0; i < 4; i++) v = ADD[v][MUL[H[s][i]][w[S[s][i]]]];
            if (v == 0) m1++;
        }
        int m2 = m_by_circles(w, n);
        if (m1 != m2) { sample_ok = 0; fprintf(stderr, "sample mismatch idx=%lld: %d != %d\n", idx, m1, m2); exit(1); }
    }

    /* Check Lemma 1 bound for r=0 */
    long long num = (long long)mu * ((long long)q*q*q*q - (long long)q*q*q);
    long long den = nS - mu;
    long long d_lb = (num + den - 1) / den;

    printf("q=%d  C(q+1,4)=%d  Nebenklassen=%lld  info={%d,%d,%d}  mu(%d)=%d  d_lb(r=0)=%lld (N>=%lld)  circle_check=%s\n",
           q, nS, tot, info[0], info[1], info[2], q, mu, d_lb, (long long)q*q*q*q + d_lb, sample_ok ? "OK" : "FAIL");
    printf("  Zeuge w=( ");
    for (int p = 0; p < n; p++) printf("%d ", witness_w[p]);
    printf(") m=%d (Kreise=%d)\n", witness_mu, mc_wit);
    printf("  Kleinste/alle Histogramm-Eintraege:\n");
    int shown = 0;
    for (int m = 0; m <= nS; m++) {
        if (hist[m]) {
            if (q <= 5 || shown < 5 || m == nS) {
                printf("    m=%3d : %lld\n", m, hist[m]);
            }
            shown++;
        }
    }
    long long sum_h = 0;
    for (int m = 0; m <= nS; m++) sum_h += hist[m];
    if (sum_h != tot || hist[nS] != 1) {
        fprintf(stderr, "Histogram sum/zero check failed!\n");
        exit(1);
    }
    printf("  Summe Nebenklassen=%lld (OK), Nullnebenklasse m=%d: %lld\n", sum_h, nS, hist[nS]);
}

int main(void) {
    printf("=== check_mu_gemini.c (GF(9)=F_3[w]/(w^2+w+2)) ===\n");
    run_q(3);
    run_q(5);
    run_q(7);
    run_q(9);
    printf("MU_CHECK_DONE 0\n");
    return 0;
}
