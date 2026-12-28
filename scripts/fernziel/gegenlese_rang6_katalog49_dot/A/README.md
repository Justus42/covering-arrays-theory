# Rang 6: unabhängige Kontrollen

Eingang: die 1470 RAUM-Zeilen und 3328 Anker-Zeilen (Rang 5 und 6)
aus scripts/fernziel/mds_obere_kante_p11_rang6/ausgabe.txt im CA-Repo,
SHA256 des vollständigen Originals laut SHA256SUMS:
12f5b89da4cc3c5bdeaf967724ab5dd387add8a5f5f407d5af82ac500aef46dc.
Die beiden Ausschnitte sind wörtlich übernommen.

geometry.py: direkte Rahmen- und F'-Kontrolle.
check.cpp: unabhängige Rekonstruktion der Permutationsbahnen, Rang- und
Uodd-Inklusionsprüfung, exakte Permutationsanzahl für **alle** Räume,
G-Fixpunkt für die gewählte Stichprobe.

Der G-Fixpunkt verwendet nur gewichtete Summen G; weder D, S, Grad
noch originalen Raumgenerator. t=2,...,6 genügt, weil t und 1-t
denselben Test in beiden Ordnungen ergeben. 1837 Bahnen einschließlich
der identischen Paarbahn (1836 verschiedene Paarbahnen), davon 1664
nichtorthogonal. Die Quotientensignatur ist die gerade Komponente um
Zentrum 3, modulo Konstanten, projektiv normiert. Die Gruppe zu 0
sind alle ungeraden Permutationen. Für jeden Rang-6-Raum U mit Uodd
ist die vollständige Menge der Permutationen in U die Vereinigung
der Nullgruppe und genau einer Signaturgruppe.

fullcert.cpp: zusätzlicher vollständiger G-Lauf. Zuerst wird versucht,
durch einen lokalen G-Löschbaum mit Tiefe höchstens zwei bei den Ersatzkanten das
Ankerpaar auszuschließen. Bei nicht entscheidender Kurzsuche wird
der vollständige G-Fixpunkt der verbleibenden Paare berechnet.
Eine nicht entschiedene Kurzsuche darf nicht als Ausschluss zählen.
Die NPROC-Parallelisierung ändert nur den Durchsatz. Die sechs
festen Teile werden jeweils mit der Referenzausgabe verglichen.
summarize.py prüft die Vollständigkeit des zusammengestellten Ergebnisses.

D,t,Anzahl im Kurzlauf protokollieren den versuchten Starttest; Ziel=0 ist ein ungenutztes Ausgabefeld. Konkrete tödliche G-Ziele siehe sample.txt.
