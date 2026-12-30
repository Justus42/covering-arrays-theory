#define NO_SEARCH_MAIN
#include "search.cpp"
#include <random>
#include <chrono>
// Affine expressions [constant, t, a, b], t anchor-A intersection value;
// a,b are the two anchor linear coefficients.
using Aff=array<int,4>;
Aff affadd(Aff x,Aff y){for(int i=0;i<4;i++)x[i]=A[x[i]][y[i]];return x;}
Aff times(Aff x,int m){for(int &v:x)v=M[v][m];return x;}
Aff affsub(Aff x,Aff y){return affadd(x,times(y,N[1]));}
Aff constant(int x){return Aff{x,0,0,0};}
struct Param{int t,a,b;};
int eval(Aff x,Param p){return A[A[x[0]][M[x[1]][p.t]]][A[M[x[2]][p.a]][M[x[3]][p.b]]];}
int id(Param p){return (p.t*49+p.a)*49+p.b;}
Param decode(int x){return {x/2401,x/49%49,x%49};}
constexpr int NP=49*49*49;
struct Poly{Aff c,l;};
Aff peval(Poly p,int u){return affadd(affadd(p.c,times(p.l,u)),constant(M[u][u]));}
struct CL{int m,c;Poly p;U forbid=0;};
// Compute weights independently of the temporary order of ordinary lines.
int weight(const State &s,int m,int c,int j,int d,int z){int v=D[m];int deriv=m==49?N[1]:j==49?1:sub(j,m);
 for(int l=0;l<16;l++)v=M[v][deriv];int u=coord(m,z);
 for(int h=0;h<14;h++)v=M[v][sub(coord(m,hit(m,c,s.m[h],s.c[h])),u)];assert(v);return v;}
