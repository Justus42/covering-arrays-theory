// Gemeinsame Tabellen, (DD*)-Suche und Hall-Tests für typtest.cpp und posctl.cpp.
#include "geom.hpp"
#include <bitset>
#include <climits>
#include <cstdint>
static uint16_t Pm[2401][2401],Dm[2401][2401];
static bool invok[2401];
static int pcls[2401];
struct Row{uint8_t ai,bi,qi,g;uint16_t a,b;};
int GL_=11;
struct Search{
 vector<Row> R;vector<int> chosen;long long local=0,lim;bool capped=false;
 bool dd(const Row&x,const Row&y,const Row&z){int A=Dm[x.a][z.a],B=Dm[y.a][z.a],X=Dm[x.b][z.b],Y=Dm[y.b][z.b];return invok[Dm[Pm[A][X]][Pm[B][Y]]];}
 bool rec(const vector<int>&active,array<uint64_t,3> used,array<int,3> skip,int cnt){
  if(++local>lim){capped=true;return false;}
  if(cnt>GL_)return false;
  if(chosen.size()==46)return true;
  static thread_local vector<int> bk[144];for(auto&v:bk)v.clear();
  for(int v:active){const Row&r=R[v];bk[r.ai].push_back(v);bk[48+r.bi].push_back(v);bk[96+r.qi].push_back(v);}
  int best=-1,bs=INT_MAX,fa=0,fb=0;
  for(int j=0;j<144;j++){int c=j/48,i=j%48;if(used[c]>>i&1)continue;
   if(bk[j].empty()){if(skip[c]==2)return false;skip[c]++;used[c]|=1ull<<i;continue;}
   if(c<2){bool f=true;for(int v:bk[j])f&=R[v].g;if(f)(c?fb:fa)++;}
   int d=bk[j].size()+(skip[c]<2);if(d<bs){bs=d;best=j;}}
  if(cnt+max(fa-(2-skip[0]),fb-(2-skip[1]))>GL_)return false;
  if(best<0)return false;
  int c=best/48,i=best%48;vector<int> opts=bk[best];
  for(int v:opts){const Row&r=R[v];vector<int> nx;nx.reserve(active.size());
   for(int w:active){const Row&t=R[w];if(r.ai==t.ai||r.bi==t.bi||r.qi==t.qi)continue;bool ok=true;for(int z:chosen)if(!dd(r,t,R[z])){ok=false;break;}if(ok)nx.push_back(w);}
   chosen.push_back(v);auto u=used;u[0]|=1ull<<r.ai;u[1]|=1ull<<r.bi;u[2]|=1ull<<r.qi;
   if(rec(nx,u,skip,cnt+r.g))return true;chosen.pop_back();if(capped)return false;}
  if(skip[c]<2){vector<int> nx;for(int v:active){const Row&r=R[v];int j=c==0?r.ai:c==1?r.bi:r.qi;if(j!=i)nx.push_back(v);}
   used[c]|=1ull<<i;skip[c]++;if(rec(nx,used,skip,cnt))return true;}
  return false;}
};
// bipartite Paarung (Kuhn) auf 48x48 mit Adjazenzmasken
struct BM{uint64_t adj[48];int mt[48];uint64_t vis;
 bool aug(int u){uint64_t m=adj[u]&~vis;while(m){int v=__builtin_ctzll(m);m&=m-1;vis|=1ull<<v;if(mt[v]<0||aug(mt[v])){mt[v]=u;return true;}}return false;}
 int run(){for(int&x:mt)x=-1;int s=0;for(int u=0;u<48;u++)if(adj[u]){vis=0;if(aug(u))s++;}return s;}};
// Paarung mit Kapazitäten (projektive Klassen, Dots gewichteter projektiver Hall-Test)
struct CF{int ne=0;int cls[48*48];int nc=0;int cap[400];int used[400];int asg[400][7];uint64_t adjc[48][7];int vis[400],stamp=0;
 bool aug(int u){for(int w=0;w<7;w++){uint64_t m=adjc[u][w];while(m){int c=w*64+__builtin_ctzll(m);m&=m-1;if(vis[c]==stamp)continue;vis[c]=stamp;
    if(used[c]<cap[c]){asg[c][used[c]++]=u;return true;}
    for(int k=0;k<used[c];k++)if(aug(asg[c][k])){asg[c][k]=u;return true;}}}return false;}
 int run(){int f=0;for(int c=0;c<nc;c++)used[c]=0;for(int c=0;c<nc;c++)vis[c]=0;stamp=0;for(int u=0;u<48;u++){stamp++;if(aug(u))f++;}return f;}};
static int pcx[2401];
void inittables(const vector<int>&G){
 for(int a:G){M ai=inverse(dec(a));for(int b=0;b<sz;b++){if(invok[b])Pm[a][b]=id(mul(dec(b),ai));Dm[a][b]=id(addm(dec(a),scale(dec(b),-1)));}}
 for(int a=0;a<sz;a++)if(!invok[a])for(int b=0;b<sz;b++)Dm[a][b]=id(addm(dec(a),scale(dec(b),-1)));}
// Hall-Tests H (alle Zeilen) und W (Zeilen mit g=0): maximale Paarung je Projektion
int projmatch(const vector<Row>&R,int pr,bool onlyzero){BM bm;for(auto&x:bm.adj)x=0;for(auto&r:R){if(onlyzero&&r.g)continue;int u=pr==2?r.bi:r.ai,v=pr==0?r.bi:r.qi;bm.adj[u]|=1ull<<v;}return bm.run();}
bool hallH(const vector<Row>&R){for(int pr=0;pr<3;pr++)if(projmatch(R,pr,false)<46)return false;return true;}
bool hallW(const vector<Row>&R){for(int pr=0;pr<3;pr++)if(projmatch(R,pr,true)<46-GL_)return false;return true;}
// Suche ab der I-Zeile
bool runsearch(Search&S,int one){int fixed=-1;for(size_t t=0;t<S.R.size();t++)if(S.R[t].a==one){assert(fixed<0&&S.R[t].b==one);fixed=t;}assert(fixed>=0);
 const Row r0=S.R[fixed];vector<int> ac;for(size_t t=0;t<S.R.size();t++){const Row&r=S.R[t];if(r.ai!=r0.ai&&r.bi!=r0.bi&&r.qi!=r0.qi)ac.push_back(t);}
 S.chosen.push_back(fixed);return S.rec(ac,{1ull<<r0.ai,1ull<<r0.bi,1ull<<r0.qi},{0,0,0},1);}
