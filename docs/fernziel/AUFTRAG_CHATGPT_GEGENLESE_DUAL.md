# Auftrag (ChatGPT): Gegenlese DUAL (Fable), nur Lemma F und Satz U

**Prüfgegenstand:** `docs/fernziel/claude/R3_TQ_DUAL_FABLE.md` §1.1, §1.3, §2.3 und P1, P5 in §3. **Lesebasis** (Branch `main`): `docs/fernziel/messung/SDP_RESTMENGE.md` §1 (Modell), `docs/fernziel/messung/SDP_RESTMENGE_2.md` (Werte), `docs/fernziel/R3_TQ_RESTMENGE_CHATGPT.md` §1 (Definition, FC-Lage).

**Ziel (eines):** Prüfen, ob **Satz U** (`SDP ≥ (1/12 − o(1))·q²`, die Drei-Punkt-SDP liefert nie weniger als einen konstanten Anteil von `q²`) und das geschlossene **Spektrum in Lemma F** stimmen.

## Teilfragen, in dieser Reihenfolge
1. Lemma D (Normalform des Duals): kurz auf Richtigkeit.
2. Lemma F: Formel für `K̂(u)`, `D`, `#K*`; **mit Code** per FFT für `q = 4, 5, 7, 8, 9` (P1).
3. Satz U: Konstruktion des primal zulässigen Punktes, Prüfung aller SDP-Bedingungen (auch M4, dort nur Skizze bei Fable) und der Asymptotik; **mit Code** P5 (`L_uni(q)`) für `q = 4, 5, 7, 8, 9` und Vergleich mit den SDP-Werten 8; 11,466; 23,077; 32,435; 27 (der uniforme Punkt muss darunter liegen).

**Abbruchregel:** Ein Durchgang, keine neuen SDP-Läufe außer P1 und P5. **Form:** Deutsch, Urteil je Teilfrage, Abnahmetabelle, Code und unveränderte Rohausgabe beilegen.
