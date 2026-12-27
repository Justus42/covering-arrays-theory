#include "base.h"
using U=uint64_t;
struct E{int a,b,d;};
int main(int argc,char**argv){
 init(atoi(argv[1]));getfields();int ns=2;while(1){int s=1;for(int j=0;j<(p-1)/2;j++)s=s*ns%p;if(s==p-1)break;ns++;}
 int rho=0;while(r(rho*ns)!=p-1)rho++;
 vector<int>Ds;for(int d=1;d<N;d++)if(tr(d)==0&&detv[d]==rho)Ds.push_back(d);
 assert(Ds.size()==p*(p-1));vector<int>Z;for(int z=1;z<N;z++)if(detv[z]&&proj(z)==z)Z.push_back(z);
 int gen=2;for(;gen<p;gen++){set<int>S;int a=1;for(int j=0;j<p-1;j++){S.insert(a);a=r(a*gen);}if(S.size()==p-1)break;}
 vector<int>lg(p);int a=1;for(int i=0;i<p-1;i++){lg[a]=i;a=r(a*gen);}
 int nm=1<<(p-1);assert(nm<=64);
 U all=nm==64?~0ull:(1ull<<nm)-1;
 vector<U>maskbit(p-1);for(int m=0;m<nm;m++)for(int j=0;j<p-1;j++)if(m>>j&1)maskbit[j]|=1ull<<m;
 vector<int>Amasks;
 for(int m=0;m<nm;m++){int rep=m;for(int k=0;k<p-1;k++){int a=((m<<k)|(m>>(p-1-k)))&(nm-1);rep=min({rep,a,a^(nm-1)});}if(m==rep)Amasks.push_back(m);}
 vector<map<int,pair<int,int>>>labels(fields.size());
 // normalizer of the field: ordinary K and K*tau, label by underlying norm.
 for(int l=0;l<(int)fields.size();l++){for(int x:fields[l])if(x)labels[l][x]={0,lg[detv[x]]};for(int x:anti[l])labels[l][x]={1,lg[r(-detv[x])]};assert(labels[l].size()==2*(p*p-1));}
 // K0 norm switches: complement and rotation by multiplication in K0.
 long long tested=0,passed=0,matchpass=0;map<int,long long>hist;int opt=0;
 int target=p*(p-1)-1;
 for(int m:Amasks){
  vector<int>A;for(auto [x,v]:labels[0])if((m>>v.second&1)==v.first)A.push_back(x);
  assert(A.size()==p*p-1);for(int i=0;i<(int)A.size();i++)for(int j=0;j<i;j++)assert(detv[add(A[i],sc(A[j],-1))]);
  for(int l=0;l<(int)fields.size();l++)for(int z:Z){
   vector<U>cover(Ds.size());vector<tuple<int,int,int,U>>edges;
   int zi=inv[z];for(int i=0;i<(int)A.size();i++)for(int d=0;d<(int)Ds.size();d++){int b=mul(A[i],Ds[d]),v=mul(b,zi);auto it=labels[l].find(v);if(it==labels[l].end())continue;auto[t,k]=it->second;U allowed=t?maskbit[k]:(all^maskbit[k]);cover[d]|=allowed;edges.emplace_back(i,b,d,allowed);}
   vector<int>counts(nm);for(U x:cover)while(x){int k=__builtin_ctzll(x);x&=x-1;counts[k]++;}
   for(int bmask=0;bmask<nm;bmask++){tested++;hist[counts[bmask]]++;opt=max(opt,counts[bmask]);if(counts[bmask]<target)continue;passed++;
    vector<vector<int>>ab(A.size()),ad(A.size()),bd(N);for(auto[i,b,d,mask]:edges)if(mask>>bmask&1){ab[i].push_back(b);ad[i].push_back(d);bd[b].push_back(d);}
    int q=matching(ad,Ds.size());if(q<target)continue;q=min(q,matching(ab,N));if(q<target)continue;
    vector<vector<int>>B;for(auto &v:bd)if(!v.empty())B.push_back(v);q=min(q,matching(B,Ds.size()));if(q<target)continue;matchpass++;cout<<"pass "<<m<<" "<<l<<" "<<z<<" "<<bmask<<" D "<<counts[bmask]<<" matching "<<q<<"\n";
   }
  }
  cerr<<"A mask "<<m<<" tested "<<tested<<" D-pass "<<passed<<" matchpass "<<matchpass<<endl;
 }
 cout<<"p "<<p<<" A masks";for(int m:Amasks)cout<<" "<<m;cout<<" fields "<<fields.size()<<" frames "<<Z.size()<<" B masks "<<nm<<" tested "<<tested<<" maxD "<<opt<<" D-pass "<<passed<<" matchpass "<<matchpass<<"\n";
 cout<<"D histogram";for(auto[k,v]:hist)cout<<" "<<k<<":"<<v;cout<<"\n";
}
