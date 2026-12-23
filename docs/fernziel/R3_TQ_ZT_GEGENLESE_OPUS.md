# Gegenlese: Z-T über zwei gewählte Richtungen und Ausreißer (Codex)

23.12.2026 · Opus (Claude Code) · Fremdgegenlese von [R3_TQ_ZT_RANG8_CODEX.md](R3_TQ_ZT_RANG8_CODEX.md) und [R3_TQ_ZT_AUSREISSER_CODEX.md](R3_TQ_ZT_AUSREISSER_CODEX.md), beide Belegart C. Kein neuer Satz, keine Änderung an Registern. Prüfer: [`scripts/fernziel/zt_gegenlese_opus/`](../../scripts/fernziel/zt_gegenlese_opus/).

## Urteil

| Aussage | Urteil | vorgeschlagene Belegart | Stelle |
|---|---|---|---|
| Satz (1), $\delta\le LR\Rightarrow\#\{m\le4L\}>16Lq^5$, jedes $d\ge6$ | trägt. Jeder Schritt von Hand nachgerechnet, Einzelschritte und Dualschritt maschinell geprüft. Zwei Stellen nur in der Darstellung lückenhaft (P1, P2) | B nach Einarbeitung von P1–P3 | RANG8 §§2–5 |
| Rang 7: $\delta>q^{3+1/300}$, ohne Zusatzbedingung | trägt | B | RANG8 §6 |
| Rang 8 unter der Punktbedingung, z. B. Momentkurve | trägt. Viertes Moment unabhängig bestätigt, auch exakt über $\mathbb F_{11}$ mit Unabhängigkeit bis zu acht Punkten | B | RANG8 §6 |
| Rückübersetzung auf Z-T und lange Arrays in einer Hyperebene | trägt | B | RANG8 §1 |
| Exponent $1/300$ | trägt mit Reserve. Bindend ist $\varepsilon<1/260$ | B | Prüfer, `exponenten.py` |
| Ausreißerfassung: $\delta\le CR\Rightarrow u\gg R/\theta$ | trägt, mit nicht expliziter Konstante $c(C)$. Nach Überschlag höchstens von der Ordnung $2^{-50}C^{-14}$. Geltungsbereich nur Spalten auf Höhe eins (P5) | B mit Reichweitenvermerk P5, P6 | AUSREISSER §§1–3 |
| Ersatz (3R) für (3) | trägt | B | AUSREISSER §2 |
| Richtungswahl bei Löchern, zweiter Durchgang mit $K\subset A_1$ | trägt, nur für $d\le7$, wie im Text vermerkt | B | AUSREISSER §3 |
| „Grenze des Arguments“ und „Offen“ | zutreffend. Für das Buchungsschema ergibt sich sogar eine harte Decke bei $u\approx A/(4q)$ (Teil 2, V1) | — | AUSREISSER §3, RANG8 §6 |

**Gesamturteil.** Die Gegenlese hat keinen tragenden Fehler gefunden. Der Potenzgewinn $q^{1/300}$ gilt in Rang 7 ohne Bedingung und in Rang 8 unter der Punktbedingung. Er ist rein asymptotisch: Mit den Konstanten des Texts schließt die Kette erst ab $\log_2 q>6225$, also etwa ab $q>10^{1874}$. Die Ausreißerfassung gilt in der behaupteten Form. Ihre Konstante liegt um viele Größenordnungen unter dem Faktor $7C$, den KV-L braucht. Das sagt der Text selbst.

## 0. Lesestand

