"""Independent re-derivation of Section 9 of the #660 paper (exact + mod 4021) and case routing."""
from collections import Counter
from math import cos, pi, sqrt
from fractions import Fraction

# --- exact arithmetic in Z[x]/Phi_60, Phi_60 computed from x^60-1 by division ---
def pdiv(a, b):  # a,b integer coeff lists, low->high, b monic
    a = a[:]; q = [0]*(len(a)-len(b)+1)
    for i in range(len(a)-len(b), -1, -1):
        c = a[i+len(b)-1]; q[i] = c
        for j, bj in enumerate(b): a[i+j] -= c*bj
    while a and a[-1] == 0: a.pop()
    return q, a
def xn1(n): return [-1]+[0]*(n-1)+[1]
cyc = {}
for n in range(1, 61):
    if 60 % n: continue
    p = xn1(n)
    for d in cyc:
        if n % d == 0 and d != n:
            p, r = pdiv(p, cyc[d]); assert not r
    cyc[n] = p
PHI = cyc[60]
assert PHI == [1,0,1,0,0,0,-1,0,-1,0,-1,0,0,0,1,0,1], PHI   # X^16+X^14-X^10-X^8-X^6+X^2+1 (line 797)
DEG = 16
def red(v):
    v = list(v)+[0]*max(0, DEG+1-len(v))
    for i in range(len(v)-1, DEG-1, -1):
        c = v[i]
        if c:
            for j, pj in enumerate(PHI): v[i-DEG+j] -= c*pj
    return tuple(v[:DEG])
def mono(k): v = [0]*(k%60+1); v[k%60] = 1; return red(v)
t = [tuple(a+b for a, b in zip(mono(i), mono(-i))) for i in range(31)]
assert len(set(t)) == 31
def sub(x, y): return tuple(a-b for a, b in zip(x, y))
def scal(c, x): return tuple(c*a for a in x)

# --- mod 4021 image, zeta -> 259 ---
P, Z = 4021, 259
assert all(P % f for f in range(2, 64)) and 63*63 < P < 64*64
assert pow(Z, 60, P) == 1 and all(pow(Z, e, P) != 1 for e in (30, 20, 12))
assert sum(c*pow(Z, i, P) for i, c in enumerate(PHI)) % P == 0
def img(v): return sum(c*pow(Z, i, P) for i, c in enumerate(v)) % P
tm = [img(x) for x in t]
assert tm == [(pow(Z, i, P)+pow(Z, -i, P)) % P for i in range(31)]
tf = [2*cos(2*pi*i/60) for i in range(31)]

U = list(range(31)); A = U[0::2]; B = U[1::2]; C = U[0::4]; D = U[2::4]
TABLES = {0: [U, U], 1: [A, B, A, B], 2: [C, D, C, D], 3: [A, B]}
def entries(rows):
    for j in range(len(rows)):
        for k in range(j):
            f = 360 // (j*j-k*k)
            for i in rows[j]:
                for l in rows[k]:
                    if i != l: yield (j, k, i, l, f)
print("Table | entries | distinct mod-p keys | max mod-p mult | distinct exact keys | max exact mult")
for n, rows in TABLES.items():
    E = list(entries(rows))
    cm = Counter(((tm[i]-tm[l])*f) % P for j, k, i, l, f in E)
    ce = Counter(scal(f, sub(t[i], t[l])) for j, k, i, l, f in E)
    counts = (len(E), len(cm), max(cm.values()), len(ce), max(ce.values()))
    expected = [(930, 428, 6, 434, 6), (1410, 1030, 5, 1168, 4),
                (368, 254, 3, 256, 2), (240, 236, 2, 240, 1)]
    assert counts == expected[n], (n, counts)
    print(n, *counts)
    if n == 0:
        six = sorted(r for r in cm if cm[r] == 6); print("   six-hit residues:", six, " as +-:", sorted({min(r, P-r) for r in six}))
        sixe = [k for k in ce if ce[k] == 6]
        assert len(sixe) == 6 and sorted(img(k) for k in sixe) == six
        print("   exact six-hit keys (float value /360):",
              sorted(round(sum(c*cos(2*pi*i/60) for i, c in enumerate(k))/360, 9) for k in sixe))
        # exact six-hit keys map to the six-hit residues one-to-one
        print("   residues of exact six-hit keys:", sorted(img(k) for k in sixe))

