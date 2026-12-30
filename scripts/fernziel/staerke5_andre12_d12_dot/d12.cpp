#include <climits>
#include "geolib.cpp"
using Line=pair<int,int>;using Lines=vector<Line>;
constexpr int Q=49;
int translate(int z,int t){return A[z/49][t/49]*49+A[z%49][t%49];}
int translate_offset(Line l,int t){return A[l.second][pointval[t][l.first]];}
vector<pair<int,int>> pairs(int n){vector<pair<int,int>> p;for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)p.emplace_back(i,j);return p;}
vector<int> dbl(const Lines&l){vector<int>d;for(auto [i,j]:pairs(l.size()))d.push_back(hit(l[i].first,l[i].second,l[j].first,l[j].second));return d;}
bool distinct(const vector<int>&v){return set<int>(v.begin(),v.end()).size()==v.size();}
Lines split(const Lines&l,int family){Lines r;for(auto a:l)if(a.first<49&&norm[a.first]==family)r.push_back(a);return r;}
Lines translated(const Lines&l,int t){Lines r;for(auto a:l)r.emplace_back(a.first,translate_offset(a,t));return r;}
Lines join(Lines a,const Lines&b){a.insert(a.end(),b.begin(),b.end());return a;}
bool make_state(const Lines&l,const vector<int>&R,State&s){for(int j=0;j<50;j++)if(find(R.begin(),R.end(),j)==R.end())s.dom[j]=0;for(auto [m,c]:l)if(!addline(s,m,c,R))return false;return true;}
Lines aslines(const State&s){Lines l;for(int i=0;i<s.n;i++)l.push_back({s.m[i],s.c[i]});return l;}
int family(Line a){return kind[a.first]?norm[a.first]:0;}
int type(Line a,Line b){int x=family(a),y=family(b);if(x==1&&y==1)return 0;if(x==2&&y==2)return 1;if(x&&y)return 2;return 3;}
int choose2(int n){return n*(n-1)/2;}
int choose3(int n){return n*(n-1)*(n-2)/6;}
struct Stripes{
 U ban[50]={};int total=0,var=0,upper=0,grid=0;
 vector<int> t;long long sum=0,sq=0;
 Stripes(const Lines&a,const Lines&b){auto da=dbl(a),db=dbl(b);assert(distinct(da)&&distinct(db));for(auto [m,c]:b)for(int z:da)ban[m]|=1ULL<<sub(pointval[z][m],c);for(auto [m,c]:a)for(int z:db)ban[m]|=1ULL<<sub(c,pointval[z][m]);for(int m=0;m<50;m++){int f=pc(ban[m]);total+=f;var+=f*(49-f);}upper=var+total*total?2401*var/(var+total*total):2401;for(int z=0;z<2401;z++){int h=0;for(int m=0;m<50;m++)h+=ban[m]>>pointval[z][m]&1;sum+=h;sq+=h*h;if(!h)t.push_back(z);}
 assert(sum==49LL*total);assert(sq==var+total*total);assert(t.size()<=(size_t)upper);
 vector<int>dirs(50);iota(dirs.begin(),dirs.end(),0);sort(dirs.begin(),dirs.end(),[&](int i,int j){return make_pair(-pc(ban[i]),i)<make_pair(-pc(ban[j]),j);});int m=dirs[0],n=dirs[1];vector<int>small;
 for(U x=ALL&~ban[m];x;x&=x-1)for(U y=ALL&~ban[n];y;y&=y-1){++grid;int p=hit(m,low(x),n,low(y));bool ok=true;for(int d=0;d<50;d++)if(ban[d]>>pointval[p][d]&1){ok=false;break;}if(ok)small.push_back(p);}
 sort(small.begin(),small.end());assert(small==t);
 }
};
bool no_triple_direct(const Lines&l){int n[2401]={};for(auto [m,c]:l)for(int x=0;x<49;x++)if(++n[point_on(m,c,x)]>2)return false;return true;}
void showlines(const Lines&a){for(auto [m,c]:a)cout<<" "<<m<<":"<<c;}
void show_state(string p,const State&s){cout<<p;showlines(aslines(s));cout<<endl;}
// Direct projection with the mixed labelled pairs removed, but the original free points kept.
G nomix(const State&s,const vector<int>&R,int i){G g=quick(rawstate(s,R),R,i);int forb[50][49]={};auto l=aslines(s);for(auto [a,b]:pairs(s.n))if(type(l[a],l[b])!=2){int z=hit(s.m[a],s.c[a],s.m[b],s.c[b]);for(int j:g.dirs)forb[j][pointval[z][j]]=1;}g.ds.assign(g.dirs.size(),0);g.nd.assign(g.pts.size(),0);for(int k=0;k<(int)g.pts.size();k++)for(int j=0;j<(int)g.dirs.size();j++)if(!forb[g.dirs[j]][pointval[g.pts[k]][g.dirs[j]]]){g.nd[k]|=1ULL<<j;g.ds[j]|=1ULL<<k;}return g;}
struct RHStats {long long rejected=0,empty=0,hall=0,mixessential=0,forced3=0,large=0;};
bool rhraw(const State&s,const vector<int>&R,RHStats&st,bool capture=false){State z=rawstate(s,R);if(!nonempty_state(z,R)){++st.empty;++st.rejected;return false;}for(int i=0;i<z.n;i++){G g=quick(z,R,i);if(!matching(g.ds)){++st.rejected;++st.hall;U P,N;assert(maxmatch(g,P,N)<(int)g.dirs.size());assert(pc(P)-pc(N)>=3);st.forced3+=small(g)==3;st.large+=!small(g);G no=nomix(z,R,i);if(matching(no.ds)){++st.mixessential;if(capture){cout<<"MIX_RH anchor="<<z.m[i]<<":"<<z.c[i]<<" points";for(U v=P;v;v&=v-1)cout<<" "<<g.pts[low(v)];cout<<" dirs";for(U v=N;v;v&=v-1)cout<<" "<<g.dirs[low(v)];cout<<" R";for(int j:R)cout<<" "<<j;cout<<endl;show_state("MIX_RH_STATE",z);}}return false;}}return true;}
// Actual D_12 labelled projections on every ordinary direction and their exact decomposition.
struct Proj{long long energy12=0,mixed=0,essential=0,delta=0,allE=0;int max12=0,minDom=50;};
Proj projection(const Lines&l){Proj r;vector<int>d;vector<int>t;auto pp=pairs(l.size());for(auto [a,b]:pp){d.push_back(hit(l[a].first,l[a].second,l[b].first,l[b].second));t.push_back(type(l[a],l[b]));}assert(distinct(d));for(int m:J){int h[4][49]={};for(size_t k=0;k<d.size();k++)++h[t[k]][pointval[d[k]][m]];int occupied=0;for(int a=0;a<49;a++){int h0=h[0][a],h1=h[1][a],h2=h[2][a],h3=h[3][a];int sum=h0+h1+h2+h3;r.energy12+=choose2(h2);r.mixed+=h0*h1+h0*h2+h1*h2+choose2(h2);r.allE+=choose2(sum);r.essential+=h2&&!h0&&!h1&&!h3;occupied+=sum>0;r.max12=max(r.max12,h2);}if(find_if(l.begin(),l.end(),[&](Line z){return z.first==m;})==l.end()){r.minDom=min(r.minDom,49-occupied);r.delta+=d.size()-occupied;}}
 return r;}
