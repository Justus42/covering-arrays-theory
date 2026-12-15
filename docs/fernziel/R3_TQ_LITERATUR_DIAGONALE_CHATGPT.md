# Literaturabgleich: Untergrenzen auf der CA-Diagonale (ChatGPT)

15.12.2026 · ChatGPT · Auftrag aus der Abnahme (Nachtrag 56) · von Justus als Chattext übergeben und hier unverändert im Inhalt abgelegt (Tracking-Parameter aus den Links entfernt). Keine Beweisprüfung, keine Repo-Änderung durch ChatGPT.

**Ergebnis:** Alle vier eigenen Untergrenzen liegen über den extern nachgewiesenen Vergleichswerten, auch gegenüber der aktuellen ca-tools-Datenbank (Commit `6837ab5`, 15.12.2026).

## 1. Numerische Neuheit

| Zelle CAN(t,k,v) | Bekannte externe Untergrenze | Quelle | Unsere Schranke | Neu?* |
|---|---|---|---|---|
| (4,6,4) | 257 | CKRS 2010; coveringarraytools.org | 293 (+36) | Ja |
| (5,7,5) | 3.126 | CKRS 2010; coveringarraytools.org | 3.372 (+246) | Ja |
| (6,8,6) | 47.952 | CKRS 2010; coveringarraytools.org | 49.410 (+1.458) | Ja |
| (5,7,4) | 1.028 | CKRS 2010; coveringarraytools.org | 1.172 (+144) | Ja, abgeleitet |

\* Nach dem recherchierten externen Literaturstand und vorbehaltlich der mathematischen Belegprüfung; kein absoluter Prioritätsnachweis.

Primärquelle: Colbourn, Kéri, Rivas Soriano, Schlage-Puchta (CKRS), *Covering and radius-covering arrays: Constructions and classification*, Discrete Applied Mathematics 158 (2010), [Volltext](https://old.sztaki.hu/~keri/arrays/Colbourn_Keri_Rivas-Soriano_Schlage-Puchta.pdf), §8, Tabellen Manuskriptseiten 29–31; alle vier Vergleichswerte in den Originaltabellen kontrolliert. Die [ca-tools-Untergrenzendatenbank](https://coveringarraytools.org/bounds/) bestätigt diese Werte. Die klassischen Colbourn-Onlinetabellen dokumentieren vor allem Obergrenzen und reichen allein nicht als Neuheitsnachweis.

Die Kobe-SAT-Arbeit 2010 (§3.4, Tabelle 3) bestätigt `CAN(3,5,3) = 33`. In *New Covering Array Numbers* (Izquierdo-Márquez, Torres-Jiménez, 2019) und neueren SAT-Arbeiten keine Vorwegnahme der vier Werte gefunden.

**Urteil 1:** Vier wahrscheinlich neue numerische Untergrenzen, drei direkt, eine abgeleitet (Spaltenfixierung ist bekannte Methode).

## 2. Methodische Neuheit

Engste Vorläufer: CKRS (2010), Satz 8.1 (Zählung erzwungener Mehrfachüberdeckungen, Verrechnung lokaler Überschüsse); Kokkala et al. (2020), Satz 1 (Doppelzählung von Zeilenübereinstimmungen); van Wee (1988), *Improved sphere bounds on the covering radius of codes* (Excess-Methode). Keiner verwendet die konkrete gemeinsame Dreischnittbilanz `5Z_C + 10T_C − 8r_C ≥ 20k_C` mit anschließender Verrechnung der Überlappungsvielfachheiten.

**Urteil 2:** Das Prinzip lokale Zählung plus globale Summation ist bekannt; die simultane Gewichtung dreier Defektgrößen erscheint eigenständig und wahrscheinlich neu. Eine nichtadditive Kopplung verschiedener Schnitte ist durch Nr. 219 nicht bewiesen.

**Empfehlung (ChatGPT):** Aussichtsreiche Publikationsresultate; endgültiger Prioritätsanspruch erst nach ergänzender Volltextprüfung der SAT-Folgearbeiten.
