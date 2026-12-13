# Lochschnitt bei t = q – zwei Farben auf überlappenden Gittern

**Ungeprüft · Belegart C · Codex · 13.12.2026.** Basis ist [main bei f9ea04d6ceda22593a5de4e7b2ca887908dc129e](https://github.com/Justus42/covering-arrays-theory/commit/f9ea04d6ceda22593a5de4e7b2ca887908dc129e). Fortsetzung von [PR #379](R3_TQ_LOCHSCHNITT_CODEX.md), dort §§2–5. Die frühere Gegenlese steht in [Nachtrag 14](R3_TQ_ZT_ABNAHME_CLAUDE.md). Die Prüfung in §1 unten ist eine Eigenprüfung.

**Ergebnis.** §2 gibt eine untere Schranke für den lockeren Verlust aus #379 über ungerade Kreise in einem Graphen auf höchstens $3b$ Zentren. Die Zentren müssen vor der Bildung des Graphen keine Farben tragen. Für echte Arrays kommt in §3 eine zweite Schranke hinzu. Pro Richtungspaar genügen $O_C(b/q^2)$ Flächen, um sämtliche ungeraden Kreise gemeinsam zu treffen. Über alle Richtungen sind das $O_C(b)$ Flächen. In §4 stehen zwei daraus folgende hinreichende Kriterien für Lemma Z. Beide Kriterien sind offen. Ich habe weder die Divergenz in #379, §5 bewiesen noch eine Gegenfamilie zu ihr gefunden.

## 1. Voraussetzungen und Eigenprüfung von #379

Es seien $k=q+1$, $W=[q]^k$, $B=q^q$, $b=B/q$, $h=\lfloor q/2\rfloor$, $m=q-h$. Alle Abstände sind Hammingabstände. Der abgeschlossene Ball $B_1(y)$ hat $q^2$ Punkte. Eine kurze Schicht $T_a\subset W$ trifft jede Koordinaten-2-Fläche und hat $b+s_a$ Punkte. Für die beobachteten $h$ Schichten mit Indizes in $I$ seien

- $U$ die Punkte, deren Ball keine beobachtete Schicht trifft,
- $Y$ die Punkte außerhalb der beobachteten Schichten, an denen zwei verschiedene Achsengeraden dieselbe beobachtete Schicht treffen.

Die **lockeren Voraussetzungen** aus #379, §5 sind

$$
\sum_{a\in I}s_a\le CB/q^2,\qquad
\bigl||U|-mb\bigr|\le 12CB/h,\qquad |Y|\ge hB/4.
$$

Hier und im Folgenden ist $C>0$ fest. Für $f:U\to[m]$ ist $L(f)$ die Summe über $y\in Y$ der Anzahlen der in $U\cap B_1(y)$ fehlenden Farben.

### §3.2 des Ausgangsberichts

Für ein Covering Array $S$ der Stärke $q$ auf $q+2$ Spalten mit $|S|=B+d$, $d\le CB/q^2$, fixiere eine beliebige Spalte. Nach Entfernen identischer vollständiger Zeilen bleiben alle Projektionen gedeckt. Die kurzen Schichten sind Mengen, $\sum_{a=1}^q s_a=d$ mit dem so erhaltenen Überschuss. Ihre Vereinigung $A$ trifft jede Gerade. Eine Minimalität der Schichten wird nirgends verwendet.

Für $y\notin A$ seien wie in #379 je ein Treffer auf jeder der $k$ Geraden und die Vorauswahl $I_0$ von $p=\lfloor h/2\rfloor$ Farben bereits festgelegt. Sei $V$ die Menge der $v$ Farben dieser Treffer, $V^*$ die aller Farben im Ball. Es gilt $V\subseteq V^*$. Der Fall $I_0\cap V^*\ne\varnothing$ gibt Wahrscheinlichkeit null. Andernfalls gilt für $r=h-p$ weitere gleichverteilte Züge ohne Zurücklegen

$$
\Pr(y\in U\mid I_0)
=\frac{\binom{q-p-|V^*|}{r}}{\binom{q-p}{r}}
\le\frac{\binom{q-p-v}{r}}{\binom{q-p}{r}}
\le(1-v/q)^r .
$$

Ist der obere Index zu klein, ist der Zähler null. Sonst sind die Faktoren im zweiten Quotienten $1-v/(q-p-i)$ für $0\le i<r$. Die Vorauswahl darf von allen gewählten Treffern abhängen, da nur die Ergänzung zufällig ist.

Mit $M=\sum_a\binom{n_a}2$ für die gewählten Häufigkeiten folgt bei $v\le k/2$ aus $M\ge k^2/(4v)$ und $e^{-rv/q}\le q/(rv)$ die Schranke $4M/(qr)$. Bei $v>k/2$ genügen $M\ge k-v$ und $(1-v/q)^r\le (k-v)2^{1-r}/q$. Ein gezähltes Paar ist ein leerer Gitterpunkt der betreffenden Farbe und Orientierung. Bei $u$ Treffern auf der Fläche gibt es höchstens $\min(u,q)^2-u\le q(u-1)$ solche Punkte. Damit bleibt $\sum_{y\notin A}M(y)\le q\binom{k}{2}d$ gültig. Daher ist $\mathbb E|U\setminus A|\le 4\binom{k}{2}d/r\le 8CB/h$. Diese Erwartung gilt nach der Vorauswahl. Sie kann also mit deren deterministischer Garantie für $|Y|$ kombiniert werden.

### §4 des Ausgangsberichts

Sei $P\subset A$ der Kern aus KV1 mit einfacher Farbfaser und keiner weiteren Projektion auf einer Geraden durch den Punkt. Aus dem Geradenüberschuss $|A|-B$ je Richtung und den $|S|-|A|$ zusätzlichen Farben folgt $|S|-|P|\le(2q+2)d\le3Cb$. Für $c\notin I$ liegt $X_c=P\cap T_c$ in $U$. Die $X_c$ sind disjunkt und ihre Vereinigung ist unabhängig, also von Mindestabstand mindestens zwei.

Streiche an $x\in X_c$ die Richtung $j$, wenn für ein $i\ne j$ die $i,j$-Fläche durch $x$ einen weiteren Treffer aus $T_c$ trägt. Für festes $j,c$ zählen die $k-1$ Orientierungen je höchstens $2s_c$ Zentren, denn $u\le2(u-1)$ für $u\ge2$. Über die verborgenen Farben sind dies je Richtung höchstens $2qd\le2Cb$ Streichungen.

Zwei punktierte Geraden gleichen Zentrums sind in verschiedenen Richtungen disjunkt. Bei verschiedenen Zentren verhindert die Unabhängigkeit das Zusammenfallen paralleler Geraden. Schneiden sich verschieden gerichtete Geraden verschiedener Zentren, so unterscheiden sich die Zentren genau in diesen zwei Koordinaten. Bei gleicher Farbe erzwingt die gemeinsame Fläche beide Streichungen. Stärker gilt, dass an jedem Punkt einer behaltenen punktierten Geraden von $x$ der einzige Balltreffer aus $T_c$ gerade $x$ ist. Ein weiterer Treffer läge mit $x$ in einer Fläche mit freier Richtung $j$, auch wenn er auf derselben Geraden läge.

**Befund der Eigenprüfung.** Beide Schritte tragen. Der Prüfblock aus #379, §7 reproduzierte die dortige Ausgabe. Für die starke Folgerung unten benutze ich zusätzlich die tatsächliche Flächendeckung der verborgenen Schichten. Diese folgt aus dem vollen Array und gehört nicht zu den lockeren Voraussetzungen.

## 2. Untere Schranke für den lockeren Verlust

Für $R\subseteq U$ setze $n_R(y)=|B_1(y)\cap R|$. Bilde den Multigraphen $G_Y(R)$ auf $R$. Jedes $y\in Y$ mit $n_R(y)=2$ liefert eine Kante zwischen seinen beiden Zentren, mit Kennzeichnung $y$. Parallelkanten bleiben verschieden. Eine Zelle, die in mehreren beobachteten Gittern vorkommt, liefert insgesamt nur eine Kante.

Sei $\nu(G)$ das maximale Gesamtgewicht einer fraktionalen Packung ungerader Kreise. Jedem ungeraden einfachen Kreis $D$ wird ein Gewicht $w_D\ge0$ gegeben und für jede Kante $e$ gilt $\sum_{D\ni e}w_D\le1$. Definiere

$$
\Phi(R)=\sum_{y\in Y}(2-n_R(y))_+ + \nu(G_Y(R)).
$$

**Satz 1.** Für alle hinreichend großen $q$ unter den lockeren Voraussetzungen gilt

$$
\frac{\min_f L(f)}{qB}\ \ge\ \frac1{16B}
\min_{R\subseteq U,\ |R|\le 3b}\Phi(R). \tag{1}
$$

**Beweis.** Paare die Farben einer beliebigen Färbung disjunkt, mit höchstens einer übrigen Farbe. Für ein Paar sei $R$ die Vereinigung seiner Farbklassen. Die Zahl der fehlenden Farben dieses Paars an Zellen mit $n_R<2$ ist genau der erste Summand von $\Phi$. An jeder Kante von $G_Y(R)$ fehlt eine Farbe genau bei gleichfarbigen Endpunkten. Jeder ungerade Kreis enthält eine solche Kante. Summation der Kreisgewichte belastet jede dieser Kanten mit höchstens eins. Zellen mit $n_R>2$ dürfen wir weglassen. Also ist der Verlust des Paars mindestens $\Phi(R)$.

Die paarweise disjunkten Mengen $R$ haben Gesamtgröße höchstens $|U|\le mb+12CB/h$. Damit bleiben mindestens

$$
\lfloor m/2\rfloor-|U|/(3b)\ge m/6-1-4Cq/h\ge q/16
$$

Paare mit $|R|\le3b$ für großes $q$. Auch an derselben Zelle zählen verschiedene Paare verschiedene fehlende Farben. Summieren und Minimieren beweist (1). $\square$

Die Schranke kann man für eine konkrete Färbung schärfen. Wenn $\beta(G)$ die kleinste Zahl zu entfernender Kanten zur Bipartitheit ist, gilt für jedes Paar

$$
\sum_Y(2-n_R)_++\beta(G_Y(R))
\le L_{\rm Paar}.
$$

Für festes $R$ liegt der **optimale** Zweifarbenverlust höchstens um $|\{y\in Y:n_R(y)>2\}|$ darüber. Eine Zweifärbung nach einer minimalen Kantenentfernung verfehlt bei $n_R>2$ höchstens eine Farbe je Zelle. Die Packung in (1) vermeidet eine Zweifärbung im Test.

## 3. Stärkere Bedingung für echte Arrays

Für unabhängiges $R\subset U$ betrachte nun **alle** Paare von Zentren mit Abstand zwei. Jedes solche Paar bestimmt eine eindeutige 2-Fläche $F$ mit Orientierung $o(F)$. Bei mehr als zwei Zentren auf $F$ tragen sämtliche dortigen Kanten dieselbe Kennzeichnung $F$.

Definiere $\Lambda(R)$ durch Gewichte $w_D\ge0$ auf ungeraden einfachen Kreisen dieses Graphen. Die Last $l_F$ ist die Summe der Gewichte der Kreise, die mindestens eine Kante von $F$ benutzen. Setze

$$
\Lambda(R)=\max\left\{\sum_D w_D:\ \sum_o\max_{F:\,o(F)=o} l_F\le1\right\}. \tag{2}
$$

Die Kosten in (2) erlauben gezielte Tests auf einer kleinen Menge von Orientierungen. Anders als in (1) können die Kanten auch über Zellen außerhalb $Y$ verlaufen.

Nenne $y\in Y$ **regulär für $R$**, wenn $n_R(y)=2$ und die von den zwei Zentren bestimmte Fläche genau diese zwei Zentren aus $R$ enthält. Tatsächlich hat das Paar Abstand zwei, weil $Y\cap U=\varnothing$ und $R$ unabhängig ist.

**Satz 2.** Gegeben sei ein volles Array mit $d\le CB/q^2$. Wähle $I$ wie in #379, §2. Dann gibt es für hinreichend große $q$ mindestens $q/10$ paarweise disjunkte unabhängige Mengen $R\subset U$. Jede erfüllt

$$
\begin{aligned}
2b-48Cb/q &\le |R|\le 2b+16Cb/q^2,\\
\#\{y\in Y:y\text{ nicht regulär für }R\}&\le (2+80C)B,\\
\sum_{F:\,o(F)=o}(|R\cap F|-2)_+&\le16Cb/q^2\quad\text{für jede Orientierung }o,\\
\Lambda(R)&\le16Cb/q^2.
\end{aligned} \tag{3}
$$

**Beweis.** Für die $m$ verborgenen Farben setze $r_c=|T_c\setminus P|$. Es gilt $\sum_c s_c\le Cb/q$ und $\sum_c r_c\le3Cb$. Für jede der folgenden Schranken gibt es höchstens $q/8$ Farben, die sie verletzen.

$$
s_c\le8Cb/q^2,\qquad r_c\le24Cb/q.
$$

Also genügen mindestens $q/4$ Farben beiden Schranken. Paare sie disjunkt. Für jedes Paar $c,d'$ setze $R=X_c\cup X_{d'}$. Die Größenbehauptung folgt aus $|X_c|=b+s_c-r_c$ und Disjunktheit. Die Zahl der Paare ist mindestens $q/10$ für große $q$.