// Returns possible affine parameters, as normalized equations, one per pair.
Aff normeq(Aff e){for(int j=1;j<4;j++)if(e[j])return times(e,I[e[j]]);return constant(e[0]?1:0);}
int encode(Aff e){return ((e[0]*49+e[1])*49+e[2])*49+e[3];}
bool allowedpair(const State&s,const CL&i,const CL&j,int z){for(int h=0;h<s.n;h++)if(pointval[z][s.m[h]]==s.c[h])return false;return true;}
U forb(const State&s,int m,int c){U f=0;for(int h=0;h<s.n;h++)if(s.m[h]!=m)f|=1ULL<<coord(m,hit(m,c,s.m[h],s.c[h]));return f;}
// For each possible (constant,linear coefficient), store the exact affine roots if distinct and split.
U root[49][49];
void initroots(){for(int c=0;c<49;c++)for(int l=0;l<49;l++){U v=0;for(int u=0;u<49;u++)if(!A[A[M[u][u]][M[l][u]]][c])v|=1ULL<<u;root[c][l]=pc(v)==2?v:0;}}
struct Edge{int i,j;vector<Aff> equations;};
struct PairTable{int i,j;vector<vector<Aff>> eq;vector<vector<int>> p,q;};
struct LPStats{U anchors=0,anchorGeom=0,allparam=0,linearparam=0,anchorSplit=0,splitparam=0,acparam=0,dfs=0,found=0;U linearempty=0,splitEmpty=0,acEmpty=0;};
void lpprint(const LPStats&t){cout<<" anchor_pairs="<<t.anchors<<" anchor_geom="<<t.anchorGeom<<" param0="<<t.allparam<<" linear="<<t.linearparam<<" anchor_split="<<t.anchorSplit<<" split="<<t.splitparam<<" pac="<<t.acparam<<" dfs="<<t.dfs<<" found="<<t.found<<" empty_linear="<<t.linearempty<<" empty_split="<<t.splitEmpty<<" empty_pac="<<t.acEmpty;}
// For chosen parameter, lists with actual split quadratics and compatibility.
// Local offsets can change across blocks at the pure-list step. Here we insist
// on a single candidate per direction via AC and (if necessary) DFS.
int point_on(int m,int c,int u);
struct Candidate{CL cl;U holes=0;};
struct AnchorTest{
 State s;vector<int> dirs;CL ca,cb;vector<vector<CL>> C;vector<PairTable> pairs;vector<Edge> edges; int ua,ub,ratio; bool pure;
 AnchorTest(const State&ss,vector<int> dd,bool pp):s(ss),dirs(dd),pure(pp){assert(s.n==16);int ma=s.m[14],mb=s.m[15],a=s.c[14],b=s.c[15],z=hit(ma,a,mb,b);ua=coord(ma,z);ub=coord(mb,z);
  ratio=divf(N[weight(s,ma,a,mb,b,z)],weight(s,mb,b,ma,a,z));
  ca={ma,a,{Aff{N[M[ua][ua]],1,N[ua],0},Aff{0,0,1,0}},forb(s,ma,a)};
  cb={mb,b,{Aff{N[M[ub][ub]],ratio,0,N[ub]},Aff{0,0,0,1}},forb(s,mb,b)};
  for(int m:dirs){vector<CL> cands;for(U dm=s.dom[m];dm;dm&=dm-1){int c=low(dm);Aff vals[2];int x[2];for(int h=0;h<2;h++){CL anc=h?cb:ca;int zz=hit(m,c,anc.m,anc.c);x[h]=coord(m,zz);int u=coord(anc.m,zz);int rat=divf(N[weight(s,anc.m,anc.c,m,c,zz)],weight(s,m,c,anc.m,anc.c,zz));vals[h]=affsub(times(peval(anc.p,u),rat),constant(M[x[h]][x[h]]));}
   assert(x[0]!=x[1]);Aff l=times(affsub(vals[1],vals[0]),I[sub(x[1],x[0])]);Aff k=affsub(vals[0],times(l,x[0]));cands.push_back({m,c,{k,l},forb(s,m,c)});}
   C.push_back(move(cands));}
  for(int i=0;i<(int)dirs.size();i++)for(int j=i+1;j<(int)dirs.size();j++){
   PairTable tab;tab.i=i;tab.j=j;tab.eq.resize(C[i].size());tab.p.resize(C[i].size());tab.q.resize(C[i].size());vector<Aff> es;
   for(int a=0;a<(int)C[i].size();a++)for(int b=0;b<(int)C[j].size();b++){
    auto x=C[i][a],y=C[j][b];int z=hit(x.m,x.c,y.m,y.c),u=coord(x.m,z),v=coord(y.m,z);
    bool ok=allowedpair(s,x,y,z);Aff e=constant(1);
    if(ok)e=normeq(affadd(times(peval(x.p,u),weight(s,x.m,x.c,y.m,y.c,z)),times(peval(y.p,v),weight(s,y.m,y.c,x.m,x.c,z))));
    tab.eq[a].push_back(e);tab.p[a].push_back(u);tab.q[a].push_back(v);if(ok&&e!=constant(1))es.push_back(e);
   }
   sort(es.begin(),es.end());es.erase(unique(es.begin(),es.end()),es.end());if(find(es.begin(),es.end(),constant(0))!=es.end())es={constant(0)};
   edges.push_back({i,j,es});pairs.push_back(move(tab));
  }
  sort(edges.begin(),edges.end(),[](const Edge&a,const Edge&b){return a.equations.size()<b.equations.size()||(a.equations.size()==b.equations.size()&&tie(a.i,a.j)<tie(b.i,b.j));});
 }
 bool linepass(Param p,const Edge&e){for(auto x:e.equations)if(!eval(x,p))return true;return false;}
 U getroots(const CL&x,Param p){U b=root[eval(x.p.c,p)][eval(x.p.l,p)];return b&x.forbid?0:b;}
 // canonical affine space defined by at most 3 reduced equations.
 struct Flat{array<Aff,3> R{}; int dim=3;};
 int add_eq(Flat &f,Aff e){for(int k=1;k<4;k++)if(e[k]&&f.R[k-1][k])e=affsub(e,times(f.R[k-1],e[k]));int k=1;while(k<4&&!e[k])k++;if(k==4)return e[0]?-1:0;e=times(e,I[e[k]]);for(int j=1;j<4;j++)if(f.R[j-1][j]&&f.R[j-1][k])f.R[j-1]=affsub(f.R[j-1],times(e,f.R[j-1][k]));f.R[k-1]=e;--f.dim;return 1;}
 U flatnodes=0;
 void collect(Flat f,vector<char>&mask){vector<int> free;int z[4]={1,0,0,0};for(int k=1;k<4;k++)if(!f.R[k-1][k])free.push_back(k);function<void(int)>rec=[&](int h){if(h<(int)free.size()){for(int j=0;j<49;j++){z[free[h]]=j;rec(h+1);}return;}for(int k=1;k<4;k++)if(f.R[k-1][k]){Aff e=f.R[k-1];int v=e[0];for(int j:free)v=A[v][M[e[j]][z[j]]];z[k]=N[v];}mask[id({z[1],z[2],z[3]})]=1;};rec(0);}
 vector<int> tree_params(){vector<char> mask;function<void(Flat)>rec=[&](Flat f){++flatnodes;vector<Flat> best;bool selected=false;for(auto&e:edges){vector<Flat> ff;bool whole=false;for(auto a:e.equations){Flat g=f;int c=add_eq(g,a);if(c==0){whole=true;break;}if(c>0)ff.push_back(g);}if(whole)continue;if(ff.empty())return;sort(ff.begin(),ff.end(),[](auto&a,auto&b){return a.R<b.R;});ff.erase(unique(ff.begin(),ff.end(),[](auto&a,auto&b){return a.R==b.R;}),ff.end());if(!selected||ff.size()<best.size()){best=move(ff);selected=true;}if(best.size()==1)break;}if(!selected){if(mask.empty())mask.resize(NP);collect(f,mask);return;}for(auto g:best)rec(g);};rec(Flat());vector<int> v;if(mask.empty())return v;for(int i=0;i<NP;i++)if(mask[i])v.push_back(i);return v;}
 vector<int> scan_params(){vector<int> alive; if(edges.empty()) {for(int i=0;i<NP;i++)alive.push_back(i);return alive;}
  // Generate union for smallest block directly, not 49^3 evaluations per plane.
  vector<char> mask(NP);for(auto e:edges[0].equations){if(e==constant(0)){fill(mask.begin(),mask.end(),1);break;}int k=1;while(k<4&&!e[k])k++;if(k==4)continue;int j=k%3+1,l=j%3+1;for(int x=0;x<49;x++)for(int y=0;y<49;y++){int z[4]={1,0,0,0};z[j]=x;z[l]=y;z[k]=M[N[A[e[0]][A[M[e[j]][x]][M[e[l]][y]]]]][I[e[k]]];mask[id({z[1],z[2],z[3]})]=1;}}
  for(int i=0;i<NP;i++)if(mask[i])alive.push_back(i);
  for(size_t h=1;h<edges.size()&&!alive.empty();h++){auto &e=edges[h];if(e.equations.size()==1&&e.equations[0]==constant(0))continue;alive.erase(remove_if(alive.begin(),alive.end(),[&](int i){return !linepass(decode(i),e);}),alive.end());}
  return alive;
 }
 // Enumerate only true anchor hole pairs; same relaxation as pure list filter
 // intersected with anchor split/nonincidence.
 vector<int> anchor_params(){vector<int> v;vector<vector<int>> aa(49),bb(49);for(int t=1;t<49;t++)for(int a=0;a<49;a++){Param p{t,a,0};if(getroots(ca,p))aa[t].push_back(a);p={t,0,a};if(getroots(cb,p))bb[t].push_back(a);}for(int t=1;t<49;t++)for(int a:aa[t])for(int b:bb[t])v.push_back(id({t,a,b}));return v;}
 bool param_ac(Param p,vector<U> &mask,vector<vector<U>>&H){mask.assign(C.size(),0);H.clear();for(int i=0;i<(int)C.size();i++){vector<U> h;for(int j=0;j<(int)C[i].size();j++){U r=getroots(C[i][j],p);h.push_back(r);if(r)mask[i]|=1ULL<<j;}H.push_back(move(h));if(!mask[i])return false;}return true;}
 bool pair_ok(const PairTable&t,int a,int b,Param p,const vector<vector<U>>&H){return !eval(t.eq[a][b],p)&&!(H[t.i][a]>>t.p[a][b]&1)&&!(H[t.j][b]>>t.q[a][b]&1);}
 bool ac(Param p,vector<U>&mask,const vector<vector<U>>&H){bool again=true;while(again){again=false;for(auto&t:pairs){U a=mask[t.i],b=mask[t.j],x=0,y=0;for(U q=a;q;q&=q-1){int i=low(q);for(U w=b;w;w&=w-1){int j=low(w);if(pair_ok(t,i,j,p,H)){x|=1ULL<<i;y|=1ULL<<j;}}}if(!x||!y)return false;if(x!=a||y!=b){mask[t.i]=x;mask[t.j]=y;again=true;}}}return true;}
 // Full independent geometric check of a surviving assignment, ordinary list
 // geometry and pair constraints imposed by masks at each selected candidate.
 bool dfs(Param p,vector<U> mask,const vector<vector<U>>&H,State ss,vector<int>choice,LPStats&t){++t.dfs;int pick=-1;for(int i=0;i<(int)C.size();i++)if(choice[i]<0){if(!mask[i])return false;if(pick<0||pc(mask[i])<pc(mask[pick]))pick=i;}
  if(pick<0){assert(rawcheck(ss));if(ss.n==48){int hist[2401]={};for(int m=0;m<ss.n;m++)for(int u=0;u<49;u++)++hist[point_on(ss.m[m],ss.c[m],u)];assert(count(hist,hist+2401,2)==1128&&count(hist,hist+2401,1)==96);}++t.found;dump(ss,14,"LIST_FOUND");return true;}
  for(U dm=mask[pick];dm;dm&=dm-1){int a=low(dm);auto x=C[pick][a];if(!(ss.dom[x.m]>>x.c&1))continue;State ss2=ss;if(!addline(ss2,x.m,x.c,dirs))continue;auto mm=mask;auto cc=choice;cc[pick]=a;mm[pick]=1ULL<<a;
   for(auto &tb:pairs){int i=tb.i,j=tb.j;if(i==pick){U good=0;for(U b=mm[j];b;b&=b-1)if(pair_ok(tb,a,low(b),p,H))good|=1ULL<<low(b);mm[j]=good;}else if(j==pick){U good=0;for(U b=mm[i];b;b&=b-1)if(pair_ok(tb,low(b),a,p,H))good|=1ULL<<low(b);mm[i]=good;}}
   bool ok=true;for(int i=0;i<(int)C.size();i++)if(cc[i]<0){for(U v=mm[i];v;v&=v-1)if(!(ss2.dom[C[i][low(v)].m]>>C[i][low(v)].c&1))mm[i]&=~(1ULL<<low(v));if(!mm[i]){ok=false;break;}}
   if(ok&&ac(p,mm,H)&&dfs(p,mm,H,ss2,cc,t))return true;
  }return false;
 }
 bool compare_scan=false;bool countall=true;
 bool run(LPStats&t,bool fullsearch){++t.anchorGeom;t.allparam+=NP;vector<int> ap;if(!pure||countall){ap=anchor_params();t.anchorSplit+=ap.size();}vector<int> v;if(pure){v=tree_params();if(compare_scan)assert(v==scan_params());t.linearparam+=v.size();v.erase(remove_if(v.begin(),v.end(),[&](int i){Param p=decode(i);return !getroots(ca,p)||!getroots(cb,p);}),v.end());}
  else{v=move(ap);for(auto&e:edges){v.erase(remove_if(v.begin(),v.end(),[&](int i){return !linepass(decode(i),e);}),v.end());if(v.empty())break;}t.linearparam+=v.size();} // linearparam counted after anchor split in fast mode
  if(v.empty()){++t.linearempty;return false;}bool splitok=false,acok=false;
  for(int z:v){Param p=decode(z);vector<U> mask;vector<vector<U>> H;if(!param_ac(p,mask,H))continue;splitok=true;++t.splitparam;if(!ac(p,mask,H))continue;acok=true;++t.acparam;if(fullsearch&&dfs(p,mask,H,s,vector<int>(C.size(),-1),t))return true;}
  if(!splitok)++t.splitEmpty;if(splitok&&!acok)++t.acEmpty;return false;
 }
};
// Full Baer block: choose two anchor directions by smallest domains, actual
// offsets all visited, and propagate exactly the ordinary candidate masks.
// On subset tests we restrict the domain pruning to those directions only.
bool lists(State s,vector<int> dirs,LPStats&t,bool pure,bool fullsearch,bool audit=false,bool countall=true){for(int j:dirs)if(!s.dom[j])return false;sort(dirs.begin(),dirs.end(),[&](int i,int j){return pc(s.dom[i])!=pc(s.dom[j])?pc(s.dom[i])<pc(s.dom[j]):i<j;});int a=dirs[0],b=dirs[1];vector<int> rest(dirs.begin()+2,dirs.end());
 for(U x=s.dom[a];x;x&=x-1){State z=s;assert(addline(z,a,low(x),dirs));for(U y=z.dom[b];y;y&=y-1){++t.anchors;State w=z;assert(addline(w,b,low(y),dirs));bool ok=true;for(int m:rest)if(!w.dom[m]){ok=false;break;}if(!ok)continue;AnchorTest T(w,rest,pure);T.compare_scan=audit;T.countall=countall;if(T.run(t,fullsearch))return true;}}
 return false;
}
// Stronger initial coverage price on each already selected line. The
// remaining chosen lines hit distinct points. Test union; optional matching.
struct Cov{U calls=0,unionfail=0,matchfail=0;};
U mask_for(const State&s,int line,int j){int m=s.m[line],c=s.c[line];U pts=0;for(U v=s.dom[j];v;v&=v-1)pts|=1ULL<<coord(m,hit(m,c,j,low(v)));return pts;}
bool matching(vector<U> D){sort(D.begin(),D.end(),[](U a,U b){return pc(a)<pc(b);});int mate[49];fill(mate,mate+49,-1);function<bool(int,U&)>aug=[&](int i,U&seen){for(U m=D[i]&~seen;m;m&=m-1){int j=low(m);if(seen>>j&1)continue;seen|=1ULL<<j;if(mate[j]<0||aug(mate[j],seen)){mate[j]=i;return true;}}return false;};for(int i=0;i<(int)D.size();i++){U seen=0;if(!aug(i,seen))return false;}return true;}
bool coverage(const State&s,const vector<int>&R,Cov &t,bool match){++t.calls;vector<int> left;for(int m:R)if(s.dom[m])left.push_back(m);for(int i=0;i<s.n;i++){U unionm=0;vector<U> D;for(int j:left){U m=mask_for(s,i,j);unionm|=m;if(match)D.push_back(m);}if(pc(unionm)<(int)left.size()){++t.unionfail;return false;}if(match&&!matching(D)){++t.matchfail;return false;}}return true;}
// Exact all-different propagation on one line: a left-perfect matching,
// supported edges on alternating cycles or paths ending at an unmatched right.
struct MatchStats{U calls=0,fail=0,removed=0;};
bool supports(vector<U>&D){int n=D.size();int mate[49],at[50];fill(mate,mate+49,-1);fill(at,at+50,-1);vector<int> order(n);iota(order.begin(),order.end(),0);sort(order.begin(),order.end(),[&](int i,int j){return pc(D[i])<pc(D[j]);});
 function<bool(int,U&)>aug=[&](int i,U&seen){for(U m=D[i]&~seen;m;m&=m-1){int j=low(m);if(seen>>j&1)continue;seen|=1ULL<<j;if(mate[j]<0||aug(mate[j],seen)){mate[j]=i;at[i]=j;return true;}}return false;};
 for(int i:order){U seen=0;if(!aug(i,seen))return false;}U free=0,reach[49];for(int j=0;j<49;j++){if(mate[j]<0)free|=1ULL<<j;reach[j]=1ULL<<j;if(mate[j]>=0)reach[j]|=D[mate[j]];}
 for(int k=0;k<49;k++)for(int j=0;j<49;j++)if(reach[j]>>k&1)reach[j]|=reach[k];
 for(int i=0;i<n;i++){U good=0;for(U v=D[i];v;v&=v-1){int j=low(v);if(reach[j]& (free|(1ULL<<at[i])))good|=1ULL<<j;}D[i]=good;assert(good);}
 return true;
}
int point_on(int m,int c,int u){return m==49?c*49+u:u*49+A[slope[m][u]][c];}
bool allmatch(State &s,const vector<int>&R,MatchStats&t,bool repeat){vector<int> left;for(int j:R)if(s.dom[j])left.push_back(j);bool change=true;while(change){change=false;for(int i=0;i<s.n;i++){++t.calls;vector<U> ds;for(int j:left)ds.push_back(mask_for(s,i,j));if(!supports(ds)){++t.fail;return false;}for(int h=0;h<(int)left.size();h++){int j=left[h];if(pc(ds[h])==pc(s.dom[j]))continue;U news=0;for(U m=ds[h];m;m&=m-1)news|=1ULL<<pointval[point_on(s.m[i],s.c[i],low(m))][j];assert((news&s.dom[j])==news);t.removed+=pc(s.dom[j])-pc(news);change|=news!=s.dom[j];s.dom[j]=news;}}if(!repeat)break;}return true;}
int maxplan(const State&s,int no){vector<int> m,c;for(int i=0;i<14;i++)if(norm[s.m[i]]==no){m.push_back(s.m[i]);c.push_back(s.c[i]);}int best=0;for(int i=0;i<(int)m.size();i++)for(int j=i+1;j<(int)m.size();j++)for(int k=j+1;k<(int)m.size();k++){
 int g=divf(sub(c[k],assigned(m[k],m[i],c[i],m[j],c[j])),sub(m[k],m[i]));assert(g);int b=2;for(int h=0;h<(int)m.size();h++)if(h!=i&&h!=j){int v=divf(sub(c[h],assigned(m[h],m[i],c[i],m[j],c[j])),M[g][sub(m[h],m[i])]);b+=v<7;}best=max(best,b);}return best;}
