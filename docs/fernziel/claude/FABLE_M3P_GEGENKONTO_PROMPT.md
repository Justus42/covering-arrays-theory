Du arbeitest an einer offenen Frage über Covering Arrays auf der Diagonale `t = q`. Die beigefügten Dateien sind die vollständige Lesebasis; andere Quellen gibt es nicht. Erfinde keine Ergebnisse. Jede Aussage trägt einen Status: Beweis, Skizze oder Vermutung.

**Gegenstand.** `S ⊆ [q]^n`, `n = q+2`, trifft jede achsenparallele 2-Fläche, `d = |S| − q^q`. Untersucht werden Buchhaltungs-Relaxationen: Man schreibt für jede 2-Fläche ihre Kennzahlen vor und verlangt für jeden 3-Schnitt eine lochfreie lokale Menge, die diese Vorschrift erfüllt.
- **M3+:** Punktzahl `m` und beide Projektionsgrößen jeder 2-Fläche sind in allen `q` Schnitten durch sie gleich.
- **M3P:** zusätzlich die Projektionsmengen selbst.

Echte Arrays erfüllen M3P.

**Stand (in den Dateien belegt):**
- Unter M3+ gibt es Gegenkonten mit `d ≈ 4 q^{q−2}`: das Dreibein in deiner eigenen früheren Arbeit `R3_TQ_ITERATION_FABLE.md` sowie die Konten C und F.
- Unter M3P sind ausgeschlossen:
  - das Dreibein (N5),
  - das C-Konto (G3),
  - jedes Konto mit dem lokalen Größenmuster H2 aus `R3_TQ_M3P_NEIN_CHATGPT.md` (Zweierfläche, Pin, Singleton-Wände),
  - eine Sonderachsenbox mit gemeinsamer Projektionsregel,
  - reine Ein-Summen-Regeln (`R3_TQ_M3P_JA_CHATGPT.md`).
- Bewiesen ist unter M3+ nur `d ≥ (3 + 10⁻⁷) q^{q−2}` für sehr großes `q`.

**Aufgabe (eine).** Konstruiere ein vollständiges M3P-Konto mit `d = O(q^{q−2})` oder zeige, warum es nicht geht. Ausdrücklich offen sind zwei Wege:
- dichte Flächen, deren Projektionsmengen vom Sonderwert abhängen,
- Regeln, die von mehreren Summen oder Linearformen der fixierten Werte abhängen.

Ein Konto muss die Muster H2 und N5 vermeiden. Benenne zuerst in wenigen Sätzen, welche lokale Struktur das erzwingt.

**Lieferung.**
1. **Bauplan:** Flächentabelle mit Projektionsregel für jeden Flächentyp. Lokale lochfreie Zeugen für jeden 3-Schnitt-Typ, explizit als Punktlisten oder Formeln. Begründung, warum G3, H2 und N5 nicht greifen.
2. **Konto:** Überschussbilanz (`d` als Funktion von `q`) mit Konstante `d/q^{q−2}`.
3. **Alternative:** Scheitert der Bau, nenne das Hindernis als präzise Aussage mit Beweis oder Beweisskizze. Es soll über die schon bekannten Ausschlüsse hinausgehen.
4. **Abschluss:** ein Satz: Gegenkonto (Konstante), neues Hindernis (Reichweite) oder offen.

Höchstens zwei Baupläne, kein Code nötig. Prüfe deine Zeugen aber von Hand an `q = 9`, an mindestens einem Schnitt je Typ.
