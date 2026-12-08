# R3-TQ-ISOLIERT (J2) — Exklusive Projektionen und Geradenkapazität

**Status: Beweis zur Gegenlese für das lokale Lemma und zwei eingeschränkte quantitative Folgerungen; der allgemeine Ausschluss bleibt offen.** Für rein isolierte Konten folgt `d ≥ (8−o(1)) q^(q−2)`. Für isolierte Dreibein-Flächen exakter Größe `(q−1)/2`, gemischt mit beliebigen anderen Flächen, folgt eine Überschussanteilsschranke. Es fehlt die robuste Version für alle gemischten, nur fast isolierten Konten.

## 0. Rahmen und Lesebasis

**Status: Beweisgrundlage (dokumentierte Lesung).** `Justus42/covering-arrays-theory`, `main`, festgehalten bei Commit [`97e1266c026b56c856fe70963bebb60831ca0418`](https://github.com/Justus42/covering-arrays-theory/commit/97e1266c026b56c856fe70963bebb60831ca0418). Auftrag zunächst auf main gelesen, anschließend gegen den festen Commit abgeglichen. Nur Auftragsdatei und die genannten Dateien benutzt; bei Dateiabrufen wurde auch angrenzender Text derselben Dateien geliefert. Keine Literaturrecherche, keine Repo-Änderung. Ein Durchgang.

| Datei unter `docs/fernziel/` | Verwendeter Bereich | Blob-SHA |
|---|---|---|
| `AUFTRAG_R3_TQ_ISOLIERT.md` | vollständig | `f4965f96acdc49d633002270f20c3e8e8032e337` |
| `claude/R3_TQ_M3P_GEGENKONTO_FABLE.md` | §1, L0, L1, T, §7 | `98884e2d581842aca32cb9821905f985f1f690f9` |
| `claude/R3_TQ_ITERATION_FABLE.md` | Dreibein, N5 | `da66029ae1d03b3a0add084caa969194467debc6` |
| `katalog/KATALOG_BILLIG.md` | Vertreter, Merkmale, Grenzen | `1b6586efa9f09a97d27c27f4e5b56af51f806243` |
| `katalog/katalog_q5.csv` | alle vier Zeilen ohne Zweier/Pin | `8ed66e6e456eede427c650afc713f6ab0f102b64` |
| `R3_TQ_M3P_NEIN_CHATGPT.md` | H2 und dessen Voraussetzungen | `c648943528b32bf2e7187ace1766f3b1e08b93c7` |

Ich benutze M3P als flächentreue Größen- und Projektionsmengenkopplung mit lochfreien lokalen Zeugen. Es gelten L0/L1 der Lesebasis, insbesondere der globale Geradenindikator. Keine globale Punktkopplung wird vorausgesetzt. Die üblichen Summen der Überschüsse je Orientierung sind `d`. Die zusätzlichen Zählbedingungen von M3 werden nicht benötigt.

Notation: `n=q+2`, `B=q^q`, `J=binom(n,2)`. `F_ij(p)` bezeichnet die Fläche durch `p` mit freien Achsen `i,j`; `L_i(p)` die i-Gerade. `e(L)` bezeichnet Belegtheit, `τ(p)={i:e(L_i(p))=1}`, `t(p)=|τ(p)|`, `A={p:t(p)=n}`. `A` ist zunächst die aus den Geraden bestimmte Menge, nicht ein vorausgesetztes Array. `G_F=π_i(F)×π_j(F)`.

## 1. Teilfrage 1 — lokale Verallgemeinerung von N5

### I0. Präzisierung der Isolation

**Status: Beweis (Definition und ihre Folgen).** Eine Nichtsingleton-Fläche `F` mit freien Achsen `i,j` heißt hier exakt isoliert, wenn in jedem der `q` Schnitte `C` durch `F` jeder Zeugenpunkt `p∈S_C∩F` in **beiden** senkrechten Ebenen von `C` durch `p` liegt, die Singletons sind. Sind `i,j,k` die freien Achsen von `C`, sind das `F_ik(p)` und `F_jk(p)`.

Dies ist die wörtliche starke Lesart von „nur Singleton-Ebenen durch ihre Zeugenpunkte“. Eine einzige Singleton-Ebene pro Zeugenpunkt reicht zwar für L1-Echtheit, nicht für die folgende Exklusivität. Die Formulierung „fast ganz Typ 2“ allein reicht ebenfalls nicht. Bei exakter Isolation ergibt sich der Typ-2-Anteil von selbst.

### I1. Exakte Isolation macht die Fläche flächentreu auf Punktebene

**Status: Beweis.** Sei `F` exakt isoliert, `m_F=h≥2`. Dann:

1. `a_F=b_F=h`. Denn zwei Zeugenpunkte mit gleichem i-Wert oder gleichem j-Wert würden eine der vorgeschriebenen Singleton-Ebenen doppelt belegen. Jede lokale Punktmenge auf `F` ist also eine partielle Permutation.
2. Alle Zeugenpunkte auf `F` sind nach L1 echt. Ferner ist die Punktmenge `P_F=S_C∩F` unabhängig von `C`. Dazu nehme einen Zeugenpunkt `p` aus `C` und im anderen Schnitt `C'` den eindeutig bestimmten Zeugenpunkt `p'` mit demselben i-Wert. Beide liegen in der senkrechten Ebene mit freiem j und der neuen dritten Achse. Diese ist nach I0 durch `p'` ein Singleton. Da `p` echt ist, gehört er nach L0.2 zu diesem Singleton: `p=p'`.
3. Sei `p∈F` auf einer belegten j-Geraden. Diese enthält genau einen der Punkte `p₀∈P_F` (partielle Permutation). Für jede Achse `k∉{i,j}` ist `F_jk(p₀)` Singleton. Wäre für `p≠p₀` die k-Gerade belegt, so läge `p` in dessen Singleton-Gitter, im Widerspruch zu L0.2. Also hat `p` außer j höchstens noch i in `τ(p)`. Symmetrisch für belegte i-Geraden.

Folglich exakt:

- `p∈P_F` ⇒ `τ(p)=[n]`;
- `p∈G_F\P_F` ⇒ `τ(p)={i,j}`;
- `p∈F` auf genau einer der beiden belegten Geradenfamilien ⇒ `τ(p)` besteht nur aus dieser Richtung.

Insbesondere `A∩F=P_F` und der Typ-2-Anteil im Gitter ist `1−1/h`. Wichtig ist nicht nur die Reinheit im Gitter, sondern die **Exklusivität auf den außerhalb des Gitters liegenden Stücken der belegten Geraden**. Für Punkte von `F` außerhalb beider Familien macht I1 keine Aussage.

### I2. Disjunktheit beliebiger benachbarter Projektionen

**Status: Beweis.** Seien `F=F_ij` exakt isoliert und `H=F_ik` eine beliebige Nichtsingleton-Fläche, die mit `F` eine i-Gerade `L` gemeinsam hat (`j≠k`). Dann gilt

`e(L)=0` und `π_i(F)∩π_i(H)=∅`.                                           (I2)

**Beweis.** Wäre `L` belegt, läge der echte Punkt `p₀∈P_F` auf `L`. Dann wäre `H=F_ik(p₀)` eine der Singleton-Ebenen aus I0, Widerspruch. Somit ist `L` unbelegt. Für jeden i-Wert `a∈π_i(F)` liegt der entsprechende Punkt auf `L` auf einer belegten j-Geraden der Fläche `F`, aber nicht im Gitter von `F`. Nach I1 hat er genau die Richtung j. Wäre `a∈π_i(H)`, wäre auch seine k-Gerade belegt (Definition der Projektionsmenge), Widerspruch. ∎

Das benötigt für `H` keine Isolation, keine Größenidentität und kein gemeinsames Dreibein-Zentrum. Ist auch `H` exakt isoliert, dann sind die beiden disjunkten Projektionsmengen auf `L` jeweils **exklusiv** mit Typ 1 belegt. H2 wird nicht benutzt; es ist ein unabhängiges Hindernis für Pin-/Zweierarchitekturen.

**Status: Beweis (Verhältnis zu N5).** Für mehrere exakt isolierte Nichtsingleton-Flächen, die dieselbe Gerade teilen, sind die i-Projektionen paarweise disjunkt. Wenn drei solche Flächen Größe `h=(q−1)/2` haben, ist `3h>q` für `q>3`, also ist dies unmöglich. N5 folgt in der konkreten Zentrumsanordnung sogar aus dieser Disjunktheit. Ohne gemeinsame Gerade darf man dagegen nicht einfach alle Projektionen auf eine einzige Wertmenge buchen.

### I3. Kapazität einer gemeinsamen unbelegten Geraden

**Status: Beweis.** Seien `F,H` wie I2, beide exakt isoliert, mit Größen `h,h'`. Auf ihrer gemeinsamen unbelegten i-Geraden `L` belegen ihre Projektionen `h+h'` verschiedene Werte exklusiv mit Typ 1. Jede der übrigen `n−3=q−1` Richtungen `v∉{i,j,k}` hat eine nichtleere Projektion `π_i(F_iv(L))`, weil die betreffende Fläche lochfrei ist. Diese Werte müssen sämtlich im Rest

`R_L = [q]\(π_i(F)∪π_i(H))`, `s=|R_L|=q−h−h'`

liegen. Damit

`Σ_{p∈L, p_i∈R_L} t(p) ≥ q−1`.                                          (I3a)

Insbesondere `s≥1`. Sind auf diesem Rest alle Typen höchstens 2, folgt

`h+h' ≤ (q+1)/2`.                                                        (I3b)

Allgemeiner müssen bei Verletzung von (I3b) auf der Restmenge höhere Typen auftreten; es gilt

`Σ_{p∈L, p_i∈R_L} (t(p)−2)_+ ≥ max(0, 2(h+h')−q−1)`.                     (I3c)

Hier bedeutet `x_+=max(x,0)`. Der Schluss verwendet die `q−1` übrigen Achsen, also den Rahmen `n=q+2`, nicht nur die drei Achsen des gerade betrachteten Schnittes. Die Aussage ist nicht die Behauptung, dass alle Restpunkte Typ 2 seien: Genau dies ist die zusätzliche Annahme in I3b.

## 2. Quantitative Folgerungen und Grenze

### I4. Rein isolierte Konten: Leitkoeffizient mindestens 8

**Status: Beweis unter der ausdrücklich zusätzlichen Reinheitsannahme (R): Jede Nichtsingleton-Fläche des Kontos ist exakt isoliert.** Zweierflächen dürfen dabei vorkommen, sofern sie selbst I0 erfüllen; Pins erfüllen I0 nicht.

**(a) Typen und globale Bilanz.** Jeder Nicht-A-Punkt vom Typ mindestens 2 gehört nach L0 zu einem Nichtsingleton-Gitter. Nach I1 und (R) hat er genau Typ 2. Die außerhalb von A liegenden Gitterpunkte aller Nichtsingleton-Flächen sind daher disjunkt, und ihre Gesamtzahl ist

`W₂ = Σ_{F:m_F>1} h_F(h_F−1)`.                                          (1)

Alle Flächen haben `|A∩F|=m_F` (Singletons nach L0, andere nach I1). Je Orientierung sind es B Flächen mit Gesamtüberschuss d, also `|A|=B+d`. Die Inzidenzzählung aus Satz T liefert `Σ_p(t(p)−1)≥2qB`. Da außerhalb von A nur Typ 0,1,2 vorkommt, folgt

`W₂ ≥ 2qB−(q+1)(B+d) = (q−1)B−(q+1)d`.                                (2)

Typ-0-Punkte können die erforderliche Zahl W₂ nur erhöhen.

**(b) Drei Maxima in jedem Schnitt.** Sei `C` ein aktiver 3-Schnitt mit Überschuss `k_C=|S_C|−q>0`. In jeder der drei Ebenenklassen summiert sich `m_F−1` auf `k_C`. Sei `H_i` die größte Nichtsingleton-Größe in Klasse i (die Indizes 1,2,3 bezeichnen hier die Klassen, nicht die freien Achsen der Flächen). Die drei maximierenden Flächen sind paarweise benachbart: Je zwei senkrechte Ebenen in einem Koordinaten-3-Schnitt haben eine gemeinsame Gerade. Wegen (R) gilt I3b für jedes Paar, denn außerhalb von A sind alle Typen ≤2 und die gemeinsame Gerade ist unbelegt. Also

`H_i+H_j≤(q+1)/2` für `i≠j`, mithin `H_1+H_2+H_3≤3(q+1)/4`.

Für die Summe der quadratischen Beiträge im Schnitt folgt

`Σ_{F⊂C:m_F>1} h_F(h_F−1) ≤ k_C(H_1+H_2+H_3) ≤ 3(q+1)k_C/4`.            (3)

Für inaktive Schnitte gilt (3) mit beiden Seiten null.

**(c) Globalisierung.** Jede Fläche tritt in q Schnitten auf, und je Dreierorientierung ist die Summe der Schnittüberschüsse d. Da `3 binom(n,3)=qJ`, folgt aus (3)

`W₂ ≤ (q+1) J d /4`.                                                     (4)

Aus (2) und (4):

`d ≥ 4(q−1)B / ((q+1)(J+4))`,

also

`d/q^(q−2) ≥ 4q²(q−1)/((q+1)(J+4)) = 8−O(1/q)`.                       (I4)

Dies ist ein Gewinn über 4 für große q, sogar ohne eine gemeinsame Größe h aller isolierten Flächen. Bei q=9 liefert die reelle Schranke den Koeffizienten `1296/295≈4,39322`. Bei q=9 und ausschließlich Singletons und exakt isolierten Flächen der Größe ≥3 ist sogar jeder aktive Schnitt unmöglich, weil zwei seiner drei Maxima ≥3 wären und ihre Summe höchstens 5 sein müsste. Dies ist ein bedingter Ausschluss, keine Aussage über alle echten Arrays.

### I5. Exakter Dreibein-Endpunkt auch in gemischten Konten

**Status: Beweis (kein Reinheitszwang für die übrigen Flächen).** Sei q ungerade, `q≥7`, `h=(q−1)/2`. Sei `𝓛` die Gesamtheit exakt isolierter Flächen der Größe h; `N_L=|𝓛|`, `D_L=(h−1)N_L`, `D_O=Σ_{F∉𝓛}(m_F−1)`. Es gilt `D_L+D_O=Jd`. Dann

`D_L ≤ β_q D_O`,

`β_q = 1/2 + 6(q+2)(h−1)/(q binom(q−1,2)) = 1/2+O(1/q)`.              (I5)

Insbesondere kann der Anteil von `𝓛` am Gesamtüberschuss höchstens `1/3+O(1/q)` betragen. Dies schließt eine Dominanz der exakten Dreibein-Größe mit Singleton-Wänden aus, auch wenn neben ihr beliebige nichtisolierte Flächen zugelassen werden.

**Beweis.** Zähle Paare von Flächen aus `𝓛` verschiedener Orientierung im selben 3-Schnitt; nenne ihre Anzahl E. Ein solches Paar teilt eine unbelegte Gerade. Nach I2 sind die Projektionen disjunkt und belegen exklusiv `2h=q−1` Werte. Auf dem einzigen Restwert muss nach I3a der Punkt p alle `q−1` übrigen Richtungen tragen; die drei Richtungen i,j,k fehlen. Somit `t(p)=q−1`.

Jede betreffende Gerade gehört zu höchstens einem solchen Paar: Drei Flächen aus `𝓛` durch dieselbe Gerade hätten nach I2 disjunkte Projektionen der Gesamtgröße `3h>q`. Jedes Paar bestimmt zudem seinen 3-Schnitt eindeutig. Ein Restpunkt p kann höchstens drei verschiedene solche Geraden bezeugen, nämlich die Geraden seiner fehlenden Richtungen. Er liegt nach L0.3 in `binom(q−1,2)` Nichtsingleton-Gittern. Keines davon gehört zu `𝓛` (sogar keines ist exakt isoliert), denn I1 erlaubt auf solchen Gittern außerhalb A nur Typ 2.

Sei P die Menge aller dieser Restpunkte. Mit `a_F b_F≤(q+2)(m_F−1)` für Nichtsingletons (wie bei K1/K2, folgt auch aus `a,b≤min(m,q)`) folgt

`E ≤ 3|P| ≤ 3 Σ_{F∉𝓛,m_F>1} a_F b_F / binom(q−1,2) ≤ 3(q+2)D_O / binom(q−1,2)`.   (5)

Andererseits gibt es `q N_L` Inzidenzen `(F,C)` mit `F∈𝓛, F⊂C`. Sei U ihre Anzahl, für die keine Fläche aus `𝓛` in einer anderen Ebenenklasse des betreffenden Schnitts liegt. In jedem solchen Schnitt tragen die beiden anderen Klassen je einen Überschuss `k_C≥(h−1)` mal der Anzahl der betreffenden `𝓛`-Flächen. Global wird jede andere Fläche q-mal gezählt. Also `2(h−1)U≤qD_O`. Jede der verbleibenden `q N_L−U` Inzidenzen hat mindestens einen Partner anderer Orientierung; jedes Paar zählt zwei Enden. Folglich

`q N_L ≤ U+2E ≤ qD_O/(2(h−1)) + 6(q+2)D_O/binom(q−1,2)`.

Multiplikation mit `(h−1)/q` ergibt (I5). ∎

**Status: Beweis (zusätzliche Größenhypothese).** Sind alle Nichtsingleton-Flächen außerhalb von `𝓛` von Größe `o(q)` (einheitliche Schranke), dann trägt Satz T mit `U=∅` in dessen Notation sogar

`(q−1)B ≤ Σ_{F:m_F>1} a_F b_F ≤ (q/2+O(1))D_L + o(q)D_O ≤ (q/6+o(q))Jd`.

Dabei ist `h²/(h−1)=q/2+O(1)`; für die anderen Flächen gilt `ab≤(min(m,q)+2)(m−1)`. Also `d ≥ (12−o(1))q^(q−2)` in diesem eng umrissenen gemischten Endpunktfall. Ohne die Größenhypothese darf man aus I5 keine Konstante 12 folgern: Andere Flächen könnten selbst linear große Gitter haben. I5 zählt nur den **exakten** Endpunkt `h=(q−1)/2`, nicht das gesamte Intervall in seiner Nähe.

### I6. Teilfrage 2: Profilgrößen und tatsächliche Grenze

**Status: Beweis (Reichweite der Argumente).**

| Profilbereich / Annahme | Was folgt? |
|---|---|
| Zwei beliebige benachbarte Nichtsingletons, davon F exakt isoliert | I2: disjunkte gemeinsame Projektionen; keine Gleichheit der Größen nötig. |
| Zwei exakt isolierte Nachbarn, gleiche Größe h, keine höheren Typen auf der Restgeraden | `4h≤q+1`; bei Verletzung ausgeschlossen. |
| `h=3`, gleiche Größe, reine Isolation | Lokaler Paarfilter schließt für `q<11` aus; für `q≥11` liefert er keinen Ausschluss dieses h. |
| `h=4`, gleiche Größe, reine Isolation | Lokaler Paarfilter schließt für `q<15` aus; für `q≥15` nicht. |
| Gemischte Größen, aber reine Isolation aller Nichtsingletons | I4: globale Konstante `8−o(1)` unabhängig vom Profil. Einzelne Maxima dürfen größer als `(q+1)/4` sein, wenn die anderen kleiner sind. |
| `h=(q−1)/2`, q ungerade, beliebige Mischung | I5: exakte isolierte Endpunktflächen tragen höchstens `1/3+O(1/q)` des Überschusses. |
| Gleicher Endpunkt, Rest nur `o(q)`-Flächen | Bedingt `12−o(1)` als Leitkoeffizient. |
| Alle Nichtsingleton-Größen `o(q)` | Satz T allein liefert `d=ω(q^(q−2))`. |
| Nur schwere Flächen isoliert, leichtere nichtisoliert, oder nur fast isolierte schwere Flächen | I2 soweit die exakten Wände vorhanden sind; I4 nicht anwendbar, I5 nur am exakten Endpunkt. Kein allgemeiner Gewinn über 4 gezeigt. |

**Status: Beweis (konkrete lokale Grenze).** I3b folgt nicht aus der exakten Isolation zweier Flächen oder aus der Reinheit ihrer eigenen Gitter. Für q=9, n=11 gibt es eine echte lochfreie Menge mit zwei exakt isolierten Flächen der Größe 4 an derselben Geraden. Man erzwingt diese beiden Flächen samt allen Singleton-Wänden und nimmt alle nicht verbotenen Punkte des Würfels. Die explizite Konstruktion und exakte Lochfreiheitsprüfung stehen in §3. Die gemeinsame Gerade hat acht Typ-1-Punkte und einen Typ-8-Punkt. Das widerlegt die unbedingte Anwendung der Schranke `h+h'≤5`, aber ist kein billiges Gegenkonto. I5 ist mit diesem Beispiel vereinbar: Der Typ-8-Punkt belastet 28 Nichtsingleton-Gitter außerhalb der beiden isolierten Flächen.

**Status: Beweis (was der Ansatz nicht zeigt).** Für `h+h'=q−s` mit `s>1` fordert I3a nur eine Verteilung von mindestens `q−1` Richtungsinzidenzen auf s Werte. Insbesondere erzwingt es für `s` von linearer Größe nicht den Typ `q−1`. Die im Beweis von I5 entscheidende Ladungsbegrenzung auf drei fehlende Richtungen ist dann nicht verfügbar. Auch kann eine Fläche mit einem einzigen nichtisolierten Zeugen bereits die exklusive Projektionsregel für dessen Wert verlieren. Die vorliegende Rechnung liefert keinen überschussgewichteten Ersatz für diese Fälle. Die Katalogbeispiele (siehe unten) zeigen, dass „nur Singletons und schwere Flächen“ nicht dasselbe wie I0 ist.

**Status: Vermutung (fehlender Satz, nicht bewiesen).** In allen billigen M3P-Konten müsste eine robuste überschussgewichtete Geradenkapazität entweder die isolierten großen Profile in einer Menge von Schnitten positiver Überschussmasse auf wesentlich unter q/2 drücken oder die dadurch erzwungenen höheren Typen außerhalb ihrer Gitter mit hinreichend großem zusätzlichem Flächenüberschuss belasten. I4 und I5 sind zwei exakte Randfälle einer solchen Aussage, keine allgemeine Stabilitätstheorie.

## 3. Prüfpflicht — echte Mengen, Katalog, q=9

**Status: Beweis (endliche exakte Rechnungen, tatsächlich ausgeführt).** Keine weitere Quelldatei und kein Repo-Skript verwendet. Die folgenden Kontrollen wurden mit eigenem Python-Code durchgeführt:

- K2 in `[9]^4`: Koordinatensumme 0 modulo 9. Dichte Zufallsmenge in `[9]^4`: unabhängige Aufnahme mit Wahrscheinlichkeit 0,30, Seed `20261208`. Beide lochfrei, keine exakt isolierten Nichtsingleton-Flächen; das Lemma schließt sie daher nicht aus. Das ist für I2 ein Vakuumtest, kein Beleg für die Schärfe. In Dimension 4 gilt I2 allgemein, aber I3b in der angegebenen q-Form erst für n=q+2.
- Alle vier Katalogklassen q=5 ohne Zweier/Pin (nicht nur die beiden Minimierer) aus den CSV-Zeilen. Die jeweilige 3-dimensionale Zeugenmenge wird auf beide senkrechten Singleton-Wände je Zeugenpunkt geprüft. **Keine einzige der 14 schweren Flächen** erfüllt selbst diese lokale notwendige Bedingung von I0. Insbesondere sind bei den zwei `[3/3/3]^3`-Klassen die 6 von 9 lokal zweitypigen Gitterpunkte kein Nachweis der Isolation; es fehlen Singleton-Wände durch einzelne Zeugen. Die erste Klasse hat je schwerer Fläche nur 1,2,2 Zeugenpunkte mit beiden Wänden; die zweite je 2. Die lokale Typzahl zählt hier nur drei Achsen und ist kein globales τ-Zertifikat. Aus dem Katalog wird keine asymptotische Folgerung gezogen.
- Das echte Dreibein D9 in `[9]^3` hat drei exakt isolierte schwere Flächen mit h=4 und 12 von 16 zweitypigen Gitterpunkten je Fläche. Es erfüllt I2 lokal. Das ist kein Konto im Rahmen n=11, und I3b wird nicht fälschlich auf D9 angewandt.
- Nichtvakuose Kontrollen: zwei exakt isolierte Viererflächen in einer echten lochfreien Menge in `[9]^4` sowie in `[9]^11`. Letztere ist als Komplement einer endlichen Löschmenge dargestellt, nicht als explizite Liste von `9^11` Punkten. Jede vorgeschriebene Fläche behält genau die angegebenen Punkte. Jede durch eine Löschung berührte 2-Fläche wird gezählt; die übrigen sind voll. Eine Fläche ist genau dann leer, wenn alle 81 Punkte gelöscht wurden. Damit ist die Lochfreiheit exakt geprüft. Die 28 Paarflächen durch den Typ-8-Punkt werden ebenfalls direkt gezählt. Beide echten Mengen sind wegen ihrer Dichte keine Gegenbeispiele gegen die Überschussgrenzen unter den dort angegebenen Zusatzannahmen.

### Eigenständiger Reproduktionscode

```python
from itertools import product, combinations
from collections import defaultdict, Counter
from random import Random

def face(p, ij): return tuple(-1 if k in ij else x for k,x in enumerate(p))
def expand(f,q):
    inds=[i for i,x in enumerate(f) if x==-1]
    for vs in product(range(q),repeat=len(inds)):
        p=list(f)
        for i,v in zip(inds,vs):p[i]=v
        yield tuple(p)

def check_small(S,q,n,name):
    pairs=list(combinations(range(n),2)); D=defaultdict(set)
    for p in S:
        for ij in pairs:D[face(p,ij)].add(p)
    assert len(D)==len(pairs)*q**(n-2)
    def occupied(p,i):return any(tuple(v if k==i else x for k,x in enumerate(p)) in S for v in range(q))
    tau={p:{i for i in range(n) if occupied(p,i)} for p in product(range(q),repeat=n)}
    iso=[]; records=[]
    for f,P in D.items():
        if len(P)==1:continue
        i,j=[k for k,x in enumerate(f) if x==-1]
        a={p[i] for p in P}; b={p[j] for p in P}
        local_iso=all(len(D[face(p,(v,k))])==1 for p in P for v in (i,j) for k in range(n) if k not in (i,j))
        grid=[p for p in expand(f,q) if p[i] in a and p[j] in b]
        T=Counter(len(tau[p]) for p in grid)
        wall=sum(all(len(D[face(p,(v,k))])==1 for v in (i,j) for k in range(n) if k not in (i,j)) for p in P)
        records.append((len(P),len(a),len(b),local_iso,wall,tuple(sorted(T.items()))))
        if not local_iso:continue
        iso.append(f);assert len(P)==len(a)==len(b)
        for p in expand(f,q):
            if p in P:assert len(tau[p])==n
            elif p[i] in a and p[j] in b:assert tau[p]=={i,j}
            elif p[i] in a:assert tau[p]=={j}
            elif p[j] in b:assert tau[p]=={i}
        for k in range(n):
            if k in (i,j):continue
            for u,v in [(i,j),(j,i)]:
                for z in range(q):
                    L=list(f);L[u]=-1;L[v]=z;L=tuple(L)
                    H=list(L);H[k]=-1;H=tuple(H)
                    if len(D[H])>1:
                        assert not ({p[u] for p in D[H]} & {p[u] for p in P})
    print(name,'N',len(S),'faces',len(D),'non-singletons',len(records),'isolated',len(iso),'max off-A type',max((len(t) for t in tau.values() if len(t)<n),default=0))
    if n==3:print('   face records (m,a,b,I,wall-witnesses,types):',sorted(records))
    return iso

q=9;n=4;Q=range(q);points=list(product(Q,repeat=n))
check_small({p for p in points if sum(p)%q==0},q,n,'K2')
rng=Random(20261208);check_small({p for p in points if rng.random()<.30},q,n,'random')
for j,s in enumerate(['034.133.402.411.220.330.440','044.143.402.411.220.330.440','124.133.422.431.000.110.220.330.440','024.123.402.421.210.320.430.440'],1):
    check_small({tuple(map(int,p)) for p in s.split('.')},5,3,'catalog '+str(j))
D={(0,b,b) for b in range(1,5)}|{(a,0,a+4) for a in range(1,5)}|{(a,a,0) for a in range(5,9)}
check_small(D,9,3,'D9')

# Genuine (very dense) set in [q]^n, given by a finite complement.
# Force two heavy faces and all their transverse singleton planes.
def force_pair(q,n,h):
    pairs=list(combinations(range(n),2)); z=(0,)*n
    F=face(z,(0,1)); H=face(z,(0,2))
    P={tuple([a,a,0]+[0]*(n-3)) for a in range(1,h+1)}
    R={tuple([a,0,a-h]+[0]*(n-3)) for a in range(h+1,2*h+1)}
    req={F:P,H:R}
    for ij,W in [((0,1),P),((0,2),R)]:
        for p in W:
            for i in ij:
                for k in range(n):
                    if k in ij:continue
                    f=face(p,(i,k)); assert f not in req or req[f]=={p};req[f]={p}
    removed=set().union(*(set(expand(f,q))-W for f,W in req.items()))
    assert all(not(W&removed) for W in req.values())
    # Any face not touched by a deletion is full. A touched face is empty
    # iff all q^2 of its distinct points are removed.
    count=Counter(face(p,ij) for p in removed for ij in pairs)
    holes=sum(m==q*q for m in count.values())
    print('forced pair','q',q,'n',n,'h',h,'required faces',len(req),'removed',len(removed),'touched faces',len(count),'holes',holes)
    if holes: return
    def tau(p):return {i for i in range(n) if any(x not in removed for x in expand(face(p,(i,)),q))}
    L=face(z,(0,)); hist=Counter(len(tau(p)) for p in expand(L,q))
    assert all(len(tau(p))==1 for p in expand(L,q) if 1<=p[0]<=2*h)
    print('   shared line type histogram',sorted(hist.items()),'tau(0)',sorted(tau(z)))
    if n==q+2 and 2*h==q-1:
        assert z in removed and len(tau(z))==q-1
        m=[sum(x not in removed for x in expand(face(z,ij),q)) for ij in combinations(tau(z),2)]
        assert min(m)>1
        print('   endpoint charge at 0: pair grids',len(m),'face sizes',sorted(Counter(m).items()))
    if n==4:
        iso=check_small(set(product(range(q),repeat=n))-removed,q,n,'forced actual 4D'); assert F in iso and H in iso
force_pair(9,4,4)
force_pair(9,11,4)
# exact finite lower bound in units q^(q-2)
from fractions import Fraction
for q in (9,13,101):
    J=(q+2)*(q+1)//2
    c=Fraction(4*q*q*(q-1),(q+1)*(J+4))
    print('pure isolation bound','q',q,'c',c,'float',float(c),'uniform max h',(q+1)//4)
    h=(q-1)//2; beta=Fraction(1,2)+Fraction(6*(q+2)*(h-1),q*(q-1)*(q-2)//2)
    print('endpoint fraction upper bound',beta/(1+beta),float(beta/(1+beta)))
```

### Tatsächlicher Rohoutput

```text
K2 N 729 faces 486 non-singletons 486 isolated 0 max off-A type 0
random N 1990 faces 486 non-singletons 486 isolated 0 max off-A type 3
catalog 1 N 7 faces 15 non-singletons 3 isolated 0 max off-A type 2
   face records (m,a,b,I,wall-witnesses,types): [(3, 3, 3, False, 1, ((2, 6), (3, 3))), (3, 3, 3, False, 2, ((2, 6), (3, 3))), (3, 3, 3, False, 2, ((2, 6), (3, 3)))]
catalog 2 N 7 faces 15 non-singletons 3 isolated 0 max off-A type 2
   face records (m,a,b,I,wall-witnesses,types): [(3, 3, 3, False, 2, ((2, 6), (3, 3))), (3, 3, 3, False, 2, ((2, 6), (3, 3))), (3, 3, 3, False, 2, ((2, 6), (3, 3)))]
catalog 3 N 9 faces 15 non-singletons 5 isolated 0 max off-A type 2
   face records (m,a,b,I,wall-witnesses,types): [(3, 3, 3, False, 0, ((2, 4), (3, 5))), (3, 3, 3, False, 0, ((2, 4), (3, 5))), (3, 3, 3, False, 0, ((2, 4), (3, 5))), (3, 3, 3, False, 0, ((2, 4), (3, 5))), (5, 5, 5, False, 1, ((2, 16), (3, 9)))]
catalog 4 N 8 faces 15 non-singletons 3 isolated 0 max off-A type 2
   face records (m,a,b,I,wall-witnesses,types): [(4, 3, 4, False, 1, ((2, 7), (3, 5))), (4, 4, 3, False, 1, ((2, 7), (3, 5))), (4, 4, 4, False, 2, ((2, 11), (3, 5)))]
D9 N 12 faces 27 non-singletons 3 isolated 3 max off-A type 2
   face records (m,a,b,I,wall-witnesses,types): [(4, 4, 4, True, 4, ((2, 12), (3, 4))), (4, 4, 4, True, 4, ((2, 12), (3, 4))), (4, 4, 4, True, 4, ((2, 12), (3, 4)))]
forced pair q 9 n 4 h 4 required faces 34 removed 1601 touched faces 486 holes 0
   shared line type histogram [(1, 9)] tau(0) [3]
forced actual 4D N 4960 faces 486 non-singletons 454 isolated 2 max off-A type 2
forced pair q 9 n 11 h 4 required faces 146 removed 7873 touched faces 236463 holes 0
   shared line type histogram [(1, 8), (8, 1)] tau(0) [3, 4, 5, 6, 7, 8, 9, 10]
   endpoint charge at 0: pair grids 28 face sizes [(80, 28)]
pure isolation bound q 9 c 1296/295 float 4.393220338983051 uniform max h 2
endpoint fraction upper bound 9/16 0.5625
pure isolation bound q 13 c 4056/763 float 5.315858453473132 uniform max h 3
endpoint fraction upper bound 293/579 0.5060449050086355
pure isolation bound q 101 c 2040200/268107 float 7.609648386651598 uniform max h 25
endpoint fraction upper bound 93419/260069 0.35920851773952295
```

## 4. Abbruch und Übergabe

**Status: Beweis zur Gegenlese.** Der Auftrag hat mit I2 eine allgemeine lokale Disjunktheitsregel für exakt isolierte Flächen erhalten. I3 macht den zusätzlichen Geradenengpass explizit; I4 beweist die Konstante 8 für den reinen Fall, I5 kontrolliert den exakten Dreibein-Endpunkt im gemischten Fall. Gegenleseschwerpunkte: (i) die Projektionstreue beim Wechsel des dritten freien Index in I1.2, (ii) die exklusiven Typ-1-Stücke in I1.3/I2, (iii) die drei Maxima und die q-fache Inzidenzzählung in I4, (iv) die eindeutige Paar-Gerade und die Ladung über drei fehlende Richtungen in I5. Kein zweiter Durchgang; kein Anspruch auf einen allgemeinen M3P-Ausschluss oder einen neuen Status im Repo.

**Offen: Es fehlt eine überschussgewichtete robuste Geradenkapazität für gemischte Konten mit nur teilweise isolierten Zeugen und Profilgrößen zwischen der Schwelle `(q+1)/4` und dem exakten Endpunkt `(q−1)/2`; die allgemeine Konstante über 4 oder die Ordnungsverbesserung ist damit nicht bewiesen.**
