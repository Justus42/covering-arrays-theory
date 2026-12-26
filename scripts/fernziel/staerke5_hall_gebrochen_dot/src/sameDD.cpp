#include "mat.h"
vector<vector<int>> fields,anti,dirs;
vector<int> reps;
void getfields(){
 set<vector<int>> seen;
 for(int x=1;x<N;x++){int disc=r(tr(x)*tr(x)-4*detv[x]);if(!disc)continue;bool sq=0;for(int y=1;y<p;y++)sq|=y*y%p==disc;if(sq)continue;
 vector<int>F;for(int a=0;a<p;a++)for(int b=0;b<p;b++)F.push_back(add(sc(I,a),sc(x,b)));sort(F.begin(),F.end());if(!seen.insert(F).second)continue;
 fields.push_back(F);reps.push_back(x);vector<int>D;for(int a:F)if(a&&proj(a)==a)D.push_back(a);dirs.push_back(D);
 // traceless generator T and anti space: T C + C T=0
 int T=add(sc(x,2),sc(I,-tr(x)));vector<int>C;for(int y=1;y<N;y++)if(!add(mul(T,y),mul(y,T))){assert(detv[y]);C.push_back(y);}assert(C.size()==p*p-1);anti.push_back(C);
 }
}
int matching(const vector<vector<int>>&E,int n){
 vector<int>R(n,-1);int s=0;
 for(int i=0;i<(int)E.size();i++){vector<bool>seen(n);auto f=[&](auto&&self,int x)->bool{for(int j:E[x])if(!seen[j]){seen[j]=1;if(R[j]<0||self(self,R[j])){R[j]=x;return true;}}return false;};s+=f(f,i);}
 // Independently certify the upper bound by an explicit vertex cover.
 vector<int>L(E.size(),-1);for(int j=0;j<n;j++)if(R[j]>=0){assert(L[R[j]]<0);L[R[j]]=j;assert(find(E[R[j]].begin(),E[R[j]].end(),j)!=E[R[j]].end());}
 vector<bool>xl(E.size()),yr(n);queue<int>q;for(int i=0;i<(int)E.size();i++)if(L[i]<0){xl[i]=1;q.push(i);}
 while(!q.empty()){int i=q.front();q.pop();for(int j:E[i])if(j!=L[i]&&!yr[j]){yr[j]=1;assert(R[j]>=0);if(!xl[R[j]]){xl[R[j]]=1;q.push(R[j]);}}}
 int cover=0;for(int i=0;i<(int)E.size();i++){cover+=!xl[i];for(int j:E[i])assert(!xl[i]||yr[j]);}for(bool b:yr)cover+=b;assert(cover==s);return s;
}
using U=__uint128_t;
int pc(U x){return __builtin_popcountll((uint64_t)x)+__builtin_popcountll((uint64_t)(x>>64));}
int bit(U x){return (uint64_t)x?__builtin_ctzll((uint64_t)x):64+__builtin_ctzll((uint64_t)(x>>64));}
struct Edge{int ai,bi,d,C;};
struct Search{
 vector<Edge>E;vector<U> ag,bg,dg,comp;vector<U>T;vector<int>chosen,ans;
 long long visits=0;bool cap=false;int maxedges=0;long long limit=5000000;
 bool compatible(int i,int j,int k){
   auto a=E[i],b=E[j],c=E[k];
   int v=subm(b.d,a.d);assert(detv[v]);int f=mul(subm(b.C,a.C),inv[v]);
   return detv[subm(subm(c.C,a.C),mul(f,subm(c.d,a.d)))]!=0;
 }
 static int subm(int a,int b){return add(a,sc(b,-1));}
 bool rec(U avail,int need){
   if(!need){ans=chosen;return 1;}
   if(++visits>limit){cap=true;return 0;}
   int m=E.size();int ca=0,cb=0,cd=0,sel=-1,small=1000;
   for(int a=0;a<(int)ag.size();a++)if(U x=avail&ag[a]){ca++;int v=pc(x);if(v<small){small=v;sel=a;}}
   if(ca<need)return 0;
   for(U x:bg)cb+=(x&avail)!=0;if(cb<need)return 0;
   for(U x:dg)cd+=(x&avail)!=0;if(cd<need)return 0;
   U opts=avail&ag[sel];
   while(opts){int i=bit(opts);opts&=opts-1;U V=avail&comp[i];for(int j:chosen)V&=T[i*m+j];chosen.push_back(i);if(rec(V,need-1))return 1;chosen.pop_back();if(cap)return 0;}
   if(ca>need&&rec(avail&~ag[sel],need))return 1;
   return 0;
 }
 void prep(int na,int nb){
   int m=E.size();assert(m<=128);ag.assign(na,0);bg.assign(nb,0);dg.assign(N,0);comp.assign(m,0);T.assign(m*m,0);
   for(int i=0;i<m;i++){auto a=E[i];ag[a.ai]|=U(1)<<i;bg[a.bi]|=U(1)<<i;dg[a.d]|=U(1)<<i;}
   dg.erase(remove(dg.begin(),dg.end(),U(0)),dg.end());
   for(int i=0;i<m;i++)for(int j=0;j<m;j++)if(E[i].ai!=E[j].ai&&E[i].bi!=E[j].bi&&E[i].d!=E[j].d)comp[i]|=U(1)<<j;
   for(int i=0;i<m;i++)for(int j=i+1;j<m;j++)if(comp[i]>>j&1){U V=comp[i]&comp[j],ok=0;while(V){int k=bit(V);V&=V-1;if(compatible(i,j,k))ok|=U(1)<<k;}T[i*m+j]=T[j*m+i]=ok;}
 }
 bool run(int target){int m=E.size();return rec(m==128?~U(0):(U(1)<<m)-1,target);}
};
int main(int argc,char**argv){
 init(atoi(argv[1]));getfields();int ns=2;while(1){int s=1;for(int j=0;j<(p-1)/2;j++)s=s*ns%p;if(s==p-1)break;ns++;}
 int rho=0;while(r(rho*ns)!=p-1)rho++;
 vector<int>Z;for(int z=1;z<N;z++)if(detv[z]&&proj(z)==z)Z.push_back(z);
 // A=a+C0, take any anti C0, normalize using left field multiplication.
 int C0=anti[0][0];vector<int>A;for(int a:fields[0]){int e=add(a,C0);if(detv[e])A.push_back(e);}
 int M=A.size();assert(M==p*p-p-1);
 int target=atoi(argv[2]),mode=atoi(argv[3]);long long checked=0,searches=0,nodes=0,caps=0,positive=0;int maxedges=0;
 for(int l=0;l<(int)fields.size();l++)for(int z:Z)for(int c:anti[l]){
  vector<int>B;for(int b:fields[l]){int e=mul(add(b,c),z);if(detv[e])B.push_back(e);}
  assert(B.size()==p*p-p-1);
  vector<vector<int>>E(M),AD(M),BD(B.size());vector<Edge>ed;int av=0;
  set<int>Ds;
  for(int i=0;i<M;i++){int a=A[i];for(int j=0;j<(int)B.size();j++)if(mode==0 ? detv[B[j]]==r(rho*detv[a]) : r(rho*detv[B[j]])==detv[a]){
    int d=mode==0?mul(inv[a],B[j]):mul(a,inv[B[j]]);
    if(!tr(d)){E[i].push_back(j);AD[i].push_back(d);BD[j].push_back(d);Ds.insert(d);ed.push_back({i,j,d,mode==0?B[j]:inv[B[j]]});}
  }av+=!E[i].empty();}
  int m=matching(E,B.size());checked++;
  if(m<target)continue;if(matching(AD,N)<target||matching(BD,N)<target)continue;
  if(ed.size()>128){caps++; cout<<"edge CAP "<<l<<" "<<z<<" "<<c<<" "<<ed.size()<<"\n"; continue;} Search S;S.E=ed;S.prep(M,B.size());maxedges=max(maxedges,(int)ed.size());searches++;
  bool ok=S.run(target);nodes+=S.visits;
  if(S.cap){caps++;cout<<"CAP "<<l<<" "<<z<<" "<<c<<"\n";continue;}
  if(ok){positive++;cout<<"positive "<<l<<" "<<z<<" "<<c<<" target "<<target<<" edges";for(int i:S.ans){auto e=ed[i];cout<<" "<<A[e.ai]<<","<<e.C<<","<<e.d;}cout<<"\n";break;}

 }
 cout<<"p "<<p<<" mode "<<mode<<" target "<<target<<" settings visited "<<checked<<" DD searches "<<searches<<" nodes "<<nodes<<" maxedges "<<maxedges<<" CAP "<<caps<<" positive "<<positive<<"\n";
}
