/* drat_check.c -- Self-contained DRAT (RUP + RAT) proof verifier for DIMACS CNF.
 *
 * Reads a DIMACS CNF file and a textual DRAT proof file (from CaDiCaL/PySAT).
 * For each clause line in the proof:
 *   - `d <lits> 0`: deletes one matching clause from the active database (if present).
 *   - `<lits> 0`: verifies RUP (reverse unit propagation) against active clauses;
 *                 if RUP fails, verifies RAT on the first literal (pivot) p of the clause:
 *                 for every active clause C containing -p, (C_line \ {p}) U (C \ {-p})
 *                 must derive a conflict by unit propagation (skipping tautological resolvents).
 *   - Empty clause `0`: must be RUP (gives UNSAT certified); prints VERIFIED and exits 0.
 *
 * Returns exit code 0 iff the proof derives the empty clause validly, nonzero otherwise.
 * Only C standard library.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <ctype.h>

typedef struct {
    int *lits;
    int len;
    int alive;
    unsigned long hash;
} Clause;

static Clause *clauses = NULL;
static size_t ncls = 0, cap_cls = 0;
static int nvars = 0;

/* Occurence lists: occ[lit_idx] stores clause indices containing literal */
typedef struct {
    size_t *arr;
    size_t len, cap;
} Occ;
static Occ *occ = NULL;

static inline int lit_idx(int l) { return l > 0 ? 2 * l : 2 * (-l) + 1; }

static void occ_push(int l, size_t cid) {
    int k = lit_idx(l);
    Occ *o = &occ[k];
    if (o->len == o->cap) {
        o->cap = o->cap ? o->cap * 2 : 8;
        o->arr = realloc(o->arr, o->cap * sizeof(size_t));
    }
    o->arr[o->len++] = cid;
}

static unsigned long clause_hash(const int *lits, int len) {
    unsigned long h = 1469598103934665603ULL;
    /* order-independent hash via xor+sum of splitmix */
    for (int i = 0; i < len; i++) {
        unsigned long x = (unsigned long)(lits[i] + 0x9e3779b9);
        x = (x ^ (x >> 30)) * 0xbf58476d1ce4e5b9ULL;
        x = (x ^ (x >> 27)) * 0x94d049bb133111ebULL;
        x = x ^ (x >> 31);
        h ^= x;
    }
    return h;
}

static int cmp_int(const void *a, const void *b) {
    int x = *(const int *)a, y = *(const int *)b;
    return (x > y) - (x < y);
}

/* Hash table for fast deletion lookup */
typedef struct { size_t *arr; size_t len, cap; } Bucket;
static Bucket *ht = NULL;
static size_t ht_mask = 0;

static void ht_init(size_t nb) {
    size_t s = 1; while (s < nb) s <<= 1;
    ht = calloc(s, sizeof(Bucket));
    ht_mask = s - 1;
}

static void ht_add(size_t cid) {
    size_t b = clauses[cid].hash & ht_mask;
    Bucket *bk = &ht[b];
    if (bk->len == bk->cap) {
        bk->cap = bk->cap ? bk->cap * 2 : 4;
        bk->arr = realloc(bk->arr, bk->cap * sizeof(size_t));
    }
    bk->arr[bk->len++] = cid;
}

/* 2-watched literals or simple trail propagation with occ lists */
/* Wait: for 10k-50k clauses, 2-watched literals is ~30 lines and 50x faster! */
static Occ *watch = NULL; /* watch[lit_idx(l)] = clauses watching literal l */
static int *assign = NULL; /* 0 = undef, 1 = true, -1 = false for var 1..nvars */
static int *trail = NULL;
static int trail_top = 0;

static void ensure_vars(int v) {
    if (v <= nvars) return;
    int new_nv = nvars ? nvars : 1024;
    while (new_nv < v) new_nv *= 2;
    size_t old_sz = 2 * (size_t)(nvars + 1);
    size_t new_sz = 2 * (size_t)(new_nv + 1);
    occ = realloc(occ, new_sz * sizeof(Occ));
    watch = realloc(watch, new_sz * sizeof(Occ));
    assign = realloc(assign, (size_t)(new_nv + 1) * sizeof(int));
    trail = realloc(trail, (size_t)(new_nv + 2) * sizeof(int));
    for (size_t i = old_sz; i < new_sz; i++) {
        occ[i].arr = NULL; occ[i].len = occ[i].cap = 0;
        watch[i].arr = NULL; watch[i].len = watch[i].cap = 0;
    }
    for (int i = nvars + 1; i <= new_nv; i++) assign[i] = 0;
    nvars = new_nv;
}

