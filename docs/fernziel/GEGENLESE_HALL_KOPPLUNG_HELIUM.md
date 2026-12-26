# Gebündelte Gegenlese: Hall-Quotienten (Opus, Nachtrag 295) & Quotientenkopplung (Dot, Nachtrag 294)

26.12.2026 · Helium · Branch `helium/gegenlese-hall-kopplung` (Basis `main @ 20a1353`)

Gegengelesene Dokumente (andere Modellfamilien: Opus/Claude, Dot/OpenAI):
- **(A)** [`docs/fernziel/STAERKE5_HALL_OPUS.md`](STAERKE5_HALL_OPUS.md) mit [`scripts/fernziel/staerke5_hall/`](../../scripts/fernziel/staerke5_hall/) (Nachtrag 295)
- **(B)** [`docs/fernziel/MDS_QUOTIENTEN_KOPPLUNG_DOT.md`](MDS_QUOTIENTEN_KOPPLUNG_DOT.md) mit [`scripts/fernziel/mds_kopplung_dot/`](../../scripts/fernziel/mds_kopplung_dot/) (Nachtrag 294)

Eigene Prüfskripte: [`scripts/fernziel/gegenlese_hall_kopplung_helium/`](../../scripts/fernziel/gegenlese_hall_kopplung_helium/) (`verify_algebra.py`, `dd_cone.c`, `verify_couple.c`, `run_all.sh`, `output.txt`, `SHA256SUMS`). `RUN_LOG`, `THEOREMS`, `STATUS` wurden auftragsgemäß nicht angefasst.

---

## Teil 1 · Urteil zuerst und vollständig

### Gesamttabelle (A): `STAERKE5_HALL_OPUS.md` (Nachtrag 295)

