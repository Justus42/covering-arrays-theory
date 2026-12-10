# Anhang zur Gegenlese GERADENEINFACH (ChatGPT): vollständiger Code und unveränderte Rohausgabe

Nachgereicht, da der Code-Anhang in `R3_TQ_GEGENLESE_GERADENEINFACH_CHATGPT.md` (Chat-Export) abgeschnitten ist.

```javascript
const ref="0030f9bd97c2692e8de8254beb92e18f6b20a644",
      path="table/arrays/CA_4250_5_7_5.txt";

const r=await tools.mcp__GitHub__fetch_file({
 repository_full_name:"chrispbsmolen/ca-tools",
 ref,path
});
const raw=r.result.content;

function check(raw){
 const q=5,n=7,Q=q**n,B=q**(n-2),J=n*(n-1)/2;
 const p=Array.from({length:n},(_,i)=>q**i);
 const digit=(x,i)=>Math.floor(x/p[i])%q, base=(x,i)=>x-digit(x,i)*p[i];
 const key=(x,i)=>i*Q+base(x,i);
 const ok=(v,msg)=>{if(!v)throw Error(msg)};
 const rows=raw.trim().split(/\r?\n/).map(s=>s.trim().split(/\s+/).map(Number));
 ok(rows.every(r=>r.length===n&&r.every(a=>Number.isInteger(a)&&a>=0&&a<q)),"alphabet");
 const S=new Set(rows.map(r=>r.reduce((s,a,i)=>s+a*p[i],0)));
 ok(S.size===rows.length&&S.size===4250,"rows");
 const occ=new Uint8Array(n*Q), D=new Uint8Array(n*Q), lam=new Int16Array(n*Q);
 const lines=[];for(let i=0;i<n;i++)for(let x=0;x<Q;x++)if(digit(x,i)===0)lines.push(key(x,i));
 for(const x of S)for(let i=0;i<n;i++)occ[key(x,i)]++;
 ok(lines.every(k=>occ[k]<=1),"line simplicity");
 const F=[], lookup=Array.from({length:n},()=>Array(n));
 const faceHist=Array(q+1).fill(0);
 let W=0,excess=0,L=0;
 for(let i=0;i<n;i++)for(let j=i+1;j<n;j++){
  const m=new Uint8Array(Q);lookup[i][j]=m;
  for(const x of S)m[base(base(x,i),j)]++;
  for(let x=0;x<Q;x++)if(digit(x,i)===0&&digit(x,j)===0){
   const a=m[x];ok(a>=1&&a<=q,"face size");faceHist[a]++;W+=a*(a-1);excess+=a-1;
   if(a<2)continue;
   const ks=[];for(let u=0;u<q;u++)ks.push(key(x+u*p[j],i),key(x+u*p[i],j));
   ok(ks.reduce((s,k)=>s+occ[k],0)===2*a,"TP");
   for(const k of ks){D[k]++;lam[k]+=a-1;}
   F.push({i,j,x,a,ks});L+=(3*a-q)*(q-2*a+1);
  }
 }
 const types=Array(n+1).fill(0),T=new Int8Array(Q).fill(-1),uniqueDir=new Int8Array(Q).fill(-1);
 const theta=new Int32Array(n*Q),n0=new Uint8Array(n*Q),n1=new Uint8Array(n*Q),hi=new Uint8Array(n*Q);
 let V=0,Psi=0,tw=0,source=0,target=0,Y=0,image=0,lowerFails=0,typBound=0,cellFails=0;
 for(let x=0;x<Q;x++)if(!S.has(x)){
  const dirs=[];for(let i=0;i<n;i++)if(occ[key(x,i)])dirs.push(i);
  const t=dirs.length;T[x]=t;types[t]++;
  if(t>=2){V+=t-1;tw+=t*(t-1);}
  if(t>=3){Psi+=(t-1)*(t-2)/2;typBound+=(t-2)*(n-t*t);for(const i of dirs)lowerFails+=+(D[key(x,i)]<t-1);}
  if(t===1){const i=dirs[0];uniqueDir[x]=i;source+=D[key(x,i)];
   for(let j=0;j<n;j++)if(j!==i&&D[key(x,j)]){
    target++;const a=lookup[Math.min(i,j)][Math.max(i,j)][base(base(x,i),j)];
    if(a===1)Y++;else image++;
   }
  }
  for(let i=0;i<n;i++){const k=key(x,i);theta[k]+=Math.max(0,t-2);n0[k]+=+(t===0);n1[k]+=+(t===1);hi[k]+=+(t>=2);}
 }
 let cellTotal=0;const cellMultiplicity=new Uint8Array(Q);
 for(const {i,j,x,a} of F){
  let count=0;
  for(let u=0;u<q;u++)for(let v=0;v<q;v++){
   const y=x+u*p[i]+v*p[j];
   if(!S.has(y)&&occ[key(y,i)]&&occ[key(y,j)]){count++;cellMultiplicity[y]++;}
  }
  ok(count===a*(a-1),"face cells");cellTotal+=count;
 }
 for(let x=0;x<Q;x++)if(T[x]>=0)cellFails+=+(cellMultiplicity[x]!==T[x]*(T[x]-1)/2);
 let C1fails=0,thetaTyp=0,thetaD2=0,part2=0,B0=0,sourceLines=0,targetLines=0;
 for(const k of lines){
  const s=q-1-lam[k];
  if(occ[k]){
   C1fails+=+(hi[k]!==lam[k]-theta[k]||n1[k]!==s+theta[k]||n0[k]!==0);
   thetaTyp-=D[k]*theta[k];sourceLines+=D[k]*n1[k];
  }else{
   C1fails+=+(hi[k]!==1+lam[k]+n0[k]-theta[k]||n1[k]+2*n0[k]!==s+theta[k]);
   if(D[k]){thetaTyp+=theta[k];thetaD2+=(2-D[k])*s;B0+=2*n0[k];targetLines+=n1[k];}
  }
 }
 for(const {a,ks} of F)for(const k of ks)part2+=(occ[k]?2:-1)*(lam[k]-2*(a-1));
 const d=S.size-B,K=q*q+q-1,thetaPart=part2/2,thetaD=thetaD2/2;
 const priceLeft=d*(2*J*(W/(J*d))/(tw/V)-K),priceRight=(q-1)*B+types[0];
 const priceCrossLeft=W*V-K*d*(tw/2),priceCrossRight=priceRight*(tw/2);
 ok(C1fails===0&&lowerFails===0&&cellFails===0,"local checks");
 ok(source===sourceLines&&target===targetLines&&image===source&&target===image+Y,"E");
 ok(W===cellTotal&&W===tw/2&&excess===J*d&&V===(q-1)*B+K*d+types[0],"balance");
 ok(W===(q-1)*B+K*d+types[0]+Psi,"B*");
 ok(L+B0+Y===thetaTyp+thetaPart+thetaD&&thetaTyp<=typBound,"L*");
 ok(priceCrossLeft===priceCrossRight,"P exact");
 text("input "+JSON.stringify({q,n,N:S.size,B,J,d,lines:lines.length,faceHist,types}));
 text("local "+JSON.stringify({C1fails,lowerFails,cellFails,cellTotal}));
 text("E "+JSON.stringify({source,sourceLines,target,targetLines,image,Y}));
 text("L "+JSON.stringify({L,B0,thetaTyp,thetaPart,thetaD,typBound,left:L+B0+Y,right:thetaTyp+thetaPart+thetaD}));
 text("B "+JSON.stringify({W,excess,V,Psi,left:W,right:(q-1)*B+K*d+types[0]+Psi}));
 text("P "+JSON.stringify({TbarNumerator:tw,TbarDenominator:V,mtildeNumerator:W,mtildeDenominator:J*d,priceLeft,priceRight,priceCrossLeft,priceCrossRight}));
 text("ALL CHECKS PASSED");
}
text("INPUT "+path+" "+r.result.sha);
check(raw);```

## Rohausgabe

```text
INPUT table/arrays/CA_4250_5_7_5.txt 4f4858081773adae81940662b027aeaf4732611d
input {"q":5,"n":7,"N":4250,"B":3125,"J":21,"d":1125,"lines":109375,"faceHist":[0,47750,12375,5250,250,0],"types":[0,40625,23500,7750,1875,125,0,0]}
local {"C1fails":0,"lowerFails":0,"cellFails":0,"cellTotal":59250}
E {"source":45125,"sourceLines":45125,"target":113750,"targetLines":113750,"image":45125,"Y":68625}
L {"L":21250,"B0":0,"thetaTyp":-154375,"thetaPart":178875,"thetaD":65375,"typBound":-56000,"left":89875,"right":89875}
B {"W":59250,"excess":23625,"V":45125,"Psi":14125,"left":59250,"right":59250}
P {"TbarNumerator":118500,"TbarDenominator":45125,"mtildeNumerator":59250,"mtildeDenominator":23625,"priceLeft":12500.000000000004,"priceRight":12500,"priceCrossLeft":740625000,"priceCrossRight":740625000}
ALL CHECKS PASSED
```
