# R3/R4 – Rang 7 über das vierte Moment: unendliche Gegenfamilie

**Datum:** 11.12.2026. **Status:** Teilfragen 1–3 vollständig bearbeitet; Teilfrage 4 nach Abbruchregel nicht bearbeitet. Exakte Messung von 22 Lagen, allgemeine Momentenformel, explizite asymptotische Gegenfamilie sowohl gegen Nr. 72 als auch gegen die vierte-Moment-Schranke. Kein Gegenbeispiel zu Z-T selbst. Keine Repo-Änderung.

## 0. Lesebasis und Hauptbefund

Repo `Justus42/covering-arrays-theory`, Zweig `claude/zt-rang7`, fest gelesener Commit [`edafdb325477b44be80ab529b12f051d7930a720`](https://github.com/Justus42/covering-arrays-theory/commit/edafdb325477b44be80ab529b12f051d7930a720).

| Datei (unter `docs/fernziel/`) | Blob-SHA |
|---|---|
| `AUFTRAG_CHATGPT_RANG7_MOMENT.md` | `ad403d6731151bd59da03b692caa768d3c5f3a6d` |
| `R3_TQ_MOONSHOT_TOMOGRAPHIE_CHATGPT.md`, §§0–4 | `f5222a0398547439fde05a6998f585488d8d7dc9` |
| `R3_TQ_ZT_ABNAHME_CLAUDE.md`, Nachtrag 2 | `17522c99ad9e74e3ec9b76d6cbd625269760598c` |
| `R3_TQ_RANG6_CHATGPT.md`, §1 | `b3790a203a1818bb8519a415b580a8aded71b1c6` |

Alle vier Dateien wurden über den festen Commit abgefragt; der Blob-SHA des Auftrags stimmt mit der vorherigen Branch-Abfrage überein.

**Hauptbefund (Beweis, noch nicht unabhängig gegengelesen):** Für jede Zweierpotenz `q ≥ 8` existiert eine Menge `C ⊂ F_q^6` aus `q+1` verschiedenen, affin aufspannenden Punkten, deren verschiedene Sekantenrichtungen `D` folgende Eigenschaften haben:

```
k = q²/4 + 2q − 1,
q P(m < 4) ≥ (q−1)²(q−2)/(2q³) → 1/2,
E[(m−μ)^4] = Ω(q^5),    μ = k/q = Θ(q).
```

Insbesondere ist die Behauptung `P(m<h)=o(1/q)` für jedes feste `h` im zulässigen Fenster falsch (schon für `h=4`, `C₀=4`). Die vierte-Moment-Schranke `O(μ²)` ist ebenfalls falsch. Die Gegenfamilie betrifft ausschließlich die Sekantenlage, nicht die Existenz einer zugehörigen blockierenden Menge W mit kleinem Überschuss. Nr. 71 (FT) wird nicht angegriffen. Nr. 72 ist eine wahre hinreichende Implikation, deren erhoffte Voraussetzung sich in der angegebenen Allgemeinheit als falsch erweist.

## 1. Exakte Verteilung (Teilfrage 1)

### 1.1 Konstruktion und Rechenweg

Die Wahl der Testlagen ist deterministisch. Schreibweise `e_i` für Standardbasisvektoren, Feldsymbole als Ganzzahlen in Polynomkoordinaten (Primkörper: gewöhnliche Restklassen; F8: binäre Koeffizienten mit α³=α+1; F9: ternäre Koeffizienten mit α²=−1). `t=0,…,j` bedeutet die ersten j+1 kodierten Feldelemente, nicht wiederholte Addition der Eins in Erweiterungskörpern.

- **generic:** `0,e_1,…,e_6` plus die ersten `q−6` der fünf fest gewählten Vektoren `(1,2,3,4,5,6)`, `(2,1,4,3,6,5)`, `(3,5,1,6,2,4)`, `(4,6,5,1,3,2)`, `(5,3,6,2,4,1)`. Name bezeichnet nur die Stichprobe; keine Behauptung mathematischer Allgemeinlage.
- **moment:** die q Punkte `(t,t²,…,t^6)` plus `e_6`.
- **plane:** q−3 Punkte `(t,t²,0,0,0,0)` plus `e_3,…,e_6`.
- **space3:** q−2 Punkte `(t,t²,t³,0,0,0)` plus `e_4,…,e_6`.
- **skew:** zwei windschiefe Geraden mit q−2 Kernpunkten insgesamt plus `e_4,e_5,e_6`. Bei geradem q sind die Anzahlen q/2−2 und q/2; bei ungeradem q sind sie floor(q/2)−1 und der Rest. Die jeweiligen Parameter sind die ersten kodierten Feldelemente. Dies ist bei q=8 die Gegenfamilie aus §3.
- **subfield:** für q=8,9 das Simplex plus die ersten q−6 Vektoren aus `e_1+e_2,e_3+e_4,e_5+e_6`, alle Koordinaten im Primkörper. Eine kleine Teilkörper-Stichprobe, keine Klassifikation.

In jeder Lage prüft der Code `|C|=q+1`, Verschiedenheit, affinen Rang 6, dedupliziert die projektiven Sekantenrichtungen und enumeriert **alle q^6 Formen**, einschließlich Nullform. Die drei ersten und drei letzten Koordinaten werden lediglich zur beschleunigten Auswertung getrennt vorberechnet. Jede einzelne Form wird genau einmal gezählt. Separat werden sämtliche ungeordneten Tripel und Quadrupel verschiedener Richtungen per Gaußelimination nach Rang klassifiziert. Keine Zufallsstichprobe, kein Solver. Auch q=11 vollständig gelaufen.

### 1.2 Resultate

`M4 = E[(m−μ)^4]`, `T_h = q P(m<h)`. Alle Zahlen sind exakt (Brüche aus ganzzahligen Häufigkeiten, nicht gerundet). Die vollständigen Histogramme und Punktkoordinaten stehen in `raw.log` unten. Die Nullform hat `m=k`; es gibt keine Form mit `m=0`.

| q | Lage | k | μ | Var | M4 | M4/μ² | T₁ | T₂ | T₃ | T₄ | T₅ |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 7 | generic | 28 | 4 | 24/7 | 177864/2401 | 22233/4802 | 0 | 2880/16807 | 24552/16807 | 51678/16807 | 82524/16807 |
| 7 | moment | 28 | 4 | 24/7 | 3624/49 | 453/98 | 0 | 720/2401 | 2880/2401 | 7380/2401 | 12240/2401 |
| 7 | plane | 27 | 27/7 | 162/49 | 28746/343 | 3194/567 | 0 | 3672/16807 | 27180/16807 | 56052/16807 | 85908/16807 |
| 7 | space3 | 28 | 4 | 24/7 | 206664/2401 | 25833/4802 | 0 | 2808/16807 | 24264/16807 | 51540/16807 | 82680/16807 |
| 7 | skew | 26 | 26/7 | 156/49 | 26868/343 | 6717/1183 | 0 | 4320/16807 | 31680/16807 | 59760/16807 | 88680/16807 |
| 8 | generic | 36 | 9/2 | 63/16 | 24381/256 | 301/64 | 0 | 91/1024 | 4081/4096 | 22197/8192 | 9415/2048 |
| 8 | moment | 36 | 9/2 | 63/16 | 25263/256 | 2807/576 | 0 | 315/2048 | 987/1024 | 10563/4096 | 9807/2048 |
| 8 | plane | 33 | 33/8 | 231/64 | 537285/4096 | 179095/23232 | 0 | 21/128 | 11361/8192 | 13461/4096 | 44037/8192 |
| 8 | space3 | 36 | 9/2 | 63/16 | 74781/512 | 8309/1152 | 0 | 231/2048 | 8547/8192 | 5411/2048 | 18529/4096 |
| 8 | skew | 31 | 31/8 | 217/64 | 461881/4096 | 461881/61504 | 0 | 945/4096 | 3675/2048 | 62895/16384 | 92925/16384 |
| 8 | subfield | 30 | 15/4 | 105/32 | 43029/512 | 4781/800 | 0 | 567/2048 | 3969/2048 | 17325/4096 | 99393/16384 |
| 9 | generic | 45 | 5 | 40/9 | 258424/2187 | 258424/54675 | 0 | 2392/59049 | 37520/59049 | 131288/59049 | 244520/59049 |
| 9 | moment | 45 | 5 | 40/9 | 255608/2187 | 255608/54675 | 0 | 520/6561 | 1144/2187 | 135496/59049 | 246232/59049 |
| 9 | plane | 39 | 13/3 | 104/27 | 5480/27 | 5480/507 | 0 | 416/2187 | 272/243 | 65344/19683 | 106912/19683 |
| 9 | space3 | 45 | 5 | 40/9 | 209128/729 | 209128/18225 | 0 | 352/6561 | 4288/6561 | 41744/19683 | 79616/19683 |
| 9 | skew | 38 | 38/9 | 304/81 | 110128/729 | 27532/3249 | 0 | 2720/19683 | 27472/19683 | 71680/19683 | 331408/59049 |
| 9 | subfield | 39 | 13/3 | 104/27 | 29224/243 | 2248/351 | 0 | 128/729 | 8192/6561 | 65408/19683 | 109952/19683 |
| 11 | generic | 66 | 6 | 60/11 | 2509020/14641 | 69695/14641 | 0 | 1450/161051 | 34990/161051 | 196340/161051 | 478650/161051 |
| 11 | moment | 66 | 6 | 60/11 | 2475300/14641 | 206275/43923 | 0 | 2760/161051 | 29820/161051 | 202970/161051 | 482690/161051 |
| 11 | plane | 49 | 49/11 | 490/121 | 4370470/14641 | 4370470/290521 | 0 | 32280/161051 | 217380/161051 | 586560/161051 | 1027440/161051 |
| 11 | space3 | 66 | 6 | 60/11 | 1405500/1331 | 117125/3993 | 0 | 7200/161051 | 6480/14641 | 204720/161051 | 425520/161051 |
| 11 | skew | 52 | 52/11 | 520/121 | 4386040/14641 | 548255/40898 | 0 | 17280/161051 | 159300/161051 | 503040/161051 | 903420/161051 |


**Lesart:** Die beiden dreidimensional konzentrierten Lagen `space3` und `skew` zeigen bei den kleinen q bereits große vierte Momente relativ zu μ². Die Messwerte bei unterschiedlichen Körpern und endlichen q werden nicht als Asymptotik ausgegeben. Die q=8-Lage `skew` hat `k=31`, `T_4=62895/16384`. Der spezielle, in §3 definierte Teil der Frequenzen umfasst davon 9408 Formen und liefert bereits `T_4≥147/512`. Die vollständige Enumeration dieser Lage wurde in einem zweiten Programm mit einer anderen Feldmultiplikation und einer anderen Deduplizierungsmethode reproduziert. Das konkrete asymptotische Gegensignal wird in §3 bewiesen, nicht aus der kleinen Tabelle extrapoliert.

## 2. Exakte vierte-Moment-Formel (Teilfrage 2)

Sei `p=1/q`, `I_v(f)=1_{f(v)=0}` und `m=Σ_v I_v`. Alle Summen über Teilmengen von D verwenden verschiedene projektive Richtungen (keine Wiederholung von Spaltenpaaren). Für jede Teilmenge U gilt `E ∏_{v∈U} I_v = p^{rank(U)}`. Definiere die ungeordneten Zählgrößen:

- `t_j = #{U ⊆ D : |U|=3, rank(U)=j}`, j=2,3;
- `u_j = #{U ⊆ D : |U|=4, rank(U)=j}`, j=2,3,4.

Insbesondere ist `t_2` die Zahl der kollinearen Tripel im projektiven Richtungsraum. `u_2` zählt kollineare Quadrupel, `u_3` die koplanaren, aber nicht kollinearen Quadrupel. Diese letzteren können ein kollineares Tripel enthalten oder nicht. Rang 1 ist wegen der Deduplizierung für jede Menge von mindestens zwei Richtungen ausgeschlossen. Jede Zweiermenge hat Rang 2.

Schreibe `B_j=E binom(m,j)`. Exakt:

```
B_0=1,
B_1=kp=μ,
B_2=binom(k,2)p²,
B_3=t_2 p²+t_3 p³,
B_4=u_2 p²+u_3 p³+u_4 p⁴.
```

`E m² = 2B_2+B_1`, `E m³=6B_3+6B_2+B_1`, `E m⁴=24B_4+36B_3+14B_2+B_1`. Daher

```
M4 = 24B_4+36B_3+14B_2+B_1
     −4μ(6B_3+6B_2+B_1)
     +6μ²(2B_2+B_1)−3μ⁴.                 (M)
```

Äquivalent, relativ zur vierten zentralen Binomialmomentformel für k vollständig unabhängige Bernoulli-Variablen:

```
M4 = 3[kp(1−p)]² + kp(1−p)[1−6p(1−p)]
     +(36−24μ)t_2(p²−p³)
     +24u_2(p²−p⁴)+24u_3(p³−p⁴).        (M')
```

Die Zusatzterme folgen aus dem Ersetzen von B₃ bzw. B₄ durch ihre Abweichungen vom binomialen Fall. Der Tripelkoeffizient kann negativ sein; ein bloßes Weglassen aller abhängigen Terme wäre nicht zulässig. Keine höhere Ranginformation als die aufgeführten Tripel-/Quadrupelzahlen ist zur **exakten** Auswertung von M4 erforderlich.

**Prüfung:** `check.py` berechnet B₀,…,B₄ unabhängig aus den Rangzählungen und aus dem vollständigen Histogramm; ebenso μ, Var und M4 direkt per exakter Brucharithmetik. Alle Identitäten für sämtliche 22 Lagen stimmen überein. M' folgt algebraisch aus M. Die Programme verwenden keinen numerischen Rundungsschritt.

## 3. Asymptotische Gegenlage (Teilfrage 3)

### 3.1 Zwei windschiefe Geraden

Sei q=2^e, e≥3, und `S ≤ (F_q,+)` eine additive F₂-Hyperebene, also `|S|=q/2`. Wähle `S' ⊂ S` mit `|S'|=q/2−2`, das 0 enthält (möglich für q≥8); es enthält mindestens ein weiteres Element. Definiere in F_q^6

```
C_1 = {t e_1 : t ∈ S'},
C_2 = {e_3+t e_2 : t ∈ S},
C = C_1 ∪ C_2 ∪ {e_4,e_5,e_6}.
```

Die Menge enthält `(q/2−2)+q/2+3=q+1` verschiedene Punkte. Sie spannt affin den gesamten Sechsraum auf: 0 liegt in C₁, dessen nichtnull Punkt erzeugt e₁; e₃ liegt in C₂, eine weitere Differenz erzeugt e₂; e₄,e₅,e₆ sind vorhanden. Diese Argumentation funktioniert über dem vollen F_q, auch wenn S über F₂ definiert ist.

**Richtungszahl.** Innerhalb der beiden Geraden treten genau zwei Richtungen auf. Zwischen ihnen ist jede Sekante eindeutig durch ihren normalisierten Repräsentanten `−s e_1+t e_2+e_3` mit `s∈S'`, `t∈S` bestimmt: Die dritte Koordinate ist 1 und daher kann eine andere solche Richtung nicht proportional sein, sofern das Paar verschieden ist. Somit `|S'||S|=q²/4−q` verschiedene Quersekantenrichtungen. Diese liegen alle im Dreiraum `U=<e_1,e_2,e_3>`, keine ist eine der beiden inneren Richtungen. Ferner erzeugt jeder der drei Zusatzpunkte mit jedem Kernpunkt eine verschiedene Richtung (die jeweilige externe Koordinate normiert eindeutig); diese drei Gruppen sind disjunkt. Zwischen den Zusatzpunkten entstehen drei weitere Richtungen, jeweils mit zwei externen Koordinaten. Also exakt

`k=(q/2−2)(q/2)+2+3(q−2)+3=q²/4+2q−1`.  (K)

Insbesondere `k ≥ q²/4` und `k=Θ(q²)`; die Voraussetzung in Nr. 72 gilt mit festem C₀=4, sogar ohne o(1)-Term. Hieraus folgt **nicht**, dass tatsächlich ein W im FT-Fenster existiert.

### 3.2 Frequenzen mit höchstens drei Kollisionen

Schreibe die gleichverteilte lineare Form als `f=(a,b,c,u,v,w)`, d.h. die Werte auf den sechs Standardbasisvektoren. Betrachte das Ereignis E:

```
a=b≠0,
c ∉ aS,
u,v,w paarweise verschieden.
```

Auf C₁ liegen die Werte in `aS' ⊆ aS` und sind paarweise verschieden. Auf C₂ liegen sie in `c+aS` und sind ebenfalls paarweise verschieden. Weil aS eine additive Untergruppe des Index 2 ist und `c∉aS`, sind `aS` und `c+aS` disjunkt. Folglich ist f auf allen q−2 Kernpunkten injektiv. Die Werte der drei Zusatzpunkte sind paarweise verschieden. Jeder Zusatzpunkt kann also mit höchstens einem Kernpunkt kollidieren, und es gibt insgesamt höchstens drei kollidierende ungeordnete Punktpaare. Jede von f annullierte Sekantenrichtung wird durch mindestens ein solches Paar erzeugt. Somit

`1 ≤ m(f) ≤ 3` für alle f∈E.                         (E1)

Die untere Schranke ist der allgemeine Taubenschlag auf q+1 Punkten. Für die obere Schranke ist es unerheblich, ob verschiedene kollidierende Paare parallele Richtungen haben.

**Exakte Zählung.** Es gibt q−1 Möglichkeiten für `a=b≠0`, q/2 Möglichkeiten für c außerhalb aS sowie `q(q−1)(q−2)` geordnete verschiedene Zusatzwerte. Alle diese Entscheidungen sind frei. Daher

```
|E| = (q−1)(q/2)q(q−1)(q−2),
P(E) = (q−1)²(q−2)/(2q^4),
q P(m<4) ≥ q P(E) = (q−1)²(q−2)/(2q³) → 1/2.    (E2)
```

Der letzte untere Ausdruck wächst auf den Zweierpotenzen streng gegen 1/2. Wir behaupten nicht, dass die **gesamte** Tail-Wahrscheinlichkeit monoton ist. Der positive Limes inferior widerlegt die uniforme o(1/q)-Aussage unmittelbar. Tschebyschow liefert andererseits für jede feste Schwelle h≥4 `P(m<h) = O(1/q)`, weil μ=Θ(q) und Var=Θ(q). Somit erreicht die Gegenfamilie für jedes feste h≥4 genau die Größenordnung Θ(1/q), nicht bloß eine schwache endliche Anomalie.

### 3.3 Das vierte Moment scheitert ebenfalls, sogar stärker

Aus E allein folgt für große q

`M4 ≥ P(E)(μ−3)^4 = Ω(q³)`, während `μ²=Θ(q²)`.

Es gibt einen noch größeren Beitrag auf der Gegenseite der Verteilung: Betrachte `a=b=c=0`, ein Ereignis mit Wahrscheinlichkeit q⁻³. Alle Richtungen in U werden von f annulliert. Nach §3.1 liegen dort `k_U=q²/4−q+2` Richtungen. Für große q ist `k_U−μ=Θ(q²)` und damit

`M4 ≥ q⁻³(k_U−μ)^4 = Ω(q⁵)`.                      (E3)

Dies ist ausschließlich eine **Untergrenze** für das vierte Moment, keine Behauptung einer scharfen asymptotischen Ordnung. Insbesondere divergiert das Verhältnis `M4/μ²` mindestens in Ordnung q³. Die geforderte einheitliche O(μ²)-Schranke ist widerlegt. Die Tail-Gegenfamilie (E2) ist logisch stärker als die bloße Widerlegung des Momentenwegs: Sie schließt auch einen Beweis derselben ungewichteten Tail-Aussage durch eine andere Technik aus.

### 3.4 Doppelte Kontrolle

1. Die formale Zählung (K), (E1), (E2) gilt für sämtliche Zweierpotenzen q≥8 und benutzt keine numerische Näherung. Die q=8-Instanz des C++-Programms erzeugt genau 31 Richtungen. Für jede der 9408 Frequenzen aus E prüft sie zusätzlich direkt die Injektivität auf den sechs Kernpunkten und höchstens drei kollidierende Punktpaare, und gleicht deren deduplizierte Richtungen mit der vollständigen dualen Enumeration ab.
2. Separater Python/NumPy-Prüfer: multipliziert F8-Elemente über eine Potenztabelle statt über Polynomreduktion, gruppiert Differenzen nach kleinstem Repräsentanten des gesamten Skalarorbits statt Pivot-Normierung, und berechnet die Frequenzen über tatsächliche Paar-Kollisionen. Er reproduziert die **gesamte** q=8-skew-Verteilung über 262144 Formen und die 9408 Ereignisformen; alle haben m≤3. Die rohe Anzahl aller Formen mit m<4 ist 125790. Die unteren Ausdrücke von (E2) für q=8,…,256 werden als exakte Brüche ausgegeben. Diese größeren q sind algebraische Auswertung der Formel, **keine** vollständigen Histogrammläufe.

## 4. Abbruch (Teilfrage 4 entfällt)

- **Hergeleitet:** Die vierte zentrale Momentenformel (M)/(M'); Gegenfamilie zu der vorgeschlagenen Momentenschranke und zur uniformen Tail-Aussage. Gegenlese der allgemeinen Herleitung noch ausstehend.
- **Gemessen:** 22 vollständige Histogramme für q=7,8,9,11, alle Momentenidentitäten geprüft; unabhängige zweite Enumeration der q=8-Gegenlage.
- **Offen:** Z-T in Rang 7. Insbesondere liefert C allein keinen W-Zeugen; FT wird nicht widerlegt. Eine Kontrolle der tatsächlich auf den seltenen Frequenzen liegenden Fourierenergie wäre logisch eine andere Aussage als die widerlegte ungewichtete Häufigkeitsschranke. Sie wird hier nicht weiter angegriffen.

Die Abbruchregel greift durch die unendliche Familie (E2). Kein Teilfrage-4-Beweis, keine Untersuchung höherer Ränge, keine Polynom-/Kakeya-Literatur benötigt. Die Wahl der deterministischen Testlagen und der optionalen q=11-Läufe ist im Rahmen des Auftrags getroffen. Keine externe Neuheitsbehauptung.

## 5. Vollständiger ausgeführter Code und unveränderte Rohausgabe

Ausführung in einem temporären Verzeichnis:

```sh
g++ -O3 -std=c++17 -Wall -Wextra moment.cpp -o moment 2>compile.log
./moment > raw.log 2>&1
python check.py > check.log 2>&1
```

Der Compiler hat eine Warnung wegen der Formatierung einer einzeiligen for-Schleife ausgegeben (siehe `compile.log`); das nachgestellte assert ist absichtlich außerhalb der Schleife. Alle Assertions sind aktiviert und beide Programme vollständig abgeschlossen. Die C++-Rangzählungen und Histogrammzählungen sind exakt ganzzahlig; der zweite Prüfer benutzt für die Momente `fractions.Fraction`. Der Code und die Logs folgen unverändert.

### `moment.cpp`

```cpp
#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <set>
#include <string>
#include <vector>
using namespace std;
using V=array<int,6>; using ll=long long;
struct Field {
 int q,p,e; int a[12][12]{},b[12][12]{},neg[12]{},inv[12]{};
 Field(int Q):q(Q),p(Q==8?2:Q==9?3:Q),e(Q==8?3:Q==9?2:1){
  for(int x=0;x<q;x++)for(int y=0;y<q;y++){
   if(e==1){a[x][y]=(x+y)%p;b[x][y]=x*y%p;continue;}
   int X[3]{},Y[3]{},z[5]{},u=x,v=y,c=0,s=1;
   for(int i=0;i<e;i++){X[i]=u%p;Y[i]=v%p;u/=p;v/=p;c+=s*((X[i]+Y[i])%p);s*=p;}a[x][y]=c;
   for(int i=0;i<e;i++)for(int j=0;j<e;j++)z[i+j]+=X[i]*Y[j];
   // x^3=x+1 over F2; x^2=-1 over F3.
   for(int i=2*e-2;i>=e;i--){int t=z[i]%p;if(q==8){z[i-e]+=t;z[i-e+1]+=t;}else z[i-e]+=(p-1)*t;}
   c=0;s=1;for(int i=0;i<e;i++){c+=s*(z[i]%p);s*=p;}b[x][y]=c;
  }
  for(int x=0;x<q;x++)for(int y=0;y<q;y++){if(a[x][y]==0)neg[x]=y;if(b[x][y]==1)inv[x]=y;}
  for(int x=1;x<q;x++)assert(inv[x]);
  for(int x=0;x<q;x++)for(int y=0;y<q;y++)for(int z=0;z<q;z++){assert(b[x][a[y][z]]==a[b[x][y]][b[x][z]]);assert(b[x][b[y][z]]==b[b[x][y]][z]);}
 }
 V sub(V x,V y)const{for(int i=0;i<6;i++)x[i]=a[x[i]][neg[y[i]]];return x;}
 V norm(V x)const{for(int i=0;i<6;i++)if(x[i]){int t=inv[x[i]];for(int &u:x)u=b[u][t];return x;}assert(false);return x;}
 int dot(const V&x,const V&y)const{int s=0;for(int i=0;i<6;i++)s=a[s][b[x[i]][y[i]]];return s;}
};
V unit(int i){V x{};x[i]=1;return x;}
struct Basis{
 const Field* f;array<V,6> rows{};int r=0;
 Basis(const Field&F):f(&F){}
 bool add(V x){for(int i=0;i<6;i++)if(x[i]){if(rows[i][i]){int c=f->neg[x[i]];for(int j=i;j<6;j++)x[j]=f->a[x[j]][f->b[c][rows[i][j]]];}else{int c=f->inv[x[i]];for(int j=i;j<6;j++)x[j]=f->b[x[j]][c];rows[i]=x;r++;return true;}}return false;}
};
vector<V> simplex(){vector<V> c(1);for(int i=0;i<6;i++)c.push_back(unit(i));return c;}
V curve(const Field&f,int t,int d){V x{};int u=1;for(int i=0;i<d;i++){u=f.b[u][t];x[i]=u;}return x;}
vector<V> layout(const Field&f,string name){int q=f.q;vector<V> c;
 if(name=="generic") {c=simplex();V extra[]={{1,2,3,4,5,6},{2,1,4,3,6,5},{3,5,1,6,2,4},{4,6,5,1,3,2},{5,3,6,2,4,1}};for(int i=0;i<q-6;i++)c.push_back(extra[i]);}
 else if(name=="moment") {for(int t=0;t<q;t++)c.push_back(curve(f,t,6));c.push_back(unit(5));}
 else if(name=="plane"||name=="space3"){int d=name=="plane"?2:3;for(int t=0;t<q+d-5;t++)c.push_back(curve(f,t,d));for(int i=d;i<6;i++)c.push_back(unit(i));}
 else if(name=="skew"){
  // even q: S consists of field encodings 0,...,q/2-1; remove two from first line.
  int na=q%2?q/2-1:q/2-2,nb=q-2-na;
  for(int t=0;t<na;t++){V x{};x[0]=t;c.push_back(x);}
  for(int t=0;t<nb;t++){V x{};x[1]=t;x[2]=1;c.push_back(x);}
  for(int i=3;i<6;i++)c.push_back(unit(i));
 }
 else if(name=="subfield"){c=simplex();for(int i=0;i<q-6;i++){V x{};x[2*i]=x[2*i+1]=1;c.push_back(x);}}
 assert((int)c.size()==q+1);assert(set<V>(c.begin(),c.end()).size()==c.size());Basis b(f);for(V x:c)b.add(f.sub(x,c[0]));assert(b.r==6);return c;
}
void run(int q,string name){Field f(q);auto c=layout(f,name);set<V> ds;for(int i=0;i<(int)c.size();i++)for(int j=0;j<i;j++)ds.insert(f.norm(f.sub(c[i],c[j])));vector<V>d(ds.begin(),ds.end());int k=d.size();
 cout<<"CASE q="<<q<<" layout="<<name<<" k="<<k<<" C=";for(auto x:c){for(int u:x)cout<<u<<",";cout<<";";}cout<<"\n";
 ll t[5]{},u[5]{};
 for(int i=0;i<k;i++){Basis bi(f);bi.add(d[i]);for(int j=i+1;j<k;j++){Basis bj=bi;bj.add(d[j]);assert(bj.r==2);for(int l=j+1;l<k;l++){Basis bl=bj;bl.add(d[l]);t[bl.r]++;for(int z=l+1;z<k;z++){Basis bz=bl;bz.add(d[z]);u[bz.r]++;}}}}
 int Q=q*q*q;vector<array<int,3>> halves;for(int x=0;x<q;x++)for(int y=0;y<q;y++)for(int z=0;z<q;z++)halves.push_back({x,y,z});
 vector<vector<unsigned char>> left(Q,vector<unsigned char>(k)),right=left;
 for(int i=0;i<Q;i++)for(int j=0;j<k;j++){V x{},y{};for(int z=0;z<3;z++){x[z]=halves[i][z];y[z+3]=halves[i][z];}left[i][j]=f.dot(x,d[j]);right[i][j]=f.neg[f.dot(y,d[j])];}
 vector<ll> hist(k+1);ll event=0;int eventmax=0;
 for(int i=0;i<Q;i++)for(int j=0;j<Q;j++){
  int m=0;for(int z=0;z<k;z++)m+=left[i][z]==right[j][z];hist[m]++;
  if(q==8&&name=="skew"){
   auto a=halves[i],b=halves[j];int v=a[0];
   if(v&&a[1]==v&&f.b[a[2]][f.inv[v]]>=q/2&&b[0]!=b[1]&&b[0]!=b[2]&&b[1]!=b[2]){
    V form{a[0],a[1],a[2],b[0],b[1],b[2]};set<V> col;int pairs=0;set<int> core;
    for(int x=0;x<q-2;x++)core.insert(f.dot(form,c[x]));assert((int)core.size()==q-2);
    for(int x=0;x<(int)c.size();x++)for(int y=0;y<x;y++)if(f.dot(form,c[x])==f.dot(form,c[y])){pairs++;col.insert(f.norm(f.sub(c[x],c[y])));}
    assert(pairs<=3 && (int)col.size()==m);event++;eventmax=max(eventmax,m);
   }
  }
 }
 assert(hist[0]==0);cout<<"HIST";for(int i=0;i<=k;i++)if(hist[i])cout<<" "<<i<<":"<<hist[i];cout<<"\n";
 cout<<"RANK t2="<<t[2]<<" t3="<<t[3]<<" u2="<<u[2]<<" u3="<<u[3]<<" u4="<<u[4]<<"\n";
 if(q==8&&name=="skew"){ll expect=(q-1)*(q/2)*q*(q-1)*(q-2);assert(event==expect);cout<<"EVENT count="<<event<<" expected="<<expect<<" max_m="<<eventmax<<" independent_pair_check=PASS\n";}
 cout<<"END\n"<<flush;
}
int main(){for(int q:{7,8,9,11}){for(string s:{"generic","moment","plane","space3","skew"})run(q,s);if(q==8||q==9)run(q,"subfield");}}
```

### `check.py`

```python
from fractions import Fraction as F
from math import comb
from pathlib import Path
import re

def moments(q,k,hist,t2,t3,u2,u3,u4):
    n=q**6
    assert sum(hist.values())==n and min(hist)>=1 and hist[k]==1
    assert t2+t3==comb(k,3) and u2+u3+u4==comb(k,4)
    p=F(1,q); mu=k*p; var=k*p*(1-p)
    B=[F(1),k*p,comb(k,2)*p**2,t2*p**2+t3*p**3,u2*p**2+u3*p**3+u4*p**4]
    for j in range(5):
        assert B[j]==F(sum(comb(m,j)*v for m,v in hist.items()),n)
    R2=2*B[2]+B[1];R3=6*B[3]+6*B[2]+B[1];R4=24*B[4]+36*B[3]+14*B[2]+B[1]
    M4=R4-4*mu*R3+6*mu**2*R2-3*mu**4
    assert F(sum(m*v for m,v in hist.items()),n)==mu
    assert sum((F(m)-mu)**2*v for m,v in hist.items())/n==var
    assert sum((F(m)-mu)**4*v for m,v in hist.items())/n==M4
    tails=[F(q*sum(v for m,v in hist.items() if m<h),n) for h in range(1,6)]
    print('|',q,'|',k,'|',mu,'|',var,'|',M4,'|',M4/mu**2,'|',' | '.join(map(str,tails)),'|',end='')

raw=Path('raw.log').read_text(); count=0
print('q | k | mu | Var | M4 | M4/mu^2 | qP(m<1) | qP(m<2) | qP(m<3) | qP(m<4) | qP(m<5) | layout')
for block in raw.strip().split('END\n'):
    if not block.strip():continue
    line,hline,rline,*rest=block.strip().splitlines();q,name,k=re.match(r'CASE q=(\d+) layout=(\w+) k=(\d+)',line).groups();q=int(q);k=int(k)
    hist={int(a):int(b) for a,b in re.findall(r'(\d+):(\d+)',hline)}
    ranks=list(map(int,re.findall(r'=(\d+)',rline)))
    moments(q,k,hist,*ranks);print(name);count+=1
    if name=='skew' and q==8:
        print('event and exact tail:',rest,F((q-1)**2*(q-2),2*q**3),F(q*sum(v for m,v in hist.items() if m<4),q**6))
print('PASS: independently evaluated factorial and central moments for',count,'layouts')

# Second check of q=8 counterfamily. Field operations by logarithms of powers
# of alpha, independently from polynomial multiplication in the C++ program.
import numpy as np
from itertools import combinations
q=8
powers=[1,2,4,3,6,7,5]  # alpha^3=alpha+1; alpha^7=1
log={x:i for i,x in enumerate(powers)}
mul=np.array([[0 if not x or not y else powers[(log[x]+log[y])%7] for y in range(8)] for x in range(8)],dtype=np.uint8)
C=np.array([(t,0,0,0,0,0) for t in (0,1)]+[(0,t,1,0,0,0) for t in range(4)]+[(0,0,0,1,0,0),(0,0,0,0,1,0),(0,0,0,0,0,1)],dtype=np.uint8)
forms=np.indices((8,)*6,dtype=np.uint8).reshape(6,-1).T
vals=np.bitwise_xor.reduce(mul[forms[:,None,:],C[None,:,:]],axis=2)
# Group equal projective directions by scalar orbit, not by normalizing pivots.
groups={}
for i,j in combinations(range(len(C)),2):
    diff=C[i]^C[j];key=min(tuple(mul[a,diff]) for a in range(1,8));groups.setdefault(key,[]).append((i,j))
m=np.zeros(len(forms),dtype=np.int16)
for pairs in groups.values():
    m+=np.logical_or.reduce([vals[:,i]==vals[:,j] for i,j in pairs])
a,b,c,u,v,w=forms.T
event=(a!=0)&(a==b)&np.logical_and.reduce([c!=mul[a,t] for t in range(4)])&(u!=v)&(u!=w)&(v!=w)
assert len(groups)==31 and int(event.sum())==9408
assert np.all(m[event]<=3)
assert np.all(np.sort(vals[event,:6],axis=1)[:,1:]!=np.sort(vals[event,:6],axis=1)[:,:-1])
for block in raw.split('END\n'):
    if 'CASE q=8 layout=skew ' in block:
        expected={int(a):int(b) for a,b in re.findall(r'(\d+):(\d+)',block.split('HIST')[1].splitlines()[0])}
        assert expected=={i:int(n) for i,n in enumerate(np.bincount(m)) if n}
print('PASS: q=8 skew independent scalar-orbit/pair-collision enumeration; all 262144 forms, k=',len(groups),'event=',int(event.sum()),'max_m_event=',int(m[event].max()),'tail_m_lt4=',int((m<4).sum()))
for q in (8,16,32,64,128,256):
    print('family q=',q,'k=',q*q//4+2*q-1,'qP lower=',F((q-1)**2*(q-2),2*q**3))
```

### `compile.log`

```text
moment.cpp: In function 'void run(int, std::string)':
moment.cpp:66:5: warning: this 'for' clause does not guard... [-Wmisleading-indentation]
   66 |     for(int x=0;x<q-2;x++)core.insert(f.dot(form,c[x]));assert((int)core.size()==q-2);
      |     ^~~
In file included from /usr/include/c++/14/cassert:44,
                 from moment.cpp:3:
moment.cpp:66:57: note: ...this statement, but the latter is misleadingly indented as if it were guarded by the 'for'
   66 |     for(int x=0;x<q-2;x++)core.insert(f.dot(form,c[x]));assert((int)core.size()==q-2);
      |                                                         ^~~~~~
```

### `raw.log`

```text
CASE q=7 layout=generic k=28 C=0,0,0,0,0,0,;1,0,0,0,0,0,;0,1,0,0,0,0,;0,0,1,0,0,0,;0,0,0,1,0,0,;0,0,0,0,1,0,;0,0,0,0,0,1,;1,2,3,4,5,6,;
HIST 1:2880 2:21672 3:27126 4:30846 5:14316 6:8436 7:8310 8:966 9:1212 10:960 11:684 12:36 13:36 15:132 16:36 28:1
RANK t2=56 t3=3220 u2=0 u3=1612 u4=18863
END
CASE q=7 layout=moment k=28 C=0,0,0,0,0,0,;1,1,1,1,1,1,;2,4,1,2,4,1,;3,2,6,4,5,1,;4,2,1,4,2,1,;5,4,6,2,3,1,;6,1,6,1,6,1,;0,0,0,0,0,1,;
HIST 1:5040 2:15120 3:31500 4:34020 5:11340 6:7980 7:7980 8:1260 9:1470 10:924 11:882 15:126 21:6 28:1
RANK t2=56 t3=3220 u2=0 u3=1610 u4=18865
END
CASE q=7 layout=plane k=27 C=0,0,0,0,0,0,;1,1,0,0,0,0,;2,4,0,0,0,0,;3,2,0,0,0,0,;0,0,1,0,0,0,;0,0,0,1,0,0,;0,0,0,0,1,0,;0,0,0,0,0,1,;
HIST 1:3672 2:23508 3:28872 4:29856 5:13224 6:8742 7:5808 8:1320 9:960 10:1056 11:282 12:72 14:180 15:72 20:24 27:1
RANK t2=62 t3=2863 u2=5 u3=1819 u4=15726
END
CASE q=7 layout=space3 k=28 C=0,0,0,0,0,0,;1,1,1,0,0,0,;2,4,1,0,0,0,;3,2,6,0,0,0,;4,2,1,0,0,0,;0,0,0,1,0,0,;0,0,0,0,1,0,;0,0,0,0,0,1,;
HIST 1:2808 2:21456 3:27276 4:31140 5:14256 6:8568 7:8232 8:846 9:1248 10:876 11:666 12:36 13:54 15:138 16:30 21:18 28:1
RANK t2=62 t3=3214 u2=2 u3=1901 u4=18572
END
CASE q=7 layout=skew k=26 C=0,0,0,0,0,0,;1,0,0,0,0,0,;0,0,1,0,0,0,;0,1,1,0,0,0,;0,2,1,0,0,0,;0,0,0,1,0,0,;0,0,0,0,1,0,;0,0,0,0,0,1,;
HIST 1:4320 2:27360 3:28080 4:28920 5:13980 6:5850 7:5250 8:1560 9:1260 10:414 11:246 13:300 14:60 15:18 19:30 26:1
RANK t2=60 t3=2540 u2=5 u3=1675 u4=13270
END
CASE q=8 layout=generic k=36 C=0,0,0,0,0,0,;1,0,0,0,0,0,;0,1,0,0,0,0,;0,0,1,0,0,0,;0,0,0,1,0,0,;0,0,0,0,1,0,;0,0,0,0,0,1,;1,2,3,4,5,6,;2,1,4,3,6,5,;
HIST 1:2912 2:29736 3:56140 4:61852 5:49588 6:20650 7:24668 8:6013 9:4326 10:2534 11:2422 12:441 13:336 15:266 16:245 21:14 36:1
RANK t2=84 t3=7056 u2=0 u3=3171 u4=55734
END
CASE q=8 layout=moment k=36 C=0,0,0,0,0,0,;1,1,1,1,1,1,;2,4,3,6,7,5,;3,5,4,7,2,6,;4,6,5,2,3,7,;5,7,6,3,4,2,;6,2,7,4,5,3,;7,3,2,5,6,4,;0,0,0,0,0,1,;
HIST 1:5040 2:26544 3:52920 4:72408 5:35280 6:33418 7:20804 8:5460 9:2772 10:4690 11:882 12:1302 15:350 16:245 18:21 22:7 36:1
RANK t2=84 t3=7056 u2=0 u3=3255 u4=55650
END
CASE q=8 layout=plane k=33 C=0,0,0,0,0,0,;1,1,0,0,0,0,;2,4,0,0,0,0,;3,5,0,0,0,0,;4,6,0,0,0,0,;0,0,1,0,0,0,;0,0,0,1,0,0,;0,0,0,0,1,0,;0,0,0,0,0,1,;
HIST 1:5376 2:40068 3:62244 4:68460 5:37170 6:22078 7:14945 8:5712 9:1890 10:1526 11:735 12:1008 13:511 15:98 18:252 19:42 25:28 33:1
RANK t2=109 t3=5347 u2=35 u3=4189 u4=36696
END
CASE q=8 layout=space3 k=36 C=0,0,0,0,0,0,;1,1,1,0,0,0,;2,4,3,0,0,0,;3,5,4,0,0,0,;4,6,5,0,0,0,;5,7,6,0,0,0,;0,0,0,1,0,0,;0,0,0,0,1,0,;0,0,0,0,0,1,;
HIST 1:3696 2:30492 3:52388 4:61656 5:50820 6:21658 7:25956 8:6321 9:4242 10:1974 11:1848 12:273 13:168 15:308 16:168 18:7 21:126 22:21 28:21 36:1
RANK t2=103 t3=7037 u2=6 u3=4812 u4=54087
END
CASE q=8 layout=skew k=31 C=0,0,0,0,0,0,;1,0,0,0,0,0,;0,0,1,0,0,0,;0,1,1,0,0,0,;0,2,1,0,0,0,;0,3,1,0,0,0,;0,0,0,1,0,0,;0,0,0,0,1,0,;0,0,0,0,0,1,;
HIST 1:7560 2:51240 3:66990 4:60060 5:38220 6:17920 7:11760 8:2520 9:840 10:2688 11:1722 13:70 15:28 16:420 17:70 23:35 31:1
RANK t2=100 t3=4395 u2=25 u3=3555 u4=27885
EVENT count=9408 expected=9408 max_m=3 independent_pair_check=PASS
END
CASE q=8 layout=subfield k=30 C=0,0,0,0,0,0,;1,0,0,0,0,0,;0,1,0,0,0,0,;0,0,1,0,0,0,;0,0,0,1,0,0,;0,0,0,0,1,0,;0,0,0,0,0,1,;1,1,0,0,0,0,;0,0,1,1,0,0,;
HIST 1:9072 2:54432 3:75096 4:60186 5:23688 6:19908 7:9114 8:6426 9:504 10:1890 11:756 12:630 14:273 15:42 16:70 18:42 22:14 30:1
RANK t2=84 t3=3976 u2=0 u3=2746 u4=24659
END
CASE q=9 layout=generic k=45 C=0,0,0,0,0,0,;1,0,0,0,0,0,;0,1,0,0,0,0,;0,0,1,0,0,0,;0,0,0,1,0,0,;0,0,0,0,1,0,;0,0,0,0,0,1,;1,2,3,4,5,6,;2,1,4,3,6,5,;3,5,1,6,2,4,;
HIST 1:2392 2:35128 3:93768 4:113232 5:117440 6:54608 7:58576 8:24704 9:12376 10:7872 11:5928 12:2512 13:1272 14:200 15:496 16:744 17:56 18:64 21:56 22:16 45:1
RANK t2=120 t3=14070 u2=0 u3=5731 u4=143264
END
CASE q=9 layout=moment k=45 C=0,0,0,0,0,0,;1,1,1,1,1,1,;2,1,2,1,2,1,;3,2,6,1,3,2,;4,6,7,2,8,3,;5,3,8,2,7,6,;6,2,3,1,6,2,;7,3,4,2,5,6,;8,6,5,2,4,3,;0,0,0,0,0,1,;
HIST 1:4680 2:26208 3:104608 4:110736 5:113624 6:58656 7:55008 8:25680 9:14816 10:6016 11:4912 12:3744 13:1096 14:56 15:736 16:736 17:16 18:72 21:32 24:8 45:1
RANK t2=120 t3=14070 u2=0 u3=5687 u4=143308
END
CASE q=9 layout=plane k=39 C=0,0,0,0,0,0,;1,1,0,0,0,0,;2,1,0,0,0,0,;3,2,0,0,0,0,;4,6,0,0,0,0,;5,3,0,0,0,0,;0,0,1,0,0,0,;0,0,0,1,0,0,;0,0,0,0,1,0,;0,0,0,0,0,1,;
HIST 1:11232 2:54864 3:129936 4:124704 5:105024 6:46152 7:29424 8:16128 9:3600 10:5424 11:1560 12:800 15:1472 16:672 18:32 22:336 23:48 30:32 39:1
RANK t2=184 t3=8955 u2=126 u3=8793 u4=73332
END
CASE q=9 layout=space3 k=45 C=0,0,0,0,0,0,;1,1,1,0,0,0,;2,1,2,0,0,0,;3,2,6,0,0,0,;4,6,7,0,0,0,;5,3,8,0,0,0,;6,2,3,0,0,0,;0,0,0,1,0,0,;0,0,0,0,1,0,;0,0,0,0,0,1,;
HIST 1:3168 2:35424 3:86640 4:113616 5:121128 6:57000 7:62256 8:23616 9:12528 10:8256 11:3648 12:2000 13:864 14:240 15:144 16:144 17:24 18:16 21:336 22:168 24:8 28:168 29:24 36:24 45:1
RANK t2=204 t3=13986 u2=42 u3=13722 u4=135231
END
CASE q=9 layout=skew k=38 C=0,0,0,0,0,0,;1,0,0,0,0,0,;2,0,0,0,0,0,;0,0,1,0,0,0,;0,1,1,0,0,0,;0,2,1,0,0,0,;0,3,1,0,0,0,;0,0,0,1,0,0,;0,0,0,0,1,0,;0,0,0,0,0,1,;
HIST 1:8160 2:74256 3:132624 4:116368 5:101624 6:45528 7:25016 8:10896 9:6120 10:4752 11:3384 12:288 13:688 14:656 15:168 16:480 17:160 19:32 21:168 22:24 23:24 29:24 38:1
RANK t2=152 t3=8284 u2=37 u3=7020 u4=66758
END
CASE q=9 layout=subfield k=39 C=0,0,0,0,0,0,;1,0,0,0,0,0,;0,1,0,0,0,0,;0,0,1,0,0,0,;0,0,0,1,0,0,;0,0,0,0,1,0,;0,0,0,0,0,1,;1,1,0,0,0,0,;0,0,1,1,0,0,;0,0,0,0,1,1,;
HIST 1:10368 2:63360 3:122496 4:133632 5:88704 6:47280 7:31392 8:18432 9:4080 10:5784 11:2472 12:560 13:1824 14:240 15:240 16:168 17:240 18:96 24:72 39:1
RANK t2=126 t3=9013 u2=3 u3=5718 u4=76530
END
CASE q=11 layout=generic k=66 C=0,0,0,0,0,0,;1,0,0,0,0,0,;0,1,0,0,0,0,;0,0,1,0,0,0,;0,0,0,1,0,0,;0,0,0,0,1,0,;0,0,0,0,0,1,;1,2,3,4,5,6,;2,1,4,3,6,5,;3,5,1,6,2,4,;4,6,5,1,3,2,;5,3,6,2,4,1,;
HIST 1:1450 2:33540 3:161350 4:282310 5:371860 6:305430 7:218800 8:175960 9:82360 10:60890 11:28820 12:22990 13:11530 14:5390 15:1630 16:3940 17:1920 18:440 19:350 20:20 21:250 22:210 23:40 24:40 25:20 28:10 30:10 66:1
RANK t2=223 t3=45537 u2=0 u3=15880 u4=704840
END
CASE q=11 layout=moment k=66 C=0,0,0,0,0,0,;1,1,1,1,1,1,;2,4,8,5,10,9,;3,9,5,4,1,3,;4,5,9,3,1,4,;5,3,4,9,1,5,;6,3,7,9,10,5,;7,5,2,3,10,4,;8,9,6,4,10,3,;9,4,3,5,1,9,;10,1,10,1,10,1,;0,0,0,0,0,1,;
HIST 1:2760 2:27060 3:173150 4:279720 5:363170 6:304540 7:226260 8:171810 9:86740 10:60950 11:27560 12:20890 13:13070 14:4170 15:2000 16:3960 17:2510 18:620 19:230 21:90 22:140 23:60 25:100 66:1
RANK t2=220 t3=45540 u2=0 u3=15591 u4=705129
END
CASE q=11 layout=plane k=49 C=0,0,0,0,0,0,;1,1,0,0,0,0,;2,4,0,0,0,0,;3,9,0,0,0,0,;4,5,0,0,0,0,;5,3,0,0,0,0,;6,3,0,0,0,0,;7,5,0,0,0,0,;0,0,1,0,0,0,;0,0,0,1,0,0,;0,0,0,0,1,0,;0,0,0,0,0,1,;
HIST 1:32280 2:185100 3:369180 4:440880 5:324960 6:202030 7:111810 8:55520 9:18960 10:9360 11:9680 12:6240 13:270 14:360 15:280 17:10 19:2880 20:1080 22:40 28:540 29:60 38:40 49:1
RANK t2=329 t3=18095 u2=330 u3=21817 u4=189729
END
CASE q=11 layout=space3 k=66 C=0,0,0,0,0,0,;1,1,1,0,0,0,;2,4,8,0,0,0,;3,9,5,0,0,0,;4,5,9,0,0,0,;5,3,4,0,0,0,;6,3,7,0,0,0,;7,5,2,0,0,0,;8,9,6,0,0,0,;0,0,0,1,0,0,;0,0,0,0,1,0,;0,0,0,0,0,1,;
HIST 1:7200 2:64080 3:133440 4:220800 5:355920 6:330980 7:271800 8:183360 9:92520 10:66150 11:16800 12:15300 13:8160 14:2280 15:100 16:1080 17:60 18:200 36:720 37:270 39:10 45:270 46:30 55:30 66:1
RANK t2=630 t3=45130 u2=231 u3=87219 u4=633270
END
CASE q=11 layout=skew k=52 C=0,0,0,0,0,0,;1,0,0,0,0,0,;2,0,0,0,0,0,;3,0,0,0,0,0,;0,0,1,0,0,0,;0,1,1,0,0,0,;0,2,1,0,0,0,;0,3,1,0,0,0,;0,4,1,0,0,0,;0,0,0,1,0,0,;0,0,0,0,1,0,;0,0,0,0,0,1,;
HIST 1:17280 2:142020 3:343740 4:400380 5:364170 6:240240 7:139790 8:61110 9:18400 10:10040 11:12650 12:8580 13:7750 14:720 15:360 16:990 17:640 19:910 20:370 22:720 23:320 25:10 27:40 31:270 32:30 41:30 52:1
RANK t2=336 t3=21764 u2=149 u3=24903 u4=245673
END
```

### `check.log`

```text
q | k | mu | Var | M4 | M4/mu^2 | qP(m<1) | qP(m<2) | qP(m<3) | qP(m<4) | qP(m<5) | layout
| 7 | 28 | 4 | 24/7 | 177864/2401 | 22233/4802 | 0 | 2880/16807 | 24552/16807 | 51678/16807 | 82524/16807 |generic
| 7 | 28 | 4 | 24/7 | 3624/49 | 453/98 | 0 | 720/2401 | 2880/2401 | 7380/2401 | 12240/2401 |moment
| 7 | 27 | 27/7 | 162/49 | 28746/343 | 3194/567 | 0 | 3672/16807 | 27180/16807 | 56052/16807 | 85908/16807 |plane
| 7 | 28 | 4 | 24/7 | 206664/2401 | 25833/4802 | 0 | 2808/16807 | 24264/16807 | 51540/16807 | 82680/16807 |space3
| 7 | 26 | 26/7 | 156/49 | 26868/343 | 6717/1183 | 0 | 4320/16807 | 31680/16807 | 59760/16807 | 88680/16807 |skew
| 8 | 36 | 9/2 | 63/16 | 24381/256 | 301/64 | 0 | 91/1024 | 4081/4096 | 22197/8192 | 9415/2048 |generic
| 8 | 36 | 9/2 | 63/16 | 25263/256 | 2807/576 | 0 | 315/2048 | 987/1024 | 10563/4096 | 9807/2048 |moment
| 8 | 33 | 33/8 | 231/64 | 537285/4096 | 179095/23232 | 0 | 21/128 | 11361/8192 | 13461/4096 | 44037/8192 |plane
| 8 | 36 | 9/2 | 63/16 | 74781/512 | 8309/1152 | 0 | 231/2048 | 8547/8192 | 5411/2048 | 18529/4096 |space3
| 8 | 31 | 31/8 | 217/64 | 461881/4096 | 461881/61504 | 0 | 945/4096 | 3675/2048 | 62895/16384 | 92925/16384 |skew
event and exact tail: ['EVENT count=9408 expected=9408 max_m=3 independent_pair_check=PASS'] 147/512 62895/16384
| 8 | 30 | 15/4 | 105/32 | 43029/512 | 4781/800 | 0 | 567/2048 | 3969/2048 | 17325/4096 | 99393/16384 |subfield
| 9 | 45 | 5 | 40/9 | 258424/2187 | 258424/54675 | 0 | 2392/59049 | 37520/59049 | 131288/59049 | 244520/59049 |generic
| 9 | 45 | 5 | 40/9 | 255608/2187 | 255608/54675 | 0 | 520/6561 | 1144/2187 | 135496/59049 | 246232/59049 |moment
| 9 | 39 | 13/3 | 104/27 | 5480/27 | 5480/507 | 0 | 416/2187 | 272/243 | 65344/19683 | 106912/19683 |plane
| 9 | 45 | 5 | 40/9 | 209128/729 | 209128/18225 | 0 | 352/6561 | 4288/6561 | 41744/19683 | 79616/19683 |space3
| 9 | 38 | 38/9 | 304/81 | 110128/729 | 27532/3249 | 0 | 2720/19683 | 27472/19683 | 71680/19683 | 331408/59049 |skew
| 9 | 39 | 13/3 | 104/27 | 29224/243 | 2248/351 | 0 | 128/729 | 8192/6561 | 65408/19683 | 109952/19683 |subfield
| 11 | 66 | 6 | 60/11 | 2509020/14641 | 69695/14641 | 0 | 1450/161051 | 34990/161051 | 196340/161051 | 478650/161051 |generic
| 11 | 66 | 6 | 60/11 | 2475300/14641 | 206275/43923 | 0 | 2760/161051 | 29820/161051 | 202970/161051 | 482690/161051 |moment
| 11 | 49 | 49/11 | 490/121 | 4370470/14641 | 4370470/290521 | 0 | 32280/161051 | 217380/161051 | 586560/161051 | 1027440/161051 |plane
| 11 | 66 | 6 | 60/11 | 1405500/1331 | 117125/3993 | 0 | 7200/161051 | 6480/14641 | 204720/161051 | 425520/161051 |space3
| 11 | 52 | 52/11 | 520/121 | 4386040/14641 | 548255/40898 | 0 | 17280/161051 | 159300/161051 | 503040/161051 | 903420/161051 |skew
PASS: independently evaluated factorial and central moments for 22 layouts
PASS: q=8 skew independent scalar-orbit/pair-collision enumeration; all 262144 forms, k= 31 event= 9408 max_m_event= 3 tail_m_lt4= 125790
family q= 8 k= 31 qP lower= 147/512
family q= 16 k= 95 qP lower= 1575/4096
family q= 32 k= 319 qP lower= 14415/32768
family q= 64 k= 1151 qP lower= 123039/262144
family q= 128 k= 4351 qP lower= 1016127/2097152
family q= 256 k= 16895 qP lower= 8258175/16777216
```

