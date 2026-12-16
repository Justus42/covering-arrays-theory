Außerhalb der Stufen, ungeprüft, kein Status.

# J4 bei q = 4 – Was kostet die Projektion zw?

**18 Punkte für xy, xz, xw, yz, yw und 19 mit zw.** Der Aufpreis
für dieses Schnittpaar beträgt eine Zeile. Die Vollergänzung ist möglich.
Daraus folgt keine neue CAN-Untergrenze.

## Fixierte Schnitte

Basis ist main bei `2ebfbbcabea7025332dbb27883ae0aa6142c8725`.
Zu [J4, §§3–4 und 7](R3_TQ_KOPPLUNG_464_CHATGPT.md) verwende ich
den [Zeugen aus #451](../../scripts/fernziel/kopplung464_abnahme/raw.txt)
mit Maske `1152921538966651172` zweimal, gelesen als yzw bzw. xzw.
Beide Kopien treffen alle zwölf Ebenen und haben
`(k,Z,T,r) = (2,6,1,0)`, also `5Z+10T−8r = 40 = 20k`.

| Schnitt | Punkte in der Reihenfolge xyzw |
|---|---|
| x=0 | 0002 0011 0020 0100 0203 0330 |
| y=0 | 0002 0011 0020 1000 2003 3030 |

Beide Listen enthalten auf x=y=0 genau 0002, 0011 und 0020.
Die Vereinigung hat neun Punkte. Nur bei x und y beide ungleich null
dürfen Punkte hinzukommen.

## Zwei Zählbeweise mit Zeugen

* Für xy fehlen alle neun Paare aus {1,2,3}². Jeder weitere Punkt
  liefert ein Paar. Damit sind mindestens 9+9=18 Punkte nötig.
  Die Ergänzung `1123 1231 1312 2132 2210 2321 3111 3222 3303`
  deckt alle fünf Projektionen zusammen mit den fixierten Punkten.
* In zw liefern beide Schnitte dieselben sechs Paare. Es fehlen
  `01 10 12 13 21 22 23 31 32 33`. Also sind mindestens 9+10=19
  Punkte nötig. Die Ergänzung `1112 1221 1333 2131 2210 2322 3123 3232 3301 3313`
  liefert jedes fehlende Paar genau einmal und deckt auch die übrigen
  Projektionen. Die xy-Zelle 33 ist doppelt belegt.

Bei 18 Punkten enthält jede freie xy-Zelle genau einen Punkt. Für jedes
x≠0 sind die drei z-Werte daher eine Permutation der bei diesem x fehlenden
Werte. Dasselbe gilt für w. Das Skript bildet beide Gitter getrennt,
filtert nach yz bzw. yw und kombiniert alle Möglichkeiten. Unter den
16 Belegungen fehlen mindestens drei zw-Paare. Die kleinsten Lückenmengen
sind `01 13 33` und `10 31 33` (je zweimal). Kein Paar fehlt immer.
Der Aufpreis von eins setzt also eine Neuverteilung freier Punkte voraus.

[M4](R3_TQ_M4_CHATGPT.md) untersucht das C-Konto und
[N5](R3_TQ_F_FABLE_ABNAHME_CLAUDE.md) das Dreibein. Beide beantworten
den Vergleich mit zwei exakt fixierten J4-Schnitten bei q=4 nicht.

## Reproduktion

`J4-ZW-464`, 16.12.2026, lokale Zertifikatsprüfung zu CA(N;4,6,4).
Python 3, Standardbibliothek, deterministisch, ein Thread auf AMD EPYC 9V74,
rund 0,03 s je Prüfung. Keine Array-Suche. Positivkontrolle mit demselben
Prüfer am [328er](../../scripts/fernziel/nachopt464/out/CA_328_4_6_4_start_c0.txt),
letzte zwei Spalten 00, 25 Punkte, alle sechs Projektionen vollständig.
[Vollständige Punktlisten und Rohausgabe](../../scripts/fernziel/j4_zw_464/raw.txt).

```sh
python3 scripts/fernziel/j4_zw_464/check.py | diff -u scripts/fernziel/j4_zw_464/raw.txt -
```
