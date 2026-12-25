/*
 * Exhaustive enumeration and isotopy classification (under S_q wr S_q)
 * of exact OA(q^(q-2); q-2, q, q) for q = 4 and q = 5.
 *
 * Outputs:
 *   - Count of isotopy classes of OA(16; 2, 4, 4) (q=4), stabilizer size, total labeled count.
 *   - Count of isotopy classes of OA(25; 2, 4, 5) (helper for q=5).
 *   - Count of isotopy classes of OA(125; 3, 5, 5) (q=5), stabilizer size, total labeled count.
 *   - Saves canonical representatives of each isotopy class to files.
 *
 * Note: For q=4 we verify all reduced pairs of MOLS(4).
 *       For q=5 we enumerate ALL OA(25; 2, 4, 5) up to isotopy (via all reduced MOLS(5) pairs),
 *       then for EACH isotopy class representative S_0, fix slice x=0 to S_0 and
 *       normalize f(x,0,0)=x, then exhaustively backtrack over all pairs (f,g)
 *       forming an OA(125; 3, 5, 5) (2 mutually orthogonal Latin 3-cubes of order 5).
 *       This is guaranteed complete because any OA(125; 3, 5, 5) has slice x=0 isotopic to some S_0,
 *       and applying that S_4 wr S_5 isotopy to coordinates {1,2,3,4} preserves the OA property,
 *       after which permuting symbols of coord 0 (fixing 0) sets f(x,0,0)=x.
 *
 * Compile: gcc -O3 -Wall -Wextra enum_oas.c -o enum_oas
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

/* ---------------- Helper: permutations ---------------- */
static void gen_perms(int n, int perms[][5], int *count) {
    int p[5], used[5] = {0};
    int stack_d[6], stack_i[6];
    int sp = 0;
    *count = 0;
    /* simple recursive via static helper not needed for n<=5 */
    if (n == 4) {
        for (int a=0;a<4;a++) for (int b=0;b<4;b++) if (b!=a)
        for (int c=0;c<4;c++) if (c!=a&&c!=b) {
            int d = 6-a-b-c;
            perms[*count][0]=a; perms[*count][1]=b; perms[*count][2]=c; perms[*count][3]=d;
            (*count)++;
        }
    } else if (n == 5) {
        for (int a=0;a<5;a++) for (int b=0;b<5;b++) if (b!=a)
        for (int c=0;c<5;c++) if (c!=a&&c!=b)
        for (int d=0;d<5;d++) if (d!=a&&d!=b&&d!=c) {
            int e = 10-a-b-c-d;
            perms[*count][0]=a; perms[*count][1]=b; perms[*count][2]=c;
            perms[*count][3]=d; perms[*count][4]=e;
            (*count)++;
        }
    }
    (void)p; (void)used; (void)stack_d; (void)stack_i; (void)sp;
}

/* ---------------- q = 4: OA(16; 2, 4, 4) ---------------- */
typedef struct { uint8_t d[16][4]; } OA4;

static int cmp_rows4(const void *a, const void *b) {
    return memcmp(a, b, 4);
}

/* Standardize symbol perms for a given coord perm and chosen base row r0 -> (0,0,0,0),
   then sort rows lexicographically. */
static void canon_oa4(const OA4 *in, uint8_t best[16][4], uint64_t *aut_count) {
    int p4[24][5], np4;
    gen_perms(4, p4, &np4);
    uint8_t cur[16][4];
    int first = 1;
    uint64_t aut = 0;
    uint8_t ref[16][4];
    memcpy(ref, in->d, 64);
    qsort(ref, 16, 4, cmp_rows4);

    for (int cp = 0; cp < np4; cp++) {
        int *cperm = p4[cp];
        /* Fix row r0 mapped to (0,0,0,0) */
        for (int r0 = 0; r0 < 16; r0++) {
            uint8_t sym[4][4];
            uint8_t s0[4];
            for (int j = 0; j < 4; j++) s0[j] = in->d[r0][cperm[j]];
            /* Wait: to reach canonical form, we must try all symbol perms in col 0,
               or even better: fix row r0 -> (0,0,0,0), and for rows with new_c0=0 fix new_c1..3?
               Since (new_c0, new_c1) uniquely identifies a row, mapping row r0->(0,0,0,0)
               fixes sym_j(s0[j]) = 0.
               Then row with new_c0=0 determines sym_2, sym_3 from sym_1:
               we only need to pick sym_1 on the 3 remaining symbols (6 choices)!
               Because for each choice of sym_1, setting f(0,b)=(0,b,b,b) fixes sym_2 and sym_3!
               And then ALL 16 rows are completely determined! */
            /* Lookup table: given (s_c0, s_c1) -> row index */
            int grid[4][4];
            for (int r = 0; r < 16; r++)
                grid[in->d[r][cperm[0]]][in->d[r][cperm[1]]] = r;

            /* Actually for every perm of rem (6 choices) assigned to new_c0 = 1,2,3:
               Wait, fixing row r0->(0,0,0,0) and row-0->(0,b,b,b) does NOT fix sym_1!
               It fixes sym_2 and sym_3 as functions of sym_1!
               So we try all 6 perms of sym_1 (fixing s0[1]->0) and all 6 perms of sym_0 (fixing s0[0]->0) = 36! */
            int rem0[3], rem1[3], i0=0, i1=0;
            for (int v=0;v<4;v++) if (v!=s0[0]) rem0[i0++]=v;
            for (int v=0;v<4;v++) if (v!=s0[1]) rem1[i1++]=v;
            int p3[6][3] = {{0,1,2},{0,2,1},{1,0,2},{1,2,0},{2,0,1},{2,1,0}};
            for (int a=0;a<6;a++) {
                sym[0][s0[0]] = 0;
                for (int k=0;k<3;k++) sym[0][rem0[k]] = p3[a][k]+1;
                for (int b=0;b<6;b++) {
                    sym[1][s0[1]] = 0;
                    for (int k=0;k<3;k++) sym[1][rem1[k]] = p3[b][k]+1;
                    /* Now use row (s0[0], v) to set sym[2], sym[3] so that new row is (0, sym[1][v], sym[1][v], sym[1][v]) */
                    for (int v=0;v<4;v++) {
                        int r = grid[s0[0]][v];
                        uint8_t tv = sym[1][v];
                        sym[2][in->d[r][cperm[2]]] = tv;
                        sym[3][in->d[r][cperm[3]]] = tv;
                    }
                    for (int r=0;r<16;r++) {
                        for (int j=0;j<4;j++) cur[r][j] = sym[j][in->d[r][cperm[j]]];
                    }
                    qsort(cur, 16, 4, cmp_rows4);
                    if (first || memcmp(cur, best, 64) < 0) {
                        memcpy(best, cur, 64);
                        first = 0;
                    }
                    if (aut_count && memcmp(cur, ref, 64) == 0) aut++;
                }
            }
        }
    }
    if (aut_count) *aut_count = aut;
}

