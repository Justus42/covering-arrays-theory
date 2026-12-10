# Auftrag (Fable über die Bridge): Moonshot M1, Stufe 1 — ein globales Transportgesetz für Fremdinzidenzen

**Modell:** Claude Fable 5.2, Denkstufe high, ein Durchgang. **Gegenlese:** ChatGPT (mit Code). **Abnahme:** Claude. Antwort auf Deutsch, knapp, höchstens etwa 5.000 Wörter. Jede Aussage mit Status: **Beweis**, **Skizze**, **Vermutung**, **widerlegt**. Schreib die Antwort, bevor das Denkbudget aufgebraucht ist.

## Lesebasis (alle mitgeschickt)

`R3_TQ_BESTANDSAUFNAHME_CHATGPT.md` (ganz; §2–§3 sind der Anlass), `R3_TQ_ABNAHME_TEILPERM_KETTE_CLAUDE.md` (Stand aller Ergebnisse vom 10.12.), `claude/R3_TQ_SATZ_E_FABLE.md` (K3′, Satz T′), `claude/R3_TQ_K2_INSELN_FABLE.md` (Satz I, Kopplung), `claude/R3_TQ_FAST_VOLL_FABLE.md` (Profile `δL ≈ 1`), `claude/R3_TQ_GERADENEINFACH_FABLE.md` (E\*, L\*, die Strukturterme), `docs/THEOREMS.md` §4.

## Rahmen

Die Bestandsaufnahme kommt zu dem Schluss: Die allgemeine Preisformel steckt schon in K3′ (`d·(q+1+J v̄) = (q−1)B + n₀ + qP₁`); Satz F ist ihre geradeneinfache Spezialisierung. Weitere Bilanzen für immer kleinere Unterklassen liefern nur Konstanten. Was fehlt, ist ein Gesetz, das kontrolliert, **wo** Fremdinzidenzen einer wertvollen Fläche relativ zu den Gittern anderer wertvoller Flächen landen. Satz T′ sagt: Wertvolle Gitter müssen in einem billigen Array verstreut sein. Das Dreibein zeigt lokale Verträglichkeit, nicht globale Existenz.

**Zielaussage von M1 (Gesamtziel, nicht dieser Stufe):** Für feste `C, ε > 0` gibt es `f_{C,ε}(q) → 0`, sodass bei `d ≤ CB/q²` die Gitterwerte aller `ε`-wertvollen Flächen zusammen höchstens `f_{C,ε}(q)·qJd` betragen. Das schlösse Lemma Z ohne Fallunterscheidung.

## Ziel dieser Stufe (eines)

**Ein Transportgesetz formulieren und am Papier testen:** eine Inzidenz- oder Gewichtsungleichung, die Außeninzidenzen einer wertvollen Fläche über gemeinsam fixierte Koordinaten zu Gitterinzidenzen anderer Flächen verfolgt, deren Kapazitätsseite **nicht** durch Dreibein-Konten sättigbar ist. Oder begründen, warum es mit den vorhandenen Mitteln kein solches Gesetz gibt.

Teilfragen, in dieser Reihenfolge:

1. **Formulieren.** Ein Kandidatengesetz in exakter Form (Bedarf ≤ Kapazität), ohne globale Typ-2-, Partner- oder Geradeneinfachheitsannahme. Benenne den Schritt, der eine **gemeinsame Koordinatenbelegung über mehrere Würfel** braucht und den ein isolierter 3- oder 4-Würfel nicht erfasst.
2. **Papiertest.** Das Gesetz an den bekannten Profilen prüfen: Dreibein (`q = 4`), Doppel-Dreibein, die FAST-VOLL-Profile bei `δL ≈ 1`, und das echte `CA(4250; 5, 7, 5)` (Messwerte in GERADENEINFACH §1.4). Trennt es die lokalen Scheinkonten von echten Arrays?
3. **Nur wenn 1–2 tragen:** Was folgt für Lemma Z, und welche erste Rechnung (ChatGPT/Codex) würde das Gesetz an echten Arrays prüfen?

## Abbruchregel (hart)

Sofort stoppen und die Stelle benennen, wenn: Bedarf und Kapazität beide wieder nur `Θ(qB)` sind; alle bisherigen Gegenprofile das Gesetz erfüllen; oder das Argument punktweise `D ≤ 2`, gleich große Partner oder Typ `≤ 2` zurückfordert. Eine Umbenennung der Zielaussage ist kein Ergebnis; ein lokales Argument nicht als global ausgeben.

## Form

Am Ende Tabelle: Teilfrage | Ergebnis | Status | was fehlt, dazu die tragenden Stellen für die Gegenlese. Untergrenzen nicht aufrunden; endliche Prüfungen nicht verallgemeinern.
