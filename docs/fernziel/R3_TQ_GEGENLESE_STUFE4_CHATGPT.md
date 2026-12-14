# Gegenlese Stufe 4 (Fable): Nr. 150–153

**Lesestand:** `Justus42/covering-arrays-theory`, `main`, Commit `80ba86e1000bbc23cec91adf605c72492ea481b8`. Nur gelesen; keine Repo-Änderung. Vorgesehener Ablagepfad: `docs/fernziel/R3_TQ_GEGENLESE_STUFE4_CHATGPT.md`.

**Quellen:** [Auftrag](https://github.com/Justus42/covering-arrays-theory/blob/80ba86e1000bbc23cec91adf605c72492ea481b8/docs/fernziel/AUFTRAG_CHATGPT_GEGENLESE_STUFE4.md), [Stufe 4, §§0–3](https://github.com/Justus42/covering-arrays-theory/blob/80ba86e1000bbc23cec91adf605c72492ea481b8/docs/fernziel/claude/R3_TQ_STUFE4_FABLE.md), [Schubfach 2, §§0,3,4](https://github.com/Justus42/covering-arrays-theory/blob/80ba86e1000bbc23cec91adf605c72492ea481b8/docs/fernziel/claude/R3_TQ_SCHUBFACH2_FABLE.md), [Abnahme, Nachtrag 33 und Nr. 146](https://github.com/Justus42/covering-arrays-theory/blob/80ba86e1000bbc23cec91adf605c72492ea481b8/docs/fernziel/R3_TQ_ZT_ABNAHME_CLAUDE.md).

## 0. Urteil und Belegart

| Nr. | Aussage | Urteil | Vorgeschlagene Belegart |
|---|---|---|---|
| 150 | Kugelbild, (I1)–(I4), insbesondere σ ≤ (r−2)N≥2 | Trägt. Kurzform „Transversale sind genau die Abstand-3-Codes“ benötigt die Größenbedingung oder den Quantor über Überdeckungen; (I4) selbst ist korrekt. | B nach Präzisierung der Registerzeile |
| 151 | Satz 5, N≥2 und σ über vc; e ≤ vc ≤ min(e+τ, C(r,2)e) | Trägt in jeder lateinischen Hülle; die beiden e-Schranken setzen Überdeckung voraus. | B |
| 152 | Folgerung 5.1, Transversalklasse; Schärfe bei r=q | Trägt. Schärfe für lineare Hüllen über F_q (q Primzahlpotenz); allgemeiner bei Existenz einer Transversale. Untere Matching-Schranke für r=3 ist mit dem Beweis von Satz 4 ebenfalls gültig, obwohl dessen Wortlaut r≥4 fordert. | B mit expliziter Reichweite |
| 153 | Folgerung 5.2, Z-T aus Σvc=o(r)Σe; oberste Stufe | Trägt. Uniformität der o-Aussage für uniformes Z-T ausdrücklich verlangen. | B |

**Abbruchregel:** Nicht ausgelöst. Die Äquivalenz des Kugelbilds ist richtig. Die einzige wörtlich falsche Kurzform ist die Identifikation beliebiger Abstand-3-Codes mit Transversalen; das ist keine falsche Aussage des eigentlichen Lemmas 4 oder (I4). Keine neue unbedingte Z-T-Schranke. Die Packungs-Stabilität bleibt offen. Nr. 154 ff. und die umfangreichen Fable-Solverläufe sind nicht Gegenstand dieses Auftrags.

## 1. Nr. 150: Kugelbild

Sei L eine lateinische Hülle in [q]^r, r≥3. Jede Achsengerade trifft L genau einmal. Insbesondere unterscheiden sich verschiedene Punkte von L in mindestens zwei Koordinaten. Für a außerhalb L sei y_i(a) der eindeutige Hüllenpunkt auf der i-Achse durch a. Die r Punkte y_i(a) sind verschieden; jeder entsteht durch Änderung genau einer Koordinate. Somit sind sie genau die Hüllenpunkte im Hamming-Abstand 1 von a. Schreibe k(a)=|B(a)∩S|.

Zwei verschiedene Hüllenpunkte in einer gemeinsamen 2-Fläche unterscheiden sich in genau zwei Koordinaten. Sie besitzen genau zwei gemeinsame Abstand-1-Nachbarn: die beiden gemischten Punkte. Beide sind außerhalb L. Hüllenpunkte ohne gemeinsame 2-Fläche haben keine gemeinsamen Abstand-1-Nachbarn. Jeder Hüllenpunkt hat r(q−1) Nachbarn außerhalb L. Damit trägt Lemma 3 ohne additive Struktur.

### 1.1 Äquivalenz

Fixiere p∈L\S und m. Ist (p,m) bedient, so gibt es j≠j′, beide verschieden von m, und x∈S∩F_mj(p), y∈S∩F_mj′(p) mit x_m=y_m=c. Da p nicht in S liegt und verschiedene Punkte derselben 2-Fläche beide freien Koordinaten wechseln, gilt c≠p_m. Ersetze in p die m-Koordinate durch c und nenne das Resultat a. Es liegt außerhalb L, y_m(a)=p, y_j(a)=x, y_j′(a)=y. Insbesondere k(a)≥2.

Umgekehrt sei a≠p auf der m-Achse durch p und k(a)≥2. Dann y_m(a)=p∉S. Zwei S-Nachbarn müssen daher y_j(a), y_j′(a) für verschiedene j,j′≠m sein. Sie stimmen außerhalb der jeweiligen Koordinatenpaare mit p überein und beide haben den m-Wert a_m. Das ist genau eine Kollision gemäß Schubfach-2 §0.

### 1.2 Identitäten und Ungleichung

- **(I1):** Die Inzidenzen (x,a) mit x∈S und Abstand 1 zählen auf der x-Seite r(q−1)|S|, auf der a-Seite Σ_a k(a).
- **(I2):** Zähle (a,{x,y}) mit zwei verschiedenen S-Nachbarn von a. Jedes S-Paar in einer 2-Fläche zählt zweimal; seine Orientierung ist eindeutig durch die beiden verschiedenen Koordinaten. Folglich Σ_a binom(k(a),2)=2Σ_F binom(u_F,2).
- **(I3):** Für jedes a mit k(a)≥2 gibt es genau r−k(a) Indizes m mit y_m(a)∉S. Die Abbildung (a,m)↦(y_m(a),m) ist nach 1.1 auf die bedienten Paare surjektiv, nicht notwendig injektiv. Daher σ_r≤Σ_{k(a)≥2}(r−k(a))≤(r−2)N≥2. Beide Zeichen sind zu Recht Ungleichungen, keine Gleichheiten im Allgemeinen.
- **(I4):** Aus (I2) folgt für jedes S: k(a)≤1 für alle a genau dann, wenn u_F≤1 für alle F, d.h. S eine Packung ist. Ist S eine Überdeckung, so gilt zusätzlich u_F≥1, also u_F=1 für jede F; das ist genau eine Transversale. Äquivalent: Packung der Größe q^{r−2}, denn für einen festen Typ zerlegen q^{r−2} Flächen L.

**Konkrete Präzisierung Nr. 150:** Die Kurzform im Kernbefund und in Nachtrag 33 „Transversale sind genau die Abstand-3-Codes in L“ ist ohne Zusatz falsch. Eine einelementige Teilmenge von L ist eine Packung (Mindestabstand ≥3 im paarweisen Sinn), aber für q≥3, r≥3 keine Transversale. Ersetze sie durch: „Packungen sind genau die Teilmengen mit paarweisem Hamming-Abstand ≥3; Transversalen sind genau die Packungen der Größe q^{r−2}. Unter den Überdeckungen sind sie genau die Mengen mit k(a)≤1 für alle a.“ Die Definition in §0 und (I4) enthalten diesen Zusatz bereits.

Auch die zwei ergänzenden Fensterungleichungen stimmen: Für Überdeckungen gilt Σ_F(u_F−1)=binom(r,2)e und u_F≤e+1; damit σ≤(r−2)(e+1)binom(r,2)e. Andererseits σ≤r|L\S|≤rq^{r−1}. Bei e>0 und σ/e≥cr³q folgt e+1≥2c r²q/((r−1)(r−2))≥2cq, und e≤q^{r−2}/(cr²).

## 2. Nr. 151: Satz 5 und vc

Definiere den Konfliktgraphen auf S durch Adjazenz genau dann, wenn zwei verschiedene Punkte eine gemeinsame 2-Fläche haben. Unabhängige Mengen sind genau Packungen, und die Komplemente unabhängiger Mengen sind genau Knotenüberdeckungen. Also ist vc(S)=|S|−α(S) exakt die minimale Knotenüberdeckungszahl. Dies setzt keine lineare Hülle und keine Transversale voraus.

Sei P⊆S irgendeine Packung und Z=S\P. Jeder Außenpunkt mit mindestens zwei S-Nachbarn hat höchstens einen P-Nachbarn: sonst wäre deren Hamming-Abstand 2. Er hat also mindestens einen Z-Nachbarn. Zerlege diese Außenpunkte in A₁ (genau einer) und A₂ (mindestens zwei).

Für a∈A₁ existiert genau ein z∈Z und genau ein w∈P, beide Nachbarn von a. Für festes z gibt es höchstens binom(r,2) mögliche w, da z auf so vielen 2-Flächen liegt und jede höchstens einen P-Punkt enthält. Jedes solche Paar hat genau zwei gemeinsame Außenpunkte. Daher |A₁|≤2|Z|binom(r,2)=|Z|r(r−1).

Die Gesamtzahl aller Nachbarinzidenzen mit Z ist |Z|r(q−1), also |A₁|+2|A₂|≤|Z|r(q−1). Folglich

    N≥2 = |A₁|+|A₂|
        ≤ (|A₁|+|Z|r(q−1))/2
        ≤ |Z|r(q+r−2)/2.

(I3) ergibt σ_r≤|Z|r(r−2)(q+r−2)/2. Wähle P maximaler **Größe** (nicht bloß inklusionsmaximal). Dann |Z|=vc und beide behaupteten Schranken folgen. Keine Annahme an S außer S⊆L.

### 2.1 Lemma 5

Hier sei S eine Überdeckung mit e=|S|−q^{r−2}≥0.

1. Jede Packung enthält höchstens einen Punkt in jeder der q^{r−2} Flächen eines festen Typs. Also α≤q^{r−2} und vc≥e.
2. Existiert eine Transversale S₀, die τ=|S₀\S| minimiert, so ist S∩S₀ eine Packung der Größe q^{r−2}−τ. Damit vc≤e+τ. Existiert keine Transversale, ist τ=∞ und diese Teilungleichung trivial.
3. Wähle für jede Fläche F einen zu behaltenden S-Punkt x_F. Bilde D als Vereinigung aller (S∩F)\{x_F}. Dann |D|≤Σ_F(u_F−1)=binom(r,2)e. S\D enthält in jeder Fläche höchstens einen Punkt, ist also eine Packung. Dass ein anfangs ausgewählter x_F möglicherweise in einer anderen Fläche entfernt wird, ist unschädlich: Es wird keine Überdeckung von S\D verlangt.

Damit exakt e≤vc≤min(e+τ,binom(r,2)e). Satz 5 gilt in nichtlinearen Hüllen unverändert. Kein versteckter Existenzanspruch für S₀.

## 3. Nr. 152: Folgerung 5.1 und Schärfe

Wenn S eine Transversale S₀ enthält, dann α≥q^{r−2}; mit der allgemeinen oberen Packungsschranke ist α=q^{r−2}, also vc=e. Satz 5 gibt mit g_r=r(r−2)(q+r−2)/2 die behauptete Schranke σ/e≤g_r für e>0.

### 3.1 Punktmodell: unabhängige Verifikation des Schärfenachweises

Sei z∈L\S₀ und S=S₀∪{z}. Dann e=vc=1. In jeder 2-Fläche durch z gibt es genau einen w∈S₀. Die binom(r,2) Paare {z,w} haben je zwei gemeinsame Außenpunkte. Alle diese Außenpunkte sind verschieden: Ein Außenpunkt kann höchstens einen S₀-Nachbarn besitzen, und ein festes Paar hat zwei verschiedene gemeinsame Nachbarn. Umgekehrt muss jeder Außenpunkt mit k≥2 sowohl z als auch einen solchen w als Nachbarn besitzen. Somit N≥2=2binom(r,2)=r(r−1) und k=2 an jedem dieser Punkte.

Auch die Abbildung aus (I3) ist hier injektiv: Hätten zwei verschiedene Außenpunkte a,a′ dasselbe Bild (p,m), lägen sie beide auf der m-Achse von p. Sie müssten beide Abstand 1 von z besitzen. Ein gemeinsamer Abstand-1-Nachbar zweier verschiedener Punkte derselben Achsengeraden liegt selbst auf dieser Achsengeraden (eine Änderung außerhalb m kann die Differenz in m nicht beheben). Deren einziger L-Punkt ist p. Das ergäbe z=p, entgegen p∉S. Folglich

    σ_r(S) = (r−2)N≥2 = r(r−1)(r−2).

Für r=q gilt g_q=q(q−2)(2q−2)/2=q(q−1)(q−2); das Modell erreicht die obere Schranke exakt. Es gilt für jede Hülle bei r=q, sofern sie eine Transversale enthält; es behauptet nicht, dass jede lateinische Hülle eine besitzt. Für die lineare Summenhülle über F_q, q Primzahlpotenz, ist eine solche Transversale für r≤q durch Σx_i=Σg_i x_i=0 mit paarweise verschiedenen g_i gegeben. Jede 2-Fläche trifft sie genau einmal, weil g_i−g_j≠0. Für r=q≥3 existiert z, da |L|=q|S₀|. Somit ist ρ_q^trans in der linearen Klasse genau q(q−1)(q−2).

### 3.2 Matching-Untergrenze

Der Satz 4 des Schubfach-2-Berichts benutzt S=S₀∪P, P=span{v_12,v_34,…,v_(2t−1,2t)}, v_ij=e_i−e_j, t=floor(r/2). Die Richtungen haben disjunkte Träger, dim P=t, und die Linearform g ist auf P nicht null. Daher e=q^{t−1}(q−1).

Für ein Paar {a,a′} des Matchings und m außerhalb dieses Paares ist p=y+βv_am (y∈P, β≠0) durch y und y+βv_aa′ bedient, sofern p∉S. Im Raum Q=P+F_q v_am liegen außerhalb P insgesamt q^t(q−1) Punkte, davon q^{t−1}(q−1) in S₀ (g ist bereits auf P nicht null, also auf jeder P-Nebenklasse gleichverteilt). Es bleiben q^{t−1}(q−1)^2 Löcher.

Zur Verschiedenheit für festes m: Im Quotienten F_q^r/P kann man die Koordinatensummen auf den Matching-Blöcken und die einzelnen ungepaarten Koordinaten als Koordinaten verwenden. Das Bild von v_am hat +1 im Block von a und −1 im Block von m, zwei verschiedene Blöcke. Für verschiedene Matching-Paare (keines enthält m) sind die so erzeugten Quotientengeraden verschieden, auch in Charakteristik 2. Ihre Urbilder Q schneiden sich nur in P. Für verschiedene m sind die bedienten Paare schon durch m verschieden. Deshalb σ≥t(r−2)q^{t−1}(q−1)^2, also σ/e≥floor(r/2)(r−2)(q−1).

Dieser Beweis geht auch bei r=3, t=1: Es gibt dann nur ein Matching-Paar, der Vergleich verschiedener Q entfällt. Das schließt die kleine Reichweitenlücke in der Berufung auf Satz 4 (dessen Aussage erst r≥4 nennt).

Zusammen mit dem Punktmodell ergibt sich die behauptete max-Untergrenze. Bei geradem r=o(q) ist der Quotient obere/Matching-Untergrenze (q+r−2)/(q−1)=1+(r−1)/(q−1)=1+o(1). Für r=4 sind die Grenzen 4(q−1) und 4(q+2) wie behauptet (q≥4 in der linearen Klasse). Die obere Schranke ist für beliebige Hüllen auf der Transversalklasse gültig; die Matching-Konstruktion verlangt die lineare Hülle. Keine Aussage über die volle Klasse aller Überdeckungen.

## 4. Nr. 153: Folgerung 5.2 und Kriterium

Sei L⊆[q]^{q+1} lateinisch, T eine Überdeckung, b=q^{q−1}, s=|T|−b, h_L=(q−1)b−s. Für jedes p∈L\T und jede Spitze m wähle für jede der q anderen Koordinaten j einen T-Punkt auf F_mj(p). Diese Punkte haben m-Werte verschieden von p_m, also nur q−1 Möglichkeiten. Zwei stimmen im m-Wert überein und liefern eine Kollision. Dies ist der Eingang von Satz 3/Nr. 146 und gilt unabhängig von Linearität.

Jede solche Kollision hat einen festen Dreiertyp {m,j,j′} und liegt in genau binom(q−2,r−3) r-Flachs durch p, deren freie Koordinaten den Dreiertyp enthalten. Daher gilt

    (q+1)h_L binom(q−2,r−3) ≤ Σ_G σ_r(G).

Je r-Typ zerlegen q^{q+1−r} Flachs die Hülle und T; die lokalen Sockelgrößen addieren sich zu q^{q+1−r}q^{r−2}=b, also Σ_G e_G=binom(q+1,r)s über alle Typen. Schnitte sind Überdeckungen ihrer jeweiligen Hüllen. Gelte die Hypothese Σ_G vc_G≤C Σ_G e_G. Aus Satz 5 folgt

    Σ_G σ_r(G) ≤ g_r Σ_G vc_G ≤ g_r C binom(q+1,r)s.

Wichtig: Das ist keine punktweise Schranke vc_G≤Ce_G und keine globale Abschätzung des Supremums ρ_r. Der direkte Beweis von Satz 3 erlaubt die gewichtete Summe; ein punktweises Einsetzen wäre nicht gerechtfertigt.

Division durch (q+1)binom(q−2,r−3), mit

    binom(q+1,r)/binom(q−2,r−3)
      = (q+1)q(q−1)/(r(r−1)(r−2)),

und Einsetzen von g_r ergibt

    (q−1)b−s ≤ C q(q−1)(q+r−2)/(2(r−1)) · s,
    s ≥ (q−1)b / [1+C q(q−1)(q+r−2)/(2(r−1))].

Die Formel stimmt einschließlich des Endpunkts r=q+1. Bei r=q ist der Faktor (q+r−2)/(2(r−1))=1. Bei C=1 liefert sie exakt die in §3.1 genannte Schranke (q−1)b/[1+q(q−1)], asymptotisch b/q. Für C≥1 gilt bei r=q asymptotisch b/(Cq), auch für q-abhängiges C.

### 4.1 Z-T aus dem mittleren Packungsabstand

Für jedes q≥3 ist s>0: Wäre s=0, dann wäre T eine Transversale und nach (I4) kollisionsfrei, obwohl die Schubfachzählung für jedes Loch eine Kollision erzwingt und h_L=(q−1)b>0 ist. Deshalb ist die Summe der lokalen Überschüsse positiv und C=Σvc_G/Σe_G definiert, C≥1.

Sei nun r=r(q)≤q mit r→∞ und C=o(r). Schreibe D=1+Cq(q−1)(q+r−2)/(2(r−1)). Dann

    D/q³ = 1/q³ + (C/(r−1)) · (q−1)/q · (q+r−2)/(2q) → 0.

Somit

    s/(b/q²) ≥ q²(q−1)/D → ∞.

Die Folgerung Z-T stimmt. Für uniformes Z-T über alle zulässigen T und Hüllen muss die Voraussetzung C=o(r) uniform über diese Klasse gelten (oder äquivalent für jede zulässige Folge, mit entsprechend spezifiziertem r). Für eine einzelne Folge liefert die Rechnung Z-T entlang dieser Folge. Aus endlich vielen gemessenen vc/e≤2 folgt diese Voraussetzung nicht.

### 4.2 Oberste Stufe ohne Satz 5

Für eine Packung P in der oberen Hülle r=q+1 sind die äußeren Abstand-1-Kugeln disjunkt. Nach (I1) gilt (q+1)(q−1)|P|≤(q−1)q^q, also α(T)≤q^q/(q+1)=b−b/(q+1). Folglich vc(T)≥s+b/(q+1).

Wenn vc(T)≤Cs, dann zwingt dies C>1 und s≥b/((C−1)(q+1)). Für C=o(q) ergibt s/(b/q²)≥q²/((C−1)(q+1))→∞. Das ist die behauptete oberste-Stufe-Folgerung; sie verlangt ebenfalls die entsprechende Uniformität, wenn Z-T uniform behauptet wird. Die triviale Schranke vc≤binom(q+1,2)s genügt nicht dafür.

## 5. Unabhängige Rechnung (nur zusätzliche Kontrolle)

Python-Standardbibliothek, keine Solver, kein Zufall. Vollständige Enumeration aller 512 Teilmengen der Summenhülle über Z/3Z mit r=3; Packungsmaximum durch vollständigen Vergleich mit allen Packungen; unabhängige direkte Kollisionszählung über 2-Flächen und Vergleich mit der Kugelzählung. Außerdem vier explizite Punkt-/Matching-Modelle, darunter ein Schärfebeispiel r=q=5 und der Randfall r=3 der Matching-Konstruktion. Die allgemeinen Aussagen oben sind Handbeweise; diese endliche Kontrolle ersetzt sie nicht und testet nicht sämtliche nichtlinearen Hüllen.

Ausgeführter Befehl: `python stufe4_check.py > stufe4_raw.txt`.

### Code (unverändert)

```python
from itertools import product, combinations
from math import comb
from collections import Counter


def data(q, r):
    X = list(product(range(q), repeat=r))
    L = {x for x in X if sum(x) % q == 0}
    A = set(X) - L
    def change(a, i):
        y = list(a)
        y[i] = (y[i] - sum(a)) % q
        return tuple(y)
    B = {a: tuple(change(a, i) for i in range(r)) for a in A}
    def key(x, i, j):
        return (i, j, tuple(x[k] for k in range(r) if k not in (i, j)))
    F = {}
    for x in L:
        for i, j in combinations(range(r), 2):
            F.setdefault(key(x, i, j), set()).add(x)
    return L, B, F, key


def check(q, r, S, D, alpha):
    L, B, F, key = D
    k = {a: sum(y in S for y in ys) for a, ys in B.items()}
    u = [len(f & S) for f in F.values()]
    served_ball = {(y, m) for a, ys in B.items() if k[a] >= 2
                   for m, y in enumerate(ys) if y not in S}
    served_direct = set()
    for p in L - S:
        for m in range(r):
            seen = set()
            for j in range(r):
                if j == m:
                    continue
                i0, i1 = sorted((m, j))
                vals = {x[m] for x in F[key(p, i0, i1)] & S}
                if seen & vals:
                    served_direct.add((p, m))
                seen |= vals
    assert served_ball == served_direct
    assert sum(k.values()) == r * (q-1) * len(S)
    assert sum(comb(v, 2) for v in k.values()) == 2*sum(comb(v, 2) for v in u)
    n2 = sum(v >= 2 for v in k.values())
    sig = len(served_direct)
    assert sig <= sum(r-v for v in k.values() if v >= 2) <= (r-2)*n2
    assert (max(k.values()) <= 1) == (max(u) <= 1)
    vc = len(S) - alpha
    assert 2*n2 <= vc*r*(q+r-2)
    assert 2*sig <= vc*r*(r-2)*(q+r-2)
    e = len(S) - q**(r-2)
    if min(u) >= 1:
        assert e <= vc <= comb(r, 2)*e
        assert (e == 0) == (max(k.values()) <= 1)
    return e, vc, n2, sig, min(u) >= 1

q, r = 3, 3
D = data(q, r)
L = sorted(D[0])
subs = [frozenset(x for i, x in enumerate(L) if mask >> i & 1)
        for mask in range(1 << len(L))]
packings = [P for P in subs if all(sum(a != b for a,b in zip(x,y)) >= 3
                                  for x,y in combinations(P, 2))]
coverings = 0
strict = 0
for S in subs:
    alpha = max(len(P) for P in packings if P <= S)
    e, vc, n2, sig, cover = check(q,r,S,D,alpha)
    coverings += cover
    strict += sig < (r-2)*n2
print(f'q={q} r={r}: subsets={len(subs)}, packings={len(packings)}, coverings={coverings}, strict_sigma_bound={strict}; all assertions passed')
for q, r, t in [(3,3,0),(5,5,0),(7,4,2),(11,3,1)]:
    D = data(q,r)
    L = D[0]
    P0 = {x for x in L if sum(i*x[i] for i in range(r)) % q == 0}
    assert len(P0) == q**(r-2)
    assert all(len(f & P0) == 1 for f in D[2].values())
    if t == 0:
        S = P0 | {min(L-P0)}
    else:
        P = {tuple(v for a in coeff for v in (a,(-a)%q)) + (0,)*(r-2*t)
             for coeff in product(range(q),repeat=t)}
        S = P0 | P
    e,vc,n2,sig,cover = check(q,r,S,D,len(P0))
    assert cover and e == vc
    if t == 0:
        assert sig == r*(r-1)*(r-2)
        assert sig*2 == e*r*(r-2)*(q+r-2)
    else:
        assert e == q**(t-1)*(q-1)
        assert sig >= t*(r-2)*q**(t-1)*(q-1)**2
    print(f'q={q} r={r} t={t}: e={e}, vc={vc}, N_ge2={n2}, sigma={sig}; all assertions passed')

```

### Rohausgabe (unverändert)

```text
q=3 r=3: subsets=512, packings=22, coverings=214, strict_sigma_bound=382; all assertions passed
q=3 r=3 t=0: e=1, vc=1, N_ge2=6, sigma=6; all assertions passed
q=5 r=5 t=0: e=1, vc=1, N_ge2=20, sigma=60; all assertions passed
q=7 r=4 t=2: e=42, vc=42, N_ge2=588, sigma=1008; all assertions passed
q=11 r=3 t=1: e=10, vc=10, N_ge2=130, sigma=120; all assertions passed
```

## 6. Abnahmevorschlag

Nr. 150–153 auf B setzen, mit der genannten Korrektur der Kurzform zu Nr. 150 und den Reichweitenangaben zu Nr. 152/153. Die ursprüngliche Fable-Rechnung wurde nicht erneut ausgeführt; die hier dokumentierte unabhängige Kontrollrechnung ist vollständig wiedergegeben. Keine Höherstufung der Stabilitätsvermutung und keine Behauptung, Z-T sei bewiesen.
