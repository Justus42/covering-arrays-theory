# R3 – Gegenlesung K3, Gruppenlemma und Symmetriebrechung

**Datum:** 08.12.2026. **Rolle:** unabhängiger Gegenleser (ChatGPT), ein Durchgang.

**Lesebasis:** `Justus42/covering-arrays-theory`, `main`, ausschließlich die im Auftrag bezeichneten Textstellen:

- [`AUFTRAG_R3_K3_GEGENLESE.md`](https://github.com/Justus42/covering-arrays-theory/blob/main/docs/fernziel/auftraege/AUFTRAG_R3_K3_GEGENLESE.md), Blob `98fca9094427400e69034ad8852f19d80d8d20c3`.
- [`IDEEN_R3R4_BEWERTUNG_CLAUDE.md`](https://github.com/Justus42/covering-arrays-theory/blob/main/docs/fernziel/IDEEN_R3R4_BEWERTUNG_CLAUDE.md), §2.4, Z. 71–88, Blob `d93e83e57a7f405054344a4657ea452f001e12c8`.
- [`R3R4_RECHNUNG.md`](https://github.com/Justus42/covering-arrays-theory/blob/main/docs/fernziel/R3R4_RECHNUNG.md), §A2.1, Z. 73–85, und §A1.2, Z. 35–42, Blob `427fa6c94c98d7412b2d79280050754866ae7843`.

Die GitHub-Abfrage lieferte die Blob-SHAs, keinen gemeinsamen Commit-SHA. Die Abschnitte wurden aus den abgerufenen Dateien vor der inhaltlichen Prüfung herausgefiltert; keine anderen Abschnitte oder Dateien wurden inhaltlich ausgewertet. Keine Literaturrecherche, keine SAT-Rechnung, keine unabhängige DRAT-Prüfung, keine Repo-Änderung. Der im Auftrag ausdrücklich gegebene neuere Befund `M_5(3)=5` wird als Prämisse übernommen; der ältere Zwischenstand in §2.4 wird dadurch nicht als Widerspruch gewertet.

## Ergebnisübersicht

| Teilfrage | Urteil | Kernpunkt |
|---|---|---|
| 1. K3 ⇐ | richtig | Nullen löschen, freie Koordinaten in der richtigen Reihenfolge einsetzen. |
| 2. K3 ⇒ | richtig | Endliche simultane Ramsey-Homogenisierung, danach Kompaktheit; die Skizze lässt sich lückenlos ausschreiben. |
| 3. Gruppenlemma | richtig für die volle Palette `H\\G`; falsch ohne diese Präzisierung | Für die tatsächlich angenommenen Farben genügt und ist notwendig die Bedingung in `K=⟨S⟩` mit `H∩K`. |
| 4. Folgerung `q=3` | richtig mit einem Schließlich-Quantor | `p(3)=5` und `p_n(3)=5` für alle hinreichend großen `n`; keine Aussage `p_5(3)=5` aus K3 allein. |
| 5. `vp`/`vpl` | richtig | Beide Normalformen sind gleichzeitig erreichbar. |

## 1. K3, Richtung ⇐ — richtig

Setze `[q]={0,1,…,q−1}` und `L={1,…,q−1}`. Schreibe `ε` für das leere Wort und `L*` für alle endlichen Wörter einschließlich `ε`.

Sei `χ:L*→[M]` eine Färbung, für die jede Familie

\[
F(\alpha,\beta,\gamma)=\{\alpha x\beta y\gamma:x,y\in L\cup\{\varepsilon\}\}
\]

alle `M` Farben trägt. Definiere `c_n:[q]^n→[M]`, indem man alle Nullen eines Vektors löscht und das verbleibende Wort mit `χ` färbt.

In einer beliebigen Koordinaten-2-Fläche seien die beiden freien Koordinaten `i<j`. Die festgelegten Symbole vor `i`, zwischen `i` und `j` sowie nach `j` ergeben nach Löschen ihrer Nullen genau drei Wörter `α,β,γ`. Ein freies Symbol `0` liefert das leere Wort, jedes andere Symbol den entsprechenden Buchstaben. Das Bild der gesamten Fläche unter der Löschabbildung ist daher exakt `F(α,β,γ)`. Mögliche Mehrfachdarstellungen eines Wortes ändern nichts an der Menge der Farben.

Folglich trägt jede Koordinaten-2-Fläche alle `M` Farben. Für jedes `n≥2` gilt `p_n(q)≥M`, damit `p(q)≥M`. Für `n<2` wäre die Flächenbedingung lediglich leer; dieser Randfall ist für den Grenzwert irrelevant.

## 2. K3, Richtung ⇒ — richtig; ausgeschriebener Beweis

### 2.1 Endlicher Extraktionssatz

Für ganze Zahlen `q≥2`, `M≥1`, `k≥2` bezeichne `R_j(s;r)` eine endliche Ramsey-Zahl mit folgender Konvention: Jede `r`-Färbung der `j`-elementigen Teilmengen einer Menge von mindestens `R_j(s;r)` Elementen besitzt eine homogene `s`-elementige Teilmenge. Es genügt irgendeine solche Zahl, nicht die kleinste.

Definiere rekursiv

\[
N_0=k,\qquad
N_j=R_j\bigl(N_{j-1};M^{(q-1)^j}\bigr)
\quad (j=1,\ldots,k),
\qquad N=N_k.
\]

Die Ramsey-Zahlen werden so gewählt, dass `N_j≥N_{j-1}`. Insbesondere liegen die Zielgrößen stets bei mindestens `k≥j`.

**Satz.** Für jedes `n≥N(k,M,q)` impliziert eine polychromatische `M`-Färbung von `[q]^n` bezüglich aller Koordinaten-2-Flächen die Lösbarkeit des Wortmodells über `L` mit Wortlängen `≤k` und `M` Farben. Also gilt für alle diese `n`:

\[
p_n(q)\ge M\ \Longrightarrow\ M_k(q)\ge M.
\]

Die Kontraposition lautet `M_k(q)<M ⇒ p_n(q)<M` für alle `n≥N(k,M,q)`. Dies ist ein hinreichender, nicht als optimal beanspruchter Schwellenwert.

### 2.2 Simultane Homogenität aller Worttypen

Sei `c:[q]^n→[M]` eine solche Färbung. Für `1≤j≤k`, eine geordnete `j`-Teilmenge `I={i_1<…<i_j}` von `[n]` und ein Wort `τ=(τ_1,…,τ_j)∈L^j` sei `v(I,τ)` der Vektor, dessen Eintrag an `i_r` gleich `τ_r` und dessen Eintrag an allen anderen Koordinaten gleich `0` ist.

Färbe die `j`-Teilmengen nicht nur für einen einzelnen Typ, sondern mit dem ganzen Farbvektor

\[
C_j(I)=\bigl(c(v(I,\tau))\bigr)_{\tau\in L^j}.
\]

Dies hat höchstens `M^{(q−1)^j}` verschiedene Werte. Beginne mit einer beliebigen `N_k`-elementigen Koordinatenmenge `A_k⊆[n]`. Wende Ramsey in absteigender Reihenfolge `j=k,k−1,…,1` an: Aus `A_j` mit `|A_j|=N_j` wähle `A_{j−1}⊆A_j` mit `|A_{j−1}|=N_{j−1}`, auf deren `j`-Teilmengen `C_j` konstant ist. Die bereits erzielte Homogenität für größere Teilmengengrößen bleibt unter Einschränkung erhalten.

Die resultierende Menge `A=A_0`, `|A|=k`, ist somit gleichzeitig homogen für sämtliche `C_j`, `1≤j≤k`, und damit für jeden einzelnen Typ `τ` der entsprechenden Länge. Die Farbe des Nullvektors (Typ der Länge null) bedarf keiner Ramsey-Anwendung.

Definiere auf `L^{≤k}`:

- `χ_k(ε)=c(0,…,0)`;
- für `τ∈L^j`, `1≤j≤k`, sei `χ_k(τ)=c(v(I,τ))` mit irgendeiner `j`-Teilmenge `I⊆A`.

Die Homogenität zeigt, dass diese Definition unabhängig von der Wahl von `I` ist. Insbesondere gilt: Jeder Vektor mit Träger in `A`, dessen Nichtnullsymbole in aufsteigender Koordinatenreihenfolge das Wort `τ` ergeben, hat Farbe `χ_k(τ)`.

### 2.3 Realisierung jeder Modellfamilie als Koordinaten-2-Fläche

Seien `α,β,γ` beliebig mit `a=|α|`, `b=|β|`, `d=|γ|` und `a+b+d≤k−2`. Wähle aus `A` genau `a+b+d+2` Koordinaten

\[
u_1<\cdots<u_{a+b+d+2}.
\]

Lege die Buchstaben von `α` in ihrer Reihenfolge auf `u_1,…,u_a`. Lasse `u_{a+1}` frei. Lege die Buchstaben von `β` auf `u_{a+2},…,u_{a+b+1}`. Lasse `u_{a+b+2}` frei. Lege die Buchstaben von `γ` auf `u_{a+b+3},…,u_{a+b+d+2}`. Fixiere alle anderen Koordinaten des ursprünglichen `n`-dimensionalen Würfels auf null (auch die unbenutzten Koordinaten in `A`). Leere Blöcke bedeuten jeweils, dass keine Buchstaben eingetragen werden.

Damit ist eine echte Koordinaten-2-Fläche konstruiert: Die beiden freien Stellen sind verschieden, liegen in `A` und stehen genau an den verlangten Positionen zwischen den drei Wortblöcken. Variieren die beiden freien Einträge unabhängig in `[q]`, so sind die Nichtnullworttypen exakt die Elemente von `F(α,β,γ)`. Das gilt auch bei leerem `β`, obwohl dann verschiedene Flächenpunkte denselben Worttyp besitzen können.

Jeder Flächenpunkt hat Träger in `A`; seine Farbe ist also die Farbe seines Worttyps unter `χ_k`. Da die Fläche alle `M` Farben trägt, gilt

\[
\{\chi_k(w):w\in F(\alpha,\beta,\gamma)\}=[M].
\]

Alle Wörter der Familie haben Länge höchstens `k`. Da die drei Blöcke beliebig waren, erfüllt `χ_k` das vollständige endliche Modell. Dies beweist den Extraktionssatz.

### 2.4 Kompaktheit und Grenzwert

Sei `M≤p(q)`. Durch Verschmelzen überschüssiger Farben erhält man für jedes `n≥2` eine polychromatische Färbung mit genau `M` Farben (die Folge `p_n(q)` ist nicht steigend, denn eine Einschränkung auf einen Koordinatenunterwürfel bewahrt die Flächenbedingung).

Für jedes `k≥2` wähle ein `n≥N(k,M,q)`. Nach dem Extraktionssatz existiert eine Lösung des Wortmodells auf `L^{≤k}`. Diese Lösungen müssen zunächst nicht miteinander verträglich sein.

Betrachte den Baum der gültigen partiellen Wortfärbungen auf `L^{≤k}` für `k=0,1,2,…`, mit einer zusätzlichen Wurzel vor Stufe null. Ein Knoten auf Stufe `k+1` hat als Vorgänger seine Einschränkung auf `L^{≤k}`. Diese ist gültig, da jede auf Stufe `k` verlangte Modellfamilie auch auf Stufe `k+1` verlangt wird. Auf den Stufen null und eins ist die Familienbedingung leer; dort wird keine Surjektivität der Färbung verlangt.

Der Baum ist endlich verzweigt, weil jede Stufe nur endlich viele Wörter und jede Färbung nur `M` mögliche Farben pro Wort hat. Er hat Knoten auf beliebig hohen Stufen. Nach dem Lemma von König besitzt er einen unendlichen Pfad konsistenter Färbungen. Ihre Vereinigung definiert eine Färbung `χ:L*→[M]`. Jede konkrete Familie `F(α,β,γ)` liegt bereits auf der endlichen Stufe `k=|α|+|β|+|γ|+2`; dort trägt sie sämtliche Farben. Also gilt die Familienbedingung global.

Zusammen mit Teil 1 ist K3 bewiesen. Gleichwertig:

\[
p(q)=\max\{M:\text{das unendliche Wortmodell ist mit }M\text{ Farben lösbar}\}
     =\lim_{k\to\infty}M_k(q).
\]

Die letzte Gleichheit folgt durch Einschränkung einer globalen Lösung auf alle Stufen und durch dieselbe Kompaktheitsargumentation in der Gegenrichtung. Für `k≥2` ist `M_k(q)` durch `q²` beschränkt und monoton nicht steigend; die ganzzahligen Grenzwerte existieren.

## 3. Gruppenlemma — richtig für die volle Nebenklassenpalette; andernfalls falsch

Die Gruppenrechnung selbst ist korrekt. Die Formulierung „erfüllt das Wortmodell“ muss aber explizit festlegen, welche Menge als Palette dient. Insbesondere sind bei `K=⟨S⟩≠G` zwei Aussagen zu unterscheiden.

Seien wie in §A2.1 `G` endlich, `H≤G`, `S={1,g_1,…,g_{q−1}}` und `K=⟨S⟩`. Schreibe `φ(w)` für das Produkt der Generatoren des Wortes (mit `φ(ε)=1`) und `χ(w)=Hφ(w)`.

Wegen der Endlichkeit von `G` kann jedes Generatorinverse als nichtnegative Potenz des Generators geschrieben werden. Damit ist das Bild von `φ` genau `K`, auch im trivialen Fall `K={1}`.

Für `a=φ(α)`, `b=φ(β)`, `c=φ(γ)` besteht die Farbmenge einer Familie aus

\[
\{H a s b t c:s,t\in S\}.
\]

Die Produkte `a,b,c` können unabhängig alle Elemente von `K` durchlaufen.

### 3.1 Volle Palette `H\\G`

Die Farbmenge ist genau dann die volle Menge aller Rechtsnebenklassen `H\\G`, wenn ihre Vereinigung `G` ist, also wenn `HaSbSc=G`. Rechtsmultiplikation mit `c^{-1}` liefert die äquivalente Bedingung `HaSbS=G`.

Folglich gilt exakt:

\[
\chi\text{ erfüllt das Modell mit der Palette }H\backslash G
\iff HaSbS=G\quad\forall a,b\in K.
\]

Dies gilt unabhängig davon, ob `K=G` ist. Insbesondere impliziert die Bedingung `HK=G`, denn `aSbS⊆K`. Ein echtes `K` schließt `HK=G` nicht aus.

### 3.2 Tatsächlich angenommene Farben

Ohne die Forderung `HK=G` ist das Bild der Färbung lediglich

\[
\mathcal C=\{Hg:g\in K\}.
\]

Es ist kanonisch bijektiv zu `(H∩K)\\K`: Für `g,g'∈K` gilt `Hg=Hg'` genau dann, wenn `gg'^{-1}∈H∩K`. Die tatsächliche Farbzahl ist folglich `[K:H∩K]`.

Für diese Palette muss die Vereinigung der in einer Familie vertretenen Nebenklassen gleich `HK` sein, nicht notwendigerweise gleich `G`. Setze `J=H∩K` und `T=aSbS⊆K`. Es gilt

\[
HT\cap K=JT,
\]

denn aus `ht∈K` und `t∈K` folgt `h∈K`. Also folgt aus `HT=HK` durch Schnitt mit `K` die Gleichung `JT=K`; umgekehrt impliziert `JT=K` nach Linksmultiplikation mit `H` die Gleichung `HT=HK`, da `HJ=H`.

Rechtsmultiplikation mit `c^{-1}∈K` bewahrt `HK` ebenso wie `K`. Somit gilt die allgemeinere, präzise Äquivalenz:

\[
\chi\text{ erfüllt das Modell mit ihrer Bildpalette }\mathcal C
\iff (H\cap K)aSbS=K\quad\forall a,b\in K.
\]

Die volle Palette wird genau dann erreicht, wenn zusätzlich `HK=G`. In diesem Fall gilt auch `[K:H∩K]=[G:H]`, selbst wenn `K≠G`.

**Gegenbeispiel zur unqualifizierten Lesart:** Sei `G=C_2×C_2`, `H={1}`, `q=2` und `g_1` ein nichttriviales Element. Dann ist `S=K={1,g_1}` eine echte Untergruppe von `G`. Jede Modellfamilie trägt beide tatsächlich verwendeten Farben: Schon die Variation eines einzigen freien Buchstabens (leer oder `1`) durchläuft beide Elemente von `K`. Aber `HaSbS=K≠G` für alle `a,b∈K`. Die Bedingung aus §A2.1 ist daher nicht notwendig, wenn „erfüllt das Wortmodell“ lediglich die tatsächlich verwendete Palette meint.

**Empfohlene minimale Korrektur des Lemmas:**

> Mit `K=⟨S⟩` erfüllt `χ(w)=Hφ(w)` das Wortmodell mit ihrer Bildpalette aus `[K:H∩K]` Farben genau dann, wenn `(H∩K)aSbS=K` für alle `a,b∈K`. Für die volle Palette `H\\G` ist dies äquivalent zu `HaSbS=G` für alle `a,b∈K` unter der zusätzlichen Bedingung `HK=G` (die bereits aus der letzteren Gleichung folgt). Insbesondere gilt bei der Bildpalettenbedingung `p(q)≥[K:H∩K]`, und bei `HK=G` ist dieser Index gleich `[G:H]`.

Hiermit bleibt die beabsichtigte gruppentheoretische Konstruktion erhalten. Der vorhandene Beweis enthält bereits die entscheidende Schnittgleichung inhaltlich; es geht um eine Präzisierung der Palette und nicht um einen Fehler der Multiplikationsrechnung. Die behauptete Schrankenfolgerung ist unter der im Original formulierten hinreichenden Bedingung korrekt.

## 4. Folgerung aus `M_5(3)=5` — richtig, mit Schließlich-Quantor

Der Auftrag gibt die Unlösbarkeit des Modells der Wortlänge `≤5` mit sechs Farben vor. Mit dem Extraktionssatz aus Teil 2 für `k=5`, `q=3`, `M=6` folgt unmittelbar:

\[
\exists N\ \forall n\ge N:\quad p_n(3)\le5.
\]

Ein zulässiges `N` ist die dort definierte Ramsey-Rekursion mit `N_0=5` und

\[
N_j=R_j(N_{j-1};6^{2^j}),\qquad j=1,\ldots,5.
\]

Angenommen, für irgendein `n≥N_5` gäbe es eine Färbung des ternären Würfels mit sechs Farben, bei der jede Koordinaten-2-Fläche alle Farben trägt. Dann lieferte der Extraktionssatz eine Lösung des endlichen Wortmodells mit sechs Farben, im Widerspruch zur Prämisse. Eine Färbung mit mehr als sechs Farben könnte auf sechs Farben reduziert werden und ist daher ebenfalls ausgeschlossen.

Die in §2.4 bereits genannte Fünffarben-Summenfaser liefert umgekehrt `p_n(3)≥5` für jedes `n≥2`. Zur Begründung: Färbe `(b_1,…,b_n)` mit `Σ b_i mod 5`, wobei `b_i∈{0,1,2}`. Die beiden freien Einträge haben als mögliche Summen die fünf Werte `0,1,2,3,4`; die feste Restsumme verschiebt diese nur modulo 5. Dies ist die bereits angeführte Konstruktion, keine neue Schranke.

Daher gilt insgesamt

\[
\boxed{p(3)=5,\qquad \exists N\ \forall n\ge N:\ p_n(3)=5.}
\]

**Nicht abgedeckt:** Weder `p_5(3)=5` noch die Behauptung, dass `p_n(3)=5` schon für alle `n≥5` gilt, folgt aus dieser Argumentation. Der Parameter `k=5` des Wortmodells ist nicht mit der Würfeldimension `n=5` gleichzusetzen. Insbesondere liefert die endliche Wortmodell-Unlösbarkeit ohne weitere Argumente keinen kleinen expliziten Übergangswert. Die DRAT-Prämisse selbst wurde auftragsgemäß nicht nachgeprüft.

## 5. Symmetriebrechung `vp`/`vpl` — richtig

**`vp`:** Bei fester Wortordnung (zuerst Länge, dann lexikografisch) kann jede zulässige Färbung so umbenannt werden, dass die Farben in der Reihenfolge ihres ersten Auftretens die Namen `0,1,…` erhalten. Insbesondere hat das leere Wort Farbe null. Für jedes Wort mit Farbe `c>0` existiert dann ein früheres Wort mit Farbe `c−1`. Farbpermutationen lassen die Familienbedingung invariant. Die Reduktion bewahrt daher die Existenz einer Lösung.

**`vpl`:** Eine Permutation des Alphabets `L`, die das leere Wort festlässt, wirkt buchstabenweise auf sämtlichen Wörtern und bijektiv auf der Menge der Modellfamilien; die Längen bleiben gleich. Ordne durch eine solche Permutation zuerst die Einzelbuchstaben an, die die Farbe des leeren Wortes tragen. Ordne anschließend die übrigen nichtleeren Farbklassen der Einzelbuchstaben nach nicht steigender Größe, jeweils als zusammenhängenden Block. Gleich große Blöcke können beliebig angeordnet werden. Erst danach benenne die Farben gemäß `vp` nach ihrem ersten Auftreten um. Die Umbenennung erhält die gerade erzeugte Partition, weshalb beide Normalformen gleichzeitig gelten. Die Farben, die erstmals in längeren Wörtern auftreten, werden von der Präfixpartition nicht eingeschränkt.

Damit ist auch `vpl` existenzbewahrend. Eine eindeutige Repräsentantin jeder Symmetrieklasse ist nicht erforderlich und wird durch die Begründung auch nicht behauptet. Geprüft wurde die mathematische Begründung in §A1.2, nicht deren konkrete SAT-Kodierung oder die dort genannten Solver-/DRAT-Befunde.

## Schluss und Abbruch

K3 trägt in beiden Richtungen. Der fehlende ausgeschriebene Ramsey-Schritt ist durch simultane Farbvektoren, absteigende Homogenisierung und die explizite Platzierung der beiden freien Koordinaten geschlossen; Kompaktheit liefert die globale Färbung. Das Gruppenlemma ist mit voller Nebenklassenpalette korrekt; für die Bildpalette ist die in Teil 3 angegebene Präzisierung erforderlich. Unter der vorgegebenen DRAT-Prämisse ist `p(3)=5` bewiesen, und die beiden Symmetriebrechungen sind auf mathematischer Ebene begründet.

Ein Durchgang beendet. Keine weiteren Untersuchungen, keine neuen Schranken, keine neue Statussetzung.
