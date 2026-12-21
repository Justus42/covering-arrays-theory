# Lemma Z: Schwere Fasern, gemeinsame Ankerreparatur und Lückensterne

21. Dezember 2026 · OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Außerhalb der Stufen, ungeprüft, kein Status.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| Eine schwere Faser mit $m$ Zeilen hat $m(m-1)$ unbelastete Ecken bei nur $m-1$ Zusatzzeilen. | hergeleitet, nachgerechnet | Ein Ausschnitt mit bis zu $q-2$ alten Spalten und zwei Ankern, primzahliges $q\ge5$; kein Vollarray. |
| Vier Ausschnitte können denselben Zeugen tragen. Jede Vollfortsetzung mit unveränderten Ausschnitten kostet mindestens $2(q-1)(2q-1)q^{q-4}-(m-1)$. | hergeleitet, nachgerechnet für $q=7$ | Explizite eingefrorene Ausschnitte; keine allgemeine Schranke. |
| Zwei Projektionsfamilien benötigen mindestens $|D_1|+|D_2|-\nu$ zusätzliche Zeilen. | hergeleitet | Feldfrei, geradeneinfache Fortsetzungen einer zeilenweisen Grundauswahl. |
| Eine blockierte Gerade erzwingt im Zeugen $q-2$ getrennte Reparaturzeilen für die ausgewählten Lücken. | hergeleitet, nachgerechnet | Feldfreie Packungsregel; Zeuge für primzahliges $q\ge5$, kein Fensterarray. |