// Test the mixed-pair translation identity on all 2401 shifts and all ordinary directions.
// Collisions of disjoint-index mixed quartets counted separately from coincident endpoints.
void verify_energy(const Lines&a,const Lines&b,int id){int r=a.size(),s=b.size(),n=r+s;auto l=join(a,b);int qmix=3*(choose2(r)*choose2(s)+choose3(r)*s+r*choose3(s));auto pa=pairs(n);vector<int>da=dbl(a),db=dbl(b);long long totals[50]={},m12[50]={};long long sumvalid=0;int valid=0,mn=1000000,mx=0;Stripes st(a,b);vector<char>v(2401);for(int x:st.t)v[x]=1;
 for(int t=0;t<2401;t++){auto ll=join(a,translated(b,t));vector<int>d=dbl(ll);int same=0;
  // Shared line indices: they collide in every ordinary projection iff same point.
  for(int i=0;i<n;i++){int hits[2401]={};for(int p=0;p<(int)pa.size();p++)if(pa[p].first==i||pa[p].second==i)same+=hits[d[p]]++;}
  // For mixed-mixed only, shared-index collisions counted likewise.
  int same12=0;for(int i=0;i<n;i++){int hits[2401]={};for(int p=0;p<(int)pa.size();p++)if(pa[p].first<r&&pa[p].second>=r&&(pa[p].first==i||pa[p].second==i))same12+=hits[d[p]]++;}
  int e=0;for(int m:J){int h[3][49]={};for(int p=0;p<(int)pa.size();p++){auto [i,j]=pa[p];int c=j<r?0:i>=r?1:2;++h[c][pointval[d[p]][m]];}int a0=0,a1=0;for(int c=0;c<49;c++){int x=h[0][c],y=h[1][c],z=h[2][c];a0+=x*y+x*z+y*z+choose2(z);a1+=choose2(z);}assert(a0>=same&&a1>=same12);totals[m]+=a0-same;m12[m]+=a1-same12;e+=a0-same;}
  if(v[t]){assert(!same);++valid;sumvalid+=e;mn=min(mn,e);mx=max(mx,e);}
 }
 for(int m:J){assert(totals[m]==49LL*qmix);assert(m12[m]==98LL*choose2(r)*choose2(s));}
 assert(valid==(int)st.t.size());cout<<"ENERGY "<<id<<" r="<<r<<" s="<<s<<" mixed_quartet_pairings="<<qmix<<" per_dir_sum="<<49LL*qmix<<" d12_per_dir_sum="<<98LL*choose2(r)*choose2(s)<<" valid="<<valid<<" bound="<<st.upper<<" valid_Emin="<<mn<<" valid_Emax="<<mx<<" valid_Esum="<<sumvalid<<endl;
}

