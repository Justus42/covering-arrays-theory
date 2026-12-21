#include <stdio.h>
#include <stdlib.h>
int ADD[9][9],MUL[9][9];
int main(int c,char**v){int k=atoi(v[1]); char fn[32]; sprintf(fn,"rel%d.txt",k);
 FILE*f=fopen("gf.txt","r");for(int a=0;a<81;a++)if(fscanf(f,"%d",&ADD[a/9][a%9])!=1)return 1;for(int a=0;a<81;a++)if(fscanf(f,"%d",&MUL[a/9][a%9])!=1)return 1;fclose(f);
 static int S[400][6],A[400][6]; int n=0; f=fopen(fn,"r"); while(1){int ok=1; for(int j=0;j<=k;j++) if(fscanf(f,"%d",&S[n][j])!=1){ok=0;break;} if(!ok)break; for(int j=0;j<=k;j++) if(fscanf(f,"%d",&A[n][j])!=1)return 2; n++;} fclose(f);
 long long tot=1; for(int i=k;i<10;i++) tot*=9; long long holes=0; int w[10]={0};
 for(long long m=0;m<tot;m++){long long x=m; for(int j=k;j<10;j++){w[j]=x%9;x/=9;} int cov=0;
  for(int r=0;r<n&&!cov;r++){int s=0; for(int j=0;j<=k;j++) s=ADD[s][MUL[A[r][j]][w[S[r][j]]]]; if(!s)cov=1;} if(!cov)holes++;}
 printf("PRS(10,%d)_9: %d Relationen, Woerter mit Abstand >= %d, d.h. Uebereinstimmung <= k (nach Verschiebung, %lld geprueft): %lld\n",k,n,10-k,tot,holes);}
