Außerhalb der Stufen, ungeprüft, kein Status.

# Gewichtete Reparaturbilanz: die gegenüberliegende Ecke einer Marke

| Aussage | Belegart | Fehlender Schritt |
|---|---|---|
| In einer alten \(k\)-Faser kosten die zwei gemischten Lochfamilien mit Reparaturzeilen aus dem **tatsächlichen** Array genau \(a+b-\nu\) Zeilen (Maximum-Matching \(\nu\)). Beliebige Zeilen kosten nur \(\max(a,b)\). | C | globale untere Schranke für das Matchingdefizit |
| Gleichung (G) mittelt einen gewichteten Preis über **einen gemeinsamen zufälligen Kern** bei festem Ankerpaar. Die Lochwahrscheinlichkeiten sind exakte Produkte. | C | genügend gewichtige, paarweise unverträgliche Löcher aus den Marken ableiten |
| Ein geradeneinfacher Viererschnitt mit echter leerer Ecke erzeugt zwei getrennte Löcher; für den einen festen Schnitt kostet die gemischte Reparatur mit tatsächlichen Zeilen **4 statt 3**. Additive Einbettung erzielt \(4B\) statt \(3B\); auch (G) liefert exakt \(4B\). | C und gerechnet | Pilot hat nur vier Spalten und keine Ursprungsmarken aus (V) |
| Lemma Z | offen | die verlorene Masse am Übergang von den tatsächlichen windschiefen Marken zu Hall-Defiziten kontrollieren |

