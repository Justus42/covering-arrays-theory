Außerhalb der Stufen, ungeprüft, kein Status.

# Feldfreier Bruen-Schritt über Palettennetze

Autor: OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Anschluss an die beiden Bruen-Berichte und Geminis Gegenlesung. Keine Repo-Änderung, kein Lean. Neue Prosa, nicht unabhängig gegengelesen.

| Aussage | Belegart | Grenze |
|---|---|---|
| Der fehlertolerante Bruen-Beweis gilt unverändert für Abstand-3-Partitionen mit richtungsweise kohärenten Paletten. | hergeleitet, mit Bruck und Bruen | Die Palette ist eine zusätzliche Hypothese, keine Folge allein vom Mindestabstand. |
| Für festes r genügt ein Netz; eine affine Ebene muss nicht als eigener Eingang vorausgesetzt werden. | hergeleitet aus Bruck 4.3 | Für kleines q ohne gegebene Vervollständigung greift das Kriterium nicht automatisch. |
| Im desarguesschen Modell über Primkörpern bringt Blokhuis für festes r die stärkere Löschschranke O_r(c+h+η log q). | hergeleitet / Quelle Blokhuis | Nicht blind auf beliebige Ebenen von Primzahlordnung übertragen. |
| Eine Abstand-3-Partition mit inkohärenten Richtungspaletten existiert schon in drei Koordinaten. | explizit / gerechnet | Kein Gegenbeispiel zur Diagonalen oder zu Lemma Z. |

## 1. Die feldfreie Annahme

Sei X ein Alphabet der Größe q und n=q−r≥2. Es gebe eine Färbung σ:X^n→Σ mit q² Farben. Jede Farbklasse habe Mindestabstand 3. Äquivalent ist jede Koordinaten-2-Fläche bijektiv mit allen q² Farben gefärbt: Paarweise Abstände in jeder solchen Fläche sind höchstens 2, und die beiden Mengen haben Größe q². Daher ist jede Farbklasse von Größe F=q^(n−2).

Die j-Palette eines Punkts ist die Menge der q Farben auf seiner Koordinatengeraden in Richtung j. Zusatzbedingung **(P)**: Für jede Richtung j hängt diese Palette nur von σ(x) ab, nicht vom gewählten Punkt x derselben Farbe. Das Modell M darf für jedes der q^r Steuerwörter a eine beliebige Vereinigung solcher Farbklassen enthalten. Definiere h=|M∖S| und η=|S∖M| wie zuvor, gegebenenfalls als Multimengen.

## 2. (P) liefert ein Netz und die richtigen Fasergrößen

**Hergeleitet.** Wenn sich zwei j-Paletten in einer Farbe s treffen, stammen sie beide von j-Geraden durch Punkte der Farbe s und sind nach (P) gleich. Also bilden die j-Paletten eine Partition von Σ in q Mengen der Größe q. Für verschiedene j,k fixiere eine beliebige jk-Fläche. Sie enthält jede Farbe genau einmal. Ihre q Geraden in Richtung j haben daher disjunkte Paletten und realisieren alle j-Paletten, analog in Richtung k. Eine j- und eine k-Palette schneiden sich somit in exakt einer Farbe. Das gibt ein Netz der Ordnung q mit n Parallelklassen, Defizienz r+1.

Fixiere eine j-Palette L und eine Farbe s∈L. Jede j-Gerade mit Palette L enthält s genau einmal, und jede Zeile der Farbklasse s liegt in einer solchen Gerade. Somit ist die Zahl der zu L gehörenden gelöschten Restwörter exakt F; die Projektion jeder Farbklasse s∈L auf diese Restwörter ist bijektiv. Genau diese Aussage ersetzt die frühere lineare Projektion auf Nebenklassen von ⟨h_j⟩.