State mkstate(vector<pair<int,int>> lines,vector<int> R){State s;for(int j=0;j<50;j++)if(find(R.begin(),R.end(),j)==R.end())s.dom[j]=0;for(auto [m,c]:lines)assert(addline(s,m,c,R));assert(rawcheck(s));return s;}
void control(){vector<pair<int,int>> B0={{4,6},{6,19},{9,24},{12,3},{14,41},{21,14},{22,11},{27,23},{28,28},{29,43},{34,19},{35,33},{44,46},{47,23}};
 vector<int> T={30,11,8,39,46,43},R=T;for(auto [m,c]:B0)R.push_back(m);State s=mkstate(B0,R);
 cout<<"ASTRA six domains";for(int j:T)cout<<" "<<pc(s.dom[j]);cout<<" planes "<<maxplan(s,1)<<","<<maxplan(s,2)<<endl;
 LPStats L{};bool q=lists(s,T,L,true,true,true);assert(!q);cout<<"ASTRA six pure";lpprint(L);cout<<endl;
 // Pure linear test independent of split: count exact complete geometric and full Gaussian solutions.
 int G=0,LL=0;function<void(State,int)>raw=[&](State z,int k){if(k==6){++G;if(!gauss(z,14,false))++LL;return;}int m=T[k];for(U r=z.dom[m];r;r&=r-1){State zz=z;assert(addline(zz,m,low(r),T));raw(zz,k+1);}};raw(s,0);cout<<"ASTRA six full geometry="<<G<<" linear="<<LL<<endl;assert(G==5&&LL==0);
 State s6=mkstate(B0,R);vector<pair<int,int>> old={{30,30},{11,41},{8,47},{39,35},{46,39},{43,29}};for(auto [m,c]:old)assert(addline(s6,m,c,T));assert(gauss(s6,14,false)==1);
 // Regular positive control, switch slopes, same marked set of directions,
 // every chosen line known true. Use singleton offset lists of all 34 inherited.
 int oldsl[50][49];memcpy(oldsl,slope,sizeof slope);int oldval[2401][50];memcpy(oldval,pointval,sizeof pointval);int oldinv[50][50][49];memcpy(oldinv,slopeinv,sizeof slopeinv);
 for(int m=0;m<49;m++)for(int x=0;x<49;x++)slope[m][x]=M[m][x];for(int z=0;z<2401;z++)for(int m=0;m<49;m++)pointval[z][m]=sub(z%49,slope[m][z/49]);for(int m=0;m<49;m++)for(int j=0;j<49;j++)if(m!=j)for(int x=0;x<49;x++)slopeinv[m][j][sub(slope[m][x],slope[j][x])]=x;
 auto ofs=[](int m){return m==49?0:I[sub(m,1)];};vector<pair<int,int>> pos;vector<int>R2=J;for(int m:B)if(m!=1&&m!=3){pos.push_back({m,ofs(m)});R2.push_back(m);}State p=mkstate(pos,R2);for(int j:J)p.dom[j]=1ULL<<ofs(j);LPStats L2{};assert(lists(p,J,L2,true,true,true));cout<<"REGULAR";lpprint(L2);cout<<endl;
 memcpy(slope,oldsl,sizeof slope);memcpy(pointval,oldval,sizeof pointval);memcpy(slopeinv,oldinv,sizeof slopeinv);
 // Exact brute control of support on small artificial matching sets.
 mt19937 gen(20261230);for(int t=0;t<500;t++){int n=1+gen()%6;vector<U> D(n);for(U &d:D)d=gen()%128;vector<U> good(n);int total=0;function<void(int,U,vector<int>&)>br=[&](int a,U used,vector<int>&p){if(a==n){total++;for(int i=0;i<n;i++)good[i]|=1ULL<<p[i];return;}for(U v=D[a]&~used;v;v&=v-1){p.push_back(low(v));br(a+1,used|(1ULL<<low(v)),p);p.pop_back();}};vector<int> p;br(0,0,p);auto E=D;assert(supports(E)==bool(total));if(total)assert(E==good);}cout<<"MATCH 500 raw checks OK"<<endl;
}
vector<int> bdir_for(vector<int>H){vector<int> b;for(int m:B)if(find(H.begin(),H.end(),m)==H.end()&&norm[m]==1)b.push_back(m);for(int m:B)if(find(H.begin(),H.end(),m)==H.end()&&norm[m]==2)b.push_back(m);return b;}
vector<int> all_for(vector<int>H){auto b=bdir_for(H);b.insert(b.end(),J.begin(),J.end());return b;}
bool nonempty_state(const State&s,const vector<int>&R){bool mark[50]={};for(int i=0;i<s.n;i++)mark[s.m[i]]=true;for(int m:R)if(!mark[m]&&!s.dom[m])return false;return true;}
// All offsets indexed by fixed visible family order, first three normalized
// by the genuine affine translation/scaling of the entire plane.
bool random_block(State &s,vector<int>H,mt19937 &gen,int d=14){auto bdir=bdir_for(H),R=all_for(H);s=State();for(int h:H)s.dom[h]=0;for(int j=0;j<d;j++){int m=bdir[j];U ds=s.dom[m];if(!ds)return false;int c;if(j<2)c=0;else if(j==2)c=sub(m,bdir[0]);else {int k=gen()%pc(ds);while(k--)ds&=ds-1;c=low(ds);}assert(addline(s,m,c,R));}assert(rawcheck(s));return true;}
vector<int> six_dirs(const State&s);
int fullmode=0;
struct FullStats{U full=0,as11=0,ini=0,matchdead=0,matchpassed=0,mdrop=0,ac0=0,acpass=0,listentered=0,found=0;LPStats lp{},pure{},local{};U localcalled=0,local_geom=0,local_linear=0,local_root=0,local_pac=0,local_pass=0;};
void fsprint(const FullStats&t){cout<<" full="<<t.full<<" as11="<<t.as11<<" initial_empty="<<t.ini<<" matchdead="<<t.matchdead<<" matchpass="<<t.matchpassed<<" mdrop="<<t.mdrop<<" acdead="<<t.ac0<<" acpass="<<t.acpass<<" listentered="<<t.listentered<<" found="<<t.found;cout<<" integral_list";lpprint(t.lp);cout<<" pure_diag";lpprint(t.pure);cout<<" local="<<t.localcalled<<","<<t.local_geom<<","<<t.local_linear<<","<<t.local_root<<","<<t.local_pac<<","<<t.local_pass;lpprint(t.local);cout<<endl;}
// Process complete block. Matching & AC checked separately for statistics.
// A pure-list diagnostic bypasses AC on a bounded specified sample (not used
// for exclusions counted in this search). Actual search uses match→AC→list.
void fullnode(State s,FullStats&t,bool diagnostic){++t.full;if(maxplan(s,1)+maxplan(s,2)>11){++t.as11;return;}if(!nonempty_state(s,J)){++t.ini;return;}
 if(diagnostic)lists(s,J,t.pure,true,false);
 if(fullmode){auto dirs=six_dirs(s);if(dirs.size()==6){++t.localcalled;LPStats z{};lists(s,dirs,z,true,false,false,false);
#define SUM(x) t.local.x+=z.x
  SUM(anchors);SUM(anchorGeom);SUM(allparam);SUM(linearparam);SUM(anchorSplit);SUM(splitparam);SUM(acparam);SUM(dfs);SUM(found);SUM(linearempty);SUM(splitEmpty);SUM(acEmpty);
#undef SUM
  if(!z.anchorGeom){++t.local_geom;return;}if(!z.linearparam){++t.local_linear;return;}if(!z.splitparam){++t.local_root;return;}if(!z.acparam){++t.local_pac;return;}++t.local_pass;
 }}
 State z=s;MatchStats mm{};if(!allmatch(z,J,mm,true)){++t.matchdead;return;}++t.matchpassed;t.mdrop+=mm.removed;
 Stats zz{};if(!consistency(z,14,zz)){++t.ac0;return;}++t.acpass;++t.listentered;
 dump(s,14,"FULL_AC_SURVIVOR");if(lists(z,J,t.lp,false,true))++t.found;
}
void sample(int which,int N,int diag){int i=0;for(auto [H,o]:hidden()){int id=i++;if(which>=0&&which!=id)continue;mt19937 gen(20261230+id);int tries=0,done=0,dd=0;FullStats t{};while(done<N){++tries;State s;if(!random_block(s,H,gen))continue;++done;bool pd=dd<diag&&maxplan(s,1)+maxplan(s,2)<=11&&nonempty_state(s,J);dd+=pd;fullnode(s,t,pd);}cout<<"SAMPLE "<<id<<" H="<<H[0]<<","<<H[1]<<" attempts="<<tries<<" completed="<<done<<" diagnostics="<<dd;fsprint(t);}}
struct Look{U attempt=0,passed=0,dead=0,deleted=0,calls=0;};
bool support_at(State&s,int i,const vector<int>&R){vector<int>left;vector<U> ds;for(int j:R)if(s.dom[j]){left.push_back(j);ds.push_back(mask_for(s,i,j));}if(!supports(ds))return false;for(int h=0;h<(int)left.size();h++){int j=left[h];if(pc(ds[h])==pc(s.dom[j]))continue;U news=0;for(U m=ds[h];m;m&=m-1)news|=1ULL<<pointval[point_on(s.m[i],s.c[i],low(m))][j];assert((news&s.dom[j])==news);s.dom[j]=news;}return true;}
bool lookahead(State &s,const vector<int>&R,Look&t){++t.calls;vector<int>d;for(int j:J)if(s.dom[j])d.push_back(j);sort(d.begin(),d.end(),[&](int i,int j){return pc(s.dom[i])!=pc(s.dom[j])?pc(s.dom[i])<pc(s.dom[j]):i<j;});assert(d.size()>=2);int a=d[0],b=d[1];U support[50]={};bool any=false;
 for(U x=s.dom[a];x;x&=x-1){State z=s;assert(addline(z,a,low(x),R));if(!nonempty_state(z,R))continue;for(U y=z.dom[b];y;y&=y-1){++t.attempt;State w=z;assert(addline(w,b,low(y),R));if(!nonempty_state(w,R))continue;if(!support_at(w,s.n,R)||!support_at(w,s.n+1,R))continue;++t.passed;any=true;for(int j:R)support[j]|= j==a?1ULL<<low(x):j==b?1ULL<<low(y):w.dom[j];}}
 if(!any){++t.dead;return false;}for(int j:R)if(s.dom[j]){assert(support[j]&&(support[j]&s.dom[j])==support[j]);t.deleted+=pc(s.dom[j])-pc(support[j]);s.dom[j]=support[j];}return true;}
