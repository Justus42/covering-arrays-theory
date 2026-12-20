/* enum686.c -- implementation A: exhaustive check of the priced local inequality (Kq)
 * for t = q, n = q + 2 (q = 4, 5, 6), built for q = 6.
 *
 * S in [q]^3 hole-free (all 3q axis planes hit), m = |S| = q + k.
 *   L := H Z + (3q(q+1)/2) T - q(q+2) r,   H = (q+1)(q+2)/2      (q=6: 28Z + 63T - 48r)
 *   (Kq) with base factor c:  L >= H c k.
 * Z = sum_F delta_F, delta_F = (q+1)n_F - q - a_F b_F over the 3q planes; r = line repeats;
 * T = empty points with three occupied lines; V1 = empty points with exactly one.
 *
 * Two exact facts used for pruning (proofs: docs/fernziel/R3_TQ_KOPPLUNG_686_OPUS.md, section 3):
 *  (P1) cost split.  w(F) = (q+1) delta_F - q (2 n_F - a_F - b_F) >= wmin(n_F) >= 0 and
 *       2L = (q+2)(W_x + W_y + W_z) + 3q(q+1) T.  With x the class of least W:
 *       2L >= 3(q+2) W_x.  Search L <= M  =>  3(q+2) W_x <= 2M.
 *  (P2) identity.  2L = 3H(q+1)k - 3Hq(q-1) + q(q+2)(q-3)/2 r + H V1 + 3(q+1)(q-2)/2 T
 *       (q=6: 2L = 588k - 2520 + 72r + 28V1 + 42T).  r only grows when points are added;
 *       for the empty points of filled x-planes the in-plane line count l in {0,1,2} is final,
 *       only the x-line (cell (y,z) in the yz-projection U) can still switch on, and at most
 *       j = (number of points still to place) new cells enter U.  This gives a lower bound
 *       on H V1 + tc T valid for every completion.
 * Symmetry (value permutations of y and z, y<->z, permutation of x values):
 *   x-plane sizes non-increasing; P1 = canonical representative of its orbit under
 *   H = (S_q x S_q) x| <y<->z>, computed explicitly (rows sorted, min over all col perms and
 *   transposition); P2 minimal under Stab_H(P1) (explicit element list); planes i >= 3 of the
 *   same size as plane i-1 non-decreasing in mask order (R3b, see report).
 * Leaf: Z, r, T, V1, W_x, W_y, W_z recomputed exactly from planes / projections, identity asserted.
 *
 * Usage: ./enum686 q kmin kmax cn cd [part nparts]     search L < H*(cn/cd)*k  (strict)
 *        ./enum686 q kmin kmax =M1,M2,...               search L <= M_k (exact minima mode)
 * Output per k: cand (leaves, all planes placed, before hole filter), full (hole-free),
 *   pass (hole-free and W_x <= W_y, W_z), under (pass and L below threshold), min L, witness.
 * Counting convention: cand counts leaves BEFORE the hole filter.
 * Env DUMP686=1 prints every leaf counted in 'under'.
 * Env NOPRUNE686=1 switches the identity bound (P2) off (ablation: 'under' must not change).
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <assert.h>

typedef uint64_t u64;
static int q, QQ, H, TC, RC, AL, BE; /* AL = 3q(q+1)/2, BE = q(q+2) */
static inline int pc(u64 x) { return __builtin_popcountll(x); }

/* plane: row y in byte y (q bits, bit z) */
typedef struct { u64 m; unsigned char row[8]; int a, b, n, w, ra, cb; } Pat;
static void mk(Pat *p, u64 m) {
    p->m = m; p->ra = 0; p->cb = 0; p->n = pc(m);
    for (int y = 0; y < q; y++) { p->row[y] = (m >> (8 * y)) & 0xff; if (p->row[y]) p->ra |= 1 << y; p->cb |= p->row[y]; }
    p->a = pc(p->ra); p->b = pc(p->cb);
    int delta = (q + 1) * p->n - q - p->a * p->b;
    p->w = (q + 1) * delta - q * (2 * p->n - p->a - p->b);
}
static int wmin(int n) { int a = n < q ? n : q; int delta = (q + 1) * n - q - a * a; return (q + 1) * delta - q * (2 * n - 2 * a); }

