/* F1 second check (own code). For k in [KMIN,KMAX], q in [2,QMAX] list all m with
 *   (W1) m >= 2 and k(m-1) > q-1                 (strict lower bound)
 *   (W2) 2m <= q+1  (k>=4)   /   2m <= q-1  (k=3)   (cap C2 resp. D.4); argv[4]=1 relaxes k=3 to 2m<=q+1
 *   (W3) k(m-1)(Jm - q^2) >= (q-1) J m          (n0 >= 0), J = (q+1)(q+2)/2
 *   (W4) D0 = Jm - k(m-1) divides k*q^q
 * Method: plain loop over every m in the window (no divisor enumeration).
 * (W4) test: strip from D0 every prime factor of q completely -> rem.
 *   For q >= 64: v_p(D0) <= 63 < q <= q*v_p(q), so (W4) <=> rem | k.
 *   For q < 64: exact test k*q^q mod D0 == 0 by 128-bit modular exponentiation.
 * Both tests are also cross-run on q < 2000 and must agree.
 * Output: one line per surviving (k,q,m) plus per-k counts of window sizes. */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
typedef unsigned __int128 u128; typedef uint64_t u64;
static int primes_of(u64 q, u64 *p){int n=0;for(u64 d=2;d*d<=q;d++) if(q%d==0){p[n++]=d;while(q%d==0)q/=d;} if(q>1)p[n++]=q;return n;}
static int exact(u64 k,u64 q,u64 D){ /* k*q^q mod D == 0 */
  u128 r=1%D,b=q%D; u64 e=q; while(e){ if(e&1) r=(r*b)%D; b=(b*b)%D; e>>=1;} return (u64)((r*(u128)k)%D)==0; }
int main(int argc,char**argv){
  u64 QMAX=argc>1?strtoull(argv[1],0,10):100000; int KMIN=argc>2?atoi(argv[2]):3, KMAX=argc>3?atoi(argv[3]):8; int RELAX3=argc>4?atoi(argv[4]):0; /* 1: use cap 2m<=q+1 also for k=3 (sensitivity run) */
  for(int k=KMIN;k<=KMAX;k++){
    u64 npairs=0, nwin=0, nmism=0;
    for(u64 q=2;q<=QMAX;q++){
      u64 J=(q+1)*(q+2)/2, P[16]; int np=primes_of(q,P);
      u64 mmax = (k==3 && !RELAX3)? (q-1)/2 : (q+1)/2;   /* floor; q>=2 */
      if(k==3 && q<3) continue;
      for(u64 m=2;m<=mmax;m++){
        if(!((u64)k*(m-1) > q-1)) continue;                                   /* W1 */
        u128 lhs=(u128)k*(m-1)*((u128)J*m-(u128)q*q), rhs=(u128)(q-1)*J*m;
        if((u128)J*m < (u128)q*q || lhs<rhs) continue;                         /* W3 */
        nwin++;
        u64 D=J*m-(u64)k*(m-1); int ok;
        if(q<64) ok=exact(k,q,D);
        else { u64 rem=D; for(int i=0;i<np;i++) while(rem%P[i]==0) rem/=P[i]; ok=((u64)k%rem==0);
               if(q<2000 && ok!=exact(k,q,D)) {nmism++;} }
        if(ok){ npairs++; printf("PAIR k=%d q=%llu m=%llu D0=%llu H1=k*q^q/D0\n",k,(unsigned long long)q,(unsigned long long)m,(unsigned long long)D); }
      }
    }
    printf("SUMMARY k=%d qmax=%llu window_pairs_before_divisibility=%llu survivors=%llu method_mismatch_q<2000=%llu\n",k,(unsigned long long)QMAX,(unsigned long long)nwin,(unsigned long long)npairs,(unsigned long long)nmism);
    fflush(stdout);
  }
  return 0;
}
