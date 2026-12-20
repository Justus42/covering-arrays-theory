#include <stdio.h>
int ADD[9][9],MUL[9][9];
int main(){FILE*f=fopen("gf.txt","r");for(int a=0;a<9;a++)for(int b=0;b<9;b++)if(fscanf(f,"%d",&ADD[a][b])!=1)return 1;for(int a=0;a<9;a++)for(int b=0;b<9;b++)if(fscanf(f,"%d",&MUL[a][b])!=1)return 1;fclose(f);
 int S[210][4],A[210][4],n=0; f=fopen("rel.txt","r"); for(int r=0;r<210;r++){int s[4],a[4];for(int j=0;j<4;j++)if(fscanf(f,"%d",&s[j])!=1)return 1;for(int j=0;j<4;j++)if(fscanf(f,"%d",&a[j])!=1)return 1; if(s[3]==9)continue; for(int j=0;j<4;j++){S[n][j]=s[j];A[n][j]=a[j];} n++;}
 long long holes=0; int w[9]={0};
 for(long long m=0;m<531441;m++){long long x=m;for(int j=3;j<9;j++){w[j]=x%9;x/=9;} int c=0;
  for(int r=0;r<n&&!c;r++){int s=0;for(int j=0;j<4;j++)s=ADD[s][MUL[A[r][j]][w[S[r][j]]]]; if(!s)c=1;} if(!c)holes++;}
 printf("Kontrolle RS[9,3]_9 (ohne Unendlich-Spalte), %d Relationen: Woerter mit Abstand >= 6: %lld (erwartet > 0)\n",n,holes);}
