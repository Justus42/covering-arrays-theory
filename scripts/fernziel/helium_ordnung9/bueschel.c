/* bueschel.c -- Lokale Reinheit (gemischte q-Bueschel) in projektiven Ebenen.
 *
 * Prueft in einer gegebenen Lage (V, {a, b}) einer projektiven Ebene der Ordnung q <= 9
 * an ALLEN sichtbaren Punkten u (auf den q-1 sichtbaren Geraden):
 *   1. Alle Boegen der Form (q-1 Punkte, je einer auf jeder sichtbaren Geraden,
 *      keine drei kollinear; jeder direkt an der Geradenliste J nachgeprueft).
 *   2. Klassifikation jedes Bogens nach Ergaenzungspunkten auf a \ {V} und b \ {V}:
 *        a  : ext_a > 0, ext_b == 0
 *        b  : ext_a == 0, ext_b > 0
 *        ab : ext_a > 0, ext_b > 0
 *        n  : ext_a == 0, ext_b == 0  (vollstaendiger q-Bogen)
 *      Zusaetzlich wird geprueft, ob ext_a >= 2 oder ext_b >= 2 auftritt.
 *   3. Vollstaendige Aufzaehlung ALLER q-Bueschel durch u (q Boegen durch u, paarweise
 *      disjunkt auf den uebrigen q-2 sichtbaren Geraden = exakte Ueberdeckung der
 *      (q-2)*q <= 63 sichtbaren Punkte mit uint64_t-Bitmasken und Algorithmus X / MRV).
 *   4. Jedes gefundene q-Bueschel wird direkt verifiziert (Groesse q, alle durch u,
 *      exakte Partition aller (q-2)*q Punkte).
 *   5. Typverteilung (n_a, n_b, n_ab, n_n) ueber alle q-Bueschel.
 *   6. Fuer jedes gefundene gemischte q-Bueschel (mind. 2 verschiedene Typen):
 *      direkter Test, ob es sich zu einer vollen Schicht (q^2 Boegen) fortsetzt.
 *
 * Aufruf:
 *   bueschel <ebene.txt> <V> <a> <b> [--max-ext-check N] [--witness]
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

#define MAXQ 11
#define MAXARC 20000

static int n, q, k;
static int *L, *PL, *J;
static long fehler = 0;

/* Typcodes */
enum { T_A = 0, T_B = 1, T_AB = 2, T_N = 3 };
static const char *TNAME[4] = {"a", "b", "ab", "n"};

typedef struct {
    int pts[MAXQ];          /* pts[i] auf sichtbarer Gerade i (0..q-2) */
    int ext_a, ext_b;       /* Zahl der Ergaenzungspunkte auf a\{V}, b\{V} */
    int typ;                /* T_A, T_B, T_AB, T_N */
    int ea_pt, eb_pt;       /* erster Ergaenzungspunkt (oder -1) */
} Arc;

static Arc *arcs = NULL;
static int narcs = 0, cap_arcs = 0;
static int vis_lines[MAXQ]; /* q-1 sichtbare Geraden */
static int vis_pts[MAXQ][MAXQ]; /* vis_pts[i][j], i in 0..q-2, j in 0..q-1 */
static int a_pts[MAXQ], b_pts[MAXQ];
static int pt_to_idx[256]; /* global pt -> i*q + j oder -1 */

static void lies(const char *pfad) {
    FILE *f = fopen(pfad, "r");
    if (!f) { perror(pfad); exit(1); }
    if (fscanf(f, "%d %d", &n, &q) != 2) exit(1);
    if (q > MAXQ || n > 256) { fprintf(stderr, "q=%d oder n=%d zu gross\n", q, n); exit(1); }
    k = q + 1;
    L = malloc(sizeof(int) * n * k);
    PL = malloc(sizeof(int) * n * k);
    J = malloc(sizeof(int) * n * n);
    int *cnt = calloc(n, sizeof(int));
    for (int l = 0; l < n; l++) {
        for (int j = 0; j < k; j++) {
            if (fscanf(f, "%d", &L[l * k + j]) != 1) exit(1);
            int p = L[l * k + j];
            if (p < 0 || p >= n || cnt[p] >= k) { fprintf(stderr, "Eingabefehler\n"); exit(1); }
            PL[p * k + cnt[p]++] = l;
        }
    }
    fclose(f);
    for (int i = 0; i < n * n; i++) J[i] = -1;
    for (int l = 0; l < n; l++) {
        for (int x = 0; x < k; x++) {
            for (int y = 0; y < k; y++) if (x != y) {
                int p = L[l * k + x], r = L[l * k + y];
                if (J[p * n + r] != -1) { fprintf(stderr, "Axiom verletzt\n"); exit(1); }
                J[p * n + r] = l;
            }
        }
    }
    for (int x = 0; x < n; x++)
        for (int y = 0; y < n; y++)
            if (x != y && J[x * n + y] < 0) { fprintf(stderr, "Axiom verletzt\n"); exit(1); }
    free(cnt);
}

