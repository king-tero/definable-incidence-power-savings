"""Exact exponent and normalisation tests for the two sides of a grid."""

import json
from fractions import Fraction as F


def require(ok, data):
    if not ok:
        raise ArithmeticError(data)


def split_checks(s, t):
    r, m = s - 1, s - 3
    # There are h active columns in the star, including the test.
    count = 0
    for h in range(max(1, t - r), min(m, t) + 1):
        left, right = (1, h), (r, t - h)
        require(tuple(u + v for u, v in zip(left, right)) == (s, t), (s, t, h))
        require(0 <= m - h <= r + m - t and 0 <= t - h <= r, (s, t, h))
        for twice_row_cost in (1, 2):
            # Twice the exponent for rho^i sigma^j at the two extremes of
            # rho=a^x, sigma=a^(1-x), 1/2 <= x <= 1.
            def cost(i, j):
                return i * twice_row_cost + j * (2 - twice_row_cost)

            target = cost(s, t)
            require(target <= s + t, (s, t, target))
            require(max(cost(*left), cost(*right)) <= target, (s, t, h))
            require(cost(s, 0) <= target, "row replacement")
            require(cost(r, t - 1) + 2 == target, "marked deletion")
            require(cost(1, t - 1) + s + t >= target, "anchor error")
        count += 1
    require(count > 0, (s, t))
    return count


def main():
    largest = 160
    pairs = splits = 0
    examples = {}
    for s in range(4, largest + 1):
        m, r = s - 3, s - 1
        d, e, n = s + m * r, r * s + r, s * s
        require((n - d, n - e) == (r * (s - m), 1), "grid dimensions")
        for j in range(1, r + 1):
            total = s + j * r
            require(2 * total - 2 * s - j * s == j * (s - 2), "anchor overlap")
            prev = total - r
            require(2 * total - 2 * s - prev == s - 2 + (j - 1) * r, "star overlap")
        for t in range(s, 2 * s - 3):
            splits += split_checks(s, t)
            pairs += 1
            saving = F(2, s + t)
            exponent = 2 * s - 1 - saving
            require(F(1, s) >= saving > 0, "thin threshold")
            crossover = s * saving / (2 * s - 1)
            require((s - crossover) * (2 - F(1, s)) == exponent, "classical bound")
            if s == t:
                require(exponent / s == 2 - F(1, s) - F(1, s * s), "balanced case")
            if s <= 7:
                examples[f"{s},{t}"] = [str(exponent), str(exponent / s), str(crossover)]
    require(examples["4,4"] == ["27/4", "27/16", "1/7"], examples["4,4"])
    print(json.dumps({"max_s": largest, "pairs": pairs, "splits": splits,
                      "q_exponent_n_exponent_crossover": examples}, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
