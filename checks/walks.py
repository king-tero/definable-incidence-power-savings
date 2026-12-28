"""Integral point-line matrices for the walk criterion and its counterexample."""

import json
from itertools import product


def transpose(a):
    return list(zip(*a))


def multiply(a, b):
    cols = transpose(b)
    return [[sum(x * y for x, y in zip(row, col)) for col in cols] for row in a]


def gram(a):
    return multiply(transpose(a), a)


def test(q):
    plane = list(product(range(q), repeat=2))
    line = [[int((y - m * x - c) % q == 0) for x, y in plane] for m, c in plane]
    bad = [[int(x == m or hit) for (x, y), hit in zip(plane, row)]
           for (m, c), row in zip(plane, line)]
    common = gram(line)
    expected = [[q * (u == v) + (u[0] != v[0]) for v in plane] for u in plane]
    if common != expected:
        raise ArithmeticError("wrong common-line count")
    fourth = multiply(common, common)
    if max(map(max, fourth)) != 2 * q**2 - q:
        raise ArithmeticError("four-step count")
    # Subtract the constant eigenspace. What remains is q times a projection.
    centred = [[v - 1 for v in row] for row in common]
    if multiply(centred, centred) != [[q * v for v in row] for row in centred]:
        raise ArithmeticError("incorrect centred spectrum")

    # On functions constant on vertical fibres and summing to zero, the line
    # operator vanishes. Adjoining x=m leaves (q-1) times the same function.
    tests = [[int(x == i) - int(x == 0) for i in range(1, q)] for x, y in plane]
    if any(any(row) for row in multiply(line, tests)):
        raise ArithmeticError("line kernel")
    if multiply(bad, tests) != [[(q - 1) * x for x in row] for row in tests]:
        raise ArithmeticError("missing exceptional subspace")

    # Two cells of unequal size test the denominator-clearing identity.
    tags = [int(x == 0 and y == 0) for x, y in plane]
    sizes = [tags.count(i) for i in (0, 1)]
    scale = sizes[0] * sizes[1]
    average = [[sizes[1 - a] * (a == b) for b in tags] for a in tags]
    bound = []
    for sign in (-1, 1):
        matrix = [[scale * (i == j) + sign * z for j, z in enumerate(row)]
                  for i, row in enumerate(average)]
        h = gram(multiply(line, matrix))
        cube = multiply(multiply(h, h), h)
        bound.append(sum(row[i] for i, row in enumerate(cube)))
    if not 0 < bound[0] < bound[1]:
        raise ArithmeticError("trace domination")
    return {"max_four_step": max(map(max, fourth)), "exceptional_dimension": q - 1,
            "signed_and_absolute_scaled_traces": bound}


if __name__ == "__main__":
    print(json.dumps({q: test(q) for q in (2, 3, 5, 7)}, sort_keys=True, indent=2))
