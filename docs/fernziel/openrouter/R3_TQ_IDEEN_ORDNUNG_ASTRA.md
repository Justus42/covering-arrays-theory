> **OpenRouter-Antwort**
>
> - Modell: openai/gpt-6.2-astra
> - Betreiber: OpenAI (laut OpenRouter)
> - Datum: 09.12.2026, 07:05
> - Batch: Auftrag openrouter:batch-1796793374-mj97KzPBhbJ9N3xytAM5, abgegeben 09.12.2026, 06:16, fertig 09.12.2026, 06:25
> - Eingelesene Dateien: speichert OpenRouter nicht (siehe Abgabe-Meldung)
> - Tokens: Eingabe 68.007 · Ausgabe 22.852 (davon Denken 21.357) · gesamt 90.859
> - Kosten laut OpenRouter: 0,73 US-$
> - Datenregel: Batch: laut OpenRouter kein Training (Konto-Regel und Betreiber aus provider.only); kein ZDR, 30 Tage gespeichert, USA
> - Denkstufe: high
> - finish_reason: stop

---

**Vermutung:** Ja, \(d/q^{q-2}\to\infty\). Einen Beweis sehe ich nicht. Ich würde nicht versuchen, \(\bar\rho\) allein näher an \(3\) zu drücken.

**Beweis (Prüfung des Hinweises).** Setze \(B=q^q\), \(J=\binom{q+2}{2}\) und \(R=n_0+qP_1+Z+G-\bar\rho\,qJd/3\ge0\). Q4 ergibt exakt
\[
\frac{(q-1)B}{qJd}
=1+\frac{q+1}{qJ}-\frac{\bar\rho}{3}-\frac{R}{qJd}.
\]
Die linke Seite geht genau dann gegen null, wenn \(d/q^{q-2}\to\infty\). Nötig ist also, dass **die Summe** \(\bar\rho/3+R/(qJd)\) gegen \(1\) geht. Die vorgeschlagene Dichotomie folgt nicht: \(R\) kann nach derselben Gleichung gar nicht schneller als \(q^3d\) wachsen.

### 1. Was im Komplement eines schweren Gitters bezahlt werden muss

**Beweis (erstes Prüflemma).** Sei \(F\) eine \(ij\)-Fläche mit Projektionsmengen \(A,B'\), Größen \(a,b\), und sei \(V=([q]\setminus A)\times([q]\setminus B')\) als Teil von \(F\) aufgefasst. Betrachte alle zu \(F\) parallelen Flächen, die sich in genau einem Festwert von \(F\) unterscheiden. Sei \(W_F\) die Zahl ihrer Arraypunkte mit \(ij\)-Wertepaar außerhalb von \(V\). Setze \(D_F=\sum_{p\in V,\,k\ne i,j}(|S\cap L_k(p)|-1)_+\). Dann gilt ohne Isolation
\[
 W_F+D_F+\sum_{p\in V}(t(p)-1)_+
 \ \ge\ q(q-1)-(q-a)(q-b).
\]
Denn die \(q(q-1)\) parallelen Flächen liefern je mindestens einen Punkt. Über \(V\) zählen die belegten transversalen Geraden zunächst \(\sum_{p\in V}t(p)\), ihre Wiederholungen genau \(D_F\). Jeder in \(W_F\) gezählte Punkt teilt dagegen eine senkrechte Nichtsingleton-Fläche mit einem Punkt von \(S\cap F\).

**Beweis (kleine Kontrollrechnung).** Über die Flächen mit \(m_F\ge3\) summiert, beträgt die rechte Seite laut den gemessenen Projektionsgrößen bei \(q=4\) genau \(51\cdot10+48\cdot11+12=1050\), bei \(q=5\) genau \(5250\cdot16+250\cdot19=88750\). Das sind lokale Forderungen, noch keine mehrfachzählungsfreie globale Schranke.

**Skizze.** Bei \(a=b\sim\delta q\), \(0<\delta<1\), fordert das Lemma das \((2/\delta-1+o(1))\)-Fache der eigenen Gittergröße. Ein Zahler \(p\in V\) mit \(t(p)\ge2\) gehört aber zu einem Gitter mit **zwei anderen Achsen**; \(F\) selbst kann diesen Beitrag nicht bezahlen. Der nächste kleine Auftrag wäre, in den beiden Arrays für jeden solchen \(p\) die Zahl der fordernden schweren \(F\) zu zählen, getrennt von Wandzahlungen \(W_F\) und Geradenwiederholungen \(D_F\). Erst wenn sich die Mehrfachnutzung begrenzen lässt, lohnt eine Iteration über die empfangenden Flächen. Anders als Q benutzt das die Lage im 4-Schnitt, anders als J2 lässt es fehlende Singleton-Wände ausdrücklich als Zahlung zu.

**Vermutung (Erfolgsaussicht: mittel).** Der lokale Faktor ist für mittlere Profile echt größer als eins; entscheidend ist, ob er nach Abzug der Mehrfachzahlungen erhalten bleibt.

### 2. Schwere Gitter müssen fast jede Gerade treffen – mit Singleton-Wänden

**Beweis (erstes Prüflemma).** Fixiere eine Richtung \(i\). Für ein Gitter \(G_F\) mit freien Achsen \(j,k\ne i\) behalte nur Punkte \(p\), für die \(F_{ij}(p)\) und \(F_{ik}(p)\) beide Singletons sind. Schon die so verkleinerten Gitter mit \(m_F>\mu\) treffen alle bis auf höchstens
\[
 (B+d)+q(q+1)d+(\mu+2)Jd
\]
der \(qB\) Geraden der Richtung \(i\), für jedes \(\mu\ge2\).

**Beweis.** Streiche belegte \(i\)-Geraden und solche in einer Nichtsingleton-Fläche mit freier Achse \(i\); das kostet höchstens die ersten beiden Terme. Auf jeder übrigen Geraden liefern die \(q+1\) transversalen Singleton-Flächen je einen \(i\)-Wert. Zwei Werte stimmen überein. Genau dort liegt ein Gitterpunkt mit den verlangten beiden Wänden; seine \(jk\)-Fläche enthält zwei verschiedene Zeugen, weil die Gerade unbelegt ist. Leichte Nichtsingletons können höchstens \(\sum_{2\le m_F\le\mu}a_Fb_F\le(\mu+2)Jd\) Geraden bezahlen.

**Skizze.** Bei \(d\le Cq^{q-2}\) und \(\mu=\lfloor\sqrt q\rfloor\) müssen diese verkleinerten Gitter somit **in jeder Richtung** einen Anteil \(1-O_C(q^{-1/2})\) der Geraden treffen. Das ist ein anderes Ziel als die Volumenschranke von Satz T: Für einen Widerspruch genügt *eine* Richtung mit positivem ungetroffenem Anteil. Prüfen würde ich die Überlappung der Projektionen nach Weglassen der \(i\)-Koordinate, wobei die beiden Singleton-Wände für jedes \(i\) neu bestimmt werden. Weder ein guter \(\rho\)-Wert noch Isolation einer ganzen Fläche ist nötig.

**Vermutung (Erfolgsaussicht: gering).** Die fast vollständige Überdeckung ist ein scharfer Test für verstreute Bauvorschläge, aber beschränkte mittlere Überdeckungszahl allein erzwingt keine Lücke.

**Skizze (Priorität):** Zuerst Ansatz 1, weil die Zählung der Mehrfachzahler unmittelbar prüft, ob aus dem lokalen Faktor größer als eins ein wiederholbarer Gewinn werden kann.