# --- six-hit pair lists of lines 789-791 ---
phi_ = (1+sqrt(5))/2
ROWS = {360: ([(0,10),(6,12),(10,15),(15,20),(18,24),(20,30)], 10, 1.0),
        242: ([(2,8),(6,10),(12,15),(15,18),(20,24),(22,28)], 12, phi_-1),
        602: ([(4,14),(6,15),(10,18),(12,20),(15,24),(16,26)], 6, phi_)}
for key, (pairs, ref, val) in ROWS.items():
    exact = [(i, l) for i in U for l in U if i < l and sub(t[i], t[l]) == t[ref]]
    assert exact == pairs, (key, exact)
    assert abs(tf[ref]-val) < 1e-12 and all(abs(tf[i]-tf[l]-val) < 1e-12 for i, l in pairs)
    assert (360*tm[ref]) % P == key
print("six-hit rows (lines 789-791): exact pair lists, values 1, phi-1, phi and residues 360,242,602 confirmed")

# --- case routing of lines 758-777: every s mod 60, e, L ---
def route(s, e, L):
    I = [[i for i in U if (i*s - 30*e*j) % 60 == 0] for j in range(L)]
    W = Fraction(sum((0 in Ij) + (30 in Ij) for Ij in I), 2)
    keys = Counter()
    for j in range(L):
        for k in range(j):
            f = 360 // (j*j-k*k)
            for i in I[j]:
                for l in I[k]:
                    if i < l:  # cos is strictly decreasing on [0, pi], so the key is positive
                        keys[scal(f, sub(t[i], t[l]))] += 1
    T = max(keys.values(), default=0)
    return I, W, T
worst = Fraction(-99); tight = set(); per = {}
for s in range(1, 61):
    for e, Ls in ((0, (1, 2)), (1, (1, 2, 3, 4))):
        for L in Ls:
            I, W, T = route(s, e, L)
            # paper's routing claims
            if L == 1: tab, cap = "L=1", 0
            elif e == 0 and s % 2 == 0: tab, cap = "T0", 6; assert W == 2 and all(set(x) <= set(U) for x in I)
            elif e == 0: tab, cap = "T2(0,2)", 3; assert all(set(x) <= set(C) for x in I)
            elif s % 2 == 1: tab, cap = "T2", 3; assert all(set(I[j]) <= set([C, D][j % 2]) for j in range(L))
            elif s % 4 == 2:
                tab, cap = ("T3", 2) if L == 2 else ("T1", 5); assert all(set(I[j]) <= set([A, B][j % 2]) for j in range(L))
            else:
                tab, cap = "T0 via (0,2)", 6; assert all(not I[j] for j in range(1, L, 2))
                if L >= 3: assert W == 2
            assert T <= cap, (s, e, L, T, cap)
            assert W >= (1 if L >= 2 else 0) and (L < 3 or W >= Fraction(3, 2))
            prev_T, prev_diff = per.get((tab, e, L), (0, Fraction(-99)))
            per[(tab, e, L)] = (max(prev_T, T), max(prev_diff, T-W))
            worst = max(worst, T-W)
            if T-W == 4: tight.add((s, e, L))
assert worst == 4 and tight == {(60, 0, 2), (60, 1, 3), (60, 1, 4)}
print("max T-W over all (s mod 60, e, L):", worst)
print("tight cases (s,e,L):", sorted(tight))
for k, (t_max, diff_max) in sorted(per.items()):
    print("   route", k, "max T =", t_max, "max T-W =", diff_max)

# --- 122-point example: d = 55 = n/2 - 6 ---
s = 60; pts = [(cos(2*pi*i/s), __import__('math').sin(2*pi*i/s), j) for i in range(s) for j in (0, 1)] + [(0, 0, 1-phi_), (0, 0, phi_)]
d2 = {round(sum((a-b)**2 for a, b in zip(p, q)), 8) for x, p in enumerate(pts) for q in pts[x+1:]}
print("122-point example: n =", len(pts), " distinct distances =", len(d2), " n/2-6 =", len(pts)//2-6)
