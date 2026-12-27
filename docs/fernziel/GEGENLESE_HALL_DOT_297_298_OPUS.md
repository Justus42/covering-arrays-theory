# Gebündelte Gegenlese: Hall-Drittquotient (Dot, Nachtrag 297) & gebrochen-lineare Träger (Dot, Nachtrag 298)

26.12.2026 · Opus · Branch `claude/wizardly-fermat-k1rxbk` (Basis `main @ 8e2682b`)

Gegengelesene Dokumente (andere Modellfamilie: Dot/OpenAI):
- **(A)** [`docs/fernziel/STAERKE5_HALL_DRITTQUOTIENT_DOT.md`](STAERKE5_HALL_DRITTQUOTIENT_DOT.md) mit [`scripts/fernziel/staerke5_hall_dritt_dot/`](../../scripts/fernziel/staerke5_hall_dritt_dot/) (Nachtrag 297)
- **(B)** [`docs/fernziel/STAERKE5_HALL_GEBROCHENE_TRAEGER_DOT.md`](STAERKE5_HALL_GEBROCHENE_TRAEGER_DOT.md) mit [`scripts/fernziel/staerke5_hall_gebrochen_dot/`](../../scripts/fernziel/staerke5_hall_gebrochen_dot/) (Nachtrag 298)

Eigene Prüfskripte: [`scripts/fernziel/gegenlese_hall_dot_297_298_opus/`](../../scripts/fernziel/gegenlese_hall_dot_297_298_opus/) (`traeger.c`, `algebra.py`, `shortcode.py`, `run_all.sh`, `ausgabe.txt`, `SHA256SUMS`). Alle drei Programme sind neu geschrieben; Dots Quellen habe ich gelesen, aber weder aufgerufen noch Code daraus übernommen. `RUN_LOG`, `THEOREMS` und `STATUS` sind auftragsgemäß unverändert.

Belegarten: **H** = von Hand nachvollzogen, **R** = mit eigenem Programm nachgerechnet.

---

## Teil 1 · Urteil zuerst und vollständig

### Gesamttabelle (A): `STAERKE5_HALL_DRITTQUOTIENT_DOT.md` (Nachtrag 297)

