# SDP-RESTMENGE: Drei-Punkt-SDP für die Restmenge `M(Λ)` (`docs/fernziel/messung/SDP_RESTMENGE.md`)

> **Befund.** SDP-Werte numerisch; die ganzzahligen Schranken durch gerundete duale Zertifikate mit Rundungsschranke (nicht gegengelesen).
> - `q = 5` FC: Drei-Punkt-SDP **11,4658** (Clarabel 11,465818; SCS 11,465820; SCS ohne Blockreduktion 11,465818). LP `175/11 = 15,9091`, wahres `M = 9`. Die SDP schließt 4,44 der 6,91 Einheiten zwischen LP und `M` (64 %).
> - Entscheidung nach Auftrag: Schranke `≤ 12` ⇒ **„trägt“**, weiter mit `q = 7` FC.
> - `q = 5` FD: SDP **11,3144** (LP 15,9091, `M = 9`). `q = 5` zufällig: SDP **11,7903** (LP 16,8033, `M = 9`).
> - `q = 7` FC: SDP **23,0757** (LP `241/7 = 34,4286`, bester Fund 13). Gerundetes duales Zertifikat mit Gleitkomma-Fehlerschranke: **`M ≤ 23`** (statt 34).
> - Zertifikate auch bei `q = 5`: FC, FD und zufällig je `M ≤ 11` (wahrer Wert 9, also dort nichts Neues).
> - Bedingung 4 (M4 über `V`) ist in allen gerechneten Fällen nicht bindend: Am Optimum der Stufe „LP + M3“ ist M4 strikt positiv definit (kleinster Eigenwert 0,026 bis 0,038). Dieselbe Zahl ergibt sich mit und ohne M4.
> - Kein Array, kein Treffer, nichts eingereicht.

- **Datum / Phase:** 10.12.2026, R3/R4, Korang-Leiter (`TQ-KORANG`). Auftrag: [`AUFTRAG_SDP_RESTMENGE.md`](../auftraege/AUFTRAG_SDP_RESTMENGE.md). Ausführung: Claude Code (Cloud), eine Sitzung, Branch `claude/admiring-galileo-6vk9my`, Basis `main @ 6820729`.
- **Lauf-ID:** `SDP-RESTMENGE`.
- **Zielzelle:** keine Array-Zelle. Gegenstand ist `M(Λ)` = größtes `#R ⊆ V = F_q^4` mit `(R − R) ∩ K ⊆ {0}`, `K = ∪ U_ij` (Sekantenebenen der Lage `Λ`, `L = J`). Bezug: Korang-Leiter, Zelle `CA(q^2·#W; 4, q+2, q)` (Lücke B).
- **Modus / Algorithmus:** Drei-Punkt-SDP vom Schrijver-Typ mit Translationsinvarianz (§1), gemittelt über `G` = linearer Stabilisator von `Λ` × Skalare (§2), numerisch blockdiagonalisiert; Löser Clarabel (Innere-Punkte) und SCS (ADMM).
- **Version:** Python 3.13, numpy 2.5.3, scipy 1.18.1, Clarabel 0.11.1, SCS 3.3.2 (`pip install clarabel scs`; nicht im Repo gepinnt). Clarabel und SCS über ihre eigenen Schnittstellen, ohne cvxpy.
- **Parameter / Seed:** Clarabel `tol_gap_abs = tol_gap_rel = tol_feas = 1e-9` (FC bei `q = 5` zusätzlich `1e-8`), höchstens 500 Iterationen. SCS `eps_abs = eps_rel = 1e-7`, `acceleration_lookback = 10`, linearer Löser `qdldl` bzw. `cpu_dense` (CSV, Spalte `status_scs`); `q = 7`: `eps = 1e-6`, Zeitgrenze 3000 s. Zufallszahlen nur in der Blockdiagonalisierung (`numpy` Seed 1, Prüfmatrix Seed 7); das Ergebnis hängt davon nicht ab (Prüfung §2).
- **Hardware:** Intel Xeon @ 2,10 GHz, 4 Kerne, 15 GiB. Bis zu drei Prozesse gleichzeitig; drei parallele Läufe um 05:50 UTC wurden vom Speicherwächter beendet (§6) und einzeln wiederholt.
- **Zeit:** Beginn 05:18 UTC, Gate 0 bestanden 05:34 UTC (16 min). Letzter Rechenlauf bis 07:20 UTC, Bericht bis 07:40 UTC. Laufzeiten je Lauf in der CSV.
- **Durchsatz:** `moves/sec` entfällt (keine lokale Suche).
- **Bestwert:** siehe Tabelle §4; `unc`/Orbits entfallen.
- **Belegart:** SDP-Werte **numerisch** (Löserausgabe; bei `q = 5` beide Löser auf 2·10⁻⁶ einig, bei `q = 7` nur SCS, Zeitgrenze, Primal/Dual auf 5·10⁻⁵ einig). Die **Schranken `M ≤ 11` (`q = 5`, alle drei Lagen) und `M ≤ 23` (`q = 7` FC)** sind durch gerundete duale Zertifikate mit Gleitkomma-Fehlerschranke belegt (§5): Rechnung mit Rundungsanalyse, nicht exakt rational, nicht gegengelesen.

