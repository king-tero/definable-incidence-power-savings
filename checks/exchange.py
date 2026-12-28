"""Exact Mathieu exchange certificates (Python standard library only).

Run: python3 -B checks/exchange.py > checks/exchange.json
All displayed labels are 1-based. The permutation model is the one in the
companion paper's checks/groups.py. Schreier's lemma constructs pointwise
stabilizers. Breadth-first search gives the complete set orbits.
"""
import itertools
import json
import math


def need(condition, message):
    if not condition:
        raise ValueError(message)


def mul(a, b):
    return tuple(a[x] for x in b)


def inverse(a):
    out = [0] * len(a)
    for i, x in enumerate(a):
        out[x] = i
    return tuple(out)


def cycles(*parts):
    out = list(range(24))
    for part in parts:
        for x, y in zip(part, part[1:] + part[:1]):
            out[x - 1] = y - 1
    return tuple(out)


IDENTITY = tuple(range(24))
GENERATORS = [
    cycles(tuple(range(1, 24))),
    cycles((3,17,10,7,9), (4,13,14,19,5), (8,18,11,12,23), (15,20,22,21,16)),
    cycles((1,24), (2,23), (3,12), (4,16), (5,18), (6,10), (7,20),
           (8,14), (9,21), (11,17), (13,22), (15,19)),
]


class Chain:
    """Incremental stabilizer chain using Schreier generators and exact sifting."""
    def __init__(self, base):
        self.base, self.gens, self.child = tuple(base), [], None
        self.trans = {self.base[0]: IDENTITY} if self.base else {}

    def contains(self, h):
        if h == IDENTITY:
            return True
        if not self.base or h[self.base[0]] not in self.trans:
            return False
        residue = mul(inverse(self.trans[h[self.base[0]]]), h)
        return self.child.contains(residue) if self.child else residue == IDENTITY

    def add(self, h):
        if self.contains(h):
            return
        need(bool(self.base), 'nonidentity fixes complete base')
        self.gens.append(h)
        b = self.base[0]
        self.trans = {b: IDENTITY}
        queue = [b]
        for x in queue:
            for g in self.gens:
                if g[x] not in self.trans:
                    self.trans[g[x]] = mul(g, self.trans[x])
                    queue.append(g[x])
        if self.child is None:
            self.child = Chain(self.base[1:])
        for x, t in self.trans.items():
            for g in self.gens:
                self.child.add(mul(inverse(self.trans[g[x]]), mul(g, t)))

    def order(self):
        return len(self.trans) * (self.child.order() if self.child else 1) if self.base else 1


def group(gens, fixed=()):
    base = tuple(fixed) + tuple(x for x in range(24) if x not in fixed)
    chain = Chain(base)
    for h in gens:
        need(tuple(sorted(h)) == IDENTITY, 'invalid generator')
        chain.add(h)
    node = chain
    index = 1
    for x in fixed:
        need(node.base[0] == x, 'wrong stabilizer base')
        index *= len(node.trans)
        node = node.child
        need(node is not None, 'unexpected trivial stabilizer')
    need(index * node.order() == chain.order(), 'stabilizer index')
    need(all(all(h[x] == x for x in fixed) for h in node.gens), 'fixed point moved')
    return node


def orbit(gens, seed, ordered=False):
    seed = tuple(seed)
    seen, queue = {seed: IDENTITY}, [seed]
    for a in queue:
        for h in gens:
            b = tuple(h[x] for x in a)
            if not ordered:
                b = tuple(sorted(b))
            if b not in seen:
                seen[b] = mul(h, seen[a])
                queue.append(b)
    return seen


def labels(a):
    return [x + 1 for x in a]


