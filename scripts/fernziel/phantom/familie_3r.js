
function solve(r){
 const q=3*r;
 const rows=[], key=p=>p.join(','), enc=(i,b)=>i*r+b;
 const mod=(a,m)=>((a%m)+m)%m;
 for(let i=0;i<3;i++)for(let j=0;j<3;j++)for(let b=0;b<r;b++)for(let c=0;c<r;c++){
   const C=mod(i+j,3),D=mod(i+2*j,3);
   let shift=+(C===0&&D===1);
   rows.push([enc(i,b),enc(j,c),enc(C,mod(b+c+shift,r)),enc(D,mod(b+2*c,r))]);
 }
 const dup=new Map();let changed=0;
 for(const p of rows)if(p[0]%r===0&&p[1]%r===0&&(p[3]===0||p[3]===r)){changed++;p[3]=r-p[3];}
 if(changed!==6)throw Error('wrong trade');
 // Exceptional rectangle: C fine0/1 and both B coarse labels.
 // Initially switched pairs (C=0,D=0), (C=1,D=r) -> (0,r),(1,0).
 const l=rows.findIndex(p=>p[0]===0&&p[1]===0);
 const old=rows[l];
 if(key(old)!==key([0,0,0,r]))throw Error('wrong split');
 rows.splice(l,1,[0,0,0,0],[0,0,1,r]);
 const ghost=[0,0,1,0];
 if(rows.some(p=>key(p)===key(ghost)))throw Error('ghost actually present');
 if(new Set(rows.map(key)).size!==q*q+1)throw Error('row uniqueness');
 const counts=[];
 for(let i=0;i<4;i++)for(let j=i+1;j<4;j++){
  const m=new Map();for(let x of rows){let k=x[i]*q+x[j];m.set(k,(m.get(k)||0)+1);}
  if(m.size!==q*q||m.get(ghost[i]*q+ghost[j])!==2||[...m].some(([k,v])=>v!==1+(k===ghost[i]*q+ghost[j])))throw Error('incorrect coverage');
  counts.push([...m].filter(([_,v])=>v>1).length);
 }
 return {q,rows:rows.length,ghost,changed,counts,array:rows};
}
for(const r of [3,5,7,9,11]){const {array,...stats}=solve(r);console.log(stats);}