## 1. Modell

`V = F_q^4`, `A = {0} ∪ (V ∖ K)`, `A' = A ∖ {0}`. Für eine Packung `R`, `m = #R`:
`g(a) = #{r ∈ R : r + a ∈ R}/m`, `T(a,b) = #{r ∈ R : r + a, r + b ∈ R}/m`.

| Nr. | Bedingung | Beweis |
|---|---|---|
| 1 | `T(0,0) = 1`, `T(a,0) = T(a,a) = g(a)`, `T(a,b) = T(b,a) = T(−a, b−a)`, `0 ≤ T(a,b) ≤ min(g(a), g(b), g(a−b))` | Zählung; Substitution `r ↦ r + a`. Die drei oberen Schranken folgen aus `T ≤ g(erstes Argument)` auf der Bahn von `(a,b)` unter den beiden Symmetrien (erste Argumente `a, b, −a, b−a, −b, a−b`; `g(−a) = g(a)`). |
| 2 | `T(a,b) = 0`, falls `a`, `b` oder `a − b ∉ A`; `g = 0` auf `K ∖ {0}` | `R − R ⊆ A`. |
| 3 | `M3 = [T(a,b)]_{a,b ∈ A} ⪰ 0` | `M3 = (1/m) Σ_{r∈R} u_r u_rᵀ`, `u_r = 1_{R−r}` auf `A`. Die Zeile `*` aus dem Auftrag fällt mit der Zeile `0` zusammen (`T(0,b) = g(b)`, `T(0,0) = 1`), also ist `[[1, gᵀ],[g, T]] ⪰ 0` dasselbe wie `M3 ⪰ 0`. |
| 4 | `M4 = [g(a−b) − T(a,b)]_{a,b ∈ V} ⪰ 0` | `Σ_{x ∉ R} 1_{R−x} 1_{R−x}ᵀ` hat Eintrag `#{x : x+a, x+b ∈ R} − #{x ∈ R : …} = m·g(a−b) − m·T(a,b)`. Zeile/Spalte `0` ist identisch 0 und entfällt; gerechnet über `V ∖ {0}`. |
| LP | `ĝ(u) = Σ_a g(a) χ_u(a) ≥ 0`, für `g` skalarinvariant: `1 + Σ_{a∈H_u∖0} g(a) − (q−1)^{−1} Σ_{a∉H_u} g(a) ≥ 0` je projektiver Hyperebene `H_u` | `[g(a−b)] ⪰ 0` ist translationsinvariant, also durch Charaktere diagonal; Mittel über `c ∈ F_q^*` wie in [`R3_TQ_RESTMENGE_CHATGPT.md`](../R3_TQ_RESTMENGE_CHATGPT.md) §2.2. Aus 3 und 4 folgt es ohnehin (`[g(a−b)] = M4 + T̃`, `T̃ ⪰ 0`); es bleibt als lineare Bedingung im Modell. |
| Ziel | `max Σ_a g(a) = m` | |