/* permutations */
static int perm[720][8], np_;
static unsigned char cp[720][64]; /* column perm applied to a row */
static void genperm(void) {
    int p[8]; for (int i = 0; i < q; i++) p[i] = i; np_ = 0;
    for (;;) {
        memcpy(perm[np_++], p, sizeof p);
        int i = q - 2; while (i >= 0 && p[i] > p[i + 1]) i--; if (i < 0) break;
        int j = q - 1; while (p[j] < p[i]) j--; int t = p[i]; p[i] = p[j]; p[j] = t;
        for (int l = i + 1, r = q - 1; l < r; l++, r--) { t = p[l]; p[l] = p[r]; p[r] = t; }
    }
    for (int s = 0; s < np_; s++) for (int v = 0; v < (1 << q); v++) { int o = 0; for (int z = 0; z < q; z++) if (v >> z & 1) o |= 1 << perm[s][z]; cp[s][v] = o; }
}
static void transpose(const unsigned char *r, unsigned char *o) {
    for (int z = 0; z < q; z++) { int c = 0; for (int y = 0; y < q; y++) if (r[y] >> z & 1) c |= 1 << y; o[z] = c; }
}
static u64 key6(unsigned char *v) { /* sort ascending, pack s0 most significant */
    for (int i = 1; i < q; i++) { unsigned char x = v[i]; int j = i - 1; while (j >= 0 && v[j] > x) { v[j + 1] = v[j]; j--; } v[j + 1] = x; }
    u64 k = 0; for (int i = 0; i < q; i++) k = (k << 8) | v[i]; return k;
}
/* group element: transpose flag, row map rho, column perm index s */
typedef struct { int t, s; unsigned char rho[8]; } Gel;
static u64 act(const Pat *p, const Gel *g) {
    unsigned char r[8], o[8] = {0};
    if (g->t) transpose(p->row, r); else memcpy(r, p->row, 8);
    for (int y = 0; y < q; y++) o[g->rho[y]] = cp[g->s][r[y]];
    u64 m = 0; for (int y = 0; y < q; y++) m |= (u64)o[y] << (8 * y); return m;
}
/* canonical test for rows sorted ascending */
static int canonical(const unsigned char *s) {
    unsigned char v[8]; memcpy(v, s, 8); u64 key = key6(v);
    unsigned char tr[8]; transpose(s, tr);
    for (int t = 0; t < 2; t++) {
        const unsigned char *r = t ? tr : s;
        for (int si = 0; si < np_; si++) { for (int y = 0; y < q; y++) v[y] = cp[si][r[y]]; if (key6(v) < key) return 0; }
    }
    return 1;
}
static Gel *stab; static int nstab, capstab;
static void addstab(Gel g) { if (nstab == capstab) { capstab = capstab ? 2 * capstab : 1024; stab = realloc(stab, capstab * sizeof(Gel)); } stab[nstab++] = g; }
static void rhorec(const unsigned char *v, const unsigned char *s, int y, int used, Gel *g) {
    if (y == q) { addstab(*g); return; }
    for (int z = 0; z < q; z++) if (!(used >> z & 1) && s[z] == v[y]) { g->rho[y] = z; rhorec(v, s, y + 1, used | 1 << z, g); }
}
static void compute_stab(const Pat *p) {
    nstab = 0; unsigned char tr[8], v[8], w[8]; transpose(p->row, tr);
    for (int t = 0; t < 2; t++) for (int si = 0; si < np_; si++) {
        const unsigned char *r = t ? tr : p->row;
        for (int y = 0; y < q; y++) v[y] = cp[si][r[y]];
        memcpy(w, v, 8); unsigned char s2[8]; memcpy(s2, p->row, 8);
        if (key6(w) != key6(s2)) continue;
        Gel g; g.t = t; g.s = si; rhorec(v, p->row, 0, 0, &g);
    }
}

