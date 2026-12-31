// Three-centre bound (Dreizentrenschranke) for passing Andre stars in a K-block, order 49.
// Usage: tri nu_i nu_j nu_k   (nu = |U|: 2 = low star passing via its small alternative carrier, 3 = halved star)
// Output: per normalised pair (i,j) the maximum over k; histogram; maximum per triangle category
//   A = one of the two other centres seen along an axis, S = both on one circle, D = on different circles.
// Centres i=(1:0:0), j=(0:1:0); affine points (a,b,1); direction from i = b, from j = a, line ij = infinity.
// Centre data: ordered axes (X1,X2) in PG(1,49), switched norm set U (|U|=nu), circle index
//   n(beta) = Norm(phi(beta)), phi = frame(X1, *, X2) (X1->0, X2->inf).
// Outer lines l (not through i,j) <-> affine maps a -> rho a + tau.  Good for (i,j): rho*Cj + tau = Ci
// for some non-switched circles Ci (at i), Cj (at j).  For a third centre k=(a0,b0) we count lines
// whose section beta is a non-switched circle at k for a common choice (axes_k, U_k) with
// directions to i (slope 0) and j (slope inf) in Sigma_k.
#include "gf.hpp"
#include <map>
#include <string>
struct Centre{ int X1,X2; int Umask; M2 phi; };
static Centre mkcentre(int X1,int X2,int Umask,int B=-1){
  Centre c; c.X1=X1;c.X2=X2;c.Umask=Umask;
  if(B<0){ B=0; while(B==X1||B==X2)B++; }
  c.phi=frame(X1,B,X2); return c;
}
static inline int cls(const Centre&c,int p){ // 0 = axis, else norm 1..6
  if(p==c.X1||p==c.X2) return 0; return NORM[appi(c.phi,p)]; }
