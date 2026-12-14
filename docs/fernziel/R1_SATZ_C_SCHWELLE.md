# R1-SATZ-C-SCHWELLE: Einblock-Zeuge für jedes ungerade `q ≥ 3` (`docs/fernziel/R1_SATZ_C_SCHWELLE.md`)

- Datum/Phase: 07.12.2026, Fernziel R1 (Manuskript, Satz C). Auftrag: [`AUFTRAG_R1_SATZ_C_SCHWELLE.md`](auftraege/AUFTRAG_R1_SATZ_C_SCHWELLE.md). Ausführung: Claude Code, ein Durchgang.
- Lauf-ID: `R1-SATZ-C-SCHWELLE`. Ziel: obere Schranke `d_𝓜(q) ≤ q⌈4√q⌉` aus Satz C (`docs/manuskript/r1_manuskript.tex` §6) für kleine `q`; Modell `𝓜(q, d)`, `k = q + 2`, `t = 3`, `v = q`. Keine Array-Suche, kein `CA(N; t, k, v)`-Kandidat.
- **Ergebnis:** `q₁ = 3`. Für **jedes** ungerade `q` mit `3 ≤ q ≤ 1000001` ist der Einblock-Zeuge mit `m = ⌈4√q⌉`, `d = qm` zulässig (exakt rational, zwei getrennte Implementierungen, byte-gleich, Wiederholungslauf byte-gleich). Im Auftragsbereich `9 ≤ q ≤ 1000001` also `q₁ = 9` = untere Bereichsgrenze; die drei Werte `q = 3, 5, 7` bestehen ebenfalls.
  - Mit den **Standardlängen** des Manuskripts (`⌊3√q/4⌋, 2⌊√q⌋, 12⌊√q⌋`) gilt es für alle ungeraden `q ≥ 131` und zusätzlich `q = 119` (499 937 Werte). Für die übrigen 63 ungeraden `q ≤ 129` scheitern sie an `L₂ = 12⌊√q⌋ > k` (bei `q ≤ 15` zusätzlich `L₀ < 3`, bei `q = 3, 5, 7, 15` auch an einem Gewicht `≤ 0`); dort trägt ein frei gewähltes Tripel (Tabelle §3).
  - Die Kopplung ist nie der Grund für das Scheitern der Standardlängen. Am engsten ist sie bei `q = 81`: Reserve `(m·C(L₀,3) + km/2)/A = 66339/65600 ≈ 1,011` mit `L₀ = 4`.
  - Belegart: **Rechnung exakt, zwei Implementierungen** (Existenz positiver Gewichte, Längenbedingungen, Kopplung je `q`). Die Budgets und Zellmassen gelten nach dem Argument des Manuskripts für beliebige Längen `3 ≤ L ≤ k` (B, nicht neu geprüft); hier zusätzlich an 20 Stichproben exakt gerechnet und für `q = 3, 5` durch vollständige Aufzählung aller Wörter bestätigt. Für `q > 1000001` gilt der analytische Beweis des Manuskripts (B, hier nicht nachgerechnet).

## 1. Prüfung je `q`

Für ungerades `q`: `k = q + 2`, `m = ⌈4√q⌉` (ganzzahlig: `isqrt(16q − 1) + 1` bzw. kleinstes `m` mit `m² ≥ 16q`), `d = qm`, `N = q³ + d`, `A = (q−1)(q²−1)/(4q)`. Zu drei Längen `L₀ < L₁ < L₂` werden Gewichte `w_i` aus

`Σ w_i = 1`, `Σ w_i (L_i)₂ = (k)₂ (q+m)/(q²+m)`, `Σ w_i (L_i)₃ = (k)₃ (1+m)/(q²+m)`

bestimmt. Zulässig heißt: alle `w_i > 0`; `3 ≤ L₀ < L₁ < L₂ ≤ k`; `k − L_i ≤ q − 1` (gleichwertig `L_i ≥ 3`); Kopplung `m·C(L_i,3) + km/2 ≥ A` für jedes `i`. Zuerst die Standardlängen; scheitern sie, das lexikographisch kleinste zulässige Tripel (vollständige Suche über `3 ≤ L₀ < L₁ < L₂ ≤ k`, nur durch die monotone Kopplung unten abgeschnitten). Ein `q` ohne zulässiges Tripel bekäme Modus `keiner`; es gibt keines.

