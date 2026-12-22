#include <bits/stdc++.h>
using namespace std;
int main(){
 const int p=11;array<int,p> a{};iota(a.begin(),a.end(),0);
 vector<array<int,p>> vs;vector<bool> lin;
 do {int m=0;bool ok=1;for(int i=0;i<p;i++){int j=(a[i]-i+p)%p;if(m>>j&1){ok=0;break;}m|=1<<j;}if(!ok)continue;vs.push_back(a);ok=1;for(int i=0;i<p;i++)if(a[i]!=a[1]*i%p)ok=0;lin.push_back(ok);}while(next_permutation(a.begin()+1,a.end()));
 int n=vs.size();vector<vector<int>> adj(n);vector<vector<bool>> E(n,vector<bool>(n));long long edges=0;
 for(int i=0;i<n;i++)for(int j=i+1;j<n;j++){int mask=0;bool ok=1;for(int k=0;k<p;k++){int d=(vs[i][k]-vs[j][k]+p)%p;if(mask>>d&1){ok=0;break;}mask|=1<<d;}if(ok){++edges;adj[i].push_back(j);adj[j].push_back(i);E[i][j]=E[j][i]=1;}}
 vector<long long> cnt(10),non(10);vector<int> v;
 function<void(vector<int>const&,bool)> rec=[&](auto const&C,bool nonlin){if(!v.empty()){cnt[v.size()]++;non[v.size()]+=nonlin;}for(int k=0;k<(int)C.size();k++){int x=C[k];vector<int>D;for(int j=k+1;j<(int)C.size();j++)if(E[x][C[j]])D.push_back(C[j]);v.push_back(x);rec(D,nonlin||!lin[x]);v.pop_back();}};
 vector<int>C(n);iota(C.begin(),C.end(),0);rec(C,0);
 cout<<"vertices "<<n<<" edges "<<edges<<" linear "<<count(lin.begin(),lin.end(),true)<<" isolated "<<count_if(adj.begin(),adj.end(),[](auto const&v){return v.empty();})<<"\n";
 for(int i=1;i<=9;i++)cout<<"K="<<i+3<<" clique="<<i<<" total="<<cnt[i]<<" nonlinear="<<non[i]<<"\n";
}