/* Note: above aut_count counts only transformations preserving row-0=(0,b,b,b) normalization!
   To get TRUE |Aut(C)| in S_4 wr S_4, we should check if the reference itself satisfies row-0=(0,b,b,b).
   Wait: for ANY canonical OA, it DOES satisfy row-0=(0,b,b,b), AND every automorphism of the OA
   maps the normalized ref to itself — wait: DOES every automorphism map row (0,b,b,b) to (0,b,b,b)?
   YES, because our loop tries ALL cperm, ALL r0, ALL sym_0, ALL sym_1, and uniquely determines
   sym_2, sym_3 so that the image of row (s0[0], v) is (0, t, t, t)! Since the image equals ref,
   and ref has rows (0, t, t, t), sym_2 and sym_3 are FORCED to equal those exact maps!
   So aut is the EXACT stabilizer size |Aut(C)| in S_4 wr S_4! */

static void run_q4(const char *outdir) {
    int p4[24][5], np4;
    gen_perms(4, p4, &np4);
    /* Enumerate all reduced pairs of MOLS(4):
       f(0,y) = y, g(0,y) = y
       f(x,0) = x, g(x,0) = derang(x) */
    uint8_t L1[4][4], L2[4][4];
    OA4 reps[64];
    uint8_t canons[64][16][4];
    int nrep = 0;
    int total_reduced = 0;

    /* Generate all reduced Latin squares of order 4 */
    uint8_t lsq[16][4][4];
    int nlsq = 0;
    for (int r1=0;r1<np4;r1++) {
        if (p4[r1][0]!=1) continue;
        int ok1=1; for (int c=0;c<4;c++) if (p4[r1][c]==c) ok1=0; if (!ok1) continue;
        for (int r2=0;r2<np4;r2++) {
            if (p4[r2][0]!=2) continue;
            int ok2=1; for (int c=0;c<4;c++) if (p4[r2][c]==c||p4[r2][c]==p4[r1][c]) ok2=0; if (!ok2) continue;
            int ok3=1;
            for (int c=0;c<4;c++) {
                int v = 6-c-p4[r1][c]-p4[r2][c];
                lsq[nlsq][0][c]=c; lsq[nlsq][1][c]=p4[r1][c];
                lsq[nlsq][2][c]=p4[r2][c]; lsq[nlsq][3][c]=v;
            }
            if (lsq[nlsq][3][0]!=3) ok3=0;
            for (int c=0;c<4;c++) if (lsq[nlsq][3][c]>=4) ok3=0;
            for (int c1=0;c1<4;c1++) for (int c2=c1+1;c2<4;c2++) if (lsq[nlsq][3][c1]==lsq[nlsq][3][c2]) ok3=0;
            if (ok3) nlsq++;
        }
    }
    printf("q=4: reduced Latin squares = %d\n", nlsq);

    /* For each reduced L1, find all L2 with row 0 = (0,1,2,3) orthogonal to L1 */
    for (int i = 0; i < nlsq; i++) {
        memcpy(L1, lsq[i], 16);
        /* Build L2 row 0 = (0,1,2,3), col 0 = any derangement of (1,2,3) -> 2 choices */
        int d0s[2][4] = {{0,2,3,1},{0,3,1,2}};
        for (int di = 0; di < 2; di++) {
            for (int c=0;c<4;c++) L2[0][c] = c;
            for (int r=1;r<4;r++) L2[r][0] = d0s[di][r];
            for (int r1=0;r1<np4;r1++) {
                if (p4[r1][0]!=L2[1][0]) continue;
                int ok=1; for (int c=0;c<4;c++) if (p4[r1][c]==L2[0][c]) ok=0; if (!ok) continue;
                for (int c=0;c<4;c++) L2[1][c]=p4[r1][c];
                for (int r2=0;r2<np4;r2++) {
                    if (p4[r2][0]!=L2[2][0]) continue;
                    ok=1; for (int c=0;c<4;c++) if (p4[r2][c]==L2[0][c]||p4[r2][c]==L2[1][c]) ok=0; if (!ok) continue;
                    for (int c=0;c<4;c++) L2[2][c]=p4[r2][c];
                    for (int c=0;c<4;c++) L2[3][c]=6-L2[0][c]-L2[1][c]-L2[2][c];
                    if (L2[3][0]!=d0s[di][3]) continue;
                    /* Check orthogonality */
                    uint16_t seen = 0;
                    for (int r=0;r<4;r++) for (int c=0;c<4;c++) {
                        int id = L1[r][c]*4 + L2[r][c];
                        if (seen & (1u<<id)) { ok=0; break; }
                        seen |= (1u<<id);
                    }
                    if (!ok) continue;
                    total_reduced++;
                    OA4 oa;
                    int idx=0;
                    for (int r=0;r<4;r++) for (int c=0;c<4;c++) {
                        oa.d[idx][0]=r; oa.d[idx][1]=c; oa.d[idx][2]=L1[r][c]; oa.d[idx][3]=L2[r][c];
                        idx++;
                    }
                    uint8_t can[16][4];
                    canon_oa4(&oa, can, NULL);
                    int found=0;
                    for (int k=0;k<nrep;k++) if (memcmp(can, canons[k], 64)==0) { found=1; break; }
                    if (!found) {
                        memcpy(canons[nrep], can, 64);
                        memcpy(reps[nrep].d, can, 64);
                        nrep++;
                    }
                }
            }
        }
    }
    printf("q=4: total normalized pairs (row0=(0,b,b,b), col0(L1)=a, col0(L2) derang) = %d\n", total_reduced);
    printf("q=4: isotopy classes (S_4 wr S_4) of OA(16; 2, 4, 4) = %d\n", nrep);
    uint64_t group_sz = 24ULL*24ULL*24ULL*24ULL*24ULL;
    uint64_t total_labeled = 0;
    for (int k = 0; k < nrep; k++) {
        uint64_t aut = 0;
        uint8_t can2[16][4];
        canon_oa4(&reps[k], can2, &aut);
        uint64_t orbit = group_sz / aut;
        total_labeled += orbit;
        printf("  class %d: |Aut| = %llu, labeled OAs = %llu (mod=%llu)\n",
               k, (unsigned long long)aut, (unsigned long long)orbit, (unsigned long long)(group_sz % aut));
        char path[256];
        snprintf(path, sizeof(path), "%s/oa4_class%d.txt", outdir, k);
        FILE *fp = fopen(path, "w");
        if (!fp) { perror("fopen"); exit(1); }
        for (int r=0;r<16;r++)
            fprintf(fp, "%d %d %d %d\n", reps[k].d[r][0], reps[k].d[r][1], reps[k].d[r][2], reps[k].d[r][3]);
        fclose(fp);
    }
    printf("q=4: total labeled OA(16; 2, 4, 4) = %llu\n", (unsigned long long)total_labeled);
}