`main` bei [`8cf00e7`](https://github.com/Justus42/covering-arrays-theory/commit/8cf00e7cad72e8df0497dece6d82487c592b9c1b). Gelesen wurden die Git-Blobs `R3_TQ_ZT_RANG8_CODEX.md` `4ea8dd8`, `R3_TQ_ZT_AUSREISSER_CODEX.md` `7bdbceb` und `STAND_CODEX_12-20.md` `2b941e1`, jeweils vollständig. Zum Abgleich kamen [Z-T robust](claude/R3_TQ_ZT_ROBUST_CLAUDECODE.md) §§1, 2.6–2.7 und 3 sowie die Registerzeilen Nr. 57, 61–64, 71, 78, 92–96, 101 und 127–132 hinzu. Codex' eigener Prüfer [`zt_rang8/check.py`](../../scripts/fernziel/zt_rang8/check.py) reproduziert den angegebenen Hash `9f313004…c3ac`. Meine Prüfskripte sind davon unabhängig geschrieben.

## 1. Z-T über zwei Richtungen (RANG8)

### Nachgerechnet

- **§2.** Parseval auf $H$ und $H/v$, also $\sum X$ und $T_v\le q^{d-1}(q-1)\delta$, dazu $\sum mX=\sum_vT_v$ und $k\ge q^2/(2L)$. Formen mit $m>4L$ tragen höchstens $q^5R^2/4$. Die kleinen Klassen tragen höchstens $q^5R^2/8$, denn $q/(q-1)\le2$. Daraus folgen $g\ge q^2/(16L)$ und $n_v\ge q^2/(16L^2)$, letzteres wegen $Y\le(q-1)\delta^2$.
- **§3.** Die Identität $Y+\delta^2=q\sum_ah_a^2$ mit $h_a\ge0$ gilt, weil $f\in v^\perp$. Daraus folgt $\max h_a\ge R/(256L^2)$, auch über Erweiterungskörpern. Die Mittelung mit $p=1/(256L^3)$ und die drei Schritte mit je $p/4$ geben $M\ge p^4\delta/128$, also $\beta=2^{-47}L^{-14}$ mit den Konstanten des Texts. Eine vierte unabhängige Normale schneidet höchstens $q^{d-5}(q-1)\le R/q$ heraus. Aus einer Klasse in $U_v^\perp$ folgt $|D\cap U_v|\le4L$.
- **§4.** Die Hilfsrechnung ist richtig: Cauchy auf $\sum1_{S_i}$, danach $n^2b_0\le(I/a_0)^2b_0$. In (3) wird sie auf das Zählmaß von $W$ eingeschränkt auf die Vereinigung der höchstens $L/\beta$ relevanten Nebenklassen angewandt. Dort gelten $M_0\le(1+1/\beta)LR$, $a_0=\beta R$ und $b_0=R/q$. Das gibt $O(L/\beta^2)$ verschiedene Flats, jedes höchstens $4L$-mal, zusammen $O(L^{30})$. In (4) sind die drei Fälle vollständig. Tschebyschow braucht $z/q\ge8L$, das folgt aus $z>q^{3/2}$. Mit $X\le\delta^2$, gültig weil jede Form eine Richtung annulliert, folgt $\ll L^9q^{3/2}$.
- **§5.** Die Monotonie $F(B_v+w)\ge F(B_v)$ gilt, weil die Differenz aus $q-1$ Nebenklassen von $U_v$ besteht. Cauchy, die Paarschwelle $a_0=\beta^2R/(2L)$, der Fall Kodimension zwei über (3) mit $T=U_v+w$, die Hilfsrechnung für Schnitte der Kodimension drei mit $M_0=\delta$ und schließlich $\dim(A\cap U_v)\ge d-4$ habe ich geprüft. Den letzten Schritt gibt es in beiden Fällen $w\not\subset U_v$ und $w\subset U_v$, im zweiten mit $A=U_v$. Die beiden Durchgänge kosten je $\beta^4/(16L^4)=\Theta(L^{-60})$.
- **§6.** Der Rang-7-Schluss $4q^7/k\le8Lq^5<16Lq^5$ ist richtig. Die Momentformel und die Unabhängigkeit bis zu acht Punkten bei hinzugefügter Konstante sind ebenfalls richtig, siehe §3.
- **§1, Rückübersetzung.** In Z-T liegen alle $q+1$ Spalten außerhalb von $H$, das ist gerade die Lateinbedingung der Hülle (vgl. Nr. 61). Ein Paar in $H$ ist ausgeschlossen, gleiche normierte Spalten erzwingen $W=H$. Die Richtungsmenge spannt $H$ auf. Es gilt $k\le\binom{q+2}2\le q^2$ für $q\ge4$, und $s=q^{n-r}\delta$.

### Präzisierungen

- **P1 (§5, dualer Schlussschritt).** Der Text behandelt $\dim(A_1^\perp\cap A_2^\perp)\in\{1,2\}$. Fehlen zwei Fälle, beide harmlos. (a) Ist der Schnitt null, gibt es keine Mitglieder, denn zwei Ebenen im Dreiraum $U_v^\perp$ schneiden sich. (b) Ist $U_v=A_i$, so ist $A_i^\perp\cap U_v^\perp$ dreidimensional, und man wählt darin eine Ebene. `geometrie.py` (a) prüft die Fallunterscheidung über alle Dreiräume $u$ von $\mathbb F_2^6$, $\mathbb F_2^7$ und $\mathbb F_3^6$. Beide Zweige im Fall „Schnitt zwei“ kommen vor, (3) ist also dort wirklich nötig.
- **P2 (§4, (3)).** Der Satz „jeweils mit der zu $B_v$ gehörigen Richtung gerechnet“ ist irreführend. Die Masse $F$ einer Nebenklasse hängt von keiner Richtung ab. Nichtnegativ sind alle Nebenklassen von $T$, sobald **ein** gezähltes $v$ in $T$ liegt. Vorschlag: „Da $v\subset T$, ist jede Nebenklasse von $T$ Vereinigung von $v$-Geraden, also $F\ge0$ darauf.“
- **P3 (§1, „hinreichend großes $q$“).** Die Exponentenbuchhaltung in `exponenten.py` Teil A zeigt: Der Beweis trägt für jedes $L=q^\varepsilon$ mit $\varepsilon<1/260$. Bindend ist der Schluss $q^2/L^{121}\gg L^9q^{3/2}$. Mit den expliziten Konstanten des Texts (Teil B) gelten alle Ungleichungen bei $L=q^{1/300}$ erst ab $\log_2q>6225$, bei $L=q^{1/1000}$ ab $\log_2q>1122$. Das ist kein Fehler, gehört aber neben den Satz. Auch Z7 (Nr. 96) ist nur qualitativ. Für endliche $q$ folgt aus beiden nichts.
- **P4 (Notation).** In §6 von RANG8 ist $Z$ die Kollisionszahl der Teilmenge. In AUSREISSER §1 ist $N$ die Paarzahl mit Vielfachheit. Beide schätzen $m$ von oben ab. Die Bezeichnungen sollten im Register auseinandergehalten werden.

## 2. Ausreißer (AUSREISSER)

### Nachgerechnet

- **§1.** Es gelten $E_v^-\in\{0,1\}$, $\sum E_v^-\le u$ (je Paar trifft ein Ausreißer genau eine Nebenklasse), $\sum E_v^+\le\delta$ und $T_v=A\sum G_v^2\le A((q-1)\delta+u)$. Mit $\theta\ge1/q$ gilt $u\le qR/L^{20}$ und $T_v\le2Lq^3R^2$. Die Summe $\sum NX\le2Lq^5R^2$ braucht $\binom{n}{2}\le q^2$. Die Kappung $X'=\min(X,4L^2R^2)$ ist richtig: Aus $|\widehat E^+|\le LR$ und $|\widehat F|>2LR$ folgt $X<4|\widehat E^-|^2$. Der Verlust ist $4kAu\le4q^5R^2/L^{20}$. Die Klassenform $Y'\le4Y_v^-$ bei $Y_v^+<Y'/4$ folgt aus der Dreiecksungleichung im $\mathbb C^{q-1}$. Im Ansatz von §3 mit $E_v^+$ gilt $Y^++\mu^2=q\sum(h^+)^2$. Daraus folgt $F(B_v)\ge\beta R-R/q$, weil $B_v/v$ genau $R/q$ Geraden hat. Der Ersatz von (4) mit $X'$ ist richtig. Gerade hier ersetzt die Kappung das ungültige $X\le\delta^2$ (Z-T robust §3.3).
- **§2, (3R).** Die Projektion $M_i$ längs Spalte $i$ hat Masse $A+\delta$, dominiert $1_{W_0}$ und trifft jede Gerade der Richtungen $c_j-c_i$. Das Urbild einer solchen Geraden ist genau eine Paarebenenklasse. Daher ist $(M_i-1/q)\ge0$ auf allen Nebenklassen von $T$, sobald eine Richtung der Gruppe $i$ in $T$ liegt, und die Summe ist $\delta$. Die Hilfsrechnung mit dem Zählmaß von $W_0$ gibt $O(L^{30})$ je Gruppe und $O(qL^{30})$ insgesamt. Der Faktor $q$ ist harmlos, wie der Text sagt, denn $L^{151}=o(q)$.
- **§3.** Lochabsorption: Eine leere $v$-Gerade $y+v$ außerhalb $B_v$ liegt genau dann in $B_v+w$, wenn $w\notin U_v$ und $w$ modulo $U_v$ auf der Geraden $\langle y-x_v\rangle$ liegt. Die Auswahl von $S$ in beiden Fällen ist richtig. Im zweiten Fall bleibt $|S|\ge q\theta^{d-1}=q^{1/d}$, und $K\not\subset U_v$ folgt aus $\binom{|S|}2>16L$. Die hinreichenden Tests für beide Bedingungen sind richtig, ebenso die Mittelung über eine affine Basis mit Anteil $1/(d+1)$. Dasselbe gilt für den Fall $K\subset A_1$ mit $P=K+\langle c_j-x_0\rangle$, $\dim P=\dim K+3\ge d-3$ für $d\le7$, $A_2\ne A_1$ und $\dim(U_v\cap A_2)\ge d-4$. Der Verlust $u\theta$, Markov und die Schranke $\theta=o(1)$ für Fehlschläge stimmen. Die Exponenten von §5 bleiben gleich, bindend ist wieder $1/260$.
- **Reduktion (R).** Die Wahl $L=\min(q^{1/300},(R/(u\theta))^{1/20})$ ist richtig. Nötig ist im Exponenten nur „größer als 14“, gegen $\beta\sim L^{-14}$.

### Präzisierungen

- **P5 (Geltungsbereich).** Die Ausreißerfassung setzt alle $n$ Spalten auf Höhe eins. Der lange Fall aus RANG8 §1 mit einer Spalte $(0,e)\in H$ ist nicht erfasst. Das ist vermutlich direkt reparierbar. Man gruppiert in (3R) nach dem Endpunkt auf Höhe eins und wählt $x,c$ in §3 nur unter den Spalten auf Höhe eins. Ausgeführt habe ich das nicht.
- **P6 (Konstante).** „$u\gg R/\theta$“ hat eine nicht explizite Konstante. Man kann die Rechnung bei festem $L=C$ statt $L\to\infty$ führen. Dann braucht der Verlustschritt nur $4u\theta/(\beta R)\le1/2$, also $u\le\beta R/(8\theta)$. Dabei ist $\beta$ die Ausreißerversion von $2^{-47}L^{-14}$, mit $\eta$-Faktoren. Daraus folgt $c(C)\lesssim2^{-50}C^{-14}$ (Überschlag, nicht ausgeführt). In der ersten Zeile ($\theta=d/(aq)$) ist das $u\ge c(C)\,(a/d)\,A/q$, KV-L verlangt $7C\cdot A/q$. Für kleine $C$ deckt Nr. 130 bereits mehr ab. Die Fassung ist daher eine qualitative Ergänzung zu Nr. 128–130 (Rang 7 für jedes $C_0$, aber winzige Ausreißerschwelle). Ein Schritt zu KV-L ist sie nicht.
- **P7 (Zirkularität, nur scheinbar).** In Rang 7 nutzt §1 die Zählschranke aus RANG8 §6 mit $k\ge q^2/(4L)$, und diese Schranke stammt selbst aus (R). Das ist zulässig, weil alles unter (R) läuft. Ein Halbsatz dazu würde helfen.

## 3. Prüfer

`scripts/fernziel/zt_gegenlese_opus/run_all.sh` ruft vier Skripte auf, Python 3.13 mit numpy 2.5. Die Läufe dauerten 15,7 s und 15,5 s auf einem Thread (Intel Xeon 2,3 GHz), die Ausgaben sind bytegleich. Keine Einzelrechnung über eine Minute.

| Skript | prüft | Ergebnis |
|---|---|---|
| `exponenten.py` | Teil A: alle 13 Bedingungen $L^a=o(q^b)$ beider Texte exakt. Teil B: Kette mit den Konstanten des Texts | bindend $1/260$; Schwelle $\log_2q>6225$ bei $1/300$ |
| `momente.py` | viertes zentrales Moment: (a) alle Färbungen für $q\le5$, $s\le7$; (b) alle $q^7$ Formen über der Momentkurve in $\mathbb F_5^7$, $\mathbb F_7^7$, $\mathbb F_{11}^7$ (19 487 171 Formen; bis zu acht Punkte affin unabhängig); (c) Formel$/q^2$ für $s=q+2$ | Formel exakt in allen Fällen, auch Mittel und Varianz; Grenzwert $3/4$ |
| `geometrie.py` | (a) dualer Schlussschritt über alle Dreiräume ($\mathbb F_2^6$: 1395, $\mathbb F_2^7$: 11 811, $\mathbb F_3^6$: 33 880); (b) zweiter Durchgang mit $K\subset A_1$ über alle $U$ der Kodimension drei; (c) Lochabsorption (8430) und Geradenereignis (1614), Stichproben | keine Ausnahme; Schnitt null ohne Mitglieder |
| `identitaeten.py` | fünf zulässige Instanzen mit und ohne Ausreißer ($p=3,5$; $d=4,5$; $n=q+1,q+2$): Parseval, $E^\pm$, $T_v$, $\sum NX$, Kappung, Klassenidentität, Projektion $M_i$, Nichtnegativität auf Nebenklassen von $T$, $E_w^+\ge F(B+w)\ge F(B)-\#$Löcher; Hilfsrechnung an 678 Zufallsfällen | alles hält. Kappung 1085-mal aktiv (dünne Instanz). $F(B+w)<F(B)$ kommt nur mit Ausreißern vor (63, 28, 73, 166 Fälle), bei $u=0$ nie |

```bash
scripts/fernziel/zt_gegenlese_opus/run_all.sh | sha256sum
# fd4deee9dfa2bee0925367507f672f359894c45abd2b5c86cb7aedbeed0f3fad  -
```

Die Prüfer kontrollieren Einzelschritte und Grenzfälle in kleinen Dimensionen. Die asymptotischen Aussagen beruhen auf der Handlesung in §§1–2.

## 4. Was sich ergibt (Vermutungen, keine Beweise)

**V1. Robuster Übergang: Das Verlustschema hat eine harte Decke, der Ausweg ist vermutlich die Mittelung über Paare.** Jeder $v$-Strang trägt einen Überschuss von höchstens $q-1$. Also gilt $F(B_v)\le(1-1/q)R$ für jedes Flat der Kodimension drei. In §3 ist $c$ fest und $x$ gleichverteilt auf $S$, $|S|\le q+2$. Dann hat jede Gerade, die von einem $x-c$ getroffen wird, mindestens die Wahrscheinlichkeit $1/|S|$, also $\theta\ge1/(q+2)$. Die Bedingung $u\theta\le F(B_v)/4$ kann daher nie über $u\approx A/(4q)$ hinausreichen, gleich wie gut $\beta$ ist. KV-L mit $7C_0$ liegt für jedes $C_0\ge1/28$ jenseits dieser Decke, und darunter greift schon Nr. 130. **Vermutung:** Wählt man $w=x-c$ mit **beiden** Endpunkten zufällig, so kostet ein Loch in der Nebenklasse $\bar y$ nur den Anteil $\pi(\bar y)$ der Paare mit $x-c\in U_v+\langle y\rangle$. Jede Gerade durch null in $H/U_v$ trägt höchstens $R$ Löcher. Damit wäre $u\le C_1A/q$ für jedes feste $C_1$ ausgeschlossen, sobald für die Mitglieder ein **Streuungslemma** gilt: Keine $C_1q$ Geraden durch null in $H/U_v$ tragen zusammen einen Paaranteil $\ge\beta/8$. Dann folgte KV-L periodisch-linear in Rang 7 und, unter der Punktbedingung, in Rang 8. Die naheliegende Konzentration ist eine Involution wie $t\mapsto-t$ auf der Momentkurve. Sie legt aber $\gg L$ Paare in $U_v$ selbst und ist durch $|D\cap U_v|\le16L$ schon ausgeschlossen. Für die Momentkurve spricht Bézout für die übrigen Fälle: Zwei Formen ohne gemeinsamen inneren Faktor haben höchstens $d^2$ Kollisionen. *Test:* Für $q\le13$, $d=6$ und Momentkurve sowie Zufallslagen alle $U$ der Kodimension drei mit $\le16$ Paaren in $U$ durchgehen und die größte Paarmasse auf $C_1q$ Geraden von $H/U$ messen.

**V2. Voller Rang ist der Fall beliebiger $T$ in linearer Hülle, und dort fehlt eine Energie-, keine Zählaussage.** Ein nicht periodisches $T$ in $\Lambda^{-1}(H)$ ist der periodische Fall mit $\Lambda=\mathrm{id}$, also $d=q$. Eine Abkürzung über die projizierte Dichte $\Lambda_*1_T/q^{n-r}\in[0,1]$ trägt nicht. Die Untergrenze $\sum X\ge q^5R^2/2$ braucht 0/1-Werte ($F^2=(1-2/q)1_W+q^{-2}$). Die gleichverteilte Dichte $1/q$ erfüllt alle Nebenklassenbedingungen mit $\delta=0$. Im vollen Rang scheitert (1) als Widerspruch, denn schon $(q+1)!/2$ Formen haben genau eine Kollision. **Vermutung:** Das fehlende Glied ist die Aussage „Klassen mit $m\le4L$ und $Y<qR^2/(256L)$ tragen höchstens $q^5R^2/8$“. Sie folgt nicht aus Hyperebenendaten allein; dafür spricht die Zufallsgrenze Nr. 64, Skizze ab Rang 8. Die einzigen Stellen, an denen Codex mehr als Fourierdaten nutzt, sind das Zählmaß $1_W$ in (3) und die gemeinsame Realisierung der Paarebenen in (3R). Ein Beweis im vollen Rang muss vermutlich einen dieser beiden Hebel schon in §2 einsetzen, nicht erst in §4. *Test:* An den Lagen Nr. 73 und Nr. 84 in Rang 8 messen, wie viel Energie eines Modell-$W$, etwa eines Zylinders nach Nr. 68, auf Klassen unter der Schwelle liegt.

**V3. Nichtlineare Hüllen: Zuerst bricht vermutlich die Schnittkappe, nicht Fourier.** Drei Schritte sind linear: $T_v$-Parseval auf $H/v$, die Schnittkappe $R/q$ verschiedener Flats der Kodimension drei in der Hilfsrechnung und die Projektion längs einer Spalte. Für abelsche Gruppenhüllen mit nicht primem Exponenten, etwa der Familie $\mathbb Z/2^k$ (die $\mathbb Z/4$-Hülle ist nach Nr. 61 nicht erfasst), gibt es Charaktere und Projektionen weiter. Zwei Untergruppen vom Index $q^3$ können sich dort aber im Index $2q^3$ schneiden. Die Kappe wird $R/2$ statt $R/q$, und die Bedingung $b_0\ll\beta^3a_0/L$ der Hilfsrechnung fällt. **Vermutung:** Dort ist (3) der erste brechende Schritt. Er ließe sich nur mit Flats über dem kleinsten Primteiler und entsprechend kleinerem Gewinn retten. Für Hüllen ohne Gruppenstruktur fehlt schon $T_v$. Dort braucht man einen Stabilitätssatz, der die Hülle auf den relevanten Paarflächen linear macht, bevor Codex' Argument greift. *Test:* bei $q=4$ das kleinste $s$ für die $\mathbb Z/4$-Hülle mit den Werkzeugen von Nr. 66 und Nr. 71b bestimmen und mit $10\le s_{\min}(\mathbb F_4)\le24$ vergleichen.

## 5. Nicht geprüft

Ob in Rang 8 die Zählbedingung für andere Lagen als die Punktbedingung gilt, habe ich nicht untersucht. Die Fassung des Ausreißersatzes mit festem $L$ (P6) und die Reparatur P5 sind nicht ausgeführt. V1–V3 sind Vermutungen, keine Belege.