| Aussage | Urteil | Kernbefund |
|---|---|---|
| **Satz H1** (Reduktion auf HK, Bedingungen (B), (I)) | **hält** | Linearschnitt $s(u)$ mit $L_\beta(s(u)) = \beta$, $Z_T = S_m \oplus \beta$ für $m \notin \mathbb F_p$, Bedingungen (B) und (I) sowie Normierung $\Psi_{m_1}=0, \Psi_{m_2}=I$ folgen lückenlos. |
| **Satz H2** (Kopplung an $A(Z_{\{X,Y,\beta\}})$) | **hält mit Korrektur** | Aussage stimmt bis auf ein Vorzeichen im Beweis (Zeile 70): Für $z + s(u)$ gilt $L_j(z + s(u)) = L_j(s(u)) + z$, nicht $L_j(s(u)) - z$. Korrektur: in $Z_{T'}$ statt $z + s(u)$ durchgehend $s(u) - z$ schreiben (bzw. $S'_m = \{(-u\Psi_m, u)\}$). Spreizeigenschaft und (B) bleiben unberührt. |
| **Satz H3** (geerbt allein; Baer allein lösbar) | **hält** | (a) $y = mx + \omega(u)m^2$ erfüllt die Parabel-Nichtkollinearität für alle $\omega(u) \ne 0$. (b) Kappe aus $\mathcal Q^-(3,p)$ mit äußerer Gerade $L = \{x' = 0\}$ funktioniert für alle ungeraden $p$ (Hinweis: $L^\perp$ ist Sekante, daher gibt es 2 Tangentenebenen mit je 1 Punkt und $p-1$ Ebenen mit $p+1$ Punkten — jede Ebene enthält mindestens 1 Punkt). |
| **Lemma H4** (duale Form) | **hält** | Dualität $(m,c) \leftrightarrow y = mx + c$, $V_\infty$ und $\pi_0 = PG(2,p)$ exakt. Die $p+1$ Geraden von $\pi_0$ durch $V_\infty$ ($m = m_0 \in \mathbb F_p$ und $\ell_\infty$) treffen $K(u)$ nur in $V_\infty$, sind also nie Sekanten. |
| **Lemma SK** (Segre-Kegelschnitt) | **hält** | Alle Schritte (i) und (ii), Büschel-Parametrisierung $F_\rho, G_\sigma$, Gradientenvergleich und Invertierbarkeit von $2$ sind fehlerfrei. Nichtausartung von $F_\rho$ folgt aus $\det \propto -2\rho$ mit $\rho = -AB/y_2^2 \ne 0$. Unabhängig geprüft für $q = 5, 7, 9, 11, 13$. |
| **Satz R1** (Rang 1, Typen dd, dh; inkl. Lemma B1 & Segres Tangentenlemma) | **hält** | Lemma B1 und Segres Tangentenlemma sind exakt. dd liefert $1^{p+1} = -1$ (sogar ab $p=3$); dh nutzt Lemma SK und Restsekantenzahl $\ge (q-1)/2 - (p+3) = (p^2-2p-7)/2 > 0$ ab $p=5$. Kleine Schärfung: Da keine $B \in b$ auf einer Sekante liegt, trifft $\ell_0$ den Bogen $K$ in höchstens 1 Punkt (nicht 2). |
| **Befund T25 & Kern K25** (Stichprobe / Nachrechnung) | **hält** | Mit eigenem, unabhängigem Kegel-Solver `dd_cone.c` exakt reproduziert: alle 8 Paarbahnen von Hall(25) (`sols=0`, identische Tiefenprofile und Knotenzahlen), Positivkontrolle `PG(2,25)` (`sols=2`, `3 116 338` Knoten), Kern K25 (`sols=0`, `1 159 762` Knoten) und alle 11 Streichungen einer geerbten Klasse (`sols=1`, identische Knotenzahlen). Außerdem `rank1.c` für $p=5$ nachgeprüft. |

### Gesamttabelle (B): `MDS_QUOTIENTEN_KOPPLUNG_DOT.md` (Nachtrag 294)

| Aussage | Urteil | Kernbefund |
|---|---|---|
| **§1.1 Kegelüberdeckung** als exakte Lesart von `z2add.c` | **hält** | Interpolant $P_{ik}(j) = C_i + (C_k-C_i)(\sigma_k-\sigma_i)^{-1}(\sigma_j-\sigma_i)$, singuläre Kegelgröße $p^3+p^2-p$ ($145/625$ für $p=5$) und Äquivalenz zur Punktzählung über alle $[t] \in PG(1,p)$ in `z2add.c` an jedem lebenden Knoten sind exakt. (Kleiner Hinweis: `z2add.c` bricht Domänenupdates ab, sobald `ok == 0`, was das Pruning nicht ändert.) |
| **Lemma Q, (H), (G)** ($Q_j = R^r_j(R^s_j)^{-1}$, Defizienz 2, Bruck-Ergänzung) | **hält** | Vorzeichen und Matrixmultiplikationsreihenfolge bei der Eliminierung von $x, y$ stimmen exakt. Die $q-3$ Graphen plus die zwei Achsen $t_r=0, t_s=0$ ergeben $q-1$ paarweise windschiefe Komponenten (Defizienz 2) von $A(Z_{\{u,i,k\}})$; Bruck-Ergänzung nach Fables Lemma 1. (H) ist invariant unter kohärenten Basiswechseln, (G) ist $6\times 6$-invertierbar durch MDS. Normierung $C^r_0=C^r_1=0, C^r_2=I$ erzwingt $\det(C^r_j-C^s_j)\ne 0$ für $j \ge 3$. Geprüft an echtem RS-Code über $\mathbb F_{25}$ und $\mathbb F_{49}$. |
| **Lemma F** (gemeinsamer Körper aus $X_i Y_i = Z_i$) | **hält** | Fall „genau zwei Körper gleich“ liefert $s \le p-1$; Fall „alle drei verschieden“ liefert das nichtidentisch verschwindende homogene quadratische Polynom $v[u\det_4(I,D,A,B) + v\det_4(I,D,A,AB)]$, also $s \le 2(p-1)$. Unabhängig vollständig für $p=3,5,7$ bestätigt (`max_s = 2(p-1)`). |
| **§3.2** (André mit zwei Wechseln ist nicht Hall) | **hält** | $|{\mathcal A}\cap S_0| = q+1-2(p+1)$, $|{\mathcal A}\cap S_1| = 2(p+1)+2$, und für jede weitere reguläre Spreizung $S \notin \{S_0,S_1\}$ gilt $|S\cap S_0|, |S\cap S_1| \le p+1$, also $|{\mathcal A}\cap S| \le 2(p+1)$. Alle drei Schranken liegen für $p \ge 5$ echt unter $q-p$ (Hall-Schnittgröße; $p=5$: $14, 14, \le 12 < 20$; $p=3$: $S_1$ hat Schnitt $10 > 6$, dort ist $r=2$ regulär). Unabhängig geprüft für $p=3,5,7$. |
| **Satz A-Kopplung** (Bedingung (4), Parität (5)) | **hält** | Kohärenter Basiswechsel $R^r_j \mapsto (R^r_{j^*})^{-1} R^r_j$ setzt $Q^{rs}_{j^*} = I$ und erhält (H). Gilt $K_{ab}=K_{bc}=K_{ac}=K$, so liegt jede Frobenius-Involution $\tilde\phi_{rs}$ zwingend in derselben Nebenklasse $\phi K^* \subset N_{GL_2(\mathbb F_p)}(K^*)$ (weil der Zentralisator von $K$ in $M_2(\mathbb F_p)$ genau $K$ ist). Summe über die $q-3$ sichtbaren Stellen und Geradheit von $r_{rs}(p+1)$ geben (5). Für $r=(2,2,2)$ lautet (4) exakt $p^2-8p-7>0$ (ab $p=11$). Achsenvertauschung ($Q \mapsto Q^{-1}$) erhält den $\chi$-Typ. |
| **§4.1 Ordnung-25-Rechnung** (Vollständigkeitsargument) | **hält** | Da `search.cpp` deterministisch normiert ($C_0=C_1=0, C_2=I$) und an jedem Knoten alle zulässigen Kandidaten verzweigt, erzeugt jede wirkliche normierte Familie genau ein Tiefe-7-Präfix, das alle ihre echten Matrizen in $D_j$ enthält. Zwei Familien desselben Codes können sich kein Tiefe-7-Präfix teilen, weil dort 4 Stellen $j \ge 3$ belegt sind, Lemma Q aber $\det(C^a_j - C^b_j) \ne 0$ für $j \ge 3$ erzwingt. Vollständig unabhängig nachgerechnet über **alle 20** nicht-desarguesschen Klassen mit `dd_cone.c` + `verify_couple.c`: alle Summen exakt bestätigt (`6 790` Präfixe, `112 325` `pair4`, `99 374` `singleton`, `12 951` `AC`, `0` Kanten). |

---

### Sonderprüfung: Stimmen H2 (Opus) und Lemma Q (Dot) überein?

**Kurzurteil: Nein — es sind verschiedene Kopplungen (verschiedene Dreierschnitte, verschiedene Zahl von Familien und Ankern) mit verschiedenen Normierungen; sie sind aber durch eine exakte Brückenidentität miteinander verbunden.**

1. **Verschiedener Dreierschnitt / verschiedene Kopplung.** Ausgangspunkt ist beides Mal $T = \{X, Y, W\}$:
   - **H2 (Opus)** schneidet mit **einem** sichtbaren Anker $\beta \in J$ zum Dreierschnitt $T'_{\text{Opus}} = \{X, Y, \beta\}$ ($|T \cap T'| = 2$). Dafür wird nur **eine** Familie ($N_{XY}$) benötigt. Die Komponenten $S'_W = \beta \times \{0\}$ und $S'_m = \{(-u\Psi_m, u)\}$ (bzw. $\{(u\Psi_m, u)\}$ nach Vorzeichenkorrektur) sind der **Quotient eines einzelnen Pseudo-Bogens an der Komponente $\beta$**: In der Notation von Opus' Lemma DD ([`STAERKE5_Z2_OPUS.md`](STAERKE5_Z2_OPUS.md)) gilt $\Psi_m = E(\beta, m) A_0$ mit $E(\beta, m) = (C_m - C_\beta)(\sigma_\beta - \sigma_m)^{-1}$ und dem festen Isomorphismus $A_0: V \to S_\beta$. Bedingung (B) ist die interne DD-Bedingung für festes erstes Argument $\beta$.
   - **Lemma Q (Dot)** schneidet mit **zwei** sichtbaren Ankern $i, k \in J$ zum Dreierschnitt $T'_{\text{Dot}} = \{W, i, k\}$ ($|T \cap T''| = 1$). Dafür werden **zwei** Familien ($N_{YW}, N_{XW}$) über derselben Ebene $A(Z_T)$ gekoppelt. Die Achsen sind $t_X = 0, t_Y = 0$, die $q-3$ Graphen sind $t_Y = -t_X Q^{XY}_j$ mit $Q^{XY}_j = R^X_j (R^Y_j)^{-1}$.
