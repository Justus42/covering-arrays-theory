#include "conic.hpp"
int main(){init();initgroup();inittrips();enumerate();
 // exhaustive SIMD subtract-product on all triples of F81 values
 for(int c=0;c<q;c++)for(int x=0;x<q;x++)for(int y=0;y<q;y+=32){Small a,b;for(int j=0;j<32;j++){a.set(j,x);b.set(j,(y+j)%q);}submul(a,b,c,0,32);for(int j=0;j<32;j++)assert(a.val(j)==sub(x,mu[c][(y+j)%q]));}
 cout<<"SIMD arithmetic "<<q*q*q<<" triples exhaustive\n"; Off P{}; P[2]={1,0};P[3]={0,1};P[4]={1,4};long long count=0;for(int a=0;a<81;a++)for(int b=0;b<81;b++){P[5]={a%9,a/9};P[6]={b%9,b/9};if(iscap(P,127))count++;}assert(count==4846);cout<<"RAW7 production prefix=0,0,1,9,37 extensions="<<count<<"\n";
 Eval E(31),E32(32);for(int i:{0,2,7,1000,1011,1187,45000,192971}){auto T=tasks[i];Off A=lift(T.z);auto ids=eligible(A,mask7);Elim R(E,ids,true);int e=E.C-R.rank;assert(e<=128);auto K=kernel(R);LazyEval le(E,K,e);
 for(int id:{0,1,100,1000,6500,ids[0],ids[100],ids.back()}){auto&v=le.get(id);for(int j=0;j<e;j++){int w=0;for(int k=0;k<E.C;k++)w=ad[w][mu[E.rows[id].val(k)][K[k].val(j)]];assert(w==v.val(j));}}
 // left dependencies are checked directly at every column
 for(int u=R.rank;u<R.n;u++)for(int k=0;k<E.C;k++){int w=0;for(int j=0;j<R.n;j++)w=ad[w][mu[R.a[u].val(R.off+j)][E.rows[ids[j]].val(k)]];assert(w==0);}
 vector<A2>opts;for(int a=0;a<9;a++)for(int b=0;b<9;b++){if(T.rk==1&&(a||b!=1))continue;A[7]={a,b};if(iscap(A,255)&&!plane8(A,255)){opts.push_back({a,b});}}assert(!opts.empty());A[7]=opts[opts.size()/2];auto pts=coset(7,A[7]);vector<int>ix,keep;for(int j=0;j<(int)ids.size();j++)if(find(pts.begin(),pts.end(),ids[j])!=pts.end())ix.push_back(j);else keep.push_back(ids[j]);assert(ix.size()==7);int del=ix.size()-deletion_gain(R,ix);Elim Rdel(E,keep,false);assert(Rdel.rank==R.rank-del);SR B(e);for(int id:pts)B.add(le.get(id));auto es=eligible(A,255);Elim R8(E,es,false);assert(R8.rank>=R.rank-del+B.rk);Elim R32(E32,es,false);
 cout<<"AUDIT "<<i<<" "<<show(T.z)<<" "<<A[7][0]<<A[7][1]<<" r7="<<R.rank<<" rdel="<<Rdel.rank<<" add="<<B.rk<<" r8="<<R8.rank<<" r8D32="<<R32.rank<<" conic6="<<conic6(A,255)<<"\n";
 }return 0;}