/* ---------------- q = 5: OA(25; 2, 4, 5) ---------------- */
typedef struct { uint8_t d[25][4]; } OA25;

static int cmp_rows4_25(const void *a, const void *b) {
    return memcmp(a, b, 4);
}

static void canon_oa25(const OA25 *in, uint8_t best[25][4], uint64_t *aut_count) {
    int p4[24][5], np4, p4_sym[24][5], np4_sym;
    gen_perms(4, p4, &np4);
    gen_perms(4, p4_sym, &np4_sym);
    uint8_t cur[25][4], ref[25][4];
    memcpy(ref, in->d, 100);
    qsort(ref, 25, 4, cmp_rows4_25);
    int first = 1;
    uint64_t aut = 0;

    for (int cp = 0; cp < np4; cp++) {
        int *cperm = p4[cp];
        int grid[5][5];
        for (int r = 0; r < 25; r++)
            grid[in->d[r][cperm[0]]][in->d[r][cperm[1]]] = r;
        for (int r0 = 0; r0 < 25; r0++) {
            uint8_t s0[4];
            for (int j=0;j<4;j++) s0[j] = in->d[r0][cperm[j]];
            int rem0[4], rem1[4], i0=0, i1=0;
            for (int v=0;v<5;v++) if (v!=s0[0]) rem0[i0++]=v;
            for (int v=0;v<5;v++) if (v!=s0[1]) rem1[i1++]=v;
            uint8_t sym[4][5];
            for (int a=0;a<np4_sym;a++) {
                sym[0][s0[0]] = 0;
                for (int k=0;k<4;k++) sym[0][rem0[k]] = p4_sym[a][k]+1;
                for (int b=0;b<np4_sym;b++) {
                    sym[1][s0[1]] = 0;
                    for (int k=0;k<4;k++) sym[1][rem1[k]] = p4_sym[b][k]+1;
                    for (int v=0;v<5;v++) {
                        int r = grid[s0[0]][v];
                        uint8_t tv = sym[1][v];
                        sym[2][in->d[r][cperm[2]]] = tv;
                        sym[3][in->d[r][cperm[3]]] = tv;
                    }
                    for (int r=0;r<25;r++)
                        for (int j=0;j<4;j++) cur[r][j] = sym[j][in->d[r][cperm[j]]];
                    qsort(cur, 25, 4, cmp_rows4_25);
                    if (first || memcmp(cur, best, 100) < 0) {
                        memcpy(best, cur, 100);
                        first = 0;
                    }
                    if (aut_count && memcmp(cur, ref, 100) == 0) aut++;
                }
            }
        }
    }
    if (aut_count) *aut_count = aut;
}