Autor: OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Lesestand: [main 7b70d7fb480464bb7e1e372cfe7af2b3e24abf0e](https://github.com/Justus42/covering-arrays-theory/commit/7b70d7fb480464bb7e1e372cfe7af2b3e24abf0e). Nur gelesen, keine Änderung am Repo. Anknüpfungen: [Nr. 263][ecken], [Nr. 268–270][wind], [Nr. 272/273][repair] und die Idee der gewichteten Überlappungsbilanz aus [Cui–Liu–Woodruff][google]. C = vollständiger Beweisvorschlag im angegebenen Rahmen.

## 1. Preis nur mit tatsächlichen Zeilen

**C (ohne Geradeneinfachheit).** Sei \(S\) eine Überdeckung aller Koordinaten-2-Flächen auf \(q+2\) Spalten. Fixiere zwei Ankerspalten \(u,v\). Ein Kern \(K\subseteq S\) enthält genau eine Vertreterzeile je Belegung der übrigen \(q\) Spalten, also \(|S\setminus K|=d=|S|-q^q\). Fixiere eine alte Richtung \(k\); die \(k\)-Fasern \(w\) entstehen durch Festhalten aller anderen alten Koordinaten. In einer Faser bezeichnen \(A_w\) bzw. \(B_w\) die fehlenden \(u\)- bzw. \(v\)-Werte des Kerns. Dies sind echte global definierte Projektionslöcher: jeweils die 2-Fläche mit freiem Paar \(vk\) bzw. \(uk\), dem entsprechenden Ankerwert und Fixierung \(w\).

**C.** Zeichne zwischen \(a\in A_w\) und \(b\in B_w\) eine Kante, wenn **in \(S\)** eine Zeile mit \(w,u=a,v=b\) vorkommt. Jede solche Zeile liegt außerhalb von \(K\). Sei \(\nu_w\) die Größe eines Maximum-Matchings. Mit beliebigen Reparaturzeilen kostet die Faser \(\max(|A_w|,|B_w|)\): man paart die zwei Lochlisten so weit möglich. Beschränkt man die Reparatur auf tatsächliche Zeilen aus \(S\setminus K\), lautet der exakte Preis
\[
 |A_w|+|B_w|-\nu_w.
\]
Eine Zeile pro Matchingkante und eine pro unmatched Loch reichen, da \(S\) jedes Loch trifft. Umgekehrt liefert ein größtes unabhängiges Set des bipartiten Graphen mittels Kőnig genau \(|A_w|+|B_w|-\nu_w\) Lochpflichten mit Gewicht eins, und keine tatsächliche Zeile deckt zwei davon. Insbesondere
\[
 d\ge \sum_w (|A_w|+|B_w|-\nu_w).
 \tag{H}
\]
Fasern mit festem \(k\) sind disjunkt; verschiedene \(k\) darf man nicht addieren. Der Zusatzgewinn in einer Faser ist \(\min(|A_w|,|B_w|)-\nu_w\). Das ist ein Hall-Defizit, nicht lediglich die Zahl fehlender Kanten.

## 2. Gewichtung ohne Wahl eines günstigen Kerns

**C.** Wähle den Vertreter jedes alten Worts \(x\) unabhängig und gleichverteilt aus seiner \(uv\)-Faser \(P_x\subseteq S\). Für eine mögliche Lochpflicht \(H\), eine 2-Fläche, gilt exakt
\[
 p_H=\Pr(K\cap H=\varnothing)=\prod_x\left(1-\frac{|P_x\cap H|}{|P_x|}\right).
\]
Für das gemeinsame Ausbleiben mehrerer Pflichten verwende dieselbe Formel mit ihrer Vereinigung. Für ein einzelnes gemischtes Loch ist \(|P_x\cap H|\le1\), wenn \(S\) geradeneinfach ist. Die Formel selbst benötigt das nicht.

**C.** In jeder \(w\)-Faser dürfen wir schon **vor** der Kernwahl Mengen \(X_w\) möglicher \(u\)-Werte und \(Y_w\) möglicher \(v\)-Werte wählen, sofern keine Zeile von \(S\) in dieser Faser eine Kombination aus \(X_w\times Y_w\) trägt. Für jede Kernwahl können die daraus tatsächlich fehlenden Lochpflichten mit Gewicht eins gebucht werden: eine tatsächliche Reparaturzeile trifft davon höchstens eine. Erwartungswert und disjunkte Fasern liefern
\[
 d\ge
 \sum_w\left(\sum_{a\in X_w}p_{H_{u=a,w}}
                +\sum_{b\in Y_w}p_{H_{v=b,w}}\right).
 \tag{G}
\]
Lokal ist die optimale Wahl ein **gewichtetes unabhängiges Set in einem bipartiten Graphen**, jetzt auf allen potenziellen Werten statt auf einer konkreten Lochliste. (G) erlaubt eine Gewichtsabschätzung ohne künstlich günstige Kernwahl. Der Preis ist, dasselbe Ankerpaar und dasselbe \(k\) durchgehend zu verwenden.

## 3. Anschluss an eine windschiefe Marke

**C (unter (V)).** Gemeint ist die vollständige Liste [Leichte Ecken §1][astra]: \(q\to\infty\), vollständige 2-Flächendeckung auf \(q+2\) Spalten, geradeneinfach, \(d\le Cq^{q-2}\), \(R=\binom{q+2}2d>0\), \(h=o(q)\), \(H=\{F:m_F\ge q-h\}\), \(T=\max(1,R^{-1}\sum_{F\notin H}m_F(m_F-1))=o(q)\), \(N_1=o(qR)\), feste \(\varepsilon\), Auswahl \(V,\mathcal T\) und die Größen \(s,L,T_Q\) wie dort, mit höchstens einer Wahl je \((F,k,\mathrm{Außenschicht})\). Dazu \(h^2T=o(q^2)\), wenn der gleichstufige Anteil nach Nr. 268 entfernt wird, und die Gruppen/Pfeilmarken aus Nr. 263. Die folgende geometrische Abbildung benutzt nur den bereits gegebenen Pfeilwinkel und Geradeneinfachheit; sie beweist keine Häufigkeit.

**C.** Fixiere die Blattrichtungen der Marke als Anker \(u,v\). Im alten \(k\)-Strang \(w\) schreibe die Arme als
\[
 y=(k=s,u=a,v=b),\quad
 x=(k=t,u=a',v=b),\quad
 z=(k=t,u=a,v=b'),\qquad s\ne t,\ a'\ne a,\ b'\ne b .
\]
Die gegenüberliegende Ecke im Endniveau ist \(e'=(k=t,u=a',v=b')\). Sie ist ebenso wie die ursprüngliche Ecke \((t,a,b)\) nicht in \(S\) (auf einer Geraden zu einem Endpunkt). Für die zwei **gegenüberliegenden** Lochpflichten \(u=a'\) und \(v=b'\) zählt aber die **ganze alte \(k\)-Gerade** durch \(e'\). Ist sie leer, sind die zwei Pflichten im tatsächlichen Reparaturgraphen unverträglich, sobald beide zu Löchern des Kerns werden. Die reine Nichtbelegung von \(e'\) genügt nicht.

**C.** Wenn \(x\) der einzige Zeuge für \(u=a'\) im Strang und \(z\) der einzige für \(v=b'\) ist, genügt es, beide Endpunkte nicht als Vertreter des alten Worts auf Niveau \(t\) zu behalten. Bei Multiplikität \(m_t\) ist die gemeinsame Lochwahrscheinlichkeit dann \((m_t-2)/m_t\). Bei \(m_t=2\) ist sie **null**, obwohl die Marke einen ausgesonderten Endpunkt garantiert. Ohne die Einzigkeit gilt die Vereinigungsformel aus §2, nicht automatisch ein Loch. Dies zeigt, welche konkrete Faserstatistik zusätzlich zur Markenmasse fehlt.

## 4. Geradeneinfacher, additiver Pilot

**C / gerechnet (vier Spalten, ausdrücklich nicht (V)).** Reihenfolge der Spalten \(k,\ell,u,v\). Der frühere T₉-Kern wird durch eine *andere*, geradeneinfache Reparatur ergänzt:
\[
 K=\{0001,0112,0200,1012,1121,1202,2022,2101,2210\},\qquad
 S=K\cup\{0010,0120,1211,1220\}.
\]
Alle sechs Paarprojektionen von \(S\) sind vollständig, und keine zwei seiner Zeilen unterscheiden sich in nur einer Spalte. Bei \(\ell=2\) haben die Arme \(y=2210,\ x=1220,\ z=1211\) genau die Gestalt aus §3. Die ursprüngliche Ecke ist 1210, die gegenüberliegende 1221; die **ganze** Gerade \(\{0221,1221,2221\}\) fehlt in \(S\). Die alte Faser \((k,\ell)=(1,2)\) behält 1202. Die alten Pflichten \(u=2\) und \(v=1\) bei \(\ell=2\) haben jeweils genau einen Zeugen in \(S\), x bzw. z, also sind beide Löcher. Keine tatsächliche Zeile kann beide treffen.

**C / gerechnet.** Für feste Richtung \(k\) haben die Stränge \(\ell=0,1,2\) je \(1,1,2\) tatsächliche Reparaturkosten; beliebige Zeilen bräuchten \(1,1,1\). (G) braucht nicht einmal den vorgegebenen Kern: Wähle bei \(\ell=0\) die Wertemengen \(X=\{0\},Y=\{0\}\); bei \(\ell=1\) \(X=\{1\},Y=\{0\}\); bei \(\ell=2\) \(X=\{2\},Y=\{1,2\}\). Die zugehörigen Lochwahrscheinlichkeiten sind \(1/2+1/2,\ 1/2+1/2,\ 2/3+2/3+2/3\). Somit liefert (G) **exakt vier**. Im letzten Strang macht gerade der zufällige Wechsel des Vertreters das zusätzliche dritte potenzielle Loch nutzbar.

**C / gerechnet.** Für \(q=3^h\) zerlege \(\mathbb F_q=\mathbb F_3\oplus W\) additiv. Nutze das Grund-OA \((k,\ell,k+\ell,k+2\ell)\). Ersetze in \(B\) seiner Neun-Zeilen-Blöcke nach den \(W\)-Anteilen \(a,b\) von \(k,\ell\) die kleinen Anteile durch das obige \(K\) bzw. \(S\). Die vier \(W\)-Anteile sind \((a,b,a+b,a+2b)\); die unterschiedlichen Blöcke haben in jeder Paarprojektion disjunkte Kosets. Darüber folgen vollständige Deckung und Geradeneinfachheit. Bei festem \(b\) kann eine tatsächliche Zeile nur \(u\)- und \(v\)-Pflichten des **gleichen** Blocks kombinieren: \((u_W,v_W)=(a+b,a+2b)\) fixiert dasselbe \(a\). Die ausgewählten gewichteten Rechtecke verschiedener Blöcke bleiben also kreuzweise leer. Deshalb addiert (G) exakt zu **\(4B\)**, und (H) gibt denselben Preis für das feste \(K\); beliebige Zeilen reparieren die zwei gemischten Testfamilien mit **\(3B\)**. In vier Spalten lässt sich der Gewinn somit nicht durch mehr Fenster künstlich erzeugen. Das Skript bestätigt \(B=1\) bei \(q=3\) und \(B=1,3,9\) bei \(q=9\).

## 5. Was sich dadurch für Lemma Z ändert

**Skizze (offen).** Das ist ein positiver Test des gewichteten Verfahrens und eine konkrete markenbezogene Brücke **bei zusätzlicher leerer Gegengerade und privaten Endwerten**. Die Nr. 263/269 erzwingen diese zusätzlichen Bedingungen unter (V) aber nicht. Insbesondere können viele Marken dieselben Pflichten treffen, die Gegengerade kann belegt sein, die Enden können einen Zweierfaser-Endpunkt bilden, und viele isolierte Fehlkanten können von einem großen Matching umgangen werden. Die lokalen Modelle Nr. 270 bleiben damit unverletzt. Für einen Fensterausschluss müsste man mit **einem** Ankerpaar und **einem** \(k\) aus tatsächlichen Marken genügend verschiedene Wertpflichten mit kräftigen Lochwahrscheinlichkeiten und einem echten Hall-Defizit gewinnen. Quantitativ genügt in (G) eine Summe \(>Cq^{q-2}\). Die Gleichung gibt nun einen überprüfbaren Zielwert, liefert aber nicht dessen Wachstumsabschätzung.

**C (separater allgemeiner Prüftrick).** Für ein beliebiges gewichtetes, dedupliziertes Lochsystem reichen zur Kontrolle der Maximalbelastung durch *beliebige* Zeilen Vertreter von kompatiblen Mengen aus höchstens drei Löchern. Die Schnittmenge der ausgelassenen Zweierpaare aller von einer Zeile getroffenen Löcher wird bereits durch höchstens drei dieser Paare bestimmt: bei zwei ausgelassenen Indizes eines, bei einem zwei, bei null entweder zwei disjunkte oder zwei schneidende plus ein drittes. Jede Vervollständigung dieser höchstens drei Pflichten erfüllt sämtliche von der ursprünglichen Zeile erfüllten Pflichten. Analog kann man für tatsächliche Zeilen je eine **in \(S\)** vorhandene Vervollständigung pro realisierbarer kleiner Menge nehmen; eine beliebige Vervollständigung wäre dafür falsch. Dieser Drei-Zeugen-Test kommt aus einer unabhängigen Gegenprüfung des Ansatzes. Für die zwei gemischten Familien von (G) ist das Matching bereits der billigere exakte Test.

[ecken]: https://github.com/Justus42/covering-arrays-theory/blob/7b70d7fb480464bb7e1e372cfe7af2b3e24abf0e/docs/fernziel/R3_TQ_LEERE_ECKEN_DOT.md
[wind]: https://github.com/Justus42/covering-arrays-theory/blob/7b70d7fb480464bb7e1e372cfe7af2b3e24abf0e/docs/fernziel/R3_TQ_WINDSCHIEF_LETZTE_SPALTEN_DOT.md
[repair]: https://github.com/Justus42/covering-arrays-theory/blob/7b70d7fb480464bb7e1e372cfe7af2b3e24abf0e/docs/fernziel/R3_TQ_REPARATUR_GRAPH_DOT.md
[astra]: https://github.com/Justus42/covering-arrays-theory/blob/7b70d7fb480464bb7e1e372cfe7af2b3e24abf0e/docs/fernziel/R3_TQ_LEICHTE_ECKEN_ASTRA.md
[google]: https://arxiv.org/abs/2611.06717

## Anhang: Pilotprüfung (Node.js)

```js

const T0="0001 0112 0200 1012 1121 1202 2022 2101 2210".split(" ").map(x=>[...x].map(Number));
const E0="0010 0120 1211 1220".split(" ").map(x=>[...x].map(Number));
const mod=x=>x%3;
function lift(h,b0){
 let q=3**h,P=q/3,T=[],S=[],X=Array.from({length:q},()=>new Set()),Y=Array.from({length:q},()=>new Set());
 const add=(a,b)=>{let x=0;for(let i=1;i<P;i*=3)x+=i*mod(Math.floor(a/i)%3+Math.floor(b/i)%3);return x;};
 let it=0;
 for(let a=0;a<P;a++)for(let b=0;b<P;b++){
  let U=add(a,b),V=add(a,add(b,b)),w=[a,b,U,V].map(v=>3*v),active=it++<b0;
  let pro=x=>x.map((y,i)=>y+w[i]);
  let z=active?T0:Array.from({length:9},(_,i)=>[Math.floor(i/3),i%3,mod(Math.floor(i/3)+i%3),mod(Math.floor(i/3)+2*(i%3))]);
  T.push(...z.map(pro));S.push(...z.map(pro));if(active){S.push(...E0.map(pro));
    X[w[1]+0].add(w[2]+0);Y[w[1]+0].add(w[3]+0);
    X[w[1]+1].add(w[2]+1);Y[w[1]+1].add(w[3]+0);
    X[w[1]+2].add(w[2]+2);Y[w[1]+2].add(w[3]+1);Y[w[1]+2].add(w[3]+2);
  }
 }
 const assert=(z,msg)=>{if(!z)throw Error(msg);};
 assert(T.length===q*q&&S.length===q*q+4*b0,'sizes');
 for(let i=0;i<4;i++)for(let j=i+1;j<4;j++)assert(new Set(S.map(x=>x[i]*q+x[j])).size===q*q,'cover');
 for(let i=0;i<4;i++)assert(new Set(S.map(x=>x.filter((_,k)=>k!==i).join(','))).size===S.length,'gerade');
 for(let r of S)assert(!(X[r[1]].has(r[2])&&Y[r[1]].has(r[3])),'independent labels');
 const map=new Map();for(let x of S){let k=x[0]*q+x[1];if(!map.has(k))map.set(k,[]);map.get(k).push(x);}
 let score6=0,free=0,restricted=0;
 for(let j=0;j<q;j++){
  const t=T.filter(x=>x[1]===j);
  const a=Array.from({length:q},(_,i)=>i).filter(i=>!t.some(x=>x[2]===i)),b=Array.from({length:q},(_,i)=>i).filter(i=>!t.some(x=>x[3]===i));
  assert(!S.some(r=>r[1]===j&&a.includes(r[2])&&b.includes(r[3])),'actual matching zero');
  free+=Math.max(a.length,b.length);restricted+=a.length+b.length;
  for(let col of [2,3])for(let value of (col===2?X:Y)[j]){
    let n=1,d=1;for(let i=0;i<q;i++){let L=map.get(i*q+j);n*=L.filter(x=>x[col]!==value).length;d*=L.length;}
    // For these tests q<=9 and all small blocks, integers remain exact.
    assert(Number.isSafeInteger(n)&&Number.isSafeInteger(d)&&6*n%d===0,'rational');
    score6+=6*n/d;
  }
 }
 assert(free===3*b0&&restricted===4*b0&&score6===24*b0,'prices');
 return {q,blocks:b0,free,restricted,random_core_lower_bound:score6/6};
}
console.log([lift(1,1),lift(2,1),lift(2,3),lift(2,9)]);

```

