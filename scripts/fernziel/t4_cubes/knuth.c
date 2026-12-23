// Knuth estimate (random probes, fixed seed) of the number of normalised
// rims for K_N (N even); used for the q = 11 estimate in T4_CUBES_OPUS.md
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
int N, NE, E[64][2];
int main(int argc,char**argv){
  N=atoi(argv[1]); long probes=atol(argv[2]); srand(12345);
  for(int a=1;a<N;a++)for(int b=a+1;b<N;b++){E[NE][0]=a;E[NE][1]=b;NE++;}
  double sum=0, sum2=0;
  for(long p=0;p<probes;p++){
    unsigned used[16]={0}; int sz[16]={0};
    for(int B=1;B<N;B++){used[0]|=1u<<(B-1);used[B]|=1u<<(B-1);sz[B-1]++;}
    double w=1; int ok=1;
    for(int i=0;i<NE;i++){
      int a=E[i][0],b=E[i][1],opt[16],no=0;
      for(int c=0;c<N;c++) if(!((used[a]|used[b])>>c&1)) opt[no++]=c;
      if(!no){ok=0;break;}
      int c=opt[rand()%no]; w*=no; used[a]|=1u<<c; used[b]|=1u<<c; sz[c]++;
    }
    if(ok) for(int c=0;c<N;c++) if(sz[c]<N/2-1) ok=0;
    double x= ok? w:0; sum+=x; sum2+=x*x;
  }
  double m=sum/probes, sd=sqrt(sum2/probes-m*m)/sqrt(probes);
  printf("N=%d estimate %.4g +- %.2g (probes %ld)\n",N,m,sd,probes);
}