static uint8_t lsq5[64][5][5];
static int nlsq5 = 0;

static void gen_reduced_lsq5(void) {
    int p5[120][5], np5;
    gen_perms(5, p5, &np5);
    /* Filter row candidates for rows 1,2,3 */
    int r1c[44], n1=0, r2c[44], n2=0, r3c[44], n3=0;
    for (int i=0;i<np5;i++) {
        int ok=1; for (int c=0;c<5;c++) if (p5[i][c]==c) ok=0;
        if (!ok) continue;
        if (p5[i][0]==1) r1c[n1++]=i;
        if (p5[i][0]==2) r2c[n2++]=i;
        if (p5[i][0]==3) r3c[n3++]=i;
    }
    nlsq5 = 0;
    for (int i1=0;i1<n1;i1++) {
        int *row1 = p5[r1c[i1]];
        for (int i2=0;i2<n2;i2++) {
            int *row2 = p5[r2c[i2]];
            int ok=1; for (int c=0;c<5;c++) if (row2[c]==row1[c]) { ok=0; break; }
            if (!ok) continue;
            for (int i3=0;i3<n3;i3++) {
                int *row3 = p5[r3c[i3]];
                ok=1; for (int c=0;c<5;c++) if (row3[c]==row1[c]||row3[c]==row2[c]) { ok=0; break; }
                if (!ok) continue;
                for (int c=0;c<5;c++) {
                    lsq5[nlsq5][0][c] = c;
                    lsq5[nlsq5][1][c] = row1[c];
                    lsq5[nlsq5][2][c] = row2[c];
                    lsq5[nlsq5][3][c] = row3[c];
                    lsq5[nlsq5][4][c] = 10 - c - row1[c] - row2[c] - row3[c];
                }
                nlsq5++;
            }
        }
    }
}

static OA25 oa25_reps[32];
static int n_oa25_reps = 0;

static void enum_oa25(void) {
    gen_reduced_lsq5();
    printf("q=5 helper: reduced Latin squares of order 5 = %d\n", nlsq5);

    int p5[120][5], np5;
    gen_perms(5, p5, &np5);
    int der[44], nder=0;
    for (int i=0;i<np5;i++) {
        int ok=1; for (int c=0;c<5;c++) if (p5[i][c]==c) ok=0;
        if (ok) der[nder++]=i;
    }

    uint8_t canons[32][25][4];
    int total_pairs = 0;
    /* For each reduced L1, find all orthogonal mates L2 with row 0 = (0,1,2,3,4).
       Use row-by-row backtracking on L2 tracking used symbols in cols and pairs with L1. */
    for (int li = 0; li < nlsq5; li++) {
        uint8_t (*L1)[5] = lsq5[li];
        uint8_t L2[5][5];
        for (int c=0;c<5;c++) L2[0][c] = c;
        uint32_t pair_used = 0;
        for (int c=0;c<5;c++) {
            pair_used |= (1u << (L1[0][c]*5 + c));
        }
        /* Pre-filter candidates per row r=1..4 */
        int cand[5][44], ncand[5];
        for (int r=1;r<5;r++) {
            ncand[r]=0;
            for (int di=0;di<nder;di++) {
                int *row = p5[der[di]];
                int ok=1;
                for (int c=0;c<5;c++) {
                    if (pair_used & (1u<<(L1[r][c]*5+row[c]))) { ok=0; break; }
                }
                if (ok) cand[r][ncand[r]++]=der[di];
            }
        }
        for (int a=0;a<ncand[1];a++) {
            int *r1 = p5[cand[1][a]];
            uint32_t p1 = pair_used;
            for (int c=0;c<5;c++) p1 |= (1u<<(L1[1][c]*5+r1[c]));
            for (int b=0;b<ncand[2];b++) {
                int *r2 = p5[cand[2][b]];
                int ok=1;
                uint32_t p2 = p1;
                for (int c=0;c<5;c++) {
                    if (r2[c]==r1[c]) { ok=0; break; }
                    uint32_t bit = 1u<<(L1[2][c]*5+r2[c]);
                    if (p2 & bit) { ok=0; break; }
                    p2 |= bit;
                }
                if (!ok) continue;
                for (int d=0;d<ncand[3];d++) {
                    int *r3 = p5[cand[3][d]];
                    ok=1;
                    uint32_t p3 = p2;
                    for (int c=0;c<5;c++) {
                        if (r3[c]==r1[c]||r3[c]==r2[c]) { ok=0; break; }
                        uint32_t bit = 1u<<(L1[3][c]*5+r3[c]);
                        if (p3 & bit) { ok=0; break; }
                        p3 |= bit;
                    }
                    if (!ok) continue;
                    /* Row 4 forced */
                    uint32_t p4u = p3;
                    for (int c=0;c<5;c++) {
                        int v = 10 - c - r1[c] - r2[c] - r3[c];
                        uint32_t bit = 1u<<(L1[4][c]*5+v);
                        if (p4u & bit) { ok=0; break; }
                        p4u |= bit;
                        L2[4][c] = v;
                    }
                    if (!ok) continue;
                    for (int c=0;c<5;c++) { L2[1][c]=r1[c]; L2[2][c]=r2[c]; L2[3][c]=r3[c]; }
                    total_pairs++;
                    OA25 oa;
                    int idx=0;
                    for (int r=0;r<5;r++) for (int c=0;c<5;c++) {
                        oa.d[idx][0]=r; oa.d[idx][1]=c; oa.d[idx][2]=L1[r][c]; oa.d[idx][3]=L2[r][c];
                        idx++;
                    }
                    uint8_t can[25][4];
                    canon_oa25(&oa, can, NULL);
                    int found=0;
                    for (int k=0;k<n_oa25_reps;k++) if (memcmp(can, canons[k], 100)==0) { found=1; break; }
                    if (!found) {
                        memcpy(canons[n_oa25_reps], can, 100);
                        memcpy(oa25_reps[n_oa25_reps].d, can, 100);
                        n_oa25_reps++;
                    }
                }
            }
        }
    }
    printf("q=5 helper: total normalized pairs (L1 reduced, row0(L2)=id) = %d\n", total_pairs);
    printf("q=5 helper: isotopy classes of OA(25; 2, 4, 5) = %d\n", n_oa25_reps);
    for (int k=0;k<n_oa25_reps;k++) {
        uint64_t aut=0; uint8_t can2[25][4];
        canon_oa25(&oa25_reps[k], can2, &aut);
        printf("  OA25 class %d: |Aut| = %llu\n", k, (unsigned long long)aut);
    }
}

