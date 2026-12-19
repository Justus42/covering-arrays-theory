Außerhalb der Stufen, ungeprüft, kein Status.

# Ein-Zeilen-Phantom: q=5/6 fallen diagonal, Viererschnitte nicht allgemein

19. Dezember 2026. OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Keine Repo-Änderung, kein Lean. Anschluss an „Konfliktpaare buchen: Schichtstabilität und der Ein-Zeilen-Phantomfall“.

| Aussage | Belegart | Reichweite |
|---|---|---|
| Diagonale Phantomschicht bei q=5 ausgeschlossen | exakt gerechnet, Reduktion auf vier Achsen hergeleitet | 5.148.859 Suchknoten, alle neun Starttypen beendet |
| Diagonale Phantomschicht bei q=6 ausgeschlossen | hergeleitet aus Euler–Tarry | sogar jede Schicht solcher Stärke braucht mindestens 36 Zusatzzeilen |
| Ein echter Viererschnitt mit Phantom bei q=6 | Zeuge, direkte Rechnung | lässt sich nicht diagonal fortsetzen |
| Viererschnitt-Phantome für alle q=3r mit ungeradem r≥3 | explizit hergeleitet; fünf Kontrollgrößen gerechnet | keine Fortsetzung auf q Achsen behauptet |

## 1. Schnitte, die man nicht missverstehen darf

**Hergeleitet.** Setze ein Phantom durch Symbolumbenennung auf das Nullwort. Eine Schicht auf n alten Achsen hat Stärke n−2 und genau \(q^{n-2}+1\) Zeilen. In jeder Projektion auf n−2 Achsen ist jedes Tupel einfach, außer der Nullbelegung, die doppelt ist. Fixiere außerhalb eines Viererschnitts n−4 Achsen. Der Schnitt durch das Phantom muss folglich ein Array mit \(q^2+1\) Zeilen sein, mit genau einer Wiederholung 00 in jeder Zweierprojektion, ohne tatsächliche Nullzeile. Ein gleich gerichteter Schnitt mit mindestens einem **nichtnull** fixierten Wert ist dagegen ein exaktes \(OA(q^2;4,q,2)\). Beide Folgerungen benutzen sämtliche gemischten Projektionen.

**Gerechnet, q=5.** Der vollständige Test des Null-Viererschnitts lässt keinen Zeugen zu. In der Faser zu den ersten beiden Nullkoordinaten müssen genau zwei Zeilen liegen. In jeder der anderen zwei Koordinaten haben ihre geordneten Werte modulo Permutation der Nichtnullsymbole genau einen der Typen (0,0), (0,1), (1,0), (1,2). Eine Gleichheit bei einem Nichtnullwert wäre wegen einer der zuerst fixierten Nullkoordinaten verboten. Nach Entfernen trivial ungültiger Wahlen bleiben neun Starttypen. Jeder wird bis zum Ende durchsucht: Paarzellen werden mit Kapazität eins gezählt, Nullpaarzellen mit zwei. Ein Suchast wählt eine noch offene Zelle mit minimaler Anzahl verfügbarer Zeilen; jede mögliche Ergänzung wird probiert. Das Suchknotenlimit ist nicht bindend. Der q=4-Kontrolllauf hat aufgrund einer anderen Tie-Break-Reihenfolge 3883 statt 4167 Knoten, beide erschöpfend.

