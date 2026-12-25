/*
 * construct_shball_q7.c -- Constructive shadow-ball (r_0 + C(S,2) shadows of e_0,
 * plus subset/merged shadow-balls) optimizer for q = 7 in [7]^7 around C_RS.
 *
 * Key discovery: For e_0 = r_0 + e_0_dir (d(e_0, r_0) = 1), letting
 *   R = {r_0} u { sh_{i,j}(e_0) : i, j in S, |S| = s }
 * gives |R| = 1 + C(s, 2) where e_0 simultaneously covers ALL 6+C(s,2) faces
 * of r_0 and the {i,j}-faces of all C(s,2) shadows!
 *
 * With d=1 + d=2 conflict-free set-cover SA, we optimize |E| (minimizing c_T = |E|-|R|)
 * for s = 2, 3, 4 (in window c_T <= 28), s = 5, 6 (context), AND merged 2-ball /
 * partial-shadow clusters aiming for c_T <= 28 with maximum M/c_T!
 *
 * Compile: gcc -O3 -Wall -Wextra construct_shball_q7.c -lm -o construct_shball_q7
 * Usage:   ./construct_shball_q7 <outdir> [secs_per_config]
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <math.h>
#include <time.h>
#include "blossom_sparse.h"

#define Q7 7
#define Q7_Q 16807
#define Q7_N 823543
#define Q7_P 21
#define MAX_R 64
#define MAX_E 256

static const int inv7[7] = {0,1,4,5,2,3,6};
static const uint8_t pair_i[Q7_P] = {0,0,0,0,0,0, 1,1,1,1,1, 2,2,2,2, 3,3,3, 4,4, 5};
static const uint8_t pair_j[Q7_P] = {1,2,3,4,5,6, 2,3,4,5,6, 3,4,5,6, 4,5,6, 5,6, 6};
static const int pow7[7] = {117649,16807,2401,343,49,7,1};

static uint8_t rs_words[Q7_Q][7];
static int rs_enc[Q7_Q], word_to_rs[Q7_N], word_d1_rs[Q7_N];
static uint16_t rs_fid[Q7_Q][Q7_P];

static inline int enc7(const uint8_t w[7]){return (((((w[0]*7+w[1])*7+w[2])*7+w[3])*7+w[4])*7+w[5])*7+w[6];}
static inline void dec7(int w, uint8_t o[7]){for(int i=6;i>=0;i--){o[i]=(uint8_t)(w%7);w/=7;}}
static inline int fid(const uint8_t w[7], int p){int pi=pair_i[p],pj=pair_j[p],x=0;for(int k=0;k<7;k++)if(k!=pi&&k!=pj)x=x*7+w[k];return x;}
static inline int dist7(const uint8_t a[7], const uint8_t b[7]){return (a[0]!=b[0])+(a[1]!=b[1])+(a[2]!=b[2])+(a[3]!=b[3])+(a[4]!=b[4])+(a[5]!=b[5])+(a[6]!=b[6]);}

static uint64_t rng = 2026122599ULL;
static inline uint64_t ru(void){rng^=rng<<13;rng^=rng>>7;rng^=rng<<17;return rng;}
static inline int ri(int b){return (int)(ru()%(uint64_t)b);}
static double now_sec(void){struct timespec ts;clock_gettime(CLOCK_MONOTONIC,&ts);return ts.tv_sec+ts.tv_nsec*1e-9;}

static void init_rs(void){
    memset(word_to_rs,-1,sizeof(word_to_rs)); memset(word_d1_rs,-1,sizeof(word_d1_rs));
    int idx=0;
    for(int x0=0;x0<7;x0++)for(int x1=0;x1<7;x1++)for(int x2=0;x2<7;x2++)
    for(int x3=0;x3<7;x3++)for(int x4=0;x4<7;x4++){
        int s0=(x0+x1+x2+x3+x4)%7, s1=(x1+2*x2+3*x3+4*x4)%7, x6=(5*s0-s1+7)%7, x5=(14-s0-x6)%7;
        uint8_t a[7]={x0,x1,x2,x3,x4,x5,x6}; memcpy(rs_words[idx],a,7);
        int e=enc7(a); rs_enc[idx]=e; word_to_rs[e]=idx;
        for(int p=0;p<Q7_P;p++) rs_fid[idx][p]=(uint16_t)fid(a,p);
        idx++;
    }
    for(int i=0;i<Q7_Q;i++){
        int e=rs_enc[i]; const uint8_t *w=rs_words[i];
        for(int c=0;c<7;c++) for(int s=0;s<7;s++) if(s!=w[c]) word_d1_rs[e+(s-w[c])*pow7[c]]=i;
    }
}

static uint8_t f_in_R[Q7_P][Q7_Q], f_cnt[Q7_P][Q7_Q], d1_deg[Q7_N];
static int r_pos[Q7_Q], r_list[MAX_R], rn;
static int e_pos[Q7_N], e_list[MAX_E], en;
static int holes, bad, d1p;

static void clear_st(void){
    memset(f_in_R,0,sizeof(f_in_R)); memset(f_cnt,0,sizeof(f_cnt)); memset(d1_deg,0,sizeof(d1_deg));
    memset(r_pos,-1,sizeof(r_pos)); memset(e_pos,-1,sizeof(e_pos));
    rn=en=holes=bad=d1p=0;
}
static void add_R(int r){
    if(r_pos[r]>=0) return;
    r_pos[r]=rn; r_list[rn++]=r;
    for(int p=0;p<Q7_P;p++){int f=rs_fid[r][p]; f_in_R[p][f]=1; if(!f_cnt[p][f]) holes++;}
}
static void add_E(int w){
    uint8_t a[7]; dec7(w,a);
    e_pos[w]=en; e_list[en++]=w;
    int nb=word_d1_rs[w]; if(nb>=0 && r_pos[nb]<0) bad++;
    d1p+=d1_deg[w];
    for(int c=0;c<7;c++) for(int s=0;s<7;s++) if(s!=a[c]) d1_deg[w+(s-a[c])*pow7[c]]++;
    for(int p=0;p<Q7_P;p++){int f=fid(a,p); if(f_in_R[p][f]&&!f_cnt[p][f]) holes--; f_cnt[p][f]++;}
}
static void rem_E(int w){
    uint8_t a[7]; dec7(w,a);
    int i=e_pos[w], l=e_list[--en]; e_list[i]=l; e_pos[l]=i; e_pos[w]=-1;
    int nb=word_d1_rs[w]; if(nb>=0 && r_pos[nb]<0) bad--;
    for(int c=0;c<7;c++) for(int s=0;s<7;s++) if(s!=a[c]) d1_deg[w+(s-a[c])*pow7[c]]--;
    d1p-=d1_deg[w];
    for(int p=0;p<Q7_P;p++){int f=fid(a,p); f_cnt[p][f]--; if(f_in_R[p][f]&&!f_cnt[p][f]) holes++;}
}

static int rs_to_vid[Q7_Q];
static int compute_matching(const int *best_e, int bn){
    memset(rs_to_vid,-1,sizeof(rs_to_vid));
    int n_vid = bn;
    SpGraph g; spg_init(&g, bn + 21*bn + 16, bn*25 + 64);
    uint8_t ec[MAX_E][7];
    for(int i=0;i<bn;i++) dec7(best_e[i], ec[i]);
    for(int i=0;i<bn;i++) for(int j=i+1;j<bn;j++) if(dist7(ec[i],ec[j])==2) spg_add_edge(&g,i,j);
    for(int i=0;i<bn;i++){
        const uint8_t *a=ec[i]; int s0=0,s1=0;
        for(int k=0;k<7;k++){s0+=a[k]; s1+=k*a[k];} s0%=7; s1%=7;
        for(int p=0;p<Q7_P;p++){
            int ci=pair_i[p], cj=pair_j[p];
            int dj=(((s1-ci*s0)%7+7)*inv7[cj-ci])%7, di=(s0-dj+7)%7;
            if(!di||!dj) continue;
            uint8_t b[7]; memcpy(b,a,7); b[ci]=(a[ci]-di+7)%7; b[cj]=(a[cj]-dj+7)%7;
            int r=word_to_rs[enc7(b)];
            if(r>=0 && r_pos[r]<0){
                int v=rs_to_vid[r]; if(v<0){v=n_vid++; rs_to_vid[r]=v;}
                spg_add_edge(&g,i,v);
            }
        }
    }
    g.n=n_vid; int m=sp_blossom_max_matching(&g,NULL); spg_free(&g); return m;
}

/* Optimize conflict-free cover E for fixed R (with optional pinned words in E) */
static void optimize_R(const char *tag, const int *pins, int n_pins, int trials, const char *outdir){
    /* Build candidate set: all d=1 neighbors of R + all d=2 words between pairs of R at dist 3 or 4! */
    static int cands[8192]; int nc=0;
    static uint8_t seen[Q7_N]; memset(seen,0,sizeof(seen));
    for(int i=0;i<n_pins;i++){ add_E(pins[i]); seen[pins[i]]=1; }
    for(int i=0;i<rn;i++){
        const uint8_t *w=rs_words[r_list[i]];
        for(int c=0;c<7;c++) for(int s=0;s<7;s++) if(s!=w[c]){
            uint8_t b[7]; memcpy(b,w,7); b[c]=(uint8_t)s; int e=enc7(b);
            if(seen[e]||word_to_rs[e]>=0) continue;
            int nb=word_d1_rs[e]; if(nb>=0 && r_pos[nb]<0) continue;
            seen[e]=1; if(nc<8192) cands[nc++]=e;
        }
    }
    /* Also add d=2 words between R-pairs at dist 3 (or 4) with no bad d=1 neighbor! */
    for(int i=0;i<rn;i++) for(int j=i+1;j<rn;j++){
        const uint8_t *a=rs_words[r_list[i]], *b=rs_words[r_list[j]];
        int df[7], nd=0;
        for(int k=0;k<7;k++) if(a[k]!=b[k]) df[nd++]=k;
        if(nd==3){
            for(int t=0;t<3;t++){
                uint8_t u[7]; memcpy(u,a,7); u[df[t]]=b[df[t]]; int e=enc7(u);
                if(!seen[e] && word_to_rs[e]<0 && (word_d1_rs[e]<0 || r_pos[word_d1_rs[e]]>=0)){
                    seen[e]=1; if(nc<8192) cands[nc++]=e;
                }
                memcpy(u,b,7); u[df[t]]=a[df[t]]; e=enc7(u);
                if(!seen[e] && word_to_rs[e]<0 && (word_d1_rs[e]<0 || r_pos[word_d1_rs[e]]>=0)){
                    seen[e]=1; if(nc<8192) cands[nc++]=e;
                }
            }
        }
    }

    int best_E=999, best_list[MAX_E];
    int n_cov_needed = 0;
    for(int trial=0; trial<trials; trial++){
        while(en > 0) rem_E(e_list[en-1]);
        int use_pins = (trial < trials * 3 / 4);
        if(use_pins){
            for(int i=0;i<n_pins;i++) if(e_pos[pins[i]]<0) add_E(pins[i]);
        }
        while(holes > 0 && en < MAX_E - 1){
            int bg=-1, pool[64], np=0;
            for(int i=0;i<nc;i++){
                int w=cands[i]; if(e_pos[w]>=0 || d1_deg[w]>0) continue;
                uint8_t b[7]; dec7(w,b); int g=0;
                for(int p=0;p<Q7_P;p++){int f=fid(b,p); if(f_in_R[p][f]&&!f_cnt[p][f]) g++;}
                if(g>bg){bg=g;pool[0]=w;np=1;} else if(g==bg && np<64) pool[np++]=w;
            }
            if(bg<=0) break;
            add_E(pool[ri(np)]);
        }
        if(holes==0 && bad==0 && d1p==0){
            /* Delete redundant words using stable snapshot */
            int snap[MAX_E], nsnap = en;
            memcpy(snap, e_list, (size_t)nsnap * sizeof(int));
            for(int i=nsnap-1;i>=0;i--){
                int w=snap[i];
                if(e_pos[w]<0) continue;
                rem_E(w);
                if(holes>0) add_E(w);
            }
            /* Quick 1-for-2 local improvement only on promising covers */
            if(en <= best_E + 2){
                int improved=1;
                while(improved){
                    improved=0;
                    nsnap = en;
                    memcpy(snap, e_list, (size_t)nsnap * sizeof(int));
                    for(int i=0;i<nsnap && !improved;i++){
                        int w1=snap[i];
                        if(e_pos[w1]<0) continue;
                        for(int j=i+1;j<nsnap && !improved;j++){
                            int w2=snap[j];
                            if(w2==w1 || e_pos[w2]<0) continue;
                            rem_E(w2); rem_E(w1);
                            int found_r=-1;
                            for(int c=0;c<nc;c++){
                                int wc=cands[c]; if(e_pos[wc]>=0 || d1_deg[wc]>0) continue;
                                uint8_t b[7]; dec7(wc,b); int g=0;
                                for(int p=0;p<Q7_P;p++){int f=fid(b,p); if(f_in_R[p][f]&&!f_cnt[p][f]) g++;}
                                if(g==holes){found_r=wc;break;}
                            }
                            if(found_r>=0){ add_E(found_r); improved=1; }
                            else { add_E(w1); add_E(w2); }
                        }
                    }
                }
            }
            if(holes==0 && bad==0 && d1p==0 && en < best_E){
                best_E=en; memcpy(best_list, e_list, en*sizeof(int));
            }
        }
        n_cov_needed++;
    }
    if(best_E < 999){
        int M = compute_matching(best_list, best_E);
        int c = best_E - rn, D = c + 2*rn;
        printf("%-18s: |R|=%2d |E|=%2d c=%2d D_RS=%3d M=%2d M/c=%.5f ub=%.5f (cands=%d)\n",
               tag, rn, best_E, c, D, M, (double)M/c, (double)(c+D)/(2.0*c), nc);
        fflush(stdout);
        char path[512];
        snprintf(path, sizeof(path), "%s/q7_%s_c%02d_R%03d_D%03d_M%03d.txt", outdir, tag, c, rn, D, M);
        FILE *fp = fopen(path, "w");
        if(fp){
            fprintf(fp, "# q=7 c=%d R=%d E=%d D_RS=%d M=%d mode=%s\n", c, rn, best_E, D, M, tag);
            for(int i=0;i<rn;i++){const uint8_t *w=rs_words[r_list[i]]; fprintf(fp,"R %d %d %d %d %d %d %d\n",w[0],w[1],w[2],w[3],w[4],w[5],w[6]);}
            for(int i=0;i<best_E;i++){uint8_t w[7];dec7(best_list[i],w); fprintf(fp,"E %d %d %d %d %d %d %d\n",w[0],w[1],w[2],w[3],w[4],w[5],w[6]);}
            fclose(fp);
        }
    } else {
        printf("%-18s: FAIL |R|=%2d\n", tag, rn);
    }
}

