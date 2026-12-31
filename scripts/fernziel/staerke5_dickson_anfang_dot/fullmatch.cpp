#include "geom.hpp"
#include <bitset>
#include <chrono>
#include <climits>
#include <functional>
using BS=bitset<26000>;
static int P[2401][2401],D[2401][2401];
static bool invok[2401];
struct Row {int ai,bi,qi,a,b,c,s,g;};
long long nodes=0;int cap=0;
struct Solver{
 vector<Row>R;vector<int>chosen;long long local=0;int lim=200000;
 bool dd(const Row&a,const Row&b,const Row&c){
  int A=D[a.a][c.a],B=D[b.a][c.a],X=D[a.b][c.b],Y=D[b.b][c.b];
  assert(invok[A]&&invok[B]);return invok[D[P[A][X]][P[B][Y]]];
 }
 bool rec(vector<int> active,array<uint64_t,3> used,array<int,3> skip,int cnt){
  nodes++;local++;
  if(local>lim){cap++;return false;}
  if(cnt>11)return false;
  if(chosen.size()==46)return true;
  vector<int>b[144];int forcedA=0,forcedB=0;
  for(int v:active){auto r=R[v];b[r.ai].push_back(v);b[48+r.bi].push_back(v);b[96+r.qi].push_back(v);}
  int best=-1,sz=INT_MAX;
  for(int j=0;j<144;j++){
   int c=j/48,i=j%48;if(used[c]>>i&1)continue;
   if(b[j].empty()){
    if(skip[c]==2)return false;
    skip[c]++;used[c]|=1ull<<i;continue;
   }
   if(c<2){bool f=true;for(int v:b[j])f&=bool(R[v].g);if(f)(c==0?forcedA:forcedB)++;}
   int d=b[j].size()+(skip[c]<2);
   if(d<sz){sz=d;best=j;}
  }
  if(cnt+max(forcedA-(2-skip[0]),forcedB-(2-skip[1]))>11)return false;
  if(best<0)return false;int c=best/48,i=best%48;
  for(int v:b[best]){
   auto r=R[v];vector<int>next;
   for(int w:active){auto t=R[w];if(r.ai==t.ai||r.bi==t.bi||r.qi==t.qi)continue;bool ok=true;for(int z:chosen)if(!dd(r,t,R[z])){ok=false;break;}if(ok)next.push_back(w);}
   chosen.push_back(v);auto u=used;u[0]|=1ull<<r.ai;u[1]|=1ull<<r.bi;u[2]|=1ull<<r.qi;
   if(rec(move(next),u,skip,cnt+r.g))return true;
   chosen.pop_back();if(local>lim)return false;
  }
  if(skip[c]<2){
   vector<int>next;for(int v:active){auto r=R[v];int j=c==0?r.ai:c==1?r.bi:r.qi;if(j!=i)next.push_back(v);}
   used[c]|=1ull<<i;skip[c]++;if(rec(move(next),used,skip,cnt))return true;
  }
  return false;
 }
 bool solve(int one){
  int fixed=-1;vector<int>ac;for(int j=0;j<(int)R.size();j++)if(R[j].a==one&&R[j].b==one){fixed=j;break;}assert(fixed>=0);
  auto r=R[fixed];for(int j=0;j<(int)R.size();j++)if(R[j].ai!=r.ai&&R[j].bi!=r.bi&&R[j].qi!=r.qi)ac.push_back(j);chosen.push_back(fixed);
  return rec(move(ac),{1ull<<r.ai,1ull<<r.bi,1ull<<r.qi},{0,0,0},1);
 }
};
int main(int argc,char**argv){
 p=7;q=49;sz=q*q;N=3;vector<int>G;for(int i=0;i<sz;i++)if(det(dec(i))){G.push_back(i);invok[i]=true;}
 int one=id(I);vector<vector<int>> Fs;set<vector<int>>seen;
 for(int g:G){M T=dec(g);if(mul(T,T)!=scale(I,N))continue;vector<int>f;for(int a=0;a<p;a++)for(int b=0;b<p;b++)if(a||b)f.push_back(id(addm(scale(I,a),scale(T,b))));sort(f.begin(),f.end());if(seen.insert(f).second)Fs.push_back(f);}
 assert(Fs.size()==21);vector<bitset<2401>> fbs;for(auto&f:Fs){bitset<2401>x;for(int a:f)x[a]=1;fbs.push_back(x);}
 for(int a:G){M ai=inverse(dec(a));for(int b:G){P[a][b]=id(mul(dec(b),ai));D[a][b]=id(addm(dec(a),scale(dec(b),-1)));}}
 ifstream in("abfull.txt");int na,nb;in>>na>>nb;vector<vector<int>> A(na,vector<int>(48)),B(nb,vector<int>(48));for(auto&v:A)for(int &x:v)in>>x;for(auto&v:B)for(int &x:v)in>>x;assert(nb<=6825);
 ifstream qf("qfull.txt");int nq0,nq;qf>>nq0>>nq;vector<vector<int>> Q(nq,vector<int>(48));int xx;for(int a=0;a<nq0*48;a++)qf>>xx;for(auto&v:Q)for(int &x:v)qf>>x;assert(nq<26000);
 vector<BS> contains(sz);vector<int> bf(nb),af(na);
 auto getf=[&](auto v){bitset<2401>x;for(int a:v)x[a]=1;int which=-1;for(int j=0;j<21;j++)if((x&fbs[j]).count()==24){assert(which<0);which=j;}assert(which>=0);return which;};
 for(int i=0;i<nq;i++)for(int x:Q[i])contains[x][i]=1;
 for(int i=0;i<nb;i++)bf[i]=getf(B[i]);for(int i=0;i<na;i++)af[i]=getf(A[i]);
 BS all;for(int i=0;i<nq;i++)all[i]=1;
 vector<int> order=G;sort(order.begin(),order.end(),[&](int a,int b){return contains[a].count()>contains[b].count();});
 long long pairs=0,trip=0,covered=0,good=0,pass=0,allpass=0,baddegree=0;
 int limit=argc>1?atoi(argv[1]):na,begin=argc>2?atoi(argv[2]):0;bool paley=argc<=3||string(argv[3])!="noPaley";
 ifstream ff("full-pairs.txt");vector<vector<int>> choice(na);for(auto &v:choice){int k;ff>>k;v.resize(k);for(int &j:v)ff>>j;}
 for(int i=begin;i<limit;i++){
  for(int j:choice[i]){
   pairs++;bitset<2401> S;array<vector<pair<int,int>>,2401> prods;
   for(int a=0;a<48;a++)for(int b=0;b<48;b++){
    if((A[i][a]==one)!=(B[j][b]==one))continue;
    int c=P[A[i][a]][B[j][b]];
    if(c==one&&A[i][a]!=one)continue;
    S[c]=1;prods[c].push_back({a,b});
   }
   BS live0=all,live1,live2;for(int x:order)if(!S[x]){auto C=contains[x];live2=(live2&~C)|(live1&C);live1=(live1&~C)|(live0&C);live0&=~C;if((live0|live1|live2).none())break;}BS live=live0|live1|live2;
   if(live.none())continue;
   trip+=live.count();covered++;
   for(size_t k=live._Find_first();k<(size_t)nq;k=live._Find_next(k)){
    Solver so;uint64_t ca=0,cb=0;
    for(int qi=0;qi<48;qi++){int c=Q[k][qi];for(auto [ai,bi]:prods[c]){
     int a=A[i][ai],b=B[j][bi];
     bool ga=fbs[af[i]][a],gb=fbs[bf[j]][b];int gg=(ga&&gb);
     so.R.push_back({ai,bi,qi,a,b,c,0,gg});ca|=1ull<<ai;cb|=1ull<<bi;
    }}
    if(__builtin_popcountll(ca)<46||__builtin_popcountll(cb)<46){baddegree++;continue;}
    good++;
    if(so.solve(one)){pass++;cout<<"PASS "<<i<<" "<<j<<" "<<k<<" fields "<<af[i]<<" "<<bf[j]<<" "<<-1<<"\n";for(int v:so.chosen){auto r=so.R[v];cout<<r.a<<" "<<r.b<<" "<<r.c<<"\n";}cout.flush();}else if(so.local>so.lim){cout<<"CAP "<<i<<" "<<j<<" "<<k<<"\n";cout.flush();}
   }
  }
  if(i%5==0)cerr<<"progress "<<i<<" pairs "<<pairs<<" triple "<<trip<<" degree "<<good<<" pass "<<pass<<" nodes "<<nodes<<" cap "<<cap<<endl;
 }
 cout<<"pairs "<<pairs<<" covered "<<covered<<" triple "<<trip<<" degree "<<good<<" exhausted "<<baddegree<<" pass "<<pass<<" nodes "<<nodes<<" cap "<<cap<<endl;
}
