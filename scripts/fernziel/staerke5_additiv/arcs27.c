// Order 27 (h=3, p=3): for a translation plane given by a spread set of 3x3 matrices over F_3 and every
// unordered pair {a,b} of parallel classes (up to the stabilizer of the spread): count dual arcs of the form
// (one line from each of the 26 visible classes, no three concurrent) through tau=(L1,L2,L3),
// L1,L2 through the origin, L3 not through the origin (representatives modulo the homothety -1).
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#define Q 27
#define NC 28
#define NP 729
typedef struct{signed char m[9];}M;
static inline int md(int x){x%=3;if(x<0)x+=3;return x;}
static M mul(M a,M b){M r;for(int i=0;i<3;i++)for(int j=0;j<3;j++){int s=0;for(int k=0;k<3;k++)s+=a.m[3*i+k]*b.m[3*k+j];r.m[3*i+j]=s%3;}return r;}
static M sub(M a,M b){M r;for(int i=0;i<9;i++)r.m[i]=md(a.m[i]-b.m[i]);return r;}
static int det(M a){return md(a.m[0]*(a.m[4]*a.m[8]-a.m[5]*a.m[7])-a.m[1]*(a.m[3]*a.m[8]-a.m[5]*a.m[6])+a.m[2]*(a.m[3]*a.m[7]-a.m[4]*a.m[6]));}
static M inv(M a){M r;int di=det(a);const signed char*x=a.m;
  int c[9]={x[4]*x[8]-x[5]*x[7],-(x[3]*x[8]-x[5]*x[6]),x[3]*x[7]-x[4]*x[6],
            -(x[1]*x[8]-x[2]*x[7]),x[0]*x[8]-x[2]*x[6],-(x[0]*x[7]-x[1]*x[6]),
            x[1]*x[5]-x[2]*x[4],-(x[0]*x[5]-x[2]*x[3]),x[0]*x[4]-x[1]*x[3]};
  for(int i=0;i<3;i++)for(int j=0;j<3;j++)r.m[3*i+j]=md(c[3*j+i]*di);return r;}
static M GL[12000];static int nGL=0;
static M S0[NC];
static int lineid[NC][NP];static short inter[NC][Q][NC][Q];
static int vis[NC],nvis,chc[NC],chl[NC],nch;static unsigned long long cnt,nodes;
static void canon_pair(int A0,int B0,unsigned char*best){int first=1;unsigned char cur[Q][2];
  for(int ord=0;ord<2;ord++){int A=ord?B0:A0,B=ord?A0:B0;M S[NC];int isinf[NC];
    for(int c=0;c<Q;c++){S[c]=S0[c];isinf[c]=0;}isinf[Q]=1;memset(&S[Q],0,sizeof(M));
    if(A!=Q){M al=S[A];for(int c=0;c<=Q;c++){if(c==A)isinf[c]=1;else if(isinf[c]){isinf[c]=0;memset(&S[c],0,sizeof(M));}else S[c]=inv(sub(S[c],al));}}
    M be=S[B];for(int c=0;c<=Q;c++)if(!isinf[c])S[c]=sub(S[c],be);
    for(int C=0;C<=Q;C++){if(C==A||C==B)continue;M gi=inv(S[C]);M T[NC];int nt=0;for(int c=0;c<=Q;c++)if(!isinf[c])T[nt++]=mul(gi,S[c]);
      for(int k=0;k<nGL;k++){M P=GL[k],Pi=inv(P);
        for(int i=0;i<nt;i++){M X=mul(mul(P,T[i]),Pi);int v=X.m[0]*9+X.m[1]*3+X.m[2];cur[v][0]=X.m[3]*9+X.m[4]*3+X.m[5];cur[v][1]=X.m[6]*9+X.m[7]*3+X.m[8];}
        if(first||memcmp(cur,best,2*Q)<0){memcpy(best,cur,2*Q);first=0;}}}}}
static void dfs(uint64_t allowed[],uint64_t unass){nodes++;if(!unass){cnt++;return;}
  int best=-1,bc=1000;uint64_t u=unass;while(u){int c=__builtin_ctzll(u);u&=u-1;int k=__builtin_popcountll(allowed[c]);if(k<bc){bc=k;best=c;}}
  if(bc==0)return;uint64_t d=allowed[best];uint64_t un2=unass&~(1ULL<<best);uint64_t na[NC];
  while(d){int l=__builtin_ctzll(d);d&=d-1;memcpy(na,allowed,sizeof na);int ok=1;
    for(int i=0;i<nch&&ok;i++){int P=inter[best][l][chc[i]][chl[i]];uint64_t w=un2;while(w){int c=__builtin_ctzll(w);w&=w-1;na[c]&=~(1ULL<<lineid[c][P]);if(!na[c]){ok=0;break;}}}
    if(!ok)continue;chc[nch]=best;chl[nch]=l;nch++;dfs(na,un2);nch--;}}
