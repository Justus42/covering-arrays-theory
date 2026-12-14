# Übergabe Prüfer-/Orchestrator-Chat, 06.12.2026 abends

Für das nächste Claude-Fenster. Diese Datei ersetzt [`UEBERGABE_OPUS_CHAT_2026-12-03.md`](UEBERGABE_OPUS_CHAT_2026-12-03.md) als Einstieg. Seit dem 03.12. hat sich der Schwerpunkt ganz auf das **Fernziel Δ** verlagert, also auf die Theorie. Einreichungen bei ca-tools ruhen.

Stand: `covering-arrays-theory` main `905bf7a` (nach #201/#202), `open-conjecture-targets` main `eb7031d` (nach #68).

---

## 0. Leseanweisung (in dieser Reihenfolge)

Pflicht, bevor du irgendetwas tust:

1. **Diese Datei ganz.**
2. [`docs/fernziel/FERNZIEL.md`](fernziel/FERNZIEL.md): die Anzeigetafel, der Kern des Projekts. Lies §1–§3 ganz. Jede Zeile hat Aussage, Belegart und Quelle.
3. [`AGENTS.md`](../AGENTS.md), [`RULES.md`](../RULES.md), [`STATUS.md`](../STATUS.md): Arbeitsregeln, Gates, HANDOVER-Form.

Mathematik, um die Stränge zu verstehen (je Strang die Hauptquelle, dann die Gegenlese):

4. **R1** (stärkster Strang):
   - [`R1_CKRS_UNGERADE_SEKANTEN.md`](fernziel/R1_CKRS_UNGERADE_SEKANTEN.md): `Ω(q)`, Einstieg in die Geometrie.
   - [`R1_KOPPLUNG_SUPERLINEAR.md`](fernziel/R1_KOPPLUNG_SUPERLINEAR.md) §§2, 4, 6, 7: Paritätslemma, Kopplung (4.1), Budgets, K1–K3.
   - [`R1_EXPONENT_32_CHATGPT.md`](fernziel/R1_EXPONENT_32_CHATGPT.md) §1.1 und §5: Satz K4. Dazu [`R1_EXPONENT_32_GEGENLESE_CLAUDE.md`](fernziel/R1_EXPONENT_32_GEGENLESE_CLAUDE.md).
   - [`R1_GEGENLESE_K_CLAUDE.md`](fernziel/R1_GEGENLESE_K_CLAUDE.md) §2, §4 und [`R1_LOKALE_PARITAET_GRENZE.md`](fernziel/R1_LOKALE_PARITAET_GRENZE.md): die Methodendecke `3/2`.
5. **R3/R4 und die Rang-Konstruktion:**
   - [`R3_DIAGONALE.md`](fernziel/R3_DIAGONALE.md) (D1–D13): Symbolschnitt, `γ(q)`, B2 bei großem `t`.
   - [`R3_OBEN.md`](fernziel/R3_OBEN.md) (O4–O6) und [`R3_RANG_ALLGEMEIN.md`](fernziel/R3_RANG_ALLGEMEIN.md) (RA1–RA5): die Rang-Konstruktion.
   - [`K3D_KOPPLUNG.md`](fernziel/K3D_KOPPLUNG.md): Konstante `121/120`.
   - [`UEBERGANG_TQ.md`](fernziel/UEBERGANG_TQ.md) §1, §6: warum `t = q` offen bleibt. Negativbefund, Linie geschlossen.
6. **R2:**
   - [`R2_R3_KOPPLUNG.md`](fernziel/R2_R3_KOPPLUNG.md): R2-K.
   - [`R2_UNTEN.md`](fernziel/R2_UNTEN.md) und [`R2_LOCH_FABLE_GEGENLESE_CLAUDE.md`](fernziel/R2_LOCH_FABLE_GEGENLESE_CLAUDE.md): die Grenze des Paritätswegs.
   - [`IDEEN_FABLE.md`](fernziel/IDEEN_FABLE.md) RL/RG plus [Gegenlese](fernziel/IDEEN_FABLE_GEGENLESE_CLAUDE.md): Labels und Klassenschranke.
7. **Einordnung:**
   - [`STRATEGIE_CHATGPT.md`](fernziel/STRATEGIE_CHATGPT.md) plus [Abnahme](fernziel/STRATEGIE_ABNAHME_CLAUDE.md): Gesamtstrategie, Stand 06.12. mittags.
   - [`NEUHEIT_ABNAHME_CLAUDE.md`](fernziel/NEUHEIT_ABNAHME_CLAUDE.md): Neuheitsstand und Limitationen.
   - [`GEMINI_TURAN_2026-12-06.pdf`](fernziel/GEMINI_TURAN_2026-12-06.pdf): Turán-Einordnung von `γ(q)`.
8. **Manuskript:** [`docs/manuskript/r3r4_manuskript.tex`](manuskript/r3r4_manuskript.tex) (Fassung F2) und [`MANUSKRIPT_R3R4_NOTIZEN.md`](manuskript/MANUSKRIPT_R3R4_NOTIZEN.md) (TODO T01–T04).

Nur bei Bedarf:
- die einzelnen `AUFTRAG_*.md`. Sie zeigen das Auftragsformat, und die neuesten Aufträge sind gute Vorlagen.
- `docs/ANSAETZE.md` (Register aller Linien), `docs/THEOREMS.md`, `docs/FELD.md`.
- die R1-Nebenlinien C/D/E/F/G/PAARMINIMAL. Alle sind geschlossen; das Ergebnis steht in der Tafel.

Im Lean-Repo `open-conjecture-targets`, Ordner `ziele/can-464/lean/Can464/`: je Satz ein `*Challenge.lean` (Aussage, nur Mathlib importiert), ein `*Chain.lean` (Beweis) und ein `*Checks.lean` (Bindung, Positiv- und Gegenkontrollen). Die Abnahmen in `docs/fernziel/*_LEAN_ABNAHME_CLAUDE.md` zeigen, worauf du prüfst.

---

## 1. Rollen und Regeln

- **Justus:** Arzt, kein Mathematiker und kein Programmierer. Er steuert und mergt.
  - Du-Anrede, Deutsch, **kurz** (er liest am Handy), sparsam mit Tokens.
  - Er will ehrlichen Widerspruch („Schleifstein“), kein Abnicken.
- **Claude (du):** Prüfer und Orchestrator.
  - Du schreibst Aufträge, liest gegen, nimmst ab und pflegst Tafel und Register.
  - Du öffnest PRs (Branch plus PR, **Justus mergt**). Vor jedem Push prüfen, ob der PR des Branches noch offen ist.
  - Du entwickelst nicht selbst, was du dann abnimmst (**Entwickler ≠ Abnehmer**).
- **ChatGPT:** entwickelt Beweise und liest gegen. Hat die R1-Kette K1–K4, R2-K, K3D und die Strategie geliefert. Bekommt einen Auftrag als Datei im Repo und eine kurze Startzeile, die Justus kopiert.
- **Fable / Claude Code:** große Theorie-Aufträge (IDEEN, R2-LOCH, UEBERGANG-TQ). Schwere Rechnungen gehen an Subagenten.
- **Claude Code:** Lean im Repo `open-conjecture-targets`, höchstens 3 Runden je Auftrag. Bericht mit Aussage wörtlich, Axiomliste und Lauf-ID.
- **Antigravity (Gemini):** Rechnen und Sichtungen. **Immer Modell (Gemini 4 Neon oder Hydrogen) und Reasoning-Stufe angeben.** Faustregel:
  - Neon (high, bei neuen Argumenten xhigh), wenn Schritte begründet werden müssen;
  - Hydrogen (high), wenn ein Verfahren nur abgearbeitet wird.
- **Gemini-App / Deep Research:** Literatur. App-Prompts in Teilschritte mit OK gliedern, sonst bricht die Antwort ab. Deep Research ist davon ausgenommen.
- **Gemini Bridge (Astra/OpenRouter):** kostenpflichtig. Erst nach ausdrücklicher Freigabe der **konkreten** Anfrage.
- **Nach außen** (ca-tools, Palomar, Zenodo, Mails, Foren) nur mit Justus' Ja. Er sagt zum Einreichen: „definitiv verfrüht“. Wenn überhaupt, will er über Palomar (Lean-Register) veröffentlichen; arXiv hält er für unrealistisch.
- **Nur lesen:** `chrispbsmolen/ca-tools` und `Justus42/matmul-rank-n2m`. `verifiers/` und die geschützten Pfade nie anfassen (STATUS „Gates“).
- **Nicht beschaffbar:** Tang–Chen 1984b, Tang–Woo 1983 und Akers 1987. Justus' Entscheidung: „Wir müssen ohne vorgehen und das als klare Limitation benennen.“ Der Inhalt von Tang–Woo ist indirekt über Selényi und Castoldi bestätigt.

**Belegarten (überall):** A maschinell (Lean, DRAT, Verifier), B bewiesen und gegengelesen, C behauptet bzw. ungelesen, D Einschätzung. C wird erst nach einer fremden Gegenlese zu B.

**Format eines Auftrags:**
- Zieltafel-Zeile, Eingänge mit Belegart, Stufen, Zeugenfilter (Gegenbeispiele vorher prüfen), Abbruchkriterium, Prüfliste.
- Ausgabe als Datei im Repo.
- Bei Lean zusätzlich: Aussage wörtlich vorgeben, bestehende Aussagen nicht ändern, höchstens N Runden, bei Scheitern das bewiesene Präfix liefern und anhalten.

---

## 2. Die Mathematik in einer Seite

**Objekt.** Ein `CA(N; t, k, q)` ist ein Array mit `N` Zeilen, `k` Spalten und Alphabet `[q]`. In je `t` Spalten kommt jedes der `q^t` Tupel mindestens einmal vor. `CAN` ist das kleinste mögliche `N`. Für `N = q^t` (Index 1) ist das ein orthogonales Array bzw. ein MDS-Code. Bush und die MDS-Grenze begrenzen dabei `k`: Bei `k = q + 2` gibt es für ungerades `q` kein OA mit Index 1 (bei `t = 3` folgt das daraus, dass es in Ebenen ungerader Ordnung keine Hyperovale gibt).

Der **Überschuss** ist `Δ(t, k, q) = CAN − q^t`. Die Fernfrage lautet: Welche Ordnung hat `Δ` direkt jenseits der MDS-Länge, und welche Struktur erzwingt sie? Literaturstand: In R1 kennt man nur Konstanten (CKRS 2010, Thm. 8.1), in R2 nur `Δ ≥ 1` (Bespalov), in R3 nur `q^{t−q}`.

### R1: `t = 3`, `k = q + 2`, `q` ungerade (Geometrie)

**Profile.** Für jede Zeile `r` messen wir drei Arten von Überschüssen:
- `x_i = e_i(r_i)`: Einzelspaltenüberschuss, also wie oft das Symbol der Zeile in Spalte `i` über `q²` vorkommt;
- `y_ij = δ_ij(r_i, r_j)`: Paarüberschuss;
- `z_J = m_J(r|_J)`: Tripelüberschuss, also die Multiplizität des Tripels minus 1.

Dabei gilt `z_J ≤ min y ≤ min x ≤ d`, mit `d = Δ` (bzw. `N − q³`). Abkürzungen: `S = Σx_i`, `H = Σz_J`, `R = #{J : z_J > 0}`.

**Kopplung (4.1), Lean A.** Für jede Zeile gilt `2H(r) + S(r) ≥ 2A_q` mit `A_q = (q−1)(q²−1)/(4q)`. Der Ursprung ist ein **Paritätslemma**: In einer Ebene ungerader Ordnung trifft jede Gerade das „fast-Oval“ der Zeile gerade oft. Eine Zeile mit kleinem Überschuss erzwingt deshalb viele Tripelkollisionen.

**Budgets.** Zählt man über alle Zeilen, beschränken `d` und `N` die Mittelwerte: `B_S = kd(q² + d)/N`, `B_R = 2Td/N` mit `T = C(k, 3)`, dazu `B_b` und `C_b` für die Schwelle `b`.

**Die Kette.** Aus (4.1) und den Budgets folgt eine Untergrenze für `d`:
- K1: `q^{6/5}`
- K2: `q^{9/7}`
- K3: `q^{7/5}`, über die Ungleichung (W) `36U³ ≤ 8P_w³R` (Cauchy–Schwarz/Frobenius)
- **K4 (06.12.): `q^{3/2}`**

**K4 im Detail.** Neu ist nur die Zeilenungleichung **M7: `3·H_groß(r) ≤ S(r)·h_b(r)`**. Die großen Tripelüberschüsse sitzen auf Dreiecken des Graphen der großen Paarüberschüsse (Schwelle `b`). Jedes `z_J ≤ e_i`, und jede Spalte liegt in höchstens `h_b` solchen Dreiecken. Dazu kommt eine **affine Mittelung** statt Markov: Jede Zeile erfüllt `u + v ≥ 1`, gemittelt gilt `a + g ≥ 1` mit
- `a⁴ = 2P₀³R₀/(9A³)`,
- `g² = S₀(1/2 + h₀/3)/A`.

Mit `b = 2q/3` ergibt sich: Für ungerades `q ≥ 101` ist `9d² > q³`, und asymptotisch `d ≥ ((2000/729)^{1/4} + √(5/3))^{−1} q^{3/2} ≈ 0,3879 q^{3/2}`.

**Methodendecke.** Ein fraktionaler Zeuge mit `d ≈ 4q^{3/2}` erfüllt (4.1) und alle Projektionen auf höchstens 3 Spalten. Die Methode ist also mit K4 im Exponenten **ausgeschöpft**. Weiter ginge es nur mit Projektionen auf ≥ 4 Spalten, mit Ganzzahligkeit oder mit Kardinalitätsoptimalität.

**Geschlossene Nebenwege (alle B):**
- Streuung und Momente (R1-C/F/G/PAARMINIMAL): Gegenzeugen auf Fusion-Arrays `q = 2^h − 1`.
- Grenzfall „ganzer Paarüberschuss auf einer Permutation“: für alle ungeraden `q` unmöglich (R1-E).

**Oben:**
- Tabelle: etwa `5q²` bis `7q²`.
- Fusion: `3q² + 3q` für `q = 2^h − 1`.
- Quadrate: `q^{5/2}`.
- Konstruktionsgrenzen: Ein Bau mit OA-Kern braucht `≥ q(q−1)²/(q+1)`.

**Lücke:** `Ω(q^{3/2})` gegen `O(q²)`.

### R3/R4: `k = t + r`, vor allem `k = t + 2`, `t ≥ q`

**Symbolschnitt.** Hält man in einer Spalte ein Symbol fest, entsteht ein Array mit `t − 1`, `k − 1`. Daher ist `Δ/q^t` längs der Diagonalen nicht fallend, und der Grenzwert `γ(q) = lim Δ(t, t+2, q)/q^t` existiert.

**Turán-Lesart.** `(1 + γ)/q²` ist die Dichte einer Treffermenge für volle 2-Flächen in `[q]^n` (Knoten-Turán). Bekannt: `γ(2) = 1/3` (Johnson–Talbot; Alon formalisiert) und `γ(3) ≥ 2/9` aus `CAN(3, 5, 3) = 33` (CKRS Thm. 8.1).

**Unten:**
- B2 (Lean A). Bei `t₀ = 2q − 2` und mit Symbolschnitt gilt `(2q² − q + 1)Δ(t, t+r, q) ≥ q^t(q − 1)` für `t ≥ 2q − 2`, also `γ ≥ ≈ 1/(2q)`.
- K3D: offene Kreuzungen besetzter Geraden heben die Konstante auf `(121/120)/q`.

**Oben: Rang-Konstruktion** (Lean A, #62/#63). Sei `q = s + 1` mit `s` Primzahlpotenz und identifiziere `[q]` mit `PG(1, s)`. Jede Spalte bekommt eine Matrix `T_i`. Das Array besteht aus den Wörtern, deren Vektoren `T_i u_{b_i} ∈ F_s^{t+2r−1}` linear abhängig sind. Es gilt

`CAN(t, t+r, q) ≤ ⌊q^{t+r} p⌋` mit `p = 1 − ∏_{h=r}^{t+2r−1}(1 − s^{−h})`.

Daraus `γ ≤ (3 + o(1))/q`.
- Varianten: RL (Labels, jedes `q ≥ s + 1`, Lean A) und RG (jedes Rang-Array hat `Δ ≥ (q − 1)q^{t−2}`, Lean A: Klassengrenze).
- Summenfasern: `γ < 3` für jedes `q`.

**Ordnung (Lean A für beide Schranken, #64).** Für `t ≥ 2q − 2` und `q = s + 1` gilt `Δ(t, t+r, q) = Θ_r(q^{t−1})`.

**Offen: die Zone `t = q`.** B2 gibt dort `(2 − o(1))q^{t−2}`, die Rang-Konstruktion `(3 + O(1/q))q^{t−1}`. UEBERGANG-TQ (#201) hat acht Ideen gefiltert, keine trägt. Zwei Befunde daraus:
- Lineare Kreuzungslemmata kommen nicht über `≈ 5,9 q^{t−2}`, weil Rang-Arrays `open/L ≈ q/2` haben.
- Das Tabellen-Array `(5, 7, 5)` widerlegt `open ≤ 2L`.

**R4** (`3 ≤ t ≤ q`, `k = q + 2`): Rang gibt oben `(j + 3)q^{t−1}` mit `j = q − t`. Unten gibt es für `t ≥ 4` nichts (nicht einmal `Δ ≥ 1` ist bekannt; MDS-Vermutung).

### R2: `t = q − 1`, `k = q + 2` (erweiterte perfekte Codes)

**Unten:**
- B3 (Lean A): `Δ ≳ q^{t/2}/√3`.
- **R2-K (B):** `Δ ≥ (1 − o(1))q^{t−2}`, aus der Paritätsbilanz der Punktierungen (Bespalovs `2m₂ = n`, quantitativ) plus der Lochschranke aus B2.
- Grenze dieses Wegs (R2-LOCH, B): Rang-Arrays auf `q = 2^h + 1` haben riesige Löcher (`E[H] ≈ q^{t+2}/e`) bei `x ≈ 4q^{t−1}`. Jede globale Lochschranke `H̄ ≤ Cq^{3−δ}x` ist falsch, und lineare oder konkave Lochbudgets geben höchstens `(2e + o(1))q^{t−2}`. Exponent `t − 2` ist auf diesem Weg ausgereizt.

**Oben:**
- Rang: `(4 + O(1/q))q^{q−2}` für `q = 2^h + 1`.
- RL: `(3g + 4)q^{t−1}` mit `g = q − 1 − s`. Kurzform nur für `g = o(√q)`; allgemein `q^{t−0,475}`.

**Lücke:** `t − 2` gegen `t − 1`.

### Neuheitsstand

- R1 `Ω(q)` ist eine Verschärfung von CKRS Thm. 8.1. Für K1–K4, B2/B3, R2-K, die Rang-Konstruktion und die Ordnung `Θ(q^{t−1})` haben wir nichts Vorhandenes gefunden. Quellen: Gemini Deep Research mehrfach und ChatGPT-Volltext; die Vorbehalte stehen in `NEUHEIT_ABNAHME_CLAUDE.md`.
- Grenzen: Tang–Chen 1984b, Tang–Woo 1983 und Akers 1987 sind ungelesen (Limitation, siehe oben).

---

## 3. Lean-Stand (`open-conjecture-targets/ziele/can-464/lean/Can464/`)

Alle Sätze kommen nur mit den Axiomen `propext`, `Classical.choice` und `Quot.sound` aus; CI läuft dort.

| Dateien | Satz | PR |
|---|---|---|
| `Challenge`, `Solution`, `B2*` | B2 | früh |
| `B3*` | B3 (R2) | früh |
| `RangAllgemein`, `RangBruecke` | Rang-Konstruktion, CAN-Schranke | #62, #63 |
| `R3Order*` | R3-Ordnung `k = t + r`, beide Schranken | #64 |
| `RankLabel*` | RL endlich, RG | #65 |
| `K3Coupling*` (+`Parity`) | Paritätslemma, Kopplung (4.1) | #66 (Stufe A) |
| `K3Fin*` (+`Triangle`) | K3-fin (b), budgetierte Endungleichung | #67 (Stufe B) |
| `K3Limit*` | K3 (c): `∀ c < 9/4 ∃ q₀ …: c q⁷ ≤ (N − q³)⁵`, Aussage `K3Bound` | **#68, gemergt, Abnahme fehlt** |
| (neu) | **K4-fin:** `∀ q N, 101 ≤ q → Odd q → IsCoveringArray N 3 (q+2) q A → (q:ℚ)³ < 9·(N − q³)²` | **läuft:** [`AUFTRAG_LEAN_K4.md`](fernziel/auftraege/AUFTRAG_LEAN_K4.md), Claude Code in der K3C-Session |

**Prüfpunkte bei einer Lean-Abnahme:**
- Die Aussage in `*Challenge.lean` stimmt wörtlich mit dem Auftrag überein und importiert nur Mathlib.
- `*Checks.lean` bindet den Beweis an die Aussage; eine Gegenprobe bricht mit „Type mismatch“.
- Das Axiom-Log im CI-Lauf ist sauber.
- Keine bestehende Aussage wurde geändert (`git diff` auf die alten Challenge-Dateien).
- Positivkontrolle und Nicht-Leerheit sind vorhanden.

**Schwäche:** Ein fremdes Axiom erscheint im Log, macht den Lauf aber nicht rot. Deshalb das Log immer selbst lesen.

---

## 4. Offene Fäden, nach Dringlichkeit

1. **Abnahme LEAN-K3-C** (#68, schon gemergt). Danach in der Tafel R1, Zeile „Untergrenze, superlinear“, K3 (c) auf A setzen. Die Zeile ist verschachtelt, beim Umschreiben die Lean-Verweise ordnen.
2. **LEAN-K4** abwarten. Wenn der PR-Bericht kommt: Abnahme nach §3 und Tafelzeile „Untergrenze, K4“ auf A.
3. **STATUS** aufräumen: K3-Lean-Entscheidung erledigt, UEBERGANG erledigt (in diesem PR schon gekürzt).
4. **Manuskript F3**, Auftrag an ChatGPT, noch nicht geschrieben. Einzuarbeiten:
   - `γ(3) ≥ 2/9` (CKRS Thm. 8.1);
   - die Turán-Einordnung aus dem Gemini-PDF;
   - Tang–Woo, bestätigt über Castoldi und Selényi;
   - der Lean-Stand.
   - Dazu die TODOs: T01 Bush-Primärbeleg, T03 Lean-Stände pinnen und ein Axiom-Gate einbauen, T04 Bibliografie.
   - Offen ist auch, ob R1 (K3/K4) als eigenes Manuskript neben das R3/R4-Paket kommt. **Meine Empfehlung:** ja. R1 mit K4 in Lean ist der stärkste Palomar-Kandidat, denn polynomielle Untergrenzen knapp über der OA-Grenze sind in der Literatur selten. Entscheiden muss Justus.
5. **Nächste Forschung**, Justus wählt; Vorschläge mit ehrlicher Einschätzung:
   - **R1 über `3/2`:** Nur mit neuer Eingabe möglich (Projektionen auf 4 Spalten, Ganzzahligkeit, Optimalität). Fernschuss, Erfolg unwahrscheinlich, aber es ist die wichtigste Frage.
   - **R2 über `t − 2`:** braucht eine Kopplung jenseits der Parität. Ebenfalls Fernschuss.
   - **`γ(3)`, `γ(4)` per Flag-Algebren/SDP:** realistisch. Gibt Konstanten, keine Ordnungen. Das TB-SDP mit 3 Punkten war negativ.
   - **R2-K in Lean:** solide Fleißarbeit, macht R2 zu A.
   - **R4 für `t ≥ 4`:** praktisch die MDS-Vermutung, nicht angehen.
6. **Altstrang M3 / LIN-2D** (vor dem 03.12.), ruht:
   - `42 ≤ m₃(3) ≤ 43`; bei `M = 42` sind 7 Teilfälle offen.
   - `q = 9`: `104 ≤ N(9) ≤ 105`.
   - Einzelheiten in der alten Übergabe und in STATUS. Nur auf Justus' Wunsch weitermachen.

**Gerade läuft:** nur Claude Code LEAN-K4. ChatGPT, Fable und Gemini sind frei.

---

## 5. Fallen und eigene Fehler (nicht wiederholen)

- **Zitate:**
  - Die Gleichungsnummer bei CKRS ist **(7)** im Preprint der Autoren, nicht (8).
  - „Linear sums“ 1987 stammt von **Akers**, nicht von Tang–Chen.
  - Die CCK-Gruppe ist **PGL**, nicht PSL.
- **RL-Kurzform** `(3g + 4 + o(1))q^{t−1}` gilt nur für `g = o(√q)`.
- **Die Ordnung `Θ(q^{t−1})` in R3** gilt nur für `t ≥ 2q − 2`, nicht bei `t = q`.
- **`δ_q` im UEBERGANG-Auftrag** ist `2(q − 1)/(q³ + q² + 2) ≈ 2/q²`, nicht `≥ 2/q²`.
- **Daten nicht zu optimistisch lesen.** Bei R2-LOCH-DATEN habe ich „widerspricht nicht“ geschrieben, die Rang-Arrays haben die Lochschranke dann widerlegt. Immer einen Zeugenfilter mit echten und mit extremen Arrays laufen lassen.
- **Lean:** Große Beweise sprengen das Heartbeat-Limit. Von Anfang an in Einzellemmata zerlegen, das Limit nicht erhöhen.

---

## 6. Technik

- **Klone** (falls die Sitzung neu ist, mit `add_repo` holen):
  - `Justus42/covering-arrays-theory` (Arbeit, push);
  - `Justus42/open-conjecture-targets` (lesen, Lean);
  - `chrispbsmolen/ca-tools` (lesen).
- **PRs:** `gh` GraphQL ist gesperrt. PRs über REST anlegen: `gh api repos/Justus42/covering-arrays-theory/pulls -f title=… -f head=… -f base=main -f body=…`.
- **API-Sperren:** `gh api` auf `open-conjecture-targets` gibt 403. Dort deshalb `git fetch origin pull/N/head:prN` und die Dateien lokal lesen. Für ca-tools gilt dasselbe.
- **PR-Text** endet mit der Attributionszeile aus dem System-Reminder.
- **Nummern:** Die letzten PRs sind #202 (Theorie) und #68 (Lean).
