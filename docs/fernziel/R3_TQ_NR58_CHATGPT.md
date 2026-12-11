# Nr. 58 – Gegenlese des periodischen Rang-4-Falls

**Datum:** 11.12.2026  
**Repo:** Justus42/covering-arrays-theory, `claude/zt-moonshot`  
**Gelesener Commit:** [`a9f162e15a705dd109969075a5918a6e1dee6536`](https://github.com/Justus42/covering-arrays-theory/commit/a9f162e15a705dd109969075a5918a6e1dee6536)  
**Urteil:** Nr. 58 ist unter wörtlicher Lesart vakuos: Die komplanare Spaltenlage ist mit Rang 4 unvereinbar. Kein Gegenbeispiel zur wörtlichen Implikation, aber kein nichttrivialer Rang-4-Satz. Abbruchregel angewandt; Teilfragen 3 und 4 wie verlangt abgeschlossen. Keine Repo-Änderung.

## 0. Lesebasis

Dateien jeweils unter `docs/fernziel/` am oben genannten Commit; die beim Branch-Abruf erhaltenen Blob-SHAs wurden am festen Commit erneut abgeglichen:

| Datei | Umfang | Blob-SHA |
|---|---|---|
| `AUFTRAG_CHATGPT_NR58.md` | vollständig | `6e80bb9589eabfdd118b16349026f17e2302a4b9` |
| `claude/R3_TQ_WEG4_FABLE.md` | §0, §4.1–4.2 | `6f8ab0fa5a67ec87012b803e56f38c50f9b346c0` |
| `R3_TQ_SYNTHESE_2026-12-11_CLAUDE.md` | §11–12 | `abdfd6c0f9291eaf61ddc417abb59ccf61015fe2` |
| `R3_TQ_ZT_EXAKT_CHATGPT.md` | Ergebnisse, Zeugen §5 und §8 | `ce9d59dccd771d7f99336720d219e4939f2b6771` |
| `R3_TQ_LEMMA_Z_ABNAHME_CLAUDE.md` | vollständig | `b0f241a94aff95b43519dfb0490a8263294aa4c6` |
| `R3_TQ_KORANG_S4_CHATGPT.md` | §1, Reduktion | `eb1795b3a7575e98b820298ec0822f021879d8cc` |
| `R3_TQ_KORANG4_BAU_CHATGPT.md` | §1.1, normierte Spalten und Differenzrichtungen | `5b872d51b72502d1686afc7306a948f777a69b1b` |

Die letzten beiden Dateien klären die Bedeutung von Λ als surjektiver linearer Abbildung, insbesondere den Unterschied zwischen Spaltenpunkten und Differenzrichtungen. Für Z-T ist n=q+1 statt q+2. Es wird nur der additive Körperfall betrachtet; Z/4 wird lediglich bei den vorgegebenen Zeugen nachgeprüft.

## 1. Originalquellen (Teilfrage 1)

**Richtig.** Beide Originalarbeiten enthalten genau die benötigte allgemeine Hyperebenenschranke:

- R. E. Jamison, *Covering finite fields with cosets of subspaces*, J. Combin. Theory Ser. A **22** (1977), 253–266, **Theorem 1 auf S. 254**: Eine Teilmenge eines n-dimensionalen Vektorraums über F_q, die jede affine Hyperebene trifft, hat mindestens n(q−1)+1 Punkte. [DOI](https://doi.org/10.1016/0097-3165(77)90001-2). Originaltext selbst gelesen über die [Wiedergabe des Artikels](https://www.academia.edu/143850002/Covering_finite_fields_with_cosets_of_subspaces); die Verlagsseite lieferte das Abstract und die bibliografischen Angaben. Die Wiedergabe ist eine Textextraktion des Originalartikels, kein Sekundärzitat; ein separater Jamison-Faksimilescan wurde nicht kontrolliert.
- A. E. Brouwer und A. Schrijver, *The blocking number of an affine space*, J. Combin. Theory Ser. A **24** (1978), 251–253, **Theorem auf S. 251** (ohne Nummer): Das Minimum für eine Teilmenge von AG(k,q), die jede affine Hyperebene trifft, ist k(q−1)+1. [Original-PDF](https://ir.cwi.nl/pub/9858/9858D.pdf), [DOI](https://doi.org/10.1016/0097-3165(78)90013-4). Originalseite einschließlich Satz und Voraussetzung GF(q) als Seitenbild kontrolliert.

Beide Aussagen oben sind deutsche Paraphrasen der Originalaussagen. Mit n=k=2 sind die Hyperebenen genau die affinen Geraden, also |C|≥2q−1. q ist eine Primzahlpotenz. Es geht um Treffen, nicht um die zusätzliche Bedingung, dass jede Gerade auch einen Punkt im Komplement besitzt. Die Schranke gilt nur bei **allen** Richtungen der Ebene. Für eine einzelne fehlende Richtung ist bereits eine Gerade dieser Richtung ein Transversal aller anderen Geradenrichtungen.

## 2. Übertragung (Teilfrage 2)

Seien n=q+1, V=F_q^4, Λ:F_q^n→V surjektiv, λ_i=Λ(e_i), T=Λ^{-1}(W) nichtleer und jede Koordinaten-2-Fläche treffend, T⊆L=ker(u), wobei u=(u_1,...,u_n) und alle u_i≠0 sind. Dies ist notwendig für die lateinische Hülle. b=q^{q−1}, s=|T|−b. Für Rang 4 muss q≥3 sein.

### (a) W in einer Hyperebene ohne Spalte — richtig, Begründung ergänzt

Wähle t∈T. Für jedes k∈ker Λ gilt t+k∈T⊆L. Daher u(k)=0 und ker Λ⊆ker u. Aus der Surjektivität folgt ein eindeutiges lineares Funktional h:V→F_q mit u=h∘Λ. Es ist nichtnull. Mit H=ker h gilt W⊆H, denn jeder Punkt von W hat ein Urbild in T. H ist ein linearer Dreiraum, also AG(3,q). Da h(λ_i)=u_i≠0, liegt keine Spalte in H.

Normiere p_i=λ_i/u_i. Dann h(p_i)=1, also liegen sämtliche p_i in der affinen Hyperebene A={v:h(v)=1}, die parallel zu H ist. Nach Wahl eines Ursprungs p_1 in A werden sie durch p_i−p_1 als affine Punkte von H dargestellt. Sie sind nicht selbst Geradenrichtungen in H.

Das Koordinatenflächen-Kriterium aus KORANG-S4 lautet unverändert W+U_ij=V für U_ij=span(λ_i,λ_j). Für p_i≠p_j gilt U_ij∩H=F_q(p_i−p_j) und U_ij+H=V. Jede U_ij-Nebenklasse trifft H genau in einer affinen Geraden dieser Richtung; umgekehrt erhält man jede solche Gerade als Schnitt. Deshalb muss W genau die Geraden aller vorkommenden **Sekantendifferenzrichtungen** blockieren (sofern keine gleiche normierte Spalte vorkommt).

### (b) Komplanare normierte Spalten bestimmen alle Richtungen — falsch als Rang-4-Schritt

**Verschiedenheit:** nicht automatisch. Falls p_i=p_j, so ist U_ij eine Gerade, nicht eine Ebene. Da sie H transversal schneidet, trifft jede Nebenklasse H in genau einem Punkt. Das Kriterium W+U_ij=V zwingt dann W=H. Dies ist der triviale Fall T=L mit s=(q−1)b, der die verlangte Schranke ohnehin erfüllt. Für W⊊H sind die normierten Spalten also paarweise verschieden.

**Bedingtes Richtungsargument:** In einer affinen Ebene mit q+1 verschiedenen Punkten wird tatsächlich jede der q+1 Geradenrichtungen von einer Sekante bestimmt. Denn bei einer fehlenden Richtung liegt höchstens ein Punkt auf jeder der q parallelen Geraden dieser Richtung. Das gäbe höchstens q Punkte. Das ist die fehlende Begründung der Richtungsbehauptung, für sich genommen korrekt.

**Entscheidender Rangfehler:** Für p_1∈A gilt

```
span_Fq(p_1,...,p_n) = F_q p_1 ⊕ span_Fq(p_i−p_1 : i=2,...,n).
```

Die Summe ist direkt, da h(p_1)=1 und h(p_i−p_1)=0. Normieren ändert den linearen Spaltenrang nicht, also ist die linke Dimension 4. Folglich hat der Differenzenraum Dimension 3. Äquivalent: Die affine Hülle der normierten Spalten ist der gesamte affine Dreiraum A.

Wären die normierten Spalten komplanar (in einer affinen 2-Ebene), wäre die Differenzdimension ≤2 und der Rang ≤3. Widerspruch. Dasselbe gilt, wenn „komplanar“ die projektive Lage der Spalten in einer PG(2,q) innerhalb PG(3,q) bezeichnet. Diese Lage hat ebenfalls linearen Rang ≤3.

Dies ist keine Lücke, die sich bei unveränderten Voraussetzungen durch Nachtragen eines Arguments schließen lässt: Der Fall existiert nicht. Ein Austausch der Rangbedingung oder der geometrischen Voraussetzung wäre eine Änderung des Satzes.

### (c) q parallele Ebenen und Blocking-Schranke — bedingt richtig

Wenn ein zweidimensionaler Richtungsraum E≤H vorläge, dessen sämtliche q+1 eindimensionalen Unterräume als Sekantendifferenzrichtungen vorkommen, dann würde jede der q Nebenklassen z+E in H eine affine Blockiermenge W∩(z+E) mit mindestens 2q−1 Punkten enthalten. Dann |W|≥q(2q−1). Die Behauptung folgt korrekt aus den Originalquellen. Die Voraussetzung wird in Nr. 58 aber nicht durch eine mögliche Rang-4-Spaltenlage hergestellt. Es wird hier keine neue hinreichende Rang-4-Spaltenlage gesucht.

### (d) Faserzählung — richtig

Jede Faser von Λ hat q^{n−4}=q^{q−3} Punkte. Daher gilt exakt

```
|T| = q^{q−3}|W|,
s = q^{q−3}(|W|−q²).
```

Aus der bedingten Schranke aus (c) folgt s≥q^{q−3}(q²−q)=(1−1/q)b. Keine Aufrundung. Die Algebra ist korrekt; (b) liefert nur keine realisierbare Klasse.

**Abbruchstelle:** (b), Unvereinbarkeit der Komplanarität mit der Surjektivität. Nr. 58 ist als wörtliche Implikation vakuos wahr; als nichttrivialer Satz über periodische Arrays nicht abnahmefähig. Wie im Auftrag vorgesehen werden Teilfragen 3 und 4 trotzdem beantwortet, kein Angriff auf den nichtkomplanaren Fall.

## 3. Abgleich mit Nr. 59 (Teilfrage 3)

Eigener deterministischer Python-Code unten prüft die veröffentlichten Zeugen auf Hüllenzugehörigkeit, Eindeutigkeit, sämtliche 2-Flächen und sämtliche additiven Translationen. Es werden das q=3-Optimum und die jeweils besten sowie die zusätzlichen n=5-Zeugen aus den vollständigen Schlusslogs in Nr. 59 überprüft. Keine erneute Optimierung; insbesondere keine neue Aussage zur Exaktheit der q=4-Minima. Die q=3-Optimalität wird als Ergebnis des früheren ILP-Laufs übernommen; die Zeugenprüfung ist unabhängig davon exakt.

| Zeuge | Anzahl T | s | Nr.-58-Schranke | Fehlflächen | Feldadditive Perioden | Rang-4-Darstellung? |
|---|---:|---:|---:|---:|---:|---|
| q=3, F3 optimum | 13 | 4 | 6 | 0/54 | nur 0 | ja, Identität |
| q=4, F4 best | 95 | 31 | 48 | 0/640 | nur 0 | nein |
| q=4, F4 ILP | 111 | 47 | 48 | 0/640 | nur 0 | nein |
| q=4, Z4 best | 104 | 40 | 48 | 0/640 | nur 0 | nein |
| q=4, Z4 heuristic | 107 | 43 | 48 | 0/640 | nur 0 | nein |

### q=3

Jedes T⊆F_3^4 ist im algebraischen Sinn als Rang-4-Urbild darstellbar, mit Λ=id und W=T. Die Periode ist dabei der Nullkern; falls „periodisch“ definitionsgemäß eine nichttriviale Periode verlangt, ist dieser Grenzfall ausgeschlossen. Der konkrete Zeuge hat sogar trivialen gesamten Translationsstabilisator (auch schon aus 3∤13). Bei Λ=id und u=(1,1,1,1) sind die normierten Spalten e_1,...,e_4 affin unabhängig; die Rechnung liefert affine Dimension 3 und sechs verschiedene Sekantendifferenzrichtungen, die ihrerseits einen Dreiraum aufspannen. Jede andere surjektive Rang-4-Wahl ist invertierbar und kann die affine Dimension nicht ändern. Kein Gegenbeispiel zu Nr. 58 mit der Komplanaritätsannahme. Der Zeuge widerlegt jedoch eine Weglassung dieser Annahme mit unveränderter Schranke für q=3.

### q=4

Rang 4 bei n=5 verlangt einen eindimensionalen F_4-Kern, also vier Punkte je Faser und mindestens vier additive Perioden. 95 und 111 sind nicht durch 4 teilbar; damit sind beide F4-Zeugen unabhängig von der Wahl der Matrix und sogar unabhängig von Symbolumbenennungen ausgeschlossen. Die Rechnung bestätigt jeweils den trivialen Stabilisator.

Die beiden Z/4-Zeugen sind nicht in der vorliegenden F4-Nullsummenhülle. Auch unter der XOR-Kodierung haben sie keine nichttriviale additive Periode; selbst unter Z/4-Addition ist der Stabilisator trivial. Ihre XOR-affine Dimension über F2 ist 9 statt höchstens 8 für eine additive F4-Hülle. Jede Permutation der vier Symbole ist F2-affin (AGL(2,2) hat 24 Elemente und wirkt treu auf vier Punkten), also bleibt diese Dimension bei unabhängigen Symbolumbenennungen und Koordinatenpermutationen erhalten. Insbesondere sind auch diese beiden Zeugen nicht durch Umbenennung in eine additive F4-Hülle bzw. in den hier geprüften periodischen Rang-4-Fall zu bringen. Keine Aussage über andere, nicht gemessene Zeugen.

**Urteil Teilfrage 3:** Kein Gegenbeispiel zur wörtlichen Nr. 58. Der q=3-Zeuge zeigt, warum die Bedingung nicht einfach gestrichen werden darf; die q=4-Zeugen fallen schon wegen fehlender Periodizität heraus.

## 4. Schärfe (Teilfrage 4)

Im wörtlichen Rang-4-Fall mit komplanaren normierten Spalten ist Gleichheit nicht erreichbar, da der Fall leer ist. Die isolierte Blocking-Aufgabe in (c) ist scharf: In jeder der q parallelen Ebenen nimmt man zwei sich schneidende, nichtparallele Geraden. Jede Gerade der Ebene trifft mindestens eine der beiden, sodass die Vereinigung exakt q(2q−1) Punkte hat. Dies ist noch keine Konstruktion einer zulässigen Rang-4-Matrix.

**Kleine sachliche Korrektur (anderer Rang, kein Rang-4-Ergebnis):** Ersetzt man Rang 4 durch Rang 3 (bei q+1 Spalten), ist H selbst eine affine Ebene. Bei W⊊H sind die q+1 normierten Spalten verschieden; ihre Sekanten bestimmen alle Richtungen, wie in (b) bewiesen. Dann |W|≥2q−1 und |T|=q^{q−2}|W|, also dieselbe behauptete Schranke s≥(1−1/q)b. Sie ist dort scharf: W ist ein Kreuz in H; man wählt beliebige q+1 verschiedene normierte Spalten in h=1, die automatisch eine affine Ebene aufspannen, und setzt u_i=1. Das Flächenkriterium ist erfüllt. Da |W|=2q−1 teilerfremd zur Charakteristik ist, hat W keinen nichttrivialen additiven Stabilisator; der tatsächliche maximale lineare Periodenkern von T ist ker Λ. Dies repariert den Satz nur durch Änderung seines Ranges, nicht den ursprünglichen Rang-4-Anspruch.

## 5. Schluss für Synthese Nr. 58

| Teilfrage | Ergebnis | Status |
|---|---|---|
| 1 | Originalquellen bestätigen 2q−1 für AG(2,q) | bestätigt |
| 2(a) | Faktorisierung u=hΛ, H ohne Spalte, korrekte Sekantendifferenzen | Beweis |
| 2(b) | affine Dimension = Rang−1; Komplanarität unmöglich bei Rang 4 | zentraler Rangfehler |
| 2(c) | bedingte Blocking-Schranke q(2q−1) | korrekt, aber nicht anwendbar wie behauptet |
| 2(d) | Faserfaktor und Überschuss korrekt | Beweis |
| 3 | fünf Zeugen exakt überprüft; kein Gegenbeispiel zur wörtlichen Implikation | Beweis + Code |
| 4 | geometrische Schranke scharf, wörtlicher Rang-4-Fall leer; Rang-3-Variante scharf | Beweis |

**Vorschlag für den Eintrag:** Nr. 58 nicht als nichttriviale Rang-4-Schranke übernehmen. Streichen oder als scharfen Rang-3-Spezialfall ausdrücklich umformulieren. Z-T für Rang 4 bleibt durch diese Skizze ungelöst. Abbruch hier; kein Versuch zur nichtkomplanaren Rang-4-Lage, kein Schluss für KV-L oder allgemeines Z-T.

## 6. Vollständiger ausgeführter Code

Ausführung: `python nr58_check.py > nr58_check.log`. Nur Python-Standardbibliothek, keine Solver, keine Zufallszahlen. Die zusätzliche XOR-affine Rangprüfung der Z/4-Zeugen dient der Abgrenzung gegenüber möglichen Symbolumbenennungen.

```python
from itertools import product, combinations
from fractions import Fraction

# Witnesses: section 5 and additional n=5 witnesses in section 8 of
# R3_TQ_ZT_EXAKT_CHATGPT.md, pinned commit a9f162e15a705dd109969075a5918a6e1dee6536.
CASES = [
 ('F3 optimum', 3, 'F3', '0000 0012 0102 0201 0222 1002 1110 1221 2001 2022 2121 2211 2220'),
 ('F4 best', 4, 'F4', '00033 00123 00231 00303 00312 00330 01001 01100 01111 01122 01133 01203 01313 02002 02013 02020 02121 02233 02323 03003 03113 03210 03223 03232 03311 10001 10023 10032 10111 10133 10221 10320 11011 11110 11202 11213 11231 11303 11321 12030 12113 12131 12201 12311 12322 12333 13031 13103 13112 13121 13200 13301 20013 20130 20200 20211 20222 20310 21012 21021 21030 21120 21223 21300 22000 22101 22110 22132 22220 22303 23010 23133 23230 23302 23320 23331 30030 30102 30223 30311 31013 31121 31200 31310 31332 32001 32133 32212 32313 32320 33022 33110 33213 33231 33303'),
 ('F4 ILP', 4, 'F4', '00000 00011 00022 00101 00123 00231 00303 01001 01032 01122 01133 01212 01230 01331 02002 02121 02233 02310 03003 03012 03021 03113 03120 03201 03223 03232 03322 10032 10100 10221 10313 10320 10331 11011 11101 11110 11132 11202 11303 11312 11321 12003 12012 12030 12120 12201 12322 13020 13103 13112 13200 13211 13233 13323 20002 20013 20112 20130 20222 20301 21021 21102 21113 21131 21223 21300 21311 22033 22101 22123 22132 22213 22220 22231 22303 23010 23133 23203 23302 23320 23331 30021 30131 30201 30210 30223 30322 30333 31002 31013 31020 31031 31130 31211 31301 31332 32001 32023 32100 32111 32203 32212 32331 33033 33101 33110 33123 33132 33231 33312 33330'),
 ('Z4 best', 4, 'Z4', '00000 00013 00022 00031 00130 00202 00301 00323 01030 01133 01201 01313 01322 01331 02011 02101 02110 02132 02213 02222 02321 02330 03001 03122 03203 03212 03230 03320 10003 10012 10102 10111 10201 10223 10232 10300 10322 11002 11011 11020 11033 11110 11213 11303 12023 12113 12131 12230 12302 12311 13000 13121 13233 13310 13332 20011 20123 20200 20312 20330 21023 21032 21100 21131 21212 21320 22000 22022 22103 22112 22211 22233 22301 23021 23102 23210 23223 23313 23331 30010 30100 30212 30221 30320 30333 31022 31112 31121 31220 31233 31301 32030 32120 32201 32313 32322 33002 33011 33033 33110 33123 33132 33231 33303'),
 ('Z4 heuristic', 4, 'Z4', '00000 00031 00112 00121 00220 00233 00332 01021 01102 01133 01201 01210 01313 02011 02101 02222 02303 02321 02330 03001 03023 03032 03100 03212 03333 10030 10102 10201 10210 10223 10322 11033 11123 11200 11231 11312 12001 12010 12023 12032 12113 12203 12311 12333 13013 13121 13130 13202 13220 13301 13310 20002 20011 20033 20110 20222 20303 20330 21001 21010 21023 21113 21122 21131 21203 21221 21311 21320 22031 22103 22211 22220 22332 23012 23111 23133 23232 23300 23322 30023 30113 30131 30221 30230 30302 30311 31022 31031 31130 31202 31301 31310 31323 31332 32003 32012 32102 32120 32133 32232 32300 32331 33020 33132 33213 33231 33303'),
]

def add(a,b,group):
    return a^b if group=='F4' else (a+b) % (3 if group=='F3' else 4)

def vsum(x,group):
    s=0
    for a in x: s=add(s,a,group)
    return s

def periods(T,q,n,group):
    return [v for v in product(range(q),repeat=n)
            if all(tuple(add(a,b,group) for a,b in zip(x,v)) in T for x in T)]

def rank(rows,p,n):
    a=[list(r) for r in rows]; k=0
    for j in range(n):
        i=next((i for i in range(k,len(a)) if a[i][j]%p),None)
        if i is None: continue
        a[k],a[i]=a[i],a[k]
        a[k]=[(v*pow(a[k][j],-1,p))%p for v in a[k]]
        for i in range(k+1,len(a)):
            c=a[i][j]
            a[i]=[(x-c*y)%p for x,y in zip(a[i],a[k])]
        k+=1
    return k

def binary_affine_rank(T):
    z=min(T)
    return rank([tuple(bit for a,b in zip(x,z) for bit in ((a^b)&1,(a^b)>>1)) for x in sorted(T)],2,2*len(z))

for name,q,group,data in CASES:
    rows=[tuple(map(int,w)) for w in data.split()]; T=set(rows); n=q+1; b=q**(q-1)
    assert len(T)==len(rows) and all(len(x)==n and max(x)<q for x in T)
    assert all(vsum(x,group)==0 for x in T)
    misses=0; faces=0
    for ij in combinations(range(n),2):
        fixed=[i for i in range(n) if i not in ij]
        seen={tuple(x[i] for i in fixed) for x in T}
        faces+=q**(n-2); misses+=q**(n-2)-len(seen)
    assert misses==0
    stab=periods(T,q,n,'F3' if q==3 else 'F4')
    print(name, 'size',len(T),'b',b,'s',len(T)-b,'claimed lower',Fraction(q-1,q)*b,'faces',faces,'miss',misses)
    print('  additive field-symbol periods:',stab)
    # Any rank-4 saturation requires a field-linear kernel of dimension n-4.
    print('  kernel dimension required',n-4,'period cardinality required at least',q**(n-4),'possible',len(stab)>=q**(n-4))
    if q==4:
        print('  XOR affine rank over F2:',binary_affine_rank(T),'XOR zero-sum hull:',all(vsum(x,'F4')==0 for x in T))
        if group=='Z4': print('  Z4 periods:',periods(T,q,n,'Z4'))
    else:
        # Rank 4 => Lambda invertible. Use identity and u=(1,1,1,1).
        cols=[tuple(int(i==j) for i in range(4)) for j in range(4)]
        diffs=[tuple((a-b)%3 for a,b in zip(c,cols[0])) for c in cols[1:]]
        D=set()
        for a,b in combinations(cols,2):
            v=tuple((x-y)%3 for x,y in zip(a,b)); lead=next(x for x in v if x)
            D.add(tuple(x*pow(lead,-1,3)%3 for x in v))
        print('  normalized columns:',cols,'affine rank',rank(diffs,3,4),'secant direction count',len(D),'directions span rank',rank(sorted(D),3,4))

```

## 7. Unveränderte Rohausgabe

```text
F3 optimum size 13 b 9 s 4 claimed lower 6 faces 54 miss 0
  additive field-symbol periods: [(0, 0, 0, 0)]
  kernel dimension required 0 period cardinality required at least 1 possible True
  normalized columns: [(1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)] affine rank 3 secant direction count 6 directions span rank 3
F4 best size 95 b 64 s 31 claimed lower 48 faces 640 miss 0
  additive field-symbol periods: [(0, 0, 0, 0, 0)]
  kernel dimension required 1 period cardinality required at least 4 possible False
  XOR affine rank over F2: 8 XOR zero-sum hull: True
F4 ILP size 111 b 64 s 47 claimed lower 48 faces 640 miss 0
  additive field-symbol periods: [(0, 0, 0, 0, 0)]
  kernel dimension required 1 period cardinality required at least 4 possible False
  XOR affine rank over F2: 8 XOR zero-sum hull: True
Z4 best size 104 b 64 s 40 claimed lower 48 faces 640 miss 0
  additive field-symbol periods: [(0, 0, 0, 0, 0)]
  kernel dimension required 1 period cardinality required at least 4 possible False
  XOR affine rank over F2: 9 XOR zero-sum hull: False
  Z4 periods: [(0, 0, 0, 0, 0)]
Z4 heuristic size 107 b 64 s 43 claimed lower 48 faces 640 miss 0
  additive field-symbol periods: [(0, 0, 0, 0, 0)]
  kernel dimension required 1 period cardinality required at least 4 possible False
  XOR affine rank over F2: 9 XOR zero-sum hull: False
  Z4 periods: [(0, 0, 0, 0, 0)]
```
