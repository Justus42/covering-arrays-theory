# Auftrag ChatGPT: Gegenmodell gegen KV-H unter Minimalität

**Lesebasis:** Branch `claude/synthese-kv`, Dateien `R3_TQ_SYNTHESE_2026-12-11_CLAUDE.md` §§5–6, `R3_TQ_BRUECKE_TILING_CHATGPT.md` (Notation dort übernehmen: `n = q+1`, `b = q^{q−1}`, `N = b + s`, `h`, `E = h + q²s`).

**Ziel (eins):** Entscheiden, ob die bekannte Schranke `h ≤ (qJ + q)s` für **inklusionsminimale** 2-flächenlochfreie `T ⊆ [q]^{q+1}` im billigen Fenster `s ≤ C₀ b/q²` im Wesentlichen scharf ist. Ein Gegenmodell mit `h ≥ c·q·b` (für eine feste Konstante `c > 0` und unendlich viele `q`) widerlegt KV-H als Hebel (nicht Lemma Z).

## Teilfragen

1. **Exakte Kleinfälle (Messung).** Für `q = 3` (und `q = 4`, soweit machbar): maximiere `h` über alle inklusionsminimalen lochfreien `T` mit `|T| = b + s`, `s = 1, 2, 3, …` bis zur Grenze der Rechenbarkeit (ILP oder SAT; Minimalität über Hilfsvariablen „Punkt p hat eine private Fläche“). Gib für jedes `s` das Maximum, ein Zeugen-`T` (verlustfrei kodiert) und die Quotienten `h/(q³s)` und `h/(qb)` an. Zum Vergleich auch das Maximum ohne Minimalitätsbedingung.
2. **Konstruktion (Beweis oder klar benannte Lücke).** Versuche eine Familie für allgemeines `q` (Primzahlpotenz reicht): z. B. perfekten Code `C` lokal ersetzen (Punktmenge `R` entfernen, Reparaturmenge `A` hinzufügen, `s = |A| − |R|`), Switching-Komponenten wie bei nichtlinearen perfekten Codes, oder Nebenklassen-Verklebung. Gesucht ist `h / s` von der Ordnung `q³` bei minimalem `T`. Wenn die Konstruktion nur `h/s = O(q²)` oder kleiner erreicht, benenne die strukturelle Ursache.

## Regeln

- Keine Annahme von Linearität oder Mindestabstand für `T`.
- Lochfreiheit = jede 2-Fläche getroffen (nicht Radius-1-Überdeckung).
- **Abbruch:** Wenn Teilfrage 1 für `q = 4` nicht rechenbar ist, nur `q = 3` liefern und das sagen. Wenn Teilfrage 2 nach einem ernsthaften Versuch keine Familie mit `h/s = Ω(q³)` ergibt, die beste erreichte Ordnung und die Hürde angeben und aufhören. Keine Konstantenjagd.
- Code und unveränderte Rohausgabe mitliefern. Datei: `R3_TQ_KVH_GEGENMODELL_CHATGPT.md`.