void ray_identity(const Lines&a,const Lines&b,int t){
 auto bb=translated(b,t);
 for(int m:J){int hit12[49]={};for(auto [i,c]:a)for(auto [j,d]:bb)hit12[pointval[hit(i,c,j,d)][m]]=1;
  for(int z=0;z<49;z++){
   bool exists=false;for(auto aa:a){int P=hit(m,z,aa.first,aa.second);for(auto [j,d]:b)exists|=sub(pointval[P][j],d)==pointval[t][j];}
   assert(exists==bool(hit12[z]));
  }
 }
}
struct Search{long long in=0,empty[4]={},hall[4]={},prop[4]={},pass[4]={},attempt[4]={},essential[4]={},holes[4]={},large[4]={};int maxdepth=0;bool gotrest=false,gotess=false;};
void anchorsearch(State s,const vector<int>&R,Search&t,int depth=0,int limit=2){++t.attempt[depth];RHStats x;bool raw=rhraw(s,R,x,false);if(!raw){t.empty[depth]+=x.empty;t.hall[depth]+=x.hall;t.essential[depth]+=x.mixessential;t.holes[depth]+=x.forced3;t.large[depth]+=x.large;if(x.mixessential&&!t.gotess){t.gotess=true;RHStats st;rhraw(s,R,st,true);}return;}MatchStats ms{};if(!allmatch(s,R,ms,true)){++t.prop[depth];return;}++t.pass[depth];t.maxdepth=max(t.maxdepth,depth);if(depth==limit){if(!t.gotrest){t.gotrest=true;show_state("ANCHOR_REST",s);}return;}
 int j=fixedfirst(s);for(U dm=s.dom[j];dm;dm&=dm-1){State w=s;assert(addline(w,j,low(dm),R));anchorsearch(w,R,t,depth+1,limit);}
}
void searchprint(const Search&t,int limit){for(int k=0;k<=limit;k++)cout<<" k"<<k<<"="<<t.attempt[k]<<","<<t.empty[k]<<","<<t.hall[k]<<","<<t.prop[k]<<","<<t.pass[k]<<","<<t.essential[k]<<","<<t.holes[k]<<","<<t.large[k];cout<<endl;}
// Complete class: one variable internal offset of family 2 and all relative translations.
void shapeclass(const Lines&a,Lines b,int id,const vector<int>&R,bool vary,int limit){Search h;int count=0,internalbad=0;long long shifts=0,valid=0,bound=0;map<int,int> allowable;bool got=false;int old=b.back().second;set<pair<int,int>> pairs_full;for(int e=0;e<49;e++){if(!vary&&e!=old)continue;b.back().second=e;if(!distinct(dbl(b))){++internalbad;continue;}++count;Stripes ss(a,b);bound+=ss.upper;vector<char>v(2401);for(int t:ss.t)v[t]=1;shifts+=2401;valid+=ss.t.size();allowable[ss.t.size()]++;for(int t=0;t<2401;t++){Lines ll=join(a,translated(b,t));
 // Direct incidence of all physical 49-point lines, independent of the stripe formula.
 assert(no_triple_direct(ll)==bool(v[t]));if(!v[t])continue;
 pairs_full.emplace(e,t);ray_identity(a,b,t);State w;assert(make_state(ll,R,w));if(!got){got=true;cout<<"CLASS_VALID "<<id<<" vary="<<vary<<" internal="<<e<<" shift="<<t;showlines(ll);cout<<endl;}long long prev=h.pass[0],prev1=h.pass[1];anchorsearch(w,R,h,0,limit);if(vary){Proj p=projection(ll);cout<<"TRANSLATE "<<id<<" internal="<<e<<" shift="<<t<<" E12="<<p.energy12<<" Emix="<<p.mixed<<" Eall="<<p.allE<<" essential="<<p.essential<<" minDom="<<p.minDom<<" AH="<<(h.pass[0]>prev)<<" AH1="<<(h.pass[1]>prev1)<<endl;}}}
 cout<<"CLASS "<<id<<" varying="<<vary<<" internal_good="<<count<<" internal_bad="<<internalbad<<" shifts="<<shifts<<" valid="<<valid<<" moment_upper_sum="<<bound<<" distribution";for(auto [k,v]:allowable)cout<<" "<<k<<":"<<v;searchprint(h,limit);
 if(vary){int ml=b.back().first;Lines bp=b;bp.pop_back();Stripes tt(a,bp);set<pair<int,int>> pairs_short;for(int t:tt.t){State w;assert(make_state(join(a,translated(bp,t)),R,w));for(U d=w.dom[ml];d;d&=d-1)pairs_short.emplace(sub(low(d),pointval[t][ml]),t);}assert(pairs_short==pairs_full);cout<<"SHORT_CLASS "<<id<<" partial_grid="<<tt.grid<<" partial_valid="<<tt.t.size()<<" moment_upper="<<tt.upper<<" final_pairs="<<pairs_short.size()<<endl;}
}

