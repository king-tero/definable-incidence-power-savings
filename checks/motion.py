"""Tangent spans in local models of Section 6, in small characteristics."""

import json


def rank(vectors, p):
    basis = {}
    for v in vectors:
        row = list(v)
        for i in range(len(row)):
            x = row[i]
            if not x:
                continue
            if i not in basis:
                inv = pow(x, -1, p)
                basis[i] = [inv * y % p for y in row]
                break
            row = [(y - x * z) % p for y, z in zip(row, basis[i])]
    return len(basis)


def test(s, p):
    r, m = s - 1, s - 3
    # The row directions are a basis supplied by the original line and its exchanges.
    # On column j, the s test normals are coordinate forms in cyclic order.
    normals = [[1 + (j + 2 * k) % (p - 1) for k in range(s)] for j in range(m)]
    alpha = [[int(i == j) if i < m else (j + i) % p for i in range(s)]
             for j in range(m)]
    directions = []
    for omitted in range(s):
        block = []
        for i in range(s):
            v = [int(h == i) for h in range(s)]
            for j in range(m):
                k = (omitted + j) % s
                y = [0] * s
                y[k] = -alpha[j][i] * pow(normals[j][k], -1, p) % p
                if (alpha[j][i] + sum(a * b for a, b in zip(normals[j], y))) % p:
                    raise ArithmeticError("direction outside the star tangent")
                v += y
            block.append(v)
        directions.append(block)
    d = s + m * r
    full = rank([v for block in directions for v in block], p)
    missing_row = rank([v for block in directions[:-1] for v in block], p)
    missing_exchange = rank([v for block in directions for v in block[1:]], p)
    if (full, missing_row, missing_exchange) != (d, d - m, d - 1):
        raise ArithmeticError((s, p, full, missing_row, missing_exchange))
    return full


def main():
    result = {p: {s: test(s, p) for s in range(4, 17)} for p in (2, 3, 5, 11)}
    print(json.dumps({"full_ranks": result, "rank_drop_controls":
                      2 * sum(len(row) for row in result.values())},
                     indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
