/* Eigene F81-Arithmetik (Gegenlese Opus): F81 = F3[X]/(f), f primitiv, per Suche bestimmt.
   Element e = c0 + 3 c1 + 9 c2 + 27 c3 (Koeffizienten von 1, X, X^2, X^3).
   Unabhaengig von Dots Kodierung; Dots Koerper wird ueber eine explizite Einbettung abgebildet. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
static int FA[81][81], FM[81][81], FN[81], FI[81], LOGT[81], EXPT[160];
static int fpoly[4];               /* X^4 = -(f0 + f1 X + f2 X^2 + f3 X^3) */
static int dig(int e,int k){for(int i=0;i<k;i++)e/=3;return e%3;}
static int addraw(int a,int b){int r=0,p=1;for(int k=0;k<4;k++){r+=p*((dig(a,k)+dig(b,k))%3);p*=3;}return r;}
static int mulX(int a){ /* a*X mod f */
  int c[5]={0};for(int k=0;k<4;k++)c[k+1]=dig(a,k);
  for(int k=0;k<4;k++)c[k]=(c[k]+3-(c[4]*fpoly[k])%3)%3;
  return c[0]+3*c[1]+9*c[2]+27*c[3];}
static void f81_init(void){
  for(int a=0;a<81;a++)for(int b=0;b<81;b++)FA[a][b]=addraw(a,b);
  for(int code=0;code<81;code++){ /* f = X^4 + f3 X^3 + ... + f0, f0 != 0 */
    for(int k=0;k<4;k++)fpoly[k]=dig(code,k);
    if(fpoly[0]==0)continue;
    int e=1,ord=0;do{e=mulX(e);ord++;}while(e!=1&&ord<200);
    if(ord==80)break;
  }
  int e=1;for(int i=0;i<80;i++){EXPT[i]=EXPT[i+80]=e;LOGT[e]=i;e=mulX(e);}
  for(int a=0;a<81;a++)for(int b=0;b<81;b++)FM[a][b]=(a&&b)?EXPT[LOGT[a]+LOGT[b]]:0;
  for(int a=0;a<81;a++)for(int b=0;b<81;b++)if(FA[a][b]==0)FN[a]=b;
  for(int a=1;a<81;a++)FI[a]=EXPT[(80-LOGT[a])%80];
  FI[0]=0;
}
static inline int fadd(int a,int b){return FA[a][b];}
static inline int fsub(int a,int b){return FA[a][FN[b]];}
static inline int fmul(int a,int b){return FM[a][b];}
static int fpow(int a,int n){int r=1;while(n--)r=fmul(r,a);return r;}
