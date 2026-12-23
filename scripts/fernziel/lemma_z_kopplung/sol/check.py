"""Exakte Kontrollen zu LEMMA_Z_KOPPLUNG_SOL.md, ohne externe Pakete."""

from collections import Counter, defaultdict
from itertools import combinations, product
from math import comb, isqrt
from pathlib import Path
from random import Random


ROOT = Path(__file__).resolve().parents[4]
SEED = 713


def neighbors(x):
    for i, current in enumerate(x):
        for value in range(len(x)):
            if value != current:
                yield i, x[:i] + (value,) + x[i + 1:]


def anchored_array(q, path):
    rows = [tuple(map(int, line.split())) for line in path.read_text().splitlines()]
    for anchors in combinations(range(q + 2), 2):
        old = [i for i in range(q + 2) if i not in anchors]
        layers = defaultdict(set)
        for row in rows:
            layers[tuple(row[i] for i in old)].add(tuple(row[i] for i in anchors))
        if all(layers[x].isdisjoint(layers[y]) for x in layers for _, y in neighbors(x)):
            assert len(layers) == q**q
            return anchors, dict(layers)
    raise AssertionError('Kein Ankerpaar mit (L)')


def face(x, i, j):
    return (i, j, x[:i] + x[i + 1:j] + x[j + 1:])


def data(q, layers):
    loads = Counter()
    occupancies = Counter()
    corners = Counter()
    records = []
    degrees = {}
    for x, colors in layers.items():
        directions = defaultdict(set)
        for i, y in neighbors(x):
            for color in layers[y]:
                assert i not in directions[color]
                directions[color].add(i)
        for color, indices in directions.items():
            degrees[x, color] = len(indices)
            if len(indices) >= 2:
                faces = tuple(face(x, i, j) for i, j in combinations(sorted(indices), 2))
                corners.update(faces)
                if len(colors) == 1:
                    records.append((x, color, faces, len(indices) - 1))
        for i, j in combinations(range(q), 2):
            f = face(x, i, j)
            loads[f] += len(colors) - 1
            for color in colors:
                occupancies[f, color] += 1
    assert len(occupancies) == q*q*len(loads)
    for f, m in occupancies.items():
        assert 1 <= m <= q
        corners[f[0]] -= m*(m - 1)
    assert all(value == 0 for value in corners.values())
    return loads, records, degrees


def xi(records, heavy, colors):
    return sum(min(sum(f in heavy for f in faces), cap)
               for _, color, faces, cap in records if color in colors)


def add_rows(q, layers, mode):
    enlarged = {x: set(colors) for x, colors in layers.items()}
    sheet_count = 0
    if mode == 'Scheiben':
        sheets = ((0, 1, 0, 0), (1, 2, 1, 0))
        words = [x for x in layers if any(x[i] == a and x[j] == b for i, j, a, b in sheets)]
        sheet_count = len(sheets)
    else:
        words = sorted(layers)
        Random(SEED).shuffle(words)
    all_colors = set(product(range(q), repeat=2))
    added = set()
    for x in words:
        forbidden = enlarged[x].union(*(enlarged[y] for _, y in neighbors(x)))
        available = all_colors - forbidden
        if available:
            enlarged[x].add(min(available))
            added.add(x)
        if len(added) == q**(q - 2):
            break
    return enlarged, added, sheet_count


