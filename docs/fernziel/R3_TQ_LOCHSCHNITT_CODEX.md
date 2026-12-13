# R3/R4 bei t = q – Rekonstruktion aus wenigen Schichten und ein Färbungstest

**Ungeprüft · Belegart C · Codex · 13.12.2026.** Lesestand `main` [c0f9714](https://github.com/Justus42/covering-arrays-theory/commit/c0f9714ee6de2078d8e146823e2a8dcea41444bf) einschließlich PR #378. Eigener Beweisvorschlag zur Gegenlese. **Lemma Z bleibt offen.**

## 1. Ergebnis und Abgrenzung

Bei Überschuss höchstens $Cq^{q-2}$ genügen nach Fixieren einer beliebigen Spalte geeignet gewählte $h$ ihrer Schichten, um die Vereinigung der übrigen bis auf $O_C(q^q/h)$ Punkte zu bestimmen. Als Schätzer dient einfach der Schnitt der $h$ Lochmengen. Das gilt bereits für beliebig langsam wachsendes $h\le q/2$.

Auf diesem Schnitt müssen sich die übrigen Farben so verteilen lassen, dass an vielen **aus den gelesenen Schichten allein** erkennbaren Mehrfachbelegungen im Mittel nur $O_C(q/h)$ Farben in der Nachbarschaft fehlen. Für $h=\lfloor q/2\rfloor$ ist das $O_C(1)$. §5 gibt eine hinreichende, offene Aussage nur über die gelesenen Schichten. Sie verlangt weder die Konstruktion noch die Überprüfung der übrigen kurzen Arrays.

**Lesebasis.** [STATUS](../../STATUS.md), [Übergabe](../UEBERGABE_R3R4_2026-12-13.md), [KV-Synthese](R3_TQ_SYNTHESE_2026-12-11_CLAUDE.md) §§2–12, [KV1](R3_TQ_KRITISCHE_VERKUERZUNG_CHATGPT.md) §1, [Weg 4](claude/R3_TQ_WEG4_FABLE.md) §§1–4 und [Robustheitsbericht #378](claude/R3_TQ_ZT_ROBUST_CLAUDECODE.md) §§1–3, 5.

- Die Fehlfarbensumme aus Weg 4 führt zu K3′. Hall, Gram und Mehrwürfelkapazität scheitern laut Synthese an Identitäten. KV-Q scheitert selbst unter Inklusionsminimalität an der Sternersetzung. Hier wird keine Verbesserung des Paarmoments angesetzt.
- KV1 liefert die **innere** Inklusion in den Lochschnitt. Neu gegenüber dieser Abschätzung ist hier die Kontrolle seiner **falsch positiven** Punkte durch Auswahl der Schichten und die Verwendung desselben Schnitts für eine gemeinsame Färbung.
- Z-T verlangt eine exakte lateinische Hülle. Die Rangresultate der Übergabe setzen Periodizität in einer linearen Hülle voraus. In #378 gelten T und P innerhalb des linearen Quotientenrahmens rangübergreifend, die asymptotische Folgerung aus R bis Rang 6 mit $C_1<2$, in Rang 7 mit weiterer Konstantenbedingung. FL benötigt die spezielle Flat- und Bogenlage für den dortigen Ausschluss. Keines dieser Resultate geht in den Beweis ein.

## 2. Begriffe und notwendige Bedingung

Sei $q\ge4$ ganzzahlig, $k=q+1$, $B=q^q$, $b=B/q$, $W=[q]^k$. Ein kurzes Array $T\subset W$ trifft jede Koordinaten-2-Fläche. Setze

$$
H(T)=\{y:B_1(y)\cap T=\varnothing\},\qquad
D(T)=\{y\notin T:\text{mindestens zwei verschiedene Achsengeraden durch }y\text{ treffen }T\}.
$$

$B_1$ ist der abgeschlossene Hammingball. Zwei Treffer auf derselben Geraden allein zählen für $D$ nicht. Für eine Indexmenge $I$ von $h$ Schichten definiere

$$
A_I=\bigcup_{a\in I}T_a,\qquad U_I=\bigcap_{a\in I}H(T_a),\qquad
Y_I=\left(\bigcup_{a\in I}D(T_a)\right)\setminus A_I .
$$

Für $m=q-h$ und eine Färbung $f:U_I\to[m]$ sei

$$
L_I(f)=\sum_{y\in Y_I}\bigl(m-|f(U_I\cap B_1(y))|\bigr).
$$

Die Zielfunktion zählt fehlende Farben an konkreten Stellen. Sie ist auch für leere Nachbarschaften definiert.

**Satz (notwendige Bedingung).** Fixiere $C>0$. Sei $S\subset[q]^{q+2}$ ein Covering Array der Stärke $q$ mit $|S|=B+d$, $d\le CB/q^2$. Fixiere eine beliebige Spalte und schreibe $T_a$ für ihre Schichten nach Streichen dieser Spalte. Für alle hinreichend großen $q$ (abhängig nur von $C$) und jedes $2\le h\le q/2$ gibt es ein $I$ der Größe $h$ mit folgenden Eigenschaften. Schreibe $J=[q]\setminus I$, $m=|J|$.

$$
\begin{aligned}
|Y_I|&\ge hB/4,\\
|U_I\setminus A_J|&\le 8CB/h, & |A_J\setminus U_I|&\le 3Cb,\\
\bigl||U_I|-mb\bigr|&\le 12CB/h, &
\min_f L_I(f)&\le (1+8C)qB.
\end{aligned}\tag{1}
$$

Es gibt sogar ein unabhängiges $X\subset U_I$ mit $|X|\ge mb-3Cb$ und einer Färbung mit Farben aus $J$, die bereits auf $X$ die letzte Schranke erfüllt. Unabhängig bedeutet Hammingabstand mindestens zwei. In jeder Richtung lassen sich höchstens $2Cb$ der durch $X$ laufenden Geraden **für diese Richtung** streichen, so dass die verbleibenden punktierten Geraden gleicher Farbe paarweise disjunkt sind, auch über verschiedene Richtungen hinweg. Die Verlustschranke gilt schon, wenn nur Treffer über diese verbleibenden Geraden gezählt werden.

**Voraussetzungen.** Bei wiederholten vollständigen Zeilen darf man vorab die Kopien entfernen, da jeder getroffene Projektionswert getroffen bleibt. Für das Minimum genügt daher die Mengenfassung. Alle Schichten bleiben danach unangetastet. Es wird keine Minimalität einer Schicht und keine Geradeneinfachheit von $S$ vorausgesetzt.

## 3. Beweis der Rekonstruktion

Alle $T_a$ sind kurze Arrays, weil die Projektionen mit der fixierten Spalte jede Farbe abdecken. Insbesondere $|T_a|=b+s_a$ mit $s_a\ge0$ und $\sum_a s_a=d$. Die Projektionen **ohne** die Spalte besagen genau, dass $A=A_{[q]}$ jede Achsengerade in $W$ trifft.

Sei $P\subset A$ der Kern aus KV1. Jeder seiner Punkte hat eine einzige Farbe und liegt in jeder Richtung allein auf seiner Geraden in $A$. Für $\delta=|A|-B\in[0,d]$ beträgt die Summe der Geradenüberschüsse pro Richtung $\delta$. Höchstens $2k\delta$ Punkte liegen auf mehrfach getroffenen Geraden, höchstens $d-\delta$ haben mehrere Farben. Daher

$$
|P|\ge B-(2q+1)d,\qquad |S|-|P|\le(2q+2)d\le3Cb. \tag{2}
$$

Für **jede** Wahl von $I$ gilt $X=P\cap A_J\subset U_I$. Die Zahl der Zeilen der Farben aus $J$, die nicht durch $X$ erfasst werden, ist höchstens $3Cb$. Dies liefert $|X|\ge mb-3Cb$ und die Schranke für $A_J\setminus U_I$. Weiter ist $U_I\cap A=U_I\cap A_J$.

### 3.1 Wie man viele beobachtbare Mehrfachbelegungen behält

Wähle für jedes $y\notin A$ auf jeder der $k$ Geraden durch $y$ eine Zeile mit Projektion auf dieser Geraden. Schreibe $n_a(y)$ für die Häufigkeit von Farbe $a$ unter den $k$ gewählten Zeilen und $v(y)$ für die Zahl der darin vorkommenden Farben. Es gilt $\sum_a n_a(y)=q+1$. Weise $y$ einer beliebigen Farbe mit $n_a(y)\ge2$ zu. Dann liegt $y\in D(T_a)$.

Nimm zunächst die $p=\lfloor h/2\rfloor$ Farben mit den größten Anzahlen zugewiesener Punkte. Jede Ergänzung auf $h$ Farben hat

$$
|Y_I|\ge (p/q)(qB-|A|)\ge hB/4
$$

für große $q$, da $p\ge h/3$ und $|A|\le B+d$. Die Wahl dient nur dem Existenzbeweis. Nach Wahl von $I$ ist $Y_I$ ohne die Zuweisung definiert.

### 3.2 Warum die zufällige Ergänzung wenige falsche Löcher lässt

Ergänze um $r=h-p$ gleichverteilt ohne Zurücklegen gezogene Farben aus den übrigen $q-p$. Für $y\notin A$ setze $M(y)=\sum_a\binom{n_a(y)}2$. Wenn bereits eine der $v=v(y)$ Farben gewählt wurde, ist $y\in U_I$ unmöglich. Andernfalls gilt

$$
\Pr(y\in U_I)\le (1-v/q)^r\le \frac{4M(y)}{qr}. \tag{3}
$$

Die erste Schranke folgt durch Vermeiden aller $v$ Farben bei jedem Zug. Sie bleibt gültig, wenn auf den Geraden weitere Farben verfügbar sind. Für die zweite Schranke gibt es zwei Fälle.

- Bei $v\le k/2$ gilt $M\ge(k^2/v-k)/2\ge k^2/(4v)$ nach Cauchy–Schwarz. Nun ist $(1-v/q)^r\le e^{-rv/q}\le q/(rv)$.
- Bei $v>k/2$ gilt $M\ge k-v$. Damit ist $(1-v/q)^r\le (k-v)2^{1-r}/q\le M/(qr)$, da $2^{r-1}\ge r$.

Für ein Richtungspaar und eine Farbe $a$ zählt ein Zusammenstoß nur an einem leeren Gitterpunkt der zugehörigen 2-Fläche $F$. Bei $u=|F\cap T_a|\ge1$ treffen die Punkte höchstens $\min(u,q)$ Geraden jeder Richtung. Die Zahl der leeren Gitterpunkte ist höchstens $\min(u,q)^2-u\le q(u-1)$. Für jede Orientierung summieren sich die $u-1$ zu $s_a$. Somit

$$
\sum_{y\notin A}M(y)\le q\binom{k}{2}d,\qquad
\mathbb E|U_I\setminus A|\le \frac4r\binom{k}{2}d\le 8CB/h .
$$

Wähle eine Ergänzung mit höchstens diesem Fehler. Wegen $U_I\cap A_I=\varnothing$ ist das genau der Fehler außerhalb $A_J$. Aus $|X|\ge mb-3Cb$ und $|A_J|\le mb+d$ folgt auch die Größenabschätzung in (1). Für festes $h=2$ gibt diese Methode nur $O_C(B)$ falsche Punkte. Insbesondere wurde keine Abschätzung $O_C(b)$ für ein Paar bewiesen.

## 4. Beweis der Färbungsbedingung

Färbe $X$ mit seinen wirklichen Farben aus $J$. Für $x\in X$ der Farbe $c$ streiche Richtung $j$, falls eine 2-Fläche durch $x$ mit Richtungen $j,\ell$ noch einen Punkt von $T_c$ trägt. Für festes $j$ gibt es höchstens

$$
2(k-1)\sum_{c\in J}s_c\le 2qd\le 2Cb
$$

Streichungen. Denn für jede Orientierung zählen die $u\ge2$ Punkte einer mehrfach besetzten Fläche höchstens $2(u-1)$.

Eine behaltene punktierte Gerade ist $\ell_j(x)\setminus\{x\}$. Treffen sich zwei solche Geraden gleichfarbiger verschiedener Zentren, so haben die Zentren wegen Unabhängigkeit Abstand genau zwei. Die gemeinsame 2-Fläche hätte die Streichung an beiden Zentren erzwungen. Bei gleichem Zentrum sind die punktierten Geraden verschiedener Richtungen disjunkt. Das beweist die behauptete Disjunktheit.

Zähle jetzt Paare $(y,c)\in W\times J$, die auf keiner behaltenen Geraden der Farbe $c$ liegen. Jede behaltene Gerade deckt $q-1$ verschiedene Paare, ohne Doppelzählung. Die Zahl der fehlenden Paare ist daher höchstens

$$
\begin{aligned}
m q B-(q-1)k(mb-3Cb-2Cb)
&= mb+5C(q^2-1)b\\
&\le (1+8C)qB.
\end{aligned}
$$

Hier gilt $|W|=qB=q^2 b$. Einschränken auf $Y_I$ und beliebiges Weiterfärben von $X$ auf $U_I$ können den Verlust nur verkleinern. Damit ist (1) bewiesen. $\square$

**Geometrische Lesart.** Für $y\in Y_I$ und eine beobachtete Kollision in Richtungen $j,\ell$ liegen auf beiden Geraden keine Punkte von $U_I$. Die benötigten Farben müssen also über die anderen Richtungen kommen. Auf einem Gitter einer festen $j,\ell$-Fläche kann man die über Richtung $s\notin\{j,\ell\}$ behaltenen Farben eintragen. In jeder Gitterzeile und jeder Gitterspalte kommt eine solche Farbe höchstens einmal vor. Zwei Zentren derselben Farbe lägen sonst in einer gemeinsamen $j,s$- oder $\ell,s$-Fläche, entgegen der Streichregel. Auch an einer Zelle kommt über alle $s$ jede Farbe höchstens einmal vor. Diese Aussagen betreffen dieselben Zentren für alle Gitter.

## 5. Erste offene Stelle und vollständige Folgerung

**Hinreichendes Zwischenlemma (offen, Färbung nur auf dem Lochschnitt).** Setze etwa $h=\lceil\sqrt q\rceil$. Für jedes feste $C>0$ betrachte beliebige $h$ kurze Arrays mit $\sum_{a\in I}(|T_a|-b)\le CB/q^2$. Bilde $U_I,Y_I$ wie in §2 und verlange nur

$$
\bigl||U_I|-(q-h)b\bigr|\le 12CB/h,\qquad |Y_I|\ge hB/4 .
$$

Zeige, dass gleichmäßig über solche Familien

$$
\frac{\min_{f:U_I\to[q-h]} L_I(f)}{qB}\longrightarrow\infty . \tag{4}
$$

Das Infimum über eine leere Klasse ist $+\infty$. Alternativ genügt (4) für $h=\lfloor q/2\rfloor$. Dann müsste die mittlere Zahl fehlender Farben auf $Y_I$ unbeschränkt wachsen, da $|Y_I|=\Theta(qB)$.

**Folgerung (bewiesen).** Wäre $\mathrm{CAN}(q,q+2,q)-B\le CB/q^2$ für eine unbeschränkte Folge, lieferte §2 für jedes hinreichend große Folgenglied genau eine zulässige Familie für (4). Die Summe ihrer Überschüsse ist höchstens $d$, da alle übrigen Überschüsse nichtnegativ sind. Der Quotient in (4) wäre höchstens $1+8C$. Widerspruch. Somit ergäbe (4) die verlangte Aussage für jedes feste $C$.

Der Test (4) lässt sogar beliebige Farbklassengrößen zu und prüft keine Flächenabdeckung durch die neuen Farben. Falls diese Lockerung zu weit geht, genügt auch der Ausschluss der stärkeren Struktur aus §2 mit den disjunkten Geraden. Der Beweis kontrolliert die Größe von $U_I$ und liefert die Färbung aus einem hypothetischen vollen Array. Er liefert **keine untere Schranke** für den minimalen Verlust bei gegebenem $U_I,Y_I$. Hier beginnt die offene Aufgabe.

## 6. Gegenprobe zur Lageabhängigkeit

Für jede ungerade Primzahl $q\ge5$ indiziere die $k$ Stellen durch $\mathbb F_q\cup\{\infty\}$. Sei $K$ der Kern der Matrix mit Spalten $(1,t)$ und $(0,1)$ an $\infty$. Je zwei Spalten sind unabhängig, daher trifft $K$ jede 2-Fläche genau einmal und hat Mindestabstand mindestens drei. Die $b$ disjunkten Bälle der Größe $q^2$ füllen $W$.

Verwende die [Sternersetzung](claude/R3_TQ_KVQ_MIN_FABLE.md) am Ursprung,

$$
T=(K\setminus\{0\})\cup\{e_t:t\in\mathbb F_q\}.
$$

Jede 2-Fläche durch null hat eine freie endliche Stelle, also bleibt sie getroffen. Nur im Ball um null können Löcher entstehen. Dort bleiben genau die $\lambda e_\infty$ mit $\lambda\ne0$ ungetroffen. Für $2\le h\le q/2$ wähle $h$ verschiedene Skalare $\lambda$, darunter 0 und 1. Vergleiche die Familien

$$
(T+\lambda e_\infty)_\lambda,\qquad (T+\lambda e_1)_\lambda .
$$

Alle einzelnen Schichten sind isometrisch, der Gesamtüberschuss ist $h(q-1)$, also für jedes feste $C>0$ schließlich unter $CB/q^2$. Links hat $U_I$ Größe $q-h$, rechts ist es leer, da die parallelen Geraden der Löcher verschieden sind. Auch $Y_I$ ändert sich. Der Punkt $e_0+e_1$ sieht in $T$ unter anderem die Treffer $e_0$ und $e_1$ und liegt links in keiner Schicht, da seine erste Syndromkomponente auch nach Abzug von $\lambda e_\infty$ gleich 2 bleibt, während die von $T$ nur 0 oder 1 ist. Rechts gehört er zu $T+e_1$.

Damit sind die Eingabemengen des Tests aus Einzelgrößen oder isometrieinvarianten Einzelmomenten nicht bestimmbar. Die Familien erfüllen die Größenbedingung an $U_I$ aus §5 für wachsendes $h$ nicht. Sie dienen nur der Trennung der Daten und sind keine Gegenbeispiele zu Lemma Z.

## 7. Kleine Kontrollen

Mit Python 3 (Standardbibliothek) im Repo-Wurzelverzeichnis. Die Eingabe für $q=4$ stammt aus der [Gegenlese KV](R3_TQ_GEGENLESE_KV_CHATGPT.md), Block `Q4_HEX`. An allen 36 Kombinationen aus Spalte und Farbenpaar wurde die Disjunktheit in §4 geprüft. Das ist bei diesem kleinen Array nur eine Kontrolle der Konstruktion. Beispielsweise sind für die erste Spalte und die Farben 0 und 1 nur 12 Zentren in $X$, und alle 1128 möglichen Paare auf $Y_I$ fehlen nach Streichung. Die asymptotische Schranke ist hier leer.

Für (3) genügt bei festem $v$ die gleichmäßigste Verteilung der $q+1$ Treffer auf $v$ Farben. Verschiebt man bei einem Unterschied von mindestens zwei einen Treffer von der größeren zur kleineren Klasse, sinkt $M$. Der folgende Test verwendet dieses Minimum.

```python
from itertools import product,combinations
from pathlib import Path
src=Path('docs/fernziel/R3_TQ_GEGENLESE_KV_CHATGPT.md').read_text()
z=bytes.fromhex(src.split("Q4_HEX = '''")[1].split("'''")[0])
S=[p for i,p in enumerate(product(range(4),repeat=6)) if z[i//8]>>(i%8)&1]
q=4
k=q+1
W=list(product(range(q),repeat=k))
def cut(x,j):
    return x[:j]+x[j+1:]
def ball(x):
    return {x[:j]+(v,)+x[j+1:] for j in range(len(x)) for v in range(q)}
BB={x:ball(x) for x in W}
assert len(S)==340
assert all(len({tuple(p[j] for j in J) for p in S})==q**q for J in combinations(range(k+1),q))
vals=[]
for i in range(k+1):
    T=[{cut(p,i) for p in S if p[i]==a} for a in range(q)]
    A=set.union(*T)
    vis={y:{a for a in range(q) if T[a]&BB[y]} for y in W}
    def reps(y,F):
        return sum(any(x[j]!=y[j] for x in BB[y]&F) for j in range(k))>=2
    R={y:{a for a in range(q) if reps(y,T[a])} for y in W}
    assert all(R[y] for y in W if y not in A)
    for C in combinations(range(q),2):
        U={y for y in W if not vis[y].intersection(C)}
        Y={y for y in W if R[y].intersection(C)}-set.union(*(T[a] for a in C))
        D=set(range(q))-set(C)
        V=set.union(*(T[a] for a in D))
        X={x for x in V if len(BB[x]&A)==1 and sum(x in t for t in T)==1}
        assert X<=U
        rays=set()
        deleted=[0]*k
        for x in X:
            a=next(a for a in D if x in T[a])
            for j in range(k):
                if any(t!=x and any(all(x[h]==t[h] for h in range(k) if h not in [j,l]) for l in range(k) if l!=j) for t in T[a]):
                    deleted[j]+=1
                    continue
                for y in BB[x]-{x}:
                    if y[j]!=x[j]:
                        assert (y,a) not in rays
                        rays.add((y,a))
        assert max(deleted)<=2*q*sum(len(T[a])-q**(q-1) for a in D)
        assert len(rays)==(q-1)*(k*len(X)-sum(deleted))
        miss=sum((y,a) not in rays for y in Y for a in D)
        vals.append((len(U),len(U-V),len(V-U),len(Y),len(X),miss))
print(vals[0],len(vals),[(min(c),max(c)) for c in zip(*vals)])
q=5
def e(j):return tuple(int(i==j) for i in range(q+1))
def add(x,y):return tuple((a+b)%q for a,b in zip(x,y))
W=set(product(range(q),repeat=q+1))
T={x for x in W if any(x) and sum(x[:q])%q==0 and (x[q]+sum(i*x[i] for i in range(q)))%q==0}|{e(i) for i in range(q)}
y=add(e(0),e(1))
for j in [q,1]:
    V={add(x,e(j)) for x in T}
    U=W-set().union(*(ball(x) for x in T|V))
    print(len(T),len(U),y not in T|V,len(ball(y)&T))
from math import comb
for q in range(4,101):
    for v in range(1,q+1):
        a,b=divmod(q+1,v)
        M=v*comb(a,2)+a*b
        for r in range(1,q//2+1):
            assert (q-v)**r*q*r<=4*M*q**r
print("PASS")
```

Ausgabe (zuerst der erste Fall, die Fallzahl und die Spannweiten der sechs in `vals` erfassten Größen, dann die beiden Familien aus §6 für $q=5$ und $h=2$)

```text
(20, 0, 148, 564, 12, 1128) 36 [(16, 23), (0, 0), (143, 154), (524, 573), (10, 16), (1045, 1146)]
629 3 True 3
629 0 False 3
PASS
```

**Gegenlese zuerst.** In (3) sind die gewählten Geradentreffer bloß eine Teilmenge der sichtbaren Farben. Dann in §4 prüfen, dass die Streichung je Richtung gezählt wird und die Disjunktheit je Farbe über alle Richtungen gilt.
