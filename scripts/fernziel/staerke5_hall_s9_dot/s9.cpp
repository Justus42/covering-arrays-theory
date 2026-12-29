#include <algorithm>
#include <array>
#include <cassert>
#include <chrono>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <iostream>
#include <map>
#include <memory>
#include <numeric>
#include <vector>
#include <set>
#include <fstream>
#include <sstream>
#include <omp.h>
#ifdef __AVX2__
#include <immintrin.h>
#endif
using namespace std;
constexpr int s=9,q=81,MAX=1120,PAD=1120;
using u8=uint8_t; using A2=array<int,2>; using Off=array<A2,10>; using Row7=array<u8,5>;using Space=array<Row7,2>;
u8 ad9[s][s],mu9[s][s],ne9[s],iv9[s],ad[q][q],mu[q][q],ne[q],iv[q],enc[s],decode9[256];
struct alignas(32) Tab {u8 rr[32],ri[32],ir[32],ii[32];};Tab tables[q];
int add9(int a,int b){return ad9[a][b];} int mul9(int a,int b){return mu9[a][b];} int sub9(int a,int b){return ad9[a][ne9[b]];} int sub(int a,int b){return ad[a][ne[b]];}
void init(){for(int a=0;a<s;a++)for(int b=0;b<s;b++){int A=a%3,B=a/3,C=b%3,D=b/3;ad9[a][b]=(A+C)%3+3*((B+D)%3);mu9[a][b]=(A*C+2*B*D)%3+3*((A*D+B*C)%3);}for(int a=0;a<s;a++)for(int b=0;b<s;b++){if(ad9[a][b]==0)ne9[a]=b;if(mu9[a][b]==1)iv9[a]=b;}
 for(int a=0;a<q;a++)for(int b=0;b<q;b++){int A=a%s,B=a/s,C=b%s,D=b/s;ad[a][b]=ad9[A][C]+s*ad9[B][D];mu[a][b]=ad9[mu9[A][C]][mu9[4][mu9[B][D]]]+s*ad9[mu9[A][D]][mu9[B][C]];}
 for(int a=0;a<q;a++)for(int b=0;b<q;b++){if(ad[a][b]==0)ne[a]=b;if(mu[a][b]==1)iv[a]=b;}
 for(int a=1;a<q;a++)assert(mu[a][iv[a]]==1);for(int a=0;a<s;a++){enc[a]=(a%3)|((a/3)<<4);decode9[enc[a]]=a;}
 for(int c=0;c<q;c++)for(int a=0;a<s;a++){int i=(a%3)|((a/3)<<2);int r=mu[c][a],j=mu[c][a*s];for(int k:{i,i+16}){tables[c].rr[k]=enc[r%s];tables[c].ri[k]=enc[r/s];tables[c].ir[k]=enc[j%s];tables[c].ii[k]=enc[j/s];}}
}
A2 ell(int t){return t==9?A2{1,0}:A2{ne9[t],1};}
int label(A2 e){return e[1]==0?9:mu9[ne9[e[0]]][iv9[e[1]]];}
int det(A2 a,A2 b){return sub9(mu9[a[0]][b[1]],mu9[a[1]][b[0]]);}
struct Transform{int to[10],scale[10];};vector<Transform>group,stab;
void initgroup(){set<array<int,20>>seen;for(int g=1;g<q;g++)for(int conj=0;conj<2;conj++){
 auto imap=[&](int z){int v=mu[iv[g]][z];if(conj)v=v%s+s*ne9[v/s];return v;};Transform T{};array<int,20>key{};for(int t=0;t<10;t++){auto l=ell(t);auto f=[&](int z){z=imap(z);return ad9[mu9[l[0]][z%s]][mu9[l[1]][z/s]];};A2 e{f(1),f(s)};T.to[t]=label(e);T.scale[t]=e[1]?iv9[e[1]]:iv9[e[0]];}
 int v=iv9[T.scale[0]];for(int t=0;t<10;t++){T.scale[t]=mu9[T.scale[t]][v];key[2*t]=T.to[t];key[2*t+1]=T.scale[t];}if(seen.insert(key).second)group.push_back(T);
 }assert(group.size()==20);}
