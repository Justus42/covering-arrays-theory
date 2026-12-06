# R1-ELEGANZ und R1-REICHWEITE

06.12.2026 · Entwickler ChatGPT · Gegenlese Claude ausstehend.
Alle neuen Formulierungen, Varianten und das ausgeschriebene Korollar: C.
Keine Statusänderung, kein Neuheitsurteil, keine Repository-Änderung.

## 1. Quellen und Abgrenzung

CA-Repo `Justus42/covering-arrays-theory`, main (abgefragter Kopf
`6b91b9dafc53db28e8a0a22e3767202821c6e80b`). Gelesen: beide Aufträge,
`R1_KOPPLUNG_SUPERLINEAR.md` §§2–4, 6.1, 7.1–7.2,
`R1_EXPONENT_32_CHATGPT.md` §5, dessen Claude-Gegenlese,
`K4_LEAN_ABNAHME_CLAUDE.md`, `FERNZIEL.md` und die einschlägigen Regeln.
Lean-Repo `Justus42/open-conjecture-targets`, main (abgefragter Kopf
`2322e30bc0bff2ca25978b4a00d52251d3aac4ea`), Pfad
`ziele/can-464/lean/Can464/`: Aussagen und Beweisstellen in
`K3CouplingParity.lean`, `K3CouplingChain.lean`, `K3FinTriangle.lean`,
`K3FinChain.lean`, `K4Row.lean`, `K4Chain.lean` eingesehen.
Die Lesezugriffe liefen über main; keine atomare Snapshot-Garantie.
Kein erneuter Lean-Build und keine eigene Axiomabnahme.

Bestehende Ergebnisse laut Tafel und Abnahme: (4.1), (W), Budgets,
(M7), K4-fin sind A; die Grenzwertkonstante ist B. Die neue Prosa
bleibt C. Zieltafel: R1 Untergrenze K4 und Zusatzdiagonale R2/R3.

## 2. Schrittliste und Lean-Zuordnung

Der vollständige Beweis steht in `../manuskript/R1_K4_BEWEIS.tex`.
Im Folgenden sind alle Lean-Namen relativ zum Namespace `Can464`.

| Schritt | Inhalt | Lean-Deckung |
|---|---|---|
| 1 | Indizierte Zeilen, d=N-q³≥0; Überschüsse, Marginalen, H zählt Tripelübereinstimmungen mit Multiplizität. | `K3Coupling.rowTripleIdentity`, `K3Fin.excessD_nonneg`, `triple_nonneg`, `pair_nonneg`, `triple_le_pair`, `pair_le_col`, `triple_le_col` |
| 2 | Symbolschnitte als Paarüberdeckungen; äußere Parität und summierte Ungleichung für ungerade Blöcke; 4T≥q−1/q−2D. | `K3Coupling.cut_cover`, `cut_excess`, `outer_point`, `outer_le`, `odd_indicator_le`, `odd_le`, `parityLemma`, `cut_bound` |
| 3 | Summe über q−1 fremde Symbole: H+S/2≥A_q. d=0 ausgeschlossen. | `K3Coupling.couplingBound`, `K4.coupling_row`; d>0 folgt direkt aus (4.1), anders als in `K4.d_pos` |
| 4 | H=H_s+H_l; 9H_s³≤2P³R aus (W). | `K3Fin.splitIdentity`, `trace_cube_sq_le`, `weightedTriangle`, `smallBound` (Stufe B) |
| 5 | 3H_l≤S h: Gegenkanten-Injektion. | `K3Fin.card_triangles_through_le`, `rowLargeBound_row`; `K4.rowLargeBound : RowLargeBound` |
| 6 | Vier Zeilenmittelbudgets S₀,R₀,P₀,h₀. | `K3Fin.budgets : Budgets` |
| 7 | Nichtnegative affine Scores u,v; u+v≥1 je Zeile, 1≤a+g nach Mittelung. | `K4.row_core`, `row_score`, `average` (rationale Majoranten) |
| 8 | b=2q/3; 9d²≤q³ und q≥101 führen zu a≤9/20, g≤53/100. | `K4.d_le_q2`, `aQ_ge`, `budgetS_le101`, `budgetR_le101`, `budgetB_le101`, `budgetC_le101`, `a_bound`, `g_bound`, `k4FinBound : K4FinBound` |
| 9 | Normierte Budgets und beschränkte Teilfolge; K4. | Keine Lean-Deckung für den Grenzwert; Prosa auf Basis der vorigen Aussagen. |
| 10 | Symbolschnitte für beliebiges t≥3; Korollar. | `K4FinBound` pro Faser; Lift nicht formalisiert. |