/* pattern lists for planes 2.. (size <= NMAX2) */
#define NMAX 18
static Pat *pats[NMAX]; static int npats[NMAX];
static int cmpw(const void *x, const void *y) { const Pat *a = x, *b = y; if (a->w != b->w) return a->w - b->w; return a->m < b->m ? -1 : a->m > b->m; }
static void genlist(int n, int cap) {
    int cells[64]; int nc = 0; for (int y = 0; y < q; y++) for (int z = 0; z < q; z++) cells[nc++] = 8 * y + z;
    int idx[NMAX]; int cnt = 0, capn = 1 << 16; pats[n] = malloc(capn * sizeof(Pat));
    for (int i = 0; i < n; i++) idx[i] = i;
    for (;;) {
        u64 m = 0; for (int i = 0; i < n; i++) m |= 1ULL << cells[idx[i]];
        Pat p; mk(&p, m); assert(p.w >= wmin(n));
        if (p.w <= cap) { if (cnt == capn) { capn *= 2; pats[n] = realloc(pats[n], capn * sizeof(Pat)); } pats[n][cnt++] = p; }
        int i = n - 1; while (i >= 0 && idx[i] == nc - n + i) i--; if (i < 0) break;
        idx[i]++; for (int j = i + 1; j < n; j++) idx[j] = idx[j - 1] + 1;
    }
    qsort(pats[n], cnt, sizeof(Pat), cmpw); npats[n] = cnt;
}

/* P1 representatives of size n (all, w filtered later) */
static Pat *reps[NMAX]; static int nreps[NMAX];
static void repsrec(int n, int y, int lo, int left, unsigned char *s, Pat **out, int *cnt, int *capn) {
    if (y == q) { if (left) return; if (!canonical(s)) return; u64 m = 0; for (int i = 0; i < q; i++) m |= (u64)s[i] << (8 * i); Pat p; mk(&p, m);
        if (*cnt == *capn) { *capn *= 2; *out = realloc(*out, *capn * sizeof(Pat)); } (*out)[(*cnt)++] = p; return; }
    for (int v = lo; v < (1 << q); v++) { int c = pc(v); if (c > left) continue; if (left - c > (q - 1 - y) * q) continue; s[y] = v; repsrec(n, y + 1, v, left - c, s, out, cnt, capn); }
}
static void genreps(int n) { unsigned char s[8] = {0}; int cnt = 0, capn = 1024; reps[n] = malloc(capn * sizeof(Pat)); repsrec(n, 0, 0, n, s, &reps[n], &cnt, &capn); nreps[n] = cnt; }

/* search state */
static int k, mm, sz[8], tail[9], rem_after[9];
static long M2;          /* search 2L <= M2 */
static int BX;           /* W_x budget */
static Pat pick[8];
static int dump;
static long long ncand, nfull, npass, nunder, nprune_c, nprune_v; static long best; static u64 bestm[8];
static long CONST2;      /* 3H(q+1)k - 3Hq(q-1) */

typedef struct { unsigned char cnt[64]; unsigned char l0[64], l1[64], l2[64], blind0[64]; int r; } St;

static long blindMin=1L<<60; static long blindBad=0, blindEq=0; static int minB, minA; static long minS;static u64 minM[8];
static void blindScore(long S,int full){
 unsigned char plane[3][8][8]={0};int cb[3][8]={0}, n[3][8]={0},union_[3][8]={0};
 for(int x=0;x<q;x++)for(int y=0;y<q;y++)for(int z=0;z<q;z++)if((pick[x].row[y]>>z)&1){
 plane[0][x][y]|=1<<z;plane[1][y][x]|=1<<z;plane[2][z][x]|=1<<y;
 cb[0][x]|=1<<z;cb[1][y]|=1<<z;cb[2][z]|=1<<y;
 union_[0][y]|=1<<z;union_[1][x]|=1<<z;union_[2][x]|=1<<y;
 n[0][x]++;n[1][y]++;n[2][z]++;
 }
 int B=0,A=0,I=0; unsigned char seen[8][8][8]={0};
 for(int i=0;i<3;i++)for(int j=0;j<q;j++){
 int m=n[i][j];if(m<2||m>=q||pc(cb[i][j])!=m)continue;
 int rq=0;for(int u=0;u<q;u++)rq+=!!plane[i][j][u];if(rq!=m)continue;
 B+=(q-m)*(q-m);
 for(int u=0;u<q;u++)if(!plane[i][j][u])for(int v=0;v<q;v++)if(!(cb[i][j]>>v&1)){
 if(union_[i][u]>>v&1) A++;
 else { unsigned char *w=i==0?&seen[j][u][v]:i==1?&seen[u][j][v]:&seen[u][v][j]; if(!*w){*w=1;I++;}}
 }
 }
 long v=(q==5?15:10)*(I-(q-1)*A)+(q==5?9:9)*S-(q==5?95:135)*k;
 if(v<0)blindBad++;
 if(S==0)blindEq++;
 if(v<blindMin){blindMin=v;minB=I;minA=A;minS=S;for(int i=0;i<q;i++)minM[i]=pick[i].m;}
}


