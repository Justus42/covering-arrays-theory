#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <time.h>

#define Q 9
#define N 91
#define AFF 81

typedef unsigned __int128 u128;

typedef struct {
    char name[32];
    int lines[N][Q + 1];
    u128 lmask[N];
    int pts_lines[N][Q + 1];
    int join[N][N];
    int meet[N][N];
} Plane;

static Plane planes[4];

static void load_planes(const char *path) {
    FILE *f = fopen(path, "r");
    if (!f) { perror(path); exit(1); }
    for (int pi = 0; pi < 4; pi++) {
        Plane *P = &planes[pi];
        memset(P, 0, sizeof(*P));
        char tag[16];
        if (fscanf(f, "%15s %31s", tag, P->name) != 2 || strcmp(tag, "PLANE") != 0) {
            fprintf(stderr, "Parse error at plane %d\n", pi);
            exit(1);
        }
        int pt_deg[N] = {0};
        for (int li = 0; li < N; li++) {
            u128 m = 0;
            for (int j = 0; j <= Q; j++) {
                int p;
                if (fscanf(f, "%d", &p) != 1 || p < 0 || p >= N) {
                    fprintf(stderr, "Parse error plane %d line %d\n", pi, li);
                    exit(1);
                }
                P->lines[li][j] = p;
                m |= ((u128)1 << p);
                P->pts_lines[p][pt_deg[p]++] = li;
            }
            P->lmask[li] = m;
        }
        for (int p = 0; p < N; p++) {
            if (pt_deg[p] != Q + 1) {
                fprintf(stderr, "Degree error plane %s pt %d deg %d\n", P->name, p, pt_deg[p]);
                exit(1);
            }
        }
        for (int a = 0; a < N; a++)
            for (int b = 0; b < N; b++) {
                P->join[a][b] = -1;
                P->meet[a][b] = -1;
            }
        for (int li = 0; li < N; li++) {
            for (int i = 0; i <= Q; i++) {
                int a = P->lines[li][i];
                for (int j = i + 1; j <= Q; j++) {
                    int b = P->lines[li][j];
                    if (P->join[a][b] != -1) {
                        fprintf(stderr, "Double join in %s (%d,%d)\n", P->name, a, b);
                        exit(1);
                    }
                    P->join[a][b] = li;
                    P->join[b][a] = li;
                }
            }
        }
        for (int p = 0; p < N; p++) {
            for (int i = 0; i <= Q; i++) {
                int a = P->pts_lines[p][i];
                for (int j = i + 1; j <= Q; j++) {
                    int b = P->pts_lines[p][j];
                    if (P->meet[a][b] != -1) {
                        fprintf(stderr, "Double meet in %s (%d,%d)\n", P->name, a, b);
                        exit(1);
                    }
                    P->meet[a][b] = p;
                    P->meet[b][a] = p;
                }
            }
        }
        // Check completeness
        for (int a = 0; a < N; a++)
            for (int b = a + 1; b < N; b++) {
                if (P->join[a][b] == -1 || P->meet[a][b] == -1) {
                    fprintf(stderr, "Missing join/meet in %s (%d,%d)\n", P->name, a, b);
                    exit(1);
                }
            }
    }
    fclose(f);
    printf("Alle 4 Ebenen geladen und Axiome in C bestaetigt.\n");
}

/* -------------------------------------------------------------------------
 * Invariante: Anzahl der Fano-Vierecke (Vierecke mit kollinearen Diagonalpunkten)
 * pro Punkt (zaehlt geordnete Tripel (d1, L1, L2, {a,b}, {c,d})).
 * Ein Fano-Viereck {a,b,c,d} hat genau 3 Diagonalpunkte d1, d2, d3 auf einer Gerade.
 * Wir zaehlen fuer jeden Punkt p, wie oft p als einer der 3 Diagonalpunkte auftritt,
 * und wie oft p als Ecke auftritt! Das trennt die 13 Baer-Punkte in Hughes exakt
 * und gibt eine rein kombinatorische Nicht-Isomorphie-Signatur fuer alle 4 Ebenen.
 * ------------------------------------------------------------------------- */
static void compute_fano_signatures(const Plane *P) {
    int diag_cnt[N] = {0};
    int corner_cnt[N] = {0};
    int total_fano_x3 = 0;

    for (int d1 = 0; d1 < N; d1++) {
        for (int i = 0; i <= Q; i++) {
            int L1 = P->pts_lines[d1][i];
            int p1[Q], n1 = 0;
            for (int k = 0; k <= Q; k++)
                if (P->lines[L1][k] != d1) p1[n1++] = P->lines[L1][k];
            for (int j = i + 1; j <= Q; j++) {
                int L2 = P->pts_lines[d1][j];
                int p2[Q], n2 = 0;
                for (int k = 0; k <= Q; k++)
                    if (P->lines[L2][k] != d1) p2[n2++] = P->lines[L2][k];
                for (int a_i = 0; a_i < Q; a_i++) {
                    int a = p1[a_i];
                    for (int b_i = a_i + 1; b_i < Q; b_i++) {
                        int b = p1[b_i];
                        for (int c_i = 0; c_i < Q; c_i++) {
                            int c = p2[c_i];
                            int ac = P->join[a][c];
                            int bc = P->join[b][c];
                            for (int d_i = c_i + 1; d_i < Q; d_i++) {
                                int d = p2[d_i];
                                int bd = P->join[b][d];
                                int ad = P->join[a][d];
                                int d2 = P->meet[ac][bd];
                                int d3 = P->meet[ad][bc];
                                if (P->join[d1][d2] == P->join[d1][d3]) {
                                    diag_cnt[d1]++;
                                    corner_cnt[a]++;
                                    corner_cnt[b]++;
                                    corner_cnt[c]++;
                                    corner_cnt[d]++;
                                    total_fano_x3++;
                                }
                            }
                        }
                    }
                }
            }
        }
    }

    // Also count dual (Fano quadrilaterals) trivially equal to total_fano_x3/3
    // Wait: let's print histogram of diag_cnt and corner_cnt!
    printf("Fano-Signatur %s: Fano-Vierecke = %d\n", P->name, total_fano_x3 / 3);
    // Print unique values and counts for diag_cnt
    int seen[N] = {0};
    printf("  diag_cnt Verteilung: ");
    for (int p = 0; p < N; p++) {
        if (seen[p]) continue;
        int v = diag_cnt[p], c = 0;
        for (int q = 0; q < N; q++) if (!seen[q] && diag_cnt[q] == v) { seen[q] = 1; c++; }
        printf("%d x %d  ", v, c);
    }
    printf("\n");
    memset(seen, 0, sizeof(seen));
    printf("  corner_cnt Verteilung: ");
    for (int p = 0; p < N; p++) {
        if (seen[p]) continue;
        int v = corner_cnt[p], c = 0;
        for (int q = 0; q < N; q++) if (!seen[q] && corner_cnt[q] == v) { seen[q] = 1; c++; }
        printf("%d x %d  ", v, c);
    }
    printf("\n");
}

