# **Gegenlese: Satz K′ und Lemma D2**

**Lesestand:** `main`, nach Merge von #424, Commit [`c537d96ea9ad9503dfa1284367fe8af49c8a58f8`](https://github.com/Justus42/covering-arrays-theory/commit/c537d96ea9ad9503dfa1284367fe8af49c8a58f8). Nur gelesen, keine Repo-Änderung.

**Gesamturteil:** Satz K′ trägt vollständig. Lemma D2 trägt ebenfalls, mit zwei kleinen Präzisierungen im Beweis. Ich empfehle für beide die Hochstufung auf **Belegart B nach Einarbeitung der Textkorrekturen**.

| Prüfpunkt                             | Urteil                    |
| ------------------------------------- | ------------------------- |
| 1. Doppelzählung und Faktor $\nu$ | Hält                      |
| 2. Gültigkeitsbereich von Folgerung K | Hält                      |
| 3. K′ (b)                             | Hält                      |
| 3. K′ (c) und Diagonalwahl            | Hält mit Korrektur (Text) |
| 4. Lemma D2                           | Hält mit Korrektur (Text) |

## **1. Doppelzählung – hält**

Eine 2-Fläche vom Typ $ij$ bestimmt für jede Koordinatenmenge $W\supseteq\{i,j\}$ genau einen $r$-Flach. Ihre Vielfachheit beträgt daher exakt

$$ d_r=\binom{n-2}{r-2}. $$

Da innerhalb jedes $G$ die Flächen eines festen Typs eine Partition bilden, gilt

$$ \sum_{F\subseteq G}(u_F-1)=\binom r2 e_G. $$

Doppelte Summation liefert

$$ \begin{aligned} \binom r2\sum_G e_G &=\binom{n-2}{r-2}\sum_F(u_F-1)\\\ &=\binom{n-2}{r-2}\binom n2s\\\ &=\binom nr\binom r2s. \end{aligned} $$

Somit stimmt $\sum_G e_G=\binom nr s$.

Auch die Abschätzung der Paarsumme trägt. Tatsächlich erhält man zunächst sogar die geringfügig stärkere Abschätzung

$$ \nu\le \binom r2 \bigl[h(1-\phi_h)+q\phi_h\bigr]. $$

Der im Bericht verwendete Wert

$$ \boxed{\nu=\binom r2(h+q\phi_h)} $$

ist folglich zulässig. Keine fehlende Vielfachheit, kein verlorener Faktor.

## **2. Folgerung K für alle**$3\le r\le n$**– hält**