static long curLB[9]; static long long unsound, wouldprune, audited, wouldprune_under; static long minslack=1L<<60;
static long own_target(void) {
  /* unabhaengig von blindScore: punktweise ueber w und die drei Ebenen durch w */
  unsigned char P[6][6][6]; memset(P,0,sizeof P);
  for(int x=0;x<q;x++)for(int y=0;y<q;y++)for(int z=0;z<q;z++)P[x][y][z]=(pick[x].row[y]>>z)&1;
  int lx[6][6]={{0}},ly[6][6]={{0}},lz[6][6]={{0}};
  for(int x=0;x<q;x++)for(int y=0;y<q;y++)for(int z=0;z<q;z++)if(P[x][y][z]){lx[y][z]++;ly[x][z]++;lz[x][y]++;}
  int gd[3][6];
  for(int d=0;d<3;d++)for(int v=0;v<q;v++){int ua=0,ub=0,n=0;
    for(int s=0;s<q;s++)for(int t=0;t<q;t++){int on=d==0?P[v][s][t]:d==1?P[s][v][t]:P[s][t][v]; if(on){n++;ua|=1<<s;ub|=1<<t;}}
    gd[d][v]= n>=2 && n<=q-1 && __builtin_popcount(ua)==n && __builtin_popcount(ub)==n;}
  long Z=0,r=0,T=0,A=0,I=0;
  for(int d=0;d<3;d++)for(int v=0;v<q;v++){int ua=0,ub=0,n=0;
    for(int s=0;s<q;s++)for(int t=0;t<q;t++){int on=d==0?P[v][s][t]:d==1?P[s][v][t]:P[s][t][v]; if(on){n++;ua|=1<<s;ub|=1<<t;}}
    Z+=(q+1)*n-q-__builtin_popcount(ua)*__builtin_popcount(ub);}
  for(int s=0;s<q;s++)for(int t=0;t<q;t++){if(lx[s][t]>1)r+=lx[s][t]-1; if(ly[s][t]>1)r+=ly[s][t]-1; if(lz[s][t]>1)r+=lz[s][t]-1;}
  for(int x=0;x<q;x++)for(int y=0;y<q;y++)for(int z=0;z<q;z++){ if(P[x][y][z])continue;
    int ox=lx[y][z]>0,oy=ly[x][z]>0,oz=lz[x][y]>0,D=ox+oy+oz,any=0; if(D==3)T++;
    if(gd[0][x]&&!oy&&!oz){any=1;if(ox)A++;}
    if(gd[1][y]&&!ox&&!oz){any=1;if(oy)A++;}
    if(gd[2][z]&&!ox&&!oy){any=1;if(oz)A++;}
    if(any&&D==0)I++; }
  long S=28*Z+63*T-48*r-168L*k;
  return 10*(I-5*A)+9*S-135L*k;
}
static void leaf(void) {
    ncand++;
    int U[8] = {0}, A = 0, B = 0; int cellc[64] = {0};
    for (int x = 0; x < q; x++) { A |= pick[x].ra; B |= pick[x].cb; for (int y = 0; y < q; y++) { U[y] |= pick[x].row[y]; for (int z = 0; z < q; z++) if (pick[x].row[y] >> z & 1) cellc[8 * y + z]++; } }
    int full = (1 << q) - 1; if (A != full || B != full) return;
    nfull++;
    { long v = own_target(); audited++; if (v < curLB[q-1]) unsound++;
      if (curLB[q-1] >= 0) { wouldprune++; } if (v - curLB[q-1] < minslack) minslack = v - curLB[q-1]; }
    long Z = 0, rr = 0, Wx = 0, Wy = 0, Wz = 0;
    for (int x = 0; x < q; x++) { int n = pick[x].n, a = pick[x].a, b = pick[x].b; Z += (q + 1) * n - q - a * b; rr += 2 * n - a - b; Wx += pick[x].w; }
    for (int y = 0; y < q; y++) { int n = 0, a = 0; for (int x = 0; x < q; x++) { n += pc(pick[x].row[y]); if (pick[x].row[y]) a++; } int b = pc(U[y]);
        int d = (q + 1) * n - q - a * b; Z += d; rr += 2 * n - a - b; Wy += (q + 1) * d - q * (2 * n - a - b); }
    for (int z = 0; z < q; z++) { int n = 0, a = 0, b = 0; for (int x = 0; x < q; x++) { int c = 0; for (int y = 0; y < q; y++) c += pick[x].row[y] >> z & 1; n += c; if (c) a++; }
        for (int y = 0; y < q; y++) if (U[y] >> z & 1) b++;
        int d = (q + 1) * n - q - a * b; Z += d; rr += 2 * n - a - b; Wz += (q + 1) * d - q * (2 * n - a - b); }
    assert(rr % 2 == 0); long r = rr / 2;
    long T = -mm, V1 = 0;
    for (int x = 0; x < q; x++) for (int y = 0; y < q; y++) {
        int zl = pick[x].row[y] ? full : 0, yl = pick[x].cb, xl = U[y];
        T += pc(zl & yl & xl); V1 += pc((zl ^ yl ^ xl) & ~(zl & yl & xl) & full);
    }
    long L2 = 2 * ((long)H * Z + (long)AL * T - (long)BE * r);
    assert(2 * Z == 3L * (q + 1) * k - 3L * q * (q - 1) + q * r + V1 - 3 * T);
    assert(L2 == (q + 2) * (Wx + Wy + Wz) + 3L * q * (q + 1) * T);
    assert(L2 == CONST2 + (long)RC * r + (long)H * V1 + (long)TC * T);
    if (Wx > Wy || Wx > Wz) return;
    npass++;
    if (L2 <= M2 && dump) { printf("DUMP k=%d 2L=%ld Z=%ld r=%ld T=%ld V1=%ld planes", k, L2, Z, r, T, V1); for (int i = 0; i < q; i++) printf(" %012llx", (unsigned long long)pick[i].m); printf("\n"); }
    if (L2 <= M2 && curLB[q-1] >= 0) wouldprune_under++;
    if (L2 <= M2) { blindScore(L2/2-H*q*k, full); nunder++; if (L2 < best) { best = L2; for (int i = 0; i < q; i++) bestm[i] = pick[i].m; } }
}