| Aussage | Urteil | Kernbefund |
|---|---|---|
| §1.1 Tangentenabschluss | **hält** | H. Auf L_m(u) liegen q−(\|M\|−1)=p+1+h Tangentenorte. Die p−1+h sichtbaren Baer-Klassen treffen L_m je einmal (komplementäre Unterräume). Diese Punkte sind verschieden und keine Sekantenorte, sonst wären drei sichtbare Hall-Geraden konkurrent. Es fehlen also genau 2 Orte, bei dd, dh und hh. Z_{XYm} hat q−1 sichtbare Komponenten (W und q−2 Graphen x=D_{m,j}(u)). Fables Lemma 1 ergänzt genau zwei weitere. Beide sind disjunkt zu W und daher Graphen F_p-linearer Karten E_m, E'_m. Die Vorzeichenkonvention der Schnitte spielt keine Rolle. |
| §1.2 Segre-Kongruenz (S) | **hält** | H. Die homogene Form T_P(Q)T_Q(R)T_R(P)=(−1)^{t+1}T_P(R)T_Q(P)T_R(Q) folgt aus der Dreiecksversion in Nr. 410: Jede Ecke liefert (−1)^t, das Produkt der λ-Verhältnisse ist −1. Die linke Seite von (S) ist homogen vom Grad t=p+1+h und verschwindet auf ganz PG(1,p). Also teilt U^pV−UV^p sie, und R_mn ist homogen vom Grad h. R: Segre-Form zufällig geprüft bei q=25 (40/40) und q=49 (15/15), Negativkontrolle jeweils vollständig erkannt. (S)-Teilbarkeit an Kegelschnittfamilien p=5,7, h=0,1,2: 20/20. |
| §1.2 Gegenbeispiel P−Q | **hält** | R (symbolisch): (U−αV)^{p+1}−(U−α^pV)^{p+1}=(α^p−α)(U^pV−UV^p) für alle α∈F_q\F_p, p=5,7,11 (20/42/110 Fälle, 0 Abweichungen). Das Beispiel widerlegt nur die abstrakte Implikation „Linearität + (S) ⇒ Polynomidentität“. So ist es im Text auch eingeordnet. |
| §2.1 Hall-H, Formel (D) | **hält** | H. Die Paarung β_α↔β_{αθ} ist fixpunktfrei (θ²∈F_p*, θ∉F_p) und gibt (p+1)/2 Paare. Aus θY'=mθX'+Y−mX folgen X'=(aX−Y)/(bn) und Y'=aX'−bX, also (D). Es gelten tr D=0, det D=−1/n und D²=I/n. A_m, B_m sind invertierbar, weil L_m nicht durch den gemeinsamen Nullpunkt geht. B_m=A_mD_m ist die Dreiecksregel (H) aus Nr. 411 mit β0, β1 als Ankern, nach Rollentausch {X,Y}↔{β0,β1}. R: (D) gegen Brute Force für p=5,7,11 bei allen m. Ergebnis: Die D_m sind verschieden, bilden die ganze Konjugationsklasse, haben paarweise invertierbare Differenzen, und es gilt y=−xD ⇔ S_m. Die Paarung hat (p+1)/2 Paare und keinen Fixpunkt. |
| §2.2 Lemma C | **hält** | H. Ein 2-dim. Unterraum mit nur invertierbaren Nichtnullelementen hat die Form K·A₀ (Cayley-Hamilton). Fall K=L: feste Norm, also höchstens p+1 Werte. Fall K≠L: Rang 0 ist unmöglich, denn span(KL) ist ein K-Linksmodul der Dimension ≥3, also 4, und die Spurform verschwindet dort nicht. Rang 2 gibt je Richtung höchstens zwei Skalare, zusammen ≤2(p+1). Rang 1 gibt (p−1)+(p−1). R: exakte Maxima aller Einstellungen sind 6 und 12 bei p=5 (1.200 Einstellungen) sowie 8 und 16 bei p=7 (7.056). Die Schranken p+1 und 2(p+1) sind also **scharf**. Dot nennt dieselben Maxima (§4.4). |
| §2.2 Folgerung (C-Hall) | **hält** | H. Der Schnitt beider Beschriftungsmengen hat ≥\|M\|−b₀−b₁ Elemente, und es ist dasselbe D-System. Arithmetik: p²−p−h−b₀−b₁ ≤ 2p+2 ⇔ b₀+b₁ ≥ p²−3p−h−2. Ein regulärer Spread mit beiden Achsen ist in festen Basen genau ein Träger K·A₀ (gemeinsame Links-/Rechtsfaktoren). |
| §2.3 Tabelle | **hält** | H/R: Alle Ausschlussbereiche folgen aus \|M\|>2(p+1)+b₀+b₁. Grenzfall p=5, hh, regulär+Hall: 18=18, korrekt **nicht** ausgeschlossen. Die Lückenbeschreibung (gebrochen-lineare Träger bei einer abgeleiteten markierten Achse) stimmt. |
| §3.1 lokales Gegenbeispiel (echter (p+6, p^10, p+2)-Code) | **hält** | H: Θ, K=F_p[Θ], D₀=dτ; alle p+1 Matrizen aD₀ (N(a)=1) sind D_m aus (D). P(a), aP(a), κ_r aP(a)/(a−b_r) bilden eine Basis der Polynome vom Grad ≤4, also GRS. R (`shortcode.py`, eigene Konstruktion): MDS mit allen 462/1.287/6.188 Fünferblöcken bei p=5/7/11 (Längen 11/13/17). Identifikation der Spaltenkerne mit β0, β1, S_m geprüft; Hall-H gilt in allen drei Familien; Trägerrang A/B=2. |
| §3.2 Rang 2 (kein Rang 1) | **hält** | H: Die Zerlegung T=t+wτ, J=j+vτ und die zwei Komponentengleichungen habe ich nachgerechnet. Grad 2 gibt w=0 (bei a=0) und j=0 (bei a=b). Grad 3 gibt bei a=b den Widerspruch κbd(1−N(b))≠0. Das braucht p+1≥6>3 Nullstellen. Die benutzte Rang-1-Definition ist die aus Nr. 410 (c_m=f(m)ω). R: Rang-1-Test über alle p⁴ Translationen T für die Anker β0 **und** β1, in allen drei Familien, p=5,7,11: 0 Rang-1-Treffer. Eine Positivkontrolle (künstliche Rang-1-Familie) wird jeweils gefunden. |
| §3.3 Produktparität | **hält** | H: Eine vollständige Paarung machte A/B zu einer Permutation von F_q*. Das Produkt wäre dann (−1)/(−1)=1, das Produkt über F_q* ist aber −1. Die G-Matrizen sind nach Spaltenskalierung Auswertungen dreier unabhängiger Quadratpolynome. R (p=5,7): Folgen und Quotienten injektiv, H und G erfüllt, je 2 fehlende Werte, 0 zulässige Paarungen. |

