#define NO_SEARCH_MAIN
#include "search.cpp"
#include <random>
// Is one isolated pair of ordinary directions enough? This is strictly weaker
// than AC. A surviving example here is not a Bogenform.
bool pair_empty(const State&s,int &mi,int &mj){auto dirs=J;sort(dirs.begin(),dirs.end(),[&](int i,int j){return pc(s.dom[i])<pc(s.dom[j]);});for(size_t a=0;a<dirs.size();a++)for(size_t b=a+1;b<dirs.size();b++){int i=dirs[a],j=dirs[b];bool ok=false;for(U v=s.dom[i];v;v&=v-1){U d=s.dom[j];int c=low(v);for(int h=0;h<s.n;h++)d&=~(1ULL<<pointval[hit(i,c,s.m[h],s.c[h])][j]);if(d){ok=true;break;}}if(!ok){mi=i;mj=j;return true;}}return false;}
int main(){init2();int id=0;for(auto [H,o]:hidden()){vector<int>bdir;for(int m:B)if(find(H.begin(),H.end(),m)==H.end())bdir.push_back(m);vector<int>R=bdir;R.insert(R.end(),J.begin(),J.end());mt19937 gen(7291226+id);int n=0,ini=0,pair=0,multi=0,pass=0;bool shown=false;while(n<1000){State s;bool ok=true;for(int m:bdir){U dm=s.dom[m];if(!dm){ok=false;break;}int c;if(s.n<2)c=0;else if(s.n==2)c=sub(m,bdir[0]);else {int g=gen()%pc(dm);while(g--)dm&=dm-1;c=low(dm);}assert(addline(s,m,c,R));}if(!ok)continue;++n;for(int j:J)if(!s.dom[j]){ok=false;break;}if(!ok){++ini;continue;}int mi,mj;if(pair_empty(s,mi,mj)){++pair;continue;}Stats t{};State z=s;if(!consistency(z,14,t)){++multi;if(!shown){dump(s,14,"PAIR_PASS_AC_FAIL");shown=true;}}else{++pass;dump(s,14,"AC_PASS");}}
 cout<<"DIAG "<<id<<" H="<<H[0]<<","<<H[1]<<" initial="<<ini<<" pair="<<pair<<" multidir="<<multi<<" pass="<<pass<<endl;++id;}return 0;}
