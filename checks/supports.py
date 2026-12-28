"""Exact finite checks of the support and rectangle counts in Sections 2 and 3."""

import json
from itertools import combinations, product
from math import comb


def require(ok, context):
    if not ok:
        raise ArithmeticError(context)


def centred_pairs():
    # Two labels over each vertex. Label choices affect the allowed edges.
    vertices = list(product(range(2), repeat=4))
    labels = [(p, tag) for p in vertices for tag in range(2)]
    neighbours = []
    for p, tag in labels:
        row = set()
        for j, (x, label) in enumerate(labels):
            if (sum(p[i] * x[i] for i in range(3)) + p[3] + x[3]) % 2 == 0:
                if (tag + label + p[0] * x[1]) % 2 == 0:
                    row.add(j)
        neighbours.append(row)
    pairs = [[len(a & b) for b in neighbours] for a in neighbours]
    require(max(pairs[i][j] for i, j in product(range(32), repeat=2)
                if labels[i][0] != labels[j][0]) <= 4, "distinct vertices")
    cells = [[i for i, (p, _) in enumerate(labels) if p[0] == bit] for bit in (0, 1)]
    masses = []
    for u in vertices:
        mask = [int((sum(a * b for a, b in zip(u, p)) + tag * p[1]) % 2)
                for p, tag in labels]
        f = [0] * len(labels)
        for cell in cells:
            count = sum(mask[i] for i in cell)
            for i in cell:
                f[i] = len(cell) * mask[i] - count
            require(sum(f[i] for i in cell) == 0, cell)
        pushed = [sum(f[i] for i, row in enumerate(neighbours) if j in row)
                  for j in range(len(labels))]
        mass = sum(a * a for a in pushed)
        require(mass == sum(f[i] * f[j] * pairs[i][j]
                            for i, j in product(range(32), repeat=2)), u)
        for v in vertices:
            g = [(-1) ** (sum(a * b for a, b in zip(v, p)) + tag * p[1])
                 for p, tag in labels]
            cut = sum(a * b for a, b in zip(pushed, g))
            require(cut * cut <= len(g) * mass, (u, v))
        masses.append(mass)
    require(max(masses) > min(masses), "nonconstant example")
    return {"tested_pairs": len(vertices) ** 2, "scaled_masses": masses}


def balanced_minimum(total, slots, k):
    a, b = divmod(total, slots)
    return (slots - b) * comb(a, k) + b * comb(a + 1, k)


def rectangles():
    # Up to row permutations, exhaust all 5-by-4 binary matrices.
    from itertools import combinations_with_replacement

    totals = {}
    for h in (1, 2, 3):
        tuples = [sum(1 << j for j in cols) for cols in combinations(range(4), h)]
        matrices = sharp = 0
        # Remove the first h-set of columns at the star stage.
        retained = tuples[1:]
        for rows in combinations_with_replacement(range(16), 5):
            degrees = [row.bit_count() for row in rows]
            stars = sum(comb(d, h) for d in degrees)
            require(stars >= balanced_minimum(sum(degrees), 5, h), rows)
            bad = sum(row & tuples[0] == tuples[0] for row in rows)
            sizes = [sum(row & mask == mask for row in rows) for mask in retained]
            require(sum(sizes) == stars - bad, rows)
            direct = sum((a & b & c & d & mask) == mask
                         for a, b, c, d in combinations(rows, 4) for mask in retained)
            lower = balanced_minimum(stars - bad, len(retained), 4)
            require(direct == sum(comb(n, 4) for n in sizes) >= lower, rows)
            sharp += int(direct == lower > 0)
            matrices += 1
        require(sharp > 0, h)
        totals[h] = {"row_multisets": matrices, "positive_sharp_examples": sharp}
    return totals


if __name__ == "__main__":
    print(json.dumps({"centred": centred_pairs(), "rectangles": rectangles()},
                     indent=2, sort_keys=True))

