
const q=4,J=[[0,1],[0,2],[0,3],[1,2],[1,3],[2,3]];
const P=Array.from({length:256},(_,j)=>Array.from({length:4},(_,i)=>(j>>(2*i))&3));
const key=p=>p.reduce((t,x,i)=>t+(x<<(2*i)),0);
const cells=P.map(p=>J.map(([i,j],k)=>16*k+4*p[i]+p[j]));
const sup=Array.from({length:96},()=>[]),cap=Array.from({length:96},(_,i)=>i%16===0?2:1);
for(let r=1;r<256;r++)for(let c of cells[r])sup[c].push(r);
const used=new Uint8Array(256);let nodes=0;const roots=[];
function set(r,z){used[r]=+(z<0);for(let c of cells[r])cap[c]+=z;}
function dfs(n){nodes++;if(n===17)return true;
 let list,best=Infinity;
 for(let c=0;c<96;c++)if(cap[c]){
   let a=[];for(let r of sup[c])if(!used[r]&&cells[r].every(z=>cap[z]>0)){a.push(r);if(a.length>best)break;}
   if(a.length<cap[c])return false;
   if(a.length<best){best=a.length;list=a;}
 }
 for(let r of list){set(r,-1);if(dfs(n+1))return true;set(r,1);}
 return false;
}
const T=[[0,0],[0,1],[1,0],[1,2]];
for(let [a,b] of T)for(let [c,d] of T){
 let x=key([0,0,a,c]),y=key([0,0,b,d]);if(!x||!y||x===y)continue;
 set(x,-1);if(cells[y].every(z=>cap[z]>0)){
   set(y,-1);const t=nodes;if(dfs(2))throw Error('phantom found');roots.push([a,b,c,d,nodes-t]);set(y,1);
 }
 set(x,1);
}
if(nodes!==4167||roots.length!==9)throw Error('unexpected census');
console.log({q,nodes,roots});