static void addplane(St *s, const Pat *p) {
    for (int y = 0; y < q; y++) for (int z = 0; z < q; z++) {
        int c = 8 * y + z;
        if (p->row[y] >> z & 1) { s->cnt[c]++; continue; }
        int l = (p->row[y] ? 1 : 0) + (p->cb >> z & 1);
        if (l == 0) {s->l0[c]++; if(p->n>=2&&p->n<q&&p->a==p->n&&p->b==p->n)s->blind0[c]++;} else if (l == 1) s->l1[c]++; else s->l2[c]++;
    }
    s->r += 2 * p->n - p->a - p->b; /* in-plane line repeats of x-plane (y- and z-lines) */
}
/* lower bound on 2L given filled planes; j = points still to place */
static int noprune;
static long blind_lb(const St *s,int j) {
 long base=9L*(126*k-1260);int extra[64],nn=0;
 int r=s->r;
 for(int y=0;y<q;y++)for(int z=0;z<q;z++){
   int c=8*y+z;
   int inside=76*s->l0[c]+189*s->l2[c], outside=76*s->l1[c]+10*s->blind0[c];
   if(s->cnt[c]){base+=inside;r+=s->cnt[c]-1;}
   else {base+=outside;if(outside>inside)extra[nn++]=outside-inside;}
 }
 base+=324L*r;
 for(int i=0;i<j&&i<nn;i++){
   for(int h=i+1;h<nn;h++)if(extra[h]>extra[i]){int t=extra[i];extra[i]=extra[h];extra[h]=t;}
   base-=extra[i];
 }
 return base-135L*k;
}
static int blind_proves(const St *s,int j){(void)s;(void)j;return 0;}