**LP-Stufe** = nur `g`, Bedingungen 1, 2 und LP (ohne 3, 4). Das ist die projektive Delsarte-LP.

**Satz E (zusätzlich geprüft, nicht im Hauptmodell).** `g(a) + g(b) − T(a,b) ≤ 1`. Beweis: `#{r ∈ R : r+a ∈ R oder r+b ∈ R} ≤ m`, Inklusion-Exklusion. Ergebnis bei `q = 5` FC: 11,465819 statt 11,465818, also ohne Wirkung; nicht weiter verwendet.

## 2. Symmetrie und Blockreduktion

- `G` = alle `g ∈ GL(4,q)`, die die Menge der projektiven Spaltenpunkte von `Λ` erhalten. Berechnet über Rahmen-Abbildungen (fünf Spaltenpunkte in allgemeiner Lage auf alle geordneten 5-Tupel aus `Λ`), danach mal Skalare. `G` erhält `K` (geprüft), also ist das `G`-Mittel einer zulässigen Lösung zulässig.
- Ordnungen (projektiv × `q − 1`): `q = 5` FC `8·4 = 32`, FD `6·4 = 24`, zufällig `1·4 = 4`; `q = 7` FC `6·6 = 36`.
- Variablen nach Mittelung: `g` je `G`-Bahn auf `A'`; `T` je Bahn von Paaren `(a,b)` (`a, b, a−b ∈ A'`) unter `G` und den beiden Symmetrien aus Bedingung 1.
- Blockdiagonalisierung numerisch: Eigenräume eines zufälligen `G`-invarianten symmetrischen Elements der Kommutante sind irreduzibel; ein zufälliges unsymmetrisches Element verbindet die Eigenräume eines Isotypentyps. Reeller Typ: Block `m × m`. Komplexer Typ (Charaktere der Skalare der Ordnung `> 2`): hermitescher Block, reell als `2m × 2m`. Die Blockeinträge sind `⟨E, F_j F_lᵀ⟩/d` mit `G`-invariantem `F_j F_lᵀ`, also über Orbital-Repräsentanten berechnet.
- **Prüfung der Reduktion:** Für eine unabhängige zufällige invariante Matrix stimmen die Eigenwerte (mit Vielfachheit) der vollen Matrix und der Blöcke überein, relativer Fehler ≤ 1·10⁻¹⁴ in allen Fällen (Feld `red_err`). Zusätzlich löst SCS bei `q = 5` FC das Problem **ganz ohne Reduktion** (volle Matrizen `285 × 285` und `624 × 624`, nur `G`-gemittelte Variablen): 11,465818 (Dual 11,465818), 1263 s ([Ausgabe](sdp_restmenge/gate0_unreduziert_ausgabe.txt)).

| Lage | `#K` | `#A` | `|G|` | Variablen `g` / `T` | Blöcke M3 | Blöcke M4 |
|---|---:|---:|---:|---|---|---|
| `q = 5` FC | 341 | 285 | 32 | 14 / 210 | 15 Blöcke, größter 34 | 15 Blöcke, größter 78 |
| `q = 5` FD | 317 | 309 | 24 | 16 / 328 | 9, größter 48 | 9, größter 100 |
| `q = 5` zufällig | 317 | 309 | 4 | 77 / 1847 | 154, 78, 77 | 312, 156, 156 |
| `q = 7` FC | 1261 | 1141 | 36 | 33 / 2854 | 20, größter 66 | 20, größter 144 |

## 3. Gate 0

| Prüfung | Vorgabe | Messung | |
|---|---|---|---|
| G0.1 LP-Stufe `q = 5` FC | `175/11`, Abweichung `< 10⁻⁵` | 15,909090909 (Clarabel), Abweichung 4·10⁻¹⁰ | OK |
| G0.2 9er-Zeuge FC | zulässig, Ziel 9 | Ziel 9; roh (ungemittelt, volle Matrizen): kleinster Eigenwert M3 −6·10⁻¹⁶, M4 −4·10⁻¹⁶, `T ≤ min g` erfüllt, `g = 0` auf `K ∖ 0`; `G`-gemittelt: lineare Verletzung 0, kleinster Blockeigenwert −5·10⁻¹⁵ | OK |
| G0.3 `9 ≤ SDP ≤ 175/11` | | 11,465818 | OK |

