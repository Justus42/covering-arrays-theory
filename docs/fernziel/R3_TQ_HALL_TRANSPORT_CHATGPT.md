# R3/R4 – Angriff auf den globalen Realisierbarkeitssatz: Hall-Transport

**Stand:** 10.12.2026. Ausgangsbasis: Bestandsaufnahme und Repo `Justus42/covering-arrays-theory`, Branch `claude/fable-teilperm-global`, Commit `3ee3fc22c649fe35d2c11772904f723d19276429`. Gezielt nachgelesen: `R3_TQ_N0_MECHANISMUS_FABLE.md`, `R3_TQ_TEILPERM_ROBUST_FABLE.md`, `R3_TQ_LEMMA_Z_FABLE.md` (Dreibein). K3′ und Lemma R aus `R3_TQ_SATZ_E_FABLE.md`.

**Urteil:** Lemma Z nicht geschlossen. Neuer Beweisvorschlag (eigene Handherleitung, nicht unabhängig gegengelesen): eine universelle globale Hall-Transportungleichung, ohne Geradeneinfachheit oder Mindestgröße der Flächen. Zudem eine explizite Gegenkonstruktion gegen den naheliegenden isolierten Projektionsansatz. Keine Repo-Änderung. Neuheit gegenüber dem gesamten Repo oder der Literatur nicht geprüft.

## 1. Rahmen

Sei `S ⊆ [q]^n` lochfrei bezüglich aller 2-Flächen, `n=q+2`, `B=q^q`, `d=|S|−B`, `J=binom(n,2)`. Wir schreiben

- `m_F=|S∩F|`, `e_F=m_F−1`, `E=Σ_F e_F=Jd`;
- für einen 3-Würfel Q: `e_Q=|S∩Q|−q`;
- für x außerhalb S: `t(x)` = Zahl belegter Achsengeraden durch x;
- `G_F` = Produkt der beiden tatsächlichen Koordinatenprojektionen von `S∩F`;
- `v(F)=Σ_{x∈G_F∖S} 2/t(x)`, `V=Σ_F v(F)`.

K3′ (bereits B) liefert `V=(q−1)B−(q+1)d+n₀+qP₁`. Insbesondere muss bei `d≤CB/q²` gelten `V≥(1−o(1))qB`, während `E=O(B)`.

## 2. Lokales Transportlemma H0 (hergeleitet)

Wähle in einem 3-Würfel Q zwei verschiedene 2-Flächenorientierungen I,K; ihre gemeinsame freie Achse sei i. Die q Schichten jeder Orientierung sind die beiden Vertexklassen eines bipartiten Multigraphen. Jede Zeile p aus `S∩Q` liefert eine Kante zwischen den zwei Schichten, in denen p liegt. Parallelkanten sind zugelassen (mehrfach belegte Schnittgeraden). Kein Vertex ist isoliert.

Sei `ν(Q;I,K)` die maximale Matchinggröße und `h(Q;I,K)=q−ν(Q;I,K)`.

**H0.** Maximal `e_Q−h(Q;I,K)` Zeilen lassen sich gleichzeitig entfernen, ohne irgendeine Schicht von I oder K zu leeren. Insbesondere `0≤h≤e_Q`.

**Beweis.** Der verbleibende Kantensatz muss eine Kantenüberdeckung aller 2q Vertices sein. Deren Minimum ist `2q−ν=q+h` (Standardidentität für Graphen ohne isolierte Vertices; Parallelkanten ändern sie nicht). Subtraktion von `|S∩Q|=q+e_Q` ergibt die Behauptung. ∎

Dies ist eine exakte, zeilengetragene Kopplung der beiden Überschusskonten. Wenn h>0, kann man nicht den gesamten Überschuss mit denselben Zeilen in beiden Orientierungen realisieren. Man darf h nicht mit den bisherigen Typ-0-Punkten verwechseln.

## 3. Globaler Hall-Transport H1 (hergeleitet)

Definiere