### Gesamttabelle (B): `STAERKE5_HALL_GEBROCHENE_TRAEGER_DOT.md` (Nachtrag 298)

| Aussage | Urteil | Kernbefund |
|---|---|---|
| §1.2 Normalformen G₀/G₁/G₂ | **hält** | H. G₀ ist der homogene Träger aA₀, a∈K. G₁: Die nichtreguläre Nullachse trifft p+1 Komponenten des affinen Spreads, und das ist ein Regulus. Nach der Derivation bleibt die Ferngerade, und man erhält a+C (C∈Kτ\0) bzw. dessen Inverse. Normformel **(N)** det(a+cτ)=N(a)−N(c): R (`info`) 6.000 bzw. 49.392 Fälle bei p=5/7, 0 Abweichungen. **G₂, feste Charakteristik:** Aus d₀X²+tX+I=0 folgen Spur −t/d₀ und Determinante 1/d₀ in der angepassten Basis. In beliebigen Basen ist es eine gemeinsame Konjugation, also bleibt das charakteristische Polynom erhalten (bis auf die Faktoren U·V im Träger). R: G₀, G₁, G₁-reziprok und G₂ in Zufallsproben bestätigt. Bei G₂/G₂ sind alle Graphmengen ganze Konjugationsklassen mit p²−p Elementen. |
| §1.3 Lemma C₁ (w=0, w≠0, ℓ=0; Charaktersumme) | **hält** | H. Gleichung (1) und Spurzeile habe ich nachgerechnet, ebenso r²=uλ²+w. Fall w=0: Lösbar nur bei χ(u)=1. Dieser Fall ist ausgeschlossen, weil (ℓ'c̄−ℓ̄'c)² ein Nichtquadrat ist. Fall w≠0: (p−1−χ(u)−χ(w))/2 Paare, mit Charaktersumme −1. Fall ℓ=0: Rang 0/1/2 wie angegeben. Die reziproke Variante folgt durch gemeinsame Inversion, denn D'∼D⁻¹ ist vom selben Typ und −ρ⁻¹ ist Nichtquadrat. Schranke (p+1)²/2. R: Matching-Maxima über **alle** 28.800 bzw. 338.688 Einstellungen sind **11** (p=5) und **23** (p=7), die A-Wertmaxima 20 und 34. Beides wie bei Dot. Die reziprok-affine Variante liefert identische Histogramme. Zusätzlich exakt bei p=5 mit verschiedenen A, B, D (ohne DD): **8** < 11. |
| §1.4 Lemma C₂ | **hält** | H. Bei G₂ ist det auf dem Träger konstant. Der Gegenträger (G₀ oder G₁ mit regulärer Achse) hat je Nichtnull-Determinantenstufe höchstens p+1 Werte. R: Alle Determinantenstufen im affinen und im homogenen Träger geprüft, Maximum 6 bzw. 8 = p+1 (scharf). Der reziprok-affine Träger folgt aus det(X⁻¹)=det(X)⁻¹. |
| §1.5 beide Gegenbeispiele | **hält** | R. G₂/G₂: 20 bzw. 42 verschiedene D, Hall-H erfüllt, **alle** Dreier DD-negativ (für jedes λ). G₁/G₁ gleich markiert: 19 bzw. 41 A-Werte und 15 bzw. 35 = p²−2p verschiedene D. D-Vielfachheiten [(1,p²−2p−1),(p,1)], also genau eine Gerade mit p gleichwertigen a. Das bestätigt die Rechnung (1−r)c=sjā. 40 von 455 bzw. 224 von 6.545 Dreiern DD-negativ, exakt wie bei Dot. Regulus/Gegenregulus geometrisch geprüft (invariant). |
| §2.1 Budget (3) b(H_d)=p+1−d und Tabelle | **hält** | H. Von den p+1 abgeleiteten Komponenten sind d die markierten Achsen und tragen keinen geerbten Index. Alle Tabellenzeilen folgen aus p²−p−h−b₀−b₁ > Schranke. Beispiele: p=7, H₀/H₁: 27/26 > 23; p=5, R/H₁: 15/14 > 11. Der Schluss „p=7: mindestens 2+h verschiedene Nachbarquotienten, die weder Hall noch desarguessch sind“ hält ebenfalls. Es gibt 4 disjunkte spurfreie Baer-Paare, höchstens 2−h gehen verloren, und disjunkte Paare haben verschiedene Nachbarquotienten. |
| §3.3 Vollständigkeit der Normierung und Suche H₁/H₁ (Ordnung 49) | **hält** | H: Die Normierung A=a+C₀ über einen linken K-Faktor stimmt, ebenso die reziproke Variante über P=A⁻¹, Q=B⁻¹ mit Prüfung an D=PQ⁻¹. Den Achsentausch für rez/aff habe ich nicht nur über das Argument geprüft, sondern **selbst gerechnet** (rez/aff: 944 Bäume, 0 Treffer). R: Bei p=7, Ziel 27, alle 338.688 Einstellungen je Rolle: 848/848/944/944 DD-Bäume, maximale Kantenzahl 81/81/64/64, **0 Treffer, 0 CAP**. Die Baumzahlen und Kantenmaxima stimmen mit Dot überein. Die Knotenzahlen weichen ab, weil der Algorithmus ein anderer ist. |
| §3.4 Vollständigkeit der Normierung und Suche H₂/H₂ (Ordnung 49) | **hält** (mit Präzisierung) | H: Die Skalierung ergibt 4 A-Typen (0,1),(1,3),(1,4),(1,6), ferner gilt d_B=ρd_A/det Z. Es gibt 9 projektive Konjugationsklassen von Z (R: Größen 1,21,28,42,42,42,48,56,56). Die Färbungsschranke ist eine gültige obere Cliquengrenze. **Präzisierung:** Erlaubt ist nur der *exakte* Zentralisator {u: uZ=Zu} (modulo Skalaren), nicht {u: uZu⁻¹=λZ}. Ein λ≠1 würde die B-Klasse zu λ·ℂ(s_B,d_B) verschieben. Dots Code (`doubleDD-clique.cpp`, Z. 55) verwendet genau den exakten Zentralisator. Die Rechnung ist also korrekt, nur „als projektive GL₂-Gruppe“ ist so zu lesen. R: 126 Einstellungen, **112 DD-Bäume, max. 372 Kanten, 0 Treffer, 0 CAP**, wie bei Dot. Meine Symmetriereduktion ist anders: erste Kante nur bei skalarem Z, sonst volle Suche. Gegenprobe bei p=5 mit und ohne diese Reduktion und mit allen 10 Charakteristiken ohne Skalierungsnormierung: jeweils dasselbe Maximum 8. |

