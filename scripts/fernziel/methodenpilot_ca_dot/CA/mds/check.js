function study(p){
const mod=x=>((x%p)+p)%p, add=(a,b)=>a.map((x,i)=>mod(x+b[i])),sc=(a,s)=>a.map(x=>mod(x*s)),dot=(a,b)=>mod(a.reduce((s,x,i)=>s+x*b[i],0));
const E=Array.from({length:6},(_,i)=>Array.from({length:6},(_,j)=>+(i===j)));
function det(M){let A=M.map(r=>r.slice()),d=1;for(let i=0;i<A.length;i++){let j=i;while(j<A.length&&!A[j][i])j++;if(j===A.length)return 0;if(j!==i){[A[j],A[i]]=[A[i],A[j]];d=-d}let a=A[i][i],ia=inv(a);d=mod(d*a);for(j=i+1;j<A.length;j++){let s=mod(A[j][i]*ia);for(let k=i+1;k<A.length;k++)A[j][k]=mod(A[j][k]-s*A[i][k]);}}return mod(d)}
function inv(a){for(let i=1;i<p;i++)if(mod(i*a)===1)return i;throw Error("zero")}
let nr=2;while(Array.from({length:p},(_,i)=>mod(i*i)).includes(nr))nr++;
function mul(a,b){return[mod(a[0]*b[0]+nr*a[1]*b[1]),mod(a[0]*b[1]+a[1]*b[0])]}
const els=Array.from({length:p*p},(_,i)=>[i%p,Math.floor(i/p)]), norm=a=>mod(a[0]*a[0]-nr*a[1]*a[1]), chi=a=>Array.from({length:p-1},(_,i)=>mod((i+1)**2)).includes(a);
function A(a,sw){return [[a[0],a[1]],[mod(nr*a[1]*(sw?-1:1)),mod(a[0]*(sw?-1:1))]]} // rows basis x, xbar
const I=[[1,0],[0,1]], Z=[[0,0],[0,0]];
const graph=(a,b)=>I.map((r,i)=>[...r,...a[i],...b[i]]);
const axes=[E.slice(4),E.slice(0,2),E.slice(2,4)];
function spread(sw){return [I.map(r=>[0,0,...r]),...els.map(a=>I.map((r,i)=>[...r,...A(a,sw&&a.some(Boolean)&&!chi(norm(a)))[i]]))]}
let prodResults=[];
for(let sw of [false,true]){let S=spread(sw), Ps=S.map((a,i)=>S.reduce((v,b,j)=>i===j?v:mod(v*det([...a,...b])),1));prodResults.push({sw,size:S.length,pairzero:S.some((a,i)=>S.some((b,j)=>i<j&&!det([...a,...b]))),unique:[...new Set(Ps)]});}
const regular=els.map(a=>graph(A(a,false),A(mul(a,a),false)));
function holes(a){let a2=sc(a,2);return [I.map((r,i)=>[0,0,...r,...A(a2,false)[i]]),E.slice(4)];}
function tan(Ui,Uj,H){return mod(det([...Ui,...Uj,...H[0]])*det([...Ui,...Uj,...H[1]]))}
let TT=regular.map((u,i)=>regular.map((v,j)=>i===j?0:tan(u,v,holes(els[i]))));
let triangle=0,product=0;for(let i=0;i<regular.length;i++){let pp=[];for(let j=0;j<regular.length;j++)if(i!==j){let x=TT[i][j];for(let k=0;k<regular.length;k++)if(k!==i&&k!==j)x=mod(x*det([...regular[i],...regular[j],...regular[k]]));pp.push(x);for(let k=j+1;k<regular.length;k++)if(k!==i){triangle++;if(mod(TT[i][j]*TT[j][k]*TT[k][i]-TT[i][k]*TT[j][i]*TT[k][j]))throw Error("tri")}}product+=new Set(pp).size===1;}
function nullspace(U){let B=U.map(r=>r.slice()),piv=[],i=0;for(let j=0;j<6&&i<B.length;j++){let k=i;while(k<B.length&&!B[k][j])k++;if(k===B.length)continue;[B[i],B[k]]=[B[k],B[i]];B[i]=sc(B[i],inv(B[i][j]));for(k=0;k<B.length;k++)if(k!==i)B[k]=add(B[k],sc(B[i],-B[k][j]));piv.push(j);i++;}return E.filter((_,j)=>!piv.includes(j)).map(v=>{let j=v.indexOf(1);return add(v,piv.reduce((z,k,i)=>add(z,sc(E[k],-B[i][j])),Array(6).fill(0)))})}
let R=[];for(let i=0;i<4;i++)for(let j=i+1;j<4;j++){let coords=[];for(let k=i+1;k<4;k++)if(k!==j)coords.push([0,k]);for(let k=j+1;k<4;k++)coords.push([1,k]);for(let t=0;t<p**coords.length;t++){let d=t,U=[Array(4).fill(0),Array(4).fill(0)];U[0][i]=U[1][j]=1;for(let [r,c] of coords){U[r][c]=d%p;d=Math.floor(d/p)}R.push(U);}}
function sigtest(U,Hanchor){let n=U.length, anchorvals=U.map((v,j)=>j?tan(U[0],v,Hanchor):0),states=[null],counts=[];
for(let i=1;i<n;i++){let N=nullspace(U[i]), C=R.map(L=>({L,rows:L.map(r=>r.reduce((z,x,k)=>add(z,sc(N[k],x)),Array(6).fill(0)))})).map(o=>{o.v=U.map((W,j)=>i===j?0:det(o.rows.map(r=>W.map(w=>dot(r,w)))));return o}).filter(o=>o.v.every((x,j)=>j===i||x));
let ss=new Map;for(let a=0;a<C.length;a++)for(let b=a+1;b<C.length;b++)if(det([...C[a].L,...C[b].L])){let x=C[a].v,y=C[b].v,fac=mod(anchorvals[i]*inv(mod(x[0]*y[0]))),s=x.map((v,j)=>mod(fac*v*y[j]));ss.set(s.join(','),s)}states[i]=[...ss.values()];counts.push([C.length,states[i].length]);}
let changed=true,r=0;while(changed){changed=false;r++;for(let i=1;i<n;i++)for(let j=1;j<n;j++)if(i!==j){let vals=new Set(states[j].map(s=>s[i]));let st=states[i].filter(s=>vals.has(s[j]));if(st.length!==states[i].length){changed=true;states[i]=st;}if(!st.length)return{counts,rest:states.slice(1).map(s=>s.length),r};}}
let nodes=0,answer=null;
function dfs(dom,chosen){nodes++;if(nodes>10000)return false;if(chosen.every((x,i)=>i===0||x!==null)){answer=chosen;return true}let i=1;while(chosen[i]!==null)i++;for(let j=i+1;j<n;j++)if(chosen[j]===null&&dom[j].length<dom[i].length)i=j;for(let s of dom[i]){let dd=dom.slice(),cc=chosen.slice(),ok=true;cc[i]=s;for(let j=1;j<n;j++)if(cc[j]===null){dd[j]=dd[j].filter(t=>t[i]===s[j]);if(!dd[j].length){ok=false;break}}if(ok&&dfs(dd,cc))return true;if(nodes>10000)break}return false}
let exists=dfs(states,Array(n).fill(null));return{counts,rest:states.slice(1).map(s=>s.length),r,exists,nodes,answer}}
let partials=[];if(p<=5){let seed=12345678,rand=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n};for(let rep=0;rep<4;rep++){let S=els.filter(a=>a.some(Boolean)&&!(a[0]===1&&a[1]===0)),H=S.splice(0,2).map(a=>graph(A(a,!chi(norm(a))),Z));let U=[...axes,graph(I,I)]; // anchor holes represented in x,y, z irrelevant
for(let a of S){let aa=A(a,!chi(norm(a)));let ok=false;for(let t=0;t<Math.min(p**4*2,2000);t++){let b=[[rand(p),rand(p)],[rand(p),rand(p)]],w=graph(aa,b);let valid=true;for(let j=0;j<U.length;j++)for(let k=j+1;k<U.length;k++)if(!det([...U[j],...U[k],...w]))valid=false;if(valid){U.push(w);ok=true;break}}if(!ok)break;if(U.length>=10)break}
partials.push({n:U.length,...sigtest(U,H)});}}
return {p,spread:prodResults,regular:{n:regular.length,triangle,product},rref:R.length,partials}
}
function htest(p){
const mod=x=>((x%p)+p)%p, add=(a,b)=>a.map((x,i)=>mod(x+b[i])),sc=(a,s)=>a.map(x=>mod(x*s));
function inv(a){for(let i=1;i<p;i++)if(mod(i*a)===1)return i;throw Error("zero")}
let nr=2;while(Array.from({length:p},(_,i)=>mod(i*i)).includes(nr))nr++;
function mul(a,b){return[mod(a[0]*b[0]+nr*a[1]*b[1]),mod(a[0]*b[1]+a[1]*b[0])]}
const els=Array.from({length:p*p},(_,i)=>[i%p,Math.floor(i/p)]), norm=a=>mod(a[0]*a[0]-nr*a[1]*a[1]), chi=a=>Array.from({length:p-1},(_,i)=>mod((i+1)**2)).includes(a);
function pw(a,d){let b=[1,0];for(let i=0;i<d;i++)b=mul(b,a);return b}
function rank(rows){if(!rows.length)return 0;let piv=new Map();for(let x of rows){let r=x.slice();for(let j=0;j<r.length;j++){if(!r[j])continue;if(piv.has(j)){let q=piv.get(j),a=r[j];for(let k=j;k<r.length;k++)r[k]=mod(r[k]-a*q[k]);}else{let a=inv(r[j]);for(let k=j;k<r.length;k++)r[k]=mod(r[k]*a);piv.set(j,r);break;}}}return piv.size}
function evalLine(a,k){let vals=Array.from({length:k},(_,i)=>pw(a,i));let row1=[],row2=[];for(let v of vals){let w=mul(v,[0,1]);row1.push(v[0],w[0]);row2.push(v[1],w[1]);}return[row1,row2]}
function hermLine(a,k){if(a===null)return [Array.from({length:k},(_,i)=>+(i===k-2)),Array.from({length:k},(_,i)=>+(i===k-1))];if(a[1]===0)return [Array.from({length:k},(_,i)=>pw(a,i)[0]),Array.from({length:k},(_,i)=>i?mod(i*pw(a,i-1)[0]):0)];let vals=Array.from({length:k},(_,i)=>pw(a,i));return[vals.map(v=>v[0]),vals.map(v=>v[1])]}
function twistLine(a,k,eta){let vals=Array.from({length:k},(_,i)=>pw(a,i));let b=mul(eta,pw(a,k));let row1=[],row2=[];for(let i=0;i<k;i++){let v=vals[i],w=mul(v,[0,1]);if(i===0){v=add(v,b);w=add(w,mul(b,[0,p-1]))}row1.push(v[0],w[0]);row2.push(v[1],w[1]);}return[row1,row2]}
function monoms(n,d){let out=[];function rec(a,i,r){if(!r){out.push(a);return}for(let j=i;j<n;j++)rec([...a,j],j,r-1);}rec([],0,d);return out}
function hilbert(U,d){let n=U[0][0].length,mon=monoms(n,d),rows=[];for(let [u,v] of U){let rr=Array.from({length:d+1},()=>[]);for(let m of mon){let a=[1];for(let i of m){let b=Array(a.length+1).fill(0);for(let j=0;j<a.length;j++){b[j]=mod(b[j]+a[j]*u[i]);b[j+1]=mod(b[j+1]+a[j]*v[i])}a=b;}for(let j=0;j<=d;j++)rr[j].push(a[j]);}rows.push(...rr)}return rank(rows)}
let reg=els.map(a=>evalLine(a,3)),herm=[...els.filter(a=>a[1]<=((p-1)/2)),null].map(a=>hermLine(a,6)); // one rep each
// remove two nonreal coords after shortening
herm=herm.filter((_,i)=>i!==p&&i!==p+1);
let eta=els.find(a=>a.some(Boolean)&&!chi(norm(a))),twist=els.filter(a=>!a.some(Boolean)||chi(norm(a))).slice(2).map(a=>twistLine(a,3,eta)); // coordinate eval outside shortened points, same model with some eta nonsquare
let out={p};
for(let [name,U] of [['regular',reg],['regMatchedHermite',reg.slice(0,herm.length)],['hermite',herm],['regMatchedTwist',reg.slice(0,twist.length)],['twist',twist]])out[name]={n:U.length,H:[1,2,3,4].map(d=>hilbert(U,d))};
function schur(U,tw){let m=U[0][0].length,base=Array.from({length:m},(_,i)=>U.map(([u,v],j)=>{let x=[u[i],v[i]];if(tw&&j%3===0){x=[mod(x[0]+x[0]*2),mod(x[1]-x[1]*2)]}return x}));function rankK(vs){return rank(vs.map(v=>v.flat()))}let vv=[];for(let i=0;i<m;i++)for(let j=i;j<m;j++)vv.push(base[i].map((x,k)=>mul(x,base[j][k])));return[rankK(base),rankK(vv)]}
out.schur={regular:schur(reg,false),relabelledRegular:schur(reg,true),hermite:schur(herm,false),twist:schur(twist,false)}
return out
}
for (const p of [3,5,7]) console.log(JSON.stringify(study(p))); for (const p of [5,7]) console.log(JSON.stringify(htest(p)));
(function(){const p=5,n=2,mod=x=>((x%p)+p)%p,mul=(a,b)=>[mod(a[0]*b[0]+n*a[1]*b[1]),mod(a[0]*b[1]+a[1]*b[0])]; let g=[2,1],powers=[[1,0]];for(let i=1;i<=24;i++)powers.push(mul(powers[i-1],g));if(new Set(powers.slice(0,24).map(x=>x.join(','))).size!==24)throw Error('primitive');let e=[3,5,7,9],N=a=>mod(a[0]*a[0]-n*a[1]*a[1]);console.log(JSON.stringify({threeAxes:{primitive:g,normOfDetProduct:N(powers[12]),tripleProducts:e.map(i=>powers[i]),noneIdentity:e.every(i=>i%24!==0)}}));})();