static int auf(int p, int l) {
    for (int j = 0; j < k; j++)
        if (L[l * k + j] == p) return 1;
    return 0;
}

static int check_arc_direct(const int *pts) {
    int m = q - 1;
    for (int i = 0; i < m; i++)
        for (int j = i + 1; j < m; j++) {
            int l = J[pts[i] * n + pts[j]];
            for (int t = j + 1; t < m; t++)
                if (J[pts[i] * n + pts[t]] == l) return 0;
        }
    return 1;
}

static void add_arc(const int *pts) {
    if (narcs == cap_arcs) {
        cap_arcs = cap_arcs ? cap_arcs * 2 : 4096;
        arcs = realloc(arcs, sizeof(Arc) * cap_arcs);
    }
    if (!check_arc_direct(pts)) { fehler++; return; }
    Arc *A = &arcs[narcs++];
    int m = q - 1;
    memcpy(A->pts, pts, sizeof(int) * m);
    /* Ergaenzungspunkte auf a\{V} und b\{V} */
    uint8_t hit[256];
    memset(hit, 0, n);
    for (int i = 0; i < m; i++)
        for (int j = i + 1; j < m; j++) {
            int l = J[pts[i] * n + pts[j]];
            for (int s = 0; s < k; s++) hit[L[l * k + s]] = 1;
        }
    A->ext_a = A->ext_b = 0;
    A->ea_pt = A->eb_pt = -1;
    for (int s = 0; s < q; s++) {
        if (!hit[a_pts[s]]) { if (A->ea_pt < 0) A->ea_pt = a_pts[s]; A->ext_a++; }
        if (!hit[b_pts[s]]) { if (A->eb_pt < 0) A->eb_pt = b_pts[s]; A->ext_b++; }
    }
    if (A->ext_a > 0 && A->ext_b == 0) A->typ = T_A;
    else if (A->ext_a == 0 && A->ext_b > 0) A->typ = T_B;
    else if (A->ext_a > 0 && A->ext_b > 0) A->typ = T_AB;
    else A->typ = T_N;
}

/* Rekursive Aufzaehlung aller Boegen der Form mit Bitmaske verbotener Punkte */
static int cur_arc[MAXQ];
static uint8_t forb[MAXQ][256];

static void enum_arcs(int depth) {
    int m = q - 1;
    if (depth == m) { add_arc(cur_arc); return; }
    for (int j = 0; j < q; j++) {
        int p = vis_pts[depth][j];
        if (forb[depth][p]) continue;
        cur_arc[depth] = p;
        if (depth + 1 < m) {
            memcpy(forb[depth + 1], forb[depth], n);
            for (int d = depth + 1; d < m; d++) forb[depth + 1][p] = 1;
            /* Fuer jedes fruehere Paar (cur_arc[i], p) alle Punkte seiner Gerade verbieten */
            for (int i = 0; i < depth; i++) {
                int l = J[cur_arc[i] * n + p];
                for (int s = 0; s < k; s++) forb[depth + 1][L[l * k + s]] = 1;
            }
            /* Fuer jedes spaetere Level pruefen, ob noch mindestens 1 Punkt frei ist */
            int ok = 1;
            for (int d = depth + 1; d < m; d++) {
                int any = 0;
                for (int t = 0; t < q; t++) if (!forb[depth + 1][vis_pts[d][t]]) { any = 1; break; }
                if (!any) { ok = 0; break; }
            }
            if (ok) enum_arcs(depth + 1);
        } else {
            enum_arcs(depth + 1);
        }
    }
}