### Verträglichkeit mit Nr. 410 (H1, H2, R1) inkl. Vorzeichenkorrektur in H2

| Punkt | Befund |
|---|---|
| H1 (B) und (I) | Dass die A_m bzw. B_m paarweise komplementär sind, ist (B) in den Ebenen A(Z_{XYβ0}) und A(Z_{XYβ1}). DD aus (B) §3.1 ist (I) in den Hall-H-Koordinaten y+xD=uB. R (`ctrl`): Die Eliminationsform det(F_ij−F_ik)≠0 mit F_ij=(B_j−B_i)(D_j−D_i)⁻¹ stimmt auf allen geprüften Dreiern mit dem 6×6-Blockrang überein: 4,49 Mio. bzw. 5,59 Mio. Blockrangprüfungen bei p=5/7, 0 Abweichungen. |
| H2 mit Vorzeichenkorrektur (Helium: s(u)−z statt z+s(u)) | Die Korrektur ist **ohne Einfluss**. Ein falsches Vorzeichen ersetzt A,B durch −A,−B. Dabei bleiben D=A⁻¹B, Hall-H und DD erhalten: F ↦ −F, und die 2×2-Determinante bleibt. Dots Normierungsabbildungen (UAV, UBV, V⁻¹DV, Skalierung, Konjugation) lassen Kantenbedingung und DD invariant. R (`invar`): 32.818 bzw. 45.902 Dreier je drei Transformationen, 0 Abweichungen. |
| R1 (Rang 1 unmöglich für dd/dh) | Kein Widerspruch. (A) und (B) arbeiten ausdrücklich ohne Rang 1. §3.2 von (A) prüft genau die Rang-1-Definition c_m=f(m)ω aus Nr. 410. Im Rang-1-Fall vom Typ dd sind die Tangenten in P die Geraden PB, B∈b. Das passt zu §1.1: Die 2 fehlenden Tangentenorte entsprechen den 2 verborgenen Baer-Richtungen. Das lokale Rang-2-Beispiel widerlegt die in Nr. 410 §6.3 und Teil 3.1 erwogene Implikation „beide Quotienten Hall ⇒ Rang 1“ als **lokale** Aussage. (C-Hall) und (B) §3.3/3.4 umgehen diese Implikation bei voller Länge, für die dort genannten Lagen. |

