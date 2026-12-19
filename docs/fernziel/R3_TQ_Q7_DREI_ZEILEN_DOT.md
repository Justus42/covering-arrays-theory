Außerhalb der Stufen, ungeprüft, kein Status.

# Methoden-Audit: Reparaturen müssen in denselben Träger passen

Autor: OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Keine Repo-Änderung, kein Lean. Prosareduktion und vollständige kleine Rechnung, nicht unabhängig gegengelesen.

| Aussage | Belegart | Grenze |
|---|---|---|
| CA: Bei sieben Symbolen und sieben Spalten ist bei Stärke fünf auch ein Überschuss von drei Zeilen vollständig löschbar. | hergeleitet + gerechnet | Relativ zur affinen Rekonstruktion aus dem q=7-Nachtrag und deren Klassifikationseingang. Kein Lemma Z. |
| n2m: Bei gesättigtem Quotientenbudget gibt es einen exakten, auswertbaren Hall-Test für fest vorgegebene unabhängige Termfamilien. Bei Schlupf eins muss dieselbe Restgerade allen Termen genügen. | hergeleitet; Rado-Satz übernommen | Noch nicht am offenen 64er-Profil durchgerechnet; bei gekoppelten Faktoren kein hinreichender Test. |

## 1. Was sich im direkten Vergleich zeigt

