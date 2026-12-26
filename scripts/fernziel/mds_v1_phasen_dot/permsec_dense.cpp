#include <bits/stdc++.h>
using namespace std;
const int p=11;
int dim, powp[10], inv[p]; 
int norm(array<int,9> a){int k=dim-1;while(k>=0&&!a[k])--k;if(k<0)return 0;int x=inv[a[k]],out=0;for(int j=0;j<dim;j++)out+=a[j]*x%p*powp[j];return out;}
array<int,9> dec(int x){array<int,9>a{};for(int j=0;j<dim;j++){a[j]=x%p;x/=p;}return a;}
int add(int a,int b,int t){auto x=dec(a),y=dec(b);for(int j=0;j<dim;j++)x[j]=(x[j]+t*y[j])%p;return norm(x);}
bool perm(int a){auto x=dec(a);int mask=0;for(int t=0;t<p;t++){int y=0;for(int j=dim-1;j>=0;j--)y=(y*t+x[j])%p;y=y*t%p;if(mask>>y&1)return false;mask|=1<<y;}return true;}
int main(int argc,char**argv){dim=atoi(argv[1]);powp[0]=1;for(int j=1;j<=dim;j++)powp[j]=powp[j-1]*p;for(int i=1;i<p;i++)for(int j=1;j<p;j++)if(i*j%p==1)inv[i]=j;
vector<int>P;for(int j=0;j<dim;j++)for(int a=powp[j];a<2*powp[j];a++)if(perm(a))P.push_back(a);
cout<<"P "<<P.size()<<"\n";
vector<char> idx(powp[dim]); for(int a:P)idx[a]=1;
int n=P.size(); vector<vector<int>> sec(n*n);
vector<int> cnt(powp[dim]);
for(int i=0;i<n;i++)for(int j=i+1;j<n;j++){auto &v=sec[i*n+j];for(int t=1;t<p;t++){int a=add(P[i],P[j],t);if(!idx[a]){v.push_back(a);cnt[a]++;}}}
vector<pair<int,int>> pairs;int cl=0, iter=0;
for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)pairs.emplace_back(i,j);
while(1){vector<pair<int,int>>next;for(auto [i,j]:pairs){auto &v=sec[i*n+j];if(all_of(v.begin(),v.end(),[&](int a){return cnt[a]>=2;}))next.emplace_back(i,j);}cout<<"iter "<<iter++<<" "<<pairs.size()<<" "<<next.size()<<"\n";if(next.size()==pairs.size())break;for(auto [i,j]:pairs)for(int a:sec[i*n+j])cnt[a]--;for(auto [i,j]:next)for(int a:sec[i*n+j])cnt[a]++;pairs.swap(next);}
for(auto [i,j]:pairs)if(i==0)cl++;
cout<<"edges from x "<<cl<<"\n";
vector<vector<bool>>adj(n,vector<bool>(n));
for(auto [i,j]:pairs)adj[i][j]=adj[j][i]=true;
auto rank=[&](vector<int> v){vector<array<int,9>>b(dim);int r=0;for(int a:v){auto x=dec(a);for(int k=dim-1;k>=0;k--)if(x[k]){if(!b[k][k]){int t=inv[x[k]];for(int j=0;j<=k;j++)b[k][j]=x[j]*t%p;r++;break;}int t=x[k];for(int j=0;j<=k;j++)x[j]=(x[j]+p-t*b[k][j]%p)%p;}}return r;};
int cnt4=0,cntspan=0;vector<int> sample;
for(int a=1;a<n;a++)if(adj[0][a])for(int b=a+1;b<n;b++)if(adj[0][b]&&adj[a][b])for(int c=b+1;c<n;c++)if(adj[0][c]&&adj[a][c]&&adj[b][c]){cnt4++;if(rank({P[0],P[a],P[b],P[c]})==4){cntspan++;sample={P[0],P[a],P[b],P[c]};}}
cout<<"anchored cliques4 "<<cnt4<<" rank4 "<<cntspan<<" sample ";for(int a:sample)cout<<a<<" ";cout<<"\n";

}
