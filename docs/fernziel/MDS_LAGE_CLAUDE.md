# Lageanalyse: nichtlineare MDS-Vermutung und unser Projekt

20.12.2026 · Claude (Zusammenführung) · Quellen: [Gemini Deep Research](GEMINI_MDS_LAGE_2026-12-20.pdf) (externe Literatur), [Opus-Inventar](MDS_INVENTAR_OPUS.md) (eigene Ergebnisse, PR #557). Belegart dieses Dokuments: **C**. Die Literaturaussagen stammen aus GDR und sind nur stichprobenartig geprüft.

## 1. Stand außen (laut GDR)

Die Vermutung lautet: Ein OA mit Index 1, `OA_1(q^t; t, k, q)`, also ein beliebiger `(k, q^t, k−t+1)_q`-Code, hat für `2 ≤ t ≤ q−1` höchstens `k ≤ q+1` Spalten. Ausgenommen sind gerade `q` mit `t ∈ {3, q−1}`.

Was im nichtlinearen Fall bewiesen ist:

| Fall | Quelle |
|---|---|
| `t = 2` | MOLS |
| `t ≥ q` | Bush 1952 |
| `t = 3`, ungerades `q` | Bush 1952 |
| `t = 3`, gerades `q`: `q ≡ 2 (mod 4)` | Bruen–Silverman 1983 |
| `t = 4`, gerades `q > 2`, `36 ∤ q` | Alderson 2005 mit Bruen–Silverman |
| `t = q−1`, ungerades `q` | Bespalov 2022 |
| alle `q ≤ 8` | Alderson, KKÖ 2015, KÖ 2016 |

- **Korrektur 20.12. (Nachtrag 128):** `(4, 11, 9)` ist **nicht offen**. Er folgt aus Steinke 1992 (Laguerre-Ebenen der Ordnung 9 sind miquelianisch, also ist `(10, 9³, 8)_9` eindeutig) zusammen mit Dür 1994 (Überdeckungsradius). GDR hat das übersehen. Welcher Fall tatsächlich der kleinste offene ist, ist ungeprüft.
- ~~**Kleinster offener Fall:** `(t, k, q) = (4, 11, 9)`, also ein `(11, 9⁴, 8)_9`-Code mit 6561 Zeilen. Für `q = 9`, `k = 11` sind insgesamt `t ∈ {4, 5, 6, 7}` offen. Linear (Segre) und additiv (Ball–Gamboa–Lavrauw) ist `q = 9` erledigt. **Damit ist schon `CAN(4, 11, 9) ≥ 6562` offen.** Das ist die kleinste Zelle unseres R4-Inneren.~~
- **Delsartes LP entscheidet hier nichts.** Für `(11, 9⁴, 8)_9` ist die MDS-Gewichtsverteilung ganzzahlig und nichtnegativ. Nachgerechnet: `A_8 = 1320`, `A_9 = 440`, `A_10 = 3168`, `A_11 = 1632`, Summe mit `A_0` gleich 6561. Dual gilt `B_5 = 3696`.
- **Linearer Fall 2026, nur zum Vergleich:**
  - Fan, arXiv:2610.03740: linear viele Dimensionen in ungerader Charakteristik.
  - Chen–Huang, arXiv:2610.28208: gerade Charakteristik.
  - Beide Preprints existieren (Websuche 20.12.). Nicht geprüft habe ich den Palomar-Lean-Eintrag von Kumar und Chen–Huang–Zhang (arXiv:2612.20692, Anspruch für `p ≥ 5`).
  - Keine dieser Arbeiten überträgt sich auf nichtlineare Codes. GDR nennt vier Barrieren: keine Linearformen, keine echte Dualität, das LP ist blind, Projektion auf nicht-desarguessche Netze ab `q = 9`.
- **CA-Seite:**
  - Stevens–Moura–Mendelsohn 1998: `CAN(2, k, q) ≥ q² + 3` für `k ≥ q + 2`. Das ist das `t = 2`-Gegenstück zu unseren Linien.
  - Für `t ≥ 3`, `k = q + 2` sind laut GDR keine Stabilitäts- oder Exzessschranken über `Δ ≥ 1` hinaus bekannt. Die Lücke bis zur Obergrenze `2q^t − q^{t−1} − q^{t−2}` (Colbourn u. a. 2010) gilt dort als „wenig erschlossener Hebel“.

## 2. Wo wir stehen

1. **R1, R2, R3/R4 sind genau solche Stabilitätsfassungen.** Sie sitzen an den bewiesenen Rändern der Vermutung:
   - `t = 3`: Ω(q^{3/2});
   - `t = q−1`: R2-K und neu Nr. 316 mit Faktor 2, die einzige quantitative Fassung von Bespalov;
   - `t ≥ q`: Ordnung `q^{t−1}` ab `(1+ε)q`, an der Ecke Faktor 4 (Nr. 315).

   Für die Story heißt das: Wir quantifizieren die nichtlineare MDS-Grenze dort, wo sie qualitativ bewiesen ist.
2. **Nr. 305 §7.2 ist ein Neuheitskandidat.**
   - Laut GDR (§5) ist für ungerade Primzahlquadrate `q = p²` **keine allgemeine Konstruktion nicht-gruppenaffiner `(q−1, q^{q−3}, 3)_q`-Codes** belegt.
   - Lindström liefert nur gruppenaffine Codes, Potapovs Switching nur Längen `k ≤ p + 1`, Schönheim/Heden/Phelps setzen `m ≥ 3` voraus.
   - Unsere Familie hat alle Längen `5 ≤ n ≤ q`, also auch `q − 1`, und ist B (K8).
   - **Literaturwache (Dot, 20.12., [Bericht](LITERATURWACHE_305_DOT.md)): teilweise bekannt.** Für `5 ≤ n ≤ p+1` folgt die Existenz schon aus Potapovs Umschaltung (arXiv:1510.06212). Für `p+2 ≤ n ≤ q`, insbesondere `n = q−1` und bei `q = 9` den ganzen Bereich, ist keine frühere einheitliche Konstruktion mit der starken Äquivalenzaussage gefunden. Lindström 1969 liefert bei Länge `q+1` nur Gruppencodes. Die Neuheit ist an Längenbereich und Äquivalenzbegriff zu binden.
3. **Im R4-Inneren haben wir keinen eigenen Hebel** (Inventar §7.7). Jede Schranke `Δ ≥ 1` für `4 ≤ t ≤ q−2` und ungerades `q ≥ 9` wäre ein Teilbeweis der Vermutung.

## 3. Ansatzpunkte, nach Aussicht geordnet

| Ansatz | Art | Einschätzung |
|---|---|---|
| Neuheitsprüfung Nr. 305 §7.2 | Literatur | billig, hoher Wert für die Einreichung |
| Top-down-Rechnung `(4, 11, 9)` | Rechnung | Moonshot (Details unten) |
| Spektral über Abstand 4 hinaus, `(q+2, q^{q−2}, 5)_q` | Theorie | nächste Stufe nach R2. Bespalovs Werkzeug braucht Perfektheit, die es bei `d = 5` nicht gibt. Eher etwas für Fable, wenn überhaupt. |
| LP/SDP-Hierarchien (Alderson 2026, Schrijver-artig) | Theorie und Rechnung | Das erste LP ist blind. Ob die SDP-Stufe bei `(11, 9⁴, 8)` etwas sieht, ist offen und rechnerisch prüfbar (Rang-3-Schrijver für `q = 9`, `n = 11`), aber teuer. |

Zur Top-down-Rechnung `(4, 11, 9)`:
- Zweimaliges Verkürzen eines hypothetischen `(11, 9⁴, 8)_9`-Codes liefert 7-MOLS(9). Davon gibt es nur 11 Spezies (Egan–Wanless 2016).
- Gesucht sind also 9 Schichten aus `(10, 9³, 8)_9`-Codes mit paarweisem Abstand ≥ 7. Jede dieser Schichten besteht wiederum aus 9 Kopien von 7-MOLS(9).
- Bei `q = 8` brauchten Kokkala–Östergård für das Gegenstück 21 CPU-Stunden.
- Der Ausgang ist eindeutig: Entweder ist der kleinste offene Fall entschieden, oder es gibt ein Gegenbeispiel.
- Zuerst müsste eine Machbarkeitsabschätzung zeigen, wie viele `(10, 9³, 8)_9`-Klassen es gibt.

## 4. Empfehlung

- Nr. 305 §7.2 prüfen lassen (Literaturwache, ChatGPT). Fällt die Prüfung positiv aus, wird das ein eigener Baustein der Einreichung.
- `(4, 11, 9)` nur als zeitbegrenzte Machbarkeitsstudie.
- Keinen Theorieangriff auf das R4-Innere.
