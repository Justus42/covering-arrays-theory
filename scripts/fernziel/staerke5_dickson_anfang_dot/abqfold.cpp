#include "geom.hpp"
#include <bitset>
#include <chrono>
#include <climits>
#include <functional>
using BS=bitset<24000>;
static int P[2401][2401],D[2401][2401];
static bool invok[2401];
struct Row {int ai,bi,qi,a,b,c,s,g;};
long long nodes=0;int cap=0;
struct Solver{
 vector<Row> R;vector<int> chosen;long long local=0;bool paley=true;
 bool dd(const Row&a,const Row&b,const Row&c){
  int A=D[a.a][c.a],B=D[b.a][c.a],X=D[a.b][c.b],Y=D[b.b][c.b];
  assert(invok[A]&&invok[B]);
  return invok[D[P[A][X]][P[B][Y]]];
 }
 bool rec(vector<int> active,uint64_t AA,uint64_t BB,uint64_t QQ,array<int,3> cnt){
  nodes++;local++;
  if(local>200000){cap++;return false;}
  if(chosen.size()==46){return !paley||(*max_element(cnt.begin(),cnt.end())<=11);}
  int ns=46-chosen.size();
  if(paley)for(int j=0;j<3;j++)if(cnt[j]>11)return false;
  vector<int> buckets[138];int goodmax[3]={},goodmin[3]={};
  for(int v:active){const auto&r=R[v];buckets[r.ai].push_back(v);buckets[46+r.bi].push_back(v);buckets[92+r.qi].push_back(v);}
  int best=-1,sz=INT_MAX;
  for(int j=0;j<138;j++){
   uint64_t k=j<46?AA:j<92?BB:QQ;
   if(k>>(j%46)&1)continue;
   if(buckets[j].empty())return false;
   if((int)buckets[j].size()<sz){sz=buckets[j].size();best=j;}
  }
  if(paley)for(int a=0;a<46;a++)if(!(AA>>a&1)){
   int mn=7,mx=0;for(int v:buckets[a]){mn&=R[v].g;mx|=R[v].g;}
   for(int j=0;j<3;j++){goodmin[j]+=mn>>j&1;goodmax[j]+=mx>>j&1;}
  }
  if(paley)for(int j=0;j<3;j++)if(cnt[j]+goodmin[j]>11)return false;
  assert(best>=0);
  for(int v:buckets[best]){
   const auto&r=R[v];vector<int> next;
   for(int w:active){
    const auto&t=R[w];
    if(r.ai==t.ai||r.bi==t.bi||r.qi==t.qi)continue;
    bool ok=true;
    for(int z:chosen)if(!dd(r,t,R[z])){ok=false;break;}
    if(ok)next.push_back(w);
   }
   chosen.push_back(v);auto c=cnt;for(int j=0;j<3;j++)c[j]+=r.g>>j&1;
   if(rec(move(next),AA|(1ull<<r.ai),BB|(1ull<<r.bi),QQ|(1ull<<r.qi),c))return true;
   chosen.pop_back();
   if(local>200000)return false;
  }
  return false;
 }
 bool solve(int one){
  int fixed=-1;vector<int>ac;
  for(int j=0;j<(int)R.size();j++)if(R[j].a==one&&R[j].b==one){fixed=j;break;}
  assert(fixed>=0);
  auto r=R[fixed];for(int j=0;j<(int)R.size();j++)if(R[j].ai!=r.ai&&R[j].bi!=r.bi&&R[j].qi!=r.qi)ac.push_back(j);
  chosen.push_back(fixed);return rec(move(ac),1ull<<r.ai,1ull<<r.bi,1ull<<r.qi,{1,0,0});
 }
};
int main(int argc,char**argv){
 p=7;q=49;sz=q*q;N=3;vector<int>G;for(int i=0;i<sz;i++)if(det(dec(i))){G.push_back(i);invok[i]=true;}
 int one=id(I);vector<vector<int>> Fs;set<vector<int>>seen;
 for(int g:G){M T=dec(g);if(mul(T,T)!=scale(I,N))continue;vector<int>f;for(int a=0;a<p;a++)for(int b=0;b<p;b++)if(a||b)f.push_back(id(addm(scale(I,a),scale(T,b))));sort(f.begin(),f.end());if(seen.insert(f).second)Fs.push_back(f);}
 assert(Fs.size()==21);vector<bitset<2401>> fbs;for(auto&f:Fs){bitset<2401>x;for(int a:f)x[a]=1;fbs.push_back(x);}
 for(int a:G){M ai=inverse(dec(a));for(int b:G){P[a][b]=id(mul(dec(b),ai));D[a][b]=id(addm(dec(a),scale(dec(b),-1)));}}
 ifstream in("paley-charts.txt");int na,nb;in>>na>>nb;vector<vector<int>> A(na,vector<int>(46)),B(nb,vector<int>(46));for(auto&v:A)for(int &x:v)in>>x;for(auto&v:B)for(int &x:v)in>>x;assert(nb<=6000);
 ifstream qf("qcharts.txt");int nq0,nq;qf>>nq0>>nq;vector<vector<int>> Q(nq,vector<int>(46));int xx;for(int a=0;a<nq0*46;a++)qf>>xx;for(auto&v:Q)for(int &x:v)qf>>x;assert(nq<24000);
 vector<BS> contains(sz);vector<int> bf(nb),af(na);
 auto getf=[&](auto v){bitset<2401>x;for(int a:v)x[a]=1;int which=-1;for(int j=0;j<21;j++)if((x&fbs[j]).count()==22){assert(which<0);which=j;}assert(which>=0);return which;};
 for(int i=0;i<nq;i++)for(int x:Q[i])contains[x][i]=1;
 for(int i=0;i<nb;i++)bf[i]=getf(B[i]);for(int i=0;i<na;i++)af[i]=getf(A[i]);
 BS all;for(int i=0;i<nq;i++)all[i]=1;
 vector<int> order=G;sort(order.begin(),order.end(),[&](int a,int b){return contains[a].count()>contains[b].count();});
 long long pairs=0,trip=0,covered=0,good=0,pass=0,allpass=0,baddegree=0;
 int limit=argc>1?atoi(argv[1]):na,begin=argc>2?atoi(argv[2]):0;bool paley=argc<=3||string(argv[3])!="noPaley";
 ifstream ff("paley-pairs.txt");vector<vector<int>> choice(na);for(auto &v:choice){int k;ff>>k;v.resize(k);for(int &j:v)ff>>j;}
 for(int i=begin;i<limit;i++){
  for(int j:choice[i]){
   pairs++;bitset<2401> S;array<vector<pair<int,int>>,2401> prods;
   for(int a=0;a<46;a++)for(int b=0;b<46;b++){
    if((A[i][a]==one)!=(B[j][b]==one))continue;
    int c=P[A[i][a]][B[j][b]];
    if(c==one&&A[i][a]!=one)continue;
    S[c]=1;prods[c].push_back({a,b});
   }
   BS live=all;for(int x:order)if(!S[x]){live&=~contains[x];if(live.none())break;}
   if(live.none())continue;
   trip+=live.count();covered++;
   for(size_t k=live._Find_first();k<(size_t)nq;k=live._Find_next(k)){
    Solver so;so.paley=paley;uint64_t ca=0,cb=0;
    for(int qi=0;qi<46;qi++){int c=Q[k][qi];for(auto [ai,bi]:prods[c]){
     int a=A[i][ai],b=B[j][bi];
     bool ga=fbs[af[i]][a],gb=fbs[bf[j]][b];int gg=(ga&&gb);
     so.R.push_back({ai,bi,qi,a,b,c,0,gg});ca|=1ull<<ai;cb|=1ull<<bi;
    }}
    if(__builtin_popcountll(ca)<46||__builtin_popcountll(cb)<46){baddegree++;continue;}
    good++;
    if(so.solve(one)){pass++;cout<<"PASS "<<i<<" "<<j<<" "<<k<<" fields "<<af[i]<<" "<<bf[j]<<" "<<-1<<"\n";for(int v:so.chosen){auto r=so.R[v];cout<<r.a<<" "<<r.b<<" "<<r.c<<"\n";}cout.flush();}
   }
  }
  if(i%5==0)cerr<<"progress "<<i<<" pairs "<<pairs<<" triple "<<trip<<" degree "<<good<<" pass "<<pass<<" nodes "<<nodes<<" cap "<<cap<<endl;
 }
 cout<<"pairs "<<pairs<<" covered "<<covered<<" triple "<<trip<<" degree "<<good<<" exhausted "<<baddegree<<" pass "<<pass<<" nodes "<<nodes<<" cap "<<cap<<endl;
}
