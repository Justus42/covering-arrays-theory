Außerhalb der Stufen, ungeprüft, kein Status.

# Streifenstabilität: Nr. 275 ohne gemeinsame Sollpartition

19. Dezember 2026. OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Keine Repo-Änderung, kein Lean. Eingänge: [Nr. 275, ausführlicher Beweis §2](https://github.com/Justus42/covering-arrays-theory/blob/main/docs/fernziel/R3_TQ_HALL_KOLLISIONEN_WIEDERVERWENDUNG_DOT.md) und [Kurzabnahme, Nachtrag 86](https://github.com/Justus42/covering-arrays-theory/blob/main/docs/fernziel/R3_TQ_ABNAHME_2_CLAUDE.md#L672). „Alt“ bezeichnet die q Spalten außer den Ankern u,v. B=q^q, Q=q^{q−2}, d=|S|−B.

| Aussage | Belegart | Fehlender Schritt / Reichweite |
|---|---|---|
| Nr. 275 ist global: d+η=Ω(qQ), ohne Gleichverteilung der Fehler | hergeleitet gegengeprüft | unabhängige Gegenlesung bleibt offen |
| Gemeinsame Sollpartition unnötig: Jeder kollisionsfreie Teilkern auf B−h verschiedenen alten Wörtern erfüllt \((q²−1)h+2q²d≥(q−1)B\) | neu hergeleitet | einen solchen Kern mit h=o(qQ) gewinnen oder erklären, warum dies nicht möglich ist |
| Jeder perfekte Einzelstreifen ist in irgendeine Partition ergänzbar | hergeleitet | keine strukturelle Eindeutigkeit über mehrere Streifen |
| Zwei perfekte Streifen können zu keiner gemeinsamen Partition passen | konstruiert und gerechnet | Paarmodell mit Q fehlenden alten Wörtern; keine Extrapolation zum vollständigen Fenster |

## 1. Audit von Nr. 275

S₀ verwendet je Ankerpaar eine Sollklasse aus einer gemeinsamen Partition des alten Raums in q² Klassen der Größe Q und mit Mindestabstand drei. η=|S₀∖S| ist die **globale** Abweichung. Da |S₀|=B, ist |S∖S₀| genau d+η=bQ. Falls eine Klasse im Raster fehlt, liegen alle Q alten Wörter dieser Klasse außerhalb der alten Projektion von S₀. Jedes braucht daher in S eine Zeile außerhalb von S₀. Höchstens b Klassen fehlen. Da das Raster q² Felder hat, stehen höchstens 2b Felder unter wiederholten Labels.

Für ein gutes (eindeutig beschriftetes) Feld und ein altes Zentrum seiner Klasse fehlen in der Radius-eins-Kugel exakt q−1 verschiedene Klassen. Unter den 2(q−1) Raster-Nachbarn desselben Streifens oder Gegenstreifens fehlen in der Kugel daher höchstens q−1 gute Nachbarfelder, zusätzlich zu den schlechten Nachbarfeldern. Summiert über gute Ausgangsfelder kostet jedes schlechte Feld höchstens 2(q−1) Nachbarschaftsinzidenzen. So entstehen mindestens \((q²-6b)(q−1)Q\) gerichtete Treffer.

Für fixierte alte Richtung und fixierten Ankertyp gibt es B gemischte Testfasern und B Sollzeilen, also genauso viele Überschusseinträge wie leere Fasern. Leere Fasern werden von Außenzeilen gedeckt, daher höchstens bQ. Pro Testfaser sind höchstens q Sollzeilen möglich; bei m≥1 Zeilen gibt es höchstens m(m−1)≤q(m−1) gerichtete Treffer. Über beide Typen und q Richtungen ergibt das höchstens 2q²bQ. Vergleich liefert exakt die Schranke in Nr. 275. Keine Abschätzung benutzt eine je Schicht kleine Ausnahmemenge. Im Fenster d=O(Q) reicht tatsächlich η=o(qQ), also global o(q^{q−1}).

## 2. Stärker: Teilkern ohne Sollklassen, Partition oder Gleichverteilung

**Hergeleitet.** Sei K⊆S eine Menge von B−h Zeilen mit paarweise verschiedenen alten Wörtern. Unterstelle nur: Haben zwei Zeilen dasselbe Ankerpaar, liegen ihre alten Wörter im Hammingabstand mindestens drei. Die Größen der so entstehenden Klassen müssen nicht gleich sein; keine Klasse muss sich ergänzen lassen. Auch S muss nicht geradeneinfach sein.

Für ein vertretenes altes Zentrum x bezeichne hₓ die fehlenden alten Wörter unter dessen Hamming-Nachbarn. Seine Radius-eins-Kugel enthält q²−q+1−hₓ vertretene Wörter. Ihre Ankerpaare sind verschieden, da jeder Abstand innerhalb der Kugel höchstens zwei ist. Folglich fehlen von den q² möglichen Paarlabels nur q−1+hₓ. Von den 2q−2 Labels, die mit dem Label des Zentrums genau einen Ankerwert teilen, finden sich mindestens q−1−hₓ bei vertretenen Nachbarn. Summiert über x sind das mindestens \((q−1)(B−h)-q(q−1)h=(q−1)B-(q²−1)h\) gerichtete Treffer. Ein fehlendes altes Wort hat höchstens q(q−1) vertretene Zentren als Nachbarn.

Je alter Richtung und festem Ankertyp gibt es B gemischte Testfasern. K hat nur B−h Zeilen; wenn E Testfasern leer sind, zählen die Wiederholungen folglich E−h. Da die d+h Zeilen in S∖K alle E leeren Fasern treffen müssen, ist E−h≤d. Eine Testfaser enthält höchstens q Kernzeilen (die alten Wörter sind eindeutig), und eine Faser mit m≥1 Zeilen trägt höchstens q(m−1) gerichtete Treffer. Summieren über q Richtungen und zwei Ankertypen ergibt \(2q²d\). Zusammen:

    (q²−1)h + 2q² d ≥ (q−1) B.

Insbesondere muss im kritischen Fenster jeder kollisionsfreie Teilkern mindestens \((1-o(1))q^{q−1}\) alte Wörter verlieren. Für eine beliebige Vertreterwahl mit genau einer Zeile pro altem Wort bilde den Graphen der Paare mit gleichem Ankerlabel und altem Abstand höchstens zwei. Seine minimale Knotenüberdeckung erfüllt dieselbe h-Schranke. Die Endpunkte eines maximalen Matchings bilden eine Knotenüberdeckung; damit gibt es sogar mindestens \((1/2-o(1))q^{q−1}\) **global disjunkte** Konfliktpaare, ohne (V).

**Korollar zum bisherigen Modell.** Bei einem S₀ wie in Nr. 275 wähle für jedes in S∩S₀ vertretene alte Wort einen Vertreter in dieser Schnittmenge. Dann ist h≤|S∖S₀|=d+η und damit

    (q²−1)η + (3q²−1)d ≥ (q−1)B.

Im Fenster erzwingt diese Fassung η≥(1−o(1))qQ. Für die künftige Stabilitätsfrage ist aber der Wegfall der Sollpartition wichtiger als der Faktor zwei.

## 3. Perfekter Einzelstreifen und zwei unverträgliche Streifen

**Hergeleitet.** Fixiere einen Wert von v. Ein perfekter Streifen ist ein OA der Stärke q−1 auf den q alten Spalten plus u, mit q^{q−1} Zeilen: alle Projektionen auf q−1 dieser Spalten sind bijektiv. Die alten Wörter des Streifens bilden daher den Graphen einer Funktion in jeder einzelnen alten Koordinate. Je Wert von u haben sie Größe Q und Mindestabstand drei. Wähle eine alte Koordinate und verschiebe nur deren Symbole zyklisch durch alle q Verschiebungen. Dadurch partitionieren die q verschobenen Streifen den alten Raum; jede u-Klasse behält Mindestabstand drei. Ein perfekter Streifen lässt sich also stets zu **einer** Sollpartition ergänzen. Das beweist keine Verträglichkeit mit einem zweiten gegebenen Streifen.

**Hergeleitet / gerechnet.** Über F_q (für die Prüfung prime q) setze \(c(x)=\sum x_i\) und \(b(x)=\sum_i i\,x_i\), mit i aus F_q und Koeffizient 0 an der ersten Spalte. Erster Streifen: \(c=0,u=b(x)\). Zweiter Streifen: zuerst \(c=1,u=b(x)\), dann in der ersten **alten** Spalte die Symbole 0 und 1 vertauschen, ohne u zu ändern. Vor der Transposition sind alle Projektionen exakt: streicht man u und eine alte Spalte, löst die Summe genau eine Variable; streicht man zwei alte Spalten, sind die zwei Prüfsummen unabhängig. Die Symboltransposition erhält alle Projektionen des einzelnen Streifens.

Die alten Mengen der beiden Streifen schneiden sich genau in \(c=0,x_0=0\), also in Q Wörtern. Die u-Labels stimmen dort überein, jede gleich beschriftete Schicht teilt genau Q/q Wörter, und die Schichten sind wegen Q/q<Q verschieden. Daher können sie in keiner gemeinsamen Partition zugleich als exakte Klassen vorkommen. Auch eine approximierende Partition dieser zwei Streifen verliert mindestens Q Sollübereinstimmungen: Werden zwei gleich beschriftete Schichten auf verschiedene Sollklassen gelegt, kann jede Überlappungszeile nur einmal passen (Verlust ≥Q/q); werden sie auf dieselbe Klasse der Größe Q gelegt, ist der Verlust ≥Q−Q/q≥Q/q. Über die q Paare summiert. Das Paar hat nur **Q** Überschneidungen und erfüllt die Anforderungen **innerhalb** jedes Streifens exakt, aber es ist kein q+2-spaltiges Fensterarray und der Verlust Q ist kleiner als die asymptotische Toleranz qQ.

## 4. Konsequenz für die nächste Runde

Nicht zuerst lateinische Schichten zu einem festen (womöglich linearen) Sollmodell rekonstruieren. Das präzisere Ziel wäre eine Löschungs- oder Auswahlabschätzung: Im hypothetischen Fenster nach Wahl der Anker aus den tatsächlichen Zeilen einen kollisionsfreien Teilkern mit weniger als etwa qQ ausgelassenen alten Wörtern gewinnen. Die neue Ungleichung zeigt, dass das nicht gelingen kann, solange alle gemischten Projektionen tatsächlich überdeckt sind. Die offene Forschung ist somit eine zweite, unabhängige Strukturabschätzung für **dieselbe** Konfliktmenge, oder eine Buchung der global disjunkten Konfliktpaare auf das Überschussbudget. Ein perfekter Einzelstreifen allein genügt dafür nicht.

## Anhang: Projektionstest für die zwei Streifen

```js
const assert=require("node:assert/strict");
const mod=(x,q)=>((x%q)+q)%q;
function set(q,c,swap){const S=[];for(let i=0;i<q**(q-1);i++){let j=i,x=[];for(let k=0;k<q-1;k++){x.push(j%q);j=j/q|0;} x.push(mod(c-x.reduce((a,b)=>a+b,0),q));let u=mod(x.reduce((a,b,i)=>a+i*b,0),q);if(swap&&x[0]<2)x[0]=1-x[0];S.push([u,...x]);}return S;}
function test(q){
const A=set(q,0,false),B=set(q,1,true),Q=q**(q-2);
const key=x=>x.join(','),proj=(x,i,j)=>key(x.filter((_,k)=>k!==i&&k!==j));
for(const S of[A,B])for(let i=0;i<=q;i++)for(let j=i+1;j<=q;j++)assert.equal(new Set(S.map(x=>proj(x,i,j))).size,q**(q-1));
const oldA=new Map(A.map(x=>[key(x.slice(1)),x[0]]));let c=Array(q).fill(0);
for(const x of B)if(oldA.has(key(x.slice(1)))){assert.equal(oldA.get(key(x.slice(1))),x[0]);c[x[0]]++;}
assert(c.every(v=>v===Q/q));assert(c.reduce((a,b)=>a+b,0)===Q);
return {q,rowsPerStrip:A.length,overlap:Q,overlapPerEqualLabel:Q/q,oldWordsMissingFromPairDisjointIdeal:Q};
}
console.log([3,5,7].map(test));
```
