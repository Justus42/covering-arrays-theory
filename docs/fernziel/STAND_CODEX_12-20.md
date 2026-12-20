# Wo der Überschuss erzwungen wird

20.12.2026 · Codex · `main` bei [7dc2d6d](https://github.com/Justus42/covering-arrays-theory/commit/7dc2d6d), einschließlich [Nachtrag 117](R3_TQ_ABNAHME_2_CLAUDE.md). Auswahl für den Theorieauftrag, kein neuer Literatur- oder Tabellenabgleich. Die Belegarten folgen den verlinkten Registern. A steht für maschinelle Prüfung im jeweiligen Umfang, B für gegengelesene Argumente und C für noch ungeprüfte Argumente.

Der gemeinsame Maßstab ist $\Delta(t,k,q)=\mathrm{CAN}(t,k,q)-q^t$. Ein Lift liefert ein Array und damit eine obere Schranke. Ein Hindernis für denselben Lift kann andere Bauarten offenlassen. Genau diese Trennung entscheidet, welche Ergebnisse sich für die [Fernfragen](FERNZIEL.md) verwenden lassen.

## Vier Fernfragen

| Bereich | Was trägt | Wo die bisherigen Methoden enden |
|---|---|---|
| R1, Stärke 3, $q+2$ Spalten, $q$ ungerade | K4 gibt $9\Delta^2>q^3$ ab $q=101$ (A). Auf $q=2^h-1$ kostet Fusion höchstens $3q^2+3q$. | Die lokale Relaxation lässt Exponent $3/2$ zu. Paarminimalität verhindert große zweite Momente selbst bei quadratischem Überschuss nicht. Ein voller RS-Kern kostet schon $\Omega(q^{7/3})$. Offen bleiben die Ordnung und insbesondere Bauten unter quadratischem Überschuss. [K4 und Grenzen](FERNZIEL.md), [Gegenzeugen](R1_PAARMINIMAL_QUADRATISCH.md) |
| R2, $t=q-1$, $q+2$ Spalten, $q$ ungerade | R2-K gibt $(1-o(1))q^{t-2}$ von unten (B). Der Rangbau mit Labels liefert $O(q^{t-1})$ bei beschränkter Lücke zur Primzahlpotenz unter $q$. | Eine stärkere Lochschranke für Punktierungen scheitert an Rang-Arrays. Ausdünnen dieses Baus verspricht im Mittel zu wenig. [Kopplung](R2_R3_KOPPLUNG.md), [Rangbau](R3_OBEN.md), [Register](../ANSAETZE.md) |
| R3, $k=t+2$ | Bei $q=s+1$ mit $s$ Primzahlpotenz und $t\ge2q-2$ steht die Ordnung $\Theta(q^{t-1})$ (A). | Die Konstante, die übrigen Alphabete und vor allem $t=q$ bleiben offen. Die Rangklasse selbst hat eine Untergrenze der Ordnung $q^{t-1}$. Die Obergrenze für große Stärke löst die Diagonale von unten nicht. [Anzeigetafel](FERNZIEL.md) |
| R4, $3\le t\le q$, $k=q+2$ | Die beiden Randbereiche R1/R2 und die Diagonale geben verschiedene Zugänge. Für festes $q-t$ liefert die Rangmethode auf der genannten Folge $O(q^{t-1})$. | Im Inneren ist nach der [Literaturkarte](../LITERATURE_CHECK_CAN_QPLUS2.md) selbst die Existenz nichtlinearer Index-1-OAs für viele Parameter ungeklärt. Vor einer wachsenden Untergrenze steht dort bereits die Frage $\Delta>0$. |

## Lemma Z und die Wahl des Angriffs

Gesucht ist $\Delta(q,q+2,q)=\omega(Q)$ bei $Q=q^{q-2}$. Man muss für **jede** feste Konstante $C$ das Fenster $\Delta\le CQ$ schließlich ausschließen. Welche Aussagen dafür schon reichen würden, hängt von der Arrayklasse ab.

- Für beliebige Arrays liefern die blinden Ecken (Nr. 277–279, B) bei $q=4,5,6$ die Intervalle $[294,328]$, $[3459,4250]$, $[50191,70761]$ mit den Obergrenzen der [Übergabe](../UEBERGABE_R3R4_2026-12-20.md). Die gemeinsame Würfelbilanz allein ist ausgereizt. Die Bahnsuche für $q=5$ kam auf 4550, die Nachoptimierung von 4250 fand keine Verbesserung. Das sind Suchbefunde.
- Bei höchstens einem Treffer je Koordinatengerade erzwingen Kugelüberschneidungen viele Paare auf großen Flächen. Über Teilkerne und Ankerschichten würde $M_\lambda=o(qc_\lambda)$ genügen, mit Matchingzahl $M_\lambda$ und Schichtüberschuss $c_\lambda$ (Nr. 283, 285). Unter Nabenarmut würde schon ein hinreichend kleiner fester Anteil von $q^2c_\lambda$ genügen (Nr. 302). Nabenarmut ist offen. Die Packungskontrolle für festes $c$ reicht nicht bis $c\asymp Q/q^2$ (Nr. 307). Ein Streifen zeigt, weshalb das kleine B-Glied keine notwendige Bedingung ist (Nr. 301). Die Fassung K5 repariert Satz 4 von Nr. 305. Mehrfach belegte Geraden bleiben ein eigener Fall. [Register §4](../THEOREMS.md), [Abnahme](R3_TQ_ABNAHME_2_CLAUDE.md)
- Hall-Transport und mehrere lokale Zählwege reproduzieren Identitäten. Der Spaltentausch hilft unter Symmetrie. Kleine Charaktersummen und wenige Kollisionen im Mittel sind miteinander verträglich, wenn man sie von der Überdeckung entkoppelt (Nr. 308–310, B nach #549). [Hebelsuche](claude/R3_TQ_LEMMA_Z_HEBEL_FABLE.md), [Gegenlese](R3_TQ_GEGENLESE_ABSCHLUSS_LEMMA_Z_GEMINI.md)
- **Gewählter Weg.** Z-T fragt nach Stabilität für kurze Arrays in einer lateinischen Hülle. Im linearen periodischen Fall steht Z7 bis Rang 7 qualitativ (Nr. 96). Ab Rang 8 fehlten eine Konzentrationsaussage und eine Schranke für Richtungen in großen Unterräumen. Ich benutze die tatsächliche Masse des Trägers in den Schnitten und wähle die zweite Projektionsrichtung erst, wenn der erste gemeinsame Raum feststeht. Der [Beweisvorschlag](R3_TQ_ZT_RANG8_CODEX.md) gewinnt den Faktor $q^{1/300}$ in Rang 7 und einem Teil von Rang 8. Er gilt auch direkt für lange Arrays unter der Hyperebenenannahme. Der [Zusatz mit Ausreißern](R3_TQ_ZT_AUSREISSER_CODEX.md) quantifiziert den Abstand zu einer solchen Hülle. Beides C. Im vollen Rang können sehr viele schwache Klassen die Fourierenergie tragen. Z-T für allgemeine Hüllen und der robuste Übergang zu Lemma Z bleiben offen.

## Weitere Ziele

Die [Konstruktionslinie](../../README.md) verbindet Bush und CKRS mit blockierenden Mengen und Vertreterlisten. [STATUS](../../STATUS.md) erfasst auch die späteren ca-tools-Merges #145, #150 und #162. Für Quadrate ist der Koeffizient von $q^{3/2}$ nach dem Stand in [§0](../THEOREMS.md) im Modell $M(R)$ gleich eins, mit Restlücke $O(q)$. Für Primzahlen stehen dort $91/68$ und $7/5$ als asymptotische Grenzen. Das alte Baer-Gerüst lässt sich bei $\sqrt q\ge4$ nicht wie geplant ergänzen. LIN-2D wechselt das Gerüst.

Bei $k=q+3$ bleiben das große Paket B und die Beweise P1–P11 von den bereits geprüften Einzelarrays getrennt. Für $M_3$ scheitert eine einheitliche Konstante größer als eins an [der Gegenfamilie](../extern/M3_UNTERGRENZE_codex.md). Die Schranke bei 13 ist 2964, das Ziel 3845 bleibt offen. Bei 3 liegen [drei Restfälle](messung/EXAKT_KLEIN.md) zwischen 42 und 43. Auch der [Korang-SDP-Weg](R3_TQ_EXAKT_SDP2_ABNAHME_CLAUDE.md) hat eigene Grenzen, darunter eine quadratische Untergrenze für den Wert der Relaxation. Die [Böden](boden/BODEN_ABGLEICH.md) und die [Paketfragen](../../STATUS.md) bleiben separate Aufgaben für eine eventuelle Meldung.

## Prüfprotokoll TQ-ZT-RANG8

Theorie und deterministische endliche Kontrollen am 20.12.2026. Ziel ist eine Untergrenze auf der Diagonale und in Z-T. Keine Zielzelle für eine Konstruktion, kein Suchbudget, Seed, Durchsatz, Bestwert oder Tabellenvergleich. AMD EPYC 9V74, ein Prozess, Python 3.12 ohne Zusatzpakete. Erstlauf 1,884 s, Wiederholungen 1,841 und 1,884 s, zusammen 5,609 s für den fertigen Prüfer. Ausgaben bytegleich.

```bash
python3 scripts/fernziel/zt_rang8/check.py | sha256sum
# 9f313004f2868991bb5796c2e3c60c608205346afebe2c753ebc995a06b0c3ac  -
```

Der [Prüfer](../../scripts/fernziel/zt_rang8/check.py) erfasst alle $8^7$ Formen über der Momentkurve mittels Skalarklassen und alle $3^8$ unabhängigen Färbungen. Viertes zentrales Moment jeweils $29939/512$ und $7784/27$. Über $\mathbb F_2^7$ prüft er alle 11.811 Dreiräume gegen vier repräsentative Paare, eines pro Schnittdimension. Bei identischen Räumen versagt die Alternative im Schlussschritt. Über $\mathbb F_3^6$ prüft er Parseval, die Klassenformel und 14.688 Massenübertragungen. Am [Zeugen W3](../../scripts/fernziel/zt_robust/zt_robust.py) sinkt bei 160 von 7.776 Übertragungen die positive Masse. Die Ungleichung mit Verlustterm hält immer. Bei nur einer Wahl der Höhenrichtung war kein Rückgang sichtbar, daher enthält die Kontrolle alle acht normierten Richtungen mit Nichtnullkoeffizienten und je drei Höhen. Diese Rechnungen prüfen einzelne Beweisschritte. Die asymptotischen Aussagen brauchen unabhängige Gegenlese.
