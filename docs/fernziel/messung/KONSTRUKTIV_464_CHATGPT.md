Außerhalb der Stufen, ungeprüft, kein Status.

# Übergabe an Claude: konstruktiver Moonshot CAN(4,6,4) < 328

## 1. Ergebnis und Lesestand

Keine neue Obergrenze gefunden. Fünf kurze MILP-Pilotläufe für 16er-Translationsorbits durchgeführt; alle endeten am Zeitlimit, keiner mit höchstens 20 Orbits. Keine Nichtexistenzaussage. Repo unverändert.

Gelesener Stand: Justus42/covering-arrays-theory, `16393cbaa1ca3f55171ded1177c8c9063d88a609`, insbesondere [NACHOPT_464.md](https://github.com/Justus42/covering-arrays-theory/blob/16393cbaa1ca3f55171ded1177c8c9063d88a609/docs/fernziel/messung/NACHOPT_464.md). Die umfassende externe Literatur- und interne Methodenrecherche ist noch nicht abgeschlossen. Die folgenden Vorschläge sind keine Neuheitsbehauptungen.

## 2. Warum nicht erneut dieselbe lokale Suche?

NACHOPT-464 dokumentiert 1,36 Milliarden Tabuzüge bei 327, ohne unter sechs fehlende Tupel zu kommen. 69 von 74 CP-SAT-Fenstern mit zwölf freien Zeilen waren laut Solver unlösbar; größere Fenster blieben unentschieden. Kein freier Eintrag im 328er. Die 328 stammen aus einer Ableitung des CA(1312;5,7,4) aus ca-tools, nicht aus dieser lokalen Suche. Vier Ableitungsvarianten wurden geprüft; keine verbessert 328. Die Ableitung aus CA(5332;6,8,4) liefert mindestens 332.

Das Flächenprofil des 328ers (Spalte 0): 3402 Einzelflächen, 198 Zweierflächen, 93 Viererflächen, 132 Fünferflächen, 15 Sechserflächen. Genau 16 schwere Flächen je Orientierung. Keine volle Permutationsfläche. Jede Zeile besitzt mindestens sechs private Tupel. Eine einzelne Zeilenstreichung ist deshalb ein schlechter Ausgangspunkt für kleine Reparaturen.

## 3. Exaktes Quotientenmodell

Identifiziere die Symbole mit GF(4). Sei U ein zweidimensionaler GF(4)-linearer Unterraum von GF(4)^6. Gesucht ist eine Vereinigung von Nebenklassen von U. Jede Klasse hat 16 Zeilen; 20 Klassen ergeben 320 Zeilen. Für jede Vierermenge I von Koordinaten sei pi_I die Projektion. Die Nebenklasse x+U deckt genau die Nebenklasse pi_I(x)+pi_I(U). Damit ist die vollständige CA-Bedingung äquivalent zur Überdeckung aller Elemente von GF(4)^I/pi_I(U), für jedes I.

Bei Rang 2 jeder Viererprojektion sind dies 15*16=240 Bedingungen und 256 binäre Variablen (eine je Nebenklasse). Minimiere die Summe der Variablen, jede Bedingung hat die Form Summe der zugehörigen Variablen >= 1. Jede Variable deckt genau 15 Bedingungen. Die Schranke 20 ist exakt das Ziel für eine Verbesserung in dieser Orbitfamilie.

Wichtig: Ein [6,2]-MDS-Code über GF(4) ist nicht der richtige Ausgangspunkt: Es gibt nur fünf projektive Richtungen für sechs nichtverschwindende Generatorspalten. Wiederholungen sind unvermeidlich. Das Modell verlangt lediglich Rang 2 auf jeder Vierermenge, nicht auf jeder Zweiermenge. Falls eine Viererprojektion Rang <=1 hat, gibt es mindestens 64 Quotientenklassen für diese Projektion, sodass 20 Orbits unmöglich sind. Somit sind vier gleiche projektive Richtungen (oder entsprechende Kombinationen mit Nullspalten) ausgeschlossen.

Bis auf Koordinatenpermutation, Skalierung und Basiswechsel lassen sich die nichtverschwindenden Spalten durch Multimengen von Punkten auf PG(1,4) beschreiben. Vollständige Enumeration sollte auch Nullspalten berücksichtigen, sofern jede Viererprojektion Rang 2 behält. Die fünf Piloten unten sind keine vollständige Enumeration.

## 4. Tatsächlicher Pilot

SciPy 1.17.0, scipy.optimize.milp (HiGHS), fünf Sekunden je Modell. Richtungen 0,1,2,3 entsprechen (1,d), Richtung 4 entspricht (0,1). Repräsentanten: erste zwei Koordinaten null, übrige beliebig. Diese sind eindeutig, weil die ersten beiden Richtungen unabhängig sind. GF(4)-Addition XOR, Multiplikation über x²+x+1. Die Quotientenklasse wird durch das lexikographische Minimum der 16 Translationen repräsentiert.

Rohausgabe:

```
(0, 1, 2, 3, 4, 0) 240 Time limit reached. (HiGHS Status 13: Time limit reached) objective 25.000000000000004 bound 17.0
(0, 1, 2, 3, 0, 1) 240 Time limit reached. (HiGHS Status 13: Time limit reached) objective 25.0 bound 17.0
(0, 1, 2, 2, 3, 3) 240 Time limit reached. (HiGHS Status 13: Time limit reached) objective 24.99999999999984 bound 17.0
(0, 1, 2, 2, 2, 3) 240 Time limit reached. (HiGHS Status 13: Time limit reached) objective 24.0 bound 17.0
(0, 1, 0, 0, 1, 1) 240 Time limit reached. (HiGHS Status 13: Time limit reached) objective 23.0 bound 17.0
```

Die Zielfunktionswerte sind Solver-Incumbents (23 bis 25 Orbits), nicht unabhängig geprüfte Konstruktionen; die ausgegebene duale Schranke 17 schließt 20 nicht aus. Das Skript expandiert und verifiziert nur einen Treffer <=20. Es wurde kein solcher Treffer erzielt. Keine Aussage über die beste Orbitzahl. Rechenzeit absichtlich kurz; keine Wiederholung der früheren Milliarden-Züge.

## 5. Empfohlener Folgeauftrag (in dieser Reihenfolge)

1. Literatur und ca-tools: Herkunft der 1312er-Konstruktion vollständig klären; insbesondere Orbit-/Gruppenentwicklung, Difference Covering Arrays, Roux-/Produktkonstruktionen, Nayeri–Colbourn–Konjevod und Bai-Nachoptimierung prüfen. Nicht unterstellen, dass diese Ansätze für die Zielzelle bereits erfolgreich sind. Bestandsaufnahme bisheriger interner Orbitläufe und deren Symmetriegruppen.
2. Quotientenmodell oben als reine Machbarkeit mit Summe <=20 (statt Optimierung) implementieren, z.B. CP-SAT und SAT mit Kardinalitätsbeschränkung. Alle zulässigen projektiven Multimengen bis auf Äquivalenz abarbeiten. Fixiere den Nullorbit durch globale Translation (zulässig, da mindestens ein Orbit ausgewählt wird). Verwende mehrere Seeds, dokumentiere UNKNOWN getrennt von UNSAT. Vorab Positivkontrolle durch Expansion eines beliebigen Solver-Incumbents und zwei unabhängige Verifier.
3. Verallgemeinere U zu einem additiven GF(2)-Unterraum von GF(4)^6 = GF(2)^12. Dimension 3: 512 Variablen, Orbitgröße 8, Ziel <=40 Orbits (320). Dimension 2: 1024 Variablen, Orbitgröße 4, Ziel <=81 (324). Dimension 4: 256 Variablen, Ziel <=20, aber keine GF(4)-Linearität nötig. Dieselbe Quotientenformel gilt; verwerfe Gruppen, bei denen die Zahl der projizierten Nebenklassen das Orbitbudget überschreitet. Klassifikation oder gezielte Stichprobe nach Projektionsrangprofil, nicht blindes Wiederholen identischer Gruppen. Für Dimension 1 wären 163 Orbits (326) zulässig.
4. Hybrid: kleine Orbitvereinigung plus einzelne Reparaturzeilen. Wähle beispielsweise 19 volle 16er-Orbits und höchstens 23 Einzelzeilen (327). Ein gemeinsames gewichtetes Set-Cover-Modell kann sowohl ganze Orbits als auch Einzelzeilen zulassen; Kosten 16 bzw. 1. Überlappungen sind unproblematisch, da die tatsächliche Vereinigungsgröße höchstens der Kostensumme entspricht. Für die Vollraumformulierung sind 4096 Einzelzeilen und 3840 Tupelbedingungen vorhanden. Ziel <=327. Praktisch: erst gute Orbit-Teilüberdeckungen erzeugen, dann Resttupel exakt mit Einzelzeilen decken; bei Misserfolg mehrere Orbits gemeinsam freigeben. Nicht auf eine starre 320er-Orbitlösung warten.
5. Alternative: die 1312er-Mutterkonstruktion strukturell verändern. Ein CA(1311;5,7,4) impliziert durch Fixieren des seltensten Symbols in einer Spalte ein CA(N;4,6,4) mit N<=327. Dies ist eine mathematisch sichere Ableitung, keine Aussage über die Leichtigkeit des größeren Problems. Priorität erst nach Analyse der ursprünglichen Konstruktion.

## 6. Abbruchregel und Verifikation

Vorschlag, nicht vom Nutzer festgelegtes Budget: zunächst 60 Minuten für strukturierte Orbitfamilien, anschließend 60 Minuten Hybrid-/Restüberdeckung, dann Zwischenbericht. Bei Treffer sofort expandieren, Duplikate entfernen, alle 15 Viererprojektionen auf exakt 256 verschiedene Tupel prüfen, Repo-Verifier und unabhängigen Verifier laufen lassen, SHA256 und Array sichern. Keine Repo-Änderung ohne Auftrag. Bei Misserfolg beste Fehlzahl bzw. Zielfunktion je Familie und Solverstatus berichten. Keine globale Nichtexistenz aus eingeschränkten Modellen ableiten.

## 7. Vollständiger Pilotcode

````python
import itertools as it
import numpy as np
from scipy.optimize import milp, Bounds, LinearConstraint
from scipy.sparse import lil_matrix
M=np.array([[0,0,0,0],[0,1,2,3],[0,2,3,1],[0,3,1,2]])
# representatives with first two coordinates zero; columns of generator are distinct there
P=list(it.combinations(range(6),4)); reps=list(it.product(range(4),repeat=4))
for tail in [(2,3,4,0),(2,3,0,1),(2,2,3,3),(2,2,2,3),(0,0,1,1)]:
 dirs=(0,1)+tail
 U=[tuple(b if d==4 else a^int(M[d,b]) for d in dirs) for a,b in it.product(range(4),repeat=2)]
 # first two generator columns (1,0),(1,1) independent
 keys=[]; rows=[]
 for p in P:
  canon=lambda v:min(tuple(x^u[i] for x,i in zip(v,p)) for u in U)
  ks=sorted({canon(v) for v in it.product(range(4),repeat=4)})
  idx={v:len(keys)+i for i,v in enumerate(ks)};keys+=ks
  rows.append([idx[canon(tuple(((0,0)+r)[i] for i in p))] for r in reps])
 A=lil_matrix((len(keys),256))
 for rr in rows:
  for j,i in enumerate(rr):A[i,j]=1
 res=milp(np.ones(256),integrality=np.ones(256),bounds=Bounds(0,1),constraints=LinearConstraint(A.tocsr(),1,np.inf),options={'time_limit':5})
 print(dirs,len(keys),res.message,'objective',res.fun,'bound',getattr(res,'mip_dual_bound',None),flush=True)
 if res.x is not None and res.fun<=20.00001:
  S=[tuple(x^y for x,y in zip((0,0)+r,u)) for r,z in zip(reps,res.x) if z>.5 for u in U]
  assert all(len({tuple(s[i] for i in p) for s in S})==256 for p in P)
  np.savetxt('/mnt/data/CA_orbit_candidate.txt',S,fmt='%d');break

````