bool lookdeep(State &s,const vector<int>&R,Look&t,int K){++t.calls;U support[50]={};bool any=false;vector<pair<int,int>> fixed;function<void(State)>rec=[&](State z){if((int)fixed.size()==K){++t.passed;any=true;for(int j:R){U a=z.dom[j];for(auto [k,c]:fixed)if(k==j)a|=1ULL<<c;support[j]|=a;}return;}int m=-1;for(int j:J)if(z.dom[j]&&(m<0||pc(z.dom[j])<pc(z.dom[m])))m=j;assert(m>=0);for(U dm=z.dom[m];dm;dm&=dm-1){++t.attempt;State w=z;assert(addline(w,m,low(dm),R));if(!nonempty_state(w,R))continue;bool ok=true;for(int i=s.n;i<w.n;i++)if(!support_at(w,i,R)){ok=false;break;}if(!ok)continue;fixed.push_back({m,low(dm)});rec(w);fixed.pop_back();}};rec(s);if(!any){++t.dead;return false;}for(int j:R)if(s.dom[j]){assert(support[j]&&(support[j]&s.dom[j])==support[j]);t.deleted+=pc(s.dom[j])-pc(support[j]);s.dom[j]=support[j];}return true;}
struct TreeStats{U visits[15]={},empty[15]={},ac[15]={},match[15]={},removed[15]={},exhausted=0,cap=0;FullStats f{};Look look[15]{};};
void treeprint(const TreeStats&t){cout<<" visits";for(int b=0;b<=14;b++)cout<<" "<<b<<":"<<t.visits[b]<<","<<t.empty[b]<<","<<t.match[b]<<","<<t.ac[b]<<","<<t.removed[b];cout<<" exhausted="<<t.exhausted<<" cap="<<t.cap;cout<<" look";for(int i=0;i<15;i++)if(t.look[i].calls)cout<<" "<<i<<":"<<t.look[i].calls<<","<<t.look[i].attempt<<","<<t.look[i].passed<<","<<t.look[i].dead<<","<<t.look[i].deleted;fsprint(t.f);}
// fixed prefix, all completions. Additional early necessary all-different.
// No full ordinary branches before the complete Baer block.
void tree(State root,const vector<int>&H,TreeStats&t,U lim,int propstart,int mode){auto R=all_for(H),bd=bdir_for(H);U total=0;bool stop=false;
 vector<pair<int,State>> stack; // explicit frontier snapshots are retained in caps
 function<void(State)>dfs=[&](State s){if(stop)return;++total;++t.visits[s.n];if(lim&&total>lim){stop=true;++t.cap;dump(s,s.n,"TREE_CAP");return;}
  int b=s.n;if(!nonempty_state(s,R)){++t.empty[b];return;}
  if(b==14){fullnode(s,t.f,false);return;}
  if(b>=propstart&&mode){MatchStats ms{};if(!allmatch(s,R,ms,true)){++t.match[b];return;}t.removed[b]+=ms.removed;if(mode==2){ // AC on all remaining directions, including still-open Baer.
    Stats st{};bool changed=true;while(changed){changed=false;vector<int>ds;for(int j:R)if(s.dom[j])ds.push_back(j);for(int i:ds){U old=s.dom[i],good=old;for(U v=old;v;v&=v-1){int c=low(v);int z[48];for(int h=0;h<s.n;h++)z[h]=hit(i,c,s.m[h],s.c[h]);for(int j:ds)if(i!=j){U x=s.dom[j];for(int h=0;h<s.n;h++)x&=~(1ULL<<pointval[z[h]][j]);if(!x){good&=~(1ULL<<c);break;}}}if(!good){++t.ac[b];return;}if(good!=old){s.dom[i]=good;t.removed[b]+=pc(old)-pc(good);changed=true;}}}
   }}
  if(mode==3&&b>=12&&!lookahead(s,R,t.look[b]))return;
  if(mode==4&&b>=12&&!lookdeep(s,R,t.look[b],3))return;
  if(mode==5&&b>=11&&!lookdeep(s,R,t.look[b],(b==11?2:3)))return;
  if(mode==6&&b>=11&&!lookdeep(s,R,t.look[b],15-b))return;
  if(mode==7&&b>=10&&!lookdeep(s,R,t.look[b],15-b))return;
  if(mode==8&&b>=9&&!lookdeep(s,R,t.look[b],15-b))return;
  int m=-1;for(int j:bd)if(s.dom[j]&&(m<0||pc(s.dom[j])<pc(s.dom[m])))m=j;assert(m>=0);for(U dm=s.dom[m];dm;dm&=dm-1){State z=s;assert(addline(z,m,low(dm),R));dfs(z);if(stop){if(dm&(dm-1)){cout<<"FRONTIER next="<<m<<" remaining="<<(dm&(dm-1))<<" ";dump(s,b,"STATE");}return;}}
 };dfs(root);if(!stop)++t.exhausted;
}
void pref_run(int which,int np,int depth,int propstart,int mode,U cap){int i=0;for(auto [H,o]:hidden()){int id=i++;if(which>=0&&which!=id)continue;mt19937 gen(1272026+id);TreeStats all{};for(int k=0;k<np;k++){State s;while(!random_block(s,H,gen,depth)||!nonempty_state(s,all_for(H))){}cout<<"PREFIX_JOB "<<id<<":"<<k<<" ";dump(s,s.n,"ROOT");TreeStats t{};tree(s,H,t,cap,propstart,mode);cout<<"PREFIX_STATS "<<id<<":"<<k;treeprint(t);}}
}
// A deterministic choice of a small subset of ordinary directions, with a
// geometric witness. Offsets used to find the subset are then entirely freed.
vector<int> six_dirs(const State&s){State w=s;vector<int> out;for(int k=0;k<6;k++){int i=-1;for(int j:J)if(w.dom[j]&&(i<0||pc(w.dom[j])<pc(w.dom[i])))i=j;if(i<0)break;int c=low(w.dom[i]);assert(addline(w,i,c,J));out.push_back(i);}return out;}
void local_sample(int which,int N){int i=0;for(auto [H,o]:hidden()){int id=i++;if(which>=0&&which!=id)continue;mt19937 gen(312026+id);int tries=0,done=0,valid=0,linear0=0,root0=0,pac0=0,pass=0;LPStats all{};bool shown=false;while(done<N){++tries;State s;if(!random_block(s,H,gen)||maxplan(s,1)+maxplan(s,2)>11||!nonempty_state(s,J))continue;auto d=six_dirs(s);if(d.size()!=6)continue;++done;LPStats t{};lists(s,d,t,true,false,done<=20);assert(t.anchorGeom>0);++valid;linear0+=!t.linearparam;root0+=t.linearparam&&!t.splitparam;pac0+=t.splitparam&&!t.acparam;pass+=!!t.acparam;if(t.linearparam&&!shown){shown=true;cout<<"LOCAL surviving pure id="<<id<<" dirs=";for(int j:d)cout<<j<<",";cout<<" ";dump(s,14,"BAER");lpprint(t);cout<<endl;}
#define SUM(x) all.x+=t.x
 SUM(anchors);SUM(anchorGeom);SUM(allparam);SUM(linearparam);SUM(anchorSplit);SUM(splitparam);SUM(acparam);SUM(dfs);SUM(found);SUM(linearempty);SUM(splitEmpty);SUM(acEmpty);
#undef SUM
 }cout<<"LOCAL "<<id<<" attempts="<<tries<<" tests="<<valid<<" linear_empty="<<linear0<<" root_empty="<<root0<<" paramAC_empty="<<pac0<<" pass="<<pass;lpprint(all);cout<<endl;}}