/* ------------------------------------------------------------------ Schicht-Fortsetzungstest */
/* Prueft mit Backtracking (MRV auf sichtbare Punktpaare), ob sich ein gegebenes q-Bueschel
 * P (Liste von q Bogen-Indizes) zu einer vollen Schicht (q^2 Boegen) fortsetzen laesst. */
static int check_extends_to_layer(const int *pencil, int np) {
    int m = q - 1;
    int npairs = (m * (m - 1) / 2) * q * q;
    /* Sichtbare Punkte 0..m*q-1, Paarindex */
    int *pidx = malloc(sizeof(int) * m * q * m * q);
    for (int i = 0; i < m * q * m * q; i++) pidx[i] = -1;
    int pc = 0;
    for (int i = 0; i < m; i++)
        for (int j = i + 1; j < m; j++)
            for (int r = 0; r < q; r++)
                for (int s = 0; s < q; s++) {
                    int u = i * q + r, v = j * q + s;
                    pidx[u * (m * q) + v] = pidx[v * (m * q) + u] = pc++;
                }
    if (pc != npairs) { fehler++; free(pidx); return 0; }

    uint8_t *cov = calloc(npairs, 1);
    for (int t = 0; t < np; t++) {
        const Arc *A = &arcs[pencil[t]];
        for (int i = 0; i < m; i++)
            for (int j = i + 1; j < m; j++) {
                int u = pt_to_idx[A->pts[i]], v = pt_to_idx[A->pts[j]];
                int id = pidx[u * (m * q) + v];
                if (cov[id]) { fehler++; free(cov); free(pidx); return 0; }
                cov[id] = 1;
            }
    }

    /* Kandidaten: alle Boegen, die kein bereits gedecktes Paar beruehren */
    int *cand = malloc(sizeof(int) * narcs);
    int ncand = 0;
    for (int ai = 0; ai < narcs; ai++) {
        const Arc *A = &arcs[ai];
        int ok = 1;
        for (int i = 0; i < m && ok; i++)
            for (int j = i + 1; j < m; j++) {
                int u = pt_to_idx[A->pts[i]], v = pt_to_idx[A->pts[j]];
                if (cov[pidx[u * (m * q) + v]]) { ok = 0; break; }
            }
        if (ok) cand[ncand++] = ai;
    }

    /* Kompaktes Exact-Cover mit MRV auf ungedeckte Paare (rekursiv, max Tiefe q^2 - q) */
    int nrem_pairs = 0;
    int *p_map = malloc(sizeof(int) * npairs);
    for (int i = 0; i < npairs; i++) p_map[i] = cov[i] ? -1 : nrem_pairs++;

    int pp = m * (m - 1) / 2;
    /* Liste aller noch ungedeckten Paare je Kandidat und Kandidaten je Paar */
    int *cand_pairs = malloc(sizeof(int) * ncand * pp);
    int *pair_deg = calloc(nrem_pairs, sizeof(int));
    for (int ci = 0; ci < ncand; ci++) {
        const Arc *A = &arcs[cand[ci]];
        int t = 0;
        for (int i = 0; i < m; i++)
            for (int j = i + 1; j < m; j++) {
                int u = pt_to_idx[A->pts[i]], v = pt_to_idx[A->pts[j]];
                int mp = p_map[pidx[u * (m * q) + v]];
                cand_pairs[ci * pp + t++] = mp;
                pair_deg[mp]++;
            }
    }
    int *pair_off = malloc(sizeof(int) * (nrem_pairs + 1));
    pair_off[0] = 0;
    for (int p = 0; p < nrem_pairs; p++) pair_off[p + 1] = pair_off[p] + pair_deg[p];
    int *pair_cands = malloc(sizeof(int) * pair_off[nrem_pairs]);
    int *fill = calloc(nrem_pairs, sizeof(int));
    for (int ci = 0; ci < ncand; ci++)
        for (int t = 0; t < pp; t++) {
            int mp = cand_pairs[ci * pp + t];
            pair_cands[pair_off[mp] + fill[mp]++] = ci;
        }
    free(fill);

    uint8_t *p_used = calloc(nrem_pairs, 1);
    uint8_t *c_dead = calloc(ncand, 1);
    int found = 0;

    /* Einfaches DLX-aehnliches MRV-Backtracking (undo-Stack) */
    int *undo_c = malloc(sizeof(int) * (ncand * (q * q) + 16));
    int undo_top = 0;
    int target = q * q - np;

    void bt(int depth) {
        if (found) return;
        if (depth == target) { found = 1; return; }
        /* Waehle ungedecktes Paar mit kleinstem Grad */
        int best_p = -1, best_d = ncand + 1;
        for (int p = 0; p < nrem_pairs; p++) {
            if (p_used[p]) continue;
            int d = 0;
            for (int e = pair_off[p]; e < pair_off[p + 1]; e++)
                if (!c_dead[pair_cands[e]]) d++;
            if (d == 0) return;
            if (d < best_d) { best_d = d; best_p = p; if (d == 1) break; }
        }
        if (best_p < 0) return;
        int *c_list = malloc(sizeof(int) * best_d);
        int cl = 0;
        for (int e = pair_off[best_p]; e < pair_off[best_p + 1]; e++)
            if (!c_dead[pair_cands[e]]) c_list[cl++] = pair_cands[e];
        for (int i = 0; i < cl && !found; i++) {
            int ci = c_list[i];
            int save = undo_top;
            for (int t = 0; t < pp; t++) {
                int mp = cand_pairs[ci * pp + t];
                p_used[mp] = 1;
                for (int e = pair_off[mp]; e < pair_off[mp + 1]; e++) {
                    int c2 = pair_cands[e];
                    if (!c_dead[c2]) { c_dead[c2] = 1; undo_c[undo_top++] = c2; }
                }
            }
            bt(depth + 1);
            for (int t = 0; t < pp; t++) p_used[cand_pairs[ci * pp + t]] = 0;
            while (undo_top > save) c_dead[undo_c[--undo_top]] = 0;
        }
        free(c_list);
    }

    bt(0);

    free(undo_c); free(c_dead); free(p_used); free(pair_cands); free(pair_off);
    free(pair_deg); free(p_map); free(cand_pairs); free(cand); free(cov); free(pidx);
    return found;
}

