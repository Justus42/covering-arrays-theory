# Fremdgegenlese: Die Ecke bei Stärke q (`R3_TQ_ECKE_GEGENLESE_OPUS.md`)

23.12.2026 · Gegenlese TQ-ECKE · Claude Opus (Claude Code) · Basis `main` @ `12cb4c0` (nach #713).
Geprüft: [`R3_TQ_ECKE_ASTRA.md`](R3_TQ_ECKE_ASTRA.md) (Codex/Astra, GPT-Familie; Modellwechsel gegeben) und [`scripts/fernziel/ecke_tq/`](../../scripts/fernziel/ecke_tq/).
Eigener Prüfer: [`scripts/fernziel/ecke_gegenlese_opus/`](../../scripts/fernziel/ecke_gegenlese_opus/).
Nicht geändert: THEOREMS, RUN_LOG, STATUS, FERNZIEL, ANSAETZE, `verifiers/`.

**Vorbemerkung zum Auftrag.** Laut Auftrag ist das Dokument „Belegart C, bisher ohne Gegenlese“. Das gilt nur für die Zeile TQ-ECKE in ANSAETZE. Im Register stehen die beiden Schranken bereits als **Nr. 315** und **Nr. 316** mit Belegart **B**. Grundlage ist die Gegenlese von Gemini 4 Helium ([`R3_TQ_GEGENLESE_315_316_GEMINI.md`](R3_TQ_GEGENLESE_315_316_GEMINI.md), Abnahme in Nachtrag 125). Die vorliegende Gegenlese ist also die zweite, aus einer dritten Modellfamilie. Ich habe sie ohne Rückgriff auf Geminis Rechenweg geführt und erst danach abgeglichen.

## Teil 1 – Urteil

| Aussage | Stelle | Urteil | Lücken | Register |
|---|---|---|---|---|
| **R3:** $\Delta(t,t+2,q)\ge\frac{(q-1)(t+1-q)}{P(q,t)+t+1}q^t$ für $t\ge q$, also Faktor $4(j+1)-o(1)$ vor $q^{t-2}$ bei $t=q+j$, $j\ge0$ fest | §§1–3, (1)–(6) | **trägt** | keine tragende; Präzisierungen P1–P3 | Nr. 315 (B), enthalten |
| **R2 (in ANSAETZE „R4“):** $\Delta(q-1,q+2,q)\ge\frac{q^3-b}{b+nq(2P(q,q-1)+q)}q^{q-1}=(2-o(1))q^{q-3}$, $q$ ungerade | §4, (7)–(8) | **trägt** | keine; Präzisierung P4 | Nr. 316 (B), enthalten |
| $\Delta(q-1,q+2,q)=0$ für $q=2^h$ | §4 | trägt (klassisch) | keine | Nr. 316 |
| Profil-Dichotomie bei Faktor 4 | §5 | trägt | keine | Nr. 315, §5 |

Beide Schranken tragen. Jeden Schritt von (1) bis (8) habe ich selbst nachgerechnet. Lücken, die das Ergebnis gefährden, habe ich nicht gefunden. Die Abschnitte unten nennen, was ich je Schritt geprüft habe, und nur die Stellen, an denen ich etwas ergänzen würde. Die Befunde O1–O5 in §1.6 betreffen nicht die Beweise, sondern Einordnung, endliche Werte und Register.

### 1.1 §1: Buchung, (1) und (3)

- **(1).** Jede Richtung $i$ hat mindestens $B$ besetzte Geraden. In jeder $ij$-Fläche liegt ein Punkt von $S$, und die $ij$-Flächen zerlegen die $i$-Geraden. Damit gilt $\sum_{w}D(w)\ge nqB$ über alle $w$. Die Punkte von $S$ haben $D=n$, also $\sum_{w\notin S}D\ge nqB-n|S|$. Zieht man $q^2B-|S|$ ab, ergibt sich exakt $\sum_{w\notin S}(D-1)\ge(q-1)(t+1-q)B-(t+1)d$. Ich nenne diese ungekürzte Form (1′). (1) folgt mit $(D-1)_+\ge D-1$. Der Prüfer kontrolliert (1′) direkt.
- **Gebuchte Flächen sind mehrfach belegt.** Die Treffer $s_i\in\ell_i$ und $s_j\in\ell_j$ sind verschieden, weil $\ell_i\cap\ell_j=\{w\}$ und $w\notin S$. Das braucht (3) für $h_\ell\ge1$. Im Prüfer ist es eine Zusicherung.
- **(3).** Eine Kopie in $C_{ijr}$ geht nur verloren, wenn $F_{ir}(w)$ oder $F_{jr}(w)$ mindestens zwei Punkte hat. Die Flächen durch $\ell_i$ entsprechen eindeutig den Richtungen $r\ne i$. Eine davon ist $F$ selbst, und $F$ ist mehrfach belegt. Also gibt es höchstens $h_{\ell_i}-1$ verlustbringende $r$ wegen $\ell_i$. Die Summe über die Buchungen vertauscht man zu $\sum_\ell(h_\ell-1)_+\sum_{w\in\ell\setminus S}2(D(w)-1)/D(w)\le2(q-1)\sum_\ell h_\ell$. Zuletzt gilt $\sum_\ell h_\ell\le\sum_{m_F\ge2}2m_F\le4R$. Ergebnis: $0\le tV-\sum_CW_C\le8(q-1)R$.
- **Messung.** An allen 2 419 Testmengen des Prüfers liegt $(tV-\sum W_C)/((q-1)R)$ höchstens bei 1,78, erlaubt sind 8. Das Maximum tritt im binären Viererwürfel auf, sonst liegt der Wert unter 1,41. Die Konstante 8 hat also viel Spiel. Das berührt nur die endlichen Werte, nicht den Faktor 4 (siehe Teil 2, Punkt 1).

### 1.2 §2: Aufteilung im Dreierschnitt, (4), (5)

- **Klassifikation.** Eine behaltene Kreuzung $w\in F$ braucht eine einfach belegte $j$-Querfläche durch $w$. Deren einziger Punkt liegt auf $\ell_i(w)\subset F$, gehört also zu $G\cup R$. Umgekehrt haben verschiedene Punkte aus $G\cup R$ verschiedene $j$-Koordinaten, sonst wäre die Querfläche doppelt belegt. Daher gibt es genau $g+r$ zulässige Werte $w_j$ und $g+s$ zulässige Werte $w_i$. Die Kreuzungen in $S$ sind genau die Punkte aus $G$. Jede Buchung wiegt $2/D\le1$, also ist der Beitrag von $F$ höchstens $(g+r)(g+s)-g$.
- **Gutschrift.** Ein Punkt aus $G$ gibt die volle Einheit an $F$, denn die andere Fläche durch ihn ist einfach belegt. Ein Punkt aus $R$ bzw. $S$ gibt eine halbe Einheit. Das ergibt $u_F=g+(r+s)/4$, und wegen $k>0$ gilt $\sum u_F\le3(q-1)/2$.
- **(4)** habe ich symbolisch ausmultipliziert: $(g+r+s)(g+\tfrac{r+s}4)-(g+r)(g+s)=\tfrac{g(r+s)+(r-s)^2}4$. Der Prüfer kontrolliert dagegen nicht (4), sondern das Ergebnis (5). $W_C$ zählt er dabei direkt aus den Kopien, ohne die $(g,r,s,z)$-Zerlegung.
- **(5)** sowie $\sum(r+s)\le\sum m\le2\sum(m-1)=6k$ sind korrekt. Ebenso korrekt ist $\sum_Ck_C=\binom n3d=tR/3$ wegen $\binom{t+2}3=\binom{t+2}2\cdot t/3$.
- **P1 (Präzisierung).** „Jede Buchung wiegt höchstens eins“ nutzt das **globale** $D(w)\ge2$, nicht die Zahl der Achsen im Würfel. Das sollte dort stehen. Gemini K3 sagt dasselbe.

### 1.3 §3: Schranke (6) und die Fassung in ANSAETZE

- **Umstellen.** (1) und (2) ergeben $(q-1)(t+1-q)B\le(P+t+1)d$. Wegen $N\ge|S|$ gilt das auch für $\Delta$.
- **Asymptotik bei $t=q+j$, $j$ fest.** $P(q,t)=\binom{q+j+2}2\bigl(\tfrac q2+\tfrac{8(q-1)}{q+j}\bigr)=\tfrac{q^3}4(1+O_j(1/q))$, also $\Delta\ge(4(j+1)-O_j(1/q))q^{t-2}$. Die Fassung in ANSAETZE, „Faktor $4(j+1)-o(1)$“, trägt also mit Fehler $O_j(1/q)$.
- **Werte.** Der Prüfer gibt für $j=0,\dots,3$ bei $q=100\,001$: 3,9992; 7,9982; 11,9971; 15,9958.
- **Symbolschnitt** für $t>2q-2$: $\Delta(t+1)\ge q\Delta(t)$ ist korrekt, denn jede Schicht einer festen Spalte ist ein Array der Stufe $t$.
- **P2 (Präzisierung).** In der Kopftabelle steht „$q\le t=q+o(q)$“. Sauberer ist „(6) für alle $t\ge q$, $q\ge2$; asymptotisch für $t-q=o(q)$“. (6) selbst ist endlich und uniform.

### 1.4 §4: Punktierung, Parität, Zweierpotenzen

- **Punktierung.** $S_i$ trifft jede 2-Fläche in $q+1$ Spalten, denn das Urbild ist eine 3-Fläche. Außerdem gilt $|S_i|\ge B$ und $0\le d_i\le d$. (1′) mit $t'=q-1$ ergibt $\sum(D_i-1)\ge-qd_i$. Mit $|a|=2a_+-a$ folgt (8).
- **Spaltengraph.** Für $x$ im Abstand $\ge2$ ist $x_{\hat i}\notin S_i$. Die Gerade durch $x_{\hat i}$ in Richtung $j$ ist $\pi_i(F_{ij}(x))$, also gilt $\deg i=D_i(x_{\hat i})$. Duplikate unter $\pi_i$ stören nicht. Der Prüfer zählt den Grad direkt über die Flächen und vergleicht ihn mit $D_i$.
- **Parität und Zählung.** Bei ungeradem $n$ ist der Graph nicht 1-regulär, also gilt $\sum_i|\deg i-1|\ge1$. Die Zahl der fernen Wörter ist mindestens $q^3B-b|S|$, und jedes $y$ hat höchstens $q$ Urbilder. Damit folgt (7).
- **Asymptotik.** $nq(2P(q,q-1)+q)=nq^2\bigl((q+1)(\tfrac q2+8)+1\bigr)=\tfrac{q^5}2(1+O(1/q))$, also der Faktor $2-o(1)$.
- **Positivkontrolle $q=4$.** Ich habe den Kern der Hyperoval-Prüfmatrix über $\mathbb F_4$ gebaut, $d=0$. Alle 2 880 fernen Wörter haben einen 1-regulären Spaltengraphen, und die Abweichungssumme ist 0. Bei gerader Spaltenzahl bleibt also kein Rest. Die Parität ist genau das Hindernis.
- **Zweierpotenzen.** Für $q=2,4,8,16$ sind alle Spaltentripel unabhängig. Für $q=3,5,7$ gibt es abhängige Tripel, nämlich $a,-a$ mit $(0,1,0)^\top$, wegen $b^2-a^2=(b-a)(b+a)$.
- **P4 (Präzisierung).** In §4 fehlen „lösche doppelte Zeilen“ und „$q\ge3$“. Erst damit ist $t'\ge2$ und §1 auf $S_i$ anwendbar. Gemini K5 sagt dasselbe.

### 1.5 §5: Profil bei Faktor 4

Alle Schritte habe ich einzeln nachvollzogen:
- Markov unter der Gewichtung $\propto k_C$;
- $k=\Theta(q)$ aus $W_C\le3(q-1)^2$ und $W_C\le6k(k+1)$;
- die drei Verlustbeziehungen;
- höchstens eine Fläche je Klasse mit $m-1>k/2$;
- die Paarsummen $u_\alpha+u_\gamma=q+o(q)$, also alle drei Gewichte gleich $q/2+o(q)$;
- die Dichotomie über $g(r+s)=o(q^2)$;
- die Lage auf den Schnittgeraden. Hier haben die übrigen Flächen der Klasse nur $o(q)$ Überschuss und damit nur $o(q)$ Punkte.

Fehlt in einer Klasse die ausgewählte Fläche, ergibt die Paarsummenbilanz einen Widerspruch. Der Text deckt diesen Fall mit „fehlende Flächen zählen mit Gewicht null“ ab, das reicht.

Beide lokalen Beispiele hat der Prüfer für ungerade $q=3,\dots,31$ nachgerechnet: $k=h$, $W_C=3h(h-1)$ bzw. $k=2(q-1)$, $W_C=3(q-1)^2$.

### 1.6 Befunde zur Einordnung (nicht im Beweis)

| ID | Ort | Art | Befund | Reparatur |
|---|---|---|---|---|
| **O1** | ANSAETZE, Zeile TQ-ECKE | Register veraltet | Dort stehen „C“, „offen“ und „nächster Schritt: Gegenlese“. THEOREMS führt Nr. 315/316 aber seit Nachtrag 125 als B. „R4 bei $t=q-1$“ widerspricht der Benennung in FERNZIEL (§R2: $t=q-1$, $k=q+2$, $q$ ungerade) und in Nr. 316 („R2“). | Zeile beim nächsten Register-PR angleichen (Belegart B, „R2“, Verweis auf beide Gegenlesen). Nicht in diesem PR (Auftrag). |
| **O2** | FERNZIEL Z. 51, Nachtrag 122 („verdoppelt R2-K“) | Einordnung, endlich | Die Verdopplung gilt **nur asymptotisch**. Endlich ist (7) für ungerade $q\le17$ **schwächer** als R2-K und erst ab $q=19$ stärker. Mindestüberschüsse: $q=5$: 6 gegen 15, $q=7$: 826 gegen 1565, $q=17$: $0{,}814$ gegen $0{,}839$ (normiert auf $q^{q-3}$). Ursache ist der Summand $8(q-1)/t$ in $P$. Bei $t=q-1$ ist er $8$ neben $q/2$. | Formulierung „verdoppelt R2-K asymptotisch; endlich gilt das Maximum beider, ab $q=19$ ist (7) stärker“. |
| **O3** | Nr. 315, Spalte „Bezug“ (Satz O, Nr. 313, Nr. 306) | Einordnung, endlich | (6) bei $t=q$ liegt ab $q=63$ über 3 und ab $q=64$ über 3,01. Satz O gilt erst ab $q\ge4592$ bzw. $48\,559$. **Satz O ist damit in seinem ganzen Geltungsbereich überholt.** Anders bei Nr. 313: Die K3D-gewichtete Schranke $g(q,t)$ ist für kleine $t$ stärker als (6). Bei $q=4,5,7$ gilt das im ganzen Bereich $q\le t\le2q-2$, bei $q=11$ für $t\le14$. Grund: (6) gewinnt genau dann, wenn $8(q-1)/t<(104/105-1/2)q$, also etwa ab $t\ge17$. Nr. 306 ($d/Q\ge2(q-1)/(q+1+2/q^2)$) wird ab $q=19$ überholt. | In Nr. 315 „überholt Satz O“ vermerken; Nr. 313 für kleine $t$ als stärker kennzeichnen. |
| **O4** | Nr. 357 (Satz K), Folgerung $q=5$ | Verträglichkeit | Die Zelle $q=5$, $t=4$ ist zugleich $t=q-1$. Nr. 357 stützt „ungerades $q\ge5$“ für $q=5$ auf Kokkala–Krotov–Östergård (Rechnung). R2-K (B) gibt $\Delta(4,7,5)\ge15$ und (7) gibt $\ge6$, beides von Hand. Damit gibt es kein OA$(5^4;4,7,5)$ ohne Rechnerbeleg. Qualitativ ist das das Paritätsargument der erweiterten perfekten Codes (Bespalov). Kein Widerspruch. Für $q\ge7$ liegen Satz K ($t=4$) und Nr. 316 ($t=q-1\ge6$) in verschiedenen Zellen. Satz K erlaubt bei $t=q-1$ höchstens $2q-4$ Spalten, Nr. 316 höchstens $q+1$. Das ist verträglich, Nr. 316 ist dort schärfer. | Optional in Nr. 357: „für $q=5$ auch R2-K/Nr. 316 (Hand)“. |
| **O5** | Nr. 365 (Korollar 0, KV-L) | Verträglichkeit | Nr. 365 ist eine Aussage über die periodisch-lineare Hülle (Größen $\delta$, $u$, $R=q^{d-3}$), nicht über Arrays. Ein direkter Widerspruch zu Nr. 315 ist ausgeschlossen. In der Anwendungsform über Nr. 57 ($C_0'=3C$, $C_1=7C$) schließt Korollar 0 die Lemma-Z-Fenster $C<1/5-O(1/q)$ aus. Diese Fenster sind nach Nr. 315 ohnehin leer, denn jedes Array hat $d\ge(4-o(1))q^{q-2}$. Als Modellaussage bleibt Nr. 365 bestehen, ihr Beitrag zu Lemma Z ist überdeckt. Ebenso werden die Fensteraussagen Nr. 302–307 für $C<4$ leer, aber nicht falsch. Belegart dieses Abgleichs: Kopfzeilen von Nr. 57 und Nr. 365 gelesen, nicht die Beweise. | Vermerk in Nr. 365: „für Lemma Z durch Nr. 315 überdeckt“. |

Nr. 314 ($L_4$ lässt Faktor 4 zu) passt zum Ergebnis. (3) koppelt über alle Spalten und liegt damit nicht in $L_4$. Mehr als Faktor 4 gibt (5) nachweislich nicht, siehe die lokalen Beispiele in §5. Nr. 277–279 sind in ihren Zellen stärker als (6): $\Delta\ge38$, $334$, $3535$ gegen $7$, $65$, $841$. Kein Widerspruch.

### 1.7 Prüfer

[`scripts/fernziel/ecke_gegenlese_opus/`](../../scripts/fernziel/ecke_gegenlese_opus/): `check.py`, `run_all.sh`, `output.txt`, `SHA256SUMS`. Nur Standardbibliothek, exakt mit `Fraction`, Seed 20261223. Den Prüfer habe ich unabhängig von `ecke_tq/check.py` geschrieben. Gemeinsam ist nur die Aufgabe.

- **A (§§1–2).** Buchungen, Kopien und Verluste zählt der Prüfer direkt aus der Definition, mit globalem $D(w)$. Geprüft werden (1′), „gebuchte Fläche mehrfach belegt“, (3) einschließlich der Gleichheit Verlust $=tV-\sum W_C$, $\sum h_\ell\le4R$, (5) je Würfel, $\sum k_C=tR/3$ und (2). Testmengen:
  - 23 gierig ergänzte Zufallsmengen ($q,n$) = (2,4), (3,4), (3,5), (4,4), (4,6), (5,5);
  - MDS-Codes ($d=0$) plus 1, 2, 3, 5 oder 8 Punkte bei (3,4), (5,4), (5,5), (7,4);
  - alle 2 376 blockierenden Mengen mit $|S|\le7$ im binären Viererwürfel.
- **B (§4).** Getestet wurden $q=3$ (drei Mengen) und $q=5$ (eine Menge, $5^7$ Punkte). Geprüft werden $0\le d_i\le d$, (1′) bei $t'=q-1$, (8), $\deg i=D_i(x_{\hat i})$ per direkter Flächenzählung, die Parität an jedem fernen Wort und die Vorform von (7). Positivkontrolle ist der Hyperoval-Kern bei $q=4$.
- **C.** Hyperovalmatrix für $q=2,4,8,16$ (keine abhängigen Tripel) gegen $q=3,5,7$ (abhängige Tripel).
- **D.** Exakte Formelwerte (6), (7). Vergleiche mit R2-K, Satz O, Nr. 313, Nr. 306 und Nr. 277–279.
- **E.** Lokale Muster aus §5 für $q=3,\dots,31$.

Laufzeit 14,9 s und 15,5 s, Python 3.13.18, Intel Xeon 2,3 GHz (4 Kerne), ein Prozess. Zwei Läufe bytegleich mit `output.txt`. Astras `ecke_tq` lief mit derselben Ausgabe: SHA 2/2, `diff` leer, 12,6 s.

```bash
scripts/fernziel/ecke_gegenlese_opus/run_all.sh
# SHA256 output.txt: 7a54df639ba1d859c8e8364ff3e5393a9ae3d93b809e08cad0043c37ee352601
```

**Offen gebliebene Schritte:** keine. Nicht geprüft habe ich die Literaturlage zu „kein $(q+2,q^{q-1},4)_q$-Code für ungerades $q$“ (Bespalov 2022). Das übernehme ich aus dem Register.

## Teil 2 – Was sich ergibt (vermutet, nicht ausgeführt)

1. **Verlustkonstante in (3).** Die 8 setzt sich aus drei groben Schritten zusammen: $(h_\ell-1)_+\le h_\ell$, $2(D-1)/D\le2$ und $2m\le4(m-1)$, scharf nur bei $m=2$. Gemessen wird höchstens $1{,}78(q-1)R$ (§1.1). Vermutlich lässt sich $8(q-1)R$ ohne neue Idee auf etwa $4(q-1)R$ senken, etwa indem man $(h_\ell-1)_+$ behält und Geraden mit $h_\ell=1$ getrennt zählt. Asymptotisch ändert das nichts. Endlich sänke der Kreuzungspunkt mit R2-K (O2) von $q=19$ auf $q=11$. Gegenüber Nr. 313 würde (6) für $q=7$ und $q=11$ im ganzen Bereich $q\le t\le2q-2$ gewinnen, für $q=5$ ab $t=7$. Das habe ich mit der Konstante 4 statt 8 nachgerechnet, nicht im Prüfer.

2. **Geradentyp aus §5 und Spaltenlöschung.**
   - **Bewiesen, eine Zeile:** Eine Gerade der Richtung $i$ mit $q-o(q)$ Punkten von $S$ fällt in $\pi_i(S)$ auf einen Punkt zusammen, und $|\pi_i(S)|\ge B$. Daher gibt es höchstens $d/(q-1-o(q))$ fast volle $i$-Geraden. Zusammen sind es $L\le(1+o(1))d$.
   - **Gegenrichtung:** Trägt der Geradentyp den Anteil $p_2$ der Masse $\sum k_C$, so braucht die Würfelzählung $L\ge(p_2/2-o(1))d$. Jeder solche Würfel hat drei fast volle Achsen, jede Gerade liegt in etwa $q^2/2$ Würfeln.
   - **Vermutung:** Beides zusammen zwingt bei $p_2$ nahe 1 einen festen Anteil der Richtungen zu fast exakten Projektionen $|\pi_i(S)|\approx B$. Mit Nr. 305/307 (kleine Defekte, Packung) ließe sich dann $p_2\to0$ zeigen. Für die offene Verträglichkeitsfrage aus ANSAETZE bliebe der Teilpermutationstyp.

3. **Teilpermutationstyp und Matching.**
   - **Heuristik:** Im reinen Typ 1 haben die schweren Flächen $m\approx q/2$, es gibt $\approx2R/q$ davon, und es gibt $\approx2R/3$ Würfel des Typs. Die Inzidenzen „schwere Fläche, Würfel“ gehen dann genau auf. Fast jede schwere Fläche ist in fast jedem Würfel durch sie die ausgewählte, mit fast allen Punkten in $G$.
   - **Folgerung:** An einem Punkt $p\in S$ bilden die Orientierungen der schweren Flächen durch $p$ dann fast immer ein **Matching** auf den $q+2$ Spalten. Zwei Orientierungen $\{i,j\}$, $\{i,r\}$ widersprechen sich im Würfel $\{i,j,r\}$.
   - **Vermutung:** Das ist das Gegenstück zum 1-regulären Spaltengraphen aus §4. Eine Paritäts- oder Zählbilanz über diese Matchings könnte den reinen Typ 1 bei Faktor 4 ausschließen, oder ihn bei geradem $q$ als Kandidaten für eine Konstruktion mit $d=(4+o(1))q^{q-2}$ auszeichnen. Die Bilanz $\sum_p\#\{\text{schwere Flächen durch }p\}\approx R\approx2|S|$ widerspricht dem nicht.

```text
HANDOVER
branch: claude/serene-cray-2tkmnm
commit: siehe PR (Basis 12cb4c0)
target: Fremdgegenlese R3_TQ_ECKE_ASTRA.md (Nr. 315, 316)
live_record: unveraendert (keine Tabellenzelle)
run_log_last3: STAERKE5-BZ (Nachtrag 226) | STAERKE5-SCHICHT (Nachtrag 227) | DASZKO-TRANSFER (Nachtrag 228)
gate_status: verifiers SHA 3/3 OK, test_verifiers 23/23, git diff main -- verifiers/ leer
files: 5 neu (docs/fernziel/R3_TQ_ECKE_GEGENLESE_OPUS.md, scripts/fernziel/ecke_gegenlese_opus/{check.py,run_all.sh,output.txt,SHA256SUMS}) / 0 geaendert / geschuetzte Pfade: leer
deviations: kein RUN_LOG/STATUS-Eintrag (Auftrag); Nr. 315/316 waren schon B (Gemini) – Gegenlese ist die zweite; Budget Pruefer 14,9 s + 15,5 s Repro, ecke_tq Repro 12,6 s
unverified: O5 Normierungsabgleich ueber Kopfzeilen Nr. 57/365 (C); Teil 2 Punkte 1-3 Vermutungen (C); Literatur Bespalov nicht gelesen
repro: scripts/fernziel/ecke_gegenlese_opus/run_all.sh ; output.txt sha256 7a54df639ba1d859c8e8364ff3e5393a9ae3d93b809e08cad0043c37ee352601
decision_question: (a) ANSAETZE TQ-ECKE auf B/"R2" angleichen (O1); (b) in Nr. 315/316/FERNZIEL "asymptotisch" und "ueberholt Satz O" vermerken (O2, O3); (c) Teil 2 Punkt 1 (Konstante 8 -> 4) als kleiner Auftrag: Vorhersage Kreuzung R2-K bei q=11 statt 19, Tabellenwert unveraendert
```
