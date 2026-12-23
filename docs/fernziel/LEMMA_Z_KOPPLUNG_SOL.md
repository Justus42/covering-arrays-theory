# Lemma Z: Gekappte Überlast bei einer Überlagerung

Codex (Sol), Theoriebeitrag auf `main @ 12cb4c05` nach #713. Dots Restpoolbefund motiviert das gemeinsame Budget in §2. Fables Z2/Z2′ und N10′ liefern die Größen, die §3 vergleicht. Nachtrag 188 koppelt Würfel über Defektterme in einem einzelnen Array. Hier ist die gemeinsame Ressource eine vorgegebene Menge von Zusatzzeilen. [Daszko-Transfer](R3_TQ_DASZKO_TRANSFER_DOT.md) · [Zweig (b)](LEMMA_Z_ZWEIG_B_FABLE.md) · [Kopplung aus Nachtrag 188](LEMMA_Z_KOPPLUNG_FABLE.md) · [Ansatzregister](../ANSAETZE.md)

| Aussage | Belegart | Geltungsbereich |
|---|---|---|
| **S1.** Für eine vorgegebene Familie von Viererschnitten verursachen höchstens `O(Q)` Zusatzzeilen insgesamt nur `O(q^{1/2}B)` Zuwachs an gekappter Überlast. | C, Handbeweis. Endliche Kontrollrechnungen in §5. | Blockierende Mengen mit (L), fester Anker, Fenster vor und nach dem Zusatz. |
| **S2.** Bei beweglicher Schwereschwelle kostet der Zuwachs zusätzlich die bereits vorhandenen Ecken der neu schwer gewordenen Schnitte. Eine gemischte Überschussbilanz kontrolliert diese Umbuchung. Kleinheit von `Ξ/(qB)` auf jeder festen Schwelle `αq²` bleibt unter `O(Q)` Zusatzzeilen erhalten. | C, Handbeweis. Endliche Kontrollrechnungen in §5. | Dieselbe Klasse, Schichtfilter wie in N10′ zulässig. |
| **S3.** Eine Vereinigung von `s = o(q)` Scheiben mit höchstens einer Zusatzzeile je altem Wort kann Überlast auf der Skala `qB` nur aus Schnitten übernehmen, deren Altüberschuss über `b−sq` lag. | C, Handbeweis. Endliche Kontrollrechnungen in §5. | Dieselbe Klasse, Scheiben dürfen sich schneiden und verschiedene Richtungen haben. |
| **S4.** Eine Überschussmasse `≤ Q` mit Gewichten in `{0,1}` kann über einem festen Anteil der alten Wörter schwere Viererschnitte erzeugen. Das geht selbst in einem Zeilenmodell mit (L), das bis auf eine alle Stärke-`q`-Projektionen erfüllt. Die bezeugenden Viererschnitte sind lokal blockierend. | C, probabilistischer Existenzbeweis und deterministische Auswahlregel. Exakter Test bei `q = 7`. | Zeilenmodell mit einer Projektionslücke, für Primzahlen `q ≥ 7`. |

Die Belegart C bezeichnet hier eine Lieferung vor Fremdgegenlese.

## 1. Größen und Vergleich

Sei `S` eine blockierende Menge auf `q+2` Spalten. Fixiere zwei Anker. Im Raum `X = [q]^q` der alten Wörter sei `B = q^q`, `Q = q^{q−2}` und `J = binom(q,2)`. Es gilt (L) aus N10′, also höchstens ein Punkt jeder Ankerschicht auf jeder alten Koordinatengeraden. Schreibe `T_σ` für die Schicht zur Ankerfarbe `σ`, `δ(x)` für die Zeilenzahl über `x` abzüglich eins und `d = Σ_x δ(x)`. Alte Zweiflächen `F` entsprechen Viererschnitten mit freien Ankern. Ihr Überschuss ist `k_F = Σ_{x∈F} δ(x)`. Für jede Schicht gilt `m_F(σ) = |T_σ ∩ F| ∈ [1,q]` und `Σ_σ (m_F(σ)−1) = k_F`.