def check_pair(q, layers, base, mode):
    enlarged, added, sheets = add_rows(q, layers, mode)
    loads, records, degrees = base
    new_loads, new_records, new_degrees = data(q, enlarged)
    assert new_degrees.keys() >= degrees.keys()
    r = len(added)
    d_plus = sum(map(len, enlarged.values())) - q**q
    directions = comb(q, 2)
    extra_loads = Counter(f for x in added for f in (face(x, i, j) for i, j in combinations(range(q), 2)))
    assert all(new_loads[f] == loads[f] + extra_loads[f] for f in loads)
    assert sum(new_degrees.values()) - sum(degrees.values()) == q*(q - 1)*r
    assert sum(comb(g, 2) for g in new_degrees.values()) <= q*directions*d_plus
    mixed_mass = 0
    for y in added:
        mixed_mass += directions*(len(layers[y]) - 1)
        mixed_mass += (q - 1)*sum(len(layers[z]) - 1 for _, z in neighbors(y))
        for i, j in combinations(range(q), 2):
            for a, b in product(range(q), repeat=2):
                if a != y[i] and b != y[j]:
                    z = y[:i] + (a,) + y[i+1:j] + (b,) + y[j+1:]
                    mixed_mass += len(layers[z]) - 1
    assert mixed_mass == sum(loads[f]*extra_loads[f] for f in loads)
    ell = isqrt(q)
    denominator = ell + 1
    error = denominator*ell*q*(q - 1)*r + 2*q*directions*d_plus
    all_colors = set(product(range(q), repeat=2))
    layer_sizes = Counter(color for colors in enlarged.values() for color in colors)
    normal = {color for color in all_colors if layer_sizes[color] <= q**(q - 2)}
    thresholds = sorted({0, 1, q, 2*q, q*q//2, max(new_loads.values()) - 1})
    comparisons = 0
    sheet_comparisons = 0
    max_promotions = 0
    least_populated = {min(layer_sizes, key=lambda color: (layer_sizes[color], color))}
    for colors in (all_colors, normal or least_populated):
        for b in thresholds:
            heavy = {f for f, k in new_loads.items() if k > b}
            after = xi(new_records, heavy, colors)
            before = xi(records, heavy, colors)
            assert denominator*(after - before) <= error
            for a in thresholds:
                if a >= b:
                    continue
                old_heavy = {f for f, k in loads.items() if k > a}
                moved = heavy - old_heavy
                max_promotions = max(max_promotions, len(moved))
                moved_mass = sum(loads[f] for f in moved)
                mixed_cut = sum(k*extra_loads[f] for f, k in loads.items() if k <= a)
                assert (b - a)*moved_mass <= mixed_cut <= a*directions*r
                assert denominator*(after - xi(records, old_heavy, colors) - q*moved_mass) <= error
                comparisons += 1
            if sheets and b >= sheets*q:
                old_heavy = {f for f, k in loads.items() if k > b - sheets*q}
                word_cost = q*(q - 1)*(sheets*q**(q - 2) + d_plus)
                assert denominator*(after - xi(records, old_heavy, colors) - word_cost) <= error
                sheet_comparisons += 1
    assert max_promotions > 0
    print(f'q={q}, {mode}: r={r}, d+={d_plus}, Mischmasse={mixed_mass}, '
          f'Vergleiche={comparisons}, Scheibenvergleiche={sheet_comparisons}, '
          f'max. Umbuchungen={max_promotions}')


def check_boxes():
    q = 7
    m = (q - 1)//2
    count = q**(q - 2)//m**q
    random = Random(SEED)
    alphabet = set(range(q))
    support, witnessed = set(), set()
    for _ in range(count):
        box = [sorted(random.sample(range(q), m)) for _ in range(q)]
        support.update(product(*box))
        for i, j in combinations(range(q), 2):
            if (i, j) == (0, 1):
                continue
            shell = box.copy()
            shell[i] = sorted(alphabet - set(box[i]))
            shell[j] = sorted(alphabet - set(box[j]))
            witnessed.update(product(*shell))
    assert len(support) <= q**(q - 2)
    assert 8*m*m > q*q
    assert 6*len(witnessed) >= q**q
    slopes = (1, 1, 2, 3, 4, 5, 6)
    for i, j in combinations(range(q), 2):
        base_colors = {((a + b) % q, (slopes[i]*a + slopes[j]*b) % q)
                       for a, b in product(range(q), repeat=2)}
        if (i, j) == (0, 1):
            assert len(base_colors | {(a, (b + 1) % q) for a, b in base_colors}) == 2*q
        else:
            assert len(base_colors) == q*q
    print(f'Quader q={q}: T={count}, Masse={len(support)}/{q**(q - 2)}, '
          f'bezeugte Woerter={len(witnessed)}/{q**q}, Ueberschuss je Zeugenflaeche >= {m*m}')


def main():
    inputs = {
        3: 'scripts/fernziel/kriterium_b_naben/modelle/CA_33_3_5_3_s1.txt',
        5: 'results/phase7/CA_4250_5_7_5.txt',
    }
    for q, path in inputs.items():
        anchors, layers = anchored_array(q, ROOT / path)
        print(f'Eingabe q={q}: {sum(map(len, layers.values()))} Zeilen, Anker {anchors}')
        base = data(q, layers)
        for mode in ('Scheiben', 'Verteilt'):
            check_pair(q, layers, base, mode)
    check_boxes()


if __name__ == '__main__':
    main()
