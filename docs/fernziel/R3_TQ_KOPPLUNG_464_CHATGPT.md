Außerhalb der Stufen, ungeprüft, kein Status.

# CA-Moonshot: eine gemeinsame Würfelbilanz für CAN(4,6,4)

**Datum:** 15.12.2026. **Lesestand:** `Justus42/covering-arrays-theory`, `main` bei [`16393cbaa1ca3f55171ded1177c8c9063d88a609`](https://github.com/Justus42/covering-arrays-theory/commit/16393cbaa1ca3f55171ded1177c8c9063d88a609). Alle Repo-Zugriffe lesend, Dateien auf diesem Commit fixiert. Keine Änderung, kein Lean, kein PR. Rechenmodus: exakte Ganzzahlarithmetik, deterministische Enumeration ausschließlich kleiner lochfreier Dreischnitte, kein Zufall und keine Suche nach vollständigen Arrays.

## 0. Ergebnis und Prüfauftrag für Claude

**Beweiskandidat (Handbeweis mit vollständiger endlicher Restprüfung):**

$$\boxed{\operatorname{CAN}(4,6,4)\ge 293.}$$

Die belegte Ausgangsuntergrenze ist 285, die nachgezählte Obergrenze 328. Die Verbesserung beträgt **acht Zeilen**; die verbleibende Lücke ist 35. Kein Optimalitätsanspruch. Der Beweis gilt für beliebige Arrays, ohne Klasse (a), ohne Geradeneinfachheit, ohne lineare oder lateinische Hülle und ohne Minimalitätsannahme außer dem erlaubten Weglassen identischer Zeilen.

Der Gewinn liegt in einer gemeinsamen lokalen Abschätzung von Flächendefizit, Dreifachanschlüssen und Geradenwiederholungen, bevor über die sich überlappenden Schnitte summiert wird. Für jeden lochfreien Dreischnitt C bei q=4 ergibt sich

$$\boxed{5Z_C+10T_C-8r_C\ge20k_C.}\tag{J4}$$

Hier ist $r_C$ die Zahl der Geradenwiederholungen (Überschuss über eine Zeile je belegter Gerade), nicht die Zahl der Paare auf Geraden. Das negative Vorzeichen ist wesentlich. Globale Wiederholungen werden in den Schnitten mit exakt bekannter Mehrfachheit wiederverwendet; daraus folgt $Z+G-4R\ge20d$ und anschließend $21d\ge768$.

**Prüfpriorität:** (i) die lokale Identität (I) und das Vorzeichen von $r_C$; (ii) die Vollständigkeit der endlichen Reduktion für $k_C=1,\ldots,5$; (iii) die drei Mehrfachzählungen und die globale Bilanz (B). Der neue Beweis benutzt das alte numerische Ergebnis $\rho_4=1$ nicht als Voraussetzung. Die Positivkontrolle wurde am expliziten CA(328;4,6,4) vollständig und mit zwei Implementierungen gerechnet.

## 1. Zellwahl und Quellenprüfung

Einzige bearbeitete Zelle: $(t,k,v)=(4,6,4)$, also erste offene kleine Diagonale $t=q$, $k=q+2$.

- $q=2$ ergibt den bekannten binären Stärke-2-Wert 5 (vier binäre Spalten, Kleitman–Spencer/Katona; auch elementar durch die maximale paarweise qualitativ unabhängige Familie auf vier bzw. fünf Zeilen).
- Für $q=3$ ist CAN(3,5,3)=33 bereits entschieden: japanischer SAT-Bericht, *Journal of the Japanese Society for Artificial Intelligence* 25(1), Januar 2010, S. 127–128, [Volltext](https://da.lib.kobe-u.ac.jp/da/kernel/90001267/90001267.pdf#page=8), §3.4, Tabelle 3. Dort für k=5, g=3: 32 UNSAT, 33 SAT. Tabelle im Seitenbild kontrolliert. Daher wäre 32→33 kein neuer Fortschritt.
- Für q=4 dokumentiert das Satzregister 285, für q=5 bereits 3372 bei oberer Schranke 4250. Die q=4-Zelle bietet damit eine deutlich kleinere belegte Lücke als diese nächste Diagonalzelle. Ich habe nicht für sämtliche großen q die absoluten Lücken ermittelt; die Wahl ist nachprüfbar und auf die kleine offene Zelle beschränkt. Keine Ausweichzelle bei t=q−1 bearbeitet.

### 1.1 Untergrenze L=285

Quellen, jeweils am fixierten Lesestand:

1. [`docs/THEOREMS.md`, §4, Zeile 90, „ρ_q exakt (A3)“](https://github.com/Justus42/covering-arrays-theory/blob/16393cbaa1ca3f55171ded1177c8c9063d88a609/docs/THEOREMS.md#L90): q=4,5,6 mit $\rho_q=1$; CAN-Untergrenzen 285, 3372, 49410.
2. [`docs/fernziel/R3_TQ_RHO_EXAKT.md`, Ergebnis, §§1–2](https://github.com/Justus42/covering-arrays-theory/blob/16393cbaa1ca3f55171ded1177c8c9063d88a609/docs/fernziel/R3_TQ_RHO_EXAKT.md): genaue Tabelle, Beschreibung der vollständigen Aufzählung mit Reduktionen R1–R3b, q=4-Minimierer und Zertifikatsbeschreibung. Der Bericht weist der Folgerung B von M6 zu; die Registerzeile vermerkt zugleich, dass die Rechnung noch nicht abgenommen ist. Diese Unterscheidung bleibt bestehen. Das alte Zertifikat wurde hier nicht komplett erneut ausgeführt.
3. [`docs/fernziel/R3_TQ_M3_KONSTANTE_CHATGPT.md`, §2, (M4)–(M6)](https://github.com/Justus42/covering-arrays-theory/blob/16393cbaa1ca3f55171ded1177c8c9063d88a609/docs/fernziel/R3_TQ_M3_KONSTANTE_CHATGPT.md): allgemeine Formel. Mit q=4, n=6, J=15, $B=256$, $g_q=\rho_q/3=1/3$, $\theta_q=17/25$, $\widehat\Gamma_q=47/75$ ist der Nenner $60(1-47/75)+5=137/5$. Also $d\ge\lceil768\cdot5/137\rceil=29$, N≥285. Die Zahl ist damit aus den Quellen reproduziert, keine Verwechslung mit einer Modellgrenze.
4. [`docs/fernziel/boden/BODEN_ABGLEICH.md`](https://github.com/Justus42/covering-arrays-theory/blob/16393cbaa1ca3f55171ded1177c8c9063d88a609/docs/fernziel/boden/BODEN_ABGLEICH.md) ist älter (08.12.): 257 als damaliger ca-tools-Boden, 278 aus B2. Die ältere Literaturkarte meldet für diese Zelle 257; sie ist nicht die aktuelle interne Untergrenze.

Ich habe im Satzregister keine stärkere bereits belegte allgemeine Zahl für diese Zelle gefunden. Eine ergänzende öffentliche Stichwortsuche ergab keine stärkere Zahl; keine erschöpfende aktuelle Literatur- oder ca-tools-Tabellenprüfung. Daher **Verbesserung gegenüber dem am Lesestand belegten internen Ausgangswert**, kein Prioritätsanspruch gegenüber unbekannter Literatur.

### 1.2 Obergrenze U=328, konkrete Konstruktion

Die ältere [`SATZ_T_MESSUNG.md`, §Arrays](https://github.com/Justus42/covering-arrays-theory/blob/16393cbaa1ca3f55171ded1177c8c9063d88a609/docs/fernziel/messung/SATZ_T_MESSUNG.md) nennt 340 als verfügbare ca-tools-Datei am dortigen Tabellencommit `0030f9bd97c2692e8de8254beb92e18f6b20a644`; 328 war dort eine abgeleitete Zeile ohne Datei. Im **jetzigen eigenen Repo** ist hingegen das explizite nachoptimierte Array vorhanden:

[`scripts/fernziel/nachopt464/out/CA_328_4_6_4_start_c0.txt`](https://github.com/Justus42/covering-arrays-theory/blob/16393cbaa1ca3f55171ded1177c8c9063d88a609/scripts/fernziel/nachopt464/out/CA_328_4_6_4_start_c0.txt).

Git-Blob `94c6fe53e0546f4f3d042d035a817f3694ed6635`, SHA256 `2a16c13d2d32b08af0ed0071c335db1607d84f08557d1a3378e52df33d25d079`. Letzterer steht auch in [`docs/fernziel/claude/R3_TQ_KRITERIUM_B_FABLE.md`, §7](https://github.com/Justus42/covering-arrays-theory/blob/16393cbaa1ca3f55171ded1177c8c9063d88a609/docs/fernziel/claude/R3_TQ_KRITERIUM_B_FABLE.md#L146). Vollständiger Inhalt gelesen; lokaler Nachbau der Dateibytes ergibt beide Hashes. Eigene Prüfung: 328 verschiedene Zeilen, bei allen 15 Viererspaltenmengen jeweils exakt 256 verschiedene projizierte Tupel, somit kein Loch. Die Obergrenze ist durch diese Punktliste bewiesen; nicht bloß eine Tabellenangabe. Dass dies weltweit die kleinste aktuelle Obergrenze ist, wird nicht behauptet. Das Ausgangsintervall ist [285,328].

## 2. Anschluss an Lemma R, MF2 und Naben/Lochschnitt

Lesung: Satzregister §4 (insbesondere Lemma R, K3′, Nr. 104–112, 137, 202/203/206, 211–213), [`R3_TQ_ABNAHME_2_CLAUDE.md`, Nachträge 49–55](https://github.com/Justus42/covering-arrays-theory/blob/16393cbaa1ca3f55171ded1177c8c9063d88a609/docs/fernziel/R3_TQ_ABNAHME_2_CLAUDE.md#L340) sowie die in §1 genannten M3-Quellen und die Wiederholungszerlegung [`R3_TQ_3D_REICHWEITE_CHATGPT.md`, §3.1 (17)–(18)](https://github.com/Justus42/covering-arrays-theory/blob/16393cbaa1ca3f55171ded1177c8c9063d88a609/docs/fernziel/R3_TQ_3D_REICHWEITE_CHATGPT.md).

| Baustein | Geltungsbereich / Übernahme |
|---|---|
| Lemma R, Registerzeile 106 (Reduktion der Ordnungsfrage) | Echte Mengen allgemein. Wertvolle Flächen haben große Projektionen und kleinen harmonischen leeren Gittertyp. $\Delta=\omega(q^{q-2})$ genau dann, wenn ihr Überschussanteil im Fenster gegen null geht. Als Motivation, nicht als Hypothese des Beweises. Nicht mit dem anderen Lemma R über rein schwere Designs in lateinischen Hüllen (Nachtrag 39, Nr. 175, C) verwechseln. |
| Nr. 212, MF2; Nachträge 53/54 | B in Klasse (a), $q\ge8$ für die Konstante 439: $d\ge q^{q-2}\sqrt{q/(LU)}/439$. Jede Fläche voll oder höchstens L Punkte, $U\le M\le L$. Diese Voraussetzungen sind NICHT für beliebige Arrays gerechtfertigt und ohnehin ist q=4 außerhalb der expliziten Schranke. Keine Verwendung. |
| Nr. 202/203; Nachträge 49/51 | Kern/Nabe spaltenabhängig; mittlere Zahl von Naben-Spalten ≤2C+o(1), keine Konzentrationsbehauptung. Nabenpreis mit Ausnahmemenge höchstens $4(q+1)d/\theta$; diese Zeilen in mehr als $\theta(q+2)/4$ Überschussflächen. Ein echter alternativer Nabenzweig, nicht ausgeschlossen. |
| Nr. 206, 211; Nachträge 51/55 | Nabenbewusste Implikation nur mit zulässiger verborgener Farbe; Nr. 211 B unter der Klassenbedingung aus #383, bei Verletzung von F_M mindestens halbe Masse auf Flächen mit mehr als $\mu q/(33C)$ Punkten **einer Farbe** (q≥32 für die Konstante), weniger als q/2+1. Nur notwendige Bedingung, kein Ausschluss. Nicht auf unsere ungefilterten Schnitte übertragen. |
| Nr. 215–218, Nachtrag 55 | Über Klasse (a) hinaus: Lastteilung für fast volle Flächen (C), Fensterfolgerung geradeneinfach (C), lokale Speicheraussage (C). Nicht als bewiesene allgemeine Eingänge benutzt. |
| Periodische Quotienten, lineare / lateinische Hülle | Kein Teil des Angriffs. Der Grundraum ist lediglich das kartesische Produkt von Alphabeten. |

Die neue Kopplung benutzt nur Koordinatenschnitte, dieselben Zeilen in ihren Überlappungen und nichtnegative Zählgrößen. Sie benötigt weder eine Einbettung in eine Hülle noch eine Verteilung von Naben, Kernfarben oder vollen Flächen. Das ist die wichtigste Abgrenzung.

## 3. Handbeweis: lokale Konten und Überlappung

Sei A die Menge unterschiedlicher Zeilen eines beliebigen CA mit sechs Spalten, Alphabet $[4]=\{0,1,2,3\}$ und Stärke 4. Setze $N=|A|=256+d$. Jede Koordinaten-2-Fläche (vier fixierte Koordinaten, zwei freie) enthält mindestens eine Zeile. Falls ein Array identische Zeilen hat, werden diese gestrichen; die Überdeckung bleibt erhalten. Ein Beweis für Mengen liefert daher dieselbe Untergrenze für Arrays mit Wiederholung.

### 3.1 Flächen, Geraden, Dreischnitte

Für eine 2-Fläche F seien $m_F=|A\cap F|$, $a_F,b_F$ die Anzahlen der in beiden freien Koordinaten auftretenden Werte. Definiere

$$\delta_F=4(m_F-1)-(a_Fb_F-m_F)=5m_F-4-a_Fb_F.$$

Es gilt $\delta_F\ge0$: für m≤4 ist $ab\le m^2$ und $5m-4-m^2=(m-1)(4-m)$, für m≥4 ist $ab\le16$ und $5m-20\ge0$. Definiere die Geradenwiederholung auf einer beliebigen Achsgeraden $\ell$ als $r(\ell)=(|A\cap\ell|-1)_+$. Global sei $R=\sum_\ell r(\ell)$.

Ein Dreischnitt C hat drei freie Koordinaten und drei fixierte. Er ist mit $[4]^3$ identifiziert, enthält $m_C=4+k_C$ Zeilen und trifft alle zwölf Ebenen (3 Richtungen × 4 Werte); $k_C\ge0$. Die lokalen Konten:

- $Z_C=\sum_{F\subset C}\delta_F$ (zwölf Flächen),
- $r_C=\sum_{\ell\subset C}r(\ell)=3m_C-\sum_{i=1}^3|\pi_i(A\cap C)|$, wobei $\pi_i$ eine freie Koordinate löscht,
- $D_C(w)$ = Anzahl belegter Achsgeraden des Schnitts durch einen **unbelegten** Punkt $w\in C\setminus A$,
- $V_j(C)=\#\{w\in C\setminus A:D_C(w)=j\}$, insbesondere $T_C=V_3(C)$.

Alle Größen sind ganzzahlig; $r_C$ zählt Wiederholungen, keine Paare. Wir benutzen keine Annahme über Flächenbesetzungen.

### 3.2 Exakte lokale Identität (I)

Jede belegte Gerade mit s Zeilen hat 4−s unbelegte Punkte. Die Anzahl belegter Geraden ist $3m_C-r_C$. Zählung der Anschlüsse an Außenpunkte ergibt

$$V_1+2V_2+3V_3=4(3m_C-r_C)-3m_C=9m_C-4r_C.$$

Zwei verschiedene belegte Geraden durch einen unbelegten Punkt liegen in genau einer 2-Fläche; in dieser sind die Kreuzungen der belegten Zeilen- und Spaltenwerte außerhalb A genau $ab-m$. Also $X_C=V_2+3V_3=\sum_{F\subset C}(a_Fb_F-m_F)$. Jede der drei Orientierungen hat den Flächenüberschuss k_C, also $Z_C=12k_C-X_C$. Einsetzen ergibt

$$\boxed{2(Z_C+2T_C)=15k_C-36+4r_C+V_1+V_3.}\tag{I}$$

Äquivalent:

$$5(Z_C+2T_C)-8r_C-20k_C=\frac{35k_C-180+4r_C+5V_1+5V_3}{2}.\tag{I'}$$

Damit ist (J4) für **jedes $k_C\ge6$** unmittelbar bewiesen, da $35k_C-180\ge30$ und alle anderen Terme nichtnegativ sind. Für k_C=0 liegt in jeder Ebene genau ein Punkt; jede Koordinate ist eine Permutation der vier Zeilen, alle Geraden einfach, $r_C=Z_C=T_C=0$. Der Rest $1\le k_C\le5$ besteht aus lochfreien Mengen mit fünf bis neun Punkten; er wird in §4 vollständig geprüft. Keine Vollsuche im Raum $[4]^6$.

### 3.3 Zwei konkret überlappende Schnitte: gemeinsame Zeilen und Last

Wähle eine 2-Fläche F mit freien Achsen i,j. Wähle zwei verschiedene weitere Achsen h,l und die beiden Dreischnitte C,C′, die F enthalten und freie Achsen {i,j,h} bzw. {i,j,l} haben. Dann $C\cap C'=F$ (als Mengen im vollen Koordinatenraum). Die mehrfach belegte Fläche F besteht in beiden Schnitten aus **denselben** $m_F$ Zeilen, nicht aus zwei isomorphen, unabhängig verteilbaren Flächen. Insbesondere zählt ihr Überschuss $m_F-1$ jeweils in beiden Schnittüberschüssen: $k_C,k_{C'}\ge m_F-1$. Auch alle Geraden in F haben identische Zeilen und identische Wiederholungen in C und C′. Andere Flächen der beiden Schnitte können nur innerhalb F gemeinsame Zeilen besitzen (ihr Schnitt ist dann eine Teilfläche von F, insbesondere eine Gerade oder ein Punkt oder leer). Es gelten exakt

$$|A\cap(C\cup C')|=m_C+m_{C'}-m_F,$$

$$r_C+r_{C'}=r_{\cup}+r_F,\quad r_F=\sum_{\ell\subset F}r(\ell),$$

wobei $r_{\cup}$ die Summe über die Vereinigung der in C bzw. C′ liegenden Achsgeraden bezeichnet (jede Gerade einmal). Es wird keine Gerade gezählt, die lediglich Punkte in der Vereinigung besitzt, aber nicht vollständig in einem Schnitt liegt.

Addition von (J4) ergibt die **gemeinsame Schnittungleichung**

$$\boxed{5(Z_C+Z_{C'})+10(T_C+T_{C'})\ge20(k_C+k_{C'})+8r_{\cup}+8r_F.}\tag{Paar}$$

Der letzte Term ist die exakte Last aus der Überlappung, zusätzlich zur Last der verschiedenen Geraden. Er bleibt bestehen, obwohl die tragenden Zeilen identisch sind. Die Defizite von F werden ebenfalls in beiden Schnitten gezählt, weil dieselbe Fläche beide enthält. Die Formel ist keine Behauptung, dass alle sonstigen Flächen der Schnitte dieselben Zeilen hätten. Für das Summieren muss weder F voll noch geradeneinfach sein.

**Was hier über getrennte Abschätzungen hinausgeht:** M6 mit $\rho_4=1$ benutzt $Z_C+2T_C\ge4k_C$ und erst danach die allgemeine, separate Wiederholungsschranke (18), $Z\ge(25/2)R$. (J4) lässt dagegen im selben lokalen Kontobudget **gleichzeitig** einen Preis von $8r_C/5$ neben der unverkleinerten Grundlast $4k_C$ stehen. Der gemeinsame Preis darf erst nach Berücksichtigung der Überlappungsvielfachheit global verrechnet werden. Es ist eine gepreiste Einzelschnittungleichung plus exakte Überlappungskopplung; keine vollständige Klassifikation kompatibler Schnittpaare. Dieser Unterschied ist wichtig für die spätere Beurteilung von Lemma Z.

## 4. Vollständige kleine Restprüfung zu (J4)

Für $k_C\in\{1,2,3,4,5\}$ hat die Menge m=4+k_C≤9 Punkte. Ordne die vier x-Ebenen nach fallender Besetzung. Alle sind nichtleer; die sortierten Besetzungen sind genau die positiven ganzzahligen Partitionen von m in vier Teile:

| k_C | Ebenengrößen (absteigend) |
|---:|---|
| 1 | (2,1,1,1) |
| 2 | (3,1,1,1), (2,2,1,1) |
| 3 | (4,1,1,1), (3,2,1,1), (2,2,2,1) |
| 4 | (5,1,1,1), (4,2,1,1), (3,3,1,1), (3,2,2,1), (2,2,2,2) |
| 5 | (6,1,1,1), (5,2,1,1), (4,3,1,1), (4,2,2,1), (3,3,2,1), (3,2,2,2) |

Eine Ebenenbesetzung wird als 16-Bit-Maske des y-z-Quadrats dargestellt. Die erste Ebene wird durch unabhängige Permutationen der y- und z-Werte in die kleinste Maske ihrer Bahn unter $S_4\times S_4$ gebracht. Das ist eine **globale** Umbenennung der Werte, also werden die übrigen Ebenen mit derselben Umbenennung transformiert. Danach laufen die drei anderen Ebenen über sämtliche Masken ihrer jeweiligen Größe. Kein Stabilisatorfilter, kein Ausschluss gleich großer Ebenen. Die übrigen y- und z-Ebenen müssen alle nichtleer sein. Diese Reduktion trifft somit jede lochfreie Menge mindestens einmal bis auf erlaubte Symmetrie (Überzählungen sind unschädlich). Die Masken aller Größen 1 bis 6 und ihre kanonischen Vertreter werden vollständig generiert; keine vorgegebenen Kataloge und kein Optimierungslöser.

Berechnet wird der kleinste ganzzahlige Wert $M(k)=\min(5Z_C+10T_C-8r_C)$ unter genau diesen Bedingungen. Für T_C werden alle Dreiecke im dreiteiligen Projektionsgraphen gezählt und die m vorhandenen Punkte abgezogen. Jedes Dreieck entspricht genau einem Tripel mit allen drei belegten Achsgeraden. Das ist äquivalent zur Definition aus §3.1. Die drei Paarprojektionen liefern die Zahl belegter Geraden und sämtliche Projektionsgrößen der zwölf Ebenen. Code vollständig in Anhang A.

| k_C | gezählte zulässige reduzierte Mengen (nicht Bahnen) | Minimum M(k_C) | Soll 20k_C | Reserve |
|---:|---:|---:|---:|---:|
|1|540|30|20|10|
|2|15 849|40|40|0|
|3|249 172|60|60|0|
|4|3 220 509|91|80|11|
|5|12 808 552|112|100|12|

**Ergebnis:** alle fünf Minima erfüllen (J4); zusammen mit (I′) ist der lokale Beweis vollständig. Die endliche Rechnung ist ein exhaustiver Nachweis nach expliziter Symmetriereduktion, kein DRAT- oder Lean-Zertifikat. Eine unabhängige Neuimplementierung der Enumeration wäre die passende Gegenlese. Die zwei Nullreserven zeigen zugleich, dass der Koeffizient 4 vor k_C für diese lokale Abschätzung nicht weiter erhöht werden kann, solange der Wiederholungspreis 8/5 fest bleibt. Die Minimierer werden als 64-Bit-Masken in der Rohausgabe angegeben.

## 5. Globale Summation und Ausschluss von 285 (sogar bis 292)

Sei $Z=\sum_F\delta_F$ über alle 2-Flächen. Für $w\notin A$ sei $t(w)$ die Anzahl belegter Achsgeraden durch w in der vollen sechsdimensionalen Umgebung. Definiere

$$X=\sum_{w\notin A}\binom{t(w)}2,\quad G=\sum_{w\notin A}\left[\binom{t(w)}2-(t(w)-1)_+\right],\quad H_0=\#\{w\notin A:t(w)=0\}.$$

Für t≥1 ist der Summand von G gleich $(t-1)(t-2)/2$, für t=0 gleich null. Alle sind nichtnegativ. Die folgenden Mehrfachheiten sind exakt; man kann sie aus der Überlappungsstruktur ableiten, ohne statistische oder Symmetrieannahmen an A:

1. Jede der 15 Orientierungen der 2-Flächen partitioniert A, daher $\sum_{F\text{ einer Orientierung}}(m_F-1)=d$ und $Z+X=4\cdot15d=60d$.
2. Jede der 20 Dreischnittorientierungen partitioniert A in $4^3=64$ Schnitte. $\sum_C k_C=20d$.
3. Jede 2-Fläche liegt in exakt vier Dreischnitten (eine weitere freie Achse aus vier). $\sum_C Z_C=4Z$.
4. Jede Achsgerade liegt in exakt $\binom52=10$ Dreischnitten (zwei weitere freie Achsen). Dieselben Zeilen erzeugen in jedem genau dieselbe Wiederholung. $\sum_C r_C=10R$. Dies ist die entscheidende globale Verrechnung der wiederverwendeten Last.
5. Ein unbelegter Punkt w mit t belegten Richtungen erzeugt einen Dreifachanschluss in exakt $\binom t3$ Dreischnitten durch ihn. Daher $\sum_C T_C=\sum_{w\notin A}\binom{t(w)}3\le2G$, denn $\binom t3=(t/3)\binom{t-1}2\le2\binom{t-1}2$ für t≤6 (t=0,1,2 separat trivial).

Als direkte Paar-Summation: Jede 2-Fläche besitzt vier Erweiterungsdreischnitte, also sechs ungeordnete Paare. Es gibt $15\cdot4^4\cdot6=23040$ Paare, und jeder Dreischnitt liegt in $12\cdot3=36$ Paaren. Damit summiert (Paar) zu genau 36-mal (J4) über alle Dreischnitte; bei der gemeinsamen Wiederholungslast wird $r_{\cup}+r_F$ verwendet, nicht $r_{\cup}$ allein. Keine künstliche Verstärkung durch Doppelzählung. Die folgenden Rechnungen benutzen die durch 36 gekürzte Version.

Summiere (J4) und dividiere durch 20:

$$ Z+\frac12\sum_C T_C-4R\ge20d.$$

Mit Punkt 5 folgt

$$\boxed{Z+G-4R\ge20d.}\tag{K}$$

Nun die exakte globale Bilanz (entspricht K4a, hier von Grund auf hergeleitet). Die Anzahl belegter Achsgeraden ist $6N-R$, daher

$$\sum_{w\notin A} t(w)=4(6N-R)-6N=18N-4R.$$

Es gibt $4^6-N$ Außenpunkte, darunter H_0 mit t=0. Also

$$X-G=\sum_{w\notin A}(t(w)-1)_+=19N-4^6-4R+H_0.$$

Setze $N=256+d$ und $X=60d-Z$ ein. Es resultiert

$$\boxed{41d=768+Z+G-4R+H_0.}\tag{B}$$

Aus (K) und $H_0\ge0$ folgt $41d\ge768+20d$, somit $21d\ge768$ und

$$d\ge\lceil768/21\rceil=37,\qquad N\ge256+37=293.$$

Für den verlangten hypothetischen Ausgangsfall N=285 ist d=29, daher $21d=609<768$; Widerspruch. Sogar N=292 hat d=36 und $21d=756<768$. Das Argument gilt auch für N<285, ohne die vorherige Untergrenze voraussetzen zu müssen. Die neue Zahl beruht weder auf einer schärferen Tabelle noch auf einem Klassenfilter. Die Differenz zur bisherigen Schranke entsteht aus der **simultan** berechneten Grundlast plus Wiederholungspreis.

## 6. Positivkontrolle am bekannten CA(328;4,6,4)

Quelle und Hash in §1.2. Vollständige Zählung zuerst mit JavaScript direkt auf dem gelesenen Repo-Array, anschließend unabhängig mit Python auf den nach Hash identischen Bytes (Anhang B). Beide stimmen überein. Alle 1280 Dreischnitte und 23040 Schnittpaare wurden erfasst, kein negatives Slack. Definition Slack lokal: linke minus rechte Seite von (J4), im Paar entsprechend (Paar).

| Größe | Wert |
|---|---:|
| N / d | 328 / 72 |
| Zahl vollständig gedeckter Viererprojektionen | 15 von 15 |
| Summe k_C | 1440 |
| Summe Z_C | 7428 |
| Summe T_C | 760 |
| Summe r_C | 1020 |
| Kleinstes lokales Slack (alle / k_C>0) | 0 / 11 |
| Schnittpaare mit r_F>0 | 1440 |
| Kleinstes Paar-Slack (alle / r_F>0) | 0 / 22 |
| Summe r_F über alle Paare | 3060 |
| R / G / H_0 / X / Z | 102 / 486 / 249 / 2463 / 1857 |
| Z+G−4R (Soll ≥20d) | 1935 (≥1440) |
| 41d (rechte Seite von B) | 2952 (=768+1935+249) |

**Konkretes nichttriviales Schnittpaar** (Achsen jetzt 0-basiert): F mit freien Achsen 0,1, alle anderen Werte 0. C erweitert um Achse 2; C′ um Achse 3. Die gemeinsame Fläche besteht aus genau den sechs Zeilen

```
010000
020000
030000
100000
200000
300000
```

Sie hat in zwei Geraden jeweils drei Punkte, also $r_F=4$. Beide Dreischnitte haben $(k_C,Z_C,T_C,r_C)=(5,30,1,6)$. Die Vereinigung der Geraden trägt $r_{\cup}=6+6-4=8$ Wiederholungen. (Paar) lautet hier $5\cdot60+10\cdot2\ge20\cdot10+8\cdot8+8\cdot4$, also 320≥296, Slack 24. Die gemeinsamen sechs Zeilen und vier Wiederholungen sind ausdrücklich identifiziert. Diese Kontrolle nutzt gerade eine Fläche mit sechs Punkten bei q=4; eine vorausgesetzte reine Teilpermutationslage hätte den Test zu Unrecht ausgeschlossen.

## 7. Reichweite, Grenzen und Urteil zu Lemma Z

**Allgemein übertragbarer Schritt.** Für beliebige q und n=q+2, lochfreie Arrays der Stärke q, gelten bei den analog definierten Konten:

$$\sum_C Z_C=qZ,\qquad\sum_C r_C=\binom{q+1}{2}R,\qquad \sum_C T_C\le(n/3)G.$$

Daraus ergibt sich unmittelbar die folgende unbedingte Zielform für einen lokalen, gemeinsam optimierten Preis:

$$Z+G-qR\ge\frac1q\sum_C\left[Z_C+\frac{3q}{q+2}T_C-\frac{2q}{q+1}r_C\right].\tag{Kq}$$

Die globale Bilanz ist allgemein

$$\big[q\tbinom{q+2}{2}-(q^2+q-1)\big]d=(q-1)q^q+Z+G-qR+H_0.$$

Damit sind die Koeffizienten der lokalen Zielfunktion nicht frei geraten, sondern durch die exakte Überlappungsmehrfachheit bestimmt. Das ist ein sinnvoller Ansatz auch für andere konkrete Zellen: direkt den Ausdruck in Kq minimieren, statt erst $\rho_q$ und separat die Geradenwiederholung abzuschätzen. Für t≠q sind die Orientierungsfaktoren neu herzuleiten; keine direkte Übertragung behauptet.

**Grenze des erreichten Hebels.** Die ausschließlich lokale Abschätzung des Kq-Ausdrucks kann allein Lemma Z nicht schließen. Der bekannte lochfreie Dreischnitt S₂ aus `R3_TQ_M3_KONSTANTE_CHATGPT.md`, §1.3, hat $r_C=T_C=0$ und $Z_C=qk_C$ bei $k_C=q-2$. Damit ist eine allgemeine lokale Grundlast größer als q je Überschuss unmöglich. Selbst der optimale lokale Koeffizient q liefert über diese Bilanz nur eine Untergrenze der Größenordnung $q^{q-2}$. Das ist die konkrete Barriere (ein lokales Profil, kein globales Array). Bei q=4 zeigt die Restprüfung zwei exakte Minimierergrößen k=2,3. Auch echte Geradeneinfachheit entfernt S₂ nicht. Eine asymptotische Steigerung verlangt daher zusätzliche **kompatibilitätsabhängige** Last aus verschiedenen Schnitten, nicht nur den Preis für Geradenwiederholungen.

**Nächster wissenschaftlicher Schritt, nicht als erledigt ausgegeben:** Bei einem Paar über einer wertvollen schweren Fläche F sollen nicht bloß r_F und m_F gemeinsam sein, sondern die tatsächliche Relation zwischen den Zeilen-/Spaltenwertmengen und den Drittrichtungsanschlüssen beider Schnitte. Man könnte je F eine gepreiste Restlast $E(C)=Z_C+(3q/n)T_C-(2q/(q+1))r_C-qk_C$ untersuchen und prüfen, ob die über F liegenden q Schnitte diese Last gleichzeitig klein halten können. Die lokale S₂-Barriere legt nahe, die wiederkehrende *Identität* der schweren Teilpermutation (statt bloßer Zahl der Punkte) als Kopplungsdatum zu verwenden. Eine uniforme untere Zusatzlast, die auf dem Überschuss wertvoller Flächen wächst, wäre erst der Anschluss an Lemma R/Z. Bei q=4 ist die Paarform oben eine algebraische Summe lokal gültiger Ungleichungen, kein Nachweis solch einer zusätzlichen nichtadditiven Last; insbesondere sind keine Aussagen über Nabenmassen oder zulässige Farben bewiesen worden.

**Abbruchentscheidung:** Ziel L+1 übertroffen, auf derselben Zelle geblieben. Keine weitere Zelle und keine unstrukturierte Vollsuche. Die verbleibende Lücke 293 bis 328 wird hier nicht weiter angegriffen. Eine Gegenlese des neuen Handbeweises und der vollständigen Enumeration ist nötig; keine Statusänderung empfohlen, bevor die Prüfung abgeschlossen ist. Die Quellenrecherche war auf die Zellwahl und die mathematischen Eingänge beschränkt; eine eventuelle externe Vorwegnahme ist separat zu klären.

## Anhang A. Vollständiger Code der Restprüfung und unveränderte Rohausgabe

C++17, GNU C++ mit `__builtin_popcountll`; 64-Bit-Masken der Punkte, 16-Bit-Masken der Ebenen. Kopiere den Code als `ca_local.cpp`, dann `g++ -std=c++17 -O3 ca_local.cpp -o ca_local && ./ca_local`. Die Ausgabe enthält alle erforderlichen Minima, Zählwerte und Zeugen. Es werden nur die 17 in §4 gelisteten Größenprofile besucht (1+2+3+5+6). Alle Zahlen exakt. Die Rechnung ist lokal und deterministisch.

```cpp
#include <array>
#include <iostream>
#include <vector>
#include <algorithm>
using namespace std;
using U=unsigned long long;
vector<int> masks[7];
vector<int> reps[7];
int canonical(int mask){ array<int,4> a={0,1,2,3}; int best=mask; do { array<int,4> b={0,1,2,3}; do {int t=0; for(int i=0;i<16;i++) if(mask>>i&1) t|=1<<(4*a[i/4]+b[i%4]); best=min(best,t); }while(next_permutation(b.begin(),b.end())); }while(next_permutation(a.begin(),a.end())); return best; }
int pc(U x){return __builtin_popcountll(x);}
int best[6]={999,999,999,999,999,999};long long countt[6]={}; U witness[6]={};
void check(U s,int k){int a[3][4]={},p[3][4]={},r=0,Z=0,T=0; // p[0] xy, p[1] xz, p[2] yz
 for(int i=0;i<64;i++) if(s>>i&1){int x=i/16,y=i/4%4,z=i%4;a[0][x]++;a[1][y]++;a[2][z]++;p[0][x]|=1<<y;p[1][x]|=1<<z;p[2][y]|=1<<z;}
 for(int j=0;j<3;j++)for(int x=0;x<4;x++)if(!a[j][x])return;
 for(int j=0;j<3;j++)for(int x=0;x<4;x++)r+=pc(p[j][x]);r=3*(4+k)-r;
 for(int x=0;x<4;x++)Z+=5*a[0][x]-4-pc(p[0][x])*pc(p[1][x]);
 for(int y=0;y<4;y++){int b=0;for(int x=0;x<4;x++)b+=(p[0][x]>>y)&1;Z+=5*a[1][y]-4-b*pc(p[2][y]);}
 for(int z=0;z<4;z++){int b=0,c=0;for(int x=0;x<4;x++){b+=(p[1][x]>>z)&1;c+=(p[2][x]>>z)&1;}Z+=5*a[2][z]-4-b*c;}
 for(int x=0;x<4;x++)for(int y=0;y<4;y++)if(p[0][x]>>y&1)T+=pc(p[1][x]&p[2][y]);T-=4+k;
 int score=5*Z+10*T-8*r;countt[k]++; if(score<best[k]){best[k]=score;witness[k]=s;}
}
void run(array<int,4> m){int k=m[0]+m[1]+m[2]+m[3]-4;for(U a:reps[m[0]])for(U b:masks[m[1]])for(U c:masks[m[2]])for(U d:masks[m[3]])check(a|(b<<16)|(c<<32)|(d<<48),k);}
int main(){for(int m=1;m<=6;m++)for(int s=1;s<65536;s++)if(pc(s)==m){masks[m].push_back(s);if(canonical(s)==s) reps[m].push_back(s);} for(int m=1;m<=6;m++) cout<<"m="<<m<<" masks="<<masks[m].size()<<" reps="<<reps[m].size()<<"\n";run({2,1,1,1});run({3,1,1,1});run({2,2,1,1});run({4,1,1,1});run({3,2,1,1});run({2,2,2,1});run({5,1,1,1});run({4,2,1,1});run({3,3,1,1});run({3,2,2,1});run({2,2,2,2});run({6,1,1,1});run({5,2,1,1});run({4,3,1,1});run({4,2,2,1});run({3,3,2,1});run({3,2,2,2});for(int k=1;k<=5;k++)cout<<k<<" count="<<countt[k]<<" min="<<best[k]<<" witness="<<witness[k]<<" target="<<20*k<<"\n";}

```

Rohausgabe:

```text
m=1 masks=16 reps=1
m=2 masks=120 reps=3
m=3 masks=560 reps=6
m=4 masks=1820 reps=16
m=5 masks=4368 reps=21
m=6 masks=8008 reps=39
1 count=540 min=30 witness=9223373136366665746 target=20
2 count=15849 min=40 witness=1152921538966651172 target=40
3 count=249172 min=60 witness=1125908496847432 target=60
4 count=3220509 min=91 witness=562954248458540 target=80
5 count=12808552 min=112 witness=281479271747870 target=100
```

## Anhang B. Unabhängige Positivkontrolle (Python 3, Standardbibliothek)

Kopiere den folgenden Code als `ca_control.py`. Eingabedatei ist das am Lesestand verlinkte CA_328_4_6_4_start_c0.txt. Aufruf: `python3 ca_control.py CA_328_4_6_4_start_c0.txt`. Die Originalbytes wurden lokal anhand des Git-Blob-Hash und SHA256 überprüft. Die Zeilenreihenfolge ist für die Zählungen gleichgültig.

```python
from itertools import combinations, product
from collections import defaultdict, Counter
from pathlib import Path
import hashlib, sys
p=Path(sys.argv[1]); data=p.read_bytes()
A={tuple(map(int,l.split())) for l in data.decode().splitlines() if l.strip()}
I=tuple(range(6)); Q=range(4); N=len(A); d=N-256
assert len(data.decode().splitlines())==N and all(len(x)==6 and set(x)<=set(Q) for x in A)
def proj(x,J): return tuple(x[i] for i in J)
def rest(J): return tuple(i for i in I if i not in J)
def sections(J):
    g=defaultdict(set)
    for x in A: g[proj(x,rest(J))].add(x)
    return g
def rline(a,J): return sum(len(a)-len({proj(x,rest((i,))) for x in a}) for i in J)
def score(a,J):
    k=len(a)-4; Z=0
    for i in J:
        j,h=[x for x in J if x!=i]
        for v in Q:
            F={x for x in a if x[i]==v}; assert F
            Z+=5*len(F)-4-len({x[j] for x in F})*len({x[h] for x in F})
    b={proj(x,J) for x in a}
    ps=[{proj(x,P) for x in b} for P in combinations(range(3),2)]
    T=sum(all(proj(x,P) in pp for P,pp in zip(combinations(range(3),2),ps)) for x in product(Q,repeat=3))-len(b)
    return k,Z,T,rline(a,J)
coverage=[len({proj(x,J) for x in A}) for J in combinations(I,4)]
assert coverage==[256]*15
C={(J,f):score(a,J) for J in combinations(I,3) for f,a in sections(J).items()}
assert len(C)==1280
slack=lambda s:5*s[1]+10*s[2]-8*s[3]-20*s[0]
assert min(map(slack,C.values()))>=0
sums=tuple(map(sum,zip(*C.values())))
pair_slacks=[]; shared=[]; rf_total=0
for J in combinations(I,2):
    for f,a in sections(J).items():
        x=next(iter(a)); rf=rline(a,J)
        for h,l in combinations(rest(J),2):
            U=tuple(sorted(J+(h,))); V=tuple(sorted(J+(l,)))
            c=C[U,proj(x,rest(U))]; e=C[V,proj(x,rest(V))]
            union=c[3]+e[3]-rf
            s=5*(c[1]+e[1])+10*(c[2]+e[2])-8*(union+rf)-20*(c[0]+e[0])
            pair_slacks.append(s); rf_total+=rf
            if rf: shared.append(s)
assert len(pair_slacks)==23040 and min(pair_slacks)>=0
R=rline(A,I); projections=[{proj(x,rest((i,))) for x in A} for i in I]
G=H0=X=0
for x in product(Q,repeat=6):
    if x in A: continue
    t=sum(proj(x,rest((i,))) in projections[i] for i in I)
    H0+=t==0; X+=t*(t-1)//2; G+=(t-1)*(t-2)//2 if t else 0
k,Z4,T,r10=sums; assert Z4%4==0; Z=Z4//4
assert k==20*d and r10==10*R and X==60*d-Z
assert 41*d==768+Z+G-4*R+H0
print('SHA256',hashlib.sha256(data).hexdigest())
print('N',N,'coverage',coverage)
print('cubes',len(C),'k,Z,T,r sums',sums,'min slack',min(map(slack,C.values())),'min active',min(slack(s) for s in C.values() if s[0]))
print('pairs',len(pair_slacks),'shared positive',len(shared),'min pair',min(pair_slacks),'min shared',min(shared),'sum rf',rf_total)
print('R,G,H0,X,Z',R,G,H0,X,Z,'joint',Z+G-4*R,'required',20*d,'balance',41*d)

```

Rohausgabe:

```text
SHA256 2a16c13d2d32b08af0ed0071c335db1607d84f08557d1a3378e52df33d25d079
N 328 coverage [256, 256, 256, 256, 256, 256, 256, 256, 256, 256, 256, 256, 256, 256, 256]
cubes 1280 k,Z,T,r sums (1440, 7428, 760, 1020) min slack 0 min active 11
pairs 23040 shared positive 1440 min pair 0 min shared 22 sum rf 3060
R,G,H0,X,Z 102 486 249 2463 1857 joint 1935 required 1440 balance 2952
```
