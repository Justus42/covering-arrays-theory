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