static void choose(uint64_t allowed[],uint64_t*unass,int c,int l){*unass&=~(1ULL<<c);
  for(int i=0;i<nch;i++){int P=inter[c][l][chc[i]][chl[i]];uint64_t w=*unass;while(w){int cc=__builtin_ctzll(w);w&=w-1;allowed[cc]&=~(1ULL<<lineid[cc][P]);}}
  chc[nch]=c;chl[nch]=l;nch++;}
int main(int argc,char**argv){int noorbit=argc>1?atoi(argv[1]):0;int maxl3=argc>2?atoi(argv[2]):1000;
  for(int k=0;k<19683;k++){M a;int t=k;for(int i=8;i>=0;i--){a.m[i]=t%3;t/=3;}if(det(a)){ // modulo -1: first nonzero entry = 1
      int f=0;for(int i=0;i<9;i++)if(a.m[i]){f=a.m[i];break;}if(f==1)GL[nGL++]=a;}}
  int g[Q];int line=0;
  for(;;){int ok=1;for(int v=0;v<Q;v++)if(scanf("%d",&g[v])!=1){ok=0;break;}if(!ok)break;line++;
    for(int v=0;v<Q;v++){int rows[3]={v,g[v]/27,g[v]%27};for(int i=0;i<3;i++){S0[v].m[3*i]=rows[i]/9;S0[v].m[3*i+1]=(rows[i]/3)%3;S0[v].m[3*i+2]=rows[i]%3;}}
    // points (x,y), x,y in F_3^3: idx = xi*27+yi ; class Q: x=0 ; class v: y = x*S0[v]
    for(int pt=0;pt<NP;pt++){int xi=pt/27,yi=pt%27;int x[3]={xi/9,(xi/3)%3,xi%3},y[3]={yi/9,(yi/3)%3,yi%3};lineid[Q][pt]=xi;
      for(int v=0;v<Q;v++){int z[3];for(int j=0;j<3;j++){int s=0;for(int k=0;k<3;k++)s+=x[k]*S0[v].m[3*k+j];z[j]=md(y[j]-s);}lineid[v][pt]=z[0]*9+z[1]*3+z[2];}}
    for(int c1=0;c1<NC;c1++)for(int c2=0;c2<NC;c2++)if(c1!=c2)for(int pt=0;pt<NP;pt++)inter[c1][lineid[c1][pt]][c2][lineid[c2][pt]]=pt;
    static unsigned char canons[400][2*Q];int ncan=0;static int orbsz[400];
    unsigned long long hist[64];memset(hist,0,sizeof hist);unsigned long long totnodes=0,maxsum=0,minsum=~0ULL;int npairs=0,nbad=0;
    for(int a=0;a<NC;a++)for(int b=a+1;b<NC;b++){
      if(!noorbit){unsigned char cf[2*Q];canon_pair(a,b,cf);int found=-1;for(int i=0;i<ncan;i++)if(!memcmp(canons[i],cf,2*Q)){found=i;break;}
        if(found>=0){orbsz[found]++;continue;}memcpy(canons[ncan],cf,2*Q);orbsz[ncan]=1;ncan++;}
      nvis=0;for(int c=0;c<NC;c++)if(c!=a&&c!=b)vis[nvis++]=c;
      unsigned long long sum=0,mn=~0ULL,mx=0;int l1=lineid[vis[0]][0],l2=lineid[vis[1]][0];int done=0;
      for(int l3=1;l3<Q&&done<maxl3;l3++){int f=0;{int u[3]={l3/9,(l3/3)%3,l3%3};for(int i=0;i<3;i++)if(u[i]){f=u[i];break;}}if(f!=1)continue;
        uint64_t allowed[NC];uint64_t unass=0;for(int i=0;i<nvis;i++){allowed[vis[i]]=(1ULL<<Q)-1;unass|=1ULL<<vis[i];}
        nch=0;choose(allowed,&unass,vis[0],l1);choose(allowed,&unass,vis[1],l2);choose(allowed,&unass,vis[2],l3);
        cnt=0;nodes=0;dfs(allowed,unass);totnodes+=nodes;sum+=2*cnt;if(cnt<mn)mn=cnt;if(cnt>mx)mx=cnt;hist[cnt>63?63:cnt]+=2;done++;}
      npairs++;if(mn>=3)nbad++;if(sum>maxsum)maxsum=sum;if(sum<minsum)minsum=sum;
      printf("P %d %d %d sum=%llu min=%llu max=%llu\n",line,a,b,sum,mn,mx);fflush(stdout);}
    if(!noorbit){printf("O %d orbits=%d sizes:",line,ncan);int tot=0;for(int i=0;i<ncan;i++){printf(" %d",orbsz[i]);tot+=orbsz[i];}printf(" total=%d\n",tot);}
    printf("S %d pairs=%d pairs_with_min>=3:%d sum_range=[%llu,%llu] nodes=%llu hist:",line,npairs,nbad,minsum,maxsum,totnodes);for(int i=0;i<64;i++)if(hist[i])printf(" %d:%llu",i,hist[i]);printf("\n");fflush(stdout);
  }return 0;}