static void add_shball(const uint8_t e0[7], int dir_col, const int *S_cols, int S_len){
    int s0=0,s1=0; for(int k=0;k<7;k++){s0+=e0[k];s1+=k*e0[k];} s0%=7; s1%=7;
    if(s0!=0){
        int k=(s1*inv7[s0])%7; uint8_t b[7]; memcpy(b,e0,7); b[k]=(b[k]-s0+7)%7;
        add_R(word_to_rs[enc7(b)]);
    }
    for(int a=0;a<S_len;a++) for(int b_i=a+1;b_i<S_len;b_i++){
        int ci=S_cols[a], cj=S_cols[b_i];
        if(ci>cj){int tmp=ci;ci=cj;cj=tmp;}
        if(ci==dir_col || cj==dir_col) continue;
        int dj=(((s1-ci*s0)%7+7)*inv7[cj-ci])%7, di=(s0-dj+7)%7;
        if(!di||!dj) continue;
        uint8_t w[7]; memcpy(w,e0,7); w[ci]=(w[ci]-di+7)%7; w[cj]=(w[cj]-dj+7)%7;
        add_R(word_to_rs[enc7(w)]);
    }
}

int main(int argc, char **argv){
    const char *outdir = (argc > 1) ? argv[1] : ".";
    int trials = (argc > 2) ? atoi(argv[2]) : 250;
    init_rs();
    double t0 = now_sec();

    /* 1. Pure shadow-balls S = 2, 3, 4, 5, 6 around e0 = (1,0,0,0,0,0,0) */
    uint8_t e0[7] = {1,0,0,0,0,0,0};
    int e0_enc = enc7(e0);
    int S_all[6] = {1,2,3,4,5,6};
    for(int S=2; S<=6; S++){
        clear_st();
        add_shball(e0, 0, S_all, S);
        char tag[32]; snprintf(tag, sizeof(tag), "shball_s%d", S);
        optimize_R(tag, &e0_enc, 1, trials, outdir);
    }

    /* 2. Partial shadow-ball: s=4 minus 1, plus 1,2 from s=5 (|R|=6,8,9,10) */
    for(int extra=1; extra<=3; extra++){
        clear_st();
        add_shball(e0, 0, S_all, 4);
        /* Add first `extra` shadows using col 5 */
        int s0=1, s1=0, added=0;
        for(int a=1; a<=4 && added<extra; a++){
            int ci=a, cj=5;
            int dj=(((s1-ci*s0)%7+7)*inv7[cj-ci])%7, di=(s0-dj+7)%7;
            uint8_t w[7]; memcpy(w,e0,7); w[ci]=(w[ci]-di+7)%7; w[cj]=(w[cj]-dj+7)%7;
            add_R(word_to_rs[enc7(w)]); added++;
        }
        char tag[32]; snprintf(tag, sizeof(tag), "shball_p%d", 7+extra);
        optimize_R(tag, &e0_enc, 1, trials, outdir);
    }

    /* 3. Double shadow-ball: e0=(1,0,0,0,0,0,0) + e1=(0,1,0,0,0,0,0) sharing r0=0! */
    uint8_t e1[7] = {0,1,0,0,0,0,0};
    int pins2[2] = {e0_enc, enc7(e1)};
    int S_e0[3] = {2,3,4}, S_e1[3] = {2,3,4};
    clear_st();
    add_shball(e0, 0, S_e0, 3);
    add_shball(e1, 1, S_e1, 3);
    optimize_R("sh2ball_s3", pins2, 2, trials, outdir);

    int S_e0b[4] = {2,3,4,5}, S_e1b[4] = {2,3,4,5};
    clear_st();
    add_shball(e0, 0, S_e0b, 4);
    add_shball(e1, 1, S_e1b, 4);
    optimize_R("sh2ball_s4", pins2, 2, trials, outdir);

    /* 4. Triple shadow-ball: e0, e1, e2 sharing r0=0 on S={3,4,5}! */
    uint8_t e2[7] = {0,0,1,0,0,0,0};
    int pins3[3] = {e0_enc, enc7(e1), enc7(e2)};
    int S_3[3] = {3,4,5};
    clear_st();
    add_shball(e0, 0, S_3, 3);
    add_shball(e1, 1, S_3, 3);
    add_shball(e2, 2, S_3, 3);
    optimize_R("sh3ball_s3", pins3, 3, trials, outdir);

    /* 5. Pure shadow-set of e_pure = (1,6,0,0,0,0,0) (s0=0, s1!=0 -> NO d=1 neighbor in C_RS! 21 d=2 shadows!) */
    uint8_t ep[7] = {1,6,0,0,0,0,0};
    int ep_enc = enc7(ep);
    for(int S=3; S<=5; S++){
        clear_st();
        int s0=0, s1=6;
        for(int a=0;a<S;a++) for(int b_i=a+1;b_i<S;b_i++){
            int dj=(((s1-a*s0)%7+7)*inv7[b_i-a])%7, di=(s0-dj+7)%7;
            if(!di||!dj) continue;
            uint8_t w[7]; memcpy(w,ep,7); w[a]=(w[a]-di+7)%7; w[b_i]=(w[b_i]-dj+7)%7;
            add_R(word_to_rs[enc7(w)]);
        }
        char tag[32]; snprintf(tag, sizeof(tag), "shpure_s%d", S);
        optimize_R(tag, &ep_enc, 1, trials, outdir);
    }

    printf("Done construct_shball_q7 in %.2fs\n", now_sec()-t0);
    return 0;
}