2. **Verschiedene Normierung.** Beide Autoren normieren drei Komponenten einer partiellen Spreizung auf die Standardform (beide Achsen und $I$), aber es sind nicht dieselben drei Komponenten:
   - **H2** setzt $L_\beta(s(u)) = \beta$ (also $C_\beta = 0$), $\Psi_{m_1} = 0$ und $\Psi_{m_2} = I$ (entspricht den Komponenten $S'_W, S'_{m_1}, S'_{m_2}$ von $A(Z_{\{X,Y,\beta\}})$).
   - **Lemma Q** setzt für jede Familie $r$ unabhängig $C^r_0 = C^r_1 = 0$ und $C^r_2 = I$ (also $R^r_j = C^r_j$ und $Q^{rs}_2 = I$, bezogen auf die Komponenten $t_r=0, t_s=0, j=2$ von $A(Z_{\{u,0,1\}})$).
3. **Exakte Brückenidentität.** Wählt man in Lemma Q als Anker $i = \beta$ und $k = m_1 \in M$ und normiert beide Familien $r, s$ gemeinsam auf $C^r_\beta = 0$ und $\Psi^r_{m_1} = 0$ (d. h. $E^r(\beta, m_1) = 0$), so gilt:
   $$R^r_m = \big(E^r(\beta, m) - E^r(\beta, m_1)\big)(\sigma_\beta - \sigma_m) = E^r(\beta, m)(\sigma_\beta - \sigma_m),$$
   und die gemeinsamen Rechtsfaktoren $(\sigma_\beta - \sigma_m)$ und $A_0$ kürzen sich exakt heraus:
   $$Q^{rs}_m = R^r_m (R^s_m)^{-1} = E^r(\beta, m)\,E^s(\beta, m)^{-1} = \Psi^r_m (\Psi^s_m)^{-1}.$$
   Dots Quotientenmatrix $Q^{rs}_m$ ist bei dieser Ankerwahl also exakt der Quotient zweier Hall-Matrizen $\Psi^r_m, \Psi^s_m$ aus Opus' H1/H2 (auch die Vorzeichenkorrektur in H2 kürzt sich hier weg). In `verify_algebra.py` ist diese Identität für alle 21 bzw. 45 sichtbaren Spalten eines echten RS-Codes über $\mathbb F_{25}$ und $\mathbb F_{49}$ exakt bestätigt.

---

### Detailanmerkungen zu Einzelprüfungen

- **Zu H2 (Zeile 70):** In §1 von `STAERKE5_HALL_OPUS.md` steht korrekt $L_j(c - z) = L_j(c) - z$. Daraus folgt $L_j(z + s(u)) = L_j(s(u)) + z$, nicht $L_j(s(u)) - z$. `verify_algebra.py` demonstriert dies an konkreten Punkten für $p=5, 7$. Minimalfix: im Beweis von H2 durchgängig $Z_{T'} = \{s(u) - z : z \in \beta, u \in \mathbb F_p^2\}$ schreiben; dann stimmt $0 \in L_m(s(u) - z) = L_m(s(u)) - z \iff z = u\Psi_m$ wörtlich mit dem Satz überein.
- **Zu H3 (b):** Für $\mathcal Q^-(3,p)$ ($p$ ungerade) ist die Polare einer äußeren Gerade $L$ stets eine Sekante (Modell $x_0x_1 + x_2^2 - nx_3^2 = 0$, $L = \{x_0=x_1=0\}$, $L^\perp = \{x_2=x_3=0\}$). Unter den $p+1$ Ebenen durch $L$ sind daher genau 2 Tangentenebenen (je 1 Punkt) und $p-1$ Sekantenebenen (je $p+1$ Punkte). Da $1 \ge 1$ ist, liefert die Auswahl eines Punkts je Ebene stets eine $(p+1)$-Kappe; geprüft für $p=3,5,7,11$.
- **Zu Satz A-Kopplung:** Im Normalisator-Schritt (Zeile 163) bleibt zu präzisieren, dass die nach dem Basiswechsel $Q^{rs}_{j^*} = I$ entstehenden Frobenius-Elemente $\tilde\phi_{rs}$ wirklich alle in derselben Nebenklasse $\phi K^*$ liegen (weil jeder Automorphismus $x \mapsto x^p$ auf $K$ bis auf den Zentralisator $K^*$ eindeutig ist). Das ist wahr und hält. Ebenso hält die Nebenbemerkung zur Norm $N = (-1)^\chi \det$ (Produkt über alle Nichtnull-Graphen ist $(-1)^{p+1} = 1$).
- **Zu Dots §4.1:** Die Summen unserer unabhängigen Nachrechnung (`dd_cone.c` + `verify_couple.c`) stimmen für jede einzelne der 20 nicht-desarguesschen Klassen mit `reference.txt` und `opus-output.txt` zifferngenau überein: `records=6790 pair4=112325 empty=0 singleton=99374 AC=12951 edges=0`; Kontrolle Klasse 83: `sols=2 nodes=3118082`.
- **Zu Opus' T25 / K25 / R1 ($p=5$):** `dd_cone.c` reproduziert alle 8 Paarbahnen von Hall(25) (`sols=0`, Knotenzahlen `779 484` bis `787 758`), `PG(2,25)` (`sols=2`, `3 116 338`), Kern K25 (`sols=0`, `1 159 762`) und alle 11 Streichungen (`sols=1`, `14 798` bis `21 744`). `rank1.c` liefert exakt `dd: 28161`, `dh: 28500`, `hh: 30415 / 29940 / 30214 / 29935`, `first 10: sols=1 (28)`, `first 11: sols=1 (47847)`, `first 12: sols=0 (53208)`.
- **Offene Grenzen, hier nicht neu geprüft:** `p = 7` (volle Läufe bei Opus und Pilot bei Dot), `deep49.cpp` (Neuner-Pilot) und `trace.py` (Einzelzertifikate) wurden nicht erneut gerechnet.

---

## Teil 2 · Was sich ergibt (vermutete Punkte, keine Beweise)

1. **Gekoppeltes HK-Triple (H2 + Lemma Q ohne „zweite Ebene Hall“):** Über die Brückenidentität $Q^{rs}_m = \Psi^r_m (\Psi^s_m)^{-1}$ koppeln die drei Familien über einer Hall-Ebene drei Matrizenmengen $\{\Psi^a_m\}, \{\Psi^b_m\}, \{\Psi^c_m\}$, die jeweils (B) und (I) erfüllen und zusätzlich (Q) und (H) genügen. Vermutet: Schon diese gekoppelte Struktur — ohne die stärkere Voraussetzung, dass $A(Z_{XY\beta})$ ebenfalls eine Hall-Ebene ist — schränkt das Paar $(f,g)$ stark ein und könnte Rang 1 (und damit per Satz R1 die Typen dd und dh für alle $p \ge 5$) erzwingen.
2. **Übersehenes Werkzeug für Typ hh im Rang 1 (Richtungsdefizit statt Hüllkurve):** Die Rang-1-Bedingung „$m \mapsto f(m)/(m - m_0)$ injektiv für alle $m_0 \in \mathbb F_p$“ besagt, dass alle Sekanten der Kurve $\{(m, f(m))\}$ das $p+1$-elementige Richtungsbüschel $b \subset \ell_0$ meiden. Vermutet: Statt Segres Hüllkurve der Klasse 4 für ein virtuelles Tangentensystem zu verallgemeinern, könnte man dieses strukturierte Richtungsdefizit über lacunäre / Rédei-Polynome (Richtungssätze vom Typ Blokhuis–Ball–Brouwer–Storme–Szőnyi) direkt angreifen.
3. **Nächster $p = 49$-Test mit verzahnter Kopplung:** Da sich H2 und Lemma Q über $\Psi^r_m (\Psi^s_m)^{-1}$ direkt ineinander übersetzen, sollten künftige $p = 49$-Läufe nicht isolierte Präfixlisten bei Tiefe 7 oder 9 erzeugen, sondern symmetriereduzierte HK- bzw. DD-Präfixe schon ab mittlerer Tiefe ($6$–$8$) verzahnt mit (Q) und (H) propagieren; das prüft zugleich früh, ob sich bei $p = 7$ die beiden fehlenden Klassen wie in Satz A-Kopplung erzwingend einschränken.

---

## Reproduktion & Gates

```sh
scripts/fernziel/gegenlese_hall_kopplung_helium/run_all.sh
(cd scripts/fernziel/gegenlese_hall_kopplung_helium && sha256sum -c SHA256SUMS)
```

Laufzeit: 70 s real (`gcc -O3 -std=c11`, Python 3 stdlib, 1 Kern genutzt). `output.txt` SHA-256: `a01459e3185ff3e069a2ae667fa8dc18774873f1a32d017115a7e489c5eead5f`.

## HANDOVER

```text
branch: helium/gegenlese-hall-kopplung
commit: siehe PR
target: Gegenlese STAERKE5_HALL_OPUS (Nachtrag 295) und MDS_QUOTIENTEN_KOPPLUNG_DOT (Nachtrag 294)
ergebnis: A: H1/H3/H4/SK/R1/T25/K25 haelt, H2 haelt mit Korrektur (Vorzeichen Beweis Z. 70); B: §1.1/Q/H/G/F/§3.2/A-Kopplung/§4.1 haelt; H2 und Q verschieden, Bruecke Q^{rs}_m = Psi^r_m (Psi^s_m)^{-1}
live_record: keiner
run_log: unveraendert laut Auftrag
gate_status: Verifier-SHA 3/3, test_verifiers 23/23, git diff main -- verifiers/ leer, geschuetzte Pfade ohne Diff, Repro-SHA 5/5
files: 7 neu (Bericht + 6 unter scripts/fernziel/gegenlese_hall_kopplung_helium/) / 0 geaendert / RUN_LOG, THEOREMS, STATUS unveraendert
deviations: keine; Budget 70 s Repro / 70 s gesamt (Erstlauf + Volltest §4.1 in einem Lauf)
unverified: p=7-Voll-/Pilotlaeufe beider Autoren und trace.py nicht erneut gerechnet; Teil-2-Punkte sind Vermutungen
repro: scripts/fernziel/gegenlese_hall_kopplung_helium/run_all.sh && (cd scripts/fernziel/gegenlese_hall_kopplung_helium && sha256sum -c SHA256SUMS)
sha256: a01459e3185ff3e069a2ae667fa8dc18774873f1a32d017115a7e489c5eead5f (output.txt)
decision_question: (1) Vorzeichenkorrektur H2 Z. 70 nachziehen? (2) Teil-2-Punkt 1 (gekoppeltes HK-Triple) als Folgeauftrag? (3) p=49 mit verzahnter (Q)/(H)-Propagation starten?
```
