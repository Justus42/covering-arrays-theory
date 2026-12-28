// Independent full decision for one graph marking, field F7.
// Data: 48 invertible graph matrices of type 697, marks (infty,0).
// No symmetry pruning. At most one label may be omitted. Forced omissions
// and direct projective-row incidence test replace the inherited tree.
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <array>
#include <vector>
#include <algorithm>
#include <cassert>
#include <random>
#include <iostream>
using namespace std;
using U=uint64_t;
const int N=2401;
using Mat=array<int,4>;
Mat dec(int k){Mat a;for(int i=3;i>=0;i--){a[i]=k%7;k/=7;}return a;}
int mod(int x){return (x%7+7)%7;}
int enc(Mat a){int r=0;for(int x:a)r=7*r+mod(x);return r;}
int dt(int q){auto a=dec(q);return mod(a[0]*a[3]-a[1]*a[2]);}
int tr(int q){auto a=dec(q);return mod(a[0]+a[3]);}
int invs(int x){for(int y=1;y<7;y++)if(mod(x*y)==1)return y;abort();}
uint16_t mul[N][N], plusm[N][N], minusm[N][N];
int inverse[N], neg[N];
int product(int i,int j){auto a=dec(i),b=dec(j);return enc({a[0]*b[0]+a[1]*b[2],a[0]*b[1]+a[1]*b[3],a[2]*b[0]+a[3]*b[2],a[2]*b[1]+a[3]*b[3]});}
void prep(){
 for(int i=0;i<N;i++){auto a=dec(i);neg[i]=enc({-a[0],-a[1],-a[2],-a[3]});if(dt(i)){int s=invs(dt(i));inverse[i]=enc({s*a[3],-s*a[1],-s*a[2],s*a[0]});}
 for(int j=0;j<N;j++){auto b=dec(j);plusm[i][j]=enc({a[0]+b[0],a[1]+b[1],a[2]+b[2],a[3]+b[3]});minusm[i][j]=enc({a[0]-b[0],a[1]-b[1],a[2]-b[2],a[3]-b[3]});mul[i][j]=product(i,j);}}
}
int rowval(int a,int x,int y){auto m=dec(a);return 7*mod(x*m[0]+y*m[2])+mod(x*m[1]+y*m[3]);}
int d[42], a[48], b[42][48], iv[42], idiff[42][42], partners[42];
U bad[N], incid[8][49];
U compatibility[42][48][42]; // pair restriction on A-index of a different D
int pop(U q){return __builtin_popcountll(q);}
int first(U q){return __builtin_ctzll(q);}
const U FULL=(1ull<<48)-1, LABELS=(1ull<<42)-1;
int rank6(int i,int j,int k,int r,int s,int t){
 int m[6][6]={}, ds[3]={d[i],d[j],d[k]}, bs[3]={b[i][r],b[j][s],b[k][t]};
 for(int c=0;c<3;c++){auto D=dec(ds[c]), B=dec(bs[c]);for(int x=0;x<2;x++)for(int y=0;y<2;y++){m[x][2*c+y]=D[2*x+y];m[2+x][2*c+y]=(x==y);m[4+x][2*c+y]=mod(-B[2*x+y]);}}
 int rank=0;
 for(int col=0;col<6;col++){int pivot=rank;while(pivot<6&&!m[pivot][col])pivot++;if(pivot==6)continue;for(int s=0;s<6;s++)swap(m[pivot][s],m[rank][s]);int z=invs(m[rank][col]);for(int s=0;s<6;s++)m[rank][s]=mod(z*m[rank][s]);for(int l=rank+1;l<6;l++){int q=m[l][col];for(int s=0;s<6;s++)m[l][s]=mod(m[l][s]-q*m[rank][s]);}rank++;}
 return rank;
}
void setup(){
 int count=0;for(int i=0;i<N;i++) if(tr(i)==0&&dt(i)==2)d[count++]=i;assert(count==42);
 for(int i=0;i<42;i++){iv[i]=inverse[d[i]];partners[i]=find(d,d+42,neg[d[i]])-d;assert(partners[i]<42);for(int j=0;j<42;j++)if(i!=j){int k=minusm[d[i]][d[j]];assert(dt(k));idiff[i][j]=inverse[k];}for(int j=0;j<48;j++)b[i][j]=mul[a[j]][d[i]];}
 for(int j=0;j<48;j++){assert(dt(a[j]));for(int k=0;k<j;k++)assert(dt(minusm[a[j]][a[k]]));
 for(int v=0;v<8;v++){int x=(v<7),y=(v<7?v:1);int w=rowval(a[j],x,y);assert(!incid[v][w]);incid[v][w]=1ull<<j;}}
 // A-T singular iff there is a projective left-null row.
 for(int i=0;i<N;i++){for(int v=0;v<8;v++){int x=(v<7), y=(v<7?v:1);bad[i]|=incid[v][rowval(i,x,y)];}
 U direct=0;for(int j=0;j<48;j++)if(!dt(minusm[a[j]][i]))direct|=1ull<<j;assert(direct==bad[i]);}
 for(int i=0;i<42;i++)for(int r=0;r<48;r++)for(int j=0;j<42;j++)if(i!=j){
 U z=0;for(int s=0;s<48;s++)if(r!=s&&dt(minusm[b[i][r]][b[j][s]]))z|=1ull<<s;compatibility[i][r][j]=z;
 }
}
int F(int i,int r,int j,int s){return mul[minusm[b[j][s]][b[i][r]]][idiff[j][i]];}
int T(int i,int r,int j,int s,int k){int f=F(i,r,j,s);int e=minusm[b[i][r]][mul[f][d[i]]];return plusm[f][mul[e][iv[k]]];}
void checks(){
 mt19937 gen(913);int tested=0;
 for(int t=0;t<10000;t++){int i=gen()%42,j=gen()%42,k=gen()%42,r=gen()%48,s=gen()%48,u=gen()%48;if(i==j||j==k||k==i)continue;
 bool v=(bad[T(i,r,j,s,k)]>>u)&1;
 bool dd=rank6(i,j,k,r,s,u)==6;
 assert(v!=dd);
 assert(dd==(rank6(partners[i],partners[j],partners[k],r,s,u)==6));
 assert((bool)((compatibility[i][r][j]>>s)&1)==(bool)((compatibility[partners[i]][r][partners[j]]>>s)&1));
 tested++;
 }
 cout<<"Incidence-vs-determinant: "<<N<<" matrices x 48; DD rank + sign tests "<<tested<<" OK\n";
}
struct E {int d,a;};
E chosen[42];uint64_t nodes=0,forced=0,failed=0;int maxDepth=0;
int target=41, symmetry=0;
bool search(array<U,42> dom,U left,int n,int omitted){
 nodes++;maxDepth=max(maxDepth,n);
 if(n>=target)return true;
 int budget=42-target-omitted;
 if(pop(left)<target-n)return false;
 // Empty domains necessarily omitted; no future selection can resurrect them.
 for(U m=left;m;m&=m-1){int k=first(m);if(!dom[k]){
 if(budget==0){failed++;return false;}left^=1ull<<k;omitted++;budget--;forced++;}}
 if(pop(left)<target-n)return false;
 U un=0;int best=-1, bc=49;
 for(U m=left;m;m&=m-1){int k=first(m);un|=dom[k];int c=pop(dom[k]);
 // independent tie break in decreasing D-code
 if(c<=bc){bc=c;best=k;}}
 if(pop(un)<target-n||best<0)return false;
 left^=1ull<<best;
 for(U m=dom[best];m;m&=m-1){int s=first(m);
 array<U,42> next=dom;
 int zeros=0;int f[42],e[42];
 for(int h=0;h<n;h++){auto c=chosen[h];f[h]=F(c.d,c.a,best,s);e[h]=minusm[b[c.d][c.a]][mul[f[h]][d[c.d]]];}
 for(U rem=left;rem;rem&=rem-1){int k=first(rem);
 U v=dom[k]&compatibility[best][s][k];
 for(int h=0;h<n&&v;h++){int t=plusm[f[h]][mul[e[h]][iv[k]]];v&=~bad[t];}
 next[k]=v;if(!v && ++zeros>budget)break;
 }
 if(zeros>budget)continue;
 chosen[n]={best,s};
 if(search(next,left,n+1,omitted))return true;
 }
 if(budget>0){if(search(dom,left,n,omitted+1))return true;}
 return false;
}
int main(int argc,char**argv){
 if(argc<2){cerr<<"usage: ./dd_independent file [target]\n";return 2;}if(argc>2)target=atoi(argv[2]);
 FILE*f=fopen(argv[1],"r");assert(f);for(int i=0;i<48;i++){Mat x;for(int &v:x)assert(fscanf(f,"%d",&v)==1);a[i]=enc(x);}fclose(f);prep();setup();checks();
 array<U,42> dom;dom.fill(FULL);bool answer=search(dom,LABELS,0,0);
 cout<<"given graph marking (0,1), goal "<<target<<": "<<(answer?"YES":"NO")<<" ; nodes "<<nodes<<", forced omissions "<<forced<<", forced failures "<<failed<<", max depth "<<maxDepth<<"\n";
 if(answer){cout<<"witness:";for(int i=0;i<target;i++){auto c=chosen[i];cout<<" "<<d[c.d]<<"/"<<a[c.a];for(int j=0;j<i;j++){auto z=chosen[j];assert((compatibility[c.d][c.a][z.d]>>z.a)&1);for(int k=0;k<j;k++){auto q=chosen[k];assert(rank6(c.d,z.d,q.d,c.a,z.a,q.a)==6);}}}cout<<"\n";}
}
