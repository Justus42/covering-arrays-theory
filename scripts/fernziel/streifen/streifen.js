
const assert=require("node:assert/strict");
const mod=(x,q)=>((x%q)+q)%q;
function set(q,c,swap){const S=[];for(let i=0;i<q**(q-1);i++){let j=i,x=[];for(let k=0;k<q-1;k++){x.push(j%q);j=j/q|0;} x.push(mod(c-x.reduce((a,b)=>a+b,0),q));let u=mod(x.reduce((a,b,i)=>a+i*b,0),q);if(swap&&x[0]<2)x[0]=1-x[0];S.push([u,...x]);}return S;}
function test(q){
const A=set(q,0,false),B=set(q,1,true),Q=q**(q-2);
const key=x=>x.join(','),proj=(x,i,j)=>key(x.filter((_,k)=>k!==i&&k!==j));
for(const S of[A,B])for(let i=0;i<=q;i++)for(let j=i+1;j<=q;j++)assert.equal(new Set(S.map(x=>proj(x,i,j))).size,q**(q-1));
const oldA=new Map(A.map(x=>[key(x.slice(1)),x[0]]));let c=Array(q).fill(0);
for(const x of B)if(oldA.has(key(x.slice(1)))){assert.equal(oldA.get(key(x.slice(1))),x[0]);c[x[0]]++;}
assert(c.every(v=>v===Q/q));assert(c.reduce((a,b)=>a+b,0)===Q);
return {q,rowsPerStrip:A.length,overlap:Q,overlapPerEqualLabel:Q/q,oldWordsMissingFromPairDisjointIdeal:Q};
}
console.log([3,5,7].map(test));
