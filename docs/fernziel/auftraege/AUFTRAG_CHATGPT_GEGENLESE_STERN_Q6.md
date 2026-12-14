# Auftrag ChatGPT: Gegenlese Kodierung „Stern q=6“

**Repo:** github.com/Justus42/covering-arrays-theory, Branch `main`.

**Ziel:** Für Nr. 149 ([Stern q=6](../R3_TQ_STERN_Q6.md), siehe [Abnahme](../R3_TQ_ZT_ABNAHME_CLAUDE.md), Nachtrag 31) entscheiden: Beweist die UNSAT-Aussage des **vollen Modells** wirklich, dass es keinen lateinischen Würfel der Ordnung 6 mit einem 4-Flach gibt, das ein Kreuz enthält und `e_K = 5` hat? Die Rechnung ist mit `drat-trim` geprüft. Offen ist nur, ob Aussage und Kodierung übereinstimmen.

## Teilfragen

1. **Umformungen (§2a, b).** Sind die Bedingung `|W| = q²+q−1` und die Lesart „jede andere Gerade trägt genau einen Punkt“ sowie die Normierung korrekt hergeleitet, ohne die Allgemeinheit einzuschränken? Grundlage: Lemma K, [Schubfach 2](../claude/R3_TQ_SCHUBFACH2_FABLE.md) §5.
2. **Kodierung.** Lies `scripts/fernziel/stern_q6/stern_cnf.py`, Modell `voll`.
   - Kodiert es genau: lateinischer Würfel `λ`, das W-Bild (a), (b), das Kreuz und den Überschuss?
   - Fehlt eine Nebenbedingung, oder ist eine zu stark, sodass eine echte Lösung ausgeschlossen würde?
3. **Kontrollen.** Erzeuge die CNF für `q = 4, 5` (`--modell voll`) und prüfe sie mit einem kleinen Löser, falls verfügbar, auf UNSAT. Prüfe außerdem eine Positivkontrolle (`--nur-W`, `q = 5`) auf SAT.
   - Ist eine erfüllende Belegung vorhanden, prüfe sie unabhängig gegen die Definition.

**Abbruch:** Findest du in 2 eine zu starke Nebenbedingung, hör auf und beschreibe sie.

**Lieferung:**
- Datei `docs/fernziel/R3_TQ_GEGENLESE_STERN_Q6_CHATGPT.md` mit einer Tabelle: Aussage, Urteil, vorgeschlagene Belegart.
- Code und unveränderte Rohausgabe.
