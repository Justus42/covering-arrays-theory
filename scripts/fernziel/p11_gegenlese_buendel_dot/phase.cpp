#include <array>
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <vector>
#include <unordered_map>
#include <chrono>
using namespace std;
using U=uint64_t;
using Mask=uint32_t;
constexpr int p=11,h=5,m=50;
using Perm=array<int,p>;
struct Phase{U a=0,b=0; void put(int i,int q){if(i<12)a|=U(q)<<(3*i);else b|=U(q)<<(3*(i-12));}int get(int i)const{return i<12?(a>>(3*i))&7:(b>>(3*(i-12)))&7;}};
struct Block{Mask mask;vector<Phase> L;};
struct Entry{int i,j;U a,b;};
struct Domain{int cls;vector<Entry> e;};
struct UF{vector<int> a;UF(int n):a(n){iota(a.begin(),a.end(),0);}int root(int i){return a[i]==i?i:a[i]=root(a[i]);}void join(int i,int j){i=root(i);j=root(j);if(i!=j)a[j]=i;}};
int orb[p][p],ph[p][p]; Mask full=(1u<<24)-1,origin[m];
vector<Perm> E;int mult[m][m],iv[m];vector<Block> blocks;vector<int> idx(1<<24,-1);long long linecount=0;
int pc(Mask x){return __builtin_popcount(x);}int bc(U x){return __builtin_popcountll(x);}U bit(int x,int y){return 1u<<orb[x][y];}
int id(const Perm& f){auto it=find(E.begin(),E.end(),f);assert(it!=E.end());return it-E.begin();}
Perm comp(const Perm& a,const Perm& b){Perm f;for(int x=0;x<p;x++)f[x]=a[b[x]];return f;}
Perm inverse(const Perm& a){Perm b;for(int x=0;x<p;x++)b[a[x]]=x;return b;}
void prepare(){
 for(auto& row:orb)fill(begin(row),end(row),-1);int next=0;
 for(int x=0;x<p;x++)for(int y=0;y<p;y++)if((x||y)&&orb[x][y]<0){int u=x,v=y;for(int k=0;k<h;k++){orb[u][v]=next;ph[u][v]=k;u=3*u%p;v=3*v%p;}next++;}
 assert(next==24);
 for(int a=1;a<p;a++)for(int b=1;b<p;b++){Perm f{};int x=1,y=2,z=a,w=b;for(int i=0;i<h;i++){f[x]=z;f[y]=w;x=3*x%p;y=3*y%p;z=3*z%p;w=3*w%p;}Perm s=f;sort(s.begin(),s.end());if(adjacent_find(s.begin(),s.end())==s.end())E.push_back(f);}
 assert(E.size()==50&&E[0][1]==1&&E[0][2]==2);for(int i=0;i<m;i++){origin[i]=bit(1,E[i][1])|bit(2,E[i][2]);iv[i]=id(inverse(E[i]));for(int j=0;j<m;j++)mult[i][j]=id(comp(E[i],E[j]));}
}
void genpencil(int need,int start,Mask used,U key,vector<U>& out){if(!need){out.push_back(key);return;}for(int i=start;i<m;i++)if(!(used&origin[i]))genpencil(need-1,i+1,used|origin[i],key|(U(1)<<i),out);}
vector<pair<U,int>> reps(int r){vector<U> all;genpencil(r-1,1,origin[0],1,all);unordered_map<U,int> lookup;for(int i=0;i<(int)all.size();i++)lookup.emplace(all[i],i);UF d(all.size());
 vector<array<int,m>> actions;
 // Independent orbit closure under every elementary normalizer generator.
 vector<Perm> gens;
 for(auto ab: {pair<int,int>(3,2),pair<int,int>(1,6),pair<int,int>(2,1)}){Perm f{};int x=1,y=2,a=ab.first,b=ab.second;for(int i=0;i<h;i++){f[x]=a;f[y]=b;x=3*x%p;y=3*y%p;a=3*a%p;b=3*b%p;}gens.push_back(f);}
 Perm u{};for(int a:{1,2}){int x=a,b=a;for(int i=0;i<h;i++){u[x]=b;x=3*x%p;b=9*b%p;}}gens.push_back(u);
 for(auto g:gens){array<int,m>a;auto inv=inverse(g);for(int i=0;i<m;i++)a[i]=id(comp(g,comp(E[i],inv)));actions.push_back(a);}
 for(int i=0;i<(int)all.size();i++){
  vector<int> z;for(U b=all[i];b;b&=b-1)z.push_back(__builtin_ctzll(b));
  U a=0;for(int v:z)a|=U(1)<<iv[v];d.join(i,lookup.at(a));
  for(int v:z){a=0;for(int w:z)a|=U(1)<<mult[iv[v]][w];d.join(i,lookup.at(a));}
  for(auto& act:actions){a=0;for(int v:z)a|=U(1)<<act[v];d.join(i,lookup.at(a));}
 }
 // Lexicographic first sorted list is the pencil order used by Astra.
 auto less=[](U a,U b){if(a==b)return false;U low=(a^b)&-(a^b);return bool(a&low);};
 vector<U> best(all.size(),0);vector<int> weight(all.size(),0);for(int i=0;i<(int)all.size();i++){int k=d.root(i);weight[k]++;if(!best[k]||less(all[i],best[k]))best[k]=all[i];}
 vector<pair<U,int>> out;for(int i=0;i<(int)all.size();i++)if(weight[i])out.push_back({best[i],weight[i]});sort(out.begin(),out.end(),[&](auto a,auto b){return less(a.first,b.first);});int sum=0;for(auto a:out)sum+=a.second;assert(sum==(int)all.size());
 cout<<"pencils "<<all.size()<<" representatives "<<out.size()<<" weightsum "<<sum<<endl;return out;
}
void genline(int x,Mask usedY,Mask usedO,Phase phase){
 if(x==p){int j=idx[usedO];if(j<0){idx[usedO]=j=blocks.size();blocks.push_back({usedO,{}});}blocks[j].L.push_back(phase);linecount++;return;}
 for(int y=0;y<p;y++)if(!(usedY>>y&1)&&!(usedO&bit(x,y))){Phase q=phase;q.put(orb[x][y],ph[x][y]);genline(x+1,usedY|1u<<y,usedO|bit(x,y),q);}
}
void lines(){for(int a:{1,2}){Phase f;f.put(orb[0][a],ph[0][a]);genline(1,1u<<a,bit(0,a),f);}size_t mx=0;for(auto& b:blocks)mx=max(mx,b.L.size());cout<<"line phase assignments "<<linecount<<" masks "<<blocks.size()<<" max block "<<mx<<endl;assert(mx<=64);}
bool orth(const Phase&x,const Phase&y,Mask common){int seen=0;while(common){int i=__builtin_ctz(common);common&=common-1;int d=x.get(i)-y.get(i);if(d<0)d+=h;int b=1<<d;if(seen&b)return false;seen|=b;}return true;}
U compat(const Phase& a,Mask ma,int ib,U mask){auto& b=blocks[ib];Mask c=ma&b.mask;assert(pc(c)==h);U o=0;for(U x=mask;x;x&=x-1){int j=__builtin_ctzll(x);if(orth(a,b.L[j],c))o|=U(1)<<j;}return o;}
U avail(int i){size_t n=blocks[i].L.size();return n==64?~U(0):(U(1)<<n)-1;}
long long cost(const Domain& d){long long n=0;for(auto a:d.e)n+=(long long)bc(a.a)*bc(a.b);return n;}
long long ans=0,nodes=0;
void search(vector<Domain> dom){nodes++;if(dom.empty()){ans++;return;}
 int first=0;long long best=cost(dom[0]);for(int i=1;i<(int)dom.size();i++){long long x=cost(dom[i]);if(x<best){best=x;first=i;}}if(!best)return;
 Domain selected=move(dom[first]);dom.erase(dom.begin()+first);
 // With one class left, choices from each pair's two phase domains are independent.
 if(dom.empty()){ans+=best;return;}
 for(auto e:selected.e){Mask ma=blocks[e.i].mask,mb=blocks[e.j].mask;
  vector<Domain> reduced;bool ok=true;
  for(auto& d:dom){Domain z{d.cls,{}};for(auto f:d.e)if(pc(ma&blocks[f.i].mask)==h&&pc(ma&blocks[f.j].mask)==h&&pc(mb&blocks[f.i].mask)==h&&pc(mb&blocks[f.j].mask)==h)z.e.push_back(f);if(z.e.empty()){ok=false;break;}reduced.push_back(move(z));}
  if(!ok)continue;
  // Pick one phase variable per class orbit; use MRV propagation after the pair.
  for(U aa=e.a;aa;aa&=aa-1){auto& a=blocks[e.i].L[__builtin_ctzll(aa)];vector<Domain> A;bool good=true;
   for(auto& d:reduced){Domain z{d.cls,{}};for(auto f:d.e){U u=compat(a,ma,f.i,f.a);if(!u)continue;U v=compat(a,ma,f.j,f.b);if(v)z.e.push_back({f.i,f.j,u,v});}if(z.e.empty()){good=false;break;}A.push_back(move(z));}
   if(!good)continue;
   for(U bb=e.b;bb;bb&=bb-1){auto& b=blocks[e.j].L[__builtin_ctzll(bb)];vector<Domain> B;bool fit=true;
    for(auto& d:A){Domain z{d.cls,{}};for(auto f:d.e){U u=compat(b,mb,f.i,f.a);if(!u)continue;U v=compat(b,mb,f.j,f.b);if(v)z.e.push_back({f.i,f.j,u,v});}if(z.e.empty()){fit=false;break;}B.push_back(move(z));}
    if(fit)search(move(B));
   }
  }
 }
}
long long solve(U key){vector<int> q;for(U x=key;x;x&=x-1)q.push_back(__builtin_ctzll(x));vector<Domain> D;for(int e:q)D.push_back({e,{}});
 for(int j=0;j<(int)blocks.size();j++){Mask m=blocks[j].mask;if(!(m&bit(0,1)))continue;int miss=-1;bool ok=true;
  for(int c=0;c<(int)q.size();c++){int s=pc(m&origin[q[c]]);if(s==2||(s==0&&miss>=0)){ok=false;break;}if(s==0)miss=c;}
  if(!ok||miss<0)continue;int a=idx[full^origin[q[miss]]^m];if(a<0)continue;D[miss].e.push_back({j,a,avail(j),avail(a)});
 }
 ans=0;search(move(D));return ans;
}
int main(int argc,char**argv){int k=argc>1?atoi(argv[1]):7;prepare();auto R=reps(k-2);lines();long long raw=0,weighted=0;int done=0;for(auto [key,w]:R){auto a=solve(key);raw+=a;weighted+=a*w;done++;if(a)cout<<"hit rep "<<done-1<<" pencil "<<key<<" weight "<<w<<" count "<<a<<endl;if(done%10==0)cerr<<"progress "<<done<<"/"<<R.size()<<" nodes "<<nodes<<endl;}
 cout<<"k "<<k<<" raw "<<raw<<" weighted "<<weighted<<" nodes "<<nodes<<endl;}

