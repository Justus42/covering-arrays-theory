# Abnahme: Aufträge O (Kombination M+N) und P (Gegenlese N), ChatGPT — 09.12.2026

- **Lieferungen** (unverändert abgelegt, beide lesen `main` @ `0717bce`):
  - [`R3_TQ_KOMBINATION_MN_CHATGPT.md`](R3_TQ_KOMBINATION_MN_CHATGPT.md) (O), SHA-256 `5f58018ed97420e7…`
  - [`R3_TQ_GEGENLESE_N_CHATGPT.md`](R3_TQ_GEGENLESE_N_CHATGPT.md) (P), SHA-256 `b44ddab1ff732b9b…`
- **Prüfer:** Claude (Orchestrator). Einschränkung bei O: Die Kette und die Vorschauwerte stammen von mir (Abnahme M/N). Meine Prüfung von O ist deshalb nicht ganz unabhängig.
- **Prüfung:**
  - Alle Schritte von O von Hand.
  - P gegen meine eigene Handprüfung von N gelesen.
  - Eigener Code: [`abnahme_o_p_check.py`](../../scripts/fernziel/ideen/abnahme_o_p_check.py), Ausgabe [`ideen/ABNAHME_O_P_AUSGABE.txt`](ideen/ABNAHME_O_P_AUSGABE.txt).
  - Liefercode nicht ausgeführt.

## O: `Δ ≥ 3,01·q^{q−2}` für `q ≥ 48559` (echte Arrays)

| Teil | Aussage | Prüfung | Status |
|---|---|---|---|
| O1 | Restkontrolle M4a mit `e = 12/Q` | von Hand: `y_C ≥ e − 12/q ≥ 0` aus D3′ für jeden aktiven Schnitt (`q ≥ Q ≥ 4592`); `Z_C ≤ qk_Cρ_C` | **B** |
| O2 | `(4+θ_N)b ≥ θ_N − αy − H`, `H = 4/(Q−1) + (105/13)/Q` | von Hand: schlechte Seite `zh − nzh ≥ −4k − R_C`, gute Seite N4c mit `u = s + 16/Q ≥ s + 16/q` (`θ_N` fallend, `k ≥ (1−u)q`); `θ_N` ist schon nach `k` normiert, kein zweiter Faktor `1/(1+2u)` | **B** |
| O3 | `ρ̄ ≥ 1 + (I − HA)/(1 + αA) − e` | von Hand wie M5. `∫₀^{U−δ} 1{ρ_C − 1 > s} ds ≤ y_C`, auch für `ρ_C ≤ 1` (D3′) | **B** |
| O4 | Q4-Abschluss, grob und exakter Nenner; `a ≤ U/3` | von Hand (`θ_N ≤ 2`) | **B** |
| Reihe | `1/(4+θ_N) = 2(1−u)/(12 − 116u + 81u²)`, `I = L − 4A`, Taylor-Rekursion mit `r = 29/3`, `t = 27/4`, Rest `≤ L(rU)^N/(6(1 − rU))` | von Hand: Nenner umgeformt, Rekursion und Restschranke nachgerechnet (`rU = 29/81`); `a` fällt in `A` | **B** |
| Werte | `3,002523` (4592, exakt), `3,006974` (`10⁴`), `3,010405` (`10⁵`), `3,010749` (`10⁶`), Grenze `3,010787` | eigener Simpson: alle gleich auf 9 Stellen | **B** |
| Schwellen | `c > 3`: 5194 grob, 4592 exakt; `c ≥ 3,01`: 71619 grob, **48559 exakt** | eigene Bisektion: alle vier gleich, Nachbarwerte ebenfalls | **B** |
| Nebenfrage | `min(6k, 4k + R_C)` bringt nichts | Kappung `0,01498 < 2/105` nachgerechnet | **B** |

**Urteil O:** richtig. Erstmals ist für echte Arrays `Δ ≥ 3,01·q^{q−2}` bewiesen, ab `q = 48559`. Die Kette stützt sich auf M und N. N ist jetzt gegengelesen (P). **M ist es noch nicht**, und die Kombination habe ich selbst entworfen. Deshalb empfehle ich vor THEOREMS eine kleine unabhängige Gegenlese von M und O zusammen.

## P: Gegenlese N

