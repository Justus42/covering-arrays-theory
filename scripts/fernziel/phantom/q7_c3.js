
'use strict';
const mod = x => (x % 7 + 7) % 7;
const pairs = [];
for (let a=1; a<7; a++)
  for (let b=a+1; b<7; b++) pairs.push((1<<a)|(1<<b));
const per = Array.from({length:7}, () => []), edges = [];
for (let i=0; i<7; i++) for (let j=i+1; j<7; j++)
  for (let k=j+1; k<7; k++) {
    const g = new Uint8Array(15**3);
    for (let a=0; a<15; a++) for (let b=0; b<15; b++)
      for (let c=0; c<15; c++) for (let t=1; t<=6; t++) {
        if ((pairs[a] >> mod(t*(j-k)) & 1) &&
            (pairs[b] >> mod(t*(k-i)) & 1) &&
            (pairs[c] >> mod(t*(i-j)) & 1)) {
          g[225*a+15*b+c] = 1;
          break;
        }
      }
    const id = edges.length;
    per[k].push({i,j,g,id});
    edges.push([7*i+j,7*i+k,7*j+k]);
  }
const coverMask = Array.from({length:49}, () => [0,0]);
edges.forEach((v,t) => v.forEach(e => {
  coverMask[e][Number(t>=32)] |= 1 << (t%32);
}));
function cover(lo,hi,k) {
  if (!(lo || hi)) return true;
  if (!k) return false;
  const t = lo ? 31-Math.clz32(lo & -lo) : 63-Math.clz32(hi & -hi);
  for (const e of edges[t])
    if (cover(lo & ~coverMask[e][0], hi & ~coverMask[e][1], k-1))
      return true;
  return false;
}
const count = Array(8).fill(0), x = [];
function visit(k,lo,hi) {
  count[k]++;
  if (k===7) return;
  for (let a=0; a<15; a++) {
    x[k]=a;
    let l=lo,h=hi;
    for (const {i,j,g,id} of per[k]) if (!g[225*x[i]+15*x[j]+a]) {
      if (id<32) l |= 1<<id; else h |= 1<<(id-32);
    }
    if (cover(l,h,3)) visit(k+1,l,h);
  }
}
visit(0,0,0);
console.log(count);
require('node:assert/strict').deepEqual(count,[1,15,225,3375,50625,441999,216,0]);
