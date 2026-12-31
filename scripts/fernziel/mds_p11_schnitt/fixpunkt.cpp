// fixpunkt.cpp – Fixpunkt der Paarverbote auf W-Ebene bei Schwelle k (Einzelzeilentest, Satz F).
// Tot sind zu Beginn alle Bahnen < k. Eine Bahn q >= k stirbt, wenn eine Zeile (t, D) ihres Paares
// (id, b_q) keine Fremdspalte hat, deren nichtorthogonale Teilpaare alle lebende Bahnen >= k sind.
// Eingabe: Tabelle aus tabelle.cpp. Ausgabe je k: "k <k> tot JA|nein lebend <n>", bei JA die
// Zeugniskette "  z <q> <t> <D>" in Todesreihenfolge (letzte Zeile q = k), gekuerzt auf die
// benoetigten Tode (Rueckwaertshuelle).
#include <bits/stdc++.h>
using namespace std;
struct C{ uint64_t mk; uint16_t o[5]; };
vector<int> MS; vector<array<vector<C>,10>> T; const int MAXO=1837; int IDX[MAXO];
int main(int argc,char**argv){
  FILE*f=fopen(argv[1],"rb"); int m; for(int i=0;i<MAXO;i++) IDX[i]=-1;
  while(fread(&m,4,1,f)==1){ IDX[m]=MS.size(); MS.push_back(m); T.emplace_back(); for(int t=0;t<10;t++){ int n; if(fread(&n,4,1,f)!=1) return 2; auto&v=T.back()[t]; v.resize(n); for(int i=0;i<n;i++){ if(fread(&v[i].mk,8,1,f)!=1||fread(v[i].o,2,5,f)!=5) return 2;} } }
  fclose(f); int NM=MS.size(); const uint64_t ALL=(1ULL<<55)-1;
  for(int ai=2;ai<argc;ai++){ int k=atoi(argv[ai]);
    vector<int> ord(MAXO,-1); vector<int> dt(MAXO,-1), dd(MAXO,-1); // Todesreihenfolge, Zeuge (t, D)
    auto dead=[&](int o){ return o<k || ord[o]>=0; };
    int cnt=0; bool ch=true;
    while(ch && ord[k]<0){ ch=false;
      for(int i=0;i<NM && ord[k]<0;i++){ int q=MS[i]; if(dead(q)) continue;
        for(int t=0;t<10;t++){ uint64_t orr=0; for(auto&c:T[i][t]){ if((orr|c.mk)==orr) continue; bool ok=true; for(int z=0;z<5;z++){ int o=c.o[z]; if(o!=0xFFFF && dead(o)){ok=false;break;} } if(ok) orr|=c.mk; if(orr==ALL) break; }
          if(orr!=ALL){ ord[q]=cnt++; dt[q]=t; dd[q]=__builtin_ctzll(~orr & ALL); ch=true; break; } } } }
    int alive=0; for(int i=0;i<NM;i++) if(MS[i]>=k && ord[MS[i]]<0) alive++;
    printf("k %d tot %s lebend %d\n",k,ord[k]>=0?"JA":"nein",alive);
    if(ord[k]>=0){ // Rueckwaertshuelle der benoetigten Tode
      set<int> need; vector<int> st{k}; need.insert(k);
      while(!st.empty()){ int q=st.back(); st.pop_back(); int i=IDX[q];
        for(auto&c:T[i][dt[q]]){ if(!(c.mk>>dd[q]&1)) continue; int best=-1;
          for(int z=0;z<5;z++){ int o=c.o[z]; if(o==0xFFFF) continue; if(o<k){best=-2;break;} if(ord[o]>=0 && ord[o]<ord[q] && (best<0 || ord[o]<ord[best])) best=o; }
          assert(best!=-1); if(best>=0 && !need.count(best)){ need.insert(best); st.push_back(best);} } }
      vector<int> ch2(need.begin(),need.end()); sort(ch2.begin(),ch2.end(),[&](int x,int y){return ord[x]<ord[y];});
      for(int q:ch2) printf("  z %d %d %d\n",q,dt[q]+1,dd[q]); }
    fflush(stdout); }
}