static void watch_push(int l, size_t cid) {
    int k = lit_idx(l);
    Occ *w = &watch[k];
    if (w->len == w->cap) {
        w->cap = w->cap ? w->cap * 2 : 8;
        w->arr = realloc(w->arr, w->cap * sizeof(size_t));
    }
    w->arr[w->len++] = cid;
}

static inline int lit_val(int l) {
    int v = l > 0 ? l : -l;
    int a = assign[v];
    return l > 0 ? a : -a;
}

static inline int assign_lit(int l) {
    int v = l > 0 ? l : -l;
    int want = l > 0 ? 1 : -1;
    if (assign[v] == 0) {
        assign[v] = want;
        trail[trail_top++] = l;
        return 1;
    }
    return assign[v] == want;
}

static void backtrack(int mark) {
    while (trail_top > mark) {
        int l = trail[--trail_top];
        assign[l > 0 ? l : -l] = 0;
    }
}

/* Add a clause (already sorted, deduplicated, non-tautological) */
static size_t add_clause(const int *lits, int len, int track_occ) {
    for (int i = 0; i < len; i++) {
        int v = lits[i] > 0 ? lits[i] : -lits[i];
        ensure_vars(v);
    }
    if (ncls == cap_cls) {
        cap_cls = cap_cls ? cap_cls * 2 : 65536;
        clauses = realloc(clauses, cap_cls * sizeof(Clause));
    }
    size_t cid = ncls++;
    Clause *c = &clauses[cid];
    c->len = len;
    c->alive = 1;
    c->lits = malloc((size_t)(len > 0 ? len : 1) * sizeof(int));
    if (len > 0) memcpy(c->lits, lits, (size_t)len * sizeof(int));
    c->hash = clause_hash(c->lits, len);
    ht_add(cid);
    if (track_occ) {
        for (int i = 0; i < len; i++) occ_push(lits[i], cid);
    }
    if (len == 1) {
        /* unit clauses handled by global watch or unit list */
        watch_push(lits[0], cid);
    } else if (len >= 2) {
        watch_push(lits[0], cid);
        watch_push(lits[1], cid);
    }
    return cid;
}

static int *unit_lits = NULL;
static size_t *unit_cids = NULL;
static size_t nunits = 0, cap_units = 0;
static void add_unit(int l, size_t cid) {
    if (nunits == cap_units) {
        cap_units = cap_units ? cap_units * 2 : 1024;
        unit_lits = realloc(unit_lits, cap_units * sizeof(int));
        unit_cids = realloc(unit_cids, cap_units * sizeof(size_t));
    }
    unit_lits[nunits] = l;
    unit_cids[nunits] = cid;
    nunits++;
}

static int bcp_from(int qhead) {
    while (qhead < trail_top) {
        int p = trail[qhead++];
        int np = -p;
        int k = lit_idx(np);
        Occ *w = &watch[k];
        size_t i = 0, j = 0;
        while (i < w->len) {
            size_t cid = w->arr[i++];
            Clause *c = &clauses[cid];
            if (!c->alive) continue; /* lazy removal from watch list */
            if (c->len == 1) {
                w->arr[j++] = cid;
                if (lit_val(c->lits[0]) < 0) {
                    /* preserve remaining watches */
                    while (i < w->len) w->arr[j++] = w->arr[i++];
                    w->len = j;
                    return 0;
                }
                continue;
            }
            /* ensure np is in c->lits[1] */
            if (c->lits[0] == np) { int tmp = c->lits[0]; c->lits[0] = c->lits[1]; c->lits[1] = tmp; }
            int other = c->lits[0];
            if (lit_val(other) > 0) { w->arr[j++] = cid; continue; }
            int found = 0;
            for (int m = 2; m < c->len; m++) {
                if (lit_val(c->lits[m]) >= 0) {
                    int tmp = c->lits[1]; c->lits[1] = c->lits[m]; c->lits[m] = tmp;
                    watch_push(c->lits[1], cid);
                    found = 1;
                    break;
                }
            }
            if (found) continue;
            w->arr[j++] = cid;
            if (!assign_lit(other)) {
                while (i < w->len) w->arr[j++] = w->arr[i++];
                w->len = j;
                return 0;
            }
        }
        w->len = j;
    }
    return 1;
}