| Prüfpunkt | Urteil P | Mein Abgleich |
|---|---|---|
| 1 N1c | korrekt (`Σ_B R_v = R` exakt) | gleich |
| 2 N1d–N1h | korrekt, kein Doppelkonto in N1h | gleich |
| 3 D3′ | korrekt (Tabelle `(8,1)`, `(26,4)`, `(8,1)`) | gleich |
| 4 N3a–N3d | korrekt; exakte Margen (`92988/28619 < 13/4`, Rücksetzen zirkelfrei) | gleich, Margen genauer als meine |
| 5 N3e/f, N4 | korrekt | gleich |
| 6 N5/N6 | korrekt; `I₋` unabhängig über die Polynomform von `g` neu zertifiziert, Schwellen 4598/6893 rational | gleich |

P hat N an drei eigenen Blockkonstruktionen geprüft. Sie haben eine mehrfach belegte Schnittgerade (14, 23 bzw. 26 Punkte), `T ≈ q` und einen Restüberschuss bis 21. Damit sind sie strukturell anders als meine `S₂`/`S₃`-Abwandlungen. Ich habe sie nach dem Bauplan neu erzeugt (andere Zufallsfolge) und mit meinem eigenen Prüfer getestet: D3′, D4′, N1 und N4 halten. P hat einen Fehlversuch bei der eigenen Konstruktion offen benannt. Das betraf keine Ungleichung von N.

**Urteil P:** Die Gegenlese ist gründlich und bestätigt N vollständig. *Einschränkung (Hinweis Justus):* P stammt vom selben Modell wie N (ChatGPT). Die Gegenlese ist damit unabhängig im Chat, aber nicht im Modell. Gegenlesen sollte künftig eine andere Modellfamilie (Fable, Gemini). **N ist damit B und steht als Satz N in THEOREMS.**

## Stand der Diagonalkonstante (echte Arrays, `t = q`, `k = q + 2`)

| Ergebnis | Konstante | ab `q` | Status |
|---|---|---|---|
| D | `3 + 10⁻⁷` | `2,5·10¹⁹` | B (überholt) |
| Q (Fable) | `3,0008` | `10⁸` | B, gegengelesen (überholt) |
| N | `3,007503` | `10⁵` (über 3 ab 4598) | B, gegengelesen |
| **O = M+N** | **`3,01`**, `3,010405` ab `10⁵` | **48559** (über 3 ab 4592) | B, Gegenlese von M und O offen |

## Nachtrag 09.12.: Gegenlese Fable

Fable (andere Modellfamilie als der Autor ChatGPT, [Antwort](claude/R3_TQ_GEGENLESE_MNO_FABLE.md), Batch `msgbatch_01Js3…`, etwa 1,49 $) hat M, O und den Kern von N gegengelesen. Alle sieben Punkte sind geprüft, ohne Fund. N1d–N4 hat Fable ebenfalls mitgerechnet. Die Handwerte bei `q = 5` decken sich mit den Rohausgaben, `c(10⁵) = 3,0104050157`. Die Schwelle 48559 ist bestätigt, der Abstand zur Marke beträgt etwa 7–9·10⁻⁹. Ich habe die Antwort gelesen und die Zahlen mit meiner Rechnung abgeglichen. **Satz O steht damit als B in THEOREMS.**

## HANDOVER

```
HANDOVER
run: ABNAHME-O-P (09.12.2026)
branch: claude/abnahme-o-p-1209
result: O: echte Arrays Delta >= 3,01 q^{q-2} ab q = 48559 (3,010405 ab 10^5, Grenze 3,010787), B; P: N vollstaendig bestaetigt, Satz N in THEOREMS
evidence: Handpruefung O1-O4 und Reihe; eigener Code abnahme_o_p_check.py (Konstanten, 4 Schwellen, Kappung; P-Bloecke mit eigenem Pruefer)
verified: verifiers/ unveraendert (sha256sum -c 3/3, git diff main leer)
unverified: unabhaengige Gegenlese von M und O (Kette von mir entworfen); Liefercode nicht ausgefuehrt
deviations: keine
next: Gegenlese M+O durch andere Modellfamilie (Fable-Batch), N1c dort mitpruefen; danach THEOREMS (Satz O) und Entscheidung Manuskript
```
