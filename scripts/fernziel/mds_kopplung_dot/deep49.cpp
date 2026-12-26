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
int capdepth=49, force=-1, recordcap=0; bool stopped=false;ofstream rec;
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
 if(depth==capdepth&&rec){ for(int j=0;j<n;j++){rec<<c[j]<<' ';if(c[j]<0)for(U a:d[j])rec<<hex<<a<<dec<<' ';}rec<<'\n';if(recordcap&&hist[depth]>=recordcap){stopped=true;return;}}
 if(depth==n){sols++;return;}if(depth==capdepth)return;
 int j=-1,b=N+1;for(int k=0;k<n;k++)if(c[k]<0){int v=pop(d[k]);if(v<b){b=v;j=k;}}
 if(depth==3&&force>=0)j=3;for(int w=0;w<W;w++){U a=d[j][w];while(a){int v=w*64+__builtin_ctzll(a);a&=a-1;if(depth==3&&force>=0&&v!=force)continue;tries[depth]++;Dom dd=d;if(place(dd,j,v,depth)){c[j]=v;dfs(dd,depth+1);c[j]=-1;}else dead[depth]++;if(stopped)return;}}
}
int main(int ac,char**av){
 if(ac>1&&strcmp(av[1],"-"))rec.open(av[1]);
 if(ac>2)capdepth=atoi(av[2]);if(ac>3)limit=atoll(av[3]);if(ac>4)force=atoi(av[4]);if(ac>5)recordcap=atoi(av[5]);
 cin>>p>>n;N=p*p*p*p;W=(N+63)/64;id=p*p*p+1;
 mat.resize(N);for(int i=0;i<N;i++){int b=i;for(int j=3;j>=0;j--){mat[i].a[j]=b%p;b/=p;}}
 s.resize(n);labels.resize(n);c.assign(n,-1);
 for(int j=0;j<n;j++){M a;cin>>labels[j];for(int&v:a.a)cin>>v;s[j]=enc(a);}
 plusv.resize(N,vector<uint16_t>(N));minusv=plusv;timesv=plusv;
 allowed.resize(N,vector<U>(W));
 for(int i=0;i<N;i++)for(int j=0;j<N;j++){plusv[i][j]=enc(add(mat[i],mat[j]));minusv[i][j]=enc(add(mat[i],mat[j],-1));timesv[i][j]=enc(mul(mat[i],mat[j]));if(dt(add(mat[j],mat[i],-1)))allowed[i][j/64]|=1ULL<<(j%64);}
 for(int i=0;i<n;i++)for(int j=0;j<n;j++)if(i!=j){int ij=minusv[s[j]][s[i]];assert(dt(mat[ij]));int iv=enc(inv(mat[ij]));for(int k=0;k<n;k++)rightmat[i][j][k]=timesv[iv][minusv[s[k]][s[i]]];}
 Dom d(n,vector<U>(W,~0ULL));if(N%64)for(auto&v:d)v.back()=(1ULL<<(N%64))-1;
 for(int j=0;j<3;j++){int v=(j==2?id:0);assert(place(d,j,v,j));c[j]=v;}
 dfs(d,3);
 for(int i=3;i<=n;i++)if(hist[i]){cout<<i<<" "<<hist[i]<<" "<<tries[i]<<" "<<dead[i]<<" empty";for(int j=0;j<n;j++)if(first[i][j])cout<<" "<<labels[j]<<":"<<first[i][j];cout<<"\n";}
 cout<<"sols="<<sols<<" nodes="<<nodes<<" maxdepth="<<maxdepth<<" status="<<(stopped?"limit":capdepth<n?"capdepth":"done")<<"\n";
}
