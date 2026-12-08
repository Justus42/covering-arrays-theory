# R3-TQ-KOPPLUNG — Schwere Flächen kosten

**Arbeitsstand:** ein Durchgang, eigene Herleitungen, ungeprüft; keine Statusänderung im Repo.

**Repo:** `Justus42/covering-arrays-theory`, `main`, Commit [`2b9f0250e3eed861ca62d94257e0451c89def0d0`](https://github.com/Justus42/covering-arrays-theory/commit/2b9f0250e3eed861ca62d94257e0451c89def0d0).

**Ergebnis (Beweis):** Teilfrage 2(a) ist vollständig gelöst, allgemeiner für schwere Flächen in nur $s$ Orientierungen. Bei $L=o(q)$ und $s=o(q^2)$ folgt die verlangte Ordnungsverbesserung; bei festem $L$ und $s=O(q)$ sogar $d=\Omega(q^{q-1})$. Die gewünschte unbeschränkte Aussage in Teilfrage 1 und 3(b) ist dagegen falsch: Ein einziger Paritätscheck liefert einen ganzzahligen Gegenzeugen mit ausschließlich vollen Permutationsflächen, $E=0$ und $R_L=Jd$. Dies widerlegt nicht die angestrebte allgemeine Untergrenze für minimale Arrays. Ein auf kleine Überschüsse eingeschränkter Kopplungssatz bleibt offen.

## 0. Lesebasis und Korrektur des Ziels

Ausschließlich folgende Dateien bzw. Stellen wurden am genannten Commit abgerufen:

| Datei unter `docs/fernziel/` | Stellen | Blob-SHA |
|---|---|---|
| `AUFTRAG_R3_TQ_KOPPLUNG.md` | vollständig | `4b1ec0dd14145d81d8c632edbe3470b7a02a33c1` |
| `R3_TQ_UNTEN_CHATGPT.md` | vollständig | `0cd68f73a90da09c17b8f257960e9f4f79089671` |
| `R3_TQ_UNTEN_ABNAHME_CLAUDE.md` | vollständig | `fe1e84da6efc7dc2b261aa32d503d36ad4286f56` |
| `IDEEN_R3R4_FERN.md` | §4.2 (Zeilen 254–282) | `08551eaa1bc1c7fb592469fe913a1bc8eae9be15` |

Keine Literaturrecherche, keine weitere Repo-Datei, keine Repo-Änderung. Die numerische Kontrolle verwendet die berichteten Aggregatdaten, nicht einen neuen Lauf auf den Originalarrays.

Es gelten $q\ge3$, $n=q+2$, $B=q^q$, $J=\binom{n}{2}$, $d=|A|-B$, $E$ leere 2-Flächen, $M_F=(m_F-1)_+$, $R_L=\sum_{m_F>L}M_F$, mit ganzzahligem $1\le L<q$. Für eine echte Überdeckung ist $E=0$. Wie in der Lesebasis gilt bei $|\pi_i(A)|\ge B$ für alle $i$ die Schwanzungleichung

$$ (LJ+q+1)d+LE+(q-L)R_L\ge(q-1)B+H_0.\tag{S} $$

**Status: Beweis (übernommen).** Dies ist Lemma 2 der vorigen Lieferung, in der Abnahme bestätigt. Die Projektionsvoraussetzung gilt für echte Arrays und $C_{\rm lin}$.

### 0.1 Der Exponent in der Auftragsformulierung

**Status: Beweis (Korrektur).** Setzt man für echte Arrays $R_L\le\kappa(q)d$ in (S) ein, erhält man

$$ d\ge \frac{(q-1)B+H_0}{LJ+q+1+(q-L)\kappa(q)}.\tag{1} $$

Da $J\sim q^2/2$, ist für die beabsichtigte Folgerung $d=\omega(B/q^2)$ aus dieser Formel hinreichend:

- $L=o(q)$;
- **$\kappa=o(q^2)$**, nicht $o(q^3)$.

Dann ist der Nenner $o(q^3)$. Bei $L=O(1)$ und $\kappa=O(q)$ ist der Nenner $O(q^2)$, wie im Auftrag richtig angegeben, und $d=\Omega(B/q)$.

Die wörtliche Bedingung $\kappa=o(q^3)$ wird bereits durch $\kappa=J$ erfüllt. Mit dieser Wahl ist der Nenner exakt $qJ+q+1$; (1) ist nur H1 bei $E=0$ und liefert asymptotisch die untere Schranke $(2+o(1))B/q^2$. Daher ist die wörtliche Teilfrage 1 trivial positiv, aber die damit verbundene Folgerung nicht gerechtfertigt. Im Folgenden unterscheide ich die wörtliche Aussage und das beabsichtigte, um einen wachsenden Faktor verbesserte Ziel.

## 1. Teilfrage 1 — allgemeine Kopplung

### 1.1 Exakte Zerlegung nach Orientierungen

**Lemma K1 (Beweis).** Bezeichne mit $e_p$ die Zahl leerer Flächen der Orientierung $p\in\binom{[n]}2$ und mit $r_p$ den schweren Überschuss in dieser Orientierung. Für jedes $p$ gilt

$$ \sum_{F\parallel p}M_F=d+e_p,\qquad r_p\le d+e_p.\tag{2} $$

Denn die $B$ Flächen einer Orientierung partitionieren den Würfel; genau $B-e_p$ von ihnen sind nichtleer. Die Summe des Überschusses über diesen Flächen ist also $|A|-(B-e_p)$. Gleichheit in der zweiten Formel gilt genau dann, wenn keine leichte Fläche dieser Orientierung mehr als einen Punkt trägt.

Sei $S_L=\{p:r_p>0\}$, $s=|S_L|$ und $E_S=\sum_{p\in S_L}e_p$. Dann

$$ \boxed{R_L\le s d+E_S\le s d+E.}\tag{3} $$

Die erste Ungleichung ist eine Summe von (2) über $S_L$, die zweite folgt aus $E_S\le E$. Gleichheit in der ersten gilt genau dann, wenn in jeder schweren Orientierung keine leichte Mehrfachfläche liegt; Gleichheit in der zweiten genau dann, wenn außerhalb der schweren Orientierungen keine leere Fläche liegt. Das gilt auch bei $s=0$.

Mit der Summe über alle Orientierungen folgt insbesondere die triviale Abschätzung $R_L\le Jd+E$. Gleichheit genau dann, wenn sämtliche Mehrfachflächen schwer sind. Dies ist die vollständige Antwort auf die wörtliche Forderung $\kappa=o(q^3)$: $\kappa=J$, $\lambda=1$, beispielsweise $L=2$. Sie verbessert den bekannten Exponenten nicht.

**Kalibrierung (Beweis).** Für $C_{\rm lin}$ aus H3 gilt bei $L<q$: $s=1$, $d=0$, $R_L=E>0$, $E_S=E$. Also ist (3) exakt. Jede allgemeine Abschätzung $R_L\le\kappa d+\lambda E$ auf einer Klasse, die $C_{\rm lin}$ enthält, muss $\lambda\ge1$ haben. Der Koeffizient 1 ist in (3) optimal. Für echte Arrays ist $E=0$.

### 1.2 Gegenzeuge gegen jede uniform stärkere Abschätzung

**Satz K2 (Beweis).** Für jedes ganzzahlige $q\ge3$ existiert ein echtes Array $P\subseteq[ q]^{q+2}$, in dem alle 2-Flächen volle Permutationsmuster sind, und für jedes $1\le L<q$ gilt

$$ E=H_0=0,\qquad d=(q-1)B,\qquad R_L=Jd.\tag{4} $$

Konstruktion: Identifiziere das Alphabet mit der additiven Gruppe $\mathbb Z/q\mathbb Z$ und setze

$$ P=\{x\in(\mathbb Z/q\mathbb Z)^{q+2}:\textstyle\sum_i x_i=0\}. $$

Wähle beliebig eine Orientierung $\{i,j\}$ und fixiere alle übrigen Koordinaten. Die Gleichung für die beiden freien Koordinaten lautet $x_i+x_j=c$. Für jeden der $q$ Werte von $x_i$ existiert genau ein $x_j=c-x_i$, und umgekehrt. Die Fläche enthält also genau $q$ Punkte, je einen in jeder Zeile und Spalte. Das Argument gilt gleichzeitig für **alle** Orientierungen, auch wenn $q$ keine Primzahlpotenz ist. Jede Koordinatengerade enthält genau einen Punkt von $P$; es gibt keine Löcher. Die Größe ist $|P|=q^{q+1}=qB$. Sämtliche $JB$ Flächen sind schwer, also $R_L=JB(q-1)=Jd$. Ende des Beweises.

**Folgerung (Beweis).** Für jedes $L(q)=o(q)$ ist $L<q$ ab hinreichend großem $q$. Eine Abschätzung $R_L\le\kappa(q)d+\lambda E$ für **alle echten Arrays** erzwingt wegen (4) $\kappa(q)\ge J$ — unabhängig vom Wert von $\lambda$, da $E=0$. Der Faktor $J$ ist somit exakt optimal in dieser universellen Aussage. Insbesondere sind sowohl $\kappa=o(q^2)$ als auch $\kappa=O(q)$ unmöglich. Die Aussage bleibt falsch selbst innerhalb der Klasse (b) des Auftrags. Sie lässt sich nicht durch Hinzunahme weiterer Orientierungen retten: Der Zeuge trifft jede einzelne.

Der Gegenzeuge ist dicht ($d/B=q-1$) und nicht inklusionsminimal: Entfernen einer Zeile lässt in jeder betroffenen Fläche noch $q-1$ Zeilen. Er widerlegt **nicht** das Fernziel $\Delta(q,q+2,q)=\omega(B/q^2)$ und auch keine entsprechend konditionierte Kopplung für Arrays mit kleinem $d$ oder für minimale Arrays. Die Einschränkung auf kleine Überschüsse steht nicht im Auftrag; sie ist notwendig, falls ein Satz der gewünschten Form gerettet werden soll.

### 1.3 Versuch für den relevanten kleinen Überschuss

**Status: Beweis (notwendige Bedingung, keine Schließung).** Aus (3) und (S) folgt für echte Arrays

$$ \boxed{(LJ+q+1+(q-L)s)d\ge(q-1)B+H_0.}\tag{5} $$

Unter der Annahme $d\le K B/q^2$ mit fester Konstante $K>0$ und $L=o(q)$ ist deshalb

$$ s\ge (1/K-o(1))q^2.\tag{6} $$

Beweis: (5) impliziert, nach Division durch $d>0$, dass $LJ+q+1+(q-L)s\ge(q-1)q^2/K$. Die ersten beiden Summanden sind $o(q^3)$; Division durch $q-L\sim q$ ergibt (6). Der kritische Überschuss muss demnach nicht nur in schweren Flächen konzentriert sein (vorige Lieferung), sondern die schweren Flächen müssen in quadratisch vielen verschiedenen Orientierungen auftreten. Für $K<2$ widerspricht dies $s\le J$; für $K\ge2$ ist es verträglich. Dies gewinnt ohne zusätzliche Strukturannahme nicht den benötigten Faktor.

**Status: Skizze (abgebrochener Versuch).** Die naheliegende Schließung wäre, die schweren Orientierungen als Graph auf $[n]$ zu betrachten und die gemeinsamen 3-Flächen an inzidenten Kanten zu koppeln. Die Abschätzung (3) zählt den Überschuss jedoch für jede Orientierung separat. Weder sie noch H1 koppelt die Frage, ob derselbe Array-Punkt in vielen schweren Flächen liegt. Der Paritätszeuge aus §1.2 zeigt, dass hohe gemeinsame Belegung und der vollständige Orientierungsgraph ohne Loch durchaus realisierbar sind. Um den Schließungsschritt auf kleine Überschüsse zu beschränken, müsste man gerade die Dichte dieser kompatiblen schweren Muster in Bezug auf das globale Überschussbudget kontrollieren. Diese quantitative Kontrolle ist hier nicht bewiesen. Aus der Vollständigkeit des Graphen allein folgt sie nicht.

**Status: Vermutung (repariertes Ziel, nicht als Lemma zu verwenden).** Für jedes feste $K$ könnte es eine Schwelle $L=o(q)$ geben, so dass alle echten Arrays mit $d\le K B/q^2$ die Abschätzung $R_L=o(B)$ erfüllen, gleichmäßig in dieser Klasse. Zusammen mit (S) würde dies die gewünschte allgemeine Untergrenze beweisen. Der Paritätszeuge widerlegt diese eingeschränkte Form nicht. Eine Forderung $s=o(q^2)$ in dieser Klasse wäre ebenfalls hinreichend nach (5), aber möglicherweise stärker als die direkte Schwanzabschätzung. Keine der beiden Forderungen ist hier bewiesen.

## 2. Teilfrage 2(a) — eine oder wenige schwere Orientierungen

**Satz K3 (Beweis).** Unter der Projektionsvoraussetzung von (S) und bei höchstens $s$ schweren Orientierungen gilt

$$ R_L\le s d+E_S,\qquad (LJ+q+1+(q-L)s)d+qE\ge(q-1)B+H_0.\tag{7} $$

Hier bezeichnet $s$ die tatsächliche Zahl schwerer Orientierungen; für echte Arrays kann man sie durch eine beliebige obere Schranke ersetzen. Der erste Teil ist (3), der zweite folgt aus (S) mit (3), da $L E+(q-L)E_S\le qE$. Insbesondere ist für eine schwere Orientierung ($s\le1$) und echte Arrays

$$ \boxed{R_L\le d,\qquad d\ge\left\lceil\frac{(q-1)B+H_0}{LJ+2q+1-L}\right\rceil.}\tag{8} $$

Für die robuste Schwanzabschätzung mit Löchern und **höchstens einer** schweren Orientierung gilt $R_L\le d+E$ auch ohne Projektionsvoraussetzung: Bei genau einer ist dies (2); bei keiner ist $R_L=0\le d+E$, denn $d+e_p\ge0$ und $e_p\le E$. Die robuste kombinierte Fassung mit Nenner wie (8) und Term $qE$ gilt bei genau einer schweren Orientierung, oder auch bei keiner und $d\ge0$ (insbesondere bei echten Arrays). Bei $C_{\rm lin}$ herrscht jeweils Gleichheit in den robusten Fassungen.

Für festes $L$ ist die rechte Seite in (8) asymptotisch mindestens $(2/L+o(1))B/q$. Schon $L=2$ gibt $(1+o(1))q^{q-1}$. Bei $L=o(q)$ ist der Nenner $o(q^3)$ und man erhält $d=\omega(q^{q-2})$ in dieser Teilklasse. Allgemein ergibt (5) dieselbe Folgerung bei $L=o(q)$ und $s=o(q^2)$; bei festem $L$ und $s=O(q)$ folgt $d=\Omega(q^{q-1})$. Das ist eine Ausweitung des Zwischenziels (a) über eine einzelne Orientierung hinaus.

**Gleichheit (Beweis).** In der robusten Form von (7) gelten die Gleichheitsbedingungen von (3) zusammen mit den Gleichheitsbedingungen von (S), die in der Lesebasis angegeben sind; insbesondere muss $E_S=E$ für $q>L$ gelten. Für die Kombination in (8) ist zusätzlich $s=1$ oder $d=0$ nötig, wenn man $s$ durch 1 ersetzt. Für echte Arrays ist die kombinierte ungerundete Ungleichung strikt: Gleichheit in (S) würde nach Lemma 2 der Lesebasis sowohl $|\pi_i(A)|=B$ für alle $i$ als auch Permutationslage sämtlicher Mehrfachflächen erfordern. Wegen $d>0$ (H1) gäbe es dann eine Gerade mit mindestens zwei Array-Punkten; jede sie enthaltende 2-Fläche verletzt die Permutationslage. Gleichheit nach Aufrundung ist nicht generell ausgeschlossen. Die isolierte Schwanzabschätzung (3) kann hingegen auch bei echten Arrays Gleichheit haben, siehe $P$ in §1.2.

**Rolle aller Orientierungen (Beweis).** Der isolierte Teil $R_L\le d+E$ für eine Orientierung benötigt keine Kopplung. Der Untergrenzenbeweis benutzt jedoch (S) mit dem vollständigen Orientierungsbudget und $E=0$. Lässt man die fehlende Orientierung von $C_{\rm lin}$ weg, kann man $d=0$ nicht ausschließen; der robuste Term $qE$ verhindert genau diesen Fehlschluss. Satz H bleibt unangetastet.

## 3. Teilfrage 3(b) — volle Permutationsmuster

**Status: Beweis (negative Antwort auf die unbeschränkte Form).** Der Paritätszeuge $P$ aus §1.2 erfüllt die Hypothese (b) in maximaler Form: Nicht bloß die schweren, sondern alle Flächen sind volle Permutationsmuster. Dennoch gilt $R_L=Jd$. Damit ist auch (b) als universelle Schwanzabschätzung mit $\kappa=o(q^2)$ falsch. Mit der wörtlichen Bedingung $\kappa=o(q^3)$ ist (b) durch die triviale Abschätzung erfüllt, ohne die gewünschte Konsequenz. Ein Beweis im kritischen Regime würde eine zusätzliche Hypothese über $d$ oder die Minimalität benötigen und ist in diesem Durchgang nicht gelungen.

## 4. Endliche Kontrollen

**Status: Beweis (arithmetische Prüfung; keine erneute Verifikation der Originalarrays).** Für die beiden Tabellen-Arrays werden die Histogramme und $H_0$ aus der vorigen Lieferung sowie die bestätigten Messwerte der Abnahme benutzt. Die Kalibrierungswerte folgen aus H3. Die Werte für $P$ folgen exakt aus (4). In den folgenden Tabellen steht $T_L$ für die linke Seite von (S), $U_L=(q-1)B+H_0$ für deren rechte Seite und $V_s=(LJ+q+1+(q-L)s)d+qE$ für die linke Seite von (7). Es wird $L=2$ gewählt. Für $C_{\rm lin}$ und $P$ gelten die analytischen Prüfungen außerdem für jedes $1\le L<q$.

### 4.1 C_lin und Paritätszeuge

| q | B | J | E (C_lin) | R_2 (C_lin) | T_2 = V_1 = U_2 (C_lin) |
|---:|---:|---:|---:|---:|---:|
| 3 | 27 | 10 | 18 | 18 | 54 |
| 4 | 256 | 15 | 192 | 192 | 768 |
| 5 | 3125 | 21 | 2500 | 2500 | 12500 |

Bei $C_{\rm lin}$ sind (2), (3) für die schwere Orientierung bzw. die Summen, (S) und (7) Gleichheiten; (1), (5), (6), (8) in ihrer lochfreien Fassung sind nicht anwendbar. Die robuste Version von (8) ist exakt ($qE=(q-1)B$). In (2) gilt auch für die übrigen Orientierungen Gleichheit ($0=0$).

| q | d (P) | s (P) | R_2 (P) = Jd | T_2 = V_J (P) | U_2 (P) |
|---:|---:|---:|---:|---:|---:|
| 3 | 54 | 10 | 540 | 1836 | 54 |
| 4 | 768 | 15 | 11520 | 49920 | 768 |
| 5 | 12500 | 21 | 262500 | 1387500 | 12500 |

Für $P$ gilt $E=H_0=0$, (2) und (3) sind in jeder Orientierung bzw. global Gleichheiten. (S), (1) mit $\kappa=J$, (5) und (7) sind strikt erfüllt; die linke Seite von (S) ist $(qJ+q+1)d$. Der Zeuge verletzt jede behauptete Verbesserung $\kappa<J$ bereits für diese kleinen $q$ und erfüllt die Hypothese (b), nicht die Hypothese (a).

### 4.2 Reale Tabellen-Arrays

| q | d | H_0 | Jd | R_2 | R_2/d | kleinste mögliche Zahl s |
|---:|---:|---:|---:|---:|---:|---:|
| 4 | 84 | 6 | 1260 | 201 | 67/28 | 3 |
| 5 | 1125 | 0 | 23625 | 11250 | 10 | 10 |

Die letzte Spalte ist $\lceil R_2/d\rceil$ aus (3); der tatsächliche Orientierungs-Support ist in den zugelassenen Aggregaten nicht ausgewiesen. Für beide Arrays ist $R_2<Jd$ strikt. Die beiden Werte widerlegen keine konditionierte $O(q)$-Abschätzung, beweisen aber auch keine solche. Bei $q=4$ gibt es 99 Flächen mit $m_F=3$ und bei $q=5$ gibt es 5250 mit $m_F=3$ und 250 mit $m_F=4$. Beide Arrays liegen bei $L=2$ außerhalb der Klasse (b); wegen $R_2>d$ liegen sie auch außerhalb (a). Dies ist eine Prüfung der Hypothesen, kein Gegenbeispiel zu (8).

| q | U_2 | T_2 | V_s mindestens (s aus voriger Tabelle) | Reserve T_2 − U_2 |
|---:|---:|---:|---:|---:|
| 4 | 774 | 3342 | 3444 | 2568 |
| 5 | 12500 | 87750 | 87750 | 75250 |

Damit sind (S), (5), (7) erfüllt. Für (1) mit $\kappa=J$ ist der Nenner 65 bzw. 111, die aufgerundete untere Schranke 12 bzw. 113; beide werden erfüllt. Die erste Ungleichung von (3) kann mit den gegebenen Daten nicht orientierungsweise exakt nachgezählt werden; für $s\ge3$ bzw. $s\ge10$ ist sie numerisch konsistent. Die kleinsten zulässigen $s$ liefern in (3) Reserven 51 bzw. 0; die letztere Null besagt nur, dass bei tatsächlich genau zehn schweren Orientierungen Gleichheit herrschen müsste, nicht dass es genau zehn sind.

Für (8), **unter seiner Hypothese**, lauten die gerundeten Schranken bei $L=2$, $H_0=0$ für $q=3,4,5$ jeweils 3, 21, 246 (Nenner 25, 37, 51). Bei $q=4$ und $H_0=6$ bleibt die Schranke 21. Die beiden realen Überschüsse 84 und 1125 überschreiten diese Werte; die Hypothese (a) ist aber, wie gezeigt, nicht erfüllt. Für $C_{\rm lin}$ ist die entsprechende robuste Fassung mit $qE$ Gleichheit. Für $q=3$ gibt es in diesem Auftrag keinen weiteren realen Messwert; es werden keine Daten ergänzt.

Die asymptotischen Abschätzungen und (6) sind Grenzfolgerungen, keine exakten Aussagen über drei kleine Alphabete. Die Gleichheitsbedingungen ihrer endlichen Ausgangsformeln sind oben ausgewiesen.

## 5. Abbruch und Übergabe

**Status: Beweis.** Der Auftrag enthält zwei unterschiedliche Schwellen: Die wörtliche Forderung $o(q^3)$ ist trivial, die für die angestrebte Folgerung erforderliche Verbesserung $o(q^2)$ ist auf der uneingeschränkten Klasse unmöglich. Das gilt auch für (b). Das ist ein struktureller Gegenbeweis, kein erfolgloser Suchlauf. (a) ist bewiesen, allgemeiner bei einem kleinen Orientierungs-Support; für hypothetische Arrays im kritischen Regime ist nach (6) ein solcher Support gerade ausgeschlossen.

**Status: Skizze (offener Schritt).** Für einen möglichen Folgeauftrag sollte die Kopplung auf $d\le Kq^{q-2}$ bei beliebigem festem $K$ eingeschränkt werden. Dort fehlt ein Beweis, der die Masse schwerer Flächen unter Nutzung ihrer gemeinsamen Realisierung und des kleinen Gesamtüberschusses beschränkt. Keine weitere Untersuchung in diesem Durchgang.

**Teilfrage 2(a) ist vollständig beantwortet und liefert in dieser Teilklasse $d=\omega(q^{q-2})$, bei festem $L$ sogar $d=\Omega(q^{q-1})$; Teilfragen 1 und 3(b) sind wörtlich trivial und in der beabsichtigten uneingeschränkten stärkeren Form widerlegt, sodass die allgemeine Untergrenze für $\Delta(q,q+2,q)$ offen bleibt.**
