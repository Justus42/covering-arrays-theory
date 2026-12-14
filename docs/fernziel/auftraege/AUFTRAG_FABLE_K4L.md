# Auftrag (Fable über die Bridge): Wachstum des kleinsten `δ₄` periodischer echter Mengen vom Korang 4

**Modell:** Claude Fable 5.2, Denkstufe high, ein Durchgang. **Gegenlese:** danach ChatGPT. **Abnahme:** Claude (Orchestrator R3/R4). Antwort auf Deutsch, knapp, jede Aussage mit Status (siehe unten).

## Rahmen (Lesebasis: alle beigefügten Dateien)

- `t = q`, `k = n = q + 2`, Alphabet `F_q`. Eine Menge `S ⊆ F_q^n` heißt **echt**, wenn sie jede achsenparallele 2-Fläche trifft (gleichwertig: `S` ist ein `CA(|S|; q, q+2, q)`). Überschuss `d = |S| − q^q`.
- **Periodisch vom Korang `s`:** `S = Λ^{-1}(W)` mit `Λ: F_q^n → F_q^s` linear, surjektiv, Spalten `λ_1, …, λ_n`, und `W ⊆ F_q^s`.
- **Reduktion (B):** `S` ist genau dann echt, wenn `W + U_{ij} = F_q^s` für alle `i < j`, `U_{ij} = ⟨λ_i, λ_j⟩`. Dann `d = q^{q+2−s}·δ_s` mit `δ_s = |W| − q^{s−2}`.
- **Satz K4 (B)**, Beweis in `R3_TQ_KORANG_S4_CHATGPT.md` §3.2: Für `s = 4` gilt `q²(q−1) ≤ (q+1)δ₄ + J·δ₄(δ₄+1)` mit `J = C(q+2, 2)`, also `δ₄ ≥ (√2 − o(1))√q`. Für `s ≤ 3` gilt `d ≥ q^{q−1}`.
- **Warum die Frage zählt:** Die beste bekannte Obergrenze hat die Ordnung `d = O(q^{q−1})`. Gibt es periodische Mengen vom Korang 4 mit `δ₄ = o(q)`, so ist sie zu schlagen (`d = o(q^{q−1})`); bei `δ₄ = O(√q)` sogar bis `O(q^{q−3/2})`. Ist dagegen `δ₄ ≥ c·q` für jedes `Λ`, so erreicht diese Bauklasse höchstens die bekannte Ordnung.

## Ziel (eines)

**Bestimme die Wachstumsordnung von `μ(q) = min_Λ min_W δ₄`** (Minimum über alle `Λ` mit `s = 4` und alle zulässigen `W`). Bekannt: `(√2 − o(1))√q ≤ μ(q)`; nach oben nur Einzelwerte (unten).

Teilfragen, in dieser Reihenfolge:

1. **Untere Schranke über die Lage der Spaltenpunkte.** Die projektiven Punkte `P_i = ⟨λ_i⟩ ∈ PG(3, q)` (im Hauptfall paarweise verschieden). `L(Λ)` ist die Zahl der verschiedenen Ebenen `U_{ij}`, also der verschiedenen Sekantengeraden in `PG(3,q)`. Gesucht: eine Schranke für `δ₄`, die von der Konfiguration abhängt, insbesondere **`δ₄ ≥ c·q` für Konfigurationen mit vielen kollinearen Punkten** (Beispiel FA: `q` Punkte auf einer Geraden `ℓ` plus zwei Punkte, `L = 2q + 2`; das beste bekannte Array bei `q = 5` hat genau diese Lage).
   - **Hinweis aus der Vorprüfung:** In (3)–(4) des K4-Beweises lässt sich `J` nicht einfach durch `L` ersetzen. Zwei Paare in derselben Ebene `U` haben verschiedene Mengen `D_i ∩ D_j`. Für `r` Richtungen in `U` und eine Nebenklasse mit `m` Punkten von `W` gibt die naheliegende Zählung für `Σ_{x ∉ W} C(h_U(x), 2)` nur `C(r,2)·m(m−1)` (je Punktpaar von `W` bis zu `r(r−1)` Schnittpunkte), also nichts Besseres als die Summe der Paarschranken. Gesucht ist ein anderes Argument, z. B. eine schärfere linke Seite in (3) (Schritt 1, `|D_i| ≥ q³`) oder eine Projektion längs `ℓ`.
   - Die vermutete Form `q²(q−1) ≤ (q+1)δ₄ + L·δ₄(δ₄+1)` ist **ungeprüft**: beweisen, widerlegen oder durch die richtige Aussage ersetzen.