Für ein altes Wort `x` und eine Farbe `σ` sei `I(x,σ)` die Menge der alten Richtungen, in denen `x` einen Nachbarn aus `T_σ` hat. Nach (L) ist `g_σ(x) = |I(x,σ)|` zugleich die Nachbarzahl. Für ein Richtungspaar `{i,j} ⊆ I(x,σ)` gibt es genau eine entsprechende Fläche `F` durch `x`. Darin ist `(x,σ)` eine Ecke. Für eine beliebige Flächenfamilie `ℋ` und eine Farbmenge `𝒩` setze

\[
  \Xi_{\mathcal H,\mathcal N}(S)=
  \sum_{x\text{ einfarbig}}\sum_{\sigma\in\mathcal N}
  \min\{c_{\mathcal H}(x,\sigma),(g_\sigma(x)-1)_+\},
\]

wobei `c_ℋ` die Ecken aus `ℋ` zählt. `Ξ_{b,𝒩}(S)` nimmt `ℋ = {F : k_F > b}`. Das ist bei passendem `b` und Filter `𝒩` die Größe aus N10′.

Verglichen werden `S ⊆ S⁺` mit (L) am selben Ankerpaar. Bezeichne `r=|S⁺∖S|`, `d⁺=d+r`, `w(x)` als Zusatzzeilenzahl über `x` und `w_F=Σ_{x∈F}w(x)`. Damit ist `k_F⁺=k_F+w_F`. In allen Formeln darf `𝒩` vorgegeben oder nach dem Zusatz gewählt werden, solange auf beiden Seiten dieselben Farben summiert werden. Bei einem festen Grenzwert für normale Schichten sind alle in `S⁺` normalen Farben bereits in `S` normal. Für N10′ mit Fensterkonstante `C′` kann man auf beiden Seiten `Q/(4C′q)` nehmen und die rechte Seite nach Bedarf über alle dort normalen Farben summieren.

## 2. Gemeinsames Nachbarbudget (S1)

Für jede Familie `ℋ`, jede Farbmenge `𝒩` und jede ganze Zahl `ℓ ≥ 1` gilt

\[
\Xi_{\mathcal H,\mathcal N}(S^+)\le
\Xi_{\mathcal H,\mathcal N}(S)+E_\ell,
\qquad
E_\ell=\ell q(q-1)r+\frac{2qJd^+}{\ell+1}.\tag{1}
\]

Die Schranke gilt auch bei Einschränkung beider Seiten auf dieselbe Wortmenge. `ℋ` kann nach Sichtung beider Mengen gewählt werden. Entscheidend ist, dass dieselbe Familie in beiden Summen steht.

**Beweis.** Jeder in `S⁺` einfarbige Punkt war in `S` einfarbig, weil `S` blockiert. Schreibe für einen solchen Punkt und eine Farbe `g=g_σ(x)`, `g⁺=g_σ⁺(x)` und `h=g⁺−g`. Bei `g⁺ ≤ ℓ` kann jedes neue Richtungselement mit höchstens `ℓ−1` anderen Elementen ein Eckpaar bilden. Der erste Eingang des Minimums steigt somit um höchstens `(ℓ−1)h`, der zweite um höchstens `h`. Die Summe beider Zuwächse, `ℓh`, ist eine obere Schranke für den Zuwachs des Minimums. Global ist

\[
\sum_{x,\sigma} (g_\sigma^+(x)-g_\sigma(x))=q(q-1)r.\tag{2}
\]

Hier wird jede Zusatzzeile an ihren `q(q−1)` Nachbarwörtern gebucht. Dieselbe Nachbarinzidenz kann Ecken in mehreren verschiedenen Viererschnitten erzeugen, erscheint in (2) aber nur einmal.

Bei `g⁺ > ℓ` kann man den ganzen Beitrag durch `g⁺−1 ≤ 2 binom(g⁺,2)/(ℓ+1)` bezahlen. Nach (L) erzeugen die `m_F⁺(σ)` Punkte in `F` genau `m_F⁺(σ)(m_F⁺(σ)−1)` Ecken, je eine für jedes geordnete Paar verschiedener Punkte. Die erste freie Koordinate des einen und die zweite des anderen bestimmen die Ecke. Daher

