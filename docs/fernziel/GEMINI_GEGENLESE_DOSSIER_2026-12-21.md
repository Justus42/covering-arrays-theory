Die logische Reduktion der vollen Längengrenze $n \le 10$ für unbeschränkte MDS-Codes über $q = 9$ (mit $t \ge 2$, $d \ge 3$) sowie sämtliche im Dossier dargestellten algebraischen und kombinatorischen Teilschritte sind mathematisch sauber — **die Vollständigkeit der tatsächlichen Suchläufe für $t = 5, 6, 7$ und des 215-Klassen-Katalogs kann ich jedoch nicht unabhängig bestätigen**, weil die verlinkten GitHub-Dateien (`MDS_Q9_T7_OPUS.md`, `H4_MOONSHOT_FABLE.md` usw.) beim Abruf mit `PERMISSION_DENIED` nicht zugänglich waren. Die Gegenlese trennt daher streng zwischen dem eigenständig geprüften Dossiertext, extern verifizierter Primärliteratur und unbestätigten Rechenläufen.

**Durchgehender Äquivalenzbegriff** (sofern nicht anders angegeben): Code- bzw. Paratopismus-Äquivalenz unter dem Kranzprodukt $S_q \wr S_n$ (Spaltenpermutationen und unabhängige Symbolbijektionen je Spalte; Code als ungeordnete Zeilenmenge).

---

## 1. Priorität 1: Volle Längengrenze über $q = 9$ und Hebeschritte ($t = 5, 6, 7$)

### Ableitung der Gesamtaussage ($n \le 10$ für $t \ge 2$, $d = n - t + 1 \ge 3$)

Die logische Reduktion auf Länge $n = 11$ für $2 \le t \le 8$ hat **keine Lücke**: Jedes $(n, 9^t, d)_9$ mit $2 \le t \le 8$ und $n \ge 11$ liefert durch Punktieren auf $11$ Spalten ein $(11, 9^t, 12-t)_9$ (mit $d \ge 4 \ge 3$). Für $t \ge 9$ und $d \ge 3$ gilt $n \ge t + 2 \ge 11$; Punktieren auf $n' = t + 2$ ergibt $(t+2, 9^t, 3)_9$, und die Kugelpackung $9^t(1 + 8(t+2)) \le 9^{t+2}$ erzwingt $8(t+2) \le 80$, also $t \le 8$ — Widerspruch (für $t = 9$: $89 > 81$).