**Ausgangspunkt (übernommen):** Fable, [Streifenkern-Moonshot, Satz 3 und §4](https://github.com/Justus42/covering-arrays-theory/blob/main/docs/fernziel/LEMMA_Z_STREIFEN_FABLE.md), ordnet fast alle alten Wörter außerhalb eines leichten Streifens Ecken gleich beschrifteter Paare gelöschter Zeilen zu. Eine schwere Faser mit $m$ Zeilen kann dabei $m(m-1)$ Eckenvorkommen für $m-1$ Überschusseinheiten liefern. Hier geht es um einen möglichen zusätzlichen Preis aus der gemeinsamen Realisierung beider Anker. Notation: volle Stärke $q$ auf $q$ alten Spalten und zwei Ankern $u,v$; $Q=q^{q-2}$; geradeneinfach bedeutet Mindestabstand mindestens 2. Die alten Wörter einer Koordinatenfläche lassen genau zwei alte Koordinaten frei.

## 1. Einzelne schwere Faser (hergeleitet)

Sei $q\ge5$ prim, $m=1+\lfloor(q-1)/3\rfloor$. Verwende $n$ alte Koordinaten mit $2\le n\le q-2$. Wähle paarweise verschiedene Steigungen $s_i\in\mathbb F_q^\times\setminus\{3/2\}$, mit $s_1=1,s_2=2$. Zu jedem alten Wort $x$ gehört die Grundzeile mit $u(x)=\sum_i x_i$, $v(x)=\sum_i s_i x_i$. Jede Projektion, die zwei der $n+2$ Spalten streicht, ist bijektiv: Beim Streichen zweier alter Spalten ist die Determinante $s_j-s_i\ne0$; mit einem gestrichenen Anker bleibt der entsprechende Koeffizient ungleich null.

Ergänze für $1\le t<m$ die Zeile über $x=t(e_1+e_2)$ mit Ankern $(0,0)$. Ihre beiden Grundanker $(2t,3t)$ sind ungleich null. Ein Grundwort mit beiden Ankern null kann nicht auf einer alten Geraden durch $x$ liegen: Dann wäre $(2t,3t)$ proportional zu einem $(1,s_i)$, aber $3/2$ fehlt. Daher entstehen keine Abstände 1. Die Ergänzungen sind untereinander im alten Abstand 2.

Bei festen übrigen alten Koordinaten null und Ankern $(0,0)$ stehen genau die $m$ Diagonalwörter einschließlich des Ursprungs. Jedes Eckwort $i e_1+j e_2$ mit $0\le i,j<m$, $i\ne j$, hat Grundanker $(i+j,i+2j)$, beide ungleich null (die ganzzahligen Summen sind positiv und höchstens $q-1$). Seine gemischten Projektionen, je eine alte Spalte und einen Anker gestrichen, bleiben einzeln belegt: Die Grundprojektion ist bijektiv und jede Ergänzung hat den jeweils verbleibenden Anker null. $m-1$ Zusatzzeilen sind optimal für diese einzelne schwere Faser, denn ihre $m$ Zeilen belegen dasselbe Tupel in der Projektion ohne Spalten 1 und 2.

## 2. Vier gemeinsam realisierte Ausschnitte (hergeleitet)

Sei $q\ge7$ prim. Nimm $q$ alte Koordinaten, die $q-2$ Steigungen aus §1 und wiederhole zwei verschiedene Steigungen, beide verschieden von 1 und 2. Die beiden Doppelpaare heißen $A=\{a,a'\}$ und $B=\{b,b'\}$. Für jedes der vier Paare $i\in A,j\in B$ halte $x_i=x_j=0$ fest. Die Vereinigung der vier alten Wortmengen ist
`W = {x : (x_a=0 oder x_a'=0) und (x_b=0 oder x_b'=0)}`.

Verwende auf $W$ dieselben Grundanker und füge einmal dieselben $m-1$ Sonderzeilen aus §1 hinzu. Jeder Ausschnitt hat die Steigungen aus §1 genau einmal. Die Zeilen stimmen auf Überlappungen überein. In der ganzen Vereinigung gibt es keinen Abstand 1 (der Beweis aus §1 braucht keine paarweise verschiedenen Steigungen); die Grundprojektionen ohne einen Anker und eine alte Spalte bleiben injektiv, da der verbleibende Koeffizient ungleich null ist. Deshalb bleiben alle Ecken auch in der Vereinigung unbelastet.

**Preis, falls die vier Ausschnitte exakt festgehalten werden.** Betrachte alle $A$-Flächen, in deren festem Rest $x_b=0$ oder $x_{b'}=0$ gilt. Es gibt $(2q-1)q^{q-4}$ davon. In jeder liegen genau $2q-1$ eingefrorene alte Wörter. Ihre Grundanker haben zusammen genau $q$ Wertepaare auf einer affinen Geraden, da $a,a'$ dieselbe Steigung haben und schon eine Achse alle $q$ Werte trifft. Sei $s_F$ die Zahl der eingefrorenen Sonderzeilen in dieser Fläche. Für Vollstärke fehlen mindestens $q^2-q-s_F$ Wertepaare, die außerhalb des eingefrorenen Teils zu decken sind. Dort stehen nur $(q-1)^2$ alte Wörter zur Verfügung. Wegen der vollen alten Projektion ergibt das mindestens $q-1-s_F$ zusätzliche Zeilen über diesen Wörtern. Die $B$-Familie liefert dasselbe. Die beiden Preisbereiche sind disjunkt: im ersten sind beide $A$-Koordinaten ungleich null, aber mindestens eine $B$-Koordinate null, im zweiten umgekehrt. Je Familie summiert sich $s_F$ zu $m-1$. Dazu kommen $m-1$ Zusatzzeilen auf $W$ selbst. Somit gilt die Schranke aus der Kopftabelle, asymptotisch $(4-o(1))Q$. Der Beweis liefert keine Existenz einer Fortsetzung.

## 3. Gemeinsame Reparatur: Matching und Sternpackung (hergeleitet)

Sei $R$ eine Grundmenge mit genau einer Zeile pro altem Wort. Für ein Richtungspaar entstehen Aufgaben $(F,\lambda)$: $\lambda=(u,v)$ fehlt auf der alten Fläche $F$. Eine mögliche Reparaturzeile liegt über einem Wort von $F$, trägt $\lambda$ und hat Abstand mindestens 2 zu jeder Grundzeile. Die Verträglichkeit mit weiteren Reparaturen wird dabei absichtlich nicht verlangt.

**Zwei Familien.** Verbinde Aufgaben aus zwei festen Richtungsfamilien, wenn eine mögliche Zeile beide füllen kann. Ordne in einer tatsächlichen Fortsetzung jeder Aufgabe eine Zusatzzeile zu. Eine Zeile trägt höchstens eine Aufgabe je Familie. Die doppelt genutzten Zeilen erzeugen ein Matching. Für maximale Matchingzahl $\nu$ folgt $d\ge |D_1|+|D_2|-\nu$. Das ist eine Untergrenze, keine Äquivalenz.

**Sterne.** Fixiere eine alte Gerade $L$ der Richtung $j$ und einen Ankerwert $\lambda$. Sei $L$ blockiert, d. h. über keinem ihrer Wörter ist eine Reparaturzeile mit $\lambda$ zulässig. Jede alte Koordinatenfläche durch $L$, auf der $\lambda$ fehlt, braucht eine getrennte Zusatzzeile: Der Schnitt zweier solcher Flächen ist genau $L$. Über mehrere Sterne sind die Preise additiv, wenn verschiedene Labels verlangt werden oder die möglichen Reparaturorte disjunkt liegen. Für Sterne gleicher Richtung und gleichen Labels genügt dafür Abstand mindestens 3 zwischen den festen Restwörtern ohne $j$. Nach Streichen von $j$ liegen mögliche Orte in den disjunkten Radius-1-Kugeln der Restwörter.

**Zeuge mit allen alten Spalten.** Für primzahliges $q\ge5$ nimm die $q-1$ Nichtnullsteigungen, darunter eine doppelt, mit Koordinaten $j,j'$. Setze die Grundanker wie in §1, aber ändere die Zeile am Ursprung auf $(0,1)$. Diese Änderung erzeugt keinen Abstand 1: Kein Ein-Koordinaten-Wort hat diese beiden Anker, und der alte Ursprung wird ersetzt. Für jedes $i\notin\{j,j'\}$ war die Projektion ohne $j,i$ vor der Änderung bijektiv. Danach fehlt auf der Fläche durch den Ursprung genau das Paar $(0,0)$.

Für eine mögliche $(0,0)$-Ergänzung über einem Nichtnullwort müssen beide Grundanker ungleich null sein, sonst kollidiert sie mit der Grundzeile an diesem Wort. Ihr Quotient $v/u$ ist eine der benutzten Steigungen. Entlang jeder Koordinate mit dieser Steigung gibt es einen Nachbarn mit ursprünglichen Ankern $(0,0)$. Jede solche Kollision bleibt bestehen, außer wenn der Nachbar der geänderte Ursprung ist. Damit liegen mögliche Reparaturen genau auf den Nichtnullachsen mit einfach verwendeter Steigung. Der Ursprung selbst ist wegen $(0,1)$ blockiert. Insbesondere ist die $j$-Achse blockiert; auf jeder Zielfläche sind genau die $q-1$ Nichtnullpunkte ihrer $i$-Achse verfügbar. Die $q-2$ Ziellücken erfordern genau $q-2$ Zeilen (eine je Achse; solche Zeilen sind auch untereinander mindestens im Abstand 2). „Genau“ bezieht sich nur auf die ausgewählten Lücken. Andere Projektionen sind in diesem Zeugen nicht voll.

## 4. Offener Schritt zu Lemma Z

Die Tests widerlegen einen rein lokalen Zwang: Selbst vier überlappende Ausschnitte können viele unbelastete Ecken tragen. Gezählt wird erst in Projektionen, die eine der fixierten Bedingungen überschreiten. Die feldfreie Sternregel zeigt eine mögliche Verstärkung ohne Doppelsteigungen als Voraussetzung der **Regel**. Es fehlt ein Nachweis, dass in einem hypothetischen Fensterarray eine Grundauswahl und genügend disjunkte bzw. labelverschiedene blockierte Sterne mit gesamtem Gewicht $\omega(Q)$ existieren. Zwei feste Projektionsfamilien allein können im Fenster höchstens $2CQ$ Lücken beitragen. Weder ein Ausschluss noch ein Gegenmodell zu Lemma Z folgt.

## Anhang: Reproduktion

Den folgenden Block als `pruefer.js` speichern und mit `node pruefer.js` ausführen. Die Rechnung prüft endliche Zeugen, nicht den asymptotischen Schluss.
 
```javascript
'use strict';
const assert=require('node:assert/strict');
const word=(q,n,j)=>Array.from({length:n},(_,i)=>Math.floor(j/q**i)%q);
const key=(q,r,omit=[])=>r.reduce((k,v,i)=>omit.includes(i)?k:q*k+v,0);
const b=(q,s,x)=>[x.reduce((z,v)=>z+v,0)%q,x.reduce((z,v,i)=>z+s[i]*v,0)%q];
const dist2=(q,A,n)=>{for(let i=0;i<n+2;i++)assert.equal(new Set(A.map(r=>key(q,r,[i]))).size,A.length);};
function slice(q,s,twins){
  const n=s.length,m=1+Math.floor((q-1)/3),R=[],E=[];
  for(let k=0;k<q**n;k++){
    const x=word(q,n,k);
    if(twins&&((x[2]&&x[3])||(x[4]&&x[5])))continue;
    R.push([...x,...b(q,s,x)]);
  }
  for(let t=1;t<m;t++)E.push([t,t,...Array(n).fill(0)]);
  const A=R.concat(E);
  dist2(q,A,n);
  const omit=twins?[[2,4],[2,5],[3,4],[3,5]]:[[]];
  let p=0;
  for(const f of omit){
    const T=A.filter(r=>f.every(i=>!r[i]));
    assert.equal(T.length,q**(n-f.length)+m-1);
    for(let i=0;i<n+2;i++)for(let j=i+1;j<n+2;j++)if(!f.includes(i)&&!f.includes(j)){
      assert.equal(new Set(T.map(r=>key(q,r,[...f,i,j]))).size,q**(n-f.length));p++;
    }
  }
  const C=R.filter(r=>r[0]<m&&r[1]<m&&r[0]!==r[1]&&r.slice(2,n).every(x=>!x));
  assert.equal(C.length,m*(m-1));
  assert(C.every(r=>r[n]&&r[n+1]));
  for(let i=0;i<n;i++)for(let j=n;j<n+2;j++){
    const cnt=new Map();
    for(const r of A){const k=key(q,r,[i,j]);cnt.set(k,1+(cnt.get(k)||0));}
    for(const r of C)assert.equal(cnt.get(key(q,r,[i,j])),1);
  }
  let d=m-1;
  if(twins)for(const ij of [[2,3],[4,5]]){
    const F=new Map();
    for(const r of A){
      const k=key(q,r.slice(0,n),ij);
      if(!F.has(k))F.set(k,new Set());
      F.get(k).add(q*r[n]+r[n+1]);
    }
    assert.equal(F.size,(2*q-1)*q**(q-4));
    let cost=0;
    for(const S of F.values())cost+=q*q-S.size-(q-1)**2;
    assert.equal(cost,(q-1)*F.size-(m-1));
    d+=cost;
  }
  console.log(twins?'Verklebung':'Ausschnitt',q,n,A.length,p,C.length,d);
}
for(const [q,n] of [[5,3],[7,3],[11,3],[13,3],[7,5]]){
  const s=[1,2,...Array.from({length:q-1},(_,i)=>i+1).filter(t=>t!==1&&t!==2&&(2*t-3)%q!==0)];
  slice(q,s.slice(0,n),false);
}
slice(7,[1,2,3,3,4,4,6],true);
for(const q of [5,7,11,13,17,19]){
  const s=[2,2,...Array.from({length:q-1},(_,i)=>i+1).filter(t=>t!==2)];
  const label=x=>x.every(t=>!t)?[0,1]:b(q,s,x);
  function ok(x){
    if(label(x).includes(0))return false;
    for(let k=0;k<q;k++)for(let a=0;a<q;a++)if(a!==x[k]){
      const y=x.slice();y[k]=a;
      if(label(y).every(v=>!v))return false;
    }
    return true;
  }
  let cnt=0;
  for(let i=2;i<q;i++){
    let miss=0, cand=0;
    for(let a=0;a<q;a++)for(let t=0;t<q;t++){
      const x=Array(q).fill(0);x[0]=a;x[i]=t;
      if(label(x).every(v=>!v))miss++;
      if(ok(x)){assert.equal(a,0);assert(t>0);cand++;}
    }
    assert.equal(miss,0);
    assert.equal(cand,q-1);cnt+=cand;
  }
  console.log('Stern',q,q-2,cnt,q-2);
}
```

Ausgabe (Ausschnitt/Verklebung: q, alte Breite, Zeilen, Projektionsprüfungen, unbelastete Ecken, Preis; Stern: q, Lücken, Kandidaten, Preis):

```text
Ausschnitt 5 3 126 10 2 1
Ausschnitt 7 3 345 10 6 2
Ausschnitt 11 3 1334 10 12 3
Ausschnitt 13 3 2201 10 20 4
Ausschnitt 7 5 16809 21 6 2
Verklebung 7 7 57969 84 6 53506
Stern 5 3 12 3
Stern 7 5 30 5
Stern 11 9 90 9
Stern 13 11 132 11
Stern 17 15 240 15
Stern 19 17 306 17
```
