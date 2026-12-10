# R3/R4 – HALL-TEST: Messung und exakter Farbtest

**Ergebnis:** Beide F4-A-Zeugen besitzen in allen fünf Projektionen Hall-Defekt 12 und sind daher in keiner dieser Projektionen Lift-Mengen (Lift: 15). Für die vorgegebene Lift-Menge bei q=4 ist das gesamte Fenster bis N=328 **UNSAT**, auch mit Mehrfachfarben. Eine exakte vollständige Enumeration eines notwendigen Einfarbenproblems ergibt sogar die Untergrenze N≥336. Das Positiv-Gate an CA(340) ist SAT. Keine Repoänderung.

## 0. Lesestand

- Repo [`Justus42/covering-arrays-theory`, claude/moonshots, e941e77715220b4aba2f95afe70620ba24ab463a](https://github.com/Justus42/covering-arrays-theory/commit/e941e77715220b4aba2f95afe70620ba24ab463a).
- [Auftrag](https://github.com/Justus42/covering-arrays-theory/blob/e941e77715220b4aba2f95afe70620ba24ab463a/docs/fernziel/AUFTRAG_CHATGPT_HALL_TEST.md), Blob `90275658b80a23909829c2864884680b4c9f5bb9`.
- `docs/fernziel/R3_TQ_HALL_TRANSPORT_CHATGPT.md`, Blob `b6a6c96811f754cdeadf5a775880e81dc3e50111`, H0/H1, §4.1–4.3, §5.
- `docs/fernziel/R3_TQ_F4A_CHATGPT.md`, insbesondere die zwei expliziten Wortlisten in §2.1/2.2; keine Behauptung über deren Isomorphie untereinander.
- `docs/fernziel/R3_TQ_LEMMA_E_MESSUNG_CHATGPT.md`, Blob `31cdc2472439ec2fbba709984e05c9289bf53b84`, Messcode und Eingabedateien.
- Ergänzend ausschließlich für die konkret geforderte Dreibein-Kontrolle: die im Hall-Bericht referenzierte Konstruktion in `docs/fernziel/claude/R3_TQ_LEMMA_Z_FABLE.md` §2.2, am selben Commit.
- ca-tools [`chrispbsmolen/ca-tools`, 0030f9bd97c2692e8de8254beb92e18f6b20a644](https://github.com/chrispbsmolen/ca-tools/commit/0030f9bd97c2692e8de8254beb92e18f6b20a644), `table/arrays/CA_340_4_6_4.txt` (Blob `c448e1ce8a39a97db55b48f127800be76d17aec2`), `table/arrays/CA_4250_5_7_5.txt` (Blob `4f4858081773adae81940662b027aeaf4732611d`). Beide vollständig über den Connector gelesen und gemessen.

Koordinaten nullbasiert. Alphabet 0,...,q−1. Keine anderen q als die im Auftrag genannten.

## 1. H-Messung

**Status: Messung, mit exakter Ganzzahlarithmetik für H,E,V.** Der Algorithmus markiert alle belegten Geraden über die Projektionen. Für jede 2-Fläche berechnet er das Produkt der tatsächlich vertretenen Koordinatenwerte und summiert über die darin liegenden leeren Punkte 2/t(x). Um Rundungsfehler auszuschließen, wird 420V als Ganzzahl akkumuliert. Alle t(x)≤7 teilen 840. E wird unmittelbar aus allen Flächengrößen summiert. Für jede Projektions-2-Fläche ermittelt ein vollständiges Matching-DP die maximal erreichbare Anzahl verschiedener Spalten bei höchstens einer Kante je Zeile; auch bei Mehrfachbelegung werden für H nur die unterschiedlichen projizierten Kanten benutzt. Die H-Summe zählt jedes Paar freier Richtungen in jeder Projektion genau einmal. Alle geprüften Mengen sind lochfrei; die beiden großen Eingaben und die beiden F4-A-Zeugen haben die angegebenen Anzahlen verschiedener Wörter.

| Menge | q | N | H | V | E | H/(qE) | V/(qE) | H+5E | H1 numerisch |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Dreibein, lokal | 4 | 5 | 2 | 6 | 3 | 0,166667 | 0,500000 | 17 | ja, nur lokal |
| F4-A 1 | 3 | 33 | 60 | 120 | 60 | 0,333333 | 0,666667 | 360 | ja |
| F4-A 2 | 3 | 33 | 60 | 120 | 60 | 0,333333 | 0,666667 | 360 | ja |
| CA(340;4,6,4) | 4 | 340 | 1189 | 2310 | 1260 | 0,235913 | 0,458333 | 7489 | ja |
| CA(4250;5,7,5) | 5 | 4250 | 24375 | 45125 | 23625 | 0,206349 | 0,382011 | 142500 | ja |

Dreibein gewählt gemäß Fable mit m=2, a1=0,a2=3,b1=3: `{110,220,001,302,033}`. Es bestätigt §4.1: h-Werte 1,1,0, daher H=3(m−1)−1=2. Die Tabelle verwendet ausdrücklich den verlangten Nenner qE auch lokal; dort ist jedoch n=3 statt n=q+2, und die natürliche lokale Hall-Obergrenze ist (n−2)E=3, nicht qE=12. Die numerische H1-Prüfung dort ist keine Anwendung des globalen Satzes.

### 1.1 Einzelprojektionen

| Menge | H(A_0) | H(A_1) | H(A_2) | H(A_3) | H(A_4) | H(A_5) | H(A_6) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Dreibein | 1 | 1 | 0 | – | – | – | – |
| F4-A 1 | 12 | 12 | 12 | 12 | 12 | – | – |
| F4-A 2 | 12 | 12 | 12 | 12 | 12 | – | – |
| CA340 | 203 | 195 | 198 | 191 | 205 | 197 | – |
| CA4250 | 4125 | 3875 | 4750 | 4125 | 3000 | 1625 | 2875 |

| Menge | Größen der Projektionen A_i |
|---|---|
| Dreibein | 5,5,5 |
| F4-A 1/2 | 33,33,33,33,33 |
| CA340 | 338,338,338,337,336,338 |
| CA4250 | 4250,4250,4250,4250,4250,4250,4250 |

Die vollständigen Defekthistogramme und die zusätzlichen schweren Geraden-Grade stehen im Rohprotokoll. In CA340 kommt auch ein Defekt 2 vor (i=1), in CA4250 bei i=0,2,4,6. Die H1-Prüfung ist bei allen diesen Beispielen bereits durch V≤5E erfüllt; sie ist deshalb kein scharfer empirischer Test des Hall-Transportterms. Die Messungen zeigen simultan positive Defekte, aber keine Aussage über deren asymptotische Skalierung im billigen Fenster.

## 2. Farbtest q=3

**Status: rechnergestützt + Invariantenargument.** Die Gruppengrößen des Lifts sind (2,1,1), bis auf Koordinatenpermutation. Der Lift besitzt 33 Punkte und nach §4.3 genau (2+2+1)·3=15 Hall-Defekte. Eine separate vollständige Enumeration (`lift3.py`) bestätigt die 54 Flächen mit Histogramm h=0:39, h=1:15. Beide F4-A-Zeugen haben in jeder Projektion ebenfalls 33 Punkte, aber Histogramm h=0:42, h=1:12. Koordinatenpermutationen vertauschen die Flächen; unabhängige Symbolpermutationen erhalten die Matchinggrößen. Somit ist die H-Summe invariant.

| Projektion | Größe | H | Lift-isomorph? |
|---|---:|---:|---|
| Lift | 33 | 15 | ja |
| F4-A 1, alle fünf | 33 | 12 je Projektion | nein |
| F4-A 2, alle fünf | 33 | 12 je Projektion | nein |

Keine brute-force Isomorphiesuche erforderlich. Der Befund schließt nur diese konkreten Zeugen als Lift-Realisierungen aus, nicht die Färbbarkeit des q=3-Lifts an sich (nicht beauftragt).

## 3. Exakter Farbtest q=4

### 3.1 Modell und Gate

**Status: Beweis (Modelläquivalenz), rechnergestützt (Gate).** Wähle i als letzte Koordinate; dies ist ohne Einschränkung möglich. Für A⊆[4]^5 sind die Variablen x_(a,c) für a∈A und c∈[4] boolesch. Jede Faser muss mindestens eine Farbe enthalten, alle 4-Koordinaten-Projektionen müssen vollständig sein, und Σx≤N₀. Punkte außerhalb A erhalten keine Variable. Damit ist das Modell exakt äquivalent zur geforderten Lochfreiheit und Gleichheit π_−i(S)=A. Insbesondere sind bei N₀=|A| genau Einzelfarben erlaubt, später Mehrfachfarben. Die Einzelfarben werden nicht künstlich vorgeschrieben.

Gate: A=π_−5(CA340) hat 338 Punkte. Das Modell hat 1352 Variablen; mit 338 Faserbedingungen, 3840 Projektionsbedingungen, einer Kardinalitätsbedingung und 1352 Einheitsbedingungen für den bekannten Zeugen sind es 5531 Constraints. Der bekannte Zeuge wird vollständig als Belegung in das Modell eingesetzt und Z3 prüft SAT. Die Lochfreiheit des Zeugen wird außerdem durch direkten Test aller 4-Projektionen kontrolliert. **Gate bestanden.** Dies ist ein Test mit bekannter Belegung, keine Behauptung eines erfolgreichen freien SAT-Suchlaufs. Die vollen Modelle für N₀=288 und 328 sind beigelegt, werden aber durch die folgende exakte notwendige Bedingung entschieden; kein direkter Vollmodell-SAT-Lauf behauptet.

### 3.2 Schichtreduktion

**Status: Beweis.** Setze T = { (u,v,w):u+v+w=0 mod 4 } minus (0,0,0) plus (1,0,0),(0,1,0),(0,0,1). Für die balancierten Gruppen (2,2,1) ist

A = { (a,b,d,e,w): ((a+b) mod 4,(d+e) mod 4,w) ∈ T }.

Die vier Schichten w=0,1,2,3 haben 80,80,64,64 Punkte. In den letzten beiden Schichten ist A genau die zyklische Hyperfläche a+b+d+e=−w mod 4. Für jede feste Farbe c und w muss die Menge B_(w,c) der vier verbleibenden Koordinaten, die diese Farbe tragen, auf **jedem Koordinatenpaar** alle 16 Wertepaare enthalten: Dies ist gerade die Lochfreiheit für die 4-Koordinaten-Auswahl aus w, Farbe und diesem Paar. Mehrfachfarben ändern diese notwendige Bedingung nicht. Unterschiedliche Farben werden als unterschiedliche Zeilen gezählt. Die beiden zyklischen Schichten sind durch eine Symboltranslation in einer Koordinate äquivalent.

### 3.3 Vollständige Enumeration des Einfarbenproblems

**Status: exakt rechnergestützt.** Auf P={x∈[4]^4:Σx=2 mod 4} gibt es keine Teilmenge mit höchstens 21 Punkten, deren sechs Paarprojektionen vollständig sind. Der nachfolgende Algorithmus `cover21.cpp` entscheidet die Aussage durch vollständige Enumeration, nicht durch Fließkomma-Optimierung:

1. Falls eine Überdeckung mit ≤21 Punkten existiert, kann sie auf genau 21 verschiedene Punkte erweitert werden (P hat 64 Punkte; Hinzufügen erhält die Überdeckung).
2. Jede der vier Schichten x₀=a hat 16 mögliche Punkte. Die vollständigen Paarprojektionen mit x₀ erzwingen alle vier Symbole in jeder der drei anderen Koordinaten. Alle Teilmengen der Größen 4,5,6 werden enumeriert. Es gibt keine gültige 4-Punkt-Schicht, je 96 gültige 5-Punkt-Schichten und 960 gültige 6-Punkt-Schichten. Weniger als 4 ist trivial unmöglich. Bei Gesamtgröße 21 muss die Verteilung also (6,5,5,5) sein.
3. Die eindeutige Sechser-Schicht wird mittels x₀→x₀−a, x₁→x₁+a (mod 4) auf x₀=0 verschoben. Diese Bijektion erhält P und alle Paarüberdeckungsbedingungen.
4. Jede Schichtmenge wird mit 48 Bits kodiert: je 16 für die drei Paarprojektionen unter x₁,x₂,x₃. Die Maskenunion muss sämtliche 48 Bits enthalten. Nach drei Schichten wird nur dann verworfen, wenn in einem Paar mehr als fünf Wertepaare fehlen; die vierte Schicht kann höchstens fünf ergänzen. Alle übrigen vierten Schichten werden vollständig geprüft.

| Prüfschritt | Anzahl |
|---|---:|
| Zulässige Schichten der Größe 4 (je a) | 0 |
| Zulässige Schichten der Größe 5 (je a) | 96 |
| Zulässige Schichten der Größe 6 (je a) | 960 |
| Dreifachkombinationen | 8.847.360 |
| Nach sicherem Filter | 2.383.968 |
| Letzte Maskenprüfungen | 228.860.928 |
| Lösungen | **0** |

Damit benötigt jede Farbe in jeder der beiden zyklischen Schichten mindestens 22 Punkte. Dies ist eine untere Schranke; für den Auftrag ist kein Nachweis der Erreichbarkeit von 22 nötig.

### 3.4 Gesamtbudget und Antwort

**Status: Beweis aus exakt rechnergestütztem Einfarbenlemma.** In den beiden übrigen Schichten müssen wegen der vorgeschriebenen Projektion alle 160 Punkte mindestens einmal auftreten. Also

N ≥ 2·4·22 + 160 = **336**.

| N₀ | Status | Begründung |
|---|---|---|
| 288 | UNSAT | N≥336 |
| 289–328 (alle) | UNSAT | N≥336 |
| 329–335 | durch dieselbe Schranke ausgeschlossen | keine zusätzliche Suche |
| ≥336 | nicht geprüft | außerhalb des Auftrags |

Der ausgeschlossene Bereich gilt für jede Koordinaten- oder Symbolpermutation des balancierten Lifts, für jede Wahl der ausgelassenen Koordinate und für Mehrfachfarben. Der Beweis benutzt nur notwendige Paarüberdeckungen und das Faserbudget, daher kann die volle Kopplung der Farben das Ergebnis nicht aufheben.

### 3.5 Rechenprotokoll, Einschränkungen und Abbruch

Der erste diagnostische SciPy/HiGHS-Lauf des Einfarbenproblems meldete Minima 22,22,20,21 in den Schichten w=2,3,1,0. Dies ist ein numerisches MILP-Ergebnis; es wird nicht als exakter Nachweis der stärkeren Gesamtuntergrenze 340 benutzt. Nach dem SAT-Gate lieferte der direkte Z3-Lauf für das kleine Einfarbenproblem ≤21 in Schicht 2 nach 15 Sekunden `unknown`. Dieser Lauf ist **nicht entschieden**, insbesondere kein UNSAT-Befund. Die oben beschriebene vollständige integerbasierte Enumeration ersetzt den fehlenden Solverentscheid durch einen unabhängigen, exakten Entscheid desselben notwendigen Problems. Der C++-Lauf benötigte rund 0,136 Sekunden. Alle einzelnen Rechenzeiten liegen deutlich unter 15 Minuten. Keine weiteren Farbtests oder q; der Auftrag wird nach Ausschluss des gesamten Fensters beendet. Keine Aussage über den exakten minimalen N oberhalb des Fensters. Kein unabhängiges formales Zertifikat für den Enumerationscode erstellt.

## 4. Fazit für die globale Realisierbarkeit

Der isolierte Projektionslift liefert tatsächlich hohe Hall-Defekte, aber gerade sein zyklischer q=4-Kern erzeugt ein nachweisbares Einfarbenhindernis. Ein hoher isolierter Hall-Defekt allein reicht nicht für eine billige globale Realisierung. Dies schließt eine konkrete Bauidee im verlangten endlichen Fenster aus; weder die globale Hall-Schranke noch Lemma Z noch irgendein asymptotischer Satz werden damit bewiesen. Insbesondere ist der q=4-Befund abhängig von der konkreten Lift-Formel über Z/4Z; keine Aussage über andere Gruppen, Lifts oder alle q=4-Projektionen.

## 5. Reproduktion und Anhänge

Der Messkern lief direkt mit dem GitHub-Connector; die Messrohausgabe ist unverändert aus diesem Lauf übernommen. `measure.js` enthält die tatsächlich verwendete Connector-Hülle; für lokales Ausführen kann nur diese Hülle durch Lesen der beiden oben genannten Originaldateien ersetzt werden (`text=console.log`). Die C++- und Python-Dateien liefen lokal. `ca340.words` enthält die aus dem Connector übernommene Wortliste für das Gate (Whitespace normalisiert). Die ZIP-Beilage enthält außerdem die tatsächlich erzeugten SMT2-Dateien und alle getrennten Rohprotokolle; kein direkter Solverentscheid der vollen Liftmodelle behauptet.

```sh
python lift3.py
OPENBLAS_NUM_THREADS=1 python slice_test.py
python exact.py
# exact.py endet bei dem gemessenen unknown nach dem positiven Gate;
# der entscheidende exakte Test folgt unabhängig:
g++ -O3 -std=c++17 cover21.cpp -o cover21
./cover21
```

### measure.js

```javascript
function measure(words,q,n,name){
 const S=words.map(w=>Array.from(w,Number)), Q=q**n,p=Array.from({length:n},(_,i)=>q**i),ids=new Set(S.map(r=>r.reduce((s,a,i)=>s+a*p[i],0)));
 const digit=(x,i)=>Math.floor(x/p[i])%q,base=(x,i)=>x-digit(x,i)*p[i];
 const face=(X,weights,i,j)=>{const a=Array(q).fill(0);for(let u=0;u<q;u++)for(let v=0;v<q;v++)if(weights.has(X+u*p[i]+v*p[j]))a[u]|=1<<v;return a};
 function match(a){let masks=new Set([0]);for(const r of a){let next=new Set(masks);for(const m of masks)for(let v=0;v<q;v++)if((r>>v&1)&&!(m>>v&1))next.add(m|1<<v);masks=next}return Math.max(...Array.from(masks,m=>m.toString(2).replace(/0/g,"").length))}
 const proj=p.map((_,i)=>new Set([...ids].map(x=>base(x,i))));
 const t=new Uint8Array(Q);for(let x=0;x<Q;x++)if(!ids.has(x))t[x]=proj.reduce((s,A,i)=>s+Number(A.has(base(x,i))),0);
 let E=0,V420=0,holes=0;const H=Array(n).fill(0),Hhist=Array.from({length:n},()=>({})),heavy=Array.from({length:n},()=>({}));
 for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)for(let x=0;x<Q;x++)if(!digit(x,i)&&!digit(x,j)){
  const a=face(x,ids,i,j),m=a.reduce((s,r)=>s+r.toString(2).replace(/0/g,"").length,0);E+=m-1;holes+=+(m===0);const b=a.reduce((s,r)=>s|r,0);
  for(let u=0;u<q;u++)if(a[u])for(let v=0;v<q;v++)if((b>>v&1)&&!(a[u]>>v&1))V420+=840/t[x+u*p[i]+v*p[j]];
  for(let k=0;k<n;k++)if(k!==i&&k!==j&&!digit(x,k)){const a2=face(x,proj[k],i,j),h=q-match(a2);H[k]+=h;Hhist[k][h]=(Hhist[k][h]||0)+1;}
 }
 for(let k=0;k<n;k++)for(const x of proj[k]){let d=0;for(let i=0;i<n;i++)if(i!==k){let m=0;for(let u=0;u<q;u++)m+=+proj[k].has(base(x,i)+u*p[i]);d+=+(m>1)}heavy[k][d]=(heavy[k][d]||0)+1}
 const total=H.reduce((a,b)=>a+b,0);text(JSON.stringify({name,q,n,N:ids.size,holes,E,V420,V:V420/420,H:total,HbyProjection:H,Hhist,projectionSizes:proj.map(a=>a.size),heavyDegree:heavy,Hratio:total/(q*E),Vratio:V420/(420*q*E),H1:V420<=420*(total+5*E)}));
}
const w1="00000 00122 00211 01021 01102 01212 01220 02012 02110 02121 02201 10012 10120 10202 10221 11022 11111 11200 12001 12020 12102 12210 20021 20101 20112 20210 21002 21010 21120 21201 22011 22100 22222";
const w2="00022 00110 00201 01011 01120 01200 01212 02000 02102 02111 02221 10011 10100 10121 10202 11002 11020 11112 11221 12001 12122 12210 20000 20112 20211 20220 21010 21101 21222 22012 22021 22120 22202";
measure("110 220 001 302 033".split(" "),4,3,"Dreibein");
measure(w1.split(" "),3,5,"F4A1");measure(w2.split(" "),3,5,"F4A2");
const ref="0030f9bd97c2692e8de8254beb92e18f6b20a644";
for(const [q,n,N] of [[4,6,340],[5,7,4250]]){const path=`table/arrays/CA_${N}_${q}_${n}_${q}.txt`;const r=await tools.mcp__GitHub__fetch_file({repository_full_name:"chrispbsmolen/ca-tools",ref,path});text("INPUT "+path+" "+r.result.sha);measure(r.result.content.trim().split(/\r?\n/).map(x=>x.trim().split(/\s+/).join("")),q,n,`CA${N}`);}
```

### measure_raw.txt

```text
{"name":"Dreibein","q":4,"n":3,"N":5,"holes":0,"E":3,"V420":2520,"V":6,"H":2,"HbyProjection":[1,1,0],"Hhist":[{"1":1},{"1":1},{"0":1}],"projectionSizes":[5,5,5],"heavyDegree":[{"0":1,"1":4},{"0":1,"1":4},{"0":2,"1":2,"2":1}],"Hratio":0.16666666666666666,"Vratio":0.5,"H1":true}
{"name":"F4A1","q":3,"n":5,"N":33,"holes":0,"E":60,"V420":50400,"V":120,"H":60,"HbyProjection":[12,12,12,12,12],"Hhist":[{"0":42,"1":12},{"0":42,"1":12},{"0":42,"1":12},{"0":42,"1":12},{"0":42,"1":12}],"projectionSizes":[33,33,33,33,33],"heavyDegree":[{"0":9,"2":24},{"0":9,"2":24},{"0":9,"2":24},{"0":9,"2":24},{"0":9,"2":24}],"Hratio":0.3333333333333333,"Vratio":0.6666666666666666,"H1":true}
{"name":"F4A2","q":3,"n":5,"N":33,"holes":0,"E":60,"V420":50400,"V":120,"H":60,"HbyProjection":[12,12,12,12,12],"Hhist":[{"0":42,"1":12},{"0":42,"1":12},{"0":42,"1":12},{"0":42,"1":12},{"0":42,"1":12}],"projectionSizes":[33,33,33,33,33],"heavyDegree":[{"0":9,"2":24},{"0":9,"2":24},{"0":9,"2":24},{"0":9,"2":24},{"0":9,"2":24}],"Hratio":0.3333333333333333,"Vratio":0.6666666666666666,"H1":true}
INPUT table/arrays/CA_340_4_6_4.txt c448e1ce8a39a97db55b48f127800be76d17aec2
{"name":"CA340","q":4,"n":6,"N":340,"holes":0,"E":1260,"V420":970200,"V":2310,"H":1189,"HbyProjection":[203,195,198,191,205,197],"Hhist":[{"0":437,"1":203},{"0":446,"1":193,"2":1},{"0":442,"1":198},{"0":449,"1":191},{"0":435,"1":205},{"0":443,"1":197}],"projectionSizes":[338,338,338,337,336,338],"heavyDegree":[{"0":27,"1":42,"2":102,"3":136,"4":23,"5":8},{"0":25,"1":47,"2":96,"3":132,"4":26,"5":12},{"0":26,"1":42,"2":105,"3":131,"4":23,"5":11},{"0":24,"1":45,"2":107,"3":123,"4":29,"5":9},{"0":27,"1":34,"2":115,"3":135,"4":18,"5":7},{"0":24,"1":46,"2":97,"3":137,"4":24,"5":10}],"Hratio":0.2359126984126984,"Vratio":0.4583333333333333,"H1":true}
INPUT table/arrays/CA_4250_5_7_5.txt 4f4858081773adae81940662b027aeaf4732611d
{"name":"CA4250","q":5,"n":7,"N":4250,"holes":0,"E":23625,"V420":18952500,"V":45125,"H":24375,"HbyProjection":[4125,3875,4750,4125,3000,1625,2875],"Hhist":[{"0":5750,"1":3125,"2":500},{"0":5500,"1":3875},{"0":5375,"1":3250,"2":750},{"0":5250,"1":4125},{"0":6500,"1":2750,"2":125},{"0":7750,"1":1625},{"0":6625,"1":2625,"2":125}],"projectionSizes":[4250,4250,4250,4250,4250,4250,4250],"heavyDegree":[{"1":2000,"2":375,"4":625,"5":1000,"6":250},{"0":125,"1":1875,"2":375,"4":875,"5":500,"6":500},{"0":250,"1":1625,"2":500,"4":500,"5":1375},{"0":125,"1":1750,"2":500,"4":1125,"5":250,"6":500},{"0":125,"1":1875,"2":375,"4":375,"5":1250,"6":250},{"1":875,"2":1000,"3":1250,"5":625,"6":500},{"0":625,"2":1125,"3":1125,"4":625,"5":625,"6":125}],"Hratio":0.20634920634920634,"Vratio":0.382010582010582,"H1":true}
```

### lift3.py

```python
from itertools import product,combinations,permutations
q=3;k=4
T={x for x in product(range(q),repeat=3) if sum(x)%q==0};T.remove((0,0,0));T.update([(1,0,0),(0,1,0),(0,0,1)])
A={x for x in product(range(q),repeat=k) if ((x[0]+x[1])%q,x[2],x[3]) in T}
H=0;hist={}
for i,j in combinations(range(k),2):
 J=[h for h in range(k) if h not in (i,j)]
 for b in product(range(q),repeat=2):
  edges={(x[i],x[j]) for x in A if tuple(x[h] for h in J)==b}
  nu=max(sum((r,p[r]) in edges for r in range(q)) for p in permutations(range(q)))
  h=q-nu;H+=h;hist[h]=hist.get(h,0)+1
print('q',q,'size',len(A),'H',H,'hist',dict(sorted(hist.items())))
```

### lift3_raw.txt

```text
q 3 size 33 H 15 hist {0: 39, 1: 15}
```

### slice_test.py

```python
import itertools as it
import numpy as np
from scipy.optimize import milp, Bounds, LinearConstraint
from scipy.sparse import lil_matrix
q=4
for c in [2,3,1,0]:
 T={(a,b,c0) for a,b,c0 in it.product(range(q),repeat=3) if (a+b+c0)%q==0};T.remove((0,0,0));T.update([(1,0,0),(0,1,0),(0,0,1)])
 A=[x for x in it.product(range(q),repeat=4) if ((x[0]+x[1])%q,(x[2]+x[3])%q,c) in T]
 F=[(I,b) for I in it.combinations(range(4),2) for b in it.product(range(q),repeat=2)]
 M=lil_matrix((len(F),len(A)))
 for i,(I,b) in enumerate(F):
  for j,x in enumerate(A):
   if tuple(x[k] for k in I)==b:M[i,j]=1
 r=milp(np.ones(len(A)),integrality=np.ones(len(A)),bounds=Bounds(0,1),constraints=LinearConstraint(M.tocsr(),1,np.inf),options={'time_limit':5})
 print(c,len(A),r.message,r.fun,getattr(r,'mip_dual_bound',None),flush=True)
```

### slice_raw.txt

```text
2 64 Optimization terminated successfully. (HiGHS Status 7: Optimal) 21.99999999999995 21.99999999999995
3 64 Optimization terminated successfully. (HiGHS Status 7: Optimal) 22.0 22.0
1 80 Optimization terminated successfully. (HiGHS Status 7: Optimal) 20.0 20.0
0 80 Optimization terminated successfully. (HiGHS Status 7: Optimal) 21.000000000000004 21.000000000000004
```

### exact.py

```python
import ctypes as C
from itertools import product, combinations
from pathlib import Path
from collections import defaultdict
import time
ROOT=Path(__file__).parent
z=C.CDLL('libz3.so.4')
def bind(n,r,a):
 f=getattr(z,n);f.restype=r;f.argtypes=a;return f
ptr=C.c_void_p
cfg=bind('Z3_mk_config',ptr,[])();ctx=bind('Z3_mk_context',ptr,[ptr])(cfg)
bind('Z3_del_config',None,[ptr])(cfg)
run=bind('Z3_eval_smtlib2_string',C.c_char_p,[ptr,C.c_char_p])
version=bind('Z3_get_full_version',C.c_char_p,[])().decode()
print('Z3',version,flush=True)
q=4

def name(x):return 'x'+''.join(map(str,x))
def OR(xs):return '(or '+' '.join(xs)+')' if xs else 'false'
def atmost(xs,n):return f'((_ at-most {n}) '+ ' '.join(xs)+')'
def groups(A,t):
 for I in combinations(range(len(A[0])),t):
  d=defaultdict(list)
  for x in A:d[tuple(x[i] for i in I)].append(x)
  for b in product(range(q),repeat=t):yield d[b]

def solve(label,variables,clauses):
 script='(reset)\n(set-option :timeout 15000)\n(set-logic QF_FD)\n'+'\n'.join('(declare-const '+name(x)+' Bool)' for x in variables)+'\n'+'\n'.join('(assert '+s+')' for s in clauses)+'\n(check-sat)\n'
 (ROOT/(label+'.smt2')).write_text(script)
 start=time.monotonic();r=run(ctx,script.encode()).decode().strip()
 print(label,'variables',len(variables),'constraints',len(clauses),'result',r,'seconds',round(time.monotonic()-start,6),flush=True);return r

def full(A,N):
 X=[a+(c,) for a in A for c in range(q)]
 clauses=[OR([name(a+(c,)) for c in range(q)]) for a in A]
 clauses += [OR([name(x) for x in F]) for F in groups(X,4)]
 clauses += [atmost([name(x) for x in X],N)]
 return X,clauses
S={tuple(map(int,w)) for w in (ROOT/'ca340.words').read_text().split()}
assert len(S)==340
A=sorted({x[:-1] for x in S})
assert all(any(x in S for x in F) for F in groups(sorted(S),4))
X,clauses=full(A,340)
# SAT gate: supply the known full assignment, not a search heuristic.
assert solve('gate',X,clauses+[name(x) if x in S else '(not '+name(x)+')' for x in X])=='sat'
T={x for x in product(range(q),repeat=3) if sum(x)%q==0};T.remove((0,0,0));T.update([(1,0,0),(0,1,0),(0,0,1)])
A=sorted(x for x in product(range(q),repeat=5) if ((x[0]+x[1])%q,(x[2]+x[3])%q,x[4]) in T)
print('lift',len(A),'slice sizes',[sum(x[-1]==c for x in A) for c in range(q)],flush=True)
assert all(groups(A,4))
# Full exact models (saved for direct reproduction, not needed by slice proof).
for N in (288,328):
 X,Cs=full(A,N)
 (ROOT/f'full_{N}.smt2').write_text('(set-logic QF_FD)\n'+'\n'.join('(declare-const '+name(x)+' Bool)' for x in X)+'\n'+'\n'.join('(assert '+s+')' for s in Cs)+'\n(check-sat)\n')
# One colour, c=2 or 3: must meet every 2-face of 4-space.
# Translation in first coordinate maps the two slices exactly.
for c in (2,3):
 P=[x[:-1] for x in A if x[-1]==c]
 assert len(P)==64
 Cs=[OR([name(x) for x in F]) for F in groups(P,2)]
 r=solve(f'slice{c}_le21',P,Cs+[atmost([name(x) for x in P],21)])
 if r!='unsat':print('INCONCLUSIVE',flush=True);break
else:
 lower=2*4*22+sum(x[-1] in (0,1) for x in A)
 print('PROVED lower bound',lower,'N0=288 UNSAT','N0<=328 UNSAT',flush=True)
```

### exact_raw.txt

```text
Z3 4.13.3.0
gate variables 1352 constraints 5531 result sat seconds 0.404334
lift 288 slice sizes [80, 80, 64, 64]
slice2_le21 variables 64 constraints 97 result unknown seconds 15.03139
INCONCLUSIVE
```

### cover21.cpp

```cpp
#include <array>
#include <vector>
#include <cstdint>
#include <iostream>
#include <chrono>
using namespace std;
using U=uint64_t;
int main(){
 auto start=chrono::steady_clock::now();
 // Model: x0+x1+x2+x3=2 (mod 4). Every pair projection full.
 // Each fixed-x0 slice is a subset of 16 points, parametrized by x1,x2.
 array<vector<U>,4> five,six;
 for(int a=0;a<4;a++){
  int count4=0;
  for(unsigned s=0;s<(1u<<16);s++){
   int m=__builtin_popcount(s); if(m<4||m>6)continue;
   unsigned d[3]={};U M=0;
   for(int b=0;b<4;b++)for(int c=0;c<4;c++)if(s>>(4*b+c)&1){
    int e=(2-a-b-c+12)%4;
    d[0]|=1u<<b;d[1]|=1u<<c;d[2]|=1u<<e;
    M|=1ull<<(4*b+c);M|=1ull<<(16+4*b+e);M|=1ull<<(32+4*c+e);
   }
   if(d[0]!=15||d[1]!=15||d[2]!=15)continue;
   if(m==4)count4++;
   if(m==5)five[a].push_back(M);
   if(m==6)six[a].push_back(M);
  }
  cout<<"slice "<<a<<" count4 "<<count4<<" count5 "<<five[a].size()<<" count6 "<<six[a].size()<<endl;
  if(count4!=0)return 2;
 }
 // Extend any <=21 cover to exactly 21 (adding points preserves coverage).
 // Four slices each >=5; unique six-point slice moved to x0=0 by translation
 // x0->x0-a, x1->x1+a. All remaining slices have size 5.
 const U ALL=(1ull<<48)-1;uint64_t triples=0,eligible=0,checks=0,solutions=0;
 for(U a:six[0])for(U b:five[1])for(U c:five[2]){
  triples++;U missing=ALL&~(a|b|c);
  if(__builtin_popcountll(missing&65535)>5||__builtin_popcountll((missing>>16)&65535)>5||__builtin_popcountll(missing>>32)>5)continue;
  eligible++;
  for(U d:five[3]){checks++;if((d&missing)==missing)solutions++;}
 }
 cout<<"triples "<<triples<<" eligible "<<eligible<<" final_checks "<<checks<<" solutions "<<solutions<<endl;
 cout<<"elapsed_seconds "<<chrono::duration<double>(chrono::steady_clock::now()-start).count()<<endl;
 cout<<(solutions==0?"UNSAT <=21":"SAT")<<endl;
 return solutions!=0;
}
```

### cover21_raw.txt

```text
slice 0 count4 0 count5 96 count6 960
slice 1 count4 0 count5 96 count6 960
slice 2 count4 0 count5 96 count6 960
slice 3 count4 0 count5 96 count6 960
triples 8847360 eligible 2383968 final_checks 228860928 solutions 0
elapsed_seconds 0.135711
UNSAT <=21
```

### ca340.words

```text
000000 000111 000222 000333 001001 001013 001112 001120 001223 001231 001302 001330 002020 002131 002202 002313 003023 003032 003103 003210 003321 010002 010023 010113 010130 010201 010220 010312 010331 011021 011132 011203 011310 012033 012100 012211 012322 013001 013010 013111 013120 013232 013303 013312 020031 020102 020213 020320 021030 021101 021212 021323 022003 022012 022110 022123 022221 022230 022301 022332 023022 023133 023200 023311 023330 030010 030121 030232 030303 031001 031022 031112 031130 031133 031200 031311 031332 032011 032023 032122 032233 032300 033031 033102 033213 033221 033320 100003 100031 100102 100213 100223 100320 101010 101121 101201 101232 101303 102022 102113 102130 102200 102311 102312 102333 103011 103122 103233 103300 110032 110103 110210 110321 111000 111111 111222 111333 112001 112013 112112 112120 112223 112231 112302 112330 113020 113131 113202 113313 120010 120110 120121 120201 120232 120303 120312 120330 121002 121023 121113 121130 121220 121312 121331 122021 122132 122203 122310 123033 123100 123211 123322 130022 130133 130200 130311 131031 131102 131213 131320 132030 132101 132212 132323 133003 133012 133110 133123 133221 133230 133301 133332 200003 200012 200110 200123 200221 200230 200301 200332 201022 201133 201200 201311 202031 202102 202213 202320 203030 203101 203212 203323 210011 210122 210233 210300 211001 211031 211102 211112 211120 211213 211322 212010 212023 212121 212232 212303 213022 213133 213200 213221 213311 213330 220020 220131 220202 220223 220313 221032 221103 221210 221321 221330 222000 222111 222222 222333 223001 223013 223112 223120 223231 223302 230033 230100 230211 230322 231010 231023 231121 231221 231232 231303 232002 232113 232130 232201 232220 232312 232331 233021 233132 233203 233310 300021 300132 300203 300310 301033 301100 301211 301322 302001 302010 302023 302121 302221 302232 302303 303002 303113 303130 303201 303220 303312 303331 310030 310101 310212 310323 311003 311012 311123 311221 311230 311301 311332 312022 312110 312133 312200 312311 313023 313031 313102 313213 313320 320003 320022 320133 320200 320311 321011 321110 321122 321201 321233 321300 322031 322102 322213 322312 322320 322330 323010 323121 323223 323232 323303 330001 330013 330112 330120 330223 330231 330302 330330 331020 331131 331202 331313 332032 332103 332210 332321 333000 333111 333222 333333
```