\[
 \sum_{x,\sigma}\binom{g_\sigma^+(x)}2
 =\sum_{F,\sigma}m_F^+(\sigma)(m_F^+(\sigma)-1)
 \le q\sum_F k_F^+=qJd^+ .\tag{3}
\]

(2) und (3) geben (1). Für `r ≤ DQ`, `d⁺ ≤ C′Q` und `ℓ = ⌊√q⌋` folgt `E_ℓ ≤ (D+C′)√q B`. ∎

Damit begrenzen beide Budgets **gemeinsam** den Zuwachs aus allen Schnitten und allen betrachteten Schichten. In einer getrennten Schnittbilanz könnte jede Zusatzzeile mit bis zu `q−1` neu gebildeten Eckpaaren je Nachbarwort angesetzt werden. (1) spart diesen Faktor, weil gerade die großen Nachbarpools ihre Zahlung aus (3) erhalten. Die Aussage verwendet Endpunkte aus mehreren Schnitten am selben alten Wort und die Zahl der Zusatzzeilen als gemeinsames Budget.

## 3. Schwellenwechsel (S2 und S3)

Für `0 ≤ a < b` seien `𝒫(a,b)={F : k_F ≤ a, k_F+w_F > b}` die über die Lücke gehobenen Schnitte. Dann gilt

\[
\begin{aligned}
\Xi_{b,\mathcal N}(S^+) &\le \Xi_{a,\mathcal N}(S)+E_\ell
   + q\sum_{F\in\mathcal P(a,b)} k_F,\qquad\tag{4}\\
\sum_{F\in\mathcal P(a,b)} k_F
 &\le \frac{1}{b-a}\sum_{F:k_F\le a} k_F w_F
 \le \frac{a}{b-a}Jr .\qquad\tag{5}
\end{aligned}
\]

**Beweis.** Wende (1) auf die Familie `{F : k_F⁺ > b}` an. Im alten Array liegen diese Flächen entweder in `{F : k_F > a}` oder in `𝒫(a,b)`. Das Minimum am Paar `(x,σ)` steigt bei Aufnahme von `𝒫(a,b)` um höchstens die Zahl der alten Ecken dort. Die alten Ecken in `F` summieren sich auf `Σ_σ m_F(σ)(m_F(σ)−1) ≤ qk_F`. Auf `𝒫(a,b)` gilt `w_F > b−a` und `Σ_F w_F=Jr`. ∎

Die erste rechte Seite in (5) kann die räumliche Trennung von Altüberschuss und Zusatz messen. Ohne Abschneiden bei `a` hat sie den Zähler

\[
 \sum_F k_F w_F = J\sum_x \delta(x)w(x)
 +(q-1)\sum_{\operatorname{dist}(x,y)=1}\delta(x)w(y)
 +\sum_{\operatorname{dist}(x,y)=2}\delta(x)w(y).\tag{6}
\]

Ein gleiches Wort liegt in `J` Flächen, ein Abstand-1-Paar in `q−1` und ein Abstand-2-Paar in einer. Die Paarrollen sind fest, mit Altüberschuss an `x` und Zusatz an `y`. (6) ist die gemischte Fassung der Flächen-Paarbilanz aus Z3/N13. Für feste `0 < α < β`, `a=αq²`, `b=βq²` und `r=O(Q)` folgt aus (4) bereits bei `Σ_{F:k_F≤a} k_Fw_F=o(q²B)` die Schranke `Ξ_{b,𝒩}(S⁺) ≤ Ξ_{a,𝒩}(S)+o(qB)`.

**Folgerung für N10′.** Bei `r ≤ DQ` und festen `D ≥ 1`, `C′` und `β > 0` folgt

