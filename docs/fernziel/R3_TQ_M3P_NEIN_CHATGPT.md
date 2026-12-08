# R3-TQ-M3P-NEIN (H-Nein) — Lokale Ankerfortpflanzung

**Status: Beweis zur Gegenlese für Teil 1; Teil 2 offen.** Ein von der C-Flächentabelle, der Summenregel und der Dichte der OOO-Profile unabhängiges Hindernis wird unten formuliert. Es benötigt ausschließlich lokale Flächengrößen und Projektionsgrößen an geometrisch bezeichneten Flächen. Ein positiver überschussgewichteter Anteil solcher Konstellationen in allen billigen Konten ist nicht bewiesen.

## 0. Rahmen und Lesebasis

**Status: Beweisgrundlage (dokumentierte Lesung).** `Justus42/covering-arrays-theory`, `main`, Commit [`a1184bddb4a99a69b4b3f232212ad3e2ba55b02f`](https://github.com/Justus42/covering-arrays-theory/commit/a1184bddb4a99a69b4b3f232212ad3e2ba55b02f), Merge #277, 08.12.2026. Die von `main` gelesenen Dateien wurden anhand der folgenden Blob-SHAs gegen den festen Commit abgeglichen.

| Datei unter `docs/fernziel/` | Verwendeter Bereich | Blob-SHA |
|---|---|---|
| `AUFTRAG_R3_TQ_M3P_NEIN.md` | vollständig | `91924e083ed2d53ff52e7916584528bdac62fa84` |
| `R3_TQ_PROJEKTION_CHATGPT.md` (G) | §1, §3 | `9257cb127fc38cd552149c6885620fce92ef0d92` |
| `R3_TQ_PROJEKTION_ABNAHME_CLAUDE.md` | Urteil | `15eec39a3dd48c673b6860baa3d6829638d94c94` |
| `R3_TQ_STABILITAET_CHATGPT.md` (B3) | S1–S4, G0–G5, quantitative Folgerung | `dc5475c924f7a7c6b2f97a76d8f14ace6f802744` |
| `claude/R3_TQ_ITERATION_FABLE.md` | N5 und zur Einordnung die Beschreibung des Dreibeins | `da66029ae1d03b3a0add084caa969194467debc6` |

Die Dateiaufrufe lieferten auch angrenzenden Text derselben Dateien; keine weiteren Quelldateien benutzt. Keine Literaturrecherche, keine Repo-Änderung. Ein Durchgang. M3P bedeutet M3+ mit konkreter Kopplung der beiden Projektionsmengen jeder gemeinsamen 2-Fläche. Im Folgenden werden nur diese Kopplung, die Flächengrößen und die Existenz der lokalen 3-Schnitt-Zeugen benutzt. Keine globale Punktmenge vorausgesetzt.

## 1. Teil 1: ein lokales, tabellenfreies Fortpflanzungslemma

### H1. Singleton-Transfer und Ankerpin

**Status: Beweis.** Schreibe `F_uv(p)` für die 2-Fläche mit freien Richtungen `u,v` durch den Parameterpunkt `p`, `S_uvw(p)` für den entsprechenden 3-Schnitt. Die Koordinaten von `p` in freien Richtungen sind dabei bedeutungslos. Schreibe `p[z:=b]` für das Ersetzen des z-Wertes durch b. Mit `m(F)` und `π_u(F)` bezeichnen wir die gekoppelte Größe und Projektion; für eine konkrete Koordinatengerade L sei `e(L)` der Belegtheitsindikator aus G §1.

Zwei Regeln:

1. Ist `m(F)=1`, dann bestimmen die beiden Projektionen denselben Punkt in allen 3-Schnitten durch F. Ist p dieser Punkt, ist `e(L_t(p))=1` für jede Richtung t: für t in F unmittelbar, für t außerhalb F durch den 3-Schnitt, der F und t enthält. Umgekehrt: Hat F die Größe 1 und sind die beiden freien Geraden durch p nichtleer, dann ist p ihr Singleton-Punkt.
2. Sei `H=F_jz(p)` mit `m(H)=2` und `|π_z(H)|=1`, und sei t eine dritte Richtung. Sind sämtliche Ebenen `F_jt(p[z:=b])` für b≠a Singletons, dann gilt `π_z(H)={a}`. Denn im Schnitt `S_jzt(p)` liegen die beiden Punkte von H bei demselben z-Wert; bei b≠a hätte die dortige j,t-Ebene mindestens zwei Punkte. Die tatsächliche Projektionsmenge `{a}` gilt wegen M3P in allen Schnitten durch H.

Regel 2 verlangt nur Größen, nicht eine im Voraus vorgegebene Singleton-Koordinate. Eine Zweierfläche mit einer einwertigen Projektion dient hier als Ankerpin.

### H2. Lemma (Zweierfläche mit höchstens einer Ausnahme)

**Status: Beweis.** Seien i,z,w drei verschiedene Achsen; j* sei eine vierte. Wähle einen Parameterpunkt p mit `p_z=a`; die übrigen festen Werte sind beliebig. Sei `p_x=p[i:=x]` für x im Alphabet `[q]` und `F=F_iz(p)` die Zielfläche. Alle nachfolgenden Forderungen sind Aussagen ausschließlich über Größen `m` und Projektionsgrößen `|π|` an bezeichneten Flächen.

- **(H2a) Ziel:** `m(F)=2`, `|π_i(F)|=|π_z(F)|=2`.
- **(H2b) Transferwand:** Für jedes b≠a gilt `m(F_ij*(p[z:=b]))=1` (gemeint ist die Fläche mit freien i,j*).
- **(H2c) Reguläre Zeile x:** `m(F_zw(p_x))=1`. Außerdem existiert eine Richtung j außerhalb `{i,z,w}` (j darf von x abhängen), für die

      m(F_jz(p_x))=2,  |π_z(F_jz(p_x))|=1,
      m(F_jw(p_x[z:=b]))=1  für alle b≠a.

- **(H2d) Abdeckung:** Alle q Werte x sind regulär, bis auf höchstens einen Wert x₀. Gibt es eine solche Ausnahme, so gilt dort

      m(F_j*z(p_x₀))=2,  |π_z(F_j*z(p_x₀))|=1.

**Behauptung:** H2a–d sind unter M3P unvereinbar. Das gilt für jedes Alphabet mit q≥2 und mindestens vier Achsen. Es werden keine Summenfunktion, keine ausgezeichnete Gruppe von Sonderachsen, kein Dichteparameter und keine globalen Anschlussmomente vorausgesetzt. Auch keine Aussage über die Lage der zwei Punkte der Zielfläche wird vorausgesetzt.

**Beweis.** Schreibe `R=π_i(F)`, also |R|=2. Für x∈R ist die z-Gerade L_x durch p_x nichtleer; dies folgt aus G §1. In jedem lokalen Schnitt durch F gibt es genau einen Punkt auf jeder dieser beiden Geraden (m(F)=|R|=2).

**I.** Ist x∈R regulär, so erzwingt H1.2 in `S_jzw(p_x)` die z-Projektion `{a}` der Pinfläche `F_jz(p_x)`. Die Gerade L_x liegt in dieser Fläche. Ihr Belegtheitsindikator ist 1, also ist der Punkt p_x in diesem Schnitt vorhanden: Er liegt auf L_x und hat z-Wert a. Somit ist p_x der Punkt der Singletonfläche `A_x=F_zw(p_x)`. Ihre Projektionen sind `{a}` auf z und `{p_w}` auf w. In `S_izw(p)` muss die Zielfläche F deshalb p_x enthalten.

**II.** Sei wiederum x∈R regulär. Wir zeigen, dass auch in `S_ij*z(p)` der Punkt auf L_x genau p_x ist. Andernfalls wäre er `r=p_x[z:=b]` mit b≠a. Nach H2b ist die i,j*-Fläche bei z=b ein Singleton, und r ist ihr Punkt im betreffenden Schnitt. H1.1 überträgt ihn in `S_ij*w(r)` und liefert `e(L_w(r))=1`. Diese Gerade liegt in A_x; daher wäre b in `π_z(A_x)`. Nach I ist diese Projektion `{a}`, Widerspruch. Hier wird ausdrücklich nicht unterstellt, dass eine beliebige nichtleere Gerade überall dieselben Punkte enthält.

**III.** Wenn beide Werte aus R regulär sind, liegen nach I beide Punkte von F in `S_izw(p)` bei z=a. Das widerspricht `|π_z(F)|=2`. Also muss es eine Ausnahme x₀ geben, und sie liegt in R. Der andere Wert x₁∈R ist regulär. In `S_ij*z(p)` erzwingen H2d und H2b mittels H1.2 (dritte Richtung i) den z-Wert a für die Pinfläche bei x₀. Weil L_x₀ nichtleer ist, ist dort der Punkt von F gleich p_x₀. Nach II ist der Punkt von F auf L_x₁ gleich p_x₁. Die beiden Punkte liegen erneut bei z=a, im Widerspruch zu H2a. ∎

### H3. Präzisierte Reichweite

**Status: Beweis.** Tatsächlich liefert der Beweis zwei schwächere, separat nutzbare Tests:

- Ohne H2b und ohne eine Pinannahme an Ausnahmen ist `|R ∩ {reguläre Werte}|≤1` (Schritt I).
- Mit H2b darf R nicht aus einem regulären Wert und einem zweiten, durch j* gepinnten Wert bestehen (Schritte II–III).

H2d ist eine hinreichende, rein größenbasierte Bedingung, die diese Tests ohne Kenntnis der tatsächlichen Projektionsmenge R anwendbar macht. Man kann H2d durch eine entsprechende Überdeckung aller möglichen Zweiermengen R ersetzen: Jede solche R muss entweder zwei reguläre Werte enthalten oder einen regulären und einen in der gemeinsamen Richtung j* gepinnten Wert. Eine bloße positive Dichte regulärer Werte genügt dagegen nicht, da R die regulären Werte vermeiden könnte. Das ist eine konkrete Hürde auch für eine robuste Version von G3.

**Status: Beweis (Grenze der schwachen Annahme).** Eine beliebige aktive Zweierfläche neben Singletonflächen ist nicht verboten. Ein lochfreies echtes Beispiel in `[9]^4` ist die Menge

    A0 = {(x,y,x+y,x+2y) mod 9 : x,y∈Z/9Z},
    A = A0 ∪ {(1,1,0,0)}.

Jede Paarprojektion von A0 ist bijektiv (die sechs 2×2-Determinanten sind Einheiten modulo 9). Daher ist jede 2-Fläche in A0 ein Singleton. Die Ergänzung erzeugt sechs Zweierflächen, alle übrigen bleiben Singletons. Beispielsweise hat die Fläche mit freien ersten beiden Achsen und den letzten Werten 0,0 die Punkte (0,0) und (1,1), also beide Projektionen der Größe 2. Die Parallelflächen, die durch Änderung eines der letzten Werte erreicht werden, bleiben Singletons. H2 schließt diese echte Menge nicht aus: Die notwendigen Pinflächen und ihre Abdeckung fehlen. Die genaue Pinstruktur, nicht bloß die Nachbarschaft dünner Flächen, ist der neue Gegenstand des Lemmas.

## 2. Einordnung in G3 und N5

### C-Konto

**Status: Beweis.** Die C-Architektur aus G §3 erfüllt H2, unabhängig von der Wahl der dichten OOO-Profile. Verwende die gewöhnlichen i,j-Richtungen und zwei Sonderrichtungen z,w, die dritte Sonderrichtung bleibt auf a. Wähle sämtliche q−1 gewöhnlichen Werte des Parameterpunkts p paarweise verschieden aus dem Alphabet Z/qZ, mit Ausnahme von −a. Dann ist `σ(p)=a`, weil q ungerade ist. Wie in G3 sei D₂ die Menge der Summenwerte mit f=2, `|D₂|=r+1>2`, `|D₂^c|=2r−1>1`.

Die Werte `s_i(p)=a−p_i` sind paarweise verschieden; es gibt i und j* mit `s_i(p)∉D₂`, `s_j*(p)∈D₂`. Die OA-Fläche F mit freien i,z erfüllt damit H2a. Die Nichtanker-OO-Flächen sind Singletons, also H2b. Für x≠p_i ist `σ(p_x)≠a`, weshalb die AA-Fläche A_x Singleton ist. Die q−2 Werte `s_j(p_x)` mit j≠i sind paarweise verschieden. Da |D₂|>2, enthält mindestens einer davon einen Wert aus D₂. Das liefert eine Pinfläche mit m=2 und Sonderprojektion 1. Die j,w-Flächen außerhalb des Ankers sind OA-Singletons (z≠a und dritter Sonderwert a); also H2c. Bei x₀=p_i liefert j* die Pinfläche H2d. Damit greift H2. Der einzige summenabhängige Schritt ist der Nachweis der Abdeckung H2d, nicht das Fortpflanzungslemma selbst.

### Dreibein (N5)

**Status: Beweis.** Für q≥9 hat das Dreibein nur Singletons und schwere Flächen `(m,a,b)=(h,h,h)` mit `h=(q−1)/2≥4`. Es hat keine Zielflächen vom Typ H2a und keine Pinflächen vom Typ H2c. H2 beansprucht somit keinen Ausschluss dieses Typs. N5 liefert einen unabhängigen Ausschluss: In einem 4-Schnitt durch das Zentrum müssen die drei Projektionen der schweren Flächen auf eine feste Achse paarweise komplementär in der Menge der Nichtankerwerte sein. Sind B und C beide das Komplement von A, sind sie gleich und können nicht gegenseitig komplementär sein (nichtleeres Alphabet außerhalb des Ankers). Das ist mit H2 vereinbar. Beide Hindernisse setzen konkrete Projektionsmengenkopplung voraus, betreffen aber verschiedene Flächenarchitekturen.

## 3. Teil 2: warum die globale Folgerung noch nicht folgt

**Status: Beweis (Reichweite der verfügbaren Abschätzungen).** Bei `n=q+2`, `d≤λ q^{q−2}` und einer festen Dreierorientierung gibt es `q^{q−1}` konkrete Schnitte und `Σ k=d`. Daher ist der ungewichtete Anteil aktiver Schnitte höchstens `λ/q`. Bei einer festen Zweierorientierung beträgt der Anteil von Nichtsingletonflächen höchstens `λ/q²` (q^q Flächen, Flächentreue und Überschusssumme d). Diese Dichteaussagen sind nicht bedingt auf aktive Flächen. Sie sagen nicht, dass die parallelen Nachbarn einer bestimmten Zweierfläche Singletons sind. Die gesamte kleine Masse könnte gerade an den für H2 kritischen Stellen konzentriert sein. Ein Übergang von einer unbedingten zu einer überschussgewichteten bedingten Dichte wäre ein zusätzlicher Beweisschritt.

B3 S1–S4 gibt bei `ρ≤1+ε` und den dortigen Schwellen eine L-Klasse mit fast q exakten `(2,2,2)`-Flächen sowie zwei schwere H-Ebenen; der restliche Überschuss der H-Klassen ist klein. Das liefert Zielflächen, aber weder die Pinflächen `(2,2,1)` (mit der richtigen freien Achse) noch die vollständige Abdeckung H2d oder die Singleton-Transferwände H2b/c. Es handelt sich zudem nur um die fast-minimale lokale Quote 1. B3 G5 erzwingt sogar einen festen Anteil nicht fast-minimaler Schnitte, nicht einen festen Anteil der von H2 benötigten Geometrie. Das Dreibein ist ein Beispiel einer anderen lokalen Architektur mit Quote nahe 3/2; N5 schließt dessen spezielle globale Anordnung aus, nicht sämtliche lokalen Profile dieser Quote.

**Status: Beweis (notwendige quantitative Aufgabe für diese Route).** Aus B3 C1/K4a ergibt sich asymptotisch die bekannte Schlussform `γ≥ρ̄/3` und `d≥(2/(1−γ)−o(1))q^{q−2}` im Bereich eines von 1 weg beschränkten γ. Um allein auf diesem Wege eine Konstante über 4 zu erhalten, würde beispielsweise eine feste Verbesserung `ρ̄≥3/2+η` genügen. B3 kontrolliert nur einen kleinen Gewinn über 1. Eine rein lokale Ausschlussregel wie H2 verbessert diese quantitative Abschätzung noch nicht: Es fehlt eine Stabilitäts- oder Zählungsaussage bei Quoten bis über 3/2, die H2 oder N5 zwingend aktiviert, mit kontrolliertem Überschussgewicht. Für Ordnung `ω(q^{q−2})` müsste die Annahme beschränkten d/q^{q−2} für jedes feste λ ausgeschlossen werden; das ist hier nicht geleistet.

**Status: Vermutung (nicht bewiesen).** Eine geeignete bedingte Dichteschranke könnte zusammen mit einer erweiterten Strukturtheorie für billige Schnitte einen robusten Pin-/Singleton-Zwang liefern. Der vorliegende Durchgang liefert keinen solchen Satz. Insbesondere wird nicht behauptet, dass das Ausbleiben eines bekannten Gegenkontos bereits eine neue Untergrenze beweist.

## 4. Prüfpflicht: eigener Code und tatsächlicher Rohoutput

**Status: Beweis (endliche exakte Kontrollen).** Alle folgenden Rechnungen wurden ausgeführt, nicht nur als Pseudocode formuliert. K2 ist die Menge mit Koordinatensumme 0 modulo 9. Die Zufallsmenge verwendet Seed 20261217, Dichte 0,28. Für beide und A aus H3 werden alle 486 konkreten 2-Flächen und die Projektionen in ihren jeweils zwei erweiternden 3-Schnitten nachgezählt (972 Vergleiche); alle Flächen sind lochfrei. Danach werden alle vier geordneten Rollen i,z,w,j* (24 Permutationen), alle Zielpositionen und sämtliche Ankerwerte auf H2a–d geprüft. In vier Dimensionen ist j* zugleich die einzig mögliche Pinrichtung j. `ordered targets` zählt jede physische geeignete Zweierfläche viermal (zwei Orientierungen i,z und zwei Anordnungen der übrigen Achsen). `anchor candidates` zählt die Paare Zielfläche/Anker mit H2b. Die beiden vorgeschriebenen dichten Kontrollen besitzen keine Zielflächen, sind also insoweit ein Vakuumtest. A liefert die nichtvakuose zusätzliche Kontrolle der schwächeren Annahmen.

Für C werden alle neun Anker und alle 126 möglichen D₂-Mengen der Größe vier bei q=9 geprüft. Die Wahl der übrigen f-Werte spielt keine Rolle. Die Prüfung kontrolliert die Größen-Zertifikate aus G3, nicht ein existierendes M3P-Konto. N5 wird durch Enumeration der 70 Vierermengen aus acht Nichtankerwerten geprüft; eine dritte gleichzeitig komplementäre Menge existiert nicht. Diese Tests ersetzen den allgemeinen Beweis nicht.

```python
from itertools import product, combinations, permutations
from collections import defaultdict, Counter
from random import Random
q=9; Q=range(q); points=list(product(Q,repeat=4))
def faces(S):
    D=defaultdict(set)
    for p in S:
        for A in combinations(range(4),2):
            D[A,tuple(p[k] for k in range(4) if k not in A)].add(tuple(p[k] for k in A))
    return D
def check(S,name):
    D=faces(S); assert len(D)==6*q*q
    C=0
    for A,fix in D:
        other=[k for k in range(4) if k not in A]
        P=D[A,fix]
        for k in other:
            l=next(t for t in other if t!=k)
            W=[p for p in S if p[l]==fix[other.index(l)]]
            P2={tuple(p[t] for t in A) for p in W if p[k]==fix[other.index(k)]}
            assert len(P)==len(P2) and all({p[t] for p in P}=={p[t] for p in P2} for t in (0,1)); C+=1
    def m(A,p):
        A=tuple(sorted(A)); V=D[A,tuple(p[k] for k in range(4) if k not in A)]
        return len(V),{t:len({v[A.index(t)] for v in V}) for t in A}
    targets=0; candidates=0; forbidden=0
    for i,z,w,j in permutations(range(4)):
        for b,c in product(Q,repeat=2):
            p=[0]*4;p[w]=b;p[j]=c
            n,P=m((i,z),p)
            if n!=2 or P[i]!=2 or P[z]!=2:continue
            targets+=1
            for a in Q:
                p[z]=a
                if any(m((i,j),p[:z]+[v]+p[z+1:])[0]!=1 for v in Q if v!=a):continue
                candidates+=1
                reg=[]; cert=[]
                for x in Q:
                    p[i]=x
                    n,H=m((j,z),p)
                    pin=n==2 and H[z]==1
                    cert.append(pin)
                    bridge=all(m((j,w),p[:z]+[v]+p[z+1:])[0]==1 for v in Q if v!=a)
                    reg.append(pin and bridge and m((z,w),p)[0]==1)
                if sum(reg)==q or (sum(reg)==q-1 and cert[reg.index(False)]):forbidden+=1
    assert forbidden==0
    print(name,len(S),'faces',len(D),'M3P',C,'ordered targets',targets,'anchor candidates',candidates,'forbidden',forbidden)
check({p for p in points if sum(p)%q==0},'K2')
rng=Random(20261217);check({p for p in points if rng.random()<.28},'random')
S={(x,y,(x+y)%q,(x+2*y)%q) for x,y in product(Q,repeat=2)};S.add((1,1,0,0));check(S,'OA+one')
# C: f^{-1}(2) has four elements, h=8. Other f-values irrelevant.
cases=0; rows=0
for a in Q:
    p=[v for v in Q if v!=(-a)%q]; assert sum(p)%q==a
    for D2 in combinations(Q,4):
        D2=set(D2); i=next(i for i in range(8) if (a-p[i])%q not in D2)
        j=next(j for j in range(8) if (a-p[j])%q in D2);assert i!=j
        for x in Q:
            v=p.copy();v[i]=x;s=sum(v)%q
            assert (s-v[i])%q not in D2
            if x==p[i]:assert (s-v[j])%q in D2
            else:
                assert s!=a and any((s-v[k])%q in D2 for k in range(8) if k!=i);rows+=1
        cases+=1
print('C size certificates',cases,'regular rows',rows)
# N5: pairwise complementary h-subsets of the non-anchor values cannot form a triple.
U=set(range(1,q)); subsets=list(map(set,combinations(U,4))); triples=0
for A in subsets:
    B=U-A
    triples+=sum(C==U-A and C==U-B for C in subsets)
assert triples==0
print('N5',len(subsets),'first sets; complementary triples',triples)
```

Tatsächlicher Rohoutput:

```text
K2 729 faces 486 M3P 972 ordered targets 0 anchor candidates 0 forbidden 0
random 1777 faces 486 M3P 972 ordered targets 0 anchor candidates 0 forbidden 0
OA+one 82 faces 486 M3P 972 ordered targets 24 anchor candidates 24 forbidden 0
C size certificates 1134 regular rows 9072
N5 70 first sets; complementary triples 0
```

## 5. Abbruch und Übergabe

**Status: Beweis zur Gegenlese (Teil 1).** H1–H3 sind die lokale Verallgemeinerung; G3 ist ein Spezialfall. Gegenleseschwerpunkte: die Benutzung des globalen Geradenindikators in H2.I, der Wechsel des freien Achsentripels in H2.II, die Ausnahme in H2.III und die Tatsache, dass sämtliche Voraussetzungen als Flächengrößen und Projektionsgrößen formulierbar sind. Teil 2 ist nach einem Durchgang ohne quantitative Folgerung beendet; keine weitere Optimierung, kein Angriff auf parallele Aufträge und keine Änderung am Repo.

**Offen: Es fehlt der überschussgewichtete Strukturzwang, der in jedem M3P-Konto mit beschränktem d/q^{q−2} hinreichend viele der lokalen Pin-/Singleton-Konstellationen H2 oder der Komplementkonstellationen N5 erzwingt; weder eine neue Konstante über 4 noch die Ordnungsverbesserung ist bewiesen.**
