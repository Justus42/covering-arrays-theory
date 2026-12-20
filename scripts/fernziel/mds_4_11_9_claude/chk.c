#include <stdio.h>
#include <string.h>
int L[91][10]; int inc[91][91]; int ADD[9][9],MUL[9][9];
int dirs[9], dl[9][9], npt, cnt[91]; long long ntup; int isaff[91];
void rec(int i){ if(i==9){ntup++;return;}
  for(int j=0;j<9;j++){int l=dl[i][j],ok=1;
    for(int k=0;k<10;k++){int p=L[l][k]; if(isaff[p]&&cnt[p]>=2){ok=0;break;}}
    if(!ok)continue; for(int k=0;k<10;k++){int p=L[l][k]; if(isaff[p])cnt[p]++;}
    rec(i+1); for(int k=0;k<10;k++){int p=L[l][k]; if(isaff[p])cnt[p]--;}}}
int main(){FILE*f=fopen("planes.txt","r"); char name[64];
  for(int pl=0;pl<4;pl++){ fscanf(f,"%63s",name); memset(inc,0,sizeof inc);
    for(int l=0;l<91;l++)for(int k=0;k<10;k++){fscanf(f,"%d",&L[l][k]);inc[L[l][k]][l]=1;}
    long long hist[1000]={0}; int mx=0,mn=1<<30;
    for(int li=0;li<91;li++) for(int pi=0;pi<10;pi++){ int P=L[li][pi];
      for(int p=0;p<91;p++) isaff[p]=!inc[p][li];
      int nd=0; for(int k=0;k<10;k++) if(L[li][k]!=P) dirs[nd++]=L[li][k];
      for(int d=0;d<9;d++){int c=0; for(int l=0;l<91;l++) if(l!=li&&inc[dirs[d]][l]) dl[d][c++]=l; if(c!=9)return 9;}
      memset(cnt,0,sizeof cnt); ntup=0; rec(0); hist[ntup]++; if(ntup>mx)mx=ntup; if(ntup<mn)mn=ntup;}
    printf("%s: Fahnen 910, Kandidaten min %d max %d; Verteilung:",name,mn,mx);
    for(int v=0;v<1000;v++) if(hist[v]) printf(" %d×%lld",v,hist[v]); printf("\n");}
  fclose(f);
  f=fopen("gf.txt","r"); for(int a=0;a<9;a++)for(int b=0;b<9;b++)fscanf(f,"%d",&ADD[a][b]); for(int a=0;a<9;a++)for(int b=0;b<9;b++)fscanf(f,"%d",&MUL[a][b]); fclose(f);
  int S[210][4],A[210][4]; f=fopen("rel.txt","r"); for(int r=0;r<210;r++){for(int j=0;j<4;j++)fscanf(f,"%d",&S[r][j]);for(int j=0;j<4;j++)fscanf(f,"%d",&A[r][j]);} fclose(f);
  long long holes=0; int w[10]={0};
  for(long long m=0;m<4782969;m++){ long long x=m; for(int j=3;j<10;j++){w[j]=x%9;x/=9;}
    int covered=0; for(int r=0;r<210&&!covered;r++){int s=0; for(int j=0;j<4;j++) s=ADD[s][MUL[A[r][j]][w[S[r][j]]]]; if(s==0)covered=1;}
    if(!covered) holes++; }
  printf("RS[10,3]_9: Woerter (0,0,0,*) ohne Viererübereinstimmung (Abstand >= 7): %lld von 4782969\n",holes);
  /* Kontrolle: Abstand >=6 existiert? (keine Fünferprüfung nötig) – stattdessen Kontrolle der Relationen: Codewort-Test */
  return 0;}