struct TransK{long long sources=0,shifts=0,valid=0,momentupper=0,rawempty=0,rawhall=0,prop=0,atkeys=0;KT kt;};
map<pair<int,int>,TransK> transkeys;
void translated_keys(const State &w,const vector<int>&R,int b){
 Lines ll=aslines(w),a=split(ll,1),bb=split(ll,2),anchors;for(auto u:ll)if(!kind[u.first])anchors.push_back(u);
 cout<<"KEY_SOURCE b="<<b<<" r="<<a.size();showlines(ll);cout<<" R";for(int m:R)cout<<" "<<m;cout<<endl;auto &h=transkeys[{b,(int)a.size()}];++h.sources;Stripes st(join(a,anchors),bb);h.shifts+=2401;h.valid+=st.t.size();h.momentupper+=st.upper;assert(find(st.t.begin(),st.t.end(),0)!=st.t.end());
 vector<char> v(2401);for(int t:st.t)v[t]=1;
 for(int t=0;t<2401;t++){auto l=join(join(a,translated(bb,t)),anchors);assert(no_triple_direct(l)==bool(v[t]));if(!v[t])continue;State z;assert(make_state(l,R,z));RHStats rt;if(!rhraw(z,R,rt)){h.rawempty+=rt.empty;h.rawhall+=rt.hall;continue;}MatchStats ms{};if(!allmatch(z,R,ms,true)){++h.prop;continue;}++h.atkeys;long long prev=h.kt.remain;keycheck(z,R,b,h.kt);if(h.kt.remain>prev){cout<<"TRANSLATED_KEY_REST b="<<b<<" shift="<<t;showlines(l);cout<<endl;}}
}
void transprint(){for(auto &[k,h]:transkeys){auto [b,r]=k;cout<<"TRANSLATED_KEYS b="<<b<<" r="<<r<<" sources="<<h.sources<<" shifts="<<h.shifts<<" valid="<<h.valid<<" moment_upper_sum="<<h.momentupper<<" rawempty="<<h.rawempty<<" rawhall="<<h.rawhall<<" prop="<<h.prop<<" atkeys="<<h.atkeys<<endl;ktprint(h.kt);assert(h.valid==h.rawempty+h.rawhall+h.prop+h.atkeys);}}
struct Old {long long seeds=0,npaths=0,checks=0,ess=0;long long emin=LLONG_MAX,emax=0,minT=LLONG_MAX,maxT=0,tsum=0,uppersum=0;KT kt;long long strongNodes[5]={},strongPass[5]={};};
void oldtest(){auto hs=hidden();ifstream f("roots.txt");string l;map<int,Old> agg;while(getline(f,l)){int id=stoi(l);auto H=hs[id].first,R=all_for(H),bd=bdir_for(H);auto a=lines(l);State s;assert(make_state(a,R,s));mt19937 gen(20261230+id);for(int b:{11,12}){Old&h=agg[b];for(int k=0;k<24;k++){State z=s;bool ok=true;while(z.n<b){int j=-1;for(int i:bd)if(z.dom[i]&&(j<0||pc(z.dom[i])<pc(z.dom[j])))j=i;if(j<0){ok=false;break;}U v=z.dom[j];int u=gen()%pc(v);while(u--)v&=v-1;assert(addline(z,j,low(v),R));if(!nonempty_state(z,R)){ok=false;break;}}if(!ok){k--;continue;}++h.seeds;Lines ll=aslines(z);auto p=projection(ll);h.emin=min(h.emin,p.mixed);h.emax=max(h.emax,p.mixed);ray_identity(split(ll,1),split(ll,2),0);Stripes t(split(ll,1),split(ll,2));assert(find(t.t.begin(),t.t.end(),0)!=t.t.end());h.minT=min(h.minT,(long long)t.t.size());h.maxT=max(h.maxT,(long long)t.t.size());h.tsum+=t.t.size();h.uppersum+=t.upper;MatchStats ms{};if(!allmatch(z,R,ms,true))continue;
 function<void(State)>strong=[&](State w){int k=w.n-b;++h.strongPass[k];if(w.n==15)return;int j=fixedfirst(w);for(U d=w.dom[j];d;d&=d-1){++h.strongNodes[k+1];State v=w;assert(addline(v,j,low(d),R));if(!nonempty_state(v,R))continue;MatchStats ms{};if(!allmatch(v,R,ms,true))continue;strong(v);}};strong(z);
 function<void(State)>rec=[&](State w){if(w.n==15){++h.npaths;keycheck(w,R,b,h.kt);translated_keys(w,R,b);return;}int j=fixedfirst(w);for(U dm=w.dom[j];dm;dm&=dm-1){State v=w;assert(addline(v,j,low(dm),R));if(!nonempty_state(v,R))continue;bool good=true;for(int i=b;i<v.n;i++){if(!support_at(v,i,R)){++h.checks;State raw=rawstate(v,R);if(nonempty_state(raw,R)&&!matching(quick(raw,R,i).ds)&&matching(nomix(raw,R,i).ds))++h.ess;good=false;break;}}if(good)rec(v);}};rec(z);
 }}}
 for(auto &[b,h]:agg){cout<<"OLD b="<<b<<" seeds="<<h.seeds<<" E_mixed_min="<<h.emin<<" E_mixed_max="<<h.emax<<" valid_shift_min="<<h.minT<<" valid_shift_max="<<h.maxT<<" valid_shift_sum="<<h.tsum<<" moment_upper_sum="<<h.uppersum<<" old_paths="<<h.npaths<<" failing_matching="<<h.checks<<" raw_mixed_essential="<<h.ess<<endl;ktprint(h.kt);cout<<"STRONG b="<<b;for(int k=0;k<=15-b;k++)cout<<" k"<<k<<"="<<h.strongNodes[k]<<","<<h.strongPass[k];cout<<endl;assert(!h.strongPass[15-b]);assert(h.seeds==216);assert(h.npaths==(b==11?24:5));assert(!h.kt.remain);assert(h.kt.common==(b==11?149:37));}transprint();}
int main(int argc,char**argv){init2();auto hs=hidden();if(argc>1&&string(argv[1])=="old"){oldtest();return 0;}ifstream f("found.txt");string l;while(getline(f,l)){if(l.rfind("COMPLETE ",0)!=0)continue;int id=stoi(l.substr(9));auto ll=lines(l);auto H=hs[id].first,R=all_for(H);auto a=split(ll,1),b=split(ll,2);assert(a.size()+b.size()==14);verify_energy(a,b,id);shapeclass(a,b,id,R,false,2);if(id==0||id==2)shapeclass(a,b,id,R,true,2);}return 0;}
