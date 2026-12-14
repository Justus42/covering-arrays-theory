# Auftrag (ChatGPT): Literatursuche zur Restmenge `M(Λ)` und zu Drei-Punkt-Schranken

**Lesebasis** (Repo `Justus42/covering-arrays-theory`, Branch `main`): `docs/fernziel/R3_TQ_RESTMENGE_CHATGPT.md` §1 (Definition), `docs/fernziel/messung/SDP_RESTMENGE.md` §1 und §4 (Modell, Zahlen), `docs/fernziel/R3_TQ_RESTMENGE_SCHRANKE_ABNAHME_CLAUDE.md`.

**Objekt.** `V = F_q^4`, `q + 2` Punkte `Λ` in `PG(3,q)` (Rang 4, keine drei kollinear), `K` = Vereinigung der `J = binom(q+2,2)` Ebenen `U_ij = ⟨λ_i, λ_j⟩`. `M(Λ)` = größtes `R ⊆ V` mit `(R − R) ∩ K ⊆ {0}`; gleichwertig: Jede Projektion `V → V/U_ij` ist auf `R` injektiv. Bekannt: `M ≤ q² − 2q + 3`; exakt `M = 8, 9, 27` bei `q = 4, 5, 9` (Kubik-Lagen); Drei-Punkt-SDP gibt etwa `0,46–0,50 q²`.

**Ziel (eines):** Herausfinden, ob dieses Objekt oder ein gleichwertiges in der Literatur vorkommt, und welche Schranken dafür bekannt sind.

## Teilfragen, in dieser Reihenfolge

1. **Gleichwertige Objekte.** Mengen in `AG(n,q)`, die jede Nebenklasse mehrerer gegebener Unterräume höchstens einmal treffen (gemeinsame partielle Transversalen, „mutually orthogonal“ Projektionen, Codes mit verbotenen Differenzen, unabhängige Mengen in Cayley-Graphen `Cay(F_q^n, K)`). Insbesondere: Sekantenebenen einer Normkurve oder eines Bogens.
2. **Schranken.** Bekannte obere Schranken für solche unabhängigen Mengen: Delsarte/Lovász-Theta, Schrijver-Drei-Punkt-SDP (Schrijver 2005; de Klerk–Pasechnik; Bachoc–Vallentin; Gijswijt), Polynommethode, Richtungssätze (Rédei, Blokhuis, Ball). Gibt es eine Schranke der Form `(1 − c)q²` oder eine Konstruktion mit `q² − o(q²)`?
3. **Explizite Duale.** Gibt es Arbeiten, die für eine Familie von Cayley-Graphen über `F_q^n` eine explizite (analytische) Lösung der Drei-Punkt-SDP oder ihrer Dualen angeben?

**Abbruchregel:** Höchstens etwa 15 Quellen sichten; nach Teilfrage 3 Schluss. Nichts beweisen, nichts rechnen.

**Form:** Deutsch. Je Teilfrage die einschlägigen Quellen (Autor, Jahr, Titel, DOI oder arXiv-Nummer) mit je einem Satz, was sie zu unserem Objekt sagen, und ob sie im Original gelesen oder nur aus Zusammenfassungen erschlossen wurden. Am Ende: am nächsten verwandte Arbeit und eine Einschätzung, ob `M(Λ)` neu ist.