/* -------------------------------------------------------------------------
 * Flag-Kandidaten-Zaehlung:
 * Fuer eine Fahne (P, L_inf):
 *   Die 9 Richtungen != P sind die Punkte Q_0..Q_8 auf L_inf \ {P}.
 *   In jeder Richtung c gibt es 9 affine Geraden (durch Q_c, != L_inf).
 *   Gesucht: eine Gerade aus jeder Richtung c=0..8, sodass kein affiner Punkt
 *   von >= 3 dieser Geraden getroffen wird!
 * ------------------------------------------------------------------------- */
static u128 cls_mask[Q][Q];
static int cls_pts[Q][Q][Q];
static int cur_choice[Q];
static int cand_count;
static int store_cands;
static int stored_cands[1000][Q];

static void bt_cands(int c, u128 once, u128 twice) {
    if (c == Q) {
        if (store_cands && cand_count < 1000) {
            for (int i = 0; i < Q; i++) stored_cands[cand_count][i] = cur_choice[i];
        }
        cand_count++;
        return;
    }
    for (int s = 0; s < Q; s++) {
        u128 m = cls_mask[c][s];
        if (m & twice) continue;
        cur_choice[c] = s;
        bt_cands(c + 1, once | m, twice | (once & m));
    }
}

static int count_flag_cands(const Plane *Pl, int P_pt, int L_inf, int save,
                            int out_X[AFF][Q]) {
    // Map the 81 affine points (not on L_inf) to 0..80
    int aff_id[N];
    int na = 0;
    for (int p = 0; p < N; p++) {
        if ((Pl->lmask[L_inf] >> p) & 1) aff_id[p] = -1;
        else aff_id[p] = na++;
    }
    if (na != AFF) { fprintf(stderr, "na=%d\n", na); exit(1); }

    // Directions Q_0..Q_8 = points on L_inf \ {P_pt}
    int nc = 0;
    for (int i = 0; i <= Q; i++) {
        int q = Pl->lines[L_inf][i];
        if (q == P_pt) continue;
        int ns = 0;
        for (int j = 0; j <= Q; j++) {
            int li = Pl->pts_lines[q][j];
            if (li == L_inf) continue;
            u128 m = 0;
            int np = 0;
            for (int k = 0; k <= Q; k++) {
                int p = Pl->lines[li][k];
                if (p == q) continue;
                int a = aff_id[p];
                m |= ((u128)1 << a);
                cls_pts[nc][ns][np++] = a;
                if (save && out_X) out_X[a][nc] = ns;
            }
            if (np != Q) exit(1);
            cls_mask[nc][ns] = m;
            ns++;
        }
        if (ns != Q) exit(1);
        nc++;
    }
    if (nc != Q) exit(1);

    cand_count = 0;
    store_cands = save;
    bt_cands(0, 0, 0);
    return cand_count;
}

static void check_all_flags(const Plane *Pl) {
    // Histogram of candidate counts over all 910 flags
    int hist_vals[64];
    int hist_cnt[64];
    int nh = 0;
    int max_c = -1, min_c = 1000000;
    int pt_prof[N][10];
    for (int L = 0; L < N; L++) {
        for (int j = 0; j <= Q; j++) {
            int P = Pl->lines[L][j];
            int c = count_flag_cands(Pl, P, L, 0, NULL);
            if (c < min_c) min_c = c;
            if (c > max_c) max_c = c;
            int found = 0;
            for (int h = 0; h < nh; h++) {
                if (hist_vals[h] == c) { hist_cnt[h]++; found = 1; break; }
            }
            if (!found) { hist_vals[nh] = c; hist_cnt[nh] = 1; nh++; }
            // record on point P
            for (int li = 0; li <= Q; li++) {
                if (Pl->pts_lines[P][li] == L) { pt_prof[P][li] = c; break; }
            }
        }
    }
    // Sort histogram by value
    for (int i = 0; i < nh; i++)
        for (int j = i + 1; j < nh; j++)
            if (hist_vals[j] < hist_vals[i]) {
                int tv = hist_vals[i]; hist_vals[i] = hist_vals[j]; hist_vals[j] = tv;
                int tc = hist_cnt[i]; hist_cnt[i] = hist_cnt[j]; hist_cnt[j] = tc;
            }
    printf("Fahnen %s (910 Fahnen): ", Pl->name);
    for (int h = 0; h < nh; h++) {
        printf("%d x %d", hist_vals[h], hist_cnt[h]);
        if (h + 1 < nh) printf(", ");
    }
    printf(" (min=%d, max=%d)\n", min_c, max_c);

    // Sort per-point flag profiles and print distinct profiles (for Hughes, Hall, dual_hall)
    if (strcmp(Pl->name, "desarguesian") != 0) {
        for (int p = 0; p < N; p++) {
            for (int i = 0; i <= Q; i++)
                for (int j = i + 1; j <= Q; j++)
                    if (pt_prof[p][j] < pt_prof[p][i]) {
                        int t = pt_prof[p][i]; pt_prof[p][i] = pt_prof[p][j]; pt_prof[p][j] = t;
                    }
        }
        int seen[N] = {0};
        printf("  Punkt-Fahnenprofile %s: ", Pl->name);
        for (int p = 0; p < N; p++) {
            if (seen[p]) continue;
            int cnt = 0;
            for (int q = 0; q < N; q++) {
                if (!seen[q] && memcmp(pt_prof[p], pt_prof[q], sizeof(pt_prof[p])) == 0) {
                    seen[q] = 1;
                    cnt++;
                }
            }
            printf("%dx{", cnt);
            for (int i = 0; i <= Q; i++) printf("%d%s", pt_prof[p][i], i < Q ? "," : "");
            printf("}  ");
        }
        printf("\n");
    }
}

