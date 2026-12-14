# Gegenlese Kriterium B: Nr. 137–139

**14.12.2026 · unabhängige Gegenlese · Vorschlag für Belegart B, mit Präzisierung zu Nr. 137.** Repo `Justus42/covering-arrays-theory`, `main`, fixierter Lesestand [`e43087eca9b51a018dc68860f6f22aea9648d275`](https://github.com/Justus42/covering-arrays-theory/commit/e43087eca9b51a018dc68860f6f22aea9648d275), Merge #396. Nur gelesen; keine Repo-Änderung. Vorgesehener Ablageort: `docs/fernziel/R3_TQ_GEGENLESE_KRITERIUM_B_CHATGPT.md`.

## 0. Ergebnis und Abnahmevorschlag

| Aussage | Urteil | Vorgeschlagene Belegart |
|---|---|---|
| 138, Satz 5: Codeeigenschaft und Bilanz | korrekt, auch ohne Körper oder Minimalitätsannahme | B |
| 139, Lemma 5a: `A_q(q+2,3) ≤ q^(q+1)/(q+1)` | korrekt; unabhängiger Inzidenzbeweis unten | B |
| 137, Satz 4(a), (b) | korrekt; exakte Zerlegung nach Geradenpaaren, nicht notwendig nach Punktpaaren mit Multiplizität | B |
| 137, Satz 4(c), (d) | beide korrekt; die Decke betrifft ausschließlich den rechten Ausdruck von (c) | B nach Klarstellung |
| 137, wörtliche Lesart `Λ(R) ≥ (s_c+s_c′)/(q−1)` als allgemeine Schranke | falsch; Gegenbeispiel §4 | nicht übernehmen |
| 137, reine Nabenlage | möglich in echten Arrays außerhalb des asymptotischen Fensters; innerhalb des Fensters nicht nachgewiesen | B mit dieser Reichweite; archivierte Messung bleibt Messung |
| 134, Satz 1 | plausibel, elementare Abschätzung stimmt; nur Kurzprüfung gemäß Auftrag | keine Änderung beantragt |
| Kriterium B, Lemma Z, Vermutung K | nicht entschieden | offen |

**Abbruchregel:** Satz 5 trägt. Daher wurden auch Lemma 5a und Satz 4 bearbeitet.

**Lesebasis** (jeweils am genannten Commit): [Auftrag](https://github.com/Justus42/covering-arrays-theory/blob/e43087eca9b51a018dc68860f6f22aea9648d275/docs/fernziel/AUFTRAG_CHATGPT_GEGENLESE_KRITERIUM_B.md), [Fable, Kriterium B](https://github.com/Justus42/covering-arrays-theory/blob/e43087eca9b51a018dc68860f6f22aea9648d275/docs/fernziel/claude/R3_TQ_KRITERIUM_B_FABLE.md), [#379, Lochschnitt](https://github.com/Justus42/covering-arrays-theory/blob/e43087eca9b51a018dc68860f6f22aea9648d275/docs/fernziel/R3_TQ_LOCHSCHNITT_CODEX.md), [#383, Lochschnitt-Kreise](https://github.com/Justus42/covering-arrays-theory/blob/e43087eca9b51a018dc68860f6f22aea9648d275/docs/fernziel/R3_TQ_LOCHSCHNITT_KREISE_CODEX.md), [Gegenlese Starrheit, §5.1–5.2](https://github.com/Justus42/covering-arrays-theory/blob/e43087eca9b51a018dc68860f6f22aea9648d275/docs/fernziel/R3_TQ_GEGENLESE_STARRHEIT_CHATGPT.md), [Abnahme, Nachträge 24 und 26](https://github.com/Justus42/covering-arrays-theory/blob/e43087eca9b51a018dc68860f6f22aea9648d275/docs/fernziel/R3_TQ_ZT_ABNAHME_CLAUDE.md), [archivierte q4-Ausgabe](https://github.com/Justus42/covering-arrays-theory/blob/e43087eca9b51a018dc68860f6f22aea9648d275/scripts/fernziel/kriterium_b/out/q4_CA_328.txt).

## 1. Satz 5 (Nr. 138)

Sei `S` eine Menge von CA-Zeilen, `|S|=B+d`, `B=q^q`, `b=q^(q−1)`, `k=q+1`, `W=[q]^k`. Nach Fixieren einer Spalte seien `T_c` die Schichten, `A=∪T_c`, `δ=|A|−B`. Jede Gerade in W trifft A (Projektionen ohne die fixierte Spalte); jede 2-Fläche trifft jedes T_c (Projektionen mit der fixierten Spalte). Somit `0≤δ≤d` und `|T_c|=b+s_c`, `Σs_c=d`.

Der private Kern P aus #379 §3 besteht genau aus Punkten in A mit einer einzigen Farbe, die außerdem auf jeder ihrer Achsengeraden der einzige A-Punkt sind. Je Richtung gibt es B Geraden; ihre Überschüsse summieren sich zu δ. Auf mehrfach belegten Geraden liegen höchstens 2δ Punkte, denn für u≥2 gilt u≤2(u−1). Die Anzahl mehrfarbiger Punkte ist höchstens `|S|−|A|=d−δ`. Vereinigungsabschätzung über k Richtungen:

```
|P| ≥ B+δ − 2kδ − (d−δ)
    = B−d−(2k−2)δ
    ≥ B−(2q+1)d.
```

Insbesondere P hat Mindestabstand ≥2 in W, und seine Farbschichten `X_c=P∩T_c` partitionieren P.

Definiere M als die Menge aller Kernpunkte, die mit einem **anderen** gleichfarbigen Kernpunkt auf einer 2-Fläche liegen; `μ=|M|`. Bilde den Code aus den vollständigen Zeilen `(c,x)` für `x∈X_c\M`.

- Gleiche Farbe: verschiedene Kernpunkte haben in W Abstand ≥2. Bei Abstand genau 2 lägen sie auf derselben 2-Fläche und beide gehörten zu M. Somit beträgt der Abstand mindestens 3.
- Verschiedene Farben: x und x′ können nicht gleich sein (Einfarbigkeit); sie haben in W Abstand ≥2 (Privatheit). Die unterschiedliche fixierte Spalte addiert 1, also wieder mindestens 3.

Die Abbildung in vollständige Zeilen ist injektiv. Daher

```
A_q(q+2,3) ≥ |P|−μ ≥ B−(2q+1)d−μ.
```

Das ist exakt Satz 5. Der Beweis setzt weder voraus, dass die Schichten selbst Codes sind, noch dass alle A-Punkte privat sind. Für CA-Multimengen kann man vorab vollständige Duplikate entfernen; der Überschuss wird dann höchstens kleiner. Die Aussage gilt in der im Bericht gewählten Mengenfassung.

## 2. Lemma 5a (Nr. 139)

Sei C ein beliebiger q-ärer Code der Länge q+2 mit Mindestabstand ≥3, nicht notwendig linear. Kürze nach der ersten Koordinate in X_a. Jede X_a hat Mindestabstand ≥3 in W. Verschiedene Schichten sind disjunkt; jeder Punkt der Vereinigung `Y_a=∪_{a′≠a}X_{a′}` hat Abstand ≥2 von X_a, ist also ein Loch für X_a. Deshalb `|Y_a|=|C|−|X_a|`.

Jede 2-Fläche enthält höchstens einen Punkt von X_a. Je Orientierung gibt es b Flächen, also exakt `t_a=b−|X_a|≥0` leere Flächen.

**Lochgeraden-Lemma, unabhängig nachgewiesen.** Sei p ein Loch und ℓ eine beliebige Gerade durch p, freie Koordinate i. ℓ ist X_a-leer. Die q 2-Flächen mit freier Koordinate i, welche ℓ enthalten, entsprechen den q übrigen Richtungen. Jede nichtleere davon enthält genau einen X_a-Punkt außerhalb ℓ. Dieser hat genau einen Nachbarn auf ℓ (denselben i-Wert). Zwei verschiedene solcher Punkte können nicht denselben Nachbarn besitzen, da ihr gegenseitiger Abstand sonst höchstens 2 wäre. Umgekehrt kommt jeder von X_a überdeckte Punkt auf ℓ von einem solchen Nachbarn. Also ist die Zahl der leeren Flächen durch ℓ gleich der Zahl der Löcher auf ℓ. Insbesondere gibt es mindestens eine leere Fläche durch jede der k Geraden durch p. Eine 2-Fläche durch p enthält genau zwei dieser Geraden. Damit liegt p in mindestens `ceil(k/2)≥k/2` leeren Flächen. Das ist der hier benötigte Teil von Nr. 123a; eine perfekte Obercode-Hülle wird nicht benutzt.

Zähle nun die Inzidenzen zwischen Y_a und X_a-leeren 2-Flächen. Jede solche Fläche enthält höchstens einen Punkt jeder anderen Farbe (Mindestabstand ≥3 innerhalb der Schichten), insgesamt höchstens q−1 Punkte von Y_a. Schreibe `k′=binom(k,2)=q(q+1)/2`. Dann

```
(k/2)|Y_a| ≤ (q−1)k′ t_a
|Y_a| ≤ q(q−1)t_a.
```

Summieren über alle q Farben liefert `(q−1)|C|≤q(q−1)(B−|C|)`, mithin

```
|C| ≤ qB/(q+1) = q^(q+1)/(q+1).
```

Gilt für jedes ganzzahlige q≥2. Ganzzahlig kann rechts abgerundet werden. Optional stärker für gerades q: mit `L=ceil(k/2)` folgt direkt `|C|≤floor(B k′/(k′+L))`; für ungerades q ist das dieselbe Schranke. Das ist eine zusätzliche elementare Folgerung, kein Literatur-Neuheitsanspruch.

**Reichweite für Vermutung K.** Satz 5 gibt `μ≥B−A_q(q+2,3)−(2q+1)d`. Im Fenster `d≤Cb/q` gilt `(2q+1)d=O_C(b)`. Daher würde K tatsächlich `μ=ω(b)` implizieren. Jedes entfernte Zentrum besitzt einen gleichfarbigen Abstand-2-Nachbarn; folglich ist auch `Σ_c Γ(X_c)≥μ` (Γ zählt die geordneten Abstand-2-Paare). Das entscheidet weder die Verteilung auf bestimmte Farbpaare noch die Kreispackung Λ, und beweist weder Kriterium B noch Lemma Z. Die Schranke von Lemma 5a allein liefert nur eine Defizituntergrenze der Ordnung b. Die im Bericht aus dem Gedächtnis angeführten exakten kleinen Codegrößen wurden hier nicht überprüft und gehen in keinen Beweis ein.

## 3. Satz 4 (Nr. 137)

### 3.1 Teil (a): untere Kollisionsmasse

Schreibe `T=T_c`, `s=s_c`, `ε_j=Σ_ℓ(|T∩ℓ|−1)_+` je Richtung und `ε=Σ_j ε_j`. In Richtung j sind genau `|T|−ε_j` Geraden belegt. Ihre Punkte außerhalb T zählen `q(|T|−ε_j)−|T|`. Über alle k Richtungen:

```
Σ_{y∉T} n_T(y) = (q²−1)|T|−qε.
```

Alle Punkte von `P\T` sind Löcher für T, daher ist die Anzahl der y außerhalb T mit `n_T(y)≥1` höchstens `q²b−|T|−|P\T|`. Mit `binom(n,2)≥(n−1)_+` folgt

```
Γ(T) ≥ (q²−1)|T|−qε−(q²b−|T|−|P\T|)
     = |P\T|+q²s−qε.
```

Wähle zu Richtung j irgendeine weitere Richtung und partitioniere W in die zugehörigen 2-Flächen. In jeder Fläche F mit u≥1 Treffern von T summieren sich die parallelen Geradenüberschüsse zu u minus der Anzahl belegter j-Geraden, also höchstens u−1. Je Orientierung ist `Σ_F(u−1)=s`. Somit `ε_j≤s`, `ε≤ks`. Zusammen mit `|P\T|≥B−(2q+1)d−b−s` ergibt sich exakt

```
Γ(T_c) ≥ (q−1)b−(2q+1)d−(q+1)s_c.
```

### 3.2 Teil (b): exakte Kern-/Naben-Zerlegung

Für jedes y außerhalb T definiere die Menge J_T(y) der Richtungen mit einem T-Treffer. Analog J_X(y) für `X=X_c`. Es gilt `J_X⊆J_T`. Wegen Privatheit jedes Kernpunkts kann eine Gerade, die einen Kernpunkt enthält, keinen Nabenpunkt tragen, nicht einmal aus einer anderen Farbe. Für y∈N_c ist `J_X(y)=∅`. Deshalb ist

```
Γ(T)−Γ(X) = Σ_{y∉T} [binom(|J_T(y)|,2)−binom(|J_X(y)|,2)] ≥ 0.
```

Die Differenz zählt exakt die Geradenpaarereignisse, in denen mindestens eine der beiden Richtungen einen Nabentreffer hat. Kein mehrfach belegter Nabenstrahl wird dabei nach der Zahl seiner Treffer gewichtet. Diese Präzisierung ist wichtig: Es handelt sich nicht im Allgemeinen um die Anzahl aller Punktpaare aus T mit mindestens einer Nabe.

X ist unabhängig. In einer 2-Fläche mit u Kernpunkten sind genau u Zeilen und u Spalten besetzt. Die Zahl der leeren Kreuzungspunkte ist `u²−u`. Jede Orientierung zählt ihre jeweiligen Richtungspaare genau einmal. Also `Γ(X)=Σ_F u_F(u_F−1)`. Fables (b) trägt ohne Korrektur.

### 3.3 Teile (c), (d): Dreiecksschätzwert versus Λ

Setze `R=X_c∪X_c′` mit c≠c′, `s*=s_c+s_c′`, `G=Γ(X_c)+Γ(X_c′)` und `τ_o` die Anzahl der Flächen der Orientierung o mit mindestens drei R-Punkten. Λ ist die Kreispackung aus #383 §3: jede Kreislast wird je benutzter Fläche einmal gezählt, und die Summe der maximalen Lasten je Orientierung ist höchstens 1.

Jede Fläche mit mindestens drei R-Punkten enthält ein Dreieck im Abstand-2-Graphen, weil R unabhängig ist. In einer festen Orientierung sind diese Flächen disjunkt. Wähle je solcher Fläche genau ein Dreieck mit Gewicht 1, alle in derselben Orientierung. Diese Packung hat Kosten 1 und Gewicht τ_o (bei τ_o=0 Gewicht 0). Somit `Λ(R)≥max_o τ_o`.

Sei F markiert, wenn sie mindestens zwei T_c- oder mindestens zwei T_c′-Punkte enthält. Die Zahl der markierten Flächen ist je Orientierung höchstens s*. Eine Fläche mit höchstens zwei R-Punkten trägt zu G höchstens 2 bei, und wenn sie etwas beiträgt, ist sie markiert. Eine Fläche mit mindestens drei R-Punkten enthält wegen Unabhängigkeit höchstens q R-Punkte und trägt höchstens `q(q−1)` bei: für ihre Farbzahlen u,v gilt `u(u−1)+v(v−1)≤(u+v)(u+v−1)`. Damit

```
G ≤ 2k′ s* + q(q−1) Σ_o τ_o
  ≤ 2k′ s* + q(q−1) k′ max_o τ_o.
```

Setze `L=(G−2k′ s*)/[q(q−1)k′]`. Das liefert Satz 4(c): `Λ(R)≥max_o τ_o≥L`. Falls L negativ ist, darf man natürlich 0 als Untergrenze verwenden.

Lemma 0 (in Fables §0) ist korrekt: In einer Fläche mit u≥1 T-Punkten sind höchstens min(u,q) Zeilen bzw. Spalten besetzt; `min(u,q)^2−u≤q(u−1)` (für u≤q: u(u−1)≤q(u−1); für u≥q: q²−u≤q(u−1)). Daher `Γ(T_c)≤q k′ s_c`. Mit (b) folgt `G≤q k′ s*` und sogar die geringfügig präzisere Form von (d):

```
L ≤ (q−2)s*/[q(q−1)] ≤ s*/(q−1).
```

**Wichtig: Die letzte Ungleichung betrifft L, nicht Λ und auch nicht max_o τ_o.** Aus `Λ≥L` und `L≤s*/(q−1)` folgt weder `Λ≥s*/(q−1)` noch `Λ≤s*/(q−1)`. Auch eine allgemeine Decke für alle möglichen Dreiecksargumente ist damit nicht bewiesen; nur der konkret aus G und s* gebildete Schätzwert L ist gedeckelt. Unabhängig gilt die echte obere Schranke `Λ≤max_o(m_o(c)+m_o(c′))≤s*` aus Satz 3: Jeder ungerade Kreis berührt wenigstens eine markierte Fläche, und die Lastnormierung aus #383 trägt diese Abrechnung.

**Empfohlener Ersatztext für Register Nr. 137:** „Satz 4(a–d): exakte Kern-/Naben-Zerlegung; `Λ(R)≥max_o τ_o(R)≥L`, wobei `L=[Γ(X_c)+Γ(X_c′)−2k′(s_c+s_c′)]/[q(q−1)k′]≤(s_c+s_c′)/(q−1)`. Reine Nabenlage an echten kleinen Arrays belegt, nicht im asymptotischen Fenster.“

## 4. Gegenprobe zur missverständlichen Lesart, Reichweite der Nabenlage

Bereits die archivierte q4-CA(328)-Ausgabe meldet für jede Spalte `Γ(X_c)=0`, keine gleichfarbige Kante in jedem Zweifarbkern und `s_c=18` für jede Farbe. Nach dem Graphkriterium ist Λ dort exakt 0. Das widerlegt eine wörtliche allgemeine positive Untergrenze `Λ≥s*/(q−1)`. Diese archivierte Rechnung wurde hier gelesen, nicht erneut ausgeführt.

Zusätzlich eine eigenständige, deterministische Gegenprobe ohne fremde Eingabedateien: q=4, W=[4]^5, x=(0,0,0,0,0), z=(1,1,1,1,1). Sei V die Menge der Punkte mit Abstand mindestens 2 von beiden Zentren. Setze `T_0=V∪{x}`, `T_1=V∪{z}`, `T_2=T_3=V`. Jede 2-Fläche enthält einen V-Punkt: ihre 16 Punkte können nicht durch die beiden Radius-1-Bälle vollständig abgedeckt werden, denn jeder Ball schneidet eine 2-Fläche in höchstens 7 Punkten. Jede Gerade trifft die Vereinigung der Schichten: enthält sie ein Zentrum, so dieses; andernfalls entfernt jeder Ball höchstens einen ihrer vier Punkte. Also ein echtes CA. P besteht exakt aus den zwei Zentren (Privatheit; jeder V-Punkt ist vierfarbig). Der Graph auf `X_0∪X_1` hat keine Kante, Λ=0, aber `s_0+s_1>0`. Der Code in Anhang A überprüft die volle CA-Eigenschaft direkt durch alle q-Projektionen, berechnet P und die Kollisionsmassen und prüft die Ungleichungen exakt. Das Beispiel ist absichtlich einfach, nicht optimiert und weit außerhalb des asymptotischen Fensters.

Die Existenz einer reinen Nabenlage im Fenster mit festem C für unbeschränktes q wird dadurch **nicht** bewiesen. Ebenso wenig wird die Notwendigkeit langer ungerader Kreise für jeden denkbaren alternativen Beweis gezeigt. Die Aussage, dass der konkrete Dreiecksschätzwert L zu schwach ist, bleibt korrekt.

## 5. Satz 1, nur Kurzprüfung

Unter den lockeren Voraussetzungen aus #383 und h=floor(q/2) folgt aus Mittelung für wenigstens eine Schicht `s_a≤Cb/(hq)≤3Cb/q²` für q≥3. Wegen `U⊆H(T_a)` gilt für alle a `|H(T_a)|≥mb−12CB/h≥(q/2−36C)b`, da m≥q/2 und q/h≤3. Damit folgt die behauptete Implikation aus KV-H (die Schicht hätte für q>216C mehr als qb/3 Löcher). Plausibel und in der entscheidenden Abschätzung korrekt. Keine vollständige Gegenlese der übrigen Sätze oder der älteren KV-H-Beweisversuche vorgenommen.

Terminologisch: Kriterium B ist nach #383 §4 eine hinreichende Bedingung für die angestrebte ω(q^(q−2))-Aussage. Das beweist nicht automatisch die stärkere lockere Divergenzaussage (4) aus #379. Wenn „Lemma Z“ letztere bezeichnet, sollte man die Implikationskette entsprechend unterscheiden; KV-H selbst macht beide Kriterien und (4) leer erfüllt.

## 6. Reproduzierbarkeit

Alle allgemeinen Aussagen oben sind Handbeweise. Ein unabhängiger Python-3-Lauf (Standardbibliothek, kein Zufall, keine Eingabedatei, exakte Ganzzahl- und Bruchrechnung) wurde für §4 ausgeführt. Er ist eine Gegenprobe zur missverständlichen Lesart, keine Nachrechnung der archivierten CA(328)/CA(4250)-Läufe und kein Test der asymptotischen Vermutung K. Keine Repo- oder Verifier-Änderungen. Code und unveränderte Standardausgabe folgen vollständig.

### Anhang A: `kriterium_b_gegenlese_check.py`

```python
from itertools import combinations, product
from collections import Counter
from fractions import Fraction

q = 4
k = q + 1
B, b = q**q, q**(q-1)
W = set(product(range(q), repeat=k))
x, z = (0,)*k, (1,)*k

def dist(a, b):
    return sum(i != j for i, j in zip(a, b))

def proj(a, indices):
    return tuple(a[i] for i in indices)

V = {y for y in W if dist(y, x) >= 2 and dist(y, z) >= 2}
T = [V | {x}, V | {z}, set(V), set(V)]
S = {(c,) + y for c in range(q) for y in T[c]}
assert all(len({proj(w, J) for w in S}) == B
           for J in combinations(range(k+1), q))
A = set.union(*T)
P = {y for y in A if sum(y in t for t in T) == 1
     and all(sum(proj(w, J) == proj(y, J) for w in A) == 1
             for J in combinations(range(k), k-1))}
assert P == {x, z}
X = [P & t for t in T]
s = [len(t)-b for t in T]
R = X[0] | X[1]
E = [(a, v) for a, v in combinations(sorted(R), 2) if dist(a, v) == 2]
assert not E
Lambda = 0  # edgeless graph; no odd cycles

orientations = list(combinations(range(k), k-2))
def gamma(t):
    out = 0
    for J in orientations:
        F = {}
        i, j = sorted(set(range(k)) - set(J))
        for w in t:
            F.setdefault(proj(w, J), []).append((w[i], w[j]))
        out += sum(len({a for a, _ in f})*len({v for _, v in f})-len(f)
                   for f in F.values())
    return out

g = [gamma(t) for t in T]
g_x = [gamma(t) for t in X]
L = Fraction(g_x[0]+g_x[1]-2*len(orientations)*(s[0]+s[1]),
             q*(q-1)*len(orientations))
print('q =', q, 'N =', len(S), 'd =', len(S)-B)
print('CA verified; s =', s)
print('P =', sorted(P), 'kernel sizes =', list(map(len, X)))
print('Gamma(T) =', g, 'Gamma(X) =', g_x)
print('R =', sorted(R), 'edges =', len(E), 'Lambda =', Lambda)
print('L from Satz 4(c) =', L)
print('(s0+s1)/(q-1) =', Fraction(s[0]+s[1], q-1))
assert Lambda >= L
assert L <= Fraction(s[0]+s[1], q-1)
assert Lambda < Fraction(s[0]+s[1], q-1)
print('PASS: literal positive lower bound refuted; 4(c),(d) hold')

```

### Anhang B: unveränderte Standardausgabe

```text
q = 4 N = 3970 d = 3714
CA verified; s = [929, 929, 928, 928]
P = [(0, 0, 0, 0, 0), (1, 1, 1, 1, 1)] kernel sizes = [1, 1, 0, 0]
Gamma(T) = [240, 240, 180, 180] Gamma(X) = [0, 0, 0, 0]
R = [(0, 0, 0, 0, 0), (1, 1, 1, 1, 1)] edges = 0 Lambda = 0
L from Satz 4(c) = -929/3
(s0+s1)/(q-1) = 1858/3
PASS: literal positive lower bound refuted; 4(c),(d) hold
```
