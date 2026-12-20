Außerhalb der Stufen, ungeprüft, kein Status.

# Lemma Z: Nahpaarmasse und ein Hindernis aus Kugellöchern

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| Die unbedingte Schranke \(D_2/q^2+D_3/q^3+D_4/q^4=O_C(B)\) bleibt offen. | offen | Geradeneinfache Fensterarrays; kein unbedingtes Gegenarray. |
| Für \(r=2\) genügt entweder \(D_0=O_C(d)\) oder eine gemischte Distanz-2-Paarzahl \(O_C(qd)\) für **einen** der beiden Anker. | bewiesen, bedingt | Volle Stärke \(q\), festes Ankerpaar. |
| Große alte Marginalschwankungen zwingen \(D_4/q^4\) nach oben. Insbesondere erzwingt ein Überschuss \(\omega(Q/q)\) in einem Schnitt mit zwei festen alten Werten bereits \(D_4/q^4=\omega(B)\). | bewiesen, bedingt | Geradeneinfaches Fenster; nur Konzentration der alten Doppelbelegungen als Zusatzannahme. |
| Hat eine Fensterfolge \(\omega(B/\sqrt q)\) **Kugellöcher** im vollen \(q+2\)-dimensionalen Raum, lässt sie sich durch Zeilenzusatz in Fensterarrays mit \(D_4/q^4=\omega(B)\) überführen. Bei \(\Omega(qB)\) Löchern kann man zugleich \(D_3/q^3=\Omega(Bq)\), \(D_4/q^4=\Omega(Bq^2)\) erzwingen. | bewiesen, bedingt | Echte Arrays nach der Ergänzung; Fensterkonstante höchstens \(C+1\); keine Annahme an Linearität, kein Beleg für die Existenz der vorausgesetzten Folgen. |
| Projektionen, Paarbilanz, Ergänzung und die Abstandszähler an kleinen Tests kontrolliert. | gerechnet | Keine Asymptotik- oder Existenzprüfung. |

OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Lesestand [main, 0d7bb0b9fc85e0ddefac7f987d6805568548893d](https://github.com/Justus42/covering-arrays-theory/tree/0d7bb0b9fc85e0ddefac7f987d6805568548893d). Nur gelesen; kein Lean. \(Q=q^{q-2}\), \(B=q^q\), \(d\le CQ\). Fixiere zwei Anker. Alte Wörter sind \(x\in[q]^q\); \(A(x)\) ist die Menge der tatsächlich belegten Ankerpaare über \(x\), \(w(x)=|A(x)|-1\). Die alte Projektion ist surjektiv. Geradeneinfachheit macht \(A(x)\) zum Matching, also \(0\le w(x)\le q-1\) und \(\sum w=d\). Die \(D_r\) zählen geordnete Paare wie in Nr. 304.

## 1. Obere Schranken: volle gemischte Projektionen geben einen \(D_2\)-Test

Eine alte Gerade \(L\) in Richtung \(i\) habe Überschuss \(e_i(L)=\sum_{x\in L}w(x)\). Fixiere einen Ankerwert \(u\); der andere Anker heiße \(v\). Die gemischte Projektion, die \(i,v\) weglässt, erzwingt
\[
 b_i^u(L)=\#\{(x,u,v)\in S:x\in L\}-1\ge0,\qquad
 \sum_u b_i^u(L)=e_i(L).
\]
Schreibe \(N_v\) für die Zahl ungeordneter Paare, die sich genau in \(v\) und **einer** alten Koordinate unterscheiden. Die gemischten Fasern sind Teilpermutationen, daher zählt \(\binom{1+b_i^u(L)}2\) genau ihre Distanz-2-Paare. Jede alte Richtung hat gemischten Überschuss \(d\), also
\[
 \sum_{i,u,L}(b_i^u(L))^2=2N_v-qd,\qquad
 \sum_{i,L}e_i(L)^2=qD_0+D_1\le q(2N_v-qd). \tag{1}
\]
Für jede alte Zweiebenenrichtung \(\{i,j\}\) zerlege die Ebene \(F\) sowohl in \(i\)- als auch in \(j\)-Geraden. Cauchy in den \(q\) Geraden und Mittelung der beiden Zerlegungen liefern, mit \(e(F)=\sum_{x\in F}w(x)\),
\[
 \binom q2D_0+(q-1)D_1+D_2
 =\sum_{F}e(F)^2
 \le \frac{q(q-1)}{2}\sum_{i,L}e_i(L)^2. \tag{2}
\]
Links ist die Buchung exakt: Ein Paar in Abstand zwei sitzt in einer Ebene, in Abstand eins in \(q-1\), ein Diagonalterm in \(\binom q2\). Somit \(D_2/q^2\le (q-1)(2N_v-qd)/2\); man darf das Minimum über die beiden Anker nehmen. \(N_v=O_C(qd)\) reicht. Die obere Schranke \(N_v\le q^2d/2\) allein verliert noch einen Faktor \(q\): Sie benutzt nur \(m_F\le q\) und den Überschuss \(d\) je Richtung.

Zweiter, unabhängiger Test: \(D_0=2n_{uv}-d\), wo \(n_{uv}\) die ungeordneten Paare mit Unterschied genau in beiden Ankern zählt. Das folgt direkt aus dem Matching \(A(x)\). Durch \(2w(x)w(y)\le w(x)^2+w(y)^2\) gilt \(D_2\le\binom q2(q-1)^2 D_0\). Somit genügt \(n_{uv}=O_C(d)\). Ein Satz-2-Ankerpaar aus Nr. 302 muss diese Zusatzannahme nicht erfüllen.

Für alle drei Abstände folgt noch ein einheitliches, exakt messbares Kriterium. Für alte Vierkoordinaten-Schnitte \(G\) gilt
\[
 \sum_G e(G)^2=\sum_{r=0}^4\binom{q-r}{4-r}D_r.
\]
Nach Division durch \(q^4\) ist dies bis auf absolute feste Faktoren \(D_*\) aus Nr. 304. In der Summe läuft \(G\) über alle alten Richtungs-Vierer und alle festen Werte. Weil \(\sum_G e(G)=\binom q4d\), reichen z. B. \(e(G)=O_C(q^2)\) in sämtlichen solchen Schnitten, oder diese Schranke **im nach \(e(G)\) gewichteten Mittel**. Die triviale Kapazität liegt bei \(q^4(q-1)\) pro Schnitt, also weit darüber. (1)–(2) benutzen die tatsächlichen gemischten Projektionen; kein Trefferanteil geht ein.

## 2. Untere Schranke: ein konzentrierter alter Schnitt lässt sich nicht durch Fernpaare verstecken

Fixiere beliebige \(h\) alte Koordinaten \(I\), mit \(m=q-h\ge q/2\). Schreibe \(d_a=\sum_{x_I=a}w(x)\). Für \(r=2,3,4\) und hinreichend großes \(q\) gilt mit absoluten, von \(r\) abhängigen Konstanten
\[
 \frac{D_r}{q^r}\ \ge\
 \frac{\binom mr(q-1)^r}{q^r q^m}\sum_a d_a^2 - K_r D_0
 \ \ge\ c_r\frac{q^r}{q^m}\sum_a d_a^2-O_{C,r}(B/q). \tag{3}
\]
Das ist eine Schranke für den **exakten** Abstand \(r\), nicht nur für „höchstens \(r\)“.

**Herleitung.** Auf dem alten \(m\)-Würfel ist die Adjazenzmatrix für Abstand \(r\) die Summe der Tensoroperatoren, die in \(r\) Koordinaten \(J_q-I_q\), sonst die Identität anwenden. Auf einem Tensor mit \(\ell\) konstanten Faktoren und \(m-\ell\) Faktoren der Summe null ist ihr Eigenwert
\[
 K_{m,r}(\ell)=\sum_{j=0}^r(-1)^{r-j}\binom{\ell}{j}\binom{m-\ell}{r-j}(q-1)^j .
\]
Die konstante Komponente liefert den ersten Term von (3). Die übrigen Eigenwerte sind mindestens \(-K_r q^r\): Bei \(\ell\le19\) folgt das direkt aus der endlichen Summe und \(m\le q\). Bei \(\ell\ge20\) dominiere den Betrag jedes Terms \(j<r\) durch den letzten positiven Term \(j=r\) mal \(\binom rj (2/(\ell-r+1))^{r-j}\). Die Summe dieser Faktoren ist höchstens \((1+2/17)^4-1<1\). Für die nichtkonstante Komponente reicht folglich der quadratische Fehler \(K_r\|w\|_2^2\) nach Normierung. Über alle Schnitte summieren und die nichtnegativen Paare zwischen verschiedenen Schnitten weglassen. Schließlich gilt \(D_0\le(q-1)d=O_C(B/q)\). Der Beweis ist feldfrei.

Zum Beispiel \(h=2,r=4\): Ein Schnitt mit \(d_a/ (Q/q)\to\infty\) reicht für \(D_4/q^4=\omega(B)\). Umgekehrt würde \(D_4/q^4=O_C(B)\) notwendig für **jede** Wahl von \(h\le q/2\) festen alten Koordinaten
\[
 \sum_a d_a^2=O_C(B^2/q^{h+4})
\]
erzwingen. Die gesuchte obere Schranke verlangt also eine echte quadratische Verteilungskontrolle auf alten Marginalen. Weder der Überschuss \(d\) je Projektion noch die Einzelkapazität einer Faser gibt diese obere Kontrolle. Gleichung (3) beweist nicht, dass die Konzentration in einem Fenster tatsächlich eintritt.

## 3. Bedingter Gegenmechanismus durch echte Zeilenergänzung

Ein **Kugelloch** ist hier ein Wort in \([q]^{q+2}\), dessen voller Hammingabstand von \(S\) mindestens zwei ist. Sei \(H_0\) die Anzahl solcher Wörter. Die Paarbilanz aus Nr. 302 Satz 1 gibt
\[
 H_0+\sum_{x:\mathrm{cov}(x)\ge1}\binom{\mathrm{cov}(x)-1}{2}
 =2n_2-((q-1)B+(q^2+q-1)d).
\]
Denn für \(\mathrm{cov}=0\) ist die Differenz zwischen \(\binom{\mathrm{cov}}2\) und \(\mathrm{cov}-1\) genau 1. Insbesondere \(H_0=O_C(qB)\), da \(2n_2\le q\binom{q+2}{2}d\) nach den exakten Projektionsbudgets und \(m_F\le q\). Diese Identität gibt **keine** passende untere Schranke für \(H_0\); der zweite nichtnegative Term kann den Spielraum verbrauchen.

**Ergänzung.** Fixiere \(h=1\) oder \(2\) alte Koordinaten. Unter ihren \(q^h\) Slices enthält einer mindestens \(H_0/q^h\) Löcher. Der Hamminggraph auf den freien Koordinaten hat eine eigentliche \(q\)-Färbung: Verknüpfe die Symbole nacheinander mit einer beliebigen lateinischen Verknüpfung. Bei Änderung nur eines Symbols durchläuft die Farbe bijektiv alle Werte (alle sonstigen linken und rechten Translationen sind Bijektionen). Eine Farbklasse liefert mindestens \(H_0/q^{h+1}\) Löcher, deren paarweiser Abstand wenigstens zwei beträgt. Füge aus ihr
\[
 s=\min\{Q,\lfloor H_0/q^{h+1}\rfloor\}
\]
Wörter hinzu. Jedes neue Wort hat Abstand mindestens zwei zum ganzen alten \(S\), und untereinander haben sie dieselbe Eigenschaft. **Alle** Projektionsüberdeckungen bleiben erhalten, weil kein altes Wort entfernt wird. So entsteht ein tatsächliches geradeneinfaches \(S^+\) mit \(d^+\le(C+1)Q\). Unabhängig vom Ergebnis der Ergänzung ist der alte Zuwachs \(\Delta=w^+-w\ge0\), vollständig in dem einen Slice, von Masse \(s\) und mit \(\Delta\le q-1\). Für ein ursprünglich nach Nr. 302 gewähltes Ankerpaar bleibt dessen Schwerinzidenz-Untergrenze gültig: Die Schwelle \((q-4)/(d/Q)\) sinkt und alte schwere Inzidenzen verschwinden nicht. Die Färbung dient nur der Abstandsauswahl, nicht als Arraymodell.

Wende (3) auf \(\Delta\) an; wegen Nichtnegativität gilt \(D_r(w^+)\ge D_r(\Delta)\). Es folgt
\[
 \frac{D_r(w^+)}{q^r}\ \ge\ c_r q^{r+h}\frac{s^2}{B}-O_r(qs).
\]
Der Fehler ist \(O(B/q)\). Zwei Fälle:
- **\(h=1,r=4\):** Für \(H_0\ge2q^2\) ist der führende Term mindestens ein absolutes Vielfaches von \(\min\{qB,\ qH_0^2/B\}\). Falls \(H_0=\omega(B/\sqrt q)\), ist damit \(D_4(w^+)/q^4=\omega(B)\).
- **\(h=2,r=3,4\):** Falls \(H_0=\Omega(qB)\), ist \(s=\Omega(Q)\); daraus folgen \(D_3(w^+)/q^3=\Omega(Bq)\) und \(D_4(w^+)/q^4=\Omega(Bq^2)\).

**Konsequenz für Nr. 304 (4).** Bei \(D_4/q^4=\omega(B)\) ist die geometrische Vorfaktor-Schranke dort nicht mehr von der gewünschten Ordnung: Der exakte Koeffizient \(L_4=3\) liefert \(P/b^2\ge 3D_4/b^2=\omega(Bq^2)\) (im Fenster \(b=\Theta_C(q)\): Aus \(q\binom{q+2}{2}d\ge (q-1)B\) folgt \(d/Q\ge q(q-1)/\binom{q+2}{2}\), also eine positive untere Schranke). Das ist **keine** untere Schranke für tatsächliche schwer–schwer-Schnitte. Sie zeigt, warum die ungewichtete Nahpaarmasse als eigenständige Voraussetzung nicht aus einem Argument folgen kann, das zugleich solche Lochfolgen zulässt. Insbesondere würde ein universelles \(O_C(B)\) für alle festen Fensterkonstanten bereits \(H_0=O_C(B/\sqrt q)\) in **jedem** ursprünglichen Fenster erzwingen (anwenden auf das erweiterte Fenster \(C+1\)). Das ist eine neue, direkt messbare Prüfbedingung, nicht eine Behauptung, dass Lochfolgen existieren.

**Abbruchstelle.** Nicht gezeigt ist, ob echte Fensterarrays überhaupt solche Kugellochmengen oder alte Marginalspitzen haben. Die bekannte Paarbilanz kontrolliert nur die **Summe** der Lochzahl und der Mehrfachüberdeckungskorrektur; sie trennt die beiden nicht auf der Skala \(B/\sqrt q\). Auf der Oberseite fehlt entweder die quadratische Kontrolle der alten Vierkoordinaten-Schnitte oder schon für den Radius-2-Test die entsprechend stärkere gemischte Paarschranke. Der Trefferanteil wurde nicht als Eingang benutzt; (St) wurde nicht bearbeitet.

Quellen: [Nr. 304 §2](https://github.com/Justus42/covering-arrays-theory/blob/0d7bb0b9fc85e0ddefac7f987d6805568548893d/docs/fernziel/R3_TQ_SCHWER_SCHWER_DOT.md), [Nr. 302 §§2–3](https://github.com/Justus42/covering-arrays-theory/blob/0d7bb0b9fc85e0ddefac7f987d6805568548893d/docs/fernziel/claude/R3_TQ_NABEN_DICHOTOMIE_FABLE.md), [Nr. 303](https://github.com/Justus42/covering-arrays-theory/blob/0d7bb0b9fc85e0ddefac7f987d6805568548893d/docs/fernziel/R3_TQ_NABENARMUT_DOT.md), [Nachträge 106–109](https://github.com/Justus42/covering-arrays-theory/blob/0d7bb0b9fc85e0ddefac7f987d6805568548893d/docs/fernziel/R3_TQ_ABNAHME_2_CLAUDE.md).

## Anhang: ausgeführter Python-Prüfer

Standardbibliothek. Erzeugt ein geradeneinfaches vollständiges Kleinarray, erhält ein vorgegebenes Kugelloch und ergänzt es in einer Farbklasse eines 3-fixierten Slices. Prüft sämtliche Projektionen vor und nach der Ergänzung, die gemischte Rechnung, die Paarbilanz und die Abstandszähler. \(q=4\): vor/nach der Ergänzung 691/700 Zeilen und 429/400 Kugellöcher. Die Kleinprobe liegt **nicht** im asymptotischen Fenster.



```python
from collections import Counter
from itertools import combinations, product
from math import comb

def C(n,k):
    return comb(n,k) if 0<=k<=n else 0
def drop(x,J): return tuple(a for i,a in enumerate(x) if i not in J)
def hd(x,y): return sum(a!=b for a,b in zip(x,y))
def sphere(x,q):
    yield x
    for i,a in enumerate(x):
        for v in range(q):
            if a!=v: yield x[:i]+(v,)+x[i+1:]
def distances(w,t=4):
    D=[0]*(t+1)
    for x,a in w.items():
        for y,b in w.items():
            r=hd(x,y)
            if r<=t: D[r]+=a*b
    return D

def full(q,S):
    assert all(len({drop(x,J) for x in S})==q**q
               for J in combinations(range(q+2),2))
    assert all(len({drop(x,(j,)) for x in S})==len(S)
               for j in range(q+2))

def check(q,S):
    full(q,S)
    B=q**q
    w0=Counter(x[:q] for x in S)
    assert len(w0)==B
    w={x:a-1 for x,a in w0.items() if a>1}
    d=len(S)-B
    D=distances(w)
    # Exact fourth-cube identity.
    U=0
    for J in combinations(range(q),4):
        F=Counter()
        for x,t in w.items(): F[drop(x,J)]+=t
        U+=sum(v*v for v in F.values())
    assert U==sum(C(q-r,4-r)*D[r] for r in range(5))
    # One-anchor mixed line sums (last anchor omitted in projection).
    also=0
    for i in range(q):
        E=Counter(drop(x,(i,q+1)) for x in S)
        b={t:n-1 for t,n in E.items()}
        assert len(b)==B and min(b.values())>=0 and sum(b.values())==d
        also+=sum(n*n for n in b.values())
    assert q*also>=q*D[0]+D[1]
    U2=C(q,2)*D[0]+(q-1)*D[1]+D[2]
    assert 2*U2<=q*(q-1)*(q*D[0]+D[1])
    # Exact radius-one bookkeeping of Nr. 302.
    cov=Counter(y for x in S for y in sphere(x,q))
    holes= q**(q+2)-len(cov)
    slack=2*sum(hd(x,y)==2 for x,y in combinations(S,2))
    slack-= (q-1)*B+(q*q+q-1)*d
    assert slack==holes+sum(C(k-1,2) for k in cov.values())
    return holes,D,cov

def toy_and_augmentation():
    q=4
    # A Latin square is only a graph colouring for this finite check.
    L=((0,1,2,3),(1,0,3,2),(2,3,1,0),(3,2,0,1))
    def colour(x):
        h=x[0]
        for a in x[1:]:h=L[h][a]
        return h
    p=(0,)*(q+2)
    S={x for x in product(range(q),repeat=q+2)
       if colour(x)==0 and hd(x,p)>1}
    # Thin to make the power sum diagnostics less symmetric, retaining covers.
    masks=list(combinations(range(q+2),2))
    G=[Counter(drop(x,J) for x in S) for J in masks]
    for x in sorted(S):
        keys=[drop(x,J) for J in masks]
        if all(g[k]>1 for g,k in zip(G,keys)):
            S.remove(x)
            for g,k in zip(G,keys):g[k]-=1
    H,D,cov=check(q,S)
    assert p not in cov
    slab=p[:3]
    Dsub=[x for x in product(range(q),repeat=q+2)
          if x[:3]==slab and x not in cov and colour(x)==colour(p)]
    H2,D2,_=check(q,S|set(Dsub))
    assert Dsub and D2[0]>=D[0]
    print("q,N,H,D before:",q,len(S),H,D)
    print("q,N,H,D after: ",q,len(S|set(Dsub)),H2,D2)

def K(q,m,r,ell):
    return sum((-1)**(r-j)*C(ell,j)*C(m-ell,r-j)*(q-1)**j
               for j in range(r+1))
def spectral_counts():
    for q in range(8,41):
        for m in (q//2,q-3,q):
            for r in (2,3,4):
                if m<r:continue
                vals=[K(q,m,r,ell) for ell in range(m+1)]
                assert vals[-1]==C(m,r)*(q-1)**r
                assert not any(v<0 for v in vals[20:])
                assert min(vals)>=-q**r*C(19+r,r)
    print("Krawtchouk checks: q=8..40, r=2..4")

if __name__=="__main__":
    toy_and_augmentation()
    spectral_counts()

```
