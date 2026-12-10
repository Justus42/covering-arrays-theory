# M2 — Delsarte-Gate und eine bedingte Gittermomentenbedingung

**Datum:** 10.12.2026 · **Repository:** `Justus42/covering-arrays-theory` · **Branch:** `claude/moonshots` · **gelesener Commit:** [`29c3339d6c0af60adce9490761dffd2056a3acf0`](https://github.com/Justus42/covering-arrays-theory/commit/29c3339d6c0af60adce9490761dffd2056a3acf0).

**Auftrag:** [`docs/fernziel/AUFTRAG_CODEX_M2_DELSARTE.md`](https://github.com/Justus42/covering-arrays-theory/blob/29c3339d6c0af60adce9490761dffd2056a3acf0/docs/fernziel/AUFTRAG_CODEX_M2_DELSARTE.md), Blob `cc2d873f9e878c6016fd9f25832f765641c87b4c`. Die Angabe `main` im Auftragstext wird durch die ausdrückliche Branch-Vorgabe des Nutzers ersetzt. Keine Repo-Änderung.

## 0. Urteil

- **Teilfrage 1 — Beweis, ja:** Lemma Δ ist exakt die Delsarte-Positivitätsbedingung vom Gewicht `n=q+2`, nicht einmal eine nichttriviale Kombination mehrerer Gewichte. Die alternierenden Würfelmomente sind eine invertierbare lineare Umkodierung der gewöhnlichen radialen Paarzählung (mit bekannten affinen Korrekturen). Für nicht geradeneinfache Mengen gehört ein zusätzlicher Term `q^(q+1) A_1` auf die rechte Seite. Beide vorgegebenen Kontrollarrays reproduzieren Δ exakt.
- **Teilfrage 2 — Beweis und Messung, Gate negativ:** Eine einzige bedingte Gram-Determinantenbedingung (G) koppelt parallele Gitter über gemeinsame Koordinaten und den tatsächlichen leeren Zelltyp 2. Die Eingabemomente sind nicht aus der radialen Distanzverteilung bestimmbar, selbst bei echten Covering Arrays. Aber die Bedingung ist für jedes lokale Dreibein im gesamten Parameterbereich `2≤m≤q/2` scharf mit Gleichheit erfüllt. Das Doppel-Dreibein und beide Tabellenarrays erfüllen sie ebenfalls. Das Dreibein-Konto wird damit nicht getrennt; die verlangte Verletzung in Teilfrage 2(a) ist **nicht erreicht**.
- **Teilfrage 3 — Beweis für dieses Gate:** Keine skalierende Trennwirkung, nicht einmal eine nachgewiesene Konstantenverbesserung. Die Bedingung wird nicht zu einem Ausschlusszertifikat ausgebaut. Keine Aussage über die Unmöglichkeit anderer bedingter Spektralmethoden.

**Entscheidung:** M2 in dieser Ausprägung am Gate stoppen. Kein weiterer Kandidat, kein SDP, keine Korang-Leiter.

## 1. Delsarte-Gate

### 1.1 Exakte Gleichheit mit Gewicht n (Beweis)

Sei `S⊆[q]^n`, `n=q+2`, `N=|S|`, `B=q^(n−2)`, `d=N−B`. Wir verwenden geordnete Paare einschließlich Diagonale:

`A_h = #{(x,y)∈S² : dist_H(x,y)=h}`.

Dann `A_0=N` und `Σ_h A_h=N²`. Die übliche normalisierte Distanzverteilung ist `a_h=A_h/N`. In der Konvention des Hamming-Schemas lauten die Krawtchouk-Polynome

`K_j(h)=Σ_s (−1)^s (q−1)^(j−s) binom(h,s) binom(n−h,j−s)`.

Die Delsarte-Bedingungen sind `Σ_h A_h K_j(h)≥0` für `j=0,…,n`. Dies ist dieselbe Bedingung wie für `a_h`, da `N>0`. Für `j=n` bleibt genau ein Summand übrig:

`K_n(h)=(−1)^h(q−1)^(n−h)`.

Schreibe `J_q` für die Einsmatrix und `K=(qI_q−J_q)^(⊗n)`. Dann

`K(x,y)=Π_i(q[x_i=y_i]−1)=(−1)^h(q−1)^(n−h)`.

Folglich gilt exakt:

`E := 1_S^T K 1_S = Σ_h A_h K_n(h) = N Σ_h a_h K_n(h) ≥ 0`.

Alternativ: `K=q^n P_1^(⊗n)` mit `P_1=I_q−J_q/q`. Das ist `q^n` mal der orthogonale Projektor des Hamming-Schemas auf den Raum vollen Gewichts. Kein Primzahlpotenzalphabet und keine Fourier-Charakterwahl nötig.

**Damit ist das Gate entschieden:** Δ ist der letzte Delsarte-Test, in anderen Variablen geschrieben. Es liefert keine zusätzliche Paar-LP-Bedingung. Es ist aber nicht behauptet, dass Δ alle Delsarte-Gewichte impliziert. Die Umformung unter (R), `3M_3=qM_2`, benutzt eine zusätzliche Strukturannahme; diese Gleichung selbst stammt nicht allein aus PSD. Δ bleibt auch nach Einsetzen dieser Gleichung derselbe Gewicht-n-Test.

### 1.2 Umrechnung der Würfelmomente und Korrektur für Doppelgeraden (Beweis)

Für alle r-dimensionalen Koordinatenwürfel sei `C_r=Σ_f |S∩f|²`. Ein Paar mit Abstand h liegt genau dann in einem gemeinsamen r-Würfel, wenn alle h abweichenden Koordinaten frei sind. Es gibt dann `binom(n−h,r−h)` solche Würfel. Also

`C_r=Σ_(h=0)^r binom(n−h,r−h) A_h`.

Die Transformation ist untere Dreiecksmatrix mit Einsdiagonale, also invertierbar. Explizit `A_r=C_r−Σ_(h<r) binom(n−h,r−h)A_h`. Die Quadratmomente für `r≥2` sind gemäß der Gegenlese

`M_r=C_r−binom(n,r)(q^(n+r−4)+2q^(r−2)d)`.

Diese Gleichung gilt ohne Geradeneinfachheit; für lochfreie Mengen sind die einzelnen Überschüsse nichtnegativ. Die alternierende Entwicklung des Kerns ist

`E=Σ_(r=0)^n (−1)^r q^(n−r) C_r`.

Man kann sie unmittelbar aus der obigen Transformation überprüfen: Der Koeffizient von `A_h` ist `Σ_(r=h)^n (−1)^r q^(n−r) binom(n−h,r−h)=(−1)^h(q−1)^(n−h)`.

Insbesondere `C_0=N`, `C_1=nN+A_1`, nicht immer `nN`. Denn jedes geordnete Paar verschiedener Punkte auf einer gemeinsamen Gerade hat Abstand 1 und kommt in genau einer Orientierung vor. Setze `L=Σ_(r=2)^n (−1)^r q^(n−r) M_r`. Dann ergibt sich mit `n=q+2`:

`E = L − (q−1)B² + 2Bd − q^(n−1) A_1`.

Somit ist die **allgemeine exakte Δ-Fassung**:

`L ≥ (q−1)B² − 2Bd + q^(q+1) A_1`.

Für geradeneinfache Mengen ist `A_1=0`, und man erhält wortgleich Lemma Δ. Bei einer anderen Zählkonvention, in der Abstand-1-Paare ungeordnet gezählt werden, ist der letzte Term entsprechend zu verdoppeln. Insbesondere nicht die geradeneinfache Fassung als exakte Identität für das 340er-Array verwenden.

Diese Korrektur ist keine neue Spektralbedingung; sie ist die exakte allgemeine Umschreibung derselben Positivität.

### 1.3 Kontrollmessungen (Messung, exakt ganzzahlig)

Die beiden Mengen aus KERN-BELEGUNG-Gegenlese §5.3 wurden neu aus ihrer Definition erzeugt. Alle Projektionsbedeckungen, die Momentenformel, alle Delsarte-Gewichte sowie die direkte geordnete Paarzählung wurden geprüft.

| q | N | d | M₂,M₃,… | L | rechte Seite | E = T_n | A₁ |
|---:|---:|---:|---|---:|---:|---:|---:|
| 2 | 5 | 1 | 6, 4, 1 | 17 | 8 | 9 | 0 |
| 3 | 80 | 53 | 1050, 3130, 4685, 2809 | 11426 | −1404 | 12830 | 0 |

Die Werte stimmen vollständig mit der Gegenlese überein. Dabei ist `T_j=Σ_h A_h K_j(h)`; für `q=2` ergibt sich `(25,4,6,36,9)`, für `q=3` `(6400,10,40,80,80,12830)`.

Zusatzkontrolle aus demselben Lauf an den Originalarrays der Teilfrage 2:

| q | N | A₁ | L | korrigierte rechte Seite | E=T_n |
|---:|---:|---:|---:|---:|---:|
| 4 | 340 | 30 | 267120 | 184320 | 82800 |
| 5 | 4250 | 0 | 61468750 | 32031250 | 29437500 |

Die in der SPEKTRAL-KORANG-Abnahme festgehaltenen Abstand-1-Zählungen 30 und 0 werden damit (in geordneter Konvention) bestätigt. Es wird nicht behauptet, dass die dortige Identität (II) in allen Details erneut geprüft wurde; für das hier gestellte Gate genügt die obige direkte Gleichheit mit `K_n`.

## 2. Genau eine bedingte Positivitätsbedingung

### 2.1 Definition und Beweis von (G)

Wahl für diesen einen Durchgang: zwei parallele Gitter in einem gemeinsamen 3-Würfel, mit gemeinsam identifizierter Projektion auf ihre zwei freien Koordinaten, und mit tatsächlichem globalem Zelltyp. Keine Geradeneinfachheit, keine Körperstruktur.

Für `x∈[q]^n` sei `b_i(x)=1`, falls die i-Gerade durch x einen Punkt aus S enthält, sonst 0. Setze `t(x)=Σ_i b_i(x)`; bei `x∉S` ist dies der leere Zelltyp. Für eine 2-Fläche F der Richtungen i,j ist ihr Projektionsgitter `G_F=π_i(S∩F)×π_j(S∩F)` in der üblichen Lesart als Produkt der beiden Symbolmengen in den freien Koordinaten (hier bezeichnet π jeweils die Abbildung auf die betreffende einzelne freie Koordinate). Gleichwertig gilt `x∈G_F` genau dann, wenn `b_i(x)b_j(x)=1`.

Fixiere i<j, eine dritte Richtung c und alle Koordinaten außerhalb `{i,j,c}`. Dies bestimmt einen 3-Würfel Q. Für `a∈[q]` bezeichne F_a die i,j-Fläche in Q bei c=a. Identifiziere die F_a über ihre gemeinsamen freien Symbolkoordinaten (s,t). Definiere den Gitterprofilvektor `u_a∈{0,1}^(q²)` durch

`u_a(s,t) = [x∉S] [b_i(x)=b_j(x)=1] [t(x)=2]`,

wobei x die eindeutige Stelle in F_a über (s,t) ist. Das ist der Indikator der tatsächlich unverunreinigten leeren Gitterzellen. Der Typ ist im ganzen Array berechnet, nicht nur in F_a oder Q. Doppelgeraden sind zulässig.

Setze `H=(qI_q−J_q)⊗(qI_q−J_q)` und `g_ab=u_a^T H u_b`. **Einzige vorgeschlagene Bedingung (G):** für jede solche gemeinsame Konditionierung und jedes `a≠b` gilt

`g_ab² ≤ g_aa g_bb`.

**Beweis:** `H=q²(P_1⊗P_1)` ist PSD. Die beiden Vektoren `q(P_1⊗P_1)u_a` und `q(P_1⊗P_1)u_b` haben gewöhnliche Gram-Einträge `g_aa,g_ab,g_bb`. Cauchy–Schwarz liefert (G). Dies ist genau die Nichtnegativität der Zweier-Gram-Determinante. Alle Messungen unten betreffen diese eine Bedingung, nicht eine Leiter größerer Minoren.

Für den Code ohne Gleitkomma:

`(H u)(s,t)=q²u(s,t)−qΣ_v u(s,v)−qΣ_v u(v,t)+Σ_(v,w)u(v,w)`.

Das Kreuzmoment g_ab wird auf denselben Symbolkoordinaten berechnet; es ist nicht das Produkt zweier getrennt gemessener Momente. Im Gegensatz zu Δ wird zuerst anhand des tatsächlichen Zelltyps und der gemeinsamen Projektion konditioniert und danach quadriert.

### 2.2 Sind diese Daten nur ein umgeschriebenes Distanzmoment? (Beweis und Messung)

Nein, die **Daten** sind nicht aus `A_h` bestimmbar. Die Indikatoren der belegten Geraden sind Existenzfunktionen über ganze Fasern; der Typfilter verknüpft mehrere Geraden. Das unbedingte radiale Paarprofil erfasst diese Verknüpfungen nicht.

Ein expliziter Gegenzeuge (im Code durch kleine Aufzählung gefunden) besteht aus zwei echten `CA(7;2,4,2)`:

```
S  = {0000,0001,0010,0111,1010,1100,1111}
S' = {0000,0001,0010,0111,1011,1100,1111}
```

Beide haben dieselbe geordnete Distanzzählung `(7,8,16,16,2)`, also dieselben Delsarte-Momente aller Gewichte. Summiert man jedoch die Diagonaleinträge `g_aa` über alle in 2.1 beschriebenen Konditionierungen, erhält man 10 beziehungsweise 24. Das ist sogar ein über Orientierungen summiertes Unterscheidungsmerkmal; kein bloßer Wechsel einer Koordinatenbezeichnung. Bedeckung und die beiden Werte sind im Code geprüft.

Daraus folgt lediglich die Nichtbestimmbarkeit der Eingabemomente aus der radialen Verteilung; **nicht** die strikte Verschärfung eines konkret formulierten M3+-LP. Beide Mengen erfüllen selbstverständlich (G). Ein Modell, das diese Momente nur als frei wählbare Zusatzvariablen führt, kann durch PSD allein unbeeindruckt bleiben. Genau dies muss der Scheinkonto-Test entscheiden.

### 2.3 Negativkontrolle: Dreibein-Konto (Beweis)

Als Scheinkonto ist die in THEOREMS §4 (Satz A/A′, Lemma Z) verlinkte Dreibein-Struktur `𝔓_k` gewählt. Das Register enthält keine explizite numerische gemeinsame Momententabelle für ein globales M3+-Konto. Zur genauen Identifizierung des erlaubten Testkontos wurde deshalb die direkte Fundstelle `R3_TQ_LEMMA_Z_FABLE.md` §§2.2, 3.3, 4 nachgelesen. Dies ist die einzige zusätzliche CA-Repo-Lesestelle über die ausdrücklich genannten Dateien hinaus.

Dort ist `𝔓_k` ein global noch nicht realisierter Kandidat: Geradeneinfachheit, Nichtsingleton-Flächen als Teilpermutationen einheitlicher Größe m, feste Zahl k schwerer Flächen je belegtem Punkt, alle Gitterzellen Typ 2. Im relevanten Bereich `m≤q/2` sind die lokalen Dreibeine explizit realisierbar. Die übrigen Bedingungen sind keine bereits konstruierte globale Menge. Insbesondere sind die gemeinsamen 4-Würfel-Belegungen offen.

**(G) trennt den Dreibein-Mechanismus nicht.** Im expliziten Dreibein liegt in jeder der drei Flächenorientierungen genau eine schwere Fläche (Teilpermutation mit m Punkten), alle anderen Flächen sind Singletons. Eine Singleton-Fläche besitzt keine leere Gitterzelle: ihr Projektionsgitter ist genau der belegte Punkt. Also ist für jede der drei Orientierungen in Q höchstens einer der q Vektoren `u_a` von null verschieden. Für jedes `a≠b` ist damit `g_ab=0` und `g_aa g_bb=0`. Die Determinante in (G) ist identisch null.

Dieser Schluss gilt für jedes `2≤m≤q/2`, unabhängig von q, von der konkreten Symbolwahl und sogar davon, ob globale Fremdrichtungen den einzigen nichttrivialen Profilvektor ausdünnen. Für das reine Konto `𝔓_k`, das die Typ-2-Eigenschaft postuliert, ist der Vektor sogar genau der lokale Gitterzellenindikator. Es ist daher keine Trennung des Kontos auf der Ebene seiner realisierten Dreibein-Profile möglich.

**Abgrenzung:** (G) koppelt Gitter in einem gemeinsamen Q, nicht die Profile verschiedener Q über einen 4-Würfel. Der Test eines lokalen Dreibeins ist kein Nachweis globaler Existenz von `𝔓_k`. Die aufgeführten globalen Kontovariablen bestimmen insbesondere nicht die vollständige positionsgetreue Kopplung über alle benachbarten Q. Eine Verletzung des Kontos durch (G) ist nicht gezeigt; für seine vorgegebenen lokalen Dreibein-Zeugen ist sie sogar ausgeschlossen. Allgemein gilt: Wenn ein lokal realisierter Q mit seinen Typmasken als Eingabe zugelassen ist, ist seine Gram-Determinante automatisch nichtnegativ. Eine bloße Konfrontation echter lokaler Realisierungen mit dieser PSD-Bedingung kann den Übergang von lokalen Konten zu einer gemeinsamen globalen Realisierung nicht erzwingen. Es wird weder eine fiktive Kreuzmomentbelegung eingesetzt noch eine globale PSD-Erfüllbarkeit aller weiteren Kontobedingungen behauptet.

**Messung:** Konstruktion aus Lemma Z §2.2 mit A=B={1,…,m}, `a_1=0`, übrige a und b aus `{m+1,…,2m−1}` und Rest auf der Diagonale. Für `(q,m)=(4,2),(5,2),(6,2),(6,3),(8,4),(12,4),(12,6)` wurden Bedeckung, Geradeneinfachheit und (G) neu geprüft. Alle 618 Einzeltests (18+30+45+45+84+198+198) haben Determinante null. Der Fall (4,2) ist exakt der in der Gegenlese benutzte Zeuge. Im Doppel-Dreibein q=8 aus derselben Gegenlese wurden zwei disjunkte Symbolblöcke vereinigt: 84 Tests, davon 3 strikt positiv und 81 null, keine Verletzung. Bei lokalen Zeugen ist der Typ im vorhandenen 3-Würfel berechnet; die Beweisargumentation für einen einzigen schweren Schnitt bleibt auch bei einem unbekannten globalen Typfilter gültig.

**Status von Teilfrage 2(a): negativ, die geforderte Verletzung ist nicht erzielt.** Keine Ausweichbedingung. Nicht als erfolgreiches Moonshot-Gate weitergeben.

### 2.4 Positivkontrolle an den echten Arrays (Messung)

Originaldaten: `chrispbsmolen/ca-tools`, Commit [`0030f9bd97c2692e8de8254beb92e18f6b20a644`](https://github.com/chrispbsmolen/ca-tools/commit/0030f9bd97c2692e8de8254beb92e18f6b20a644), Dateien:

- [`table/arrays/CA_340_4_6_4.txt`](https://github.com/chrispbsmolen/ca-tools/blob/0030f9bd97c2692e8de8254beb92e18f6b20a644/table/arrays/CA_340_4_6_4.txt), Git-Blob `c448e1ce8a39a97db55b48f127800be76d17aec2`.
- [`table/arrays/CA_4250_5_7_5.txt`](https://github.com/chrispbsmolen/ca-tools/blob/0030f9bd97c2692e8de8254beb92e18f6b20a644/table/arrays/CA_4250_5_7_5.txt), Git-Blob `4f4858081773adae81940662b027aeaf4732611d`.

Bedingt wurde auf alle möglichen 3-Würfel und darin auf jede Wahl der zwei Gitterrichtungen, anschließend auf jedes ungeordnete Paar verschiedener c-Symbolwerte. Für den globalen Typ wurden alle n Achsen des vollständigen Arrays benutzt. Die Anzahl konditionierter Blöcke lautet `binom(n,2)(n−2)q^(n−3)`; Tests = Blöcke mal `binom(q,2)`. Alle 2-Flächen sind tatsächlich belegt (geprüft, nicht vorausgesetzt). Ganzzahlige NumPy-Auswertung ohne numerische Toleranz.

| Messgröße | CA(340;4,6,4) | CA(4250;5,7,5) |
|---|---:|---:|
| Saubere leere Gitterzellen, Summe über Orientierungen | 1941 | 23500 |
| Konditionierte Blöcke | 3840 | 65625 |
| Geprüfte Paare | 23040 | 656250 |
| Paare mit beiden positiven Diagonalen | 926 | 43875 |
| Paare mit Kreuzmoment ungleich null | 806 | 43875 |
| Negative Determinanten | **0** | **0** |
| Strikt positive Determinanten | 924 | 43875 |
| Null-Determinanten | 22116 | 612375 |
| Maximum der Determinante | 496 | 1495 |

Die beiden Kontrollen sind damit positiv; es handelt sich nicht bloß um immer verschwindende Kreuzmomente. Die Zahl der Tests sagt nichts über eine asymptotische untere Schranke.

**Datentransfer:** Der Container konnte `raw.githubusercontent.com` nicht direkt auflösen. Beide Originaldateien wurden deshalb über den GitHub-Lesezugriff eingelesen. Die q=4-Datei wird vollständig als Zeilenfolge im Prüfcode mitgeführt und ihr ursprünglicher Git-Blob-Hash erneut berechnet. Für q=5 wurde die Originalmenge beim Lesezugriff verlustfrei als 34 disjunkte Nebenklassen eines 125-elementigen Translationsstabilisators komprimiert. Dazu wurden alle Verschiebungen `k∈S−s_0` durch die exakte Mengenprüfung `S+k=S` gefiltert, eine Basis daraus aufgebaut und je bisher unbesuchter Nebenklasse ein Originalrepräsentant gewählt; `|K|=125`, die erzeugte Basis hat Spannweite 125 und die markierte Vereinigung enthält alle 4250 Originalpunkte. Diese Gleichheit ist eine Mengenprüfung, keine Annahme aus der Abnahme. Der Python-Code expandiert alle Nebenklassen und prüft Anzahl, Eindeutigkeit und zusätzlich die kanonischen FNV1a32-Prüfwerte beider Dateien, die beim Lesezugriff unabhängig gewonnen wurden (`5db70234`, `c1a300af`). FNV ist hier nur Übertragungsprüfung, nicht kryptographische Identifikation; für q=5 wird der ursprüngliche Git-Blob-Hash nicht aus der umsortierten Menge rekonstruiert. Die Reihenfolge der q=5-Zeilen wird nicht benötigt. Der Code ist vollständig selbständig, benötigt nur Python und NumPy, und verwendet keine externe Netzwerkabfrage zur Laufzeit.

## 3. Skalierung und Abbruch

**Beweis für (G):** Im ganzen expliziten Dreibein-Bereich `2≤m≤q/2` hat jede relevante Determinante Wert null. Insbesondere gilt dies auf jeder zulässigen Folge mit `m≈q/k`, festem `k≥3`. Die Skalierung der Profilnormen oder der Faktoren von q im Kern ändert die Gleichheit nicht. Damit liefert dieses Gate weder eine skalierende Trennung noch eine nachgewiesene Verbesserung einer festen Konstanten C in `d≤CB/q²`.

Satz U ist hier nur als Warnung einzuordnen: Er behandelt die spezielle FC-Lage vom Korang 4 und eine dortige Drei-Punkt-SDP-Methodengrenze. Er ist kein allgemeiner Unmöglichkeitssatz für bedingte Momente auf `[q]^(q+2)`; aus dem heutigen Negativbefund folgt ein solcher Satz ebenfalls nicht.

**Diagnose des Scheiterns:** Die Eingabemomente sind tatsächlich überradial, aber die konkret gewählte Positivität ist nur eine Konsequenz der gemeinsamen lokalen Realisierbarkeit eines Q. Was fehlt, ist ein überprüfbares Gesetz, das die konditionierten Profilvektoren verschiedener Q in *derselben* globalen Belegung fest miteinander verknüpft und dem Dreibein-Konto eine nichtfrei wählbare, verletzte gemeinsame Momentenbelegung aufzwingt. Diese Diagnose ist keine zweite vorgeschlagene Bedingung und kein neuer Beweis. Entsprechend der Abbruchregel endet der Auftrag hier.

## 4. Lesebasis und Status

Am oben genannten CA-Commit gelesen: Bestandsaufnahme §3 M2 (`docs/fernziel/R3_TQ_BESTANDSAUFNAHME_CHATGPT.md`), Fable KERN-BELEGUNG §2.3–2.4, Gegenlese KERN-BELEGUNG §§4–5, THEOREMS §4, SPEKTRAL-KORANG-Abnahme; zusätzlich die direkt verlinkte Lemma-Z-Fundstelle zum ausdrücklich beauftragten Dreibein-Konto (§§2.2, 3.3, 4). M3/M3+ und Satz O werden in ihrer Rolle als Paar-/lokale Methodengrenzen eingeordnet, nicht neu bewiesen; kein numerisches globales M3+-Scheinkonto wurde als unabhängig vollständig spezifiziert vorgefunden. Der Auftrag erlaubt alternativ das Dreibein-Konto, das hier gewählt wurde. Die tatsächliche Verletzung war das Erfolgskriterium und ist nicht eingetreten. Die Aussage „Scheinkonto bleibt auf dieser Ebene bestehen“ ist enger als „es gibt eine gemeinsame globale Realisierung“.

Ein Durchgang, eine Bedingung, keine SDP-/SAT-/Korang-Suche. Nur kleine endliche Aufzählung für den Nicht-Radialitätszeugen und exakte Messung vorgegebener Arrays. Keine Repo-Änderung. Kein behaupteter neuer asymptotischer Satz.

## 5. Vollständiger ausgeführter Prüfcode

Aufruf: `OPENBLAS_NUM_THREADS=1 python check.py > output.txt 2>&1`.

```python
import sys
from itertools import combinations, product
from collections import Counter
from math import comb
from hashlib import sha1
import numpy as np

Q4 = '''000000 000111 000222 000333 001001 001013 001112 001120 001223 001231 001302 001330 002020 002131 002202 002313 003023 003032 003103 003210 003321 010002 010023 010113 010130 010201 010220 010312 010331 011021 011132 011203 011310 012033 012100 012211 012322 013001 013010 013111 013120 013232 013303 013312 020031 020102 020213 020320 021030 021101 021212 021323 022003 022012 022110 022123 022221 022230 022301 022332 023022 023133 023200 023311 023330 030010 030121 030232 030303 031001 031022 031112 031130 031133 031200 031311 031332 032011 032023 032122 032233 032300 033031 033102 033213 033221 033320 100003 100031 100102 100213 100223 100320 101010 101121 101201 101232 101303 102022 102113 102130 102200 102311 102312 102333 103011 103122 103233 103300 110032 110103 110210 110321 111000 111111 111222 111333 112001 112013 112112 112120 112223 112231 112302 112330 113020 113131 113202 113313 120010 120110 120121 120201 120232 120303 120312 120330 121002 121023 121113 121130 121220 121312 121331 122021 122132 122203 122310 123033 123100 123211 123322 130022 130133 130200 130311 131031 131102 131213 131320 132030 132101 132212 132323 133003 133012 133110 133123 133221 133230 133301 133332 200003 200012 200110 200123 200221 200230 200301 200332 201022 201133 201200 201311 202031 202102 202213 202320 203030 203101 203212 203323 210011 210122 210233 210300 211001 211031 211102 211112 211120 211213 211322 212010 212023 212121 212232 212303 213022 213133 213200 213221 213311 213330 220020 220131 220202 220223 220313 221032 221103 221210 221321 221330 222000 222111 222222 222333 223001 223013 223112 223120 223231 223302 230033 230100 230211 230322 231010 231023 231121 231221 231232 231303 232002 232113 232130 232201 232220 232312 232331 233021 233132 233203 233310 300021 300132 300203 300310 301033 301100 301211 301322 302001 302010 302023 302121 302221 302232 302303 303002 303113 303130 303201 303220 303312 303331 310030 310101 310212 310323 311003 311012 311123 311221 311230 311301 311332 312022 312110 312133 312200 312311 313023 313031 313102 313213 313320 320003 320022 320133 320200 320311 321011 321110 321122 321201 321233 321300 322031 322102 322213 322312 322320 322330 323010 323121 323223 323232 323303 330001 330013 330112 330120 330223 330231 330302 330330 331020 331131 331202 331313 332032 332103 332210 332321 333000 333111 333222 333333'''
K5 = '0144100 0123400 1111100'
R5 = '0000000 0000023 0000042 0111134 0222204 0333301 0444403 0444412 0132420 0132442 0243031 0304114 0410201 0021313 0214322 0214340 0320433 0431024 0042101 0103210 0103243 0341202 0341221 0341240 0402332 0013444 0124011 0230113 0423120 0423142 0034230 0140304 0201441 0312013'

def parse(s):
    return [tuple(map(int, x)) for x in s.split()]

def fnv(rows):
    data = ''.join(''.join(map(str,x))+'\n' for x in sorted(rows))
    h=2166136261
    for b in data.encode():
        h=((h^b)*16777619)&0xffffffff
    return f'{h:08x}'

def array(q,n,S):
    S=list(S)
    assert len(S)==len(set(S))
    a=np.zeros((q,)*n,dtype=np.int64)
    a[tuple(np.array(S).T)]=1
    return a

def kraw(n,q,j,h):
    return sum((-1)**s*(q-1)**(j-s)*comb(h,s)*comb(n-h,j-s)
               for s in range(max(0,j-n+h),min(j,h)+1))

def delta(q,n,S):
    a=array(q,n,S); N=len(S); B=q**(n-2); d=N-B
    C=[]; M={}
    for r in range(n+1):
        z=0; m=0
        for axes in combinations(range(n),r):
            b=a.sum(axis=axes)
            z+=int((b*b).sum())
            if r>=2:
                assert np.all(b>=q**(r-2))
                assert int((b-q**(r-2)).sum())==d
                m+=int(((b-q**(r-2))**2).sum())
        C.append(z)
        if r>=2:
            M[r]=m
            assert z==comb(n,r)*(q**(n+r-4)+2*q**(r-2)*d)+m
    A=[]
    for h in range(n+1):
        A.append(C[h]-sum(comb(n-s,h-s)*A[s] for s in range(h)))
    assert sum(A)==N*N and A[0]==N and min(A)>=0
    T=[sum(A[h]*kraw(n,q,j,h) for h in range(n+1)) for j in range(n+1)]
    assert min(T)>=0
    E=sum((-1)**r*q**(n-r)*C[r] for r in range(n+1))
    L=sum((-1)**r*q**(n-r)*M[r] for r in M)
    R=(q-1)*B*B-2*B*d+q**(n-1)*A[1]
    assert E==T[n]==L-R
    print(f'DELTA q={q} n={n} N={N} d={d} ordered_A={A}')
    print(' C=',C,' M=',M,' Krawtchouk_unnormalized=',T)
    print(' L=',L,' corrected_R=',R,' E=',E,' ordered_dist1=',A[1])
    if N<=80:
        direct=Counter(sum(x!=y for x,y in zip(u,v)) for u in S for v in S)
        assert [direct[h] for h in range(n+1)]==A
        ed=sum((-1)**h*(q-1)**(n-h)*direct[h] for h in range(n+1))
        assert ed==E
        print(' independent ordered-pair kernel=',ed)
    return A

def grams(q,n,S,require_cover=True,verbose=True):
    a=array(q,n,S)
    lines=[a.sum(axis=i,keepdims=True)>0 for i in range(n)]
    t=sum(z.astype(np.int64) for z in lines)
    result=Counter(); min_det=None; max_det=0; trace=0
    for i,j in combinations(range(n),2):
        if require_cover:
            assert np.all(a.sum(axis=(i,j))>0)
        u=((a==0)&(t==2)&lines[i]&lines[j]).astype(np.int64)
        result['clean_cells_over_pairs']+=int(u.sum())
        for c in range(n):
            if c in (i,j): continue
            order=[r for r in range(n) if r not in (i,j,c)]+[c,i,j]
            v=u.transpose(order).reshape(-1,q,q,q)
            # Apply K_2=(qI-J) tensor (qI-J) to the shared plane.
            w=q*q*v-q*v.sum(axis=-1,keepdims=True)-q*v.sum(axis=-2,keepdims=True)+v.sum(axis=(-2,-1),keepdims=True)
            G=np.einsum('baxy,bdxy->bad',v,w)
            assert np.array_equal(G,G.transpose(0,2,1))
            di=np.diagonal(G,axis1=1,axis2=2)
            assert np.all(di>=0)
            trace+=int(di.sum()); result['conditioned_blocks']+=len(G)
            result['nonzero_diagonal']+=int(np.count_nonzero(di))
            for h,k in combinations(range(q),2):
                det=di[:,h]*di[:,k]-G[:,h,k]**2
                result['tested_pairs']+=len(det)
                result['both_profiles_nonzero']+=int(np.count_nonzero((di[:,h]>0)&(di[:,k]>0)))
                result['nonzero_cross']+=int(np.count_nonzero(G[:,h,k]))
                result['negative']+=int(np.count_nonzero(det<0))
                result['strict']+=int(np.count_nonzero(det>0))
                min_det=int(det.min()) if min_det is None else min(min_det,int(det.min()))
                max_det=max(max_det,int(det.max()))
    assert result['negative']==0
    if verbose:
        print(f'COND q={q} n={n} N={len(S)}',dict(result),'min_det=',min_det,'max_det=',max_det,'trace=',trace)
    return trace

def tripod(q,m):
    assert 2<=m<=q//2
    aa=[0]+list(range(m+1,2*m)); bb=list(range(m+1,2*m))
    S=[(k,k,0) for k in range(1,m+1)]
    S += [(a,0,s) for s,a in enumerate(aa,1)]
    S += [(0,b,m+r) for r,b in enumerate(bb,1)]
    S += [(s,s,s) for s in range(2*m,q)]
    return S

def collision():
    # Fixed finite test for non-radiality. First try genuine CA( N;2,4,2 ).
    q=2;n=4; universe=list(product(range(q),repeat=n))
    dmat=[[sum(x!=y for x,y in zip(u,v)) for v in universe] for u in universe]
    for N in (5,6,7,8):
        seen={}
        for ids in combinations(range(len(universe)),N):
            S=[universe[i] for i in ids]
            if any(len({(p[i],p[j]) for p in S})<4 for i,j in combinations(range(n),2)):
                continue
            hist=[N]+[0]*n
            for i,j in combinations(ids,2): hist[dmat[i][j]]+=2
            key=tuple(hist)
            tr=grams(q,n,S,verbose=False)
            if key in seen and seen[key][0]!=tr:
                old,oldids=seen[key]
                print('NONRADIAL same ordered distance histogram=',key,'traces=',old,tr)
                print(' witness1=', [''.join(map(str,universe[i])) for i in oldids])
                print(' witness2=', [''.join(map(str,universe[i])) for i in ids])
                return
            seen[key]=(tr,ids)
    print('NONRADIAL no collision in specified search')

if __name__=='__main__':
    print('Python',sys.version.split()[0],'NumPy',np.__version__)
    S2=parse('0000 0111 1011 1101 1110')
    S3=[p for p in product(range(3),repeat=5) if sum(p)%3==0 and any(p)]
    delta(2,4,S2);delta(3,5,S3)
    print('LOCAL TRIPODS (not global covering arrays)')
    for q,m in [(4,2),(5,2),(6,2),(6,3),(8,4),(12,4),(12,6)]:
        S=tripod(q,m);a=array(q,3,S)
        assert all(np.max(a.sum(axis=i))<=1 for i in range(3))
        assert len(S)==q+m-1
        assert all(np.all(a.sum(axis=ij)>0) for ij in combinations(range(3),2))
        assert grams(q,3,S)>=0
    S=tripod(4,2); double=S+[tuple(x+4 for x in p) for p in S]
    print('DOUBLE TRIPOD q=8');grams(8,3,double)
    print('REAL ARRAYS ca-tools 0030f9b')
    S4=parse(Q4)
    raw4=''.join(' '.join(map(str,p))+'\n' for p in S4).encode()
    blob=sha1(f'blob {len(raw4)}\0'.encode()+raw4).hexdigest()
    assert blob=='c448e1ce8a39a97db55b48f127800be76d17aec2'
    basis=parse(K5);reps=parse(R5)
    K={tuple(sum(c*b[i] for c,b in zip(cs,basis))%5 for i in range(7)) for cs in product(range(5),repeat=3)}
    assert len(K)==125
    S5=[tuple((x+y)%5 for x,y in zip(r,k)) for r in reps for k in K]
    assert len(set(S5))==4250
    for q,n,S,expected in [(4,6,S4,'5db70234'),(5,7,S5,'c1a300af')]:
        assert fnv(S)==expected
        print('input q=',q,'rows=',len(S),'canonical FNV1a32=',fnv(S))
        delta(q,n,S);grams(q,n,S)
    collision()
    print('ALL CHECKS PASSED (no global separation claimed)')

```

## 6. Unveränderte Rohausgabe (stdout und stderr)

```text
Python 3.13.5 NumPy 2.3.5
DELTA q=2 n=4 N=5 d=1 ordered_A=[5, 0, 12, 8, 0]
 C= [5, 20, 42, 52, 25]  M= {2: 6, 3: 4, 4: 1}  Krawtchouk_unnormalized= [25, 4, 6, 36, 9]
 L= 17  corrected_R= 8  E= 9  ordered_dist1= 0
 independent ordered-pair kernel= 9
DELTA q=3 n=5 N=80 d=53 ordered_A=[80, 0, 1580, 1580, 2370, 790]
 C= [80, 400, 2380, 7120, 10670, 6400]  M= {2: 1050, 3: 3130, 4: 4685, 5: 2809}  Krawtchouk_unnormalized= [6400, 10, 40, 80, 80, 12830]
 L= 11426  corrected_R= -1404  E= 12830  ordered_dist1= 0
 independent ordered-pair kernel= 12830
LOCAL TRIPODS (not global covering arrays)
COND q=4 n=3 N=5 {'clean_cells_over_pairs': 6, 'conditioned_blocks': 3, 'nonzero_diagonal': 3, 'tested_pairs': 18, 'both_profiles_nonzero': 0, 'nonzero_cross': 0, 'negative': 0, 'strict': 0} min_det= 0 max_det= 0 trace= 60
COND q=5 n=3 N=6 {'clean_cells_over_pairs': 6, 'conditioned_blocks': 3, 'nonzero_diagonal': 3, 'tested_pairs': 30, 'both_profiles_nonzero': 0, 'nonzero_cross': 0, 'negative': 0, 'strict': 0} min_det= 0 max_det= 0 trace= 102
COND q=6 n=3 N=7 {'clean_cells_over_pairs': 6, 'conditioned_blocks': 3, 'nonzero_diagonal': 3, 'tested_pairs': 45, 'both_profiles_nonzero': 0, 'nonzero_cross': 0, 'negative': 0, 'strict': 0} min_det= 0 max_det= 0 trace= 156
COND q=6 n=3 N=8 {'clean_cells_over_pairs': 18, 'conditioned_blocks': 3, 'nonzero_diagonal': 3, 'tested_pairs': 45, 'both_profiles_nonzero': 0, 'nonzero_cross': 0, 'negative': 0, 'strict': 0} min_det= 0 max_det= 0 trace= 324
COND q=8 n=3 N=11 {'clean_cells_over_pairs': 36, 'conditioned_blocks': 3, 'nonzero_diagonal': 3, 'tested_pairs': 84, 'both_profiles_nonzero': 0, 'nonzero_cross': 0, 'negative': 0, 'strict': 0} min_det= 0 max_det= 0 trace= 1008
COND q=12 n=3 N=15 {'clean_cells_over_pairs': 36, 'conditioned_blocks': 3, 'nonzero_diagonal': 3, 'tested_pairs': 198, 'both_profiles_nonzero': 0, 'nonzero_cross': 0, 'negative': 0, 'strict': 0} min_det= 0 max_det= 0 trace= 3024
COND q=12 n=3 N=17 {'clean_cells_over_pairs': 90, 'conditioned_blocks': 3, 'nonzero_diagonal': 3, 'tested_pairs': 198, 'both_profiles_nonzero': 0, 'nonzero_cross': 0, 'negative': 0, 'strict': 0} min_det= 0 max_det= 0 trace= 4860
DOUBLE TRIPOD q=8
COND q=8 n=3 N=10 {'clean_cells_over_pairs': 12, 'conditioned_blocks': 3, 'nonzero_diagonal': 6, 'tested_pairs': 84, 'both_profiles_nonzero': 3, 'nonzero_cross': 3, 'negative': 0, 'strict': 3} min_det= 0 max_det= 9984 trace= 600
REAL ARRAYS ca-tools 0030f9b
input q= 4 rows= 340 canonical FNV1a32= 5db70234
DELTA q=4 n=6 N=340 d=84 ordered_A=[340, 30, 2574, 19372, 29678, 43482, 20124]
 C= [340, 2070, 7824, 36768, 108638, 173440, 115600]  M= {2: 1464, 3: 2848, 4: 6878, 5: 10624, 6: 7056}  Krawtchouk_unnormalized= [115600, 160, 3408, 25920, 169136, 995616, 82800]
 L= 267120  corrected_R= 184320  E= 82800  ordered_dist1= 30
COND q=4 n=6 N=340 {'clean_cells_over_pairs': 1941, 'conditioned_blocks': 3840, 'nonzero_diagonal': 4344, 'tested_pairs': 23040, 'both_profiles_nonzero': 926, 'nonzero_cross': 806, 'negative': 0, 'strict': 924} min_det= 0 max_det= 496 trace= 74420
input q= 5 rows= 4250 canonical FNV1a32= c1a300af
DELTA q=5 n=7 N=4250 d=1125 ordered_A=[4250, 0, 59250, 651000, 1943500, 5056750, 6532250, 3815500]
 C= [4250, 29750, 148500, 1096000, 5288750, 15475000, 25406250, 18062500]  M= {2: 35625, 3: 155375, 4: 585625, 5: 1365625, 6: 1890625, 7: 1265625}  Krawtchouk_unnormalized= [18062500, 593750, 4000000, 0, 937500, 33031250, 245968750, 29437500]
 L= 61468750  corrected_R= 32031250  E= 29437500  ordered_dist1= 0
COND q=5 n=7 N=4250 {'clean_cells_over_pairs': 23500, 'conditioned_blocks': 65625, 'nonzero_diagonal': 68750, 'tested_pairs': 656250, 'both_profiles_nonzero': 43875, 'nonzero_cross': 43875, 'negative': 0, 'strict': 43875} min_det= 0 max_det= 1495 trace= 1755000
NONRADIAL same ordered distance histogram= (7, 8, 16, 16, 2) traces= 10 24
 witness1= ['0000', '0001', '0010', '0111', '1010', '1100', '1111']
 witness2= ['0000', '0001', '0010', '0111', '1011', '1100', '1111']
ALL CHECKS PASSED (no global separation claimed)
```
