# R3-TQ-M3P-JA (H-Ja) — Zwei Architekturversuche für M3P

**Status: Beweis zur Gegenlese (zwei bedingte Ausschlüsse); allgemeine Existenzfrage offen.**

**Ergebnis (Beweis):** Eine verbreiterte Sonderachsenbox mit gemeinsamer dichter OO-Projektionsregel scheitert bereits im aktiven OOA-Schnitt. Eine reine Summenregel auf allen Achsen kann unter M3P keine seltenen dichten Flächen erzeugen: Ihre Projektionsgrößen sind je Orientierung konstant. Bei kleinem Überschuss bleiben nur Singletons, die in dieser Architektur keinen lochfreien Dreierschnitt zulassen. Damit ist kein M3P-Gegenkonto gefunden. Beide Ausschlüsse sind architekturbedingt.

## 0. Rahmen und Lesebasis

**Status: Beweis (dokumentierter Lesestand).** Repo `Justus42/covering-arrays-theory`, Zweig `main`, Commit [`a1184bddb4a99a69b4b3f232212ad3e2ba55b02f`](https://github.com/Justus42/covering-arrays-theory/commit/a1184bddb4a99a69b4b3f232212ad3e2ba55b02f), 08.12.2026. Auftrag `docs/fernziel/AUFTRAG_R3_TQ_M3P_JA.md` (Blob `9911a47a59a2ef8b66e075da1ae19433034effac`). Verwendete Lesebasis unter `docs/fernziel/`:

- `R3_TQ_PROJEKTION_CHATGPT.md`: §1, §2.2, §3 (G; Blob `9257cb127fc38cd552149c6885620fce92ef0d92`);
- `R3_TQ_PROJEKTION_ABNAHME_CLAUDE.md`: Urteil;
- `R3_TQ_ITERATION_CHATGPT.md`: §§2–4 (C; Blob `1fa9c6374c9f8c4d91458ff32d997108de9e0690`);
- `claude/R3_TQ_ITERATION_FABLE.md`: N5 (Blob `da66029ae1d03b3a0add084caa969194467debc6`).

Keine weitere Repo-Datei geöffnet, keine Literaturrecherche und keine Repo-Änderung. Die Dateiaufrufe lieferten auch angrenzenden Text; für die Argumente werden nur die angegebenen Stellen benutzt. Ein Durchgang mit zwei Bauplänen. Teilfrage 2 wird entsprechend dem Auftrag nicht ausgeführt, weil Teilfrage 1 für beide Pläne scheitert.

**Status: Beweis (Notation).** q=3r, r≥3 ungerade, n=q+2, h=q−1, B=q^q, Alphabet Z/qZ. Lochfrei heißt: Jede Koordinatenebene eines lokalen 3-Schnitts enthält mindestens einen Punkt. Nach G §1 ist unter M3P der Indikator e(L) einer belegten konkreten Koordinatengeraden unabhängig von der Wahl des Schnitts durch L. Projektionen und ihre Größen sind auseinanderzuhalten. Die Überschusshilfsmenge M dient nur den Flächenzahlen m_F=1+|M∩F|; sie ist keine tatsächliche Array-Punktmenge.

## 1. Bauplan I — Sonderachsenbox statt dünner Diagonalanker

### 1.1 Architektur und Flächentabelle

**Status: Skizze (Bauplan); Beweis für die Größenbudgets.** Ersetze den einzelnen C-Anker durch eine Box K³ der drei Sonderachsen, K={0,1}, also b=|K|=2. Allgemein kann b eine feste Zahl ≥2 sein. Definiere

    M = { (x,z) : z∈K³, Σ_{i∈O} x_i=0 mod q }.

Dann |M|=b³q^(q−2). Der gewünschte Größenmaßstab wäre somit erreichbar, wenn es passende lokale Punktmengen gäbe. Die Aktivitäts- und Größentabelle folgt unmittelbar aus M:

| freie Achsen der Fläche | Aktivitätsbedingung | m_F aktiv | Projektionsregel |
|---|---|---:|---|
| OO | alle drei fixierten Sonderwerte in K | q+1 | auf beiden Achsen Q(s)={u:s+u ≠ 0 mod 3}; s Summe fixierter gewöhnlicher Werte |
| OA | beide anderen Sonderwerte in K | b+1 | Sonderprojektion ∩ K = K bei s≠0 mod 3, sonst leer; s Summe fixierter gewöhnlicher Werte; restliche Werte aus Referenz-OAA (unten) |
| AA | dritter Sonderwert in K und gewöhnliche Summe 0 | b²+1 | Projektionen aus Referenz-AAA (unten) |
| inaktiv | sonst | 1 | konkrete Singleton-Projektionen aus Referenzschnitt (unten) |

Die Regel für den Schnitt mit K in der OA-Sonderprojektion ist erzwungen: Ein Sonderwert c∈K gehört genau dann dazu, wenn die gewöhnliche Gerade bei c nichtleer ist. Diese Gerade liegt in einer aktiven OO-Fläche, deren Projektion Q die Nichtleerheit nach G §1 bestimmt; die Summe außerhalb der gewöhnlichen freien Achse ist s. Für alle c∈K ist sie dieselbe. Diese Schlussfolgerung ist unabhängig von der lokalen Punktlage.

**Status: Skizze (vollständige diagnostische Projektionsvorschrift für b=2).** Für die noch nicht festgelegten Mengen verwenden wir eine deterministische Referenzerweiterung der konkreten Fläche: OO inaktiv → OOO mit kleinster weiterer gewöhnlicher Achse; OA → OAA mit kleinster weiterer Sonderachse; AA → AAA. Die Projektionen sind die konkreten Mengen der in §1.3 angegebenen lokalen Punktlisten in dieser Referenzerweiterung; aktive OO-Flächen behalten immer Q. Damit ist jede vorgeschlagene Projektionsmenge an jeder konkreten Fläche definiert. Diese Wahl ist lediglich ein prüfbarer Vervollständigungsversuch, keine Existenzannahme. Die unten bewiesene Obstruktion ist von dieser Wahl unabhängig. Die Referenzregel macht insbesondere keine globale Punktkonsistenz geltend.

### 1.2 Unabhängiger Ausschluss des Bauplans

**Status: Beweis.** Betrachte einen aktiven OOA-Schnitt (beide fixierten Sonderwerte in K). Für jeden der b freien Sonderwerte in K steht eine dichte OO-Ebene mit q+1 Punkten und auf beiden gewöhnlichen Achsen derselben Projektion Q(s), wobei s die festgehaltene gewöhnliche Summe des Schnitts ist. Die q−b übrigen OO-Ebenen sind Singletons.

Für jeden gewöhnlichen Wert u∉Q(s) gibt es in keiner der b dichten Ebenen einen Punkt mit diesem u. Andererseits ist die OA-Ebene bei u aktiv und muss b+1 Punkte besitzen. Die r=q/3 verschiedenen ausgeschlossenen u benötigen deshalb insgesamt r(b+1) Punkte in den q−b Singleton-Ebenen. Notwendig wäre

    r(b+1) ≤ q−b = 3r−b.

Das ist für jedes b≥2 falsch: r(b−2)+b>0. Schon für b=2 fehlen mindestens zwei Punkte. Die Ungleichung benutzt nur eine gewöhnliche Ebenenklasse, also kann weder eine andere OA- oder AA-Projektion noch eine andere Verteilung innerhalb der dichten Ebenen die Box mit gemeinsamer Q-Regel retten.

**Status: Beweis (Reichweite).** Das ist nicht G3: Die OA-Flächen haben mindestens drei Punkte und benachbarte OO-Flächen innerhalb der Box sind nicht Singleton. Schritt I von G3 mit einer Zweierfläche neben ausschließlich Singleton-Nachbarflächen ist nicht anwendbar. Auch die spezielle Dreibein-Architektur N5 mit drei paarweise komplementären schweren Projektionen liegt nicht vor. Das neue Hindernis ist eine Kapazitätsbilanz im einzigen OOA-Schnitt, ohne Fortpflanzung. Unterschiedlich verschobene oder sonst sonderwertabhängige OO-Projektionen sind vom Beweis **nicht** erfasst; sie werden wegen der Abbruchregel nicht als dritter Plan begonnen.

### 1.3 Lokale Teilzeugen und Diagnose für b=2

**Status: Beweis für die ausdrücklich angegebenen lokalen Bedingungen.** Alle folgenden Mengen sind echte lokale Punktlisten in Achsenreihenfolge O vor A. Sie sind nicht als global gekoppelte Familie behauptet. Die diagnostische Referenzregel aus §1.1 verwendet genau diese Mengen.

- OOO aktiv: G §2.2, äußere Tripel alle Permutationen von (0,1,1) und (0,2,2); innere Menge T aus den zwei lateinischen Teilflächen. Bei fixierter äußerer gewöhnlicher Summe s und x_i=3b_i+a_i setze c_i=a_i+2s mod 3. Jede Ebene hat q+1 Punkte, beide Projektionen Q(s+u) bei fixiertem Wert u. Die sechs äußeren Tripel liefern pro Ebenenwert zwei Blöcke; in jedem Block hat T pro fixierter Koordinate (3r+1)/2 Punkte und volle Paarprojektionen. Alle verlangten aktiven OO-Projektionen stimmen.
- OOA aktiv: **kein Zeuge** nach §1.2. Zur Prüfung wird eine lochfreie Diagnosemenge mit zwei dichten OO-Ebenen H₀,H₁ und q−2 Singleton-Ebenen gebaut. H₀,H₁ sind umbenannte Ebenen von G §2.2 mit gemeinsamer Projektion Q(s); auf jeder Seite liegen ihre r+1 Grad-2-Werte auf den ersten bzw. letzten r+1 Werten von Q(s). Dadurch überschneiden sich die Grad-2-Mengen in genau zwei Werten. Die q−2 Singleton-Punkte werden auf die ausgeschlossenen r gewöhnlichen Werte (je drei bis auf den letzten, der einen erhält) diagonal verteilt. Jede gewöhnliche Ebenenklasse hat zwei zu große Ebenen (4 statt 3 Punkte) und eine zu kleine (1 statt 3). Alle OO-Projektionen und die geforderten OA-Schnittmengen mit K stimmen, aber sechs OA-Flächenzahlen sind falsch. Die Diagnose ist absichtlich kein gültiger lokaler Zeuge.
- OAA aktiv: Sei t=−s mod q. Für s≠0 mod 3 belege bei gewöhnlichem Wert t die vier Paare K² und (2,2); zusätzlich (b₀,0,0),(c₀,1,1) mit b₀,c₀ verschieden von t und voneinander; die übrigen gewöhnlichen Werte werden bijektiv den diagonalen Sonderpaaren (j,j), j=3,…,q−1, zugeordnet. Jede aktive OA-Ebene hat drei Punkte und ihre Sonderprojektion enthält beide Werte aus K; die AA-Ebene bei t hat fünf Punkte. Für s=0 mod 3 verwende die zwölf Sonderpaare (a,j),(j,a), a=0,1, j=2+3a,…,4+3a, sowie (j,j), j=8,…,q−1. Weise den ersten fünf Paaren t und den verbleibenden Paaren bijektiv die anderen q−1 gewöhnlichen Werte zu. Dann besitzen die beiden aktiven OA-Ebenen jeder Klasse je drei Punkte, ihre Sonderprojektion meidet K, die übrigen sind Singleton; AA bei t hat fünf Punkte, sonst einen. In beiden Fällen ist die Menge lochfrei. Es ist nicht gezeigt, dass ihre AA-Projektionen mit AAA kompatibel sind.
- AAA aktiv: K³ vereinigt mit {(j,j+1,j+2):j∈Z/qZ}, Addition mod q. Die Mengen sind disjunkt; jeder Wert jeder Achse kommt im zweiten Teil genau einmal vor. Daher haben die Ebenen bei 0 und 1 je fünf Punkte, alle anderen einen. Lochfrei. Diese Liste definiert die AA-Referenzprojektionen bei aktiver AAA.
- Jeder inaktive Schnitt: lokale Diagonale {(u,u,u):u∈Z/qZ}, alle Flächen Singleton, lochfrei. Ihre exakte globale Kopplung wird nicht behauptet und ist für die gewählte Referenzvervollständigung im Test tatsächlich verletzt.

**Status: Beweis (Teilfazit).** OOO, OAA, AAA und inaktive Schnitte passen einzeln zu den Größenbudgets und den jeweils verlangten dichten OO-/OA-Ankerbedingungen. Bei der diagnostischen vollständigen Referenzregel passen nicht alle konkreten Projektionen dieser Teiltypen; §3 weist dies ausdrücklich aus. OOA aktiv passt nicht einmal zu den Größenbudgets in Verbindung mit der gemeinsamen Q-Regel. Eine vollständige M3P-Flächentabelle mit gültigen Zeugen kann es für diesen Bauplan nicht geben.

## 2. Bauplan II — reine Summenregel auf allen Achsen, ohne Sonderachsen

### 2.1 Summenabhängigkeit und notwendige Form

**Status: Skizze (Bauplan).** Versuche eine seltene Aktivierung über die Summe s aller fixierten Werte einer 2-Fläche, unabhängig von deren einzelnen Koordinatenwerten. Erlaube sogar unterschiedliche Regeln P_{i|j}(s) für die Projektion auf i in der Fläche mit freien Achsen i,j. Der beabsichtigte Spezialfall ist: s=0 → Q(0), sonst Singleton {−s}; so soll der dichte G-Zeuge nur selten benötigt werden. Die Analyse lässt die Aktivierungsmenge, die Singleton-Werte und die Projektionsmengen frei, solange sie nur von dieser einen Summe und den Achsenrollen abhängen. Flächenzahlen können vorerst beliebig sein.

**Status: Beweis (Translationslemma).** Angenommen, diese Regeln sind M3P-konsistent. Fixiere die Richtung j und die Summe S der Werte außerhalb j. Für einen Partner i und einen Wert u der Koordinate i ist die Nichtleerheit der j-Geraden nach G §1 genau

    g_{i|j}(S,u) = 1_{u∈P_{i|j}(S−u)}.

Für zwei verschiedene Partner i,k≠j und beliebige u,v lassen sich beide Werte gleichzeitig mit der vorgegebenen Summe S realisieren: Mindestens eine weitere Koordinate außerhalb i,k,j kann zum Ausgleich benutzt werden. Daher muss g_{i|j}(S,u)=g_{k|j}(S,v) für alle u,v gelten. Insbesondere ist der Indikator nur von S und j abhängig. Sei D_j die Menge der S mit Indikator 1. Dann zwingend

    P_{i|j}(s)=D_j−s  (für alle i≠j und s).

Damit ist die Größe der Projektion auf i in der Fläche i,j konstant gleich |D_j|. Umgekehrt sind solche Regeln für den Geradenindikator konsistent; das garantiert noch keine lokalen Punktmengen. Der Beweis setzt weder eine dichte Bauart noch eine angenommene konkrete Punktkopplung voraus.

### 2.2 Flächentabelle und lokale Hindernisse

**Status: Beweis.** Für alle freien Achsen i,j lautet somit die notwendige Tabelle:

| Projektion auf i | Projektion auf j | notwendige Flächenzahl |
|---|---|---|
| D_j−s | D_i−s | m_F≥max(|D_i|,|D_j|) |

Falls eines der D_j leer ist, gibt es leere Flächen. Falls eines mindestens zwei Elemente hat, haben für jede i≠j sämtliche B=q^(n−2) Flächen der Orientierung i,j mindestens zwei Punkte. Somit d≥B und d/q^(q−2)≥q², unbeschränkt. Das ist nur ein notwendiges Flächenbudget, kein Aufbau eines Kontos gemäß Teilfrage 2.

Für d=O(q^(q−2)) entlang unbeschränkt großer q müssten daher alle D_i Singletons {c_i} sein. Im lokalen Schnitt mit freien Achsen i,j,k und festgehaltener Summe s muss jeder Punkt (x,y,z) die drei Gleichungen

    y+z=c_i−s,   x+z=c_j−s,   x+y=c_k−s

mod q erfüllen: Dies sind gerade die Bedingungen für die drei Geraden durch den Punkt. Da 2 modulo q invertierbar ist, gibt es genau eine Lösung (Addition und Subtraktion der Gleichungen bestimmt jede Koordinate). Eine höchstens einelementige Punktmenge ist nicht lochfrei für q>1. Also gibt es selbst in diesem verbleibenden Fall keinen lokalen Zeugen. Es reicht nicht, die Projektionsmengen abstrakt über die Geraden konsistent zu definieren.

**Status: Beweis (Kontrollzeugen und konkrete seltene Schaltung).** Für D_i={u:u≠0 mod 3} auf allen Achsen stimmen die Projektionen überall mit Q(s) überein. G §2.2 liefert für jeden Dreierschnitt und jeden s einen lochfreien Zeugen mit m_F=q+1. Das ist ein vollständiger lokaler Projektionsplan, aber seine Flächenzahlen kosten d=qB und damit d/q^(q−2)=q³. Die Variante D_i={0} ergibt den oben beschriebenen einzigen maximal zulässigen Punkt (−s/2,−s/2,−s/2); 3(q−1) Ebenen bleiben ohne Punkt. Die beabsichtigte seltene Schaltung mit P(0)=Q(0) und P(s)={−s} sonst verletzt schon das Translationslemma, weil die Größe variiert. Der Code prüft zusätzlich für jedes s die maximal zulässige lokale Punktmenge, indem er sämtliche sechs Projektionsbedingungen schneidet; diese maximale Menge realisiert in q=9,15 niemals alle Projektionen. Ein Teil davon kann die fehlenden Projektionen nicht ergänzen.

**Status: Beweis (Abgrenzung).** G3 hat hier keine Sonderachsen, an denen es ansetzen könnte. Die voll dichte und die vollständig singletonartige Summenfamilie haben keine Dreibein-Architektur von N5. Bei der seltenen Schaltung können zusätzlich lokale Komplementhindernisse auftreten; der Translationswiderspruch benötigt N5 nicht. Der Ausschluss betrifft ausschließlich Ein-Summen-Regeln, nicht Regeln mit mehreren Summen, individueller Koordinatenabhängigkeit oder anders definierten Aktivitätsmengen. Kein allgemeines Nein zu M3P.

## 3. Prüfpflicht, exakte endliche Rechnung

**Status: Beweis (ausgeführte Rechnung für die angegebenen Kandidaten).** Eigenständiges Python-Programm unten, ohne Fremdcode oder externe Bibliotheken; die dichte Menge T ist nach G §2.2 neu implementiert. Für q=9 und 15:

1. Box: alle q Summenparameter und alle tatsächlichen festgehaltenen Sonderwerte (q^(3−k) je Schnittart mit k freien Sonderachsen) geprüft. Aktivitätsäquivalente Listen werden wiederverwendet. Geprüft werden Ebenengrößen, Lochfreiheit, beide konkreten Q-Projektionen und die OA-Schnittmengen mit K. Alle lokalen Listen außer OOA aktiv erfüllen diese Teilbedingungen. Die sechs Größenabweichungen je aktivem OOA sind erwartete Diagnose, keine Annahme eines Zeugen.
2. Box: zusätzlich jede konkrete Projektion gegen die deterministische Referenzregel verglichen. Parameterklassen sind nach relativer Lage der kleinsten Referenzachse und den fixierten Sonderwerten unterschieden. Im OOO-Fall reichen die vier gewöhnlichen Achsentripel (0,1,2), (0,1,3), (0,3,4), (3,4,5): sie repräsentieren, ob die kleinste weitere gewöhnliche Achse bei null, einer, zwei oder drei der Flächenorientierungen im Tripel liegt (und deren Positionen; die inaktiven OOO-Listen sind symmetrische Diagonalen). Die genaue Identität der festgehaltenen Sonderwerte ist hier nur über die Mitgliedschaft in K relevant. Bei einer außerhalb des Schnitts liegenden gewöhnlichen Referenzachse ist für inaktive OO die Projektion ({w},{w}); alle q Werte w werden gezählt, da w und die gewöhnliche Summe s unabhängig vorgegeben werden können (h≥8). Für OOA/OAA/AAA werden alle freien Sonderachsenkombinationen und alle fixierten Sonderwerte durchlaufen. Gewöhnliche Achsenidentitäten sind für diese Regeln bis auf ihre Ordnung irrelevant; der einzige externe gewöhnliche Referenzwert wird wie oben vollständig variiert. Die Zahlen sind Vergleiche von Parameterklassen mit Multiplizität, keine Zählung des ganzen q^n-Würfels.
3. Vollständige Fünf-Schnitt-Prüfung: je q zwei Ausschnitte mit 3O+2A bzw. 2O+3A, übrige Koordinaten auf 0. Alle 10 Dreierorientierungen, q² Schnitte pro Orientierung, 3q Ebenen pro Schnitt, also 30q³ Inzidenzen. Für jede der 10q³ konkreten 2-Flächen werden ihre beiden Projektionen in allen drei enthaltenden Dreierschnitten verglichen; zusätzlich gegen die globale Referenzvorschrift (auch wenn die Referenzerweiterung außerhalb des Fünf-Schnitts liegt). Kein Sampling innerhalb dieser Ausschnitte. `unequal faces` zählt Flächen, an denen mindestens zwei der drei Projektionspaare verschieden sind. `rulebad` zählt Inzidenzen mit mindestens einer falschen Projektion gegenüber der Regel, `bytype` nach Anzahl freier Sonderachsen. Die ungleichen Flächenzahlen hängen von der diagnostischen Vervollständigung ab und sind **kein** unterer Grenzwert für andere Vervollständigungen.
4. Summenregel: alle q Parameter für den vollen dichten Zeugen, die singletonartige Regel und die seltene Schaltung. Bei der seltenen Schaltung ist die geprüfte Punktmenge maximal unter allen sechs Projektionsrestriktionen; fehlende Projektionen sind deshalb ein lokaler Unmöglichkeitsnachweis für diese Schaltung bei den Test-q. Außerdem vollständige [q]^5-Vergleiche für alle drei Fälle sowie Vergleich der vier möglichen Partner einer Geraden in einer festen Richtung des Fünf-Schnitts für die seltene Schaltung. Der volle dichte Fall stimmt exakt; die anderen Fälle nicht.

Die Prüfpflicht ist damit als Negativprüfung ausgeführt: Für unmögliche Schnitttypen können keine gültigen lochfreien Zeugen geliefert werden; stattdessen sind maximale zulässige Mengen bzw. explizite Diagnosemengen und die Fehlerzahlen angegeben. Es wird keine vollständige Prüfung der M3-Marginalen, F1/F2 oder Positivität von C §4 vorgetäuscht. Diese Schritte sind nach dem negativen Teil 1 nicht beauftragt.

### 3.1 Reproduzierbarer Code

**Status: Beweis (tatsächlich ausgeführter Code).**

```python
from itertools import product, combinations
from collections import Counter, defaultdict
from functools import lru_cache

# Ordinary axes first, then three special axes; A={0,1}.
@lru_cache(None)
def Q(q,s): return frozenset(u for u in range(q) if (s+u)%3)
@lru_cache(None)
def dense(q,s):
    r=q//3; D=set(range((r+1)//2)); S=set()
    outer=set()
    from itertools import permutations
    for a in (1,2): outer.update(permutations((0,a,a)))
    T={(x,y,(-x-y)%r) for x,y in product(range(r),repeat=2)}
    T|={(x,y,(1-x-y)%r) for x,y in product(range(r),repeat=2) if (x-y)%r in D}
    for c in outer:
        for b in T: S.add(tuple(3*b[i]+(c[i]-2*s)%3 for i in range(3)))
    return frozenset(S)
@lru_cache(None)
def diag(q): return frozenset((i,i,i) for i in range(q))
@lru_cache(None)
def mixed(q,s): # OOA, diagnostic candidate, NOT a valid witness
    H={(x,y) for x,y,z in dense(q,s) if z==0}
    U=sorted(Q(q,s)); maps0=[]; maps1=[]
    for i in (0,1):
        deg=Counter(p[i] for p in H)
        high=sorted(u for u in U if deg[u]==2); low=sorted(u for u in U if deg[u]==1)
        maps0.append(dict(zip(high+low,U)))
        maps1.append(dict(zip(high+low,U[-len(high):]+U[:-len(high)])))
    H1={(maps1[0][x],maps1[1][y]) for x,y in H}
    H={(maps0[0][x],maps0[1][y]) for x,y in H}
    E=[(u,u) for u in range(q) if u not in U for _ in range(3)][:q-2]
    return frozenset({(x,y,0) for x,y in H}|{(x,y,1) for x,y in H1}|{(x,y,z) for z,(x,y) in enumerate(E,2)})
@lru_cache(None)
def two(q,s): # OAA: (ordinary, special, special)
    t=(-s)%q; rem=[x for x in range(q) if x!=t]
    if s%3:
        b,c=rem[:2]
        return frozenset({(t,y,z) for y,z in product(range(2),repeat=2)}|{(t,2,2),(b,0,0),(c,1,1)}|{(x,j,j) for x,j in zip(rem[2:],range(3,q))})
    edges=[(a,j) for a in range(2) for j in range(2+3*a,5+3*a)]
    edges += [(j,a) for a in range(2) for j in range(2+3*a,5+3*a)]
    edges += [(j,j) for j in range(8,q)]
    return frozenset((x,y,z) for x,(y,z) in zip([t]*5+rem,edges))
@lru_cache(None)
def three(q):
    return frozenset(set(product(range(2),repeat=3))|{(j,(j+1)%q,(j+2)%q) for j in range(q)})
@lru_cache(None)
def local(q,k,s,active):
    if not active:return diag(q)
    return (dense,mixed,two,lambda q,s:three(q))[k](q,s)
@lru_cache(None)
def faces(q,S):
    result=[]
    for i in range(3):
        j,k=[v for v in range(3) if v!=i]; groups=[[] for _ in range(q)]
        for p in S:groups[p[i]].append((p[j],p[k]))
        result.append(tuple((len(g),frozenset(x for x,y in g),frozenset(y for x,y in g)) for g in groups))
    return tuple(result)

def target(q,k,s,active,i,u):
    # size, exact projection on both ordinary axes if dense, or active OA anchor intersection
    if not active:return 1,None,None
    if k==0:return q+1,Q(q,s+u),None
    if k==1:
        if i==2:return (q+1,Q(q,s),None) if u<2 else (1,None,None)
        return 3,None,(frozenset({0,1}) if (s+u)%3 else frozenset())
    if k==2:
        if i==0:return (5 if (s+u)%q==0 else 1),None,None
        return (3,None,frozenset({0,1}) if s%3 else frozenset()) if u<2 else (1,None,None)
    return (5 if u<2 else 1),None,None

def localcheck(q):
    print('BOX local q',q)
    for k in range(4):
        out=Counter(); fails=Counter(); cache={}
        for s in range(q):
            for fixed in product(range(q),repeat=3-k):
                active=all(u<2 for u in fixed) and (k!=3 or s==0)
                key=(s,active)
                if key not in cache:
                    S=local(q,k,s,active); fs=faces(q,S)
                    wrong=Counter()
                    for i in range(3):
                        for u,(m,p1,p2) in enumerate(fs[i]):
                            want,P,A=target(q,k,s,active,i,u)
                            wrong['m']+=m!=want
                            wrong['empty']+=m==0
                            if P is not None:wrong['Q']+=(p1!=P)+(p2!=P)
                            if A is not None:wrong['A']+=(p2&{0,1})!=A
                    assert not wrong['empty'] and not wrong['Q'] and not wrong['A']
                    if active and k==1:assert wrong['m']==6 # 3 in each ordinary class
                    else:assert not wrong['m']
                    cache[key]=wrong
                out[active]+=1
                fails.update(cache[key])
        print(' k',k,'inactive',out[False],'active',out[True],'bad face sizes',fails['m'],'bad Q',fails['Q'],'bad A-intersections',fails['A'])

# Full rule for the diagnostic completion: active OO exact Q; other projections
# come from one deterministic reference extension (OO->OOO, OA->OAA, AA->AAA).
# The reference can lie outside the five varied axes.
def getlocal(q,free,fixed):
    h=q-1; k=sum(i>=h for i in free)
    s=sum(fixed[i] for i in range(h) if i not in free)%q
    a=all(fixed[i]<2 for i in range(h,h+3) if i not in free) and (k!=3 or s==0)
    return local(q,k,s,a)

def reference(q,pair,fixed):
    h=q-1; i,j=pair; k=sum(v>=h for v in pair)
    if k==0 and all(fixed[v]<2 for v in range(h,h+3)):
        P=Q(q,sum(fixed[v] for v in range(h) if v not in pair)%q)
        return P,P
    pool=range(h) if k==0 else range(h,h+3)
    l=next(v for v in pool if v not in pair); free=tuple(sorted((*pair,l)))
    return faces(q,getlocal(q,free,fixed))[free.index(l)][fixed[l]][1:]

def exact_params(q):
    # All numerical parameters, compressed only where their values cannot affect
    # the rule. For inactive OO with external reference, w is independently free.
    h=q-1; n=q+2; special=tuple(range(h,n))
    for k in range(4):
        reps=([(0,1,2),(0,1,3),(0,3,4),(3,4,5)] if k==0 else [tuple(range(3-k))])
        checks=bad=0
        for O in reps:
            for A in combinations(special,k):
                free=O+A; fixedA=tuple(v for v in special if v not in A)
                # In OOO, only membership in {0,1} matters for all faces.
                valsA=(0,2) if k==0 else range(q)
                for vals in product(valsA,repeat=len(fixedA)):
                    for s in range(q):
                        fixed=[0]*n
                        for v,u in zip(fixedA,vals):fixed[v]=u
                        fixed[h-1]=s # outside every chosen ordinary triple
                        S=getlocal(q,free,fixed); fs=faces(q,S)
                        for pos,l in enumerate(free):
                            pair=tuple(v for v in free if v!=l)
                            for u,(m,p1,p2) in enumerate(fs[pos]):
                                fixed[l]=u; got=(p1,p2)
                                if pair[1]<h and not all(fixed[v]<2 for v in special):
                                    ref=next(v for v in range(h) if v not in pair)
                                    if ref!=l:
                                        # Inactive reference OOO is diagonal. Its fixed
                                        # value w can be prescribed along with s.
                                        checks+=q
                                        bad+=q-int(len(p1)==len(p2)==1 and p1==p2)
                                        continue
                                checks+=1;bad+=got!=reference(q,pair,fixed)
                            fixed[l]=0
        print(' BOX exact parameter classes k',k,'checks',checks,'bad',bad)

@lru_cache(None)
def rare_rule(q,s):
    s%=q
    return Q(q,0) if s==0 else frozenset({(-s)%q})

@lru_cache(None)
def rare_max(q,s):
    # Every possible witness point must satisfy all six membership constraints.
    return frozenset(p for p in product(range(q),repeat=3)
                     if all(p[j] in rare_rule(q,s+p[i])
                            for i in range(3) for j in range(3) if j!=i))

def five(q,axes,mode):
    n=q+2; h=q-1; seen={}; count=Counter(); bytype=Counter()
    for free in combinations(axes,3):
        other=tuple(v for v in axes if v not in free)
        for vals in product(range(q),repeat=2):
            fixed=[0]*n
            for i,u in zip(other,vals):fixed[i]=u
            s=sum(fixed)%q
            if mode=='box': S=getlocal(q,free,fixed)
            elif mode=='dense':S=dense(q,s)
            elif mode=='rare':S=rare_max(q,s)
            else:
                x=(-s*pow(2,-1,q))%q;S=frozenset({(x,x,x)})
            fs=faces(q,S)
            for j,l in enumerate(free):
                pair=tuple(v for v in free if v!=l)
                for u,(m,p1,p2) in enumerate(fs[j]):
                    fixed[l]=u
                    key=(pair,tuple(fixed[v] for v in axes if v not in pair))
                    got=(p1,p2)
                    if mode=='box': expected=reference(q,pair,fixed)
                    elif mode=='dense':P=Q(q,s+u);expected=(P,P)
                    elif mode=='rare':P=rare_rule(q,s+u);expected=(P,P)
                    else:P=frozenset({(-s-u)%q});expected=(P,P)
                    if key not in seen:seen[key]=[got,False,0]
                    entry=seen[key];entry[1]|=entry[0]!=got;entry[2]+=1
                    count['inc']+=1
                    count['rulebad']+=got!=expected
                    bytype[sum(v>=h for v in pair)]+=got!=expected
                fixed[l]=0
    assert len(seen)==10*q**3 and all(v[2]==3 for v in seen.values())
    bad=sum(v[1] for v in seen.values())
    print(' five',mode,'axes',axes,'faces',len(seen),'inc',count['inc'],'unequal faces',bad,'rulebad',count['rulebad'],'bytype',tuple(bytype[k] for k in range(3)))
    if mode=='dense':assert bad==0 and count['rulebad']==0
    if mode in ('single','rare'):assert count['rulebad']>0
    if mode=='box':assert bad>0 and count['rulebad']>0

def sumcheck(q):
    for s in range(q):
        fs=faces(q,dense(q,s));assert all(m==q+1 and p1==p2==Q(q,s+u) for row in fs for u,(m,p1,p2) in enumerate(row))
        # All singleton pair-sum solutions, not a local covering witness.
        S=frozenset((x,y,z) for x,y,z in product(range(q),repeat=3) if (x+y+s)%q==(x+z+s)%q==(y+z+s)%q==0)
        assert len(S)==1
        f=faces(q,S);assert sum(p1!=frozenset({(-s-u)%q}) or p2!=frozenset({(-s-u)%q}) for row in f for u,(m,p1,p2) in enumerate(row))==3*(q-1)
    print(' SUM q',q,'all',q,'parameters: dense OK; singleton only one point, bad planes',3*(q-1),'per cut')
    rare=Counter()
    for s in range(q):
        S=rare_max(q,s); f=faces(q,S)
        bad=sum(p1!=rare_rule(q,s+u) or p2!=rare_rule(q,s+u) for row in f for u,(m,p1,p2) in enumerate(row))
        assert bad>0 # even the maximal admissible set cannot realize all projections
        rare[(len(S),bad)]+=1
    print(' SUM rare maximal (points,bad planes): number of parameters',sorted(rare.items()))
    # Proposed rare switch: Q(s) at s=0, singleton {-s} elsewhere.
    # Fix one line, compare its indicator using all four possible partners in a 5-cube.
    # All outside-five values fixed zero; all four coordinates outside the line vary.
    bad=0
    for vals in product(range(q),repeat=4):
        t=sum(vals)%q
        flags=[u in (Q(q,0) if (t-u)%q==0 else {(-(t-u))%q}) for u in vals]
        bad+=len(set(flags))>1
    assert bad>0
    print(' SUM rare switch: inconsistent lines in one direction',bad,'of',q**4)

for q in (9,15):
    h=q-1;localcheck(q);exact_params(q);sumcheck(q)
    five(q,(0,1,2,h,h+1),'box')
    five(q,(0,1,h,h+1,h+2),'box')
    five(q,(0,1,2,3,4),'dense')
    five(q,(0,1,2,3,4),'single')
    five(q,(0,1,2,3,4),'rare')
```

### 3.2 Rohoutput

**Status: Beweis (Ausgabe des abgeschlossenen Laufs).**

```text
BOX local q 9
 k 0 inactive 6489 active 72 bad face sizes 0 bad Q 0 bad A-intersections 0
 k 1 inactive 693 active 36 bad face sizes 216 bad Q 0 bad A-intersections 0
 k 2 inactive 63 active 18 bad face sizes 0 bad Q 0 bad A-intersections 0
 k 3 inactive 8 active 1 bad face sizes 0 bad Q 0 bad A-intersections 0
 BOX exact parameter classes k 0 checks 34992 bad 27216
 BOX exact parameter classes k 1 checks 214785 bad 191388
 BOX exact parameter classes k 2 checks 6561 bad 3921
 BOX exact parameter classes k 3 checks 243 bad 0
 SUM q 9 all 9 parameters: dense OK; singleton only one point, bad planes 24 per cut
 SUM rare maximal (points,bad planes): number of parameters [((0, 27), 1), ((1, 24), 2), ((2, 24), 6)]
 SUM rare switch: inconsistent lines in one direction 1916 of 6561
 five box axes (0, 1, 2, 8, 9) faces 7290 inc 21870 unequal faces 7080 rulebad 14151 bytype (3696, 8430, 2025)
 five box axes (0, 1, 8, 9, 10) faces 7290 inc 21870 unequal faces 7180 rulebad 13678 bytype (1896, 7816, 3966)
 five dense axes (0, 1, 2, 3, 4) faces 7290 inc 21870 unequal faces 0 rulebad 0 bytype (0, 0, 0)
 five single axes (0, 1, 2, 3, 4) faces 7290 inc 21870 unequal faces 2160 rulebad 19440 bytype (19440, 0, 0)
 five rare axes (0, 1, 2, 3, 4) faces 7290 inc 21870 unequal faces 2640 rulebad 19710 bytype (19710, 0, 0)
BOX local q 15
 k 0 inactive 50505 active 120 bad face sizes 0 bad Q 0 bad A-intersections 0
 k 1 inactive 3315 active 60 bad face sizes 360 bad Q 0 bad A-intersections 0
 k 2 inactive 195 active 30 bad face sizes 0 bad Q 0 bad A-intersections 0
 k 3 inactive 14 active 1 bad face sizes 0 bad Q 0 bad A-intersections 0
 BOX exact parameter classes k 0 checks 153900 bad 132300
 BOX exact parameter classes k 1 checks 2576835 bad 2406270
 BOX exact parameter classes k 2 checks 30375 bad 18967
 BOX exact parameter classes k 3 checks 675 bad 0
 SUM q 15 all 15 parameters: dense OK; singleton only one point, bad planes 42 per cut
 SUM rare maximal (points,bad planes): number of parameters [((0, 45), 1), ((1, 42), 4), ((2, 42), 10)]
 SUM rare switch: inconsistent lines in one direction 8948 of 50625
 five box axes (0, 1, 2, 14, 15) faces 33750 inc 101250 unequal faces 33381 rulebad 67593 bytype (18564, 39354, 9675)
 five box axes (0, 1, 14, 15, 16) faces 33750 inc 101250 unequal faces 33580 rulebad 66312 bytype (9402, 37872, 19038)
 five dense axes (0, 1, 2, 3, 4) faces 33750 inc 101250 unequal faces 0 rulebad 0 bytype (0, 0, 0)
 five single axes (0, 1, 2, 3, 4) faces 33750 inc 101250 unequal faces 6300 rulebad 94500 bytype (94500, 0, 0)
 five rare axes (0, 1, 2, 3, 4) faces 33750 inc 101250 unequal faces 7860 rulebad 94950 bytype (94950, 0, 0)
```

## 4. Abbruch und Übergabe

**Status: Beweis (bedingte Ausschlüsse).** Zwei Baupläne, ein Durchgang; kein dritter Ansatz und keine Optimierung. Das Hindernis der Box ist unabhängig von der versuchsweisen Referenzvervollständigung, das Hindernis der reinen Summenregel unabhängig von der Wahl der Mengen D_i. Passende Teiltypen: Box-OOO aktiv mit exakter OO-Regel, Box-OAA/AAA und neutrale Schnitte einzeln mit ihren Größen- und Ankerbedingungen (nicht global gekoppelt); voll dichter Summen-OOO mit exakter globaler Projektionskopplung, aber falscher Überschussordnung. Nicht passend: aktiver Box-OOA, seltene und singletonartige Summenregel. Der Größenmaßstab der Box allein ist kein Konto; es gibt daher keine neue Konstante für M3P. Insbesondere bleibt offen, ob eine Box mit **sonderwertabhängigen** OO-Projektionen oder eine nicht rein summenabhängige Architektur die Hindernisse vermeiden kann.

**Nein für diese Baupläne (Beweis): Die gemeinsame OO-Projektion in der verbreiterten Sonderachsenbox überlastet die Singleton-Ebenen, während jede M3P-konsistente reine Summenregel auf allen Achsen entweder einen Überschuss mindestens q^q erzwingt oder keinen lochfreien 3-Schnitt zulässt.**
