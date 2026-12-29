#define main count_main
#include "count.cpp"
#undef main
#include <cstring>
#include <map>
#include <set>
#include <string>
#include <numeric>
#include <functional>
#include <cstdlib>
using U=uint64_t; constexpr U ALL=(1ULL<<49)-1;
int kind[50],slope[50][49],pointval[2401][50],D[50];
int bvec[50][50],slopeinv[50][50][49];
vector<int> B,J;
// Intersection of two physical lines.  Precomputed inverse of x -> difference
// of the two slopes (including mixed Frobenius) for all pairs.
void init2(){init();for(int m=0;m<50;m++){kind[m]=m<49&&(norm[m]==1||norm[m]==2);(kind[m]?B:J).push_back(m);for(int x=0;x<49;x++)if(m<49)slope[m][x]=M[m][kind[m]?F[x]:x];}
 for(int z=0;z<2401;z++){int x=z/49,y=z%49;for(int m=0;m<50;m++)pointval[z][m]=m==49?x:sub(y,slope[m][x]);}
 for(int m=0;m<50;m++)for(int j=0;j<50;j++)if(m!=j&&m<49&&j<49){U u=0;for(int x=0;x<49;x++){int v=sub(slope[m][x],slope[j][x]);assert(!(u>>v&1));u|=1ULL<<v;slopeinv[m][j][v]=x;}}
 for(int m:J){int d=1;for(int j:B)d=M[d][m==49?1:sub(m,j)];D[m]=d;assert(d);}
}
int hit(int m,int c,int j,int d){if(m==49)return c*49+A[slope[j][c]][d];if(j==49)return d*49+A[slope[m][d]][c];int x=slopeinv[m][j][sub(d,c)];return x*49+A[slope[m][x]][c];}
int coord(int m,int z){return m==49?z%49:z/49;}
struct State{U dom[50];int m[48],c[48],n=0;State(){fill(dom,dom+50,ALL);}};
// New intersection points are exactly those with chosen lines. Each forbids
// its offset on every remaining direction. Pair intersections distinct iff
// candidate was not already forbidden. Independent direct check for controls.
bool addline(State &s,int m,int c,const vector<int>&H){if(!(s.dom[m]>>c&1))return false;for(int k=0;k<s.n;k++){int z=hit(m,c,s.m[k],s.c[k]);for(int j:H)if(s.dom[j])s.dom[j]&=~(1ULL<<pointval[z][j]);}
 s.m[s.n]=m;s.c[s.n++]=c;s.dom[m]=0;return true;}
bool rawcheck(const State&s){int n[2401]={};for(int i=0;i<s.n;i++){int m=s.m[i],c=s.c[i];for(int x=0;x<49;x++){int z=m==49?c*49+x:x*49+A[slope[m][x]][c];if(++n[z]>2)return false;}}return true;}
int pc(U x){return __builtin_popcountll(x);}int low(U x){return __builtin_ctzll(x);}
struct Stats{U stage[15]={},ord[35]={},lin[35]={},split[35]={},empty[35]={},ac[35]={};U full=0,cap=0,found=0,raw=0;};
// Compute monic tangency residual for b known Baer lines: degree 16-b.
// Matrix with columns (coefficients of u^0,...,u^(d-1)) per ordinary line.
// Full Baer: d=2. Check all previous equations every step, exact field.
// The parameters on finite inherited lines are x, on vertical lines y.
int tangfac(const State&s,int i,int j,int b,int z){int m=s.m[i],c=s.c[i],k=s.m[j];int u=coord(m,z);int v=D[m];int deriv;
 if(k==49)deriv=m==49?0:1;else if(m==49)deriv=N[1];else deriv=sub(k,m);
 for(int h=0;h<16;h++)v=M[v][deriv];
 for(int h=0;h<b;h++)v=M[v][sub(coord(m,hit(m,c,s.m[h],s.c[h])),u)];
 assert(v);return v;}
