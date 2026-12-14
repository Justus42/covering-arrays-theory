# Auftrag (Claude Code): KORANG4-SUCHE — kleinstes `δ₄` periodischer Mengen vom Korang 4

**Modell:** Claude Code, Opus. **Budget:** höchstens 3 h Sitzung, Rechenzeit insgesamt unter 3 h. Ein Durchgang. **Art:** Suche und Messung, keine Beweise, keine Deutung über die Zahlen hinaus.

## Ziel (eines)

Für `q = 3, 4, 5, 7, 8, 9` das kleinste `|W|` finden (bzw. eingrenzen), für das `S = Λ^{-1}(W)` echt ist, bei linearem, surjektivem `Λ: F_q^{q+2} → F_q^4`. Es ist `δ₄ = |W| − q²` und `N = q^{q−2}·|W|`. Hintergrund: [Abnahme Spektral/Korang](../R3_TQ_SPEKTRAL_KORANG_ABNAHME_CLAUDE.md), Satz K4 in `docs/THEOREMS.md`.

- Satz K4 zeigt nur `δ₄ ≳ √(2q)`; das beste Array bei `q = 5` hat `δ₄ = 9`.
- Gefragt ist, ob das Minimum eher wie `√q` oder wie `q` wächst.

## Regeln

- Pflicht vor jeder Aktion: `AGENTS.md`, `STATUS.md`, `RULES.md` lesen.
- `verifiers/` strikt nur lesen. Vor dem Commit `sha256sum -c verifiers/SHA256SUMS` ausführen und `git diff main -- verifiers/` prüfen (muss leer sein).
- Eigener Branch, PR gegen den **aktuellen** `main`; Justus mergt. `STATUS.md` ≤ 4.000 Zeichen, RUN_LOG-Kurzzeile ≤ 300 Zeichen, HANDOVER nach `RULES.md` §5.
- Code unter `scripts/fernziel/messung/`. **Ausnahme, von Justus am 09.12.2026 freigegeben:** `scipy` (ILP über `scipy.optimize.milp` mit HiGHS) ist erlaubt. Die Version steht im Bericht. Sonst gilt die Standardbibliothek.
- Körperarithmetik für `F_4`, `F_8`, `F_9` selbst schreiben, mit Polynomdarstellung und genanntem irreduziblem Polynom. Jede Multiplikationstabelle prüfen: assoziativ, distributiv, jedes Element ≠ 0 invertierbar.
- Arrays von ca-tools wie in `docs/fernziel/messung/ORDNUNG_MESSUNG.md` nur lesen.

## Kriterium und ILP

- `S = Λ^{-1}(W)` ist genau dann echt, wenn `W + U = F_q^4` für jeden Unterraum `U = ⟨λ_i, λ_j⟩` (`i < j`). Dabei sind `λ_i` die Spalten von `Λ`.
- Nur die **verschiedenen** `U` zählen; ihre Zahl ist `L(Λ)`. Hängen `λ_i, λ_j` linear ab, ist `U` eine Gerade; solche `Λ` überspringen.
- Das ILP hat eine Variable `x_w ∈ {0,1}` je `w ∈ F_q^4` und je verschiedenem `U` und Nebenklasse `c + U` die Bedingung `Σ_{w ∈ c+U} x_w ≥ 1`. Minimiert wird `Σ x_w`.
- Symmetriebrechung: `x_0 = 1`, denn mit `W` ist auch `W + v` zulässig.
- Zeitgrenze je ILP: 15 min für `q ≤ 5`, 30 min für `q ≥ 7`. Zu berichten: bester Wert, untere Schranke des Lösers, Status (optimal oder Gap).

## Kandidaten für `Λ`

`Λ` zählt nur bis auf `GL(4,q)` und Skalierung der Spalten. Maßgeblich ist also die Punktmenge `{⟨λ_i⟩}` in `PG(3,q)`.

