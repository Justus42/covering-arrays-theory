# Auftrag Fable: Rang 7 über eine Strukturdichotomie

**Lesebasis (mitgeschickt):**
- `docs/fernziel/R3_TQ_MOONSHOT_TOMOGRAPHIE_CHATGPT.md` – Satz FT
- `docs/fernziel/claude/R3_TQ_RANG7_GEWICHTET_FABLE.md` – Lemma S, Satz G, Prüflagen (deine Lieferung)
- `docs/fernziel/R3_TQ_GEGENLESE_RANG7G_CHATGPT.md` – Gegenlese dazu (alles B, eine Präzisierung zu Nr. 76)
- `docs/fernziel/R3_TQ_RANG7_MOMENT_CHATGPT.md` – §2 (exakte Formel für das vierte Moment), §3 (Gegenfamilie)
- `docs/fernziel/R3_TQ_ZT_ABNAHME_CLAUDE.md` – Nr. 71–79

**Fernziel (Kontext):** Stabilitätssatz für lateinische Hyperwürfel (Z-T, dann KV-L). Stand: Z-T für periodische `T` in `F_q`-linearer Hülle bis Rang 6; Rang 7 offen.

**Beobachtung, die den Auftrag trägt.** Die beiden Lagen, an denen der Zählweg scheitert (Nr. 73, `F₂`-verdreht), haben viele Richtungen in kleinen Unterräumen. Genau dort ist Lemma S billig. Wo keine solche Konzentration vorliegt, sollten die Indikatoren `1_{f(v)=0}` fast unabhängig sein und höhere Momente von `m` kontrollierbar.

**Ziel (eins):** Z-T in Rang 7 (`H = F_q^6`, `A = q⁵`, Fenster `δ ≤ C₀q³`) über eine Dichotomie beweisen, oder die Stelle benennen, an der sie bricht.

**Gesucht** ist eine Aussage der Form: Für jede zulässige Lage `C` gilt eine der beiden Alternativen.
- **(I)** Die Frequenzen mit `m < h` lassen sich durch Scheiben `U_i` mit `Σκ_{U_i} = o(q²)` überdecken (Satz G mit Lemma S).
- **(II)** Die Richtungen sind „unkonzentriert“. Dann gilt `P(m < h) = o(1/q)` über das vierte oder ein höheres Moment (Formel aus Rang 7 Moment §2: Abhängigkeiten nur über kollineare Tripel, koplanare Quadrupel usw.).

Mischformen sind erlaubt, etwa die konzentrierten Teile mit Lemma S abschneiden und den Rest mit Momenten behandeln.

## Teilfragen

1. **Konzentrationsmaß.** Welche Größe von `D` (z. B. maximale Richtungszahl in Unterräumen der Dimension 2, 3, 4, 5) trennt die beiden Fälle? Prüfe die Kandidaten an Nr. 73 und der `F₂`-verdrehten Lage.
2. **Fall (II):** Schranke für die abhängigen Tripel und Quadrupel bei kleinem Konzentrationsmaß, und daraus `P(m < h) = o(1/q)`.
3. **Fall (I):** günstige Überdeckung der Frequenzen mit kleinem `m` bei großem Konzentrationsmaß, mit Kosten aus Lemma S.
4. **Zusammensetzen** zu Z-T in Rang 7, oder Hindernis: eine Lage, die weder (I) noch (II) erfüllt. Eine solche Lage zuerst ernsthaft suchen.

## Regeln

- **Abbruch:** Ist eine Lage gefunden, die beide Alternativen verletzt, ist sie der Hauptbefund: sorgfältig begründen, aufhören. Ist weder Beweis noch Hindernis in Reichweite, Stelle angeben und aufhören.
- Nur Rang 7, nur `F_q`-lineare Hülle. Kein FT-R, kein KV-L, kein voller Rang.
- Untergrenzen nie aufrunden. Mit „Skizze“ markieren, was nicht vollständig nachgerechnet ist.
- **Form:** Ganz oben ein Kopf mit einer Ergebnistabelle (Teilfrage | Ergebnis | vorgeschlagene Belegart | Stelle), darunter die Begründungen. Deutsch.