Abweichungen vom Lean-Weg: Lean benutzt in `K4.d_pos` tatsächlich
`k3FinBound` mit b=1, ε=1/4, Y=0. Die neue Prosa benutzt stattdessen
(4.1) und verschwindende Überschüsse bei d=0. Damit ist der Prosa-Weg
frei von K1–K3 als Resultaten und von Markov; dies ist keine Behauptung
über den transitiven Import- oder Beweisgraphen des vorhandenen Lean-Codes.
`row_core` arbeitet wurzelfrei über ℚ mit α,γ und x³≤u⁴, y≤v²;
wir schreiben dieselbe Separation über ℝ mit den exakten Wurzeln a,g.
Für α≥a, γ≥g liefert Monotonie dieselben affinen Scores mit Majoranten.
Insbesondere gilt die Lean-Fassung mit α=9/20, γ=53/100.

## 3. Eleganzfragen

### (a) Ja: ungewichtete Schwellenzählung statt (W)

C. (W) lässt sich ohne gewichtetes Hölder-Argument aus einer gewöhnlichen
Dreieckszählung gewinnen, sogar mit derselben Konstante. Für eine Zeile
seien w_e=min(δ_e,b), u_J=min(m_J,b) und R die Zahl positiver m_J.
Für x>0 sei E(x)=#{e:w_e≥x}, L(x)=#{J:u_J≥x}. Alle gezählten J sind
Dreiecke im Graphen mit E(x) Kanten. Für seine Adjazenzmatrix M gilt
6·#Dreiecke=Σ_ijl M_ij M_jl M_li ≤ (Σ_ij M_ij²)^(3/2)=(2E(x))^(3/2),
mit zweimal Cauchy–Schwarz wie im Manuskript.
Außerdem L(x)≤R. Aus L(x)^(2/3)≤2E(x)/6^(2/3) und
L(x)^(1/3)≤R^(1/3) folgt

    L(x) ≤ (2/9)^(1/3) E(x) R^(1/3).

Summiere über die Schwellenintervalle (oder integriere von 0 bis b).
Da ∫L=Σ_J u_J=H_s und ∫E=Σ_e w_e=P, folgt genau (W).
R=0 ist trivial. Die Alternative ist eine Prosa-Variante (C), nicht
als eigener Lean-Beweis vorhanden; `K3Fin.triangleCount` deckt die
ungewichtete Eingabe. Das Manuskript nutzt den ebenfalls elementaren,
kürzeren direkten Cauchy–Schwarz/Hölder-Weg aus `weightedTriangle`.

Die bloße Ersetzung durch H_s≤bR reicht bei der vorgesehenen Schwelle
b~q nicht: das mittlere Budget ist O(qd), während A~q² ist. Erst bei
linearer Überschussordnung wird dieses Budget klein. Die obige
Interpolation behält dagegen P R^(1/3) und damit den Exponenten 3/2.

### (b) Ja: q₀=81 bei unveränderter Konstante 1/3

C. Behalte b=2q/3 und (M11): 1≤a+g mit

    a⁴=2P₀³R₀/(9A³),  g²=S₀(h₀+3/2)/(3A).

