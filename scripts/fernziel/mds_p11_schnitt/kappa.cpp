// kappa-Lemma auf W-Ebene: aktive Ziele a und b. Fuer jede Klasse s in {2|10,3|9,4|8,5|7,6}
// muessen alle 55 Zeilen (D,s) eine zulaessige nichtdiagonale Zerlegung haben, fuer mindestens eine Klasse.
#include "decomp.h"
static int K; static V A_,B_;
static inline bool okl(int l){ return l==0 || ORBORTH[l] || l>=K; }
static int cls(int s){ // s in 2..10 -> Klasse 0..4 ueber {s,1-s}
  int t=md(1-s); int m=min(s,t); // Paare (2,10),(3,9),(4,8),(5,7),(6,6)
  return m-2; }
// Rueckgabe: Bitmaske der Klassen, die voll gedeckt sind
static int test_target(const V &w, vector<int>*mincov=nullptr){
  auto d=decompose(w); V wn=pnorm(w);
  // Zeilen (D,c): gedeckt?
  static bool cov[55][5]; memset(cov,0,sizeof cov);
  for(auto&p:d){ const V&x=p.first,&y=p.second; if(pnorm(x)==wn||pnorm(y)==wn) continue; // diagonal
    if(!(okl(pairorb(x,y))&&okl(pairorb(A_,x))&&okl(pairorb(A_,y))&&okl(pairorb(B_,x))&&okl(pairorb(B_,y)))) continue;
    int k=0; for(int i=0;i<11;i++) for(int j=0;j<i;j++){ int wd=md(w[i]-w[j]); int yd=md(y[i]-y[j]); int s=yd*INV[wd]%11; assert(s!=0&&s!=1); cov[k][cls(s)]=true; k++; } }
  int mask=0; for(int c=0;c<5;c++){ bool all=true; for(int k=0;k<55;k++) if(!cov[k][c]) all=false; if(all) mask|=1<<c; }
  return mask; }
int main(int argc,char**argv){ init_inv(); init_orbits(); for(int i=0;i<11;i++) A_[i]=i;
  int lo=atoi(argv[1]), hi=atoi(argv[2]); int nk=0, kill=0;
  for(K=lo;K<=hi && K<(int)ORBREP.size();K++){ if(ORBORTH[K]) continue; B_=ORBREP[K]; nk++;
    int ma=test_target(A_), mb=test_target(B_);
    if(!ma||!mb){ kill++; printf("k %d faellt: maske a %d b %d\n",K,ma,mb);} 
    else if(argc>3) printf("k %d maske a %d b %d\n",K,ma,mb); }
  printf("Bereich %d..%d: Anker %d, durch kappa faellt %d\n",lo,hi,nk,kill); }