- **Implementierung A** ([`zeuge_a.py`](../../scripts/r1_satz_c/zeuge_a.py)): `fractions.Fraction`, Gauß-Elimination des 3×3-Systems.
- **Implementierung B** ([`zeuge_b.py`](../../scripts/r1_satz_c/zeuge_b.py)), getrennt geschrieben: nur ganze Zahlen; Zielpunkt mit `D = q² + m` skaliert, Gewichte als baryzentrische Koordinaten aus Orientierungsdeterminanten, gekürzt mit `gcd`; Kopplung mit `4q` multipliziert; `m` und `L₀` über eigene Ganzzahlbedingungen (`m² ≥ 16q`, `16L² ≤ 9q`).
- Ausgabe beider: CSV `q,m,L0,L1,L2,modus,w0,w1,w2,standard_grund` (Gewichte als gekürzte Brüche).

## 2. Lauf

| Feld | Wert |
| --- | --- |
| Modus | deterministische exakte Prüfung, keine Suche mit Zufall; kein Seed |
| Bereich | alle ungeraden `q`, `3 ≤ q ≤ 1000001` (500 000 Werte) |
| Hardware | Intel Xeon @ 2,30 GHz, 4 Threads; je Implementierung 1 Thread, A und B je zweimal parallel |
| Laufzeit | A: 31,9 s / 29,4 s; B: 4,1 s / 4,9 s; Kontrolle 7,0 s; gesamt Wall-Clock ≈ 40 s (Start 06:45:18Z, Ende 06:45:58Z) |
| Durchsatz | ≈ 16 000 `q`/s (A), ≈ 110 000 `q`/s (B); `moves/sec` entfällt |
| Bestwert | 500 000/500 000 zulässig (standard 499 937, frei 63, keiner 0) |
| Byte-Gleichheit | `a1 = a2 = b1 = b2`, SHA-256 `b47a62787bdd6760ddebd0ac73242c91be2b4f3c71c7569e5ff50383aae13d0a` (88 259 138 Bytes, 500 001 Zeilen) |
| Ablage | [`data/r1_satz_c_zeugen.csv`](../../data/r1_satz_c_zeugen.csv) = Präfix `q ≤ 10001` (5 001 Zeilen, alle 63 freien Fälle, SHA-256 `7b3228450e544a99ba536b429d8af66382f2a0c6a6292ec0e3306fdbc9b59edc`); Vollausgabe nicht im Repo (88 MB), aus dem Befehl in 5 s neu erzeugbar, Hash in [`data/r1_satz_c_zeugen.sha256`](../../data/r1_satz_c_zeugen.sha256); Log [`data/r1_satz_c_lauf.log`](../../data/r1_satz_c_lauf.log) |

Befehle:

```bash
scripts/r1_satz_c/lauf.sh /tmp/r1c 3 1000001
python3 scripts/r1_satz_c/kontrolle.py /tmp/r1c/a1.csv
```

Kontrollen ([`kontrolle.py`](../../scripts/r1_satz_c/kontrolle.py), Exit 0):

1. 20 Stichproben (`q = 3, 5, 7, 9, 11, 17, 25, 49, 81, 119, 121, 129, 131, 1001, 10001, 99999, 123457, 500001, 999999, 1000001`), aus den CSV-Gewichten: Gewichtssumme 1, Momente exakt, Kopplung, Schranken `0 ≤ e, δ, m_J ≤ d`, Mittelbudgets `S, R` und `P_b, h_b` für 13 Werte `b > 0` (darunter `b = 2q/3`, `b = m`, `m ± 1/2`, `m ± 1`, `d`): alle bestanden.
2. `q = 3` (93 Wörter) und `q = 5` (8 405 Wörter): alle Wörter des Zeugen mit exakter Masse aufgezählt, alle Zellen `n_J(u)`, `|J| ≤ 3`, gezählt: `q² + m`, `q + m` bzw. `q`, `1 + m` bzw. `1` wie im Beweis; Profile je Wort aus den Zählungen, lokale Dominanz, Kopplung und Budgets bestanden.
3. Negativkontrolle: fünf gestörte Längentripel (`L₂ > k`, `L₀ < 3`, Kopplung verletzt bei `q = 1001`, Punkt außerhalb des Dreiecks, `L₀ = L₁`) von A und B abgelehnt (10/10); Standardlängen bei `q = 131` angenommen.