Der Beweis in [PACKUNG_FABLE, §6.5](https://github.com/Justus42/covering-arrays-theory/blob/c537d96ea9ad9503dfa1284367fe8af49c8a58f8/docs/fernziel/claude/R3_TQ_PACKUNG_FABLE.md#L265-L275) verwendet ausschließlich

$$ n h_L\binom{n-3}{r-3} \le \sum_G\sigma_r(G) \le (r-2)\sum_G N_{\ge2}(G). $$

Die zugrunde liegende Inzidenzzählung aus Folgerung 5.2 der Stufe 4 gilt ausdrücklich bis $r=q+1$. Insbesondere benötigt sie weder festes $r$ noch $r\le q$.

Einsetzen von $n=q+1$ und $h_L=(q-1)b-s$ ergibt die behauptete Schranke. Mit dem Wert von $\nu$ aus Punkt 1 kürzt sich der gesamte $r$-abhängige Faktor:

$$ \boxed{ s\ge \frac{(q-1)b} {1+(h+q\phi_h)q(q-1)/2} } $$

Auch die Randfälle $r=3$ und $r=n$ sind zulässig.

## **3. Konzentration und Asymptotik**

**(b) – hält.** Weil $h$ ganzzahlig ist, folgt aus $u_F>h$ für jeden enthaltenden Schnitt $G$:

$$ e_G\ge u_F-1\ge h. $$

Daher

$$ \begin{aligned} \binom r2\sum_{G:e_G\ge h}e_G &\ge d_r\sum_{F:u_F>h}(u_F-1)\\\ &=\phi_h\binom r2\sum_G e_G. \end{aligned} $$

Division ergibt genau $\phi_h\le f_{h/q}$. Die Gewichtung nach Überschuss und nicht nach Schnittanzahl ist korrekt.

**(c) – hält mit Korrektur (Text).** Aus (a) folgt

$$ \frac{s}{b/q^2} \ge \frac{2}{ h/q+\phi_h+\frac{2}{q^2(q-1)} }. $$

Für $h=o(q)$ und $\phi_h\to0$ divergiert die rechte Seite. Das ergibt Z-T.

Die Diagonalwahl ist korrekt, sollte aber hinsichtlich Ganzzahligkeit und Uniformität ausgeschrieben werden:

> Gelte für jedes feste $\varepsilon>0$ gleichmäßig über die betrachteten $T$, dass $\phi_{\varepsilon q}(T)\to0$. Wähle eine streng wachsende Folge $Q_j\ge j^2$, sodass für $q\ge Q_j$ stets $\phi_{q/j}(T)\le 1/j$ gilt. Für $Q_j\le q<Q_{j+1}$ setze $\varepsilon(q)=1/j$ und $h(q)=\lfloor q/j\rfloor$. Wegen der Ganzzahligkeit von $u_F$ gilt $\phi_{h(q)}=\phi_{q/j}$. Damit sind $h=o(q)$ und $\phi_h\to0$ gleichmäßig erfüllt.

Die Aussage über Gegenbeispiele lässt sich sogar direkt quantitativ bestätigen: Gilt $s\le Cb/q^2$ für eine feste Konstante $C\ge1$, so erzwingt (a)

$$ \phi_h\ge \frac2C-\frac hq-\frac{2}{q^2(q-1)}. $$

Mit $\varepsilon=1/(2C)$ und $h=\lfloor\varepsilon q\rfloor$ folgt für hinreichend große $q$ sogar $\phi_{\varepsilon q}\ge1/C$.

Ein fester schwerer Überschussanteil ist damit für Gegenbeispiele notwendig.

**Formaler Zusatz:** Die Definition von $\phi_h$ setzt $s>0$ voraus. Der Fall $s=0$ ist bereits durch Folgerung K mit $\nu=0$ ausgeschlossen.

## **4. Lemma D2 – hält mit Korrektur (Text)**

Die drei Typen im 3-Flach haben jeweils genau $q$ Flächen und denselben Überschuss $e_G$. Somit haben sie jeweils

$$ n(G)=\frac{e_G}{w-1} $$

schwere Flächen.

Weil alle drei Typen paarweise einen Koordinatenindex gemeinsam haben, können nach der Matching-Bedingung ihre schweren Punktmengen **innerhalb von**$S$ nicht überlappen. Das ergibt

$$ 3n(G)w\le |S\cap G| =q+n(G)(w-1) $$

und folglich

$$ n(G)(2w+1)\le q. $$

Für den letzten Schluss wählt man ein 3-Flach durch eine schwere Fläche. Ein solches existiert nach Definitionsbedingung 2. Dann ist $n(G)\ge1$, also

$$ \boxed{w\le\frac{q-1}{2}}. $$

Zwei Präzisierungen im Originaltext sind erforderlich:

- Die Disjunktheit betrifft die belegten Punktmengen $F\cap S$, nicht die geometrischen Flächen selbst.
- Für den Schluss auf $w$ muss $G$ ausdrücklich durch eine schwere Fläche gewählt werden; ein beliebiges $G$ kann $n(G)=0$ haben.

Beides sind Textkorrekturen, keine mathematischen Lücken.

## **Belegart-Empfehlung**

- **Nr. 178 (Satz K′): B.** Vollständige Gegenlese positiv. Nachtrag 41 bestätigt sich. Die Diagonalwahl sollte explizit ergänzt werden.
- **Lemma D2 aus Nr. 179: B.** Nach den beiden genannten Präzisierungen. Diese Empfehlung betrifft nicht automatisch D1 und D3.
- **Vermutung P und unbedingtes Z-T:** unverändert offen.

Geprüfte Quellen: [DREIECK_OPUS, §1 und §6](https://github.com/Justus42/covering-arrays-theory/blob/c537d96ea9ad9503dfa1284367fe8af49c8a58f8/docs/fernziel/R3_TQ_DREIECK_OPUS.md), [PACKUNG_FABLE, §6.5](https://github.com/Justus42/covering-arrays-theory/blob/c537d96ea9ad9503dfa1284367fe8af49c8a58f8/docs/fernziel/claude/R3_TQ_PACKUNG_FABLE.md), [Stufe 4](https://github.com/Justus42/covering-arrays-theory/blob/c537d96ea9ad9503dfa1284367fe8af49c8a58f8/docs/fernziel/claude/R3_TQ_STUFE4_FABLE.md) und [Nachtrag 41](https://github.com/Justus42/covering-arrays-theory/blob/c537d96ea9ad9503dfa1284367fe8af49c8a58f8/docs/fernziel/R3_TQ_ABNAHME_2_CLAUDE.md#L232-L248).

Alle vier Prüfpunkte abgeschlossen. Keine numerischen Rechnungen oder Solverläufe erforderlich.