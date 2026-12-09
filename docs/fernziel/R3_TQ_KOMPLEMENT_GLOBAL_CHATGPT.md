# R3-TQ: KOMPLEMENT-GLOBAL — Mehrfachzahlungen und Grenze der globalen Fassung

**Status:** C, zur unabhängigen Gegenlese. Die nachstehenden Zählaussagen sind als Beweise ausgearbeitet; kein neuer unbedingter Satz zur Ordnung von Δ wird beansprucht.

**Lesestand:** `Justus42/covering-arrays-theory`, `main @ a9efadac1f339669611e0053f66e692a5182fd9e` (Merge PR #302). Die Dateiinhalte wurden am festen Commit nochmals anhand ihrer Blob-SHAs abgeglichen. Lesebasis ausschließlich unter `docs/fernziel/`:

| Datei | Blob-SHA (gekürzt) | Verwendete Stelle |
|---|---|---|
| `AUFTRAG_R3_TQ_KOMPLEMENT_GLOBAL.md` | `b6fab221` | vollständig |
| `openrouter/R3_TQ_IDEEN_ORDNUNG_ASTRA.md` | `b71558c2` | §1 |
| `R3_TQ_IDEEN_ORDNUNG_SICHTUNG_CLAUDE.md` | `de03371c` | Identität und Behrend-Kalibrierung |
| `messung/ORDNUNG_MESSUNG.md` | `6c270bbf` | M3, Gate 0 |
| `messung/ORDNUNG_MESSUNG_ABNAHME_CLAUDE.md` | `c35400fb` | M3, Einordnung |
| `claude/R3_TQ_DICHOTOMIE_FABLE.md` | `5356487a` | Q4 |
| `claude/R3_TQ_M3P_GEGENKONTO_FABLE.md` | `98884e2d` | Satz T und Korollare |

**Ergebnis:** Wandzahlungen sind linear im Querflächenüberschuss beschränkbar, aber der erforderliche uniforme Koeffizient hat Ordnung q²; auch Komplementzellen können Θ(q²) verschiedene schwere Flächen bezahlen. Beide Hindernisse treten in echten Mengen auf. Die so gewonnene globale Komplementungleichung ist für sich genommen sogar leer als Untergrenze für d. Eine bedingte ω-Aussage für kleine Gitter folgt bereits aus Q4 beziehungsweise Satz T; der Komplementansatz erzwingt diese Bedingung nicht.

## Rahmen und lokale Prüfung

**Status: Beweis.** Sei q ≥ 3, n = q+2, B = q^q, J = binom(n,2), S ⊆ [q]^n eine echte Menge, die jede 2-Fläche trifft, N = |S| = B+d. Summen ohne Orientierungsbeschränkung laufen über alle Orientierungen. Für eine Fläche F seien m_F = |S ∩ F| und A_F, B'_F ihre Projektionen auf die freien Achsen i,j; a_F = |A_F|, b_F = |B'_F|. H bezeichnet ausschließlich die schweren Flächen m_F ≥ 3 (nicht Fables Schwellenwert 3q/4). Es gilt Σ_F(m_F−1) = Jd.

Für p sei r_k(p) = |S ∩ L_k(p)| und t(p) = #{k : r_k(p)>0}. Das Komplement V(F) ist ([q]∖A_F) × ([q]∖B'_F) innerhalb von F. Für p ∈ V(F) sind r_i(p)=r_j(p)=0; also p ∉ S.

In den q(q−1) parallelen Nachbarflächen, deren Festwerte sich in genau einer Koordinate unterscheiden, sei W_F die Zahl der Punkte außerhalb des ij-Wertekomplements. Für Punkte im Komplement ist die Anzahl der Nachbarpunkte exakt Σ_{p∈V(F)} Σ_{k∉{i,j}} r_k(p). Diese Darstellung ist bijektiv: Ein Nachbarpunkt hat genau eine abweichende Festkoordinate k und einen eindeutig bestimmten Fußpunkt p in F. Daher gilt

```
W_F + D_F + Σ_{p∈V(F)} t(p)
    = Σ_{F' parallele Nachbarfläche von F} m_F' ≥ q(q−1),
D_F = Σ_{p∈V(F), k∉{i,j}} (r_k(p)−1)_+.
```

Mit t ≤ 1+(t−1)_+ ergibt sich Astras Lemma. Schreibe ℓ_F = q(q−1)−(q−a_F)(q−b_F) = q(a_F+b_F−1)−a_F b_F. Kein Isolationsargument erforderlich.

## 1. Wandzahlungen

### W1 — explizite Querflächenbelastung

**Status: Beweis.** Jede Wandforderung ist ein Paar (F,x), wobei F∈H und x ein gezählter Nachbarpunkt ist. Für jede Forderung wähle genau einen Zeugen y∈S∩F, der mit x auf einer der freien Achsen i,j denselben Wert hat. Die Wahl ist beliebig, aber einmalig. Seien h die gewählte gemeinsame Achse, g die andere freie Achse von F und k die abweichende Festkoordinate. Dann liegen x und y in der Querfläche G mit freien Achsen {g,k}, und ihre k-Werte sind verschieden. Insbesondere m_G≥2. Weise (F,x) genau dieser G zu. Bezeichne die Anzahl so zugewiesener Forderungen mit w_G.

Fixiere G mit freien Achsen {u,v}, m=m_G, Projektionen der Größen a,b. Rekonstruiere eine Forderung, die G zugewiesen wird:

- x muss einer der m Punkte von G sein;
- k ist entweder u oder v, g ist die andere Achse;
- h ist eine der n−2=q Achsen außerhalb von G;
- der Festwert von F in Richtung k ist ein anderer tatsächlich in G vorkommender Projektionswert als x_k.

Für diese Daten ist F eindeutig bestimmt: freie Achsen {g,h}, Festwert in k wie gewählt, die übrigen Festwerte wie x. Die Forderung (F,x) kann somit nicht nochmals auftreten. Für k=u gibt es höchstens a−1 Festwerte, für k=v höchstens b−1. Daraus folgen gleichzeitig

```
w_G ≤ q m (a+b−2)
    ≤ 2q m min(q−1,m−1)
    ≤ 2q² (m−1).                                  (W1)
```

Die letzte Abschätzung: für m≤q ist m min(q−1,m−1)/(m−1)=m≤q, für m≥q ist m(q−1)/(m−1)≤q. Für Singletons ist die Belastung null. Alternativ liefert die Paarzählung w_G≤4q binom(m,2); die lineare Fassung W1 ist daher insbesondere für m≫q besser.

Summieren ergibt die gesuchte Wandbilanz:

```
Σ_{F∈H} W_F = Σ_G w_G
    ≤ q Σ_{G:m_G≥2} m_G(a_G+b_G−2)
    ≤ 2q² Jd.                                     (W2)
```

Je Überschusseinheit (im Sinn einer aggregierten Kapazität m_G−1) genügen 2q² Forderungen: Man kann die zugewiesenen Forderungen einer G beliebig auf ihre m_G−1 Einheiten verteilen. Es wird nicht behauptet, dass bereits eine vorgegebene, geometrisch ausgezeichnete einzelne Zeugenpaarung diese Lastverteilung realisiert.

### W2 — Extremfall: der q²-Faktor ist real

**Status: Beweis.** In K2, der Menge Σ x_i ≡0 mod q, enthält jede Fläche genau q Punkte mit beiden Projektionen vollständig. Also ist jede Fläche schwer, V(F)=∅ und W_F=q²(q−1). Es gibt JB Flächen; Jd=JB(q−1). Folglich

```
Σ W_F/(Jd) = q².
```

Das gilt unabhängig von der Wahl der Zuordnung zu Querflächen. Kein Zuordnungsalgorithmus, der jede Forderung genau einmal einer solchen Fläche zuweist, kann eine universelle Kapazität o(q²)(m_G−1) garantieren.

Der Faktor 2q² in W1 ist für die Belastung einer einzelnen G bei beliebiger Zuordnung sogar erreichbar: Fixiere eine G in K2 und bevorzuge sie bei jeder Wahl, bei der sie ein zulässiger Zahler ist. Für jedes x∈S∩G, beide Entscheidungen für k, jede der q Außenachsen h und jeden der q−1 anderen k-Werte gibt es in G genau einen passenden Zeugen y. Die so rekonstruierten F sind alle schwer, und die Forderungen (F,x) paarweise verschieden. Also w_G=2q²(q−1). In einem ausgewogenen Zuweisungsverfahren mag der Faktor 2 besser werden; die Ordnung q² bleibt wegen des vorherigen Mittelwerts zwingend.

**Einordnung:** Die Wandzahlung ist linear im Überschuss mit q-abhängiger Kapazität, nicht mit absoluter Konstante. Das ist keine unter kleinen d scharfe Abschätzung; K2 hat d=(q−1)B. Es wird daraus kein Unmöglichkeitssatz für eine speziell auf d=O(q^{q−2}) beschränkte stärkere Wandbilanz abgeleitet.

## 2. Geraden- und Wiederholungsterme

### R1 — exakte Zellvielfachheit und der t-Term

**Status: Beweis.** Sei für p∉S

```
c(p) = #{F∈H : p∈V(F)}.
```

Die Fläche durch p ist durch ihre Orientierung eindeutig. Wenn p in V(F) liegt, sind beide freien Achsen unbelegt. Deshalb gilt

```
c(p) ≤ binom(n−t(p),2).                            (R1)
```

Dies ist genauer als J. Die Bedingung, dass zwei Achsen unbelegt sind, ist nur notwendig, nicht hinreichend; die Formel ist eine obere Schranke, keine Gleichheit im Allgemeinen. Insbesondere kann eine zahlende Zelle mit t≥2 höchstens binom(n−2,2)=binom(q,2) schwere Flächen bezahlen. Zellen mit t≤1 zahlen im Wiederholungsterm nichts.

Setze wie Q4

```
X = Σ_{p∉S} binom(t(p),2) = Σ_F(a_F b_F−m_F),
G = Σ_{p∉S,t(p)≥1} binom(t(p)−1,2),
Z = qJd−X.
```

Für t≥1 ist binom(t,2)−binom(t−1,2)=t−1, bei t=0 sind beide Beiträge null. Daher ist X−G=Σ_{p∉S}(t(p)−1)_+. Für den gesamten Wiederholungsterm E folgt

```
E := Σ_{F∈H} Σ_{p∈V(F)}(t(p)−1)_+
   = Σ_{p∉S} c(p)(t(p)−1)_+
   ≤ Σ_{p∉S} binom(n−t(p),2)(t(p)−1)_+
   ≤ binom(q,2)(X−G)
   = binom(q,2)(qJd−Z−G).                         (R2)
```

### R2 — Geradenwiederholungen D

**Status: Beweis.** Für eine belegte Gerade L setze r_L=|S∩L|, und definiere die Geradenwiederholungen R_Lin = Σ_{L:r_L≥1}(r_L−1). Mit L_# als Gesamtzahl belegter Geraden und P₁=L_#−nB aus Q4 gilt exakt

```
R_Lin = nN−L_# = nd−P₁.
```

Für p∉S setze R(p)=Σ_{k:r_k(p)≥1}(r_k(p)−1). Wenn p in V(F) liegt, kommen alle belegten Geraden durch p aus den transversalen Achsen. Folglich

```
D := Σ_{F∈H}D_F = Σ_{p∉S} c(p)R(p)
  ≤ Σ_{p∉S} binom(n−t(p),2)R(p).
```

Eine feste Gerade mit r≥2 hat q−r Außenpunkte; an einem solchen Punkt kann sie höchstens binom(n−1,2)=binom(q+1,2) Forderungen pro Wiederholung bezahlen (t≥1; die Geradenrichtung ist ausgeschlossen). Damit

```
D ≤ binom(q+1,2) Σ_{L:r_L≥2}(q−r_L)(r_L−1)
  ≤ (q−2)binom(q+1,2)(nd−P₁).                    (R3)
```

Die explizite Vielfachheit pro Geradenüberschusseinheit beträgt also höchstens (q−r_L)binom(q+1,2), im Worst Case (q−2)binom(q+1,2). Das ist O(q³), weil eine Gerade an mehreren Außenpunkten beansprucht werden kann. Falls man nur eine Zelle fixiert, ist die Schranke hingegen O(q²).

R2 und R3 getrennt zu addieren ist zulässig: Der lokale D-Term und der lokale t-Term sind unterschiedliche Summanden, auch wenn sie dieselbe Zelle verwenden. Eine mehrfachzählungsfreie gemeinsame Bezahlung wird nicht behauptet. Die erste, zellweise Fassung beider Schranken erlaubt eine genauere Messung als ihre uniformen Koeffizienten.

### R3 — scharfe Zell- und Geradenbeispiele (echte Mengen)

**Status: Beweis.** Verwende die Symbole 0,…,q−1.

(a) Für die t-Zahlung: S enthalte alle Punkte mit mindestens zwei von null verschiedenen Koordinaten und zusätzlich alle Nichtnullpunkte auf genau den ersten beiden Koordinatenachsen. Der Nullpunkt ist nicht in S und hat t=2. Jede Fläche trifft S, da man ihre zwei freien Koordinaten beide ungleich null wählen kann. Jede durch 0 gehende Fläche, deren freie Achsen außerhalb der ersten beiden liegen, enthält genau (q−1)² Punkte, ihre beiden Projektionen schließen 0 aus. Sie ist für q≥3 schwer, und 0 liegt in ihrem Komplement. Daher c(0)=binom(q,2), und eine einzelne Einheit t(0)−1 wird tatsächlich so oft bezahlt.

(b) Für D: S enthalte alle Punkte mit x₀∈{1,2} oder mit mindestens zwei Nichtnullkoordinaten unter x₁,…,x_{n−1}. Jede Fläche mit freier Achse 0 kann x₀=1 setzen; jede andere kann ihre zwei freien Koordinaten ungleich null setzen. Also ist S echt. Die Gerade L der Achse 0 mit allen übrigen Koordinaten null hat genau r=2 Punkte. Jeder ihrer q−2 Außenpunkte p hat t=1. Für jede der binom(n−1,2) Orientierungen ohne Achse 0 enthält die Fläche durch p genau (q−1)² Punkte, beide Projektionen schließen 0 aus und die Fläche ist schwer. Somit ist R3 für die Belastung dieser Geradenüberschusseinheit exakt erreicht.

Beide Beispiele sind dicht und nicht als gute CA-Konstruktionen gedacht. Sie zeigen, dass kleine Vielfachheiten nicht rein kombinatorisch aus den Definitionen folgen. Insbesondere sind die empirischen Maxima 1 (q=4) und 10 (q=5) aus M3 keine uniformen Konstanten. In Beispiel (a) ist für q=5 bereits binom(5,2)=10; für wachsendes q wächst dieser Wert ohne Schranke.

## 3. Zusammenführung und Reichweite

### K1 — globale Komplementungleichung

**Status: Beweis.** Summation des lokalen Lemmas und W2/R2/R3 gibt

```
Σ_{F∈H} ℓ_F
 ≤ Σ W_F + D + E
 ≤ q Σ_{G:m_G≥2} m_G(a_G+b_G−2)
   + binom(q+1,2) Σ_{L:r_L≥2}(q−r_L)(r_L−1)
   + Σ_{p∉S} binom(n−t(p),2)(t(p)−1)_+           (K1a)
 ≤ 2q² Jd
   + (q−2)binom(q+1,2)(nd−P₁)
   + binom(q,2)(qJd−Z−G).                       (K1b)
```

Die lokale linke Seite ist exakt ℓ_F. Bei a_F=b_F=s=δq ist

```
ℓ_F = q(2s−1)−s²,
ℓ_F/m_F ≥ ℓ_F/s² = 2/δ−1−1/(δ²q).
```

Die letzte Ungleichung benutzt m_F≤s² und ℓ_F≥0 für schwere F. Der im Auftrag angegebene Faktor ist für s→∞ asymptotisch die untere Schranke; als Näherungsgleichheit gilt er nur bei annähernd vollständig besetztem Gitter m_F≈s². Für dünner belegte Gitter kann der Faktor deutlich größer sein. Bei beschränktem s ist der Term −q in ℓ_F nicht vernachlässigbar.

**K1 ist als Untergrenze für d leer, nicht lediglich auf eine Konstante beschränkt.** Schon die feinere Wandabschätzung in K1a allein dominiert für jede schwere F ihre eigene lokale Forderung:

```
ℓ_F ≤ q(a_F+b_F−1) ≤ q m_F(a_F+b_F−2).
```

Denn m_F≥3, a_F+b_F≥4 und damit m_F(a_F+b_F−2)≥a_F+b_F−1. Die Wand-Obergrenze summiert zudem über alle Nichtsingletons, nicht nur H. Die rechte Seite der bewiesenen globalen Abschätzung ist somit unabhängig von der Gitterverteilung automatisch mindestens so groß wie die linke Seite, selbst wenn man D und E weglässt. Dies zeigt exakt, weshalb der lokale Faktor bei δ→0 nach dieser Art der Bezahlung nicht global erhalten bleibt. Es beweist nicht, dass die tatsächlichen Wandforderungen stets allein genügen oder dass jede denkbare schärfere Kopplung scheitern müsste.

Auch qJd = 3Σ_C k_C (für jede Dreierorientierung summiert sich k_C zu d, jede 2-Fläche liegt in q Dreischnitten) macht eine bloße Umschreibung in Schnittmassen nicht stärker. Ein echter Gewinn müsste die W-Kapazität auf der tatsächlich vorkommenden Verteilung deutlich senken oder W/D/E gegen schon bestehende Konten verrechnen, statt dieselben Überschusseinheiten erneut als volle Kapazität bereitzustellen. Das ist hier nicht bewiesen.

### K2 — bedingte ω-Aussage aus Q4 und Vergleich mit Satz T

**Status: Beweis, bereits inhaltlich aus der vorhandenen Bilanz ableitbar; kein neuer Erfolg des Komplementlemmas.** Q4 lässt sich exakt umstellen:

```
(q−1)B = (q+1)d + X−G−n₀−qP₁
        ≤ (q+1)d + X.                           (K2)
```

Für d>0 definiere die überschussgewichtete mittlere Gittereffizienz

```
ē = (1/(Jd)) Σ_{F:m_F≥2}(a_F b_F−m_F)
   = X/(Jd).
```

Sie ist nicht die mittlere Gitterfläche, sondern die Zahl leerer Gitterzellen je Überschusseinheit. Dann folgt ohne weitere Annahmen

```
d/q^{q−2} ≥ q²(q−1)/(q+1 + J ē).               (K3)
```

Insbesondere liefert ē=o(q) den gewünschten Grenzwert d/q^{q−2}→∞. Die Aussage ist eine hinreichende Bedingung, keine behauptete Charakterisierung aller Familien mit ω-Überschuss. Allgemein gilt X≤qJd (auch direkt aus a_F b_F−m_F≤q(m_F−1)); K3 gibt ohne zusätzliche Information daher lediglich die bekannte Größenordnung mindestens (2−o(1))q^{q−2}, keine neue Konstante gegenüber Q4.

Eine rein an Projektionsgrößen formulierte hinreichende Bedingung ist

```
s̄ := (1/(Jd)) Σ_{F:m_F≥2}(m_F−1) min(a_F,b_F) = o(q).   (K4)
```

Beweis: ab≤s m für s=min(a,b), und s≤m. Also ab−m≤(s−1)m≤s(m−1). Somit ē≤s̄. Die genaue quantitative Folgerung ist d/q^{q−2}≥q²(q−1)/(q+1+Js̄). Da J∼q²/2 und s̄≥1, ist dies asymptotisch mindestens (2−o(1))q/s̄. Wenn etwa s̄=O(q^α) mit festem 0≤α<1, ergäbe sich bedingt d=Ω(q^{q−1−α}).

K4 ist äquivalent dazu, dass für jedes feste ε>0 der Anteil der Überschussmasse auf Nichtsingletons mit min(a_F,b_F)≥εq gegen null geht. Eine Richtung folgt aus Markov, die andere durch Aufteilung bei εq und min(a,b)≤q. Leichte Nichtsingletons m=2 haben min(a,b)≤2, sind also asymptotisch unproblematisch. Es genügt mithin, dass die überschussgewichtete Masse der schweren Flächen mit Gitterfläche a_F b_F≥εq² für jedes feste ε>0 gegen null geht: Eine solche Flächenbedingung ist äquivalent zur entsprechenden Bedingung für min(a,b)/q, da min(a,b)^2≤ab≤q min(a,b). Nicht ausreichend ist die bloße Mehrheit der kleinen Gitter nach Anzahl; seltene große Flächen können viel Überschuss tragen.

Umgekehrt muss bei d≤Cq^{q−2} die mittlere Effizienz ē≥(2/C−o(1))q sein (aus K3). Die globale Komplementabschätzung hat keine Möglichkeit geliefert, diese notwendige große mittlere Effizienz zu widerlegen.

**Vergleich mit Satz T:** Wählt man in Satz T alle Nichtsingletons in der leichten Klasse und U=∅, so erhält man (q−1)B≤Σ_{m≥2}ab. Wegen ab=(ab−m)+m und Σ_{m≥2}m≤2Jd ist auch dies bei ē=o(q) ausreichend. Q4 liefert mit (q+1)d statt 2Jd in K2 eine schärfere Form für echte Mengen. Satz T erlaubt darüber hinaus eine alternative ω-Bedingung bei Konzentration großer Gitter: Falls für eine Zerlegung in große und kleine Gitter der Vereinigungsträger U der großen Gitter o(B) Punkte hat und Σ_{klein}ab=o(qJd), kann es keine Folge mit d≤Cq^{q−2} geben. Denn dann wäre (q+1)|U|+Σ_{klein}ab=o(qB), im Widerspruch zu Satz T. Keine dieser Bedingungen wurde hier aus dem Komplementlemma erzwungen.

### K3 — Behrend-Grenze

**Status: Beweis für die Kalibrierung der hier benutzten Faktoren, keine neue Literaturbehauptung.** Die Sichtung gibt für ungerades q 3-Schnitte aus progressionsfreien A⊂Z_q an, mit Ebenenprofil a=b=m=|A|=s, T_C=0 und ρ_C=3−3s/q. Die Behrend-Größenordnung s=q^{1−o(1)} ist als Eingang aus der Lesebasis übernommen.

Für solche Schnitte ist die Gittereffizienz je Ebene (s²−s)/(s−1)=s und damit der in K3/K4 relevante Gewinn q/s=q^{o(1)}. Dies ist mit einem wachsenden subpolynomiellen Faktor verträglich, wenn s/q→0, nicht aber mit einem erzwungenen Faktor q^ε für festes ε>0. Ebenso ist die lokale Lücke 3−ρ_C=3s/q=q^{-o(1)} nicht durch eine universelle schnittlokale Schranke O(q^{-ε}) zu ersetzen. Unsere bedingte Aussage respektiert daher die Behrend-Kalibrierung: Ein Polynomgewinn würde eine zusätzliche globale Einschränkung der vorkommenden Gitter verlangen. Aus dem lokalen Behrend-Beispiel folgt kein echtes globales Gegenarray; die Aussage ist auf die schnittlokale Kalibrierung der Methode beschränkt.

## 4. Prüfpflicht: eigener Code und Rohoutput

**Status: exakte finite Rechnung, kein allgemeiner Beweis durch Code.** Python-Standardbibliothek, Seed 20261209. Für q=3,4 jeweils K2 und drei K2-Obermengen mit zufällig ohne Zurücklegen ausgewählten Zusatzpunkten; zusätzlich die zwei konstruierten echten Mengen aus §2. Die Covering-Eigenschaft wird über die Anzahl nichtleerer Flächen exakt geprüft. Die Codeprüfung zählt W direkt aus den Nachbarflächen, D und E direkt im Komplement; sie rekonstruiert Querflächenzahler und zählt c(p) sowie die Geradenvielfachheit. Sie prüft W1/W2, R1–R3, das lokale Lemma und Q4. Bevorzugung einer festen G dient absichtlich dem Extremtest, nicht einer Optimierung der Zuordnung.

K2 und seine Obermengen haben immer volle Projektionen auf allen Flächen, also V=∅; die verlangten Zufallstests können die D- und E-Abschätzung deshalb allein nicht nichttrivial prüfen. Die Zusatzbeispiele beheben genau diesen Mangel. Es wurden keine vorhandenen Lieferprogramme ausgeführt und keine weiteren Repo-Dateien gelesen. Die Beispiele sind dicht und nicht repräsentativ für kleine d. Die M3-Messwerte aus der Lesebasis werden hier nicht erneut aus den Originalarrays reproduziert.

### Ausgeführter Code

```python
from itertools import product, combinations
from collections import defaultdict, Counter
from math import comb
from random import Random

def check(q,S,label):
    n=q+2; B=q**q; axes=range(n); pairs=list(combinations(axes,2)); J=len(pairs)
    U=list(product(range(q),repeat=n)); S=set(S); d=len(S)-B
    def key(x,I): return (I,tuple(x[k] for k in axes if k not in I))
    F=defaultdict(list); L=Counter()
    for x in S:
        for I in pairs: F[key(x,I)].append(x)
        for k in axes: L[key(x,(k,))]+=1
    assert len(F)==J*B and sum(len(v)-1 for v in F.values())==J*d
    def pro(f):
        I=f[0]; return tuple({x[k] for x in F[f]} for k in I)
    P={f:pro(f) for f in F}; H=[f for f in F if len(F[f])>=3]
    t={p:sum(L[key(p,(k,))]>0 for k in axes) for p in U if p not in S}
    X=sum(comb(v,2) for v in t.values()); G=sum(comb(v-1,2) for v in t.values() if v>=1); Z=q*J*d-X; P1=len(L)-n*B; n0=sum(v==0 for v in t.values()); R=n*len(S)-len(L)
    assert (q*J+q+1)*d==(q-1)*B+n0+Z+G+q*P1
    assert X-G==sum(max(v-1,0) for v in t.values())
    wc=Counter(); c=Counter(); lc=Counter(); W=D=E=need=0
    # Prefer a specified G whenever possible, demonstrating the per-G worst case.
    target=key((0,)*n,(0,1))
    for f in H:
        I,z=f; i,j=I; A,C=P[f]; fixed=[k for k in axes if k not in I]; base=dict(zip(fixed,z)); w=dd=e=0
        for k in fixed:
            for v in range(q):
                if v==base[k]: continue
                z2=tuple(v if h==k else base[h] for h in fixed)
                for x in F[(I,z2)]:
                    if x[i] not in A and x[j] not in C: continue
                    w+=1; choices=[]
                    for h,g in [(i,j),(j,i)]:
                        if any(y[h]==x[h] for y in F[f]): choices.append(key(x,tuple(sorted((g,k)))))
                    assert choices and all(len(F[g])>=2 for g in choices)
                    wc[min(choices,key=lambda g:(g!=target,g))]+=1
        for u,v in product(set(range(q))-A,set(range(q))-C):
            p=tuple(u if k==i else v if k==j else base[k] for k in axes)
            assert p not in S and L[key(p,(i,))]==L[key(p,(j,))]==0
            c[p]+=1; e+=max(t[p]-1,0)
            for k in fixed:
                l=key(p,(k,)); r=L[l]
                if r>=2: dd+=r-1; lc[l]+=1
        b=q*(q-1)-(q-len(A))*(q-len(C)); assert w+dd+e>=b
        W+=w; D+=dd; E+=e; need+=b
    for f,v in wc.items():
        m=len(F[f]); a,b=map(len,P[f]); assert v<=q*m*(a+b-2)<=4*q*comb(m,2); assert v<=2*q*q*(m-1)
    assert W==sum(wc.values())<=2*q*q*J*d
    for p,v in c.items(): assert v<=comb(n-t[p],2)
    for l,v in lc.items(): assert v<=(q-L[l])*comb(n-1,2)
    assert D==sum((L[l]-1)*v for l,v in lc.items())<=comb(n-1,2)*(q-2)*R
    assert E==sum(v*max(t[p]-1,0) for p,v in c.items())<=comb(n-2,2)*(X-G)
    assert W+D+E>=need
    print(f'q={q} {label}: N={len(S)} d={d} H={len(H)} W={W} D={D} E={E} need={need}; Wmax/unit={max((v/(len(F[f])-1) for f,v in wc.items()),default=0):.4g}/{2*q*q}; target={wc[target]}/{2*q*q*(len(F[target])-1)}; c1={max((v for p,v in c.items() if t[p]==1),default=0)}/{comb(n-1,2)} c2+={max((v for p,v in c.items() if t[p]>=2),default=0)}/{comb(n-2,2)}; line-max={max(lc.values(),default=0)}/{(q-2)*comb(n-1,2)}; Q4=OK')
    if label=='K2': assert wc[target]==2*q*q*(q-1)
    if label=='repeat': assert max(lc.values())==(q-2)*comb(n-1,2)
    if label=='two': assert c[(0,)*n]==comb(n-2,2)

rng=Random(20261209)
for q in (3,4):
    n=q+2; U=list(product(range(q),repeat=n)); K={p for p in U if sum(p)%q==0}; outside=sorted(set(U)-K)
    check(q,K,'K2')
    for size in (q, len(outside)//10, len(outside)//2): check(q,K|set(rng.sample(outside,size)),f'random+{size}')
    # Remove the transverse stars on the q-2 empty levels of a repeated line.
    # Coordinates 1,...,n-1 are transverse; levels 1,2 are retained.
    S={p for p in U if p[0] in (1,2) or sum(v!=0 for v in p[1:])>=2}
    check(q,S,'repeat')
    # At zero exactly two directions occupied; all other 2-faces there heavy.
    S={p for p in U if sum(v!=0 for v in p)>=2 or (sum(v!=0 for v in p)==1 and (p[0]!=0 or p[1]!=0))}
    check(q,S,'two')
print('ALL ASSERTIONS PASSED')

```

### Rohoutput

```text
q=3 K2: N=81 d=54 H=270 W=4860 D=0 E=0 need=1620; Wmax/unit=18/18; target=36/36; c1=0/6 c2+=0/3; line-max=0/6; Q4=OK
q=3 random+3: N=84 d=57 H=270 W=5040 D=0 E=0 need=1620; Wmax/unit=18/18; target=36/36; c1=0/6 c2+=0/3; line-max=0/6; Q4=OK
q=3 random+16: N=97 d=70 H=270 W=5820 D=0 E=0 need=1620; Wmax/unit=18/18; target=48/54; c1=0/6 c2+=0/3; line-max=0/6; Q4=OK
q=3 random+81: N=162 d=135 H=270 W=9720 D=0 E=0 need=1620; Wmax/unit=18/18; target=96/126; c1=0/6 c2+=0/3; line-max=0/6; Q4=OK
q=3 repeat: N=234 d=207 H=270 W=14028 D=6 E=0 need=1614; Wmax/unit=13.71/18; target=54/90; c1=6/6 c2+=0/3; line-max=6/6; Q4=OK
q=3 two: N=236 d=209 H=270 W=14148 D=6 E=3 need=1617; Wmax/unit=13.71/18; target=96/126; c1=0/6 c2+=3/3; line-max=3/6; Q4=OK
q=4 K2: N=1024 d=768 H=3840 W=184320 D=0 E=0 need=46080; Wmax/unit=32/32; target=96/96; c1=0/10 c2+=0/6; line-max=0/20; Q4=OK
q=4 random+4: N=1028 d=772 H=3840 W=185040 D=0 E=0 need=46080; Wmax/unit=32/32; target=96/96; c1=0/10 c2+=0/6; line-max=0/20; Q4=OK
q=4 random+307: N=1331 d=1075 H=3840 W=239580 D=0 E=0 need=46080; Wmax/unit=32/32; target=168/192; c1=0/10 c2+=0/6; line-max=0/20; Q4=OK
q=4 random+1536: N=2560 d=2304 H=3840 W=460800 D=0 E=0 need=46080; Wmax/unit=28.8/32; target=192/224; c1=0/10 c2+=0/6; line-max=0/20; Q4=OK
q=4 repeat: N=4064 d=3808 H=3840 W=731480 D=20 E=0 need=46060; Wmax/unit=25.85/32; target=128/224; c1=10/10 c2+=0/6; line-max=20/20; Q4=OK
q=4 two: N=4083 d=3827 H=3840 W=734904 D=24 E=6 need=46074; Wmax/unit=25.71/32; target=360/448; c1=0/10 c2+=6/6; line-max=6/20; Q4=OK
ALL ASSERTIONS PASSED
```

**Auswertung:** `Wmax/unit` ist max_G w_G/(m_G−1), verglichen mit 2q²; `target` ist die Last auf der bevorzugten G relativ zu ihrer Kapazität. `c1` bzw. `c2+` sind die maximal beobachteten Zellvielfachheiten bei t=1 bzw. t≥2, verglichen mit binom(n−1,2) bzw. binom(n−2,2); `line-max` ist die größte Zahl (p,F) je wiederholter Gerade relativ zu (q−2)binom(n−1,2). Die Extremwerte werden bei q=3,4 tatsächlich erreicht: Wandlast pro Einheit 18 bzw. 32, wiederholte Gerade 6 bzw. 20 und t=2-Zelle 3 bzw. 6. K2 reproduziert beide Gate-0-Werte von M3 (W=4860/184320; Bedarf=1620/46080). Alle Assertions bestanden.

## 5. Abbruch

Ein Durchgang abgeschlossen. Die Vielfachheiten sind explizit beschränkt, aber nicht mit q-unabhängigen Faktoren; selbst die feinere Wandbilanz macht die globale Ungleichung als d-Schranke leer. Die bedingte ω-Fassung wurde getrennt als Folgerung von Q4/Satz T ausgewiesen. Keine neue Konstantenverbesserung, keine weitere Untersuchung von Lemma S oder D4′, keine Literaturrecherche und keine Repo-Änderung.

**Schlusssatz:** Die globale Komplementfassung liefert keine neue Untergrenze, weil schon ihre bewiesene Wandkapazität jede lokale Forderung dominiert; ω folgt nur unter der zusätzlich vorausgesetzten Bedingung verschwindender überschussgewichteter relativer Gittereffizienz (etwa s̄/q→0), die bereits Q4 oder Satz T ausnutzen und die das Komplementlemma hier nicht erzwingt.
