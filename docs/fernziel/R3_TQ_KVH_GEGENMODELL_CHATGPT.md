# KV-H: exakte Kleinfälle und minimale Schnitt-Reparatur-Familie

**Ergebnis.** KV-H bleibt offen. Für q=3 wurden die Maxima mit und ohne Inklusionsminimalität für s=1,…,12 exakt ermittelt (bei s=1 ist die minimale Klasse leer). Die beiden q=4-MILPs für s=1 endeten ohne zulässigen Solver-Zeugen oder Optimum. Für jede Primzahlpotenz q≥4 konstruiere ich ein bereits inklusionsminimales 2-flächenlochfreies T mit

\[
s=2b/q^2,\qquad h=(2q-4)b/q^2,\qquad h/s=q-2.
\]

Damit liegt der Bau im billigen Fenster C₀=2, erreicht aber nur Θ(q) statt Ω(q³) für h/s. Er widerlegt KV-H nicht. Der geforderte asymptotische Ausschluss bzw. Gegenbeweis ist nicht erreicht; Abbruch nach den beiden Teilfragen.

## 0. Lesestand

Repository `Justus42/covering-arrays-theory`, Zweig `claude/synthese-kv`, fixierter Commit [`130f6b612593a8fcf54ff33839a3b3c198d78bf6`](https://github.com/Justus42/covering-arrays-theory/commit/130f6b612593a8fcf54ff33839a3b3c198d78bf6). Gelesen: [Auftrag](https://github.com/Justus42/covering-arrays-theory/blob/130f6b612593a8fcf54ff33839a3b3c198d78bf6/docs/fernziel/AUFTRAG_CHATGPT_KVH_GEGENMODELL.md), [Synthese §§5–6](https://github.com/Justus42/covering-arrays-theory/blob/130f6b612593a8fcf54ff33839a3b3c198d78bf6/docs/fernziel/R3_TQ_SYNTHESE_2026-12-11_CLAUDE.md), [Brücke Tiling](https://github.com/Justus42/covering-arrays-theory/blob/130f6b612593a8fcf54ff33839a3b3c198d78bf6/docs/fernziel/R3_TQ_BRUECKE_TILING_CHATGPT.md) (Notation, §§0–1, relevante Bilanz und Schluss). Kein Repo-Eingriff, keine Annahme der Linearität oder Mindestdistanz an die Suchklasse, keine externe Neuheitsprüfung der Konstruktion.

Notation: n=q+1, b=q^(q−1), N=b+s, J=binom(n,2), h=Zahl der Punkte mit Abstand ≥2 von T, E=Σ_x (|B₁(x)∩T|−1)_+=h+q²s. 2-Flächenlochfreiheit bedeutet, dass jede Projektion auf n−2 festgehaltene Koordinaten surjektiv ist. Inklusionsminimalität ist äquivalent zur Existenz einer privaten 2-Fläche je Punkt. KV-H verlangt h=o(qb) im Fenster s≤C₀b/q²; der bekannte allgemeine Vergleich ist h≤(qJ+q)s.

## 1. Exakte Kleinfälle

### 1.1 Modell und Vollständigkeit

Boolesche Auswahlvariablen x_p; jede 2-Fläche F trägt die Klausel OR_{p∈F} x_p und Σ_p x_p=b+s. Für jede Fläche kann eine Hilfsvariable u_F nur dann eins sein, wenn Σ_{p∈F}x_p=1 (zusammen mit Deckungsbedingung genügt Σ x_p+(q²−1)u_F≤q²). Für jeden p verlangt die minimale Variante Σ_{F∋p}u_F≥x_p. Lochvariable y_z darf nur eins sein, wenn die Auswahl im Radius-1-Ball um z leer ist; die Ungleichung Σ_{p∈B₁(z)}x_p+q² y_z≤q² genügt. Maximiere Σ y_z.

Für q=3 löse ich dieses endliche Boolesche Problem durch einen eigenen vollständigen bitmaskenbasierten SAT-artigen Branch-and-Bound (keine externe SAT-Bibliothek verfügbar; ein Installationsversuch scheiterte an fehlendem Netz). Die u_F werden dabei nicht materialisiert, sondern ihre Existenz am Blatt exakt aus den Flächenbesetzungen geprüft. Es ist keine heuristische Enumeration. Für q=4 wird das obige explizite MILP mit SciPy/HiGHS ausgeführt.

Vollständigkeitsargument für q=3:

* 81 mögliche Punkte, 54 Flächen, sechs Orientierungen mit je neun Flächen. Weil N>9, gibt es in jeder lochfreien Auswahl mindestens ein Paar mit gleichem Wert auf einer festgehaltenen Koordinatenpaarung, also Hammingabstand 1 oder 2. Koordinaten- und unabhängige Symbolpermutationen bringen ein solches Paar auf {0000,1000} bzw. {0000,1100}. Beide Wurzeln werden durchsucht; alle Bedingungen und h sind invariant.
* Ein Knoten enthält gewählte Punkte, verfügbare Punkte (alle noch nicht ausgeschlossenen), die getroffenen Flächen, die Vereinigung der Radius-1-Bälle und die noch zu wählende Anzahl k. Für eine ungetroffene Fläche F muss mindestens ein verfügbarer Punkt gewählt werden. Ordne die Kandidaten, verzweige nach dem ersten gewählten Kandidaten in dieser Ordnung und verbiete in diesem Zweig die vorherigen Kandidaten. Diese disjunkte Fallunterscheidung verliert keine Vervollständigung. Flächenwahl nach kleinstem Kandidatensatz und Kandidatenreihenfolge nach Deckungsgewinn dienen nur der Beschleunigung.
* Ungetroffene Flächen müssen mit k weiteren Punkten getroffen werden; es gibt pro Orientierung höchstens k zusätzliche Treffer und insgesamt höchstens 6k. Leere Kandidatenmengen sind unmöglich. Weiter ist 81−|bereits bedeckt von B₁| eine obere Schranke für h jeder Fortsetzung. Ist sie nicht größer als beide gefundenen Maxima, darf man abschneiden. Bei noch keiner Lösung ist das betreffende Maximum −1; damit kann kein nichtnegatives h zur irrtümlichen Unmöglichkeit führen.
* Ist bereits alles getroffen und k>0, kann keine echte Fortsetzung inklusionsminimal sein (der bisherige Teilcover bleibt). Für das unbeschränkte Maximum werden alle nötigen Ergänzungen aus den verfügbaren Punkten mit derselben monotonen Lochschranke durchsucht. Bei k=0 wird die Privatflächeneigenschaft direkt geprüft.

Folglich beweist das vollständige Ende eines s-Laufs beide Optima; −1 bedeutet, dass es keinen Zeugen gibt, nicht einen Lochwert. Ein zusätzlicher unabhängiger Python-Test überprüft alle ausgegebenen Zeugen durch direkte Projektionen und Hammingabstände. Er bestätigt die Zeugen, nicht unabhängig die Exhaustivität; diese beruht auf dem obigen Algorithmus.

### 1.2 Ergebnisse q=3

b=9, qb=q³=27. Alle Zeugen sind verlustfrei als vierstellige Wörter aus {0,1,2} in den Rohausgaben §4 kodiert; jede Zeile `minimal` bzw. `unrestricted` gehört zum unmittelbar vorangehenden s. Bei Gleichstand können die Zeugen verschieden sein. Hier die exakten Werte und Quotienten für die minimale Klasse; in den zwei Fällen unterschiedlicher Maxima stehen die unbeschränkten Quotienten separat darunter.

| s | N | max h minimal | max h ohne Minimalität | h_min/(q³s) | h_min/(qb) |
|---:|---:|---:|---:|---:|---:|
| 1 | 10 | keine Menge | 0 | – | – |
| 2 | 11 | 6 | 6 | 1/9 | 2/9 |
| 3 | 12 | 9 | 9 | 1/9 | 1/3 |
| 4 | 13 | 14 | 14 | 7/54 | 14/27 |
| 5 | 14 | 15 | 15 | 1/9 | 5/9 |
| 6 | 15 | 18 | 18 | 1/9 | 2/3 |
| 7 | 16 | 15 | 16 | 5/63 | 5/9 |
| 8 | 17 | 16 | 16 | 2/27 | 16/27 |
| 9 | 18 | 15 | 15 | 5/81 | 5/9 |
| 10 | 19 | 13 | 14 | 13/270 | 13/27 |
| 11 | 20 | 14 | 14 | 14/297 | 14/27 |
| 12 | 21 | 14 | 14 | 7/162 | 14/27 |

Ohne Minimalität: s=1 beide Quotienten 0; s=7: 16/189 und 16/27; s=10: 7/135 und 14/27. Bei den übrigen s identisch mit der Tabelle. Im Bereich der minimalen Zeugen ist das größte h/s gleich 7/2 (s=4); größtes h ist 18 (s=6). Das ist kein asymptotischer Befund. Das billige Fenster ist bei q=3 gerade s≤C₀; s=4,…,12 sind also für C₀=2 außerhalb des Fensters. Bei C₀=2 ist h=6 der einzige positive minimale Extremwert der beiden gemessenen positiven s.

Die erste Ausführung (s=1,…,10) endete regulär. Die zweite (s=11,…,20) endete nach 75 Sekunden mit Exit 124 im noch nicht ausgegebenen Fall s=13. Deshalb werden s≥13 weder als gelöst noch als unmöglich bezeichnet. Vollständige Resultate bis einschließlich s=12.

### 1.3 q=4: Rechengrenze

1024 Punkte, 640 2-Flächen, 2048 bzw. 2688 binäre Variablen (ohne/mit Minimalität). Die s=1-MILPs verwenden die Symbolsymmetrie x_00000=1 und je ein Solver-Zeitlimit von 12 Sekunden. Beide endeten ohne zulässigen Solver-Inkumbenten und ohne obere Schranke für das Optimum. Das ist keine Infeasibilitätsbescheinigung. Eine zulässige nichtminimale Lösung mit h=0 ist analytisch ohnehin C plus ein Zusatzpunkt (nicht als Maximum behauptet). Nach der Abbruchregel keine weiteren q=4-Fälle. Für q=4 keine exakten Maxima aus dieser Rechnung.

## 2. Allgemeine Konstruktion (Beweis)

### 2.1 Bau

Sei q≥4 eine Primzahlpotenz. Arbeite über F_q mit einer 2×(q+1)-Matrix H, deren Spalten v_l alle projektiven Richtungen in F_q² genau einmal repräsentieren. Ihr Kern C ist ein perfekter Hamming-Code: Jede 2-Fläche enthält genau einen Codepunkt, weil je zwei Spalten unabhängig sind; jeder Punkt des Raumes hat genau einen Codepunkt in Abstand ≤1, da jede nichtnullige Syndromrichtung genau einer Spalte entspricht. Insbesondere |C|=b und Mindestabstand 3. Diese Linearität dient nur der Konstruktion; Teilfrage 1 macht keine solche Annahme.

Wähle drei verschiedene Koordinaten i,j,k. Bezeichne e_l den Einheitsvektor mit Eintrag 1 an Stelle l. Entferne den Schnitt

\[
R=\{c\in C:c_j=c_k=0\}.
\]

Da nach Festhalten von j,k noch zwei unabhängige Spalten zum Auflösen der Prüfgleichungen zur Verfügung stehen, gilt |R|=q^(q−3)=b/q²=:r. Ersetze R durch drei Verschiebungen:

\[
T=(C\setminus R)\cup(R+e_i)\cup(R+e_j)\cup(R+e_k).
\]

Die vier Teile liegen in verschiedenen Syndromklassen (0,v_i,v_j,v_k). Somit N=b+2r und s=2r, also C₀=2 exakt.

**2-Flächenüberdeckung.** Enthält die ursprüngliche Fläche einen Codepunkt aus C\R, bleibt sie getroffen. Sei c∈R ihr alter eindeutiger Codepunkt. Hat sie j oder k als freie Koordinate, trifft c+e_j bzw. c+e_k die Fläche. Haben ihre beiden freien Koordinaten f,g keinen Schnitt mit {j,k}, gibt es genau ein Wort c+d in dieser Fläche mit Syndrom v_i, wobei d nur in f,g getragen ist. Dann gehört c+d−e_i zu C und hat weiterhin j=k=0; also ist c+d∈R+e_i. Jede 2-Fläche bleibt getroffen. Dies gilt auch, wenn i eine der freien Richtungen ist.

### 2.2 Inklusionsminimalität (kein nachträgliches Minimieren erforderlich)

Für jedes p∈T wird eine private Fläche angegeben. Benutze, dass jede Syndromklasse von C jede 2-Fläche genau einmal trifft.

**Neue Punkte.** Für c+e_i (c∈R) wähle die durch c gehende Fläche mit freien Richtungen {i,l}, wobei l außerhalb {i,j,k} liegt. Der ursprüngliche einzige C-Punkt c ist entfernt; die beiden anderen Reparaturklassen haben j=1 bzw. k=1 und können die Fläche nicht treffen. In R+e_i liegt genau c+e_i darin. Für c+e_j wähle entsprechend die alte Fläche {j,l}. R+e_k scheitert an k=0. Der einzige Punkt von C+e_i in der Fläche kann nicht j=0 haben: Dann müsste sein Syndrom v_i nur durch eine Änderung in l erzeugt werden, unmöglich. Somit scheitert auch R+e_i. R+e_j trifft sie genau einmal. Für c+e_k symmetrisch. Alle neuen Punkte haben private Flächen.

**Verbliebene C-Punkte.** Sei c∈C\R. Liegt (c_j,c_k) weder bei (1,0) noch bei (0,1), wähle zwei freie Koordinaten außerhalb j,k. Alle drei Zusatzklassen haben feste (j,k)-Werte (0,0), (1,0), (0,1), die nicht zu c passen. (0,0) ist wegen c∉R ausgeschlossen. Die Fläche bleibt privat.

Sei nun (c_j,c_k)=(1,0). Wähle die Fläche {j,l} durch c mit l außerhalb {i,j,k}. R+e_k kann sie nicht treffen, da k=0 festgehalten wird. Der einzige Punkt von C+e_j in der Fläche ist c+e_j, dessen j-Koordinate 1+1≠1 (auch in Charakteristik 2) ist; er gehört nicht zu R+e_j. Für einen Punkt von R+e_i müsste eine Verschiebung d mit d_j=−1 und Träger in {j,l} das Syndrom v_i erzeugen. Das verlangt v_i+v_j∈F_q v_l. Dieser Vektor ist nichtnullig, und es gibt höchstens eine solche projektive Richtung l. Unter den q−2 Kandidaten l außerhalb {i,j,k} gibt es für q≥4 mindestens zwei; wähle eine nichtausgeschlossene. Dann trifft keine Zusatzklasse die Fläche. c bleibt privat. Der Fall (c_j,c_k)=(0,1) ist symmetrisch.

Damit ist T für alle q≥4 inklusionsminimal, ohne Annahme einer Mindestdistanz für T.

### 2.3 Exakte Lochzahl

Jeder Punkt außerhalb der Radius-1-Bälle der entfernten C-Punkte bleibt durch C\R überdeckt. Die entfernten Bälle sind disjunkt. Jeder ihrer Punkte, der j oder k von Null verschieden hat, liegt auf der j- bzw. k-Koordinatengeraden eines c∈R und wird vom Reparaturpunkt c+e_j bzw. c+e_k überdeckt. Sämtliche Löcher liegen daher im Schnitt S={x:x_j=x_k=0}.

In S gibt es q² Syndromklassen, jede von Größe r. Setze L_l=F_q v_l und

\[
U=(L_j\setminus\{0\})\cup(L_k\setminus\{0\}).
\]

Dann |U|=2(q−1). In S deckt C\R genau die Syndromklassen U: Für einen Punkt in S mit nichtnulligem Syndrom in L_j oder L_k liegt der eindeutige alte Radius-1-Codepunkt außerhalb R, und umgekehrt. R deckte in S ursprünglich das Komplement F_q²\U. R+e_i deckt in S dessen Translate v_i+(F_q²\U) (Übersetzung erhält den Abstand und den Schnitt S). R+e_j sowie R+e_k decken in S nur R selbst, die Syndromklasse 0; diese ist schon von R+e_i abgedeckt, weil −v_i∉U.

Somit sind die Lochsyndrome exakt

\[
(v_i+U)\setminus U.
\]

Da v_i in keiner der beiden Richtungen L_j,L_k liegt, ist die Übersetzung jeder der zwei punktierten Geraden disjunkt zur gleichgerichteten Originalgeraden und schneidet die andere Originalgerade in genau einem Nichtnullpunkt. Die beiden Schnittpunkte sind verschieden; die weggelassenen Punkte 0 und v_i sind keine dieser Schnittpunkte. Also |(v_i+U)∩U|=2 und

\[
 h=(2q-4)r,\quad E=h+q^2s=(2q^2+2q-4)r.
\]

Folglich

\[
\frac h s=q-2,\qquad \frac h {q^3s}=\frac{q-2}{q^3},\qquad \frac h{qb}=\frac{2q-4}{q^3}.
\]

Der letzte Quotient geht gegen null. Die unabhängige Ganzraumkontrolle in §4 bestätigt für q=5,7 exakt die Flächenüberdeckung, Privatheit aller ausgewählten Punkte, die Lochzahl und E. Die Rechnung nutzt die linearen Codeparameter lediglich zur Erzeugung und danach direkte Flächensummen und Ballvielfachheiten. Beweis gilt auch über nichtprimen Primzahlpotenzen, Codekontrolle nur über den zwei genannten Primkörpern.

### 2.4 Hürde und Abbruch

Dieser Bau ist stärker als die bloße Vereinigung eines perfekten Codes mit Zusatzpunkten (h=0, nichtminimal). Er ist eine echte Ersetzung im billigen Fenster. Die Hürde ist strukturell: Die beiden festen Koordinaten führen auf nur zwei fehlende Syndromrichtungen im Schnitt. Die verschobene perfekte Packung verlagert nur deren punktierte Geraden; die beiden Reparaturklassen kosten jeweils r zusätzliche Punkte und beseitigen sämtliche Löcher außerhalb des Schnitts. Daher erzeugt die Ersetzung nur O(qr) Löcher, nicht O(q²r).

Allgemein gilt für jede Ersetzung eines perfekten Codes C durch (C\R)∪A mit s=|A\(C\R)|−|R|: h≤q²|R|, denn nur die ursprünglich von entfernten Codepunkten bedeckten Bälle können neue Löcher enthalten. Für ein Gegenmodell mit h≥c q³s ist daher notwendig |R|≥c q s, also eine wesentlich billigere, beinahe größenneutrale Reparatur, nicht das Hinzufügen eines festen Vielfachen der entfernten Punktzahl. Unsere Ersetzung hat sogar r=s/2 und verfehlt selbst das grobe notwendige Verhältnis. Das ist keine allgemeine Obstruktion gegen Switching-Komponenten mit |R|≫s und keine obere Schranke für beliebige minimale Mengen. Eine solche größenneutrale Reparatur mit großem Ballverlust ist hier nicht gefunden. Der konkrete Versuch endet deshalb bei Θ(q); keine Behauptung, dies sei die beste bekannte Ordnung oder die maximale mögliche Ordnung für alle T.

**Urteil für die Synthese:** KV-H als Abschlussvermutung beibehalten, nicht als bewiesen behandeln. Die Kleinfälle und die allgemeine Familie zeigen positive Defekte trotz Inklusionsminimalität; sie widerlegen weder KV-H noch Lemma Z und belegen keine asymptotische Verbesserung der bekannten oberen Schranke. Kein weiterer Such- oder Konstantenangriff.

## 3. Vollständiger ausgeführter Code

Die folgenden drei Dateien wurden für den finalen Lauf benutzt (C++17 mit GCC, Python mit NumPy und SciPy 1.17.0). Kein Zufall, keine externe SAT-Bibliothek. Exakte Ganzzahl-Bitmasken bei q=3, keine numerische Toleranz in der Zeugenprüfung. q=4 verwendet einen zeitlimitierten MILP-Solver; keine exakten Aussagen aus dessen Timeout. Aufrufe (Arbeitsverzeichnis `/mnt/data`):

```sh
g++ -O3 -std=c++17 kvh_enum.cpp -o kvh_enum
timeout 75s ./kvh_enum 1 10 > kvh_enum_raw.txt 2>&1
timeout 75s ./kvh_enum 11 20 > kvh_enum_extra_raw.txt 2>&1
python kvh_q4.py > kvh_q4_raw.txt 2>&1
python kvh_verify.py > kvh_verify_raw.txt 2>&1
```

Die tatsächlichen Aufrufe verwendeten absolute Pfade unter `/mnt/data`; die zweite Enumeration und q=4 liefen teilweise gleichzeitig. Die Rohausgaben sind separat, also nicht nachträglich zusammengefügte Solver-Logs. Der q=3-Algorithmus ist eine exakte Boolesche Suche mit impliziten Privatvariablen, kein Standard-SAT-Paket. Die Zeitgrenzen sind selbst gewählte Rechenbudgets.

### `kvh_enum.cpp`

```cpp
#include <bits/stdc++.h>
using namespace std; using U=__uint128_t; using V=uint64_t;
int N,best[2]; long long nodes; int p[81][4]; V pm[81], full=(1ULL<<54)-1; U fm[54], bm[81], all=((U)1<<81)-1, wit[2];
int pop(U x){return __builtin_popcountll((uint64_t)x)+__builtin_popcountll((uint64_t)(x>>64));} int bit(U x){return (uint64_t)x?__builtin_ctzll((uint64_t)x):64+__builtin_ctzll((uint64_t)(x>>64));}
bool minimal(U sel){for(U a=sel;a;a&=a-1){int i=bit(a);bool priv=false;for(V f=pm[i];f;f&=f-1){if(pop(fm[__builtin_ctzll(f)]&sel)==1){priv=true;break;}}if(!priv)return false;}return true;}
void extend(U sel,U avail,U balls,int k){if(k==0){int h=81-pop(balls);if(h>best[0]){best[0]=h;wit[0]=sel;}return;}if(81-pop(balls)<=best[0]||pop(avail)<k)return;while(avail){int i=bit(avail);avail&=avail-1;extend(sel|((U)1<<i),avail,balls|bm[i],k-1);}}
void dfs(U sel,U avail,V covered,U balls,int k){nodes++;int h=81-pop(balls);if(h<=best[0]&&h<=best[1])return; if(covered==full){if(!k){if(h>best[0]){best[0]=h;wit[0]=sel;}if(h>best[1]&&minimal(sel)){best[1]=h;wit[1]=sel;}}else if(h>best[0])extend(sel,avail,balls,k);return;}if(!k)return;V miss=full^covered; if(__builtin_popcountll(miss)>6*k)return;
for(int o=0;o<6;o++)if(__builtin_popcountll(miss&(511ULL<<(9*o)))>k)return;
int cnt=100;U cand=0;for(V f=miss;f;f&=f-1){int j=__builtin_ctzll(f);U c=fm[j]&avail;int m=pop(c);if(!m)return;if(m<cnt){cnt=m;cand=c;if(m==1)break;}}
vector<pair<int,int>> choices;for(U c=cand;c;c&=c-1){int i=bit(c);choices.push_back({-__builtin_popcountll(pm[i]&miss),i});}sort(choices.begin(),choices.end());
for(auto [score,i]:choices){U u=(U)1<<i;avail&=~u;dfs(sel|u,avail,covered|pm[i],balls|bm[i],k-1);}}
void printw(U w){for(;w;w&=w-1){int i=bit(w);for(int a:p[i])cout<<a;cout<<' ';}}
int main(int argc,char**argv){for(int i=0;i<81;i++){int a=i;for(int j=3;j>=0;j--){p[i][j]=a%3;a/=3;}int o=0;for(int j=0;j<4;j++)for(int k=j+1;k<4;k++){int f=9*o++ +3*p[i][j]+p[i][k];pm[i]|=1ULL<<f;fm[f]|=(U)1<<i;}for(int j=0;j<81;j++){int a=j,d=0;for(int k=3;k>=0;k--){d+=(a%3!=p[i][k]);a/=3;}if(d<=1)bm[i]|=(U)1<<j;}}
for(int s=atoi(argv[1]);s<=atoi(argv[2]);s++){N=9+s;best[0]=best[1]=-1;nodes=0;
for(int i:{27,36}){U a=1|((U)1<<i);dfs(a,all^a,pm[0]|pm[i],bm[0]|bm[i],N-2);}cout<<"s="<<s<<" nodes="<<nodes<<" unrestricted="<<best[0]<<" minimal="<<best[1]<<'\n';for(int t=0;t<2;t++)if(best[t]>=0){cout<<(t?"minimal ":"unrestricted ");printw(wit[t]);cout<<'\n';}cout<<flush;}}
```

### `kvh_q4.py`

```python
import numpy as np
import scipy
from scipy.optimize import milp, Bounds, LinearConstraint
from scipy.sparse import lil_matrix
from itertools import product, combinations
q=4;n=q+1;b=q**(n-2);P=list(product(range(q),repeat=n));m=len(P); J=list(combinations(range(n),n-2)); keys=list(product(range(q),repeat=n-2));F=[ [i for i,p in enumerate(P) if tuple(p[j] for j in js)==v] for js in J for v in keys];f=len(F)
B=[[i for i,p in enumerate(P) if sum(a!=b for a,b in zip(p,z))<=1] for z in P]
print('scipy',scipy.__version__,'points',m,'faces',f,flush=True)
for minimal in (False,True):
 nv=2*m+minimal*f; rows=1+f+m+minimal*(f+m);A=lil_matrix((rows,nv));lo=np.full(rows,-np.inf);hi=np.full(rows,np.inf);c=np.zeros(nv);c[m:2*m]=-1;r=0
 A[r,:m]=1;lo[r]=hi[r]=b+1;r+=1
 for ix in F:A[r,ix]=1;lo[r]=1;r+=1
 for j,ix in enumerate(B):A[r,ix]=1;A[r,m+j]=q*q;hi[r]=q*q;r+=1
 if minimal:
  pf=[[] for _ in P]
  for j,ix in enumerate(F):
   A[r,ix]=1;A[r,2*m+j]=q*q-1;hi[r]=q*q;r+=1
   for i in ix:pf[i].append(2*m+j)
  for i,ix in enumerate(pf):A[r,ix]=1;A[r,i]=-1;lo[r]=0;r+=1
 assert r==rows
 lower=np.zeros(nv);upper=np.ones(nv);lower[0]=1 # transitive symbol symmetry
 res=milp(c,integrality=np.ones(nv),bounds=Bounds(lower,upper),constraints=LinearConstraint(A.tocsr(),lo,hi),options={'time_limit':12,'mip_rel_gap':0})
 print('minimal',minimal,'s=1','status',res.status,'message',res.message,'fun',res.fun,'dual',getattr(res,'mip_dual_bound',None),'gap',getattr(res,'mip_gap',None),flush=True)
 if res.x is not None:
  T={i for i,x in enumerate(res.x[:m]) if x>0.5};counts=[len(T.intersection(ix)) for ix in F];h=sum(not T.intersection(ix) for ix in B);priv={i for ix,k in zip(F,counts) if k==1 for i in T.intersection(ix)}
  assert len(T)==b+1 and min(counts)>=1 and (not minimal or T==priv)
  print('verified h',h,'T',' '.join(''.join(map(str,P[i])) for i in sorted(T)),flush=True)
```

### `kvh_verify.py`

```python
import numpy as np
from itertools import product,combinations
from fractions import Fraction
from pathlib import Path
import re
P=list(product(range(3),repeat=4));O=list(combinations(range(4),2));nverified=0
for filename in ('kvh_enum_raw.txt','kvh_enum_extra_raw.txt'):
 for line in Path('/mnt/data',filename).read_text().splitlines():
  if line.startswith('s='):
   s,nodes,u,v=map(int,re.findall(r'\d+|-\d+',line));target={'minimal':v,'unrestricted':u}
   print('s',s,'exact unrestricted',u,'exact minimal',v)
  elif line.startswith(('minimal ','unrestricted ')):
   mode,*words=line.split();T={tuple(map(int,w)) for w in words};assert len(T)==len(words)==9+s
   counts=[{k:0 for k in product(range(3),repeat=2)} for _ in O]
   for p in T:
    for D,(i,j) in zip(counts,O):D[p[i],p[j]]+=1
   assert all(min(D.values())>=1 for D in counts)
   priv=sum(any(D[p[i],p[j]]==1 for D,(i,j) in zip(counts,O)) for p in T)
   h=sum(all(sum(a!=b for a,b in zip(p,z))>=2 for p in T) for z in P)
   assert h==target[mode] and (mode!='minimal' or priv==len(T))
   print(mode,'h',h,'private',priv,'h/(q^3 s)',Fraction(h,27*s),'h/(q b)',Fraction(h,27));nverified+=1
print('verified witnesses',nverified)
for q in (5,7):
 n=q+1;b=q**(q-1);shape=(q,)*n;u=np.indices((q,)*(q-1),dtype=np.int16).reshape(q-1,-1);last=(-u.sum(axis=0))%q
 v=(-((np.arange(q-1,dtype=np.int16)[:,None]*u).sum(axis=0)+(q-1)*last))%q
 C=np.vstack((u,last,v));R=C[:,(C[0]==0)&(C[1]==0)];a=np.zeros(shape,dtype=np.int16);a[tuple(C)]=1;a[tuple(R)]=0
 for j in (0,1,2):
  S=R.copy();S[j]=(S[j]+1)%q;a[tuple(S)]=1
 assert a.sum()==b+2*R.shape[1]
 private=np.zeros(shape,dtype=bool);minface=q*q;maxface=0
 for ij in combinations(range(n),2):
  m=a.sum(axis=ij,keepdims=True);minface=min(minface,int(m.min()));maxface=max(maxface,int(m.max()));private|=m==1
 assert minface>=1 and np.all(private[a==1]);ball=a.copy()
 for j in range(n):ball+=a.sum(axis=j,keepdims=True)-a
 h=int((ball==0).sum());s=int(a.sum())-b;E=int(np.maximum(ball-1,0).sum());assert h==(2*q-4)*R.shape[1] and E==h+q*q*s
 sliceholes=int((ball[0,0]==0).sum());assert sliceholes==h
 print('construction q',q,'b',b,'R',R.shape[1],'N',int(a.sum()),'s',s,'h',h,'E',E,'face min/max',minface,maxface,'all private',True,'h/s',Fraction(h,s),'h/(q^3 s)',Fraction(h,q**3*s),'h/(qb)',Fraction(h,q*b))
print('PASS')
```

## 4. Unveränderte Rohausgaben (stdout + stderr)

Die Exitcodes der vier Läufe: 0 (erste Enumeration), 124 (zweite Enumeration, timeout), 0 (q=4-Skript; beide Solver-Status 1), 0 (Zeugen-/Konstruktionsprüfung). Die folgenden Inhalte sind jeweils die unveränderten Ausgabedateien, einschließlich Leerzeichen am Zeilenende.

### `kvh_enum_raw.txt`

```text
s=1 nodes=11687 unrestricted=0 minimal=-1
unrestricted 0000 0111 0222 1000 1021 1102 1210 2012 2120 2201 
s=2 nodes=558110 unrestricted=6 minimal=6
unrestricted 0000 0111 0222 1012 1100 1121 1210 2011 2020 2102 2201 
minimal 0000 0111 0222 1012 1100 1121 1210 2011 2020 2102 2201 
s=3 nodes=12065063 unrestricted=9 minimal=9
unrestricted 0000 0021 0111 0222 1012 1100 1122 1211 2002 2110 2201 2220 
minimal 0000 0021 0111 0222 1012 1100 1122 1211 2002 2110 2201 2220 
s=4 nodes=57308409 unrestricted=14 minimal=14
unrestricted 0000 0111 0222 1001 1010 1022 1100 1202 2020 2122 2200 2212 2221 
minimal 0000 0111 0222 1001 1010 1022 1100 1202 2020 2122 2200 2212 2221 
s=5 nodes=141713929 unrestricted=15 minimal=15
unrestricted 0000 0102 0111 0222 1010 1022 1100 1121 1220 2011 2101 2200 2212 2221 
minimal 0000 0102 0111 0222 1010 1022 1100 1121 1220 2011 2101 2200 2212 2221 
s=6 nodes=137622810 unrestricted=18 minimal=18
unrestricted 0000 0012 0021 0111 0201 1022 1100 1112 1121 1202 2020 2110 2200 2212 2221 
minimal 0000 0012 0021 0111 0201 1022 1100 1112 1121 1202 2020 2110 2200 2212 2221 
s=7 nodes=148758383 unrestricted=16 minimal=15
unrestricted 0000 0001 0100 0111 0122 0202 1000 1011 1022 1110 1212 2021 2120 2200 2211 2222 
minimal 0000 0012 0101 0111 0122 0202 1000 1011 1022 1121 1201 2010 2120 2200 2211 2222 
s=8 nodes=92726114 unrestricted=16 minimal=16
unrestricted 0000 0100 0101 0111 0122 0202 1000 1010 1011 1022 1111 1212 2020 2121 2200 2211 2222 
minimal 0000 0100 0101 0111 0122 0202 1000 1010 1011 1022 1111 1212 2020 2121 2200 2211 2222 
s=9 nodes=175301674 unrestricted=15 minimal=15
unrestricted 0000 0001 0020 0021 0100 0111 0202 0221 1000 1011 1110 1212 1220 2002 2021 2112 2120 2222 
minimal 0000 0100 0101 0111 0122 0202 1000 1011 1020 1022 1121 1222 2010 2111 2200 2211 2212 2222 
s=10 nodes=508282842 unrestricted=14 minimal=13
unrestricted 0000 0001 0020 0102 0111 0122 0201 0221 0222 1000 1102 1110 1201 1220 2002 2010 2112 2211 2222 
minimal 0000 0002 0011 0021 0111 0212 0222 1000 1100 1102 1121 1210 1220 2001 2101 2200 2202 2211 2221 
```

### `kvh_enum_extra_raw.txt`

```text
s=11 nodes=289383225 unrestricted=14 minimal=14
unrestricted 0000 0001 0020 0102 0111 0122 0201 0202 0221 0222 1000 1102 1110 1201 1220 2002 2010 2112 2211 2222 
minimal 0000 0001 0021 0102 0111 0202 0211 1000 1020 1021 1110 1122 1210 1222 2002 2010 2011 2022 2112 2212 
s=12 nodes=615491838 unrestricted=14 minimal=14
unrestricted 0000 0001 0002 0011 0012 0020 0021 0100 0111 0202 0221 1000 1011 1110 1212 1220 2002 2021 2112 2120 2222 
minimal 0000 0012 0021 0102 0111 0201 1000 1002 1011 1021 1101 1201 2010 2020 2022 2100 2121 2200 2202 2211 2221 
```

### `kvh_q4_raw.txt`

```text
scipy 1.17.0 points 1024 faces 640
minimal False s=1 status 1 message Time limit reached. (HiGHS Status 13: model_status is Time limit reached; primal_status is None) fun None dual None gap None
minimal True s=1 status 1 message Time limit reached. (HiGHS Status 13: model_status is Time limit reached; primal_status is None) fun None dual None gap None
```

### `kvh_verify_raw.txt`

```text
s 1 exact unrestricted 0 exact minimal -1
unrestricted h 0 private 9 h/(q^3 s) 0 h/(q b) 0
s 2 exact unrestricted 6 exact minimal 6
unrestricted h 6 private 11 h/(q^3 s) 1/9 h/(q b) 2/9
minimal h 6 private 11 h/(q^3 s) 1/9 h/(q b) 2/9
s 3 exact unrestricted 9 exact minimal 9
unrestricted h 9 private 12 h/(q^3 s) 1/9 h/(q b) 1/3
minimal h 9 private 12 h/(q^3 s) 1/9 h/(q b) 1/3
s 4 exact unrestricted 14 exact minimal 14
unrestricted h 14 private 13 h/(q^3 s) 7/54 h/(q b) 14/27
minimal h 14 private 13 h/(q^3 s) 7/54 h/(q b) 14/27
s 5 exact unrestricted 15 exact minimal 15
unrestricted h 15 private 14 h/(q^3 s) 1/9 h/(q b) 5/9
minimal h 15 private 14 h/(q^3 s) 1/9 h/(q b) 5/9
s 6 exact unrestricted 18 exact minimal 18
unrestricted h 18 private 15 h/(q^3 s) 1/9 h/(q b) 2/3
minimal h 18 private 15 h/(q^3 s) 1/9 h/(q b) 2/3
s 7 exact unrestricted 16 exact minimal 15
unrestricted h 16 private 15 h/(q^3 s) 16/189 h/(q b) 16/27
minimal h 15 private 16 h/(q^3 s) 5/63 h/(q b) 5/9
s 8 exact unrestricted 16 exact minimal 16
unrestricted h 16 private 17 h/(q^3 s) 2/27 h/(q b) 16/27
minimal h 16 private 17 h/(q^3 s) 2/27 h/(q b) 16/27
s 9 exact unrestricted 15 exact minimal 15
unrestricted h 15 private 15 h/(q^3 s) 5/81 h/(q b) 5/9
minimal h 15 private 18 h/(q^3 s) 5/81 h/(q b) 5/9
s 10 exact unrestricted 14 exact minimal 13
unrestricted h 14 private 15 h/(q^3 s) 7/135 h/(q b) 14/27
minimal h 13 private 19 h/(q^3 s) 13/270 h/(q b) 13/27
s 11 exact unrestricted 14 exact minimal 14
unrestricted h 14 private 15 h/(q^3 s) 14/297 h/(q b) 14/27
minimal h 14 private 20 h/(q^3 s) 14/297 h/(q b) 14/27
s 12 exact unrestricted 14 exact minimal 14
unrestricted h 14 private 15 h/(q^3 s) 7/162 h/(q b) 14/27
minimal h 14 private 21 h/(q^3 s) 7/162 h/(q b) 14/27
verified witnesses 23
construction q 5 b 625 R 25 N 675 s 50 h 150 E 1400 face min/max 1 2 all private True h/s 3 h/(q^3 s) 3/125 h/(qb) 6/125
construction q 7 b 117649 R 2401 N 122451 s 4802 h 24010 E 259308 face min/max 1 2 all private True h/s 5 h/(q^3 s) 5/343 h/(qb) 10/343
PASS
```