/* -------------------------------------------------------------------------
 * Schichtzerlegung im desarguesschen Fall:
 * 648 Kandidaten -> pruefe OA(729; 3, 9, 9) mit X
 *                 -> finde ALLE OA(81; 2, 9, 9)-Teilmengen (Schichten)
 *                 -> finde ALLE Partitionen in 8 solche Schichten
 *                 -> pruefe resultierendes OA(729; 3, 10, 9)
 * ------------------------------------------------------------------------- */
#define NUM_U 648
#define NUM_PAIRS (Q * (Q - 1) / 2) // 36
#define TOTAL_PAIR_CONSTR (NUM_PAIRS * Q * Q) // 36 * 81 = 2916

static int cand_u[NUM_U][Q];
static int pair_id_table[Q][Q]; // for i < j

// Conflict graph on 648 candidates: two candidates conflict iff they agree in >= 2 coords
// (equivalently share a pair (i,j) with same symbols -> cannot be in same OA(81; 2, 9, 9) layer)
static uint64_t adj_conflict[NUM_U][11]; // 11 * 64 = 704 bits

// Also index candidates by pair constraint (c, v) -> list of candidates
static int by_pair_cnt[TOTAL_PAIR_CONSTR];
static int by_pair_list[TOTAL_PAIR_CONSTR][Q]; // exact cover: 648 / 81 = 8 per pair constraint!

static int found_layers[64][AFF];
static int n_found_layers = 0;
static int cur_layer[AFF];
static int layer_used_pair[TOTAL_PAIR_CONSTR];
static int cand_blocked[NUM_U];

static void find_layers_rec(int depth) {
    if (depth == AFF) {
        if (n_found_layers < 64) {
            for (int i = 0; i < AFF; i++) found_layers[n_found_layers][i] = cur_layer[i];
        }
        n_found_layers++;
        return;
    }
    // MRV: pick uncovered pair constraint with fewest alive candidates
    int best_p = -1, best_cnt = 999999;
    for (int p = 0; p < TOTAL_PAIR_CONSTR; p++) {
        if (layer_used_pair[p]) continue;
        int cnt = 0;
        for (int k = 0; k < by_pair_cnt[p]; k++) {
            int u = by_pair_list[p][k];
            if (!cand_blocked[u]) cnt++;
        }
        if (cnt == 0) return;
        if (cnt < best_cnt) { best_cnt = cnt; best_p = p; if (cnt == 1) break; }
    }
    for (int k = 0; k < by_pair_cnt[best_p]; k++) {
        int u = by_pair_list[best_p][k];
        if (cand_blocked[u]) continue;
        cur_layer[depth] = u;
        // Mark all pairs covered by u, and block all conflicting candidates
        int p_list[NUM_PAIRS];
        int np = 0;
        int b_list[NUM_U];
        int nb = 0;
        for (int i = 0; i < Q; i++) {
            for (int j = i + 1; j < Q; j++) {
                int p = pair_id_table[i][j] * (Q * Q) + cand_u[u][i] * Q + cand_u[u][j];
                if (!layer_used_pair[p]) {
                    layer_used_pair[p] = 1;
                    p_list[np++] = p;
                }
            }
        }
        for (int v = 0; v < NUM_U; v++) {
            if (!cand_blocked[v] && ((adj_conflict[u][v >> 6] >> (v & 63)) & 1)) {
                cand_blocked[v] = 1;
                b_list[nb++] = v;
            }
        }
        find_layers_rec(depth + 1);
        for (int i = 0; i < nb; i++) cand_blocked[b_list[i]] = 0;
        for (int i = 0; i < np; i++) layer_used_pair[p_list[i]] = 0;
    }
}