def check_nonhexads(octad, octads):
    other = min(b for b in octads if len(set(octad) & set(b)) == 2)
    points = tuple(sorted(set(octad) ^ set(other)))
    transport = orbit(GENERATORS, points)
    need(len(points) == 12 and len(transport) == 2576, 'dodecad orbit')
    stabilizer = Chain(IDENTITY)
    for block, t in transport.items():
        for g in GENERATORS:
            image = tuple(sorted(g[i] for i in block))
            stabilizer.add(mul(inverse(transport[image]), mul(g, t)))
    need(stabilizer.order() == 95040, 'M12 order')
    hexads = {frozenset(points).intersection(b) for b in octads}
    hexads = {b for b in hexads if len(b) == 6}
    fives = [p for b in hexads for p in itertools.combinations(sorted(b), 5)]
    need(len(fives) == len(set(fives)) == math.comb(12, 5), 'hexad design')

    fixed = points[:4]
    remaining = points[4:]
    L = group(stabilizer.gens, fixed)
    need(L.order() == 8 and len(orbit(L.gens, remaining[:1])) == 8, 'regular stabilizer')
    need(len(orbit(stabilizer.gens, fixed, ordered=True)) == math.perm(12, 4),
         'ordered four-set orbit')
    elements = orbit(L.gens, IDENTITY, ordered=True)
    commutators = {mul(inverse(mul(a, b)), mul(b, a)) for a in elements for b in elements}
    need(len(commutators) == 2, 'commutator subgroup')
    g = next(h for h in commutators if h != IDENTITY)
    need(mul(g, g) == IDENTITY and all(g[x] != x for x in remaining), 'commutator action')
    choices = []
    for x in remaining:
        valid = []
        for y in remaining:
            if y == x:
                continue
            selected = frozenset((*fixed, x, y))
            moved = frozenset(g[i] for i in selected)
            if selected in hexads or y == g[x]:
                continue
            need(len(selected ^ moved) == 4, 'nonhexad moved letters')
            valid.append(y)
        need(len(valid) >= 5, 'nonhexad completion')
        choices.append(len(valid))
    return {'order': stabilizer.order(), 'dodecad': labels(points), 'hexads': len(hexads),
            'fixed': labels(fixed), 'regular_stabilizer': L.order(),
            'commutator_images': labels(g[x] for x in remaining),
            'allowed_sixth_letters_per_fifth': choices}


