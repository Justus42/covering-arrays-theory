#include "base.h"
int main(int argc,char**argv){
 init(atoi(argv[1]));getfields();int ns=2;while(1){int s=1;for(int j=0;j<(p-1)/2;j++)s=s*ns%p;if(s==p-1)break;ns++;}
 int rho=0;while(r(rho*ns)!=p-1)rho++;
 vector<int>Ds;for(int d=1;d<N;d++)if(tr(d)==0&&detv[d]==rho)Ds.push_back(d);
 vector<int>Z;for(int z=1;z<N;z++)if(detv[z]&&proj(z)==z)Z.push_back(z);
 vector<int>A;for(int x:fields[0])if(x&&proj(x)==x)A.push_back(x);for(int x:anti[0])if(proj(x)==x)A.push_back(x);
 int mx=0;map<int,int>hist;for(int l=0;l<(int)fields.size();l++){vector<char>is(N);for(int x:fields[l])if(x)is[x]=1;for(int x:anti[l])is[x]=1;
 for(int z:Z){int n=0;for(int d:Ds){bool ok=0;for(int a:A)if(is[mul(mul(a,d),inv[z])]){ok=1;break;}n+=ok;}hist[n]++;mx=max(mx,n);}}
 cout<<"p "<<p<<" normalizer union max D "<<mx<<" histogram";for(auto[k,v]:hist)cout<<" "<<k<<":"<<v;cout<<endl;
}