/* ---------------- q = 5: OA(125; 3, 5, 5) ---------------- */
typedef struct { uint8_t d[125][5]; } OA125;

static int cmp_rows5(const void *a, const void *b) {
    return memcmp(a, b, 5);
}

/* Bitmask state for backtracking 2 mutually orthogonal Latin cubes (f, g) on [5]^3 */
static uint8_t f_val[5][5][5], g_val[5][5][5];
static uint8_t f_assigned[5][5][5];
/* Bijection masks:
   row_f[x][y] bitmask of used f across z
   col_f[x][z] bitmask of used f across y
   dep_f[y][z] bitmask of used f across x
   and same for g;
   fg_x[x] uint32 bitmask of used (f,g) across (y,z)
   fg_y[y] uint32 bitmask of used (f,g) across (x,z)
   fg_z[z] uint32 bitmask of used (f,g) across (x,y)
*/
static uint8_t f_xy[5][5], f_xz[5][5], f_yz[5][5];
static uint8_t g_xy[5][5], g_xz[5][5], g_yz[5][5];
static uint32_t fg_x[5], fg_y[5], fg_z[5];

static OA125 oa125_reps[64];
static uint8_t oa125_canons[64][125][5];
static int n_oa125_reps = 0;
static uint64_t n_oa125_raw = 0;

