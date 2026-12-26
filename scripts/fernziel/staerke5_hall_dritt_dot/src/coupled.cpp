#include <bits/stdc++.h>
using namespace std;
// Unified one-/two-Baer-anchor family, exact bitset DD. Matrices row actions.
using U=uint64_t;
struct Mat{int a,b,c,d;};int p,N,W;vector<Mat>M;vector<uint16_t>mulT,subT,invT;vector<int>sg,sgiv;vector<vector<U>>allowed;
int enc(int a,int b,int c,int d){auto r=[](int x){x%=p;return x<0?x+p:x;};return ((r(a)*p+r(b))*p+r(c))*p+r(d);}
int det(int x){auto [a,b,c,d]=M[x];int z=(a*d-b*c)%p;return z<0?z+p:z;}
int mul(int x,int y){return mulT[x*N+y];}int sub(int x,int y){return subT[x*N+y];}int add(int x,int y){auto [a,b,c,d]=M[x];auto [e,f,g,h]=M[y];return enc(a+e,b+f,c+g,d+h);}
int I;
void init(int prime){p=prime;N=p*p*p*p;W=(N+63)/64;for(int a=0;a<p;a++)for(int b=0;b<p;b++)for(int c=0;c<p;c++)for(int d=0;d<p;d++)M.push_back({a,b,c,d});I=enc(1,0,0,1);
 mulT.resize(N*N);subT.resize(N*N);invT.resize(N);
 for(int x=0;x<N;x++){auto[a,b,c,d]=M[x];if(det(x)){int t=1;while(t*det(x)%p!=1)t++;invT[x]=enc(t*d,-t*b,-t*c,t*a);}
 for(int y=0;y<N;y++){auto[e,f,g,h]=M[y];mulT[x*N+y]=enc(a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h);subT[x*N+y]=enc(a-e,b-f,c-g,d-h);}}
 allowed.assign(N,vector<U>(W));for(int x=0;x<N;x++)for(int y=0;y<N;y++)if(det(sub(y,x)))allowed[x][y/64]|=1ull<<(y%64);
}
int n,mode,maxdepth,caprecords;long long cap,visits=0,sols=0,attempt=0,empties=0;bool stop=false,diverse=false,branchStop=false;mt19937 rng;int seed=0;vector<int> a;vector<vector<vector<int>>> factor;vector<long long>hist;
struct Prefix{vector<vector<U>> dom;vector<int>assigned;};vector<Prefix> rec;
vector<pair<int,int>> slopes;
void apply(vector<U>&D,int shift){for(int w=0;w<W;w++)D[w]&=allowed[shift][w];}
int size(const vector<U>&D){int z=0;for(U x:D)z+=__builtin_popcountll(x);return z;}
vector<int> vals(const vector<U>&D){vector<int>v;for(int w=0;w<W;w++){U x=D[w];while(x){int k=__builtin_ctzll(x);x&=x-1;v.push_back(w*64+k);}}return v;}
bool place(int i,int C,vector<vector<U>>&D){assert(a[i]<0);a[i]=C;
 for(int j=0;j<n;j++)if(a[j]<0){
  if(mode==2)apply(D[j],C); // beta1
  apply(D[j],mul(mul(C,sgiv[i]),sg[j])); // beta0
  for(int k=0;k<n;k++)if(k!=i&&a[k]>=0){
   int P=add(C,mul(sub(a[k],C),factor[i][k][j]));apply(D[j],P);
  }
  if(!size(D[j]))return false;
 }
 return true;}
