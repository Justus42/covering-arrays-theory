# Abnahme: KOMPLEMENT-GLOBAL (ChatGPT) — 09.12.2026

- **Lieferung:** [`R3_TQ_KOMPLEMENT_GLOBAL_CHATGPT.md`](R3_TQ_KOMPLEMENT_GLOBAL_CHATGPT.md), unverändert, SHA-256 `888bf65fdc14826b…`, liest `main` @ `a9efada`.
- **Prüfer:** Claude (Orchestrator), nicht Autor.
- **Prüfung:** Kernschritte von Hand. Eigener Code: [`abnahme_komplement_global_check.py`](../../scripts/fernziel/ideen/abnahme_komplement_global_check.py), Ausgabe [`ideen/ABNAHME_KOMPLEMENT_GLOBAL_AUSGABE.txt`](ideen/ABNAHME_KOMPLEMENT_GLOBAL_AUSGABE.txt). Liefercode nicht ausgeführt.

| Teil | Aussage | Prüfung | Status |
|---|---|---|---|
| Rahmen | exakt `W_F + D_F + Σ_{V} t(p) = Σ_{F′} m_{F′} ≥ q(q−1)`; daraus Astras Lemma | von Hand: Fußpunkt-Bijektion, `L_i`, `L_j` über `V` leer | **B** |
| W1 | `w_G ≤ q·m(a+b−2) ≤ 2q²(m−1)` | von Hand: Rekonstruktion aus `(x, k, h, Festwert)`, beide Fälle `m ≤ q`, `m ≥ q` | **B** |
| W2 | K2: `Σ W_F / (Jd) = q²`, Faktor `q²` unvermeidlich | eigener Code: 9 bzw. 16 bei `q = 3, 4` | **B** |
| R1–R3 | `c(p) ≤ C(n−t, 2)`; `X − G = Σ (t−1)_+`; Geradenlast `O(q³)`; Extrembeispiele (a), (b) echt | von Hand; eigener Code: Beispiel (a) `t(0) = 2`, `c(0) = C(q,2)` | **B** |
| K1 | globale Ungleichung als Untergrenze für `d` **leer**: `ℓ_F ≤ q·m_F(a_F + b_F − 2)` | von Hand (`m ≥ 3`, `a + b ≥ 4`); eigener Code: gilt an jeder schweren Fläche von K2 und der beiden Arrays | **B** |
| K2/K3 | `(q−1)B ≤ (q+1)d + X`, also `d/q^{q−2} ≥ q²(q−1)/(q+1+Jē)` mit `ē = X/(Jd)` | von Hand aus Q4 (`Z = qJd − X`) | **B** |
| K4 | `ē ≤ s̄` (überschussgewichtetes `min(a,b)`); `s̄ = o(q)` ⇒ `ω` | von Hand: `ab − m ≤ (s−1)m ≤ s(m−1)` | **B** |
| Behrend | mit der bedingten Aussage verträglich | von Hand | **B** |

**Urteil:** richtig. Für die Frage ist das Ergebnis negativ: **Astras Ansatz 1 ist als Weg zu `ω` erledigt.** Die Wandkapazität jeder schweren Fläche deckt schon ihre eigene Forderung, also bleibt global nichts übrig.

**Was bleibt, ist eine scharfe Umformulierung der Frage (K3/K4).**
- `ω` folgt, sobald der Überschuss sich auf „dünne“ Flächen konzentriert (`s̄ = o(q)`).
- Umgekehrt verlangt `d ≤ C·q^{q−2}`, dass `ē ≥ (2/C − o(1))·q`. Ein Array mit `d = O(q^{q−2})` müsste seinen Überschuss also zu einem festen Anteil auf **effiziente Flächen mit Projektionen der Größe `Θ(q)`** legen.
- Satz T schließt das für konzentrierte Bauweisen aus (Schichten, Boxen: `Ω(q^{q−1})`). Offen sind nur **verstreute effiziente Flächen**. Das ist dieselbe Lücke wie in der Übergabe („verstreute schwere Gitter“) und der E-Zweig der Sichtung, jetzt aber als präzise Bedingung.

**Neue Messung** (eigener Code):

| Array | `ē` | `s̄` | K3-Schranke für `d/q^{q−2}` | tatsächlich |
|---|---|---|---|---|
| `CA(340;4,6,4)` | `841/420 ≈ 2,002` | 2,062 | 1,37 | 5,25 |
| `CA(4250;5,7,5)` | `158/63 ≈ 2,508` | 2,508 | 1,70 | 9 |

Bei beiden Arrays ist `ē ≈ q/2`, also nicht `o(q)`. Die bekannten Bauarten tragen ihren Überschuss auf effizienten Flächen.

## HANDOVER

```
HANDOVER
run: ABNAHME-KOMPLEMENT-GLOBAL (09.12.2026)
branch: claude/abnahme-komplement-global-1209
result: Lieferung B; Astra 1 als Weg zu omega erledigt (globale Ungleichung leer); bedingt: s_bar = o(q) => omega (K3/K4); offen: verstreute effiziente Flaechen; Messung e_bar ~ q/2 an q = 4, 5
evidence: Handpruefung; eigener Code abnahme_komplement_global_check.py (K2, Beispiel a, Leere, e_bar)
verified: verifiers/ unveraendert (sha256sum -c 3/3, git diff main leer)
unverified: Liefercode nicht ausgefuehrt
deviations: keine
next: Zielsatz E (verstreute effiziente Flaechen) als Auftrag, Vorschlag Fable
```
