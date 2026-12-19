Außerhalb der Stufen, ungeprüft, kein Status.

# CA-Pilot II: Blinde Eckpunkte und CAN(4,6,4) ≥ 294

19. Dezember 2026. OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Keine Repo-Änderung und kein Lean. Eingänge: [Würfelbilanz J4, Identität I′ und globale Bilanz B](https://github.com/Justus42/covering-arrays-theory/blob/main/docs/fernziel/R3_TQ_KOPPLUNG_464_CHATGPT.md), §§3–5. Der [Projektionsansatz von Tseng–Yu](https://arxiv.org/abs/2612.18146) war der Ausgangstest, wird im Beweis aber nicht vorausgesetzt.

| Aussage | Belegart | Fehlender Schritt |
|---|---|---|
| CAN(4,6,4) ≥ 294 | hergeleitet, mit exakter lokaler Restprüfung | unabhängige Gegenlesung und Reproduktion |
| Lokaler Blindpreis B_C − 4A_C + 2S_C ≥ k_C | gerechnet bis neun Zeilen, darüber hergeleitet | keine strukturelle Annahme über das Array |
| 295 aus derselben groben Buchung | offen | die belasteten lokalen Typen über gemeinsame Flächen koppeln |

## 1. Was ein blinder Punkt ist

**Übernommen (Quelle).** Ein hypothetisches Array ohne doppelte Zeilen habe N=256+d Zeilen, und jeder Koordinaten-Dreischnitt C habe 4+k_C Zeilen. Setze S_C=5Z_C+10T_C−8r_C−20k_C und S=Σ_C S_C. Die bisherigen Bilanzen geben exakt

    21d − 768 = S/20 + (G − Σ_C T_C/2) + H₀,

wobei G−Σ_C T_C/2≥0. H₀ zählt unbelegte Punkte, durch die keine der sechs Achsgeraden eine Arrayzeile enthält. Ferner Σ_C k_C=20d. Doppelte Zeilen dürfen vorab gestrichen werden.

**Hergeleitet.** Eine gute Fläche F enthält s=2 oder s=3 Zeilen mit paarweise verschiedenen Werten in beiden freien Koordinaten. Die Kreuzung der nicht benutzten Zeilen- und Spaltenwerte enthält (4−s)² Punkte, deren beide in F liegenden Achsgeraden keine Arrayzeile enthalten. Nenne (F,w) mit einem solchen Punkt w eine blinde Eckinzidenz. Für einen Dreischnitt C zählt B_C alle blinden Eckinzidenzen in seinen zwölf Flächen. A_C zählt jene darunter, deren dritte Achse im selben C belegt ist. Ein Punkt kann höchstens einmal zu A_C beitragen: Er hat im Schnitt genau eine belegte Achse; die blinde Fläche muss senkrecht zu dieser stehen. Daher A_C≤V₁(C).

**Hergeleitet.** Jede blinde Eckinzidenz gehört zu genau vier Dreischnitten. Ist w global nicht isoliert, muss mindestens eine dieser vier Erweiterungen die Inzidenz in A_C zählen: die beiden Achsen in F sind leer, und jede andere Achse ist genau eine der vier Erweiterungen. Ist w isoliert, kann er zu höchstens 15 verschiedenen F gehören, nämlich eine pro Paar freier Achsen. Es folgt

    Σ_C (B_C − 4 A_C) ≤ 60 H₀.

Das ist der neue globale Schritt. Es werden identische Punkte statt nur gleicher Distanzmuster verglichen.

## 2. Die lokale Rechnung

**Hergeleitet.** Für k_C≥6 gibt (I′) die Schranke 2S_C≥35k_C−180+5A_C. Weil B_C≥A_C, ist B_C−4A_C+2S_C≥35k_C−180+2A_C≥k_C. Für k_C=0 trifft jede Ebene genau eine Zeile, also B_C=A_C=S_C=0.

**Gerechnet.** Für 1≤k_C≤5 ist die exakte Aufzählung im Anhang vollständig: die vier ersten Koordinatenebenen nach Besetzung sortieren, die größte unter den 24×24 gemeinsamen Umbenennungen der beiden anderen Symbole kanonisieren, und für alle drei restlichen Ebenen jede Maske ihrer Größe probieren. Andere erste Ebenenvertreter sind nicht nötig, weil die Umbenennung auf alle vier Ebenen wirkt. Keine Umbenennung wird anschließend eigenständig an einer weiteren Ebene vorgenommen. Ein Fall wird nur verworfen, wenn er eine der zwölf Ebenen nicht trifft.

| k_C | Geprüfte lochfreie Maskenfälle | Minimum von B_C−4A_C+2S_C−k_C |
|---:|---:|---:|
| 1 | 540 | 3 |
| 2 | 15.849 | 0 |
| 3 | 249.172 | 9 |
| 4 | 3.220.509 | 22 |
| 5 | 12.808.552 | 19 |

Die Anzahlen sind keine Bahnenzahlen: die Restmasken werden nicht weiter nach Symmetrie gefiltert.

## 3. Schluss und Stopp

**Hergeleitet.** Summieren liefert

    20d ≤ 60H₀ + 2S ≤ 60(H₀ + S/20) ≤ 60(21d−768).

Bei d=37 wäre das 740≤540. Allgemein folgt d≥ceil(2304/62)=38, also N≥294.

**Offen.** Bei 294 Zeilen (d=38) reichen diese globalen Kapazitäten allein nicht aus. Eine Variante zählt jeden lokal unbedienten blinden Punkt je Würfel nur einmal; dann verbraucht ein global isolierter Punkt höchstens 20 solche Zähleinheiten statt 60 Inzidenzeinheiten. Nennt man diese lokal unbedienten, innerhalb des Würfels deduplizierten Punkte I_C, gilt Σ_C(I_C−3A_C)≤20H₀: Jede global nichtisolierte blinde Eckinzidenz kommt in höchstens drei lokalen unbedienten Kopien und mindestens einer bedienten Kopie vor. Das Deduplizieren kann die unbediente Summe nur senken. Der Einüberschusswürfel mit Masken (18,4,2048,32768) erzwingt in dieser Variante jedoch bereits einen lokalen Slack-Multiplikator von mindestens 17/10 bei normiertem Ziel k_C. Auch der kleinere globale Isolationskoeffizient reicht mit diesem lokalen Preis nicht für 295.

## Anhang: V8/Node-Prüfer der lokalen Konten

Als JS-Datei speichern und mit Node rechnen. Alle verwendeten Zahlen und Bitmasken werden ganzzahlig exakt dargestellt. Die gebildeten 16-Bit-Masken verwenden Bitpositionen 4y+z.

```js
'use strict';
function run(){
const pop=new Uint8Array(65536), rm=new Uint8Array(65536),cm=new Uint8Array(65536);
for(let s=1;s<65536;s++){let i=31-Math.clz32(s&-s);pop[s]=1+pop[s&(s-1)];rm[s]=rm[s&(s-1)]|1<<(i>>2);cm[s]=cm[s&(s-1)]|1<<(i&3);}
const cross=new Uint16Array(65536);const masks=Array.from({length:7},()=>[]), reps=masks.map(()=>[]);
for(let s=1;s<65536;s++){let m=pop[s],R=rm[s],C=cm[s];if(m<=6)masks[m].push(s);if((m===2||m===3)&&pop[R]===m&&pop[C]===m)for(let y=0;y<4;y++)for(let z=0;z<4;z++)if(!(R>>y&1)&&!(C>>z&1))cross[s]|=1<<(4*y+z);}
const perms=[];for(let a=0;a<4;a++)for(let b=0;b<4;b++)for(let c=0;c<4;c++)for(let d=0;d<4;d++)if(new Set([a,b,c,d]).size===4)perms.push([a,b,c,d]);
for(let m=1;m<=6;m++)for(let s of masks[m]){let good=true;outer:for(let p of perms)for(let q of perms){let u=0,v=s;while(v){let i=31-Math.clz32(v&-v);v&=v-1;u|=1<<(4*p[i>>2]+q[i&3]);}if(u<s){good=false;break outer;}}if(good)reps[m].push(s);}
const best=Array(6).fill(Infinity),bounds=Array(6).fill(Infinity),R=Array(6).fill(null),n=Array(6).fill(0);
const b=new Int32Array(4),c=new Int32Array(4),d=new Int32Array(4);
function alt(x0,x1,x2,x3,u,k){
 const all=rm[x0]|rm[x1]|rm[x2]|rm[x3], all2=cm[x0]|cm[x1]|cm[x2]|cm[x3]; if(all!==15||all2!==15)return;
 n[k]++;
 b[0]=x0;b[1]=x1;b[2]=x2;b[3]=x3;c.fill(0);d.fill(0);
 let uv=0,uw=0;
 for(let x=0;x<4;x++){let v=b[x];uv|=rm[v]<<(4*x);uw|=cm[v]<<(4*x);while(v){let i=31-Math.clz32(v&-v);v&=v-1;c[i>>2]|=1<<(4*x+(i&3));d[i&3]|=1<<(4*x+(i>>2));}}
 let Z=0,B=0,A=0;
 for(const f of [b,c,d]) {let g=f[0]|f[1]|f[2]|f[3];for(let i=0;i<4;i++){let s=f[i];Z+=5*pop[s]-4-pop[rm[s]]*pop[cm[s]];B+=pop[cross[s]];A+=pop[cross[s]&g];}}
 const r=3*(k+4)-pop[u]-pop[uv]-pop[uw];
 let tr=0;for(let i=0;i<4;i++)for(let v=rm[b[i]];v;v&=v-1){let y=31-Math.clz32(v&-v);tr+=pop[cm[b[i]]&(u>>(4*y))&15];}
 let T=tr-k-4,S=5*Z+10*T-8*r-20*k;
 const score=B-4*A+2*S-k;if(score<best[k]){best[k]=score;R[k]={Z,T,r,S,B,A,x0,x1,x2,x3};}
 
}
function part(p,left,L){if(p.length===4){if(left)return;let [a,b,c,d]=p,k=a+b+c+d-4;for(let x of reps[a])for(let y of masks[b])for(let z of masks[c])for(let w of masks[d])alt(x,y,z,w,x|y|z|w,k);return;}for(let i=1;i<=L&&i<=left;i++)part([...p,i],left-i,i);}
for(let m=5;m<=9;m++)part([],m,6);
return {best:best.slice(1),R:R.slice(1),n:n.slice(1),bounds:bounds.slice(1)};
}
const result=run();
const expected=[540,15849,249172,3220509,12808552];
if(result.best.some(x=>x<0)||result.n.some((x,i)=>x!==expected[i])) throw new Error(JSON.stringify(result));
console.log(JSON.stringify({minimum:result.best, counts:result.n, witnesses:result.R},null,2));
```
