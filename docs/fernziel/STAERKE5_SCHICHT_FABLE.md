# Stärke 5: eine einzelne Schicht außerhalb von PG(2,q) — Gegenbeispiele in Ebenen planarer Funktionen (kommutative Halbkörper, Coulter–Matthews)

23.12.2026 · STAERKE5-SCHICHT · Fable (Claude Code) · Basis `ed08889` (main nach Merge #709) · Handbeweise **nicht von einer anderen Modellfamilie gegengelesen (C)**, eigenfamiliär gegengelesen (§9), Rechnungen mit Befehl in §9.

Grundlage: [THEOREMS](../THEOREMS.md) Nr. 358–367, [Stärke 5 ohne (E)](STAERKE5_OHNE_E_FABLE.md) (Satz L, Lokalform, Befund 9a), [Zählschranke (BZ)](STAERKE5_BZ_FABLE.md) (Lemma P, Satz 8, Teil 2 Punkt 2), [Gegenlese Helium](GEGENLESE_G1_G3_HELIUM.md) (Teil 2, Punkt 1), [Hall(25) (Opus)](STAERKE5_HALL25_OPUS.md), Nachträge 208, 220, 224–226 in [Abnahme 2](R3_TQ_ABNAHME_2_CLAUDE.md).
Code: [`scripts/fernziel/staerke5_schicht/`](../../scripts/fernziel/staerke5_schicht/), [Ausgabe](../../scripts/fernziel/staerke5_schicht/output.txt), [Prüfsummen](../../scripts/fernziel/staerke5_schicht/SHA256SUMS).

## Teil 1 · Ergebnis und Urteil

**Urteil.** Die Antwort auf die Frage des Auftrags ist **ja**: Es gibt nicht desarguessche projektive Ebenen ungerader Ordnung, die in einer Lage eine Schicht tragen. Das kleinste Beispiel, das ich kenne, hat die Ordnung 27; in Ordnung 9 gibt es keines, in Ordnung 25 sind fünf der bekannten Ebenen geprüft. Ein Charakterisierungssatz „Schicht in einer Lage ⇒ Ebene desarguessch“ ist damit falsch, ebenso die schwächere Fassung „zwei verträgliche Schichten ⇒ desarguessch“. Heliums Vermutung (das Fehlen schon einer Schicht sei das Hindernis außerhalb von $PG(2,q)$) gilt in den Ordnungen 9 und 25 in jeder gerechneten Ebene, aber nicht allgemein. Der Code-Ausschluss ist damit nicht näher gerückt. Der Bericht liefert fünf Dinge.

1. **Einen Mechanismus (§2).** Jede Zentralkollineation mit Zentrum $V$ bildet Bögen der Form auf Bögen der Form ab, und zwei Bilder teilen genau die Punkte auf der Achse. Ist $V$ ein **Translationspunkt** (die Elationen mit Zentrum $V$ bilden eine Gruppe der Ordnung $q^2$), so ist die Elationsbahn **jedes** Bogens der Form eine Schicht. Dort gibt es also genau dann eine Schicht, wenn es überhaupt einen Bogen der Form gibt, und die Bogenzahl der Lage ist $q^2$ mal die Zahl der Bögen durch ein beliebiges Punktpaar.
2. **Gegenbeispiele mit Formel (§3).** In der Ebene eines kommutativen Halbkörpers $(S,+,\circ)$ ungerader Ordnung ist $\{(x,x\circ x)\}$ mit dem Fernpunkt $(\infty)$ ein Oval, $(\infty)$ ist ein Translationspunkt, und die $q^2$ Funktionen $x\circ x+m\circ x+t$ bilden eine Schicht (Satz H). Über den Mittelkern erhält man $\lvert N_m\rvert-1\ge2$ paarweise verträgliche Schichten. Allgemeiner (Satz P, aus der Gegenlese): In der Ebene jeder **geraden planaren Funktion** $f$ ist $\{-f(x-a)+b\}$ eine Schicht. Das erfasst auch die Coulter–Matthews-Ebenen, in denen $(\infty)$ **kein** Translationspunkt ist. Gebaut und geprüft: Halbkörper-Ebenen für $q=27,81,125,243,343,625$, die Coulter–Matthews-Ebene der Ordnung 81.
3. **Eine Schichtenkarte der Ordnungen 9, 25, 27 (§4).** In der Halbkörper-Ebene `tw27` der Ordnung 27 tragen genau 27 der 286 146 Lagen eine Schicht, die Lagen (Translationspunkt, Ferngerade, eine weitere Gerade). Dort gibt es genau 1458 Bögen der Form, die Graphen von $\pm x^4+x*m+b$, in genau zwei Schichten. In jeder anderen Lage von `tw27` und der dualen Ebene, in jeder Lage von Hughes(25), der Fastkörper-Ebene der Ordnung 25, ihrer dualen Ebene und in allen nicht desarguesschen Lagen der Ordnung 9 gibt es ein Punktpaar ohne Bogen, also keine Schicht. In vier weiteren dualen Translationsebenen (irregulärer Fastkörper der Ordnung 25, André-Ebenen der Ordnungen 25 und 27) gibt es am Translationspunkt exakt keinen Bogen der Form.
4. **Eine widerlegte Vermutung (§6).** Der Entwurf dieses Berichts vermutete **(T)**: „Schicht ⇒ $V$ Translationspunkt“. (T) gilt in allen Lagen der Ordnungen 9, 25, 27, die gerechnet sind, ist aber **falsch**: Die Coulter–Matthews-Ebene der Ordnung 81 trägt eine Schicht an einem Punkt mit $\lvert E_V\rvert=81$. Das hat die eigenfamiliäre Gegenlese gefunden; ich habe es mit eigenem Programm bestätigt. Die bedingte Folgerung „(T) ⇒ (D3) für Primzahlordnung“ ist damit ohne Grundlage.
5. **Was bleibt (§6).** Alle bekannten Schichten ungerader Ordnung liegen in Ebenen planarer Funktionen, und die Ovale der Schicht sind eine Bahn einer Gruppe der Ordnung $q^2$, die $V$ und eine Zusatzgerade festhält und regulär auf den Geraden außerhalb von $V$ wirkt. Ob jede Schicht so entsteht (Frage (T′)), ist offen und durch drei Typen von Beispielen nur schwach gestützt.

| Aussage | Belegart | Bereich |
|---|---|---|
| **Lemma Z.** Für $\gamma\ne1$ aus $G_V$ (Zentralkollineationen mit Zentrum $V$) und einen Bogen der Form $K$ ist $\gamma K$ ein Bogen der Form derselben Lage, und $K\cap\gamma K$ besteht genau aus den Punkten von $K$ auf der Achse von $\gamma$. $G_V$ wirkt frei auf den Bögen der Form; $N_{\rm Form}\equiv0\pmod{\lvert G_V\rvert}$. | Handbeweis (C); Rechnung: Teilbarkeit in allen 25 Lagenbahnen der Ordnung 9 und $PG(2,9)$ | jede Ebene, $q\ge4$ |
| **Satz E (Elationsschicht).** Die Bahn eines Bogens der Form unter $E_V$ hat $\lvert E_V\rvert$ Bögen, je zwei mit höchstens einem gemeinsamen sichtbaren Punkt. Ist $\lvert E_V\rvert=q^2$, so ist sie eine Schicht; die Bögen der Lage zerfallen in $N_{\rm Form}/q^2$ solche Schichten, durch jedes Punktpaar gehen gleich viele Bögen, und jede $G_V$-Bahn ist eine Teilfamilie aus $\lvert K\rvert-1$ paarweise verträglichen Schichten ($K$ der Kern der dualen Translationsebene). | Handbeweis (C); Rechnung: Schichten direkt an der Geradenliste geprüft ($PG(2,9)$, `tw27`, `tw27d`) | jede Ebene, $q\ge4$ |
| **Satz H (kommutative Halbkörper).** $\{(x,x\circ x)\}\cup\{(\infty)\}$ ist ein Oval; $(\infty)$ ist ein Translationspunkt; $\{x\circ x+m\circ x+t\}$ ist eine Schicht jeder Lage $((\infty),\{\ell_\infty,[x=c]\})$. Mit Mittelkern $N_m$: $\lvert N_m\rvert-1$ paarweise verträgliche Schichten $(x\circ\mu)\circ x+m\circ x+t$. | Handbeweis (C); Rechnung für sieben Prähalbkörper, $q=27$ bis 625 (Oval, Kerne, nicht assoziativ), zwei Programme; $q=27$ zusätzlich durch Suche | $q$ ungerade |
| **Satz P (gerade planare Funktionen).** Ist $f$ planar und gerade auf $\mathbb F_q$, so ist $\{-f(x-a)+b\}$ eine Schicht jeder Lage $((\infty),\{\ell_\infty,[x=c]\})$ der Ebene $\Pi(f)$. | Handbeweis (C, vom Gegenleser, von mir nachvollzogen); Rechnung $x^{14}$ über $\mathbb F_{81}$ und $\mathbb F_{243}$ | $q$ ungerade |
| **Befund 81.** Coulter–Matthews-Ebene zu $x^{14}$ über $\mathbb F_{81}$: Schicht in den 81 Lagen $((\infty),\{\ell_\infty,[x=c]\})$, aber $\lvert E_{(\infty)}\rvert=81<q^2$. | Rechnung an der Geradenliste, zwei Programme (Gegenlese in C, hier Python) | $q=81$ |
| **Befund 27.** `tw27` und `tw27d`: Schichten genau in den 27 Lagen $((\infty),\{\ell_\infty,[x=c]\})$; dort $N_{\rm Form}=1458$, genau 2 Schichten (beide Elationsbahnen, verträglich, keine gemischte), Bögen genau $\pm x^4+x*m+b$. In den 351 Lagen $((\infty),\{[x=c],[x=c']\})$ kein Bogen. In jeder anderen Lagenbahn ein Paar ohne Bogen. | Rechnung, vollständig je Lagenbahn (Bahnen unter einer Untergruppe), Schichten auf drei Wegen (Suche, Formel, exakte Überdeckung) | $q=27$ |
| **Befund 25.** Hughes(25), `nf25`, `nf25d`: in jeder Lagenbahn ein Paar ohne Bogen oder (am Translationspunkt von `nf25d`) exakt kein Bogen. Hall(25) und dual: höchstens 600 Bögen je Lage (Nr. 362), also keine Schicht. | Rechnung, vollständig je Lagenbahn; Hall(25) aus Nr. 362 | $q=25$ |
| **Befund 9 (Kontrolle).** Hall(9), dual, Hughes(9): in jeder der 25 Lagenbahnen ein Paar ohne Bogen (wie Befund 9a); $N_{\rm Form}$ aus `paarboegen` stimmt in allen Bahnen mit Nr. 363 überein. | Rechnung, vollständig, drittes Programm | $q=9$ |
| **Befund weitere.** Duale Ebenen zum irregulären Fastkörper der Ordnung 25, zu einer André-Ebene der Ordnung 25 und zu zwei André-Ebenen der Ordnung 27: an allen Lagen des Translationspunkts $N_{\rm Form}=0$. | Rechnung, vollständig je Bahn der Lagen am Translationspunkt | $q=25,27$ |
| **Befund PG.** In $PG(2,q)$, $q$ ungerade, sind die Schichten einer Lage genau die $2(q-1)$ Elationsbahnen. | Rechnung (exakte Überdeckung), Bogenliste nach Segre | $q\le27$ |
| **Folgerung N.** (N0) aus [BZ](STAERKE5_BZ_FABLE.md), Teil 2 Punkt 2 („kein Netz von Bögen der Form in nicht desarguesschen Lagen“) ist falsch. „Schicht ⇒ desarguessch“ und „zwei verträgliche Schichten ⇒ desarguessch“ sind falsch. | Zeuge `tw27` (Rechnung) und Satz H (C) | $q=27$; mit Literatur jedes $p^h$, $h\ge3$ |
| **(T) ist falsch.** „Schicht in einer Lage ungerader Ordnung ⇒ $V$ Translationspunkt“ gilt in allen gerechneten Lagen der Ordnungen 9, 25, 27 und ist durch Befund 81 widerlegt. | Zeuge (Rechnung, zwei Programme) | $q=81$ |
| **Frage (T′).** Entsteht jede Schicht ungerader Ordnung als Bahn einer Gruppe der Ordnung $q^2$, die $V$ und eine Zusatzgerade festhält und regulär auf den Geraden außerhalb von $V$ wirkt? | offen; wahr in $PG(2,q)$ ($q\le27$), `tw27`, Coulter–Matthews 81 für die dort bekannten Schichten | offen |

Keine Aussage über Neuheit. Kein Tabellenwert, kein CAN-Wert. Nichts davon ist eingetragen.

**Was das Ergebnis nicht ist.** Kein Ausschluss des Codes für ein $q\ge11$ und kein Beweis von (D3) oder (M′), auch nicht bedingt. Die Halbkörper-Ebenen tragen Schichten, aber in der einzigen voll gerechneten (`tw27`) nur zwei je Lage; eine Familie brauchte 26, eine Lokalform 78. Die Ovale aus Satz H sind vermutlich bekannt (§7); neu für das Repo ist die Lesart als Schicht und die Karte. Für $q\ge49$ ist nichts aufgezählt, nur die Formel geprüft; in der Coulter–Matthews-Ebene ist nur die eine Schicht bekannt, nicht $N_{\rm Form}$.

### 1. Rahmen

Bezeichnungen wie in [ohne (E)](STAERKE5_OHNE_E_FABLE.md) §1 und [BZ](STAERKE5_BZ_FABLE.md) §1. Eine **Lage** ist $(\Pi,V,\{a,b\})$: eine projektive Ebene der Ordnung $q$, ein Punkt $V$, zwei **Zusatzgeraden** $a,b$ durch $V$. Die übrigen $q-1$ Geraden durch $V$ heißen **sichtbar**, ihre Punkte $\ne V$ **sichtbare Punkte**. $Z$ ist die Menge der $q^2$ Geraden außerhalb von $V$. Ein **Bogen der Form** ist eine Wahl je eines sichtbaren Punkts auf jeder sichtbaren Geraden, keine drei kollinear. $N_{\rm Form}$ ist ihre Zahl.

- Eine **Schicht** ist eine Menge von $q^2$ Bögen der Form, von denen je zwei höchstens einen sichtbaren Punkt teilen. Gleichwertig (Abzählen): Jedes Paar sichtbarer Punkte auf verschiedenen sichtbaren Geraden liegt in genau einem Bogen der Menge. In [BZ](STAERKE5_BZ_FABLE.md) heißt das „Netz“.
- Zwei Schichten heißen **verträglich**, wenn je zwei Bögen aus verschiedenen Schichten höchstens zwei sichtbare Punkte teilen. Eine **Teilfamilie** ist eine Menge paarweise verträglicher Schichten, eine **Familie** eine Teilfamilie aus $q-1$ Schichten (Bedingung (L-i) der Lokalform). Eine Lokalform besteht aus drei Familien mit Kreuzbedingung (Nr. 364).

Eine **Zentralkollineation mit Zentrum $V$** ist eine Kollineation, die jede Gerade durch $V$ festlässt. Sie hat eine **Achse** (eine punktweise feste Gerade); liegt $V$ auf der Achse, heißt sie **Elation**, sonst **Homologie**. Benutzt werden die folgenden Lehrbuchtatsachen (Hughes–Piper, Projective Planes, Kap. IV; Dembowski, Finite Geometries, Kap. 3; aus dem Gedächtnis):

- (Z-a) Eine Zentralkollineation $\ne1$ mit Zentrum $V$ und Achse $\ell$ hat außer $V$ und den Punkten von $\ell$ keinen Fixpunkt.
- (Z-b) Die Zentralkollineationen mit Zentrum $V$ bilden eine Gruppe $G_V$, die Elationen darin einen Normalteiler $E_V$. $E_V$ wirkt frei auf den $q^2$ Geraden außerhalb von $V$, also $\lvert E_V\rvert\le q^2$.
- (Z-c) $\lvert E_V\rvert=q^2$ gilt genau dann, wenn die duale Ebene eine Translationsebene mit Translationsgerade $V$ ist. $V$ heißt dann **Translationspunkt**, $\Pi$ eine duale Translationsebene. $E_V$ ist dann elementarabelsch, $q$ eine Primzahlpotenz, und $\lvert G_V\rvert=q^2(\lvert K\rvert-1)$, wobei $K$ der Kern der Translationsebene ist ($G_V$ ist dual die Gruppe der Dilatationen).
- (Z-d) Eine Translationsebene von Primzahlordnung ist desarguessch (André 1954).

In $PG(2,q)$ ist jeder Punkt ein Translationspunkt und $\lvert G_V\rvert=q^2(q-1)$.

Die Gruppen $E_V$ und $G_V$ werden in den Rechnungen nicht aus der Bauart übernommen, sondern aus der Geradenliste bestimmt ([`zentral.py`](../../scripts/fernziel/staerke5_schicht/zentral.py): jede Kandidatenabbildung aus Zentrum, Achse und einem Punktpaar konstruiert und an allen Geraden geprüft).

### 2. Lemma Z und Satz E: Schichten als Elationsbahnen

**Lemma Z.** Sei $(\Pi,V,\{a,b\})$ eine Lage der Ordnung $q\ge4$, $K$ ein Bogen der Form und $\gamma\in G_V$, $\gamma\ne1$, mit Achse $\ell$.

- (a) $\gamma K$ ist ein Bogen der Form derselben Lage.
- (b) Die gemeinsamen sichtbaren Punkte von $K$ und $\gamma K$ sind genau die Punkte von $K$ auf $\ell$. Ist $\gamma$ eine Elation, so ist das genau ein Punkt ($\ell$ sichtbar) oder keiner ($\ell\in\{a,b\}$). Ist $\gamma$ eine Homologie, so sind es höchstens zwei.
- (c) $\gamma K\ne K$. $G_V$ wirkt frei auf der Menge der Bögen der Form, und $N_{\rm Form}\equiv0\pmod{\lvert G_V\rvert}$.

*Beweis.* (a) $\gamma$ lässt $V$ und jede Gerade durch $V$ fest, bildet also sichtbare Punkte auf sichtbare Punkte derselben sichtbaren Geraden ab und erhält Kollinearität. (b) Sei $u\in K$. Der einzige Punkt von $\gamma K$ auf der Geraden $Vu$ ist $\gamma(u)$. Also liegt $u$ in $\gamma K$ genau dann, wenn $\gamma(u)=u$, nach (Z-a) genau dann, wenn $u\in\ell$. Eine Gerade durch $V$ trägt genau einen Punkt von $K$ (sichtbar) oder keinen ($a$, $b$); eine Gerade außerhalb von $V$ trägt höchstens zwei, weil $K$ ein Bogen ist. (c) Aus $\gamma K=K$ folgte nach (b) $K\subseteq\ell$, gegen $\lvert K\rvert=q-1\ge3$. Die Bahnen haben also alle die Länge $\lvert G_V\rvert$. $\square$

**Satz E.** Sei $K$ ein Bogen der Form der Lage $(\Pi,V,\{a,b\})$, $q\ge4$.

- (a) Die Bahn $E_VK$ besteht aus $\lvert E_V\rvert$ Bögen der Form, von denen je zwei höchstens einen sichtbaren Punkt teilen.
- (b) Die Bahn $G_VK$ zerfällt in $\lvert G_V\rvert/\lvert E_V\rvert$ Bahnen von $E_V$. Zwei Bögen aus verschiedenen dieser $E_V$-Bahnen teilen höchstens zwei sichtbare Punkte.
- (c) Sei $V$ ein Translationspunkt. Dann ist $E_VK$ eine **Schicht**. Die Bögen der Form der Lage zerfallen in $N_{\rm Form}/q^2$ Schichten dieser Art. Durch je zwei sichtbare Punkte auf verschiedenen sichtbaren Geraden gehen genau $N_{\rm Form}/q^2$ Bögen der Form. Die Bahn $G_VK$ ist eine Teilfamilie aus $\lvert K_\Pi\rvert-1$ Schichten, wobei $K_\Pi$ der Kern der dualen Translationsebene ist.

*Beweis.* (a) Für $e\ne e'$ in $E_V$ ist $eK\cap e'K=e(K\cap e^{-1}e'K)$, und $e^{-1}e'\ne1$ ist eine Elation; Lemma Z (b), (c). (b) $E_V$ ist normal in $G_V$. Liegen $\gamma K$ und $\gamma'K$ in verschiedenen $E_V$-Bahnen, so ist $\gamma^{-1}\gamma'\notin E_V$, also eine Homologie; Lemma Z (b). (c) $q^2$ Bögen, die paarweise höchstens einen sichtbaren Punkt teilen, überdecken $q^2\binom{q-1}2$ verschiedene Punktpaare; so viele gibt es. Jede Schicht überdeckt jedes Paar genau einmal, daher die Zahl je Paar. Die letzte Aussage ist (b) mit (Z-c). $\square$

**Folgerungen.**

1. **An einem Translationspunkt gibt es genau dann eine Schicht, wenn es einen Bogen der Form gibt.** Die Stufe „Schicht“ der Leiter fällt dort mit der Stufe „ein einziger $q$-Bogen durch $V$ mit den Tangenten $a,b$“ zusammen.
2. **Rechenweg.** An einem Translationspunkt ist $N_{\rm Form}$ exakt bestimmt, sobald alle Bögen durch **ein** Punktpaar aufgezählt sind. Das kostet in Ordnung 25 etwa 40 s, in Ordnung 27 etwa 3 min je Lage (ein Kern).
3. **Duale Fassung.** Sei $\pi$ die duale Ebene, eine Translationsebene mit Ferngerade $V$. Ein Bogen der Form an $V$ ist dasselbe wie $q-1$ affine Geraden von $\pi$, je eine aus $q-1$ der $q+1$ Parallelklassen, keine drei durch einen Punkt („Dualbogen mit Ferngerade“). Die Schicht besteht aus seinen $q^2$ Translaten. In dieser Form ist Satz E (c) offensichtlich: Eine Translation $\ne1$ lässt aus jeder Parallelklasse entweder alle Geraden oder keine fest, zwei Translate teilen also höchstens die Gerade einer Klasse.
4. **Die zweite Ebene.** Die Schicht $S=E_VK$ ist als Netz isomorph zu $Z$: Die Abbildung $e(z_0\cap\ell)\mapsto e(K\cap\ell)$ auf jeder sichtbaren Geraden $\ell$ (wohldefiniert, weil zwei Elationen mit gleichem Bild von $z_0\cap\ell$ sich um eine Elation mit Achse $\ell$ unterscheiden) bildet die Gerade $ez_0$ auf den Bogen $eK$ ab. Die Bruck-Ergänzung $\Pi(S)$ ist also isomorph zu $\Pi$.
5. **Teilbarkeit als Kontrolle.** $N_{\rm Form}$ ist in jeder Lage durch $\lvert G_V\rvert$ teilbar. In Ordnung 9 erklärt das die Werte aus Nr. 363: in Hall(9) $\lvert G_V\rvert=72$ an den Fernpunkten ($1080=15\cdot72$, $432=6\cdot72$), in Hughes(9) $\lvert G_V\rvert=18$ an den Punkten der Baer-Unterebene ($324$, $270$), am Translationspunkt der dualen Hall-Ebene $\lvert G_V\rvert=162$ und $N_{\rm Form}=0$ ([Ausgabe](../../scripts/fernziel/staerke5_schicht/output.txt), Abschnitt Ordnung 9).

**Was Satz E nicht sagt.** Dass jede Schicht einer Lage an einem Translationspunkt eine Elationsbahn ist. Für gerades $q$ ist das falsch: $PG(2,8)$ hat 5950 Netze, davon 70 Elationsbahnen (Satz 8 in [BZ](STAERKE5_BZ_FABLE.md)). Für ungerades $q$ ist es in allen gerechneten Fällen wahr (§5).

### 3. Satz H und Satz P: kommutative Halbkörper und gerade planare Funktionen

Ein **Prähalbkörper** ist $(S,+,\circ)$ mit einer endlichen abelschen Gruppe $(S,+)$ und einer in beiden Argumenten additiven Verknüpfung $\circ$ ohne Nullteiler; mit Einselement heißt er **Halbkörper**. Die Ebene $\Pi(S)$ hat die Punkte $(x,y)\in S^2$, $(m)$ für $m\in S$ und $(\infty)$, und die Geraden $y=m\circ x+t$ (mit dem Fernpunkt $(m)$), $[x=c]$ (mit $(\infty)$) und $\ell_\infty$. Das ist eine projektive Ebene: Durch $(x_1,y_1),(x_2,y_2)$ mit $x_1\ne x_2$ geht genau eine Gerade, weil $m\mapsto m\circ(x_1-x_2)$ bijektiv ist; zwei Geraden mit $m\ne m'$ treffen sich in genau einem Punkt, weil $x\mapsto(m-m')\circ x$ bijektiv ist. Für $q=27$ sind die Axiome zusätzlich an der Geradenliste geprüft.

**Satz H.** Sei $(S,+,\circ)$ ein kommutativer Prähalbkörper ungerader Ordnung $q$ und $V=(\infty)$.

- (a) $V$ ist ein Translationspunkt von $\Pi(S)$: $E_V=\{(x,y)\mapsto(x,\ y+n\circ x+s):n,s\in S\}$.
- (b) Für alle $m,t\in S$ hat $x\circ x=m\circ x+t$ höchstens zwei Lösungen. $O=\{(x,x\circ x):x\in S\}\cup\{(\infty)\}$ ist ein Oval mit der Tangente $\ell_\infty$ in $(\infty)$.
- (c) Für jedes $c\in S$ ist $\mathcal S_1=\{x\mapsto x\circ x+n\circ x+s\ (x\ne c):n,s\in S\}$ eine Schicht der Lage $((\infty),\{\ell_\infty,[x=c]\})$. Jeder ihrer Bögen wird durch einen Punkt von $[x=c]$ zu einem Oval ergänzt.

*Beweis.* (a) Die Abbildung $\varepsilon_{n,s}$ führt $y=m\circ x+t$ in $y=(m+n)\circ x+(t+s)$ über (Additivität im linken Argument), lässt jede Gerade $[x=c]$ fest und setzt sich durch $(m)\mapsto(m+n)$, $(\infty)\mapsto(\infty)$ auf $\ell_\infty$ fort. Sie lässt also jede Gerade durch $(\infty)$ fest. Für $n\ne0$ sind genau die Punkte der Geraden $[x=x_0]$ mit $n\circ x_0=-s$ fest, für $n=0\ne s$ genau die der Ferngeraden. Die Achse geht in beiden Fällen durch $(\infty)$. Das sind $q^2$ Elationen mit Zentrum $(\infty)$.

(b) Weil $q$ ungerade ist, gibt es genau ein $h$ mit $h+h=m$. Mit Kommutativität und Additivität ist $(x-h)\circ(x-h)=x\circ x-m\circ x+h\circ h$. Die Gleichung lautet also $u\circ u=d$ mit $u=x-h$ und $d=t+h\circ h$. Aus $u\circ u=v\circ v$ folgt $(u-v)\circ(u+v)=0$, also $u=\pm v$. Damit trifft jede Gerade $y=m\circ x+t$ die Menge $O$ in höchstens zwei Punkten. Eine Gerade $[x=c]$ trifft $O$ in $(c,c\circ c)$ und $(\infty)$, die Ferngerade nur in $(\infty)$.

(c) $O\setminus\{(c,c\circ c)\}$ ist ein Bogen der Form der Lage; (a) und Satz E (c). Der Bogen zu $(n,s)$ ist das Bild von $O$ unter der Elation, der fehlende Ovalpunkt liegt auf $[x=c]$. $\square$

**Folgerung H (Mittelkern).** Sei $(S,+,\circ)$ ein kommutativer Halbkörper ungerader Ordnung mit Mittelkern $N_m=\{\mu:(x\circ\mu)\circ y=x\circ(\mu\circ y)\text{ für alle }x,y\}$. Für $\mu\in N_m\setminus\{0\}$ sei $g_\mu(x)=(x\circ\mu)\circ x$ und $\mathcal S_\mu=\{g_\mu+n\circ x+s\}$. Dann ist jedes $\mathcal S_\mu$ eine Schicht der Lage $((\infty),\{\ell_\infty,[x=c]\})$, und $\mathcal S_\mu,\mathcal S_\nu$ sind für $\mu\ne\nu$ verträglich. Die Lage trägt also eine Teilfamilie aus $\lvert N_m\rvert-1$ Schichten. Weil $N_m$ den Primkörper enthält, sind das mindestens $p-1\ge2$.

*Beweis.* $x\star y=(x\circ\mu)\circ y$ ist additiv in beiden Argumenten und nullteilerfrei. Es ist kommutativ: $y\star x=(y\circ\mu)\circ x=x\circ(\mu\circ y)=(x\circ\mu)\circ y$ (zweimal Kommutativität, dann $\mu\in N_m$). Jedes $m$ ist $n\circ\mu$ für genau ein $n$, und $m\circ x=(n\circ\mu)\circ x=n\star x$. Die Geraden von $\Pi(S)$ sind also die Geraden $y=n\star x+t$, und Satz H (b), angewandt auf $\star$, gibt, dass $g_\mu(x)=x\star x=m\circ x+t$ höchstens zwei Lösungen hat. $N_m$ ist unter Subtraktion abgeschlossen, und $g_\mu-g_\nu=g_{\mu-\nu}$. Zwei Bögen aus $\mathcal S_\mu$ und $\mathcal S_\nu$ unterscheiden sich um $g_{\mu-\nu}+n\circ x+s$, stimmen also an höchstens zwei Stellen überein. $\square$

Die Schichten $\mathcal S_\mu$ mit $\mu$ im linken Kern $N_l$ bilden zusammen eine $G_V$-Bahn (Satz E (c)): Die Homologie $(x,y)\mapsto(x,c\circ y)$, $c\in N_l$, führt $\mathcal S_1$ in $\mathcal S_c$ über. Im Dickson-Halbkörper der Ordnung 81 sind die acht Schichten also vier $G_V$-Bahnen.

**Nicht desarguessch.** $\Pi(S)$ ist genau dann desarguessch, wenn $S$ zu einem Körper isotop ist (Albert, Knuth; Literatur). Für die Rechnung genügt: Der Isotop mit Eins $(x\circ e)\ast(e\circ y)=x\circ y$ koordinatisiert dieselbe Ebene (Punktabbildung $(x,y)\mapsto(e\circ x,y)$), und jeder Ternärkörper einer desarguesschen Ebene ist ein Körper. Ein nicht assoziatives Tripel in $\ast$ zeigt also, dass die Ebene nicht desarguessch ist. Für `tw27` ist zusätzlich der Desargues-Test an der Geradenliste gerechnet (Nachtrag 224).

**Gerechnete Beispiele** ([`halbkoerper.py`](../../scripts/fernziel/staerke5_schicht/halbkoerper.py), [Ausgabe](../../scripts/fernziel/staerke5_schicht/output.txt)). Albert: $x\circ y=x^{p^k}y+xy^{p^k}$ über $\mathbb F_{p^h}$ mit $h/\mathrm{ggT}(h,k)$ ungerade. Dickson: $(a,b)\circ(c,d)=(ac+\nu b^pd^p,\ ad+bc)$ über $\mathbb F_{p^k}^2$, $\nu$ ein Nichtquadrat.

| Prähalbkörper | $q$ | kommutativ, nullteilerfrei | $x\circ x$ Oval | Isotop mit Eins | Kerne links / mitte / rechts | verträgliche Schichten $\lvert N_m\rvert-1$ (von $q-1$) |
|---|---|---|---|---|---|---|
| $\mathbb F_{27}$, $\mathbb F_{81}$ (Kontrolle) | 27, 81 | ja | ja | assoziativ | $q/q/q$ | 26, 80 |
| Albert $p=3,h=3,k=1$ | 27 | ja | ja | nicht assoziativ | 3 / 3 / 3 | 2 (von 26) |
| Dickson $p=3,k=2$ | 81 | ja | ja | nicht assoziativ | 3 / 9 / 3 | 8 (von 80) |
| Albert $p=5,h=3,k=1$ | 125 | ja | ja | nicht assoziativ | 5 / 5 / 5 | 4 (von 124) |
| Albert $p=3,h=5$, $k=1$ und $k=2$ | 243 | ja | ja | nicht assoziativ | 3 / 3 / 3 | 2 (von 242) |
| Albert $p=7,h=3,k=1$ | 343 | ja | ja | nicht assoziativ | 7 / 7 / 7 | 6 (von 342) |
| Dickson $p=5,k=2$ | 625 | ja | ja | nicht assoziativ | 5 / 25 / 5 | 24 (von 624) |

Für $q=27$ ist zusätzlich direkt geprüft, dass die 729 Wörter jedes Punktpaar genau einmal überdecken. Für die übrigen folgt die Schichteigenschaft aus der Nullteilerfreiheit ($m\circ x+t$ hat für $(m,t)\ne(0,0)$ höchstens eine Nullstelle).

**Existenz allgemein (Literatur, aus dem Gedächtnis, nicht nachgeschlagen).** Kommutative Halbkörper, die keine Körper sind, gibt es für jede ungerade Primzahlpotenz $q=p^h$ mit $h\ge3$: für ungerades $h$ Alberts getwistete Körper ($k=1$), für gerades $h\ge4$ Dicksons Halbkörper. Für $q=p$ und $q=p^2$ gibt es keine (jeder Halbkörper dieser Ordnungen ist ein Körper). Die kleinste Ordnung ist 27.

**Die Ebene `tw27`.** Die in Nachtrag 224 gebaute Ebene hat die Geraden $y=x*m+b$ mit $x*m=xm+x^3m^9$ über $\mathbb F_{27}$. Dieser Prähalbkörper ist nicht kommutativ, aber $x*u^3=xu^3+x^3u$ ist symmetrisch in $x,u$. Mit $m=u^3$ ist `tw27` also die Ebene des kommutativen Prähalbkörpers $x\circ u=xu^3+x^3u$ (Albert, $p=3$, $h=3$, $k=1$), und $x\circ x=2x^4=-x^4$. Die Schicht aus Satz H ist $\{-x^4+x*m+b\}$, die zweite $\{x^4+x*m+b\}$.

**Der Zeuge in einer Zeile.** $\mathbb F_{27}=\mathbb F_3[t]/(t^3-t-1)$. Für alle $u,b\in\mathbb F_{27}$ hat $-x^4=xu^3+x^3u+b$ höchstens zwei Lösungen: Mit $x=w-u$ ist $-(w-u)^4-(w-u)u^3-(w-u)^3u=-w^4+u^4$ (die gemischten Terme heben sich in Charakteristik 3 weg), also $w^4=u^4-b$, und $w^4=v^4$ gilt in $\mathbb F_{27}$ nur für $w=\pm v$, weil $\mathrm{ggT}(4,26)=2$ ist.

**Satz P (gerade planare Funktionen; aus der Gegenlese).** Sei $q$ ungerade und $f:\mathbb F_q\to\mathbb F_q$ **planar** ($x\mapsto f(x+d)-f(x)$ ist für jedes $d\ne0$ bijektiv) und **gerade** ($f(-x)=f(x)$). Die Ebene $\Pi(f)$ hat die Punkte $(x,y)$, $(a)$, $(\infty)$ und die Geraden $y=f(x-a)+b$ (mit dem Fernpunkt $(a)$), $[x=c]$ (mit $(\infty)$) und $\ell_\infty$; dass das für planares $f$ eine projektive Ebene ist, ist Dembowski–Ostrom (Literatur; für $x^{14}$ über $\mathbb F_{81}$ sind die Axiome geprüft).

- (a) Für alle $a,a',d$ hat $f(x-a)+f(x-a')=d$ höchstens zwei Lösungen. $O=\{(x,-f(x))\}\cup\{(\infty)\}$ ist ein Oval mit der Tangente $\ell_\infty$ in $(\infty)$.
- (b) Für jedes $c$ ist $\mathcal S=\{x\mapsto-f(x-a)+b\ (x\ne c):a,b\in\mathbb F_q\}$ eine Schicht der Lage $((\infty),\{\ell_\infty,[x=c]\})$.
- (c) Die Gruppe $T=\{(x,y)\mapsto(x+u,y+v)\}$ der Ordnung $q^2$ besteht aus Kollineationen, hält $(\infty)$ und $\ell_\infty$ fest und wirkt regulär auf den Geraden außerhalb von $(\infty)$ und auf den $q^2$ Ovalen $\{(x,-f(x-a)+b)\}\cup\{(\infty)\}$. Elationen mit Zentrum $(\infty)$ sind darin nur die $q$ Abbildungen mit $u=0$.

*Beweis.* (a) Setze $w=x-(a+a')/2$ und $e=(a'-a)/2$; die Gleichung wird $f(w+e)+f(w-e)=d$. Seien $w\ne v$ zwei Lösungen, $D=w-v$ und $\Delta_D(t)=f(t+D)-f(t)$. Dann ist $f(w+e)-f(v+e)=-(f(w-e)-f(v-e))$, also $\Delta_D(v+e)=-\Delta_D(v-e)$. Weil $f$ gerade ist, gilt $-\Delta_D(t)=f(-t)-f(-t-D)=\Delta_D(-t-D)$. Also $\Delta_D(v+e)=\Delta_D(e-w)$, und weil $\Delta_D$ bijektiv ist, $w=-v$. Je zwei verschiedene Lösungen sind also negativ zueinander; es gibt höchstens zwei. Der Graph von $-f$ trifft die Gerade $y=f(x-a)+b$ in den Lösungen von $f(x)+f(x-a)=-b$. (b) Zwei Wörter $-f(x-a)+b$, $-f(x-a')+b'$ stimmen für $a\ne a'$ an genau einer Stelle überein (Planarität), für $a=a'$, $b\ne b'$ an keiner. Jedes ist nach (a) ein Bogen der Form. (c) Nachrechnen; $(x,y+v)$ hat die Achse $\ell_\infty$. $\square$

Für eine Dembowski–Ostrom-Funktion ($f(x+y)-f(x)-f(y)$ biadditiv, etwa $f(x)=\tfrac12x\circ x$ in einem kommutativen Prähalbkörper) ist $\Pi(f)$ die Halbkörper-Ebene in anderen Koordinaten ($y\mapsto y-f(x)$), und Satz P (b) ist die Schicht $-x\circ x+m\circ x+t$ aus Folgerung H. Neu gegenüber Satz H sind die geraden planaren Funktionen, die nicht von dieser Art sind: $f(x)=x^{(3^\alpha+1)/2}$ über $\mathbb F_{3^h}$ mit ungeradem $\alpha$ und $\mathrm{ggT}(\alpha,h)=1$ (Coulter–Matthews 1997; Literatur, aus dem Gedächtnis). Der Exponent ist für ungerades $\alpha$ gerade.

**Befund 81 (Coulter–Matthews-Ebene).** [`planar.py`](../../scripts/fernziel/staerke5_schicht/planar.py): $f(x)=x^{14}$ über $\mathbb F_{81}$ ist planar, gerade und nicht Dembowski–Ostrom; ebenso über $\mathbb F_{243}$. Für die Ordnung 81 ist die Ebene als Geradenliste gebaut (6643 Punkte, Axiome vollständig). Die 6561 Wörter $-f(x-a)+b$ auf $x\ne0$ sind Bögen der Form und überdecken jedes der 20 732 760 Punktpaare genau einmal. Die Elationen mit Zentrum $(\infty)$, aus der Geradenliste bestimmt, sind genau 81, alle mit Achse $\ell_\infty$. **$(\infty)$ ist kein Translationspunkt, die Ebene ist nicht desarguessch, und die Lage trägt eine Schicht.** Die Gegenlese hat dasselbe mit einem eigenen C-Programm gerechnet, dort auch für $x^{42}$ und mit dem Zusatz, dass es keine Homologie mit Zentrum $(\infty)$ gibt ($\lvert G_V\rvert=81$). Wie viele Bögen der Form die Lage insgesamt hat und ob es weitere Schichten gibt, ist nicht gerechnet.

### 4. Schichtenkarte: Ordnung 9, 25, 27

[`schichtkarte.py`](../../scripts/fernziel/staerke5_schicht/schichtkarte.py) entscheidet für jede Lagenbahn (Vertreter und Bahnen aus [`bahnen.py`](../../scripts/fernziel/staerke5_ohne_e/bahnen.py), unverändert), ob die Lage eine Schicht trägt:

- Ist $\lvert E_V\rvert=q^2$ (aus der Geradenliste bestimmt), zählt [`paarboegen.c`](../../scripts/fernziel/staerke5_schicht/paarboegen.c) alle Bögen der Form durch ein Punktpaar. Nach Satz E (c) ist $N_{\rm Form}$ das $q^2$-fache. Die Schichten werden unter $E_V$ ausgerollt und direkt geprüft (Form, kein kollineares Tripel, jedes Paar genau einmal).
- Sonst werden Punktpaare in fester Reihenfolge durchgegangen, bis eines ohne Bogen gefunden ist. Eine Schicht überdeckt jedes Paar; ein Paar ohne Bogen schließt jede Schicht aus.

| Ebene | Lagen | Lagenbahnen | Bahnen mit $\lvert E_V\rvert=q^2$ | Lagen mit Schicht | wo | Bahnen mit Paar ohne Bogen |
|---|---|---|---|---|---|---|
| $PG(2,9)$ (Kontrolle) | 4095 | 1 | 1 | 4095 | überall, 16 Schichten, 56 verträgliche Paare | — |
| Hall(9) | 4095 | 9 | 0 | 0 | — | 9 |
| Hall(9) dual | 4095 | 9 | 5 (45 Lagen, $N_{\rm Form}=0$) | 0 | — | 4 |
| Hughes(9) | 4095 | 7 | 0 | 0 | — | 7 |
| Hughes(25) | 211 575 | 8 | 0 | 0 | — | 8 |
| `nf25` | 211 575 | 12 | 0 | 0 | — (Fast-Schicht in 50 Lagen, s. u.) | 12 (eine Bahn erst über die volle Aufzählung) |
| `nf25d` | 211 575 | 12 | 8 (325 Lagen, $N_{\rm Form}=0$) | 0 | — | 4 |
| `tw27` | 286 146 | 6 | 2 (378 Lagen) | **27** | $((\infty),\{\ell_\infty,[x=c]\})$: $N_{\rm Form}=1458$, 2 Schichten, verträglich | 4 |
| `tw27d` | 286 146 | 6 | 2 (378 Lagen) | **27** | wie `tw27` | 4 |

Die Zeilen je Bahn stehen in der [Ausgabe](../../scripts/fernziel/staerke5_schicht/output.txt). Hall(25) und die duale Ebene sind hier nicht neu gerechnet: Nach der vollständigen Aufzählung von Opus (Nr. 362) hat jede Lage höchstens 600 Bögen der Form, weniger als $q^2=625$, also keine Schicht; an den Translationslagen der dualen Ebene ist die Zahl 0, wie Satz E mit $\lvert G_V\rvert=2500$ verlangt.

**Befund 27.**

- In `tw27` gibt es an den 27 Lagen $((\infty),\{\ell_\infty,[x=c]\})$ genau $1458=2\cdot27^2$ Bögen der Form. Die Suche findet durch ein Punktpaar genau zwei Bögen; ihre Elationsbahnen sind zwei Schichten, die verträglich sind. [`netze.py`](../../scripts/fernziel/staerke5_schicht/netze.py) vergleicht die 1458 Bögen mit der Formel: Es sind genau die Graphen von $\pm x^4+x*m+b$. Die exakte Überdeckung findet genau zwei Schichten, keine gemischte.
- Die 1458 Bögen sind **eine** $G_V$-Bahn ($\lvert G_V\rvert=1458$, Kern $\mathbb F_3$). Die Lage trägt eine Teilfamilie der Größe 2 und nicht mehr; eine Familie brauchte 26 Schichten.
- An den 351 Lagen $((\infty),\{[x=c],[x=c']\})$ gibt es keinen Bogen der Form. In $PG(2,27)$ liegen dort die Hyperbeln $c/(x-c_0)+\dots$; in `tw27` haben sie kein Gegenstück.
- In den übrigen vier Lagenbahnen ($V$ affin oder $V$ ein anderer Fernpunkt; $\lvert E_V\rvert=1$ bzw. 27) hat schon das erste geprüfte Paar keinen Bogen.
- `tw27d` zeigt dasselbe Bild. Die Ebene eines kommutativen Halbkörpers ist selbstdual; die Gegenlese hat die Polarität $(a,b)\leftrightarrow[y=a\circ x-b]$ für `tw27` an der Geradenliste geprüft. `tw27` und `tw27d` sind also dieselbe Ebene, und die zweite Zeile ist eine Kontrolle über die dualisierte Geradenliste.

**Befund 25.**

- **Hughes(25).** $\lvert E_V\rvert=25$ und $\lvert G_V\rvert=100$ an den Punkten der Baer-Unterebene, sonst $\lvert G_V\rvert=1$. In allen acht Lagenbahnen gibt es ein Paar ohne Bogen.
- **`nf25d`.** An den 325 Lagen des Translationspunkts gibt es exakt keinen Bogen der Form ($\lvert G_V\rvert=2500$). Wie in der dualen Hall-Ebene der Ordnungen 9 und 25 geht durch den Translationspunkt kein einziger $q$-Bogen. In den vier übrigen Bahnen gibt es ein Paar ohne Bogen.
- **`nf25`.** An den beiden ausgezeichneten Fernpunkten ist $\lvert E_V\rvert=25$ und $\lvert G_V\rvert=600=q(q-1)$ (Translationen in Richtung $V$ und die Homologien des Fastkörpers). Diese 650 Lagen sind die bogenreichsten; [`volllage.py`](../../scripts/fernziel/staerke5_schicht/volllage.py) zählt sie über die Bahnen von $G_V$ voll auf. In den 600 Lagen mit zwei affinen Zusatzgeraden ist $N_{\rm Form}=1200$ (zwei $G_V$-Bahnen); 151 800 Punktpaare liegen in zwei Bögen, 575 in 48 und 20 125 in keinem. In den 50 Lagen (ausgezeichneter Fernpunkt, Ferngerade, affine Gerade) ist $N_{\rm Form}=600$, eine einzige $G_V$-Bahn, siehe unten. In den übrigen zehn Bahnen hat ein Paar aus der festen Folge keinen Bogen.

**Befund F (Fast-Schicht in `nf25`).** In den 50 Lagen $(V,\{\ell_\infty,g\})$ mit einem ausgezeichneten Fernpunkt $V$ teilen je zwei der $600=q^2-q$ Bögen der Form höchstens einen sichtbaren Punkt. Sie überdecken 165 600 der 172 500 Punktpaare genau einmal. Die 6900 leeren Paare sind genau die Paare auf den 25 Geraden $\ne\ell_\infty$ durch einen Punkt $R$ der Ferngeraden (den zweiten ausgezeichneten Fernpunkt), und $R$ ergänzt jeden der 600 Bögen zu einem Oval. Die 600 Bögen und diese 25 Geraden bilden zusammen ein Netz; eine Schicht ist das nicht, weil Geraden keine Bögen sind, und mehr Bögen hat die Lage nicht. Der Grund ist Lemma Z (b): Keine Achse einer Homologie aus $G_V$ trifft den Bogen zweimal. Dasselbe Bild gibt es in $PG(2,q)$ mit den Hyperbeln $c/x+t$, $c\ne0$ (nicht gerechnet, aus der Formel).

Ohne Translationspunkt sind also schon in Ordnung 25 $q^2-q$ Bögen mit paarweise höchstens einem gemeinsamen Punkt möglich; in Ordnung 81 sind es $q^2$ (Befund 81).

**Befund 9.** Die Kontrolle bestätigt Befund 9a mit einem dritten Programm: In jeder der 25 Lagenbahnen gibt es ein Paar ohne Bogen. Die volle Zählung je Bahn stimmt mit Nr. 363 überein (1080, 432, 384, 192; 408, 384, 0; 324, 270, 192, 84, 0), und jede Zahl ist durch $\lvert G_V\rvert$ teilbar.

**Weitere duale Translationsebenen.** [`weitere.py`](../../scripts/fernziel/staerke5_schicht/weitere.py) baut vier weitere Translationsebenen aus ihren Quasikörpern, prüft die Axiome und die Desargues-Verletzung, dualisiert und zählt an jeder Bahn von Lagen am Translationspunkt die Bögen durch ein Punktpaar. Die übrigen Lagen dieser Ebenen sind nicht gerechnet.

| Ebene (dual zu) | $q$ | $\lvert E_V\rvert$ | $\lvert G_V\rvert$ | Bahnen der Lagen an $V$ | $N_{\rm Form}$ an $V$ |
|---|---|---|---|---|---|
| `nf25`, regulärer Fastkörper (Kontrolle zu `nf25d`) | 25 | 625 | 2500 | 9 | 0 in allen |
| `inf25`, irregulärer Fastkörper (Gruppe $SL(2,3)$) | 25 | 625 | 2500 | 7 | 0 in allen |
| `andre25`, André, $x^5m$ für $N(m)\in\{1,2\}$ | 25 | 625 | 2500 | 17 | 0 in allen |
| `andre27a`, André, $x^3m$ für $N(m)=-1$ | 27 | 729 | 1458 | 10 | 0 in allen |
| `andre27b`, André, $x^9m$ für $N(m)=-1$ | 27 | 729 | 1458 | 10 | 0 in allen |

**Beobachtung (O).** In keiner der sieben gerechneten dualen Translationsebenen, die keine Halbkörper-Ebenen sind (Hall(9), Hall(25) nach Nr. 362, `nf25`, `inf25`, `andre25`, `andre27a`, `andre27b`), geht ein $q$-Bogen durch den Translationspunkt. In der einen gerechneten Halbkörper-Ebene gehen 1458 je Lage durch ihn, alle aus Satz H. Ob ein $q$-Bogen durch den Translationspunkt einer dualen Translationsebene ungerader Ordnung einen kommutativen Halbkörper erzwingt, ist eine naheliegende Frage; der Suchtreffer in §7 beweist das unter einer Pascal-Bedingung für $n\equiv3\pmod 4$. Ich habe dazu kein Argument.

### 5. Schichten in PG(2,q)

Für ungerades $q$ sind die Bögen der Form der Lage $((\infty),\{\ell_\infty,[x=0]\})$ von $PG(2,q)$ nach Segre die Graphen von $cx^2+mx+t$ und $c/x+mx+t$, $c\ne0$ (Nr. 360 §4; für $q\le13$ ist die Anzahl $2q^2(q-1)$ in [BZ](STAERKE5_BZ_FABLE.md) gezählt). Die $2(q-1)$ Mengen zu festem Typ und festem $c$ sind die Elationsbahnen, je $q-1$ bilden eine $G_V$-Bahn (eine Familie). [`netze.py`](../../scripts/fernziel/staerke5_schicht/netze.py) zählt alle Schichten als exakte Überdeckungen der Punktpaare:

| $q$ | 5 | 7 | 9 | 11 | 13 | 17 | 19 | 23 | 25 | 27 |
|---|---|---|---|---|---|---|---|---|---|---|
| Bögen | 200 | 588 | 1296 | 2420 | 4056 | 9248 | 12 996 | 23 276 | 30 000 | 37 908 |
| Schichten | 8 | 12 | 16 | 20 | 24 | 32 | 36 | 44 | 48 | 52 |
| davon Elationsbahnen | 8 | 12 | 16 | 20 | 24 | 32 | 36 | 44 | 48 | 52 |

**Befund PG.** Für jede ungerade Primzahlpotenz $q\le27$ ist jede Schicht in $PG(2,q)$ eine Elationsbahn. Für $q=7,9$ stand die Anzahl schon in [BZ](STAERKE5_BZ_FABLE.md) (Befund Familien). Für gerades $q$ ist die Aussage falsch (5880 gemischte Netze in $PG(2,8)$). Einen Beweis für alle ungeraden $q$ habe ich nicht versucht; er wäre eine Aussage über $q^2$ Kegelschnitte durch $V$ mit gemeinsamen Tangenten.

In `tw27` ist ebenfalls jede Schicht eine Elationsbahn (Befund 27). In der Coulter–Matthews-Ebene der Ordnung 81 ist die bekannte Schicht **keine** Elationsbahn ($\lvert E_V\rvert=81$); die Aussage „jede Schicht ungerader Ordnung ist eine Elationsbahn“ ist also falsch.

### 6. Was das für die Leiter heißt

**Folgerung N (Negativbefunde mit Zeugen).**

1. **(N0) ist falsch.** In [BZ](STAERKE5_BZ_FABLE.md), Teil 2 Punkt 2, stand als schwächste gemeinsame Beobachtung „(N0): kein Netz von Bögen der Form in nicht desarguesschen Lagen“. `tw27` trägt in 27 Lagen zwei Netze. (N0) gilt in den Ordnungen 9 und 25 in allen gerechneten Ebenen.
2. **„Schicht ⇒ desarguessch“ ist falsch**, ebenso **„zwei verträgliche Schichten ⇒ desarguessch“** (`tw27`: zwei; Dickson-Ebene der Ordnung 81: acht; Ordnung 625: 24).
3. **„Schicht ⇒ viele Ovale mit Kegelschnitt-Eigenschaft“ ist in den Beispielen wahr, aber in einem schwachen Sinn.** Die Schicht besteht aus $q^2$ Ovalen, die Bilder eines einzigen unter einer Gruppe der Ordnung $q^2$ sind; sie teilen $V$, die Tangente in $V$ und paarweise höchstens einen weiteren Punkt außerhalb der Zusatzgeraden. Das ist die Eigenschaft von Parabeln mit gemeinsamer Achsenrichtung. Mehr (etwa Pascal) folgt aus der Schicht nicht; nach einem Suchtreffer (§7) charakterisiert eine Pascal-Eigenschaft für vier Punkte gerade die kommutativen Halbkörper-Ebenen, nicht $PG(2,q)$.
4. **Segre-artige Argumente können „Schicht ⇒ desarguessch“ nicht liefern.** Der Beweis von Satz H (b) ist quadratische Ergänzung und braucht nur Kommutativität, Additivität und Division durch 2. Die Ungeradheit geht ein, die Assoziativität nicht.

**Die Leiter nach diesem Bericht.** Für eine Lage $(\Pi,V,\{a,b\})$ ungerader Ordnung:

| Stufe | verlangt | $PG(2,q)$ | nicht desarguessch, bekannt |
|---|---|---|---|
| ein Bogen der Form | 1 | $2q^2(q-1)$ | in fast allen Ebenen, in vielen Lagen |
| eine Schicht | $q^2$ Bögen, paarweise $\le1$ | $2(q-1)$ Schichten | Ebenen gerader planarer Funktionen an $(\infty)$: kommutative Halbkörper (Translationspunkt), Coulter–Matthews (kein Translationspunkt); sonst keine gefunden |
| Teilfamilie der Größe $r$ | $r$ verträgliche Schichten | $r=q-1$ | Halbkörper: $r=\lvert N_m\rvert-1$, also 2 ($q=27$), 8 ($q=81$), 24 ($q=625$); Coulter–Matthews: nur $r=1$ bekannt |
| Familie = Laguerre-Fastebene mit dieser Ableitung | $r=q-1$ | 2 Familien | keine bekannt; „keine“ ist (M′) |
| Lokalform | 3 Familien mit Kreuzbedingung | keine (Nr. 360 §4) | keine bekannt; „keine“ ist (D3) |

Die Stufe „Schicht“ trennt also nicht mehr $PG(2,q)$ von allen anderen Ebenen. Zwischen „Schicht“ und „Familie“ liegt in den Beispielen ein Faktor von mindestens $\sqrt q+1$ in der Zahl verträglicher Schichten (Dickson: $\lvert N_m\rvert=\sqrt q$). Ob eine dieser Ebenen ab Ordnung 81 in einer Lage mehr verträgliche Schichten trägt, als hier angegeben, ist nicht gerechnet.

**Die widerlegte Vermutung (T).** Der Entwurf vermutete:

> **(T)** Trägt eine Lage $(\Pi,V,\{a,b\})$ ungerader Ordnung eine Schicht, so ist $V$ ein Translationspunkt von $\Pi$.

(T) gilt in allen gerechneten Lagen der Ordnungen 9, 25 und 27: keine Schicht außerhalb von $PG(2,9)$; Hall(25) und dual (Nr. 362), Hughes(25), `nf25`, `nf25d`; `tw27`, `tw27d` (Schichten genau an Translationspunkt-Lagen). Das sind neun nicht desarguessche Ebenen (`tw27` und `tw27d` sind isomorph; die Gegenlese hat die Polarität $(a,b)\leftrightarrow[y=a\circ x-b]$ an der Geradenliste geprüft). **(T) ist trotzdem falsch:** Befund 81. Mit (T) fällt auch die schärfere Fassung „jede Schicht ist eine Elationsbahn“ und die im Entwurf gezogene bedingte Folgerung „(T) ⇒ (D3) für Primzahlordnung“. Die Lehre für die Belegart: Neun Ebenen in drei Ordnungen waren zu wenig, und alle neun liegen unterhalb der kleinsten Ordnung, in der es eine planare Funktion gibt, die nicht Dembowski–Ostrom ist.

Befund F (§4) zeigte schon in Ordnung 25, wie knapp (T) dort hält: $q^2-q$ Bögen mit paarweise höchstens einem gemeinsamen Punkt gibt es ohne Translationspunkt.

**Was allen bekannten Schichten gemeinsam ist (Hinweis des Gegenlesers, von mir an den drei Typen nachgerechnet).** In jedem bekannten Beispiel gibt es eine Kollineationsgruppe $T$ der Ordnung $q^2$, die $V$ und eine Zusatzgerade $a$ festhält, regulär auf den $q^2$ Geraden außerhalb von $V$ wirkt, und die Ovale der Schicht (Bögen mit ihrem Ergänzungspunkt auf $b$) sind eine Bahn von $T$:

- $\Pi(f)$, $f$ gerade und planar: $T=\{(x+u,y+v)\}$ (Satz P (c)).
- Halbkörper-Ebenen: dieselbe Gruppe in den Koordinaten von $\Pi(f)$, $f=\tfrac12x\circ x$; in den Koordinaten $y=m\circ x+t$ ist das $(x,y)\mapsto(x+u,\ y-u\circ x+v')$.
- $PG(2,q)$, Schicht $cx^2+mx+t$: $T_\gamma=\{(x,y)\mapsto(x+u,\ y+2\gamma ux+\gamma u^2+v)\}$ mit $\gamma\notin\{0,c\}$.

$T$ lässt die sichtbaren Geraden nicht einzeln fest und bewegt $b$; die Schicht einer Lage ist der Ausschnitt einer $T$-Bahn von Ovalen. Ebenen mit einer abelschen Gruppe dieser Art sind die Ebenen vom Typ (b) bei Dembowski–Piper, die Ebenen planarer Funktionen (Literatur, aus dem Gedächtnis).

> **Frage (T′).** Entsteht jede Schicht einer Lage ungerader Ordnung auf diese Weise?

(T′) ist eine Frage, keine Arbeitsvermutung: Sie stützt sich auf drei Typen von Beispielen und auf keine Lage, in der sie hätte scheitern können. Wäre sie wahr und die Gruppe abelsch, so säße jede Lokalform in einer Ebene vom Typ (b). Für Primzahlordnung sind solche Ebenen nach meiner Erinnerung desarguessch (planare Funktionen über $\mathbb F_p$ sind quadratisch: Gluck, Hiramine, Rónyai–Szőnyi, um 1989/90; nicht nachgeschlagen). Das gäbe (D3) für Primzahlen. Beide Glieder dieser Kette sind ungeprüft, und das erste hat denselben Status, den (T) vor der Gegenlese hatte.

**Wie schwer ist jede Aussage dieser Art?** Jede Aussage „Schicht ⇒ $\Pi$ desarguessch“ für Primzahlordnung $q\ge7$ impliziert, dass jede Ableitung einer Laguerre-Fastebene der Ordnung $q$ desarguessch ist, mit Steinke 2000 also, dass jede Laguerre-Fastebene und jede Laguerre-Ebene von Primzahlordnung miquelsch ist. Das ist nach meiner Kenntnis offen (nach Monzillo–Penttila–Siciliano, §7, sind Laguerre-Ebenen nur bis Ordnung 9 klassifiziert). Bekannt ist die Richtung für Elations-Laguerre-Ebenen, wo die Gruppe vorausgesetzt wird (§7). Die schwächere Fassung

- **(T_F)** Trägt eine Lage ungerader Ordnung eine **Familie**, so ist $V$ ein Translationspunkt (gleichwertig: jede Ableitung einer Laguerre-Fastebene ungerader Ordnung ist eine duale Translationsebene bezüglich des Fernpunkts der Erzeuger)

ist durch Befund 81 nicht berührt (dort ist nur eine Schicht bekannt). Für sie gibt es hier keinen Beleg in die eine oder andere Richtung.

**Was ein Netzpaar hergibt.** Eine Schicht $S$ und $Z$ sind zwei $(q-1)$-Netze auf denselben $q(q-1)$ sichtbaren Punkten, deren Wörter über Kreuz an höchstens zwei Stellen übereinstimmen; die Beziehung ist symmetrisch ((Z1) in [BZ](STAERKE5_BZ_FABLE.md) §6). Auf der Suche nach einer erzwungenen Gruppe habe ich Folgendes versucht; nichts davon unterscheidet ein Netzpaar mit Gruppe von einem ohne:

1. **Zählung.** Die Inzidenzmatrix $M$ zwischen $Z$ und $S$ (Einträge $\lvert z\cap s\rvert\in\{0,1,2\}$) erfüllt $MM^{\mathsf T}=(q^2-2q)I+(q^2-2q+2)J-qD$ mit der Adjazenz $D$ des Turmgraphen auf $Z$. Das ist reine Doppelzählung und gilt für jedes Netzpaar, auch für die gemischten Netze in $PG(2,8)$.
2. **Parität.** Für ungerades $q$ ist die Tangentialmatrix $T\equiv M\pmod 2$ über $\mathbb F_2$ eine partielle Isometrie vom Rang $(q-1)^2$ ($TT^{\mathsf T}T=T$, $TT^{\mathsf T}=I+J+D$). Das ist Lemma T aus [BZ](STAERKE5_BZ_FABLE.md) für alle Bögen der Schicht zugleich und gibt wieder keine Bedingung an die Ebene. (Beide Formeln hat die Gegenlese von Hand hergeleitet und an $PG(2,q)$, $q\le11$, und `tw27` nachgerechnet.)
3. **Tangentengraph.** An jedem sichtbaren Punkt $u$ bilden die $q$ Geraden und die $q$ Bögen durch $u$ einen 2-regulären bipartiten Graphen (Berührung in $u$). In einer Elationsbahn ist er eine Vereinigung von Kreisen der Länge $2p$. In einem allgemeinen Netzpaar sehe ich keinen Grund für diese Struktur und kein Mittel, aus ihr eine Kollineation zu bauen.
4. **Zweite Ebene.** $\Pi(S)$ ist eine projektive Ebene auf denselben sichtbaren Punkten, in der $Z$ eine Schicht ist. In einer Elationsbahn ist $\Pi(S)\cong\Pi$ (Folgerung 4 in §2), in $\Pi(f)$ ebenfalls ($y\mapsto-y$). Ohne Gruppe ist nicht einmal diese Isomorphie klar.

**Für den Code.** Eine Lokalform verlangt $3(q-1)$ Schichten in drei Familien. Der Bericht zeigt, dass die erste Stufe (eine Schicht) außerhalb von $PG(2,q)$ erreichbar ist, in Ebenen, die der desarguesschen in einem genauen Sinn ähnlich sind (eine Gruppe der Ordnung $q^2$ an einer Fahne, ein Oval durch $V$). Für die ersten offenen Ordnungen 11 und 13 ändert das nichts: Eine Lokalform müsste in einer nicht desarguesschen Ebene von Primzahlordnung sitzen, und über solche Ebenen sagt dieser Bericht nichts.

### 7. Literatur (geprüft und nicht geprüft)

Am Volltext (arXiv) nachgesehen:

- **Monzillo–Penttila–Siciliano**, Classifying pseudo-ovals, translation generalized quadrangles, and elation Laguerre planes of small order, arXiv:2402.19211, §1.2–1.3. Daraus: Eine *Elations-Laguerre-Ebene* lässt eine Gruppe zu, die jeden Erzeuger festhält und regulär auf den Kreisen wirkt. Ihre abgeleiteten Ebenen sind duale Translationsebenen (dort zitiert: Steinke 1991, Theorem 3; Joswig 1999, Lemma 2.3), ihre Ordnung ist eine Primzahlpotenz, und für Primzahlordnung sind sie miquelsch (André und Chen–Kaerlein). Endliche Elations-Laguerre-Ebenen sind gleichwertig zu Pseudo-Ovalen in $PG(3n-1,q)$ (Steinke 1991, Theorem 4; Joswig 1999, Theorem 5.3). „No other pseudo-ovals are known“ als die elementaren; „every known finite Laguerre plane is ovoidal“. In Steinkes Koordinaten ist die abgeleitete Ebene dual zur Translationsebene eines Spreizsatzes, und die Kreise außerhalb von $P$ geben ein Büschel von Ovalen durch das Translationszentrum (dort für gerades $q$ ausgesprochen). Steinke 2006 klassifiziert so die Elations-Laguerre-Ebenen der Ordnung 16 über die Ovale in den dualen Translationsebenen. Laguerre-Ebenen sind nur bis Ordnung 9 vollständig klassifiziert (Ordnung 9: Steinke 1992).

**Einordnung.** Satz E für eine ganze Familie mit Gruppe der Ordnung $q^3$ ist damit bekannt. Hier neu (für das Repo; kein Neuheitsanspruch) ist die Fassung für einen einzelnen Bogen ohne Fastebene: Jeder Bogen der Form an einem Translationspunkt erzeugt eine Schicht. Der Weg von Steinke 2006 (Ovale in dualen Translationsebenen klassifizieren) ist derselbe wie Folgerung 2 in §2. Die Frage, ob es ein nicht elementares Pseudo-Oval in ungerader Charakteristik gibt, ist die Frage nach einer Familie aus Elationsbahnen mit zusätzlicher Gruppe; sie ist offen.

Nur als Suchtreffer (Titel und Kurzfassung, nicht am Volltext):

- „On an oval with the four point Pascalian property“ (Canad. Math. Bull.): Eine endliche Translationsebene oder duale Translationsebene der Ordnung $n\equiv3\pmod 4$ mit einem Oval mit Pascal-Eigenschaft für vier Punkte lässt sich durch einen kommutativen Halbkörper koordinatisieren. Das ist eine Umkehrung zu Satz H (b) unter einer Zusatzbedingung an das Oval.
- Baer: Die absoluten Punkte einer Polarität einer Ebene ungerader, nicht quadratischer Ordnung bilden ein Oval. Kantor, Commutative semifields and symplectic spreads: Knuths Würfel verbindet kommutative Halbkörper mit symplektischen Faserungen.

Aus dem Gedächtnis, nicht nachgeschlagen: Dembowski–Ostrom 1968 (planare Funktionen und ihre Ebenen), Dembowski–Piper 1967 (Typ (b)), Coulter–Matthews 1997 (planare Monome $x^{(3^\alpha+1)/2}$; Ebenen der Lenz–Barlotti-Klasse II.1), Gluck, Hiramine, Rónyai–Szőnyi (planare Funktionen über $\mathbb F_p$ sind quadratisch); Ganley 1972 (eine Halbkörper-Ebene hat genau dann eine Polarität, wenn sie von einem kommutativen Halbkörper koordinatisiert wird; das Oval aus Satz H (b) ist dann die Menge der absoluten Punkte von $(x,y)\leftrightarrow[y=x\circ X-\dots]$, im Wortlaut nicht geprüft); Dickson 1906 und Albert (kommutative Halbkörper); Knuth 1965 (Isotopie und Isomorphie der Ebenen); André 1954; Steinke 2000 (Nachtrag 208); Hughes–Piper und Dembowski für (Z-a) bis (Z-c); Segre.

Nicht gefunden: eine Aussage der Form (T) oder (T_F) („eine Ableitung einer Laguerre-Ebene ungerader Ordnung ist eine duale Translationsebene“) ohne Gruppenvoraussetzung. Die Suche bestand aus zwei Abfragen (Websuche, alphaXiv) und ist keine Literaturwache.

### 8. Kandidaten und Rechenweg

**Wo eine Schicht sitzt oder sitzen kann.**

- **Ebenen gerader planarer Funktionen** an der Fahne $((\infty),\ell_\infty)$: belegt (Satz P). Das sind die Ebenen kommutativer Halbkörper (ab Ordnung 27) und die Coulter–Matthews-Ebenen (ab Ordnung 81). Offen ist dort die Zahl der Schichten und der verträglichen Schichten je Lage; gerechnet ist sie nur für `tw27` (zwei).
- **Duale Translationsebenen am Translationspunkt.** Dort entscheidet ein einziger Bogen (Satz E). Die Frage ist rein über Translationsebenen: Welche Translationsebenen ungerader Ordnung $q$ besitzen $q-1$ affine Geraden verschiedener Richtung, keine drei durch einen Punkt? Ja: Ebenen kommutativer Halbkörper (Satz H). Nein nach Rechnung: Hall(9), Hall(25) (Nr. 362), `nf25`, `inf25`, `andre25`, `andre27a`, `andre27b` (je die duale Ebene). Offen: alle übrigen, insbesondere Halbkörper-Ebenen ohne kommutativen Isotop (ab Ordnung 81), die übrigen Translationsebenen der Ordnungen 25 und 27 (Listen nach Czerwinski–Oakden und Dempwolff, nicht abgerufen) und alles ab Ordnung 49.
- **Andere Lagen mit großer Gruppe.** Fastkörper-Ebenen an den beiden ausgezeichneten Fernpunkten ($\lvert G_V\rvert=q(q-1)$): in `nf25` gibt es dort die Fast-Schicht aus Befund F, aber keine Schicht; Ordnung 49 und 81 sind nicht gerechnet. Hughes-Ebenen an Punkten der Baer-Unterebene ($\lvert E_V\rvert=\sqrt q$): in Ordnung 9 und 25 keine Schicht. Die Figueroa-Ebene der Ordnung 27 und die übrigen bekannten Ebenen der Ordnung 25 sind nicht gerechnet.
- **Ordnung 11, 13.** Kein Kandidat, weil keine nicht desarguessche Ebene bekannt ist. Planare Funktionen über $\mathbb F_p$ sind nach der Literatur quadratisch (§6), Satz P liefert dort nur $PG(2,p)$.

**Wie man prüft.**

- Ebene als Geradenliste, `zentral.py` für $\lvert E_V\rvert$ und $\lvert G_V\rvert$, `paarboegen.c` für ein Punktpaar. Am Translationspunkt ist das Ergebnis exakt; sonst sucht man ein leeres Paar. Kosten je Paar: etwa 40 s ($q=25$), 3 min ($q=27$).
- Ab $q=49$ ist die Aufzählung durch ein Paar so nicht machbar (die Knotenzahl je Paar liegt bei $5{,}6\cdot10^7$ für $q=25$ und $2{,}7\cdot10^8$ für $q=27$). Für Halbkörper-Ebenen bietet sich ein algebraischer Ansatz an: Bögen $x\mapsto B(x,x)$ mit symmetrischer biadditiver Abbildung $B$ suchen. Zwei Treffer $x\ne x'$ derselben Geraden $y=m\circ x+t$ geben $B(s,d)=m\circ d$ mit $s=x+x'$, $d=x-x'$; die Bogenbedingung ist also eine Bedingung an die Kerne der additiven Abbildungen $d\mapsto B(s,d)-m\circ d$. Nicht ausgeführt.
- Die Frage, ob in $PG(2,q)$ jede Schicht eine Elationsbahn ist, ist als exakte Überdeckung bis $q=27$ gerechnet (§5); größere $q$ sind mit demselben Programm möglich, der Aufwand liegt im Aufbau der Eingabe.

### 9. Rechnungen und Reproduktion

```sh
cd scripts/fernziel/staerke5_schicht
sha256sum -c SHA256SUMS
./run_all.sh | diff -u output.txt -       # etwa 70 min mit 4 Prozessen
```

- [`paarboegen.c`](../../scripts/fernziel/staerke5_schicht/paarboegen.c): eigene Aufzählung aller Bögen der Form durch ein Punktpaar oder einer ganzen Lage (Bitmasken, kleinster Bereich zuerst). Liest die Ebene als Geradenliste und prüft sie beim Einlesen. Nicht aus `boegen.c` oder `arcs.c` abgeleitet.
- [`zentral.py`](../../scripts/fernziel/staerke5_schicht/zentral.py): alle Elationen und Homologien mit gegebenem Zentrum aus der Geradenliste.
- [`schichtkarte.py`](../../scripts/fernziel/staerke5_schicht/schichtkarte.py): §4. Ebenen und Lagenbahnen kommen unverändert aus [`staerke5_ohne_e`](../../scripts/fernziel/staerke5_ohne_e/) (dort mit eigenen Prüfsummen).
- [`halbkoerper.py`](../../scripts/fernziel/staerke5_schicht/halbkoerper.py): §3, eigene Körperarithmetik.
- [`netze.py`](../../scripts/fernziel/staerke5_schicht/netze.py): §5 und der Formelabgleich für `tw27`; die exakten Überdeckungen rechnet `ueberdeckung.c` aus [`staerke5_bz`](../../scripts/fernziel/staerke5_bz/) (unverändert).
- [`planar.py`](../../scripts/fernziel/staerke5_schicht/planar.py): Satz P und Befund 81 (planar, gerade, Schicht; Ebene der Ordnung 81 als Geradenliste, Elationen mit Zentrum $(\infty)$).
- [`volllage.py`](../../scripts/fernziel/staerke5_schicht/volllage.py): volle Aufzählung einer Lage über die Bahnen von $G_V$ auf den Punktpaaren zweier sichtbarer Geraden, Überdeckungszahlen aller Punktpaare (Befund F).
- [`weitere.py`](../../scripts/fernziel/staerke5_schicht/weitere.py): weitere duale Translationsebenen (irregulärer Fastkörper der Ordnung 25, André-Ebenen der Ordnungen 25 und 27), nur die Lagen am Translationspunkt.

**Kontrollen.** $PG(2,9)$: $\lvert E_V\rvert=81$, $\lvert G_V\rvert=648$, 16 Schichten, 56 verträgliche Paare (zwei Familien zu je 8). Ordnung 9: alle zwölf Werte von $N_{\rm Form}$ aus Nr. 363 mit `paarboegen` reproduziert; Teilbarkeit durch $\lvert G_V\rvert$ in jeder Bahn. `halbkoerper.py`: $\mathbb F_{27}$ und $\mathbb F_{81}$ werden als assoziativ erkannt. `tw27`: Suche, Formel und exakte Überdeckung stimmen überein. `planar.py`: $x^2$ und $x^4$ werden als Dembowski–Ostrom erkannt, $x^{14}$ nicht. `weitere.py nf25` gibt an den Translationslagen dasselbe wie `schichtkarte.py nf25d`. Jeder Abschnitt der Ausgabe endet mit „Fehler 0“.

**Was die Rechnung nicht prüft.** Dass `tw27` die Halbkörper-Ebene der Ordnung 27 ist, steht auf der Bauart; geprüft sind Axiome, Desargues-Verletzung und die Symmetrie von $x*u^3$. Die Lagenbahnen stammen aus einer Untergruppe der Kollineationsgruppe (jede Kollineation geprüft); die Aussagen je Bahn gelten für alle Lagen der Bahn. „Keine Schicht“ in einer Bahn ohne Translationspunkt steht auf einem ausgewiesenen Paar ohne Bogen; die Vollständigkeit der Aufzählung durch dieses Paar steht auf `paarboegen.c` (gegen `boegen.c` in Ordnung 9 an allen Bahnen verglichen, in Ordnung 27 an der Formel). Satz E, Satz H und Satz P für allgemeines $q$ sind Handbeweise. Dass $(\infty)$ in den Coulter–Matthews-Ebenen anderer Ordnungen kein Translationspunkt ist, ist nur für die Ordnung 81 gerechnet. Die Existenz kommutativer Halbkörper für alle $p^h$, $h\ge3$, und (Z-a) bis (Z-d) sind Literatur.

Lauf `STAERKE5-SCHICHT`, 23.12.2026. Zielzelle $CA(q^5;5,q+2,q)$, hier Modellrechnung zur Lokalform (Nr. 364) für $q=9,25,27,81$ und Formelprüfung bis $q=625$, kein Suchlauf. Vollständige Aufzählung je Punktpaar; Paarfolgen mit festem Startwert `20261224` (je Lagenbahn eine eigene Folge), deterministisch, Ausgabe unabhängig von `JOBS`. Python 3.13.18, gcc 13.3.0, Intel Xeon 2,10 GHz, 4 Threads. Zeitlimit: keine Einzelrechnung über 1 h; der längste Aufruf (`weitere.py andre27b`) läuft etwa 13 min. `run_all.sh` einmal vollständig gelaufen, 3974 s. Durchsatz von `paarboegen` etwa $1{,}6\cdot10^6$ Suchknoten/s je Kern; je Paar rund $5{,}6\cdot10^7$ Knoten ($q=25$) und $2{,}7\cdot10^8$ ($q=27$), zusammen $1{,}33\cdot10^{10}$. Kein Bestwert. Belegart: vollständige Aufzählung je Lagenbahn mit Kontrollen (Ordnung 9, 25, 27); Formelprüfung (Halbkörper bis 625, planare Funktionen bis 243); Geradenliste Ordnung 81; Handbeweise C. Reproduktion: Der Abschnitt „Weitere duale Translationsebenen“ ist zeilengleich mit einem Vorlauf; `halbkoerper.py`, `planar.py`, die Ordnung 9 und $PG(2,q)$ sind je mindestens zweimal mit gleichem Ergebnis gelaufen. Die Schichtenkarte der Ordnungen 25 und 27 ist in einem Vorlauf mit einer anderen Paarfolge gerechnet (gleiche Urteile, gleiche $N_{\rm Form}$, andere Zeugenpaare); ein zweiter Gesamtlauf in der abgelegten Form steht aus. Laut Auftrag kein Eintrag in RUN_LOG, STATUS, THEOREMS, FERNZIEL.

**Gegenlese bisher.** Ein frischer Agent derselben Modellfamilie hat den Entwurf Schritt für Schritt gelesen und mit eigenen Programmen geprüft, ohne die Programme dieses Verzeichnisses zu benutzen ([`gegenlese/`](../../scripts/fernziel/staerke5_schicht/gegenlese/), `run.sh` etwa 1 min, [Ausgabe](../../scripts/fernziel/staerke5_schicht/gegenlese/output.txt)).

- **Hauptbefund: (T) ist falsch.** Der Gegenleser hat Satz P bewiesen und die Coulter–Matthews-Ebene der Ordnung 81 als Zeugen gerechnet (`gl_planar.c`). Der Entwurf hatte (T) als Vermutung mit der bedingten Folgerung „(T) ⇒ (D3) für Primzahlordnung“ geführt und die Coulter–Matthews-Ebenen in §8 nur als Kandidaten genannt (dort fälschlich „ab Ordnung 243“). Teil 1, §3, §5, §6, §8 und Teil 2 sind danach umgeschrieben; ich habe Satz P nachvollzogen und Befund 81 mit `planar.py` neu gerechnet. `gegenlese/run.sh` meldet deshalb „4 Abweichungen vom Bericht“: Sie betreffen den Entwurf und sind eingearbeitet.
- **Bestätigt (eigene Programme):** Lemma Z und Satz E an $PG(2,q)$, $q=5,7,9,11$ (Gruppenordnungen aus der Geradenliste, Lemma Z für alle $\gamma$, Schichten als exakte Überdeckung: 8, 12, 16, 20). `tw27` neu gebaut: Axiome, 1756 von 1998 Desargues-Konfigurationen verletzt, die beiden Schichten $\mp x^4+x*m+b$ gegen alle Geraden, alle $729^2$ Kreuzpaare (keines mit drei gemeinsamen Punkten), $\lvert E_V\rvert=729$, $\lvert G_V\rvert=1458$; durch ein Punktpaar genau zwei Bögen (`gl_paar.c`, 272 618 381 Knoten, dieselbe Zahl wie `paarboegen.c`). Satz H und Folgerung H an den sieben Prähalbkörpern, Kerne wie in §3; für Dickson 81 alle 28 Paare der acht Schichten direkt verträglich. Die Formeln in §6 von Hand und an $PG(2,q)$ und `tw27`.
- **Eingearbeitete Korrekturen:** Ein Satz nach Folgerung H behauptete, die Schichten $\mathcal S_\mu$ außerhalb des linken Kerns kämen von Homologien $(x\circ\mu,y)$; diese führen $\mathcal S_\nu$ aber in $\mathcal S_{\mu^{-2}\nu}$ über und erreichen nur die Hälfte (gestrichen). `tw27` und `tw27d` sind isomorph (neun, nicht zehn Ebenen). „Sieben Prähalbkörper“ statt „sechs Halbkörper“. Die Ebenenaxiome in §3 standen als „geprüft“, sind für $q\ge81$ aber nur aus den Prähalbkörper-Axiomen gefolgert (Schluss ergänzt). In Folgerung 4 (§2) wird „abelsch“ nicht gebraucht. Die Liste $q=15,21,33$ zur bedingten Folgerung enthielt Ordnungen, die Bruck–Ryser ohnehin ausschließt (mit der Folgerung entfallen).
- **Nicht geprüft hat er:** Befund 25, Befund 9, Befund F, die Lagenbahnen und die Paare ohne Bogen in den übrigen Bahnen von `tw27`, „kein Bogen“ an den 351 Lagen, die Ebenen aus `weitere.py`, Befund PG für $q\ge13$, die Literatur.
- **Nicht gegengelesen** ist die Fassung nach der Umarbeitung: Satz P in meiner Wiedergabe, die Aussage über die Gruppe $T$ in §6 und Befund F.

Das ist eigenfamiliär und ersetzt keine Gegenlese durch Dot, Sol oder Gemini.

## Teil 2 · Was sich ergibt (Vorschläge, nicht ausgeführt)

1. **Fremdgegenlese.** Lemma Z, Satz E, Satz H und Satz P sind kurz. Die Zeugen lassen sich mit einem eigenen Programm in Sekunden prüfen: 729 Wörter $-x^4+xm+x^3m^9+b$ über $\mathbb F_{27}$; $x\mapsto x^{14}$ über $\mathbb F_{81}$ planar und gerade. Der eine Punkt, der an einer großen Rechnung hängt, ist $\lvert E_{(\infty)}\rvert=81$ in der Coulter–Matthews-Ebene (zwei Programme derselben Modellfamilie).
2. **Schichtzahl in den Ebenen der Ordnung 81.** Für die Dickson-Ebene (acht verträgliche Schichten bekannt) und die Coulter–Matthews-Ebene (eine bekannt): Gibt es weitere Bögen der Form, weitere Schichten, eine Familie? Mit `paarboegen` nicht machbar; ein algebraischer Ansatz steht in §8. Das ist der Abstand dieser Ebenen von einer Laguerre-Fastebene.
3. **Übrige Ebenen der Ordnungen 25 und 27** mit `schichtkarte.py` durchgehen (je Lagenbahn ein Paar). Nach dem Schicksal von (T) ist der Zweck nicht, eine Vermutung zu stützen, sondern weitere Träger von Schichten zu finden.
4. **Literaturwache.** Gesucht: Ovale und Bogenzahlen in Ebenen planarer Funktionen und in Coulter–Matthews-Ebenen; Sätze, nach denen Ableitungen endlicher Laguerre-Ebenen ungerader Ordnung duale Translationsebenen oder Ebenen vom Typ (b) sind, ohne Gruppenvoraussetzung; der Stand zu Pseudo-Ovalen in ungerader Charakteristik. Meine Suche war flach.
5. **Für THEOREMS (Entscheidung beim Abnehmer).** Als eigene Zeilen kämen in Frage: Satz E mit Lemma Z; Satz H und Satz P mit Befund 27 und Befund 81 (B-r nach Reproduktion); die Streichung von (N0) als Arbeitsbeobachtung. (T) gehört als widerlegte Vermutung in die Zeile STAERKE5 von ANSAETZE, (T′) höchstens als offene Frage.

## Credit

Lokalform, Schichten und die Leiter: Fable (Nr. 364), auf Sol (Nr. 360) und Opus (Nr. 362). **Satz P, das Gegenbeispiel zu (T) in der Coulter–Matthews-Ebene der Ordnung 81 und der Hinweis auf die Gruppe $T$: der eigenfamiliäre Gegenleser dieses Berichts (frischer Agent, Claude).** Die Frage nach der einzelnen Schicht als Hindernis: Helium (Gegenlese G1, Teil 2 Punkt 1). Die Ebene `tw27` und die Stichprobe, in der die Bögen an den 27 Lagen zuerst auftauchten (geschätzt 1390 je Lage): Fable (Nachtrag 224). Elations-Laguerre-Ebenen, Pseudo-Ovale und der Weg über Ovale in dualen Translationsebenen: Steinke, Joswig, Thas (Literatur, §7). Kommutative Halbkörper: Dickson, Albert; planare Funktionen: Dembowski–Ostrom, Coulter–Matthews (Literatur). Hier neu für das Repo (Fable): Lemma Z, Satz E in der Fassung für einen Bogen, Satz H als Schichtaussage mit der Teilfamilie über den Mittelkern, die Schichtenkarte der Ordnungen 9, 25, 27, der Befund zu $PG(2,q)$ bis $q=27$, die (widerlegte) Vermutung (T) und Befund F.

## HANDOVER

```text
branch: claude/eloquent-newton-qrk5hp (von main ed08889)
commit: siehe PR
target: CA(q^5;5,q+2,q), q ungerade: einzelne Schicht ausserhalb von PG(2,q); Theorie und Modellrechnung q = 9, 25, 27, 81, kein Suchlauf
ergebnis: ja, es gibt Schichten in nicht desarguesschen Ebenen ungerader Ordnung; "Schicht => desarguessch" ist falsch.
  Satz E: an einem Translationspunkt ist die Elationsbahn jedes Bogens der Form eine Schicht; N_Form = q^2 * (Boegen je Paar).
  Satz H: kommutativer Halbkoerper, Schicht x o x + m o x + t, |N_m|-1 vertraegliche Schichten (gerechnet q = 27 bis 625).
  Satz P (Gegenlese): f planar und gerade => -f(x-a)+b ist Schicht; x^14 ueber GF(81): Schicht bei |E_V| = 81.
  tw27: Schichten in 27 von 286146 Lagen, je 2, N_Form = 1458. Ordnung 9, Hughes25, nf25, nf25d, Hall25 (Nr. 362): keine.
  nf25: 600 = q^2-q Boegen paarweise <= 1 gemeinsamer Punkt. PG(2,q), q <= 27: Schichten = 2(q-1) Elationsbahnen.
  Vermutung (T) "Schicht => Translationspunkt" aus dem Entwurf: von der Gegenlese widerlegt (q = 81). Code nicht ausgeschlossen.
live_record: keiner
run_log (letzte 3, unveraendert): STAERKE5-OHNE-E | GEGENLESE-G1-G3 | STAERKE5-BZ
gate_status: verifiers SHA 3/3, test_verifiers 23/23, git diff main -- verifiers/ leer; run_all.sh Exit 0, "Fehler 0" in allen
  28 Abschnittszeilen; Gegenlese (eigenfamiliaer, eigene Programme): 1 Fehler im Entwurf ((T)), 5 Korrekturen, eingearbeitet
files: 23 neu (1 Bericht, 11 unter scripts/fernziel/staerke5_schicht/, 11 unter gegenlese/) / 1 geaendert (docs/ANSAETZE.md,
  Zeile STAERKE5) / geschuetzte Pfade leer
deviations: THEOREMS, RUN_LOG, STATUS, FERNZIEL laut Auftrag nicht geaendert (weicht von AGENTS.md §2 ab); kein Charakterisierungssatz,
  sondern Gegenbeispiele; Fassung nach der Umarbeitung nicht erneut gegengelesen; Lagen ohne Translationspunkt in inf25, andre25,
  andre27a/b nicht gerechnet; Ordnung >= 49 nicht aufgezaehlt; run_all.sh einmal gelaufen (3974 s), kein zweiter Gesamtlauf;
  Budget: Vorlaeufe ca. 75 min, Erstlauf run_all 66 min, Gegenlese ca. 26 min
unverified: Lemma Z, Satz E, Satz H, Satz P (Handbeweis C, nur eigenfamiliaer); Aussage zur Gruppe T in §6 und Frage (T');
  (Z-a) bis (Z-d), Dembowski-Ostrom, Coulter-Matthews, Gluck/Hiramine/Ronyai-Szonyi, Dickson, Albert, Steinke (Literatur, teils
  Gedaechtnis); Existenz fuer alle p^h, h >= 3 (Literatur); Namen der Ebenen (Bauart); |G_V| = 81 in CM81 nur im Gegenlese-Programm
repro: cd scripts/fernziel/staerke5_schicht && sha256sum -c SHA256SUMS && ./run_all.sh | diff -u output.txt -
sha256 (output.txt): a626278af3c7060051955395266bffde43967a3aaccb8eafd182237a4043e93f
decision_question: Was zuerst?
  A: Fremdgegenlese von Lemma Z, Satz E, Satz H, Satz P und Wiederholung von Befund 27 und 81; keine Formel, kein Tabellenwert.
  B: Schichtzahl in der Dickson- und der Coulter-Matthews-Ebene der Ordnung 81 (algebraisch); Vorhersage: keine Familie; kein Tabellenwert.
  C: uebrige bekannte Ebenen der Ordnung 25, 27 mit schichtkarte.py; Vorhersage: Schichten nur in Ebenen planarer Funktionen; kein Tabellenwert.
```
