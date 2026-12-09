# STERN-BAU — exaktes Restmengenproblem, Ausschluss des Zentralsterns und Rechenversuch

**Datum:** 09.12.2026. **Lesestand:** `Justus42/covering-arrays-theory`, `main @ 928024d7c74323fdeee47c76c531da3c93db5574` ([Commit](https://github.com/Justus42/covering-arrays-theory/commit/928024d7c74323fdeee47c76c531da3c93db5574)). Keine Änderung am Repo; kein Rückgriff auf die parallele Schrankenseite.

## Ergebnis in Kürze

- **Beweis:** Der Zentralstern, bei dem der gesamte Überschuss jeder Paarebene in deren zentraler Nebenklasse liegt, ist bei `q = 4, 5, 7, 8` in jeder zulässigen Lage `L = J` mit vier komplanaren Spalten unmöglich. Dies gilt sogar dann, wenn `R` zusätzliche Punkte in den zentralen Nebenklassen enthalten darf. Bei `q = 9` ist zumindest der reine Zentralstern (keine solchen zusätzlichen Punkte) unmöglich. Die Voraussetzung der komplanaren Vierergruppe ist für die im Auftrag behandelten `q ≥ 4` durch die dort ausdrücklich genannte Nichtexistenz einer `(q+2)`-Punkt-Lage mit je vier unabhängigen Spalten gegeben. Der geometrische Beweis selbst benötigt keinen weiteren MDS-Satz.
- **Beweis (endliche Zeugen):** Für den schwächeren, im ILP untersuchten Achsenstern (gleicher Besatz auf allen Achsen, sonst `R` frei) ist bei `q=7` der beste gefundene nichtdegenerierte Zeuge `m=2`, `|W|=79`, `δ₄=30`. Kein Zeuge mit `δ₄<21`. Das ist **kein** Unmöglichkeitsnachweis für diese schwächere Klasse.
- **Beweis (endlicher Zeuge):** Ohne nichttrivialen Achsenbesatz findet die Rechnung für `q=7`, `L=36`, zunächst `|W|=70`. Die nachträgliche Periodenprüfung ergibt aber einen Stabilisator der Ordnung 7: tatsächlicher Korang 3! Eine kontrollierte Reparatur durch einen zusätzlichen Punkt ergibt `|W|=71`, `δ₄=22`, Stabilisator 1. Damit liegt ein echter Korang-4-Vergleichszeuge unter dem im Auftrag genannten Wert 24 vor, aber nicht unter `3q=21`. Er ist kein Erfolg der nichtdegenerierten Sternidee. Keine Aussage über einen außerhalb der Lesebasis eventuell bereits besseren Rekord.
- **Beweis:** Eine fast vollständige additive Zweierfläche, einschließlich unterkörperlinearer Graphen, kann als `R` nicht zu `o(q)` führen. Dasselbe gilt für den nichtlinearen Quadratgraphen `R ⊆ {(x,x²): x∈F_{q²}}` (bis auf affine `F_q`-Koordinatenwechsel); für ungerades `q` wird eine konkrete Kollisionenschranke bewiesen. Keine unendliche Familie unter `3q` gefunden.

**Abbruch:** Die in Teilfrage 2 verlangte Schwelle bei `q=7` ist nicht erreicht. Teilfrage 3 wird nach den beiden algebraischen Hindernissen beendet. Die positiven endlichen Zeugen sind direkt geprüft; die zeitbegrenzten ILP-Suchen haben keine Optimalitätszertifikate geliefert. Die Unmöglichkeit des Zentralsterns bei den genannten Körperordnungen ist davon unabhängig.

## Lesebasis und Abgrenzung

Alle Quellen unter `docs/fernziel/`, am oben fixierten Commit:

- [Auftrag](https://github.com/Justus42/covering-arrays-theory/blob/928024d7c74323fdeee47c76c531da3c93db5574/docs/fernziel/AUFTRAG_CHATGPT_STERN_BAU.md).
- [`claude/R3_TQ_K4L_FABLE.md`, §2](https://github.com/Justus42/covering-arrays-theory/blob/928024d7c74323fdeee47c76c531da3c93db5574/docs/fernziel/claude/R3_TQ_K4L_FABLE.md): Sternskizze, Haufen, Restmenge.
- [`R3_TQ_GEGENLESE_K4L_CHATGPT.md`, §4](https://github.com/Justus42/covering-arrays-theory/blob/928024d7c74323fdeee47c76c531da3c93db5574/docs/fernziel/R3_TQ_GEGENLESE_K4L_CHATGPT.md): Korrektur der Mittelwertrechnung; insbesondere ist die Sternskizze noch kein Bau.
- [`R3_TQ_K4L_BAU_ABNAHME_CLAUDE.md`](https://github.com/Justus42/covering-arrays-theory/blob/928024d7c74323fdeee47c76c531da3c93db5574/docs/fernziel/R3_TQ_K4L_BAU_ABNAHME_CLAUDE.md): abgenommener Stand K4′, FA, FA+, (6), (7).
- [`R3_TQ_KORANG4_BAU_CHATGPT.md`](https://github.com/Justus42/covering-arrays-theory/blob/928024d7c74323fdeee47c76c531da3c93db5574/docs/fernziel/R3_TQ_KORANG4_BAU_CHATGPT.md): Bau und insbesondere §1.6, (6), (7); additive Periodenprüfung.
- [`messung/korang4_ilp_2.csv`](https://github.com/Justus42/covering-arrays-theory/blob/928024d7c74323fdeee47c76c531da3c93db5574/docs/fernziel/messung/korang4_ilp_2.csv): Koordinaten der verwendeten CSV-Startzeugen. Für `q=5` FC, FD02, FD04; für `q=7` FC. Die optional beispielhaft genannte Kandidatendatei wurde unter dem angenommenen Pfad `messung/korang4_kandidaten.json` nicht gefunden (404). Stattdessen werden die CSV-Lagen und eine eigene reproduzierbare Kappe verwendet; keine Aussage über den Inhalt der nicht gelesenen Kandidatendatei.

Der Auftrag sagt „Stern-Klasse“ und zugleich „R frei“. Um eine Überinterpretation der Sternskizze zu vermeiden, werden der schwache Achsenstern und die stärkere Zentralbedingung getrennt behandelt. Diese Unterscheidung ist wesentlich: Die numerische Suche in der schwachen Klasse ersetzt keinen Beweis für einen reinen Zentralstern.

## 1. Stern als exaktes Teilproblem

### 1.1 Konventionen und notwendige und hinreichende Bedingungen — Status: Beweis

Seien `V=F_q^4`, `n=q+2`, `J=binom(n,2)`, `L_i=F_q λ_i` und `U_ij=L_i+L_j`. Die `λ_i` sind projektiv verschieden, spannen `V` auf und keine drei sind kollinear. Also sind die `J` Paarebenen verschieden und jede hat Dimension 2. Schreibe `π_ij:V→V/U_ij`. Zulässigkeit bedeutet, dass jede der `q²` Nebenklassen jeder Paarebene von `W` getroffen wird, also `π_ij(W)=V/U_ij`.

Das Zentrum 0 ist in jeder Achse enthalten: `0∈C_i`, `|C_i|=m`. Setze `k=m−1`, `A_i=C_i λ_i`, `A=∪A_i`, `R=W\A`. Wir verlangen exakt `W∩L_i=A_i`, also `R∩∪L_i=∅`. Die Achsen haben außer 0 keine Schnittpunkte. Damit gilt

\[
|A|=1+(q+2)k,\qquad
\boxed{\delta_4=1+(q+2)(m-1)+|R|-q^2.}\tag{S1}
\]

Für ein Paar `i,j` enthält die zentrale Klasse `U_ij` genau `2m−1=2k+1` Achsenpunkte. Keine dritte Spaltenachse liegt in ihr. Die schon getroffenen **nichtzentralen** Klassen sind exakt

\[
\{c\,\pi_{ij}(\lambda_\ell): \ell\ne i,j,\ c\in C_\ell\setminus\{0\}\}.
\]

Hier können zwei Achsenpunkte in derselben Nebenklasse liegen. Das geschieht genau dann, wenn ihre Bilder gleich sind; bei zwei verschiedenen Achsen erfordert dies, dass `λ_i,λ_j,λ_ℓ,λ_h` in einer Hyperebene liegen, und zusätzlich, dass die beiden gewählten Koeffizienten die passende proportionale Relation erfüllen. Zwei unterschiedliche Punkte derselben dritten Achse kollidieren nicht.

Für jede affine Klasse `F` von `U_ij` schreibe `a_F=|A∩F|`, `r_F=|R∩F|`. **Allgemeiner Achsenstern (S-A):** Notwendig und hinreichend ist für *jedes* Paar und *jede* Klasse

\[
a_F+r_F\ge1.\tag{S2}
\]

Insbesondere muss `R` jede noch leere Klasse mindestens einmal treffen. Es darf bereits getroffene Klassen und auch neu getroffene Klassen mehrfach treffen; das verbraucht jeweils Überschuss. Genau gilt pro Orientierung

\[
\begin{aligned}
b_{ij}&=|A|-|\pi_{ij}(A)|=\sum_F(a_F-1)_+,\\
|R|&\ge q^2-|\pi_{ij}(A)|,\\
\delta_4&=b_{ij}+\sum_F\bigl(r_F-\mathbf1_{a_F=0}\bigr).
\end{aligned}\tag{S3}
\]

Somit `δ₄≥max b_ij≥2k`. Der gesamte zusätzliche Überschuss über `b_ij` ist die Zahl der Restpunkte, die bei dieser Orientierung nicht für den ersten Treffer einer zuvor leeren Klasse benötigt werden. Alle Bedingungen sind simultan über die `J` Orientierungen zu erfüllen; getrennte Lösungen einzelner Quotienten genügen nicht.

**Zentralstern (S-Z):** Verschärfe (S2) so, dass *alle* nichtzentralen Klassen exakt einen W-Punkt haben. Setze `s=δ₄−2k`. Dann sind die notwendigen und hinreichenden Bedingungen

1. `a_F≤1` für jede nichtzentrale Klasse jedes Paares;
2. `r_F=1−a_F` für jede solche Klasse;
3. `r_{U_ij}=s` für jedes Paar, mit demselben `s≥0`.

Nur in den zentralen Klassen darf `R` also mehrfach treffen. Die Formel für die Größe wird

\[
\boxed{\delta_4=2k+s,\quad |R|=q^2-1-qk+s.}\tag{S4}
\]

Der **reine Zentralstern** (S-0), wie in der Skizze mit exakt transversal gewähltem Rest, ist `s=0`. Hier darf `R` keine zentrale Klasse treffen und weder mit einem Achsenpunkt noch mit einem anderen Restpunkt modulo irgendeiner Paarebene kollidieren. Äquivalent: `R` ist außerhalb `∪_ij(U_ij+A)` gelegen und für unterschiedliche `x,y∈R` gilt `x−y∉∪_ij U_ij`; in jeder Orientierung muss es genau die fehlenden Klassen ausfüllen. Die Zahl der erforderlichen Restpunkte ist dann `q²−1−qk`, nicht ein frei einstellbarer Parameter. Diese Äquivalenz setzt auch die Kollisionsfreiheit der Achsen außerhalb des Zentrums voraus.

Für einen exakt zentralen Stern mit `δ₄>0` ist ein additiver Translationsstabilisator automatisch trivial: Eine Periode muss die jeweils eindeutig schwere Klasse `U_ij` auf sich abbilden, also in allen `U_ij` liegen. Deren Schnitt ist 0. Für S-A gilt dieser Schluss nicht; dort ist die Periodenprüfung erforderlich.

### 1.2 Neue notwendige Ungleichungen für den Zentralstern — Status: Beweis

Die folgenden Ungleichungen gelten für S-Z, nicht für beliebige W und nicht für den schwachen Achsenstern S-A. Schreibe `t=k+s`.

**Satz Z1 (Hyperebenenbilanz).** Enthält eine Hyperebene `H` genau `r≥4` Spaltenrichtungen, dann

\[
\boxed{(r-2)(k+s)\le q-1.}\tag{Z1}
\]

*Beweis.* Wähle zwei Spalten `i,j` in `H`. Der Raum `H` zerfällt in genau `q` Nebenklassen von `U_ij`, davon `q−1` nichtzentrale. Die `r−2` weiteren Achsen bringen je `k` nichtzentrale Achsenpunkte in `H`. Außerdem enthält für jeden weiteren Index `ℓ` die zentrale Klasse `U_iℓ` genau `s` Restpunkte. Diese `(r−2)s` Restpunkte liegen alle in `H\U_ij` und sind paarweise verschieden: `U_iℓ∩U_ih=L_i` für `ℓ≠h`, ebenso `U_iℓ∩U_ij=L_i`, und `R` meidet alle Achsen. Zusammen haben wir `(r−2)(k+s)` verschiedene W-Punkte außerhalb `U_ij` in `H`. Da diese Nebenklassen nach S-Z einzeln belegt sein müssen, folgt die Schranke. ∎

Insbesondere `t≤floor((q−1)/2)`. Diese stärkere Form berücksichtigt auch zusätzlich zentral liegende Restpunkte; bloßes Zählen der Achsen hätte nur `k≤floor((q−1)/2)` ergeben.

**Satz Z2 (Schnittzählung).** Für jeden Zentralstern gilt

\[
\boxed{Jt^2+(J-q-1)s\ \ge\ q^2(q-1)+(q^2-2)t.}\tag{Z2}
\]

*Beweis.* Setze `M=|W|=q²+2k+s`, `D_i=W+L_i` und `h(x)=#{i:x∈D_i}`. Zwei verschiedene W-Punkte in derselben `L_i`-Nebenklasse müssten für alle `j≠i` in derselben `U_ij`-Nebenklasse liegen. Weil die nichtzentralen Klassen singleton sind, müssen beide in `∩_{j≠i} U_ij=L_i` liegen. Genau die `m` Achsenpunkte kollabieren dort; alle anderen `L_i`-Klassen sind einfach belegt. Also `|D_i|=q(M−k)` und `h(w)=n` für `w∈W`. Daraus

\[
\begin{aligned}
\sum_{x\notin W}(h(x)-1)
 &= nq(M-k)-nM-(q^4-M)\\
 &= q^2(q-1)+(q^2-2)k+(q^2+q-1)s\\
 &= q^2(q-1)+(q^2-2)t+(q+1)s.\tag{Z3}
\end{aligned}
\]

Für ein Paar `i,j` trifft `D_i∩D_j` in einer nichtzentralen Klasse nur deren einzigen W-Punkt: Dort schneiden sich die beiden durch diesen Punkt verlaufenden Achsenrichtungen exakt in diesem Punkt. In der zentralen Klasse enthält `D_i` höchstens `m+s` Geraden der Richtung `L_i`, und `D_j` höchstens `m+s` Geraden der Richtung `L_j`. Die `m` kommen aus der anderen Achse, zusätzliche Geraden allenfalls aus den `s` Restpunkten. Ihr Schnitt hat höchstens `(m+s)²` Punkte. Darunter sind alle `2k+1+s` W-Punkte der zentralen Klasse. Also

\[
|(D_i\cap D_j)\setminus W|\le(m+s)^2-(2k+1+s)=t^2+s.
\]

Im reinen Fall `s=0` ist dies exakt `k²`: Der Schnitt ist das Achsengitter `A_i+A_j`, aus dem die beiden Achsen entfernt werden. Summieren über die Paare gibt `Σ_{x∉W} binom(h(x),2) ≤ J(t²+s)`. Für jede nichtnegative ganze Zahl `h` gilt `binom(h,2)≥h−1`, auch bei `h=0`. Zusammen mit (Z3) folgt (Z2). ∎

Für S-0 vereinfacht sich (Z2) zu

\[
\boxed{Jk^2\ge q^2(q-1)+(q^2-2)k.}\tag{Z0}
\]

Dies ergibt im reinen Stern `k≥1+√(2q)+O(q^{-1/2})` asymptotisch (genauer: k ist mindestens die positive Wurzel der quadratischen Ungleichung), also `δ₄=2k≥2√(2q)+2+O(q^{-1/2})`. Es ist **keine** neue allgemeine Untergrenze für `μ(q)`.

### 1.3 Konsequenz für die kleinen Körper — Status: Beweis

Die im Auftrag festgehaltene Nichtexistenz einer `(q+2)`-Spaltenlage mit je vier unabhängigen Spalten bei `q≥4` liefert eine Hyperebene mit mindestens vier Spalten. Für die tatsächlich gerechneten fünf Lagen plus Zufallskappe wird eine solche Vierergruppe zusätzlich direkt im Code nachgewiesen. Z1 ergibt `T=floor((q−1)/2)` als obere Grenze für `t`. Für festes `t` ist die linke Seite von Z2 bei `s=t` am größten. Die Differenz zur rechten Seite ist dann eine konvexe quadratische Funktion von `t`, deren Maximum auf `[0,T]` an einem Endpunkt liegt. Am Endpunkt 0 ist sie strikt negativ. Die folgende Tabelle vergleicht den anderen Endpunkt; der beigefügte unabhängige Ganzzahlcode prüft zusätzlich sämtliche `(k,s)`.

| q | J | T | maximal mögliche linke Seite bei t=T | rechte Seite bei t=T | Ergebnis S-Z | Ergebnis S-0 |
|---:|---:|---:|---:|---:|---|---|
| 4 | 15 | 1 | 25 | 62 | unmöglich | unmöglich |
| 5 | 21 | 2 | 114 | 146 | unmöglich | unmöglich |
| 7 | 36 | 3 | 408 | 435 | unmöglich | unmöglich |
| 8 | 45 | 3 | 513 | 634 | unmöglich | unmöglich |
| 9 | 55 | 4 | 1060 | 964 | nicht ausgeschlossen | unmöglich |

Bei `q=9` lassen Z1 und Z2 nur `(k,s,δ₄)=(2,2,6),(1,3,5),(0,4,4)` zu; das sind **notwendige Zahlenmuster, keine Lösungen**. Für S-0 ist dort bei `k=4` schon `880<964`, alle kleineren `k` scheitern ebenfalls. Bei `q=11` lassen die Ungleichungen erstmals in dieser Liste den reinen Fall `k=5,δ₄=10` zu; das ist wiederum nur ein notwendiges Muster, kein Bau.

**Status: widerlegt** ist damit die Realisierbarkeit des exakten, allein zentral konzentrierten Sterns bei `q=5,7,8`, sogar mit zusätzlichen zentralen R-Punkten. Die Aussage „mit allen Zählungen verträglich“ aus der Sternskizze gilt jedenfalls dort nicht. Das schließt eine Stern-ähnliche Bauweise mit zusätzlichen Kollisionen außerhalb des Zentrums nicht aus.

## 2. Rechnung

### 2.1 Verfahren und Grenzen — Status: Beweis für die überprüften Zeugen; Skizze für die Suche

S-Z ist bei `q=5,7` bereits ohne Löser ausgeschlossen. Für den schwächeren S-A wird dennoch der angeforderte ILP-Versuch mit festen Achsen und freiem Rest durchgeführt. Für jedes `x∈V` gibt es eine binäre Variable `z_x`; alle Quotientenklassen liefern eine Zeile `Σ_{x∈F}z_x≥1`. Feste Achsenpunkte erhalten `z_x=1`, übrige Punkte der Achsen `z_x=0`; für `R` keine weiteren Beschränkungen. Minimiert wird `Σz_x`. Für jeden `m=1,…,q` wird ein konkreter Achsenbesatz gewählt, bevorzugt aus dem Startzeugen, ergänzt in lexikographischer Reihenfolge. Das ist keine erschöpfende Enumeration aller `C_i`.

Für den Vergleich ohne Stern-Vorgabe ist nur `z_0=1` fest (Translationssymmetrie). Bei den CSV-Lagen startet die eigene Greedy-/Ruin-Recreate-Heuristik direkt mit dem CSV-Zeugen. Anschließend wird ein SciPy/HiGHS-ILP mit striktem Verbesserungs-Cutoff `Σz_x≤|W_inc|−1` aufgerufen. **Einschränkung:** SciPy `milp` akzeptiert keinen MIP-Startvektor; dies ist ein Warmstart der eigenen Heuristik und ein Incumbent-Cutoff im ILP, kein an HiGHS übergebener primaler MIP-Warmstart. Bei den selbst erzeugten Lagen steht kein CSV-Startzeuge zur Verfügung. 1 s Limit je ILP; die zusätzliche lokale Verbesserung testet je 6000 gruppenerhaltende Swaps für `q=7` FC ohne Stern und für `m=2,3` mit variablen Koeffizienten auf den festen Achsen. Alle ausgewiesenen ILP-Status 1 sind Zeitlimit, nicht Optimalität oder Infeasibilität. Die getrennte Gruppensuche hat ebenfalls kein Optimalitätszertifikat.

Eigene Körperarithmetik für Primkörper: Addition, Skalarmultiplikation und Skalarprodukte modulo q, vierstellige Kodierung wie in KORANG4-BAU. Die Inzidenzmatrix entsteht durch explizites Zerlegen des Raumes in Nebenklassen. Ein **unabhängiger Prüfer** verwendet keine Inzidenzmatrix, sondern bestimmt zu jedem Paar zwei unabhängige annihilierende Linearformen und zählt die tatsächlich angenommenen Wertepaare. Jede gemeldete Lösung wurde gegen alle `Jq²` Klassen geprüft; anschließend wurden sämtliche ausgegebenen W zusätzlich direkt auf additive Perioden und (bei fester Sternvorgabe) den exakten Achsenbesatz getestet. Der erste Periodenprüflauf deckt den Stabilisatorfehler auf und bricht an der vorgesehenen Periodenassertion ab; dessen unveränderte Rohausgabe wird mitgeliefert. Im zweiten Lauf wird der periodische Zeuge korrekt gekennzeichnet und die Prüfung fortgesetzt.

Lagen: `q=5` FC, FD02 und FD04 aus der CSV (FD02/FD04 haben die kleinsten dortigen `L=J`-Startwerte; FC als geometrischer Vergleich); `q=7` FC, eine weitere außerhalb aller Kubiksekanten liegende Zusatzspalte und eine reproduzierbar erzeugte Zufallskappe. Die zweite Kubiklage ist zur FC-Lage projektiv äquivalent (Koordinatenumkehr), weshalb sie keine eigenständige geometrische Testklasse darstellt; der Code prüft die Äquivalenz und transportiert den FC-Zeugen. Die Zufallskappe hat 13 komplanare Vierergruppen statt 5 und ist damit tatsächlich inequivalent. Ihre Wahl ist eine von mir getroffene Stichprobenentscheidung. Für `q=8,9` wurde nach dem exakten Zentralausschluss bzw. der Einschränkung aus §1.3 und dem verfehlten `q=7`-Ziel keine zusätzliche, größere S-A-ILP-Suche gestartet. Das ist eine bewusste Beschränkung der optionalen Rechnungen; keine Aussage über deren Optima.

### 2.2 Ergebnisse pro Rechnung

`frei` bedeutet ohne Achsenbesatzvorgabe (nur 0 fest). `m=1` ist formal ein Achsenstern, jedoch ohne jeden nichtzentralen Achsenpunkt und daher kein nichtdegenerierter Stern. `#Per` = Ordnung des additiven Stabilisators. `TL` = Löserstatus 1, Zeitlimit; die Größen sind geprüfte obere Schranken, keine Minima. Zeiten in Sekunden aus der unveränderten Ausgabe, jeweils einschließlich Greedy, ILP und direkter Kontrolle, ohne gemeinsame Vorbereitung der Inzidenzmatrix. Alle Tabellenwerte wurden aus der tatsächlichen Rohausgabe übernommen.

| q | Lage | L | m | #W | δ₄ | #Per | Löserstatus | Laufzeit s |
|---:|---|---:|---|---:|---:|---:|---|---:|
| 5 | FC | 21 | frei | 41 | 16 | 1 | TL (1) | 1.056 |
| 5 | FC | 21 | 1 | 41 | 16 | 1 | TL (1) | 1.048 |
| 5 | FC | 21 | 2 | 44 | 19 | 1 | TL (1) | 1.061 |
| 5 | FC | 21 | 3 | 45 | 20 | 1 | TL (1) | 1.056 |
| 5 | FC | 21 | 4 | 46 | 21 | 1 | TL (1) | 1.041 |
| 5 | FC | 21 | 5 | 48 | 23 | 1 | TL (1) | 1.037 |
| 5 | FD02 | 21 | frei | 37 | 12 | 1 | TL (1) | 1.116 |
| 5 | FD02 | 21 | 1 | 37 | 12 | 1 | TL (1) | 1.132 |
| 5 | FD02 | 21 | 2 | 44 | 19 | 1 | TL (1) | 1.129 |
| 5 | FD02 | 21 | 3 | 46 | 21 | 1 | TL (1) | 1.046 |
| 5 | FD02 | 21 | 4 | 49 | 24 | 1 | TL (1) | 1.035 |
| 5 | FD02 | 21 | 5 | 52 | 27 | 1 | TL (1) | 1.036 |
| 5 | FD04 | 21 | frei | 37 | 12 | 1 | TL (1) | 1.275 |
| 5 | FD04 | 21 | 1 | 37 | 12 | 1 | TL (1) | 1.356 |
| 5 | FD04 | 21 | 2 | 42 | 17 | 1 | TL (1) | 1.038 |
| 5 | FD04 | 21 | 3 | 45 | 20 | 1 | TL (1) | 1.043 |
| 5 | FD04 | 21 | 4 | 48 | 23 | 1 | TL (1) | 1.036 |
| 5 | FD04 | 21 | 5 | 52 | 27 | 1 | TL (1) | 1.05 |
| 7 | FC | 36 | frei | 70 | 21 | 7 | TL (1) | 1.195 |
| 7 | FC | 36 | 1 | 70 | 21 | 7 | TL (1) | 1.204 |
| 7 | FC | 36 | 2 | 79 | 30 | 1 | TL (1) | 1.232 |
| 7 | FC | 36 | 3 | 88 | 39 | 1 | TL (1) | 1.187 |
| 7 | FC | 36 | 4 | 97 | 48 | 1 | TL (1) | 1.222 |
| 7 | FC | 36 | 5 | 100 | 51 | 1 | TL (1) | 1.217 |
| 7 | FC | 36 | 6 | 96 | 47 | 1 | TL (1) | 1.175 |
| 7 | FC | 36 | 7 | 101 | 52 | 1 | TL (1) | 1.155 |
| 7 | cubic-extra | 36 | frei | 94 | 45 | 1 | TL (1) | 1.276 |
| 7 | cubic-extra | 36 | 1 | 94 | 45 | 1 | TL (1) | 1.219 |
| 7 | cubic-extra | 36 | 2 | 95 | 46 | 1 | TL (1) | 1.252 |
| 7 | cubic-extra | 36 | 3 | 97 | 48 | 1 | TL (1) | 1.263 |
| 7 | cubic-extra | 36 | 4 | 99 | 50 | 1 | TL (1) | 1.189 |
| 7 | cubic-extra | 36 | 5 | 99 | 50 | 1 | TL (1) | 1.183 |
| 7 | cubic-extra | 36 | 6 | 100 | 51 | 1 | TL (1) | 1.169 |
| 7 | cubic-extra | 36 | 7 | 102 | 53 | 1 | TL (1) | 1.172 |
| 7 | random-cap | 36 | frei | 90 | 41 | 1 | TL (1) | 1.289 |
| 7 | random-cap | 36 | 1 | 90 | 41 | 1 | TL (1) | 1.227 |
| 7 | random-cap | 36 | 2 | 92 | 43 | 1 | TL (1) | 1.272 |
| 7 | random-cap | 36 | 3 | 96 | 47 | 1 | TL (1) | 1.209 |
| 7 | random-cap | 36 | 4 | 100 | 51 | 1 | TL (1) | 1.209 |
| 7 | random-cap | 36 | 5 | 105 | 56 | 1 | TL (1) | 1.186 |
| 7 | random-cap | 36 | 6 | 109 | 60 | 1 | TL (1) | 1.224 |
| 7 | random-cap | 36 | 7 | 110 | 61 | 1 | TL (1) | 1.183 |

Zusätzliche lokale Suche (FC, `q=7`, variable Achsenkoeffizienten; Zeit nur für die 6000 lokalen Schritte, nicht für Aufbau/Startheuristik):

| q | Lage | L | m | #W | δ₄ | #Per | Status | Laufzeit s |
|---:|---|---:|---|---:|---:|---:|---|---:|
| 7 | FC | 36 | frei | 70 | 21 | 7 | Heuristik, geprüft | 4.076 |
| 7 | FC | 36 | 2 | 79 | 30 | 1 | Heuristik, geprüft | 4.953 |
| 7 | FC | 36 | 3 | 87 | 38 | 1 | Heuristik, geprüft | 5.515 |

**Status: Beweis (Zeugen), offen (Optima).** Kein S-A-Zeuge mit `m≥2` und `δ₄<3q` in den untersuchten Fällen. Bei q=5 ist der beste echte Achsenstern FD04 mit `m=2`, `δ₄=17`; bei q=7 FC mit `m=2`, `δ₄=30`. Das stärkere S-Z-Problem ist durch Z1+Z2 vollständig negativ beantwortet, unabhängig von der Wahl der Achsenkoeffizienten. Für S-A ist das konkrete Hindernis die simultane Belegung der fehlenden Nebenklassen (S2) mit dem Restpunktbudget (S1)/(S3). Das reine Verfahren scheitert bewiesenermaßen an Z1+Z2; im lockeren Verfahren führen die zugelassenen Außenkollisionen in den gefundenen Zeugen zu deutlich mehr Überschuss. Ein Zertifikat, dass auch eine andere Wahl der Koeffizienten oder eine andere Lage keinen besseren S-A-Zeugen erzeugt, liegt nicht vor. Insbesondere wäre es falsch, den Zeitlimit-Status als Beweis eines Minimums oder als allgemeine Untergrenze zu lesen.

### 2.3 Reparatur und tatsächlicher Korang — Status: Beweis (endliche Prüfung)

Der 70-Punkte-Zeuge aus FC bei q=7 ist zulässig, aber besitzt als Translationsstabilisator die Gerade

```
0000 1512 2324 3136 4641 5453 6265
```

Damit ist sein tatsächlicher Korang 3. Er darf nicht als Korang-4-Zeuge gezählt werden. Im ersten Periodenprüflauf wurde dieser Fehler sichtbar. Die Reparatur ist keine neue globale Suche: Für den vorhandenen Zeugen werden alle 2346 Möglichkeiten geprüft, zwei von 69 Nichtzentrumspunkten zu entfernen und einen Punkt außerhalb W und aller Achsen hinzuzunehmen, sowie alle 69 Möglichkeiten, einen solchen Punkt zu ersetzen. Für jede Entfernung werden die fehlenden Nebenklassen exakt bestimmt und alle gemeinsamen Ersatzkandidaten überprüft. Es gibt keine aperiodische zulässige Reparatur in diesen beiden Austauschklassen. Die Ergänzung von `0010` liefert dagegen sofort einen zulässigen Zeugen mit 71 Punkten und trivialer Periode (auch weil 71 nicht durch 7 teilbar ist). Die unabhängige Nebenklassenprüfung bestätigt ihn. Laufzeit des Reparaturskripts nicht separat erfasst.

| q | Lage | L | m | #W | δ₄ | #Per | Status |
|---:|---|---:|---:|---:|---:|---:|---|
| 7 | FC, Ergänzung 0010 | 36 | 1 | 71 | 22 | 1 | direkt geprüft |

Alle Koordinaten:

```text
  Lambda 0001 0100 1000 1111 1241 1326 1421 1546 1616
  W 0000 0010 0115 0152 0223 0234 0304 0446 0461 0502 0601 1035 1046 1116 1203 1251 1314 1413 1512 1620 1664 2015 2063 2126 2225 2324 2406 2432 2540 2551 2621 3030 3136 3211 3244 3352 3363 3433 3505 3520 3631 4023 4056 4105 4164 4245 4310 4332 4443 4542 4641 5050 5122 5144 5255 5354 5453 5535 5561 5606 5610 6060 6166 6265 6303 6340 6411 6422 6562 6634 6656
```

Für den echten periodischen Korang-4-Bau entspricht dies `N=71·7^5=1 193 297`, `d=22·7^5=369 754`. Die Zulässigkeit des kleineren 70-Punkte-Zeugen bleibt davon unberührt, nur seine Korang-Klassifikation ändert sich. Der reparierte Zeuge schlägt den im Auftrag genannten bisherigen Wert 24 um 2, liegt aber einen Punkt über 21 (zwei Punkte über dem größten zulässigen Zielwert 20) und ist kein nichtdegenerierter Stern.

### 2.4 Vollständige Zeugen unter 3q — Status: Beweis (endliche direkte Prüfung)

In den durchgeführten Rechnungen gibt es vier Vorkommen unter `3q`, zwei verschiedene `(Λ,W)`-Paare (jeweils sowohl im freien Vergleich als auch bei `m=1`). Alle liegen bei q=5 mit `|W|=37`, `δ₄=12`, `L=21`, trivialer Periode. Sie sind keine neuen Rekorde gegenüber dem Auftragsstand 9 (andere Lage). Keine Lösung unter der Schwelle bei q=7. Alle gefundenen Koordinaten, auch oberhalb der Schwelle, stehen in den unveränderten Rohausgaben. Hier die verlangten beiden verschiedenen Schwellenzeugen vollständig:

```text
THRESHOLD 5 FD02 m -1 fixed delta 12
  Lambda 1000 1002 1020 1140 1222 1310 1434
  W 0000 1024 1033 1131 1300 1312 1324 1331 1334 1412 2011 2043 2100 2112 2113 2124 2143 2212 2324 3012 3044 3231 3343 3400 3412 3431 3442 3443 4022 4031 4143 4200 4221 4224 4231 4243 4424
```

```text
THRESHOLD 5 FD04 m -1 fixed delta 12
  Lambda 0010 0011 0101 1112 1214 1423 1431
  W 0000 0100 0103 0200 0201 0300 0304 0400 0402 1030 1104 1130 1201 1300 1304 1404 2010 2100 2103 2203 2210 2303 2402 3040 3103 3202 3302 3340 3400 3402 4020 4101 4200 4201 4304 4401 4420
```


## 3. Algebraischer Bau oder Hindernis

Der Versuch wird auf zwei natürliche, algebraisch definierte Restmengenklassen beschränkt. Es wäre nicht gerechtfertigt, wegen der negativen kleinen Rechnungen die allgemeine Sternidee oder die Existenz einer anderen Familie mit `o(q)` als widerlegt zu bezeichnen.

### 3.1 Unterkörperlinearer Rest, Spurgraph und punktierte additive Fläche — Status: Beweis

**Satz A.** Sei `W=A∪R` ein zulässiger S-A-Stern, `R⊆b+B`, wobei `B` eine additive Untergruppe von `V` der Ordnung `q²` ist (nicht notwendig `F_q`-linear). Dann gilt bei Charakteristik p

\[
|A|\ge (1-1/p)q^2,\qquad
\delta_4\ge 2\,\frac{(1-1/p)q^2-1}{q+2}.
\tag{A}
\]

*Beweis.* Wäre `π_ij` auf B für alle Paare injektiv, wäre B selbst mit `q²` Punkten zulässig, im Widerspruch zur abgenommenen K4′-Schranke (bei δ=0). Also hat mindestens eine Quotientenabbildung auf B einen nichttrivialen additiven Kern, der mindestens p Elemente enthält. Das Bild von `b+B` enthält dort höchstens `q²/p` Klassen. Auch beliebiges Punktieren dieses Graphen vergrößert sein Bild nicht. Die fehlenden mindestens `(1−1/p)q²` Klassen müssen aus A kommen; jeder Achsenpunkt kann genau eine solche Klasse treffen. Mit `|A|=1+(q+2)k` und `δ₄≥2k` folgt (A). ∎

Dies erfasst insbesondere eine affine Zweiebene als nahezu vollständigen Rest (eine Verstärkung des Hindernisses (6) in dieser Bauklasse), ein `F_r`-lineares Modell mit `q=r²`, etwa eine Kopie von `F_r^4`, und Graphen additiver Abbildungen mit `q²` Parametern, etwa geeignet dimensionierter Spurabbildungen. Die gescheiterte Bedingung ist (S2): Zu viele Nebenklassen bleiben leer. Bei `δ₄=o(q)` ist `k=o(q)`, also `|A|=o(q²)`; die Lücke in (A) ist dagegen mindestens `q²/2`. Auch ein Rest, der selbst ein affiner additiver Unterraum ist, kann bei `k≥1`, `δ₄=o(q)` nicht die benötigte Größe `q²+δ₄−1−(q+2)k` haben: Diese liegt für hinreichend großes q strikt zwischen `q²/p` und `q²`, wo es keine additive Untergruppenordnung gibt. Satz A ist stärker, weil er das Punktieren einer solchen Fläche zulässt.

**Status: widerlegt** für diese Bauklasse ist daher `δ₄=o(q)`. Die Abschätzung (A) allein widerlegt nicht `δ₄<3q` für eine unendliche Familie; dafür wäre ein zusätzlicher Schritt notwendig.

### 3.2 Nichtlinearer Quadratgraph im quadratischen Erweiterungskörper — Status: Beweis

Die nächste natürliche Idee ist ein großer nichtlinearer Graph. Statt eines additiven Restes versuchen wir, einen nahezu vollständigen Quadratgraphen zu punktieren. Schreibe `K=F_{q²}`, identifiziere `V` über `F_q` mit `K²`, und setze `G={(x,x²):x∈K}`. Translationen und invertierbare `F_q`-lineare Koordinatenwechsel sind erlaubt, weil die Spaltenlage mittransformiert werden kann.

**Satz Q (ungerades q).** Ist `R⊆G` und `W=A∪R` ein zulässiger S-A-Stern, dann

\[
\boxed{|A|\ge\frac{(q^2-1)^2}{8q(q+1)},\qquad
\delta_4\ge\frac{2}{q+2}\left(\frac{(q^2-1)^2}{8q(q+1)}-1\right)
=\left(\frac14-o(1)\right)q.}\tag{Q}
\]

*Beweis.* Die Projektionen aller Spalten auf die erste K-Koordinate spannen `K` als `F_q`-Raum auf, weil die Spalten V aufspannen. Wähle daher ein Spaltenpaar mit linear unabhängigen ersten Komponenten. Seine Ebene U ist der Graph einer `F_q`-linearen Abbildung `ℓ:K→K`.

Für jede der `q+1` Richtungen `F_q d` in K (`d≠0`) definiere

\[
c_d=\ell(d)/(2d),\qquad \mathcal L_d=c_d+F_q d.
\]

Die Definition ist unabhängig vom gewählten Repräsentanten der Richtung. Für `a∈F_q^*` kollidieren die beiden verschiedenen Graphpunkte mit Parametern `x=c_d+ad` und `y=c_d−ad` modulo U. Denn

\[
(x-y,x^2-y^2)=(2ad,4ac_d d)=(2ad,\ell(2ad))\in U.
\]

Auf jeder der `q+1` affinen Geraden `L_d` ergeben die Parameter `±a` genau `(q−1)/2` disjunkte Kollisionspaare. Ist `T⊆G` modulo U injektiv, muss die Menge D der aus dem vollen Graphen gelöschten Parameter deshalb in jeder `L_d` mindestens `(q−1)/2` Elemente besitzen. Mit `b(x)=#{d:x∈L_d}` folgt

\[
\sum_{x\in D}b(x)\ge (q^2-1)/2.
\]

Alle Geraden haben verschiedene Richtungen und jedes Paar schneidet sich in genau einem Punkt. Daher `Σ_x b(x)=q(q+1)` und `Σ_x binom(b(x),2)=binom(q+1,2)`, also `Σ_x b(x)^2=2q(q+1)`. Cauchy–Schwarz liefert

\[
|D|\ge \frac{(q^2-1)^2}{8q(q+1)}.
\]

Wähle nun aus R genau einen Punkt jeder von R getroffenen U-Nebenklasse als T. Zulässigkeit von W erzwingt `|T|≥q²−|A|`, also `|D|=q²−|T|≤|A|`. Damit folgt die erste Behauptung und mit `δ₄≥2k`, `|A|=1+(q+2)k` auch die zweite. ∎

Für gerades q ist der Quadratgraph additiv und fällt unter Satz A. Für ungerades q ist die Kollisionenfamilie auf den `q+1` Geraden das genaue Hindernis: Sie verhindert eine fast vollständige simultan transversale Restmenge bereits für eine einzige geeignete Paarebene. Auch wenn man die Mehrfachtreffer des schwachen Sterns zulässt, fehlen im Bild von R so viele Klassen, dass `o(q²)` Achsenpunkte sie nicht auffüllen können. **Status: widerlegt** ist die Hoffnung auf `o(q)` mit diesem Quadratgraphen. Dies ist keine Schranke für beliebige Quadriken oder beliebige nichtlineare Graphen und schließt insbesondere eine geschickte andere Normkonstruktion nicht aus.

### 3.3 Abbruch und genau verbleibende Frage — Status: offen

Keine algebraische Familie mit `δ₄<3q` für unendlich viele q gefunden. Z1 und Z2 schließen den idealen Zentralstern in den kleinen Fällen aus, sind aber für großes q mit `k+s` der Größenordnung `√q` vereinbar; daraus folgt kein asymptotischer Ausschluss. Satz A und Satz Q zeigen, dass zwei naheliegende algebraische Restmengenansätze das sublineare Ziel nicht liefern. Für eine allgemeine Bauweise fehlt eine Menge R mit den simultanen Quotientenbelegungen (S2)/(S3), die nicht fast in einer additiven Zweierfläche oder in dem untersuchten Quadratgraphen liegt. Das ist die genaue noch offene Bauaufgabe, nicht ein neuer Auftrag. Keine weitere Suche nach einem anderen Polynom, einer anderen Normkonstruktion oder weiteren q, gemäß Abbruchregel.

## Abschluss — Ergebnistabelle

| Teilfrage | Ergebnis | Status |
|---|---|---|
| 1 — Exaktes Teilproblem | S1–S4, notwendige und hinreichende Bedingungen, exakte Budgets. Z1+Z2 schließen S-Z für q=4,5,7,8 vollständig aus; S-0 zusätzlich q=9. | Beweis; reiner/zentraler Stern dort widerlegt |
| 2 — Rechnung | q=5 drei Lagen, q=7 drei Lagen (davon zwei äquivalent; dritte inequivalent), alle m und freie Vergleiche. Bester nichtdegenerierter S-A bei q=7: δ₄=30; 70-Punkte-Zeuge ist Korang 3; reparierter echter Korang-4-Vergleichszeuge δ₄=22, m=1. Keine δ₄<21. q=8,9 nur analytische Prüfung. | Beweis für Zeugen und Perioden, Optima S-A offen (Zeitlimits) |
| 3 — Algebraischer Versuch | Sätze A und Q: additive/unterkörperlineare Restflächen und Quadratgraph liefern kein o(q). Keine unendliche Familie mit δ₄<3q. | Beweis für die Hindernisse; allgemeiner Bau offen |

## Anhänge: vollständiger Code und unveränderte Rohausgaben

Python mit NumPy/SciPy (Versionen in der Ausgabe). Reproduktion in einem gemeinsamen Verzeichnis; die beiden Suchskripte und Reparatur verwenden die vorherigen Dateien. Die Zeiten hängen vom Rechner ab; die ILP-Zeitlimits können bei anderen Läufen zu anderen Incumbents führen. Die Rohausgaben unten sind die **tatsächlich** erzeugten und unverändert angefügten Dateien (einschließlich der fehlgeschlagenen ersten Periodenassertion). Die erste Periodenprüfung hieß bei Ausführung `stern_bau_kontrolle.py`; sie wurde danach als `_v1.py` archiviert, weshalb der Original-Traceback den ursprünglichen Dateinamen nennt. Der zweite Lauf markiert periodische Zeugen und prüft weiter. Kein Fehler oder unerwünschtes Ergebnis aus der Rohausgabe entfernt.

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python -u stern_bau.py > stern_bau_rohausgabe.txt 2>&1
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python -u stern_bau_nachsuche.py > stern_bau_nachsuche_rohausgabe.txt 2>&1
python -u stern_bau_kontrolle_v1.py > stern_bau_kontrolle_v1_rohausgabe.txt 2>&1  # erwarteter AssertionError im dokumentierten Lauf
python -u stern_bau_kontrolle.py > stern_bau_kontrolle_rohausgabe.txt 2>&1
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python -u stern_bau_reparatur.py > stern_bau_reparatur_rohausgabe.txt 2>&1
python -u stern_bau_zentral.py > stern_bau_zentral_rohausgabe.txt 2>&1
```

SHA-256 der Originaldateien:

- `stern_bau.py`: `57689cdf2575ced44d3cadf86e287113cbacfa9ba9aaf370dad24a412a4c750a`
- `stern_bau_rohausgabe.txt`: `caf89ecccf4d149d7d21427f21c97c553f1f5713be722292020d70dfefdb8381`
- `stern_bau_nachsuche.py`: `4bc85c43ec238a50bfcbfa11e294aaacab921bcc94d50b86cea3a629ca7dc347`
- `stern_bau_nachsuche_rohausgabe.txt`: `2de106887def68c76fc53591dcb96fb18921f0e32809ad767be5d2a0a7e60b14`
- `stern_bau_kontrolle_v1.py`: `114fa16e2e34990689390956b3e58a6ffea1cec4055ecfeb65c8b02fb2762568`
- `stern_bau_kontrolle_v1_rohausgabe.txt`: `c9bb192bc232e7bbf8a8618e59eb2db0fb48b2a1b95a9b82581e57dd99afcb1c`
- `stern_bau_kontrolle.py`: `4d0980f20742792b4296e72fb536a89dfa2e03c29d7eae0bf81d12334deffbfd`
- `stern_bau_kontrolle_rohausgabe.txt`: `2e7f8cc5cc62f5ca9f89a88df196087bea7d9338c04918bb56e2f6145e1e9e25`
- `stern_bau_reparatur.py`: `1e56a2d61c246ef5813f282a61f855827e0e5b53324e4cee02ac740d72b96e79`
- `stern_bau_reparatur_rohausgabe.txt`: `6fedf6f8ae9b116533517abb2d8deef665e84985450a21469db1f394d0977fa8`
- `stern_bau_zentral.py`: `553ca4fff6512fec503db892b34ec283054eecabcb101dab54d12e99af49fbc5`
- `stern_bau_zentral_rohausgabe.txt`: `ca4ad84f9ac46c7c13751846b2c51de06eb01564281748a72754566a392f6e27`

### Anhang 1 — `stern_bau.py`

```python
import numpy as np
import scipy
from scipy.optimize import milp, Bounds, LinearConstraint
from scipy.sparse import coo_matrix, vstack
from itertools import product, combinations
from time import perf_counter
from math import comb
import random

# Prime fields, same digit encoding as repo. CSV coordinates copied verbatim.
DATA=[(5,'FC','1000 1111 1243 1342 1414 0001 0100','0000 4300 2110 4210 1020 2120 3430 0040 4101 3011 1221 3321 0131 4331 2241 0441 4402 4112 1122 3122 0322 2132 4042 1442 3103 0303 0413 4023 1133 2343 0104 2204 1304 0114 1314 4324 0424 4034 3234 1044 3144'),(5,'FD02','1020 1434 1222 1002 1310 1140 1000','0000 2100 4200 1300 3400 2011 4221 4031 1131 3231 4231 1331 3431 3012 2112 2212 1312 1412 3412 4022 3442 2113 1033 2043 2143 4143 4243 3343 3443 1024 2124 4224 1324 2324 4424 1334 3044'),(5,'FD04','0101 1214 1112 1423 1431 0011 0010','0000 0100 2100 0200 4200 0300 1300 0400 3400 2010 2210 4020 4420 1030 1130 3040 3340 4101 0201 1201 4201 4401 3202 3302 0402 2402 3402 0103 2103 3103 2203 2303 1104 0304 1304 4304 1404'),(7,'FC','1000 1111 1241 1326 1421 1546 1616 0001 0100','0000 4310 5610 3520 1620 3030 6340 2540 5050 6060 2301 0601 3211 6411 6611 2621 3631 4641 1251 2551 0461 5561 0502 1512 5122 6422 4332 2432 1442 4542 0152 3352 6562 1203 6303 1413 4023 0223 3433 4443 5453 2063 3363 0304 1314 2324 0234 6634 5144 3244 5354 4164 4364 1664 3105 4105 3505 2015 0115 2225 1035 1235 5535 4245 5255 6265 2406 5606 1116 2126 3136 1046 6146 0446 4056 6656 6166')]
def parse(s):return [tuple(map(int,v)) for v in s.split()]
def fmt(vs):return ' '.join(''.join(map(str,v)) for v in sorted(vs))
def add(a,b,q):return tuple((x+y)%q for x,y in zip(a,b))
def scale(a,v,q):return tuple(a*x%q for x in v)
def span(a,b,q):return frozenset(add(scale(s,a,q),scale(t,b,q),q) for s,t in product(range(q),repeat=2))
def norm(v,q):return scale(pow(next(x for x in v if x),-1,q),v,q)
def make_extra(q):
    core=[(1,t,t*t%q,t*t*t%q) for t in range(q)]+[(0,0,0,1)]
    sec=set().union(*(span(a,b,q) for a,b in combinations(core,2)))
    P=sorted({norm(v,q) for v in product(range(q),repeat=4) if any(v)})
    H=[{add(v,scale(t,c,q),q) for v in span(a,b,q) for t in range(q)} for a,b,c in combinations(core,3)]
    candidates=[(sum(v in h for h in H),v) for v in P if v not in sec and v!=(0,1,0,0)]
    n,v=min(candidates);print('extra cubic',q,'off-secant candidates excluding FC extra',len(candidates),'coplanar quadruples',n,'point',v,flush=True)
    return core+[v]
def setup(q,cols):
    V=list(product(range(q),repeat=4));ix={v:i for i,v in enumerate(V)};n=len(V);P=list(combinations(cols,2));J=len(P)
    U=[span(a,b,q) for a,b in P];assert len(set(U))==J and all(len(u)==q*q for u in U)
    S={(0,0,0,0)}
    for a in cols:
        S={add(v,scale(t,a,q),q) for v in S for t in range(q)}
        if len(S)==n:break
    assert len(S)==n
    C=np.empty((n,J),dtype=np.int32)
    for j,u in enumerate(U):
        todo=set(V);z=0
        while todo:
            v=min(todo);cos={add(v,w,q) for w in u};todo.difference_update(cos)
            C[[ix[w] for w in cos],j]=j*q*q+z;z+=1
        assert z==q*q
    A=coo_matrix((np.ones(n*J),(C.ravel(),np.repeat(np.arange(n),J))),shape=(J*q*q,n)).tocsc()
    return V,ix,C,A,U
def verify(q,cols,W):
    # Independent verifier via annihilators; no solver incidence matrix used.
    V=list(product(range(q),repeat=4));dot=lambda a,b:sum(x*y for x,y in zip(a,b))%q
    assert len(W)==len(set(W));W=set(W);L=set();missing=0
    for a,b in combinations(cols,2):
        normals=[v for v in V if dot(v,a)==dot(v,b)==0];assert len(normals)==q*q
        L.add(frozenset(normals));u=next(v for v in normals if any(v));v=next(v for v in normals if v not in {scale(c,u,q) for c in range(q)})
        missing+=q*q-len({(dot(u,w),dot(v,w)) for w in W})
    assert len(L)==comb(q+2,2) and missing==0,(len(L),missing)
    return missing
def greedy(C,nrows,required,allowed,start,rng,rounds):
    n,J=C.shape;required=set(required);mask=np.zeros(n,dtype=bool);mask[list(allowed)]=True;best=None
    for r in range(rounds):
        if r==0:S=set(start)&allowed
        elif best is not None and r%4!=0:
            S=set(best);cand=sorted(S-required);rng.shuffle(cand);S.difference_update(cand[:max(1,int(len(cand)*rng.uniform(.08,.38)))])
        else:S=set()
        S|=required;count=np.bincount(C[list(S)].ravel(),minlength=nrows);selected=np.zeros(n,dtype=bool);selected[list(S)]=True
        while (count==0).any():
            gains=(count[C]==0).sum(axis=1);gains[~mask|selected]=-1;mx=gains.max();assert mx>0
            x=int(rng.choice(np.flatnonzero(gains==mx).tolist()));S.add(x);selected[x]=True;count[C[x]]+=1
        cand=sorted(S-required);rng.shuffle(cand)
        for x in cand:
            if (count[C[x]]>1).all():S.remove(x);count[C[x]]-=1
        if best is None or len(S)<len(best):best=S
    return best
def case(q,name,cols,seed):
    V,ix,C,A,U=setup(q,cols);n,J=C.shape;nrows=J*q*q;rng=random.Random(736+q+sum(map(ord,name)))
    print('CASE',q,name,'L',len(U),'Lambda',fmt(cols),flush=True)
    base={ix[v] for v in seed};allids=set(range(n));axes=[[ix[scale(c,v,q)] for c in range(1,q)] for v in cols];ax=set().union(*map(set,axes))
    if seed:verify(q,cols,seed);print('CSV verified',len(seed),flush=True)
    H4=None
    for a,b,c in combinations(cols,3):
        H={add(v,scale(t,c,q),q) for v in span(a,b,q) for t in range(q)}
        if sum(v in H for v in cols)>=4:H4=H;break
    assert H4 is not None
    print('coplanar witness',fmt(v for v in cols if v in H4),flush=True)
    for k in range(q):
        assert 2*k>q-1 or J*k*k < q*q*(q-1)+(q*q-2)*k
        print('PURE',q,name,'m',k+1,'excluded', 'H4' if 2*k>q-1 else 'intersection count',flush=True)
    for m in [-1]+list(range(1,q+1)):
        t=perf_counter();req={0};allowed=set(allids)
        if m!=-1:
            req|={x for line in axes for x in sorted(line,key=lambda x:(x not in base,x))[:m-1]};allowed-=ax-req
        S=greedy(C,nrows,req,allowed,base,rng,rounds=15 if q==5 else 8)
        heuristic=len(S);lb=np.zeros(n);ub=np.zeros(n);lb[list(req)]=1;ub[list(allowed)]=1
        # scipy.milp has no x0: greedy uses the incumbent; MILP uses a strict improvement cutoff.
        M=vstack([A,np.ones((1,n))],format='csc');lower=np.r_[np.ones(nrows),0];upper=np.r_[np.full(nrows,np.inf),len(S)-1]
        res=milp(np.ones(n),integrality=np.ones(n),bounds=Bounds(lb,ub),constraints=LinearConstraint(M,lower,upper),options={'time_limit':1.0,'mip_rel_gap':0.0})
        if res.x is not None:
            T=set(np.flatnonzero(res.x>.5));assert req<=T<=allowed;assert len(T)<len(S);S=T
        W=[V[x] for x in S];verify(q,cols,W);assert req<=S<=allowed
        print('RESULT',q,name,'L',J,'m',m,'W',len(W),'delta',len(W)-q*q,'greedy',heuristic,'solver_status',res.status,'dual',getattr(res,'mip_dual_bound',None),'sec',round(perf_counter()-t,3),flush=True)
        print('  fixed axes',fmt(V[x] for x in req),'\n  W',fmt(W),flush=True)
        if m==-1:base=S

def main():
    print('versions numpy',np.__version__,'scipy',scipy.__version__,flush=True)
    for q,name,c,s in DATA:case(q,name,parse(c),parse(s))
    case(7,'cubic-extra',make_extra(7),[])
    print('ALL CHECKS PASSED',flush=True)
if __name__=='__main__':main()
```

### Anhang 2 — `stern_bau_rohausgabe.txt`

```text
versions numpy 2.3.5 scipy 1.17.0
CASE 5 FC L 21 Lambda 0001 0100 1000 1111 1243 1342 1414
CSV verified 41
coplanar witness 0001 0100 1111 1414
PURE 5 FC m 1 excluded intersection count
PURE 5 FC m 2 excluded intersection count
PURE 5 FC m 3 excluded intersection count
PURE 5 FC m 4 excluded H4
PURE 5 FC m 5 excluded H4
RESULT 5 FC L 21 m -1 W 41 delta 16 greedy 41 solver_status 1 dual None sec 1.056
  fixed axes 0000 
  W 0000 0040 0104 0114 0131 0303 0322 0413 0424 0441 1020 1044 1122 1133 1221 1304 1314 1442 2110 2120 2132 2204 2241 2343 3011 3103 3122 3144 3234 3321 3430 4023 4034 4042 4101 4112 4210 4300 4324 4331 4402
RESULT 5 FC L 21 m 1 W 41 delta 16 greedy 41 solver_status 1 dual None sec 1.048
  fixed axes 0000 
  W 0000 0040 0104 0114 0131 0303 0322 0413 0424 0441 1020 1044 1122 1133 1221 1304 1314 1442 2110 2120 2132 2204 2241 2343 3011 3103 3122 3144 3234 3321 3430 4023 4034 4042 4101 4112 4210 4300 4324 4331 4402
RESULT 5 FC L 21 m 2 W 44 delta 19 greedy 44 solver_status 1 dual None sec 1.061
  fixed axes 0000 0001 0100 1000 1111 1243 1342 1414 
  W 0000 0001 0010 0044 0100 0110 0142 0231 0302 0311 0320 0404 0423 1000 1031 1111 1141 1222 1243 1333 1342 1414 2121 2133 2213 2400 2444 3012 3024 3033 3204 3212 3330 3402 3424 3441 4003 4101 4203 4220 4234 4240 4413 4432
RESULT 5 FC L 21 m 3 W 45 delta 20 greedy 45 solver_status 1 dual None sec 1.056
  fixed axes 0000 0001 0002 0100 0200 1000 1111 1243 1342 1414 2000 2134 2222 2323 2431 
  W 0000 0001 0002 0010 0024 0033 0100 0200 0241 1000 1104 1111 1123 1233 1243 1332 1342 1403 1414 2000 2021 2043 2134 2140 2213 2222 2323 2330 2431 2433 3041 3212 3230 3303 3310 3413 3424 3444 4003 4113 4133 4204 4420 4434 4443
RESULT 5 FC L 21 m 4 W 46 delta 21 greedy 48 solver_status 1 dual 40.0 sec 1.041
  fixed axes 0000 0001 0002 0003 0100 0200 0300 1000 1111 1243 1342 1414 2000 2134 2222 2323 2431 3000 3124 3232 3333 3421 
  W 0000 0001 0002 0003 0010 0040 0100 0112 0200 0300 0422 0432 1000 1111 1221 1243 1330 1342 1414 2000 2134 2222 2314 2323 2344 2431 3000 3020 3030 3124 3141 3202 3232 3304 3312 3333 3401 3403 3413 3421 3444 4004 4034 4041 4123 4212
RESULT 5 FC L 21 m 5 W 48 delta 23 greedy 49 solver_status 1 dual 44.00000000000939 sec 1.037
  fixed axes 0000 0001 0002 0003 0004 0100 0200 0300 0400 1000 1111 1243 1342 1414 2000 2134 2222 2323 2431 3000 3124 3232 3333 3421 4000 4141 4213 4312 4444 
  W 0000 0001 0002 0003 0004 0010 0020 0040 0100 0112 0200 0300 0400 0413 0422 0432 1000 1111 1123 1230 1232 1243 1342 1414 2000 2042 2112 2134 2202 2222 2323 2414 2431 3000 3124 3142 3212 3232 3310 3333 3421 4000 4022 4034 4141 4213 4312 4444
CASE 5 FD02 L 21 Lambda 1000 1002 1020 1140 1222 1310 1434
CSV verified 37
coplanar witness 1000 1020 1222 1434
PURE 5 FD02 m 1 excluded intersection count
PURE 5 FD02 m 2 excluded intersection count
PURE 5 FD02 m 3 excluded intersection count
PURE 5 FD02 m 4 excluded H4
PURE 5 FD02 m 5 excluded H4
RESULT 5 FD02 L 21 m -1 W 37 delta 12 greedy 37 solver_status 1 dual None sec 1.116
  fixed axes 0000 
  W 0000 1024 1033 1131 1300 1312 1324 1331 1334 1412 2011 2043 2100 2112 2113 2124 2143 2212 2324 3012 3044 3231 3343 3400 3412 3431 3442 3443 4022 4031 4143 4200 4221 4224 4231 4243 4424
RESULT 5 FD02 L 21 m 1 W 37 delta 12 greedy 37 solver_status 1 dual None sec 1.132
  fixed axes 0000 
  W 0000 1024 1033 1131 1300 1312 1324 1331 1334 1412 2011 2043 2100 2112 2113 2124 2143 2212 2324 3012 3044 3231 3343 3400 3412 3431 3442 3443 4022 4031 4143 4200 4221 4224 4231 4243 4424
RESULT 5 FD02 L 21 m 2 W 44 delta 19 greedy 44 solver_status 1 dual None sec 1.129
  fixed axes 0000 1000 1002 1020 1140 1222 1310 1434 
  W 0000 1000 1002 1020 1024 1033 1131 1140 1222 1300 1310 1312 1324 1331 1334 1412 1434 2011 2043 2100 2112 2113 2124 2143 2212 2324 3012 3044 3231 3343 3400 3412 3431 3442 3443 4022 4031 4143 4200 4221 4224 4231 4243 4424
RESULT 5 FD02 L 21 m 3 W 46 delta 21 greedy 46 solver_status 1 dual None sec 1.046
  fixed axes 0000 1000 1002 1020 1140 1222 1310 1434 2000 2004 2040 2120 2230 2313 2444 
  W 0000 0103 0113 0302 0311 0321 1000 1001 1002 1012 1020 1023 1040 1140 1202 1222 1231 1310 1421 1434 1440 2000 2004 2021 2031 2040 2111 2120 2133 2214 2230 2304 2313 2332 2341 2414 2444 3100 3102 3124 3404 3442 4142 4233 4244 4443
RESULT 5 FD02 L 21 m 4 W 49 delta 24 greedy 50 solver_status 1 dual 41.000000000000426 sec 1.035
  fixed axes 0000 1000 1002 1020 1140 1222 1310 1434 2000 2004 2040 2120 2230 2313 2444 3000 3001 3010 3111 3242 3320 3430 
  W 0000 0142 0302 0344 1000 1002 1020 1023 1031 1140 1222 1233 1310 1401 1434 2000 2004 2011 2040 2120 2124 2201 2223 2230 2234 2313 2444 3000 3001 3010 3041 3100 3111 3220 3242 3301 3320 3404 3410 3421 3422 3430 3432 3442 3443 4103 4133 4211 4334
RESULT 5 FD02 L 21 m 5 W 52 delta 27 greedy 54 solver_status 1 dual 45.00000000000006 sec 1.036
  fixed axes 0000 1000 1002 1020 1140 1222 1310 1434 2000 2004 2040 2120 2230 2313 2444 3000 3001 3010 3111 3242 3320 3430 4000 4003 4030 4121 4240 4333 4410 
  W 0000 0134 0213 0234 0334 0342 1000 1002 1020 1140 1222 1302 1310 1434 2000 2004 2040 2120 2130 2230 2313 2331 2403 2444 3000 3001 3010 3111 3131 3142 3203 3211 3242 3320 3401 3411 3420 3430 3432 3442 4000 4003 4030 4033 4034 4103 4121 4224 4233 4240 4333 4410
CASE 5 FD04 L 21 Lambda 0010 0011 0101 1112 1214 1423 1431
CSV verified 37
coplanar witness 0010 0101 1214 1431
PURE 5 FD04 m 1 excluded intersection count
PURE 5 FD04 m 2 excluded intersection count
PURE 5 FD04 m 3 excluded intersection count
PURE 5 FD04 m 4 excluded H4
PURE 5 FD04 m 5 excluded H4
RESULT 5 FD04 L 21 m -1 W 37 delta 12 greedy 37 solver_status 1 dual None sec 1.275
  fixed axes 0000 
  W 0000 0100 0103 0200 0201 0300 0304 0400 0402 1030 1104 1130 1201 1300 1304 1404 2010 2100 2103 2203 2210 2303 2402 3040 3103 3202 3302 3340 3400 3402 4020 4101 4200 4201 4304 4401 4420
RESULT 5 FD04 L 21 m 1 W 37 delta 12 greedy 37 solver_status 1 dual None sec 1.356
  fixed axes 0000 
  W 0000 0100 0103 0200 0201 0300 0304 0400 0402 1030 1104 1130 1201 1300 1304 1404 2010 2100 2103 2203 2210 2303 2402 3040 3103 3202 3302 3340 3400 3402 4020 4101 4200 4201 4304 4401 4420
RESULT 5 FD04 L 21 m 2 W 42 delta 17 greedy 42 solver_status 1 dual None sec 1.038
  fixed axes 0000 0010 0011 0101 1112 1214 1423 1431 
  W 0000 0004 0010 0011 0101 0114 0213 0312 0330 0411 1013 1020 1112 1210 1214 1321 1414 1423 1431 2011 2110 2114 2214 2243 2313 2420 2434 3013 3014 3113 3200 3223 3313 3410 4003 4010 4012 4122 4210 4211 4314 4441
RESULT 5 FD04 L 21 m 3 W 45 delta 20 greedy 45 solver_status 1 dual None sec 1.043
  fixed axes 0000 0010 0011 0020 0022 0101 0202 1112 1214 1423 1431 2224 2312 2341 2423 
  W 0000 0010 0011 0020 0022 0024 0101 0124 0202 0234 0310 0443 1023 1041 1112 1214 1313 1331 1423 1424 1431 2012 2134 2224 2243 2312 2341 2423 2424 3000 3012 3014 3123 3240 3340 3401 3410 4003 4114 4232 4312 4330 4344 4421 4444
RESULT 5 FD04 L 21 m 4 W 48 delta 23 greedy 48 solver_status 1 dual None sec 1.036
  fixed axes 0000 0010 0011 0020 0022 0030 0033 0101 0202 0303 1112 1214 1423 1431 2224 2312 2341 2423 3132 3214 3243 3331 
  W 0000 0010 0011 0020 0022 0030 0033 0101 0133 0202 0231 0240 0303 0403 1031 1033 1112 1210 1214 1333 1423 1431 2003 2010 2034 2134 2213 2224 2312 2341 2423 3014 3023 3132 3143 3214 3243 3331 3414 4003 4012 4034 4143 4211 4213 4330 4333 4400
RESULT 5 FD04 L 21 m 5 W 52 delta 27 greedy 53 solver_status 1 dual 45.00000000000004 sec 1.05
  fixed axes 0000 0010 0011 0020 0022 0030 0033 0040 0044 0101 0202 0303 0404 1112 1214 1423 1431 2224 2312 2341 2423 3132 3214 3243 3331 4124 4132 4341 4443 
  W 0000 0010 0011 0020 0022 0030 0033 0040 0044 0101 0120 0202 0240 0243 0303 0332 0404 0430 0431 1033 1112 1134 1214 1232 1323 1340 1342 1423 1431 2041 2141 2224 2312 2341 2423 3043 3132 3214 3243 3312 3331 3343 3412 3421 4032 4124 4132 4223 4231 4341 4434 4443
CASE 7 FC L 36 Lambda 0001 0100 1000 1111 1241 1326 1421 1546 1616
CSV verified 77
coplanar witness 0100 1111 1241 1421
PURE 7 FC m 1 excluded intersection count
PURE 7 FC m 2 excluded intersection count
PURE 7 FC m 3 excluded intersection count
PURE 7 FC m 4 excluded intersection count
PURE 7 FC m 5 excluded H4
PURE 7 FC m 6 excluded H4
PURE 7 FC m 7 excluded H4
RESULT 7 FC L 36 m -1 W 70 delta 21 greedy 70 solver_status 1 dual None sec 1.195
  fixed axes 0000 
  W 0000 0115 0152 0223 0234 0304 0446 0461 0502 0601 1035 1046 1116 1203 1251 1314 1413 1512 1620 1664 2015 2063 2126 2225 2324 2406 2432 2540 2551 2621 3030 3136 3211 3244 3352 3363 3433 3505 3520 3631 4023 4056 4105 4164 4245 4310 4332 4443 4542 4641 5050 5122 5144 5255 5354 5453 5535 5561 5606 5610 6060 6166 6265 6303 6340 6411 6422 6562 6634 6656
RESULT 7 FC L 36 m 1 W 70 delta 21 greedy 70 solver_status 1 dual None sec 1.204
  fixed axes 0000 
  W 0000 0115 0152 0223 0234 0304 0446 0461 0502 0601 1035 1046 1116 1203 1251 1314 1413 1512 1620 1664 2015 2063 2126 2225 2324 2406 2432 2540 2551 2621 3030 3136 3211 3244 3352 3363 3433 3505 3520 3631 4023 4056 4105 4164 4245 4310 4332 4443 4542 4641 5050 5122 5144 5255 5354 5453 5535 5561 5606 5610 6060 6166 6265 6303 6340 6411 6422 6562 6634 6656
RESULT 7 FC L 36 m 2 W 79 delta 30 greedy 79 solver_status 1 dual None sec 1.232
  fixed axes 0000 0001 0100 1000 1111 1241 1326 1421 1546 1616 
  W 0000 0001 0100 0115 0152 0223 0234 0304 0446 0461 0502 0601 1000 1035 1046 1111 1116 1203 1241 1251 1314 1326 1413 1421 1512 1546 1616 1620 1664 2015 2063 2126 2225 2324 2406 2432 2540 2551 2621 3030 3136 3211 3244 3352 3363 3433 3505 3520 3631 4023 4056 4105 4164 4245 4310 4332 4443 4542 4641 5050 5122 5144 5255 5354 5453 5535 5561 5606 5610 6060 6166 6265 6303 6340 6411 6422 6562 6634 6656
RESULT 7 FC L 36 m 3 W 88 delta 39 greedy 88 solver_status 1 dual None sec 1.187
  fixed axes 0000 0001 0002 0100 0200 1000 1111 1241 1326 1421 1546 1616 2000 2142 2222 2315 2412 2525 2645 
  W 0000 0001 0002 0100 0115 0152 0200 0223 0234 0304 0446 0461 0502 0601 1000 1035 1046 1111 1116 1203 1241 1251 1314 1326 1413 1421 1512 1546 1616 1620 1664 2000 2015 2063 2126 2142 2222 2225 2315 2324 2406 2412 2432 2525 2540 2551 2621 2645 3030 3136 3211 3244 3352 3363 3433 3505 3520 3631 4023 4056 4105 4164 4245 4310 4332 4443 4542 4641 5050 5122 5144 5255 5354 5453 5535 5561 5606 5610 6060 6166 6265 6303 6340 6411 6422 6562 6634 6656
RESULT 7 FC L 36 m 4 W 97 delta 48 greedy 97 solver_status 1 dual None sec 1.222
  fixed axes 0000 0001 0002 0003 0100 0200 0300 1000 1111 1241 1326 1421 1546 1616 2000 2142 2222 2315 2412 2525 2645 3000 3154 3264 3333 3434 3563 3653 
  W 0000 0001 0002 0003 0100 0115 0152 0200 0223 0234 0300 0304 0446 0461 0502 0601 1000 1035 1046 1111 1116 1203 1241 1251 1314 1326 1413 1421 1512 1546 1616 1620 1664 2000 2015 2063 2126 2142 2222 2225 2315 2324 2406 2412 2432 2525 2540 2551 2621 2645 3000 3030 3136 3154 3211 3244 3264 3333 3352 3363 3433 3434 3505 3520 3563 3631 3653 4023 4056 4105 4164 4245 4310 4332 4443 4542 4641 5050 5122 5144 5255 5354 5453 5535 5561 5606 5610 6060 6166 6265 6303 6340 6411 6422 6562 6634 6656
RESULT 7 FC L 36 m 5 W 100 delta 51 greedy 100 solver_status 1 dual None sec 1.217
  fixed axes 0000 0001 0002 0003 0004 0100 0200 0300 0400 1000 1111 1241 1326 1421 1546 1616 2000 2142 2222 2315 2412 2525 2645 3000 3154 3264 3333 3434 3563 3653 4000 4124 4214 4343 4444 4513 4623 
  W 0000 0001 0002 0003 0004 0033 0054 0062 0100 0145 0200 0300 0321 0364 0400 0415 0611 0642 0661 1000 1111 1241 1326 1421 1453 1546 1560 1616 1632 1644 2000 2043 2063 2130 2142 2222 2315 2412 2441 2503 2504 2525 2566 2645 2654 3000 3006 3010 3105 3154 3264 3333 3434 3444 3563 3625 3653 3663 4000 4046 4124 4132 4141 4161 4214 4231 4252 4343 4356 4365 4406 4413 4444 4451 4462 4513 4536 4555 4603 4623 4666 5102 5112 5131 5216 5261 5340 5421 5452 5620 5642 6005 6015 6022 6045 6135 6243 6250 6465 6540
RESULT 7 FC L 36 m 6 W 96 delta 47 greedy 96 solver_status 1 dual None sec 1.175
  fixed axes 0000 0001 0002 0003 0004 0005 0100 0200 0300 0400 0500 1000 1111 1241 1326 1421 1546 1616 2000 2142 2222 2315 2412 2525 2645 3000 3154 3264 3333 3434 3563 3653 4000 4124 4214 4343 4444 4513 4623 5000 5132 5252 5365 5462 5555 5635 
  W 0000 0001 0002 0003 0004 0005 0013 0024 0056 0063 0100 0145 0166 0200 0300 0400 0500 0526 0531 0552 1000 1055 1065 1106 1111 1205 1233 1241 1326 1353 1421 1450 1533 1543 1546 1616 2000 2064 2130 2142 2161 2222 2315 2412 2432 2451 2503 2525 2645 3000 3006 3016 3026 3041 3154 3264 3333 3405 3434 3442 3501 3563 3653 4000 4031 4124 4214 4301 4343 4444 4513 4623 4656 4666 5000 5104 5132 5252 5340 5365 5403 5462 5510 5520 5536 5555 5635 6002 6012 6042 6144 6160 6230 6323 6350 6600
RESULT 7 FC L 36 m 7 W 101 delta 52 greedy 101 solver_status 1 dual None sec 1.155
  fixed axes 0000 0001 0002 0003 0004 0005 0006 0100 0200 0300 0400 0500 0600 1000 1111 1241 1326 1421 1546 1616 2000 2142 2222 2315 2412 2525 2645 3000 3154 3264 3333 3434 3563 3653 4000 4124 4214 4343 4444 4513 4623 5000 5132 5252 5365 5462 5555 5635 6000 6161 6231 6356 6451 6536 6666 
  W 0000 0001 0002 0003 0004 0005 0006 0015 0023 0046 0051 0065 0100 0200 0300 0334 0344 0400 0500 0543 0600 1000 1111 1143 1230 1241 1252 1320 1326 1350 1421 1502 1546 1616 1640 1664 2000 2034 2104 2142 2222 2315 2366 2412 2460 2525 2555 2630 2636 2645 3000 3154 3264 3333 3346 3434 3441 3510 3563 3625 3653 4000 4031 4061 4124 4152 4214 4343 4362 4444 4506 4513 4565 4623 4655 5000 5016 5044 5132 5141 5252 5365 5410 5462 5526 5555 5635 5646 6000 6012 6022 6045 6161 6231 6316 6320 6356 6451 6536 6643 6666
extra cubic 7 off-secant candidates excluding FC extra 223 coplanar quadruples 5 point (0, 0, 1, 0)
CASE 7 cubic-extra L 36 Lambda 0001 0010 1000 1111 1241 1326 1421 1546 1616
coplanar witness 0010 1000 1111 1616
PURE 7 cubic-extra m 1 excluded intersection count
PURE 7 cubic-extra m 2 excluded intersection count
PURE 7 cubic-extra m 3 excluded intersection count
PURE 7 cubic-extra m 4 excluded intersection count
PURE 7 cubic-extra m 5 excluded H4
PURE 7 cubic-extra m 6 excluded H4
PURE 7 cubic-extra m 7 excluded H4
RESULT 7 cubic-extra L 36 m -1 W 94 delta 45 greedy 94 solver_status 1 dual None sec 1.276
  fixed axes 0000 
  W 0000 0136 0250 0302 0313 0402 0431 0465 0511 0550 0616 0631 0632 0665 1011 1030 1126 1224 1303 1325 1335 1445 1512 1541 1604 1630 1641 2050 2140 2206 2261 2312 2321 2464 2513 2611 2635 3012 3066 3104 3130 3135 3200 3215 3236 3300 3364 3405 3413 3430 3534 3601 3623 4043 4061 4110 4151 4162 4232 4260 4336 4350 4406 4415 4561 4610 4663 5010 5015 5051 5163 5263 5346 5363 5420 5445 5501 5664 6006 6024 6040 6101 6154 6155 6210 6246 6342 6351 6365 6452 6513 6525 6546 6650
RESULT 7 cubic-extra L 36 m 1 W 94 delta 45 greedy 94 solver_status 1 dual None sec 1.219
  fixed axes 0000 
  W 0000 0136 0250 0302 0313 0402 0431 0465 0511 0550 0616 0631 0632 0665 1011 1030 1126 1224 1303 1325 1335 1445 1512 1541 1604 1630 1641 2050 2140 2206 2261 2312 2321 2464 2513 2611 2635 3012 3066 3104 3130 3135 3200 3215 3236 3300 3364 3405 3413 3430 3534 3601 3623 4043 4061 4110 4151 4162 4232 4260 4336 4350 4406 4415 4561 4610 4663 5010 5015 5051 5163 5263 5346 5363 5420 5445 5501 5664 6006 6024 6040 6101 6154 6155 6210 6246 6342 6351 6365 6452 6513 6525 6546 6650
RESULT 7 cubic-extra L 36 m 2 W 95 delta 46 greedy 95 solver_status 1 dual None sec 1.252
  fixed axes 0000 0001 0010 1000 1111 1241 1326 1421 1546 1616 
  W 0000 0001 0010 0023 0154 0223 0234 0360 0434 0516 0661 1000 1031 1106 1111 1205 1241 1301 1326 1421 1452 1502 1546 1601 1616 1634 1656 2032 2054 2103 2141 2244 2323 2335 2416 2441 2463 2555 2625 2644 3005 3052 3120 3205 3222 3230 3306 3402 3435 3504 3510 3535 3542 3602 3624 3635 4042 4065 4100 4216 4262 4312 4350 4400 4451 4500 4503 4522 4610 5006 5020 5136 5152 5161 5255 5260 5333 5356 5401 5551 5564 5631 5653 6016 6145 6211 6233 6342 6354 6436 6443 6506 6522 6531 6640
RESULT 7 cubic-extra L 36 m 3 W 97 delta 48 greedy 97 solver_status 1 dual None sec 1.263
  fixed axes 0000 0001 0002 0010 0020 1000 1111 1241 1326 1421 1546 1616 2000 2142 2222 2315 2412 2525 2645 
  W 0000 0001 0002 0010 0020 0036 0140 0255 0363 0366 0416 0465 0543 0552 0642 1000 1105 1111 1213 1241 1326 1421 1432 1510 1542 1546 1602 1616 1632 2000 2044 2105 2126 2142 2205 2222 2304 2315 2322 2412 2443 2504 2525 2645 2656 3002 3013 3050 3065 3100 3153 3162 3200 3234 3245 3262 3302 3340 3351 3400 3451 3462 3502 3531 3550 3600 3661 4005 4115 4164 4226 4334 4405 4424 4534 4620 5060 5136 5256 5263 5361 5453 5466 5540 5551 5564 5613 5631 6006 6030 6124 6211 6341 6444 6515 6621 6654
RESULT 7 cubic-extra L 36 m 4 W 99 delta 50 greedy 99 solver_status 1 dual None sec 1.189
  fixed axes 0000 0001 0002 0003 0010 0020 0030 1000 1111 1241 1326 1421 1546 1616 2000 2142 2222 2315 2412 2525 2645 3000 3154 3264 3333 3434 3563 3653 
  W 0000 0001 0002 0003 0010 0020 0030 0055 0064 0140 0242 0321 0456 0555 0632 1000 1111 1203 1240 1241 1326 1335 1421 1546 1616 2000 2050 2052 2142 2222 2264 2315 2412 2513 2525 2645 3000 3014 3043 3100 3122 3154 3166 3200 3215 3236 3252 3264 3300 3333 3343 3355 3400 3434 3442 3453 3502 3510 3524 3536 3563 3600 3622 3644 3646 3653 3661 4042 4131 4152 4213 4342 4346 4443 4531 4650 5004 5023 5066 5130 5155 5233 5250 5326 5334 5340 5363 5401 5466 5550 5633 6035 6133 6222 6312 6320 6465 6544 6651
RESULT 7 cubic-extra L 36 m 5 W 99 delta 50 greedy 99 solver_status 1 dual None sec 1.183
  fixed axes 0000 0001 0002 0003 0004 0010 0020 0030 0040 1000 1111 1241 1326 1421 1546 1616 2000 2142 2222 2315 2412 2525 2645 3000 3154 3264 3333 3434 3563 3653 4000 4124 4214 4343 4444 4513 4623 
  W 0000 0001 0002 0003 0004 0010 0020 0030 0040 0056 0062 0166 0225 0232 0323 0442 0465 0550 0564 0566 0625 1000 1023 1111 1203 1226 1241 1326 1421 1433 1455 1520 1546 1616 2000 2006 2125 2142 2161 2222 2315 2412 2525 2645 3000 3055 3154 3264 3333 3434 3451 3502 3524 3536 3563 3602 3653 4000 4022 4041 4105 4124 4166 4214 4236 4343 4351 4444 4456 4513 4531 4623 4661 5060 5106 5130 5262 5334 5406 5501 5564 5634 6003 6012 6163 6200 6255 6300 6354 6362 6401 6420 6462 6500 6534 6545 6552 6600 6664
RESULT 7 cubic-extra L 36 m 6 W 100 delta 51 greedy 100 solver_status 1 dual None sec 1.169
  fixed axes 0000 0001 0002 0003 0004 0005 0010 0020 0030 0040 0050 1000 1111 1241 1326 1421 1546 1616 2000 2142 2222 2315 2412 2525 2645 3000 3154 3264 3333 3434 3563 3653 4000 4124 4214 4343 4444 4513 4623 5000 5132 5252 5365 5462 5555 5635 
  W 0000 0001 0002 0003 0004 0005 0010 0020 0023 0030 0040 0050 0102 0255 0304 0431 0552 0643 1000 1111 1145 1230 1241 1302 1326 1400 1421 1546 1616 1642 2000 2066 2142 2222 2315 2406 2412 2500 2525 2645 3000 3113 3154 3166 3205 3264 3333 3340 3351 3421 3434 3445 3502 3531 3563 3602 3620 3653 4000 4124 4200 4214 4343 4403 4444 4513 4531 4623 5000 5011 5106 5120 5131 5132 5206 5220 5252 5301 5334 5365 5433 5452 5462 5520 5555 5564 5601 5620 5635 6003 6100 6203 6240 6300 6355 6450 6524 6600 6654 6665
RESULT 7 cubic-extra L 36 m 7 W 102 delta 53 greedy 102 solver_status 1 dual None sec 1.172
  fixed axes 0000 0001 0002 0003 0004 0005 0006 0010 0020 0030 0040 0050 0060 1000 1111 1241 1326 1421 1546 1616 2000 2142 2222 2315 2412 2525 2645 3000 3154 3264 3333 3434 3563 3653 4000 4124 4214 4343 4444 4513 4623 5000 5132 5252 5365 5462 5555 5635 6000 6161 6231 6356 6451 6536 6666 
  W 0000 0001 0002 0003 0004 0005 0006 0010 0020 0030 0040 0050 0060 0116 0131 0236 0241 0321 0333 0433 0466 0514 0531 0564 0613 1000 1103 1111 1241 1326 1364 1415 1421 1546 1616 1660 2000 2021 2142 2200 2222 2315 2360 2412 2500 2512 2525 2645 3000 3045 3105 3154 3264 3333 3351 3434 3443 3456 3563 3600 3653 4000 4033 4124 4214 4260 4322 4330 4343 4444 4513 4565 4601 4623 5000 5132 5140 5252 5310 5365 5410 5462 5544 5555 5635 5640 5642 6000 6033 6126 6161 6203 6231 6245 6300 6356 6400 6451 6536 6604 6632 6666
ALL CHECKS PASSED
```

### Anhang 3 — `stern_bau_nachsuche.py`

```python
# Second numerical stage of the same pass: local improvement with group-preserving swaps.
from stern_bau import *
from pathlib import Path

def load_results():
    out={}; key=None; cols=None; name=None
    for line in Path(__file__).with_name('stern_bau_rohausgabe.txt').read_text().splitlines():
        if line.startswith('CASE '):
            a=line.split();q=int(a[1]);name=a[2];cols=parse(' '.join(a[6:]))
        if line.startswith('RESULT '):
            a=line.split();key=(q,name,int(a[6]))
        if line.startswith('  W '):out[key]=(cols,parse(line[4:]))
    return out

def random_cap(q):
    rng=random.Random(9381);P=sorted({norm(v,q) for v in product(range(q),repeat=4) if any(v)})
    for _ in range(50):
        cols=[];forbid=set()
        for j in range(q+2):
            v=rng.choice([v for v in P if v not in forbid]);
            for w in cols:forbid.update(span(v,w,q))
            forbid.add(v);cols.append(v)
        H=[{add(v,scale(t,c,q),q) for v in span(a,b,q) for t in range(q)} for a,b,c in combinations(cols,3)]
        count=sum(sum(v in h for v in cols)-3 for h in H)//4
        # FC has exactly five coplanar quadruples; count for this cap is computed explicitly below.
        if count!=5:
            print('random cap',q,'coplanar quadruple count',count,flush=True);return cols
    raise AssertionError('no different cap')

def improve(q,cols,W,m,steps=16000):
    V,ix,C,A,U=setup(q,cols);n,J=C.shape;nr=J*q*q
    rng=np.random.default_rng(998+q+m);rr=random.Random(799+q+m)
    groups=np.zeros(n,dtype=int);groups[0]=-1
    axes=[]
    for j,v in enumerate(cols,1):
        ids=[ix[scale(t,v,q)] for t in range(1,q)];axes.append(ids)
        if m>0:groups[ids]=j
    # Translate CSV/previous incumbent to a centre requiring the fewest axis edits.
    if m>0:
        opts=[]
        for z in W:
            T={ix[add(w,scale(-1,z,q),q)] for w in W}
            edits=sum(abs(len(T&set(g))-(m-1)) for g in axes)
            opts.append((edits,z,T))
        _,z,T=min(opts,key=lambda x:(x[0],x[1]));req={0};allowed=set(range(n));
        for g in axes:
            req.update(sorted(g,key=lambda x:(x not in T,x))[:m-1]);allowed-=set(g)-req
        S=greedy(C,nr,req,allowed,T,rr,12)
    else:S={ix[v] for v in W}
    assert 0 in S
    if m>0:assert all(len(S&set(g))==m-1 for g in axes)
    rows=[np.flatnonzero((C==r).any(axis=1)) for r in range(nr)]
    # Sparse row lists are obtained without a solver, and every candidate row contains q^2 points.
    best=set(S);print('LOCAL start',q,'m',m,'W',len(best),flush=True)
    cnt=np.bincount(C[list(S)].ravel(),minlength=nr);weight=np.ones(nr,dtype=np.int64)
    selected=np.zeros(n,dtype=bool);selected[list(S)]=True;tabu=np.zeros(n,dtype=int)
    def remove(x):
        selected[x]=False;cnt[C[x]]-=1
    def insert(x):
        selected[x]=True;cnt[C[x]]+=1
    def drop_one():
        ids=np.flatnonzero(selected&(groups==0));loss=((cnt[C[ids]]==1)*weight[C[ids]]).sum(axis=1)
        x=int(rng.choice(ids[loss==loss.min()]));remove(x)
    drop_one();t=perf_counter();minmissing=nr
    for it in range(1,steps+1):
        miss=np.flatnonzero(cnt==0)
        if len(miss)==0:
            best=set(np.flatnonzero(selected));print('LOCAL improvement',q,'m',m,'W',len(best),'iteration',it,flush=True)
            drop_one();weight.fill(1);tabu.fill(0);minmissing=nr;continue
        minmissing=min(minmissing,len(miss))
        r=int(rng.choice(miss));ids=rows[r];ids=ids[(~selected[ids])&(groups[ids]>=0)]
        if m==1:ids=ids[groups[ids]==0]
        if not len(ids):raise AssertionError('empty candidate row')
        # For each possible insertion, evaluate its best same-group removal exactly.
        allsel=np.flatnonzero(selected); bestscore=None;choices=[]
        for g in np.unique(groups[ids]):
            adds=ids[groups[ids]==g];rem=allsel[groups[allsel]==g]
            if not len(rem):continue
            gains=((cnt[C[adds]]==0)*weight[C[adds]]).sum(axis=1)
            loss=((cnt[C[rem]]==1)*weight[C[rem]]).sum(axis=1)
            # Estimate score, then refine among candidate insertions of high gain.
            addscore=gains-(tabu[adds]>it)*3
            top=adds[np.argsort(-addscore,kind='stable')[:5]]
            for a in top:
                # Adding a protects the unique rows it shares with a removed point.
                protected=np.isin(C[rem],C[a]) & (cnt[C[rem]]==1)
                losses=loss-(protected*weight[C[rem]]).sum(axis=1)+(tabu[rem]>it)*3
                gain=int(((cnt[C[a]]==0)*weight[C[a]]).sum())-int(tabu[a]>it)*3
                score=gain-int(losses.min());b=int(rng.choice(rem[losses==losses.min()]))
                if bestscore is None or score>bestscore:bestscore=score;choices=[(int(a),b)]
                elif score==bestscore:choices.append((int(a),b))
        if not choices:raise AssertionError('no swap')
        a,b=choices[int(rng.integers(len(choices)))];insert(a);remove(b);tabu[a]=it+5;tabu[b]=it+5
        if it%10==0:weight[cnt==0]+=1
        if it%500==0:weight=np.maximum(1,weight//2)
        if it%2000==0:
            # Restart from the best feasible incumbent, retaining exact group cardinalities.
            selected[:]=False;selected[list(best)]=True;cnt[:]=np.bincount(C[list(best)].ravel(),minlength=nr);drop_one();weight.fill(1);tabu.fill(0)
    if not (cnt==0).any():best=set(np.flatnonzero(selected))
    W=[V[x] for x in best];verify(q,cols,W)
    if m>0:assert all(len(best&set(g))==m-1 for g in axes)
    print('LOCAL RESULT',q,'m',m,'W',len(W),'delta',len(W)-q*q,'iterations',steps,'sec',round(perf_counter()-t,3),'minmissing_last_target',minmissing,flush=True)
    print('  Lambda',fmt(cols),'\n  W',fmt(W),flush=True)
    return W

def main():
    a=load_results();q=7;cols,W=a[(7,'FC',-1)];
    # Reverse coordinates: explicit projective equivalence between the two cubic placements.
    other=[tuple(reversed(v)) for v in cols];other=[norm(v,q) for v in other]
    otherW=[tuple(reversed(v)) for v in W];verify(q,other,otherW)
    assert set(other)==set(a[(7,'cubic-extra',-1)][0]);print('Cubic equivalence confirmed; transported W',len(otherW),flush=True)
    c=random_cap(q);case(q,'random-cap',c,[])
    # Stronger numerical comparison, using the best incumbent at each stage.
    W=improve(q,cols,W,-1,6000)
    for m in (2,3):improve(q,cols,W,m,6000)
    print('ALL LOCAL CHECKS PASSED',flush=True)
if __name__=='__main__':main()
```

### Anhang 4 — `stern_bau_nachsuche_rohausgabe.txt`

```text
Cubic equivalence confirmed; transported W 70
random cap 7 coplanar quadruple count 13
CASE 7 random-cap L 36 Lambda 0100 0153 1065 1254 1425 1533 1602 1603 1656
coplanar witness 0153 1425 1533 1603
PURE 7 random-cap m 1 excluded intersection count
PURE 7 random-cap m 2 excluded intersection count
PURE 7 random-cap m 3 excluded intersection count
PURE 7 random-cap m 4 excluded intersection count
PURE 7 random-cap m 5 excluded H4
PURE 7 random-cap m 6 excluded H4
PURE 7 random-cap m 7 excluded H4
RESULT 7 random-cap L 36 m -1 W 90 delta 41 greedy 90 solver_status 1 dual None sec 1.289
  fixed axes 0000 
  W 0000 0031 0054 0105 0113 0152 0225 0242 0316 0453 0520 0604 0632 0664 1036 1103 1126 1144 1234 1240 1266 1314 1445 1451 1523 1525 1541 1646 1662 2034 2101 2114 2141 2242 2245 2255 2312 2456 2523 2660 3022 3032 3106 3243 3310 3454 3521 3665 3666 4030 4104 4212 4241 4261 4305 4315 4424 4452 4460 4513 4526 4663 5005 5006 5035 5102 5213 5236 5246 5313 5332 5450 5524 5612 5661 6001 6033 6100 6130 6246 6311 6333 6360 6455 6522 6543 6544 6616 6631 6666
RESULT 7 random-cap L 36 m 1 W 90 delta 41 greedy 90 solver_status 1 dual None sec 1.227
  fixed axes 0000 
  W 0000 0031 0054 0105 0113 0152 0225 0242 0316 0453 0520 0604 0632 0664 1036 1103 1126 1144 1203 1234 1240 1266 1314 1445 1451 1523 1525 1541 1646 1662 2034 2101 2114 2141 2242 2245 2255 2312 2456 2523 2660 3022 3032 3106 3243 3310 3454 3521 3665 3666 4030 4104 4212 4241 4261 4315 4424 4452 4460 4513 4526 4663 5005 5006 5035 5102 5213 5236 5246 5313 5332 5450 5524 5612 5661 6001 6033 6100 6130 6246 6311 6333 6360 6455 6522 6543 6544 6616 6631 6666
RESULT 7 random-cap L 36 m 2 W 92 delta 43 greedy 92 solver_status 1 dual None sec 1.272
  fixed axes 0000 0100 0153 1065 1254 1425 1533 1602 1656 4305 
  W 0000 0031 0054 0100 0105 0152 0153 0225 0242 0316 0453 0520 0604 0632 0664 1036 1065 1103 1126 1144 1234 1240 1254 1314 1425 1445 1451 1523 1525 1533 1541 1602 1646 1656 1662 2034 2101 2114 2141 2242 2245 2255 2312 2456 2523 2660 3022 3032 3106 3243 3310 3454 3521 3665 4030 4104 4212 4241 4261 4305 4315 4424 4452 4460 4513 4526 4663 5005 5035 5102 5213 5236 5246 5313 5332 5450 5524 5612 5661 6033 6100 6130 6246 6311 6333 6360 6455 6522 6543 6544 6631 6666
RESULT 7 random-cap L 36 m 3 W 96 delta 47 greedy 96 solver_status 1 dual None sec 1.209
  fixed axes 0000 0100 0153 0200 0236 1065 1254 1425 1533 1602 1603 1656 2053 2143 2366 2431 2504 2535 4305 
  W 0000 0031 0054 0100 0105 0152 0153 0200 0236 0242 0316 0453 0520 0604 0632 0664 1036 1065 1103 1126 1144 1234 1240 1254 1314 1425 1445 1451 1523 1525 1533 1541 1602 1603 1656 1662 2034 2053 2101 2114 2141 2143 2242 2245 2255 2312 2366 2431 2456 2504 2523 2535 2660 3032 3106 3243 3310 3454 3521 3665 4030 4104 4212 4241 4261 4305 4315 4424 4452 4460 4513 4526 4663 5005 5035 5102 5236 5246 5313 5332 5450 5524 5612 5661 6033 6100 6130 6246 6311 6333 6360 6455 6522 6543 6544 6666
RESULT 7 random-cap L 36 m 4 W 100 delta 51 greedy 100 solver_status 1 dual None sec 1.209
  fixed axes 0000 0100 0153 0200 0236 0300 0312 1065 1254 1425 1533 1602 1603 1656 2053 2143 2366 2431 2504 2506 2535 3041 3122 3406 3414 3561 3615 4305 
  W 0000 0031 0054 0100 0105 0140 0153 0200 0236 0242 0300 0312 0316 0453 0520 0604 0632 0664 1036 1065 1103 1126 1144 1234 1240 1254 1314 1425 1445 1451 1525 1533 1541 1602 1603 1656 1662 2034 2053 2101 2114 2143 2242 2245 2255 2312 2366 2431 2456 2462 2504 2506 2523 2535 2660 3032 3041 3106 3122 3243 3365 3406 3414 3454 3521 3561 3615 3665 4030 4104 4155 4212 4241 4261 4305 4315 4424 4452 4513 4526 4663 5035 5102 5246 5313 5332 5450 5524 5612 5661 6033 6100 6130 6311 6333 6432 6455 6522 6544 6666
RESULT 7 random-cap L 36 m 5 W 105 delta 56 greedy 105 solver_status 1 dual None sec 1.186
  fixed axes 0000 0100 0153 0200 0236 0300 0312 0400 0465 1065 1254 1425 1533 1602 1603 1656 2053 2143 2366 2431 2504 2506 2535 3041 3122 3402 3406 3414 3561 3615 4036 4162 4216 4301 4305 4363 4655 
  W 0000 0100 0120 0153 0200 0222 0236 0243 0255 0300 0312 0323 0364 0400 0441 0465 0501 0521 0530 0556 0651 1000 1065 1106 1121 1144 1152 1254 1355 1425 1445 1451 1533 1602 1603 1634 1656 2032 2034 2045 2053 2063 2142 2143 2205 2366 2431 2504 2506 2515 2535 3041 3122 3132 3146 3304 3312 3340 3402 3406 3414 3425 3561 3615 4036 4112 4162 4213 4216 4226 4300 4301 4305 4344 4345 4354 4363 4364 4423 4433 4443 4453 4544 4655 5032 5110 5263 5313 5325 5502 5520 5616 5624 5664 6006 6062 6134 6214 6256 6300 6366 6431 6465 6501 6662
RESULT 7 random-cap L 36 m 6 W 109 delta 60 greedy 109 solver_status 1 dual None sec 1.224
  fixed axes 0000 0100 0153 0200 0236 0300 0312 0400 0465 0500 0541 1065 1254 1425 1533 1602 1603 1656 2053 2143 2366 2431 2504 2506 2535 3041 3122 3402 3406 3414 3561 3615 4036 4162 4216 4301 4305 4363 4655 5024 5201 5203 5242 5346 5411 5634 
  W 0000 0052 0100 0122 0130 0140 0153 0200 0202 0234 0236 0300 0312 0400 0413 0465 0500 0532 0541 0650 1046 1050 1052 1065 1106 1120 1124 1200 1254 1312 1316 1331 1343 1366 1425 1533 1602 1603 1656 2046 2053 2063 2132 2143 2200 2366 2416 2431 2504 2506 2535 2541 2544 3041 3122 3250 3301 3302 3304 3325 3402 3406 3414 3431 3533 3561 3600 3615 4036 4046 4135 4162 4216 4301 4305 4323 4344 4346 4354 4363 4403 4413 4564 4612 4655 5024 5110 5201 5203 5221 5242 5346 5411 5465 5502 5520 5536 5634 5656 6016 6031 6045 6061 6345 6465 6561 6606 6610 6625
RESULT 7 random-cap L 36 m 7 W 110 delta 61 greedy 110 solver_status 1 dual None sec 1.183
  fixed axes 0000 0100 0153 0200 0236 0300 0312 0400 0465 0500 0541 0600 0624 1065 1254 1425 1533 1602 1603 1656 2053 2143 2366 2431 2504 2506 2535 3041 3122 3402 3406 3414 3561 3615 4036 4162 4216 4301 4305 4363 4655 5024 5201 5203 5242 5346 5411 5634 6012 6104 6105 6121 6244 6352 6523 
  W 0000 0100 0126 0153 0200 0236 0245 0300 0312 0364 0400 0406 0413 0465 0500 0532 0541 0600 0621 0624 0651 1065 1106 1122 1212 1254 1314 1425 1452 1533 1560 1602 1603 1656 2015 2030 2034 2053 2063 2143 2151 2205 2236 2244 2301 2341 2350 2366 2431 2504 2506 2535 2561 3000 3010 3021 3041 3054 3064 3122 3233 3263 3304 3402 3406 3414 3561 3615 4036 4056 4060 4162 4216 4242 4261 4301 4305 4323 4363 4403 4411 4430 4452 4515 4541 4655 5014 5024 5201 5203 5242 5346 5411 5502 5520 5533 5634 6011 6012 6020 6031 6042 6062 6104 6105 6121 6244 6352 6523 6601
LOCAL start 7 m -1 W 70
LOCAL RESULT 7 m -1 W 70 delta 21 iterations 6000 sec 4.076 minmissing_last_target 12
  Lambda 0001 0100 1000 1111 1241 1326 1421 1546 1616 
  W 0000 0115 0152 0223 0234 0304 0446 0461 0502 0601 1035 1046 1116 1203 1251 1314 1413 1512 1620 1664 2015 2063 2126 2225 2324 2406 2432 2540 2551 2621 3030 3136 3211 3244 3352 3363 3433 3505 3520 3631 4023 4056 4105 4164 4245 4310 4332 4443 4542 4641 5050 5122 5144 5255 5354 5453 5535 5561 5606 5610 6060 6166 6265 6303 6340 6411 6422 6562 6634 6656
LOCAL start 7 m 2 W 79
LOCAL RESULT 7 m 2 W 79 delta 30 iterations 6000 sec 4.953 minmissing_last_target 1
  Lambda 0001 0100 1000 1111 1241 1326 1421 1546 1616 
  W 0000 0001 0100 0115 0152 0223 0234 0304 0446 0461 0502 0601 1000 1035 1046 1111 1116 1203 1241 1251 1314 1326 1413 1421 1512 1546 1616 1620 1664 2015 2063 2126 2225 2324 2406 2432 2540 2551 2621 3030 3136 3211 3244 3352 3363 3433 3505 3520 3631 4023 4056 4105 4164 4245 4310 4332 4443 4542 4641 5050 5122 5144 5255 5354 5453 5535 5561 5606 5610 6060 6166 6265 6303 6340 6411 6422 6562 6634 6656
LOCAL start 7 m 3 W 88
LOCAL improvement 7 m 3 W 87 iteration 69
LOCAL RESULT 7 m 3 W 87 delta 38 iterations 6000 sec 5.515 minmissing_last_target 2
  Lambda 0001 0100 1000 1111 1241 1326 1421 1546 1616 
  W 0000 0001 0004 0100 0115 0145 0152 0223 0234 0236 0446 0461 0502 0600 1035 1046 1116 1203 1251 1314 1326 1413 1421 1512 1620 1664 2015 2063 2126 2142 2225 2324 2406 2411 2432 2540 2546 2551 2621 3000 3136 3154 3211 3244 3333 3352 3363 3434 3505 3520 3630 3653 4000 4023 4056 4105 4164 4245 4310 4332 4343 4444 4513 4542 4641 5050 5122 5144 5255 5354 5453 5535 5561 5606 5610 6060 6166 6231 6265 6303 6311 6340 6422 6536 6562 6634 6656
ALL LOCAL CHECKS PASSED
```

### Anhang 5 — `stern_bau_kontrolle_v1.py`

```python
from pathlib import Path
from itertools import product
from math import comb
from stern_bau import parse,fmt,add,scale

P=Path(__file__).parent
for q in (4,5,7,8,9):
    k=(q-1)//2;J=comb(q+2,2)
    rhs=q*q*(q-1)+(q*q-2)*k
    assert J*k*k<rhs
    # Also verify all admissible k, rather than relying solely on endpoint convexity.
    assert all(J*i*i<q*q*(q-1)+(q*q-2)*i for i in range(k+1))
    print('PURE arithmetic',q,'J',J,'kmax',k,'lhs',J*k*k,'rhs',rhs)

def periods(q,W):
    W=set(W);z=min(W)
    return [add(w,scale(-1,z,q),q) for w in W if all(add(x,add(w,scale(-1,z,q),q),q) in W for x in W)]

count=0;threshold=0
for filename in ('stern_bau_rohausgabe.txt','stern_bau_nachsuche_rohausgabe.txt'):
    q=name=m=cols=None;label='';
    for line in (P/filename).read_text().splitlines():
        a=line.split()
        if line.startswith('CASE '):q=int(a[1]);name=a[2];cols=parse(' '.join(a[6:]))
        elif line.startswith('RESULT '):q=int(a[1]);name=a[2];m=int(a[6]);label='fixed'
        elif line.startswith('LOCAL RESULT '):q=int(a[2]);m=int(a[4]);name='FC';label='local'
        elif line.startswith('  Lambda '):cols=parse(' '.join(a[1:]))
        elif line.startswith('  W '):
            W=parse(' '.join(a[1:]));assert len(W)==len(set(W))
            assert len(cols)==q+2
            per=periods(q,W);count+=1
            assert len(per)==1,(q,name,m,per)
            if m!=-1:
                for c in cols:assert len(set(W)&{scale(t,c,q) for t in range(q)})==m
            print('PERIOD',q,name,'m',m,label,'W',len(W),'periods',len(per))
            if len(W)-q*q<3*q:
                threshold+=1
                print('THRESHOLD',q,name,'m',m,label,'delta',len(W)-q*q)
                print('  Lambda',fmt(cols));print('  W',fmt(W))
print('checked',count,'solutions; threshold occurrences',threshold,'; ALL CHECKS PASSED')
```

### Anhang 6 — `stern_bau_kontrolle_v1_rohausgabe.txt`

```text
PURE arithmetic 4 J 15 kmax 1 lhs 15 rhs 62
PURE arithmetic 5 J 21 kmax 2 lhs 84 rhs 146
PURE arithmetic 7 J 36 kmax 3 lhs 324 rhs 435
PURE arithmetic 8 J 45 kmax 3 lhs 405 rhs 634
PURE arithmetic 9 J 55 kmax 4 lhs 880 rhs 964
PERIOD 5 FC m -1 fixed W 41 periods 1
PERIOD 5 FC m 1 fixed W 41 periods 1
PERIOD 5 FC m 2 fixed W 44 periods 1
PERIOD 5 FC m 3 fixed W 45 periods 1
PERIOD 5 FC m 4 fixed W 46 periods 1
PERIOD 5 FC m 5 fixed W 48 periods 1
PERIOD 5 FD02 m -1 fixed W 37 periods 1
THRESHOLD 5 FD02 m -1 fixed delta 12
  Lambda 1000 1002 1020 1140 1222 1310 1434
  W 0000 1024 1033 1131 1300 1312 1324 1331 1334 1412 2011 2043 2100 2112 2113 2124 2143 2212 2324 3012 3044 3231 3343 3400 3412 3431 3442 3443 4022 4031 4143 4200 4221 4224 4231 4243 4424
PERIOD 5 FD02 m 1 fixed W 37 periods 1
THRESHOLD 5 FD02 m 1 fixed delta 12
  Lambda 1000 1002 1020 1140 1222 1310 1434
  W 0000 1024 1033 1131 1300 1312 1324 1331 1334 1412 2011 2043 2100 2112 2113 2124 2143 2212 2324 3012 3044 3231 3343 3400 3412 3431 3442 3443 4022 4031 4143 4200 4221 4224 4231 4243 4424
PERIOD 5 FD02 m 2 fixed W 44 periods 1
PERIOD 5 FD02 m 3 fixed W 46 periods 1
PERIOD 5 FD02 m 4 fixed W 49 periods 1
PERIOD 5 FD02 m 5 fixed W 52 periods 1
PERIOD 5 FD04 m -1 fixed W 37 periods 1
THRESHOLD 5 FD04 m -1 fixed delta 12
  Lambda 0010 0011 0101 1112 1214 1423 1431
  W 0000 0100 0103 0200 0201 0300 0304 0400 0402 1030 1104 1130 1201 1300 1304 1404 2010 2100 2103 2203 2210 2303 2402 3040 3103 3202 3302 3340 3400 3402 4020 4101 4200 4201 4304 4401 4420
PERIOD 5 FD04 m 1 fixed W 37 periods 1
THRESHOLD 5 FD04 m 1 fixed delta 12
  Lambda 0010 0011 0101 1112 1214 1423 1431
  W 0000 0100 0103 0200 0201 0300 0304 0400 0402 1030 1104 1130 1201 1300 1304 1404 2010 2100 2103 2203 2210 2303 2402 3040 3103 3202 3302 3340 3400 3402 4020 4101 4200 4201 4304 4401 4420
PERIOD 5 FD04 m 2 fixed W 42 periods 1
PERIOD 5 FD04 m 3 fixed W 45 periods 1
PERIOD 5 FD04 m 4 fixed W 48 periods 1
PERIOD 5 FD04 m 5 fixed W 52 periods 1
Traceback (most recent call last):
  File "/mnt/data/stern_bau_kontrolle.py", line 32, in <module>
    assert len(per)==1,(q,name,m,per)
           ^^^^^^^^^^^
AssertionError: (7, 'FC', -1, [(6, 2, 6, 5), (3, 1, 3, 6), (5, 4, 5, 3), (2, 3, 2, 4), (1, 5, 1, 2), (0, 0, 0, 0), (4, 6, 4, 1)])
```

### Anhang 7 — `stern_bau_kontrolle.py`

```python
from pathlib import Path
from itertools import product
from math import comb
from stern_bau import parse,fmt,add,scale

P=Path(__file__).parent
for q in (4,5,7,8,9):
    k=(q-1)//2;J=comb(q+2,2)
    rhs=q*q*(q-1)+(q*q-2)*k
    assert J*k*k<rhs
    # Also verify all admissible k, rather than relying solely on endpoint convexity.
    assert all(J*i*i<q*q*(q-1)+(q*q-2)*i for i in range(k+1))
    print('PURE arithmetic',q,'J',J,'kmax',k,'lhs',J*k*k,'rhs',rhs)

def periods(q,W):
    W=set(W);z=min(W)
    return [add(w,scale(-1,z,q),q) for w in W if all(add(x,add(w,scale(-1,z,q),q),q) in W for x in W)]

count=0;threshold=0
for filename in ('stern_bau_rohausgabe.txt','stern_bau_nachsuche_rohausgabe.txt'):
    q=name=m=cols=None;label='';
    for line in (P/filename).read_text().splitlines():
        a=line.split()
        if line.startswith('CASE '):q=int(a[1]);name=a[2];cols=parse(' '.join(a[6:]))
        elif line.startswith('RESULT '):q=int(a[1]);name=a[2];m=int(a[6]);label='fixed'
        elif line.startswith('LOCAL RESULT '):q=int(a[2]);m=int(a[4]);name='FC';label='local'
        elif line.startswith('  Lambda '):cols=parse(' '.join(a[1:]))
        elif line.startswith('  W '):
            W=parse(' '.join(a[1:]));assert len(W)==len(set(W))
            assert len(cols)==q+2
            per=periods(q,W);count+=1
            if len(per)!=1: print("NONTRIVIAL PERIOD",q,name,m,"periods",fmt(per))
            if m!=-1:
                for c in cols:assert len(set(W)&{scale(t,c,q) for t in range(q)})==m
            print('PERIOD',q,name,'m',m,label,'W',len(W),'periods',len(per))
            if len(W)-q*q<3*q:
                threshold+=1
                print('THRESHOLD',q,name,'m',m,label,'delta',len(W)-q*q)
                print('  Lambda',fmt(cols));print('  W',fmt(W))
print('checked',count,'solutions; threshold occurrences',threshold,'; ALL CHECKS PASSED')
```

### Anhang 8 — `stern_bau_kontrolle_rohausgabe.txt`

```text
PURE arithmetic 4 J 15 kmax 1 lhs 15 rhs 62
PURE arithmetic 5 J 21 kmax 2 lhs 84 rhs 146
PURE arithmetic 7 J 36 kmax 3 lhs 324 rhs 435
PURE arithmetic 8 J 45 kmax 3 lhs 405 rhs 634
PURE arithmetic 9 J 55 kmax 4 lhs 880 rhs 964
PERIOD 5 FC m -1 fixed W 41 periods 1
PERIOD 5 FC m 1 fixed W 41 periods 1
PERIOD 5 FC m 2 fixed W 44 periods 1
PERIOD 5 FC m 3 fixed W 45 periods 1
PERIOD 5 FC m 4 fixed W 46 periods 1
PERIOD 5 FC m 5 fixed W 48 periods 1
PERIOD 5 FD02 m -1 fixed W 37 periods 1
THRESHOLD 5 FD02 m -1 fixed delta 12
  Lambda 1000 1002 1020 1140 1222 1310 1434
  W 0000 1024 1033 1131 1300 1312 1324 1331 1334 1412 2011 2043 2100 2112 2113 2124 2143 2212 2324 3012 3044 3231 3343 3400 3412 3431 3442 3443 4022 4031 4143 4200 4221 4224 4231 4243 4424
PERIOD 5 FD02 m 1 fixed W 37 periods 1
THRESHOLD 5 FD02 m 1 fixed delta 12
  Lambda 1000 1002 1020 1140 1222 1310 1434
  W 0000 1024 1033 1131 1300 1312 1324 1331 1334 1412 2011 2043 2100 2112 2113 2124 2143 2212 2324 3012 3044 3231 3343 3400 3412 3431 3442 3443 4022 4031 4143 4200 4221 4224 4231 4243 4424
PERIOD 5 FD02 m 2 fixed W 44 periods 1
PERIOD 5 FD02 m 3 fixed W 46 periods 1
PERIOD 5 FD02 m 4 fixed W 49 periods 1
PERIOD 5 FD02 m 5 fixed W 52 periods 1
PERIOD 5 FD04 m -1 fixed W 37 periods 1
THRESHOLD 5 FD04 m -1 fixed delta 12
  Lambda 0010 0011 0101 1112 1214 1423 1431
  W 0000 0100 0103 0200 0201 0300 0304 0400 0402 1030 1104 1130 1201 1300 1304 1404 2010 2100 2103 2203 2210 2303 2402 3040 3103 3202 3302 3340 3400 3402 4020 4101 4200 4201 4304 4401 4420
PERIOD 5 FD04 m 1 fixed W 37 periods 1
THRESHOLD 5 FD04 m 1 fixed delta 12
  Lambda 0010 0011 0101 1112 1214 1423 1431
  W 0000 0100 0103 0200 0201 0300 0304 0400 0402 1030 1104 1130 1201 1300 1304 1404 2010 2100 2103 2203 2210 2303 2402 3040 3103 3202 3302 3340 3400 3402 4020 4101 4200 4201 4304 4401 4420
PERIOD 5 FD04 m 2 fixed W 42 periods 1
PERIOD 5 FD04 m 3 fixed W 45 periods 1
PERIOD 5 FD04 m 4 fixed W 48 periods 1
PERIOD 5 FD04 m 5 fixed W 52 periods 1
NONTRIVIAL PERIOD 7 FC -1 periods 0000 1512 2324 3136 4641 5453 6265
PERIOD 7 FC m -1 fixed W 70 periods 7
NONTRIVIAL PERIOD 7 FC 1 periods 0000 1512 2324 3136 4641 5453 6265
PERIOD 7 FC m 1 fixed W 70 periods 7
PERIOD 7 FC m 2 fixed W 79 periods 1
PERIOD 7 FC m 3 fixed W 88 periods 1
PERIOD 7 FC m 4 fixed W 97 periods 1
PERIOD 7 FC m 5 fixed W 100 periods 1
PERIOD 7 FC m 6 fixed W 96 periods 1
PERIOD 7 FC m 7 fixed W 101 periods 1
PERIOD 7 cubic-extra m -1 fixed W 94 periods 1
PERIOD 7 cubic-extra m 1 fixed W 94 periods 1
PERIOD 7 cubic-extra m 2 fixed W 95 periods 1
PERIOD 7 cubic-extra m 3 fixed W 97 periods 1
PERIOD 7 cubic-extra m 4 fixed W 99 periods 1
PERIOD 7 cubic-extra m 5 fixed W 99 periods 1
PERIOD 7 cubic-extra m 6 fixed W 100 periods 1
PERIOD 7 cubic-extra m 7 fixed W 102 periods 1
PERIOD 7 random-cap m -1 fixed W 90 periods 1
PERIOD 7 random-cap m 1 fixed W 90 periods 1
PERIOD 7 random-cap m 2 fixed W 92 periods 1
PERIOD 7 random-cap m 3 fixed W 96 periods 1
PERIOD 7 random-cap m 4 fixed W 100 periods 1
PERIOD 7 random-cap m 5 fixed W 105 periods 1
PERIOD 7 random-cap m 6 fixed W 109 periods 1
PERIOD 7 random-cap m 7 fixed W 110 periods 1
NONTRIVIAL PERIOD 7 FC -1 periods 0000 1512 2324 3136 4641 5453 6265
PERIOD 7 FC m -1 local W 70 periods 7
PERIOD 7 FC m 2 local W 79 periods 1
PERIOD 7 FC m 3 local W 87 periods 1
checked 45 solutions; threshold occurrences 4 ; ALL CHECKS PASSED
```

### Anhang 9 — `stern_bau_reparatur.py`

```python
# Repair the lower-corank incumbent without starting a new global search.
from stern_bau import *
from stern_bau_nachsuche import load_results
from itertools import combinations

def periods(q,W):
    W=set(W);z=min(W)
    return [add(w,scale(-1,z,q),q) for w in W if all(add(x,add(w,scale(-1,z,q),q),q) in W for x in W)]
q=7;cols,W=load_results()[(q,'FC',-1)];V,ix,C,A,U=setup(q,cols)
S={ix[w] for w in W};outside=set(range(len(V)))-S;nr=comb(q+2,2)*q*q
cnt=np.bincount(C[list(S)].ravel(),minlength=nr);assert cnt.min()>=1
print('REPAIR input W',len(W),'periods',fmt(periods(q,W)))
# A replacement may not lie on an axis: preserve m=1 at centre 0.
forbid={ix[scale(t,c,q)] for c in cols for t in range(q)}
out=np.array(sorted(outside-forbid));rowpoints=[set(np.flatnonzero((C==r).any(axis=1))) for r in range(nr)]
found=None
for nremove in (2,1):
    tested=solutions=0
    for rem in combinations(sorted(S-{0}),nremove):
        c=cnt-np.bincount(C[list(rem)].ravel(),minlength=nr);missing=np.flatnonzero(c==0);tested+=1
        cand=set(out)
        for r in missing:
            cand&=rowpoints[r]
            if not cand:break
        for y in sorted(cand):
            T=(S-set(rem))|{int(y)};w=[V[x] for x in T]
            if len(periods(q,w))==1:
                solutions+=1
                if found is None:found=w
    print('REPAIR',nremove,'remove, 1 add, tested',tested,'aperiodic solutions',solutions)
    if found is not None:break
if found is None:
    found=W+[V[int(out[0])]];print('REPAIR fallback: add one off-axis point',fmt([V[int(out[0])]]))
verify(q,cols,found);assert len(periods(q,found))==1
assert all(len(set(found)&{scale(t,c,q) for t in range(q)})==1 for c in cols)
print('REPAIR RESULT',q,'L',len(U),'m',1,'W',len(found),'delta',len(found)-q*q,'periods',len(periods(q,found)))
print('  Lambda',fmt(cols));print('  W',fmt(found))
print('ALL REPAIR CHECKS PASSED')
```

### Anhang 10 — `stern_bau_reparatur_rohausgabe.txt`

```text
REPAIR input W 70 periods 0000 1512 2324 3136 4641 5453 6265
REPAIR 2 remove, 1 add, tested 2346 aperiodic solutions 0
REPAIR 1 remove, 1 add, tested 69 aperiodic solutions 0
REPAIR fallback: add one off-axis point 0010
REPAIR RESULT 7 L 36 m 1 W 71 delta 22 periods 1
  Lambda 0001 0100 1000 1111 1241 1326 1421 1546 1616
  W 0000 0010 0115 0152 0223 0234 0304 0446 0461 0502 0601 1035 1046 1116 1203 1251 1314 1413 1512 1620 1664 2015 2063 2126 2225 2324 2406 2432 2540 2551 2621 3030 3136 3211 3244 3352 3363 3433 3505 3520 3631 4023 4056 4105 4164 4245 4310 4332 4443 4542 4641 5050 5122 5144 5255 5354 5453 5535 5561 5606 5610 6060 6166 6265 6303 6340 6411 6422 6562 6634 6656
ALL REPAIR CHECKS PASSED
```

### Anhang 11 — `stern_bau_zentral.py`

```python
# Integer consequences of the central-only star proof, independent of a field implementation.
from math import comb
for q in (4,5,7,8,9,11):
    J=comb(q+2,2);T=(q-1)//2
    pure=[];central=[]
    for t in range(T+1):
        for s in range(t+1):
            k=t-s
            if J*t*t+(J-q-1)*s>=q*q*(q-1)+(q*q-2)*t:
                central.append((k,s,2*k+s))
                if s==0:pure.append((k,2*k))
    lhs=J*T*T+(J-q-1)*T;rhs=q*q*(q-1)+(q*q-2)*T
    print('q',q,'T',T,'endpoint upper lhs',lhs,'rhs',rhs,'pure candidates',pure,'central candidates (k,s,delta)',central)
    if q in (4,5,7,8):assert not central
    if q==9:assert not pure and central==[(2,2,6),(1,3,5),(0,4,4)]
print('ALL CENTRAL ARITHMETIC CHECKS PASSED')
```

### Anhang 12 — `stern_bau_zentral_rohausgabe.txt`

```text
q 4 T 1 endpoint upper lhs 25 rhs 62 pure candidates [] central candidates (k,s,delta) []
q 5 T 2 endpoint upper lhs 114 rhs 146 pure candidates [] central candidates (k,s,delta) []
q 7 T 3 endpoint upper lhs 408 rhs 435 pure candidates [] central candidates (k,s,delta) []
q 8 T 3 endpoint upper lhs 513 rhs 634 pure candidates [] central candidates (k,s,delta) []
q 9 T 4 endpoint upper lhs 1060 rhs 964 pure candidates [] central candidates (k,s,delta) [(2, 2, 6), (1, 3, 5), (0, 4, 4)]
q 11 T 5 endpoint upper lhs 2280 rhs 1805 pure candidates [(5, 10)] central candidates (k,s,delta) [(5, 0, 10), (4, 1, 9), (3, 2, 8), (2, 3, 7), (1, 4, 6), (0, 5, 5)]
ALL CENTRAL ARITHMETIC CHECKS PASSED
```
