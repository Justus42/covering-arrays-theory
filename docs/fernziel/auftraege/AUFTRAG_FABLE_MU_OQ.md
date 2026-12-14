# Auftrag (Fable über die Bridge): Ist `μ(q) = o(q)`? Untere Schranke über die Haufen-Kopplung

**Modell:** Claude Fable 5.2, Denkstufe high, ein Durchgang. **Gegenlese:** ChatGPT. **Abnahme:** Claude. Parallel arbeitet ChatGPT an der Bauseite (Stern-Bau); nicht darauf warten. Antwort auf Deutsch, knapp, jede Aussage mit Status: **Beweis**, **Skizze**, **Vermutung** oder **widerlegt**. **Antwortlänge:** höchstens etwa 6.000 Wörter; Denkzeit lieber auf Teilfrage 1 und 2 als auf Ausblicke verwenden.

## Rahmen (alle Bezeichnungen wie in deiner Lieferung `claude/R3_TQ_K4L_FABLE.md`)

- `t = q`, `n = q + 2`, `S = Λ^{-1}(W)` echt genau dann, wenn `W ⊆ F_q^4` jede Nebenklasse jeder Sekantenebene `U_{ij} = ⟨λ_i, λ_j⟩` trifft; `d = q^{q−2}δ₄`, `μ(q) = min_Λ min_W δ₄`.
- **Stand (alles B, siehe Abnahme `R3_TQ_K4L_BAU_ABNAHME_CLAUDE.md`):** `√(2q) + ½ − o(1) ≤ μ(q)` (K4′); FA-Lage `δ₄ ≥ q`, asymptotisch `Ω(q^{3/2})`; Bau `μ(q) ≤ (q−1)√q` für `q = r²`. Kegel in einer Hyperebene `δ₄ ≥ (q−1)⌈√q⌉`; affine Ebene in `W` erzwingt `δ₄ ≥ q² − q`.
- **Korrekturen der Gegenlese an deinem §2.1 (B):** „im Mittel `‖μ_{ij}‖² ≥ 2q + δ`“ ist falsch (Gegenbeispiel FB1, `q = 3`: Mittel 2). Richtig ist: Es gibt **ein** Paar mit `max_F m_F ≥ 1 + [2q²(q−1) + (q²−q−4)δ] / [δ(q²+3q+2)]`, also für `δ = o(q)` Haufen der Größe `(2 − o(1))q/δ`. „`m_F ≤ 2` überall unmöglich“ gilt nur für `(2q+3)δ < q²(q−1)`.
- **Warum die Frage zählt:** Die beste bekannte Obergrenze bei `t = q` hat die Ordnung `q^{q−1}`, für `q = s + 1` mit der Konstanten `3 + o(1)` (Rang-Bau). `μ(q) = o(q)` würde sie in der periodischen Klasse schlagen; `μ(q) ≥ c·q` hieße, dass Korang 4 die bekannte Ordnung bestenfalls erreicht. Für beliebige Arrays ist dieselbe Frage der offene Kern (Z1-Fortsetzung): die Untergrenze steht bei rund `3,01·q^{q−2}` (Satz O).
- **Bekannte Werkzeuge für beliebige Arrays** (Lesebasis `R3_TQ_UNTEN_CHATGPT.md`, `R3_TQ_KOPPLUNG_CHATGPT.md`): Flache Arrays (jede 2-Fläche `≤ C` Punkte) haben `d ≥ (2/C + o(1))q^{q−1}`; schwere Flächen in nur `s` Orientierungen ergeben ebenfalls `Ω(q^{q−1})` für `s = O(1)`, und `d ≤ Kq^{q−2}` erzwingt schwere Flächen in `≥ (1/K − o(1))q²` Orientierungen. Der Paritätszeuge zeigt, dass schwere Flächen in allen Orientierungen bei großem Überschuss möglich sind.

- **Achtung allgemeine Lage:** `q + 2` Punkte in `PG(3,q)`, von denen je vier linear unabhängig sind, gibt es für `q ≥ 4` nicht (größter Bogen in `PG(3,q)` hat `q + 1` Punkte; Bose bzw. Segre, bitte selbst prüfen). Deine Starrheits-Skizze in §2.1 setzte das voraus. Jede Lage hat also eine Vierergruppe in einer Ebene; wie viele, hängt von `Λ` ab.

## Ziel (eines)

**Untere Schranke für `μ(q)` jenseits von `√q`**, möglichst `μ(q) ≥ c·q` für Spaltenlagen ohne drei kollineare Punkte (`L = J`) oder für alle `Λ`, **oder** ein Beleg, dass die Stern-Struktur realisierbar ist.

Teilfragen, in dieser Reihenfolge:

1. **Übersetzung.** Was ergeben „flach“ und „schwere Nebenklassen in wenigen Orientierungen“ (K3, (6)) im periodischen Modell für `δ₄`? Erwartet: `m_F ≤ C` überall ⇒ `δ₄ ≥ (2/C − o(1))q`; daraus folgt, dass `δ₄ = o(q)` Haufen in `Ω(q²)` Orientierungen braucht. Bitte als Beweis, kurz.
2. **Haufen in vielen Orientierungen gegeneinander ausspielen.** Nutze die lineare Struktur, die beliebige Arrays nicht haben: drei Orientierungen `(i,j), (i,k), (j,k)` liegen in einer 3-Raum-Klasse `⟨λ_i,λ_j,λ_k⟩`; Translationen und `Stab(Λ)` wirken auf `W`. Ziel: Wenn `δ₄ = o(q)`, dann folgt eine starre Struktur (Stern oder wenige Sterne) **ohne** die Annahme „ein Haufen je Orientierung“. Dann: Stern ausschließen (Zählung, Polynommethode, Charaktersummen) oder auf eine genau benannte Bedingung an die Restmenge `R` zurückführen (deine §2.2: `R` mit etwa `q² − √2·q^{3/2}` Punkten, Differenzen meiden alle Sekantenebenen).
3. **Teilergebnis, falls 2 nicht ganz gelingt:** z. B. `μ(q) ≥ c·q^{α}` mit `α > 1/2` in allgemeiner Lage, oder `μ(q) ≥ c·q` unter einer klar formulierten Zusatzannahme (etwa `m_F ≤ q^{1−ε}`).

## Prüfwerte

- `q = 3`: `μ(3) = 2` exakt (FB1). `q = 5`, F0: `30 ≤ min #W ≤ 34`, für jedes `Λ` `#W ≥ 28`. `q = 4`: alle 14 gerechneten Lagen und der Bau bei 22–23, keine optimal bewiesen.
- Jede behauptete Schranke muss mit `δ₄ = 2` bei `q = 3` und mit `δ₄ = 9` bei `q = 5` (FA) verträglich sein; eine Schranke für allgemeine Lage muss mit den FD-Werten in `messung/korang4_ilp_2.csv` verträglich sein.

## Form

- Beweise vollständig, von Hand nachprüfbar; Literatur nur mit Autor, Titel, Jahr, wenn sicher.
- Am Ende eine Tabelle: Teilfrage | Ergebnis | Status | was fehlt.
- **Abbruchregel:** Nach einem ernsthaften Versuch an Teilfrage 2 ohne Beweis und ohne Realisierung: bestes Teilergebnis und die genaue Stelle, an der es hängt. Teilfrage 1 wird davon nicht verkürzt.
