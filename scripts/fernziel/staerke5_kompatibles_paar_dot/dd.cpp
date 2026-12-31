// Exact DD decision after the three-anchor product reduction.
// Each candidate is a pair (A,B) in distinct 2-D fields; Q=B A^{-1}
// is a slope of the actual completed star at the common anchor.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <map>
#include <sstream>
#include <string>
#include <vector>
using namespace std;
using M=array<int,4>;
int p,q,sz;
int norm(int x){x%=p;return x<0?x+p:x;}
int det(M a){return norm(a[0]*a[3]-a[1]*a[2]);}
int invf(int x){x=norm(x);assert(x);for(int y=1;y<p;y++)if(x*y%p==1)return y;abort();}
M mul(M a,M b){return {norm(a[0]*b[0]+a[1]*b[2]),norm(a[0]*b[1]+a[1]*b[3]),norm(a[2]*b[0]+a[3]*b[2]),norm(a[2]*b[1]+a[3]*b[3])};}
M sub(M a,M b){for(int i=0;i<4;i++)a[i]=norm(a[i]-b[i]);return a;}
M inverse(M a){int t=invf(det(a));return {norm(t*a[3]),norm(-t*a[1]),norm(-t*a[2]),norm(t*a[0])};}
int id(M a){int r=0;for(int x:a)r=r*p+x;return r;}
M dec(int x){M a;for(int i=3;i>=0;i--){a[i]=x%p;x/=p;}return a;}
vector<uint16_t> dif,prod;vector<int> inv;
vector<uint8_t> good;
uint16_t diff(int a,int b){return dif[a*sz+b];}
uint16_t mult(int a,int b){return prod[a*sz+b];}
bool ok(int a,int b){return good[a*sz+b];}
constexpr int W=5,MAX=320;
struct Bit{
 array<uint64_t,W> v{};
 void add(int i){v[i>>6]|=1ull<<(i&63);}
 void remove(int i){v[i>>6]&=~(1ull<<(i&63));}
 bool has(int i)const{return v[i>>6]>>(i&63)&1;}
 int first()const{for(int j=0;j<W;j++)if(v[j])return 64*j+__builtin_ctzll(v[j]);return -1;}
 int count()const{int n=0;for(auto a:v)n+=__builtin_popcountll(a);return n;}
 Bit operator&(const Bit&b)const{Bit r;for(int i=0;i<W;i++)r.v[i]=v[i]&b.v[i];return r;}
 void drop(const Bit&b){for(int i=0;i<W;i++)v[i]&=~b.v[i];}
};
struct P{int a,b,s;};
struct Solve{
 vector<P>C;int n;vector<Bit> base;vector<vector<Bit>> centers;
 uint64_t nodes=0;int target;vector<int> chosen,witness;
 Solve(const vector<int>&F,const vector<int>&G,const vector<int>&S,int t):target(t){
  vector<vector<P>> by(sz);
  for(int a:G)for(int b:F){int s=mult(b,inv[a]);by[s].push_back({a,b,s});}
  for(int s:S){assert(by[s].size()==p-1);for(auto x:by[s])C.push_back(x);}
  n=C.size();assert(n<=MAX);base.resize(n);centers.resize(n);
  for(int i=0;i<n;i++)for(int j=0;j<i;j++)if(C[i].a!=C[j].a&&C[i].b!=C[j].b&&C[i].s!=C[j].s){base[i].add(j);base[j].add(i);}
  for(int s:S)for(int t:S)if(s!=t)assert(ok(s,t));
 }
 const vector<Bit>& center(int v){
  auto &A=centers[v];if(!A.empty())return A;A.resize(n);
  vector<int> rel(n,-1);Bit P0=base[v];for(int i=P0.first();i>=0;i=P0.first()){P0.remove(i);rel[i]=mult(diff(C[i].b,C[v].b),inv[diff(C[i].a,C[v].a)]);}
  // Literal determinant test for every pair in the link of v.
  for(int j=0;j<n;j++)if(rel[j]>=0){Bit X=base[j]&base[v];for(int k=X.first();k>=0&&k<j;k=X.first()){X.remove(k);if(ok(rel[j],rel[k])){A[j].add(k);A[k].add(j);}}}
  return A;
 }
 bool dfs(Bit P0,const vector<Bit>&A,int need){
  nodes++;if(!need){witness=chosen;return true;}if(P0.count()<need)return false;
  // Each greedy color is an independent set. Process vertices in reverse
  // color order; if the residual prefix has fewer than need colors, cut it.
  vector<int> vert,colors;Bit rem=P0;int c=0;
  while(rem.first()>=0){c++;Bit avail=rem;for(int j=avail.first();j>=0;j=avail.first()){vert.push_back(j);colors.push_back(c);rem.remove(j);avail.remove(j);avail.drop(A[j]);}}
  for(int l=vert.size()-1;l>=0;l--){
   if(colors[l]<need)return false;int j=vert[l];if(!P0.has(j))continue;P0.remove(j);
   Bit X=P0&A[j];if(X.count()+1<need)continue;
   chosen.push_back(j);if(need==1){witness=chosen;return true;}
   // Restrict pairhood to the link of the newly chosen triple centre.
   const auto &B=center(j);vector<Bit> newA(n);Bit U=X;
   for(int k=U.first();k>=0;k=U.first()){U.remove(k);newA[k]=A[k]&B[k]&X;}
   if(dfs(X,newA,need-1))return true;chosen.pop_back();
  }
  return false;
 }
 bool run(){
  // Choose smallest slope; normalize its lift by simultaneous scalar multiplication.
  for(int v=0;v<n;v+=p-1){if((n-v)/(p-1)<target)break;
   Bit P0=base[v];for(int j=0;j<v+p-1;j++)P0.remove(j);
   chosen={v};if(dfs(P0,center(v),target-1))return true;
  }
  return false;
 }
 void validate(){
  assert(witness.size()==target);
  for(int i:witness)for(int j:witness)if(i<j){assert(base[i].has(j));for(int k:witness)if(k>j){int x=mult(diff(C[j].b,C[i].b),inv[diff(C[j].a,C[i].a)]),y=mult(diff(C[k].b,C[i].b),inv[diff(C[k].a,C[i].a)]);assert(ok(x,y));}}
 }
};
int main(int argc,char**argv){
 p=atoi(argv[1]);q=p*p;sz=q*q;int target=atoi(argv[3]),limit=argc>4?atoi(argv[4]):999999;
 dif.resize(sz*sz);prod.resize(sz*sz);good.resize(sz*sz);inv.resize(sz,-1);
 vector<M> mats;for(int i=0;i<sz;i++){M a=dec(i);mats.push_back(a);if(det(a))inv[i]=id(inverse(a));}
 for(int i=0;i<sz;i++)for(int j=0;j<sz;j++){int d=id(sub(mats[i],mats[j]));dif[i*sz+j]=d;good[i*sz+j]=inv[d]>=0;prod[i*sz+j]=id(mul(mats[i],mats[j]));}
 ifstream in(argv[2]);assert(in);string l;vector<vector<int>> F(p*(p-1)/2);int cnt=0,surv=0;uint64_t total=0,maxnodes=0;map<int,int> hist;
 while(getline(in,l)){
  if(l.empty())continue;istringstream x(l);if(l[0]=='F'){string t;int i,v;x>>t>>i;while(x>>v)F[i].push_back(v);assert(F[i].size()==q-1);continue;}
  int h,cap,s; x>>h>>cap>>s;vector<int>S(s);for(int &v:S)x>>v;assert(cap>=target&&s>=target&&h>0&&h<(int)F.size()&&is_sorted(S.begin(),S.end())&&adjacent_find(S.begin(),S.end())==S.end());
  Solve A(F[h],F[0],S,target);bool yes=A.run();cnt++;total+=A.nodes;maxnodes=max(maxnodes,A.nodes);hist[cap]++;
  if(yes){surv++;A.validate();cout<<"survivor "<<cnt<<" H "<<h<<" cap "<<cap<<" slopes "<<s;for(int j:A.witness)cout<<" ("<<A.C[j].a<<","<<A.C[j].b<<","<<A.C[j].s<<")";cout<<endl;}
  if(cnt%100==0)cerr<<"progress "<<cnt<<" survivors "<<surv<<" nodes "<<total<<endl;
  if(cnt>=limit)break;
 }
 cout<<"DD p "<<p<<" target "<<target<<" cases "<<cnt<<" survivors "<<surv<<" nodes "<<total<<" maxnodes "<<maxnodes<<endl;
 cout<<"capacities";for(auto h:hist)cout<<" "<<h.first<<":"<<h.second;cout<<endl;
}