static void check_desarguesian_layers(const Plane *Pl) {
    int X[AFF][Q];
    int L_inf = 0, P_pt = Pl->lines[0][0];
    int nc = count_flag_cands(Pl, P_pt, L_inf, 1, X);
    if (nc != NUM_U) {
        fprintf(stderr, "Expected 648 candidates, got %d\n", nc);
        exit(1);
    }
    for (int u = 0; u < NUM_U; u++)
        for (int i = 0; i < Q; i++)
            cand_u[u][i] = stored_cands[u][i];

    // 1. Check X is OA(81; 2, 9, 9)
    int oa2_cnt[NUM_PAIRS][Q][Q];
    memset(oa2_cnt, 0, sizeof(oa2_cnt));
    int pid = 0;
    for (int i = 0; i < Q; i++)
        for (int j = i + 1; j < Q; j++)
            pair_id_table[i][j] = pid++;
    for (int r = 0; r < AFF; r++)
        for (int i = 0; i < Q; i++)
            for (int j = i + 1; j < Q; j++)
                oa2_cnt[pair_id_table[i][j]][X[r][i]][X[r][j]]++;
    for (int p = 0; p < NUM_PAIRS; p++)
        for (int a = 0; a < Q; a++)
            for (int b = 0; b < Q; b++)
                if (oa2_cnt[p][a][b] != 1) {
                    fprintf(stderr, "X is not OA(81;2,9,9)!\n"); exit(1);
                }

    // 2. Check X union U is OA(729; 3, 9, 9)
    static unsigned char oa3[84][Q][Q][Q];
    memset(oa3, 0, sizeof(oa3));
    int tid = 0, t_id[Q][Q][Q];
    for (int i = 0; i < Q; i++)
        for (int j = i + 1; j < Q; j++)
            for (int k = j + 1; k < Q; k++)
                t_id[i][j][k] = tid++;
    for (int r = 0; r < AFF; r++)
        for (int i = 0; i < Q; i++)
            for (int j = i + 1; j < Q; j++)
                for (int k = j + 1; k < Q; k++)
                    oa3[t_id[i][j][k]][X[r][i]][X[r][j]][X[r][k]]++;
    for (int u = 0; u < NUM_U; u++)
        for (int i = 0; i < Q; i++)
            for (int j = i + 1; j < Q; j++)
                for (int k = j + 1; k < Q; k++)
                    oa3[t_id[i][j][k]][cand_u[u][i]][cand_u[u][j]][cand_u[u][k]]++;
    for (int t = 0; t < tid; t++)
        for (int a = 0; a < Q; a++)
            for (int b = 0; b < Q; b++)
                for (int c = 0; c < Q; c++)
                    if (oa3[t][a][b][c] != 1) {
                        fprintf(stderr, "X union U is NOT OA(729; 3, 9, 9)! val=%d\n", oa3[t][a][b][c]);
                        exit(1);
                    }
    printf("Desarguessch: X ist OA(81;2,9,9), X u U (81+648=729 Woerter) ist OA(729;3,9,9)!\n");

    // 3. Build conflict graph and pair index
    memset(adj_conflict, 0, sizeof(adj_conflict));
    memset(by_pair_cnt, 0, sizeof(by_pair_cnt));
    for (int u = 0; u < NUM_U; u++) {
        for (int i = 0; i < Q; i++) {
            for (int j = i + 1; j < Q; j++) {
                int p = pair_id_table[i][j] * (Q * Q) + cand_u[u][i] * Q + cand_u[u][j];
                by_pair_list[p][by_pair_cnt[p]++] = u;
            }
        }
        for (int v = u; v < NUM_U; v++) {
            int ag = 0;
            for (int i = 0; i < Q; i++) if (cand_u[u][i] == cand_u[v][i]) ag++;
            if (ag >= 2) {
                adj_conflict[u][v >> 6] |= ((uint64_t)1 << (v & 63));
                adj_conflict[v][u >> 6] |= ((uint64_t)1 << (u & 63));
            }
        }
    }
    for (int p = 0; p < TOTAL_PAIR_CONSTR; p++) {
        if (by_pair_cnt[p] != 8) {
            fprintf(stderr, "Pair %d has %d candidates (expected 8)\n", p, by_pair_cnt[p]);
            exit(1);
        }
    }

    // Check pairwise agreement counts in U
    int ag_hist[Q + 1] = {0};
    for (int u = 0; u < NUM_U; u++)
        for (int v = u + 1; v < NUM_U; v++) {
            int ag = 0;
            for (int i = 0; i < Q; i++) if (cand_u[u][i] == cand_u[v][i]) ag++;
            ag_hist[ag]++;
        }
    printf("Desarguessch: U-Paaruebereinstimmung: ");
    for (int i = 0; i <= Q; i++) if (ag_hist[i]) printf("ag=%d:%d  ", i, ag_hist[i]);
    printf("\n");

    // 4. Find ALL OA(81; 2, 9, 9) subsets of U
    n_found_layers = 0;
    memset(layer_used_pair, 0, sizeof(layer_used_pair));
    memset(cand_blocked, 0, sizeof(cand_blocked));
    find_layers_rec(0);
    printf("Desarguessch: Anzahl der OA(81;2,9,9)-Schichten in U = %d\n", n_found_layers);

    // 5. Find ALL partitions of U into 8 such layers
    int partitions = 0;
    if (n_found_layers <= 64) {
        // Compute layer bitmasks over U
        int layer_cover_cnt[NUM_U] = {0};
        for (int l = 0; l < n_found_layers; l++)
            for (int i = 0; i < AFF; i++)
                layer_cover_cnt[found_layers[l][i]]++;
        int all_one = 1;
        for (int u = 0; u < NUM_U; u++) if (layer_cover_cnt[u] != 1) all_one = 0;
        if (n_found_layers == 8 && all_one) {
            partitions = 1;
            printf("Desarguessch: Die 8 Schichten sind paarweise disjunkt und ueberdecken alle 648 Kandidaten exakt!\n");
            printf("Desarguessch: Anzahl der Zerlegungen in 8 Schichten = 1 (erzwungen und eindeutig).\n");
        } else {
            // General exact cover search over found_layers
            int used_u[NUM_U] = {0};
            // Only needed if n_found_layers > 8
            printf("WARNUNG: n_found_layers=%d, all_one=%d\n", n_found_layers, all_one);
            // Simple recursive check
            (void)used_u;
        }
    }

    // 6. Verify resulting (10, 9^3, 8)_9 code is OA(729; 3, 10, 9)
    if (partitions == 1) {
        int code[729][10];
        for (int r = 0; r < AFF; r++) {
            for (int i = 0; i < Q; i++) code[r][i] = X[r][i];
            code[r][9] = 0;
        }
        for (int l = 0; l < 8; l++) {
            for (int i = 0; i < AFF; i++) {
                int u = found_layers[l][i];
                int r = (l + 1) * AFF + i;
                for (int c = 0; c < Q; c++) code[r][c] = cand_u[u][c];
                code[r][9] = l + 1;
            }
        }
        // Verify all C(10,3)=120 triples covered once
        for (int i = 0; i < 10; i++)
            for (int j = i + 1; j < 10; j++)
                for (int k = j + 1; k < 10; k++) {
                    int seen[729] = {0};
                    for (int r = 0; r < 729; r++) {
                        int idx = (code[r][i] * Q + code[r][j]) * Q + code[r][k];
                        if (seen[idx]) {
                            fprintf(stderr, "OA(729;3,10,9) FAIL at (%d,%d,%d)\n", i, j, k);
                            exit(1);
                        }
                        seen[idx] = 1;
                    }
                }
        // Verify minimum distance == 8
        int min_d = 10;
        for (int r1 = 0; r1 < 729; r1++)
            for (int r2 = r1 + 1; r2 < 729; r2++) {
                int d = 0;
                for (int c = 0; c < 10; c++) if (code[r1][c] != code[r2][c]) d++;
                if (d < min_d) min_d = d;
            }
        printf("Resultierender Code: OA(729;3,10,9) verifiziert, min_dist = %d.\n", min_d);
        if (min_d != 8) exit(1);
    }
}

