# Auftrag Fable: Rang 7 gewichtet – Energie statt Anzahl

**Lesebasis (mitgeschickt):**
- `docs/fernziel/R3_TQ_MOONSHOT_TOMOGRAPHIE_CHATGPT.md` – Satz FT (§1, §4)
- `docs/fernziel/R3_TQ_RANG7_MOMENT_CHATGPT.md` – §0, §2, §3 (Gegenfamilie „zwei windschiefe Geraden“)
- `docs/fernziel/R3_TQ_ZT_ABNAHME_CLAUDE.md` – Nr. 71–75
- `docs/fernziel/R3_TQ_RANG6_CHATGPT.md` – §1 (Reduktion), §3–4 (Zylinder, Kodimension 2)

**Fernziel (Kontext):** Stabilitätssatz für lateinische Hyperwürfel (Z-T, dann KV-L). Stand: Z-T für periodische `T` bis Rang 6 (H, FT). Rang 7: FT gibt nur eine Konstante. Der ungewichtete Weg (`P(m < h) = o(1/q)`) ist durch die Gegenfamilie Nr. 73 widerlegt. Parallel liest ChatGPT FT-R gegen; das ist nicht Teil dieses Auftrags.

**Ausgangspunkt.** `H = F_q^6`, `A = q⁵`, Fenster `δ ≤ C₀q³`. Aus FT: `E X = S ≈ A`, `X ≤ δ²`, `E(mX) ≤ k(q−1)δ/q`. Aufspaltung: `S ≤ E[X·1_{m<h}] + k(q−1)δ/(qh)`. Rang 7 fällt, wenn `E[X·1_{m<h}] = o(A)` für festes `h`. Die Anzahl der seltenen Frequenzen ist dafür zu groß (Nr. 73); offen ist, ob die **Energie** dort klein sein muss.

**Ziel (eins):** Entscheiden, ob `E[X·1_{m<h}] = o(A)` im Rang-7-Fenster gilt, zuerst an der Lage aus Nr. 73.

## Teilfragen

1. **Gegenlage Nr. 73 zuerst.** Die seltenen Frequenzen dort haben eine klare Struktur (`a = b ≠ 0`, `c ∉ aS`, …). Auf welchen Richtungen `v` liegen sie, und wie viel der Energie `A·Σ_ℓ E_v(ℓ)²` kann ein `W` mit kleinem `δ` auf diesen Teil von `v^⊥` legen? Gibt es dort eine Konstruktion von `W` mit `δ = O(q³)`, also ein Gegenmodell zu Z-T in Rang 7? Oder ein Grund, warum nicht?
2. **Allgemein:** eine Schranke für `E[X·1_{m<h}]`, die über die Geradendefekte `E_v` läuft (z. B. Energie von `E_v` auf Unterräumen von `(H/v)*`, Ausnutzen von `0 ≤ E_v ≤ q−1`), oder ein Hindernis.
3. **Einordnung (höchstens zehn Zeilen):** Was hieße das Ergebnis für Rang 8 und für den vollen Rang?

## Regeln

- **Abbruch:** Ist nach Teilfrage 1 ein Gegenmodell gefunden, ist das der Hauptbefund: sorgfältig prüfen, Teilfrage 2 weglassen. Ist weder Satz noch Gegenmodell in Reichweite, Stelle angeben und aufhören.
- Kein FT-R, kein KV-L. Untergrenzen nie aufrunden. Mit „Skizze“ markieren, was nicht vollständig nachgerechnet ist.
- **Form:** Ganz oben ein Kopf mit einer Ergebnistabelle (Teilfrage | Ergebnis | vorgeschlagene Belegart | Stelle), darunter die Begründungen. Deutsch.
