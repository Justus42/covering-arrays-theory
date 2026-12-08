# Auftrag (ChatGPT): Reichweite der 3-Schnitt-Methode auf der Diagonale `t = q`

**Ziel (eines):** Bestimmen, wie weit das exakte Konto K4a mit lokalen 3-Schnitt-Argumenten trägt. Trägt es nur bis zu einer besseren Konstante vor `q^{q−2}`, oder bis zur Ordnung `ω(q^{q−2})`?

**Rahmen.** Repo `Justus42/covering-arrays-theory`, `main`. Bezeichnungen wie in `docs/fernziel/R3_TQ_KONSTANTE_CHATGPT.md`.

Lesebasis:
- `R3_TQ_KONSTANTE_CHATGPT.md`, vollständig (K4a, K4b, K5, K6)
- `R3_TQ_ORDNUNG_CHATGPT.md`, vollständig (O1–O4, Muster (6))
- `R3_TQ_KONSTANTE_ORDNUNG_ABNAHME_CLAUDE.md`, mit den Messwerten
- `IDEEN_R3R4_FERN.md` §4.2 (Satz H, als Vorbild für eine Methodengrenze)

Keine Literaturrecherche, keine Repo-Änderung.

**Ausgangslage.**
- K4a: `(qJ + q + 1)d + qE = (q−1)B + H_0 + qP_1 + Z + G`. Für die Ordnung `ω(q^{q−2})` braucht man bei echten Arrays `Z + G + qP_1 ≥ (1 − o(1)) qJd`. Bisher bewiesen ist `Z + G ≥ (1/30000) qJd`.
- **Messwerte (exakt nachgezählt, Anteile an `qJd`):**

  | Array | `Z` | `G` | `qP_1` | `(q−1)B + H_0` |
  |---|---|---|---|---|
  | `(4,6,4)`, `d = 84` | 0,499 | 0,042 | 0,388 | 0,154 |
  | `(5,7,5)`, `d = 1125` | 0,498 | 0,120 | 0,333 | 0,106 |

  Der Projektionsterm `qP_1` trägt also ein Drittel. Der Beweis von K6 lässt ihn weg (`P_1 ≥ 0`).
- **Bekannte Verluste der Methode:**
  - Die Globalisierung über `U_3 ≤ (n/3) G` ist nur bei `D(w) = n` scharf. Bei `D(w) = 3` ist `G = U_3`, und `n/3` ist dort verschenkt.
  - Die Konstanten in K5 sind grob gewählt.

**Stufe 1 (Konstante).** Verbessere `c` in `Δ ≥ (2 + c − o(1)) q^{q−2}` so weit wie möglich. Dazu gehören:
- schärfere Konstanten in K5;
- eine lokale Fassung, die die verschenkte Globalisierung vermeidet, etwa `G` direkt statt über `U_3`;
- wenn möglich die Einbeziehung von `P_1`, etwa über volle Projektionen in 3-Schnitten.

Senke die Schwelle `q ≥ 1000`, wenn es ohne großen Aufwand geht. Gib das beste bewiesene `c` und die Schwelle explizit an.

**Stufe 2 (Grenze der Methode).** Definiere die Methode präzise: lokale Ungleichungen in 3-Schnitten, global summiert und in K4a eingesetzt. Bestimme dann, ob sie `Z + G + qP_1 ≥ (1 − o(1)) qJd` überhaupt liefern kann.
- **Fällt die Antwort negativ aus:** Gib einen Zeugen an, analog zu `C_lin` in Satz H. Gesucht ist eine Menge, ein Array oder ein lokales Muster, das alle lokal verwendbaren Bedingungen erfüllt und bei dem `(Z + G + qP_1)/(qJd)` fest unter 1 bleibt. Daraus folgt eine obere Grenze `γ* < 1` für die Methode, und damit für den erreichbaren Wert von `c`.
- **Fällt die Antwort positiv aus:** Nenne das fehlende lokale Lemma genau. Das ist der Fall, in dem O1 (exakte Starrheit) quantitativ werden müsste.

**Lieferung.** Eine Markdown-Datei `R3_TQ_3D_REICHWEITE_CHATGPT.md`. Jede Aussage bekommt einen Status: Beweis, Skizze oder Vermutung. Prüfe jede Ungleichung an `C_lin`, am Paritätszeugen und an den beiden Messwerten oben. Am Ende ein Satz: Welches `c` ist bewiesen, und ist die Ordnung mit dieser Methode erreichbar, nicht erreichbar oder offen?

**Abbruchregel.** Ein Durchgang. Stufe 1 hat Vorrang. Steht in Stufe 2 nach einem Versuch weder Zeuge noch Lemma, nenne die Stelle, an der das Argument bricht, und höre auf.
