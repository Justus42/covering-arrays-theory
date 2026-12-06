/* kern_lines.c : line statistics of a coloring f of the kernel K (C99, std only).
   usage: kern_lines q gtype < f.bin   (gtype 0 = Z_q, 1 = Z2xZ2 with XOR; f.bin = q^q bytes, colors 0..q-1)
   index of a = sum_{t<q} a_t q^t (a_t = coordinate t+1); coordinate q+1 = -(sum). */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int q, gt;
static int add(int x,int y){return gt? (x^y):(x+y)%q;}
static int neg(int x){return gt? x:(q-x)%q;}
int main(int argc,char**argv){
  q=atoi(argv[1]); gt=atoi(argv[2]);
  long N=1; for(int i=0;i<q;i++) N*=q;
  unsigned char*f=malloc(N); if(fread(f,1,N,stdin)!=(size_t)N){fprintf(stderr,"short read\n");return 1;}
  long st[16]; st[0]=1; for(int i=1;i<q;i++) st[i]=st[i-1]*q;
  int J=q*(q+1)/2; long *Uij=calloc(J,sizeof(long)); long *h=calloc((size_t)J*q,sizeof(long));
  long E=0,U=0,nbij=0,ncon=0,noth=0; int d=0;
  for(int i=0;i<=q;i++) for(int j=i+1;j<=q;j++,d++){
    /* coordinates i,j are 0-based; j==q means the dependent coordinate */
    for(long idx=0;idx<N;idx++){
      if((idx/st[i])%q!=0) continue;
      int m[8]={0};
      int ai=0, aj = (j<q)? (int)((idx/st[j])%q):0;
      long base = idx - (j<q? aj*st[j]:0);
      for(int g=0;g<q;g++){
        long p = base + (long)add(ai,g)*st[i] + (j<q? (long)add(aj,neg(g))*st[j]:0);
        m[f[p]]++;
      }
      long cl=0; int miss=0,mx=0;
      for(int c=0;c<q;c++){ cl+=(long)m[c]*(m[c]-1)/2; if(!m[c]){miss++; h[(size_t)d*q+c]++;} if(m[c]>mx)mx=m[c]; }
      E+=cl; U+=miss; Uij[d]+=miss;
      if(mx==1) nbij++; else if(mx==q) ncon++; else noth++;
    }
  }
  printf("E %ld\nU %ld\nTYPES %ld %ld %ld\nUIJ",E,U,nbij,ncon,noth);
  for(int x=0;x<J;x++) printf(" %ld",Uij[x]); printf("\nH");
  for(int x=0;x<J*q;x++) printf(" %ld",h[x]); printf("\n");
  return 0;
}
