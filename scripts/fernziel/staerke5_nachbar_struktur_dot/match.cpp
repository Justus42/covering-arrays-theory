// Independent F7 verifier, exact marked equivalence test via pair stabilizers.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <map>
#include <numeric>
#include <set>
#include <sstream>
#include <string>
#include <vector>
using namespace std;
using U=uint16_t;
const int N=2401, INF=N;
using M=array<int,4>; using Face=array<U,50>; using Reg=array<int,6>; using FP=array<int,13>;
int reduce(int x){x%=7;return x<0?x+7:x;}
int encode(M a){int r=0;for(int x:a)r=r*7+reduce(x);return r;}
M decode(int r){M a;for(int i=3;i>=0;--i){a[i]=r%7;r/=7;}return a;}
int unitinv(int x){for(int i=1;i<7;i++)if(i*x%7==1)return i;return 0;}
int det(M a){return reduce(a[0]*a[3]-a[1]*a[2]);}
M mul(M a,M b){return {a[0]*b[0]+a[1]*b[2],a[0]*b[1]+a[1]*b[3],a[2]*b[0]+a[3]*b[2],a[2]*b[1]+a[3]*b[3]};}
int E=encode({1,0,0,1});
vector<U> times(N*N), sub(N*N); array<U,N> iv{},scalar{}; array<int,N> ds{};
vector<int> pgl;
vector<array<U,N>> conjugations;
int product(int a,int b){return times[a*N+b];}
int diff(int a,int b){return sub[a*N+b];}
void setup(){
 for(int a=0;a<N;a++){auto A=decode(a);ds[a]=det(A);
   if(ds[a]) {int z=unitinv(ds[a]);iv[a]=encode({z*A[3],-z*A[1],-z*A[2],z*A[0]});}
   int h=0;for(int x:A)if(x){h=unitinv(x);break;}
   scalar[a]=encode({h*A[0],h*A[1],h*A[2],h*A[3]});
   if(ds[a]&&scalar[a]==a)pgl.push_back(a);
   for(int b=0;b<N;b++){auto B=decode(b);times[a*N+b]=encode(mul(A,B));sub[a*N+b]=encode({A[0]-B[0],A[1]-B[1],A[2]-B[2],A[3]-B[3]});}
 }
 assert(pgl.size()==336);
 for(int t:pgl){array<U,N> row;for(int a=0;a<N;a++)row[a]=product(product(iv[t],a),t);conjugations.push_back(row);}
}
struct Spread{
 string id;Face x;
 Reg R{};FP F{};
 array<array<int,50>,50> edge{};
 array<vector<int>,50> vertex;
};
vector<Spread> read(string name){
 ifstream f(name);assert(f);vector<Spread>a;string l;
 while(getline(f,l)){istringstream s(l);Spread r;s>>r.id;r.x[0]=INF;r.x[1]=0;
 for(int i=2;i<50;i++){string t;s>>t;assert(t.size()==4);M m;for(int j=0;j<4;j++){assert(t[j]>='0'&&t[j]<='6');m[j]=t[j]-'0';}r.x[i]=encode(m);}
 string extra;assert(!(s>>extra));assert(set<U>(r.x.begin(),r.x.end()).size()==50);
 a.push_back(r);}
 return a;
}
int norm(const Face&s,int i,int j,int k){
 int a=s[i],b=s[j],c=s[k];assert(i!=j&&i!=k&&j!=k);
 // x' = v-uB, y'=v-uA, if both axes finite.
 if(a==INF)return iv[diff(c,b)];
 if(b==INF)return diff(c,a);
 if(c==INF)return E;
 return product(iv[diff(c,b)],diff(c,a));
}
vector<int> norm3(const Face&s,int i,int j,int k){
 int r=norm(s,i,j,k);vector<int> a{0};
 for(int h=0;h<50;h++)if(h!=i&&h!=j)a.push_back(product(norm(s,i,j,h),iv[r]));
 sort(a.begin(),a.end());assert(a.size()==49);return a;
}
int sign(int d){return d==0?0:(d==1||d==2||d==4?1:-1);}
void invariant(Spread& s){ s.R={};s.F={};for(auto &v:s.vertex)v.clear();
 for(int i=1;i<50;i++)for(int j=i+1;j<50;j++)assert(ds[diff(s.x[i],s.x[j])]);
 int A[50][50]{}, Q[50][50]{};
 for(int i=1;i<50;i++)A[i][0]=A[0][i]=1;
 for(int i=1;i<50;i++)for(int j=1;j<50;j++)A[i][j]=sign(ds[diff(s.x[i],s.x[j])]);
 for(int i=0;i<50;i++)for(int j=i+1;j<50;j++){int t=0;for(int k=0;k<50;k++)t+=A[i][k]*A[j][k];t=abs(t);assert(t%4==0&&t<=48);Q[i][j]=Q[j][i]=t;s.F[t/4]+=2;}
 // each pair splits remaining 48 components into scalar rays. r=2+size of ray.
 // A regulus with r>=3 components contributes once to r choose 2 pair counts.
 for(int i=0;i<50;i++)for(int j=i+1;j<50;j++){
   array<int,48> rays;int n=0;
   for(int k=0;k<50;k++)if(k!=i&&k!=j)rays[n++]=scalar[norm(s.x,i,j,k)];
   sort(rays.begin(),rays.end());int h[7]{};
   for(int k=0;k<n;){int l=k+1;while(l<n&&rays[k]==rays[l])l++;int z=l-k;assert(z>=1&&z<=6);h[z]++;s.R[6-z]++;k=l;}
   // unique encoding of pair-local regulus histogram and absolute two-graph pairing.
   int e=Q[i][j]/4;for(int z=2;z<=6;z++)e=e*25+h[z];s.edge[i][j]=s.edge[j][i]=e;
 }
 for(int z=1;z<=6;z++){int r=z+2, d=r*(r-1)/2;assert(s.R[6-z]%d==0);s.R[6-z]/=d;}
 for(int i=0;i<50;i++){for(int j=0;j<50;j++)if(i!=j)s.vertex[i].push_back(s.edge[i][j]);sort(s.vertex[i].begin(),s.vertex[i].end());}
}
int kernel_size(const Spread&s){
 auto n=norm3(s.x,0,1,2);
 int count=0;
 for(int k=0;k<N;k++){bool ok=true;for(int a:n)if(product(k,a)!=product(a,k)){ok=false;break;}if(ok)count++;}
 return count;
}
using Key=pair<Reg,FP>;
Key key(const Spread&s){return {s.R,s.F};}
bool equiv(const Spread&a,const Spread&b, bool witness=false){
 if(key(a)!=key(b))return false;
 array<vector<int>,50> cand;
 for(int i=0;i<50;i++){for(int j=0;j<50;j++)if(a.vertex[i]==b.vertex[j])cand[i].push_back(j);if(cand[i].empty())return false;}
 // pick three components with smallest vertex candidate sets; optionally smallest edge candidates.
 vector<int> v(50);iota(v.begin(),v.end(),0);
 stable_sort(v.begin(),v.end(),[&](int i,int j){return cand[i].size()<cand[j].size();});
 int i=v[0],j=v[1],k=v[2];auto x=norm3(a.x,i,j,k);
 array<bool,N> have{};for(int m:x)have[m]=true;
 // Pick first nontrivial restriction in the conjugacy search; early fail on each slope.
 for(int p:cand[i])for(int q:cand[j])if(p!=q&&a.edge[i][j]==b.edge[p][q])
 for(int r:cand[k])if(r!=p&&r!=q&&a.edge[i][k]==b.edge[p][r]&&a.edge[j][k]==b.edge[q][r]){
   auto y=norm3(b.x,p,q,r);
   for(size_t t=0;t<conjugations.size();t++){
     bool ok=true;for(int m:y)if(!have[conjugations[t][m]]){ok=false;break;}
     if(ok){if(witness)cout<<" witness "<<i<<","<<j<<","<<k<<" -> "<<p<<","<<q<<","<<r<<" conj="<<pgl[t];return true;}
   }
 }
 return false;
}
int main(){setup();auto a=read("catalogue_subset.txt"),b=read("newspreads.txt");assert(a.size()==28);map<Key,vector<int>> groups;for(int i=0;i<(int)a.size();i++){invariant(a[i]);groups[key(a[i])].push_back(i);}map<string,int> hits;for(auto&s:b){invariant(s);auto k=key(s);assert(groups.count(k));int count=0;cout<<s.id<<" ";for(int i:groups[k]){auto&t=a[i];if(equiv(s,t)){cout<<t.id;assert(equiv(s,t,true));hits[t.id]++;count++;}}assert(count==1);cout<<"\n";}cout<<"types";for(auto [id,n]:hits) cout<<" "<<id<<":"<<n;cout<<"\n";}
