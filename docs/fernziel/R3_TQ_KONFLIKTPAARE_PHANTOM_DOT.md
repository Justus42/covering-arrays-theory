Außerhalb der Stufen, ungeprüft, kein Status.

# Konfliktpaare buchen: Schichtstabilität und der Ein-Zeilen-Phantomfall

19. Dezember 2026. OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Keine Repo-Änderung, kein Lean. Anschluss: [Nr. 275/276 und Hall-Bilanz](https://github.com/Justus42/covering-arrays-theory/blob/main/docs/fernziel/R3_TQ_HALL_KOLLISIONEN_WIEDERVERWENDUNG_DOT.md) sowie „Streifenstabilität ohne gemeinsame Sollpartition“. \(B=q^q,\ Q=q^{q-2}\), \(N=B+d\), zwei feste Anker.

| Aussage | Belegart | Reichweite |
|---|---|---|
| Im kritischen Fenster müssen ungefähr q/2 fast minimale Anker-Schichten viele Konflikte pro Überschusszeile und ein lineares Richtungsspektrum tragen | hergeleitet | ohne Geradeneinfachheit |
| Lokale Stabilität \(\nu=o(qc)\) in Schichten mit \(c=O(Q/q)\) würde Lemma Z liefern | hergeleitet | Stabilität selbst offen |
| Bei c=1 haben alle doppelten Projektionen einen gemeinsamen Mittelpunkt; fehlt er, existiert ein Matching von Größe ≥⌊q/2⌋ | hergeleitet | genaue Struktur des Konfliktgraphen |
| Phantom existiert bei q=3; ausgeschlossen bei q=4 | explizit / vollständige Rechnung | kein asymptotischer Existenz- oder Nichtexistenzsatz |

## 1. Überschuss nach Schicht und Richtung

**Hergeleitet.** Für ein Ankerlabel \(\lambda=(u,v)\) bezeichne S_λ die alten Wörter in dieser Schicht. Je ausgelassenem alten Zweierpaar I überdeckt S_λ alle Q Projektionen. Setze \(c_\lambda=|S_\lambda|-Q\). Die Summe der Wiederholungen in **jeder** dieser Projektionen ist exakt \(c_\lambda\); über \(\lambda\) summiert sich \(c_\lambda\) zu d.

Eine Konfliktkante verbindet zwei alte Wörter derselben Schicht im Abstand höchstens zwei. Wähle je Kante eines zeilendisjunkten Matchings ein Zweierpaar I, das ihren Unterschiedsträger enthält. Für festes I liegen die gebuchten Kanten in Projektionsfasern. Eine Faser mit m Zeilen enthält höchstens \(\lfloor m/2\rfloor\le m-1\) Matchingkanten. Damit lassen sich auf I höchstens \(c_\lambda\) Matchingkanten buchen. Mit \(r_\lambda\) verschiedenen verwendeten Zweierpaaren gilt für **jede** solche Buchung

    M_λ ≤ r_λ c_λ;        M_λ ≤ (Q+c_λ)/2.

Das gilt ebenso für die Konflikte im Vertreterkern. Die Überschusskapazität steht in jeder Orientierung erneut zur Verfügung.

**Hergeleitet.** Im Fenster \(d\le C Q\) liefert die vorige Teilkernbarriere einen global zeilendisjunkten Konfliktbestand von \((1/2-o(1))qQ\) Paaren. Es gibt höchstens \(q/4\) Schichten mit \(c_\lambda>4C Q/q\); sie tragen zusammen höchstens \(qQ/8+d/2\) Paare. Schichten mit \(M_\lambda<qc_\lambda/(8C)\) tragen zusammen höchstens \(qQ/8\) Paare. Nach beiden Streichungen verbleiben somit \((1/4-o(1))qQ\) Paare in mindestens \((1/2-o(1))q\) Schichten mit

    1 ≤ c_λ ≤ 4C Q/q,     M_λ ≥ q c_λ/(8C),     r_λ ≥ q/(8C).

Es genügt also für einen Fensterausschluss, für Schichten auf q Spalten mit Stärke q−2 und \(c=O(Q/q)\) die Matchingzahl gleichmäßig durch \(o(qc)\) zu begrenzen. Separat: Die Zahl der Ankerpaare mit \(c_\lambda>0\) ist im Fenster mindestens \(q-O_C(1)\), da jede solche Schicht höchstens \((Q+c_\lambda)/2\) Paare trägt.

## 2. Die Schicht mit nur einer Zusatzzeile

**Hergeleitet.** Sei \(c=1\). Zu jedem ausgelassenen Zweierpaar I gibt es genau eine doppelt belegte Faser \(F_I\). Die Übereinstimmung der Überschussmarginalen auf der Schnittprojektion zweier benachbarter Paare I,J zwingt \(F_I,F_J\) in **denselben** Dreischnitt, wenn I und J eine Achse gemeinsam haben. Für jede feste Achse l bilden die Zweierpaare, die l vermeiden, einen zusammenhängenden Johnson-Graphen (für q=3 nur ein Knoten). Alle diese Fasern fixieren daher denselben l-Wert. Über l entsteht ein gemeinsames Wort x, durch das alle \(F_I\) gehen.

Ist x eine Zeile, entfernt das Löschen von x exakt die einzige Wiederholung in jeder Projektion. Andernfalls heißt x hier **Phantom**. Alle Konflikte sind dann durch die je zwei tatsächlichen Zeilen in den Fasern \(F_I\) beschrieben. Jede solche Zeile unterscheidet sich in einer oder zwei Achsen von x. Bezeichne mit \(n_i\) die Zahl der Zeilen auf der i-Achse durch x (ohne x). Wegen \(n_i+n_j\le2\) gibt es nur folgende Möglichkeiten:

1. Eine Achse trägt zwei Zeilen. Dann tragen die übrigen Achsen keine. Die beiden Achsenzeilen bilden eine Konfliktkante. Jedes Zweierpaar unter den übrigen q−1 Achsen liefert eine eigene, davon und von den anderen Paaren disjunkte Konfliktkante. Die Matchingzahl ist \(1+\binom{q-1}{2}\).
2. Jede Achse trägt höchstens eine Zeile. Seien u Achsen leer. Falls u=0, bilden die q Achsenzeilen eine Clique, also Matchingzahl \(\lfloor q/2\rfloor\). Falls u>0, paare jede belegte Achse mit der eigenen Zweierstützzeile in der Fläche zu **einer** fest gewählten leeren Achse; die Partner sind verschieden. Jedes Zweierpaar unter den u leeren Achsen liefert darüber hinaus eine disjunkte Kante. Das gibt \(q-u+\binom u2\) Paare; dies ist auch eine obere Schranke, weil andere Konflikte mindestens eine Achsenzeile brauchen.

Somit hat ein Phantom bei genau einer Zusatzzeile immer mindestens \(\lfloor q/2\rfloor\) global disjunkte Konfliktpaare in der Schicht. Das lokale Stabilitätsziel aus §1 würde folglich bereits die Nichtexistenz solcher Phantom-Schichten für hinreichend große q verlangen.

**Gerechnet.** q=3: \(\{000,011,102,222\}\) deckt jede Einerspalte. Die jeweils doppelten Werte ergeben x=002, das nicht vorkommt. Die beiden Konfliktpaare 000/011 und 102/222 sind disjunkt. Somit ist die einfache Buchung „höchstens ein Paar pro Überschusszeile“ selbst in echten Schicht-CAs falsch.

**Gerechnet.** q=4: Vollständige Suche nach 17 verschiedenen Zeilen, die 0000 nicht enthalten und jede Paarprojektion genau einmal außer 00 genau zweimal treffen. Die Faser zu den ersten beiden Werten 0,0 enthält zwei Zeilen. In jeder der übrigen Koordinaten haben ihre geordneten Werte nach Permutation der Nichtnullsymbole genau einen der Typen (0,0), (0,1), (1,0), (1,2). Gleichheit bei einem Nichtnullwert wäre wegen einer der zuerst fixierten Nullkoordinaten verboten. Damit sind die neun gültigen Starttypen im Anhang vollständig; alle 4167 Suchknoten enden ohne Zeugen. Voraussetzung ist nur 2-Deckung auf vier Spalten, nicht die Existenz eines vorgegebenen OA, aus dem man zum Zeugen starten müsste. q≥5 wird hier nicht entschieden.

## 3. Kleiner Überschuss: formales gemeinsames Korrekturmuster

**Hergeleitet.** Schreibe \(D_W\) für das nichtnegative Multiset des Projektionsüberschusses auf einer Menge W von q−2 alten Spalten; jedes \(D_W\) hat Masse c. Die Marginalen stimmen auf Schnittmengen überein, denn die uniforme Basis hat dieselben Projektionen. Definiere \(D_Z\) auf kleineren Mengen durch Projektion. Für \(c+\lfloor\log_2 c\rfloor\le q-2\) gibt es **ein** Multiset aus c vollständigen Wörtern, dessen Projektionen alle \(D_W\) sind. Die Wörter müssen im Array nicht vorhanden sein.

Beweis: Wähle eine Marginale mit maximaler Atomzahl k≤c. Höchstens k−1 Koordinaten genügen, ihre verschiedenen Atome zu unterscheiden (greedy jeweils zwei noch nicht getrennte Muster trennen). Nenne diese Achsenmenge A. Jede Marginale auf A∪{j} hat höchstens k, aber bereits auf A genau k verschiedene Atome; folglich ist die j-Koordinate für jedes A-Atom festgelegt. Das definiert c vollständige Wörter mit Multiplizitäten. Auf jeder Menge von höchstens \(t=q-2-|A|\) Achsen stimmen die Projektionen mit den vorgegebenen Daten überein: die Vereinigung mit A liegt noch in einer Marginalen des Systems, und alle Werte sind dort durch A bestimmt.

Zwei Multisets der Masse c mit denselben t-Marginalen sind gleich, falls \(c<2^t\). Denn eine nichttriviale ganzzahlige Differenz mit verschwindenden t-Marginalen hat positive Masse ≥\(2^t\): bei t=0 folgt dies aus Summe null; sonst gibt es eine Koordinate mit mindestens zwei aktiven Symbolen, und jeder der beiden Slices hat verschwindende (t−1)-Marginalen. Wende dies auf jede große Marginale W an. Aus \(|A|\le c-1\) und der angegebenen Schranke folgt \(c<2^t\). Das zeigt Existenz und Eindeutigkeit. Sind die c Wörter als Multiset tatsächlich in der Schicht enthalten, entfernt ihr Löschen den Überschuss vollständig. Das Argument reicht nicht bis zur im Fenster typischen exponentiell großen Schichtreserve; es ist ein Test kleiner Korrekturmuster, kein Stabilitätsbeweis.

## Anhang: vollständige Suche für q=4

Als Node-Skript; es setzt nur die paarweisen Kapazitäten und das Verbot der Nullzeile voraus. Die Ausgabe zählt Aufrufe des Backtracking, nicht Symmetrieklassen der vollständigen Arrays.

```js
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
```