static void canon_oa125(const OA125 *in, uint8_t best[125][5], uint64_t *aut_count) {
    /* Coordinates permute in S_5 (120).
       For a given cperm:
       Fix a base row r0 -> (0,0,0,0,0).
       Now slice new_c0 = 0 is an OA(25; 2, 4, 5).
       For row (0, v, ?, ?, ?), we can permute new_c1 so that (0, v) -> (0, v, v, v, v)!
       Wait: that determines sym[3] and sym[4] as functions of sym[1], AND sym[2] as a function of sym[1]!
       Wait: in OA(125; 3, 5, 5), fixing new_c0=0, new_c1=0 fixes a LINE {(0,0,z,f(0,0,z),g(0,0,z))}.
       We can permute symbols in new_c2 (4! = 24 choices, fixing 0->0) so that row (0,0,z) -> (0,0,z,z,z)!
       That uniquely determines sym[3] and sym[4] from sym[2]!
       Wait: what about sym[1] (4! = 24 choices, fixing 0->0)? And sym[0] (4! = 24 choices, fixing 0->0)?
       Wait: 120 * 125 * 24 * 24 * 24 = 207,360,000 -- too slow if done blindly!
       FAST CANONICALIZATION:
       For a given cperm and r0 -> (0,0,0,0,0), notice in a linear code f(0,y,0) fixes sym[1] once we require
       the row (0, y, 0, ?, ?) to have f(0,y,0) = y!
       YES! Since we already fixed sym[3] by (0,0,z,z,z), sym[3] is known!
       Then requiring (0, y, 0) to have new_c3 = new_c1 UNIQUELY fixes sym[1]!!
       AND requiring (x, 0, 0) to have new_c3 = new_c0 UNIQUELY fixes sym[0]!!
       Let's verify:
       1. Choose cperm in S_5 (120 choices).
       2. Choose r0 in 0..124 -> mapped to (0,0,0,0,0). This sets sym[j][s0[j]] = 0 for all j=0..4.
       3. Choose sym[2] on the 4 remaining symbols (24 choices).
       4. For each z in 0..4, look up the UNIQUE row with (new_c0=0, new_c1=0, c2=z) -> call its (c3, c4) values (f0, g0).
          Set sym[3][f0] = sym[2][z] and sym[4][g0] = sym[2][z].
          (Since f, g are bijections in z, this uniquely defines sym[3] and sym[4]!)
       5. For each y in 0..4, look up the UNIQUE row with (c0=s0[0], c1=y, c2=s0[2]) -> call its c3 value f0.
          Set sym[1][y] = sym[3][f0].
          (Unique bijection because (s0[0], ·, s0[2]) -> f0 is a bijection!)
       6. For each x in 0..4, look up the UNIQUE row with (c0=x, c1=s0[1], c2=s0[2]) -> call its c3 value f0.
          Set sym[0][x] = sym[3][f0].
          (Unique bijection!)
       Total iterations = 120 * 125 * 24 = 360,000!!
       That runs in ~50 MILLISECONDS and gives the EXACT canonical form AND EXACT |Aut(C)| in S_5 wr S_5! */
    int p5[120][5], np5;
    gen_perms(5, p5, &np5);
    int p4[24][5], np4;
    gen_perms(4, p4, &np4);

    uint8_t ref[125][5], cur[125][5];
    memcpy(ref, in->d, 125*5);
    qsort(ref, 125, 5, cmp_rows5);
    int first = 1;
    uint64_t aut = 0;

    for (int cp = 0; cp < np5; cp++) {
        int *cperm = p5[cp];
        uint8_t grid[5][5][5];
        for (int r = 0; r < 125; r++)
            grid[in->d[r][cperm[0]]][in->d[r][cperm[1]]][in->d[r][cperm[2]]] = (uint8_t)r;

        for (int r0 = 0; r0 < 125; r0++) {
            uint8_t s0[5];
            for (int j=0;j<5;j++) s0[j] = in->d[r0][cperm[j]];
            uint8_t rem2[4]; int i2=0;
            for (int v=0;v<5;v++) if (v!=s0[2]) rem2[i2++] = (uint8_t)v;
            uint8_t sym[5][5];
            /* Precompute lookups for this (cp, r0) */
            uint8_t lz_f[5], lz_g[5], ly_f[5], lx_f[5];
            for (int v=0;v<5;v++) {
                int rz = grid[s0[0]][s0[1]][v];
                lz_f[v] = in->d[rz][cperm[3]];
                lz_g[v] = in->d[rz][cperm[4]];
                ly_f[v] = in->d[grid[s0[0]][v][s0[2]]][cperm[3]];
                lx_f[v] = in->d[grid[v][s0[1]][s0[2]]][cperm[3]];
            }
            for (int a = 0; a < np4; a++) {
                sym[2][s0[2]] = 0;
                for (int k=0;k<4;k++) sym[2][rem2[k]] = (uint8_t)(p4[a][k]+1);
                for (int v=0;v<5;v++) {
                    uint8_t tv = sym[2][v];
                    sym[3][lz_f[v]] = tv;
                    sym[4][lz_g[v]] = tv;
                }
                for (int v=0;v<5;v++) {
                    sym[1][v] = sym[3][ly_f[v]];
                    sym[0][v] = sym[3][lx_f[v]];
                }
                /* Quick early check: build sorted rows into cur */
                /* Instead of qsort, we know where (nx, ny, nz) lands! */
                int bad = 0;
                if (!first) {
                    /* We can place directly into cur[nx*25 + ny*5 + nz] */
                    for (int x=0;x<5 && !bad;x++) {
                        int nx = sym[0][x];
                        for (int y=0;y<5 && !bad;y++) {
                            int ny = sym[1][y];
                            for (int z=0;z<5;z++) {
                                int nz = sym[2][z];
                                int r = grid[x][y][z];
                                int pos = nx*25 + ny*5 + nz;
                                cur[pos][0] = (uint8_t)nx;
                                cur[pos][1] = (uint8_t)ny;
                                cur[pos][2] = (uint8_t)nz;
                                cur[pos][3] = sym[3][in->d[r][cperm[3]]];
                                cur[pos][4] = sym[4][in->d[r][cperm[4]]];
                            }
                        }
                    }
                    int c = memcmp(cur, best, 125*5);
                    if (c < 0) memcpy(best, cur, 125*5);
                    if (aut_count && memcmp(cur, ref, 125*5) == 0) aut++;
                } else {
                    for (int x=0;x<5;x++) {
                        int nx = sym[0][x];
                        for (int y=0;y<5;y++) {
                            int ny = sym[1][y];
                            for (int z=0;z<5;z++) {
                                int nz = sym[2][z];
                                int r = grid[x][y][z];
                                int pos = nx*25 + ny*5 + nz;
                                cur[pos][0] = (uint8_t)nx;
                                cur[pos][1] = (uint8_t)ny;
                                cur[pos][2] = (uint8_t)nz;
                                cur[pos][3] = sym[3][in->d[r][cperm[3]]];
                                cur[pos][4] = sym[4][in->d[r][cperm[4]]];
                            }
                        }
                    }
                    memcpy(best, cur, 125*5);
                    first = 0;
                    if (aut_count && memcmp(cur, ref, 125*5) == 0) aut++;
                }
            }
        }
    }
    if (aut_count) *aut_count = aut;
}