Unter 9d²≤q³ und q≥81 gilt d/q²≤1/27. Mit n=81, D_n=(1+2/n)(1+1/n)
setzen wir die folgenden rationalen Majoranten bzw. Minorante:

    A_n=(1-1/n)(1-1/n²)/4,
    s_n=(1+2/n)(1+1/27), r_n=D_n/3,
    p_n=5D_n/6, t_n=5D_n/4.

Direkt aus N≥q³ folgen A≥A_n q², S₀≤s_n d, R₀≤r_n d,
P₀≤p_n d, h₀≤t_n d/q. Folglich

    a⁴ ≤ 2 p_n³ r_n/(729 A_n³)
       = 1945791161/47775744000 < (9/20)⁴,
    g² ≤ (s_n/A_n)(1/54+t_n/27)
       = 1712207/5977800 < (54/100)².

Beide Vergleiche gelten durch Kreuzmultiplikation positiver Nenner.
Damit 1≤a+g<9/20+54/100=99/100, ein Widerspruch. Also gilt die
identische Ungleichung 9d²>q³ schon für jedes ungerade q≥81.
Keine Behauptung, 81 sei minimal. Kein neuer Lean-Build; die vorhandene
Aussage K4FinBound hat weiterhin q≥101. Empfehlung: Manuskript zunächst
bei der formalisierten Schwelle 101 belassen; 81 separat gegenlesen.

### (c) Ja: summierte Parität ohne inneren Paarfehler E

C. Sei X die Transversale von q+2 Punkten, o die Zahl ungerader
Blockschnittzahlen, T=Σ_B binom(|B∩X|,3), D der Gradüberschuss auf X.
Für jedes p außerhalb X gilt

    1 ≤ #{ungerade Blöcke durch p}+Σ_{x∈X}(λ(p,x)-1),

weil sonst Σ_{B∋p}|B∩X|=|X| ungerade wäre, obwohl alle Summanden
gerade wären. Summieren ergibt q²−1≤qo+qD: ein ungerader Block hat
höchstens q äußere Punkte; die gesamte Paarüberschussmasse von X
nach außen ist höchstens qD. Die elementare Ungleichung

    1_{h ungerade} ≤ 4 binom(h,3)+2h−h²

für h≥0 (Gleichheit bei 0,1,2,3; für h≥4 direkt) ergibt nach Summation
o≤4T+D, da Σh=|X|(q+1)+D und Σh(h−1)≥|X|(|X|−1).
Kombination liefert 4T≥q−1/q−2D. Die explizite innere Fehlerkorrektur
E ist für (4.1) entbehrlich; Lean benutzt bereits genau diese
abgeschwächte Form in `outer_le`, `odd_le` und `parityLemma`.

## 4. Reichweite (Prüfpunkte 1–5)

1. C. Für t≥3, k≥q+t−1 und beliebiges CA(N;t,k,q) streiche zunächst
   Spalten auf k'=q+t−1. Fixiere t−3 Spalten. Für jedes Symbolwort z
   auf diesen Spalten ist die Faser auf den übrigen q+2 Spalten ein
   CA(N_z;3,q+2,q): jedes vorgegebene Tripel zusammen mit z ist ein
   vorgegebenes t-Tupel. Alle Zeilenindizes liegen in genau einer
   Faser, auch bei Wiederholungen. Bei t=3 ist das leere Wort die
   einzige Faser. Summation liefert exakt

       Δ(t,k,q) ≥ q^(t−3) Δ(3,q+2,q) > q^(t−3/2)/3

   für ungerades q≥101. Die erste Ungleichung ist schon B laut
   `FERNZIEL.md` §3; die ausgeschriebene K4-Folgerung ist C.
   Insbesondere gilt auch für variable t,k im angegebenen Bereich
   Δ(t,k,q)/q^(t−3/2) ≥ Δ(3,q+2,q)/q^(3/2).

