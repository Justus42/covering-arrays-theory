#include "geom.hpp"
int main(int argc,char**argv){
 p=7;q=49;sz=q*q;N=3;vector<int>G;for(int i=0;i<sz;i++)if(det(dec(i))){M a=dec(i);int first=*find_if(a.begin(),a.end(),[](int x){return x!=0;});if(first==1)G.push_back(i);}
 assert(G.size()==336);
 vector<array<int,2401>> perms;
 vector<int>GL;for(int i=0;i<sz;i++)if(det(dec(i)))GL.push_back(i);
 for(int g:G){array<int,2401>P;M a=dec(g),b=inverse(a);for(int x:GL)P[x]=id(mul(mul(a,dec(x)),b));perms.push_back(P);}
 string fn=argc>1?argv[1]:"abfull.txt";ifstream in(fn);int na,nb;in>>na>>nb;int n=fn=="paley-charts.txt"?46:48;vector<vector<int>> A(na,vector<int>(n)),B(nb,vector<int>(n));for(auto&v:A)for(int &x:v)in>>x;for(auto&v:B)for(int &x:v)in>>x;
 map<vector<int>,int>idx;for(int i=0;i<nb;i++)idx[B[i]]=i;assert((int)idx.size()==nb);
 auto act=[&](const vector<int>&R,const auto&P){vector<int>S;for(int x:R)S.push_back(P[x]);sort(S.begin(),S.end());return S;};
 vector<int>orb(nb,-1);vector<vector<int>> stab(na);
 for(int i=0;i<na;i++){
  for(int j=0;j<336;j++){auto S=act(A[i],perms[j]);assert(idx.count(S));int k=idx[S];assert(orb[k]==-1||orb[k]==i);orb[k]=i;if(S==A[i])stab[i].push_back(j);}
 }
 assert(find(orb.begin(),orb.end(),-1)==orb.end());
 long long total=0,all=0,ss=0;map<int,int>hist;ofstream out(fn=="paley-charts.txt"?"paley-pairs.txt":"full-pairs.txt");
 for(int i=0;i<na;i++){
  vector<char>seen(nb);vector<int>keep;hist[stab[i].size()]++;ss+=stab[i].size();
  for(int j=0;j<nb;j++)if(!seen[j]){
   for(int g:stab[i]){auto S=act(B[j],perms[g]);assert(idx.count(S));seen[idx[S]]=1;}
   all++;
   if(orb[j]>=i)keep.push_back(j);
  }
  total+=keep.size();out<<keep.size();for(int j:keep)out<<" "<<j;out<<"\n";
 }
 cout<<"pair orbits "<<fn<<" "<<na<<" "<<nb<<" stab";for(auto [k,v]:hist)cout<<" "<<k<<":"<<v;cout<<" directed "<<all<<" unordered "<<total<<endl;
}
