#!/usr/bin/env python3
"""Reproduce the geometric tests on prime-order Miquelian controls."""

from collections import defaultdict
from itertools import combinations, product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "staerke5_dreieck"))
from fastebene import Fastebene


def secant_labels(core, columns, q):
    """Index the two missing-line coordinates of each visible secant."""
    tables = {}
    for i, j in combinations(columns, 2):
        table = {(word[i], word[j]): labels for word, labels in core}
        assert len(table) == q**2
        tables[i, j] = table
    return tables


def oval_points(word, tables, q):
    """A missing point extends the arc exactly when it lies on no secant."""
    occupied = [set(), set()]
    for (i, j), table in tables.items():
        first, second = table[word[i], word[j]]
        occupied[0].add(first)
        occupied[1].add(second)
    return {
        (direction, value)
        for direction in range(2)
        for value in range(q)
        if value not in occupied[direction]
    }


def model(q):
    coefficients = list(product(range(q), repeat=3))
    words = [tuple((a + b*x + c*x*x) % q for x in range(q))
             for a, b, c in coefficients]
    labels = [
        [(c, (b + 2*c*x) % q) for a, b, c in coefficients]
        for x in range(q)
    ]
    return words, labels


def point_index(words, q):
    pencils = defaultdict(list)
    for index, word in enumerate(words):
        for i, symbol in enumerate(word):
            pencils[i, symbol].append(index)
    assert len(pencils) == q**2
    return pencils


def star(words, labels, pencils, pivot, q):
    i, symbol = pivot
    columns = [j for j in range(q) if j != i]
    core = [(words[index], labels[i][index]) for index in pencils[pivot]]
    tables = secant_labels(core, columns, q)
    # For every visible point, index its line through each missing point.
    through = {}
    for index in pencils[pivot]:
        for j in columns:
            for direction, value in enumerate(labels[i][index]):
                key = (j, words[index][j], direction, value)
                assert key not in through
                through[key] = index

    constraints = defaultdict(set)
    colors = {index: labels[i][index][0] for index in pencils[pivot]}
    for index, word in enumerate(words):
        if word[i] == symbol:
            continue
        candidates = oval_points(word, tables, q)
        assert candidates == {(0, labels[i][index][0])}
        direction, value = next(iter(candidates))
        colors[index] = value
        for j in columns:
            point = (j, word[j])
            base_circle = through[j, word[j], direction, value]
            local = [
                k for k in range(2)
                if labels[j][index][k] == labels[j][base_circle][k]
            ]
            assert len(local) == 1
            constraints[point].add((direction, local[0]))
    assert len(constraints) == q*(q - 1)
    assert all(entries == {(0, 0)} for entries in constraints.values())
    return constraints, colors


def verify_extension(words, colors, q):
    """Check all projections containing the reconstructed new column."""
    for i, j in combinations(range(q), 2):
        assert len({(word[i], word[j], colors[index])
                    for index, word in enumerate(words)}) == q**3


def direct_classes(words, labels, pencils, q):
    """Verify the two named classes before using the earlier direct FL test."""
    classes = {}
    for point, indices in pencils.items():
        i, _ = point
        directions = []
        for k in range(2):
            lines = defaultdict(list)
            for index in indices:
                lines[labels[i][index][k]].append(index)
            assert len(lines) == q
            for line in lines.values():
                assert len(line) == q
                for j in range(q):
                    if j != i:
                        assert len({words[index][j] for index in line}) == q
            directions.append(tuple(lines.values()))
        assert len({labels[i][index] for index in indices}) == q**2
        classes[point] = directions
    return classes


def check_stars(q):
    words, labels = model(q)
    pencils = point_index(words, q)
    full_check = q <= 7
    pivots = sorted(pencils) if full_check else [(0, 0)]
    if full_check:
        plane = Fastebene(words, q)
        assert plane.ist_oa()
        classes = direct_classes(words, labels, pencils, q)

    direct_count = 0
    for pivot in pivots:
        inferred, colors = star(words, labels, pencils, pivot, q)
        verify_extension(words, colors, q)
        if full_check:
            for point, entries in inferred.items():
                if point < pivot:
                    continue
                direct = {
                    (a, b) for a, b in product(range(2), repeat=2)
                    if plane.flach(pivot, classes[pivot][a], point, classes[point][b])
                }
                assert direct == entries
                direct_count += 1
    if full_check:
        assert direct_count == q**3 * (q - 1) // 2
    print(f"q={q}: Sternrekonstruktionen={len(pivots)}, "
          f"Bogenpruefungen={len(pivots)*q**2*(q - 1)}, "
          f"direkte FL-Tabellen={direct_count}")


def check_two_arms(q):
    xs = tuple(range(1, q))
    inverses = tuple(pow(x, -1, q) for x in xs)
    core = [(tuple((a + b*x) % q for x in xs), (a, b))
            for a, b in product(range(q), repeat=2)]
    tables = secant_labels(core, range(len(xs)), q)
    arms = [[], []]
    for a, b, c in product(range(q), range(q), range(1, q)):
        quadratic = tuple((a + b*x + c*x*x) % q for x in xs)
        rational = tuple((a + b*x + c*inv) % q for x, inv in zip(xs, inverses))
        assert oval_points(quadratic, tables, q) == {(0, a)}
        assert oval_points(rational, tables, q) == {(1, b)}
        arms[0].append(quadratic)
        arms[1].append(rational)
    assert set(arms[0]).isdisjoint(arms[1])

    triples = 0
    for i, j, k in combinations(range(len(xs)), 3):
        core_projection = {(word[i], word[j], word[k]) for word, _ in core}
        first, second = (
            {(word[i], word[j], word[k]): word for word in arm}
            for arm in arms
        )
        assert len(first) == len(second) == q**2*(q - 1)
        assert first.keys() == second.keys()
        assert core_projection.isdisjoint(first)
        assert len(core_projection) + len(first) == q**3
        for key, word in first.items():
            other = second[key]
            assert sum(a == b for a, b in zip(word, other)) == 3
        triples += 1
    print(f"q={q}: Zweiarme-Projektionen auf {triples} Spaltentripeln gleich, "
          f"je {len(arms[0])} Aussenwoerter; Ovalpunkte auf Gegenklassen")


if __name__ == "__main__":
    print("STAERKE5-2SAT-ASTRA | miquelsche Positivkontrollen")
    for order in (5, 7, 11, 17):
        check_stars(order)
        check_two_arms(order)
    print("OK")
