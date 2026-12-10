1m 15s nachgedacht

### Gegenlese GERADENEINFACH (Fable)

Vorläufiges mathematisches Urteil: Die zentralen Identitäten C1\*, B\*, E\*, L\* sowie die Preisformel P und die Fensteräquivalenz F tragen. In der zusätzlichen asymptotischen Dichotomie D2 liegt allerdings eine logische Lücke, die sich durch eine präzisere Formulierung reparieren lässt.

Das ist ein substanzielles Teilergebnis für Lemma Z: Die offene Frage wird auf ein quantitativ beschriebenes Fenster eingeschränkt. Lemma Z selbst ist weiterhin nicht bewiesen.

### 0\. Lesestand

Repository: `Justus42/covering-arrays-theory`

Branch: `claude/fable-teilperm-global`

Gelesener Commit: [`8882a2b5642c3d273d198f7757d7a3152c7ed5b0`](https://github.com/Justus42/covering-arrays-theory/commit/8882a2b5642c3d273d198f7757d7a3152c7ed5b0?utm_source=chatgpt.com)

Lesebasis gemäß Auftrag, jeweils an diesem Commit:

* `AUFTRAG_CHATGPT_GEGENLESE_GERADENEINFACH.md`

* `claude/R3_TQ_GERADENEINFACH_FABLE.md`

* `AUFTRAG_FABLE_GERADENEINFACH.md`

* `R3_TQ_GEGENLESE_N0_MECHANISMUS_CHATGPT.md`

* `R3_TQ_LEMMA_E_MESSUNG_CHATGPT.md`

Die folgenden Urteile beziehen sich auf lochfreie, geradeneinfache Arrays in Dimension . Die Typbedingung der robusten Klasse wird nicht vorausgesetzt.

### 1\. C1\* – Umrechnung der Typenzahlen

Urteil: bestätigt (B).

Sei die Anzahl leerer Punkte vom Typ auf der Geraden . Setze wie Fable

\\theta(\\ell)=\\sum_{j\\ge3}(j-2)n_j(\\ell).

### Belegte Gerade

Auf einer belegten Geraden ist für jeden leeren Punkt. Durch Geradeneinfachheit entspricht jeder äußere S-Punkt genau einer belegten Querrichtung.

Folglich gilt

\\begin{aligned}
\\lambda(\\kappa)
&=\\sum_{j\\ge2}(j-1)n_j(\\kappa)\\\\
&=\\sum_{j\\ge2}n_j(\\kappa)+\\theta(\\kappa).
\\end{aligned}

Damit unmittelbar

\\sum_{j\\ge2}n_j=\\lambda-\\theta

und wegen der leeren Punkte

\\boxed{n_1=s+\\theta.}

### Leere Gerade

Jede der Flächen durch die Gerade enthält mindestens einen S-Punkt. Die Querrichtungszählung ergibt daher

\\sum_{x\\in\\ell}t(x)=q+1+\\lambda(\\ell).

Subtraktion der Anzahl der Punkte liefert

-n_0+\\sum_{j\\ge2}(j-1)n_j=1+\\lambda.

Somit

\\sum_{j\\ge2}n_j=1+\\lambda+n_0-\\theta

und schließlich

\\boxed{n_1+2n_0=s+\\theta.}

Beide Umrechnungen sind exakt. Die Möglichkeit negativer Spielräume verursacht keinen Fehler, weil nicht mehr selbst als Kardinalität interpretiert wird.

Die globale Dimension bleibt für die Formel auf leeren Geraden wesentlich.

### 2\. B\* – Zellidentität und Bilanz

Urteil: bestätigt (B).

### 2.1 Zellmultiplizität

Ein leerer Punkt vom Typ besitzt genau belegte Richtungsgeraden.

Jedes ungeordnete Paar dieser Geraden bestimmt eine eindeutige Koordinaten-2-Fläche. Die beiden belegenden S-Punkte sind verschieden, weil sich die Geraden ausschließlich in schneiden.

Die Fläche ist damit schwer, und ist eine ihrer leeren Gitterzellen.

Umgekehrt bestimmt jede Gitterzellinzidenz eines leeren Punktes genau zwei seiner belegten Richtungsgeraden.

Es besteht also eine Bijektion. Insbesondere zählt ein Punkt vom Typ genau

\\binom t2

Gitterzellinzidenzen.

Da jede Fläche eine Teilpermutation ist, besitzt eine Fläche der Größe genau leere Gitterzellen. Somit

\\boxed{\\sum_Fm_F(m_F-1)
=\\sum_{x\\notin S}\\binom{t(x)}2.}

### 2.2 Der Sonderfall

Die algebraische Identität lautet

\\binom t2-(t-1)
=\\frac{(t-1)(t-2)}2.

| Typ | Differenz |
| --- | --------- |
| 0   | 1         |
| 1   | 0         |
| 2   | 0         |
| 3   | 1         |
| 4   | 3         |
| 5   | 6         |

Der Wert 1 bei ist korrekt.

Redaktionelle Präzisierung: Fable sollte hier die polynomiale Definition von ausdrücklich nennen. Bei einer rein kombinatorischen Definition des Binomialkoeffizienten wäre der negative obere Index erklärungsbedürftig. Das ist keine mathematische Lücke.

### 2.3 Unabhängige Kontrolle der Bilanz

Schreibe , .

Jeder S-Punkt besitzt wegen Geradeneinfachheit genau leere Nachbarpunkte, gezählt mit Richtungsinzidenzen.

Daher

\\sum_{x\\notin S}t(x)
=(q+2)(q-1)N.

Nach Subtraktion der Anzahl leerer Punkte ergibt sich

\\begin{aligned}
\\sum_{x\\notin S}(t(x)-1)
&=(q+2)(q-1)N-(q^{q+2}-N)\\\\
&=(q-1)B+(q^2+q-1)d.
\\end{aligned}

Die Kombination mit der Zellidentität liefert genau

\\boxed{
\\sum_Fm_F(m_F-1)
=(q-1)B+(q^2+q-1)d+n_0+\\Psi.
}

Damit ist B\\\* vollständig bestätigt.

### 3\. E\*, L\* Schritt 2 und L\*.b

### 3.1 Lemma E\* – Bild der Injektion

Urteil: bestätigt (B).

Die Quelle ist

\\mathcal P=
\\{(x,F):t(x)=1,\\ \\kappa_x\\subset F,\\ m_F\\ge2\\}.

Das Ziel ist

\\mathcal T=
\\{(x,\\ell):t(x)=1,\\ x\\in\\ell,\\
\\ell\\text{ leer},\\ D(\\ell)\\ge1\\}.

Die Abbildung ordnet einem Paar die zweite Richtungsgerade durch in zu.

Da Typ 1 hat, ist diese zweite Gerade leer. Wegen der Schwere von ist sie aktiv.

Die Injektivität folgt aus der eindeutigen Rekonstruktion

F=\\langle\\kappa_x,\\ell\\rangle.

Für jedes Zielpaar gibt es genau zwei Möglichkeiten:

* Die aufgespannte Fläche ist schwer. Dann existiert genau ein Urbild.

* Die aufgespannte Fläche ist ein Singleton. Dann existiert kein Urbild.

Eine leere aufgespannte Fläche ist unmöglich, weil sie den S-Punkt der belegten Geraden enthält.

Damit ist tatsächlich die Kardinalität des Komplements des Bildes, nicht lediglich eine formale Differenz.

\\boxed{
\\sum_{\\kappa\\text{ belegt}}D(\\kappa)n_1(\\kappa)+Y
=\\sum_{\\ell\\text{ leer, aktiv}}n_1(\\ell).
}

Die Injektion benötigt keine globale Typbeschränkung. Der Übergang von der Ungleichung E zur exakten Identität E\\\* ist daher gerechtfertigt.

### 3.2 Satz L\*, Schritt 2

Urteil: bestätigt (B).

Für jede aktive leere Gerade gilt rein algebraisch

s(\\ell)=\\frac{D(\\ell)}2s(\\ell)
+\\left(1-\\frac{D(\\ell)}2\\right)s(\\ell).

Der erste Term zählt jede Inzidenz mit einer schweren Fläche mit Gewicht .

Da jede schwere Teilpermutationsfläche genau leere Geraden enthält, folgt

\\begin{aligned}
C
&=\\frac12\\sum_F
\\sum_{\\substack{\\ell\\subset F\\\\\\ell\\text{ leer}}}
s(\\ell)+\\Theta_D\\\\
&=\\sum_F(q-m_F)\\sigma_F\\\\
&\\quad-\\frac12\\sum_F
\\sum_{\\substack{\\ell\\subset F\\\\\\ell\\text{ leer}}}
\\xi_F(\\ell)+\\Theta_D.
\\end{aligned}

Es fehlt kein Faktor 2.

Analog liefert die belegte Seite

A=\\sum_F2m_F\\sigma_F
-\\sum_F\\sum_{\\kappa\\subset F}\\xi_F(\\kappa),

wobei die innere Summe nur belegte Geraden umfasst.

Einsetzen in E\\\* bestätigt

\\boxed{
L+2\\sum_{\\ell\\text{ leer, aktiv}}n_0(\\ell)+Y
=\\Theta_{\\rm typ}+\\Theta_{\\rm part}+\\Theta_D.
}

Insbesondere dürfen die einzelnen Korrekturterme negative Werte besitzen. Die Herleitung benötigt weder noch nichtnegative Spielräume.

### 3.3 L\*.b – Abschätzung des Typterms

Urteil: bestätigt (B).

Sei ein leerer Punkt vom Typ , und sei eine seiner belegten Geraden.

Jede der anderen belegten Richtungsgeraden spannt mit eine schwere Fläche auf. Diese Flächen sind paarweise verschieden, da ihre zweite Richtung verschieden ist.

Daher

\\boxed{D(\\kappa)\\ge t-1.}

Der positive Beitrag von zu ist höchstens

(t-2)(q+2-t),

denn es gibt leere Richtungsgeraden durch , von denen möglicherweise nicht alle aktiv sind.

Der negative Beitrag hat Betrag mindestens

(t-2)t(t-1).

Zusammen folgt

\\boxed{
\\Theta_{\\rm typ}\\le
\\sum_{x:t(x)\\ge3}(t(x)-2)(q+2-t(x)^2).
}

Damit ist auch Fables bemerkenswerte Beobachtung bestätigt: Hohe Typen können den reinen Typterm verbessern, statt ihn zu verschlechtern. Die eigentliche Schwierigkeit liegt dann in den Strukturkorrekturen und .

### 4\. Satz P, Satz F und Fensteräquivalenz

### 4.1 Preisformel P

Urteil: bestätigt (B).

Setze

J=\\binom{q+2}{2},\\qquad K=q^2+q-1.

Durch Lochfreiheit gilt für jede Orientierung der Flächen

\\sum_F(m_F-1)=Jd,

wobei hier über sämtliche Orientierungen summiert wird.

Aus B\* folgt insbesondere : Wäre , wären alle Flächen Singletons, während die rechte Seite von B\* strikt positiv wäre.

Die Definition von ist somit zulässig. Ebenso gilt .

Nun folgt aus der Zellidentität

\\begin{aligned}
Jd\\,\\widetilde m
&=\\sum_Fm_F(m_F-1)\\\\
&=\\frac12\\sum_{x\\notin S}t(x)(t(x)-1)\\\\
&=\\frac12V\\overline T.
\\end{aligned}

Zusammen mit

V=(q-1)B+Kd+n_0

erhält man die exakte Preisformel

\\boxed{
d\\left(\\frac{2J\\widetilde m}{\\overline T}
-q^2-q+1\\right)
=(q-1)B+n_0.
}

Die Klammer ist wegen und der positiven rechten Seite strikt positiv.

### 4.2 Konstante in P.b

Urteil: bestätigt (B).

Die verlangte Abschätzung folgt aus

\\begin{aligned}
&\\frac{q(q-1)}{(q+1)(q+2)}
-\\left(1-\\frac4q\\right)\\\\\[2mm\]
&=\\frac{10q+8}{q(q+1)(q+2)}>0.
\\end{aligned}

Ferner gilt wegen

\\widetilde m
=\\frac{\\sum_Fm_F(m_F-1)}
{\\sum_F(m_F-1)}
\\le q.

Damit ist die gesamte Abschätzungskette korrekt:

\\begin{aligned}
d
&\\ge\\frac{(q-1)q^q\\overline T}
{(q+1)(q+2)\\widetilde m}\\\\
&\\ge\\left(1-\\frac4q\\right)
\\frac{\\overline T}{\\widetilde m}q^{q-1}\\\\
&\\ge\\left(1-\\frac4q\\right)
\\overline Tq^{q-2}.
\\end{aligned}

Für ist die letzte Schranke lediglich nicht informativ; asymptotisch besteht kein Problem.

Auch die stärkere, explizit von abhängige Schranke P.c trägt:

\\boxed{
d\\ge
\\frac{2((q-1)B+n_0+\\Psi)}
{q^3+q^2+2}.
}

Kleine Präzisierung zu P.a: Die behauptete Monotonie von in bei festem ist als algebraischer Vergleich bei ebenfalls festem richtig. Bei variierendem folgt aus der Preisformel allein keine solche Monotonie zwischen beliebigen Arrays.

### 4.3 Satz F – beide Richtungen

Urteil: bestätigt (B).

### Richtung 1 ⇒ 2

Unter der Annahme

d\\le Cq^{q-2}

folgt aus P.b

\\overline T\\le\\frac{C}{1-4/q}.

Wegen folgt außerdem

\\widetilde m\\ge
\\frac{2(1-4/q)}Cq.

Aus B\\\* und der oberen Schranke für die Flächengröße folgt

n_0+\\Psi\\le qJd=O(q^{q+1}).

Damit sind alle drei Fensterbedingungen bewiesen.

### Richtung 2 ⇒ 1

Gelten umgekehrt

\\overline T\\le T,\\qquad
\\widetilde m\\ge\\varepsilon q,\\qquad
n_0=O(q^{q+1}),

so ist der Nenner der nach aufgelösten Preisformel mindestens

\\frac{\\varepsilon}{T}q(q+1)(q+2)
-q^2-q+1=\\Omega(q^3).

Der Zähler ist .

Daher

d=O(q^{q-2}).

Die Fensteräquivalenz ist vollständig bewiesen:

\\boxed{
d=O(q^{q-2})
\\iff
\\begin{cases}
\\overline T=O(1),\\\\
\\widetilde m=\\Omega(q),\\\\
n_0=O(q^{q+1}).
\\end{cases}
}

### 4.4 Gefundene Lücke: Dichotomie D2

Urteil: lückenhaft, reparierbar.

Genaue Stelle: Prüfling §2.2, Absatz „Dichotomie“, D2:

> Bei T̄ = O(1) ist d = ω(q^) gleichwertig zu m̃ = o(q) oder n₀ = ω(q^).

Diese Aussage folgt in dieser Form nicht aus Satz F.

Das Problem ist ein Quantorenwechsel. Zwei Hindernisse können auf unterschiedlichen Teilfolgen auftreten. Es kann beispielsweise auf einer Teilfolge die normierte Flächengröße gegen null gehen und auf der anderen Teilfolge der normierte Typ-0-Vorrat divergieren.

Dann muss keines der beiden Hindernisse auf der gesamten Folge divergieren.

Das ist zunächst ein logisches Gegenmodell zur Schlussweise, kein konstruiertes Gegenbeispiel aus tatsächlichen Covering Arrays.

Reparaturvorschlag: Bei gilt exakt

\\boxed{
\\frac{d}{q^{q-2}}\\longrightarrow\\infty
\\iff
\\max\\left\\{
\\frac q{\\widetilde m},
\\frac{n_0}{q^{q+1}}
\\right\\}\\longrightarrow\\infty.
}

Beweis: Existiert auf einer unendlichen Teilfolge eine gemeinsame obere Schranke für beide Terme im Maximum, so sind dort sämtliche Bedingungen von Satz F erfüllt. Also bleibt dort beschränkt. Umgekehrt erzwingt jede Teilfolge mit beschränktem nach Satz F die Beschränktheit beider Terme.

Die korrigierte Fassung ist damit direkt bewiesen.

### 4.5 Äquivalenz zu Lemma Z

Urteil: bestätigt (B), unabhängig von der Lücke in D2.

Die Negation von Lemma Z liefert eine Folge mit , auf der beschränkt bleibt. Satz F liefert darauf feste Konstanten für das Fenster.

Umgekehrt würde eine unbeschränkte Folge von Alphabetgrößen mit Arrays innerhalb eines festen Fensters nach Satz F Lemma Z widerlegen.

Damit gilt tatsächlich:

Lemma Z für geradeneinfache Arrays ist äquivalent zur asymptotischen Nichtexistenz von Arrays innerhalb des angegebenen Fensters.

Der zentrale Reduktionssatz bleibt trotz der notwendigen Korrektur von D2 vollständig erhalten.

### 5\. Unabhängige Rechenkontrolle am CA(4250; 5, 7, 5)

Urteil: vollständig bestanden.

Eingelesenes Array:

* Repository: `chrispbsmolen/ca-tools`

* Commit: [`0030f9bd97c2692e8de8254beb92e18f6b20a644`](https://github.com/chrispbsmolen/ca-tools/commit/0030f9bd97c2692e8de8254beb92e18f6b20a644?utm_source=chatgpt.com)

* [Originaldatei CA_4250_5_7_5.txt](https://github.com/chrispbsmolen/ca-tools/blob/0030f9bd97c2692e8de8254beb92e18f6b20a644/table/arrays/CA_4250_5_7_5.txt?utm_source=chatgpt.com)

* Blob: `4f4858081773adae81940662b027aeaf4732611d`

Ein neu geschriebener JavaScript-Prüfer zählt die Größen direkt aus den 4250 Wörtern. Insbesondere wird nicht als Differenz von Quelle und Ziel berechnet, sondern anhand der tatsächlich aufgespannten Singletonflächen.

### 5.1 Lokale Prüfungen

Geprüfte Geraden

### 109.375

0 C1\*-Fehler

Geprüfte Flächen

### 65.625

Alle Teilpermutationen

Gitterzellinzidenzen

### 59.250

0 Multiplizitätsfehler

L\*.b

### 0 Fehler

Alle lokalen D-Schranken erfüllt

### 5.2 Vergleich mit Fable §1.4

| Größe | Direkt gezählt | Fable    | Ergebnis  |
| ----- | -------------- | -------- | --------- |
|       | 68.625         | 68.625   | identisch |
|       | 14.125         | 14.125   | identisch |
|       | −154.375       | −154.375 | identisch |
|       | 178.875        | 178.875  | identisch |
|       | 65.375         | 65.375   | identisch |
|       | 45.125         | 45.125   | identisch |
|       | 21.250         | 21.250   | identisch |
|       | 118500/45125   | ≈ 2,626  | identisch |
|       | 59250/23625    | ≈ 2,508  | identisch |

Sämtliche beauftragten Größen stimmen exakt überein.

### 5.3 Struktur der L\*-Korrekturen

Beiträge zur rechten Seite von L\* bei q = 5

Summe der beiden Strukturterme

244.250

Reiner Typterm

−154.375

Die Messung bestätigt Fables Diagnose für dieses konkrete Array: Nicht der reine Typterm verhindert den alten Satz-L-Widerspruch, sondern die wesentlich größeren Strukturkorrekturen.

Dies ist keine allgemeine Abschätzung dieser Korrekturen.

### 5.4 Exakte Gleichungsprüfungen

E\*:

45\\,125+68\\,625=113\\,750.

L\*:

21\\,250+0+68\\,625
=89\\,875-154\\,375+178\\,875+65\\,375
=89\\,875.

B\*:

59\\,250
=12\\,500+29\\cdot1125+14\\,125.

Satz P:

\\frac{2J\\widetilde m}{\\overline T}
=\\frac{45125}{1125}=\\frac{361}{9}.

Daher

1125\\left(\\frac{361}{9}-29\\right)
=12\\,500.

Der Prüfcode kontrolliert Satz P zusätzlich ohne Gleitkommaarithmetik durch Kreuzmultiplikation. Beide ganzzahligen Seiten sind exakt 740.625.000.

### 6\. Abnahmetabelle

| Stelle                            | Urteil     | Belegart-Vorschlag |
| --------------------------------- | ---------- | ------------------ |
| C1*, belegte Gerade               | Bestätigt  | B                  |
| C1*, leere Gerade                 | Bestätigt  | B                  |
| B*, Zellbijektion                 | Bestätigt  | B                  |
| B*, Typ-0-Korrektur               | Bestätigt  | B                  |
| B*, globale Bilanz                | Bestätigt  | B                  |
| E*, exakte Bildbeschreibung       | Bestätigt  | B                  |
| L*, Schritt 2                     | Bestätigt  | B                  |
| L*.b,                             | Bestätigt  | B                  |
| Satz P                            | Bestätigt  | B                  |
| P.b und P.c                       | Bestätigt  | B                  |
| Satz F, beide Richtungen          | Bestätigt  | B                  |
| Dichotomie D1                     | Bestätigt  | B                  |
| Dichotomie D2                     | Lückenhaft | B nach Reparatur   |
| Äquivalenz Lemma Z ⇔ Fenster leer | Bestätigt  | B                  |
| Rechenkontrolle q=5               | Bestanden  | Messung            |
| Lemma Z selbst                    | Offen      | Offen              |

### 7\. Empfehlung für Claude

Die zentralen Ergebnisse können als B übernommen werden. Vor der Abnahme sollte D2 durch die korrigierte Maximum-Fassung ersetzt und P.a bezüglich präzisiert werden.

Die wesentliche Forschungsleistung ist Satz F. Er reduziert das Problem auf das gemeinsame Auftreten dreier Eigenschaften:

* Beschränkter wertgewichteter mittlerer Typ.

* Linear in wachsende überschussgewichtete Flächengröße.

* Höchstens Punkte vom Typ 0.

Insbesondere reicht es nicht, nur sehr hohe Typen auszuschließen. Auch die Möglichkeit großer Flächen bei moderaten Typen muss behandelt werden.

Der von Fable identifizierte Engpass ist real: Es fehlt eine strukturelle Ungleichung, welche die Flächengrößen mit der Verteilung der inzidenten schweren Flächen koppelt und dadurch die Strukturkorrekturen in L\* kontrolliert.

Kein Gegenbeispiel zu einem zentralen Satz gefunden. Keine weitere Forschungsrichtung verfolgt, kein Solver eingesetzt und keine Repository-Änderung vorgenommen.

### Anhang A – Vollständiger ausgeführter Code

Der folgende JavaScript-Code ist der tatsächlich im Connector-fähigen Rechenwerkzeug ausgeführte Code. Die Ausgabe wurde mit `text()` erzeugt. Es wurde kein lokaler Lauf mit einer nachgebauten Arraydatei vorgenommen.

```javascript
const ref="0030f9bd97c2692e8de8254beb92e18f6b20a644",
      path="table/arrays/CA_4250_5_7_5.txt";

const r=await tools.mcp__GitHub__fetch_file({
 repository_full_name:"chrispbsmolen/ca-tools",
 ref,path
});
const raw=r.result.content;

function check(raw){
 const q=5,n=7,Q=q**n,B=q**(n-2),J=n*(n-1)/2;
 const p=Array.from({length:n},(_,i)=>q**i);
 const digit=(x,i)=>Math.floor(x/p[i])%q, base=(x,i)=>x-digit(x,i)*p[i];
 const key=(x,i)=>i*Q+base(x,i);
 const ok=(v,msg)=>{if(!v)throw Error(msg)};
 const rows=raw.trim().split(/\r?\n/).map(s=>s.trim().split(/\s+/).map(Number));
 ok(rows.every(r=>r.length===n&&r.every(a=>Number.isInteger(a)&&a>=0&&a<q)),"alphabet");
 const S=new Set(rows.map(r=>r.reduce((s,a,i)=>s+a*p[i],0)));
 ok(S.size===rows.length&&S.size===4250,"rows");
 const occ=new Uint8Array(n*Q), D=new Uint8Array(n*Q), lam=new Int16Array(n*Q);
 const lines=[];for(let i=0;i<n;i++)for(let x=0;x<Q;x++)if(digit(x,i)===0)lines.push(key(x,i));
 for(const x of S)for(let i=0;i<n;i++)occ[key(x,i)]++;
 ok(lines.every(k=>occ[k]<=1),"line simplicity");
 const F=[], lookup=Array.from({length:n},()=>Array(n));
 const faceHist=Array(q+1).fill(0);
 let W=0,excess=0,L=0;
 for(let i=0;i<n;i++)for(let j=i+1;j<n;j++){
  const m=new Uint8Array(Q);lookup[i][j]=m;
  for(const x of S)m[base(base(x,i),j)]++;
  for(let x=0;x<Q;x++)if(digit(x,i)===0&&digit(x,j)===0){
   const a=m[x];ok(a>=1&&a<=q,"face size");faceHist[a]++;W+=a*(a-1);excess+=a-1;
   if(a<2)continue;
   const ks=[];for(let u=0;u<q;u++)ks.push(key(x+u*p[j],i),key(x+u*p[i],j));
   ok(ks.reduce((s,k)=>s+occ[k],0)===2*a,"TP");
   for(const k of ks){D[k]++;lam[k]+=a-1;}
   F.push({i,j,x,a,ks});L+=(3*a-q)*(q-2*a+1);
  }
 }
 const types=Array(n+1).fill(0),T=new Int8Array(Q).fill(-1),uniqueDir=new Int8Array(Q).fill(-1);
 const theta=new Int32Array(n*Q),n0=new Uint8Array(n*Q),n1=new Uint8Array(n*Q),hi=new Uint8Array(n*Q);
 let V=0,Psi=0,tw=0,source=0,target=0,Y=0,image=0,lowerFails=0,typBound=0,cellFails=0;
 for(let x=0;x<Q;x++)if(!S.has(x)){
  const dirs=[];for(let i=0;i<n;i++)if(occ[key(x,i)])dirs.push(i);
  const t=dirs.length;T[x]=t;types[t]++;
  if(t>=2){V+=t-1;tw+=t*(t-1);}
  if(t>=3){Psi+=(t-1)*(t-2)/2;typBound+=(t-2)*(n-t*t);for(const i of dirs)lowerFails+=+(D[key(x,i)]<t-1);}
  if(t===1){const i=dirs[0];uniqueDir[x]=i;source+=D[key(x,i)];
   for(let j=0;j<n;j++)if(j!==i&&D[key(x,j)]){
    target++;const a=lookup[Math.min(i,j)][Math.max(i,j)][base(base(x,i),j)];
    if(a===1)Y++;else image++;
   }
  }
  for(let i=0;i<n;i++){const k=key(x,i);theta[k]+=Math.max(0,t-2);n0[k]+=+(t===0);n1[k]+=+(t===1);hi[k]+=+(t>=2);}
 }
 let cellTotal=0;const cellMultiplicity=new Uint8Array(Q);
 for(const {i,j,x,a} of F){
  let count=0;
  for(let u=0;u<q;u++)for(let v=0;v<q;v++){
   const y=x+u*p[i]+v*p[j];
   if(!S.has(y)&&occ[key(y,i)]&&occ[key(y,j)]){count++;cellMultiplicity