static int seed_units(void) {
    for (size_t i = 0; i < nunits; i++) {
        if (!clauses[unit_cids[i]].alive) continue;
        if (!assign_lit(unit_lits[i])) return 0;
    }
    return 1;
}

static int is_rup(const int *lits, int len) {
    int mark = trail_top;
    if (!seed_units()) { backtrack(mark); return 1; }
    for (int i = 0; i < len; i++) {
        int v = lits[i] > 0 ? lits[i] : -lits[i];
        if (v > nvars) ensure_vars(v);
        if (!assign_lit(-lits[i])) { backtrack(mark); return 1; }
    }
    int ok = bcp_from(mark);
    backtrack(mark);
    return !ok;
}

/* Check RAT on pivot p = raw_pivot (must be present in lits) */
static int is_rat(const int *lits, int len, int pivot) {
    int mark0 = trail_top;
    if (!seed_units()) { backtrack(mark0); return 1; }
    for (int i = 0; i < len; i++) {
        int v = lits[i] > 0 ? lits[i] : -lits[i];
        if (v > nvars) ensure_vars(v);
        if (!assign_lit(-lits[i])) { backtrack(mark0); return 1; }
    }
    if (!bcp_from(mark0)) { backtrack(mark0); return 1; }

    /* Now check every active clause C containing -pivot */
    int k = lit_idx(-pivot);
    Occ *o = &occ[k];
    for (size_t oi = 0; oi < o->len; oi++) {
        size_t cid = o->arr[oi];
        Clause *c = &clauses[cid];
        if (!c->alive) continue;
        int mark1 = trail_top;
        int taut = 0, conflict = 0;
        for (int i = 0; i < c->len; i++) {
            int l = c->lits[i];
            if (l == -pivot) continue;
            int val = lit_val(l);
            if (val > 0) { taut = 1; break; }
            if (val == 0) {
                if (!assign_lit(-l)) { conflict = 1; break; }
            }
        }
        if (taut || conflict) { backtrack(mark1); continue; }
        if (bcp_from(mark1)) {
            backtrack(mark1);
            backtrack(mark0);
            return 0; /* RAT failed! */
        }
        backtrack(mark1);
    }
    backtrack(mark0);
    return 1;
}

static int del_clause(const int *sorted, int len) {
    unsigned long h = clause_hash(sorted, len);
    Bucket *bk = &ht[h & ht_mask];
    for (size_t i = 0; i < bk->len; i++) {
        size_t cid = bk->arr[i];
        Clause *c = &clauses[cid];
        if (!c->alive || c->len != len || c->hash != h) continue;
        /* sorted compare (re-sort? c->lits may be reordered by 2WL; compare by sorting copy or membership) */
        int ok = 1;
        for (int a = 0; a < len && ok; a++) {
            int found = 0;
            for (int b = 0; b < len; b++) if (c->lits[b] == sorted[a]) { found = 1; break; }
            if (!found) ok = 0;
        }
        if (ok) {
            c->alive = 0;
            bk->arr[i] = bk->arr[--bk->len];
            return 1;
        }
    }
    return 0;
}

static int norm_clause(int *raw, int rlen, int *out, int *pivot_out) {
    if (rlen == 0) { if (pivot_out) *pivot_out = 0; return 0; }
    if (pivot_out) *pivot_out = raw[0];
    memcpy(out, raw, (size_t)rlen * sizeof(int));
    qsort(out, (size_t)rlen, sizeof(int), cmp_int);
    int w = 0;
    for (int i = 0; i < rlen; i++) {
        if (w > 0 && out[i] == out[w - 1]) continue;
        if (w > 0 && out[i] == -out[w - 1]) return -1; /* tautology */
        /* check if opposite present (since sorted, -out[i] could be anywhere; check!) */
        for (int j = 0; j < w; j++) if (out[j] == -out[i]) return -1;
        out[w++] = out[i];
    }
    return w;
}