Gate 0 lief von 05:18 bis 05:34 UTC. Auch die Zeugen FD (9), zufällig (9) und `q = 7` FC (13) ergeben zulässige Punkte mit ihrem Zielwert (Feld `zeuge`).

## 4. Ergebnisse

CSV: [`sdp_restmenge.csv`](sdp_restmenge.csv); alle Läufe mit Lösungsvektor `g`: [`sdp_restmenge/laeufe.jsonl`](sdp_restmenge/laeufe.jsonl).

| `q` | Lage | LP | SDP Clarabel | SDP SCS | Zertifikat | `M` | M4 am Optimum (kl. EW) | Stufe |
|---:|---|---:|---:|---:|---|---|---:|---|
| 5 | FC | 15,909091 (`175/11`) | 11,465818 | 11,465820 | `M ≤ 11,465830` ⇒ 11 | 9 (exakt) | 0,038 | M3 + M4 (beide Löser); M3 allein gleich |
| 5 | FD | 15,909091 | 11,314414 | 11,314415 | `M ≤ 11,314415` ⇒ 11 | 9 (exakt) | 0,037 | M3 + M4; M3 allein gleich |
| 5 | zufällig | 16,803279 | 11,790258 | 11,790258 | `M ≤ 11,790321` ⇒ 11 | 9 (exakt) | 0,031 | M3 + M4-Prüfung |
| 7 | FC | 34,428571 (`241/7`) | nicht gelaufen (Speicher) | 23,075707 | `M ≤ 23,079633` ⇒ 23 | `≥ 13` (bester Fund) | 0,026 | M3 + M4-Prüfung; SCS an der Zeitgrenze |

Laufzeiten (Wandzeit, Prozess): `q = 5` FC Clarabel 48 s, SCS 126 s, SCS ohne Reduktion 1263 s; FD Clarabel 100 s, SCS 237 s; zufällig SCS 1194 s, Clarabel 1211 s (13,8 GB); `q = 7` FC SCS 3111 s (davon 3000 s Löser). Blockgrößen §2 und CSV.

**Lesart.**
- Bei `q = 5` senkt die SDP die LP-Schranke in allen drei Lagen um 4,4 bis 5,0 Punkte; ganzzahlig `M ≤ 11` statt 15 (FC, FD) bzw. 11 statt 16 (zufällig), jeweils zertifiziert. Der wahre Wert 9 wird nicht erreicht; die SDP schließt rund 64 % der Lücke zwischen LP und `M`.
- Die gesamte Verbesserung kommt aus Bedingung 3 (M3). Bedingung 4 ist am Optimum nicht aktiv (Zeile „M4 am Optimum“): Der Lösungspunkt der Stufe „LP + M3“ macht M4 strikt positiv definit, ist also zulässig für die volle SDP; da die volle SDP höchstens den Wert der Stufe „LP + M3“ hat, sind beide Werte gleich.
- Bei `q = 7` FC fällt die Schranke von 34,43 auf 23,08 (−11,35). Bezogen auf `q²`: LP `0,64 q²` (`q = 5`) und `0,70 q²` (`q = 7`), SDP `0,46 q²` und `0,47 q²`. Zwei Punkte geben keinen Trend; ob die SDP für alle `q` unter `(1 − c) q²` bleibt, ist offen.

## 5. Zertifikat

[`zertifikat.py`](../../../scripts/fernziel/sdp_restmenge/zertifikat.py). Für jede Packung `R` ist `x` = `G`-Mittel von `(g, T)` zulässig und liegt in `[0,1]` je Komponente. Für `λ ≥ 0` (lineare Zeilen `Gx ≤ h`) und `Y ⪰ 0` gilt

`m − 1 = wᵀx ≤ λᵀh + ⟨Y, C⟩ + Σ_v x_v r_v ≤ λᵀh + ⟨Y, C⟩ + Σ_v max(r_v, 0)`, mit `r_v = w_v − (Gᵀλ)_v + ⟨Y, E_v⟩`.