`H=Σ_Q Σ_{ {I,K} } h(Q;I,K)`,

wobei die innere Summe die drei ungeordneten Paare der drei Orientierungen von Q umfasst. Aus H0 folgt `H≤3Σ_Q e_Q=qE`.

**Satz H1.** Für jede echte Menge S gilt

**`V ≤ H + 5E`.**

### Beweis

**1. Wertmarken auf belegten Geraden.** Für eine Fläche F, eine freie Achse i von F und eine belegte i-Gerade ℓ in F setze

`w(F,ℓ)=(1/q) Σ_{x∈(G_F∖S)∩ℓ} 2/t(x)`.

Für jede belegte Gerade wähle einmal global einen Repräsentanten `p_ℓ∈S∩ℓ` und platziere die Marke dort. Für festes F und i sind die Marken auf verschiedenen Zeilen platziert. Es gilt:

(a) `Σ_{ℓ⊂F, ℓ∥i} w(F,ℓ)=v(F)/q` (nur belegte Geraden beitragen);

(b) `0≤w(F,ℓ)≤min(1,e_F/q)`: Jeder Gitterpunkt auf ℓ entspricht einem belegten Querstrang; von höchstens m_F solchen Strängen führt mindestens einer zu einem Punkt aus S auf ℓ. Zudem ist `2/t≤1`;

(c) `Σ_{F⊃ℓ} w(F,ℓ)≤2`. Denn für jedes `x∈ℓ∖S` gibt es genau `t(x)−1` andere belegte Richtungen, somit genau so viele Gitter in Flächen durch ℓ. Ihr gemeinsamer Wertbeitrag ist `2(t−1)/t≤2`. Summation über höchstens q Punkte und Division durch q ergibt (c).

**2. Globaler Transportversuch.** Für jeden Q und jedes *geordnete* Orientierungspaar (I,K) wähle eine minimale Kantenüberdeckung aus H0. Nenne ihre Zeilen behalten, die übrigen gelöscht. Betrachte die Marken auf allen I-Schichten, jeweils für die gemeinsame Richtung i von I und K. Jede Marke ist entweder behalten oder gelöscht. Jede Fläche F erscheint mit jeder ihrer beiden Richtungen i in q solchen Transportversuchen (eine dritte Achse). Nach (a) ist die gesamte Markenmasse genau `2V`.

**3. Behaltene Marken.** Pro I-Schicht wähle eine behaltene Zeile als Grundbelegung. Ihre Marke ist nach (b) höchstens `e_F/q`. Die übrigen behaltenen Zeilen sind genau h Stück pro Versuch; jede trägt höchstens eine Marke der betrachteten Richtung mit Gewicht ≤1. Global zählt jede Fläche 2q-mal als Quelle. Daher beträgt die Masse aller behaltenen Marken höchstens `2E+2H`.

**4. Gelöschte Marken.** Eine gelöschte Zeile p liegt in einer Nichtsingleton-Zielschicht G, da mindestens eine Zeile von G behalten wird. Gruppiere die Marken nach `(G,p,i)`, wobei i eine freie Achse von G und p ein Punkt aus `S∩G` ist. Alle in dieser Gruppe auftretenden Quellen F enthalten dieselbe i-Gerade durch p. Jedes F kommt in dieser Gruppe höchstens einmal vor: F und G bestimmen den 3-Würfel und das geordnete Orientierungspaar eindeutig. Eine Marke kommt nur vor, wenn p der global gewählte Repräsentant der Geraden ist. Nach (c) ist die gesamte Gruppenmasse ≤2. Folglich ist die gelöschte Markenmasse höchstens `4 Σ_{G:m_G≥2}m_G ≤ 8E`, da `m_G≤2e_G` für Nichtsingletons.

**5. Zusammenführung.** `2V≤2E+2H+8E`. Division durch 2 liefert H1. ∎

### Konsequenz für das billige Fenster (hergeleitet)

Bei `d≤CB/q²`:

`H≥V−5E≥(q−1)B−(q+1)d−5Jd=(1−o(1))qB`.

Insbesondere `H/(qE)≥2/C−o(1)`. Zusammen mit `H≤qE` ist dies noch kein Ordnungswiderspruch. Es erzwingt aber einen globalen Hall-Defekt auf der führenden Skala: Eine positive Fraktion der gesamten 3-Würfel-Überschussmasse lässt sich nicht durch gemeinsame Zeilen in je zwei Orientierungen transportieren. Die Aussage gilt für alle Arrays einschließlich Doppelgeraden und Nicht-Teilpermutationen.

Ein hinreichender neuer Hebel für Z wäre eine globale Schranke `H=o(qE)` im billigen Fenster (oder direkt `H=o(qB)`). H1 selbst ist nur eine einseitige notwendige Bedingung; keine Äquivalenz behauptet.

## 4. Die präzise Grenze: lokale und isolierte projektive Hall-Sätze reichen nicht

### 4.1 Dreibein (hergeleitete Kontrolle des bekannten Zeugen)

Im Dreibein aus `R3_TQ_LEMMA_Z_FABLE.md` §2.2 gibt es pro Orientierung genau eine schwere Schicht mit `m` Punkten, also `e_Q=m−1`. Zwei der drei Paare schwerer Schichten haben keine gemeinsame Zeile; beim dritten Paar gibt es genau eine. Entfernbare Zeilen müssen in beiden Orientierungen aus einer schweren Schicht stammen. Daher sind die drei h-Werte `m−1,m−1,m−2`, also `Σ h=3e_Q−1`.

Der Dreibein-Würfel sättigt damit die triviale Hall-Obergrenze asymptotisch. Eine rein würfellokale Verbesserung des Faktors auf o(1) ist ausgeschlossen.

### 4.2 Projektion auf alle Achsen außer i

Sei `A_i=π_{−i}(S)⊆[q]^{q+1}` die Menge der belegten i-Geraden. Sie trifft jede Koordinatengerade (jede entspricht einer 2-Fläche von S). Ihre Größe ist `B+δ_i`, `0≤δ_i≤d`. Ein Orientierungspaar mit gemeinsamer Richtung i in Q entspricht genau einem bipartiten Zeilen-/Spalten-Matching einer Koordinaten-2-Fläche von A_i. Mehrfachkanten aus S ändern das Matching nicht.

Somit ist H exakt die Summe der lokalen Hall-Defekte aller 2-Flächen in allen n Projektionen A_i. Der triviale Deckel in einer einzelnen Projektion ist `binom(q+1,2)δ_i`. H1 verlangt, dass diese Defekte über alle Projektionen hinweg groß bleiben.

### 4.3 Gegenkonstruktion zur isolierten Projektionshoffnung (hergeleitet)

Die Hoffnung, jede linienüberdeckende Menge `A⊆[q]^{q+1}` mit `|A|=B+O(B/q²)` hätte nur `o(q²(|A|−B))` Hall-Defekte, ist **falsch**.

**Basismenge.** Arbeite in `Z/qZ`, `q≥3`. Beginne mit `L={(a,b,c):a+b+c=0}`. Entferne `(0,0,0)` und füge `(1,0,0),(0,1,0),(0,0,1)` hinzu. Die resultierende Menge T hat `q²+2` Punkte und trifft jede Achsengerade: Nur drei Geraden verlieren einen Punkt, jede erhält einen Ersatz.

In der Schicht `c=0` liegt kein perfektes Matching zwischen a- und b-Werten vor: Die Zeilen `a=0` und `a=−1` haben beide ausschließlich den Nachbarn `b=1`. Der Hall-Defekt ist genau 1 (Schichtüberschuss 1, H0). Symmetrisch gilt dies für die Nullschichten der beiden anderen Orientierungen. In der Schicht mit festem Wert 1 ist das ursprüngliche perfekte Matching erhalten, ebenso in allen anderen Nichtnullschichten. Damit hat jede Orientierung der Basismenge genau eine Hall-defekte Schicht.