vector<int>L={0,1,2,3,4,5,6};int mask7;
void normalize(Off &A,const vector<int>&L){auto a=ell(L[0]),b=ell(L[1]);int f=iv9[det(a,b)];for(int c=0;c<2;c++){int x=mu9[f][sub9(mu9[b[1]][A[L[0]][c]],mu9[a[1]][A[L[1]][c]])],y=mu9[f][sub9(mu9[a[0]][A[L[1]][c]],mu9[b[0]][A[L[0]][c]])];for(int t:L){auto l=ell(t);A[t][c]=sub9(A[t][c],ad9[mu9[l[0]][x]][mu9[l[1]][y]]);}}}
Space rref(Space Z){int r=0;for(int j=0;j<5&&r<2;j++){int k=r;while(k<2&&!Z[k][j])k++;if(k==2)continue;swap(Z[r],Z[k]);int f=iv9[Z[r][j]];for(int h=j;h<5;h++)Z[r][h]=mu9[Z[r][h]][f];for(int k=0;k<2;k++)if(k!=r){int f=Z[k][j];for(int h=j;h<5;h++)Z[k][h]=sub9(Z[k][h],mu9[f][Z[r][h]]);}r++;}return Z;}
Off lift(Space Z){Off A{};for(int j=0;j<5;j++)for(int i=0;i<2;i++)A[L[j+2]][i]=Z[i][j];return A;}
Space project(Off A){normalize(A,L);Space Z{};for(int j=0;j<5;j++)for(int i=0;i<2;i++)Z[i][j]=A[L[j+2]][i];return rref(Z);}
Off transformed(const Off&A,const Transform&T){Off B{};for(int t:L)for(int c=0;c<2;c++)B[T.to[t]][c]=mu9[A[t][c]][T.scale[t]];return B;}
struct Triple{int x,y,z,c0,c1,c2;};vector<Triple>trips;
void inittrips(){for(int i=0;i<10;i++)for(int j=i+1;j<10;j++)for(int k=j+1;k<10;k++){auto a=ell(i),b=ell(j),c=ell(k);trips.push_back({i,j,k,det(b,c),det(c,a),det(a,b)});}}
bool iscap(Off&A,int mask){for(auto t:trips)if((mask>>t.x&1)&&(mask>>t.y&1)&&(mask>>t.z&1)){bool zero=true;for(int i=0;i<2;i++)if(ad9[ad9[mu9[t.c0][A[t.x][i]]][mu9[t.c1][A[t.y][i]]]][mu9[t.c2][A[t.z][i]]]){zero=false;break;}if(zero)return false;}return true;}
bool plane8(Off&A,int mask){ // called with eight points, rank all offsets after anchor normalization <=1
 vector<int> ts;for(int i=0;i<10;i++)if(mask>>i&1)ts.push_back(i);assert(ts.size()==8);Off B=A;normalize(B,ts);A2 w{};for(int i:ts){if(w[0]||w[1]){if(det(w,B[i]))return false;}else w=B[i];}return true;}
struct Task{Space z;int rk;};vector<Task>tasks;
void enumerate(){long long raw[3]={},caps[3]={},rep[3]={},bs[3]={};mask7=0;for(int t:L)mask7|=1<<t;for(auto&T:group){int m=0;for(int t:L)m|=1<<T.to[t];if(m==mask7)stab.push_back(T);}auto consider=[&](Space S,int r){raw[r]++;Off A=lift(S);if(!iscap(A,mask7))return;caps[r]++;set<Space>Z;for(auto&T:stab)Z.insert(project(transformed(A,T)));if(*Z.begin()!=S)return;rep[r]++;bs[r]+=Z.size();tasks.push_back({S,r});};for(int i=0;i<5;i++){int nn=1;for(int a=i+1;a<5;a++)nn*=9;for(int v=0;v<nn;v++){Space S{};S[0][i]=1;int z=v;for(int a=i+1;a<5;a++){S[0][a]=z%9;z/=9;}consider(S,1);}}
 for(int i=0;i<5;i++)for(int j=i+1;j<5;j++){vector<pair<int,int>>free;for(int a=i+1;a<5;a++)if(a!=j)free.push_back({0,a});for(int a=j+1;a<5;a++)free.push_back({1,a});int nn=1;for(auto x:free)nn*=9;for(int v=0;v<nn;v++){Space S{};S[0][i]=S[1][j]=1;int z=v;for(auto[c,a]:free){S[c][a]=z%9;z/=9;}consider(S,2);}}
 for(int r:{1,2}){assert(bs[r]==caps[r]);cout<<"ENUM mask="<<mask7<<" stab="<<stab.size()<<" r="<<r<<" raw="<<raw[r]<<" caps="<<caps[r]<<" reps="<<rep[r]<<" sum="<<bs[r]<<"\n";}cout.flush();}
