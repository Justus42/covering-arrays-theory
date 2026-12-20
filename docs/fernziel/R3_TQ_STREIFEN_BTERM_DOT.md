Außerhalb der Stufen, ungeprüft, kein Status.

# Lemma Z: Was der Streifen für Astras B-Term erzwingt

OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Nur lesend, kein Lean. „Bewiesen“ in der Tabelle bezeichnet die Herleitung in dieser Notiz, keine unabhängige Gegenlese und keinen Registerstatus.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| Vollständiger 4er-Streifen mit 108 Zeilen: In **jeder** seiner vier Schichten ist \(\min_{E,a,b} B=2=(2/11)c\). Kein Sternpaar ist gemeinsam exakt machbar. | bewiesen und gerechnet | \(q=4\), ein echter Streifen der Stärke 3 auf fünf Spalten; kein vollständiges Array auf sechs Spalten, keine asymptotische Familie |
| Bei isolierten defekten Zellen erzwingt der Streifen dieselben Fehlwertmengen in allen alten Richtungen. Der optimale B-Term bei einem Vertreter je Zelle und Schicht zerfällt exakt in unabhängige Zellkosten. | bewiesen | alphabetfrei, beliebiges \(q\ge4\), Isolationshypothese in §2 |
| \(B=o(c)\) und \(\sum p_{ij}=o(qc)\) folgen bei wenigen nicht gemeinsam reparierbaren Zellen und wenigen diagonal verschiedenen Löschzeilen. Insbesondere genügen eine wiederholungsfreie Fläche pro defekter Zelle und höchstens eine Löschzeile pro Zelle. | bewiesen | bedingt, §2; nicht aus dem Fenster allein hergeleitet |

**Kurzbefund.** Streifenkopplung allein macht die gemeinsame Vertreterwahl **nicht exakt**: Der 4er ist ein Gegenbeispiel, und zwar auch bei frei gewähltem \(E,a,b\). Was offen bleibt, ist die verlangte **asymptotische** Aussage im ganzen Fenster. Der Streifen erzwingt unter einer klaren Isolationsbedingung übereinstimmende Sollwerte je Spalte. Er erzwingt aber nicht schon dadurch eine Zeile, die beide Sollwerte zugleich trägt.

## 1. Vollständiger Streifen mit einem unvermeidbaren B-Term

Wir fixieren einen äußeren Anker und schreiben den Streifen auf fünf Spalten \((a,b,i,j,v)\). Das Alphabet ist \(\{0,1,2,3\}\). Wir verwenden eine kleine abstrakte Tabelle \((t,v,A(t,v),D(t,v))\), deren sechs Zweispaltenprojektionen bijektiv sind. Die Tabellenzeilen für \(A,D\) sind im Prüfer ausgeschrieben; die Konstruktion arbeitet nur mit ihren Bijektivitäten, nicht mit Gleichungen über einem Körper. Zusätzlich sei \(t=L(i,j)\) irgendein lateinisches Quadrat mit \(L(0,0)=0\).

* In jeder der 15 Zellen \((i,j)\ne(0,0)\) steht je Label \(v\) genau die Zeile mit \((a,b)=(A(t,v),D(t,v))\).
* In der Zelle \((0,0)\) stehen je Label \(v\) die zwölf Paare \((A(r,v),D(s,v))\) mit \(r\ne s\). Kein zum selben Parameter gehörendes Paar steht dort.

**Bewiesen: alle zehn Dreispaltenprojektionen sind vollständig.** Wer beide Zellenkoordinaten behält, sieht an jeder Zelle alle Symbole von \(a,b,v\) einzeln. Wer eine Zellenkoordinate behält und außerdem \(v\) und eine von \(a,b\), bekommt für jede feste Zellenkoordinate alle vier Parameter, außer gegebenenfalls den Wert 0 in der Ausnahmestelle; dort sind alle Einzelwerte vorhanden. Wer eine Zellenkoordinate zusammen mit \(a,b\) behält, sieht ebenfalls alle Paare: Fehlte im regulären Teil ein Paar aus \(t=0\) mit Label \(v_0\), ist dasselbe Paar für jedes andere Label ein Paar mit \(r\ne s\), weil die Tabelle \((A,D)\) bijektiv ist. Wer schließlich \(a,b,v\) behält, bekommt bei festem \(v\) alle vier gleichparametrigen Paare aus den regulären Zellen (auch \(t=0\) kommt außerhalb der Ecke vor), und die anderen zwölf in der Ecke. Insgesamt \(15\cdot4+48=108=64+44\) Zeilen.

**Bewiesen: jede Schicht hat für jede Wahl \(B\ge2\).** Festes \(v\) ergibt \(Q=16\), \(c=11\). Ein Kern hat 16 Zeilen. Astra prüft für eine Partition der vier alten Spalten in zwei Paare genau die vier Kreuzprojektionen, gleichgültig ob man ihre Spalten behält oder die komplementären Paare streicht.

