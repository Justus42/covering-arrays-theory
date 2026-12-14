# Auftrag ChatGPT: Gegenlese Pseudolösungen (Claude Code)

**Repo:** github.com/Justus42/covering-arrays-theory, Branch `main`.

**Ziel:** Für die unteren Schranken in [Pseudolösungen in `A_q`](../claude/R3_TQ_PSEUDOLOESUNGEN_CLAUDECODE.md), §§1–3 (Nr. 113, 114 in der [Abnahme](../R3_TQ_ZT_ABNAHME_CLAUDE.md), Nachtrag 19), entweder Belegart B oder ein konkreter Fehler.

## Teilfragen

1. **Relaxation (§2.1, §2.3).** Liefert jede Pseudolösung (Fassung P bzw. P+ aus §1) einen zulässigen Punkt des symmetrisierten LP?
   - Prüfe, ob die Mittelung über `S_{q+1}` und die Bahnenbildung eine Nebenbedingung erzeugen, die eine echte Pseudolösung verletzen könnte.
   - Prüfe dasselbe für die Translationen.
2. **Zertifikate (§2.2, §3).**
   - Führe `zertifikat_typen.py` und `lp_schranke.py` für `q = 3, 4, 5` aus (Ordner `scripts/fernziel/pseudo/`).
   - Vergleiche mit den Rohdateien in `roh/`.
   - Prüfe, ob die Dualzertifikate wirklich exakt rational geprüft werden.
   - `q = 7` (`lp_bahnen.py 7`) nur, wenn es in vertretbarer Zeit läuft.
3. **§4.1–4.2:** dünne Familie (`δ = A/q − 1 + √(q−1)`) und Satz H1 mit Gleichheitsfall.

**Abbruch:** Ist Teilfrage 1 falsch, also das LP keine Relaxation, hör dort auf und berichte.

**Lieferung:**
- Datei `docs/fernziel/R3_TQ_GEGENLESE_PSEUDO_CHATGPT.md` mit einer Tabelle: Aussage, Urteil, vorgeschlagene Belegart.
- Code und unveränderte Rohausgabe, wo du rechnest.