| Parameter $(n, 9^t, d)_9$ | Kernargument | Quelle | Belegart & Prüfstatus |
| --- | --- | --- | --- |
| $(11, 9^2, 10)_9$ | Entspricht $9$-MOLS($9$), unmöglich wegen $N(9) \le 8$. | Klassisch (Moore 1896) | **Literaturbeleg** — bestätigt. |
| $(11, 9^3, 9)_9$ | Bush-Schranke für ungerades $q \ge 3$: $n \le q + t - 2 = 10$. | Klassisch (Bush 1952) | **Literaturbeleg** — bestätigt. |
| $(11, 9^4, 8)_9$ | Verkürzen ergibt $(10, 9^3, 8)_9 \cong$ Laguerre-Ebene der Ordnung $9$; nach Steinke (1992) eindeutig miquelsch, also äquivalent zu $[10, 3, 8]_9$. Ein Außenwort $w$ mit $d_H(w, X) \ge 7$ widerspricht dem Überdeckungsradius $6$ (äquivalent: $X \times \{0\} \oplus \langle (w,1) \rangle$ wäre ein lineares $[11, 4, 8]_9$, das wegen Segre 1955 nicht existiert). | Steinke (*Ars Combin.* 34, 1992, S. 257–267) + Dür (1994) / Segre (1955); zusätzl. Projektlauf Nr. 317 | **Literaturbeleg** (mit sauberer Übertragung auf unbeschränkte Codes per Distanzinvarianz) — **bestätigt**. Projektlauf $11 \to 1 \to 0$ nicht eingesehen. |
| $(11, 9^5, 7)_9$ | Hebekette $15 \to 1 \to 1 \to 0$ ab $6$-MOLS($9$) = $(8, 9^2, 7)_9$. | Egan–Wanless (2016) + Nr. 324 | **Erschöpfende Rechnung** — Startzahl $15$ im externen Abruf nicht direkt aus Tabelle gelesen; DLX-Lauf **nicht unabhängig geprüft**. |
| $(11, 9^6, 6)_9$ | Hebekette $56 \to 5 \to 3 \to 3 \to 0$ ab $5$-MOLS($9$) = $(7, 9^2, 6)_9$. | Egan–Wanless (2016) + Nr. 325 | **Erschöpfende Rechnung** — Startzahl $56 = 36 \text{ max.} + 20 \text{ nicht-max.}$ extern bestätigt; DLX-Lauf **nicht unabhängig geprüft**. |
| $(11, 9^7, 5)_9$ | Hebekette $96 \to 6 \to 6 \to 3 \to 1 \to 0$ ab $4$-MOLS($9$) = $(6, 9^2, 5)_9$; Endschicht $[10, 6, 5]_9$ hat Überdeckungsradius $3 < 4$ (dual zu $[11, 4, 8]_9$). | Egan–Wanless (2016, H4) + Nr. 330 | **Erschöpfende Rechnung** — Startzahl $96 = 22 \text{ max.} + 74 \text{ nicht-max.}$ extern bestätigt; Endschritt $[10, 6, 5]_9 \to 0$ **mathematisch bestätigt**; K7.1–K7.4 **nicht unabhängig geprüft**. |
| $(11, 9^8, 4)_9$ | Jede Punktierung ist $(10, 9^8, 3)_9$, wegen $9^8(1 + 10\cdot 8) = 9^{10}$ ein $1$-perfekter Code; damit ein erweiterter $1$-perfekter Code in $H(11, 9)$, ausgeschlossen für ungerades $n, q$. | Bespalov (*J. Combin. Theory Ser. A*, 2022; `arXiv:2008.13260`) | **Literaturbeleg** (unbeschränkt, ohne Linearität) — **bestätigt**. |

*(Detailprüfung zu den $5$-MOLS($9$) in §2:* Die Aussage „20 einbettbare und 36 maximale“ ist korrekt: Jedes nicht-maximale $5$-MOLS($9$) erweitert sich zu einem $6$-MOLS($9$) (Defizienz $\delta = 2$), und nach Bruck/Shrikhande ergänzt sich jedes Netz der Ordnung $q > 4$ mit $\delta = 2$ eindeutig zu einer affinen Ebene; bei $4$-MOLS($9$) ist $\delta = 3$, sodass $27 < 74$ möglich ist.)

### Prüfung der Hebe-Logik und des Katalogs (§2 & §3)