## 3. Freie Tripel (63 Fälle, alle `q ≤ 129`, `q ≠ 119`)

In jedem Fall ist `L₀` das kleinste kopplungszulässige `L` und `L₁ = L₀ + 1`; `L₂` ist das kleinste passende (es gibt je 1–4 zulässige `L₂` zu diesem `(L₀, L₁)`). Gewichte in der CSV.

| `q` | `m` | `(L₀, L₁, L₂)` | Standard scheitert an |
| ---: | ---: | --- | --- |
| 3 | 7 | (3, 4, 5) | L0<3, L2>k, gewicht |
| 5 | 9 | (3, 4, 7) | L0<3, L2>k, gewicht |
| 7 | 11 | (3, 4, 8) | L0<3, L2>k, gewicht |
| 9 | 12 | (3, 4, 9) | L0<3, L2>k |
| 11 | 14 | (3, 4, 10) | L0<3, L2>k |
| 13 | 15 | (3, 4, 11) | L0<3, L2>k |
| 15 | 16 | (3, 4, 12) | L0<3, L2>k, gewicht |
| 17 | 17 | (3, 4, 13) | L2>k |
| 19 | 18 | (3, 4, 13) | L2>k |
| 21 | 19 | (3, 4, 14) | L2>k |
| 23 | 20 | (3, 4, 15) | L2>k |
| 25 | 20 | (3, 4, 15) | L2>k |
| 27 | 21 | (3, 4, 16) | L2>k |
| 29 | 22 | (3, 4, 17) | L2>k |
| 31 | 23 | (3, 4, 17) | L2>k |
| 33 | 23 | (3, 4, 18) | L2>k |
| 35 | 24 | (3, 4, 18) | L2>k |
| 37 | 25 | (3, 4, 19) | L2>k |
| 39 | 25 | (3, 4, 19) | L2>k |
| 41 | 26 | (3, 4, 20) | L2>k |
| 43 | 27 | (3, 4, 21) | L2>k |
| 45 | 27 | (3, 4, 21) | L2>k |
| 47 | 28 | (3, 4, 22) | L2>k |
| 49 | 28 | (3, 4, 22) | L2>k |
| 51 | 29 | (3, 4, 23) | L2>k |
| 53 | 30 | (3, 4, 23) | L2>k |
| 55 | 30 | (3, 4, 24) | L2>k |
| 57 | 31 | (3, 4, 24) | L2>k |
| 59 | 31 | (3, 4, 25) | L2>k |
| 61 | 32 | (3, 4, 25) | L2>k |
| 63 | 32 | (3, 4, 26) | L2>k |
| 65 | 33 | (3, 4, 26) | L2>k |
| 67 | 33 | (3, 4, 26) | L2>k |
| 69 | 34 | (3, 4, 27) | L2>k |
| 71 | 34 | (3, 4, 27) | L2>k |
| 73 | 35 | (3, 4, 28) | L2>k |
| 75 | 35 | (4, 5, 29) | L2>k |
| 77 | 36 | (4, 5, 30) | L2>k |
| 79 | 36 | (4, 5, 30) | L2>k |
| 81 | 36 | (4, 5, 30) | L2>k |
| 83 | 37 | (4, 5, 31) | L2>k |
| 85 | 37 | (5, 6, 33) | L2>k |
| 87 | 38 | (5, 6, 34) | L2>k |
| 89 | 38 | (5, 6, 34) | L2>k |
| 91 | 39 | (5, 6, 34) | L2>k |
| 93 | 39 | (5, 6, 35) | L2>k |
| 95 | 39 | (5, 6, 35) | L2>k |
| 97 | 40 | (5, 6, 35) | L2>k |
| 99 | 40 | (6, 7, 38) | L2>k |
| 101 | 41 | (6, 7, 38) | L2>k |
| 103 | 41 | (6, 7, 38) | L2>k |
| 105 | 41 | (6, 7, 39) | L2>k |
| 107 | 42 | (6, 7, 39) | L2>k |
| 109 | 42 | (6, 7, 39) | L2>k |
| 111 | 43 | (6, 7, 40) | L2>k |
| 113 | 43 | (6, 7, 40) | L2>k |
| 115 | 43 | (6, 7, 40) | L2>k |
| 117 | 44 | (6, 7, 41) | L2>k |
| 121 | 44 | (7, 8, 44) | L2>k |
| 123 | 45 | (7, 8, 45) | L2>k |
| 125 | 45 | (7, 8, 45) | L2>k |
| 127 | 46 | (7, 8, 45) | L2>k |
| 129 | 46 | (7, 8, 45) | L2>k |

