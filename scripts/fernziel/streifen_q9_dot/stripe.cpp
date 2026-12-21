#include <bits/stdc++.h>
using namespace std;
using U=uint64_t;
struct Code{string id;int emb;array<array<int,6>,81> w;};
struct Net{int code,col,val;array<array<int,5>,81> w;array<int,81> label;};
vector<Code>C;
vector<Net> T;
vector<array<int,3>> triples(int n){vector<array<int,3>>r;for(int a=0;a<n;++a)for(int b=a+1;b<n;++b)for(int c=b+1;c<n;++c)r.push_back({a,b,c});return r;}
const auto L=triples(5),D=triples(9);
int id(int a,int b,int c){return 81*a+9*b+c;}
int di[729],order3[729];
vector<array<int,5>> PP;
int O[120][60];
long long eval=0,nodes=0;
array<int,9> sigma;
function<void()> emit;
bool exhaustive=false;
struct CK{vector<pair<array<int,3>,U>> v[9];};
void init(){
 const int P[6][3]={{0,1,2},{0,2,1},{1,0,2},{1,2,0},{2,0,1},{2,1,0}};
 for(int d=0;d<84;++d)for(int o=0;o<6;++o){
  auto t=D[d];int z=id(t[P[o][0]],t[P[o][1]],t[P[o][2]]);
  di[z]=d;order3[z]=o;
 }
 array<int,5> p={0,1,2,3,4};
 do{PP.push_back(p);}while(next_permutation(p.begin(),p.end()));
 for(int j=0;j<120;++j)for(int t=0;t<10;++t)for(int o=0;o<6;++o){
  // target position i reads source position PP[j][i].
  auto Q=L[t];auto V=L[t];
  for(int h=0;h<3;++h)V[h]=PP[j][Q[h]];
  sort(V.begin(),V.end());
  int s=find(L.begin(),L.end(),V)-L.begin();
  int perm[3];
  for(int h=0;h<3;++h)perm[h]=find(V.begin(),V.end(),PP[j][Q[h]])-V.begin();
  int zz[3];for(int h=0;h<3;++h)zz[h]=P[o][perm[h]];
  int o2=order3[id(zz[0],zz[1],zz[2])];
  O[j][6*s+o]=6*t+o2;
 }
}
Net norm(const Code&x,int i,int clazz,int sym){
 Net r;r.code=i;r.col=clazz;r.val=sym;int f[6][9];memset(f,-1,sizeof(f));int c=0;
 for(auto&u:x.w)if(u[clazz]==sym){for(int j=0;j<6;++j)f[j][u[j]]=c;++c;}
 assert(c==9);
 for(int k=0;k<81;++k){
  const auto&u=x.w[k];int h=0;
  for(int j=0;j<6;++j)if(j!=clazz){assert(f[j][u[j]]>=0);r.w[k][h++]=f[j][u[j]];}
  r.label[k]=u[clazz];
  if(r.label[k]!=sym){set<int> z(r.w[k].begin(),r.w[k].end()); // only true for OUTSIDE words in both template and normalized code
   assert(z.size()==5);}
 }
 return r;
}
array<U,84> mask(const Net&N){
 array<U,84> m{};
 for(int i=0;i<81;++i)if(N.label[i]!=N.val){
  const auto&w=N.w[i];
  for(int t=0;t<10;++t){auto[a,b,c]=L[t];int z=id(w[a],w[b],w[c]);m[di[z]]|=U(1)<<(6*t+order3[z]);}
 }
 return m;
}
array<U,729> forbidden(const Net&N){
 const int P[6][3]={{0,1,2},{0,2,1},{1,0,2},{1,2,0},{2,0,1},{2,1,0}};
 auto M=mask(N);array<U,729> F{};
 for(int a=0;a<9;++a)for(int b=0;b<9;++b)if(b!=a)for(int c=0;c<9;++c)if(c!=a&&c!=b){
  int z=id(a,b,c),o=order3[z],p[3];
  for(int j=0;j<3;++j)p[P[o][j]]=j; // inverse: sorted position -> index in (a,b,c)
  U u=M[di[z]];
  while(u){
   int g=__builtin_ctzll(u);u&=u-1;auto e=P[g%6];
   int ord=order3[id(p[e[0]],p[e[1]],p[e[2]])];
   F[z]|=U(1)<<(6*(g/6)+ord);
  }
 }
 return F;
}
array<int,9> schedule(const array<U,84>&r){
 array<int,9> o{};array<int,9> pos;pos.fill(9);
 int k=max_element(r.begin(),r.end(),[](U a,U b){return __builtin_popcountll(a)<__builtin_popcountll(b);})-r.begin();
 for(int i=0;i<3;++i){o[i]=D[k][i];pos[o[i]]=i;}
 for(int j=3;j<9;++j){
  int best=-1,score=-1;
  for(int p=0;p<9;++p)if(pos[p]==9){
   int sc=0;for(int k=0;k<84;++k){auto[a,b,c]=D[k];if((a==p&&pos[b]<j&&pos[c]<j)||(b==p&&pos[a]<j&&pos[c]<j)||(c==p&&pos[a]<j&&pos[b]<j))sc+=__builtin_popcountll(r[k]);}
   if(sc>score){score=sc;best=p;}
  }
  o[j]=best;pos[best]=j;
 }
 return pos;
}
CK make(const array<U,84>&M,const array<int,9>&pos,int pi){
 CK K;
 for(int k=0;k<84;++k)if(M[k]){
  auto a=D[k];for(int&j:a)j=pos[j];
  U r=0,z=M[k];while(z){int i=__builtin_ctzll(z);z&=z-1;r|=U(1)<<O[pi][i];}
  K.v[*max_element(a.begin(),a.end())].push_back({a,r});
 }
 for(auto&v:K.v)sort(v.begin(),v.end(),[](auto&a,auto&b){return __builtin_popcountll(a.second)>__builtin_popcountll(b.second);});
 return K;
}
bool dfs(const CK& K,const array<U,729>&F,int d,int left){
 ++nodes;
 if(!left){if(exhaustive){emit();return false;}return true;}
 for(int z=left;z;z&=z-1){
  sigma[d]=__builtin_ctz(z);
  bool ok=true;
  for(auto&[I,m]:K.v[d])if(m&F[id(sigma[I[0]],sigma[I[1]],sigma[I[2]])]){ok=false;break;}
  if(ok&&dfs(K,F,d+1,left^(1<<sigma[d])))return true;
 }
 return false;
}
void witness(const Net&N,const Net&V,int pi,const array<int,9>&pos){
 // reconstruct the entire 81-row strip and independently verify all
 // 15 pair-projections and all outside-word distances to the full input.
 bool used[15][81]={};int nr=0;
 for(int i=0;i<81;++i){
  array<int,6>w{};
  for(int j=0;j<5;++j)w[j]=sigma[pos[V.w[i][PP[pi][j]]]];
  w[5]=V.label[i];
  int k=0;for(int a=0;a<6;++a)for(int b=a+1;b<6;++b){assert(!used[k][9*w[a]+w[b]]);used[k++][9*w[a]+w[b]]=true;}
  if(w[5]!=V.val){++nr;for(int b=0;b<81;++b){
   int z=(N.label[b]==N.val);for(int j=0;j<5;++j)z+=(N.w[b][j]==w[j]);assert(z<=2);
  }}else{for(int j=1;j<5;++j)assert(w[0]==w[j]);}
 }
 assert(nr==72);
}
void selfcheck(const Net&N){
 auto M=mask(N);
 for(int pi=0;pi<120;++pi){
  Net V=N;
  for(int i=0;i<81;++i)for(int j=0;j<5;++j)V.w[i][j]=N.w[i][PP[pi][j]];
  auto Q=mask(V);
  for(int k=0;k<84;++k){U r=0,z=M[k];while(z){int i=__builtin_ctzll(z);z&=z-1;r|=U(1)<<O[pi][i];}assert(Q[k]==r);}
 }
 auto R=forbidden(N);
 for(int a=0;a<9;++a)for(int b=0;b<9;++b)if(a!=b)for(int c=0;c<9;++c)if(c!=a&&c!=b){
  U P=0;
  for(int t=0;t<10;++t){auto[i,j,k]=L[t];
   for(int l=0;l<81;++l)if(N.label[l]!=N.val){
    array<int,3> Z={a,b,c};array<int,3> perm={0,1,2};int g=0;
    do{
     if(N.w[l][i]==Z[perm[0]]&&N.w[l][j]==Z[perm[1]]&&N.w[l][k]==Z[perm[2]])P|=U(1)<<(6*t+g);
     ++g;
    }while(next_permutation(perm.begin(),perm.end()));
   }
  }
  assert(R[id(a,b,c)]==P);
 }
}
int main(int argc,char**argv){
 if(argc<3)return 1;
 init();Code x;
 while(cin>>x.id>>x.emb){for(auto&w:x.w)for(int&v:w)cin>>v;C.push_back(x);}
 assert(C.size()==96);
 if(string(argv[1])=="--check"){for(int i:{0,1,20,95})selfcheck(norm(C[i],i,atoi(argv[2]),0));cout<<"Masken kontrolliert\n";return 0;}
 for(int i=0;i<96;++i)for(int k=0;k<6;++k)for(int u=0;u<9;++u)T.push_back(norm(C[i],i,k,u));
 auto it=find_if(C.begin(),C.end(),[&](auto&x){return x.id==argv[1];});assert(it!=C.end());
 auto N=norm(*it,it-C.begin(),atoi(argv[2]),argc>=4?atoi(argv[3]):0);auto F=forbidden(N);
 bool enumerate=argc>=6&&string(argv[5])=="--all";
 exhaustive=enumerate;
 set<array<int,81>> out;
 set<array<int,81>> seenfull;
 int skip=0;
 struct H{size_t operator()(const array<U,84>&a)const{U r=0;for(U u:a)r=(r*9223372036854775783ULL)^u;return r;}};
 unordered_set<array<U,84>,H> seen;
 for(auto&V:T){
  if(argc>=5&&C[V.code].id!=argv[4])continue;
  auto M=mask(V);
  if(!enumerate&&!seen.insert(M).second){++skip;continue;}
  auto partition=[&](const array<int,5>&order,const array<int,9>&relabel){
   vector<int> labs[9];
   for(int i=0;i<81;++i){
    int h=0;for(int j=0;j<5;++j)h=h*9+relabel[V.w[i][order[j]]];
    labs[(V.label[i]+9-V.val)%9].push_back(h);
   }
   for(auto&v:labs)sort(v.begin(),v.end());
   sort(labs+1,labs+9);
   array<int,81> key{};int j=0;for(auto&v:labs)for(int z:v)key[j++]=z;return key;
  };
  if(enumerate){
   array<int,9> ib={0,1,2,3,4,5,6,7,8};
   array<int,5> ip={0,1,2,3,4};
   if(!seenfull.insert(partition(ip,ib)).second){++skip;continue;}
  }
  auto pos=schedule(M);
  for(int j=0;j<120;++j){
   auto K=make(M,pos,j);++eval;
   if(enumerate)emit=[&](){
    array<int,9> re{};for(int i=0;i<9;++i)re[i]=sigma[pos[i]];
    auto key=partition(PP[j],re);
    if(out.insert(key).second)witness(N,V,j,pos);
   };
   if(dfs(K,F,0,511)){
    witness(N,V,j,pos);
    cout<<"JA "<<it->id<<" "<<N.col<<" "<<N.val<<" aus "<<C[V.code].id<<" "<<V.col<<" "<<V.val<<" Perm "<<j<<" Suche "<<eval<<" Knoten "<<nodes<<"\n";
    for(int i=0;i<81;++i){
     for(int k=0;k<5;++k)cout<<sigma[pos[V.w[i][PP[j][k]]]]<<" ";
     cout<<((V.label[i]+9-V.val)%9)<<"\n";
    }
    return 0;
   }
  }
 }
 if(enumerate){
  cerr<<"ENUM "<<N.col<<" "<<N.val<<" Partitionen "<<out.size()<<" durch "<<eval<<" Knoten "<<nodes<<"\n";
  array<array<int,9>,5> inv{};
  int y=0;
  for(auto&w:C[N.code].w)if(w[N.col]==N.val){
   int k=0;for(int j=0;j<6;++j)if(j!=N.col)inv[k++][y]=w[j];++y;
  }
  for(const auto&A:out){
   for(int h:A){array<int,5> x{};for(int j=4;j>=0;--j){x[j]=h%9;h/=9;}int r=0;for(int j=0;j<5;++j)r=r*9+inv[j][x[j]];cout<<r<<" ";}
   cout<<"\n";
  }
  return 0;
 }
 cout<<"NEIN "<<it->id<<" "<<N.col<<" "<<N.val<<" geprueft "<<eval<<" normalisierte Templates "<<seen.size()<<" identisch "<<skip<<" Knoten "<<nodes<<"\n";
}