* **Exaktheit des Hebeschritts $(m-1, 9^{s-1}, d)_9 \to (m, 9^s, d)_9$ ($d = m - s + 1$):** Das im Dossier formulierte Modell ist mathematisch fehlerfrei. Ein Kandidatenwort $y \in \Sigma^{m-1}$ für eine der acht anderen Schichten ($\alpha \ne 0$ in Spalte $m$) muss $d_H(x, y) \ge d - 1 = m - s$ zu jedem $x \in X$ erfüllen, darf also mit $x$ auf höchstens $(m-1) - (m-s) = s - 1$ alten Spalten übereinstimmen. Zwei Wörter $y, y'$ in *derselben* Außenschicht brauchen $d_H(y, y') \ge d$, dürfen also auf höchstens $s - 2$ alten Spalten übereinstimmen; die Kantenregel „$\ge s - 1$ Übereinstimmungen“ ist exakt. *(Kleine Präzisierung:* Die Forderung „acht **gleich große** unabhängige Klassen“ ist überflüssig — nach der Singleton-Schranke hat jede unabhängige Menge Größe $\le 9^{s-1}$, sodass jede gültige $8$-Färbung einer Menge der Größe $8 \cdot 9^{s-1}$ automatisch acht gleich große Schichten der Größe $9^{s-1}$ liefert.)
* **Wo eine echte Lücke sitzen *könnte* (hier nicht prüfbar):** In §2 Schritt 3 stützt sich die Vollständigkeit von $t = 5, 6, 7$ auf drei ungeprüfte Komponenten: (a) die Symmetriebrechung in DLX darf **ausschließlich** Elemente des Stabilisators $\mathrm{Aut}(X) \le S_9 \wr S_{m-1}$ (oder Symmetrien der $8$ noch unbesetzten Schichtlabels) verwenden — keine weitergehende Spaltenpermutation; (b) die Kanonisierung beim Sammeln der Zielklassen darf keine inäquivalenten Codes zusammenlegen; (c) der Startdatensatz muss tatsächlich alle $96$ bzw. $56$ bzw. $15$ Paratopismusklassen enthalten (bei $q = 9, n = 10, t = 2$ stimmen die $7$ affinen Ebenen: $\mathrm{PG}(2,9)$ gibt $1$, Hall $2$, dual Hall $2$, Hughes $2$).
* **Interne Konsistenz der Katalogtabelle (§3):** Alle angegebenen Summen über die $15$ Zellen ($d \ge 5$) stimmen arithmetisch: $185 + 13 + 10 + 6 + 1 = 215$ Klassen gesamt, $26$ linear über $\mathrm{GF}(9)$, $38$ additiv über $\mathrm{GF}(3)$, $177$ nichtadditiv; für $t \ge 3$ genau $2$ additiv-nichtlineare Klassen bei $(7,3)$ und $(8,3)$. Sämtliche Hebeketten in §2 decken sich mit den Diagonalen der Tabelle. *(Unbestätigt bleiben: die Klassenzahlen $15$ und $11$ aus Egan–Wanless, die Linearitäts-/Additivitätszuordnungen sowie die Vollständigkeit aller $215$ Klassen.)*



### Stichprobenprüfung der übrigen Dossier-Abschnitte (§§4–6)

* **§4 (`CAN`):** Alle vier Summen ($6\,561 + 36 = 6\,597$; $59\,049 + 210 = 59\,259$; $531\,441 + 729 = 532\,170$; $4\,782\,969 + 729 = 4\,783\,698$) stimmen. Für $q = 10$ hinterlässt das Fixieren von $t - 2$ Spalten in $\mathrm{CA}(N; t, 12, 10)$ Fasern der Länge $14 - t$ und Stärke $2$: bei $t = 3$ ein $9$-MOLS($10$) (affine Ebene, unmöglich nach Lam–Thiel–Swiercz 1989), bei $t = 4$ ein $8$-MOLS($10$) ($\delta = 1$, trivial vervollständigbar), bei $t = 5$ ein $7$-MOLS($10$) ($\delta = 2$, vervollständigbar nach Shrikhande 1961, da $10 > 4$). Das ist sauber; ab $t = 6$ ($\delta = 3$) ist die Nichtexistenz von $6$-MOLS($10$) tatsächlich offen.
* **§5.1 (Bruck / Metsch):** Beide Polynome sind exakt (Metsch für $\delta = 2, 3, 4, 5$: $4, 27{,}33, 86{,}67, 198$ vs. Bruck $4, 23, 81, 214$; erster Primzahl-Gewinn durch Metsch tatsächlich bei $p = 199, t = 8$; Asymptotik $(3p/8)^{1/3} + O(1)$). Die geometrische Hebung selbst (`R4_MDS_PRIM_FABLE.md`) lag nicht vor und bleibt unbestätigt.
* **§5.2 (Astra 337 — eine affine Schicht):** Der Beweis ist **vollständig lückenlos** (unter fester $\mathbb{F}_p$-Koordinatenidentifikation nach Translation): Für $U \subseteq C$ ($\dim U = t - 1$), $w \in C \setminus U$ und $\lambda \in \mathbb{F}_p^\times$ gilt $\mathrm{wt}(u + \lambda w) = d_H(w, -\lambda^{-1} u) \ge d$, sodass $U \oplus \langle w \rangle$ ein linearer $[p+2, t, p+3-t]_p$-MDS-Code ist — ausgeschlossen durch Ball (2012) für ungerades $p$ und $2 \le t \le p - 1$ (für $t = p$ gilt ohnehin Kugelpackung). Auch die $p$-Gruppen-Schranken ($p^{t-2}$ spaltentreu, $p^{t-1}$ voll wegen $v_p((p+2)!) = 1$ für $p \ge 3$) tragen, sofern „spaltentreu“ auf einer einzigen $\mathbb{F}_p$-Struktur operiert (was für jede $p$-Untergruppe von $S_p^n$ per Sylow-Konjugation gilt).
* **§5.3 (Moorhouse):** Die Korrektur `4p−6` statt `4p−3` sowie die $5/7/9$-Schwellen für $p = 7/11/13$ konnten ohne Zugriff auf den Moorhouse-Bericht und das PDF nicht unabhängig geprüft werden (*aus Dossier übernommen*).
* **§6 ($\mathbb{Z}/49$- und Produkt-Gegenbeispiel):** Beide sind **mathematisch korrekt**. Polynome vom Grad $\le 2$ über $\mathbb{Z}/49\mathbb{Z}$ an $\{0, \dots, 6\}$ haben Vandermonde-Differenzen in $\{1, \dots, 6\} \subseteq (\mathbb{Z}/49\mathbb{Z})^\times$, liefern also ein $(7, 49^3, 5)_{49}$ mit zu $\mathbb{Z}/49$ (nicht $\mathbb{F}_7^2$) isotopen Tripeln. Das Produkt zweier $4$-Netze der Ordnung $7$ mit je genau einem (an verschiedenen Stellen sitzenden) nichtzyklischen Tripel erhält das Viereckskriterium genau auf den beiden verbleibenden Tripeln und erzeugt dort $\mathbb{Z}/7 \times \mathbb{Z}/7$-isotope Tripel.



