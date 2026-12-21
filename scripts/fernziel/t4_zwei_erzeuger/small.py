"""Enumerate the two colourings for q=5,7 via exact covers of pairs and triples."""

from itertools import combinations


def check(q):
    n = q - 1
    pairs = list(combinations(range(q), 2))
    triples = list(combinations(range(q), 3))
    blocks = pairs + triples
    conflicts = {
        (a, b): i
        for i, (a, b) in enumerate(
            (a, b)
            for a, b in combinations(range(len(blocks)), 2)
            if n not in blocks[a] + blocks[b]
            and len(set(blocks[a]) & set(blocks[b])) == 1
        )
    }
    by_item = [[] for _ in blocks]
    pair_masks = [sum(1 << pairs.index(p) for p in combinations(t, 2)) for t in triples]

    def rows(start, used, chosen):
        leave = [i for i in range(len(pairs)) if not used >> i & 1]
        if all(sum(x in pairs[i] for i in leave) in (0, 2) for x in range(q)):
            row = leave + chosen
            mask = sum(1 << i for i in row)
            signature = sum(
                1 << conflicts[k] for k in combinations(row, 2) if k in conflicts
            )
            for i in row:
                by_item[i].append((mask, signature))
        for i in range(start, len(triples)):
            if not used & pair_masks[i]:
                rows(i + 1, used | pair_masks[i], chosen + [len(pairs) + i])

    def covers(left, signature):
        if not left:
            yield signature
            return
        i = (left & -left).bit_length() - 1
        for row, bits in by_item[i]:
            if row & left == row:
                yield from covers(left ^ row, signature | bits)

    rows(0, 0, [])
    signatures = list(covers((1 << len(blocks)) - 1, 0))
    print(q, "colourings", len(signatures), flush=True)
    distinct = set(signatures)
    print(q, "signatures", len(distinct), flush=True)
    print(q, "compatible", any(not a & b for a in distinct for b in distinct))


for order in (5, 7):
    check(order)
