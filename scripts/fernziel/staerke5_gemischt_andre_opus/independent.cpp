// Independent check of the three-centre bound: literal PG(2,49) with 3-vectors, log tables,
// lines as point sets, circle test by direct cross-ratio norms over all axis pairs at k.
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <array>
#include <algorithm>
#include <map>
static int LOG[49], EXP[96];
static int addf(int x,int y){ return (x%7+y%7)%7 + 7*((x/7+y/7)%7); }
static int negf(int x){ return (7-x%7)%7 + 7*((7-x/7)%7); }
static int subf(int x,int y){ return addf(x,negf(y)); }
static int mulraw(int x,int y){ int a=x%7,b=x/7,c=y%7,d=y/7; return ((a*c+3*b*d)%7) + 7*((a*d+b*c)%7); }
static int mulf(int x,int y){ if(!x||!y) return 0; return EXP[LOG[x]+LOG[y]]; }
static int invf(int x){ return EXP[(48-LOG[x])%48]; }
static int powf_(int x,int e){ if(!x) return 0; return EXP[(LOG[x]*e)%48]; }
static int normf(int x){ return powf_(x,8); } // in F_7, encoded as 0..6
static void init(){
  int g=-1;
  for(int c=2;c<49&&g<0;c++){ int x=1,o=0; do{ x=mulraw(x,c); o++; }while(x!=1); if(o==48) g=c; }
  int x=1; for(int e=0;e<96;e++){ EXP[e]=x; if(e<48) LOG[x]=e; x=mulraw(x,g); }
}
typedef std::array<int,3> V3;
static V3 normv(V3 v){ int k=0; while(k<3&&!v[k]) k++; int s=invf(v[k]); for(int t=0;t<3;t++) v[t]=mulf(v[t],s); return v; }
static int dot(const V3&a,const V3&b){ return addf(addf(mulf(a[0],b[0]),mulf(a[1],b[1])),mulf(a[2],b[2])); }
static V3 cross(const V3&a,const V3&b){ return V3{subf(mulf(a[1],b[2]),mulf(a[2],b[1])), subf(mulf(a[2],b[0]),mulf(a[0],b[2])), subf(mulf(a[0],b[1]),mulf(a[1],b[0]))}; }
static std::vector<V3> PTS; static std::map<V3,int> PID;
static int pid(V3 v){ return PID.at(normv(v)); }
// lines are indexed like points (dual coordinates)
static std::vector<std::vector<int>> ON;     // ON[line] = points on it
static std::vector<std::vector<int>> THRU;   // THRU[point] = lines through it
// parameter of a line through x in its pencil: coordinates w.r.t. two fixed lines through x
struct Pencil{ int x; V3 l0,l1; };
static Pencil mkpencil(int x){ Pencil P; P.x=x; P.l0=PTS[THRU[x][0]]; P.l1=PTS[THRU[x][1]]; return P; }
static std::pair<int,int> par(const Pencil&P,int line){
  const V3& l=PTS[line];
  for(int a=0;a<3;a++)for(int b=a+1;b<3;b++){
    int D=subf(mulf(P.l0[a],P.l1[b]),mulf(P.l0[b],P.l1[a]));
    if(D){ int s=mulf(subf(mulf(l[a],P.l1[b]),mulf(l[b],P.l1[a])),invf(D));
           int t=mulf(subf(mulf(P.l0[a],l[b]),mulf(P.l0[b],l[a])),invf(D)); return {s,t}; } }
  fprintf(stderr,"par\n"); exit(2);
}
static int det2(std::pair<int,int>u,std::pair<int,int>v){ return subf(mulf(u.first,v.second),mulf(u.second,v.first)); }
// class of line m at pencil P w.r.t. axes A1,A2 and reference R: Norm of cross ratio, 0 for axes
static int cls(const Pencil&P,int A1,int A2,int R,int m){
  if(m==A1||m==A2) return 0;
  auto a1=par(P,A1),a2=par(P,A2),r=par(P,R),mm=par(P,m);
  int num=mulf(det2(mm,a1),det2(r,a2)), den=mulf(det2(mm,a2),det2(r,a1));
  int c=normf(mulf(num,invf(den))); return c; // 1..6
}
static std::vector<int> LT; static int NP;
static int lineThrough(int p,int q){ return LT[p*NP+q]; }
// universal class table on PG(1,49) parameters (index 0..48 finite value s/t, 49 = (1:0))
static int UCLS[50][50][50];
static std::pair<int,int> hp(int i){ return i==49? std::make_pair(1,0): std::make_pair(i,1); }
static int pidx(std::pair<int,int> st){ if(st.second==0) return 49; return mulf(st.first,invf(st.second)); }
struct Conf{ int A1,A2,R,Umask; };
int main(){
  init();
  for(int a=0;a<49;a++)for(int b=0;b<49;b++)for(int c=0;c<49;c++){ V3 v{a,b,c}; if(!a&&!b&&!c) continue; V3 w=normv(v); if(!PID.count(w)){ PID[w]=PTS.size(); PTS.push_back(w);} }
  int N=PTS.size(); ON.assign(N,{}); THRU.assign(N,{});
  for(int l=0;l<N;l++) for(int p=0;p<N;p++) if(!dot(PTS[l],PTS[p])){ ON[l].push_back(p); THRU[p].push_back(l); }
  printf("points %d lines/pt %zu pts/line %zu\n",N,THRU[0].size(),ON[0].size());
  NP=N; LT.assign((size_t)N*N,-1);
  for(int l=0;l<N;l++) for(int p:ON[l]) for(int q:ON[l]) if(p!=q) LT[(size_t)p*N+q]=l;
  for(int x=0;x<50;x++)for(int y=0;y<50;y++){ if(x==y) continue; int R=0; while(R==x||R==y) R++;
    for(int m=0;m<50;m++){ if(m==x||m==y){UCLS[x][y][m]=0;continue;}
      int num=mulf(det2(hp(m),hp(x)),det2(hp(R),hp(y))), den=mulf(det2(hp(m),hp(y)),det2(hp(R),hp(x)));
      UCLS[x][y][m]=normf(mulf(num,invf(den))); } }
  int I=pid({1,0,0}), J=pid({0,1,0}); int IJ=lineThrough(I,J);
  auto line_i=[&](int beta){ return pid(cross(PTS[I],V3{0,beta,1})); };  // line through i and (0,beta,1)
  auto line_j=[&](int alpha){ return pid(cross(PTS[J],V3{alpha,0,1})); };
  // configurations: form A: axes {ij, line to (0,1,1)} with ref line to (0,3,1), all 15 U;
  //                 form B: axes {line to (0,2,1), line to (0,5,1)}, ref = ij (class 1), all U containing 1.
  auto confs=[&](bool isI){
    std::vector<Conf> v; auto L=[&](int t){ return isI? line_i(t): line_j(t); };
    for(int U=0;U<128;U+=2) if(__builtin_popcount(U)==2) v.push_back({IJ,L(1),L(3),U});
    for(int U=0;U<128;U+=2) if(__builtin_popcount(U)==2 && (U&2)) v.push_back({L(2),L(5),IJ,U});
    return v; };
  std::vector<Conf> CI=confs(true), CJ=confs(false);
  Pencil PI=mkpencil(I), PJ=mkpencil(J);
  for(const Conf&c:CI) if(cls(PI,c.A1,c.A2,c.R,IJ)!=0 && !((c.Umask>>cls(PI,c.A1,c.A2,c.R,IJ))&1)){fprintf(stderr,"ij not in Sigma\n");return 2;}
  // pairs of lines through a point: index
  static int catmax[27]; for(int q=0;q<27;q++) catmax[q]=-1; std::map<int,long long> hist; long long nk=0;
  for(const Conf&ci:CI) for(const Conf&cj:CJ){
    // class of every line through i and j
    std::vector<int> clsI(N,-1), clsJ(N,-1);
    for(int m:THRU[I]) clsI[m]=cls(PI,ci.A1,ci.A2,ci.R,m);
    for(int m:THRU[J]) clsJ[m]=cls(PJ,cj.A1,cj.A2,cj.R,m);
    auto inSig=[&](int c,int U){ return c==0 || ((U>>c)&1); };
    // good (line, section) for (i,j)
    struct Sec{ int line; std::array<int,8> pts; };
    std::vector<Sec> secs;
    for(int l=0;l<N;l++){
      if(l==IJ) continue; bool thI=false,thJ=false; for(int p:ON[l]){ if(p==I)thI=true; if(p==J)thJ=true; }
      if(thI||thJ) continue;
      // section of circle c at i: points p on l with class of line(i,p) == c
      std::map<int,std::vector<int>> si,sj;
      for(int p:ON[l]){ int a=clsI[lineThrough(I,p)], b=clsJ[lineThrough(J,p)];
        if(a>0 && !((ci.Umask>>a)&1)) si[a].push_back(p);
        if(b>0 && !((cj.Umask>>b)&1)) sj[b].push_back(p); }
      for(auto&x:si) for(auto&y:sj) if(x.second==y.second){
        if(x.second.size()!=8){fprintf(stderr,"section size\n");return 2;}
        Sec s; s.line=l; std::copy(x.second.begin(),x.second.end(),s.pts.begin()); secs.push_back(s); }
    }
    int cmax=-1;
    for(int k=0;k<N;k++){
      bool onIJ=false; for(int p:ON[IJ]) if(p==k) onIJ=true; if(onIJ) continue;
      int lik=lineThrough(I,k), ljk=lineThrough(J,k);
      if(!inSig(clsI[lik],ci.Umask) || !inSig(clsJ[ljk],cj.Umask)) continue;
      nk++;
      Pencil PK=mkpencil(k); const std::vector<int>& TK=THRU[k];
      std::vector<int> pos(N,-1); for(int t=0;t<50;t++) pos[TK[t]]=pidx(par(PK,TK[t]));
      // projected sections
      std::vector<std::array<int,8>> proj; std::vector<int> pline;
      for(auto&s:secs){ bool th=false; for(int p:ON[s.line]) if(p==k) th=true; if(th) continue;
        std::array<int,8> q; for(int t=0;t<8;t++) q[t]=pos[lineThrough(k,s.pts[t])]; proj.push_back(q); pline.push_back(s.line); }
      int vi = (clsI[IJ]==0||clsI[lik]==0)?0:(clsI[IJ]==clsI[lik]?1:2);
      int vj = (clsJ[IJ]==0||clsJ[ljk]==0)?0:(clsJ[IJ]==clsJ[ljk]?1:2);
      int kbest=0; int pki=pos[lik], pkj=pos[ljk];
      for(int x=0;x<50;x++) for(int y=x+1;y<50;y++){
        const int* cl=UCLS[x][y];
        std::vector<std::pair<int,int>> hits; // (line, class)
        for(size_t q=0;q<proj.size();q++){ int c=cl[proj[q][0]]; if(!c) continue; bool ok=true; for(int t=1;t<8;t++) if(cl[proj[q][t]]!=c){ok=false;break;} if(ok) hits.push_back({pline[q],c}); }
        int vk = (cl[pki]==0||cl[pkj]==0)?0:(cl[pki]==cl[pkj]?1:2);
        int cs[3]={vi,vj,vk}; std::sort(cs,cs+3); int key=cs[0]*9+cs[1]*3+cs[2];
        for(int U=0;U<128;U+=2){ if(__builtin_popcount(U)!=2) continue;
          if(!inSig(cl[pki],U)||!inSig(cl[pkj],U)) continue;
          std::vector<int> ls; for(auto&h:hits) if(!((U>>h.second)&1)) ls.push_back(h.first);
          std::sort(ls.begin(),ls.end()); int cnt=std::unique(ls.begin(),ls.end())-ls.begin();
          if(cnt>kbest) kbest=cnt; if(cnt>catmax[key]) catmax[key]=cnt; }
      }
      hist[kbest]++; if(kbest>cmax) cmax=kbest;
    }
    printf("conf U_i %d axes_i %s U_j %d axes_j %s sections %zu max %d\n",ci.Umask,ci.A1==IJ?"A":"B",cj.Umask,cj.A1==IJ?"A":"B",secs.size(),cmax);
    fflush(stdout);
  }
  printf("k-instances %lld\n",nk);
  for(auto&h:hist) printf("hist %d %lld\n",h.first,h.second);
  const char*nm="ASD"; for(int q=0;q<27;q++) if(catmax[q]>=0) printf("cat %c%c%c max %d\n",nm[q/9],nm[q/3%3],nm[q%3],catmax[q]);
}
