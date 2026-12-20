Außerhalb der Stufen, ungeprüft, kein Status.

# CA / Lemma Z: Gemeinsame Reparatur über beide Anker

**Übergabe für Claude · 20. Dezember 2026**  
OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Keine Repo-Änderung, kein Lean. Diese Note bündelt die drei heutigen Tests; sie ist noch nicht unabhängig gegengelesen.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| Gemeinsame Reparatur kostet 4; beide Richtungen zusammen ohne Zweitankerprojektion kosten je nach Kern 2 oder 3. | gerechnet; für einen Kern explizites Zertifikat | Ternäres 13-Zeilen-Array; alle 12 Vertreterkerne |
| Neue eindeutige Ankerzeugen entsprechen Paaren universeller Spalten eines nicht vollständigen Kollisionsgraphen. | hergeleitet | Beliebiges CA der Stärke q auf q+2 Spalten, auch mit Zeilenmultiplizitäten |
| Für einen Beitrag der Größenordnung d braucht es Ω(d) Zeilen mit je Ω(q²) Kollisionsflächen. | hergeleitet | Mittel über Anker und Vertreter; nur für die hier definierte Klasse eindeutiger Zeugen |
| Wenige Syndromfasern können diese Dichte im Prüfsummenmodell nicht erzeugen. | hergeleitet; Kleinfälle gerechnet | q alte Spalten, exakter linearer Grundcode plus Teilfasern |
| Dichte solcher Profile im tatsächlichen Fenster d=O(q^{q−2}). | offen | Keine neue Schranke für Lemma Z |

