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
void invariant(Spread& s){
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
Spread andre(int mask,string id){
 Spread s;s.id=id;s.x[0]=INF;s.x[1]=0;int h=2;
 for(int a=0;a<7;a++)for(int b=0;b<7;b++)if(a||b){
 int m=encode({a,b,3*b,a});int norm=reduce(a*a-3*b*b);
 if(mask>>(norm-1)&1)m=product(encode({1,0,0,6}),m);
 s.x[h++]=m;}assert(h==50);return s;
}
Spread nearfield(){
 Spread s;s.id="Zassenhaus";s.x[0]=INF;s.x[1]=0;int i=encode({0,1,-1,0}),j=encode({3,2,2,-3}),k=product(i,j);
 auto sum=[&](int a,int b){return diff(a,diff(0,b));};
 int h=product(encode({4,0,0,4}),sum(sum(E,i),sum(j,k))),t=product(encode({5,0,0,5}),sum(i,j));
 vector<int>G{E};set<int>seen{E};
 for(size_t z=0;z<G.size();z++)for(int m:{i,j,h,t}){int a=product(G[z],m);if(seen.insert(a).second)G.push_back(a);}
 assert(G.size()==48);copy(G.begin(),G.end(),s.x.begin()+2);return s;
}
int main(){
 setup();auto a=read("catalogue49.txt"); auto b=read("demp973.txt");assert(a.size()==1347&&b.size()==973);
 map<Key,vector<int>> groups;
 ifstream expected("source_invariants.txt");assert(expected);
 for(int i=0;i<(int)a.size();i++){auto&s=a[i];invariant(s);string id;expected>>id;assert(id==s.id);Reg r;FP f;for(int&x:r)expected>>x;for(int&x:f)expected>>x;assert(r==s.R&&f==s.F);groups[key(s)].push_back(i);}
 cout<<"Royle valid spreads: "<<a.size()<<"; independently confirmed R and F: "<<a.size()<<"\n";
 cout<<"Ordered matrices pairs per spread (including zero): "<<49*48<<"; unordered: "<<49*48/2<<"\n";
 cout<<"Distinct (R,F) keys: "<<groups.size()<<"\n";
 long test=0;int maxbucket=0;
 for(auto&[key,idx]:groups){maxbucket=max(maxbucket,(int)idx.size());for(size_t i=0;i<idx.size();i++)for(size_t j=i+1;j<idx.size();j++){test++;if(equiv(a[idx[i]],a[idx[j]])){cerr<<"Equivalent pair: "<<a[idx[i]].id<<" "<<a[idx[j]].id<<"\n";return 1;}}}
 cout<<"Exact GL4 inequivalence tests in colliding buckets: "<<test<<"; max bucket "<<maxbucket<<"; duplicates 0\n";
 // independent second catalogue: each one representative up to polarity, compare both transpose polar mates as needed.
 set<int> matched;int hits=0;map<int,int> kernels;ofstream cross("demp-crosswalk.txt");
 for(auto&s:b){invariant(s);auto it=groups.find(key(s));assert(it!=groups.end());vector<int> hit;
   for(int i:it->second)if(equiv(s,a[i]))hit.push_back(i);
   assert(hit.size()==1);int i=hit[0];assert(matched.insert(i).second);hits++;
   int ker=kernel_size(a[i]);assert(kernel_size(s)==ker);kernels[ker]++;cross<<s.id<<" "<<a[i].id<<" "<<ker<<"\n";
 }
 cout<<"Dempwolff independent matched (up to polarity source coverage): "<<hits<<"\n";
 set<string> absid;for(int i:matched){string id=a[i].id;if(id.back()=='a'||id.back()=='b')id.pop_back();assert(absid.insert(id).second);}assert(absid.size()==973);
 cout<<"Dempwolff distinct Royle base IDs: "<<absid.size()<<"\n"; for(auto [k,n]:kernels)cout<<"Kernel (973 reps) "<<k<<": "<<n<<"\n";
 set<int> typehits; vector<Spread> types;for(auto [mask,id]:vector<pair<int,string>>{{0,"regular"},{1,"Hall"},{11,"Dickson"},{3,"Andre3"},{5,"Andre5"},{7,"Andre7"},{12,"Andre12"},{13,"Andre13"}})types.push_back(andre(mask,id));
 types.push_back(nearfield());
 for(auto&s:types){invariant(s);auto it=groups.find(key(s));assert(it!=groups.end());int n=0;
 for(int i:it->second)if(equiv(s,a[i])){assert(typehits.insert(i).second);cout<<"Type "<<s.id<<" Royle "<<a[i].id;assert(equiv(s,a[i],true));cout<<"\n";n++;}assert(n==1);}
 assert(typehits.size()==9);
 // Negative control: duplicate one matrix; positive control: change axes + third normalization of a generic spread.
 auto s=a[0];auto v=norm3(s.x,7,12,23);Spread t;t.id="control";t.x[0]=INF;copy(v.begin(),v.end(),t.x.begin()+1);invariant(t);assert(equiv(s,t));
 cout<<"Control changed axes: equivalent\n";
 auto c=s.x;c[2]=c[3];assert(ds[diff(c[2],c[3])]==0);cout<<"Control duplicate matrix: singular difference\n";
}