/* Precomputed: valid f,g pairs from masks, using MRV over unassigned (x,y,z) cells */
static inline void set_cell(int x, int y, int z, int f, int g) {
    int fg = f*5 + g;
    f_val[x][y][z] = (uint8_t)f;
    g_val[x][y][z] = (uint8_t)g;
    f_assigned[x][y][z] = 1;
    f_xy[x][y] |= (uint8_t)(1u<<f);
    f_xz[x][z] |= (uint8_t)(1u<<f);
    f_yz[y][z] |= (uint8_t)(1u<<f);
    g_xy[x][y] |= (uint8_t)(1u<<g);
    g_xz[x][z] |= (uint8_t)(1u<<g);
    g_yz[y][z] |= (uint8_t)(1u<<g);
    fg_x[x] |= (1u<<fg);
    fg_y[y] |= (1u<<fg);
    fg_z[z] |= (1u<<fg);
}

static inline void unset_cell(int x, int y, int z, int f, int g) {
    int fg = f*5 + g;
    f_assigned[x][y][z] = 0;
    f_xy[x][y] ^= (uint8_t)(1u<<f);
    f_xz[x][z] ^= (uint8_t)(1u<<f);
    f_yz[y][z] ^= (uint8_t)(1u<<f);
    g_xy[x][y] ^= (uint8_t)(1u<<g);
    g_xz[x][z] ^= (uint8_t)(1u<<g);
    g_yz[y][z] ^= (uint8_t)(1u<<g);
    fg_x[x] ^= (1u<<fg);
    fg_y[y] ^= (1u<<fg);
    fg_z[z] ^= (1u<<fg);
}

/* Also track optional fixed f_val on (x,0,0) = x, and fixed f_val on (0,y,0) = y?
   Wait: when we fix slice x=0 to oa25_reps[k], oa25_reps[k] already satisfies:
   f(0,0,z) = z, g(0,0,z) = z, f(0,y,0) = y!
   We can ALSO permute x in {1,2,3,4} so that f(x,0,0) = x!
   So ALL 4 cells (x,0,0) have f=x fixed, leaving only g(x,0,0) free! */
static int64_t forced_f[5][5][5];
static int64_t bt_nodes = 0;

static void bt_oa125(int remaining) {
    bt_nodes++;
    if (remaining == 0) {
        n_oa125_raw++;
        OA125 oa;
        int idx = 0;
        for (int x=0;x<5;x++) for (int y=0;y<5;y++) for (int z=0;z<5;z++) {
            oa.d[idx][0]=x; oa.d[idx][1]=y; oa.d[idx][2]=z;
            oa.d[idx][3]=f_val[x][y][z]; oa.d[idx][4]=g_val[x][y][z];
            idx++;
        }
        uint8_t can[125][5];
        canon_oa125(&oa, can, NULL);
        int found = 0;
        for (int k=0;k<n_oa125_reps;k++) if (memcmp(can, oa125_canons[k], 125*5)==0) { found=1; break; }
        if (!found) {
            if (n_oa125_reps < 64) {
                memcpy(oa125_canons[n_oa125_reps], can, 125*5);
                memcpy(oa125_reps[n_oa125_reps].d, can, 125*5);
                n_oa125_reps++;
            }
            printf("  FOUND new OA125 isotopy class #%d (raw=%llu, nodes=%lld)\n",
                   n_oa125_reps-1, (unsigned long long)n_oa125_raw, (long long)bt_nodes);
            fflush(stdout);
        }
        return;
    }

    /* Choose unassigned cell with minimum remaining (f,g) pairs */
    int bx=-1, by=-1, bz=-1, bcnt=26;
    uint8_t bf_list[25], bg_list[25];
    for (int x=1;x<5;x++) {
        uint32_t fgx = fg_x[x];
        for (int y=0;y<5;y++) {
            uint8_t fmxy = f_xy[x][y], gmxy = g_xy[x][y];
            uint32_t fgy = fg_y[y];
            for (int z=0;z<5;z++) {
                if (f_assigned[x][y][z]) continue;
                uint8_t fm = (uint8_t)(0x1fu & ~(fmxy | f_xz[x][z] | f_yz[y][z]));
                if (forced_f[x][y][z] >= 0) fm &= (uint8_t)(1u << forced_f[x][y][z]);
                if (!fm) return;
                uint8_t gm = (uint8_t)(0x1fu & ~(gmxy | g_xz[x][z] | g_yz[y][z]));
                if (!gm) return;
                uint32_t fgm = ~(fgx | fgy | fg_z[z]);
                int cnt = 0;
                uint8_t fl[25], gl[25];
                for (uint8_t fm_t = fm; fm_t; fm_t &= (uint8_t)(fm_t-1)) {
                    int f = __builtin_ctz(fm_t);
                    uint32_t row = (fgm >> (f*5)) & gm;
                    for (; row; row &= (row-1)) {
                        int g = __builtin_ctz(row);
                        fl[cnt] = (uint8_t)f; gl[cnt] = (uint8_t)g;
                        cnt++;
                        if (cnt >= bcnt) goto next_cell;
                    }
                }
                if (cnt == 0) return;
                bcnt = cnt; bx = x; by = y; bz = z;
                memcpy(bf_list, fl, cnt); memcpy(bg_list, gl, cnt);
                if (cnt == 1) goto branch;
            next_cell:;
            }
        }
    }
branch:
    for (int i = 0; i < bcnt; i++) {
        set_cell(bx, by, bz, bf_list[i], bg_list[i]);
        bt_oa125(remaining - 1);
        unset_cell(bx, by, bz, bf_list[i], bg_list[i]);
    }
}