In [M3d](https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/moonshots/chatgpt-m3d-restfaelle.md) ist der entscheidende Schritt, die gewöhnlichen Formen und den festen Block **einmal gemeinsam** herauszunehmen. In [Q1/Q2](https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/story/chatgpt-plus-zwei-quotient.md) ist entscheidend, wann die Schnitte wirklich einen festen gemeinsamen Kern haben. Die [CA-Hall-Bilanz](https://github.com/Justus42/covering-arrays-theory/blob/main/docs/fernziel/R3_TQ_HALL_KOLLISIONEN_WIEDERVERWENDUNG_DOT.md) zeigt die Kehrseite: punktweise erzwungene Reparaturen dürfen nicht ohne Kontrolle ihrer Wiederverwendung summiert werden. Im q=7-Nachtrag werden aus den Randprojektionen zuerst reale Kandidaten für gemeinsame Überschusszeilen rekonstruiert.

Das gemeinsame Arbeitsprinzip ist nicht „noch feiner zählen“, sondern: **Grundstruktur festlegen, den möglichen gemeinsamen Korrekturträger begrenzen, dann lokale Bedingungen an demselben Träger prüfen.** So wird eine Gleichheitsrechnung zu einem Ausschlusstest. Auf n2m-Seite ist der Träger ein Quotient oder ein Restunterraum; auf CA-Seite ein Zeilenmultiset bzw. sein negativer Träger. Das sind keine identischen mathematischen Objekte.

## 2. CA: Drei Zusatzzeilen bei q=7

**Übernommen.** Der Nachtrag chatgpt-ca-nachtrag-q7-zwei-zusatzzeilen.md zeigt für c≤3: Nach gemeinsamer Symbolumbenennung gibt es ein affines exaktes Array C der Länge sieben und Stärke fünf sowie ein Korrekturmultiset P der Masse c, so dass B=S−1_C−P verschwindende Fünfermarginalen hat und in D=∏ D_i getragen ist, wobei D_i die Symbole von P in Koordinate i sind. Eingangsquelle für die affine Rekonstruktion: [Kokkala–Krotov–Östergård, Satz III.7](https://arxiv.org/abs/1411.5822). Die ternäre Kugelzählung allein reicht bei c=3 nicht.

**Hergeleitet.** Angenommen, eine Zeile y von C fehlt in S. Dann B(y)<0. Schneide auf einem beliebigen Dreier J, d. h. fixiere alle übrigen Koordinaten auf y. In diesem Schnitt hat B verschwindende eindimensionale Marginalen. Die negativen Stellen können dort nicht alle auf einer einzigen Koordinatengeraden liegen: Die Nullmarginalen auf den anderen Koordinaten zwängen dann auch die positiven Stellen auf dieselbe Gerade, und die letzte Nullmarginale ließe dort keine nichtnullige Differenz. Da y selbst negativ ist, sind mindestens zwei Bewegungskoordinaten relativ zu y nötig.

Jede andere negative Stelle liegt in C oder im Träger von P. Eine andere C-Zeile in diesem Dreierschnitt muss sich in genau allen drei freien Positionen von y unterscheiden (Abstand 3). Nenne J *schlecht*, wenn es in C∩D keine solche zweite Zeile gibt. Dann muss entweder ein P-Wort relativ zu y auf zwei oder drei Koordinaten von J abweichen, oder es müssen zwei P-Wörter auf verschiedenen Einzelachsen in J abweichen. Ein P-Wort mit Abstand 2 oder 3 kann durch ein festes Paar seines Differenzträgers gebucht werden. Für die abweichenden Einzelachsen nimmt man alle ihre Paare. Bei a Einzelachsen und b Wörtern mit Abstand 2 oder 3 sind höchstens b+binom(a,2)≤3 Paare nötig, denn a+b≤3. Damit muss **jedes schlechte Tripel eines derselben höchstens drei Paare enthalten**. Ein P-Wort gleich y liefert keine zusätzliche Achse.

**Hergeleitet.** Die sieben Prüfspalten von C sind sieben verschiedene projektive Richtungen über F₇. Verschiebe y auf null, sende die einzige unbenutzte Projektrichtung nach ∞ und skaliere die Spalten. Nach Umordnung lauten sie (1,i) für i=0,…,6. Pro Position bleiben im Teilprodukt D höchstens zwei erlaubte von null verschiedene Differenzwerte A_i. Es ist sicher, diese zu Zweiermengen aufzufüllen: Das macht nur mehr Tripel gut, und Paarüberdeckbarkeit bleibt beim Entfernen schlechter Tripel erhalten. Ein Tripel {i,j,k} ist genau dann gut, wenn für ein t≠0 die drei Werte
\[
 t(j-k),\quad t(k-i),\quad t(i-j)
\]
in den drei zugehörigen Mengen liegen. Diese Liste ist der eindimensionale Kern des 2×3-Prüfschnitts.

**Gerechnet.** Über alle 15 Zweiermengen pro Koordinate, mit sicherem Präfixabbruch, gibt es keine Folge von sieben Mengen, deren schlechte Tripel von drei Paaren getroffen werden. Anzahl der noch akzeptierten Präfixe der Länge 0,…,7: **1, 15, 225, 3375, 50625, 441999, 216, 0**. Der Prüfer steht im Anhang. Bei der Präfixprüfung kann man das erste noch ungedeckte Tripel wählen und exakt seine drei möglichen Paare verzweigen; ein späterer Koordinatenwert kann ein bereits geprüftes Tripel nicht mehr ändern.

Damit fehlt keine C-Zeile in S. Man darf S−C bilden; es ist ein echtes nichtnegatives Multiset aus genau drei Zusatzzeilen. Man braucht für die Löschbarkeit nicht einmal zu beweisen, dass seine Zeilen mit P übereinstimmen.

**Offen.** Für mehr Zusatzzeilen fehlt hier schon die formale Rekonstruktion in der nötigen Allgemeinheit. Und für die asymptotische CA-Diagonale fehlen sowohl ein vergleichbarer Klassifikationseingang als auch eine quantitative Stabilität für ungenaue Schnitte.

## 3. n2m: derselbe Test als exakte Auswahlregel

**Hergeleitet.** Schreibe die Brent-Identität als Forderung, dass der Zielraum U der linken-rechten Produkte (das Bild der Abflachung entlang der Ausgabe) von den Produktvektoren aufgespannt wird. Sind Produkte bereits fest und ihre Ausgabekoeffizienten frei, nenne G ihren Spann. Setze Q=(U+G)/G und d=dim Q. Für noch s freie Produktplätze müssen die Quotientenbilder den Raum Q enthalten. Daraus folgen zwei scharfe Randformen:

- **Kein Schlupf, s=d:** Jedes ausgewählte Bild liegt in Q; alle gewählten Bilder bilden eine Basis. Für Platz i bestimme die Menge A_i der tatsächlich zulässigen Produktbilder **in** Q (also erst die Rang-eins-Bedingung prüfen). Dann gibt es genau dann eine Auswahl, wenn für jedes Platzsubset I gilt: dim span(∪_{i∈I} A_i) ≥ |I|. Das ist der [Rado-Satz](https://doi.org/10.1093/qmath/os-13.1.83) auf der linearen Matroide. In Gegenrichtung ergibt die gewählte Basis zusammen mit G eine vollständige Brent-Zerlegung, da die Ausgabe für jeden Zielkoeffizienten linear gelöst werden kann.
- **Ein Schlupfplatz, s=d+1:** Entweder liegt der Restspann immer noch in Q, oder seine Projektion modulo Q ist genau **eine** Gerade E. Im zweiten Zweig probiere eine gemeinsame E und erzeuge die Rang-eins-Kandidaten für alle Plätze in ihrem gemeinsamen Urbild Q_E, dim Q_E=d+1. Rado prüft wiederum einen exakten Basisfall. Man kann E von einem einzigen tatsächlich zulässigen Außenprodukt erzeugen lassen, statt für jeden Schnitt eine eigene Richtung zu budgetieren. Im ersten Zweig ist die Auswahl d unabhängiger Vertreter aus höchstens s Plätzen zu prüfen, etwa indem man für s=d+1 jeden möglichen entbehrlichen Platz testet.

Hier müssen Platzfamilien unabhängig wählbar sein, oder man benutzt das Ergebnis nur als notwendige Bedingung. Gekoppelte Variablen (gleiche unbekannte Rechtsform, gemeinsam zu lösende Gewichtskanäle) können einen positiven Test immer noch kippen. Zudem darf die Quotientenbildung keine bereits fest vorgeschriebenen Ausgabefaktoren als „frei“ behandeln.

**Nächster Test.** Nicht den ganzen binären 64er neu durchsuchen. Zuerst ein gegengelesenes fixes Restprofil von ⟨3,2,13⟩ in dieses Schema setzen: G, Q und s explizit ausweisen; falls s=d+1, die tatsächlich erreichbaren binären Außenklassen einmal gemeinsam schneiden. Ein negativer Test sollte als konkrete Teilmenge von Plätzen samt Rangminor oder als leere Liste gemeinsamer Restgeraden ausgebbar sein. Ein positiver Test gibt entweder direkt ein Verfahren oder nennt genau welche Faktorbindungen noch nicht bilanziert sind.

## Anhang: vollständiger kleiner CA-Prüfer (Node.js)

~~~js
'use strict';
const mod = x => (x % 7 + 7) % 7;
const pairs = [];
for (let a=1; a<7; a++)
  for (let b=a+1; b<7; b++) pairs.push((1<<a)|(1<<b));
const per = Array.from({length:7}, () => []), edges = [];
for (let i=0; i<7; i++) for (let j=i+1; j<7; j++)
  for (let k=j+1; k<7; k++) {
    const g = new Uint8Array(15**3);
    for (let a=0; a<15; a++) for (let b=0; b<15; b++)
      for (let c=0; c<15; c++) for (let t=1; t<=6; t++) {
        if ((pairs[a] >> mod(t*(j-k)) & 1) &&
            (pairs[b] >> mod(t*(k-i)) & 1) &&
            (pairs[c] >> mod(t*(i-j)) & 1)) {
          g[225*a+15*b+c] = 1;
          break;
        }
      }
    const id = edges.length;
    per[k].push({i,j,g,id});
    edges.push([7*i+j,7*i+k,7*j+k]);
  }
const coverMask = Array.from({length:49}, () => [0,0]);
edges.forEach((v,t) => v.forEach(e => {
  coverMask[e][Number(t>=32)] |= 1 << (t%32);
}));
function cover(lo,hi,k) {
  if (!(lo || hi)) return true;
  if (!k) return false;
  const t = lo ? 31-Math.clz32(lo & -lo) : 63-Math.clz32(hi & -hi);
  for (const e of edges[t])
    if (cover(lo & ~coverMask[e][0], hi & ~coverMask[e][1], k-1))
      return true;
  return false;
}
const count = Array(8).fill(0), x = [];
function visit(k,lo,hi) {
  count[k]++;
  if (k===7) return;
  for (let a=0; a<15; a++) {
    x[k]=a;
    let l=lo,h=hi;
    for (const {i,j,g,id} of per[k]) if (!g[225*x[i]+15*x[j]+a]) {
      if (id<32) l |= 1<<id; else h |= 1<<(id-32);
    }
    if (cover(l,h,3)) visit(k+1,l,h);
  }
}
visit(0,0,0);
console.log(count);
require('node:assert/strict').deepEqual(count,[1,15,225,3375,50625,441999,216,0]);
~~~

