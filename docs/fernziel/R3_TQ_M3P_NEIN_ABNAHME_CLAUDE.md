# Abnahme: Auftrag H-Nein (lokale Ankerfortpflanzung unter M3P), ChatGPT 08.12.2026

- **Lieferung** (unverändert): [`R3_TQ_M3P_NEIN_CHATGPT.md`](R3_TQ_M3P_NEIN_CHATGPT.md). Auftrag: [H-Nein](auftraege/AUFTRAG_R3_TQ_M3P_NEIN.md). Lesestand der Lieferung `a1184bd`.
- **Prüfer:** Claude (Orchestrator), fremd zur Autorschaft.
- **Eigener Code:** [`r3r4_tq_h_nein_abnahme.py`](../../scripts/fernziel/ideen/r3r4_tq_h_nein_abnahme.py), Ausgabe [`ideen/r3r4_tq_h_nein_abnahme.txt`](ideen/r3r4_tq_h_nein_abnahme.txt). Der Code der Lieferung (§4) lief unverändert; der Rohoutput ist zeichengleich.

## Urteil

| Teil | Aussage | Prüfung | Status |
|---|---|---|---|
| H1.1 Singleton-Transfer | Ein Singleton ist in allen Schnitten derselbe Punkt; alle Geraden durch ihn sind belegt | von Hand (wie G §1) | **B** |
| H1.2 Ankerpin | Fläche `(m, ·, |π_z|) = (2, ·, 1)` und Singleton-Wände bei `z ≠ a` ergeben `π_z = {a}` | von Hand: Beide Punkte liegen bei demselben `z`; bei `b ≠ a` lägen zwei Punkte in einer Singleton-Fläche | B |
| H2 Lemma | H2a–d (nur Flächen- und Projektionsgrößen) sind unter M3P unvereinbar, für jedes `q ≥ 2` und mindestens 4 Achsen | Schritt für Schritt von Hand. I: Pin und Belegtheit von `L_x` ergeben `p_x` als Singleton-Punkt von `A_x`. II: Achsenwechsel über die Wand `F_ij*` bei `z = b` führt zu `b ∈ π_z(A_x) = {a}`, Widerspruch. III: Mit zwei regulären Werten oder einem regulären und einem `j*`-gepinnten Wert liegen beide Punkte von `F` bei `z = a`. Lückenlos | **B** |
| H3 Teiltests, Beispiel `A` | Schritt I allein: höchstens ein regulärer Wert in `R`. Eine bloße Zweierfläche neben Singletons ist nicht verboten (echte Menge `A` in `[9]^4`) | von Hand: alle sechs Determinanten von `A0` sind Einheiten mod 9. Liefercode reproduziert | B |
| §2 Einordnung C | G3 ist ein Spezialfall von H2 | Zuordnung von Hand gegen G3 und C §3 geprüft: Rolle von `i, j*, z, w`, reguläre Zeilen über AA-Singletons und D₂-Pins, Ausnahme `x₀ = p_i` | B |
| §2 Dreibein | H2 greift nicht, N5 schon | zutreffend | — |
| §3 Teil 2 | keine Konstante über 4, keine Ordnung. Es fehlt ein überschussgewichteter Strukturzwang | Begründung stimmig: Die Dichteschranken `λ/q` und `λ/q²` sind unbedingt; B3 reicht nur bis `ρ ≈ 1+ε`; über diesen Weg bräuchte man `ρ̄ ≥ 3/2 + η` | offen (richtig benannt) |
| Kontrollen | K2, Zufallsmenge, `A`, C-Zertifikate, N5 | reproduziert. Eigener Falsifikationstest `q = 5`, `[5]^5`, 60 echte Mengen (OA plus Zusatzpunkte): 11 340 Zielflächen, 10 mit Wand H2b, 0 Verletzungen. Reguläre Zeilen in `R` traten nicht auf; der Test ist an dieser Stelle schwach, die Beweiskraft liegt im Handbeweis | — |

## Bewertung

Teil 1 ist ein sauberer, tabellenfreier Satz. G3 wird zu einem lokalen Muster aus Zielfläche, Pin, Wand und Singleton, das nur Größen benutzt. Damit ist das Hindernis unabhängig von Summenregeln und Sonderachsen formuliert. Für den Auftrag ist das die erhoffte Verallgemeinerung.

Teil 2 fehlt, und die Lieferung sagt das klar. Die eigentliche Lücke heißt jetzt: **Billige Konten müssen das Muster H2 (oder N5) mit positivem Überschussgewicht enthalten.** Das ist eine Stabilitätsaussage für Quoten bis etwa `ρ̄ ≈ 3/2`, also weit über B3 hinaus (B3: `1+ε`). Das ist der Engpass der Nein-Route.

## Folgerung für die Planung

- Zuerst H-Ja abwarten. Ein M3P-Gegenkonto müsste genau die Muster H2 und N5 vermeiden. Seine Bauart zeigt, ob die Lücke echt ist.
- Kommt H-Ja ohne Konto zurück, ist der nächste Nein-Schritt eine Strukturtheorie billiger Schnitte für `ρ ≤ 3/2 + η`, als Klassifikation der lokalen Profile mit kleiner Quote. Das ist ein großer Auftrag und sollte zweigeteilt werden: erst Klassifikation per Rechnung bei kleinem `q` (Claude Code), dann Beweis (ChatGPT).

## HANDOVER

```
HANDOVER
run: ABNAHME-TQ-H-NEIN (08.12.2026)
branch: claude/tq-h-nein-abnahme-1208
result: H1/H2 (lokales, tabellenfreies Ankerfortpflanzungs-Lemma unter M3P) B; G3 Spezialfall von H2 B; Teil 2 offen: ueberschussgewichteter Strukturzwang fehlt (Stabilitaet bis rho ~ 3/2)
evidence: Liefercode reproduziert; scripts/fernziel/ideen/r3r4_tq_h_nein_abnahme.py (q = 5, [5]^5, 60 echte Mengen, 0 Verletzungen); H2 von Hand
verified: verifiers/ unveraendert (sha256sum -c 3/3, git diff main leer)
unverified: Falsifikationstest erreicht keine regulaeren Zeilen in R (schwach an dieser Stelle)
deviations: keine
next: H-Ja abwarten; danach ggf. Strukturtheorie billiger Schnitte bis rho ~ 3/2 (Rechnung, dann Beweis)
```