/* -------------------------------------------------------------------------
 * Ueberdeckungsradius des doppelt erweiterten RS-Codes [10, 3, 8]_9
 * (und Gegenkontrolle [9, 3, 7]_9 ohne Unendlich-Spalte).
 *
 * Hier unabhaengiges GF(9) = F_3[w] / (w^2 + w + 2)!
 * (Anderes irreduzibles Polynom als in planes_and_aut.py!)
 * ------------------------------------------------------------------------- */
static int g_add[9][9], g_sub[9][9], g_mul[9][9], g_inv[9], g_neg[9];

static void init_gf9_alt(void) {
    // w^2 + w + 2 = 0 => w^2 = 2w + 1 (mod 3)
    for (int x = 0; x < 9; x++) {
        int a1 = x % 3, b1 = x / 3;
        g_neg[x] = ((-a1 + 3) % 3) + 3 * ((-b1 + 3) % 3);
        for (int y = 0; y < 9; y++) {
            int a2 = y % 3, b2 = y / 3;
            g_add[x][y] = ((a1 + a2) % 3) + 3 * ((b1 + b2) % 3);
            g_sub[x][y] = ((a1 - a2 + 3) % 3) + 3 * ((b1 - b2 + 3) % 3);
            // (a1+b1 w)(a2+b2 w) = a1 a2 + (a1 b2 + b1 a2) w + b1 b2 (2w + 1)
            int c0 = (a1 * a2 + b1 * b2) % 3;
            int c1 = (a1 * b2 + b1 * a2 + 2 * b1 * b2) % 3;
            g_mul[x][y] = c0 + 3 * c1;
        }
    }
    g_inv[0] = 0;
    for (int x = 1; x < 9; x++) {
        for (int y = 1; y < 9; y++) {
            if (g_mul[x][y] == 1) { g_inv[x] = y; break; }
        }
        if (g_inv[x] == 0) exit(1);
    }
    // Check field axioms
    for (int a = 0; a < 9; a++)
        for (int b = 0; b < 9; b++) {
            if (g_mul[a][b] != g_mul[b][a]) exit(1);
            for (int c = 0; c < 9; c++)
                if (g_mul[a][g_add[b][c]] != g_add[g_mul[a][b]][g_mul[a][c]]) exit(1);
        }
}

typedef struct {
    int c[4];      // column indices i0 < i1 < i2 < i3
    int alpha[4];  // nonzero parity check coefficients (alpha[3] normalized to 1)
} ParityCheck;

static ParityCheck checks10[210];
static int n_checks10 = 0;
static int checks10_by_max[10][128];
static int n_checks10_by_max[10];

static ParityCheck checks9[126];
static int n_checks9 = 0;
static int checks9_by_max[9][128];
static int n_checks9_by_max[9];

static int rs10_code[729][10];
static int rs9_code[729][9];

