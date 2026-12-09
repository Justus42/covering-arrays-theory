# R3-TQ: KORANG-S4 – periodische echte Mengen

**Ergebnis (Beweis):** Die verlangte ω-Aussage gilt für sämtliche surjektiven Λ mit Korang s ≤ 4, auch mit Nullspalten und proportionalen Spalten. Für s = 4 folgt explizit

\[
 \delta_4=|W|-q^2\ \ge\ \left\lceil
 \frac{\sqrt{(J+q+1)^2+4Jq^2(q-1)}-(J+q+1)}{2J}
 \right\rceil,\qquad J=\binom{q+2}{2}.
\]

Insbesondere δ₄ ≥ (√q)/3 und asymptotisch δ₄ ≥ (√2−o(1))√q. Somit d ≥ q^{q−3/2}/3. Das Hauptziel ist erreicht. Eine lineare Untergrenze δ₄ ≥ cq wird hier **nicht** bewiesen. B2 lässt sich für echte Mengen reparieren und sogar ohne seine Unabhängigkeitsannahme über Dreiergruppen beweisen; die Abhängigkeit seiner Konstanten liefert jedoch nicht die stärkere lineare Schranke.

**Ergebnis (exakte endliche Prüfung):** Für s = 3 beträgt das Minimum von |W| über *alle* zulässigen surjektiven Λ bei q = 3 genau 4, bei q = 4 genau 6. Für das Hyperoval bei q = 4 ist es dagegen genau 7. Jamisons stärkere Schranke δ₃ ≥ q−1 ist also für allgemeine Λ falsch, selbst wenn alle Spalten paarweise unabhängig sind.

