#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
#define MAXR 16000
#define MAXCOL 10000
#define MAXP 64
#define NW ((MAXR+63)/64)
int q,n,m,B,D,nw,tgt,ex[64][2],rows[MAXR][MAXP],sup[MAXCOL][64],len[MAXCOL],P[1000],digits[MAXR][8];
unsigned char cap[MAXCOL];
uint64_t kills[MAXCOL][NW],all[NW];
unsigned long long nodes,limit;
static int ok(uint64_t *a,int i){return (a[i>>6]>>(i&63))&1;} 
static void set(uint64_t *a,int i){a[i>>6]|=1ull<<(i&63);}
static void unset(uint64_t *a,int i){a[i>>6]&=~(1ull<<(i&63));}
static void add(uint64_t *a,int i){unset(a,i);for(int j=0;j<D;j++){int c=rows[i][j];if(!--cap[c])for(int z=0;z<nw;z++)a[z]&=~kills[c][z];}}
static void undo(int i){for(int j=0;j<D;j++)cap[rows[i][j]]++;}
static int dfs(uint64_t*a,int t){
 if(++nodes>limit)return -1;
 if(t==tgt)return 1;
 int best=65,bu[64],v[64];
 for(int c=0;c<D*B;c++)if(cap[c]){
   int h=0;
   for(int j=0;j<len[c];j++){int s=sup[c][j];if(ok(a,s)){v[h++]=s;if(h>best)break;}}
   if(h<cap[c])return 0;
   if(h<best){best=h;memcpy(bu,v,h*sizeof(int));}
 }
 for(int z=0;z<best;z++){
   int i=bu[z];uint64_t aa[NW];memcpy(aa,a,nw*sizeof(uint64_t));add(aa,i);P[t]=i;
   int w=dfs(aa,t+1);undo(i);if(w)return w;
 }
 return 0;
}
static void report(){for(int i=0;i<tgt;i++){for(int k=0;k<n;k++)printf("%d",digits[P[i]][k]);printf(" ");}puts("");}
int main(int argc,char**argv){
 q=atoi(argv[1]);n=atoi(argv[2]);limit=strtoull(argv[3],0,10);m=1;for(int i=0;i<n;i++)m*=q;B=m/(q*q);tgt=B+1;nw=(m+63)/64;
 if(m>MAXR||q*q>64||n>8||tgt>1000)return 5;
 for(int i=0;i<n;i++)for(int j=i+1;j<n;j++){ex[D][0]=i;ex[D++][1]=j;}
 if(D*B>MAXCOL)return 5;
 for(int i=1;i<m;i++){
   set(all,i);int x=i;for(int j=0;j<n;j++){digits[i][j]=x%q;x/=q;}
   for(int j=0;j<D;j++){int k=0;for(int a=0;a<n;a++)if(a!=ex[j][0]&&a!=ex[j][1])k=k*q+digits[i][a];int c=B*j+k;rows[i][j]=c;sup[c][len[c]++]=i;set(kills[c],i);}
 }
 for(int i=0;i<B*D;i++)cap[i]=1+(i%B==0);
 int T[4][2]={{0,0},{0,1},{1,0},{1,2}};
 for(int i=0;i<4;i++)for(int j=0;j<4;j++){
   int x=(T[i][0]+q*T[j][0])*B,y=(T[i][1]+q*T[j][1])*B;
   if(!x||!y||x==y)continue;
   uint64_t aa[NW];memcpy(aa,all,nw*sizeof(uint64_t));add(aa,x);
   if(ok(aa,y)){add(aa,y);P[0]=x;P[1]=y;unsigned long long t=nodes;int w=dfs(aa,2);
     printf("root %d %d %d %d: %llu status %d\n",T[i][0],T[i][1],T[j][0],T[j][1],nodes-t,w);fflush(stdout);
     undo(y);if(w==1){report();return 0;}if(w==-1)return 2;
   }undo(x);
 }
 printf("NONE %llu\n",nodes);return 0;
}