- `Y` ist die aus den Blöcken zurückgerechnete volle Dualmatrix über `A` (bzw. `V ∖ 0`), negative Eigenwerte auf 0 gesetzt, `Y = L Lᵀ` mit Gleitkomma-`L`: PSD nach Konstruktion. Geprüft wird gegen die exakten 0/1-Label-Matrizen `E_v`, nicht gegen die numerische Blockbasis.
- Rundung: `|fl(L Lᵀ) − L Lᵀ| ≤ γ_n |L||L|ᵀ` (Higham, Satz 3.5), Summen mit `γ` der Termzahl, alle Fehler nach oben aufgeschlagen (Gesamtfehler ≤ 5·10⁻¹¹). Die Restterme `Σ max(r_v, 0)` tragen die Ungenauigkeit des Lösers: `q = 5` ≤ 7·10⁻⁵, `q = 7` 0,0040.
- Ergebnis: `q = 5` FC `M ≤ 11,46583` (Clarabel, mit M4) und `11,46585` (SCS); FD `M ≤ 11,31442`; zufällig `M ≤ 11,79032`; `q = 7` FC `M ≤ 23,07963`. Die letzte Schranke ist neu gegenüber `M ≤ 34` (LP-Zertifikat aus RESTMENGE); bester Fund bleibt 13.
- Belegart: Rechnung mit Rundungsanalyse. Nicht exakt rational und von niemandem gegengelesen; für **B** wäre eine Gegenprüfung (z. B. rationale Rundung von `L` und exakte Summen) nötig.

## 6. Abweichungen und Grenzen

- **Volle SDP bei `q = 7` und zufällig nur indirekt.** Mit M4 hat `A` 1,8·10⁸ (zufällig) bzw. rund 5·10⁸ (`q = 7`) Nichtnullen; das passt nicht neben die anderen Läufe in 15 GiB. Gerechnet ist die Stufe „LP + M3“. Ihr Optimum macht M4 strikt positiv definit, ist also zulässig für die volle SDP; da die volle SDP höchstens den Wert von „LP + M3“ hat, sind beide gleich. Bei `q = 5` FC und FD ist das durch die volle Rechnung bestätigt (gleiche Werte).
- **Zweiter Löser bei `q = 7` fehlt.** Clarabel bricht bei `q = 7` FC an der Speichergrenze ab (13 GB, KKT-Füllung durch 2 887 dichte Variablen). SCS lief bis zur Zeitgrenze 3000 s (`solved (inaccurate)`, `eps = 1e-6` nicht erreicht; Primal 23,075707, Dual 23,075653). Die Schranke `M ≤ 23` hängt daran nicht: Das Zertifikat gilt für jedes `(λ, Y)`.
- **Zufällige Lage:** nur Skalare als Symmetrie (`|G| = 4`), daher große Blöcke; Clarabel (LP + M3) brauchte 13,8 GB und 20 min und lief allein, nach `q = 7`.
- **Speicher:** Drei parallele Läufe (05:42–05:50 UTC) wurden vom Speicherwächter beendet (FD SCS, zufällig SCS, `q = 7` Clarabel); ein erster SCS-Lauf `q = 7` (05:56–06:14, ohne Dualausgabe) wurde von mir abgebrochen und mit Fortschrittsanzeige und Zertifikat neu gestartet. Werte stammen nur aus vollständigen Läufen.
- **Clarabel-Status `AlmostSolved`** bei mehreren Läufen: `1e-9` nicht ganz erreicht; Primal- und Dualwert liegen auf 10⁻⁵ beieinander und stimmen mit SCS überein.
- **`q = 9` FC nicht gerechnet.** Nach Auftrag nur, wenn `q = 7` in unter 30 min lief; der maßgebliche Lauf brauchte 52 min. Vorbereitet ist es (`#A = 3241`, `|G| = 576` = 72 · 8, 7 + 1514 Variablen, M3-Blöcke ≤ 90, Reduktionsfehler 1,6·10⁻¹⁴); Prüfwert wäre 27.
- **Satz E** (`g(a) + g(b) − T(a,b) ≤ 1`) bringt bei `q = 5` FC nichts und ist nicht im Hauptmodell.
- **Code während der Sitzung umgebaut** (Speicher: Blockaufbau nur oberes Dreieck, Blöcke nach dem Aufbau von `A` freigegeben; Erzeugende für große Gruppen). Frühere Läufe in `laeufe.jsonl` stammen vom Stand davor; `q = 5` FC nach dem Umbau gleich nachgerechnet (11,465818, Zertifikat 11,465829).
- **Budget:** rund 2 h 25 min Wandzeit von 3 h (05:18–07:43 UTC), davon rund 85 min Rechenzeit im längsten Strang (`q = 7`: 18 min abgebrochen + 52 min); keine Reproduktionsläufe außer der Nachrechnung `q = 5` FC.