### Detailanmerkungen

1. **(A) §2.1, Name „(H)“.** Hall-H ist eine Instanz der Dreiecksregel (H) aus Nr. 411, aber nur nach Rollentausch der fünf Klassen (X,Y Anker statt β0,β1). Inhaltlich ist das richtig. Das Wort „Instanz“ verlangt die Symmetrie der Fünfermenge, und die ist gegeben.
2. **(B) §1.3 exakt gegen Matching.** Das Matching 11 (p=5) ist eine obere Schranke. Mit verschiedenen D liegt das exakte Maximum bei 8. Bei p=7 habe ich die exakte Auswahl nicht zu Ende gerechnet: Nach über 30 min CPU war sie nicht fertig, ich habe den Lauf abgebrochen. Dot beansprucht das auch nicht. Die Tabellenschlüsse brauchen nur die Matching-Schranke.
3. **Positivkontrollen der DD-Suche** (eigene, nicht in Dots ZIP). H₁/H₁ bei p=5 hat das Maximum 8 (aff/aff), 8 (rez/rez) bzw. 7 (aff/rez); bei Ziel 8 gibt es 144/288/0 Treffer. H₂/H₂ bei p=5: Maximum 8 mit 16 Treffern bei Ziel 8. Bei p=7, Ziel 10: Treffer in 120 von 126 Einstellungen. Alle gefundenen Auswahlen sind mit 6×6-Blockrang verifiziert. Der Suchbaum erklärt also nicht pauschal alles für negativ.
4. **(B) §3.4 Laufaufwand.** Ohne Erste-Kante-Reduktion braucht eine einzige Einstellung mit Z=I bereits 1,7·10⁸ Knoten. Mit Reduktion reicht ein einziger Vertreter mit etwa 5–6·10⁶ Knoten. Der vollständige Lauf dauert etwa 3 min.

---

## Teil 2 · Was sich ergibt (vermutete Punkte, keine Beweise)

1. **Vermutung: DD-Maximum linear in p.** Die exakten DD-Maxima der gemeinsamen Teile liegen weit unter den Hall-H-Größen. Bei p=5 sind es 8 (H₁/H₁ affin/affin und reziprok/reziprok, H₂/H₂) bzw. 7 (affin/reziprok), alles ≤ p+3 < 2(p+1). Bei p=7 ist nur ≥10 belegt; das genaue Maximum habe ich nicht gerechnet, Ziele 11–16 waren zu teuer. Ich vermute eine gleichmäßige Schranke O(p), vielleicht 2(p+1) wie in Lemma C. Dann wären die Zeilen H₁/H₁ und H₂/H₂ der Tabelle (B) §2.1 für alle p≥7 analytisch geschlossen, nicht nur bei p=7.
2. **Vermuteter Hebel: F-Bild als partielle Spreizmenge.** DD ist äquivalent zu det(F_ij−F_ik)≠0. Für festes i ist {F_ij} also eine partielle Spreizmenge in M₂(F_p) mit höchstens p² Elementen. Das allein ist zu schwach. Die F_ij hängen aber über Hall-H von nur zwei Trägern ab. Ich vermute, dass die gleichzeitige Spreizbedingung für **alle** Anker i (also eine „Bogenbedingung“ in der Matrixebene der Paare (D,B)) die lineare Schranke aus Punkt 1 liefert, ähnlich wie Segres Schranke für Bögen.
3. **Vermutung zur Rolle der Länge.** Das lokale Rang-2-Beispiel aus (A) §3.1 hat p+1 geerbte Klassen. Die Maxima aus Punkt 1 liegen bei p=5 in derselben Größenordnung (8 = p+3 Indizes). Ich vermute, dass die vollständigen DD-Maxima von solchen GRS-artigen Teilspreizungen erreicht werden. Dann wäre jeder Schluss auf den Hall-Ausschluss zwingend eine Zählaussage auf der vollen Länge \|M\|=p²−p−h, kein lokales Rang-1-Argument.