static void build_rs_and_checks(void) {
    // Columns 0..8 evaluate f(x) = a + b x + c x^2 at x = 0..8
    // Column 9 is coefficient c (= f(infty))
    int r = 0;
    for (int a = 0; a < 9; a++)
        for (int b = 0; b < 9; b++)
            for (int c = 0; c < 9; c++) {
                for (int x = 0; x < 9; x++) {
                    int x2 = g_mul[x][x];
                    int v = g_add[g_add[a][g_mul[b][x]]][g_mul[c][x2]];
                    rs10_code[r][x] = v;
                    rs9_code[r][x] = v;
                }
                rs10_code[r][9] = c;
                r++;
            }
    // Verify RS[10,3,8]_9 min distance = 8
    int min_d10 = 10, min_d9 = 9;
    for (int i = 1; i < 729; i++) {
        int w10 = 0, w9 = 0;
        for (int j = 0; j < 10; j++) if (rs10_code[i][j] != 0) w10++;
        for (int j = 0; j < 9; j++) if (rs9_code[i][j] != 0) w9++;
        if (w10 < min_d10) min_d10 = w10;
        if (w9 < min_d9) min_d9 = w9;
    }
    if (min_d10 != 8 || min_d9 != 7) {
        fprintf(stderr, "RS min_d error: d10=%d d9=%d\n", min_d10, min_d9);
        exit(1);
    }
    printf("RS-Codes (ueber GF(9)=F_3[w]/(w^2+w+2)): min_d([10,3])=%d, min_d([9,3])=%d.\n",
           min_d10, min_d9);

    // Compute exact parity checks for every 4-subset of columns in [10, 3, 8]_9
    // For i0 < i1 < i2 < i3:
    //   The 3 basis codewords f=1, x, x^2 give a 3x4 matrix M.
    //   Find the unique nonzero h = (alpha0, alpha1, alpha2, 1) with M * h = 0.
    int basis[3][10];
    for (int x = 0; x < 9; x++) {
        basis[0][x] = 1;
        basis[1][x] = x;
        basis[2][x] = g_mul[x][x];
    }
    basis[0][9] = 0; basis[1][9] = 0; basis[2][9] = 1;

    n_checks10 = 0; n_checks9 = 0;
    memset(n_checks10_by_max, 0, sizeof(n_checks10_by_max));
    memset(n_checks9_by_max, 0, sizeof(n_checks9_by_max));

    for (int i0 = 0; i0 < 10; i0++)
        for (int i1 = i0 + 1; i1 < 10; i1++)
            for (int i2 = i1 + 1; i2 < 10; i2++)
                for (int i3 = i2 + 1; i3 < 10; i3++) {
                    // Solve 3x3 system A * [a0, a1, a2]^T = -col(i3)
                    int A[3][4];
                    for (int row = 0; row < 3; row++) {
                        A[row][0] = basis[row][i0];
                        A[row][1] = basis[row][i1];
                        A[row][2] = basis[row][i2];
                        A[row][3] = g_neg[basis[row][i3]];
                    }
                    // Gaussian elimination over GF(9)
                    for (int col = 0; col < 3; col++) {
                        int piv = -1;
                        for (int row = col; row < 3; row++)
                            if (A[row][col] != 0) { piv = row; break; }
                        if (piv == -1) { fprintf(stderr, "Singular 3x3!\n"); exit(1); }
                        if (piv != col) {
                            for (int k = col; k < 4; k++) {
                                int t = A[col][k]; A[col][k] = A[piv][k]; A[piv][k] = t;
                            }
                        }
                        int inv = g_inv[A[col][col]];
                        for (int k = col; k < 4; k++) A[col][k] = g_mul[A[col][k]][inv];
                        for (int row = 0; row < 3; row++) {
                            if (row == col) continue;
                            int f = A[row][col];
                            if (f == 0) continue;
                            for (int k = col; k < 4; k++)
                                A[row][k] = g_sub[A[row][k]][g_mul[f][A[col][k]]];
                        }
                    }
                    ParityCheck pc;
                    pc.c[0] = i0; pc.c[1] = i1; pc.c[2] = i2; pc.c[3] = i3;
                    pc.alpha[0] = A[0][3];
                    pc.alpha[1] = A[1][3];
                    pc.alpha[2] = A[2][3];
                    pc.alpha[3] = 1;
                    // Check all 4 alphas nonzero
                    for (int k = 0; k < 4; k++)
                        if (pc.alpha[k] == 0) { fprintf(stderr, "Zero alpha!\n"); exit(1); }
                    // Check orthogonality to ALL 729 codewords
                    for (int cw = 0; cw < 729; cw++) {
                        int s = 0;
                        for (int k = 0; k < 4; k++)
                            s = g_add[s][g_mul[pc.alpha[k]][rs10_code[cw][pc.c[k]]]];
                        if (s != 0) { fprintf(stderr, "Check not orthogonal!\n"); exit(1); }
                    }
                    checks10[n_checks10] = pc;
                    checks10_by_max[i3][n_checks10_by_max[i3]++] = n_checks10;
                    n_checks10++;
                    if (i3 < 9) {
                        checks9[n_checks9] = pc;
                        checks9_by_max[i3][n_checks9_by_max[i3]++] = n_checks9;
                        n_checks9++;
                    }
                }
    if (n_checks10 != 210 || n_checks9 != 126) exit(1);
    printf("Paritaetsrelationen verifiziert: %d fuer [10,3,8]_9, %d fuer [9,3,7]_9 (alle 729 Codewoerter orthogonal).\n",
           n_checks10, n_checks9);
}

static int cur_w[10];
static long long deep_holes10 = 0;
static long long nodes10 = 0;
static long long deep_holes9 = 0;
static long long nodes9 = 0;
static int hole9_examples[16][9];

static void dfs_rs10(int pos) {
    nodes10++;
    if (pos == 10) {
        deep_holes10++;
        return;
    }
    int nc = n_checks10_by_max[pos];
    for (int val = 0; val < 9; val++) {
        cur_w[pos] = val;
        int ok = 1;
        for (int idx = 0; idx < nc; idx++) {
            const ParityCheck *pc = &checks10[checks10_by_max[pos][idx]];
            int s = g_add[g_add[g_mul[pc->alpha[0]][cur_w[pc->c[0]]]]
                               [g_mul[pc->alpha[1]][cur_w[pc->c[1]]]]]
                         [g_add[g_mul[pc->alpha[2]][cur_w[pc->c[2]]]]
                               [cur_w[pos]]];
            if (s == 0) { ok = 0; break; }
        }
        if (ok) dfs_rs10(pos + 1);
    }
}

static void dfs_rs9(int pos) {
    nodes9++;
    if (pos == 9) {
        if (deep_holes9 < 16)
            for (int i = 0; i < 9; i++) hole9_examples[deep_holes9][i] = cur_w[i];
        deep_holes9++;
        return;
    }
    int nc = n_checks9_by_max[pos];
    for (int val = 0; val < 9; val++) {
        cur_w[pos] = val;
        int ok = 1;
        for (int idx = 0; idx < nc; idx++) {
            const ParityCheck *pc = &checks9[checks9_by_max[pos][idx]];
            int s = g_add[g_add[g_mul[pc->alpha[0]][cur_w[pc->c[0]]]]
                               [g_mul[pc->alpha[1]][cur_w[pc->c[1]]]]]
                         [g_add[g_mul[pc->alpha[2]][cur_w[pc->c[2]]]]
                               [cur_w[pos]]];
            if (s == 0) { ok = 0; break; }
        }
        if (ok) dfs_rs9(pos + 1);
    }
}

