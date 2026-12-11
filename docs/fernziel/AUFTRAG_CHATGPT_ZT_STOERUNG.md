# Auftrag ChatGPT: Z-T unter Störung (Pilot)

**Lesebasis (Branch `claude/zt-moonshot`):**
- `docs/fernziel/claude/R3_TQ_WEG4_FABLE.md`: §0 (Notation), §4.1–4.2 (KV-U, KV-L mit Bedingungen 1–4, Z-T)
- `docs/fernziel/R3_TQ_SYNTHESE_2026-12-11_CLAUDE.md`: §11–12 (Nr. 57–59)
- `docs/fernziel/R3_TQ_ZT_EXAKT_CHATGPT.md`: Z-T-Messung `q = 3, 4`, Code zum Weiterverwenden

**Fernziel (Kontext):** ein Stabilitätssatz für lateinische Hyperwürfel (Z-T: `|T| − b = ω(b/q²)`, `b = q^{q−1}`), der auch für *fast* lateinische Hüllen gilt (KV-L), denn nur so folgt Lemma Z. Dieser Pilot prüft, ob die Kosten aus Z-T unter kleinen Störungen der Hülle erhalten bleiben oder sofort zusammenbrechen. Bricht er zusammen, ist Z-T kein Weg zu Lemma Z, und das wollen wir wissen, bevor wir Beweise versuchen.

**Ziel (eins):** Das minimale `s = |T| − b` messen, wenn die lateinische Hülle durch eine unabhängige Menge `P` mit kleinem Defekt ersetzt wird.

**Modell.** `q` fest, Raum `[q]^{q+1}`. Gesucht sind `T` und `P` mit:
- `T` trifft jede 2-Fläche (lochfrei im Sinn von §4.2, Bedingung 1 ohne Größenschranke).
- `P` ist unabhängig (keine zwei Punkte im Hammingabstand 1) und `|P| ≥ q^q − m`.
- `|T ∖ P| ≤ r`.
- Kein Punkt von `P` hat außer sich selbst einen Punkt von `T` im Abstand `≤ 1` (Bedingung 4).

`m = r = 0` mit `P` lateinisch ist genau Z-T (`q = 3`: `s_min = 4`). Ohne `P` ist `s = 0` möglich (perfekter Code), also kann `s_min(m, r)` zwischen 0 und dem Z-T-Wert liegen.

## Teilfragen

1. **Kontrolle.** `m = r = 0` muss für `q = 3` wieder `s_min = 4` ergeben. Gelingt das nicht, Modell korrigieren, bevor es weitergeht.
2. **`q = 3` exakt** (ILP/SAT): `s_min(m, r)` für `m ∈ {0, 1, 2, 3, 6, 9}` und `r ∈ {0, 1, 2, 3}` als Tabelle, dazu je Optimum `h(T)` (Hamminglöcher wie in §4.1). Für jeden Tabellenwert einen Zeugen `(T, P)` verlustfrei kodiert und mit getrenntem Prüfcode kontrolliert.
3. **`q = 4` nur Obergrenzen:** Mit Zeitlimit nach kleinen `s` suchen, für wenige Paare (z. B. `m ∈ {0, 16, 64}`, `r ∈ {0, 4, 16}`). Frage: Fällt `s` deutlich unter die Z-T-Obergrenzen (31 für `F₄`, 40 für `Z/4`), gar in die Nähe von `b/q² = 4`? Gefundene Zeugen prüfen.
4. **Lesart in höchstens fünf Zeilen:** Ab welchem Defekt `(m, r)` sinkt `s_min` merklich? Wirkt die Hülle robust oder brüchig? Nur Befund, keine Asymptotik behaupten.

## Regeln

- **Abbruch:** Ist `q = 3` für ein Paar nicht exakt lösbar, beste Lösung und Solver-Schranke angeben und kennzeichnen. `q = 4`: Zeitlimit je Lauf selbst wählen und angeben; danach aufhören, keine untere Schranke erzwingen.
- Kein Beweisversuch für allgemeines `q`.
- Code und unveränderte Rohausgabe mitliefern. Datei: `docs/fernziel/R3_TQ_ZT_STOERUNG_CHATGPT.md`.