/* ------------------------------------------------------------------ Typverteilung-Zaehler */
typedef struct {
    int na, nb, nab, nn;
    long count;
    int extended;
} TypeStat;

#define MAXTYPES 4096
static TypeStat tstats[MAXTYPES];
static int n_tstats = 0;
static long total_pencils = 0;
static long total_pure_a = 0, total_pure_b = 0, total_pure_n = 0, total_pure_ab = 0;
static long total_mix_ab_pure = 0;    /* na>0, nb>0, nab==0, nn==0 */
static long total_mix_ab_any = 0;     /* na>0, nb>0 (auch mit ab oder n) */
static long total_mix_with_n = 0;     /* nn>0 und (na>0 oder nb>0 oder nab>0) */
static long total_mix_any = 0;        /* >=2 verschiedene Typen unter {a,b,ab,n} */
static long total_extended = 0;
static int printed_witness_ab = 0, printed_witness_any = 0;
static int show_witness = 0;
static long max_ext_check = 50;       /* Max. Schicht-Fortsetzungstests je Typ */
static long ext_checked_total = 0;

static void record_pencil(const int *sel, int u_pt, int do_ext_check) {
    int m = q - 1;
    int n_pts_rem = (m - 1) * q;
    /* Direkte Verifikation */
    uint64_t check = 0;
    int c[4] = {0, 0, 0, 0};
    for (int t = 0; t < q; t++) {
        const Arc *A = &arcs[sel[t]];
        int found_u = 0;
        for (int i = 0; i < m; i++) {
            if (A->pts[i] == u_pt) { found_u = 1; continue; }
            int line_u = pt_to_idx[u_pt] / q;
            int idx = pt_to_idx[A->pts[i]];
            int ln = idx / q, pos = idx % q;
            int rln = ln < line_u ? ln : ln - 1;
            int bit = rln * q + pos;
            if (check & (1ULL << bit)) { fehler++; return; }
            check |= (1ULL << bit);
        }
        if (!found_u) { fehler++; return; }
        c[A->typ]++;
    }
    uint64_t full = (n_pts_rem == 64) ? ~0ULL : ((1ULL << n_pts_rem) - 1ULL);
    if (check != full) { fehler++; return; }

    total_pencils++;
    int ntypes = (c[0] > 0) + (c[1] > 0) + (c[2] > 0) + (c[3] > 0);
    if (c[0] == q) total_pure_a++;
    else if (c[1] == q) total_pure_b++;
    else if (c[2] == q) total_pure_ab++;
    else if (c[3] == q) total_pure_n++;

    int is_mixed_any = (ntypes >= 2);
    int is_mix_ab_pure = (c[0] > 0 && c[1] > 0 && c[2] == 0 && c[3] == 0);
    int is_mix_ab_any = (c[0] > 0 && c[1] > 0);
    int is_mix_with_n = (c[3] > 0 && (c[0] > 0 || c[1] > 0 || c[2] > 0));
    if (is_mixed_any) total_mix_any++;
    if (is_mix_ab_pure) total_mix_ab_pure++;
    if (is_mix_ab_any) total_mix_ab_any++;
    if (is_mix_with_n) total_mix_with_n++;

    int ts_idx = -1;
    for (int i = 0; i < n_tstats; i++) {
        if (tstats[i].na == c[0] && tstats[i].nb == c[1] && tstats[i].nab == c[2] && tstats[i].nn == c[3]) {
            ts_idx = i; break;
        }
    }
    if (ts_idx < 0) {
        if (n_tstats >= MAXTYPES) { fprintf(stderr, "MAXTYPES\n"); exit(1); }
        ts_idx = n_tstats++;
        tstats[ts_idx] = (TypeStat){c[0], c[1], c[2], c[3], 0, 0};
    }
    tstats[ts_idx].count++;

    if (is_mixed_any && do_ext_check && (max_ext_check < 0 || tstats[ts_idx].count <= max_ext_check)) {
        ext_checked_total++;
        if (check_extends_to_layer(sel, q)) {
            tstats[ts_idx].extended++;
            total_extended++;
        }
    }

    if (show_witness && is_mix_ab_any && !printed_witness_ab) {
        printed_witness_ab = 1;
        printf("  ZEUGE (a,b)-gemischt am Punkt %d, Typ=(a:%d,b:%d,ab:%d,n:%d):\n", u_pt, c[0], c[1], c[2], c[3]);
        for (int t = 0; t < q; t++) {
            const Arc *A = &arcs[sel[t]];
            printf("    [%s ext_a=%d(%d) ext_b=%d(%d)]", TNAME[A->typ], A->ext_a, A->ea_pt, A->ext_b, A->eb_pt);
            for (int i = 0; i < m; i++) printf(" %d", A->pts[i]);
            printf("\n");
        }
    } else if (show_witness && is_mixed_any && !is_mix_ab_any && !printed_witness_any) {
        printed_witness_any = 1;
        printf("  ZEUGE sonst-gemischt am Punkt %d, Typ=(a:%d,b:%d,ab:%d,n:%d):\n", u_pt, c[0], c[1], c[2], c[3]);
        for (int t = 0; t < q; t++) {
            const Arc *A = &arcs[sel[t]];
            printf("    [%s ext_a=%d(%d) ext_b=%d(%d)]", TNAME[A->typ], A->ext_a, A->ea_pt, A->ext_b, A->eb_pt);
            for (int i = 0; i < m; i++) printf(" %d", A->pts[i]);
            printf("\n");
        }
    }
}

