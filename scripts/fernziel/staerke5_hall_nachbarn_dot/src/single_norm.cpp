#include "base.h"
using U=uint64_t;
struct Edge {int d,a,b;};
vector<int> Ds,A,B;
vector<U>bad;U all;
vector<uint16_t> subtable,addtable;int sub(int a,int b){return subtable[a*N+b];}int sumat(int a,int b){return addtable[a*N+b];}
struct Search{
 vector<Edge> chosen,ans;vector<int>skip;long long caplimit,visits=0;bool cap=false;int maxdepth=0;
 vector<int> depth;
 bool push(vector<U>&V,int i,int j,int budget){
  int b=mul(A[j],Ds[i]);
  V[i]=0;int empty=0;
  vector<pair<int,int>>lines;
  for(auto a:chosen){int F=mul(sub(b,a.b),inv[sub(Ds[i],Ds[a.d])]);int E=sub(b,mul(F,Ds[i]));lines.push_back({F,E});}
  for(int k=0;k<(int)Ds.size();k++)if(V[k]){V[k]&=~bad[mul(b,inv[Ds[k]])];V[k]&=~(1ull<<j);
   for(auto [F,E]:lines){if(!V[k])break;V[k]&=~bad[sumat(F,mul(E,inv[Ds[k]]))];}
   if(!V[k]&&++empty>budget)return false;
  }
  return true;
 }
 bool rec(vector<U> V,int need){
  if(need<=0){ans=chosen;return 1;}
  if(++visits>caplimit){cap=1;return 0;}
  int k=-1,n=0;for(int j=0;j<(int)V.size();j++)if(V[j]){n++;if(k<0||__builtin_popcountll(V[j])<__builtin_popcountll(V[k]))k=j;}
  if(n<need)return 0;maxdepth=max(maxdepth,(int)chosen.size());depth[chosen.size()]++;
  U m=V[k];V[k]=0;
  while(m){int a=__builtin_ctzll(m);m&=m-1;auto W=V;if(!push(W,k,a,n-need))continue;chosen.push_back({k,a,mul(A[a],Ds[k])});if(rec(move(W),need-1))return 1;chosen.pop_back();if(cap)return 0;}
  if(n>need&&rec(move(V),need))return 1;
  return 0;
 }
 bool start(int d,int a,int miss,int target){
  vector<U>V(Ds.size(),all);if(miss>=0)V[miss]=0;
  if(!push(V,d,a,(int)Ds.size()-(miss>=0)-target))return false;
  chosen={{d,a,mul(A[a],Ds[d])}};return rec(move(V),target-1);
 }
};
int main(int argc,char**argv){
 init(atoi(argv[1]));int ns=2;while(1){int s=1;for(int j=0;j<(p-1)/2;j++)s=s*ns%p;if(s==p-1)break;ns++;}
 int rho=0;while(r(rho*ns)!=p-1)rho++;
 for(int d=1;d<N;d++)if(tr(d)==0&&detv[d]==rho)Ds.push_back(d);
 int chosenmask=atoi(argv[2]),target=atoi(argv[3]);long long limit=atoll(argv[4]);int from=argc>5?atoi(argv[5]):0,to=argc>6?atoi(argv[6]):1000000000;
 subtable.resize(N*N);addtable.resize(N*N);vector<int>neg(N);for(int x=0;x<N;x++)neg[x]=sc(x,-1);for(int x=0;x<N;x++)for(int y=0;y<N;y++){subtable[x*N+y]=add(x,neg[y]);addtable[x*N+y]=add(x,y);}
 bad.resize(N);int id,m,k,a0,g;long long totalnodes=0;int caps=0,positive=0,processed=0,maxdepth=0;
 while(cin>>id>>m>>k>>a0>>g){A.resize(p*p-1);for(int&x:A)cin>>x;if(k!=chosenmask||id<from||id>=to)continue;
  auto it=find(A.begin(),A.end(),I);assert(it!=A.end());int first=it-A.begin();
  fill(bad.begin(),bad.end(),0);for(int x=0;x<N;x++)for(int j=0;j<(int)A.size();j++)if(!detv[sub(A[j],x)])bad[x]|=1ull<<j;
  all=A.size()==64?~0ull:(1ull<<A.size())-1;Search S;S.caplimit=limit;S.depth.resize(Ds.size()+1);bool ok=S.start(0,first,-1,target);totalnodes+=S.visits;caps+=S.cap;positive+=ok;processed++;maxdepth=max(maxdepth,S.maxdepth);
  cout<<id<<" "<<m<<" "<<k<<" nodes "<<S.visits<<" maxdepth "<<S.maxdepth<<" cap "<<S.cap<<" positive "<<ok;for(auto e:S.ans)cout<<" "<<Ds[e.d]<<","<<A[e.a]<<","<<e.b;cout<<endl;
 }
 cout<<"mask "<<chosenmask<<" processed "<<processed<<" nodes "<<totalnodes<<" maxdepth "<<maxdepth<<" CAP "<<caps<<" positive "<<positive<<endl;
}