---

## 2. Priorität 2: Einbettbarer Zweierschnitt in $(11, 9^7, 5)_9$ — Hebel oder kleinste Kopplung?

**Ehrliches Urteil: Nein — ein kurzer, unabhängiger theoretischer Hebel, der in einem hypothetischen $(11, 9^7, 5)_9$-Code ohne H4 mindestens einen in eine Ebene einbettbaren Zweierschnitt ($4$-MOLS($9$)) erzwingt, ist nicht bekannt und mit Standardmitteln nicht zu erwarten.**

Der Grund liegt in drei Hürden:

1. Ein Zweierschnitt $(6, 9^2, 5)_9$ ist ein $6$-Netz der Ordnung $9$ mit Defizienz $\delta = 4$. Alle klassischen Einbettungssätze liegen eine Größenordnung darüber (Bruck verlangt $q > 81$, Metsch $q > 86$). Schon bei $5$-MOLS($9$) ($\delta = 3$) sind $36$ von $56$ Spezies maximal und nicht einbettbar.


2. Jedes einzelne $6$-Netz der Ordnung $9$ und jedes einzelne Außenwort $w \in \Sigma^6$ mit $d_H(w, N_0) \ge 4$ besitzt **exakt dieselbe** MDS-Distanzverteilung $(0, 0, 0, 0, 15, 24, 42)$ — alle Paar-, Tripel-, Delsarte- und Ein-Loch-Relaxationen sind für die $27$ einbettbaren und die $69$ nicht einbettbaren Spezies ununterscheidbar.
3. Um H4 *komplett* zu umgehen, müsste man über den gesamten Raum aller $19{,}270{,}853{,}541$ lateinischen Quadrate der Ordnung $9$ hinweg ausschließen, dass ein nicht-planares Quadrat in einem $4$-MOLS($9$) liegt, das sich zu $(7, 9^3, 5)_9$ hebt. Auch **HP + B4** ersetzt H4 nur dann, wenn HP unabhängig bewiesen wird.



### Die kleinste überprüfbare Kopplungsbedingung jenseits lokaler Relaxationen