1. Bei der Partition \(\{a,b\}\mid\{i,j\}\) würde \(B=0\) alle 15 regulären Zeilen erzwingen: Etwa in jeder Zeile \(i\ne0\) müssen alle vier \(a\)-Werte zusammen mit \(i\) vorkommen; es gibt genau vier Zeilen. Dasselbe für \(j\ne0\). Die eine verbleibende Kernzeile müsste gleichzeitig \(a=A(0,v)\) und \(b=D(0,v)\) haben. Sie fehlt.
2. Bei den beiden anderen Partitionen gehören \((i,j)\) und \((a,b)\) zu den getesteten Projektionen. Exaktheit der ersten selektiert genau einen Vertreter jeder Zelle. Die 15 regulären Vertreter liefern insgesamt nur vier verschiedene \((a,b)\)-Paare, dazu kommt höchstens eines aus der Ecke. Exaktheit der zweiten ist unmöglich.
3. \(B=1\) geht bei keiner Partition: Die drei exakten Kreuzprojektionen erzwingen die beiden Einzelmarginalen der vierten. Eine Abweichungsmatrix mit Zeilen- und Spaltensummen null kann nicht genau ein Loch haben. Ein einziges Loch würde wegen der festen Gesamtgröße genau einem Überschusseintrag gegenüberstehen; die beiden müssten zugleich dieselbe Zeile und dieselbe Spalte haben. \(B=2\) erreicht man in Partition 1 durch einen Vertreter in der Ecke, der genau einen der beiden Sollwerte trifft.

Die zwölf Zeilen der Ecke bei festem \(v\) sind im Konfliktgraphen eine Clique, also \(M\ge6\). Wenn man die numerischen Schichtfilter mit \(C=44/16=11/4\) ansetzt, sind \(M\ge q c/(8C)=2\) und das K2-Größenfenster erfüllt, ebenso das Budget für **diesen** Streifen. Man kann daraus keine Aussage über die global erzwungenen guten Schichten einer hypothetischen asymptotischen Folge ableiten. Das Beispiel prüft nur die Konsequenz aus einem echten Streifen, nicht die Verträglichkeit mit einer zweiten, senkrechten Streifenfamilie.

## 2. Zwei Richtungen erzwingen dieselben Fehlwerte, nicht dieselbe Zeile

**Definition.** Im festen Streifen mit Label \(v\), wähle alte Spalten \(a,b\) und schreibe \(y\) für das Wort auf den übrigen \(q-2\) alten Spalten \(U\). Jede Zelle \(y\) hat für jedes \(v\) mindestens eine Zeile (Projektion mit weggelassenem \(ab\)). Eine Zelle ist **defekt**, wenn sie über alle Labels mehr als \(q\) Zeilen hat. Eine saubere Zelle hat genau eine pro Label. Zusatzannahme für diesen Abschnitt: Die defekten \(y\) haben untereinander Hamming-Abstand mindestens drei. Insbesondere enthält jede Koordinaten-2-Fläche durch eine defekte Zelle keine weitere defekte Zelle.

Fixiere ein Label \(v\). In Zelle \(y\) gibt es \(1+k_y\) Zeilen, \(\sum_y k_y=c\). Wir wählen je Zelle eine als Vertreter, also eine zulässige Löschmenge \(E\) mit genau \(c\) Zeilen. Das ist eine Teilklasse der möglichen Vertreterwahlen, keine Behauptung über den allgemeinen Minimierer.

**Bewiesen: gemeinsame Fehlwertmengen.** Für eine defekte Zelle \(y\) und Richtung \(i\in U\) betrachte auf der punktierten \(i\)-Geraden durch \(y\) die Multimenge der \(a\)-Werte der jeweils eindeutigen Zeile mit Label \(v\). Vergleiche Richtungen \(i\ne j\) in der gemeinsamen \(ij\)-Fläche. Jede parallele \(i\)-Gerade außer der durch \(y\) ist sauber. Auf ihr kommt bei festem \(v\) jeder \(a\)-Wert genau einmal vor: Die volle Projektion mit weggelassenem \(i,b\) verlangt alle \(q\) Werte, und es stehen genau \(q\) Zeilen zur Verfügung. Dasselbe gilt in Richtung \(j\). Zieht man von der Multimenge der \(a\)-Werte der ganzen punktierten Fläche jeweils die \(q-1\) kompletten Geraden ab, erhält man **dieselbe** Multimenge für beide punktierten Geraden durch \(y\). Analog für \(b\). Die gemeinsamen Mengen der gar nicht vertretenen Werte nenne ich \(D_a(y,v),D_b(y,v)\). Sie müssen nicht einzeln sein.