static long lb2(const St *s, int j) {
    if (noprune) return -(1L << 60);
    long base = CONST2; int xr = 0; long gains[64]; int ng = 0;
    for (int y = 0; y < q; y++) for (int z = 0; z < q; z++) {
        int c = 8 * y + z;
        if (s->cnt[c] > 1) xr += s->cnt[c] - 1;
        long fin = (long)H * s->l0[c] + (long)TC * s->l2[c], fout = (long)H * s->l1[c];
        if (s->cnt[c]) base += fin; else { base += fout; if (fout > fin) gains[ng++] = fout - fin; }
    }
    base += (long)RC * (s->r + xr);
    if (j > 0 && ng > 0) {
        if (j >= ng) { for (int i = 0; i < ng; i++) base -= gains[i]; }
        else { for (int t = 0; t < j; t++) { int bi = 0; for (int i = 1; i < ng; i++) if (gains[i] > gains[bi]) bi = i; base -= gains[bi]; gains[bi] = -1; } }
    }
    return base;
}

static Pat *p2list; static int np2;
static void dfs(int i, int wsum, const St *s) {
    if (i == q) { leaf(); return; }
    int cap = BX - wsum - tail[i + 1];
    if (cap < 0) return;
    const Pat *L; int nL;
    if (i == 1) { L = p2list; nL = np2; } else { L = pats[sz[i]]; nL = npats[sz[i]]; }
    for (int t = 0; t < nL; t++) {
        const Pat *p = &L[t];
        if (p->w > cap) break;
        if (i >= 2 && sz[i] == sz[i - 1] && p->m < pick[i - 1].m) continue;
        St s2 = *s; addplane(&s2, p);
        if (lb2(&s2, rem_after[i]) > M2 || blind_proves(&s2,rem_after[i])) { nprune_v++; continue; }
        { long b = blind_lb(&s2, rem_after[i]); curLB[i] = b > curLB[i-1] ? b : curLB[i-1]; }
        pick[i] = *p; dfs(i + 1, wsum + p->w, &s2);
    }
}

static int part, nparts; static long long p1counter;
static void profile(void) {
    tail[q] = 0; for (int i = q - 1; i >= 0; i--) tail[i] = tail[i + 1] + wmin(sz[i]);
    rem_after[q - 1] = 0; for (int i = q - 2; i >= 0; i--) rem_after[i] = rem_after[i + 1] + sz[i + 1];
    if (tail[0] > BX) return;
    long long c0 = ncand, f0 = nfull, pa0 = npass, u0 = nunder;
    for (int t = 0; t < nreps[sz[0]]; t++) {
        Pat *p1 = &reps[sz[0]][t];
        if (p1->w + tail[1] > BX) continue;
        if (nparts > 1 && (p1counter++ % nparts) != part) continue;
        St s; memset(&s, 0, sizeof s); addplane(&s, p1);
        if (lb2(&s, rem_after[0]) > M2 || blind_proves(&s,rem_after[0])) { nprune_v++; continue; }
        curLB[0] = blind_lb(&s, rem_after[0]);
        pick[0] = *p1;
        compute_stab(p1);
        int cap = BX - p1->w - tail[2];
        np2 = 0; p2list = realloc(p2list, (npats[sz[1]] + 1) * sizeof(Pat));
        for (int u = 0; u < npats[sz[1]]; u++) { Pat *p = &pats[sz[1]][u]; if (p->w > cap) break; int ok = 1;
            for (int g = 0; g < nstab; g++) if (act(p, &stab[g]) < p->m) { ok = 0; break; }
            if (ok) p2list[np2++] = *p; }
        dfs(1, p1->w, &s);
    }
    fprintf(stderr, "k=%d profile", k); for (int i = 0; i < q; i++) fprintf(stderr, " %d", sz[i]);
    fprintf(stderr, " cand=%lld full=%lld pass=%lld under=%lld\n", ncand - c0, nfull - f0, npass - pa0, nunder - u0);
}
static void parts(int i, int left, int maxn) {
    if (i == q) { if (!left) profile(); return; }
    for (int n = 1; n <= maxn && n <= left - (q - 1 - i); n++) { sz[i] = n; parts(i + 1, left - n, n); }
}

