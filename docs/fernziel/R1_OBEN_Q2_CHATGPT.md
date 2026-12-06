Stufe 1 endet mit einem Abbruch. Keiner der drei untersuchten Ansätze liefert \(\Delta\le Cq^2\) für alle ungeraden Primzahlpotenzen. Der stärkste Befund für Claudes Gegenlese ist eine mögliche Verschärfung von U5: Für einen vollständigen Reed–Solomon-Kern ergibt der Zeugenfilter \(\Delta=\Omega(q^{7/3})\), auch wenn die Zusatzspalte von allen drei Koeffizienten abhängen darf. Alle neuen Herleitungen haben Belegart C. Das Repo wurde ausschließlich gelesen. Auftrag auf dem gelesenen main-Commit

Überschuss \(\Delta=N-q^3\)	\(q=7\)	\(q=9\)	\(q=11\)	\(q=13\)

Tabellenobergrenze	127	216	539	897
1. Möbius-Bau mit drei Zusatzbahnen, geplantes Budget	126	216	330	468
1. Im selben Bahnmodell mindestens nötig	168	360	550	936
2. RS-Kern mit gebündelten Lücken, geplantes Budget	42	72	110	156
3. Rang mit Labels, obere Schranke aus der RL-Formel	2885	1408	9807	15743


Die Tabellenzeile ist jeweils das Minimum über alle Einträge mit \(t=3,\ v=q,\ k\ge q+2\). Die beiden geplanten Budgets sind keine Arraygrößen mit nachgewiesener Überdeckung. Verwendete ca_frame.csv

1. Möbius-Abbildungen mit drei affinen Zusatzbahnen

Bauprinzip. Für jede ungerade Primzahlpotenz \(q\) nehme ich \(q+1\) gewöhnliche Spalten auf \(\mathbf P^1(\mathbf F_q)\) und eine Zusatzspalte. Für jede der \(q+1\) möglichen Polstellen wähle ich eine Möbius-Abbildung mit diesem Pol, ersetze den Polwert durch ein Körpersymbol, belege die Zusatzspalte frei und wende auf das ganze Wort alle Abbildungen \(y\mapsto ay+b\), \(a\ne0\), an. Auf drei gewöhnlichen Spalten erscheinen so alle Tripel verschiedener Symbole, denn die eindeutig bestimmte Möbius-Abbildung für ein solches Tripel hat ihren Pol außerhalb der drei Stellen. Die \(q\) konstanten Zeilen und drei weitere affine Bahnen sollen die übrigen Muster decken, insbesondere die drei Lagen eines gleichen Symbolpaares.

Vorhersage. Mit \(h\) zusätzlichen nichtkonstanten Bahnen beträgt der Überschuss genau \(h q(q-1)\), bei \(h=3\) also \(3q^2-3q\). Das Budget liegt oberhalb der allgemeinen Untergrenze \(q^{3/2}/3\). Der Bau verwendet weder die Fusion aus U2b noch einen vorausgesetzten Kern aus U5 oder U6.

Hindernis. Jedes der \(q+1\) Ausgangswörter hat auf den gewöhnlichen Spalten genau ein gleiches Paar. Im Graphen dieser Paare gibt es daher eine Spalte \(x\) vom Grad höchstens zwei. Für mindestens \(q-2\) andere Spalten \(y\) tritt \(x=y\) in keiner Ausgangsbahn auf. Sei \(S_y\subseteq\{1,\ldots,h\}\) die Menge der Zusatzbahnen, in denen die Einträge an \(x,y\) gleich sind. Für verschiedene \(y,z\) verlangt Stärke 3 sowohl das Muster \(x=y\ne z\) als auch \(x=z\ne y\). Also sind \(S_y,S_z\) unter Inklusion unvergleichbar. Nach Sperner ist zwingend

\[
\binom{h}{\lfloor h/2\rfloor}\ge q-2.
\]

Schon auf den gewöhnlichen Spalten braucht man bei den vier Vergleichswerten mindestens \(4,5,5,6\) Zusatzbahnen. Damit liegt die Modelluntergrenze in allen vier Fällen über der Tabelle. Asymptotisch muss \(h\) wachsen.

2. Vollständiger RS-Kern mit einer stark besetzten Geraden je Richtung und Farbe