**Bewiesen: exakte Formel.** Die Wahl der Zeile \(r_y\) mit Label \(v\) in \(y\) kostet in jeder \(i\)-Richtung genau
\[
 |D_a(y,v)|+|D_b(y,v)|
 -{\bf1}_{a(r_y)\in D_a(y,v)}-{\bf1}_{b(r_y)\in D_b(y,v)} .
\]
Geraden ohne defekte Zelle kosten nichts, und keine Gerade durchläuft zwei defekte Zellen. Deshalb ist \(B\) genau \(q-2\) mal die Summe dieser Kosten über die defekten Zellen. Insbesondere erhält man das Minimum innerhalb der zellweisen Auswahl durch unabhängige Maximierung der zwei Indikatoren. Bei \(k_y=0\) ist die Kostenfunktion null, auch wenn \(y\) wegen anderer Labels defekt ist. Bei beliebigem \(k_y\) sind die Kosten höchstens \(2k_y\): Die originalen \(1+k_y\) Zeilen treffen alle fehlenden Werte beider Spalten, und nur \(k_y\) werden entfernt.

**Bewiesen: eine Zelle wird exakt repariert, wenn eine einzige saubere Außenfläche die Paarwahl festlegt.** Angenommen, für eine \(ij\)-Fläche durch \(y\) sind die \(q^2-1\) Paare \((a,b)\) in den anderen Zellen bei diesem Label paarweise verschieden. Dann fehlt genau ein Paar \((a_*,b_*)\). In den vollständigen \(i\)-Geraden dieser Fläche ist jeder \(a\)-Wert und jeder \(b\)-Wert genau \(q-1\)-mal vertreten. Der Vergleich mit den Marginalen der \(q^2-1\) verschiedenen Paare zeigt daher \(D_a=\{a_*\}\) und \(D_b=\{b_*\}\). Die volle Projektion mit weggelassenem \(i,j\) verlangt die fehlende Paarzeile bei diesem Label; sie kann nur in \(y\) stehen. Wähle sie. Die gemeinsame Multimengenrechnung macht diese Wahl in allen Richtungen gleichzeitig korrekt. Verlangt wird also keine globale Sollpartition und nicht die Fehlerfreiheit aller Flächen.

**Bewiesen: der zweite Astra-Term ist dann separat buchbar.** Setze \(w_y\) gleich der Zahl gelöschter Zeilen in \(y\), die eine zweite dort gelöschte Zeile mit **beiden** \(a\)- und \(b\)-Werten verschieden haben. Für \(\{i,j\}\subset U\) können die von Astra gezählten Paare nur aus derselben Zelle kommen: Zwei verschiedene Löschzellen unterscheiden sich in mindestens drei Koordinaten von \(U\), und zwei Streichungen machen sie nicht gleich. Innerhalb der Zelle gehen keine verschiedenen gelöschten Zeilen in derselben Projektion auf. Somit gilt exakt
\[
 \sum_{\{i,j\}\subset U}p_{ij}=\binom{q-2}{2}\sum_y w_y .
\]
Bei \(k_y\le1\) ist das null. Allgemeiner genügt es, dass \(\sum_y w_y=o(c/q)\). Nenne \(C_{\rm schlecht}\) die Überschussmasse \(\sum k_y\) der Zellen ohne wiederholungsfreie Außenfläche für dieses Label. Dann gilt mit der angegebenen Auswahl \(B\le 2(q-2)C_{\rm schlecht}\). Somit reichen \(C_{\rm schlecht}=o(c/q)\) und \(\sum w_y=o(c/q)\) gemeinsam. Nach Astra (4) wäre eine solche **gute** Schicht für \(q\) groß mit \(M\ge qc/(8C)\) unvereinbar.

## 3. Abbruch: wo die allgemeine Kopplungsabschätzung fehlt

Das Fenster \(\sum c_\lambda\le C Q\) begrenzt nur die **Masse** der defekten Zellen. Für feste \(a,b\) zerlegt sich jedes Streifenbudget exakt in die Summe der Zellüberschüsse, aber daraus folgt weder ihre Isolierung noch die Existenz einer wiederholungsfreien Außenfläche bei den massetragenden Labels. Bei benachbarten defekten Zellen kann man die Richtungsmultimengen oben nicht mehr durch Abziehen vollständiger Geraden identifizieren. Selbst bei isolierten Zellen kann jede Fläche einen wiederholten Paarwert tragen und der gemeinsame Sollwert fehlt als Zeile: Genau das zeigt der vollständige 4er-Streifen. Ein Blick nur auf die zwei Einzelmarginalen schließt diese Lücke also nicht.

