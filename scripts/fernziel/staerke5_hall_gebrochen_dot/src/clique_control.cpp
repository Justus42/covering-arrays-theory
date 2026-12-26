#define main inherited_double_main
#include "doubleDD-clique.cpp"
#undef main
int rank6(array<array<int,6>,6>A){int k=0;for(int j=0;j<6;j++){int z=k;while(z<6&&!A[z][j])z++;if(z==6)continue;swap(A[z],A[k]);int f=1;while(r(f*A[k][j])!=1)f++;for(int c=j;c<6;c++)A[k][c]=r(f*A[k][c]);for(int i=k+1;i<6;i++){f=A[i][j];for(int c=j;c<6;c++)A[i][c]=r(A[i][c]-f*A[k][c]);}k++;}return k;}
bool directDD(const Edge&a,const Edge&b,const Edge&c){
 array<array<int,6>,6>N{};Edge E[]={a,b,c};
 for(int j=0;j<3;j++){int M[]={E[j].d,I,sc(E[j].C,-1)};for(int u=0;u<3;u++){auto v=mat[M[u]];N[2*u][2*j]=v.a;N[2*u][2*j+1]=v.b;N[2*u+1][2*j]=v.c;N[2*u+1][2*j+1]=v.d;}}
 return rank6(N)==6;
}
int main(int argc,char**argv){
 init(atoi(argv[1]));int ns=2;while(1){int s=1;for(int j=0;j<(p-1)/2;j++)s=s*ns%p;if(s==p-1)break;ns++;}
 int rho=0;while(r(rho*ns)!=p-1)rho++;
 vector<Edge>all;vector<int>A,B;int a0=0,b0=0,da=0,db=0;
 auto nsq=[&](int v){return v!=0&&[&](){for(int i=1;i<p;i++)if(i*i%p==v)return false;return true;}();};
 for(int a=0;a<p&&!all.size();a++)for(int d=1;d<p&&!all.size();d++)if(nsq(r(a*a-4*d))){
  for(int b=0;b<p&&!all.size();b++)if(nsq(r(b*b-4*r(rho*d)))){
   vector<int>AA,BB;for(int x=1;x<N;x++){if(tr(x)==a&&detv[x]==d)AA.push_back(x);if(tr(x)==b&&detv[x]==r(rho*d))BB.push_back(x);}
   vector<Edge>T;for(int i=0;i<(int)AA.size();i++)for(int j=0;j<(int)BB.size();j++){int D=mul(inv[AA[i]],BB[j]);if(!tr(D))T.push_back({i,j,D,BB[j]});}
   if(T.size()>=24){A=AA;B=BB;all=T;a0=a;da=d;b0=b;db=r(rho*d);}
  }
 }
 assert(!all.empty());mt19937 rng(392+p);int pos=0,neg=0;long long triple=0;
 for(int k=0;k<100;k++){
  shuffle(all.begin(),all.end(),rng);Search S;S.E.assign(all.begin(),all.begin()+12);S.prep(A.size(),B.size());
  for(int i=0;i<12;i++)for(int j=i+1;j<12;j++)if(S.comp[i].test(j))for(int l=j+1;l<12;l++)if(S.comp[i].test(l)&&S.comp[j].test(l)){
   assert(S.compatible(i,j,l)==directDD(S.E[i],S.E[j],S.E[l]));triple++;
  }
  int need=3+k%4;bool brute=false;
  for(int mask=0;mask<(1<<12)&&!brute;mask++)if(__builtin_popcount((unsigned)mask)==need){bool ok=true;vector<int>v;for(int i=0;i<12;i++)if(mask>>i&1)v.push_back(i);for(int i:v)for(int j:v)if(i<j&&!S.comp[i].test(j))ok=0;
   if(!ok)continue;for(int i:v)for(int j:v)for(int h:v)if(i<j&&j<h&&!directDD(S.E[i],S.E[j],S.E[h]))ok=0;brute|=ok;}
  bool solver=false;for(int i=0;i<12&&!solver;i++){U V=S.comp[i];for(auto j=V._Find_first();j<V.size();j=V._Find_next(j))S.adj[j]=S.tri(i,j);S.chosen={i};solver=S.rec(V,need-1);assert(!S.cap);}
  assert(brute==solver);pos+=solver;neg+=!solver;
 }
 assert(pos&&neg);
 cout<<"p "<<p<<" clique controls "<<pos<<" positive "<<neg<<" negative; independent block-rank comparisons "<<triple<<"\n";
}