/* Note: for each OA125 found, the symmetry condition we used was:
   slice x=0 is canonicalized to oa25_reps[k] with f(0,0,z)=z, g(0,0,z)=z, f(0,y,0)=y,
   and f(x,0,0)=x.
   WAIT: could a cell (x,y,z) have 1 f-option that doesn't pass full forward checking
   on lines (e.g. a value f has NO valid cell left in some row/col/dep)?
   That just slows down BT slightly, doesn't miss anything. Let's check how fast BT is!
   First let's also add a hidden-single check? Let's test speed right now. */

static void run_q5(const char *outdir) {
    enum_oa25();
    /* Test normalizing representative: does oa25_reps[k] satisfy f(0,0,z)=z, g(0,0,z)=z?
       Wait: canon_oa25 sets row (0,v) -> (0,v,v,v), i.e., for slice x=0: f(0,0,z)=z, g(0,0,z)=z.
       Let's verify! */
    for (int k = 0; k < n_oa25_reps; k++) {
        memset(f_assigned, 0, sizeof(f_assigned));
        memset(f_xy, 0, sizeof(f_xy)); memset(f_xz, 0, sizeof(f_xz)); memset(f_yz, 0, sizeof(f_yz));
        memset(g_xy, 0, sizeof(g_xy)); memset(g_xz, 0, sizeof(g_xz)); memset(g_yz, 0, sizeof(g_yz));
        memset(fg_x, 0, sizeof(fg_x)); memset(fg_y, 0, sizeof(fg_y)); memset(fg_z, 0, sizeof(fg_z));
        for (int x=0;x<5;x++) for (int y=0;y<5;y++) for (int z=0;z<5;z++) forced_f[x][y][z] = -1;
        for (int r = 0; r < 25; r++) {
            int y = oa25_reps[k].d[r][0];
            int z = oa25_reps[k].d[r][1];
            int f = oa25_reps[k].d[r][2];
            int g = oa25_reps[k].d[r][3];
            set_cell(0, y, z, f, g);
        }
        /* Fix f(x,0,0) = x for x=1..4 */
        for (int x=1;x<5;x++) forced_f[x][0][0] = x;

        n_oa125_raw = 0;
        bt_nodes = 0;
        printf("q=5: extending OA25 class %d to OA(125; 3, 5, 5)...\n", k);
        fflush(stdout);
        bt_oa125(100);
        printf("q=5: OA25 class %d done: raw extensions = %llu, nodes = %lld\n",
               k, (unsigned long long)n_oa125_raw, (long long)bt_nodes);
    }

    printf("q=5: isotopy classes (S_5 wr S_5) of OA(125; 3, 5, 5) = %d\n", n_oa125_reps);
    uint64_t fact5 = 120ULL;
    /* group size = 120^6 = 2985984000000 */
    uint64_t group_sz = fact5*fact5*fact5*fact5*fact5*fact5;
    uint64_t total_labeled = 0;
    for (int k = 0; k < n_oa125_reps; k++) {
        uint64_t aut = 0;
        uint8_t can2[125][5];
        canon_oa125(&oa125_reps[k], can2, &aut);
        uint64_t orbit = group_sz / aut;
        total_labeled += orbit;
        printf("  class %d: |Aut| = %llu, labeled OAs = %llu (mod=%llu)\n",
               k, (unsigned long long)aut, (unsigned long long)orbit, (unsigned long long)(group_sz % aut));
        char path[256];
        snprintf(path, sizeof(path), "%s/oa5_class%d.txt", outdir, k);
        FILE *fp = fopen(path, "w");
        if (!fp) { perror("fopen"); exit(1); }
        for (int r=0;r<125;r++)
            fprintf(fp, "%d %d %d %d %d\n",
                    oa125_reps[k].d[r][0], oa125_reps[k].d[r][1],
                    oa125_reps[k].d[r][2], oa125_reps[k].d[r][3], oa125_reps[k].d[r][4]);
        fclose(fp);
    }
    printf("q=5: total labeled OA(125; 3, 5, 5) = %llu\n", (unsigned long long)total_labeled);
}

int main(int argc, char **argv) {
    const char *outdir = (argc > 1) ? argv[1] : ".";
    int do_q4 = 1, do_q5 = 1;
    if (argc > 2) {
        if (strcmp(argv[2], "4") == 0) do_q5 = 0;
        else if (strcmp(argv[2], "5") == 0) do_q4 = 0;
    }
    if (do_q4) run_q4(outdir);
    if (do_q5) run_q5(outdir);
    return 0;
}