\[
 \frac{\Xi_{\beta q^2,\mathcal N}(S^+)}{qB}
 \le \frac{\Xi_{\alpha q^2,\mathcal N}(S)}{qB}
       +\frac D2\frac{\alpha}{\beta-\alpha}+O_{D,C'}(q^{-1/2}) .\tag{7}
\]

Hat `S⁺` mindestens `qB/16` bei `β=1/(32C′²)`, dann hat `S` für `α=β/(1+32D)` bei hinreichend großem `q` schon mindestens `qB/32` unter demselben Schichtfilter. Gilt auf einer Folge `Ξ_{αq²,𝒩}(S)=o(qB)` für jede feste positive `α`, liefert (7) für jedes feste `β>0` zunächst einen Limes superior von höchstens `Dα/(2(β−α))`. Mit `α ↓ 0` ergibt sich `Ξ_{βq²,𝒩}(S⁺)=o(qB)`. Das ist eine Stabilitätsaussage über mehrere Schwellen. Die Umbuchung bei festgehaltener Schwelle und unbekanntem Ausgangsprofil bleibt offen.

**Scheibenfassung (S3).** Sei der Zusatz über einer Vereinigung `U` von `s` alten Scheiben der Kodimension zwei getragen und `w(x) ≤ 1`. Für `b ≥ sq` gilt

\[
 \Xi_{b,\mathcal N}(S^+)\le \Xi_{b-sq,\mathcal N}(S)+E_\ell
       +q(q-1)(sQ+d^+).\tag{8}
\]

Für `x∉U` ist jede Fläche durch `x` in keiner Zusatzscheibe enthalten. Ihr Schnitt mit jeder Zusatzscheibe hat höchstens `q` Wörter, also `w_F ≤ sq`. Ist die Fläche danach schwer, galt zuvor `k_F>b-sq`. Auf `X∖U` folgt (8) aus (1). Über `U` ist die gesamte Überlast höchstens `Σ_{x∈U,σ}g_σ⁺(x)`. Die eine Grundzeile je Wort liefert `q(q−1)|U|` Nachbarinzidenzen, alle übrigen höchstens `q(q−1)d⁺`. Wegen `|U|≤sQ` folgt (8). Für `s=o(q)` ist der Fehler mit `ℓ=⌊√q⌋` von Ordnung `o(qB)`. Das erfasst auch den vorgeschlagenen Umbuchungstest mit mehreren Scheiben, wenn der Zusatz je altem Wort einfach ist. Die Schranke lässt offen, wieviel Überlast im Schwellenintervall der Breite `sq` liegt. [Fables Scheibenüberlagerung Z2](LEMMA_Z_ZWEIG_B_FABLE.md) · [Umbuchungsfrage in der Fremdgegenlese, Punkt 3](GEGENLESE_G1_G3_HELIUM.md)

## 4. Grenze eines geometrischen Arguments (S4)

Die Aussage „bei `Σδ ≤ Q` und `δ ≤ 1` liegt nur ein Anteil `o(1)` der alten Wörter in einer schweren Fläche“ ist falsch. Die Grenze gilt selbst, wenn die bezeugenden Viererschnitte echte Stärke-2-Arrays sind und das gemeinsame Zeilenmodell nur in einer Stärke-`q`-Projektion Deckungslücken hat.

**Konstruktion der Überschussmasse.** Sei `q ≥ 7` prim, `m=(q−1)/2`, `p=(m/q)^q`, `T=⌊1/(p q²)⌋`. Erzeuge `T` Quader `A_1 × ⋯ × A_q`, indem in jedem Quader die `A_i` unabhängig und gleichverteilt unter den `m`-Teilmengen gewählt werden. `W` sei die Vereinigung der Quader. Setze `δ=1_W`. Wegen `T m^q ≤ Q` passt die Masse ins Fenster. Betrachte ein Wort `x` mit genau zwei Indizes `i,j`, für die `x_i∉A_i` beziehungsweise `x_j∉A_j` gilt. Falls `{i,j} ≠ {1,2}`, bezeugt der Quader für `x` einen schweren Schnitt. Die Fläche `F` durch `x` mit diesen freien Richtungen enthält mindestens `m²` Quaderwörter, also `k_F ≥ m² > q²/8`.

Für jedes feste `x` hat dieses Ereignis pro Quader Wahrscheinlichkeit `u=(J−1)p((q−m)/m)^2`. Es gilt `T≥1/(2pq²)`, da `1/(pq²)≥2^q/q²≥2`. Damit `Tu≥(J−1)/(2q²)≥10/49`. Die Wahrscheinlichkeit, von mindestens einem Quader bezeugt zu sein, beträgt `1−(1−u)^T ≥ Tu/(1+Tu) ≥ 10/59 > 1/6`. Durch Mittelung existiert eine Wahl, bei der mindestens `B/6` alte Wörter so bezeugt sind. Eine deterministische Auswahlregel nimmt in jedem der `T` Schritte einen Quader, der möglichst viele bisher unbezeugte Wörter bezeugt, und bricht Gleichstände lexikographisch. Die erwartete Zahl der neu bezeugten Wörter eines einzelnen zufälligen Quaders ist `u` mal der noch unbezeugten Zahl, also garantiert dieselbe Rekursion die Schranke.

**Realisierung mit Zeilen.** Über jedem `x` liege die Grundzeile `(x,A(x),L(x))` mit `A(x)=Σ_i x_i`, `L(x)=Σ_i λ_i x_i` in `F_q`. Wähle die `q` Koeffizienten aus `F_q^×` mit genau einer Wiederholung `λ_1=λ_2`. Über `x∈W` füge `(x,A(x),L(x)+1)` hinzu. Damit gelten (L) wegen der Variation von `A` entlang jeder alten Geraden und `d=|W|≤Q`. Bei Löschung beider Anker ist die Projektion voll. Bei Löschung einer alten Spalte und eines Ankers ist sie voll, weil `1` und `λ_i` jeweils invertierbare Koeffizienten sind. Bei Löschung zweier alter Spalten `i,j` mit `λ_i≠λ_j` ist die Abbildung der freien Symbole auf die Ankerfarben bijektiv. Damit blockiert jeder Viererschnitt in den bezeugenden Richtungen. In der ausgelassenen Projektion mit freiem Paar `{1,2}` sehen die Anker bei festem Rest höchstens zwei parallele affine Geraden, also höchstens `2q < q²` Paare.

S4 widerlegt daher die Fußabdruckschranke in einem Relaxationsmodell im Größenfenster. Es belegt keine untere Schranke für `Ξ` und liefert kein blockierendes Fensterarray. Insbesondere können an einem Wort mit genau zwei Abweichungen von einem einzelnen Quader keine Zeilen aus dessen Zusatz neue Nachbarinzidenzen erzeugen. Die Fläche kann dort trotzdem schwer werden. Ein Argument, das nur die Reichweite der Zusatzmasse in den Viererschnitten betrachtet, kann diesen Unterschied nicht erfassen.

## 5. Reproduktion und Verhältnis zu den offenen Wegen

Die Kontrollrechnung benutzt `CA(33;3,5,3)` und `CA(4250;5,7,5)`. Vier Zusätze erhalten (L) an einem ausgewählten Ankerpaar. Die Rechnung zählt Richtungsnachbarschaften, Ecken, gemeinsame Überschüsse und die gekappten Beiträge direkt. Ein Quaderzeuge mit festem Seed bei `q=7` erreicht `422271` von `823543` alten Wörtern bei Überschuss `15271 ≤ Q=16807`. Diese Prüfungen testen einzelne Instanzen der bewiesenen Aussagen. [Prüfer und Ausgabe](../../scripts/fernziel/lemma_z_kopplung/sol/)

```bash
scripts/fernziel/lemma_z_kopplung/sol/run_all.sh
```

S1–S3 setzen zwei global zusammenhängende Zeilenmengen voraus und identifizieren dieselbe Nachbarinzidenz in mehreren Schnitten. Die Einzelschnittkonten Kq oder `L_4` führen diese Zuordnung bei einem Zeilenzusatz nicht. Die Kopplung betrifft den Unterschied zweier Zustände. Für ein einzelnes beliebiges Fensterelement bleibt die gleichzeitige Füllung der losen Pools und damit der allgemeine Ausschluss von Zweig (b′) offen. Z2 ist mit dem Ergebnis verträglich, da der Satz das ungekappte Eckenkonto anhebt. Der Berührungspunkt zu Nr. 302–307 ist die Häufung vieler Richtungen an einem Wort. Hier wird sie über `(3)` bei einem Zusatz bezahlt. Aussagen über Nabenarmut, Konfliktmatchings oder den nabenreichen Fall sind dafür nicht erforderlich. [Methodengrenze L₄](R3_TQ_METHODENGRENZE_ASTRA.md) · [Theoremregister, Nr. 302–307](../THEOREMS.md)