def main():
    full = group(GENERATORS)
    need(full.order() == 244823040, 'M24 order')
    # The unique octad through these five points: fixed set of an involution
    # in their order-48 pointwise stabilizer. Enumerate this small group by BFS.
    five = group(GENERATORS, range(5))
    elements, queue = {IDENTITY}, [IDENTITY]
    for a in queue:
        for h in five.gens:
            b = mul(h, a)
            if b not in elements:
                elements.add(b)
                queue.append(b)
    need(len(elements) == five.order() == 48, 'five-point stabilizer')
    involution = min(h for h in elements if h != IDENTITY and mul(h, h) == IDENTITY)
    octad = tuple(x for x in range(24) if involution[x] == x)
    need(len(octad) == 8, 'octad seed')
    octads = set(orbit(GENERATORS, octad))
    need(len(octads) == 759, 'octad orbit')
    covered = [Q for B in octads for Q in itertools.combinations(B, 5)]
    need(len(covered) == len(set(covered)) == math.comb(24, 5), 'Steiner property')
    heptads = {tuple(x for x in B if x != 0) for B in octads if 0 in B}
    need(len(heptads) == 253, 'derived design')
    report = {'labels': '1-based', 'M24_order': full.order(), 'octad_seed': labels(octad),
              'octads': len(octads), 'heptads': len(heptads), 'cases': []}
    report['M12_s5_t6'] = check_nonhexads(octad, octads)
    cases = [('M23_s5_t6', (0,), (1,2), 4, 5, heptads, 20160),
             ('M24_s5_t6', (), (0,1), 4, 5, (), 443520),
             ('M24_s6_t8', (), (0,1,2), 5, 6, octads, 20160)]
    for name, fixed, Y, r, s, blocks, expected in cases:
        H = group(GENERATORS, fixed + Y)
        need(H.order() == expected, 'Y stabilizer order')
        blocksets = list(map(set, sorted(blocks)))
        containing = {Q: B for B in blocksets for Q in itertools.combinations(sorted(B), r)} if blocks else {}
        if blocks:
            need(len(containing) == math.comb(24-len(fixed), r), 'unique block coverage')
        unseen = set(itertools.combinations(sorted(set(range(24))-set(fixed)-set(Y)), r))
        rows, lookup, sets = [], {}, []
        while unseen:
            R = min(unseen)
            images = orbit(H.gens, R)
            need(set(images) <= unseen, 'orbits overlap')
            unseen.difference_update(images)
            good = not blocks or not (containing[R] & set(Y))
            choices = []
            for x in R:
                eligible = []
                for xp in range(24):
                    neighbor = tuple(sorted((set(R)-{x})|{xp}))
                    if xp in R or neighbor not in images:
                        continue
                    independent = not blocks or xp not in containing[R]
                    if independent:
                        eligible.append(xp)
                choices.append(eligible)
            need(all(choices) == good, 'exchange classification')
            row = {'R': labels(R), 'orbit_size': len(images), 'block_disjoint_from_Y': good,
                   'exchange_counts': list(map(len, choices))}
            if good:
                row['replacement_witnesses'] = labels([a[0] for a in choices])
            for a in images:
                lookup[a] = len(rows)
            rows.append(row)
            sets.append(tuple(sorted(Y + R)))
        total = math.comb(24-len(fixed)-len(Y), r)
        need(len(lookup) == total == sum(a['orbit_size'] for a in rows), 'orbit coverage')
        K = group(GENERATORS, fixed)
        transports = orbit(K.gens, Y, ordered=True)
        degree = 24-len(fixed)
        need(len(transports) == math.factorial(degree)//math.factorial(degree-len(Y)), 'Y transitivity')
        splitrows = []
        for T in sets:
            admissible = True
            if name == 'M23_s5_t6':
                admissible = max(len(set(T)&B) for B in blocksets) <= 4
            if name == 'M24_s6_t8':
                admissible = max(len(set(T)&B) for B in blocksets) <= 6
            # For eight columns the forbidden complementary pairs must form a matching.
            matching = []
            if name == 'M24_s6_t8' and admissible:
                matching = [set(T)-B for B in blocksets if len(set(T)&B) == 6]
                need(all(len(a&b) == 0 for a,b in itertools.combinations(matching,2)), 'pairs not matching')
            good_splits = []
            for Z in itertools.combinations(T, len(Y)):
                transporter = inverse(transports[Z])
                R = tuple(sorted(transporter[x] for x in T if x not in Z))
                good = rows[lookup[R]]['block_disjoint_from_Y']
                if good:
                    good_splits.append(Z)
                if matching:
                    need(good == all(not e <= set(Z) for e in matching), 'matching split criterion')
            if admissible:
                need(all(any(j in Z and jp not in Z for Z in good_splits)
                         for j in T for jp in T if j != jp), 'prescribed-pair split missing')
            splitrows.append({'T': labels(T), 'admissible': admissible,
                              'good_splits': len(good_splits), 'matching_pairs': [labels(sorted(e)) for e in matching]})
        expected_orbits = {'M23_s5_t6': [840,3360,840,840,105],
                           'M24_s5_t6': [6160,1155],
                           'M24_s6_t8': [10080,2520,336,2520,1680,2520,336,336,21]}
        need([a['orbit_size'] for a in rows] == expected_orbits[name], 'anchor orbit sizes')
        minimum = min(min(a['exchange_counts']) for a in rows if a['block_disjoint_from_Y'])
        need(minimum == (1 if name == 'M24_s6_t8' else 2), 'minimum exchange count')
        report['cases'].append({'name': name, 'fixed': labels(fixed), 'Y': labels(Y),
                                'H_order': H.order(), 'anchor_sets': total, 'minimum_exchanges': minimum,
                                'anchor_orbits': rows, 'split_checks': splitrows})
    print(json.dumps(report, indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
