# Abnahme: J1 (Satz T + K4a), J2 (isolierte Flächen), SATZ-T-MESSUNG — 08.12.2026

- **Lieferungen** (unverändert):
  - [`R3_TQ_SATZ_T_KONSTANTE_CHATGPT.md`](R3_TQ_SATZ_T_KONSTANTE_CHATGPT.md) (J1)
  - [`R3_TQ_ISOLIERT_CHATGPT.md`](R3_TQ_ISOLIERT_CHATGPT.md) (J2)
  - Messung Claude Code: [`messung/SATZ_T_MESSUNG.md`](messung/SATZ_T_MESSUNG.md), PR #288, hier eingemischt
- **Prüfer:** Claude (Orchestrator), fremd zur Autorschaft.
- **Reproduktion:**
  - J1: C++-Suche und Python-Prüfung liefen unverändert; die Rohausgabe ist gleich, auch der 391-Zeilen-Zeuge.
  - J2: Code lief unverändert, die Rohausgabe ist zeichengleich.
  - Messung: eigene Gegenrechnung direkt aus den ca-tools-Dateien. Ergebnis für CA(340;4,6,4) und CA(4250;5,7,5): rechte durch linke Seite von Satz T 6,43 bzw. 8,06, außerdem `A = S` in beiden Fällen. Das stimmt mit dem Bericht überein.

## Urteil

| Teil | Aussage | Prüfung | Status |
|---|---|---|---|
| J1 J1–J2 | `Σ_𝒩 ab = X + M_𝒩`. Satz T ohne Zerlegung folgt schon aus K4a | von Hand | **B** |
| J1 J3 | verschärfte Kopplung `G ≥ (X_d − (q+1)|U∖C|)_+` für echte Arrays | von Hand: `X − G = Σ_{p∉C} (D(p)−1)_+`, Außenpunkte in `U` höchstens `q+1` | B |
| J1 J5–J8 | Grenze: ein additives S₂-Konto mit abstrakter Gitterinzidenz erfüllt K4a, L4, Satz T (alle Zerlegungen) und J3, mit `d/q^{q−2} → 3` | von Hand. Das Konto ist nicht geometrisch; das ist klar abgegrenzt | B (Grenze der Relaxation) |
| J1, Hinweis zu `3 + 10⁻⁷` | Laut B3 sei `10⁻⁷` nur eine Quote und die Konstante `3 + 10⁻¹⁸` | **Missverständnis wegen zu enger Lesebasis.** `3 + 10⁻⁷` (für `q ≥ 2,5·10¹⁹`) stammt aus D ([Abnahme C/D](R3_TQ_CD_ABNAHME_CLAUDE.md)), nicht aus B3. Der Fehler liegt im Auftrag J1, der D nicht nannte. Am Repo-Stand ändert sich nichts | — |
| J2 I1 | Exakt isolierte Flächen sind Permutationen, ihre Punktmenge ist schnittunabhängig. Typen: auf dem Gitter genau 2, auf den belegten Geradenstücken außerhalb genau 1 | von Hand: Singleton-Wände plus L0.2 | **B** |
| J2 I2 | Nachbar einer isolierten Fläche: gemeinsame Gerade unbelegt, Projektionen disjunkt; N5 folgt | von Hand | **B** |
| J2 I3 | Kapazität der gemeinsamen Geraden: `Σ t ≥ q−1` auf dem Rest. Sind dort alle Typen ≤ 2, folgt `h + h' ≤ (q+1)/2` | von Hand: Jede der `q−1` übrigen Richtungen braucht eine nichtleere Projektion auf `L` | B |
| J2 I4 | Unter reiner Isolation (R): `d ≥ (8 − O(1/q)) q^{q−2}` | von Hand: `W₂ ≥ (q−1)B − (q+1)d`, `W₂ ≤ (q+1)Jd/4` über drei Maxima je Schnitt und `3·C(n,3) = qJ` | B (bedingt durch R) |
| J2 I5 | Exakte Dreibein-Flächen (`h = (q−1)/2`) tragen höchstens `1/3 + O(1/q)` des Überschusses, auch gemischt | Kernschritt geprüft: Restpunkt vom Typ genau `q−1`, höchstens 3 Geraden je Restpunkt. Die Zählung `U`/`E` nur überflogen | B− |
| J2 Gegenbeispiel I3b | echte dichte Menge in `[9]^{11}` mit zwei isolierten Viererflächen und Typ-8-Punkt | reproduziert | B |
| Messung | Satz T rechts/links 4,44 / 6,43 / 8,06; `ρ̄` 1 / 1,567 / 1,675; schwere Flächen nie vereinzelt; bei `q = 5` 68 % in Blöcken; `A = S` | Kernzahlen unabhängig nachgerechnet (`q = 4, 5`) | **B** |

## Bewertung

**J1 ist negativ, aber klärend.** Satz T bringt ohne Geometrie nichts über K4a hinaus. Die Kombination aller Zählbedingungen endet bei 3. Eine Konstante über 3 braucht die geometrische Lage der Gitter. Genau das tun B3/D und J2.

**J2 ist der erste Beweis einer Konstante über 4 unter M3P, aber nur bedingt.** Es gilt 8 für rein isolierte Konten. Bei Dreibein-Flächen exakter Größe begrenzt der Satz ihren Anteil am Überschuss auf ein Drittel. Es fehlt die robuste Fassung für Konten, die nur teilweise isoliert sind.

**Die Messung erdet beides.** Echte, fast optimale Arrays nutzen die isolierte Bauweise gar nicht: Keine einzige schwere Fläche ist vereinzelt. Bei `q = 5` liegen sie in Blöcken. Satz T lässt dort den Faktor 6 bis 8 Luft. Das stützt die Vermutung, dass die wahre Ordnung über `q^{q−2}` liegt. Satz T K3 sagt: Schichtbauweise kostet `Ω(q^{q−1})`. Bewiesen ist das nicht.

## HANDOVER

```
HANDOVER
run: ABNAHME-J1-J2-MESSUNG (08.12.2026)
branch: claude/abnahme-j-messung-1208 (enthaelt PR #288)
result: J1: Kombination K4a + L4 + Satz T endet bei 3 (B, Grenze der Relaxation); J2: I1-I3 B, unter reiner Isolation d >= (8 - O(1/q)) q^{q-2} (B, bedingt), Dreibein-Endpunkt hoechstens 1/3 Anteil (B-); Messung: echte Arrays ohne isolierte schwere Flaechen, Satz-T-Spielraum x6,4 / x8,1 (B)
evidence: Liefercode J1, J2 reproduziert; eigene Gegenrechnung Messung (ca-tools 0030f9b-Dateien CA_340_4_6_4, CA_4250_5_7_5)
verified: verifiers/ unveraendert (sha256sum -c 3/3, git diff main leer)
unverified: J2 I5 Zaehlung U/E nur ueberflogen
deviations: J1-Auftrag nannte D nicht (Lesebasis), daher dessen Anmerkung zu 3 + 10^-7
next: robuste Dichotomie isoliert/nicht isoliert fuer gemischte Konten (Ziel c > 3 + 10^-7 fuer echte Arrays)
```
