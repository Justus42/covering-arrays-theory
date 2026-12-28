/* full F_17 projective quadratic scan; no solver */
#include <stdio.h>
#include <stdlib.h>
#include <assert.h>
#include <string.h>
#define P 17
static int a[60][6], N, sq[P];
static void scan(int lim, int control) {
 long total=0, count=0,rank1=0,bad=0;
 int ex[6]={0};
 for(int j=0;j<6;j++){
  int n=1;for(int i=j+1;i<6;i++)n*=P;
  for(int m=0;m<n;m++){
   total++;
   int f[6]={0};f[j]=1;int t=m;
   for(int i=j+1;i<6;i++){f[i]=t%P;t/=P;}
   /* a projective form has a square-valued scalar multiple iff all
      nonzero values have the same quadratic character. */
   int yes=1,no=1;
   for(int i=0;i<lim;i++){
    int v=0;for(int k=0;k<6;k++)v+=f[k]*a[i][k];v%=P;
    if(v){yes&=sq[v];no&=!sq[v];}if(!yes&&!no)break;
   }
   if(!yes&&!no)continue;
   count++;
   int M[3][3]={{f[0],9*f[3]%P,9*f[4]%P},
                 {9*f[3]%P,f[1],9*f[5]%P},
                 {9*f[4]%P,9*f[5]%P,f[2]}};
   int r1=1;
   for(int i=0;i<3;i++)for(int j=i+1;j<3;j++)
    for(int k=0;k<3;k++)for(int l=k+1;l<3;l++)
     if((M[i][k]*M[j][l]-M[i][l]*M[j][k])%P)r1=0;
   if(r1)rank1++;else{bad++;if(bad==1)memcpy(ex,f,sizeof ex);}
  }
 }
 assert(total==1508598);
 printf("normals=%d forms=%ld candidates=%ld rank1=%ld rank>=2=%ld",lim,total,count,rank1,bad);
 if(control){assert(bad>0);printf(" example=");for(int k=0;k<6;k++)printf("%d%s",ex[k],k==5?"":",");}
 else assert(count==307 && rank1==307 && bad==0);
 puts("");
}
int main(void){
 int x,y,z;for(int i=0;i<P;i++)sq[i*i%P]=1;
 while(scanf("%d %d %d",&x,&y,&z)==3){assert(N<60);
  a[N][0]=x*x%P;a[N][1]=y*y%P;a[N][2]=z*z%P;
  a[N][3]=x*y%P;a[N][4]=x*z%P;a[N][5]=y*z%P;N++;}
 assert(N==60);
 scan(N,0);scan(2,1);return 0;
}
