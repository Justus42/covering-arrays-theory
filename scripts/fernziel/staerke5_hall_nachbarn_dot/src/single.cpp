#include "base.h"
using U=uint64_t;
struct Edge {int d,a,b;};
vector<int> Ds,A,B;
vector<U>bad;U all;
int sub(int a,int b){return add(a,sc(b,-1));}
struct Search{
 vector<Edge> chosen,ans;vector<int>skip;long long caplimit,visits=0;bool cap=false;int maxdepth=0;
 vector<int> depth;
 bool push(vector<U>&V,int i,int j,int budget){
  int b=mul(A[j],Ds[i]);
  V[i]=0;int empty=0;
  vector<pair<int,int>>lines;
  for(auto a:chosen){int F=mul(sub(b,a.b),inv[sub(Ds[i],Ds[a.d])]);int E=sub(b,mul(F,Ds[i]));lines.push_back({F,E});}
  for(int k=0;k<(int)Ds.size();k++)if(V[k]){V[k]&=~bad[mul(b,inv[Ds[k]])];V[k]&=~(1ull<<j);
   for(auto [F,E]:lines){if(!V[k])break;V[k]&=~bad[add(F,mul(E,inv[Ds[k]]))];}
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
 init(atoi(argv[1]));getfields();int ns=2;while(1){int s=1;for(int j=0;j<(p-1)/2;j++)s=s*ns%p;if(s==p-1)break;ns++;}
 int rho=0;while(r(rho*ns)!=p-1)rho++;
 for(int d=1;d<N;d++)if(tr(d)==0&&detv[d]==rho)Ds.push_back(d);
 int mask=atoi(argv[2]);int target=atoi(argv[3]);long long limit=atoll(argv[4]);int which=argc>5?atoi(argv[5]):-1;
 for(int x:fields[0])if(x&&!(mask>>(detv[x]-1)&1))A.push_back(x);for(int x:anti[0])if(mask>>(r(-detv[x])-1)&1)A.push_back(x);sort(A.begin(),A.end());assert(A.size()==p*p-1&&A.size()<=64);
 for(int i=0;i<(int)A.size();i++)for(int j=0;j<i;j++)assert(detv[sub(A[i],A[j])]);
 // Group of left multipliers preserving the actual A-spread set.
 vector<int>G;for(int x=1;x<N;x++)if(detv[x]){bool ok=1;for(int a:A)if(!binary_search(A.begin(),A.end(),mul(x,a))){ok=0;break;}if(ok)G.push_back(x);}
 set<int>seen;vector<int>orbit;
 for(int i=0;i<(int)A.size();i++)if(!seen.count(A[i])){orbit.push_back(i);for(int g:G)seen.insert(mul(g,A[i]));}
 assert(seen.size()==A.size());
 bad.resize(N);for(int x=0;x<N;x++)for(int j=0;j<(int)A.size();j++)if(!detv[sub(A[j],x)])bad[x]|=1ull<<j;
 all=A.size()==64?~0ull:(1ull<<A.size())-1;cout<<"p "<<p<<" mask "<<mask<<" target "<<target<<" left multipliers "<<G.size()<<" A-orbits "<<orbit.size()<<" Ds "<<Ds.size()<<endl;
 long long nodes=0;int caps=0,positive=0,stage=0;
 for(int d=0;d<=(target<(int)Ds.size());d++)for(int a:orbit){if(which>=0&&which!=stage++){continue;}if(which<0)stage++;
  Search S;S.caplimit=limit;S.depth.resize(Ds.size()+1);bool ok=S.start(d,a,d?0:-1,target);nodes+=S.visits;caps+=S.cap;positive+=ok;
  cout<<"stage "<<stage-1<<" D "<<d<<" A "<<A[a]<<" nodes "<<S.visits<<" maxdepth "<<S.maxdepth<<" cap "<<S.cap<<" positive "<<ok;for(auto e:S.ans)cout<<" "<<Ds[e.d]<<","<<A[e.a]<<","<<e.b;cout<<endl;
 }
 cout<<"total nodes "<<nodes<<" CAP "<<caps<<" positive "<<positive<<endl;
}
