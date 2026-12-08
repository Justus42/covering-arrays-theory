# Auftrag B2 (ChatGPT): Flächentreue Kopplung gegen das Scheinkonto auf der Diagonale `t = q`

**Ziel (eines):** Entscheiden, ob die schwächste Kopplung über Schnitte hinweg die Methodengrenze `c*_M3 ≤ 1` bricht. Die Kopplung heißt: Kennzahlen jeder 2-Fläche stimmen in allen Schnitten überein.

**Rahmen.** Repo `Justus42/covering-arrays-theory`, `main`, Bezeichnungen wie in der Lesebasis. Lesebasis unter `docs/fernziel/`:
- `R3_TQ_3D_REICHWEITE_CHATGPT.md`: §4.1 (M3), §4.3 (Scheinkonto R9)
- `R3_TQ_M3_KONSTANTE_CHATGPT.md`: §1.3 (`S_2`), §3 (Scheinkonto M25–M29)
- `R3_TQ_SCHEINKONTO_PRUEFUNG_CLAUDE.md`: Abschnitt „Was die Prüfung nicht zeigt“
- `R3_TQ_M3_GERADEN_ABNAHME_CLAUDE.md`

Keine Literaturrecherche, keine Repo-Änderung. Parallel läuft ein unabhängiger Auftrag A2 (M3 abschließen); nicht darauf eingehen.

**Definition M3+.** M3 und zusätzlich: Jede 2-Fläche `F` hat feste Kennzahlen `(m_F, a_F, b_F)`, wobei `a_F, b_F` nach den beiden Achsen geordnet sind. Jeder der `q` Schnitte, die `F` enthalten, zeigt `F` mit genau diesen Kennzahlen.
- **Einordnung (Skizze Claude, bitte kurz prüfen):** Verlangt man statt der Kennzahlen die exakte Punktmenge je Fläche, erhält man eine echte Menge `A ⊆ [q]^n`, also das Originalproblem. Zwei Flächen durch denselben Punkt mit disjunkten Orientierungen `{i,j}` und `{k,l}` sind über die Fläche `{i,k}` verbunden. M3+ liegt dazwischen.
- **Folge:** Echte Arrays erfüllen M3+. Jede in M3+ bewiesene Untergrenze gilt also für echte Arrays.

**Ausgangslage (Skizze Claude).** Das Scheinkonto mit `S_2` hat drei Flächentypen: partielle Permutationen der Größe `q − 1`, 2-Punkt-Flächen mit `m = a = b = 2` und Singletons.
- Für `q ≥ 4` kommen 2-Punkt-Flächen nur in der Zweierrolle eines aktiven Schnitts vor.
- Unter M3+ müssen deshalb **alle** `q` Schnitte durch jede Fläche, die kein Singleton ist, aktiv sein, und zwar in passender Rolle.
- Die Inzidenzen gehen zahlenmäßig auf: 2-Punkt-Flächen beidseitig `qJd/3`, partielle Permutationen beidseitig `2qJ a_*/3`. Bloßes Zählen schließt das Konto also nicht aus.
- Aktive Schnitte bilden über gemeinsame Flächen abgeschlossene Familien. Ob solche Familien mit der Dichte `a_*/M ~ 3/q²` und den Rollen widerspruchsfrei existieren, ist offen.

**Teilfragen (zwei):**
1. **Realisierbarkeit.** Ist das `S_2`-Konto in M3+ realisierbar, oder irgendein M3+-Konto mit Quote `(Z + G + qP_1)/(qJd) ≤ 1/3 + O(1/q)`? Genau eine der beiden Antworten ist zu liefern:
   - **(Ja)** eine Konstruktion: aktive Schnitte, Rollen und Kennzahlen je Fläche, konsistent in allen Schnitten, dazu die globalen Konten wie in M25–M28;
   - **(Nein)** ein Beweis des Hindernisses, etwa über die Abgeschlossenheit der aktiven Familien, die Rollenverteilung oder die fehlenden Werte der partiellen Permutationen.

   Prüfe dieselbe Frage kurz für die Konten mit `S_1` (R9) und mit Muster (6) (Auftrag B).
2. **Nur bei Nein: quantitativ.** Leite in M3+ eine Untergrenze `γ ≥ 1/6 + η` mit explizitem `η > 0` her, oder besser eine stärkere Ordnung. Sie gilt dann für echte Arrays. Gib die Folgerung für `Δ(q, q+2, q)`, mindestens asymptotisch.

**Prüfpflicht.** Jede M3+-Aussage muss für echte Mengen gelten. Prüfe sie daher an `C_lin`, am Paritätszeugen K2 und an den Messwerten `(4,6,4)`, `(5,7,5)` aus `R3_TQ_KONSTANTE_ORDNUNG_ABNAHME_CLAUDE.md`. Ein lokales Lemma darf keinen der Zeugen `S_0`, `S_1`, `S_2` und Muster (6) verbieten; verbieten darf nur die Kopplung.

**Abbruchregel.** Ein Durchgang. Ist Teilfrage 1 dann nicht entschieden, gehe nicht zu Teilfrage 2. Liefere stattdessen die Struktur der aktiven Familien, so weit erreicht, und die entscheidende offene Teilfrage in einem Satz.

**Lieferung.** Eine Markdown-Datei `R3_TQ_FLAECHENTREU_CHATGPT.md`. Jede Aussage trägt einen Status: Beweis, Skizze oder Vermutung. Am Ende ein Satz: Ja, Nein oder offen zu Teilfrage 1, und gegebenenfalls das neue `γ` mit der Folgerung für `Δ`.