**Lesestand:** `Justus42/covering-arrays-theory`, [`main @ ed6d5b017d5ae66b15df31dc6bb0783ef98bf6db`](https://github.com/Justus42/covering-arrays-theory/commit/ed6d5b017d5ae66b15df31dc6bb0783ef98bf6db). Auftrag und die vorgegebenen Lesestellen jeweils am festen Commit abgerufen:

- `docs/fernziel/AUFTRAG_R3_TQ_KORANG_S4.md`;
- `claude/R3_TQ_M3P_GEGENKONTO_FABLE.md`, Satz T, K1, §4 B1/B2;
- `claude/R3_TQ_IDEEN_KORRELATION_FABLE.md`, Ansatz 2;
- `R3_TQ_IDEEN_KORRELATION_CHATGPT.md`, Ansatz 3;
- `R3_TQ_IDEEN_KORRELATION_SICHTUNG_CLAUDE.md`;
- `IDEEN_FABLE.md`, §3.2 (RG).

Die letzten fünf Pfade sind relativ zu `docs/fernziel/`. Keine Repo-Änderung, keine externe Literaturrecherche, keine Nutzung der parallel laufenden Messung. Die folgenden Beweise sind eigenständige Herleitungen, keine bereits abgenommenen Repo-Sätze. Literaturangaben aus dem eigenen Wissen; nicht extern bibliografisch nachgeprüft.

## 1. Reduktion

**Status: Beweis.** Setze n=q+2, V=F_q^s und U_{ij}=span(λ_i,λ_j). Echt bedeutet, dass jede achsenparallele Zweifläche im ursprünglichen Würfel S trifft, äquivalent zur Stärke q=n−2.

Für feste Werte x_k (k≠i,j) ist die zugehörige Zweifläche

\[
 F=x+\langle e_i,e_j\rangle,\qquad \Lambda(F)=\Lambda x+U_{ij}.
\]

Da S=Λ^{-1}(W), gilt F∩S≠∅ genau dann, wenn W∩(Λx+U_{ij})≠∅. Die Implikation zurück benutzt, dass jedes Element dieser Nebenklasse tatsächlich das Bild eines Punktes von F ist; Injektivität ist nicht erforderlich. Alle Nebenklassen von U_{ij} kommen vor: Λ ist surjektiv, und die Bilder der übrigen n−2 Spalten spannen V/U_{ij} auf. Damit ist S echt genau dann, wenn

\[
 W+U_{ij}=V\qquad\text{für alle }i<j.
\tag{1}
\]

Das gilt auch bei Rang 1 (proportionale Spalten oder eine Nullspalte) und Rang 0 (zwei Nullspalten). Allgemein muss dann |W| ≥ q^{s-r_{ij}}, r_{ij}=dim U_{ij}, gelten. Bei Rang 0 zwingt (1) sogar W=V. Eine getroffene Quotientennebenklasse mit m Punkten aus W liefert in jeder ihrer Urbild-Zweiflächen exakt q^{2-r_{ij}}m Punkte aus S.

Jede Faser von Λ hat q^{n−s} Elemente. Daher |S|=q^{n−s}|W| und

\[
 d=|S|-q^q=q^{q+2-s}(|W|-q^{s-2})=q^{q+2-s}\delta_s.
\tag{2}
\]

Bei s≥2 ist δ_s ganzzahlig; bei s<2 kann der Ausdruck q^{s−2} gebrochen sein, (2) gilt trotzdem. In allen Fällen ist d≥0 durch Echtheit. Die Abhängigkeit des Überschusses von q und s in der Auftragsdatei ist richtig.

## 2. Kalibrierung s = 3

**Status: Beweis.** Bei abhängigen Spalten ist |W|≥q². Sonst ergibt |W|=q ein OA der Stärke q und des Index 1 mit q+2 Spalten, im Widerspruch zur Bush-Schranke für t≥q (K. A. Bush, *Orthogonal arrays of index unity*, Ann. Math. Statist. 23 (1952), 426–434). Also δ₃≥1 und d≥q^{q−1}. Ein elementarer Alternativbeweis: Für |W|=q sind alle U_{ij}-Nebenklassen Singletons bezüglich W. Schreibe D_i=W+F_qλ_i. Dann |D_i|=q², D_i∩D_j=W für i≠j (zwei Geradenrichtungen in jeder Nebenklasse schneiden sich eindeutig). Die Vereinigung hätte q+(q+2)(q²−q)=q³+q(q−1)>q³ Punkte – unmöglich.

**Status: Beweis (Jamison für Bögen).** Für ein festes i projiziere längs λ_i auf F_q³/F_qλ_i≅F_q². Die projizierte Menge muss jede affine Gerade in jeder der von den übrigen Spalten erzeugten Richtungen treffen, nach (1). Ist Λ ein (q+2)-Bogen (keine drei projektiven Spaltenpunkte kollinear), sind diese q+1 Richtungen verschieden und erschöpfen PG(1,q). Die affine Blockierschranke liefert |W|≥|π_iW|≥2q−1, also δ₃≥q−1. Fundstellen: R. E. Jamison, *Covering finite fields with cosets of subspaces*, J. Combin. Theory Ser. A 22 (1977), 253–266; A. E. Brouwer und A. Schrijver, *The blocking number of an affine space*, J. Combin. Theory Ser. A 24 (1978), 251–253. Es genügt bereits ein Spaltenpunkt i, von dem aus alle anderen q+1 Punkte verschiedene Sekantenrichtungen liefern.

**Status: Beweis (Grenze).** Bei beliebigem Λ entsprechen die Richtungen nur den verschiedenen projektiven Sekanten durch i; kollineare Dreiergruppen erzeugen Wiederholungen, Nullspalten bzw. proportionale Spalten sogar Nullbilder. Bei fehlender Richtung genügt im isolierten Projektionsproblem eine Gerade dieser fehlenden Richtung mit q Punkten. Das beweist keinen globalen Bau, zeigt aber die Lücke des Jamison-Schlusses. Die expliziten q=3- und q=4-Zeugen in der Codeprüfung unten widerlegen die stärkere Schranke global. Damit bleibt ohne Zusatzannahme δ₃≥1 die hier bewiesene allgemeine Kalibrierung.

## 3. Sprosse s = 4

### 3.1 Prüfung von B2

**Status: Beweis für echte Mengen, mit reparierter Begründung.** Fables B1 benutzt die Größe der Wiederholungsklassen, K1 erzwingt eine schwere Zweifläche. B2 spricht dagegen von Dreierschnittklassen. Die Übergangsaussage benötigt eine Begründung: Ist die echte Menge periodisch, sind in einer festen Zweierorientierung alle Flächen derselben Quotientennebenklasse unter der Kerntranslation äquivalent. Bei unabhängigen Spaltenpaaren beträgt diese Multiplizität q^{n−s}. Der Überschuss einer einzelnen Quotientennebenklasse ist m−1, und dessen Summe über die Klassen ist δ_s. Eine schwere Zweifläche zwingt somit δ_s≥m−1. Bei unabhängigen Dreierspalten gilt analog die Multiplizität q^{n−s} für Dreierschnittklassen; jede echte Dreiersektion enthält mindestens q Punkte, und eine darin enthaltene schwere Zweifläche der Belegung m zwingt mindestens q+m−1 Punkte. Damit erklärt sich der Schritt von K1 zu einem schweren Schnitt. Er ist für das echte Mengenmodell nicht auf eine Dreierschnittformulierung angewiesen.

Aus K1 mit d≤Cq^{q−2} ergibt sich für s=4 und unabhängige Paare δ₄≥2q/C−O(1). Andererseits ist δ₄≤C. Bei festem C ist das für großes q unmöglich. Die Schlussfolgerung ω ist damit richtig, die direkte Umdeutung in δ₄≥cq aber nicht: C ist die angenommene Schranke für δ₄ und keine universelle Konstante unabhängig von δ₄. Fables Dreierunabhängigkeitsannahme schließt außerdem Konfigurationen aus, die der vorliegende Auftrag ausdrücklich einschließt. Der folgende Beweis beseitigt beide Unklarheiten und benötigt keinerlei M3P-Begriffe oder Sätze über Konten.

### 3.2 Eigenständiger Quotientenbeweis

**Status: Beweis.** Sei V=F_q⁴, n=q+2, J=binom(n,2), M=|W|=q²+δ, δ=δ₄. Angenommen, W erfüllt (1).

**Fall A – mindestens ein abhängiges Paar.** Rang höchstens 1 liefert M≥q³, somit δ≥q²(q−1). Bei Rang 0 gilt sogar M=q⁴. Beide Schranken sind stärker als die nachfolgende allgemeine quadratische Ungleichung. Es genügt daher, Fall B zu untersuchen.

**Fall B – alle Paare unabhängig.** Definiere die Vereinigungen belegter Geraden

\[
 L_i=\mathbb F_q\lambda_i,\qquad D_i=W+L_i\subset V,
 \qquad h(x)=|\{i:x\in D_i\}|.
\]

1. Für jedes i wähle j≠i. Nach (1) trifft W alle q² Nebenklassen von U_{ij}. Jede solche Nebenklasse enthält mindestens eine volle L_i-Gerade in D_i. Die Nebenklassen sind disjunkt; daher |D_i|≥q³. Folglich

   \[
   \sum_{x\in V}(h(x)-1)=\sum_i|D_i|-q^4\ge(q+2)q^3-q^4=2q^3.
   \]

2. Auf W ist h=n. Außerhalb W können wir die Beiträge für h≤1 bei der oberen Abschätzung weglassen. Für h≥2 gilt h−1≤binom(h,2). Deshalb

   \[
   (q-1)q^2-(q+1)\delta
   =2q^3-(q+1)M
   \le \sum_{x\notin W}\binom{h(x)}2
   =\sum_{i<j}|(D_i\cap D_j)\setminus W|.
   \tag{3}
   \]

   Das Vorzeichen bleibt auch dann korrekt, wenn die linke Seite negativ ist.

3. Fixiere i<j und eine Nebenklasse F von U_{ij}. Sei m_F=|W∩F|≥1. Da L_i und L_j unabhängig sind, ist F ein q×q-Gitter. Seine von W belegten L_i- bzw. L_j-Geraden seien a_F bzw. b_F an der Zahl. Jeder Schnittpunkt einer solchen L_i- und L_j-Geraden ist eindeutig, also

   \[
   |F\cap D_i\cap D_j|=a_F b_F\le m_F^2,
   \qquad |(F\cap D_i\cap D_j)\setminus W|\le m_F(m_F-1).
   \]

   Dabei entstehen D_i und D_j innerhalb F ausschließlich aus W∩F, weil beide Richtungen in U_{ij} liegen. Es gibt q² Nebenklassen und ihre Gesamtbelegung ist M; somit Σ_F(m_F−1)=δ und m_F≤δ+1. Also

   \[
   |(D_i\cap D_j)\setminus W|
   \le\sum_F m_F(m_F-1)\le(\delta+1)\delta.
   \tag{4}
   \]

4. Einsetzen von (4) in (3) liefert

   \[
   \boxed{q^2(q-1)\le (q+1)\delta+J\delta(\delta+1).}
   \tag{5}
   \]

   Das gilt auch in Fall A, weil dort bereits (q+1)δ≥q²(q−1) ist. Keine Annahme über Dreiergruppen. ∎

### 3.3 Explizite Folgen

**Status: Beweis.** Aus (5) ergibt sich die ganzzahlige Wurzelschranke am Anfang. Da J~q²/2, ist ihre rechte Seite vor Aufrundung (√2−o(1))√q. Insbesondere δ≥1. Eine für alle Primzahlpotenzen q≥2 bequeme Konstante folgt aus

\[
 q^2(q-1)\le (2J+q+1)\delta^2=(q+1)(q+3)\delta^2,
\]

also δ²≥q²(q−1)/((q+1)(q+3))≥2q/15>q/9. Folglich

\[
 \frac{d}{q^{q-2}}=\delta_4\ge\frac{\sqrt q}{3}\longrightarrow\infty.
\]

Sogar d≥(√2−o(1))q^{q−3/2}. Das ist eine explizite Ω-Schranke mit einem Faktor √q gegenüber der Ausgangsschwelle, aber kein Faktor q. Der Engpass einer stärkeren Folgerung aus diesem Beweis ist (4): Ein einzelnes Gitter könnte im abstrakten Belegungskonto δ+1 Punkte tragen und dann δ(δ+1) Außengitterpunkte erzeugen. Eine uniforme Verbesserung auf δ≥cq müsste insbesondere zusätzliche Beschränkungen der gleichzeitigen Realisierbarkeit solcher Gitter über mehrere Orientierungen nutzen. Ich behaupte nicht, dass die quadratische Schranke optimal ist.

**Status: Beweis für alle kleineren Koränge.** Für s=3 ergibt §2 d≥q^{q−1}. Für s=2 gibt es nur q+1 projektive Richtungen, aber q+2 Spalten. Also existiert ein abhängiges Paar (einschließlich Nullspalten), und (1) erzwingt |W|≥q. Dann d≥(q−1)q^q. Für s=1 ist W nicht leer, also d≥q^{q+1}−q^q; für s=0 ist W der ganze nulldimensionale Raum, S der ganze Würfel und d=(q²−1)q^q. Diese Schranken sind sämtlich mindestens q^{q−3/2}/3. Die Aussage gilt damit uniform für s≤4, auch wenn s mit q zwischen diesen Werten wechselt.

**Status: Beweis der Abgrenzung zu RG.** Satz RG aus `IDEEN_FABLE.md` §3.2 betrifft Rang-Arrays A_T^π, in denen eine lineare Abhängigkeit von gelabelten Vektoren die Zugehörigkeit eines Worts entscheidet; Nullblöcke eines Codeworts erzwingen vollständige Achsengeraden. Dort folgt d≥(q−1)q^{q−2} für t=q aus diesen Achsengeraden. Der Parameter s in RG bezeichnet die Ordnung des verwendeten projektiven Labelraums, nicht den Korang von Λ. Hier wird ausschließlich Invarianz unter einem F_q-linearen Kern und die Nebenklassenbedingung benutzt. Es ist nicht gezeigt, dass Rang-Arrays periodisch mit Korang ≤4 sind oder umgekehrt. RG liefert in seiner Klasse die stärkere Ordnung q^{q−1}; der vorliegende Beweis ist davon unabhängig.

## 4. Prüfpflicht: eigener Code

**Status: endliche Prüfung, nicht Grundlage des asymptotischen Beweises.** Python mit NumPy und SciPy; für F₄ ist 2=α, 3=α+1 und α²=α+1. Für q=3,4,5 wurden bei s=3 und s=4 insgesamt 23 surjektive Spaltenkonfigurationen verwendet: rationale Normkurve samt Zusatzpunkt (bei s=3,q=4 ein Hyperoval), wiederholte Spalten, eine Nullspalte und – sofern mit der Surjektivität vereinbar – zwei Nullspalten. Die fünf W je Konfiguration waren V, V ohne Ursprung, die Koordinatenhyperbene x₁=0, die lexikographisch ersten q^{s−2} Punkte und ∅. Für jede Orientierung wurde die direkte Projektion des vollständig enumerierten Urbildes S mit der unabhängig berechneten Summe W+U_{ij} verglichen; zusätzlich beide Größenformeln. Die beiden optimalen globalen Zeugen wurden ebenfalls direkt geliftet. 117 Tests mit Übereinstimmung in allen Orientierungen, darunter auch echte und unechte Mengen sowie Paarränge 0,1,2. Der Test verwendet ganze Feldoperationen; bei q=4 wird nicht modulo 4 gerechnet.

### Exakte Minima bei s=3

| q | Λ-Klasse | Minimum der W-Größe | δ₃ |
|---|---|---:|---:|
| 3 | über alle Λ | 4 | 1 |
| 3 | Normkurve + Zusatzpunkt (siehe Ausgabe) | 5 | 2 |
| 3 | Basis + proportionale Wiederholungen, ggf. eine Nullspalte (siehe Ausgabe) | 9 | 6 |
| 3 | zwei Nullspalten | 27 | 24 |
| 4 | über alle Λ | 6 | 2 |
| 4 | Hyperoval | 7 | 3 |
| 4 | Basis + proportionale Wiederholungen, ggf. eine Nullspalte (siehe Ausgabe) | 16 | 12 |
| 4 | zwei Nullspalten | 64 | 60 |

Die Minima für die einzelnen Beispielkonfigurationen stammen aus einem binären Überdeckungs-MILP, das alle Nebenklassen als Nebenbedingungen enthält. Der Solver meldete jeweils Optimalität, ganzzahlige Zielfunktion und übereinstimmende Dualschranke (bei q=4, Hyperoval, numerischer Rundungsfehler <2·10⁻¹²). Jeder ausgegebene Zeuge wurde direkt gegen die Nebenklassen geprüft. Die globale Minimierung ist zusätzlich eine **exakte ganzzahlige vollständige Suche bis zum ersten Erfolg**, unabhängig von MILP-Rundung und unabhängig von einer Vorauswahl bestimmter Λ:

- Unter |W|<q² können keine zwei Spalten abhängig sein. Deshalb genügen q+2 verschiedene projektive Punkte in PG(2,q). So viele Punkte spannen automatisch F_q³, da eine projektive Gerade nur q+1 Punkte enthält.
- Translation und invertierbarer linearer Koordinatenwechsel wirken gleichzeitig auf W und die Spaltenrichtungen und erhalten (1). Ist r die affine Dimension von W, so darf man W in F_q^r×{0} legen und 0,e₁,…,e_r voraussetzen. Die übrigen Punkte werden ohne Wiederholung vollständig durchlaufen. Dies erfasst mindestens einen Vertreter jeder möglichen W-Konfiguration; Eindeutigkeit der Vertreter ist nicht erforderlich.
- Zwei projektive Punkte bilden genau dann eine zulässige Kante, wenn die lineare Form mit ihrem gemeinsamen Spann als Kern auf W alle q Werte annimmt. Eine Clique der Größe q+2 entspricht daher genau einer zulässigen Spaltenkonfiguration. Die rekursive Bitmaskensuche verwirft nur Fälle mit zu wenigen verbleibenden Knoten und enumeriert ansonsten sämtliche möglichen Cliquen.
- Es wird bei |W|=q begonnen (kleinere Mengen sind schon durch die Anzahl der Nebenklassen unmöglich). Bei q=3 scheitert die vollständige Suche für |W|=3; bei q=4 scheitert sie für |W|=4,5. Der erste Erfolg liegt jeweils bei 4 bzw. 6. Damit sind die globalen Werte exakt; die degenerierten Fälle unterhalb q² sind durch die Rangzählung ausgeschlossen.

**Konkrete Gegenbeispiele zum allgemeinen Jamison-Schluss (direkt geprüft):**

- q=3: W={000,100,010,001}; Λ-Spalten (011,101,110,111,112). Alle zehn Orientierungen sind echt, |S|=36. δ₃=1<q−1=2.
- q=4: W={000,100,010,001,002,020}; Λ-Spalten (012,103,112,121,130,133). Alle fünfzehn Orientierungen sind echt, |S|=384. δ₃=2<q−1=3.

Hier steht jede Ziffer für ein Feldelement. Beide Konfigurationen haben paarweise unabhängige Spalten, sind jedoch keine Bögen. Die Gegenbeispiele widerlegen nicht die Jamison-Sprosse für Bögen oder die gewünschte ω-Aussage.

### Reproduzierbarer Code (vollständig ausgeführt)

```python
import itertools as it
import numpy as np
from scipy.optimize import milp, Bounds, LinearConstraint
from scipy.sparse import csr_matrix

class Field:
 def __init__(self,q): self.q=q
 def add(self,a,b): return a^b if self.q==4 else (a+b)%self.q
 def mul(self,a,b):
  if self.q!=4:return a*b%self.q
  x=(a if b&1 else 0)^((a<<1) if b&2 else 0)
  return x^7 if x&4 else x
 def vs(self,a,b):return tuple(self.add(x,y) for x,y in zip(a,b))
 def sm(self,a,v):return tuple(self.mul(a,x) for x in v)
 def lin(self,cols,cs,s):
  v=(0,)*s
  for a,c in zip(cs,cols):v=self.vs(v,self.sm(a,c))
  return v
 def span(self,cols,s):return {self.lin(cols,cs,s) for cs in it.product(range(self.q),repeat=len(cols))}
 def dot(self,a,b):return self.lin([(x,) for x in a],b,1)[0]
 def normalize(self,v):
  a=next(x for x in v if x);return self.sm(next(b for b in range(1,self.q) if self.mul(a,b)==1),v)
 def proj(self,s):return sorted({self.normalize(v) for v in it.product(range(self.q),repeat=s) if any(v)})

def check_reduction(q,s,cols,Ws):
 f=Field(q);n=len(cols); vs=list(it.product(range(q),repeat=s));vi={v:i for i,v in enumerate(vs)}
 X=np.array(list(it.product(range(q),repeat=n)),dtype=np.int16)
 add=np.array([[f.add(a,b) for b in range(q)] for a in range(q)])
 mul=np.array([[f.mul(a,b) for b in range(q)] for a in range(q)])
 Y=np.zeros((len(X),s),dtype=np.int16)
 for i,c in enumerate(cols):Y=add[Y,mul[X[:,i,None],np.array(c)[None,:]]]
 powers=q**np.arange(s-1,-1,-1);ids=Y@powers
 assert len(set(ids))==q**s
 pairs=list(it.combinations(range(n),2));Ulist=[f.span([cols[i],cols[j]],s) for i,j in pairs]
 for W in Ws:
  W=set(W); S=X[np.isin(ids,[vi[v] for v in W])];direct=[];quotient=[]
  for (i,j),U in zip(pairs,Ulist):
   keep=[k for k in range(n) if k not in (i,j)]
   direct.append(len(np.unique(S[:,keep]@(q**np.arange(n-3,-1,-1))))==q**(n-2))
   quotient.append(len({f.vs(w,u) for w in W for u in U})==len(vs))
  assert direct==quotient and len(S)==len(W)*q**(n-s)
  assert len(S)-q**(n-2)==q**(n-s)*(len(W)-q**(s-2))
  print(f'q={q} s={s} W={len(W)} S={len(S)} pair-space sizes={sorted(set(map(len,Ulist)))} covered={sum(direct)}/{len(direct)} match=True',flush=True)

def configs(q,s):
 f=Field(q); e=[tuple(int(i==j) for i in range(s)) for j in range(s)]
 curve=[tuple(powf(f,a,j) for j in range(s)) for a in range(q)]+[e[-1]]
 if s==3 and q==4: extra=e[1]
 else:extra=e[-2]
 # q=3 curve cubic has rank 4; extra may coincide? no
 yield 'curve+point',curve+[extra]
 yield 'repeat/zero',e+[e[0]]*(q+1-s)+[(0,)*s]
 yield 'repeat/nonzero',e+[e[0]]*(q+2-s)
 if q+2-s>=2:yield 'two zeros',e+[e[0]]*(q-s)+[(0,)*s]*2

def powf(f,a,j):
 x=1
 for _ in range(j):x=f.mul(x,a)
 return x

def reduction():
 for q in (3,4,5):
  for s in (3,4):
   f=Field(q);V=list(it.product(range(q),repeat=s))
   for name,C in configs(q,s):
    # W=V guarantees yes, W=0 guarantees no; choose W as hyperplane, and a deterministic mixed subset
    print('config',name,'cols',C,flush=True)
    W=[v for v in V if v[0]==0]
    check_reduction(q,s,C,(V,V[1:],W,V[:q**(s-2)],[]))

def minimum(q,cols):
 f=Field(q);V=list(it.product(range(q),repeat=3)); cosets=set()
 for a,b in it.combinations(cols,2):
  U=f.span([a,b],3)
  cosets.update(frozenset(f.vs(v,u) for u in U) for v in V)
 A=csr_matrix(np.array([[int(v in c) for v in V] for c in cosets],dtype=np.int8))
 # translation symmetry allows forcing 0 into W
 lb=np.zeros(len(V));lb[0]=1
 r=milp(np.ones(len(V)),integrality=np.ones(len(V)),bounds=Bounds(lb,np.ones(len(V))),constraints=LinearConstraint(A,1,np.inf),options={'mip_rel_gap':0.0,'time_limit':60})
 print('MILP',q,cols,'constraints',len(cosets),'status',r.status,'obj',r.fun,'dual',getattr(r,'mip_dual_bound',None),'nodes',getattr(r,'mip_node_count',None),flush=True)
 if r.x is not None:
  W=[v for v,x in zip(V,r.x) if x>.5]; assert all(set(W)&c for c in cosets);print('W',W,flush=True)
 return r


def global_min(q):
 f=Field(q);V=list(it.product(range(q),repeat=3));P=f.proj(3);n=q+2; z=(0,0,0);e=[tuple(int(i==j) for i in range(3)) for j in range(3)]
 normals={}
 for i,j in it.combinations(range(len(P)),2):
  normals[i,j]=next(k for k,a in enumerate(P) if f.dot(a,P[i])==f.dot(a,P[j])==0)
 dots=[[f.dot(a,v) for v in V] for a in P]; vi={v:i for i,v in enumerate(V)}
 def clique(adj,choices,k):
  if not k:return []
  while choices.bit_count()>=k:
   b=choices&-choices;choices^=b;i=b.bit_length()-1
   r=clique(adj,choices&adj[i],k-1)
   if r is not None:return [i]+r
  return None
 for m in range(q,2*q):
  count=0
  for r in range(1,4):
   fixed=[z]+e[:r];extra=[v for v in V if not any(v[r:]) and v not in fixed]
   if m<len(fixed) or m-len(fixed)>len(extra):continue
   for E in it.combinations(extra,m-len(fixed)):
    W=fixed+list(E);ii=[vi[v] for v in W];count+=1
    good={k for k,d in enumerate(dots) if len({d[i] for i in ii})==q}
    adj=[0]*len(P)
    for (i,j),k in normals.items():
     if k in good:adj[i]|=1<<j;adj[j]|=1<<i
    C=clique(adj,(1<<len(P))-1,n)
    if C is not None:
     print('GLOBAL',q,'size',m,'checked',count,'W',W,'cols',[P[i] for i in C],flush=True)
     check_reduction(q,3,[P[i] for i in C],[W]);return
  print('GLOBAL',q,'size',m,'normalized W checked',count,'NO',flush=True)

if __name__=='__main__':
 import sys
 if sys.argv[1]=='red':reduction()
 elif sys.argv[1]=='global':
  for q in (3,4):global_min(q)
 else:
  for q in (3,4):
   for name,C in configs(q,3):minimum(q,C)
```

### Rohoutput (unverändert, alle drei Läufe)

```text
$ OPENBLAS_NUM_THREADS=1 python korang_s4_check.py red
config curve+point cols [(1, 0, 0), (1, 1, 1), (1, 2, 1), (0, 0, 1), (0, 1, 0)]
q=3 s=3 W=27 S=243 pair-space sizes=[9] covered=10/10 match=True
q=3 s=3 W=26 S=234 pair-space sizes=[9] covered=10/10 match=True
q=3 s=3 W=9 S=81 pair-space sizes=[9] covered=9/10 match=True
q=3 s=3 W=3 S=27 pair-space sizes=[9] covered=6/10 match=True
q=3 s=3 W=0 S=0 pair-space sizes=[9] covered=0/10 match=True
config repeat/zero cols [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 0, 0), (0, 0, 0)]
q=3 s=3 W=27 S=243 pair-space sizes=[3, 9] covered=10/10 match=True
q=3 s=3 W=26 S=234 pair-space sizes=[3, 9] covered=10/10 match=True
q=3 s=3 W=9 S=81 pair-space sizes=[3, 9] covered=7/10 match=True
q=3 s=3 W=3 S=27 pair-space sizes=[3, 9] covered=2/10 match=True
q=3 s=3 W=0 S=0 pair-space sizes=[3, 9] covered=0/10 match=True
config repeat/nonzero cols [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 0, 0), (1, 0, 0)]
q=3 s=3 W=27 S=243 pair-space sizes=[3, 9] covered=10/10 match=True
q=3 s=3 W=26 S=234 pair-space sizes=[3, 9] covered=10/10 match=True
q=3 s=3 W=9 S=81 pair-space sizes=[3, 9] covered=9/10 match=True
q=3 s=3 W=3 S=27 pair-space sizes=[3, 9] covered=3/10 match=True
q=3 s=3 W=0 S=0 pair-space sizes=[3, 9] covered=0/10 match=True
config two zeros cols [(1, 0, 0), (0, 1, 0), (0, 0, 1), (0, 0, 0), (0, 0, 0)]
q=3 s=3 W=27 S=243 pair-space sizes=[1, 3, 9] covered=10/10 match=True
q=3 s=3 W=26 S=234 pair-space sizes=[1, 3, 9] covered=9/10 match=True
q=3 s=3 W=9 S=81 pair-space sizes=[1, 3, 9] covered=4/10 match=True
q=3 s=3 W=3 S=27 pair-space sizes=[1, 3, 9] covered=1/10 match=True
q=3 s=3 W=0 S=0 pair-space sizes=[1, 3, 9] covered=0/10 match=True
config curve+point cols [(1, 0, 0, 0), (1, 1, 1, 1), (1, 2, 1, 2), (0, 0, 0, 1), (0, 0, 1, 0)]
q=3 s=4 W=81 S=243 pair-space sizes=[9] covered=10/10 match=True
q=3 s=4 W=80 S=240 pair-space sizes=[9] covered=10/10 match=True
q=3 s=4 W=27 S=81 pair-space sizes=[9] covered=9/10 match=True
q=3 s=4 W=9 S=27 pair-space sizes=[9] covered=3/10 match=True
q=3 s=4 W=0 S=0 pair-space sizes=[9] covered=0/10 match=True
config repeat/zero cols [(1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1), (0, 0, 0, 0)]
q=3 s=4 W=81 S=243 pair-space sizes=[3, 9] covered=10/10 match=True
q=3 s=4 W=80 S=240 pair-space sizes=[3, 9] covered=10/10 match=True
q=3 s=4 W=27 S=81 pair-space sizes=[3, 9] covered=4/10 match=True
q=3 s=4 W=9 S=27 pair-space sizes=[3, 9] covered=1/10 match=True
q=3 s=4 W=0 S=0 pair-space sizes=[3, 9] covered=0/10 match=True
config repeat/nonzero cols [(1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1), (1, 0, 0, 0)]
q=3 s=4 W=81 S=243 pair-space sizes=[3, 9] covered=10/10 match=True
q=3 s=4 W=80 S=240 pair-space sizes=[3, 9] covered=10/10 match=True
q=3 s=4 W=27 S=81 pair-space sizes=[3, 9] covered=7/10 match=True
q=3 s=4 W=9 S=27 pair-space sizes=[3, 9] covered=2/10 match=True
q=3 s=4 W=0 S=0 pair-space sizes=[3, 9] covered=0/10 match=True
config curve+point cols [(1, 0, 0), (1, 1, 1), (1, 2, 3), (1, 3, 2), (0, 0, 1), (0, 1, 0)]
q=4 s=3 W=64 S=4096 pair-space sizes=[16] covered=15/15 match=True
q=4 s=3 W=63 S=4032 pair-space sizes=[16] covered=15/15 match=True
q=4 s=3 W=16 S=1024 pair-space sizes=[16] covered=14/15 match=True
q=4 s=3 W=4 S=256 pair-space sizes=[16] covered=10/15 match=True
q=4 s=3 W=0 S=0 pair-space sizes=[16] covered=0/15 match=True
config repeat/zero cols [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 0, 0), (1, 0, 0), (0, 0, 0)]
q=4 s=3 W=64 S=4096 pair-space sizes=[4, 16] covered=15/15 match=True
q=4 s=3 W=63 S=4032 pair-space sizes=[4, 16] covered=15/15 match=True
q=4 s=3 W=16 S=1024 pair-space sizes=[4, 16] covered=12/15 match=True
q=4 s=3 W=4 S=256 pair-space sizes=[4, 16] covered=3/15 match=True
q=4 s=3 W=0 S=0 pair-space sizes=[4, 16] covered=0/15 match=True
config repeat/nonzero cols [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 0, 0), (1, 0, 0), (1, 0, 0)]
q=4 s=3 W=64 S=4096 pair-space sizes=[4, 16] covered=15/15 match=True
q=4 s=3 W=63 S=4032 pair-space sizes=[4, 16] covered=15/15 match=True
q=4 s=3 W=16 S=1024 pair-space sizes=[4, 16] covered=14/15 match=True
q=4 s=3 W=4 S=256 pair-space sizes=[4, 16] covered=4/15 match=True
q=4 s=3 W=0 S=0 pair-space sizes=[4, 16] covered=0/15 match=True
config two zeros cols [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 0, 0), (0, 0, 0), (0, 0, 0)]
q=4 s=3 W=64 S=4096 pair-space sizes=[1, 4, 16] covered=15/15 match=True
q=4 s=3 W=63 S=4032 pair-space sizes=[1, 4, 16] covered=14/15 match=True
q=4 s=3 W=16 S=1024 pair-space sizes=[1, 4, 16] covered=9/15 match=True
q=4 s=3 W=4 S=256 pair-space sizes=[1, 4, 16] covered=2/15 match=True
q=4 s=3 W=0 S=0 pair-space sizes=[1, 4, 16] covered=0/15 match=True
config curve+point cols [(1, 0, 0, 0), (1, 1, 1, 1), (1, 2, 3, 1), (1, 3, 2, 1), (0, 0, 0, 1), (0, 0, 1, 0)]
q=4 s=4 W=256 S=4096 pair-space sizes=[16] covered=15/15 match=True
q=4 s=4 W=255 S=4080 pair-space sizes=[16] covered=15/15 match=True
q=4 s=4 W=64 S=1024 pair-space sizes=[16] covered=14/15 match=True
q=4 s=4 W=16 S=256 pair-space sizes=[16] covered=6/15 match=True
q=4 s=4 W=0 S=0 pair-space sizes=[16] covered=0/15 match=True
config repeat/zero cols [(1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1), (1, 0, 0, 0), (0, 0, 0, 0)]
q=4 s=4 W=256 S=4096 pair-space sizes=[4, 16] covered=15/15 match=True
q=4 s=4 W=255 S=4080 pair-space sizes=[4, 16] covered=15/15 match=True
q=4 s=4 W=64 S=1024 pair-space sizes=[4, 16] covered=9/15 match=True
q=4 s=4 W=16 S=256 pair-space sizes=[4, 16] covered=2/15 match=True
q=4 s=4 W=0 S=0 pair-space sizes=[4, 16] covered=0/15 match=True
config repeat/nonzero cols [(1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1), (1, 0, 0, 0), (1, 0, 0, 0)]
q=4 s=4 W=256 S=4096 pair-space sizes=[4, 16] covered=15/15 match=True
q=4 s=4 W=255 S=4080 pair-space sizes=[4, 16] covered=15/15 match=True
q=4 s=4 W=64 S=1024 pair-space sizes=[4, 16] covered=12/15 match=True
q=4 s=4 W=16 S=256 pair-space sizes=[4, 16] covered=3/15 match=True
q=4 s=4 W=0 S=0 pair-space sizes=[4, 16] covered=0/15 match=True
config two zeros cols [(1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1), (0, 0, 0, 0), (0, 0, 0, 0)]
q=4 s=4 W=256 S=4096 pair-space sizes=[1, 4, 16] covered=15/15 match=True
q=4 s=4 W=255 S=4080 pair-space sizes=[1, 4, 16] covered=14/15 match=True
q=4 s=4 W=64 S=1024 pair-space sizes=[1, 4, 16] covered=5/15 match=True
q=4 s=4 W=16 S=256 pair-space sizes=[1, 4, 16] covered=1/15 match=True
q=4 s=4 W=0 S=0 pair-space sizes=[1, 4, 16] covered=0/15 match=True
config curve+point cols [(1, 0, 0), (1, 1, 1), (1, 2, 4), (1, 3, 4), (1, 4, 1), (0, 0, 1), (0, 1, 0)]
q=5 s=3 W=125 S=78125 pair-space sizes=[25] covered=21/21 match=True
q=5 s=3 W=124 S=77500 pair-space sizes=[25] covered=21/21 match=True
q=5 s=3 W=25 S=15625 pair-space sizes=[25] covered=20/21 match=True
q=5 s=3 W=5 S=3125 pair-space sizes=[25] covered=15/21 match=True
q=5 s=3 W=0 S=0 pair-space sizes=[25] covered=0/21 match=True
config repeat/zero cols [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 0, 0), (1, 0, 0), (1, 0, 0), (0, 0, 0)]
q=5 s=3 W=125 S=78125 pair-space sizes=[5, 25] covered=21/21 match=True
q=5 s=3 W=124 S=77500 pair-space sizes=[5, 25] covered=21/21 match=True
q=5 s=3 W=25 S=15625 pair-space sizes=[5, 25] covered=18/21 match=True
q=5 s=3 W=5 S=3125 pair-space sizes=[5, 25] covered=4/21 match=True
q=5 s=3 W=0 S=0 pair-space sizes=[5, 25] covered=0/21 match=True
config repeat/nonzero cols [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 0, 0), (1, 0, 0), (1, 0, 0), (1, 0, 0)]
q=5 s=3 W=125 S=78125 pair-space sizes=[5, 25] covered=21/21 match=True
q=5 s=3 W=124 S=77500 pair-space sizes=[5, 25] covered=21/21 match=True
q=5 s=3 W=25 S=15625 pair-space sizes=[5, 25] covered=20/21 match=True
q=5 s=3 W=5 S=3125 pair-space sizes=[5, 25] covered=5/21 match=True
q=5 s=3 W=0 S=0 pair-space sizes=[5, 25] covered=0/21 match=True
config two zeros cols [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 0, 0), (1, 0, 0), (0, 0, 0), (0, 0, 0)]
q=5 s=3 W=125 S=78125 pair-space sizes=[1, 5, 25] covered=21/21 match=True
q=5 s=3 W=124 S=77500 pair-space sizes=[1, 5, 25] covered=20/21 match=True
q=5 s=3 W=25 S=15625 pair-space sizes=[1, 5, 25] covered=15/21 match=True
q=5 s=3 W=5 S=3125 pair-space sizes=[1, 5, 25] covered=3/21 match=True
q=5 s=3 W=0 S=0 pair-space sizes=[1, 5, 25] covered=0/21 match=True
config curve+point cols [(1, 0, 0, 0), (1, 1, 1, 1), (1, 2, 4, 3), (1, 3, 4, 2), (1, 4, 1, 4), (0, 0, 0, 1), (0, 0, 1, 0)]
q=5 s=4 W=625 S=78125 pair-space sizes=[25] covered=21/21 match=True
q=5 s=4 W=624 S=78000 pair-space sizes=[25] covered=21/21 match=True
q=5 s=4 W=125 S=15625 pair-space sizes=[25] covered=20/21 match=True
q=5 s=4 W=25 S=3125 pair-space sizes=[25] covered=10/21 match=True
q=5 s=4 W=0 S=0 pair-space sizes=[25] covered=0/21 match=True
config repeat/zero cols [(1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1), (1, 0, 0, 0), (1, 0, 0, 0), (0, 0, 0, 0)]
q=5 s=4 W=625 S=78125 pair-space sizes=[5, 25] covered=21/21 match=True
q=5 s=4 W=624 S=78000 pair-space sizes=[5, 25] covered=21/21 match=True
q=5 s=4 W=125 S=15625 pair-space sizes=[5, 25] covered=15/21 match=True
q=5 s=4 W=25 S=3125 pair-space sizes=[5, 25] covered=3/21 match=True
q=5 s=4 W=0 S=0 pair-space sizes=[5, 25] covered=0/21 match=True
config repeat/nonzero cols [(1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1), (1, 0, 0, 0), (1, 0, 0, 0), (1, 0, 0, 0)]
q=5 s=4 W=625 S=78125 pair-space sizes=[5, 25] covered=21/21 match=True
q=5 s=4 W=624 S=78000 pair-space sizes=[5, 25] covered=21/21 match=True
q=5 s=4 W=125 S=15625 pair-space sizes=[5, 25] covered=18/21 match=True
q=5 s=4 W=25 S=3125 pair-space sizes=[5, 25] covered=4/21 match=True
q=5 s=4 W=0 S=0 pair-space sizes=[5, 25] covered=0/21 match=True
config two zeros cols [(1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1), (1, 0, 0, 0), (0, 0, 0, 0), (0, 0, 0, 0)]
q=5 s=4 W=625 S=78125 pair-space sizes=[1, 5, 25] covered=21/21 match=True
q=5 s=4 W=624 S=78000 pair-space sizes=[1, 5, 25] covered=20/21 match=True
q=5 s=4 W=125 S=15625 pair-space sizes=[1, 5, 25] covered=11/21 match=True
q=5 s=4 W=25 S=3125 pair-space sizes=[1, 5, 25] covered=2/21 match=True
q=5 s=4 W=0 S=0 pair-space sizes=[1, 5, 25] covered=0/21 match=True
$ OPENBLAS_NUM_THREADS=1 python korang_s4_check.py min
MILP 3 [(1, 0, 0), (1, 1, 1), (1, 2, 1), (0, 0, 1), (0, 1, 0)] constraints 24 status 0 obj 5.0 dual 5.0 nodes 1
W [(0, 0, 0), (0, 1, 0), (1, 1, 2), (1, 2, 1), (2, 1, 1)]
MILP 3 [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 0, 0), (0, 0, 0)] constraints 36 status 0 obj 9.0 dual 9.0 nodes 1
W [(0, 0, 0), (0, 1, 2), (0, 2, 1), (1, 0, 1), (1, 1, 0), (1, 2, 2), (2, 0, 2), (2, 1, 1), (2, 2, 0)]
MILP 3 [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 0, 0), (1, 0, 0)] constraints 18 status 0 obj 9.0 dual 9.0 nodes 1
W [(0, 0, 0), (1, 0, 2), (1, 1, 1), (1, 1, 2), (1, 2, 0), (2, 0, 1), (2, 1, 0), (2, 2, 1), (2, 2, 2)]
MILP 3 [(1, 0, 0), (0, 1, 0), (0, 0, 1), (0, 0, 0), (0, 0, 0)] constraints 63 status 0 obj 27.0 dual 27.0 nodes 0
W [(0, 0, 0), (0, 0, 1), (0, 0, 2), (0, 1, 0), (0, 1, 1), (0, 1, 2), (0, 2, 0), (0, 2, 1), (0, 2, 2), (1, 0, 0), (1, 0, 1), (1, 0, 2), (1, 1, 0), (1, 1, 1), (1, 1, 2), (1, 2, 0), (1, 2, 1), (1, 2, 2), (2, 0, 0), (2, 0, 1), (2, 0, 2), (2, 1, 0), (2, 1, 1), (2, 1, 2), (2, 2, 0), (2, 2, 1), (2, 2, 2)]
MILP 4 [(1, 0, 0), (1, 1, 1), (1, 2, 3), (1, 3, 2), (0, 0, 1), (0, 1, 0)] constraints 60 status 0 obj 7.000000000001744 dual 7.000000000001744 nodes 1
W [(0, 0, 0), (0, 1, 1), (1, 1, 3), (1, 3, 1), (2, 1, 2), (2, 2, 1), (3, 3, 2)]
MILP 4 [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 0, 0), (1, 0, 0), (0, 0, 0)] constraints 60 status 0 obj 16.0 dual 16.0 nodes 1
W [(0, 0, 0), (0, 1, 3), (0, 2, 2), (0, 3, 1), (1, 0, 3), (1, 1, 2), (1, 2, 1), (1, 3, 0), (2, 0, 1), (2, 1, 0), (2, 2, 3), (2, 3, 2), (3, 0, 2), (3, 1, 1), (3, 2, 0), (3, 3, 3)]
MILP 4 [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 0, 0), (1, 0, 0), (1, 0, 0)] constraints 28 status 0 obj 16.0 dual 16.0 nodes 1
W [(0, 0, 0), (1, 2, 3), (1, 3, 1), (2, 0, 1), (2, 0, 2), (2, 1, 1), (2, 3, 0), (3, 0, 3), (3, 1, 0), (3, 1, 2), (3, 1, 3), (3, 2, 0), (3, 2, 1), (3, 2, 2), (3, 3, 2), (3, 3, 3)]
MILP 4 [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 0, 0), (0, 0, 0), (0, 0, 0)] constraints 124 status 0 obj 64.0 dual 64.0 nodes 0
W [(0, 0, 0), (0, 0, 1), (0, 0, 2), (0, 0, 3), (0, 1, 0), (0, 1, 1), (0, 1, 2), (0, 1, 3), (0, 2, 0), (0, 2, 1), (0, 2, 2), (0, 2, 3), (0, 3, 0), (0, 3, 1), (0, 3, 2), (0, 3, 3), (1, 0, 0), (1, 0, 1), (1, 0, 2), (1, 0, 3), (1, 1, 0), (1, 1, 1), (1, 1, 2), (1, 1, 3), (1, 2, 0), (1, 2, 1), (1, 2, 2), (1, 2, 3), (1, 3, 0), (1, 3, 1), (1, 3, 2), (1, 3, 3), (2, 0, 0), (2, 0, 1), (2, 0, 2), (2, 0, 3), (2, 1, 0), (2, 1, 1), (2, 1, 2), (2, 1, 3), (2, 2, 0), (2, 2, 1), (2, 2, 2), (2, 2, 3), (2, 3, 0), (2, 3, 1), (2, 3, 2), (2, 3, 3), (3, 0, 0), (3, 0, 1), (3, 0, 2), (3, 0, 3), (3, 1, 0), (3, 1, 1), (3, 1, 2), (3, 1, 3), (3, 2, 0), (3, 2, 1), (3, 2, 2), (3, 2, 3), (3, 3, 0), (3, 3, 1), (3, 3, 2), (3, 3, 3)]
$ python korang_s4_check.py global
GLOBAL 3 size 3 normalized W checked 2 NO
GLOBAL 3 size 4 checked 7 W [(0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1)] cols [(0, 1, 1), (1, 0, 1), (1, 1, 0), (1, 1, 1), (1, 1, 2)]
q=3 s=3 W=4 S=36 pair-space sizes=[9] covered=10/10 match=True
GLOBAL 4 size 4 normalized W checked 15 NO
GLOBAL 4 size 5 normalized W checked 138 NO
GLOBAL 4 size 6 checked 291 W [(0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1), (0, 0, 2), (0, 2, 0)] cols [(0, 1, 2), (1, 0, 3), (1, 1, 2), (1, 2, 1), (1, 3, 0), (1, 3, 3)]
q=4 s=3 W=6 S=384 pair-space sizes=[16] covered=15/15 match=True
```

## Abschluss

**Beweis:** Für s=3 gilt allgemein δ₃≥1 (für Bögen δ₃≥q−1), und für s=4 gilt allgemein δ₄≥(√2−o(1))√q, sodass bei jedem Korang s≤4 der Quotient d/q^{q−2} gegen unendlich wächst; die stärkere lineare Schranke für s=4 bleibt offen.
