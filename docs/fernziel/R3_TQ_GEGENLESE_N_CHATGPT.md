# Auftrag P — unabhängige Gegenlese von N (D3′/D4′)

**Ergebnis: alle sechs Prüfpunkte korrekt.** Die Konstante `3,007503` für `q ≥ 100000` und die zertifizierten Schwellen `4598` (exakter Nenner), `6893` (grober Nenner) bleiben bestehen. Keine Statusänderung im Repo.

## 0. Lesebasis und Prüfrahmen

Repo `Justus42/covering-arrays-theory`, `main`, fixierter Commit [`0717bcec8e23a93c2a7bf1e2d89efd729d75eff5`](https://github.com/Justus42/covering-arrays-theory/commit/0717bcec8e23a93c2a7bf1e2d89efd729d75eff5). Alle Pfade relativ zu `docs/fernziel/`.

| Datei | Lesebereich | Blob-SHA |
|---|---|---|
| `AUFTRAG_R3_TQ_GEGENLESE_N.md` | vollständig | `91e8044d165c7d79c904d6eac84187aa6453fe8c` |
| `R3_TQ_STABILITAET_D4_CHATGPT.md` | N1–N6, Prüfteil | `1206a678bbb9e093c876902cebf448a39ddd5bdd` |
| `R3_TQ_KONSTANTE_OPT_CHATGPT.md` | §1, §5 | `f483c65c6ca64625ffbbda818818f4756600187c` |
| `R3_TQ_STABILITAET_CHATGPT.md` | S1–S4 | `dc5475c924f7a7c6b2f97a76d8f14ace6f802744` |
| `R3_TQ_M3_ABSCHLUSS_CHATGPT.md` | §2, L1–L10 | `88f3c8c79edde7dd226136671d78d8014a1ccce3` |
| `claude/R3_TQ_DICHOTOMIE_FABLE.md` | Q1–Q4, Rahmen | `5356487aabd6a1a697bec50e3badfb3e58f85f84` |
| `R3_TQ_M_N_ABNAHME_CLAUDE.md` | Vergleich zu N, erst nach eigener Prüfung und Rechnung abgerufen | `3c1f04be5b65448ddf607eded53228b2c936424a` |

Keine Literaturrecherche, keine Repo-Änderung, keine Kombination mit M. Die symbolische Prüfung ist in der Reihenfolge des Auftrags durchgeführt. Der Liefercode wurde nicht ausgeführt; die unten angehängte eigene Rechnung benutzt eine andere Dreieckszählung und eine ganzzahlige Polynomdarstellung für das Integral. Die endlichen Tests sind Kontrollen, nicht der Beweis der universellen Aussagen.

## 1. N1c — korrekt

An einem schwachen Knoten `v ∈ B` zählt `m_i` die Zeilen mit `i` weiteren A-Knoten. Die Anzahl der A-Nachbarinzidenzen ist `m₁+2m₂`; jede der `d` verschiedenen A-Kanten kommt mindestens einmal vor. Also `R_v=m₁+2m₂−d≥0`. Die B-Nachbarn sind höchstens `2m₀+m₁` verschiedene Nachbarn. Deshalb

```
a+b ≤ d+2m₀+m₁ = 2d+2m₀+R_v−2m₂ ≤ 2d+2m₀+R_v.
```

Jede A-B-Kante besitzt genau einen B-Endpunkt, auch wenn sie in vielen Zeilen vorkommt. Jede Zeile vom Typ 1 oder 2 besitzt genau zwei A-B-Inzidenzen. Daher ist **Σ_B R_v = 2(s₁+s₂)−E_AB = R** exakt, nicht nur eine Schranke. Analog wird jede Typ-0-Zeile bei drei B-Endpunkten erfasst, jede andere bei keinem: `Σ_B m₀=3s₀`.

Für die Produktmaximierung kann die Summe auf `t` erhöht werden. Bei `t≤h/4` ist die gleichmäßige Aufteilung zulässig; darüber liegt das Maximum bei kleinerer Komponente `h/8`. Die Ableitungen der beiden Teile von `g` sind `t/2` bzw. `h/8`; sie stimmen am Übergang überein. Somit ist `g` monoton und `h/8`-Lipschitz. `g(2d)≤d²` folgt unmittelbar aus der allgemeinen Produkt-Summen-Schranke. (Die strenge Definition von B schadet nicht, da die Maximierung eine abgeschlossene Obermenge benutzt.)

Einsetzen von `t=2d+2m₀+R_v` und Summieren liefert N1c genau. Keine fehlende Multiplizität.

## 2. N1d–N1h — korrekt

Für `v∈M` sind beide Grade höchstens `h`, der kleinere unter `3h/4`. Die Funktion `ab/(a+b)` ist in beiden Komponenten monoton, also höchstens `3h/7`. Folglich ist der Produktdefizitsummand mindestens `(h/2−3h/7)(a+b)=h(a+b)/14`.

Für die Nachbarn eines B-Knotens gilt `d_H+d_M≤2r_A`, `d_H≤2r_H`, daher

`(d_H+d_M)²−d_H²=(d_A+d_H)d_M≤(2r_A+2r_H)d_M`.

Die Summe der `d_M` über B ist höchstens `D_M`. Jede A-A-Kante außerhalb H-H hat mindestens einen M-Endpunkt; dieser hat höchstens `2r_A` A-Nachbarn und mindestens `h/4` Gesamtgrad. Daher N1d. Zudem ist `d_H≤2r_H` und die Zahl der B-H-Kanten höchstens `2s`, also `B_H≤4r_Hs`. H-H-Kanten sind auf drei Klassenpaare verteilt, somit `E_HH≤3r_H²`.

Die A-Gradsumme ist `2(s₁+s₂)−R+2E_AA`. Addiert man das schwache Produktkonto N1c und subtrahiert `3s`, ergibt sich

`X≤hs+hE_AA+B_A−3s−F_H−F_M−hs₀/4−3hR/8−hs₃`.

Die beiden Zusatzkosten beim Ersetzen von A durch H summieren sich zu höchstens `(8r_A+2r_A+2r_H)D_M=C_A D_M`. Unter der angegebenen Bedingung ist dies höchstens `(1−σ)F_M`. Damit bleibt `σF_M` in N1g übrig.

N1h ist eine **alternative** Rechnung: Man schreibt `P_M=hD_M/2−F_M`, bezahlt aus `−F_M` nur die Kosten `(2r_A+2r_H)D_M` und lässt den übrigen negativen Betrag weg. Übrig bleiben `hD_M/2`, `3hs₀/4`, `hR/8`. Diese sind einzeln höchstens das `28/3`-, `3`- bzw. `1/3`-Fache der jeweiligen verschiedenen Komponenten `3F_M/4`, `hs₀/4`, `3hR/8` von `L`. Daher ist ihre **Summe** höchstens `(28/3)L`. Die Verwendung von `hD_M/2≤7F_M` ist eine obere Schranke, keine zweite Ausgabe eines Defizitbudgets; es wird nicht N1g und N1h addiert. Beide Aussagen gelten unabhängig für dasselbe X. Kein Doppelkonto.

## 3. N2 / D3′ — korrekt

Aus `m_v−1≥ceil(h/8)−1` bzw. `ceil(3h/4)−1` und Klassenüberschuss k folgt N1a. Bei `q≥4592` und `q/2≤k<q` sind die Quotienten höchstens `8k/(k−7)<9` und `4k/(3k−1)<2`. Für `q≤k≤13q/4`, h=q, sind die Quotienten höchstens `(13q/4)/(q/8−1)<27` und `(13q/4)/(3q/4−1)<5`. In `q≤k<11q/10` liefern die entsprechenden Quotienten mit `11q/10` im Zähler `<9` und `<2`. Diese Vergleiche sind am kleinsten q am ungünstigsten. Also stimmen alle drei Tabellenzeilen `(8,1)`, `(26,4)`, `(8,1)`.

Die Finanzierung mit σ=0 ist zulässig: im unteren Bereich `h≥q/2≥2296>1148`, im oberen `h=q≥4592>3752`. Aus N1g folgt nach Weglassen der Verluste N2a. Im unteren Bereich ist der erste Term `1+k/q+1/k+1/q≤1+k/q+3/q`. Die anderen beiden sind zusammen höchstens `6/q+6/q²`; also insgesamt höchstens `1+k/q+10/q`. Im schmalen oberen Bereich sind sie höchstens `3/q+2/q=5/q`. Im großen oberen Bereich sind sie höchstens `48/q+26/q=74/q`, und `1+10/11+74/q<2` bei q≥4592.

L1/L2 decken die äußeren Bereiche bis `q/2` und ab `3q` ab (L1 benötigt hier nur q≥6). Insbesondere `W≤(2+10/q)qk` für jeden aktiven Schnitt. L6 benutzt `Z≥0`, sodass

`ρ ≥ [q/(q+2)](3−W/(qk)) ≥ (q−10)/(q+2)=1−12/(q+2)≥1−12/q`.

D3′ gilt uniform; keine Annahme der Güte eines Schnitts ist hier benutzt.

## 4. N3a–N3d — korrekt

S2a folgt aus `W=3qk−ρqk−6T/(q+2)`, `T≤qk`. Für einen guten Schnitt ist daher `W≥(2−ε−6/q)qk`. Mit L1 erhält man `k+1≥(2−ε−6/q)q/3`; bei U=1/27 ist `2−U−6/q>3/2+3/q`. Mit L2 erhält man `k/q≤(3/2)/(1/2−U−6/q)≤13/4` (Nenner positiv). Am unteren Endpunkt q=4592 ist die letzte rechte Zwischenzahl exakt `92988/28619<13/4`. Der Bereich `k≥11q/10` ist mittels N2 ausgeschlossen (`1+10/11+74/q<2−U−6/q`). Die anderen beiden N2-Bereiche ergeben `x≥1−u` bzw. `1/x≥1−ε−11/q≥1−u`. Die Abschätzung `1/(1−u)≤1+2u` gilt für u≤1/2.

Nach Umstellung auf h=q gilt bei `x≤1/(1−u)` wieder `r_A≤8,r_H≤1`; beispielsweise ist bei q=4592 und maximalem x der erste Quotient `20664/2483<9`, der zweite `<2`. Damit q≥56C_A, einschließlich Gleichheit bei q=4592 und C_A=82.

N1g und S2a ergeben ohne Verlust der linearen Reserve:

```
L ≤ q(q+k)+3q+s−X
  ≤ q²(1−x+εx)+(4+7x)q
   = fq²−(9x−4)q.
```

Hier ist `9x−4>0`, also `0≤f≤(2−u)u`. Aus N1h und `B_H−3s≤s` folgt N3c. Beim ungünstigen Endpunkt ist die Marge der angegebenen Untergrenze gegenüber 1 exakt `55162585/261110304>0`. Das Produkt eines H-Knotens ist höchstens q²; also existieren mindestens zwei. Die H-Gradsumme ist höchstens `2s+6`, da jede Zeile höchstens zwei Kanteninzidenzen H-Komplement liefert und E_HH≤3. Drei H-Knoten hätten mindestens `9q/2` Grade. Der normierte Abstand der oberen Gradsummenschranke von 9/2 ist am ungünstigen Endpunkt `12589/29848>0`. Also genau zwei, verschiedene Klassen.

**Rücksetzen:** Für `d_a,d_b≤q/4` gilt `d_ad_b≤q(d_a+d_b)/8`, daher zunächst `F_H≥3qD_*/8` und `D_*≤8fq/3`. Unabhängig davon ist `Σ d_ad_b≤D_*²/4` (nichtnegativ, Produkt-Summen-Schranke). Jetzt erst wird die bereits bewiesene obere Schranke für D_* eingesetzt:

`F_H≥qD_*/2−D_*²/4≥(1/2−2f/3)qD_*≥4qD_*/9`.

Denn `(2−U)U=53/729<1/12`. Mit der unverbrauchten Reserve aus N3b folgt `D_*≤(9/4)fq−(9/4)(9x−4)≤(9/4)fq−2`. Das ist zirkelfrei und gilt auch ohne Ganzzahligkeitsargument. Es wird keine bereits gewünschte verbesserte Schranke als Voraussetzung benutzt.

## 5. N3e/f und N4 — korrekt

In einer H-Klasse verbraucht die starke Ebene mindestens `q−D_*−1` Überschuss (`m≥a,b`). Ihr Rest ist daher höchstens `k−q+D_*+1≤bq−1≤bq`. Dieser Rest begrenzt sowohl die Zahl der Nichtsingletons als auch die Zahl der Zweier in der Klasse außerhalb der H-Ebene.

In der L-Klasse sehen beide H-Ebenen gemeinsam mindestens `q−d_xz−d_yz` z-Werte. Die **gesamte** Schnittgerade hat höchstens `m_X−a_X+1≤k−q+d_xy+2` Punkte, weil `m_X≤k+1`. Auf der Geraden entspricht jedem Punkt genau ein z-Wert. Auch wenn einige dieser z-Werte gar nicht im gemeinsamen Projektionsbereich liegen, ist das Entfernen aller nur eine Vergröberung. Es bleiben mindestens `q−D_*−(k−q)−2` Werte in I. Jeder trägt zwei unterschiedliche Punkte, von denen einer ausschließlich auf X*, einer ausschließlich auf Y* liegt. Für jedes `m_z≥3` in I wird über das erste Überschussexemplar hinaus mindestens ein weiteres benötigt. Höchstens `k−|I|` Werte werden deshalb verworfen. Die verbleibende Zahl ist mindestens `2|I|−k ≥ q−2D_*−3(k−q)−4`. Mit N3d fällt die additive 4 exakt weg. N3f gilt somit für strukturierte Zweier im Sinne von Q2, nicht nur für abstrakte Projektionsprofile.

Nach Ausmultiplizieren sind b und ℓ für u≤U fallend in x: die Steigungen sind `−5/4+9u/4` bzw. `−3/2+9u/2`. Bei x=1−u ergibt dies die beiden angegebenen Koeffizienten von D4′-R. Die L-Rolle ist eindeutig, da die Summe ihrer Verlustschranke und der H-Restschranke kleiner als q ist (`(6+7/2)U<1`).

Für t₃: Ein strukturierter Punkt befindet sich auf genau einer H-Ebene und einem L-Zweier; die dritte Ebene liegt in der anderen H-Klasse und außerhalb ihrer starken Ebene. Die Zahl der Punkte auf Nichtsingleton-Restebenen ist je H-Klasse höchstens zweimal deren Restüberschuss, da `m≤2(m−1)` für `m≥2`. Daher `t₃≤4bq`. Für ν kommen höchstens q L-Ebenen, zwei starke und je bq Restebenen hinzu. Damit `ν≤q+2+2bq`.

Die `2str` strukturierten Punkte liefern je eine gemischte Kirsche. Bei j_p=2 ist ihre ungemischte Zahl 0, bei j_p=3 höchstens 2; gegenüber der pauschalen Schranke j_p spart man also mindestens 2 bzw. 1. Daher `nzh≤Σj_p−4str+t₃=3k+ν−4str+t₃`. Mit N3e/f folgt

```
zh−nzh ≥ 6str−3k−ν−t₃
       ≥ q[2−27(x−1)−81f/2]−2
        = q[−23/2+(27/2−81u/2)x]−2.
```

Die Steigung in x ist positiv. Einsetzen von x=1−u ergibt N4b. Die direkte Division des Koeffizienten durch x>0 ist monoton steigend in x und ergibt bei x=1−u `θ_N=27/2−81u/2−23/(2(1−u))`. Insbesondere θ_N(0)=2 und θ_N(1/27)=3/52. N4c benutzt dieselbe Reserve −2 und normiert sie nicht versehentlich als −2k.

## 6. N5/N6 — korrekt

Q1 gilt, weil H und Z disjunkt sind (q≥4592). In echten Arrays ist der Flächenüberschuss über alle Flächen `Jd`; daher `Σ_N m_F≤2Jd=6K/q`. Die Anzahl guter aktiver Schnitte ist höchstens `K_g/((1−u)q)`. Q2b und N4c geben somit N5s Ausgangsungleichung.

Setze `p=K_b/K`, `A=θ−(6+2/(1−u))/q` und `B=6(1+1/q)`. Dann `Bp≥A(1−p)`. Ist A>0, ist `p≥A/(A+B)≥A/(6+θ)`, weil `A+B=6+θ−2/((1−u)q)>0` und ≤6+θ. Ist A≤0, gilt `p≥0≥A/(6+θ)`. Also in beiden Fällen

`p≥g(u)−(6+2/(1−u))/((6+θ)q)≥g(u)−27/(20q)`.

Der letzte Vergleich folgt schon aus `θ>0` und `(6+2/(1−U))/6=35/26<27/20`. Die Funktion θ ist streng fallend, ebenso g; `g(0)=1/4`, `g(U)=1/105`.

Für einen aktiven Schnitt setze `y=ρ−1`. Sein negativer Teil kostet nach D3′ höchstens 12/q, sein positiver Teil hat den gewichteten Mittelwert `∫₀^∞ Pr_k(y>ε)dε`. Begrenzung auf `0<ε≤U−16/q` und N5 liefern N6s erste Schranke; der fehlende Abschnitt `[0,16/q]` kostet höchstens 4/q, die N5-Fehlerfläche höchstens `27U/(20q)=1/(20q)`. Insgesamt also genau `321/(20q)`. Die eventuellen Gleichheiten an einer Schwelle ändern das Integral nicht. Neutrale Schnitte haben Gewicht null.

Für die unabhängige Rechnung habe ich g algebraisch zu

`g(u)=(4−108u+81u²)/(16−120u+81u²)`

umgeformt. Bei `u=j/(27·10000)` wurden ausschließlich ganzzahlige Zähler und Nenner verwendet. Jeder rechtsseitige Summand wurde auf das Raster 10^−14 nach unten abgerundet. Da g abnimmt und positiv ist, ist der resultierende Wert eine zertifizierte rationale Untergrenze, nicht lediglich eine numerische Approximation.

Aus Q4 folgt mit `a(q)=I_−−321/(20q)` nach Division durch q³ der exakte Nenner

`(1/3−a(q)/6)(1+3/q+2/q²)+(q+1)/q³`.

Er ist positiv und fällt, da a wächst, `1/3−a/6>0` bleibt und beide geometrischen Faktoren fallen. Der Zähler `1−1/q` wächst. Der vereinfachte Nenner ist tatsächlich eine Obergrenze des exakten, weil die Zusatzterme höchstens `(1/3)(3/q+2/q²)+(q+1)/q³≤3/q` sind. Auch der vereinfachte Quotient wächst. Die globale Q4-Einsetzung betrifft echte Arrays; bei Mehrfachzeilen kann vor Anwendung auf die Punktmenge dedupliziert werden, was die Untergrenze für die ursprüngliche Zeilenzahl nicht schwächt.

**Exakte Nachrechnung:**

- `I_−=8825611324222603/1687500000000000000`.
- `a(100000)=8554767574222603/1687500000000000000`, dezimal nach unten `0,005069491895`.
- Grober Quotient bei 100000: `10124898750000000000/3366748982425777397`, nach unten `3,007322`.
- Exakter Quotient bei 100000: `16874831250000000000000000000/5610910379114248903011775799`, nach unten `3,007503`.
- Grob: bei 6892 nicht über 3, bei 6893 strikt über 3. Exakt: bei 4597 nicht über 3, bei 4598 strikt über 3. Vollständige rationale Vergleiche siehe Rohoutput.

Die Monotonie und der Vergleich an den aufeinanderfolgenden ganzen Schwellen genügen für die Minimalität innerhalb genau dieser zertifizierten Formel. Keine Aussage über die tatsächliche früheste Schwelle für CAN.

## 7. Prüfpflicht: eigene Konstruktionen, Code und Rohoutput

Die Zufallstests starten mit lochfreien Transversalen und verwenden zusätzlich zufällige Punkte bzw. mehrere zufällige Hub-Ebenen in allen drei Richtungen. N1g/h werden nur unter ihrer jeweils tatsächlichen Größenbedingung getestet; es gibt 24 nichtvakuose Tests mit M≠∅ bei beiden Finanzierungsstufen. D3′ wird nur in seinem gültigen q-Bereich geprüft.

Für D4′ wurden drei eigene große Punktmengen direkt aus einem Inzidenz-Bauplan erzeugt (keine S₂/S₃-Listen, keine bloße Umbenennung oder Addition weniger Punkte zu einer solchen Liste): eine mehrfach belegte Schnittgerade mit 14, 23 bzw. 26 Punkten, zwei unabhängig zufällig surjektive Arme und je nach Variante keine, transversalartige oder gekreuzte Reparatur der fehlenden Koordinatenwerte. Die Schnittgeradenmultiplikität ist bei allen drei wesentlich größer als bei S₂/S₃. Die dritte Menge erzeugt zusätzlich 21 Restüberschuss und 36 strukturierte Punkte mit j_p=3. Die drei Beispiele teilen aufgrund der zu prüfenden Stabilitätsaussage selbstverständlich die grobe Zwei-H-Ebenen-Struktur; sie sind keine behaupteten neuen asymptotischen Profiltypen. Getestet werden jeweils eine kleine zulässige Toleranz und U=1/27. Alle drei sind tatsächlich gut (siehe `min u`).

Transparenz zur Konstruktion: Bei der ersten Ausführung war für den dritten Test der Schnittgeradenblock versehentlich zu klein gewählt (L=5, d=21, sodass keine Surjektion des Arms auf das Komplement möglich war). Die Konstruktionsassertion `len(p)>=n` stoppte vor dem dritten Test. Das ist kein Scheitern einer N-Ungleichung. Der dritte Bauplan wurde mit L=26 und gekreuzter Reparatur korrekt konstruiert; die unten angehängte vollständige Ausführung ist erfolgreich. Keine Anpassung einer geprüften N-Ungleichung, keine Suche nach einem neuen Beweis.

### Eigener ausgeführter Python-Code

```python
from fractions import Fraction as F
from random import Random
from collections import Counter, defaultdict
from itertools import combinations
rng=Random(972026)
U=F(1,27)
coverage=Counter()

def check(q,S,label='',test_good=False):
    planes=defaultdict(list)
    for p in S:
        for i in range(3): planes[i,p[i]].append(p)
    assert len(planes)==3*q
    nbr={v: {(j,p[j]) for p in ps for j in range(3) if j!=v[0]} for v,ps in planes.items()}
    deg={v:tuple(sum(w[0]==j for w in ns) for j in range(3) if j!=v[0]) for v,ns in nbr.items()}
    m={v:len(ps) for v,ps in planes.items()}
    E={(v,w) for v,ns in nbr.items() for w in ns if v[0]<w[0]}
    # Count projected triangles from edges between classes 0 and 1 only.
    T=sum(len(nbr[v]&nbr[w]) for v,w in E if v[0]==0 and w[0]==1)-len(S)
    s=len(S); k=s-q
    if not k: return
    X=sum(a*b-m[v] for v,(a,b) in deg.items()); W=X-3*T
    rho=F(3*q*k-X,q*k)+F(3*T,(q+2)*k)
    assert 0<=T<=q*k and 0<=W<=X<=3*q*k
    for h in sorted({min(q,k+1),q}):
        A={v for v,(a,b) in deg.items() if min(a,b)*8>=h}
        H={v for v,(a,b) in deg.items() if min(a,b)*4>=3*h}
        M=A-H; B=set(m)-A
        ra=max(sum(v[0]==i for v in A) for i in range(3)); rh=max(sum(v[0]==i for v in H) for i in range(3))
        si=Counter(sum((i,p[i]) in A for i in range(3)) for p in S)
        ea=sum(v in A and w in A for v,w in E); eh=sum(v in H and w in H for v,w in E)
        R=2*(si[1]+si[2])-sum((v in A)!=(w in A) for v,w in E)
        rvsum=m0sum=0; BA=BH=0
        for v in B:
            ds=len(nbr[v]&A); dh=len(nbr[v]&H)
            cnt=Counter(sum((j,p[j]) in A for j in range(3) if j!=v[0]) for p in planes[v]); rv=cnt[1]+2*cnt[2]-ds
            rvsum+=rv; m0sum+=cnt[0]; BA+=ds*ds; BH+=dh*dh
            a,b=deg[v]; assert rv>=0 and a+b<=2*ds+2*cnt[0]+rv
            assert 8*a*b<=8*ds*ds+h*(2*cnt[0]+rv)
        assert rvsum==R and m0sum==3*si[0]
        P=lambda V:sum(deg[v][0]*deg[v][1] for v in V)
        D=lambda V:sum(sum(deg[v]) for v in V)
        FM=F(h*D(M),2)-P(M); FH=F(h*D(H),2)-P(H)
        assert 8*P(B)<=8*BA+h*(6*si[0]+R)
        assert 14*FM>=h*D(M)
        assert BA-BH<= (2*ra+2*rh)*D(M) and h*(ea-eh)<=8*ra*D(M)
        L0=FH+F(h*si[0],4)+F(3*h*R,8)+h*si[3]
        assert X<=h*s+h*ea+BA-3*s-L0-FM
        coverage['N1c/f']+=1
        coverage['R>0']+=R>0; coverage['M nonempty']+=bool(M)
        for sig in [F(0),F(3,4)]:
            if h*(1-sig)>=14*(10*ra+2*rh):
                L=L0+sig*FM
                assert X<=h*s+h*eh+BH-3*s-L
                coverage['N1g '+str(sig)]+=1
                coverage['N1g '+str(sig)+' M nonempty']+=bool(M)
                if sig:
                    assert X<=P(H)+BH-3*s+F(28,3)*L
                    coverage['N1h']+=1; coverage['N1h R>0']+=R>0
    if q>=4592:
        assert rho>=1-F(12,q); coverage['D3prime']+=1
    if not test_good:return
    eps=max(F(1,q),rho-1+F(1,q)); u=eps+F(16,q); assert u<=U
    for u in (u,U):
        x=F(k,q); f=1-x+u*x; b=x-1+F(9,4)*f; ell=3*(x-1)+F(9,2)*f
        assert 1-u<=x<=1/(1-u)<=1+2*u and len(H)==2 and rh==1
        DD=sum(2*q-sum(deg[v]) for v in H)
        assert DD<=F(9,4)*f*q-2
        v,w=sorted(H); j=3-v[0]-w[0]
        rest=max(sum(m[z]-1 for z in planes if z[0]==y[0] and z!=y) for y in H)
        def role(p): return tuple(y for y in (v,w) if p[y[0]]==y[1])
        st=[ps for z,ps in planes.items() if z[0]==j and len(ps)==2 and {role(p) for p in ps}=={(v,),(w,)}]
        t3=sum(all(m[i,p[i]]>1 for i in range(3)) for ps in st for p in ps)
        nu=sum(val>1 for val in m.values())
        zh=nzh=0
        for p in S:
            for i,jj in combinations(range(3),2):
                a,c=(i,p[i]),(jj,p[jj])
                if min(m[a],m[c])<2:continue
                if (a in H and m[c]==2) or (c in H and m[a]==2):zh+=1
                else:nzh+=1
        assert rest<=b*q<=q*u*(F(7,2)-F(9,4)*u)
        assert len(st)>=q*(1-ell)>=q*(1-u*(6-F(9,2)*u))
        assert t3<=4*b*q and nu<=q+2+2*b*q
        assert zh-nzh>=k*(F(27,2)-F(81,2)*u-F(23,2)/(1-u))-2
        coverage['D4prime']+=1
    print(label,'q,k,T,rho=',q,k,T,rho,'D*,rest,str,t3,nu,zh,nzh=',DD,rest,len(st),t3,nu,zh,nzh,'min u=',eps+F(16,q))

# Sparse and dense random point sets with guaranteed coordinate coverage.
for _ in range(160):
    q=rng.randrange(3,15); a=list(range(q)); b=a[:]; rng.shuffle(a);rng.shuffle(b)
    S={(i,a[i],b[i]) for i in range(q)}
    S.update(tuple(rng.randrange(q) for _ in range(3)) for _ in range(rng.randrange(1,q*q)))
    check(q,S)
# Large random sets with multiple independently chosen hub sizes and repeats.
for i in range(24):
    q=4592+i*100; S={(j,j,j) for j in range(q)}
    for axis in (0,1,2):
        for center in range(rng.randrange(1,4)):
            for _ in range(rng.randrange(q//10,q)):
                p=[rng.randrange(q) for _ in range(3)];p[axis]=center;S.add(tuple(p))
    check(q,S)
# Independently construct from a three-block incidence prescription:
# a shared line, two surjections onto the complement, and a disjoint transversal
# of the x/y values omitted from the two planes. No S2/S3 point list is used.
for q,L,d,mode in [(4592,14,9,0),(5003,23,0,1),(6007,26,21,2)]:
    z=list(range(L,q)); p=list(range(1,q-d)); n=len(z)
    # Ensure full complement coverage; the off-plane transversal fills any x/y holes.
    assert len(p)>=n
    z1=z[:]; z2=z[:]; rng.shuffle(z1);rng.shuffle(z2)
    z1 += [z1[(i*7)%n] for i in range(len(p)-n)]
    z2 += [z2[(i*11)%n] for i in range(len(p)-n)]
    S={(0,0,i) for i in range(L)}
    S.update((i,0,zz) for i,zz in zip(p,z1))
    S.update((0,i,zz) for i,zz in zip(p,z2))
    tail=list(range(q-d,q)); tail2=tail[::-1]
    if mode==2:
        S.update((i,r+1,(r*19+L)%q) for r,i in enumerate(tail))
        S.update((r+1,i,(r*23+L)%q) for r,i in enumerate(tail2))
    else:
        S.update((i,j,(r*19+L)%q) for r,(i,j) in enumerate(zip(tail,tail2)))
    check(q,S,'block '+str(mode),True)
print('coverage',dict(sorted(coverage.items())))
# Exact Riemann sum computed directly from the polynomial quotient in u.
# g(u)=(4-108u+81u^2)/(16-120u+81u^2).
N=10000; scale=10**14; total=0
for j in range(1,N+1):
    t=27*N
    numerator=4*t*t-108*j*t+81*j*j
    denominator=16*t*t-120*j*t+81*j*j
    total+=scale*numerator//denominator
I=F(total,27*N*scale); print('I',I,'floor sum',total)
B=F(321,20)
def c(q,exact):
    a=I-B/q; b=F(1,3)-a/6
    den=b*F((q+1)*(q+2),q*q)+F(q+1,q**3) if exact else b+F(3,q)
    return (1-F(1,q))/den
for q in (4597,4598,6892,6893,100000):
    print(q,'a',I-B/q,'coarse',c(q,False),'exact',c(q,True),'c>3',c(q,False)>3,c(q,True)>3)
print('first coarse, exact',*[next(q for q in range(4592,7000) if c(q,e)>3) for e in (False,True)])
print('floors at 100000', (I-B/100000)*10**12//1,c(100000,False)*10**6//1,c(100000,True)*10**6//1)

```

### Rohoutput der vollständigen Ausführung

```text
block 0 q,k,T,rho= 4592 4595 4578 6093989243/6058406410 D*,rest,str,t3,nu,zh,nzh= 18 0 4561 0 4580 9122 56 min u= 464092819/48467251280
block 1 q,k,T,rho= 5003 5024 4980 793298069/786256471 D*,rest,str,t3,nu,zh,nzh= 0 0 4936 0 4982 9872 155 min u= 9713267/786256471
block 2 q,k,T,rho= 6007 6031 6023 1991453408/1961219423 D*,rest,str,t3,nu,zh,nzh= 42 21 5932 36 6025 11906 216 min u= 35784298/1961219423
coverage {'D3prime': 27, 'D4prime': 6, 'M nonempty': 190, 'N1c/f': 193, 'N1g 0': 27, 'N1g 0 M nonempty': 24, 'N1g 3/4': 27, 'N1g 3/4 M nonempty': 24, 'N1h': 27, 'N1h R>0': 27, 'R>0': 42}
I 8825611324222603/1687500000000000000 floor sum 141209781187561648
4597 a 13486960257451305991/7757437500000000000000 coarse 46534500000000000000000/15531763039742548694009 exact 54632560367250000000000000000/18210862740196109037686139101 c>3 False False
4598 a 6747892934387764297/3879562500000000000000 coarse 23272312500000000000000/7767564607065612235703 exact 273341119466250000000000000/91113701074029640606217359 c>3 False True
6892 a 8435434561635544969/2907562500000000000000 coarse 17442843750000000000000/5814283315438364455031 exact 46029400962750000000000000000/15329771749187150490206485589 c>3 False True
6893 a 33750563857866402479/11631937500000000000000 coarse 69781500000000000000000/23260499436142133597521 exact 36839552682150000000000000000/12269153607394520854465898797 c>3 True True
100000 a 8554767574222603/1687500000000000000 coarse 10124898750000000000/3366748982425777397 exact 16874831250000000000000000000/5610910379114248903011775799 c>3 True True
first coarse, exact 6893 4598
floors at 100000 5069491895 3007322 3007503
```

## 8. Vergleich mit Claude und Abbruch

Erst nach Abschluss der eigenen symbolischen Prüfung und des eigenen erfolgreichen Testlaufs wurde `R3_TQ_M_N_ABNAHME_CLAUDE.md` abgerufen. Für N stimmen die sechs Urteile mit der dortigen Abnahme überein. Die rationale Riemann-Rechnung und die drei eigenen großen Punktmengen ergänzen die dortigen Kontrollen. Keine Bewertung der Kombination M+N. Die Prüfung deckt alle sechs verlangten Punkte ab; keine neue Optimierung. Tests sind nicht exhaustiv, aber die universellen Ungleichungen sind oben unabhängig symbolisch nachgeprüft. Ein Durchgang beendet.

**N bestätigt: `Δ(q,q+2,q) ≥ 3,007503·q^(q−2)` für `q ≥ 100000`, mit zertifiziertem Überschreiten der Konstante 3 ab `q=4598` (exakter Nenner) bzw. `q=6893` (grober Nenner).**