Bauprinzip. Für jede ungerade Primzahlpotenz \(q\) färbe ich die \(q^3\) Koeffizientenwörter des RS-Kerns mit \(q\) gleich großen Farbklassen. Zu jedem alten Spaltenpaar gehören \(q^2\) parallele Fasergeraden im Koeffizientenraum. Das Wunschprofil konzentriert für jede Farbe und Richtung alle Wiederholungen auf eine vollständig besetzte Gerade und belegt jede andere getroffene Gerade einfach. Dann fehlen genau \(q-1\) Paarwerte je Farbe und Richtung, die dieselben \(q-1\) Reparaturzeilen der Farbe über alle Richtungen schließen müssten.

Vorhersage. Das ergäbe \(d=q(q-1)=q^2-q\), mit Leitkonstante 1. Das Budget erfüllt K4 und liegt bei allen vier \(q\) über der aufgerundeten U5-Grenze von \(32,58,92,134\). U2b betrifft Fusion. Die Färbung darf alle drei RS-Koeffizienten verwenden, U6 greift also nur bei einer zusätzlichen Faktorisierung. Der frühere Bauplantest erreichte bei \(q=7\) den Überschuss 252. Seine Grenze von drei gleichzeitig schließbaren \(a\ne b\)-Lücken galt für den konkreten Rahmen C5. U5/U6 mit Gegenlese · Bauplantest §§4–5

Hindernis, auch für beliebige Färbungen des vollständigen RS-Kerns. Der folgende Filter ergibt als Satzkandidaten

\[
\boxed{\displaystyle
d\ \ge\ \left(\frac{1}{6\sqrt[3]{6}}-o(1)\right)q^{7/3}.}
\]

1. Für eine Farbe seien \(n\) ihre Kernzeilenzahl, \(r\) ihre Reparaturzeilenzahl und \(b=n-q^2+r\). In jeder Richtung fehlen höchstens \(r\) der \(q^2\) Fasergeraden. Damit ist die Zahl der Belegungen über die erste Belegung je getroffener Gerade hinaus höchstens \(b\). Insbesondere ist \(b\ge0\). Über die Farben summieren sich sowohl \(r\) als auch \(b\) zu \(d\). Wähle eine Farbe mit \(r+b\le2d/q\).
2. Für den asymptotischen Schluss genügt jede Teilfolge mit beschränktem \(d/q^{7/3}\). Dort hat die gewählte Farbe \(n=q^2+b-r=(1+o(1))q^2\) Punkte. Sei \(E\) die Zahl ihrer ungeordneten Punktpaare in den \(J=\binom{q+1}{2}\) RS-Richtungen. Die Spektralrechnung U5a, auf den Indikator dieser einen Farbe angewandt, liefert mit \(D=(q^3-q)/2\)

\[
   2E\ge (D+q)n^2/q^3-qn=(1/2-o(1))q^4.
\]

3. Sei \(M_v\) die größte Geradenbelegung der Farbe in Richtung \(v\). Eine Gerade mit \(m\ge1\) Punkten trägt \(m(m-1)\le M_v(m-1)\) geordnete Paare bei. Aus Schritt 1 folgt \(2E\le b\sum_v M_v\).
4. Wähle \(L\) minimal mit \(\binom{L+3}{3}>n\). Es gibt ein von null verschiedenes Polynom vom Grad höchstens \(L\), das auf der ganzen Farbklasse verschwindet. Außerhalb der Nullrichtungen seines höchsten homogenen Teils gilt \(M_v\le L\), durch Einschränkung auf eine Gerade. Es gibt höchstens \(Lq+q+1\) Nullrichtungen, denn im affinen Chart hat das dehomogenisierte Polynom höchstens \(Lq\) Nullstellen, und die Ferngerade hat \(q+1\) Punkte. Also

\[
   \sum_v M_v\le JL+q(Lq+q+1)
      \le(3/2+o(1))q^2L,\qquad
   L=(\sqrt[3]{6}+o(1))q^{2/3}.
\]

Einsetzen von \(b\le2d/q\) in Schritt 3 und Vergleich mit Schritt 2 gibt die eingerahmte Konstante.