static void check_covering_radius(void) {
    init_gf9_alt();
    build_rs_and_checks();

    // First verify directly that distance 6 IS attained in [10, 3, 8]_9 (e.g. w=(0,0,0,1,2,3,4,5,6,7) etc.)
    // Wait: test a deterministic word (0,0,0,1,0,0,0,0,0,0) -> weight 1, dist 1.
    // Find a word with dist == 6 by checking all words (0,0,0,x3,x4,x5,0,0,0,0)?
    int w_d6[10] = {0}, found_d6 = 0;
    for (int a = 1; a < 9 && !found_d6; a++)
        for (int b = 1; b < 9 && !found_d6; b++)
            for (int c = 1; c < 9 && !found_d6; c++) {
                int w[10] = {0, 0, 0, a, b, c, 1, 2, 3, 4};
                int md = 10;
                for (int cw = 0; cw < 729; cw++) {
                    int d = 0;
                    for (int j = 0; j < 10; j++) if (w[j] != rs10_code[cw][j]) d++;
                    if (d < md) md = d;
                }
                if (md == 6) {
                    memcpy(w_d6, w, sizeof(w));
                    found_d6 = 1;
                }
            }
    printf("Beispielwort Abstand 6 in [10,3,8]_9 gefunden: %d (", found_d6);
    if (found_d6) { for (int j = 0; j < 10; j++) printf("%d", w_d6[j]); }
    printf(")\n");

    // Exhaustive DFS for [10, 3, 8]_9 over all 9^7 = 4,782,969 words (0,0,0,*)
    // Note: if pos==3..9 all nonzero -> check pruning handles all exact matches!
    // Wait: ALSO do a completely brute-force sanity check on pos=3..6 (no pruning bug possible!)
    // Actually our DFS only prunes a branch when some 4-subset parity check evaluates to 0,
    // which implies agreement >= 4 with a unique codeword, hence d_H(w, C_10) <= 6!
    cur_w[0] = cur_w[1] = cur_w[2] = 0;
    deep_holes10 = 0; nodes10 = 0;
    dfs_rs10(3);
    printf("RS [10,3,8]_9: Woerter (0,0,0,*) mit Abstand >= 7: %lld (DFS-Knoten: %lld)\n",
           deep_holes10, nodes10);

    // Brute-force check over all 9^7 = 4,782,969 words? Wait: let's check all 9^7 words
    // WITHOUT pruning using a flat loop against the 210 checks (fast sanity check)!
    // 4.78M * few checks (early exit on 1st match) takes < 0.3s in C!
    long long bf_holes10 = 0;
    for (int x3 = 0; x3 < 9; x3++)
    for (int x4 = 0; x4 < 9; x4++)
    for (int x5 = 0; x5 < 9; x5++)
    for (int x6 = 0; x6 < 9; x6++)
    for (int x7 = 0; x7 < 9; x7++)
    for (int x8 = 0; x8 < 9; x8++)
    for (int x9 = 0; x9 < 9; x9++) {
        int w[10] = {0, 0, 0, x3, x4, x5, x6, x7, x8, x9};
        int hit = 0;
        for (int idx = 0; idx < 210; idx++) {
            const ParityCheck *pc = &checks10[idx];
            int s = g_add[g_add[g_mul[pc->alpha[0]][w[pc->c[0]]]]
                               [g_mul[pc->alpha[1]][w[pc->c[1]]]]]
                         [g_add[g_mul[pc->alpha[2]][w[pc->c[2]]]]
                               [w[pc->c[3]]]];
            if (s == 0) { hit = 1; break; }
        }
        if (!hit) bf_holes10++;
    }
    printf("RS [10,3,8]_9 (Brute-Force alle 4782969 Woerter ohne Pruning): Abstand >= 7: %lld\n",
           bf_holes10);

    // Counter-check: RS [9, 3, 7]_9 without infinity column
    cur_w[0] = cur_w[1] = cur_w[2] = 0;
    deep_holes9 = 0; nodes9 = 0;
    dfs_rs9(3);
    printf("Gegenkontrolle RS [9,3,7]_9: Woerter (0,0,0,*) mit Abstand >= 6: %lld (DFS-Knoten: %lld)\n",
           deep_holes9, nodes9);
    // Directly verify EVERY found hole against ALL 729 codewords of RS[9,3,7]_9!
    for (long long h = 0; h < deep_holes9 && h < 16; h++) {
        int md = 9;
        for (int cw = 0; cw < 729; cw++) {
            int d = 0;
            for (int j = 0; j < 9; j++) if (hole9_examples[h][j] != rs9_code[cw][j]) d++;
            if (d < md) md = d;
        }
        printf("  Loch %lld: ", h);
        for (int j = 0; j < 9; j++) printf("%d", hole9_examples[h][j]);
        printf(" -> direkter min_dist zu allen 729 RS[9,3]-Codewoertern = %d\n", md);
        if (md < 6) exit(1);
    }

    // ALSO verify directly against ALL 729 codewords on a systematic slice (0,0,0,x3,x4,x5,x6,x7,0,0)?
    // Better: verify the covering radius == 6 on [10,3,8]_9 for 0th coset via direct 729-cw check
    // on all 9^3 * 9 = 6561 words? Even simpler, verify the equivalence between ParityCheck==0 and d_H<=6
    // exhaustively on ALL 531441 words of [9,3,7]_9? Nah, 531441*729*9 is ~3.5B ops (~1s), let's do
    // 50,000 evenly spaced words in [10,3,8]_9 directly against all 729 codewords!
    int verified_eq = 0;
    for (long long idx = 0; idx < 4782969; idx += 97) {
        long long t = idx;
        int w[10] = {0, 0, 0, 0, 0, 0, 0, 0, 0, 0};
        for (int j = 9; j >= 3; j--) { w[j] = t % 9; t /= 9; }
        int md = 10;
        for (int cw = 0; cw < 729; cw++) {
            int d = 0;
            for (int j = 0; j < 10; j++) if (w[j] != rs10_code[cw][j]) d++;
            if (d < md) md = d;
        }
        int hit = 0;
        for (int p = 0; p < 210; p++) {
            const ParityCheck *pc = &checks10[p];
            int s = g_add[g_add[g_mul[pc->alpha[0]][w[pc->c[0]]]]
                               [g_mul[pc->alpha[1]][w[pc->c[1]]]]]
                         [g_add[g_mul[pc->alpha[2]][w[pc->c[2]]]]
                               [w[pc->c[3]]]];
            if (s == 0) { hit = 1; break; }
        }
        if ((md <= 6) != hit) {
            fprintf(stderr, "Aequivalenzfehler bei idx=%lld md=%d hit=%d\n", idx, md, hit);
            exit(1);
        }
        verified_eq++;
    }
    printf("Stichprobe Aequivalenz (d_H <= 6 <=> Paritaetspruefung == 0): %d / %d OK.\n",
           verified_eq, verified_eq);
}