**Lift.** Zerlege `k=q+1` Koordinaten in drei nichtleere, möglichst gleich große Gruppen der Größen `s₁,s₂,s₃`. Sei `σ_r(x)` die Summe der Koordinaten der r-ten Gruppe modulo q. Setze

`A={x∈(Z/qZ)^k : (σ₁(x),σ₂(x),σ₃(x))∈T}`.

Jede Koordinatengerade von A ist getroffen (ein Gruppensummenwert variiert frei). Es gilt

`|A|=(q²+2)q^(k−3)=B+2B/q²`, also `δ=2q^(k−3)`.

Für jedes freie Achsenpaar aus zwei verschiedenen Gruppen sind die 2-Flächen mit dritter Gruppensumme 0 verschobene Kopien der Hall-defekten Basisschicht. Genau `q^(k−3)` solche Flächen existieren pro Achsenpaar; die übrigen haben perfektes Matching. Bei zwei freien Achsen derselben Gruppe besteht jede 2-Fläche aus einer nichtleeren Vereinigung von Summendiagonalen und enthält deshalb ein perfektes Matching.

Die gesamte Hall-Defektsumme ist exakt

`H(A)=(s₁s₂+s₁s₃+s₂s₃)q^(k−3)`.

Somit `H(A)/(binom(k,2)δ)→1/3`. ∎

**Reichweite.** Das ist kein Gegenbeispiel zu Z und kein echtes CA mit n=q+2 Spalten. Es widerlegt nur den isolierten Projektionssatz für allgemeine linienüberdeckende Mengen; nicht gezeigt ist, dass diese Menge als eine der Projektionen eines billigen echten Arrays realisierbar ist. Gerade die simultane Realisierbarkeit ist der neue Engpass.

## 5. Der verbleibende globale Satz (offen)

Die Hall-Transportungleichung verschiebt den Kern zu einer überprüfbaren Frage: Können die n Projektionen eines gemeinsamen billigen S gleichzeitig Hall-Defekte auf der Skala `qB` tragen, obwohl ihre Überschussbudgets `δ_i≤CB/q²` sind?

Eine alternative Formulierung benutzt nur eine Projektion A_i, aber ihre vollständige Faserinformation. Jedem `a∈A_i` ordne die nichtleere Farbmenge `C(a)={x_i:(a,x_i)∈S}` zu. Dann müssen

1. alle Achsengeraden von A_i getroffen werden;
2. in jeder Koordinaten-2-Fläche des projizierten Raumes alle q Farben vorkommen;
3. `Σ_a |C(a)|=B+d` gelten.

Dies ist exakt äquivalent zur ursprünglichen Lochfreiheit (Flächen mit bzw. ohne freie Achse i). Bei Geradeneinfachheit ist C(a) eine einzelne Farbe. Für die Lift-Gegenkonstruktion ist nicht gezeigt, ob eine solche Farbzuweisung mit billigem Gesamtbudget möglich ist.

**Empfohlener nächster Test:** die gruppensummenbasierte Gegenkonstruktion aus §4.3 zuerst gegen die Farbbedingung prüfen. Falls sie sich billig färben lässt, entsteht tatsächlich eine Bauidee gegen Z. Falls nicht, die genaue globale Farb-/Matching-Obstruktion isolieren und erst dann verallgemeinern. Parallel kann man H an vorhandenen echten Arrays und am Dreibein messen; dabei `H/(qE)` und `V/(qE)` getrennt ausgeben. Nicht erneut nur die lokale Hall-Ungleichung optimieren.

**Abschluss:** H0/H1 und die Lift-Gegenkonstruktion sind neue hier hergeleitete Aussagen, vorbehaltlich unabhängiger Gegenlese und Prioritätsprüfung. Die nötige simultane Projektionsschranke habe ich nicht bewiesen. Es wurde kein numerischer Befund als Beweis ausgegeben; keine Behauptung einer Lösung von Lemma Z.