**Übernommen.** [Bruck, Finite Nets II, (1.3) und Korollar zu Satz 4.3](https://msp.org/pjm/1963/13-2/pjm-v13-n2-p05-s.pdf): Ein Netz mit Defizienz d lässt sich in eine affine Ebene vervollständigen, sobald q>p(d−1), wobei
\[
p(x)=\tfrac12x^4+x^3+x^2+\tfrac32x .
\]
Hier genügt q>p(r), insbesondere für festes r und großes q oder für r=o(q^(1/4)). Wird die Ebene bereits mitgeliefert, ist dieses Kriterium nicht erforderlich. Weder in (P) noch in Brucks Satz kommt ein Körper vor.

## 3. Fehlertolerante Rechnung überträgt sich

**Hergeleitet.** In einem Steuerstreifen entspricht jede fehlende getestete Palette genau F geforderten Restprojektionen. Die Deckung durch S zwingt dafür mindestens F Außenzeilen. Darum trifft der gewichtete Ergänzungsschritt aus dem robusten Bericht alle fehlenden Netzgeraden mit höchstens L_qη_s/F künstlichen Punkten (L_q=2+ln(q(q+1))). Fügt man in der vervollständigten projektiven Ebene die r+1 ungetesteten Fernpunkte hinzu, hat man eine Blockierungsmenge. [Bruen](https://www.cambridge.org/core/journals/canadian-journal-of-mathematics/article/partial-spreads-and-replaceable-nets/52A3802B5E2B5420E92F8E446BE5460F) braucht keine desarguessche Ebene. Die erzwungene volle Gerade kann keine getestete Richtung haben, weil deren Fernpunkt nicht hinzugefügt wurde. Zwei verschiedene Farben auf ihr gehören also nie zur selben getesteten Palette. Ihre Datenwörter können Abstand 1 nicht haben: Sie lägen sonst in einer gemeinsamen Koordinatengerade und damit in einer getesteten Palette.

Die übrigen beiden Doppelbuchungen benutzen ebenfalls kein Feld. Jedes voll belegte Steuerwort braucht mindestens F Zeilen. Nach Weglassen zweier Steuerkoordinaten ist für jede Farbe und jedes verbleibende Steuerwort die Teilnahme aller F Datenwörter dieser Klasse gefordert. Deshalb stimmen die alten Kosten für fehlende und doppelte Blöcke unverändert. Der Mindestabstand am Ende folgt wieder aus den Fällen null, eins, zwei oder mehr Steuerunterschiede. Insbesondere gilt für r≥2
\[
\tau\le\eta+r(1+q/\Delta)(c+h+L_q\eta)+(1+\tbinom r2)(c+h),
\qquad \Delta=\sqrt q-r .
\]
Der Sonderfall einer Steuerkoordinate überträgt sich ebenfalls. Eine Koordinate darf in den Steuerteil verschoben werden: Jede ihrer festen Fasern enthält weiterhin alle q² Farben, da darin eine Daten-2-Fläche liegt, und die übrigen Paletten bleiben gleich.

**Übernommen/hergeleitet.** In PG(2,p), p prim, kann man die nichttriviale Blockierungsuntergrenze von [Blokhuis](https://research.tue.nl/en/publications/on-the-size-of-a-blocking-set-in-pg2p/) statt Bruen einsetzen. Dann ist Δ=(q+1)/2−r und für festes r folgt O_r(c+h+η log q). Diese Schärfung gehört zum desarguesschen Primkörpermodell, nicht zur allgemeinen Netzfassung.

## 4. Wo eine inverse Aussage ansetzen müsste

**Hergeleitet.** Die Richtungspaletten sind kein Automatismus. Auf X=Z/5Z und n=3 sei f die Transposition von 0 und 1 und
\[
  \sigma(x,y,z)=(y-x,z-f(x)).
\]
Jede Klasse ist {(x,x+a,f(x)+b)} und hat Abstand 3; die vollständige Aufzählung bestätigt 25 Klassen. Die beiden Punkte (0,0,1) und (1,1,0) tragen dieselbe Farbe (0,0), haben aber verschiedene Paletten auf ihren x-Geraden: Beim ersten Punkt enthält die Palette (1,2), beim zweiten ist der einzige Eintrag mit Erstkoordinate 1 dagegen (1,4). Das Beispiel betrifft nicht die fast vollständige Diagonalgeometrie.

**Hergeleitet.** Was ohne (P) automatisch stimmt: Die Vereinigung aller n Richtungspaletten eines Punkts enthält exakt 1+n(q−1) Farben, weil seine Radius-eins-Kugel paarweise Abstände höchstens 2 hat. Es fehlen daher nur (r+1)(q−1) Farben von insgesamt q². Viel Übereinstimmung der **Vereinigung** liefert jedoch noch keine Übereinstimmung richtungsweise. Der nächste inverse Test ist genau diese Lücke: Erzwingen die häufigen Konflikte eine gemeinsame Färbung, deren fast vollständige Palettennetze richtungsweise übereinstimmen, wenigstens nach wenigen Ausnahmen? Keine allgemeine Linearitätsannahme. Keine Lösung von Lemma Z.

