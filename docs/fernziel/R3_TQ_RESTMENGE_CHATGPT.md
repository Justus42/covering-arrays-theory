# RESTMENGE — Packungen außerhalb der Sekantenebenen

**Ergebnis:** Drei exakte Optima bei q=5 (je 9), ein zusätzliches exaktes Optimum bei q=9 für FC (27). Für q=7,8,9 (Zufall) und q=11 sind die besten gefundenen Restmengen und zertifizierte obere Schranken angegeben. Eine allgemeine, diagonalpunktkorrekte gewichtete Fourier-Schranke ist bewiesen; die projektive Delsarte-LP liefert wesentlich stärkere endliche Schranken für alle untersuchten Lagen. Der Stern-Test für q=11 ist negativ, sogar nach allen Translationen der gefundenen Zeugen. Die asymptotische Lücke B bleibt offen.

## 0. Lesestand, Rahmen und Abbruchregel

Repo `Justus42/covering-arrays-theory`, Zweig `main`, fester Commit [`909cc4c3fc4b39f351372952ea44c28f064c7803`](https://github.com/Justus42/covering-arrays-theory/commit/909cc4c3fc4b39f351372952ea44c28f064c7803). Keine Änderung am Repo. Gelesen: [`AUFTRAG_CHATGPT_RESTMENGE.md`](https://github.com/Justus42/covering-arrays-theory/blob/909cc4c3fc4b39f351372952ea44c28f064c7803/docs/fernziel/AUFTRAG_CHATGPT_RESTMENGE.md); `claude/R3_TQ_MU_OQ_FABLE.md` §§2.3–2.5; `R3_TQ_GEGENLESE_MU_OQ_CHATGPT.md` §§2.3–2.4; `R3_TQ_MU_OQ_ABNAHME_CLAUDE.md`; `R3_TQ_STERN_BAU_CHATGPT.md` §§1,3; als ausdrücklich erlaubte Datenquelle `scripts/fernziel/messung/out/korang4/korang4_kandidaten.json`. Die Referenzabschnitte wurden am selben Commit abgerufen. Keine zusätzliche Literaturrecherche.

Notation: `n=q+2`, `J=binom(n,2)`, `V=F_q^4`, `L_i=<λ_i>`, `U_ij=<λ_i,λ_j>`, `K=∪U_ij`. Die Spalten haben Rang 4 und `L=J` (paarweise verschiedene Sekantenebenen, also keine drei kollinear). `M(Λ)` bezeichnet das Maximum von `|R|` mit `(R−R)∩K⊆{0}`. Dies ist nur R1, nicht die zusätzliche Sternbedingung R2. Wie in der MU-OQ-Abnahme repariert, benötigt der reine Stern für beide Zentrumsvarianten genau `|R|=q²−1−qt`, und für `λ_k−ρλ_l∈U_ij` gilt die Bedingung `A_l∩ρA_k=∅`. Die Sätze A und Q schließen nahezu vollständige additive Flächen bzw. punktierte Quadratgraphen als sublineare Stern-Restbauweise aus; hier werden beliebige Restmengen zugelassen.

Ein Durchgang in der verlangten Reihenfolge. q=5 und q=7: Packungs-ILP und zusätzliche erschöpfende bzw. zeitbegrenzte Cliquensuche. q=8,9,11: heuristische Packungen und zertifizierte LP-Schranken. Wegen der nicht abgeschlossenen q=7-Suche gemäß Abbruchregel zu Teilfrage 2 und dem kurzen Stern-Test übergegangen. Die LP-Zertifikate wurden bereits in der numerischen Phase zur unabhängigen Begrenzung erzeugt; ihre mathematische Begründung folgt in Teilfrage 2. Die Suchlimits wurden bewusst deutlich unter dem maximal erlaubten Rahmen gewählt; die Intervalle sind entsprechend keine Behauptung, dass weitere Rechenzeit nichts verbessern würde.

## 1. Teilfrage 1 — Packungsproblem

### 1.1 Modell und exakte Suchmethode — Status: Beweis

Für jede Nebenklasse F einer Sekantenebene lautet die Packungsbedingung `Σ_{v∈F} x_v≤1`, mit binären `x_v`. Maximiere `Σ_v x_v`. Durch Translation kann jede nichtleere optimale Packung so gewählt werden, dass `0∈R`. Daher fixieren wir `x_0=1`, entfernen alle anderen Punkte in K, und verwenden nur noch die Variablen in V\K. Jede nichtzentrale Nebenklasse behält Kapazität 1. Das Modell hat `J q²` Zeilen, inklusive leerer zentraler Zeilen; der Maximierungswert für die reduzierten Variablen ist `|R|−1`.

Äquivalent bildet man auf V\K den Graphen, in dem v,w genau dann benachbart sind, wenn `v−w∉K`. Ein Clique-Optimum plus 0 ist ein Packungsoptimum. Weil K unter Multiplikation mit Nichtnullskalaren invariant ist, kann bei jeder Clique mit mindestens einem Punkt ein gewählter Punkt auf den Repräsentanten seiner projektiven Richtung normiert werden. Es genügt deshalb, für jeden erlaubten projektiven Repräsentanten v einmal alle Cliquen zu untersuchen, die v enthalten; alle weiteren Punkte liegen in dessen Nachbarschaft. Diese Wurzeln werden **nicht** als Äquivalenzklassen ganzer Cliquen missverstanden; Überschneidungen sind harmlos.

Die C++-Suche färbt in jedem Knoten den induzierten Kandidatengraphen gierig mit unabhängigen Farbklassen. Eine Clique enthält höchstens einen Punkt jeder Klasse. In umgekehrter Färbereihenfolge wird über die verbleibenden Knoten verzweigt; nach einem Zweig wird dessen Knoten entfernt. Die Farbe des nächsten Knotens begrenzt die Cliquengröße in den verbleibenden Farbklassen. Abschneiden bei `|aktuell|+Farbzahl≤|bester Zeuge|` ist daher korrekt. Vollständige Abarbeitung aller Wurzeln beweist Optimalität; Zeitlimit nicht. Der Code kann außerdem abbrechen, wenn eine unabhängige obere Schranke erreicht ist. Bei q=5 wurden tatsächlich alle Wurzeln abgearbeitet, nicht nur die heuristischen Lösungen gefunden.

### 1.2 Lagen, Arithmetik und Bestwerte — Status: Beweis für Zeugen und Schranken; offene Optima ausdrücklich markiert

- **FC:** die q Punkte `(1,t,t²,t³)` sowie `(0,0,0,1)` und `(0,1,0,0)`. Für q≤9 stimmt die Körperkodierung mit der Repo-Datenquelle überein; für q=11 wurde die Formel neu ausgewertet.
- **FD:** die Repo-Lagen `q5_FD01` und `q7_FD02`, direkt übernommene Spaltenlisten.
- **random:** unabhängig erzeugte Kappe je q mit deterministischem Python-Seed `93200+q`, gieriger Auswahl aus allen noch erlaubten projektiven Punkten; keine Gleichverteilung über Kappen behauptet. Zwei bis drei Lagen je q; keine Behauptung, dass alle Lagen projektiv inequivalent sind.

Alle Lagen werden auf Rang 4 und genau J verschiedene Sekantenebenen von Größe q² geprüft. Die eigene Körperarithmetik benutzt Primkörper bzw. `F8=F2[X]/(X³+X+1)` und `F9=F3[X]/(X²+1)`, Ziffern in aufsteigender Potenzreihenfolge (z.B. 3 in F9 ist X). Assoziativität, Distributivität und Existenz der Inversen werden vollständig geprüft. Der zweite Python-Code rekonstruiert K unabhängig von den generierten Sekantenlisten durch Annihilatoren und kontrolliert für jeden besten Zeugen jede Quotientenprojektion sowie alle paarweisen Differenzen. Die dualen LP-Zertifikate werden dort aus den tatsächlich gedruckten ganzzahligen Gewichten erneut berechnet.

| q | Lage | M(Λ): Bestwert bis obere Schranke | q²−M(Λ) | LP-Obergrenze | Löserstatus |
|---:|---|---:|---:|---:|---|
| 5 | FC | 9 | 16 | 15 | Clique vollständig; ILP Zeitlimit |
| 5 | FD | 9 | 16 | 15 | Clique vollständig; ILP Zeitlimit |
| 5 | random | 9 | 16 | 16 | Clique vollständig; ILP Zeitlimit |
| 7 | FC | [13, 34] | [15, 36] | 34 | Clique und ILP Zeitlimit; LP-Zertifikat |
| 7 | FD | [15, 32] | [17, 34] | 32 | Clique und ILP Zeitlimit; LP-Zertifikat |
| 7 | random | [15, 31] | [18, 34] | 31 | Clique und ILP Zeitlimit; LP-Zertifikat |
| 8 | FC | [16, 48] | [16, 48] | 48 | Heuristik + LP-Zertifikat |
| 8 | random | [16, 43] | [21, 48] | 43 | Heuristik + LP-Zertifikat |
| 9 | FC | 27 | 54 | 27 | LP-Zertifikat trifft Zeugen |
| 9 | random | [16, 55] | [26, 65] | 55 | Heuristik + LP-Zertifikat |
| 11 | FC | [16, 94] | [27, 105] | 94 | Heuristik + LP-Zertifikat |
| 11 | random | [18, 85] | [36, 103] | 85 | Heuristik + LP-Zertifikat |

Die ILP-Werte im Rohprotokoll sind für die reduzierten Variablen (ohne den fest gewählten Nullpunkt) und mit negativem Zielfunktionsvorzeichen. Die Zeitlimit-Dualwerte werden nicht als Optima verwendet. Bei q=7 wurden 7/190 FC-Wurzeln, 1/215 FD-Wurzeln und 1/213 random-Wurzeln vollständig abgearbeitet; die gemeldeten Cliquengrößen 13, 15, 15 sind nur Untergrenzen. Bei q=5 waren es 71/71, 77/77, 77/77. Das zusätzliche Optimum bei q=9/FC kommt aus dem LP-Zertifikat, nicht aus einem ILP-Lauf. Der q=9-FC-Zeuge ist additiv von Ordnung 27, wie der abgeschlossene Additionstest zeigt. Das widerspricht Satz A nicht: Dieser betrifft eine additive Fläche der Ordnung q² und deren punktierte Teilmengen.

### 1.3 Vollständige Koordinaten der verwendeten Lagen und besten Zeugen

Je Lage ein vollständig ausgegebener bester gefundener Zeuge (keine Enumeration aller gleich großen Packungen und ihrer Translationen). Die Reihenfolge der Spalten stimmt mit dem Rohprotokoll überein. Alle Einträge sind Körperlabels in der oben beschriebenen Kodierung.

**q=5, FC, |R|=9.**

`Λ`: (1,0,0,0) (1,1,1,1) (1,2,4,3) (1,3,4,2) (1,4,1,4) (0,0,0,1) (0,1,0,0)

`R`: (0,0,0,0) (1,4,3,4) (4,4,2,3) (4,4,1,0) (4,1,3,3) (2,3,0,3) (0,4,4,3) (4,2,4,0) (0,3,1,3)

**q=5, FD, |R|=9.**

`Λ`: (1,2,1,3) (1,0,1,3) (1,0,0,4) (1,3,2,1) (1,1,2,1) (1,0,3,2) (1,4,1,2)

`R`: (0,0,0,0) (0,0,2,0) (0,3,0,2) (3,1,4,3) (3,1,2,3) (0,0,2,1) (3,3,4,1) (3,1,2,2) (4,3,2,4)

**q=5, random, |R|=9.**

`Λ`: (1,2,3,1) (0,1,2,2) (1,3,2,0) (1,3,4,2) (1,3,3,2) (1,4,2,1) (1,0,1,1)

`R`: (0,0,0,0) (0,2,1,4) (1,2,4,2) (1,4,3,0) (1,1,4,0) (0,4,2,3) (3,4,2,0) (2,4,1,3) (1,3,0,0)

**q=7, FC, |R|=13.**

`Λ`: (1,0,0,0) (1,1,1,1) (1,2,4,1) (1,3,2,6) (1,4,2,1) (1,5,4,6) (1,6,1,6) (0,0,0,1) (0,1,0,0)

`R`: (0,0,0,0) (3,6,0,3) (4,4,5,2) (0,6,1,1) (2,1,2,0) (6,2,5,5) (1,5,1,0) (3,0,2,6) (2,2,4,3) (3,6,3,0) (0,0,3,4) (1,4,6,4) (5,3,5,0)

**q=7, FD, |R|=15.**

`Λ`: (0,1,3,0) (1,1,1,5) (0,1,5,1) (1,5,1,0) (1,6,3,2) (1,5,2,4) (1,5,4,6) (1,5,3,0) (1,0,0,4)

`R`: (0,0,0,0) (0,0,0,1) (6,6,0,6) (6,1,0,5) (5,5,0,1) (5,0,0,4) (5,0,0,3) (6,0,0,2) (3,5,0,2) (3,3,0,6) (3,3,0,0) (2,4,0,5) (2,4,0,4) (2,2,0,2) (0,2,0,3)

**q=7, random, |R|=15.**

`Λ`: (1,1,5,0) (1,6,6,0) (1,3,1,1) (1,6,2,3) (1,5,1,3) (1,3,4,2) (1,3,2,3) (0,0,0,1) (1,0,6,0)

`R`: (0,0,0,0) (0,0,1,0) (6,3,4,2) (6,4,2,1) (6,0,3,5) (5,6,4,4) (5,0,6,3) (5,0,5,3) (4,2,1,6) (4,2,0,6) (3,6,2,0) (2,1,4,3) (1,5,6,4) (1,5,5,4) (0,1,2,6)

**q=8, FC, |R|=16.**

`Λ`: (1,0,0,0) (1,1,1,1) (1,2,4,3) (1,3,5,4) (1,4,6,5) (1,5,7,6) (1,6,2,7) (1,7,3,2) (0,0,0,1) (0,1,0,0)

`R`: (0,0,0,0) (6,3,2,4) (6,5,7,0) (6,6,3,3) (0,3,4,3) (0,5,1,7) (0,0,2,7) (0,5,3,0) (0,6,5,4) (6,5,5,7) (6,0,6,7) (6,0,4,0) (0,6,6,5) (6,6,0,2) (6,3,1,5) (0,3,7,2)

**q=8, random, |R|=16.**

`Λ`: (1,6,5,7) (1,2,4,6) (1,2,1,2) (1,0,2,1) (1,4,5,6) (1,5,2,4) (1,7,0,4) (1,6,6,5) (1,7,2,2) (1,6,1,1)

`R`: (0,0,0,0) (4,0,3,6) (6,3,7,0) (0,3,6,4) (6,0,1,4) (3,5,0,2) (7,5,0,0) (3,6,6,6) (1,5,2,0) (2,0,1,6) (5,6,7,2) (5,5,1,6) (4,0,0,2) (1,5,1,4) (7,5,3,4) (7,2,7,5)

**q=9, FC, |R|=27.**

`Λ`: (1,0,0,0) (1,1,1,1) (1,2,1,2) (1,3,2,6) (1,4,6,7) (1,5,3,8) (1,6,2,3) (1,7,3,4) (1,8,6,5) (0,0,0,1) (0,1,0,0)

`R`: (0,0,0,0) (1,6,0,7) (8,0,3,6) (4,0,6,3) (7,0,8,4) (3,6,4,3) (6,0,1,2) (7,6,1,6) (0,3,7,7) (0,6,5,5) (6,3,8,6) (5,3,2,3) (6,6,3,4) (4,6,2,8) (2,0,5,7) (2,3,0,5) (3,3,6,8) (8,6,8,2) (3,0,2,1) (8,3,1,4) (5,6,6,1) (2,6,7,0) (4,3,4,1) (1,0,7,5) (7,3,3,2) (5,0,4,8) (1,3,5,0)

**q=9, random, |R|=16.**

`Λ`: (1,7,7,7) (1,2,0,7) (1,0,7,1) (1,1,8,4) (1,6,7,2) (1,1,6,4) (0,1,0,4) (1,6,8,6) (1,4,0,4) (1,3,3,4) (1,6,4,0)

`R`: (0,0,0,0) (8,4,4,1) (7,5,5,2) (0,8,3,8) (1,7,0,2) (1,2,2,7) (2,5,0,1) (5,0,4,4) (6,2,7,4) (8,2,1,7) (6,3,2,3) (5,7,7,3) (0,2,8,2) (4,1,5,6) (4,5,6,8) (7,8,0,0)

**q=11, FC, |R|=16.**

`Λ`: (1,0,0,0) (1,1,1,1) (1,2,4,8) (1,3,9,5) (1,4,5,9) (1,5,3,4) (1,6,3,7) (1,7,5,2) (1,8,9,6) (1,9,4,3) (1,10,1,10) (0,0,0,1) (0,1,0,0)

`R`: (0,0,0,0) (5,0,7,0) (8,7,8,0) (8,7,4,10) (3,3,9,2) (6,1,5,1) (10,7,2,0) (10,4,4,0) (2,3,3,0) (2,6,1,0) (5,3,5,0) (6,9,9,0) (0,6,5,3) (2,6,8,4) (0,9,3,4) (4,6,6,0)

**q=11, random, |R|=18.**

`Λ`: (1,7,8,6) (1,8,0,2) (1,0,4,3) (1,3,9,10) (1,6,8,5) (1,4,9,7) (1,0,0,5) (0,1,3,0) (1,8,2,4) (1,8,2,9) (1,6,3,9) (0,1,6,0) (1,2,10,7)

`R`: (0,0,0,0) (5,5,1,1) (0,2,3,5) (2,0,9,10) (5,0,10,5) (0,6,9,4) (4,6,9,1) (7,5,5,3) (7,8,8,1) (9,8,9,3) (2,3,10,6) (6,0,9,7) (9,6,6,9) (5,2,9,8) (1,7,5,3) (5,4,3,3) (5,5,7,10) (10,2,0,1)

## 2. Teilfrage 2 — Obere Schranken, mit Diagonalpunkten

### 2.1 Gewichtete Fourier-Schranke für jede zulässige Lage — Status: Beweis

**Satz R-F.** Für jede Lage mit L=J und q≥4 gilt

`M(Λ) ≤ floor(q(q²−q+2)/(q+1)) = q²−2q+3`.

Der Gewinn ist eine diagonalpunktkorrekte, unbedingt gültige Version der Größenordnung `q²−2q+O(1)`. Die endliche Konstante ist nicht als Verbesserung der unbewiesenen numerischen Hoffman-Skizze zu verstehen. Eine Verbesserung über die Größenordnung O(q) wird damit nicht erreicht.

**Beweis.** Setze für v≠0 die nichtnegative Gewichtsfunktion

`w(v)=Σ_{i<j} 1_{U_ij}(v) − q Σ_i 1_{L_i}(v)`,  `w(0)=0`.

Auf einer Achse L_i\{0} ist die erste Summe genau q+1: Jede Sekante durch λ_i kommt einmal vor, und keine Sekante zweier anderer Spalten enthält λ_i (keine drei kollinear). Also ist dort w=1. Für einen achsenfremden Punkt in K ist w die Zahl der Sekantenebenen durch ihn, also mindestens 1. Insbesondere werden **Diagonalpunkte mit ihrer tatsächlichen Vielfachheit** gewichtet, nicht stillschweigend einfach gezählt. Außerhalb K ist w=0. Die gewichtete Cayley-Matrix A auf V mit `A_{xy}=w(x−y)` ist reell symmetrisch, regulär mit Zeilensumme

`d=J(q²−1)−qn(q−1)`.

Für einen nichttrivialen additiven Charakter `χ_u(x)=exp(2πi Tr(u·x)/p)` ist `H_u={v:u·v=0}` eine F_q-Hyperebene. Die Charakter-Summe auf einem F_q-linearen Unterraum ist dessen Größe genau dann, wenn er in H_u enthalten ist, sonst 0. Dies gilt auch über Erweiterungskörpern: Ist u·v≠0 für einen Unterraumpunkt, dann kann durch Skalierung jedes Element des Grundkörpers F_q als Skalarprodukt auftreten, und der Spur-Charakter ist nichttrivial. Sei `r=|Λ∩H_u|`. Damit ist der Eigenwert

`λ_u=q² binom(r,2)−J−q(qr−n) = q² (binom(r,2)−r)+qn−J`.

Für alle ganzzahligen r≥0 ist `binom(r,2)−r≥−1` (Gleichheit bei r=1,2), also `λ_u≥2q−J`. Schreibe `b=J−2q>0`. Für R mit m Punkten ist `1_R^T A 1_R=0`, denn alle verschiedenen Differenzen meiden K und w(0)=0. Zerlege `1_R=(m/q⁴)1+z` mit z orthogonal zu 1. Aus der Eigenwertuntergrenze folgt

`0≥d m²/q⁴ − b(m−m²/q⁴)`.

Für m>0 folgt `m≤q⁴b/(d+b)`; m=0 ist trivial. Einsetzen liefert `d+b=q²(J−n+1)=q³(q+1)/2` und `b=(q²−q+2)/2`. Damit

`m≤q(q²−q+2)/(q+1)=q²−2q+4−4/(q+1)`.

Abrunden beweist den Satz. ∎

Als Vergleich: Die direkte disjunkte Sternpackung `R+B`, `B=∪L_i`, liefert lediglich `|R|≤floor(q⁴/(q²+q−1))`, denn zwei verschiedene Translate `r+B`, `r′+B` schneiden sich nur, falls `r−r′∈B−B=K`. Die gewöhnliche ungewichtete Hoffman-Schranke für `K\{0}` hat die Eigenwerte `q·|P_K∩H_u|−|P_K|` für die Menge P_K **verschiedener** projektiver Punkte in K. Das ist die in der Rechnung tatsächlich verwendete, diagonalpunktbereinigte Version; sie kann deutlich schwächer sein (sogar über q²). R-F ist davon logisch unabhängig.

### 2.2 Projektive Delsarte-LP und ganzzahlige Zertifikate — Status: Beweis

Die numerisch stärkere Schranke benutzt die gesamte Lage, nicht bloß die Zahl der Spalten. Sei P die Menge der projektiven Richtungen **außerhalb** von K. Für m>0 definiere

`a_P = (1/m) · #{(x,y)∈R² : x≠y, x−y∈P\{0}}`.

Dann `a_P≥0` und `Σ_P a_P=m−1`. Es ist wesentlich, hier verschiedene projektive Richtungen statt einer Liste von Sekanten mit Wiederholungen zu benutzen. Für einen nichttrivialen additiven Charakter χ und jedes c∈F_q* gilt `Σ_{x,y∈R} χ(c(x−y))=|Σ_{x∈R}χ(cx)|²≥0`. Mittelt man über c und dividiert durch m, ist der Beitrag einer Nichtnulldifferenz 1, wenn ihre Richtung in H liegt, und `−1/(q−1)` sonst. Der Nullbeitrag ist 1. Daher

`1+Σ_{P⊂H} a_P−(1/(q−1))Σ_{P⊄H} a_P≥0`,

also für jede projektive Hyperebene H

`Σ_P (1−q·1_{P⊂H}) a_P ≤ q−1`.                         (LP)

Maximiert man `Σ a_P` über diese Ungleichungen und a≥0, ergibt 1 plus das LP-Optimum eine obere Schranke für M(Λ). Alle Normalen werden projektiv normiert und in lexikographischer Reihenfolge durchlaufen; die erlaubten Richtungen sind ebenfalls lexikographisch sortiert. Der Code berechnet die Matrix `B_{H,P}=1−q·1_{P⊂H}` unmittelbar aus der Körperinzidenz. Überschneidungen der U_ij sind bei der Konstruktion der erlaubten Richtungen als Mengenunion berücksichtigt. Eine Diagonalrichtung liegt also niemals fälschlich im LP-Variablenraum.

**Exaktes Zertifikat ohne Vertrauen in Fließkomma-Optima.** Wähle ganzzahlige Gewichte `w_H≥0` und setze `s=min_P Σ_H w_H B_{H,P}`. Falls s>0, ergibt die gewichtete Summe von (LP)

`s(m−1)≤(q−1)Σ_H w_H`,

also `m≤1+floor((q−1)Σ_H w_H/s)`. Die Gewichte wurden aus gerundeten Dualvariablen des LP-Lösers gewonnen; ihre Gültigkeit hängt **nicht** von der Rundungsgenauigkeit ab, weil s und die Summe anschließend exakt ganzzahlig nachgerechnet werden. Alle nichtverschwindenden Gewichte sind in den unveränderten `DUAL`-Zeilen enthalten. `verify.py` berechnet die erlaubten Richtungen noch einmal via Annihilatoren, liest diese Gewichte und prüft das Zertifikat. Dies beweist die angegebenen Schranken auch dann, wenn der LP-Löser selbst keine exakte rationale Lösung geliefert hat.

| q | Lage | R-F | direkte Hoffman-Schranke | projektive LP | exakte M-Werte, soweit bewiesen |
|---:|---|---:|---:|---:|---:|
| 5 | FC | 18 | 26 | 15 | 9 |
| 5 | FD | 18 | 26 | 15 | 9 |
| 5 | random | 18 | 35 | 16 | 9 |
| 7 | FC | 38 | 64 | 34 | – |
| 7 | FD | 38 | 93 | 32 | – |
| 7 | random | 38 | 96 | 31 | – |
| 8 | FC | 51 | 105 | 48 | – |
| 8 | random | 51 | 148 | 43 | – |
| 9 | FC | 66 | 141 | 27 | 27 |
| 9 | random | 66 | 155 | 55 | – |
| 11 | FC | 102 | 233 | 94 | – |
| 11 | random | 102 | 328 | 85 | – |

Die LP-Schranke liegt für jede untersuchte Lage strikt unter R-F und der direkten Hoffman-Schranke. Insbesondere gilt sie in allen vier Fällen mit exaktem Optimum. Bei q=5 ist sie allerdings noch deutlich zu groß; bei q=9/FC ist sie scharf. Bei q=11 reichen beide LP-Schranken (94 bzw. 85) nicht aus, um allein anhand der R1-Packungsgröße den Bedarf von 65 Punkten eines Sterns auszuschließen.

**Kleines explizites Zertifikat für q=9/FC.** In der Rohausgabe haben genau 13 Hyperebenen das gleiche Gewicht 2 500 000, alle anderen Gewicht 0. Nach Division durch diesen Faktor sind ihre lexikographischen Normalenindizes (0-basiert)

`0,100,101,102,109,112,115,118,122,126,145,150,152`.

Die entsprechende Normalenliste ist

`(0,0,0,1) (1,0,1,0) (1,0,1,1) (1,0,1,2) (1,0,2,0) (1,0,2,3) (1,0,2,6) (1,0,3,0) (1,0,3,4) (1,0,3,8) (1,0,6,0) (1,0,6,5) (1,0,6,7)`.

Der ganzzahlige Inzidenzcheck ergibt `s=4`: Jede erlaubte Richtung liegt in höchstens einer dieser 13 Hyperebenen, da `13−9h≥4`. Die Summe der Gewichte ist 13. Somit `M≤1+floor(8·13/4)=27`. Der in §1.3 vollständig angegebene Zeuge erreicht 27. Dies ist ein kurzes endliches Zertifikat zusätzlich zur allgemeinen LP-Herleitung.

### 2.3 Reichweite — Status: Beweis / offen

Bewiesen ist die lineare Fehlmenge `q²−M≥2q−3` allgemein. Für einzelne Lagen ist die LP erheblich stärker. Die Daten ergeben **keine** bewiesene Schranke `M≤q²−c q^(3/2+ε)` für eine positive Konstante c, ε>0; sie beweisen auch nicht `M=q²−O(q)` für eine unendliche Folge geeigneter Lagen. Die großen Lücken zwischen Bestwerten und Obergrenzen bei q≥7 verbieten eine zuverlässige Exponentenextrapolation. Die additive FC-Lösung bei q=9 ist ein isoliertes endliches Resultat. Kein Übergang zu beliebigen Arrays oder zu mehreren Haufen wird behauptet.

## 3. Teilfrage 3 — kurzer Stern-Test q=11

**Status: Beweis (negative Tests für die untersuchten Lagen bzw. Zeugen).** Die größte gefundene Restmenge in q=11 ist die 18-Punkte-Menge der random-Lage aus §1.3. Für einen reinen Achsenstern liefert die abgenommene Bilanz `Jt²≥q²(q−1)+(q²−2)t`, also t≥5. Bei vier komplanaren Spalten verlangt die Injektivität der nichtzentralen Achsenpunkte `(4−2)t≤q−1=10`, daher t=5 und `|R|=121−1−55=65`. Der Zeuge mit 18 Punkten erfüllt die Größenforderung nicht. Es handelt sich nicht um ein Optimum; die Packungs-LP-Obergrenze 85 lässt 65 zu.

Noch stärker scheitert in dieser Lage die Diagonal-/Achsenbedingung **unabhängig von R**. Die Normalenrichtung `(0,1,7,0)` enthält fünf Spalten, Indizes 3,6,7,8,9 (0-basiert, genau in der Reihenfolge von §1.3). Für jedes Paar davon projizieren die übrigen drei Achsen in dieselbe Quotientengerade, mit nur zehn nichtzentralen Klassen. Je fünf Punkte auf drei Achsen würden mindestens 15 solcher Klassen benötigen. Also `(5−2)t≤10`, mithin t≤3, im Widerspruch zu t≥5. Diese konkrete Lage trägt überhaupt keinen reinen Achsenstern. Dieser Schluss ist kein Ausschluss aller Lagen bei q=11.

**Unabhängiger Kegel-Test des gefundenen R.** Da die Packungen für Teilfrage 1 auf 0 normiert waren, muss man vor dem Stern-Test auch die relative Position zum Sternzentrum zulassen. Der Prüfer testet daher alle q⁴=14641 Translationen `R+z`, statt nur die normierte Menge. Für die größte random-Restmenge gibt es **keine** Translation, die vollständig V\K liegt. Somit kann sie nicht als Restmenge eines zentralen Sterns mit dieser Lage dienen, selbst ohne die verschobenen Kegel und unabhängig von der Größendifferenz. Für jede Translation außerhalb K würde der Code zusätzlich die zulässigen Koeffizienten a≠0 auf jeder Achse zählen (`(R+z−aλ_i)∩K=∅`). Diese Stufe hat hier keine Kandidaten; die Ausgabe `best minimum -1` ist ein Sentinel für die leere Menge, kein negativer Achsenbesatz. Ein separater CSP für die paarweisen Diagonalfaktoren ist damit unnötig: Eine frühere notwendige Bedingung scheitert bereits.

Zum Vergleich: In der FC-Lage (q=11) enthält die Hyperebene mit Normale `(1,0,1,2)` vier Spalten (Indizes 8,9,10,12), so dass t=5 möglich bleibt; der gefundene 16-Punkte-Zeuge scheitert ebenfalls an der Restgröße und an jeder Translation außerhalb K. Es wurde weder ein 65-Punkte-Zeuge noch der Ausschluss einer solchen Restmenge für FC bewiesen. Keine weitere Stern-Suche nach der vorgegebenen Abbruchregel.

## 4. Abschluss und Ergebnistabelle

| Teilfrage | Ergebnis | Status |
|---|---|---|
| 1 — q=5 | FC, FD01, random jeweils M=9 | Beweis (erschöpfende Clique und unabhängige Zeugenprüfung) |
| 1 — q=7 | FC [13,34], FD02 [15,32], random [15,31] | Beweis für Intervalle; Optima offen, Zeitlimit |
| 1 — q=8 | FC [16,48], random [16,43] | Beweis für Intervalle |
| 1 — q=9 | FC M=27, random [16,55] | Beweis (FC exaktes LP-Zertifikat) |
| 1 — q=11 | FC [16,94], random [18,85] | Beweis für Intervalle |
| 2 — allgemeine obere Schranke | M≤q²−2q+3, gewichtete Cayley-Matrix mit korrekter Achsen-/Diagonalvielfachheit | Beweis |
| 2 — lageabhängig | Projektive Delsarte-LP und ganzzahlige duale Zertifikate; besser als direkte Hoffman-Schranke in allen zwölf Lagen | Beweis |
| 3 — größtes q=11-R | 18 statt 65, keine zulässige Translation; fünf komplanare Spalten schließen die ganze random-Lage für reine Sterne aus | Beweis / Realisierbarkeit dieses Sterns widerlegt |
| Fernziel | Weder asymptotischer Ausschluss der Restmenge noch Bau einer ausreichend großen Restmenge | Offen; keine Exponentenvermutung aus den Daten |

**Für den Handover:** Die konkrete neue Methode für Lücke B ist das projektive LP mit exakt prüfbarem Zertifikat. Das q=9/FC-Optimum ist ein kleiner positiver Kontrollfall. Die wesentliche noch offene Frage bleibt, ob geeignete Lagen Restmengen der Größenordnung q²−O(q^(3/2)) besitzen, und erst danach, ob diese die zusätzlichen Kegelbedingungen erfüllen. Die random-Lage bei q=11 ist bereits durch ihre fünf komplanaren Spalten ungeeignet; sie ist deshalb kein aussagekräftiger Test für die allgemeine Sternexistenz. FC ist in dieser Hinsicht noch offen. Keine neue Suche nach anderen Lagen gemäß Abbruchregel.

## Anhänge — vollständiger Code und unveränderte Rohausgaben

Python 3, NumPy, SciPy (Versionen im Rohprotokoll); C++17, g++. Alle ausführbaren Quelltexte und alle tatsächlich aufgezeichneten Ausgaben folgen. Die Rohdateien werden bytegetreu in die Markdown-Codeblöcke übernommen; die beiliegende ZIP-Datei enthält zusätzlich die einzelnen Originaldateien und die Zwischenartefakte für eine bequeme Reproduktion. Die erste gemeinsame Ausführung von `run.py 5 7` und `run.py 8 9 11` wurde durch das äußere Zeitlimit beendet, nachdem der q=11-FC-Lauf den Greedy-Wert gedruckt hatte, aber vor seinem LP-Zertifikat. `large_raw.txt` ist deshalb bewusst nicht ergänzt. Die q=11-Fälle wurden danach mit `run11.py` (HiGHS-IPM statt Standardmethode, 150 Greedy-Iterationen) neu vollständig berechnet; deren Ausgabe ist `q11_raw.txt`. Das ist ein protokollierter technischer Neustart, keine nachträgliche Änderung der Rohausgabe. Die q=5/7-ILP-Zeitlimits und die q=7-Clique-Zeitlimits bleiben ebenfalls sichtbar. Alle numerischen Optima/Bestwerte stammen aus diesen Läufen; die anschließende Kontrolle liest die Dateien ein.

Reproduktionskommandos (im gemeinsamen Verzeichnis; für den ersten Lauf kann q=11 bewusst weggelassen werden, wenn nur die vollständigen Resultate reproduziert werden sollen):

```bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python -u run.py 5 7 > small_raw.txt 2>&1
python -u run.py 8 9 > large_raw.txt 2>&1
python -u run11.py 11 > q11_raw.txt 2>&1
g++ -O3 -std=c++17 clique.cpp -o clique
for f in 5_*.bin; do ./clique "$f" 3000; done > clique5_raw.txt
for f in 7_*.bin; do ./clique "$f" 3500; done > clique7_raw.txt
python -u verify.py > verify_raw.txt 2>&1
```

Das Originalkommando für `large_raw.txt` war `python -u run.py 8 9 11 > large_raw.txt 2>&1`, parallel zu `run.py 5 7` unter einem gemeinsamen äußeren Zeitlimit von 200 Sekunden. Die Reproduktion mit `8 9` erzeugt dieselben vollständigen Fälle ohne den abgebrochenen Präfix. Wegen der Zeitlimits können die Anzahl der Suchknoten, die q=7-Incumbents und ILP-Zwischenwerte zwischen Rechnern variieren. Die exakten ganzzahligen LP-Zertifikate und alle hier festgehaltenen Zeugen lassen sich anhand der beigefügten Originaldateien überprüfen.

### SHA-256 der Originaldateien

- `run.py`: `b2d715adf13a5ae27c2e7bc93a272f79d34549deff2876e0cbc073f279bc17e7`
- `run11.py`: `0805074cf1b05ea507fd2171e044276546f1413605909e0aead4497c6a538f2b`
- `clique.cpp`: `14f5de7b57acdd9f33f79793ff0b215dbd4e978e65ce7b6b2d6bd228f1f9a5fe`
- `verify.py`: `a6753c335cf9ca1d0057d66408c0055b6752b364f254f06b9afb9d348981b35a`
- `small_raw.txt`: `00ef0695bbfcd0d72c46a591355b846f28d7cc24616bc7d063969d08ba4e5f07`
- `large_raw.txt`: `07a1a0f06e6138a12f6e73354f1eb98b3b6b95c2ebe8393688a3cad12a4b0b60`
- `q11_raw.txt`: `61514749430d8875cfc48057589b129f4827d05267d1b061776ab32aa91f1403`
- `clique5_raw.txt`: `89552700d5cf4adc9db8f9da219eb6c87d2a061322a29a1b166e0352854313bb`
- `clique7_raw.txt`: `acbef5dc4a0662dffdc40c137e4e1a22bf9712cbb120ce85fd96c5c9c87f1eec`
- `verify_raw.txt`: `ae31b1855a52c4cb5459d2b24966bbed63c9c88a22534ae3ba97b22974005eda`

### `run.py`

```python
import numpy as np, scipy, random, json, sys
from scipy.optimize import linprog,milp,Bounds,LinearConstraint
from scipy.sparse import coo_matrix
from itertools import product,combinations
from math import comb
from pathlib import Path
D=Path(__file__).parent
FD={5:'1213 1013 1004 1321 1121 1032 1412',7:'0130 1115 0151 1510 1632 1524 1546 1530 1004'}
class F:
 def __init__(self,q):
  self.q=q;p,d,mod={8:(2,3,(1,1,0)),9:(3,2,(1,0))}.get(q,(q,1,()))
  def digs(a):return [(a//p**i)%p for i in range(d)]
  def pack(v):return sum(int(x%p)*p**i for i,x in enumerate(v))
  def mul(a,b):
   z=[0]*(2*d-1)
   for i,x in enumerate(digs(a)):
    for j,y in enumerate(digs(b)):z[i+j]+=x*y
   for i in range(2*d-2,d-1,-1):
    for j in range(d):z[i-d+j]-=z[i]*mod[j]
   return pack(z[:d])
  self.A=np.array([[pack([x+y for x,y in zip(digs(a),digs(b))]) for b in range(q)] for a in range(q)],dtype=np.int16)
  self.M=np.array([[mul(a,b) for b in range(q)] for a in range(q)],dtype=np.int16)
  self.neg=np.array([np.flatnonzero(self.A[a]==0)[0] for a in range(q)])
  for a in range(1,q):assert np.count_nonzero(self.M[a]==1)==1
  for a,b,c in product(range(q),repeat=3):assert self.M[self.M[a,b],c]==self.M[a,self.M[b,c]] and self.M[a,self.A[b,c]]==self.A[self.M[a,b],self.M[a,c]] and self.A[self.A[a,b],c]==self.A[a,self.A[b,c]]
  self.V=np.array(list(product(range(q),repeat=4)),dtype=np.int16);self.pow=np.array([q**3,q**2,q,1]);self.P=np.array([v for v in self.V[1:] if v[np.flatnonzero(v)[0]]==1]);self.Pid=self.P@self.pow
 def ids(self,v):return np.asarray(v)@self.pow
 def span(self,a,b):return self.A[self.M[np.arange(self.q)[:,None],a][:,None,:],self.M[np.arange(self.q)[:,None],b][None,:,:]].reshape(-1,4)
 def dots(self,a,b):
  out=np.zeros((len(a),len(b)),dtype=np.int16)
  for i in range(4):out=self.A[out,self.M[a[:,i,None],b[None,:,i]]]
  return out
 def sub(self,a,b):return self.ids(self.A[a,self.neg[b]])
 def randomcap(self,seed):
  rng=random.Random(seed)
  while True:
   cols=[];ban=set()
   for j in range(self.q+2):
    cand=[x for x in self.Pid if x not in ban]
    if not cand:break
    v=self.V[rng.choice(cand)];ban.add(int(self.ids(v)))
    for a in cols:ban.update(self.ids(self.span(a,v)).tolist())
    cols.append(v)
   if len(cols)==self.q+2 and not np.any(np.all(self.dots(self.P,np.array(cols))==0,axis=1)):return np.array(cols)
 def fc(self):return np.array([[1,t,self.M[t,t],self.M[t,self.M[t,t]]] for t in range(self.q)]+[[0,0,0,1],[0,1,0,0]])
def run(f,cols,name):
 q=f.q;V=f.V;N=len(V);J=comb(len(cols),2);pairs=list(combinations(cols,2));U=[frozenset(f.ids(f.span(a,b))) for a,b in pairs];assert len(set(U))==J and all(len(x)==q*q for x in U);assert not np.any(np.all(f.dots(f.P,cols)==0,axis=1))
 K=np.zeros(N,dtype=bool);K[list(set().union(*U))]=True;allowed=np.flatnonzero(~K);dirs=f.P[~K[f.Pid]];r=(f.dots(f.P,cols)==0).sum(axis=1)
 print('CASE',q,name,'Lambda',cols.tolist(),'L',J,'K',int(K.sum()),'H occupancy',np.bincount(r).tolist(),flush=True)
 n=len(allowed);adj=np.empty((n,n),dtype=bool)
 for lo in range(0,n,128):adj[lo:lo+128]=~K[f.sub(V[allowed[lo:lo+128],None,:],V[allowed][None,:,:])]
 assert np.array_equal(adj,adj.T) and not adj.diagonal().any()
 rng=np.random.default_rng(20261209+q+sum(map(ord,name)));best=[]
 for it in range(350 if q<8 else 80):
  if len(best)>2 and it%3:
   take=rng.choice(best,size=max(1,len(best)-int(rng.integers(2,min(len(best),9)+1))),replace=False).tolist();c=np.flatnonzero(adj[take].all(axis=0))
  else:take=[];c=np.arange(n)
  while len(c):
   sample=rng.choice(c,min(25,len(c)),replace=False);deg=adj[np.ix_(sample,c)].sum(axis=1);x=int(sample[rng.choice(np.flatnonzero(deg==deg.max()))]);take.append(x);c=c[adj[x,c]]
  if len(take)>len(best):best=take
 print('GREEDY',len(best)+1,flush=True)
 H=(f.dots(f.P,dirs)==0).astype(np.int32);A=1-q*H
 lp=linprog(-np.ones(len(dirs)),A_ub=A,b_ub=np.full(len(f.P),q-1),bounds=(0,None),method='highs');assert lp.success
 w=np.rint(np.maximum(0,-lp.ineqlin.marginals)*10**7).astype(np.int64);mn=int((w@A).min());assert mn>0
 ub=1+((q-1)*int(w.sum()))//mn
 k=int(K.sum()-1);Kh=(f.dots(f.P,f.P[K[f.Pid]])==0).sum(axis=1);eig=q*Kh-int(K[f.Pid].sum());emin=int(eig.min());hoff=N*(-emin)//(k-emin)
 print('LP',lp.fun,'rational cert',int(w.sum()),mn,'upper',ub,'Hoffman',hoff,'axis',N//(q*q+q-1),flush=True)
 print('DUAL',[(int(i),int(w[i])) for i in np.flatnonzero(w)],flush=True)
 C=[]
 for a,b in pairs:
  normals=f.P[np.all(f.dots(f.P,np.array([a,b]))==0,axis=1)];assert len(normals)==q+1
  vals=f.dots(normals[:2],V[allowed]);C.append(vals[0]*q+vals[1])
 C=np.array(C,dtype=np.int32).T;assert np.all(C!=0)
 if q<=7:
  rows=(C+np.arange(J)*q*q).ravel();mat=coo_matrix((np.ones(n*J),(rows,np.repeat(np.arange(n),J))),shape=(J*q*q,n)).tocsc()
  res=milp(-np.ones(n),integrality=np.ones(n),bounds=Bounds(0,1),constraints=LinearConstraint(mat,0,1),options={'time_limit':1.0,'mip_rel_gap':0.0});print('ILP status',res.status,res.message,'bound',getattr(res,'mip_dual_bound',None),'fun',res.fun,flush=True)
  if res.x is not None:
   trial=np.flatnonzero(res.x>.5).tolist();assert adj[np.ix_(trial,trial)].sum()==len(trial)*(len(trial)-1)
   if len(trial)>len(best):best=trial
 rep=np.flatnonzero(np.isin(allowed,f.Pid));assert len(rep)==len(dirs)
 upper=min(ub,hoff,N//(q*q+q-1))
 if q<=7:
  bits=np.packbits(adj,axis=1,bitorder='little');bits=np.pad(bits,((0,0),(0,(-bits.shape[1])%8)))
  with open(D/f'{q}_{name}.bin','wb') as out:
   np.array([n,len(rep),len(best),upper-1],dtype=np.int32).tofile(out);np.array(rep,dtype=np.int32).tofile(out);np.array(best,dtype=np.int32).tofile(out);bits.tofile(out)
 ids=[0]+allowed[best].tolist();assert not K[f.sub(V[ids][:,None,:],V[ids][None,:,:])][~np.eye(len(ids),dtype=bool)].any();assert all(len(set(C[best,j]))==len(best) for j in range(J))
 print('BEST',len(ids),'R',V[ids].tolist(),flush=True)
 data=dict(q=q,name=name,cols=cols.tolist(),R=ids,allowed=allowed.tolist(),upper=upper,lpupper=ub,hoff=hoff,axis=N//(q*q+q-1))
 (D/f'{q}_{name}.json').write_text(json.dumps(data))
if __name__=='__main__':
 print('versions',sys.version,np.__version__,scipy.__version__,flush=True)
 for q in map(int,sys.argv[1:] or [5,7,8,9,11]):
  f=F(q);cases=[('FC',f.fc()),('random',f.randomcap(93200+q))]
  if q in FD:cases.insert(1,('FD',np.array([[int(c) for c in s] for s in FD[q].split()])))
  for name,cols in cases:run(f,cols,name)
```

### `run11.py`

```python
import numpy as np, scipy, random, json, sys
from scipy.optimize import linprog,milp,Bounds,LinearConstraint
from scipy.sparse import coo_matrix
from itertools import product,combinations
from math import comb
from pathlib import Path
D=Path(__file__).parent
FD={5:'1213 1013 1004 1321 1121 1032 1412',7:'0130 1115 0151 1510 1632 1524 1546 1530 1004'}
class F:
 def __init__(self,q):
  self.q=q;p,d,mod={8:(2,3,(1,1,0)),9:(3,2,(1,0))}.get(q,(q,1,()))
  def digs(a):return [(a//p**i)%p for i in range(d)]
  def pack(v):return sum(int(x%p)*p**i for i,x in enumerate(v))
  def mul(a,b):
   z=[0]*(2*d-1)
   for i,x in enumerate(digs(a)):
    for j,y in enumerate(digs(b)):z[i+j]+=x*y
   for i in range(2*d-2,d-1,-1):
    for j in range(d):z[i-d+j]-=z[i]*mod[j]
   return pack(z[:d])
  self.A=np.array([[pack([x+y for x,y in zip(digs(a),digs(b))]) for b in range(q)] for a in range(q)],dtype=np.int16)
  self.M=np.array([[mul(a,b) for b in range(q)] for a in range(q)],dtype=np.int16)
  self.neg=np.array([np.flatnonzero(self.A[a]==0)[0] for a in range(q)])
  for a in range(1,q):assert np.count_nonzero(self.M[a]==1)==1
  for a,b,c in product(range(q),repeat=3):assert self.M[self.M[a,b],c]==self.M[a,self.M[b,c]] and self.M[a,self.A[b,c]]==self.A[self.M[a,b],self.M[a,c]] and self.A[self.A[a,b],c]==self.A[a,self.A[b,c]]
  self.V=np.array(list(product(range(q),repeat=4)),dtype=np.int16);self.pow=np.array([q**3,q**2,q,1]);self.P=np.array([v for v in self.V[1:] if v[np.flatnonzero(v)[0]]==1]);self.Pid=self.P@self.pow
 def ids(self,v):return np.asarray(v)@self.pow
 def span(self,a,b):return self.A[self.M[np.arange(self.q)[:,None],a][:,None,:],self.M[np.arange(self.q)[:,None],b][None,:,:]].reshape(-1,4)
 def dots(self,a,b):
  out=np.zeros((len(a),len(b)),dtype=np.int16)
  for i in range(4):out=self.A[out,self.M[a[:,i,None],b[None,:,i]]]
  return out
 def sub(self,a,b):return self.ids(self.A[a,self.neg[b]])
 def randomcap(self,seed):
  rng=random.Random(seed)
  while True:
   cols=[];ban=set()
   for j in range(self.q+2):
    cand=[x for x in self.Pid if x not in ban]
    if not cand:break
    v=self.V[rng.choice(cand)];ban.add(int(self.ids(v)))
    for a in cols:ban.update(self.ids(self.span(a,v)).tolist())
    cols.append(v)
   if len(cols)==self.q+2 and not np.any(np.all(self.dots(self.P,np.array(cols))==0,axis=1)):return np.array(cols)
 def fc(self):return np.array([[1,t,self.M[t,t],self.M[t,self.M[t,t]]] for t in range(self.q)]+[[0,0,0,1],[0,1,0,0]])
def run(f,cols,name):
 q=f.q;V=f.V;N=len(V);J=comb(len(cols),2);pairs=list(combinations(cols,2));U=[frozenset(f.ids(f.span(a,b))) for a,b in pairs];assert len(set(U))==J and all(len(x)==q*q for x in U);assert not np.any(np.all(f.dots(f.P,cols)==0,axis=1))
 K=np.zeros(N,dtype=bool);K[list(set().union(*U))]=True;allowed=np.flatnonzero(~K);dirs=f.P[~K[f.Pid]];r=(f.dots(f.P,cols)==0).sum(axis=1)
 print('CASE',q,name,'Lambda',cols.tolist(),'L',J,'K',int(K.sum()),'H occupancy',np.bincount(r).tolist(),flush=True)
 n=len(allowed);adj=np.empty((n,n),dtype=bool)
 for lo in range(0,n,128):adj[lo:lo+128]=~K[f.sub(V[allowed[lo:lo+128],None,:],V[allowed][None,:,:])]
 assert np.array_equal(adj,adj.T) and not adj.diagonal().any()
 rng=np.random.default_rng(20261209+q+sum(map(ord,name)));best=[]
 for it in range(150):
  if len(best)>2 and it%3:
   take=rng.choice(best,size=max(1,len(best)-int(rng.integers(2,min(len(best),9)+1))),replace=False).tolist();c=np.flatnonzero(adj[take].all(axis=0))
  else:take=[];c=np.arange(n)
  while len(c):
   sample=rng.choice(c,min(25,len(c)),replace=False);deg=adj[np.ix_(sample,c)].sum(axis=1);x=int(sample[rng.choice(np.flatnonzero(deg==deg.max()))]);take.append(x);c=c[adj[x,c]]
  if len(take)>len(best):best=take
 print('GREEDY',len(best)+1,flush=True)
 H=(f.dots(f.P,dirs)==0).astype(np.int32);A=1-q*H
 lp=linprog(-np.ones(len(dirs)),A_ub=A,b_ub=np.full(len(f.P),q-1),bounds=(0,None),method='highs-ipm');assert lp.success
 w=np.rint(np.maximum(0,-lp.ineqlin.marginals)*10**7).astype(np.int64);mn=int((w@A).min());assert mn>0
 ub=1+((q-1)*int(w.sum()))//mn
 k=int(K.sum()-1);Kh=(f.dots(f.P,f.P[K[f.Pid]])==0).sum(axis=1);eig=q*Kh-int(K[f.Pid].sum());emin=int(eig.min());hoff=N*(-emin)//(k-emin)
 print('LP',lp.fun,'rational cert',int(w.sum()),mn,'upper',ub,'Hoffman',hoff,'axis',N//(q*q+q-1),flush=True)
 print('DUAL',[(int(i),int(w[i])) for i in np.flatnonzero(w)],flush=True)
 C=[]
 for a,b in pairs:
  normals=f.P[np.all(f.dots(f.P,np.array([a,b]))==0,axis=1)];assert len(normals)==q+1
  vals=f.dots(normals[:2],V[allowed]);C.append(vals[0]*q+vals[1])
 C=np.array(C,dtype=np.int32).T;assert np.all(C!=0)
 if q<=7:
  rows=(C+np.arange(J)*q*q).ravel();mat=coo_matrix((np.ones(n*J),(rows,np.repeat(np.arange(n),J))),shape=(J*q*q,n)).tocsc()
  res=milp(-np.ones(n),integrality=np.ones(n),bounds=Bounds(0,1),constraints=LinearConstraint(mat,0,1),options={'time_limit':1.0,'mip_rel_gap':0.0});print('ILP status',res.status,res.message,'bound',getattr(res,'mip_dual_bound',None),'fun',res.fun,flush=True)
  if res.x is not None:
   trial=np.flatnonzero(res.x>.5).tolist();assert adj[np.ix_(trial,trial)].sum()==len(trial)*(len(trial)-1)
   if len(trial)>len(best):best=trial
 rep=np.flatnonzero(np.isin(allowed,f.Pid));assert len(rep)==len(dirs)
 upper=min(ub,hoff,N//(q*q+q-1))
 if q<=7:
  bits=np.packbits(adj,axis=1,bitorder='little');bits=np.pad(bits,((0,0),(0,(-bits.shape[1])%8)))
  with open(D/f'{q}_{name}.bin','wb') as out:
   np.array([n,len(rep),len(best),upper-1],dtype=np.int32).tofile(out);np.array(rep,dtype=np.int32).tofile(out);np.array(best,dtype=np.int32).tofile(out);bits.tofile(out)
 ids=[0]+allowed[best].tolist();assert not K[f.sub(V[ids][:,None,:],V[ids][None,:,:])][~np.eye(len(ids),dtype=bool)].any();assert all(len(set(C[best,j]))==len(best) for j in range(J))
 print('BEST',len(ids),'R',V[ids].tolist(),flush=True)
 data=dict(q=q,name=name,cols=cols.tolist(),R=ids,allowed=allowed.tolist(),upper=upper,lpupper=ub,hoff=hoff,axis=N//(q*q+q-1))
 (D/f'{q}_{name}.json').write_text(json.dumps(data))
if __name__=='__main__':
 print('versions',sys.version,np.__version__,scipy.__version__,flush=True)
 for q in map(int,sys.argv[1:] or [5,7,8,9,11]):
  f=F(q);cases=[('FC',f.fc()),('random',f.randomcap(93200+q))]
  if q in FD:cases.insert(1,('FD',np.array([[int(c) for c in s] for s in FD[q].split()])))
  for name,cols in cases:run(f,cols,name)
```

### `clique.cpp`

```cpp
#include <bits/stdc++.h>
using namespace std; using U=uint64_t; using B=vector<U>;
int n,W,upper; vector<B> a; vector<int> best, cur; long long nodes=0; bool stop=false; chrono::steady_clock::time_point deadline;
int first(B const& b){for(int i=0;i<W;i++)if(b[i])return 64*i+__builtin_ctzll(b[i]);return -1;}
void clearbit(B &b,int v){b[v/64]&=~(1ULL<<(v%64));}
B inter(B const& b,B const& c){B d(W);for(int i=0;i<W;i++)d[i]=b[i]&c[i];return d;}
void expand(B p){
 if(stop)return; if((++nodes&1023)==0 && chrono::steady_clock::now()>deadline){stop=true;return;}
 vector<int> order,colors; B left=p; int color=0,v;
 while(first(left)>=0){color++;B independent=left;while((v=first(independent))>=0){order.push_back(v);colors.push_back(color);clearbit(left,v);clearbit(independent,v);for(int i=0;i<W;i++)independent[i]&=~a[v][i];}}
 for(int j=(int)order.size()-1;j>=0;j--){if(stop||cur.size()+colors[j]<=best.size())return;v=order[j];cur.push_back(v);if(cur.size()>best.size()){best=cur;cout<<"INC "<<best.size()+1<<" nodes "<<nodes<<endl;if((int)best.size()>=upper){stop=true;cur.pop_back();return;}}B d=inter(p,a[v]);if(first(d)>=0)expand(d);cur.pop_back();clearbit(p,v);}
}
int main(int argc,char**argv){ifstream in(argv[1],ios::binary);int nr,nb;in.read((char*)&n,4);in.read((char*)&nr,4);in.read((char*)&nb,4);in.read((char*)&upper,4);vector<int> reps(nr);best.resize(nb);in.read((char*)reps.data(),4*nr);in.read((char*)best.data(),4*nb);W=(n+63)/64;a.assign(n,B(W));for(auto& b:a)in.read((char*)b.data(),8*W);assert(in);deadline=chrono::steady_clock::now()+chrono::milliseconds(atoi(argv[2]));int done=0;for(int v:reps){if(stop)break;cur={v};expand(a[v]);if(!stop)done++;}cout<<"RESULT "<<argv[1]<<" size "<<best.size()+1<<" exact "<<(!stop||(int)best.size()>=upper)<<" roots "<<done<<"/"<<nr<<" nodes "<<nodes<<" indices";for(int v:best)cout<<" "<<v;cout<<endl;}
```

### `verify.py`

```python
import ast, json, re
import numpy as np
from pathlib import Path
from itertools import combinations
from math import comb
from run import F
D=Path(__file__).parent
# Parse exact integer dual certificates as printed (not floating solver values).
cert={}
for name in ['small_raw.txt','large_raw.txt','q11_raw.txt']:
 case=None
 for line in (D/name).read_text().splitlines():
  if line.startswith('CASE '):
   _,q,n,*_=line.split();case=(int(q),n)
  elif line.startswith('DUAL '):cert[case]=ast.literal_eval(line[5:])
clique={}
for name in ['clique5_raw.txt','clique7_raw.txt']:
 for line in (D/name).read_text().splitlines():
  if not line.startswith('RESULT '):continue
  a=line.split();q,n=a[1].removesuffix('.bin').split('_');clique[int(q),n]=(int(a[3]),bool(int(a[5])),[int(x) for x in a[a.index('indices')+1:]])
results=[]
for q in [5,7,8,9,11]:
 f=F(q);V=f.V;N=len(V)
 for name in ['FC','FD','random']:
  path=D/f'{q}_{name}.json'
  if not path.exists():continue
  d=json.loads(path.read_text());cols=np.array(d['cols']);R=d['R'];exact=False
  if (q,name) in clique:
   m,exact,ix=clique[q,name];R=[0]+[d['allowed'][i] for i in ix];assert len(R)==m
  # Recompute K using annihilators, not generated span lists or adjacency.
  dots=f.dots(f.P,cols); r=(dots==0).sum(axis=1); K=np.zeros(N,dtype=bool);pair_checks=0
  for i,j in combinations(range(len(cols)),2):
   normals=f.P[(dots[:,i]==0)&(dots[:,j]==0)];assert len(normals)==q+1
   proj=f.dots(normals[:2],V);K|=(proj==0).all(axis=0)
   assert len(set(map(tuple,proj[:,R].T)))==len(R);pair_checks+=1
  assert len(R)==len(set(R));diff=f.sub(V[R][:,None,:],V[R][None,:,:]);assert not K[diff][~np.eye(len(R),dtype=bool)].any()
  dirs=f.P[~K[f.Pid]];weights=np.zeros(len(f.P),dtype=np.int64)
  for i,w in cert[q,name]:assert w>=0;weights[i]=w
  A=1-q*(f.dots(f.P,dirs)==0).astype(np.int64);mn=int((weights@A).min());assert mn>0
  lp=1+(q-1)*int(weights.sum())//mn;assert lp==d['lpupper']
  J=comb(q+2,2);universal=q*(q*q-q+2)//(q+1);ub=min(lp,universal,d['hoff'],d['axis']);assert len(R)<=ub
  if exact:ub=len(R)
  if ub==len(R):exact=True
  print('VERIFIED',q,name,'R',len(R),'upper',ub,'exact',exact,'LP',lp,'universal',universal,'pair checks',pair_checks,'dual sum',int(weights.sum()),'dual min',mn,flush=True)
  print('WITNESS',V[R].tolist(),flush=True)
  if q==9 and name=='FC':print('ADDITIVE',all(x in set(R) for x in f.ids(f.A[V[R][:,None,:],V[R][None,:,:]]).ravel()),flush=True)
  if q==11:
   # Test all translations and per-axis eligibility; pure star requires R outside K.
   ts=[t for t in range(1,q) if J*t*t >= q*q*(q-1)+(q*q-2)*t and q*q-1-q*t>=0]
   rmax=int(r.max());H=f.P[int(r.argmax())];indices=np.flatnonzero(dots[int(r.argmax())]==0).tolist()
   feasible_t=[t for t in ts if (rmax-2)*t<=q-1]
   print('STERN',name,'H normal',H.tolist(),'H columns (0-based)',indices,'t from balance',ts,'t also from coplanarity',feasible_t,'possible R sizes',[q*q-1-q*t for t in feasible_t],flush=True)
   translates=np.flatnonzero(~K[f.ids(f.A[V[:,None,:],V[R][None,:,:]])].any(axis=1));print('TRANSLATIONS outside K',len(translates),flush=True)
   ok=[];bestmin=-1
   for z in translates:
    T=f.A[V[z],V[R]];a=[]
    for c in cols:
     ax=f.M[np.arange(1,q)[:,None],c];good=~K[f.sub(T[None,:,:],ax[:,None,:])].any(axis=1);a.append(np.flatnonzero(good).tolist())
    counts=[len(x) for x in a];bestmin=max(bestmin,min(counts))
    if min(counts)>=5:ok.append(int(z))
    print('SHIFT',V[z].tolist(),'eligible axis counts',counts,flush=True)
   print('AXES at least 5 eligible on every axis',len(ok),'best minimum',bestmin,flush=True)
  results.append(dict(q=q,name=name,m=len(R),upper=ub,exact=exact,lp=lp,hoff=d['hoff'],axis=d['axis'],universal=universal,R=V[R].tolist(),cols=cols.tolist()))
(D/'results.json').write_text(json.dumps(results,indent=2))
```

### `small_raw.txt`

```text
versions 3.13.5 (main, Jul 15 2026, 20:25:40) [GCC 14.2.0] 2.3.5 1.17.0
CASE 5 FC Lambda [[1, 0, 0, 0], [1, 1, 1, 1], [1, 2, 4, 3], [1, 3, 4, 2], [1, 4, 1, 4], [0, 0, 0, 1], [0, 1, 0, 0]] L 21 K 341 H occupancy [32, 62, 33, 27, 2]
GREEDY 9
LP -14.909090909090908 rational cert 37272714 9999989 upper 15 Hoffman 26 axis 21
DUAL [(1, 2272727), (2, 909091), (3, 909091), (4, 909091), (5, 909091), (8, 454545), (9, 454545), (11, 909091), (14, 454545), (16, 909091), (18, 454545), (21, 909091), (23, 454545), (26, 909091), (29, 454545), (31, 454545), (36, 3181818), (43, 454545), (44, 454545), (47, 454545), (50, 454545), (51, 3181818), (57, 454545), (64, 454545), (71, 454545), (72, 909091), (75, 454545), (77, 909091), (79, 454545), (84, 454545), (89, 909091), (90, 454545), (91, 454545), (93, 454545), (94, 909091), (105, 454545), (108, 454545), (112, 454545), (113, 909091), (116, 454545), (118, 909091), (119, 454545), (127, 454545), (135, 454545), (138, 454545), (146, 454545), (147, 454545), (150, 909091), (153, 454545), (155, 909091)]
ILP status 1 Time limit reached. (HiGHS Status 13: Time limit reached) bound -18.0 fun -2.0
BEST 9 R [[0, 0, 0, 0], [1, 4, 3, 4], [4, 4, 2, 3], [4, 4, 1, 0], [4, 1, 3, 3], [2, 3, 0, 3], [0, 4, 4, 3], [4, 2, 4, 0], [0, 3, 1, 3]]
CASE 5 FD Lambda [[1, 2, 1, 3], [1, 0, 1, 3], [1, 0, 0, 4], [1, 3, 2, 1], [1, 1, 2, 1], [1, 0, 3, 2], [1, 4, 1, 2]] L 21 K 317 H occupancy [34, 54, 45, 19, 4]
GREEDY 9
LP -14.909090909089707 rational cert 37272731 10000001 upper 15 Hoffman 26 axis 21
DUAL [(4, 1818182), (5, 909091), (6, 909091), (11, 909091), (18, 909091), (37, 909091), (43, 909091), (44, 909091), (45, 909091), (49, 909091), (50, 909091), (52, 1818182), (61, 909091), (62, 909091), (69, 909091), (70, 1818182), (75, 909091), (77, 909091), (80, 909091), (84, 909091), (87, 909091), (90, 909091), (107, 1818182), (110, 909091), (111, 909091), (114, 909091), (119, 909091), (121, 909091), (124, 909091), (133, 909091), (137, 909091), (138, 909091), (140, 909091), (141, 909091), (143, 909091), (144, 909091), (154, 909091)]
ILP status 1 Time limit reached. (HiGHS Status 13: Time limit reached) bound -20.0 fun -3.0
BEST 9 R [[0, 0, 0, 0], [0, 0, 2, 0], [0, 3, 0, 2], [3, 1, 4, 3], [3, 1, 2, 3], [0, 0, 2, 1], [3, 3, 4, 1], [3, 1, 2, 2], [4, 3, 2, 4]]
CASE 5 random Lambda [[1, 2, 3, 1], [0, 1, 2, 2], [1, 3, 2, 0], [1, 3, 4, 2], [1, 3, 3, 2], [1, 4, 2, 1], [1, 0, 1, 1]] L 21 K 317 H occupancy [34, 54, 45, 19, 4]
GREEDY 9
LP -15.803278688540066 rational cert 39508192 9999987 upper 16 Hoffman 35 axis 21
DUAL [(5, 655738), (7, 655738), (10, 163934), (15, 2459016), (17, 163934), (18, 983607), (25, 983607), (28, 327869), (29, 983607), (30, 163934), (35, 983607), (44, 2622951), (52, 1147541), (54, 491803), (61, 163934), (63, 327869), (65, 163934), (72, 819672), (73, 163934), (74, 163934), (75, 1475410), (76, 1147541), (77, 819672), (81, 491803), (83, 1147541), (84, 327869), (85, 2459016), (87, 491803), (88, 327869), (93, 1311475), (94, 491803), (97, 1475410), (100, 163934), (101, 1475410), (104, 2459016), (106, 655738), (110, 163934), (111, 1147541), (116, 163934), (118, 491803), (123, 491803), (129, 327869), (130, 163934), (131, 327869), (132, 819672), (133, 163934), (138, 1311475), (139, 1147541), (149, 327869), (151, 327869), (152, 327869), (153, 163934), (155, 327869)]
ILP status 1 Time limit reached. (HiGHS Status 13: Time limit reached) bound -19.0 fun -4.0
BEST 9 R [[0, 0, 0, 0], [0, 2, 1, 4], [1, 2, 4, 2], [1, 4, 3, 0], [1, 1, 4, 0], [0, 4, 2, 3], [3, 4, 2, 0], [2, 4, 1, 3], [1, 3, 0, 0]]
CASE 7 FC Lambda [[1, 0, 0, 0], [1, 1, 1, 1], [1, 2, 4, 1], [1, 3, 2, 6], [1, 4, 2, 1], [1, 5, 4, 6], [1, 6, 1, 6], [0, 0, 0, 1], [0, 1, 0, 0]] L 36 K 1261 H occupancy [96, 169, 66, 64, 5]
GREEDY 13
LP -33.42857142857144 rational cert 55714307 9999988 upper 34 Hoffman 64 axis 43
DUAL [(1, 466472), (2, 58309), (3, 58309), (4, 58309), (5, 58309), (6, 58309), (7, 58309), (15, 612245), (16, 670554), (20, 349854), (22, 612245), (26, 670554), (28, 349854), (29, 612245), (31, 670554), (32, 349854), (36, 612245), (38, 670554), (39, 349854), (43, 612245), (47, 670554), (49, 349854), (50, 612245), (51, 670554), (55, 349854), (58, 2448980), (60, 29155), (61, 29155), (63, 2448980), (66, 583090), (69, 583090), (73, 583090), (76, 583090), (78, 728863), (81, 29155), (82, 29155), (87, 583090), (90, 583090), (92, 728863), (95, 29155), (96, 29155), (99, 728863), (102, 29155), (103, 29155), (107, 262391), (113, 437318), (115, 437318), (120, 29155), (123, 116618), (124, 437318), (128, 291545), (130, 437318), (135, 874636), (137, 349854), (141, 145773), (142, 524781), (143, 145773), (144, 320700), (145, 29155), (146, 612245), (151, 87464), (153, 174927), (156, 262391), (162, 29155), (165, 116618), (166, 437318), (170, 874636), (172, 349854), (179, 87464), (181, 174927), (183, 437318), (185, 437318), (191, 291545), (193, 437318), (197, 145773), (198, 524781), (199, 145773), (200, 320700), (201, 29155), (202, 612245), (210, 262391), (215, 349854), (217, 874636), (218, 437318), (223, 437318), (225, 145773), (227, 612245), (228, 29155), (229, 320700), (230, 145773), (231, 524781), (232, 29155), (235, 437318), (236, 116618), (241, 174927), (243, 87464), (250, 437318), (252, 291545), (254, 262391), (261, 874636), (263, 349854), (267, 437318), (269, 437318), (274, 145773), (275, 524781), (276, 145773), (277, 320700), (278, 29155), (279, 612245), (281, 29155), (284, 116618), (285, 437318), (291, 87464), (293, 174927), (296, 291545), (298, 437318), (308, 262391), (309, 29155), (312, 437318), (313, 116618), (320, 349854), (322, 874636), (325, 174927), (327, 87464), (330, 437318), (335, 437318), (341, 437318), (343, 291545), (344, 145773), (346, 612245), (347, 29155), (348, 320700), (349, 145773), (350, 524781), (357, 262391), (358, 437318), (363, 437318), (365, 29155), (368, 437318), (369, 116618), (376, 437318), (378, 291545), (383, 349854), (385, 874636), (386, 145773), (388, 612245), (389, 29155), (390, 320700), (391, 145773), (392, 524781), (395, 174927), (397, 87464)]
ILP status 1 Time limit reached. (HiGHS Status 13: Time limit reached) bound -115.0 fun -6.0
BEST 13 R [[0, 0, 0, 0], [3, 6, 0, 3], [4, 4, 5, 2], [0, 6, 1, 1], [2, 1, 2, 0], [6, 2, 5, 5], [1, 5, 1, 0], [3, 0, 2, 6], [2, 2, 4, 3], [3, 6, 3, 0], [0, 0, 3, 4], [1, 4, 6, 4], [5, 3, 5, 0]]
CASE 7 FD Lambda [[0, 1, 3, 0], [1, 1, 1, 5], [0, 1, 5, 1], [1, 5, 1, 0], [1, 6, 3, 2], [1, 5, 2, 4], [1, 5, 4, 6], [1, 5, 3, 0], [1, 0, 0, 4]] L 36 K 1111 H occupancy [104, 138, 110, 38, 9, 1]
GREEDY 14
LP -31.05399737796988 rational cert 51756662 9999982 upper 32 Hoffman 93 axis 43
DUAL [(0, 295050), (2, 42047), (6, 95173), (7, 155032), (9, 72369), (10, 249388), (11, 25812), (12, 638228), (16, 232656), (17, 21264), (18, 80162), (23, 508995), (25, 1381918), (27, 83940), (28, 438130), (32, 520323), (36, 672408), (37, 28736), (39, 28728), (40, 313406), (43, 21820), (47, 154683), (50, 286574), (51, 19038), (53, 269083), (55, 29133), (62, 555903), (64, 223497), (65, 229546), (67, 21820), (68, 179593), (69, 669366), (75, 395145), (79, 55530), (80, 170444), (81, 126304), (87, 142626), (93, 108026), (94, 231417), (95, 38628), (96, 97323), (100, 205208), (104, 499676), (109, 357387), (110, 80802), (114, 13284), (118, 1501507), (120, 189036), (122, 6377), (127, 182181), (129, 27251), (130, 235759), (134, 205031), (136, 26748), (138, 162914), (140, 83680), (144, 408481), (146, 422508), (148, 338776), (155, 38795), (157, 412814), (158, 39829), (160, 563234), (164, 289370), (165, 194575), (172, 363065), (174, 546980), (179, 729796), (183, 87747), (187, 67248), (188, 404071), (189, 462358), (192, 490325), (196, 123810), (200, 277153), (201, 48394), (203, 238372), (204, 198107), (210, 156320), (213, 85899), (215, 515264), (216, 54304), (217, 1752249), (218, 218510), (222, 286106), (224, 318896), (225, 892101), (226, 39996), (227, 167665), (229, 321369), (231, 41576), (234, 137851), (236, 594072), (237, 271176), (240, 790587), (243, 883902), (244, 190993), (248, 74565), (251, 1222906), (252, 198284), (253, 1384479), (256, 59477), (258, 1396198), (259, 325545), (263, 541744), (265, 383118), (277, 150838), (280, 548786), (281, 334883), (290, 17996), (292, 423415), (298, 45218), (301, 63878), (302, 195444), (308, 32930), (310, 274035), (312, 368623), (321, 108657), (322, 1746165), (324, 3195418), (326, 577604), (327, 77957), (328, 579271), (329, 623569), (333, 12717), (334, 331193), (336, 10819), (337, 495850), (342, 1766055), (343, 81592), (346, 234850), (347, 296157), (348, 47743), (352, 72805), (355, 330889), (367, 294239), (371, 211215), (376, 49759), (377, 614700), (381, 342772), (382, 131679), (384, 421350), (385, 184094), (388, 1831224), (396, 7581), (397, 2646), (398, 481536), (399, 401445)]
ILP status 1 Time limit reached. (HiGHS Status 13: Time limit reached) bound -119.0 fun -6.0
BEST 14 R [[0, 0, 0, 0], [2, 3, 6, 6], [4, 5, 6, 1], [6, 3, 1, 1], [0, 1, 6, 4], [0, 5, 6, 2], [5, 3, 6, 0], [2, 3, 1, 2], [4, 1, 1, 6], [4, 5, 1, 4], [0, 1, 1, 0], [4, 6, 5, 5], [3, 4, 6, 3], [1, 1, 2, 0]]
CASE 7 random Lambda [[1, 1, 5, 0], [1, 6, 6, 0], [1, 3, 1, 1], [1, 6, 2, 3], [1, 5, 1, 3], [1, 3, 4, 2], [1, 3, 2, 3], [0, 0, 0, 1], [1, 0, 6, 0]] L 36 K 1123 H occupancy [104, 138, 110, 38, 9, 1]
GREEDY 14
LP -30.563105777664468 rational cert 50938516 9999982 upper 31 Hoffman 96 axis 43
DUAL [(0, 292095), (1, 43513), (4, 398990), (8, 32363), (22, 689881), (23, 167196), (25, 229647), (26, 59044), (34, 383080), (36, 1259124), (37, 825928), (45, 202589), (46, 267064), (49, 355856), (51, 641989), (58, 75216), (59, 231318), (61, 78556), (62, 219976), (64, 868823), (65, 587391), (68, 1118786), (69, 338147), (70, 1359074), (73, 323620), (74, 45525), (76, 443248), (77, 91288), (78, 472212), (83, 233979), (84, 20637), (87, 462969), (89, 420464), (93, 330921), (95, 157936), (96, 134191), (98, 341130), (99, 389543), (102, 179794), (103, 82133), (104, 127577), (105, 130950), (106, 271672), (111, 644747), (113, 1929598), (115, 98258), (116, 678916), (117, 273546), (118, 287704), (121, 129496), (123, 46608), (124, 705010), (125, 196039), (126, 214817), (127, 88057), (128, 91566), (133, 103570), (134, 101102), (135, 21940), (141, 194558), (144, 402094), (148, 10479), (155, 1422003), (158, 189206), (159, 192330), (163, 163711), (165, 138622), (171, 310850), (173, 414653), (178, 97006), (183, 20553), (184, 89720), (187, 7607), (188, 149282), (190, 8741), (191, 54177), (194, 1519802), (196, 238654), (197, 35084), (200, 61762), (205, 570022), (208, 69546), (209, 353), (211, 1377411), (214, 216438), (217, 196764), (218, 754687), (223, 288964), (230, 5080), (231, 27922), (236, 79965), (238, 145513), (239, 624627), (245, 158219), (248, 236474), (249, 361778), (258, 148035), (260, 388727), (262, 1626904), (270, 15559), (276, 177713), (278, 390153), (281, 609065), (282, 154742), (284, 396549), (285, 2081), (290, 344553), (293, 258602), (294, 238715), (295, 282629), (297, 79733), (303, 306485), (304, 304938), (312, 460), (313, 393941), (314, 166804), (316, 321592), (320, 308022), (322, 38816), (323, 1712872), (325, 3096959), (327, 371427), (329, 46150), (332, 31560), (333, 372387), (338, 420499), (346, 208841), (347, 439046), (348, 168164), (349, 170964), (351, 330453), (355, 45566), (357, 131932), (358, 636131), (359, 1385832), (363, 59748), (364, 160305), (365, 454368), (369, 420740), (373, 159672), (375, 120796), (376, 374883), (379, 626290), (384, 51220), (388, 96483), (395, 26335), (398, 33009)]
ILP status 1 Time limit reached. (HiGHS Status 13: Time limit reached) bound -118.0 fun -6.0
BEST 14 R [[0, 0, 0, 0], [1, 2, 4, 5], [6, 1, 6, 1], [1, 0, 2, 2], [5, 0, 3, 3], [5, 1, 4, 6], [4, 1, 3, 4], [6, 5, 5, 5], [1, 2, 5, 5], [2, 1, 1, 6], [5, 6, 1, 4], [2, 0, 0, 4], [4, 6, 0, 1], [0, 0, 4, 2]]
```

### `large_raw.txt`

```text
versions 3.13.5 (main, Jul 15 2026, 20:25:40) [GCC 14.2.0] 2.3.5 1.17.0
CASE 8 FC Lambda [[1, 0, 0, 0], [1, 1, 1, 1], [1, 2, 4, 3], [1, 3, 5, 4], [1, 4, 6, 5], [1, 5, 7, 6], [1, 6, 2, 7], [1, 7, 3, 2], [0, 0, 0, 1], [0, 1, 0, 0]] L 45 K 2129 H occupancy [147, 252, 87, 92, 7]
GREEDY 16
LP -47.55172413793606 rational cert 67931109 10000005 upper 48 Hoffman 105 axis 57
DUAL [(1, 344828), (2, 344828), (3, 344828), (4, 344828), (5, 344828), (6, 344828), (7, 344828), (8, 344828), (19, 344828), (21, 344828), (23, 344828), (28, 344828), (30, 344828), (31, 344828), (34, 344828), (35, 344828), (36, 344828), (43, 344828), (46, 344828), (48, 344828), (50, 344828), (53, 344828), (54, 344828), (60, 344828), (61, 344828), (64, 344828), (66, 344828), (71, 344828), (72, 344828), (81, 344828), (82, 689655), (89, 344828), (96, 689655), (97, 344828), (99, 689655), (105, 344828), (108, 689655), (113, 344828), (117, 689655), (121, 344828), (126, 689655), (129, 344828), (135, 689655), (139, 344828), (141, 344828), (143, 344828), (153, 344828), (154, 344828), (163, 344828), (165, 344828), (167, 344828), (168, 344828), (169, 344828), (170, 344828), (179, 344828), (180, 344828), (181, 344828), (183, 344828), (185, 344828), (186, 344828), (195, 344828), (197, 344828), (198, 344828), (199, 344828), (202, 344828), (207, 344828), (208, 344828), (210, 344828), (213, 344828), (215, 344828), (216, 344828), (218, 344828), (222, 344828), (223, 344828), (224, 344828), (225, 344828), (228, 344828), (241, 344828), (244, 344828), (249, 344828), (252, 344828), (258, 344828), (259, 344828), (263, 344828), (264, 344828), (268, 344828), (270, 344828), (271, 344828), (273, 344828), (277, 344828), (281, 344828), (285, 344828), (289, 344828), (293, 344828), (298, 344828), (300, 344828), (302, 344828), (303, 344828), (315, 344828), (316, 344828), (318, 344828), (319, 344828), (324, 344828), (326, 344828), (327, 344828), (328, 344828), (330, 344828), (331, 344828), (332, 344828), (338, 344828), (339, 344828), (340, 344828), (343, 344828), (345, 344828), (350, 344828), (354, 344828), (355, 344828), (356, 344828), (357, 344828), (362, 344828), (363, 344828), (364, 344828), (368, 344828), (369, 344828), (374, 344828), (385, 344828), (390, 344828), (395, 344828), (398, 344828), (400, 344828), (401, 344828), (407, 344828), (411, 344828), (413, 344828), (414, 344828), (416, 344828), (419, 344828), (420, 344828), (422, 344828), (424, 344828), (425, 344828), (431, 344828), (433, 344828), (439, 344828), (442, 344828), (443, 344828), (446, 344828), (448, 344828), (458, 344828), (461, 344828), (462, 344828), (466, 344828), (467, 344828), (469, 344828), (470, 344828), (481, 344828), (488, 344828), (489, 344828), (496, 344828), (498, 344828), (501, 344828), (502, 344828), (503, 344828), (506, 344828), (508, 344828), (509, 344828), (510, 344828), (513, 344828), (520, 344828), (524, 344828), (525, 344828), (528, 344828), (529, 344828), (531, 344828), (538, 344828), (540, 344828), (541, 344828), (544, 344828), (556, 344828), (557, 344828), (559, 344828), (560, 344828), (564, 344828), (565, 344828), (566, 344828), (568, 344828), (569, 344828), (571, 344828), (577, 344828), (579, 344828)]
BEST 16 R [[0, 0, 0, 0], [6, 3, 2, 4], [6, 5, 7, 0], [6, 6, 3, 3], [0, 3, 4, 3], [0, 5, 1, 7], [0, 0, 2, 7], [0, 5, 3, 0], [0, 6, 5, 4], [6, 5, 5, 7], [6, 0, 6, 7], [6, 0, 4, 0], [0, 6, 6, 5], [6, 6, 0, 2], [6, 3, 1, 5], [0, 3, 7, 2]]
CASE 8 random Lambda [[1, 6, 5, 7], [1, 2, 4, 6], [1, 2, 1, 2], [1, 0, 2, 1], [1, 4, 5, 6], [1, 5, 2, 4], [1, 7, 0, 4], [1, 6, 6, 5], [1, 7, 2, 2], [1, 6, 1, 1]] L 45 K 1975 H occupancy [156, 216, 141, 56, 16]
GREEDY 16
LP -42.47842241743851 rational cert 60683458 9999962 upper 43 Hoffman 148 axis 57
DUAL [(3, 63606), (4, 239407), (5, 18661), (7, 344943), (11, 51608), (13, 54999), (15, 1247233), (20, 202713), (22, 35993), (23, 196614), (24, 280795), (29, 1438264), (30, 80671), (32, 101698), (34, 331092), (38, 1285699), (40, 68079), (43, 115109), (44, 485718), (45, 22491), (46, 227742), (50, 193404), (51, 221746), (52, 598237), (57, 79116), (58, 365864), (59, 1255095), (61, 79784), (63, 214247), (67, 212552), (74, 52391), (75, 56034), (76, 26336), (81, 173817), (82, 90044), (90, 132359), (95, 157618), (96, 476087), (103, 87153), (105, 276371), (110, 374868), (112, 453400), (113, 59140), (117, 20741), (119, 373190), (122, 11537), (123, 95144), (126, 56451), (127, 1698678), (128, 517518), (129, 49053), (130, 270319), (134, 160566), (137, 236679), (138, 138432), (139, 110512), (141, 315415), (142, 17770), (146, 34207), (147, 312917), (148, 105292), (150, 34698), (155, 52134), (156, 87724), (158, 1376767), (162, 96410), (163, 164040), (168, 1519764), (171, 509432), (173, 463826), (174, 207732), (176, 40346), (177, 133817), (178, 115314), (180, 530205), (182, 270405), (183, 285476), (184, 55452), (185, 85202), (186, 1154150), (188, 158723), (194, 200155), (197, 1282367), (200, 20528), (204, 44321), (208, 42517), (212, 416157), (213, 4547), (215, 90594), (218, 1232978), (221, 112948), (222, 189946), (225, 69336), (226, 59476), (227, 176210), (229, 19204), (235, 566717), (236, 118428), (239, 438681), (240, 107601), (241, 97856), (245, 142562), (246, 297927), (252, 222010), (256, 358723), (258, 391737), (259, 212290), (260, 42548), (268, 231579), (270, 84372), (272, 66189), (273, 218456), (275, 43175), (276, 236453), (277, 404199), (278, 176615), (281, 327565), (283, 639354), (284, 395877), (290, 130077), (291, 757946), (294, 420788), (301, 68114), (302, 92145), (306, 1095950), (312, 353499), (313, 147753), (314, 14263), (316, 49627), (317, 15404), (319, 683998), (321, 251450), (334, 59803), (339, 141681), (341, 467138), (347, 36399), (349, 108844), (350, 8796), (355, 340529), (361, 317465), (369, 1710177), (373, 194800), (374, 175861), (378, 135801), (379, 390269), (380, 290707), (381, 465104), (385, 37848), (386, 201427), (387, 47562), (388, 201244), (391, 87506), (398, 113390), (399, 31531), (400, 111842), (403, 114546), (404, 1484102), (405, 117287), (407, 142902), (411, 71446), (414, 293913), (419, 174305), (427, 519107), (432, 379524), (436, 296990), (437, 124274), (438, 181735), (440, 489133), (441, 284970), (443, 212493), (445, 219999), (446, 85588), (452, 103147), (455, 116591), (457, 151634), (459, 4501), (461, 157949), (464, 33794), (468, 181937), (471, 1484783), (472, 248584), (476, 92624), (477, 205633), (480, 106922), (481, 459049), (486, 275503), (496, 211520), (497, 171154), (498, 176523), (500, 218573), (503, 287761), (508, 223708), (509, 272203), (511, 145852), (512, 5159), (513, 137308), (514, 116413), (520, 299732), (522, 421511), (529, 416300), (530, 358099), (533, 276950), (537, 278444), (539, 57685), (540, 245918), (542, 205108), (552, 231804), (553, 146762), (554, 394361), (556, 91047), (557, 64355), (560, 126679), (561, 18710), (563, 31456), (567, 144000), (571, 170561), (573, 141693), (574, 1095570), (580, 161041), (581, 590761)]
BEST 16 R [[0, 0, 0, 0], [4, 0, 3, 6], [6, 3, 7, 0], [0, 3, 6, 4], [6, 0, 1, 4], [3, 5, 0, 2], [7, 5, 0, 0], [3, 6, 6, 6], [1, 5, 2, 0], [2, 0, 1, 6], [5, 6, 7, 2], [5, 5, 1, 6], [4, 0, 0, 2], [1, 5, 1, 4], [7, 5, 3, 4], [7, 2, 7, 5]]
CASE 9 FC Lambda [[1, 0, 0, 0], [1, 1, 1, 1], [1, 2, 1, 2], [1, 3, 2, 6], [1, 4, 6, 7], [1, 5, 3, 8], [1, 6, 2, 3], [1, 7, 3, 4], [1, 8, 6, 5], [0, 0, 0, 1], [0, 1, 0, 0]] L 55 K 3321 H occupancy [216, 348, 127, 117, 12]
GREEDY 27
LP -25.99999999999018 rational cert 32500000 10000000 upper 27 Hoffman 141 axis 73
DUAL [(0, 2500000), (100, 2500000), (101, 2500000), (102, 2500000), (109, 2500000), (112, 2500000), (115, 2500000), (118, 2500000), (122, 2500000), (126, 2500000), (145, 2500000), (150, 2500000), (152, 2500000)]
BEST 27 R [[0, 0, 0, 0], [1, 6, 0, 7], [8, 0, 3, 6], [4, 0, 6, 3], [7, 0, 8, 4], [3, 6, 4, 3], [6, 0, 1, 2], [7, 6, 1, 6], [0, 3, 7, 7], [0, 6, 5, 5], [6, 3, 8, 6], [5, 3, 2, 3], [6, 6, 3, 4], [4, 6, 2, 8], [2, 0, 5, 7], [2, 3, 0, 5], [3, 3, 6, 8], [8, 6, 8, 2], [3, 0, 2, 1], [8, 3, 1, 4], [5, 6, 6, 1], [2, 6, 7, 0], [4, 3, 4, 1], [1, 0, 7, 5], [7, 3, 3, 2], [5, 0, 4, 8], [1, 3, 5, 0]]
CASE 9 random Lambda [[1, 7, 7, 7], [1, 2, 0, 7], [1, 0, 7, 1], [1, 1, 8, 4], [1, 6, 7, 2], [1, 1, 6, 4], [0, 1, 0, 4], [1, 6, 8, 6], [1, 4, 0, 4], [1, 3, 3, 4], [1, 6, 4, 0]] L 55 K 3041 H occupancy [228, 301, 195, 75, 20, 1]
GREEDY 16
LP -54.17876404138428 rational cert 67723447 9999958 upper 55 Hoffman 155 axis 73
DUAL [(1, 449095), (2, 45806), (6, 112832), (7, 109181), (10, 4854), (11, 7196), (12, 321385), (13, 247063), (15, 54900), (17, 181520), (25, 26675), (27, 325009), (29, 221957), (30, 225935), (31, 140575), (32, 99199), (33, 6357), (34, 78177), (37, 22731), (41, 31789), (45, 324249), (47, 329578), (49, 211466), (50, 57403), (51, 100607), (52, 80372), (54, 84012), (56, 20300), (59, 222898), (64, 155358), (68, 50143), (70, 305577), (81, 365473), (83, 44162), (84, 450608), (85, 300585), (89, 598691), (96, 291660), (98, 921012), (101, 139709), (104, 122699), (105, 10461), (108, 2770), (109, 93938), (110, 91539), (113, 20382), (117, 94596), (118, 62), (119, 214313), (120, 75772), (123, 153713), (126, 234575), (127, 977389), (129, 7061), (130, 186081), (131, 109586), (132, 374769), (133, 172469), (135, 128257), (147, 75834), (153, 74917), (158, 176458), (160, 331290), (162, 251452), (169, 315579), (171, 48460), (174, 91596), (177, 26899), (183, 14461), (186, 93505), (189, 38093), (192, 108075), (195, 118638), (196, 433535), (198, 52993), (199, 1157173), (203, 348376), (205, 70899), (206, 233955), (208, 40040), (212, 17417), (213, 130287), (214, 582899), (220, 41924), (224, 68052), (225, 180486), (229, 216380), (230, 110775), (231, 128990), (232, 549829), (234, 68761), (239, 276360), (243, 16802), (247, 164101), (249, 31364), (251, 284135), (254, 182031), (259, 116010), (265, 119862), (270, 419319), (273, 39823), (276, 148576), (277, 144707), (279, 195414), (281, 239970), (284, 185896), (286, 52371), (288, 1013928), (296, 182518), (297, 142593), (299, 1125), (300, 93763), (301, 29963), (303, 78110), (304, 274166), (314, 187309), (315, 343011), (316, 169055), (319, 29821), (323, 557936), (324, 259301), (325, 134644), (328, 12866), (330, 23365), (331, 1201232), (333, 244036), (336, 1910901), (338, 48304), (340, 17818), (341, 85165), (342, 269866), (343, 176230), (344, 10596), (346, 985), (347, 1186753), (352, 7449), (354, 51037), (356, 338990), (357, 118098), (359, 63102), (361, 100684), (362, 49935), (363, 113922), (374, 184235), (376, 27739), (380, 368442), (383, 645268), (387, 300172), (388, 15245), (389, 133460), (392, 1226965), (393, 54484), (395, 348229), (397, 35068), (398, 26999), (401, 149226), (403, 20456), (404, 53971), (411, 122884), (416, 140922), (426, 172182), (427, 153593), (431, 779383), (433, 138482), (434, 247082), (437, 18135), (442, 102165), (447, 52747), (453, 99018), (456, 37690), (457, 44565), (461, 236871), (464, 64954), (465, 517536), (466, 170875), (468, 124624), (471, 393503), (472, 1237848), (478, 384517), (479, 143190), (480, 116810), (481, 28063), (484, 2516), (487, 88991), (495, 200539), (496, 182884), (498, 41100), (503, 175411), (504, 36839), (505, 126156), (507, 13477), (512, 51667), (513, 33256), (515, 53365), (527, 187698), (533, 133908), (537, 215766), (538, 35628), (542, 329637), (547, 1167103), (553, 1162684), (555, 198790), (556, 170738), (563, 61873), (571, 796074), (572, 103473), (575, 135107), (576, 284168), (577, 82969), (578, 90576), (586, 16956), (588, 82925), (589, 248686), (592, 432638), (597, 139955), (598, 83248), (599, 113240), (604, 140319), (612, 97923), (615, 18139), (617, 173514), (618, 82581), (619, 14908), (622, 237427), (626, 161645), (627, 321619), (628, 55874), (631, 91396), (636, 77316), (639, 31063), (642, 127147), (644, 26847), (645, 114047), (648, 3776), (650, 488206), (651, 237970), (652, 56280), (656, 69898), (657, 6573), (660, 144555), (662, 425123), (664, 362811), (665, 152427), (666, 11486), (671, 395022), (674, 77851), (676, 111485), (677, 101876), (680, 141141), (681, 567664), (684, 103555), (691, 150113), (692, 230792), (694, 317842), (695, 218526), (696, 190486), (699, 373713), (701, 300139), (704, 297986), (705, 182101), (706, 213603), (708, 506140), (711, 24623), (713, 113714), (715, 870510), (718, 197889), (720, 80594), (722, 80762), (723, 54333), (725, 95482), (727, 31656), (728, 1013), (729, 1097006), (730, 296482), (731, 1216744), (735, 5328), (737, 211358), (739, 134079), (740, 1080553), (744, 153838), (747, 593355), (749, 365588), (756, 311977), (761, 35267), (762, 20128), (763, 628287), (766, 103857), (769, 40169), (770, 18474), (773, 25618), (774, 201381), (775, 164343), (776, 335141), (777, 851443), (782, 154597), (785, 338746), (790, 192591), (792, 281586), (793, 154353), (794, 465969), (795, 334290), (797, 91951), (798, 104651), (799, 107638), (803, 524521), (806, 119373), (807, 229673), (812, 346660), (814, 88938), (815, 379153), (818, 431035), (819, 148309)]
BEST 16 R [[0, 0, 0, 0], [8, 4, 4, 1], [7, 5, 5, 2], [0, 8, 3, 8], [1, 7, 0, 2], [1, 2, 2, 7], [2, 5, 0, 1], [5, 0, 4, 4], [6, 2, 7, 4], [8, 2, 1, 7], [6, 3, 2, 3], [5, 7, 7, 3], [0, 2, 8, 2], [4, 1, 5, 6], [4, 5, 6, 8], [7, 8, 0, 0]]
CASE 11 FC Lambda [[1, 0, 0, 0], [1, 1, 1, 1], [1, 2, 4, 8], [1, 3, 9, 5], [1, 4, 5, 9], [1, 5, 3, 4], [1, 6, 3, 7], [1, 7, 5, 2], [1, 8, 9, 6], [1, 9, 4, 3], [1, 10, 1, 10], [0, 0, 0, 1], [0, 1, 0, 0]] L 78 K 7481 H occupancy [400, 655, 168, 226, 15]
GREEDY 16
```

### `q11_raw.txt`

```text
versions 3.13.5 (main, Jul 15 2026, 20:25:40) [GCC 14.2.0] 2.3.5 1.17.0
CASE 11 FC Lambda [[1, 0, 0, 0], [1, 1, 1, 1], [1, 2, 4, 8], [1, 3, 9, 5], [1, 4, 5, 9], [1, 5, 3, 4], [1, 6, 3, 7], [1, 7, 5, 2], [1, 8, 9, 6], [1, 9, 4, 3], [1, 10, 1, 10], [0, 0, 0, 1], [0, 1, 0, 0]] L 78 K 7481 H occupancy [400, 655, 168, 226, 15]
GREEDY 16
LP -93.79225563926865 rational cert 93792235 9999944 upper 94 Hoffman 233 axis 111
DUAL [(1, 657780), (2, 419104), (3, 419104), (4, 419104), (5, 419104), (6, 419104), (7, 419104), (8, 419104), (9, 419104), (10, 419104), (11, 419104), (14, 267344), (18, 267344), (19, 267344), (20, 267344), (22, 267344), (23, 265188), (28, 50908), (33, 46292), (34, 265188), (41, 46292), (43, 50908), (45, 265188), (46, 50908), (47, 46292), (56, 265188), (59, 50908), (62, 46292), (67, 265188), (71, 50908), (75, 46292), (78, 265188), (82, 50908), (86, 46292), (89, 265188), (92, 50908), (95, 46292), (100, 265188), (101, 50908), (102, 46292), (111, 265188), (118, 46292), (120, 50908), (122, 265188), (127, 50908), (132, 46292), (146, 727166), (147, 69448), (152, 69448), (153, 727166), (155, 858269), (158, 259818), (163, 259818), (167, 69448), (169, 727166), (174, 727166), (176, 69448), (179, 69448), (182, 727166), (183, 727166), (186, 69448), (192, 727166), (193, 69448), (194, 69448), (195, 727166), (199, 858269), (200, 259818), (209, 259818), (210, 858269), (214, 259818), (217, 259818), (221, 858269), (223, 259818), (230, 259818), (233, 727166), (236, 69448), (239, 69448), (242, 727166), (243, 858269), (248, 259818), (249, 259818), (256, 3779), (257, 170974), (258, 40898), (259, 155147), (260, 257277), (268, 31445), (272, 204070), (273, 219976), (274, 171841), (276, 7004), (278, 332556), (279, 193359), (280, 182188), (285, 96106), (286, 117311), (288, 28560), (289, 167087), (292, 124839), (296, 43517), (313, 135351), (315, 155447), (317, 43104), (318, 87942), (322, 222183), (323, 138806), (325, 31320), (326, 426159), (328, 96653), (330, 103167), (332, 112493), (333, 48850), (335, 26656), (336, 188584), (338, 278543), (339, 202649), (344, 67783), (346, 124740), (350, 418018), (351, 248628), (352, 57731), (353, 120229), (356, 294585), (361, 81958), (363, 38272), (364, 112666), (367, 322882), (369, 57688), (370, 14358), (372, 107336), (377, 170974), (379, 257277), (380, 3779), (382, 155147), (385, 40898), (391, 167087), (392, 43517), (393, 124839), (394, 28560), (399, 138806), (400, 103167), (401, 426159), (402, 222183), (404, 31320), (406, 96653), (408, 120229), (410, 294585), (411, 38272), (417, 81958), (420, 204070), (421, 31445), (425, 171841), (428, 219976), (442, 278543), (446, 48850), (448, 188584), (449, 112493), (450, 202649), (451, 26656), (452, 112666), (454, 322882), (456, 14358), (459, 57688), (461, 107336), (463, 7004), (465, 193359), (466, 117311), (468, 332556), (469, 96106), (473, 182188), (478, 155447), (480, 87942), (483, 43104), (484, 135351), (488, 57731), (490, 67783), (491, 248628), (494, 418018), (495, 124740), (499, 155147), (500, 170974), (504, 257277), (505, 40898), (506, 3779), (508, 87942), (514, 43104), (515, 155447), (516, 135351), (518, 112666), (521, 57688), (522, 322882), (525, 107336), (526, 14358), (540, 120229), (544, 294585), (546, 38272), (547, 81958), (552, 43517), (554, 124839), (556, 28560), (561, 167087), (563, 248628), (568, 57731), (569, 418018), (571, 124740), (572, 67783), (573, 7004), (574, 96106), (577, 193359), (579, 117311), (582, 182188), (583, 332556), (586, 278543), (587, 188584), (589, 112493), (591, 202649), (593, 26656), (594, 48850), (596, 171841), (597, 204070), (599, 31445), (602, 219976), (609, 31320), (610, 138806), (612, 103167), (613, 96653), (614, 426159), (616, 222183), (618, 155147), (620, 40898), (622, 170974), (624, 3779), (627, 257277), (628, 120229), (630, 38272), (633, 294585), (634, 81958), (640, 188584), (642, 26656), (645, 202649), (646, 48850), (647, 278543), (648, 112493), (653, 135351), (654, 87942), (656, 43104), (660, 155447), (662, 124839), (665, 43517), (668, 167087), (670, 28560), (676, 171841), (677, 31445), (678, 219976), (680, 204070), (683, 112666), (684, 57688), (688, 322882), (689, 107336), (693, 14358), (696, 57731), (697, 124740), (698, 248628), (700, 418018), (701, 67783), (706, 31320), (707, 103167), (710, 138806), (711, 96653), (712, 222183), (715, 426159), (727, 7004), (729, 117311), (730, 182188), (731, 96106), (732, 193359), (734, 332556), (739, 170974), (740, 257277), (743, 40898), (746, 3779), (747, 155147), (763, 248628), (765, 124740), (767, 57731), (768, 67783), (770, 418018), (772, 31445), (774, 171841), (777, 204070), (781, 219976), (784, 155447), (785, 87942), (787, 135351), (792, 43104), (793, 120229), (794, 294585), (800, 38272), (803, 81958), (804, 7004), (805, 193359), (807, 96106), (809, 182188), (811, 117311), (812, 332556), (816, 138806), (817, 426159), (822, 103167), (823, 222183), (824, 31320), (825, 96653), (826, 112666), (827, 322882), (828, 14358), (835, 57688), (836, 107336), (840, 43517), (841, 28560), (845, 167087), (846, 124839), (852, 112493), (853, 26656), (854, 278543), (856, 48850), (857, 188584), (858, 202649), (861, 155147), (862, 3779), (865, 40898), (868, 257277), (869, 170974), (882, 418018), (884, 67783), (885, 57731), (887, 124740), (889, 248628), (893, 219976), (897, 204070), (900, 171841), (902, 31445), (904, 43104), (909, 135351), (911, 87942), (912, 155447), (914, 120229), (915, 81958), (918, 38272), (924, 294585), (925, 7004), (928, 332556), (929, 117311), (931, 182188), (933, 96106), (935, 193359), (937, 96653), (938, 31320), (939, 222183), (940, 103167), (945, 426159), (946, 138806), (947, 112666), (948, 107336), (949, 57688), (956, 14358), (957, 322882), (960, 124839), (961, 167087), (965, 28560), (966, 43517), (970, 202649), (971, 188584), (972, 48850), (974, 278543), (975, 26656), (976, 112493), (981, 257277), (984, 3779), (986, 170974), (988, 40898), (990, 155147), (991, 120229), (996, 81958), (997, 294585), (1000, 38272), (1004, 112493), (1005, 278543), (1006, 48850), (1007, 202649), (1010, 26656), (1012, 188584), (1014, 155447), (1018, 43104), (1020, 87942), (1021, 135351), (1026, 28560), (1028, 167087), (1031, 43517), (1034, 124839), (1038, 204070), (1040, 219976), (1041, 31445), (1042, 171841), (1046, 112666), (1047, 14358), (1051, 107336), (1052, 322882), (1056, 57688), (1061, 67783), (1062, 418018), (1064, 248628), (1065, 124740), (1066, 57731), (1069, 426159), (1072, 222183), (1073, 96653), (1074, 138806), (1077, 103167), (1078, 31320), (1090, 7004), (1094, 332556), (1096, 193359), (1097, 96106), (1098, 182188), (1099, 117311), (1102, 3779), (1103, 40898), (1104, 257277), (1108, 170974), (1109, 155147), (1114, 135351), (1115, 155447), (1116, 43104), (1122, 87942), (1123, 112666), (1126, 14358), (1127, 107336), (1130, 322882), (1131, 57688), (1145, 120229), (1149, 81958), (1150, 38272), (1152, 294585), (1157, 167087), (1162, 28560), (1164, 124839), (1166, 43517), (1168, 67783), (1169, 124740), (1171, 418018), (1172, 57731), (1177, 248628), (1178, 7004), (1179, 332556), (1180, 182188), (1183, 117311), (1185, 193359), (1188, 96106), (1190, 48850), (1191, 26656), (1193, 202649), (1195, 112493), (1197, 188584), (1198, 278543), (1204, 219976), (1207, 31445), (1209, 204070), (1210, 171841), (1212, 222183), (1214, 426159), (1215, 96653), (1216, 103167), (1218, 138806), (1219, 31320), (1223, 40898), (1226, 155147), (1228, 3779), (1229, 257277), (1231, 170974), (1236, 28560), (1237, 124839), (1238, 43517), (1239, 167087), (1246, 96653), (1248, 31320), (1250, 222183), (1251, 426159), (1252, 103167), (1253, 138806), (1255, 120229), (1257, 81958), (1263, 38272), (1264, 294585), (1268, 219976), (1271, 171841), (1275, 31445), (1276, 204070), (1289, 26656), (1290, 202649), (1291, 112493), (1292, 188584), (1294, 48850), (1298, 278543), (1299, 112666), (1301, 107336), (1303, 57688), (1306, 14358), (1308, 322882), (1310, 7004), (1311, 182188), (1315, 96106), (1316, 332556), (1318, 117311), (1319, 193359), (1322, 135351), (1323, 43104), (1326, 87942), (1328, 155447), (1333, 124740), (1334, 418018), (1337, 248628), (1338, 67783), (1340, 57731), (1348, 257277), (1349, 155147), (1350, 40898), (1351, 170974), (1352, 3779), (1356, 171841), (1357, 219976), (1358, 204070), (1362, 31445), (1365, 7004), (1366, 117311), (1367, 96106), (1372, 182188), (1373, 193359), (1374, 332556), (1378, 43517), (1382, 124839), (1385, 167087), (1386, 28560), (1400, 87942), (1401, 43104), (1403, 155447), (1405, 135351), (1410, 103167), (1412, 96653), (1414, 426159), (1415, 31320), (1417, 138806), (1418, 222183), (1423, 202649), (1424, 278543), (1426, 188584), (1427, 26656), (1429, 48850), (1430, 112493), (1432, 57731), (1433, 248628), (1434, 418018), (1438, 124740), (1440, 67783), (1442, 120229), (1443, 38272), (1445, 81958), (1450, 294585), (1453, 112666), (1456, 107336), (1458, 14358), (1459, 57688), (1461, 322882)]
BEST 16 R [[0, 0, 0, 0], [5, 0, 7, 0], [8, 7, 8, 0], [8, 7, 4, 10], [3, 3, 9, 2], [6, 1, 5, 1], [10, 7, 2, 0], [10, 4, 4, 0], [2, 3, 3, 0], [2, 6, 1, 0], [5, 3, 5, 0], [6, 9, 9, 0], [0, 6, 5, 3], [2, 6, 8, 4], [0, 9, 3, 4], [4, 6, 6, 0]]
CASE 11 random Lambda [[1, 7, 8, 6], [1, 8, 0, 2], [1, 0, 4, 3], [1, 3, 9, 10], [1, 6, 8, 5], [1, 4, 9, 7], [1, 0, 0, 5], [0, 1, 3, 0], [1, 8, 2, 4], [1, 8, 2, 9], [1, 6, 3, 9], [0, 1, 6, 0], [1, 2, 10, 7]] L 78 K 6711 H occupancy [427, 548, 326, 124, 38, 1]
GREEDY 18
LP -84.35376805293903 rational cert 84353764 9999946 upper 85 Hoffman 328 axis 111
DUAL [(4, 79374), (6, 251762), (10, 65471), (11, 56254), (15, 10196), (17, 52376), (22, 103297), (24, 16874), (25, 127668), (26, 358665), (28, 38703), (29, 216188), (31, 170981), (34, 550060), (37, 103055), (48, 364447), (50, 46776), (51, 4198), (52, 144227), (55, 73084), (57, 50000), (59, 61735), (60, 31463), (62, 7800), (63, 28573), (64, 16650), (66, 195995), (70, 52903), (71, 143960), (72, 11409), (73, 69536), (82, 120409), (83, 37604), (86, 73717), (87, 72031), (89, 1487341), (92, 199697), (95, 1768), (96, 253832), (101, 29018), (102, 222341), (103, 104088), (104, 255978), (105, 49820), (106, 40128), (110, 116004), (111, 50765), (113, 706650), (115, 10999), (118, 605005), (121, 185152), (122, 24068), (128, 9927), (129, 767267), (130, 33286), (132, 30003), (134, 242325), (135, 587796), (136, 895493), (138, 202200), (139, 826832), (140, 65843), (141, 274894), (142, 83317), (145, 73793), (146, 434492), (150, 32538), (151, 38609), (155, 119704), (161, 64268), (163, 880991), (166, 6749), (170, 48595), (171, 754678), (174, 91279), (184, 172885), (185, 2109), (186, 25610), (191, 87618), (192, 42483), (202, 38028), (203, 79915), (204, 3673), (205, 60468), (206, 117358), (208, 259547), (211, 110228), (213, 11330), (214, 11419), (215, 327810), (216, 89234), (218, 35391), (221, 11633), (222, 13154), (229, 132992), (236, 112207), (239, 100881), (242, 82446), (243, 75140), (246, 230404), (250, 52263), (251, 1780), (254, 136241), (262, 109920), (265, 2082), (267, 253974), (269, 95988), (272, 61947), (275, 81109), (277, 117109), (279, 19595), (284, 34035), (285, 3980), (289, 376130), (292, 72991), (293, 94257), (295, 12996), (298, 123998), (303, 157671), (308, 158606), (310, 37037), (317, 10847), (322, 63468), (324, 8126), (326, 126801), (328, 244379), (332, 309015), (334, 18605), (336, 88986), (337, 390951), (341, 79880), (346, 15926), (347, 200064), (348, 54666), (350, 764), (351, 59776), (352, 669448), (357, 189367), (358, 253754), (359, 119363), (360, 17280), (361, 297522), (365, 747735), (367, 28594), (368, 191741), (370, 5414), (371, 164438), (375, 134750), (377, 1856), (378, 28611), (379, 184819), (384, 43396), (385, 16324), (386, 127419), (394, 36790), (395, 270138), (398, 3857), (400, 107471), (401, 234093), (403, 464), (409, 44990), (410, 33361), (414, 317093), (416, 693859), (421, 255920), (431, 145659), (435, 51109), (436, 2280), (437, 53728), (438, 859135), (441, 247377), (443, 87057), (444, 117700), (445, 73984), (446, 106041), (447, 150116), (448, 17702), (453, 13273), (454, 9793), (457, 134778), (458, 834234), (462, 32715), (463, 759127), (465, 657448), (468, 134752), (469, 20050), (472, 98852), (473, 102804), (476, 65802), (477, 86006), (478, 193084), (481, 129515), (488, 74256), (489, 3948), (491, 1175), (497, 6661), (499, 65068), (503, 26466), (505, 20990), (508, 63869), (512, 91904), (513, 20365), (518, 180272), (521, 12790), (522, 178561), (525, 52310), (528, 45090), (534, 53307), (539, 22779), (540, 57297), (541, 177972), (542, 265951), (544, 29973), (545, 127827), (547, 3556), (548, 50863), (551, 45967), (552, 39637), (555, 193734), (557, 332068), (558, 115150), (559, 93228), (560, 6695), (564, 513905), (565, 322385), (568, 73841), (569, 31938), (570, 72438), (573, 19927), (583, 72102), (587, 155595), (588, 320326), (591, 166441), (594, 134656), (604, 113488), (607, 654531), (608, 420898), (614, 168909), (617, 193392), (618, 148285), (619, 46311), (620, 100604), (621, 41860), (624, 234205), (626, 57881), (628, 175933), (629, 4710), (630, 121933), (632, 82044), (634, 159349), (635, 58693), (636, 86138), (641, 87466), (642, 128066), (648, 22411), (649, 364041), (650, 453291), (653, 309209), (654, 230391), (657, 125001), (662, 51333), (664, 88117), (665, 71163), (670, 23651), (676, 74777), (679, 90696), (680, 99157), (683, 138361), (684, 47436), (686, 22920), (698, 39242), (700, 23373), (710, 32371), (713, 270180), (714, 7715), (715, 18587), (719, 88619), (721, 20038), (722, 95699), (727, 55309), (729, 390631), (734, 75491), (735, 10812), (741, 85922), (744, 5625), (751, 806489), (752, 219898), (754, 103719), (755, 87532), (757, 99738), (762, 239791), (766, 808697), (767, 359132), (768, 44025), (772, 82819), (773, 328506), (776, 63181), (777, 25877), (783, 87659), (786, 25497), (789, 298291), (790, 3421), (796, 32381), (798, 139550), (801, 180750), (804, 42356), (805, 104289), (807, 8607), (808, 173700), (814, 84338), (815, 62773), (823, 124382), (826, 178571), (832, 59495), (834, 97240), (836, 98534), (837, 82352), (840, 138332), (842, 57719), (844, 21380), (848, 20611), (850, 7025), (851, 764318), (853, 16276), (854, 22096), (855, 5561), (856, 2356), (857, 5762), (861, 83023), (863, 80366), (864, 74091), (867, 169531), (869, 48377), (870, 106567), (872, 208745), (873, 314404), (880, 148537), (882, 20863), (886, 30037), (890, 25433), (892, 56798), (893, 75565), (894, 301558), (896, 4058), (899, 141801), (902, 106557), (911, 56923), (916, 222646), (919, 14737), (920, 20771), (921, 139144), (922, 257505), (926, 41245), (934, 112539), (937, 31549), (942, 161961), (944, 176294), (946, 33764), (947, 16639), (950, 739350), (955, 146774), (959, 854092), (964, 301274), (968, 251879), (971, 318638), (972, 90898), (976, 321637), (984, 58200), (990, 175692), (991, 114496), (993, 199678), (997, 8583), (998, 313017), (999, 27524), (1000, 17223), (1001, 60417), (1003, 38535), (1007, 756), (1010, 146492), (1013, 121804), (1014, 115550), (1016, 245962), (1020, 28780), (1024, 5468), (1028, 56237), (1030, 301910), (1036, 98240), (1037, 371623), (1039, 11088), (1041, 73527), (1042, 106711), (1043, 421152), (1045, 21643), (1046, 73046), (1048, 363953), (1055, 72511), (1056, 223377), (1060, 71133), (1061, 16448), (1063, 93264), (1065, 369531), (1066, 13253), (1069, 12428), (1073, 4730), (1074, 866196), (1078, 285473), (1080, 183009), (1081, 14350), (1084, 13085), (1087, 80514), (1089, 64336), (1091, 48075), (1094, 184550), (1097, 113004), (1102, 91170), (1103, 153346), (1104, 43257), (1105, 33026), (1108, 77381), (1110, 128557), (1114, 621088), (1116, 920390), (1118, 267842), (1120, 12962), (1128, 186886), (1135, 22314), (1137, 104113), (1142, 5930), (1144, 16870), (1145, 151953), (1149, 42984), (1150, 163316), (1151, 323331), (1152, 109438), (1154, 832134), (1155, 94352), (1156, 83062), (1160, 302769), (1164, 231241), (1165, 129876), (1166, 46075), (1167, 668407), (1169, 195923), (1172, 26178), (1173, 138246), (1174, 71724), (1175, 46877), (1177, 100835), (1180, 102448), (1181, 206298), (1182, 90985), (1183, 260352), (1187, 244121), (1188, 12017), (1189, 81070), (1190, 91195), (1192, 62798), (1193, 95267), (1197, 18165), (1206, 224214), (1207, 10904), (1209, 100773), (1210, 115976), (1212, 174429), (1217, 66742), (1218, 15285), (1219, 122667), (1222, 22841), (1224, 304259), (1228, 63318), (1229, 35597), (1230, 87343), (1232, 87364), (1233, 86305), (1235, 185996), (1236, 130724), (1241, 223613), (1243, 230013), (1244, 242135), (1245, 62161), (1246, 247757), (1250, 164032), (1253, 51304), (1261, 12664), (1263, 61834), (1264, 41684), (1267, 6629), (1268, 608709), (1272, 202049), (1275, 485767), (1276, 179542), (1277, 13831), (1279, 275704), (1281, 130110), (1283, 9349), (1287, 41792), (1289, 104383), (1297, 268076), (1301, 643326), (1302, 704269), (1303, 1565), (1304, 198399), (1305, 26139), (1308, 2868), (1309, 53297), (1310, 247153), (1311, 167438), (1312, 251079), (1315, 41480), (1318, 835769), (1323, 875788), (1325, 46978), (1326, 160504), (1332, 113520), (1343, 145143), (1344, 127946), (1345, 109358), (1346, 51847), (1348, 23469), (1355, 203301), (1356, 1456), (1361, 288086), (1365, 58782), (1366, 29944), (1367, 841497), (1369, 76860), (1374, 261872), (1376, 163543), (1377, 13969), (1379, 232524), (1380, 61763), (1383, 34687), (1389, 298), (1396, 713154), (1399, 56923), (1400, 42735), (1402, 174066), (1405, 16514), (1406, 39917), (1409, 67953), (1410, 104115), (1412, 69038), (1413, 41794), (1414, 254782), (1420, 112629), (1426, 89661), (1429, 38554), (1432, 106072), (1438, 131950), (1440, 4292), (1442, 821586), (1444, 92074), (1452, 117375), (1453, 80615), (1457, 56042), (1460, 34776), (1463, 68180)]
BEST 18 R [[0, 0, 0, 0], [5, 5, 1, 1], [0, 2, 3, 5], [2, 0, 9, 10], [5, 0, 10, 5], [0, 6, 9, 4], [4, 6, 9, 1], [7, 5, 5, 3], [7, 8, 8, 1], [9, 8, 9, 3], [2, 3, 10, 6], [6, 0, 9, 7], [9, 6, 6, 9], [5, 2, 9, 8], [1, 7, 5, 3], [5, 4, 3, 3], [5, 5, 7, 10], [10, 2, 0, 1]]
```

### `clique5_raw.txt`

```text
RESULT 5_FC.bin size 9 exact 1 roots 71/71 nodes 19031 indices 120 278 276 250 156 67 261 45
RESULT 5_FD.bin size 9 exact 1 roots 77/77 nodes 52917 indices 6 36 206 202 7 230 201 289
RESULT 5_random.bin size 9 exact 1 roots 77/77 nodes 63033 indices 33 101 122 88 62 241 179 103
```

### `clique7_raw.txt`

```text
RESULT 7_FC.bin size 13 exact 0 roots 7/190 nodes 3118080 indices 642 768 162 373 1044 303 513 401 653 18 297 909
INC 15 nodes 254612
RESULT 7_FD.bin size 15 exact 0 roots 1/215 nodes 2378752 indices 0 1264 1140 1052 929 928 1109 692 635 630 484 483 438 45
INC 15 nodes 206802
RESULT 7_random.bin size 15 exact 0 roots 1/213 nodes 2384896 indices 0 1194 1211 1110 1085 942 936 800 797 714 421 348 344 32
```

### `verify_raw.txt`

```text
VERIFIED 5 FC R 9 upper 9 exact True LP 15 universal 18 pair checks 21 dual sum 37272714 dual min 9999989
WITNESS [[0, 0, 0, 0], [1, 4, 3, 4], [4, 4, 2, 3], [4, 4, 1, 0], [4, 1, 3, 3], [2, 3, 0, 3], [0, 4, 4, 3], [4, 2, 4, 0], [0, 3, 1, 3]]
VERIFIED 5 FD R 9 upper 9 exact True LP 15 universal 18 pair checks 21 dual sum 37272731 dual min 10000001
WITNESS [[0, 0, 0, 0], [0, 0, 2, 0], [0, 3, 0, 2], [3, 1, 4, 3], [3, 1, 2, 3], [0, 0, 2, 1], [3, 3, 4, 1], [3, 1, 2, 2], [4, 3, 2, 4]]
VERIFIED 5 random R 9 upper 9 exact True LP 16 universal 18 pair checks 21 dual sum 39508192 dual min 9999987
WITNESS [[0, 0, 0, 0], [0, 2, 1, 4], [1, 2, 4, 2], [1, 4, 3, 0], [1, 1, 4, 0], [0, 4, 2, 3], [3, 4, 2, 0], [2, 4, 1, 3], [1, 3, 0, 0]]
VERIFIED 7 FC R 13 upper 34 exact False LP 34 universal 38 pair checks 36 dual sum 55714307 dual min 9999988
WITNESS [[0, 0, 0, 0], [3, 6, 0, 3], [4, 4, 5, 2], [0, 6, 1, 1], [2, 1, 2, 0], [6, 2, 5, 5], [1, 5, 1, 0], [3, 0, 2, 6], [2, 2, 4, 3], [3, 6, 3, 0], [0, 0, 3, 4], [1, 4, 6, 4], [5, 3, 5, 0]]
VERIFIED 7 FD R 15 upper 32 exact False LP 32 universal 38 pair checks 36 dual sum 51756662 dual min 9999982
WITNESS [[0, 0, 0, 0], [0, 0, 0, 1], [6, 6, 0, 6], [6, 1, 0, 5], [5, 5, 0, 1], [5, 0, 0, 4], [5, 0, 0, 3], [6, 0, 0, 2], [3, 5, 0, 2], [3, 3, 0, 6], [3, 3, 0, 0], [2, 4, 0, 5], [2, 4, 0, 4], [2, 2, 0, 2], [0, 2, 0, 3]]
VERIFIED 7 random R 15 upper 31 exact False LP 31 universal 38 pair checks 36 dual sum 50938516 dual min 9999982
WITNESS [[0, 0, 0, 0], [0, 0, 1, 0], [6, 3, 4, 2], [6, 4, 2, 1], [6, 0, 3, 5], [5, 6, 4, 4], [5, 0, 6, 3], [5, 0, 5, 3], [4, 2, 1, 6], [4, 2, 0, 6], [3, 6, 2, 0], [2, 1, 4, 3], [1, 5, 6, 4], [1, 5, 5, 4], [0, 1, 2, 6]]
VERIFIED 8 FC R 16 upper 48 exact False LP 48 universal 51 pair checks 45 dual sum 67931109 dual min 10000005
WITNESS [[0, 0, 0, 0], [6, 3, 2, 4], [6, 5, 7, 0], [6, 6, 3, 3], [0, 3, 4, 3], [0, 5, 1, 7], [0, 0, 2, 7], [0, 5, 3, 0], [0, 6, 5, 4], [6, 5, 5, 7], [6, 0, 6, 7], [6, 0, 4, 0], [0, 6, 6, 5], [6, 6, 0, 2], [6, 3, 1, 5], [0, 3, 7, 2]]
VERIFIED 8 random R 16 upper 43 exact False LP 43 universal 51 pair checks 45 dual sum 60683458 dual min 9999962
WITNESS [[0, 0, 0, 0], [4, 0, 3, 6], [6, 3, 7, 0], [0, 3, 6, 4], [6, 0, 1, 4], [3, 5, 0, 2], [7, 5, 0, 0], [3, 6, 6, 6], [1, 5, 2, 0], [2, 0, 1, 6], [5, 6, 7, 2], [5, 5, 1, 6], [4, 0, 0, 2], [1, 5, 1, 4], [7, 5, 3, 4], [7, 2, 7, 5]]
VERIFIED 9 FC R 27 upper 27 exact True LP 27 universal 66 pair checks 55 dual sum 32500000 dual min 10000000
WITNESS [[0, 0, 0, 0], [1, 6, 0, 7], [8, 0, 3, 6], [4, 0, 6, 3], [7, 0, 8, 4], [3, 6, 4, 3], [6, 0, 1, 2], [7, 6, 1, 6], [0, 3, 7, 7], [0, 6, 5, 5], [6, 3, 8, 6], [5, 3, 2, 3], [6, 6, 3, 4], [4, 6, 2, 8], [2, 0, 5, 7], [2, 3, 0, 5], [3, 3, 6, 8], [8, 6, 8, 2], [3, 0, 2, 1], [8, 3, 1, 4], [5, 6, 6, 1], [2, 6, 7, 0], [4, 3, 4, 1], [1, 0, 7, 5], [7, 3, 3, 2], [5, 0, 4, 8], [1, 3, 5, 0]]
ADDITIVE True
VERIFIED 9 random R 16 upper 55 exact False LP 55 universal 66 pair checks 55 dual sum 67723447 dual min 9999958
WITNESS [[0, 0, 0, 0], [8, 4, 4, 1], [7, 5, 5, 2], [0, 8, 3, 8], [1, 7, 0, 2], [1, 2, 2, 7], [2, 5, 0, 1], [5, 0, 4, 4], [6, 2, 7, 4], [8, 2, 1, 7], [6, 3, 2, 3], [5, 7, 7, 3], [0, 2, 8, 2], [4, 1, 5, 6], [4, 5, 6, 8], [7, 8, 0, 0]]
VERIFIED 11 FC R 16 upper 94 exact False LP 94 universal 102 pair checks 78 dual sum 93792235 dual min 9999944
WITNESS [[0, 0, 0, 0], [5, 0, 7, 0], [8, 7, 8, 0], [8, 7, 4, 10], [3, 3, 9, 2], [6, 1, 5, 1], [10, 7, 2, 0], [10, 4, 4, 0], [2, 3, 3, 0], [2, 6, 1, 0], [5, 3, 5, 0], [6, 9, 9, 0], [0, 6, 5, 3], [2, 6, 8, 4], [0, 9, 3, 4], [4, 6, 6, 0]]
STERN FC H normal [1, 0, 1, 2] H columns (0-based) [8, 9, 10, 12] t from balance [5, 6, 7, 8, 9, 10] t also from coplanarity [5] possible R sizes [65]
TRANSLATIONS outside K 0
AXES at least 5 eligible on every axis 0 best minimum -1
VERIFIED 11 random R 18 upper 85 exact False LP 85 universal 102 pair checks 78 dual sum 84353764 dual min 9999946
WITNESS [[0, 0, 0, 0], [5, 5, 1, 1], [0, 2, 3, 5], [2, 0, 9, 10], [5, 0, 10, 5], [0, 6, 9, 4], [4, 6, 9, 1], [7, 5, 5, 3], [7, 8, 8, 1], [9, 8, 9, 3], [2, 3, 10, 6], [6, 0, 9, 7], [9, 6, 6, 9], [5, 2, 9, 8], [1, 7, 5, 3], [5, 4, 3, 3], [5, 5, 7, 10], [10, 2, 0, 1]]
STERN random H normal [0, 1, 7, 0] H columns (0-based) [3, 6, 7, 8, 9] t from balance [5, 6, 7, 8, 9, 10] t also from coplanarity [] possible R sizes []
TRANSLATIONS outside K 0
AXES at least 5 eligible on every axis 0 best minimum -1
```
