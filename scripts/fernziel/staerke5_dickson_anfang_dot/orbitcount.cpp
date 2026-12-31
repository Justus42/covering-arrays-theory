#include "geom.hpp"
int proj(M a){int t=*find_if(a.begin(),a.end(),[](int x){return x!=0;});return id(scale(a,inv(t)));}
int main(int argc,char**argv){
 p=7;q=49;sz=q*q;N=3;vector<int>G,GL;map<int,int>idx;
 for(int x=0;x<sz;x++)if(det(dec(x))){GL.push_back(x);if(proj(dec(x))==x){idx[x]=G.size();G.push_back(x);}}
 int n=G.size();assert(n==336);vector<int>invG(n);vector<vector<int>> prodG(n,vector<int>(n));vector<array<int,2401>> perms;
 for(int i=0;i<n;i++){M a=dec(G[i]),b=inverse(a);invG[i]=idx[proj(b)];array<int,2401>P;for(int x:GL)P[x]=id(mul(mul(a,dec(x)),b));perms.push_back(P);for(int j=0;j<n;j++)prodG[i][j]=idx[proj(mul(a,dec(G[j])))];}
 vector<int>cls(n,-1),clsize;for(int i=0;i<n;i++)if(cls[i]<0){set<int>orb;for(int g=0;g<n;g++)orb.insert(prodG[prodG[g][i]][invG[g]]);for(int x:orb){assert(cls[x]<0);cls[x]=clsize.size();}clsize.push_back(orb.size());}
 for(int type=0;type<2;type++){
  ifstream f("type"+to_string(type)+"-abreps.txt");int m,all;f>>m>>all;vector<vector<int>>H(m);
  vector<long long>fix(clsize.size());long long total=0;
  for(int j=0;j<m;j++){vector<int>R(48);for(int&x:R)f>>x;for(int g=0;g<n;g++){vector<int>S;for(int x:R)S.push_back(perms[g][x]);sort(S.begin(),S.end());if(S==R)H[j].push_back(g);}
   int h=H[j].size();assert(n%h==0);total+=n/h;
   vector<int>z(clsize.size());for(int g:H[j])z[cls[g]]++;
   for(int c=0;c<(int)clsize.size();c++){int t=n/clsize[c]*z[c];assert(t%h==0);fix[c]+=t/h;}
  }
  assert(total==all);long long directed=0,symmetric=0;
  for(auto &h:H){long long s=0;for(int g:h)s+=fix[cls[g]];assert(s%h.size()==0);directed+=s/h.size();
   vector<char>seen(n);for(int g=0;g<n;g++)if(!seen[g]){set<int>orb;for(int l:h)for(int r:h)orb.insert(prodG[prodG[l][g]][r]);for(int x:orb)seen[x]=1;if(orb.count(invG[g]))symmetric++;}
  }
  assert((directed+symmetric)%2==0);
  cout<<"type "<<type<<" pair orbits directed "<<directed<<" unordered "<<(directed+symmetric)/2<<" symmetric "<<symmetric<<"\n";
 }
}
