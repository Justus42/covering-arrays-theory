"""KORANG4-SUCHE, Befund zu Gate 0 (kein ILP): Ist das bekannte W (34 Punkte) im ILP-Modell
von F0 zulaessig? Zeilen A*x >= 1, x_0 = 1. Ausgabe auf stdout."""
import json, sys
import numpy as np
from korang4_gf import GF, Vec4
from korang4_suche import F0_LAMBDA, F0_W, build_ilp, k4_ok

F = GF(5); V = Vec4(F)
A, L = build_ilp(V, F0_LAMBDA)
x = np.zeros(V.n)
W0 = [V.encode(tuple(int(c) for c in s)) for s in F0_W]
x[W0] = 1
cov = A @ x
print(f"Modell F0: L = {L}, Zeilen = {A.shape[0]}, Variablen = {A.shape[1]}, Nichtnull = {A.nnz}")
print(f"bekanntes W: |W| = {int(x.sum())}, x_0 = {int(x[0])}, min Zeilensumme = {int(cov.min())}, "
      f"Zeilen < 1: {int((cov < 1).sum())} -> zulaessig = {bool((cov >= 1).all() and x[0] == 1)}")
rec = json.load(open(sys.argv[1]))
y = np.zeros(V.n); y[rec["W"]] = 1
cy = A @ y
print(f"ILP-Loesung: |W| = {int(y.sum())}, x_0 = {int(y[0])}, Zeilen < 1: {int((cy < 1).sum())}, "
      f"delta4 = {rec['delta4']}, K4 erfuellt = {k4_ok(5, rec['delta4'])}")
print(f"Ueberdeckung je Zeile, bekanntes W: {dict(sorted(zip(*np.unique(cov.astype(int), return_counts=True))))}")
print(f"Ueberdeckung je Zeile, ILP-Loesung: {dict(sorted(zip(*np.unique(cy.astype(int), return_counts=True))))}")
