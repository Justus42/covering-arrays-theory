#include "base.h"
using U=__uint128_t;using W=uint64_t;
struct Edge{int d,a,b;};
vector<int>Ds,A;vector<uint16_t>subtable,addtable;
int sub(int a,int b){return subtable[a*N+b];}int suma(int a,int b){return addtable[a*N+b];}
int bit(U a){assert(a);return (W)a?__builtin_ctzll((W)a):64+__builtin_ctzll((W)(a>>64));}
int pop(U a){return __builtin_popcountll((W)a)+__builtin_popcountll((W)(a>>64));}
int bitw(W a){return __builtin_ctzll(a);}
using Dom=array<U,42>;vector<U>bad;vector<U>models;vector<W>allow;unordered_map<W,U>memo;
U pool(W m){auto it=memo.find(m);if(it!=memo.end())return it->second;U x=0;W z=m;while(z){int i=bitw(z);z&=z-1;x|=models[i];}return memo[m]=x;}
struct Tree{
 long long visits=0,limit;bool cap=false;int maxdepth=0;vector<Edge>chosen,ans;
 W prune(Dom&V,W P,int need){if(!P)return 0;int n=0;for(U x:V)n+=!!x;if(n<need)return 0;
  if((P&(P-1))==0)return P;
  W S=P;while(S){int z=bitw(S);S&=S-1;int k=0;for(U v:V)if(v&models[z])k++;if(k<need)P&=~(1ull<<z);}
  if(P){U avail=pool(P);for(U&v:V)v&=avail;}return P;
 }
 bool push(Dom&V,int i,int j,int budget,W P){
  int b=mul(A[j],Ds[i]);V[i]=0;int empty=0;U avail=pool(P);
  // Fixed pair extrapolations: the DD constraint on A_k is A_k != singular difference with F+E D_k^{-1}.
  int fs[42],es[42],nl=0;
  for(auto a:chosen){int F=mul(sub(b,a.b),inv[sub(Ds[i],Ds[a.d])]);fs[nl]=F;es[nl++]=sub(b,mul(F,Ds[i]));}
  for(int k=0;k<42;k++)if(V[k]){V[k]&=avail&~bad[mul(b,inv[Ds[k]])]&~(U(1)<<j);
   for(int z=0;z<nl&&V[k];z++)V[k]&=~bad[suma(fs[z],mul(es[z],inv[Ds[k]]))];
   if(!V[k]&&++empty>budget)return false;
  }
  return true;
 }
 bool rec(Dom V,int need,W P){
  if(!need){ans=chosen;return 1;}if(++visits>limit){cap=1;return 0;}
  P=prune(V,P,need);if(!P)return false;
  int k=-1,n=0;for(int j=0;j<42;j++)if(V[j]){n++;if(k<0||pop(V[j])<pop(V[k]))k=j;}if(n<need)return 0;
  maxdepth=max(maxdepth,(int)chosen.size());U m=V[k];V[k]=0;
  while(m){int a=bit(m);m&=m-1;W P1=P&allow[a];if(!P1)continue;auto W1=V;if(!push(W1,k,a,n-need,P1))continue;chosen.push_back({k,a,mul(A[a],Ds[k])});if(rec(W1,need-1,P1))return 1;chosen.pop_back();if(cap)return 0;}
  if(n>need&&rec(V,need,P))return 1;return 0;
 }
 bool start(int first,int target,W P){Dom V;V.fill(pool(P));if(!push(V,0,first,42-target,P))return false;chosen={{0,first,mul(A[first],Ds[0])}};return rec(V,target-1,P);}
};
int main(int argc,char**argv){
 init(7);int ns=3,rho=0;while(r(rho*ns)!=p-1)rho++;for(int d=1;d<N;d++)if(tr(d)==0&&detv[d]==rho)Ds.push_back(d);assert(Ds.size()==42);
 subtable.resize(N*N);addtable.resize(N*N);vector<int>neg(N);for(int x=0;x<N;x++)neg[x]=sc(x,-1);for(int x=0;x<N;x++)for(int y=0;y<N;y++){subtable[x*N+y]=add(x,neg[y]);addtable[x*N+y]=add(x,y);}
 bad.resize(N);int from=atoi(argv[1]),to=atoi(argv[2]),target=atoi(argv[3]);long long limit=atoll(argv[4]);int id,k,processed=0,caps=0,pos=0,maxd=0;long long nodes=0;
 while(cin>>id>>k){vector<vector<int>>V(k,vector<int>(48));for(auto&v:V)for(int&x:v)cin>>x;if(id<from||id>=to)continue;
  assert(k<=64);set<int>S;for(auto&v:V)S.insert(v.begin(),v.end());A.assign(S.begin(),S.end());assert(A.size()<=128);
  models.assign(k,0);allow.assign(A.size(),0);memo.clear();
  for(int m=0;m<k;m++)for(int a:V[m]){int i=lower_bound(A.begin(),A.end(),a)-A.begin();models[m]|=U(1)<<i;allow[i]|=1ull<<m;}
  fill(bad.begin(),bad.end(),0);for(int x=0;x<N;x++)for(int j=0;j<(int)A.size();j++)if(!detv[sub(A[j],x)])bad[x]|=U(1)<<j;
  int first=lower_bound(A.begin(),A.end(),I)-A.begin();assert(A[first]==I);
  W P=k==64?~0ull:(1ull<<k)-1;assert(allow[first]==P);Tree T;T.limit=limit;bool ok=T.start(first,target,P);
  nodes+=T.visits;caps+=T.cap;pos+=ok;maxd=max(maxd,T.maxdepth);processed++;
  cout<<id<<" models "<<k<<" union "<<A.size()<<" nodes "<<T.visits<<" maxdepth "<<T.maxdepth<<" cap "<<T.cap<<" positive "<<ok;for(auto e:T.ans)cout<<" "<<Ds[e.d]<<","<<A[e.a]<<","<<e.b;cout<<endl;
 }
 cout<<"processed "<<processed<<" nodes "<<nodes<<" depth "<<maxd<<" CAP "<<caps<<" positive "<<pos<<endl;
}
