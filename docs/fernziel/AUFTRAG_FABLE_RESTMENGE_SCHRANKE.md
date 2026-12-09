# Auftrag (Fable über die Bridge): Obere Schranke für die Restmenge `M(Λ)` — und was daraus für `μ(q)` folgt

**Modell:** Claude Fable 5.2, Denkstufe high, ein Durchgang. **Gegenlese:** ChatGPT. **Abnahme:** Claude. Antwort auf Deutsch, knapp, höchstens etwa 6.000 Wörter. Jede Aussage mit Status: **Beweis**, **Skizze**, **Vermutung**, **widerlegt**.

## Rahmen

- Bezeichnungen wie in deinen Lieferungen `claude/R3_TQ_MU_OQ_FABLE.md` und `claude/R3_TQ_KONZENTRATION_FABLE.md`. `K = ∪_{i<j} U_ij`, Spaltenlage mit `L = J` (keine drei Spalten kollinear), Rang 4.
- **`M(Λ)`** = größtes `#R` mit `R ⊆ F_q^4`, `(R − R) ∩ K ⊆ {0}` (jede Nebenklasse jeder Sekantenebene höchstens einmal getroffen).
- **ChatGPT RESTMENGE** (Lesebasis, Abnahme läuft): exakt `M = 9` bei `q = 5` (drei Lagen), `M = 27` bei `q = 9` (FC, 13-Hyperebenen-Zertifikat); bewiesene LP-Schranken 31–34 (`q = 7`), 43–48 (`q = 8`), 55 (`q = 9` zufällig), 85–94 (`q = 11`); gefundene Werte nur 13–18 bei `q = 7, 8, 11`. Allgemein bewiesen: `M ≤ q² − 2q + 3` (gewichtete Cayley-Matrix). Projektive Delsarte-LP: für jede Hyperebene `H`: `Σ_P (1 − q·1_{P⊂H}) a_P ≤ q − 1` (`P` Richtungen außerhalb `K`).
- **Warum es zählt (deine §2.1 in KONZENTRATION):** Im `T`-Sterne-Profil ist `#R = q² − T(qt+1)` und `δ = 2tT`. Aus `#R ≤ M(Λ)` folgt `δ ≥ 2(q² − M − T)/q`. Gilt `M(Λ) ≤ (1 − c)q²`, so ist `δ₄ ≥ (2c − o(1))q` in dieser Klasse; gilt `M = O(q^{3/2})`, sogar `δ₄ ≥ (2 − o(1))q`. Mit Satz Z (höchstens zwei Haufen ⇒ höchstens zwei Sterne) gälte das unter (G) auch für jedes `W` mit höchstens zwei Haufen je Orientierung.

## Ziel (eines)

**Eine obere Schranke `M(Λ) ≤ (1 − c)·q²` mit festem `c > 0`** (besser `o(q²)`, ideal `O(q^{3/2})`) für jede Spaltenlage mit `L = J`, oder eine Familie von Lagen mit `M(Λ) = q² − o(q²)`.

Teilfragen, in dieser Reihenfolge:

1. **Schranke.** Ansätze frei, z. B.: Schnitt mit den Nebenklassen einer Hyperebene `H` mit `r ≥ 3` Spalten (`#(R ∩ (H+x)) ≤ q`, Differenzrichtungen meiden die Sekanten der `r` Punkte in `P(H)`; Richtungs- und Blockiermengen-Sätze in `AG(3,q)`); ein allgemeines duales Zertifikat für die projektive Delsarte-LP (das 13-Hyperebenen-Zertifikat bei `q = 9` als Vorlage); Polynommethode. Prüfe die Schranke gegen `M = 9` (`q = 5`) und `M = 27` (`q = 9`).
2. **Folgerung für `μ(q)`.** Formuliere sauber, was aus der Schranke für das `T`-Sterne-Profil und unter Satz Z folgt (mit Konstanten).
3. **Brücke zu beliebigem `W` (Skizze genügt).** Die Punkte von `W`, die in keiner schweren Nebenklasse liegen, erfüllen R1. Lässt sich der Rest (Punkte in schweren Nebenklassen) so abschätzen, dass aus `M(Λ) ≤ (1 − c)q²` eine Schranke für jedes zulässige `W` folgt? Wenn nicht: genaue Stelle.

## Prüfwerte

`M(Λ)`: 9 (`q = 5`, exakt, drei Lagen), 27 (`q = 9`, FC, exakt). `μ(3) = 2`; `q = 5`: bester Wert `δ₄ = 9` (FA, nicht `L = J`); `q = 7`: `δ₄ = 22` (FC, `L = J`).

## Form

Beweise vollständig, von Hand nachprüfbar. Am Ende eine Tabelle: Teilfrage | Ergebnis | Status | was fehlt. **Abbruchregel:** Nach einem ernsthaften Versuch an Teilfrage 1 ohne Beweis: bestes Teilergebnis (auch `q² − M ≥ c·q^{1+ε}`) und genaue Stelle. Teilfrage 2 dann für das Teilergebnis.
