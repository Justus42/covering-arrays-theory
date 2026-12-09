# Auftrag (ChatGPT): KORANG4-BAU — Familien periodischer echter Mengen mit kleinem `δ₄`

**Ziel (eines):** Eine **explizite algebraische Familie** `(Λ_q, W_q)` mit `s = 4` finden, deren `δ₄ = |W| − q²` möglichst langsam mit `q` wächst, mit Beweis der Zulässigkeit und Code-Prüfung für kleine `q`. Gefragt ist die Bauseite (Obergrenze). Die Schrankenseite bearbeitet parallel Fable; nicht darauf warten.

**Rahmen.** Repo `Justus42/covering-arrays-theory`, `main`. Keine Repo-Änderung. Ein Durchgang. Code ausführen ist erwünscht (Python, eigene Arithmetik in `F_q`).

**Lesebasis** (alles unter `docs/fernziel/`):
- `R3_TQ_KORANG_S4_CHATGPT.md` §1 (Reduktion) und §3.2 (Satz K4).
- `messung/KORANG4_SUCHE.md`: Modell, Kandidaten FA–FD („Lesarten“), beste Lösung `q = 5`.
- `messung/SPEKTRAL_MESSUNG.md`, Abschnitt P4: `Λ` und `W` (34 Punkte) des besten Arrays `CA(4250; 5, 7, 5)`.
- `R3_TQ_KORANG4_SUCHE_ABNAHME_CLAUDE.md`: Prüfwerte.

**Modell (B).** `q` Primzahlpotenz, `n = q + 2`, `Λ: F_q^n → F_q^4` linear und surjektiv mit Spalten `λ_1, …, λ_n`, `W ⊆ F_q^4`. `S = Λ^{-1}(W)` ist genau dann ein `CA(q^{q−2}|W|; q, q+2, q)`, wenn `W` jede Nebenklasse jeder Ebene `U_{ij} = ⟨λ_i, λ_j⟩` trifft. Überschuss `d = q^{q−2}·δ₄`. Satz K4: `δ₄ ≥ (√2 − o(1))√q`.

**Stand der Werte.**

| `q` | bester bekannter Wert | Rekordschwelle (ca-tools) |
|---:|---|---|
| 3 | `min #W = 11` exakt (`δ₄ = 2`; FA: 12) | – |
| 4 | `#W = 22` (`δ₄ = 6`), nicht optimal bewiesen | `#W ≤ 20` (Tabelle 328, `N = 16#W`) |
| 5 | `#W = 34` (`δ₄ = 9`, FA-Lage); für dieses `Λ` gilt `min #W ≥ 26` (LP) | `#W ≤ 33` (Tabelle 4250, `N = 125#W`) |

Für FA: `δ₄ = 3` (`q = 3`, exakt), `≤ 6` (`q = 4`), `≤ 9` (`q = 5`). Eine Formel lässt sich daraus nicht ablesen. Tabelle: `#W` steht für `|W|`.

**Teilfragen (drei, in dieser Reihenfolge):**
1. **Familie.** Gib mindestens eine Familie `(Λ_q, W_q)` für unendlich viele `q` mit Beweis an, dass `W_q` alle Nebenklassen trifft, und mit exakter Formel für `δ₄(q)`. Ansätze frei, z. B. Graph einer Abbildung `F_q² → F_q²` plus Reparaturmenge, Unterkörper, Spur- oder Normabbildungen, Bögen oder Ovoide in `PG(3,q)` als Spaltenlage. Ziel ist `δ₄ = o(q)`; `δ₄ ≤ c·q` mit kleinem `c` zählt auch.
2. **Code-Prüfung.** Für `q = 3, 4, 5, 7, 8, 9` aus der Familie `W_q` erzeugen und das Nebenklassen-Kriterium direkt prüfen (alle Ebenen, alle Nebenklassen). Pro `q` eine Zeile: `L(Λ)`, `|W|`, `δ₄`, Prüfergebnis. Liegt ein `W` unter einer Rekordschwelle, die Punktliste vollständig angeben.
3. **Einordnung, kurz.** Wächst `δ₄` in der Familie wie `√q`, wie `q` oder dazwischen? Welche Eigenschaft der Spaltenlage hilft, welche schadet?

**Abbruchregel.** Findest du nach einem ernsthaften Versuch keine Familie unter `2q`, liefere die beste Familie mit exakter Formel und benenne, woran die kleineren scheitern. Teilfrage 2 wird dadurch nicht verkürzt.

**Form.** Jede Aussage mit Status: Beweis, Skizze, Vermutung, widerlegt. Code vollständig und ausführbar beilegen, Rohausgabe unverändert. Am Ende eine Tabelle: Teilfrage | Ergebnis | Status.