An einer ausgewählten Farbe gehen pro Richtung höchstens $2qs_c\le16Cb/q$ Zentren durch die Streichregel verloren. Wegen Disjunktheit der behaltenen punktierten Geraden bleiben in $W$ höchstens

$$
q^2 b-(q^2-1)(b-40Cb/q)\le b+40CB
$$

Punkte ungedeckt. Wo beide Farben ankommen, gibt es nach §1 je Farbe genau einen Balltreffer. Die Zentren liegen auf verschiedenen Geraden durch die Zelle. Ihre gemeinsame Fläche enthält kein drittes Zentrum aus $R$, denn dieses hätte an einem der beiden Zentren die zum Treffen verwendete Richtung gestrichen. Die Vereinigung der beiden Ausnahmemengen kostet höchstens $(2+80C)B$. Damit ist auch die Verbindung zwischen den zwei Graphen präzise. Auf allen regulären Zellen liefert der erste Graph eine Kante des zweiten, pro Fläche mit genau zwei Zentren höchstens zweimal über die beiden Kreuzungspunkte.

Für jede feste Orientierung $o$ gilt schon vor den Streichungen

$$
\sum_{F:\,o(F)=o} \left[(|T_c\cap F|-1)+(|T_{d'}\cap F|-1)\right]
=s_c+s_{d'}\le16Cb/q^2. \tag{4}
$$

Jeder Summand ist nichtnegativ und dominiert $(|R\cap F|-2)_+$. Markiere jede Fläche, deren Summand positiv ist. Jede gleichfarbige Kante auf $R$ liegt auf einer markierten Fläche. Deshalb berührt jeder ungerade Kreis mindestens eine Markierung, unabhängig von seiner Länge und den durchlaufenen Gittern. Für **dieselbe** Markierung aller Kreise gilt

$$
\sum_D w_D\le\sum_{F\ \mathrm{markiert}} l_F
\le (s_c+s_{d'})\sum_o\max_{F:\,o(F)=o}l_F .
$$

Dies beweist (3). Entscheidend ist, dass das Ausdünnen von $T_c$ auf $X_c$ keine neue gleichfarbige Kante erzeugt. Deshalb geht $r_c$ nicht in (4) ein. Würde man die entfernten Zentren dort abrechnen, verlöre man einen Faktor $q$. $\square$

### Zwei auswertbare Konsequenzen

1. **Drei Achsen.** Fixiere drei beliebige Richtungen. Unter ihren $q^{k-3}=b/q$ parallelen 3-Würfeln haben höchstens $48Cb/q^2$ einen nicht bipartiten Abstandsgraphen auf den enthaltenen Zentren von $R$. Wähle je betroffenem Würfel einen ungeraden Kreis mit Gewicht $1/3$. Verschiedene Würfel benutzen disjunkte Flächen und es gibt nur drei Orientierungen. Somit ist (2) eingehalten. Der Anteil ist höchstens $48C/q$, selbst wenn die einzelnen Kreise mit $q$ länger werden.

2. **Wechsel der Gitter.** Für jede Orientierung $o$ vertausche die zwei Zentren auf jeder Fläche dieser Orientierung mit genau zwei Zentren aus $R$. Auf den anderen Flächen bleibt die Abbildung undefiniert. Diese partielle Involution heiße $\tau_o$. Für jedes feste Wort $o_1,\ldots,o_t$ ungerader Länge gilt

$$
\#\{x\in R:\tau_{o_t}\cdots\tau_{o_1}(x)=x\}
\le 2t\Lambda(R)\le32Ct b/q^2. \tag{5}
$$

Jeder definierte geschlossene Weg ungerader Länge enthält einen ungeraden einfachen Kreis, wie durch Zerlegen an wiederholten Ecken folgt. Zähle pro Startpunkt einen solchen Kreis mit Gewicht $1/(2t)$, bei Wiederholung addiere die Gewichte. An der Stelle $i$ kann eine feste Fläche höchstens zwei Startpunkte bedienen, da das Präfix injektiv ist und die Fläche für diesen Schritt genau zwei Zentren enthält. Kommt $o$ im Wort $t_o$-mal vor, beträgt die maximale Last in dieser Orientierung höchstens $t_o/t$. Also gilt (2). Dies beweist (5), auch für mit $q$ wechselnde Wörter mit $t=o(q^2)$, für die der Anteil der Rückkehrer $o(1)$ ist. Das Wort muss für alle gezählten Startpunkte dasselbe sein.

Für kurze Wörter lässt sich zusätzlich ausschließen, dass (5) nur wegen undefinierter Schritte gilt. Schreibe $e_o=\sum_{F:\,o(F)=o}(|R\cap F|-2)_+$. In Orientierung $o$ gibt es genau $b$ Flächen. Daher ist die Zahl der Singleton-Flächen höchstens $2b-|R|+e_o$, und auf Flächen mit mindestens drei Zentren liegen höchstens $3e_o$ Zentren. Also fehlen im Definitionsbereich von $\tau_o$ höchstens

$$
2b-|R|+4e_o\le48Cb/q+64Cb/q^2
$$

Zentren. Wiederum durch Injektivität der Präfixe ist die Zahl der undefinierten Starts höchstens das $t$-Fache davon. Jedes vorgegebene ungerade Wort der Länge $t=o(q)$ ist somit auf einem Anteil $1-o(1)$ der Zentren definiert, während nur ein Anteil $O_C(t/q^2)$ zum Start zurückkehren darf.

## 4. Erste offene Stelle und Folgerungen

**Kriterium A für die lockere Fassung.** Für jedes feste $C$ würde es genügen, unter den lockeren Voraussetzungen gleichmäßig

$$
\min_{R\subseteq U,\ |R|\le3b}\Phi(R)/B\longrightarrow\infty
$$

zu zeigen. Die Folgerung auf (4) von #379 ist (1). Nach der dortigen Reduktion wäre dann für alle hinreichend großen $q$ die Schranke $\min L\le(1+8C)qB$ eines vollen Arrays unmöglich. Dieses Kriterium kann schwach sein, wenn viele Zellen drei oder mehr Zentren von $R$ sehen. Zudem prüft es nur eine Menge $R$.

**Kriterium B für Lemma Z.** Bilde für jede unter §1 zulässige beobachtete Familie die Klasse $\mathcal R$ aller unabhängigen $R\subset U$, welche die ersten drei Zeilen von (3) erfüllen. Hinreichend ist für jedes feste $C$ und alle hinreichend großen $q$

$$
\inf_{R\in\mathcal R}\Lambda(R)>16Cb/q^2,\qquad \inf\varnothing=+\infty.
$$

Es genügt sogar, dass weniger als $q/10$ disjunkte Mengen aus $\mathcal R$ die letzte Zeile von (3) erfüllen. Denn bei unbeschränkt vielen $q$ mit $\mathrm{CAN}(q,q+2,q)\le B+CB/q^2$ lieferte #379 jeweils eine zulässige beobachtete Familie und Satz 2 mindestens $q/10$ solche Mengen. Dies ist ein Widerspruch. Damit folgt die gesuchte $\omega(q^{q-2})$-Aussage, sobald das Kriterium für jedes $C$ bewiesen ist. Eine Entscheidung der lockeren Fassung ist für diesen Schluss entbehrlich.

**Offen bleibt** eine untere Schranke für die Kreispackung aus der Lage der beobachteten Schichten. In B wären beispielsweise für jedes $R\in\mathcal R$ drei Richtungen mit einem Anteil $>48C/q$ nicht bipartiter Würfel hinreichend. Auch eine Verletzung von (5) genügt. Die Entscheidung, ob die beobachteten Schichten solche Hindernisse erzwingen, steht aus. Die Disjunktheit punktierter Geraden aus #379 allein gibt kein Konto (4). Dieses nutzt gezielt den Flächenüberschuss der verborgenen Farben eines echten Arrays.

## 5. Gegenprobe zur gemeinsamen Färbung

**Reichweite.** Ein Modell in drei Koordinaten für jedes durch vier teilbare $q$. Es prüft die Kopplung über verschiedene Richtungen. Es liefert keine kurzen Schichten in $[q]^{q+1}$ und kein Gegenbeispiel zu #379 oder Lemma Z.

Zerlege die $q$ Symbole in Viererblöcke. Verwende pro Block einen einfachen, dreieckfreien Graphen auf acht Knoten, dessen Kanten in drei perfekte Matchings zerlegt sind. In Koordinate $i$ erhalten die Endpunkte jeder Kante des $i$-ten Matchings dasselbe Symbol, die vier Kanten vier verschiedene Symbole des Blocks. Die acht Tripel sind die Zentren. Zwischen Blöcken sind alle Symbole verschieden.

Jede Koordinaten-2-Fläche enthält genau zwei Zentren. Zwei verschiedene Zentren stimmen genau dann in einer Koordinate überein, wenn sie im Graphen benachbart sind, und dann nur dort. Zu jeder Kante gehören genau zwei gemeinsame Ballpunkte. Kein Ball sieht drei Zentren, da diese ein Dreieck bilden würden. Nimm als Testzellen alle Punkte, die zwei Zentren sehen. Dies ergibt $6q$ Zellen. Der Verlust bei zwei Farben ist genau zweimal die Zahl gleichfarbiger Kanten.

- **Würfelgraph.** Die drei Matchings wechseln je eines der drei Bits. Färbung nach Parität ergibt Verlust null.
- **Achterkreis mit Gegensehnen.** Die ersten zwei Matchings wechseln auf dem Kreis ab. Das dritte verbindet $i$ mit $i+4$ modulo 8. Das Wort aus den Matchings $1,2,1,2,3$ führt von jedem Knoten zurück. Die erste Ungleichung von (5) liefert im Modell $\Lambda(R)\ge 2q/10$ für die $2q$ Zentren. Die Orientierung für ein Matching lässt dessen Koordinate fest. Die acht Fünferkreise aus vier Vorwärtsschritten und einer Sehne benutzen jede Kreiskante viermal und jede Sehne zweimal. Also sind mindestens zwei Kanten je Block gleichfarbig. Die Farbenfolge $01011010$ erreicht zwei. Der minimale Verlust ist $4(q/4)=q$.

In beiden Modellen lässt sich jedes einzelne Matching zweifärben. Die Verteilungen der Flächenbesetzungen und der Trefferzahlen in den Bällen stimmen überein. Erst die gemeinsame Wahl der Farben an denselben Zentren trennt die Modelle.

### Nachrechnung mit Python 3, Standardbibliothek

Der Code zählt die Testzellen und minimiert durch alle $2^8$ Färbungen eines Blocks. Die Blöcke koppeln nicht, da Zentren verschiedener Blöcke Abstand drei haben.

```python
from itertools import product
from collections import defaultdict

def test(q, twist):
    if twist:
        edges = [[(i,(i+1)%8) for i in range(t,8,2)] for t in (0,1)]
        edges += [[(i,i+4) for i in range(4)]]
    else:
        edges = [[(i,i^s) for i in range(8) if i < (i^s)] for s in (1,2,4)]
    p = [[None]*3 for _ in range(8)]
    for j,M in enumerate(edges):
        for a,(x,y) in enumerate(M):
            p[x][j] = p[y][j] = a
    R = [tuple(z+4*r for z in v) for r in range(q//4) for v in p]
    assert len(set(R)) == 2*q
    assert all(sum(a!=b for a,b in zip(x,y))>=2 for i,x in enumerate(R) for y in R[:i])
    E = defaultdict(list)
    for i,x in enumerate(R):
        for j in range(3):
            E[j,x[j]].append(i)
    assert len(E)==3*q and all(len(e)==2 for e in E.values())
    for i,x in enumerate(R):
        at = i
        for j in (0,1,0,1,2):
            a,c = E[j,R[at][j]]
            at = a+c-at
        assert (at == i) == twist
    N = defaultdict(set)
    for i,x in enumerate(R):
        for j in range(3):
            for a in range(q):
                N[x[:j]+(a,)+x[j+1:]].add(i)
    assert max(map(len,N.values()))==2
    P = [tuple(sorted(v)) for v in N.values() if len(v)==2]
    assert len(P)==6*q and len(set(P))==3*q
    M = [e for e in P if e[0]<8]
    loss = min(sum(f[i]==f[j] for i,j in M) for f in product(range(2),repeat=8))
    return len(P),loss*(q//4)

for q in (4,8,12,16):
    print(q, test(q,False), test(q,True))
```

Ausgabe mit $q$ und den Paaren (Zellenzahl, Minimum) für die beiden Modelle

```text
4 (24, 0) (24, 4)
8 (48, 0) (48, 8)
12 (72, 0) (72, 12)
16 (96, 0) (96, 16)
```

**Unabhängige Gegenlese zuerst.** In Satz 2 prüfen, warum die $O_C(B)$ Ausnahmen bei den regulären Zellen die Schranke (4) nicht belasten. Die Markierung beruht auf den vollständigen Schichten vor dem Entfernen von Zentren. Anschließend die Lastnormierung in (5) auch bei wiederholten Orientierungen prüfen.
