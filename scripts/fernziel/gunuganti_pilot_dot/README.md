# Reproduktion
Python 3.12. Installiere requirements.txt in einer virtuellen Umgebung.
Dann `PYTHON=/pfad/zur/venv/bin/python sh run.sh`. Das ist der exakte
Replay der gespeicherten Zertifikate und Kontrollrechnungen, nicht der
erneute numerische Solverlauf. Die enthaltenen Originalmodule aus
Justus42/covering-arrays-theory PR #717 (Kopf d2b5861b2cb4252317a4c06038201fff1c00bb43)
sind unverändert. Alle weiteren Programme sind Pilotcode. Die .out-Dateien
dokumentieren numerische Rechnungen; keine Aussage stützt sich allein auf
ein Solver-Negativ. Die Kandidatengeneratoren exactcert.py und primal.py
sind numerisch; der verify-Modus ist exakt (rationale Zahlen).
