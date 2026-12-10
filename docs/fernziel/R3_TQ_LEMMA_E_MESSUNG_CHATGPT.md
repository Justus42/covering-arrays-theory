# LEMMA-E-MESSUNG – reale Arrays außerhalb der robusten Klasse

**Ergebnis (Messung).** Beide Arrays sind gültige CAs ohne doppelte Zeilen, aber nicht robust. q=5 ist geradeneinfach und sämtliche schweren Flächen sind Teilpermutationen: Nur die Zellregel scheitert. q=4 verletzt zusätzlich die Geradeneinfachheit und Teilpermutationsbedingung. Bei beiden liegen zahlreiche schwere Flächen unter (R). Die formalen Lemma-E-Summen sind außerhalb der Klasse keine gültigen Spielraumzählungen; besonders bei q=5 ist der formale A-Wert negativ.

## 0. Lesestand

- `Justus42/covering-arrays-theory`, Branch `claude/fable-teilperm-global`, [e761ec2bcd3cc510c4f9d84353a3609b59b52c33](https://github.com/Justus42/covering-arrays-theory/commit/e761ec2bcd3cc510c4f9d84353a3609b59b52c33). Auftrag `docs/fernziel/AUFTRAG_CHATGPT_LEMMA_E_MESSUNG.md` (Blob `ed3006a6f2ec7cc276a59b4bedf6cef04dd719a3`), `claude/R3_TQ_N0_MECHANISMUS_FABLE.md` (Blob `b8d5888fb45f62bd8bed0fc2cc024287174fb42d`, Lemma E und Satz L), `R3_TQ_GEGENLESE_N0_MECHANISMUS_CHATGPT.md` (Definitionen, §4 und Code), `claude/R3_TQ_TEILPERM_ROBUST_FABLE.md` (Blob `9bfbcb09029327175a31ec43e1fc150b72499aee`, §0 und (R)); die drei letzten Pfade relativ zu `docs/fernziel/`.
- `chrispbsmolen/ca-tools`, [0030f9bd97c2692e8de8254beb92e18f6b20a644](https://github.com/chrispbsmolen/ca-tools/commit/0030f9bd97c2692e8de8254beb92e18f6b20a644). Vollständiger Git-Dateibaum (nicht abgeschnitten) und `table/ca_table.csv` (Blob `5f16705be8f5360e572694278bb31e2e79722457`, Spalten t,v,k,N). Zeilen für (4,4,6): CITED 340, VERIFIED 340; für (5,5,7): CITED 4375, VERIFIED 4250. Je Parameter genau eine passende Arraydatei im Baum.
- [CA_340_4_6_4.txt](https://github.com/chrispbsmolen/ca-tools/blob/0030f9bd97c2692e8de8254beb92e18f6b20a644/table/arrays/CA_340_4_6_4.txt), Blob `c448e1ce8a39a97db55b48f127800be76d17aec2` (CKRS 2010); [CA_4250_5_7_5.txt](https://github.com/chrispbsmolen/ca-tools/blob/0030f9bd97c2692e8de8254beb92e18f6b20a644/table/arrays/CA_4250_5_7_5.txt), Blob `4f4858081773adae81940662b027aeaf4732611d` (Coset-Lift, PR 91).

Nur lesend. Der lokale Container hatte keinen Netzwerkzugriff; beide Dateien wurden vollständig über den GitHub-Connector geladen und im JavaScript-Rechenwerkzeug in einem Lauf ausgewertet. Das ist keine Suche nach neuen Arrays. 328 ist an diesem Commit nicht der Tabellenwert. Die nachfolgenden Tabellen geben ausschließlich endliche Messungen wieder, keinen neuen Satz.

## 1. Tabellenwert, Gültigkeit (Messung)

| Größe | q=4 | q=5 |
|---|---:|---:|
| N | 340 | 4250 |
| d=N−q^q | 84 | 1125 |
| verschiedene Zeilen | 340 | 4250 |
| doppelte Zeilen | 0 | 0 |
| fehlende Projektionstupel (alle Richtungen) | 0 | 0 |
| gültiges CA | ja | ja |

Alle Zeilen auf Länge und Alphabet geprüft. Jede der binom(q+2,2) Projektionen auf q feste Koordinaten direkt aus den Zeilen gebildet. Keine Lücke.

## 2. Hypothesen (Messung)

### 2.1 Geraden und Flächen

| Größe | q=4 | q=5 |
|---|---:|---:|
| leere Geraden | 4119 | 79625 |
| einfach belegte Geraden | 2010 | 29750 |
| mehrfach belegte Geraden (alle mit 2 Punkten) | 15 | 0 |
| Singletonflächen | 2681 | 47750 |
| m=2, Teilpermutation | 1035 | 12375 |
| m=2, keine Teilpermutation | 24 | 0 |
| m=3, Teilpermutation | 48 | 5250 |
| m=3, keine Teilpermutation | 51 | 0 |
| m=4, Teilpermutation | 1 | 250 |
| schwere Flächen insgesamt | 1159 | 17875 |
| davon keine Teilpermutation | 75 | 0 |
| schwere TP-Flächen insgesamt | 1084 | 17875 |
| alle Flächen | 3840 | 65625 |

Die Größenverteilung ohne TP-Unterscheidung ist q=4: (1:2681,2:1059,3:99,4:1), q=5: (1:47750,2:12375,3:5250,4:250). Teilpermutation genau dann, wenn die beiden freien Koordinaten jeweils m verschiedene Werte besitzen.

| Schwere Flächen | q=4 | q=5 |
|---|---:|---:|
| strikte R-Größenschwelle 3(m−1)>q−1, alle | 100 | 5500 |
| davon Teilpermutation | 49 | 5500 |
| unter oder an der Schwelle, alle | 1059 | 12375 |
| davon Teilpermutation | 1035 | 12375 |

Für beide q liegt die Schwelle bei m≥3. Singletons sind nicht Gegenstand von (R). Die globale Hypothese (R) gilt in keinem Array. Ein erfüllter Größenvergleich für eine einzelne Fläche ist noch keine Erfüllung von Satz L.

### 2.2 Leere Punkte und Gitterzellen

Der Typ ist die Zahl belegter Richtungsgeraden, nicht die Zahl benachbarter S-Punkte. Eine leere Gitterzelle einer schweren TP-Fläche ist ein leeres Kreuzfeld aus einer belegten Zeile und einer belegten Spalte. Zählung einmal je (Fläche,Zelle), daneben dedupliziert über den gesamten Würfel.

| Größe | q=4 | q=5 |
|---|---:|---:|
| leere Punkte insgesamt | 3756 | 73875 |
| t=0 | 6 | 0 |
| t=1 | 1634 | 40625 |
| t=2 | 1941 | 23500 |
| t=3 | 156 | 7750 |
| t=4 | 19 | 1875 |
| t=5 | 0 | 125 |
| t≥3 zusammen | 175 | 9750 |
| TP-Zellinzidenzen t=2 | 1846 | 23500 |
| TP-Zellinzidenzen t=3 | 440 | 23250 |
| TP-Zellinzidenzen t=4 | 84 | 11250 |
| TP-Zellinzidenzen t=5 | 0 | 1250 |
| TP-Zellinzidenzen t≥3 | 524 | 35750 |
| TP-Zellinzidenzen insgesamt | 2370 | 59250 |
| verschiedene TP-Gitterzellen | 2019 | 33250 |
| davon Typ≥3 | 173 | 9750 |
| TP-Flächen mit mindestens einer schlechten Zelle | 368 | 13125 |

q=4: 22,1% der TP-Zellinzidenzen verletzen die Zellregel; bei q=5 60,3%. Die 175 hohen Typen sind bei q=4 nicht ganz identisch mit der Menge der 173 schlechten TP-Zellen, da Nicht-TP-Flächen vorkommen. q=5: alle 9750 Punkte vom Typ≥3 liegen in schlechten TP-Zellen. 250 TP-Flächen haben sogar m=4, oberhalb der in der robusten Klasse bewiesenen Schranke m≤3. Diese Messung ist kein Gegenbeispiel zur Schranke, weil die Zellregel fehlt.

## 3. Lemma-E-Größen (Messung, keine Anwendung des Satzes)

Notation wie in der Gegenlese, aber gemäß Auftrag zählen als schwer für die E-Messung nur Teilpermutationsflächen mit m≥2. D und λ sind die Anzahl bzw. die Summe m−1 dieser Flächen durch die Gerade; s=q−1−λ ist zunächst nur eine formale Zahl. n_j sind direkt gezählte leere Punkte auf der Gerade, nicht aus s rekonstruiert. Mehrfach belegte Geraden aus der E-Summe ausgeschlossen (bei q=4 ist D_TP dort ohnehin 0). „Aktiv“: D_TP≥1. „Lokal sauber“: keine inzidente Nicht-TP-Fläche, keine leeren Punkte vom Typ≥3 auf der Gerade, Belegung 0 oder 1. Diese konservative Filterung prüft die lokale C1-Identität, sie erzeugt keine neue robuste Klasse und keine abgeschlossene Injektion zwischen gefilterten Mengen.

### 3.1 D-Verteilung (nur TP)

| D | q=4 leer | q=4 einfach belegt | q=5 leer | q=5 einfach belegt |
|---:|---:|---:|---:|---:|
| 0 | 1502 | 179 | 32500 | 1250 |
| 1 | 1398 | 277 | 24125 | 10000 |
| 2 | 845 | 698 | 12625 | 4250 |
| 3 | 348 | 690 | 1000 | 2375 |
| 4 | 26 | 137 | 4500 | 4125 |
| 5 | 0 | 29 | 3875 | 5625 |
| 6 | 0 | 0 | 1000 | 2125 |

q=4: 15 mehrfach belegte Geraden haben D_TP=0, aber D_all=5; die unfiltrierte Verteilung steht ebenfalls in der Rohausgabe. q=5: beide D-Definitionen stimmen überein. Alle gemeinsamen Häufigkeiten (D,λ,s) der aktiven Geraden sind in `activeTriples_D_lambda_s` der unveränderten Ausgabe enthalten; inaktive Geraden haben (0,0,q−1). Negative s-Werte zeigen den Ausfall der nichtnegativen Spielrauminterpretation.

### 3.2 Lokale Identitäten und Gültigkeitsbereich

| Größe | q=4 leer | q=4 einfach | q=5 leer | q=5 einfach |
|---|---:|---:|---:|---:|
| aktive Geraden | 2617 | 1831 | 47125 | 28500 |
| n₀-Inzidenzen über alle Geraden dieser Art | 36 | 0 | 0 | 0 |
| n₁-Inzidenzen über alle Geraden dieser Art | 8170 | 1634 | 243750 | 40625 |
| n₀-Inzidenzen auf aktiven Geraden | 4 | 0 | 0 | 0 |
| n₁-Inzidenzen auf aktiven Geraden | 3836 | 1136 | 113750 | 35625 |
| aktive Geraden mit Nicht-TP-Fläche | 149 | 205 | 0 | 0 |
| aktive Geraden mit hohem Typ | 450 | 421 | 23750 | 11625 |
| aktive Geraden mit s<0 | 40 | 279 | 6250 | 11125 |
| lokal saubere aktive Geraden | 2111 | 1281 | 23375 | 16875 |
| lokal saubere Geraden insgesamt | 3486 | 1434 | 55875 | 18125 |
| C1-Formelfehler über alle Geraden der Art | 610 | 535 | 23750 | 11625 |
| C1-Formelfehler unter lokal sauberen | 0 | 0 | 0 | 0 |

Die Hindernisse können sich überschneiden. Der Prüfer testet auf einfach belegten Geraden n₀=0, n₂=λ und n₁=s, auf leeren Geraden n₂−n₀=1+λ und n₁+2n₀=s. Bei q=4 sind die 15 mehrfach belegten Geraden außerhalb des Definitionsbereichs von C1 für einfach belegte Geraden; nicht als bestandene Tests zählen. In der Rohausgabe bedeutet `multi.formulaFails=0` entsprechend „nicht getestet“.

### 3.3 Summen

A=Σ_{κ einfach belegt}D(κ)s(κ), B₀=2Σ_{ℓ leer, D≥1}n₀(ℓ), C=Σ_{ℓ leer,D≥1}s(ℓ). Die formalen Summen auf allen ausgewählten Geraden sowie separat die Beiträge lokal sauberer Geraden:

| Größe | q=4 | q=5 |
|---|---:|---:|
| formales A | 215 | −152250 |
| B₀ (direkte Zählung) | 8 | 0 |
| formales C | 3519 | 70750 |
| formales C−A−B₀ | 3296 | 223000 |
| A-Beiträge lokal sauber | 1462 | 43375 |
| B₀-Beiträge lokal sauber | 2 | 0 |
| C-Beiträge lokal sauber | 3023 | 58625 |
| direkt Σ D n₁ auf einfach belegten Geraden (Quelle) | 1842 | 45125 |
| direkt Σ n₁ auf aktiven leeren Geraden (Ziel) | 3836 | 113750 |

Die formale Ungleichung A+B₀≤C ist numerisch erfüllt, aber nicht als Lemma E zu interpretieren. Die negative Zahl A bei q=5 ist ein besonders klares Signal: A ist nicht mehr die Kardinalität der Quelle. B₀ ist weiterhin wohldefiniert. A und C sind formal wohldefiniert, als nichtnegative Typvorräte aber auf unsauberen Geraden nicht gerechtfertigt. Bei q=4 kommen zusätzlich die weggelassenen Nicht-TP-Flächen hinzu: deren Beiträge zur ursprünglichen λ sind nicht im gefilterten λ enthalten. Die unfiltrierten formalen Summen auf einfach belegten bzw. aktiven leeren Geraden wären A=−942, C=3435; das sind ebenfalls keine gültigen Spielraumzählungen. Bei q=5 ist es ausschließlich die Typbedingung, die den Austausch der direkten Typzählungen gegen die Spielräume verhindert. Die direkt gezählten Quelle/Ziel-Größen sind diagnostische Zahlen; die Injektion wurde nicht separat als Menge konstruiert (nicht im Messauftrag gefordert). Keine Ungleichung auf dem lokal sauberen Teil behauptet.

## 4. Abschluss

| Frage | q=4 | q=5 | Status |
|---|---|---|---|
| CA-Gültigkeit | ja | ja | Messung |
| Geradeneinfachheit | nein, 15 Ausnahmen | ja | Messung |
| Teilpermutation | nein, 75 Ausnahmen | ja | Messung |
| Zellregel | nein, 524 schlechte Inzidenzen | nein, 35750 schlechte Inzidenzen | Messung |
| alle schweren Flächen im R-Bereich | nein | nein | Messung |
| Lemma E als Satz anwendbar | nein | nein | Hypothesenabgleich |
| Lemma E außerhalb der robusten Klasse | keine Aussage | keine Aussage | offen |

Für Fable: q=5 ist der sauberere diagnostische Vergleich, weil Geradeneinfachheit und TP-Bedingung vollständig erfüllt sind, jedoch viele hohe Typen und negative Spielräume auftreten. q=4 enthält überwiegend m=2-Flächen unter (R), aber zusätzlich Nicht-TP-Ausnahmen. Die Messungen begründen weder die Existenz eines robusten globalen Arrays q≥4 noch eine allgemeine quantitative Entfernung von der Klasse. Abbruchregel eingehalten: ein Messlauf pro Array, keine Optimierung, kein Solver, keine neuen Sätze, keine Repository-Änderung. Keine Aussage über neuere ca-tools-Commits.

## Anhang A – Code

Der tatsächlich ausgeführte Messkern `measure` folgt unverändert. Im Rechenwerkzeug wurde `text` als Ausgabe benutzt. Der lokale Adapter am Ende ersetzt lediglich den Connector-Aufruf durch Dateien und `console.log`; zusätzlich prüft er den Git-Blob-Hash. Lokale Reproduktion: beide Originaldateien unter `table/arrays/` am fixierten ca-tools-Commit bereitstellen, dann `node lemma_e_messung.js > lemma_e_raw.txt`. Der Adapter wurde syntaktisch geprüft, nicht lokal mit den Daten erneut ausgeführt (kein Netz im Container). Der Messkern lief bereits erfolgreich auf den Connector-Daten. Die tatsächliche Connector-Hülle steht nach dem Code.

```javascript
function measure(raw,q,n){
 const rows=raw.trim().split(/\r?\n/).map(s=>s.trim().split(/\s+/).map(Number));
 if(rows.some(r=>r.length!==n||r.some(a=>!Number.isInteger(a)||a<0||a>=q)))throw Error("bad row");
 const Q=q**n,p=Array.from({length:n},(_,i)=>q**i), ids=rows.map(r=>r.reduce((s,a,i)=>s+a*p[i],0)), S=new Set(ids);
 const digit=(x,i)=>Math.floor(x/p[i])%q, base=(x,i)=>x-digit(x,i)*p[i];
 const key=(x,i)=>i*Q+base(x,i), L=new Map();
 for(let i=0;i<n;i++)for(let x=0;x<Q;x++)if(!digit(x,i))L.set(key(x,i),{occ:0,D:0,lam:0,allD:0,allLam:0,bad:0,c:Array(n+1).fill(0)});
 for(const x of S)for(let i=0;i<n;i++)L.get(key(x,i)).occ++;
 const type=new Int8Array(Q).fill(-1), hist={}, add=(o,k,v=1)=>o[k]=(o[k]||0)+v;
 for(let x=0;x<Q;x++)if(!S.has(x)){let t=0;for(let i=0;i<n;i++)t+=+(L.get(key(x,i)).occ>0);type[x]=t;add(hist,t);for(let i=0;i<n;i++)L.get(key(x,i)).c[t]++;}
 const faces={},tp={},non={},rigid={tp:0,non:0,belowTP:0,belowNon:0},cells={},badCells=new Set(),allCells=new Set();let badCellFaces=0,emptyFaces=0;
 for(let i=0;i<n;i++)for(let j=i+1;j<n;j++){
  const projection=new Set(ids.map(x=>base(base(x,i),j)));
  emptyFaces+=q**(n-2)-projection.size;
  for(let x=0;x<Q;x++)if(!digit(x,i)&&!digit(x,j)){
   const a=new Set(),b=new Set();let m=0,lines=[];
   for(let u=0;u<q;u++){lines.push(key(x+u*p[j],i),key(x+u*p[i],j));for(let v=0;v<q;v++)if(S.has(x+u*p[i]+v*p[j])){m++;a.add(u);b.add(v);}}
   add(faces,m);if(m<2)continue;
   const good=a.size===m&&b.size===m;add(good?tp:non,m);
   rigid[3*(m-1)>q-1?(good?"tp":"non"):(good?"belowTP":"belowNon")]++;
   for(const k of lines){let l=L.get(k);l.allD++;l.allLam+=m-1;if(good){l.D++;l.lam+=m-1;}else l.bad++;}
   if(good){let bad=false;for(const u of a)for(const v of b){const y=x+u*p[i]+v*p[j];if(S.has(y))continue;add(cells,type[y]);allCells.add(y);if(type[y]>=3){bad=true;badCells.add(y);}}badCellFaces+=+bad;}
  }
 }
 const occHist={},Dhist={empty:{},single:{},multi:{}},fullDhist={empty:{},single:{},multi:{}},triples={empty:{},single:{},multi:{}},stats={};
 for(const cat of ["empty","single","multi"])stats[cat]={lines:0,active:0,n0:0,n1:0,highInc:0,negativeS:0,badFaceLines:0,highLines:0,clean:0,formulaFails:0,cleanFails:0,activeN0:0,activeN1:0,activeBadFaceLines:0,activeHighLines:0,activeClean:0,activeNegativeS:0,A:0,B0:0,C:0,cleanA:0,cleanB0:0,cleanC:0,source:0,target:0,fullA:0,fullC:0};
 for(const l of L.values()){
  const cat=l.occ===0?"empty":l.occ===1?"single":"multi",z=stats[cat],s=q-1-l.lam,fullS=q-1-l.allLam,hi=l.c.slice(3).reduce((a,b)=>a+b,0),clean=l.bad===0&&hi===0&&l.occ<=1;
  add(occHist,l.occ);add(Dhist[cat],l.D);add(fullDhist[cat],l.allD);z.lines++;z.n0+=l.c[0];z.n1+=l.c[1];z.highInc+=hi;z.negativeS+=+(s<0);z.badFaceLines+=+(l.bad>0);z.highLines+=+(hi>0);z.clean+=+clean;
  const fail=cat==="single"?(l.c[0]!==0||l.c[2]!==l.lam||l.c[1]!==s):cat==="empty"?(l.c[2]-l.c[0]!==1+l.lam||l.c[1]+2*l.c[0]!==s):false;
  z.formulaFails+=+fail;z.cleanFails+=+(clean&&fail);
  if(l.D){add(triples[cat],`${l.D},${l.lam},${s}`);z.active++;z.activeN0+=l.c[0];z.activeN1+=l.c[1];z.activeBadFaceLines+=+(l.bad>0);z.activeHighLines+=+(hi>0);z.activeClean+=+clean;z.activeNegativeS+=+(s<0);
   if(cat==="single"){z.A+=l.D*s;z.source+=l.D*l.c[1];if(clean)z.cleanA+=l.D*s;}
   if(cat==="empty"){z.B0+=2*l.c[0];z.C+=s;z.target+=l.c[1];if(clean){z.cleanB0+=2*l.c[0];z.cleanC+=s;}}
  }
  if(l.allD){if(cat==="single")z.fullA+=l.allD*fullS;if(cat==="empty")z.fullC+=fullS;}
 }
 const say=(name,val)=>text(name+" "+JSON.stringify(val));
 say("array",{q,n,rows:rows.length,unique:S.size,duplicateRows:rows.length-S.size,missingProjectionTuples:emptyFaces,validCA:emptyFaces===0});
 say("lineOccupancy",occHist);say("faceSizes",faces);say("heavyTP",tp);say("heavyNonTP",non);say("R",rigid);say("emptyPointTypes",hist);say("TPCellTypeIncidences",cells);say("TPCells",{distinct:allCells.size,badDistinct:badCells.size,badCellFaces});
 say("D_TP",Dhist);say("D_all",fullDhist);say("activeTriples_D_lambda_s",triples);say("lineStats",stats);
 say("E_formal_TP",{A:stats.single.A,B0:stats.empty.B0,C:stats.empty.C,gap:stats.empty.C-stats.single.A-stats.empty.B0,source:stats.single.source,target:stats.empty.target});
}
// Lokaler Adapter statt GitHub-Connector; der Messkern oben ist unverändert.
const fs=require('node:fs');
const text=console.log;
for(const [q,n,N,sha] of [[4,6,340,'c448e1ce8a39a97db55b48f127800be76d17aec2'],[5,7,4250,'4f4858081773adae81940662b027aeaf4732611d']]){
 const path=`table/arrays/CA_${N}_${q}_${n}_${q}.txt`;
 const raw=fs.readFileSync(path,'utf8');
 const blob= require('node:crypto').createHash('sha1').update(`blob ${Buffer.byteLength(raw)}\0`).update(raw).digest('hex');
 if(blob!==sha)throw Error('wrong blob '+path);
 text('INPUT '+path+' '+sha);measure(raw,q,n);
}
```

Tatsächlich benutzte Hülle (anstelle des lokalen Adapters, im Connector-fähigen Rechenwerkzeug):

```javascript
const ref="0030f9bd97c2692e8de8254beb92e18f6b20a644";
for(const [q,n,N] of [[4,6,340],[5,7,4250]]){
const path=`table/arrays/CA_${N}_${q}_${n}_${q}.txt`;
const r=await tools.mcp__GitHub__fetch_file({repository_full_name:"chrispbsmolen/ca-tools",ref,path});
text("INPUT "+path+" "+r.result.sha);
measure(r.result.content,q,n);
}
```

## Anhang B – unveränderte Rohausgabe des tatsächlichen Messlaufs

```text
INPUT table/arrays/CA_340_4_6_4.txt c448e1ce8a39a97db55b48f127800be76d17aec2
array {"q":4,"n":6,"rows":340,"unique":340,"duplicateRows":0,"missingProjectionTuples":0,"validCA":true}
lineOccupancy {"0":4119,"1":2010,"2":15}
faceSizes {"1":2681,"2":1059,"3":99,"4":1}
heavyTP {"2":1035,"3":48,"4":1}
heavyNonTP {"2":24,"3":51}
R {"tp":49,"non":51,"belowTP":1035,"belowNon":24}
emptyPointTypes {"0":6,"1":1634,"2":1941,"3":156,"4":19}
TPCellTypeIncidences {"2":1846,"3":440,"4":84}
TPCells {"distinct":2019,"badDistinct":173,"badCellFaces":368}
D_TP {"empty":{"0":1502,"1":1398,"2":845,"3":348,"4":26},"single":{"0":179,"1":277,"2":698,"3":690,"4":137,"5":29},"multi":{"0":15}}
D_all {"empty":{"0":1388,"1":1435,"2":855,"3":403,"4":35,"5":3},"single":{"0":153,"1":256,"2":620,"3":789,"4":135,"5":57},"multi":{"5":15}}
activeTriples_D_lambda_s {"empty":{"1,1,2":1365,"2,2,1":800,"3,3,0":334,"2,3,0":45,"1,2,1":33,"4,4,-1":22,"3,4,-1":14,"4,5,-2":4},"single":{"1,2,1":22,"1,1,2":255,"2,2,1":627,"2,3,0":67,"3,4,-1":92,"3,3,0":581,"4,4,-1":91,"4,5,-2":39,"3,5,-2":15,"5,8,-5":4,"4,7,-4":1,"2,4,-1":4,"5,6,-3":9,"4,6,-3":6,"5,5,-2":14,"5,7,-4":2,"3,6,-3":2},"multi":{}}
lineStats {"empty":{"lines":4119,"active":2617,"n0":36,"n1":8170,"highInc":506,"negativeS":40,"badFaceLines":263,"highLines":486,"clean":3486,"formulaFails":610,"cleanFails":0,"activeN0":4,"activeN1":3836,"activeBadFaceLines":149,"activeHighLines":450,"activeClean":2111,"activeNegativeS":40,"A":0,"B0":8,"C":3519,"cleanA":0,"cleanB0":2,"cleanC":3023,"source":0,"target":3836,"fullA":0,"fullC":3435},"single":{"lines":2010,"active":1831,"n0":0,"n1":1634,"highInc":531,"negativeS":279,"badFaceLines":231,"highLines":423,"clean":1434,"formulaFails":535,"cleanFails":0,"activeN0":0,"activeN1":1136,"activeBadFaceLines":205,"activeHighLines":421,"activeClean":1281,"activeNegativeS":279,"A":215,"B0":0,"C":0,"cleanA":1462,"cleanB0":0,"cleanC":0,"source":1842,"target":0,"fullA":-942,"fullC":0},"multi":{"lines":15,"active":0,"n0":0,"n1":0,"highInc":13,"negativeS":0,"badFaceLines":15,"highLines":13,"clean":0,"formulaFails":0,"cleanFails":0,"activeN0":0,"activeN1":0,"activeBadFaceLines":0,"activeHighLines":0,"activeClean":0,"activeNegativeS":0,"A":0,"B0":0,"C":0,"cleanA":0,"cleanB0":0,"cleanC":0,"source":0,"target":0,"fullA":0,"fullC":0}}
E_formal_TP {"A":215,"B0":8,"C":3519,"gap":3296,"source":1842,"target":3836}
INPUT table/arrays/CA_4250_5_7_5.txt 4f4858081773adae81940662b027aeaf4732611d
array {"q":5,"n":7,"rows":4250,"unique":4250,"duplicateRows":0,"missingProjectionTuples":0,"validCA":true}
lineOccupancy {"0":79625,"1":29750}
faceSizes {"1":47750,"2":12375,"3":5250,"4":250}
heavyTP {"2":12375,"3":5250,"4":250}
heavyNonTP {}
R {"tp":5500,"non":0,"belowTP":12375,"belowNon":0}
emptyPointTypes {"1":40625,"2":23500,"3":7750,"4":1875,"5":125}
TPCellTypeIncidences {"2":23500,"3":23250,"4":11250,"5":1250}
TPCells {"distinct":33250,"badDistinct":9750,"badCellFaces":13125}
D_TP {"empty":{"0":32500,"1":24125,"2":12625,"3":1000,"4":4500,"5":3875,"6":1000},"single":{"0":1250,"1":10000,"2":4250,"3":2375,"4":4125,"5":5625,"6":2125},"multi":{}}
D_all {"empty":{"0":32500,"1":24125,"2":12625,"3":1000,"4":4500,"5":3875,"6":1000},"single":{"0":1250,"1":10000,"2":4250,"3":2375,"4":4125,"5":5625,"6":2125},"multi":{}}
activeTriples_D_lambda_s {"empty":{"1,1,3":21375,"4,4,0":3125,"6,6,-2":500,"4,8,-4":1375,"5,9,-5":2000,"2,2,2":10000,"2,4,0":375,"6,10,-6":250,"5,5,-1":1500,"5,6,-2":250,"1,2,2":2375,"2,3,1":2250,"6,7,-3":250,"5,10,-6":125,"1,3,1":375,"3,3,1":750,"3,4,0":250},"single":{"1,3,1":250,"1,1,3":7375,"5,5,-1":1750,"4,4,0":1500,"6,6,-2":250,"5,11,-7":125,"4,8,-4":2500,"5,9,-5":1875,"2,2,2":3125,"2,4,0":375,"6,8,-4":500,"1,2,2":2375,"6,7,-3":375,"6,11,-7":375,"6,10,-6":500,"5,6,-2":1000,"5,10,-6":500,"2,3,1":750,"6,13,-9":125,"5,7,-3":375,"3,4,0":625,"3,3,1":1000,"3,5,-1":500,"3,6,-2":250,"4,5,-1":125},"multi":{}}
lineStats {"empty":{"lines":79625,"active":47125,"n0":0,"n1":243750,"highInc":36875,"negativeS":6250,"badFaceLines":0,"highLines":23750,"clean":55875,"formulaFails":23750,"cleanFails":0,"activeN0":0,"activeN1":113750,"activeBadFaceLines":0,"activeHighLines":23750,"activeClean":23375,"activeNegativeS":6250,"A":0,"B0":0,"C":70750,"cleanA":0,"cleanB0":0,"cleanC":58625,"source":0,"target":113750,"fullA":0,"fullC":70750},"single":{"lines":29750,"active":28500,"n0":0,"n1":40625,"highInc":31375,"negativeS":11125,"badFaceLines":0,"highLines":11625,"clean":18125,"formulaFails":11625,"cleanFails":0,"activeN0":0,"activeN1":35625,"activeBadFaceLines":0,"activeHighLines":11625,"activeClean":16875,"activeNegativeS":11125,"A":-152250,"B0":0,"C":0,"cleanA":43375,"cleanB0":0,"cleanC":0,"source":45125,"target":0,"fullA":-152250,"fullC":0},"multi":{"lines":0,"active":0,"n0":0,"n1":0,"highInc":0,"negativeS":0,"badFaceLines":0,"highLines":0,"clean":0,"formulaFails":0,"cleanFails":0,"activeN0":0,"activeN1":0,"activeBadFaceLines":0,"activeHighLines":0,"activeClean":0,"activeNegativeS":0,"A":0,"B0":0,"C":0,"cleanA":0,"cleanB0":0,"cleanC":0,"source":0,"target":0,"fullA":0,"fullC":0}}
E_formal_TP {"A":-152250,"B0":0,"C":70750,"gap":223000,"source":45125,"target":113750}
```