- **F0** (nur `q = 5`): das `Λ` des 4250-Arrays aus [`SPEKTRAL_MESSUNG.md`](../messung/SPEKTRAL_MESSUNG.md) P4. Fünf Spalten liegen auf der Geraden `⟨e₁,e₂⟩`, dazu kommen `e₃` und `e₄`.
- **FA** (alle `q`): die Verallgemeinerung von F0. `q` Punkte einer Gerade `ℓ` und zwei Punkte auf einer zu `ℓ` windschiefen Geraden; es ist `L = 2q + 2`.
- **FB** (`q ≤ 7`): weitere Kollinearitätsmuster.
  - `q − 1` Punkte auf einer Geraden plus drei Punkte;
  - zwei windschiefe Geraden mit `a + b = q + 2` Punkten (`a, b ≥ 2`);
  - `q` Punkte auf einer Geraden plus zwei Punkte in allgemeiner Lage.
- **FC** (`q ≥ 4`): die Normkurve `(1, t, t², t³)` plus `(0,0,0,1)` (das sind `q + 1` Punkte), dazu ein weiterer Punkt.
- **FD:** Zufallswahlen mit festem Seed, 20 je `q ≤ 5` und 5 je `q = 7`.
- `q = 8, 9`: nur FA und FC.

## Gate 0

- **Kriterium gegen direkte Prüfung:** Für `q = 3` und 20 zufällige Paare `(Λ, W)`, darunter nicht abdeckende, stimmt „Kriterium erfüllt“ mit der direkten Abdeckungsprüfung von `Λ^{-1}(W)` überein.
- **F0:** Die 34 Punkte aus P4 erfüllen das Kriterium. `Λ^{-1}(W)` ist als Zeilenmenge gleich dem Array `CA_4250_5_7_5.txt`. Das ILP auf F0 liefert einen Wert ≤ 34.
- **Satz K4:** Jedes gefundene `δ₄` erfüllt `q²(q−1) ≤ (q+1)δ₄ + Jδ₄(δ₄+1)`, mit `J = C(q+2, 2)`.

## Rekordregel

- Rekordschwellen: `q = 4` bei `|W| ≤ 21` (`N ≤ 336 < 340`), `q = 5` bei `|W| ≤ 33` (`N ≤ 4125 < 4250`).
- Bei einem Treffer an einer Schwelle:
  - die Suche für dieses `q` beenden;
  - das ausgerollte Array nach `RULES.md` §3 dual verifizieren;
  - es unter `results/` ablegen, mit SHA-256 und Log;
  - den Treffer im Bericht ganz oben melden.
- `q = 7`: das ausgerollte Array (`7^5·|W|` Zeilen) ebenso prüfen, wenn es unter dem Tabellenwert liegt. Den Tabellenwert nur mit Quelle und Abrufdatum nennen; ist er nicht greifbar, „unbekannt“.
- `q = 8, 9`: kein Rekordanspruch. Treffer gelten als Kandidaten (Kriterium von zwei getrennt geschriebenen Programmen bestätigt). Den Prüfweg entscheidet Justus.

## Lieferung

- `docs/fernziel/messung/KORANG4_SUCHE.md` mit Gate 0, Pflichtfeldern nach `AGENTS.md` §2 und dieser Tabelle je `(q, Kandidat)`: `L(Λ)`, bester `|W|`, untere Schranke, Status, `δ₄`, `N`, die K4-Schranke, Laufzeit.
- Darunter je `q` das kleinste gefundene `δ₄` und die Punktliste des besten `W`. Je Messgröße ein Satz, was gemessen wurde; keine Deutung.
- CSV der Rohzahlen unter `docs/fernziel/messung/`.

**Abbruchregel.** Scheitert ein Punkt von Gate 0, die Suche nicht starten und den Befund liefern. Verletzt ein gefundenes `W` die K4-Schranke, sofort anhalten und das `W` mit beiden Prüfungen liefern. Nach einem Durchgang aufhören.
