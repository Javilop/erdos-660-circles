# Erdős #660 (EPAD 686ts2): case table producing the −6 term

**Supplement of 27 December 2026** · [From a busy circle to the polygon stack](#from-a-busy-circle-to-the-polygon-stack)

Source: `paper.tex` at commit [`143deaf`](https://github.com/Javilop/erdos-660-circles/tree/143deaf84b80241342ff0beb0306a9406a2513fe), with [CI run 51242334126](https://github.com/Javilop/erdos-660-circles/actions/runs/51242334126) passing. All `L…` numbers below are lines of `paper.tex` at that commit.

**Outcome: no gap or error found in §8–§9.** Every case gives T − W ≤ 4, so d(P) ≥ n/2 − 6. Only the two Table 0 rows reach T − W = 4. Four wording points, none of them errors, are listed under "Checked".

## Input from §7 (used as given, not part of this table)

- Stack shape: at most 2 layers when aligned (e = 0) and at most 4 with the half-step twist (e = 1). All layers have s sides and the height step is h. See [L571–577](https://github.com/Javilop/erdos-660-circles/blob/143deaf84b80241342ff0beb0306a9406a2513fe/paper.tex#L571-L577).
- Spectrum: D_j = {j²h² + 2 − tr z : z ∈ e^{πiej/s}μ_s}, with |D_j| = s/2 + w_j and 2w_j = #({±1} ∩ coset j). Also W = Σ w_j and T = Σ_{k<j} |D_j ∩ D_k|. See [L579–596](https://github.com/Javilop/erdos-660-circles/blob/143deaf84b80241342ff0beb0306a9406a2513fe/paper.tex#L579-L596).
- Inequality (lower): d(P) ≥ Ls/2 + W − T − 1 ≥ n/2 + W − T − 2, using n ≤ Ls + 2. See [L597–604](https://github.com/Javilop/erdos-660-circles/blob/143deaf84b80241342ff0beb0306a9406a2513fe/paper.tex#L597-L604). So the −6 term is exactly the claim **T − W ≤ 4** (L602).
- Collisions: a collision between levels j > k means tr z − tr w = Δh² with Δ = j² − k² ∈ {1, 3, 4, 5, 8, 9}. Each level pair has its own weight ([L608–613](https://github.com/Javilop/erdos-660-circles/blob/143deaf84b80241342ff0beb0306a9406a2513fe/paper.tex#L608-L613)). Each element of D_j ∩ D_k is one ordered trace pair, so T is the number of collisions.

Values of W from L591, which I checked by enumeration:

| | s odd | s even |
|---|---|---|
| L = 1 | 1/2 | 1 |
| e = 0, L = 2 | 1 | 2 |
| e = 1, L = 2 | 1 | 1 |
| e = 1, L = 3 | 3/2 | 2 |
| e = 1, L = 4 | 2 | 2 |

## 1. The table

Membership of ζ^i (ζ = e^{2πi/60}, i ∈ {0,…,30}) in level j is **i·s ≡ 30ej (mod 60)** ([L759](https://github.com/Javilop/erdos-660-circles/blob/143deaf84b80241342ff0beb0306a9406a2513fe/paper.tex#L758-L760)). In the §9 tables, U = {0,…,30}; A and B are its even and odd elements; C and D are its elements ≡ 0 and ≡ 2 (mod 4) ([L720–736](https://github.com/Javilop/erdos-660-circles/blob/143deaf84b80241342ff0beb0306a9406a2513fe/paper.tex#L720-L736)).

| # | Case (premise) | Premise source | Count bound | W | T − W ≤ | What it excludes | Equality case | Refs |
|---|---|---|---|---|---|---|---|---|
| R0 | L = 1 | L602–603 | T = 0 | ≥ 1/2 | −1/2 | nothing to exclude, since there is no level pair | none | [L602–604](https://github.com/Javilop/erdos-660-circles/blob/143deaf84b80241342ff0beb0306a9406a2513fe/paper.tex#L602-L604) |
| §8a | Some collision uses a root ζ ∉ μ₄₂₀ | §8, Mann step | T ≤ 5, or T ≤ 4 if only one weight occurs (Lemma `projection`) | 1 if L = 2; ≥ 3/2 if L ≥ 3 | 3 (L = 2), 7/2 (L ≥ 3) | Roots whose order does not divide 420 (for example orders 8, 9, 11, 25) | none (strict) | [L617–641](https://github.com/Javilop/erdos-660-circles/blob/143deaf84b80241342ff0beb0306a9406a2513fe/paper.tex#L617-L641), [L643–656](https://github.com/Javilop/erdos-660-circles/blob/143deaf84b80241342ff0beb0306a9406a2513fe/paper.tex#L643-L656), [L695–697](https://github.com/Javilop/erdos-660-circles/blob/143deaf84b80241342ff0beb0306a9406a2513fe/paper.tex#L695-L697) |
| §8b | All roots in μ₄₂₀, at least one outside μ₆₀, and all scaled difference vectors are equal | §8, factor-seven step | as §8a (labels at a coordinate p ≠ 0) | as §8a | 3 or 7/2 | Roots whose order has the factor 7, first subcase | none | [L658–676](https://github.com/Javilop/erdos-660-circles/blob/143deaf84b80241342ff0beb0306a9406a2513fe/paper.tex#L658-L676) |
| §8c | Same as §8b, but two scaled vectors differ | §8, factor-seven step | T ≤ 4 (one weight, ≤ 2 vectors, ≤ 2 ordered pairs each) | ≥ 1 | 3 | Roots whose order has the factor 7, second subcase | none | [L678–693](https://github.com/Javilop/erdos-660-circles/blob/143deaf84b80241342ff0beb0306a9406a2513fe/paper.tex#L678-L693) |
| | *All remaining collisions use roots in μ₆₀ ([L696–697](https://github.com/Javilop/erdos-660-circles/blob/143deaf84b80241342ff0beb0306a9406a2513fe/paper.tex#L695-L697)).* | | | | | | | |
| T0a | e = 0, L = 2, s even. Sets ⊆ U, U | L760–761 | **Table 0** (U,U; Δ = 1): max 6 | 2 | **4** | — | **T = 6** at one of the residues ±360, ±242, ±602. Then h² ∈ {1, φ−1, φ} and 60 \| s. The 122-point example is here (s = 60, h = 1, key 360). | [L760–761](https://github.com/Javilop/erdos-660-circles/blob/143deaf84b80241342ff0beb0306a9406a2513fe/paper.tex#L758-L763), [L780–803](https://github.com/Javilop/erdos-660-circles/blob/143deaf84b80241342ff0beb0306a9406a2513fe/paper.tex#L780-L803) |
| T2′ | e = 0, L = 2, s odd. Both sets ⊆ C | L761–763 | Positions 0 and 2 of **Table 2** (key rescaled by 4): max 3 | 1 | 2 | Aligned prisms with odd s | none | [L761–763](https://github.com/Javilop/erdos-660-circles/blob/143deaf84b80241342ff0beb0306a9406a2513fe/paper.tex#L758-L763) |
| T2 | e = 1, s odd, L = 2, 3 or 4. Sets ⊆ C, D, C, D | L765–766 | **Table 2**: max 3 | ≥ 1 | 2 | Twisted stacks with odd s | none | [L765–766](https://github.com/Javilop/erdos-660-circles/blob/143deaf84b80241342ff0beb0306a9406a2513fe/paper.tex#L765-L766) |
| T3 | e = 1, s ≡ 2 (mod 4), L = 2. Sets ⊆ A, B | L767–768 | **Table 3**: max 2 | 1 | 1 | Two-layer twisted stacks with s ≡ 2 (4) | none | [L767–768](https://github.com/Javilop/erdos-660-circles/blob/143deaf84b80241342ff0beb0306a9406a2513fe/paper.tex#L767-L768) |
| T1 | e = 1, s ≡ 2 (mod 4), L = 3 or 4. Sets ⊆ A, B, A, B | L767–768 | **Table 1**: max 5 | 2 | 3 | Three- or four-layer twisted stacks with s ≡ 2 (4) | none | [L767–768](https://github.com/Javilop/erdos-660-circles/blob/143deaf84b80241342ff0beb0306a9406a2513fe/paper.tex#L767-L768) |
| T0b′ | e = 1, 4 \| s, L = 2 | L768–770 | T = 0, because the odd level contains no root of μ₆₀ | 1 | −1 | — | none | [L768–772](https://github.com/Javilop/erdos-660-circles/blob/143deaf84b80241342ff0beb0306a9406a2513fe/paper.tex#L768-L772) |
| T0b | e = 1, 4 \| s, L = 3 or 4. Only the level pair (2,0), Δ = 4, contributes | L768–771 | **Table 0** rescaled: max 6 | 2 | **4** | — | **T = 6** with 4h² ∈ {1, φ−1, φ} and 60 \| s. §9 does not exclude this case. §10 excludes it under convex position ([L823–851](https://github.com/Javilop/erdos-660-circles/blob/143deaf84b80241342ff0beb0306a9406a2513fe/paper.tex#L823-L851)), which is not needed for the −6 term. | [L768–772](https://github.com/Javilop/erdos-660-circles/blob/143deaf84b80241342ff0beb0306a9406a2513fe/paper.tex#L768-L772), [L774–778](https://github.com/Javilop/erdos-660-circles/blob/143deaf84b80241342ff0beb0306a9406a2513fe/paper.tex#L774-L778) |

The rows cover every case: R0 is L = 1; §8a–§8c are collisions with some root outside μ₆₀; the remaining rows split on e, on s mod 4, and on L.

**How the rows sum to −6.** Let max(T − W) be the largest value in the "T − W ≤" column: it is 4 = 6 − 2, from rows T0a and T0b.

```
d(P) ≥ |∪_j D_j| − 1                        zero is adjoined at L585–586; remove it        (−1)
     ≥ Σ_j |D_j| − Σ_{k<j} |D_j ∩ D_k| − 1  inclusion–exclusion
     = Ls/2 + W − T − 1                     L599
     ≥ (n − 2)/2 + W − T − 1                n ≤ Ls + 2: at most two axial points, L600  (−1)
     = n/2 − 2 − (T − W)
     ≥ n/2 − 2 − 4 = n/2 − 6                max(T − W) = 6 − 2, rows T0a/T0b             (−4)
```

So −6 is made of four parts: −1 for the zero distance, −1 for the two axial points, −6 for the six Table 0 collisions, and +2 for W, since ±1 are self-inverse in two zero-offset levels. Equality in the count needs T = 6 in a Table 0 row and n = Ls + 2. The same chain gives Ls − n < 10 when d(P) < n/2 ([L776–777](https://github.com/Javilop/erdos-660-circles/blob/143deaf84b80241342ff0beb0306a9406a2513fe/paper.tex#L774-L778)).

## 2. Justifications that do not fit in a cell

- **Lemma `projection` (§8a, §8b).** Distinct collisions correspond to distinct ordered label pairs. For a fixed weight there are at most 2 such pairs with both labels nonzero, because two unit circles meet in at most two points. There are at most 2 more with a zero label: then the displacement has modulus 1, the nonzero label fixes its trace, and the collision equation fixes the other trace. So each weight gives at most 4 collisions. For two weights with ratio a/b in lowest terms, u/a = u′/b is an algebraic integer by Bézout. Its conjugates have modulus ≤ 2/a and ≤ 2/b, so a, b ≤ 2. Among {1, 3, 4, 5, 8, 9}, only the pair {4, 8} qualifies. Then |u| = 2 for the weight-8 difference, which allows only one pair. That gives T ≤ 4 + 1 = 5. Weights 4 and 8 together need L = 4, where W = 2.
- **§8a.** B = ζμ₂₁₀ is disjoint from B⁻¹ exactly when ζ ∉ μ₄₂₀. Comparing two collisions eliminates h² and leaves a rational relation with 8 root occurrences. By Mann's theorem, each minimal vanishing part has ratios of order dividing 2·3·5·7 = 210. So each part lies entirely inside B or entirely outside it. Keeping only the terms in B gives Δ′u = Δu′: the label differences are proportional to the weights, with nonzero v = u/Δ coming from the chosen collision.
- **§8b and §8c.** μ₄₂₀ = μ₆₀ × μ₇. Since [ℚ(μ₄₂₀):ℚ(μ₆₀)] = 96/16 = 6, the only relation among the seven-vectors is the all-ones vector. If all scaled vectors are equal, the entries at a coordinate p ≠ 0 serve as labels and Lemma `projection` applies. Otherwise two vectors differ by a nonzero constant. Their supports then have sizes 4 and 3, are complementary, and carry constant entries. This forces a single weight and at most two vectors, each with at most 2 ordered trace pairs, so T ≤ 4.
- **Why a modular table bounds T (L710–718).** Every collision gives the same element 360h² of ℤ[ζ], since 360/Δ is an integer for every weight. The map ζ ↦ 259 mod 4021 is a ring homomorphism, so the true T is at most the multiplicity of one residue. Dropping index sets or level pairs only lowers multiplicities (L771–772). Rescaling by 4 in rows T2′ and T0b leaves multiplicities unchanged.
- **Routing (L758–772).** If e = 0, then i·s ≡ 0 (mod 60); for odd s this forces 4 | i, so i ∈ C. If e = 1 and s is odd: j even forces i ≡ 0 (mod 4) and j odd forces i ≡ 2 (mod 4). If s ≡ 2 (mod 4): j even forces i even and j odd forces i odd. If 4 | s: for odd j, i·s ≡ 30 (mod 60) is impossible modulo 4.
- **Table 0 equality (L780–803).** Exactly six residues have multiplicity 6. Each is fully used by six exact pairs with difference 1, φ−1 or φ, or the negatives. The least common multiple of the root orders in each row is 60. Both levels have zero angular offset, so 60 | s.

## 3. Checked

What I checked myself:

1. **Repository checker** re-run with `python3 -I -B checks/cosines.py`. All checks pass: the four modular tables (930/1410/368/240 entries, maxima 6/5/3/2), the exact Φ₆₀ witnesses, the exact Φ₄₂₀ sweep (96 patterns, max T − W = 4), and rejection of all six mutated inputs.
2. **Independent recomputation** with my own script, [`checks/case_table.py`](checks/case_table.py). It works in exact arithmetic in ℤ[x]/Φ₆₀, with Φ₆₀ derived from x⁶⁰ − 1 and equal to the polynomial at L797, and also reduces mod 4021.
   - Entries 930/1410/368/240, residue bins 428/1030/254/236, and maximum residue multiplicity 6/5/3/2 all match L730–733.
   - The exact maximum multiplicities, before reduction, are 6/4/2/1. Reduction loses nothing in Table 0 and is only looser in Tables 1–3.
   - 4021 is prime, 259 has order 60, and Φ₆₀(259) ≡ 0 (mod 4021).
3. **Six-hit keys.** The residues of multiplicity 6 are exactly {242, 360, 602, 3419, 3661, 3779}. They are the images of exactly six exact keys: ±360, ±360(φ−1) and ±360φ. I recomputed the three pair lists at L789–791 exactly. 360·t₁₀, 360·t₁₂ and 360·t₆ map to 360, 242 and 602.
4. **Routing brute force.** I enumerated every s = 1…60 (membership depends only on s mod 60), e ∈ {0, 1} and every allowed L.
   - The actual index sets always lie inside the sets of the stated table.
   - The actual maximum T, using only positive real keys, never exceeds the table maximum. Per row it is 6 (T0a), 6 (T0b), 4 (T1), 2 (T2), 1 (T2′) and 1 (T3).
   - The maximum of T − W is 4. It is attained exactly at s ≡ 0 (mod 60) with e = 0, L = 2 and with e = 1, L ∈ {3, 4}. This matches the tight set in the repo's own exact μ₄₂₀ sweep ([cosines.py L109–143](https://github.com/Javilop/erdos-660-circles/blob/143deaf84b80241342ff0beb0306a9406a2513fe/checks/cosines.py#L109-L143)).
   - The W table above, and the claims W ≥ 1 for L ≥ 2 and W ≥ 3/2 for L ≥ 3 (L603–604), also hold.
5. **122-point example.** It has 55 distances, which is n/2 − 6. EPAD has already checked this; I re-ran it only as an end-to-end check of row T0a.
6. **§8 proofs read line by line**: the Bézout and norm bound, B ∩ B⁻¹ = ∅, Mann's bound with 8 occurrences giving 210, the degree 6, and the 4 + 3 support argument. I found no gap.
7. **Lean.** I did not re-run it, because no Lean toolchain is installed locally. `gh` reports run 51242334126 on `143deaf` with conclusion `success`. The Lean statements behind the rows are:
   - Table 0: `aligned` ([Basic.lean L92](https://github.com/Javilop/erdos-660-circles/blob/143deaf84b80241342ff0beb0306a9406a2513fe/formal/Basic.lean#L92-L93))
   - Table 1: `twistedEven` (L94)
   - Table 2: `twistedOdd` (L96)
   - Table 3: `twistedTwo` (L99–101)
   - Six-hit exclusion: `sixKeys` (L104–119)

   The order inside `mix` ([L16–18](https://github.com/Javilop/erdos-660-circles/blob/143deaf84b80241342ff0beb0306a9406a2513fe/formal/Basic.lean#L12-L21)) matches the level pairs (1,0), (2,0), (2,1), (3,0), (3,1), (3,2) and the weights 1, 4, 3, 9, 8, 5.

**Wording points (no errors found):**

- (a) The column header "Distinct keys" (L728) counts residues mod 4021, not exact keys; the exact counts are 434/1168/256/240. "Distinct residues" would be accurate.
- (b) "with W = 2" at L770 (twisted, 4 | s) holds only for L = 3, 4. For L = 2 there is no level pair (2,0), so T = 0 (row T0b′). The text leaves this implicit.
- (c) For the aligned case with odd s (L761–763), the text does not state W = 1. T ≤ 3 is enough either way.
- (d) L751 and L754 link to `blob/main`, not to the commit, so those links can drift.

Rows T0b genuinely reach T − W = 4 in the count. Nothing in §9 excludes them; §10 does, and only in convex position. Theorem 1's −6 term does not depend on this.

**Not needed for this table:** the §10 classification, the §11 coordinates and the bounded range of §§4–5. The table takes the §7 output (L571–604) as input.

## From a busy circle to the polygon stack

This supplement supplies the input to the table above. It concerns only the
three hypotheses of [Theorem 1](paper.tex#L76-L92). Assume $d(P)<n/2$.
The [distance set](paper.tex#L153-L169) includes zero and has size
less than $n/2+1$. The off-axis population is $N\ge n-2$. For a fixed
pin, a parameter pair specifies the target radius and absolute height
difference, hence at most two target layers. Cosine has fibres of size at
most two.

### 1. Why the third hypothesis suffices for the reduction

Start here only for hypotheses 1 and 2. Use the
[incidence estimate](paper.tex#L204-L208) proved in
[Section 3](paper.tex#L210-L298) for $|Q|=n-o(n)$. Then follow
[lines 302–335](paper.tex#L302-L335).

* Cauchy gives at least $(2-o(1))m^2 n$ equal-distance pairs.
  Discarding different parameters costs $o(m^2n)$. Grouping at most two
  layers and two angular differences per value costs a factor of four in
  the sum of squares. Weighted averaging therefore gives a layer $B$
  with angular energy at least $0.49m^2|B|$. Since this energy is at
  most $m|B|^2$, we have $0.49m\le |B|\le m$.
* Popular differences with multiplicity at least $m/5$ support at least
  $0.29m|B|$ edges. Thus $\delta=1/4$ works. For the selected
  neighborhood $X$, the bound on bad pairs follows from
  $T\le\delta m |X|/50$ and $|X|\ge\delta m/2$. Removing vertices with
  more than $|X|/4$ bad partners removes at most $4|X|/25$. Any two
  survivors have at least $|X|/2$ possible middle vertices. Each side
  has at least $\delta^2|B|/100$ choices of common neighbor. This gives
  $\gg m^3$ walks for each selected endpoint difference. Their ordered
  labels recover the walk from its first point and determine that
  difference. At most $(5m)^4$ labels in tuples give $|U-U|\ll m$.
* In the [torsion quotient](paper.tex#L337-L359), each projected
  difference in $T_h-T$ has at least $h$ lifts by fixing the second
  point. The sets decrease with $h$, so their sizes can be summed.
  For affine dimension $j\ge l/2$ use the cited difference-set
  dimension bound and $|T_h|\ge j+1$. For $j<l/2$, the image of
  $T$ spans the quotient of dimension $l-j$, giving at least
  $l-j+1$ disjoint translates. Either way
  $(l+1)|U|\le4|U-U|$. The resulting rank is bounded and
  $|U|/\sqrt n$ tends to infinity. No bound on torsion is needed.

### 2. Where the error E enters

For hypothesis 3 one starts directly at
[lines 363–398](paper.tex#L363-L398). Use the distinguished subset of
size $a\ge C_r\sqrt n$ on the reference circle. Other layer sizes
remain unchanged. A collision on two cosets has monomials of rank at most
$2r$. For unequal parameters the unit-equation theorem bounds
nondegenerate solutions after fixing a constant term or dividing by
a monomial. In the zero-constant case a vanishing pair across the two
variables would require equal coefficient magnitudes, which unequal
parameters exclude. A vanishing pair within one variable fixes it up
to two choices. Thus unequal parameters cost $O_r(1)$ per pair of pieces.

In [the overlap lemma](paper.tex#L400-L435), $\lceil4n/a\rceil$
disjoint translates counted layer by layer would give at least $n$
values before cross-parameter losses, allowing the two factors of two
above. The loss is $O_r((n/a)^2)$, too small for large $C_r$.
Maximality covers all layers by fewer than $\lceil4n/a\rceil$ cosets
in total. Allowing at most $J=20000$ uses per target layer now costs
$O_r(J^2(n/a)^2)\le E=10^{-12}n$ after increasing $C_r$.
This bounds the excess of the sum of parameter-union sizes over the
global distance-set size, separately for **each** admissible list.

### 3. Common radius and large layer

[Lines 439–455](paper.tex#L439-L455) start with $N/2$ contributions
from the lowest pin at each radius. If there are multiple radii, one
alternating matching on the path covers weight at least $N/2$. Per
edge keep the heavier target, then at least half the mass when breaking
height ties, then half after cosine. This gains $N/16$ in distinct new
parameters before intersections. Indeed the new products lie strictly
between consecutive squared radii. Two uses per target are permitted,
so the overlap bound rules this out. The reference radius is one.

[Lines 457–526](paper.tex#L457-L526) are needed before absorbing an
error proportional to $E$ into a layer size. At threshold $t$, each
weak target forces the pivot difference set to have size $h<1.04t$.
The overlap $2m_i-h>m_i/2$ makes it a subgroup. A weak target places
at least $h(1-\eta)t/m_j\ge0.98t$ angles in a single coset
($\eta=0.01$). Relative to a common pivot pin this coset equals its
negative. The two possible cosets together hold at most $4h$ points by
noncollinearity, hence at most four weak targets. Excluding the pivot
loses at most one more.

Keeping the largest threshold per gap leaves at least $L(t)-5$ gaps
at or above each threshold. Sum the rounded-down sizes after removing
five largest layers. Retaining only 10,000 thresholds per target loses
less than $0.001N$ by the geometric series at ratio $1/1.002$,
and costs at most 20,000 uses with two pins each. If $M<10^{-4}n$,
then $M/N<0.000101$ for large $n$. Thus the pre-intersection total
divided by $N$ exceeds

$$
 \frac{1.01}{2}\left(\frac{1-5(0.000101)}{1.002}-0.001\right)>0.502 ,
$$

contradicting the same bound. Hence $M\ge10^{-4}n$ and $E/M\le10^{-8}$.

### 4. Every loss in the identification

In [lines 530–569](paper.tex#L530-L569), use one bottom pin against
all layers. Distinct gaps give a baseline $N/2$. One change at one
gap has allowance less than $n/2+1+E-N/2\le E+2$ over that baseline.

| Step | Calculation |
| --- | --- |
| Replace gap zero by the largest layer | $M-m_1\le 2E+4$ |
| Reverse one positive gap | $m_1-m_i\le 2E+4$ |
| Combine these two separate comparisons | $m_i\ge M-4E-8\ge M-5E$ since $E\ge10$ |
| An extra gap | It would cost at least $(M-5E)/2>E+2$. Positive differences therefore form the same height list after translation, giving consecutive steps. |
| Two pins at the same gap | At most $M/2+E+2$ cosine values, hence at most $M+2E+4$ angles including both signs. |
| Any two signed translates | Intersection at least $2(M-5E)-(M+2E+4)=M-12E-4\ge M-13E$ |

At gap zero this last number exceeds $m_i/2$, so each $H_i=B_i-B_i$
is a subgroup by the common-start argument. Its size lies between
$M-5E$ and $M^2/(M-13E)\le M+14E$, since $M\ge182E$.
Pairwise intersections exceed half of either size, so all groups
coincide. At gap one, intersecting cosets agree, even after negation.
Modulo the common subgroup of size $s$ the step is zero or $\pi/s$.
Three layers in one coset would share a direction because
$3(s-M+5E)\le57E<s$. This gives the two or four layers of the
[stack used in the table](paper.tex#L571-L604). Each layer has
more than $s/2$ elements, so the actual differences fill each required
coset.

This written guide, prepared by OpenAI Codex for Javi Lopez, uses the
cited incidence, dimension and unit-equation theorems. The finite
collision counts do not validate those inputs.