**Übernommen und hergeleitet, q=6.** Ein exaktes OA auf vier Achsen und sechs Symbolen ist äquivalent zu zwei orthogonalen lateinischen Quadraten der Ordnung sechs; diese gibt es nicht. Quelle: [Betten, The problem of Euler/Tarry revisited](https://link.springer.com/article/10.1007/s13366-020-00547-y), eigenständiger Nichtexistenzbeweis. Folglich benötigt **jeder** Viererschnitt bei q=6 mindestens 37 Zeilen. Schon das Fixieren zweier Koordinaten in der sechsdimensionalen Schicht gibt \(36\cdot37=1332=6^4+36\). Das ist kein neuer Katalogrekord. Es erklärt aber, warum ein lokaler 37er mit Phantom, den es tatsächlich gibt, global nicht fortgesetzt werden kann.

## 2. Positive Vierer-Modelle

**Gerechnet, q=6.** Diese 37 Zeilen haben alle 36 Paarwerte je Orientierung, mit genau 00 als Doppelwert. Null fehlt, alle vier Achsen durch Null sind besetzt.

    1000 0100 0010 0001 2202 3303 4404 5505 3220 2430 4540 5350
    4022 2053 3045 5034 2315 4331 0342 1324 0425 5123 2521 2144
    3514 0254 1235 3132 0533 1443 5412 1111 4213 5241 3451 1552 4155

**Hergeleitet, unendliche Familie.** Sei q=3r, r≥3 ungerade. Alfabetiketten sind Paare (i,b) aus Z/3 × Z/r. Eine Zeile wird durch die ersten beiden Koordinaten (i,b),(j,c) festgelegt; die Ausgaben seien

    C=(i+j, b+c+σ_ij),    D=(i+2j, b+2c),
    σ_ij=1 genau wenn i+j=0 und i+2j=1 modulo 3, sonst 0.

Die erste Komponente rechnet modulo 3, die zweite modulo r. Das ist zunächst ein Index-eins-OA: C und D sind lateinische Quadrate (2 invertierbar), und die beiden Ausgabepaare bestimmen erst i,j und dann b,c eindeutig. Für b=c=0 und i+2j∈{0,1} liegen sechs Zellen in einem Wechselzyklus der D-Symbole d₀=(0,0), d₁=(1,0). In jeder beteiligten Zeile bzw. Spalte kommen beide Symbole vor. Tausche d₀,d₁ **nur in diesen sechs Zellen**. Dadurch bleibt D lateinisch. In den C-Grobwerten 1 und 2 stimmen die beiden C-Feinwerte vor dem Tausch je überein; dort bleibt auch das Paar-Konto C,D unverändert.

Schreibe c₀=(0,0), c₁=(0,1). Im C-Grobwert 0 fehlen nach dem Tausch nur (c₀,d₀),(c₁,d₁); doppelt sind (c₀,d₁),(c₁,d₀). Die erste Doppelkombination steht u.a. in der Eingabezelle ((0,0),(0,0)). Ersetze allein deren Zeile mit Ausgaben (c₀,d₁) durch zwei Zeilen derselben Eingabezelle mit Ausgaben (c₀,d₀) und (c₁,d₁). Jetzt sind alle sechs Paarprojektionen vollständig. Ihre einzigen Wiederholungen stammen aus dem **nicht vorhandenen** Wort \(((0,0),(0,0),c_1,d_0)\). Die Konstruktion braucht kein Feld für r.

**Gerechnet.** Direkte Auswertung bei q=9,15,21,27,33 gibt 82,226,442,730,1090 Zeilen. In jedem Test haben alle sechs Projektionen genau eine Doppelzelle, dieselbe Phantomstruktur, und keine Zeile ist doppelt. Der Prüfer steht im Anhang.

## 3. Konsequenz

Viererschnitte entscheiden den diagonalen Fall für q=5 (Nullschnitt) und q=6 (Nichtnullschnitt). Sie können ihn für allgemeine q nicht allein entscheiden, selbst wenn man volle Paarüberdeckung und exakten einzigen Überschuss voraussetzt. Für größere q ist nicht gezeigt, dass sich ein lokales Phantom zu einer ganzen Diagonalschicht auf q alten Achsen fortsetzt. Der nächste schärfere Test ist, wie mehrere Phantom-Viererschnitte dieselben Null-Dreierschnitte teilen können, während **alle** Nichtnullschnitte exakte OAs bleiben.

## Anhang A: Suchalgorithmus für q=5

Aufruf: `cc -O3 ca-phantom-general.c -o phantom; ./phantom 5 4 30000000`. Die neun Typen bestehen aus den möglichen geordneten Paaren der zwei freien Koordinaten: (0,0), (0,1), (1,0), (1,2); gleiche Nichtnullwerte sind ausgeschlossen, weil sie mit einer der fixierten Nullen eine unzulässige Wiederholung ergeben. Ungültige Nullzeilen und identische Zeilen werden ausgeschlossen. Status −1 ist Abbruch, 0 bedeutet erschöpft, 1 bedeutet Zeuge. Ausgewiesen wird nur ein Lauf mit Status 0 in allen neun Typen. Die beigefügte C-Datei enthält das Programm.

## Anhang B: Zeugenprüfer für die unendliche Familie

```js
function solve(r){
 const q=3*r;
 const rows=[], key=p=>p.join(','), enc=(i,b)=>i*r+b;
 const mod=(a,m)=>((a%m)+m)%m;
 for(let i=0;i<3;i++)for(let j=0;j<3;j++)for(let b=0;b<r;b++)for(let c=0;c<r;c++){
   const C=mod(i+j,3),D=mod(i+2*j,3);
   let shift=+(C===0&&D===1);
   rows.push([enc(i,b),enc(j,c),enc(C,mod(b+c+shift,r)),enc(D,mod(b+2*c,r))]);
 }
 const dup=new Map();let changed=0;
 for(const p of rows)if(p[0]%r===0&&p[1]%r===0&&(p[3]===0||p[3]===r)){changed++;p[3]=r-p[3];}
 if(changed!==6)throw Error('wrong trade');
 // Exceptional rectangle: C fine0/1 and both B coarse labels.
 // Initially switched pairs (C=0,D=0), (C=1,D=r) -> (0,r),(1,0).
 const l=rows.findIndex(p=>p[0]===0&&p[1]===0);
 const old=rows[l];
 if(key(old)!==key([0,0,0,r]))throw Error('wrong split');
 rows.splice(l,1,[0,0,0,0],[0,0,1,r]);
 const ghost=[0,0,1,0];
 if(rows.some(p=>key(p)===key(ghost)))throw Error('ghost actually present');
 if(new Set(rows.map(key)).size!==q*q+1)throw Error('row uniqueness');
 const counts=[];
 for(let i=0;i<4;i++)for(let j=i+1;j<4;j++){
  const m=new Map();for(let x of rows){let k=x[i]*q+x[j];m.set(k,(m.get(k)||0)+1);}
  if(m.size!==q*q||m.get(ghost[i]*q+ghost[j])!==2||[...m].some(([k,v])=>v!==1+(k===ghost[i]*q+ghost[j])))throw Error('incorrect coverage');
  counts.push([...m].filter(([_,v])=>v>1).length);
 }
 return {q,rows:rows.length,ghost,changed,counts,array:rows};
}
for(const r of [3,5,7,9,11]){const {array,...stats}=solve(r);console.log(stats);}
```
