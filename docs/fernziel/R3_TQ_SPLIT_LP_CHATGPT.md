# SPLIT-LP — Blockverfeinerte Delsarte-Positivität gegen KV-H: Gate negativ

**Ergebnis (Beweis + exakte LP-Zertifikate):** Die Blockverfeinerung bringt bei diesem symmetrischen Problem überhaupt keinen zusätzlichen Gewinn gegenüber einer radialen LP mit denselben gemittelten Nebenbedingungen. Auch die neue Einzel-Fourierschranke senkt in keinem der sechs verlangten Parameterpaare das Maximum. Noch stärker: Das Ziel `qP₁+2P₂=o(qb)` ist für die im Auftrag betrachteten beliebigen lochfreien Mengen bereits durch echte Mengen widerlegt; die bekannte Familie Hamming-Code ∪ Teilwürfel liefert sogar `Ω(q²b)` für dieses Paarmoment, obwohl `h=0`. Die LP-Maxima sind im billigen Fenster von Ordnung `Θ(qb·q)` für `s=b/q²` oder `2b/q²`. KV-H selbst bleibt offen. Abbruch gemäß Auftrag; keine Mehrwürfel-Variante, kein SDP.

## 0. Lesestand und Literatur-Gate

Repo `Justus42/covering-arrays-theory`, Zweig `claude/synthese-kv`, fixierter Commit [`f4525343b75507b40dc03875e66169508d026dab`](https://github.com/Justus42/covering-arrays-theory/commit/f4525343b75507b40dc03875e66169508d026dab). Gelesen: `docs/fernziel/AUFTRAG_CHATGPT_SPLIT_LP.md`, `R3_TQ_SYNTHESE_2026-12-11_CLAUDE.md` §§5–7 (Blob `4d1c7c91a53a1efa09623b21569adcd43a3898f2`), `R3_TQ_BRUECKE_TILING_CHATGPT.md` §2 (Blob `743e6a63ae1757b13f3e874988f2d767ff655021`), `R3_TQ_M2_DELSARTE_CHATGPT.md` Kurzfassung und §1 (Blob `24ee9a4e0e1fdf74fed1571f064ca48f4f52c228`), `R3_TQ_KVH_GEGENMODELL_CHATGPT.md` §2 (Blob `1cad052782dbd16c2653a804bffc77ec743727b6`). Keine Repo-Änderung.

Primärquelle: Ming-Hsuan Kang, Maosheng Xiong, *Linear Programming Bounds for Locally Recovery Codes II*, [arXiv:2609.16044v1](https://arxiv.org/abs/2609.16044v1), eingereicht 12.09.2026. Der direkt versionierte HTML-/PDF-Abruf und der PDF-Spiegel waren nicht verfügbar. Der [unversionierte arXiv-Eintrag](https://arxiv.org/abs/2609.16044) lieferte jedoch den vollständigen strukturierten Artikeltext einschließlich §II, Lemma II.3, Formeln (1)–(5) und Beweis. Die [Versionsmetadaten](https://vpn.luca-server.com/px/aHR0cHM6Ly9hcnhpdi5vcmcvYWJzLzI2MDkuMTYwNDQ) weisen ausschließlich v1 aus. Kein PDF-Seitenbild verfügbar; die Formel und der Beweis wurden aus diesem Volltext gelesen, nicht aus einem Suchsnippet. Keine unabhängige Überprüfung aller späteren Resultate des LRC-Papers.

**Lemma II.3 (coordinate-partition positivity), wörtliche Formel (2):**

$$\sum_{j_1,\ldots,j_h}D_{j_1,\ldots,j_h}\prod_{v=1}^h K_{w_v}(j_v;m_v,q)=\sum_{\alpha\in\Omega_{\mathbf w}}\frac{1}{M}\left|\sum_{x\in\mathcal C}\chi_\alpha(x)\right|^2\ge0.$$

Voraussetzungen in eigener Paraphrase: nichtleere Menge C in F_q^n der Größe M, q Primzahlpotenz, Koordinatenpartition in disjunkte Blöcke P_v der Längen m_v, D die durch M normalisierte Anzahl geordneter Paare mit Blockdistanzen j_v, 0≤w_v≤m_v, Ω_w alle Fourier-Indizes mit den entsprechenden Blockgewichten; χ nichttrivialer additiver Charakter von F_q, χ_α(x)=χ(α·x). Krawtchouk-Polynome wie (1). Weder Linearität noch Lokalität noch Mindestabstand sind für die Identität erforderlich. Die allgemeinen LRC-Voraussetzungen in §II werden nicht als Bedingungen dieses Lemmas importiert. Dessen Beweis expandiert die Quadrate und faktorisiert die Charaktersummen blockweise; (5) liefert die Faktoren q−1 bei gleicher und −1 bei verschiedener Koordinate.

**Beliebiges Alphabet:** Das Lemma ist im Wortlaut auf Primzahlpotenzen formuliert; der benötigte Positivitätsteil gilt jedoch exakt für jedes ganzzahlige q≥2. Identifiziere die Symbole mit Z/qZ und verwende alle zyklischen Charaktere. Für z≠0 ist die Summe über alle nichttrivialen Charaktere −1, auch wenn z kein Erzeuger ist; für z=0 ist sie q−1. Dies genügt für den identischen Beweis. Alternativ ist das Produkt der qI−J- und J-Kerne positiv semidefinit: die Faktoren sind q mal orthogonale Projektoren. Der Schritt ist ein Beweis, keine Vermutung. Gate 0 bestanden für die benötigte Positivitätsaussage über nichtlineare Mengen und beliebige Alphabete.

## 1. LP (Beweis)

### 1.1 Variablen und Einzel-Fourierschranke

Notation: n=q+1, b=q^(q−1), N=b+s, J=binom(n,2), T⊆[q]^n, P_d zählt geordnete Paare verschiedener T-Punkte in Hammingabstand d. Schreibe `p_S=(1/N) #{(x,y)∈T² : {i:x_i≠y_i}=S}` für jeden Koordinatenträger S⊆[n], einschließlich p_∅=1. Ich wähle die feinste Blockzerlegung (Singletons) statt nur Paar gegen Rest. Bei q=4,5,7 sind 32,64,256 Variablen klein genug. Diese Zerlegung verfeinert jede Paar/Rest-Partition, ohne neue Annahmen an T zu stellen. Für einen Block B und Abstand a erhält man durch Summieren über S mit |S∩B|=a die jeweilige marginale Blockverteilung. Es gilt `Σ p_S=N`, `0≤p_S≤(q−1)^|S|` (je erstem Wort genau so viele mögliche zweite Wörter mit diesem Träger).

Für U≠∅ definiere

`F_U=Σ_S p_S (-1)^|U∩S| (q−1)^|U\S|`.

Lemma II.3 für Singletons gibt `F_U=(1/N) Σ_{supp χ=U}|T̂(χ)|²≥0`. Die Produkt-Krawtchouk-Bedingung jeder gröberen Partition ist eine Summe solcher nichtnegativen F_U, also enthalten. Im Code wird `f_U=F_U/(q−1)^|U|` benutzt, wodurch die Koeffizienten klein bleiben.

Für jedes U≠∅ mit |U|≤n−2 wähle eine Koordinatenmenge K⊇U, |K|=n−2. Die Projektion auf K besitzt alle b möglichen Werte. Ihre Vielfachheiten m_K(y)≥1 erfüllen `Σ_y(m_K(y)−1)=s`. Für den nichttrivialen Charakter χ auf K gilt exakt

`T̂(χ)=Σ_y m_K(y)χ(y)=Σ_y(m_K(y)−1)χ(y)`.

Also `|T̂(χ)|≤s` durch Dreiecksungleichung. Da es (q−1)^|U| Charaktere mit Träger U gibt, folgt `0≤f_U≤s²/N` für `1≤|U|≤n−2`. Keine Annahme eines linearen Codes. Das ist die verlangte aggregierte Einzelschranke (nicht die Behauptung, dass jede einzelne Fourierphase aus der Paarverteilung rekonstruiert würde).

### 1.2 Lochfreiheit als notwendige lineare Kollisionsbedingungen

Für jede freie Zweiermenge I gibt es b 2-Flächen mit Vielfachheiten m_F=1+e_F, e_F ganzzahlig zwischen 0 und q²−1, `Σ e_F=s`. Die erste Momentengleichung ist schon durch N fixiert, aber ihre Nichtnegativität und die Kapazität implizieren eine stärkere Bedingung für die Paarverteilung:

`N Σ_{∅≠S⊆I}p_S=Σ_F m_F(m_F−1)=Σ_F e_F(e_F+1)`.

Also `2s≤N Σ_{∅≠S⊆I}p_S≤L_q(s)`, wobei für `s=a(q²−1)+r`, `0≤r<q²−1`,

`L_q(s)=a(q²−1)q²+r(r+1)`.

Die untere Schranke folgt aus e(e+1)≥2e. Die obere ist exakt für die isolierte ganzzahlige Flächenbilanz: Konvexität konzentriert den Überschuss bis zur Kapazität in möglichst wenigen Flächen (Verschiebung einer Einheit von kleinerem positivem e zu größerem nichtgesättigtem e erhöht die Quadratsumme). Im Fenster sind genug Flächen verfügbar. Diese notwendige Schranke ist eine stärkere zulässige Ausgestaltung der im Auftrag genannten Flächenbilanz; sie wird **in beiden** Vergleichs-LPs identisch eingesetzt. Kein Rückschluss von LP-Zulässigkeit auf ein tatsächliches T. Keine Inklusionsminimalität als zusätzliche Bedingung; Auftrag verlangt auch nichtminimale Hamming-plus-Kontrollen. Die LP erfasst nicht alle möglichen Folgen von Lochfreiheit.

Ziel maximiere `N(q Σ_{|S|=1}p_S+2 Σ_{|S|=2}p_S)` = qP₁+2P₂. Die numerische Zielfunktion ist durch N geteilt, Ausgabe durch qb normiert.

### 1.3 Warum Blockverfeinerung hier exakt keinen Gewinn bringt

Sämtliche genannten Bedingungen (für **alle** I und U), die Kardinalität und das Ziel sind invariant unter Koordinatenpermutationen. Die zulässige Menge ist konvex. Mitteln einer optimalen p-Verteilung über S_n erhält Zulässigkeit und Zielfunktionswert. Daher existiert eine optimale radiale Lösung `p_S=A_d/binom(n,d)`, d=|S|. Umgekehrt lässt sich jede radiale Lösung der folgenden Bedingungen so in die volle Singleton-LP heben; eine teurere Blockrechnung kann also keinen weiteren Gewinn bringen.

Mit A_d=Σ_{|S|=d}p_S (A₀=1, Σ A=N), K_w wie im Paper, lautet die radiale LP:

- `0≤A_d≤binom(n,d)(q−1)^d`;
- `B_w:=Σ_d K_w(d;n,q)A_d ≥0`;
- mit Einzelschranke `B_w≤binom(n,w)(q−1)^w s²/N` für `1≤w≤n−2`;
- `2s≤N(2A₁/n+A₂/J)≤L_q(s)`.

Denn in der radialen Hebung ist `f_U=B_w/[binom(n,w)(q−1)^w]` für |U|=w; und in jeder freien Zweiermenge gibt es zwei Singletonträger und einen Zweierträger. Das beweist Gleichheit der Optima der vollen und radialen LP **bei gleichen Nebenbedingungen**, für jedes q,s, nicht nur für die berechneten Fälle. Eine explizite Paar/Rest-LP mit korrekten Marginalen liegt dazwischen und hat bei vollständiger Symmetrisierung ebenfalls dasselbe Optimum. Es fehlen ausgezeichnete Koordinaten- oder lokale Kontextdaten, die die Symmetrie brechen könnten. Im LRC-Paper ist dagegen die ausgewählte Recovery-Struktur eine zusätzliche Eingabe; sie wird hier nicht unterstellt.

## 2. Resultate der LP-Läufe (Messung, exakt rational zertifiziert)

Die radiale LP ohne Einzel-Fourierkappen ist die Vergleichs-LP; mit Kappen ist sie die exakte Symmetriereduktion der vollen Singleton-LP. Zusätzlich wurden beide vollen LPs direkt in HiGHS gerechnet (12 radiale und 12 volle Läufe für die sechs Paare; zusätzlich 3 radiale s=0-Kontrollen). Für jede radiale Rechnung werden aus dem numerischen Solver eine rationale primal zulässige Ecke und ein dual zulässiger Vektor rekonstruiert; alle Ungleichungen, Gleichungen, Vorzeichen und Gleichheit der Zielfunktionswerte werden mit exakten Brüchen nachgeprüft. Damit sind die Werte keine bloßen Gleitkomma-Schätzungen. Die vollen numerischen Läufe stimmen mit der analytisch bewiesenen Reduktion überein.

| q | b | s | ohne Verfeinerung, ohne Einzelkappen | radial mit Einzelkappen | volle Singleton-LP mit Einzelkappen |
|---:|---:|---:|---:|---:|---:|
|4|64|4|25/16 = 1.5625|25/16|25/16|
|4|64|8|45/8 = 5.625|45/8|45/8|
|5|625|25|3612/625 = 5.7792|3612/625|3612/625|
|5|625|50|7236/625 = 11.5776|7236/625|7236/625|
|7|117649|2401|940816/117649 ≈ 7.996804|940816/117649|940816/117649|
|7|117649|4802|1881648/117649 ≈ 15.993744|1881648/117649|1881648/117649|

Alle Einträge sind `(LP-Maximum)/(qb)`. Der tatsächliche Unterschied ist null. Auch die volle LP ohne Einzelkappen stimmt überein (siehe Rohausgabe). In sämtlichen Fällen erreichen die zertifizierten Lösungen exakt die elementare Obergrenze

`qP₁+2P₂≤2(qP₁+P₂)≤2J L_q(s)`.

Denn über alle I summiert zählt jedes Abstand-1-Paar q-mal und jedes Abstand-2-Paar einmal. Die optimalen primalen Zertifikate haben P₁=0 und erreichen die maximal zulässige Flächenkollision; die dualen Zertifikate benutzen nur diese Obergrenze und P₁≥0. Die neue Spektralkappe ändert zwar zulässige Verteilungen, aber nicht das Optimum. Das ist eine genaue Diagnose, nicht nur ein empirischer Konstantenvergleich.

## 3. Positivkontrollen (exakte Mengenrechnung)

Der Code erzeugt Hamming-Codes mit Prüfspalten (1,a), a∈F_q, und (0,1), für q=4 im Körper F_4 mit Polynom X²+X+1. Er berechnet für jede Kontrollmenge die vollständige Träger-Paarverteilung durch alle Projektions-Quadratsummen und Möbius-Inversion auf der Teilmengenordnung. Alle 2-Flächen, Flächenkollisionsintervalle, Paarobergrenzen und sämtliche aggregierten Fourierbedingungen werden ganzzahlig nachgerechnet. Radius-1-Lochzahl und Φ werden direkt aus Ballvielfachheiten bestimmt; die Identität Φ=qP₁+2P₂−q²s wird geprüft. Keine zufällige Auswahl. Alle 11 Kontrollen PASS. Für die Reparatur wird §2 der Gegenmodell-Datei exakt mit i=0,j=1,k=2 (nullbasierte Indizes) umgesetzt. Die dort bewiesene Minimalität wird hier nicht erneut getestet, da sie nicht zur LP gehört.

| q | Bau | s | h | tatsächliches (qP₁+2P₂)/(qb) |
|---:|---|---:|---:|---:|
|4|perfekt|0|0|0|
|4|Hamming + Würfel + Auffüllung|4|0|41/64|
|4|Hamming + Würfel + Auffüllung|8|0|97/64|
|5|perfekt|0|0|0|
|5|Hamming + Würfel + Auffüllung|25|0|2938/3125|
|5|Hamming + Würfel + Auffüllung|50|0|1236/625|
|5|Schnitt-Reparatur|50|150|24/25|
|7|perfekt|0|0|0|
|7|Hamming + Würfel + Auffüllung|2401|0|1625726/823543|
|7|Hamming + Würfel + Auffüllung|4802|0|3266346/823543|
|7|Schnitt-Reparatur|4802|24010|32/49|

Die LP für s=0 hat in allen drei q exakt Optimum null. Reparatur-Lochzahlen stimmen mit `(2q−4)b/q²` überein. Alle Kontrollmengen liegen unter den jeweiligen LP-Maxima; auch nichtminimale Kontrollen sind ausdrücklich zulässig.

## 4. Asymptotisches Urteil und Abbruch (Beweis)

Das negative Gate ist stärker als ein endlicher Befund. Für beliebige Primzahlpotenzen q≥5 sei C ein perfekter Hamming-Code der kritischen Länge und D der Koordinatenteilwürfel mit k=q−3 freien und vier auf 0 fixierten Koordinaten. Dann `|D|=r=b/q²`. Wähle T=C∪D und fülle, falls nötig, mit beliebigen neuen Punkten auf exakt N=b+r bzw. N=b+2r auf. Das ist möglich, weil |C∪D|≤b+r und q^n≫b+2r. T bleibt 2-flächenlochfrei und radius-1-lochfrei (h=0). Da der gesamte Würfel enthalten ist, zählen seine geordneten Abstand-1- und Abstand-2-Paare mindestens

`P₁≥r k(q−1)`, `P₂≥r binom(k,2)(q−1)²`.

Somit

`(qP₁+2P₂)/(qb) ≥ k(q−1)/q² + k(k−1)(q−1)²/q³ = Θ(q)`.

Das ist eine tatsächliche zulässige Menge, nicht bloß eine Relaxationslösung. Der Zielwert `o(qb)` ist also für **alle** lochfreien Mengen im Fenster falsch, und zwar schon für C₀=1. Diese Familie ist die bekannte Teilwürfel-Idee aus Synthese Nr. 35; hier wird das Zielpaarmoment direkt über die Würfelpaare unterbeschränkt und die genaue Fensterkardinalität per Auffüllung getroffen. Andererseits gilt aus der Flächenkapazität `qP₁+2P₂≤2J L_q(s)≤2J q²s`. Für s=r,2r ist das O(q²b). Zusammen erhält man für das LP und sogar für das Maximum über tatsächliche beliebige T die Ordnung Θ(q²b) in beiden Fenstern (entlang Primzahlpotenzen). Damit ist jede uniforme obere Paarmomentschranke der verlangten Ordnung in dieser Klasse ausgeschlossen.

**Wichtig:** Das ist kein Gegenmodell zu KV-H und kein Gegenmodell zur auf inklusionsminimale T eingeschränkten Paarmomentvermutung. Die Mengen enthalten C, sind nichtminimal und haben h=0. Der Ballüberschuss E=h+q²s ist klein, während die quadratische Größe Φ groß sein kann. `qP₁+2P₂=o(qb)` wäre hinreichend, nicht notwendig für KV-H. Eine neue LP, die tatsächlich die Privatflächenstruktur minimaler T erfasst oder direkt Hammingball-Löcher kontrolliert, ist durch dieses Resultat nicht logisch ausgeschlossen. Sie ist aber nicht Gegenstand dieses Auftrags und wird nicht gestartet.

**Abschluss:** Literatur-Gate bestanden, LP-Gate negativ (kein Unterschied, asymptotischer Gegenbeleg gegen das Zielmoment), alle Positivkontrollen bestanden. KV-H und Lemma Z bleiben offen. Gemäß Abbruchregel keine Konstantenjagd, kein weiterer LP-Ansatz, keine lokale Mehrwürfel-Variante, kein SDP. Keine Repo-Änderung. Die mathematischen Herleitungen benötigen die übliche unabhängige Gegenlese; die rationalen LP-Zertifikate sind im ausgeführten Code geprüft.

## 5. Vollständiger ausgeführter Python-Code

Aufruf: `OPENBLAS_NUM_THREADS=1 python -u /mnt/data/split_lp.py > /mnt/data/split_lp_raw.txt 2>&1`. Die Rohdaten bestehen aus den tatsächlich ausgegebenen Solverstatus, exakten Zertifikaten und Kontrollen. Dual-Indizes sind nullbasiert in G der jeweiligen radialen Funktion. Der abgeschlossene Lauf endete mit `ALL PASS`.

```python
from math import comb
from fractions import Fraction as F
from itertools import product, combinations
import numpy as np
import scipy, sympy as sy
from scipy.optimize import linprog

def C(n,k):return comb(n,k) if 0<=k<=n else 0
def K(q,m,w,d):return sum((-1)**j*(q-1)**(w-j)*C(d,j)*C(m-d,w-j) for j in range(w+1))
def cap(q,s):
 z,r=divmod(s,q*q-1);return z*(q*q-1)*q*q+r*(r+1)
def radial(q,s,individual):
 n=q+1;b=q**(q-1);N=b+s
 E=[[F(int(d==0)) for d in range(n+1)],[F(1)]*(n+1)];f=[F(1),F(N)];G=[];h=[]
 def add(row,rhs):G.append(list(map(F,row)));h.append(F(rhs))
 for w in range(1,n+1):
  row=[F(K(q,n,w,d),C(n,w)*(q-1)**w) for d in range(n+1)]
  add([-x for x in row],0)
  if individual and w<=n-2:add(row,F(s*s,N))
 row=[F(C(2,d),C(n,d)) if 1<=d<=2 else F(0) for d in range(n+1)]
 add(row,F(cap(q,s),N));add([-x for x in row],-F(2*s,N))
 for d in range(1,n+1):add([int(i==d) for i in range(n+1)],C(n,d)*(q-1)**d)
 for d in range(n+1):add([-int(i==d) for i in range(n+1)],0)
 obj=[F(q if d==1 else 2 if d==2 else 0) for d in range(n+1)]
 return E,f,G,h,obj

def solve_radial(q,s,individual):
 E,f,G,h,obj=radial(q,s,individual);n=q+1;N=q**(q-1)+s
 E0,G0=np.array(E,float),np.array(G,float);f0,h0=np.array(f,float),np.array(h,float)
 r=linprog(-np.array(obj,float),A_ub=G0,b_ub=h0,A_eq=E0,b_eq=f0,bounds=(None,None),method='highs');assert r.success,r.message
 rows=E.copy();rhs=f.copy();sl=h0-G0@r.x
 for i in sorted(range(len(G)),key=lambda i:(abs(sl[i])>1e-6,-abs(r.ineqlin.marginals[i]),abs(sl[i]))):
  if abs(sl[i])>1e-5:continue
  if sy.Matrix(rows+[G[i]]).rank()>len(rows):rows.append(G[i]);rhs.append(h[i])
  if len(rows)==n+1:break
 assert len(rows)==n+1
 x=[F(v) for v in sy.Matrix(rows).inv()*sy.Matrix(rhs)]
 assert all(sum(a*b for a,b in zip(row,x))==v for row,v in zip(E,f))
 assert all(sum(a*b for a,b in zip(row,x))<=v for row,v in zip(G,h))
 I=[i for i,v in enumerate(r.ineqlin.marginals) if abs(v)>1e-9]
 y,params=sy.Matrix(E+[G[i] for i in I]).T.gauss_jordan_solve(sy.Matrix(obj));assert not params.rows
 y=[F(v) for v in y];assert all(v>=0 for v in y[len(E):])
 val=sum(a*b for a,b in zip(obj,x));dual=sum(a*b for a,b in zip(y,f+[h[i] for i in I]));assert val==dual
 rat=val*F(N,q*q**(q-1));print('radial',q,s,'cap',individual,'status',r.status,'exact_obj_per_N',val,'normalized',rat,'decimal',float(rat))
 print(' primal',','.join(map(str,x)),'dual_eq',','.join(map(str,y[:len(E)])),'dual_ineq',','.join(f'{i}:{v}' for i,v in zip(I,y[len(E):])))
 return val

def full(q,s,individual):
 n=q+1;b=q**(q-1);N=b+s;D=1<<n;weights=np.array([i.bit_count() for i in range(D)])
 E=np.array([np.arange(D)==0,np.ones(D)],float);f=[1,N];G=[];h=[]
 for u in range(1,D):
  row=np.array([(-1/(q-1))**((u&v).bit_count()) for v in range(D)])
  G.append(-row);h.append(0)
  if individual and weights[u]<=n-2:G.append(row);h.append(s*s/N)
 for i,j in combinations(range(n),2):
  v=(1<<i)|(1<<j);row=np.array([int(w!=0 and (w&v)==w) for w in range(D)])
  G.extend([row,-row]);h.extend([cap(q,s)/N,-2*s/N])
 obj=np.where(weights==1,q,np.where(weights==2,2,0));bounds=[(0,(q-1)**int(w)) for w in weights]
 r=linprog(-obj,A_ub=np.array(G),b_ub=h,A_eq=E,b_eq=f,bounds=bounds,method='highs');assert r.success,r.message
 print('full-singleton',q,s,'cap',individual,'status',r.status,'normalized',-r.fun*N/(q*b),'max_violation',max(0.,max(np.array(G)@r.x-h)))
 return -r.fun

def make_code(q):
 n=q+1;free=np.array(list(product(range(q),repeat=n-2)),dtype=np.int64)
 if q==4:
  def mul(a,b):
   v=0
   while b:
    if b&1:v^=a
    a<<=1
    if a&4:a^=7
    b>>=1
   return v
  table=np.array([[mul(a,b) for b in range(q)] for a in range(q)])
  a=np.bitwise_xor.reduce(free,axis=1);z=np.bitwise_xor.reduce(table[np.arange(n-2),free],axis=1)^table[q-1,a]
 else:a=-free.sum(axis=1)%q;z=-(free@np.arange(n-2)+(q-1)*a)%q
 words=np.column_stack([free,a,z]);T=np.zeros((q,)*n,dtype=np.int8);T[tuple(words.T)]=1;assert T.sum()==q**(q-1)
 return T,words

def exact_support(T):
 n=T.ndim;D=1<<n;g=[0]*D
 def rec(a,mask,start):
  g[mask]=int(np.sum(a*a,dtype=np.int64))
  for i in range(start,n):rec(a.sum(axis=i,keepdims=True,dtype=np.int64),mask|(1<<i),i+1)
 rec(T.astype(np.int64),0,0);p=g.copy()
 for i in range(n):
  for S in range(D):
   if S&(1<<i):p[S]-=p[S^(1<<i)]
 return g,p

def control(label,T):
 q=T.shape[0];n=T.ndim;b=q**(q-1);N=int(T.sum());s=N-b;D=1<<n;g,p=exact_support(T)
 assert p[0]==N and sum(p)==N*N and min(p)>=0
 assert all(p[v]<=N*(q-1)**v.bit_count() for v in range(D))
 for i,j in combinations(range(n),2):
  assert T.sum(axis=(i,j)).min()>=1
  v=(1<<i)|(1<<j);assert 2*s<=g[v]-N<=cap(q,s)
 worst=0;minF=None
 for u in range(1,D):
  w=u.bit_count();f=sum(p[v]*(-1)**((u&v).bit_count())*(q-1)**(w-(u&v).bit_count()) for v in range(D));assert f>=0
  minF=f if minF is None else min(minF,f)
  if w<=n-2:assert f<=(q-1)**w*s*s;worst=max(worst,F(f,(q-1)**w))
 P1=sum(p[v] for v in range(D) if v.bit_count()==1);P2=sum(p[v] for v in range(D) if v.bit_count()==2)
 a=T.astype(np.int16);B=a.copy()
 for i in range(n):B+=a.sum(axis=i,keepdims=True)-a
 holes=int((B==0).sum());phi=int(np.sum((B.astype(np.int64)-1)**2));assert phi==q*P1+2*P2-q*q*s
 print('control',label,'q',q,'N',N,'s',s,'P1',P1,'P2',P2,'h',holes,'objective/(qb)',F(q*P1+2*P2,q*b),'max_mean_Fourier_square',worst,'min_Fourier_total',minF,'PASS')
 return F(q*P1+2*P2,q*b)

if __name__=='__main__':
 print('versions numpy',np.__version__,'scipy',scipy.__version__,'sympy',sy.__version__)
 for q in (4,5,7):
  b=q**(q-1);r=b//q**2
  for s in (r,2*r):
   for individual in (False,True):
    val=solve_radial(q,s,individual);v=full(q,s,individual);assert abs(float(val)-v)<1e-5*max(1,abs(v))
  solve_radial(q,0,True)
 for q in (4,5,7):
  C0,words=make_code(q);b=q**(q-1);r=b//q**2;control('perfect',C0)
  for s in (r,2*r):
   T=C0.copy();T[(slice(None),)*(q-3)+(0,)*4]=1;missing=b+s-int(T.sum());assert missing>=0
   empty=np.flatnonzero(T.ravel()==0);T.ravel()[empty[:missing]]=1;assert T.sum()==b+s;control('Hamming+cube+fill',T)
  if q in (5,7):
   T=C0.copy();R=words[(words[:,1]==0)&(words[:,2]==0)];assert len(R)==r;T[tuple(R.T)]=0
   for i in (0,1,2):
    A=R.copy();A[:,i]=(A[:,i]+1)%q;T[tuple(A.T)]=1
   assert T.sum()==b+2*r;control('repair',T)
 print('ALL PASS')
```

## 6. Unveränderte Rohausgabe (stdout + stderr)

```text
versions numpy 2.3.5 scipy 1.17.0 sympy 1.14.0
radial 4 4 cap False status 0 exact_obj_per_N 100/17 normalized 25/16 decimal 1.5625
 primal 1,0,50/17,805/34,405/17,563/34 dual_eq 0,0 dual_ineq 5:20,13:4
full-singleton 4 4 cap False status 0 normalized 1.5624999999999998 max_violation 2.4424906541753444e-15
radial 4 4 cap True status 0 exact_obj_per_N 100/17 normalized 25/16 decimal 1.5625
 primal 1,0,50/17,440/17,345/17,304/17 dual_eq 0,0 dual_ineq 8:20,16:4
full-singleton 4 4 cap True status 0 normalized 1.5624999999999978 max_violation 4.829470157119431e-15
radial 4 8 cap False status 0 exact_obj_per_N 20 normalized 45/8 decimal 5.625
 primal 1,0,10,55/6,110/3,91/6 dual_eq 0,0 dual_ineq 5:20,13:4
full-singleton 4 8 cap False status 0 normalized 5.625 max_violation 2.6645352591003757e-15
radial 4 8 cap True status 0 exact_obj_per_N 20 normalized 45/8 decimal 5.625
 primal 1,0,10,40/3,95/3,16 dual_eq 0,0 dual_ineq 8:20,16:4
full-singleton 4 8 cap True status 0 normalized 5.624999999999998 max_violation 3.885780586188048e-15
radial 4 0 cap True status 0 exact_obj_per_N 0 normalized 0 decimal 0.0
 primal 1,0,0,30,15,18 dual_eq 0,0 dual_ineq 8:20,16:4
radial 5 25 cap False status 0 exact_obj_per_N 1806/65 normalized 3612/625 decimal 5.7792
 primal 1,0,903/65,3288/65,9093/65,18648/65,10253/65 dual_eq 0,0 dual_ineq 6:30,15:5
full-singleton 5 25 cap False status 0 normalized 5.779200000000001 max_violation 1.8207657603852567e-13
radial 5 25 cap True status 0 exact_obj_per_N 1806/65 normalized 3612/625 decimal 5.7792
 primal 1,0,903/65,216/5,841/5,16408/65,11133/65 dual_eq 0,0 dual_ineq 10:30,19:5
full-singleton 5 25 cap True status 0 normalized 5.779200000000001 max_violation 3.8746783559417963e-14
radial 5 50 cap False status 0 exact_obj_per_N 268/5 normalized 7236/625 decimal 11.5776
 primal 1,0,134/5,508/15,768/5,288,2576/15 dual_eq 0,0 dual_ineq 6:30,15:5
full-singleton 5 50 cap False status 0 normalized 11.577599999999999 max_violation 3.4638958368304884e-14
radial 5 50 cap True status 0 exact_obj_per_N 268/5 normalized 7236/625 decimal 11.5776
 primal 1,0,134/5,508/15,768/5,288,2576/15 dual_eq 0,0 dual_ineq 10:30,19:5
full-singleton 5 50 cap True status 0 normalized 11.577599999999999 max_violation 8.837375276016246e-14
radial 5 0 cap True status 0 exact_obj_per_N 0 normalized 0 decimal 0.0
 primal 1,0,0,80,120,264,160 dual_eq 0,0 dual_ineq 10:30,19:5
radial 7 2401 cap False status 0 exact_obj_per_N 470408/8575 normalized 940816/117649 decimal 7.99680405273313
 primal 1,0,235204/8575,2075952/8575,3100886/1715,16021696/1715,9214612/343,401556656/8575,299574153/8575 dual_eq 0,0 dual_ineq 8:56,19:7
full-singleton 7 2401 cap False status 0 normalized 7.996804052733126 max_violation 7.768109736938246e-11
radial 7 2401 cap True status 0 exact_obj_per_N 470408/8575 normalized 940816/117649 decimal 7.99680405273313
 primal 1,0,235204/8575,2075952/8575,3100886/1715,16021696/1715,9214612/343,401556656/8575,299574153/8575 dual_eq 0,0 dual_ineq 14:56,25:7
full-singleton 7 2401 cap True status 0 normalized 7.996804052733126 max_violation 1.7703568376273266e-10
radial 7 4802 cap False status 0 exact_obj_per_N 627216/5831 normalized 1881648/117649 decimal 15.993744103222296
 primal 1,0,313608/5831,3269360/17493,32894900/17493,165650768/17493,482402728/17493,832571344/17493,624287926/17493 dual_eq 0,0 dual_ineq 8:56,19:7
full-singleton 7 4802 cap False status 0 normalized 15.993744103222301 max_violation 2.312433516377818e-10
radial 7 4802 cap True status 0 exact_obj_per_N 627216/5831 normalized 1881648/117649 decimal 15.993744103222296
 primal 1,0,313608/5831,3269360/17493,32894900/17493,165650768/17493,482402728/17493,832571344/17493,624287926/17493 dual_eq 0,0 dual_ineq 14:56,25:7
full-singleton 7 4802 cap True status 0 normalized 15.993744103222301 max_violation 3.7301661116740684e-10
radial 7 0 cap True status 0 exact_obj_per_N 0 normalized 0 decimal 0.0
 primal 1,0,0,336,1680,9072,26544,45744,34272 dual_eq 0,0 dual_ineq 14:56,25:7
control perfect q 4 N 64 s 0 P1 0 P2 0 h 0 objective/(qb) 0 max_mean_Fourier_square 0 min_Fourier_total 0 PASS
control Hamming+cube+fill q 4 N 68 s 4 P1 14 P2 54 h 0 objective/(qb) 41/64 max_mean_Fourier_square 16 min_Fourier_total 0 PASS
control Hamming+cube+fill q 4 N 72 s 8 P1 32 P2 130 h 0 objective/(qb) 97/64 max_mean_Fourier_square 64 min_Fourier_total 24 PASS
control perfect q 5 N 625 s 0 P1 0 P2 0 h 0 objective/(qb) 0 max_mean_Fourier_square 0 min_Fourier_total 0 PASS
control Hamming+cube+fill q 5 N 650 s 25 P1 234 P2 884 h 0 objective/(qb) 2938/3125 max_mean_Fourier_square 625 min_Fourier_total 0 PASS
control Hamming+cube+fill q 5 N 675 s 50 P1 472 P2 1910 h 0 objective/(qb) 1236/625 max_mean_Fourier_square 2500 min_Fourier_total 0 PASS
control repair q 5 N 675 s 50 P1 0 P2 1500 h 150 objective/(qb) 24/25 max_mean_Fourier_square 10625/8 min_Fourier_total 0 PASS
control perfect q 7 N 117649 s 0 P1 0 P2 0 h 0 objective/(qb) 0 max_mean_Fourier_square 0 min_Fourier_total 0 PASS
control Hamming+cube+fill q 7 N 120050 s 2401 P1 60638 P2 600630 h 0 objective/(qb) 1625726/823543 max_mean_Fourier_square 5764801 min_Fourier_total 0 PASS
control Hamming+cube+fill q 7 N 122451 s 4802 P1 121582 P2 1207636 h 0 objective/(qb) 3266346/823543 max_mean_Fourier_square 6002500 min_Fourier_total 168 PASS
control repair q 7 N 122451 s 4802 P1 0 P2 268912 h 24010 objective/(qb) 32/49 max_mean_Fourier_square 213297637/18 min_Fourier_total 0 PASS
ALL PASS
```
