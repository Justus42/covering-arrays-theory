Außerhalb der Stufen, ungeprüft, kein Status.

# CA(5,7,5): Blinde Ecken geben 3447

19. Dezember 2026. OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Keine Repo-Änderung, kein Lean. Eingänge: [Opus’ K5 und globale Bilanz](https://github.com/Justus42/covering-arrays-theory/blob/main/docs/fernziel/R3_TQ_KOPPLUNG_575_OPUS.md), §§1–4 und die dort ausgewiesenen lokalen Mindestreserven. Der Suchbaustein ist [enum575.c](https://github.com/Justus42/covering-arrays-theory/blob/main/scripts/fernziel/kopplung575/enum575.c); die Einträge im neuen Suchlauf werden separat aus den Punktlisten nachgezählt.

| Aussage | Belegart | Fehlender Schritt |
|---|---|---|
| CAN(5,7,5) ≥ 3447, statt 3430 | hergeleitet, mit endlicher Restprüfung | unabhängige Gegenlesung |
| B_C − 5A_C + S_C ≥ (19/3)k_C | hergeleitet und gerechnet | unabhängig reproduzieren |
| 19/3 ist für diesen lokalen Ausdruck scharf | gerechnet am expliziten Gleichheitswürfel | keine Optimalitätsaussage über andere globale Methoden |

## 1. Neue lokale Bilanz

**Übernommen (Quelle).** In einem lochfreien Dreischnitt C mit m=5+k Zeilen setze S=21Z+45T−35r−105k ≥0. K5 liefert für k=1,…,7 die Mindestreserven 84,42,0,12,93,132,129. Die exakte Identität ist

    2S = 168k − 1260 + 35r + 21V₁ + 27T.

Alle Symbole in diesem Abschnitt gehören zum einzelnen Würfel.

**Hergeleitet.** Eine gute Fläche ist hier jede partielle Permutation mit 2, 3 oder 4 Zeilen. Markiere auf ihr die Kreuzungen nicht benutzter Werte beider freier Koordinaten. B zählt die so entstehenden Paare (Fläche, blinder Punkt) im Würfel. A zählt diejenigen darunter, an denen die senkrechte Achse eine Zeile enthält. Ein bedienter Punkt hat im Würfel genau eine belegte Achse; er trägt daher höchstens einmal zu A bei. Also A≤V₁ und B≥A. Damit genügt für den lokalen Preis

    B−5A+S ≥ S−4V₁ ≥ (13/21)S + 32k−240.

Für k=0 sind B=A=S=0. Für k=1 hat jede Orientierung nur eine Doppelfläche, und höchstens die vier Zeilen außerhalb dieser Fläche können dort blinde Punkte bedienen; A≤12. Daher reichen 84−48 Einheiten. Bei k=2 gibt es pro Orientierung höchstens zwei gute Flächen, mit je höchstens fünf Zeilen außerhalb; A≤30. Somit ist S≥133 ausreichend. Für k=3,4,5 reicht die angezeigte allgemeine Abschätzung ab S≥264,222,181.

**Hergeleitet.** Für k=6 reicht S≥139. Liegt 132≤S≤138 und r+T>0, ergibt die Identität V₁≤23, somit S−4V₁≥40>38. Sind r=T=0, dann S=−126+(21/2)V₁ mit geradem V₁; kein Wert liegt in 132…138. Für k=7 reicht die bekannte Reserve 129.

**Hergeleitet.** Ab k=9 gilt direkt B−5A+S≥84k−630, mittels A≤V₁; das genügt. Bei k=8 liefert die Identität schon mindestens 55, falls r>0, T>0 oder V₁≥2. Sind r=T=0, ist V₁ gerade. Den letzten Fall r=T=V₁=0 schließt eine Paritätsrechnung aus: Die Indikatorfunktion des Würfels wäre modulo 2 die Summe seiner drei Zweierprojektionsindikatoren (jeder Außenpunkt hat null oder zwei belegte Achsen, jede Zeile drei). Die Differenz zweier paralleler Ebenen wäre also eine Summe aus einer Zeilenfunktion und einer Spaltenfunktion. Weil r=0, sind beide Ebenen partielle Permutationen; jede Zeile und Spalte ihrer Differenz hat Gewicht höchstens zwei. Bei fünf Symbolen können die Zeilen der Differenz nicht in beiden komplementären Varianten vorkommen, da dann eine mindestens drei Einsen hätte. Alle Zeilen sind also gleich, und die Spaltengewichte zwingen die Differenz zu null. Alle parallelen Ebenen wären identisch, im Widerspruch zu Lochfreiheit und r=0.

**Gerechnet.** Die verbleibenden Fälle sind exakt S unterhalb der angegebenen Schwellen. Der Originalenumerator gibt sie bis zu seinen Symmetrien aus; seine gewichteten Flächenfilter bleiben gültig, wenn man je k den unten angegebenen Schwellenwert einsetzt. Der Punktprüfer berechnet S, B und A neu.

| k | S strikt unter | ausgegebene Fälle | min. 3(B−5A+S)−19k |
|---:|---:|---:|---:|
| 2 | 133 | 862 | 64 |
| 3 | 264 | 21992 | 0 |
| 4 | 222 | 18860 | 68 |
| 5 | 181 | 177 | 238 |

Die acht ausgegebenen K5-Gleichheitsfälle haben alle k=3, S=0, B=29, A=2. Ein unabhängig erzeugter Zeuge ist
\(\{000,011,022,033,104,214,324,444\}\).
Somit verbleiben 19 Einheiten. **Wichtig:** Beschränkt man B auf die beiden Viererflächen, zählt man nur B=2, A=2 und verliert den Gewinn. Die kleineren guten Flächen sind notwendig.

## 2. Globaler Schluss

**Hergeleitet.** Jede markierte Inzidenz liegt in fünf Würfeln. Ist ihr Punkt nicht global isoliert, wird sie in wenigstens einem davon bedient. Ein global isolierter Punkt trägt höchstens einmal pro Paar freier Achsen bei, also höchstens 21-mal. Damit

    Σ_C(B_C−5A_C) ≤ 105 H₀.

Schreibe N=3125+d und S_tot=Σ_C S_C. Die bisherigen exakten Konten liefern

    41d−12500 = H₀ + S_tot/105 + (G−(3/7)Σ_C T_C),
    G−(3/7)Σ_C T_C ≥ 0,       Σ_C k_C = 35d.

Folglich gilt (19/3)·35d ≤ 105H₀+S_tot ≤ 105(41d−12500). Das gibt (350/9)d≥12500, somit d≥322 und N≥3447. Identische Zeilen dürfen vorab gestrichen werden; keine weitere Arrayannahme.

**Offen.** Das verbessert die endliche Zelle um 17. Es beweist weder einen wachsenden Zuschlag in Lemma Z noch dass die Schranke 3447 exakt ist. Innerhalb genau dieser lokalen Bilanz kann der Koeffizient 19/3 nicht steigen, weil der Gleichheitswürfel ihn sättigt.

## Anhang A: Suchschwellen in enum575.c

Die folgende kleine Transformation ist auf eine **Kopie** der verlinkten Originaldatei anzuwenden. Der Aufruf setzt die Skalierung bd=3, cd=1 und führt nur k=2…5 aus. Für diese Skalierung ist KV=2(S−cut[k]); der Filter 21W_x < 2(105k+cut[k]) ist zwingend, weil x eine Klasse mit minimalem W ist und T≥0. Die globale Obergrenze für einzelne Ebenenmuster ist das Maximum der zugehörigen abgerundeten Grenzen.

```python
import sys
from pathlib import Path
src = Path(sys.argv[1]).read_text()
changes = [
    ("static long KMAX;", "static long KMAX;\nstatic const long cuts[] = {0,0,133,264,222,181};"),
    ("long rhs = 2 * bd * (long)(q + 2) * cn * kcur;", "long rhs = 2 * (105*kcur + cuts[kcur]);"),
    ("3 * cd * W < 2 * bd * cn * kcur", "21 * W < 2 * (105*kcur + cuts[kcur])"),
    ("long gmax = (2 * bd * cn * KMAX - 1) / (3 * cd);",
     "long gmax = 0; for(int k=2;k<=KMAX;k++){long g=(2*(105*k+cuts[k])-1)/21;if(g>gmax)gmax=g;}"),
    ("for (kcur = 1; kcur <= KMAX; kcur++)", "for (kcur = 2; kcur <= KMAX; kcur++)"),
]
for old, new in changes:
    assert src.count(old) == 1, old
    src = src.replace(old, new)
Path(sys.argv[2]).write_text(src)
```

```sh
python3 ca575-patch.py enum575.c ca575-cut.c
cc -O3 ca575-cut.c -o ca575-cut
DUMP575=1 ./ca575-cut 5 5 1 5 3 5 > ca575-cut.dump
node ca575-cut-count.js ca575-cut.dump
```

## Anhang B: Neuer Punktprüfer

```js
const fs=require('fs');const data=fs.readFileSync(process.argv[2],'utf8').split('\n');const stats={}, J=[0,1,2];
for(const l of data){if(!l.startsWith('DUMP'))continue;const [,kk,KV,To,W]=l.match(/^DUMP k=(\d+) KV=(-?\d+) T=(\d+) W=(\d+)/).map(Number);const P=[];for(const [i,f] of [...l.matchAll(/\[([^\]]*)\]/g)].entries())for(const [,y,z] of f[1].matchAll(/\((\d+),(\d+)\)/g))P.push([i,+y,+z]);
let B=0,A=0,Z=0,r=0,T=0; const lines=[], key=(p,jk)=>p[jk[0]]*5+p[jk[1]];
for(const i of J){const jk=J.filter(j=>j!==i);const all=new Set(P.map(p=>key(p,jk)));lines.push({jk,all});r+=P.length-all.size;
for(let a=0;a<5;a++){const f=P.filter(p=>p[i]===a),U=new Set(f.map(p=>p[jk[0]])),V=new Set(f.map(p=>p[jk[1]]));
Z+=6*f.length-5-U.size*V.size;
if(f.length>=2&&f.length<5&&U.size===f.length&&V.size===f.length)for(let u=0;u<5;u++)for(let v=0;v<5;v++)if(!U.has(u)&&!V.has(v)){B++;A+=+all.has(5*u+v);}}}
const Q=new Set(P.map(p=>p[0]*25+p[1]*5+p[2]));for(let i=0;i<125;i++){const w=[i/25|0,(i/5|0)%5,i%5];if(!Q.has(i)&&lines.every(({jk,all})=>all.has(key(w,jk))))T++;}
let S=21*Z+45*T-35*r-105*kk;if(2*(S-[0,0,133,264,222,181][kk])!==KV || T!==To || W!==6*Z-10*r)throw Error(l);
if(!stats[kk])stats[kk]={n:0,ratio:-Infinity, slack0:[],min:Infinity};
let t=stats[kk];t.n++; let vv=B-5*A; if(S===0)t.slack0.push(vv);
let rho=(19*kk-3*vv)/(3*S);if(S>0&&rho>t.ratio){t.ratio=rho;t.wit=[kk,S,B,A,Z,T,r,l]}
if(3*vv+3*S-19*kk<t.min){t.min=3*vv+3*S-19*kk;t.minW=[kk,S,B,A]}
}
const expected=[[2,862,64],[3,21992,0],[4,18860,68],[5,177,238]];
for(const [k,n,m] of expected) if(stats[k].n!==n||stats[k].min!==m)throw Error('wrong counts');
if(stats[3].slack0.length!==8 || stats[3].slack0.some(v=>v!==19))throw Error('wrong equality cases');
console.log(JSON.stringify(stats,null,2));
```