## 4. Folgerung für Satz C und Textvorschlag

Der Beweis der oberen Schranke im Manuskript besteht aus zwei Teilen: (i) Existenz positiver Gewichte zu Längen mit `3 ≤ L₀ < L₁ < L₂ ≤ k` und die Kopplung je Typ; (ii) Zellmassen, Überschüsse, lokale Dominanz und Budgets aus den Momenten und der Symbolsymmetrie. Teil (ii) benutzt von den Längen nur `3 ≤ L_i ≤ k` und gilt unverändert für jedes Tripel. Teil (i) ist für `q ≤ 1000001` jetzt eine endliche exakte Rechnung, für `q ≥ 1000001` (`t ≥ 1000`) die Intervallrechnung des Manuskripts. Damit hat die obere Schranke keine Schwelle mehr; die Untergrenze bleibt bei `q ≥ 81`.

Vorschlag (Ersatz der Satzaussage):

```latex
\medskip\noindent\textbf{Theorem C (profile method limit).}
For every odd $q\ge3$,
\[
 d_{\mathcal M}(q)\le q\lceil4\sqrt q\rceil=(4+o(1))q^{3/2},
\]
and for odd $q\ge81$ also $d_{\mathcal M}(q)>q^{3/2}/3$.
Thus the exponent is exact for this model, with a gap between the
constants $1/3$ and $4$.
```

Vorschlag (Einschub im Beweis, nach der Definition der Standardlängen):

```latex
For $t\ge1000$ these satisfy $3\le L_0<L_1<L_2\le k$ and $k-L_i\le q-1$.
For odd $q\le10^6+1$ the existence of positive mixing probabilities and
the coupling inequality below on every type were checked in exact
rational arithmetic by two independent programs \cite{DataRepo}: the
lengths above work for $q\ge131$ and $q=119$; for the remaining $63$
odd $q\le129$ we use $L_0$ the least length satisfying the coupling,
$L_1=L_0+1$ and the least admissible $L_2$ (listed with the weights in
\cite{DataRepo}). The rest of the argument uses only $3\le L_i\le k$.
```

Der Satz „On every type, `H ≥ (4t/6)(.74t)³ …`“ gilt dann nur für `t ≥ 1000`; für kleinere `q` steht die Kopplung in der Rechnung (Typ 0 mit kleinster Reserve `66339/65600` bei `q = 81`). Gegenlese des Einschubs durch den Abnehmer offen.

## 5. Grenzen

- Für `q > 1000001` stützt sich die Aussage auf den analytischen Beweis im Manuskript (Belegart B laut [Gegenlese](R1_METHODENGRENZE_GEGENLESE_CLAUDE.md)); hier nicht nachgerechnet. Die 20 Stichproben reichen bis `1000001`.
- Teil (ii) (Budgets, Zellmassen) ist Argument (B); gerechnet nur an Stichproben und durch Aufzählung bei `q = 3, 5`.
- Die Aussage betrifft das Modell `𝓜(q, d)`, nicht Covering Arrays; der Zeuge ist kein Array (Manuskript, „Scope“).
- Gerade `q` nicht gerechnet (Satz C ist nur für ungerade `q` formuliert).
