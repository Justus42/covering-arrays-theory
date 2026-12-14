# Auftrag ChatGPT: Gegenlese Satz T und Flächenmodell (Fable)

**Repo:** github.com/Justus42/covering-arrays-theory, Branch `main`.

**Ziel:** Entweder Belegart B für §3 von [Z-T rangunabhängig](../claude/R3_TQ_ZT_RANGUNABHAENGIG_FABLE.md) oder ein konkreter Fehler mit Gegenbeispiel bzw. Korrektur.

Definitionen von `X(f)`, `m(f)`, `θ`, `J_N` und die Schattenungleichung (Nr. 86) stehen in [Rang 7 Struktur](../claude/R3_TQ_RANG7_STRUKTUR_FABLE.md) und deiner [Gegenlese Z7](../R3_TQ_GEGENLESE_Z7_CHATGPT.md).

## Teilfragen

1. **Satz T, Schritte 1–4.**
   - Gilt `Σ m²X ≥ θ𝔅` aus der Schattenungleichung?
   - Gilt `𝔅_L ≥ 𝔈/2` mit `L = 2κ`?
   - Stimmt die Restrechnung?
2. **Folgerung im Fenster.**
   - Sind die Konstanten korrekt: `κ ≤ C₀`, `θ ≥ 8κ` für `q ≥ 8C₀²`?
   - Stimmt die Schranke `q^{6−d}/(16C₀³)`?
   - Stimmt die Zählung „weniger als `q²/(9C₀³) − 1` schwere Formen ⇒ Fenster leer“?
3. **§4 Flächenmodell**, nur wenn 1 und 2 stehen.
   - Hat `a·e_{l₁}^* + b·e_{l₂}^* + t·f_v` für `t ≠ 0` höchstens 6 Kollisionen?
   - Liegen `q²(q−1)` Formen in `J_7`?
   - Tragen die Kreuzungsschritte 1–5?

Rechne kleine Fälle, wo es hilft, zum Beispiel die Kollisionszahl für `q = 7, 11`. Liefere dazu Code und die unveränderte Rohausgabe.

**Abbruch:** Hat Teilfrage 1 eine Lücke, die du nicht schließen kannst, hör dort auf und berichte.

**Lieferung:**
- Datei `docs/fernziel/R3_TQ_GEGENLESE_SATZ_T_CHATGPT.md`, darin eine Tabelle mit Aussage, Urteil und vorgeschlagener Belegart.
- Pro Mangel ein Satz mit Korrekturvorschlag.