---

## Reproduktion & Gates

```
cd scripts/fernziel/gegenlese_hall_dot_297_298_opus && sh run_all.sh && sha256sum -c SHA256SUMS
```

`run_all.sh` kompiliert `traeger.c` (gcc, C99, nur Standardbibliothek) in ein temporäres Verzeichnis und führt 31 Schritte aus. Dazu gehören `info`, `ctrl`, `invar`, `lemmaC`, `c1`, `h1` (p=5 Kontrollen, p=7 Ziel 27, alle vier Rollen) und `h2` (p=5 Kontrollen, p=7 Ziel 10 und 29), ferner `python3 -I algebra.py` (Seed 20261226) und `python3 -I shortcode.py` (Seed 297). Die Ausgabe ist deterministisch, enthält keine Zeiten und wird byteweise mit `ausgabe.txt` verglichen. Laufzeit etwa 4 min auf einem Kern; Zeiten gehen nach stderr. Gates: `sha256sum -c verifiers/SHA256SUMS` OK, `python3 verifiers/test_verifiers.py` 23/23, `git diff main -- verifiers/` leer, geschützte Pfade ohne Diff.

## HANDOVER

```text
branch: claude/wizardly-fermat-k1rxbk
commit: siehe PR
target: Gegenlese STAERKE5_HALL_DRITTQUOTIENT_DOT (Nachtrag 297) und STAERKE5_HALL_GEBROCHENE_TRAEGER_DOT (Nachtrag 298)
ergebnis: A: §1.1, §1.2 (S) + Gegenbeispiel, §2.1 (D)/Hall-H, §2.2 Lemma C/C-Hall, §2.3, §3.1-3.3 haelt; B: §1.2 (N)/G2, §1.3 C1, §1.4 C2, §1.5, §2.1 (3), §3.3 haelt, §3.4 haelt (Zentralisator exakt, nicht projektiv: Code korrekt); vertraeglich mit H1/H2/R1 (Vorzeichenkorrektur ohne Einfluss)
live_record: keiner
run_log: unveraendert laut Auftrag (letzte 3: STAERKE5-HALL-DRITT, STAERKE5-HALL-GEBROCHEN, GEGENLESE-HALL-KOPPLUNG)
gate_status: Verifier-SHA 3/3, test_verifiers 23/23, git diff main -- verifiers/ leer, geschuetzte Pfade ohne Diff, Repro-SHA 5/5
files: 7 neu (Bericht + 6 unter scripts/fernziel/gegenlese_hall_dot_297_298_opus/) / 0 geaendert / geschuetzte Pfade: leer
deviations: C1 exakte 3D-Auswahl bei p=7 nach >30 min abgebrochen (nur Matching 23 gerechnet); Budget Repro 4 min 23 s / gesamt ca. 2 h
unverified: Rang-2-Beweis §3.2, Lemma C/C1/C2 allgemein p: Handbeweis (H), gerechnet nur p=5,7(,11); Teil-2-Punkte sind Vermutungen
repro: sh scripts/fernziel/gegenlese_hall_dot_297_298_opus/run_all.sh && (cd scripts/fernziel/gegenlese_hall_dot_297_298_opus && sha256sum -c SHA256SUMS)
sha256: 1c66c10b8add916195854fb7176fb87de166812d88acdf3a3637a97d1fefb458 (ausgabe.txt)
decision_question: (1) Formulierung §3.4 in Nr. 298 auf exakten Zentralisator praezisieren? (2) Teil-2-Punkt 1 (DD-Maximum bei p=7 exakt, Vorhersage <=2(p+1)=16) als Folgeauftrag? (3) H1/H1, H2/H2 fuer p=11 mit Erste-Kante-Reduktion rechnen?
```