## 7. Reproduktion

```bash
pip install clarabel==0.11.1 scs==3.3.2 numpy scipy
cd scripts/fernziel/sdp_restmenge
python3 sdp_restmenge.py --q 5 --lage FC --stufe lp  --solver clarabel                  # Gate 0.1
python3 sdp_restmenge.py --q 5 --lage FC --stufe sdp --solver clarabel --eps 1e-8 --zeuge  # Gate 0.2, 0.3
python3 sdp_restmenge.py --q 5 --lage FC --stufe sdp --solver scs --scs-ls cpu_dense
python3 sdp_restmenge.py --q 5 --lage FC --stufe sdp --solver clarabel --zertifikat
python3 sdp_restmenge.py --q 7 --lage FC --stufe sdp --nur-m3 --solver scs --scs-ls cpu_dense --eps 1e-6 \
        --time-limit 3000 --verbose --zertifikat                                    # ~52 min, ~7,5 GB
python3 gate0_unreduziert.py                                                            # ohne Reduktion, ~20 min
python3 tabelle.py ../../../docs/fernziel/messung/sdp_restmenge/laeufe.jsonl ../../../docs/fernziel/messung/sdp_restmenge.csv
```

Ausgabe des `q = 7`-Laufs: [`sdp_restmenge/q7_fc_scs_ausgabe.txt`](sdp_restmenge/q7_fc_scs_ausgabe.txt). Dateien: `geom.py` (Körper aus `scripts/fernziel/ideen/abnahme_k4l_bau_check.py`, Lagen und Zeugen aus RESTMENGE §1.3, Stabilisator), `model.py` (Variablen, M3, M4, Zeugenpunkt), `blockdiag.py`, `solve.py`, `zertifikat.py`, `sdp_restmenge.py`, `tabelle.py`, `gate0_unreduziert.py`. Prüfsummen: [`sdp_restmenge/SHA256SUMS`](sdp_restmenge/SHA256SUMS).

## 8. Folgerung für die Korang-Leiter

- Nach der Entscheidungsregel **trägt** die Drei-Punkt-SDP: `q = 5` FC 11,47 `≤ 12`.
- Sie sieht deutlich mehr als die LP: `q = 5` rund 64 % der Lücke zu `M = 9`, `q = 7` FC von 34 auf 23 (zertifiziert). Die ganze Wirkung kommt aus M3 (Lovász-artige Bedingung auf `A`); M4 und Satz E sind an diesen Punkten wirkungslos.
- Sie erreicht `M` nicht (`q = 5`: 11 statt 9). Für die Korang-Leiter zählt die Ordnung: Die Messung gibt `0,46 q²` und `0,47 q²` bei `q = 5, 7`; die LP lag bei `0,64 q²` und `0,70 q²`. Ob die SDP `M(Λ) ≤ (1 − c) q²` für alle `q` liefert, sagen zwei Punkte nicht.
- Vorschlag (Entscheidung Justus): `q = 9` FC als Prüfwert (vorbereitet, Lauf in Minuten wegen `|G| = 576`) und `q = 11` FC als nächster Messpunkt für die Ordnung; dazu eine Gegenprüfung des Zertifikats `M ≤ 23` (exakt rational). Ein Beweis für alle `q` bräuchte eine explizite duale Lösung (Struktur von `Y` über den `G`-Bahnen), die hier nicht versucht ist.
