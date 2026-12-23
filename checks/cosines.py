#!/usr/bin/env python3
"""Independent exact checks for the distance paper. Standard library only."""
from collections import Counter
from math import gcd, isqrt, lcm

P, Z, SCALE = 4021, 259, 360
WEIGHTS = {j*j-k*k for j in range(1, 4) for k in range(j)}
EXCEPT = {242, 360, 602, 3419, 3661, 3779}
MATCHES = {
    360: [(0, 10), (6, 12), (10, 15), (15, 20), (18, 24), (20, 30)],
    242: [(2, 8), (6, 10), (12, 15), (15, 18), (20, 24), (22, 28)],
    602: [(4, 14), (6, 15), (10, 18), (12, 20), (15, 24), (16, 26)],
}


def require(ok, label):
    if not ok:
        raise ValueError(label)


def tables(data):
    """Loop over gap positions directly, unlike the explicit sums in Lean."""
    return [
        ([data, data], 6, 930),
        ([data[::2], data[1::2]]*2, 5, 1410),
        ([data[::4], data[2::4]]*2, 3, 368),
        ([data[::2], data[1::2]], 2, 240),
    ]


def keycheck(z=Z, scale=SCALE, special=None, threshold=6, loud=False):
    require(all(P % f for f in range(2, isqrt(P)+1)), "prime test")
    require(pow(z, 60, P) == 1 and all(pow(z, j, P) != 1 for j in (30, 20, 12)),
            "order test")
    require(len(WEIGHTS) == 6 and all(scale % d == 0 for d in WEIGHTS), "denominators")
    data = [(pow(z, i, P) + pow(z, -i, P)) % P for i in range(31)]
    require(len(set(data)) == 31, "two-to-one quotient")
    for pos, (gaps, cap, length) in enumerate(tables(data)):
        counts = Counter()
        for j, upper in enumerate(gaps):
            for k, lower in enumerate(gaps[:j]):
                factor = scale // (j*j-k*k)
                for x in upper:
                    for y in lower:
                        if x != y:
                            counts[((x-y)*factor) % P] += 1
        require(not counts[0] and sum(counts.values()) == length, "length")
        high = max(counts.values())
        require(high == (cap if pos else threshold), "bin bound")
        if not pos:
            require({h for h in counts if counts[h] == 6} ==
                    (EXCEPT if special is None else special), "six-hit bins")
        if loud:
            print(f"PASS modular table {pos}: {length} entries, {len(counts)} bins, max {high}")


def phi(n):
    """Compute Φ_n by formal series division through degree n."""
    a = [1] + [0]*n
    for d in range(1, n+1):
        if n % d:
            continue
        t = n//d
        require(420 % t == 0, "factor support")
        if any(t % (p*p) == 0 for p in (2, 3, 5, 7)):
            continue
        inv = sum(t % p == 0 for p in (2, 3, 5, 7)) % 2
        for i in (range(d, n+1) if inv else range(n, d-1, -1)):
            a[i] += (1 if inv else -1)*a[i-d]
    while not a[-1]:
        a.pop()
    return a


def traces(n):
    """Twice-cosines in the basis 1,ζ,...,ζ^(φ(n)-1)."""
    coeff = phi(n)
    degree = len(coeff)-1
    require(degree == {60: 16, 420: 96}[n] and coeff[-1] == 1, "polynomial")
    powers = [[1]+[0]*(degree-1)]
    for _ in range(n):
        a = powers[-1]
        powers.append([x-a[-1]*c for x, c in zip([0]+a[:-1], coeff)])
    require(powers[-1] == powers[0], "period")
    return [tuple(x+y for x, y in zip(powers[i], powers[n-i]))
            for i in range(1+n//2)]


def subtract(x, y):
    return tuple(a-b for a, b in zip(x, y))


def witnesses(pairs=MATCHES, loud=False):
    data = traces(60)
    # Traces at 60°, 72°, 36° are 1, φ-1, φ respectively.
    for key, index in [(360, 10), (242, 12), (602, 6)]:
        expected = data[index]
        require(pairs[key] == [(i, j) for i in range(31) for j in range(i+1, 31)
                               if subtract(data[i], data[j]) == expected], "witness list")
        require(len(pairs[key]) == 6 and
                lcm(*(60//gcd(60, x) for pair in pairs[key] for x in pair)) == 60,
                "least order")
        require(SCALE * sum(c*pow(Z, i, P) for i, c in enumerate(expected)) % P == key,
                "image")
    if loud:
        print("PASS exact Φ60 witnesses: three lists of six, all require 60 | s")


def exact420(multiplier=SCALE, loud=False):
    """Independent check with Φ420. No reduction to 60 or finite fields."""
    require(not any(multiplier % g for g in WEIGHTS), "least common denominator")
    vectors = traces(420)
    # After clearing two denominators each ≤9, every coefficient of
    # (x-y)*d' - (x'-y')*d is < B in absolute value. Comparison at B is
    # exact by looking at the lowest nonzero coefficient modulo B.
    B = 36*max(abs(v) for row in vectors for v in row)+1
    v = [sum(x*B**k for k, x in enumerate(row)) for row in vectors]
    require(B == 109 and len(set(v)) == 211, "injectivity")
    tight, total, peak = set(), 0, 0
    for g in range(1, 421):
        if 420 % g:
            continue
        for tw, length in [(0, 2), (1, 2), (1, 3), (1, 4)]:
            rows = [[x for i, x in enumerate(v) if i*g % 420 == 210*((tw*j) % 2)]
                    for j in range(length)]
            w2 = sum(v[0] in r for r in rows)+sum(v[-1] in r for r in rows)
            bins = Counter()
            for j in range(1, length):
                for k in range(j):
                    factor = multiplier // (j*j-k*k)
                    bins.update((x-y)*factor for x in rows[j] for y in rows[k] if x != y)
            high = max(bins.values(), default=0)
            peak = max(peak, high)
            require(2*high-w2 <= 8, "gap inequality")
            if 2*high-w2 == 8:
                tight.add((g, tw, length))
            total += 1
    require(total == 96 and peak == 6 and
            tight == {(g, tw, l) for g in (60, 420) for tw, l in [(0, 2), (1, 3), (1, 4)]},
            "exact maxima")
    if loud:
        print("PASS exact Φ420 check: 96 patterns, max N = 6, max N-W = 4")


def negative():
    cases = [
        (lambda: keycheck(z=Z*Z), "order test"),
        (lambda: keycheck(scale=72), "denominators"),
        (lambda: keycheck(special=EXCEPT-{602}), "six-hit bins"),
        (lambda: keycheck(threshold=5), "bin bound"),
        (lambda: witnesses({**MATCHES, 360: MATCHES[360][:-1]}), "witness list"),
        (lambda: exact420(72), "least common denominator"),
    ]
    for f, msg in cases:
        try:
            f()
        except ValueError as exc:
            if str(exc) != msg:
                raise
            print("PASS rejected mutation at", msg)
        else:
            raise RuntimeError(f"Missed negative control at {msg}")


if __name__ == "__main__":
    keycheck(loud=True)
    witnesses(loud=True)
    exact420(loud=True)
    negative()
