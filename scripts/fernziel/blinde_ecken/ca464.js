
'use strict';
function run(){
const pop=new Uint8Array(65536), rm=new Uint8Array(65536),cm=new Uint8Array(65536);
for(let s=1;s<65536;s++){let i=31-Math.clz32(s&-s);pop[s]=1+pop[s&(s-1)];rm[s]=rm[s&(s-1)]|1<<(i>>2);cm[s]=cm[s&(s-1)]|1<<(i&3);}
const cross=new Uint16Array(65536);const masks=Array.from({length:7},()=>[]), reps=masks.map(()=>[]);
for(let s=1;s<65536;s++){let m=pop[s],R=rm[s],C=cm[s];if(m<=6)masks[m].push(s);if((m===2||m===3)&&pop[R]===m&&pop[C]===m)for(let y=0;y<4;y++)for(let z=0;z<4;z++)if(!(R>>y&1)&&!(C>>z&1))cross[s]|=1<<(4*y+z);}
const perms=[];for(let a=0;a<4;a++)for(let b=0;b<4;b++)for(let c=0;c<4;c++)for(let d=0;d<4;d++)if(new Set([a,b,c,d]).size===4)perms.push([a,b,c,d]);
for(let m=1;m<=6;m++)for(let s of masks[m]){let good=true;outer:for(let p of perms)for(let q of perms){let u=0,v=s;while(v){let i=31-Math.clz32(v&-v);v&=v-1;u|=1<<(4*p[i>>2]+q[i&3]);}if(u<s){good=false;break outer;}}if(good)reps[m].push(s);}
const best=Array(6).fill(Infinity),bounds=Array(6).fill(Infinity),R=Array(6).fill(null),n=Array(6).fill(0);
const b=new Int32Array(4),c=new Int32Array(4),d=new Int32Array(4);
function alt(x0,x1,x2,x3,u,k){
 const all=rm[x0]|rm[x1]|rm[x2]|rm[x3], all2=cm[x0]|cm[x1]|cm[x2]|cm[x3]; if(all!==15||all2!==15)return;
 n[k]++;
 b[0]=x0;b[1]=x1;b[2]=x2;b[3]=x3;c.fill(0);d.fill(0);
 let uv=0,uw=0;
 for(let x=0;x<4;x++){let v=b[x];uv|=rm[v]<<(4*x);uw|=cm[v]<<(4*x);while(v){let i=31-Math.clz32(v&-v);v&=v-1;c[i>>2]|=1<<(4*x+(i&3));d[i&3]|=1<<(4*x+(i>>2));}}
 let Z=0,B=0,A=0;
 for(const f of [b,c,d]) {let g=f[0]|f[1]|f[2]|f[3];for(let i=0;i<4;i++){let s=f[i];Z+=5*pop[s]-4-pop[rm[s]]*pop[cm[s]];B+=pop[cross[s]];A+=pop[cross[s]&g];}}
 const r=3*(k+4)-pop[u]-pop[uv]-pop[uw];
 let tr=0;for(let i=0;i<4;i++)for(let v=rm[b[i]];v;v&=v-1){let y=31-Math.clz32(v&-v);tr+=pop[cm[b[i]]&(u>>(4*y))&15];}
 let T=tr-k-4,S=5*Z+10*T-8*r-20*k;
 const score=B-4*A+2*S-k;if(score<best[k]){best[k]=score;R[k]={Z,T,r,S,B,A,x0,x1,x2,x3};}
 
}
function part(p,left,L){if(p.length===4){if(left)return;let [a,b,c,d]=p,k=a+b+c+d-4;for(let x of reps[a])for(let y of masks[b])for(let z of masks[c])for(let w of masks[d])alt(x,y,z,w,x|y|z|w,k);return;}for(let i=1;i<=L&&i<=left;i++)part([...p,i],left-i,i);}
for(let m=5;m<=9;m++)part([],m,6);
return {best:best.slice(1),R:R.slice(1),n:n.slice(1),bounds:bounds.slice(1)};
}
const result=run();
const expected=[540,15849,249172,3220509,12808552];
if(result.best.some(x=>x<0)||result.n.some((x,i)=>x!==expected[i])) throw new Error(JSON.stringify(result));
console.log(JSON.stringify({minimum:result.best, counts:result.n, witnesses:result.R},null,2));
