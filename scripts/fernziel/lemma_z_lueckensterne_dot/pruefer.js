'use strict';
const assert=require('node:assert/strict');
const word=(q,n,j)=>Array.from({length:n},(_,i)=>Math.floor(j/q**i)%q);
const key=(q,r,omit=[])=>r.reduce((k,v,i)=>omit.includes(i)?k:q*k+v,0);
const b=(q,s,x)=>[x.reduce((z,v)=>z+v,0)%q,x.reduce((z,v,i)=>z+s[i]*v,0)%q];
const dist2=(q,A,n)=>{for(let i=0;i<n+2;i++)assert.equal(new Set(A.map(r=>key(q,r,[i]))).size,A.length);};
function slice(q,s,twins){
  const n=s.length,m=1+Math.floor((q-1)/3),R=[],E=[];
  for(let k=0;k<q**n;k++){
    const x=word(q,n,k);
    if(twins&&((x[2]&&x[3])||(x[4]&&x[5])))continue;
    R.push([...x,...b(q,s,x)]);
  }
  for(let t=1;t<m;t++)E.push([t,t,...Array(n).fill(0)]);
  const A=R.concat(E);
  dist2(q,A,n);
  const omit=twins?[[2,4],[2,5],[3,4],[3,5]]:[[]];
  let p=0;
  for(const f of omit){
    const T=A.filter(r=>f.every(i=>!r[i]));
    assert.equal(T.length,q**(n-f.length)+m-1);
    for(let i=0;i<n+2;i++)for(let j=i+1;j<n+2;j++)if(!f.includes(i)&&!f.includes(j)){
      assert.equal(new Set(T.map(r=>key(q,r,[...f,i,j]))).size,q**(n-f.length));p++;
    }
  }
  const C=R.filter(r=>r[0]<m&&r[1]<m&&r[0]!==r[1]&&r.slice(2,n).every(x=>!x));
  assert.equal(C.length,m*(m-1));
  assert(C.every(r=>r[n]&&r[n+1]));
  for(let i=0;i<n;i++)for(let j=n;j<n+2;j++){
    const cnt=new Map();
    for(const r of A){const k=key(q,r,[i,j]);cnt.set(k,1+(cnt.get(k)||0));}
    for(const r of C)assert.equal(cnt.get(key(q,r,[i,j])),1);
  }
  let d=m-1;
  if(twins)for(const ij of [[2,3],[4,5]]){
    const F=new Map();
    for(const r of A){
      const k=key(q,r.slice(0,n),ij);
      if(!F.has(k))F.set(k,new Set());
      F.get(k).add(q*r[n]+r[n+1]);
    }
    assert.equal(F.size,(2*q-1)*q**(q-4));
    let cost=0;
    for(const S of F.values())cost+=q*q-S.size-(q-1)**2;
    assert.equal(cost,(q-1)*F.size-(m-1));
    d+=cost;
  }
  console.log(twins?'Verklebung':'Ausschnitt',q,n,A.length,p,C.length,d);
}
for(const [q,n] of [[5,3],[7,3],[11,3],[13,3],[7,5]]){
  const s=[1,2,...Array.from({length:q-1},(_,i)=>i+1).filter(t=>t!==1&&t!==2&&(2*t-3)%q!==0)];
  slice(q,s.slice(0,n),false);
}
slice(7,[1,2,3,3,4,4,6],true);
for(const q of [5,7,11,13,17,19]){
  const s=[2,2,...Array.from({length:q-1},(_,i)=>i+1).filter(t=>t!==2)];
  const label=x=>x.every(t=>!t)?[0,1]:b(q,s,x);
  function ok(x){
    if(label(x).includes(0))return false;
    for(let k=0;k<q;k++)for(let a=0;a<q;a++)if(a!==x[k]){
      const y=x.slice();y[k]=a;
      if(label(y).every(v=>!v))return false;
    }
    return true;
  }
  let cnt=0;
  for(let i=2;i<q;i++){
    let miss=0, cand=0;
    for(let a=0;a<q;a++)for(let t=0;t<q;t++){
      const x=Array(q).fill(0);x[0]=a;x[i]=t;
      if(label(x).every(v=>!v))miss++;
      if(ok(x)){assert.equal(a,0);assert(t>0);cand++;}
    }
    assert.equal(miss,0);
    assert.equal(cand,q-1);cnt+=cand;
  }
  console.log('Stern',q,q-2,cnt,q-2);
}
