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

## Nachtrag zu #461 – Wie häufig greift das Zählargument?

Außerhalb der Stufen, ungeprüft, kein Status. Ausgangscommit
`848f75abd9a2d87a0ce06f69ee7d138d2f9bab00`.

**476.928 von 50.713.344 kompatiblen, geordneten und beschrifteten Paaren
(0,9404 %) erzwingen schon durch die Zahl der zw-Paare einen Aufpreis.**
Genau diese Paare bestehen aus zwei Sechspunktschnitten mit identischer
zw-Projektion. Bei den übrigen 50.236.416 Paaren sind mindestens sieben
zw-Paare belegt. Die Häufigkeit eines Aufpreises insgesamt bleibt offen.

### Was vollständig gezählt wurde

[Das Startskript](../../scripts/fernziel/j4_zw_464/count.sh) prüft zuerst
#461 bytegleich. Es ergänzt eine temporäre Kopie des C-Programms aus #451
um die Maskenausgabe bei Gleichheit und beschränkt die Profilliste auf
die fünf Einträge für k=2,3. Die bisherigen Zählwerte und Minima stimmen.
Aus 88 bzw. 56 reduzierten Treffern stellt [count.py](../../scripts/fernziel/j4_zw_464/count.py)
alle Beschriftungen wieder her (je Achse alle 24 Wertpermutationen,
Duplikate entfernt). Das kehrt sowohl die Ebenensortierung als auch die
Normierung der ersten Ebene vor der Wahl der gemeinsamen Fläche um.

Es bleiben 34.560 bzw. 6.912 Schnitte. Erst jetzt wird die Ebene 0
ausgezeichnet. Innerhalb jeder ihrer 208 möglichen **exakten** Belegungen
bilden wir alle geordneten Paare einschließlich gleicher Kopien. Für die
Zählung genügt das Produkt der Häufigkeiten pro k und zw-Menge. Keine
Umbenennung eines Partners beim Zusammenfügen. Jede zw-Menge hat Größe
4+k. Die sieben xy-Paare sind die Nullzeile und Nullspalte des Quadrats.

### Klassenbefund für genau sechs belegte zw-Paare

| Punkte auf der gemeinsamen Fläche | Paare | Neue Punkte für fünf Projektionen | Neue Punkte für sechs, mindestens |
|---:|---:|---:|---:|
| 1 | 352.512 | 9 | 10 |
| 2 | 82.944 | 9 | 11 |
| 3 | 41.472 | 9 | 10 |

**Warum neun immer reichen.** Für z wählen wir je einen vorhandenen Wert
aus jeder der drei Ebenen x=1,2,3 am Rand y=0 und ebenso am anderen Rand
für y=1,2,3. Der vollständige Test der Randdaten zeigt, dass sich auf beiden
Seiten dasselbe Multiset wählen lässt. Gleiches gilt unabhängig für w.
Für die drei möglichen Multisettypen geben folgende Gitter in jeder Zeile
und Spalte genau die drei zum gewählten Randwert komplementären Werte.

| Randfolge auf beiden Seiten | Gitter, zeilenweise |
|---|---|
| 000 | 123 / 231 / 312 |
| 003 | 231 / 312 / 120 |
| 123 | 230 / 301 / 012 |

Die Einträge werden auf die tatsächlichen Werte und die jeweilige Reihenfolge
der Ränder übertragen. Nur die neun freien Zellen werden gefüllt. Die beiden
Gitter zusammen liefern dort je einen Punkt. Weniger geht wegen xy nicht.

**Warum zehn manchmal ausscheiden.** Bei zehn neuen Punkten muss jedes der
zehn fehlenden zw-Paare genau einmal erscheinen. Fehlt ein z-Wert in ebenso
vielen x-Ebenen, wie er unter den zehn Paaren vorkommt, muss jedes Vorkommen
in eine dieser Ebenen. Ebenso für w und für y. Bei allen 82.944 Paaren der
mittleren Zeile findet der Test ein fehlendes Paar mit disjunkten erlaubten
Ebenenmengen auf mindestens einer Seite. Ob elf überall reichen, bleibt offen.

### Nur zwei weitere Paare exakt gelöst

Jeweils dieselbe Tripelliste als yzw und xzw. Die Minima zählen alle Punkte.

| Tripel | Belegte zw | Fünf | Sechs | Aufpreis |
|---|---:|---:|---:|---:|
| 002 011 020 100 203 330 (#461) | 6 | 18 | 19 | 1 |
| 001 010 102 203 220 330 | 6 | 19 | 21 | 2 |
| 000 011 022 033 101 202 303 | 7 | 19 | 20 | 1 |

Beim zweiten Paar müsste 00 zugleich in x=3 (wegen z=0) und x=1
(wegen w=0) liegen. Beim dritten Paar lässt der Prüfer aus #461 alle
48 Gitterkombinationen mit neun neuen Punkten durchlaufen. Mindestens
zwei zw-Paare fehlen stets. Hier erkennt das reine Zählargument den
Aufpreis also nicht. Alle oberen Schranken belegen die geprüften Punktlisten
in der [Rohausgabe](../../scripts/fernziel/j4_zw_464/pairs.txt), zusammen mit
der Verteilung nach beiden k, Flächengröße und Anzahl belegter zw-Paare.

`J4-ZW-PAARE`, 16.12.2026, CA 4–6–4, deterministisch auf einem Thread
(AMD EPYC 9V74), 3,87 s plus 4,18 s und 4,15 s Reproduktion. Ab Repo-Wurzel
mit C-Compiler und Python 3 ausführbar.

```sh
sh scripts/fernziel/j4_zw_464/count.sh | diff -u scripts/fernziel/j4_zw_464/pairs.txt -
```
