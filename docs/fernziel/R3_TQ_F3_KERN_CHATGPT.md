# F3 – Exakte Minima nichtaffiner starrer Geradenkerne

**Ergebnis (B, rechnergestützt):** Für q=3 ist H′_min=6, für q=4 ist H′_min=24. Beide Minima sind durch unmittelbar geprüfte Geradenlisten und UNSAT für die jeweilige um 1 kleinere Obergrenze belegt. Das affine Gate für q=4 besteht mit H′=64. Beide Minimalzeugen sind nichtaffin im Sinne von Satz Aff; der q=4-Zeuge benötigt nur 3/8 des affinen Wertes. Kein Schluss auf ein echtes globales Teilpermutationsarray oder auf asymptotisches Lemma Z.

## 0. Lesestand

Repo `Justus42/covering-arrays-theory`, Branch `claude/fable-teilperm-global`, fixierter Commit [`b73bc6abec5cbd4b5be7d774918397420592ba82`](https://github.com/Justus42/covering-arrays-theory/commit/b73bc6abec5cbd4b5be7d774918397420592ba82). Gelesen an diesem Commit (Pfade relativ zu `docs/fernziel/`):

- `AUFTRAG_CHATGPT_F3_KERN.md`, vollständig, Blob `a6ce72da58ab046ead3402c3cf629b508eab5d7d`;
- `claude/R3_TQ_TEILPERM_ROBUST_FABLE.md` §2, Z. 157–222, Blob `9bfbcb09029327175a31ec43e1fc150b72499aee`;
- `R3_TQ_GEGENLESE_TEILPERM_ROBUST_CHATGPT.md` §§3–4, Blob `b7ba07f9a7eb76e9de6aba579564dbb95ec8b55e` (Dateianfang bis einschließlich §5-Anfang zur Abgrenzung mitgelesen; §3–4 vollständig).

Alphabet [q]={0,…,q−1}; eine Gerade ist durch `(b,f)` beschrieben, b freie Koordinate (0-basiert), f die q festen Werte in aufsteigender Koordinatenreihenfolge. Nichtleere Familie, Q1: Punktgrad 0 oder 2, Q2: Mindestabstand 2 zwischen verschiedenen parallelen Geraden in den festen Werten. Keine zusätzliche Struktur eines Arrays angenommen.

## Vorprüfung: G.3 und G.4 direkt aus Q1/Q2

**Beweis.** Sei ℓ eine ausgewählte b-Gerade. An jedem ihrer q Punkte gibt es nach Q1 genau eine zweite ausgewählte Gerade. Sie hat eine andere Richtung als b, da es durch einen Punkt nur eine Gerade je Richtung gibt. Hätten zwei verschiedene Punkte der b-Geraden zweite Geraden derselben Richtung c, dann wären diese c-Geraden verschieden und ihre festen Werte unterschieden sich nur in Koordinate b, entgegen Q2. Daher gibt es auf ℓ genau eine zweite Gerade jeder der q anderen Richtungen. Insbesondere existieren alle Richtungen, weil die Familie nichtleer ist. Für jedes Richtungspaar b,c bildet die Nachbarzuordnung ein perfektes Matching zwischen den beiden Geradenfamilien (die Zuordnung ist beidseitig eindeutig). Also |𝓛_b|=H′ unabhängig von b. Die Gesamtzahl der Geraden ist (q+1)H′, die Zahl der Punkte mit Grad 2 genau q(q+1)H′/2. Diese Folgerungen werden im SAT-Modell **nicht** als Gleichheits- oder Gradnebenbedingungen ergänzt; der Zeugenprüfer kontrolliert sie direkt.

## 1. Gate: explizite affine Familie q=4

**Bestanden (Beweis + direkte Prüfung).** Schreibe F₄=F₂[α]/(α²+α+1); die Symbole 0,1,2,3 bedeuten 0,1,α,α+1. Addition ist XOR, Multiplikation modulo x²+x+1. In F₄² wähle fünf Geraden

```
g_t: y=t x+t²  (t=0,1,2,3),
g_4: x=0.
```

Für t≠s ist der Schnitt von g_t und g_s bei x=t+s, y=ts. Kein dritter endlicher Parameter u kann denselben Punkt treffen: x=t+s=t+u würde s=u erzwingen. Diese Schnittpunkte liegen nicht auf g_4, weil t+s≠0. Die Schnittpunkte von g_t mit g_4 sind (0,t²), paarweise verschieden (Quadrieren ist bijektiv). Somit schneiden sich alle fünf Geraden paarweise genau einmal, keine drei gleichzeitig. Jede hat vier Punkte, die vier Schnittpunkte erschöpfen sie; jeder Quotientenpunkt liegt auf 0 oder 2 Geraden.

Definiere den surjektiven linearen Quotienten

```
φ(x₀,x₁,x₂,x₃,x₄) = (Σ_{t=0}³ x_t, Σ_{t=0}³ t x_t + x₄).
W = ker φ = span{(1,1,0,0,1),(1,0,1,0,2),(1,0,0,1,3)}.
```

Die Richtungsbilder φ(e_b) sind (1,b) für b=0,…,3 und (0,1) für b=4. Sie spannen F₄²; dim W=3. Sei T_b=φ⁻¹(g_b), und wähle alle b-Geraden, die in T_b liegen. T_b ist eine Vereinigung vollständiger b-Geraden, da φ(e_b) die Richtung von g_b ist. |T_b|=4·4³=256, somit H′=64. Q1 folgt aus dem Quotienten. Für Q2: Ändert man bei einer b-Geraden nur einen festen Wert der Koordinate c≠b, dann verschiebt sich ihr Bild g_b um ein nichtnull Vielfaches von φ(e_c), das nicht parallel zu g_b ist. Also kann die neue Gerade nicht in T_b liegen. Damit Q2.

Der Code konstruiert alle 320 Geraden aus der Quotientengleichung, prüft die tatsächlichen Punktgrade in [4]^5, den Abstand paralleler Geraden und G.3/G.4. Ergebnis: 640 Punkte mit Grad 2, 384 mit Grad 0, je 64 Geraden in jeder der 5 Richtungen. Die komplette Geradenliste und alle 64 Elemente von W stehen in `gate_raw.txt` (Anhang) bzw. maschinenlesbar in `gate_q4.json`. Erst nach bestandenem Gate wurde die exakte Suche ausgeführt.

## 2. Exakte Suche

### 2.1 SAT-Modell und Symmetriebrechung

Eine boolesche Variable x_{b,f} für jede mögliche Gerade, insgesamt (q+1)q^q, also 108 bzw. 1280 Variablen. Für jeden Punkt p werden seine q+1 möglichen Geraden gebildet. Q1 wird durch „höchstens zwei“ und für jede der Geraden die Klausel „wenn gewählt, mindestens eine andere gewählt“ exakt ausgedrückt. Damit ist 0 oder 2 äquivalent, nicht bloß eine Relaxation. Q2 wird durch „höchstens eine“ in jeder Gruppe paralleler Geraden, deren q−1 übrige feste Werte gleich sind, ausgedrückt: Jede verbotene Distanz-1-Paarung erscheint in genau so einer Gruppe; umgekehrt enthält eine Gruppe ausschließlich solche Paarungen.

**Symmetrie:** Jede nichtleere Familie lässt sich durch Koordinatenpermutation und unabhängige Symbolpermutationen in eine Familie überführen, die die 0-Gerade mit festen Werten 0,…,0 enthält. Auf dieser Geraden kommen nach der zuvor bewiesenen G.3 alle q anderen Richtungen genau einmal vor. Permutiere allein das Alphabet in Koordinate 0 so, dass die zweite Richtung am Punkt (b−1,0,…,0) gleich b ist (b=1,…,q). Diese Permutation lässt die 0-Gerade als Menge unverändert. Damit dürfen die q weiteren Geraden mit Richtung b und festen Werten `(b−1,0,…,0)` ebenfalls als gewählt fixiert werden. Diese Normalisierung entfernt keine mögliche Größe H′, setzt keine Affinität voraus und ist die einzige Symmetriebrechung. Nichtleere ist dadurch automatisch erzwungen. Keine Gleichheit der Richtungszahlen im Modell; nur zur Entscheidungsfrage H′≤cap wird die Anzahl der 0-Geraden begrenzt, weil die Gleichheit mathematisch aus Q1/Q2 folgt. Der triviale Deckel q^{q−1} aus Q2 (jede Projektion, die einen festen Wert vergisst, ist injektiv) benötigt keine SAT-Zusatzklausel.

Software: Python 3.13.5, Z3 4.13.3.0 über `libz3.so.4` und ctypes; Logik QF_FD, boolesche Kardinalitäten, Seed 0. SAT-Zeugen werden vollständig aus `get-value` rekonstruiert und ohne Verwendung der Solver-Nebenbedingungen direkt mit Mengenoperationen geprüft. UNSAT ist das Solverresultat, kein separat zertifizierter DRAT-Beweis; reproduzierbarer vollständiger Code unten. Keine SAT-Ausgabe als Beweis einer asymptotischen Aussage.

### 2.2 Ergebnisse und Minimalitätsbelege

| q | G.6-Schranke (stärkere Fassung aus Gegenlese) | Affiner Referenzwert | Gefundenes/exaktes Minimum H′ | Status |
|---:|---:|---:|---:|---|
|3|3/2|9 (affin unmöglich)|6|SAT bei H′=6; UNSAT für H′≤5|
|4|24/5|64 (Gate)|24|SAT bei H′=24; UNSAT für H′≤23|

Die G.6-Schranke lautet q(q−1)·binom(q−2, floor((q−1)/2))/(q+1); für q=3 ist das 6/4, für q=4 ist das 24/5. Keine Aufrundung. Insbesondere liegt in beiden Fällen ein H′ strikt zwischen der Schranke und dem numerischen affinen Referenzwert. Es wird nicht behauptet, dass jede dazwischenliegende Größe realisierbar ist; die Aufgabenfrage ist als Existenz eines Wertes unter dem affinen Wert und exakte Minimierung beantwortet.

| q | cap | Solverstatus | Gefundenes H′ | gemessene Solverzeit (s) | Timeout (ms) | Log |
|---:|---:|---|---:|---:|---:|---|
|3|9|sat|6|0.013410723000106373|60000|q3_raw.txt|
|3|5|unsat|–|0.004062811000039801|60000|q3_5_raw.txt|
|4|63|sat|24|0.28608795900004225|90000|q4_63_raw.txt|
|4|23|unsat|–|1.3775322340000002|120000|q4_23_raw.txt|

Die Zeugen mit H′=6 bzw. 24 und der UNSAT-Beleg für alle kleineren Werte schließen die Minimierung exakt. Die erste q=3-Suche hat cap=9; das ist der aus Q2 folgende triviale Maximalwert, weshalb der Code keine weitere Kardinalitätsklausel anfügt. Bei q=4 wird der erste Suchlauf ausdrücklich auf H′≤63 begrenzt. Die protokollierten Zeiten sind monotone Wandzeiten des Solveraufrufs und nicht CPU-Zertifikate. Alle Suchläufe sind weit unter dem Budget; kein UNKNOWN, kein abgebrochener Solverlauf. Die beiden Fälle wurden nach dem Gate paarweise parallel ausgeführt. Die maximal konfigurierten Solverzeiten summieren sich auf 120 s für q=3 und 210 s für q=4, jeweils <900 s.

### 2.3 Geradenlisten

Notation: Eine Wortliste pro Richtung b; jedes Wort enthält die q festen Werte ohne die freie Koordinate b. Die JSON-Dateien enthalten dieselben vollständigen Zeugen. Der Prüfer zählt aus ihnen die Punktinzidenzen und vergleicht die Projektionen jeder parallelen Gruppe nach Weglassen einer festen Koordinate; er prüft außerdem alle Zweitrichtungen auf jeder einzelnen Geraden. Q1 einschließlich der nicht aufgeführten Punkte (Grad 0), Q2, Nichtleere und G.3/G.4 sind erfüllt.

**q=3, Minimalzeuge:**

```text
0 000 021 110 122 202 211
1 000 021 110 122 202 211
2 010 021 100 122 201 212
3 012 020 102 121 200 211
```

**q=4, Minimalzeuge:**

```text
0 0000 0032 0110 0131 0301 0312 1120 1133 1200 1232 1303 1322 2020 2033 2210 2231 2313 2321 3003 3022 3113 3121 3201 3212
1 0000 0032 0110 0131 0301 0312 1120 1133 1200 1232 1303 1322 2020 2033 2210 2231 2313 2321 3003 3022 3113 3121 3201 3212
2 0100 0132 0210 0231 0301 0312 1000 1032 1220 1233 1303 1322 2010 2031 2120 2133 2313 2321 3001 3012 3103 3122 3213 3221
3 0110 0132 0200 0231 0302 0311 1010 1032 1220 1233 1313 1322 2000 2031 2120 2133 2303 2321 3002 3011 3113 3122 3203 3221
4 0113 0130 0203 0231 0300 0311 1013 1030 1223 1232 1312 1320 2003 2031 2123 2132 2302 2321 3000 3011 3112 3120 3202 3221
```

Punktgradverteilungen: q=3, 45 Punkte mit Grad 0 und 36 mit Grad 2 (24 Geraden); q=4, 784 Punkte mit Grad 0 und 240 mit Grad 2 (120 Geraden). Nichtaffinität ist zudem schon an den Größen ablesbar: |T_b|=18 bzw. 96 sind keine Potenzen von 3 bzw. 4, also ist keines dieser T_b ein affiner Unterraum des jeweiligen Körpers.

## 3. Deutung (zwei Sätze)

Nichtaffine Kerne existieren sowohl für q=3 mit minimal H′=6 (2/3 des numerischen Referenzwertes 9, der selbst affin nicht realisierbar ist) als auch für q=4 mit minimal H′=24 (3/8 des realisierten affinen Wertes 64, also 62,5 % weniger). Die beiden endlichen Befunde widerlegen einen pauschalen Affinitätszwang der Geradenbedingungen, geben aber weder eine asymptotische Konstruktion noch die zusätzlich benötigte Belegung der Geraden durch ein echtes Teilpermutationsarray.

## Abschluss / Abbruchregel

Ein Durchgang, Gate bestanden, beide exakten Minima entschieden; keine Suche für q=5, keine F4-Rechnung, keine Repositoryänderung. Keine Behauptung über alle Zwischenwerte oder größere q. Die UNSAT-Aussagen sind reproduzierbare Solverresultate, nicht zusätzlich durch ein extern geprüftes formales Zertifikat abgesichert. Das ist die Grenze der rechnerischen Belegart dieses Berichts. Die vorläufige Chat-Tabelle enthielt einen Rechenfehler bei der G.6-Schranke q=4 (12/5 statt 24/5); hier ist die richtige Referenzschranke eingesetzt. Die SAT-Rechnung verwendete keine G.6-Schranke und ist hiervon nicht betroffen.

## Anhang A – Reproduktion

Im Begleitordner mit Python und `libz3.so.4` ausführen:

```sh
python f3.py gate > gate_raw.txt 2>&1
python f3.py 3 9 60000 > q3_raw.txt 2>&1
python f3.py 4 63 90000 > q4_63_raw.txt 2>&1
python f3.py 3 5 60000 > q3_5_raw.txt 2>&1
python f3.py 4 23 120000 > q4_23_raw.txt 2>&1
```

Die tatsächlichen Suchläufe nach dem Gate wurden paarweise parallel ausgeführt; die obige sequentielle Reproduktion ist äquivalent für die Entscheidungsfragen. Die Laufzeiten und eventuell die konkrete SAT-Lösung können in anderen Umgebungen abweichen. Die ursprünglichen Geradenlisten sind separat als JSON gesichert. Nachfolgend der vollständige ausgeführte Code, keine nachträgliche Modelländerung.

```python
import itertools as it, collections as co, ctypes as C, sys, time, math, json
from pathlib import Path

def lines(q):
 return [(b,f) for b in range(q+1) for f in it.product(range(q),repeat=q)]
def pts(q,L):
 b,f=L
 return [f[:b]+(a,)+f[b:] for a in range(q)]
def verify(q,ls):
 assert ls and len(ls)==len(set(ls))
 by=co.Counter(b for b,f in ls); inc=co.defaultdict(list)
 assert all(len(f)==q and 0<=b<=q and all(0<=a<q for a in f) for b,f in ls)
 for L in ls:
  for p in pts(q,L): inc[p].append(L[0])
 assert all(len(v)==2 for v in inc.values())
 for b in range(q+1):
  fs=[f for a,f in ls if a==b]
  for j in range(q): assert len({f[:j]+f[j+1:] for f in fs})==len(fs)
 for L in ls: assert sorted(c for p in pts(q,L) for c in inc[p] if c!=L[0])==[c for c in range(q+1) if c!=L[0]]
 assert len(set(by.values()))==1 and len(by)==q+1
 print('verified Q1 Q2 G3 G4:', 'H',dict(sorted(by.items())), 'point multiplicities',dict(sorted(co.Counter([0]*(q**(q+1)-len(inc))+[len(v) for v in inc.values()]).items())),flush=True)
 return next(iter(by.values()))
def mul(a,b):
 v=0
 while b:
  if b&1:v^=a
  b>>=1; a<<=1
  if a&4:a^=7
 return v
def gate():
 q=4
 def image(p):
  x=y=0
  for t in range(4): x^=p[t];y^=mul(t,p[t])
  y^=p[4];return x,y
 def test(b,p):
  x,y=image(p)
  return y==mul(b,x)^mul(b,b) if b<4 else x==0
 # parenthesized equality (bitwise xor binds tighter than equality)
 ls=[L for L in lines(q) if all(test(L[0],p) for p in pts(q,L))]
 assert verify(q,ls)==64
 print('W:', [''.join(map(str,p)) for p in it.product(range(4),repeat=5) if image(p)==(0,0)])
 emit('gate_q4',ls)
def emit(name,ls):
 print(name,'lines (direction, fixed coordinates in increasing order):',flush=True)
 for b in sorted({b for b,f in ls}):print(b, ' '.join(''.join(map(str,f)) for a,f in ls if a==b),flush=True)
 Path(__file__).with_name(name+'.json').write_text(json.dumps(ls)+'\n')

def solve(q, cap, timeout, seed=0):
 ls=lines(q); ids={L:i for i,L in enumerate(ls)}; name=lambda i:f'x{i}'
 a=['(set-option :timeout %d)'%timeout,'(set-option :random-seed %d)'%seed,'(set-logic QF_FD)']
 a += [f'(declare-const {name(i)} Bool)' for i in range(len(ls))]
 # Q1: 0 or 2, encoded as at-most-two plus no singleton.
 for p in it.product(range(q),repeat=q+1):
  vs=[name(ids[b,p[:b]+p[b+1:]]) for b in range(q+1)]
  a.append(' (assert ((_ at-most 2) '+' '.join(vs)+'))')
  for i,v in enumerate(vs):a.append('(assert (or (not '+v+') '+' '.join(vs[:i]+vs[i+1:])+'))')
 # Q2: at most one line per fixed (q-1) tuple, in each direction and omitted coordinate
 for b in range(q+1):
  for j in range(q):
   for f in it.product(range(q),repeat=q-1):
    vs=[name(ids[b,f[:j]+(v,)+f[j:]]) for v in range(q)]
    a.append('(assert ((_ at-most 1) '+' '.join(vs)+'))')
 # WLOG one line direction 0, fixed zeros, and canonical neighbors at its q points.
 a.append('(assert '+name(ids[0,(0,)*q])+')')
 for b in range(1,q+1): a.append('(assert '+name(ids[b,(b-1,)+(0,)*(q-1)])+')')
 # upper bound only, G3/G4 not added as constraints.
 if cap<q**(q-1):a.append(f'(assert ((_ at-most {cap}) '+' '.join(name(ids[0,f]) for f in it.product(range(q),repeat=q))+'))')
 a+=['(check-sat)']
 z=C.CDLL('libz3.so.4'); z.Z3_mk_config.restype=C.c_void_p; z.Z3_mk_context.argtypes=[C.c_void_p];z.Z3_mk_context.restype=C.c_void_p;z.Z3_del_config.argtypes=[C.c_void_p];z.Z3_eval_smtlib2_string.argtypes=[C.c_void_p,C.c_char_p];z.Z3_eval_smtlib2_string.restype=C.c_char_p
 cfg=z.Z3_mk_config();ctx=z.Z3_mk_context(cfg);z.Z3_del_config(cfg)
 print('SAT q',q,'cap',cap,'timeout_ms',timeout,'seed',seed,'vars',len(ls),'asserts',sum('(assert' in s for s in a),flush=True)
 t=time.monotonic();res=z.Z3_eval_smtlib2_string(ctx,'\n'.join(a).encode()).decode(); print(res,end='',flush=True);print('elapsed',time.monotonic()-t,flush=True)
 if res.strip()=='sat':
  v=z.Z3_eval_smtlib2_string(ctx,('(get-value ('+' '.join(name(i) for i in range(len(ls)))+'))').encode()).decode()
  import re
  vals=re.findall(r'\(x(\d+) (true|false)\)',v);assert len(vals)==len(ls)
  chosen=[ls[int(i)] for i,b in vals if b=='true']; h=verify(q,chosen);assert h<=cap;emit(f'q{q}_cap{cap}_seed{seed}',chosen)
if __name__=='__main__':
 if sys.argv[1]=='gate':gate()
 else:solve(*map(int,sys.argv[1:]))
```

## Anhang B – Unveränderte Rohausgaben

Die folgenden Codeblöcke enthalten jeweils den vollständigen Inhalt der umgeleiteten Originaldateien ohne Kürzungen oder Bearbeitung.

### `gate_raw.txt`

```text
verified Q1 Q2 G3 G4: H {0: 64, 1: 64, 2: 64, 3: 64, 4: 64} point multiplicities {0: 384, 2: 640}
W: ['00000', '00111', '00222', '00333', '01012', '01103', '01230', '01321', '02023', '02132', '02201', '02310', '03031', '03120', '03213', '03302', '10013', '10102', '10231', '10320', '11001', '11110', '11223', '11332', '12030', '12121', '12212', '12303', '13022', '13133', '13200', '13311', '20021', '20130', '20203', '20312', '21033', '21122', '21211', '21300', '22002', '22113', '22220', '22331', '23010', '23101', '23232', '23323', '30032', '30123', '30210', '30301', '31020', '31131', '31202', '31313', '32011', '32100', '32233', '32322', '33003', '33112', '33221', '33330']
gate_q4 lines (direction, fixed coordinates in increasing order):
0 0000 0013 0021 0032 0102 0111 0123 0130 0203 0210 0222 0231 0301 0312 0320 0333 1001 1012 1020 1033 1103 1110 1122 1131 1202 1211 1223 1230 1300 1313 1321 1332 2002 2011 2023 2030 2100 2113 2121 2132 2201 2212 2220 2233 2303 2310 2322 2331 3003 3010 3022 3031 3101 3112 3120 3133 3200 3213 3221 3232 3302 3311 3323 3330
1 0001 0013 0022 0030 0102 0110 0121 0133 0200 0212 0223 0231 0303 0311 0320 0332 1000 1012 1023 1031 1103 1111 1120 1132 1201 1213 1222 1230 1302 1310 1321 1333 2003 2011 2020 2032 2100 2112 2123 2131 2202 2210 2221 2233 2301 2313 2322 2330 3002 3010 3021 3033 3101 3113 3122 3130 3203 3211 3220 3232 3300 3312 3323 3331
2 0003 0012 0021 0030 0100 0111 0122 0133 0202 0213 0220 0231 0301 0310 0323 0332 1001 1010 1023 1032 1102 1113 1120 1131 1200 1211 1222 1233 1303 1312 1321 1330 2000 2011 2022 2033 2103 2112 2121 2130 2201 2210 2223 2232 2302 2313 2320 2331 3002 3013 3020 3031 3101 3110 3123 3132 3203 3212 3221 3230 3300 3311 3322 3333
3 0002 0013 0020 0031 0100 0111 0122 0133 0201 0210 0223 0232 0303 0312 0321 0330 1001 1010 1023 1032 1103 1112 1121 1130 1202 1213 1220 1231 1300 1311 1322 1333 2003 2012 2021 2030 2101 2110 2123 2132 2200 2211 2222 2233 2302 2313 2320 2331 3000 3011 3022 3033 3102 3113 3120 3131 3203 3212 3221 3230 3301 3310 3323 3332
4 0000 0011 0022 0033 0101 0110 0123 0132 0202 0213 0220 0231 0303 0312 0321 0330 1001 1010 1023 1032 1100 1111 1122 1133 1203 1212 1221 1230 1302 1313 1320 1331 2002 2013 2020 2031 2103 2112 2121 2130 2200 2211 2222 2233 2301 2310 2323 2332 3003 3012 3021 3030 3102 3113 3120 3131 3201 3210 3223 3232 3300 3311 3322 3333
```

### `q3_raw.txt`

```text
SAT q 3 cap 9 timeout_ms 60000 seed 0 vars 108 asserts 517
sat
elapsed 0.013410723000106373
verified Q1 Q2 G3 G4: H {0: 6, 1: 6, 2: 6, 3: 6} point multiplicities {0: 45, 2: 36}
q3_cap9_seed0 lines (direction, fixed coordinates in increasing order):
0 000 021 110 122 202 211
1 000 021 110 122 202 211
2 010 021 100 122 201 212
3 012 020 102 121 200 211
```

### `q4_63_raw.txt`

```text
SAT q 4 cap 63 timeout_ms 90000 seed 0 vars 1280 asserts 7430
sat
elapsed 0.28608795900004225
verified Q1 Q2 G3 G4: H {0: 24, 1: 24, 2: 24, 3: 24, 4: 24} point multiplicities {0: 784, 2: 240}
q4_cap63_seed0 lines (direction, fixed coordinates in increasing order):
0 0000 0032 0110 0131 0301 0312 1120 1133 1200 1232 1303 1322 2020 2033 2210 2231 2313 2321 3003 3022 3113 3121 3201 3212
1 0000 0032 0110 0131 0301 0312 1120 1133 1200 1232 1303 1322 2020 2033 2210 2231 2313 2321 3003 3022 3113 3121 3201 3212
2 0100 0132 0210 0231 0301 0312 1000 1032 1220 1233 1303 1322 2010 2031 2120 2133 2313 2321 3001 3012 3103 3122 3213 3221
3 0110 0132 0200 0231 0302 0311 1010 1032 1220 1233 1313 1322 2000 2031 2120 2133 2303 2321 3002 3011 3113 3122 3203 3221
4 0113 0130 0203 0231 0300 0311 1013 1030 1223 1232 1312 1320 2003 2031 2123 2132 2302 2321 3000 3011 3112 3120 3202 3221
```

### `q3_5_raw.txt`

```text
SAT q 3 cap 5 timeout_ms 60000 seed 0 vars 108 asserts 518
unsat
elapsed 0.004062811000039801
```

### `q4_23_raw.txt`

```text
SAT q 4 cap 23 timeout_ms 120000 seed 0 vars 1280 asserts 7430
unsat
elapsed 1.3775322340000002
```

## Anhang C – SHA-256 der Begleitdateien

```text
8daae1c51f050e45ac94b686eadfc62e4d1a140b563bb575a476d31e39ea448c  f3.py
741cf54c27906811462fafee777f5839d3d3d08fbd4961481ef762d87a371c97  gate_q4.json
b43a0061813befe0bf434d0ce30437e626260188c0d4a47f6ab78fd188026995  gate_raw.txt
bd98aece6474a7d07e6457b30db4ae66ec3ff016169de28c7ce2ef2466577400  q3_5_raw.txt
3b5d674e465d210895fb4ba6374f3c12033727b090810af4d4690349c41acb15  q3_cap9_seed0.json
8fa3da30f1328fb730200b5220609690b86be220abd34f5d6b7a5fa62e4286b7  q3_raw.txt
f668a776d26ba258808d7bc9a8ed7c4dab3578215398414f75cb22249b17eb29  q4_23_raw.txt
91c41c2700c5aa25bdd958a5cc87cf4c393915d4db899f951d84abd966d76594  q4_63_raw.txt
3b61ec9650a6dbcf1b9425c698d1cac27f1464c002b7125444fdfa4af697497a  q4_cap63_seed0.json
```