int main(int argc, char **argv) {
    if (argc != 3) { fprintf(stderr, "usage: drat_check formula.cnf proof.drat\n"); return 2; }
    ht_init(1 << 20);
    FILE *fc = fopen(argv[1], "r");
    if (!fc) { perror(argv[1]); return 2; }

    int cap = 1024;
    int *raw = malloc((size_t)cap * sizeof(int));
    int *nrm = malloc((size_t)cap * sizeof(int));
    int rlen = 0, declared_nv = 0, declared_nc = 0, read_nc = 0;
    char line[4096];
    int tok;
    while (fgets(line, sizeof line, fc)) {
        char *p = line;
        while (isspace((unsigned char)*p)) p++;
        if (*p == 'c' || *p == '\0') continue;
        if (*p == 'p') {
            if (sscanf(p, "p cnf %d %d", &declared_nv, &declared_nc) == 2) ensure_vars(declared_nv);
            continue;
        }
        while (*p) {
            while (isspace((unsigned char)*p)) p++;
            if (!*p) break;
            tok = (int)strtol(p, &p, 10);
            if (tok == 0) {
                int len = norm_clause(raw, rlen, nrm, NULL);
                if (len == 0) { fprintf(stdout, "VERIFIED (empty clause in CNF)\n"); return 0; }
                if (len > 0) {
                    size_t cid = add_clause(nrm, len, 1);
                    if (len == 1) add_unit(nrm[0], cid);
                }
                read_nc++;
                rlen = 0;
            } else {
                int v = tok > 0 ? tok : -tok;
                ensure_vars(v);
                if (rlen == cap) { cap *= 2; raw = realloc(raw, (size_t)cap * sizeof(int)); nrm = realloc(nrm, (size_t)cap * sizeof(int)); }
                raw[rlen++] = tok;
            }
        }
    }
    fclose(fc);

    FILE *fp = fopen(argv[2], "r");
    if (!fp) { perror(argv[2]); return 2; }
    long nadd = 0, nrup = 0, nrat = 0, ndel = 0, ndel_miss = 0, lno = 0;
    int got_empty = 0;
    int is_del = 0;
    rlen = 0;
    /* parse token by token supporting long lines */
    int ch;
    while ((ch = fgetc(fp)) != EOF) {
        if (isspace(ch)) { if (ch == '\n') lno++; continue; }
        if (ch == 'c') { while ((ch = fgetc(fp)) != EOF && ch != '\n'); lno++; continue; }
        if (ch == 'd' && rlen == 0) { is_del = 1; continue; }
        ungetc(ch, fp);
        if (fscanf(fp, "%d", &tok) != 1) { fprintf(stderr, "parse error at line %ld\n", lno + 1); return 3; }
        if (tok == 0) {
            int piv = 0;
            int len = norm_clause(raw, rlen, nrm, &piv);
            if (is_del) {
                if (len >= 0) {
                    if (del_clause(nrm, len)) ndel++; else ndel_miss++;
                }
                is_del = 0;
            } else {
                nadd++;
                if (len < 0) {
                    /* tautology: trivially redundant */
                } else if (len == 0) {
                    if (!is_rup(nrm, 0)) {
                        fprintf(stderr, "FAIL: empty clause not RUP at line %ld (step %ld)\n", lno + 1, nadd);
                        return 1;
                    }
                    nrup++;
                    got_empty = 1;
                    break;
                } else {
                    if (is_rup(nrm, len)) {
                        nrup++;
                    } else if (is_rat(nrm, len, piv)) {
                        nrat++;
                    } else {
                        fprintf(stderr, "FAIL: clause at line %ld (step %ld, len %d, piv %d) neither RUP nor RAT\n", lno + 1, nadd, len, piv);
                        return 1;
                    }
                    size_t cid = add_clause(nrm, len, 1);
                    if (len == 1) add_unit(nrm[0], cid);
                }
            }
            rlen = 0;
        } else {
            int v = tok > 0 ? tok : -tok;
            ensure_vars(v);
            if (rlen == cap) { cap *= 2; raw = realloc(raw, (size_t)cap * sizeof(int)); nrm = realloc(nrm, (size_t)cap * sizeof(int)); }
            raw[rlen++] = tok;
        }
    }
    fclose(fp);
    if (!got_empty) {
        fprintf(stderr, "FAIL: proof ended without deriving empty clause\n");
        return 1;
    }
    printf("VERIFIED: %s (%d clauses in CNF) | added=%ld (RUP=%ld, RAT=%ld), deleted=%ld (miss=%ld)\n",
           argv[2], read_nc, nadd, nrup, nrat, ndel, ndel_miss);
    return 0;
}
