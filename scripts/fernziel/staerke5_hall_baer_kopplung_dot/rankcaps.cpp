#include <algorithm>
#include <array>
#include <cassert>
#include <chrono>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <fstream>
#ifdef __AVX2__
#include <immintrin.h>
#endif
#include <iostream>
#include <numeric>
#include <omp.h>
#include <set>
#include <string>
#include <vector>
using namespace std;
constexpr int p=7,N=3,q=49,MAXR=8,MAXC=352,PAD=352;
uint8_t addf[q][q],mulf[q][q],negf[q],invf[q];int iv[p];
int mod(int x){x%=p;return x<0?x+p:x;}
void init(){for(int a=0;a<q;a++)for(int b=0;b<q;b++){int A=a%p,B=a/p,C=b%p,D=b/p;addf[a][b]=mod(A+C)+p*mod(B+D);mulf[a][b]=mod(A*C+N*B*D)+p*mod(A*D+B*C);}for(int a=0;a<q;a++)for(int b=0;b<q;b++){if(addf[a][b]==0)negf[a]=b;if(mulf[a][b]==1)invf[a]=b;}for(int a=1;a<p;a++)iv[a]=invf[a];}
// directions t=0,...,6 for ell=(-t,1), t=7 for ell=(1,0)
array<int,2> ell(int t){return t==p?array<int,2>{1,0}:array<int,2>{mod(-t),1};}
int label(array<int,2>l){return l[1]==0?p:mod(-l[0]*iv[l[1]]);}
using Vec=array<uint8_t,6>; using Space=array<Vec,2>;using Off=array<array<int,2>,8>;
struct Transform{int to[8],scale[8];};vector<Transform> group;
void initgroup(){// all multiplication and conjugation actions on coordinate field.
 set<array<int,16>>seen;for(int g=1;g<q;g++)for(int conj=0;conj<2;conj++){
  // inverse of z'=g z or g conjugate(z): ell'(z')=ell(z)
  auto invmap=[&](int z){int v=mulf[invf[g]][z];if(conj)v=v%p+p*mod(-v/p);return v;};
  Transform T{};array<int,16> key{};
  for(int t=0;t<8;t++){auto l=ell(t);auto f=[&](int z){z=invmap(z);return mod(l[0]*(z%p)+l[1]*(z/p));};array<int,2> newl{f(1),f(p)};int s=label(newl);int scale=newl[1]?iv[newl[1]]:iv[newl[0]];T.to[t]=s;T.scale[t]=scale;key[2*t]=s;key[2*t+1]=scale;}
  // central real scaling acts trivially on subspace. normalize scale for first direction.
  int s0=iv[T.scale[0]];for(int t=0;t<8;t++){T.scale[t]=mod(T.scale[t]*s0);key[2*t+1]=T.scale[t];}
  if(seen.insert(key).second)group.push_back(T);
 }
 assert(group.size()==16);
}
void normalize(Off &A,const vector<int>&L){auto a=ell(L[0]),b=ell(L[1]);int det=mod(a[0]*b[1]-a[1]*b[0]);assert(det);for(int c=0;c<2;c++){int x=mod((b[1]*A[L[0]][c]-a[1]*A[L[1]][c])*iv[det]),y=mod((-b[0]*A[L[0]][c]+a[0]*A[L[1]][c])*iv[det]);for(int t:L){auto l=ell(t);A[t][c]=mod(A[t][c]-l[0]*x-l[1]*y);}}}
Space rref(Space A,int d){int r=0;for(int j=0;j<d&&r<2;j++){int k=r;while(k<2&&!A[k][j])k++;if(k==2)continue;swap(A[r],A[k]);int f=iv[A[r][j]];for(int h=0;h<d;h++)A[r][h]=mod(A[r][h]*f);for(int k2=0;k2<2;k2++)if(k2!=r){int f2=A[k2][j];for(int h=0;h<d;h++)A[k2][h]=mod(A[k2][h]-f2*A[r][h]);}r++;}assert(r==2);return A;}
Off lift(const Space&A,const vector<int>&L){Off z{};for(int i=2;i<(int)L.size();i++){z[L[i]][0]=A[0][i-2];z[L[i]][1]=A[1][i-2];}return z;}
Space quotient(Off A,const vector<int>&L){normalize(A,L);Space s{};for(int i=2;i<(int)L.size();i++)for(int c=0;c<2;c++)s[c][i-2]=A[L[i]][c];return rref(s,L.size()-2);}
vector<vector<int>> orbitmasks(int h){int r=6+h;set<int>seen;vector<vector<int>>out;for(int mask=0;mask<256;mask++)if(__builtin_popcount((unsigned)mask)==r&&!seen.count(mask)){vector<int>L;for(int i=0;i<8;i++)if(mask>>i&1)L.push_back(i);out.push_back(L);for(auto&T:group){int m=0;for(int t:L)m|=1<<T.to[t];seen.insert(m);}}return out;}
struct Task{int h,mask,id;vector<int>L;Space A;};
// triple cap test using offset residual
bool iscap(const Off&A,const vector<int>&L){for(int i=0;i<(int)L.size();i++)for(int j=i+1;j<(int)L.size();j++)for(int k=j+1;k<(int)L.size();k++){int x=L[i],y=L[j],z=L[k];auto a=ell(x),b=ell(y),c=ell(z);int cf0=mod(b[0]*c[1]-b[1]*c[0]),cf1=mod(c[0]*a[1]-c[1]*a[0]),cf2=mod(a[0]*b[1]-a[1]*b[0]);if(mod(cf0*A[x][0]+cf1*A[y][0]+cf2*A[z][0])==0&&mod(cf0*A[x][1]+cf1*A[y][1]+cf2*A[z][1])==0)return false;}return true;}
bool representative(const Space&S,const Off&A,const vector<int>&L,const vector<Transform>&stab){for(auto&T:stab){Off B{};for(int t:L)for(int c=0;c<2;c++)B[T.to[t]][c]=mod(A[t][c]*T.scale[t]);if(quotient(B,L)<S)return false;}return true;}
vector<Task> enumerate(int h){vector<Task>res;for(auto L:orbitmasks(h)){int r=L.size(),d=r-2,mask=0;for(int t:L)mask|=1<<t;vector<Transform>stab;for(auto&T:group){int m=0;for(int t:L)m|=1<<T.to[t];if(m==mask)stab.push_back(T);}long long all=0,caps=0,reps=0,orbit_sum=0;for(int i=0;i<d;i++)for(int j=i+1;j<d;j++){Space S{};S[0][i]=S[1][j]=1;vector<pair<int,int>>free;for(int a=i+1;a<d;a++)if(a!=j)free.push_back({0,a});for(int a=j+1;a<d;a++)free.push_back({1,a});int nn=1;for(auto x:free)nn*=p;for(int v=0;v<nn;v++){int z=v;for(auto [c,a]:free){S[c][a]=z%p;z/=p;}all++;Off A=lift(S,L);if(!iscap(A,L))continue;caps++;if(!representative(S,A,L,stab))continue;reps++;set<Space>images;for(auto&T:stab){Off B{};for(int t:L)for(int c=0;c<2;c++)B[T.to[t]][c]=mod(A[t][c]*T.scale[t]);images.insert(quotient(B,L));}orbit_sum+=images.size();res.push_back({h,mask,(int)res.size(),L,S});}}assert(orbit_sum==caps);cerr<<"enum h="<<h<<" mask="<<mask<<" stab="<<stab.size()<<" raw="<<all<<" caps="<<caps<<" reps="<<reps<<" orbit_sum="<<orbit_sum<<"\n";}return res;}
// fixed evaluation matrices, rows at all q² affine points
struct alignas(32) Row{uint8_t re[PAD],im[PAD];};
struct Eval{int D,C;vector<Row>rows;Eval(int D_):D(D_){vector<pair<int,int>>mons;for(int i=0;i<D;i++)for(int j=0;i+j<D;j++)mons.push_back({i,j});int bdeg=2*(p+1);C=mons.size()+D-bdeg+1;assert(C<=MAXC);rows.resize(q*q);for(int x=0;x<q;x++)for(int y=0;y<q;y++){int xp[32],yp[32];xp[0]=yp[0]=1;for(int k=1;k<=D;k++){xp[k]=mulf[xp[k-1]][x];yp[k]=mulf[yp[k-1]][y];}int b=addf[mulf[xp[p]][y]][negf[mulf[x][yp[p]]]];b=mulf[b][b];Row &r=rows[x*q+y];int j=0;auto set=[&](int a){r.re[j]=a%p;r.im[j++]=a/p;};for(auto [i,k]:mons)set(mulf[xp[i]][yp[k]]);for(int i=0;i<=D-bdeg;i++)set(mulf[b][mulf[xp[i]][yp[D-bdeg-i]]]);assert(j==C);for(;j<PAD;j++)r.re[j]=r.im[j]=0;}}};
vector<int> eligible(const Off&A,const vector<int>&L){uint8_t count[q*q]={};for(int t:L){int a=A[t][0],b=A[t][1];for(int X=0;X<p;X++)for(int Y=0;Y<p;Y++){int x,y;if(t==p){x=a+p*X;y=b+p*Y;}else{x=X+p*mod(t*X+a);y=Y+p*mod(t*Y+b);}count[x*q+y]++;}}vector<int>ids;for(int i=0;i<q*q;i++)if(count[i]==1)ids.push_back(i);assert(ids.size()==L.size()*(q-(L.size()-1)));return ids;}
#ifdef __AVX2__
inline __m256i sub7(__m256i a,__m256i b){auto v=_mm256_sub_epi8(a,b);return _mm256_add_epi8(v,_mm256_and_si256(_mm256_cmpgt_epi8(_mm256_setzero_si256(),v),_mm256_set1_epi8(7)));}
inline void subrow(Row&a,const Row&b,int start,int stop){for(int i=start;i<stop;i+=32){auto x=_mm256_load_si256((__m256i*)(a.re+i)),y=_mm256_load_si256((__m256i*)(b.re+i));_mm256_store_si256((__m256i*)(a.re+i),sub7(x,y));x=_mm256_load_si256((__m256i*)(a.im+i));y=_mm256_load_si256((__m256i*)(b.im+i));_mm256_store_si256((__m256i*)(a.im+i),sub7(x,y));}}
#else
inline void subrow(Row&a,const Row&b,int start,int stop){for(int i=start;i<stop;i++){a.re[i]=mod(a.re[i]-b.re[i]);a.im[i]=mod(a.im[i]-b.im[i]);}}
#endif
int matrixrank(const Eval&E,const vector<int>&ids,int target){alignas(32) Row a[360];int n=ids.size(),C=E.C,stop=(C+31)/32*32;assert(n<=360);for(int i=0;i<n;i++)a[i]=E.rows[ids[i]];int r=0;for(int j=0;j<C&&r<n;j++){int k=r;while(k<n&&a[k].re[j]==0&&a[k].im[j]==0)k++;if(k==n)continue;swap(a[r],a[k]);int f=invf[a[r].re[j]+p*a[r].im[j]],start=j/32*32;alignas(32) Row multiples[q];bool seen[q]={};for(int k=j;k<C;k++){int v=mulf[f][a[r].re[k]+p*a[r].im[k]];a[r].re[k]=v%p;a[r].im[k]=v/p;}for(int k=r+1;k<n;k++){int c=a[k].re[j]+p*a[k].im[j];if(!c)continue;if(!seen[c]){seen[c]=true;for(int t=start;t<stop;t++){int m=mulf[c][a[r].re[t]+p*a[r].im[t]];multiples[c].re[t]=m%p;multiples[c].im[t]=m/p;}for(int t=start;t<j;t++)multiples[c].re[t]=multiples[c].im[t]=0;}subrow(a[k],multiples[c],start,stop);}r++;if(r>=target)return r;}return r;}
// Nonzero envelope support on eligible points has size at most 2r; multiplying by all <=k polynomials yields C(k+2,2)-kernel >= support lower bound.
int main(int argc,char**argv){init();initgroup();int h=argc>1?atoi(argv[1]):0;int threads=argc>2?atoi(argv[2]):2;int begin=argc>3?atoi(argv[3]):0;int limit=argc>4?atoi(argv[4]):2147483647;int k=argc>5?atoi(argv[5]):5;auto T=enumerate(h);cerr<<"total "<<T.size()<<"\n";if(begin<0){Eval E(2*(p+1+h)+k);for(int i:{0,1,7,111,(int)T.size()/2,(int)T.size()-1})if(i<(int)T.size()){auto&t=T[i];auto A=lift(t.A,t.L);auto ids=eligible(A,t.L);cout<<"SAMPLE "<<h<<" "<<i<<" "<<t.mask<<" rank="<<matrixrank(E,ids,E.C)<<" cols="<<E.C<<" ";for(int c=0;c<2;c++){for(int j=0;j<(int)t.L.size()-2;j++)cout<<int(t.A[c][j]);cout<<" ";}cout<<"\n";}return 0;}int end=(int)min((long long)T.size(),(long long)begin+limit);int d=2*(p+1+h),D=d+k;Eval E(D);int hbudget=2*(6+h);int target=E.C-((k+1)*(k+2)/2)+hbudget+1;assert(target>0);int fail=0,done=0;double start=omp_get_wtime();
 #pragma omp parallel for schedule(dynamic,8) num_threads(threads)
 for(int i=begin;i<end;i++){auto &t=T[i];auto A=lift(t.A,t.L);auto ids=eligible(A,t.L);int rk=matrixrank(E,ids,target);
 #pragma omp critical
 {done++;if(rk<target){fail++;cout<<"REST "<<h<<" "<<i<<" "<<t.mask<<" rank="<<rk<<" target="<<target<<" ";for(int c=0;c<2;c++){for(int j=0;j<(int)t.L.size()-2;j++)cout<<int(t.A[c][j]);cout<<" ";}cout<<"\n";cout.flush();}if(done%1000==0)cerr<<"progress "<<done<<"/"<<end-begin<<" fail="<<fail<<" seconds="<<omp_get_wtime()-start<<"\n";}}
 cout<<"TOTAL h="<<h<<" D="<<D<<" cols="<<E.C<<" target="<<target<<" begin="<<begin<<" end="<<end<<" reps="<<T.size()<<" tested="<<done<<" rest="<<fail<<"\n";cerr<<"time "<<omp_get_wtime()-start<<"\n";
}