/* Algorithm X mit uint64_t-Bitmasken fuer q-Bueschel durch u_pt */
static void solve_point(int u_pt, int do_ext_check) {
    int m = q - 1;
    int line_u = pt_to_idx[u_pt] / q;
    int n_pts_rem = (m - 1) * q;
    uint64_t full = (n_pts_rem == 64) ? ~0ULL : ((1ULL << n_pts_rem) - 1ULL);

    /* Sammle alle Boegen durch u_pt */
    int *loc_id = malloc(sizeof(int) * narcs);
    uint64_t *masks = malloc(sizeof(uint64_t) * narcs);
    int nloc = 0;
    for (int ai = 0; ai < narcs; ai++) {
        if (arcs[ai].pts[line_u] != u_pt) continue;
        uint64_t mk = 0;
        for (int i = 0; i < m; i++) {
            if (i == line_u) continue;
            int idx = pt_to_idx[arcs[ai].pts[i]];
            int ln = idx / q, pos = idx % q;
            int rln = ln < line_u ? ln : ln - 1;
            mk |= (1ULL << (rln * q + pos));
        }
        loc_id[nloc] = ai;
        masks[nloc] = mk;
        nloc++;
    }
    if (nloc < q) { free(loc_id); free(masks); return; }

    /* Fuer jeden der n_pts_rem Punkte: Liste der Boegen, die ihn enthalten */
    int *pt_cnt = calloc(n_pts_rem, sizeof(int));
    for (int i = 0; i < nloc; i++) {
        uint64_t mk = masks[i];
        while (mk) {
            int b = __builtin_ctzll(mk);
            mk &= mk - 1;
            pt_cnt[b]++;
        }
    }
    int *pt_off = malloc(sizeof(int) * (n_pts_rem + 1));
    pt_off[0] = 0;
    for (int b = 0; b < n_pts_rem; b++) pt_off[b + 1] = pt_off[b] + pt_cnt[b];
    int *pt_arcs = malloc(sizeof(int) * pt_off[n_pts_rem]);
    int *fill = calloc(n_pts_rem, sizeof(int));
    for (int i = 0; i < nloc; i++) {
        uint64_t mk = masks[i];
        while (mk) {
            int b = __builtin_ctzll(mk);
            mk &= mk - 1;
            pt_arcs[pt_off[b] + fill[b]++] = i;
        }
    }
    free(fill); free(pt_cnt);

    int sel[MAXQ];
    void rec(int depth, uint64_t cov) {
        if (depth == q) {
            if (cov == full) record_pencil(sel, u_pt, do_ext_check);
            return;
        }
        uint64_t uncov = full & ~cov;
        int best_b = -1, best_d = nloc + 1;
        /* MRV ueber alle ungedeckten Punkte */
        while (uncov) {
            int b = __builtin_ctzll(uncov);
            uncov &= uncov - 1;
            int d = 0;
            for (int e = pt_off[b]; e < pt_off[b + 1]; e++) {
                if ((masks[pt_arcs[e]] & cov) == 0) d++;
            }
            if (d == 0) return;
            if (d < best_d) {
                best_d = d;
                best_b = b;
                if (d == 1) break;
            }
        }
        if (best_b < 0) return;
        for (int e = pt_off[best_b]; e < pt_off[best_b + 1]; e++) {
            int i = pt_arcs[e];
            if ((masks[i] & cov) == 0) {
                sel[depth] = loc_id[i];
                rec(depth + 1, cov | masks[i]);
            }
        }
    }

    rec(0, 0ULL);

    free(pt_arcs); free(pt_off); free(masks); free(loc_id);
}

