Außerhalb der Stufen, ungeprüft, kein Status.

# Lemma Z: Schwere Naben sind keine Mittelpunkte

OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Nur lesend, kein Lean. Lesestand [main, e6a12ef](https://github.com/Justus42/covering-arrays-theory/tree/e6a12ef1874f954244705893cec8ea97003e17c8). „Bewiesen“ in der Tabelle bezeichnet die Herleitung dieses Berichts, keine unabhängige Gegenlese.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| Nr. 252–254 erzeugen an einem Zeugen viele **leichte Querflächen**, nicht viele schwere alte Flächen. Nr. 216 beschränkt Flächengrößen und Überschussmasse, nicht deren Bündelung an Zeilen. | bewiesen / Abgleich der Aussagen | Nr. 252–254 unter (V); Nr. 216 im angegebenen Fenster |
| Schärfere Nabenanzahl: \(\#\mathcal H_t\le (1+o(1))\,CB/(2(\lfloor t\rfloor+1))\), nicht erst mit \(C^2\). Die schwere Inzidenzmasse der Naben folgt daraus nicht. | bewiesen | jedes Ankerpaar, geradeneinfaches Fenster mit \(d\le CQ\) |
| Ein abstraktes Fasersystem erfüllt Richtungsbudgets, Paar- und Matchingzahlen und hat alle schweren Inzidenzen an Zeilen vom Grad \(q\). | bewiesen und gerechnet | Zählmodell für \(C=8\); **kein** Hamming-Array und kein Gegenarray zu Nabenarmut |
| Nach Entfernen von \(D\) Zeilen erzwingt Nr. 283 noch mindestens \((h_*-|D|)_+/2\) disjunkte Konfliktpaare. Für superlineare Naben-Schwelle bleiben insbesondere \((3/8-o(1))q\) gute K2-Schichten mit Konflikten **außerhalb** der entfernten Naben. | bewiesen | tatsächliche Fensterarrays; K2-Zahlen mit festem \(C\) und \(t/q\to\infty\) |
| Nabenreichtum lässt sich ausschließen, wenn die verbleibenden Konfliktrichtungen nach Entfernen hinreichend weniger Naben zusammen ein zu kleines gewichtetes Budget haben. | bewiesen, bedingt | Zusatzannahme (P) in §3; ohne sie bleiben Nabenarmut und der allgemeine nabenreiche Zweig offen |

## 1. Was die vorhandenen Resultate zählen

Schreibe \(B=q^q,\ Q=q^{q-2}\), \(d\le C Q\) mit festem \(C>0\). Für die Schwelle von Nr. 302 wird der **wirkliche** Quotient \(C_S=d/Q\) benutzt. Bei gewähltem Ankerpaar sei eine alte Fläche schwer, wenn \(m_F>(q-4)/C_S\). Sei \(k(y)\) die Anzahl schwerer alter Flächen durch die Zeile \(y\), \(I_h=\sum_y k(y)\), \(\mathcal H_t=\{y:k(y)>t\}\). Die Nabenfrage betrifft die **gewichtete** Masse \(\sum_{\mathcal H_t}k(y)\), nicht die Zahl \(|\mathcal H_t|\).

**Nr. 216.** Ein positiver Anteil des globalen Überschusses liegt auf \(\alpha q\le m_F\le q-c\sqrt q\). Das kann schon mit Flächen um \(q/2\) eintreten, die für Nr. 302 bei einem genügend großen festen \(C_S\) schwer sind. Der Schluss zählt \(\sum(m_F-1)\) über Größenklassen. Er gibt keine Schranke an die Zahl der **einander an derselben belegten Zeile treffenden** solchen Flächen. Außerdem muss man die Schwellen \(\alpha q\) und \((q-4)/C_S\) auseinanderhalten; Nr. 216 identifiziert seine Klasse nicht mit der schweren Klasse von Nr. 302.

**Nr. 252–254.** Die Hypothese (V) enthält zusätzlich zur Fensterannahme unter anderem \(h=o(q), T=o(q), N_1=o(qR)\), die Auswahl \(V\) und ein bestimmtes Tripelsystem. Bei einem Tripel \((F,k,y)\) der Leichte-Ecken-Notiz liegt \(y\) **außerhalb** der gewählten nahezu vollen \(F\parallel ij\), in einer kleinen Parallelschicht \(P\parallel ij\). Die Fläche \(P\) und die beiden Querflächen \(ik,jk\) durch \(y\) haben höchstens \(s=4(h+\lceil\sqrt q\rceil+1)=o(q)\) Zeilen. Das heißt, sie sind für hinreichend großes \(q\) **nicht schwer** im Sinn von Nr. 302, selbst wenn alle beteiligten Richtungen alt sind. Für festes \((P,y)\) bedeuten \(r\) verschiedene Mittelpunkte \(k\):
* \(r\) verschiedene nahezu volle parallele Ausgangsflächen, **keine** enthält \(y\);
* \(2r\) verschiedene kleine Querflächen durch \(y\), denn die Richtungspaare \(ik,jk\) unterscheiden sich mit \(k\).

Damit ist die Untergrenze \(r\gtrsim q/h\) eine Häufung von Mittelpunkten und leichten Querflächen. Sie erzwingt nicht \(k(y)\gtrsim q/h\). Umgekehrt beschränkt sie \(k(y)\) auch nicht nach oben. Nr. 253 verwirft „ein einziger Mittelpunkt an einem Zeugen“ als Tripelstruktur (auch nach wenigen Streichungen), nicht dichte Bündel schwerer alter Flächen. Nr. 254 ersetzt die Wahl von Zeugen durch potentielle Mittelpunkte \(g(P,y)\); die Querflächen bleiben klein. Eine Übertragung zwischen beiden Nabenbegriffen müsste erst einen neuen, Zeilen und Flächen erhaltenden Zusammenhang nachweisen.

**Folge für R′.** Der Vergleich \(\Omega(q^2c/(Ct^2))\) gegen \(\Omega(qc/C)\) wird im Verhältnis um den Faktor der Größenordnung \(q/t^2\) besser, also im Bereich \(t=o(\sqrt q)\). Das ist eine Aussage über den **Parameter** der Matching-Ungleichung, nicht eine aus Nr. 252–254 erzwungene Größenordnung für \(t\). Anzahl und Überschussband der gewonnenen Schichten sind getrennte Vergleiche.

## 2. Schärfere Zählung und warum sie keine Nabenarmut liefert

**Bewiesen.** Setze \(m_*=\lfloor(q-4)/C_S\rfloor+1\), für hinreichend großes \(q\) also \(m_*>1\). Jede schwere Fläche beansprucht \(m_F-1\) Überschusseinheiten und steuert höchstens \(\frac{m_*}{m_*-1}(m_F-1)\) Inzidenzen bei. Über die alten Richtungen gilt folglich
\[
  I_h\le \frac{m_*}{m_*-1}\binom q2 d,\qquad
  |\mathcal H_t|\le \frac{I_h}{\lfloor t\rfloor+1}
  \le (1+O_C(q^{-1}))\,\frac{CB}{2(\lfloor t\rfloor+1)}.
\]
Das verbessert den Faktor \(C^2\) aus dem Umweg über Paargrade in Nr. 302 §3. Eine obere Schranke für \(\sum_{\mathcal H_t}k(y)\) folgt nicht durch Multiplikation mit \(t\): Dort ist \(t\) eine **untere**, keine obere Schwelle.

Der fehlende Schnitt ist konkret messbar. Wegen Geradeneinfachheit teilen zwei verschiedene Koordinaten-2-Flächen höchstens eine **belegte** Zeile. Damit
\[
 \sum_y k(y)^2
   = I_h + 2\sum_{\{F,F'\}\subset\mathcal F_h}|S\cap F\cap F'|.
\]
Ein \(O_C(B)\)-Budget für die rechte Schnittsumme wäre hinreichend für konstante Nabenarmut: Dann ist \(\sum_{\mathcal H_t}k(y)\le \sum_y k(y)^2/(\lfloor t\rfloor+1)\), und für das Ankerpaar aus Satz 2 ist \(I_h\ge(1-4/q)B/2\). Umgekehrt setzt Nabenreichtum bei Schwelle \(t\) mindestens \(\lfloor t\rfloor I_h/4\) solche **schwer–schwer**-Schnitte voraus, weil \(\binom{k}{2}\ge\lfloor t\rfloor k/2\) auf \(\mathcal H_t\). Nr. 216 und Nr. 252–254 schätzen diese Summe nicht ab.

### Kontrollmodell für die Reichweite der Zählungen

**Bewiesen / gerechnet.** Das folgende System besteht aus **abstrakten Projektionsfaser-Partitionen**, nicht aus einem Array. Es benutzt keine linearen Körpermodelle. Es respektiert die Richtungsbudgets je Schicht, Einzelschnitt zweier belegter Fasern verschiedener Orientierungen und die numerischen Matching- und Paargrenzen. Es zeigt, was eine Rechnung aus diesen Daten **allein** nicht ausschließen kann.

Sei \(q\) hinreichend großes Vielfaches von vier, \(m=q/2,\ C_S=8,\ c=2Q/q\). Gib \(4q\) der \(q^2\) Schichten je \(Q+c\) abstrakte Zeilen und den anderen \(Q\); somit \(d=8Q\).
In jeder der \(4q\) Schichten reserviere so viele ganze Kopien des **abstrakten Gitters** \([m]^q\) wie in \(\lfloor3Q/4\rfloor\) Zeilen passen. Die reservierte Zahl ist \((3/4-o(1))Q\), weil \(m^q/Q=q^2/2^q\to0\). Jede der \(q\) Gitterachsen liefert eine Linienpartition in Mengen der Größe \(m\).

Teile die \(\binom q2\) alten Orientierungslabels in \(q\) disjunkte Gruppen möglichst gleicher Größe. Weise die Gitterlinien jeder Achse gleichmäßig den Labels ihrer Achsengruppe zu. Ein Label hat dann höchstens \(\lceil (\#\text{reserviert})/(m\lfloor(q-1)/2\rfloor)\rceil\) schwere Fasern, mit zusammen \((1.5+o(1))Q/q<c\) Überschuss. Fülle pro Label den noch fehlenden Überschuss durch disjunkte Zweierfasern auf den **nichtreservierten** Zeilen auf. Verwende für jedes Label ein anderes Matching einer Turnierpartition der Paare eines geraden Teilsets dieser Zeilen (Kreismethode). Dafür stehen \(\gg q^2\) paarweise kantendisjunkte Matchings mit je \(\gg c\) Kanten zur Verfügung. Alle übrigen Zeilen sind Einzelfasern. Somit hat jede Orientierung jeder Schicht genau \(Q\) Fasern; kein Zeilenpaar wird doppelt gebucht. Außerhalb der \(4q\) Schichten genügen Einzelfasern.

Alle und nur die reservierten Zeilen haben schwere Inzidenzen, je \(q\). Für jedes \(t<q\) liegen also **alle** schweren Inzidenzen an Naben. Gleichzeitig gelten
\[
 I_h=(3-o(1))B,\qquad
 P_h=(3/4-o(1))qB,\qquad
 M\ge(3/2-o(1))qQ .
\]
Hier ist \(P_h\) die schwere Paarzahl, und das Matching erhält man durch Paaren entlang einer einzelnen Gitterachse. Die schwere Überschussmasse ist etwa \(3B\), sitzt auf \(m=q/2\) und damit nicht auf nahezu vollen Flächen. Sowohl die Größenbilanz vom Typ Nr. 216 als auch die Untergrenzen aus Nr. 302 und die Matchingzahlen von Nr. 283/285 passen. Die fehlende Bedingung ist die **gleichzeitige Realisierung** aller Partitionen durch dieselben \(q\) alten und zwei Ankerspalten. Insbesondere stellt dieses System die Tripelbedingungen (V) nicht dar. Es ist kein Gegenbeweis gegen Nabenarmut echter Fensterarrays.

## 3. Was der nabenreiche Fall nach Entfernen der Naben noch leisten muss

**Bewiesen aus Nr. 283.** Setze
\[
 h_*=\frac{(q-1)B-2q^2d}{q^2-1}
      =\frac B{q+1}-\frac{2q^2}{q^2-1}d .
\]
Für **jede** Zeilenmenge \(D\subseteq S\) hat der Konfliktgraph auf \(S\setminus D\), schichtweise nach Ankerlabels, ein Matching der Größe mindestens
\[
       \tfrac12(h_*-|D|)_+ . \tag{P0}
\]
Wähle zuerst genau einen Vertreter je altem Wort (die Projektion auf die \(q\) alten Spalten ist voll). Entferne aus diesen Vertretern \(D\) und die Endpunkte eines maximalen Matchings des verbleibenden Graphen. Der Rest erfüllt genau die Teilkernbedingung in Nr. 283, also müssen mindestens \(h_*\) Vertreter verschwunden sein. Es geht nicht darum, den gesamten Rest als Hammingcode über allen \(q+2\) Spalten zu interpretieren.

**Bewiesene Folgerung.** Wähle \(D=\mathcal H_t\). Für \(t/q\to\infty\) ist \(|D|=o(qQ)\), also bleibt nach Entfernen der Naben ein Matching von Größe \((1/2-o(1))qQ\). Das ist unabhängig davon, welcher Anteil schwerer Inzidenzen an diesen Naben saß. Für \(t=a q\) mit festem \(a>C/2\) bleibt mindestens \((\frac12-\frac{C}{4a}-o(1))qQ\). Bei lediglich festem \(t\) folgt aus der vorliegenden Nabenanzahl keine kleine Entfernung auf der Skala \(qQ\).

**Bewiesen: K2 bleibt außerhalb der sehr hohen Naben erhalten.** Bei \(t/q\to\infty\) bezeichne \(M'_\lambda\) das verbleibende Matching je Schicht. Die obere Buchungsgrenze \(M'_\lambda\le\binom q2 c_\lambda\) mit dem **ursprünglichen** Überschuss bleibt nach Entfernen von Zeilen richtig. Die Schichten mit \(c_\lambda>4CQ/q\) kosten zusammen höchstens \(qQ/8+d/2\) Matchings, die mit \(M'_\lambda<qc_\lambda/(8C)\) höchstens \(qQ/8\), und jene mit \(c_\lambda<Q/(8q^3)\) höchstens \(qQ/16\). Somit bleiben \((3/16-o(1))qQ\) Paare in mindestens \((3/8-o(1))q\) Schichten, da in den verbliebenen Schichten \(M'_\lambda\le (1/2+o(1))Q\). Diese Schichten erfüllen die K2-Grenzen, und ihre Zeugen sind keine entfernten Naben.

**Bewiesen mit Zusatzannahme (P).** Für das verbleibende Array nach Entfernung von \(\mathcal H_t\), sei \(s_\lambda\) die Anzahl alter Orientierungen mit mindestens einem verbleibenden Konflikt in der Schicht. Falls
\[
  |\mathcal H_t|+2\sum_\lambda s_\lambda c_\lambda < h_* , \tag{P}
\]
gibt es kein Fensterarray mit diesen Daten. Jedes verbleibende Matching lässt sich auf seine Orientierungen buchen; je Orientierung höchstens \(c_\lambda\) Paare, auch wenn die Faser nach Entfernung nicht mehr vollständig gedeckt ist. Das widerspricht (P0). Insbesondere genügen \(t/q\to\infty\) und \(\sum s_\lambda c_\lambda=o(qQ)\); eine einfache stärkere geometrische Annahme wäre, dass nach Entfernen der hohen Naben nur \(o(q)\) verschiedene Konfliktrichtungen je Schicht vorkommen. Eine Variante: Sind die verbleibenden **schweren** Inzidenzen \(o(qQ)\), so muss ein Matching aus (P0) fast vollständig auf ursprünglich leichten Flächen liegen; für einen Ausschluss braucht man dann nur noch ein kleines Budget für die verbleibenden leichten Richtungen.

**Abbruchstelle.** Aus Nr. 216 oder 252–254 folgt weder das schwer–schwer-Schnittbudget in §2 noch (P). Die erste offene Route muss **schwere Flächen am selben belegten Punkt** kontrollieren, nicht nur Parallel- oder Mittelpunktszählungen. Die zweite muss zeigen, dass Konflikte unter **nicht** entfernten Zeilen nicht auf genügend Richtungen verteilt sind. Die Naben-Dichotomie ist damit präzisiert, aber nicht geschlossen.

Quellen: [Nr. 302 §§2–4](https://github.com/Justus42/covering-arrays-theory/blob/e6a12ef1874f954244705893cec8ea97003e17c8/docs/fernziel/claude/R3_TQ_NABEN_DICHOTOMIE_FABLE.md), [Nachtrag 106](https://github.com/Justus42/covering-arrays-theory/blob/e6a12ef1874f954244705893cec8ea97003e17c8/docs/fernziel/R3_TQ_ABNAHME_2_CLAUDE.md), [Nr. 216 §4](https://github.com/Justus42/covering-arrays-theory/blob/e6a12ef1874f954244705893cec8ea97003e17c8/docs/fernziel/R3_TQ_UEBER_KLASSE_A_ASTRA.md), [Nr. 252–254 §§1–3](https://github.com/Justus42/covering-arrays-theory/blob/e6a12ef1874f954244705893cec8ea97003e17c8/docs/fernziel/R3_TQ_LEICHTE_ECKEN_ASTRA.md) mit [Opus-Gegenlesung](https://github.com/Justus42/covering-arrays-theory/blob/e6a12ef1874f954244705893cec8ea97003e17c8/docs/fernziel/R3_TQ_GEGENLESE_LEICHTE_ECKEN_OPUS.md), [Nr. 283 §2](https://github.com/Justus42/covering-arrays-theory/blob/e6a12ef1874f954244705893cec8ea97003e17c8/docs/fernziel/R3_TQ_STREIFEN_OHNE_SOLLPARTITION_DOT.md) und [Nr. 285 §1](https://github.com/Justus42/covering-arrays-theory/blob/e6a12ef1874f954244705893cec8ea97003e17c8/docs/fernziel/R3_TQ_KONFLIKTPAARE_PHANTOM_DOT.md).

## Anhang: ausgeführter Python-Prüfer des abstrakten Zählmodells

Der Prüfer expandiert die riesigen Gitter nicht. Er rechnet die ganzzahligen Faserbudgets, die Kapazität der Turnierfüllung sowie die Paar- und Matchingzahlen für \(q=24,32,64\) nach. Keine dieser Rechnungen prüft eine Array-Realisierung.

```python
from math import comb
from fractions import Fraction

def audit(q):
    assert q >= 24 and q % 4 == 0
    Q = q**(q-2)
    B = q*q*Q
    C = 8
    d = C*Q
    c = 2*Q//q
    labels = 4*q
    assert labels <= q*q and labels*c == d
    A = comb(q,2)
    # q abstract axes, q/2 groups of q/2 labels, q/2 of q/2-1 labels.
    group_sizes = [q//2]*(q//2)+[q//2-1]*(q//2)
    assert sum(group_sizes)==A
    m=q//2
    grids=(3*Q//4)//m**q
    H_l=grids*m**q
    assert grids>0
    L_l=Q+c-H_l
    assert L_l//2>=c and 2*(L_l//2)-1>=A
    # Lines in each abstract orientation group are assigned as evenly as possible.
    heavy_l = 0
    for b in group_sizes:
        s,r=divmod(H_l//m,b)
        assert s*(m-1)<=c and (r==0 or (s+1)*(m-1)<=c)
        fill=r*(c-(s+1)*(m-1))+(b-r)*(c-s*(m-1))
        assert fill+(s*b+r)*(m-1)==b*c
        heavy_l+=s*b+r
    mid=Fraction(q-4,C)
    assert 2<mid<m<=q
    I_h=labels*heavy_l*m
    E_h=labels*heavy_l*(m-1)
    n2=labels*(heavy_l*comb(m,2)+A*c-heavy_l*(m-1))
    M=labels*H_l//2 # explicit matching along any one abstract axis
    h_star=Fraction((q-1)*B-2*q*q*d,q*q-1)
    assert I_h>=Fraction(q-4,2*q)*B
    assert n2>=Fraction((q-4)*(q-1),2*q)*B
    assert 2*n2<=q*A*d
    assert M>=h_star/2
    assert M<=labels*(Q+c)//2
    assert M//labels >= Fraction(q*c,8*C)
    assert E_h>=Fraction(7,10)*A*d
    assert labels*H_l==I_h//q # all the heavy incidences are at degree q.
    return (q, float(Fraction(I_h,B)), float(Fraction(M,q*Q)),
            float(Fraction(E_h,A*d)))
print("(q, I_h/B, explicit matching/(qQ), heavy excess/(binom(q,2)*d))")
for q in (24,32,64):
    print(audit(q))
```