int gauss(const State&s,int b,bool checkroots){int k=s.n-b,d=16-b,n=k*d; if(k<=1)return 0;assert(d>0&&n<=544);
 // For an intermediate stage with many missing Baer lines, use a small
 // row vector dynamically sized to the exact residual degree.
 vector<vector<int>> E(n);int rk=0;
 for(int i=0;i<k;i++)for(int j=0;j<i;j++){
  int x=i+b,y=j+b,z=hit(s.m[x],s.c[x],s.m[y],s.c[y]);
  int u=coord(s.m[x],z),v=coord(s.m[y],z),a=tangfac(s,x,y,b,z),bb=tangfac(s,y,x,b,z);
  vector<int>row(n+1); // d parity can vary; t=16 even always, so sum=0
  // use (root-u) products: residual actual parameter factors (u_root-u).
  // Represent residual monic in u with sign (-1)^d. Both sides same sign.
  int px=1,py=1;for(int l=0;l<d;l++){row[i*d+l]=M[a][px];row[j*d+l]=M[bb][py];px=M[px][u];py=M[py][v];}
  row[n]=N[A[M[a][px]][M[bb][py]]];
  for(int l=0;l<n;l++)if(row[l]){if(E[l].empty()){int a0=I[row[l]];for(int q=l;q<=n;q++)row[q]=M[row[q]][a0];E[l]=move(row);++rk;goto done;}
   int f=N[row[l]];for(int q=l;q<=n;q++)row[q]=A[row[q]][M[f][E[l][q]]];}
  if(row[n])return 1;
  done:;
 }
 if(!checkroots||rk<n)return 0;
 vector<int>sol(n);for(int i=n-1;i>=0;i--){int v=E[i][n];for(int j=i+1;j<n;j++)v=sub(v,M[E[i][j]][sol[j]]);sol[i]=v;}
 for(int i=0;i<k;i++){int m=s.m[b+i],c=s.c[b+i];U forbid=0;for(int j=0;j<s.n;j++)if(j!=b+i)forbid|=1ULL<<coord(m,hit(m,c,s.m[j],s.c[j]));int roots=0;for(int v=0;v<49;v++){int e=1;for(int t=d-1;t>=0;t--)e=A[M[e][v]][sol[i*d+t]];if(!e){if(forbid>>v&1)return 2;roots++;}}if(roots!=d)return 2;}
 return 0;
}
// Cheaper pairwise arc consistency after selecting all Baer lines: if a
// candidate i has no compatible line j in an ordinary direction, remove it.
// Check one direction against all others; optional full mutual AC at root.
bool consistency(State&s,int b,Stats &t,bool minonly=false){bool changed=true;int k=s.n-b;while(changed){changed=false;
 vector<int> dirs;for(int i:J)if(s.dom[i])dirs.push_back(i);sort(dirs.begin(),dirs.end(),[&](int i,int j){return pc(s.dom[i])<pc(s.dom[j]);});
 for(int i:dirs){U rem=s.dom[i],good=rem;for(U v=rem;v;v&=v-1){int c=low(v);int z[48];for(int h=0;h<s.n;h++)z[h]=hit(i,c,s.m[h],s.c[h]);for(int j:dirs)if(i!=j){U ds=s.dom[j];for(int h=0;h<s.n;h++)ds&=~(1ULL<<pointval[z[h]][j]);if(!ds){good&=~(1ULL<<c);break;}}}if(good!=rem){t.ac[k]+=pc(rem)-pc(good);changed=true;s.dom[i]=good;if(!good)return false;}if(minonly)break;}
 }return true;}
