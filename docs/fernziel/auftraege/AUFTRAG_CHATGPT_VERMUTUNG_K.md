# Auftrag ChatGPT: Vermutung K (Codes der Länge q+2, Mindestabstand 3)

**Repo:** github.com/Justus42/covering-arrays-theory, Branch `main`. Hintergrund: [Kriterium B](../claude/R3_TQ_KRITERIUM_B_FABLE.md) §5, [Abnahme](../R3_TQ_ZT_ABNAHME_CLAUDE.md) Nachtrag 26.

**Ziel:** Klären, was über `A_q(q+2, 3)` bekannt ist, also die größte Zahl von Wörtern eines `q`-nären Codes der Länge `q+2` mit Mindestabstand 3 (allgemein, nicht nur linear). Gesucht ist ein Hinweis, ob Vermutung K wahr ist: `q^q − A_q(q+2, 3) = ω(q^{q−1})`, oder gleichwertig, ob `A_q(q+2,3)/q^q` um mehr als `O(1/q)` unter 1 liegt.

## Teilfragen

1. **Literatur:**
   - Bekannte Werte und Schranken für `A_q(q+2, 3)` (Tabellen, z. B. Brouwer, Bogdanova u. a.). Prüfe insbesondere `A_3(5,3) = 18` und `A_4(6,3) = 164`.
   - Allgemeine obere Schranken über die Kugelpackungsschranke hinaus für Länge `n = q+2`, also eins über der Länge der perfekten Codes `q+1`.
   - Bekannte Konstruktionen nahe `q^q`.
   - Ist K bekannt, widerlegt oder offen?
2. **Delsarte-LP:**
   - Berechne die Delsarte-LP-Schranke (gerne auch mit Schrijver-Verschärfung, falls einfach) für `A_q(q+2, 3)`, `q = 3, 4, 5, 7, 8, 9`, soweit machbar.
   - Gib jeweils `(q^q − Schranke)/q^{q−1}` an.
   - Wächst diese Größe mit `q`?
3. **Vergleich:** Liegt Lemma 5a (`A ≤ q^{q+1}/(q+1)`) über oder unter dem LP?

**Abbruch:** Findet sich in der Literatur eine Konstruktion mit `q^q − A = O(q^{q−1})` für unbeschränkt viele `q`, dann ist K widerlegt. In dem Fall hör auf und berichte die Konstruktion.

**Lieferung:**
- Datei `docs/fernziel/R3_TQ_VERMUTUNG_K_CHATGPT.md` mit Quellen (DOI oder Link) und einer Tabelle: `q`, `q^q`, bekannte Werte und Schranken, LP-Schranke, Quotient.
- Code und unveränderte Rohausgabe.