Der präzise nächste Prüfpunkt wäre ein **gekoppeltes Massendefizit** über beide Ankerfamilien: Eine hinreichende Brücke wäre, für mindestens eine der K2-guten Schichten nach Wahl von \(a,b\) die Masse der Zellen mit konkurrierenden Nachbarn oder fehlender gemeinsamer Paarzeile auf \(o(c/q)\) zu drücken und zugleich die gelöschten Diagonalpaare zu kontrollieren; alternativ könnte man direkt günstige gemeinsame Zellentscheidungen herleiten. Kein solcher allgemeiner Schluss, kein asymptotischer Gegenzeuge und kein Nachweis von Lemma Z in dieser Notiz.

Quellen (Lesestand [main, f49e7f3](https://github.com/Justus42/covering-arrays-theory/tree/f49e7f3de08a4dd20602d1dad88f5ed01f01ee3f)): [Nr. 283/284, §§2–3](https://github.com/Justus42/covering-arrays-theory/blob/f49e7f3de08a4dd20602d1dad88f5ed01f01ee3f/docs/fernziel/R3_TQ_STREIFEN_OHNE_SOLLPARTITION_DOT.md), [Nr. 285, §1](https://github.com/Justus42/covering-arrays-theory/blob/f49e7f3de08a4dd20602d1dad88f5ed01f01ee3f/docs/fernziel/R3_TQ_KONFLIKTPAARE_PHANTOM_DOT.md), [Gegenlesung K2](https://github.com/Justus42/covering-arrays-theory/blob/f49e7f3de08a4dd20602d1dad88f5ed01f01ee3f/docs/fernziel/R3_TQ_GEGENLESE_266_297_GEMINI.md), [Nr. 299, §§4,6](https://github.com/Justus42/covering-arrays-theory/blob/f49e7f3de08a4dd20602d1dad88f5ed01f01ee3f/docs/fernziel/R3_TQ_SCHICHTSTABILITAET_ASTRA.md).

## Anhang: ausgeführter Python-Prüfer

Die exakte Suche prüft für alle vier Labels und alle sechs Spaltenpaare, ob \(B=0\) erreichbar ist. \(B\ne1\) ist die oben hergeleitete Marginalregel; \(B=2\) wird durch die Eckauswahl erreicht und im Skript nachgerechnet.


```python
from itertools import product, combinations

q=4
V=range(q)

# A table of 16 quadruples (t,v,A,B) with each two-column projection exact.
A=((0,1,2,3),(1,0,3,2),(2,3,0,1),(3,2,1,0))
B=((0,2,3,1),(1,3,2,0),(2,0,1,3),(3,1,0,2))
base=[(t,v,A[t][v],B[t][v]) for t,v in product(V,repeat=2)]
def proj(x,I):
    return tuple(x[i] for i in I)
for I in combinations(range(4),2):
    assert len({proj(x,I) for x in base})==q*q

# Tuple order: old a,b,i,j, then strip label v. Cyclic Latin parameter grid.
S=set()
for i,j in product(V,repeat=2):
    t=(i+j)%q
    for v in V:
        opts=([(A[t][v],B[t][v])] if (i,j)!=(0,0) else
              [(A[r][v],B[s][v]) for r,s in product(V,repeat=2) if r!=s])
        S.update((a,b,i,j,v) for a,b in opts)
for I in combinations(range(5),3):
    assert len({proj(x,I) for x in S})==q**3

for v in V:
    D=sorted([x[:4] for x in S if x[-1]==v])
    clean=[x for x in D if x[2:]!=(0,0)]
    opt=[x for x in D if x[2:]==(0,0)]
    vals=[]
    for row in opt:
        T=clean+[row]
        vals.append(sum(q*q-len({proj(x,I) for x in T})
                        for I in [(0,2),(0,3),(1,2),(1,3)]))
    assert len(D)==27 and set(vals)=={2,4}
    # Unrestricted E for each (a,b) choice: can all four cross projections be exact?
    # Exact when 16 selected rows cover each of 64 features exactly once.
    def exact(ab):
        U=set(V)-set(ab)
        cross=sorted({tuple(sorted((i,j))) for i in ab for j in U})
        masks=[sum(1<<(16*k+4*row[i]+row[j]) for k,(i,j) in enumerate(cross)) for row in D]
        full=(1<<64)-1
        bybit=[[m for m in masks if 1<<b & m] for b in range(64)]
        def visit(covered):
            if covered==full: return True
            opts=min(([m for m in bybit[b] if not m & covered]
                       for b in range(64) if not (covered>>b)&1),key=len)
            return any(visit(covered | m) for m in opts)
        return visit(0)
    zeros=[ab for ab in combinations(V,2) if exact(ab)]
    print(v, len(D), min(vals),max(vals),zeros)
print("rows in full strip",len(S))
```
