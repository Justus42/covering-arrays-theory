# R3-TQ-CLUSTERKONTEN (Auftrag I) — Ankercluster unter M3P

**Status: Beweis zur Gegenlese für F und eine allgemeine Clusterklasse mit expliziter Reichweite; kein Ausschluss sämtlicher Kodimensionen.**

**Ergebnis (Beweis).** F ist bereits an jedem einzelnen seiner vollen und kleinen Anker mit M3P unvereinbar. Das gilt unabhängig von der Wahl der dichten Profile und von der Lage von `D₂`. Für allgemeine isolierte Cluster mit `a` fixierten Sonderachsen und `h=q+2−a` gewöhnlichen Achsen reicht das ursprüngliche Größenargument für `a≤r+1` (`q=3r`), also für Kodimension `c=a+1≤r+2`. Eine exakte additive Charakterisierung des H2-Ankerarguments erweitert diese Reichweite erheblich: Sie gilt insbesondere für alle festen Kodimensionen bei großem q und sogar bis auf `O(log q)` gewöhnliche Achsen. H2 allein erfasst jedoch nicht die ganze Klasse. Es gibt eine präzise Grenze des Arguments pro `D₂`; für q=9 und 15 wird sie vollständig enumeriert. Keine neue globale Untergrenze für Covering Arrays wird beansprucht.

## 0. Rahmen und Lesebasis

