// Unabhaengige Nachrechnung zu MDS_OBERE_KANTE_PACKUNGEN_DOT.md §3.2/§3.3 (p=7).
// Andere Algorithmen als registry.py / matrix_*.cpp:
//  - gute Zellen per Brute-Force ueber alle 5-,6-,7-Teilmengen der 35 Tripel
//  - Partitionen per Exact Cover (kleinstes freies Tripel)
//  - Bahnen per Anwendung aller 5040 Permutationen
//  - Zeilenkandidaten nur mit Disjunktheit zur ersten Zeile (kein Kozugehoerigkeitsfilter)
//  - Matrizen per Exact Cover ueber Spalte 0 (Zaehlargument erzwingt die anderen Spalten)
//  - Faerbung: feste Reihenfolge Tripel fuer Tripel, Vorwaertspruefung, keine DSATUR-Heuristik
#include <bits/stdc++.h>
using namespace std;
typedef unsigned long long U;
int T3[35][3]; int pairIdx[7][7];
U pm[35];
vector<U> good; set<U> goodSet;
vector<array<U,6>> parts;
void enumGood(){
  int c=0;for(int i=0;i<7;i++)for(int j=i+1;j<7;j++)pairIdx[i][j]=pairIdx[j][i]=c++;
  c=0;for(int i=0;i<7;i++)for(int j=i+1;j<7;j++)for(int k=j+1;k<7;k++){T3[c][0]=i;T3[c][1]=j;T3[c][2]=k;
    pm[c]=(1ULL<<pairIdx[i][j])|(1ULL<<pairIdx[i][k])|(1ULL<<pairIdx[j][k]);c++;}
  // brute force over k-subsets, k=5..7, via bit tricks (Gosper)
  map<int,int> cnt;
  for(int k=5;k<=7;k++){
    U s=(1ULL<<k)-1; U lim=1ULL<<35;
    while(s<lim){
      U pu=0;bool ok=true;int deg[7]={0};
      for(U x=s;x;x&=x-1){int t=__builtin_ctzll(x);if(pu&pm[t]){ok=false;break;}pu|=pm[t];for(int q=0;q<3;q++)deg[T3[t][q]]++;}
      if(ok){for(int v=0;v<7;v++)if(deg[v]<2||deg[v]>3)ok=false;}
      if(ok){good.push_back(s);cnt[k]++;}
      U cc=s&-s,r=s+cc;s=(((r^s)>>2)/cc)|r;
    }
  }
  for(auto&kv:cnt)printf("good size %d: %d\n",kv.first,kv.second);
  goodSet=set<U>(good.begin(),good.end());
}
vector<vector<int>> goodWith(35);
void partRec(U left,vector<U>&cur){
  if(!left){ if(cur.size()==6){array<U,6>a;for(int i=0;i<6;i++)a[i]=cur[i];sort(a.begin(),a.end());parts.push_back(a);} return;}
  if(cur.size()==6)return;
  int t=__builtin_ctzll(left);
  for(int g:goodWith[t]){U m=good[g];if((m&left)!=m)continue;cur.push_back(m);partRec(left^m,cur);cur.pop_back();}
}
U applyPerm(U m,const int*p){U r=0;for(U x=m;x;x&=x-1){int t=__builtin_ctzll(x);int a[3]={p[T3[t][0]],p[T3[t][1]],p[T3[t][2]]};sort(a,a+3);
  // index of sorted triple
  int idx=-1;for(int q=0;q<35;q++)if(T3[q][0]==a[0]&&T3[q][1]==a[1]&&T3[q][2]==a[2]){idx=q;break;} r|=1ULL<<idx;}return r;}