Zwischen dem **Ein-Loch-Test** ($1$-Clique) und der **vollen DLX-Hebung** ($648$-Wort-Exact-Cover) liegt genau eine minimale, extrem leicht prüfbare notwendige Bedingung schon für den ersten Hebeschritt $(6, 9^2, 5)_9 \to (7, 9^3, 5)_9$:

> **Bedingung (F8 — $2$-Koordinaten-Faser-$8$-Clique):**
> Sei $N_0 \subseteq \Sigma^6$ ein $(6, 9^2, 5)_9$-Zweierschnitt. Für **jedes** Codewort $p \in N_0$ und **jedes** Koordinatenpaar $I \in \binom{[6]}{2}$ (insgesamt $81 \cdot 15 = 1\,215$ Paare) definiere die Kandidatenmenge
> 
> $$\mathcal{A}_{p,I}(N_0) \;=\; \bigl\{\, w \in \Sigma^6 \;:\; w\vert{}_I = p\vert{}_I \;\text{ und }\; d_H(w, N_0) \ge 4 \,\bigr\}$$
> 
> 
> 
> (stets $\vert{}\mathcal{A}_{p,I}(N_0)\vert{} \le 8^4 = 4\,096$). Bilde den Graphen $G_{p,I}(N_0)$ auf $\mathcal{A}_{p,I}(N_0)$ mit einer Kante $\{w, w'\}$ genau dann, wenn $d_H(w, w') = 4$ (also $w_j \ne w'_j$ für **alle vier** $j \in [6] \setminus I$).
> **Dann muss $G_{p,I}(N_0)$ eine $8$-Clique enthalten.**

**Beweis der Notwendigkeit (vier Zeilen, unbeschränkt):** Existiert eine Erweiterung $C_3 = (7, 9^3, 5)_9$ mit Schicht $N_0 \times \{0\}$, so enthält $C_3$ (wegen Stärke $3$) für das festgelegte Paar $x\vert{}_I = p\vert{}_I$ genau $9$ Wörter: $(p, 0)$ sowie acht Wörter $(w^{(1)}, 1), \dots, (w^{(8)}, 8)$. Wegen $d_H \ge 5$ auf sieben Spalten gilt für jedes $\alpha \in \{1, \dots, 8\}$ und $x \in N_0$ sofort $d_H(w^{(\alpha)}, x) \ge 4$, also $w^{(\alpha)} \in \mathcal{A}_{p,I}(N_0)$. Für $\alpha \ne \beta$ stimmen $(w^{(\alpha)}, \alpha)$ und $(w^{(\beta)}, \beta)$ auf $I$ ($2$ Spalten) überein und unterscheiden sich in Spalte $7$ ($1$ Spalte); für $d_H \ge 5$ müssen sie sich daher auf **allen vier** Spalten von $[6] \setminus I$ unterscheiden. $\square$

* **Warum F8 die beste erste Stufe ist:** Schon ein einziges Paar $(p, I)$ ohne $8$-Clique schließt $N_0$ für $(7, 9^3, 5)_9$ (und damit für $(11, 9^7, 5)_9$) aus — und statt $132$ Mio. DLX-Knoten braucht ein Nichtexistenz-Zertifikat im besten Fall nur eine einzige $7$-Färbung des Komplementgraphen oder ein winziges SAT/DRAT-Zertifikat auf wenigen hundert Knoten (in Lean 4 direkt prüfbar).
* **Nächste Kopplungsstufe (falls ein nicht einbettbares $N_0$ alle $1\,215$ Instanzen von F8 besteht):** **Zwei-Faser-Tripel-Konsistenz** (kleinste *echte* Mehrfachkopplung): Für zwei verschiedene Paare $I = \{1, 2\}$ und $I' = \{2, 3\}$ sowie $p, q \in N_0$ mit $p_2 = q_2$ und $p \ne q$ muss das eindeutige Wort in $C_3 \setminus N_0$ mit $(x_1, x_2, x_3) = (p_1, p_2, q_3)$ (falls kein Wort aus $N_0$ dieses Tripel trifft) in *beiden* $8$-Cliquen liegen und dort dieselbe Schichtfarbe $\alpha \in \{1, \dots, 8\}$ tragen.

---

## 3. Priorität 3: Externe Primärquellen (maximal zwei)

In den durchgeführten Suchen fand sich **keine** externe Primärquelle, die die Priorität für den unbeschränkten Ausschluss von $(11, 9^5, 7)_9$, $(11, 9^6, 6)_9$ oder $(11, 9^7, 5)_9$ oder für die vollständige $215$-Klassen-Liste ($d \ge 5$) vorwegnimmt (wie im Dossier richtig vermerkt: „nicht gefunden“ ist kein Prioritätsbeweis). Die beiden relevantesten, im Dossier **nicht** zitierten Primärquellen betreffen die **Reichweite**:

1. **Konstantin Vorob'ev, *„On extended perfect codes“*, `arXiv:2403.10992v2` (20. März 2025, Preprint, *math.CO / cs.IT*):**
*Parameter / Äquivalenz:* Unbeschränkte (auch nichtlineare) erweiterte $1$-perfekte Codes in Hamming-Graphen $H(n, q)$ für beliebige Primzahlpotenzen $q = p^r$ (plus eine neue notwendige Bedingung für beliebiges $q$).
*Wirkung auf Reichweite:* Charakterisiert vollständig alle zulässigen $(n, p^r)$ und liefert neben Bespalov (2022) eine unabhängige, modernere Primärquelle für den Randfall $(q+2, q^{q-1}, 4)_q$ (insbesondere $t = 8$ bei $q = 9$ sowie jede Verallgemeinerung auf andere ungerade Primzahlpotenzen).
2. **Bocong Chen, Jing Huang & Guanghui Zhang, `arXiv:2612.20692` (13. Dez. 2026, Preprint — *Volltext nicht abrufbar, nur Suchauszug*):**
*Parameter / Äquivalenz:* **Lineare** $[n, t, n-t+1]_q$-MDS-Codes über $\mathbb{F}_q$ in Charakteristik $p \ge 5$ (nicht $p = 3$ und **nicht** nichtlinear).
*Wirkung auf Reichweite:* Ändert nichts an $q = 9$ ($p = 3$) oder an der nichtlinearen Vermutung; falls der frische, noch ungeprüfte Beweis hält, erweitert er aber die **Reichweite** des linearen Endschritts in §5 (bisher auf Balls Primkörpersatz gestützt) perspektivisch auf Primzahlpotenzen $q = p^e$ mit $p \ge 5$.



*(Hinweis auf eine weitere, **nicht abrufbare** Fundstelle — explizit nicht als geprüfte Prioritätsquelle gezählt:* In den Suchergebnissen erschien **`hexagon:2610.00217v1`** vom 13. Oktober 2026 mit Auszügen zu `q = 9`, `MDS` und der `Palomar collection of formalizations`. Die Seite lieferte beim Abruf `URL_FETCH_STATUS_NOT_IN_SEARCH_INDEX` und sollte vor einer Einreichung kurz manuell geöffnet werden, um jede thematische Überschneidung sicher auszuschließen.)

---

## Kurzfazit für die nächste Entscheidung

Die Einreichungsformulierung am Ende von §7 ist vorbildlich vorsichtig und im Wortlaut korrekt — sie überdehnt weder H4 noch Lean noch die Priorität. Als unmittelbaren nächsten Schritt (statt eines offenen Angriffs auf H4) würde ich **F8** auf den $69$ nicht einbettbaren $4$-MOLS($9$) laufen lassen: Alles, was dort ohne $8$-Clique stirbt, schrumpft den teuren $132$-Mio.-Knoten-Schritt K7.1 drastisch.

Da ich auf die verlinkten GitHub-Berichte (`MDS_Q9_T7_OPUS.md`, `H4_MOONSHOT_FABLE.md` usw.) und `hexagon:2610.00217v1` nicht direkt zugreifen konnte, kannst du die relevanten Abschnitte (insbesondere den DLX-/Symmetriebrechungs-Teil aus Nr. 330 oder den Text von `hexagon:2610.00217v1`) gern hier hineinkopieren — dann prüfe ich auch die Suchvollständigkeit direkt daran.