int main(int argc, char **argv) {
    if (argc < 5) { fprintf(stderr, "usage\n"); return 1; }
    q = atoi(argv[1]); int kmin = atoi(argv[2]), kmax = atoi(argv[3]);
    assert(q >= 3 && q <= 6);
    H = (q + 1) * (q + 2) / 2; AL = 3 * q * (q + 1) / 2; BE = q * (q + 2);
    RC = q * (q + 2) * (q - 3) / 2; TC = 3 * (q + 1) * (q - 2) / 2;
    long Mk[64]; long cn = 0, cd = 1; int exact = 0;
    if (argv[4][0] == '=') { exact = 1; char *s = argv[4] + 1; for (int kk = kmin; kk <= kmax; kk++) { Mk[kk] = strtol(s, &s, 10); if (*s == ',') s++; } }
    else { cn = atol(argv[4]); cd = atol(argv[5]); }
    int ai = exact ? 5 : 6; part = 0; nparts = 1;
    if (argc > ai + 1) { part = atoi(argv[ai]); nparts = atoi(argv[ai + 1]); }
    dump = getenv("DUMP686") != NULL; noprune = getenv("NOPRUNE686") != NULL; if (noprune) fprintf(stderr, "identity pruning OFF\n");
    genperm();
    /* M2 per k: exact: 2L <= 2M ; strict: L < H c k  <=>  2L*cd < 2 H cn k  <=> 2L <= ceil(2Hcnk/cd)-1 */
    int maxBX = 0; long M2k[64];
    for (int kk = kmin; kk <= kmax; kk++) {
        M2k[kk] = exact ? 2 * Mk[kk] : (2L * H * cn * kk + cd - 1) / cd - 1;
        int bx = (int)(M2k[kk] / (3 * (q + 2))); if (bx > maxBX) maxBX = bx;
    }
    int nmax2 = 0; for (int kk = kmin; kk <= kmax; kk++) { int m = q + kk; int n2 = (m - (q - 2)) / 2; if (n2 > nmax2) nmax2 = n2; }
    for (int n = 1; n <= nmax2; n++) genlist(n, maxBX);
    int nmax1 = kmax + 1; assert(nmax1 < NMAX);
    for (int n = 1; n <= nmax1; n++) genreps(n);
    for (int n = 1; n <= nmax1; n++) fprintf(stderr, "reps[%d]=%d  list[%d]=%d\n", n, nreps[n], n, n <= nmax2 ? npats[n] : -1);
    for (k = kmin; k <= kmax; k++) {
        mm = q + k; M2 = M2k[k]; BX = (int)(M2 / (3 * (q + 2)));
        CONST2 = 3L * H * (q + 1) * k - 3L * H * q * (q - 1);
        ncand = nfull = npass = nunder = nprune_v = 0; best = 1L << 60; memset(bestm, 0, sizeof bestm); p1counter = 0;
        blindMin=1L<<60;blindBad=blindEq=0;unsound=wouldprune=audited=wouldprune_under=0;minslack=1L<<60;parts(0, mm, mm);
 printf("AUDIT k=%d audited=%lld unsound=%lld wouldprune=%lld wouldprune_under=%lld min(v-LB)=%ld\n",k,audited,unsound,wouldprune,wouldprune_under,minslack);
 if(nunder){printf("BLIND k=%d min=%ld bad=%ld eq=%ld S=%ld I=%d A=%d witness",k,blindMin,blindBad,blindEq,minS,minB,minA);for(int i=0;i<q;i++)printf(" %012llx",(unsigned long long)minM[i]);puts("");}
        printf("q=%d k=%d M2=%ld BX=%d cand=%lld full=%lld pass=%lld under=%lld min2L=%ld witness", q, k, M2, BX, ncand, nfull, npass, nunder, best == (1L << 60) ? -1 : best);
        for (int i = 0; i < q; i++) printf(" %012llx", (unsigned long long)bestm[i]);
        printf("\n"); fflush(stdout);
    }
    return 0;
}