static inline bool inSigma(const Centre&c,int p){ int n=cls(c,p); return n==0 || ((c.Umask>>n)&1); }
int main(int argc,char**argv){
  gf_init();
  int nui = argc>1? atoi(argv[1]) : 2;      // size of U at i (2 = low alternative, 3 = high)
  int nuj = argc>2? atoi(argv[2]) : nui;    // size of U at j
  int nuk = argc>3? atoi(argv[3]) : nui;    // size of U at k
  // forms at a centre with infinity in Sigma: axes (0,inf) [infinity axis] or (-1,0) [infinity on N=1 circle]
  // reduce: U ~ U*c (c in U^-1) and U ~ U^-1 * c ; keep canonical min under norm scaling and inversion
  auto mkforms=[&](int nu){
  std::vector<int> Us; // U containing 1: all subsets of size nu containing 1 (bits 1..6)
  for(int m=0;m<128;m+=2){ if(__builtin_popcount(m)!=nu) continue; if(!(m&2)) continue; Us.push_back(m);}
  std::vector<Centre> forms;
  // infinity on an axis (axes (0,inf)) or on a circle (axes (-1,0), phi(inf)=1).  AGL(1,49) normalises the
  // axes; the remaining norm scaling makes 1 in U.  All U containing 1 are kept (no further reduction).
  for(int U:Us) forms.push_back(mkcentre(0,49,U));
  for(int U:Us) forms.push_back(mkcentre(NEG[1],0,U,49));
  for(auto&f:forms){ int s=0; for(int p=0;p<50;p++) s+=inSigma(f,p); if(!inSigma(f,49)||s!=2+8*nu){fprintf(stderr,"form bad\n");exit(2);} }
  return forms; };
  std::vector<Centre> formsI=mkforms(nui), formsJ=mkforms(nuj);
  std::vector<int> Uk; for(int m=0;m<128;m+=2) if(__builtin_popcount(m)==nuk) Uk.push_back(m);
  printf("nu_i %d nu_j %d nu_k %d forms_i %zu forms_j %zu\n",nui,nuj,nuk,formsI.size(),formsJ.size());
  int globalmax=-1; static int catmax[27]; for(int q=0;q<27;q++)catmax[q]=-1; long long totalk=0; std::map<int,long long> hist;
  std::vector<int> pairA(1225),pairB(1225); { int t=0; for(int x=0;x<50;x++)for(int y=x+1;y<50;y++){pairA[t]=x;pairB[t]=y;t++;} }
  std::vector<int> pid(2500,-1); for(int t=0;t<1225;t++) pid[pairA[t]*50+pairB[t]]=t;
  // pair centres for k-axes
  std::vector<Centre> kc(1225); for(int t=0;t<1225;t++) kc[t]=mkcentre(pairA[t],pairB[t],0);
  for(size_t fi=0;fi<formsI.size();fi++) for(size_t fj=0;fj<formsJ.size();fj++){
    const Centre&ci=formsI[fi]; const Centre&cj=formsJ[fj];
    uint64_t Ci[7]={0},Cj[7]={0};
    for(int p=0;p<49;p++){int n=cls(ci,p); if(n&&!((ci.Umask>>n)&1)) Ci[n]|=1ULL<<p; n=cls(cj,p); if(n&&!((cj.Umask>>n)&1)) Cj[n]|=1ULL<<p;}
    // good (line, beta) entries
    struct E{int rho,tau,nj;}; std::vector<E> ent; std::vector<int> linesSeen;
    for(int rho=1;rho<49;rho++)for(int tau=0;tau<49;tau++){
      for(int nj=1;nj<7;nj++){ if(!Cj[nj]) continue; uint64_t img=0;
        for(int a=0;a<49;a++) if((Cj[nj]>>a)&1) img|=1ULL<<ADD[MUL[rho][a]][tau];
        for(int ni=1;ni<7;ni++) if(Ci[ni]==img){ ent.push_back({rho,tau,nj}); }
      }
    }
    std::vector<char> lineflag(49*49,0); int nlines=0; for(auto&e:ent){ if(!lineflag[e.rho*49+e.tau]){lineflag[e.rho*49+e.tau]=1;nlines++;} }
    int combomax=-1; long long combok=0;
    for(int a0=0;a0<49;a0++){ if(!inSigma(cj,a0)) continue;
     for(int b0=0;b0<49;b0++){ if(!inSigma(ci,b0)) continue;
      combok++;
      // entries: (pair, line) -> mask of norms (relative to kc[pair].phi)
      std::vector<std::pair<int,int>> rec; rec.reserve(ent.size()*21); // key = pair*4096+lineid , value bit
      std::vector<uint32_t> keys; keys.reserve(ent.size()*21);
      for(auto&e:ent){
        if(ADD[MUL[e.rho][a0]][e.tau]==b0) continue; // line through k
        int P[8],np=0; uint64_t Pm=0; bool hasInf=false;
        for(int a=0;a<49;a++) if((Cj[e.nj]>>a)&1){
          int dy=sub(ADD[MUL[e.rho][a]][e.tau],b0), dx=sub(a,a0);
          int s=idx(H{dy,dx}); P[np++]=s; if(s==49)hasInf=true; else Pm|=1ULL<<s; }
        if(np!=8){fprintf(stderr,"np\n");return 2;}
        M2 h=frame(P[0],P[1],P[2]); M2 hi=inv(h);
        for(int t=0;t<8;t++){ int v=appi(h,P[t]); if(v!=49 && v>=7){fprintf(stderr,"not Baer\n");return 2;} }
        for(int x=0;x<50;x++){
          bool inP = (x==49)?hasInf:((Pm>>x)&1); if(inP) continue;
          H hx=app(h,hom(x)); H cx{CONJ[hx.u],CONJ[hx.v]}; int y=idx(app(hi,cx));
          if(y==x){fprintf(stderr,"fixed outside\n");return 2;}
          if(x>y) continue;
          int t=pid[x*50+y]; const Centre&K=kc[t];
          int n=cls(K,P[0]); for(int q=1;q<8;q++) if(cls(K,P[q])!=n){fprintf(stderr,"not circle\n");return 2;}
          keys.push_back((uint32_t)t<<16 | (uint32_t)(e.rho*49+e.tau)<<3 | (uint32_t)n);
        }
      }
      std::sort(keys.begin(),keys.end());
      int kmax=0, bestX=-1, bestU=0;
      auto vcat=[&](int c1,int c2){ return (c1==0||c2==0)?0:(c1==c2?1:2); }; // 0=A 1=S 2=D
      int cati=vcat(cls(ci,49),cls(ci,b0)), catj=vcat(cls(cj,49),cls(cj,a0));
      size_t s=0;
      while(s<keys.size()){
        int t=keys[s]>>16; size_t e2=s; while(e2<keys.size() && (int)(keys[e2]>>16)==t) e2++;
        const Centre&K=kc[t];
        int c0=cls(K,0), cinf=cls(K,49);
        for(int U:Uk){
          if(c0 && !((U>>c0)&1)) continue; if(cinf && !((U>>cinf)&1)) continue;
          int cnt=0; int last=-1;
          for(size_t r=s;r<e2;r++){ int line=(keys[r]>>3)&0x1fff; int n=keys[r]&7; if((U>>n)&1) continue; if(line!=last){cnt++;last=line;} }
          if(cnt>kmax){ kmax=cnt; bestX=t; bestU=U; }
          { int ck=vcat(c0,cinf); int cs[3]={cati,catj,ck}; std::sort(cs,cs+3); int key=cs[0]*9+cs[1]*3+cs[2]; if(cnt>catmax[key]) catmax[key]=cnt; }
        }
        s=e2;
      }
      if(getenv("DBG") && kmax>=atoi(getenv("DBG"))) printf("K %zu %zu a0 %d b0 %d cli %d clj %d X (%d,%d) clk0 %d clkinf %d U %d cnt %d\n",fi,fj,a0,b0,cls(ci,b0),cls(cj,a0),pairA[bestX],pairB[bestX],cls(kc[bestX],0),cls(kc[bestX],49),bestU,kmax);
      hist[kmax]++; if(kmax>combomax) combomax=kmax;
     }}
    totalk+=combok; if(combomax>globalmax) globalmax=combomax;
    printf("combo %zu %zu Ui %d Uj %d axes_i (%d,%d) axes_j (%d,%d) entries %zu lines %d k %lld max %d\n",fi,fj,ci.Umask,cj.Umask,ci.X1,ci.X2,cj.X1,cj.X2,ent.size(),nlines,combok,combomax);
  }
  printf("total k %lld\n",totalk);
  for(auto&h:hist) printf("hist %d %lld\n",h.first,h.second);
  printf("MAX %d\n",globalmax);
  const char*nm="ASD"; for(int q=0;q<27;q++) if(catmax[q]>=0) printf("cat %c%c%c max %d\n",nm[q/9],nm[q/3%3],nm[q%3],catmax[q]);
}