**Anschluss, übernommen:** [Hall-Bilanz und Wiederverwendung, insbesondere §§1, 3 und 5](https://github.com/Justus42/covering-arrays-theory/blob/main/docs/fernziel/R3_TQ_HALL_KOLLISIONEN_WIEDERVERWENDUNG_DOT.md) sowie [Konfliktpaare und Schichtstabilität](https://github.com/Justus42/covering-arrays-theory/blob/main/docs/fernziel/R3_TQ_KONFLIKTPAARE_PHANTOM_DOT.md). Anders als bei der Hall-Bilanz für eine alte Richtung prüfen wir, was beim gemeinsamen Zugriff auf mehrere Projektionsfamilien zusätzlich erzwungen wird.

## 1. Der 13-Zeilen-Pilot

In der Spaltenfolge (k,l,u,v) über {0,1,2}:

    K = 0001 0112 0221 1012 1121 1202 2022 2101 2210
    E = 0010 1100 1211 1220

S=K∪E deckt alle neun Tupel in jeder der sechs Paarprojektionen. Ein Vertreterkern hat genau eine Zeile pro altem (k,l)-Wert. Die zwölf Kerne entstehen aus den alten Fasergrößen 2, 2 und 3; die restlichen Fasern haben Größe 1. Reparatur heißt: fehlende Tupel des gewählten Kerns mit Zeilen aus S\K ergänzen; Zeilen werden über alle gemeinsam betrachteten Projektionen nur einmal bezahlt.

| (ku,kv) | (lu,lv) | alle gemischten | nur (uv) | alle gemeinsam | Kerne |
|---:|---:|---:|---:|---:|---:|
| 2 | 2 | 2 | 3 | 4 | 2 |
| 2 | 3 | 3 | 3 | 4 | 4 |
| 2 | 2 | 2 | 2 | 4 | 2 |
| 2 | 3 | 3 | 2 | 4 | 4 |

Für den oben angegebenen Kern: kv=00 erzwingt 0010, lv=10 erzwingt 1100. Das offene kv=10 verlangt zusätzlich 1211 oder 1220; jede dieser beiden reicht für die gemischten Projektionen. uv=11 erzwingt jedoch 1211, uv=20 erzwingt 1220. Diese vier Projektionslöcher haben je genau einen, paarweise verschiedenen Zeugen in S. Die vier Löcher mit Gewicht 1 sind ein gemeinsames Zertifikat: Jede Zeile trifft höchstens eines davon. Die passende Oberseite ist E selbst. Beim älteren Hall-Kontrollarray in §1 der verlinkten Notiz war mit dessen angegebenem Kern der gemeinsame gemischte Preis bereits 4; uv hinzunehmen erhöht ihn dort nicht.

## 2. Exaktes Zählkriterium im Diagonalfenster

Setze N=q+2, M=binom(N,2), B=q^q, d=|S|−B. Für jede Zeilenkopie y und jedes Spaltenpaar {i,j} sei m_ij(y) die Größe der Faser, in der y liegt, nachdem i,j weggelassen wurden. Der einfache Graph G_y auf den N Spalten enthält ij genau dann, wenn m_ij(y)>1. U_y ist die Menge der universellen Spalten von G_y (Grad N−1), u_y=|U_y|.

Für ein Ankerpaar ab wähle aus jeder Faser der Projektion ohne a,b einen Vertreter. Eine ausgelassene Zeile y ist genau dann als **individueller** Zeuge erst durch eine Projektion mit beiden Ankern erzwingbar, nicht bereits durch irgendeine gemischte Projektion allein, wenn:
1. a,b∈U_y;
2. G_y ist nicht vollständig.

Denn gemischte Projektionen lassen genau eine Ankerachse und eine alte Achse weg. Hat keine davon y als eindeutigen Zeugen, dann existieren alle zugehörigen Kreuzkanten. Die Kante ab existiert ohnehin, weil y ausgelassen wurde. Ein nicht vorhandenes Kantenpaar liegt damit unter den alten Achsen; dort ist das von y getroffene Tupel nur durch y belegbar. Umgekehrt gelten dieselben Schlüsse rückwärts. Eindeutigkeit bezieht sich auf den ganzen Istbestand S, nicht nur auf die herausgelösten Zeilen.

Bei uniformen Vertretern in den alten Fasern gilt daher für die mittlere Zahl X der neu individuell erzwungenen Zeilen exakt

    E[X] = (1/M) Σ_{y : G_y nicht vollständig}
                   Σ_{ab⊆U_y, |ab|=2} (1−1/m_ab(y)).

Nur der Erwartungswert je Zeile ist nötig; Unabhängigkeit der Faserentscheidungen spielt keine Rolle. Das ist **nicht** die Differenz der optimalen gemeinsamen LP- oder Ganzzahlkosten: Auch ohne Einzelzeugen können mehrere gemischte Verpflichtungen zusammen eine Zeile erzwingen.

Für jede Auslassungsrichtung gilt Σ_F(m_F−1)=d, weil alle B Fasern getroffen werden. Daher Σ_y|E(G_y)| ≤ 2Md und sogar Σ_y Σ_{ij∈G_y}(1−1/m_ij(y)) = Md. Mit u universellen Spalten hat der Graph mindestens u(2N−u−1)/2 Kanten. Für u≤s≤N folgt

    binom(u,2) ≤ [(s−1)/(2N−s−1)] |E(G_y)|     (s≥1).

Der Beitrag solcher Zeilen zu E[X] ist somit höchstens 2d(s−1)/(2N−s−1). Für s=o(q) ist er o(d). Ist E[X]≥εd für festes ε>0, wähle s≈αq mit hinreichend kleinem festen α>0. Dann muss ein fester Anteil des Erwartungswerts von Zeilen mit u>s kommen. Jede Zeile kann höchstens 1 beitragen; es braucht also Ω_ε(d) Zeilen mit u≥αq und je Ω_ε(q²) Kollisionsflächen.

**Kontrollmodell:** Auf insgesamt q Spalten über einem Primkörper nehme C={Σx_i=Σb_i x_i=0}, b_i paarweise verschieden. Wähle U mit |U|=⌊q/2⌋ und ergänze für jedes Paar i<j mit mindestens einem Ende in U die Zeile e_i−e_j. Alle Prüfsummen der ersten Art bleiben null; das Array ist geradeneinfach und behält seine (q−2)-Deckung. Der Kollisionsgraph der Nullzeile besteht exakt aus den Kanten, die U berühren. Dadurch kann eine einzelne dichte Zeile die formale Schwelle erreichen. Für q=5,7 wurden alle Projektionen und Zeilengraphen aufgezählt: bei d=7 bzw. 15 war Null jeweils die einzige Zeile mit mindestens zwei universellen Achsen und nicht vollständigem Graphen; ihr Beitrag zur Formel, hier mit M=binom(q,2), war 1/20 bzw. 1/14. Kein Modell auf q+2 Spalten und kein Hinweis auf eine positive Dichte.

## 3. Ausschluss im Modell mit wenigen Syndromfasern

**Annahmen:** K=F_q, q Datenspalten mit verschiedenen b_i∈K und C wie oben. Sei L(x)=Σf_i x_i mit f_i nicht affin in b_i. S=C∪E, wobei E aus beliebigen Teilmengen von höchstens r Fasern

    Σ x_i=0,    Σ b_i x_i=δ,    L(x)=v,    δ≠0

besteht. Jede ganze Faser hat q^{q−3} Zeilen, weil 1,b,f linear unabhängig sind. Die Werte δ dürfen wechseln; die Linearform L ist gemeinsam. Die Aussage braucht keine vollständigen Fasern und ist nicht auf Primkörper beschränkt.

Für y∈C muss ein Kollisionspartner auf ij die Gestalt y+t(e_i−e_j) haben. Ein solcher Partner kann nur aus E stammen, und seine Faser (δ,v) verlangt

    (f_i−f_j)/(b_i−b_j) = (v−L(y))/δ.

Für festes y bilden die rechten Seiten eine Palette P_y von höchstens r Steigungen. Eine universelle Spalte muss daher vom Punkt (b_i,f_i) aus sämtliche anderen Punkte unter Steigungen in P_y sehen. Umgekehrt ist diese Bedingung nur notwendig, weil Fasern teilweise gefüllt sein dürfen.

**Sekantenlemma:** Für r≥2 und q>(r−1)²+r können höchstens r−1 Punkte universell sein. Falls es weniger als zwei gibt, ist das klar. Andernfalls seien A,B zwei universelle Punkte. Abseits ihrer Geraden liegt jeder der q Punkte im Schnitt je einer der höchstens r−1 anderen Geraden durch A bzw. B. Diese Geraden können abseits von AB nicht zusammenfallen; es gibt also höchstens (r−1)² solche Punkte. Jeder davon sähe von sich aus die mehr als r Punkte auf AB unter verschiedenen Steigungen und kann nicht universell sein. Es gibt mindestens einen Punkt abseits AB, weil f nicht affin in b ist. Für diesen festen Außenpunkt sind die Steigungen zu den universellen Punkten auf AB paarweise verschieden und von der Steigung von AB verschieden. Zusammen passen sie nur für höchstens r−1 solche Punkte in die Palette. Für r=1 ist kein Punkt universell, da sonst alle Punkte kollinear wären.

Für y∈E ist G_y vollständig: C deckt jede (q−2)-Projektion bereits ab. Damit sind alle für §2 relevanten Zeilen im Grundcode und dort u_y≤r−1 unter der angegebenen Schwelle. Für festes r und q→∞ kann dieses Modell also keinen Anteil der Größenordnung d aus neuen Einzelzeugen liefern. Ein linearer Anteil universeller Spalten an einer einzigen relevanten Zeile verlangt in dieser Modellklasse für große q mindestens r=Ω(√q). Das ist eine notwendige Zahl von Fasern, keine Existenzbehauptung und keine Schranke für das volle diagonale Array.

## 4. Gegenlesung und nächster sinnvoller Test

1. **Nachrechnen:** Pilot und ältere Kontrolle; insbesondere „neuer Einzelzeuge“ nicht mit „Anstieg des gemeinsamen LP-Optimums“ verwechseln.
2. **Gegenlesen:** Genaues Äquivalenzkriterium, Erwartungswert und Kantenzahl in §2; wechselnde δ und der Nichtkollinearitätsschritt in §3.
3. **Offen, ein Ziel:** Im tatsächlichen q+2-Spalten-Fenster unter den vorhandenen Überdeckungsannahmen die Zahl der Zeilen mit ≥αq universellen Koordinaten und nicht vollständigem Kollisionsgraphen bestimmen oder begrenzen, ganz ohne linearen Grundcode. Ein o(d)-Ergebnis würde **diesen Zeugenmechanismus ausschließen**, nicht Lemma Z beweisen. Ein positiver Dichtenachweis müsste zusätzlich zeigen, dass die Zeugen in der gemeinsamen Hall-Bilanz wirklich unabhängig neuen Preis erzwingen.

Abbruch: Keine weitere lineare Modellvariante als Ersatz für den Schritt auf q+2 Spalten.

## Anhang: Prüfer (Node.js)

Als Datei herauskopieren und mit Node ausführen. Die Suche im Pilot enumeriert alle Vertreterkerne und alle jeweiligen Reparaturteilmengen. Der Sekantentest enumeriert alle Funktionen für q=5 und eine deterministische Stichprobe von 50.000 Funktionen für q=7, jeweils vor Aussortierung der affinen Funktionen. Die q=7-Rechnung bei r=3 ist ein zusätzlicher Test am Rand q=(r−1)²+r und wird vom obigen Lemma nicht beansprucht.

~~~js
const assert = require("node:assert/strict");
const P = [[0,2],[0,3],[1,2],[1,3],[2,3]];
const K0 = "0001 0112 0221 1012 1121 1202 2022 2101 2210".split(" ");
const E0 = "0010 1100 1211 1220".split(" ");
const S0 = K0.concat(E0);
const old = "0001 0112 0200 1012 1121 1202 2022 2101 2210".split(" ");
const S1 = old.concat("0010 0120 1211 1220".split(" "));
const pj = (r, I) => I.map(i => r[i]).join("");
function costs(S, K) {
  const E = S.filter(x => !K.includes(x));
  const G = P.flatMap((I,j) => {
    const have = new Set(K.map(x=>pj(x,I)));
    return [...new Set(S.map(x=>pj(x,I)))].filter(x=>!have.has(x))
      .map(x=>[j,E.reduce((a,y,i)=>a|(pj(y,I)===x ? 1<<i : 0),0)]);
  });
  const pr = z => z.toString(2).replaceAll("0","").length;
  return {G, v:[3,12,15,16,31].map(n=>Math.min(
    ...Array.from({length:1<<E.length},(_,i)=>i)
      .filter(z=>G.every(([j,t])=>!(n>>j&1)||(z&t))).map(pr)
  ))};
}
for (const S of [S0,S1]) for (const I of [[0,1],...P]) {
  assert.equal(new Set(S.map(x=>pj(x,I))).size,9);
}
let cores=[[]], hist={};
for(const k of K0) {
  const F=S0.filter(x=>x.slice(0,2)===k.slice(0,2));
  cores=cores.flatMap(a=>F.map(x=>a.concat(x)));
}
for(const K of cores) {
  const {G,v}=costs(S0,K);
  hist[v]=(hist[v]??0)+1;
  assert.equal(new Set(G.map(g=>g[1]).filter(x=>[1,2,4,8].includes(x))).size,4);
}
assert.deepEqual(hist,{"2,2,2,3,4":2,"2,3,3,3,4":4,"2,2,2,2,4":2,"2,3,3,2,4":4});
assert.deepEqual(costs(S1,old).v,[2,4,4,2,4]);
console.log("Pilot",hist);

for (const q of [5,7]) {
  const pairs=[]; for(let i=0;i<q;i++) for(let j=i+1;j<q;j++) pairs.push([i,j]);
  const U=Math.floor(q/2), k=q-2, B=q**k, M=pairs.length, rows=[];
  const mod=x=>(x%q+q)%q;
  for(let z=0;z<B;z++) {
    let a=[],t=z,s=0,w=0;
    for(let i=0;i<k;i++){let b=t%q;t=Math.floor(t/q);a.push(b);s+=b;w+=i*b;}
    a.push(mod(-w+(k+1)*s),mod(w-k*s)); rows.push(a);
  }
  for(const [i,j] of pairs) if(i<U||j<U){
    const a=Array(q).fill(0); a[i]=1; a[j]=q-1; rows.push(a);
  }
  const key=(a,i,j)=>a.reduce((z,x,l)=>l===i||l===j?z:z*q+x,0);
  const F=pairs.map(([i,j])=>{
    const f=new Uint16Array(B); for(const a of rows) f[key(a,i,j)]++;
    assert(f.every(x=>x>0)); return f;
  });
  let n=0,value=0;
  for(const a of rows){
    const m=pairs.map(([i,j],s)=>F[s][key(a,i,j)]), d=Array(q).fill(0);
    pairs.forEach(([i,j],s)=>{if(m[s]>1){d[i]++;d[j]++;}});
    if(d.filter(x=>x===q-1).length<2||d.every(x=>x===q-1))continue;
    n++;
    pairs.forEach(([i,j],s)=>{if(d[i]===q-1&&d[j]===q-1)value+=(1-1/m[s])/M;});
  }
  assert.equal(n,1); assert(Math.abs(value-(q===5?1/20:1/14))<1e-12);
  console.log("Kontrollmodell", {q,d:rows.length-B,n,value});
}

for(const [q,r,sample,want] of [[5,2,3125,31000],[5,3,3125,31000],
                               [7,2,50000,1049916],[7,3,50000,1749860]]){
  const inv=[0,...Array.from({length:q-1},(_,i)=>i+1).map(i=>
    Array.from({length:q-1},(_,j)=>j+1).find(j=>i*j%q===1))];
  const palettes=Array.from({length:1<<q},(_,i)=>i)
    .filter(x=>x.toString(2).replaceAll("0","").length===r);
  let count=0,max=-1;
  for(let step=0;step<sample;step++){
    let z=step*17713%(q**q),f=[];
    for(let i=0;i<q;i++){f.push(z%q);z=Math.floor(z/q);}
    if(f.every((x,i)=>x===(f[0]+i*(f[1]-f[0])+q*q)%q))continue;
    const D=f.map((x,i)=>f.reduce((b,y,j)=>
      j===i?b:b|1<<(((x-y+q)*inv[(i-j+q)%q])%q),0));
    for(const P of palettes){
      max=Math.max(max,D.reduce((v,s)=>v+Number((s&P)===s),0));count++;
    }
  }
  assert.equal(count,want); assert.equal(max,r-1);
  console.log("Sekanten", {q,r,count,max});
}
~~~
