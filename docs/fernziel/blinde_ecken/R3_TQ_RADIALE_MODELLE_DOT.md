Außerhalb der Stufen, ungeprüft, kein Status.

# Komplementäre Ballung: ein konsistentes Modell über viele Schnitte

19. Dezember 2026. OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Keine Repo-Änderung, kein Lean. Anschluss an „Isolierte Ecken: Zweites Moment und Orientierungsballung“. Nicht mit [Nr. 232](https://github.com/Justus42/covering-arrays-theory/blob/main/docs/THEOREMS.md#L369) verwechseln: Dort tragen Flächen hohen Wert v, hier geht es um blinde Markierungen durch kurze Flächen an isolierten Punkten.

| Aussage | Belegart | Reichweite |
|---|---|---|
| Alle sechs Orientierungen eines Viererschnitts können gleichzeitig fast q² gute Zweierflächen tragen | hergeleitet und gerechnet | echte Stärke 2 im Viererschnitt |
| Alle Schnitte bis Dimension s=o(√q) durch denselben Mittelpunkt lassen sich gleichzeitig konsistent realisieren | hergeleitet | unendlich viele Alphabetgrößen q; globaler Überschuss nicht im kritischen Fenster |
| Ein einzelner gemeinsamer linearer Paritätskern kann die oberste Schicht nicht billig vervollständigen | hergeleitet | Hindernis nur für die beschriebene Supportschichtung |
| Häufigkeit im Fenster d≤Cq^(q−2) | offen | Modell verletzt das globale Zeilenbudget |

## 1. Konstruktion

**Hergeleitet.** Sei r eine Primzahl, q=r+1, und unterscheide im Alphabet ein Symbol 0. Die übrigen r Symbole werden mit dem **ganzen** Körper F_r beschriftet; seine Null ist also kein ausgezeichnetes Alphabetsymbol 0. Fixiere n=q+2 Achsen und eine Schranke s mit 4≤s≤r. Für jede Trägermenge U der Größe 2≤j≤s wähle, unabhängig von allen anderen Trägern, j paarweise verschiedene Paritätsspalten \(h_i=(1,i)\) für \(0≤i<j\) in der natürlichen Ordnung von U. Auf U nimm die beiden Fasern

    Σ h_i a_i = (0,0)   oder   Σ h_i a_i = (0,1),

außerhalb U steht das ausgezeichnete Symbol 0. Jede Faser hat \(r^{j-2}\) Zeilen. Fixiert man j−2 Werte dann geben die zwei verbleibenden linear unabhängigen Spalten jeweils eine eindeutige Lösung. Die beiden Lösungen unterscheiden sich **in beiden freien Werten**, weil (0,1) in keiner der gewählten Spaltenrichtungen liegt. Keine Inzidenzannahme zwischen Paritätsmatrizen verschiedener Träger wird gebraucht: Eine einmal festgelegte Zeile mit Träger U gehört zu genau den nullzentrierten Schnitten, deren freie Koordinaten U enthalten.

**Hergeleitet.** Jeder nullzentrierte Schnitt mit u≤s freien Achsen (u≥2) ist von Stärke u−2. Bei einer Vorschrift auf u−2 Koordinaten wähle als Träger genau die vorgeschriebenen Nichtnullpositionen plus die zwei freien Achsen. Die zugehörige Faser löst die Vorschrift. Insbesondere gelten **alle** sechs Zweierprojektionen in jedem Viererschnitt, und verschiedene Schnitte sind identisch auf ihren gemeinsamen Zeilen. Für die Vollüberdeckung in n Achsen kann man alle Wörter mit Gewicht ≥s+1 ergänzen: Muster mit h≤s−2 vorgeschriebenen Nichtnullwerten sind schon gedeckt, und bei h≥s−1 wählt man beide freien Werte nichtnull. Keine dieser Ergänzungen ändert einen nullzentrierten Schnitt bis Dimension s.

## 2. Wie viel Ballung entsteht?

**Hergeleitet.** Ein u-Schnitt hat genau \(2\sum_{j=2}^{u}\binom uj r^{j-2}=(2+O(1/r))q^{u-2}\) Zeilen für u≥4. Für eine Orientierung mit zwei freien Achsen betrachtet man die \(r^{u-2}\) Flächen mit ausschließlich nichtnull festgelegten Werten: jede enthält exakt zwei Zeilen aus dem vollen Träger, mit unterschiedlichen Werten in beiden freien Achsen. Nur Zeilen der Gewichte u−1 oder u−2 können diese Fasern weiter füllen. Pro Orientierung können sie höchstens \(4r^{u-3}+2r^{u-4}\) Fasern verderben. Also sind (1−O(u/r))q^{u−2} Flächen in **jeder** Orientierung gute Zweierflächen, für u=o(√r) bzw. insbesondere festes u.

Ein Nichtnullpunkt kann nur von Zeilen mit Gewicht ≥u−1 auf einer Achse erreicht werden. Jede Vollträgerzeile erreicht höchstens ur Nichtnullpunkte; jede Zeile mit genau einer Null höchstens r. Unter den \(r^u\) Nichtnullpunkten sind damit höchstens \(2u r^{u-1}+2u r^{u-2}\) nicht isoliert. Die verdorbenen Fasern kosten über alle Orientierungen höchstens \(\binom u2(4r^{u-1}+2r^{u-2})\) weitere Punkte. Für u=o(√r) sind folglich \((1-o(1))r^u\) Punkte im Schnitt isoliert und tragen gleichzeitig sämtliche \(\binom u2\) möglichen Markierungen. **Das ist lokale Isolation im Schnitt.** Die späteren globalen Ergänzungen können die Punkte auf zusätzlichen Achsen erreichen; der Ursprung selbst bleibt global isoliert. Für festes u=4 saturieren die drei komplementären Paarzählungen aus dem letzten Bericht bis auf einen Faktor \(1-o(1)\).

**Schlanker Viererschnitt.** Für u=4 kann man die unteren Schichten vereinfachen: auf den sechs Zweierträgern je zwei gleiche Nichtnullwerte auf beiden Achsen, auf den vier Dreierträgern alle r konstanten Wörter, und oben unverändert die beiden Paritätsfasern. Dann hat jeder Viererschnitt exakt \(2r^2+4r+12=2q^2+10\) Zeilen. Alle Vorschriften bleiben gedeckt (zwei Nichtnullwerte: voller Träger; genau einer: konstanter Dreier; keiner: Zweier). Alle Flächen mit zwei verschiedenen festgelegten Nichtnullwerten sind gute Zweierflächen.

| q | u | Zeilen | gute Zweierflächen je Orientierung (min…max, einschließlich Nullfasern) | isolierte Nichtnullpunkte mit allen Markierungen |
|---:|---:|---:|---:|---:|
| 6 | 4, schlank | 82 | 21…21 | 15 |
| 8 | 4, schlank | 138 | 43…43 | 189 |
| 12 | 4, schlank | 298 | 111…111 | 3345 |
| 18 | 4, schlank | 658 | 273…273 | 33819 |
| 12 | 5, regulär | 4112 | 1159…1414 | 1397 |

## 3. Warum das nicht in das kritische Fenster führt

**Hergeleitet.** Die wirkliche Ergänzung mit hohen Trägergewichten ist teuer. Ein naheliegender sparsamer Ersatz, ein einziger gemeinsamer linearer Zweiparitätskern auf dem Vollträger, hat bereits eine unbedingte Obstruktion. Präziser: Erlaube im Vollträger O(1) Nebenklassen eines festen Kerns der Dimension n−2 über F_r und in jedem der drei relevanten Teilträger (zwei mit n−1, einer mit n−2 Koordinaten) die üblichen O(r^{j−2}) Zeilen. Eine Rang-zwei-Prüfmatrix mit n=r+3 Spalten hat zwei linear abhängige Spalten (oder eine Nullspalte, die dieselbe Argumentation liefert): es gibt nur r+1 projektive Richtungen. Löscht man genau dieses Spaltenpaar, hat jede Vollträger-Nebenklasse Projektionsgröße höchstens \(r^{n-3}\). Die drei Teilträger addieren nur \(O(r^{n-3})\). Die \(r^{n-2}\) Nichtnullmuster auf den übrigen Achsen erfordern also \(\Omega(r^{n-2})=\Omega(q^q)\) **weitere** Zeilen relativ zu diesem Ansatz. Das schließt keinen nichtlinearen Aufbau und keine wechselnden Kerne aus.

**Offen.** Viererschnitte und sogar alle kleinen Schnitte um einen gemeinsamen Mittelpunkt können die Ballung also nicht grundsätzlich verbieten. Für eine Fenster-Aussage muss man die Zeilenkosten der Verträglichkeit um **viele verschiedene Mittelpunkte** oder die hohen Trägerschichten global mitrechnen. Die bekannte Forderung, dass viele belastete isolierte Punkte Ballung in komplementären Orientierungen erzwingen, bleibt gültig. Das Modell zeigt nur, dass lokale Überdeckung und Konsistenz an einem einzigen Mittelpunkt nicht ausreichen.

## Anhang: Zählprobe

Als Node-Skript speicherbar; es wird jede Stärke-(u−2)-Projektion sowie die isolierten Nichtnullpunkte und ihre Markierungen direkt aus der Zeilenliste geprüft.

```js
function calc(r,s,diagLow=false){
 const q=r+1, mask=[...Array(s).keys()], comb=(V,k)=>k===0?[[]]:V.flatMap((x,i)=>V.length-i>=k?comb(V.slice(i+1),k-1).map(z=>[x,...z]):[]);
 const mod=x=>((x%r)+r)%r, ps=[];
 for(let k=2;k<=s;k++)for(const U of comb(mask,k)){
   if(diagLow&&k<s){for(let v=1;v<=(k===2?2:r);v++){let p=Array(s).fill(0);for(const i of U)p[i]=v;ps.push(p);}continue;}
   for(let j=0;j<r**(k-2);j++){
     let p=Array(s).fill(0),i=j,a=0,b=0;
     for(let l=0;l<k-2;l++){let x=i%r;i=i/r|0;p[U[l]]=x+1;a+=x;b+=l*x;}
     for(let d=0;d<2;d++){
       let v=mod(d-b+(k-2)*a),u=mod(-a-v);
       p[U[k-2]]=u+1;p[U[k-1]]=v+1;ps.push([...p]);
     }
   }
 }
 const key=(p,K)=>K.reduce((x,k)=>q*x+p[k],0);
 if(new Set(ps.map(p=>key(p,mask))).size!==ps.length)throw Error('repeated row');
 const pair=comb(mask,2), faces=pair.map(U=>{let K=mask.filter(x=>!U.includes(x));let F=new Map();for(let p of ps){const z=key(p,K),C=F.get(z)||[];C.push(p);F.set(z,C);}
 if(F.size!==q**(s-2))throw Error('coverage');
 let G=new Map([...F].filter(([_,C])=>C.length===2&&U.every(i=>C[0][i]!==C[1][i])));return {K,U,G};});
 const proj=mask.map(i=>{let K=mask.filter(x=>x!==i);return {K,set:new Set(ps.map(p=>key(p,K)))};});
 let h=0,all=0;
 for(let j=0;j<r**s;j++){let i=j,p=Array(s);for(let l=0;l<s;l++){p[l]=i%r+1;i=i/r|0;}if(proj.some(({K,set})=>set.has(key(p,K))))continue;h++;
 if(faces.every(({K,U,G})=>{let f=G.get(key(p,K));return f&&U.every(u=>f.every(a=>a[u]!==p[u]));}))all++;}
 return {q,s,N:ps.length,good:[Math.min(...faces.map(f=>f.G.size)),Math.max(...faces.map(f=>f.G.size))],isoNonzero:h,allMarks:all,nonzero:r**s};
}
for(const [r,s,d] of [[5,4,true],[7,4,true],[11,4,true],[17,4,true],[11,5,false]])console.log(calc(r,s,d));
```
