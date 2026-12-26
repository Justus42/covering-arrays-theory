#include <bits/stdc++.h>
using namespace std;
using U=uint64_t;
int p,n,N,W,zero=0,id;
struct M{array<int,4>a;};
vector<M>mat;
int enc(M m){int r=0;for(int a:m.a)r=r*p+(a%p+p)%p;return r;}
int dt(M m){auto a=m.a;return ((a[0]*a[3]-a[1]*a[2])%p+p)%p;}
M add(M a,M b,int sign=1){for(int i=0;i<4;i++)a.a[i]=(a.a[i]+sign*b.a[i]+p)%p;return a;}
M mul(M a,M b){M c{};for(int i=0;i<2;i++)for(int j=0;j<2;j++)for(int k=0;k<2;k++)c.a[2*i+j]=(c.a[2*i+j]+a.a[2*i+k]*b.a[2*k+j])%p;return c;}
M inv(M a){int d=dt(a),e=1;assert(d);while(d*e%p!=1)e++;auto b=a.a;return M{{b[3]*e%p,(p-b[1])*e%p,(p-b[2])*e%p,b[0]*e%p}};}
vector<vector<uint16_t>>plusv,minusv,timesv;
vector<vector<U>>allowed;
vector<int>s,labels,c;
int rightmat[49][49][49];
using Dom=vector<vector<U>>;
long long hist[50],tries[50],dead[50],first[50][49],maxdepth=0,sols=0,nodes=0,limit=0;
int capdepth=49; bool stopped=false;ofstream rec;
int pop(const vector<U>&a){int r=0;for(U u:a)r+=__builtin_popcountll(u);return r;}
int center(int i,int j,int k,int a,int b){return plusv[a][timesv[minusv[b][a]][rightmat[i][j][k]]];}
bool place(Dom &d,int j,int v,int depth){
 for(int i=0;i<n;i++)if(i!=j&&c[i]>=0){
  for(int k=0;k<n;k++)if(c[k]<0&&k!=j){
   auto &dd=d[k];auto &B=allowed[center(i,j,k,c[i],v)];
   U any=0;for(int w=0;w<W;w++){dd[w]&=B[w];any|=dd[w];}
   if(!any){first[depth][k]++;return false;}
  }
 }
 return true;
}
void dfs(const Dom &d,int depth){
 if(stopped)return;
 if(limit&&nodes>=limit){stopped=true;return;}
 ++nodes;++hist[depth];maxdepth=max(maxdepth,(long long)depth);
 if(depth==7&&rec){ for(int j=0;j<n;j++){rec<<c[j]<<' ';if(c[j]<0)for(U a:d[j])rec<<hex<<a<<dec<<' ';}rec<<'\n';}
 if(depth==n){sols++;return;}if(depth==capdepth)return;
 int j=-1,b=N+1;for(int k=0;k<n;k++)if(c[k]<0){int v=pop(d[k]);if(v<b){b=v;j=k;}}
 for(int w=0;w<W;w++){U a=d[j][w];while(a){int v=w*64+__builtin_ctzll(a);a&=a-1;tries[depth]++;Dom dd=d;if(place(dd,j,v,depth)){c[j]=v;dfs(dd,depth+1);c[j]=-1;}else dead[depth]++;if(stopped)return;}}
}