static int cmp_tstat(const void *p1, const void *p2) {
    const TypeStat *a = p1, *b = p2;
    if (a->na != b->na) return b->na - a->na;
    if (a->nb != b->nb) return b->nb - a->nb;
    if (a->nab != b->nab) return b->nab - a->nab;
    return b->nn - a->nn;
}

int main(int argc, char **argv) {
    if (argc < 5) {
        fprintf(stderr, "Aufruf: %s <ebene.txt> <V> <a> <b> [--witness] [--max-ext N]\n", argv[0]);
        return 1;
    }
    const char *pfad = argv[1];
    int V = atoi(argv[2]), la = atoi(argv[3]), lb = atoi(argv[4]);
    int do_ext = 1;
    for (int i = 5; i < argc; i++) {
        if (strcmp(argv[i], "--witness") == 0) show_witness = 1;
        else if (strcmp(argv[i], "--max-ext") == 0 && i + 1 < argc) max_ext_check = atol(argv[++i]);
        else if (strcmp(argv[i], "--no-ext") == 0) do_ext = 0;
    }

    lies(pfad);
    if (!auf(V, la) || !auf(V, lb) || la == lb) { fprintf(stderr, "Ungueltige Lage\n"); return 1; }

    int m = q - 1;
    int nv = 0;
    for (int j = 0; j < k; j++) {
        int l = PL[V * k + j];
        if (l != la && l != lb) vis_lines[nv++] = l;
    }
    if (nv != m) { fprintf(stderr, "Sichtbare Geraden != q-1\n"); return 1; }
    for (int i = 0; i < n; i++) pt_to_idx[i] = -1;
    for (int i = 0; i < m; i++) {
        int cnt = 0;
        for (int j = 0; j < k; j++) {
            int p = L[vis_lines[i] * k + j];
            if (p != V) {
                pt_to_idx[p] = i * q + cnt;
                vis_pts[i][cnt++] = p;
            }
        }
        if (cnt != q) { fprintf(stderr, "Geradenlaenge\n"); return 1; }
    }
    int ca = 0, cb = 0;
    for (int j = 0; j < k; j++) if (L[la * k + j] != V) a_pts[ca++] = L[la * k + j];
    for (int j = 0; j < k; j++) if (L[lb * k + j] != V) b_pts[cb++] = L[lb * k + j];

    memset(forb[0], 0, n);
    narcs = 0;
    enum_arcs(0);

    int acnt[4] = {0, 0, 0, 0};
    int max_ext_a = 0, max_ext_b = 0;
    for (int i = 0; i < narcs; i++) {
        acnt[arcs[i].typ]++;
        if (arcs[i].ext_a > max_ext_a) max_ext_a = arcs[i].ext_a;
        if (arcs[i].ext_b > max_ext_b) max_ext_b = arcs[i].ext_b;
    }

    total_pencils = total_pure_a = total_pure_b = total_pure_n = total_pure_ab = 0;
    total_mix_ab_pure = total_mix_ab_any = total_mix_with_n = total_mix_any = total_extended = 0;
    ext_checked_total = 0;
    n_tstats = 0;
    printed_witness_ab = printed_witness_any = 0;

    int pts_with_mix_ab = 0, pts_with_mix_any = 0, pts_with_any_pencil = 0;
    for (int i = 0; i < m; i++) {
        for (int j = 0; j < q; j++) {
            long prev_all = total_pencils;
            long prev_ab = total_mix_ab_any;
            long prev_any = total_mix_any;
            solve_point(vis_pts[i][j], do_ext);
            if (total_pencils > prev_all) pts_with_any_pencil++;
            if (total_mix_ab_any > prev_ab) pts_with_mix_ab++;
            if (total_mix_any > prev_any) pts_with_mix_any++;
        }
    }

    qsort(tstats, n_tstats, sizeof(TypeStat), cmp_tstat);

    printf("Lage V=%d a=%d b=%d: Boegen=%d (a=%d b=%d ab=%d n=%d, max_ext_a=%d max_ext_b=%d)\n",
           V, la, lb, narcs, acnt[0], acnt[1], acnt[2], acnt[3], max_ext_a, max_ext_b);
    printf("  Punkte (von %d): mit_bueschel=%d, mit_mix_ab=%d, mit_mix_any=%d\n",
           m * q, pts_with_any_pencil, pts_with_mix_ab, pts_with_mix_any);
    printf("  Bueschel=%ld (rein_a=%ld rein_b=%ld rein_ab=%ld rein_n=%ld | "
           "mix_ab_rein=%ld mix_ab_alle=%ld mix_mit_n=%ld mix_alle=%ld | "
           "fortsetzbar=%ld von %ld geprueft)\n",
           total_pencils, total_pure_a, total_pure_b, total_pure_ab, total_pure_n,
           total_mix_ab_pure, total_mix_ab_any, total_mix_with_n, total_mix_any,
           total_extended, ext_checked_total);
    for (int i = 0; i < n_tstats; i++) {
        printf("    Typ (a:%d, b:%d, ab:%d, n:%d): %ld (fortsetzbar: %d)\n",
               tstats[i].na, tstats[i].nb, tstats[i].nab, tstats[i].nn,
               tstats[i].count, tstats[i].extended);
    }
    printf("  Fehler=%ld\n", fehler);
    free(arcs); free(L); free(PL); free(J);
    return fehler ? 2 : 0;
}
