#include "mat.h"
vector<vector<int>> fields,anti,dirs;
vector<int> reps;
void getfields(){
 set<vector<int>> seen;
 for(int x=1;x<N;x++){int disc=r(tr(x)*tr(x)-4*detv[x]);if(!disc)continue;bool sq=0;for(int y=1;y<p;y++)sq|=y*y%p==disc;if(sq)continue;
 vector<int>F;for(int a=0;a<p;a++)for(int b=0;b<p;b++)F.push_back(add(sc(I,a),sc(x,b)));sort(F.begin(),F.end());if(!seen.insert(F).second)continue;
 fields.push_back(F);reps.push_back(x);vector<int>D;for(int a:F)if(a&&proj(a)==a)D.push_back(a);dirs.push_back(D);
 // traceless generator T and anti space: T C + C T=0
 int T=add(sc(x,2),sc(I,-tr(x)));vector<int>C;for(int y=1;y<N;y++)if(!add(mul(T,y),mul(y,T))){assert(detv[y]);C.push_back(y);}assert(C.size()==p*p-1);anti.push_back(C);
 }
}
int matching(const vector<vector<int>>&E,int n){
 vector<int>R(n,-1);int s=0;
 for(int i=0;i<(int)E.size();i++){vector<bool>seen(n);auto f=[&](auto&&self,int x)->bool{for(int j:E[x])if(!seen[j]){seen[j]=1;if(R[j]<0||self(self,R[j])){R[j]=x;return true;}}return false;};s+=f(f,i);}
 // Independently certify the upper bound by an explicit vertex cover.
 vector<int>L(E.size(),-1);for(int j=0;j<n;j++)if(R[j]>=0){assert(L[R[j]]<0);L[R[j]]=j;assert(find(E[R[j]].begin(),E[R[j]].end(),j)!=E[R[j]].end());}
 vector<bool>xl(E.size()),yr(n);queue<int>q;for(int i=0;i<(int)E.size();i++)if(L[i]<0){xl[i]=1;q.push(i);}
 while(!q.empty()){int i=q.front();q.pop();for(int j:E[i])if(j!=L[i]&&!yr[j]){yr[j]=1;assert(R[j]>=0);if(!xl[R[j]]){xl[R[j]]=1;q.push(R[j]);}}}
 int cover=0;for(int i=0;i<(int)E.size();i++){cover+=!xl[i];for(int j:E[i])assert(!xl[i]||yr[j]);}for(bool b:yr)cover+=b;assert(cover==s);return s;
}
using U=bitset<512>;
struct Edge{int ai,bi,d,C;};
struct Search{
 vector<Edge>E;vector<U> comp,adj;vector<U>T;vector<unsigned char>made;vector<int>chosen,ans;
 long long visits=0;bool cap=false;long long limit=500000;int orbitcount=0,maxcolors=0;
 static int subm(int a,int b){return add(a,sc(b,-1));}
 bool compatible(int i,int j,int k){
   auto a=E[i],b=E[j],c=E[k];int v=subm(b.d,a.d);assert(detv[v]);int f=mul(subm(b.C,a.C),inv[v]);
   return detv[subm(subm(c.C,a.C),mul(f,subm(c.d,a.d)))]!=0;
 }
 const U& tri(int i,int j){int m=E.size();if(i>j)swap(i,j);int id=i*m+j;if(!made[id]){made[id]=1;U V=comp[i]&comp[j],ok;for(auto k=V._Find_first();k<V.size();k=V._Find_next(k))if(compatible(i,j,k))ok.set(k);T[id]=ok;}return T[id];}
 void coloring(U P,vector<int>&order,vector<int>&cols){
  int c=0;while(P.any()){c++;U Q=P;while(Q.any()){int v=Q._Find_first();order.push_back(v);cols.push_back(c);P.reset(v);Q.reset(v);Q&=~adj[v];}}
 }
 bool rec(U avail,int need){
   if(!need){ans=chosen;return 1;}
   if(++visits>limit){cap=true;return 0;}
   if((int)avail.count()<need)return 0;
   vector<int>ord,col;coloring(avail,ord,col);
   if(chosen.size()==1&&!col.empty())maxcolors=max(maxcolors,col.back());
   for(int a=(int)ord.size()-1;a>=0;a--){
    if(col[a]<need)return 0;int i=ord[a];U V=avail&adj[i];
    for(size_t t=1;t<chosen.size();t++)V&=tri(i,chosen[t]);
    chosen.push_back(i);if(rec(V,need-1))return 1;chosen.pop_back();if(cap)return 0;
    avail.reset(i);
   }return 0;
 }
 void prep(int na,int nb){
   int m=E.size();assert(m<=512);comp.assign(m,{});adj.assign(m,{});T.assign(m*m,{});made.assign(m*m,0);
   for(int i=0;i<m;i++)for(int j=0;j<m;j++)if(E[i].ai!=E[j].ai&&E[i].bi!=E[j].bi&&E[i].d!=E[j].d)comp[i].set(j);
 }
 bool run(int target,const vector<int>&AA,const vector<int>&BB,int z){
  int m=E.size();map<pair<int,int>,int>idx;for(int i=0;i<m;i++)idx[{AA[E[i].ai],BB[E[i].bi]}]=i;
  vector<int>U0;for(int u=1;u<N;u++)if(detv[u]&&mul(u,z)==mul(z,u)&&proj(u)==u)U0.push_back(u);
  vector<bool>seen(m);
  for(int i=0;i<m;i++)if(!seen[i]){
   orbitcount++;for(int u:U0){int a=mul(mul(inv[u],AA[E[i].ai]),u),b=mul(mul(inv[u],BB[E[i].bi]),u);assert(idx.count({a,b}));seen[idx[{a,b}]]=1;}
   U V=comp[i];for(auto j=V._Find_first();j<V.size();j=V._Find_next(j))adj[j]=tri(i,j);
   // every adjacency is a genuine pair with a genuine DD triple at the first edge
   chosen={i};if(rec(V,target-1))return 1;if(cap)return 0;
  }return 0;
 }
};
int main(int argc,char**argv){
 init(atoi(argv[1]));int ns=2;while(1){int s=1;for(int j=0;j<(p-1)/2;j++)s=s*ns%p;if(s==p-1)break;ns++;}
 int rho=0;while(r(rho*ns)!=p-1)rho++;
 vector<int>Z;for(int z=1;z<N;z++)if(detv[z]&&proj(z)==z)Z.push_back(z);
 vector<int>ZZ;set<int>seen;for(int z:Z)if(!seen.count(z)){ZZ.push_back(z);for(int u=1;u<N;u++)if(detv[u])seen.insert(proj(mul(mul(inv[u],z),u)));}assert(seen.size()==Z.size());Z=ZZ;
 cout<<"projective conjugacy classes "<<Z.size()<<"\n";
 int target=atoi(argv[2]);long long limit=atoll(argv[3]);
 auto nonsq=[&](int v){if(!v)return false;for(int i=1;i<p;i++)if(i*i%p==v)return false;return true;};
 vector<pair<int,int>> apar;for(int d=1;d<p;d++)if(nonsq(r(-4*d))){apar.push_back({0,d});break;}
 for(int d=1;d<p;d++)if(nonsq(r(1-4*d)))apar.push_back({1,d});
 vector<vector<vector<int>>> C(p,vector<vector<int>>(p));for(int x=1;x<N;x++)if(nonsq(r(tr(x)*tr(x)-4*detv[x])))C[tr(x)][detv[x]].push_back(x);
 long long checked=0,searches=0,nodes=0,caps=0,positive=0;int maxedges=0,maxmatch=0;
 for(auto [sA,dA]:apar){auto A=C[sA][dA];assert(A.size()==p*(p-1));int M=A.size();for(int z:Z){
 int dB=r(rho*dA* ([&](){int v=1;while(r(v*detv[z])!=1)v++;return v;})());
 for(int sB=0;sB<p;sB++)if(!C[sB][dB].empty()){
  vector<int>B;for(int b:C[sB][dB])B.push_back(mul(b,z));
  vector<vector<int>>E(M),AD(M),BD(B.size());vector<Edge>ed;
  for(int i=0;i<M;i++){int a=A[i];for(int j=0;j<(int)B.size();j++){
    int d=mul(inv[a],B[j]);assert(detv[d]==rho);if(!tr(d)){E[i].push_back(j);AD[i].push_back(d);BD[j].push_back(d);ed.push_back({i,j,d,B[j]});}
  }}
  int m=matching(E,B.size());checked++;if(m<target)continue;m=min(m,matching(AD,N));m=min(m,matching(BD,N));maxmatch=max(maxmatch,m);if(m<target)continue;
  if(ed.size()>512){caps++; cout<<"edge CAP "<<sA<<" "<<dA<<" "<<z<<" "<<sB<<" "<<dB<<" "<<ed.size()<<"\n"; continue;}
  if(limit==0){searches++;maxedges=max(maxedges,(int)ed.size());continue;}
  Search S;S.limit=limit;S.E=ed;S.prep(M,B.size());maxedges=max(maxedges,(int)ed.size());searches++;
  bool ok=S.run(target,A,B,z);nodes+=S.visits;
  cout<<"case "<<sA<<" "<<dA<<" "<<z<<" "<<sB<<" "<<dB<<" edges "<<ed.size()<<" orbits "<<S.orbitcount<<" color "<<S.maxcolors<<" nodes "<<S.visits<<" cap "<<S.cap<<" positive "<<ok<<"\n";
  if(S.cap){caps++;cout<<"CAP "<<sA<<" "<<dA<<" "<<z<<" "<<sB<<" "<<dB<<" visits "<<S.visits<<" edges "<<ed.size()<<"\n";continue;}
  if(ok){positive++;cout<<"positive "<<sA<<" "<<dA<<" "<<z<<" "<<sB<<" "<<dB<<" target "<<target<<" edges";for(int i:S.ans){auto e=ed[i];cout<<" "<<A[e.ai]<<","<<e.C<<","<<e.d;}cout<<"\n";return 0;}
 }
 } }
 cout<<"p "<<p<<" target "<<target<<" A charpoly types "<<apar.size()<<" settings visited "<<checked<<" DD searches "<<searches<<" nodes "<<nodes<<" maxedges "<<maxedges<<" maxmatch "<<maxmatch<<" CAP "<<caps<<" positive "<<positive<<"\n";
}