vector<int> coset(int t,A2 a){vector<int>ids;for(int X=0;X<s;X++)for(int Y=0;Y<s;Y++){int x,y;if(t==s){x=a[0]+s*X;y=a[1]+s*Y;}else{x=X+s*ad9[mu9[t][X]][a[0]];y=Y+s*ad9[mu9[t][Y]][a[1]];}ids.push_back(x*q+y);}return ids;}
vector<int> eligible(Off A,int mask){u8 cnt[q*q]={};int b=__builtin_popcount((unsigned)mask);for(int t=0;t<10;t++)if(mask>>t&1)for(int j:coset(t,A[t]))cnt[j]++;vector<int>ids;for(int j=0;j<q*q;j++)if(cnt[j]==1)ids.push_back(j);assert(ids.size()==b*(q-b+1));return ids;}
struct alignas(32) Row{u8 re[PAD],im[PAD];int val(int j)const{return decode9[re[j]]+s*decode9[im[j]];}void set(int j,int v){re[j]=enc[v%s];im[j]=enc[v/s];}};
#ifdef __AVX2__
inline __m256i reduce9(__m256i v){auto hi=_mm256_and_si256(v,_mm256_set1_epi8(0x70));auto lo=_mm256_and_si256(v,_mm256_set1_epi8(15));v=_mm256_sub_epi8(v,_mm256_and_si256(_mm256_cmpgt_epi8(lo,_mm256_set1_epi8(2)),_mm256_set1_epi8(3)));return _mm256_sub_epi8(v,_mm256_and_si256(_mm256_cmpgt_epi8(hi,_mm256_set1_epi8(32)),_mm256_set1_epi8(48)));}
inline __m256i idx(__m256i t){return _mm256_or_si256(_mm256_and_si256(t,_mm256_set1_epi8(3)),_mm256_and_si256(_mm256_srli_epi16(t,2),_mm256_set1_epi8(12)));}
template<class R> inline void submul(R&a,const R&b,int c,int start,int stop){const Tab&T=tables[c];auto rr=_mm256_load_si256((__m256i*)T.rr),ri=_mm256_load_si256((__m256i*)T.ri),ir=_mm256_load_si256((__m256i*)T.ir),ii=_mm256_load_si256((__m256i*)T.ii);for(int j=start;j<stop;j+=32){auto br=idx(_mm256_load_si256((__m256i*)(b.re+j))),bi=idx(_mm256_load_si256((__m256i*)(b.im+j)));auto x=reduce9(_mm256_add_epi8(_mm256_shuffle_epi8(rr,br),_mm256_shuffle_epi8(ir,bi))),y=reduce9(_mm256_add_epi8(_mm256_shuffle_epi8(ri,br),_mm256_shuffle_epi8(ii,bi)));auto ar=_mm256_load_si256((__m256i*)(a.re+j)),ai=_mm256_load_si256((__m256i*)(a.im+j));ar=reduce9(_mm256_add_epi8(ar,_mm256_sub_epi8(_mm256_set1_epi8(0x33),x)));ai=reduce9(_mm256_add_epi8(ai,_mm256_sub_epi8(_mm256_set1_epi8(0x33),y)));_mm256_store_si256((__m256i*)(a.re+j),ar);_mm256_store_si256((__m256i*)(a.im+j),ai);}}
#else
template<class R> inline void submul(R&a,const R&b,int c,int start,int stop){for(int j=start;j<stop;j++)a.set(j,sub(a.val(j),mu[c][b.val(j)]));}
#endif
struct Eval{int D,C;vector<Row>rows;Eval(int D_):D(D_){vector<A2>mons;for(int i=0;i<D;i++)for(int j=0;i+j<D;j++)mons.push_back({i,j});C=mons.size()+D-20+1;rows.resize(q*q);for(int x=0;x<q;x++)for(int y=0;y<q;y++){int xp[40],yp[40];xp[0]=yp[0]=1;for(int k=1;k<=D;k++){xp[k]=mu[xp[k-1]][x];yp[k]=mu[yp[k-1]][y];}int b=sub(mu[xp[s]][y],mu[x][yp[s]]);b=mu[b][b];Row &r=rows[x*q+y];int j=0;for(auto [i,k]:mons)r.set(j++,mu[xp[i]][yp[k]]);for(int i=0;i<=D-20;i++)r.set(j++,mu[b][mu[xp[i]][yp[D-20-i]]]);assert(j==C);}}};
// Rank only or rank and augmented elimination; identity placed at 32-aligned offset.
struct Elim{int C,n,off,rank;vector<Row> a;vector<int> piv;Elim(const Eval&E,const vector<int>&ids,bool aug,int target=10000):C(E.C),n(ids.size()),off((C+31)/32*32),rank(0),a(n){int stop=aug?((off+n+31)/32*32):off;assert(stop<=PAD);vector<int> perm(n);iota(perm.begin(),perm.end(),0);for(int i=0;i<n;i++){a[i]=E.rows[ids[i]];if(aug)a[i].set(off+i,1);}for(int j=0;j<C&&rank<n;j++){int k=rank;while(k<n&&!a[perm[k]].val(j))k++;if(k==n)continue;swap(perm[rank],perm[k]);Row&p=a[perm[rank]];int f=iv[p.val(j)];for(int i=rank+1;i<n;i++){Row&v=a[perm[i]];int c=mu[f][v.val(j)];if(c)submul(v,p,c,j/32*32,stop);}piv.push_back(j);rank++;if(rank>=target)break;}if(aug){vector<Row>z(n);for(int i=0;i<n;i++)z[i]=a[perm[i]];a.swap(z);}}
};
string show(Space z){string out;for(int i=0;i<2;i++){if(i)out+=' ';for(int x:z[i])out+='0'+x;}return out;}
struct alignas(32) Small{u8 re[128]{},im[128]{};int val(int j)const{return decode9[re[j]]+s*decode9[im[j]];}void set(int j,int v){re[j]=enc[v%s];im[j]=enc[v/s];}};
inline void addmul(Small&a,const Small&b,int c,int stop){submul(a,b,ne[c],0,stop);}
// Independently compute right nullspace from the echelon product.
vector<Small> kernel(Elim&R){int e=R.C-R.rank,stop=(e+31)/32*32;assert(e<=128);vector<Small>K(R.C);vector<bool>isp(R.C);for(int j:R.piv)isp[j]=true;int k=0;for(int j=0;j<R.C;j++)if(!isp[j])K[j].set(k++,1);for(int i=R.rank-1;i>=0;i--){int j=R.piv[i],f=iv[R.a[i].val(j)];for(int c=j+1;c<R.C;c++){int v=mu[f][R.a[i].val(c)];if(v)submul(K[j],K[c],v,0,stop);}}return K;}
struct LazyEval{int D,e,stop;vector<Small> coeff;vector<vector<Small>> cx;bool done[q]={};vector<Small> vals;bool valid[q*q]={};int pw[q][40];LazyEval(const Eval&E,const vector<Small>&K,int e_):D(E.D),e(e_),stop((e+31)/32*32),coeff((D+1)*(D+1)),cx(q),vals(q*q){int j=0;for(int x=0;x<=D;x++)for(int y=0;x+y<D;y++)coeff[x*(D+1)+y]=K[j++];for(int i=0;i<=D-20;i++){int j0=D-20-i;for(auto [a,b]:vector<A2>{{18,2},{10,10},{2,18}})addmul(coeff[(a+i)*(D+1)+b+j0],K[j],1,stop);j++;}assert(j==E.C);for(int x=0;x<q;x++){pw[x][0]=1;for(int i=1;i<=D;i++)pw[x][i]=mu[pw[x][i-1]][x];}}
 const Small& get(int id){if(valid[id])return vals[id];valid[id]=true;int x=id/q,y=id%q;if(!done[x]){done[x]=true;cx[x].resize(D+1);for(int j=0;j<=D;j++)for(int i=0;i+j<=D;i++)if(pw[x][i])addmul(cx[x][j],coeff[i*(D+1)+j],pw[x][i],stop);}for(int j=0;j<=D;j++)if(pw[y][j])addmul(vals[id],cx[x][j],pw[y][j],stop);return vals[id];}
};
// Row rank in e-dimensional evaluation vector, with early exit.
struct SR{int e,stop,rk=0;vector<Small>B;vector<u8>piv;SR(int e):e(e),stop((e+31)/32*32),B(e),piv(e){}void add(const Small&x){Small a=x;for(int j=0;j<e;j++)if(int v=a.val(j)){if(!piv[j]){piv[j]=iv[v];B[j]=a;rk++;return;}submul(a,B[j],mu[v][piv[j]],j/32*32,stop);}}};
int deletion_gain(const Elim&R,const vector<int>&ix){int d=ix.size();SR g(d);for(int i=R.rank;i<R.n&&g.rk<d;i++){Small a;for(int j=0;j<d;j++)a.set(j,R.a[i].val(R.off+ix[j]));g.add(a);}return g.rk;}
struct Stats{long long tests=0,fallback=0,passed=0,cap=0,plane=0;};
vector<A2> extensions(int t,const Task&T,Off A,const vector<int>&ids,const Eval&E,Elim&R,int h,Stats&st){int b=8,k=E.D-2*(s+1+h),target=E.C-(k+1)*(k+2)/2+b*(s-1+h-b+2)+1;assert(target<=E.C);int m=mask7|(1<<t);int idix[q*q];fill(idix,idix+q*q,-1);for(int i=0;i<(int)ids.size();i++)idix[ids[i]]=i;int e=R.C-R.rank;vector<A2>out;vector<Small>K;unique_ptr<LazyEval> LE;if(e<=128){K=kernel(R);LE=make_unique<LazyEval>(E,K,e);}for(int a=0;a<s;a++)for(int b=0;b<s;b++){if(T.rk==1&&(a||b!=1))continue; // rank-one cap: fix independent new offset (0,1); all collinear extensions have 8 coplanar
 A[t]={a,b};if(!iscap(A,m))continue;st.cap++;if(plane8(A,m)){st.plane++;continue;}st.tests++;auto pts=coset(t,A[t]);vector<int>ix;for(int id:pts)if(idix[id]>=0)ix.push_back(idix[id]);assert(ix.size()==7);int del=ix.size()-deletion_gain(R,ix);int goal=target-R.rank+del;bool excluded=goal<=0;
 if(!excluded&&LE&&goal<=e){SR B(e);for(int id:pts)if(idix[id]<0){B.add(LE->get(id));if(B.rk>=goal){excluded=true;break;}}}
 if(excluded)continue;st.fallback++;auto es=eligible(A,m);Elim E8(E,es,false,target);if(E8.rank>=target)continue;out.push_back({a,b});st.passed++;
 }return out;}
