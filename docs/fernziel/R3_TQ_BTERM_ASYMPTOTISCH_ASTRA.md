# Der B-Term kann im K2-Fenster asymptotisch so groß wie c sein

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| In jeder Schicht gilt $\min_{E,a,b} B=(q-2)c/(q-1)$ | bewiesen | Vollständige Streifen für alle hinreichend großen Primzahlpotenzen, $c=(q-1)Q/q^4$ |
| Auch bei $c\sim KQ/q$ ist $\min B/c\to1$ | bewiesen | Jedes feste $K>0$, in jeder Schicht desselben Streifens |
| $Q=125$, $c=4$, Minimum 3 für jedes Sternpaar und jedes Label | bewiesen und gerechnet | $q=5$, 645 Streifenzeilen |

**Antwort auf [Gegenlese, Teil 2, Punkt 3](R3_TQ_GEGENLESE_298_300_GEMINI.md).**
Nein, ein vollständiger Streifen erzwingt keine Wahl mit $B=o(c)$.
Es genügt, dünn verteilte Zeilen durch ihre Nachbarn zu ersetzen.
Jede gestrichene Originalzeile muss dann in vielen Projektionen zugleich
vertreten werden. Der Beweis zählt auch die Originalzeilen mit, die der
Optimierer freiwillig aufgibt.

## 1. Ersetzen im ganzen Streifen

Setze $Q=q^{q-2}$. Beginne mit einem beliebigen perfekten Streifen der
Stärke $q-1$ auf $q+1$ Spalten, also mit jeder Projektion nach Streichen
zweier Spalten bijektiv. Für Primzahlpotenzen existiert er beispielsweise
durch die übliche OA-Konstruktion mit den $q+1$ projektiven Richtungen
als Spalten einer zweizeiligen Prüfmatrix über $\mathbb F_q$. Je zwei
Spalten sind unabhängig, also sind zwei fehlende Werte eindeutig lösbar.
Im Weiteren brauchen wir nur die Bijektivitäten.

Eine Spalte ist das Label $v$, die übrigen $q$ heißen alt. In jeder
Schicht ist die Originalmenge $P$ von Größe $Q$ nach Streichen jedes
alten Paares bijektiv, hat also Mindestabstand drei. Fixiere je alter
Spalte $j$ eine fixpunktfreie Symbolpermutation und bezeichne ihre
Anwendung nur in dieser Spalte mit $N_j$.

Wähle in jeder Schicht separat $m$ Zentren $D\subseteq P$. Ersetze
jedes $y\in D$ durch alle $q$ Zeilen $N_j y$ bei unverändertem Label.
Die Radius-eins-Kugeln der Originale sind disjunkt. Somit besteht die
neue Schicht $S$ aus $Q+c$ verschiedenen Zeilen mit $c=(q-1)m$.
Jedes gestrichene Spaltenpaar des **Streifens** enthält mindestens eine
alte Spalte $j$. Daher vertritt $N_j y$ das entfernte $y$ in dieser
Projektion, auch wenn das Label mitgestrichen wird. Das beweist die
volle Stärke $q-1$ ohne Abstimmung der Zentren zwischen den Schichten.

## 2. Alle Kernwahlen gleichzeitig

Wie in [Nr. 299, §4](R3_TQ_SCHICHTSTABILITAET_ASTRA.md) sei
$T=S\setminus E$ beliebig von Größe $Q$, $\pi_I$ streiche das Paar $I$,
$h_I=Q-|\pi_I T|$. Für verschiedene alte $a,b$ summiert $B$ die $h_I$
über die $2d$ Paare $I=ai,bi$ mit $i\notin\{a,b\}$, wobei $d=q-2$.

Für $x\in P$ und eine alte Spalte $s$ sei $F_s(x)$ die Menge aller
$y\in P\setminus\{x\}$, für die es ein altes Paar $I\ni s$ und ein
$j$ mit $\pi_I N_j y=\pi_I x$ gibt. Dann gilt

$$
 |F_s(x)|\le(q-1)(q-2)<q^2.
$$

Denn $x,y$ unterscheiden sich genau auf $I\cup\{j\}$, insbesondere
$j\notin I$. Für gegebenes $I,j$ ist $\pi_I y$ durch die inverse
Permutation in $j$ bestimmt und damit $y$ eindeutig. Für festes $x,y$
kommen insgesamt höchstens drei Paare $I$ infrage, die Zweiermengen
ihres dreielementigen Unterschiedsträgers.

Angenommen, für alle $x,s$ gilt $|D\cap F_s(x)|\le t$. Schreibe
$r=|(P\setminus D)\setminus T|$. Es fehlen $m+r$ Originale und genau
$m+r$ Nachbarn stehen in $T$. Je Projektion indizieren die fehlenden
Originale ebenso viele verschiedene Sollwerte, die kein behaltenes
Original liefert. Zähle die $2d(m+r)$ Anforderungen $(x,I)$.

* Ein behaltener Nachbar $N_j y$ trifft für sein eigenes Zentrum nur
  Paare mit $j\in I$, höchstens $d$ (für $j$ außerhalb von $a,b$ nur zwei).