**Status: Beweisgrundlage (dokumentierte Lesung).** Repo `Justus42/covering-arrays-theory`, Zweig `main`, festgehaltener Commit [`c9f657c20642d7536dc780ff45a800c5e3185a35`](https://github.com/Justus42/covering-arrays-theory/commit/c9f657c20642d7536dc780ff45a800c5e3185a35), Merge #282, 08.12.2026.

| Datei unter `docs/fernziel/` | Verwendeter Bereich | Blob-SHA |
|---|---|---|
| `AUFTRAG_R3_TQ_CLUSTERKONTEN.md` | vollständig | `512ba31355719195bf14e9e6b39e1dc9fea34606` |
| `R3_TQ_M3PLUS_KONSTANTE_CHATGPT.md` (F) | §2 | siehe festgehaltenen Commit |
| `R3_TQ_ITERATION_CHATGPT.md` (C) | §3 | `1fa9c6374c9f8c4d91458ff32d997108de9e0690` |
| `R3_TQ_PROJEKTION_CHATGPT.md` (G) | §§1, 3 | `9257cb127fc38cd552149c6885620fce92ef0d92` |
| `R3_TQ_M3P_NEIN_CHATGPT.md` (H-Nein) | §1, §4 als Muster der Prüfpflicht | siehe festgehaltenen Commit |

Die angegebenen Abschnittsbereiche sind die fachliche Lesebasis; der Dateiabruf lieferte teilweise auch angrenzenden Text derselben Dateien. Keine weiteren Repo-Dateien geöffnet, keine Literaturrecherche, keine Repo-Änderung. Ein Durchgang. M3P im Sinne G/H-Nein: auf jeder konkreten 2-Fläche sind Größe und beide konkreten Projektionsmengen in sämtlichen erweiternden 3-Schnitten gleich. Es wird keine globale Punktmenge vorausgesetzt. G §1 liefert den globalen Belegtheitsindikator einer konkreten Geraden; H2 ist das lokale Widerspruchslemma. Das folgende Zertifikat benutzt H2 mit genau seinen Voraussetzungen.

## 1. Teilfrage 1: F fällt — volle und kleine Anker

### I1. Isolation und Flächentypen

**Status: Beweis.** Schreibe `Q=Z/qZ`, `q=3r` mit r ungerade und `r≥3`, `n=q+2`. Die drei ursprünglichen Sonderachsen seien `z,w,z₀`. Der betrachtete F-Anker heiße b; auf diesen drei Achsen ist sein Wert jeweils b. Im kleinen Cluster kommt die Sonderachse e mit festem Wert 0 hinzu. Sei A die Menge aller Sonderachsen dieses Clusters und O ihr Komplement, `h=|O|`. Also:

| Cluster | a=|A| | h | Kodimension c | Größe |
|---|---:|---:|---:|---:|
| voll | 3 | q−1 | 4 | q^(q−2) |
| klein | 4 | q−2 | 5 | q^(q−3) |

Die Kodimension zählt die fixierten Koordinaten **und** die unabhängige Summengleichung `σ(p)=Σ_{k∈O}p_k=b`. Die Zahlen 9 und 60 der Cluster in F sind für das Lemma ohne Bedeutung.

Wir benutzen nur folgende Flächen der Tabelle F §2.2, relativ zum betrachteten Anker. Bei einer OA-Fläche sind die übrigen Sonderwerte auf ihren Ankerwerten; sie ist dann eine Zweierfläche, mit gewöhnlicher Projektion 2 und Sonderprojektion 1 genau dann, wenn `s=Σ` der fixierten gewöhnlichen Werte in `D₂=f⁻¹(2)` liegt. Sonst hat sie beide Projektionen der Größe 2. Eine AA-Fläche bei richtigen fixierten Sonderwerten hat Größe 2 genau dann, wenn die gewöhnliche Gesamtsumme b ist, sonst 1. Bei falschem fixiertem Sonderwert ist eine Fläche inaktiv und damit Singleton, **sofern** sie nicht einen anderen Cluster trifft.

Der letzte Vorbehalt ist für jede unten verwendete Fläche explizit erfüllt: Die ursprüngliche dritte Sonderachse z₀ ist stets fixiert auf b und wird nie freigegeben. Da sämtliche F-Anker verschiedene ursprüngliche Ankerwerte besitzen, kommt überhaupt kein anderer Cluster infrage. Im kleinen Cluster bleibt zusätzlich e auf 0 fixiert. Im vollen Cluster ist e gewöhnlich; auch wenn e als i oder j gewählt wird, bleibt z₀ fixiert. Damit sind sämtliche Singleton-Wände tatsächlich global in der gemischten F-Tabelle Singletons, nicht bloß relativ zu einem hypothetisch isolierten Cluster.

### I2. Zeugenpunkt mit verschiedenen gewöhnlichen Werten

**Status: Beweis.** Da q ungerade ist, ist `Σ_{u∈Q}u=0` in Q. Für den vollen Cluster verwende alle Werte außer `−b`. Für den kleinen verwende alle Werte außer zwei verschiedenen Werten u,v mit `u+v=−b`. Solche u,v existieren: Es gibt q geordnete Lösungen von `u+v=−b`, genau eine davon hat u=v, weil 2 invertierbar ist. In beiden Fällen sind die h gewöhnlichen Werte paarweise verschieden und ihre Summe ist b. Setze alle Sonderkoordinaten des Parameterpunkts p auf die Ankerwerte.

Die Werte `s_i(p)=b−p_i` für `i∈O` sind paarweise verschieden. Ihre Anzahl ist h. Da `|D₂|=r+1` und `|Q\D₂|=2r−1`, gibt es sowohl i mit `s_i(p)∉D₂` als auch j* mit `s_j*(p)∈D₂`: Es fehlen höchstens zwei Werte, während beide Mengen mehr als zwei Werte besitzen. Insbesondere `i≠j*`.

### I3. Vollständiges H2-Zertifikat

**Status: Beweis.** Setze `p_x=p[i:=x]` und `a_z=b` (H2 bezeichnet diesen Sonderwert mit a; hier bleibt a für die Anzahl Sonderachsen reserviert).

- **H2a (Ziel).** `F=F_iz(p)` ist aktiv OA. Weil `s_i(p)∉D₂`, hat sie `(m,|π_i|,|π_z|)=(2,2,2)`.
- **H2b (Transferwand).** Für jedes `c≠b` ist `F_ij*(p[z:=c])` inaktiv OO: z ist falsch fixiert, z₀ bleibt auf b. Also `m=1`.
- **H2c (reguläre x).** Für `x≠p_i` ist `σ(p_x)=b+x−p_i≠b`; somit ist `F_zw(p_x)` inaktiv AA und hat Größe 1. Für j in O außerhalb i gilt

      s_j(p_x)=σ(p_x)−p_j.

  Weil die festgehaltenen p_j paarweise verschieden sind, sind dies genau h−1 verschiedene Werte. Im vollen Cluster fehlen `q−(h−1)=2` Werte; im kleinen fehlen 3. Da `r+1≥4`, kann D₂ nicht vollständig in der Fehlmenge liegen. Wähle j mit `s_j(p_x)∈D₂`. Die Fläche `F_jz(p_x)` hat `m=2`, `|π_z|=1`. Für jedes `c≠b` hat `F_jw(p_x[z:=c])` Größe 1: OA mit falsch fixiertem z und unverändert fixiertem z₀. Damit erfüllt jedes `x≠p_i` sämtliche H2c-Forderungen.
- **H2d (Ausnahme).** Der einzige nichtreguläre Wert ist `x₀=p_i`; dort ist die AA-Fläche aktiv. Die bereits gewählte gemeinsame Richtung j* liefert `m(F_j*z(p))=2`, `|π_z|=1`, weil `s_j*(p)∈D₂`. Dieselbe Richtung wurde in H2b benutzt.

H2 ist folglich an jedem vollen und kleinen Anker anwendbar. In H2s Beweis muss die zweielementige gewöhnliche Projektion R entweder zwei reguläre Werte enthalten (Widerspruch durch die AA-Singletons) oder den Ausnahme-Wert und einen regulären Wert (Widerspruch durch den gemeinsamen j*-Pin und die Transferwand). Dies ist genau H2, nicht eine neue, ungeprüfte Übertragung von konkreten Punktlagen auf beliebige nichtleere Geraden. ∎

**Status: Beweis (Entscheidung Teil 1).** F fällt. Die tatsächliche F-Konstruktion verlangt genügend verschiedene Anker und hinreichend großes q (F §2); die Argumentation gilt schon lokal ab q=9. Es ist nicht erforderlich, dass alle 69 Anker im kleinen Testalphabet untergebracht werden. Da Teil 1 entschieden ist, ist Teil 2 nach der Abbruchregel zulässig.

## 2. Teilfrage 2: allgemeine Cluster-Konten

### I4. Definition und Isolation

**Status: Beweis (präzisierte Klassendefinition und Reichweite).** Ein C-artiges Cluster-Konto habe `n=q+2`, eine nichtleere Familie disjunkter Überschusscluster der Form

    M_α = {x : x_z = a_(α,z) für z∈A_α,
               Σ_{i∈O_α} x_i = b_α},
    O_α=[n]\A_α,  h_α=|O_α|≥1.

Dabei seien mindestens drei Sonderachsen vorhanden, wie bei C/F; der lokale Beweis benötigt davon nur zwei. Die Cluster dürfen unterschiedliche Sonderachsenmengen, Werte und Kodimensionen haben. Es gelte die Isolation aus C/F: Jeder konkrete 3-Schnitt trifft höchstens einen Cluster. Auf 2-Flächen gelte die C-Tabelle relativ zum eindeutig getroffenen Cluster: OO aktiv `(q+1,2r,2r)`; OA aktiv `(2,2,1)` in der Reihenfolge O,A bei `s∈D₂`, sonst `(2,2,2)`; AA aktiv `(2,2,2)` bei erfüllter Summengleichung; nicht getroffene Flächen `(1,1,1)`. Erlaubt ist eine eigene Funktion f je Cluster, solange `|D₂|=r+1`. Die Kodimension ist `c=a+1`, die Clustergröße `q^(h−1)`. Die Definition setzt weder konkrete lokale Profilgeometrien noch Momentwerte fest. Ein M3+-Konto dieser Klasse muss zusätzlich selbstverständlich alle übrigen M3+-Forderungen erfüllen; hier werden nur seine Flächen geprüft.

Die Isolation ist eine notwendige ausdrückliche Voraussetzung dieser Erweiterung der C/F-Bauart. Bloß disjunkte Cluster reichen dafür nicht; eine inaktive Fläche bezüglich eines Clusters könnte sonst durch einen anderen Cluster aktiv sein. Die C-artige Zuordnung einer Tabelle zu genau einem getroffenen Cluster wäre dann nicht automatisch wohldefiniert.

Für H2 an einem Cluster genügt sogar die folgende lokale Konsequenz der Isolation. Wähle zwei Sonderachsen z,w und gewöhnliche i,j (j≠i), alle übrigen Sonderwerte auf ihren jeweiligen Ankerwerten. Jede in I3 verwendete Fläche liegt in einem 3-Schnitt, der den betrachteten Cluster trifft:

- Die H2b-Wand `F_ij*(p[z:=c'])` liegt im i,j*,z-Schnitt, in dem die Summengleichung über eine freie gewöhnliche Koordinate lösbar ist.
- Die H2c-Wand `F_jw(p_x[z:=c'])` liegt im j,w,z-Schnitt, mit freier gewöhnlicher j-Koordinate.
- Die AA-Fläche `F_zw(p_x)` liegt im i,z,w-Schnitt, mit freier gewöhnlicher i-Koordinate.

In jedem der drei 3-Schnitte ist ein Clusterpunkt vorhanden (die freien Sonderkoordinaten erhalten ihre Ankerwerte, eine freie gewöhnliche Koordinate löst die Summe). Also kann kein anderer Cluster die jeweilige inaktive Fläche treffen. Ziel- und Pinflächen treffen den betrachteten Cluster direkt. Das beweist sämtliche Singleton-Aussagen unabhängig von gemeinsamen Ankerachsen oder davon, ob die fixierten Sonderwerte gleich b sind. Insbesondere darf eine andere Clusterart völlig andere Sonderachsen besitzen, sofern die Isolation gilt.

### I5. Exakte Reichweite des ursprünglichen Größenarguments

**Status: Beweis.** Schreibe `a=|A|`, `h=q+2−a`, `c=a+1`. Bei `3≤a≤r+1` ist `h≥2r+1`.

Es gibt einen gewöhnlichen Zeugenpunkt mit h verschiedenen Werten und Summe b. Dazu wähle eine Fehlmenge der Größe `m=q−h=a−2≤r−1` und Summe `−b`. Für ungerades m wähle `−b` und `(m−1)/2` disjunkte Paare `{u,−u}` aus den Nichtnullwerten, ohne den bereits gewählten Wert zu verwenden. Für gerades m wähle zunächst zwei verschiedene Werte mit Summe `−b` (existieren wie in I2) und danach `(m−2)/2` solche Paare disjunkt von ihnen. Es gibt `(q−1)/2` Nichtnull-Gegenpaare; im ungeraden Fall ist höchstens eines, im geraden höchstens zwei durch die Vorwahl verbraucht. Im genannten Bereich reichen die verbleibenden Paare. Das Komplement der Fehlmenge ist der gewünschte Wertevorrat.

An p fehlen unter den h Summenwerten s_i genau a−2 Werte. Da `a−2<min(r+1,2r−1)`, existieren i und j* wie in I2. Für x≠p_i fehlen unter den h−1 möglichen Pinparametern genau `a−1` Werte. Die reine Größenabschätzung lautet daher

    |D₂| > q−(h−1)   ⇔   r+1>a−1   ⇔   a≤r+1.          (I1)

In Verbindung mit I4 gilt I3 unverändert. Schon ein einziger Cluster in diesem Bereich schließt das ganze Konto aus. Das entspricht `c≤r+2` bzw. Clustergröße mindestens `q^(2r)`.

**Status: Beweis (erste scharfe Grenze der reinen Fehlmengenabschätzung).** Bei `a=r+2`, also `c=r+3` und `h=2r`, fehlen bei h−1 verschiedenen Pinparametern bereits r+1 Werte. Damit ist I1 nicht mehr wahr. Dies ist nicht nur eine ungeschickte Ungleichung, sondern der **universelle Schluss aus den Anzahlen** versagt exakt dort. Ein explizites Beispiel: Wähle `p_i=0`, die übrigen gewöhnlichen Werte `U={1,…,2r−1}`, `b=ΣU mod q`, und

    D₂=Q\{b+1−u : u∈U}.

Dann hat D₂ die richtige Größe r+1, `s_i(p)=b∉D₂` (weil 1∈U), und `s_j(p)∈D₂` für den j-Wert `2r−1` (weil 2r∉U). Der Wert x=1 ist aber nichtregulär: `s_j(p_1)=b+1−u` liegt für kein j in D₂. Zusätzlich ist der Summen-Ausnahmewert x=0 nichtregulär. H2d scheitert an diesem Zeugen trotz korrekter Ziel- und Ausnahme-Pinwahl. Die betreffende Clustergröße ist `q^(2r−1)`.

Wichtig: Das ist die erste Grenze des **bloßen Zählarguments mit einem vorgegebenen verschiedenen Zeugenpunkt**, kein Beweis, dass bei dieser Kodimension jede andere Zeugenwahl scheitert. Tatsächlich lässt sich die H2-Reichweite mit der folgenden genaueren Bedingung verbessern.

### I6. Exakte additive Charakterisierung der H2-Ankerwahl

**Status: Beweis.** Für eine gewöhnliche Zielrichtung i sei `k=h−1` und U die Liste der k fixierten gewöhnlichen Werte, jetzt auch mit Wiederholungen erlaubt. Setze `s=ΣU mod q`. Die Ziel-OA-Fläche hat beide Projektionen der Größe 2 genau dann, wenn `s∉D₂`. Auf der Parametergeraden durch diese Fläche ist der einzige Summenausnahmewert `x₀=b−s`. Für jeden x sind die möglichen Pinparameter in den anderen gewöhnlichen Richtungen gerade `s+x−u` mit u aus U. Es existiert also ein Pin genau dann, wenn `s+x∈D₂+supp(U)`. Da x alle q Werte durchläuft, lautet die **notwendige und hinreichende Bedingung für dieses H2-Ankerzertifikat**:

    D₂+supp(U)=Q,       ΣU ∉ D₂,       |U|=h−1.          (I2)

Notwendigkeit: H2d verlangt auch am Summenausnahmewert einen Pin, alle übrigen Werte müssen regulär sein. Also ist für jedes x eine gewöhnliche Pinrichtung erforderlich; das ist die erste Bedingung. H2a ist die zweite. Hinreichend: Wähle den Punkt mit gewöhnlichem i-Wert `x₀`, allen übrigen Werten U, sämtlichen Sonderwerten am Anker. Die Summe ist b, der Pin bei x₀ liefert j*, die erste Bedingung liefert Pins an jedem anderen x. I4 garantiert sämtliche Wände und I3 liefert H2. Paarweise verschiedene Werte sind dafür nicht notwendig. Die Bedingung ist unabhängig vom Ankerwert b.

Definiere nun für jedes D₂

    κ(D₂)=min{k≥1 : ∃ U∈Q^k mit D₂+supp(U)=Q und ΣU∉D₂},
    κ*(q)=max_{D⊆Q, |D|=r+1} κ(D).

Das Minimum existiert: mit einer Liste aller q Werte ist die Überdeckung vollständig, und ein weiterer beliebiger Wert kann die Summe außerhalb D₂ setzen. Durch Anfügen von Nullen bleibt (I2) erfüllt. Damit ist die erste Kodimension, bei der **dieses H2-Ankerargument nicht mehr für jede zulässige Funktion f garantiert ist**, exakt

    c_fail(q)=q+3−κ*(q).                                  (I3)

Denn `k=h−1=q+2−c`. Für einen konkreten Cluster mit gegebenem D₂ ist die entsprechende Grenze `q+3−κ(D₂)`. Das ist ein exaktes additives Kriterium, keine geschlossene Auswertung von κ* für allgemeines q. Die Prüfungen in §3 werten es für q=9 und q=15 aus.

**Status: Beweis (uniforme logarithmische Restdimension).** Eine Greedy-Überdeckung liefert eine weitere explizite ausreichende Reichweite. Schreibe `d₂=|D₂|=r+1`, `θ=1−d₂/q`. Für jede noch unbedeckte Menge W gilt

    (1/q) Σ_{u∈Q}|W∩(D₂+u)| = (d₂/q)|W|.

Es existiert also eine Verschiebung, die mindestens diesen Anteil von W bedeckt. Nach l Schritten sind höchstens `q θ^l` Werte unbedeckt. Für

    l = floor(log(q)/(-log θ)) + 1

ist dies echt kleiner als 1, mithin ist Q überdeckt. Ein einziger weiterer Listenwert kann die Summe außerhalb D₂ setzen; anschließend kann beliebig mit Nullen verlängert werden. Somit `κ*(q)≤l+1`. Insbesondere genügt `h≥l+2=O(log q)`, äquivalent `c≤q+1−l`. Zusammen mit I1 ist dies ein expliziter, f-unabhängiger Klassenausschluss bis auf nur logarithmisch viele gewöhnliche Achsen. Für kleine q können die exakte Enumeration oder I1 stärker sein.

### I7. Warum H2 nicht die ganze Klasse erfasst

**Status: Beweis (Argumentgrenze, kein M3P-Gegenkonto).** Für `h≤3` ist `k≤2`. Jede Liste U hat `|D₂+supp(U)|≤2(r+1)<3r=q` für r≥3. Also ist I2 unmöglich für **jedes** D₂. Bei einem isolierten einzelnen Cluster dieser Größe ist dies sogar ein Hindernis für jede denkbare H2-Rollenwahl:

- z muss eine Sonderachse sein, denn eine aktive Fläche besitzt auf einer gewöhnlichen Achse nie die für einen Pin benötigte Projektion der Größe 1; inaktive Flächen sind keine Zweierflächen.
- Wenn i ebenfalls Sonderachse wäre, so wäre bei jedem von ihrem Ankerwert verschiedenen x jede mögliche Pinfläche inaktiv (i ist in ihr fixiert, j ist nach H2 von i verschieden). Es gäbe mindestens q−1 nichtreguläre Werte, also kein H2d.
- Somit ist i gewöhnlich. Wenn w gewöhnlich wäre, wäre `F_zw(p_x)` für alle x aktiv OA, weil die übrigen Sonderwerte aufgrund der aktiven Zielfläche bereits richtig fixiert sind. Wieder gäbe es keine regulären Werte. Daher ist w eine zweite Sonderachse. Jeder Pin j muss gewöhnlich sein (AA hat beide Projektionen 2), und der einzige AA-Ausnahmewert ist x₀. Damit ist zwingend die Form (I2) erreicht.

Folglich gibt es in der C-Flächentabelle eines einzelnen Clusters mit `h≤3` überhaupt kein H2-Zertifikat. Dies entspricht `c≥q` bzw. Clustergröße höchstens `q²`. Das bedeutet nicht, dass die zugehörige Tabelle tatsächlich zu einem global zulässigen M3+- oder M3P-Konto vervollständigt werden kann. Insbesondere werden hier keine Anschlussmomente kleiner Cluster auf Positivität geprüft. Auch für eine Familie mehrerer solcher kleinen Cluster könnten andere interclusterbasierte Hindernisse bestehen.

**Status: Beweis (Abgrenzung des Klassenresultats).** Die kleinste Kodimension, an der die elementare Größenabdeckung versagt, ist exakt `r+3`. Die kleinste Kodimension, an der das verbesserte Ankerargument nicht für alle D₂ gilt, wird exakt durch (I3) charakterisiert, und liegt spätestens bei `c=q`. Eine geschlossene Formel für κ*(q) ist nicht hergeleitet; die generelle Klasse beliebiger Kodimension wird nicht vollständig ausgeschlossen. Für q=9,15 gibt die Enumeration die exakte Grenze des Ankerarguments, nicht nur der Fehlmengenschranke.

## 3. Prüfpflicht: eigener Code und tatsächlicher Rohoutput

**Status: Beweis (endliche Größen-Zertifikate).** Für beide q werden alle b im Alphabet und alle D₂ der richtigen Größe getestet, jeweils für den vollen und den kleinen Clustertyp. Weil q=9,15 nicht für die 69 Anker der tatsächlichen F-Konstruktion reichen, wird pro Testanker der gewünschte Typ und an allen anderen q−1 Ankern der jeweils andere Typ gesetzt. Alle geprüften Flächen fixieren die ursprüngliche dritte Sonderachse auf b, also kann die konkrete Mischung die Größen nicht beeinflussen. `face` berechnet die Tabelle direkt aus fixierten Sonderwerten, der Zahl freier gewöhnlicher Achsen und der Summengleichung, ohne hypothetische M3P-Punktmengen zu konstruieren. Bei OA wird der Summenparameter zurückgegeben; die tatsächliche Pin-Projektionsgröße folgt für jede D₂ aus seiner Mitgliedschaft. Die gewöhnliche Projektionsgröße ist 2. Die Codeprüfung kontrolliert H2a–d und alle möglichen Zweierprojektionen R. Sie enumeriert nicht einen ganzen q-dimensionalen Würfel; das wäre für das rein lokale Zertifikat unnötig.

```python
from itertools import combinations
from collections import Counter

def run(q, small):
    r=q//3; Q=range(q); n=q+2
    z,w,third,e=0,1,2,3
    A={z,w,third,e} if small else {z,w,third}
    O=tuple(i for i in range(n) if i not in A)
    h=len(O); cases=rows=paircases=0; facechecks=0
    for b in Q:
        # Full mixed test: one anchor of the target type, all other anchors
        # of the other type. The third original special axis is never free
        # in any tested face; this also proves independence of the mix.
        types={c: (small if c==b else not small) for c in Q}
        def face(p,free):
            nonlocal facechecks
            facechecks+=1
            free=set(free)
            c=p[third]; assert third not in free
            aa={0,1,2,3} if types[c] else {0,1,2}
            oo=set(range(n))-aa
            if any(p[k]!=(0 if k==e else c) for k in aa-free):
                return (1,None,None)
            s=sum(p[k] for k in oo-free)%q
            no=len(oo&free)
            if no==0 and s!=c:return (1,None,None)
            if no==2:return (q+1,None,None)
            if no==1:return (2,s,next(iter(aa&free)))
            return (2,None,None)
        miss=next(M for M in combinations(Q,q-h) if sum(M)%q==(-b)%q)
        p=[0]*n
        for k in (z,w,third):p[k]=b
        for k,v in zip(O,(v for v in Q if v not in miss)):p[k]=v
        assert sum(p[k] for k in O)%q==b
        assert len({p[k] for k in O})==h
        def change(p,k,v):
            a=p.copy();a[k]=v;return a
        # Precompute actual table queries; no local point sets assumed.
        data={}
        for i in O:
            target=face(p,(i,z)); assert target[0]==2 and target[2]==z
            walls={j:all(face(change(p,z,c),(i,j))[0]==1 for c in Q if c!=b)
                   for j in O if j!=i}
            assert all(walls.values())
            masks=[]
            for x in Q:
                px=change(p,i,x)
                singleton=face(px,(z,w))[0]==1
                assert singleton==(x!=p[i])
                candidates={}
                for j in O:
                    if j==i:continue
                    m,s,ax=face(px,(j,z)); assert m==2 and ax==z
                    assert all(face(change(px,z,c),(j,w))[0]==1 for c in Q if c!=b)
                    candidates[j]=s
                mask=sum(1<<s for s in set(candidates.values()))
                assert mask.bit_count()==h-1
                masks.append((singleton,mask,candidates))
            data[i]=(target[1],walls,masks)
        for D in combinations(Q,r+1):
            mask=sum(1<<d for d in D)
            i=next(i for i in O if not (mask>>data[i][0]&1))
            s,walls,tests=data[i]
            jstar=next(j for j,sj in tests[p[i]][2].items() if mask>>sj&1)
            assert walls[jstar]
            regular=[]
            for x,(singleton,sm,candidates) in enumerate(tests):
                pin=bool(sm&mask)
                assert pin
                regular.append(singleton and pin)
                if x!=p[i]:assert regular[-1];rows+=1
                else:assert not regular[-1] and mask>>candidates[jstar]&1
            assert regular.count(False)==1
            for u,v in combinations(Q,2):
                assert regular[u] and regular[v] or (regular[u] != regular[v])
                paircases+=1
            cases+=1
    print(f'q={q} type={"small" if small else "full"} h={h} anchors={q} D2_per_anchor={cases//q} certificates={cases} regular_rows={rows} pairs={paircases} table_queries={facechecks} failures=0')

for q in (9,15):
    for small in (False,True):run(q,small)

# First failure of the size-only covering estimate, a=r+2, h=2r.
for q in (9,15):
    r=q//3; U=set(range(1,2*r)); b=sum(U)%q
    D=set(range(q))-{(b+1-u)%q for u in U}
    assert len(D)==r+1 and b not in D
    assert (b-(2*r-1))%q in D
    assert not D.intersection((b+1-u)%q for u in U)
    bad=[x for x in range(q) if x==0 or not D.intersection((b+x-u)%q for u in U)]
    print(f'boundary q={q} a={r+2} h={2*r} b={b} D2={sorted(D)} nonregular={bad}')
```

Tatsächlicher Rohoutput:

```text
q=9 type=full h=8 anchors=9 D2_per_anchor=126 certificates=1134 regular_rows=9072 pairs=40824 table_queries=45576 failures=0
q=9 type=small h=7 anchors=9 D2_per_anchor=126 certificates=1134 regular_rows=9072 pairs=40824 table_queries=34272 failures=0
q=15 type=full h=14 anchors=15 D2_per_anchor=5005 certificates=75075 regular_rows=1051050 pairs=7882875 table_queries=655830 failures=0
q=15 type=small h=13 anchors=15 D2_per_anchor=5005 certificates=75075 regular_rows=1051050 pairs=7882875 table_queries=562380 failures=0
boundary q=9 a=5 h=6 b=6 D2=[0, 1, 7, 8] nonregular=[0, 1]
boundary q=15 a=7 h=10 b=0 D2=[1, 2, 3, 4, 5, 6] nonregular=[0, 1]
```

**Status: Beweis (zusätzliche endliche Auswertung von I2).** Der zweite Code enumeriert für jede D₂ alle möglichen Listen U als Multimengen (Reihenfolge irrelevant). `shifts[x]` ist die Bitmaske von `D₂+x`. Für jede Listenlänge werden alle Multimengen getestet, bis ein Zeuge gefunden wird; deshalb ist die zuerst erfolgreiche Länge minimal. Die Suchobergrenze 5 ist nur eine Rechengrenze: `assert good` bestätigt, dass für alle Fälle innerhalb dieser Grenze tatsächlich ein Zeuge gefunden wurde. Es wird nicht angenommen, dass dieselbe Grenze für allgemeines q gilt.

```python
from itertools import combinations, combinations_with_replacement
from collections import Counter
# For q=9,15 use exact cover + sum criterion. Enumerate multisets up to
# length 5; stop at first successful length for each D2.
for q in (9,15):
    r=q//3; full=(1<<q)-1
    us={k:[(u,sum(u)%q) for u in combinations_with_replacement(range(q),k)] for k in range(1,6)}
    counts=Counter();examples={}
    for d in combinations(range(q),r+1):
        mask=sum(1<<x for x in d)
        shifts=[((mask<<x)|(mask>>(q-x)))&full for x in range(q)]
        for k, choices in us.items():
            good=False
            for u,s in choices:
                if mask>>s&1:continue
                cover=0
                for x in u:cover|=shifts[x]
                if cover==full:
                    good=True;break
            if good:break
        assert good
        counts[k]+=1;examples.setdefault(k,d)
    k=max(counts)
    print(f'q={q} exact anchored H2 minimal k counts={dict(sorted(counts.items()))} worst k={k} example D2={examples[k]} first failing codim={q+3-k}')
```

Tatsächlicher Rohoutput:

```text
q=9 exact anchored H2 minimal k counts={3: 120, 4: 6} worst k=4 example D2=(0, 1, 3, 6) first failing codim=8
q=15 exact anchored H2 minimal k counts={3: 1755, 4: 3250} worst k=4 example D2=(0, 1, 2, 3, 5, 6) first failing codim=14
```

**Status: Beweis (Auswertung).** Die insgesamt 152418 F-Größen-Zertifikate (`2·1134+2·75075`) sind sämtlich positiv. Bei q=9 und 15 gilt exakt `κ*(q)=4`, also genügt in diesen beiden Alphabeten `h≥5` für jede D₂. Die erste Kodimension, in der mindestens eine D₂-Wahl das H2-Ankerargument verhindert, ist c=8 bzw. c=14 (`h=4`). Damit liegt die tatsächliche Grenze dieses Ankerarguments dort deutlich jenseits der bloßen Fehlmengenabschätzung. Für beide q gibt es auch bei h=4 viele D₂, die noch durch H2 ausgeschlossen werden. Keine der Rechnungen behauptet die Existenz eines M3P-Gegenkontos oder liefert eine neue Untergrenze für echte Covering Arrays.

## 4. Abbruch und Übergabe

**Status: Beweis zur Gegenlese.** Teil 1 ist vollständig entschieden. Gegenleseschwerpunkte: (i) die ursprünglich dritte Sonderachse bleibt bei jedem F-Test fixiert, (ii) die zusätzliche e-Achse beim kleinen Cluster bleibt auf 0, (iii) H2 verlangt am einzigen Summenausnahmewert den Pin in derselben Richtung j* wie die Transferwand, (iv) für allgemeine Cluster ersetzt die 3-Schnitt-Isolation die gemeinsame dritte Ankerachse, (v) die notwendige Bedingung in I2 betrifft die hier behandelte Ankerkonstellation, nicht alle möglichen interclusterbasierten Widersprüche. Teil 2 ist nach einem Durchgang mit der exakten additiven Ankerbedingung und den bewiesenen uniformen Reichweiten abgeschlossen. Kein Angriff auf andere Aufträge, keine Repo-Änderung.

**Offen (Vermutung, nicht bewiesen):** ein Ausschluss der verbleibenden Cluster-Konten beliebig großer Kodimension, insbesondere durch einen anderen lokalen Widerspruch als H2 oder durch die globalen M3-Momentforderungen; ebenso die allgemeine geschlossene Auswertung von κ*(q). Ein Versagen von H2 ist ausdrücklich kein Gegenkonto zu M3P.

**F fällt: ja; Klasse fällt: bis zur garantierten Reichweite `h−1≥κ*(q)` (insbesondere `c≤r+2` oder `c≤q+1−l` aus I6; bei q=9,15 bis c=q−2), darüber nicht allgemein entschieden.**
