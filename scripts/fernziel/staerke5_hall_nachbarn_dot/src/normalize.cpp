#include "base.h"
int main(int argc,char**argv){
 init(atoi(argv[1]));int ns=2;while(1){int s=1;for(int j=0;j<(p-1)/2;j++)s=s*ns%p;if(s==p-1)break;ns++;}
 int rho=0;while(r(rho*ns)!=p-1)rho++;int d0=0;for(int d=1;d<N;d++)if(tr(d)==0&&detv[d]==rho){d0=d;break;}assert(d0);
 vector<int>G;for(int g=1;g<N;g++)if(detv[g]&&proj(g)==g){int d=mul(mul(inv[g],d0),g);if(d==d0||d==sc(d0,-1))G.push_back(g);}
 assert(G.size()==2*(p+1));
 map<vector<int>,int>known;int id,k,a,b,orb,idx=0;map<int,set<int>>byMask;vector<vector<int>>V;vector<vector<int>>orig;
 ofstream cert("normalize-cert.txt");
 while(cin>>id>>k>>a>>b>>orb){vector<int>S(p*p-1);for(int&x:S)cin>>x;set<int>ids;
 for(int a0:S){vector<int>T;for(int x:S)T.push_back(mul(inv[a0],x));vector<int>best;int bg=-1;for(int g:G){vector<int>Q;for(int x:T)Q.push_back(mul(mul(inv[g],x),g));sort(Q.begin(),Q.end());if(bg<0||Q<best){best=Q;bg=g;}}
  assert(binary_search(best.begin(),best.end(),I));auto it=known.find(best);int r;if(it==known.end()){r=idx++;known[best]=r;V.push_back(best);orig.push_back({id,k,a0,bg});}else r=it->second;ids.insert(r);byMask[k].insert(r);cert<<id<<" "<<a0<<" "<<bg<<" "<<r<<"\n";
 }
 cerr<<"mark "<<id<<" mask "<<k<<" norms "<<ids.size()<<endl;
 }
 for(int i=0;i<idx;i++){cout<<i;for(int x:orig[i])cout<<" "<<x;for(int x:V[i])cout<<" "<<x;cout<<"\n";}
 cerr<<"normalized "<<idx<<" by mask";for(auto[k,v]:byMask)cerr<<" "<<k<<":"<<v.size();cerr<<endl;
}