// ---------- colouring ----------
// C[s][tau] = t-value of triple tau in row s.
struct Col{
  int C[6][35]; int i; int ts[15]; int other[15][2];
  int col[15][6]; // colour of node (T,s)
  // constraint groups: for each j!=i and s: 5 nodes; for each j!=i and t: 5 nodes.
  // forward checking: usedS[j][s] bitmask colours used; usedT[j][t]
  int usedS[7][6],usedT[7][6];
  long long nodes=0;
  bool rec(int k,int s,int usedT_k){
    nodes++;
    if(k==15)return true;
    if(s==6)return rec(k+1,0,0);
    int a=other[k][0],b=other[k][1];int t=C[s][ts[k]];
    int forb=usedT_k|usedS[a][s]|usedS[b][s]|usedT[a][t]|usedT[b][t];
    for(int c=0;c<6;c++)if(!(forb>>c&1)){
      // forward check: none needed beyond direct; keep simple
      usedS[a][s]|=1<<c;usedS[b][s]|=1<<c;usedT[a][t]|=1<<c;usedT[b][t]|=1<<c;col[k][s]=c;
      if(rec(k,s+1,usedT_k|1<<c))return true;
      usedS[a][s]^=1<<c;usedS[b][s]^=1<<c;usedT[a][t]^=1<<c;usedT[b][t]^=1<<c;
    }
    return false;
  }
  bool solve(){
    int n=0;for(int q=0;q<35;q++)if(T3[q][0]==i||T3[q][1]==i||T3[q][2]==i){ts[n]=q;int r=0;for(int z=0;z<3;z++)if(T3[q][z]!=i)other[n][r++]=T3[q][z];n++;}
    memset(usedS,0,sizeof usedS);memset(usedT,0,sizeof usedT);
    // first triple: colour = s (renaming of colours of column i)
    int a=other[0][0],b=other[0][1];
    for(int s=0;s<6;s++){int t=C[s][ts[0]];usedS[a][s]|=1<<s;usedS[b][s]|=1<<s;usedT[a][t]|=1<<s;usedT[b][t]|=1<<s;col[0][s]=s;}
    bool ok=rec(1,0,0);
    if(ok){ // full independent edge check
      for(int k=0;k<15;k++)for(int s=0;s<6;s++)for(int k2=0;k2<15;k2++)for(int s2=0;s2<6;s2++){
        if(k==k2&&s==s2)continue;
        bool edge=false;
        if(k==k2)edge=true;
        else{ // common ordinary column j besides i?
          int common=-1;for(int x=0;x<2;x++)for(int y=0;y<2;y++)if(other[k][x]==other[k2][y])common=other[k][x];
          if(common>=0){ if(s==s2)edge=true; if(C[s][ts[k]]==C[s2][ts[k2]])edge=true; }
        }
        if(edge&&col[k][s]==col[k2][s2]){fprintf(stderr,"bad colouring\n");exit(3);}
      }
    }
    return ok;
  }
};
int main(int argc,char**argv){
  enumGood();
  for(size_t g=0;g<good.size();g++)for(U x=good[g];x;x&=x-1)goodWith[__builtin_ctzll(x)].push_back(g);
  vector<U> cur;partRec((1ULL<<35)-1,cur);
  sort(parts.begin(),parts.end());
  printf("partitions %zu (unique %zu)\n",parts.size(),(size_t)set<array<U,6>>(parts.begin(),parts.end()).size());
  map<vector<int>,int> prof;for(auto&a:parts){vector<int>v;for(U m:a)v.push_back(__builtin_popcountll(m));sort(v.begin(),v.end());prof[v]++;}
  for(auto&kv:prof){printf("profile");for(int x:kv.first)printf(" %d",x);printf(": %d\n",kv.second);}
  // orbits under all of S7
  vector<array<int,7>> perms;{array<int,7>p;iota(p.begin(),p.end(),0);do perms.push_back(p);while(next_permutation(p.begin(),p.end()));}
  map<U,map<int,U>> cache;
  set<array<U,6>> PS(parts.begin(),parts.end()),seen;vector<array<U,6>> reps;vector<int> osz;
  for(auto&a:parts){ if(seen.count(a))continue; set<array<U,6>> orb;
    for(auto&p:perms){array<U,6>b;for(int q=0;q<6;q++)b[q]=applyPerm(a[q],p.data());sort(b.begin(),b.end());if(!PS.count(b)){puts("orbit leaves set!");return 1;}orb.insert(b);}
    for(auto&b:orb)seen.insert(b); reps.push_back(*orb.begin()); osz.push_back(orb.size());}
  printf("orbits %zu:",reps.size());for(int x:osz)printf(" %d",x);puts("");
  for(size_t r=0;r<reps.size();r++){printf("rep %zu:",r);for(U m:reps[r])printf(" %llu",m);puts("");}
  // matrices
  for(size_t ri=0;ri<reps.size();ri++){
    auto R=reps[ri];
    vector<array<U,6>> rows;
    for(auto&Q:parts){ // all bijections blocks->columns with disjointness to R
      array<int,6> perm;iota(perm.begin(),perm.end(),0);
      do{bool ok=true;for(int k=0;k<6&&ok;k++)if(Q[k]&R[perm[k]])ok=false;
        if(ok){array<U,6> row;for(int k=0;k<6;k++)row[perm[k]]=Q[k];rows.push_back(row);}
      }while(next_permutation(perm.begin(),perm.end()));
    }
    sort(rows.begin(),rows.end());rows.erase(unique(rows.begin(),rows.end()),rows.end());
    printf("rep %zu: candidate rows (disjoint only) %zu\n",ri,rows.size());
    // index rows by column-0 triples
    vector<vector<int>> by0(35);for(size_t q=0;q<rows.size();q++)for(U x=rows[q][0];x;x&=x-1)by0[__builtin_ctzll(x)].push_back(q);
    vector<vector<array<U,6>>> mats;
    array<U,6> used=R; vector<int> chosen; long long nn=0;
    function<void()> dfs=[&](){
      nn++;
      U left0=((1ULL<<35)-1)&~used[0];
      if(!left0){ // counting argument: all columns must be full
        for(int j=0;j<6;j++)if(used[j]!=(1ULL<<35)-1){puts("column not full!");exit(2);}
        vector<array<U,6>> M;M.push_back(R);vector<array<U,6>> rest;for(int q:chosen)rest.push_back(rows[q]);sort(rest.begin(),rest.end());
        for(auto&x:rest)M.push_back(x);mats.push_back(M);return;}
      int t=__builtin_ctzll(left0);
      for(int q:by0[t]){bool ok=true;for(int j=0;j<6;j++)if(rows[q][j]&used[j]){ok=false;break;}
        if(!ok)continue;for(int j=0;j<6;j++)used[j]|=rows[q][j];chosen.push_back(q);dfs();chosen.pop_back();for(int j=0;j<6;j++)used[j]^=rows[q][j];}
    };
    dfs();
    sort(mats.begin(),mats.end());
    size_t before=mats.size();mats.erase(unique(mats.begin(),mats.end()),mats.end());
    // verify every column is a partition in PS
    for(auto&M:mats)for(int j=0;j<6;j++){array<U,6>c;for(int s=0;s<6;s++)c[s]=M[s][j];sort(c.begin(),c.end());if(!PS.count(c)){puts("column not in partition list");return 1;}}
    printf("rep %zu: matrices %zu (dups %zu) dfs nodes %lld\n",ri,mats.size(),before-mats.size(),nn);
    // write in Dot's line format, sorted, for set comparison
    char fn[64];sprintf(fn,"mine%zu.txt",ri);FILE*f=fopen(fn,"w");
    for(auto&M:mats){bool first=true;for(int s=0;s<6;s++)for(int j=0;j<6;j++){fprintf(f,first?"%llu":" %llu",M[s][j]);first=false;}fputc('\n',f);}fclose(f);
    // colouring test
    vector<int> fail(8,0);long long cn=0;
    for(auto&M:mats){
      Col X;for(int s=0;s<6;s++)for(int j=0;j<6;j++)for(U x=M[s][j];x;x&=x-1)X.C[s][__builtin_ctzll(x)]=j;
      int fi=7;for(int i=0;i<7;i++){X.i=i;bool ok=X.solve();cn+=X.nodes;X.nodes=0;if(!ok){fi=i;break;}}
      fail[fi]++;
    }
    printf("rep %zu: first impossible column:",ri);for(int x:fail)printf(" %d",x);printf("  (index 7 = colourable everywhere) colour nodes %lld\n",cn);
  }
}
