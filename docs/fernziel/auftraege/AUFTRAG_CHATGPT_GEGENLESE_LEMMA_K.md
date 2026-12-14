# Auftrag ChatGPT: Gegenlese Lemma K und Lemma K′

**Repo:** github.com/Justus42/covering-arrays-theory, Branch `main`.

**Ziel:** Entweder Belegart B oder ein konkreter Fehler für:
- **Nr. 148:** Lemma K, [Schubfach 2](../claude/R3_TQ_SCHUBFACH2_FABLE.md) §5.2. Ein 4-Flach mit Kreuz und `e_K = q−1` erzwingt einen Stern; in Gruppenhüllen ist das unmöglich.
- **Nr. 154:** Lemma K′, [Stufe 4](../claude/R3_TQ_STUFE4_FABLE.md) §5. Das volle Kreuz im 4-Flach einer abelschen Gruppenhülle kostet `≥ (3/2)(q−1)`; der Teil `e ≥ 2(q−1) − z` gilt in jeder lateinischen Hülle.

Teil 1 von Lemma K hast du in der [Gegenlese Stern q=6](../R3_TQ_GEGENLESE_STERN_Q6_CHATGPT.md) §2.1 schon geprüft. Offen sind Teil 2 und der Gruppenteil (Teil 3), einschließlich des Falls einer nichtabelschen Gruppe.

## Teilfragen

1. **Lemma K, Teil 2:** Permutationsmatrizen `P_d` mit allen `q` Farben.
2. **Lemma K, Teil 3:**
   - die Umbenennung `z_i` und der Widerspruch über `(β, β^{−1})`,
   - insbesondere die Bemerkung zur Lage der gemeinsamen Koordinate im nichtabelschen Produkt.
3. **Lemma K′:** beide Schranken und die Definition von `z`.

**Abbruch:** Ist Teil 3 von Lemma K falsch, hör dort auf und berichte.

**Lieferung:**
- Datei `docs/fernziel/R3_TQ_GEGENLESE_LEMMA_K_CHATGPT.md` mit einer Tabelle: Aussage, Urteil, vorgeschlagene Belegart.
- Code und unveränderte Rohausgabe, wo du rechnest, z. B. Kontrollen an `Z_5` und `Z_7` oder an einer nichtabelschen Gruppe der Ordnung 6.
