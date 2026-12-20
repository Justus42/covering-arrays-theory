const assert = require("node:assert/strict");
const P = [[0,2],[0,3],[1,2],[1,3],[2,3]];
const K0 = "0001 0112 0221 1012 1121 1202 2022 2101 2210".split(" ");
const E0 = "0010 1100 1211 1220".split(" ");
const S0 = K0.concat(E0);
const old = "0001 0112 0200 1012 1121 1202 2022 2101 2210".split(" ");
const S1 = old.concat("0010 0120 1211 1220".split(" "));
const pj = (r, I) => I.map(i => r[i]).join("");
function costs(S, K) {
  const E = S.filter(x => !K.includes(x));
  const G = P.flatMap((I,j) => {
    const have = new Set(K.map(x=>pj(x,I)));
    return [...new Set(S.map(x=>pj(x,I)))].filter(x=>!have.has(x))
      .map(x=>[j,E.reduce((a,y,i)=>a|(pj(y,I)===x ? 1<<i : 0),0)]);
  });
  const pr = z => z.toString(2).replaceAll("0","").length;
  return {G, v:[3,12,15,16,31].map(n=>Math.min(
    ...Array.from({length:1<<E.length},(_,i)=>i)
      .filter(z=>G.every(([j,t])=>!(n>>j&1)||(z&t))).map(pr)
  ))};
}
for (const S of [S0,S1]) for (const I of [[0,1],...P]) {
  assert.equal(new Set(S.map(x=>pj(x,I))).size,9);
}
let cores=[[]], hist={};
for(const k of K0) {
  const F=S0.filter(x=>x.slice(0,2)===k.slice(0,2));
  cores=cores.flatMap(a=>F.map(x=>a.concat(x)));
}
for(const K of cores) {
  const {G,v}=costs(S0,K);
  hist[v]=(hist[v]??0)+1;
  assert.equal(new Set(G.map(g=>g[1]).filter(x=>[1,2,4,8].includes(x))).size,4);
}
assert.deepEqual(hist,{"2,2,2,3,4":2,"2,3,3,3,4":4,"2,2,2,2,4":2,"2,3,3,2,4":4});
assert.deepEqual(costs(S1,old).v,[2,4,4,2,4]);
console.log("Pilot",hist);

for (const q of [5,7]) {
  const pairs=[]; for(let i=0;i<q;i++) for(let j=i+1;j<q;j++) pairs.push([i,j]);
  const U=Math.floor(q/2), k=q-2, B=q**k, M=pairs.length, rows=[];
  const mod=x=>(x%q+q)%q;
  for(let z=0;z<B;z++) {
    let a=[],t=z,s=0,w=0;
    for(let i=0;i<k;i++){let b=t%q;t=Math.floor(t/q);a.push(b);s+=b;w+=i*b;}
    a.push(mod(-w+(k+1)*s),mod(w-k*s)); rows.push(a);
  }
  for(const [i,j] of pairs) if(i<U||j<U){
    const a=Array(q).fill(0); a[i]=1; a[j]=q-1; rows.push(a);
  }
  const key=(a,i,j)=>a.reduce((z,x,l)=>l===i||l===j?z:z*q+x,0);
  const F=pairs.map(([i,j])=>{
    const f=new Uint16Array(B); for(const a of rows) f[key(a,i,j)]++;
    assert(f.every(x=>x>0)); return f;
  });
  let n=0,value=0;
  for(const a of rows){
    const m=pairs.map(([i,j],s)=>F[s][key(a,i,j)]), d=Array(q).fill(0);
    pairs.forEach(([i,j],s)=>{if(m[s]>1){d[i]++;d[j]++;}});
    if(d.filter(x=>x===q-1).length<2||d.every(x=>x===q-1))continue;
    n++;
    pairs.forEach(([i,j],s)=>{if(d[i]===q-1&&d[j]===q-1)value+=(1-1/m[s])/M;});
  }
  assert.equal(n,1); assert(Math.abs(value-(q===5?1/20:1/14))<1e-12);
  console.log("Kontrollmodell", {q,d:rows.length-B,n,value});
}

for(const [q,r,sample,want] of [[5,2,3125,31000],[5,3,3125,31000],
                               [7,2,50000,1049916],[7,3,50000,1749860]]){
  const inv=[0,...Array.from({length:q-1},(_,i)=>i+1).map(i=>
    Array.from({length:q-1},(_,j)=>j+1).find(j=>i*j%q===1))];
  const palettes=Array.from({length:1<<q},(_,i)=>i)
    .filter(x=>x.toString(2).replaceAll("0","").length===r);
  let count=0,max=-1;
  for(let step=0;step<sample;step++){
    let z=step*17713%(q**q),f=[];
    for(let i=0;i<q;i++){f.push(z%q);z=Math.floor(z/q);}
    if(f.every((x,i)=>x===(f[0]+i*(f[1]-f[0])+q*q)%q))continue;
    const D=f.map((x,i)=>f.reduce((b,y,j)=>
      j===i?b:b|1<<(((x-y+q)*inv[(i-j+q)%q])%q),0));
    for(const P of palettes){
      max=Math.max(max,D.reduce((v,s)=>v+Number((s&P)===s),0));count++;
    }
  }
  assert.equal(count,want); assert.equal(max,r-1);
  console.log("Sekanten", {q,r,count,max});
}
