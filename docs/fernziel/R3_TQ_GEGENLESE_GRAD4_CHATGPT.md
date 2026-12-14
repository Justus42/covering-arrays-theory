# Gegenlese Grad 4 (ChatGPT)

**Auftrag:** `docs/fernziel/AUFTRAG_CHATGPT_GEGENLESE_GRAD4.md`  
**Repo:** Justus42/covering-arrays-theory, `main`, ausschließlich lesend.  
**Fixierter Lesestand:** [`ded299ec9e00c9d64bad1986ab9afcffa1a49c77`](https://github.com/Justus42/covering-arrays-theory/commit/ded299ec9e00c9d64bad1986ab9afcffa1a49c77).  
**Gegenstand:** Nr. 118/119, Abnahme Nachtrag 21. Kein Statuswechsel durch diese Datei selbst.

## 0. Urteil und Belegart

**Kein Fehler in der Relaxation oder der Schlussregel. Keine Abbruchregel ausgelöst.** Auch die als exakt bezeichnete 20-Bit-Kontraktion ist für das konkret verwendete Modell q=4, R tatsächlich exakt: unten folgt eine Schranke für *sämtliche* Zwischensummen, nicht bloß für die ausgegebenen Endwerte. Die dualen Faktoren sind echte ganzzahlige Gram-Faktoren; es braucht keine Annahme über SCS-Optimalität.

Ich empfehle **B für Nr. 118 aufgrund der unabhängigen mathematischen Gegenlese des Modells und des exakten Prüfers, zusammen mit den vier archivierten positiven Zertifikatsprüfungen**. Dabei ausdrücklich vermerken: **kein unabhängiger vollständiger Solver-Replay**. Falls B nach der projektinternen Praxis bei numerisch erzeugten Zertifikaten zwingend einen erneuten vollständigen Lauf oder die Prüfung separat gespeicherter Dualfaktoren verlangt, bleibt die konkrete Zahl vorläufig C bis zu diesem Replay; der Beweisweg selbst ist gegengelesen. Ich behaupte keine unabhängig erneut erzeugten vier Dualzertifikate. Die Originalfaktoren L, λ, μ sind in den gelesenen Rohdateien nicht enthalten.

| Aussage | Urteil | Vorgeschlagene Belegart |
|---|---|---|
| Echte 0/1-Menge liefert symmetrisierten Momentpunkt | Ja, direkt durch Mittelung von Auswertungen | B |
| Punktbahnen und Formenbahnen, q=4 | korrekt; Bahnanzahlen unabhängig ganzzahlig bestätigt | B |
| Momentblöcke, Nullmodus, Paarzeilen, Lokalisierung, Summengleichungen, parallele Geradenprodukte | korrekt | B |
| Schlussregel mit y₀=1, 0≤yᵤ≤1 | korrekt | B |
| Dual-PSD und rationale Kontraktion in `cert.py`, q=4/R | korrekt, einschließlich der Gleitkomma-Zwischensummen (s. §3) | B |
| Nr. 118, δ≥19 für echte W in A₄ | trägt nach Code-Gegenlese und archivierten Läufen; kein neuer Solverlauf | B empfohlen mit diesem Vermerk; bei Replay-Pflicht C bis Replay |
| Obere Schranke 24 | übernommen aus Nr. 66; nicht neu geprüft | unverändert |
| δ=19 numerisch zulässig, Schwellen der Relaxationen | kein exaktes primales Zertifikat | Messung |
| Nr. 119: geringe Verbesserung ohne Zweiwertigkeit, Box-Fassung, Lokalisierungsvergleiche | plausibel, durch Originalprotokolle gestützt | Messung |
| Asymptotisches Wachstum / Z-T im vollen Rang | kein Schluss aus diesen Daten | offen |

**Lesebasis (jeweils fixierter Commit):** [Auftrag](https://github.com/Justus42/covering-arrays-theory/blob/ded299ec9e00c9d64bad1986ab9afcffa1a49c77/docs/fernziel/AUFTRAG_CHATGPT_GEGENLESE_GRAD4.md), [Bericht](https://github.com/Justus42/covering-arrays-theory/blob/ded299ec9e00c9d64bad1986ab9afcffa1a49c77/docs/fernziel/claude/R3_TQ_GRAD4_CLAUDECODE.md), [Abnahme](https://github.com/Justus42/covering-arrays-theory/blob/ded299ec9e00c9d64bad1986ab9afcffa1a49c77/docs/fernziel/R3_TQ_ZT_ABNAHME_CLAUDE.md) Nachträge 20–21, Gegenlese Pseudo §§1–2, [Quellcode und Rohdateien](https://github.com/Justus42/covering-arrays-theory/tree/ded299ec9e00c9d64bad1986ab9afcffa1a49c77/scripts/fernziel/grad4): `g4core.py`, `canon.c`, `g4sdp.py`, `g4solve.py`, `cert.py`, vier `cert_q4_bin_d*.txt`, Negativkontrolle und die in §5 diskutierten Messungen.

## 1. Relaxation

### 1.1 Symmetrisierung und Momentvariablen

Sei H die Nullsummenhülle in F_q^(q+1), n=q^q, A=q^(q−1), N=A+δ. Eine echte blockierende Menge W hat Indikator x und trifft jede affine Gerade mit Richtung e_i−e_j. Für g aus der endlichen Gruppe G definiere x^g als den Indikator von gW. Die Funktionaldefinition

    L(P) = (1/|G|) Σ_g P(x^g)

auf Polynomen vom Grad höchstens 4 ist der gesuchte Zeuge. Translation, Koordinatenpermutation, globale Skalierung und Feldautomorphismus erhalten H, die Geradenfamilie und N. Galois wirkt semilinear; die Schreibweise als direktes Produkt von Skalaren und Galois im Bericht ist formal durch ein Semidirektprodukt zu ersetzen. Der korrekte Faktor ist ΓL(1,q)=F_q* ⋊ Gal, der mit den Koordinatenpermutationen kommutiert. Die Implementierung `lin_maps` verwendet genau diese Abbildungen. Es ist kein mathematischer Fehler in der Mittelung.

Setze y(S)=L(Π_{p∈S} x_p). Wegen x_p²=x_p darf man Multimengen auf Mengen reduzieren. Die Invarianz unter G folgt durch Umindizierung des Mittels. Insbesondere y(∅)=1. Kein Momentprodukt von Grad >4 wird verwendet.

`canon.c`: Für jede Wahl eines Basispunkts, aller Ordnungen der übrigen Punkte und aller semilinearen Skalierungen wird die Differenzmatrix gebildet und ihre Koordinatenzeilen werden sortiert. Gleiche Codes implizieren bei festem m Gleichheit zweier solcher Matrizen bis auf Zeilenpermutation, somit eine erlaubte affine semilineare Transformation der Mengen; umgekehrt führen äquivalente Mengen zur gleichen Menge der möglichen Codes. Die feste Basis-q-Darstellung ist injektiv und passt bei q=4 in 30 Bits (5 Zeilen, je höchstens 3 Basis-4-Ziffern); kein Überlauf oder Übergriff auf die Größenbits ab 58. Der Code für m=0,1 ist korrekt. `g4core.py` verwendet F₂[w]/(w²+w+1), XOR für Addition und Tr(1)=0, Tr(w)=Tr(w+1)=1.

Die unabhängige Burnside-Zählung im Anhang liefert [1,1,5,52,1386] Bahnen für Mengengrößen 0…4 und damit U=1445. Sie benutzt nicht `canon.c`. Sie ist eine zusätzliche Größenkontrolle, keine vollständige Einzelvergleichsprüfung sämtlicher kanonischer Codes.

### 1.2 Momentblöcke

Für jedes reelle Polynom P vom Grad ≤2 gilt L(P²)≥0. Die volle Momentmatrix ist daher PSD. Schreibe X_R(t)=Π_{r∈R} x_{t+r}, R={0} oder R={0,z}. In Charakteristik 2 ist χ_f(t)=(-1)^Tr(f(t)). Setze P_R=Σ_t χ_f(t)X_R(t). Aus Translationsinvarianz folgt

    L(P_R P_R') = n Σ_u χ_f(u) y(R ∪ (u+R')).

Damit ist jeder Nichtnullmodus des Codes eine Gram-Matrix, bis auf positiven Faktor n. Ist χ_f(z)=−1, so ist P_{\{0,z\}}=0, denn X_R(t+z)=X_R(t). Das Entfernen solcher Zeilen ist korrekt. Für jeden nichttrivialen Charakter gibt es 128 Kernelemente, darunter 0, also 127 zulässige Paarzeilen plus eine Punktzeile. Der konstante Modus benutzt dagegen P_R/n zusammen mit dem konstanten Polynom 1; daraus folgen exakt 1/n im gewöhnlichen Teil, y(R) in der leeren Zeile/Spalte und 1 in der Ecke. Dies entspricht `g4sdp.py`, auch wenn die Formel im Bericht den Nullmodus-Skalierungsfaktor nicht ausdrücklich nennt.

Jeder additive Charakter wird eindeutig durch eine F_q-lineare Form mittels der Spur dargestellt (Nichtentartung der Spurpaarung); Koeffizienten modulo einer additiven Konstanten repräsentieren dieselbe Form auf H. `form_reps` klassifiziert die Wertvielfachheiten dieser Koeffizienten unter affinen semilinearen Abbildungen. Die Verschiebung der Koeffizienten ist eine Wahl des Vertreters, keine zusätzliche geometrische Symmetrie. Da G die Momente invariant lässt, liefern äquivalente Formen permutierte bzw. bei anderer Basiswahl äquivalente Gram-Bedingungen. Für die benötigte Richtung der Relaxation genügt bereits, dass jeder ausgewählte Block PSD ist. Die unabhängige Rechnung findet sechs Formenbahnen der Größen 1,15,30,60,60,90, zusammen 256. Die sieben Blockdimensionen einschließlich Lokalisierung sind somit 257, 5×128, 257.

Für ungerades q kann man analog mit P_(R,s)=Σ_{t:Tr(f(t))=s} X_R(t) arbeiten. Die im Bericht angegebene rationale Matrix ist deren Gram-Matrix geteilt durch n/p; bei q=3 ist die Spur die Identität. Das genügt auch dort für die notwendige Richtung. Für Nr. 118 wird nur q=4 gebraucht.

### 1.3 Lokalisierung und Gleichungen

Für ℓ₀=F_q(e₀−e_q) ist g(x)=Σ_{s∈ℓ₀}x_s−1 für jedes x^h nichtnegativ. Somit ist für m=(1,(x_a)_{a∈H}) und jeden reellen Vektor c

    cᵀ L(g m mᵀ)c = L(g (cᵀm)²) ≥ 0.

Die Einträge sind Grad ≤3. `lok` erzeugt die q positiven Summanden und den negativen Summanden genau, einschließlich der leeren Zeile und aller Punktzeilen; wiederholte Indizes werden im Binärmodus zusammengelegt. Weil die Gruppe transitiv auf D-Geraden wirkt, ist die Wahl ℓ₀ legitim. Es braucht keinen invarianten Unterraum des Lokalisierungsblocks; der volle Block ist für echte W gültig.

Für jede Auswertung x^h gilt Σ_p x_p=N. Multiplikation mit x^S, |S|≤3, und Mittelung gibt Σ_p y(S∪{p})−Ny(S)=0. Die Erzeugung durch (0,a,b), mit Wiederholungen im Binärmodus, umfasst nach Translation alle nichtleeren Bahnen bis Größe 3; die leere Gleichung kommt separat hinzu. Selbst ein Weglassen von Gleichungen wäre für die notwendige Richtung unschädlich. Im vollen Modell sind 1+1+5+52=59 vorhanden. Im reduzierten Modell bedeutet Weglassen bei ungenutzten Variablen zunächst lediglich eine Lockerung; die allgemeine Behauptung, solche Gleichungen seien automatisch gemeinsam redundant, braucht ohne weitere Prüfung nicht verwendet zu werden.

Für parallele Geraden ℓ,ℓ' gilt E_ℓ E_ℓ'≥0. Ausmultipliziert ergibt das im symmetrisierten Modell die q² Zweipunktmomente, −2q y({0}) und +1. Das stimmt mit `gg`. Bei real/box kommen die gültigen Komplementprodukte hinzu. Für Nr. 118 ist nicht erforderlich, dass das Programm sämtliche Grad-2-LP-Ungleichungen impliziert: die in `bin` explizit gesetzten LP-Zeilen sind nur `gg`. Die pauschale Aussage „enthält jede Fassung das Grad-2-LP“ ist daher ohne eine gesonderte Implikationsrechnung nicht als bewiesen zu übernehmen. Die Untergrenze δ≥15 aus Nr. 114 wird separat verwendet, nicht aus dieser behaupteten Inklusion abgeleitet.

**Fazit Teilfrage 1:** Jede echte W liefert einen zulässigen Punkt sämtlicher Nebenbedingungen bei t=0. Keine Abbruchregel.

## 2. Duale Schlussregel

Aus §1 folgt 0≤y(S)≤1: jedes Monom hat bei einer 0/1-Auswertung Wert 0 oder 1, und das Mittel solcher Werte liegt in [0,1]. Anders ausgedrückt: Für eine feste Bahn O wird g^(-1)S unter gleichverteiltem g gleichverteilt auf O (die Fasern haben gleiche Stabilisatorgröße). y(S) ist genau der Anteil T∈O mit T⊂W. Diese Begründung gilt auch für das Bahnmittel und erfordert keine entsprechende Schranke für beliebige pseudomomentale SDP-Punkte.

Für jede zulässige echte W und beliebige Z_b⪰0, λ≥0 und μ frei ist

    Φ(y) = Σ_b tr(Z_bᵀ B_b(y)) + Σ_i λ_i lp_i(y) + Σ_j μ_j eq_j(y) ≥ 0.

Die PSD-Paarung ist nichtnegativ, die LP-Summanden ebenfalls, die Gleichungssummanden verschwinden. Nach Ausmultiplizieren ist Φ=Σ_u φ_u y_u, also wegen y₀=1 und des Intervalls für echte W:

    0 ≤ Φ(y) ≤ φ₀ + Σ_{u>0} max(φ_u,0).

Eine strikt negative rechte Seite ist ein Widerspruch. Das ist eine hinreichende Ausschlussregel für echte W, nicht notwendig ein Unzulässigkeitszertifikat des unbeschränkten Pseudomoment-SDP. Weder duale Zulässigkeit im Sinne der SCS-Normierung noch numerisch exakte Stationarität werden benötigt. Die Regel ist korrekt. Keine Abbruchregel.

## 3. Exaktheit des Zertifikatscodes

### 3.1 Dualfaktoren und Indizes

`g4solve.solve` sortiert die SCS-Zeilen nach Gleichungen, LP, einer Deckelzeile für t und PSD-Blöcken. `certify` liest sie in derselben Ordnung; `assert pos == len(yv)` ist eine zusätzliche Längenkontrolle. Svec benutzt spaltenweise das untere Dreieck und sqrt(2)-Skalierung; `svec_to_mat` invertiert dies numerisch. Die numerische Matrix dient jedoch nur zur Erzeugung eines Faktors: Eigenwerte werden abgeschnitten, Eigenvektoren und Wurzeln gerundet zu einer int64-Matrix L. Anschließend wird L in `object`-Arithmetik konvertiert und `Lo @ Lo.T` berechnet. Das ist ein exaktes ganzzahliges Produkt, und Z=LLᵀ/D² ist für jeden solchen L rational PSD. Selbst ein schlechter numerischer Faktor gefährdet nicht die Beweislogik, sondern allenfalls das Finden einer negativen Bilanz. Die LP-Multiplikatoren werden durch `max(0,...)` nichtnegativ; Gleichungsmultiplikatoren dürfen jedes Vorzeichen haben. Der Deckel t≤1 wird korrekt nicht in Φ übernommen. Das Vorzeichen der Gleichungsmultiplikatoren ist für die Gültigkeit ohnehin unerheblich.

### 3.2 Exakte Koeffizienten des q=4/R-Modells

Die Feldoperationen, Punktindizes, Bahncodes und Vielfachheiten sind ganzzahlig. Für p=2 ist der Realteil des Charakters ±1; die Nullmodus-Skalierung 1/256 ist dyadisch. Summen der Rohkoeffizienten liegen betragsmäßig bei höchstens wenigen hundert pro Matrixeintrag und Bahn. Damit sind die aufsummierten Werte in diesem Modell exakt darstellbar. Der Prüfer multipliziert bei Bedarf mit n=256 und rundet auf ganze Zahlen, mit zusätzlicher Abstandsprüfung. Alle Gleichungs-/LP-Koeffizienten sind kleine ganze Zahlen (N=79…82), geprüft mit `Fraction(v).limit_denominator(1)` und Rückvergleich.

Für eine zukünftige Version empfehle ich, den p=2-Charakter direkt als `1 - 2*tr` zu erzeugen, statt `np.exp(...).real`, sowie die skalierten Modellkoeffizienten auf *exakte* Gleichheit mit ihrer Rundung zu prüfen. Das eliminiert die Abhängigkeit von der Implementierung der Transzendentalfunktion und dokumentiert die mathematisch gemeinten Werte. Für den geprüften q=4-Fall ist die Rekonstruktion auf dem bekannten ganzzahligen bzw. 1/256-Gitter korrekt; eine toleranzbasierte Rundung für beliebige andere Modelle würde diese Begründung nicht ersetzen.

### 3.3 Der kritische Punkt: Exaktheit jeder Gleitkomma-Zwischensumme

`int_contract` stellt jeden ganzzahligen Gram-Eintrag z durch Glieder zur Basis B=2²⁰ dar. Pro Iteration ist das Glied r=z mod B in [0,B−1], der Quotient ist z>>20. Für negative Zahlen bleiben nach endlich vielen Schritten −1 als Vorzeichenerweiterung; der Code addiert nach 13 Schritten den verbleibenden Quotienten direkt.

Ein bloßer Test des Endbetrags einer Float64-Summe <2⁵² würde allgemein NICHT genügen: Auslöschung könnte vorher Rundungsfehler erzeugen. Für genau dieses Modell lässt sich aber vorab eine Schranke auf die Summe der Absolutbeträge aller Produkte gewinnen. Schreibe M_i für die ganzzahlige Matrix nach Skalierung in `certify`. Für jede Spalte u gilt Σ_j |(M_i)_(j,u)| ≤ der Gesamtbetrag aller Rohkoeffizienten vor Zusammenfassung. Die Dreiecksungleichung macht diese Schranke unabhängig von der Kanonisierung, von den Gram-Faktoren und von der Reihenfolge des sparse-Matvec.

* Nullmodus: 256 gewöhnliche Zeilen, je Paar 256 Rohsummanden mit Gewicht 1 nach Skalierung; zusätzlich 2·256+1 Einträge mit Gewicht 256. Gesamtgrenze 256³+256(2·256+1)=16.908.544.
* Nichtnullmodus: 128² Einträge, jeweils 256 Rohsummanden mit Betrag 1. Grenze 4.194.304.
* Lokalisierung: 257² Einträge mit je 5 Rohsummanden des Betrags 1. Grenze 330.245.

Multipliziert mit 2²⁰−1 ergeben sich die im Anhang exakt berechneten Schranken, jeweils <2⁴⁵ und insbesondere <2⁵². Somit ist jedes einzelne ganzzahlige Produkt und jede mögliche partielle Summe exakt in IEEE-754 binary64 darstellbar. Auch jede Gruppierung oder FMA der Produkte bleibt exakt. Der Rückweg über `rint` und int64 ist sicher. Die Addition der verschobenen Glieder erfolgt mit Python-Integern.

Für den Rest: Jeder L-Eintrag ist int64, daher |z|≤257·2¹²⁶<2¹³⁵. Nach 13·20=260 Bits ist der Quotient also 0 oder −1. Die abschließende Kontraktion ist erst recht exakt, der gleiche Absolutbetragsbeweis gilt. Der Nenner D²·scale ist eine Python-Ganzzahl, alle φ werden als `Fraction` akkumuliert. `worst < 0` wird vor der Ausgabe auf dem rationalen Wert entschieden; die wissenschaftliche Dezimaldarstellung ist nur Anzeige.

**Damit ist der entscheidende Exaktheitsnachweis für q=4/R erbracht.** Der vorhandene Laufzeittest allein wäre als allgemeiner Exaktheitsbeweis zu schwach. Empfehlenswert ist eine explizite Spaltensummen-Assertion oder ein Python-Integer-Fallback für größere Modelle; für Nr. 118 ist beides keine notwendige Reparatur.

## 4. Konkrete Zertifikate und Reichweite

Die vier archivierten Rohdateien melden `EXAKT GEPRUEFT: unzulaessig (Zertifikat gueltig)` und folgende gerundete Anzeigen des rationalen `worst`:

| δ | Originalanzeige worst | Status |
|---:|---:|---|
| 15 | −3.578707e−02 | Originalzertifikat negativ |
| 16 | −1.990766e−02 | Originalzertifikat negativ |
| 17 | −7.961046e−03 | Originalzertifikat negativ |
| 18 | −1.990598e−03 | Originalzertifikat negativ |

Das sind gelesene Originalprotokolle, keine neuen Rechnungen. Die Differenzen zum numerischen t* sind plausibel; die negative Bilanz bleibt auch nach Addition sämtlicher positiver Restkoeffizienten deutlich negativ. Die archivierte Negativkontrolle 17 gegen 19 gibt +3.463952e−01 und schlägt wie erwartet fehl; sie allein beweist selbstverständlich nicht die Zulässigkeit bei 19.

Die Originalausgaben d15–17 enthalten weniger reine Aufbau-Logzeilen als d18 bzw. die aktuelle Quelle. Das deutet auf spätere Logging-Änderungen hin; deshalb beanspruche ich weder Bytegleichheit eines Replays noch nachgewiesene Identität der laufenden Version anhand dieser Logs allein. Der gelesene aktuelle Code trägt. Eine stärkere Archivierung wäre die Speicherung der ganzzahligen L-Faktoren, λ/μ-Zähler samt Nenner, Modellparameter, Code-Commit und Hashes, damit eine Prüfung ohne SCS möglich wird.

Nr. 114 (B, Nachtrag 20) schließt für echte W bei q=4 bereits alle δ≤14 aus. Zusammen mit den vier Zertifikaten und der Ganzzahligkeit von δ=|W|−64 folgt δ≥19, also |W|≥83. Mit der separat übernommenen oberen Schranke 24 ergibt sich 19≤s_min≤24 in der F₄-Hülle. Es ist keine Schranke für beliebige CA ohne die Hüllenannahme und kein Beweis von Z-T asymptotisch.

**Replay-Blocker:** SCS ist in der aktuellen Rechenumgebung nicht installiert. `python -m pip install --no-index scs` findet kein Paket, der direkte GitHub-Zugriff aus dem Container scheitert an DNS. Repo-Dateien wurden über den GitHub-Connector vollständig gelesen. Ich habe daher keinen SCS-Lauf `cert.py 4 15` oder `4 18` ausgeführt, auch keine Solverausgaben nachgebildet. Der Auftrag macht den Replay ausdrücklich von Machbarkeit abhängig. Der unabhängige Prüfcode im Anhang rechnet nur Bahnanzahlen und Exaktheitsgrenzen; die Zahlen der Originalzertifikate werden nicht neu erzeugt. Die vier Original-Logdateien habe ich gelesen, ihre SHA256SUMS aber nicht unabhängig geprüft.

## 5. Nr. 119, nur Plausibilität

* q=3: 3,2042 gegenüber 3,1289 bedeutet rund 2,4 % Zugewinn, jedoch bleibt die ganzzahlige Untergrenze 4 unverändert. Die numerischen Schwellen von Box und R sind plausibel geordnet; kein neuer Lauf.
* q=4: `lauf_q4_real_d15.txt` meldet t*=1.44909e−06 (dual 4.80845e−07); d17 liegt numerisch am Rand. Die Aussage „δ=15 zulässig“ sollte „numerisch mit Zulässigkeit vereinbar“ heißen. Ohne exakten Primärzeugen ist selbst ein leicht positives t* kein Beweis der Zulässigkeit. Der Text definiert am Ende |t*|<1e−6 als numerisch zulässig, der Wert bei d15 liegt leicht darüber auf der positiven Seite; das ist kein materieller Widerspruch, aber die positive Seite sollte explizit einbezogen werden.
* Box d15 und d16 zeigen klar negative numerische Werte −0.0152985 und −0.00735818; d17 hat keine Statuszeile. Das stützt die Interpretation der Punktgrenzen, ist kein exakter Ausschluss.
* Der besonders aussagekräftige Lokalisierungsvergleich ist volle Momentblöcke gegen lokale Zeilen Gewicht≤2 bei δ=17: bei beiden bleiben 1445 Variablen und 59 Gleichungen erhalten, aber t* geht numerisch von −0.00796 auf −2.62e−7. Andere Kürzungen verändern zugleich die Vierermengen und Gleichungen (bei Paargewicht≤2 nur 7 von 59). Der Satz, der Gewinn sitze ausschließlich in den Grad-3-Momenten, wäre daher zu stark; die Notwendigkeit des größeren Lokalisierungsblocks für diesen getesteten Ausschluss ist eine gute numerische Diagnose. Ebenso ist „die Zweiwertigkeit ist die wirksame Zutat“ eine begründete Arbeitshypothese, keine allgemeine Ausschließung anderer höherer Momente.
* Die Box-Fassung kann zusätzliche lokalisiert gültige Ungleichungen haben, die das binäre Programm nicht ausdrücklich setzt. Die Behauptung einer vollständigen Relaxationsinklusion oder einer generellen Rangfolge R vs. Box ist nicht nötig und wird hier nicht abgenommen. Für echte W sind beide gültig.
* q=5: kein gelöstes Programm, keine Folgerung über Wachstum. Asymptotische Aussagen offen.

**Empfohlener Abnahmetext:** Nr. 118: Relaxation und exakter Prüfer unabhängig mathematisch gegengelesen, einschließlich einer Float64-Absolutbetragsabschätzung für alle Zwischenprodukte. Vier archivierte Zertifikate negativ; kein unabhängiger SCS-Replay (Umgebung ohne SCS). B mit diesem Prüfvermerk empfohlen, sofern B keine erneute Solverausführung verlangt. Nr. 119 bleibt Messung, Z-T offen.

## Anhang A – unabhängiger Prüfcode (ausgeführt)

Der Code verwendet Burnside über konjugierte lineare Teile von S₅×S₃ und alle Translationen. Für eine Permutation ist die Anzahl invarianter j-Mengen der Koeffizient von X^j in Π_(Zyklen C)(1+X^|C|). Die Gruppierung nach Zykeltypen der beiden Faktoren ist legitim: Konjugation durch einen linearen Gruppenteil bijiziert zugleich sämtliche Translationen. Die Formbahnen werden separat direkt enumeriert. Nur Standardbibliothek; kein SDP und keine externe Abhängigkeit.

```python
"""Independent integer checks, no SDP solving. Python stdlib only."""
from itertools import product, permutations
from collections import Counter
from math import comb, prod

q=4; n=q**q
# F4 additive group: XOR; all permutations of 1,2,3 are semilinear.
P=[p+(p[0]^p[1]^p[2]^p[3],) for p in product(range(4),repeat=4)]
idx={p:i for i,p in enumerate(P)}
def cycle_type(perm):
    seen=set(); c=[]
    for i in range(len(perm)):
        if i in seen: continue
        j=i; l=0
        while j not in seen:
            seen.add(j); l+=1; j=perm[j]
        c.append(l)
    return tuple(sorted(c))
def reps(perms):
    C=Counter(); R={}
    for p in perms:
        k=cycle_type(p); C[k]+=1; R[k]=p
    return [(R[k],v) for k,v in C.items()]
def fix_subsets(perm):
    counts=Counter(cycle_type(perm)); a=[1,0,0,0,0]
    for l,c in counts.items():
        if l>4: continue
        a=[sum(a[k-j*l]*comb(c,j) for j in range(min(c,k//l)+1)) for k in range(5)]
    return a
sums=[0]*5; order=0
for s,ms in reps(permutations(range(5))):
    for a,ma in reps((0,)+p for p in permutations(range(1,4))):
        lin=[tuple(a[p[i]] for i in s) for p in P]
        for t in P:
            perm=[idx[tuple(x^y for x,y in zip(p,t))] for p in lin]
            w=ms*ma; order+=w
            for j,v in enumerate(fix_subsets(perm)): sums[j]+=w*v
assert order==n*120*6
assert all(v%order==0 for v in sums)
print('group order:',order)
print('subset orbit counts:',[v//order for v in sums])
# Forms modulo constants: independent orbit computation by group generators.
F=list(product(range(4),repeat=4)); unseen=set(F); sizes=[]
while unseen:
    f=unseen.pop(); full=f+(0,); orbit=set()
    for s in permutations(range(5)):
        for a in ((0,)+p for p in permutations(range(1,4))):
            v=tuple(a[full[i]] for i in s); orbit.add(tuple(x^v[-1] for x in v[:-1]))
    unseen.difference_update(orbit); sizes.append(len(orbit))
print('form orbit sizes:',sorted(sizes))
# Exact absolute-sum bounds for integer coefficient matrices after scaling.
# Trivial block: n terms per ordinary entry, 2n+1 special entries of weight n.
# Nontrivial: n terms per entry; local: q+1 terms per entry.
B=[n*n*n+n*(2*n+1),n*128**2,(q+1)*(n+1)**2]
for name,b in zip(('trivial','nontrivial','local'),B):
    v=b*((1<<20)-1); assert v<1<<52
    print(name, 'l1 bound:',b,'limb partial sum bound:',v,'bits:',v.bit_length())
# Even arbitrary int64 factors cannot exceed 135 magnitude bits here.
max_z=(n+1)*(1<<63)**2
assert max_z < 1<<(20*13)
print('Gram entry absolute bound bits:',max_z.bit_length())
print('after 13 limbs: only -1 or 0; exact signed tail')

```

## Anhang B – unveränderte Rohausgabe des unabhängigen Prüfprogramms

Aufruf: `python grad4_pruefcode.py > grad4_rohausgabe.txt`.

```text
group order: 184320
subset orbit counts: [1, 1, 5, 52, 1386]
form orbit sizes: [1, 15, 30, 60, 60, 90]
trivial l1 bound: 16908544 limb partial sum bound: 17729876524800 bits: 45
nontrivial l1 bound: 4194304 limb partial sum bound: 4398042316800 bits: 42
local l1 bound: 330245 limb partial sum bound: 346286650875 bits: 39
Gram entry absolute bound bits: 135
after 13 limbs: only -1 or 0; exact signed tail
```
