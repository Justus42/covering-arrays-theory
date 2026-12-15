# **Gegenlese N1–N3 und N6 – Kriterium B mit Naben**

**Gesamturteil:** Die Symmetrisierung und die quantitative Nabenpreis-Schranke tragen. Die Einordnung in Nachtrag 49 ist jedoch an zwei Stellen zu präzisieren: Die Nabenalternative bleibt ein eigenständiges Hindernis, und schwere Kernflächen sind eine notwendige Bedingung für das Scheitern von $F_M$, keine hinreichende.

Geprüft auf `main`: [Opus-Bericht](https://github.com/Justus42/covering-arrays-theory/blob/main/docs/fernziel/R3_TQ_KRITERIUM_B_NABEN_OPUS.md), [Fable, Satz 4](https://github.com/Justus42/covering-arrays-theory/blob/main/docs/fernziel/claude/R3_TQ_KRITERIUM_B_FABLE.md), [Nachtrag 49](https://github.com/Justus42/covering-arrays-theory/blob/main/docs/fernziel/R3_TQ_ABNAHME_2_CLAUDE.md) sowie die Grundlagen aus #379 und #383.

## **1. N1, N2 – Spaltenwechsel (Nr. 202)**

Hält mit Textkorrektur

**N1:** Nach Streichen der Spalte $j$ verliert eine Zeile genau dann ihre Kerneigenschaft, wenn eine andere Zeile entweder mit ihr zusammenfällt oder Hammingabstand eins von ihr hat.

Ein ursprünglicher Nachbar im Abstand eins macht die Zeile daher für sämtliche Spalten zur Nabe. Ohne einen solchen Nachbarn geschieht dies genau für die Spalten aus den Trägern der Abstand-zwei-Nachbarn. Die Charakterisierung durch $K^*(x)$ ist korrekt.

Damit gilt im Fenster tatsächlich

$$ \frac1{|S|}\sum_{x\in S}a(x) \le \frac{(q+2)(2q+2)d}{B+d} \le 2C+O_C(q^{-1}). $$

„Eine typische Zeile ist für etwa $2C$ Spalten Nabe“ ist allerdings zu stark: Bewiesen ist eine **obere Schranke für den Mittelwert**, keine Konzentration um $2C$.

**N2:** Alle drei Aussagen tragen. Auf einer Überschussfläche gehören beide freien Koordinaten zu $K^*(x)$. Jede Fläche erscheint in genau $q$ Spaltenzerlegungen. Die Identität für $\kappa(F)$, die Gesamtmasse $q\Pi$ und die Cauchy–Schwarz-Schranke stimmen einschließlich der Faktoren.

**Belegart-Empfehlung:** B für Nr. 202, mit der Formulierung „im Mittel für höchstens $2C+o(1)$ Spalten Nabe“.

## **2. N3 – Nabenpreis (Nr. 203)**

Hält mit Textkorrektur

Lemma N3a und die quantitative Ungleichung in N3 sind korrekt. Insbesondere stimmen die Aufteilung in kernnahe und nabenlastige Flächen, der Faktor $4/\theta^2$ und die Abschätzung

$$ |H_\theta|<\frac{4(q+1)d}{\theta}. $$

Für festes $C,\theta$ folgt tatsächlich die Alternative:

- **Kernzweig:** Ein fester Anteil der Gesamtmasse liegt im Spaltenmittel auf Kernen.
- **Nabenzweig:** Eine Menge von $O_{C,\theta}(b)$ Zeilen trägt Paarmasse $\Omega_\theta(qB)$.

Die Aussage aus Nachtrag 49, dass **jede** Zeile dieser Ausnahmemenge in $\Omega(q)$ Überschussflächen liegt, lässt sich sogar unmittelbar beweisen:

$$ a(x)\le 2e(x). $$

Ohne Abstand-eins-Nachbarn folgt dies aus der Vereinigung der Zweierträger. Mit einem Abstand-eins-Nachbarn liegt $x$ in mindestens $n-1$ Überschussflächen. Somit gilt für jedes $x\in H_\theta$

$$ e(x)\ge \frac{a(x)}2>\frac{\theta(q+2)}4. $$

Das ist stärker als die Mittelwertaussage des Opus-Beweises.

**Textkorrektur:** Die in §3 zusätzlich genannten $\Omega(q^2)$ anderen Zeilen pro Nabe sind zunächst nur als Paarinzidenzen mit Multiplizität nachgewiesen. Abstand-eins-Paare können mehrfach gezählt werden.

**Belegart-Empfehlung:** B für Nr. 203 einschließlich der punktweisen Überschussflächen-Schranke. Der Ausschluss des Nabenzweigs bleibt offen.

## **3. N6 – Kriterium B_N (Nr. 206)**



Implikation hält

Lückendiagnose zu korrigieren



**N6(a):** $B_N\Rightarrow$ Lemma Z trägt, sofern (M) eine zulässige Farbe unter den *verborgenen* Farben einer geeigneten beobachteten Familie liefert. Die beiden numerischen Zulässigkeitsschranken allein genügen dafür nicht. Dies sollte in (M) ausdrücklich stehen.

**N6(b):** Die Quadratwurzelabschätzung ist korrekt für hinreichend große $q$. Allerdings lässt sie sich unter Verwendung der vollständigen Definition von $\mathcal R$ wesentlich verschärfen.

### **Verschärfung: Lineare statt Quadratwurzelschwelle**

Setze $T=16Cb/q^2$. Für eine Fläche schreibe

$$ u=|X\cap F|,\qquad v=|X'\cap F|. $$

Dann gilt

$$ (u-1)_++(v-1)_+ \le (u+v-2)_+ +\mathbf1_{\max(u,v)\ge2}. $$

Die beiden Terme rechts werden durch die dritte Klassenbedingung aus #383 beziehungsweise durch die angenommene Verletzung von $F_M$ kontrolliert. Über alle Orientierungen folgt

$$ \sum_F[(u-1)_++(v-1)_+] \le16C(1+1/q)b. $$

Auf Flächen mit höchstens $L$ Punkten je Farbe gilt ferner

$$ u(u-1)+v(v-1) \le L[(u-1)_++(v-1)_+]. $$

Wählt man nun

$$ \boxed{L=\frac{\mu q}{33C},} $$

so tragen diese Flächen für $q\ge32$ höchstens die Hälfte der geforderten Masse $\mu qb$.

**Folglich muss bei jeder Verletzung von**$F_M$**mindestens die Hälfte der Masse auf Kernflächen mit linear in**$q$**wachsender Besetzung liegen.** Die Quadratwurzelschwelle aus N6 ist nicht optimal.

### **Verbleibende Lücken**

Es bleiben drei getrennte Aufgaben: Ausschluss des Nabenzweigs, Lokalisierung der Kernmasse auf zulässigen verborgenen Farben und Ausschluss der entsprechend massiven schweren Flächen in $\mathcal R$.

Die bloße Existenz schwerer Flächen ist nicht gleichbedeutend mit einer Verletzung von $F_M$. Auch ist Korollar Z(a) nicht unmittelbar auf die abstrakten Kernmengen im Lochschnitt übertragbar.

**Belegart-Empfehlung:** B für die präzisierte Implikation N6(a) und die notwendige Bedingung N6(b). Die neue lineare Verschärfung zunächst C, bis zur unabhängigen Gegenlese. $B_N$ selbst bleibt offen.

## **Empfehlung für Nachtrag 49**

| Nr. | Urteil                                       | Empfohlene Belegart        |
| --- | -------------------------------------------- | -------------------------- |
| 202 | Hält mit Textkorrektur                       | B                          |
| 203 | Hält; punktweise sogar stärker               | B                          |
| 206 | Implikation hält; Lückendiagnose korrigieren | B, Verschärfung zunächst C |

**Forschungsrelevanter Befund:** Für die Lochschnitt-Linie muss möglicherweise gar nicht das gesamte Intervall ab $\sqrt q$ untersucht werden. Die Klassenbedingungen reduzieren das Hindernis in $F_M$ bereits auf Flächen der Größe $\Omega(q)$. Das macht den Anschluss an Lemma R wesentlich präziser.

Alle drei Prüfpunkte bearbeitet. Reine mathematische Gegenlese, keine numerische Nachrechnung und keine Repo-Änderung.