Damit scheitert auch eine Lockerung des Wunschprofils, bei der man die Wiederholungen beliebig verteilt. Der Filter benutzt die affinen Geraden des RS-Koeffizientenraums. Für einen beliebigen nichtlinearen OA-Kern bleibt aus den gelesenen Quellen U5 maßgeblich. Spektralrechnung und Farbbudget in R1_OBEN §§4.1–4.4

3. Rangbau mit Labels bei \(t=3\)

Bauprinzip und Vorhersage. RL ist für alle ungeraden \(q\ge3\) mit einer Primzahlpotenz \(s\le q-1\) anwendbar. Die Labels bilden das Alphabet auf \(\mathbf P^1(\mathbf F_s)\) ab, und die Rangbedingung wählt die Wörter aus. In R1 ist \(r=k-t=q-1\), während die R2-Zeile \(r=3\) verwendet. Für festes \(g=q-1-s\) gibt die RL-Formel hier den Überschuss \((e^{g+1}-1+o(1))q^3\), bereits bei \(g=0\) mit kubischer Ordnung. RL und RG §§3.1–3.2 · R1- und R2-Zeilen

Hindernis auch für optimierte Matrizen. Fixiere drei Spalten. Nach RG(a) enthält das Rang-Array in jeder der übrigen \(q-1\) Koordinatenrichtungen mindestens \(q\) volle Achsengeraden. Ihre Vereinigung \(U\) hat daher mindestens \(q^2(q-1)\) Punkt-Geraden-Inzidenzen. Für einen uniformen Punkt \(X\) von \(U\) ist die mittlere Zahl solcher Geraden durch \(X\) höchstens \(\sum_j H_q(X_j\mid X_{-j})\le H_q(X)=\log_q|U|\): Eine volle Faser trägt genau eine Einheit bedingter Entropie bei. Jede von \(U\) getroffene Zelle der drei fixierten Spalten enthält mindestens \(q\) Punkte. Deshalb

\[
d\ge(1-1/q)|U|
  \ge \frac{(1-1/q)q^2(q-1)}{\log_q N}.
\]

Für \(N\le2q^3\) folgt \(d\ge(1/3-o(1))q^3\), für größere \(N\) unmittelbar ebenfalls. Dieser Filter gilt für die vollständigen RL-Rangarrays einschließlich wiederholter Labels. Er verträgt sich mit K4 und benötigt keine der Voraussetzungen von U2b, U5 oder U6.

Vollständige Vorab-Rechnung

Aufruf mit der oben verlinkten Tabelle: python3 stufe1.py ca_frame.csv. Der Git-Blob der verwendeten CSV ist 98ef5313d87156cda7668ef66d0d7394b3677c1b.

import csv
import sys
from fractions import Fraction
from math import comb, prod

fields = {7: 5, 9: 8, 11: 9, 13: 11}
with open(sys.argv[1], newline="", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))

print("q k N Tabelle Moebius_h3 h_min Moebius_min RS_Ziel U5 RL")
for q, s in fields.items():
    k = q + 2
    n = min(int(row["N"]) for row in rows
            if int(row["t"]) == 3 and int(row["v"]) == q
            and int(row["k"]) >= k)
    h = next(i for i in range(q) if comb(i, i // 2) >= q - 2)
    unit = q * (q - 1)
    u5 = (q * (q - 1)**2 + q) // (q + 1)
    p = 1 - prod(1 - Fraction(1, s**j) for j in range(q - 1, 2*q + 1))
    rl = (q**k * p) // 1 - q**3
    print(q, k, n, n - q**3, 3*unit, h, h*unit, unit, u5, rl)

Unveränderte Ausgabe:

q k N Tabelle Moebius_h3 h_min Moebius_min RS_Ziel U5 RL
7 9 470 127 126 4 168 42 32 2885
9 11 945 216 216 5 360 72 58 1408
11 13 1870 539 330 5 550 110 92 9807
13 15 3094 897 468 6 936 156 134 15743

Stufentor. Die allgemeine quadratische Obergrenze bleibt offen. Zur Gegenlese stehen insbesondere der Schritt vom Farbbudget zur Summe der Geradenmaxima in Idee 2 und die Entropieabschätzung in Idee 3. Stufe 2 wartet auf dein OK.