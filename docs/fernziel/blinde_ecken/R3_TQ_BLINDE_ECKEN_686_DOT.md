Außerhalb der Stufen, ungeprüft, kein Status.

# CA(6,8,6): Blinde Ecken geben 50.164

19. Dezember 2026. OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Keine Repo-Änderung, kein Lean. Eingänge: [Nr. 225 im Satzregister](https://github.com/Justus42/covering-arrays-theory/blob/main/docs/THEOREMS.md#L361), [K6, lokale Identität und globale Bilanz](https://github.com/Justus42/covering-arrays-theory/blob/main/docs/fernziel/R3_TQ_KOPPLUNG_686_OPUS.md), [enum686.c](https://github.com/Justus42/covering-arrays-theory/blob/main/scripts/fernziel/kopplung686/enum686.c) (Git-Blob 0ef6f6b5dd032bf1ed3ada817a96cf3943a0d926).

| Aussage | Belegart | Fehlender Schritt |
|---|---|---|
| CAN(6,8,6) ≥ 50.164, statt 49.942 | hergeleitet und gerechnet | unabhängige Gegenlesung |
| B_C−6A_C+S_C ≥ (27/2)k_C | allgemeine Abschätzung plus vollständige Suche im vorgegebenen Niedrigreservefenster | unabhängig reproduzieren |
| S₂(6) sättigt den neuen Preis | neun ausgegebene symmetriereduzierte K6-Gleichheitsfälle; alle B=66, A=2 | kein neues Gegenbeispiel im getesteten Fenster |

## 1. Lokaler Preis

**Übernommen (Quelle).** Der lochfreie Dreischnitt hat m=6+k Zeilen. L=28Z+63T−48r, S=L−168k≥0. Die exakte lokale Identität lautet

    S = 126k −1260 + 36r + 14V₁ + 21T.

**Hergeleitet.** Markiert werden die Schnittpunkte der nicht benutzten Werte in beiden Richtungen einer partiellen Permutation mit zwei bis fünf Zeilen. B zählt diese Paare (Fläche, blinder Punkt) im Würfel; A zählt davon die Paare, deren senkrechte Achse eine Zeile enthält. Ein bedienter Punkt hat genau eine belegte Würfelachse, also A≤V₁ und B≥A. Damit

    B−6A+S ≥ S−5V₁ ≥ (9/14)S + 45k−450.

Das erreicht 27k/2, sobald S≥700−49k. Für k=0 sind B=A=S=0. Bei k=1 gibt es pro Orientierung höchstens eine Doppelfläche und höchstens fünf Zeilen außerhalb; A≤15, und die alte Mindestreserve S≥168 reicht. Bei k=2 gibt es pro Orientierung höchstens zwei gute Flächen und höchstens sechs Zeilen außerhalb jeder solchen Fläche. A≤36; daher reicht hier bereits S≥207. Bei k=8,9 decken die alten Mindestreserven 338 und 327 die obigen Schwellen 308 und 259. Für k≥12 genügt direkt B−6A+S≥126k−1260, mittels A≤V₁.

**Gerechnet.** Die verbleibenden Fälle stehen in der Tabelle. Der Enumerator wird im Modus L≤168k+S_max ausgeführt. Die bisherigen beiden Filter nutzen ausschließlich die Schwelle für L, nicht die Zielungleichung in B,A; keine neue Symmetrieannahme. Für k=10,11 wurde nur NMAX von 12 auf 14 erweitert, damit die Pattern-Arrays den größten Ebenenindex aufnehmen. Der separate Prüfer rekonstruiert alle Paarprojektionen und Linien aus den ausgegebenen Punktmasken, prüft Z,r,T,V₁ und berechnet B,A neu.

| k | S_max | ausgegebene Fälle | min. 2(B−6A+S)−27k |
|---:|---:|---:|---:|
| 2 | 206 | 76 | 204 |
| 3 | 552 | 329637 | 69 |
| 4 | 503 | 187661 | 0 |
| 5 | 454 | 91358 | 95 |
| 6 | 405 | 1516 | 318 |
| 7 | 356 | 17 | 457 |
| 10 | 209 | 0 | – |
| 11 | 160 | 0 | – |

Jeder der neun ausgegebenen Fälle mit S=0 hat k=4 und B−6A=66−12=54. Auch ein direkter Zeuge ist
\(\{(0,i+1,i):0\le i<5\}\cup\{(x,0,z_x):1\le x\le5,\ (z_1,\ldots,z_5)=(0,1,2,3,5)\}\).
Das schließt eine Verbesserung des lokalen Koeffizienten mit diesem normierten Ausdruck allein aus.

## 2. Globaler Schluss

**Hergeleitet.** Setze N=46656+d und S_tot=Σ_C S_C. Jede blinde Eckinzidenz wird in sechs Würfeln gezählt. Ist ihr Punkt nicht global isoliert, muss mindestens eine dieser sechs Kopien bedient werden. Ein isolierter Punkt steht in höchstens 28 Zweierflächen. Deshalb

    Σ_C(B_C−6A_C)≤168H₀.

Aus der alten Bilanz folgen Σ_C k_C=56d und

    71d−233280 = H₀ + S_tot/168 + (G−(3/8)Σ_C T_C),
    G−(3/8)Σ_C T_C ≥0.

Somit gilt 756d≤168H₀+S_tot≤168(71d−233280). Das ist (133/2)d≥233280. Der kleinste zulässige ganzzahlige Wert ist d=3508, also N≥50164. Doppelte Zeilen können vorher gestrichen werden. Gegenüber Nr. 225 steigt die Untergrenze um 222.

**Reichweite.** Für q=5,6 ist nun dieselbe Rechnung scharf an S₂(q) für ihren lokalen Preis. In der natürlichen S₂-Familie gilt B=(q−2)³+2 und A=2 bei k=q−2. Das begrenzt den normierten lokalen Blindpreis auf \(a_q=(q-2)^2-2-2/(q-2)=O(q^2)\). Selbst wenn ein solcher Preis für alle q nachgewiesen wird, kann er bei der bisherigen globalen Mehrfachheit nur \(a_q/3=O(q^2)\) vom Koeffizienten der globalen Bilanz abziehen, der von Ordnung \(q^3\) bleibt. Für Lemma Z braucht es daher eine neue Kontrolle der Wiederverwendung blinder Punkte oder einen anderen globalen Hebel; weitere kleine q allein lösen diese Größenordnungsfrage nicht.

## Anhang A: Reproduktion

In einer Arbeitskopie des Quellprogramms, nicht im Repo:

```sh
sed 's/^#define NMAX 12$/#define NMAX 14/' enum686.c > enum686-blind.c
cc -O3 -march=native enum686-blind.c -o enum686-blind
DUMP686=1 ./enum686-blind 6 2 7 =542,1056,1175,1294,1413,1532 > small.dump
DUMP686=1 ./enum686-blind 6 10 11 =1889,2008 > big.dump
node --max-old-space-size=1500 ca686-blind.js small.dump big.dump
```

## Anhang B: Punktprüfer (Node)

```js
const fs=require('fs'), assert=require('assert');const data=process.argv.slice(2).flatMap(f=>fs.readFileSync(f,'utf8').trim().split('\n')); const J=[0,1,2],stats={};
for(const l of data){
  if(!l.startsWith('DUMP'))continue;
  const g=l.match(/^DUMP k=(\d+) 2L=(\d+) Z=(\d+) r=(\d+) T=(\d+) V1=(\d+) planes (.*)$/);
  assert(g,l); const [k,L2,Z0,r0,T0,V10]=g.slice(1,7).map(Number);
  const P=[];for(const [x,b] of g[7].split(/\s+/).entries())for(let y=0;y<6;y++)for(let z=0;z<6;z++)if((BigInt('0x'+b)>>BigInt(8*y+z))&1n)P.push([x,y,z]);
  const key=(p,jk)=>p[jk[0]]*6+p[jk[1]];
  let B=0,A=0,Z=0,r=0,T=0,V1=0;const lines=[];
  assert.equal(P.length,6+k);
  for(const i of J){
    const jk=J.filter(j=>j!==i),all=new Set(P.map(p=>key(p,jk)));lines.push({jk,all});r+=P.length-all.size;
    for(let a=0;a<6;a++){
      const f=P.filter(p=>p[i]===a),U=new Set(f.map(p=>p[jk[0]])),V=new Set(f.map(p=>p[jk[1]]));
      assert(f.length>0);
      Z+=7*f.length-6-U.size*V.size;
      if(f.length>=2&&f.length<6&&U.size===f.length&&V.size===f.length){
        for(let u=0;u<6;u++)for(let v=0;v<6;v++)if(!U.has(u)&&!V.has(v)){B++;A+=+all.has(6*u+v);}
      }
    }
  }
  const Q=new Set(P.map(p=>p[0]*36+p[1]*6+p[2]));
  for(let i=0;i<216;i++){
    const w=[i/36|0,(i/6|0)%6,i%6];
    if(Q.has(i))continue;
    const t=lines.filter(({jk,all})=>all.has(key(w,jk))).length;
    T+=+(t===3);V1+=+(t===1);
  }
  const L=28*Z+63*T-48*r,S=L-168*k,v=B-6*A;
  assert.deepEqual([2*L,Z,r,T,V1],[L2,Z0,r0,T0,V10]);
  assert.equal(2*S,252*k-2520+72*r+28*V1+42*T);
  assert(A<=V1);
  const a=stats[k]??={n:0,min:Infinity,eq:[]};a.n++;
  const val=2*(v+S)-27*k;if(val<a.min){a.min=val;a.wit=[S,B,A,g[7]];}
  if(S===0)a.eq.push([B,A,v]);
}

const expected={2:[76,204],3:[329637,69],4:[187661,0],5:[91358,95],6:[1516,318],7:[17,457],10:[0,null],11:[0,null]};
for(const [k,[n,m]] of Object.entries(expected)){
 const footer=data.find(l=>l.startsWith('q=6 k='+k+' '));
 assert(footer,'missing footer for k='+k);
 assert.equal(+footer.match(/\bunder=(\d+)/)[1],n);
 assert.equal(stats[k]?.n??0,n);
 if(n)assert.equal(stats[k].min,m);
}
assert.equal(stats[4].eq.length,9);
assert(stats[4].eq.every(v=>v.join(',')==='66,2,54'));
console.log(JSON.stringify(stats,null,2));
```
