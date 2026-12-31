#include "geom.hpp"
int main(int argc,char**argv){
 p=7;q=49;sz=q*q;N=3;int type=atoi(argv[1]);bool arbitrary=argc>2;vector<set<int>> sels;
 if(type==0)sels={{1,2,3}};else sels={{1,2,5},{1,2,6}};
 if(arbitrary&&sels.size()>1)sels.resize(1);
 vector<int>G,GL;for(int i=0;i<sz;i++)if(det(dec(i))){GL.push_back(i);M a=dec(i);if(*find_if(a.begin(),a.end(),[](int x){return x!=0;})==1)G.push_back(i);}
 assert(G.size()==336);
 vector<int>F;for(int i=1;i<q;i++)F.push_back(id(fm(i,false)));sort(F.begin(),F.end());
 vector<int> NG;vector<array<int,2401>> perms;
 for(int g:G){array<int,2401>P;M a=dec(g),b=inverse(a);for(int x:GL)P[x]=id(mul(mul(a,dec(x)),b));vector<int>FF;for(int x:F)FF.push_back(P[x]);sort(FF.begin(),FF.end());if(FF==F)NG.push_back(perms.size());perms.push_back(P);}
 set<vector<int>> base;
 for(auto sel:sels){
  set<int>U;for(int k=1;k<7;k++)if(!sel.count(k))U.insert(k);auto S=spread(U);
  vector<int>non={0,q},first={0,q};set<int>norms;
  for(int k=1;k<q;k++)if(arbitrary||sel.count(fnorm(k))){non.push_back(k);if(norms.insert(fnorm(k)).second)first.push_back(k);}
  for(int i:first)for(int y:non)if(y!=i){auto C=chart(S,i,y);map<int,int>l;int j=0;for(int k=0;k<=q;k++)if(k!=i&&k!=y)l[k]=C[j++];
   for(int z:non)if(z!=i&&z!=y){M W=inverse(dec(l[z]));vector<int>R;for(int k=0;k<=q;k++)if(k!=i&&k!=y)R.push_back(id(mul(W,dec(l[k]))));sort(R.begin(),R.end());base.insert(R);}
  }
 }
 vector<int> group;if(arbitrary){group.resize(336);iota(group.begin(),group.end(),0);}else group=NG;
 set<vector<int>>seen;map<int,int>hist;long long all=0;int orbs=0;
 vector<vector<int>> reps;
 for(auto&R:base)if(!seen.count(R)){
  set<vector<int>>orb;for(int g:group){auto&P=perms[g];vector<int>W;for(int x:R)W.push_back(P[x]);sort(W.begin(),W.end());orb.insert(W);}
  // all normalized conjugates, base representatives may be incomplete but intersection marks all others
  for(auto&W:orb)if(base.count(W))seen.insert(W);
  reps.push_back(*orb.begin());int stab=group.size()/orb.size();hist[stab]++;orbs++;all+=336/stab;
 }
 assert(seen.size()==base.size());
 cout<<"type "<<type<<" arbitrary "<<arbitrary<<" base "<<base.size()<<" orbit "<<orbs<<" all "<<all<<" stab";for(auto [k,v]:hist)cout<<" "<<k<<":"<<v;cout<<endl;
 // Save representatives (not full large lists); compute all conjugate class ids lazily in future.
 ofstream out("type"+to_string(type)+(arbitrary?"-qreps.txt":"-abreps.txt"));out<<reps.size()<<" "<<all<<"\n";for(auto&R:reps){for(int x:R)out<<x<<" ";out<<"\n";}
}