void structured(int which,int depth,int propstart,U cap,int nroot){int id=0;for(auto [H,o]:hidden()){int ix=id++;if(which>=0&&which!=ix)continue;auto b=bdir_for(H),R=all_for(H);vector<int>a,v;for(int m:b)(norm[m]==1?a:v).push_back(m);mt19937 gen(1212027+ix);int jshape=0;for(auto f:planar(a)){int sh=jshape++;for(int q=0;q<nroot;q++){State s;bool ok=false;int tries=0;while(!ok&&tries<10000){++tries;s=State();for(int h:H)s.dom[h]=0;ok=true;for(int j=0;j<(int)a.size();j++)if(!addline(s,a[j],f[j],R)){ok=false;break;}if(!ok)continue;for(int i=0;s.n<depth;i++){U dm=s.dom[v[i]];if(!dm){ok=false;break;}int k=gen()%pc(dm);while(k--)dm&=dm-1;assert(addline(s,v[i],low(dm),R));}ok=ok&&nonempty_state(s,R);}if(!ok){cout<<"STRUCT_NO_ROOT "<<ix<<":"<<sh<<":"<<q<<endl;continue;}cout<<"PREFIX_JOB "<<ix<<":"<<(sh*nroot+q)<<" ";dump(s,s.n,"ROOT");TreeStats t{};tree(s,H,t,cap,propstart,1);cout<<"PREFIX_STATS "<<ix<<":"<<(sh*nroot+q);treeprint(t);}}}}
// Exhaust a whole normalized planar first family, no free relative offsets
// discarded. Split the work by first offset of the second family.
void planar_sweep(int which,int shard,int jobs,int mode,U cap){auto hs=hidden();auto H=hs[which].first;auto b=bdir_for(H),R=all_for(H);vector<int>a,v;for(int m:b)(norm[m]==1?a:v).push_back(m);int sh=0;for(auto f:planar(a)){State base;for(int h:H)base.dom[h]=0;for(int j=0;j<(int)a.size();j++)assert(addline(base,a[j],f[j],R));cout<<"PLANAR_BASE "<<which<<":"<<sh<<" mask="<<base.dom[v[0]]<<" ";dump(base,base.n,"ROOT");for(int c=shard;c<49;c+=jobs){if(!(base.dom[v[0]]>>c&1)){cout<<"PLANAR_FORBID "<<which<<":"<<sh<<":"<<c<<endl;continue;}State z=base;assert(addline(z,v[0],c,R));cout<<"PREFIX_JOB "<<which<<":"<<(sh*49+c)<<" ";dump(z,z.n,"ROOT");TreeStats t{};tree(z,H,t,cap,11,mode);cout<<"PREFIX_STATS "<<which<<":"<<(sh*49+c);treeprint(t);}sh++;}}
void positive_early(){// independent regular conic, unconditioned candidate domains
 int oldsl[50][49];memcpy(oldsl,slope,sizeof slope);int oldval[2401][50];memcpy(oldval,pointval,sizeof pointval);int oldinv[50][50][49];memcpy(oldinv,slopeinv,sizeof slopeinv);
 for(int m=0;m<49;m++)for(int x=0;x<49;x++)slope[m][x]=M[m][x];for(int z=0;z<2401;z++)for(int m=0;m<49;m++)pointval[z][m]=sub(z%49,slope[m][z/49]);for(int m=0;m<49;m++)for(int j=0;j<49;j++)if(m!=j)for(int x=0;x<49;x++)slopeinv[m][j][sub(slope[m][x],slope[j][x])]=x;
 auto ofs=[](int m){return m==49?0:I[sub(m,1)];};vector<int>H{1,3},R=all_for(H),bd=bdir_for(H);for(int b:{11,12,13}){State s;for(int h:H)s.dom[h]=0;for(int j=0;j<b;j++)assert(addline(s,bd[j],ofs(bd[j]),R));MatchStats ms{};assert(allmatch(s,R,ms,true));Look t{};assert(lookdeep(s,R,t,15-b));for(int m:R)if(s.dom[m])assert(s.dom[m]>>ofs(m)&1);cout<<"REGULAR_EARLY b="<<b<<" look_attempts="<<t.attempt<<" look_pass="<<t.passed<<" deleted="<<t.deleted<<endl;}
 memcpy(slope,oldsl,sizeof slope);memcpy(pointval,oldval,sizeof pointval);memcpy(slopeinv,oldinv,sizeof slopeinv);}
int listtest_main(int argc,char**argv){init2();initroots();string a=argc>1?argv[1]:"control";if(a=="control"){control();positive_early();return 0;}if(a=="sample"){sample(atoi(argv[2]),atoi(argv[3]),atoi(argv[4]));return 0;}if(a=="prefix"){if(argc>8)fullmode=atoi(argv[8]);pref_run(atoi(argv[2]),atoi(argv[3]),atoi(argv[4]),atoi(argv[5]),atoi(argv[6]),strtoull(argv[7],nullptr,10));return 0;}if(a=="local"){local_sample(atoi(argv[2]),atoi(argv[3]));return 0;}if(a=="struct"){fullmode=1;structured(atoi(argv[2]),atoi(argv[3]),atoi(argv[4]),strtoull(argv[5],nullptr,10),atoi(argv[6]));return 0;}if(a=="planar"){fullmode=1;planar_sweep(atoi(argv[2]),atoi(argv[3]),atoi(argv[4]),atoi(argv[5]),strtoull(argv[6],nullptr,10));return 0;}return 2;}
