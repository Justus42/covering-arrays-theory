# Abnahme: Aufträge M und N (ChatGPT) — 09.12.2026

- **Lieferungen** (unverändert abgelegt):
  - [`R3_TQ_FALL_B_CHATGPT.md`](R3_TQ_FALL_B_CHATGPT.md) (M, Q2 Fall b), SHA-256 `177feff275e57947…`
  - [`R3_TQ_STABILITAET_D4_CHATGPT.md`](R3_TQ_STABILITAET_D4_CHATGPT.md) (N, D3′/D4′), SHA-256 `84ab2dfbb4e20167…`
  - Beide lesen `main` @ `51b4a14` (Merge #293).
- **Prüfer:** Claude (Orchestrator). Ich habe die Aufträge geschrieben, aber an keinem Beweis mitgearbeitet.
- **Prüfung:**
  - Jeder Beweisschritt von Hand.
  - Für N zusätzlich A2 L1/L2/L6 und B3 S2a am Quelltext nachgeprüft, weil das `k`-Fenster bis `13q/4` und `U = 1/27` neu sind.
  - Eigener, unabhängig geschriebener Code: [`abnahme_m_n_check.py`](../../scripts/fernziel/ideen/abnahme_m_n_check.py), Ausgabe [`ideen/ABNAHME_M_N_AUSGABE.txt`](ideen/ABNAHME_M_N_AUSGABE.txt).
  - Den Liefercode habe ich nicht ausgeführt.

## M: Fall b mit Faktor 4 und Rest

| Teil | Aussage | Prüfung | Status |
|---|---|---|---|
| M1 | `6k − nzh = D_C + L_C + zh` | von Hand: `ν = 3k − D_C` aus `Σ(m_F − 1) = 3k`, `Σ j_p = 6k − D_C`, `j − C(j,2) = 1` genau für `j = 1, 2`. Code: 431 Schnitte, Gleichheit | **B** |
| M2a | `a_F b_F − m_F ≤ (q+1)(m_F − 2) + 2` | von Hand: Differenz zu `m(m−1)` ist `(m−2)(q−m)`; für `m ≥ q` monoton. Code: jede Ebene | **B** |
| M2b | `nzh ≤ 4k + (Z_C − (q−4)k)/(q−1)` | von Hand aus M1, M2a, `Z_C = 3qk − X_C`. Code: 431 Schnitte | **B** |
| M3 | reiner Faktor unter 6 falsch: Zeuge `C_*` (zwei Diagonalen) mit `nzh = 6k` | von Hand (alle Ebenen `(2,2,2)`, `j_p = 3`). Code `q = 3…9`: `nzh = 6k`, `R = 2k`. K2 bei `q = 4`: `nzh = 48 = 4k`, `R = 0` | **B** |
| M4a | `R_C ≤ α k_C y_C + 4k_C/(Q−1)` | von Hand: `Z_C ≤ qk_Cρ_C` (weil `T_C ≥ 0`), `y_C ≥ 0` aus D3 | **B** |
| M4 | `(4+θ)b(s) ≥ θ − αy − H` | von Hand: Q1, Q2a mit größerem `u` zulässig, `N_g ≤ K_g/((1−u)q)`, Summe der Restterme `≤ H` | **B** |
| M5 | `ρ̄ ≥ 1 + (I − HA)/(1 + αA) − e` | von Hand: `∫₀^{U−δ} 1{ρ_C − 1 > s} ds ≤ y_C`. Stammfunktionen von `f` und `g` nachgerechnet (`21/19`, `22/361`, `11/722`) | **B** |
| Doppelbuchung | `Z_C` geht nur als obere Schranke über `y` ein, `ρ̄` wird einmal in Q4 eingesetzt | geprüft. Es entsteht eine gekoppelte Ungleichung, die M5 sauber auflöst | **B** |
| M6 | `c = 3,001718` (`10⁸`), `3,003407` (`10⁹`), `3,003946` (`10¹⁰`), Grenze `3,004196`, über 3 ab `3,45·10⁷` | eigene Rechnung (Simpson): alle fünf Werte gleich, bei `3,4·10⁷` nicht über 3 | **B** |

**Urteil M:** richtig. Der reine Faktor 4 ist widerlegt; mit Rest gilt er. Der Rest kostet erst in der vierten Nachkommastelle etwas. Für sich genommen ist M durch N überholt, hat aber als Baustein für die Kombination Wert (unten).

## N: D3′/D4′ mit Fehler `O(1/q)` und Bereich bis `u = 1/27`

| Teil | Aussage | Prüfung | Status |
|---|---|---|---|
| N1a/b | `r_A`, `r_H` aus den Überschusskonten; Gradsumme über `A` exakt `2(s₁+s₂) − R + 2E_AA` | von Hand (A-B-Inzidenzen je Zeile). Code: Gleichheit | **B** |
| N1c | `Σ_B a_v b_v ≤ B_A + (h/8)(6s₀ + R)` | von Hand: `a+b ≤ 2d + 2m₀ + R_v`; `g` monoton, `h/8`-Lipschitz, `g(2d) ≤ d²` wegen `(d − h/8)² ≥ 0`; `Σ m₀ = 3s₀`. Code | **B** |
| N1d/e, `F_M` | `h(E_AA − E_HH) ≤ 8r_A D_M`; `B_H ≤ 4r_H s`; `F_M ≥ (h/14)D_M` | von Hand (`ab/(a+b) ≤ 3h/7` für `min < 3h/4`, `max ≤ h`). Code | **B** |
| N1f/g/h | Hauptbilanz und ihre beiden bezahlten Formen | von Hand nachsummiert; in N1h wird `F_M` zweimal als obere Schranke benutzt, das ist keine Doppelausgabe. Code: N1f stets, N1g/N1h unter ihren Voraussetzungen | **B** |
| N2 = D3′ | `ρ ≥ 1 − 12/q` für `q ≥ 4592` | von Hand: drei Teilbereiche, `r_A`/`r_H`-Tabelle, `h ≥ 14C_A`, L6 als `ρ ≥ (q/(q+2))(3 − W/(qk))`. Code: alle großen Schnitte | **B** |
| N3a | `1 − u ≤ x ≤ 1/(1−u)` mit `u = ε + 16/q`, `U = 1/27` | von Hand: L1 (`W ≤ 3k(k+1)`) schließt `k < q/2` aus, L2 (`W ≤ (3/2)q(q+k)`) schließt `k > 13q/4` aus (`1,5/0,4617 = 3,249`), Bereich `[11q/10, 13q/4]` über `1,925 < 1,962` | **B** |
| N3b–d | `𝓛 ≤ fq²`, genau zwei H-Knoten, `D_* ≤ (9/4)fq − 2` | von Hand: `P_H/q² ≥ 1,21 > 1`, Gradsumme über `H` unter `4,08q < 4,5q`, Rücksetzen mit `f ≤ 1/12` nicht zirkulär | **B** |
| N3e/f, D4′-R | Restüberschuss `≤ (7/2 − 9u/4)uq`, strukturierte Zweier `≥ (1 − (6 − 9u/2)u)q` | von Hand: S4/S4a wie in D (dort abgenommen), Abhängigkeit von `x` monoton fallend. Code: 36 gute große Schnitte bis `u ≈ 0,036` | **B** |
| N4 | `zh − nzh ≥ θ_N(u)k − 2`, `θ_N = 27/2 − 81u/2 − 23/(2(1−u))` | von Hand: `ν ≤ q + 2 + 2bq`, `t₃ ≤ 4bq`; `θ_N(0) = 2`, `θ_N(1/27) = 3/52`. Code: N4a/b/c | **B** |
| N5/N6 | Anteil `≥ g(u) − 27/(20q)`, `a(q) = I₋ − 321/(20q)` | von Hand (beide Vorzeichenfälle, `∫` ab `16/q` kostet `≤ 4/q`). Eigener Simpson: `∫₀^{1/27} g = 0,0052304`, also liegt `I₋ = 0,0052300` korrekt darunter | **B** |
| Konstante | `3,007503` ab `10⁵` (exakter Nenner), `3,007322` grob; Grenze `3,007865`; über 3 ab `4598` bzw. `6893` | eigene Rechnung: alle Werte und beide Schwellen gleich | **B** |

**Urteil N:** Ich halte den Beweis für richtig. Er ist der größte Schritt seit D. Der neue Hebel ersetzt die Wurzelschwelle durch eine Bilanz über wiederholte Inzidenzen in Zeilen (N1c). Dadurch fällt die Schwelle von `10⁸` auf `4598`, und die Konstante steigt auf 3,0075 ab `10⁵`. Wie bei Q ist das ein neues Hauptergebnis. **Eine unabhängige Gegenlese ist nötig**, bevor es als B in THEOREMS steht. Schwerpunkte: N1c, N1h, N3d und das Fenster `13q/4`.

## Kombination M+N (Vorschau, nicht bewiesen)

Ich habe die Restabsorption M4/M5 mit `θ_N` und D3′/D4′ (`δ = 16/q`, `e = 12/q`, `U = 1/27`) eingesetzt. Ergebnis (exakter Nenner, abgerundet): `3,0069` ab `10⁴`, **`3,0104` ab `10⁵`**, `3,0107` ab `10⁶`, Grenze `3,0107`. Damit fiele die Marke 3,01. Das ist meine eigene Rechnung, kein geprüfter Beweis. Offen ist vor allem, ob M4 mit `θ_N` und dem größeren `u` noch dieselben Restterme `H` hat. Das gehört in einen kleinen eigenen Auftrag mit Gegenlese.

## Grenzen

- Beides gilt nur für echte Arrays (Q1). Tabellenzellen bewegt es nicht: Die kleinste Schwelle liegt bei 4598.
- Liefercode nicht ausgeführt. Die Konstanten sind mit eigenem Code nachgerechnet, nicht rational zertifiziert (beide Lieferungen zertifizieren rational).
- Große Tests nur an Abwandlungen von `S₂`/`S₃`. Bei schlechten Schnitten wurde nur D3′ getestet.

## HANDOVER

```
HANDOVER
run: ABNAHME-M-N (09.12.2026)
branch: claude/abnahme-m-n-1209
result: M (Fall b: nzh <= 4k + R_C, rein < 6 widerlegt; c = 3,001718 ab 10^8, Grenze 3,004196) B; N (D3' rho >= 1-12/q, D4' u = eps+16/q bis 1/27 fuer q >= 4592; c = 3,007503 ab 10^5, ueber 3 ab 4598) B; Vorschau M+N 3,0104 ab 10^5 (unbewiesen)
evidence: Handpruefung aller Schritte; eigener Code abnahme_m_n_check.py (431 + 480 kleine, 36 grosse Schnitte; Konstanten)
verified: verifiers/ unveraendert (sha256sum -c 3/3, git diff main leer)
unverified: unabhaengige Gegenlese von N; Kombination M+N; Liefercode nicht ausgefuehrt
deviations: keine
next: Gegenlese N (ChatGPT, klein) parallel zu Kombination M+N (Auftrag O); danach THEOREMS und Manuskript
```