// Deterministic limits count expanded ordinary nodes; anything beyond limit is
// retained as a live frontier with its EXACT line choices (no assertion of exclusion).
U limitOrd=1000000,limitB=0;bool printrest=false; U capBranches=0;
void dump(const State&s,int b,const string&what){cout<<what<<" b="<<b<<" n="<<s.n;for(int i=0;i<s.n;i++)cout<<" "<<s.m[i]<<":"<<s.c[i];cout<<endl;}
bool ordinary(State s,int b,Stats&t,U &budget){int k=s.n-b;t.ord[k]++;if(!budget){++t.cap;if(printrest)dump(s,b,"CAP");return false;}--budget;
 // Check nonempty remaining directions even though selected ones have mask zero.
 int mark[50]={};for(int i=0;i<s.n;i++)mark[s.m[i]]=1;
 for(int j:J)if(!mark[j]&&!s.dom[j]){++t.empty[k];return false;}
 int code=gauss(s,b,true);if(code){(code==1?t.lin[k]:t.split[k])++;return false;}
 if(k==34){++t.found;assert(rawcheck(s));dump(s,b,"FOUND");return true;}
 if(!consistency(s,b,t)){++t.empty[k];return false;}
 int i=-1;for(int j:J)if(!mark[j]&&(i<0||pc(s.dom[j])<pc(s.dom[i])))i=j;assert(i>=0);
 U dom=s.dom[i];for(;dom;dom&=dom-1){State z=s;bool ok=addline(z,i,low(dom),J);assert(ok);if(ordinary(z,b,t,budget))return true;if(!budget){if(printrest)dump(s,b,"FRONTIER");return false;}}
 return false;
}
vector<vector<int>> planar(vector<int> m){Family f(m);vector<vector<int>> rows;function<void(int)>rec=[&](int j){if(j==f.n){rows.push_back(f.c);return;}for(int x=1;x<7;x++){int c=M[x][f.k[j]];if(f.valid(j,c)){f.c[j]=c;rec(j+1);}}};rec(3);return rows;}
// fixed planar family, one full or near-planar companion.  The near-planar
// companion's distinguished exceptional direction is unique for size>=6.
// enumerate three offsets of that block, then forced affine interpolation;
// if outlier exists, choose its offset outside the plane.
struct Job{ vector<int> a,v,H; int exc=-1,exc2=-1;vector<int> block;vector<int> shape; };
int assigned(int m,int a,int ca,int j,int cj){return A[ca][M[divf(sub(m,a),sub(j,a))][sub(cj,ca)]];}
U outercap=0;bool restrict_near=true;
void perform(const Job&job,Stats&t,const vector<vector<int>>* first=nullptr){auto a=job.a,v=job.v,bl=job.block;int e=job.exc,e2=job.exc2;vector<int> R=J;R.insert(R.end(),v.begin(),v.end());R.insert(R.end(),a.begin(),a.end());
 for(const auto& r:(first?*first:planar(a))){
 State start;for(auto h:job.H)start.dom[h]=0;for(size_t i=0;i<a.size();i++){bool ok=addline(start,a[i],r[i],R);assert(ok);}assert(rawcheck(start));
 t.stage[a.size()]++;
 int m0=bl[0],m1=bl[1],m2=bl[2];auto &f=job.shape;
 for(U v0=start.dom[m0];v0;v0&=v0-1){int c0=low(v0);State s0=start;assert(addline(s0,m0,c0,R));++t.stage[s0.n];
 for(U v1=s0.dom[m1];v1;v1&=v1-1){int c1=low(v1);State s1=s0;assert(addline(s1,m1,c1,R));++t.stage[s1.n];
 for(U v2=s1.dom[m2];v2;v2&=v2-1){int c2=low(v2),g=divf(sub(c2,assigned(m2,m0,c0,m1,c1)),f[2]);if(!g)continue;State s2=s1;assert(addline(s2,m2,c2,R));++t.stage[s2.n];bool fail=false;
 for(size_t h=3;h<bl.size();h++){int m=bl[h],c=A[assigned(m,m0,c0,m1,c1)][M[g][f[h]]];if(!addline(s2,m,c,R)){fail=true;break;}++t.stage[s2.n];}
 if(fail)continue;
 auto final=[&](State ss){++t.full; // counts all full no-triple pairs BEFORE empty-domain check
 if(outercap&&t.full>outercap){++capBranches;return;}
 for(int j:J)if(!ss.dom[j]){++t.empty[0];return;}
 U budget=limitOrd;ordinary(ss,14,t,budget);
 };
 if(e<0){assert(s2.n==14);final(s2);continue;}
 // The chart k_e=(e-m0), transported by g. Exclude its F7-line in residual.
 int base=assigned(e,m0,c0,m1,c1),scale=M[g][sub(e,m0)];for(U ve=s2.dom[e];ve;ve&=ve-1){int ce=low(ve);if(divf(sub(ce,base),scale)<7)continue;State ss=s2;assert(addline(ss,e,ce,R));++t.stage[ss.n];if(e2<0){assert(ss.n==14);final(ss);}else{int base2=assigned(e2,m0,c0,m1,c1),scale2=M[g][sub(e2,m0)];for(U d2=ss.dom[e2];d2;d2&=d2-1){int c2=low(d2);if(divf(sub(c2,base2),scale2)<7)continue;State zz=ss;assert(addline(zz,e2,c2,R));++t.stage[zz.n];assert(zz.n==14);final(zz);}}}
 }}}
 }
}
// Exhaust an arbitrary second family, with domain+AC prune after each
// Baer insertion. A deterministic node limit, if positive, stops this job
// with a full frontier count rather than falsely excluding it.
U limitPair=0;
void arbitrary(vector<int>a,vector<int>v,vector<int>H,Stats&t,int acstart){vector<int> R=J;R.insert(R.end(),v.begin(),v.end());R.insert(R.end(),a.begin(),a.end());U nodes=0;bool stop=false;
 for(const auto&r:planar(a)){
 State s;for(int h:H)s.dom[h]=0;for(size_t i=0;i<a.size();i++)assert(addline(s,a[i],r[i],R));
 function<void(State)> dfs=[&](State ss){if(stop)return;++nodes;++t.stage[ss.n];if(limitPair&&nodes>limitPair){stop=true;++t.cap;dump(ss,ss.n,"BAER_CAP");return;}
  int b=ss.n;
  for(int j:J)if(!ss.dom[j]){++t.empty[b];return;}
  // fixed chosen prefix so counts of every level refer to an unambiguous mask
  if(b>=acstart&&!consistency(ss,b,t,b<14)){++t.empty[b];return;}
  if(b==14){++t.full;U budget=limitOrd;ordinary(ss,14,t,budget);return;}
  int m=v[b-a.size()];for(U d=ss.dom[m];d;d&=d-1){State z=ss;assert(addline(z,m,low(d),R));dfs(z);if(stop)return;}
 };dfs(s);if(stop)break;
 }
}
// Interleaved staged search. Keep Baer lines first in the actual storage,
// an inherited line is allowed early when its offset domain is smaller.
struct MixStats {U nodes[15][35]={},dead[15][35]={},linear[15][35]={},root[15][35]={},cap=0,found=0;};
bool mixadd(State &s,int m,int c,int &b,const vector<int>&R){if(!addline(s,m,c,R))return false;if(kind[m]){for(int j=s.n-1;j>b;j--){swap(s.m[j],s.m[j-1]);swap(s.c[j],s.c[j-1]);}++b;}return true;}
void mixrun(vector<int>a,vector<int>v,vector<int>H,MixStats&t,U maxnodes,int mode){vector<int> R=J;R.insert(R.end(),v.begin(),v.end());R.insert(R.end(),a.begin(),a.end());U nodes=0;bool stop=false;
 for(const auto&r:planar(a)){
 State s;for(int h:H)s.dom[h]=0;for(size_t i=0;i<a.size();i++)assert(addline(s,a[i],r[i],R));
 function<void(State,int)> df=[&](State ss,int b){if(stop)return;int k=ss.n-b; ++nodes;++t.nodes[b][k];if(maxnodes&&nodes>maxnodes){stop=true;++t.cap;dump(ss,b,"MIX_CAP");return;}
 int mark[50]={};for(int i=0;i<ss.n;i++)mark[ss.m[i]]=1;vector<int>left;for(int i:R)if(!mark[i]){if(!ss.dom[i]){++t.dead[b][k];return;}left.push_back(i);}
 if(k>17-b){int code=gauss(ss,b,true);if(code){(code==1?t.linear[b][k]:t.root[b][k])++;return;}}
 if(left.empty()){assert(ss.n==48&&rawcheck(ss));++t.found;stop=true;dump(ss,b,"MIX_FOUND");return;}
 sort(left.begin(),left.end(),[&](int i,int j){int x=pc(ss.dom[i]),y=pc(ss.dom[j]);return x!=y?x<y:(kind[i]!=kind[j]?kind[i]>kind[j]:i<j);});
 int m=left[0]; // select smallest live domain; cheap exact support test against all others
 U dm=ss.dom[m];for(;dm;dm&=dm-1){int c=low(dm);int z[48];for(int h=0;h<ss.n;h++)z[h]=hit(m,c,ss.m[h],ss.c[h]);bool ok=true;for(int j:left)if(j!=m){U ds=ss.dom[j];for(int h=0;h<ss.n;h++)ds&=~(1ULL<<pointval[z[h]][j]);if(!ds){ok=false;break;}}
 if(!ok){++t.dead[b][k];continue;}State z0=ss;int d=b;assert(mixadd(z0,m,c,d,R));df(z0,d);if(stop)return;}
 };df(s,a.size());if(stop)break;
 }
}
void mixprint(MixStats&t){cout<<" CAP "<<t.cap<<" FOUND "<<t.found;for(int b=0;b<=14;b++)for(int k=0;k<=34;k++)if(t.nodes[b][k])cout<<" "<<b<<","<<k<<":"<<t.nodes[b][k]<<","<<t.dead[b][k]<<","<<t.linear[b][k]<<","<<t.root[b][k];cout<<endl;}
vector<pair<vector<int>,int>> hidden(){set<pair<int,int>> H;for(int i:B)for(int j:B)if(i<j)H.insert({i,j});vector<pair<vector<int>,int>> out;while(!H.empty()){auto h=*H.begin();set<pair<int,int>> orb;for(int a=1;a<49;a++)for(int exp:{1,7,47,41})if(norm[a]==(exp<10?1:2)){auto pw=[&](int x){int v=1;for(int i=0;i<exp;i++)v=M[v][x];return M[a][v];};int m=pw(h.first),j=pw(h.second);orb.insert(minmax(m,j));}for(auto z:orb)assert(H.erase(z)==1);out.push_back({{h.first,h.second},int(orb.size())});}return out;}
void printstats(const Stats&t){cout<<" FULL "<<t.full<<" CAP "<<t.cap<<" FOUND "<<t.found<<" Bstages";for(int i=0;i<15;i++)cout<<" "<<t.stage[i];cout<<" Ostages";for(int i=0;i<35;i++)if(t.ord[i]||t.lin[i]||t.split[i]||t.empty[i]||t.ac[i])cout<<" "<<i<<":"<<t.ord[i]<<","<<t.lin[i]<<","<<t.split[i]<<","<<t.empty[i]<<","<<t.ac[i];cout<<endl;}
int search_main(int argc,char**argv){init2();int which=argc>1?atoi(argv[1]):-1,mode=argc>2?atoi(argv[2]):0; if(argc>3)limitOrd=strtoull(argv[3],nullptr,10);if(argc>4)outercap=strtoull(argv[4],nullptr,10); printrest=argc>5;
 auto hs=hidden();int ind=0;for(auto [H,mult]:hs){int id=ind++;if(which>=0&&which!=id)continue;for(int c:{1,2}){vector<int>a,v;for(int m:B)if(find(H.begin(),H.end(),m)==H.end())(norm[m]==c?a:v).push_back(m);
 if(a.size()==8)continue; if(mode==0&&(v.size()==8||c==2))continue; // both planar only
 if(mode==1&&v.size()==8){} // include near-planar nonplanar only
 vector<int> exs;if(mode==0)exs={-1};else exs=v;
 if(mode==5||mode==7){if(a.size()!=(mode==5?7:6)||v.size()!=(mode==5?7:8)||c==2)continue;
 for(int e0:a){vector<int>aa;for(int m:a)if(m!=e0)aa.push_back(m);vector<vector<int>> first;for(auto f:planar(aa)){Family ca(aa);ca.c=f; // independent first outlier check via triple determinants
  for(int x=0;x<49;x++)if(divf(x,sub(e0,aa[0]))>=7){bool ok=true;for(size_t i=0;i<aa.size();i++)for(size_t j=0;j<i;j++)if(M[sub(e0,aa[i])][sub(f[i],f[j])]==M[sub(x,f[i])][sub(aa[i],aa[j])])ok=false;if(ok){auto g=f;g.push_back(x);first.push_back(g);}}}
 aa.push_back(e0);
 for(int e:v){vector<int>bl;for(int m:v)if(m!=e)bl.push_back(m);for(auto f:planar(bl)){Stats t{};perform(Job{aa,v,H,e,-1,bl,f},t,&first);cout<<" BOTHNEAR "<<id<<" H="<<H[0]<<","<<H[1]<<" orbit="<<mult<<" exfirst="<<e0<<" first="<<first.size()<<" exc="<<e<<" shape=";for(int z:f)cout<<z<<",";printstats(t);}}}continue;}
 if(mode==4||mode==6){if(v.size()!=(mode==4?8:7))continue;for(int e:v)for(int e2:v)if(e<e2){vector<int>bl;for(int m:v)if(m!=e&&m!=e2)bl.push_back(m);for(auto f:planar(bl)){Stats t{};perform(Job{a,v,H,e,e2,bl,f},t);cout<<"TWO "<<id<<" H="<<H[0]<<","<<H[1]<<" orbit="<<mult<<" planar="<<c<<" exc="<<e<<","<<e2<<" shape=";for(int z:f)cout<<z<<",";printstats(t);}}continue;}
 if(mode==3){MixStats t{};mixrun(a,v,H,t,outercap,0);cout<<"MIX "<<id<<" H="<<H[0]<<","<<H[1]<<" orbit="<<mult<<" planar="<<c;mixprint(t);continue;}
 if(mode==2){Stats t{};limitPair=outercap;arbitrary(a,v,H,t,12);cout<<"ARBITRARY "<<id<<" H="<<H[0]<<","<<H[1]<<" orbit="<<mult<<" planar="<<c;printstats(t);continue;}
 Stats total{};for(int e:exs){vector<int>bl;for(int m:v)if(m!=e)bl.push_back(m);for(auto f:planar(bl)){Stats t{};perform(Job{a,v,H,e,-1,bl,f},t);cout<<"JOB "<<id<<" H="<<H[0]<<","<<H[1]<<" orbit="<<mult<<" planar="<<c<<" exc="<<e<<" shape=";for(int z:f)cout<<z<<","; printstats(t);}}
 }}cout<<"OUTERCAP "<<capBranches<<endl;return 0;}

#ifndef NO_SEARCH_MAIN
int main(int argc,char**argv){return search_main(argc,argv);}
#endif
