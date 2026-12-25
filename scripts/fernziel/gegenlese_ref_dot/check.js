function test(q,kind,k) {
 const mod=x=>((x%q)+q)%q, A=q-2,B=q-1;
 const inv=x=>{for(let i=1;i<q;i++)if(mod(i*x)==1)return i;throw Error("inv")};
 const key=x=>x.join(''), d=(x,y)=>x.reduce((s,v,i)=>s+(v!=y[i]),0);
 const change=(x,i,v)=>x.map((a,j)=>j==i?v:a);
 const C=[];
 for(let n=0;n<q**(q-2);n++){let x=[],v=n;for(let i=0;i<q-2;i++){x.push(v%q);v=Math.floor(v/q)}let s=x.reduce((s,v)=>s+v,0),t=x.reduce((s,v,i)=>s+i*v,0);let b=mod((A*s-t)*inv(B-A));C.push([...x,mod(-s-b),b])}
 let R=[],N=[],data=[];
 const star=(x,skip,pick)=>{for(let i=0;i<q;i++)if(i!=skip){let v=[...Array(q).keys()].find(v=>v!=x[i]&&pick(i,v));if(v===undefined)throw Error('choice');N.push(change(x,i,v));}};
 if(kind=='bridge'){
 let y,z,b;
 for(let x of C){if(x.some(v=>!v)||mod(x[0]+x[1])==0||mod(x[q-3]+x[q-2])==0)continue;
 let bs=[];for(let t=1;t<=q-2;t++){let u=x.map((v,i)=>i<t?v:0);u[q-1]=mod(-u.reduce((s,v)=>s+v,0));if(mod(u.reduce((s,v,i)=>s+i*v,0))==0)break;bs.push(u)}
 if(bs.length==q-2){y=x;b=bs;break}}
 if(!y)throw Error('no y');
 R=Array.from({length:k},(_,r)=>y.map(v=>mod(r*v)));
 for(let r=1;r<k;r++)for(let u of b)N.push(u.map(v=>mod(r*v)));
 R.forEach((x,r)=>star(x,1,(i,v)=>r==0?(i!=0||!R.some(u=>u[0]==v))&&(i!=q-1||!R.some(u=>mod(-u[0])==v)):(i!=q-2||v!=0)&&(i!=q-1||v!=mod(r*b[b.length-1][q-1]))));
 data=y;
 } else if(kind=='glue'){
 R=C.filter(x=>x.slice(0,k).every(v=>v==0));for(let x of R){for(let i=0;i<k;i++)N.push(change(x,i,1));N.push(change(x,k,mod(x[k]+1)))}
 } else {
 R=[C[0]];
 for(let r=0;r<k;r++){let x=R[r],i=3*r;R.push(C.find(y=>y[i]!=x[i]&&y.every((v,j)=>j>=i&&j<=i+2||v==x[j])))}
 R.forEach((x,r)=>star(x,q-1,(i,v)=>{if(r<k&&i==3*r)return v==R[r+1][i];if(r>0&&i>=3*r-3&&i<3*r)return v!=R[r-1][i];return true}));
 data=R;
 }
 const Rkeys=new Set(R.map(key)), Ckeys=new Set(C.map(key)), old=C.filter(x=>!Rkeys.has(key(x))), T=[...old,...N];
 if(new Set(T.map(key)).size!=T.length||N.some(x=>Ckeys.has(key(x))))throw Error('duplicate');
 let single=new Set(),adj=N.map(()=>new Set());
 for(let i=0;i<q;i++)for(let j=i+1;j<q;j++){let f=new Map();for(let h=0;h<T.length;h++){let p=key(T[h].filter((v,l)=>l!=i&&l!=j));if(!f.has(p))f.set(p,[]);f.get(p).push(h)}
 if(f.size!=q**(q-2))throw Error('hole');
 for(let l of f.values()){if(l.length==1)single.add(l[0]);else for(let u=0;u<l.length;u++)for(let v=u+1;v<l.length;v++){if(d(T[l[u]],T[l[v]])<2)throw Error('line');if(l[u]<old.length&&l[v]>=old.length)adj[l[v]-old.length].add(l[u])}}
 }
 let match=new Map();function augment(i,seen){for(let j of adj[i])if(!seen.has(j)){seen.add(j);if(!match.has(j)||augment(match.get(j),seen)){match.set(j,i);return true}}return false}
 for(let i=0;i<N.length;i++)augment(i,new Set());
 let Z=[...R,...N],seen=new Set(),components=[];for(let i=0;i<Z.length;i++)if(!seen.has(i)){let queue=[i];seen.add(i);for(let u of queue)for(let j=0;j<Z.length;j++)if(!seen.has(j)&&d(Z[u],Z[j])<=2){seen.add(j);queue.push(j)}components.push([queue.filter(j=>j<R.length).length,queue.filter(j=>j>=R.length).length])}
 let diam=0;for(let x of R)for(let y of R)diam=Math.max(diam,d(x,y));
 let rad=null;if(q==5){rad=q;for(let n=0;n<q**q;n++){let x=[],v=n;for(let i=0;i<q;i++){x.push(v%q);v=Math.floor(v/q)}rad=Math.min(rad,Math.max(...R.map(y=>d(x,y))))}}
 return {q,kind,k,Q:C.length,T:T.length,c:T.length-C.length,removable:T.length-single.size,components,diam,rad,matched:match.size,A:N.length,data}
}
for(let q of [5,7]){
 for(let k of [2,3,4]) console.log(JSON.stringify(test(q,"bridge",k)));
 for(let k of [1,2]) console.log(JSON.stringify(test(q,"glue",k)));
 console.log(JSON.stringify(test(q,"chain",Math.floor((q-1)/3))));
}
