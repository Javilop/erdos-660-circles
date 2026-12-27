"""Independent finite checks for the three reductions. Python 3, stdlib."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import product, combinations


def require(ok):
    if not ok:
        raise ArithmeticError("check failed")


def exponents():
    # Exponents before including the separate eta perturbation.
    def sz(v, h, s):
        return (Q(2*s*v+(5*s-6)*h, 5*s-4), Q(2*(v+h), 3), v, h)

    p = Q(17, 11)
    require(tuple(x-p for x in sz(2, p, 5)) ==
            (Q(186, 231), Q(9, 11), Q(5, 11), 0))
    for m, weight, dimension, goal in (
        (Q(9, 11), Q(6, 11), 4, (0, Q(-1, 33), Q(-5, 11), Q(-7, 11))),
        (Q(7, 10), 0, 3, (0, Q(-2, 15), -1, Q(-2, 5)))):
        def losses(x):
            return tuple(y+weight-2*x-1 for y in sz(2*x, 2-weight, dimension))
        require(losses(m) == goal)
        require(max(losses(m+Q(1, 1000))) + Q(2, 4000) < 0)
    return 3


def lifts():
    # A finite free part and a torsion coordinate of order three.
    pts = list(product(range(2), range(2), range(3)))
    tests = 0
    for mask in range(1, 1 << len(pts)):
        u = [pt for i, pt in enumerate(pts) if (mask >> i) & 1]
        mass = Counter(pt[:2] for pt in u)
        rank = min(2, len(mass)-1)  # No three square corners are collinear.
        layer_sum = 0
        diffs = {(x-a, y-b, (z-c) % 3)
                 for x, y, z in u for a, b, c in u}
        for j in range(1, 4):
            layer = [v for v in mass if mass[v] >= j]
            proj = {(x-a, y-b) for x, y in layer for a, b in mass}
            require(4*len(proj) >= (rank+1)*len(layer))
            layer_sum += len(proj)
        require(len(diffs) >= layer_sum)
        tests += 1
    return tests


def walks():
    # A cyclic model. Test label decoding for one pair per difference
    # and explicitly allow repeated vertices on a walk.
    cases = [(12, range(9), range(8)), (17, range(10), range(10)),
             (24, range(0, 24, 2), range(1, 24, 2))]
    tests = 0
    for mod, left, right in cases:
        m = len(left)
        r = Counter((x-y) % mod for x in left for y in right)
        require(100*sum(c*c for c in r.values()) >= 49*m*m*len(right))
        nbr = {x: {y for y in right if 5*r[(x-y) % mod] >= m} for x in left}
        require(4*sum(map(len, nbr.values())) >= m*len(right))
        subsets = [{x for x in left if y in nbr[x]} for y in right]
        bad = {x: {z for z in left if 1600*len(nbr[z] & nbr[x]) < len(right)}
               for x in left}
        bad_count = lambda b: sum(len(bad[x] & b) for x in b)
        b = max(subsets, key=lambda a: m*len(a)-200*bad_count(a))
        require(25*bad_count(b) <= len(b)**2 and 8*len(b) >= m)
        u = {x for x in b if 4*len(bad[x] & b) <= len(b)}
        seen = set()
        labels = set()
        for x, z in product(u, repeat=2):
            diff = (x-z) % mod
            if diff in seen:
                continue
            seen.add(diff)
            for mid in b-bad[x]-bad[z]:
                for y, t in product(nbr[x] & nbr[mid], nbr[mid] & nbr[z]):
                    seq = ((x-y) % mod, (mid-y) % mod,
                           (mid-t) % mod, (z-t) % mod)
                    require((seq[0]-seq[1]+seq[2]-seq[3]) % mod == diff)
                    require(seq not in labels)
                    labels.add(seq)
                    tests += 1
    return tests


def twist():
    tested = 0
    for size in (3, 4):
        possible = []
        for js in product(range(size), repeat=size):
            tested += 1
            if any((2-x*x+2*y*y-z*z) % 4 for x, y, z in zip(js, js[1:], js[2:])):
                continue
            require(all((x-y) % 2 for x, y in zip(js, js[1:])))
            if not any(j % 2 == 0 for j in js[:-2]):
                possible.append(js)
        require(possible == ([(1, 0, 1), (1, 2, 1)] if size == 3 else []))
    return tested


def add(a, b):
    return tuple(x+y for x, y in zip(a, b))


def mul(c, a):
    return tuple(c*x for x in a)


def golden_product(x, y):
    a, b = x
    c, d = y
    return a*c+b*d, b*c+a*d+b*d


def positive(x):
    # Sign of 2a+b+b sqrt(5), where x=a+b phi.
    a, b = x
    s = 2*a+b
    if s >= 0 and b >= 0:
        return s+b > 0
    if s <= 0 and b <= 0:
        return False
    return s*s > 5*b*b if s > 0 else s*s < 5*b*b


def apices():
    one, phi, inv = (1, 0), (0, 1), (-1, 1)
    require(golden_product(phi, inv) == one)
    for a in (one, phi, inv):
        require(positive(add(a, (-Q(25, 48), 0))))
    for b in (inv, phi):
        require(positive(add((2, 0), mul(-1, b))))
    require(positive(add(add(golden_product(phi, phi), phi), (-4, 0))))
    require(positive(add(phi, (-Q(5, 4), 0))))
    require(positive(add(mul(5, phi), (-4, -1))))
    r = Q(7, 6)
    require(r**3+r*r-2*r-1 < 0)
    good = []
    for x, y in product((one, inv), repeat=2):
        sep = add(one, add(x, y))
        if not positive(add(golden_product(sep, sep), (-5, 0))):
            good.append((x, y))
    require(good == [(inv, inv)])
    return 11


def attainment():
    # Real traces, rather than modular table bins. From Phi_60(z)/z^8,
    # x=z+1/z satisfies x^8-7*x^6+14*x^4-8*x^2+1=0 of degree eight.
    one = (1,)+(0,)*7
    point = (0, 1)+(0,)*6
    high = (-1, 0, 8, 0, -14, 0, 7, 0)
    def times_x(f):
        return add((0,)+f[:-1], mul(f[-1], high))

    t = [mul(2, one), point]
    while len(t) <= 60:
        t.append(add(times_x(t[-1]), mul(-1, t[-2])))
    require(t[60] == t[0] and t[30] == mul(-2, one))
    # Store angle, radius and height. Heights are coefficient pairs u+v*phi.
    points = [(a, 1, (layer, 0)) for a in range(60) for layer in (0, 1)]
    points.extend([(0, 0, (1, -1)), (0, 0, (0, 1))])
    sq, on_axis = set(), set()
    tests = 0
    for (a, r, h), (b, s, g) in combinations(points, 2):
        diff = add(h, mul(-1, g))
        u, v = golden_product(diff, diff)
        value = add(add(mul(r*r+s*s+u, one), mul(v, t[6])),
                    mul(-r*s, t[(a-b) % 60]))
        (sq if r*s else on_axis).add(value)
        tests += 1
    require(len(sq) == 55 and mul(0, one) not in sq)
    require(len(on_axis) == 3 and on_axis <= sq)
    return tests


def fibres():
    # H=C4 x C2 x C2. The last coordinate is invisible to F, so F is
    # not globally injective. Its eight images form a square prism.
    h = list(product(range(4), range(2), range(2)))
    def image(x):
        u, v, _ = x
        return ((1, 0), (0, 1), (-1, 0), (0, -1))[u]+((-1)**v,)
    def plus(x, y):
        return tuple((a+b) % d for a, b, d in zip(x, y, (4, 2, 2)))
    def readings(x, y):
        # Exponents modulo 4 of the product characters.
        return (0, (x[0]-y[0]) % 4, (y[0]-x[0]) % 4, 2*((x[1]+y[1]) % 2))
    def sq(x, y):
        return sum((u-v)**2 for u, v in zip(image(x), image(y)))

    keys, degenerate = defaultdict(set), 0
    kernel = []
    for x, y in product(h, repeat=2):
        vals = readings(x, y)
        if not any(vals):
            kernel.append((x, y))
        terms = [c*(1j**k) for c, k in zip((4, -1, -1, -2), vals)]
        require(sum(terms) == sq(x, y))
        degenerate += any(sum(s) == 0 for j in range(1, 5)
                          for s in combinations(terms, j))
        keys[vals].add((image(x), image(y)))
    require(len(kernel) == 32 and 4*degenerate >= len(h)**2)
    # The ratio of z/z' to z'/z is trivial on a same-parity subset.
    require(len({x[0] % 2 for x in h}) == 2)
    even = [x for x in h if x[0] % 2 == 0]
    require(all((2*x[0]) % 4 == 0 for x in even))
    for x, y in product(h, repeat=2):
        orbit = set()
        for a, b in kernel:
            ax, by = plus(a, x), plus(b, y)
            require(sq(ax, by) == sq(x, y))
            require(image(ax) == image(plus(b, x)))
            orbit.add((image(ax), image(by)))
        require(orbit == keys[readings(x, y)])
        require(len(orbit) <= 8)
    return len(h)**2*len(kernel)


if __name__ == "__main__":
    for check in (exponents, lifts, walks, twist, apices, attainment, fibres):
        print(check.__name__, check(), "PASS")
