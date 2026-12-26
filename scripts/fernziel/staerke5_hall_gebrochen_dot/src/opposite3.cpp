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
int main(int argc,char**argv){
 init(atoi(argv[1]));getfields();int ns=2;while(1){int s=1;for(int j=0;j<(p-1)/2;j++)s=s*ns%p;if(s==p-1)break;ns++;}
 int rho=0;while(r(rho*ns)!=p-1)rho++;
 vector<int>Z;for(int z=1;z<N;z++)if(detv[z]&&proj(z)==z)Z.push_back(z);
 // A=a+C0, take any anti C0, normalize using left field multiplication.
 int C0=anti[0][0];vector<int>A;for(int a:fields[0]){int e=add(a,C0);if(detv[e])A.push_back(e);}
 int M=A.size();assert(M==p*p-p-1);
 long long checked=0;map<int,long long>hist;int opt=0,maxA=0,maxD=0;vector<int>best;
 for(int l=0;l<(int)fields.size();l++)for(int z:Z)for(int c:anti[l]){
  vector<int>B;for(int b:fields[l]){int e=mul(add(b,c),z);if(detv[e])B.push_back(e);}
  assert(B.size()==p*p-p-1);
  vector<vector<int>>E(M),AD(M),BD(B.size());int av=0;
  set<int>Ds;
  for(int i=0;i<M;i++){int a=A[i];for(int j=0;j<(int)B.size();j++)if(r(rho*detv[B[j]]*detv[a])==1){
    int d=mul(B[j],a);if(!tr(d)){E[i].push_back(j);AD[i].push_back(d);BD[j].push_back(d);Ds.insert(d);}
  }av+=!E[i].empty();}
  int m=matching(E,B.size()); if(m>=20){m=min(m,matching(AD,N));m=min(m,matching(BD,N));}checked++;hist[m]++;maxA=max(maxA,av);maxD=max(maxD,(int)Ds.size());
  if(m>opt){opt=m;best={l,z,c};}
 }
 cout<<"p "<<p<<" fields "<<fields.size()<<" projective frames "<<Z.size()<<" anti shifts "<<p*p-1<<" matched-and-cover-certified "<<checked<<" max matching "<<opt<<" max feasible A "<<maxA<<" max D "<<maxD<<"\n";
 cout<<"matching histogram";for(auto [x,n]:hist)cout<<" "<<x<<":"<<n;cout<<"\n";
 cout<<"one max case Lgen,Z,C "<<reps[best[0]]<<" "<<best[1]<<" "<<best[2]<<" Kgen "<<reps[0]<<" C0 "<<C0<<" rho "<<rho<<"\n";
}
