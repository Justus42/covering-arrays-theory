# Gegenlese Rang 7 gewichtet — Nr. 76, 77 und 79

**Datum:** 11.12.2026. **Prüfer:** ChatGPT, unabhängig vom Autor der geprüften Lieferung. **Lesestand:** `Justus42/covering-arrays-theory`, `claude/zt-rang7 @ def31a69bf09c614513a9781867a3a4736639589` ([Commit](https://github.com/Justus42/covering-arrays-theory/commit/def31a69bf09c614513a9781867a3a4736639589)). Die fünf Blob-SHAs der zuerst über den Branch gelesenen Dateien wurden anschließend gegen diesen festen Commit geprüft; alle stimmen überein. Keine Repo-Änderung.

| Teilfrage | Urteil | vorgeschlagene Belegart | Stelle |
|---|---|---|---|
| 1: Lemma S (Nr. 77) | **richtig**, einschließlich Wegfall von +1 ab u=3 | B | §1 |
| 2: Satz G (Nr. 77) | **richtig**, h darf q-abhängig sein; Überdeckung muss für das jeweilige h gelten | B | §2 |
| 3: Nr. 76 | **richtig in der Schranke; reparierbare Formulierung** über seltene Frequenzen (G statt aller m<h) | B nach Präzisierung | §3 |
| 4a: F₂-verdrehte Lage | **richtig** für q=2^e≥8 | B | §4.1 |
| 4b: notwendige Bedingung Nr. 79 | **richtig**; allgemeiner Rang-7-Schluss weiterhin offen | B für notwendige Bedingung, offen für Z-T | §4.2 |
| 4c: Momentkurve | nur Skizze, nicht abgenommen | C | §4.3 |
| 5: eigener Code | **PASS**, exakte Rechnung q=3,4,8; explizites Gegenbeispiel zur wörtlichen Überdehnung von Nr. 76 | exakte endliche Kontrolle | §5, Anhänge |

**Gesamturteil:** Nr. 77 und die notwendige Bedingung in Nr. 79 können auf B gesetzt werden. Nr. 76 ebenfalls, wenn im Abnahmetext die Frequenzmenge ausdrücklich als G definiert wird. Die untere Schranke selbst ist unverändert richtig. Kein allgemeiner Z-T-Beweis, kein FT-R oder KV-L hinzugefügt. Die Abbruchregel greift nicht, da die festgestellte Ungenauigkeit unmittelbar reparierbar ist.

**Lesebasis:** alle Links auf dem geprüften Commit:
- [Auftrag](https://github.com/Justus42/covering-arrays-theory/blob/def31a69bf09c614513a9781867a3a4736639589/docs/fernziel/AUFTRAG_CHATGPT_GEGENLESE_RANG7G.md)
- [Fable, Rang 7 gewichtet, vollständig](https://github.com/Justus42/covering-arrays-theory/blob/def31a69bf09c614513a9781867a3a4736639589/docs/fernziel/claude/R3_TQ_RANG7_GEWICHTET_FABLE.md)
- [FT, §1 und Testzeugen](https://github.com/Justus42/covering-arrays-theory/blob/def31a69bf09c614513a9781867a3a4736639589/docs/fernziel/R3_TQ_MOONSHOT_TOMOGRAPHIE_CHATGPT.md)
- [Rang 7 Moment, §3](https://github.com/Justus42/covering-arrays-theory/blob/def31a69bf09c614513a9781867a3a4736639589/docs/fernziel/R3_TQ_RANG7_MOMENT_CHATGPT.md)
- [ZT-Abnahme, Nachtrag 4](https://github.com/Justus42/covering-arrays-theory/blob/def31a69bf09c614513a9781867a3a4736639589/docs/fernziel/R3_TQ_ZT_ABNAHME_CLAUDE.md)

## 1. Lemma S

Notation: H=F_q^d, D deduplizierte Sekantenrichtungen, W eine 0/1-Punktmenge, die alle D-Geraden trifft. A=q^(d−1), δ=|W|−A, F=1_W−1/q, unnormierte Fouriertransformation, X=|Fhat|² und E das Mittel über q^d Frequenzen einschließlich Null. FT liefert

```
EX=S=(1−1/q)A+(1−2/q)δ,
E[X 1_{v^⊥}]≤(q−1)δ/q,
E(mX)≤k(q−1)δ/q,   m≥1,   X≤δ².
```

**Schritte 1–3.** Sei U ein u-dimensionaler Unterraum, u≥1, D_U⊆D∩P(U). Bei leerem D_U ist die Behauptung trivial. Sonst trifft W in jeder Nebenklasse y+U sämtliche Geraden einer festen Richtung aus D_U; diese zerlegen y+U in q^(u−1) disjunkte Geraden. Daher δ_y≥0 und Σδ_y=δ. Die Zerlegung H=U⊕Y und Parseval in Y ergeben exakt

`E[X 1_{Φ(D_U)}] = q^(−u) Σ_y Σ_{g∈Γ} |Fhat_y(g)|²`,

wobei Γ=∪_{v∈D_U} v^⊥ im Dual von U. Für g∈Γ wähle eine Richtung v mit g(v)=0. Die Summation von F entlang v-Geraden ergibt den nichtnegativen Geradenüberschuss |W_y∩ℓ|−1. Dessen Gesamtmasse ist δ_y; die Charakterwerte haben Betrag 1. Somit |Fhat_y(g)|≤δ_y. Insbesondere funktioniert dies auch für Erweiterungskörper und g=0.

**Schritt 4.** Alle drei Schranken stimmen. Die erste folgt durch |Γ|≤q^u. Die zweite folgt durch Parseval über sämtliche q^u Frequenzen der Scheibe:

`Σ_g |Fhat_y(g)|² = q^u [q^(u−1)(1−1/q)+(1−2/q)δ_y]`.

Hier ist F tatsächlich 1_W−1/q; für ein beliebiges vorzeichenbehaftetes Maß wäre diese Identität nicht verfügbar. Für die dritte Schranke gilt in jeder Scheibe 0≤E_v≤q−1, ΣE_v=δ_y. Der FT-(2)-Schluss in Dimension u gibt die obere Schranke q^(u−1)(q−1)δ_y je Richtung. Man summiert über D_U; Überlappungen können nur zu einer Überschätzung führen.

**Schritte 5–6.** Schreibe M=q^(u−1), t=δ_y. Für t≤√M+1 ist t²≤(√M+1)t; für t≥√M+1 ist M+t≤(√M+1)t, denn M≤√M t. Dies genügt für den allgemeinen Faktor. Schärfer: Wenn u≥3, so √M≥q≥q−2. Für t≤√M gilt t²≤√M t. Für t≥√M gilt

```
(√M−1+2/q)t ≥ (√M−1+2/q)√M
             = M−(1−2/q)√M
             ≥ M(1−1/q).
```

Die letzte Ungleichung ist äquivalent zu √M≥q−2. Also ist auch im zweiten Ast M(1−1/q)+(1−2/q)t≤√M t. Summation über y, Division durch q^u und Kombination mit Schranke (c) liefern genau

`E[X 1_{Φ(D_U)}] ≤ δ min{k_U(1−1/q), q^((u−1)/2)+1}`,

mit Wegfall von +1 für u≥3. Für u=1 liefert der Richtungsfaktor FT (2). Für U=H erhält man die H-Skala; das ist keine Identität mit S≤δ², sondern eine Aussage derselben Größenordnung für die daraus folgenden Untergrenzen. **Abnahme B.**

## 2. Satz G

Für jedes feste q und jede reelle Schwelle h>0 setze L={f:m(f)<h}. Die Voraussetzung ist L⊆∪_i Φ(D_i), wobei jedes D_i⊆D in U_i liegt. Dann folgt ohne Disjunktheitsannahme aus Nichtnegativität:

`E[X 1_L] ≤ Σ_i E[X 1_{Φ(D_i)}] ≤ δ Σ_i κ_i`.

Auf dem Komplement gilt X≤mX/h, somit `E[X 1_{L^c}] ≤ k(q−1)δ/(qh)`. Addition ergibt exakt die behauptete Ungleichung. Die Normierung und der Faktor q im Nenner stimmen. h darf mit q wachsen, da die Aussage punktweise für jedes q und jedes h bewiesen wird. Das garantiert aber keine kostengünstige Überdeckung bei wachsendem h; diese muss gesondert nachgewiesen werden. Ist h≤1, ist L leer. Überdecken D_i ganz D, gilt wegen m≥1 die Überdeckung aller Frequenzen und der zweite Term entfällt. **Abnahme B.**

## 3. Nr. 76: Lage Nr. 73

### 3.1 Richtungs- und Frequenzgeometrie

Mit U=<e₁,e₂,e₃> und den beiden Kernmengen S'e₁ sowie e₃+Se₂ aus Nr. 73 erhält man zwei interne Richtungen und |S'||S|=q²/4−q verschiedene Querrichtungen: Die e₃-Koordinate normalisiert jede eindeutig. Jeder der drei Zusatzpunkte liefert q−2 verschiedene Richtungen zu Kernpunkten; die drei Gruppen sind nach ihrer jeweils einzigen nichtnull Außenkoordinate unterscheidbar. Drei weitere Richtungen verbinden die Zusatzpunkte paarweise. Folglich

`k_U=q²/4−q+2, |D\D_U|=3(q−2)+3=3q−3, k=q²/4+2q−1`.

Für G=H*\Φ(D_U) müssen a,b beide nichtnull sein. Der Kern ist unter f genau dann injektiv, wenn die beiden Wertemengen aS' und c+bS disjunkt sind. Für a=b≠0 ist das genau c∉aS. Für a≠b sind aS,bS verschiedene additive F₂-Hyperebenen: schreibt man S=ker Tr(σ·), haben sie die verschiedenen nichtnull Spurkoeffizienten σ/a und σ/b. Ihre Summe ist F_q, ihre Schnittgröße q/4. Folglich hat jedes c genau q/4 Darstellungen als Summe aus aS und bS. Das Entfernen zweier Elemente aus S kann höchstens zwei Darstellungen beseitigen. Für q≥16 bleibt mindestens eine, also liegt kein solches f in G. Für q=8 ist lediglich die Inklusion der angegebenen Teilmenge in G gesichert; Fable beansprucht auch nur diese.

Auf G sind die q−2 Kernwerte paarweise verschieden. Jeder Zusatzpunkt erzeugt höchstens eine Kollision mit dem Kern, unter drei Zusatzpunkten gibt es höchstens drei kollidierende Paare. Somit 1≤m≤6 auf G. Wegen m≥1 annulliert jedes f∈G mindestens eine Richtung außerhalb U, und keine in U.

**Präzisierung zwingend:** Die Formulierung in Kopfzeile und Abnahme „die seltenen Frequenzen annullieren nur die 3q−3 Richtungen durch e₄,e₅,e₆“ ist für alle Frequenzen kleiner Multiplizität wörtlich falsch. Beispiel: q=8, F₈=F₂[α]/(α³+α+1), S={0,2,4,6}, S'={0,2} in binärer Polynomkodierung. Die Frequenz f=(0,1,1,2,4,6) hat m=1, annulliert ausschließlich e₁ und gehört nicht zu G. Die zwei Punkte von C₁ haben Wert 0, C₂ hat Werte 1+S, die drei Zusatzwerte liegen verschieden in S\{0}. Dies ist keine Widerlegung der Energiebilanz, die G und G^c separat behandelt. Reparatur in wenigen Worten: „Die Frequenzen in G, welche keine Kernrichtung annullieren, annullieren ausschließlich die 3q−3 Außenrichtungen.“ Der Code bestätigt das Gegenbeispiel.

### 3.2 Energie und Schranke

Wegen G⊆∪_{v∈D\D_U} v^⊥ liefert FT (2)

`E[X 1_G]≤3(q−1)²δ/q`.

Für G^c=Φ(D_U) gilt Lemma S mit u=3, also `E[X 1_{G^c}]≤qδ`. Summation und FT (4) ergeben

```
S ≤ (q+3(q−1)²/q)δ = (4q²−6q+3)δ/q,
(q−1)q⁵+(q−2)δ ≤ (4q²−6q+3)δ,
δ ≥ (q−1)q⁵/(4q²−7q+5).
```

Der Nenner ist positiv. Vergleich mit q⁴/4 durch Kreuzmultiplikation ergibt 4q(q−1)>4q²−7q+5 genau dann, wenn 3q>5. Daher strikt δ>q⁴/4. Für Rang 7 ist s/(b/q²)=δ/q³>q/4, also kein W im Fenster δ≤C₀q³ für q≥4C₀. Die Schlussfolgerung gilt nicht bloß für die konkrete Zweierpotenzfamilie; für den im Prüftext genannten Dreiraumtyp benötigt die Energiebilanz lediglich die Kernrichtungen in einem Dreiraum und höchstens 3q−3 zusätzliche Richtungen. Die separat überprüfte Charakterisierung von G benötigt hingegen die konkrete Zweierpotenzlage.

Exakte reelle Schranken (keine Aufrundung): q=8: 229376/205; q=16: 15728640/917. Die im Original angegebenen ganzzahligen Konsequenzen sind korrekt, weil δ ganzzahlig ist. FT (7) allein liefert bei q=8 229376/211. Der zweite Weg im Prüftext bleibt eine Skizze; er ist für den Nachweis nicht erforderlich. **Nr. 76: B nach sprachlicher Präzisierung.**

## 4. Weitere Prüflagen und Nr. 79

### 4.1 F₂-verdrehte Lage

Setze q=2^e≥8 und S=ker Tr(σ·), σ≠0. Differenzen innerhalb jeder der beiden Graphen sind (r,r²) für r∈S\{0}; wegen der Proportionalitätsschranke λ²=λ für λ≠0 ergeben verschiedene r verschiedene Richtungen. Folglich q/2−1 pro Graph. Die q²/4 Querrichtungen sind durch die e₅-Koordinate eindeutig normiert, und die q Richtungen zum Zusatzpunkt e₆ sind durch dessen Koordinate normiert. Die vier Gruppen sind disjunkt. Somit k=q²/4+2q−2.

Für den behaupteten Zählweg setze β≠0 und a₁,b₁≠0, a₂=βa₁², b₂=βb₁². Die F₂-lineare Abbildung y↦y+βy² auf F_q hat Kern {0,1/β}. Die Bedingung Tr(σ/(βa₁))=1 sagt, dass 1/β nicht in a₁S liegt. Also ist die Einschränkung auf a₁S injektiv. Ihr Bild hat q/2 Elemente und liegt in ker Tr(β·), denn Tr(βy+(βy)²)=0. Daher ist das Bild genau diese Hyperebene. Entsprechend für b₁S. Die zusätzliche Bedingung Tr(βc)=1 verschiebt das zweite Bild auf die andere Nebenklasse. Die q Kernwerte sind also paarweise verschieden und erschöpfen F_q. Der Zusatzwert w kollidiert mit genau einem Kernwert: m=1. Für jedes β gibt es q/2 Möglichkeiten für a₁ (Inverse und Multiplikation permutieren die nichtnull Elemente), q/2 für b₁, q/2 für c und q für w. Die Parameter sind aus der Frequenz rekonstruierbar, insbesondere β=a₂/a₁². Anzahl genau (q−1)q⁴/8 und damit qP(m<2)≥(q−1)/(8q).

Die Anzahl annullierter Querrichtungen ist die Lösungszahl einer F₂-affinen Gleichung in S×S: L_a(s)+L_b(t)=c. Die Definitionsmenge hat q²/4 Elemente, die Bildgröße ist höchstens q. Jede nichtleere Faser hat daher mindestens q/4 Elemente. Für h=q/4 können Frequenzen mit m<h keine Querrichtung annullieren. Wegen m≥1 annullieren sie eine Richtung aus den beiden Zweiräumen oder eine der q Richtungen zu e₆. Satz G mit Lemma S (u=2) und den q einzelnen Richtungen liefert

```
S/δ ≤ 2(√q+1) + (q−1) + k(q−1)/(q·(q/4)),
k(q−1)/(q·(q/4)) = q+7−16/q+8/q² ≤ q+7.
```

Also S≤(2q+2√q+8)δ. Da S≥(q−1)q⁴, ist δ≥(q−1)q⁴/(2q+2√q+8) wie behauptet. Keine Aufrundung. Der unterdrückte lineare Term (1−2/q)δ ist nichtnegativ. Die Skalierung ist asymptotisch q⁴/2.

Zur beiläufigen Aussage über kleine Unterräume: Ein Unterraum der Dimension höchstens vier schneidet den Fünfraum der Querrichtungen in einem echten Unterraum, also gelten dort die Koordinaten einer nichttrivialen linearen Gleichung. Für die normierten Querrichtungen ist das eine Gleichung A s+B s²+C t+D t²+E=0. Ist mindestens ein nichtkonstanter Koeffizient ungleich null, kann man bei festem jeweils anderem Parameter höchstens zwei Lösungen haben. Sind alle vier null, gibt es wegen E≠0 keine Lösung. Damit ist sogar die angegebene großzügige Schranke 2q gesichert. Dies ist nur die Nachrechnung der beiläufigen Aussage, kein neuer Satz beansprucht. Die kostengünstige Überdeckung erfolgt hier nicht über die Querrichtungen, sondern über das Komplement. **Abnahme B für den F₂-verdrehten Fall.**

### 4.2 Notwendige Bedingung Nr. 79

Sei C₀>0, d=6, δ≤C₀q³ und h=2C₀. Es wird hier mit genau q+1 Kernpunkten gearbeitet (oder einer entsprechend gewählten Teilmenge), daher k≤q(q+1)/2. Für den hohen Ast liefert FT (6)

```
E[X 1_{m≥h}] ≤ k(q−1)δ/(qh)
             ≤ (q²−1)q³/4.
```

Wegen S≥(1−1/q)q⁵ folgt

```
E[X 1_{m<h}] ≥ (1−1/q)q⁵ − (q²−1)q³/4
             = (3/4−1/q)q⁵+q³/4
             > (3/4−1/q)q⁵.
```

Die strikte Ungleichung ist durch den positiven q³/4-Rest gerechtfertigt, nicht durch eine Rundung. Definiere D_h als Vereinigung sämtlicher von mindestens einer Frequenz mit m<h annullierter Richtungen. Wegen m≥1 überdecken deren Annullatoren den niedrigen Ast. FT (2) liefert `E[X 1_{m<h}]≤|D_h|(1−1/q)δ≤|D_h| C₀q³`. Kombination gibt exakt

`|D_h| > (3/4−1/q)q²/C₀`.

Ebenso X≤δ²≤C₀²q⁶, daher `P(m<h)>(3/4−1/q)/(C₀²q)`. Beide notwendigen Bedingungen stimmen, auch die Richtung des strikten Vergleichs. Sie sind keine hinreichenden Bedingungen für Existenz eines W. Für festes C₀ impliziert FT (7) im Fenster k=Ω(q²); bei festem h liefert FT (3) per Tschebyschow P(m<h)=O(1/q) für große q. Damit ist auch die im Prüftext genannte Größenordnung Θ(q⁵) der Ausnahmefrequenzen unter den Fensterannahmen konsistent. Die gewichtete Überdeckungsfrage für beliebige Rang-7-Lagen bleibt offen. Der Hinweis auf konzentrierte Richtungsenergie ist als Aussage über die einzelne Defektprojektion plausibel: konstante Vielfache eines Indikators von Nebenklassen eines Unterraums konzentrieren Fourierenergie auf dessen Annullator. Dies ist kein Nachweis der gemeinsamen Realisierbarkeit solcher Defekte durch W. **B für die notwendige Bedingung, offen für die allgemeine Aussage.**

### 4.3 Momentkurve; Nebenbefund

Die Momentkurvenpassage bleibt wie beauftragt nur Skizze. Insbesondere werden Wans Wertemengenschranke, ihre genauen Voraussetzungen sowie die für die Richtungsmultiplizität nötige Übersetzung hier nicht extern geprüft oder als bewiesen abgenommen. Kein Belegart-Upgrade für die Momentkurve.

Der bereits in Nr. 78/78a abgenommene Nebenbefund stimmt: aus FT (7) folgt S≤k(q−1)δ/q. Wegen S≥(q−1)A/q folgt δ≥A/k≥2A/[q(q+1)] bei k≤q(q+1)/2. Bei q=5,A=625,k=15 erhält man 500+3δ/5≤12δ, also δ≥2500/57 (gleich 5000/114); die ganzzahlige Konsequenz 44 ist korrekt. Keine neue Behauptung.

## 5. Eigene exakte Kontrollen

Ausgeführt mit Python und NumPy; keine Solver-Suche. Für die vorhandenen Zeugen q=3 und q=4 wurden die Punktlisten aus FT übernommen. Die Prüfgeometrie und die Fourierberechnung sind eigenständig implementiert. Die q=8-Lage benutzt F₂[x]/(x³+x+1), die konkrete Spurhyperebene S und deterministisch gewählte zwei Hyperebenen als W. Alle Linienquotienten wurden tatsächlich enumeriert und auf Belegung geprüft. Das ist nicht lediglich ein Test an willkürlichen spektralen Daten.

- q=3: exaktes Fourierquadrat aus der dritten Einheitswurzelrelation, 13 Unterraumtests.
- q=4 und q=8: exakter ganzzahliger Walsh-Hadamard-Transform mit Spur-Dualzuordnung; 25 bzw. 94 Unterraumtests (alle nichtleeren Koordinatenunterräume plus einzelne Richtungsgeraden; nicht sämtliche Unterräume und Teilmengen).
- Lemma S: der radikalische Term wird mittels rationaler Quadrierung geprüft; für u≥3 ohne +1. Alle getesteten Schranken und die Fourier-Gesamtenergie stimmen.
- Satz G: mehrere Schwellen mit Überdeckung durch die tatsächlich annullierten Einzelrichtungen. Zusätzlich Nr. 76 mit den beiden konkreten gewichteten Teilenergien. Bei q=8 gilt δ=28672; der Zeuge liegt weit außerhalb eines kleinen Z-T-Fensters. Kein Existenztest im kritischen Fenster und kein Beweis der allgemeinen Nr. 79 durch Enumeration. Die Beweise oben tragen unabhängig davon.
- F₂-verdrehte Geometrie q=8: sämtliche q⁶ Frequenzen geprüft; insbesondere 3584 durch die angegebenen Bedingungen parametrisierte Frequenzen mit m=1 sowie die alternative Quermultiplizität 0 oder mindestens 2. Kein zusätzlicher W-Test für diese Geometrie.
- Explizites Gegenbeispiel zur zu weit gefassten Aussage über alle seltenen Frequenzen: m=1 und ausschließlich e₁ annulliert; erwartungsgemäß bestätigt.

**Abbruch/Übergabe:** Alle geforderten Teilfragen sind erledigt. Keine irreparable Stelle. Die entscheidende Korrektur betrifft die Quantifizierung in Nr. 76, nicht die Ungleichung. Keine weitere Forschungsrichtung eröffnet. Keine Repo-Änderung.

## Anhang A — Vollständig ausgeführter Code

```python
from itertools import product, combinations
from fractions import Fraction as Q
from collections import Counter
from functools import reduce
import numpy as np

T3='0000 0012 0102 0201 0222 1002 1110 1221 2001 2022 2121 2211 2220'
T4='10221 00123 00231 23320 00312 00330 01001 01100 22110 01122 20130 01203 01313 02002 02013 12311 02233 13031 02121 03113 03210 22000 02020 00033 21030 10023 10032 10111 03232 10320 21300 11110 11202 12333 11231 10001 11321 22220 21021 22101 11011 12322 33110 12131 13103 13112 12201 13200 00303 20013 20200 20211 20222 20310 21012 03311 31200 21120 21223 33231 13121 03223 13301 22132 33303 02323 23133 23230 23302 01133 23331 30030 30102 30223 30311 31013 31121 11213 31332 32001 32133 32212 12030 33022 23010 22303 03003 32320'

def field(q):
    def mul(a,b):
        if q==3: return a*b%q
        z=0
        while b:
            if b&1: z^=a
            b>>=1; a<<=1
            if a&q: a^={4:7,8:11}[q]
        return z
    return np.array([[mul(a,b) for b in range(q)] for a in range(q)],dtype=np.int64)

def context(q,d):
    M=field(q); V=np.array(list(product(range(q),repeat=d)),dtype=np.int64)
    def dot(v):
        a=M[V,np.array(v)]
        return a.sum(axis=1)%q if q==3 else np.bitwise_xor.reduce(a,axis=1)
    def directions(C):
        D=set()
        for a,b in combinations(C,2):
            v=tuple((x-y)%q if q==3 else x^y for x,y in zip(a,b))
            p=next(x for x in v if x); inv=next(t for t in range(1,q) if M[t,p]==1)
            D.add(tuple(int(M[inv,x]) for x in v))
        return sorted(D)
    return M,V,dot,directions

def energy(q,d,M,V,dot,W):
    A=q**(d-1); delta=int(W.sum())-A
    if q==3:
        X=[]
        for f in V:
            h=np.bincount(dot(f)[W],minlength=q); a,b,c=map(int,h)
            X.append(delta**2 if not any(f) else a*a+b*b+c*c-a*b-a*c-b*c)
        return np.array(X,dtype=np.int64)
    # W is indexed lexicographically by field coordinates; binary FWHT.
    z=W.astype(np.int64); n=len(z); s=1
    while s<n:
        a=z.reshape(-1,2*s); x=a[:,:s].copy(); y=a[:,s:].copy()
        a[:,:s]=x+y; a[:,s:]=x-y; s*=2
    z[0]-=A
    def trace(a):
        t=a; b=a
        for _ in range(q.bit_length()-2):
            b=int(M[b,b]); t^=b
        assert t in (0,1); return t
    dual=np.array([sum(trace(int(M[a,1<<j]))<<j for j in range(q.bit_length()-1)) for a in range(q)])
    ids=dual[V] @ np.array([q**i for i in reversed(range(d))])
    return z[ids]**2

def verify(q,d,C,W,label):
    M,V,dot,directions=context(q,d); D=directions(C); A=q**(d-1); n=len(V); delta=int(W.sum())-A
    # Verify actual line coverage by quotient representatives.
    for v in D:
        j=next(i for i,t in enumerate(v) if t); a=V[W]; b=M[a[:,j,None],np.array(v)]
        p=(a-b)%q if q==3 else a^b
        keys=p @ np.array([q**i for i in reversed(range(d))]); cnt=np.unique(keys,return_counts=True)[1]
        assert len(cnt)==A and cnt.min()>=1 and cnt.max()<=q
    X=energy(q,d,M,V,dot,W); annih=np.array([dot(v)==0 for v in D]); m=annih.sum(axis=0)
    S=Q(int(X.sum()),n); assert S==Q((q-1)*A+(q-2)*delta,q)
    assert m.min()>=1 and X.max()<=delta**2
    assert Q(int((m*X).sum()),n)<=Q(len(D)*(q-1)*delta,q)
    # All coordinate subspaces, plus all direction lines. Exact radical comparison.
    tests=0; sharp=0
    def check_slice(ids,u):
        nonlocal tests,sharp
        E=Q(int(X[annih[ids].any(axis=0)].sum()),n)
        assert E<=Q(len(ids)*(q-1)*delta,q)
        root_test=E if u>=3 else max(Q(0),E-delta)
        assert root_test**2<=q**(u-1)*delta**2
        tests+=1; sharp+=int(u>=3)
    for u in range(1,d+1):
        for I in combinations(range(d),u):
            ids=[j for j,v in enumerate(D) if all(not v[i] for i in range(d) if i not in I)]
            check_slice(ids,u)
    for i in range(len(D)): check_slice([i],1)
    # G and Nr79 energy splits at several thresholds; conditional Nr79 only if window holds.
    for h in (1,2,4,q,2*delta//q**3+1):
        low=m<h; ids=np.where(annih[:,low].any(axis=1))[0]
        El=Q(int(X[low].sum()),n); Eh=S-El
        assert El<=Q(len(ids)*(q-1)*delta,q)
        assert Eh<=Q(len(D)*(q-1)*delta,q*h)
        assert S<=Q(len(ids)*(q-1)*delta,q)+Q(len(D)*(q-1)*delta,q*h)
    print(f'{label}: q={q} d={d} k={len(D)} N={int(W.sum())} delta={delta} EX={S}')
    print(f'  all lines, Fourier, Lemma S: PASS ({tests} slices, {sharp} without +1); G: PASS')
    return V,D,X,annih,m,delta,S

for q,T in [(3,T3),(4,T4)]:
    d=q; M,V,dot,directions=context(q,d)
    C=[(0,)*d]+[tuple(int(i==j) for i in range(d)) for j in range(d)]
    pts=[tuple(map(int,t)) for t in T.split()]
    for p in pts:
        assert (sum(p)%q if q==3 else reduce(int.__xor__,p))==0
    pts={p[:-1] for p in pts}; W=np.array([tuple(x) in pts for x in V])
    verify(q,d,C,W,'repo witness')

q=8; d=6; M,V,dot,directions=context(q,d)
e=[tuple(int(i==j) for i in range(d)) for j in range(d)]
def tr(a): return a^int(M[a,a])^int(M[M[a,a],M[a,a]])
S0=[a for a in range(q) if tr(a)==0]; Sp=S0[:2]; c=next(a for a in range(q) if a not in S0)
C=[(s,0,0,0,0,0) for s in Sp]+[(0,t,1,0,0,0) for t in S0]+e[3:]
D=directions(C); f=(1,1,c,0,1,2)
# deterministic second hyperplane avoiding all directions killed by f
F=[v for v in D if dot(v)[sum(a*q**i for i,a in enumerate(f[::-1]))]==0]
mask=np.ones(len(V),dtype=bool)
for v in F: mask &= dot(v)!=0
g=tuple(int(x) for x in V[np.flatnonzero(mask)[0]])
W=(dot(f)==0)|(dot(g)==0)
V,D,X,annih,m,delta,S=verify(q,d,C,W,'Nr73 two hyperplanes')
U=[i for i,v in enumerate(D) if not any(v[3:])]; G=~annih[U].any(axis=0); n=len(V)
EG=Q(int(X[G].sum()),n); EC=S-EG
assert len(U)==q*q//4-q+2 and len(D)-len(U)==3*q-3
assert m[G].min()>=1 and m[G].max()<=6
assert EG<=Q(3*(q-1)**2*delta,q) and EC<=q*delta
assert delta>=Q((q-1)*q**5,4*q*q-7*q+5)
print(f'  S0={S0}, Sp={Sp}, f={f}, g={g}, |DU|={len(U)}, |Doutside|={len(D)-len(U)}, |G|={int(G.sum())}')
print(f'  EG={EG}, EGc={EC}, max_m_G={int(m[G].max())}: PASS')
# Counterexample to the literal assertion that ALL rare frequencies kill only external directions.
z=(0,1,c,*[a for a in S0 if a][:3]); idx=sum(a*q**i for i,a in enumerate(z[::-1]))
assert m[idx]==1 and not G[idx]
print(f'  rare f={z}, m={int(m[idx])}, in_G={bool(G[idx])}, killed={[D[i] for i in np.flatnonzero(annih[:,idx])]}')
# q=8 F2-twisted geometry: exhaust all frequencies, independent of W.
C=[(s,int(M[s,s]),0,0,0,0) for s in S0]+[(0,0,t,int(M[t,t]),1,0) for t in S0]+[e[5]]
D=directions(C); cross=[i for i,v in enumerate(D) if v[4] and not v[5]]
# Cross directions may have leading entry !=1 after normalization; membership by coordinates is enough.
annih=np.array([dot(v)==0 for v in D]); m=annih.sum(axis=0); mc=annih[cross].sum(axis=0)
assert len(D)==q*q//4+2*q-2 and len(cross)==q*q//4
assert np.all((mc==0)|(mc>=q//4))
count=0
for beta in range(1,q):
    for a,b,z,w in product(range(1,q),range(1,q),range(q),range(q)):
        ia=next(i for i in range(1,q) if M[i,M[beta,a]]==1)
        ib=next(i for i in range(1,q) if M[i,M[beta,b]]==1)
        if tr(ia)==tr(ib)==tr(int(M[beta,z]))==1:
            fv=(a,int(M[beta,M[a,a]]),b,int(M[beta,M[b,b]]),z,w)
            ix=sum(v*q**i for i,v in enumerate(fv[::-1])); assert m[ix]==1; count+=1
assert count==(q-1)*q**4//8
print(f'F2-twisted q={q}: k={len(D)} cross={len(cross)} cross multiplicities={sorted(set(mc.tolist()))}; specified m=1 count={count}: PASS')
for q in (8,16):
    L=Q((q-1)*q**5,4*q*q-7*q+5); k=q*q//4+2*q-1
    L7=Q((q-1)*q**5,k*(q-1)-(q-2))
    assert L>Q(q**4,4)
    print(f'Nr76 q={q}: bound={L}, FT(7)={L7}')
print('Nr78a: ',Q(5000,114),sep='')
```

## Anhang B — Unveränderte Rohausgabe (stdout und stderr)

```text
repo witness: q=3 d=3 k=6 N=13 delta=4 EX=22/3
  all lines, Fourier, Lemma S: PASS (13 slices, 1 without +1); G: PASS
repo witness: q=4 d=4 k=10 N=88 delta=24 EX=60
  all lines, Fourier, Lemma S: PASS (25 slices, 5 without +1); G: PASS
Nr73 two hyperplanes: q=8 d=6 k=31 N=61440 delta=28672 EX=50176
  all lines, Fourier, Lemma S: PASS (94 slices, 42 without +1); G: PASS
  S0=[0, 2, 4, 6], Sp=[0, 2], f=(1, 1, 1, 0, 1, 2), g=(0, 0, 0, 1, 1, 1), |DU|=10, |Doutside|=21, |G|=43008
  EG=25088, EGc=25088, max_m_G=6: PASS
  rare f=(0, 1, 1, 2, 4, 6), m=1, in_G=False, killed=[(1, 0, 0, 0, 0, 0)]
F2-twisted q=8: k=30 cross=16 cross multiplicities=[0, 2, 4, 8, 16]; specified m=1 count=3584: PASS
Nr76 q=8: bound=229376/205, FT(7)=229376/211
Nr76 q=16: bound=15728640/917, FT(7)=15728640/1411
Nr78a: 2500/57
```