2. **Allgemeines `Λ`: Ordnung von `μ(q)`.** Entweder `μ(q) ≥ c·q` für alle `Λ` (dann gilt `d = Ω(q^{q−1})` in dieser Klasse) oder eine **explizite Konstruktion** von `Λ` und `W` mit `δ₄ = o(q)`, mit Beweis der Zulässigkeit. Ein Teilergebnis zählt auch, z. B. `μ(q) ≥ c·q^{α}` mit `α > 1/2` oder eine Konstruktion nur für unendlich viele `q`.
3. **Nur wenn 1 und 2 erledigt sind:** Ausblick auf `s = 5` (wie verhält sich `δ₅` in derselben Rechnung?), höchstens eine halbe Seite.

## Prüfwerte (jede Schranke und jede Konstruktion muss dazu passen)

- `q = 5`, F0 (gleichwertig zu FA, `L = 12`): bekanntes `W` mit 34 Punkten (`δ₄ = 9`, ergibt `CA(4250; 5, 7, 5)`); LP-Relaxation 25,44, also `min |W| ≥ 26`; HiGHS-Dualschranke 28 (ohne Zertifikat). Eine bewiesene untere Schranke über 34 bei `q = 5` für FA ist also falsch.
- `q = 3` (exakt, 22 Kandidaten): `min |W|` ist 11 oder 12, also `δ₄ ∈ {2, 3}`; FA: 12 (`δ₄ = 3`); FB1, FD11, FD12: 11 (`δ₄ = 2`).
- `q = 4` (Zeitgrenze 90 s, **nicht** optimal bewiesen): FA, FB1, FB2: bester Wert 22 (`δ₄ ≤ 6`), FC: 23; Dualschranken 18–19.
- Die vermutete `L`-Schranke ist an diesen Werten nirgends verletzt, aber für `q ≤ 5` kaum schärfer als K4 (beide liefern `δ₄ ≥ 1` bei `q = 3`, `≥ 2` bei `q = 4`). Die Prüfwerte sagen also wenig über die Ordnung.
- Rohdaten: `VORPRUEFUNG_K4L_AUSGABE.txt` (Spalten: Kandidat, `L`, Status 0 = optimal / 1 = Zeitgrenze, bester Wert, Dualschranke, `δ₄`, K4-Schranke, Schranke der Vermutung). Kandidaten FA, FB, FC, FD: `messung/KORANG4_SUCHE.md`, Abschnitt „Lesarten“.

## Form der Antwort

- Jede Aussage mit **Status**: **Beweis** (vollständig, von Hand nachprüfbar), **Skizze**, **Vermutung** oder **widerlegt** (mit Gegenbeispiel).
- Beweise vollständig ausschreiben; Literatur mit Autor, Titel, Jahr, nur wenn sicher.
- Am Ende eine Tabelle: Teilfrage | Ergebnis | Status | was fehlt.
- **Abbruchregel:** Nach einem ernsthaften Versuch an Teilfrage 2 ohne Beweis und ohne Konstruktion liefere das beste Teilergebnis und die genaue Stelle, an der beide Richtungen hängen. Teilfrage 1 wird davon nicht verkürzt.
- Keine Rechnungen, die nicht von Hand nachprüfbar sind; kleine Fälle (`q = 3, 4`) gern als Kontrolle von Hand.