int main(int argc,char**argv){init();initgroup();inittrips();enumerate();int N=argc>1?atoi(argv[1]):1000, threads=argc>2?atoi(argv[2]):8, start=argc>3?atoi(argv[3]):0;Eval E(31);int end=min((int)tasks.size(),start+N);vector<string>out(end-start);vector<Stats>stats(end-start);vector<int>rk(end-start);double t=omp_get_wtime();
#pragma omp parallel for schedule(dynamic,4) num_threads(threads)
for(int i=start;i<end;i++){auto&T=tasks[i];Off A=lift(T.z);auto ids=eligible(A,mask7);Elim R(E,ids,true);rk[i-start]=R.rank; // h1 at D=31, k=9, 28 allowed nonzeros => rank >=482 excludes.
 int target1=E.C-55+28+1;ostringstream o;if(R.rank<target1)o<<"DH7 "<<i<<" "<<show(T.z)<<" rank="<<R.rank<<"\n";
 auto ex=extensions(7,T,A,ids,E,R,2,stats[i-start]);if(ex.size()){o<<"HH8 "<<i<<" "<<show(T.z)<<" rank7="<<R.rank<<" ext=";for(auto v:ex)o<<v[0]<<v[1]<<",";o<<"\n";}out[i-start]=o.str();}
long long tested=0,fallback=0,passed=0,cap=0,plane=0;map<int,int>hist;for(int i=start;i<end;i++){auto st=stats[i-start];tested+=st.tests;fallback+=st.fallback;passed+=st.passed;cap+=st.cap;plane+=st.plane;hist[rk[i-start]]++;cout<<out[i-start];}cout<<"TOTAL begin="<<start<<" end="<<end<<" caps8="<<cap<<" plane8="<<plane<<" tested8="<<tested<<" fallback="<<fallback<<" pass="<<passed<<" rank7=";for(auto[a,b]:hist)cout<<a<<":"<<b<<",";cout<<"\n";cerr<<"time "<<omp_get_wtime()-t<<"\n";return 0;}
