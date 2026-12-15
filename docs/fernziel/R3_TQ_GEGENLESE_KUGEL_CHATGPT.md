# **Gegenlese: Kugel-Stabilität – Lemma Q, Satz M und §7**

**Lesestand:** `58eaaf2705243fa56ff45acc1a69a1e040f7bb14` (Merge von PR #421 in `main`).

**Quellen:** [R3_TQ_KUGEL_OPUS.md](https://github.com/Justus42/covering-arrays-theory/blob/58eaaf2705243fa56ff45acc1a69a1e040f7bb14/docs/fernziel/R3_TQ_KUGEL_OPUS.md), [Nachtrag 39](https://github.com/Justus42/covering-arrays-theory/blob/58eaaf2705243fa56ff45acc1a69a1e040f7bb14/docs/fernziel/R3_TQ_ABNAHME_2_CLAUDE.md), Folgerung K aus der [Packungsarbeit, §6.5](https://github.com/Justus42/covering-arrays-theory/blob/58eaaf2705243fa56ff45acc1a69a1e040f7bb14/docs/fernziel/claude/R3_TQ_PACKUNG_FABLE.md).

## **Ergebnisübersicht**

| Gegenstand                         | Urteil                    | Belegart-Empfehlung        |
| ---------------------------------- | ------------------------- | -------------------------- |
| Lemma Q (c)                        | Hält mit Korrektur (Text) | B nach Textkorrektur       |
| Satz M, Überdeckung und Überschuss | Hält                      | B                          |
| Satz M, sämtliche Multiplizitäten  | Hält                      | B                          |
| §7.3, Konzentrationskriterium      | Hält                      | B als bedingte Implikation |
| Unbedingte Folgerung Z-T           | Weiterhin offen           | Nicht B                    |

## **1. Lemma Q (c)**

**Hält mit Korrektur (Text).**

Die Abbildung

$$ \Phi(a)=\left(\psi(a),\sum_i a_i\right) $$

hat Rang $c+1$, weil die Vektoren $(u_i,1)$ den Zielraum aufspannen. Jede Faser besitzt daher genau $q^{r-1-c}$ Elemente. Für $\delta\ne0$ liegen sämtliche Elemente der betreffenden Faser außerhalb von $L$.

Die Kugel besteht aus den Punkten

$$ B(a)=\{a-\delta e_j:1\le j\le r\}. $$

Ihre Bilder unter $\psi$ sind die paarweise verschiedenen Punkte $z-\delta u_j$. Somit bildet $\psi$ die Kugel bijektiv auf $z-\delta P$ ab, und es gilt exakt

$$ k(a)=|(z-\delta P)\cap C|. $$

**Textkorrektur:** Der Satz „$B(a)$ ist die Urbildmenge der Kopie“ ist im Allgemeinen falsch, da die vollständige Urbildmenge in $L$ größer sein kann. Richtig ist:

> Die Einschränkung von $\psi$ auf $B(a)$ ist eine Bijektion auf $z-\delta P$. Die parametrisierten Kopien $(z,\delta)$ besitzen jeweils genau $q^{r-1-c}$ äußere Urbildzentren.

Dabei müssen die Kopien als parametrisierte Paare gezählt werden, nicht als unterschiedliche Punktmengen. Die anschließende Formel für $N_k$ macht dies bereits richtig.

Keine Änderung der mathematischen Aussage oder der Zählformel erforderlich.

## **2. Satz M (§2.1–2.2)**

**Hält vollständig.**

Die Kantenfremdheit der beiden Matchings garantiert sowohl die Verschiedenheit der $u_i=(g_i^1,g_i^2)$ als auch deren affines Aufspannen der Ebene: Es treten eine horizontale und eine vertikale Differenzrichtung auf.

Das Achsenkreuz

$$ C=\{x_1=c_1\}\cup\{x_2=c_2\} $$

trifft jede affine Gerade und besitzt genau $2q-1$ Punkte. Lemma Q liefert daher die Überdeckung und

$$ e=q^{r-3}(q-1). $$

Die Multiplizitäten lassen sich unabhängig durch die möglichen Paare von Matchingkanten zählen. Mit $p=r/2$ ergibt sich:

| $k$ | Konstellation                     | $N_k/e$   |
| ------- | --------------------------------- | ------------- |
| 0       | Beide Fasern leer                 | $(q-p)^2$ |
| 1       | Unmöglich                         | $0$       |
| 2       | Genau eine Faser nicht leer       | $2p(q-p)$ |
| 3       | Zwei Kanten mit gemeinsamem Punkt | $r$       |
| 4       | Zwei disjunkte Kanten             | $p^2-r$   |

Für $k=3$ liefert jeder der $r$ Punkte genau ein Kantenpaar. Doppelzählungen sind ausgeschlossen, weil die Matchings keine gemeinsame Kante besitzen.

Damit folgt

$$ \boxed{\frac{N_{\ge2}}e =rq-\frac{r^2}{4}.} $$

Auch die Kontrollsumme stimmt: Die fünf Tabellenwerte summieren sich zu $q^2$, entsprechend insgesamt $q^{r-1}(q-1)$ äußeren Punkten.

Die Rechnung ist charakteristikunabhängig. Der Gültigkeitsbereich sollte ausdrücklich als gerades $4\le r\le 2q$ angegeben werden.

**Empfehlung:** Nr. 171 einschließlich der vollständigen Multiplizitätsverteilung auf B anheben. Die unabhängige Nachzählung aus Nachtrag 39 bestätigt den Befund zusätzlich.

## **3. §7.3 – Folgerung bei festem**$r$

**Hält. Keine zusätzliche mathematische Annahme erforderlich.**

Die Paarschranke aus §3(i) gilt für sämtliche Schnitte einer Überdeckung, nicht nur für Quotientenmodelle:

$$ N_{\ge2}(G)\le \binom r2\min(q,e_G+1)e_G. $$

Definiere den überschussgewichteten Anteil

$$ f_\varepsilon(q)= \frac{\sum_{G:e_G\ge\varepsilon q}e_G} {\sum_G e_G}. $$

Durch Aufteilung in leichte und schwere Schnitte erhält man unmittelbar für

$$ \nu_q=\frac{\sum_G N_{\ge2}(G)} {\sum_G e_G} $$

die Abschätzung

$$ \frac{\nu_q}{q} \le \binom r2 \left(\varepsilon+\frac1q+f_\varepsilon(q)\right). $$

Ist $r$ fest und gilt für jedes feste $\varepsilon>0$, dass $f_\varepsilon(q)\to0$, so folgt

$$ \limsup_{q\to\infty}\frac{\nu_q}{q} \le \binom r2\varepsilon. $$

Da $\varepsilon$ beliebig klein gewählt werden darf, ist $\nu_q=o(q)$. Einsetzen in Folgerung K ergibt tatsächlich

$$ \boxed{s(T)=\omega(b/q^2).} $$

Damit ist die Implikation vollständig bewiesen. Sie benötigt insbesondere weder Satz M noch die in §7.1 nur skizzierte hypergeometrische Untergrenze.

**Wichtige Abgrenzung:** Ein beschränkter mittlerer Überschuss $e_G=O(1)$ bei $r=4$ allein impliziert die benötigte Konzentrationsbedingung nicht. Entscheidend ist der Anteil am gesamten Überschuss, nicht der Anteil an der Anzahl der Schnitte. Der Originaltext unterscheidet dies korrekt.

**Empfehlung:** Nr. 173 für die punktweise Barriere und die bedingte gemittelte Implikation auf B anheben. Der Nachweis der Konzentrationsbedingung für echte kleine $T$ bleibt offen.

**Gesamturteil:** Alle drei geprüften mathematischen Kernaussagen tragen. Lediglich Lemma Q (c) benötigt eine lokale sprachliche Präzisierung. Satz M ist ein analytisch bewiesenes Hindernis für den punktweisen Weg bei festem $r$; §7.3 liefert eine gültige alternative Reduktion auf ein Konzentrationsproblem.

Prüfart: eigenständige analytische Gegenlese, keine erneute Programmausführung. Abbruchregel nicht benötigt. Keine Repository-Änderung vorgenommen.