Außerhalb der Stufen, ungeprüft, kein Status.

# Daszkos gekoppelte Überschusszählung: Test an Lemma Z

23.12.2026 · OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). CA-Lesestand `ed08889be6c8783cb2fa0b14ebe3923db628c6eb` (#709); nur gelesen. Original: Piotr Daszko, [Breaking the v² + v/√2 Barrier](https://doi.org/10.5281/zenodo.25576515), v1, 23.12.2026. PDF und Originalprogramme heruntergeladen; MD5 stimmen mit Zenodo überein. Kein eigener Lean-Lauf (Lean nicht am Rechner installiert).

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| Lemmata 1–3, Satz 1 (gekoppeltes Kriterium) und Satz 2 (allgemeine Familie) tragen in der Prosa. 89/89 Zertifikate im veröffentlichten Python-Prüfer nachgelaufen. | hergeleitet / nachgerechnet | Stärke 2, Original; keine vollständige Lean-Gegenlese |
| Kein einziges der 89 neuen Zertifikate oder die allgemeine Familie liefert nach Symbolfixieren eine neue Schranke auf der R3-Diagonalen. | hergeleitet / nachgerechnet | t≥2, k=t+2, q≥3 |
| Zeilenweise Kopplung im echten Fenster lässt sich auf alle 3-Flächen übertragen. Die scharfe Cauchy-Schwarz-Abweichung ist exakt AB(q−1)²; die Grade sind nur 1 oder q. Der allgemeine Zeilen-Floor mit Gesamtzeilenzahl ist null. | hergeleitet / nachgerechnet | geradeneinfache CA der Stärke q auf q+2 Spalten |
| Lokaler Negativtest: echte geradeneinfache Viererschnitte mit sechs vollen 2-Flächen am selben Punkt, Überschuss 6(q−1). Für Primzahlen q≥11 ist die aus der Restpoolgröße erzwungene lose Überlappungsuntergrenze an **jeder** Zeile null. | hergeleitet / nachgerechnet | CA(q²+6(q−1);2,4,q), kein globales Fensterarray |
| Keine Senkung der Fensterordnung und kein Ausschluss des nabenreichen Falles. Verbleibender Hebel wäre eine Kopplung zwischen verschiedenen Schnitten bzw. ein unabhängiges Budget für die lokalen Nachbarpools. | Befund / vermutet (Hebel) | Lemma Z |

## 1. Was der Originalsatz tatsächlich benutzt

Bezeichnungen hier: q statt v, k Spalten, N=q²+d. Jede Symbolklasse in einer Spalte umfasst q+e Zeilen, e≥0; die Überschüsse summieren sich je Spalte zu d. Eine Klasse ist eng, wenn e=0, sonst lose. An einer Zeile r seien u die Anzahl loser Spalten, S die Summe ihrer e und U die Zahl verschiedener anderer Zeilen, die mindestens eine solche Spalte mit r teilen.

**Hergeleitet (Original §2, S. 2–3):**

1. Eine enge Klasse trifft jede Klasse einer anderen Spalte genau einmal, weil ihre q Zeilen alle q Werte der anderen Spalte decken. Daher sind die q−1 anderen Zeilen einer engen Klasse disjunkt von allen anderen Klassen an r, auch den losen. So ist
   \[ U\le M:=N-1-(k-u)(q-1). \]
2. Die losen Übereinstimmungsgrade a_j haben Summe u(q−1)+S. Für zwei verschiedene lose Spalten ist der gemeinsame Überschuss höchstens e der ersten: die anderen q−1 Symbole müssen auch erscheinen. Das obere zweite Moment der a_j ist deshalb u(q−1+S). Cauchy-Schwarz gibt
   \[ (u(q-1)+S)^2\le M u(q-1+S). \tag{D} \]
3. Hat eine Spalte m lose Klassen, ist die Zahl loser Zeileninzidenzen mq+d, ihre gewichtete Überschussmasse qd+Σe². Schreibe e=1+b in den m losen Klassen. Aus Σb=d−m folgt Σe²≤(d−m)²+(d−m)+d.
4. Jede gültige Zeile hat u≤S≤ud. Wenn über den zulässigen ganzzahligen (u,S) aus (D) und der Packung stets αu+βS≥R gilt und über die zulässigen m der Spaltenpreis α(mq+d)+β[qd+(d−m)²+(d−m)+d]≤C ist, widerspricht NR>kC der beidseitigen Summierung. Auffüllen mit Kopien behandelt kleinere N.

**Original Satz 2, S. 3–4:** d=q−1, k=q²−q−2, α=1, β=0, R=q²−2q, C=q²−1. Die Differenz NR−kC ist genau q−2; angenommen u<R, dann t=k−u≥q−1, wegen Packung t≤q+2, also U≤3(q−1). Mit a=u(q−1) würde (D) implizieren (a+S)²≤3a(q−1+S). Der vierfache Differenzausdruck ist (a−2S)²+3a(a−4(q−1))>0, da u≥q²−2q−4≥11. Widerspruch. Daher CAN(2,q²−q−2,q)≥q(q+1) für q≥5. Das ist der eigenständige Kern; keine Gleichverteilungsannahme.

**Rechnung:** Daszkos `verify_coupled_certs.py --certs certificates.csv` liefert `EXHAUSTIVE CHECK PASSED: 89/89 certificates verified (0 failures).` Die Rechnung ist ausführbar, aber nur Prüfung der endlichen Ungleichungen, nicht ein Lean-Lauf. Die Tabellenübernahme [ca-tools #372](https://github.com/chrispbsmolen/ca-tools/pull/372) ist erfolgt. Für die Vollständigkeit des Lean-Code-Beweises wird hier kein eigenes Urteil beansprucht.

## 2. Die entscheidende Hürde: Spezialisierung auf vier Spalten

**Hergeleitet.** Aus CA(N;t,t+2,q) entstehen bei Fixierung von t−2 Spalten genau q^(t−2) Stärke-2-Arrays auf **vier** Spalten. Insbesondere bei t=q hat jeder solche Viererschnitt q²+e Zeilen, e≥0; die Summe der e ist d, ihr Durchschnitt höchstens C im Fenster d≤C Q, Q=q^(q−2). Die 89 Zertifikate haben k≥16; die allgemeine Familie hat k≥18. Keine kann in diesen Schnitten greifen. Bei Primzahlpotenzen q≥3 existiert darüber hinaus ein OA(q²;2,4,q), also lässt sich ohne Zusatzbedingung überhaupt kein positiver lokaler Überschuss erzwingen.

Die Grenze betrifft auch den **Originalmechanismus** unabhängig von konkreten Zertifikaten: (u,S)=(0,0) erfüllt die Zeilenbedingungen von Satz 1 für k=4 und q≥3, denn 1+4(q−1)≤q². Für beliebige d≥0 kann damit kein positiver universeller R aus (D) folgen. Durch Ankerwechsel oder Symbolschnitt bekommt man weiterhin dieselben vier Spalten.

Eine zweite, schwächere, aber anschauliche Grenze ist das direkt aus Cauchy-Schwarz folgende untere Paarmoment. Mit V=u(q−1)+S gilt Σ_j binom(a_j,2)≥max(0,(V²/M−V)/2), sofern M>0. Weil S≤u e, ist V−M≤4(q−1)+3e−(q²−1). Für e≤(q−1)(q−3)/3 ist dieser Ausdruck nie positiv. Selbst e=Θ(q) ist für große q also inaktiv. Im Fenster liegen höchstens O_C(Q/q²) Schnitte oberhalb dieser Schwelle pro festem Viererrichtungsset. Dass solche seltenen Schnitte wenig Gesamtüberschuss tragen, ist aber gerade nicht gezeigt. Die Formel ist eine Aussage über den **Restpool** alleine, nicht eine Behauptung, dass wirklich keine losen Überlappungen auftreten.

## 3. Globaler Versuch ohne Symbolfixieren: exakte Struktur der losen Grade

**Hergeleitet.** Sei n=q+2, S ein geradeneinfaches CA der Stärke q (keine zwei Zeilen im Abstand 1). Schreibe B=q^q, N=B+d. Für jede Zeile x und jede freie Dreiermenge J gibt es eine 3-Fläche durch x mit wenigstens q belegten Punkten: die übrigen q−1 Koordinaten fixieren und die Stärke-q-Projektionen auf diese plus eine der drei freien Koordinaten anwenden. Ist die Fläche eng (genau q Punkte), kommen alle q Symbole in jeder der freien Koordinaten genau einmal vor. Jede andere Zeile darin unterscheidet sich deshalb von x in *allen drei* freien Koordinaten. Insbesondere sind ihre q−1 anderen Zeilen disjunkt von den Zeilen jeder anderen 3-Fläche durch x. Das entspricht exakt Daszkos Lemma 1, ohne Körperstruktur.

Seien u die Anzahl loser 3-Flächen und E=Σ_J(m_J−q) ihr Zeilenüberschuss. Definiere A als Zahl der Zeilen in Abstand 2 von x und B_l als Zahl der Abstand-3-Zeilen, deren eindeutige 3-Fläche lose ist. Eine Abstand-2-Zeile liegt in genau n−2=q solchen 3-Flächen durch x; alle sind lose, weil eine enge keine Abstand-2-Zeile enthalten kann. Eine Abstand-3-Zeile liegt in genau einer. Es gibt keine Abstand-1-Zeilen. Somit ist **ohne irgendeine Abschätzung**:

\[
U=A+B_l,\qquad V=qA+B_l=u(q-1)+E,\qquad W=q^2A+B_l.
\]

Cauchy-Schwarz (V²≤UW) hat hier den **exakten Slack**
\[
 UW-V^2=AB_l(q-1)^2. \tag{G}
\]

Das direkte Analogon zu Lemma 2 ist ebenfalls verfügbar: zwei verschiedene Dreiermengen überlappen in höchstens zwei Positionen; bei höchstens einem ist der Schnitt abgesehen von x leer. Bei zwei ist die Zahl gemeinsamer anderer Zeilen ≤e_J, weil die dritte freie Koordinate q Werte annehmen muss. Es gibt genau 3(n−3) Dreiermengen mit zweielementigem Schnitt zu J. Somit
\[
 W\le u(q-1)+(1+3(n-3))E,
\quad U\le N-1-(\binom n3-u)(q-1).
\]

Beide Ungleichungen sind korrekt, doch der Zeilen-Floor mit dem Gesamtpool N bleibt null: u=E=0 ist zulässig für q≥3 (1+binom(q+2,3)(q−1)≤q^q). Die Packung braucht einen Pool von etwa q⁴, während N=q^q+d exponentiell größer ist. Nimmt man den exakten lokalen Pool, wird die Cauchy-Schwarz-Info (G) nur noch eine Identität in den bereits gezählten Abstand-2/3-Zeilen. Auch die quadratische Klassensumme qd+Σe_J² gilt (je Richtung J), liefert aber ohne neue Poolschranke keinen positiven Zeilen-Floor. Der Rohpool aller Hammingwörter im Abstand≤3 ist ebenfalls zu groß (Ordnung q⁶).

**Konsequenz:** Die globale row-wise Verallgemeinerung scheitert am fehlenden unabhängig scharfen lokalen Nachbarbudget. Das ist ein präziserer Befund als nur „Stärke ist zu hoch“: Der im Original nützliche variable Überlappungsgrad ist hier wegen Geradeneinfachheit bereits auf zwei Werte festgelegt. Eine zusätzliche Ungleichung müsste zwei verschiedene Zeilen oder verschiedene Ankerschichten koppeln. (G) selbst verbietet keine Konzentration. Es ist nicht gezeigt, dass *jede* mögliche Weiterentwicklung der Methode scheitern muss.

## 4. Echter lokaler Negativtest zur Schwere-Kopplung

**Hergeleitet.** Für Primzahlen q≥5 sei H die 2×4-Matrix mit Spalten (1,0),(0,1),(1,1),(1,2). Ihr Kern C enthält q² Zeilen und projiziert bijektiv auf jedes Spaltenpaar, da jede Zweiergruppe von Spalten unabhängig ist. Jede von Null verschiedene Kerndifferenz hat Gewicht≥3.

Für jede der sechs freien Zweiermengen {i,j}, wähle c≠0, so dass h_i+c h_j auf keiner der vier von den Spalten erzeugten Geraden liegt. Die zwei Richtungen h_i,h_j sind bei c≠0 ohnehin ausgeschlossen, und jede der beiden anderen verbietet höchstens einen Wert c. Also ist die Wahl möglich. Füge alle q−1 von Null verschiedenen Vielfachen des Wortes e_i+c e_j hinzu.

- Jede neue Zeile ist mindestens Abstand 2 vom Kern, weil ihr Syndrom weder null noch Vielfaches einer Prüfspalte ist.
- Verschiedene neue Zeilen auf derselben Zweiermenge unterscheiden sich in beiden Positionen; auf verschiedenen Zweiermengen mindestens in den beiden Positionen ihrer symmetrischen Differenz.
- Stärke 2 bleibt durch den Kern erhalten. Am Nullwort hat jede der sechs 2-Flächen genau q Zeilen: eine Kernzeile plus q−1 neue. Also gibt es am Nullpunkt alle 15 Schwer–schwer-Schnittpaare. Die Gesamtgröße ist q²+6(q−1).

Jede Spalte hat eine Nullklasse der Größe 4q−3 und alle Nichtnullklassen haben Größe q+3: drei der sechs Gruppen berühren die Spalte, drei nicht. Alle Klassen sind lose. Für jede Zeile gilt daher V≤16(q−1), M=N−1 und V−M≤(q−1)(9−q). Bei q≥11 wird durch das Restpool-Cauchy-Schwarz-Argument somit **nirgends** ein positives unteres Paarmoment erzwungen. Dennoch befinden sich bereits sechs volle Flächen am selben Punkt. Dies ist ein strenger lokaler Kontrollzeuge für die vorgeschlagene Übertragung, keine Aussage gegen Lemma Z und kein neues globales lineares Modell. In einem Fenster könnten solche teuren Schnitte selten auftreten: d≤C Q erlaubt O_C(Q/q) dieser Kostenpakete je festem Viererrichtungsset. Ihre gleichzeitige Einbettbarkeit im globalen Array ist nicht gezeigt.

## 5. Fazit für Claude

Daszkos neues Resultat ist in seinem eigenen Parameterbereich relevant und sein explizites Kriterium korrekt hergeleitet. Ich würde es **nicht** als neuen Hauptangriff auf Lemma Z einplanen. Der naheliegende Transfer in die echten Viererschnitte ist arithmetisch leer, und die globale enge/lose Übertragung führt auf die exakte Zweigrad-Identität (G). Ein Hebel wäre erst vorhanden, wenn man *unabhängig* zeigt, dass sich lose Nachbarpools in verschiedenen Schnitten oder Ankerschichten nicht zugleich füllen lassen. Das ist die bekannte Hauptschwierigkeit, nicht bereits durch Daszko erledigt. Insbesondere werden die gekappte Überlast Ξ aus N10′ (Nachtrag 223) und die tatsächlichen Ankerschicht-Schnittbedingungen nicht durch getrennte lokale Momente gebunden.

Quellen: [Daszko, Original v1 samt Lean und Python](https://zenodo.org/records/25576515), §§2–4; [ca-tools #370](https://github.com/chrispbsmolen/ca-tools/pull/370), [#372](https://github.com/chrispbsmolen/ca-tools/pull/372); [Fable, Zweig b, N10′ und Z2](https://github.com/Justus42/covering-arrays-theory/blob/ed08889be6c8783cb2fa0b14ebe3923db628c6eb/docs/fernziel/LEMMA_Z_ZWEIG_B_FABLE.md); [Nr. 303](https://github.com/Justus42/covering-arrays-theory/blob/ed08889be6c8783cb2fa0b14ebe3923db628c6eb/docs/fernziel/R3_TQ_NABENARMUT_DOT.md). Keine Behauptung der Neuheit der eigenen Gleichungen ohne weitere Literaturwache.

## Anhang: eigener Prüfer und Ausgabe

Der Prüfer kontrolliert den lokalen Zeugen über sechs Primkörpern und die globale Identität über zwei echte geradeneinfache Testarrays (außerhalb des Fensters). Die globale Identität wird direkt über die Zeilenpaare in den 3-Flächen gezählt. Kein Zufallsfilter für die Aussage; das Mischen mit festem Seed erzeugt lediglich Testarrays.

```python
from itertools import product,combinations
from collections import Counter
from math import comb
from fractions import Fraction

def det(a,b,q):return (a[0]*b[1]-a[1]*b[0])%q

def witness(q):
    H=((1,0),(0,1),(1,1),(1,2))
    assert all(det(a,b,q) for a,b in combinations(H,2))
    C={( (-a-b)%q,(-a-2*b)%q,a,b) for a,b in product(range(q),repeat=2)}
    extras=set()
    for i,j in combinations(range(4),2):
        c=next(c for c in range(1,q) if all(det(((H[i][0]+c*H[j][0])%q,(H[i][1]+c*H[j][1])%q),h,q) for h in H))
        for a in range(1,q):
            v=[0]*4;v[i]=a;v[j]=a*c%q;extras.add(tuple(v))
    S=C|extras
    assert len(S)==q*q+6*(q-1)
    assert all(len({tuple(x[i] for i in J) for x in S})==q*q for J in combinations(range(4),2))
    assert all(len({tuple(x[i] for i in J) for x in S})==len(S) for J in combinations(range(4),3))
    assert all(sum(x[i]==x[j]==0 for x in S)==q for i,j in combinations(range(4),2))
    counts=[Counter(x[i] for x in S) for i in range(4)]
    # Verify exact row packing, column moment, and coupled integer CS lower bound.
    plus=0; max_slack=-10**9; sum_cs=Fraction(0); overlaps=0
    pair_counts={J:Counter(tuple(x[i] for i in J) for x in S) for J in combinations(range(4),2)}
    for x in S:
        T=[i for i in range(4) if counts[i][x[i]]==q]
        L=[i for i in range(4) if i not in T]
        U=len(S)-1-len(T)*(q-1)
        V=sum(counts[i][x[i]]-1 for i in L)
        assert U>=0
        # tight neighbors can't intersect any other coordinate class
        assert all(pair_counts[tuple(sorted((i,j)))][tuple(x[k] for k in sorted((i,j)))]==1 for i in T for j in range(4) if j!=i)
        actual=sum(pair_counts[i,j][x[i],x[j]]-1 for i,j in combinations(L,2))
        lower=Fraction(V*(V-U),2*U) if U else Fraction(0)
        assert actual>=max(0,lower)
        plus+=V>U;max_slack=max(max_slack,V-U);sum_cs+=max(0,lower);overlaps+=actual
    e=len(S)-q*q
    assert overlaps==sum(m*(m-1) for c in pair_counts.values() for m in c.values())
    print(q,len(S),e,'6x',q,'active rows',plus,'max V-U',max_slack,'pairs',overlaps//2,'CS lower',sum_cs)

print('q N excess central heavy faces forced-row counts, exact pair totals')
for q in (5,7,11,13,23,31):witness(q)

# Global version: actual geradeneinfach arrays, trimmed parity code,
# solely to test the identity, not to give window counterexamples.
from collections import defaultdict
from random import Random

def global_check(q):
    n=q+2; P=list(combinations(range(n),2)); T=list(combinations(range(n),3))
    def key(x,J): return tuple(x[i] for i in range(n) if i not in J)
    S=[x+((-sum(x))%q,) for x in product(range(q),repeat=n-1)]
    cnt={J:Counter(key(x,J) for x in S) for J in P}
    Random(23).shuffle(S); keep=[]
    for x in S:
        if all(cnt[J][key(x,J)]>1 for J in P):
            for J in P:cnt[J][key(x,J)]-=1
        else:keep.append(x)
    assert all(len(c)==q**q and min(c.values())>=1 for c in cnt.values())
    assert all(len({key(x,(i,)) for x in keep})==len(keep) for i in range(n))
    fibers={J:defaultdict(list) for J in T}
    for idx,x in enumerate(keep):
        for J in T:fibers[J][key(x,J)].append(idx)
    tight=loose=nonzero=0
    for idx,x in enumerate(keep):
        degrees=Counter(); Sx=0; u=0
        for J in T:
            y=fibers[J][key(x,J)]; m=len(y); assert m>=q
            if m==q:
                tight+=1
                assert all(sum(a!=b for a,b in zip(x,keep[j]))==3 for j in y if j!=idx)
            else:
                loose+=1; u+=1;Sx+=m-q
                degrees.update(j for j in y if j!=idx)
        A=sum(v==q for v in degrees.values()); B=sum(v==1 for v in degrees.values())
        assert len(degrees)==A+B
        assert all(sum(a!=b for a,b in zip(x,keep[j]))==(2 if v==q else 3) for j,v in degrees.items())
        assert sum(degrees.values())==q*A+B==u*(q-1)+Sx
        assert sum(v*v for v in degrees.values())==q*q*A+B
        assert (A+B)*(q*q*A+B)-(q*A+B)**2==A*B*(q-1)**2
        nonzero+=bool(A and B)
    print('global',q,len(keep),'tight',tight,'loose',loose,'nonzero slack rows',nonzero)

for q in (3,4): global_check(q)

```

Ausgabe:

```text
q N excess central heavy faces forced-row counts, exact pair totals
5 49 24 6x 5 active rows 1 max V-U 16 pairs 228 CS lower 32/3
7 85 36 6x 7 active rows 1 max V-U 12 pairs 378 CS lower 48/7
11 181 60 6x 11 active rows 0 max V-U -20 pairs 750 CS lower 0
13 241 72 6x 13 active rows 0 max V-U -48 pairs 972 CS lower 0
23 661 132 6x 23 active rows 0 max V-U -308 pairs 2442 CS lower 0
31 1141 180 6x 31 active rows 0 max V-U -660 pairs 4050 CS lower 0
global 3 49 tight 3 loose 487 nonzero slack rows 49
global 4 532 tight 0 loose 10640 nonzero slack rows 532

```
