// Invariants for spread sets of 3x3 matrices over F_3.
// mode "hash": print an equivalence invariant (hash of multiset over ordered triples of the char-poly histogram)
// mode "stab": exact stabilizer order in GL(6,3)
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#define Q 27
typedef struct{signed char m[9];}M;
static inline int md(int x){x%=3;if(x<0)x+=3;return x;}
static M mul(M a,M b){M r;for(int i=0;i<3;i++)for(int j=0;j<3;j++){int s=0;for(int k=0;k<3;k++)s+=a.m[3*i+k]*b.m[3*k+j];r.m[3*i+j]=s%3;}return r;}
static M sub(M a,M b){M r;for(int i=0;i<9;i++)r.m[i]=md(a.m[i]-b.m[i]);return r;}
static int det(M a){return md(a.m[0]*(a.m[4]*a.m[8]-a.m[5]*a.m[7])-a.m[1]*(a.m[3]*a.m[8]-a.m[5]*a.m[6])+a.m[2]*(a.m[3]*a.m[7]-a.m[4]*a.m[6]));}
static M inv(M a){M r;int d=det(a);int di=d; // d in {1,2}, inverse of d is d
  const signed char*x=a.m;
  int c[9]={x[4]*x[8]-x[5]*x[7],-(x[3]*x[8]-x[5]*x[6]),x[3]*x[7]-x[4]*x[6],
            -(x[1]*x[8]-x[2]*x[7]),x[0]*x[8]-x[2]*x[6],-(x[0]*x[7]-x[1]*x[6]),
            x[1]*x[5]-x[2]*x[4],-(x[0]*x[5]-x[2]*x[3]),x[0]*x[4]-x[1]*x[3]};
  for(int i=0;i<3;i++)for(int j=0;j<3;j++)r.m[3*i+j]=md(c[3*j+i]*di);return r;}
static int key(M a){int k=0;for(int i=0;i<9;i++)k=k*3+a.m[i];return k;}
static int charp(M a){int tr=md(a.m[0]+a.m[4]+a.m[8]);int c2=md(a.m[0]*a.m[4]-a.m[1]*a.m[3]+a.m[0]*a.m[8]-a.m[2]*a.m[6]+a.m[4]*a.m[8]-a.m[5]*a.m[7]);return tr*9+c2*3+det(a);}
static M GL[12000];static int nGL=0;
static void renorm(const M*S0,int A,int B,M*S,int*isinf){ // components 0..26 finite, 27 = infinity
  for(int c=0;c<Q;c++){S[c]=S0[c];isinf[c]=0;}isinf[Q]=1;memset(&S[Q],0,sizeof(M));
  if(A!=Q){M al=S[A];for(int c=0;c<=Q;c++){if(c==A)isinf[c]=1;else if(isinf[c]){isinf[c]=0;memset(&S[c],0,sizeof(M));}else S[c]=inv(sub(S[c],al));}}
  M be=S[B];for(int c=0;c<=Q;c++)if(!isinf[c])S[c]=sub(S[c],be);}
int main(int argc,char**argv){int mode=argv[1][0];
  for(int k=0;k<19683;k++){M a;int t=k;for(int i=8;i>=0;i--){a.m[i]=t%3;t/=3;}if(det(a))GL[nGL++]=a;}
  int g[Q];int line=0;
  for(;;){int ok=1;for(int v=0;v<Q;v++)if(scanf("%d",&g[v])!=1){ok=0;break;}if(!ok)break;line++;
    M S0[Q+1];for(int v=0;v<Q;v++){int r2=g[v]/27,r3=g[v]%27;int rows[3]={v,r2,r3};for(int i=0;i<3;i++){S0[v].m[3*i]=rows[i]/9;S0[v].m[3*i+1]=(rows[i]/3)%3;S0[v].m[3*i+2]=rows[i]%3;}}
    M S[Q+1];int isinf[Q+1];
    if(mode=='h'){uint64_t acc1=0,acc2=0;
      for(int A=0;A<=Q;A++)for(int B=0;B<=Q;B++){if(A==B)continue;renorm(S0,A,B,S,isinf);
        for(int C=0;C<=Q;C++){if(C==A||C==B)continue;M gi=inv(S[C]);int hist[27];memset(hist,0,sizeof hist);
          for(int c=0;c<=Q;c++)if(!isinf[c])hist[charp(mul(gi,S[c]))]++;
          uint64_t h=1469598103934665603ULL;for(int i=0;i<27;i++){h^=hist[i]+1;h*=1099511628211ULL;}
          acc1+=h;acc2+=h*h+(h>>17);}}
      printf("%016llx%016llx",(unsigned long long)acc1,(unsigned long long)acc2);for(int v=0;v<Q;v++)printf(" %d",g[v]);printf("\n");}
    else{ // stabilizer order
      static unsigned char lut[19683];memset(lut,0,sizeof lut);for(int v=0;v<Q;v++)lut[key(S0[v])]=1;
      long long cnt=0;
      for(int A=0;A<=Q;A++)for(int B=0;B<=Q;B++){if(A==B)continue;renorm(S0,A,B,S,isinf);
        for(int C=0;C<=Q;C++){if(C==A||C==B)continue;M gi=inv(S[C]);M T[Q+1];int nt=0;for(int c=0;c<=Q;c++)if(!isinf[c])T[nt++]=mul(gi,S[c]);
          // quick filter: char-poly histogram must match that of S0
          for(int k=0;k<nGL;k++){M P=GL[k],Pi=inv(P);int good=1;for(int i=0;i<nt;i++){if(!lut[key(mul(mul(P,T[i]),Pi))]){good=0;break;}}cnt+=good;}}}
      printf("line %d stab=%lld K/stab=%.3f\n",line,cnt,220776192.0/cnt);fflush(stdout);}
  }
  return 0;}