// Exact incidence histogram in the genuine regular affine conic and mixed-cube counts.
for(const p of [3,5,7]){
 let mod=x=>((x%p)+p)%p,n=2;while(Array.from({length:p},(_,i)=>mod(i*i)).includes(n))n++;
 let F=Array.from({length:p*p},(_,i)=>[i%p,Math.floor(i/p)]),q=p*p,enc=x=>mod(x[0])+p*mod(x[1]),mul=(a,b)=>enc([F[a][0]*F[b][0]+n*F[a][1]*F[b][1],F[a][0]*F[b][1]+F[a][1]*F[b][0]]),add=(a,b)=>enc([F[a][0]+F[b][0],F[a][1]+F[b][1]]),neg=a=>enc(F[a].map(x=>-x)),M=F.map((_,a)=>F.map((_,b)=>mul(a,b))),A=F.map((_,a)=>F.map((_,b)=>add(a,b))), histogram={},N=0,T=0,B=0,E=0;
 for(let a=0;a<q;a++)for(let b=0;b<q;b++)for(let c=0;c<q;c++){
 if(!(a||b||c))continue;
 let t=0,member=false;
 for(let r=0;r<q;r++){
 let ar=M[a][r],ar2=M[ar][r],br=M[b][r];
 if(b===ar&&c===ar2){member=true;break;}
 if(b===ar)t++;
 if(c===A[A[br][br]][neg(ar2)])t++;
 }
 if(member)continue;if(t%2!==1)throw Error('parity');histogram[t]=(histogram[t]||0)+1;N++;T+=t;B+=t*(t-1)/2;E+=(t-1)*(t-3);
 }
 if(N!==(q-1)*(q*q+1)||T!==2*q*q*(q-1)||B!==2*q*(q-1)**2||E!==(q-1)**2*(q-3)||histogram[q]!==q-1)throw Error('moment');
 let incidence=Array(p**3).fill(0),cube=0;for(let x=0;x<p;x++)for(let y=0;y<p;y++)for(let d=1;d<p;d++){let z=mod(-x-y),on=0;for(let a=0;a<2;a++)for(let b=0;b<2;b++)for(let c=0;c<2;c++){let X=mod(x+a*d),Y=mod(y+b*d),Z=mod(z-c*d);if(mod(X+Y+Z)===0)on++;else incidence[X+p*Y+p*p*Z]++;}if(on!==3)throw Error('cube');cube++;}
 for(let x=0;x<p;x++)for(let y=0;y<p;y++)for(let z=0;z<p;z++)if(incidence[x+p*y+p*p*z]!== (mod(x+y+z)?5:0))throw Error('cube incidence');
 console.log(JSON.stringify({p,tangentMoment:{histogram,N,T,B,E},mixedCubes:cube,offPointDegree:5}));
}