struct Record{vector<vector<int>> d;vector<int>a;};
vector<Record> records;
vector<int> invs;
long long stats[8];
int mv(int t,int a){auto b=mat[a].a;int x=t==p?0:1,y=t==p?1:t;return ((x*b[0]+y*b[2])%p)*p+(x*b[1]+y*b[3])%p;}
vector<vector<int>> rowv;
bool augment(int j, vector<uint64_t>&d, vector<int>&owner, uint64_t &seen){
 uint64_t cand=d[j]&~seen;while(cand){int b=__builtin_ctzll(cand);cand&=cand-1;if(seen>>b&1)continue;seen|=1ULL<<b;if(owner[b]<0||augment(owner[b],d,owner,seen)){owner[b]=j;return true;}}
 return false;
}
bool match(vector<uint64_t> d){
 sort(d.begin(),d.end(),[](auto a,auto b){return __builtin_popcountll(a)<__builtin_popcountll(b);});
 vector<int> owner(p*p,-1);
 for(int j=0;j<(int)d.size();j++){uint64_t seen=0;if(!augment(j,d,owner,seen))return false;}return true;
}
bool onepivot(const Record&A,const Record&B,int i,int k){
 vector<vector<int>> ratios;
 for(int j=0;j<n;j++)if(j!=i&&j!=k){
  int ca=center(i,k,j,A.a[i],A.a[k]),cb=center(i,k,j,B.a[i],B.a[k]);
  vector<int> r;vector<char> used(N);
  for(int x:A.d[j])for(int y:B.d[j]){
   int aa=minusv[x][ca],bb=minusv[y][cb];if(invs[aa]<0||invs[bb]<0)continue;
   int rr=timesv[aa][invs[bb]];
   if(!used[rr]){used[rr]=1;r.push_back(rr);}
  }
  if(r.empty()){stats[2]++;return false;}
  ratios.push_back(move(r));
 }
 for(int i=0;i<(int)ratios.size();i++)if(ratios[i].size()==1)for(int j=i+1;j<(int)ratios.size();j++)if(ratios[j].size()==1&&!dt(mat[minusv[ratios[i][0]][ratios[j][0]]])){stats[5]++;return false;}
 // pairwise disjointness of graphs: exact arc consistency (bitset of GL differences)
 vector<vector<U>> masks;
 for(auto&r:ratios){vector<U>d(W);for(int x:r)d[x/64]|=1ULL<<(x%64);masks.push_back(move(d));}
 bool changed=true;
 while(changed){changed=false;for(int a=0;a<(int)ratios.size();a++)for(int b=0;b<(int)ratios.size();b++)if(a!=b){
  auto&r=ratios[a];int count=0;for(int x:r){U any=0;for(int w=0;w<W;w++)any|=allowed[x][w]&masks[b][w];if(any)r[count++]=x;else{masks[a][x/64]&=~(1ULL<<(x%64));changed=true;}}
  r.resize(count);if(!count){stats[3]++;return false;}
 }}
 for(int t=0;t<=p;t++){vector<U>d;for(auto&r:ratios){U b=0;for(int x:r)b|=1ULL<<rowv[t][x];d.push_back(b);}if(!match(d)){stats[4]++;return false;}}
 return true;
}
bool pairtest(const Record&A,const Record&B){
 // normalize third pivot, implies pointwise differences invertible
 for(int j=3;j<n;j++){bool ok=false;for(int a:A.d[j]){for(int b:B.d[j]) if(dt(mat[minusv[a][b]])){ok=true;break;}if(ok)break;}if(!ok)return false;}
 stats[0]++;
 if(!onepivot(A,B,0,1))return false;
 stats[1]++;
 return true;
}
int main(int ac,char**av){
cin>>p>>n;N=p*p*p*p;W=(N+63)/64;id=p*p*p+1;
 mat.resize(N);for(int i=0;i<N;i++){int b=i;for(int j=3;j>=0;j--){mat[i].a[j]=b%p;b/=p;}}
 s.resize(n);labels.resize(n);c.assign(n,-1);
 for(int j=0;j<n;j++){M a;cin>>labels[j];for(int&v:a.a)cin>>v;s[j]=enc(a);}
 plusv.resize(N,vector<uint16_t>(N));minusv=plusv;timesv=plusv;
 allowed.resize(N,vector<U>(W));
 for(int i=0;i<N;i++)for(int j=0;j<N;j++){plusv[i][j]=enc(add(mat[i],mat[j]));minusv[i][j]=enc(add(mat[i],mat[j],-1));timesv[i][j]=enc(mul(mat[i],mat[j]));if(dt(add(mat[j],mat[i],-1)))allowed[i][j/64]|=1ULL<<(j%64);}
 for(int i=0;i<n;i++)for(int j=0;j<n;j++)if(i!=j){int ij=minusv[s[j]][s[i]];assert(dt(mat[ij]));int iv=enc(inv(mat[ij]));for(int k=0;k<n;k++)rightmat[i][j][k]=timesv[iv][minusv[s[k]][s[i]]];}

 invs.assign(N,-1);for(int a=0;a<N;a++)if(dt(mat[a]))invs[a]=enc(inv(mat[a]));
 rowv.resize(p+1,vector<int>(N));for(int t=0;t<=p;t++)for(int a=0;a<N;a++)rowv[t][a]=mv(t,a);
 ifstream f(av[1]);while(true){Record R;R.a.resize(n);R.d.resize(n);if(!(f>>R.a[0]))break;
 for(int j=0;j<n;j++){
 if(j>0)f>>R.a[j];
 if(R.a[j]>=0)R.d[j].push_back(R.a[j]);else for(int w=0;w<W;w++){U a;f>>hex>>a>>dec;while(a){R.d[j].push_back(w*64+__builtin_ctzll(a));a&=a-1;}}}
 assert(f);records.push_back(move(R));}
 int z=records.size();vector<vector<int>> g(z);
 // include equal prefixes; distinct final families cannot agree at j>=3, and j3 always fixed under this search
 for(int i=0;i<z;i++)for(int j=i+1;j<z;j++)if(pairtest(records[i],records[j])){g[i].push_back(j);g[j].push_back(i);}
 long long edges=0,tri=0;for(int i=0;i<z;i++){edges+=g[i].size();for(int j:g[i])if(j>i)for(int k:g[j])if(k>j&&binary_search(g[i].begin(),g[i].end(),k))tri++;}
 cout<<"records="<<z<<" pair4="<<stats[0]<<" edges="<<edges/2<<" triangles="<<tri<<" empty="<<stats[2]<<" AC="<<stats[3]<<" matching="<<stats[4]<<" singleton="<<stats[5]<<"\n";
 for(int i=0;i<z;i++)for(int j:g[i])if(i<j)cout<<i<<" "<<j<<"\n";
}