void dfs(int d,vector<vector<U>> &D){if(stop||branchStop)return;if(cap&&visits>=cap){stop=true;return;}visits++;hist[d]++;
 
 if(maxdepth&&d==maxdepth){auto T=D;for(int i=0;i<n;i++)if(a[i]>=0){fill(T[i].begin(),T[i].end(),0);T[i][a[i]/64]|=1ull<<(a[i]%64);}rec.push_back({move(T),a});if(caprecords&&rec.size()>=size_t(caprecords))stop=true;if(diverse)branchStop=true;return;}
 if(d==n){sols++;cout<<"solution";for(int x:a)cout<<" "<<x;cout<<"\n";stop=true;return;}
 int best=-1,b=N+1;for(int i=0;i<n;i++)if(a[i]<0){int k=size(D[i]);if(k<b){b=k;best=i;}}assert(best>=0&&b);
 auto choices=vals(D[best]);if(seed)shuffle(choices.begin(),choices.end(),rng);
 for(int C:choices){auto D1=D;attempt++;if(place(best,C,D1))dfs(d+1,D1);else empties++;a[best]=-1;if(d==1)branchStop=false;if(stop||branchStop)return;}
}
int main(int argc,char**argv){
 int prime;cin>>prime>>mode>>n;assert(mode==1||mode==2);cap=argc>1?atoll(argv[1]):0;maxdepth=argc>2?atoi(argv[2]):0;caprecords=argc>3?atoi(argv[3]):0;diverse=argc>4&&atoi(argv[4]);seed=argc>5?atoi(argv[5]):0;rng.seed(seed);init(prime);
 int ns=2;while(1){int s=1;for(int j=0;j<(p-1)/2;j++)s=s*ns%p;if(s==p-1)break;ns++;}
 for(int j=0;j<n;j++){int a,b;cin>>a>>b;slopes.push_back({a,b});assert(b);int ib=1;while(ib*(b*ns)%p!=1)ib++;int D=enc(a*ib,(a*a*ib-b),-ib,-a*ib);assert((M[D].a+M[D].d)%p==0);sg.push_back(sub(0,D));sgiv.push_back(invT[sg.back()]);}
 factor.resize(n,vector<vector<int>>(n,vector<int>(n)));for(int i=0;i<n;i++)for(int k=0;k<n;k++)if(i!=k){assert(det(sub(sg[k],sg[i])));for(int j=0;j<n;j++)factor[i][k][j]=mul(invT[sub(sg[k],sg[i])],sub(sg[j],sg[i]));}
 vector<vector<U>>D(n,vector<U>(W,~0ull));for(auto&v:D){if(N%64)v.back()&=(1ull<<(N%64))-1;if(mode==2)apply(v,0);}a.assign(n,-1);hist.assign(n+1,0);
 bool ok=place(0,mode==2?I:0,D);int d=1;if(mode==1){assert(n>=2);ok=ok&&place(1,sub(0,sg[1]),D);d=2;} // C=Psi D=-Psi sigma at second.
 if(ok)dfs(d,D);
 cout<<"p "<<p<<" mode "<<mode<<" k "<<n<<" visits "<<visits<<" attempts "<<attempt<<" empty "<<empties<<" solutions "<<sols<<" records "<<rec.size()<<" status "<<(stop?(sols?"witness":maxdepth&&caprecords&&rec.size()>=size_t(caprecords)?"record-cap":"cap"):"done")<<"\n";
 cout<<"depth";for(int i=0;i<=n;i++)if(hist[i])cout<<" "<<i<<":"<<hist[i];cout<<"\n";
 if(maxdepth){
  map<int,long long> h;for(auto&r:rec)for(auto&D:r.dom)h[size(D)]++;cout<<"domain-sizes";for(auto[k,v]:h)cout<<" "<<k<<":"<<v;cout<<"\n";
  // pairwise support of the third quotient at beta0,beta1.
  vector<vector<vector<int>>> dv;vector<vector<int>>offset;
  bool bitfit=true;for(auto&r:rec){vector<vector<int>>V;vector<int>o{0};for(auto&D:r.dom){V.push_back(vals(D));if(V.back().size()>64)bitfit=false;o.push_back(o.back()+V.back().size());}dv.push_back(move(V));offset.push_back(move(o));}
  vector<vector<U>> pairbits;vector<int>eid(rec.size()*rec.size(),-1);
  long long pairs=0,point=0,single=0,ac=0,edges=0,Hfail=0,Hskip=0;int sample=0;vector<pair<int,int>> E;
  for(int i=0;i<(int)rec.size();i++)for(int k=i+1;k<(int)rec.size();k++){
   pairs++;vector<vector<int>>V;bool ok=1;
   for(int j=0;j<n;j++){vector<int>D0;auto &X=dv[i][j],&Y=dv[k][j];vector<char>seen(N);
    for(int x:X)for(int y:Y){int z=mul(x,invT[y]);if((j==0||det(sub(z,I)))&&!seen[z]){seen[z]=1;D0.push_back(z);}}
    if(D0.empty()){ok=false;break;}V.push_back(move(D0));
   }
   if(!ok){point++;continue;}bool bad=false;for(int j=0;j<n&&!bad;j++)if(V[j].size()==1)for(int l=0;l<j;l++)if(V[l].size()==1&&!det(sub(V[j][0],V[l][0]))){bad=true;break;}
   if(bad){single++;continue;}
   bool ch=true;while(ch&&ok){ch=false;for(int j=0;j<n&&ok;j++)for(int l=0;l<n&&ok;l++)if(j!=l){auto&S=V[j];size_t old=S.size();S.erase(remove_if(S.begin(),S.end(),[&](int x){for(int y:V[l])if(det(sub(x,y)))return false;return true;}),S.end());if(S.empty())ok=false;if(S.size()!=old)ch=true;}}
   if(!ok){ac++;continue;}edges++;eid[i*rec.size()+k]=E.size();E.push_back({i,k});
   if(bitfit){vector<U>B;B.reserve(offset[i].back());for(int j=0;j<n;j++){vector<char>ok(N);for(int x:V[j])ok[x]=1;for(int x:dv[i][j]){U v=0;for(int l=0;l<(int)dv[k][j].size();l++)if(ok[mul(x,invT[dv[k][j][l]])])v|=1ull<<l;B.push_back(v);}}pairbits.push_back(move(B));}

  }
  long long triangles=0,tripleg=0;map<pair<int,int>,bool>graph;for(auto e:E)graph[e]=true;
  // G on common already assigned triples, using 6x6 rank; a relaxation only.
  auto goodH=[&](int i,int j,int k){
   if(!bitfit){Hskip++;return true;}
   auto&A=pairbits[eid[i*rec.size()+j]];auto&B=pairbits[eid[i*rec.size()+k]];auto&C=pairbits[eid[j*rec.size()+k]];
   for(int l=0;l<n;l++){bool ok=false;for(int x=0;x<(int)dv[i][l].size()&&!ok;x++){U y=A[offset[i][l]+x],z=B[offset[i][l]+x];while(y){int b=__builtin_ctzll(y);y&=y-1;if(z&C[offset[j][l]+b]){ok=true;break;}}}if(!ok)return false;}return true;
  };
  auto goodG=[&](int a0,int b0,int c0){
   int ids[3]={a0,b0,c0};vector<int>J;for(int j=0;j<n;j++)if(rec[a0].assigned[j]>=0&&rec[b0].assigned[j]>=0&&rec[c0].assigned[j]>=0)J.push_back(j);
   for(int j=0;j<(int)J.size();j++)for(int l=j+1;l<(int)J.size();l++)for(int t=l+1;t<(int)J.size();t++){
    int Q[6][6]={},ind[3]={J[j],J[l],J[t]};for(int r=0;r<3;r++)for(int s=0;s<3;s++){auto[a,b,c,d]=M[rec[ids[r]].assigned[ind[s]]];Q[2*r][2*s]=a;Q[2*r][2*s+1]=b;Q[2*r+1][2*s]=c;Q[2*r+1][2*s+1]=d;}
    for(int u=0;u<6;u++){int v=u;while(v<6&&!Q[v][u])v++;if(v==6)return false;for(int w=0;w<6;w++)swap(Q[u][w],Q[v][w]);int iv=1;while(iv*Q[u][u]%p!=1)iv++;for(int w=u;w<6;w++)Q[u][w]=Q[u][w]*iv%p;for(v=u+1;v<6;v++){int f=Q[v][u];for(int w=u;w<6;w++)Q[v][w]=(Q[v][w]-f*Q[u][w]%p+p)%p;}}
   }return true;
  };

  long long fulltests=0,fullpass=0;bool fullsample=false;
  auto fullMDS=[&](int a0,int b0,int c0){
   vector<array<array<int,10>,2>> cols(5+n);
   // variables x,y,t_a,t_b,t_c
   for(int i=0;i<5;i++){cols[i][0][2*i]=1;cols[i][1][2*i+1]=1;}
   int ids[3]={a0,b0,c0};
   for(int j=0;j<n;j++){auto[a,b,c,d]=M[sg[j]];
    cols[5+j][0][0]=(p-a)%p;cols[5+j][0][1]=(p-c)%p;cols[5+j][1][0]=(p-b)%p;cols[5+j][1][1]=(p-d)%p;
    cols[5+j][0][2]=1;cols[5+j][1][3]=1;
    for(int r=0;r<3;r++){auto[e,f,g,h]=M[rec[ids[r]].assigned[j]];cols[5+j][0][4+2*r]=(p-e)%p;cols[5+j][0][5+2*r]=(p-g)%p;cols[5+j][1][4+2*r]=(p-f)%p;cols[5+j][1][5+2*r]=(p-h)%p;}}
   for(int a=0;a<5+n;a++)for(int b=a+1;b<5+n;b++)for(int c=b+1;c<5+n;c++)for(int d=c+1;d<5+n;d++)for(int e=d+1;e<5+n;e++){
    int Q[10][10],ids0[5]={a,b,c,d,e};for(int i=0;i<5;i++)for(int j=0;j<2;j++)for(int k=0;k<10;k++)Q[2*i+j][k]=cols[ids0[i]][j][k];
    for(int u=0;u<10;u++){int v=u;while(v<10&&!Q[v][u])v++;if(v==10)return false;for(int w=u;w<10;w++)swap(Q[u][w],Q[v][w]);int iv=1;while(iv*Q[u][u]%p!=1)iv++;for(int w=u;w<10;w++)Q[u][w]=Q[u][w]*iv%p;for(v=u+1;v<10;v++){int f=Q[v][u];for(int w=u;w<10;w++)Q[v][w]=(Q[v][w]-f*Q[u][w]%p+p)%p;}}
   }return true;
  };
  vector<vector<int>> adj(rec.size());for(auto [i,j]:E)adj[i].push_back(j);for(auto&v:adj)sort(v.begin(),v.end());
  for(auto [i,j]:E){auto a=upper_bound(adj[i].begin(),adj[i].end(),j),b=adj[j].begin();while(a!=adj[i].end()&&b!=adj[j].end()){if(*a<*b)a++;else if(*b<*a)b++;else{int k=*a;triangles++;if(!goodH(i,j,k))Hfail++;else if(!goodG(i,j,k))tripleg++;else {if(maxdepth==n){fulltests++;if(fullMDS(i,j,k)){fullpass++;if(!fullsample){fullsample=true;cout<<"full triple "<<i<<" "<<j<<" "<<k<<"\n";for(int z:{i,j,k}){cout<<"fullfamily";for(int x:rec[z].assigned)cout<<" "<<x;cout<<"\n";}}}}if(!sample){sample=1;cout<<"triple indices "<<i<<" "<<j<<" "<<k<<"\n";for(int z:{i,j,k}){cout<<"family";for(int x:rec[z].assigned)cout<<" "<<x;cout<<"\n";}}}a++;b++;}}}

  cout<<"coupling pairs "<<pairs<<" point "<<point<<" singleton "<<single<<" ac "<<ac<<" edges "<<edges<<" triangles "<<triangles<<" H-fail "<<Hfail<<" H-skip "<<Hskip<<" G-fail "<<tripleg<<" full-tests "<<fulltests<<" full-pass "<<fullpass<<"\n";
 }
}
