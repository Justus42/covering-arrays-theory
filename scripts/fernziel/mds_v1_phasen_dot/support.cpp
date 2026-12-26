#include <bits/stdc++.h>
using namespace std;
constexpr int p=11;
int pw[11],inv[p],coeff[p][p];
int norm4(int x){int pow=1,u=x,a=0;while(u){a=u%p;u/=p;pow*=p;}if(!a)return 0;int t=inv[a],r=0;for(int j=0;j<4;j++){r+=(x%p)*t%p*pw[j];x/=p;}return r;}
int sum4(int x,int y,int t){int r=0;for(int j=0;j<4;j++){r+=((x%p+t*(y%p))%p)*pw[j];x/=p;y/=p;}return norm4(r);}
int rank4(vector<int> v){int b[4]={},r=0;for(int x:v){for(int j=3;j>=0;j--){int t=x/pw[j]%p;if(!t)continue;if(!b[j]){b[j]=norm4(x);r++;break;}int y=b[j],z=0;for(int k=0;k<4;k++){z+=((x%p+p-t*(y%p)%p)%p)*pw[k];x/=p;y/=p;}x=z;}}return r;}
struct Result{int rank; int cl;};
Result test(vector<int> P){
 int n=P.size(); vector<char> in(pw[4]);for(int x:P)in[x]=1;vector<int> cnt(pw[4]);vector<pair<int,int>> pairs;vector<array<int,10>> sec; // zero means allowed point
 for(int i=0;i<n;i++)for(int j=i+1;j<n;j++){pairs.emplace_back(i,j);array<int,10> a{};for(int t=1;t<p;t++){int x=sum4(P[i],P[j],t);if(!in[x]){a[t-1]=x;cnt[x]++;}}sec.push_back(a);}
 vector<int> live(pairs.size());iota(live.begin(),live.end(),0);
 while(1){vector<int> next,drop;for(int e:live){bool ok=true;for(int x:sec[e])if(x&&cnt[x]<2){ok=false;break;}(ok?next:drop).push_back(e);}if(drop.empty())break;for(int e:drop)for(int x:sec[e])if(x)cnt[x]--;live.swap(next);}
 vector<vector<char>>adj(n,vector<char>(n));for(int e:live){auto [i,j]=pairs[e];adj[i][j]=adj[j][i]=1;}
 int cl=0;for(int i=1;i<n;i++)if(adj[0][i])for(int j=i+1;j<n;j++)if(adj[0][j]&&adj[i][j])for(int k=j+1;k<n;k++)if(adj[0][k]&&adj[i][k]&&adj[j][k]&&rank4({P[0],P[i],P[j],P[k]})==4)cl++;
 return {rank4(P),cl};
}

int main(){
 pw[0]=1;for(int j=1;j<=4;j++)pw[j]=p*pw[j-1];for(int a=1;a<p;a++)for(int b=1;b<p;b++)if(a*b%p==1)inv[a]=b;
 vector<int>P;int x;while(cin>>x)P.push_back(x);int n=P.size();assert(n<=25);
 vector<int> idx(pw[4],-1);for(int i=0;i<n;i++)idx[P[i]]=i;
 vector<vector<array<int,10>>> points(n,vector<array<int,10>>(n));
 for(int i=0;i<n;i++)for(int j=0;j<n;j++)if(i!=j)for(int t=1;t<p;t++)points[i][j][t-1]=sum4(P[i],P[j],t);
 vector<int>cnt(pw[4]);unsigned mask=1;int bad=0;map<int,long long> hist;hist[1]=1;long long total=0;vector<unsigned>good;
 auto present=[&](int a){return idx[a]>=0 && ((mask>>idx[a])&1);};
 auto un=[&](int a){if(!present(a)&&cnt[a]==1)bad--;};
 auto re=[&](int a){if(!present(a)&&cnt[a]==1)bad++;};
 for(unsigned k=1;k<(1u<<(n-1));k++){
 int i=1+__builtin_ctz(k);int s=(mask>>i&1)?-1:1;
 un(P[i]);mask^=1u<<i;re(P[i]);
 unsigned z=mask&~(1u<<i);while(z){int j=__builtin_ctz(z);z&=z-1;for(int a:points[i][j]){un(a);cnt[a]+=s;re(a);}}
 if(!bad){vector<int>v;for(int j=0;j<n;j++)if(mask>>j&1)v.push_back(P[j]);int r=rank4(v);hist[r]++;if(r==4){total++;good.push_back(mask);}}
 }
 cout<<"support subsets "<<(1u<<(n-1))<<" ranks ";for(auto [k,v]:hist)cout<<k<<":"<<v<<" ";cout<<"\n";
 cout<<"rank4 "<<total<<"\n";map<int,int> sz;for(unsigned x:good)sz[__builtin_popcount(x)]++;for(auto [k,v]:sz)cout<<k<<":"<<v<<" ";cout<<"\n";for(unsigned x:good)cout<<x<<" ";cout<<"\n";
}