2. C. Keine OA-Existenzgrenze ist Voraussetzung. Präzisierung zum
   Auftrag: Auf genau dieser Diagonale ist OA-Nichtexistenz für alle
   ungeraden q≥3 bereits aus (4.1) bei d=0 und demselben Symbolschnitttyp
   ableitbar (Quelle: R1_KOPPLUNG §4, K3Coupling.couplingBound).
   Die Aussage „nur teilweise bekannt“ betrifft daher nicht die
   hier benötigte Nichtexistenz. FERNZIEL §2/R3 nennt Bush (1952) für
   t≥q; die Originalfassung ist hier ungelesen. FERNZIEL §6 nennt
   Ball (2012) für Primzahlen (Original ungelesen); eine lineare
   MDS-Aussage darf nicht ungeprüft auf nichtlineare OA übertragen
   werden. Keine Berufung auf die allgemeine MDS-Vermutung und keine
   weitere externe Existenzgrenze im Manuskript.

3. C. Nicht erreicht: R4 mit k=q+2,t≥4 hat nach dem Schnitt nur
   q+5−t≤q+1 Restspalten; R2 mit t=q−1 hat für q≥5 nur 6.
   Insbesondere gibt es für q als Primzahlpotenz OA(q³;3,q+1,q):
   alle quadratischen Polynome über F_q, Auswertungen an allen q
   Punkten und der Leitkoeffizient als Unendlich-Koordinate.
   Drei endliche Werte oder zwei Werte plus Leitkoeffizient bestimmen
   das Polynom eindeutig (Vandermonde). Spaltenstreichen erhält OA.
   Also kann hier eine positive Faser-Untergrenze nicht universell
   aus Stärke 3 folgen. Für beliebige zusammengesetzte q wird keine
   OA-Existenz behauptet; für q=3 liegt R2 unter Stärke 3.

4. C. Keine bessere Übertragung gesucht. Mittelung über verschiedene
   Schnittspalten allein wiederholt dieselbe exakte Summe N−q^t;
   für eine Verbesserung müsste man zusätzliche Kopplungsinformation
   zwischen den Fasern verwenden. Keine Unmöglichkeitsaussage.

5. C. Vorschlag nach Gegenlese: Zusatzdiagonale in FERNZIEL §3 von
   Ordnung q^(t−8/5) auf Ω(q^(t−3/2)) umstellen, mit endlicher
   Konstante 1/3 ab q=101. Keine Aussage Θ und kein Ersatz der R2/R4-
   Untergrenzen für k=q+2. Der optionale Lean-Lift wird empfohlen,
   falls das Korollar als Satz im Manuskript bleibt.

## 5. Zeugenfilter und Abschluss

K4 bleibt exakt c*=1/((2000/729)^(1/4)+√(5/3))≈0,3878997368;
K4-fin und Variante (b) haben beide c=1/3. Alle liegen unter 0,62,
auch unter dem genannten Oberzertifikat ≈0,61 bei q=10001 und dem
fraktionalen Wert 4. Das Zertifikat selbst wurde nicht neu berechnet.
Fusionen mit d=3q²+3q+1 bzw. nach zwei zulässigen Streichungen
mit d=3q²+3q−1 liegen oberhalb der Schranken. Die FERNZIEL-Tabellenwerte q=7,9,13,23,25
liegen sämtlich unter 81; die endlichen Aussagen greifen dort nicht.
Keine neue Tabellenrechnung, keine Konstruktion, keine Profilanalyse.

Satz und Korollar im englischen Manuskriptstil (amsart 10pt, Satzspiegel
14×22 cm wie im R3/R4-Entwurf) als TeX-Fragment, Lean-Namen in Kommentaren.
Lokaler Test mit minimalem amsart-Wrapper: 2 Seiten einschließlich
Grenzwert und Korollar. Kein Einbau in ein Gesamtmanuskript getestet.
Abbruch nach Beweis, Varianten (a)–(c) und Reichweite; keine weitere
Konstantenoptimierung. Gegenlese durch Claude erforderlich.