* Für jedes fehlende $x$ treffen fremde Zentren höchstens $6t$
  Anforderungen, denn sie liegen in $D\cap(F_a(x)\cup F_b(x))$.
  Bei Mindestabstand vier in $D$ entfallen diese Treffer für $x\in D$.

Mehrfachtreffer können die Zahl geschlossener Lücken nur verkleinern.
Damit gilt für **jede** Wahl von $E,a,b$

$$
 B\ge (d-6t)(m+r),\qquad
 B\ge dm+(d-6t)r\quad\text{bei Mindestabstand vier in }D. \tag{1}
$$

Umgekehrt behalte alle $P\setminus D$ und je Zentrum $N_a y$.
Alle $ai$ sind exakt und je $bi$ fehlen höchstens $m$ Werte. Also ist
$\min_E B\le dm$ für jedes Sternpaar.

## 3. Auswahl am unteren Fensterrand

Für $q\ge6$ sei $m=Q/q^4$. Markiere jedes Original unabhängig mit
Wahrscheinlichkeit $p=2/q^4$. Entferne aus jedem markierten Paar im
Abstand drei einen Endpunkt und aus jeder markierten Dreiermenge in
einem $F_s(x)$ ein Element. Die Vereinigung der Streichlisten genügt.

Jedes Original hat höchstens $\binom q3(q-1)$ Partner im Abstand drei.
Bei festem Unterschiedsträger genügt der neue Wert an einer seiner
Stellen, da die beiden übrigen Stellen eindeutig ergänzt werden.
Im Erwartungswert bleiben daher mindestens

$$
 Qp-\tfrac12 Q\binom q3(q-1)p^2
       -Qq\binom{q^2}{3}p^3
 \ \ge\ \frac{Q}{q^4}\left(2-\frac13-\frac{4}{3q}\right)>m
$$

übrig. Wähle aus einer solchen Realisierung beliebige $m$ Zentren.
Sie haben Mindestabstand vier und erfüllen die Bedingung mit $t=2$.
Für $q\ge14$ ergibt (1) zusammen mit der oberen Schranke exakt

$$
 \min_E B=(q-2)m=\frac{q-2}{q-1}c
$$

für alle $a,b$. Hier ist $c=(1-1/q)Q/q^3$, also für jedes feste
$C>0$ schließlich im [K2-Fenster](R3_TQ_GEGENLESE_266_297_GEMINI.md)
$Q/(8q^3)\le c\le4CQ/q$. Schon $\varepsilon=1/2$ genügt.

## 4. Bis zur Größenordnung des oberen Randes

Fixiere $K>0$ und $m=\lfloor KQ/q^2\rfloor$. Markiere diesmal mit
$p=2K/q^2$ für hinreichend großes $q$. Verzichte auf die Abstandsforderung
und streiche aus jeder markierten $l$-Menge in einem $F_s(x)$ ein Element,
$l=\lceil\sqrt q\rceil$. Die erwartete Zahl der Streichungen ist höchstens

$$
 Qq\binom{q^2}{l}p^l\le Qq(2eK/l)^l=o(Q/q^2).
$$

Somit gibt es mindestens $m$ verbleibende Zentren. Nach Kürzen auf $m$
gilt (1) mit $t=l-1$ und schließlich $d>6t$. Also

$$
 \frac{q-2-6t}{q-1}\le\frac{\min_{E,a,b}B}{c}
 \le\frac{q-2}{q-1}.
$$

Hier gilt $c\sim KQ/q$, mit $K=4C$ auch $c\le4CQ/q$ trotz Rundung.
Wer zusätzlich das Streifenbudget $qc\le CQ$ verlangt, kann $K=C$
nehmen. In beiden Konstruktionen gelten die Schranken in jeder Schicht.

**Reichweite.** Alle Konflikte berühren eine der $qm$ neuen Zeilen,
also $M\le\tau\le qm=o(qc)$. Die Beispiele widerlegen die Folgerung
für $B$ aus Streifendeckung und Größenfenster allein. Sie erfüllen
keine zusätzliche Forderung $M\ge qc/(8C)$ für große $q$ und entscheiden
weder Lemma Z noch die Einbettung in ein Array auf $q+2$ Spalten.

## 5. Kontrolle für q = 5

Bei nur einem Zentrum sind für dieses keine fremden Treffer möglich
und für jedes weitere fehlende Original höchstens drei. In §2 folgt
$B\ge d(m+r)-3r=3$ bei $d=3,m=1$. Die dortige Wahl erreicht drei.
Damit ist $c/Q=4/125$.

Der [Prüfer](../../scripts/fernziel/bterm_asymptotisch/check.py) prüft
alle Streifenprojektionen und berechnet die beiden Treffergrenzen direkt
aus den projizierten Wörtern sowie den Wert des erreichenden Kerns für
alle 50 Kombinationen aus Label und Sternpaar. Reproduktion ab Repo-Wurzel

```sh
dir=scripts/fernziel/bterm_asymptotisch
sha256sum -c "$dir/SHA256SUMS"
python3 "$dir/check.py" | diff -u "$dir/out.txt" -
```