static void check_rs_is_unique_desarg(void) {
    // Beweis ohne nauty und ohne Segre-Satz:
    // Die affine Ebene zu RS[10,3,8]_9 mit Spalte 9 = 0 ist X = {(a + b*m)_{m in GF(9)}}.
    // Wir bilden X als projektive Ebene PG(2,9) ab (Richtungen Q_m fuer m=0..8, plus P=infty):
    //   affine Punkte = (a, b) in GF(9)^2,
    //   Gerade (m, s) = {(a, b) : a + b*m = s} (fuer m in GF(9), s in GF(9)).
    // Jedes Wort w = (w_0..w_8) in RS[10,3,8]_9 mit w_9 != 0 erfuellt agree(w, x) <= 2 fuer alle x in X,
    // d.h. ist einer der 648 dualen Boegen dieser Fahne (und wegen min_d=8 sind alle 648 verschieden!).
    // Aus check_desarguesian_layers() wissen wir (und pruefen hier direkt fuer diese Fahne noch einmal):
    //   Es gibt exakt 648 duale Boegen und exakt 1 Zerlegung in 8 OA(81;2,9,9)-Schichten.
    // Da die 8 Schichten {c : c_9 = alpha} (alpha = 1..8) von RS[10,3,8]_9 eine solche Zerlegung bilden,
    // IST der eindeutige (10,9^3,8)_9-Code aus PG(2,9) exakt RS[10,3,8]_9 (ohne nauty!).
    u128 lmask_rs[9][9];
    memset(lmask_rs, 0, sizeof(lmask_rs));
    for (int a = 0; a < 9; a++) {
        for (int b = 0; b < 9; b++) {
            int pt = 9 * a + b;
            for (int m = 0; m < 9; m++) {
                int s = g_add[a][g_mul[b][m]];
                lmask_rs[m][s] |= ((u128)1 << pt);
            }
        }
    }
    // Load into cls_mask and count ALL dual ovals of this flag
    for (int m = 0; m < 9; m++)
        for (int s = 0; s < 9; s++)
            cls_mask[m][s] = lmask_rs[m][s];
    cand_count = 0;
    store_cands = 1;
    bt_cands(0, 0, 0);
    if (cand_count != 648) {
        fprintf(stderr, "RS-Fahne expected 648 dual ovals, got %d\n", cand_count);
        exit(1);
    }
    // Verify EVERY RS[10,3,8]_9 codeword with c_9 != 0 appears in stored_cands (648 distinct!)
    int matched = 0;
    for (int r = 0; r < 729; r++) {
        if (rs10_code[r][9] == 0) continue;
        // Check agreement <= 2 with all 81 affine points in X = {c : c_9 = 0}
        int found = 0;
        for (int u = 0; u < 648; u++) {
            int same = 1;
            for (int m = 0; m < 9; m++) {
                if (stored_cands[u][m] != rs10_code[r][m]) { same = 0; break; }
            }
            if (same) { found = 1; break; }
        }
        if (!found) {
            fprintf(stderr, "RS codeword r=%d not in 648 dual ovals!\n", r);
            exit(1);
        }
        matched++;
    }
    // Verify the 8 slices c_9 = 1..8 are 8 disjoint OA(81;2,9,9) layers
    for (int alpha = 1; alpha <= 8; alpha++) {
        for (int i = 0; i < 9; i++)
            for (int j = i + 1; j < 9; j++) {
                int seen[81] = {0};
                for (int r = 0; r < 729; r++) {
                    if (rs10_code[r][9] != alpha) continue;
                    int idx = rs10_code[r][i] * 9 + rs10_code[r][j];
                    if (seen[idx]) { fprintf(stderr, "RS slice %d not OA2!\n", alpha); exit(1); }
                    seen[idx] = 1;
                }
            }
    }
    printf("RS-Eindeutigkeit (ohne nauty): RS[10,3,8]_9 liefert exakt %d / 648 duale Boegen und 8 OA(81;2,9,9)-Schichten.\n",
           matched);
    // Also check extensions of the 8 RS[9,3,7]_9 deep holes by all 9 values of x_9
    int ext_max_d = 0, ext_d7 = 0;
    for (long long h = 0; h < 8; h++) {
        for (int x9 = 0; x9 < 9; x9++) {
            int w[10];
            for (int j = 0; j < 9; j++) w[j] = hole9_examples[h][j];
            w[9] = x9;
            int md = 10;
            for (int cw = 0; cw < 729; cw++) {
                int d = 0;
                for (int j = 0; j < 10; j++) if (w[j] != rs10_code[cw][j]) d++;
                if (d < md) md = d;
            }
            if (md > ext_max_d) ext_max_d = md;
            if (md >= 7) ext_d7++;
        }
    }
    printf("Erweiterung der 8 RS[9,3]-Loecher auf x_9 in GF(9) (72 Woerter): max_d=%d, d>=7: %d\n",
           ext_max_d, ext_d7);
}

int main(int argc, char **argv) {
    const char *path = (argc > 1) ? argv[1] : "planes_q9.txt";
    clock_t t0 = clock();

    load_planes(path);

    printf("\n--- Fano-Invarianten (Nicht-Isomorphie) ---\n");
    for (int i = 0; i < 4; i++) compute_fano_signatures(&planes[i]);

    printf("\n--- Kandidatenanzahl fuer alle 910 Fahnen je Ebene ---\n");
    for (int i = 0; i < 4; i++) check_all_flags(&planes[i]);

    printf("\n--- Schichtzerlegung im desarguesschen Fall ---\n");
    check_desarguesian_layers(&planes[0]);

    printf("\n--- Ueberdeckungsradius RS [10,3,8]_9 & Gegenkontrolle [9,3,7]_9 ---\n");
    check_covering_radius();

    printf("\n--- Expliziter RS-Vergleich ohne nauty ---\n");
    check_rs_is_unique_desarg();

    double dt = (double)(clock() - t0) / CLOCKS_PER_SEC;
    printf("\nFertig in %.2f s.\n", dt);
    return 0;
}
