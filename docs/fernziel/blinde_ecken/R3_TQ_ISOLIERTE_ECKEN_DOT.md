Außerhalb der Stufen, ungeprüft, kein Status.

# Isolierte Ecken: Zweites Moment und Orientierungsballung

19. Dezember 2026. OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Keine Repo-Änderung, kein Lean. Kontext: [Lemma R und Lemma Z](https://github.com/Justus42/covering-arrays-theory/blob/main/docs/fernziel/claude/R3_TQ_SATZ_E_FABLE.md), insbesondere §§4 und 6. Die Größe dort ist die Masse wertvoller Flächen; die folgende Reduktion gilt für den **anderen**, mit blinden Ecken verbundenen Anteil des Problems.

| Aussage | Belegart | Fehlender Schritt |
|---|---|---|
| Viele dicht markierte isolierte Ecken erzwingen viele markierte Flächen in mindestens zwei Orientierungen desselben Dreischnitts | hergeleitet | Ballung im kritischen Fenster ausschließen |
| Dasselbe gilt in Viererschnitten sogar für komplementäre Orientierungen | hergeleitet | Verträglichkeit der beiden Familien über ihre Schnittpunkte nutzen |
| Der Befund bleibt nach Beschränkung auf Flächen von beschränkter Größe erhalten | hergeleitet | keine vollständige Folgerung für Lemma Z |
| 328er-Kontrolle: 249 isolierte Punkte, 225 ohne Markierung, 24 mit genau einer | gerechnet | Kleinstfall, keine asymptotische Evidenz |

## 1. Definitionen

Sei A ein CA der Stärke q mit n=q+2 Achsen, N=q^q+d verschiedenen Zeilen und J=C(n,2). Wähle eine beliebige Teilfamilie guter Zweierflächen F (partielle Permutationen mit 2 bis q−1 Zeilen). Ein Punkt ist blind in F, wenn seine beiden freien Werte dort nicht benutzt werden. An einem global isolierten Punkt w bilde der Graph G_w auf den Achsen eine Kante ij genau dann, wenn die zugehörige Fläche durch w gewählt ist und w blind markiert. Schreib e_w für die Kantenzahl und N_ε für die Zahl isolierter w mit e_w≥εJ. Wegen der Deckung ist Σ_F(m_F−1)=Jd über alle Zweierflächen; insbesondere gibt es höchstens Jd gewählte Flächen.

## 2. Zwei exakte Kapazitätsgrenzen

**Hergeleitet, Dreischnitte.** Für einen Dreischnitt C seien s_1,s_2,s_3 die Zahlen gewählter Flächen in seinen drei Orientierungen, l_C ihre Summe und t_C der zweitgrößte Wert. Ein Paar benachbarter Kanten des Graphen an w gehört zu genau einem Dreischnitt. Darin schneiden sich die zwei zugehörigen Flächen in einer Linie mit höchstens q möglichen Eckpunkten. Setze \(P_w=\sum_i\binom{\deg_{G_w}(i)}2\). Dann

    Σ_{w isoliert} P_w ≤ q Σ_C Σ_{i<j} s_i s_j ≤ 2q Σ_C t_C l_C,
    Σ_C l_C ≤ q J d,        0≤t_C≤q.

Für e_w≥n liefert Cauchy–Schwarz P_w≥2e_w²/n−e_w≥e_w²/n. Sei \(M_3(L)=\sum_{C:t_C\ge L}l_C\). Für genügend großes q bei festem ε folgt exakt

    N_ε ≤ [2 n q²/(ε² J²)] · [L J d + M₃(L)].

Hier trägt ein Würfel mit nur **einer** stark besetzten Orientierung nicht zur Tail-Masse bei. Es geht nicht einfach um große Würfel.

**Hergeleitet, Viererschnitte.** Für einen Viererschnitt D seien s_I die Zahlen gewählter Flächen je freiem Achsenpaar I⊂[4]. Setze \(l_D=\sum_I s_I\) und \(t_D=\max_{\{I,I^c\}}\min(s_I,s_{I^c})\). Disjunkte Kanten an w legen D fest. Im Würfel schneiden sich die beiden Flächen aus komplementären Orientierungen in höchstens einem Punkt. Für \(Q_w=\binom{e_w}2-P_w\) folgt

    Σ_{w isoliert} Q_w ≤ Σ_D Σ_{unordered {I,Iᶜ}} s_I s_{I^c} ≤ Σ_D t_D l_D,
    Σ_D l_D ≤ C(q,2) J d,      0≤t_D≤q².

Jede Kante kann mit höchstens 2(n−2) anderen Kanten benachbart sein; somit \(P_w\le(n-2)e_w\) und \(Q_w\ge e_w^2/4\) für \(e_w\ge 4n-6\). Mit \(M_4(L)=\sum_{D:t_D\ge L}l_D\) folgt

    N_ε ≤ [4/(ε² J²)] · [L C(q,2) J d + q² M₄(L)].

## 3. Aussage im Fenster und verbleibende Lücke

**Hergeleitet.** Für festes C₀ und d≤C₀q^(q−2) definieren η₃=M₃/(qJd) und η₄=M₄/(C(q,2)Jd) die markierten Tail-Anteile. Dann

    N_ε/q^q = O_{C₀,ε}(L/q + η₃(L)),
    N_ε/q^q = O_{C₀,ε}(L/q² + η₄(L)).

Das gibt zwei genügende Konzentrationskriterien für Seltenheit: Entweder η₃(L)=o(1) für ein L=o(q), oder η₄(L)=o(1) für ein L=o(q²). Umgekehrt müssen im Fall N_ε≥δ q^q für geeignete feste λ₃,λ₄>0 beide Tail-Anteile bei L₃=λ₃q und L₄=λ₄q² nach unten von null getrennt sein.

**Hergeleitet.** Diese Notwendigkeit betrifft schon **kurze** Flächen. Große Flächen mit m≥M liefern insgesamt höchstens \((q-M)^2 Jd/(M-1)\) blinde Inzidenzen. Also können höchstens \(2C₀q^q/[\varepsilon(M-1)]\) Punkte mindestens εJ/2 Markierungen aus solchen Flächen beziehen. Wähle \(M>1+4C₀/(\varepsilon\delta)\). Mindestens δq^q/2 der angenommenen vielen belasteten Punkte haben dann immer noch mindestens εJ/2 Markierungen allein aus Flächen m<M. Wendet man beide Kapazitätsgrenzen nur auf diese Familie an, folgt Ballung bereits für **Flächen fester Größe**.

**Offen.** Weder ist die Tail-Masse im kritischen Fenster als o(1) bewiesen, noch würde N_ε=o(q^q) ohne eine weitere Buchung automatisch Lemma Z beweisen. Das Ziel in [Lemma R](https://github.com/Justus42/covering-arrays-theory/blob/main/docs/fernziel/claude/R3_TQ_SATZ_E_FABLE.md) betrifft große, wertvolle Flächen. Der neue Befund sagt, dass viele dicht markierte isolierte Ecken nur über eine gleichzeitige Ballung **kurzer** Flächen in unterschiedlichen Orientierungen möglich sind.

## 4. Zwei Kontrollen

**Gerechnet.** [Das explizite 328er-Array](https://github.com/Justus42/covering-arrays-theory/blob/16393cbaa1ca3f55171ded1177c8c9063d88a609/scripts/fernziel/nachopt464/out/CA_328_4_6_4_start_c0.txt), Git-Blob 94c6fe53e0546f4f3d042d035a817f3694ed6635, trifft alle Viererprojektionen. Seine 198 guten Flächen markieren an 249 isolierten Punkten insgesamt nur 24 Inzidenzen. Kein isolierter Punkt trägt mehr als eine. Die beiden Ressourcen q Σ s_i s_j und Σ s_I s_{I^c} sind trotzdem mit 2112 und 744 positiv: Die Kapazitätsgrenzen allein erklären das gute Verhalten des Arrays nicht.

**Gerechnet.** Gegenkontrolle bei q=4: füge zu allen Zeilen mit Hamminggewicht mindestens 3 je Achsenpaar die zwei Gewicht-2-Zeilen mit den Symbolpaaren (1,1) und (2,2). Dies ist ein volles CA (bei mindestens einem vorgeschriebenen Nichtnullwert zwei freie Nichtnullwerte ergänzen; beim Nullmuster das freie Achsenpaar benutzen). Es liegt weit außerhalb des Fensters. Unter seinen sieben isolierten Punkten trägt der Ursprung alle 15 Markierungen, die sechs übrigen je fünf. \(\sum P_w=120\) und \(\sum Q_w=45\) gegen Kapazitäten 240 und 45.

## Anhang: Zählprobe

Als Node-Skript verwenden. Aufruf: node ca-ecken-count.js CA_328_4_6_4_start_c0.txt. Ohne Argument wird die synthetische Kontrolle erzeugt.

```js
function calc(q,n,P){
const bin=(n,k)=>k<0||k>n?0:k===0?1:bin(n-1,k-1)+bin(n-1,k);
const subsets=(n,k,start=0)=>k===0?[[]]:Array.from({length:n-start-k+1},(_,x)=>x+start).flatMap(i=>subsets(n,k-1,i+1).map(s=>[i,...s]));
const J=subsets(n,2), V3=subsets(n,3), V4=subsets(n,4), points=new Set(P.map(p=>p.join('')));
const anti=e=>Array.from({length:n},(_,i)=>i).filter(i=>!e.includes(i));
const sets=(e)=>{let K=anti(e),m=new Map();for(let p of P){let k=K.map(i=>p[i]).join(''),L=m.get(k)||[];L.push(p);m.set(k,L);}return m;};
const orient=J.map(e=>{let K=anti(e),m=sets(e),g=new Map();for(const [k,L]of m){if(L.length>=2&&L.length<q&&e.every(i=>new Set(L.map(p=>p[i])).size===L.length))g.set(k,L);}return {e,K,m,g}});
if(!orient.every(x=>x.m.size===q**(n-2)))throw Error('not cover');
let hist={},histEdge=0,S2=0,S4=0,A3=0,A4=0,B3=0,B4=0,H0=0;
for(let j=0;j<q**n;j++){let v=j,p=[];for(let i=0;i<n;i++){p.push(v%q);v=v/q|0;}const key=p.join('');if(points.has(key))continue;
let t=0;for(let i=0;i<n;i++)if(Array.from({length:q},(_,x)=>p.map((a,b)=>i===b?x:a).join('')).some(x=>points.has(x)))t++;
if(t)continue;H0++;
let E=orient.filter(x=>x.g.has(x.K.map(i=>p[i]).join(''))).map(x=>x.e);
const e=E.length;hist[e]=(hist[e]||0)+1;histEdge+=e;
for(let i=0;i<e;i++)for(let j=i+1;j<e;j++)if(E[i].some(x=>E[j].includes(x)))S2++;else S4++;
}
for(const [k,V] of [[3,V3],[4,V4]])for(const W of V){const K=anti(W),cnt=new Map();for(const x of orient.filter(x=>x.e.every(i=>W.includes(i))))for(const [key] of x.g){let id=K.map(i=>key[x.K.indexOf(i)]).join('');let a=cnt.get(id)||[];a.push(x.e.join(''));cnt.set(id,a);}
for(const L of cnt.values()){const E=Object.entries(L.reduce((a,x)=>(a[x]=(a[x]||0)+1,a),{}));
for(let i=0;i<E.length;i++)for(let j=i+1;j<E.length;j++)if(k===3||![...E[i][0]].some(x=>E[j][0].includes(x))){
if(k===3)A3+=q*E[i][1]*E[j][1];else A4+=E[i][1]*E[j][1];}
const a=E.map(x=>x[1]).sort((a,b)=>b-a), total=L.length;
if(k===3)B3+=2*q*(a[1]||0)*total;else {let z=0;for(let i=0;i<E.length;i++)for(let j=i+1;j<E.length;j++)if(![...E[i][0]].some(x=>E[j][0].includes(x)))z=Math.max(z,Math.min(E[i][1],E[j][1]));B4+=z*total;}
}}
if(!(S2<=A3&&A3<=B3&&S4<=A4&&A4<=B4))throw Error('inequality');
return {q,n,N:P.length,H0,hist,histEdge,S2,S4,A3,A4,B3,B4,good:orient.reduce((a,x)=>a+x.g.size,0)};
}
const q=4,n=6,fs=require('fs');
let P=[];
if(process.argv[2])P=fs.readFileSync(process.argv[2],"utf8").trim().split(/\n/).map(x=>x.trim().split(/\s+/).map(Number));
else for(let i=0;i<q**n;i++){
  const p=Array.from({length:n},(_,j)=>Math.floor(i/q**j)%q),z=p.filter(x=>x);
  if(z.length>=3||z.length===2&&z[0]===z[1]&&z[0]<=2)P.push(p);
}
console.log(calc(q,n,P));
```
