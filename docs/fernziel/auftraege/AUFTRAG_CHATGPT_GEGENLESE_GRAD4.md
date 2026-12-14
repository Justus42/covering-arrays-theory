# Auftrag ChatGPT: Gegenlese Grad 4 (Claude Code)

**Repo:** github.com/Justus42/covering-arrays-theory, Branch `main`.

**Ziel:** Für Nr. 118 aus [Grad 4](../claude/R3_TQ_GRAD4_CLAUDECODE.md) (`q = 4`: `δ ≥ 19` für echte blockierende `W` in `A_4`; siehe [Abnahme](../R3_TQ_ZT_ABNAHME_CLAUDE.md), Nachtrag 21) entweder Belegart B oder ein konkreter Fehler.

## Teilfragen

1. **Relaxation (§§1–2 des Berichts).** Liefert jede echte 0/1-Menge `W` einen zulässigen Punkt des symmetrisierten Programms? Zu prüfen sind:
   - die Momente `y(S)` über Bahnen von Mengen mit höchstens 4 Punkten,
   - die Gruppe (Translationen, `S_{q+1}`, Skalare, Galois),
   - die Blockzerlegung nach Formenbahnen,
   - die Lokalisierung `Σ_ℓ x − 1 ≥ 0`,
   - die Gleichungen.
2. **Zertifikat (`scripts/fernziel/grad4/cert.py`).**
   - Ist die Schlussregel `φ_0 + Σ_{u>0} max(φ_u, 0) < 0 ⇒ unzulässig` korrekt? Begründe dazu `0 ≤ y_u ≤ 1` für Bahnmomente von 0/1-Lösungen, auch bei Bahnmitteln.
   - Ist jeder duale PSD-Block exakt PSD, und wird alles in exakter Arithmetik summiert?
   - Wenn es machbar ist (etwa 6 min je Lauf, `pip install scs`), führe `python3 -u cert.py 4 15` aus, besser auch `4 18`. Vergleiche mit `roh/`.
3. Die Messungen ohne Zweiwertigkeit (Nr. 119) nur auf Plausibilität prüfen, nicht nachrechnen.

**Abbruch:** Ist Teilfrage 1 oder die Schlussregel in 2 falsch, hör dort auf und berichte.

**Lieferung:**
- Datei `docs/fernziel/R3_TQ_GEGENLESE_GRAD4_CHATGPT.md` mit einer Tabelle: Aussage, Urteil, vorgeschlagene Belegart.
- Code und unveränderte Rohausgabe, wo du rechnest.
